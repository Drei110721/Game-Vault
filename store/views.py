from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from games.models import Game, Genre
from library.models import LibraryItem
from wishlist.models import WishlistItem
from .models import Purchase


def store_home(request):
    catalog = Game.objects.filter(is_published=True).prefetch_related("genres", "screenshots")
    page_name = request.resolver_match.url_name
    page = {
        "free_games": "free",
        "recommendations": "recommendations",
        "categories": "categories",
    }.get(page_name, "store")
    free_page = page == "free"
    games = catalog.filter(price=0) if free_page else catalog
    query = request.GET.get("q", "").strip()
    selected_genre = request.GET.get("genre", "")
    if query:
        games = games.filter(Q(title__icontains=query) | Q(developer__icontains=query))
    if selected_genre:
        games = games.filter(genres__slug=selected_genre)
    owned_ids = []
    preferred_genre_ids = []
    if request.user.is_authenticated:
        owned_ids = list(LibraryItem.objects.filter(user=request.user).values_list("game_id", flat=True))
        preferred_genre_ids = list(
            Genre.objects.filter(games__library_items__user=request.user)
            .values_list("id", flat=True).distinct()
        )
    recommendations = catalog.exclude(id__in=owned_ids)
    if preferred_genre_ids:
        recommendations = recommendations.filter(genres__id__in=preferred_genre_ids).distinct()
    else:
        recommendations = recommendations.filter(is_featured=True)
    banner_game = catalog.filter(is_featured=True).first() or catalog.first()
    free_banner_game = (
        catalog.filter(title__iexact="PUBG: BATTLEGROUNDS", price=0).first()
        or catalog.filter(price=0, is_featured=True).first()
    )
    return render(request, "store/store.html", {
        "games": games.distinct(),
        "genres": Genre.objects.filter(games__is_published=True).distinct(),
        "categories": Genre.objects.filter(games__is_published=True).distinct(),
        "recommendations": recommendations[:6],
        "banner_game": banner_game,
        "free_banner_game": free_banner_game,
        "search_query": query,
        "selected_genre": selected_genre,
        "free_page": free_page,
        "page": page,
    })


def game_detail(request, slug):
    game = get_object_or_404(
        Game.objects.prefetch_related("genres", "screenshots", "description_sections"),
        slug=slug,
        is_published=True,
    )
    is_owned = False
    is_wishlisted = False
    if request.user.is_authenticated:
        is_owned = LibraryItem.objects.filter(user=request.user, game=game).exists()
        is_wishlisted = WishlistItem.objects.filter(user=request.user, game=game).exists()
    return render(request, "store/game_detail.html", {
        "game": game,
        "is_owned": is_owned,
        "is_wishlisted": is_wishlisted,
    })


@login_required
def checkout(request, slug):
    game = get_object_or_404(Game, slug=slug, is_published=True, price__gt=0)
    if LibraryItem.objects.filter(user=request.user, game=game).exists():
        messages.info(request, "This game is already in your library.")
        return redirect("library_home")

    session_key = f"game_checkout_method_{game.pk}"
    review_key = f"game_checkout_review_{game.pk}"

    def checkout_page(**context):
        return render(request, "store/checkout_demo.html", {
            "game": game,
            "payment_methods": Purchase.PaymentMethod.choices,
            **context,
        })

    if request.method == "POST":
        step = request.POST.get("step")

        if step == "confirm":
            method = request.session.get(session_key, "")
            if method not in Purchase.PaymentMethod.values or not request.session.get(review_key):
                messages.error(request, "Please complete the checkout steps first.")
                return checkout_page()

            request.session.pop(session_key, None)
            request.session.pop(review_key, None)
            purchase = Purchase.objects.create(
                user=request.user,
                game=game,
                amount=game.price,
                status=Purchase.Status.SIMULATED,
                payment_method=method,
            )
            LibraryItem.objects.get_or_create(user=request.user, game=game)
            messages.success(request, "Demo order recorded. No payment was processed.")
            return redirect("purchase_complete", purchase_id=purchase.pk)

        if step == "review":
            method = request.session.get(session_key, "")
            if method not in Purchase.PaymentMethod.values:
                messages.error(request, "Choose a payment method to continue.")
                return checkout_page()

            request.session[review_key] = True
            return checkout_page(
                selected_payment_method=method,
                selected_payment_label=Purchase.PaymentMethod(method).label,
                review=True,
            )

        method = request.POST.get("payment_method", "")
        if method not in Purchase.PaymentMethod.values:
            messages.error(request, "Choose a payment method to continue.")
            return checkout_page()

        request.session[session_key] = method
        request.session.pop(review_key, None)
        return checkout_page(
            payment_info=True,
            selected_payment_method=method,
            selected_payment_label=Purchase.PaymentMethod(method).label,
        )

    request.session.pop(session_key, None)
    request.session.pop(review_key, None)
    return checkout_page()


@login_required
def purchase_complete(request, purchase_id):
    purchase = get_object_or_404(Purchase, pk=purchase_id, user=request.user)
    return render(request, "store/purchase_complete.html", {"purchase": purchase})


@login_required
@require_POST
def add_to_library(request, slug):
    game = get_object_or_404(Game, slug=slug, is_published=True, price=0)
    LibraryItem.objects.get_or_create(user=request.user, game=game)
    messages.success(request, f"{game.title} has been added to your library.")
    return redirect("game_detail", slug=slug)

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST

from games.models import Game
from .models import WishlistItem


@login_required
def wishlist_home(request):
    wishlist_items = WishlistItem.objects.filter(
        user=request.user
    ).select_related("game")

    return render(
        request,
        "wishlist/wishlist.html",
        {"wishlist_items": wishlist_items}
    )


@login_required
@require_POST
def add_to_wishlist(request, slug):
    game = get_object_or_404(
        Game,
        slug=slug,
        is_published=True
    )

    WishlistItem.objects.get_or_create(
        user=request.user,
        game=game
    )

    return redirect("game_detail", slug=slug)


@login_required
@require_POST
def remove_from_wishlist(request, slug):
    game = get_object_or_404(Game, slug=slug)

    WishlistItem.objects.filter(
        user=request.user,
        game=game
    ).delete()

    return redirect("wishlist_home")
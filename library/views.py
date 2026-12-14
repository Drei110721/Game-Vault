
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import LibraryItem


@login_required
def library_home(request):
    library_items = LibraryItem.objects.filter(
        user=request.user
    ).select_related("game")

    return render(
        request,
        "library/library.html",
        {"library_items": library_items}
    )

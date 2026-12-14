from django.urls import path
from . import views

urlpatterns = [
    path("", views.wishlist_home, name="wishlist_home"),

    path(
        "add/<slug:slug>/",
        views.add_to_wishlist,
        name="add_to_wishlist"
    ),

    path(
        "remove/<slug:slug>/",
        views.remove_from_wishlist,
        name="remove_from_wishlist"
    ),
]
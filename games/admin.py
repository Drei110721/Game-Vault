
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import Group, User
from .models import Game, GameDescriptionSection, GameScreenshot, Genre

# Keep group permissions out of the catalog admin while listing registered users.
admin.site.unregister(Group)
admin.site.unregister(User)


@admin.register(User)
class GameVaultUserAdmin(UserAdmin):
    list_display = ("username", "date_joined", "is_active", "is_staff")
    list_filter = ("is_active", "is_staff", "date_joined")
    search_fields = ("username",)
    ordering = ("-date_joined", "username")
    date_hierarchy = "date_joined"
    readonly_fields = ("last_login", "date_joined")


@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ("name", "slug")
    search_fields = ("name",)


@admin.register(Game)
class GameAdmin(admin.ModelAdmin):
    class DescriptionSectionInline(admin.StackedInline):
        model = GameDescriptionSection
        extra = 1
        fields = ("heading", "body", "sort_order")

    class ScreenshotInline(admin.TabularInline):
        model = GameScreenshot
        extra = 2
        fields = ("image", "caption", "sort_order")

    list_display = (
        "title",
        "developer",
        "price",
        "is_featured",
        "is_published",
    )

    list_filter = (
        "is_featured",
        "is_published",
        "genres",
    )

    search_fields = (
        "title",
        "developer",
        "publisher",
    )

    filter_horizontal = ("genres",)
    fieldsets = (
        ("Game information", {
            "fields": (
                "title",
                "slug",
                "description",
                "developer",
                "publisher",
                "genres",
                "price",
                "release_date",
                "trailer_url",
            ),
        }),
        ("Artwork and store settings", {
            "fields": ("cover_image", "steam_url", "is_featured", "is_published"),
        }),
    )
    inlines = (DescriptionSectionInline, ScreenshotInline)

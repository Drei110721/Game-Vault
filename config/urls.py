from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('admin/', admin.site.urls),

    # Main pages
    path('', include('dashboard.urls')),

    # Store
    path('store/', include('store.urls')),

    # User accounts
    path('accounts/', include('accounts.urls')),

    # Game library and wishlist
    path('library/', include('library.urls')),
    path('wishlist/', include('wishlist.urls')),
]


if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )

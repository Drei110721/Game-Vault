
from django.urls import path
from . import views

urlpatterns = [
    path('', views.store_home, name='store_home'),
    path('free-games/', views.store_home, name='free_games'),
    path('recommendations/', views.store_home, name='recommendations'),
    path('categories/', views.store_home, name='categories'),
    path('checkout/<slug:slug>/', views.checkout, name='game_checkout'),
    path('purchase/<int:purchase_id>/', views.purchase_complete, name='purchase_complete'),
    path('add-to-library/<slug:slug>/', views.add_to_library, name='add_to_library'),
    path('<slug:slug>/', views.game_detail, name='game_detail'),
]

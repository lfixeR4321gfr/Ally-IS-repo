from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('tours/', views.available_tours, name='available_tours'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('register/', views.register_view, name='register'),

    #path('book/<int:tour_id>/', views.booking_view, name='booking'),
     path('book/<int:tour_id>/', views.book_tour, name='book_tour'),
     path('dashboard/', views.dashboard, name='dashboard'),
]

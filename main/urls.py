from django.urls import path
from .views import index, register_view, login_view, profile_view, logout_view

urlpatterns = [
    path('', index, name='home'),
    path('register/', register_view, name='register'),
    path('login/', login_view, name='login'),
    path('profile/', profile_view, name='profile'),
    path('logout/', logout_view, name='logout'),
]
from django.urls import path
from .views import profile,custom_logout,register

urlpatterns = [
    path('profile/', profile, name='profile'),
    path('logout/', custom_logout, name='logout'),
    path('register/', register, name='register'),
]
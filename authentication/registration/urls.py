from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('register/',views.register),
    path('login/',auth_views.LoginView.as_view(template_name='registration/login.html')),
    path('logout/',views.user_logout,name='logout'),
    path('profile/',views.user_profile,name='profile')
]
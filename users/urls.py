from django.urls import path
from django.contrib.auth import views as auth_views
from .views import *

urlpatterns = [
    path('register/', register_view, name='register'),

    path('login/', login_view, name='login'),

    path('logout/', logout_view, name='logout'),

    path("profile/",profile,name="profile"),

    path("edit-profile/",edit_profile,name="edit_profile"),

    path("forgot-password/",forgot_password,name="forgot_password"),

    path("reset-password/<str:username>/",reset_password,name="reset_password"),
]
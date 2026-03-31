from django.urls import path
from django.contrib import admin
from .views import login_view, signup_view, logout_view, home_view

urlpatterns = [
    path("admin/", admin.site.urls),
    path('signup/', signup_view, name="signup"),
    path("login/", login_view, name="login"),
    path("logout/", logout_view, name="logout"),
    path("home/", home_view, name="home"),
]

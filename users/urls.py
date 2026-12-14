from django.urls import path
from djoser import views as djoser_views

from users.views import ProfileView, RegisterView

urlpatterns = [
    path("profile/", ProfileView.as_view(), name="profile"),
    path("register/", RegisterView.as_view(), name="register"),
    path("reset_password/", djoser_views.UserViewSet.as_view({"post": "reset_password"}), name="reset_password"),
    path(
        "reset_password_confirm/",
        djoser_views.UserViewSet.as_view({"post": "reset_password_confirm"}),
        name="reset_password_confirm",
    ),
]

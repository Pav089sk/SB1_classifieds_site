from django.contrib import admin
from django.urls import include, path
from drf_yasg import openapi
from drf_yasg.views import get_schema_view
from rest_framework import permissions
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

schema_view = get_schema_view(
    openapi.Info(
        title="Доска объявлений API",
        default_version="v1",
        description="API для сайта объявлений. "
        "Возможности: регистрация и авторизация пользователей (JWT),"
        "восстановление пароля через email, CRUD объявлений и отзывов,"
        "поиск объявлений по названию."
        "Для доступа к защищённым эндпоинтам используйте Bearer-токен.",
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)

urlpatterns = [
    path("admin/", admin.site.urls),
    path("users/", include("users.urls")),
    path("api/swagger/", schema_view.with_ui("swagger", cache_timeout=0), name="schema-swagger-ui"),
    path("api/redoc/", schema_view.with_ui("redoc", cache_timeout=0), name="schema-redoc"),
    path("api/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("api/token/", TokenObtainPairView.as_view(), name="token_create"),
    path("api/", include("ads.urls")),
]

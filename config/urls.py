from django.contrib import admin
from django.urls import include, path
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

schema_view = get_schema_view(
    openapi.Info(
        title="Доска объявлений API",
        default_version='v1',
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
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
]

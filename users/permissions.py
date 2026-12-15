from rest_framework import permissions

from users.models import CustomUser


class IsAdmin(permissions.BasePermission):
    """
    Разрешение только для пользователей с ролью администраторов.
    """

    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == CustomUser.ADMIN


class IsOwner(permissions.BasePermission):
    """
    Разрешение только владельцу объекта.
    """

    def has_object_permission(self, request, view, obj):
        return obj.author == request.user

from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.db import models


class CustomUserManager(BaseUserManager):
    """Менеджер для кастомной модели пользователя, где email — идентификатор входа."""

    def create_user(self, email, password=None, **extra_fields):
        """Создаёт обычного пользователя: проверяет email и хэширует пароль."""
        if not email:
            raise ValueError("Email обязателен")
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        """Создаёт суперпользователя: добавляет флаги is_staff и is_superuser."""
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        return self.create_user(email, password, **extra_fields)


class CustomUser(AbstractBaseUser, PermissionsMixin):
    """Модель пользователя сайта объявлений.

    Вход выполняется по email вместо стандартного username.
    Роли: admin — администратор платформы, user — обычный пользователь.
    """

    ADMIN = "admin"
    USER = "user"

    ROLE_CHOICES = [
        (ADMIN, "Администратор"),
        (USER, "Пользователь"),
    ]
    first_name = models.CharField(max_length=200, verbose_name="Имя пользователя")
    last_name = models.CharField(max_length=200, verbose_name="Фамилия пользователя")
    phone = models.CharField(max_length=20, blank=True, null=True, verbose_name="Телефон пользователя")
    email = models.EmailField(unique=True, verbose_name="Электронная почта")
    role = models.CharField(max_length=5, choices=ROLE_CHOICES, default=USER, verbose_name="Роль пользователя")
    image = models.ImageField(upload_to="avatars/", verbose_name="Аватарка пользователя", blank=True, null=True)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []

    objects = CustomUserManager()

    def __str__(self):
        return self.email

    class Meta:
        verbose_name = "Пользователь"
        verbose_name_plural = "Пользователи"

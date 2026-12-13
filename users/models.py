from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin


class CustomUserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError('Email обязателен')
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        return self.create_user(email, password, **extra_fields)


class CustomUser(AbstractBaseUser, PermissionsMixin):
    ADMIN = 'admin'
    USER = 'user'

    ROLE_CHOICES = [
        (ADMIN, 'Администратор'),
        (USER, 'Пользователь'),
    ]
    first_name = models.CharField(max_length=200, verbose_name='Имя пользователя')
    last_name = models.CharField(max_length=200, verbose_name='Фамилия пользователя')
    phone = models.CharField(max_length=20, blank=True, null=True, verbose_name='Телефон пользователя')
    email = models.EmailField(unique=True, verbose_name='Электронная почта')
    role = models.CharField(max_length=5,choices=ROLE_CHOICES,default=USER, verbose_name='Роль пользователя')
    image = models.ImageField(upload_to='avatars/', verbose_name='Аватарка пользователя', blank=True, null=True)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    objects = CustomUserManager()

    def __str__(self):
        return self.email

    class Meta:
        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'


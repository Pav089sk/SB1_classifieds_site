from django.db import models

from users.models import CustomUser


class Ad(models.Model):
    """Модель объявления"""

    title = models.CharField(max_length=250, verbose_name="Название товара")
    price = models.IntegerField(default=0, verbose_name="Цена товара(целое число)")
    description = models.TextField(verbose_name="Описание товара")
    author = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name="ads")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")

    class Meta:
        verbose_name = "Объявление"
        verbose_name_plural = "Объявления"
        ordering = ["-created_at"]

    def __str__(self):
        return self.title


class Review(models.Model):
    """Модель отзыва на товар"""

    text = models.TextField(verbose_name="Текст отзыва")
    author = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name="reviews")
    ad = models.ForeignKey(Ad, on_delete=models.CASCADE, related_name="reviews")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")

    class Meta:
        verbose_name = "Отзыв"
        verbose_name_plural = "Отзывы"
        ordering = ["-created_at"]

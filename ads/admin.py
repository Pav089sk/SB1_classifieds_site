from django.contrib import admin

from ads.models import Ad, Review


@admin.register(Ad)
class AdAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'price', 'author', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('title',)


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('id', 'text', 'author', 'ad', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('text',)

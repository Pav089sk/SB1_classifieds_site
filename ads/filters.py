from django_filters import rest_framework as filters

from ads.models import Ad


class AdFilter(filters.FilterSet):
    class Meta:
        model = Ad
        fields = ("title",)

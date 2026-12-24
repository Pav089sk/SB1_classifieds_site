from django_filters import rest_framework as filters
from rest_framework import viewsets
from rest_framework.permissions import AllowAny, IsAuthenticated

from ads.filters import AdFilter
from ads.models import Ad, Review
from ads.paginators import ListPaginator
from ads.serializers import AdSerializer, ReviewSerializer
from users.permissions import IsAdmin, IsOwner


class AdViewSet(viewsets.ModelViewSet):
    """CRUD для объявлений с разграничением прав по ролям."""

    queryset = Ad.objects.all()
    serializer_class = AdSerializer
    pagination_class = ListPaginator
    filter_backends = (filters.DjangoFilterBackend,)
    filterset_class = AdFilter

    def get_permissions(self):
        """Возвращает набор разрешений в зависимости от действия."""
        if self.action == "list":
            permission_classes = [AllowAny]
        elif self.action in ("create", "retrieve"):
            permission_classes = [IsAuthenticated]
        else:
            permission_classes = [IsAuthenticated, IsOwner | IsAdmin]
        return [permission() for permission in permission_classes]

    def perform_create(self, serializer):
        """Сохраняет объявление с текущим пользователем в поле author."""
        serializer.save(author=self.request.user)


class ReviewViewSet(viewsets.ModelViewSet):
    """CRUD для отзывов, вложенных в конкретное объявление."""

    serializer_class = ReviewSerializer

    def get_queryset(self):
        """Возвращает отзывы, привязанные к объявлению из адреса."""
        return Review.objects.filter(ad_id=self.kwargs["ad_id"])

    def get_permissions(self):
        """Возвращает набор разрешений в зависимости от действия."""
        if self.action in ("list", "retrieve", "create"):
            permission_classes = [IsAuthenticated]
        else:
            permission_classes = [IsAuthenticated, IsOwner | IsAdmin]
        return [permission() for permission in permission_classes]

    def perform_create(self, serializer):
        """Сохраняет отзыв с текущим пользователем как автором
        и объявлением из адреса запроса."""
        serializer.save(author=self.request.user, ad_id=self.kwargs["ad_id"])

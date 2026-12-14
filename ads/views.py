from ads.serializers import AdSerializer, ReviewSerializer
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework import viewsets
from ads.paginators import ListPaginator
from django_filters import rest_framework as filters
from ads.models import Ad, Review
from ads.filters import AdFilter



class AdViewSet(viewsets.ModelViewSet):
    queryset = Ad.objects.all()
    serializer_class = AdSerializer
    pagination_class = ListPaginator
    filter_backends = (filters.DjangoFilterBackend,)
    filterset_class = AdFilter

    def get_permissions(self):
        if self.action == 'list':
            permission_classes = [AllowAny]
        elif self.action == 'create':
            permission_classes = [IsAuthenticated]
        else:  # retrieve, update, partial_update, destroy — уточним на этапе permissions
            permission_classes = [AllowAny]
        return [permission() for permission in permission_classes]

class ReviewViewSet(viewsets.ModelViewSet):
    serializer_class = ReviewSerializer

    def get_queryset(self):
        return Review.objects.filter(ad_id=self.kwargs['ad_id'])

    def get_permissions(self):
        if self.action in ('list', 'retrieve', 'create'):
            permission_classes = [IsAuthenticated]
        else:  # update, partial_update, destroy — уточним на этапе permissions
            permission_classes = [IsAuthenticated]
        return [permission() for permission in permission_classes]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user, ad_id=self.kwargs['ad_id'])

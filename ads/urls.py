from rest_framework.routers import DefaultRouter

from ads.views import AdViewSet, ReviewViewSet

ads_router = DefaultRouter()
ads_router.register(r"ads", AdViewSet, basename="ad")

reviews_router = DefaultRouter()
reviews_router.register(r"ads/(?P<ad_id>[^/.]+)/reviews", ReviewViewSet, basename="ad-reviews")

urlpatterns = ads_router.urls + reviews_router.urls

import pytest
from rest_framework.test import APIClient
from rest_framework import status
from ads.models import Ad, Review


@pytest.mark.django_db
def test_anonymous_can_list_ads():
    client = APIClient()
    response = client.get("/api/ads/")
    assert response.status_code == status.HTTP_200_OK


@pytest.mark.django_db
def test_anonymous_create_ad():
    client = APIClient()
    response = client.post("/api/ads/", {"title": "Тест", "price": 100})
    assert response.status_code == status.HTTP_401_UNAUTHORIZED


@pytest.mark.django_db
def test_anonymous_delete_ad():
    client = APIClient()
    response = client.delete("/api/ads/1/")
    assert response.status_code == status.HTTP_401_UNAUTHORIZED


@pytest.mark.django_db
def test_authenticated_create_ad(user1):
    client = APIClient()
    client.force_authenticate(user=user1)
    response = client.post(
        "/api/ads/",
        {"title": "Тест", "price": 100, "description": "Test description"},
        format="json"
    )
    assert response.status_code == status.HTTP_201_CREATED
    assert Ad.objects.count() == 1
    ad = Ad.objects.first()
    assert ad.author == user1


@pytest.mark.django_db
def test_user_patch_ad(user1, ad_user1):
    client = APIClient()
    client.force_authenticate(user=user1)
    response = client.patch(
        f"/api/ads/{ad_user1.id}/",
        {"price": 95000},
        format="json"
    )
    assert response.status_code == status.HTTP_200_OK
    ad_user1.refresh_from_db()
    assert ad_user1.price == 95000

@pytest.mark.django_db
def test_user_delete_ad(user1, ad_user1):
    client = APIClient()
    client.force_authenticate(user=user1)
    response = client.delete(f"/api/ads/{ad_user1.id}/",)
    assert response.status_code == status.HTTP_204_NO_CONTENT
    assert Ad.objects.count() == 0

@pytest.mark.django_db
def test_user_patch_admin_ad(user1, ad_admin1):
    client = APIClient()
    client.force_authenticate(user=user1)
    response = client.patch(
        f"/api/ads/{ad_admin1.id}/",
        {"price": 95000},
        format="json"
    )
    assert response.status_code == status.HTTP_403_FORBIDDEN


@pytest.mark.django_db
def test_user_delete_admin_ad(user1, ad_admin1):
    client = APIClient()
    client.force_authenticate(user=user1)
    response = client.delete(f"/api/ads/{ad_admin1.id}/")
    assert response.status_code == status.HTTP_403_FORBIDDEN


@pytest.mark.django_db
def test_admin_patch_user_ad(admin1, ad_user1):
    client = APIClient()
    client.force_authenticate(user=admin1)
    response = client.patch(
        f"/api/ads/{ad_user1.id}/",
        {"price": 100000},
        format="json"
    )
    assert response.status_code == status.HTTP_200_OK
    ad_user1.refresh_from_db()
    assert ad_user1.price == 100000

@pytest.mark.django_db
def test_admin_delete_user_ad(admin1, ad_user1):
    client = APIClient()
    client.force_authenticate(user=admin1)
    response = client.delete(f"/api/ads/{ad_user1.id}/")
    assert response.status_code == status.HTTP_204_NO_CONTENT

@pytest.mark.django_db
def test_anonymous_find_ads(ad_user1, ad_admin1):
    client = APIClient()
    response = client.get("/api/ads/?search=Айфон")
    assert response.status_code == status.HTTP_200_OK
    assert Ad.objects.count() == 2

@pytest.mark.django_db
def test_anonymous_can_list_reviews(ad_user1):
    client = APIClient()
    response = client.get(f"/api/ads/{ad_user1.id}/reviews/")
    assert response.status_code == status.HTTP_401_UNAUTHORIZED


@pytest.mark.django_db
def test_anonymous_cannot_create_review(ad_user1):
    client = APIClient()
    response = client.post(
        f"/api/ads/{ad_user1.id}/reviews/",
        {"text": "Хочу оставить отзыв"},
        format="json",
    )
    assert response.status_code == status.HTTP_401_UNAUTHORIZED

@pytest.mark.django_db
def test_user_can_create_review_on_foreign_ad(user1, ad_admin1):
    client = APIClient()
    client.force_authenticate(user=user1)
    response = client.post(
        f"/api/ads/{ad_admin1.id}/reviews/",
        {"text": "Отличное объявление"},
        format="json",
    )
    assert response.status_code == status.HTTP_201_CREATED
    review = Review.objects.first()
    assert review.author == user1
    assert review.ad == ad_admin1

@pytest.mark.django_db
def test_reviews_sorted_by_date_newest_first(user1, ad_user1):
    client = APIClient()
    client.force_authenticate(user=user1)
    first = Review.objects.create(text="Первый отзыв", ad=ad_user1, author=user1)
    second = Review.objects.create(text="Второй отзыв", ad=ad_user1, author=user1)
    response = client.get(f"/api/ads/{ad_user1.id}/reviews/")
    assert response.status_code == status.HTTP_200_OK
    results = response.data if isinstance(response.data, list) else response.data["results"]
    assert results[0]["id"] == second.id
    assert results[1]["id"] == first.id


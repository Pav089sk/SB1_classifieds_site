import pytest
from django.contrib.auth import get_user_model

from ads.models import Ad, Review
from users.models import CustomUser


@pytest.fixture
def user1():
    User = get_user_model()
    return User.objects.create_user(
        first_name="Ivan", last_name="Ivanov", email="user1@mail.ru", password="Qwerty123!", role=CustomUser.USER
    )


@pytest.fixture
def admin1():
    User = get_user_model()
    return User.objects.create_user(
        first_name="Pavel", last_name="Pavlov", email="admin1@mail.ru", password="Qwerty123!", role=CustomUser.ADMIN
    )


@pytest.fixture
def ad_user1(user1):
    return Ad.objects.create(
        title="Айфон 15 Pro",
        price=90000,
        description="Продаю почти новый",
        author=user1,
    )


@pytest.fixture
def ad_admin1(admin1):
    return Ad.objects.create(
        title="Айфон 18 Pro",
        price=150000,
        description="Продаю новый телефон",
        author=admin1,
    )


@pytest.fixture
def review_user1(user1, ad_user1):
    return Review.objects.create(
        text="Хороший продавец",
        ad=ad_user1,
        author=user1,
    )

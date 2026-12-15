from django.contrib.auth import get_user_model
from django.contrib.auth.tokens import default_token_generator
from django.core.mail import send_mail
from django.utils.encoding import force_bytes
from django.utils.http import urlsafe_base64_encode
from rest_framework.decorators import api_view, permission_classes
from rest_framework.generics import CreateAPIView, RetrieveUpdateDestroyAPIView
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response

from users.serializers import RegisterUserSerializer, UserSerializer

User = get_user_model()


class ProfileView(RetrieveUpdateDestroyAPIView):
    """Профиль текущего пользователя."""

    serializer_class = UserSerializer
    queryset = User.objects.all()
    permission_classes = [IsAuthenticated]

    def get_object(self):
        """Возвращает профиль именно текущего пользователя"""
        return self.request.user


class RegisterView(CreateAPIView):
    """Регистрация нового пользователя."""

    serializer_class = RegisterUserSerializer
    permission_classes = [AllowAny]


@api_view(["POST"])
@permission_classes([AllowAny])
def reset_password(request):
    """Запускает процедуру сброса пароля."""
    email = request.data.get("email")
    try:
        user = User.objects.get(email=email)
    except User.DoesNotExist:
        return Response({"detail": "Пользователя с таким email не существует"}, status=400)

    uid = urlsafe_base64_encode(force_bytes(user.pk))
    token = default_token_generator.make_token(user)
    link = f"http://127.0.0.1:8000/users/reset_password_confirm/{uid}/{token}/"

    send_mail(
        subject="Сброс пароля",
        message=f"Перейдите по ссылке: {link}",
        from_email=None,
        recipient_list=[email],
    )
    return Response({"detail": "Письмо со ссылкой отправлено"})

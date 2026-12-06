import pytest
from users.forms import CustomUserCreationForm
from django.contrib.auth import get_user_model

User = get_user_model()


@pytest.mark.django_db
def test_registration_form_valid():
    form = CustomUserCreationForm(data={
        'username': 'newuser', 'name': 'New Name',
        'email': 'new@example.com', 'password1': 'StrongPass123', 'password2': 'StrongPass123'
    })
    assert form.is_valid()


@pytest.mark.django_db
def test_registration_form_duplicate_email(user):
    """Нельзя зарегистрироваться с существующим email."""
    # Принудительно задаем email нашему тестовому пользователю
    user.email = 'test@example.com'
    user.save()

    # Пытаемся создать нового пользователя с таким же email
    form = CustomUserCreationForm(data={
        'username': 'newuser2', 'name': 'New Name',
        'email': 'test@example.com',
        'password1': 'StrongPass123', 'password2': 'StrongPass123'
    })

    # Форма должна быть невалидной
    assert not form.is_valid()
    assert 'email' in form.errors

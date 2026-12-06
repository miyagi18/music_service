import pytest
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Permission
from artists.models import Artist
from songs.models import Song
from user_requests.models import Request

User = get_user_model()


@pytest.fixture
def user(db):
    """Обычный пользователь."""
    return User.objects.create_user(
        username='testuser', password='password123', name='Test User'
    )


@pytest.fixture
def manager_user(db):
    """Пользователь-менеджер с правами на все заявки."""
    user = User.objects.create_user(
        username='manager', password='password123', name='Manager'
    )
    # Выдаем права менеджера
    perm1 = Permission.objects.get(codename='view_all_requests')
    perm2 = Permission.objects.get(codename='change_request_status')
    user.user_permissions.add(perm1, perm2)
    return user


@pytest.fixture
def admin_user(db):
    """Администратор (сотрудник) для создания артистов."""
    return User.objects.create_superuser(
        username='admin', password='password123', name='Admin'
    )


@pytest.fixture
def artist(db):
    """Тестовый артист."""
    return Artist.objects.create(name='Linkin Park', country='USA')


@pytest.fixture
def request_obj(db, user):
    """Тестовая заявка от обычного пользователя."""
    return Request.objects.create(
        user=user, query='Ищу рок-группу', genre='Rock', status=Request.Status.NEW
    )


@pytest.fixture
def another_user(db):
    """Второй пользователь для проверки разграничения доступа."""
    return User.objects.create_user(
        username='anotheruser',
        password='password123',
        name='Another User'
    )

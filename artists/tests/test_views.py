import pytest
from django.urls import reverse


@pytest.mark.django_db
def test_artist_create_forbidden_for_regular_user(client, user):
    """Обычный пользователь не может создать артиста (403)."""
    client.force_login(user)
    url = reverse('artists:create')
    response = client.get(url)
    assert response.status_code == 403  # UserPassesTestMixin выдает 403


@pytest.mark.django_db
def test_artist_create_allowed_for_admin(client, admin_user):
    """Админ может открыть страницу создания."""
    client.force_login(admin_user)
    url = reverse('artists:create')
    response = client.get(url)
    assert response.status_code == 200

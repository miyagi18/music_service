import pytest
from django.urls import reverse


@pytest.mark.django_db
def test_profile_requires_login(client):
    """Анонимный пользователь не попадет в профиль."""
    url = reverse('users:profile')
    response = client.get(url)
    assert response.status_code == 302  # Редирект на логин
    assert reverse('users:login') in response.url


@pytest.mark.django_db
def test_profile_update_only_self(client, user, another_user):
    """Пользователь редактирует только свой профиль."""
    client.force_login(user)
    url = reverse('users:profile')
    response = client.post(url, {
        'name': 'Updated Name', 'email': 'updated@example.com', 'city': 'Moscow'
    })
    assert response.status_code == 302
    user.refresh_from_db()
    assert user.name == 'Updated Name'

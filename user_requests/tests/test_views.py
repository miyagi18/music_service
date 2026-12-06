import pytest
from django.urls import reverse
from user_requests.models import Request


@pytest.mark.django_db
def test_request_create_assigns_user(client, user):
    """При создании заявки владелец назначается автоматически."""
    client.force_login(user)
    url = reverse('user_requests:create')
    response = client.post(
        url, {'query': 'Ищу джаз', 'genre': 'Jazz', 'city': 'SPb'})
    assert response.status_code == 302  # Успешный редирект

    req = Request.objects.first()
    assert req.user == user
    assert req.status == Request.Status.NEW


@pytest.mark.django_db
def test_user_sees_only_own_requests(client, user, another_user, request_obj):
    """Пользователь не видит заявки других людей (получает 404)."""
    client.force_login(another_user)
    url = reverse('user_requests:detail', kwargs={'pk': request_obj.pk})
    response = client.get(url)
    assert response.status_code == 404


@pytest.mark.django_db
def test_manager_sees_all_requests(client, manager_user, request_obj):
    """Менеджер видит заявку другого пользователя."""
    client.force_login(manager_user)
    url = reverse('user_requests:detail', kwargs={'pk': request_obj.pk})
    response = client.get(url)
    assert response.status_code == 200


@pytest.mark.django_db
def test_manager_can_change_status(client, manager_user, request_obj):
    """Менеджер может менять статус."""
    client.force_login(manager_user)
    url = reverse('user_requests:update_status', kwargs={'pk': request_obj.pk})
    response = client.post(url, {'status': Request.Status.DONE})

    assert response.status_code == 302
    request_obj.refresh_from_db()
    assert request_obj.status == Request.Status.DONE

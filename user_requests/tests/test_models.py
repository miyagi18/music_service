import pytest
from user_requests.models import Request


@pytest.mark.django_db
def test_request_default_status(user):
    """Статус новой заявки по умолчанию — NEW."""
    req = Request.objects.create(user=user, query='Test query')
    assert req.status == Request.Status.NEW

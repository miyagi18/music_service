import pytest
from user_requests.forms import RequestForm


@pytest.mark.django_db
def test_request_form_short_query():
    """Валидация: запрос короче 3 символов не проходит."""
    form = RequestForm(data={'query': 'Хи', 'genre': '', 'city': ''})
    assert not form.is_valid()
    assert 'query' in form.errors
    assert 'Запрос должен содержать минимум 3 символа.' in form.errors['query'][0]


@pytest.mark.django_db
def test_request_form_valid():
    form = RequestForm(data={'query': 'Ищу группу',
                       'genre': 'Rock', 'city': 'Moscow'})
    assert form.is_valid()

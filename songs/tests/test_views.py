import pytest
from django.urls import reverse
from songs.models import Song


@pytest.mark.django_db
def test_songs_list_pagination_and_search(client, artist):
    """Тест пагинации и фильтрации."""
    # Создаем 6 песен (paginate_by = 5)
    for i in range(6):
        Song.objects.create(title=f"Song {i}", artist=artist, genre="Rock")

    url = reverse('songs:list')
    response = client.get(url)

    # Должно быть 5 песен на первой странице
    assert len(response.context['songs']) == 5
    assert response.context['page_obj'].paginator.num_pages == 2

    # Проверка поиска
    response = client.get(url, {'query': 'Song 1'})
    assert len(response.context['songs']) == 1
    assert response.context['songs'][0].title == 'Song 1'

import pytest
from artists.models import Artist


@pytest.mark.django_db
def test_artist_slug_generation():
    """Проверка автоматической генерации слага из кириллицы."""
    artist = Artist.objects.create(name="Эндшпиль", country="Россия")
    assert artist.slug.startswith("endshpil")

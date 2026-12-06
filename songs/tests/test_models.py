import pytest
from songs.models import Song


@pytest.mark.django_db
def test_song_is_long_generated_field(artist):
    """Проверка вычисляемого поля is_long (>= 240 сек)."""
    song_short = Song.objects.create(
        title="Short", artist=artist, duration_sec=200)
    song_long = Song.objects.create(
        title="Long", artist=artist, duration_sec=250)

    # Поле генерируется на уровне БД, поэтому нужно перечитать из базы
    song_short.refresh_from_db()
    song_long.refresh_from_db()

    assert song_short.is_long is False
    assert song_long.is_long is True

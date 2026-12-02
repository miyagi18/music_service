
import os
import sys
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

os.environ.setdefault(
    "DJANGO_SETTINGS_MODULE",
    "music_service.settings"
)

import django
django.setup()

from django.db import transaction
from labels.models import Label
from artists.models import Artist
from songs.models import Song


SOURCE_DB = BASE_DIR / "db.sqlite3.backup"


def import_catalog():
    if not SOURCE_DB.exists():
        raise FileNotFoundError(
            f"Не найдена резервная база: {SOURCE_DB}"
        )

    with sqlite3.connect(SOURCE_DB) as conn:
        conn.row_factory = sqlite3.Row

        labels = conn.execute(
            "SELECT * FROM labels_label ORDER BY id"
        ).fetchall()

        artists = conn.execute(
            "SELECT * FROM artists_artist ORDER BY id"
        ).fetchall()

        songs = conn.execute(
            "SELECT * FROM songs_song ORDER BY id"
        ).fetchall()

    with transaction.atomic():

        # Перенос лейблов.
        for row in labels:
            Label.objects.update_or_create(
                pk=row["id"],
                defaults={
                    "name": row["name"],
                    "founded_year": row["founded_year"],
                    "country": row["country"],
                }
            )

        # Перенос артистов.
        for row in artists:
            Artist.objects.update_or_create(
                pk=row["id"],
                defaults={
                    "name": row["name"],
                    "country": row["country"],
                    "label_id": row["label_id"],
                    "slug": row["slug"],
                    "photo": row["photo"] or None,
                }
            )

        # Перенос песен.
        for row in songs:
            Song.objects.update_or_create(
                pk=row["id"],
                defaults={
                    "title": row["title"],
                    "artist_id": row["artist_id"],
                    "genre": row["genre"],
                    "release_year": row["release_year"],
                    "duration_sec": row["duration_sec"],
                    "has_lyrics": bool(row["has_lyrics"]),
                    "views_count": row["views_count"],
                }
            )

    print("Каталог успешно восстановлен!")
    print(f"Лейблы: {Label.objects.count()}")
    print(f"Артисты: {Artist.objects.count()}")
    print(f"Песни: {Song.objects.count()}")


if __name__ == "__main__":
    import_catalog()

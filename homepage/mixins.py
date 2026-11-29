from django.db.models import Count
from artists.models import Artist
from songs.models import Song


class DataMixin:
    """Миксин для передачи общих данных и заголовков страниц."""
    title = None
    extra_context = {}

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.title:
            context['title'] = self.title
        context.update(self.extra_context)

        # Если нужно передавать статистику на каждую страницу (как в ПР10)
        context['global_artist_count'] = Artist.objects.count()
        context['global_song_count'] = Song.objects.count()

        return context

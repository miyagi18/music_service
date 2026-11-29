from django.views.generic import ListView, DetailView
from django.db.models import Q, Count
from homepage.mixins import DataMixin
from .models import Song
from .forms import SongFilterForm
from artists.models import Artist


class SongListView(DataMixin, ListView):
    model = Song
    template_name = 'songs/list.html'
    context_object_name = 'songs'
    paginate_by = 5  # Встроенная пагинация
    title = 'Песни'

    def get_queryset(self):
        # Оптимизация запросов
        qs = super().get_queryset().select_related('artist')

        # Инициализация формы фильтрации
        self.form = SongFilterForm(self.request.GET)

        if self.form.is_valid():
            query = self.form.cleaned_data.get('query')
            genre = self.form.cleaned_data.get('genre')
            year = self.form.cleaned_data.get('release_year')

            if query:
                qs = qs.filter(Q(title__icontains=query) |
                               Q(artist__name__icontains=query))
            if genre:
                qs = qs.filter(genre__icontains=genre)
            if year:
                qs = qs.filter(release_year=year)

        # Сортировка
        sort = self.request.GET.get('sort', 'title')
        sort_fields = {'title': 'title',
                       'year': '-release_year', 'artist': 'artist__name'}
        return qs.order_by(sort_fields.get(sort, 'title'))

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form'] = self.form
        context['sort'] = self.request.GET.get('sort', 'title')
        return context


class SongDetailView(DataMixin, DetailView):
    queryset = Song.objects.select_related('artist')
    template_name = 'songs/detail.html'
    context_object_name = 'song'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = self.object.title
        return context


class StatisticsView(DataMixin, ListView):
    model = Artist
    template_name = 'songs/statistics.html'
    context_object_name = 'stats'
    title = 'Статистика'

    def get_queryset(self):
        return Artist.objects.annotate(songs_count=Count('songs')).order_by('-songs_count')

from django.views.generic import ListView, DetailView, CreateView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import UserPassesTestMixin  # <-- Добавьте это
from homepage.mixins import DataMixin
from .models import Artist
from .forms import ArtistForm


class ArtistListView(DataMixin, ListView):
    queryset = Artist.objects.select_related('label').all().order_by('name')
    template_name = 'artists/list.html'
    context_object_name = 'artists'
    title = 'Артисты'


class ArtistDetailView(DataMixin, DetailView):
    queryset = Artist.objects.select_related('label')
    template_name = 'artists/detail.html'
    context_object_name = 'artist'
    slug_url_kwarg = 'slug'  # Ищем по slug, как настроено в модели

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['songs'] = self.object.songs.all().order_by('-release_year')
        context['title'] = self.object.name
        return context


class ArtistCreateView(UserPassesTestMixin, DataMixin, CreateView):
    model = Artist
    form_class = ArtistForm
    template_name = 'artists/create.html'
    success_url = reverse_lazy('artists:list')
    title = 'Добавить артиста'

    # Метод проверки: пускать только если пользователь - сотрудник (админ)
    def test_func(self):
        return self.request.user.is_staff

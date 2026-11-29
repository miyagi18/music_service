from django.views.generic import ListView, DetailView
from homepage.mixins import DataMixin
from .models import Label


class LabelListView(DataMixin, ListView):
    model = Label
    template_name = 'labels/list.html'
    context_object_name = 'labels'
    title = 'Лейблы'


class LabelDetailView(DataMixin, DetailView):
    model = Label
    template_name = 'labels/detail.html'
    context_object_name = 'label'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Добавляем артистов этого лейбла в контекст
        context['artists'] = self.object.artists.all().order_by('name')
        context['title'] = self.object.name
        return context

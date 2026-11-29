from django.views.generic import TemplateView
from .mixins import DataMixin


class IndexView(DataMixin, TemplateView):
    template_name = 'homepage/index.html'
    title = 'Music Service — Главная'

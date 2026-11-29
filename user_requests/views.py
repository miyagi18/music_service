from django.views.generic import ListView, DetailView, CreateView
from django.urls import reverse_lazy
from django.utils import timezone
from homepage.mixins import DataMixin
from .models import Request, User
from .forms import RequestForm


class RequestListView(DataMixin, ListView):
    queryset = Request.objects.select_related(
        'user', 'found_artist').order_by('-created_at')
    template_name = 'user_requests/list.html'
    context_object_name = 'requests'
    title = 'Заявки на поиск коллектива'


class RequestDetailView(DataMixin, DetailView):
    queryset = Request.objects.select_related('user', 'found_artist')
    template_name = 'user_requests/detail.html'
    context_object_name = 'req'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = f"Заявка #{self.object.id}"
        return context


class RequestCreateView(DataMixin, CreateView):
    model = Request
    form_class = RequestForm
    template_name = 'user_requests/create.html'
    success_url = reverse_lazy('user_requests:list')
    title = 'Оставить заявку'

    def form_valid(self, form):
        # Автоматически заполняем поля, которые не вводит пользователь
        form.instance.status = 'new'
        form.instance.created_at = timezone.now().date()
        return super().form_valid(form)

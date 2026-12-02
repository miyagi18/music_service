from django.contrib import messages
from django.contrib.auth.decorators import login_required, permission_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.utils import timezone
from django.views.decorators.http import require_POST
from django.views.generic import CreateView, DetailView, ListView

from homepage.mixins import DataMixin
from .forms import RequestForm, RequestStatusForm
from .models import Request


class RequestAccessMixin(LoginRequiredMixin):
    """Показывает заявки владельца или все заявки менеджеру."""

    def get_queryset(self):
        queryset = Request.objects.select_related("user", "found_artist")
        if self.request.user.has_perm("user_requests.view_all_requests"):
            return queryset
        return queryset.filter(user=self.request.user)


class RequestListView(RequestAccessMixin, DataMixin, ListView):
    template_name = "user_requests/list.html"
    context_object_name = "requests"
    title = "Мои заявки на поиск коллектива"

    def get_queryset(self):
        return super().get_queryset().order_by("-created_at", "-pk")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.user.has_perm("user_requests.view_all_requests"):
            context["title"] = "Заявки пользователей"
            context["page_heading"] = "Заявки пользователей"
            context["is_request_manager"] = True
        else:
            context["page_heading"] = self.title
            context["is_request_manager"] = False
        return context


class RequestDetailView(RequestAccessMixin, DataMixin, DetailView):
    template_name = "user_requests/detail.html"
    context_object_name = "req"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["title"] = f"Заявка #{self.object.id}"
        context["can_change_status"] = self.request.user.has_perm(
            "user_requests.change_request_status"
        )
        if context["can_change_status"]:
            context["status_form"] = RequestStatusForm(instance=self.object)
        return context


class RequestCreateView(LoginRequiredMixin, DataMixin, CreateView):
    model = Request
    form_class = RequestForm
    template_name = "user_requests/create.html"
    success_url = reverse_lazy("user_requests:list")
    title = "Оставить заявку"

    def form_valid(self, form):
        # Владелец и начальный статус задаются на сервере.
        form.instance.user = self.request.user
        form.instance.status = Request.Status.NEW
        form.instance.created_at = timezone.localdate()
        return super().form_valid(form)


@login_required
@permission_required(
    "user_requests.change_request_status",
    raise_exception=True,
)
@require_POST
def update_request_status(request, pk):
    """Меняет статус любой заявки только для пользователя-менеджера."""
    request_object = get_object_or_404(Request, pk=pk)
    form = RequestStatusForm(request.POST, instance=request_object)

    if form.is_valid():
        form.save()
        messages.success(
            request,
            f"Статус заявки #{request_object.pk} изменён.",
        )
    else:
        messages.error(
            request,
            "Не удалось изменить статус. Проверьте выбранное значение.",
        )

    return redirect("user_requests:detail", pk=request_object.pk)

from django.shortcuts import render, get_object_or_404
from django.utils import timezone
from user_requests.models import Request
from .forms import RequestForm
from django.shortcuts import redirect, render


def requests_list(request):
    # select_related для связей user и found_artist
    requests_qs = Request.objects.select_related(
        'user', 'found_artist').all().order_by('-created_at')
    return render(request, "user_requests/list.html", {"requests": requests_qs})


def request_detail(request, request_id: int):
    req = get_object_or_404(Request.objects.select_related(
        'user', 'found_artist'), pk=request_id)
    return render(request, "user_requests/detail.html", {"req": req})


def create_request(request):
    if request.method == 'POST':
        form = RequestForm(request.POST)
        if form.is_valid():
            req = form.save(commit=False)
            req.status = 'new'
            req.created_at = timezone.now().date()  # <-- Устанавливаем текущую дату!
            req.save()
            return redirect('user_requests:list')
    else:
        form = RequestForm()

    return render(request, 'user_requests/create.html', {'form': form})

from django.urls import path

from .views import (
    RequestCreateView,
    RequestDetailView,
    RequestListView,
    update_request_status,
)

app_name = "user_requests"

urlpatterns = [
    path("", RequestListView.as_view(), name="list"),
    path("create/", RequestCreateView.as_view(), name="create"),
    path("<int:pk>/", RequestDetailView.as_view(), name="detail"),
    path(
        "<int:pk>/status/",
        update_request_status,
        name="update_status",
    ),
]

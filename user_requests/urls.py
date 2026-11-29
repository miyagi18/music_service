from django.urls import path
from .views import RequestListView, RequestDetailView, RequestCreateView

app_name = "user_requests"
urlpatterns = [
    path("", RequestListView.as_view(), name="list"),
    path("create/", RequestCreateView.as_view(), name="create"),
    path("<int:pk>/", RequestDetailView.as_view(), name="detail"),
]

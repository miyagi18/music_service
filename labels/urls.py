from django.urls import path
from .views import LabelListView, LabelDetailView

app_name = "labels"
urlpatterns = [
    path("", LabelListView.as_view(), name="list"),
    path("<int:pk>/", LabelDetailView.as_view(), name="detail"),
]

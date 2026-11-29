from django.urls import path
from .views import SongListView, SongDetailView, StatisticsView

app_name = "songs"
urlpatterns = [
    path("", SongListView.as_view(), name="list"),
    path("statistics/", StatisticsView.as_view(), name="statistics"),
    path("<int:pk>/", SongDetailView.as_view(), name="detail"),
]

from django.urls import path
from .views import ArtistListView, ArtistDetailView, ArtistCreateView

app_name = "artists"
urlpatterns = [
    path("", ArtistListView.as_view(), name="list"),
    path("create/", ArtistCreateView.as_view(), name="create"),
    path("<slug:slug>/", ArtistDetailView.as_view(), name="detail"),
]

from django.urls import path
from . import views

app_name = "artists"

urlpatterns = [
    path("", views.artists, name="list"),
    path("create/", views.create_artist, name="create"),  # <-- Добавили
    path("<slug:slug>/", views.artist_detail, name="detail"),
]

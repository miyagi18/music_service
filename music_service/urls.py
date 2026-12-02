"""Корневая конфигурация URL проекта Music Service."""
from django.contrib import admin
from django.conf import settings
from django.urls import include, path
from django.conf.urls.static import static

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("homepage.urls")),
    path("labels/", include("labels.urls")),
    path("artists/", include("artists.urls")),
    path("songs/", include("songs.urls")),
    path("requests/", include("user_requests.urls")),
    path("users/", include("users.urls")),
]

if settings.DEBUG:
    import debug_toolbar
    urlpatterns += [
        path("__debug__/", include(debug_toolbar.urls)),
    ]

    if settings.DEBUG:
        urlpatterns += static(settings.MEDIA_URL,
                              document_root=settings.MEDIA_ROOT)

from django.conf import settings
from django.db import models

from artists.models import Artist


class RequestQuerySet(models.QuerySet):
    """Кастомный QuerySet для дополнительных методов фильтрации."""

    def active(self):
        """Возвращает активные заявки (Новые и В работе)."""
        return self.filter(
            status__in=[
                self.model.Status.NEW,
                self.model.Status.IN_PROGRESS,
            ]
        )

    def done(self):
        """Возвращает обработанные заявки."""
        return self.filter(status=self.model.Status.DONE)


class RequestManager(models.Manager.from_queryset(RequestQuerySet)):
    """Менеджер, использующий методы RequestQuerySet."""


class Request(models.Model):
    """Заявка пользователя на поиск музыкального коллектива."""

    class Status(models.TextChoices):
        NEW = "new", "Новая"
        IN_PROGRESS = "in_progress", "В работе"
        DONE = "done", "Обработана"
        CANCELLED = "cancelled", "Отменена"

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="requests",
        verbose_name="Пользователь",
    )
    query = models.CharField("Запрос", max_length=255)
    genre = models.CharField("Жанр", max_length=100, blank=True)
    city = models.CharField("Город", max_length=100, blank=True)
    status = models.CharField(
        "Статус",
        max_length=20,
        choices=Status.choices,
        default=Status.NEW,
    )
    created_at = models.DateField("Дата создания", null=True, blank=True)
    found_artist = models.ForeignKey(
        Artist,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="matched_requests",
        verbose_name="Найденный артист",
    )

    objects = RequestManager()

    def __str__(self):
        return f"Заявка #{self.id}: {self.query}"

    class Meta:
        verbose_name = "Заявка"
        verbose_name_plural = "Заявки"
        ordering = ["-created_at"]
        permissions = [
            (
                "view_all_requests",
                "Может просматривать заявки всех пользователей",
            ),
            (
                "change_request_status",
                "Может изменять статус заявок",
            ),
        ]

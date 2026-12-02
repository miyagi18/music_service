from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """Пользователь Music Service с данными, нужными приложению."""

    name = models.CharField("Имя для отображения", max_length=150)
    city = models.CharField("Город", max_length=100, blank=True)

    # username уже является обязательным полем AbstractUser.
    REQUIRED_FIELDS = ["email", "name"]

    def __str__(self) -> str:
        return self.name or self.username

    class Meta:
        verbose_name = "Пользователь"
        verbose_name_plural = "Пользователи"

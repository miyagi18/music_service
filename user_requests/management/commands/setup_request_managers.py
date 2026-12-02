from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from django.core.management.base import BaseCommand, CommandError

from user_requests.models import Request


class Command(BaseCommand):
    help = (
        "Создаёт группу менеджеров заявок и назначает ей права "
        "просмотра всех заявок и изменения их статусов."
    )

    def add_arguments(self, parser):
        parser.add_argument(
            "--username",
            help="Логин существующего пользователя для включения в группу.",
        )

    def handle(self, *args, **options):
        group, created = Group.objects.get_or_create(
            name="Менеджеры заявок"
        )
        content_type = ContentType.objects.get_for_model(Request)
        required_codenames = (
            "view_request",
            "view_all_requests",
            "change_request_status",
        )
        permissions = Permission.objects.filter(
            content_type=content_type,
            codename__in=required_codenames,
        )
        found_codenames = set(permissions.values_list("codename", flat=True))
        missing = set(required_codenames) - found_codenames
        if missing:
            raise CommandError(
                "Не найдены разрешения: " + ", ".join(sorted(missing))
                + ". Сначала выполните python manage.py migrate."
            )

        group.permissions.set(permissions)

        username = options.get("username")
        if username:
            user_model = get_user_model()
            try:
                user = user_model.objects.get(username=username)
            except user_model.DoesNotExist as exc:
                raise CommandError(
                    f"Пользователь с логином {username!r} не найден."
                ) from exc
            user.groups.add(group)
            self.stdout.write(
                self.style.SUCCESS(
                    f"Пользователь {username!r} добавлен в группу менеджеров."
                )
            )

        action = "создана" if created else "обновлена"
        self.stdout.write(
            self.style.SUCCESS(
                f"Группа «Менеджеры заявок» {action}; назначено прав: "
                f"{permissions.count()}."
            )
        )

from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model


class Command(BaseCommand):
    help = "Promote an existing user to Django superuser"

    def handle(self, *args, **options):
        User = get_user_model()

        user = User.objects.get(username="kritisha")
        user.is_staff = True
        user.is_superuser = True
        user.save()

        self.stdout.write(
            self.style.SUCCESS("Admin permissions granted successfully.")
        )

from django.core.management.base import BaseCommand
from django.contrib.auth.models import Permission
from django.contrib.contenttypes.models import ContentType
from django.db import transaction


class Command(BaseCommand):
    help = "Create custom design workflow permissions"

    PERMISSIONS = [
        (
            "change_design_status",
            "Can change design status",
        ),
        (
            "upload_design_file",
            "Can upload design file",
        ),
        (
            "comment_design",
            "Can comment on design",
        ),
        (
            "access_all_designs",
            "Can access all designs and view all data",
        ),
    ]

    @transaction.atomic
    def handle(self, *args, **options):
        # Virtual ContentType: no actual Django model required.
        content_type, _ = ContentType.objects.get_or_create(
            app_label="designworkflow",
            model="designworkflow",
        )

        created_count = 0
        updated_count = 0

        for codename, name in self.PERMISSIONS:
            permission, created = Permission.objects.update_or_create(
                content_type=content_type,
                codename=codename,
                defaults={
                    "name": name,
                },
            )

            if created:
                created_count += 1
                self.stdout.write(
                    self.style.SUCCESS(f"Created: {permission}")
                )
            else:
                updated_count += 1
                self.stdout.write(
                    self.style.WARNING(f"Exists: {permission}")
                )

        self.stdout.write("")
        self.stdout.write(
            self.style.SUCCESS(
                f"Done! Created: {created_count}, "
                f"Updated/Existing: {updated_count}"
            )
        )

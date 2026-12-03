
from django.core.management.base import BaseCommand
from django.db import transaction

from services.order.models import Order
from services.task_tracer.models import TaskTracer


class Command(BaseCommand):
    help = "Populate missing TaskTracer for konveksi orders."

    @transaction.atomic
    def handle(self, *args, **options):
        orders = (
            Order.objects
            .filter(order_type="konveksi")
            .select_related("created_by")
            .order_by("created")
        )

        created_count = 0
        skipped_count = 0

        for order in orders.iterator():
            _, created = TaskTracer.objects.get_or_create(
                order=order,
                defaults={
                    "created_by": order.created_by,
                    "time_sla": 0,
                },
            )

            if created:
                created_count += 1
                self.stdout.write(
                    self.style.SUCCESS(
                        f"Created TaskTracer for Order: {order}"
                    )
                )
            else:
                skipped_count += 1

        self.stdout.write("")
        self.stdout.write(
            self.style.SUCCESS(
                f"Successfully populated TaskTracer.\n"
                f"Created: {created_count}\n"
                f"Skipped: {skipped_count}"
            )
        )

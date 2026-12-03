from django.db.models import F, Prefetch, Window
from django.db.models.functions import RowNumber

from core.common.viewsets import BaseViewSet
from services.deposit.models import Deposit
from services.order.models import Order
from services.task_tracer.models import TaskTracer

from .filtersets import TaskTracerOrderFilterSet
from .serializers import TaskTracerOrderListSerializer


class TaskTracerViewSet(BaseViewSet):
    required_module_code = "task-tracer"
    my_tags = ["Task Tracers"]

    queryset = (
        Order.objects
        .select_related(
            "customer",
            "created_by",
        )
        .annotate(
            order_sequence=Window(
                expression=RowNumber(),
                partition_by=[F("customer_id")],
                order_by=[
                    F("created").asc(),
                    F("pk").asc(),
                ],
            ),
        )
        .prefetch_related(
            "order_forms",
            Prefetch(
                "deposits",
                queryset=Deposit.objects.prefetch_related("invoice"),
            ),
            Prefetch(
                "task_tracers",
                queryset=TaskTracer.objects.select_related(
                    "assignee",
                    "approved_by",
                    "created_by",
                ),
            ),
        )
        .order_by("-created")
    )

    lookup_field = "subid"
    serializer_class = TaskTracerOrderListSerializer
    filterset_class = TaskTracerOrderFilterSet

    search_fields = [
        "identifier",
        "order_number",
        "customer__name",
        "customer__phone",
        "created_by__username",
    ]

    def get_required_perms(self):
        return []
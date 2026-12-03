from django.db import transaction
from django.db.models import (
    Count,
    F,
    OuterRef,
    Prefetch,
    Q,
    Subquery,
)
from rest_framework.parsers import (
    JSONParser,
    FormParser,
    MultiPartParser,
)

from rest_framework import status
from rest_framework.response import Response

from core.common.viewsets import BaseViewSet
from services.order.models import Order
from services.task_tracer.models import TaskTracer
from .filtersets import TaskTracerFilterSet

from .serializers import (
    TaskTracerSerializer,
    TaskTracerPatchSerializer,
)


class TaskTracerViewSet(BaseViewSet):
    required_module_code = "task-tracer"
    my_tags = ["Task Tracers"]

    http_method_names = [
        "get",
        "patch",
        "head",
        "options",
    ]

    parser_classes = [
        JSONParser,
        MultiPartParser,
        FormParser,
    ]
    
    filterset_class = TaskTracerFilterSet

    lookup_field = "subid"

    queryset = (
        TaskTracer.objects
        .select_related(
            "order",
            "order__customer",
            "order__created_by",
            "assignee",
            "approved_by",
            "created_by",
        )
        .prefetch_related(
            "order__order_forms",
            "order__deposits__invoice",
        )
        .annotate(
            order_sequence=Subquery(
                Order.objects
                .filter(customer_id=OuterRef("order__customer_id"))
                .filter(
                    Q(created__lt=OuterRef("order__created"))
                    | Q(
                        created=OuterRef("order__created"),
                        pk__lte=OuterRef("order_id"),
                    )
                )
                .order_by()
                .values("customer_id")
                .annotate(sequence=Count("pk"))
                .values("sequence")[:1]
            )
        )
        .order_by("-order__created")
    )

    serializer_class = TaskTracerSerializer

    def get_serializer_class(self):
        if self.action == "partial_update":
            return TaskTracerPatchSerializer

        return TaskTracerSerializer

    def get_required_perms(self):
        return []

    @transaction.atomic
    def partial_update(self, request, *args, **kwargs):
        instance = self.get_object()

        serializer = self.get_serializer(
            instance,
            data=request.data,
            partial=True,
        )

        serializer.is_valid(raise_exception=True)
        serializer.save()

        # Gunakan serializer GET agar nested order dan user tetap tampil.
        response_serializer = TaskTracerSerializer(
            serializer.instance,
            context=self.get_serializer_context(),
        )

        return Response(
            response_serializer.data,
            status=status.HTTP_200_OK,
        )
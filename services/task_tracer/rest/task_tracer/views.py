from django.db.models import F, Prefetch, Window
from django.db.models.functions import RowNumber

from rest_framework import status
from rest_framework.exceptions import NotFound
from rest_framework.parsers import JSONParser, FormParser, MultiPartParser
from rest_framework.response import Response
from django.db import transaction
from rest_framework.exceptions import ValidationError

from core.common.viewsets import BaseViewSet
from services.deposit.models import Deposit
from services.order.models import Order
from services.task_tracer.models import TaskTracer

from .filtersets import TaskTracerOrderFilterSet
from .serializers import (
    TaskTracerOrderListSerializer,
    TaskTracerPatchSerializer,
)


class TaskTracerViewSet(BaseViewSet):
    required_module_code = "pesanan"
    my_tags = ["Task Tracers"]

    # Only GET and PATCH are allowed.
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

    queryset = (
        Order.objects
        .select_related(
            "customer",
            "created_by",
            "task_tracer",
            "task_tracer__assignee",
            "task_tracer__approved_by",
            "task_tracer__created_by",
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
            "deposits__invoice",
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

    def get_serializer_class(self):
        if self.action == "partial_update":
            return TaskTracerPatchSerializer

        return TaskTracerOrderListSerializer

    def get_required_perms(self):
        # if self.action == "partial_update":
        #     return ["task_tracer.change_task_tracer"]

        return []

    @transaction.atomic
    def partial_update(self, request, *args, **kwargs):
        # 1. Cari Order berdasarkan subid
        order = self.get_object()

        # 2. Validasi payload sebelum melakukan INSERT / UPDATE
        serializer = self.get_serializer(
            data=request.data,
            partial=True,
        )
        serializer.is_valid(raise_exception=True)

        validated_data = serializer.validated_data

        # 3. Pastikan field wajib tersedia ketika membuat record baru
        time_sla_field = TaskTracer._meta.get_field("time_sla")

        if (
            "time_sla" not in validated_data
            and not time_sla_field.has_default()
        ):
            raise ValidationError({
                "time_sla": [
                    "Field ini wajib diisi ketika Task Tracer pertama kali dibuat."
                ]
            })

        # 4. Buat TaskTracer otomatis jika belum ada
        task_tracer, created = TaskTracer.objects.get_or_create(
            order=order,
            defaults={
                "created_by": request.user,
                **validated_data,
            },
        )

        # 5. Jika sudah ada, update record yang ditemukan
        if not created:
            serializer = self.get_serializer(
                task_tracer,
                data=request.data,
                partial=True,
            )
            serializer.is_valid(raise_exception=True)
            serializer.save()

            task_tracer = serializer.instance

        # 6. Response menggunakan serializer output
        response_serializer = self.get_serializer(task_tracer)

        return Response(
            response_serializer.data,
            status=(
                status.HTTP_201_CREATED
                if created
                else status.HTTP_200_OK
            ),
        )
from datetime import timedelta

from django.db import transaction
from core.common.viewsets import BaseViewSet
from rest_framework.exceptions import PermissionDenied

from services.designer_daily_report.models import DesignerDailyReport
from services.designer_daily_report.rest.designer_daily_report.serializers import (
    DesignerDailyReportSerializer,
)
from services.designer_daily_report.rest.designer_daily_report.filtersets import (
    DesignerDailyReportFilterSet,
)

from django.db.models import Count
from django.utils.dateparse import parse_date

from rest_framework.exceptions import ValidationError
from rest_framework.response import Response


class DesignerDailyReportViewSet(BaseViewSet):
    queryset = DesignerDailyReport.objects.all()
    serializer_class = DesignerDailyReportSerializer
    filterset_class = DesignerDailyReportFilterSet

    lookup_field = "subid"
    lookup_url_kwarg = "pk"

    def get_queryset(self):
        queryset = (
            super()
            .get_queryset()
            .select_related("created_by")
            .prefetch_related("images")
        )

        scope = self.request.query_params.get("scope", "mine")

        if scope == "mine":
            queryset = queryset.filter(
                created_by=self.request.user,
            )
        elif scope == "all":
            pass
        else:
            queryset = queryset.none()

        return queryset.order_by("-date", "-created")

    def get_object(self):
        instance = super().get_object()

        if self.action in ["update", "partial_update", "destroy"]:
            if instance.created_by_id != self.request.user.pk:
                raise PermissionDenied(
                    "Kamu tidak memiliki akses untuk mengubah laporan ini."
                )

        return instance

    @transaction.atomic
    def create(self, request, *args, **kwargs):
        return super().create(request, *args, **kwargs)

    @transaction.atomic
    def update(self, request, *args, **kwargs):
        return super().update(request, *args, **kwargs)

    @transaction.atomic
    def partial_update(self, request, *args, **kwargs):
        return super().partial_update(request, *args, **kwargs)

    @transaction.atomic
    def destroy(self, request, *args, **kwargs):
        return super().destroy(request, *args, **kwargs)
    
    def calendar(self, request, *args, **kwargs):
        date_from = request.query_params.get("date_from")
        date_to = request.query_params.get("date_to")

        if not date_from or not date_to:
            raise ValidationError({
                "date": "date_from dan date_to wajib diisi."
            })

        start_date = parse_date(date_from)
        end_date = parse_date(date_to)

        if not start_date or not end_date:
            raise ValidationError({
                "date": "Format tanggal harus YYYY-MM-DD."
            })

        if start_date > end_date:
            raise ValidationError({
                "date_to": "date_to tidak boleh lebih awal dari date_from."
            })

        queryset = self.filter_queryset(self.get_queryset())

        report_counts = {
            item["date"]: item["total"]
            for item in (
                queryset
                .filter(date__range=[start_date, end_date])
                .values("date")
                .annotate(total=Count("pk"))
            )
        }

        results = []
        current_date = start_date

        while current_date <= end_date:
            results.append({
                "date": current_date,
                "total": report_counts.get(current_date, 0),
            })
            current_date += timedelta(days=1)

        return Response(results)
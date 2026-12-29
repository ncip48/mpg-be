import django_filters
from django.db.models import Q

from services.designer_daily_report.models import DesignerDailyReport


class DesignerDailyReportFilterSet(django_filters.FilterSet):
    date = django_filters.DateFilter(
        field_name="date",
    )

    date_from = django_filters.DateFilter(
        field_name="date",
        lookup_expr="gte",
    )

    date_to = django_filters.DateFilter(
        field_name="date",
        lookup_expr="lte",
    )

    created_by = django_filters.CharFilter(
        field_name="created_by__subid",
    )

    search = django_filters.CharFilter(
        method="filter_search",
    )

    class Meta:
        model = DesignerDailyReport
        fields = [
            "date",
            "date_from",
            "date_to",
            "created_by",
        ]

    def filter_search(self, queryset, name, value):
        return queryset.filter(
            Q(title__icontains=value)
            | Q(description__icontains=value)
            | Q(created_by__first_name__icontains=value)
            | Q(created_by__last_name__icontains=value)
        ).distinct()
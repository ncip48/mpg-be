import django_filters

from services.task_tracer.models import TaskTracer


class TaskTracerFilterSet(django_filters.FilterSet):
    search = django_filters.CharFilter(method="filter_search")

    order_type = django_filters.ChoiceFilter(
        field_name="order__order_type",
        choices=[
            ("konveksi", "Konveksi"),
            ("marketplace", "Marketplace"),
        ],
    )

    progress = django_filters.ChoiceFilter(
        field_name="progress",
        choices=TaskTracer.PROGRESS_CHOICES,
    )

    class Meta:
        model = TaskTracer
        fields = [
            "order_type",
            "progress",
            "status",
        ]

    def filter_search(self, queryset, name, value):
        from django.db.models import Q

        return queryset.filter(
            Q(order__identifier__icontains=value)
            | Q(order__order_number__icontains=value)
            | Q(order__customer__name__icontains=value)
            | Q(order__customer__phone__icontains=value)
            | Q(order__created_by__username__icontains=value)
        ).distinct()
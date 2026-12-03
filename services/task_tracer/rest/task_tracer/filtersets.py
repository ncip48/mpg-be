import django_filters

from services.task_tracer.models import TaskTracer


class TaskTracerFilterSet(django_filters.FilterSet):
    progress = django_filters.NumberFilter(
        field_name="progress",
        lookup_expr="exact",
    )

    class Meta:
        model = TaskTracer
        fields = [
            "progress",
        ]
import django_filters
from django.db.models import Q

from services.designer_ez_official_design.models import (
    DesignerEZOfficialDesign,
)


class DesignerEZOfficialDesignFilterSet(django_filters.FilterSet):
    search = django_filters.CharFilter(
        method="filter_search"
    )

    collection = django_filters.CharFilter(
        field_name="collection__subid",
        lookup_expr="exact",
    )

    status = django_filters.ChoiceFilter(
        choices=DesignerEZOfficialDesign.Status.choices,
    )

    progress = django_filters.ChoiceFilter(
        choices=DesignerEZOfficialDesign.Progress.choices,
    )

    created_from = django_filters.DateFilter(
        field_name="created",
        lookup_expr="date__gte",
    )

    created_to = django_filters.DateFilter(
        field_name="created",
        lookup_expr="date__lte",
    )

    def filter_search(self, queryset, name, value):
        return queryset.filter(
            Q(name__icontains=value)
            | Q(collection__name__icontains=value)
        )

    class Meta:
        model = DesignerEZOfficialDesign
        fields = [
            "collection",
            "status",
            "progress",
            "created_from",
            "created_to",
        ]
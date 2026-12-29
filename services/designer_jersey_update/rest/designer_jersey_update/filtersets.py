
import django_filters
from django.db.models import Q

from services.designer_jersey_update.models import DesignerJerseyUpdate


class DesignerJerseyUpdateFilterSet(django_filters.FilterSet):
    search = django_filters.CharFilter(method="filter_search")

    release_date_from = django_filters.DateFilter(
        field_name="release_date",
        lookup_expr="gte",
    )

    release_date_to = django_filters.DateFilter(
        field_name="release_date",
        lookup_expr="lte",
    )

    class Meta:
        model = DesignerJerseyUpdate
        fields = [
            "release_date_from",
            "release_date_to",
        ]

    def filter_search(self, queryset, name, value):
        return queryset.filter(
            Q(name__icontains=value)
            | Q(updates__icontains=value)
        )

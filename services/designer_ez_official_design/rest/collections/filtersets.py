import django_filters

from services.designer_ez_official_design.models import (
    DesignerJerseyCollection,
)


class DesignerJerseyCollectionFilterSet(django_filters.FilterSet):
    search = django_filters.CharFilter(
        field_name="name",
        lookup_expr="icontains",
    )

    class Meta:
        model = DesignerJerseyCollection
        fields = ["search"]
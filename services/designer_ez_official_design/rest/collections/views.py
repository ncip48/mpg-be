from django.db import transaction
from django.db.models import Count

from core.common.viewsets import BaseViewSet

from services.designer_ez_official_design.models import (
    DesignerJerseyCollection,
)

from .serializers import DesignerJerseyCollectionSerializer
from .filtersets import DesignerJerseyCollectionFilterSet


class DesignerJerseyCollectionViewSet(BaseViewSet):
    queryset = DesignerJerseyCollection.objects.all()
    serializer_class = DesignerJerseyCollectionSerializer
    filterset_class = DesignerJerseyCollectionFilterSet
    lookup_field = "subid"

    def get_queryset(self):
        return (
            super()
            .get_queryset()
            .annotate(
                design_count=Count("designs", distinct=True)
            )
            .order_by("name")
        )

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
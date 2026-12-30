from django.db import transaction
from django.db.models import Prefetch

from core.common.viewsets import BaseViewSet

from services.designer_ez_official_design.models import (
    DesignerEZOfficialDesign,
    DesignerEZOfficialDesignFile,
)

from .serializers import DesignerEZOfficialDesignSerializer
from .filtersets import DesignerEZOfficialDesignFilterSet


class DesignerEZOfficialDesignViewSet(BaseViewSet):
    queryset = DesignerEZOfficialDesign.objects.all()
    serializer_class = DesignerEZOfficialDesignSerializer
    filterset_class = DesignerEZOfficialDesignFilterSet
    lookup_field = "subid"

    def get_queryset(self):
        return (
            super()
            .get_queryset()
            .select_related(
                "collection",
                "created_by",
            )
            .prefetch_related(
                Prefetch(
                    "files",
                    queryset=DesignerEZOfficialDesignFile.objects.order_by(
                        "created",
                        "pk",
                    ),
                    to_attr="ordered_files",
                )
            )
            .order_by("-created", "-pk")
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
        instance = self.get_object()

        files = list(instance.files.all())

        for design_file in files:
            storage = design_file.file.storage
            file_name = design_file.file.name

            design_file.delete()

            transaction.on_commit(
                lambda storage=storage, file_name=file_name: (
                    storage.delete(file_name)
                )
            )

        instance.delete()

        return self.response_class(
            status=204
        )

from rest_framework import serializers

from core.common.serializers import BaseModelSerializer
from services.designer_ez_official_design.models import (
    DesignerJerseyCollection,
)


class DesignerJerseyCollectionSerializer(BaseModelSerializer):
    design_count = serializers.IntegerField(read_only=True, default=0)

    class Meta:
        model = DesignerJerseyCollection
        fields = [
            "pk",
            "name",
            "design_count",
            "created",
            "updated",
        ]
        read_only_fields = [
            "pk",
            "design_count",
            "created",
            "updated",
        ]

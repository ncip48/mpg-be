from rest_framework import serializers

from core.common.serializers import BaseModelSerializer
from services.account.models import User
from services.account.rest.user.serializers import UserSerializerSimple
from services.task_tracer.models import TaskTracerAssignment


class TaskTracerAssignmentSerializer(BaseModelSerializer):
    designer = serializers.SlugRelatedField(
        slug_field="subid",
        queryset=User.objects.all(),
        write_only=True,
        required=True,
    )

    designer_detail = UserSerializerSimple(
        source="designer",
        read_only=True,
    )

    created_by = UserSerializerSimple(read_only=True)

    class Meta:
        model = TaskTracerAssignment
        fields = [
            "pk",
            "design",
            "designer",
            "designer_detail",
            "description",
            "created_by",
            "created",
            "updated",
        ]

        read_only_fields = [
            "pk",
            "created_by",
            "created",
            "updated",
        ]
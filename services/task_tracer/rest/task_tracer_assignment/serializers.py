from rest_framework import serializers

from core.common.serializers import BaseModelSerializer
from services.account.models import User
from services.account.rest.user.serializers import UserSerializerSimple
from services.task_tracer.models import TaskTracerAssignment


class TaskTracerAssignmentSerializer(BaseModelSerializer):
    designer = serializers.SlugRelatedField(
        slug_field="subid",
        queryset=User.objects.all(),
        many=True,
        required=True,
        write_only=True,
    )

    created_by = UserSerializerSimple(read_only=True)

    class Meta:
        model = TaskTracerAssignment
        fields = [
            "pk",
            "design",
            "designer",
            "description",
            "created_by",
            "created",
            "updated",
        ]

        read_only_fields = [
            "pk",
            "designer",
            "created_by",
            "created",
            "updated",
        ]
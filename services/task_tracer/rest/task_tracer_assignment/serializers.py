from rest_framework import serializers

from core.common.serializers import BaseModelSerializer
from services.account.models import User
from services.account.rest.user.serializers import UserSerializerSimple
from services.task_tracer.models import TaskTracerAssignment


class TaskTracerAssignmentSerializer(BaseModelSerializer):
    designer = serializers.SlugRelatedField(
        slug_field="subid",
        queryset=User.objects.all(),
        required=True,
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
            "created_by",
            "created",
            "updated",
        ]

    def to_representation(self, instance):
        representation = super().to_representation(instance)

        representation["designer"] = UserSerializerSimple(
            instance.designer,
            context=self.context,
        ).data if instance.designer else None

        return representation
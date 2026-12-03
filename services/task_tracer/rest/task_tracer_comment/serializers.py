from rest_framework import serializers

from core.common.serializers import BaseModelSerializer
from services.account.rest.user.serializers import UserSerializerSimple
from services.task_tracer.models import TaskTracerComment


class TaskTracerCommentSerializer(BaseModelSerializer):
    created_by = UserSerializerSimple(read_only=True)

    class Meta:
        model = TaskTracerComment
        fields = [
            "pk",
            "comment",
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

from rest_framework import serializers

from core.common.serializers import BaseModelSerializer
from services.account.models import User
from services.account.rest.user.serializers import UserSerializerSimple
from services.designer_jersey_update.models import (
    DesignerJerseyUpdate,
    DesignerJerseyUpdateFile,
    DesignerJerseyUpdateTask,
)


class DesignerJerseyUpdateFileSerializer(BaseModelSerializer):
    class Meta:
        model = DesignerJerseyUpdateFile
        fields = [
            "pk",
            "file",
            "created",
        ]
        read_only_fields = [
            "pk",
            "created",
        ]


class DesignerJerseyUpdateTaskSerializer(BaseModelSerializer):
    class Meta:
        model = DesignerJerseyUpdateTask
        fields = [
            "pk",
            "task",
            "is_completed",
            "created",
            "updated",
        ]
        read_only_fields = [
            "pk",
            "created",
            "updated",
        ]


class DesignerJerseyUpdateSerializer(BaseModelSerializer):
    created_by = UserSerializerSimple(read_only=True)
    files = DesignerJerseyUpdateFileSerializer(many=True, read_only=True)
    tasks = DesignerJerseyUpdateTaskSerializer(many=True, read_only=True)

    task_total = serializers.IntegerField(read_only=True)
    task_completed = serializers.IntegerField(read_only=True)
    progress = serializers.SerializerMethodField()

    class Meta:
        model = DesignerJerseyUpdate
        fields = [
            "pk",
            "name",
            "release_date",
            "updates",
            "files",
            "tasks",
            "task_total",
            "task_completed",
            "progress",
            "created_by",
            "created",
            "updated",
        ]
        read_only_fields = [
            "pk",
            "files",
            "tasks",
            "task_total",
            "task_completed",
            "progress",
            "created_by",
            "created",
            "updated",
        ]

    def get_progress(self, obj):
        total = getattr(obj, "_task_total", 0)
        completed = getattr(obj, "_task_completed", 0)

        if not total:
            return None

        return {
            "completed": completed,
            "total": total,
        }


class DesignerJerseyUpdateCreateSerializer(BaseModelSerializer):
    class Meta:
        model = DesignerJerseyUpdate
        fields = [
            "pk",
            "name",
            "release_date",
            "updates",
        ]
        read_only_fields = ["pk"]


class DesignerJerseyUpdateFileCreateSerializer(BaseModelSerializer):
    file = serializers.FileField()

    class Meta:
        model = DesignerJerseyUpdateFile
        fields = [
            "pk",
            "file",
            "created",
        ]
        read_only_fields = [
            "pk",
            "created",
        ]


class DesignerJerseyUpdateTaskCreateSerializer(BaseModelSerializer):
    class Meta:
        model = DesignerJerseyUpdateTask
        fields = [
            "pk",
            "task",
            "is_completed",
            "created",
            "updated",
        ]
        read_only_fields = [
            "pk",
            "created",
            "updated",
        ]

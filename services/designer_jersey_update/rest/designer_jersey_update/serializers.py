
from django.db import transaction
from django.core.files.storage import default_storage
from django.db.models import Count, Q
from rest_framework import serializers

from core.common.serializers import BaseModelSerializer
from services.account.rest.user.serializers import UserSerializerSimple
from services.designer_jersey_update.models import (
    DesignerJerseyUpdate,
    DesignerJerseyUpdateFile,
    DesignerJerseyUpdateTask,
)
import json


class DesignerJerseyUpdateFileSerializer(BaseModelSerializer):
    class Meta:
        model = DesignerJerseyUpdateFile
        fields = ["pk", "file", "created"]
        read_only_fields = fields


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
        read_only_fields = ["pk", "created", "updated"]


class DesignerJerseyUpdateSerializer(BaseModelSerializer):
    created_by = UserSerializerSimple(read_only=True)

    files = DesignerJerseyUpdateFileSerializer(
        many=True,
        read_only=True,
    )

    tasks = serializers.JSONField(
        write_only=True,
        required=False,
    )

    progress = serializers.SerializerMethodField()

    new_files = serializers.ListField(
        child=serializers.FileField(),
        write_only=True,
        required=False,
    )

    deleted_files = serializers.ListField(
        child=serializers.CharField(),
        write_only=True,
        required=False,
    )

    class Meta:
        model = DesignerJerseyUpdate
        fields = [
            "pk",
            "name",
            "release_date",
            "updates",
            "created_by",
            "created",
            "updated",
            "files",
            "new_files",
            "deleted_files",
            "tasks",
            "progress",
        ]
        read_only_fields = [
            "pk",
            "created_by",
            "created",
            "updated",
            "files",
            "progress",
        ]

    def validate_tasks(self, value):
        if self.instance is not None:
            raise serializers.ValidationError(
                "Task dikelola melalui endpoint task tersendiri."
            )

        if not isinstance(value, list):
            raise serializers.ValidationError(
                "Tasks harus berupa JSON array."
            )

        serializer = DesignerJerseyUpdateTaskSerializer(
            data=value,
            many=True,
            context=self.context,
        )

        serializer.is_valid(raise_exception=True)

        return serializer.validated_data

    def get_progress(self, instance):
        total = getattr(instance, "task_total", None)
        completed = getattr(instance, "task_completed", None)

        if total is None or completed is None:
            result = instance.tasks.aggregate(
                total=Count("pk"),
                completed=Count(
                    "pk",
                    filter=Q(is_completed=True),
                ),
            )
            total = result["total"]
            completed = result["completed"]

        if total == 0:
            return None

        return {
            "completed": completed,
            "total": total,
        }

    @transaction.atomic
    def create(self, validated_data):
        new_files = validated_data.pop("new_files", [])
        validated_data.pop("deleted_files", None)
        tasks_data = validated_data.pop("tasks", [])

        request = self.context.get("request")

        instance = DesignerJerseyUpdate.objects.create(
            created_by=request.user if request else None,
            **validated_data,
        )

        # Simpan semua file.
        for file in new_files:
            DesignerJerseyUpdateFile.objects.create(
                update=instance,
                file=file,
            )

        # Simpan semua task awal.
        for task_data in tasks_data:
            DesignerJerseyUpdateTask.objects.create(
                update=instance,
                **task_data,
            )

        return instance

    @transaction.atomic
    def update(self, instance, validated_data):
        new_files = validated_data.pop("new_files", [])
        deleted_files = validated_data.pop("deleted_files", [])

        if deleted_files:
            files_to_delete = instance.files.filter(
                subid__in=deleted_files,
            )

            found_ids = set(
                files_to_delete.values_list("subid", flat=True)
            )

            invalid_ids = set(deleted_files) - found_ids

            if invalid_ids:
                raise serializers.ValidationError({
                    "deleted_files": [
                        f"File tidak ditemukan: {', '.join(invalid_ids)}"
                    ]
                })

            for file_instance in files_to_delete:
                storage = file_instance.file.storage
                file_path = file_instance.file.name

                file_instance.delete()

                if file_path:
                    transaction.on_commit(
                        lambda s=storage, p=file_path: s.delete(p)
                    )

        for attr, value in validated_data.items():
            setattr(instance, attr, value)

        instance.save()

        for file in new_files:
            DesignerJerseyUpdateFile.objects.create(
                update=instance,
                file=file,
            )

        return instance

    def to_representation(self, instance):
        representation = super().to_representation(instance)

        representation["tasks"] = DesignerJerseyUpdateTaskSerializer(
            instance.tasks.all(),
            many=True,
            context=self.context,
        ).data

        return representation


from django.db import transaction
from django.core.files.storage import default_storage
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

    tasks = DesignerJerseyUpdateTaskSerializer(
        many=True,
        read_only=True,
    )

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

    progress = serializers.SerializerMethodField()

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
            "tasks",
            "progress",
        ]

    def get_progress(self, instance):
        total = instance.tasks.count()

        if total == 0:
            return None

        completed = instance.tasks.filter(
            is_completed=True
        ).count()

        return {
            "completed": completed,
            "total": total,
        }

    @transaction.atomic
    def create(self, validated_data):
        new_files = validated_data.pop("new_files", [])
        validated_data.pop("deleted_files", None)

        request = self.context.get("request")

        instance = DesignerJerseyUpdate.objects.create(
            created_by=request.user if request else None,
            **validated_data,
        )

        for file in new_files:
            DesignerJerseyUpdateFile.objects.create(
                update=instance,
                file=file,
            )

        return instance

    @transaction.atomic
    def update(self, instance, validated_data):
        new_files = validated_data.pop("new_files", [])
        deleted_files = validated_data.pop("deleted_files", [])

        # Validasi semua file yang akan dihapus harus milik update ini.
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
                file_path = file_instance.file.name

                file_instance.delete()

                # Hapus file fisik setelah transaksi database berhasil.
                if file_path:
                    transaction.on_commit(
                        lambda path=file_path: default_storage.delete(path)
                    )

        # Update field utama.
        for attr, value in validated_data.items():
            setattr(instance, attr, value)

        instance.save()

        # Tambahkan file baru.
        for file in new_files:
            DesignerJerseyUpdateFile.objects.create(
                update=instance,
                file=file,
            )

        return instance

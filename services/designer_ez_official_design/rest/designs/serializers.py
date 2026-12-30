
import os

from django.db import transaction
from django.db.models import Count, Q
from rest_framework import serializers

from core.common.serializers import BaseModelSerializer

from services.designer_ez_official_design.models import (
    DesignerEZOfficialDesign,
    DesignerEZOfficialDesignFile,
    DesignerJerseyCollection,
)


IMAGE_EXTENSIONS = {
    ".jpg",
    ".jpeg",
    ".png",
    ".webp",
    ".gif",
}


class DesignerEZOfficialDesignFileSerializer(BaseModelSerializer):
    filename = serializers.SerializerMethodField()
    extension = serializers.SerializerMethodField()
    is_image = serializers.SerializerMethodField()

    class Meta:
        model = DesignerEZOfficialDesignFile
        fields = [
            "pk",
            "file",
            "filename",
            "extension",
            "is_image",
            "created",
        ]
        read_only_fields = fields

    def get_filename(self, instance):
        return os.path.basename(instance.file.name)

    def get_extension(self, instance):
        return os.path.splitext(instance.file.name)[1].lower()

    def get_is_image(self, instance):
        return self.get_extension(instance) in IMAGE_EXTENSIONS


class DesignerEZOfficialDesignSerializer(BaseModelSerializer):
    collection = serializers.SlugRelatedField(
        slug_field="subid",
        queryset=DesignerJerseyCollection.objects.all(),
        required=False,
        allow_null=True,
    )

    collection_name = serializers.CharField(
        source="collection.name",
        read_only=True,
        default=None,
    )

    files = DesignerEZOfficialDesignFileSerializer(
        many=True,
        read_only=True,
    )

    new_files = serializers.ListField(
        child=serializers.FileField(),
        write_only=True,
        required=False,
        allow_empty=True,
    )

    deleted_files = serializers.ListField(
        child=serializers.CharField(),
        write_only=True,
        required=False,
        allow_empty=True,
    )

    cover = serializers.SerializerMethodField()

    progress_display = serializers.CharField(
        source="get_progress_display",
        read_only=True,
    )

    status_display = serializers.CharField(
        source="get_status_display",
        read_only=True,
    )

    class Meta:
        model = DesignerEZOfficialDesign
        fields = [
            "pk",
            "name",
            "collection",
            "collection_name",
            "progress",
            "progress_display",
            "status",
            "status_display",
            "files",
            "cover",
            "new_files",
            "deleted_files",
            "created_by",
            "created",
            "updated",
        ]
        read_only_fields = [
            "pk",
            "created_by",
            "created",
            "updated",
            "files",
            "cover",
            "collection_name",
            "progress_display",
            "status_display",
        ]

    def validate_new_files(self, files):
        for file in files:
            extension = os.path.splitext(file.name)[1].lower()

            if extension not in IMAGE_EXTENSIONS and extension != ".cdr":
                raise serializers.ValidationError(
                    f"Format file {file.name} tidak didukung. "
                    "Gunakan JPG, PNG, WebP, GIF, atau CDR."
                )

        return files

    def validate_deleted_files(self, value):
        if len(value) != len(set(value)):
            raise serializers.ValidationError(
                "File yang akan dihapus tidak boleh duplikat."
            )

        return value

    def get_cover(self, instance):
        files = getattr(instance, "ordered_files", None)

        if files is None:
            files = instance.files.all()

        for design_file in files:
            extension = os.path.splitext(
                design_file.file.name
            )[1].lower()

            if extension in IMAGE_EXTENSIONS:
                request = self.context.get("request")
                file_url = design_file.file.url

                if request:
                    file_url = request.build_absolute_uri(file_url)

                return {
                    "pk": design_file.subid,
                    "url": file_url,
                    "filename": os.path.basename(
                        design_file.file.name
                    ),
                }

        return None

    def validate(self, attrs):
        deleted_files = attrs.get("deleted_files", [])

        if deleted_files and self.instance is None:
            raise serializers.ValidationError({
                "deleted_files": (
                    "File hanya bisa dihapus ketika mengubah desain."
                )
            })

        return attrs

    @transaction.atomic
    def create(self, validated_data):
        new_files = validated_data.pop("new_files", [])
        validated_data.pop("deleted_files", None)

        request = self.context.get("request")

        instance = DesignerEZOfficialDesign.objects.create(
            created_by=request.user if request else None,
            **validated_data,
        )

        for file in new_files:
            DesignerEZOfficialDesignFile.objects.create(
                design=instance,
                file=file,
            )

        return instance

    @transaction.atomic
    def update(self, instance, validated_data):
        new_files = validated_data.pop("new_files", [])
        deleted_files = validated_data.pop("deleted_files", [])

        if deleted_files:
            existing_files = list(
                instance.files.filter(
                    subid__in=deleted_files
                )
            )

            existing_subids = {
                design_file.subid
                for design_file in existing_files
            }

            missing_subids = set(deleted_files) - existing_subids

            if missing_subids:
                raise serializers.ValidationError({
                    "deleted_files": (
                        "Beberapa file tidak ditemukan pada desain ini: "
                        + ", ".join(sorted(missing_subids))
                    )
                })

            for design_file in existing_files:
                storage = design_file.file.storage
                file_name = design_file.file.name

                design_file.delete()

                transaction.on_commit(
                    lambda storage=storage, file_name=file_name: (
                        storage.delete(file_name)
                    )
                )

        for attr, value in validated_data.items():
            setattr(instance, attr, value)

        if validated_data:
            instance.save()

        for file in new_files:
            DesignerEZOfficialDesignFile.objects.create(
                design=instance,
                file=file,
            )

        return instance

    def to_representation(self, instance):
        representation = super().to_representation(instance)

        representation["files"] = (
            DesignerEZOfficialDesignFileSerializer(
                instance.files.all(),
                many=True,
                context=self.context,
            ).data
        )

        return representation

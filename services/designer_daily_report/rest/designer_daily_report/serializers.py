from django.db import transaction
from rest_framework import serializers

from core.common.serializers import BaseModelSerializer
from services.account.rest.user.serializers import UserSerializerSimple
from services.designer_daily_report.models import (
    DesignerDailyReport,
    DesignerDailyReportImage,
)


class DesignerDailyReportImageSerializer(BaseModelSerializer):
    class Meta:
        model = DesignerDailyReportImage
        fields = [
            "pk",
            "image",
            "created",
        ]
        read_only_fields = fields


class DesignerDailyReportSerializer(BaseModelSerializer):
    created_by = UserSerializerSimple(read_only=True)

    images = DesignerDailyReportImageSerializer(
        many=True,
        read_only=True,
    )

    image_files = serializers.ListField(
        child=serializers.ImageField(),
        write_only=True,
        required=False,
    )

    deleted_images = serializers.ListField(
        child=serializers.CharField(),
        write_only=True,
        required=False,
    )

    class Meta:
        model = DesignerDailyReport
        fields = [
            "pk",
            "title",
            "date",
            "description",
            "created_by",
            "images",
            "image_files",
            "deleted_images",
            "created",
            "updated",
        ]
        read_only_fields = [
            "pk",
            "created_by",
            "images",
            "created",
            "updated",
        ]

    @transaction.atomic
    def create(self, validated_data):
        image_files = validated_data.pop("image_files", [])
        validated_data.pop("deleted_images", [])

        request = self.context["request"]

        report = DesignerDailyReport.objects.create(
            created_by=request.user,
            **validated_data,
        )

        for image in image_files:
            DesignerDailyReportImage.objects.create(
                report=report,
                image=image,
            )

        return report

    @transaction.atomic
    def update(self, instance, validated_data):
        image_files = validated_data.pop("image_files", [])
        deleted_images = validated_data.pop("deleted_images", [])

        for attr, value in validated_data.items():
            setattr(instance, attr, value)

        instance.save()

        if deleted_images:
            images = instance.images.filter(
                subid__in=deleted_images,
            )

            for image in images:
                image.delete()

        for image in image_files:
            DesignerDailyReportImage.objects.create(
                report=instance,
                image=image,
            )

        return instance
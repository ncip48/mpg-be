
from django.db import transaction
from django.db.models import Count, Q
from django.shortcuts import get_object_or_404

from rest_framework.exceptions import PermissionDenied
from rest_framework.response import Response

from core.common.viewsets import BaseViewSet
from services.designer_jersey_update.models import (
    DesignerJerseyUpdate,
    DesignerJerseyUpdateFile,
    DesignerJerseyUpdateTask,
)
from services.designer_jersey_update.rest.designer_jersey_update.filtersets import (
    DesignerJerseyUpdateFilterSet,
)
from services.designer_jersey_update.rest.designer_jersey_update.serializers import (
    DesignerJerseyUpdateSerializer,
    DesignerJerseyUpdateCreateSerializer,
    DesignerJerseyUpdateFileSerializer,
    DesignerJerseyUpdateFileCreateSerializer,
    DesignerJerseyUpdateTaskSerializer,
    DesignerJerseyUpdateTaskCreateSerializer,
)


class DesignerJerseyUpdateViewSet(BaseViewSet):
    queryset = DesignerJerseyUpdate.objects.all()
    filterset_class = DesignerJerseyUpdateFilterSet

    def get_queryset(self):
        return (
            super()
            .get_queryset()
            .select_related("created_by")
            .prefetch_related("files", "tasks")
            .annotate(
                _task_total=Count("tasks", distinct=True),
                _task_completed=Count(
                    "tasks",
                    filter=Q(tasks__is_completed=True),
                    distinct=True,
                ),
            )
            .order_by("-release_date", "-created")
        )

    def get_serializer_class(self):
        if self.action in ["create", "update", "partial_update"]:
            return DesignerJerseyUpdateCreateSerializer

        return DesignerJerseyUpdateSerializer

    @transaction.atomic
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        instance = serializer.save(created_by=request.user)

        response_serializer = DesignerJerseyUpdateSerializer(
            instance,
            context=self.get_serializer_context(),
        )

        return Response(response_serializer.data, status=201)

    @transaction.atomic
    def update(self, request, *args, **kwargs):
        instance = self.get_object()

        serializer = self.get_serializer(
            instance,
            data=request.data,
        )
        serializer.is_valid(raise_exception=True)
        instance = serializer.save()

        return Response(
            DesignerJerseyUpdateSerializer(
                instance,
                context=self.get_serializer_context(),
            ).data
        )

    @transaction.atomic
    def partial_update(self, request, *args, **kwargs):
        instance = self.get_object()

        serializer = self.get_serializer(
            instance,
            data=request.data,
            partial=True,
        )
        serializer.is_valid(raise_exception=True)
        instance = serializer.save()

        return Response(
            DesignerJerseyUpdateSerializer(
                instance,
                context=self.get_serializer_context(),
            ).data
        )

    @transaction.atomic
    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.delete()

        return Response(status=204)


class DesignerJerseyUpdateFileViewSet(BaseViewSet):
    queryset = DesignerJerseyUpdateFile.objects.all()
    lookup_field = "subid"
    lookup_url_kwarg = "file_pk"

    def get_update(self):
        return get_object_or_404(
            DesignerJerseyUpdate,
            subid=self.kwargs["update_pk"],
        )

    def get_queryset(self):
        return (
            super()
            .get_queryset()
            .filter(update__subid=self.kwargs["update_pk"])
        )

    def get_serializer_class(self):
        if self.action == "create":
            return DesignerJerseyUpdateFileCreateSerializer

        return DesignerJerseyUpdateFileSerializer

    @transaction.atomic
    def create(self, request, *args, **kwargs):
        update = self.get_update()

        # Mendukung upload beberapa file sekaligus.
        uploaded_files = request.FILES.getlist("files")

        if not uploaded_files:
            uploaded_files = request.FILES.getlist("file")

        if not uploaded_files:
            from rest_framework.exceptions import ValidationError
            raise ValidationError({
                "files": "Minimal satu file harus diunggah."
            })

        instances = []

        for uploaded_file in uploaded_files:
            serializer = self.get_serializer(
                data={"file": uploaded_file}
            )
            serializer.is_valid(raise_exception=True)

            instances.append(
                serializer.save(update=update)
            )

        return Response(
            DesignerJerseyUpdateFileSerializer(
                instances,
                many=True,
                context=self.get_serializer_context(),
            ).data,
            status=201,
        )

    @transaction.atomic
    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.delete()

        return Response(status=204)


class DesignerJerseyUpdateTaskViewSet(BaseViewSet):
    queryset = DesignerJerseyUpdateTask.objects.all()
    lookup_field = "subid"
    lookup_url_kwarg = "task_pk"

    def get_update(self):
        return get_object_or_404(
            DesignerJerseyUpdate,
            subid=self.kwargs["update_pk"],
        )

    def get_queryset(self):
        return (
            super()
            .get_queryset()
            .filter(update__subid=self.kwargs["update_pk"])
        )

    def get_serializer_class(self):
        if self.action in ["create", "update", "partial_update"]:
            return DesignerJerseyUpdateTaskCreateSerializer

        return DesignerJerseyUpdateTaskSerializer

    @transaction.atomic
    def create(self, request, *args, **kwargs):
        update = self.get_update()

        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        instance = serializer.save(update=update)

        return Response(
            DesignerJerseyUpdateTaskSerializer(
                instance,
                context=self.get_serializer_context(),
            ).data,
            status=201,
        )

    @transaction.atomic
    def update(self, request, *args, **kwargs):
        instance = self.get_object()

        serializer = self.get_serializer(
            instance,
            data=request.data,
        )
        serializer.is_valid(raise_exception=True)
        instance = serializer.save()

        return Response(
            DesignerJerseyUpdateTaskSerializer(
                instance,
                context=self.get_serializer_context(),
            ).data
        )

    @transaction.atomic
    def partial_update(self, request, *args, **kwargs):
        instance = self.get_object()

        serializer = self.get_serializer(
            instance,
            data=request.data,
            partial=True,
        )
        serializer.is_valid(raise_exception=True)
        instance = serializer.save()

        return Response(
            DesignerJerseyUpdateTaskSerializer(
                instance,
                context=self.get_serializer_context(),
            ).data
        )

    @transaction.atomic
    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.delete()

        return Response(status=204)


from django.db import transaction
from django.db.models import Count, Q

from rest_framework import status
from rest_framework.exceptions import NotFound
from rest_framework.response import Response

from core.common.viewsets import BaseViewSet

from services.designer_jersey_update.models import (
    DesignerJerseyUpdate,
    DesignerJerseyUpdateTask,
)
from services.designer_jersey_update.rest.designer_jersey_update.serializers import (
    DesignerJerseyUpdateSerializer,
    DesignerJerseyUpdateTaskSerializer,
)
from services.designer_jersey_update.rest.designer_jersey_update.filtersets import (
    DesignerJerseyUpdateFilterSet,
)


class DesignerJerseyUpdateViewSet(BaseViewSet):
    queryset = DesignerJerseyUpdate.objects.all()
    serializer_class = DesignerJerseyUpdateSerializer
    filterset_class = DesignerJerseyUpdateFilterSet
    lookup_field = "subid"

    def get_queryset(self):
        return (
            super()
            .get_queryset()
            .select_related("created_by")
            .prefetch_related("files", "tasks")
            .annotate(
                task_total=Count("tasks", distinct=True),
                task_completed=Count(
                    "tasks",
                    filter=Q(tasks__is_completed=True),
                    distinct=True,
                ),
            )
            .order_by("-release_date", "-created")
        )

    @transaction.atomic
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        instance = serializer.save()

        return Response(
            self.get_serializer(instance).data,
            status=status.HTTP_201_CREATED,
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

        return Response(self.get_serializer(instance).data)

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

        return Response(self.get_serializer(instance).data)


class DesignerJerseyUpdateTaskViewSet(BaseViewSet):
    serializer_class = DesignerJerseyUpdateTaskSerializer
    lookup_field = "subid"
    lookup_url_kwarg = "task_pk"

    def get_queryset(self):
        return DesignerJerseyUpdateTask.objects.filter(
            update__subid=self.kwargs["update_pk"]
        )

    def get_update(self):
        try:
            return DesignerJerseyUpdate.objects.get(
                subid=self.kwargs["update_pk"]
            )
        except DesignerJerseyUpdate.DoesNotExist:
            raise NotFound("Update tidak ditemukan.")

    @transaction.atomic
    def create(self, request, *args, **kwargs):
        update = self.get_update()

        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        task = serializer.save(update=update)

        return Response(
            self.get_serializer(task).data,
            status=status.HTTP_201_CREATED,
        )

    @transaction.atomic
    def update(self, request, *args, **kwargs):
        task = self.get_object()

        serializer = self.get_serializer(
            task,
            data=request.data,
        )
        serializer.is_valid(raise_exception=True)
        task = serializer.save()

        return Response(self.get_serializer(task).data)

    @transaction.atomic
    def partial_update(self, request, *args, **kwargs):
        task = self.get_object()

        serializer = self.get_serializer(
            task,
            data=request.data,
            partial=True,
        )
        serializer.is_valid(raise_exception=True)
        task = serializer.save()

        return Response(self.get_serializer(task).data)

    @transaction.atomic
    def destroy(self, request, *args, **kwargs):
        task = self.get_object()
        task.delete()

        return Response(status=status.HTTP_204_NO_CONTENT)

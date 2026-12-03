from django.db import transaction
from django.shortcuts import get_object_or_404

from rest_framework import status
from rest_framework.mixins import (
    ListModelMixin,
    CreateModelMixin,
    DestroyModelMixin,
)
from rest_framework.response import Response
from rest_framework.viewsets import GenericViewSet

from core.common.viewsets import BaseViewSet
from services.task_tracer.models import (
    TaskTracer,
    TaskTracerComment,
)

from .serializers import TaskTracerCommentSerializer


class TaskTracerCommentViewSet(
    BaseViewSet,
):
    required_module_code = "task-tracer"
    my_tags = ["Task Tracer Comments"]

    http_method_names = [
        "get",
        "post",
        "delete",
        "head",
        "options",
    ]
    
    required_perms = [
        "designworkflow.comment_design"
    ]

    serializer_class = TaskTracerCommentSerializer
    lookup_field = "subid"
    lookup_url_kwarg = "comment_pk"

    queryset = TaskTracerComment.objects.select_related(
        "created_by",
        "task_tracer",
    )
    
    ordering = ["created"]

    def get_task_tracer(self):
        return get_object_or_404(
            TaskTracer,
            subid=self.kwargs["task_tracer_pk"],
        )

    def get_queryset(self):
        return (
            super()
            .get_queryset()
            .filter(
                task_tracer__subid=self.kwargs["task_tracer_pk"],
            )
            .order_by("-created")
        )

    @transaction.atomic
    def create(self, request, *args, **kwargs):
        task_tracer = self.get_task_tracer()

        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        comment = serializer.save(
            task_tracer=task_tracer,
            created_by=request.user,
        )

        return Response(
            self.get_serializer(comment).data,
            status=status.HTTP_201_CREATED,
        )

    @transaction.atomic
    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.delete()

        return Response(
            status=status.HTTP_204_NO_CONTENT,
        )
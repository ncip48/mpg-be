from django.db import transaction
from django.shortcuts import get_object_or_404

from rest_framework import status
from rest_framework.parsers import JSONParser, FormParser, MultiPartParser
from rest_framework.response import Response

from core.common.viewsets import BaseViewSet
from services.task_tracer.models import (
    TaskTracer,
    TaskTracerAssignment,
)

from .serializers import TaskTracerAssignmentSerializer


class TaskTracerAssignmentViewSet(BaseViewSet):
    required_module_code = "task-tracer"
    my_tags = ["Task Tracer Assignments"]

    http_method_names = [
        "get",
        "post",
        "delete",
        "head",
        "options",
    ]

    parser_classes = [
        JSONParser,
        FormParser,
        MultiPartParser,
    ]
    
    ordering = ["created"]

    serializer_class = TaskTracerAssignmentSerializer
    lookup_field = "subid"
    lookup_url_kwarg = "assignment_pk"

    queryset = TaskTracerAssignment.objects.select_related(
        "task_tracer",
        "designer",
        "created_by",
    )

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
            .order_by("design", "created")
        )

    @transaction.atomic
    def create(self, request, *args, **kwargs):
        task_tracer = self.get_task_tracer()

        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        assignment = serializer.save(
            task_tracer=task_tracer,
            created_by=request.user,
        )

        return Response(
            self.get_serializer(assignment).data,
            status=status.HTTP_201_CREATED,
        )

    @transaction.atomic
    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.delete()

        return Response(
            status=status.HTTP_204_NO_CONTENT,
        )
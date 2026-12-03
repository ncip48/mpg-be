
from __future__ import annotations

import logging
from typing import TYPE_CHECKING

from django.db import models

from core.common.models import get_subid_model

if TYPE_CHECKING:
    pass

logger = logging.getLogger(__name__)

__all__ = (
    "TaskTracerAssignmentQuerySet",
    "TaskTracerAssignmentManager",
    "TaskTracerAssignment",
)


class TaskTracerAssignmentQuerySet(models.QuerySet):
    pass


_TaskTracerAssignmentManagerBase = models.Manager.from_queryset(
    TaskTracerAssignmentQuerySet
)


class TaskTracerAssignmentManager(_TaskTracerAssignmentManagerBase):
    pass


class TaskTracerAssignment(get_subid_model()):
    task_tracer = models.ForeignKey(
        "task_tracer.TaskTracer",
        on_delete=models.CASCADE,
        related_name="assignments",
    )

    design = models.PositiveIntegerField()

    designer = models.ForeignKey(
        "account.User",
        on_delete=models.SET_NULL,
        related_name="task_tracer_assignments",
        null=True,
        blank=True,
    )

    description = models.TextField(
        null=True,
        blank=True,
    )

    created_by = models.ForeignKey(
        "account.User",
        on_delete=models.SET_NULL,
        related_name="created_task_tracer_assignments",
        null=True,
        blank=True,
    )

    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    objects = TaskTracerAssignmentManager()

    class Meta:
        default_permissions = ()
        permissions = [
            # ("add_task_tracer_assignment", "Can add task tracer assignment"),
            # ("view_task_tracer_assignment", "Can view task tracer assignment"),
            # ("change_task_tracer_assignment", "Can change task tracer assignment"),
            # ("delete_task_tracer_assignment", "Can delete task tracer assignment"),
        ]
        verbose_name = "Task Tracer Assignment"
        verbose_name_plural = "Task Tracer Assignments"
        ordering = ["design", "created"]

    def __str__(self):
        return f"Design {self.design} - {self.designer}"

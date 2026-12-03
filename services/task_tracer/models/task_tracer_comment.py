
from __future__ import annotations

import logging
from typing import TYPE_CHECKING

from django.db import models

from core.common.models import get_subid_model

if TYPE_CHECKING:
    pass

logger = logging.getLogger(__name__)

__all__ = (
    "TaskTracerCommentQuerySet",
    "TaskTracerCommentManager",
    "TaskTracerComment",
)


class TaskTracerCommentQuerySet(models.QuerySet):
    pass


_TaskTracerCommentManagerBase = models.Manager.from_queryset(
    TaskTracerCommentQuerySet
)


class TaskTracerCommentManager(_TaskTracerCommentManagerBase):
    pass


class TaskTracerComment(get_subid_model()):
    task_tracer = models.ForeignKey(
        "task_tracer.TaskTracer",
        on_delete=models.CASCADE,
        related_name="comments",
    )

    comment = models.TextField()

    created_by = models.ForeignKey(
        "account.User",
        on_delete=models.SET_NULL,
        related_name="task_tracer_comments",
        null=True,
        blank=True,
    )

    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    objects = TaskTracerCommentManager()

    class Meta:
        default_permissions = ()
        permissions = [
            # ("add_task_tracer_comment", "Can add task tracer comment"),
            # ("view_task_tracer_comment", "Can view task tracer comment"),
            # ("change_task_tracer_comment", "Can change task tracer comment"),
            # ("delete_task_tracer_comment", "Can delete task tracer comment"),
        ]
        verbose_name = "Task Tracer Comment"
        verbose_name_plural = "Task Tracer Comments"
        ordering = ["created"]

    def __str__(self):
        return f"Comment on {self.task_tracer}"

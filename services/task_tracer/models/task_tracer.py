
from __future__ import annotations

import logging
from typing import TYPE_CHECKING

from django.db import models
from django.utils import timezone

from core.common.models import get_subid_model

if TYPE_CHECKING:
    pass

logger = logging.getLogger(__name__)

__all__ = (
    "TaskTracerQuerySet",
    "TaskTracerManager",
    "TaskTracer",
)


class TaskTracerQuerySet(models.QuerySet):
    pass


_TaskTracerManagerBase = models.Manager.from_queryset(TaskTracerQuerySet)


class TaskTracerManager(_TaskTracerManagerBase):
    pass


class TaskTracer(get_subid_model()):
    # Progress choices
    PROGRESS_CHOICES = [
        ("todo", "Todo"),
        ("design", "Desain"),
        ("minor_revision", "Revisi Ringan"),
        ("major_revision", "Revisi Berat"),
        ("sample_required", "Wajib Sample"),
        ("color_check_form", "Color Check & Form"),
        ("group_color_check", "Grup Colorcheck"),
        ("design_qc", "QC Desain"),
        ("resize", "Resize"),
        ("resize_qc", "QC Resize"),
        ("layout", "Layout"),
        ("layout_qc", "QC Layout"),
        ("sent", "Sent"),
    ]

    # Requirement choices
    REQUIREMENT_CHOICES = [
        ("regular", "Reguler"),
        ("urgent", "Urgent"),
    ]

    # Status choices
    STATUS_CHOICES = [
        ("not_started", "Not Started"),
        ("in_progress", "On Progress"),
        ("done", "Done"),
    ]

    # Pattern check choices
    PATTERN_CHECK_CHOICES = [
        ("unchecked", "Belum di Check"),
        ("verified", "Verified"),
    ]

    # Order relationship
    order = models.OneToOneField(
        "order.Order",
        on_delete=models.CASCADE,
        related_name="task_tracer",
    )

    # Task information
    progress = models.CharField(
        max_length=30,
        choices=PROGRESS_CHOICES,
        default="todo",
    )

    requirement = models.CharField(
        max_length=20,
        choices=REQUIREMENT_CHOICES,
        default="regular",
    )

    time_sla = models.PositiveIntegerField(
        help_text="SLA duration in hours",
    )

    assignee = models.ForeignKey(
        "account.User",
        on_delete=models.SET_NULL,
        related_name="assigned_task_tracers",
        null=True,
        blank=True,
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="not_started",
    )

    due_date = models.DateField(
        null=True,
        blank=True,
    )

    icc = models.CharField(
        max_length=255,
        null=True,
        blank=True,
    )

    # Pattern verification
    pattern_check = models.CharField(
        max_length=20,
        choices=PATTERN_CHECK_CHOICES,
        default="unchecked",
    )

    # Color check dates
    color_check_started_at = models.DateField(
        null=True,
        blank=True,
    )

    color_exported_at = models.DateField(
        null=True,
        blank=True,
    )

    # Approval
    approved_by = models.ForeignKey(
        "account.User",
        on_delete=models.SET_NULL,
        related_name="approved_task_tracers",
        null=True,
        blank=True,
    )

    # Files
    approval_file = models.FileField(
        upload_to="task-tracer/approvals/",
        null=True,
        blank=True,
    )

    finishing_file = models.FileField(
        upload_to="task-tracer/finishing/",
        null=True,
        blank=True,
    )

    resize_result_file = models.FileField(
        upload_to="task-tracer/resize/",
        null=True,
        blank=True,
    )

    layout_result_file = models.FileField(
        upload_to="task-tracer/layout/",
        null=True,
        blank=True,
    )

    export_result_file = models.FileField(
        upload_to="task-tracer/export/",
        null=True,
        blank=True,
    )

    initial_design_file = models.FileField(
        upload_to="task-tracer/initial-design/",
        null=True,
        blank=True,
    )

    # Descriptions
    initial_design_notes = models.TextField(
        null=True,
        blank=True,
    )

    sampling_notes = models.TextField(
        null=True,
        blank=True,
    )

    error_notes = models.TextField(
        null=True,
        blank=True,
    )

    # Audit
    created_by = models.ForeignKey(
        "account.User",
        on_delete=models.SET_NULL,
        related_name="created_task_tracers",
        null=True,
        blank=True,
    )

    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    objects = TaskTracerManager()

    class Meta:
        default_permissions = ()
        permissions = [
            # ("add_task_tracer", "Can add task tracer"),
            # ("view_task_tracer", "Can view task tracer"),
            # ("change_task_tracer", "Can change task tracer"),
            # ("delete_task_tracer", "Can delete task tracer"),
        ]
        verbose_name = "Task Tracer"
        verbose_name_plural = "Task Tracers"

    def __str__(self):
        return f"Task Tracer - {self.order}"


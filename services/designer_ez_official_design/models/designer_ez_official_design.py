
from django.db import models

from core.common.models import get_subid_model

class DesignerEZOfficialDesign(get_subid_model()):
    class Progress(models.TextChoices):
        MOCKUP = "mockup", "Mockup"
        REVISI = "revisi", "Revisi"
        LAYOUT = "layout", "Layout"
        FINAL = "final", "Final"

    class Status(models.TextChoices):
        NOT_STARTED = "not_started", "Not Started"
        PROGRESS = "progress", "Progress"
        DONE = "done", "Done"

    name = models.CharField(max_length=255)

    collection = models.ForeignKey(
        "designer_ez_official_design.DesignerJerseyCollection",
        on_delete=models.SET_NULL,
        related_name="designs",
        null=True,
        blank=True,
    )

    progress = models.CharField(
        max_length=20,
        choices=Progress.choices,
        default=Progress.MOCKUP,
    )

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.NOT_STARTED,
    )

    created_by = models.ForeignKey(
        "account.User",
        on_delete=models.SET_NULL,
        related_name="created_ez_official_designs",
        null=True,
        blank=True,
    )

    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    class Meta:
        default_permissions = ()
        permissions = []
        ordering = ["-created"]

    def __str__(self):
        return self.name
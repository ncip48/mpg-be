
from django.db import models

from core.common.models import get_subid_model

class DesignerJerseyUpdateTask(get_subid_model()):
    """
    List pekerjaan dari suatu update jersey.
    """

    update = models.ForeignKey(
        "designer_jersey_update.DesignerJerseyUpdate",
        on_delete=models.CASCADE,
        related_name="tasks",
    )

    task = models.CharField(
        max_length=500,
    )

    is_completed = models.BooleanField(
        default=False,
    )

    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    class Meta:
        default_permissions = ()
        permissions = []
        ordering = ["created"]

    def __str__(self):
        return self.task

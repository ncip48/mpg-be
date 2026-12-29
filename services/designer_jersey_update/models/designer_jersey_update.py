
from django.db import models

from core.common.models import get_subid_model


class DesignerJerseyUpdate(get_subid_model()):
    """
    Catatan pembaruan pola dan template jersey.
    """

    name = models.CharField(max_length=255)

    release_date = models.DateField(
        db_index=True,
    )

    updates = models.TextField(
        blank=True,
    )

    created_by = models.ForeignKey(
        "account.User",
        on_delete=models.SET_NULL,
        related_name="created_jersey_updates",
        null=True,
        blank=True,
    )

    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    class Meta:
        default_permissions = ()
        permissions = []
        ordering = ["-release_date", "-created"]

    def __str__(self):
        return self.name

    @property
    def task_total(self):
        return self.tasks.count()

    @property
    def task_completed(self):
        return self.tasks.filter(is_completed=True).count()

    @property
    def progress(self):
        if not self.task_total:
            return None

        return {
            "completed": self.task_completed,
            "total": self.task_total,
        }
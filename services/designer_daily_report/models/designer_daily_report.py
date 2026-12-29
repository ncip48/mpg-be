
from django.db import models

from core.common.models import get_subid_model


class DesignerDailyReport(get_subid_model()):
    """
    Laporan akhir hari yang dibuat oleh designer.
    """

    title = models.CharField(max_length=255)

    date = models.DateField(
        db_index=True,
    )

    description = models.TextField()

    created_by = models.ForeignKey(
        "account.User",
        on_delete=models.SET_NULL,
        related_name="designer_daily_reports",
        null=True,
        blank=True,
    )

    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    class Meta:
        default_permissions = ()
        permissions = []
        ordering = ["-date", "-created"]

    def __str__(self):
        return self.title
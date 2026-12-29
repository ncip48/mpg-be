
from django.db import models

from core.common.models import get_subid_model
from services.designer_daily_report.models.designer_daily_report import DesignerDailyReport


class DesignerDailyReportImage(get_subid_model()):
    """
    Gambar bukti pekerjaan dari laporan harian designer.
    """

    report = models.ForeignKey(
        DesignerDailyReport,
        on_delete=models.CASCADE,
        related_name="images",
    )

    image = models.ImageField(
        upload_to="designer-daily-reports/evidence/",
    )

    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        default_permissions = ()
        permissions = []
        ordering = ["created"]

    def __str__(self):
        return f"Evidence - {self.report.title}"

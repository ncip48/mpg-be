
from django.db import models

from core.common.models import get_subid_model

class DesignerJerseyUpdateFile(get_subid_model()):
    """
    File dan media yang dilampirkan pada update jersey.
    """

    update = models.ForeignKey(
        "designer_jersey_update.DesignerJerseyUpdate",
        on_delete=models.CASCADE,
        related_name="files",
    )

    file = models.FileField(
        upload_to="designer-jersey-updates/files/",
    )

    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        default_permissions = ()
        permissions = []
        ordering = ["created"]

    def __str__(self):
        return self.file.name
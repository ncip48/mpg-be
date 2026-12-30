
from django.db import models

from core.common.models import get_subid_model


class DesignerEZOfficialDesignFile(get_subid_model()):
    design = models.ForeignKey(
        "designer_ez_official_design.DesignerEZOfficialDesign",
        on_delete=models.CASCADE,
        related_name="files",
    )

    file = models.FileField(
        upload_to="designer-ez-official-design/files/"
    )

    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        default_permissions = ()
        permissions = []
        ordering = ["created", "pk"]

    def __str__(self):
        return self.file.name

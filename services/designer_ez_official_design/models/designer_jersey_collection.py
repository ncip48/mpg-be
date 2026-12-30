
from django.db import models

from core.common.models import get_subid_model

class DesignerJerseyCollection(get_subid_model()):
    name = models.CharField(max_length=255, unique=True)

    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    class Meta:
        default_permissions = ()
        permissions = []
        ordering = ["name"]

    def __str__(self):
        return self.name
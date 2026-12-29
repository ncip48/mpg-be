from django.urls import include, path

from .designer_jersey_update import urls as designer_jersey_update_urls

app_name = "designer-jersey-update"

urlpatterns = [
    path("designer-jersey-update/", include(designer_jersey_update_urls)),
]

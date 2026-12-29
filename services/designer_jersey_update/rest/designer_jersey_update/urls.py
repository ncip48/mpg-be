
from django.urls import path

from services.designer_jersey_update.rest.designer_jersey_update.views import (
    DesignerJerseyUpdateViewSet,
    DesignerJerseyUpdateFileViewSet,
    DesignerJerseyUpdateTaskViewSet,
)


urlpatterns = [
    # Update CRUD
    path(
        "updates/",
        DesignerJerseyUpdateViewSet.as_view({
            "get": "list",
            "post": "create",
        }),
        name="designer-jersey-update-list",
    ),
    path(
        "updates/<str:pk>/",
        DesignerJerseyUpdateViewSet.as_view({
            "get": "retrieve",
            "put": "update",
            "patch": "partial_update",
            "delete": "destroy",
        }),
        name="designer-jersey-update-detail",
    ),

    # Files
    path(
        "updates/<str:update_pk>/files/",
        DesignerJerseyUpdateFileViewSet.as_view({
            "get": "list",
            "post": "create",
        }),
        name="designer-jersey-update-file-list",
    ),
    path(
        "updates/<str:update_pk>/files/<str:file_pk>/",
        DesignerJerseyUpdateFileViewSet.as_view({
            "delete": "destroy",
        }),
        name="designer-jersey-update-file-detail",
    ),

    # Tasks
    path(
        "updates/<str:update_pk>/tasks/",
        DesignerJerseyUpdateTaskViewSet.as_view({
            "get": "list",
            "post": "create",
        }),
        name="designer-jersey-update-task-list",
    ),
    path(
        "updates/<str:update_pk>/tasks/<str:task_pk>/",
        DesignerJerseyUpdateTaskViewSet.as_view({
            "patch": "partial_update",
            "put": "update",
            "delete": "destroy",
        }),
        name="designer-jersey-update-task-detail",
    ),
]

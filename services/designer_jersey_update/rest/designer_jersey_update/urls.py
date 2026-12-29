from django.urls import path

from services.designer_jersey_update.rest.designer_jersey_update.views import (
    DesignerJerseyUpdateViewSet,
    DesignerJerseyUpdateTaskViewSet,
)


urlpatterns = [
    # Update list & create
    path(
        "updates/",
        DesignerJerseyUpdateViewSet.as_view({
            "get": "list",
            "post": "create",
        }),
        name="designer-jersey-update-list",
    ),

    # Update detail
    path(
        "updates/<str:subid>/",
        DesignerJerseyUpdateViewSet.as_view({
            "get": "retrieve",
            "put": "update",
            "patch": "partial_update",
        }),
        name="designer-jersey-update-detail",
    ),

    # Task list & create
    path(
        "updates/<str:update_pk>/tasks/",
        DesignerJerseyUpdateTaskViewSet.as_view({
            "get": "list",
            "post": "create",
        }),
        name="designer-jersey-update-task-list",
    ),

    # Task detail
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
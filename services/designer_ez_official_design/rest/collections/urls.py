from django.urls import path

from .views import DesignerJerseyCollectionViewSet


urlpatterns = [
    path(
        "",
        DesignerJerseyCollectionViewSet.as_view({
            "get": "list",
            "post": "create",
        }),
        name="designer-jersey-collection-list",
    ),
    path(
        "<str:subid>/",
        DesignerJerseyCollectionViewSet.as_view({
            "get": "retrieve",
            "put": "update",
            "patch": "partial_update",
            "delete": "destroy",
        }),
        name="designer-jersey-collection-detail",
    ),
]
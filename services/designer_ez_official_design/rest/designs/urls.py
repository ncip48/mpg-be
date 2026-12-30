from django.urls import path

from .views import DesignerEZOfficialDesignViewSet


urlpatterns = [
    path(
        "",
        DesignerEZOfficialDesignViewSet.as_view({
            "get": "list",
            "post": "create",
        }),
        name="designer-ez-official-design-list",
    ),
    path(
        "<str:subid>/",
        DesignerEZOfficialDesignViewSet.as_view({
            "get": "retrieve",
            "put": "update",
            "patch": "partial_update",
            "delete": "destroy",
        }),
        name="designer-ez-official-design-detail",
    ),
]
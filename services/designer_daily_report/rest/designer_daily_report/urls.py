from django.urls import path

from services.designer_daily_report.rest.designer_daily_report.views import (
    DesignerDailyReportViewSet,
)


urlpatterns = [
    path(
        "reports/",
        DesignerDailyReportViewSet.as_view({
            "get": "list",
            "post": "create",
        }),
        name="designer-daily-report-list",
    ),
    path(
        "reports/calendar/",
        DesignerDailyReportViewSet.as_view({
            "get": "calendar",
        }),
        name="designer-daily-report-calendar",
    ),
    path(
        "reports/<str:pk>/",
        DesignerDailyReportViewSet.as_view({
            "get": "retrieve",
            "put": "update",
            "patch": "partial_update",
            "delete": "destroy",
        }),
        name="designer-daily-report-detail",
    ),
]
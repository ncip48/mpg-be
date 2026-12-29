from django.urls import include, path

from .designer_daily_report import urls as designer_daily_report_urls

app_name = "designer-daily-report"

urlpatterns = [
    path("designer-daily-report/", include(designer_daily_report_urls)),
]

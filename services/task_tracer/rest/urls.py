from django.urls import include, path

from .task_tracer import urls as task_tracer_urls

app_name = "task-tracer"

urlpatterns = [
    path("task-tracer/", include(task_tracer_urls)),
]

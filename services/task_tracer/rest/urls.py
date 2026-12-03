from django.urls import include, path

from .task_tracer import urls as task_tracer_urls
from .task_tracer_comment import urls as task_tracer_comment_urls
from .task_tracer_assignment import urls as task_tracer_assignment_urls

app_name = "task-tracer"

urlpatterns = [
    path("task-tracer/", include(task_tracer_urls)),
    path("task-tracer/", include(task_tracer_comment_urls)),
    path("task-tracer/", include(task_tracer_assignment_urls)),
]

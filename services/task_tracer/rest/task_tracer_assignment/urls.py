from django.urls import path

from .views import TaskTracerAssignmentViewSet


assignment_list = TaskTracerAssignmentViewSet.as_view({
    "get": "list",
    "post": "create",
})

assignment_detail = TaskTracerAssignmentViewSet.as_view({
    "delete": "destroy",
})


urlpatterns = [
    path(
        "task-tracers/<str:task_tracer_pk>/assignments/",
        assignment_list,
        name="task-tracer-assignment-list",
    ),
    path(
        "task-tracers/<str:task_tracer_pk>/assignments/<str:assignment_pk>/",
        assignment_detail,
        name="task-tracer-assignment-detail",
    ),
]
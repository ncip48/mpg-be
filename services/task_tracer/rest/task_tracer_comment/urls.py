from django.urls import path

from .views import TaskTracerCommentViewSet


comment_list = TaskTracerCommentViewSet.as_view({
    "get": "list",
    "post": "create",
})

comment_detail = TaskTracerCommentViewSet.as_view({
    "delete": "destroy",
})


urlpatterns = [
    path(
        "task-tracers/<str:task_tracer_pk>/comments/",
        comment_list,
        name="task-tracer-comment-list",
    ),
    path(
        "task-tracers/<str:task_tracer_pk>/comments/<str:comment_pk>/",
        comment_detail,
        name="task-tracer-comment-detail",
    ),
]
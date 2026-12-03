from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import TaskTracerViewSet

# --- Router for ViewSets ---
router = DefaultRouter()
router.register(r"task-tracers", TaskTracerViewSet, basename="task-tracer")
# --- End Router ---

urlpatterns = [
    path("", include(router.urls)),
]

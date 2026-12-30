from django.urls import include, path

from .collections import urls as collection_urls
from .designs import urls as designs_urls

app_name = "designer-ez-official-design"

urlpatterns = [
    path("designer-ez-official-design/", include(collection_urls)),
    path("designer-ez-official-design/", include(designs_urls)),
]

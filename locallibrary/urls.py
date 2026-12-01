"""URL configuration for the locallibrary project.

The admin site and the ``catalog`` application are mounted here.
"""

from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("catalog.urls")),
]

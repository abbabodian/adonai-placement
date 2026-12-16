"""
URLs principales du projet.
On branche l'admin et on délègue le reste à l'application core.
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),   # interface d'administration
    path("", include("core.urls")),    # toutes les pages du site
]

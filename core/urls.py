"""URLs de l'application core : une adresse par page."""
from django.urls import path
from . import views

urlpatterns = [
    path("", views.accueil, name="accueil"),
    path("services/", views.services, name="services"),
    path("candidature/", views.candidature, name="candidature"),
    path("employeur/", views.employeur, name="employeur"),
    path("contact/", views.contact, name="contact"),
    path("tableau-bord/", views.tableau_bord, name="tableau_bord"),
]

"""
Modèles de données du site Adonaï Placement.

Trois tables :
- Service          : les métiers proposés (Chauffeur, Nounou, etc.)
- Candidature      : une personne qui cherche un travail
- DemandeEmployeur : un employeur qui cherche du personnel
"""
from django.db import models


class Service(models.Model):
    """Un métier/service proposé par l'agence."""

    nom = models.CharField("Nom du service", max_length=80)
    emoji = models.CharField("Icône (emoji)", max_length=8, default="🧰")
    # Classe d'icône Font Awesome (ex : "fa-solid fa-car")
    icone = models.CharField("Icône (Font Awesome)", max_length=60, default="fa-solid fa-briefcase")
    # Nom du fichier photo dans static/img/ (ex : "service-chauffeur.jpg")
    image = models.CharField("Fichier photo", max_length=120, blank=True)
    description = models.TextField("Description", blank=True)
    ordre = models.PositiveIntegerField("Ordre d'affichage", default=0)

    class Meta:
        verbose_name = "Service"
        verbose_name_plural = "Services"
        ordering = ["ordre", "nom"]  # tri par ordre puis par nom

    def __str__(self):
        return self.nom


class Candidature(models.Model):
    """Demande envoyée par une personne qui cherche un emploi."""

    nom = models.CharField("Nom complet", max_length=120)
    telephone = models.CharField("Téléphone", max_length=30)
    service = models.ForeignKey(
        Service,
        on_delete=models.SET_NULL,  # si le service est supprimé, on garde la candidature
        null=True,
        blank=True,
        verbose_name="Poste recherché",
    )
    experience = models.CharField(
        "Expérience",
        max_length=200,
        blank=True,
        help_text="Ex : 2 ans comme chauffeur",
    )
    message = models.TextField("Message", blank=True)
    date = models.DateTimeField("Reçue le", auto_now_add=True)  # date automatique

    class Meta:
        verbose_name = "Candidature"
        verbose_name_plural = "Candidatures"
        ordering = ["-date"]  # la plus récente en premier

    def __str__(self):
        return f"{self.nom} — {self.service or 'poste non précisé'}"


class DemandeEmployeur(models.Model):
    """Demande envoyée par un employeur qui cherche du personnel."""

    nom = models.CharField("Nom / Entreprise", max_length=120)
    telephone = models.CharField("Téléphone", max_length=30)
    service = models.ForeignKey(
        Service,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="Employé recherché",
    )
    ville = models.CharField("Ville / Quartier", max_length=120, blank=True)
    message = models.TextField("Détails du besoin", blank=True)
    date = models.DateTimeField("Reçue le", auto_now_add=True)

    class Meta:
        verbose_name = "Demande d'employeur"
        verbose_name_plural = "Demandes d'employeurs"
        ordering = ["-date"]

    def __str__(self):
        return f"{self.nom} — {self.service or 'besoin non précisé'}"

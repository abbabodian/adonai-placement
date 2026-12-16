"""
Configuration de l'interface d'administration.
C'est ici que Jeanne pourra voir les candidatures et les demandes reçues.
"""
from django.contrib import admin
from .models import Service, Candidature, DemandeEmployeur


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("emoji", "nom", "ordre")   # colonnes affichées
    list_editable = ("ordre",)                 # modifiable directement
    search_fields = ("nom",)


@admin.register(Candidature)
class CandidatureAdmin(admin.ModelAdmin):
    list_display = ("nom", "telephone", "service", "date")
    list_filter = ("service", "date")          # filtres sur le côté
    search_fields = ("nom", "telephone")
    readonly_fields = ("date",)


@admin.register(DemandeEmployeur)
class DemandeEmployeurAdmin(admin.ModelAdmin):
    list_display = ("nom", "telephone", "service", "ville", "date")
    list_filter = ("service", "date")
    search_fields = ("nom", "telephone", "ville")
    readonly_fields = ("date",)

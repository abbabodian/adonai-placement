"""
Commande : python manage.py seed_services
Crée (ou met à jour) les services de base d'Adonaï Placement.
On peut la relancer sans risque : elle met à jour les services existants.
"""
from django.core.management.base import BaseCommand
from core.models import Service

# (emoji, nom, icône Font Awesome, fichier photo, description)
SERVICES = [
    ("🚗", "Chauffeur", "fa-solid fa-car", "service-chauffeur.jpg",
     "Chauffeurs expérimentés pour particuliers et entreprises."),
    ("📊", "Comptable", "fa-solid fa-calculator", "service-comptable.jpg",
     "Comptables qualifiés pour la gestion de vos comptes."),
    ("🧹", "Ménage", "fa-solid fa-broom", "service-menage.jpg",
     "Personnel de ménage fiable pour maisons et bureaux."),
    ("🍳", "Cuisinière", "fa-solid fa-utensils", "service-cuisiniere.jpg",
     "Cuisinières maîtrisant la cuisine locale et internationale."),
    ("👶", "Nounou", "fa-solid fa-baby", "service-nounou.jpg",
     "Nounous douces et sérieuses pour la garde d'enfants."),
    ("🛡️", "Gardiennage", "fa-solid fa-shield-halved", "service-gardiennage.jpg",
     "Agents de sécurité pour protéger vos biens."),
    ("🧑‍⚕️", "Garde-malade", "fa-solid fa-hand-holding-heart", "service-garde-malade.jpg",
     "Gardes-malades attentionnés pour vos proches."),
]


class Command(BaseCommand):
    help = "Crée ou met à jour les services de base d'Adonaï Placement"

    def handle(self, *args, **options):
        for ordre, (emoji, nom, icone, image, description) in enumerate(SERVICES, start=1):
            # update_or_create : crée si absent, sinon met à jour
            Service.objects.update_or_create(
                nom=nom,
                defaults={
                    "emoji": emoji,
                    "icone": icone,
                    "image": image,
                    "description": description,
                    "ordre": ordre,
                },
            )
            self.stdout.write(self.style.SUCCESS(f"OK : {nom}"))
        self.stdout.write(self.style.SUCCESS("Terminé ✅"))

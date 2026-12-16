"""
Vues du site : une fonction par page.
Logique simple et lisible.
"""
from django.contrib.admin.views.decorators import staff_member_required
from .models import Service, Candidature, DemandeEmployeur
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Service
from .forms import CandidatureForm, DemandeEmployeurForm


def accueil(request):
    """Page d'accueil : présentation + aperçu des services."""
    services = Service.objects.all()
    return render(request, "core/accueil.html", {"services": services})


def services(request):
    """Page qui liste tous les services proposés."""
    services = Service.objects.all()
    return render(request, "core/services.html", {"services": services})


def candidature(request):
    """Page avec le formulaire pour chercher un travail."""
    if request.method == "POST":
        form = CandidatureForm(request.POST)
        if form.is_valid():
            form.save()  # on enregistre la candidature en base
            messages.success(
                request,
                "✅ Votre candidature a bien été envoyée. Nous vous contacterons bientôt !",
            )
            return redirect("candidature")
    else:
        form = CandidatureForm()
    return render(request, "core/candidature.html", {"form": form})


def employeur(request):
    """Page avec le formulaire pour demander du personnel."""
    if request.method == "POST":
        form = DemandeEmployeurForm(request.POST)
        if form.is_valid():
            form.save()  # on enregistre la demande en base
            messages.success(
                request,
                "✅ Votre demande a bien été envoyée. Nous revenons vers vous rapidement !",
            )
            return redirect("employeur")
    else:
        form = DemandeEmployeurForm()
    return render(request, "core/employeur.html", {"form": form})


def contact(request):
    """Page de contact (coordonnées + plan)."""
    return render(request, "core/contact.html")
@staff_member_required  # accessible seulement une fois connecté
def tableau_bord(request):
    """Tableau de bord privé : statistiques + dernières demandes."""
    contexte = {
        "nb_candidatures": Candidature.objects.count(),
        "nb_demandes": DemandeEmployeur.objects.count(),
        "nb_services": Service.objects.count(),
        "dernieres_candidatures": Candidature.objects.all()[:6],
        "dernieres_demandes": DemandeEmployeur.objects.all()[:6],
    }
    return render(request, "core/tableau_bord.html", contexte)
"""
Formulaires du site, construits directement à partir des modèles.
On utilise ModelForm pour écrire le moins de code possible.
"""
from django import forms
from .models import Candidature, DemandeEmployeur


class CandidatureForm(forms.ModelForm):
    """Formulaire pour une personne qui cherche un travail."""

    class Meta:
        model = Candidature
        fields = ["nom", "telephone", "service", "experience", "message"]
        widgets = {
            "nom": forms.TextInput(attrs={"placeholder": "Votre nom complet"}),
            "telephone": forms.TextInput(attrs={"placeholder": "77 000 00 00"}),
            "experience": forms.TextInput(attrs={"placeholder": "Ex : 3 ans comme cuisinière"}),
            "message": forms.Textarea(attrs={"rows": 3, "placeholder": "Parlez-nous de vous"}),
        }


class DemandeEmployeurForm(forms.ModelForm):
    """Formulaire pour un employeur qui cherche du personnel."""

    class Meta:
        model = DemandeEmployeur
        fields = ["nom", "telephone", "service", "ville", "message"]
        widgets = {
            "nom": forms.TextInput(attrs={"placeholder": "Votre nom ou votre entreprise"}),
            "telephone": forms.TextInput(attrs={"placeholder": "77 000 00 00"}),
            "ville": forms.TextInput(attrs={"placeholder": "Ex : Dakar, Parcelles"}),
            "message": forms.Textarea(attrs={"rows": 3, "placeholder": "Décrivez votre besoin"}),
        }

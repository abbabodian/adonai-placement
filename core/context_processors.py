"""
Context processor : rend les coordonnées de l'agence disponibles
automatiquement dans TOUS les templates (en-tête, pied de page, etc.).
Comme ça, on n'a pas à les repasser dans chaque vue.
"""

AGENCE = {
    "nom": "Adonaï Placement",
    "slogan": "Nous plaçons des employés, nous vous aidons à trouver un travail.",
    "telephone": "77 498 06 35",
    "telephone_brut": "221774980635",  # numéro international pour WhatsApp
    "email": "jeannedhiedhiou50@gmail.com",
    "adresse": "Parcelles Assainies, Unité 18",
    "horaires": "9h à 18h",
    "ninea": "009871212",

    # --- Logo ---
    # Fichier logo placé dans static/img/.
    "logo": "logo.png",

    # --- Images d'habillage du site ---
    # Tu peux remplacer ces liens par tes propres photos quand tu veux.
    "image_hero": "https://images.unsplash.com/photo-1521790797524-b2497295b8a0?fm=jpg&q=70&w=1600&auto=format&fit=crop",
    "image_cta": "https://images.unsplash.com/photo-1698465358843-5f5a24271bfd?fm=jpg&q=70&w=1600&auto=format&fit=crop",
}


def lien_whatsapp():
    """Construit le lien WhatsApp avec un message pré-rempli."""
    message = "Bonjour%20Adona%C3%AF%20Placement%2C%20je%20vous%20contacte%20via%20votre%20site."
    return f"https://wa.me/{AGENCE['telephone_brut']}?text={message}"


def infos_agence(request):
    """Renvoie les infos de l'agence + le lien WhatsApp à tous les templates."""
    return {
        "agence": AGENCE,
        "whatsapp": lien_whatsapp(),  # lien WhatsApp prêt à l'emploi
    }

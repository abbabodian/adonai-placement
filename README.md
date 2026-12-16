# 🤝 Adonaï Placement — Site Django

Site web pour l'agence de **placement de travail Adonaï Placement**.
Les visiteurs peuvent consulter les services, postuler pour un emploi
ou demander du personnel. Les demandes arrivent dans l'interface
d'administration de Django.

---

## 🧩 Fonctionnalités

- **Page d'accueil** : présentation, services, « comment ça marche »
- **Page services** : les 7 métiers (chauffeur, comptable, ménage, cuisinière, nounou, gardiennage, garde-malade)
- **Formulaire « Chercher un travail »** (candidatures)
- **Formulaire « Recruter »** (demandes des employeurs)
- **Page contact** : téléphone, WhatsApp, email, NINEA, horaires
- **Interface admin** pour voir toutes les demandes reçues
- **Design responsive** aux couleurs du logo (bleu + rose)

---

## 🚀 Installation et lancement

### 1. Créer un environnement virtuel (recommandé)

```bash
python -m venv venv
source venv/bin/activate        # sous Windows : venv\Scripts\activate
```

### 2. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 3. Préparer la base de données

```bash
python manage.py migrate
python manage.py seed_services   # crée les 7 services de base
```

### 4. Créer un compte administrateur

```bash
python manage.py createsuperuser
```

### 5. Lancer le serveur

```bash
python manage.py runserver
```

Le site est disponible sur **http://127.0.0.1:8000/**
L'administration sur **http://127.0.0.1:8000/admin/**

---

## 📂 Structure du projet

```
adonai_placement/
├── manage.py
├── requirements.txt
├── adonai_placement/        # configuration du projet
│   ├── settings.py          # réglages
│   └── urls.py              # routes principales
└── core/                    # application principale
    ├── models.py            # Service, Candidature, DemandeEmployeur
    ├── forms.py             # formulaires
    ├── views.py             # une fonction par page
    ├── urls.py              # routes du site
    ├── admin.py             # configuration de l'admin
    ├── context_processors.py# coordonnées de l'agence
    ├── templates/core/      # pages HTML
    └── management/commands/
        └── seed_services.py # remplit les services
```

---

## ✏️ Modifier les coordonnées, le numéro et les images

Tout est centralisé dans **un seul fichier** : `core/context_processors.py`.

- **Téléphone / WhatsApp** : change `telephone` (affiché) et `telephone_brut`
  (format international, ex. `221774980635`). Partout sur le site, quand on
  clique sur le numéro, **ça ouvre directement WhatsApp** avec un message
  pré-rempli.
- **Images** : remplace les liens `image_hero` et `image_cta` par tes propres
  photos (un lien internet, ou une image placée dans `static/img/` et appelée
  avec `{% static 'img/ma-photo.jpg' %}`). Les images sont posées par-dessus un
  dégradé : si une image ne charge pas, le site reste joli.

---

## ⚠️ Avant la mise en production

Dans `adonai_placement/settings.py` :

- Mettre `DEBUG = False`
- Remplacer `SECRET_KEY` par une vraie clé secrète
- Renseigner `ALLOWED_HOSTS` avec ton nom de domaine
- Lancer `python manage.py collectstatic`

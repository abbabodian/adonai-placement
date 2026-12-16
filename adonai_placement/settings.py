"""
Réglages du projet Adonaï Placement.
Version simple et commentée, pensée pour le développement.
"""
from pathlib import Path

# Dossier racine du projet (là où se trouve manage.py)
BASE_DIR = Path(__file__).resolve().parent.parent

# Clé secrète : à remplacer par une vraie clé en production
SECRET_KEY = "dev-cle-secrete-a-changer-en-production"

# Mode debug : True en développement, False en production
DEBUG = True

# Hôtes autorisés (en production : mettre ton nom de domaine)
ALLOWED_HOSTS = ["*"]

# --- Applications installées ---
INSTALLED_APPS = [
    "django.contrib.admin",        # interface d'administration
    "django.contrib.auth",         # authentification
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",  # gestion des fichiers CSS/images
    "core",                        # notre application principale
]

# --- Middlewares (traitements appliqués à chaque requête) ---
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "adonai_placement.urls"

# --- Templates (fichiers HTML) ---
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],  # on utilise les templates à l'intérieur des apps
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
                "core.context_processors.infos_agence",  # coordonnées de l'agence
            ],
        },
    },
]

WSGI_APPLICATION = "adonai_placement.wsgi.application"

# --- Base de données : SQLite (simple, aucun serveur à installer) ---
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}
# En ligne : si une base PostgreSQL est fournie (DATABASE_URL), on l'utilise.
import dj_database_url

DATABASE_URL = os.environ.get("DATABASE_URL")
if DATABASE_URL:
    DATABASES["default"] = dj_database_url.parse(DATABASE_URL, conn_max_age=600)

# --- Validation des mots de passe ---
AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

# --- Langue et fuseau horaire ---
LANGUAGE_CODE = "fr-fr"
TIME_ZONE = "Africa/Dakar"
USE_I18N = True
USE_TZ = True

# --- Fichiers statiques (CSS, images, JS) ---
STATIC_URL = "static/"
STATICFILES_DIRS = [BASE_DIR / "static"]  # notre dossier static à la racine

# Clé primaire par défaut
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

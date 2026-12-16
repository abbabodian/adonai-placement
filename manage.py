#!/usr/bin/env python
"""Utilitaire en ligne de commande de Django."""
import os
import sys


def main():
    # On indique à Django où se trouvent les réglages du projet
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "adonai_placement.settings")
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Django est introuvable. Active ton environnement virtuel "
            "et installe les dépendances (pip install -r requirements.txt)."
        ) from exc
    # On exécute la commande demandée (runserver, migrate, etc.)
    execute_from_command_line(sys.argv)


if __name__ == "__main__":
    main()

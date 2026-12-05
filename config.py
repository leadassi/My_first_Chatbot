"""Chemins communs, relatifs au dossier du projet."""

import os

TEXT_EXTENSION = ".txt"

PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))
SPEECHES_DIR = os.path.join(PROJECT_DIR, "speeches")
CLEANED_DIR = os.path.join(PROJECT_DIR, "cleaned")

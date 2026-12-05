"""analysis.py - couloir de A : analyses de la partie I (taches 13 a 15).

A ecrit ici son propre compteur de mots et sa propre liste de mots vides :
aucune dependance vers le code de B.
"""

# TODO (A) : completer (articles, pronoms, prepositions courants...)
STOP_WORDS = ["le", "la", "les", "de", "des", "du", "et", "a", "un", "une"]


def most_used_words_by_president(cleaned_dir, president_name):
    """TODO (A, tache 13) : mots les plus repetes par un president, hors mots vides."""
    raise NotImplementedError("Tache 13 : a ecrire par A")


def presidents_mentioning_word(cleaned_dir, word):
    """TODO (A, tache 14) : presidents qui citent `word`, et celui qui l'emploie le plus."""
    raise NotImplementedError("Tache 14 : a ecrire par A")


def presidents_on_climate_or_ecology(cleaned_dir):
    """TODO (A, tache 15) : presidents qui parlent de climat, d'ecologie, ou des deux."""
    raise NotImplementedError("Tache 15 : a ecrire par A")

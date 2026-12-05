"""Partie A : trois analyses appliquées aux discours nettoyés."""

import os

from config import CLEANED_DIR
from preprocessing import list_of_files, president_name_from_filename


STOP_WORDS = set("""
    a à au aux aucun aussi autre autres avec avoir bien c car ce ceci cela ces
    cet cette ceux chaque chez ci comme comment contre d dans de dedans depuis
    des donc dont du elle elles en encore entre est et être eux fait faire
    faut il ils j je l la là le les leur leurs lui m ma mais me même mes moi
    mon n ne nos notre nous on ont or ou où par parce pas pendant peu peut plus
    pour pourquoi qu quand que quel quelle quelles quels qui quoi s sa sans se
    ses si soi soit son sont sous sur t ta te tes toi ton tous tout toute toutes
    très tu un une vers vos votre vous y était été sera seront ai avons suis
    sommes devez doit doivent cela signifie c peuvent chaque ici ainsi
""".split())

# Expressions explicites pour ne pas prendre « climat intérieur » pour le climat.
CLIMATE_EXPRESSIONS = (
    ("climat",), ("climats",), ("climatique",), ("climatiques",),
    ("réchauffement", "de", "la", "planète"),
)
CLIMATE_EXCLUSIONS = {"intérieur", "social", "politique", "économique", "scolaire"}
ECOLOGY_WORDS = {"écologie", "écologique", "écologiques", "écologies"}


def _documents(directory):
    for filename in list_of_files(directory, "txt"):
        president = president_name_from_filename(filename)
        with open(os.path.join(directory, filename), encoding="utf-8") as file:
            yield president, file.read().split()


def _most_frequent(counts):
    if not counts:
        return []
    highest = max(counts.values())
    return sorted(name for name in counts if counts[name] == highest)


def most_frequent_chirac_words(cleaned_dir=CLEANED_DIR):
    """Retourne (mots ex æquo, fréquence), en cumulant les textes de Chirac."""
    counts = {}
    for president, words in _documents(cleaned_dir):
        if president != "Chirac":
            continue
        for word in words:
            if word.isalpha() and word not in STOP_WORDS:
                counts[word] = counts.get(word, 0) + 1
    return _most_frequent(counts), max(counts.values(), default=0)


def nation_mentions(cleaned_dir=CLEANED_DIR):
    """Retourne (président → mentions de « nation », présidents en tête)."""
    counts = {}
    for president, words in _documents(cleaned_dir):
        for word in words:
            if word == "nation":
                counts[president] = counts.get(president, 0) + 1
    return {name: counts[name] for name in sorted(counts)}, _most_frequent(counts)


def _talks_about_climate(words):
    for i, word in enumerate(words):
        following = words[i + 1] if i + 1 < len(words) else ""
        if word in {"climat", "climats"} and following in CLIMATE_EXCLUSIONS:
            continue
        for expression in CLIMATE_EXPRESSIONS:
            if tuple(words[i:i + len(expression)]) == expression:
                return True
    return False


def climate_ecology_mentions(cleaned_dir=CLEANED_DIR):
    """Retourne trois listes triées, avec une seule catégorie par président."""
    climate = set()
    ecology = set()
    for president, words in _documents(cleaned_dir):
        if _talks_about_climate(words):
            climate.add(president)
        if any(word in ECOLOGY_WORDS for word in words):
            ecology.add(president)
    return {
        "climat seul": sorted(climate - ecology),
        "écologie seule": sorted(ecology - climate),
        "les deux": sorted(climate & ecology),
    }

"""Partie A : extrait une phrase du discours original et la présente."""

import os

from config import SPEECHES_DIR
from preprocessing import tokenize


QUESTION_STARTERS = {
    ("peux", "tu"): "Bien sûr. Voici un extrait : ",
    ("pouvez", "vous"): "Bien sûr. Voici un extrait : ",
    ("pourquoi",): "Voici un passage qui peut éclairer la question : ",
    ("comment",): "Voici ce que dit le discours : ",
    ("can", "you"): "Of course. Here is an excerpt: ",
    ("why",): "This passage may help explain: ",
    ("how",): "Here is what the speech says: ",
}


def original_path(cleaned_filename, speeches_dir=SPEECHES_DIR):
    """Retrouve le .txt source ayant exactement le même nom."""
    if (not cleaned_filename or not cleaned_filename.lower().endswith(".txt")
            or "/" in cleaned_filename or "\\" in cleaned_filename):
        raise ValueError("Nom de fichier de discours invalide.")
    return os.path.join(speeches_dir, cleaned_filename)


def first_sentence_with_word(text, word):
    """Cherche un mot entier dans le premier segment délimité par des points."""
    keyword = tokenize(word)
    if len(keyword) != 1:
        return ""
    for segment in text.split("."):
        if keyword[0] in tokenize(segment):
            return " ".join(segment.split())
    return ""


def response_starter(question):
    tokens = tokenize(question)
    for prefix, starter in QUESTION_STARTERS.items():
        if tuple(tokens[:len(prefix)]) == prefix:
            return starter
    return "Voici un extrait du discours : "


def build_answer(question, cleaned_filename, word):
    """Fonction d’interface : retourne la réponse finale sous forme de texte."""
    try:
        with open(original_path(cleaned_filename), encoding="utf-8-sig") as file:
            text = file.read().replace("\x9c", "œ").replace("\x8c", "Œ")
    except (OSError, ValueError):
        return "Je ne peux pas lire le discours original correspondant."
    sentence = first_sentence_with_word(text, word) if word else ""
    if not sentence:
        return "Je n’ai trouvé aucune phrase contenant ce mot dans le discours sélectionné."
    sentence = sentence[0].upper() + sentence[1:]
    sentence = sentence.rstrip("!?;: ") + "."
    return response_starter(question) + sentence

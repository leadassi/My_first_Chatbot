"""preprocessing.py - couloir de A : noms, prenoms et nettoyage du texte (taches 1 a 6).

`clean_text` et `tokenize` sont fournies en version de depart : B en a besoin
des le debut (point de contact 1). A peut les ameliorer (accents, contractions)
tant que la signature de `tokenize` ne change pas.
"""

import os


# ---------------------------------------------------------------------------
# Tache 1 : fournie dans le sujet
# ---------------------------------------------------------------------------

def list_of_files(directory, extension):
    """Retourne la liste des noms de fichiers d'un dossier ayant cette extension."""
    files_names = []
    for filename in os.listdir(directory):
        if filename.endswith(extension):
            files_names.append(filename)
    return files_names


# ---------------------------------------------------------------------------
# Taches 2 a 4 : noms et prenoms des presidents (A)
# ---------------------------------------------------------------------------

def extract_president_name(filename):
    """TODO (A) : 'Nomination_Chirac2.txt' -> 'Chirac' (retirer prefixe, numero et extension)."""
    raise NotImplementedError("Tache 2 : a ecrire par A")


def president_first_name(name):
    """TODO (A) : associer un prenom a chaque nom (Chirac -> Jacques, etc.)."""
    raise NotImplementedError("Tache 3 : a ecrire par A")


def unique_presidents(filenames):
    """TODO (A) : liste des noms de presidents sans doublons."""
    raise NotImplementedError("Tache 4 : a ecrire par A")


# ---------------------------------------------------------------------------
# Taches 5 et 6 : nettoyage (A) - version de depart de clean_text / tokenize
# ---------------------------------------------------------------------------

def _lowercase_character(character):
    """Met un caractere en minuscule (lettres non accentuees et accentuees)."""
    code = ord(character)
    if 65 <= code <= 90:                    # A-Z
        return chr(code + 32)
    if 192 <= code <= 222 and code != 215:  # A grave ... Thorn, sauf le signe x
        return chr(code + 32)
    if code == 338:                         # OE ligature
        return chr(339)
    return character


def _is_letter_or_digit(character):
    """Vrai pour 0-9, a-z, lettres accentuees francaises et la ligature oe."""
    code = ord(character)
    if 48 <= code <= 57 or 97 <= code <= 122:
        return True
    if 224 <= code <= 255 and code != 247:
        return True
    return code == 339


def clean_text(text):
    """Retourne le texte en minuscules, ponctuation remplacee par des espaces.

    Apostrophes et tirets deviennent des espaces : 'elle-meme' -> 'elle meme'.
    """
    cleaned = ""
    for character in text:
        lower = _lowercase_character(character)
        if _is_letter_or_digit(lower):
            cleaned += lower
        else:
            cleaned += " "
    return cleaned


def tokenize(text):
    """Contrat avec B : texte brut -> liste de mots nettoyes (minuscules, sans ponctuation)."""
    cleaned = clean_text(text)
    words = []
    current_word = ""
    for character in cleaned:
        if character == " ":
            if current_word != "":
                words.append(current_word)
                current_word = ""
        else:
            current_word += character
    if current_word != "":
        words.append(current_word)
    return words


def build_cleaned_folder(speeches_dir, cleaned_dir):
    """TODO (A) : lire chaque fichier de speeches_dir, le nettoyer avec clean_text
    et l'ecrire (meme nom) dans cleaned_dir. Creer cleaned_dir s'il n'existe pas.
    """
    raise NotImplementedError("Taches 5 et 6 : a ecrire par A")

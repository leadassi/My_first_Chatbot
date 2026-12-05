"""Partie A : noms des présidents et nettoyage du corpus."""

import os

from config import CLEANED_DIR, SPEECHES_DIR


# Les clés sont comparées sans espaces, apostrophes ni accents éventuels dans Giscard.
PRESIDENTS = {
    "chirac": ("Jacques", "Chirac"),
    "giscarddestaing": ("Valéry", "Giscard d’Estaing"),
    "giscard": ("Valéry", "Giscard d’Estaing"),
    "hollande": ("François", "Hollande"),
    "macron": ("Emmanuel", "Macron"),
    "mitterrand": ("François", "Mitterrand"),
    "sarkozy": ("Nicolas", "Sarkozy"),
}


def list_of_files(directory, extension):
    """Retourne les noms des fichiers, sans chemin, dans l’ordre trié."""
    suffix = "." + extension.lower().lstrip(".")
    return sorted(
        name for name in os.listdir(directory)
        if name.lower().endswith(suffix)
        and os.path.isfile(os.path.join(directory, name))
    )


def president_name_from_filename(filename):
    """Extrait le nom de famille et ignore le numéro de discours."""
    stem = os.path.splitext(os.path.basename(filename))[0]
    for prefix in ("nomination_", "investiture_"):
        if stem.lower().startswith(prefix):
            stem = stem[len(prefix):]
            break
    # Le sujet emploie aussi un nom d’exemple se terminant par _duplicate.
    if stem.lower().endswith("_duplicate"):
        stem = stem[:-len("_duplicate")]
    while stem and stem[-1].isdigit():
        stem = stem[:-1]
    stem = stem.strip(" _-")
    key = "".join(char for char in stem.lower() if char.isalpha())
    if key in PRESIDENTS:
        return PRESIDENTS[key][1]
    return stem.replace("_", " ")


def get_first_name(last_name):
    """Retourne le prénom connu, ou une chaîne vide."""
    key = "".join(char for char in last_name.lower() if char.isalpha())
    return PRESIDENTS.get(key, ("", ""))[0]


def list_presidents(directory=SPEECHES_DIR):
    """Retourne les noms complets, sans doublons."""
    names = set()
    for filename in list_of_files(directory, "txt"):
        last_name = president_name_from_filename(filename)
        if last_name:
            first_name = get_first_name(last_name)
            names.add((first_name + " " + last_name).strip())
    return sorted(names)


def tokenize(text):
    """Minuscules, mots séparés par tout caractère non alphanumérique."""
    # Répare le caractère de contrôle visible dans « œuvre » et « vœux »
    # dans le texte collé, sans supprimer les accents ni modifier speeches/.
    text = text.replace("\x9c", "œ").replace("\x8c", "œ")
    words = []
    current = []
    for char in text.lower():
        if char.isalnum():
            current.append(char)
        elif current:
            words.append("".join(current))
            current = []
    if current:
        words.append("".join(current))
    return words


def generate_cleaned_files(speeches_dir=SPEECHES_DIR, cleaned_dir=CLEANED_DIR):
    """Génère les copies nettoyées en UTF-8 ; ne touche pas aux sources."""
    if os.path.realpath(speeches_dir) == os.path.realpath(cleaned_dir):
        raise ValueError("speeches/ et cleaned/ doivent être distincts.")
    filenames = list_of_files(speeches_dir, "txt")
    if not filenames:
        raise ValueError("Aucun fichier .txt dans speeches/.")
    os.makedirs(cleaned_dir, exist_ok=True)
    stale = sorted(set(list_of_files(cleaned_dir, "txt")) - set(filenames))
    if stale:
        raise ValueError("Copies sans original à retirer de cleaned/ : " + ", ".join(stale))
    for filename in filenames:
        with open(os.path.join(speeches_dir, filename), encoding="utf-8-sig") as source:
            clean_text = " ".join(tokenize(source.read()))
        target_path = os.path.join(cleaned_dir, filename)
        if os.path.islink(target_path):
            raise ValueError("La copie ne doit pas être un lien : " + filename)
        with open(target_path, "w", encoding="utf-8") as target:
            target.write(clean_text + "\n")
    return filenames


if __name__ == "__main__":
    try:
        files = generate_cleaned_files()
    except (OSError, ValueError) as error:
        raise SystemExit(f"Nettoyage impossible : {error}")
    print(f"{len(files)} fichier(s) nettoyé(s).")
    if len(files) != 8:
        print("Attention : le sujet prévoit 8 discours.")

"""tfidf.py - couloir de B : calcul TF, IDF et matrice TF-IDF (taches 7 a 12).

Aucune bibliotheque de calcul ou de texte n'est utilisee (ni numpy, ni re,
ni collections). Seuls `os` (lecture du dossier) et `math` (log10 et racine
carree) sont importes. Le decoupage en mots, la transposition et les
parcours de matrice sont ecrits a la main.

Fonctions publiees pour A (voir le contrat, section 3 du plan) :
    get_unimportant_words(cleaned_dir)
    get_highest_tfidf_words(cleaned_dir)
"""

import math
import os

from config import TEXT_EXTENSION

# Cache : la matrice n'est calculee qu'une seule fois par dossier.
_CORPUS_CACHE = {}


# ---------------------------------------------------------------------------
# Lecture et decoupage
# ---------------------------------------------------------------------------

def list_text_files(directory, extension=TEXT_EXTENSION):
    """Retourne la liste TRIEE des noms de fichiers d'un dossier avec cette extension."""
    names = []
    for filename in os.listdir(directory):
        if filename.endswith(extension):
            names.append(filename)
    return sorted(names)


def read_text_file(path):
    """Lit un fichier texte en UTF-8 et retourne son contenu."""
    with open(path, "r", encoding="utf-8") as file:
        return file.read()


def split_words(text):
    """Decoupe un texte nettoye en mots (separateurs : espace, tabulation, saut de ligne)."""
    words = []
    current_word = ""
    for character in text:
        if character == " " or character == "\n" or character == "\t" or character == "\r":
            if current_word != "":
                words.append(current_word)
                current_word = ""
        else:
            current_word += character
    if current_word != "":
        words.append(current_word)
    return words


# ---------------------------------------------------------------------------
# TF et IDF (taches 7 et 8)
# ---------------------------------------------------------------------------

def term_frequency(text):
    """Tache 7 : retourne un dictionnaire {mot: nombre d'occurrences dans le texte}."""
    counts = {}
    for word in split_words(text):
        if word in counts:
            counts[word] += 1
        else:
            counts[word] = 1
    return counts


def idf_from_counts(counts_per_document):
    """Calcule l'IDF de chaque mot a partir des comptages TF de chaque document.

    IDF(mot) = log10(nombre de documents / nombre de documents contenant le mot)
    """
    total_documents = len(counts_per_document)
    document_frequency = {}
    for counts in counts_per_document:
        for word in counts:
            if word in document_frequency:
                document_frequency[word] += 1
            else:
                document_frequency[word] = 1

    idf = {}
    for word in document_frequency:
        idf[word] = math.log10(total_documents / document_frequency[word])
    return idf


def compute_idf(directory):
    """Tache 8 : retourne un dictionnaire {mot: IDF} pour tous les fichiers du dossier."""
    counts_per_document = []
    for filename in list_text_files(directory):
        text = read_text_file(os.path.join(directory, filename))
        counts_per_document.append(term_frequency(text))
    return idf_from_counts(counts_per_document)


# ---------------------------------------------------------------------------
# Matrice TF-IDF (taches 9 et 10)
# ---------------------------------------------------------------------------

def transpose(matrix):
    """Tache 10 : transpose une matrice (liste de listes) sans fonction predefinie."""
    if len(matrix) == 0:
        return []
    row_count = len(matrix)
    column_count = len(matrix[0])
    transposed = []
    for column in range(column_count):
        new_row = []
        for row in range(row_count):
            new_row.append(matrix[row][column])
        transposed.append(new_row)
    return transposed


def _build_corpus(directory):
    """Construit tout ce dont le chatbot a besoin pour un dossier de fichiers nettoyes."""
    filenames = list_text_files(directory)

    counts_per_document = []
    for filename in filenames:
        text = read_text_file(os.path.join(directory, filename))
        counts_per_document.append(term_frequency(text))

    idf = idf_from_counts(counts_per_document)
    vocabulary = sorted(idf)  # mots tries : meme ordre partout

    # Une ligne par mot, une colonne par document.
    matrix = []
    for word in vocabulary:
        row = []
        for counts in counts_per_document:
            if word in counts:
                row.append(counts[word] * idf[word])
            else:
                row.append(0.0)
        matrix.append(row)

    return {
        "matrix": matrix,                    # M mots x N documents
        "doc_matrix": transpose(matrix),     # N documents x M mots
        "vocabulary": vocabulary,
        "filenames": filenames,
        "idf": idf,
    }


def load_corpus(directory):
    """Retourne le corpus de `directory` (calcule une seule fois, puis garde en memoire)."""
    if directory not in _CORPUS_CACHE:
        _CORPUS_CACHE[directory] = _build_corpus(directory)
    return _CORPUS_CACHE[directory]


def clear_cache():
    """Vide le cache (a appeler si le contenu du dossier a change)."""
    _CORPUS_CACHE.clear()


def build_tfidf_matrix(directory):
    """Tache 9 : retourne le tuple (matrix, vocabulary, filenames).

    matrix : liste de listes, une ligne par mot (M), une colonne par document (N).
    vocabulary et filenames : listes triees, dans l'ordre des lignes et des colonnes.
    """
    corpus = _build_corpus(directory)
    return corpus["matrix"], corpus["vocabulary"], corpus["filenames"]


# ---------------------------------------------------------------------------
# Fonctionnalites de la partie I (taches 11 et 12) - publiees pour A
# ---------------------------------------------------------------------------

def get_unimportant_words(cleaned_dir):
    """Tache 11 : mots dont le TF-IDF est nul dans tous les fichiers."""
    corpus = load_corpus(cleaned_dir)
    unimportant = []
    for index in range(len(corpus["vocabulary"])):
        all_zero = True
        for score in corpus["matrix"][index]:
            if score != 0:
                all_zero = False
        if all_zero:
            unimportant.append(corpus["vocabulary"][index])
    return unimportant


def get_highest_tfidf_words(cleaned_dir):
    """Tache 12 : mot(s) ayant le score TF-IDF le plus eleve du corpus.

    Retourne une liste (plusieurs mots en cas d'egalite), vide si tous les scores sont nuls.
    """
    corpus = load_corpus(cleaned_dir)

    highest_score = 0.0
    for row in corpus["matrix"]:
        for score in row:
            if score > highest_score:
                highest_score = score
    if highest_score == 0.0:
        return []

    best_words = []
    for index in range(len(corpus["vocabulary"])):
        for score in corpus["matrix"][index]:
            if score == highest_score:
                best_words.append(corpus["vocabulary"][index])
                break
    return best_words

def get_top_tfidf_words(cleaned_dir, count=10):
    """Retourne les `count` mots au TF-IDF le plus eleve, sous la forme (mot, score, fichier).

    Chaque mot compte une seule fois, avec son meilleur score dans un document.
    Classement decroissant ; a egalite, ordre alphabetique.
    """
    corpus = load_corpus(cleaned_dir)

    # Un candidat par mot : son meilleur score et le fichier correspondant.
    candidates = []
    for index in range(len(corpus["vocabulary"])):
        best_score = 0.0
        best_file = ""
        for column in range(len(corpus["filenames"])):
            score = corpus["matrix"][index][column]
            if score > best_score:
                best_score = score
                best_file = corpus["filenames"][column]
        if best_score > 0:
            candidates.append((corpus["vocabulary"][index], best_score, best_file))

    # Selection des `count` meilleurs, sans fonction de tri predefinie.
    top = []
    while len(top) < count and len(candidates) > 0:
        best_position = 0
        for position in range(1, len(candidates)):
            if candidates[position][1] > candidates[best_position][1]:
                best_position = position
        top.append(candidates.pop(best_position))
    return top
"""retrieval.py - couloir de B : de la question au couple (document, mot-cle).

Taches 17 a 21 et 23 :
    17  tokeniser la question (avec `tokenize` de A)
    18  mots de la question presents dans le corpus
    19  vecteur TF-IDF de la question
    20  produit scalaire, norme, similarite cosinus
    21  document le plus pertinent
    23  mot au score TF-IDF le plus eleve dans la question

Fonction publiee pour A : analyse_question(question, cleaned_dir)
"""

import math

import tfidf
from preprocessing import tokenize  # contrat avec A (point de contact 1)


# ---------------------------------------------------------------------------
# Tache 18 : mots de la question presents dans le corpus
# ---------------------------------------------------------------------------

def words_in_corpus(question_tokens, vocabulary):
    """Retourne les mots de la question presents dans le vocabulaire (sans doublon, dans l'ordre)."""
    known_words = {}
    for word in vocabulary:
        known_words[word] = True

    found = []
    already_seen = {}
    for word in question_tokens:
        if word in known_words and word not in already_seen:
            found.append(word)
            already_seen[word] = True
    return found


# ---------------------------------------------------------------------------
# Tache 19 : vecteur TF-IDF de la question
# ---------------------------------------------------------------------------

def question_tfidf_vector(question_tokens, vocabulary, idf):
    """Retourne le vecteur TF-IDF de la question, de longueur M (taille du vocabulaire).

    TF = nombre d'occurrences du mot dans la question (0 s'il est absent).
    IDF = celui du corpus. Les mots de la question absents du corpus sont ignores.
    """
    position = {}
    for index in range(len(vocabulary)):
        position[vocabulary[index]] = index

    vector = []
    for _ in range(len(vocabulary)):
        vector.append(0.0)

    for word in question_tokens:
        if word in position:
            vector[position[word]] += idf[word]  # +1 occurrence x IDF
    return vector


# ---------------------------------------------------------------------------
# Tache 20 : similarite cosinus
# ---------------------------------------------------------------------------

def dot_product(vector_a, vector_b):
    """Produit scalaire de deux vecteurs de meme longueur."""
    total = 0.0
    for index in range(len(vector_a)):
        total += vector_a[index] * vector_b[index]
    return total


def vector_norm(vector):
    """Norme d'un vecteur : racine carree de la somme des carres."""
    total = 0.0
    for value in vector:
        total += value * value
    return math.sqrt(total)


def cosine_similarity(vector_a, vector_b):
    """Similarite cosinus ; retourne 0.0 si l'un des vecteurs est nul."""
    norm_product = vector_norm(vector_a) * vector_norm(vector_b)
    if norm_product == 0:
        return 0.0
    return dot_product(vector_a, vector_b) / norm_product


# ---------------------------------------------------------------------------
# Tache 21 : document le plus pertinent
# ---------------------------------------------------------------------------

def most_relevant_document(doc_matrix, question_vector, filenames):
    """Retourne le nom du document le plus proche de la question.

    doc_matrix : N documents x M mots. En cas d'egalite, le premier document (ordre trie) gagne.
    """
    best_index = 0
    best_score = -1.0
    for index in range(len(doc_matrix)):
        score = cosine_similarity(question_vector, doc_matrix[index])
        if score > best_score:
            best_score = score
            best_index = index
    return filenames[best_index]


# ---------------------------------------------------------------------------
# Tache 23 : mot-cle de la question
# ---------------------------------------------------------------------------

def highest_tfidf_word(vector, vocabulary):
    """Retourne le mot au score le plus eleve du vecteur, ou None si tous les scores sont nuls."""
    best_index = -1
    best_score = 0.0
    for index in range(len(vector)):
        if vector[index] > best_score:
            best_score = vector[index]
            best_index = index
    if best_index == -1:
        return None
    return vocabulary[best_index]


# ---------------------------------------------------------------------------
# Point d'entree publie pour A (point de contact 3)
# ---------------------------------------------------------------------------

def analyse_question(question, cleaned_dir):
    """Retourne (nom du fichier de cleaned_dir, mot-cle) pour une question.

    Retourne (None, None) si la question ne contient aucun mot utile : question vide,
    mots absents du corpus, ou mots presents dans tous les documents (IDF nul).
    """
    corpus = tfidf.load_corpus(cleaned_dir)
    vocabulary = corpus["vocabulary"]

    tokens = tokenize(question)
    if len(words_in_corpus(tokens, vocabulary)) == 0:
        return None, None

    vector = question_tfidf_vector(tokens, vocabulary, corpus["idf"])
    keyword = highest_tfidf_word(vector, vocabulary)
    if keyword is None:
        return None, None

    filename = most_relevant_document(corpus["doc_matrix"], vector, corpus["filenames"])
    return filename, keyword

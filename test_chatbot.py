"""test_chatbot.py - tests de B (tache 28).

Lancement : python test_chatbot.py   (depuis la racine du projet)
Utilise le mini corpus `test_corpus/` (3 petits textes deja nettoyes).
"""

import math
import os

import retrieval
import tfidf

TEST_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "test_corpus")
failures = []


def check(condition, message):
    """Enregistre un echec si la condition est fausse."""
    if condition:
        print("  OK   " + message)
    else:
        print("  ECHEC " + message)
        failures.append(message)


def almost_equal(first, second):
    return abs(first - second) < 1e-9


def test_term_frequency():
    print("TF")
    counts = tfidf.term_frequency("le le la\nle")
    check(counts == {"le": 3, "la": 1}, "comptage des occurrences")
    check(tfidf.term_frequency("") == {}, "texte vide")


def test_idf():
    print("IDF")
    idf = tfidf.compute_idf(TEST_DIR)
    check(almost_equal(idf["le"], 0.0), "mot present dans tous les documents : IDF = 0")
    check(almost_equal(idf["climat"], math.log10(3)), "mot dans 1 document sur 3")
    check(almost_equal(idf["nation"], math.log10(3 / 2)), "mot dans 2 documents sur 3")


def test_matrix():
    print("Matrice TF-IDF")
    matrix, vocabulary, filenames = tfidf.build_tfidf_matrix(TEST_DIR)
    check(filenames == ["doc_a.txt", "doc_b.txt", "doc_c.txt"], "fichiers tries")
    check(vocabulary == sorted(vocabulary), "vocabulaire trie")
    check(len(matrix) == len(vocabulary), "une ligne par mot")
    check(len(matrix[0]) == 3, "une colonne par document")
    row = matrix[vocabulary.index("climat")]
    check(almost_equal(row[0], 2 * math.log10(3)) and row[1] == 0 and row[2] == 0,
          "TF-IDF de 'climat' (2 occurrences dans doc_a)")


def test_transpose():
    print("Transposition")
    check(tfidf.transpose([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]], "matrice 2x3")
    check(tfidf.transpose([]) == [], "matrice vide")


def test_part_one_features():
    print("Fonctionnalites partie I")
    unimportant = tfidf.get_unimportant_words(TEST_DIR)
    for word in ["le", "la", "est", "une", "pour"]:
        check(word in unimportant, "'" + word + "' est un mot non important")
    check("climat" not in unimportant, "'climat' est un mot important")
    highest = tfidf.get_highest_tfidf_words(TEST_DIR)
    check(sorted(highest) == ["budget", "climat", "sport"], "mots au score maximal")


def test_cosine():
    print("Similarite cosinus")
    check(retrieval.dot_product([1, 2, 3], [4, 5, 6]) == 32, "produit scalaire")
    check(almost_equal(retrieval.vector_norm([3, 4]), 5.0), "norme")
    check(almost_equal(retrieval.cosine_similarity([1, 2, 3], [1, 2, 3]), 1.0), "vecteurs identiques")
    check(almost_equal(retrieval.cosine_similarity([1, 0], [0, 1]), 0.0), "vecteurs orthogonaux")
    check(retrieval.cosine_similarity([0, 0], [1, 2]) == 0.0, "vecteur nul : pas de division par zero")


def test_question_pipeline():
    print("Analyse de questions")
    corpus = tfidf.load_corpus(TEST_DIR)
    vector = retrieval.question_tfidf_vector(["climat", "climat"], corpus["vocabulary"], corpus["idf"])
    check(len(vector) == len(corpus["vocabulary"]), "vecteur de longueur M")
    check(almost_equal(vector[corpus["vocabulary"].index("climat")], 2 * math.log10(3)),
          "TF de la question = nombre d'occurrences")
    check(retrieval.words_in_corpus(["que", "nation", "xyz", "nation"], corpus["vocabulary"]) == ["nation"],
          "intersection sans doublon")

    check(retrieval.analyse_question("Que fait la nation pour le climat ?", TEST_DIR) == ("doc_a.txt", "climat"),
          "question sur le climat -> doc_a / climat")
    check(retrieval.analyse_question("Parle-moi du sport", TEST_DIR) == ("doc_c.txt", "sport"),
          "question sur le sport -> doc_c / sport")
    check(retrieval.analyse_question("Et le budget ?", TEST_DIR) == ("doc_b.txt", "budget"),
          "question sur le budget -> doc_b / budget")


def test_edge_cases():
    print("Cas limites")
    check(retrieval.analyse_question("", TEST_DIR) == (None, None), "question vide")
    check(retrieval.analyse_question("???", TEST_DIR) == (None, None), "ponctuation seule")
    check(retrieval.analyse_question("xyz qwerty", TEST_DIR) == (None, None), "mots absents du corpus")
    check(retrieval.analyse_question("le la est", TEST_DIR) == (None, None), "mots a IDF nul uniquement")
    check(tfidf.load_corpus(TEST_DIR) is tfidf.load_corpus(TEST_DIR), "corpus garde en memoire (cache)")


if __name__ == "__main__":
    test_term_frequency()
    test_idf()
    test_matrix()
    test_transpose()
    test_part_one_features()
    test_cosine()
    test_question_pipeline()
    test_edge_cases()
    print()
    if failures:
        print(str(len(failures)) + " test(s) en echec.")
    else:
        print("Tous les tests passent.")

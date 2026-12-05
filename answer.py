"""answer.py - couloir de A : construction de la reponse (taches 22, 24, 25).

Fonction publiee pour main.py : build_answer(question, cleaned_filename, word)
"""

# Debuts de reponse selon le debut de la question (a completer, aussi en francais).
QUESTION_STARTERS = {
    "How": "After analysing the text, ",
    "Why": "Because ",
    "Can you": "Yes, of course! ",
}


def cleaned_to_speech_filename(cleaned_filename):
    """TODO (A, tache 22) : nom dans cleaned/ -> chemin du fichier correspondant dans speeches/."""
    raise NotImplementedError("Tache 22 : a ecrire par A")


def find_sentence(speech_path, word):
    """TODO (A, tache 24) : phrase (entre deux points) contenant la premiere occurrence de `word`.

    A chercher dans speeches/ (cleaned/ n'a plus de points), en comparant en minuscules.
    """
    raise NotImplementedError("Tache 24 : a ecrire par A")


def format_answer(question, sentence):
    """TODO (A, tache 25) : majuscule initiale, point final, debut adapte a la question."""
    raise NotImplementedError("Tache 25 : a ecrire par A")


def build_answer(question, cleaned_filename, word):
    """Contrat avec B/main : question brute + fichier de cleaned/ + mot-cle -> reponse finale."""
    speech_path = cleaned_to_speech_filename(cleaned_filename)
    sentence = find_sentence(speech_path, word)
    return format_answer(question, sentence)

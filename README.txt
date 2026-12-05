MY FIRST CHATBOT - Python for Databases (projet 1)
===================================================

Chatbot base sur la methode TF-IDF : il repond a une question en retrouvant,
dans un corpus de discours d'investiture, le document le plus proche puis la
phrase qui contient le mot-cle de la question.

Prerequis
---------
- Python 3.8 ou plus recent.
- Aucune bibliotheque externe : seuls les modules standard `os` et `math` sont utilises.

Contenu du projet
-----------------
main.py             Programme principal (menus, mode chatbot)
config.py           Constantes (dossiers speeches/ et cleaned/)
preprocessing.py    Noms de presidents, nettoyage du texte, tokenisation
analysis.py         Analyses de la partie I (Chirac, "nation", climat)
answer.py           Construction de la reponse (phrase, mise en forme)
tfidf.py            TF, IDF, matrice TF-IDF, fonctionnalites de la partie I
retrieval.py        De la question au document et au mot-cle (cosinus)
test_chatbot.py     Tests automatiques (utilise test_corpus/)
test_corpus/        Mini corpus de 3 textes pour les tests
speeches/           Discours d'origine (fournis avec le sujet)
cleaned/            Discours nettoyes (crees par le programme)

Lancement
---------
1. Placer les 8 fichiers du sujet dans le dossier speeches/.
2. Depuis la racine du projet, lancer :   python main.py
3. TODO (A) : indiquer ici comment generer cleaned/ (option de menu ou
   lancement automatique au demarrage).

Utilisation du menu
-------------------
1 - Fonctionnalites de la partie I : mots non importants, score TF-IDF maximal,
    mots de Chirac, mentions de "nation", climat et ecologie.
2 - Mode chatbot : taper une question ; "q" pour revenir au menu.
0 - Quitter.

Tests
-----
    python test_chatbot.py

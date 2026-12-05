MY FIRST CHATBOT — Daniel (A) / Léa (B)

PRÉREQUIS
Python 3.8 ou supérieur. La partie A du chatbot n’utilise que le module os
et les fonctions de base de Python. Aucun paquet à installer pour A.

INSTALLATION
1. Placez les huit .txt du sujet dans speeches/, à côté de main.py.
   Conservez si possible les noms des originaux fournis par l’enseignant.
   Si vous n’avez que les textes du chat, enregistrez-les séparément en UTF-8,
   dans cet ordre (noms proposés, pas nécessairement les noms officiels) :
     1. Nomination_Chirac2.txt
     2. Nomination_Giscard d’Estaing.txt
     3. Nomination_Hollande.txt
     4. Nomination_Macron.txt
     5. Nomination_Mitterrand1.txt
     6. Nomination_Mitterrand2.txt
     7. Nomination_Sarkozy.txt
     8. Nomination_Chirac1.txt
   Ne copiez pas le PDF ou le plan dans speeches/.
2. Lancez : python preprocessing.py
   cleaned/ doit contenir 8 copies avec les mêmes noms que les originaux.
   Si vous renommez une source, retirez l’ancienne copie signalée dans cleaned/.
3. Lancez : python main.py (ou python3 main.py selon l’installation).
   Le programme refait le nettoyage au démarrage avant de charger B.

UTILISATION
1 : analyses. Les choix 3 à 6 fonctionnent sans les fichiers de Léa.
    Les choix 1 et 2 dépendent de tfidf.py.
2 : questions, avec retrieval.py. « /retour » revient au menu.
0 : quitte depuis le menu principal ou revient depuis le menu d’analyse.

FICHIERS
config.py        : chemins du corpus, relatifs à la racine du projet.
preprocessing.py : liste des fichiers, présidents, tokenize et nettoyage.
analysis.py      : fréquences Chirac, « nation », climat et écologie.
answer.py        : recherche de la première phrase et format de la réponse.
main.py          : menus et intégration des fonctions de B.
README.txt       : démarrage, usage et vérifications.
rapport_A.pdf    : bilan court de la partie A, à relire avant remise.
speeches/        : discours sources en UTF-8.
cleaned/         : copies nettoyées générées en UTF-8.
tfidf.py         : partie B, à intégrer, non générée ici.
retrieval.py     : partie B, à intégrer, non générée ici.
test_chatbot.py  : tests du binôme prévus côté B, non générés ici.
test_corpus/     : mini-corpus prévu côté B, non généré ici.

VÉRIFICATIONS MANUELLES À FAIRE
- Dans Python : from preprocessing import tokenize
  Puis : tokenize("Elle-même et l’État.")
  Attendu : ['elle', 'même', 'et', 'l', 'état'].
- Option 1 puis 6 : six noms distincts, si les huit sources sont en place.
- Dans Python : from answer import first_sentence_with_word
  Puis : first_sentence_with_word("Le microclimat change. Le Climat évolue.", "climat")
  Attendu : 'Le Climat évolue'.
- Avec B, poser : « Peux-tu me dire comment une nation peut-elle prendre soin
  du climat ? » Comparer le résultat à l’exemple du sujet (Macron, « climat »).
  Le nom réel du fichier peut différer. Tester aussi une question vide et une
  question dont aucun mot n’appartient au corpus.
- À valider avec B : si le meilleur mot de la question est absent du document
  choisi, le signaler ou convenir d’un mot de repli qui y figure. A affiche
  déjà un message explicite si le mot est absent. Aucun résultat n’est forcé.

CONVENTIONS ET LIMITES
Les accents et les nombres sont conservés. « nation » est compté comme mot
entier, au singulier. Climat et écologie sont repérés par mots et expressions,
pas par compréhension du sens. Une phrase est séparée par un point, comme
demandé par le sujet ; les abréviations peuvent aussi créer une coupure.
La question d’exemple est en français dans la capture du sujet ; les débuts de
réponse anglais ne traduisent pas la question ni le discours.

DATES
Le sujet annonce le 2 décembre 2026 à 12 h pour le dépôt et une soutenance le
2 décembre pendant la séance. Le 5 décembre 2026 est la cible du plan interne,
pas une prolongation confirmée. Vérifier la situation sur Moodle et auprès de
l’enseignant avant de considérer le dépôt comme possible.

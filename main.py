"""main.py - couloir de A : menus et boucle du chatbot (taches 16 et 26).

Lancement : python main.py   (depuis la racine du projet)
"""

import analysis
import answer
import config
import retrieval
import tfidf


def show_unimplemented(error):
    """Affiche un message clair quand une tache n'est pas encore ecrite."""
    print("  (pas encore disponible : " + str(error) + ")")


def part_one_menu():
    """Menu des fonctionnalites de la partie I."""
    while True:
        print("\n--- Partie I : analyse du corpus ---")
        print("1. Mots les moins importants du corpus")
        print("2. Mot(s) au TF-IDF le plus eleve")
        print("3. Mots les plus utilises par Chirac (hors mots vides)")
        print("4. Presidents qui parlent de la nation")
        print("5. Presidents qui parlent de climat ou d'ecologie")
        print("0. Retour")
        choice = input("Votre choix : ")

        try:
            if choice == "1":
                print(tfidf.get_unimportant_words(config.CLEANED_DIR))
            elif choice == "2":
                print(tfidf.get_highest_tfidf_words(config.CLEANED_DIR))
            elif choice == "3":
                print(analysis.most_used_words_by_president(config.CLEANED_DIR, "Chirac"))
            elif choice == "4":
                print(analysis.presidents_mentioning_word(config.CLEANED_DIR, "nation"))
            elif choice == "5":
                print(analysis.presidents_on_climate_or_ecology(config.CLEANED_DIR))
            elif choice == "0":
                return
            else:
                print("Choix invalide.")
        except NotImplementedError as error:
            show_unimplemented(error)


def chatbot_mode():
    """Boucle de questions du chatbot ; 'q' pour revenir au menu."""
    print("\n--- Chatbot --- (tapez 'q' pour revenir au menu)")
    while True:
        question = input("Votre question : ")
        if question == "q":
            return

        cleaned_filename, keyword = retrieval.analyse_question(question, config.CLEANED_DIR)
        if cleaned_filename is None:
            print("Je n'ai trouve aucun mot utile dans votre question. Reformulez-la.")
            continue

        try:
            print(answer.build_answer(question, cleaned_filename, keyword))
        except NotImplementedError as error:
            show_unimplemented(error)
            print("  Document : " + cleaned_filename + " / mot-cle : " + keyword)


def main():
    """Menu principal."""
    while True:
        print("\n=== My First Chatbot ===")
        print("1. Fonctionnalites de la partie I")
        print("2. Mode chatbot")
        print("0. Quitter")
        choice = input("Votre choix : ")
        if choice == "1":
            part_one_menu()
        elif choice == "2":
            chatbot_mode()
        elif choice == "0":
            print("Au revoir !")
            return
        else:
            print("Choix invalide.")


if __name__ == "__main__":
    main()

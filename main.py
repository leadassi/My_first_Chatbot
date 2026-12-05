"""Interface en ligne de commande. Les modules de B sont chargés au besoin."""

from analysis import climate_ecology_mentions, most_frequent_chirac_words, nation_mentions
from answer import build_answer
from config import CLEANED_DIR
from preprocessing import generate_cleaned_files, list_presidents


def show_list(values):
    print(", ".join(values) if values else "Aucun résultat.")


def show_tfidf(choice):
    try:
        if choice == "1":
            from tfidf import get_unimportant_words as selected_function
        else:
            from tfidf import get_highest_tfidf_words as selected_function
    except ImportError as error:
        print(f"Analyse TF-IDF indisponible : vérifiez tfidf.py (partie B). [{error}]")
        return
    show_list(selected_function(CLEANED_DIR))


def analysis_menu():
    while True:
        print("\n--- Partie I : analyse ---")
        print("1. Mots non importants (TF-IDF nul)")
        print("2. Mots au TF-IDF maximal")
        print("3. Mots les plus fréquents de Chirac")
        print("4. Mentions de « nation »")
        print("5. Climat et écologie")
        print("6. Liste des présidents\n0. Retour")
        choice = input("> ").strip()
        if choice == "0":
            return
        if choice in {"1", "2"}:
            show_tfidf(choice)
        elif choice == "3":
            words, frequency = most_frequent_chirac_words()
            if words:
                print(f"{frequency} occurrence(s) par mot :")
            show_list(words)
        elif choice == "4":
            counts, leaders = nation_mentions()
            for name, count in counts.items():
                print(f"{name} : {count}")
            print("En tête :", end=" ")
            show_list(leaders)
        elif choice == "5":
            for category, names in climate_ecology_mentions().items():
                print(category.capitalize() + " :", end=" ")
                show_list(names)
        elif choice == "6":
            show_list(list_presidents())
        else:
            print("Choix inconnu.")


def chatbot_menu():
    try:
        from retrieval import analyse_question
    except ImportError as error:
        print(f"Chatbot indisponible : vérifiez retrieval.py (partie B). [{error}]")
        return
    print("\n--- Partie II : chatbot ---")
    print("Posez une question en français. Tapez /retour pour revenir au menu.")
    while True:
        question = input("Vous : ").strip()
        if question.lower() == "/retour":
            return
        if not question:
            print("Chatbot : La question est vide.")
            continue
        filename, word = analyse_question(question, CLEANED_DIR)
        if filename is None or word is None:
            print("Chatbot : Je n’ai pas trouvé de passage pour cette question.")
        else:
            print("Chatbot :", build_answer(question, filename, word))


def main():
    try:
        files = generate_cleaned_files()
    except (OSError, ValueError) as error:
        print(f"Nettoyage impossible : {error}")
        return
    if len(files) != 8:
        print(f"Attention : {len(files)} discours trouvé(s) ; le sujet en prévoit 8.")
    try:
        while True:
            print("\n--- My First Chatbot ---")
            print("1. Analyser les discours\n2. Poser une question\n0. Quitter")
            choice = input("> ").strip()
            if choice == "0":
                return
            if choice == "1":
                analysis_menu()
            elif choice == "2":
                chatbot_menu()
            else:
                print("Choix inconnu.")
    except (EOFError, KeyboardInterrupt):
        print("\nFin du programme.")


if __name__ == "__main__":
    main()

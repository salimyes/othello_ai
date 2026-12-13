import time
from board import Board
from ai import minmax_alpha_beta
from ai_old import minmax

def main():
    jeu = Board()
    joueur_actuel = 1  # 1 = Noir, -1 = Blanc

    # paramètres par défaut pour les deux IA
    algo_noir = "alphabeta"
    strategie_noir = "mixte"
    profondeur_noir = 4

    algo_blanc = "alphabeta"
    strategie_blanc = "mixte"
    profondeur_blanc = 4

    algos_valides = ["minmax", "alphabeta"]
    strategies_valides = ["absolue", "positionnelle", "mobilite", "mixte"]

    # choix des paramètres pour le joueur Noir
    print("-Configuration de l'IA Noir-")
    while True:
        choix = input("Algorithme pour Noir (minmax / alphabeta, par défaut alphabeta) : ").strip().lower()
        if choix == "":
            break
        if choix in algos_valides:
            algo_noir = choix
            break
        print("Choix invalide. Tapez minmax ou alphabeta.")

    while True:
        choix = input("Stratégie pour Noir (absolue / positionnelle / mobilite / mixte, par défaut mixte) : ").strip().lower()
        if choix == "":
            break
        if choix in strategies_valides:
            strategie_noir = choix
            break
        print("Choix invalide. Tapez absolue, positionnelle, mobilite ou mixte.")

    while True:
        try:
            profondeur_input = input("Profondeur pour Noir (1 à 10, par défaut 4) : ")
            if profondeur_input == "":
                break
            profondeur_noir = int(profondeur_input)
            if 1 <= profondeur_noir <= 10:
                break
            else:
                print("Veuillez entrer un nombre entre 1 et 10.")
        except ValueError:
            print("Entrée invalide. Veuillez entrer un nombre entier.")

    # choix des paramètres pour le joueur Blanc
    print("\n-Configuration de l'IA Blanc-")
    while True:
        choix = input("Algorithme pour Blanc (minmax / alphabeta, par défaut alphabeta) : ").strip().lower()
        if choix == "":
            break
        if choix in algos_valides:
            algo_blanc = choix
            break
        print("Choix invalide. Tapez minmax ou alphabeta.")

    while True:
        choix = input("Stratégie pour Blanc (absolue / positionnelle / mobilite / mixte, par défaut mixte) : ").strip().lower()
        if choix == "":
            break
        if choix in strategies_valides:
            strategie_blanc = choix
            break
        print("Choix invalide. Tapez absolue, positionnelle, mobilite ou mixte.")

    while True:
        try:
            profondeur_input = input("Profondeur pour Blanc (1 à 10, par défaut 4) : ")
            if profondeur_input == "":
                break
            profondeur_blanc = int(profondeur_input)
            if 1 <= profondeur_blanc <= 10:
                break
            else:
                print("Veuillez entrer un nombre entre 1 et 10.")
        except ValueError:
            print("Entrée invalide. Veuillez entrer un nombre entier.")

    # compteurs de temps et de noeuds pour toute la partie
    temps_total_noir = 0.0
    temps_total_blanc = 0.0
    noeuds_total_noir = 0
    noeuds_total_blanc = 0

    # liste pour enregistrer l'historique dans un fichier texte à la fin
    historique = []
    historique.append("-CONFIGURATION DU MATCH-")
    historique.append(f"Noir  : algo={algo_noir}, strategie={strategie_noir}, profondeur={profondeur_noir}")
    historique.append(f"Blanc : algo={algo_blanc}, strategie={strategie_blanc}, profondeur={profondeur_blanc}")
    historique.append("")
    historique.append("-DÉROULEMENT DE LA PARTIE-")

    print("\n-DÉBUT DE LA PARTIE-")

    while not jeu.is_game_over():
        jeu.display()
        
        nom_joueur = "Noir" if joueur_actuel == 1 else "Blanc"
        print(f"\n-Tour de {nom_joueur}-")

        coups_possibles = jeu.get_valid_moves(joueur_actuel)

        if not coups_possibles:
            print("Aucun coup possible. Tour passé.")
            historique.append(f"{nom_joueur} : aucun coup possible (tour passé)")
            joueur_actuel = -joueur_actuel
            continue

        # TOUR DE L'IA NOIR
        if joueur_actuel == 1:
            print(f"L'IA Noir réfléchit ({algo_noir}, {strategie_noir}, Profondeur {profondeur_noir})...")
            # on mesure le temps de calcul du coup
            debut = time.time()
            if algo_noir == "minmax":
                score_estime, meilleur_coup, noeuds = minmax(jeu, profondeur_noir, joueur_actuel, 1, strategie=strategie_noir)
            else:
                score_estime, meilleur_coup, noeuds = minmax_alpha_beta(jeu, profondeur_noir, joueur_actuel, 1, strategie=strategie_noir)
            temps_coup = round(time.time() - debut, 4)

            temps_total_noir += temps_coup
            noeuds_total_noir += noeuds

            print(f"L'IA Noir a choisi de jouer en {meilleur_coup} (Score estimé : {score_estime} / Temps : {temps_coup}s / Noeuds : {noeuds})")
            historique.append(f"Noir / Coup : {meilleur_coup} / Score estimé : {score_estime} / Temps : {temps_coup}s / Noeuds : {noeuds}")
            jeu.apply_move(meilleur_coup[0], meilleur_coup[1], joueur_actuel)

        # TOUR DE L'IA BLANC
        else:
            print(f"L'IA Blanc réfléchit ({algo_blanc}, {strategie_blanc}, Profondeur {profondeur_blanc})...")
            # on mesure le temps de calcul du coup
            debut = time.time()
            if algo_blanc == "minmax":
                score_estime, meilleur_coup, noeuds = minmax(jeu, profondeur_blanc, joueur_actuel, -1, strategie=strategie_blanc)
            else:
                score_estime, meilleur_coup, noeuds = minmax_alpha_beta(jeu, profondeur_blanc, joueur_actuel, -1, strategie=strategie_blanc)
            temps_coup = round(time.time() - debut, 4)

            temps_total_blanc += temps_coup
            noeuds_total_blanc += noeuds

            print(f"L'IA Blanc a choisi de jouer en {meilleur_coup} (Score estimé : {score_estime} / Temps : {temps_coup}s / Noeuds : {noeuds})")
            historique.append(f"Blanc / Coup : {meilleur_coup} / Score estimé : {score_estime} / Temps : {temps_coup}s / Noeuds : {noeuds}")
            jeu.apply_move(meilleur_coup[0], meilleur_coup[1], joueur_actuel)

        # Fin du tour, on passe à l'autre joueur
        joueur_actuel = -joueur_actuel

    # Affichage des résultats finaux
    print("\n-FIN DE LA PARTIE-")
    jeu.display()
    score_noir, score_blanc = jeu.get_scores()
    temps_total_noir = round(temps_total_noir, 4)
    temps_total_blanc = round(temps_total_blanc, 4)
    
    print(f"\nScore final -> Noir: {score_noir} | Blanc: {score_blanc}")
    if score_noir > score_blanc:
        resultat = "Victoire du Noir !"
    elif score_blanc > score_noir:
        resultat = "Victoire du Blanc !"
    else:
        resultat = "Égalité parfaite !"
    print(resultat)

    print(f"Bilan Noir  -> Temps total : {temps_total_noir}s / Noeuds explorés : {noeuds_total_noir}")
    print(f"Bilan Blanc -> Temps total : {temps_total_blanc}s / Noeuds explorés : {noeuds_total_blanc}")

    # on ajoute le bilan final et on sauvegarde tout dans le fichier texte
    historique.append("")
    historique.append("-BILAN FINAL-")
    historique.append(f"Score final -> Noir: {score_noir} | Blanc: {score_blanc}")
    historique.append(resultat)
    historique.append(f"Noir  -> Temps total : {temps_total_noir}s / Noeuds explorés : {noeuds_total_noir}")
    historique.append(f"Blanc -> Temps total : {temps_total_blanc}s / Noeuds explorés : {noeuds_total_blanc}")

    with open("historique_partie.txt", "w", encoding="utf-8") as f:
        for ligne in historique:
            f.write(ligne + "\n")
    print("\nHistorique enregistré dans historique_partie.txt")

if __name__ == "__main__":
    main()
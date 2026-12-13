import time
from board import Board
from ai import minmax_alpha_beta
from ai_old import minmax

def main():
    jeu = Board()
    joueur_actuel = 1  # 1 = Noir (Humain), -1 = Blanc (IA)
    couleur_ia = -1    # L'IA contrôle les Blancs
    profondeur_ia = 7  # L'IA anticipe 7 demi-coups à l'avance
    strategie_ia = "mixte"

    # L'utilisateur peut choisir la profondeur de l'IA
    while True:
        try:
            profondeur_input = input("Choisissez la profondeur de l'IA (1 à 10, par défaut 7) : ")
            if profondeur_input == "":
                break  # On garde la valeur par défaut
            profondeur_ia = int(profondeur_input)
            if 1 <= profondeur_ia <= 10:
                break
            else:
                print("Veuillez entrer un nombre entre 1 et 10.")
        except ValueError:
            print("Entrée invalide. Veuillez entrer un nombre entier.")

    # on choisit la stratégie de l'IA
    strategies_valides = ["absolue", "positionnelle", "mobilite", "mixte"]
    while True:
        strategie_input = input("Choisissez la stratégie de l'IA (absolue / positionnelle / mobilite / mixte, par défaut mixte) : ").strip().lower()
        if strategie_input == "":
            break
        if strategie_input in strategies_valides:
            strategie_ia = strategie_input
            break
        print("Stratégie invalide. Tapez absolue, positionnelle, mobilite ou mixte.")

    print("-DÉBUT DE LA PARTIE-")

    while not jeu.is_game_over():
        jeu.display()
        
        nom_joueur = "Noir" if joueur_actuel == 1 else "Blanc"
        print(f"\n-Tour de {nom_joueur}-")

        coups_possibles = jeu.get_valid_moves(joueur_actuel)

        if not coups_possibles:
            print("Aucun coup possible. Tour passé.")
            joueur_actuel = -joueur_actuel
            continue

        # TOUR DU JOUEUR HUMAIN
        if joueur_actuel == 1:
            
            print(f"Coups légaux : {coups_possibles}")
            coup_valide = False
            while not coup_valide:
                try:
                    choix = input("Où voulez-vous jouer ? (ex: 2,3) : ")
                    ligne, colonne = map(int, choix.split(','))
                    
                    if (ligne, colonne) in coups_possibles:
                        jeu.apply_move(ligne, colonne, joueur_actuel)
                        coup_valide = True
                    else:
                        print("Coup invalide. Réessayez.")
                except ValueError:
                    print("Format incorrect. Utilisez ligne,colonne sans espaces.")
            
      # TOUR DE L'IA
        else:
            print(f"L'IA réfléchit (Profondeur {profondeur_ia}, stratégie {strategie_ia})...")
            # l'ia analyse l'arbre de recherche et récupère le meilleur coup
            debut = time.time()
            score_estime, meilleur_coup, noeuds = minmax_alpha_beta(jeu, profondeur_ia, joueur_actuel, couleur_ia, strategie=strategie_ia)
            temps_coup = round(time.time() - debut, 4)
            print(f"L'IA a choisi de jouer en {meilleur_coup} (Score estimé du plateau : {score_estime} | Temps : {temps_coup}s | Noeuds : {noeuds})")
            jeu.apply_move(meilleur_coup[0], meilleur_coup[1], joueur_actuel)

        # Fin du tour, on passe à l'autre joueur
        joueur_actuel = -joueur_actuel

    # Affichage des résultats finaux
    print("\n-FIN DE LA PARTIE-")
    jeu.display()
    score_noir, score_blanc = jeu.get_scores()
    
    print(f"\nScore final -> Noir: {score_noir} | Blanc: {score_blanc}")
    if score_noir > score_blanc:
        print("Victoire du Noir !")
    elif score_blanc > score_noir:
        print("Victoire du Blanc !")
    else:
        print("Égalité parfaite !")

if __name__ == "__main__":
    main()
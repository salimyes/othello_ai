from board import Board

def main_pvp():
    jeu = Board()
    joueur_actuel = 1  # Noir (1) commence toujours à Othello

    print("-DÉBUT DE LA PARTIE-")

    # La boucle tourne tant que l'un des deux joueurs peut jouer
    while not jeu.is_game_over():
        jeu.display()
        
        nom_joueur = "Noir (N)" if joueur_actuel == 1 else "Blanc (B)"
        print(f"\n-Tour du joueur {nom_joueur}-")

        coups_possibles = jeu.get_valid_moves(joueur_actuel)

        # si on n'a aucun coup légal, on passe son tour
        if len(coups_possibles) == 0:
            print("Aucun coup possible. Vous passez votre tour.")
            joueur_actuel = -joueur_actuel
            continue

        print(f"Coups légaux : {coups_possibles}")
        
        # On force l'utilisateur à entrer un coup valide
        coup_valide = False
        while not coup_valide:
            try:
                choix = input("Où voulez-vous jouer ? (format: ligne,colonne ex: 2,3) : ")
                ligne_str, col_str = choix.split(',')
                ligne, colonne = int(ligne_str), int(col_str)

                # On vérifie si ce que l'utilisateur a tapé fait partie des choix légaux
                if (ligne, colonne) in coups_possibles:
                    jeu.apply_move(ligne, colonne, joueur_actuel)
                    coup_valide = True
                else:
                    print("Ce coup n'est pas dans la liste des coups possibles. Réessayez.")
            except ValueError:
                print("Format incorrect. Tapez bien deux chiffres séparés par une virgule (ex: 2,3).")

        # Fin du tour, on donne la main à l'adversaire
        joueur_actuel = -joueur_actuel

    # Affichage des résultats à la sortie de la boucle
    print("\n-FIN DE LA PARTIE -")
    jeu.display()
    score_noir, score_blanc = jeu.get_scores()
    
    print(f"\nScore final -> Noir: {score_noir} | Blanc: {score_blanc}")
    if score_noir > score_blanc:
        print("Victoire des Noirs !")
    elif score_blanc > score_noir:
        print("Victoire des Blancs !")
    else:
        print("Égalité parfaite !")

if __name__ == "__main__":
    main_pvp()
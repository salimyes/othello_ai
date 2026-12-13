def minmax(plateau, profondeur, joueur_actuel, couleur_ia, strategie="mixte"):
    # on compte ce noeud dans le nombre total de noeuds explorés
    noeuds = 1

    # Pour que ça s'arrete il faut qu'on soit descendu assez profond ou que la partie est finie
    if profondeur == 0 or plateau.is_game_over():
        # on choisit la fonction d'évaluation selon la stratégie demandée
        if strategie == "absolue":
            score_noir, score_blanc = plateau.get_scores()
        elif strategie == "positionnelle":
            score_noir, score_blanc = plateau.evaluate_positional()
        elif strategie == "mobilite":
            score_noir, score_blanc = plateau.evaluate_mobility()
        else:
            score_noir, score_blanc = plateau.evaluate_mixed()
        # Si l'ia est Noir le score est Noir - Blanc. Si elle est Blanc c'est Blanc - Noir
        evaluation = (score_noir - score_blanc) if couleur_ia == 1 else (score_blanc - score_noir)
        return evaluation, None, noeuds

    coups_possibles = plateau.get_valid_moves(joueur_actuel)

    # si aucun coup n'est possible, on continue d'explorer avec l'autre joueur
    if not coups_possibles:
        eval_score, _, noeuds_enfant = minmax(plateau, profondeur - 1, -joueur_actuel, couleur_ia, strategie)
        noeuds += noeuds_enfant
        return eval_score, None, noeuds

    meilleur_coup = None

    # tour de l'ia (elle cherche le MAX)
    if joueur_actuel == couleur_ia:
        max_eval = float('-inf')
        for coup in coups_possibles:
            plateau_simule = plateau.clone()
            plateau_simule.apply_move(coup[0], coup[1], joueur_actuel)
            
            # on descend d'un étage (profondeur - 1) et c'est au tour de l'adversaire
            eval_score, _, noeuds_enfant = minmax(plateau_simule, profondeur - 1, -joueur_actuel, couleur_ia, strategie)
            noeuds += noeuds_enfant
            
            if eval_score > max_eval:
                max_eval = eval_score
                meilleur_coup = coup
        return max_eval, meilleur_coup, noeuds

    # tour de l'Adversaire (il cherche le min pour contrer l'ia)
    else:
        min_eval = float('inf')
        for coup in coups_possibles:
            plateau_simule = plateau.clone()
            plateau_simule.apply_move(coup[0], coup[1], joueur_actuel)
            
            # on descend d'un étage et on redonne la main à l'ia
            eval_score, _, noeuds_enfant = minmax(plateau_simule, profondeur - 1, -joueur_actuel, couleur_ia, strategie)
            noeuds += noeuds_enfant
            
            if eval_score < min_eval:
                min_eval = eval_score
                meilleur_coup = coup
        return min_eval, meilleur_coup, noeuds
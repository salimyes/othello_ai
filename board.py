import copy


class Board:
    def __init__(self):
        # grille 8x8 avec des cases vides (0)
        self.grid = [[0 for _ in range(8)] for _ in range(8)]
        
        # noir = 1 et blanc = -1
        self.grid[3][3] = -1  # blanc
        self.grid[4][4] = -1  # blanc
        self.grid[3][4] = 1   # noir
        self.grid[4][3] = 1   # noir

    def is_valid_move(self, row, col, player):
        # si la case est déjà occupée, on peut directement retourner False
        if self.grid[row][col] != 0:
            return False

        # on définit les 8 directions (décalage_ligne, décalage_colonne)
        # (-1, 0) c'est Haut, (0, 1) c'est Droite, (1, 1) c'est Diagonale Bas-Droite, 
        # (-1, -1) c'est Diagonale Haut-Gauche, (1, 0) c'est Bas, (0, -1) c'est Gauche, 
        # (-1, 1) c'est Diagonale Haut-Droite, (1, -1) c'est Diagonale Bas-Gauche
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (-1, 1), (1, -1), (1, 1)]

        # on regarde dans chaque direction pour voir si on peut capturer des pions adverses
        for dir_row, dir_col in directions:
            r = row + dir_row
            c = col + dir_col
            found_opponent = False

            # tant qu'on ne sort pas du plateau (entre 0 et 7)
            while 0 <= r < 8 and 0 <= c < 8:
                
                # si on tombe sur une case vide, on arrête de chercher dans cette direction
                if self.grid[r][c] == 0:
                    break
                
                # si on tombe sur un pion adverse, on note qu'on en a vu un et on continue
                elif self.grid[r][c] == -player:
                    found_opponent = True
                
                # Si on tombe sur notre propre pion, on vérifie si on a trouvé un pion adverse avant
                elif self.grid[r][c] == player:
                    if found_opponent:
                        return True # ce coup est valide.
                    else:
                        break # on tombe sur notre pion sans avoir vu d'adversaire avant
                
                # on avance d'une case dans la même direction
                r += dir_row
                c += dir_col

        # si on a testé les 8 directions sans trouver de prise, le coup est invalide
        return False

    def get_valid_moves(self, player):
        # on initialise une liste vide qui va contenir nos coups
        valid_moves = []
        
        # on parcourt les 8 lignes
        for row in range(8):
            # on parcourt les 8 colonnes
            for col in range(8):
                # on utilise la fonction qu'on vient de créer
                if self.is_valid_move(row, col, player):
                    # si c'est valide, on ajoute les coordonnées sous forme de tuple (ligne, colonne)
                    valid_moves.append((row, col))
                    
        return valid_moves

    def apply_move(self, row, col, player):
        # on place notre pion sur la case choisie
        self.grid[row][col] = player
        
        # on reprend les 8 directions
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (-1, 1), (1, -1), (1, 1)]
        
        # on parcour chaque direction
        for dir_row, dir_col in directions:
            r = row + dir_row
            c = col + dir_col
            pieces_to_flip = [] # liste pour mémoriser les pions adverses croisés
            
            # tant qu'on est sur le plateau et qu'on tombe sur un pion ADVERSE
            while 0 <= r < 8 and 0 <= c < 8 and self.grid[r][c] == -player:
                pieces_to_flip.append((r, c)) # On note ses coordonnées
                r += dir_row
                c += dir_col
                
            # quand la boucle while s'arrête, on regarde sur quoi on est tombé
            # si on est toujours sur le plateau ET qu'on est tombé sur NOTRE pion :
            if 0 <= r < 8 and 0 <= c < 8 and self.grid[r][c] == player:
                # C'est bon on peut retourner tous les pions qu'on avait mis de côté
                for flip_r, flip_c in pieces_to_flip:
                    self.grid[flip_r][flip_c] = player

    def get_scores(self):
        score_noir = 0
        score_blanc = 0
        
        for row in self.grid:
            for cell in row:
                if cell == 1:
                    score_noir += 1
                elif cell == -1:
                    score_blanc += 1
                    
        return score_noir, score_blanc

    def is_game_over(self):
        # on regarde si le joueur 1 (Noir) a au moins un coup possible
        coups_noir = self.get_valid_moves(1)
        
        # on regarde si le joueur 2 (Blanc) a au moins un coup possible
        coups_blanc = self.get_valid_moves(-1)
        
        # Si les deux listes sont vides, la partie est finie
        if len(coups_noir) == 0 and len(coups_blanc) == 0:
            return True
        else:
            return False

    def display(self):
        # méthode pour afficher la grille
        print("  0 1 2 3 4 5 6 7")
        for i, row in enumerate(self.grid):
            row_str = f"{i} "
            for cell in row:
                if cell == 1:
                    row_str += "N "  # N pour Noir
                elif cell == -1:
                    row_str += "B "  # B pour Blanc
                else:
                    row_str += ". "  # . pour une case vide
            print(row_str)

    def clone(self):
        nouveau_plateau = Board()
        # deepcopy pour faire des copies indépendantes de la grille
        nouveau_plateau.grid = copy.deepcopy(self.grid)
        return nouveau_plateau

    def evaluate_positional(self):
        # chaque nombre représente la valeur stratégique de la case correspondante sur le plateau.
        # -les coins valent 500 car ils sont imprenables.
        # -les cases adjacentes aux coins (-150 et -250) sont très mauvaises car elles permettent à l'adversaire de prendre le coin.
        # -les bords (30, 10) sont de bonnes zones de contrôle

        matrice_poids = [
            [ 500, -150,  30,  10,  10,  30, -150,  500],
            [-150, -250,   0,   0,   0,   0, -250, -150],
            [  30,    0,   1,   2,   2,   1,    0,   30],
            [  10,    0,   2,  16,  16,   2,    0,   10],
            [  10,    0,   2,  16,  16,   2,    0,   10],
            [  30,    0,   1,   2,   2,   1,    0,   30],
            [-150, -250,   0,   0,   0,   0, -250, -150],
            [ 500, -150,  30,  10,  10,  30, -150,  500]
        ]

        score_noir = 0
        score_blanc = 0

        # on parcourt les 64 cases de notre vrai plateau de jeu
        for ligne in range(8):
            for colonne in range(8):
                # on regarde qui possède la case actuelle
                occupant = self.grid[ligne][colonne]
                # si c'est un pion Noir (1), on ajoute le poids de cette case au score Noir
                if occupant == 1:
                    score_noir += matrice_poids[ligne][colonne]
                # si c'est un pion Blanc (-1), on ajoute le poids de cette case au score Blanc
                elif occupant == -1:
                    score_blanc += matrice_poids[ligne][colonne]

        # on retourne les deux scores calculés
        return score_noir, score_blanc

    def evaluate_mobility(self):
        # calcul de la mobilité pure
        # on utilise notre fonction existante pour compter combien de coups légaux chaque joueur possède.
        mobilite_noir = len(self.get_valid_moves(1))
        mobilite_blanc = len(self.get_valid_moves(-1))

        # on initialise nos scores avec ce nombre de coups (ex: 5 coups = 5 points)
        score_noir = mobilite_noir
        score_blanc = mobilite_blanc

        # prise en compte des coins
        # on liste les coordonnées des 4 coins de la grille
        coins = [(0, 0), (0, 7), (7, 0), (7, 7)]
        bonus_coin = 50  # Un coin vaut cher

        # on vérifie à qui appartiennent les coins actuellement
        for ligne, colonne in coins:
            occupant = self.grid[ligne][colonne]
            if occupant == 1:
                score_noir += bonus_coin
            elif occupant == -1:
                score_blanc += bonus_coin

        return score_noir, score_blanc

    def evaluate_mixed(self):
        # on utilise notre fonction existante pour obtenir le nombre de pions
        score_noir, score_blanc = self.get_scores()
        total_pions = score_noir + score_blanc

        # phase 1 : stratégie positionnelle
        # seuil à 30 pions (4 de départ + 26 coups joués)
        if total_pions < 30:
            return self.evaluate_positional()
        
        # phase 3 : stratégie absolue
        # reste moins de 14 cases vides
        elif total_pions > 50:
            return score_noir, score_blanc
            
        # phase 2 : stratégie de mobilité
        else:
            return self.evaluate_mobility()
import pyxel

NIVEAUX = ["level1.txt", "level2.txt", "level3.txt"]
TAILLE = 20
DIRECTIONS = {
    pyxel.KEY_UP: (-1, 0), 
    pyxel.KEY_DOWN: (1, 0), 
    pyxel.KEY_LEFT: (0, -1), 
    pyxel.KEY_RIGHT: (0, 1)
    }

niv = 0
grille = []
coups = 0
fini = False
niveau_termine = False




def trouver_joueur(grille):
    for range, ligne in enumerate(grille):
        for colonne, case in enumerate(ligne):
            if case in ("@", "+"):
                return range, colonne
    return None




def deplacer(grille, deplacement_range, deplacement_colonne):
    position = trouver_joueur(grille)
    if not position:
        return False
    range, colonne = position
    nouvelle_range, nouvelle_colonne = range + deplacement_range, colonne + deplacement_colonne
    p_actuelle, cible = grille[range][colonne], grille[nouvelle_range][nouvelle_colonne]

    if cible in (" ", "."):
        grille[range][colonne] = "." if p_actuelle == "+" else " "
        grille[nouvelle_range][nouvelle_colonne] = "+" if cible == "." else "@"
        return True

    if cible in ("$", "*"):
        bloc_range, bloc_colonne = nouvelle_range + deplacement_range, nouvelle_colonne + deplacement_colonne
        derriere = grille[bloc_range][bloc_colonne]
        if derriere in (" ", "."):
            grille[bloc_range][bloc_colonne] = "*" if derriere == "." else "$"
            grille[nouvelle_range][nouvelle_colonne] = "+" if cible == "*" else "@"
            grille[range][colonne] = "." if p_actuelle == "+" else " "
            if derriere == ".":
                pyxel.play(0, 2)
            return True
    return False




def gagne(grille):
    return all(case not in (".", "+") for ligne in grille for case in ligne)




def charger():
    global grille, coups, fini, niveau_termine
    with open(NIVEAUX[niv], encoding="utf-8") as f:
        grille = [list(ligne) for ligne in f.read().splitlines()]
    coups = 0
    fini = False
    niveau_termine = False




def update():
    global niv, coups, fini, niveau_termine
    if pyxel.btnp(pyxel.KEY_Q):
        pyxel.quit()

    if pyxel.btnp(pyxel.KEY_R):
        charger()
        return

    if niveau_termine:
        if pyxel.btnp(pyxel.KEY_SPACE):
            niv += 1
            charger()
        return
    
    if fini:
        return

    for touche, (direction_range, direction_colonne) in DIRECTIONS.items():
        if pyxel.btnp(touche) and deplacer(grille, direction_range, direction_colonne):
            coups += 1
            break

    if gagne(grille):
        pyxel.play(0, 1)
        if niv + 1 < len(NIVEAUX):
            niveau_termine = True
        else:
            pyxel.play(0, 3)
            fini = True








def draw():
    pyxel.cls(0)

    largeur_fenetre = pyxel.width
    hauteur_fenetre = pyxel.height

    largeur_niveau = max(len(ligne) for ligne in grille) * TAILLE
    hauteur_niveau = len(grille) * TAILLE

    offset_x = (largeur_fenetre - largeur_niveau) // 2
    offset_y = (hauteur_fenetre - hauteur_niveau) // 2

    for num_range, ligne in enumerate(grille):
        for num_colonne, case in enumerate(ligne):
            x = offset_x + num_colonne * TAILLE
            y = offset_y + num_range * TAILLE

            if case == "#":
                pyxel.rect(x, y, TAILLE, TAILLE, 1)
            elif case == ".":
                pyxel.circb(x + TAILLE // 2, y + TAILLE // 2, 4, pyxel.COLOR_PURPLE)
            elif case in ("$", "*"):
                pyxel.rect(x + 2, y + 2, TAILLE - 4, TAILLE - 4, 11 if case == "*" else pyxel.COLOR_YELLOW)
            elif case in ("@", "+"):
                pyxel.circ(x + TAILLE // 2, y + TAILLE // 2, 6, pyxel.COLOR_DARK_BLUE if case == "+" else pyxel.COLOR_RED)

    if fini:
        pyxel.text(5, 15, "Bravo ! Vous avez termine les 3 niveaux !", 11)
    
    if niveau_termine and not fini:
        pyxel.text(5, 15, "Bravo ! Vous avez termine le niveau !", 11)
        message = "Niveau suivant : ESPACE"
        x = pyxel.width - len(message) * 4 - 5
        y = pyxel.height - 10
        pyxel.text(x, y, message, 7)

    pyxel.text(5, 5, f"Niveau {niv + 1}  Coups: {coups}", 7)
    pyxel.text(5, pyxel.height - 10, "R : recommencer  Q: Quitter", 7)


charger()
pyxel.init(20 * TAILLE, 16 * TAILLE, title="Pyxel Push")

pyxel.sounds[1].set(
    notes="d3d#3f#3g3a3",
    tones="t",
    volumes="6",
    effects="n",
    speed=12,
)

pyxel.sounds[2].set(
    notes="g3c4",
    tones="t",
    volumes="5",
    effects="n",
    speed=8,
)
pyxel.sounds[3].set(
    notes="c3e3g3c4g3c4",
    tones="t",
    volumes="6",
    effects="n",
    speed=9,
)

pyxel.run(update, draw)

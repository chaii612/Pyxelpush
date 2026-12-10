import pyxel

LEVELS = ["level1.txt", "level2.txt", "level3.txt"]
SIZE = 20
DIRECTIONS = {
    pyxel.KEY_UP: (-1, 0), 
    pyxel.KEY_DOWN: (1, 0), 
    pyxel.KEY_LEFT: (0, -1), 
    pyxel.KEY_RIGHT: (0, 1)
    }

level = 0
grille = []
coups = 0
finish = False
level_finish = False




def find_player(grille):
    for range, ligne in enumerate(grille):
        for colonne, case in enumerate(ligne):
            if case in ("@", "+"):
                return range, colonne
    return None




def move(grille, move_range, move_colonne):
    position = find_player(grille)
    if not position:
        return False
    range, colonne = position
    new_range, new_colonne = range + move_range, colonne + move_colonne
    p_actuelle, cible = grille[range][colonne], grille[new_range][new_colonne]

    if cible in (" ", "."):
        grille[range][colonne] = "." if p_actuelle == "+" else " "
        grille[new_range][new_colonne] = "+" if cible == "." else "@"
        return True

    if cible in ("$", "*"):
        bloc_range, bloc_colonne = new_range + move_range, new_colonne + move_colonne
        derriere = grille[bloc_range][bloc_colonne]
        if derriere in (" ", "."):
            grille[bloc_range][bloc_colonne] = "*" if derriere == "." else "$"
            grille[new_range][new_colonne] = "+" if cible == "*" else "@"
            grille[range][colonne] = "." if p_actuelle == "+" else " "
            if derriere == ".":
                pyxel.play(0, 2)
            return True
    return False




def win(grille):
    return all(case not in (".", "+") for ligne in grille for case in ligne)





def load_level():
    global grille, coups, finish, level_finish, level
    with open(LEVELS[level], encoding="utf-8") as file:
        grille = [list(ligne) for ligne in file.read().splitlines()]
    coups = 0
    finish = False
    level_finish = False




def update():
    global level, coups, finish, level_finish
    if pyxel.btnp(pyxel.KEY_Q):
        pyxel.quit()

    if pyxel.btnp(pyxel.KEY_R):
        load_level()
        return

    if level_finish:
        if pyxel.btnp(pyxel.KEY_SPACE):
            level += 1
            load_level()
        return
    
    if finish:
        return

    for touche, (direction_range, direction_colonne) in DIRECTIONS.items():
        if pyxel.btnp(touche) and move(grille, direction_range, direction_colonne):
            coups += 1
            break

    if win(grille):
        pyxel.play(0, 1)
        if level + 1 < len(LEVELS):
            level_finish = True
        else:
            pyxel.play(0, 3)
            finish = True








def draw():
    pyxel.cls(0)

    largeur_fenetre = pyxel.width
    hauteur_fenetre = pyxel.height

    largeur_niveau = max(len(ligne) for ligne in grille) * SIZE
    hauteur_niveau = len(grille) * SIZE

    offset_x = (largeur_fenetre - largeur_niveau) // 2
    offset_y = (hauteur_fenetre - hauteur_niveau) // 2

    for num_range, ligne in enumerate(grille):
        for num_colonne, case in enumerate(ligne):
            x = offset_x + num_colonne * SIZE
            y = offset_y + num_range * SIZE

            if case == "#":
                pyxel.rect(x, y, SIZE, SIZE, 1)
            elif case == ".":
                pyxel.circb(x + SIZE // 2, y + SIZE // 2, 4, pyxel.COLOR_PURPLE)
            elif case in ("$", "*"):
                pyxel.rect(x + 2, y + 2, SIZE - 4, SIZE - 4, 11 if case == "*" else pyxel.COLOR_YELLOW)
            elif case in ("@", "+"):
                pyxel.circ(x + SIZE // 2, y + SIZE // 2, 6, pyxel.COLOR_DARK_BLUE if case == "+" else pyxel.COLOR_RED)

    if finish:
        pyxel.text(5, 15, "Bravo ! Vous avez termine les 3 niveaux !", 11)
    
    if level_finish and not finish:
        pyxel.text(5, 15, "Bravo ! Vous avez termine le niveau !", 11)
        message = "Niveau suivant : ESPACE"
        x = pyxel.width - len(message) * 4 - 5
        y = pyxel.height - 10
        pyxel.text(x, y, message, 7)

    pyxel.text(5, 5, f"Niveau {level + 1}  Coups: {coups}", 7)
    pyxel.text(5, pyxel.height - 10, "R : recommencer  Q: Quitter", 7) 



load_level()
pyxel.init(20 * SIZE, 16 * SIZE, title="Pyxel Push by CBN")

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

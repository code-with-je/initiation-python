"""Jeu du Pendu : devinez le mot secret lettre par lettre."""

import random

MOTS = ["python", "variable", "fonction", "boucle", "classe", "liste", "dictionnaire"]
VIES_DEPART = 6


def afficher_mot(mot, lettres_trouvees):
    # TODO : renvoyer par exemple "p _ _ _ o _"
    pass


def mot_trouve(mot, lettres_trouvees):
    # TODO : renvoyer True si toutes les lettres du mot sont trouvées
    pass


def jouer():
    mot = random.choice(MOTS)
    lettres_trouvees = []
    vies = VIES_DEPART

    # TODO : boucle principale du jeu


if __name__ == "__main__":
    jouer()

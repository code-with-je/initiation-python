"""Jeu du Juste Prix : devinez le nombre choisi par l'ordinateur."""

import random


def jouer():
    nombre_secret = random.randint(1, 100)
    essais = 0

    print("J'ai choisi un nombre entre 1 et 100. À toi de jouer !")

    # TODO : boucle qui demande un nombre, répond "plus" ou "moins"
    #        et s'arrête quand le joueur a trouvé


if __name__ == "__main__":
    jouer()

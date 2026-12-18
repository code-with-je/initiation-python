"""Devoir de vacances : gestion d'une bibliothèque.

Complétez les méthodes marquées TODO (voir README.md).
"""


class Livre:

    def __init__(self, titre, auteur):
        # TODO : créer les attributs titre, auteur et disponible
        pass

    def afficher(self):
        # TODO : afficher "Titre - Auteur (disponible)" ou "(emprunté)"
        pass


class Adherent:

    def __init__(self, nom):
        # TODO : créer les attributs nom et livres (liste vide)
        pass

    def peut_emprunter(self):
        # TODO : renvoyer True si l'adhérent a moins de 3 livres
        pass

    def afficher(self):
        # TODO : afficher le nom et les titres des livres empruntés
        pass


class Bibliotheque:

    def __init__(self, nom):
        # TODO : créer les attributs nom, catalogue et adherents
        pass

    def ajouter_livre(self, livre):
        # TODO
        pass

    def inscrire(self, adherent):
        # TODO
        pass

    def afficher_catalogue(self):
        # TODO
        pass

    def chercher(self, titre):
        # TODO : renvoyer le Livre correspondant, ou None
        pass

    def emprunter(self, adherent, titre):
        # TODO : appliquer les 3 vérifications du README
        pass

    def rendre(self, adherent, titre):
        # TODO
        pass


if __name__ == "__main__":
    biblio = Bibliotheque("Médiathèque")

    biblio.ajouter_livre(Livre("Le Petit Prince", "Saint-Exupéry"))
    biblio.ajouter_livre(Livre("1984", "George Orwell"))
    biblio.ajouter_livre(Livre("Dune", "Frank Herbert"))
    biblio.ajouter_livre(Livre("Les Misérables", "Victor Hugo"))
    biblio.ajouter_livre(Livre("L'Étranger", "Albert Camus"))

    sarah = Adherent("Sarah")
    yacine = Adherent("Yacine")
    biblio.inscrire(sarah)
    biblio.inscrire(yacine)

    biblio.afficher_catalogue()

    # TODO : tester tous les cas (voir README.md)

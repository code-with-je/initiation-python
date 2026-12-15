class Plante:
    def __init__(self, nom, soif):
        self.nom = nom
        self.soif = soif
        self.eau = 5
        self.taille = 0

    def est_vivante(self):
        return  self.eau > 0

    def afficher(self):
        fanee = self.eau == 0
        if fanee:
            print(f"{self.nom}: fanée")
        else:
            print(f"{self.nom}: eau {self.eau} -  taille {self.taille} cm")

    def passer_journee(self):
        self.eau = max(0, self.eau - self.soif)
        if self.est_vivante():
            self.taille += 1

    def recevoir_eau(self, quantite):
        if self.est_vivante():
            self.eau += quantite

class Jardinier:
    def __init__(self, nom):
        self.nom = nom
        self.arrosoir = 6

    def remplir(self):
        self.arrosoir = 6

    def arroser (self, plante):
        if self.arrosoir >= 3:
            self.arrosoir -= 3
            plante.recevoir_eau(3)
        else:
            print("Arrosoir vide !")


lea = Jardinier("Léa")
tomate = Plante("Tomate", 2)
lea.arroser(tomate)
lea.arroser(tomate)
lea.arroser(tomate)
lea.remplir()
tomate.afficher()  
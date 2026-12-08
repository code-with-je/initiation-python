class Plante:
    def __init__(self, nom, soif):
        self.nom = nom
        self.soif = soif
        self.eau = 5
        self.taille = 0

    def afficher(self):
        print(f"{self.nom}: eau={self.eau} / taille={self.taille}")

    def est_vivante(self):
        if self.eau>0:
            return True
        else:
            return False

    def passer_journee(self):
        if self.soif < self.eau:
            self.eau -=self.soif
            self.taille +=1
        else:
            self.eau = 0

    def recevoir_eau(self, quantite):
        if self.eau > 0:
            self.eau += quantite
        
        
tomate = Plante("Tomate", 2)
tomate.afficher()  # eau 5 - taille 0 cm
tomate.passer_journee()
tomate.afficher()  # eau 3 - taille 1 cm
tomate.passer_journee()
tomate.afficher()
tomate.recevoir_eau(3)
tomate.afficher()
tomate.passer_journee()
tomate.afficher()  # fanée...

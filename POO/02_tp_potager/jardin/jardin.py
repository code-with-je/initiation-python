class Plante:
    
    def __init__(self, nom, soif):
        self.nom = nom
        self.soif = soif
        self.eau = 5
        self.taille = 0

    def afficher(self): 
        print(f"{self.nom} : eau {self.eau} et taille {self.taille} cm")

    def est_vivante(self):
        if self.eau > 0:
            return True
        else:
            return False

    def passer_journee(self):
        if self.eau - self.soif <= 0:
            self.eau = 0
        else:
            self.eau -= self.soif
            self.taille +=1
        
    def recevoir_eau(self, quantite):
        if(self.eau > 0 and quantite > 0):
            self.eau += quantite

class Jardinier:

    def __init__(self, nom):
        self.nom = nom
        self.arrosoir = 6

    def arroser(self, plante):
        if self.arrosoir >= 3:
            plante.recevoir_eau(3)
            self.arrosoir -= 3
        else:
            print("Il faut remplir l'arrosoir !")

    def remplir(self):
        self.arrosoir = 6
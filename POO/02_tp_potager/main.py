# Random module necessaire pour classe pluie
import random

class Plante:
    def __init__(self, nom, soif):
        self.nom = nom
        self.soif = soif
        self.eau = 5
        self.taille = 0

    def afficher(self):
        if self.eau>0:
            print(f"{self.nom}: eau={self.eau} / taille={self.taille}")
        else:
            print(f"{self.nom}: eau={self.eau} / taille={self.taille} / Est morte")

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
            print(f"Malheureusement la {self.nom} vient de mourir")

    def recevoir_eau(self, quantite):
        if self.eau > 0:
            self.eau += quantite

class Jardinier:
    def __init__(self, nom):
        self.nom  = nom
        self.arrosoir = 6
        pass

    def arroser(self, Plante):
        if self.arrosoir >= 3:
            self.arrosoir-=3
            Plante.recevoir_eau(3)
        else:
            print("Pas assez d'eau dans l'arrosoir")

    def remplir(self):
        self.arrosoir=6

    def afficher(self):
        print(f"{self.nom}: arrosoir={self.arrosoir}")



#============ Start Main appli ==============
# 1) initialize global variables        
jardinier = Jardinier("Lea")
potager = [Plante("Tomate", 2), Plante("Salade", 1), Plante("Courgette",3)]

# 2) main loop
for i in range (1, 8):
    print(f"Jour {i}=============")
    meteo_du_jour = random.choices(["pluie", "nuage", "soleil"])
    print(f"La meteo du jour est : {meteo_du_jour}")
    print("Quel est votre choix ?")
    for j, plante in enumerate(potager):
        print(f"{j}: arroser {plante.nom}")
    print(f"{j+1}: remplir arrosoir")
    choix = int(input(">>>>>>"))

    if choix == len(potager):
        jardinier.remplir()
        print("Le jardinier remplit son arrosoir...")
    elif choix < len(potager):
        jardinier.arroser(potager[choix])
        print(f"Le jardinier arrose {potager[choix].nom}...")
    else:
        print("Input error")
        break
    
    jardinier.afficher()
    for j, plante in enumerate(potager):
        if meteo_du_jour == "pluie":
            plante.eau += 2

        plante.passer_journee()
        plante.afficher()

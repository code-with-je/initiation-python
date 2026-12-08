class Produit:

    def __init__(self, a, b, c):
        self.nom = a
        self.prix = b
        self.stock = c



def vendre(produit, quantite):
    produit.stock = produit.stock - quantite

def mise_a_jour_prix(produit, prix):
    if prix < 1:
        prix = 1
    
    produit.prix = prix


a = Produit("Stylo", 1.5, 120)
b = Produit("Stylo", 1.5, 120)

vendre(a, 10)
mise_a_jour_prix(b, 100)

print(a.prix)


stylo = {"nom": "Stylo", "prix": 1.5}

stylo["prix"] = -1
# Le programme du magasin
# Pour l'instant, tout est dans ce seul fichier :
# les calculs ET le programme principal.
#
# Lancer : python main.py


# --- Les calculs ---

TVA = 0.20


def prix_ttc(prix_ht):
    return prix_ht * (1 + TVA)


def formater_prix(prix):
    return f"{prix:.2f} €"


# --- Le programme principal ---

produits = {"Stylo": 1.5, "Cahier": 3.2, "Gomme": 0.8}

for nom in produits:
    prix = prix_ttc(produits[nom])
    print(nom, ":", formater_prix(prix))

# Le programme du magasin
# Pour l'instant, tout est dans ce seul fichier :
# les calculs ET le programme principal.
#
# Lancer : python main.py


# --- Les calculs ---

# --- Le programme principal ---


import magasin.outils as outils
produits = {"Stylo": 1.5, "Cahier": 3.2, "Gomme": 0.8}

for nom in produits:
    prix = outils.prix_ttc(produits[nom])
    print(nom, ":", outils.formater_prix(prix))

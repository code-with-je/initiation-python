import magasin.outils as outils




# --- Le programme principal ---

produits = {"Stylo": 1.5, "Cahier": 3.2, "Gomme": 0.8}

for nom in produits:
    prix = outils.prix_ttc(produits[nom])
    print(nom, ":", outils.formater_prix(prix))

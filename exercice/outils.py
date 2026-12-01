# --- Les calculs ---

TVA = 0.20


def prix_ttc(prix_ht):
    return prix_ht * (1 + TVA)


def formater_prix(prix):
    return f"{prix:.2f} €"

def prix_remise(prix, pourcentage):
    return prix * ((100 - pourcentage) / 100)

if __name__ == "__main__":
    print(formater_prix(prix_ttc(10)))
    print(prix_remise(100, 20))
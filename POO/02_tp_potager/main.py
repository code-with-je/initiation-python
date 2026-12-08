import jardin.jardin as jardin
import random


potager = [jardin.Plante("Tomate", 2), jardin.Plante("Salade", 1),jardin.Plante("Courgette", 3)]
lea = jardin.Jardinier("Léa")

for jour in range(1,8):
    print(f"--- Jour {jour} --- arrosoir : {lea.arrosoir}")

    for plante in potager:
        plante.afficher()

    #Variable to check for a valid action before passing to next day
    action_passed = False

    while(action_passed == False):
        action = input("Arroser quelle plante ? (ou R pour remplir)")

        for plante in potager:
            if plante.nom.lower() == action.lower():
                lea.arroser(plante)
                print(f"{lea.nom} arrose la plante {plante.nom}")
                action_passed = True
                break

        if(action == "R"):
            lea.remplir()
            print(f"{lea.nom} remplit son arrosoir")
            action_passed = True

    # Check pluie : 1 chance sur 3
    if random.randint(1, 3) == 1:
        print("Il y a de la pluie : +2 eau")
        for plante in potager:
            plante.recevoir_eau(2)

    for plante in potager:
        plante.passer_journee()

print(f"---Score final---")

for plante in potager:
        if(plante.est_vivante() == True):
            plante.afficher()
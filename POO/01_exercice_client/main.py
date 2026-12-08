class client:
    def __init__(self, nom, email, points):
        self.nom = nom
        self.email = email
        self.points = 0

    def acheter(self, montant):
        if montant >0:
            self.points += montant

    def afficher(self):
        print(f"{self.nom} {self.points}")

client1 = client("Sarah", "tbd", 0)
client2 = client("Yacine", "tbd", 0)

print("Debut")
client1.afficher()
client1.acheter(35)
client1.afficher()
client2.afficher()

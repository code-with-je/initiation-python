class Client:

    def __init__(self, nom, email, points):
        self.nom = nom
        self.email = email
        self.points = points

    def acheter(self, montant):
        if montant > 0:
            self.points += int(montant) 

    def afficher(self):
        print(f"{self.nom} : {self.points} points")


user1 = Client("Sarah", "sarah@gmail.com", 0)
user2 = Client("Yacine", "yacine@gmail.com", 0)

user1.afficher()
user2.afficher()

user1.acheter(35)
user2.acheter(12)

user1.afficher()
user2.afficher()
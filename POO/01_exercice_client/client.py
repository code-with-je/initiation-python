class Client:

    def __init__(self, nom, email):
        self.nom = nom
        self.email = email
        self.points = 0

    def acheter(self, montant):
        self.points = self.points + montant

    def afficher(self):
        print(f"{self.nom} : {self.points} points")
###

class Client :
    
    def __init__(self, nom, email):
        self.nom = nom
        self.email = email 
        self.points = 0 

    def acheter (self, montant):
        self.points = montant

    def afficher (self):
        print(self.nom, self.points)


Sarah = Client ("Sarah", "sarah@gmail.com")
Yassine = Client("Yassine", "yassine@gmail.com")


Yassine.acheter(22)

Sarah.afficher()
Yassine.afficher()



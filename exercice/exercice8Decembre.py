###

class Client :
    
    def __init__(self, nom, email, points):
        self.nom = nom
        self.email = email 
        self.points = points 

    def acheter (self, montant):
        self.points +=1

    def afficher (self):
        print(self.nom, self.points)


Sarah = Client ("Sarah", "sarah@gmail.com", 1)
Yassine = Client("Yassine", "yassine@gmail.com", 12)


Sarah.afficher()
Yassine.afficher()



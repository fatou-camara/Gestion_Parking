class Vehicule:
    """Classe mère de tous les véhicules."""

    def __init__(self, immatriculation, marque, proprietaire):
        self._immatriculation = immatriculation
        self._marque = marque
        self.proprietaire = proprietaire

    @property
    def immatriculation(self):
        return self._immatriculation

    @property
    def marque(self):
        return self._marque

    @property
    def proprietaire(self):
        return self._proprietaire

    @proprietaire.setter
    def proprietaire(self, nom):
        if not nom.strip():
            raise ValueError("Le propriétaire est obligatoire.")
        self._proprietaire = nom.strip()

    def calculer_tarif(self, heures):
        raise NotImplementedError

    def afficher_details(self):
        print(f"{type(self).__name__} {self.immatriculation}")
        print(f"Marque : {self.marque}")
        print(f"Propriétaire : {self.proprietaire}")
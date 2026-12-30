import math

from parking.vehicule import Vehicule


class Moto(Vehicule):
    def calculer_tarif(self, heures):
        return max(1, math.ceil(heures)) * 500


class Voiture(Vehicule):
    def calculer_tarif(self, heures):
        return max(1, math.ceil(heures)) * 1000


class Camion(Vehicule):
    def calculer_tarif(self, heures):
        return max(1, math.ceil(heures)) * 2000
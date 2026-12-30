from parking.types_vehicules import Voiture

voiture = Voiture("DK-1234-A", "Toyota", "Fatou")
voiture.afficher_details()
print(voiture.calculer_tarif(1.2), "FCFA")
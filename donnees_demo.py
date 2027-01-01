from datetime import datetime, timedelta

from parking import base

VEHICULES = [
    ("Voiture", "DK-1234-A", "Toyota", "Awa Diop"),
    ("Moto", "DK-5678-B", "Yamaha", "Moussa Fall"),
    ("Camion", "TH-9012-C", "Renault", "Ibrahima Sow"),
]


def charger():
    base.initialiser()
    for type_, immat, marque, proprietaire in VEHICULES:
        try:
            base.ajouter_vehicule(
                base.TYPES[type_](immat, marque, proprietaire))
            base.entrer(immat)
        except base.ParkingError as erreur:
            print(immat, ":", erreur)
            continue
        # recule l'heure d'entrée de 2 h pour la démonstration
        heure = (datetime.now() - timedelta(hours=2)).isoformat()
        with base.connexion() as con:
            con.execute(
                "UPDATE stationnements SET entree = ? "
                "WHERE immatriculation = ? AND sortie IS NULL",
                (heure, immat))
    print("Données de démonstration chargées.")


if __name__ == "__main__":
    charger()
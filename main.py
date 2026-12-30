from parking.types_vehicules import Camion, Moto, Voiture

TYPES = {"1": Moto, "2": Voiture, "3": Camion}
vehicules = {}


def ajouter():
    immat = input("Immatriculation : ").strip().upper()
    if not immat or immat in vehicules:
        print("Immatriculation vide ou déjà enregistrée.")
        return
    choix = input("Type (1 moto, 2 voiture, 3 camion) : ")
    if choix not in TYPES:
        print("Type invalide.")
        return
    marque = input("Marque : ")
    proprietaire = input("Propriétaire : ")
    try:
        vehicules[immat] = TYPES[choix](immat, marque, proprietaire)
        print("Véhicule ajouté.")
    except ValueError as erreur:
        print(erreur)


def trouver():
    immat = input("Immatriculation : ").strip().upper()
    vehicule = vehicules.get(immat)
    if vehicule is None:
        print("Véhicule introuvable.")
    return vehicule


def modifier():
    vehicule = trouver()
    if vehicule:
        try:
            vehicule.proprietaire = input("Nouveau propriétaire : ")
            print("Propriétaire modifié.")
        except ValueError as erreur:
            print(erreur)


def afficher():
    vehicule = trouver()
    if vehicule:
        vehicule.afficher_details()


def menu():
    actions = {"1": ajouter, "2": modifier, "3": afficher}
    while True:
        print("\n1. Ajouter  2. Modifier  3. Afficher  0. Quitter")
        choix = input("Choix : ")
        if choix == "0":
            break
        if choix in actions:
            actions[choix]()
        else:
            print("Choix invalide.")


if __name__ == "__main__":
    menu()
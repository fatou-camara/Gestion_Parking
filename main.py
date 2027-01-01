import sqlite3

from parking import base, ticket

CHOIX_TYPES = {"1": "Moto", "2": "Voiture", "3": "Camion"}


def saisir(message):
    valeur = input(message).strip()
    if not valeur:
        raise ValueError("Ce champ est obligatoire.")
    return valeur


def saisir_immat():
    return saisir("Immatriculation : ").upper()


def saisir_type():
    choix = saisir("Type (1 moto, 2 voiture, 3 camion) : ")
    if choix not in CHOIX_TYPES:
        raise ValueError("Type invalide.")
    return CHOIX_TYPES[choix]


def ajouter():
    immat = saisir_immat()
    classe = base.TYPES[saisir_type()]
    vehicule = classe(immat, saisir("Marque : "), saisir("Propriétaire : "))
    base.ajouter_vehicule(vehicule)
    print("Véhicule ajouté.")


def modifier():
    vehicule = base.charger_vehicule(saisir_immat())
    vehicule.proprietaire = saisir("Nouveau propriétaire : ")
    base.modifier_proprietaire(vehicule)
    print("Propriétaire modifié.")


def afficher():
    base.charger_vehicule(saisir_immat()).afficher_details()


def entree():
    place = base.entrer(saisir_immat())
    print(f"Entrée enregistrée, place {place}.")


def sortie():
    immat = saisir_immat()
    montant = base.sortir(immat)
    print(f"Sortie enregistrée. À payer : {montant} FCFA")
    try:
        print("Ticket créé :", ticket.creer_ticket(immat))
    except OSError as erreur:
        print("Ticket non créé :", erreur)


def lister_presents():
    lignes = base.presents()
    if not lignes:
        print("Le parking est vide.")
    for immat, place, heure in lignes:
        print(f"{immat} | place {place} | entrée {heure[:16]}")


def disponibilite():
    for type_ in CHOIX_TYPES.values():
        libres = base.places_libres(type_)
        print(f"{type_} : {len(libres)} libre(s) {', '.join(libres)}")


def nouvelle_place():
    numero = saisir("Numéro de la place : ").upper()
    base.ajouter_place(numero, saisir_type())
    print("Place ajoutée.")


def menu():
    actions = {
        "1": ("Ajouter un véhicule", ajouter),
        "2": ("Modifier le propriétaire", modifier),
        "3": ("Afficher un véhicule", afficher),
        "4": ("Entrée", entree),
        "5": ("Sortie", sortie),
        "6": ("Véhicules présents", lister_presents),
        "7": ("Places disponibles", disponibilite),
        "8": ("Ajouter une place", nouvelle_place),
    }
    base.initialiser()
    while True:
        print("\n=== PARKING ===")
        for numero, (titre, _) in actions.items():
            print(f"{numero}. {titre}")
        print("0. Quitter")
        choix = input("Choix : ").strip()
        if choix == "0":
            break
        if choix not in actions:
            print("Choix invalide.")
            continue
        try:
            actions[choix][1]()
        except (ValueError, base.ParkingError) as erreur:
            print(erreur)
        except sqlite3.Error as erreur:
            print("Erreur de la base de données :", erreur)


if __name__ == "__main__":
    try:
        menu()
    except sqlite3.Error as erreur:
        print("Base indisponible :", erreur)
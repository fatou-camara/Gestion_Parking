from datetime import datetime

from parking import base

DOSSIER = base.CHEMIN.parent / "tickets"


def formater(date):
    return datetime.fromisoformat(date).strftime("%d/%m/%Y %H:%M")


def creer_ticket(immat):
    """Crée le ticket de la dernière sortie du véhicule."""
    with base.connexion() as con:
        ligne = con.execute(
            "SELECT id, place, entree, sortie, montant FROM stationnements "
            "WHERE immatriculation = ? AND sortie IS NOT NULL "
            "ORDER BY id DESC LIMIT 1", (immat,)).fetchone()
    if ligne is None:
        raise base.ParkingError("Aucune sortie pour ce véhicule.")
    numero, place, entree, sortie, montant = ligne
    texte = (
        "===== TICKET DE PARKING =====\n"
        f"Ticket numéro   : {numero}\n"
        f"Immatriculation : {immat}\n"
        f"Place           : {place}\n"
        f"Entrée          : {formater(entree)}\n"
        f"Sortie          : {formater(sortie)}\n"
        f"Montant payé    : {montant} FCFA\n"
    )
    DOSSIER.mkdir(exist_ok=True)
    chemin = DOSSIER / f"ticket_{numero}.txt"
    chemin.write_text(texte, encoding="utf-8")
    return chemin
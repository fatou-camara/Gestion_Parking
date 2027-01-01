import sqlite3
from contextlib import contextmanager
from datetime import datetime
from pathlib import Path

from parking.types_vehicules import Camion, Moto, Voiture

CHEMIN = Path(__file__).resolve().parent.parent / "parking.db"
TYPES = {"Moto": Moto, "Voiture": Voiture, "Camion": Camion}


class ParkingError(Exception):
    """Erreur liée aux règles du parking."""


@contextmanager
def connexion():
    con = sqlite3.connect(CHEMIN)
    try:
        with con:  # valide, ou annule en cas d'erreur
            yield con
    finally:
        con.close()


def initialiser():
    with connexion() as con:
        con.executescript("""
            CREATE TABLE IF NOT EXISTS vehicules (
                immatriculation TEXT PRIMARY KEY,
                type TEXT, marque TEXT, proprietaire TEXT);
            CREATE TABLE IF NOT EXISTS places (
                numero TEXT PRIMARY KEY, type TEXT);
            CREATE TABLE IF NOT EXISTS stationnements (
                id INTEGER PRIMARY KEY,
                immatriculation TEXT, place TEXT,
                entree TEXT, sortie TEXT, montant INTEGER);
        """)
        for type_, lettre, nombre in (("Moto", "M", 5),
                                      ("Voiture", "V", 10),
                                      ("Camion", "C", 3)):
            for i in range(1, nombre + 1):
                con.execute("INSERT OR IGNORE INTO places VALUES (?, ?)",
                            (f"{lettre}{i}", type_))


def ajouter_vehicule(v):
    try:
        with connexion() as con:
            con.execute("INSERT INTO vehicules VALUES (?, ?, ?, ?)",
                        (v.immatriculation, type(v).__name__,
                         v.marque, v.proprietaire))
    except sqlite3.IntegrityError:
        raise ParkingError("Ce véhicule existe déjà.")


def charger_vehicule(immat):
    with connexion() as con:
        ligne = con.execute(
            "SELECT type, marque, proprietaire FROM vehicules "
            "WHERE immatriculation = ?", (immat,)).fetchone()
    if ligne is None:
        raise ParkingError("Véhicule introuvable.")
    type_, marque, proprietaire = ligne
    return TYPES[type_](immat, marque, proprietaire)


def modifier_proprietaire(v):
    with connexion() as con:
        con.execute("UPDATE vehicules SET proprietaire = ? "
                    "WHERE immatriculation = ?",
                    (v.proprietaire, v.immatriculation))


def places_libres(type_):
    with connexion() as con:
        lignes = con.execute(
            "SELECT numero FROM places WHERE type = ? AND numero NOT IN "
            "(SELECT place FROM stationnements WHERE sortie IS NULL)",
            (type_,)).fetchall()
    return [ligne[0] for ligne in lignes]


def presents():
    with connexion() as con:
        return con.execute(
            "SELECT immatriculation, place, entree FROM stationnements "
            "WHERE sortie IS NULL").fetchall()


def entrer(immat):
    vehicule = charger_vehicule(immat)
    if any(ligne[0] == immat for ligne in presents()):
        raise ParkingError("Ce véhicule est déjà dans le parking.")
    libres = places_libres(type(vehicule).__name__)
    if not libres:
        raise ParkingError("Aucune place libre pour ce type.")
    with connexion() as con:
        con.execute(
            "INSERT INTO stationnements (immatriculation, place, entree) "
            "VALUES (?, ?, ?)",
            (immat, libres[0], datetime.now().isoformat()))
    return libres[0]


def sortir(immat):
    vehicule = charger_vehicule(immat)
    with connexion() as con:
        ligne = con.execute(
            "SELECT id, entree FROM stationnements "
            "WHERE immatriculation = ? AND sortie IS NULL",
            (immat,)).fetchone()
        if ligne is None:
            raise ParkingError("Ce véhicule n'est pas dans le parking.")
        maintenant = datetime.now()
        duree = maintenant - datetime.fromisoformat(ligne[1])
        montant = vehicule.calculer_tarif(duree.total_seconds() / 3600)
        con.execute(
            "UPDATE stationnements SET sortie = ?, montant = ? WHERE id = ?",
            (maintenant.isoformat(), montant, ligne[0]))
    return montant


def ajouter_place(numero, type_):
    try:
        with connexion() as con:
            con.execute("INSERT INTO places VALUES (?, ?)", (numero, type_))
    except sqlite3.IntegrityError:
        raise ParkingError("Cette place existe déjà.")
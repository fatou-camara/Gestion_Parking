import sqlite3
import tkinter as tk
from tkinter import messagebox, ttk

from parking import base


class Application(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Gestion du parking")
        self.geometry("500x350")
        base.initialiser()
        self.onglets = ttk.Notebook(self)
        self.onglets.pack(fill="both", expand=True)
        self.onglet_vehicules()

    def onglet_vehicules(self):
        page = ttk.Frame(self.onglets, padding=20)
        self.onglets.add(page, text="Véhicules")
        self.champs = {}
        noms = ("Immatriculation", "Type", "Marque", "Propriétaire")
        for ligne, nom in enumerate(noms):
            ttk.Label(page, text=nom).grid(row=ligne, column=0,
                                           sticky="w", pady=5)
            if nom == "Type":
                champ = ttk.Combobox(page, values=list(base.TYPES),
                                     state="readonly")
            else:
                champ = ttk.Entry(page)
            champ.grid(row=ligne, column=1, padx=10)
            self.champs[nom] = champ
        boutons = (("Ajouter", self.ajouter),
                   ("Modifier le propriétaire", self.modifier),
                   ("Afficher", self.afficher))
        for ligne, (texte, action) in enumerate(boutons, start=4):
            ttk.Button(page, text=texte,
                       command=lambda a=action: self.executer(a)
                       ).grid(row=ligne, column=1, sticky="ew", pady=3)

    def lire(self, nom):
        valeur = self.champs[nom].get().strip()
        if not valeur:
            raise ValueError(f"Le champ « {nom} » est obligatoire.")
        return valeur

    def executer(self, action):
        try:
            action()
        except (ValueError, base.ParkingError) as erreur:
            messagebox.showerror("Erreur", str(erreur))
        except sqlite3.Error as erreur:
            messagebox.showerror("Base de données", str(erreur))

    def ajouter(self):
        immat = self.lire("Immatriculation").upper()
        classe = base.TYPES[self.lire("Type")]
        base.ajouter_vehicule(classe(
            immat, self.lire("Marque"), self.lire("Propriétaire")))
        messagebox.showinfo("Parking", "Véhicule ajouté.")

    def modifier(self):
        vehicule = base.charger_vehicule(
            self.lire("Immatriculation").upper())
        vehicule.proprietaire = self.lire("Propriétaire")
        base.modifier_proprietaire(vehicule)
        messagebox.showinfo("Parking", "Propriétaire modifié.")

    def afficher(self):
        v = base.charger_vehicule(self.lire("Immatriculation").upper())
        messagebox.showinfo(
            "Détails",
            f"{type(v).__name__} {v.immatriculation}\n"
            f"Marque : {v.marque}\nPropriétaire : {v.proprietaire}")


if __name__ == "__main__":
    Application().mainloop()
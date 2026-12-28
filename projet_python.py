import pickle
import pandas as pd
import matplotlib.pyplot as plt


class Pompe:
    def __init__(self, identifiant, nom, puissance, debit, temperature, etat):
        self.identifiant = identifiant
        self.nom = nom
        self.puissance = puissance
        self.debit = debit
        self.temperature = temperature
        self.etat = etat

    def afficher_informations(self):
        print("Identifiant :", self.identifiant)
        print("Nom :", self.nom)
        print("Puissance :", self.puissance, "kW")
        print("Débit :", self.debit, "m3/h")
        print("Température :", self.temperature, "°C")
        print("Etat :", self.etat)

    def est_en_surchauffe(self):
        return self.temperature > 75


equipements = {
    "P001": Pompe("P001", "Pompe A", 15, 120, 65, "Fonctionnelle"),
    "P002": Pompe("P002", "Pompe B", 20, 150, 82, "Fonctionnelle"),
    "P003": Pompe("P003", "Pompe C", 12, 100, 45, "En panne"),
    "P004": Pompe("P004", "Pompe D", 18, 135, 60, "Fonctionnelle")
}


def afficher_equipements():
    for pompe in equipements.values():
        pompe.afficher_informations()
        print("-------------------")


def ajouter_pompe():
    identifiant = input("Identifiant : ").strip()

    if identifiant in equipements:
        print("Identifiant déjà existant")
        return

    nom = input("Nom : ").strip()
    puissance = float(input("Puissance : "))
    debit = float(input("Débit : "))
    temperature = float(input("Température : "))
    etat = input("Etat : ").strip()

    equipements[identifiant] = Pompe(
        identifiant, nom, puissance, debit, temperature, etat
    )
    print("Pompe ajoutée avec succès")


def afficher_statistiques():
    donnees = [{
        "Pompe": pompe.identifiant,
        "Puissance": pompe.puissance,
        "Temperature": pompe.temperature,
        "Debit": pompe.debit,
        "Etat": pompe.etat
    } for pompe in equipements.values()]

    tableau = pd.DataFrame(donnees)
    print(tableau.describe())
    print("Température moyenne :", tableau["Temperature"].mean())
    print("Puissance totale :", tableau["Puissance"].sum())


def rechercher_anomalies():
    for pompe in equipements.values():
        if pompe.est_en_surchauffe():
            print(pompe.identifiant, "SURCHAUFFE")
        if pompe.etat.lower() != "fonctionnelle":
            print(pompe.identifiant, "Etat anormal :", pompe.etat)


def afficher_graphiques():
    identifiants = list(equipements.keys())
    temperatures = [pompe.temperature for pompe in equipements.values()]

    plt.figure()
    plt.plot(identifiants, temperatures, marker="o")
    plt.title("Evolution des températures")
    plt.xlabel("Pompes")
    plt.ylabel("Température (°C)")
    plt.grid(True)
    plt.show()


def consulter_historique():
    try:
        with open("historique_interventions.txt", "r", encoding="utf-8") as fichier:
            print(fichier.read())
    except FileNotFoundError:
        print("Aucun historique disponible")


def sauvegarder_donnees():
    with open("sauvegarde_pompes.dat", "wb") as fichier:
        pickle.dump(equipements, fichier)

    temperatures = [
        pompe.temperature for pompe in equipements.values()
    ]
    with open("sauvegarde_temperatures.txt", "w") as fichier:
        for temperature in temperatures:
            fichier.write(f"{temperature}\n")
    print("Données sauvegardées avec succès")


def menu():
    while True:
        print("\n========== MENU PRINCIPAL ==========")
        print("1. Afficher les équipements")
        print("2. Ajouter une pompe")
        print("3. Afficher les statistiques")
        print("4. Rechercher les anomalies")
        print("5. Afficher les graphiques")
        print("6. Consulter l'historique")
        print("7. Sauvegarder les données")
        print("8. Quitter")

        choix = input("Votre choix : ").strip()

        if choix == "1":
            afficher_equipements()
        elif choix == "2":
            ajouter_pompe()
        elif choix == "3":
            afficher_statistiques()
        elif choix == "4":
            rechercher_anomalies()
        elif choix == "5":
            afficher_graphiques()
        elif choix == "6":
            consulter_historique()
        elif choix == "7":
            sauvegarder_donnees()
        elif choix == "8":
            print("Fermeture de l'application")
            break
        else:
            print("Choix invalide")


if __name__ == "__main__":
    menu()


# après le lancement de l'application.
raise SystemExit(0)




# ============================================================
# PARTIE VII : MINI-PROJET DE SYNTHESE
# ============================================================


# Créer les équipements

equipements = {

    "P001": Pompe("P001", "Pompe A", 15, 120, 65, "Fonctionnelle"),

    "P002": Pompe("P002", "Pompe B", 20, 150, 82, "Fonctionnelle"),

    "P003": Pompe("P003", "Pompe C", 12, 100, 45, "En panne"),

    "P004": Pompe("P004", "Pompe D", 18, 135, 60, "Fonctionnelle")
}


# ================= Q79 : AFFICHER LES EQUIPEMENTS ===========

def afficher_equipements():

    for pompe in equipements.values():

        pompe.afficher_informations()

        print("-------------------")


# ================= Q80 : AJOUTER UNE POMPE ==================

def ajouter_pompe():

    identifiant = input("Identifiant : ")

    if identifiant in equipements:

        print("Identifiant déjà existant")

        return

    nom = input("Nom : ")

    puissance = float(input("Puissance : "))

    debit = float(input("Débit : "))

    temperature = float(input("Température : "))

    etat = input("Etat : ")

    nouvelle_pompe = Pompe(
        identifiant,
        nom,
        puissance,
        debit,
        temperature,
        etat
    )

    equipements[identifiant] = nouvelle_pompe

    print("Pompe ajoutée avec succès")


# ================= Q81 : AFFICHER LES STATISTIQUES ==========

def afficher_statistiques():

    # Créer un DataFrame à partir des équipements
    donnees = []

    for pompe in equipements.values():

        donnees.append({

            "Pompe": pompe.identifiant,
            "Puissance": pompe.puissance,
            "Temperature": pompe.temperature,
            "Debit": pompe.debit,
            "Etat": pompe.etat

        })

    tableau = pd.DataFrame(donnees)

    # Afficher les statistiques
    print(tableau.describe())

    # Calculer la température moyenne
    print(
        "Température moyenne :",
        tableau["Temperature"].mean()
    )

    # Calculer la puissance totale
    print(
        "Puissance totale :",
        tableau["Puissance"].sum()
    )


# ================= Q82 : RECHERCHER LES ANOMALIES ===========

def rechercher_anomalies():

    for pompe in equipements.values():

        if pompe.est_en_surchauffe():

            print(pompe.identifiant, "SURCHAUFFE")

        if pompe.etat.lower() != "fonctionnelle":

            print(pompe.identifiant, "Etat anormal :", pompe.etat)


# ================= Q83 : AFFICHER LES GRAPHIQUES ============

def afficher_graphiques():

    identifiants = list(equipements.keys())

    temperatures = [
        pompe.temperature for pompe in equipements.values()
    ]

    consommations = [12, 20, 10, 18]

    # Premier graphique : évolution des températures
    plt.figure()

    plt.plot(
        identifiants,
        temperatures,
        marker="o"
    )

    plt.title("Evolution des températures")

    plt.xlabel("Pompes")

    plt.ylabel("Température (°C)")

    plt.grid(True)

    plt.show()

    # Deuxième graphique : consommation énergétique
    plt.figure()

    plt.bar(identifiants, consommations)

    plt.title("Comparaison des consommations")

    plt.xlabel("Pompes")

    plt.ylabel("Consommation (kWh)")

    plt.show()


# ================= Q84 : HISTORIQUE DES INTERVENTIONS =======

def consulter_historique():

    try:

        with open(
            "historique_interventions.txt",
            "r",
            encoding="utf-8"
        ) as fichier:

            print(fichier.read())

    except FileNotFoundError:

        print("Aucun historique disponible")


# ================= Q85 : SAUVEGARDER LES DONNEES ============

def sauvegarder_donnees():

    # Sauvegarder les équipements avec pickle
    with open("sauvegarde_pompes.dat", "wb") as fichier:

        pickle.dump(equipements, fichier)

    # Sauvegarder les températures avec NumPy
    temperatures = [
        pompe.temperature for pompe in equipements.values()
    ]

    with open("sauvegarde_temperatures.txt", "w") as fichier:

        for temperature in temperatures:

            fichier.write(f"{temperature}\n")

    print("Données sauvegardées avec succès")



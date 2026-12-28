# Python-POO

Application console en Python pour gérer une liste d'équipements industriels représentés par des pompes.

## Fonctionnalités

- Afficher les informations des pompes
- Ajouter une pompe à l'inventaire
- Calculer des statistiques avec pandas
- Détecter les surchauffes et les états anormaux
- Afficher les températures sous forme de graphique avec matplotlib
- Consulter un historique d'interventions
- Sauvegarder les données avec `pickle` et dans un fichier texte

## Équipements inclus

| Identifiant | Nom | Puissance | Débit | Température | État |
|---|---|---:|---:|---:|---|
| P001 | Pompe A | 15 kW | 120 m3/h | 65 °C | Fonctionnelle |
| P002 | Pompe B | 20 kW | 150 m3/h | 82 °C | Fonctionnelle |
| P003 | Pompe C | 12 kW | 100 m3/h | 45 °C | En panne |
| P004 | Pompe D | 18 kW | 135 m3/h | 60 °C | Fonctionnelle |

Une pompe est considérée en surchauffe lorsque sa température dépasse 75 °C.

## Prérequis

- Python 3
- pandas
- matplotlib

## Installation

```bash
git clone https://github.com/abdalalimbayadd-debug/Python-POO.git
cd Python-POO
pip install pandas matplotlib
```

## Utilisation

```bash
python projet_python.py
```

Un menu interactif permet de choisir les opérations disponibles :

```text
1. Afficher les équipements
2. Ajouter une pompe
3. Afficher les statistiques
4. Rechercher les anomalies
5. Afficher les graphiques
6. Consulter l'historique
7. Sauvegarder les données
8. Quitter
```

## Fichiers générés

- `sauvegarde_pompes.dat` : équipements sauvegardés avec `pickle`
- `sauvegarde_temperatures.txt` : liste des températures
- `historique_interventions.txt` : historique consultable s'il est créé dans le dossier du projet

## Structure principale

- `Pompe` : classe représentant une pompe et ses caractéristiques
- `equipements` : dictionnaire contenant les pompes
- `menu()` : affiche le menu interactif
- `afficher_statistiques()` : produit les statistiques avec pandas
- `rechercher_anomalies()` : détecte les surchauffes et les états anormaux
- `afficher_graphiques()` : trace les températures avec matplotlib

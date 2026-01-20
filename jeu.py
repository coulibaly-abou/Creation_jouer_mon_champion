import csv
import random
import pandas as pd
import os 
os.chdir("C:/Users/15S-EQ2102NF/Desktop/Test_sE")

df=pd.read_csv("10 femmes célèbre .csv",sep=",")
print(df)

print(df.columns)

# Liste des personnes déjà utilisées
utilisees = []

def choisir_difficulte():
    while True:
        choix = input("Choisissez la difficulté (facile / moyen / difficile) : ").lower()
        if choix in ["facile", "moyen", "difficile"]:
            return choix
        print("Choix invalide.")

def parametres_difficulte(difficulte):
    if difficulte == "facile":
        return 5, 3
    elif difficulte == "moyen":
        return 4, 2
    else:
        return 3, 1

def tirer_personne():
    restantes = df[~df["id "].isin(utilisees)]
    if restantes.empty:
        return None
    personne = restantes.sample(1).iloc[0]
    utilisees.append(personne["id "])
    return personne

def jouer():
    difficulte = choisir_difficulte()
    nb_indices, chances = parametres_difficulte(difficulte)

    personne = tirer_personne()
    if personne is None:
        print("Plus de personnes disponibles.")
        return

    # Colonnes possibles pour les indices
    colonnes_possibles = [
        col for col in df.columns
        if col not in ["id ", "nom", "prenom"]
    ]

    colonnes_tirees = random.sample(colonnes_possibles, nb_indices)
    indices_affiches = 1

    print("\n--- Indices ---")
    print(f"{colonnes_tirees[0]} : {personne[colonnes_tirees[0]]}")

    while chances > 0:
        nom = input("\nNom : ").strip().lower()
        prenom = input("Prénom : ").strip().lower()

        if (nom == str(personne["nom"]).lower() and
            prenom == str(personne["prenom"]).lower()):
            print("\n Bravo, bien joué ")
            relance = input("Voulez-vous relancer une partie ? (oui/non) : ").lower()
            if relance == "oui":
                jouer()
            else:
                print("Fin du jeu.")
            return
        else:
            chances -= 1
            print(f" Mauvaise réponse. Chances restantes : {chances}")

            if chances > 0 and indices_affiches < len(colonnes_tirees):
                print("Indice supplémentaire :")
                print(f"{colonnes_tirees[indices_affiches]} : "
                      f"{personne[colonnes_tirees[indices_affiches]]}")
                indices_affiches += 1

    print("\n Plus de chances.")
    print(f"La bonne réponse était : {personne['prenom']} {personne['nom']}")
    print("Fin du jeu.")

# Lancer le jeu
jouer()
print(utilisees)
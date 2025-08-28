# La cible
import random


def verifie(prix_a_trouver,essai):
    if prix_a_trouver == essai :
        print("Bravo !")
        return 0
    elif prix_a_trouver < essai :
        print("Trop élévé...")
        return 1
    else:
        print("Trop peu...")
        return -1

if __name__ == '__main__':

    prix_a_trouver = random.randint(1,10)
    print(f"Prix à trouver : {prix_a_trouver}")

    for i in range(1, 6):
        # L'essai
        essai = input(f"Essai n°{i} : Votre proposition (entre 1 et 10) : ")
        try:
            essai = int(essai)
        except ValueError as exception:
            print("Erreur de saisie...")
            print(f"Message de Python: {exception}")
            continue
        # La comparaison
        if verifie(prix_a_trouver,essai) == 0:
            break

    print("Fin...")
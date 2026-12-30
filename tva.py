from parametres import TAUX_TVA


def calculer_tva(prix_ht):
    return round(prix_ht * TAUX_TVA, 2)


def calculer_ttc(prix_ht):
    return round(prix_ht + calculer_tva(prix_ht), 2)


if __name__ == "__main__":
    prix_ht = 100

    tva = calculer_tva(prix_ht)
    prix_ttc = calculer_ttc(prix_ht)

    print("Prix HT :", prix_ht)
    print("TVA :", tva)
    print("Prix TTC :", prix_ttc)
def calculer_marge(prix_vente, prix_achat):
    return round(prix_vente - prix_achat, 2)


if __name__ == "__main__":
    prix_achat = 100
    prix_vente = 150

    marge = calculer_marge(prix_vente, prix_achat)

    print("Prix d'achat :", prix_achat)
    print("Prix de vente :", prix_vente)
    print("Marge :", marge)
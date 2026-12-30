def calculer_total_ventes(ventes):
    return round(sum(ventes), 2)


if __name__ == "__main__":
    ventes = [100, 250, 150]

    total = calculer_total_ventes(ventes)

    print("Ventes :", ventes)
    print("Total des ventes :", total)
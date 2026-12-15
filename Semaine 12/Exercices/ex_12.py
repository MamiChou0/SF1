while True:
    echantillons = input('Entrez 10 échantillons collectés (séparés par des espaces) : ').split()
    if len(echantillons) == 10:
        break
    print('Entrez 10 échantillons')

print(len(set(echantillons)))
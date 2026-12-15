import random

ordi = random.randint(1, 50)
while True:
    user = int(input('Entrez un nombre : '))
    if user < ordi:
        print('Trop bas !')
    elif user > ordi:
        print('Trop haut !')
    else:
        print('Station sauvée !')
        break
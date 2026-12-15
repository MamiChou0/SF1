import random

themes = {
    'monstres': ['gobelin', 'dragon', 'fantome'],
    'objets': ['bouclier', 'lanterne', 'potion'],
    'lieux': ['donjon', 'marais', 'volcan']
}

while True:
    theme_choisi = input('Choisissez un thème (monstres, objets, lieux) : ')
    if theme_choisi in themes:
        break
    print('Entrez un thème valide')
print('Thème :', theme_choisi)

mot = random.choice(themes[theme_choisi])

essais = 6
essaye = set()

while essais >= 1:

    mot_masque = ''
    for lettre in mot:
        if lettre in essaye:
            mot_masque += lettre
        else:
            mot_masque += '_'
    if mot_masque == mot:
        print('Vous avez gagné!')
        exit()

    print(f'{mot_masque}\tEssayés : {essaye}\tEssais : {essais}')

    while True:
        lettre_choisi = input('Lettre : ').lower()
        if len(lettre_choisi) == 1 and lettre_choisi.isalpha():
            if lettre_choisi not in mot and lettre_choisi not in essaye:
                essais -= 1
            essaye.add(lettre_choisi)
            break
        print("Entrez une seule lettre de l'alphabet")

print('Vous avez perdu!\nLe mot était :', mot)
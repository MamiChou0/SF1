dictionnaire = {
    'ami': 'mellon',
    'lumière': 'ithil',
    'patate': 'pinoo',
    'manger': 'boubou',
    'souris': 'mimi',
    'bon': 'menoum'
}

phrase = input('Entrez une phrase : ')
phrase_traduite_liste = []

for mot in phrase.split():
    if mot in dictionnaire:
        phrase_traduite_liste.append(dictionnaire[mot])
    else:
        phrase_traduite_liste.append(f'[{mot}]')

print(' '.join(phrase_traduite_liste))
heros = {
    'nom': 'Aria',
    'classe': 'magicienne',
    'niveau': 1,
    'stats': {'force': 4, 'magie': 9, 'agilité': 6}
}

print(f'{heros['nom']}, {heros['classe']} (niveau {heros['niveau']})\n\tforce : {heros['stats']['force']}\
\n\tmagie : {heros['stats']['magie']}\n\tagilité : {heros['stats']['agilité']}')

heros['niveau'] += 1
heros['stats']['force'] += 2
heros['stats']['magie'] += 2
heros['stats']['agilité'] += 2

print(f'{heros['nom']}, {heros['classe']} (niveau {heros['niveau']})\n\tforce : {heros['stats']['force']}\
\n\tmagie : {heros['stats']['magie']}\n\tagilité : {heros['stats']['agilité']}')
nom_commandant = input('Entrez le nom du commandant : ')

ressources = []
for i in range(1, 4):
    ressources.append(input(f'Entrez une {i}e ressource '))

print('oxygène' in ressources)
print(set(ressources))

equipage = {
    'commandant': nom_commandant,
    'niveau': 1,
    'ressources': ressources
}

print(equipage)
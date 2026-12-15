# Demande le nom ainsi que le prénom
prenom = input('Prénom : ').capitalize()
nom = input('Nom : ')

# Affiche le nom de dragon
print(f'Ton nom de dragon : {prenom[0:3]}{nom[-3:]} le vaillant')

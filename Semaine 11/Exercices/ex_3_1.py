bestiaire = {'gobelin': 10, 'troll': 50, 'dragon': 200}
print(bestiaire['troll'])
bestiaire['fantome'] = 30
bestiaire['dragon'] //= 2
del bestiaire['gobelin']

# Affiche chaque monstre et ses points de vie
for monstre, pdv in bestiaire.items():
    print(f'{monstre} : {pdv}')

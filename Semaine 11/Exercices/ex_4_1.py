sorts = ['feu', 'glace', 'feu', 'foudre', 'glace', 'feu', 'vent']

# Convertie la liste en ensemble
ensemble = set(sorts)

# Affiche le nombre de sorts différents et ceux-ci en ordre alphabétique
print(f"Sorts différents : {len(ensemble)}")
print(sorted(ensemble))

potion = {'herbe', 'miel', 'cristal', 'eau'}

# Mets la liste d'ingrédients dans un set
ingredients = set(input("Ingrédients : ").split(","))

# Crée un set contenant les éléments manquants
manquants = potion - ingredients

# Affiche s'il manque des éléments et quels sont-ils, puis afiche ceux qui ne servent à rien
if not manquants:
    print("Potion prête !")
else:
    print(f"Il manque : {", ".join(manquants)}")
inutiles = ingredients - potion
print(f"Inutiles : {", ".join(inutiles)}")

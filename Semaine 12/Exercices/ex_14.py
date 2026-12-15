planetes = {
    "Mercure": 58,
    "Vénus": 108,
    "Terre": 150,
    "Mars": 228
}

planete = input("Entrez le nom d'une planete : ")
print(planetes.get(planete, 'Planète inconnue'))

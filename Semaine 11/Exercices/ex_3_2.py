# Demande la phrase à l'utilisateur, retire les espaces et la capitalisation
phrase = input('Phrase : ').replace(' ', '').lower()

frequences = {}

# Ajoute chaque lettre et sa fréquence au dictionnaire
for lettre in phrase:
    frequences[lettre] = frequences.get(lettre, 0) + 1

plus_frequente = max(frequences, key=frequences.get)

print(frequences)
print(f'Lettre la plus fréquente : {plus_frequente} ({frequences[plus_frequente]} fois)')

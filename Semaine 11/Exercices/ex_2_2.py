import random
import statistics

lancers = []

for i in range(10):
    lancers.append(random.randint(1, 6))

compteur_six = 0
for lancer in lancers:
    if lancer == 6:
        compteur_six += 1

print(lancers)
print(f'Max : {max(lancers)}    Min : {min(lancers)}    Moyenne : {statistics.mean(lancers)}    Nombre de 6 : {compteur_six}')

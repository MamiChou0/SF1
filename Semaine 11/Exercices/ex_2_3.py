prix = [45, 12, 80, 7, 23, 60, 15]

top_3 = []
for i in range(3):
    top_3.append(max(prix))
    prix.remove(max(prix))

abordables = [p for p in prix if p < 20]

print('Triée :', sorted(prix))
print('Top 3 :', top_3)
print('Abordables :', abordables)

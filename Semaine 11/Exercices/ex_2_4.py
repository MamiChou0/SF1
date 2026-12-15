aventuriers = ['Aria', 'Bram', 'Cléo', 'Dax', 'Elia', 'Finn']

depart = 0
while len(aventuriers) >= 2:
    depart = (depart + 2) % len(aventuriers)
    print('Éliminé :', aventuriers.pop(depart))
print('Survivant :', aventuriers[0])

donjon = [
    ['.', '.', 'M'],
    ['.', 'T', '.'],
    ['M', '.', '.']
]

monstres = 0

for y in range(3):
    for x in range(3):
        if donjon[y][x] == 'M':
            monstres += 1
        elif donjon[y][x] == 'T':
            print(f'Trésor en ({x}, {y})')

print('Monstres :', monstres)

print(f'{donjon[0]}\n{donjon[1]}\n{donjon[2]}')
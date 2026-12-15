energie = int(input('Énergie : '))
if energie > 100 or energie < 0:
    print('Invalide')
elif energie >= 80:
    print('Excellent')
elif energie >= 40:
    print('Stable')
elif energie >= 1:
    print('Critique')
elif energie == 0:
    print('Hors service')

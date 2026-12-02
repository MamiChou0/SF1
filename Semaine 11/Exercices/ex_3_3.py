boutique = {'épée': 150, 'potion': 25, 'bouclier': 90, 'corde': 10}
panier = []

# Ajoute les articles désirés au panier
while True:
    article = input('Article : ')
    if article == 'fin':
        break
    elif article in boutique:
        panier.append(article)
    else:
        print("Le marchand n'a pas ça !")

# Affiche le panier ainsi que le prix total
total = 0
for article in panier:
    prix_article = boutique[article]
    total += prix_article
print(f'Panier : {panier} Total : {total}$')

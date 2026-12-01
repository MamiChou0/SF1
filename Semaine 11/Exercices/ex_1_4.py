# Demande la phrase à l'utilisateur, retire les espaces et la capitalisation
phrase = input('Phrase : ').replace(' ', '').lower()

# Inverse la phrase
phrase_inverse = phrase[::-1]

# Compare la phrase originale et la phrase inversée pour voir s'il s'agit d'un palindrome
if phrase_inverse == phrase:
    print('Palindrome magique !')
else:
    print('Pas un palindrome')

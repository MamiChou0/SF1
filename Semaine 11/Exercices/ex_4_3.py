import string


# Demande la phrase à l'utilisateur et retire les espaces
phrase = set(input("Phrase : ").replace(" ", ""))
alphabet = set(string.ascii_lowercase)

# Trouve les lettres manquantes en soustrayant les ensembles
manquantes = alphabet - phrase

# Affiche les lettres manquantes s'il y en a
if not manquantes:
    print("C'est un pangramme !")
else:
    print(f"Pas un pangramme. Lettres manquantes : {" ".join(sorted(manquantes))}")

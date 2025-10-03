import random  # module pour sélectionner des éléments au hasard

# Chaîne contenant tous les caractères pour générer le mot de passe
s = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789ù*$^!:;,&éœ'()-è_çà)=“´~#}{[|`\\^@]³²ê~¡÷÷×¿/*-"

# longueur_mot de passe: Demande à l'utilisateur la taille souhaitée du mot de passe.
len_mdp = int(input("Entrez la taille de votre mot de passe : "))

# choisi aléatoirement des caractéres en fonction du nombre choisi par l'utilisateur
l = random.sample(s, len_mdp)

# Permet de concaténer les caractères choisis
mdp = "".join(l)

# Affiche le mot de passe généré à l'écran.
print(mdp)
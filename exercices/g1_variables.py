# Guide 1 - Variables, types et opérateurs

# --- Application 1.1 ---
produit = "Miel de montagne"
quantite = 3
prix_unitaire = 9.90
print(produit)
print(quantite)
print(prix_unitaire)

stock = 5
stock = stock + 12
print(stock)

# Réflexion 1 : 9.90 s'affiche 9.9 car Python n'affiche pas le zéro inutile. La valeur ne change pas.
# Réflexion 2 : dans stock = stock + 12, Python calcule d'abord à droite (ancienne valeur + 12),
# puis range le résultat à gauche, dans stock.

# --- Application 1.2 ---
ville = "Issoire"
nb_clients = 54
panier_moyen = 17.28
objectif_atteint = False
code_postal = "63500"
print(type(ville))
print(type(nb_clients))
print(type(panier_moyen))
print(type(objectif_atteint))
print(type(code_postal))

# ville : str (texte) ; nb_clients : int (entier) ; panier_moyen : float (nombre à virgule)
# objectif_atteint : bool (vrai ou faux) ; code_postal : str (texte)

# Réflexion 1 : un code postal est un identifiant, et un entier perdrait le zéro initial (01000).
# Réflexion 2 : téléphone : str ; âge : int ; note sur 20 : float.

# --- Application 1.3 ---
quantite = 4
prix_unitaire = 5.80
montant = quantite * prix_unitaire
print(round(montant, 2))

prix_ht = 12
tva = 0.055
prix_ttc = prix_ht + prix_ht * tva
print(round(prix_ttc, 2))

nb_bouteilles = 50
nb_cartons = nb_bouteilles // 6
reste = nb_bouteilles % 6
print(nb_cartons)
print(reste)

ca_1 = 377.50
ca_2 = 279.10
ca_3 = 276.50
moyenne = (ca_1 + ca_2 + ca_3) / 3
print(round(moyenne, 2))

# Réflexion 1 : % donne le nombre de bouteilles restantes après avoir rempli les cartons de 6.
# Un nombre est pair si nombre % 2 == 0.
# Réflexion 2 : oui. La division est prioritaire : sans parenthèses, seul ca_3 est divisé par 3,
# et on obtient 748.77 au lieu de 311.03.

# --- Application 1.4 ---
ca_riom = 279.10
objectif_riom = 300
print(ca_riom >= objectif_riom)
print(ca_riom != 0)
print(12 % 6 == 0 and 12 // 6 == 2)

# 1. False : le chiffre d'affaires de Riom n'est pas supérieur ou égal à son objectif.
# 2. True : le chiffre d'affaires de Riom est différent de 0.
# 3. True : 12 bouteilles tiennent dans exactement 2 cartons de 6.

# --- Application 1.5 ---
quantite = 8
prix_unitaire = 5.80
categorie = "Crèmerie"
montant = quantite * prix_unitaire
print(montant > 40 and categorie == "Crèmerie")
print(quantite <= 0 or quantite > 100)
print(categorie != "Boissons")

# 1. True : le montant dépasse 40 € et la catégorie est Crèmerie.
# 2. False : la quantité n'est pas anormale.
# 3. True : la catégorie est différente de Boissons.

# Réflexion : on utilise or car une seule des deux conditions suffit pour que la quantité
# soit anormale. Elle ne peut pas être à la fois <= 0 et > 100 : avec and, on aurait toujours False.

# --- Exercice éclair ---
print(8 % 2 == 0)
print(45 % 7)
print(3 ** 5)
print(12 + 15 + 7 > 30)
print(25 / 5 >= 6)
print(4 * 5 == 20)
print(6 + 9 < 20 - 10)
print(10 > 5 and 2 < 3)
print(2 * 3 > 5 or 20 / 4 < 6)
print(4 ** 2 != 8 * 2)

# --- Application 1.6 ---
magasin = "Issoire"
ca = 276.5
nb_ventes = 16
print(f"Magasin : {magasin}")
print(f"Chiffre d'affaires : {ca:.2f} €")
print(f"Montant moyen par vente : {ca / nb_ventes:.2f} €")

# Réflexion : 276.50 € se lit clairement comme un montant, avec les centimes et l'unité.

# --- Application 1.7 ---
prix_ht = float(input("Prix hors taxe : "))
prix_ttc = prix_ht * 1.055
print(f"Prix TTC : {prix_ttc:.2f} €")

quantite = input("Quantité : ")
print(quantite * 2)       # sans conversion
print(int(quantite) * 2)  # avec conversion

# Réflexion 1 : sans conversion, le texte est répété (6 donne 66), ce qui est permis.
# Réflexion 2 : int("3.5") provoque une ValueError ; int(float("3.5")) donne 3.
# Réflexion 3 : input() ne devine pas le type voulu, il renvoie le texte tapé.

# --- Activité de fin de guide ---
#1 . Informations 
produit = input("Le nom du produit : ")
quantite = int(input("Quantité : "))
prix_unitaire = float(input("Prix unitaire : "))

# 2 . Montant hors remise 
montant = quantite * prix_unitaire 
print (f" Montant hors remise : {montant:.2f} €")

# 3 . Remise 
remise = montant >= 50 
print (remise)

# 4 . Montant final 
montant_final = montant * 0.9 if remise else montant 
print (f" Montant final : {montant_final:.2f} €")

# 5 . Chiffre d'affaire total 
ca_avant = float(input("Chiffre d'affaire deja realise : "))
ca_total = ca_avant + montant_final 
print (f" Chiffre d'affaire total : {ca_total:.2f} €")

# 6 . Ticket de caisse 
print("=" * 20)
produit = input("Produit : ")
quantite = int(input("Quantité : "))
prix_unitaire = float(input("Prix unitaire : "))
montant = quantite * prix_unitaire 
print (f" Montant : {montant:.2f} €")
remise = montant >= 50 
print (f" Remise appliquee : {remise}")
montant_final = montant * 0.9 if remise else montant 
print (f" A payer : {montant_final:.2f} €")
ca_avant = 100
ca_total = ca_avant + montant_final 
print (f" CA de la journee : {ca_total:.2f} €")
print("=" * 20)

# Réflexion 1 :
# Entrées : le produit, la quantité, le prix unitaire, le CA déjà réalisé.
# Traitement : calculer le montant, vérifier la remise, calculer le montant à payer
# et le nouveau CA.
# Sorties : le ticket de caisse.

# Réflexion 2 : le calcul du chiffre d'affaires (ca_total = ca_avant + montant_final),
# car je n'avais pas compris la différence entre le CA déjà réalisé et le nouveau.

# Réflexion 3 : le montant devient négatif, il n'y a pas de remise et le CA diminue.
# On peut l'accepter pour un remboursement, mais sinon c'est une erreur de saisie :
# il vaudrait mieux distinguer les deux cas.

                            
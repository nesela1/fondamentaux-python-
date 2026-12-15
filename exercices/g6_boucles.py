# Guide 6 - Les boucles : automatiser les traitements repetitifs 

# --- Application 6.1 --- 

produits = ["Pommes", "Carottes", "Miel de montagne", "Jus de pomme"]

# 1. Affichage des produits en majuscules 
for produit in produits: 
    print(f"produit : {produit.upper()}")
print("Fin de liste")

# produit : POMMES
# produit : CAROTTES
# produit : MIEL DE MONTAGNE
# produit : JUS DE POMME
# Fin de liste

# 2. Chaine VOLCANS 
chaine = "VOLCANS"
for lettre in chaine: 
    print(f"Lettre : {lettre}")
print("Fin de la chaine")

# Lettre : V
# Lettre : O
# Lettre : L
# Lettre : C
# Lettre : A
# Lettre : N
# Lettre : S
# Fin de la chaine

# 3. prix TTC 
prix = [3.20, 2.10, 9.90, 3.50]
for prix_HT in prix: 
    prix_TTC = prix_HT + prix_HT * 0.055 
    print(f"Prix TTC : {prix_TTC:.2f} euro")
print("Fin des prix")

# Prix TTC : 3.38 euro
# Prix TTC : 2.22 euro
# Prix TTC : 10.44 euro
# Prix TTC : 3.69 euro
# Fin des prix

# Reflexion : ajout d'un 5eme prix a la liste 
prix.append(10)
print(prix)
print(prix)
for prix_HT in prix: 
    prix_TTC = prix_HT + prix_HT * 0.055 
    print(f"Prix TTC : {prix_TTC:.2f} euro")
print("Fin des prix")

# Prix TTC : 3.38 euro
# Prix TTC : 2.22 euro
# Prix TTC : 10.44 euro
# Prix TTC : 3.69 euro
# Prix TTC : 10.55 euro
# Fin des prix

# J'ai ajouter une ligne de code pour l'ajout de la valeur et une ligne print() pour verifier que ma modification a bien ete prise en compte. 
# Cette methode est plus efficace et permet la rapidite et la diminution des erreurs. 

# --- Application 6.2 ---

# 1. Affichage 
prix_unitaire = 9.90 
for quantite in range (1, 11):
    total = prix_unitaire * quantite
    if quantite == 1:
        print(f"{quantite} pot : {total:.2f} euro")
    else:
        print(f"{quantite} pots: {total:.2f} euro")

# 1 pot : 9.90 euro
# 2 pots: 19.80 euro
# 3 pots: 29.70 euro
# 4 pots: 39.60 euro
# 5 pots: 49.50 euro
# 6 pots: 59.40 euro
# 7 pots: 69.30 euro
# 8 pots: 79.20 euro
# 9 pots: 89.10 euro
# 10 pots: 99.00 euro

# 2. 
top_produits = ["Fromage de chèvre", "Miel de montagne", "Jus de pomme"]
for rang, produit in enumerate(top_produits,start=1):
    print(f"{rang}. {produit}")

# 1. Fromage de chèvre
# 2. Miel de montagne
# 3. Jus de pomme

# --- Application 6.3 --- 

quantites = [6, 2, 8, 3, 8, 1] 
prix = [3.20, 2.10, 1.50, 4.20, 3.50, 9.90]

# 1.a quantite totale avec une boucle : Quantite totale : 28.00
total = 0
for quantite in quantites:
    total = total + quantite
print(f"Quantite totale : {total:.2f}")

# 1.b verification avec sum()
quantite_total = sum(quantites)      # 28 

# 2. Chiffre d'affaires total
for i in range(len(quantites)):
    ca_total = quantites[i]* prix[i]
    print(f"Chiffre d'affaire total: {ca_total:.2f} euro")

# Chiffre d'affaire total: 19.20 euro
# Chiffre d'affaire total: 4.20 euro
# Chiffre d'affaire total: 12.00 euro
# Chiffre d'affaire total: 12.60 euro
# Chiffre d'affaire total: 28.00 euro
# Chiffre d'affaire total: 9.90 euro

# 3. La plus petite quantite sans min()
plus_petite = quantites[0]
for quantite in quantites:
    if quantite < plus_petite: 
        plus_petite = quantite
print(plus_petite) 

# 1 

# Reflexion: test 
quantites = [6, 2, 8, 3, 8, 1] 
prix = [3.20, 2.10, 1.50, 4.20, 3.50]

for i in range(len(quantites)):
    ca_total = quantites[i]* prix[i]
    print(f"Chiffre d'affaire total: {ca_total:.2f} euro")

# Chiffre d'affaire total: 19.20 euro
# Chiffre d'affaire total: 4.20 euro
# Chiffre d'affaire total: 12.00 euro
# Chiffre d'affaire total: 12.60 euro
# Chiffre d'affaire total: 28.00 euro
# Traceback (most recent call last):
#  File "<python-input-13>", line 2, in <module>
#    ca_total = quantites[i]* prix[i]
#                            ~~~~^^^
# IndexError: list index out of range

# --- Application 6.4 --- 

quantites = ["6", "", "8", "deux", "3", "-5", "4"]

# 1. les quantites vides apres strip()
nb_vide = 0 
for quantite in quantites:
    quantite.strip()
    if quantite == "":
        nb_vide += 1
print(f"{nb_vide} quantite vide")

# 1 quantite vide

# 2. 
nb_valide = 0 
quantites_valide = []
for quantite in quantites:
    if quantite.isdigit() is True: 
        quantite = int(quantite)
        nb_valide += 1 
        quantites_valide.append(quantite)
print(f" La liste quantites valide contient {nb_valide} chiffres : {quantites_valide}")

# La liste quantites valide contient 4 chiffres : [6, 8, 3, 4]

# 3. 
quantites = ["6", "", "8", "deux", "3", "-5", "4"]

quantites_valide = []
quantites_rejetee = []
for quantite in quantites:  
    element = quantite.strip()
    if element.isdigit():
        quantites_valide.append(element)
    else: 
        quantites_rejetee.append(quantite)
print(f" {len(quantites_valide)} valeurs valides : {quantites_valide}")
print(f" {len(quantites_rejetee)} valeurs rejetees : {quantites_rejetee}") 

taux_rejet = len(quantites_rejetee) / len(quantites)
print(f" Taux de rejet : {taux_rejet:.1%}")

# 4 valeurs valides : ['6', '8', '3', '4']
#  3 valeurs rejetees : ['', 'deux', '-5']
#  Taux de rejet : 42.9% 

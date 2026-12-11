# Guide 2 - Les chaînes de caractères

# --- Application 2.1 ---

produit = "Fromage de chèvre" 
print(produit[0])
print(produit[-1])
print(produit[8])

# Oui
# Reflexion : le "d" de "de" a l'idex positif 8. 

# --- Application 2.2 ---

vente = "CLE-2026-02-04-V021"
print(vente[ :4]) ou print(vente[0:4])
print(vente[4:14])
print(vente[-4:])
print(vente[9:11])

# Reflexion 1 : la regle "debut inclus, fin exclu" est pratique parce qu'elle permet de calculer la longeure d'une chaine de caracteres. 
# Reflexion 2 : la methode fonctionnera a condition d'adapter le code d'extraction et un besoin d'uniformite dans les donnees. 

# --- Application 2.3 ---

libelle = "Jus de pomme bio 1L"
print(len(libelle))
print("bio" in libelle)
print("Bio" in libelle)
print(libelle.endswith("1L"))
print(libelle.startswith("Ju"))

# --- Application 2.4 ---
# Informations 
m1 = "ISSOIRE" 
m2 = " issoire"
m3 = "Issoire  "

# Test m1 == m2 
print(m1 == m2)  #False

# Nettoyage et comparaison 
m2 = m2.strip().capitalize()
m3 = m3.strip()
print(m2) #Issoire
print(m3) ##Issoire
print(m1 == m2) #False
print(m1 == m2) #False
print(m2 == m3) #True 

# Affichage entre crochets
print(f"[{m1}], [{m2}], [{m3}]") #[ISSOIRE], [Issoire], [Issoire]

# Reflexion 1 : l'odre d'appel de strip() et de capitalize() se fait fonction de l'ordre de positionnement de gauche a droite. 
# Test 
" issoire".capitalize().strip() # 'issoire' 
# Le resultat n'est pas le meme les " " sont devenu ' ' et l'espace avant le mot a disparu. 
# L'ordre de positionnement a une importance en fonction du mot. 

# Reflexion 2 : on utilise capitalize () pour "lentilles vertes" pour avoir une majuscule dans le premier caractere uniquement 
# alors que title() ajoute une lettre capitale pour chaque mot. 

# --- Application 2.5 ---
prix_brut = "9,90"
float(prix_brut)  

# Traceback (most recent call last): File "<python-input-23>", line 1, in <module>
# float(prix_brut)
# ~~~~~^^^^^^^^^^^
# ValueError: could not convert string to float: '9,90

# Correction 
prix_brut = "9,90"
prix_brut = prix_brut.replace(",",".")
float(prix_brut) # 9.9

# --- Application 2.6 ---
date_vente = "2026-02-04" 
morceaux = date_vente.split("-")
print(morceaux) # ['2026', '02', '04']
ou 
print(morceaux[0]) # 2026 pour l'annee
print(morceaux[1]) # 02 pour le mois 
print(morceaux[2]) # 04 pour le jour 

print(f"{morceaux[2]}/{morceaux[1]}/{morceaux[0]}")  # 04/02/2026 

# Reflexion : la methode la plus robuste est le split si le format change un peu. 
# parce que le split decoupe au niveau de separateurs alors que le slicing decoupe a des positions fixes ce qui n'est pas l'ideale. 

# --- Activite de fin de guide ---
ligne = "V047;  riom ;  JUS DE POMME ;8;3,50" 

# 1 . Decoupage 
print(ligne.split(";")) # ['V047', '  riom ', '  JUS DE POMME ', '8', '3,50']

# 2 et 3 . Rangement et nettoyage 
morceaux = ligne.split(";")
id_vente = morceaux[0]
print(id_vente)                                     # V047
magasin = morceaux[1].strip().capitalize()
print(magasin)                                      # Riom
produit = morceaux[2].strip().lower().capitalize()
print(produit)                                      # Jus de pomme 
quantite = int(morceaux[3])
print(quantite)                                     # 8 
prix_unitaire = float(morceaux[4].replace(",","."))
print(prix_unitaire)                                # 3.5 

# 4 . le montant de la vente 
montant = prix_unitaire * quantite 
print(montant)                                      # 28.0
ou 
print(f"Montant de la vente : {montant:.2f} €")     # Montant de la vente : 28.00 €

# 5 . Identifiant 
print(id_vente.startswith("V"))                     # True 

# 6 . Affichage 
# Vente V047 | Riom | Jus de pomme | 8 x 3.50 € = 28.00 €
print(f"Vente {id_vente} | {magasin} | {produit} | {quantite} x {prix_unitaire} € = {montant:.2f} €")

# Identifiant valide : True
print(f"Identifiant valide : {id_vente.startswith("V")}")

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


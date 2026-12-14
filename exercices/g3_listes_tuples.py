# Guide 3 : Les listes et les tuples

# --- Application 3.1 ---
produit = ["Pommes", "Carottes", "Miel de montagne", "Jus de pomme"]
quantite = [6,2,3,8]
print(produit)
# ['Pommes', 'Carottes', 'Miel de montagne', 'Jus de pomme']
print(quantite)
# [6, 2, 3, 8]
len(produit)
# 4 
len(quantite)
# 4
 
# Réflexion : dans le cas d'une suppression d'un élément dans une seule des deux listes, il y aura un décalage dans la correspondance entre la liste des produits et la liste des quantités, à partir de l'élément supprimé.
# Sauf si l'élément supprimé laisse un espace vide (par exemple remplacé par None) : dans ce cas, seul le produit ou la quantité correspondante dans l'autre liste sera impacté.

# --- Application 3.2 ---
Jours = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi"]
ca_journalier = [62.5, 48.0, 71.2, 55.9, 80.3, 59.6]
print(ca_journalier[2])
# 71.2 
print(ca_journalier[-3: ])
# [55.9, 80.3, 59.6]
print(f"Samedi : {ca_journalier[-1]} €")
# Samedi : 59.6 €

# Réflexion : l'indexation en Python commence à 0, donc jours[2] et ca_journalier[2] désignent le 3e élément : mercredi et 71.2.
# Les deux listes étant supposées dans le même ordre, mercredi correspond à 71.2.

# --- Application 3.3 ---

rayon = ["Pommes", "Carottes", "Lentilles vertes"]
# 1. ['Pommes', 'Carottes', 'Lentilles vertes', 'Miel de montagne']
rayon.append("Miel de montagne")
print(rayon)

# 2. ['Pommes', 'Fromage de chèvre', 'Carottes', 'Lentilles vertes', 'Miel de montagne']
rayon.insert(1, "Fromage de chèvre")
print(rayon)

# 3.  ['Pommes', 'Fromage de chèvre', 'Carottes bio', 'Lentilles vertes', 'Miel de montagne']
rayon.index("Carottes")
# 2 
rayon [2] = "Carottes bio"
print(rayon)

# 4. ['Pommes', 'Fromage de chèvre', 'Carottes bio', 'Miel de montagne']
rayon.remove("Lentilles vertes")
print(rayon)

# 5. Retire : Miel de montagne
dernier = rayon.pop ()
print(f"Retire : {dernier}")

# Reflexion 1: ayant inserer "Fromage de chevre" a l'index 1, l'index de "Carottes" s'est incremente de 1, lui donnant l'index de 2. 
# En testant, rayon.index("Carottes") j'obtient la meme chose, a savoir 2. 
# Reflexion 2: J'obtient une erreur ValueError: list.remove(x) : x not in list
# Verifier si "Kiwi" est present dans la liste en utilisant une condition:

if "Kiwi" in rayon:
    rayon.remove("Kiwi")
else:
    print("Kiwi n'est pas dans le rayon")

# --- Application 3.4 ---
montants = [19.2, 4.2, 59.4, 33.6, 23.2, 7.5]
triee = sorted(montants)
print(triee)
# [4.2, 7.5, 19.2, 23.2, 33.6, 59.4]
print(montants)
# [19.2, 4.2, 59.4, 33.6, 23.2, 7.5]
montants.sort(reverse=True)
print(montants[:3])
# [59.4, 33.6, 23.2]
print (23.2 in montants)
# True
print(triee.index(23.2))
print(montants.index(23.2))
# 3 dans la liste triee et 2 dans la liste montans apres le tri. 

# --- Application 3.5 --- 
quantites = [4, 2, 5, 2, 6, 2, 8, 1]

# 1.
print(f" Le nombre de ventes : {len(quantites)}")
# Le nombre de ventes : 8 
total = sum(quantites)
print (f"Quantite totale : {total}")
# Quantite totale : 30
moyenne = total/len(quantites)
print(f"Quantite moyenne : {moyenne:.2f}")
# Quantite moyenne : 3.75
print(f"Quantite la plus petite: {min(quantites)}")
# Quantite la plus petite: 1
print(f"Quantite la plus grande: {max(quantites)}")
# Quantite la plus grande: 8

# Reflexion 1: 
# 1.a la moyenne est de 3.75
# 1.b la mediane 
from statistics import median
n = len(quantites)
if n == 0: 
    print("La liste est vide, il n'y a pas de median")
else: 
    print(median(quantites))
# La median est de 3 
# 1.c a l'ajout d'une vente exceptionnelle de 60 articles
quantites.append(60)
total = sum(quantites)
moyenne = total/len(quantites)
print(moyenne)
# la moyenne est de 10.0 
print(median(quantites))
# la mediane est de 4 
# la moyenne a le plus bouge. 
# Reflexion 2: pour decrire une "vente typique" au responsable, j'utiliserai la mediane parce quelle est plus representative des ventes et fluctue le moins en cas de vente exceptionnelle. 

# --- Application 3.6 --- 
arrivage_lundi = ["Pommes", "Carottes"]
arrivage_mardi = ["Miel de montagne", "Pommes"]
arrivage = arrivage_lundi + arrivage_mardi 
print(arrivage)
# ['Pommes', 'Carottes', 'Miel de montagne', 'Pommes']
print(", ".join(arrivage))
# Pommes, Carottes, Miel de montagne, Pommes
print(arrivage.count("Pommes"))
# 2 

# --- Application 3.7 --- 
magasin = ("Issoire", "63500", 2019)
nom, code_postal, annee_ouverture = magasin 
print(f"Le magasin {nom} situe au {code_postal} a ouvert en {annee_ouverture}")
# Le magasin Issoire situe au 63500 a ouvert en 2019

magasin [2] = "Vetement"
# TypeError : 'tuple' object does not support item assignment

scores_satisfaction = (4, 5, 3, 4, 5, 4, 2)
print(scores_satisfaction.count(4))
# 3 

print(scores_satisfaction.index(5))
# 1

moyenne = sum(scores_satisfaction)/len(scores_satisfaction)
print(f" La note moyenne : {moyenne:.2f}")
# La note moyenne : 3.86

# Reflexion 1: Dans le cas ou les donnees ne doivent pas etre modifiees. 
# Reflexion 2 : Non, le deballage de l'etape 1 ne fonctionnerait pas car le tuple contient 3 variables. 

# --- Activite de fin de guide ---
semaine_1 = (62.5, 48.0, 71.2, 55.9, 80.3, 59.6)
semaine_2 = (58.4, 52.1, 69.8, 61.0, 91.7, 64.2)
jours = ("lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi")

# 1. ca_total / semaine et evolution en % entre les semaines
ca_total1 = sum(semaine_1)
print(ca_total1)
# 377.5

ca_total2 = sum(semaine_2)
print(ca_total2)
# 397.2

evolution = (ca_total2 - ca_total1)/ca_total1
print(f" Evolution en pourcentage: {evolution:.1%}")
# Evolution en pourcentage: 5.2%

# 2. max ca_total2 et le jour correspondant
print(max(semaine_2))            # 91.7 
print(semaine_2.index(91.7))     # 4 
print(jours[4])                  # Vendredi 

# 3. conversion 
analyse = list(semaine_2)
print(jours.index("jeudi"))      # 3
analyse [3] = 66.0 
print(analyse)                   # [58.4, 52.1, 69.8, 66.0, 91.7, 64.2]

# 4. ajout du ca du dimanche 
analyse.append(35.5)
print(analyse)                   # [58.4, 52.1, 69.8, 66.0, 91.7, 64.2, 35.5]

# 5. supression 
print(min(analyse))              # 35.5
analyse.remove(35.5)
print(analyse)                   # [58.4, 52.1, 69.8, 66.0, 91.7, 64.2]
moyenne = sum(analyse)/len(analyse)
print(f" la moyenne : {moyenne:.2f} €")   # la moyenne : 67.03 €

# 6. les 3 meilleurs ca de analyse 
triee = sorted(analyse)
print(analyse[:3])                        # [58.4, 52.1, 69.8]

# 7. separation par des /
print("/ ".join(jours))                   # lundi/ mardi/ mercredi/ jeudi/ vendredi/ samedi

# Reflexion 1: Garder le tuple intact permet de conserver la donnée brute. 
# Reflexion 2: Dans les deux cas il faut le mentionne. on peut calculer la moyenne en enlevant la plus petite valeur, comme dans ce cas, une ouverture exceptionelle donc le resultat ne represente pas la realite de la semaine avec cette valeur.
# autrement c'est une manipulation trompeuse. surtout pour comparaitre entre les semaines. 
















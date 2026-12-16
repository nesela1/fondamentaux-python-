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
  # ca_total = quantites[i]* prix[i]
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

# --- Application 6.5 --- 

stock = {"Pommes": 34, "Carottes": 3, "Miel de montagne": 12, "Jus de pomme": 0, "Yaourt nature": 4}

# 1. produit : quantite 
for produit, quantite in stock.items():
    print(f" {produit} : {quantite}")

#  Pommes : 34
#  Carottes : 3
#  Miel de montagne : 12
#  Jus de pomme : 0
#  Yaourt nature : 4

# 2. Affichage RUPTURE ou A COMMANDER ou rien 
for produit, quantite in stock.items():
    if quantite == 0 : 
        print(f"{produit} : RUPTURE")
    elif quantite < 5 : 
        print(f"{produit} : A COMMANDER")

# Carottes : A COMMANDER
# Jus de pomme : RUPTURE
# Yaourt nature : A COMMANDER

# 3. Construction de la liste a_commander: 

a_commander = []
for produit, quantite in stock.items():
    if quantite <=5:
        a_commander.append(produit)
print(f"La liste des produits a commande : {",".join(a_commander)}")

# La liste des produits a commande : Carottes,Jus de pomme,Yaourt nature

# --- Application 6.6 --- 
ventes = [
    {"produit": "Pommes", "categorie": "Fruits et légumes", "quantite": 6, "prix": 3.20},
    {"produit": "Miel de montagne", "categorie": "Épicerie", "quantite": 3, "prix": 9.90},
    {"produit": "Carottes", "categorie": "Fruits et légumes", "quantite": 2, "prix": 2.10},
    {"produit": "Lentilles vertes", "categorie": "Épicerie", "quantite": 8, "prix": 4.20},
    {"produit": "Pommes", "categorie": "Fruits et légumes", "quantite": 4, "prix": 3.20},
]

# 1. nb de vente par categorie
nb_vente_cat = {}
for vente in ventes: 
    categorie = vente["categorie"]
    if categorie not in nb_vente_cat: 
        nb_vente_cat[categorie] = nb_vente_cat.get(categorie, 0) + 1
    else:
        nb_vente_cat[categorie] = nb_vente_cat[categorie] + 1
print(nb_vente_cat)

# {'Fruits et légumes': 3, 'Épicerie': 2}

# 2. Quantite vendue par categorie 
quantite_cat = {}
for vente in ventes: 
    quantite = vente["quantite"]
    categorie = vente["categorie"]
    if categorie not in quantite_cat:
        quantite_cat[categorie] = quantite_cat.get(categorie, 0) + vente["quantite"]
    else: 
        quantite_cat[categorie] = quantite_cat.get(categorie) + vente["quantite"]
print(quantite_cat)

# {'Fruits et légumes': 12, 'Épicerie': 11}

# 3. ca_cat
ca_cat = {}
for vente in ventes: 
    categorie = vente["categorie"]
    montant = vente["quantite"] * vente["prix"]
    if categorie not in ca_cat:
        ca_cat[categorie] = ca_cat.get(categorie, 0) + montant
    else: 
        ca_cat[categorie] = ca_cat.get(categorie) + montant 
print("Chiffre d'affaire par categorie : ")
for categorie, ca in ca_cat.items(): 
    print(f"{categorie} : {ca:.2f} euro")

# Chiffre d'affaire par categorie : 
# Fruits et légumes : 181.00 euro
# Épicerie : 316.50 euro

# 4. La categorie qui rapporte le plus 
ca_cat = {"Fruits et légumes": 181, "Épicerie": 316.50}
meilleure_cat = None
meilleur_ca = None
for categorie, ca in ca_cat.items(): 
    if meilleur_ca is None or ca> meilleur_ca: 
        meilleure_cat = categorie
        meilleur_ca = ca
print(f"La categorie qui rapporte le plus : {meilleure_cat} ({meilleur_ca:.2f} euro)")

# La categorie qui rapporte le plus : Épicerie (316.50 euro)

# Reflexion 1:
# ce qui reste identique la structure on commence par un dictionnaire vide, une boucle puis le resultat a la fin. 
# ce qui change la cle et la valeur dans ventes a chaque fois. 

# Reflexion 2: 
# dans SQL cela correspond a GROUP BY. 
# dans Excel cela correspond a un tableau croise dynamique. 

# --- Application 6.7 ---
epargne = 0 
epargne_par_semaine = 35
nb_semaine = 0 
objectif = 480 
while epargne < objectif:
    epargne += epargne_par_semaine
    nb_semaine += 1
    print(f"Semaine {nb_semaine} : {epargne} euro epargne")
print(f" Nombre de semaines necessaires : {nb_semaine}")

# Semaine 1 : 35 euro epargne
# Semaine 2 : 70 euro epargne
# Semaine 3 : 105 euro epargne
# Semaine 4 : 140 euro epargne
# Semaine 5 : 175 euro epargne
# Semaine 6 : 210 euro epargne
# Semaine 7 : 245 euro epargne
# Semaine 8 : 280 euro epargne
# Semaine 9 : 315 euro epargne
# Semaine 10 : 350 euro epargne
# Semaine 11 : 385 euro epargne
# Semaine 12 : 420 euro epargne
# Semaine 13 : 455 euro epargne
# Semaine 14 : 490 euro epargne
# Nombre de semaines necessaires : 14

# 2. JAI PAS COMPRIS ????

# Reflexion : ???

# --- Application 6.8 --- 
montants = [19.2, 4.2, 59.4, 33.6, 73.2, 7.5]
grosse_vente = 0
for montant in montants: 
    if montant > 50:
        print(f"Le montant de la vente : {montant} (position: {montants.index(montant)})")
        grosse_vente += 1
        break
    if montant < 50: 
        continue
if grosse_vente == 0:
    print("Aucune grosse vente")

# Le montant de la vente : 59.4 (position: 2)

# Reflexion : pour ne pas perdre de temps et d'espace de stockage et de traitement des donnees. 
# Sur un fichier a un million de lignes on gagne du temps et on evite les erreurs/bugs. 

# --- Activite de fin de semaine --- 

ventes = [
    {"id": "V001", "jour": "lundi", "magasin": "Clermont", "produit": "Carottes", "quantite": 1, "prix": 2.10},
    {"id": "V002", "jour": "lundi", "magasin": "Clermont", "produit": "Miel de montagne", "quantite": 3, "prix": 9.90},
    {"id": "V005", "jour": "lundi", "magasin": "Riom", "produit": "Yaourt nature", "quantite": 5, "prix": 1.50},
    {"id": "V009", "jour": "lundi", "magasin": "Issoire", "produit": "Fromage de chèvre", "quantite": 4, "prix": 5.80},
    {"id": "V013", "jour": "mardi", "magasin": "Clermont", "produit": "Miel de montagne", "quantite": 7, "prix": 9.90},
    {"id": "V016", "jour": "mardi", "magasin": "Riom", "produit": "Yaourt nature", "quantite": 5, "prix": 1.50},
    {"id": "V019", "jour": "mardi", "magasin": "Issoire", "produit": "Fromage de chèvre", "quantite": 8, "prix": 5.80},
    {"id": "V021", "jour": "mercredi", "magasin": "Clermont", "produit": "Pommes", "quantite": 7, "prix": 3.20},
    {"id": "V026", "jour": "mercredi", "magasin": "Riom", "produit": "Fromage de chèvre", "quantite": 2, "prix": 5.80},
    {"id": "V030", "jour": "mercredi", "magasin": "Issoire", "produit": "Carottes", "quantite": 4, "prix": 2.10},
]

# 1. ajout de la cle "montant" a chaque vente 
for vente in ventes: 
    vente["montant"] = vente["quantite"] * vente["prix"]
    vente["montant"] = round(vente["montant"], 2)
print ( "[" + "\n".join(str(vente) for vente in ventes)+ "]")

#[
# {'id': 'V001', 'jour': 'lundi', 'magasin': 'Clermont', 'produit': 'Carottes', 'quantite': 1, 'prix': 2.1, 'montant': 2.1}
# {'id': 'V002', 'jour': 'lundi', 'magasin': 'Clermont', 'produit': 'Miel de montagne', 'quantite': 3, 'prix': 9.9, 'montant': 29.7}
# {'id': 'V005', 'jour': 'lundi', 'magasin': 'Riom', 'produit': 'Yaourt nature', 'quantite': 5, 'prix': 1.5, 'montant': 7.5}
# {'id': 'V009', 'jour': 'lundi', 'magasin': 'Issoire', 'produit': 'Fromage de chèvre', 'quantite': 4, 'prix': 5.8, 'montant': 23.2}
# {'id': 'V013', 'jour': 'mardi', 'magasin': 'Clermont', 'produit': 'Miel de montagne', 'quantite': 7, 'prix': 9.9, 'montant': 69.3}
# {'id': 'V016', 'jour': 'mardi', 'magasin': 'Riom', 'produit': 'Yaourt nature', 'quantite': 5, 'prix': 1.5, 'montant': 7.5}
# {'id': 'V019', 'jour': 'mardi', 'magasin': 'Issoire', 'produit': 'Fromage de chèvre', 'quantite': 8, 'prix': 5.8, 'montant': 46.4}
# {'id': 'V021', 'jour': 'mercredi', 'magasin': 'Clermont', 'produit': 'Pommes', 'quantite': 7, 'prix': 3.2, 'montant': 22.4}
# {'id': 'V026', 'jour': 'mercredi', 'magasin': 'Riom', 'produit': 'Fromage de chèvre', 'quantite': 2, 'prix': 5.8, 'montant': 11.6}
# {'id': 'V030', 'jour': 'mercredi', 'magasin': 'Issoire', 'produit': 'Carottes', 'quantite': 4, 'prix': 2.1, 'montant': 8.4}
#]

# 2. le CA total et le montant moyen par vente: 
ventes = [
{'id': 'V001', 'jour': 'lundi', 'magasin': 'Clermont', 'produit': 'Carottes', 'quantite': 1, 'prix': 2.1, 'montant': 2.1},
{'id': 'V002', 'jour': 'lundi', 'magasin': 'Clermont', 'produit': 'Miel de montagne', 'quantite': 3, 'prix': 9.9, 'montant': 29.7},
{'id': 'V005', 'jour': 'lundi', 'magasin': 'Riom', 'produit': 'Yaourt nature', 'quantite': 5, 'prix': 1.5, 'montant': 7.5},
{'id': 'V009', 'jour': 'lundi', 'magasin': 'Issoire', 'produit': 'Fromage de chèvre', 'quantite': 4, 'prix': 5.8, 'montant': 23.2},
{'id': 'V013', 'jour': 'mardi', 'magasin': 'Clermont', 'produit': 'Miel de montagne', 'quantite': 7, 'prix': 9.9, 'montant': 69.3},
{'id': 'V016', 'jour': 'mardi', 'magasin': 'Riom', 'produit': 'Yaourt nature', 'quantite': 5, 'prix': 1.5, 'montant': 7.5},
{'id': 'V019', 'jour': 'mardi', 'magasin': 'Issoire', 'produit': 'Fromage de chèvre', 'quantite': 8, 'prix': 5.8, 'montant': 46.4},
{'id': 'V021', 'jour': 'mercredi', 'magasin': 'Clermont', 'produit': 'Pommes', 'quantite': 7, 'prix': 3.2, 'montant': 22.4},
{'id': 'V026', 'jour': 'mercredi', 'magasin': 'Riom', 'produit': 'Fromage de chèvre', 'quantite': 2, 'prix': 5.8, 'montant': 11.6},
{'id': 'V030', 'jour': 'mercredi', 'magasin': 'Issoire', 'produit': 'Carottes', 'quantite': 4, 'prix': 2.1, 'montant': 8.4}
]

ca_total = 0 
for vente in ventes: 
    ca_total += vente["montant"]
    ca_total = round(ca_total, 2)
print(f"Chiffre d'affaire total : {ca_total} euro")
nb_vente = len(ventes)
montant_moyen = ca_total/nb_vente 
print(f"Montant moyen : {montant_moyen:.2f} euro")

# Chiffre d'affaire total : 228.1 euro
# Montant moyen : 22.81 euro

# 3. CA par magasin et par jour 
ca_magasin = {}
ca_jour = {}
for vente in ventes: 
    ca_magasin[vente["magasin"]] = ca_magasin.get(vente["magasin"], 0 ) + vente["montant"]
    ca_jour[vente["jour"]] = ca_jour.get(vente["jour"], 0) + vente["montant"]
for magasin, ca in ca_magasin.items():
    print(f"{magasin} : {ca:.2f} euro")
for jour, ca in ca_jour.items():
    print(f"{jour} : {ca:.2f} euro")

# Clermont : 123.50 euro
# Riom : 26.60 euro
# Issoire : 78.00 euro
# lundi : 62.50 euro
# mardi : 123.20 euro
# mercredi : 42.40 euro

# 4. produit par magasin et produit dans les deux: 
produit_clermont = {vente["produit"] for vente in ventes if vente["magasin"]=="Clermont"}
produit_issoire = {vente["produit"] for vente in ventes if vente["magasin"] == "Issoire"}
print(f"Produit vendus a Clermont: {produit_clermont}")
print(f"Produit vendus a Issoire: {produit_issoire}")
print(f"Produit dans les deux:", produit_clermont & produit_issoire)

# Produit vendus a Clermont: {'Pommes', 'Carottes', 'Miel de montagne'}
# Produit vendus a Issoire: {'Fromage de chèvre', 'Carottes'}
# Produit dans les deux: {'Carottes'}

# 5. la vente au plus gros montant: 
meilleur_vente = ventes[0]
for vente in ventes: 
    if vente["montant"] > meilleur_vente["montant"]:
        meilleur_vente = vente
print(meilleur_vente)

# {'id': 'V013', 'jour': 'mardi', 'magasin': 'Clermont', 'produit': 'Miel de montagne', 'quantite': 7, 'prix': 9.9, 'montant': 69.3}

# 6. classement des magasins par CA avec enumerate(): 
classement = sorted(ca_magasin.items(), key=lambda couple: couple[1], reverse=True)
print(classement)
for rang, (magasin, ca) in enumerate(classement, start=1):
    print(f"{rang}. {magasin} : {ca} euro")

# Reflexion 1: J'ai utilisé l'accumulation pour les ventes, le comptage pour les moyennes, 
# le regroupement par cle pour les CA, le filtrage pour les produits et la plus grosse vente. 
# Reflexion 2: oui le code marchera avec 10000 ventes car on utilise des boucles. 
# Reflexion 3: j'ai repete le meme code avec des petites variables pour le total par magasin et par jour. 
# la meme boucle pour filtere les produits de Clermont et Issoire.
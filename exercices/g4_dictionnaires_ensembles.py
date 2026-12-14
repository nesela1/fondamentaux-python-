# Guide 4 : Dictionnaires et ensembles : structure et dedoublonner 

# --- Application 4.1 --- 

prix = {"Pommes" : 3.20, "Carottes" : 2.10, "Lentilles vertes" : 4.20, "Miel de montagne" : 9.90}
print(prix)
# {'Pommes': 3.2, 'Carottes': 2.1, 'Lentilles vertes': 4.2, 'Miel de montagne': 9.9}

print(len(prix))
# 4 

# Reflexion : Avec deux listes produits et prix, la correspondance repose seulement sur la position.  
# Si on supprime ou trie une seule des deux, les prix se retrouvent associés aux mauvais produits. 
# Avec le dictionnaire, supprime un produit revient a supprime le produit et son prix en même temps.

# --- Application 4.2 --- 
# 1. prix du miel 
print(prix["Miel de montagne"])       # 9.9

# 2. "Kiwi"
print(prix["Kiwi"])
# KeyError : 'Kiwi'

# 3. valeur par defaut 
print(prix.get("Kiwi", "prix inconnu"))    # prix inconnu 

# 4. montant d'une vente de 4 kg de pommes 
montant = prix["Pommes"] * 4 
print(f"Montant : {montant} euro")         # Montant : 12.8 euro

# --- Application 4.3 --- 

stock = {"Pommes": 40, "Carottes": 25, "Miel de montagne": 12}

# 1. 
stock ["Jus de pomme"] = 30 
print(stock)
# {'Pommes': 40, 'Carottes': 25, 'Miel de montagne': 12, 'Jus de pomme': 30}

# 2. 
stock["Jus de pomme"] = stock["Jus de pomme"] - 6 
print(stock)
# {'Pommes': 40, 'Carottes': 25, 'Miel de montagne': 12, 'Jus de pomme': 24}

# 3. 
retire = stock.pop("Miel de montagne")
print(retire)
# 12 

# 4. 
print(stock)
# {'Pommes': 40, 'Carottes': 25, 'Jus de pomme': 24}

# --- Application 4.4 ---
ca_categories = {"Crèmerie": 338.60, "Épicerie": 307.20, "Boissons": 152.70, "Fruits et légumes": 134.60}

# 1.a liste categories  
print(list(ca_categories.keys()))
# ['Crèmerie', 'Épicerie', 'Boissons', 'Fruits et légumes']

# 1.b liste montants
print(list(ca_categories.values()))
# [338.6, 307.2, 152.7, 134.6]

# 2.a le total 
print(f"Le total : {sum(ca_categories.values()):.2f} euro")
# Le total : 933.10 euro

# 2.b la categorie la plus vendue 
print(f"La categorie la plus vendue : {max(ca_categories, key=ca_categories.get)}")
# La categorie la plus vendue : Crèmerie

# 2.c la categorie la moins vendue 
print(f"La categorie la moins vendue : {min(ca_categories, key=ca_categories.get)}")
# La categorie la moins vendue : Fruits et légumes

# 3. la part de la cremerie en pourcentage 
part = ca_categories ["Crèmerie"] /sum(ca_categories.values())
print(f"La part de la cremerie : {part:.1%}")
# La part de la cremerie : 36.3% 

# --- Application 4.5 --- 

ventes = [
    {"id": "V001", "magasin": "Clermont", "produit": "Carottes", "quantite": 1, "prix": 2.10},
    {"id": "V005", "magasin": "Riom", "produit": "Yaourt nature", "quantite": 5, "prix": 1.50},
    {"id": "V009", "magasin": "Issoire", "produit": "Fromage de chèvre", "quantite": 4, "prix": 5.80},
]

# 1. Ajoout d'une quatrieme vente 
ventes.append({"id": "V013", "magasin": "Clermont", "produit": "Miel de montagne", "quantite": 7, "prix": 9.90})
#[
# {'id': 'V001', 'magasin': 'Clermont', 'produit': 'Carottes', 'quantite': 1, 'prix': 2.1}, 
# {'id': 'V005', 'magasin': 'Riom', 'produit': 'Yaourt nature', 'quantite': 5, 'prix': 1.5}, 
# {'id': 'V009', 'magasin': 'Issoire', 'produit': 'Fromage de chèvre', 'quantite': 4, 'prix': 5.8}, 
# {'id': 'V013', 'magasin': 'Clermont', 'produit': 'Miel de montagne', 'quantite': 7, 'prix': 9.9}
#]

# 2. produit de la derniere vente : Miel de montagne
derniere = ventes[3]
print(derniere["produit"])

# 3. montant
ventes[0]["montant"] = ventes[0]["prix"]* ventes[0]["quantite"]

# 4. affichage de la premiere vente 
print(ventes[0])
# {'id': 'V001', 'magasin': 'Clermont', 'produit': 'Carottes', 'quantite': 1, 'prix': 2.1, 'montant': 2.1}

# --- Application 4.6 --- 

clients = ["C12", "C07", "C12", "C33", "C07", "C12", "C41", "C33", "C05"]

# 1.a passage en caise et nombre de clients : 9 
print(len(clients))                   

# 1.b nombre de clients differents : 5 
clients_diff = set(clients)
print(len(clients_diff))

# 2. ajout du client c50 puis c12
clients.append("C50")
## Remarque la clients est une liste ([]) donc on utilise clients.append(), on utilise clients.add() dans le cas d'un ensemble ({})
clients.append("C12")
print(len(clients))
# il contient 11 elements 
## Remarque: pour ajouter plusieurs valeurs d'un coup clients.update(["C50", "C12"])

# 3. discard() et remove ()
clients.discard("C99")       # attributeError 
# discard() n'est pas utilise pour les liste mais sur les ensembles d'ou l'erreur. 
clients.remove("C99")        # ValueError 
# remove() est utilise sur les listes mais la valeur "C99" n'est pas presente d'ou l'erreur. 

# Reflexion : les lignes comptent les achats, les valeurs distinctes comptent les clients.

# --- Application 4.7 --- 

clients_janvier = {"C05", "C07", "C12", "C33", "C41"}
clients_fevrier = {"C07", "C12", "C50", "C61"}

# 1. clients jan et fev : ['C07', 'C12']
print(sorted(clients_janvier & clients_fevrier))

# 2. clients jan non fev : ['C05', 'C33', 'C41']
print(sorted(clients_janvier - clients_fevrier))

# 3. nouveaux clients fev : ['C50', 'C61']
print(sorted(clients_fevrier - clients_janvier))

# 4. clients dans les deux mois : ['C05', 'C07', 'C12', 'C33', 'C41', 'C50', 'C61']
print(sorted(clients_janvier | clients_fevrier))

# 5. taus de fidelisation : 40.0%
fidele = clients_janvier & clients_fevrier
taux = len(fidele)/len(clients_janvier)   
print(f"taux de fidelisation : {taux:.1%}")

# Reflexion : non il ne donne pas la meme chose 
# clients_janvier - clients_fevrier : donne les clients perdus
# clients_fevrier - clients_janvier : donne les nouveaux clients 

# --- Activite de fin de guide ---

stock_riom = {"Pommes": 30, "Yaourt nature": 48, "Jus de pomme": 24, "Eau gazeuse": 60}
prix = {"Pommes": 3.20, "Yaourt nature": 1.50, "Jus de pomme": 3.50, "Eau gazeuse": 0.90, "Miel de montagne": 9.90}
produits_vendus_riom = ["Yaourt nature", "Jus de pomme", "Pommes", "Eau gazeuse", "Yaourt nature", "Pommes", "Jus de pomme", "Yaourt nature", "Eau gazeuse", "Pommes"]

# 1. ajout "Miel de montagne" au stock 
stock_riom ["Miel de montagne"] = 10 

# 2. Ventes 
stock_riom["Yaourt nature"] = stock_riom["Yaourt nature"] + 5
stock_riom["Jus de pomme"] = stock_riom["Jus de pomme"] + 8 

print(stock_riom)
# {'Pommes': 30, 'Yaourt nature': 53, 'Jus de pomme': 32, 'Eau gazeuse': 60} 

# 3. Valeur du stock 
valeur = stock_riom["Pommes"] * prix["Pommes"]
print(f" La valeur du stock: {valeur:.2f} euro")
#  La valeur du stock: 96.00 euro 

# 4. Porduit distincts 
# Le nombre de vente : 10 
print(len(produits_vendus_riom))

# Le nombre de produits differents vendus : 4 
vendus = set(produits_vendus_riom)
print(len(vendus))

# 5. Comparaison 
catalogue = set(prix.keys())
en_stock = set(stock_riom.keys())
vendus = set(produits_vendus_riom)

print(catalogue - vendus)      # {'Miel de montagne'}
print(en_stock & vendus)       # {'Pommes', 'Jus de pomme', 'Yaourt nature', 'Eau gazeuse'}

# 6. Resume 
print(stock_riom)              # stock final : 
print(max(stock_riom, key = stock_riom.get))    






















# 5. Comparaison 
produits_catalogue = set(prix.keys())
print(produits_catalogue)
# {'Jus de pomme', 'Pommes', 'Eau gazeuse', 'Yaourt nature', 'Miel de montagne'}

print(sorted(produits_catalogue - produits_diff_vendus))
# ['Miel de montagne']


# produits en stock et vendus : 


# 6. Resume 
stock_final = stock_riom 
# Le stock final : 

print(max(stock_final, key=stock_final.get()))





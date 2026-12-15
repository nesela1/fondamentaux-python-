# Guide 5 -  Les conditions : faire decider votre programme 

# --- Application 5.1 --- 

# 1. creation 
stock = 4 
seuil_alerte = 5 

if stock < seuil_alerte: 
    print("Alerte : reapprovisionner")
print(f"Stock actuel : {stock}")
# Alerte : reapprovisionner
# Stock actuel : 4

# Test avec stock = 12 
stock = 12
seuil_alerte = 5 

if stock < seuil_alerte: 
    print("Alerte : reapprovisionner")
print(f"Stock actuel : {stock}")
# Stock actuel : 12

# Reflexion : test decalage du dernier print 
# Rien de s'affiche car le dernier print devient sous la condition if. 

# --- Application 5.2 --- 

nb_produit = int(input("Quel nombre de produits : "))
if nb_produit % 2 == 0 :
    print("nombre de produits pair")
else : 
    print("nombre de produits impair")

# Quel nombre de produits : 5674 
# nombre de produits pair 

# --- Application 5.3 --- 

# 1. code qui classe une vente
montant = float(input("Le montant de la vente : "))
if montant < 10:
    statut = "petite vente"
elif montant >= 10 and montant < 30 :
    statut = "vente moyenne"
elif montant >= 30 and montant < 60 : 
    statut = "grosse vente"
else: 
    statut = "vente exceptionnelle"
print(f"statut : {statut}")

# montant : 56
# statut : grosse vente

# 2. test avec les montants :
# montant = 9.99 
# statut : petite vente 

# montant = 10
# statut : vente moyenne 

# montant = 29.99
# statut : vente moyenne 

# montant = 30
# statut : grosse vente 

# montant = 60 
# statut : vente exceptionnelle 

# Reflexion 1: une vente de 75 euro affiche un statut : vente exceptionnelle car le if/elif/else test les conditions et s'arrete a la premiere vrai. 
montant = float(input("Le montant de la vente : "))
if montant >= 60 :
    statut = "vente exceptionnelle"
elif montant >= 30 :
    statut = "grosse vente"
elif montant >= 10 : 
    statut = "vente moyenne" 
else: 
    statut = "petite vente"
print(f"statut : {statut}")

# Reflexion 2: il est indispensable de tester les valeurs limites. 
# pour verifier d'eventuel bug un > au lieu d'un >= par exemple. 


# --- Application 5.4 ---
montant = float(input("montant de la commande ? : "))
ville = str(input("ville de livraison ? :"))
if montant >= 60 : 
    livraison = 0 
    print("Livraison gratuite")
elif ville == "Clermont-Ferrand":
    livraison = 3 
else: 
    livraison = 6.50 
montant_total = montant + livraison
print(f"A payer : {montant_total} euro")

# montant = 56
# ville = Clermond-Ferrand 
# A payer : 62.5 euro 

# 2. Nettoyage 
ville = "clermond-ferrand "
ville = ville.strip().title()
print(ville)                          # Clermond-Ferrand 

# 3. Affichage de la livraison et le total a payer 
montant = float(input("montant de la commande ? : "))
ville = str(input("ville de livraison ? :"))
if montant >= 60 : 
    livraison = 0 
    print("Livraison gratuite")
elif ville == "Clermont-Ferrand":
    livraison = 3 
    print("Livraison : 3 euro")
else: 
    livraison = 6.50 
    print("Livraison : 6.50 euro")
montant_total = montant + livraison
print(f"Total a payer : {montant_total} euro")

# montant = 56 
# ville = Clermond-Ferrand 
# Affichage : 
# Livraison : 6.50 euro
# Total a payer : 62.5 euro

# 4. test des cas du guide 0 
# 75 euro a Riom 
# Livraison gratuite
# Total a payer : 75.0 euro

# 40 euro a Clermont-Ferrand
# Livraison : 3 euro
# Total a payer : 43.0 euro

# 40 a Issoire 
# Livraison : 6.50 euro
# Total a payer : 46.5 euro

# Reflexion : le plus avec python 
# La delimitation des blocs 
# l'ajout du type de variable int, str, float etc. 
# l'ajout de valeur a chaque variable (=)

# --- Application 5.5 ---
 
# 1. Creation 
prix_saisi = "   "
if prix_saisi:
    print("prix renseigne")
else: 
    print("prix manquant")
champ = []
if not champ: 
    print("champ vide")
# prix renseigne
# champ vide 
# le champ est considere comme rempli 

# 2. Correction avec ajout de .strip()
prix_saisi = "   "
prix_saisi = prix_saisi.strip()
if prix_saisi:
    print("prix renseigne")
else: 
    print("prix manquant")
champ = []
if not champ: 
    print("champ vide")
# prix manquant 
# champ vide 

# Reflexion : un espace est considere comme un caractere dans python. 

# --- Activite de fin de guide ---

vente = {"id": "V053", "magasin": "Clermont", "produit": "Carottes", "quantite": "-5", "prix": "2.10"}

# 1. Verification de l'identifiant 
if vente["id"].startswith("V") and len(vente["id"]) == 4: 
    print("Yes")
else: 
    print("Non")
# Yes 

# 2. Verification de l'appartenance du magasin / apres nettoyage 
magasin = vente["magasin"].strip().capitalize()
if magasin in ["Clermont", "Riom", "Issoire"]:
    print("Yes")
else:
    print("Non")
# Yes 

# 3. Verification de la qunatite 
if vente["quantite"].strip() == "":
    print("Quantite vide")
else: 
    quantite = int(vente["quantite"])
    if quantite <= 0: 
        print("Quantite negative ou nulle")
    else: 
        print("Quantite strictement positive")
# Quantite negative ou nulle

# 4. Verification du prix 
if vente["prix"].strip() == "":
    print("Prix manquant")
else: 
    prix = float(vente["prix"].replace(",","."))
    if (0.10 <= prix <= 100): 
        print("Prix valide")
    else:
        print("Prix hors [0.10 - 100] euro")
# Prix valide 

# 5. sum up 
if not (vente["id"].startswith("V") and len(vente["id"])):
    print(f"vente {vente['id']} rejetee :identifiant invalide")
elif not (vente["magasin"].strip().capitalize() in ["Clermont", "Riom", "Issoire"]):
    print(print(f"vente {vente['id']} rejetee : magasin inconnu"))
elif vente["quantite"].strip() == "":
    print(f"vente {vente['id']} rejetee : quantite vide")
elif int(vente["quantite"])<= 0:
    print(f"vente {vente['id']} rejetee : quantite negative ou nulle")
elif vente["prix"].strip() == "":
    print(f"vente {vente['id']} rejetee : prix manquant")
elif not ( 0.01 <= float(vente["prix"].replace(",",".")) <= 100):
    print(f"vente {vente['id']} rejetee : prix hors l'intervale 0.01 - 100 euro ")
else: 
    montant = float(vente["prix"].replace(",",".")) * int(vente["quantite"])
    print(f"vente {vente['id']} valide : montant {montant:.2f} €")

# vente V053 rejetee : quantite negative ou nulle 

# test avec modification du dictionnaire : vente valide en modifiant la quantite de -5 a 5
vente = {"id": "V053", "magasin": "Clermont", "produit": "Carottes", "quantite": "5", "prix": "2.10"}
## vente V053 valide : montant 10.50 €

# test avec modification du dictionnaire : magasin inconnu  "Clermont" -> "Paris"
vente = {"id": "V053", "magasin": "Paris", "produit": "Carottes", "quantite": "5", "prix": "2.10"}
## vente V053 rejetee : magasin inconnu

# test avec modification du dictionnaire : quantite vide 
vente = {"id": "V053", "magasin": "Clermont", "produit": "Carottes", "quantite": "", "prix": "2.10"}
## vente V053 rejetee : quantite vide

# test avec modification du dictionnaire : prix "2,10"
vente = {"id": "V053", "magasin": "Clermont", "produit": "Carottes", "quantite": "5", "prix": "2,10"}
## vente V053 valide : montant 10.50 € 
### il y a le nettoyage donc le resultat reste valide. 

# test avec modification du dictionnaire : prix vide 
vente = {"id": "V053", "magasin": "Clermont", "produit": "Carottes", "quantite": "5", "prix": ""}
## vente V053 rejetee : prix manquant

# Reflexion 1: 
# nombre de cas tester : 7 
# avec un dictionnaire qui coche tout les controles je dois avoir : vente V053 valide : montant x euro. 

# Reflexion 2: cas "quantite" ="deux" 
vente = {"id": "V053", "magasin": "Clermont", "produit": "Carottes", "quantite": "deux", "prix": "2.10"}
## ValueError: invalid literal for int() with base 10: 'deux'

# Reflexion 3: la data analyste avec les metiers. 
# la data analyste permet l'analyse et l'aide a la prise de decision a partir de donnees mais c'est le corps du metier qui a le recule necessaire pour verbaliser les conditions et les regles de qualite. 




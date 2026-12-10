# Application 0.1 - Algorithme du quotidien 
## Preparer un the

1. Remplir la bouilloire d'eau
2. Repositionner la bouilloire 
3. Allumer la bouilloire
4. Prendre un verre  
5. Mettre un sachet de the dans le verre
6. Verser l'eau bouillon dans le verre
7. Attendre 3 minutes 
8. Enlever le sachet de the 
9. Boire le the

### Reflexion

1. Oui. aucune 

2. L'algorithme ne fonctionne plus.

3. Non, il ne fonctionne plus. Il faudrait ajouter une etape avant l'etape 7 pour ajouter du the. 

# Application 0.2 - Entrees, traitement, sorties
## Besoin 1 - Prix TTC

entree|traitement|sortie
|---|---|---|
Prix HT, TVA 0.055 | Calcul TVA (HT*0.055), puis calcul prix TTC (prix HT + TVA)|Le prix TTC

## Besoin 2 - Produit le plus vendu 

entree|traitement|sortie
|---|---|---|
Liste produit et quantite vendu dans le semaine de chaque produit | Sum des quantite par produit, ordonner les ventes par produit ordre decroisant puis choisir le premier produit dans la liste

## Besoin 3 - Objectif du mois 
entree|traitement|sortie
|---|---|---|
Chiffre d'affaire du mois, et objectif du mois | Verifier si le chiffre d'affaire >= objectif | oui si reponse positive sinon non

### Reflexion 
1. Pour chaque vente, il faut connaitre le nom du produit et la quntite vendue de ce produit. 
2. Problemes : doublant, erreur syntaxe, case vide 

# Application 0.3 - Ecrire vos premiers pseudo-codes
## Prix TTC 

```
DEBUT
LIRE prix_HT 
TVA <- prix_HT * 0.055 
prix_TTC <- prix_HT + TVA 
AFFICHER prix_TTC
FIN
```

## Ventes

```
DEBUT 
LIRE liste_montant 
compteur <- 0 
POUR chaque montant DANS liste_montant 
    SI montant > 20 
    ALORS compteur <- compteur + 1 
    FIN SI 
FIN POUR 
AFFICHER compteur
FIN
```

## Maximun 

```
DEBUT 
    LIRE montants
    temp_max ← 0
    POUR chaque élément DE montants FAIRE 
        SI élément > temp_max ALORS
            temp_max ← élément
        FIN SI
    FIN POUR
    montant_maximum ← temp_max
    AFFICHER montant_maximum
FIN
```

### Reflexion

1. Le maximun a ete initie a 0. 

2. Les briques utilisees pour chaque algorithme 
- Prix TTC : sequence, variable  
- Ventes : sequence, variable, repetition et condition 
- Maximum : sequence, variable, repetition et condition  

# Application 0.4 - Dessiner la livraison gratuite 
## Pseudo-code 

```
DEBUT
LIRE liste_commandes 
POUR chaque commande DANS  liste_commandes 
    montant <- montant de la commande 
    ville <- ville de la commande 
    SI montant >= 60 ALORS livraison <- 0 
    SINON SI ville = "Clermont-Ferrand" ALORS livraison <- 3
    SINON livraison <- 6.50 
    FIN SI 
    total <- montant + livraison 
    AFFICHER total 
FIN pour 
FIN
```

## Logigramme 

```mermaid 
flowchart TD
A([Debut]) --> B[/Lire liste_commandes/]
B --> C{Montant et ville de la commande}
C --> D{Montant >= 60 ?}
D -->|Oui| E[Livraison = 0]
D -->|Non| F{Ville = Clermont-Ferrand ?}
F -->|Oui| G[Livraison = 3]
F -->|Non| H[Livraison = 6.50]
E --> I{Total <- Montant + Livraison}
G --> I
H --> I
I --> J[/Afficher Total/]
J --> K([Fin])
```

### Reflexion 
1. J'ai 4 losanges dans le logigramme. Ils correspondent aux nombres de point de traitement dans mon algorithme. 

2.  Teste de l'algorithme

- 75 euro a Riom

Montant | Ville | Total
|---|---|---|
75|Riom|Total = 75 + 0 = 75  

- 40 euro a Clermont-Ferrand

Montant | Ville | Total
|---|---|---|
40|Clermont-Ferrand|Total = 40 + 3 = 43

- 40 euro a Issoire

Montant | Ville | Total
|---|---|---|
40|Issoire|Total = 40 + 6.50 = 46.50

Oui j'obtient 75, 43 et 46.50 euro. 

3. Oui, l'algorithme pourrait appliquer une livraison de 6.50 euro au lieu des 3 euro programmer pour Clermond-Ferrand. 

# Application 0.5 - Faire la trace d'un algorithme

1. Tableau 

Tour | q | compteur | somme |
|---|---|---|---|
0 |  | 0 | 0 |
1 | 5 | 1 | 5 |
2 | 0 | 1 | 5 |
3 | 12 | 2 | 17 |
4 | 3 | 3 | 20 |
5 | 0 | 3 | 20 |
6 | 7 | 4 | 27 |

2. Valeur affichee : 

Tour | q | somme/compteur 
|---|---|---|
0 |  |  |
1 | 5 | 5 |
2 | 0 | 5 |
3 | 12 | 8.50 | 
4 | 3 | 6.66 |
5 | 0 | 6.66 |
6 | 7 | 6.75 |

### Reflexion 

- L'algorithme calcule la moyenne des valeurs positives.

- La valeur de q peut influence le resultat finale. En prenant q strictement positive la valeur somme/compteur ne prend en compte que la moyenne des valeurs de q positive et ignore les valeurs nulles.   

- Si toutes les quantites valent zero, le compteur reste a zero et la division par zero genere une erreur (ZeroDivisionError).

# Validation
## Partie A - Vrai ou faux ? Justifiez en une ligne

1. Faux, un algorithme doit contenir un debut et une fin. 

2. Vrai, dans un algorithme une decision se dessine avec un rectangle. 

3. Vrai, total <- total + 1 augmente de 1 la valeur de total. La fleche donne une nouvelle valeur au total egale a sa precedente valeur acremente de 1. 

4. Faux, l'ordre des instructions est primordiale dans un algorithme. Une modification ou une erreur dans l'ordre des instruction peut induire une erreur du resultat ou bloque l'algorithme. 

## Parie B - Le magasin a-t-il atteint son objectif?

1. Le pseudo-code: 

```
DEBUT
LIRE liste_montant 
LIRE objectif 

chiffre d'affaire <- 0
nombre de vente <- 0 
Pour chaque montant DANS liste_montant
    Chiffre d'affaire <- chiffre d'affaire + montant
    nombre de vente <- nombre de vente + 1

    AFFICHER chiffre d'affaire
    AFFICHER nombre de vente 

    SI chiffre d'affaire >= objectif ALORS 
        AFFICHER "Objectif atteint" 
    SINON 
        difference <- objectif - chiffre d'affaire 
        AFFICHER "objectif non atteint, il manque" difference " euro"
    FIN SI
FIN POUR
FIN 
```

2. Le logigramme

```mermaid 
flowchart TD
A([Debut]) --> B[/Lire liste_montant et objectif/]
B --> C{chiffre d'affaire = 0 et nombre de ventes = 0}
C --> D{il reste des montant ?}
D -->|Oui| E[Ajouter le montant au chiffre d'affaire et 1 a nombre de ventes]
D -->|Non| F[Afficher chiffre d'affaire et nombre de ventes]
E --> D
F --> G{chiffre d'affaire >= objectif ?}
G -->|Oui| H[/Afficher "Objectif atteint"/]
G -->|Non| I[reste = chiffre d'affaire - objectif]
I --> J[/Afficher " objectif non atteint, il manque reste euro"/]
J --> K([Fin])
```

3. La trace 

montants | chiffre d'affaire | message affiche |
|---|---|---|
45 | 45 | objectif non atteint, il manque 255 euro |
120 | 165 | objectif non atteint, il manque 135 euro |
30 | 195 | objectif non atteint, il manque 105 euro |
80 | 275 | objectif non atteint, il manque 25 euro |

## Partie C - auto-evaluation 

Je sais | 0 a 3 |
|---|---|
identifier entrées, traitement et sorties | 2 |
écrire un pseudo-code avec une condition | 1 |
écrire un pseudo-code avec une boucle | 1 |
dessiner un logigramme | 2 |
faire la trace d'un algorithme | 3 |


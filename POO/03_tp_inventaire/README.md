# TP : Inventaire orienté objet

**Durée : 25 min**

Créez un programme d'inventaire avec des classes, rangées dans un package.

## Arborescence attendue

```
tp_inventaire/
├── main.py
└── magasin/
    ├── __init__.py
    ├── produit.py
    └── inventaire.py
```

## Étape 1 : le package

Créez le dossier `magasin/` avec un fichier `__init__.py` vide.

## Étape 2 : la classe Produit

Dans `magasin/produit.py` : la classe `Produit` avec les attributs `nom`, `prix`, `stock` et les méthodes `prix_ttc()` et `vendre(quantite)`.

## Étape 3 : la classe Inventaire

Dans `magasin/inventaire.py` : une classe `Inventaire` qui contient une liste de produits, avec les méthodes :

- `ajouter(produit)` ;
- `afficher()` ;
- `valeur_totale()`.

## Étape 4 : le programme principal

Dans `main.py` : importez vos classes depuis le package `magasin` et testez-les.

## Bonus

Un menu avec `input()` pour ajouter, vendre et afficher.

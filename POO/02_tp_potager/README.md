# TP : Le potager de Léa

**Durée : 40 min**

Un petit jeu où deux objets travaillent ensemble.

## Les règles du jeu

- Chaque jour, les plantes boivent de l'eau et grandissent de 1 cm.
- Une plante sans eau fane : on ne peut plus la sauver.
- L'arrosoir ne permet que 2 arrosages, puis il faut le remplir.
- Chaque jour, une seule action : arroser une plante **ou** remplir l'arrosoir.

**Objectif :** garder la tomate et la salade en vie pendant 7 jours.

## Deux classes

| | `Plante` | `Jardinier` |
|---|---|---|
| Ce qu'il/elle a (attributs) | `nom`, `soif`, `eau` (5 au départ), `taille` (0 au départ) | `nom`, `arrosoir` (6 au départ) |
| Ce qu'il/elle sait faire (méthodes) | `afficher()`, `est_vivante()`, `passer_journee()`, `recevoir_eau(quantite)` | `arroser(plante)`, `remplir()` |

`arroser(plante)` appelle `plante.recevoir_eau(3)`.

`eau`, `taille` et `arrosoir` ne sont pas des paramètres : on les fixe dans `__init__`.

## Étapes 1 et 2 : la classe Plante

Créez une classe `Plante` :

- `__init__(nom, soif)` : 5 d'eau et 0 cm au départ ;
- `afficher()` : le nom, l'eau et la taille ;
- `est_vivante()` : `True` s'il reste de l'eau ;
- `passer_journee()` : la plante boit sa soif, sans descendre sous 0, puis grandit de 1 cm si elle est vivante ;
- `recevoir_eau(quantite)` : seulement si elle est vivante.

Pour tester :

```python
tomate = Plante("Tomate", 2)
tomate.afficher()  # eau 5 - taille 0 cm
tomate.passer_journee()
tomate.afficher()  # eau 3 - taille 1 cm
tomate.passer_journee()
tomate.passer_journee()
tomate.afficher()  # fanée...
```

La vie d'une tomate (soif 2) qu'on n'arrose jamais :

| | Au départ | Après le jour 1 | Après le jour 2 | Après le jour 3 |
|---|---|---|---|---|
| eau | 5 | 3 | 1 | 0 : fanée |
| taille | 0 cm | 1 cm | 2 cm | 2 cm |

## Étape 3 : la classe Jardinier

Créez une classe `Jardinier` :

- `__init__(nom)` : l'arrosoir contient 6 d'eau au départ ;
- `arroser(plante)` : s'il reste au moins 3 d'eau, verse 3 d'eau sur la plante, sinon affiche un message ;
- `remplir()` : remet l'arrosoir à 6.

6 d'eau, 3 par arrosage : 2 arrosages, puis il faut remplir.

Pour tester :

```python
lea = Jardinier("Léa")
tomate = Plante("Tomate", 2)
lea.arroser(tomate)  # arrosoir : 3
lea.arroser(tomate)  # arrosoir : 0
lea.arroser(tomate)  # arrosoir vide !
lea.remplir()        # arrosoir : 6
tomate.afficher()    # eau 11 - taille 0 cm
```

> Attention : dans `arroser()`, `self` est le jardinier, pas la plante.

## Étape 4 : la semaine au potager

Le potager est une liste d'objets :

```python
potager = [Plante("Tomate", 2), Plante("Salade", 1)]
```

Chaque jour, 7 fois de suite :

1. Afficher l'arrosoir et les plantes.
2. Demander une action avec `input()` : un nom de plante, ou `R` pour remplir.
3. Chaque plante passe la journée.

Exemple d'exécution :

```
$ python main.py
--- Jour 1 --- arrosoir : 6
Tomate : eau 5 - taille 0 cm
Salade : eau 5 - taille 0 cm
Arroser quelle plante ? (ou R pour remplir) tomate
Léa arrose la plante Tomate
--- Jour 2 --- arrosoir : 3
Tomate : eau 6 - taille 1 cm
Salade : eau 4 - taille 1 cm
Arroser quelle plante ? (ou R pour remplir) R
Léa remplit son arrosoir
...
```

## Pour aller plus loin

Pour celles et ceux qui ont fini :

- **La pluie** : avec `random`, une chance sur 3 qu'il pleuve : chaque plante reçoit 2 d'eau.
- **Le score** : à la fin, affichez la taille totale des plantes encore vivantes.
- **La courgette** : ajoutez une courgette (soif 3). Peut-on encore tout sauver ?
- **Le rangement** : rangez vos classes dans un package `jardin/`, puis faites un `git push`.

### Le module random

Livré avec Python, comme `math` : il suffit de l'importer.

- `random.randint(a, b)` : un nombre entier au hasard entre `a` et `b`, `b` compris (comme lancer un dé).
- `random.choice(liste)` : un élément de la liste, tiré au hasard.

```python
import random
de = random.randint(1, 6)
print(de)        # 4
meteo = random.choice(["soleil", "pluie"])
print(meteo)     # pluie
# le résultat change à chaque lancement
```

Indice pour la pluie : `random.randint(1, 3)` tombe sur 1 une fois sur 3 en moyenne.

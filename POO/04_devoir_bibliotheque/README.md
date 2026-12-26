# Devoir de vacances : gestion d'une bibliothèque

**Durée estimée : 2 à 3 h**

Vous allez programmer la gestion d'une petite bibliothèque municipale à l'aide de trois classes : `Livre`, `Adherent` et `Bibliotheque`.

Un squelette est fourni dans `bibliotheque.py` : complétez les méthodes marquées `# TODO`.

---

## Partie 1 : la classe `Livre`

Attributs :

- `titre` (texte)
- `auteur` (texte)
- `disponible` (booléen, `True` au départ)

Méthode :

- `afficher()` : affiche le livre, avec son état

```
Le Petit Prince - Saint-Exupéry (disponible)
1984 - George Orwell (emprunté)
```

## Partie 2 : la classe `Adherent`

Attributs :

- `nom` (texte)
- `livres` (liste des livres empruntés, vide au départ)

Méthodes :

- `peut_emprunter()` : renvoie `True` si l'adhérent a **moins de 3 livres**, `False` sinon
- `afficher()` : affiche le nom et la liste des livres empruntés

```
Sarah a emprunté 2 livre(s) :
  - Le Petit Prince
  - 1984
```

## Partie 3 : la classe `Bibliotheque`

Attributs :

- `nom` (texte)
- `catalogue` (liste de `Livre`, vide au départ)
- `adherents` (liste d'`Adherent`, vide au départ)

Méthodes :

| Méthode | Rôle |
|---|---|
| `ajouter_livre(livre)` | Ajoute un livre au catalogue |
| `inscrire(adherent)` | Ajoute un adhérent |
| `afficher_catalogue()` | Affiche tous les livres du catalogue |
| `chercher(titre)` | Renvoie le `Livre` qui porte ce titre, ou `None` s'il n'existe pas |
| `emprunter(adherent, titre)` | Prête le livre à l'adhérent (voir les règles ci-dessous) |
| `rendre(adherent, titre)` | L'adhérent rend le livre, qui redevient disponible |

### Règles de `emprunter`

Avant de prêter un livre, vérifiez dans l'ordre :

1. que le livre existe dans le catalogue ; sinon, afficher `Livre introuvable : <titre>`
2. qu'il est disponible ; sinon, afficher `<titre> est déjà emprunté`
3. que l'adhérent peut emprunter ; sinon, afficher `<nom> a atteint la limite de 3 livres`

Si tout est bon : le livre devient indisponible, il est ajouté à la liste de l'adhérent, et on affiche `<nom> emprunte <titre>`.

La méthode renvoie `True` si l'emprunt a réussi et `False` sinon.

### Règles de `rendre`

- Si l'adhérent n'a pas ce livre, afficher `<nom> n'a pas emprunté <titre>` et renvoyer `False`
- Sinon, retirer le livre de sa liste, le rendre disponible, afficher `<nom> rend <titre>` et renvoyer `True`

---

## Partie 4 : le programme principal

Dans le bloc `if __name__ == "__main__":`, créez :

- une bibliothèque avec au moins 5 livres ;
- 2 adhérents ;

puis testez **tous les cas** : un emprunt réussi, un livre déjà emprunté, un livre introuvable, la limite des 3 livres, un rendu, et le rendu d'un livre qui n'a pas été emprunté.

## Résultat attendu (exemple)

```
=== Catalogue de la Médiathèque ===
Le Petit Prince - Saint-Exupéry (disponible)
1984 - George Orwell (disponible)
...
Sarah emprunte Le Petit Prince
Yacine emprunte 1984
Le Petit Prince est déjà emprunté
Livre introuvable : Harry Potter
Sarah emprunte Dune
Sarah emprunte Les Misérables
Sarah a atteint la limite de 3 livres
Sarah rend Dune
Yacine n'a pas emprunté Dune
```

---

## Bonus (au choix)

1. **Méthode `__str__`** : remplacez les méthodes `afficher()` par `__str__` pour pouvoir écrire `print(livre)`.
2. **Recherche par auteur** : ajoutez `livres_de(auteur)`, qui renvoie la liste des livres d'un auteur.
3. **Statistiques** : ajoutez `livres_disponibles()`, qui renvoie le nombre de livres disponibles.
4. **Menu interactif** : avec `input()`, proposez un menu (1. Voir le catalogue, 2. Emprunter, 3. Rendre, 4. Quitter).
5. **Sauvegarde** : avec le module `json`, enregistrez le catalogue dans un fichier `catalogue.json` et rechargez-le au démarrage.

## Ce qui sera regardé

- Le programme s'exécute sans erreur
- Chaque règle de gestion est respectée
- Le code est lisible : noms clairs, pas de copier-coller inutile
- Tous les cas sont testés dans le programme principal

Bonnes vacances ! 🎄

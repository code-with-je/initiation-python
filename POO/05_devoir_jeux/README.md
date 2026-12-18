# Devoir de vacances : deux petits jeux

**Durée estimée : 1 h 30 à 2 h**

Cet exercice révise les bases : variables, conditions, boucles, fonctions, `input()` et le module `random`.
Faites le **Juste Prix** d'abord, puis le **Pendu**.

---

## Jeu 1 : le Juste Prix (`juste_prix.py`)

L'ordinateur choisit un nombre au hasard entre 1 et 100, et le joueur doit le deviner.

### Règles

1. Tirer un nombre au hasard avec `random.randint(1, 100)`.
2. Demander un nombre au joueur.
3. Répondre `C'est plus !` ou `C'est moins !`.
4. Recommencer jusqu'à ce que le joueur trouve.
5. À la fin, afficher le nombre d'essais.

### Résultat attendu

```
J'ai choisi un nombre entre 1 et 100. À toi de jouer !
Ton nombre : 50
C'est moins !
Ton nombre : 25
C'est plus !
Ton nombre : 37
Bravo ! Tu as trouvé 37 en 3 essais.
```

### Pour aller plus loin

- **Saisie invalide** : si le joueur tape autre chose qu'un nombre, afficher `Ce n'est pas un nombre !` sans faire planter le programme (indice : `.isdigit()`, ou `try` / `except ValueError`).
- **Nombre d'essais limité** : le joueur n'a que 7 essais. S'il échoue, afficher la bonne réponse.
- **Rejouer** : à la fin, demander `Rejouer ? (o/n)`.

---

## Jeu 2 : le Pendu (`pendu.py`)

L'ordinateur choisit un mot secret, et le joueur propose des lettres une à une.

### Règles

1. Choisir un mot au hasard dans une liste avec `random.choice(mots)`.
2. Afficher le mot caché avec des tirets : `_ _ _ _ _ _`.
3. Demander une lettre au joueur :
   - si elle est dans le mot, la révéler partout où elle apparaît ;
   - sinon, le joueur perd une vie (il en a **6** au départ).
4. La partie s'arrête :
   - si le mot est entièrement trouvé : `Gagné ! Le mot était PYTHON` ;
   - ou si le joueur n'a plus de vies : `Perdu ! Le mot était PYTHON`.

### Fonctions à écrire

Découpez votre programme en fonctions :

| Fonction | Rôle | Exemple |
|---|---|---|
| `afficher_mot(mot, lettres_trouvees)` | Renvoie le mot avec des `_` pour les lettres non trouvées | `afficher_mot("python", ["p", "o"])` → `"p _ _ _ o _"` |
| `mot_trouve(mot, lettres_trouvees)` | Renvoie `True` si toutes les lettres sont trouvées | `mot_trouve("ok", ["o", "k"])` → `True` |
| `jouer()` | Contient la boucle principale du jeu | |

### Résultat attendu

```
Mot : _ _ _ _ _ _   (6 vies)
Lettre : e
Raté !
Mot : _ _ _ _ _ _   (5 vies)
Lettre : o
Bien joué !
Mot : _ _ _ _ o _   (5 vies)
...
Gagné ! Le mot était PYTHON
```

### Pour aller plus loin

- **Lettre déjà proposée** : afficher `Tu as déjà proposé cette lettre` sans retirer de vie.
- **Saisie invalide** : refuser les chiffres et les saisies de plus d'une lettre.
- **Majuscules** : accepter `E` comme `e` (indice : `.lower()`).
- **Lettres ratées** : afficher la liste des lettres déjà essayées.
- **Dessin** : afficher le pendu en ASCII art selon le nombre de vies restantes.
- **Fichier de mots** : lire la liste des mots depuis un fichier `mots.txt`.

---

## Ce qui sera regardé

- Les deux jeux fonctionnent du début à la fin
- Le code est découpé en fonctions avec des noms clairs
- Les saisies inattendues ne font pas planter le programme (si vous avez fait les bonus)

Amusez-vous bien ! 🎲

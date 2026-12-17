# Bac général Terminale — NSI (spécialité) — jour 2 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/d9837e7847bfc08c4a4de6f9e4fe0a2b055049a7#diff-94de2358869c68d5e781df9a9501616091e3628fb6798bfb8b2f64b956f95a0c) |

## Présentation du sujet

L’épreuve du 20 juin 2024 dure 3 h 30, sans calculatrice. Les trois exercices sont obligatoires et indépendants. Le premier porte sur les bases de données relationnelles, le langage SQL et le chiffrement. Le deuxième traite d’une optimisation de chargement à l’aide d’un tri, d’une stratégie gloutonne et d’une recherche récursive. Le dernier étudie un domaine skiable à l’aide de classes Python et d’un graphe pondéré représenté par des dictionnaires.

## Exercice 1 (6 points)

## Partie A — Bases de données

### Q1

#### Solution

**`Nom_artiste` ne convient pas comme clé primaire de `CD`.** Un artiste peut avoir plusieurs albums dans la collection. Les lignes de ces albums auraient alors la même valeur de `Nom_artiste`, alors qu’une clé primaire doit identifier chaque ligne de façon unique.

### Q2

#### Solution

La requête renvoie une colonne `Nom_artiste` avec deux lignes, **Nightwish** et **The Rasmus**. Ce sont les deux artistes de l’extrait dont le pays est la Finlande.

### Q3

#### Solution

La jointure associe à chaque album le style de son artiste. Le filtre retient les albums de Metallica, de Nightwish et d’Iron Maiden. En suivant l’ordre des lignes de `CD` dans l’extrait, les valeurs renvoyées dans la colonne `Annee` sont **1986, 2001 et 1986**. La valeur 1986 apparaît deux fois, car la requête conserve les deux lignes correspondantes.

### Q4

#### Solution

L’identifiant de l’album *Wishmaster* est **4**.

```sql
UPDATE CD
SET Annee = 2000
WHERE id_album = 4;
```

### Q5

#### Solution

```sql
SELECT CD.Titre_album
FROM CD
JOIN Artiste ON CD.Nom_artiste = Artiste.Nom_artiste
JOIN Rangement ON CD.id_album = Rangement.id_album
WHERE Artiste.Style = 'Metal'
  AND Rangement.Numero_etagere = 1;
```

Dans l’extrait, cette requête renvoie **zéro ligne**. Les albums rangés sur l’étagère 1 sont de style Rap et Rock.

### Q6

#### Solution

Il faut supprimer **le rangement de l’album, puis l’album, puis l’artiste**. La ligne de `Rangement` référence l’album par `id_album`. La ligne de `CD` référence l’artiste par `Nom_artiste`. Une fois l’album supprimé, aucun autre album de la collection ne référence The Rasmus.

```sql
DELETE FROM CD
WHERE id_album = 5;
```

## Partie B — Sécurisation

### Q7

#### Solution

Un algorithme de chiffrement symétrique utilise **la même clé secrète** pour chiffrer un message et pour déchiffrer le message obtenu. Les deux correspondants doivent donc disposer de cette clé.

### Q8

#### Solution

Un algorithme de chiffrement asymétrique utilise **une paire de clés liées**. La clé publique du destinataire permet de chiffrer un message qui lui est destiné. La clé privée correspondante, gardée secrète par le destinataire, permet de le déchiffrer.

### Q9

#### Solution

Le serveur **chiffre la clé de session `C` avec la clé publique de Bob** et envoie le résultat à son ordinateur. Bob déchiffre le message avec sa clé privée et retrouve `C`. Le serveur et Bob disposent alors de la même clé pour chiffrer et déchiffrer les échanges de cette connexion.

## Exercice 2 (6 points)

## Partie A — Quelques outils

### Q1

#### Solution

```python
class Marchandise:
    def __init__(self, p: int, v: int) -> None:
        assert v > 0
        self.prix = p
        self.volume = v
```

L’appel à `Marchandise` crée l’instance. La méthode `__init__` l’initialise et a pour type de retour `None`.

### Q2

#### Solution

```python
m1 = Marchandise(20, 7)
```

### Q3

#### Solution

On ajoute à la classe `Marchandise` la méthode suivante.

```python
    def ratio(self) -> float:
        return self.prix / self.volume
```

### Q4

#### Solution

```python
def prixListe(tab: list) -> int:
    total = 0
    for marchandise in tab:
        total += marchandise.prix
    return total
```

## Partie B — Première approche de rangement

### Q5

#### Solution

| Marchandises | Volume (L) | Prix (€) |
| --- | ---: | ---: |
| Aucune | 0 | 0 |
| 1 | 20 | 40 |
| 2 | 70 | 210 |
| 3 | 40 | 160 |
| 4 | 50 | 50 |
| 1 et 2 | 90 | 250 |
| 1 et 3 | 60 | 200 |
| 1 et 4 | 70 | 90 |
| 3 et 4 | 90 | 210 |

Les paires 2 et 3, puis 2 et 4, occupent respectivement 110 L et 120 L. Les trois plus petits volumes totalisent déjà 110 L, ce qui exclut tous les chargements de trois ou quatre marchandises. **Le chargement optimal réunit les marchandises 1 et 2 et rapporte 250 € pour 90 L.**

### Q6

#### Solution

**Glouton.**

### Q7

#### Solution

```python
def tri(tab: list) -> None:
    n = len(tab)
    for i in range(1, n):
        marchandise = tab[i]
        j = i - 1
        while j >= 0 and marchandise.ratio() > tab[j].ratio():
            tab[j + 1] = tab[j]
            j = j - 1
        tab[j + 1] = marchandise
```

### Q8

#### Solution

C’est un **tri par insertion**, de **coût temporel quadratique** dans le pire des cas.

### Q9

#### Solution

```python
def charge(tab: list, volume: int) -> list:
    tri(tab)
    chargement = []
    n = len(tab)
    for i in range(n):
        if tab[i].volume <= volume:
            chargement.append(tab[i])
            volume -= tab[i].volume
    return chargement
```

## Partie C — Rangement optimisé par récursivité

### Q10

#### Solution

```python
def chargeOptimale(tab: list, v_restant: int, i: int) -> list:
    if i >= len(tab):
        return []
    else:
        if tab[i].volume > v_restant:
            return chargeOptimale(tab, v_restant, i + 1)
        else:
            option1 = chargeOptimale(tab, v_restant, i + 1)
            option2 = [tab[i]] + chargeOptimale(
                tab, v_restant - tab[i].volume, i + 1
            )
            if prixListe(option1) > prixListe(option2):
                return option1
            else:
                return option2
```

À partir de l’indice `i`, tout chargement réalisable exclut ou inclut la marchandise courante. L’indice augmente à chaque appel jusqu’au cas de base. Dans chaque branche réalisable, l’appel donne le meilleur chargement pour le volume et les objets restants. La comparaison des prix conserve **le plus rentable des chargements**.

## Exercice 3 (8 points)

## Partie A — Analyse des classes Piste et Domaine

### Q1

#### Solution

| Attribut | Type pour les données de l’annexe |
| --- | --- |
| `nom` | Chaîne de caractères (`str`) |
| `denivele` | Entier (`int`) |
| `longueur` | Nombre en kilomètres, généralement flottant (`float`), entier (`int`) pour la valeur `3` de Vincendières |
| `couleur` | Chaîne de caractères (`str`) |
| `ouverte` | Booléen (`bool`) |

### Q2

#### Solution

```python
    def set_couleur(self):
        if self.denivele >= 100:
            self.couleur = "noire"
        elif self.denivele >= 70:
            self.couleur = "rouge"
        elif self.denivele >= 40:
            self.couleur = "bleue"
        else:
            self.couleur = "verte"
```

### Q3

#### Solution

**Proposition D.** `get_pistes()` renvoie `self.pistes`, une liste à laquelle `ajouter_piste` ajoute des objets `Piste`.

### Q4

#### Solution

Après l’attribution des couleurs prévue dans l’énoncé, on ferme les pistes vertes ainsi.

```python
for piste in lievre_blanc.get_pistes():
    if piste.get_couleur() == "verte":
        piste.ouverte = False
```

### Q5

#### Solution

L’ordre des paramètres suit l’exemple d’appel de l’énoncé.

```python
def pistes_de_couleur(lst, couleur):
    noms = []
    for piste in lst:
        if piste.get_couleur() == couleur:
            noms.append(piste.get_nom())
    return noms
```

### Q6

#### Solution

```python
def semi_marathon(L):
    distance = 0.0
    liste_pistes = lievre_blanc.get_pistes()
    for nom in L:
        for piste in liste_pistes:
            if piste.get_nom() == nom:
                distance = distance + piste.get_longueur()
    return round(distance, 1) > 21.1
```

Les longueurs de l’annexe sont au dixième de kilomètre. On arrondit la somme à cette précision avant le test **strictement supérieur à 21,1 km**. Avec `'Château enneigé'`, comme dans l’annexe, le premier entraînement totalise **25,5 km** et renvoie `True`. L’exemple d’appel avec `'Chateau enneigé'` omet cette piste et renvoie `False`. Le second entraînement totalise **15,3 km** et renvoie `False`.

## Partie B — Recherche par force brute

### Q7

#### Solution

```python
print(domaine["E"]["F"])
```

L’instruction affiche **10.1**, en kilomètres.

### Q8

#### Solution

Les clés du dictionnaire `G[s]` sont les voisins de `s`.

```python
def voisins(G, s):
    return list(G[s].keys())
```

### Q9

#### Solution

```python
def longueur_chemin(G, chemin):
    precedent = chemin[0]
    longueur = 0
    for i in range(1, len(chemin)):
        longueur = longueur + G[precedent][chemin[i]]
        precedent = chemin[i]
    return longueur
```

Le chemin `['B', 'E', 'F', 'H']` emprunte des arêtes de 1,8 km, 10,1 km et 3,4 km, pour un total de **15,3 km**.

### Q10

#### Solution

`parcours` est **récursive** car elle s’appelle elle-même à la ligne 7. Chaque appel explore les prolongements du chemin vers des sommets encore absents de celui-ci. Le chemin s’allonge d’un sommet à chaque appel et, quand aucun voisin ne peut être ajouté, la fonction revient à l’appel précédent.

### Q11

#### Solution

Pour que chaque appel explore seulement le graphe fourni, on crée dans `parcours` une liste de résultats propre à cet appel initial. La ligne de récursion transmet cette même liste pendant toute l’exploration.

```python
def parcours(G, depart, chemin=None, lst_chemins=None):
    if not chemin:
        chemin = [depart]
    if lst_chemins is None:
        lst_chemins = []
    for sommet in voisins(G, depart):
        if sommet not in chemin:
            nouveau_chemin = chemin + [sommet]
            lst_chemins.append(nouveau_chemin)
            parcours(G, sommet, nouveau_chemin, lst_chemins)
    return lst_chemins
```

On filtre les chemins par leurs extrémités et on garde chaque chemin une seule fois. Si les deux extrémités coïncident, le chemin réduit à un sommet est de longueur nulle.

```python
def parcours_dep_arr(G, depart, arrivee):
    if depart == arrivee:
        return [[depart]]
    liste = parcours(G, depart)
    chemins = []
    for chemin in liste:
        if chemin[0] == depart and chemin[-1] == arrivee:
            if chemin not in chemins:
                chemins.append(chemin)
    return chemins
```

### Q12

#### Solution

```python
def plus_court(G, depart, arrivee):
    liste_chemins = parcours_dep_arr(G, depart, arrivee)
    if not liste_chemins:
        return []
    chemin_plus_court = liste_chemins[0]
    minimum = longueur_chemin(G, chemin_plus_court)
    for chemin in liste_chemins:
        longueur = longueur_chemin(G, chemin)
        if longueur < minimum:
            minimum = longueur
            chemin_plus_court = chemin
    return chemin_plus_court
```

Pour le domaine de l’énoncé, l’énumération donne **D → C → B → F → G → A**. Sa longueur `d` s’obtient en additionnant les poids des cinq arêtes, en kilomètres.

$$d = 2{,}5 + 3{,}0 + 4{,}6 + 2{,}6 + 7{,}5$$

$$\boxed{d = 20{,}2\ \text{km}}$$

### Q13

#### Solution

La vitesse du pisteur peut varier selon la pente, le sens du trajet et l’état de la neige. Un itinéraire de moindre distance peut donc demander plus de temps. Un meilleur critère est **la durée totale estimée**. On attribue à chaque piste praticable un temps de parcours dans le sens emprunté, puis on minimise la somme de ces temps.

## Bilan

Les clés étrangères déterminent l’ordre des suppressions et la clé privée de Bob lui permet de retrouver la clé de session. Dans le problème de chargement, la recherche récursive atteint 250 €, contre 200 € avec le choix glouton. Pour le pisteur, le parcours de distance minimale mesure 20,2 km. Le parcours le plus rapide dépend des durées sur les pistes.

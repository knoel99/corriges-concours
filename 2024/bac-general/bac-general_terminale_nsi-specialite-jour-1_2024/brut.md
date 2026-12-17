# Bac général Terminale — NSI (spécialité) — jour 1 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3aa69f386e9fa2068ccf8acf9a48fb5e0554c9ff#diff-a5846d05865a2c2ea4820f008455eeba642ca30714ec13c0f2fefd03b49bd831) |

## Présentation du sujet

L’épreuve dure 3 h 30 sans calculatrice. Les trois exercices indépendants sont obligatoires.

- L’exercice 1 (6 points) utilise un graphe orienté pondéré et des objets Python pour calculer la popularité de sites Web.
- L’exercice 2 (6 points) porte sur le routage RIP et OSPF, le modèle relationnel et les requêtes SQL.
- L’exercice 3 (8 points) met en œuvre des classes Python et des arbres binaires de recherche pour classer des équipes de chiens de traîneau.

## Exercice 1 (6 points)

### Q1

#### Solution

La liste `s2.predecesseurs` est vide. **Aucun site ne contient de lien vers `site2`.**

### Q2

#### Solution

On relève les arcs qui aboutissent à `s4` et `s5` dans les listes de successeurs de la page 3.

```python
s4.predecesseurs = [(s1, 1), (s2, 2)]
s5.predecesseurs = [(s1, 3), (s3, 3), (s4, 6)]
```

### Q3

#### Solution

`s2.successeurs[1]` désigne le deuxième couple, `(s3, 5)`. Son élément d’indice `1` vaut **`5`**, le nombre de liens de `site2` vers `site3`.

### Q4

#### Solution

`site2` fournit quatre liens vers `site1` et `site4` en fournit deux. La popularité de `site1` vaut **6**.

### Q5

#### Solution

La méthode additionne les poids des arcs entrants et mémorise la somme dans l’objet.

```python
def calculPopularite(self):
    total = 0
    for _, nombre_liens in self.predecesseurs:
        total += nombre_liens
    self.popularite = total
    return self.popularite
```

### Q6

#### Solution

`append` ajoute en fin de liste et `pop(0)` retire en tête. Le premier élément ajouté est donc le premier retiré. **`listeS` représente une file FIFO.**

### Q7

#### Solution

C’est un **parcours en largeur**. La file permet de traiter les sommets dans leur ordre de découverte, par distance croissante en nombre d’arcs depuis le départ.

### Q8

#### Solution

Avec les couleurs initiales, `s1` est traité en premier. Il fait enfiler `s3`, `s4` et `s5` dans cet ordre. Leurs successeurs sont déjà marqués lors de leur traitement. L’appel renvoie **`[s1, s3, s4, s5]`**.

### Q9

#### Solution

Dans le bloc `if`, on met à jour la valeur maximale et le site qui l’atteint.

```python
maxPopularite = site.popularite
siteLePlusPopulaire = site
```

### Q10

#### Solution

Avec les couleurs initiales, le parcours traite les sites `s1`, `s3`, `s4`, `s5` dans cet ordre. Leurs popularités respectives sont 6, 12, 3 et 12 d’après les listes de la page 3. La comparaison stricte `>` conserve `s3` à égalité. L’expression renvoie **`'site3'`**.

### Q11

#### Solution

**Le code tel quel ne convient pas à la recherche d’un maximum sur un grand ensemble de sites.** Le parcours traite seulement les sites accessibles depuis le sommet de départ. Par exemple, `s2` est absent du parcours de Q8. En outre, `pop(0)` décale les éléments restants de la liste, ce qui peut entraîner un coût quadratique pour les retraits si la file devient longue.

Si l’on dispose de la liste de tous les sites et de leurs prédécesseurs, on peut calculer la popularité et tenir à jour le maximum en parcourant directement cette liste.

## Exercice 2 (6 points)

### Partie A

### Q1

#### Solution

Un SGBD relationnel **permet d’interroger les données**, par exemple de retrouver les réservations d’un client. Il **contrôle l’intégrité référentielle**, par exemple l’existence du client associé à une réservation.

### Q2

#### Solution

D’après le schéma du réseau en page 7, le bureau 1 est relié à `B` et le prestataire à `A`. `B` et `A` ne sont pas voisins. Leur seul voisin commun est `E`.

**Route RIP** · bureau 1 → `B` → `E` → `A` → prestataire. Elle utilise deux liaisons entre routeurs, le minimum possible.

### Q3

#### Solution

En additionnant les coûts des liaisons à partir de `C`, on obtient les coûts minimaux suivants.

| Routeur | C | I | B | G | H | E | F | D | A |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Coût minimal | 0 | 0,1 | 0,11 | 1,1 | 1,1 | 1,11 | 1,2 | 1,3 | 2,3 |

`G` et `H` permettent tous deux d’atteindre `F` avec un coût de 1,2 depuis `C`. Les deux routes sont donc les suivantes.

- **Bureau 2 → `C` → `I` → `G` → `F` → `D` → `A` → prestataire.**
- **Bureau 2 → `C` → `I` → `H` → `F` → `D` → `A` → prestataire.**

Elles ont chacune le même **coût minimal de 2,3**.

$$
0{,}1 + 1 + 0{,}1 + 0{,}1 + 1 = 2{,}3
$$

### Partie B

### Q4

#### Solution

**`id_client` identifie chaque client de manière unique.** C’est un attribut obligatoire dont deux lignes ne peuvent partager la valeur. Des clients différents peuvent avoir le même nom.

### Q5

#### Solution

Une clé étrangère est un attribut ou un ensemble d’attributs qui référence une clé primaire. Chaque valeur renseignée doit correspondre à une valeur de la clé référencée. Le schéma de la page 6 donne les références suivantes.

| Clé étrangère | Clé primaire référencée |
| --- | --- |
| `reservations.id_client` | `clients.id_client` |
| `reservations.nom_croisiere` | `croisieres.nom` |
| `croisieres.escale_1` | `villes.nom` |
| `croisieres.escale_2` | `villes.nom` |
| `croisieres.escale_3` | `villes.nom` |
| `croisieres.escale_4` | `villes.nom` |

### Q6

#### Solution

**Chaque escale doit désigner une ville déjà enregistrée dans `villes`.** La requête emploie `Puerto sebo` à la place de `Puerto saibo`. Il faut enregistrer les nouvelles villes qui manquent dans `villes`, avec leurs coordonnées, puis insérer la croisière avec les noms exacts.

```sql
INSERT INTO croisieres (nom, escale_1, escale_2, escale_3, escale_4)
VALUES ('Croisière Puerto', 'Puerto saibo', 'Puerto kifecho',
        'Puerto kifebo', 'Puerto repo');
```

### Partie C

### Q7

#### Solution

La première requête cherche **l’identifiant du client** dont le nom est `Barc`, le prénom `Jean`, la date de naissance `1972/06/29` et le pays `Allemagne`. D’après le schéma, la colonne à sélectionner est `id_client`. La colonne `id` écrite dans la requête est absente de `clients`.

La seconde renvoie **les identifiants des réservations** associées au client d’identifiant `1243`, que le gestionnaire suppose être celui de Jean Barc.

### Q8

#### Solution

La jointure associe chaque réservation à son client. Les quatre critères portent sur ce client.

```sql
SELECT r.id_reservation
FROM reservations AS r
JOIN clients AS c ON r.id_client = c.id_client
WHERE c.nom = 'Barc'
  AND c.prenom = 'Jean'
  AND c.date_naissance = '1972/06/29'
  AND c.pays = 'Allemagne';
```

### Q9

#### Solution

Une fois la Croisière Puerto créée, on modifie la référence à la croisière pour la réservation 20456. La colonne `nom_croisiere` doit pouvoir stocker ce nom textuel. Le schéma de la page 6 indique pourtant `INT` pour `reservations.nom_croisiere`. En typage strict, il faut déclarer cette colonne en `TEXT`, comme `croisieres.nom`, pour les requêtes de Q9 et Q10.

```sql
UPDATE reservations
SET nom_croisiere = 'Croisière Puerto'
WHERE id_reservation = 20456;
```

### Q10

#### Solution

On joint les clients à leurs réservations et on retient celles qui portent l’un des deux noms de croisière.

```sql
SELECT c.nom, c.prenom, c.date_naissance
FROM clients AS c
JOIN reservations AS r ON c.id_client = r.id_client
WHERE r.nom_croisiere = 'Croisière Piano'
   OR r.nom_croisiere = 'Croisière Puerto';
```

Le résultat contient une ligne par réservation correspondante.

## Exercice 3 (8 points)

### Partie A — La classe Chien

### Q1

#### Solution

```python
chien40 = Chien(40, 'Duke', 'wheel dog', 10)
```

### Q2

#### Solution

```python
def changer_role(self, nouveau_role):
    self.role = nouveau_role
```

### Q3

#### Solution

```python
chien40.changer_role('leader')
```

### Partie B — La classe Equipe

### Q4

#### Solution

On repère le chien par son identifiant et on le retire à l’indice trouvé.

```python
def retirer_chien(self, numero):
    for indice in range(len(self.liste_chiens)):
        if self.liste_chiens[indice].id_chien == numero:
            self.liste_chiens.pop(indice)
            return
```

### Q5

#### Solution

```python
eq11.retirer_chien(46)
```

### Q6

#### Solution

La fonction lit 4 heures et 36 minutes. Elle convertit les minutes en fraction d’heure.

$$
4 + \frac{36}{60} = 4{,}6
$$

L’appel renvoie le flottant **`4.6`**, en heures.

### Q7

#### Solution

```python
def temps_course(equipe):
    cumul = 0.0
    for temps in equipe.liste_temps:
        cumul += convert(temps)
    return cumul
```

### Partie C — Classement à l’issue d’une étape

### Q8

#### Solution

On insère les équipes dans l’ordre indiqué, en allant à gauche lorsque le temps de l’équipe à insérer est inférieur à celui du nœud courant et à droite sinon. `G` et `D` repèrent les fils gauche et droit.

```text
eq1 (4h36)
├── G eq2 (3h57)
│   ├── G eq3 (3h09)
│   │   └── D eq6 (3h26)
│   │       └── D eq10 (3h44)
│   └── D eq9 (4h31)
│       └── G eq11 (4h26)
└── D eq4 (5h49)
    ├── G eq5 (4h45)
    │   └── D eq7 (4h51)
    └── D eq8 (5h52)
```

### Q9

#### Solution

Le **parcours infixe** visite le sous-arbre gauche, puis le nœud courant, puis le sous-arbre droit. Il donne ici l’ordre suivant.

```text
eq3, eq6, eq10, eq2, eq11, eq9, eq1, eq5, eq7, eq4, eq8
```

### Q10

#### Solution

**`inserer` s’appelle elle-même sur le fils gauche ou droit approprié.** Chaque appel descend d’un niveau. Lorsque le fils voulu est absent, la fonction y crée le nœud et s’arrête.

### Q11

#### Solution

```python
def inserer(arb, eq):
    """Insère une équipe dans un ABR non vide."""
    if convert(eq.temps_etape) < convert(arb.racine.temps_etape):
        if arb.gauche is None:
            arb.gauche = Noeud(eq)
        else:
            inserer(arb.gauche, eq)
    else:
        if arb.droit is None:
            arb.droit = Noeud(eq)
        else:
            inserer(arb.droit, eq)
```

### Q12

#### Solution

Le temps minimal se trouve au nœud le plus à gauche. On renvoie le nom de l’équipe stockée dans ce nœud.

```python
def est_gagnante(arbre):
    if arbre.gauche is None:
        return arbre.racine.nom_equipe
    else:
        return est_gagnante(arbre.gauche)
```

### Partie D — Classement général

### Q13

#### Solution

Dans l’arbre de la page 14, `eq2` a pour seul fils `eq3`. On relie `eq3` à gauche de `eq1`. `eq5` possède deux fils. Le minimum de son sous-arbre droit est `eq9`, fils gauche de `eq6`. On place `eq9` à la position de `eq5` et on retire la feuille `eq9` de son emplacement initial.

```text
eq1
├── G eq3
│   ├── G eq11
│   └── D eq4
└── D eq9
    ├── G eq8
    │   └── G eq10
    └── D eq6
        └── D eq7
```

### Q14

#### Solution

On compare l’objet recherché à celui stocké dans le nœud courant et, au besoin, on poursuit dans les sous-arbres. Un arbre vide ne contient aucune équipe.

```python
def rechercher(arbre, equipe):
    if arbre is None:
        return False
    if arbre.racine is equipe:
        return True
    return rechercher(arbre.gauche, equipe) or rechercher(arbre.droit, equipe)
```

Dans `a_final`, **la recherche de `eq1` renvoie `True`** dès la racine et **celle de `eq2` renvoie `False`** après examen de l’arbre.

## Bilan

Dans le graphe Web, la popularité est la somme des poids entrants et la file détermine l’ordre du parcours en largeur. En routage, RIP compte les sauts et OSPF additionne leurs coûts. Les clés étrangères déterminent les références à vérifier et les colonnes sur lesquelles joindre les relations. Dans l’ABR, le parcours infixe restitue l’ordre croissant des temps et le minimum du sous-arbre droit fournit le successeur d’un nœud à deux fils.

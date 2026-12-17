# Bac général Terminale — NSI (spécialité) — jour 2 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/fae5d4e0eda7094b521d37a3eb6a58a14f4d5ae2#diff-3f99e1b45e46b2d73b959ece780ed79a1a56a96ee82bed51c88e62366ceb8ce5) |

## Présentation du sujet

Cette épreuve de spécialité du jeudi 12 mai 2022 dure **3 h 30**, sans calculatrice. Le candidat traite **trois exercices au choix parmi cinq**, chacun sur 4 points. Les cinq sont corrigés ici. Le PDF du sujet fournit les figures et la fraction du coût OSPF que l’extraction texte a perdues.

1. **Arbres binaires de recherche.** Lire un arbre, insérer une valeur et réduire le nombre d’appels d’une fonction récursive.
2. **Piles.** Suivre une règle de parité à la main, puis la programmer à l’aide de l’interface abstraite d’une pile.
3. **Réseaux.** Lire un préfixe IPv4, énumérer des routes et appliquer deux critères de routage.
4. **Bases de données.** Lire des résultats, écrire des requêtes SQL et mettre à jour deux tables liées par une clé étrangère.
5. **Labyrinthe.** Manipuler des objets représentant les cellules et dérouler des découpages récursifs sur une grille.

On peut consacrer dix minutes au choix des exercices, environ une heure à chacun des trois retenus et vingt minutes à la relecture. La lecture des arbres, le calcul en `/24`, les requêtes sur une seule table et les constructeurs Python offrent des points de départ directs. Prévoir un brouillon pour les routes pondérées et le dessin du labyrinthe permet de contrôler les branches et les ouvertures une à une.

## Exercice 1 — Arbres binaires de recherche

La taille compte tous les nœuds. Pour la hauteur, le sujet compte les nœuds d’un plus long chemin de la racine à une feuille, racine comprise. Dans un arbre binaire de recherche sans doublon, toutes les valeurs du sous-arbre gauche sont inférieures à la racine et toutes celles du sous-arbre droit lui sont supérieures. La propriété s’applique à chaque nœud.

### Q1

> [!INDICATION]
> Pour a et b, compte les nœuds du dessin, puis repère un chemin qui descend le plus bas. Relis la convention de hauteur.

> [!INDICATION]
> Pour c et d, repère le fils droit de la racine. Pour vérifier l’ordre, considère les descendants de chaque côté du nœud courant.

> [!INDICATION]
> Pour e, compare la valeur à insérer à chaque nœud rencontré et poursuis jusqu’au premier sous-arbre vide.

#### Solution

**a.** Il y a un nœud au premier niveau, deux au deuxième, quatre au troisième et un au dernier. La taille vaut **8**.

**b.** Le chemin 15 → 21 → 18 → 20 atteint le dernier niveau. Ses quatre nœuds donnent la **hauteur 4**.

**c.** On part du fils droit de 15, qui est 21, et on conserve tous ses descendants.

```text
     21
    /  \
   18   27
     \
      20
```

**d.** Il suffit de vérifier la propriété d’ordre aux quatre nœuds qui ont des descendants.

| Nœud | Valeurs à gauche, inférieures au nœud | Valeurs à droite, supérieures au nœud |
| --- | --- | --- |
| 15 | 11, 13, 14 | 18, 20, 21, 27 |
| 13 | 11 | 14 |
| 21 | 18, 20 | 27 |
| 18 | — | 20 |

Chaque feuille vérifie la propriété avec ses deux sous-arbres vides. **C’est bien un arbre binaire de recherche.**

**e.** 17 est plus grand que 15, puis plus petit que 21 et que 18. La place à gauche de 18 est libre. En y insérant 17, on respecte la contrainte imposée par chacun des trois ancêtres.

```text
        15
       /  \
     13    21
    / \    / \
   11 14  18 27
          / \
         17 20
```

> [!METHODE]
> Pour contrôler l’ordre d’un arbre, lis récursivement le sous-arbre gauche, la racine, puis le sous-arbre droit. Avec des valeurs distinctes, ce parcours infixe doit donner une liste strictement croissante. Une vérification limitée aux fils immédiats peut laisser passer un descendant mal placé.

### Q2

> [!INDICATION]
> Repère d’abord le deuxième argument du constructeur de l’arbre entier. Traduis ensuite chacun des deux autres arguments en un sous-arbre.

> [!INDICATION]
> Pour la ligne 7, prends la branche de droite pour modèle et déplace l’appel récursif vers le côté qui doit recevoir la valeur.

#### Solution

**a.** Le deuxième argument du constructeur de l’arbre entier vaut 15 dans **(C)**. Les deux autres arguments construisent les feuilles 13 à gauche et 21 à droite. Un appel de la forme `Noeud(None, valeur, None)` crée une feuille.

**b.** Si `v < abr.valeur`, l’appel récursif fournit le nouveau sous-arbre gauche. Le constructeur reprend la valeur de la racine et l’ancien sous-arbre droit.

```python
return Noeud(ins(v, abr.gauche), abr.valeur, abr.droit)
```

La ligne 3 crée la feuille à l’arrivée sur `None`. La ligne 9 traite les doublons.

### Q3

> [!INDICATION]
> Dans le code donné, détermine combien d’appels déclenche chaque nœud visité. Pense aussi aux appels qui entrent dans le cas de base.

> [!INDICATION]
> Pour choisir les sous-arbres à visiter, compare la racine au seuil et demande-toi où peuvent se trouver les valeurs qui atteignent ce seuil, y compris à l’égalité.

#### Solution

**a.** Dans les deux branches du test sur la valeur, le code appelle la fonction sur les deux fils. Les huit nœuds engendrent donc 16 appels récursifs. L’appel initial s’ajoute au total, ce qui donne **17 appels**. Il y a huit appels sur un nœud et neuf appels sur un sous-arbre vide. La valeur du seuil modifie les additions, tandis que la visite de l’arbre reste la même dans le code initial.

**b.** Si la racine est strictement inférieure à `v`, son sous-arbre gauche est entièrement sous le seuil. Si elle lui est égale, le sous-arbre gauche est encore entièrement sous le seuil, mais la racine compte. Enfin, si la racine est supérieure à `v`, on compte la racine et on poursuit le comptage à gauche et à droite.

```python
def nb_sup(v, abr):
    if abr is None:
        return 0
    if abr.valeur < v:
        return nb_sup(v, abr.droit)
    if abr.valeur == v:
        return 1 + nb_sup(v, abr.droit)
    return 1 + nb_sup(v, abr.gauche) + nb_sup(v, abr.droit)
```

Sur la figure 1 avec le seuil 16, on écarte le sous-arbre de racine 13 dès le premier appel. Il reste **10 appels** en comptant l’appel initial et les sous-arbres vides visités. Le résultat du comptage est **4** (18, 20, 21 et 27).

## Exercice 2 — Piles et jeu de la poussette

Une pile suit la règle du dernier entré, premier sorti. `depiler` retire son sommet et `sommet` lit ce dernier en le laissant dans la pile. Le reste modulo 2 distingue les entiers pairs et impairs. La règle du jeu compare les deux extrémités du triplet.

### Q1

> [!INDICATION]
> Écris chaque pile du sommet vers le bas. Souligne les trois éléments examinés et compare seulement la parité du premier et du troisième.

> [!INDICATION]
> Après l’examen d’un triplet, avance au sommet du triplet suivant. Repère la fin du parcours avant de repartir du haut.

#### Solution

**a.** La pile de départ est `[4, 9, 8, 7, 4, 2]`, sommet à gauche. Après la suppression de 9, on continue au 8, qui ouvre le triplet `(8, 7, 4)`. Il reste ensuite deux éléments à examiner. Le parcours suivant repart du sommet et examine `(4, 8, 4)`.

| Parcours | Triplet réduit | Pile après suppression de l’élément central |
| --- | --- | --- |
| 1 | `(4, 9, 8)` | `[4, 8, 7, 4, 2]` |
| 1 | `(8, 7, 4)` | `[4, 8, 4, 2]` |
| 2 | `(4, 8, 4)` | `[4, 4, 2]` |
| 3 | `(4, 4, 2)` | `[4, 2]` |

Les deux éléments de **`[4, 2]`** terminent la partie.

**b.** Le tableau donne l’état de chaque pile au départ, puis à la fin des parcours qui la modifient.

| Pile | Départ | Après le parcours 1 | Après le parcours 2 | Après le parcours 3 |
| --- | --- | --- | --- | --- |
| A | `[5, 4, 5, 4, 2, 1]` | `[5, 5, 4, 2, 1]` | — | — |
| B | `[4, 5, 4, 9, 2, 0]` | `[4, 4, 2, 0]` | `[4, 2, 0]` | `[4, 0]` |
| C | `[3, 4, 8, 7, 6, 1]` | `[3, 4, 8, 6, 1]` | `[3, 4, 6, 1]` | — |

Dans les états finaux de A et C, les extrémités de chaque triplet consécutif ont des parités différentes. Elles restent donc bloquées à cinq et quatre éléments. **B est l’unique pile gagnante**, puisqu’elle aboutit à deux éléments.

### Q2

> [!INDICATION]
> Après les deux dépilements, repère la valeur déjà en place. Déduis l’ordre dans lequel les deux valeurs retirées peuvent être réempilées.

#### Solution

Après deux dépilements, `sommet(p)` lit `c` en le laissant en place. On réempile `b` quand les deux restes modulo 2 diffèrent. On réempile ensuite `a` dans tous les cas pour lui rendre sa position au sommet.

```python
def reduire_triplet_au_sommet(p):
    a = depiler(p)
    b = depiler(p)
    c = sommet(p)
    if a % 2 != c % 2:
        empiler(p, b)
    empiler(p, a)
```

L’appel suppose qu’il y a au moins trois éléments dans la pile à modifier.

### Q3

> [!INDICATION]
> Relie la condition de la première boucle au nombre de valeurs nécessaires pour une tentative. Observe ensuite dans quel ordre les sommets traités arrivent dans la pile auxiliaire.

#### Solution

**a.** La taille minimale est **3**. À partir de cette taille, on peut tester un triplet. Sa réduction dépend ensuite de la parité des extrémités.

**b.** Chaque tentative laisse au sommet le premier élément du triplet. On le déplace vers `q` pour mettre au sommet de `p` le prochain élément à examiner.

```python
def parcourir_pile_en_reduisant(p):
    q = creer_pile_vide()
    while taille(p) >= 3:
        reduire_triplet_au_sommet(p)
        e = depiler(p)
        empiler(q, e)
    while not est_vide(q):
        e = depiler(q)
        empiler(p, e)
    return p
```

Si `p` contient moins de trois éléments au départ, `q` reste vide et la fonction renvoie `p` inchangée. Sinon, quand la première boucle s’arrête, `p` contient le suffixe qui reste à la base. Le sommet de `q` est le dernier élément déplacé, juste au-dessus de ce suffixe. On reconstitue la pile en remettant d’abord cet élément, puis tous ceux qui le précédaient.

> [!METHODE]
> Le transfert d’une pile vers une autre inverse l’ordre des éléments transférés. Le transfert de retour rétablit leur ordre initial.

### Q4

> [!INDICATION]
> Cherche une grandeur qui varie à chaque suppression et réfléchis au moment où il faut en garder une copie.

#### Solution

On mémorise la taille avant l’appel à `parcourir_pile_en_reduisant`. Chaque suppression retire exactement un élément, donc l’égalité des tailles signifie que le parcours entier a laissé la pile telle quelle. Dans ce cas, aucun triplet ne peut être réduit.

```python
def jouer(p):
    taille_initiale = taille(p)
    q = parcourir_pile_en_reduisant(p)
    if taille(q) == taille_initiale:
        return p
    else:
        return jouer(q)
```

Lorsque la taille diminue, on repart du sommet de la pile réduite. La taille est un entier positif ou nul qui décroît strictement à chaque appel récursif. Cela garantit l’arrêt.

> [!PIEGE]
> À la sortie du parcours, `p` et `q` désignent la même pile modifiée. Pour mesurer la diminution, compare la nouvelle taille au nombre mémorisé avant l’appel.

## Exercice 3 — Réseaux et protocoles de routage

Un préfixe IPv4 donne le nombre de bits de réseau. Pour raisonner sur le routage, on représente les routeurs par des sommets et leurs liaisons par des arêtes. Dans cet exercice, RIP minimise le nombre de liaisons parcourues et OSPF minimise la somme des coûts imposés par l’énoncé.

### Q1

> [!INDICATION]
> Convertis la longueur du préfixe en octets. Regarde quels bits peuvent varier tout en gardant la machine sur le même réseau.

> [!INDICATION]
> Compte toutes les valeurs possibles de la partie machine, puis retire les valeurs réservées.

#### Solution

**a.** Les 24 bits de réseau occupent les trois premiers octets. Le dernier octet contient les huit bits de machine. L’adresse obtenue en mettant ces huit bits à zéro est **`192.168.1.0/24`**.

**b.** Les huit bits à 1 donnent la valeur 255 pour le dernier octet. L’adresse de diffusion est **`192.168.1.255`**.

**c.** Il y a $2^8$ combinaisons possibles. Une adresse représente le réseau et une autre sert à la diffusion. Cela donne **254 adresses machine**.

$$
2^8-2=254
$$

**d.** Les adresses utilisables vont de `192.168.1.1` à `192.168.1.254`. On peut proposer **`192.168.1.4/24`** si elle est libre. Les postes du schéma sur ce réseau portent les adresses `192.168.1.1` et `192.168.1.3`.

### Q2

> [!INDICATION]
> Repère les routeurs reliés aux deux réseaux locaux. Depuis le premier, essaie chaque voisin en gardant la liste des routeurs déjà franchis.

> [!INDICATION]
> Pour b, examine ce que devient la communication lorsqu’une liaison est coupée sur le chemin utilisé.

#### Solution

**a.** Le réseau de `192.168.1.1` donne accès à A, celui de `192.168.4.2` est relié à D. Le premier saut depuis A peut viser B, C ou E. Depuis B, on doit ensuite aller vers C. Une arrivée en D termine le trajet.

| Premier saut depuis A | Routes jusqu’à D |
| --- | --- |
| Vers B | A → B → C → E → D et A → B → C → F → D |
| Vers C | A → C → E → D et A → C → F → D |
| Vers E | A → E → D et A → E → C → F → D |

On a **six routes**. Dans la dernière branche, si l’on va de E à C, les choix vers A et E sont exclus car ils répéteraient un routeur. Aller à B créerait une impasse pour la même raison. Il reste le passage par F pour joindre D.

**b.** Une **route de repli** permet de joindre la destination en cas de panne sur le trajet courant. Si E–D devient indisponible, on peut joindre D par F.

### Q3

> [!INDICATION]
> Une liaison directe donne un trajet RIP de coût minimal en nombre de sauts. Pour lire une route dans les tables, garde la destination fixe et change de table à chaque saut.

> [!INDICATION]
> Pour c et d, efface les deux liaisons dans le dessin. Cherche, pour chaque destination, le premier saut d’un trajet minimal et vérifie s’il y a des égalités.

#### Solution

**a.** Les voisins directs de A sont B, C et E. À une destination voisine correspond son propre nom comme prochain saut. Les deux autres entrées sont données dans l’énoncé.

| Destination | Passe par |
| --- | --- |
| B | B |
| C | C |
| D | E |
| E | E |
| F | C |

**b.** Dans la ligne D de la table de B, on lit C. Dans la ligne D de la table de C, on lit E. Enfin, la table de E indique D pour cette même destination. Le parcours donné par les tables est **B → C → E → D**, soit trois sauts.

**c.** Après les coupures B–C et A–E, B a pour seul voisin A. Depuis A, on atteint D, E et F via C. Pour aller de C à D, on retient **E** comme dans la table initiale. F donnerait également deux sauts.

| Destination | Routeur A | Routeur B | Routeur C |
| --- | --- | --- | --- |
| A | — | A | A |
| B | B | — | A |
| C | C | A | — |
| D | C | A | E |
| E | C | A | E |
| F | C | A | F |

**d.** En suivant les entrées pour D, on obtient **B → A → C → E → D**, soit quatre sauts. En retenant F dans l’entrée de C vers D, on obtient **B → A → C → F → D**, également en quatre sauts. Les deux premiers sauts sont imposés par les coupures. Au-delà de C, les deux trajets sont minimaux.

> [!METHODE]
> Pour reconstruire une table RIP, pars des voisins directs et examine les destinations à deux sauts, puis à trois sauts. Retiens comme prochain saut le premier voisin sur un trajet de longueur minimale. Si plusieurs voisins donnent cette longueur, indique le choix utilisé pour suivre la table.

### Q4

> [!INDICATION]
> Reprends le graphe initial. Dans la formule du sujet, remplace le débit par la puissance de 10 correspondant au type de liaison.

> [!INDICATION]
> Note le coût sur chaque arête entre routeurs. Identifie le routeur de départ à partir du réseau de la nouvelle adresse source.

> [!INDICATION]
> Pour vérifier la liste des trajets, classe-les par premier saut. Arrête chaque branche à l’arrivée et additionne les poids des arêtes franchies.

#### Solution

**a.** Le PDF donne le numérateur $10^8$. Avec $d$ exprimé en bit/s, le coût est sans unité.

$$
c(d)=\frac{10^8}{d}
$$

| Liaison | Débit (bit/s) | Application numérique | Coût |
| --- | --- | --- | --- |
| Ethernet | $10^7$ | $10^8/10^7$ | **10** |
| Fast-Ethernet | $10^8$ | $10^8/10^8$ | **1** |
| Fibre | $10^9$ | $10^8/10^9$ | **0,1** |

La liaison la plus rapide est donc celle qui contribue le moins au coût total.

**b.** Les huit liaisons entre routeurs de la figure 1 donnent ce graphe.

```text
             A -------- 1 -------- E
           /   \                 /   \
         1      0,1           0,1      0,1
       /            \       /              \
      B ----- 10 ----- C                     D
                         \                 /
                           1            0,1
                             \        /
                                  F
```

On peut contrôler le report des coûts en regroupant les arêtes de même type.

| Type de liaison | Arêtes du graphe | Coût par arête |
| --- | --- | ---: |
| Ethernet | B–C | 10 |
| Fast-Ethernet | A–B, A–E, C–F | 1 |
| Fibre | A–C, C–E, D–E, D–F | 0,1 |

**c.** On entre dans le graphe par B depuis `192.168.2.0/24` et on en sort en D vers `192.168.4.0/24`. On obtient quatre routes par le voisin A de B et trois par son voisin C.

| Route | Somme des coûts | Coût total |
| --- | --- | --- |
| B → A → C → E → D | 1 + 0,1 + 0,1 + 0,1 | **1,3** |
| B → A → C → F → D | 1 + 0,1 + 1 + 0,1 | 2,2 |
| B → A → E → D | 1 + 1 + 0,1 | 2,1 |
| B → A → E → C → F → D | 1 + 1 + 0,1 + 1 + 0,1 | 3,2 |
| B → C → A → E → D | 10 + 0,1 + 1 + 0,1 | 11,2 |
| B → C → E → D | 10 + 0,1 + 0,1 | 10,2 |
| B → C → F → D | 10 + 1 + 0,1 | 11,1 |

**d.** Le minimum vaut **1,3**, réalisé uniquement par **B → A → C → E → D**. Ce trajet a quatre sauts. Le trajet en trois sauts B → A → E → D coûte 2,1, car il emprunte deux liaisons Fast-Ethernet.

> [!PIEGE]
> Pour OSPF, additionne les coûts des arêtes après conversion des débits. Une route avec plus de sauts peut avoir une somme plus faible.

## Exercice 4 — Bases de données relationnelles et SQL

`SELECT` choisit les colonnes du résultat, `WHERE` sélectionne les lignes et `ORDER BY` les trie. Une clé primaire identifie une ligne de manière unique. Une clé étrangère associe une ligne à une autre ligne identifiée par sa clé.

### Q1

> [!INDICATION]
> Pour lire un résultat, commence par sélectionner les lignes, projette les colonnes demandées, puis applique le tri éventuel.

> [!INDICATION]
> Pour écrire les requêtes, repère la table qui contient la colonne à afficher. Distingue le filtre sur une valeur, le comptage des lignes et le tri sur une colonne.

#### Solution

**a.** Les lignes de `morceaux` portant `id_interprete = 4` sont celles des morceaux 4 et 6. `SELECT titre` donne une seule colonne. Sans `ORDER BY`, les deux lignes peuvent être renvoyées dans l’un ou l’autre ordre.

| titre |
| --- |
| Hey Jude |
| I Want To hold Your Hand |

**b.** `nom` et `pays` figurent dans `interpretes`. On rend le filtre sur le pays explicite avec une chaîne entre apostrophes.

```sql
SELECT nom
FROM interpretes
WHERE pays = 'Angleterre';
```

On obtient **John Lennon** et **The Beatles**.

**c.** On affiche les colonnes `titre` et `annee` et on classe les lignes par année croissante. Les valeurs sont celles de la table initiale.

| titre | annee |
| --- | ---: |
| I Want To hold Your Hand | 1963 |
| Like a Rolling Stone | 1965 |
| Respect | 1967 |
| Hey Jude | 1968 |
| Imagine | 1970 |
| Smells Like Teen Spirit | 1991 |

**d.** Chaque ligne correspond à un morceau. `COUNT(*)` renvoie le nombre de lignes, soit **6** dans la table initiale.

```sql
SELECT COUNT(*)
FROM morceaux;
```

**e.** Le tri par défaut de `ORDER BY titre` est croissant.

```sql
SELECT titre
FROM morceaux
ORDER BY titre;
```

### Q2

> [!INDICATION]
> Pour chaque identifiant, repère ce qu’il identifie et dans quelle table la valeur doit être unique.

#### Solution

**a.** **`morceaux.id_interprete`** est une clé étrangère qui pointe vers `interpretes.id_interprete`. Sa valeur désigne l’interprète du morceau. Plusieurs morceaux peuvent avoir le même interprète, comme les deux titres de la Q1a.

**b.** Les attributs des relations et les contraintes sont les suivants.

| Relation et attributs | Clé primaire | Clé étrangère |
| --- | --- | --- |
| `interpretes(id_interprete, nom, pays)` | `id_interprete` | — |
| `morceaux(id_morceau, titre, annee, id_interprete)` | `id_morceau` | `id_interprete` → `interpretes.id_interprete` |

**c.** La requête tente de créer un nouvel interprète avec l’identifiant `1`, déjà associé à Bob Dylan. Deux lignes de `interpretes` porteraient alors la même clé primaire. **La contrainte d’unicité est violée.**

### Q3

> [!INDICATION]
> Pour la modification, repère la clé du morceau sur la ligne concernée. Pour les ajouts, commence par la ligne à laquelle l’autre doit faire référence.

#### Solution

**a.** La condition sur la clé primaire limite la modification à « Imagine », dont l’identifiant est 3. `SET` fixe la nouvelle année.

```sql
UPDATE morceaux
SET annee = 1971
WHERE id_morceau = 3;
```

**b.** L’interprète est ajouté avec la clé primaire 6 et le pays indiqué.

```sql
INSERT INTO interpretes (id_interprete, nom, pays)
VALUES (6, 'The Who', 'Angleterre');
```

**c.** On utilise 7 pour la clé du morceau et 6 pour la référence à l’interprète. Après l’insertion précédente, la ligne référencée existe.

```sql
INSERT INTO morceaux (id_morceau, titre, annee, id_interprete)
VALUES (7, 'My Generation', 1965, 6);
```

> [!PIEGE]
> Avant de lancer un `UPDATE`, relis la condition `WHERE`. C’est elle qui limite les lignes modifiées. Pour un `INSERT` qui contient une clé étrangère, vérifie que la valeur référencée existe au moment de l’insertion.

### Q4

> [!INDICATION]
> Repère la table qui contient le titre et celle qui contient le pays. Cherche la paire de colonnes qui permet de faire correspondre leurs lignes.

#### Solution

`JOIN ... ON` associe chaque ligne de `morceaux` à la ligne de `interpretes` qui porte le même identifiant d’interprète. La condition `WHERE` retient le pays recherché et `SELECT` projette le titre.

```sql
SELECT morceaux.titre
FROM morceaux
JOIN interpretes ON morceaux.id_interprete = interpretes.id_interprete
WHERE interpretes.pays = 'États-Unis';
```

Les interprètes retenus sont Bob Dylan, Aretha Franklin et Nirvana. Leurs titres sont **Like a Rolling Stone**, **Respect** et **Smells Like Teen Spirit**.

## Exercice 5 — Labyrinthe et méthode diviser pour régner

On accède à une cellule par `grille[ligne][colonne]`. Les indices de ligne augmentent vers le sud et ceux de colonne vers l’est. Chaque cellule mémorise ses propres murs. Un passage entre deux voisines exige donc de désactiver les deux murs qui se font face.

### Q1

> [!INDICATION]
> Associe chaque argument du constructeur à une direction et relis la convention pour un mur absent.

#### Solution

Le constructeur reçoit Nord, Est, Sud puis Ouest. On met donc `False` en deuxième position et `True` ailleurs.

```python
cellule = Cellule(True, False, True, True)
```

### Q2

> [!INDICATION]
> Dans le tableau à deux dimensions, associe la hauteur au nombre de listes et la longueur au nombre de cellules de chacune.

> [!INDICATION]
> Choisis à quel endroit créer la liste de la ligne courante et où appeler le constructeur de chaque cellule.

#### Solution

On crée une liste vide à chaque tour de la boucle extérieure. Pour chacune des `longueur` colonnes, on crée une nouvelle instance de `Cellule` avec ses quatre murs. Une fois remplie, la ligne est ajoutée à la grille.

```python
def construire_grille(self, hauteur, longueur):
    grille = []
    for i in range(hauteur):
        ligne = []
        for j in range(longueur):
            cellule = Cellule(True, True, True, True)
            ligne.append(cellule)
        grille.append(ligne)
    return grille
```

> [!PIEGE]
> Crée une instance distincte dans chaque case. Répéter une référence à la même instance ferait apparaître toute suppression de mur dans plusieurs cases à la fois.

### Q3

> [!INDICATION]
> Dessine une cellule au-dessus de l’autre et nomme les deux murs qui se font face le long de leur côté commun.

#### Solution

`cellule2` se trouve au-dessus de `cellule1`. Son mur Sud est donc celui qui touche le mur Nord de `cellule1`. Quand la ligne 18 désactive le mur Nord de la première cellule, la ligne 19 désactive le mur Sud de la seconde.

```python
cellule2.murs['S'] = False
```

### Q4

> [!INDICATION]
> Pour deux cellules voisines sur une ligne, trouve quelle coordonnée reste identique et compare les deux autres.

#### Solution

Pour placer `cellule2` à l’ouest immédiat de `cellule1`, les indices de ligne doivent être égaux et la colonne de `cellule1` doit dépasser celle de `cellule2` de 1. On ouvre alors le mur Ouest de la première et le mur Est de la seconde. Les lignes 21 à 23 correspondent au `elif` et aux deux affectations qui suivent.

```python
def creer_passage(self, c1_lig, c1_col, c2_lig, c2_col):
    cellule1 = self.grille[c1_lig][c1_col]
    cellule2 = self.grille[c2_lig][c2_col]
    if c1_lig - c2_lig == 1 and c1_col == c2_col:
        cellule1.murs['N'] = False
        cellule2.murs['S'] = False
    elif c1_lig == c2_lig and c1_col - c2_col == 1:
        cellule1.murs['O'] = False
        cellule2.murs['E'] = False
```

### Q5

> [!INDICATION]
> Écris les indices de la première et de la dernière cellule dans une bande. Pense à la borne exclue de `range` quand tu parcours les paires voisines.

> [!INDICATION]
> Vérifie que le deuxième couple de coordonnées de chaque appel place un voisin dans l’une des directions traitées par `creer_passage`.

#### Solution

Sur une bande horizontale, `k` va de `colonne` à `colonne + long - 2` inclus. Pour utiliser le cas ouest écrit en Q4, on doit passer la cellule de colonne `k` en deuxième position. **Cela inverse les deux cellules de l’appel donné à la ligne 27.**

Sur une bande verticale, les indices dépendent de `ligne` et de `haut`. La cellule de ligne `k` est au nord de celle de ligne `k + 1` et doit figurer en deuxième position.

```python
if haut == 1:
    for k in range(colonne, colonne + long - 1):
        self.creer_passage(ligne, k + 1, ligne, k)
elif long == 1:
    for k in range(ligne, ligne + haut - 1):
        self.creer_passage(k + 1, colonne, k, colonne)
```

Pour une seule cellule, la première boucle a un intervalle vide. C’est cohérent avec l’absence de mur intérieur dans cette grille.

### Q6

> [!INDICATION]
> Pour chaque sous-grille, note sa position, sa hauteur et sa longueur. Applique de nouveau la règle de coupe à chacune des deux moitiés.

> [!INDICATION]
> À chaque séparation, choisis l’ouverture à partir du bord nord ou ouest de la sous-grille en cours. Termine en traitant les bandes du cas de base.

#### Solution

On numérote les lignes et les colonnes à partir de 0. La grille est d’abord séparée verticalement en deux carrés. Chaque carré est coupé horizontalement puisque sa hauteur et sa longueur sont égales. Les dimensions des sous-grilles obtenues suivent l’ordre ci-dessous.

| Dimensions avant l’opération | Murs séparant les sous-grilles | Ouvertures |
| --- | --- | --- |
| $4\times 8$ | Entre les colonnes 3 et 4 | Ligne 0 |
| $4\times 4$ | Entre les lignes 1 et 2 | Colonnes 0 et 4, une par carré |
| $2\times 4$ | Entre les colonnes 1 et 2, ou 5 et 6 | Lignes 0 et 2, une par rectangle |
| $2\times 2$ | Entre les lignes 0 et 1, ou 2 et 3 | Colonnes 0, 2, 4 et 6, une par carré |
| $1\times 2$ | Mur intérieur de la bande | Dans chacune des bandes |

Voici le labyrinthe. Dans le bloc, une barre représente un mur et un espace entre cellules représente un passage.

```text
+---+---+---+---+---+---+---+---+
|                               |
+   +---+   +---+   +---+   +---+
|       |       |       |       |
+   +---+---+---+   +---+---+---+
|               |               |
+   +---+   +---+   +---+   +---+
|       |       |       |       |
+---+---+---+---+---+---+---+---+
```

Pour contrôler le dessin, on doit pouvoir passer d’une sous-grille à l’autre par l’unique ouverture de leur séparation. On compte une ouverture pour la première coupe, deux pour les suivantes, puis quatre, puis huit, et enfin seize dans les bandes. Les 32 cellules sont reliées par **31 passages**.

## Bilan

- **Arbres.** Compter les appels sur le cas de base et sur les nœuds. Exploiter la propriété d’ordre pour décider quelles branches explorer dans une recherche ou un comptage au seuil.
- **Piles.** Retracer une exécution en suivant le sommet et les éléments déplacés. Repérer les modifications en place et enregistrer une grandeur avant le traitement lorsqu’elle sert à détecter l’arrêt.
- **Routage.** Séparer les bits réseau et machine à partir du préfixe. Dans un graphe, énumérer les chemins sans répétition et choisir le critère de comparaison imposé par le protocole.
- **SQL.** Relire les clés du schéma avant d’écrire une jointure, un filtre de mise à jour ou des insertions dépendantes. Vérifier l’ordre demandé et les colonnes du résultat.
- **Labyrinthe.** Vérifier l’indexation d’une sous-grille située hors de l’origine et inclure chaque paire de voisines une fois. À chaque coupe, localiser l’unique ouverture avant de poursuivre sur les deux moitiés.

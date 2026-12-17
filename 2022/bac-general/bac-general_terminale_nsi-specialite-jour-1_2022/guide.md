# Bac général Terminale — NSI (spécialité) — jour 1 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/46834a24539fb3545f074f29e44c5e1c1503072d#diff-3eaef2bb48f102414716f0439cf0f9a2cf76b8ebfca202e488a38f046badacc0) |

## Présentation du sujet

L’épreuve 22-NSIJ1ME1 du 11 mai 2022 dure 3 h 30, sans calculatrice. Le candidat traite trois des cinq exercices au choix, chacun noté sur 4 points. Ce corrigé reprend les cinq exercices pour permettre de travailler chaque thème.

| Exercice | Notions mobilisées | Travail demandé |
| --- | --- | --- |
| 1 | Files, piles, chaînes et boucles | Suivre un compteur et vérifier des ouvertures imbriquées. |
| 2 | Modèle relationnel et SQL | Choisir les clés et écrire des sélections, des insertions et des jointures. |
| 3 | Octets, IPv4, RIP et OSPF | Convertir des valeurs et reconstruire ou exploiter un graphe de routage. |
| 4 | Arbres binaires, parcours et récursivité | Lire les niveaux d’un arbre et décomposer le calcul d’une somme. |
| 5 | Classes, attributs et méthodes | Modifier l’état d’un objet et lire la portée des instructions dans une méthode. |

Les premières questions de chaque exercice se prêtent à une réponse rapide. La table OSPF de l’exercice 3 demande une trace plus longue, et les compléments de code des exercices 1 et 5 exigent une indentation précise. Pour choisir les exercices, repérer aussi les dernières questions de chacun. Sur les 210 minutes disponibles, on peut consacrer 10 minutes à ce choix, environ une heure à chaque exercice et 20 minutes à la relecture. Pour chaque question, chercher d’abord seul, puis ouvrir une indication et réessayer avant de lire la solution.

## Exercice 1 — Structures de données

La première partie suit l’écart entre ouvertures et fermetures. La seconde ajoute des noms de balises et demande de retrouver l’ouverture à laquelle chaque fermeture correspond.

### Partie A — Expression correctement parenthésée

### Q1

> [!INDICATION]
> Donne deux noms fictifs aux premiers éléments ajoutés, puis demande-toi lequel ressort le premier.

#### Solution

C’est **une file**. Dans une file, le principe FIFO signifie que le premier entré est le premier sorti. Les éléments sont donc lus dans l’ordre où ils ont été enregistrés. Dans une pile, le principe LIFO ferait sortir l’élément ajouté le plus récemment.

### Q2

> [!INDICATION]
> Écris une colonne par caractère et pars de zéro. Applique la règle donnée à chaque colonne, même après la première erreur.

#### Solution

À partir de 0, une ouverture ajoute 1 et une fermeture retranche 1. Les colonnes ci-dessous donnent l’état du compteur après la lecture de chaque parenthèse.

| Expression | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| B `((()()` | 1 | 2 | 3 | 2 | 3 | 2 |
| C `(()))(` | 1 | 2 | 1 | 0 | −1 | 0 |

Dans B, deux ouvertures restent en attente à la fin. Dans C, la cinquième parenthèse ferme alors que les deux ouvertures précédentes ont déjà été refermées.

> [!PIEGE]
> Une valeur finale nulle indique que les deux types de parenthèses sont présents en même nombre. Il faut aussi vérifier chaque préfixe, c’est-à-dire la portion déjà lue, pour contrôler l’ordre des ouvertures et des fermetures.

### Q3

> [!INDICATION]
> Sers-toi d’une expression qui ferme trop tôt pour choisir la comparaison de la ligne 13, puis d’une expression qui s’arrête avec une ouverture en attente pour choisir celle de la ligne 16.

#### Solution

```python
            if controleur < 0:  # Ligne 13
    if controleur == 0:        # Ligne 16
```

Le premier test est dans le bloc exécuté après la lecture d’une fermeture. Si le compteur devient négatif, cette fermeture est sans ouverture correspondante et la fonction renvoie immédiatement `False`. Le second test, après la boucle, vérifie qu’aucune ouverture ne reste en attente. Avec une chaîne vide, la boucle est sautée et le compteur reste à zéro.

### Partie B — Texte correctement balisé

**Rappel de cours.** Une pile permet de retrouver la dernière ouverture encore en attente. Dans un balisage imbriqué, cette ouverture est celle qu’il faut refermer en premier.

### Q4

> [!INDICATION]
> Pour a, note l’état de la pile avant de lire la première balise, puis après chaque opération. Pour b, explique ce que représenterait une balise encore présente après le parcours.

#### Solution

**a.** On empile les deux balises ouvrantes. La fermeture `</em>` correspond au sommet `<em>` et le retire. La fermeture `</p>` retire de même `<p>`.

| Balise lue | Action | Pile du bas vers le sommet |
| --- | --- | --- |
| Aucune | Initialiser | `[]` |
| `<p>` | Empiler | `["<p>"]` |
| `<em>` | Empiler | `["<p>", "<em>"]` |
| `</em>` | Dépiler et vérifier le nom | `["<p>"]` |
| `</p>` | Dépiler et vérifier le nom | `[]` |

**b.** Une fois le parcours terminé sans arrêt, le balisage est correct si et seulement si **la pile est vide**. Les ouvertures encore présentes sont exactement celles auxquelles aucune fermeture n’a été associée.

### Q5

> [!INDICATION]
> Compte d’abord les paires. Cherche ensuite un ordre de lecture qui retarde le premier dépilement le plus longtemps possible.

#### Solution

Les 12 balises d’une expression correctement balisée forment six paires, donc seules six balises peuvent être empilées au cours de l’analyse. Pour atteindre le maximum, on lit les six ouvertures avant de rencontrer les fermetures, puis on les ferme dans l’ordre inverse. La pile contient alors **6 éléments** juste avant la première fermeture.

> [!METHODE]
> La profondeur de la pile mesure le nombre d’ouvertures lues qui restent à fermer. Sa valeur maximale mesure le niveau d’imbrication maximal.

## Exercice 2 — Bases de données

**Rappel de cours.** Une clé primaire identifie une ligne de sa table. Une clé étrangère permet de retrouver une ligne référencée dans une autre table. Ici, les colonnes de `emploi` indiquent quel individu a participé à quelle réalisation.

### Q1

> [!INDICATION]
> Lis les colonnes après `SELECT`, puis la condition après `WHERE`. Pour b, repère dans le schéma le nom de la clé primaire de la table qui possède l’année.

#### Solution

**a.** `WHERE` sélectionne les lignes dont le nom est Crog, et `SELECT` garde trois colonnes dans l’ordre demandé. L’extrait donne la ligne suivante.

| nom | prenom | naissance |
| --- | --- | --- |
| Crog | Daniel | 07-07-1968 |

**b.** La relation `realisation` contient le titre, la clé primaire `id_rea` et l’année de sortie. Le seuil « strictement supérieure » se traduit par `>`.

```sql
SELECT titre, id_rea
FROM realisation
WHERE annee > 2020;
```

Dans l’extrait, seul **Mourir pour attendre**, d’identifiant 950, franchit ce seuil.

### Q2

> [!INDICATION]
> Pour chaque requête, demande-toi si le nombre de lignes doit changer. Puis repère la colonne qui porte la contrainte d’unicité.

#### Solution

**a.** **La requête 1** met à jour la table `individu` avec `UPDATE`. La clause `WHERE` cible la ligne de Daniel Crog et `SET` fixe la nouvelle valeur de `naissance`. La requête 2 demande d’insérer une ligne avec la clé primaire 688. Comme une ligne possède déjà cette clé, le système de gestion rejette l’insertion.

**b.** **Oui**, deux lignes peuvent avoir les mêmes valeurs de `nom`, `prenom` et `naissance`. La contrainte d’unicité donnée dans le schéma porte sur `id_ind`. Des identifiants distincts permettent donc d’enregistrer les deux individus.

### Q3

> [!INDICATION]
> Suis l’ordre des colonnes de `emploi`. Pour chaque emplacement libre, cherche la valeur dans la table que la clé étrangère référence.

#### Solution

**a.** L’ordre du schéma est `id_emp`, `description`, `id_ind`, `id_rea`. On conserve 688, l’identifiant de Daniel Crog, dans les deux lignes. L’identifiant de film passe de 105 pour Casino Impérial à 325 pour Ciel tombant.

```sql
INSERT INTO emploi
VALUES (5400, 'Acteur(James Bond)', 688, 105);

INSERT INTO emploi
VALUES (5401, 'Acteur(James Bond)', 688, 325);
```

**b.** On crée **d’abord le film Docteur Yes dans `realisation`**, avec un nouvel `id_rea`. On utilise ensuite cette valeur dans la ligne d’`emploi`. L’identifiant de Daniel Crog existe déjà dans `individu`. Cet ordre assure que les deux références du nouvel emploi sont valides.

> [!METHODE]
> Pour compléter une insertion par des identifiants, associer chaque valeur à la table où elle sert de clé primaire. Les nombres peuvent coïncider entre tables, comme 105 pour un individu et 105 pour une réalisation.

### Q4

> [!INDICATION]
> Pour chaque colonne à afficher ou à tester, identifie sa table. Déduis ensuite les jointures nécessaires à partir des clés de `emploi`.

#### Solution

**a.** Une ligne d’`emploi` est reliée à l’acteur par `id_ind` et au film par `id_rea`. La condition porte sur la description de cette ligne. On affiche le nom, le titre et l’année, dans cet ordre.

```sql
SELECT individu.nom, realisation.titre, realisation.annee
FROM emploi
JOIN individu ON emploi.id_ind = individu.id_ind
JOIN realisation ON emploi.id_rea = realisation.id_rea
WHERE emploi.description = 'Acteur(James Bond)';
```

**b.** On utilise `individu` pour vérifier le prénom et le nom, et `emploi` pour afficher la description de chaque emploi correspondant. Ces deux tables contiennent toutes les colonnes nécessaires.

```sql
SELECT emploi.description
FROM emploi
JOIN individu ON emploi.id_ind = individu.id_ind
WHERE individu.prenom = 'Denis' AND individu.nom = 'Johnson';
```

> [!PIEGE]
> Ici, chaque jointure doit relier une clé étrangère de la table `emploi` à la clé primaire correspondante. Le nom complet de la colonne, comme `emploi.id_ind`, permet de vérifier sa provenance quand plusieurs tables utilisent le même nom.

## Exercice 3 — Représentations binaires et protocoles de routage

**Rappel de cours.** Un octet a huit bits. Le poids de chacun est une puissance de deux, de 128 à gauche à 1 à droite. Dans les graphes de routage, un trajet RIP se mesure en sauts. En OSPF, chaque liaison a un coût et le coût du trajet est la somme des coûts traversés.

### Q1

> [!INDICATION]
> Pour a, écris les poids au-dessus des huit bits de chaque groupe. Pour b, compte les choix par bit sur la seule partie variable.

#### Solution

**a.** On convertit les quatre octets séparément en ne gardant que les poids des bits actifs.

| Octet binaire | Somme des poids | Valeur décimale |
| --- | --- | ---: |
| `11000000` | 128 + 64 | 192 |
| `10101000` | 128 + 32 + 8 | 168 |
| `10000000` | 128 | 128 |
| `10000011` | 128 + 2 + 1 | 131 |

On rassemble les valeurs avec des points pour obtenir **192.168.128.131**.

**b.** Chaque bit du dernier octet a deux valeurs possibles, indépendamment des autres bits. Les trois premiers octets sont fixés. Il y a donc **256 adresses de la forme donnée**, de `192.168.128.0` à `192.168.128.255`.

$$
2^{8} = 256
$$

Pour le sous-réseau `192.168.128.0/24`, les deux extrémités correspondent respectivement à l’adresse de réseau et à l’adresse de diffusion. Il y a **254 adresses attribuables aux hôtes** dans ce cas.

### Q2

> [!INDICATION]
> Dans une table RIP, quelle valeur correspond au franchissement d’une seule liaison ? Applique ce critère à la table de A, puis aux autres tables.

#### Solution

**a.** B, C et D ont chacun la métrique 1 depuis A. Les voisins directs de A sont donc **B, C et D**.

**b.** Dans la table de D, A, B, C et E sont à un saut. En réunissant les liaisons et en traçant chaque paire une seule fois, on obtient **A–B, A–C, A–D, B–D, C–D et D–E**.

```text
    B
   / \
  A---D---E
   \ /
    C
```

Par exemple, B et C sont à deux sauts l’un de l’autre, par A ou par D. Cette lecture permet de contrôler le schéma avec les tables.

### Q3

> [!INDICATION]
> Convertis le débit en bps avant de l’introduire dans la formule. Dans la colonne où le débit manque, isole d’abord cette inconnue à partir de la métrique donnée.

#### Solution

On note $m$ la métrique et $d$ la valeur numérique du débit en bps.

$$
m = \frac{10^8}{d}
$$

Pour 500 kbps, on multiplie 500 par $10^3$ pour exprimer le débit en bps.

$$
\frac{10^8}{500 \times 10^3} = 200
$$

Quand la métrique est donnée, la formule fournit le débit par division.

$$
d = \frac{10^8}{m}
$$

Pour une métrique de 10, le débit est $10^7$ bps.

$$
10^7\,\mathrm{bps} = 10\,\mathrm{Mbps}
$$

| Débit | 100 kbps | 500 kbps | **10 Mbps** | 100 Mbps |
| --- | ---: | ---: | ---: | ---: |
| Métrique associée | 1 000 | **200** | 10 | 1 |

> [!METHODE]
> La métrique est inversement proportionnelle au débit. Passer de 100 à 500 kbps revient à multiplier le débit par cinq et donc à diviser le coût de la liaison par cinq.

### Q4

> [!INDICATION]
> Pour a et b, pars de F avec un coût nul. À chaque étape, fixe le plus petit coût provisoire et regarde quelles routes peuvent être améliorées en passant par ce routeur.

> [!INDICATION]
> Pour c, examine les liaisons qui permettent d’entrer dans F. Après la panne que tu envisages, compare le coût des arrivées concurrentes depuis le même point de départ.

#### Solution

**a.** OSPF retient **F → H → J → K → I**, de coût **13**. Le calcul des chemins de coût minimal fixe d’abord H à 5, puis J à 6 et K à 8. On compare ensuite les quatre possibilités du dernier saut vers I.

| Dernière liaison | Coût minimal jusqu’au départ de la liaison | Coût de la liaison | Total |
| --- | ---: | ---: | ---: |
| F–I | 0 | 20 | 20 |
| H–I | 5 | 10 | 15 |
| J–I | 6 | 10 | 16 |
| K–I | 8 | 5 | **13** |

**b.** On applique la méthode de Dijkstra. Les coûts étant positifs, le plus petit coût provisoire peut être fixé à chaque étape. Pour chaque voisin du routeur fixé, on compare le coût déjà connu avec celui d’un trajet passant par ce routeur.

| Routeur fixé | Coût définitif | Nouveaux coûts provisoires utiles |
| --- | ---: | --- |
| F | 0 | G à 10, H à 5, I à 20 |
| H | 5 | J à 6, I à 15 |
| J | 6 | G à 8, K à 8, L à 11 |
| K | 8 | I à 13 |
| G | 8 | Aucun changement |
| L | 11 | Aucun changement |
| I | 13 | Aucun changement |

La table du routeur F est donc la suivante.

| Destination | Métrique |
| --- | ---: |
| F | 0 |
| G | 8 |
| H | 5 |
| I | **13** |
| J | **6** |
| K | **8** |
| L | **11** |

**c.** **La panne de la liaison F–H** suffit. Les arrivées encore possibles dans F se font par G ou I. Depuis I, on peut atteindre F par I → K → J → G → F avec le coût suivant.

$$
5 + 2 + 2 + 10 = 19
$$

La liaison I–F coûte 20. Pour n’importe quel réseau d’origine, un trajet qui entrerait dans F par I peut être amélioré en remplaçant son dernier saut par le détour de coût 19. Si ce remplacement crée une boucle, la supprimer diminue encore le coût. Après recalcul OSPF, tout chemin optimal vers F passe donc par G.

> [!PIEGE]
> En OSPF, une liaison directe peut coûter plus cher qu’un détour. La liaison F–G coûte 10 et le trajet F → H → J → G coûte 8, ce qui explique la valeur déjà inscrite pour G dans le tableau.

## Exercice 4 — Arbres binaires, diviser pour régner et récursivité

Un arbre binaire se lit à partir de sa racine. Chaque nœud peut avoir un fils gauche et un fils droit, et un nœud sans fils est une feuille. Un parcours énumère les valeurs selon une règle d’ordre. Un calcul récursif peut exploiter directement la décomposition en sous-arbres.

### Partie A — Parcours d’un arbre

### Q1

> [!INDICATION]
> Relève les valeurs niveau par niveau pour inclure chaque nœud exactement une fois.

#### Solution

Les valeurs se lisent sur le dessin de l’énoncé dans cette disposition.

```text
       3
     /   \
    6     2
   / \   / \
  7   4 9   1
```

Le premier niveau donne 3, le suivant donne 6 et 2, et le dernier regroupe les quatre feuilles. La somme des sept valeurs est **32**.

$$
3 + 6 + 2 + 7 + 4 + 9 + 1 = 32
$$

### Q2

> [!INDICATION]
> Distingue les flèches qui désignent un seul sommet des deux cadres qui englobent plusieurs sommets.

#### Solution

| Nom | Lettre | Élément désigné |
| --- | --- | --- |
| Racine | **A** | Le nœud 3, point de départ de l’arbre. |
| Feuille | **C** | Le nœud 7, sans fils. |
| Nœud | **B** | Le nœud interne 6, parent de 7 et 4. |
| SAG | **D** | Le sous-arbre de racine 6 avec les nœuds 7 et 4. |
| SAD | **E** | Le sous-arbre de racine 2 avec les nœuds 9 et 1. |

Les racines et les feuilles sont aussi des nœuds au sens général. Parmi les cinq repères à employer une fois chacun, « nœud » désigne ici le nœud interne 6.

### Q3

> [!INDICATION]
> Regroupe les valeurs à la même profondeur, puis lis chaque groupe de gauche à droite.

#### Solution

Le parcours en largeur d’abord lit la racine 3, puis tout le niveau suivant, composé de 6 et 2. Les feuilles viennent ensuite dans l’ordre 7, 4, 9, 1. Cela donne **la proposition C**, `3 - 6 - 2 - 7 - 4 - 9 - 1`.

> [!PIEGE]
> Après 6, il faut finir le niveau en visitant 2 avant de descendre vers les enfants de 6.

### Q4

> [!INDICATION]
> Choisis une valeur initiale qui laisse la somme inchangée lorsque tu ajoutes le premier terme. Parcours ensuite directement les éléments.

#### Solution

```python
def somme(liste):
    total = 0
    for nombre in liste:
        total += nombre
    return total
```

Après chaque tour de boucle, `total` contient la somme des valeurs déjà visitées. À la fin, il contient la somme de toute la liste. Une liste vide donne 0 car la boucle ne s’exécute pas.

### Q5

> [!INDICATION]
> Après avoir défilé le premier fils de la racine, repère où ses enfants se placent par rapport à son frère.

#### Solution

La fonction effectue un **parcours en largeur d’abord**. Dans l’arbre donné, les deux sous-arbres de la racine entrent dans la file. Quand on traite le premier des deux, ses propres sous-arbres rejoignent la fin de la file. Le deuxième sous-arbre issu de la racine passe donc avant eux. Le même principe se répète à chaque niveau. Si l’enfilage se fait dans l’ordre gauche puis droite, on retrouve l’ordre de la Q3.

### Partie B — Méthode « diviser pour régner »

### Q6

> [!INDICATION]
> Parmi les propositions, cherche celle qui porte sur la décomposition du problème à résoudre.

#### Solution

**Proposition D.** On divise le problème en deux sous-problèmes plus petits et indépendants, on les résout, puis on combine les résultats. Sur un arbre, on peut traiter le sous-arbre gauche et le sous-arbre droit indépendamment et réunir ensuite leurs résultats à la racine.

### Q7

> [!INDICATION]
> Isole la racine. Répartis les autres nœuds selon le premier côté emprunté depuis la racine.

#### Solution

Soient $T$ un arbre non vide, $r$ la valeur de sa racine et $S$ la somme des valeurs d’un arbre. À part la racine, chaque nœud appartient à exactement un des deux sous-arbres, ce qui donne

$$
\boxed{S(T) = r + S(\mathrm{SAG}) + S(\mathrm{SAD})}
$$

Dans le dessin, les sommes du sous-arbre gauche et du sous-arbre droit valent respectivement 17 et 12. La racine de valeur 3 complète le total.

$$
3 + 17 + 12 = 32
$$

### Q8

> [!INDICATION]
> Avant de lire une racine, traite le cas où l’arbre n’a aucun nœud. Dans l’autre cas, applique la relation précédente aux deux résultats récursifs.

#### Solution

```python
def calcul_somme(arbre):
    if est_vide(arbre):
        return 0
    somme_gauche = calcul_somme(arbre_gauche(arbre))
    somme_droite = calcul_somme(arbre_droit(arbre))
    return valeur_racine(arbre) + somme_gauche + somme_droite
```

Le test initial renvoie la somme de l’arbre vide et protège l’accès à la racine. Pour une feuille, les deux appels sur ses sous-arbres vides donnent 0. Sur un arbre plus grand, les appels résolvent le même problème sur des arbres strictement plus petits. L’addition combine exactement les trois contributions de la Q7.

## Exercice 5 — Programmation orientée objet

**Rappel de cours.** Dans une méthode Python, `self` est l’objet sur lequel on appelle la méthode. Il donne accès aux attributs de cet objet. Dans `collecte_information`, la méthode appartient à `Base`, tandis que l’argument `participant` désigne un objet de classe `Joueur`.

### Q1

> [!INDICATION]
> Relis les paramètres de `__init__` dans l’ordre. Python fournit automatiquement `self` lors de l’instanciation.

#### Solution

L’**instruction 3** crée l’instance avec les trois arguments dans l’ordre attendu.

```python
joueur1 = Joueur("Sniper", 319, "A")
```

Après l’appel, `joueur1.pseudo` vaut `"Sniper"`, `joueur1.id` vaut 319 et `joueur1.equipe` vaut `"A"`.

### Q2

> [!INDICATION]
> Pour a, utilise le booléen stocké dans le joueur. Pour b, compte les entrées de la liste que `subit_un_tir` complète.

#### Solution

**a.** On teste l’état courant et on met à jour l’attribut si le joueur était désactivé. Les tirs déjà enregistrés restent dans la liste.

```python
def redevenir_actif(self):
    if not self.est_actif:
        self.est_actif = True
```

**b.** Chaque impact enregistré a ajouté un identifiant à la liste. Sa longueur donne donc le nombre de tirs reçus et comptabilise chaque occurrence d’un même tireur.

```python
def nb_de_tirs_recus(self):
    return len(self.liste_id_tirs_recus)
```

### Q3

> [!INDICATION]
> Trace l’exécution une première fois avec un participant d’une autre équipe, puis avec un participant de la base dont la liste contient l’identifiant d’un coéquipier.

#### Solution

**a.** Le **test 1** compare `participant.equipe` à `self.equipe`. En cas d’équipes différentes, le bloc de collecte est sauté. Le test 2, placé dans la boucle, sert à classer les identifiants des tireurs.

**b.** Pour un tir provenant d’un coéquipier, `self.est_un_id_allie(id)` renvoie `True` et le score est augmenté de −20. La base **perd 20 points par tir allié enregistré**. La boucle applique la variation séparément pour chaque entrée de la liste.

### Q4

> [!INDICATION]
> Repère la méthode qui qualifie le joueur et celle qui modifie le score. Compare ensuite le nombre d’exécutions d’un test placé dans la boucle ou après celle-ci.

#### Solution

On ajoute les lignes suivantes après le `for`, toujours à l’intérieur du bloc `if participant.equipe == self.equipe:`.

```python
        if participant.est_determine():
            self.incremente_score(40)
```

`participant.est_determine()` est vrai quand le joueur a tiré strictement plus de 500 fois. `self.incremente_score(40)` crédite alors la base de **40 points**, une fois pour la collecte de ce participant. L’emplacement après la boucle permet aussi d’accorder le bonus quand le joueur n’a reçu aucun tir.

> [!METHODE]
> Pour ajouter un traitement « par participant » à une boucle qui travaille « par tir », retrouver le niveau d’indentation auquel le participant est contrôlé et placer le traitement après la boucle.

## Bilan

- Pour valider des parenthèses ou des balises, identifier ce que représente l’état courant et contrôler aussi l’état final.
- En SQL, retrouver la clé primaire de chaque table avant d’associer les clés étrangères. Relire `SELECT` pour vérifier les colonnes retournées et `WHERE` pour vérifier les lignes conservées.
- En routage, préciser ce qu’on minimise, puis justifier le chemin choisi avec des coûts provisoires ou une comparaison des derniers sauts.
- Sur un arbre, revoir le lien entre file et parcours en largeur. Pour un calcul récursif, écrire le cas vide et la combinaison des résultats sur les sous-arbres.
- En programmation objet, identifier à quel objet appartient chaque attribut et vérifier à quelle fréquence une instruction s’exécute selon son indentation.

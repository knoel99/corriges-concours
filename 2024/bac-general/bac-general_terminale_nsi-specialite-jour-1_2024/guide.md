# Bac général Terminale — NSI (spécialité) — jour 1 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3aa69f386e9fa2068ccf8acf9a48fb5e0554c9ff#diff-5fc231bffc17c148710a417c0740f65da2457073694bcb269372c72f10f48339) |

## Présentation du sujet

L’épreuve du 19 juin 2024 dure 3 h 30 sans calculatrice. Elle comporte trois exercices indépendants à traiter intégralement.

- L’exercice 1 (6 points) fait passer de la représentation d’un graphe Web au calcul d’une popularité. Il mobilise les listes de couples, la programmation objet, la file et le parcours en largeur.
- L’exercice 2 (6 points) demande de calculer des routes sur une topologie puis d’interroger et de mettre à jour une base de données de réservations. Les principales difficultés sont le calcul des coûts et le repérage des clés dans les jointures.
- L’exercice 3 (8 points) part de classes simples pour construire un classement dans un arbre binaire de recherche, puis examiner les effets d’une disqualification. Prévoir du temps pour dessiner les deux arbres et vérifier les appels récursifs.

Un découpage possible réserve une heure à chacun des exercices à 6 points, 1 h 20 à l’exercice 3 et dix minutes à la relecture. Les lectures d’attributs, les appels de méthodes et les requêtes d’actualisation permettent d’avancer même si un tracé demande plusieurs essais. Pour travailler avec le guidé, chercher d’abord la réponse, ouvrir une indication au besoin, puis reprendre la résolution avant de lire la solution.

## Exercice 1 (6 points)

Dans un graphe orienté, la liste des successeurs d’un sommet décrit ses arcs sortants. Celle des prédécesseurs décrit ses arcs entrants. Ici, chaque arc représente un ou plusieurs liens hypertextes et son poids en donne le nombre.

### Q1

> [!INDICATION]
> Lire la liste à droite de l’affectation et identifier le sens des arcs décrits par cet attribut.

#### Solution

La ligne 9 affecte une liste vide à `s2.predecesseurs`. **Aucun site ne contient un lien vers `site2`.** Les liens émis par `site2` sont décrits dans son autre attribut, `successeurs`.

### Q2

> [!INDICATION]
> Pour chaque destination demandée, balayer les cinq listes de successeurs. Relever le sommet de départ et le poids lorsque le couple rencontre cette destination.

#### Solution

Dans les affectations de la page 3, `s1` et `s2` ont `s4` comme successeur, avec les poids 1 et 2. Les sites `s1`, `s3` et `s4` ont `s5` comme successeur, avec les poids 3, 3 et 6.

```python
s4.predecesseurs = [(s1, 1), (s2, 2)]
s5.predecesseurs = [(s1, 3), (s3, 3), (s4, 6)]
```

Le dessin de la page 2 affiche un poids de 2 pour l’arc de `site1` vers `site5`. La complétion demandée s’appuie sur le code de la page 3, qui donne 3 pour cet arc.

> [!METHODE]
> Si `(arrivee, poids)` figure parmi les successeurs de `depart`, le couple `(depart, poids)` figure parmi les prédécesseurs de `arrivee`. La même liaison est ainsi stockée aux deux extrémités.

### Q3

> [!INDICATION]
> Évaluer les crochets de gauche à droite. En Python, les indices commencent à zéro, dans une liste comme dans un couple.

#### Solution

Le premier indice sélectionne le deuxième élément de la liste, soit `(s3, 5)`. Le deuxième indice sélectionne le second élément de ce couple. L’expression vaut **`5`**, le poids de l’arc de `site2` vers `site3`.

### Q4

> [!INDICATION]
> Partir des couples de `s1.predecesseurs`. Que compte la seconde valeur de chacun d’eux ?

#### Solution

`site2` cite `site1` quatre fois et `site4` le cite deux fois. On additionne les poids des deux arcs entrants. La popularité de `site1` est **6**.

> [!PIEGE]
> La longueur de `predecesseurs` compte les sites qui citent le sommet. La somme des poids compte toutes leurs citations, y compris les liens multiples depuis un même site.

### Q5

> [!INDICATION]
> Construire la somme au fil d’une boucle sur les couples. Une fois la boucle terminée, faire les deux actions demandées sur l’attribut de l’objet.

#### Solution

On initialise le total à zéro pour chaque appel. Le nombre de liens est la deuxième composante de chaque couple. La boucle laisse le total à zéro pour un site sans prédécesseur.

```python
def calculPopularite(self):
    total = 0
    for _, nombre_liens in self.predecesseurs:
        total += nombre_liens
    self.popularite = total
    return self.popularite
```

Le calcul peut être répété sur les mêmes listes sans ajouter une seconde fois les citations au score déjà enregistré.

### Q6

> [!INDICATION]
> Simuler deux appels à `append`, puis un appel à `pop(0)`. Comparer l’ordre d’entrée et l’ordre de sortie des éléments.

#### Solution

`append` place les nouveaux éléments après les éléments en attente. `pop(0)` retire l’élément en tête, qui a été ajouté avant tous ceux qui restent. C’est une **file FIFO**, c’est-à-dire premier entré, premier sorti.

### Q7

> [!INDICATION]
> Se demander à quel moment les successeurs d’un sommet seront traités par rapport aux sommets déjà dans `listeS`.

#### Solution

C’est un **parcours en largeur**. Lors du traitement du sommet de départ, on ajoute à la file ses successeurs encore blancs. Les sommets découverts par la suite passent derrière ceux qui attendent déjà. Les traitements avancent ainsi par distance croissante en nombre d’arcs orientés, indépendamment des poids de citation.

### Q8

> [!INDICATION]
> Tenir deux colonnes au brouillon, la file `listeS` et la liste `parcours`. Inscrire le sommet traité dans `parcours` à chaque retrait de la file.

> [!INDICATION]
> Marquer chaque successeur dès son ajout à la file. Conserver l’ordre des couples dans la liste du sujet.

#### Solution

Au départ, `s1` est noir et seul dans la file. Au premier retrait, ses trois successeurs sont blancs. Ils sont ajoutés à la file et marqués dans l’ordre de la liste.

| Sommet qui vient d’être traité | File après le traitement | `parcours` |
| --- | --- | --- |
| `s1` | `[s3, s4, s5]` | `[s1]` |
| `s3` | `[s4, s5]` | `[s1, s3]` |
| `s4` | `[s5]` | `[s1, s3, s4]` |
| `s5` | `[]` | `[s1, s3, s4, s5]` |

Les successeurs rencontrés après le traitement de `s1` sont déjà noirs. La fonction renvoie **`[s1, s3, s4, s5]`**, une liste d’objets `Site`.

> [!METHODE]
> La couleur noire signifie ici « déjà découvert ». Un sommet peut être noir alors qu’il attend encore dans la file. Ce marquage empêche d’enfiler le même sommet par plusieurs arcs, notamment quand le graphe contient des cycles.

### Q9

> [!INDICATION]
> Après la découverte d’un meilleur score, déterminer quelle valeur mémoriser pour les comparaisons suivantes et quel objet mémoriser pour le retour de la fonction.

#### Solution

Les deux lignes à ajouter dans le `if` sont les suivantes.

```python
maxPopularite = site.popularite
siteLePlusPopulaire = site
```

Les deux variables décrivent le même candidat. Comme les scores sont positifs ou nuls, l’initialisation à zéro convient. Si tous les scores sont nuls, `listeSites[0]` est conservé.

### Q10

> [!INDICATION]
> Associer à chaque objet de la liste de Q8 la somme de ses poids entrants.

> [!INDICATION]
> Regarder ce que fait le test de Q9 lorsque le score courant est égal à la valeur mémorisée. Lire ensuite le dernier accès à un attribut dans l’expression demandée.

#### Solution

Avec les couleurs initiales, le parcours traite les objets dans cet ordre.

| Objet | Poids entrants d’après le code | Popularité |
| --- | --- | ---: |
| `s1` | 4 et 2 | 6 |
| `s3` | 3, 5 et 4 | 12 |
| `s4` | 1 et 2 | 3 |
| `s5` | 3, 3 et 6 | 12 |

`s3` est le premier objet dont le score atteint 12. Le test `>` laisse le maximum et son objet inchangés quand `s5` atteint le même score. Le dernier `.nom` produit la chaîne **`'site3'`**.

> [!PIEGE]
> Pour calculer la popularité, on lit toute la liste des prédécesseurs. Les liens émis par `s2` vers `s1`, `s3` et `s4` sont comptés même si `s2` reste hors du parcours.

### Q11

> [!INDICATION]
> Examiner la couverture du parcours. Que devient un site inaccessible depuis le sommet choisi au départ ?

> [!INDICATION]
> Évaluer le travail de `pop(0)` sur une longue liste. Considérer le cas où presque tous les sites entrent en file dès le premier traitement.

#### Solution

**Pour rechercher le site le plus populaire parmi tous les sites, le code tel quel est insuffisant.** Depuis `s1`, il ignore par exemple `s2`. Dans un graphe arbitraire, un site inaccessible depuis le départ peut recevoir des citations d’autres sites inaccessibles et avoir une forte popularité.

Chaque suppression en tête d’une liste Python décale les éléments restants. Si le premier sommet met presque tous les autres en file, on décale successivement des listes de taille proche de $n$, puis de plus en plus courtes. Sur $n$ sommets, ces retraits peuvent donc coûter $O(n^2)$.

Si les sites et leurs listes de prédécesseurs sont disponibles, on peut les parcourir directement. Pour chaque site, on calcule la somme de ses poids entrants et on actualise le maximum. Cette méthode visite chaque site et chaque arc entrant une fois.

> [!PIEGE]
> Le parcours modifie les objets en place. Les réponses de Q8 et Q10 supposent chacune les couleurs initiales. Pour répéter le parcours sur les mêmes objets, remettre leurs couleurs à `'blanche'` avant l’appel.

## Exercice 2 (6 points)

### Partie A

La topologie se lit comme un graphe de routeurs. Une route RIP minimise le nombre de sauts. Avec OSPF, le critère est la somme des coûts des liaisons empruntées.

### Q1

> [!INDICATION]
> Penser à une opération ordinaire effectuée par l’agence et à une règle que le logiciel peut contrôler automatiquement.

#### Solution

Le SGBD **exécute les requêtes d’interrogation**. L’agence peut par exemple demander les réservations d’un client. Il **fait respecter les contraintes d’intégrité**. Une réservation qui désigne un identifiant client inconnu viole la contrainte de clé étrangère correspondante.

### Q2

> [!INDICATION]
> Repérer les routeurs reliés au bureau 1 et au prestataire sur la figure de la page 7. Chercher leur voisin commun pour tester l’existence d’une route à deux sauts.

#### Solution

Le départ est `B` et l’arrivée est `A`. Les voisins routeurs de `B` sont `E` et `I`. Ceux de `A` sont `D` et `E`. Le seul voisin commun est `E` et il n’y a pas de liaison directe entre `B` et `A`. La route minimale en nombre de sauts est donc **bureau 1 → `B` → `E` → `A` → prestataire**. Elle comporte deux liaisons entre routeurs.

> [!METHODE]
> Pour appliquer le critère de RIP sur le dessin, compter chaque liaison entre routeurs comme un saut. Les valeurs portées par les liaisons servent à OSPF.

### Q3

> [!INDICATION]
> Calculer les coûts progressifs depuis le routeur relié au bureau 2. Pour atteindre un voisin, ajouter le coût du trajet déjà parcouru au poids de la nouvelle liaison.

> [!INDICATION]
> À chaque étape, fixer le plus petit coût provisoire et examiner les liaisons du routeur correspondant. Pour un coût minimal atteint par deux chemins, conserver les deux prédécesseurs.

#### Solution

On part de `C` et on cherche les coûts minimaux vers les autres routeurs. Les liaisons terminales avec le bureau et le prestataire sont communes aux deux itinéraires. Le schéma n’attribue de coûts qu’aux liaisons entre routeurs.

| Routeur | Coût minimal depuis `C` | Prédécesseur sur un chemin de coût minimal |
| --- | ---: | --- |
| `C` | 0 | — |
| `I` | 0,1 | `C` |
| `B` | 0,11 | `I` |
| `G` | 1,1 | `I` |
| `H` | 1,1 | `I` |
| `E` | 1,11 | `G` |
| `F` | 1,2 | `G` ou `H` |
| `D` | 1,3 | `F` |
| `A` | 2,3 | `D` |

Depuis `C`, on atteint `H` pour 1,1 en passant par `I`. La liaison directe de `C` à `H` coûte 2. Le passage de `F` à `D` amène le coût jusqu’à `D` à 1,3. Le trajet qui passerait de `E` à `D` coûterait 2,11 jusqu’à `D`. Enfin, pour atteindre `A` depuis `E`, il faut ajouter 10, alors que la liaison de `D` à `A` ne coûte que 1.

En remontant les prédécesseurs à partir de `A`, on obtient les deux routes suivantes.

- **Bureau 2 → `C` → `I` → `G` → `F` → `D` → `A` → prestataire.**
- **Bureau 2 → `C` → `I` → `H` → `F` → `D` → `A` → prestataire.**

Les deux itinéraires ont un **coût de 2,3**. Dans les deux cas, la liaison de `I` à `G` ou `H` coûte 1, puis la liaison vers `F` coûte 0,1.

$$
0{,}1 + 1 + 0{,}1 + 0{,}1 + 1 = 2{,}3
$$

### Partie B

La clé primaire identifie une ligne. Une clé étrangère permet de faire référence à une ligne identifiée par une clé. Sur le schéma relationnel de la page 6, les attributs soulignés sont les clés primaires et le signe `#` marque les clés étrangères.

### Q4

> [!INDICATION]
> Imaginer deux clients homonymes. Quel attribut permet de les distinguer à coup sûr dans la table ?

#### Solution

**Chaque client reçoit un `id_client` obligatoire et unique.** Le SGBD peut donc retrouver la bonne ligne à l’aide de cette seule valeur, y compris lorsque plusieurs clients partagent un nom ou un prénom.

### Q5

> [!INDICATION]
> Partir de chaque attribut précédé de `#` et suivre la référence jusqu’à l’attribut souligné correspondant.

#### Solution

Une clé étrangère est un attribut ou un ensemble d’attributs référençant une clé primaire. Chacune de ses valeurs renseignées doit exister dans la clé référencée.

| Clé étrangère | Clé primaire référencée |
| --- | --- |
| `reservations.id_client` | `clients.id_client` |
| `reservations.nom_croisiere` | `croisieres.nom` |
| `croisieres.escale_1` | `villes.nom` |
| `croisieres.escale_2` | `villes.nom` |
| `croisieres.escale_3` | `villes.nom` |
| `croisieres.escale_4` | `villes.nom` |

Les relations `clients` et `villes` servent ici de cibles de références. Elles n’ont pas elles-mêmes de clé étrangère dans ce schéma.

> [!PIEGE]
> La contrainte d’unicité concerne la clé primaire. Plusieurs réservations peuvent porter le même `id_client` et référencer ainsi le même client.

### Q6

> [!INDICATION]
> Associer le message d’erreur aux quatre références de `croisieres`. Comparer caractère par caractère les noms de la requête et ceux autorisés par l’agence.

> [!INDICATION]
> Déterminer dans quel ordre insérer les lignes lorsque l’une contient une clé étrangère vers l’autre.

#### Solution

Les quatre colonnes `escale_1` à `escale_4` référencent `villes.nom`. Il suffit qu’une ville nommée dans la requête soit absente de `villes` pour que l’insertion échoue. La première escale demandée est `Puerto saibo`, alors que la réponse de l’IA indique `Puerto sebo`.

**Enregistrer d’abord chacune des quatre villes qui manquerait encore dans `villes`**, à partir de ses coordonnées réelles. Une fois les quatre lignes référencées présentes, on peut créer la croisière ainsi.

```sql
INSERT INTO croisieres (nom, escale_1, escale_2, escale_3, escale_4)
VALUES ('Croisière Puerto', 'Puerto saibo', 'Puerto kifecho',
        'Puerto kifebo', 'Puerto repo');
```

### Partie C

Pour lire une requête, repérer les lignes visées avec `FROM`, `JOIN` et `WHERE`, puis les colonnes du résultat avec `SELECT`. Pour une mise à jour, `WHERE` délimite les lignes auxquelles s’applique `SET`.

### Q7

> [!INDICATION]
> Identifier ce que sélectionne chaque requête et à quelles lignes s’applique son filtre. Faire le lien entre le résultat attendu de la première et la valeur utilisée dans la seconde.

#### Solution

La première requête vise **l’identifiant du client** correspondant aux quatre critères suivants. Le nom est `Barc`, le prénom `Jean`, la date de naissance `1972/06/29` et le pays `Allemagne`. Les `AND` exigent que tous les critères soient remplis par la même ligne. La colonne `id` citée dans la requête est absente du schéma. Il faut écrire `SELECT id_client`.

La seconde requête cherche **les identifiants de toutes les réservations** dont le client a pour identifiant `1243`. Le lien entre les deux requêtes suppose que la première, corrigée, permette au gestionnaire de retrouver cette valeur pour Jean Barc.

### Q8

> [!INDICATION]
> Relier les lignes de `reservations` aux lignes de `clients` en utilisant la clé étrangère et la clé primaire correspondante.

> [!INDICATION]
> Garder les critères d’identification issus de la première requête et la colonne de résultat de la seconde.

#### Solution

La jointure fournit, pour chaque réservation, les informations sur son client. On peut donc filtrer sur les attributs de `clients` et sélectionner `id_reservation` dans une seule requête.

```sql
SELECT r.id_reservation
FROM reservations AS r
JOIN clients AS c ON r.id_client = c.id_client
WHERE c.nom = 'Barc'
  AND c.prenom = 'Jean'
  AND c.date_naissance = '1972/06/29'
  AND c.pays = 'Allemagne';
```

> [!METHODE]
> Dans `JOIN ... ON`, écrire la relation entre les deux tables. Dans `WHERE`, exprimer les critères donnés par la question. Les alias qualifient l’attribut `id_client`, présent dans les deux tables.

### Q9

> [!INDICATION]
> Repérer dans `reservations` l’attribut qui identifie la ligne à modifier et celui qui porte la référence à la croisière.

#### Solution

L’identifiant 20456 donne la condition sur la clé primaire. La valeur à affecter à `nom_croisiere` est le nom exact enregistré dans `croisieres.nom`. Cette mise à jour suppose que la Croisière Puerto figure déjà dans cette relation et que la colonne de référence accepte ce nom textuel. Le schéma de la page 6 indique pourtant `INT` pour `reservations.nom_croisiere`. En typage strict, il faut déclarer cette colonne en `TEXT`, comme `croisieres.nom`, pour les requêtes de Q9 et Q10.

```sql
UPDATE reservations
SET nom_croisiere = 'Croisière Puerto'
WHERE id_reservation = 20456;
```

> [!PIEGE]
> Vérifier la clause `WHERE` avant d’écrire une mise à jour. Ici, le filtre par clé primaire limite l’opération à la réservation demandée.

### Q10

> [!INDICATION]
> Chercher la table qui fournit les trois attributs à afficher, puis celle qui contient le nom de la croisière réservée.

> [!INDICATION]
> Écrire une condition qui accepte une ligne quand son nom de croisière correspond à l’une des deux offres.

#### Solution

`clients` fournit le nom, le prénom et la date de naissance. `reservations` fournit la référence qui contient le nom de la croisière. Après la jointure par `id_client`, on filtre les valeurs de `r.nom_croisiere` avec `OR`.

```sql
SELECT c.nom, c.prenom, c.date_naissance
FROM clients AS c
JOIN reservations AS r ON c.id_client = r.id_client
WHERE r.nom_croisiere = 'Croisière Piano'
   OR r.nom_croisiere = 'Croisière Puerto';
```

Chaque ligne correspond à une réservation retenue. Plusieurs réservations de ces croisières par le même client produisent plusieurs lignes avec ses informations d’état civil.

## Exercice 3 (8 points)

### Partie A — La classe Chien

Dans une méthode, `self` désigne l’objet auquel l’appel s’applique. Un constructeur initialise ses attributs, puis les autres méthodes peuvent les lire ou les modifier.

### Q1

> [!INDICATION]
> Relever les valeurs sur la ligne de Duke et les placer dans l’ordre des paramètres de `__init__`.

#### Solution

L’identifiant de Duke est 40. Son rôle initial est `'wheel dog'` et son numéro de propriétaire est 10.

```python
chien40 = Chien(40, 'Duke', 'wheel dog', 10)
```

### Q2

> [!INDICATION]
> Identifier l’attribut de l’instance à modifier et le paramètre qui fournit sa nouvelle valeur.

#### Solution

L’affectation écrit dans l’attribut `role` de l’objet sur lequel on appelle la méthode.

```python
def changer_role(self, nouveau_role):
    self.role = nouveau_role
```

### Q3

> [!INDICATION]
> Appeler la méthode sur l’objet stocké dans `chien40` et transmettre le nouveau rôle sous la forme attendue.

#### Solution

```python
chien40.changer_role('leader')
```

L’appel transmet implicitement `chien40` dans `self`. L’objet déjà créé porte désormais le rôle `'leader'`.

### Partie B — La classe Equipe

`liste_chiens` contient des objets `Chien`. `liste_temps` contient des durées écrites sous forme de chaînes. Les manipulations varient selon le type des éléments.

### Q4

> [!INDICATION]
> Pour chaque position de la liste, comparer le numéro demandé à l’attribut de l’objet qui occupe cette position.

> [!INDICATION]
> Une fois l’objet trouvé, utiliser la position obtenue pour la suppression et terminer la méthode.

#### Solution

On parcourt les indices de `self.liste_chiens`. Lorsque l’identifiant de l’objet à l’indice courant correspond, `pop` supprime cet élément. Le `return` termine la recherche aussitôt, ce qui évite de poursuivre avec les indices d’avant la suppression.

```python
def retirer_chien(self, numero):
    for indice in range(len(self.liste_chiens)):
        if self.liste_chiens[indice].id_chien == numero:
            self.liste_chiens.pop(indice)
            return
```

> [!PIEGE]
> `numero` est un identifiant d’inscription. L’indice à passer à `pop` est la position trouvée au cours de la boucle.

### Q5

> [!INDICATION]
> Repérer l’objet qui représente l’équipe et l’identifiant d’Helka dans le tableau.

#### Solution

```python
eq11.retirer_chien(46)
```

La liste de l’attelage d’`eq11` contient ensuite `chien42`, `chien44` et `chien45`, dans cet ordre.

### Q6

> [!INDICATION]
> Repérer les caractères sélectionnés dans `'4h36'`, puis appliquer la division prévue pour convertir les minutes en heures.

#### Solution

Le caractère à l’indice 0 est `'4'`. Les caractères aux indices 2 et 3 sont `'3'` et `'6'`. Leur concaténation donne `'36'`. Les deux appels à `int` permettent donc le calcul suivant.

$$
4 + \frac{36}{60} = 4{,}6
$$

La valeur renvoyée est le flottant **`4.6`**, en heures. Comme les temps d’étape sont inférieurs à dix heures, le format `HhMM` réserve un seul chiffre au nombre d’heures.

### Q7

> [!INDICATION]
> Identifier l’attribut qui contient tous les temps d’étape. Utiliser la conversion donnée avant chaque addition au cumul.

#### Solution

On initialise un accumulateur flottant, puis on convertit et on ajoute chaque chaîne présente dans `liste_temps`. À la fin de la course, la liste contient les neuf temps et le cumul est exprimé en heures.

```python
def temps_course(equipe):
    cumul = 0.0
    for temps in equipe.liste_temps:
        cumul += convert(temps)
    return cumul
```

> [!METHODE]
> Choisir une unité commune avant d’additionner les durées. Ici, toute valeur ajoutée à `cumul` est déjà en heures décimales.

### Partie C — Classement à l’issue d’une étape

Dans cet ABR, on compare les temps d’étape. Pour chaque nœud, les temps du sous-arbre gauche sont strictement inférieurs à son temps et ceux du sous-arbre droit lui sont supérieurs ou égaux. Le nœud enveloppe l’objet `Equipe` dans l’attribut `racine`.

### Q8

> [!INDICATION]
> Repartir de la racine pour chaque insertion. Les heures se comparent d’abord, puis les minutes si les heures coïncident.

> [!INDICATION]
> À chaque comparaison, noter la branche prise. Arrêter l’insertion au premier emplacement vide de ce trajet.

#### Solution

`eq1` est la racine, et `eq2`, plus rapide, est son fils gauche. Pour placer `eq6` (3 h 26), on va à gauche de `eq1` (4 h 36), puis à gauche d’`eq2` (3 h 57). `eq6` est plus lente qu’`eq3` (3 h 09) et devient son fils droit. Pour la dernière insertion, `eq11` (4 h 26) passe à gauche de `eq1`, à droite d’`eq2`, puis à gauche d’`eq9` (4 h 31).

L’arbre final ci-dessous note chaque lien `G` pour un fils gauche ou `D` pour un fils droit.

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

> [!PIEGE]
> L’ordre d’insertion impose le placement des nœuds. Des arbres de formes différentes peuvent vérifier la propriété d’ABR pour les mêmes temps.

### Q9

> [!INDICATION]
> À l’échelle d’un seul nœud, demander dans quel ordre visiter les trois groupes de temps décrits dans la définition de l’ABR.

#### Solution

Le **parcours infixe** visite le sous-arbre gauche, puis le nœud courant, puis le sous-arbre droit. Dans chaque sous-arbre, on applique le même ordre. Les temps obtenus sont ainsi croissants au sens large. Pour la première étape, le classement est le suivant.

```text
eq3, eq6, eq10, eq2, eq11, eq9, eq1, eq5, eq7, eq4, eq8
```

### Q10

> [!INDICATION]
> Repérer un appel à la même fonction, identifier le changement de paramètre et trouver le cas où cet appel est évité.

#### Solution

**La fonction `inserer` s’appelle elle-même sur un sous-arbre.** Le paramètre `eq` désigne toujours l’équipe à insérer. Le paramètre `arb` descend d’un niveau à chaque appel. L’arbre étant fini, on atteint un nœud dont le fils choisi est absent. Le nouveau nœud est alors créé à cet emplacement et la suite des appels prend fin.

### Q11

> [!INDICATION]
> Distinguer la création d’un nœud lorsqu’un fils manque et la poursuite de l’insertion dans un fils existant.

> [!INDICATION]
> Utiliser la branche que dicte le test sur les temps. Le second argument de l’appel récursif reste l’équipe à insérer.

#### Solution

Si le temps est strictement inférieur, on utilise `arb.gauche`. Dans tous les autres cas, y compris à égalité, on utilise `arb.droit`. Un emplacement vide reçoit un objet `Noeud` dont `racine` contient `eq`.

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

Les accès à `temps_etape` supposent que `eq` est un objet `Equipe`. Le code fourni pour `construction_arbre` attend donc une liste d’équipes, qu’il enveloppe dans des nœuds au fil de la construction.

### Q12

> [!INDICATION]
> Chercher où peuvent se trouver les temps strictement inférieurs à celui de l’équipe du nœud courant.

> [!INDICATION]
> Lorsque le minimum est atteint, repérer l’attribut qui donne le nom de l’équipe et transmettre ce résultat à travers les appels.

#### Solution

Si le fils gauche existe, il mène à des équipes plus rapides. À défaut de fils gauche, l’équipe du nœud courant a un temps minimal dans le sous-arbre courant. En suivant cette règle depuis la racine, on atteint le minimum de l’arbre.

```python
def est_gagnante(arbre):
    if arbre.gauche is None:
        return arbre.racine.nom_equipe
    else:
        return est_gagnante(arbre.gauche)
```

> [!PIEGE]
> Le `return` devant l’appel récursif transmet le nom trouvé jusqu’à l’appel initial. `racine` contient l’objet `Equipe` et `nom_equipe` fournit la chaîne demandée.

### Partie D — Classement général

La page 14 fournit un autre ABR, construit avec les temps cumulés. Pour supprimer un nœud, on examine le nombre de ses fils et l’on conserve l’ordre des équipes restantes.

### Q13

> [!INDICATION]
> Compter les fils de chacun des deux nœuds sur le dessin du classement général. Appliquer à chacun le cas de suppression correspondant.

> [!INDICATION]
> Pour le nœud qui possède deux fils, commencer dans son sous-arbre droit et descendre de fils gauche en fils gauche. Penser à retirer le successeur de son ancien emplacement.

#### Solution

Dans la figure de la page 14, `eq2` est le fils gauche de `eq1`. Il a un seul fils, `eq3` à droite. On rattache le sous-arbre d’`eq3`, avec `eq11` et `eq4`, à gauche d’`eq1`.

`eq5` a deux fils, `eq8` à gauche et `eq6` à droite. Le minimum de son sous-arbre droit est `eq9`, fils gauche de `eq6`. On place donc `eq9` à la place de `eq5`. L’ancien `eq9` était une feuille, donc `eq6` perd son fils gauche. Voici **l’arbre `a_final`**.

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

Le parcours infixe de `a_final` donne `eq11`, `eq3`, `eq4`, `eq1`, `eq10`, `eq8`, `eq9`, `eq6`, `eq7`.

> [!METHODE]
> Vérifier la suppression avec l’ordre infixe. Il doit rester le classement initial privé des deux équipes supprimées.

### Q14

> [!INDICATION]
> Pour une visite récursive, traiter d’abord le sous-arbre vide, puis vérifier l’équipe stockée dans le nœud courant.

> [!INDICATION]
> Si le nœud courant contient une autre équipe, relier les deux résultats de recherche dans ses sous-arbres par l’opérateur booléen approprié.

#### Solution

On demande si l’objet `equipe` figure parmi les objets stockés dans l’arbre. Un sous-arbre vide donne `False`. Si `arbre.racine` désigne le même objet que `equipe`, on renvoie `True`. Sinon, la recherche réussit si au moins l’un des sous-arbres contient l’objet.

```python
def rechercher(arbre, equipe):
    if arbre is None:
        return False
    if arbre.racine is equipe:
        return True
    return rechercher(arbre.gauche, equipe) or rechercher(arbre.droit, equipe)
```

Avec `or`, le sous-arbre droit est exploré seulement si la recherche à gauche échoue. Ce parcours visite au plus une fois chaque nœud et identifie correctement une équipe même si plusieurs équipes ont le même temps cumulé. Pour `a_final`, **`rechercher(a_final, eq1)` vaut `True`** dès la racine et **`rechercher(a_final, eq2)` vaut `False`** puisque la visite ne rencontre plus cet objet.

## Bilan

- Pour calculer une mesure sur un graphe, identifier le sens des arcs et vérifier ce que compte leur poids. Avant une recherche de maximum, déterminer quels sommets ont réellement été visités.
- Pour tracer un parcours en largeur, tenir à jour la file, la liste de sortie et les marques de découverte. En routage, préciser le critère avant de sélectionner un trajet et conserver les itinéraires à coût minimal égal.
- En SQL, repérer les clés sur le schéma. Les références donnent l’ordre des insertions et justifient les jointures. Relire les filtres des mises à jour et vérifier les noms des colonnes avant de passer à la question suivante.
- Pour insérer dans un ABR, comparer depuis la racine jusqu’à un fils absent. Pour lire un classement, utiliser le parcours infixe. Pour supprimer un nœud à deux fils, repérer d’abord le minimum du sous-arbre droit.
- Dans un programme récursif, définir la réponse pour le cas d’arrêt et préciser quel sous-problème est confié à chaque appel. Lorsque la fonction calcule une valeur, vérifier qu’elle est transmise par `return`.

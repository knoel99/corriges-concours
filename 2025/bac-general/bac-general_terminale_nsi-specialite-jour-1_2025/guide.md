# Bac général Terminale — NSI (spécialité) — jour 1 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3ba26545b962998b0be405e8e6abe5ab8a8cfa8e#diff-d825ecf289195643c1e7305d74e900a781a8b9eb7025fb0fb66a1152dee51bdc) |

## Présentation du sujet

L’épreuve du mardi 17 juin 2025 dure **3 h 30**, calculatrice interdite. Les trois exercices sont indépendants et tous sont à traiter.

- **Exercice 1 (6 points)** — La collection de guitares sert à interroger et à modifier une base de données. Après les requêtes sur une seule table, il faut suivre les clés étrangères pour retrouver les informations d’un modèle.
- **Exercice 2 (6 points)** — Une classe représente les tâches à réaliser. Leur insertion dans une file de priorité fixe l’ordre dans lequel Alice se consacre à chacune par tranches de 25 minutes. Les questions de simulation préparent l’écriture de l’algorithme complet.
- **Exercice 3 (8 points)** — Le réseau de CaféNet sert à calculer des adresses et à comparer les routes RIP et OSPF. La dernière partie utilise l’ordre des adresses IPv4 pour rechercher ou insérer une destination dans un arbre binaire de recherche.

Les lectures de requêtes, les méthodes courtes de la classe `Tache` et la conversion binaire sont accessibles rapidement. La simulation de la file et les tables de routage demandent davantage de suivi au brouillon. Une répartition possible est de consacrer 55 minutes au premier exercice, 60 au deuxième et 80 au troisième, puis de garder 15 minutes pour la relecture. En cas de blocage, lire une indication, reprendre la recherche, puis comparer avec la solution.

## Exercice 1 — Partie A

**Rappel de cours.** Une clé primaire identifie chaque ligne de la table par une valeur unique. Dans une requête de lecture, `WHERE` filtre les lignes, `SELECT` précise les colonnes renvoyées et `ORDER BY` fixe l’ordre du résultat.

### Q1

> [!INDICATION]
> Chercher si deux guitares de marques différentes partagent un numéro de série dans l’extrait.

#### Solution

Le numéro `81757532` apparaît dans les lignes d’identifiants 4 et 8. La première guitare est une Gibson, la seconde une Fender. **`num_ser` échoue donc au critère d’unicité d’une clé primaire.** L’unicité annoncée dans l’énoncé s’applique au sein d’une marque. Le couple formé par la marque et le numéro de série distingue ainsi les deux guitares.

### Q2

> [!INDICATION]
> Repérer les lignes retenues par `WHERE`, puis lire sur chacune les colonnes demandées par `SELECT`.

#### Solution

L’année 1956 sélectionne les lignes d’identifiants 1 et 7. La projection sur `marque` et `modele` donne ce tableau.

| marque | modele |
| --- | --- |
| Gibson | Les Paul Goldtop |
| Fender | Stratocaster |

### Q3

> [!INDICATION]
> Identifier la colonne qui fournit la réponse et celle qui permet de sélectionner le modèle. Penser au cas où plusieurs guitares de ce modèle datent de la même année.

#### Solution

On cherche les années, avec un filtre sur le nom du modèle. `DISTINCT` fait apparaître chaque année une seule fois.

```sql
SELECT DISTINCT annee
FROM inventaire
WHERE modele = 'Les Paul Standard';
```

### Q4

> [!INDICATION]
> Dissocier la colonne affichée, la colonne du filtre et celle qui sert au tri.

#### Solution

Le filtre retient les guitares Gibson. La clause `ORDER BY annee ASC` range les lignes de la plus ancienne à la plus récente. On affiche le modèle de chacune.

```sql
SELECT modele
FROM inventaire
WHERE marque = 'Gibson'
ORDER BY annee ASC;
```

> [!METHODE]
> La colonne de tri peut figurer seulement dans `ORDER BY`. Ici, chaque ligne sélectionnée correspond à une guitare et un modèle peut donc apparaître plusieurs fois.

### Q5

> [!INDICATION]
> Identifier l’instruction qui modifie une ligne existante. Utiliser l’attribut qui identifie sans ambiguïté la guitare.

#### Solution

`SET` fixe la valeur de l’année et `WHERE` sélectionne la seule ligne d’identifiant 1.

```sql
UPDATE inventaire
SET annee = 1957
WHERE id = 1;
```

> [!PIEGE]
> Une requête `UPDATE` sans filtre applique la modification à toutes les lignes de la table.

## Exercice 1 — Partie B

**Rappel de cours.** Une clé étrangère renvoie à une ligne d’une autre table par sa clé primaire. Une jointure associe les lignes en reliant ces deux colonnes dans la clause `ON`. Ici, la chaîne de références va de `guitare` vers `modele`, puis de `modele` vers `marque`.

### Q6

> [!INDICATION]
> Pour chaque relation, repérer les tables dont elle dépend par une clé étrangère. Commencer par celle qui peut être définie seule.

#### Solution

L’ordre est **`marque`, `modele`, `guitare`**. On crée `marque` avant `modele`, car `modele.id_marque` référence `marque.id`. On crée ensuite `guitare`, dont la clé étrangère `id_modele` référence `modele.id`. Les clés primaires existent ainsi au moment où elles sont référencées.

### Q7

> [!INDICATION]
> Le nom du modèle et les deux informations à renvoyer sont dans des tables différentes. Repérer la paire de colonnes qui permet de les joindre.

#### Solution

Le numéro de série et l’année viennent de `guitare`. La jointure récupère le modèle associé à chaque guitare. Le filtre porte sur le nom de ce modèle.

```sql
SELECT guitare.num_ser, guitare.annee
FROM guitare
JOIN modele ON guitare.id_modele = modele.id
WHERE modele.nom = 'Les Paul Standard';
```

Sur l’extrait à ce stade, la requête renvoie les couples `('@90663', 1959)` et `('81757532', 1987)`.

### Q8

> [!INDICATION]
> Repérer la table qui contient un enregistrement par guitare et l’attribut qui désigne celle qui est donnée.

#### Solution

La suppression porte sur la ligne de la table `guitare` désignée par sa clé primaire.

```sql
DELETE FROM guitare
WHERE id = 3;
```

### Q9

> [!INDICATION]
> Déterminer les nouvelles lignes nécessaires dans les trois tables.

> [!INDICATION]
> Réutiliser une clé primaire proposée par l’énoncé chaque fois qu’une ligne doit référencer celle qui vient d’être insérée.

#### Solution

On ajoute d’abord la marque `BC Rich`, d’identifiant 3. Le modèle d’identifiant 5 référence cette marque via `id_marque`. La guitare d’identifiant 9 référence le modèle via `id_modele`.

```sql
INSERT INTO marque (id, nom)
VALUES (3, 'BC Rich');

INSERT INTO modele (id, nom, id_marque)
VALUES (5, 'Mockingbird', 3);

INSERT INTO guitare (id, id_modele, annee, num_ser, prix)
VALUES (9, 5, 1992, '92R', 5000);
```

> [!METHODE]
> Écrire explicitement les colonnes dans `INSERT INTO` permet de vérifier l’association avec les valeurs. Le numéro de série est une chaîne de caractères, ce qui permet de conserver les lettres ou les zéros initiaux.

### Q10

> [!INDICATION]
> Repartir de la jointure de la Q7. Après avoir filtré le modèle, appliquer la fonction fournie à la colonne qui mesure le prix d’une guitare.

#### Solution

La jointure associe chaque guitare à son modèle. Après la sélection des lignes `Stratocaster`, `SUM` additionne leurs prix et renvoie une seule valeur.

```sql
SELECT SUM(guitare.prix)
FROM guitare
JOIN modele ON guitare.id_modele = modele.id
WHERE modele.nom = 'Stratocaster';
```

Sur l’extrait, les prix de 200 000 € et de 15 000 € donnent **215 000 €**.

## Exercice 2

**Rappels de cours.** Un objet possède son propre état. Une méthode qui reçoit `self` peut lire ou modifier cet état. Dans une file ordinaire, on enfile en queue et on défile en tête. La file de l’exercice ajoute une règle d’ordre par priorité. Au sein d’un même groupe de priorité, les éléments sont servis dans leur ordre d’insertion.

### Q1

> [!INDICATION]
> Relever l’ordre des paramètres qui suivent `self` dans le constructeur.

#### Solution

L’appel à `Tache` fournit le numéro, le nom et la durée estimée. Le constructeur attribue cette durée à `duree_initiale` et à `duree_restante`.

```python
tache1 = Tache(1, "Répondre aux e-mails", 45)
tache2 = Tache(2, "Ranger ma chambre", 60)
```

Les valeurs affichées par `print` sont `<t1>` et `<t2>` grâce à la méthode `__repr__`.

### Q2

> [!INDICATION]
> Parmi les attributs de durée, repérer celui qui mesure le temps encore nécessaire.

#### Solution

Avancer de `n` minutes consiste à retirer `n` de la durée restante de cette instance.

```python
def avancer(self, n):
    self.duree_restante -= n
```

Sur la première tâche, avancer de 25 minutes fait passer la durée restante de 45 à 20 minutes.

### Q3

> [!INDICATION]
> Tester mentalement une tâche à laquelle il reste exactement 25 minutes, puis une autre à laquelle il en reste 10. Que se passe-t-il après un bloc de 25 minutes dans chaque cas ?

#### Solution

La tâche est considérée comme terminée dès que sa durée restante est nulle ou négative. La comparaison produit directement le booléen voulu.

```python
def est_terminee(self):
    return self.duree_restante <= 0
```

> [!PIEGE]
> Si une tâche se termine après 10 minutes de travail sur un bloc de 25, le code de `avancer` donne une durée restante de −15. Un test d’égalité à zéro manquerait ce cas.

### Q4

> [!INDICATION]
> Placer chaque tâche dans son groupe de priorité, puis appliquer la règle d’arrivée si ce groupe contient déjà des tâches.

#### Solution

La priorité 2 vient après les deux éléments de priorité 3 et avant ceux de priorité 1. On obtient la file suivante après l’ajout de `<t6>`.

```text
[début] (<t3>, 4) (<t1>, 3) (<t2>, 3) (<t6>, 2) (<t4>, 1) (<t5>, 1) [fin]
```

La priorité 4 de `<t7>` est celle de `<t3>`, qui est arrivé en premier. Le deuxième ajout donne la file suivante.

```text
[début] (<t3>, 4) (<t7>, 4) (<t1>, 3) (<t2>, 3) (<t6>, 2) (<t4>, 1) (<t5>, 1) [fin]
```

### Q5

> [!INDICATION]
> Repartir de la file donnée dans cette question. Évaluer d’abord `defiler()`, puis lire la composante à l’indice 0 du tuple renvoyé.

#### Solution

La méthode `defiler` retire le tuple de tête `(<t3>, 4)`. L’indice 0 désigne **l’objet `tache3`**, affiché `<t3>`. Une fois le retrait effectué, `<t1>` se retrouve en tête.

```text
[début] (<t1>, 3) (<t2>, 3) (<t4>, 1) (<t5>, 1) [fin]
```

### Q6

> [!INDICATION]
> Comparer l’effet d’`examiner` et celui de `defiler`. À quoi correspond le second champ du tuple ?

#### Solution

`examiner` lit le tuple de tête `(<t3>, 4)`. Le second champ est sa priorité, **`4`**. L’opération est une consultation. Voici la file après cette instruction.

```text
[début] (<t3>, 4) (<t1>, 3) (<t2>, 3) (<t4>, 1) (<t5>, 1) [fin]
```

### Q7

> [!INDICATION]
> Déterminer quels éléments doivent passer dans la file auxiliaire avant le nouveau tuple. Faire attention au moment où la priorité de tête est égale à `p`.

> [!INDICATION]
> La première boucle doit vérifier qu’il reste un élément avant de lire sa priorité. Après l’insertion dans l’auxiliaire, transférer les éléments restants, puis reconstruire `f`.

#### Solution

```python
def ajouter_file_prio(f, t, p):
    f_aux = File()
    while not f.est_vide() and f.examiner()[1] >= p:
        f_aux.enfiler(f.defiler())
    f_aux.enfiler((t, p))
    while not f.est_vide():
        f_aux.enfiler(f.defiler())
    while not f_aux.est_vide():
        f.enfiler(f_aux.defiler())
```

La première boucle extrait le préfixe de priorité supérieure ou égale à `p`. À sa sortie, la file `f` contient seulement des tâches de priorité strictement inférieure, ou elle est vide. On ajoute alors `(t, p)`, puis ce qui reste de `f`. Le dernier transfert conserve l’ordre obtenu dans `f_aux`.

> [!METHODE]
> Le signe `>=` fait passer tous les anciens éléments de priorité `p` avant le nouvel élément. Dans le test composé, Python évalue la partie à droite de `and` seulement si la file contient au moins un élément.

### Q8

> [!INDICATION]
> Suivre un élément qui était déjà présent au départ. Combien de fois change-t-il de file si l’on considère les trois boucles ensemble ?

#### Solution

Au total, les deux premières boucles transfèrent $m$ éléments de `f` vers `f_aux`. La position d’insertion répartit ces transferts entre les deux boucles. L’ajout du nouveau tuple dans `f_aux` se fait en une opération. La dernière boucle retransfère les $m+1$ éléments vers `f`.

Sous l’hypothèse que chaque opération de la file coûte un temps constant, le total des transferts et des tests donne un coût **$\Theta(m)$**, donc linéaire. Le même ordre de grandeur vaut quelle que soit la position d’insertion, puisque tous les éléments initiaux empruntent l’aller et le retour.

### Q9

> [!INDICATION]
> Tenir à jour la durée restante après chaque bloc. À l’intérieur d’un groupe de même priorité, où retourne une tâche qui réclame encore du temps ?

> [!INDICATION]
> Traiter les groupes du plus prioritaire au moins prioritaire. Au brouillon, une ligne par tranche et une colonne pour la durée restante suffisent à suivre les réinsertions.

#### Solution

La tâche 3 ouvre le planning. Au bout d’un bloc, il lui reste 65 minutes, donc elle retourne derrière la tâche 7 dans le groupe de priorité 4. La tâche 7 se termine au bloc suivant. La tâche 3 occupe alors les trois prochains blocs, jusqu’à la fin du groupe de priorité 4. On applique la même règle aux groupes de priorité 3, 2 et 1.

| Bloc de 25 min | Tâche | Durée restante après le bloc (min) |
| ---: | --- | ---: |
| 1 | `<t3>` | 65 |
| 2 | `<t7>` | −5 |
| 3 | `<t3>` | 40 |
| 4 | `<t3>` | 15 |
| 5 | `<t3>` | −10 |
| 6 | `<t1>` | 20 |
| 7 | `<t2>` | 35 |
| 8 | `<t1>` | −5 |
| 9 | `<t2>` | 10 |
| 10 | `<t2>` | −15 |
| 11 | `<t6>` | 35 |
| 12 | `<t6>` | 10 |
| 13 | `<t6>` | −15 |
| 14 | `<t4>` | 5 |
| 15 | `<t5>` | 5 |
| 16 | `<t4>` | −20 |
| 17 | `<t5>` | −20 |

Les valeurs négatives correspondent aux blocs où Alice se repose une fois la tâche terminée. Le planning comprend **17 blocs**, soit 425 minutes.

> [!METHODE]
> Pour vérifier le nombre de blocs, compter séparément les participations de chaque tâche. Une tâche de 60 minutes apparaît trois fois. Ainsi, la tâche 2 occupe les blocs 7, 9 et 10. Au bloc 10, Alice travaille 10 minutes puis se repose pendant 15 minutes.

### Q10

> [!INDICATION]
> Traduire un tour de la simulation en un tour de boucle. Le résultat doit contenir un objet `Tache` par bloc effectué.

> [!INDICATION]
> Au défilement, récupérer les deux champs du tuple. La priorité sert encore si la tâche doit retourner dans la file.

#### Solution

```python
def planning(f):
    plan = []
    while not f.est_vide():
        tache, priorite = f.defiler()
        plan.append(tache)
        tache.avancer(25)
        if not tache.est_terminee():
            ajouter_file_prio(f, tache, priorite)
    return plan
```

L’ajout à `plan` a lieu à chaque bloc, y compris celui pendant lequel la tâche s’achève. Une tâche présente plusieurs fois dans le planning est représentée par le même objet. Le test de fin décide de sa réinsertion, et l’appel à `ajouter_file_prio` garantit qu’elle rejoint la fin de son groupe à priorité égale.

Avec les seules tâches 1, 2 et 3 de l’exemple, les quatre blocs de la tâche 3 précèdent les cinq blocs du groupe de priorité 3. On retrouve l’affichage du sujet.

```text
[<t3>, <t3>, <t3>, <t3>, <t1>, <t2>, <t1>, <t2>, <t2>]
```

## Exercice 3 — Partie A

**Rappel de cours.** Une adresse IPv4 contient 32 bits, organisés en quatre octets. La longueur du masque fixe le nombre de bits du préfixe réseau. Les bits d’hôte tous à zéro donnent l’adresse du réseau, et les bits d’hôte tous à un donnent l’adresse de diffusion. Ces deux adresses sont réservées.

### Q1

> [!INDICATION]
> Vérifier le préfixe du réseau, les valeurs possibles pour un octet et les adresses déjà utilisées dans le café 1.

#### Solution

L’interface du routeur 2 côté café 1 porte `192.168.20.1`. Le café appartient au réseau `192.168.20.0/24` et ses deux bornes utilisent les adresses en `.10` et `.11`.

| Proposition | Adresse | Vérification |
| --- | --- | --- |
| (a) | `192.168.20.2` | Adresse hôte libre dans le réseau du café 1 |
| (b) | `192.168.20.157` | Adresse hôte libre dans le réseau du café 1 |
| (c) | `192.168.20.261` | Valeur 261 hors de l’intervalle d’un octet |
| (d) | `192.168.24.10` | Préfixe d’un autre réseau |

Les deux réponses sont **(a) et (b)**.

### Q2

> [!INDICATION]
> Conserver le préfixe du café 1. Quel octet obtient-on quand tous les bits de la partie hôte valent 1 ?

#### Solution

Le préfixe reste `192.168.20`. Le dernier octet s’écrit `11111111` en binaire, soit 255 en décimal. L’adresse de diffusion est **`192.168.20.255`**.

### Q3

> [!INDICATION]
> Partir de la capacité du dernier octet. Faire le compte des adresses réservées, puis des appareils qui occupent effectivement une adresse sur ce réseau.

#### Solution

Les huit bits d’hôte donnent 256 adresses. On réserve celles du réseau et de diffusion, ce qui rend 254 adresses attribuables. Les trois bornes et l’interface locale du routeur 2 en utilisent quatre. Dans le modèle du sujet, le switch relie les appareils sans consommer d’adresse.

$$\boxed{254 - 4 = 250}$$

Il reste **250 adresses**, donc autant de machines supplémentaires possibles selon le critère de l’énoncé.

### Q4

> [!INDICATION]
> Relier le nombre de bits d’hôte à la taille du bloc. Chercher le plus petit nombre de bits qui permet d’obtenir la capacité demandée, réservations comprises.

#### Solution

Si $b$ bits restent disponibles pour les hôtes, le bloc contient $2^b$ adresses au total.

$$2^b \geq 8$$

Deux bits offrent quatre adresses, trois bits en offrent huit. Avec trois bits d’hôte, on réserve un maximum de **29 bits pour le masque**, soit `/29`.

$$\boxed{32 - 3 = 29}$$

Un bloc `/29` permet d’attribuer six adresses aux machines. Dans le bloc `192.168.20.0/29`, par exemple, les adresses d’hôte vont de `192.168.20.1` à `192.168.20.6`. Plusieurs adresses de la configuration de la figure 1 sont à réattribuer lors de ce passage à un réseau plus petit.

## Exercice 3 — Partie B

**Rappel de cours.** La métrique RIP compte les sauts entre routeurs. D’après la convention de la table, un réseau directement connecté est à zéro saut. Pour une destination indirecte, l’interface de sortie est du côté du routeur courant et l’adresse du prochain routeur est à l’autre extrémité de la même liaison.

### Q5

> [!INDICATION]
> Pour chaque réseau de destination, identifier le routeur voisin qui y possède une interface.

> [!INDICATION]
> Sur la liaison qui réalise le premier saut, lire séparément l’adresse du côté du routeur 2 et celle du côté du voisin.

#### Solution

Le réseau `192.168.30.0` est celui du café 2 dans la figure 1. Le routeur 3 le dessert et il est voisin du routeur 2. Il faut donc un seul saut sur la liaison `172.16.4.0/24`.

Le réseau `172.16.1.0` est la liaison des routeurs 1 et 4. Il suffit d’atteindre le routeur 1, voisin du routeur 2 sur la liaison `172.16.3.0/24`, pour accéder à ce réseau.

| Réseau destination | Interface de sortie | Prochain routeur | Nombre de sauts |
| --- | --- | --- | ---: |
| `192.168.30.0` | `172.16.4.1` | `172.16.4.2` | 1 |
| `172.16.1.0` | `172.16.3.1` | `172.16.3.2` | 1 |

### Q6

> [!INDICATION]
> Depuis le routeur 2, essayer de partir par chacun de ses deux voisins. Compter les sauts jusqu’à un routeur qui dessert directement la destination étudiée.

#### Solution

Pour atteindre **`192.168.10.0`**, il faut atteindre le routeur 4, car il dessert le siège social. Le trajet de la table passe par le routeur 1. Le trajet 2 → 3 → 4 est aussi possible et demande deux sauts.

La figure 1 fait apparaître une autre égalité, pour **`172.16.0.0`**. Ce réseau est la liaison entre les routeurs 1 et 3, tous deux voisins du routeur 2. Le trajet 2 → 3 de la table a donc le même coût d’un saut que le trajet 2 → 1.

Chacune des deux lignes suivantes donne ainsi un remplacement valide pour la destination correspondante.

| Réseau destination | Interface de sortie | Prochain routeur | Nombre de sauts |
| --- | --- | --- | ---: |
| `192.168.10.0` | `172.16.4.1` | `172.16.4.2` | 2 |
| `172.16.0.0` | `172.16.3.1` | `172.16.3.2` | 1 |

### Q7

> [!INDICATION]
> Repérer sur la figure 1 le routeur connecté à Internet. Quel premier saut faut-il effectuer depuis le routeur 2 pour le rejoindre ?

#### Solution

Le routeur 1 donne accès à Internet. Le routeur 2 l’atteint directement sur `172.16.3.0/24`. La ligne `autre` utilise l’interface locale de ce lien et l’adresse de son voisin sur le même lien.

| Réseau destination | Interface de sortie | Prochain routeur |
| --- | --- | --- |
| autre | `172.16.3.1` | `172.16.3.2` |

> [!PIEGE]
> L’adresse `203.0.113.1` est sur l’interface Internet du routeur 1. Depuis le routeur 2, le prochain saut se désigne par l’adresse du routeur 1 sur leur liaison commune.

## Exercice 3 — Partie C

**Rappel de cours.** Dans cet exercice, le coût OSPF d’une liaison de débit $D$ en bits par seconde vaut $10^9/D$. Le coût d’une route est la somme des coûts de ses liaisons. Un trajet avec plusieurs liaisons rapides peut donc coûter moins cher qu’une liaison directe à faible débit.

### Q8

> [!INDICATION]
> Écrire chaque débit en bits par seconde et utiliser le quotient des puissances de dix.

#### Solution

Le tableau donne le débit de chaque liaison. La division par $10^8$ donne 10 pour Fast Ethernet. La division par $10^9$ donne 1 pour la fibre.

| Type de connexion | Débit (bit/s) | Coût |
| --- | ---: | ---: |
| Ethernet | $10^7$ | 100 |
| Fast Ethernet | $10^8$ | **10** |
| Fibre optique | $10^9$ | **1** |

### Q9

> [!INDICATION]
> Reporter sur chaque liaison entre routeurs de la figure 2 la valeur trouvée à la Q8.

> [!INDICATION]
> Comparer le trajet direct et les chemins qui passent par des routeurs intermédiaires. Des coûts positifs permettent d’écarter les chemins avec un cycle.

#### Solution

Les liaisons 1–2 et 2–3 sont en Fast Ethernet, la liaison 3–4 est en fibre. Les liaisons 1–3 et 1–4 sont en Ethernet. On compare les trois chemins sans répétition d’un routeur qui mènent de 1 à 4.

| Chemin | Somme des coûts | Coût total |
| --- | ---: | ---: |
| 1 → 4 | 100 | 100 |
| 1 → 3 → 4 | 100 + 1 | 101 |
| 1 → 2 → 3 → 4 | 10 + 10 + 1 | 21 |

**OSPF retient le chemin 1 → 2 → 3 → 4, de coût 21.**

## Exercice 3 — Partie D

**Rappels de cours.** Des entiers écrits en binaire sur le même nombre de bits se comparent de gauche à droite. Le premier bit différent fixe l’ordre, car il a un poids supérieur à la somme des poids qui le suivent. Dans un arbre binaire de recherche, les clés du sous-arbre gauche précèdent la clé du nœud, et les clés du sous-arbre droit la suivent.

### Q10

> [!INDICATION]
> Garder les deux octets communs à l’exemple. Décomposer les deux autres en puissances de deux et écrire exactement huit bits pour chacun.

#### Solution

Les deux premiers octets sont `11000000` et `10101000`. Le nombre 20 s’obtient en additionnant les poids 16 et 4, soit `00010100`. Le nombre 12 s’obtient avec les poids 8 et 4, soit `00001100`.

```text
'11000000.10101000.00010100.00001100'
```

Les quatre groupes de huit bits et les trois points donnent bien 35 caractères.

### Q11

> [!INDICATION]
> Pour atteindre la ligne 7, la boucle doit se terminer. Quelle condition doit être vérifiée à chaque comparaison pour qu’aucun `return` de la boucle ne s’exécute ?

#### Solution

La boucle parcourt 35 positions. Elle s’arrête immédiatement si les deux caractères diffèrent. Arriver au `return` de la ligne 7 signifie que les caractères sont égaux à toutes les positions. La fonction atteint ainsi cette ligne **quand les deux adresses sont identiques**.

### Q12

> [!INDICATION]
> Au premier caractère différent, repérer dans quel cas la première adresse précède la seconde. Traiter ensuite l’égalité comme un cas à part dans cet ordre strict.

#### Solution

Les points coïncident dans les deux chaînes. Si le premier bit différent est plus petit dans `ip_1`, la ligne 4 renvoie `True`. S’il est plus grand, la ligne 6 renvoie `False`. La ligne 7 renvoie `False` pour deux adresses identiques, puisque la comparaison est stricte.

```python
def precede(ip_1, ip_2):
    for i in range(35):
        if ip_1[i] < ip_2[i]:
            return True
        elif ip_1[i] > ip_2[i]:
            return False
    return False
```

### Q13

> [!INDICATION]
> Repérer une donnée portée par `self` et une définition introduite par `def` dans la classe.

#### Solution

`adresse_ip` est un **attribut**. Il contient la destination stockée au nœud. `est_vide` est une **méthode**. Elle teste si l’instance représente un arbre vide.

### Q14

> [!INDICATION]
> Relire la convention utilisée pour représenter un arbre vide. Quel attribut contient la valeur choisie comme marqueur ?

#### Solution

Le constructeur attribue une chaîne vide à `adresse_ip` pour représenter l’arbre vide. La méthode renvoie le résultat du test de cette égalité.

```python
def est_vide(self):
    return self.adresse_ip == ''
```

### Q15

> [!INDICATION]
> Suivre une adresse recherchée à partir de la racine. Combien de sous-arbres sont parcourus à partir d’un nœud ? À quoi correspond le nombre d’étapes d’une recherche dans un arbre équilibré ?

#### Solution

À chaque nœud, la comparaison donne la direction de recherche. Une adresse plus petite se cherche à gauche, une adresse plus grande à droite. L’égalité donne la ligne recherchée. Si la recherche atteint un arbre vide, elle a trouvé la position où la nouvelle clé doit être insérée.

La recherche suit donc un seul chemin, dont la longueur est bornée par la hauteur de l’arbre. Pour $n$ entrées, **le coût est logarithmique dans un arbre équilibré**. Dans un arbre dégénéré en chaîne, il peut falloir visiter les $n$ nœuds.

### Q16

> [!INDICATION]
> Repérer les instructions communes aux deux branches et celles qui dépendent de la vacuité du nœud.

> [!INDICATION]
> Le test de vacuité lit l’adresse actuelle. À quel moment faut-il placer ce test par rapport à l’affectation de la nouvelle adresse ?

#### Solution

On crée les deux sous-arbres vides uniquement lorsque l’objet représente initialement un arbre vide. Ensuite, les quatre affectations communes sont exécutées aussi bien pour une insertion que pour une mise à jour.

```python
def modifie(self, adresse_ip, interface, passerelle, cout):
    if self.est_vide():
        self.gauche = Abr('', '', '', 0)
        self.droite = Abr('', '', '', 0)
    self.adresse_ip = adresse_ip
    self.interface = interface
    self.passerelle = passerelle
    self.cout = cout
```

> [!PIEGE]
> Si l’adresse est affectée avant `est_vide()`, un nœud initialement vide peut devenir non vide avant de recevoir ses deux sous-arbres.

### Q17

> [!INDICATION]
> La branche qui suit la ligne 35 descend à gauche. Déterminer l’ordre des arguments de `precede`, puis vérifier le format attendu par cette fonction.

#### Solution

On descend à gauche quand l’adresse recherchée précède celle du nœud courant. Les adresses de la table sont exprimées en décimal. On applique donc `ip_bin` aux deux arguments pour que `precede` les compare en binaire.

```python
elif precede(ip_bin(adresse_ip), ip_bin(self.adresse_ip)):
```

Le test de la ligne 33 traite d’abord le cas de l’arbre vide et celui de l’adresse déjà présente. La branche `else` correspond alors à une adresse recherchée qui suit celle du nœud courant.

## Bilan

- **SQL** — Retrouver le rôle de chaque clause et vérifier le lien clé étrangère–clé primaire avant d’écrire une jointure. Les Q5, Q7 et Q10 combinent respectivement ciblage par identifiant, accès à deux relations et agrégation après filtrage.
- **Files et simulation** — Pour les Q7 à Q10, suivre l’ordre des tâches à priorité égale, compter les transferts et noter la durée restante à chaque bloc. Une insertion stable et un test de fin sur les valeurs négatives ou nulles suffisent à établir le planning.
- **Adressage et routage** — Refaire les Q3 à Q9 en réservant les deux adresses du bloc, en repérant les extrémités du premier saut et en appliquant la métrique demandée à la route entière.
- **Arbres binaires de recherche** — Revoir l’ordre strict, le cas vide et le lien entre forme de l’arbre et coût de recherche. Les Q12 et Q17 associent ces notions à la représentation binaire des adresses.

# Bac général Terminale — NSI (spécialité) — jour 1 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3ba26545b962998b0be405e8e6abe5ab8a8cfa8e#diff-6a38898215fb9f7ef81f5d210b7d9e626b0511f38713242c1dfe67f14c949c4d) |

## Présentation du sujet

L’épreuve du mardi 17 juin 2025 dure **3 h 30**, calculatrice interdite. Les trois exercices indépendants sont obligatoires.

- **Exercice 1 (6 points)** — Inventaire de guitares, clés primaires et étrangères, requêtes SQL sur une puis plusieurs tables.
- **Exercice 2 (6 points)** — Classe `Tache`, file de priorité et planification par blocs de 25 minutes.
- **Exercice 3 (8 points)** — Adressage IPv4, routage RIP et OSPF, comparaison des adresses et recherche dans un arbre binaire.

## Exercice 1 — Partie A

### Q1

#### Solution

**`num_ser` échoue au critère d’unicité d’une clé primaire.** Le numéro `81757532` figure dans deux lignes de l’inventaire, pour la Gibson d’identifiant 4 et la Fender d’identifiant 8.

### Q2

#### Solution

| marque | modele |
| --- | --- |
| Gibson | Les Paul Goldtop |
| Fender | Stratocaster |

### Q3

#### Solution

```sql
SELECT DISTINCT annee
FROM inventaire
WHERE modele = 'Les Paul Standard';
```

### Q4

#### Solution

```sql
SELECT modele
FROM inventaire
WHERE marque = 'Gibson'
ORDER BY annee ASC;
```

### Q5

#### Solution

```sql
UPDATE inventaire
SET annee = 1957
WHERE id = 1;
```

## Exercice 1 — Partie B

### Q6

#### Solution

L’ordre de création est **`marque`, puis `modele`, puis `guitare`**. La clé étrangère `modele.id_marque` référence `marque.id` et la clé étrangère `guitare.id_modele` référence `modele.id`. Cet ordre garantit que chaque table référencée existe dès la déclaration de la clé étrangère.

### Q7

#### Solution

```sql
SELECT guitare.num_ser, guitare.annee
FROM guitare
JOIN modele ON guitare.id_modele = modele.id
WHERE modele.nom = 'Les Paul Standard';
```

### Q8

#### Solution

```sql
DELETE FROM guitare
WHERE id = 3;
```

### Q9

#### Solution

```sql
INSERT INTO marque (id, nom)
VALUES (3, 'BC Rich');

INSERT INTO modele (id, nom, id_marque)
VALUES (5, 'Mockingbird', 3);

INSERT INTO guitare (id, id_modele, annee, num_ser, prix)
VALUES (9, 5, 1992, '92R', 5000);
```

### Q10

#### Solution

```sql
SELECT SUM(guitare.prix)
FROM guitare
JOIN modele ON guitare.id_modele = modele.id
WHERE modele.nom = 'Stratocaster';
```

Sur l’extrait fourni, la somme des deux prix vaut **215 000 €**.

## Exercice 2

### Q1

#### Solution

```python
tache1 = Tache(1, "Répondre aux e-mails", 45)
tache2 = Tache(2, "Ranger ma chambre", 60)
```

### Q2

#### Solution

```python
def avancer(self, n):
    self.duree_restante -= n
```

### Q3

#### Solution

```python
def est_terminee(self):
    return self.duree_restante <= 0
```

### Q4

#### Solution

La tâche 6 s’insère entre les priorités 3 et 1. La tâche 7 s’insère derrière la tâche 3, déjà présente à la priorité 4.

Après l’ajout de la tâche 6, on obtient la file suivante.

```text
[début] (<t3>, 4) (<t1>, 3) (<t2>, 3) (<t6>, 2) (<t4>, 1) (<t5>, 1) [fin]
```

Après l’ajout de la tâche 7, on obtient la file suivante.

```text
[début] (<t3>, 4) (<t7>, 4) (<t1>, 3) (<t2>, 3) (<t6>, 2) (<t4>, 1) (<t5>, 1) [fin]
```

### Q5

#### Solution

`f.defiler()` retire `(<t3>, 4)`. La valeur de `f.defiler()[0]` est donc **l’objet `tache3`**, représenté par `<t3>`.

```text
[début] (<t1>, 3) (<t2>, 3) (<t4>, 1) (<t5>, 1) [fin]
```

### Q6

#### Solution

`f.examiner()` consulte `(<t3>, 4)` en tête. La valeur de `f.examiner()[1]` est **`4`**. Voici le contenu de la file après la consultation.

```text
[début] (<t3>, 4) (<t1>, 3) (<t2>, 3) (<t4>, 1) (<t5>, 1) [fin]
```

### Q7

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

Le premier transfert place avant le nouvel élément toutes les tâches déjà présentes de priorité supérieure ou égale à `p`. Les deux transferts suivants conservent l’ordre des éléments.

### Q8

#### Solution

Les deux premières boucles transfèrent ensemble les $m$ éléments initiaux vers la file auxiliaire. La dernière transfère $m+1$ éléments dans l’autre sens. En supposant les opérations élémentaires sur une file de coût constant, le coût temporel dans le pire des cas est **linéaire en $m$**, soit $\Theta(m)$.

### Q9

#### Solution

À l’issue de chaque bloc, une tâche inachevée est réinsérée derrière les tâches de même priorité. On obtient les **17 blocs** suivants.

| Bloc de 25 min | Tâche |
| ---: | --- |
| 1 | `<t3>` |
| 2 | `<t7>` |
| 3 | `<t3>` |
| 4 | `<t3>` |
| 5 | `<t3>` |
| 6 | `<t1>` |
| 7 | `<t2>` |
| 8 | `<t1>` |
| 9 | `<t2>` |
| 10 | `<t2>` |
| 11 | `<t6>` |
| 12 | `<t6>` |
| 13 | `<t6>` |
| 14 | `<t4>` |
| 15 | `<t5>` |
| 16 | `<t4>` |
| 17 | `<t5>` |

### Q10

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

Chaque tour ajoute à `plan` la tâche effectuée pendant le bloc et réinsère cette tâche avec sa priorité initiale si sa durée restante est positive.

## Exercice 3 — Partie A

### Q1

#### Solution

Les adresses valides sont **(a) `192.168.20.2` et (b) `192.168.20.157`**. Elles appartiennent au réseau `192.168.20.0/24` et sont libres d’après la figure 1. Le dernier octet de (c) dépasse 255 et l’adresse (d) appartient au réseau `192.168.24.0/24`.

### Q2

#### Solution

Avec un masque de 24 bits, l’adresse de diffusion est celle dont les huit bits d’hôte sont à 1. Il s’agit de **`192.168.20.255`**.

### Q3

#### Solution

Le réseau a $2^8$ adresses, dont deux sont réservées. Après installation, quatre adresses utilisables sont prises, une par borne et une par l’interface du routeur 2. Le switch fonctionne sans adresse IP dans le modèle de l’énoncé.

Il reste **250 adresses pour d’autres machines**.

$$\boxed{2^8 - 2 - 4 = 250}$$

### Q4

#### Solution

Avec $b$ bits d’hôte, le bloc contient $2^b$ adresses. Trois bits donnent les huit adresses demandées, réservées comprises. Deux bits n’en donnent que quatre. Le masque a donc une longueur maximale de **29 bits (`/29`)**, car on conserve trois des 32 bits pour les hôtes. Le redimensionnement implique de réattribuer certaines adresses pour réunir les machines dans le même bloc de huit adresses.

## Exercice 3 — Partie B

### Q5

#### Solution

Le réseau `192.168.30.0` est directement connecté au routeur 3. Le réseau `172.16.1.0` relie les routeurs 1 et 4 et s’atteint en un saut depuis le routeur 2 en passant par le routeur 1.

| Réseau destination | Interface de sortie | Prochain routeur | Nombre de sauts |
| --- | --- | --- | ---: |
| `192.168.30.0` | `172.16.4.1` | `172.16.4.2` | 1 |
| `172.16.1.0` | `172.16.3.1` | `172.16.3.2` | 1 |

### Q6

#### Solution

Pour le réseau du siège **`192.168.10.0`**, le trajet 2 → 3 → 4 demande **deux sauts**, comme le trajet 2 → 1 → 4 de la table. La figure 1 donne une seconde égalité de coût pour **`172.16.0.0`**, réseau directement connecté aux routeurs 1 et 3. Il est accessible en **un saut** par chacun des deux routeurs. Les lignes de remplacement, à considérer chacune pour sa destination, sont les suivantes.

| Réseau destination | Interface de sortie | Prochain routeur | Nombre de sauts |
| --- | --- | --- | ---: |
| `192.168.10.0` | `172.16.4.1` | `172.16.4.2` | 2 |
| `172.16.0.0` | `172.16.3.1` | `172.16.3.2` | 1 |

### Q7

#### Solution

Le routeur 1 est relié à Internet. Le routeur 2 transmet donc le paquet au routeur 1 par la liaison `172.16.3.0/24`.

| Réseau destination | Interface de sortie | Prochain routeur |
| --- | --- | --- |
| autre | `172.16.3.1` | `172.16.3.2` |

## Exercice 3 — Partie C

### Q8

#### Solution

Pour un débit $D$ exprimé en bits par seconde, le coût vaut $10^9/D$.

| Type de connexion | Débit (bit/s) | Coût |
| --- | ---: | ---: |
| Ethernet | $10^7$ | 100 |
| Fast Ethernet | $10^8$ | **10** |
| Fibre optique | $10^9$ | **1** |

### Q9

#### Solution

On additionne les coûts des liaisons sur chaque chemin simple de la figure 2.

| Chemin | Somme des coûts | Coût total |
| --- | --- | ---: |
| 1 → 4 | 100 | 100 |
| 1 → 3 → 4 | 100 + 1 | 101 |
| 1 → 2 → 3 → 4 | 10 + 10 + 1 | 21 |

La route de coût minimal est **1 → 2 → 3 → 4**, de coût **21**.

## Exercice 3 — Partie D

### Q10

#### Solution

Les octets 20 et 12 s’écrivent respectivement `00010100` et `00001100` sur huit bits. La fonction renvoie la chaîne suivante.

```text
'11000000.10101000.00010100.00001100'
```

### Q11

#### Solution

La ligne 7 est exécutée **quand les deux chaînes sont identiques**. À chacune des 35 positions, les deux tests `<` et `>` sont alors faux.

### Q12

#### Solution

Les lignes 4, 6 et 7 contiennent respectivement `return True`, `return False` et `return False`.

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

#### Solution

`adresse_ip` est un **attribut** de chaque instance de `Abr` et `est_vide` est une **méthode**.

### Q14

#### Solution

```python
def est_vide(self):
    return self.adresse_ip == ''
```

### Q15

#### Solution

Dans un arbre binaire de recherche, la comparaison de l’adresse cherchée avec celle du nœud courant détermine le seul sous-arbre à parcourir. La recherche suit donc un chemin dont la longueur est au plus de l’ordre de la hauteur de l’arbre. Avec $n$ entrées, le coût est **logarithmique si l’arbre est équilibré**, et peut atteindre un coût linéaire dans un arbre dégénéré.

### Q16

#### Solution

On teste la vacuité avant d’affecter l’adresse IP. La création des sous-arbres vides reste dans le cas où le nœud est initialement vide.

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

### Q17

#### Solution

La ligne 35 teste si l’adresse recherchée précède celle du nœud courant. Les deux adresses décimales sont converties en chaînes binaires avant la comparaison.

```python
elif precede(ip_bin(adresse_ip), ip_bin(self.adresse_ip)):
```

## Bilan

L’exercice SQL mobilise les clés, les jointures et les filtres de sélection ou de mise à jour. La planification repose sur deux propriétés de la file, le tri par priorité et l’ordre d’arrivée à priorité égale. Le réseau combine le calcul d’un bloc d’adresses, la lecture d’un premier saut et la comparaison de chemins selon la métrique choisie. L’ordre des adresses permet enfin de parcourir un seul chemin dans un arbre binaire de recherche.

# Bac général Terminale — NSI (spécialité) — jour 1 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/07bda9d8fe38d22318f20a3b60347469de4ae5de#diff-91bc8764fa61e816a3ae45f9ad4ddbd461d8b2bc299593dd1d0caf40369d1473) |

## Présentation du sujet

Le sujet 23-NSIJ1ME1 du 20 mars 2023 dure 3 h 30 et se traite sans calculatrice. Les trois exercices sont obligatoires. Le premier porte sur les bases relationnelles et SQL (3 points), le deuxième sur le routage IP (3 points) et le troisième sur la programmation objet et la coloration d’une carte en Python (6 points).

## Exercice 1 (3 points)

### Q1

#### Solution

**a.** Une clé primaire **identifie chaque ligne de façon unique**. Quand elle est constituée d’un seul attribut, celui-ci a une valeur renseignée et distincte dans chaque ligne.

**b.** `Commandes.idClient` référence **`Clients.id`** et désigne le client qui a passé la commande. `Commandes.idMeuble` référence **`Meubles.id`** et désigne le meuble commandé. Les deux références garantissent que le client et le meuble désignés figurent dans les relations correspondantes.

**c.** Le schéma est **`Meubles (id, intitule, prix, stock, description)`**. Sa clé primaire est **`id`**. Il n’y a aucune clé étrangère dans cette relation.

### Q2

#### Solution

Les deux lignes dont l’intitulé vaut `'skap'` donnent le résultat suivant.

| id | stock | description |
| --- | --- | --- |
| **62** | **2** | Armoire blanche 3 portes |
| **63** | **3** | Armoire noire 3 portes |

### Q3

#### Solution

```sql
SELECT nom, prenom
FROM Clients
WHERE ville = 'Paris';
```

### Q4

#### Solution

```sql
UPDATE Meubles
SET stock = 50
WHERE id = 98;
```

### Q5

#### Solution

```sql
INSERT INTO Meubles (id, intitule, prix, stock, description)
VALUES (65, 'matta', 95.99, 25, 'Tapis vert à pois rouges');
```

### Q6

#### Solution

La sous-requête sélectionne **les identifiants distincts** des clients ayant commandé à la date demandée. La jointure récupère le nom et le prénom associés à chacun de ces identifiants.

```sql
SELECT Clients.nom, Clients.prenom
FROM Clients
JOIN (
    SELECT DISTINCT idClient
    FROM Commandes
    WHERE date = '30/04/2021'
) AS clients_du_jour ON Clients.id = clients_du_jour.idClient;
```

## Exercice 2 (3 points)

### Q1

#### Solution

Les cycles R1 → R2 → R3 → R1 et R2 → R3 → R4 → R5 → R2 couvrent les six liaisons. Si l’on coupe l’une d’elles, ses deux extrémités restent reliées par le reste d’un cycle. **Le réseau reste connexe** et des routes de remplacement permettent toujours de relier les sites.

### Q2

#### Solution

La ligne `SiteC` des tables indique successivement R3 depuis R2, R4 depuis R3 et R5 depuis R4. Pour R5, SiteC est local. Le trajet est **SiteB → R2 → R3 → R4 → R5 → SiteC**.

### Q3

#### Solution

Depuis R1, les voisins directs sont R2 et R3. R2 dessert SiteB en un saut. R5 et R4 s’atteignent en deux sauts, respectivement par R2 et par R3.

| Destination | Suivant | Nombre de sauts |
| --- | --- | ---: |
| SiteA | Local | 0 |
| SiteB | R2 | 1 |
| SiteC | R2 | 2 |
| SiteD | R3 | 2 |

### Q4

#### Solution

**RIP minimise le nombre de sauts sans tenir compte du débit.** Pour aller de SiteA à SiteC, il choisit R1 → R2 → R5 en deux sauts, ce qui impose de passer par la liaison à faible débit Liaison2. Le chemin R1 → R3 → R4 → R5 évite cette liaison en trois sauts.

### Q5

#### Solution

**a.** Le coût est inversement proportionnel au débit. **Liaison2** a le coût le plus grand, 1 000 000, donc le débit le plus faible.

**b.** Depuis R1, on part par R2 ou par R3. Depuis chacun de ces deux routeurs, il reste deux chemins vers R5 sans répétition. Les raccordements aux sites ont un coût nul.

| Chemin | Somme des coûts | Coût total |
| --- | --- | ---: |
| SiteA → R1 → R2 → R5 → SiteC | 100 000 + 1 000 000 | 1 100 000 |
| SiteA → R1 → R2 → R3 → R4 → R5 → SiteC | 100 000 + 5 + 5 + 10 | 100 020 |
| SiteA → R1 → R3 → R2 → R5 → SiteC | 50 000 + 5 + 1 000 000 | 1 050 005 |
| SiteA → R1 → R3 → R4 → R5 → SiteC | 50 000 + 5 + 10 | **50 015** |

**c.** Tout chemin commençant par R2 coûte au moins 100 000. Par R3, on atteint R2 ou R4 par une seule liaison supplémentaire de coût 5, le plus petit coût d’une liaison entre routeurs. Vers SiteC, le tableau précédent donne le minimum.

| Destination | Suivant | Coût total du chemin |
| --- | --- | ---: |
| SiteA | Local | 0 |
| SiteB | R3 | 50 005 |
| SiteC | R3 | 50 015 |
| SiteD | R3 | 50 005 |

## Exercice 3 (6 points)

### Partie 1

### Q1

#### Solution

`nom`, `tab_voisines`, `tab_couleurs_disponibles` et `couleur_attribuee` sont tous des **attributs** d’une instance de `Region`. Le constructeur les initialise sur `self`.

### Q2

#### Solution

Le paramètre `nom_region` est une **chaîne de caractères** (type `str`), comme l’indique la documentation du constructeur.

### Q3

#### Solution

```python
ge = Region("Grand Est")
```

### Q4

#### Solution

```python
def renvoie_premiere_couleur_disponible(self):
    return self.tab_couleurs_disponibles[0]
```

### Q5

#### Solution

```python
def renvoie_nb_voisines(self):
    return len(self.tab_voisines)
```

### Q6

#### Solution

```python
def est_coloriee(self):
    return self.couleur_attribuee is not None
```

### Q7

#### Solution

```python
def retire_couleur(self, couleur):
    if couleur in self.tab_couleurs_disponibles:
        self.tab_couleurs_disponibles.remove(couleur)
```

### Q8

#### Solution

```python
def est_voisine(self, region):
    for voisine in self.tab_voisines:
        if voisine is region:
            return True
    return False
```

### Partie 2

### Q9

#### Solution

```python
def renvoie_tab_regions_non_coloriees(self):
    regions_non_coloriees = []
    for region in self.tab_regions:
        if not region.est_coloriee():
            regions_non_coloriees.append(region)
    return regions_non_coloriees
```

### Q10

#### Solution

**a.** La méthode renvoie **`None` lorsqu’il ne reste aucune région à colorier**. La liste parcourue est alors vide et `region_max` conserve sa valeur initiale. Avec au moins une région dans la liste, le nombre de voisines du premier élément est supérieur à la valeur initiale `-1`.

**b.** La région renvoyée **est non coloriée** et **possède le plus grand nombre total de voisines parmi les régions non coloriées**. Le test strict `>` conserve la première région rencontrée en cas d’égalité.

### Q11

#### Solution

```python
def colorie(self):
    region = self.renvoie_max()
    while region is not None:
        couleur = region.renvoie_premiere_couleur_disponible()
        region.couleur_attribuee = couleur
        for voisine in region.tab_voisines:
            voisine.retire_couleur(couleur)
        region = self.renvoie_max()
```

Chaque tour attribue une couleur à une région jusque-là non coloriée. La couleur est retirée chez ses voisines. Avec une palette non vide à chaque choix, la boucle se termine et **deux régions voisines portent des couleurs différentes**.

## Bilan

La base relationnelle relie une commande à son client et à son meuble par leurs identifiants. Le routage manuel se lit de proche en proche, RIP minimise les sauts et OSPF la somme des coûts. Le coloriage repose sur la sélection d’une région encore non coloriée et la mise à jour des palettes de ses voisines.

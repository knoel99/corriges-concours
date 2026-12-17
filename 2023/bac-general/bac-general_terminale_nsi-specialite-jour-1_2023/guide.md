# Bac général Terminale — NSI (spécialité) — jour 1 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/07bda9d8fe38d22318f20a3b60347469de4ae5de#diff-8837e8955cdfc93bf7b3eaffb7364c257eddc5703cfdfe8eee05650dcaf45294) |

## Présentation du sujet

Le sujet 23-NSIJ1ME1 du 20 mars 2023 comporte trois exercices obligatoires. L’épreuve dure **3 h 30** et se déroule sans calculatrice.

| Exercice | Points | Travail demandé |
| --- | ---: | --- |
| 1 | 3 | Clés relationnelles, sélection, mise à jour, insertion et jointure SQL. |
| 2 | 3 | Graphe de réseau, tables de routage, métriques de RIP et d’OSPF. |
| 3 | 6 | Méthodes des classes `Region` et `Pays`, coloriage d’une carte. |

Les sélections SQL simples et les premières méthodes de `Region` sont directes. Pour OSPF et le coloriage, garder une trace des étapes au brouillon. On peut prévoir 45 minutes pour chacun des deux premiers exercices, 1 h 45 pour le troisième et 15 minutes de relecture.

## Exercice 1 (3 points)

Une ligne décrit ici un client, un meuble ou une commande. La clé primaire l’identifie dans sa table. Une clé étrangère établit une référence vers une autre ligne.

### Q1

> [!INDICATION]
> Pour identifier une ligne, que se passe-t-il si deux lignes ont la même valeur d’un attribut candidat ?

> [!INDICATION]
> Relever les noms précédés de `#` dans `Commandes` et chercher dans quelle relation les données correspondantes sont décrites. Comparer ensuite les deux armoires pour choisir un identifiant de meuble.

#### Solution

**a.** Lorsqu’une clé primaire est constituée d’un seul attribut, cet attribut a **une valeur renseignée et unique pour chaque ligne**.

**b.** `Commandes.idClient` référence **`Clients.id`**. On peut ainsi associer chaque commande au client qui l’a passée. `Commandes.idMeuble` référence **`Meubles.id`** et permet de retrouver le meuble commandé. Ces contraintes imposent l’existence des enregistrements référencés.

**c.** Le schéma est **`Meubles (id, intitule, prix, stock, description)`**, avec **`id` pour clé primaire** et aucune clé étrangère. Deux meubles distincts portent déjà l’intitulé `'skap'` dans l’extrait, ce qui montre que cet attribut ne suffit pas à les identifier.

### Q2

> [!INDICATION]
> Appliquer d’abord `WHERE` aux lignes du tableau, puis lire les colonnes demandées par `SELECT` pour chaque ligne retenue.

#### Solution

La condition `intitule = 'skap'` sélectionne les deux armoires. On affiche l’identifiant, le stock et la description de chacune, dans l’ordre des colonnes indiqué par `SELECT`.

| id | stock | description |
| --- | --- | --- |
| **62** | **2** | Armoire blanche 3 portes |
| **63** | **3** | Armoire noire 3 portes |

### Q3

> [!INDICATION]
> Distinguer les colonnes à afficher de celle qui permet de vérifier où habite le client.

#### Solution

```sql
SELECT nom, prenom
FROM Clients
WHERE ville = 'Paris';
```

### Q4

> [!INDICATION]
> Dans le gabarit `UPDATE`, repérer la table à modifier, la nouvelle valeur et le critère qui désigne un seul meuble.

#### Solution

Le meuble est identifié par la clé primaire `id`. Le stock final est donné directement par l’énoncé.

```sql
UPDATE Meubles
SET stock = 50
WHERE id = 98;
```

> [!METHODE]
> Dans une mise à jour ciblée, vérifier quelles lignes satisfont `WHERE`. Un test d’égalité entre la clé primaire et une valeur donnée, comme `WHERE id = 98`, sélectionne au plus une ligne.

### Q5

> [!INDICATION]
> Ranger les valeurs dans l’ordre des colonnes de l’insertion. Repérer lesquelles sont des chaînes et lesquelles sont des nombres.

#### Solution

Le prix s’écrit avec un point décimal en SQL. L’intitulé et la description sont entre apostrophes.

```sql
INSERT INTO Meubles (id, intitule, prix, stock, description)
VALUES (65, 'matta', 95.99, 25, 'Tapis vert à pois rouges');
```

### Q6

> [!INDICATION]
> Chercher la table qui contient la date de commande et celle qui contient les deux colonnes à afficher. Quel identifiant relie les lignes de ces deux tables ?

> [!INDICATION]
> Imaginer les lignes obtenues par la jointure lorsqu’un client a passé plusieurs commandes le même jour. À quel niveau faut-il reconnaître qu’il s’agit de la même personne ?

#### Solution

Une jointure sur `Clients.id = Commandes.idClient`, filtrée sur la date, produit une ligne par commande correspondante. Pour obtenir **une ligne par client**, on sélectionne les identifiants distincts dans `Commandes` avant la jointure. La date suit le format textuel `jour/mois/année`.

```sql
SELECT Clients.nom, Clients.prenom
FROM Clients
JOIN (
    SELECT DISTINCT idClient
    FROM Commandes
    WHERE date = '30/04/2021'
) AS clients_du_jour ON Clients.id = clients_du_jour.idClient;
```

Deux clients homonymes ont des identifiants distincts. Chacun apparaît dans le résultat.

## Exercice 2 (3 points)

La table de routage indique le prochain routeur pour une destination donnée. La mention `Local` indique que le site est directement raccordé au routeur. Un saut correspond à un passage d’un routeur au suivant.

Le schéma de la page 4 donne les raccordements de SiteA à R1, de SiteB à R2, de SiteC à R5 et de SiteD à R4. Voici les liaisons entre routeurs, utiles pour comparer les chemins.

| Liaison | Routeurs reliés |
| --- | --- |
| Liaison1 | R1 et R2 |
| Liaison2 | R2 et R5 |
| Liaison3 | R2 et R3 |
| Liaison4 | R1 et R3 |
| Liaison5 | R3 et R4 |
| Liaison6 | R4 et R5 |

### Q1

> [!INDICATION]
> Choisir une liaison du dessin et chercher comment relier ses deux extrémités après sa coupure. Quelle forme du graphe permet de réutiliser cet argument pour plusieurs liaisons ?

#### Solution

Le cycle R1 → R2 → R3 → R1 contient les liaisons 1, 3 et 4. Le cycle R2 → R3 → R4 → R5 → R2 contient les liaisons 2, 3, 5 et 6. Ainsi, chaque liaison appartient à au moins un cycle. Si elle est coupée, le reste du cycle offre un détour entre ses extrémités. **Les sites restent reliés**, avec des tables de routage adaptées à la coupure.

### Q2

> [!INDICATION]
> Partir du routeur raccordé à SiteB. À chaque étape, lire la même destination jusqu’à atteindre une ligne qui indique `Local`.

#### Solution

SiteB envoie le paquet à R2. On consulte la ligne `SiteC` dans chaque table visitée.

| Routeur actuel | Suivant pour SiteC |
| --- | --- |
| R2 | R3 |
| R3 | R4 |
| R4 | R5 |
| R5 | Local |

Le chemin suivi est **SiteB → R2 → R3 → R4 → R5 → SiteC**.

> [!METHODE]
> Lorsqu’on suit une table de routage, la destination reste fixe de bout en bout. C’est le routeur dont on consulte la table qui change à chaque saut.

### Q3

> [!INDICATION]
> Depuis R1, relever les routeurs accessibles directement, puis ceux accessibles en deux sauts. Relier chaque site à son routeur de raccordement.

#### Solution

Conformément à la ligne fournie pour SiteA, on compte les liaisons entre routeurs. R2 et R3 se trouvent à un saut de R1. De ces deux routeurs, R2 atteint directement R5 et R3 atteint directement R4. Les routes minimales vers SiteC et SiteD utilisent donc chacune deux sauts.

| Destination | Suivant | Nombre de sauts |
| --- | --- | ---: |
| SiteA | Local | 0 |
| SiteB | R2 | 1 |
| SiteC | R2 | 2 |
| SiteD | R3 | 2 |

### Q4

> [!INDICATION]
> Comparer un trajet court qui utilise Liaison2 et un détour qui l’évite. Quelle mesure RIP utilise-t-il pour les départager ?

#### Solution

**RIP compare les chemins par leur nombre de sauts.** De R1 à R5, il retient R1 → R2 → R5 en deux sauts, avec la liaison à faible débit Liaison2. Le chemin R1 → R3 → R4 → R5 évite cette liaison en trois sauts. RIP peut ainsi retenir un trajet dont une liaison limite fortement le débit.

### Q5

> [!INDICATION]
> Observer comment varie le coût d’une liaison quand son débit diminue.

> [!INDICATION]
> Pour énumérer les chemins vers SiteC, traiter séparément les deux choix du premier saut. À chaque étape, écarter les routeurs déjà parcourus.

> [!INDICATION]
> Pour la dernière table, chercher le plus petit coût vers le routeur de chaque site, puis noter le premier relais du chemin retenu.

#### Solution

**a.** La formule de l’énoncé donne le débit à partir du coût.

$$
D = \frac{10^{10}}{\text{coût}}
$$

**Liaison2** a le débit le plus faible car elle a le coût le plus élevé, soit 1 000 000. Son débit vaut 10 000 bit/s.

**b.** En partant par R2, on peut atteindre R5 directement ou passer par R3 puis R4. En partant par R3, on peut atteindre R5 en passant par R2 ou par R4. Cela donne quatre chemins, les liaisons entre les sites et leurs routeurs ayant un coût nul.

| Chemin | Somme des coûts | Coût total |
| --- | --- | ---: |
| SiteA → R1 → R2 → R5 → SiteC | 100 000 + 1 000 000 | 1 100 000 |
| SiteA → R1 → R2 → R3 → R4 → R5 → SiteC | 100 000 + 5 + 5 + 10 | 100 020 |
| SiteA → R1 → R3 → R2 → R5 → SiteC | 50 000 + 5 + 1 000 000 | 1 050 005 |
| SiteA → R1 → R3 → R4 → R5 → SiteC | 50 000 + 5 + 10 | **50 015** |

**c.** Un chemin commençant par R2 a un coût d’au moins 100 000 dès son premier saut. Un chemin commençant par R3 part d’un coût de 50 000. Depuis R3, il suffit d’ajouter la liaison de coût 5 vers R2 pour SiteB ou vers R4 pour SiteD. Dans les deux cas, 5 est le coût minimal d’un saut supplémentaire. Pour SiteC, on reprend le chemin de coût minimal trouvé en **b**.

| Destination | Suivant | Coût total du chemin |
| --- | --- | ---: |
| SiteA | Local | 0 |
| SiteB | R3 | 50 005 |
| SiteC | R3 | 50 015 |
| SiteD | R3 | 50 005 |

## Exercice 3 (6 points)

Chaque région est un sommet du graphe. Une arête représente une frontière commune. Chaque instance de la classe `Region` donne accès aux voisines et aux couleurs de sa région.

### Partie 1

Dans une méthode, `self` désigne l’instance sur laquelle on agit.

### Q1

> [!INDICATION]
> Observer ce que le constructeur initialise en écrivant `self.nom_du_champ`. Comparer cette syntaxe avec celle d’une définition qui commence par `def`.

#### Solution

`nom`, `tab_voisines`, `tab_couleurs_disponibles` et `couleur_attribuee` sont les quatre **attributs** initialisés dans `__init__`. La syntaxe `self.nom` donne accès à l’attribut `nom` de l’instance courante. Pour chacune des régions créées, le constructeur donne un nom et construit des listes propres à cette instance.

### Q2

> [!INDICATION]
> Lire la ligne de documentation consacrée à `nom_region` dans `__init__`.

#### Solution

`nom_region` est de type **`str`**, c’est-à-dire une chaîne de caractères. Il sert à renseigner l’attribut `nom` de la région.

### Q3

> [!INDICATION]
> Repérer le nom de la classe, l’argument à transmettre à sa création et le nom de la variable qui doit désigner l’objet.

#### Solution

```python
ge = Region("Grand Est")
```

### Q4

> [!INDICATION]
> Quel indice désigne le premier élément dans une liste Python ? Quel attribut contient la liste à consulter ?

#### Solution

La palette est supposée non vide, donc son élément d’indice `0` existe.

```python
def renvoie_premiere_couleur_disponible(self):
    return self.tab_couleurs_disponibles[0]
```

### Q5

> [!INDICATION]
> Chercher la liste qui contient toutes les voisines de l’objet, puis la fonction du rappel qui compte les éléments d’une liste.

#### Solution

Le nombre de voisines est la longueur de la liste, qui vaut zéro pour une région isolée.

```python
def renvoie_nb_voisines(self):
    return len(self.tab_voisines)
```

### Q6

> [!INDICATION]
> Revenir à la valeur initiale de `couleur_attribuee`. Une comparaison avec cette valeur peut servir directement de résultat booléen.

#### Solution

L’affectation d’une couleur remplace `None` par une chaîne et rend le test vrai.

```python
def est_coloriee(self):
    return self.couleur_attribuee is not None
```

### Q7

> [!INDICATION]
> Relire ce que fait `remove` si la valeur est absente. Quel test peut protéger cet appel ?

#### Solution

Le test `in` vérifie la présence de la couleur avant l’appel de `remove`. Lorsque la couleur est présente, la méthode modifie la palette en place. Les appels successifs pour une même couleur sont donc possibles.

```python
def retire_couleur(self, couleur):
    if couleur in self.tab_couleurs_disponibles:
        self.tab_couleurs_disponibles.remove(couleur)
```

### Q8

> [!INDICATION]
> Parcourir les objets de `tab_voisines` pour chercher celui reçu en argument. À quel moment peut-on conclure que la recherche a échoué ?

#### Solution

Dans la liste, on cherche une référence au même objet `Region` que celui reçu en paramètre. Le test `is` compare cette identité.

```python
def est_voisine(self, region):
    for voisine in self.tab_voisines:
        if voisine is region:
            return True
    return False
```

Le retour `True` arrête la recherche dès qu’une voisine correspond. Le retour `False` arrive après avoir examiné toute la liste, y compris lorsque celle-ci est vide.

### Partie 2

`Pays` regroupe les objets `Region`. On sélectionne les régions qui attendent une couleur, puis on les traite une à une.

### Q9

> [!INDICATION]
> Créer une liste résultat et parcourir les régions du pays. Utiliser la méthode qui lit l’état de coloriage de chacune.

#### Solution

Le parcours conserve l’ordre de `tab_regions`. Cette propriété détermine ensuite le choix en cas d’égalité dans `renvoie_max`.

```python
def renvoie_tab_regions_non_coloriees(self):
    regions_non_coloriees = []
    for region in self.tab_regions:
        if not region.est_coloriee():
            regions_non_coloriees.append(region)
    return regions_non_coloriees
```

### Q10

> [!INDICATION]
> Suivre `region_max` et `nb_voisines_max` dans deux cas. Commencer par une liste vide, puis prendre deux régions non coloriées ayant le même nombre de voisines.

#### Solution

**a.** La méthode renvoie **`None` si aucune région ne reste à colorier**, y compris pour un pays dont la liste de régions est vide. La boucle ne s’exécute alors pas et `region_max` reste à `None`. Dès qu’une région est parcourue, même isolée, son nombre de voisines atteint au moins zéro et dépasse la valeur initiale `-1`.

**b.** La région renvoyée **est non coloriée** et **possède le plus grand nombre de voisines parmi les régions non coloriées**. Ce nombre compte toutes ses voisines, y compris celles déjà coloriées. Si plusieurs régions sont à égalité, la première est gardée car le test de la ligne 5 est strict.

### Q11

> [!INDICATION]
> Repérer dans l’énoncé les étapes qui se répètent et celle qui fournit la prochaine région à traiter.

> [!INDICATION]
> Quel résultat de `renvoie_max()` indique qu’il faut sortir de la boucle ? Quelle méthode de `Region` permet de mettre à jour la palette de chaque voisine ?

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

`retire_couleur` fait déjà le test de présence. Lorsque deux régions sont voisines, la première à recevoir une couleur la retire de la palette de la seconde. La seconde reçoit donc une couleur différente. La preuve suppose que la palette est non vide au moment de chaque choix, comme dans la partie 1.

Chaque tour réduit d’une unité le nombre de régions non coloriées. Après la dernière attribution, `renvoie_max()` renvoie `None` et **la boucle s’arrête avec toutes les régions coloriées**.

> [!PIEGE]
> Ce choix glouton peut utiliser davantage de couleurs que le minimum. Sur le cycle A → B → C → D → E → F → A, chaque région a deux voisines. Dans l’ordre A, D, B, E, C, F, l’algorithme attribue rouge, rouge, vert, vert, bleu, bleu. Une alternance le long du cycle utilise deux couleurs.

## Bilan

- En SQL, partir de ce que représente chaque ligne. Choisir la clé de jointure, puis vérifier si plusieurs lignes de la table jointe peuvent correspondre à la même personne.
- En routage, dresser un petit tableau des chemins candidats avec leur premier relais et la métrique du protocole. Le trajet de coût minimal peut passer par plus de routeurs que celui qui minimise les sauts.
- En programmation objet, suivre l’état de chaque instance. Pour les méthodes de parcours, tester une liste vide et une correspondance située en fin de liste. Pour une boucle de coloriage, expliquer ce qui change à chaque tour et pourquoi il reste moins de régions à traiter.

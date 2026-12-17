# Bac général Terminale — NSI (spécialité) — jour 2 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/d9837e7847bfc08c4a4de6f9e4fe0a2b055049a7#diff-920ec1d94596a22cd879aaef32edb473699bf4075ed541ff679a234bfc980cfa) |

## Présentation du sujet

L’épreuve du 20 juin 2024 dure 3 h 30, sans calculatrice. Il faut traiter les trois exercices indépendants. Le premier examine les liens entre tables, les requêtes SQL et l’échange d’une clé de session. Dans le deuxième, le choix des marchandises illustre la différence entre une décision locale et la recherche d’un optimum. Le troisième passe des objets Python à l’énumération des chemins dans un graphe pondéré, puis interroge le choix du poids des arêtes.

Les lectures de tables de l’exercice 1 et les premières questions sur les classes des exercices 2 et 3 se traitent rapidement. La récursion du chargement et la construction des chemins demandent davantage de temps. Sur les 210 minutes, une répartition possible est de consacrer 55 minutes à chacun des deux premiers exercices, 80 minutes au troisième et 20 minutes à la relecture. En cas de blocage, lire une indication, reprendre la question au brouillon, puis comparer avec la solution.

## Exercice 1 (6 points)

## Partie A — Bases de données

**Rappel de cours**

Une clé primaire identifie une ligne de manière unique. Une clé étrangère impose qu’une valeur fasse référence à une ligne existante dans la table cible. Dans une requête, `JOIN ... ON ...` associe les lignes en comparant les attributs indiqués. `WHERE` filtre les lignes et `SELECT` choisit les colonnes du résultat.

### Q1

> [!INDICATION]
> Imaginer que Bob possède deux albums du même groupe. L’attribut proposé distingue-t-il leurs deux lignes ?

#### Solution

**`Nom_artiste` ne convient pas comme clé primaire de `CD`.** Deux albums d’un même artiste donnent deux lignes avec la même valeur de cet attribut. La clé primaire doit distinguer ces deux lignes. L’identifiant d’album répond à cette contrainte.

> [!METHODE]
> Pour juger un choix de clé, examiner les données que la base doit pouvoir enregistrer. L’unicité observée dans un petit extrait peut disparaître à la prochaine insertion.

### Q2

> [!INDICATION]
> Repérer dans la table lue par `FROM` les lignes qui satisfont `WHERE`, puis relever la colonne demandée.

#### Solution

Après filtrage sur `Pays`, la colonne `Nom_artiste` contient **Nightwish** et **The Rasmus**. En l’absence de clause `ORDER BY`, l’ordre d’affichage est libre.

### Q3

> [!INDICATION]
> Associer chaque album à son artiste. Dans quelle table figure le style et dans quelle table figure l’année ?

> [!INDICATION]
> Écrire une ligne de résultat par album retenu en utilisant l’état initial de la base.

#### Solution

La jointure par `Nom_artiste` donne accès au style de chacun des albums. Il reste trois lignes après le filtre.

| Artiste | Album | Année dans l’extrait |
| --- | --- | ---: |
| Metallica | Master of Puppets | 1986 |
| Nightwish | Wishmaster | 2001 |
| Iron Maiden | Somewhere in Time | 1986 |

La colonne `Annee` contient donc **1986, 2001 et 1986**, dans l’ordre de lecture de l’extrait. SQL conserve les deux lignes portant 1986 en l’absence de `DISTINCT`. La modification de l’année de *Wishmaster* intervient à la question suivante.

### Q4

> [!INDICATION]
> Repérer la colonne à modifier et l’identifiant qui sélectionne exactement l’album concerné.

#### Solution

*Wishmaster* porte l’identifiant **4**. La clause `WHERE` sélectionne sa ligne et `SET` lui affecte la valeur 2000 dans la colonne `Annee`.

```sql
UPDATE CD
SET Annee = 2000
WHERE id_album = 4;
```

> [!METHODE]
> Avant une mise à jour, on peut tester le filtre avec un `SELECT`. Sans filtre, `UPDATE` modifie toutes les lignes de la table.

### Q5

> [!INDICATION]
> Localiser le titre, le style et le numéro d’étagère. Par quels attributs peut-on les réunir ?

> [!INDICATION]
> Préparer une jointure par lien entre tables, puis combiner les deux conditions de filtrage.

#### Solution

Le titre vient de `CD`. Pour obtenir le style, on joint `Artiste` à `CD` sur le nom de l’artiste. Pour obtenir l’étagère, on joint `Rangement` à `CD` sur l’identifiant de l’album. On retient les lignes où les deux critères sont satisfaits.

```sql
SELECT CD.Titre_album
FROM CD
JOIN Artiste ON CD.Nom_artiste = Artiste.Nom_artiste
JOIN Rangement ON CD.id_album = Rangement.id_album
WHERE Artiste.Style = 'Metal'
  AND Rangement.Numero_etagere = 1;
```

Dans l’extrait, l’étagère 1 contient les albums d’Eminem et de Foo Fighters, classés respectivement Rap et Rock. La requête y renvoie donc **zéro ligne**.

### Q6

> [!INDICATION]
> Avant chaque suppression, vérifier si une ligne encore présente dans une autre table référence celle à effacer.

> [!INDICATION]
> Dessiner les deux références sous forme de flèches et repérer dans quel ordre elles peuvent disparaître.

#### Solution

La ligne de rangement référence l’album *Dead Letters* et la ligne de l’album référence The Rasmus. L’intégrité des références impose donc l’ordre **`Rangement` → `CD` → `Artiste`** pour ces suppressions. Après la suppression du rangement, on peut effacer l’album. Bob ne possédant aucun autre album de ce groupe, la suppression de son dernier album permet d’effacer l’artiste.

La requête demandée vise la ligne de `CD` dont `id_album` vaut 5.

```sql
DELETE FROM CD
WHERE id_album = 5;
```

## Partie B — Sécurisation

**Rappel de cours**

Le chiffrement produit un message chiffré à partir d’un message lisible et d’une clé. Le déchiffrement retrouve le message avec la clé appropriée. Une clé de session sert aux échanges d’une connexion donnée. Il faut d’abord que les deux correspondants puissent en disposer.

### Q7

> [!INDICATION]
> Comparer les clés dont disposent la personne qui envoie le message et celle qui doit le retrouver.

#### Solution

Dans un chiffrement symétrique, l’expéditeur et le destinataire utilisent **la même clé secrète**. Le premier s’en sert pour chiffrer le message et le second pour retrouver le message à partir du résultat chiffré. La difficulté posée ici est de faire parvenir cette clé commune au client.

### Q8

> [!INDICATION]
> Parmi les clés du destinataire, à laquelle l’expéditeur peut-il avoir accès ? Quelle opération peut-il effectuer avec cette clé ?

#### Solution

Le destinataire dispose d’une paire constituée d’une **clé publique** et d’une **clé privée**. Une personne qui veut lui envoyer un message peut utiliser la clé publique pour le chiffrer. La clé privée correspondante est nécessaire pour déchiffrer ce message et reste en possession du destinataire.

### Q9

> [!INDICATION]
> Considérer la clé de session comme le message à transmettre. Qui en est le destinataire ?

> [!INDICATION]
> Utiliser la paire de clés du destinataire en distinguant ce que le serveur connaît et ce que le client garde secret.

#### Solution

1. Le serveur prend `C` comme donnée à transmettre et **la chiffre avec la clé publique de Bob**, qu’il connaît d’après l’énoncé.
2. Il envoie la valeur chiffrée à l’ordinateur de Bob. Bob utilise **sa clé privée** pour retrouver `C`. Cette clé privée est en sa seule possession.
3. Les deux correspondants utilisent ensuite **`C` comme clé symétrique** pour les messages de cette connexion.

## Exercice 2 (6 points)

## Partie A — Quelques outils

**Rappel de cours**

Une instance possède ses propres attributs. Dans une méthode, `self` désigne l’instance sur laquelle elle est appelée. Python appelle `__init__` pour initialiser l’objet au moment de sa création. Une assertion vérifie une condition et déclenche `AssertionError` lorsqu’elle est fausse.

### Q1

> [!INDICATION]
> Vérifier la condition sur `v` avant d’enregistrer les paramètres dans les attributs de `self`.

#### Solution

```python
class Marchandise:
    def __init__(self, p: int, v: int) -> None:
        assert v > 0
        self.prix = p
        self.volume = v
```

Avec `assert v > 0`, le volume nul et les volumes négatifs déclenchent l’exception. Lorsque la condition est vraie, le prix et le volume deviennent les deux attributs de l’objet.

> [!PIEGE]
> L’expression `Marchandise(p, v)` fournit l’objet à l’appelant. La méthode `__init__` a pour rôle de l’initialiser et son retour est `None`. L’annotation de retour du gabarit est corrigée en conséquence.

### Q2

> [!INDICATION]
> Relire l’ordre des paramètres `p` et `v` dans la définition de la classe.

#### Solution

Le prix de 20 € occupe le premier argument et le volume de 7 L le second. La variable `m1` désigne l’instance ainsi créée.

```python
m1 = Marchandise(20, 7)
```

### Q3

> [!INDICATION]
> Récupérer les deux attributs de l’instance et choisir l’opération qui donne un prix par litre.

#### Solution

Dans la classe `Marchandise`, on ajoute la méthode suivante.

```python
    def ratio(self) -> float:
        return self.prix / self.volume
```

L’opérateur `/` donne un flottant. La condition vérifiée par le constructeur assure un dénominateur positif.

### Q4

> [!INDICATION]
> Déterminer le total initial, puis l’attribut à ajouter pour chaque objet rencontré.

#### Solution

```python
def prixListe(tab: list) -> int:
    total = 0
    for marchandise in tab:
        total += marchandise.prix
    return total
```

Après chaque tour de boucle, `total` est la somme des prix des objets déjà parcourus. À la fin, la somme porte sur tout le tableau. Pour un tableau vide, la fonction renvoie l’entier 0.

## Partie B — Première approche de rangement

Le tri classe les objets selon leur prix par litre. Le chargement suit ensuite cet ordre en actualisant la capacité après chaque ajout.

### Q5

> [!INDICATION]
> Classer les combinaisons par nombre de marchandises. Vérifier la limite de volume avant de comparer les prix.

> [!INDICATION]
> Calculer une borne pour les chargements d’au moins trois marchandises à partir des trois plus petits volumes.

#### Solution

Les volumes 20 L, 40 L et 50 L sont les trois plus faibles. Leur somme vaut 110 L, ce qui exclut les chargements de trois marchandises ou plus. Parmi les six paires, seules celles formées des marchandises 2 et 3, puis 2 et 4, dépassent la capacité. Toutes les marchandises sont transportables seules.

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

Les marchandises **1 et 2** rapportent le prix maximal de **250 €**. Les 10 L libres sont compatibles avec l’objectif, qui maximise le prix sous une contrainte de volume.

### Q6

> [!INDICATION]
> Chercher le qualificatif d’une stratégie qui suit une priorité locale à chaque choix de chargement.

#### Solution

**Glouton.**

### Q7

> [!INDICATION]
> À l’itération `i`, la partie à gauche de la marchandise à insérer est déjà triée. Quels objets de cette partie doivent reculer d’une case ?

> [!INDICATION]
> Tester la validité de `j` avant d’accéder à `tab[j]`. Repérer la case où placer la marchandise lorsque les décalages s’arrêtent.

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

On garde `tab[i]` dans `marchandise` pendant les décalages. Tant que le ratio de cette marchandise est supérieur à celui de l’objet situé en `j`, cet objet se décale à droite. Dans le préfixe jusqu’à `i`, l’insertion en `j + 1` laisse les ratios supérieurs ou égaux à gauche et les ratios plus faibles à droite.

> [!PIEGE]
> En Python, `tab[-1]` désigne le dernier élément. Le test `j >= 0` en tête de la conjonction empêche la recherche de revenir par cet indice lorsque le début du tableau est atteint.

### Q8

> [!INDICATION]
> Nommer le tri d’après l’opération répétée. Pour en évaluer le coût maximal, imaginer que chaque objet doive traverser tout le préfixe.

#### Solution

**Tri par insertion. Coût temporel quadratique dans le pire des cas.**

> [!METHODE]
> Pour retrouver cet ordre de grandeur, prendre des ratios initialement strictement croissants. Le tri décroissant décale un élément à la première insertion, deux à la deuxième, et ainsi de suite jusqu’à `n - 1`.

### Q9

> [!INDICATION]
> Après le tri, quel test autorise une mise à jour du chargement et de la place restante ?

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

À chaque tour, `volume` est la capacité encore disponible. Si l’objet tient, on l’ajoute au chargement et on soustrait son volume. S’il est trop grand, la boucle poursuit l’examen des objets suivants. L’appel à `tri` réordonne le tableau fourni.

Sur les quatre marchandises du sujet, il reste 60 L après l’ajout de la marchandise 3. Les 70 L de la marchandise 2 dépassent ce volume. La marchandise 1 est ensuite chargée et il reste 40 L, ce qui écarte la marchandise 4. Le chargement glouton vaut **200 €**.

## Partie C — Rangement optimisé par récursivité

### Q10

> [!INDICATION]
> Repérer ce qui change à chaque appel récursif et ce qu’il faut renvoyer quand il ne reste aucun objet.

> [!INDICATION]
> Si l’objet tient, distinguer les chargements qui le prennent de ceux qui le laissent. Dans quelle famille le volume disponible change-t-il ?

> [!INDICATION]
> Comparer les chargements complets de chaque branche, en tenant compte du prix de l’objet éventuellement ajouté.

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

Dans le gabarit, `option1` exclut l’objet courant et `option2` l’inclut. Les deux appels passent à l’indice `i + 1`. Dans la branche qui inclut l’objet, on réserve son volume avant de chercher le meilleur complément. Si l’objet est trop volumineux, seule la branche qui l’exclut est réalisable.

Le cas de base renvoie le seul chargement possible une fois le tableau épuisé, la liste vide. Si l’objet tient dans le volume restant, on compare les prix des meilleurs chargements avec et sans cet objet. En cas d’égalité, le code retient `option2`, qui atteint également le maximum. Sur les marchandises de la Q5, l’appel avec une capacité de 100 L et l’indice 0 retrouve le chargement des marchandises 1 et 2.

> [!METHODE]
> Pour écrire une recherche récursive de ce type, donner un sens précis à chaque paramètre. Ici, l’indice délimite les objets encore utilisables et le volume borne les solutions possibles.

## Exercice 3 (8 points)

## Partie A — Analyse des classes Piste et Domaine

`Domaine` conserve une liste d’instances de `Piste`. Une boucle sur `get_pistes()` permet de les consulter ou de modifier leurs attributs.

### Q1

> [!INDICATION]
> Repérer les affectations de la forme `self.attribut = ...` dans le constructeur, puis examiner les valeurs fournies dans l’annexe.

#### Solution

| Attribut | Type pour les données de l’annexe |
| --- | --- |
| `nom` | Chaîne de caractères (`str`) |
| `denivele` | Entier (`int`) |
| `longueur` | Nombre en kilomètres, généralement flottant (`float`), entier (`int`) pour la valeur `3` de Vincendières |
| `couleur` | Chaîne de caractères (`str`) |
| `ouverte` | Booléen (`bool`) |

La longueur représente une distance réelle. Le constructeur garde le type de la valeur fournie. La piste Vincendières reçoit le littéral entier `3` et la piste Aveyrole le littéral flottant `9.2`. Les dénivelés sont donnés par des littéraux entiers. Lors de l’initialisation, `couleur` reçoit une chaîne vide et `ouverte` reçoit `True`.

### Q2

> [!INDICATION]
> Ranger les bornes de la plus haute à la plus basse et examiner les cas où le dénivelé vaut exactement l’une d’elles.

#### Solution

On complète `set_couleur` dans la classe `Piste`.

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

Les branches sont exclusives. Au moment du test à 70 m, le dénivelé est déjà inférieur à 100 m. Au moment du test à 40 m, il est déjà inférieur à 70 m. Les bornes 100 m, 70 m et 40 m donnent respectivement les couleurs **noire**, **rouge** et **bleue**.

### Q3

> [!INDICATION]
> Suivre l’attribut renvoyé par `get_pistes` depuis sa création dans `Domaine` jusqu’aux appels à `ajouter_piste`.

#### Solution

`self.pistes` est initialisée avec une liste vide. Chaque appel à `ajouter_piste` construit un objet avec `Piste(...)` et l’ajoute à la liste. `get_pistes()` renvoie donc cette **liste d’objets `Piste`**, ce qui correspond à la **proposition D**.

### Q4

> [!INDICATION]
> Pour chaque élément de `get_pistes()`, quelle méthode permet de vérifier la couleur ? Quel attribut de ce même élément faut-il modifier ?

#### Solution

Les couleurs ont été attribuées par la boucle de l’énoncé. On peut donc tester la couleur de chaque objet et fermer directement les pistes concernées.

```python
for piste in lievre_blanc.get_pistes():
    if piste.get_couleur() == "verte":
        piste.ouverte = False
```

D’après les dénivelés de l’annexe, les pistes fermées sont **Verneys**, **Esseillon** et **Hermine**.

### Q5

> [!INDICATION]
> Distinguer la propriété qui sélectionne les pistes de la valeur à ajouter au résultat. Vérifier aussi l’ordre des arguments dans l’exemple.

#### Solution

On reçoit d’abord la liste d’objets `Piste`, puis la couleur recherchée, comme dans l’appel du sujet. On ajoute à la liste résultat le nom de chacune des pistes qui satisfont le test.

```python
def pistes_de_couleur(lst, couleur):
    noms = []
    for piste in lst:
        if piste.get_couleur() == couleur:
            noms.append(piste.get_nom())
    return noms
```

Pour `pistes_de_couleur(lievre_blanc.get_pistes(), 'noire')`, les dénivelés de 310 m, 145 m et 200 m donnent **`['Petit Bonheur', 'Forêt', 'Duvallon']`**, dans l’ordre d’insertion des pistes.

### Q6

> [!INDICATION]
> Les éléments de `L` sont des chaînes. Comment retrouver, parmi les objets de la liste du domaine, celui dont il faut ajouter la longueur ?

> [!INDICATION]
> Après les deux boucles, comparer le total au seuil en tenant compte de la précision des longueurs et de l’inégalité donnée dans la spécification.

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

La boucle interne ajoute la longueur de la piste qui correspond à chaque occurrence d’un nom. Les longueurs sont données au dixième de kilomètre. Arrondir le total au dixième avant le test empêche une erreur d’addition en flottants de faire franchir le seuil à un total de 21,1 km. Le test final est strict, conformément à la spécification de la fonction.

Avec le nom de l’annexe **`'Château enneigé'`**, le premier entraînement totalise 2,5 km, 10,7 km, 5,5 km et 6,8 km, soit **25,5 km**. Le résultat est `True`. Le second entraînement totalise 1,8 km, 10,1 km et 3,4 km, soit **15,3 km**. Il donne `False`.

> [!PIEGE]
> La comparaison de chaînes tient compte des accents. Avec `'Chateau enneigé'` tel que donné dans l’exemple, la piste de 10,7 km est omise et le premier total tombe à 14,8 km. L’appel ainsi écrit donne `False`.

## Partie B — Recherche par force brute

**Rappel de cours**

Dans un graphe pondéré, chaque arête porte un poids. Ici les clés de `G` sont les sommets et `G[s]` associe à chaque voisin de `s` la longueur de leur piste commune. La longueur d’un chemin est la somme des poids des arêtes successives. Les longueurs étant positives, supprimer une boucle raccourcit un trajet. Il suffit donc d’examiner les chemins sans sommet répété pour rechercher la distance minimale.

### Q7

> [!INDICATION]
> Accéder d’abord au dictionnaire interne du sommet de départ. Quelle clé y désigne le sommet d’arrivée ?

#### Solution

```python
print(domaine["E"]["F"])
```

`domaine["E"]` donne les voisins de E associés à leurs distances. La clé `"F"` dans ce dictionnaire donne la valeur affichée **10.1**, en kilomètres.

### Q8

> [!INDICATION]
> Dans `G[s]`, distinguer les voisins des poids des arêtes. Quelle partie du dictionnaire faut-il convertir en liste ?

#### Solution

```python
def voisins(G, s):
    return list(G[s].keys())
```

`G[s].keys()` donne accès aux noms des sommets adjacents à `s` et `list` produit la liste demandée. Avec `s = "B"`, les clés, dans l’ordre du dictionnaire fourni, donnent **`['C', 'D', 'E', 'F']`**.

### Q9

> [!INDICATION]
> La boucle commence à l’indice 1. Quel sommet précède alors le premier sommet visité par la boucle ?

> [!INDICATION]
> À chaque itération, ajouter le poids reliant deux sommets consécutifs, puis préparer le départ de l’arête suivante.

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

Pour `['B', 'E', 'F', 'H']`, le sommet précédent vaut initialement B. Les arêtes ajoutées successivement relient B à E, E à F et F à H. Le total est **15,3 km**. Un chemin réduit à un sommet correspond à une boucle vide et sa longueur vaut 0.

### Q10

> [!INDICATION]
> Repérer l’instruction qui relance la fonction. Qu’est-ce qui change entre les deux appels ?

#### Solution

À la ligne 7, `parcours` appelle **`parcours`** en prenant pour nouveau départ le voisin retenu et pour chemin le chemin prolongé. Par exemple, après le passage de D à C, le chemin contient déjà D et C. L’appel suivant peut essayer B, E et G parmi les voisins de C. Au bout d’une branche, lorsque tous les voisins figurent déjà dans le chemin, l’appel n’en déclenche aucun autre. Le nombre fini de sommets garantit l’arrêt.

### Q11

> [!INDICATION]
> Après l’énumération, examiner les extrémités des chemins pour construire la liste à renvoyer.

> [!INDICATION]
> Comment savoir si un chemin complet a déjà été retenu ? Examiner aussi la durée de vie de la liste donnée par défaut à `parcours`.

#### Solution

Dans la fonction de l’énoncé, le paramètre `lst_chemins = []` crée une liste réutilisée par les appels qui omettent cet argument. Des chemins issus d’un appel précédent peuvent ainsi se retrouver parmi les résultats du suivant. Pour une recherche indépendante à chaque appel initial, on crée une liste dans le corps de la fonction et on la transmet de niveau en niveau.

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

La liste `chemins` ne retient que les chemins avec les extrémités demandées. Le test d’appartenance compare les listes de sommets, ce qui laisse un seul exemplaire de chaque chemin dans l’ordre de découverte. Le cas d’un trajet d’un sommet à lui-même donne le chemin réduit à ce sommet.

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

> [!PIEGE]
> Dans le gabarit de `parcours`, l’appel récursif omet aussi `lst_chemins`. Pour corriger le partage entre recherches, il faut à la fois créer un accumulateur par recherche et passer cet accumulateur dans chaque appel récursif.

### Q12

> [!INDICATION]
> Avant la boucle, choisir un premier chemin candidat. Quelle valeur calculer pour initialiser la comparaison ?

> [!INDICATION]
> Maintenir ensemble le chemin retenu et sa longueur. Quand faut-il mettre à jour ces deux valeurs ?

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

Après chaque tour, `minimum` est la plus petite longueur calculée et `chemin_plus_court` est un chemin qui l’atteint. Si deux longueurs calculées sont égales, le premier chemin reste retenu. La garde initiale renvoie `[]` si aucun chemin ne relie les deux sommets.

L’énumération à partir du dictionnaire donne 58 chemins simples de D à A. Les trois premiers par longueur croissante sont les suivants.

| Chemin | Longueur (km) |
| --- | ---: |
| D → C → B → F → G → A | 20,2 |
| D → C → B → F → H → A | 20,3 |
| D → C → G → A | 20,7 |

On obtient donc **`['D', 'C', 'B', 'F', 'G', 'A']`**. En kilomètres, sa longueur `d` est la somme des poids de ses arêtes.

$$d = 2{,}5 + 3{,}0 + 4{,}6 + 2{,}6 + 7{,}5$$

$$\boxed{d = 20{,}2\ \text{km}}$$

### Q13

> [!INDICATION]
> Deux pistes de longueurs identiques demandent-elles toujours la même durée au pisteur ? Quelles caractéristiques peuvent faire varier sa vitesse ?

#### Solution

Le pisteur a besoin de **minimiser le temps de trajet**. La pente, le sens de parcours et les conditions d’enneigement peuvent modifier sa vitesse. Un trajet plus court comportant une montée difficile peut demander davantage de temps qu’un itinéraire plus long.

On estime une durée pour chacune des pistes praticables dans chaque sens de parcours et on l’utilise comme poids. La même comparaison de chemins peut alors porter sur la **somme des durées estimées**. Les durées d’une même piste peuvent différer entre la montée et la descente.

## Bilan

- En SQL, associer chaque condition de jointure à une référence entre tables. Pour une suppression, suivre ces références depuis les lignes dépendantes jusqu’aux lignes qu’elles désignent.
- Pour transmettre une clé de session, déterminer le destinataire et le rôle de chaque clé dans l’opération. La clé de session sert ensuite aux deux correspondants.
- Pour un tri par insertion, suivre le préfixe déjà trié. Pour une optimisation récursive, préciser le cas de base et les paramètres qui changent quand on prend ou laisse l’objet courant.
- Pour un graphe pondéré, distinguer l’énumération des chemins, leur évaluation et la sélection du meilleur. Le choix du poids dépend de la grandeur que l’on cherche à minimiser.

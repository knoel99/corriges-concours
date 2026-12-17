# Bac général Terminale — NSI (spécialité) — jour 2 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/8866f987a308d0390fa1e566b635faa26caa860f#diff-678e11fb70467eba112796177eccae22d18bf05605081afb7ded032f183320c5) |

## Présentation du sujet

Le sujet `25-NSIJ2ME1` du 18 juin 2025 comporte 15 pages. L’épreuve dure 3 h 30, sans calculatrice. Les trois exercices indépendants sont à traiter.

- **Exercice 1 (6 points).** Lire et construire des arbres de codage, puis traduire leurs descentes en appels récursifs. La terminaison demande de regarder la taille des tableaux à chaque appel.
- **Exercice 2 (6 points).** Interroger et mettre à jour la base d’une ludothèque. Les deux dernières questions passent de l’historique des emprunts à un classement avec ex æquo.
- **Exercice 3 (8 points).** Programmer un chiffrement et son inverse, expliquer le rôle des clés et de TLS, puis déterminer à quel sous-réseau IPv4 appartient chaque poste.

Compter une heure environ pour chacun des deux premiers exercices, 1 h 20 pour le troisième et dix minutes de relecture. Les lectures de figures et les requêtes courtes permettent d’avancer rapidement. Il vaut la peine de garder du temps pour vérifier les bornes dans les programmes et écrire les derniers octets en binaire. Les figures absentes du fichier texte ont été lues dans le PDF du même sujet.

## Exercice 1 (6 points)

### Partie A

Dans un arbre binaire, la profondeur d’un nœud est le nombre d’arêtes entre la racine et ce nœud. Dans un arbre de codage, chaque arête fournit un bit et chaque symbole est porté par une feuille. Une fois à une feuille, le code est complet et la lecture du symbole suivant repart de la racine.

### Q1

> [!INDICATION]
> Repérer la feuille `_`. Lire les étiquettes des arêtes dans le sens où l’on descend depuis la racine.

#### Solution

Dans la figure 1, la feuille `_` se situe à droite de la racine, puis à gauche du nœud atteint et enfin à droite. Les branches portent dans cet ordre les bits `0`, `1` et `0`. **L’espace se code `010`.**

### Q2

> [!INDICATION]
> Suivre les branches avec les bits lus de gauche à droite. Marquer une séparation à chaque feuille atteinte.

#### Solution

Les deux premiers bits mènent à la feuille `e`. Le troisième bit est donc lu depuis la racine et ouvre le code suivant. En répétant cette opération jusqu’à épuiser les bits, on obtient le découpage suivant.

| Portion lue | `00` | `011` | `1010` | `1111` | `11001` | `1001` |
| --- | --- | --- | --- | --- | --- | --- |
| Feuille atteinte | e | s | p | i | o | n |

Les six portions forment exactement le mot binaire de l’énoncé. Le texte décodé est **`espion`**.

> [!METHODE]
> Les arrêts sont dictés par les feuilles. Puisqu’une feuille n’a pas de descendants, le code d’un symbole ne peut être le début du code d’un autre symbole.

### Q3

> [!INDICATION]
> Chercher le parcours qui traite un niveau entier avant de passer au suivant.

#### Solution

Le **parcours en largeur** traite d’abord la racine, puis les nœuds à distance 1, puis ceux à distance 2 et ainsi de suite. En relevant seulement les feuilles dans cet ordre, on obtient les symboles par profondeur croissante. Comme chaque arête fournit un bit, leurs longueurs d’encodage sont croissantes au sens large.

> [!METHODE]
> Dans une implémentation avec une file, on enfile les enfants derrière les nœuds déjà en attente. Cette règle fait sortir les nœuds dans l’ordre des niveaux.

### Partie B

Chaque nœud représente un groupe de poids égal à la somme des occurrences de ses symboles. Une coupure sépare deux portions consécutives du tableau trié. On cherche à équilibrer leurs poids totaux, puis on applique le même procédé à chacun des groupes qui compte plusieurs symboles.

### Q4

> [!INDICATION]
> Additionner les occurrences dans chacun des deux groupes affichés sur la figure 2.

> [!INDICATION]
> Comparer l’écart obtenu au plus petit écart possible entre deux sommes.

#### Solution

La coupure est placée juste après `j`. Le groupe de gauche contient les sept symboles présents une fois, puis `n` et `j`, présents deux fois chacun.

$$7 \times 1 + 2 \times 2 = 11$$

Le groupe de droite contient `s`, l’espace et `e`.

$$3 + 4 + 4 = 11$$

**Les deux groupes ont un poids de 11.** L’écart est nul, donc minimal. Les poids étant strictement positifs, la somme du premier groupe croît à chaque déplacement de la coupure vers la droite. Il y a ainsi une seule coupure qui donne 11 à gauche. La branche de gauche porte `1` et celle de droite porte `0`.

### Q5

> [!INDICATION]
> Partir du niveau 0 et repérer les feuilles les plus éloignées de la racine. Compter les arêtes.

#### Solution

Sur la figure 3, les feuilles `o` et `d` sont les plus profondes. Leurs chemins, de codes `11001` et `11000`, comportent chacun cinq arêtes. La **hauteur de l’arbre est 5**. Elle indique la **plus grande longueur de code**, soit 5 bits pour un symbole.

> [!PIEGE]
> La racine est à la profondeur 0. Un chemin de cinq arêtes contient six nœuds.

### Q6

> [!INDICATION]
> Compter tous les caractères du texte. Relever ensuite les profondeurs des feuilles de la figure 3.

> [!INDICATION]
> Pour chaque longueur de code, multiplier cette longueur par le nombre total d’apparitions des symboles concernés dans le texte.

#### Solution

Le texte contient 22 caractères, en incluant les quatre espaces et la virgule. Avec un octet par caractère, l’encodage ASCII occupe **22 octets**, soit 176 bits.

Pour Shannon-Fano, chaque occurrence d’un symbole ajoute à la suite binaire autant de bits que la profondeur de sa feuille.

| Profondeur | Symboles | Occurrences à cette profondeur | Contribution (bits) |
| ---: | --- | ---: | ---: |
| 2 | `e` | 4 | 8 |
| 3 | `s`, `_` | 7 | 21 |
| 4 | `i`, `u`, `c`, `,`, `p`, `n`, `j` | 9 | 36 |
| 5 | `o`, `d` | 2 | 10 |

$$8 + 21 + 36 + 10 = 75\ \text{bits}$$

Cela remplit neuf octets et trois bits du dixième. Une fois les bits empaquetés, le texte occupe donc **10 octets, contre 22 en ASCII**. La comparaison porte sur les données du message. Pour décoder un fichier, il faut également connaître l’arbre et pouvoir déterminer où se termine la suite de bits utile.

> [!PIEGE]
> L’arbre a douze feuilles, mais le message contient vingt-deux caractères. Le calcul doit prendre en compte chaque répétition.

### Q7

> [!INDICATION]
> Faire le tableau des occurrences de `chiffrer`, puis ranger les lettres par poids croissant.

> [!INDICATION]
> Tester les coupures entre lettres consécutives. Pour chaque sous-groupe constitué, reprendre le même calcul tant qu’il reste plusieurs lettres.

#### Solution

On compte une occurrence pour chacune des lettres `c`, `h`, `i` et `e`, puis deux pour `f` et deux pour `r`. On choisit l’ordre croissant `c, h, i, e, f, r`. Les lettres de poids égal peuvent être rangées dans un autre ordre.

À la racine, la coupure après `e` donne deux groupes de poids 4. Le groupe de gauche contient quatre lettres de poids 1. On le sépare en deux paires de poids 2, puis chaque paire en deux feuilles de poids 1. Dans le groupe de droite, `f` et `r` ont chacune un poids 2 et forment directement deux feuilles. Chaque coupure retenue donne un écart nul.

```text
Racine (8)
├─ 1 : groupe (4)
│  ├─ 1 : groupe (2)
│  │  ├─ 1 : c (1)
│  │  └─ 0 : h (1)
│  └─ 0 : groupe (2)
│     ├─ 1 : i (1)
│     └─ 0 : e (1)
└─ 0 : groupe (4)
   ├─ 1 : f (2)
   └─ 0 : r (2)
```

Par exemple, `i` s’encode par `101` dans cet arbre et `r` par `00`. Chaque lettre de poids 2 a un code de deux bits et chacune de poids 1 un code de trois bits.

### Partie C

Un dictionnaire associe chaque symbole à un compteur. Une fois les couples triés, on représente un nœud de l’arbre par son sous-tableau de couples. Un appel récursif descend d’un cran dans cet arbre et le cas de base correspond à une feuille.

### Q8

> [!INDICATION]
> Distinguer la première rencontre d’un symbole et ses apparitions suivantes.

#### Solution

À la ligne 8, la clé existe et on ajoute une occurrence à la valeur déjà enregistrée. À la ligne 10, on crée la clé avec le compteur de la première occurrence.

```python
def creer_dico_occ(texte):
    """Renvoie un dictionnaire dont les clés sont les
    symboles du texte et les valeurs leur nombre
    d'occurrences."""
    dico = {}
    for symbole in texte:
        if symbole in dico:
            dico[symbole] = dico[symbole] + 1
        else:
            dico[symbole] = 1
    return dico
```

Après chaque passage dans la boucle, le dictionnaire compte les occurrences dans la portion de texte déjà lue. À la fin, cette portion est le texte entier.

### Q9

> [!INDICATION]
> Repérer, dans le tuple, la valeur numérique à ajouter au total.

#### Solution

Pour un couple `(symbole, nb_occ)`, l’indice 1 contient le nombre d’occurrences. On cumule cette valeur pour chaque couple. Pour un tableau vide, la boucle ne s’exécute pas et le résultat vaut 0.

```python
def somme_occ(tab):
    total = 0
    for couple in tab:
        total += couple[1]
    return total
```

### Q10

> [!INDICATION]
> Le bit ajouté en tête indique la branche prise. Chercher comment obtenir le reste du code à partir de ce fils.

#### Solution

À la ligne 9, le symbole se trouve dans le premier groupe et la recherche du suffixe se poursuit dans `t1`. À la ligne 11, elle se poursuit dans `t2`. Une fois la feuille atteinte, le suffixe est la chaîne vide, car il ne reste aucune branche à franchir.

```python
def shannon(symbole, tab):
    """Renvoie le code binaire associé à symbole
    dans le tableau trié tab."""
    if len(tab) == 1:
        return ""
    else:
        t1, t2 = separe(tab)
        if symbole in [elt[0] for elt in t1]:
            return "1" + shannon(symbole, t1)
        else:
            return "0" + shannon(symbole, t2)
```

### Q11

> [!INDICATION]
> Chercher une quantité entière qui décroît à chaque descente et relier sa valeur minimale au cas de base.

> [!INDICATION]
> Vérifier séparément le contrat de `separe` et son code imprimé. Tester un tableau de deux symboles de poids très différents.

#### Solution

Sous le contrat annoncé, `separe` forme deux groupes non vides dont la réunion est `tab`. Le groupe choisi contient toujours le symbole recherché et sa taille est comprise entre 1 et `len(tab) - 1`. La longueur du tableau **diminue strictement jusqu’à 1**, où la fonction renvoie immédiatement le suffixe vide.

Avec le code imprimé, prenons `tab = [('a', 1), ('b', 3)]`. Le seuil `moitie` vaut 2. Après le premier tour, `somme` vaut 1, donc la boucle prélève aussi le second couple et finit avec `i == 2`. Le premier tableau est alors égal à `tab` et le second est vide. Pour chaque symbole de ce tableau, l’appel suivant reçoit les mêmes arguments. En Python, la répétition finit par lever une `RecursionError`. **La preuve de terminaison dépend donc du respect du contrat de découpage.**

### Q12

> [!INDICATION]
> Calculer les occurrences et le tableau trié pour le texte entier. Parcourir ensuite les caractères dans leur ordre d’apparition.

> [!INDICATION]
> Pour corriger `separe`, tester les coupures qui laissent au moins un couple de chaque côté. Une somme cumulée permet de passer d’une coupure à la suivante.

#### Solution

On corrige le découpage imprimé à deux titres. D’abord, chaque coupure admissible doit produire deux groupes non vides. Ensuite, dépasser la moitié du poids peut donner des groupes moins équilibrés que la coupure précédente. Par exemple, pour les poids `2, 2, 3, 3`, la boucle du sujet s’arrête à 7 et laisse 3 de l’autre côté. Une coupure après le deuxième couple donne 4 et 6, un écart plus petit.

On cumule donc les poids à gauche et on compare l’écart pour toutes les positions de 1 à `len(tab) - 1`, lorsque le tableau contient au moins deux couples. Si le poids à gauche vaut `gauche`, celui de droite vaut `total - gauche`. La comparaison stricte conserve la première coupure en cas d’égalité.

```python
def separe(tab):
    total = somme_occ(tab)
    gauche = 0
    meilleur_ecart = total
    coupure = 1
    for i in range(1, len(tab)):
        gauche += tab[i - 1][1]
        ecart = abs(2 * gauche - total)
        if ecart < meilleur_ecart:
            meilleur_ecart = ecart
            coupure = i
    return tab[:coupure], tab[coupure:]
```

Avec cette version de `separe`, `shannon` renvoie pour chaque symbole son code dans le même arbre. `creer_tab_trie` est fournie par le sujet. On l’appelle une seule fois, puis `join` assemble les codes sans séparateur.

```python
def encode_shannon(texte):
    tab = creer_tab_trie(creer_dico_occ(texte))
    codes = []
    for symbole in texte:
        codes.append(shannon(symbole, tab))
    return "".join(codes)
```

La boucle laisse la liste vide si le texte est vide. Si le texte ne contient qu’un seul symbole distinct, l’arbre se réduit à une feuille. Le code fourni par `shannon` est alors vide, quelle que soit la multiplicité du symbole. Avec cette convention, le décodeur a besoin de connaître cette multiplicité.

## Exercice 2 (6 points)

Une clé primaire identifie une ligne de façon unique. Une clé étrangère renvoie à une ligne d’une autre table et fournit un critère de jointure. Dans cet exercice, `nomJeu` identifie un jeu et `idAdherent` identifie une personne. L’historique des emprunts peut contenir plusieurs lignes pour le même jeu ou le même adhérent.

### Q1

> [!INDICATION]
> Tester si deux lignes différentes de `adherent` peuvent avoir la même valeur de `nom`.

#### Solution

Plusieurs adhérents peuvent porter le même nom de famille. Les lignes correspondantes peuvent donc avoir la même valeur de `nom`, ce qui contredit l’unicité exigée pour une clé primaire. **Le schéma utilise `idAdherent`**, qui identifie chaque adhérent.

### Q2

> [!INDICATION]
> Lire les deux attributs demandés dans `SELECT`, puis celui utilisé par `ORDER BY`.

#### Solution

La requête affiche **le nom et l’éditeur de chaque jeu** de la table `jeu`. `ORDER BY nomJeu` ordonne les lignes par nom croissant, car `ASC` s’applique par défaut. Toutes les lignes de la table sont prises en compte.

### Q3

> [!INDICATION]
> Choisir la table qui indique si un emprunt est en cours. Utiliser le test SQL prévu pour une valeur absente.

#### Solution

L’information figure dans `emprunt.dateRendu`. Un emprunt en cours est une ligne pour laquelle le test `dateRendu IS NULL` est vrai. On projette sur le nom du jeu.

```sql
SELECT DISTINCT nomJeu
FROM emprunt
WHERE dateRendu IS NULL;
```

> [!PIEGE]
> En SQL, comparer une valeur à `NULL` avec `=` produit une valeur logique inconnue. `IS NULL` permet de tester l’absence de valeur.

### Q4

> [!INDICATION]
> Repérer la table qui contient le nom du jeu emprunté et celle qui contient l’identité de l’adhérent.

> [!INDICATION]
> Un adhérent peut avoir emprunté plusieurs fois le même jeu. Chercher sur quel attribut enlever les doublons avant d’afficher les noms.

#### Solution

On filtre d’abord les lignes de `emprunt` concernant `Catan` et on conserve les identifiants distincts. La jointure relie ensuite chaque identifiant à une ligne de `adherent` pour obtenir son nom et son prénom.

```sql
SELECT a.nom, a.prenom
FROM adherent AS a
JOIN (
    SELECT DISTINCT idAdherent
    FROM emprunt
    WHERE nomJeu = 'Catan'
) AS emprunteurs ON a.idAdherent = emprunteurs.idAdherent;
```

En dédoublonnant les identifiants, on obtient une ligne par personne, même si deux adhérents ont les mêmes nom et prénom.

### Q5

> [!INDICATION]
> Repérer le champ à modifier et la clé primaire de la ligne visée. Respecter le format demandé pour la date.

#### Solution

La date de retour se note `'2025-06-03'`. On filtre sur la clé primaire `idEmprunt`, nom indiqué dans le schéma pour l’identifiant d’emprunt mentionné dans l’énoncé.

```sql
UPDATE emprunt
SET dateRendu = '2025-06-03'
WHERE idEmprunt = 1538;
```

> [!PIEGE]
> `WHERE` fixe la portée de la mise à jour. Filtrer sur le nom du jeu pourrait atteindre d’autres emprunts de `Catan`.

### Q6

> [!INDICATION]
> Décider si les valeurs limites 2010 et 10 sont incluses. Combiner les deux conditions.

#### Solution

Les deux attributs à afficher sont `nomJeu` et `categorie`. On retient l’année 2010 et les suivantes. L’âge minimum doit valoir moins de 10, donc une ligne avec un âge minimum égal à 10 est écartée.

```sql
SELECT nomJeu, categorie
FROM jeu
WHERE anneeSortie >= 2010 AND ageMinimum < 10;
```

### Q7

> [!INDICATION]
> Que faut-il identifier pour décrire une participation ? Repérer les attributs soulignés dans les deux tables concernées.

#### Solution

Une ligne de `participation` associe un adhérent à un événement. Dans la figure 2, la clé primaire de `adherent` est `idAdherent` et celle de `evenement` est `nom`. On peut donc compléter `participation` par les champs suivants.

| Clé étrangère de `participation` | Attribut référencé |
| --- | --- |
| `idAdherent` | `adherent.idAdherent` |
| `nomEvenement` | `evenement.nom` |

Le nom de la seconde clé étrangère peut être choisi. Sa référence doit viser `evenement.nom`.

### Q8

> [!INDICATION]
> Traiter une apparition dans `liste` comme une occurrence à compter.

#### Solution

Le programme fourni a déjà extrait le nom de chaque jeu emprunté. Un jeu apparaissant trois fois dans `liste` doit donc obtenir le compteur 3. On tient les comptes dans un dictionnaire indexé par le nom du jeu.

```python
dict_emprunts = {}
for jeu in liste:
    if jeu in dict_emprunts:
        dict_emprunts[jeu] += 1
    else:
        dict_emprunts[jeu] = 1
```

### Q9

> [!INDICATION]
> Raisonner sur les différents nombres d’emprunts pour définir les rangs du podium.

> [!INDICATION]
> Une fois les scores classés, parcourir le dictionnaire pour retrouver tous les jeux associés à chaque score retenu.

#### Solution

Chaque rang correspond à un nombre d’emprunts distinct. On construit la liste de ces nombres et on la trie du plus grand au plus petit. L’indice 0 de cette liste correspond à la première place, que le format demandé range à l’indice 2 de `podium`. On applique donc la correspondance `2 - indice_rang` pour choisir la sous-liste.

```python
scores = []
for nombre in dict_emprunts.values():
    if nombre not in scores:
        scores.append(nombre)
scores.sort(reverse=True)

podium = [[], [], []]
for indice_rang in range(min(3, len(scores))):
    for jeu, nombre in dict_emprunts.items():
        if nombre == scores[indice_rang]:
            podium[2 - indice_rang].append(jeu)
```

Avec l’exemple, les scores retenus sont 25, 22 et 18. Les groupes, de la troisième à la première place, sont `["Agricola", "Puerto Rico", "Caylus"]`, `["Codenames", "Dominion"]` et `["Terraforming Mars"]`. Dans chaque groupe, l’ordre suit celui du dictionnaire et ne change pas le rang. Lorsqu’il y a moins de trois scores, les places sans jeu restent vides.

> [!PIEGE]
> Le nombre 3 limite les rangs disponibles. Une sous-liste peut contenir autant de jeux que nécessaire pour représenter les ex æquo.

## Exercice 3 (8 points)

### Partie A — La méthode du masque jetable

Les majuscules de `A` à `Z` sont représentées par les rangs de 0 à 25. Réduire un nombre modulo 26 consiste à prendre son reste dans cet intervalle. Un masque jetable repose sur une clé secrète tirée uniformément au hasard, au moins aussi longue que le message et employée une seule fois.

### Q1

> [!INDICATION]
> Pour chaque position, relever les deux rangs à additionner et vérifier si la somme dépasse 25.

#### Solution

Les deux rangs d’une même colonne s’additionnent. Par exemple, `I` et `Y` donnent 32. En retranchant 26, on obtient 6, le rang de `G`.

| Message | L | I | B | R | E |
| --- | ---: | ---: | ---: | ---: | ---: |
| Rang du message | 11 | 8 | 1 | 17 | 4 |
| Clé | E | Y | Q | M | T |
| Rang de la clé | 4 | 24 | 16 | 12 | 19 |
| Somme | 15 | 32 | 17 | 29 | 23 |
| Reste modulo 26 | 15 | 6 | 17 | 3 | 23 |
| Lettre chiffrée | P | G | R | D | X |

Le message `LIBRE` chiffré avec `EYQMT` donne **`PGRDX`**.

### Q2

> [!INDICATION]
> Parcourir la liste par indices. À quel moment peut-on s’arrêter ?

#### Solution

On compare les éléments de `L` à `element` à partir de l’indice 0. La présence et l’unicité de la valeur sont garanties. On renvoie l’indice dès que l’égalité est vérifiée.

```python
def indice(L, element):
    for i in range(len(L)):
        if L[i] == element:
            return i
```

### Q3

> [!INDICATION]
> Appliquer la fonction précédente à chaque lettre, en utilisant la liste `alphabet`.

#### Solution

On parcourt la chaîne dans l’ordre et on ajoute au résultat l’indice de chaque lettre dans `alphabet`. Une lettre répétée fournit autant d’indices qu’elle a d’occurrences.

```python
def lettres_vers_indices(chaine):
    indices = []
    for lettre in chaine:
        indices.append(indice(alphabet, lettre))
    return indices
```

Par exemple, les deux `L` consécutifs de `HELLO` donnent deux fois 11, et la liste obtenue est `[7, 4, 11, 11, 14]`.

### Q4

> [!INDICATION]
> Pour chaque indice `k`, utiliser les deux rangs situés à cette position. Ramener le résultat dans l’intervalle de l’alphabet avant de l’ajouter à la liste.

#### Solution

Les rangs aux positions correspondantes s’additionnent. Leur somme est comprise entre 0 et 50. En cas de dépassement, une seule soustraction de 26 ramène donc le rang entre 0 et 25. La conversion en lettres s’effectue après avoir calculé tous les rangs.

```python
def chiffrement(msg, cle):
    assert len(cle) >= len(msg), "impossible"
    indices_msg = lettres_vers_indices(msg)
    indices_cle = lettres_vers_indices(cle)
    n = len(msg)
    indices_msg_chiffre = []
    for k in range(n):
        ind = indices_msg[k] + indices_cle[k]
        if ind >= 26:
            ind = ind - 26
        indices_msg_chiffre.append(ind)
    msg_chiffre = indices_vers_lettres(indices_msg_chiffre)
    return msg_chiffre
```

> [!PIEGE]
> La somme 26 doit donner 0, le rang de `A`. Le test inclut donc l’égalité. La boucle porte sur la longueur du message, car une clé plus longue est autorisée.

### Q5

> [!INDICATION]
> Évaluer la condition de la ligne 2 avec les deux longueurs réelles.

#### Solution

Le message `RESEAU` comporte six lettres, tandis que la clé `GFTZ` en comporte quatre. La précondition `len(cle) >= len(msg)` est fausse. L’assertion arrête l’appel dès la ligne 2 et Python lève **`AssertionError: impossible`**.

### Q6

> [!INDICATION]
> Retrouver le rang en clair en annulant l’addition du rang de la clé. Traiter le cas où la différence est négative.

#### Solution

On part du rang chiffré et on en retranche le rang du masque. Par exemple, à la deuxième position, `M` vaut 12 et `V` vaut 21. La différence vaut −9. On ajoute 26 pour obtenir 17, le rang de `R`.

| Message chiffré | G | M | E | D | H |
| --- | ---: | ---: | ---: | ---: | ---: |
| Rang chiffré | 6 | 12 | 4 | 3 | 7 |
| Clé | F | V | E | I | T |
| Rang de la clé | 5 | 21 | 4 | 8 | 19 |
| Différence | 1 | −9 | 0 | −5 | −12 |
| Reste modulo 26 | 1 | 17 | 0 | 21 | 14 |
| Lettre en clair | B | R | A | V | O |

Le texte déchiffré est **`BRAVO`**.

### Q7

> [!INDICATION]
> Écrire le lien entre les trois rangs d’une position, puis isoler le rang du message en clair modulo 26.

#### Solution

Notons $p$ le rang en clair et $k$ celui de la clé. Le rang chiffré $c$ est le reste de $p+k$ modulo 26. Pour inverser cette opération, on retranche le rang de la clé du rang chiffré à chaque position.

$$\boxed{p = (c-k) \bmod 26}$$

Comme $c$ et $k$ sont entre 0 et 25, $c-k$ est compris entre −25 et 25. On ajoute 26 si la différence est négative. On convertit enfin le rang obtenu en sa lettre, puis on lit les lettres dans l’ordre.

### Q8

> [!INDICATION]
> Garder les conversions et la boucle. Adapter l’opération dans la boucle et le test qui remet le résultat dans l’alphabet.

#### Solution

Les lignes 2 à 5 restent identiques. La boucle soustrait le rang de la clé et corrige chaque différence négative. Après la boucle, `indices_msg_dechiffre` contient les rangs du texte en clair. On les donne à `indices_vers_lettres`.

```python
def dechiffrement(msg, cle):
    assert len(cle) >= len(msg), "impossible"
    indices_msg = lettres_vers_indices(msg)
    indices_cle = lettres_vers_indices(cle)
    n = len(msg)
    indices_msg_dechiffre = []
    for k in range(n):
        ind = indices_msg[k] - indices_cle[k]
        if ind < 0:
            ind = ind + 26
        indices_msg_dechiffre.append(ind)
    msg_dechiffre = indices_vers_lettres(indices_msg_dechiffre)
    return msg_dechiffre
```

### Partie B — Sécurisation des communications

La confidentialité protège le contenu contre la lecture par des tiers. L’intégrité permet de détecter les modifications. L’authentification permet de vérifier l’identité du correspondant. Il faut examiner séparément ces propriétés quand on étudie un échange de messages.

### Q9

> [!INDICATION]
> Comparer le nombre de clés et préciser lesquelles doivent rester secrètes.

#### Solution

En **chiffrement symétrique**, les correspondants partagent une clé secrète qui sert pour les deux opérations. Le masque jetable étudié dans la partie A en est un exemple.

En **chiffrement asymétrique**, le destinataire possède une paire de clés liées. Il diffuse sa clé publique et garde sa clé privée secrète. Pour lui envoyer un message confidentiel, on chiffre avec sa clé publique. Il peut déchiffrer avec sa clé privée.

### Q10

> [!INDICATION]
> Identifier à qui appartient la clé utilisée pour chiffrer. Chercher l’autre membre de sa paire de clés.

#### Solution

Le chiffrement a été fait avec la clé publique de Bob. Bob le renverse en utilisant **sa clé privée**, celle qui correspond à cette clé publique.

### Q11

> [!INDICATION]
> Examiner si la clé utilisée pour chiffrer est réservée à Alice. Quelle information Bob peut-il vérifier en déchiffrant ?

#### Solution

La clé publique de Bob étant accessible, une autre personne peut chiffrer un message pour Bob et le présenter comme s’il provenait d’Alice. Bob peut le déchiffrer avec sa clé privée. Cette opération lui donne le contenu, et **l’identité de l’expéditeur reste à vérifier**.

Pour vérifier l’origine d’un message signé, Bob pourrait contrôler sa signature avec une clé publique qu’il sait appartenir à Alice. Cela suppose qu’Alice dispose de sa propre paire de clés.

### Q12

> [!INDICATION]
> Distinguer la vérification du serveur au début de la connexion et la protection des échanges qui suivent.

#### Solution

HTTPS est **HTTP transporté dans une connexion TLS**. Lors d’une connexion initiale, le serveur présente un certificat qui relie sa clé publique au nom du site. Le navigateur contrôle la validité du certificat, sa chaîne de confiance et sa correspondance avec le nom demandé. Durant la négociation TLS, le serveur prouve qu’il possède la clé privée associée.

Pour établir les clés de session, le navigateur et le serveur utilisent généralement un **échange de clés asymétrique**. Chacun combine une valeur secrète qu’il a choisie avec une valeur publique envoyée par l’autre. Ils obtiennent ainsi le même secret sans le transmettre et en déduisent les clés de session.

Ces clés symétriques servent ensuite à chiffrer les données HTTP et à vérifier leur intégrité. Le navigateur peut ainsi détecter une modification des données entre lui et le serveur.

### Q13

> [!INDICATION]
> Reprendre l’échange Alice–Bob et lister les propriétés de sécurité qu’une connexion HTTPS doit apporter en plus de la confidentialité.

#### Solution

L’usage d’une clé publique pour chiffrer permet de cacher le contenu au réseau si la clé appartient bien au destinataire. HTTPS traite aussi la question de l’identité du serveur en faisant vérifier son certificat. TLS ajoute une protection d’intégrité aux requêtes et aux réponses.

HTTPS combine donc **l’authentification du serveur, la confidentialité et l’intégrité des données en transit**. Les mécanismes asymétriques servent à l’établissement sécurisé de la connexion, et le chiffrement symétrique est adapté au trafic de la session grâce à son coût de calcul plus faible.

### Partie C — Réseaux

Une adresse IPv4 contient 32 bits. Un préfixe `/n` indique que les `n` premiers bits forment la partie réseau. Pour obtenir l’adresse du sous-réseau, le ET bit à bit conserve les bits placés sous les `1` du masque et met à 0 les bits placés sous ses `0`.

### Q14

> [!INDICATION]
> Comparer l’adresse saisie par Marc au préfixe attribué à l’entreprise. Repérer ce que compte le bilan de `ping`.

#### Solution

Quatre requêtes ont été envoyées et aucune réponse n’est revenue pendant le test, qui a duré 3 060 ms. Le bilan indique donc 100 % de pertes. Dans `192.168.100.115`, le troisième octet vaut 100 alors que celui du réseau de Bob vaut 110. Le dernier octet 115 est bien celui de Bob. La commande correcte est **`ping 192.168.110.115`**.

### Q15

> [!INDICATION]
> Convertir chaque octet séparément en additionnant les poids associés aux bits à 1.

#### Solution

Pour chacun des trois premiers octets, `11111111` vaut 255. Dans le dernier, seuls les trois bits de poids fort sont à 1.

$$128 + 64 + 32 = 224$$

Le masque vaut donc **`255.255.255.224`**. Il comporte 27 bits à 1, ce qui donne la notation `/27`.

### Q16

> [!INDICATION]
> Compter les bits à 0 du masque. Examiner à quoi servent les deux adresses extrêmes du bloc.

#### Solution

Cinq bits restent disponibles pour la partie hôte. Ils fournissent **32 adresses dans le bloc** car chacun a deux valeurs possibles. Le bloc va de `192.168.110.96` à `192.168.110.127`. Lorsque la partie hôte est entièrement à 0, on obtient l’adresse du sous-réseau, `192.168.110.96`. Lorsqu’elle est entièrement à 1, on obtient l’adresse de diffusion, `192.168.110.127`.

$$2^5 - 2 = 30$$

On peut donc attribuer **30 adresses à des postes**, de `192.168.110.97` à `192.168.110.126`. L’énoncé utilise auparavant le verbe « attribuer » pour compter toutes les adresses du bloc. La distinction entre les deux décomptes précise la réponse ici.

### Q17

> [!INDICATION]
> Décomposer 134 à l’aide des poids 128, 64, 32, 16, 8, 4, 2 et 1.

#### Solution

On retient d’abord 128. Il reste 6, que l’on forme avec 4 et 2. Chaque poids retenu donne un bit à 1, et on écrit les bits du poids le plus grand au plus petit.

$$134 = 128 + 4 + 2$$

Le dernier octet de l’adresse de Zoé est **`10000110`**.

### Q18

> [!INDICATION]
> Appliquer le masque aux adresses de Zoé et de Marc, puis comparer avec le résultat du calcul fourni pour Bob.

> [!INDICATION]
> Distinguer une réponse sur le même sous-réseau d’une réponse qui passe par un routeur.

#### Solution

Les 24 premiers bits sont identiques. Le masque `11100000` conserve les trois premiers bits du dernier octet. On en déduit les adresses suivantes.

| Poste | Dernier octet en binaire | Résultat du ET | Sous-réseau |
| --- | --- | --- | --- |
| Bob | `01110011` | `01100000` | `192.168.110.96/27` |
| Zoé | `10000110` | `10000000` | `192.168.110.128/27` |
| Marc | `10011001` | `10000000` | `192.168.110.128/27` |

La communication directe est celle de Zoé avec Marc. **La commande n° 2, `ping 192.168.110.153`**, est donc celle à choisir si seuls les échanges directs sur le sous-réseau aboutissent dans la situation étudiée.

Bob est sur un autre sous-réseau. Les routeurs évoqués dans l’énoncé peuvent acheminer le trafic dans les deux sens si leurs routes sont configurées et si les requêtes et réponses de `ping` sont autorisées. Dans ce cas, la commande n° 1 peut elle aussi recevoir quatre réponses. L’affichage seul ne suffit donc pas à départager les deux commandes.

## Bilan

- **Arbres et récursion.** Relier la longueur des codes à la profondeur des feuilles et pondérer cette longueur par les occurrences. Pour un appel récursif, vérifier que l’entrée choisie contient toujours le symbole et que sa taille diminue jusqu’au cas de base.
- **Bases de données.** Lire le schéma avant d’écrire une jointure ou une mise à jour. Dédoublonner sur un identifiant pour compter les personnes et regrouper par score pour traiter les ex æquo.
- **Sécurité et réseaux.** Défaire une addition modulo 26, distinguer le rôle des deux clés et les garanties de TLS. Pour IPv4, retrouver le sous-réseau avec un ET bit à bit, puis examiner si l’échange est direct ou routé.

# Bac général Terminale — NSI (spécialité) — jour 2 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/8866f987a308d0390fa1e566b635faa26caa860f#diff-b054e42760bfb77b8a1c65c90031293b7c2a58c6a300f0bbb2bd5a3258988edd) |

## Présentation du sujet

L’épreuve du 18 juin 2025 dure 3 h 30, sans calculatrice. Elle comporte trois exercices indépendants, tous obligatoires. L’exercice 1 traite des arbres binaires et du codage de Shannon-Fano (6 points). L’exercice 2 porte sur les bases de données relationnelles, SQL et le traitement de données en Python (6 points). L’exercice 3 associe chiffrement, sécurisation des communications et adressage IPv4 (8 points).

Les figures absentes du fichier texte ont été lues dans le PDF du même sujet.

## Exercice 1 (6 points)

### Partie A

### Q1

#### Solution

Pour atteindre la feuille `_` de la figure 1, on prend successivement la branche droite, la gauche, puis la droite. **Le code de l’espace est `010`.**

### Q2

#### Solution

On repart de la racine après chaque feuille. La lecture de la figure 1 donne le découpage suivant.

| Bits lus | `00` | `011` | `1010` | `1111` | `11001` | `1001` |
| --- | --- | --- | --- | --- | --- | --- |
| Symbole | e | s | p | i | o | n |

Le texte décodé est **`espion`**.

### Q3

#### Solution

Il faut effectuer un **parcours en largeur** et relever les symboles rencontrés aux feuilles. Ce parcours visite les nœuds par profondeur croissante. La profondeur d’une feuille donne la longueur du code associé.

### Partie B

### Q4

#### Solution

En coupant après `j`, le premier groupe `i, u, c, o, d, ",", p, n, j` compte $7 \times 1 + 2 \times 2 = 11$ occurrences. Le second groupe `s, _, e` en compte $3 + 4 + 4 = 11$. **L’écart est nul**, donc minimal. Le premier groupe va à gauche (branche `1`), le second à droite (branche `0`), comme sur la figure 2.

### Q5

#### Solution

Les feuilles `o` et `d` sont les plus profondes. Les chemins correspondants, `11001` et `11000`, comportent chacun cinq arêtes. La **hauteur est de 5** et correspond à la **longueur maximale d’un code de symbole**, soit 5 bits.

### Q6

#### Solution

Le texte compte 22 caractères, virgule et espaces compris. En ASCII, il occupe donc **22 octets**, soit 176 bits. Dans la figure 3, on regroupe les feuilles par profondeur et on pondère chaque longueur par le nombre d’occurrences.

| Longueur du code (bits) | Symboles | Nombre total d’occurrences |
| ---: | --- | ---: |
| 2 | `e` | 4 |
| 3 | `s`, `_` | 7 |
| 4 | `i`, `u`, `c`, `,`, `p`, `n`, `j` | 9 |
| 5 | `o`, `d` | 2 |

$$4 \times 2 + 7 \times 3 + 9 \times 4 + 2 \times 5 = 75\ \text{bits}$$

Les 75 bits occupent **10 octets** une fois empaquetés, contre 22 en ASCII. Le texte codé occupe donc environ deux fois moins d’octets, hors stockage de l’arbre de codage.

### Q7

#### Solution

Les lettres `c`, `h`, `i` et `e` apparaissent une fois chacune. Les lettres `f` et `r` apparaissent deux fois chacune. On choisit l’ordre croissant `c, h, i, e, f, r`. La racine sépare les groupes `c, h, i, e` et `f, r`, de poids 4 chacun. Le premier se partage en `c, h` et `i, e`, de poids 2 chacun, et le second en deux feuilles de poids 2. On termine en séparant chaque paire de poids 2 en deux feuilles de poids 1.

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

### Partie C

### Q8

#### Solution

La ligne 8 augmente le compteur existant d’une unité et la ligne 10 l’initialise à 1.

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

### Q9

#### Solution

```python
def somme_occ(tab):
    total = 0
    for couple in tab:
        total += couple[1]
    return total
```

### Q10

#### Solution

La ligne 9 poursuit la recherche dans `t1` avec le préfixe `"1"`. La ligne 11 la poursuit dans `t2` avec le préfixe `"0"`.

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

#### Solution

Si `separe` fournit deux sous-tableaux non vides, le sous-tableau qui contient le symbole est **strictement plus court** que `tab`. À chaque appel récursif, sa longueur reste positive et diminue, jusqu’au cas de base `len(tab) == 1`.

Le code imprimé pour `separe` peut cependant rendre le tableau initial et un tableau vide. Avec `[('a', 1), ('b', 3)]`, `moitie` vaut 2. La boucle prend les deux couples pour atteindre ce seuil. `shannon` s’appelle alors de nouveau sur le même tableau jusqu’à une erreur de récursion. **La preuve de terminaison suppose le découpage annoncé.**

### Q12

#### Solution

Pour assurer ce contrat, on remplace la fonction `separe` imprimée par une version qui examine toutes les coupures intérieures. Si le premier groupe contient `gauche` occurrences, l’autre en contient `total - gauche`. La coupure retenue minimise la valeur absolue de leur différence. En cas d’égalité, on garde la première coupure.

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

On construit le tableau des fréquences une seule fois pour le texte, puis on concatène les codes dans l’ordre des caractères. On utilise `creer_tab_trie`, fournie dans le sujet.

```python
def encode_shannon(texte):
    tab = creer_tab_trie(creer_dico_occ(texte))
    codes = []
    for symbole in texte:
        codes.append(shannon(symbole, tab))
    return "".join(codes)
```

Pour un texte formé d’un seul symbole répété, la convention de `shannon` donne le code vide. Dans ce cas, le décodage nécessite aussi le nombre d’occurrences.

## Exercice 2 (6 points)

### Q1

#### Solution

Deux adhérents peuvent porter le même nom. **`nom` ne garantit donc pas l’unicité** exigée d’une clé primaire. La figure 1 indique que la relation `adherent` a pour clé primaire `idAdherent`.

### Q2

#### Solution

La requête affiche **le nom et l’éditeur de chaque jeu**, en triant les lignes par nom de jeu dans l’ordre croissant.

### Q3

#### Solution

```sql
SELECT DISTINCT nomJeu
FROM emprunt
WHERE dateRendu IS NULL;
```

### Q4

#### Solution

On retient une fois chaque identifiant ayant un emprunt de `Catan`, puis on retrouve le nom et le prénom de l’adhérent par jointure.

```sql
SELECT a.nom, a.prenom
FROM adherent AS a
JOIN (
    SELECT DISTINCT idAdherent
    FROM emprunt
    WHERE nomJeu = 'Catan'
) AS emprunteurs ON a.idAdherent = emprunteurs.idAdherent;
```

### Q5

#### Solution

On utilise `idEmprunt`, nom de la clé primaire dans la figure 1, pour mettre à jour la seule ligne dont l’identifiant vaut 1538.

```sql
UPDATE emprunt
SET dateRendu = '2025-06-03'
WHERE idEmprunt = 1538;
```

### Q6

#### Solution

```sql
SELECT nomJeu, categorie
FROM jeu
WHERE anneeSortie >= 2010 AND ageMinimum < 10;
```

### Q7

#### Solution

On peut déclarer les deux clés étrangères suivantes dans `participation`.

| Attribut dans `participation` | Clé primaire référencée |
| --- | --- |
| `idAdherent` | `adherent.idAdherent` |
| `nomEvenement` | `evenement.nom` |

Chaque ligne de participation renvoie ainsi à un adhérent et à un événement.

### Q8

#### Solution

Chaque élément de `liste` représente un emprunt. On incrémente le compteur associé au nom du jeu ou on le crée à 1 lors de sa première apparition.

```python
dict_emprunts = {}
for jeu in liste:
    if jeu in dict_emprunts:
        dict_emprunts[jeu] += 1
    else:
        dict_emprunts[jeu] = 1
```

### Q9

#### Solution

On trie les **nombres d’emprunts distincts** par ordre décroissant. Pour chacun des trois premiers nombres disponibles, on place dans la sous-liste de son rang tous les jeux ayant ce nombre d’emprunts.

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

Les indices 0, 1 et 2 de `podium` correspondent respectivement aux troisième, deuxième et première places. Dans une même sous-liste, les jeux suivent l’ordre du dictionnaire.

## Exercice 3 (8 points)

### Partie A — La méthode du masque jetable

### Q1

#### Solution

On additionne les rangs et on les réduit modulo 26.

| Message | L | I | B | R | E |
| --- | ---: | ---: | ---: | ---: | ---: |
| Rang du message | 11 | 8 | 1 | 17 | 4 |
| Clé | E | Y | Q | M | T |
| Rang de la clé | 4 | 24 | 16 | 12 | 19 |
| Somme | 15 | 32 | 17 | 29 | 23 |
| Reste modulo 26 | 15 | 6 | 17 | 3 | 23 |
| Lettre chiffrée | P | G | R | D | X |

Le message chiffré est **`PGRDX`**.

### Q2

#### Solution

```python
def indice(L, element):
    for i in range(len(L)):
        if L[i] == element:
            return i
```

L’élément est présent et unique par hypothèse. La fonction renvoie donc son indice lorsqu’elle le rencontre.

### Q3

#### Solution

```python
def lettres_vers_indices(chaine):
    indices = []
    for lettre in chaine:
        indices.append(indice(alphabet, lettre))
    return indices
```

### Q4

#### Solution

Pour chaque position, la somme de deux rangs est au plus 50. Soustraire une seule fois 26 suffit quand cette somme atteint ou dépasse 26.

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

### Q5

#### Solution

`RESEAU` compte six lettres et `GFTZ` en compte quatre. La condition `len(cle) >= len(msg)` échoue et l’appel lève **`AssertionError: impossible`** dès la ligne 2.

### Q6

#### Solution

On soustrait le rang de la clé du rang chiffré et on ajoute 26 aux différences négatives.

| Message chiffré | G | M | E | D | H |
| --- | ---: | ---: | ---: | ---: | ---: |
| Rang chiffré | 6 | 12 | 4 | 3 | 7 |
| Clé | F | V | E | I | T |
| Rang de la clé | 5 | 21 | 4 | 8 | 19 |
| Différence | 1 | −9 | 0 | −5 | −12 |
| Reste modulo 26 | 1 | 17 | 0 | 21 | 14 |
| Lettre en clair | B | R | A | V | O |

Le message déchiffré est **`BRAVO`**.

### Q7

#### Solution

À chaque position, si $c$ est le rang chiffré et $k$ le rang dans la clé, on retrouve le rang $p$ en clair par soustraction modulo 26.

$$\boxed{p = (c-k) \bmod 26}$$

La différence est comprise entre −25 et 25. Si elle est négative, on lui ajoute 26 pour retrouver un rang de 0 à 25. On convertit ensuite les rangs en lettres dans l’ordre du message.

### Q8

#### Solution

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

### Q9

#### Solution

Le chiffrement **symétrique** utilise le même secret pour chiffrer et déchiffrer. Le chiffrement **asymétrique** utilise une paire de clés liées. Pour envoyer un message confidentiel, on le chiffre avec la clé publique du destinataire, qui le déchiffre avec la clé privée correspondante.

### Q10

#### Solution

Bob déchiffre le message avec **sa propre clé privée**, associée à la clé publique qu’Alice a utilisée.

### Q11

#### Solution

La clé publique de Bob est accessible à une tierce personne. Celle-ci peut donc chiffrer un message destiné à Bob et le présenter comme venant d’Alice. **Le chiffrement avec la clé publique de Bob permet de protéger le contenu, mais laisse l’identité de l’expéditeur invérifiée.**

### Q12

#### Solution

**HTTPS transporte HTTP dans une connexion TLS.** Le navigateur vérifie le certificat du serveur et sa correspondance avec le nom du site. Lors d’une première connexion, le navigateur et le serveur établissent généralement un secret commun par un échange de clés asymétrique. Ils en déduisent des clés de session symétriques, qui servent ensuite à protéger la confidentialité et l’intégrité des échanges HTTP.

### Q13

#### Solution

Un chiffrement asymétrique seul, tel que celui de l’échange entre Alice et Bob, assure la confidentialité du message pour le destinataire dont on a la bonne clé publique. HTTPS authentifie le serveur au moyen de son certificat, puis TLS protège les échanges contre la lecture et les modifications en transit. Il emploie pour les données des **clés de session symétriques**, avec des opérations plus efficaces pour chiffrer le trafic.

### Partie C — Réseaux

### Q14

#### Solution

Marc a envoyé quatre requêtes `ping` et n’a reçu aucune réponse en 3 060 ms, d’où 100 % de pertes. Il a ciblé `192.168.100.115` alors que Bob est sur le réseau `192.168.110.0/24` avec l’identifiant hôte 115. La commande correcte est **`ping 192.168.110.115`**.

### Q15

#### Solution

Les trois premiers octets du masque valent chacun 255. Le dernier, `11100000`, vaut $128 + 64 + 32 = 224$. Le masque est **`255.255.255.224`**, soit un préfixe `/27`.

### Q16

#### Solution

Il reste cinq bits pour la partie hôte. Le bloc comprend donc **32 adresses** ($2^5$), de `192.168.110.96` à `192.168.110.127`. La première est l’adresse du sous-réseau et la dernière est l’adresse de diffusion. Il y a donc **30 adresses attribuables à des postes**, de `192.168.110.97` à `192.168.110.126`.

### Q17

#### Solution

On décompose 134 en puissances de deux de la façon suivante.

$$134 = 128 + 4 + 2$$

Les bits de poids 128, 4 et 2 valent 1. Les autres valent 0. Sur huit bits, 134 s’écrit **`10000110`**.

### Q18

#### Solution

On effectue un ET avec le masque sur le dernier octet. Les trois premiers octets restent `192.168.110`.

| Poste | Dernier octet en binaire | ET avec `11100000` | Sous-réseau |
| --- | --- | --- | --- |
| Bob | `01110011` | `01100000` | `192.168.110.96/27` |
| Zoé | `10000110` | `10000000` | `192.168.110.128/27` |
| Marc | `10011001` | `10000000` | `192.168.110.128/27` |

Zoé et Marc sont sur le même sous-réseau. Si la question suppose que seul le `ping` direct dans ce sous-réseau aboutit, la réponse est **la commande n° 2**, `ping 192.168.110.153`. Avec un routage opérationnel et des réponses autorisées entre sous-réseaux, le `ping` vers Bob peut également aboutir. Le bilan de pertes seul est donc compatible avec les deux commandes.

## Bilan

Le codage de Shannon-Fano utilise la profondeur des feuilles pour représenter les symboles par des codes de longueurs différentes. En SQL, les clés relient les tables et permettent de viser un enregistrement précis. Le masque jetable illustre les opérations inverses modulo 26, tandis qu’un masque IPv4 détermine l’adresse du sous-réseau par un ET bit à bit.

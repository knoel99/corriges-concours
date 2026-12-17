# Bac général Terminale — NSI (spécialité) — 26-NSIJ1ME1 2026 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3c7aebb65a1f9741de6f7f7aaccda1f585dc901a#diff-7bbe67c855521151c62c6e6e7ee9ff11c615822095486af8d03847fd84aa4b45) |

## Présentation du sujet

L’épreuve du 16 juin 2026 dure 3 h 30, sans calculatrice. Les trois exercices indépendants sont à traiter. Le premier porte sur l’adressage IPv4, le routage et la sécurité des échanges (6 points). Le deuxième étudie le jeu du Recto-Verso par le codage binaire et les parcours de graphe (6 points). Le troisième modélise un débat par un arbre et une base de données relationnelle (8 points).

## Exercice 1 — Partie A · Configuration IP du site3

### Q1

#### Solution

Chaque octet est écrit sur huit bits en base deux.

```text
Adresse IP : 10101100.00010000.00100000.00001111
Masque     : 11111111.11111111.11110000.00000000
```

### Q2

#### Solution

Le masque `/20` laisse 12 bits à la partie hôte. Pour obtenir la première adresse du bloc, on met ces bits à 0. Pour obtenir la dernière, on les met à 1.

| Adresse | Valeur |
|---|---|
| Réseau | `172.16.32.0` |
| Première utilisable | `172.16.32.1` |
| Dernière utilisable | `172.16.47.254` |
| Diffusion | `172.16.47.255` |

Après exclusion de l’adresse réseau et de l’adresse de diffusion, il reste **4 094 adresses utilisables**.

$$2^{12} - 2 = 4094$$

La passerelle occupe `172.16.47.254`. Il reste donc 4 093 adresses pour les autres équipements, de `172.16.32.1` à `172.16.47.253`.

### Q3

#### Solution

Il faut remplacer **`gateway 172.16.48.254` par `gateway 172.16.47.254`**. L’adresse configurée est hors du sous-réseau du site3. L’adresse testée appartient au site3, répond au test et correspond à la dernière adresse utilisable, conformément à la convention du lycée.

### Q4

#### Solution

Le bloc `/30` contient quatre adresses. Il s’étend de `192.168.0.8` (adresse réseau) à `192.168.0.11` (diffusion). On peut attribuer **`192.168.0.9/30` à R2** et **`192.168.0.10/30` à R4**.

## Exercice 1 — Partie B · Routage dynamique

### Q5

#### Solution

Le chemin indiqué est **R2 → R3 → R4 → R5**. Il emprunte trois liens, donc son **coût RIP est 3**.

### Q6

#### Solution

La liaison directe R2–R4 permettrait le chemin **R2 → R4 → R5**, de coût RIP 2. Le chemin observé coûte 3. Le lien direct peut être indisponible, par exemple si une de ses interfaces est hors service. Si seul ce lien est coupé, le trajet observé par R3 et le trajet R2 → R1 → R4 → R5 ont tous deux le coût minimal de 3.

### Q7

#### Solution

On souhaite **maximiser le débit et minimiser le coût**. Avec la formule fournie, augmenter le débit d’une liaison diminue son coût.

### Q8

#### Solution

La figure 1 du PDF rattache le site4 à R2 et place la sortie vers Internet en R5, accessible par R4. En appliquant la formule de l’énoncé avec les débits en bit/s, on obtient les coûts suivants.

| Type de liaison | Coût |
|---|---:|
| Ethernet (10 Mbit/s) | 10 |
| Fast Ethernet (100 Mbit/s) | 1 |
| Fibre optique (4 Gbit/s) | 0,025 |

Depuis R2, un premier lien vers R3 ou R4 coûte déjà 10. Le passage par R1 coûte 1, puis R1 → R3 → R4 → R5 emprunte trois fibres. En particulier, depuis R1, passer par R3 coûte 0,05 jusqu’à R4, contre 1 en allant directement à R4.

**Chemin de coût minimal** · site4 → R2 → R1 → R3 → R4 → R5 → Internet.

$$C = 1 + 3 \times 0{,}025$$

$$\boxed{C = 1{,}075}$$

Ce coût est celui des liaisons entre les routeurs du lycée. Le sujet ne chiffre ni l’accès depuis le site4 ni la liaison entre R5 et Internet.

## Exercice 1 — Partie C · Sécurisation des échanges

### Q9

#### Solution

**Alice et Bob peuvent préférer le chiffrement asymétrique avec des clés publiques authentifiées.** En l’absence de secret partagé préalable, chacun peut chiffrer un message avec la clé publique du destinataire. Le destinataire le déchiffre avec sa clé privée, qu’il garde secrète. L’authentification de la clé publique permet de s’assurer qu’elle appartient au bon correspondant.

### Q10

#### Solution

**HTTPS protège les échanges HTTP par TLS.** Le chiffrement assure la confidentialité des messages, le contrôle d’intégrité permet de détecter une modification et le certificat permet au client d’authentifier le serveur. En HTTP simple, le contenu des messages circule en clair.

## Exercice 2 — Partie A · Représentation binaire des configurations

### Q1

#### Solution

Les neuf jetons ont chacun deux faces possibles, indépendamment les uns des autres. Il existe donc **512 configurations**.

$$2^9 = 512$$

### Q2

#### Solution

En notant 1 une face Recto et 0 une face Verso, la figure 1 (page 6 du PDF) donne les trois lignes `001`, `001` et `110`.

| Étape | Ligne 1 | Ligne 2 | Ligne 3 |
|---|:---:|:---:|:---:|
| Départ | `001` | `001` | `110` |
| Après « ligne 1 » | `110` | `001` | `110` |
| Après « ligne 2 » | `110` | `110` | `110` |
| Après « colonne 2 » | `100` | `100` | `100` |

Il reste six jetons sur leur face Verso. **La séquence ne mène pas à la victoire.**

### Q3

#### Solution

La lecture de la figure 1, ligne par ligne et de gauche à droite, donne `001001110`. En numérotant à partir de 0 depuis la droite, les bits à 1 sont aux rangs 6, 3, 2 et 1.

$$n = 64 + 8 + 4 + 2$$

$$\boxed{n = 78}$$

### Q4

#### Solution

L’ajout d’un bit à droite multiplie la valeur du préfixe par deux, puis ajoute le nouveau bit.

```python
def representant(bits):
    entier = 0
    for bit in bits:
        entier = 2 * entier + bit
    return entier
```

### Q5

#### Solution

```python
def xor_etendu(l_x, l_y):
    resultat = []
    for i in range(len(l_x)):
        resultat.append(xor(l_x[i], l_y[i]))
    return resultat
```

### Q6

#### Solution

```python
def configurations_suivantes(config):
    config_bin = binaire(config)
    voisins = []
    for nom in coups_possibles:
        coup = coups_possibles[nom]
        suivante = xor_etendu(config_bin, coup)
        voisins.append(representant(suivante))
    return voisins
```

## Exercice 2 — Partie B · Graphe des configurations

### Q7

#### Solution

Le coup qui permet de passer de $x$ à $y$ retourne un ensemble de jetons. Appliqué une deuxième fois, il retourne ces mêmes jetons dans l’autre sens et ramène à $x$. **Ce coup donne donc aussi l’arête de $y$ vers $x$.**

### Q8

#### Solution

La matrice d’adjacence comporte une ligne et une colonne par configuration, soit **262 144 entiers**, zéros compris.

$$512^2 = 2^{18}$$

Deux coups distincts laissent des faces différentes sur au moins une case, donc chaque sommet a huit voisins distincts. Le dictionnaire stocke 512 clés entières et 4 096 entrées dans les listes de voisins, soit **4 608 entiers**.

$$512 + 512 \times 8 = 4608$$

Le dictionnaire est donc plus économe selon le nombre d’entiers stockés.

### Q9

#### Solution

```python
def parcours_profondeur(graphe, configuration, vus):
    vus.append(configuration)
    for s in graphe[configuration]:
        if s not in vus:
            parcours_profondeur(graphe, s, vus)
```

### Q10

#### Solution

La victoire est représentée par neuf bits à 1, soit l’entier 511. Après construction du dictionnaire `graphe` des configurations, on vérifie si la victoire est absente de la liste des sommets atteints depuis 4.

```python
graphe = {config: configurations_suivantes(config) for config in range(512)}
vus = []
parcours_profondeur(graphe, 4, vus)
victoire = representant([1] * 9)
print(victoire not in vus)
```

Le résultat est `True`. **La configuration 4 est perdante.**

### Q11

#### Solution

Le **parcours en largeur** explore les configurations par distance croissante depuis le départ. Chaque arête représente un coup. La première fois où la victoire est atteinte, le nombre de coups est donc minimal. Pour retrouver le chemin, on mémorise le prédécesseur de chaque sommet lors de sa découverte.

## Exercice 3 — Partie A · Structure arborescente des arguments

### Q1

#### Solution

Le point de départ du débat est **la racine** de l’arbre.

### Q2

#### Solution

**Un arbre de débat peut être non binaire.** Une affirmation peut recevoir plus de deux arguments directs. Par exemple, la racine de la figure 1 du PDF possède quatre enfants, alors qu’un nœud d’un arbre binaire en a au plus deux.

### Q3

#### Solution

| Attribut | Type |
|---|---|
| `contenu` | `str` |
| `sorte` | `str` |
| `arguments` | `list` d’objets `Affirmation` |
| `nb_likes` | `int` |
| `nb_dislikes` | `int` |

### Q4

#### Solution

```python
assert argument.sorte == ""
self.arguments.append(argument)
argument.sorte = "pour"
```

### Q5

#### Solution

```python
def nb_contre(self):
    nombre = 0
    for argument in self.arguments:
        if argument.sorte == "contre":
            nombre += 1
    return nombre
```

### Q6

#### Solution

`mystere` renvoie **le plus grand nombre d’arguments contre directement rattachés à un même nœud** parmi tous les nœuds du sous-arbre de `self`, `self` compris.

### Q7

#### Solution

```python
def evaluation(self):
    total = self.nb_likes - self.nb_dislikes
    for arg in self.arguments:
        if arg.sorte == "pour":
            total = total + arg.evaluation()
        else:
            total = total - arg.evaluation()
    return total
```

Un argument rattaché est de sorte `pour` ou `contre`. Le parcours ajoute récursivement le score des premiers et soustrait celui des seconds. Pour une feuille, le résultat est la différence entre ses propres likes et dislikes.

## Exercice 3 — Partie B · Base de données des utilisateurs et de leurs contributions

### Q8

#### Solution

Les propositions **a), c) et d)** relèvent du SGBD. Il gère les droits d’accès, la durabilité des données et les accès concurrents. La récupération après une panne matérielle s’appuie sur des mécanismes adaptés, tels que les sauvegardes. L’alimentation relève de l’infrastructure et les connexions HTTPS du serveur web.

### Q9

#### Solution

**`email`** aurait pu servir de clé primaire si chaque compte avait obligatoirement une adresse électronique distincte. Elle aurait alors identifié exactement une ligne de `utilisateur`.

### Q10

#### Solution

```sql
SELECT COUNT(*)
FROM affirmation
WHERE nb_likes >= 50;
```

### Q11

#### Solution

```sql
SELECT affirmation.contenu, affirmation.nb_likes
FROM affirmation
JOIN utilisateur ON affirmation.auteur = utilisateur.pseudo
WHERE affirmation.sorte = 'sujet'
  AND utilisateur.prenom = 'Pierre'
  AND utilisateur.nom = 'Durand';
```

### Q12

#### Solution

La requête vise à obtenir **le contenu d’une affirmation et celui d’un argument contre qui lui répond directement et qui a au moins deux fois autant de likes qu’elle**. La condition de jointure doit être `rep.aff_repondue = aff.id_aff`. Les noms `affirmation_repondue` et `id_affirmation` utilisés dans l’énoncé sont absents du schéma, si bien que la requête telle qu’écrite échoue.

### Q13

#### Solution

```sql
INSERT INTO reaction (aff_reagie, utilisateur, sorte)
VALUES (108, 'i<3descartes', 'like');

UPDATE affirmation
SET nb_likes = nb_likes + 1
WHERE id_aff = 108;
```

### Q14

#### Solution

`reaction.utilisateur` est une **clé étrangère** vers `utilisateur.pseudo`. Supprimer d’abord le compte laisserait des réactions qui pointent vers un utilisateur absent, ce que la contrainte d’intégrité référentielle empêche.

### Q15

#### Solution

```sql
UPDATE affirmation
SET auteur = NULL
WHERE auteur = 'i<3rgpd';

DELETE FROM reaction
WHERE utilisateur = 'i<3rgpd';

DELETE FROM utilisateur
WHERE pseudo = 'i<3rgpd';
```

## Bilan

Le masque IPv4 détermine le sous-réseau et la plage d’adresses utilisables. Le choix d’un itinéraire repose sur le coût propre au protocole, tandis que TLS protège les échanges applicatifs. Dans le jeu, chaque coup est un XOR et le graphe distingue l’accessibilité de la recherche d’un chemin minimal. Pour le débat, les méthodes récursives combinent les résultats des sous-arbres et les opérations SQL respectent les liens entre les tables.

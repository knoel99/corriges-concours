# CCINP TSI — Informatique 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Opus 5.5 | max · standard | 18/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/17a049827448eebbabfe3eb8b0ff6cb4c502d0db#diff-887f7b88205adf2ac440854b0ea0356bc0673fbd2fc2846ef5d26152fef5996c) |

## Présentation du sujet

Épreuve spécifique d'informatique de la filière TSI, session 2019 : durée 3 heures, calculatrices interdites, réponses à rendre sur le Document Réponse (11 pages). Le sujet comporte six parties et 20 questions, autour de la sécurisation de l'accès du personnel d'une entreprise à cinq sites de production : codage des employés, distance de Levenshtein, interrogation SQL d'une base de données, codage des couleurs RGB et lecture d'une trame cachée dans la photo d'un employé par les bits de poids faible.

- **Partie I (Q1)** : dénombrement des possibilités du codage (site sur 3 bits, séquence de 7 caractères parmi 'A'…'G').
- **Partie II (Q2 à Q6)** : distance de Levenshtein — exemple détaillé, matrice de programmation dynamique, complexité, filtrage des codes trop proches deux à deux, pourcentage de codes nuls.
- **Partie III (Q7 à Q11)** : champ `site` codé comme un masque binaire (1, 2, 4, 8, 16) et quatre requêtes SQL sur la base Personnel (tables Employes et ListeCategories, annexe page 12).
- **Partie IV (Q12, Q13)** : codage RGB des couleurs.
- **Partie V (Q14, Q15)** : conversions entier ↔ binaire (fonctions `bin2` et `num`).
- **Partie VI (Q16 à Q20)** : décodage de la trame de 8 pixels cachée dans la photo : fonctions `lettre`, `bpf`, analyse de `valeur_delta`, lecture des 7 lettres et reconstruction du code complet.

Notions mobilisées : chaînes et listes Python, programmation dynamique, complexité, modèle relationnel et SQL (SELECT, WHERE, JOIN, GROUP BY, COUNT, ORDER BY), arithmétique binaire et bit de poids faible, images avec PIL (`getpixel`, `size`).

**Figures.** La figure 1 (la même photo sans code, puis avec code) est une illustration. La figure 2 schématise la trame de l'exemple : le pixel de référence, qui porte le site 3, puis les blocs D, A, B, G, E, F, C, deux blocs consécutifs étant séparés de delta. Elle concorde avec les exemples de la partie VI (`num_site` donne 3, `lecture_lettres` donne `'DABGEFC'`).

## Partie I — Présentation

### Q1

#### Solution

Le code d'un employé est un entier compris entre 1 et 5 (son site d'origine, codé en machine sur 3 bits) suivi d'une séquence de 7 caractères pris parmi les 7 lettres 'A' à 'G'.

- Nombre maximal d'employés par site : chacune des 7 positions offre 7 choix, d'où

$$7^7 = 823543$$

codes possibles par site.
- Nombre maximal de sites géré par ce type de codage : le numéro de site est codé sur 3 bits, soit

$$2^3 = 8$$

sites possibles.

L'entreprise compte 5 sites ($5 \leq 8$) et au plus 100 employés par site ($100 \leq 823543$) : **la technique de codage est suffisante** pour gérer le personnel de cette entreprise, avec une large marge.

## Partie II — Distance de Levenshtein

### Q2

#### Solution

Les deux chaînes commencent par 'Aut' et finissent par 'e' ; seules les 4e, 5e et 6e positions diffèrent, une substitution par position suffit. Les trois transformations demandées sont :

| Étape | s avant | Transformation | Code Python | s après |
|---|---|---|---|---|
| 1 | `'Auttame'` | substitution du 4e caractère : 't' → 'o' | `s = s[:3] + 'o' + s[4:]` | `'Autoame'` |
| 2 | `'Autoame'` | substitution du 5e caractère : 'a' → 'm' | `s = s[:4] + 'm' + s[5:]` | `'Automme'` |
| 3 | `'Automme'` | substitution du 6e caractère : 'm' → 'n' | `s = s[:5] + 'n' + s[6:]` | `'Automne'` |

Une autre suite de même coût emploie les trois opérations citées par l'énoncé : substitution 't' → 'o' (`s = s[:3] + 'o' + s[4:]`, `'Autoame'`), suppression du 'a' (`s = s[:4] + s[5:]`, `'Autome'`), puis insertion d'un 'n' (`s = s[:5] + 'n' + s[5:]`, `'Automne'`).

Coût : trois opérations élémentaires de coût 1 chacune, donc

$$\boxed{d(\texttt{Auttame}, \texttt{Automne}) = 3}$$

(la matrice de la question Q3, appliquée à ces deux chaînes, confirme que 3 est bien le minimum).

### Q3

#### Solution

Avec chaine1 = 'GAZ' ($n = 3$) et chaine2 = 'LA' ($m = 2$), la matrice $d$ est indicée de 0 à $n$ en ligne (préfixes de 'GAZ') et de 0 à $m$ en colonne (préfixes de 'LA') ; elle a donc 4 lignes et 3 colonnes.

Après la ligne 14 (initialisation $d[i,0] := i$ et $d[0,j] := j$) :

$$d = \begin{pmatrix}
0 & 1 & 2 \\
1 & 0 & 0 \\
2 & 0 & 0 \\
3 & 0 & 0
\end{pmatrix}$$

Après la ligne 26 (remplissage complet par la récurrence) :

$$d = \begin{pmatrix}
0 & 1 & 2 \\
1 & 1 & 2 \\
2 & 2 & 1 \\
3 & 3 & 2
\end{pmatrix}$$

La distance de Levenshtein est $d[n,m] = d[3,2]$ :

$$\boxed{d(\texttt{GAZ}, \texttt{LA}) = 2}$$

(par exemple : substitution de 'G' en 'L' donnant 'LAZ', puis suppression de 'Z' donnant 'LA').

### Q4

#### Solution

Les deux boucles imbriquées (lignes 15 à 26) effectuent $n \times m$ itérations, chacune en temps constant (une comparaison et un minimum de trois entiers). La complexité en temps dans le pire des cas est donc

$$\boxed{O(n \times m)}$$

La matrice $d$ occupe $(n+1)(m+1)$ entiers : la complexité en mémoire est également $O(n \times m)$.

### Q5

#### Solution

Un code est « mauvais » s'il existe un autre code de la liste dont la distance de Levenshtein est inférieure ou égale à 3 ; il est alors remplacé en place par le code nul `'0000000'`. La fonction ne retourne rien (NoneType) : elle modifie la liste sur place. (L'introduction de la partie II parle d'une distance « inférieure à la valeur 3 » ; on suit le seuil de la question, « inférieure ou égale ».)

```python
def levenshtein(chaine1, chaine2):
    n = len(chaine1)
    m = len(chaine2)
    d = [[0] * (m + 1) for i in range(n + 1)]
    for i in range(n + 1):
        d[i][0] = i
    for j in range(m + 1):
        d[0][j] = j
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if chaine1[i - 1] == chaine2[j - 1]:
                coutSubstitution = 0
            else:
                coutSubstitution = 1
            d[i][j] = min(d[i - 1][j] + 1,        # suppression
                          d[i][j - 1] + 1,        # insertion
                          d[i - 1][j - 1] + coutSubstitution)  # substitution
    return d[n][m]


def code_bon_lvs(table_code):
    codes = list(table_code)   # photographie de la liste initiale
    for i in range(len(codes)):
        for j in range(len(codes)):
            if i != j and levenshtein(codes[i], codes[j]) <= 3:
                table_code[i] = '0000000'   # code nul
                break
    # aucun return : la fonction retourne None et modifie la liste en place
```

### Q6

#### Solution

```python
def pourcentage_lvs(table_code):
    nb_nuls = 0
    for code in table_code:
        if code == '0000000':
            nb_nuls = nb_nuls + 1
    return str(round(100 * nb_nuls / len(table_code))) + '%'
```

Le résultat est une chaîne composée d'un entier (arrondi à l'entier inférieur ou supérieur, au choix) suivi de '%', par exemple `'17%'`.

## Partie III — Gestion des données

Schéma de la base Personnel : Employes(id, nom, prenom, email, age, code, site, code_categorie) et ListeCategories(id, categorie), avec `code_categorie` clé étrangère vers `ListeCategories.id`. Le champ `site` est un masque binaire : 1 = site 1, 2 = site 2, 4 = site 3, 8 = site 4, 16 = site 5 (le site d'origine n'y figure jamais).

### Q7

#### Solution

```python
def liste_site(valeur):
    if valeur < 0 or valeur > 31:    # 31 = 1 + 2 + 4 + 8 + 16
        return []
    sites = []
    for k in range(5):
        if (valeur // 2**k) % 2 == 1:    # chiffre de rang k en base 2
            sites.append(k + 1)
    return sites
```

Vérifications : `liste_site(21)` → 21 = 16 + 4 + 1 → `[1, 3, 5]` ; `liste_site(50)` → 50 > 31 → `[]` (l'énoncé parle de « chaîne vide » mais l'exemple et la signature `liste_site(int) -> list` montrent une liste vide : on retourne `[]`).

### Q8

#### Solution

La sélection $\sigma_{age>50}$ se traduit par `WHERE age > 50`, la projection $\pi_{nom,prenom,age}$ par la liste des colonnes du `SELECT` :

```sql
SELECT nom, prenom, age
FROM Employes
WHERE age > 50;
```

### Q9

#### Solution

Accéder **uniquement** aux sites 3 et 4 en plus du site d'origine correspond au masque $4 + 8 = 12$ :

```sql
SELECT email
FROM Employes
WHERE site = 12;
```

(Dans l'annexe, seule Flore Esteban a `site = 12` : son email est `flore.esteban`.)

### Q10

#### Solution

Jointure entre Employes et ListeCategories sur la clé étrangère, filtre sur l'âge, tri alphabétique sur le nom :

```sql
SELECT E.nom, L.categorie
FROM Employes E
JOIN ListeCategories L ON E.code_categorie = L.id
WHERE E.age >= 20
ORDER BY E.nom ASC;
```

### Q11

#### Solution

Regroupement par âge avec comptage, tri décroissant sur le nombre d'employés :

```sql
SELECT age, COUNT(*) AS nb
FROM Employes
GROUP BY age
ORDER BY nb DESC;
```

(Vérification sur l'annexe : 22 ans apparaît 2 fois — Alain Tanguy et Jacques Serin.)

## Partie IV — Codage des couleurs

### Q12

#### Solution

- Pixel bleu : $(0, 0, 255)$ en décimal, soit `00 00 FF` en hexadécimal (`#0000FF`).
- Pixel blanc : $(255, 255, 255)$ en décimal, soit `FF FF FF` en hexadécimal (`#FFFFFF`).
- Un pixel au format RGB $(10, 10, 10)$ a ses trois composantes égales : c'est un **gris**, très foncé puisque proche de 0 (`0A 0A 0A` en hexadécimal).

### Q13

#### Solution

Chaque composante R, G, B est codée sur 8 bits, soit 256 valeurs par composante :

$$\boxed{256^3 = 2^{24} = 16777216 \text{ couleurs possibles}}$$

## Partie V — Codage de l'information

### Q14

#### Solution

```python
def bin2(n):
    s = bin(n)[2:]       # enlève le préfixe '0b'
    while len(s) < 3:
        s = '0' + s      # complète à au moins 3 digits
    return s
```

Vérifications : `bin2(45)` → `bin(45) = '0b101101'` → `'101101'` ; `bin2(1)` → `'1'` → `'001'`.

### Q15

#### Solution

```python
def num(s):
    if len(s) == 0:
        return -1
    n = 0
    for c in s:
        n = 2 * n
        if c == '1':
            n = n + 1
    return n
```

Vérifications : `num('101')` = 4 + 0 + 1 = 5 ; `num('')` = -1.

## Partie VI — Décodage de l'information

Données de l'exemple : image `a123.bmp` de taille `imx, imy = (277, 250)`, pixel de référence `posi = (30, 20)` de valeur `px = (2, 57, 139)`.

### Q16

#### Solution

Le caractère 'A' est associé à 001 (valeur 1), 'B' à 010 (valeur 2), …, 'G' à 111 (valeur 7) : le caractère associé à un triplet de valeur décimale $v$ est donc la lettre d'indice $v - 1$ de la chaîne `'ABCDEFG'`. Avec la fonction `num` de Q15 :

```python
def lettre(s):
    return 'ABCDEFG'[num(s) - 1]
```

Vérifications : `lettre('001')` → `num('001') = 1` → `'A'` ; `lettre('101')` → `num('101') = 5` → `'E'`. (Le triplet '000', réservé au caractère 'W', n'est pas traité.)

### Q17

#### Solution

```python
def bpf(im, posi):
    px = im.getpixel(posi)
    return str(px[0] % 2) + str(px[1] % 2) + str(px[2] % 2)
```

Le bit de poids faible de chaque composante vaut `px[k] % 2`. Vérification : `px = (2, 57, 139)` donne `2 % 2 = 0`, `57 % 2 = 1`, `139 % 2 = 1`, soit `'011'`.

### Q18

#### Solution

La fonction calcule, à partir du pixel de référence, l'écart `delta` entre deux blocs consécutifs de la trame. Elle forme `inter = (R + G + B) % 87 + 40` (car $128 - 41 = 87$), donc `inter` est un entier de $[40, 126]$ ; si `inter` est impair elle retourne `inter + 1`, sinon `inter`. Dans les deux cas la valeur retournée est **paire** et comprise entre 40 et 126. Toutes ces valeurs sont atteintes : la somme R + G + B prend toutes les valeurs de 0 à 765, donc son reste modulo 87 toutes celles de 0 à 86.

$$\boxed{\text{valeur\_delta retourne } 2\mathbb{Z} \cap [40, 126] = \{40, 42, \ldots, 126\}}$$

Exemple : pour `px = (2, 57, 139)`, la somme vaut 198, $198 \bmod 87 = 24$, `inter` = 64 (pair), donc la fonction retourne 64.

### Q19

#### Solution

```python
def lecture_lettres(im, posi):
    delta = valeur_delta(im, posi)
    imx, imy = im.size
    msg = ''
    for indice in range(1, 8):                       # les 7 blocs de lettres
        pos = position_bloc(posi, delta, imx, indice)
        msg = msg + lettre(bpf(im, pos))
    return msg
```

### Q20

#### Solution

La fonction `lecture_code` assemble le numéro de site lu dans le pixel de référence et les 7 lettres lues dans la trame :

```python
def lecture_code(im, posi):
    num = num_site(im, posi)          # ex. 3   (bpf = '011')
    msg = lecture_lettres(im, posi)   # ex. 'DABGEFC'
    return str(num) + msg             # '3DABGEFC'
```

Elle **reconstitue le code complet de l'employé sur 8 caractères** — numéro du site d'origine suivi des 7 lettres — tel qu'il est stocké dans le champ `code` de la table Employes ; pour l'exemple de la partie VI, elle retourne `'3DABGEFC'`.

## Bilan

- **Dénombrement** : un code à $k$ positions offrant chacune $q$ choix donne $q^k$ codes ; un entier codé sur $p$ bits désigne $2^p$ valeurs (Q1).
- **Distance de Levenshtein** : programmation dynamique sur une matrice $(n+1) \times (m+1)$, récurrence $d[i,j] = \min(d[i-1,j]+1,\ d[i,j-1]+1,\ d[i-1,j-1]+c)$ avec $c \in \{0,1\}$ selon l'égalité des caractères ; complexité $O(n \times m)$ en temps et en mémoire (Q2 à Q4). Deux codes sont jugés trop proches si leur distance vaut au plus 3 : remplacement par le code nul et pourcentage de codes nuls (Q5, Q6).
- **Masque binaire** : le champ `site` vaut la somme des puissances de 2 associées aux sites autorisés (1, 2, 4, 8, 16) ; le bit de rang $k$ s'obtient par `(valeur // 2**k) % 2` (Q7).
- **SQL** : projection + sélection (`SELECT … WHERE`), jointure sur clé étrangère (`JOIN … ON`), agrégat avec regroupement (`GROUP BY`, `COUNT(*)`) et tri (`ORDER BY … DESC`) (Q8 à Q11).
- **RGB** : 8 bits par composante, $256^3 = 2^{24}$ couleurs ; composantes toutes égales = gris (Q12, Q13).
- **Bits de poids faible** : le bit de poids faible d'une composante vaut `px % 2` ; la trame de 8 pixels (pixel de référence du site + 7 pixels de lettres, espacés de `delta`) se décode avec `getpixel`, `position_bloc`, `bpf`, `lettre` ; les lettres 'A'…'G' sont codées sur 3 bits ('A' = 001, …, 'G' = 111) et `valeur_delta` garantit un écart pair entre 40 et 126 (Q14 à Q20).

# CCINP TSI — Informatique 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Opus 5.5 | max · standard | 18/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/17a049827448eebbabfe3eb8b0ff6cb4c502d0db#diff-b2bb48bee9d2b4618d238aeb22454c9972dd2e1fb4b7e6fab73a744811d9d5db) |

## Présentation du sujet

Épreuve spécifique d'informatique de la filière TSI, session 2019 : durée 3 heures, calculatrices interdites, réponses à rendre directement sur le Document Réponse (11 pages, cadres de taille limitée). Le sujet comporte six parties et 20 questions, autour de la sécurisation de l'accès du personnel d'une entreprise à cinq sites de production : chaque employé reçoit une carte avec photo (contenant un code caché) et puce.

- **Partie I (Q1)** : dénombrement des possibilités du codage (site sur 3 bits, séquence de 7 caractères parmi 'A'…'G').
- **Partie II (Q2 à Q6)** : distance de Levenshtein — exemple détaillé, matrice de programmation dynamique, complexité, filtrage des codes trop proches deux à deux, pourcentage de codes nuls.
- **Partie III (Q7 à Q11)** : champ `site` codé comme un masque binaire (1, 2, 4, 8, 16) et quatre requêtes SQL sur la base Personnel (tables Employes et ListeCategories, annexe page 12).
- **Partie IV (Q12, Q13)** : codage RGB des couleurs.
- **Partie V (Q14, Q15)** : conversions entier ↔ binaire (`bin2`, `num`).
- **Partie VI (Q16 à Q20)** : décodage de la trame de 8 pixels cachée dans la photo par les bits de poids faible : `lettre`, `bpf`, analyse de `valeur_delta`, lecture des 7 lettres, reconstruction du code complet.

Notions du programme mobilisées : chaînes et listes Python (slicing, `len`, `in`, `append`, concaténation), programmation dynamique et complexité, arithmétique binaire (`bin`, `//`, `% 2`), modèle relationnel (clé primaire, clé étrangère) et SQL (SELECT, WHERE, JOIN, GROUP BY, COUNT, ORDER BY), images avec PIL (`Image.open`, `getpixel`, `size`).

Questions abordables à ne pas laisser passer : Q1, Q2, Q7, Q8, Q12, Q13, Q14, Q16, Q20. Questions plus techniques : Q3 (matrice à remplir), Q5 (double boucle + effet de bord), Q9 à Q11 (SQL avec jointure, filtre sur masque, agrégat), Q18 (analyse d'intervalle), Q19 (assemblage des fonctions). Gestion du temps : les parties II et VI concentrent la difficulté (environ 1 h 30 à elles deux) ; les parties IV et V sont rapides (environ 20 min) et rapportent des points sûrs.

**Figures.** La figure 1 (la même photo sans code, puis avec code) est une illustration. La figure 2 schématise la trame de l'exemple : le pixel de référence, qui porte le site 3, puis les blocs D, A, B, G, E, F, C, deux blocs consécutifs étant séparés de delta. Elle concorde avec les exemples de la partie VI (`num_site` donne 3, `lecture_lettres` donne `'DABGEFC'`).

## Partie I — Présentation

Rappel de cours : un entier codé sur $p$ bits prend $2^p$ valeurs distinctes. Pour dénombrer des codes, on compte les choix indépendants de chaque position (principe multiplicatif).

### Q1

> [!INDICATION]
> Le code d'un employé est formé de deux parties indépendantes : un entier (le site) et une séquence de 7 caractères. Dénombrer séparément les possibilités de chaque partie.

> [!INDICATION]
> Chaque caractère de la séquence est choisi parmi 7 lettres : combien de séquences de 7 caractères ? Le site est codé sur 3 bits : combien de numéros de site possibles ?

> [!INDICATION]
> Conclure en comparant aux contraintes de l'énoncé : 5 sites et au plus 100 employés par site.

#### Solution

Le code d'un employé est un entier compris entre 1 et 5 (son site d'origine, codé en machine sur 3 bits) suivi d'une séquence de 7 caractères pris parmi les 7 lettres 'A' à 'G'.

- Nombre maximal d'employés par site : chacune des 7 positions offre 7 choix, d'où

$$7^7 = 823543$$

codes possibles par site.
- Nombre maximal de sites géré par ce type de codage : le numéro de site est codé sur 3 bits, soit

$$2^3 = 8$$

sites possibles.

L'entreprise compte 5 sites ($5 \leq 8$) et au plus 100 employés par site ($100 \leq 823543$) : **la technique de codage est suffisante** pour gérer le personnel de cette entreprise, avec une large marge.

> [!METHODE]
> Pour « le codage est-il suffisant ? », comparer systématiquement la capacité du codage aux deux contraintes de l'énoncé (nombre de sites, nombre d'employés par site).

## Partie II — Distance de Levenshtein

Rappel de cours : la distance de Levenshtein entre deux chaînes est le nombre minimal d'opérations élémentaires (suppression, insertion, substitution d'un seul caractère, coût 1 chacune) pour passer de l'une à l'autre. Pour la calculer, on remplit une matrice $d$ de taille $(n+1) \times (m+1)$ : $d[i,j]$ est la distance entre les $i$ premiers caractères de chaine1 et les $j$ premiers de chaine2. On a la récurrence

$$d[i,j] = \min(d[i-1,j]+1,\ d[i,j-1]+1,\ d[i-1,j-1]+c)$$

où $c = 0$ si les caractères sont égaux, 1 sinon.

### Q2

> [!INDICATION]
> Aligner les deux chaînes caractère par caractère : 'Auttame' et 'Automne' ont le même début 'Aut' et la même fin 'e'. Quelles positions diffèrent ?

> [!INDICATION]
> Une substitution par position différente suffit. Le Document Réponse demande trois séquences : pour chacune, écrire s avant, le nom de la transformation, un code Python par slicing (forme `s = s[:k] + 'x' + s[k+1:]`), et s après.

> [!INDICATION]
> Le coût de la distance est le nombre total d'opérations élémentaires effectuées.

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

> [!PIEGE]
> Ne pas confondre position (1er, 2e, … caractère) et indice Python (qui commence à 0) : le 4e caractère est `s[3]`.

### Q3

> [!INDICATION]
> chaine1 = 'GAZ' donc n = 3 ; chaine2 = 'LA' donc m = 2. La matrice d a donc des indices de 0 à 3 en ligne et de 0 à 2 en colonne. Après la ligne 14, quelles cases sont remplies ?

> [!INDICATION]
> Remplir ensuite case par case, de gauche à droite et de haut en bas, avec la récurrence des lignes 23-26 : min(d[i-1,j]+1, d[i,j-1]+1, d[i-1,j-1]+coût de substitution).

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

> [!METHODE]
> Pour remplir la matrice sans erreur, respecter l'ordre de parcours (i croissant, puis j croissant) : chaque case ne dépend que de cases déjà calculées (à gauche, en haut, en haut à gauche).

### Q4

> [!INDICATION]
> Compter les itérations de la double boucle des lignes 15-26 : combien d'itérations au total, et combien coûte chaque itération ?

> [!INDICATION]
> Ne pas oublier la mémoire : quelle place occupe la matrice d ?

#### Solution

Les deux boucles imbriquées (lignes 15 à 26) effectuent $n \times m$ itérations, chacune en temps constant (une comparaison et un minimum de trois entiers). La complexité en temps dans le pire des cas est donc

$$\boxed{O(n \times m)}$$

La matrice $d$ occupe $(n+1)(m+1)$ entiers : la complexité en mémoire est également $O(n \times m)$.

> [!METHODE]
> En complexité, une boucle imbriquée de $n$ et $m$ itérations avec un corps en temps constant donne $O(n \times m)$ — réflexe à retenir.

### Q5

> [!INDICATION]
> Un code est à remplacer s'il existe un autre code de la liste à distance de Levenshtein au plus 3 : deux boucles imbriquées sur les indices de la liste. Attention : la distance d'un code à lui-même vaut 0, qu'il faut exclure.

> [!INDICATION]
> La distance se calcule avec la fonction levenshtein de l'algorithme de la partie II, à réécrire en Python (matrice d, indices de 0 à n et 0 à m, caractères en Python indicés à partir de 0).

> [!INDICATION]
> La signature annonce un retour NoneType : la fonction modifie la liste en place (remplacer `table_code[i]` par `'0000000'`) et ne fait aucun return. Dès qu'un voisin proche est trouvé, on peut sortir de la boucle interne.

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

> [!PIEGE]
> Sans la condition `i != j`, tout code serait à distance 0 de lui-même et toute la liste serait remplacée par des codes nuls.

> [!METHODE]
> Une fonction annoncée `-> NoneType` agit par effet de bord : elle modifie son argument et ne retourne rien. Photographier la liste (`codes = list(table_code)`) évite de comparer des codes déjà remplacés.

### Q6

> [!INDICATION]
> Un pourcentage rapporte un effectif à un total : quel effectif compter dans la liste, et quel est le total ? Le résultat est une chaîne contenant un entier : comment passer du quotient à un entier, puis de cet entier à une chaîne ?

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

> [!PIEGE]
> Le résultat attendu est une chaîne (`str`), pas un flottant : penser à `str(...)` et au caractère `'%'` final.

## Partie III — Gestion des données

Rappel de cours : dans le modèle relationnel, `SELECT ... FROM ... WHERE ...` fait projection, table et sélection ; `JOIN ... ON A.cle = B.cle` relie deux tables par une clé étrangère ; `GROUP BY colonne` avec `COUNT(*)` compte les lignes par groupe ; `ORDER BY ... DESC` trie par ordre décroissant. Ici, le champ `site` est un masque binaire : 1 = site 1, 2 = site 2, 4 = site 3, 8 = site 4, 16 = site 5 (le site d'origine n'y figure jamais).

### Q7

> [!INDICATION]
> Les valeurs 1, 2, 4, 8, 16 sont des puissances de 2 : écrire 21 en base 2 et comparer ses chiffres à l'exemple `[1, 3, 5]`. Comment lire le chiffre de rang $k$ d'un entier avec `//` et `%` ?

> [!INDICATION]
> Quelles valeurs sont « incorrectes » ? Chercher la plus grande valeur que peut prendre le champ avec cinq sites. Pour le résultat dans ce cas, confronter le texte de l'énoncé à l'exemple `liste_site(50)` et à la signature.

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

> [!METHODE]
> Décoder un masque binaire : le chiffre de rang $k$ de l'écriture de `valeur` en base 2 est `(valeur // 2**k) % 2` ; il vaut 1 exactement quand le site numéro $k+1$ est autorisé.

### Q8

> [!INDICATION]
> Dans $\pi_{nom,prenom,age}\ \sigma_{age>50}(Employes)$, la sélection $\sigma$ filtre des lignes et la projection $\pi$ garde des colonnes : à quelles clauses SQL correspondent-elles ?

#### Solution

```sql
SELECT nom, prenom, age
FROM Employes
WHERE age > 50;
```

(Dans l'annexe, seul Dany Herberts a plus de 50 ans (58) : la requête retourne une seule ligne.)

### Q9

> [!INDICATION]
> « Uniquement les sites 3 et 4 en plus du site d'origine » : quelles puissances de 2 correspondent aux sites 3 et 4, et quelle est leur somme ? Une égalité `=` sur le champ site suffit-elle ?

#### Solution

Accéder **uniquement** aux sites 3 et 4 en plus du site d'origine correspond au masque $4 + 8 = 12$ :

```sql
SELECT email
FROM Employes
WHERE site = 12;
```

(Dans l'annexe, seule Flore Esteban a `site = 12` : son email est `flore.esteban`.)

> [!PIEGE]
> « Uniquement » impose l'égalité `site = 12`, pas `site >= 12` : un employé autorisé aux sites 3, 4 et 5 (masque 28) ne convient pas.

### Q10

> [!INDICATION]
> Le nom est dans Employes, la catégorie dans ListeCategories : quelle clé étrangère relie les deux tables ? « Au moins 20 ans » : inégalité stricte ou large ? Quelle clause trie le résultat, et dans quel sens par défaut ?

#### Solution

```sql
SELECT E.nom, L.categorie
FROM Employes E
JOIN ListeCategories L ON E.code_categorie = L.id
WHERE E.age >= 20
ORDER BY E.nom ASC;
```

> [!METHODE]
> Préfixer les noms de colonnes (`E.nom`, `L.categorie`) dès qu'une jointure réunit plusieurs tables : cela lève toute ambiguïté.

### Q11

> [!INDICATION]
> « Nombre d'employés ayant le même âge » : il faut former un groupe de lignes par âge, puis compter les lignes de chaque groupe. Quelle clause forme les groupes, quelle fonction d'agrégation compte ? « Décrémentale » : sur quelle colonne trier, et dans quel sens ?

#### Solution

```sql
SELECT age, COUNT(*) AS nb
FROM Employes
GROUP BY age
ORDER BY nb DESC;
```

(Vérification sur l'annexe : 22 ans apparaît 2 fois — Alain Tanguy et Jacques Serin.)

## Partie IV — Codage des couleurs

Rappel de cours : en RGB, chaque composante R, G, B est un entier de 0 à 255 (8 bits), soit 256 valeurs, noté de `00` à `FF` en hexadécimal. Si R = G = B, le pixel est gris (d'autant plus foncé que la valeur est faible).

### Q12

> [!INDICATION]
> Bleu pur : quelle composante est au maximum, lesquelles sont nulles ? Pour le blanc, la note de bas de page rappelle que le codage va du plus foncé au plus clair. Comment écrit-on 0 et 255 en hexadécimal sur deux chiffres ?

> [!INDICATION]
> Pour (10, 10, 10), appliquer la règle de la note de bas de page de l'énoncé : composantes identiques = quelle couleur ?

#### Solution

- Pixel bleu : $(0, 0, 255)$ en décimal, soit `00 00 FF` en hexadécimal (`#0000FF`).
- Pixel blanc : $(255, 255, 255)$ en décimal, soit `FF FF FF` en hexadécimal (`#FFFFFF`).
- Un pixel au format RGB $(10, 10, 10)$ a ses trois composantes égales : c'est un **gris**, très foncé puisque proche de 0 (`0A 0A 0A` en hexadécimal).

### Q13

> [!INDICATION]
> Chaque composante offre 256 valeurs indépendantes : combien de triplets (R, G, B) possibles au total ?

#### Solution

Chaque composante R, G, B est codée sur 8 bits, soit 256 valeurs par composante :

$$\boxed{256^3 = 2^{24} = 16777216 \text{ couleurs possibles}}$$

## Partie V — Codage de l'information

Rappel de cours : la fonction `bin(n)` de Python retourne la chaîne `'0b...'` ; le bit de poids faible d'un entier `x` vaut `x % 2`. Dans la photo, une trame de 8 blocs (8 pixels) code l'information : le pixel de référence (indice 0) porte le numéro du site sur ses 3 bits de poids faible, et chaque bloc d'indice 1 à 7 porte une lettre codée sur 3 bits, les blocs étant espacés d'une valeur `delta` calculée à partir du pixel de référence.

### Q14

> [!INDICATION]
> `bin(45)` vaut `'0b101101'` : quelle tranche de cette chaîne faut-il garder ?

> [!INDICATION]
> Que donne ce traitement pour 1 ? Le résultat doit comporter au moins 3 digits : quels caractères ajouter, de quel côté pour ne pas changer la valeur, et jusqu'à quand ?

#### Solution

```python
def bin2(n):
    s = bin(n)[2:]       # enlève le préfixe '0b'
    while len(s) < 3:
        s = '0' + s      # complète à au moins 3 digits
    return s
```

Vérifications : `bin2(45)` → `bin(45) = '0b101101'` → `'101101'` ; `bin2(1)` → `'1'` → `'001'`.

> [!PIEGE]
> `bin(1)` vaut `'0b1'` : sans la complétion à 3 digits, `bin2(1)` retournerait `'1'` au lieu de `'001'`.

### Q15

> [!INDICATION]
> Lire la chaîne de gauche à droite : si `n` est la valeur des chiffres déjà lus, que devient-elle quand un chiffre s'ajoute à droite ? Ne pas oublier le cas particulier imposé par l'énoncé.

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

> [!METHODE]
> Convertir une chaîne binaire en décimal : parcours de gauche à droite, `n = 2*n + bit` (méthode de Horner) — le même schéma sert pour toute base.

## Partie VI — Décodage de l'information

Rappel de cours : avec PIL, `im = Image.open(...)` puis `px = im.getpixel((x, y))` renvoient le triplet RGB du pixel ; `im.size` donne `(largeur, hauteur)`. Le bit de poids faible d'un entier `x` vaut `x % 2`. Codage des lettres : 'A' = 001, 'B' = 010, …, 'G' = 111 (3 bits par lettre, valeur décimale $v$ entre 1 et 7). Données de l'exemple : image de taille `(277, 250)`, `posi = (30, 20)`, `px = (2, 57, 139)`.

### Q16

> [!INDICATION]
> Quelles sont les valeurs décimales de '001' et de '111', et quelle fonction déjà écrite les calcule ? À quel indice de la chaîne `'ABCDEFG'` se trouve la lettre associée à la valeur $v$ ?

#### Solution

Le caractère 'A' est associé à 001 (valeur 1), 'B' à 010 (valeur 2), …, 'G' à 111 (valeur 7) : le caractère associé à un triplet de valeur décimale $v$ est donc la lettre d'indice $v - 1$ de la chaîne `'ABCDEFG'`. Avec la fonction `num` de Q15 :

```python
def lettre(s):
    return 'ABCDEFG'[num(s) - 1]
```

Vérifications : `lettre('001')` → `num('001') = 1` → `'A'` ; `lettre('101')` → `num('101') = 5` → `'E'`. (Le triplet '000', réservé au caractère 'W', n'est pas traité.)

### Q17

> [!INDICATION]
> `im.getpixel(posi)` donne le triplet (R, G, B). Que vaut le bit de poids faible d'un entier pair, d'un entier impair, et quelle opération le calcule ? Le résultat attendu est une chaîne de trois caractères, dans l'ordre R, G, B.

#### Solution

```python
def bpf(im, posi):
    px = im.getpixel(posi)
    return str(px[0] % 2) + str(px[1] % 2) + str(px[2] % 2)
```

Le bit de poids faible de chaque composante vaut `px[k] % 2`. Vérification : `px = (2, 57, 139)` donne `2 % 2 = 0`, `57 % 2 = 1`, `139 % 2 = 1`, soit `'011'` — conforme à l'exemple de l'énoncé.

> [!METHODE]
> `x % 2` est le test de parité, donc le bit de poids faible ; plus généralement, `(x // 2**k) % 2` donne le bit de rang $k$ (Q7).

### Q18

> [!INDICATION]
> Calculer d'abord $128 - 41$ : `inter = (R+G+B) % 87 + 40` est un entier de quel intervalle ? Si `inter` est impair, que vaut `inter + 1` ? Dans tous les cas, quelle parité a le résultat, et dans quel intervalle se trouve-t-il ?

> [!INDICATION]
> Vérifier sur l'exemple `px = (2, 57, 139)` : somme, reste modulo 87, `inter`, valeur retournée. Quelles sont exactement les valeurs retournables (intervalle d'entiers avec une condition de parité) ?

#### Solution

La fonction calcule, à partir du pixel de référence, l'écart `delta` entre deux blocs consécutifs de la trame. Elle forme `inter = (R + G + B) % 87 + 40` (car $128 - 41 = 87$), donc `inter` est un entier de $[40, 126]$ ; si `inter` est impair elle retourne `inter + 1`, sinon `inter`. Dans les deux cas la valeur retournée est **paire** et comprise entre 40 et 126. Toutes ces valeurs sont atteintes : la somme R + G + B prend toutes les valeurs de 0 à 765, donc son reste modulo 87 toutes celles de 0 à 86.

$$\boxed{\text{valeur\_delta retourne } 2\mathbb{Z} \cap [40, 126] = \{40, 42, \ldots, 126\}}$$

Exemple : pour `px = (2, 57, 139)`, la somme vaut 198, $198 \bmod 87 = 24$, `inter` = 64 (pair), donc la fonction retourne 64.

> [!METHODE]
> Pour décrire l'ensemble des valeurs d'une fonction, chercher d'abord les bornes de `inter`, puis l'effet de l'ajustement de parité : ici le résultat parcourt exactement les entiers pairs de [40, 126]. C'est ce `delta` pair et borné qui espacera les blocs de la trame dans l'image.

### Q19

> [!INDICATION]
> Quels paramètres demande `position_bloc`, et quelles fonctions ou données du sujet les fournissent ?

> [!INDICATION]
> Pour un bloc donné, quelles fonctions enchaîner pour passer de sa position à sa lettre ? Quels indices de bloc portent les lettres ?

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

> [!PIEGE]
> La boucle va de 1 à 7 (et non de 0 à 7) : l'indice 0 est le pixel de référence, qui porte le numéro du site et non une lettre. `range(1, 8)` convient.

### Q20

> [!INDICATION]
> Relire le format du code d'un employé (Partie I) : un chiffre (le site) suivi de 7 lettres. Que fait `str(num) + msg` concrètement sur l'exemple ?

#### Solution

La fonction `lecture_code` assemble le numéro de site lu dans le pixel de référence et les 7 lettres lues dans la trame :

```python
def lecture_code(im, posi):
    num = num_site(im, posi)          # ex. 3   (bpf = '011')
    msg = lecture_lettres(im, posi)   # ex. 'DABGEFC'
    return str(num) + msg             # '3DABGEFC'
```

Elle **reconstitue le code complet de l'employé sur 8 caractères** — numéro du site d'origine suivi des 7 lettres — tel qu'il est stocké dans le champ `code` de la table Employes ; pour l'exemple de la partie VI (`bpf(im, posi)` = '011', donc site 3), elle retourne `'3DABGEFC'`.

> [!METHODE]
> Dernière étape d'un décodage : confronter le résultat au format attendu (ici le champ `code` de la table Employes, par ex. '3DABGEFC' pour Pierre Lambert) — c'est le contrôle de cohérence.

## Bilan

- **Dénombrement** : un code à $k$ positions offrant chacune $q$ choix donne $q^k$ codes ; un entier codé sur $p$ bits désigne $2^p$ valeurs (Q1).
- **Distance de Levenshtein** : programmation dynamique sur une matrice $(n+1) \times (m+1)$, récurrence $d[i,j] = \min(d[i-1,j]+1,\ d[i,j-1]+1,\ d[i-1,j-1]+c)$ avec $c \in \{0,1\}$ selon l'égalité des caractères ; complexité $O(n \times m)$ en temps et en mémoire (Q2 à Q4). Deux codes sont jugés trop proches si leur distance vaut au plus 3 : remplacement par le code nul et pourcentage de codes nuls (Q5, Q6).
- **Pièges classiques de Python** : oublier que les indices commencent à 0, oublier d'exclure la comparaison d'un élément à lui-même, confondre retour d'une valeur et modification en place (NoneType), oublier le cas de la chaîne vide.
- **Masque binaire** : le champ `site` vaut la somme des puissances de 2 associées aux sites autorisés (1, 2, 4, 8, 16) ; le bit de rang $k$ s'obtient par `(valeur // 2**k) % 2` (Q7).
- **SQL** : projection + sélection (`SELECT … WHERE`), jointure sur clé étrangère (`JOIN … ON`), agrégat avec regroupement (`GROUP BY`, `COUNT(*)`) et tri (`ORDER BY … DESC`) (Q8 à Q11). Attention aux mots-clés comme « uniquement » qui imposent une égalité.
- **RGB** : 8 bits par composante, $256^3 = 2^{24}$ couleurs ; composantes toutes égales = gris (Q12, Q13).
- **Bits de poids faible** : le bit de poids faible d'une composante vaut `px % 2` ; la trame de 8 pixels (pixel de référence du site + 7 pixels de lettres, espacés de `delta`) se décode avec `getpixel`, `position_bloc`, `bpf`, `lettre` ; les lettres 'A'…'G' sont codées sur 3 bits ('A' = 001, …, 'G' = 111) et `valeur_delta` garantit un écart pair entre 40 et 126 (Q14 à Q20).

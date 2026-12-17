# Agro-Véto TB — Algorithmique et informatique 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

## 1 — Fonctions auxiliaires

> [!INDICATION]
> Chaque ligne de la matrice doit être un objet distinct pour qu’une affectation dans une ligne laisse les autres intactes.

**1a–b.** Le maximum se choisit après une comparaison. Une nouvelle liste est construite à chaque itération de la compréhension extérieure.

```python
def maximum(a, b):
    if a >= b:
        return a
    return b

def zeros(n, p):
    return [[0] * p for _ in range(n)]
```

## 2 — Sous-suites communes

> [!INDICATION]
> Dans la terminologie du sujet, une « sous-chaîne » conserve seulement l’ordre des caractères. Leurs positions peuvent être séparées. Suivez donc deux indices qui n’avancent pas toujours ensemble.

**2a–b.** La longueur est 4 : le sujet donne `ATGC` comme une solution de longueur maximale, et ce mot a quatre caractères. Une autre solution est `AAGC` (positions 1, 2, 4, 5 dans le premier mot et 2, 5, 6, 7 dans le second, en numérotant à partir de 1).

**2c–d.** Parmi les propositions, seule `CG` convient. Les trois solutions complètes sont `CT`, `CG` et `TG`, obtenues en supprimant exactement une lettre de `CTG`. Le mot entier ne se retrouve pas dans l’ordre requis dans `TCGTA`.

**2e–f.** Les fonctions attendues sont **1 et 4** pour des mots recherchés non vides. Si le mot recherché est vide, la fonction 4 accède à une case inexistante dès que le texte possède un caractère. La fonction 1 couvre aussi cette convention. On l’utilise sur les deux textes :

```python
def estSousChaine1(ch, ssch):
    i = j = 0
    while i < len(ch) and j < len(ssch):
        if ch[i] == ssch[j]:
            j += 1
        i += 1
    return j == len(ssch)

def sousChaineCommune(chaine1, chaine2, sschaine):
    return estSousChaine1(chaine1, sschaine) and estSousChaine1(chaine2, sschaine)
```

## 3 — Programmation dynamique

> [!INDICATION]
> Ajoutez au tableau une ligne et une colonne pour les préfixes vides. Pour retrouver un mot, demandez-vous quelle case a fourni la valeur courante et à quel moment une lettre a été ajoutée.

**3a–b.** Le tableau a $n+1$ lignes et $p+1$ colonnes. À l’indice $i,j$ il stocke une longueur pour des préfixes de longueurs $i,j$. La dernière lettre occupe donc l’indice Python $i-1$ ou $j-1$.

```python
def lplscc(chaine1, chaine2):
    n, p = len(chaine1), len(chaine2)
    L = zeros(n + 1, p + 1)
    for i in range(1, n + 1):
        for j in range(1, p + 1):
            if chaine1[i - 1] == chaine2[j - 1]:
                L[i][j] = 1 + L[i - 1][j - 1]
            else:
                L[i][j] = maximum(L[i - 1][j], L[i][j - 1])
    return L[n][p]
```

**3c.** Pour les lignes $\varnothing,C,T,G$ et colonnes $\varnothing,T,C,G,T$, on trouve
$$\begin{pmatrix}0&0&0&0&0\\0&0&1&1&1\\0&1&1&1&2\\0&1&1&2&2\end{pmatrix}.$$

**3d.** Partir de la case $(n,p)$. Si les lettres terminales coïncident, les enregistrer une seule fois puis remonter en diagonale. Sinon remonter vers une case du dessus ou de gauche de même valeur que la case actuelle. Une égalité entre prédécesseurs autorise l’un ou l’autre. Arrêter quand l’un des indices est nul, puis inverser les lettres recueillies.

**3e.** Le tableau contient $(n+1)(p+1)$ valeurs et chaque case intérieure demande un nombre constant d’opérations. Le temps est donc $O(np)$ pour des chaînes non vides, auquel s’ajoute au plus $n+p$ pas de reconstruction. Énumérer tous les choix de positions des deux mots peut en revanche produire $2^n2^p$ couples à examiner.

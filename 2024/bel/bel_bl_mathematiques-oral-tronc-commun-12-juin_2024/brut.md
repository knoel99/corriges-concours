# BEL BL — Mathématiques (oral, tronc commun) — 12 juin 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f848c5a6d3f0c87310dc01f7be710615243c4324#diff-1bfa5ae6fe4bbe8ac6d9f15785ba5bebcce9307620dfb816814fbce08cd6886b) |

## Présentation du sujet

La planche du 12 juin de l’oral de l’ENS Paris, voie B/L, comprend deux exercices à présenter dans l’ordre de son choix. Le premier étudie une probabilité binomiale et sa limite par la loi faible des grands nombres. Le second porte sur les vecteurs propres et la diagonalisation à partir d’un modèle d’évolution de populations. L’énoncé prévoit 90 minutes de préparation et environ 30 minutes d’interrogation.

## Exercice 1

### Q1

#### Solution

Posons $S_n=X_1+\cdots+X_n$. Comme les variables de Bernoulli sont indépendantes et de même paramètre, $S_n$ suit la loi $\mathcal B(n,p)$. Pour $n$ valant successivement 1, 2, 3 et 4, les seuils entiers de la somme sont 0, 1, 1 et 2. On obtient

$$
\boxed{f_1(p)=1-p}
$$

$$
\boxed{f_2(p)=(1-p)^2+2p(1-p)}
$$

$$
\boxed{f_3(p)=(1-p)^3+3p(1-p)^2}
$$

$$
\boxed{f_4(p)=(1-p)^4+4p(1-p)^3+6p^2(1-p)^2}
$$

### Q2

#### Solution

Comme $S_n$ est à valeurs entières, son seuil est $\lfloor n/2\rfloor$. La formule de la loi binomiale donne

$$
f_n(p)=\sum_{k=0}^{\lfloor n/2\rfloor}\binom nk p^k(1-p)^{n-k}
$$

Le produit de $p^k$ par $(1-p)^{n-k}$ a pour degré $n$. Les coefficients binomiaux sont constants en $p$. **La fonction $f_n$ est donc polynomiale de degré au plus $n$.**

### Q3

#### Solution

Posons $\overline X_n=S_n/n$ et fixons $p\ne 1/2$. Les variables $X_i$ sont indépendantes, de même loi, d’espérance $p$ et de variance finie. Pour l’écart strictement positif $\delta=|p-1/2|$, la loi faible des grands nombres donne

$$
\mathbb P\bigl(|\overline X_n-p|\ge\delta\bigr)\xrightarrow[n\to+\infty]{}0
$$

Si $p<1/2$, l’événement $\{\overline X_n>1/2\}$ est inclus dans $\{|\overline X_n-p|\ge\delta\}$. Sa probabilité $1-f_n(p)$ tend donc vers zéro, d’où

$$
\boxed{\lim_{n\to+\infty}f_n(p)=1}
$$

Si $p>1/2$, l’événement $\{\overline X_n\le 1/2\}$ est inclus dans $\{|\overline X_n-p|\ge\delta\}$. Sa probabilité est $f_n(p)$, d’où

$$
\boxed{\lim_{n\to+\infty}f_n(p)=0}
$$

## Exercice 2

Les repères Q4 à Q8 correspondent, dans l’ordre, aux questions (1), (2), (3), (4a) et (4b) de l’exercice.

### Q4

#### Solution

La règle d’évolution donne $Au=2u$, $Av=3v$ et $Aw=\tfrac12 w$. Les vecteurs de population sont non nuls et les trois valeurs propres sont distinctes. **La famille $(u,v,w)$ est libre.** Son espace engendré a donc pour dimension 3. **Elle n’est ni génératrice ni une base de $\mathbb R^4$.**

### Q5

#### Solution

Notons $(e_1,e_2,e_3,e_4)$ la base canonique de $\mathbb R^4$. Prenons

$$
\boxed{A=\begin{pmatrix}
2 & 0 & 0 & 0\\
0 & 3 & 0 & 0\\
0 & 0 & \tfrac12 & 0\\
0 & 0 & 0 & 1
\end{pmatrix}}
$$

Avec **$u=e_1$, $v=e_2$ et $w=e_3$**, les trois premières colonnes donnent les facteurs d’évolution voulus. La matrice et les trois vecteurs ont des coefficients positifs ou nuls, et les vecteurs sont non nuls.

### Q6

#### Solution

Pour $y$ dans $\mathbb R^4$, notons $m(y)$ la somme de ses coordonnées. Les vecteurs donnés ont pour masses $m(u)=3$ et $m(v)=6$, en grammes. Leur différence est à coordonnées positives ou nulles, et sa masse vaut 3 grammes.

$$
v-u=\begin{pmatrix}1\\1\\1\\0\end{pmatrix}
$$

Par linéarité de $A$ et d’après les facteurs d’évolution de $u$ et $v$,

$$
A(v-u)=3v-2u
$$

La masse de $A(v-u)$ vaut $3\cdot 6-2\cdot 3$, soit 12 grammes. En divisant $v-u$ par 3, on obtient un vecteur de population de masse 1 gramme dont la masse le lendemain est 4 grammes.

$$
\boxed{x=\frac13\begin{pmatrix}1\\1\\1\\0\end{pmatrix}}
$$

### Q7

#### Solution

Pour $B$, la première ligne de l’équation propre en coordonnées $(a,b)$ donne $b=(\lambda-3)a$. Ainsi $a\ne 0$ pour un vecteur propre. En substituant dans la seconde ligne et en divisant par $a$, on obtient

$$
(\lambda-4)(\lambda-3)=2
$$

Cette équation équivaut à $(\lambda-2)(\lambda-5)=0$. En prenant $a=1$, on trouve $b=-1$ pour la valeur propre 2 et $b=2$ pour la valeur propre 5. Les matrices de passage et diagonale correspondantes sont

$$
P_B=\begin{pmatrix}1 & 1\\-1 & 2\end{pmatrix}
$$

$$
D_B=\begin{pmatrix}2 & 0\\0 & 5\end{pmatrix}
$$

Pour $C$, la forme triangulaire donne les valeurs propres $\tfrac12$ et $4$.

Pour $\lambda=\tfrac12$, la seconde ligne de l’équation propre impose $b=-a$. Pour $\lambda=4$, la première ligne impose $a=0$ et la seconde est alors vérifiée. On prend

$$
P_C=\begin{pmatrix}1 & 0\\-1 & 1\end{pmatrix}
$$

$$
D_C=\begin{pmatrix}\tfrac12 & 0\\0 & 4\end{pmatrix}
$$

Dans chaque cas, les deux colonnes de la matrice de passage sont des vecteurs propres associés à des valeurs propres distinctes. Les matrices $P_B$ et $P_C$ sont donc inversibles, et on a

$$
\boxed{B=P_BD_BP_B^{-1}}
$$

$$
\boxed{C=P_CD_CP_C^{-1}}
$$

### Q8

#### Solution

Dans $A$, le bloc $B$ agit sur les deux premières coordonnées et le bloc $C$ sur les deux dernières. En complétant les vecteurs propres de chaque bloc par des zéros aux deux autres coordonnées, on obtient les colonnes de la matrice suivante.

$$
\boxed{P_A=\begin{pmatrix}
1 & 1 & 0 & 0\\
-1 & 2 & 0 & 0\\
0 & 0 & 1 & 0\\
0 & 0 & -1 & 1
\end{pmatrix}}
$$

Ces colonnes forment une base propre de $A$, car elles sont associées aux quatre valeurs propres distinctes, dans l’ordre $(2,5,\tfrac12,4)$.

Cette base montre que $3$ n’est pas une valeur propre de $A$. La matrice de la question (4) ne peut donc vérifier $Av=3v$ pour un vecteur non nul $v$. On traite ainsi la question (4) indépendamment des hypothèses initiales sur les populations.

Soit $T$ la matrice qui échange les coordonnées 2 et 3. L’échange de ces deux lignes et de ces deux colonnes de $A$ donne $A'$, donc

$$
A'=TAT^{-1}
$$

Soit $z$ un vecteur propre de $A$ associé à $\lambda$. Le changement de base donne

$$
A'(Tz)=T(Az)
$$

Par linéarité, $T(Az)=\lambda Tz$. L’image de la base propre de $A$ par $T$ donne ainsi une base propre de $A'$, formée des colonnes de

$$
\boxed{P_{A'}=\begin{pmatrix}
1 & 1 & 0 & 0\\
0 & 0 & 1 & 0\\
-1 & 2 & 0 & 0\\
0 & 0 & -1 & 1
\end{pmatrix}}
$$

Les valeurs propres associées restent, dans cet ordre, $(2,5,\tfrac12,4)$.

## Bilan

La limite de $f_n(p)$ vaut 1 sous le seuil $p=1/2$ et 0 au-dessus. Dans le modèle de population, la linéarité de la masse et de l’évolution permet d’obtenir le vecteur demandé sans connaître les coefficients de $A$. Pour les matrices numériques, les bases propres des deux blocs donnent celle de $A$, puis l’échange des coordonnées 2 et 3 donne celle de $A'$.

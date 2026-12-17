# CCINP TSI — Maths 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/de98d4527c75cc46c5669965c4a57a0d8840e0b0#diff-8c0a85a6f27b1ce80a635f60d2a437766efa12b9606a773fec856bfc9617e0b0) |

## Présentation du sujet

Épreuve spécifique de mathématiques de la filière TSI, durée 4 heures, calculatrices interdites. Le sujet comporte un exercice et deux problèmes indépendants, soit 44 questions au total.

- **Exercice (Q1 à Q9)** : divergence de la série harmonique, démontrée par la minoration $e^x \geq 1+x$ et un produit télescopique ; application probabiliste à une urne (loi de Bernoulli, espérance $H_n$).
- **Problème 1 (Q10 à Q27)** : matrices tridiagonales $M_n$ à diagonale unité vérifiant $a_k b_k = -1$ — exemple $n = 3$ (polynôme caractéristique, valeurs propres, vecteurs propres, conjugaison), cas $n = 2$ (diagonalisabilité dans $\mathbb{R}$ puis dans $\mathbb{C}$, déterminant), suite de Fibonacci et fonction Python récursive (schéma d'appels, complexité, version itérative), puis déterminant $d_n = \det M_n = F_n$.
- **Problème 2 (Q28 à Q44)** : minimum $m = \inf_{(a,b) \in \mathbb{R}^2} \int_0^1 \frac{(x^2 - ax - b)^2}{1+x}\,\mathrm{d}x$ — étude des intégrales $I_n = \int_0^1 \frac{x^n}{1+x}\,\mathrm{d}x$, produit scalaire $\langle P, Q \rangle = \int_0^1 \frac{P(x)Q(x)}{1+x}\,\mathrm{d}x$ et projection orthogonale de $X^2$ sur $\mathbb{R}_1[X]$, puis méthode par fonction de deux variables (point critique unique, minimum atteint).

Notions mobilisées : séries numériques (séries de Riemann), étude des variations de fonctions, probabilités discrètes (loi de Bernoulli, linéarité de l'espérance), réduction des matrices (polynôme caractéristique, diagonalisabilité, conjugaison), suites récurrentes linéaires d'ordre 2, algorithmique et complexité, déterminants, intégration, produits scalaires et projection orthogonale, fonctions de deux variables (points critiques et condition nécessaire d'extremum).

## Exercice — Autour de la série harmonique

### Q1

#### Solution

Soit $(u_n)_{n \geq 0}$ une suite de nombres réels ou complexes. La série $\sum_{n \geq 0} u_n$ **converge** si la suite des sommes partielles $S_n = \sum_{k=0}^{n} u_k$ admet une limite finie lorsque $n \to +\infty$ ; cette limite est la **somme** de la série. Dans le cas contraire, la série diverge.

### Q2

#### Solution

La série de Riemann $\sum_{n \geq 1} \frac{1}{n^\alpha}$ converge si et seulement si $\alpha > 1$ :

$$\boxed{\sum_{n \geq 1} \frac{1}{n^\alpha} \text{ converge } \iff \alpha > 1.}$$

### Q3

#### Solution

Soit $g : x \mapsto e^x - 1 - x$ sur $\mathbb{R}$. Alors $g'(x) = e^x - 1$, qui s'annule en $x = 0$ uniquement, est négative sur $]-\infty, 0[$ et positive sur $]0, +\infty[$ : $g$ admet un minimum global en $0$, avec $g(0) = 0$. Donc $g(x) \geq 0$ pour tout réel $x$, soit

$$\boxed{\forall x \in \mathbb{R},\ e^x \geq 1 + x.}$$

### Q4

#### Solution

Appliquée à $x = \frac{1}{k}$ (Q3), l'inégalité $e^x \geq 1 + x$ donne $e^{1/k} \geq 1 + \frac{1}{k}$ pour tout $k \geq 1$. Les facteurs étant positifs, on peut multiplier ces inégalités pour $k = 1, \dots, n$.

$$e^{H_n} = \prod_{k=1}^{n} e^{1/k} \geq \prod_{k=1}^{n} \left(1 + \frac{1}{k}\right).$$

Or $1 + \frac{1}{k} = \frac{k+1}{k}$, donc le produit télescope :

$$\prod_{k=1}^{n} \frac{k+1}{k} = \frac{2}{1} \cdot \frac{3}{2} \cdots \frac{n+1}{n} = n+1.$$

D'où

$$\boxed{\forall n \geq 1,\ e^{H_n} \geq n+1.}$$

### Q5

#### Solution

D'après Q4, $e^{H_n} \geq n+1$, et $n+1 \to +\infty$, donc par minoration :

$$\boxed{\lim_{n \to +\infty} e^{H_n} = +\infty.}$$

Comme $\ln$ tend vers $+\infty$ en $+\infty$ et que $H_n = \ln\left(e^{H_n}\right)$, on en déduit

$$\lim_{n \to +\infty} H_n = +\infty.$$

La suite des sommes partielles de la série harmonique diverge vers $+\infty$ : **la série harmonique $\sum \frac{1}{n}$ diverge.**

### Q6

#### Solution

$Z_n = \sum_{k=1}^{n} X_k$ est le **nombre de fois où la boule noire est tirée** au cours des $n$ tirages.

### Q7

#### Solution

Avant le $k$-ième tirage, l'urne contient la boule noire initiale et les $k-1$ boules blanches ajoutées lors des tirages précédents, soit $k$ boules au total, dont une seule noire. Le tirage est uniforme parmi ces $k$ boules, donc

$$\mathbb{P}(X_k = 1) = \frac{1}{k}, \qquad \mathbb{P}(X_k = 0) = \frac{k-1}{k}.$$

Ainsi $X_k$ suit une **loi de Bernoulli de paramètre $\frac{1}{k}$** et

$$\boxed{\mathbb{E}(X_k) = \frac{1}{k}.}$$

### Q8

#### Solution

Par linéarité de l'espérance :

$$\mathbb{E}(Z_n) = \sum_{k=1}^{n} \mathbb{E}(X_k) = \sum_{k=1}^{n} \frac{1}{k} = H_n.$$

$$\boxed{\mathbb{E}(Z_n) = H_n.}$$

### Q9

#### Solution

On cherche $n$ tel que $\mathbb{E}(Z_n) = H_n \geq 4$, c'est-à-dire $e^{H_n} \geq e^4$. D'après Q4, $e^{H_n} \geq n+1$. Comme $e^4 \in \,]54, 55[$, on a $e^4 < 55$, donc pour $n = 54$ :

$$e^{H_{54}} \geq 55 > e^4,$$

d'où $H_{54} > 4$.

$$\boxed{n = 54 \text{ convient : on obtient en moyenne plus de 4 fois la boule noire.}}$$

## Problème 1 — Étude de matrices tridiagonales particulières

L'énoncé indique que $k$ va de $1$ à $n$. On retient $1 \leq k \leq n-1$, car chacune des deux diagonales voisines de la diagonale principale comporte $n-1$ coefficients.

Pour $n \geq 2$, on considère $n-1$ couples $(a_k, b_k) \in \mathbb{C}^2$ vérifiant $a_k b_k = -1$ et la matrice

$$M_n = \begin{pmatrix}
1 & b_1 & 0 & \cdots & 0 \\
a_1 & 1 & b_2 & \ddots & \vdots \\
0 & a_2 & 1 & \ddots & 0 \\
\vdots & \ddots & \ddots & \ddots & b_{n-1} \\
0 & \cdots & 0 & a_{n-1} & 1
\end{pmatrix},$$

et on pose $M_1 = (1)$.

### Partie I — Un exemple dans $M_3(\mathbb{C})$

Ici $n = 3$, $a_1 = a_2 = -1$, $b_1 = b_2 = 1$ :

$$M_3 = \begin{pmatrix} 1 & 1 & 0 \\ -1 & 1 & 1 \\ 0 & -1 & 1 \end{pmatrix}.$$

### Q10

#### Solution

On a $a_1 b_1 = a_2 b_2 = (-1) \times 1 = -1$, et la matrice $\begin{pmatrix} 1 & 1 & 0 \\ -1 & 1 & 1 \\ 0 & -1 & 1 \end{pmatrix}$ est bien de la forme générale $M_3$ avec diagonale de $1$, sur-diagonale $(b_1, b_2) = (1, 1)$ et sous-diagonale $(a_1, a_2) = (-1, -1)$ : $M_3$ vérifie bien les données de l'énoncé.

### Q11

#### Solution

$$M_3 - I_3 = \begin{pmatrix} 0 & 1 & 0 \\ -1 & 0 & 1 \\ 0 & -1 & 0 \end{pmatrix}.$$

Ses colonnes $C_1 = (0, -1, 0)^T$, $C_2 = (1, 0, -1)^T$, $C_3 = (0, 1, 0)^T = -C_1$ vérifient : $C_1$ et $C_2$ sont non colinéaires, donc

$$\operatorname{rg}(M_3 - I_3) = 2.$$

Par le théorème du rang, $\dim \ker(M_3 - I_3) = 3 - 2 = 1 \geq 1$ : la matrice $M_3 - I_3$ n'est pas injective, donc **$1$ est valeur propre de $M_3$**, et c'est un réel.

### Q12

#### Solution

$$X I_3 - M_3 = \begin{pmatrix} X-1 & -1 & 0 \\ 1 & X-1 & -1 \\ 0 & 1 & X-1 \end{pmatrix}.$$

En développant par rapport à la première ligne :

$$
\begin{aligned}
\chi_{M_3}(X) &= (X-1)\left[(X-1)^2 + 1\right] + 1 \cdot \left[(X-1) - 0\right] \\
&= (X-1)\left[(X-1)^2 + 2\right] \\
&= (X-1)(X^2 - 2X + 3).
\end{aligned}
$$

Le trinôme $X^2 - 2X + 3$ a pour discriminant $\Delta = 4 - 12 = -8 < 0$ : il n'a pas de racine réelle. Donc

$$\boxed{\chi_{M_3}(X) = (X-1)(X^2 - 2X + 3), \text{ non scindé dans } \mathbb{R}.}$$

### Q13

#### Solution

Pour une matrice $A \in M_n(\mathbb{C})$, $\det A = (-1)^n \chi_A(0)$. Ici :

$$\det M_3 = -\chi_{M_3}(0) = -\left[(-1) \times 3\right] = 3.$$

$$\boxed{\det M_3 = 3.}$$

### Q14

#### Solution

Dans $\mathbb{C}$, $\chi_{M_3}(X) = (X-1)\left[(X-1)^2 + 2\right]$ admet trois racines simples :

$$1, \qquad 1 + i\sqrt{2}, \qquad 1 - i\sqrt{2}.$$

Ce sont trois valeurs propres complexes distinctes de $M_3$ : une seule est réelle ($\lambda = 1$), les deux autres sont conjuguées ($\mu = 1 + i\sqrt{2}$ et $\overline{\mu} = 1 - i\sqrt{2}$). Le polynôme caractéristique étant scindé dans $\mathbb{C}$ à racines simples, **$M_3$ est diagonalisable dans $\mathbb{C}$**, et chaque sous-espace propre est de dimension $1$ (racine simple).

### Q15

#### Solution

$E_\lambda(M_3) = \ker(M_3 - I_3)$. Pour $X = (x_1, x_2, x_3)^T$ :

$$(M_3 - I_3)X = \begin{pmatrix} x_2 \\ -x_1 + x_3 \\ -x_2 \end{pmatrix} = 0 \iff x_2 = 0 \text{ et } x_3 = x_1.$$

Donc $E_1(M_3) = \operatorname{Vect}\left((1, 0, 1)^T\right)$, et une base est

$$\boxed{\left\{ \begin{pmatrix} 1 \\ 0 \\ 1 \end{pmatrix} \right\}.}$$

### Q16

#### Solution

D'une part :

$$M_3 \begin{pmatrix} p \\ i\sqrt{2} \\ -p \end{pmatrix} = \begin{pmatrix} p + i\sqrt{2} \\ -2p + i\sqrt{2} \\ -p - i\sqrt{2} \end{pmatrix},$$

et d'autre part :

$$(1 + i\sqrt{2}) \begin{pmatrix} p \\ i\sqrt{2} \\ -p \end{pmatrix} = \begin{pmatrix} p + i\sqrt{2}\,p \\ i\sqrt{2} - 2 \\ -p - i\sqrt{2}\,p \end{pmatrix}.$$

L'égalité des premières coordonnées donne $i\sqrt{2} = i\sqrt{2}\,p$, soit $p = 1$ ; on vérifie que $p = 1$ satisfait aussi les deux autres ($-2 + i\sqrt{2} = i\sqrt{2} - 2$ et $-1 - i\sqrt{2} = -1 - i\sqrt{2}$). Donc

$$\boxed{p = 1,}$$

et $\begin{pmatrix} 1 \\ i\sqrt{2} \\ -1 \end{pmatrix}$ est vecteur propre de $M_3$ pour $\mu = 1 + i\sqrt{2}$. Comme $\mu$ est racine simple de $\chi_{M_3}$, une base de $E_\mu(M_3)$ est

$$\boxed{\left\{ \begin{pmatrix} 1 \\ i\sqrt{2} \\ -1 \end{pmatrix} \right\}.}$$

### Q17

#### Solution

Soit $N \in M_3(\mathbb{R})$ et soit $X \in M_{3,1}(\mathbb{C})$ un vecteur propre de $N$ associé à $z \in \mathbb{C}$. Alors $X \neq 0$ et $NX = zX$. En passant au conjugué (les coefficients de $N$ sont réels, donc $\overline{N} = N$) :

$$N\overline{X} = \overline{NX} = \overline{zX} = \overline{z}\,\overline{X}.$$

Comme $X \neq 0$, on a $\overline{X} \neq 0$. Ainsi $\overline{X}$ est vecteur propre de $N$ associé à la valeur propre $\overline{z}$.

Pour $N = M_3$ (matrice réelle), $z = \mu = 1 + i\sqrt{2}$ et $X = (1, i\sqrt{2}, -1)^T$ (Q16), on en déduit que le vecteur $\overline{X} = \begin{pmatrix} 1 \\ -i\sqrt{2} \\ -1 \end{pmatrix}$ est vecteur propre de $M_3$ pour $\overline{\mu} = 1 - i\sqrt{2}$. Une base de $E_{\overline{\mu}}(M_3)$ est donc

$$\boxed{\left\{ \begin{pmatrix} 1 \\ -i\sqrt{2} \\ -1 \end{pmatrix} \right\}.}$$

### Partie II — Cas général dans $M_2(\mathbb{C})$

Ici $n = 2$ :

$$M_2 = \begin{pmatrix} 1 & b_1 \\ a_1 & 1 \end{pmatrix}, \qquad a_1 b_1 = -1.$$

### Q18

#### Solution

$$\chi_{M_2}(X) = \det \begin{pmatrix} X-1 & -b_1 \\ -a_1 & X-1 \end{pmatrix} = (X-1)^2 - a_1 b_1.$$

Comme $a_1 b_1 = -1$ :

$$\boxed{\chi_{M_2}(X) = (X-1)^2 + 1.}$$

### Q19

#### Solution

Si $a_1, b_1$ sont réels, $\chi_{M_2}(X) = (X-1)^2 + 1 \geq 1 > 0$ pour tout $X \in \mathbb{R}$ : le polynôme caractéristique n'a **aucune racine réelle**, donc $M_2$ n'a pas de valeur propre réelle.

- **Diagonalisable dans $\mathbb{R}$ ?** Non : une matrice réelle diagonalisable dans $\mathbb{R}$ a son polynôme caractéristique scindé dans $\mathbb{R}$.
- **Trigonalisable dans $\mathbb{R}$ ?** Non : en dimension finie, une matrice réelle est trigonalisable dans $\mathbb{R}$ si et seulement si son polynôme caractéristique est scindé dans $\mathbb{R}$, ce qui n'est pas le cas ici.

### Q20

#### Solution

Dans $\mathbb{C}$, $\chi_{M_2}(X) = (X-1)^2 + 1 = \bigl(X - (1+i)\bigr)\bigl(X - (1-i)\bigr)$ est scindé à deux racines simples $1+i$ et $1-i$. Le polynôme caractéristique de $M_2$ est donc scindé dans $\mathbb{C}$ à racines simples : **oui, $M_2$ est diagonalisable dans $\mathbb{C}$**.

### Q21

#### Solution

$$\det M_2 = 1 \times 1 - b_1 a_1 = 1 - a_1 b_1 = 1 - (-1) = 2.$$

$$\boxed{\det M_2 = 2.}$$

### Partie III — La suite de Fibonacci

$F_0 = F_1 = 1$ et $\forall n \geq 0,\ F_{n+2} = F_{n+1} + F_n$.

### Q22

#### Solution

Initialisation : $F_0 = 1 \in \mathbb{N}$ et $F_1 = 1 \in \mathbb{N}$. Hérédité : si $F_n \in \mathbb{N}$ et $F_{n+1} \in \mathbb{N}$, alors $F_{n+2} = F_{n+1} + F_n \in \mathbb{N}$. Par récurrence (double), $\forall n \in \mathbb{N},\ F_n \in \mathbb{N}$.

### Q23

#### Solution

L'équation caractéristique de la récurrence $F_{n+2} = F_{n+1} + F_n$ est $r^2 = r + 1$, soit $r^2 - r - 1 = 0$, de racines

$$\varphi = \frac{1+\sqrt{5}}{2}, \qquad \psi = \frac{1-\sqrt{5}}{2} = -\frac{1}{\varphi}.$$

Il existe donc $A, B \in \mathbb{R}$ tels que $\forall n \geq 0,\ F_n = A\varphi^n + B\psi^n$. Avec $F_0 = F_1 = 1$ :

$$
\begin{cases}
A + B = 1 \\
A\varphi + B\psi = 1
\end{cases}
\implies A = \frac{1-\psi}{\varphi-\psi} = \frac{\varphi}{\sqrt{5}}, \quad B = 1 - A = -\frac{\psi}{\sqrt{5}}.
$$

D'où

$$\boxed{\forall n \in \mathbb{N},\ F_n = \frac{\varphi^{n+1} - \psi^{n+1}}{\sqrt{5}}, \quad \varphi = \frac{1+\sqrt{5}}{2},\ \psi = \frac{1-\sqrt{5}}{2}.}$$

### Q24

#### Solution

**a)** Schéma des appels récursifs de `Fibo(4)` :

```text
Fibo(4)
|-- Fibo(3)
|   |-- Fibo(2)
|   |   |-- Fibo(1) -> 1
|   |   `-- Fibo(0) -> 1
|   `-- Fibo(1) -> 1
`-- Fibo(2)
    |-- Fibo(1) -> 1
    `-- Fibo(0) -> 1
```

**b)** Dans l'arbre de `Fibo(4)`, `Fibo(2)` est appelé à la fois directement et via `Fibo(3)`. La fonction ne garde pas en mémoire le résultat du premier appel. Pour de grandes valeurs de $n$, elle recalcule ainsi des sous-arbres entiers à de nombreux niveaux, ce qui multiplie les appels.

**c)** La boucle effectue une seule addition par nouveau terme et conserve seulement les deux derniers termes de la suite. Le nombre d'additions est donc linéaire en $n$ et le nombre de variables est constant.

```python
def FiboV2(n):
    ''' n : entier naturel.
    Renvoie la valeur de Fn '''
    if n <= 1:
        return 1
    a, b = 1, 1        # a = F0, b = F1
    for k in range(2, n + 1):
        a, b = b, a + b   # b vaut alors Fk
    return b
```

### Partie IV — Calcul du déterminant dans le cas général

On note $d_n = \det M_n$.

### Q25

#### Solution

$$d_1 = \det(1) = 1.$$

$$d_2 = \det \begin{pmatrix} 1 & b_1 \\ a_1 & 1 \end{pmatrix} = 1 - a_1 b_1 = 2.$$

Pour $d_3$, en développant par rapport à la première ligne :

$$
\begin{aligned}
d_3 &= \det \begin{pmatrix} 1 & b_1 & 0 \\ a_1 & 1 & b_2 \\ 0 & a_2 & 1 \end{pmatrix} \\
&= 1 \cdot (1 - a_2 b_2) - b_1 \cdot (a_1 - 0) \\
&= (1 + 1) - a_1 b_1 = 2 + 1 = 3.
\end{aligned}
$$

$$\boxed{d_1 = 1, \quad d_2 = 2, \quad d_3 = 3.}$$

### Q26

#### Solution

Soit $n \geq 1$. La dernière ligne de $M_{n+2}$ est $(0, \dots, 0, a_{n+1}, 1)$. En développant $\det M_{n+2}$ par rapport à cette dernière ligne :

$$d_{n+2} = a_{n+1} \cdot C_{n+2,\,n+1} + 1 \cdot C_{n+2,\,n+2},$$

où $C_{i,j} = (-1)^{i+j} \Delta_{i,j}$ désigne le cofacteur. On a $C_{n+2,\,n+2} = d_{n+1}$ car la sous-matrice obtenue en supprimant la dernière ligne et la dernière colonne est $M_{n+1}$.

Le mineur $\Delta_{n+2,\,n+1}$ est le déterminant de la matrice obtenue en supprimant la dernière ligne et l'avant-dernière colonne de $M_{n+2}$ ; la dernière colonne de cette sous-matrice est $(0, \dots, 0, b_{n+1})^T$, et en développant par rapport à cette colonne, il ne reste que le terme $b_{n+1} d_n$. Ainsi $\Delta_{n+2,\,n+1} = b_{n+1} d_n$, et comme $(-1)^{(n+2)+(n+1)} = -1$ :

$$
\begin{aligned}
d_{n+2} &= d_{n+1} - a_{n+1} \cdot (b_{n+1} d_n) \\
&= d_{n+1} - (a_{n+1} b_{n+1}) d_n \\
&= d_{n+1} + d_n.
\end{aligned}
$$

$$\boxed{\forall n \geq 1,\ d_{n+2} = d_{n+1} + d_n.}$$

### Q27

#### Solution

Les suites $(d_n)_{n \geq 1}$ et $(F_n)_{n \geq 1}$ vérifient la même relation de récurrence $u_{n+2} = u_{n+1} + u_n$ (Q26 et définition de Fibonacci) et ont les mêmes valeurs initiales : $d_1 = 1 = F_1$ et $d_2 = 2 = F_2$. Par récurrence, elles coïncident :

$$\boxed{\forall n \geq 1,\ d_n = F_n.}$$

## Problème 2 — Calcul d'une borne inférieure

On étudie

$$m = \inf_{(a,b) \in \mathbb{R}^2} \int_0^1 \frac{(x^2 - ax - b)^2}{1+x}\,\mathrm{d}x,$$

avec $E = \mathbb{R}[X]$ et $\mathbb{R}_1[X]$ le sous-espace des polynômes de degré $\leq 1$.

### Partie I — Étude d'une suite d'intégrales

$I_n = \int_0^1 \frac{x^n}{1+x}\,\mathrm{d}x$.

### Q28

#### Solution

$$I_0 = \int_0^1 \frac{1}{1+x}\,\mathrm{d}x = \left[\ln(1+x)\right]_0^1 = \ln 2.$$

$$\boxed{I_0 = \ln 2.}$$

### Q29

#### Solution

Pour tout $n \geq 0$ :

$$I_n + I_{n+1} = \int_0^1 \frac{x^n + x^{n+1}}{1+x}\,\mathrm{d}x = \int_0^1 \frac{x^n(1+x)}{1+x}\,\mathrm{d}x = \int_0^1 x^n\,\mathrm{d}x = \frac{1}{n+1}.$$

$$\boxed{\forall n \geq 0,\ I_n + I_{n+1} = \frac{1}{n+1}.}$$

### Q30

#### Solution

D'après Q29 et Q28 :

- $I_1 = 1 - I_0 = 1 - \ln 2$ ;
- $I_2 = \frac{1}{2} - I_1 = \frac{1}{2} - 1 + \ln 2 = \ln 2 - \frac{1}{2}$ ;
- $I_3 = \frac{1}{3} - I_2 = \frac{1}{3} - \ln 2 + \frac{1}{2} = \frac{5}{6} - \ln 2$ ;
- $I_4 = \frac{1}{4} - I_3 = \frac{1}{4} - \frac{5}{6} + \ln 2 = \ln 2 - \frac{7}{12}$.

On retrouve bien

$$\boxed{I_4 = -\frac{7}{12} + \ln 2.}$$

### Q31

#### Solution

Pour $x \in [0, 1]$ et $n \geq 0$, on a $0 \leq x^{n+1} \leq x^n$, donc $\frac{x^{n+1}}{1+x} \leq \frac{x^n}{1+x}$ et, par positivité de l'intégrale :

$$I_{n+1} \leq I_n.$$

La suite $(I_n)_{n \geq 0}$ est **décroissante**.

### Q32

#### Solution

$(I_n)$ est décroissante (Q31) et minorée par $0$ (intégrande positive), donc elle converge vers un réel $\ell \geq 0$. En passant à la limite dans Q29 ($I_n + I_{n+1} = \frac{1}{n+1} \to 0$) :

$$2\ell = 0, \quad \text{donc} \quad \ell = 0.$$

$$\boxed{(I_n) \text{ converge et } \lim_{n \to +\infty} I_n = 0.}$$

### Q33

#### Solution

Montrons par récurrence que $\forall n \geq 1$ :

$$(-1)^n I_n = \ln 2 + \sum_{k=1}^{n} \frac{(-1)^k}{k}.$$

- Initialisation ($n = 1$) : $-I_1 = -(1 - \ln 2) = \ln 2 - 1 = \ln 2 + \frac{(-1)^1}{1}$, ce qui est la formule au rang $1$.
- Hérédité : si la formule est vraie au rang $n$, alors d'après Q29, $I_{n+1} = \frac{1}{n+1} - I_n$, donc

$$
\begin{aligned}
(-1)^{n+1} I_{n+1} &= \frac{(-1)^{n+1}}{n+1} + (-1)^n I_n \\
&= \frac{(-1)^{n+1}}{n+1} + \ln 2 + \sum_{k=1}^{n} \frac{(-1)^k}{k} \\
&= \ln 2 + \sum_{k=1}^{n+1} \frac{(-1)^k}{k}.
\end{aligned}
$$

$$\boxed{\forall n \geq 1,\ (-1)^n I_n = \ln 2 + \sum_{k=1}^{n} \frac{(-1)^k}{k}.}$$

### Q34

#### Solution

D'après Q33, $\sum_{k=1}^{n} \frac{(-1)^k}{k} = (-1)^n I_n - \ln 2$. Or $I_n \to 0$ (Q32), donc $(-1)^n I_n \to 0$, et la série $\sum_{n \geq 1} \frac{(-1)^n}{n}$ converge, de somme $-\ln 2$ :

$$\boxed{\sum_{n \geq 1} \frac{(-1)^n}{n} = -\ln 2.}$$

### Q35

#### Solution

D'après Q29 appliquée à $n-1$ (pour $n \geq 1$) : $I_{n-1} + I_n = \frac{1}{n}$. Comme $(I_n)$ est décroissante, $I_n \leq I_{n-1}$, donc

$$\frac{1}{n} = I_{n-1} + I_n \geq 2I_n \implies I_n \leq \frac{1}{2n}.$$

D'autre part, Q29 donne $I_n + I_{n+1} = \frac{1}{n+1}$, et $I_{n+1} \leq I_n$, donc

$$\frac{1}{n+1} = I_n + I_{n+1} \leq 2I_n \implies I_n \geq \frac{1}{2(n+1)}.$$

Ainsi

$$\boxed{\forall n \geq 1,\ \frac{1}{2(n+1)} \leq I_n \leq \frac{1}{2n}.}$$

Par encadrement, $2n I_n \to 1$, donc

$$\boxed{I_n \underset{n \to +\infty}{\sim} \frac{1}{2n}.}$$

### Partie II — Étude d'un produit scalaire

$$\forall (P, Q) \in E^2,\ \langle P, Q \rangle = \int_0^1 \frac{P(x)Q(x)}{1+x}\,\mathrm{d}x.$$

### Q36

#### Solution

Pour tous $P,Q \in E$, la fonction $x \mapsto \frac{P(x)Q(x)}{1+x}$ est continue sur $[0,1]$ car $1+x \geq 1$ sur ce segment. L'intégrale est donc bien définie.

- **Bilinéarité** : linéarité de l'intégrale par rapport à $P$ et à $Q$ (le dénominateur $1+x$ ne dépend pas de $P, Q$).
- **Symétrie** : $P(x)Q(x) = Q(x)P(x)$.
- **Positivité** : $\langle P, P \rangle = \int_0^1 \frac{P(x)^2}{1+x}\,\mathrm{d}x \geq 0$.
- **Caractère défini** : si $\langle P, P \rangle = 0$, la fonction continue et positive $x \mapsto \frac{P(x)^2}{1+x}$ a une intégrale nulle sur $[0,1]$, donc est nulle sur $[0,1]$ ; ainsi $P$ possède une infinité de racines, donc $P = 0$ (polynôme nul).

C'est un **produit scalaire** sur $E = \mathbb{R}[X]$. On note $\|\cdot\|$ la norme associée.

### Q37

#### Solution

$$\langle 1, X \rangle = \int_0^1 \frac{x}{1+x}\,\mathrm{d}x = I_1 = 1 - \ln 2 \neq 0.$$

Les vecteurs $1$ et $X$ **ne sont pas orthogonaux** pour ce produit scalaire.

### Q38

#### Solution

$\mathbb{R}_1[X]$ est un sous-espace vectoriel de dimension finie ($2$) de l'espace préhilbertien $(E, \langle \cdot, \cdot \rangle)$. La projection orthogonale d'un vecteur sur un sous-espace de dimension finie existe et est unique : il existe donc un unique couple $(\alpha, \beta) \in \mathbb{R}^2$ tel que

$$L(X^2) = \alpha X + \beta.$$

### Q39

#### Solution

Par définition de la projection orthogonale, $X^2 - L(X^2)$ est orthogonal à tout vecteur de $\mathbb{R}_1[X]$, en particulier à $1$ et à $X$ :

$$\langle X^2 - \alpha X - \beta, 1 \rangle = 0 \quad \text{et} \quad \langle X^2 - \alpha X - \beta, X \rangle = 0.$$

Ce qui donne, en développant :

$$
\begin{cases}
I_2 - \alpha I_1 - \beta I_0 = 0 \\
I_3 - \alpha I_2 - \beta I_1 = 0
\end{cases}
\iff
\begin{cases}
I_1 \alpha + I_0 \beta = I_2 \\
I_2 \alpha + I_1 \beta = I_3.
\end{cases}
$$

$$\boxed{\begin{cases} I_1 \alpha + I_0 \beta = I_2 \\ I_2 \alpha + I_1 \beta = I_3. \end{cases}}$$

### Q40

#### Solution

Pour tout $(a, b) \in \mathbb{R}^2$, le polynôme $X^2 - aX - b$ appartient à $E$ et

$$f(a, b) = \int_0^1 \frac{(x^2 - ax - b)^2}{1+x}\,\mathrm{d}x = \|X^2 - aX - b\|^2.$$

L'ensemble des réels $f(a,b)$ est non vide et minoré par $0$, donc $m = \inf f$ existe dans $\mathbb{R}$. Décomposons :

$$X^2 - aX - b = \underbrace{X^2 - L(X^2)}_{\perp \mathbb{R}_1[X]} + \underbrace{L(X^2) - aX - b}_{\in \mathbb{R}_1[X]}.$$

Par le théorème de Pythagore :

$$
\begin{aligned}
\|X^2 - aX - b\|^2 &= \|X^2 - L(X^2)\|^2 + \|L(X^2) - aX - b\|^2 \\
&\geq \|X^2 - L(X^2)\|^2 \\
&= \|X^2 - \alpha X - \beta\|^2,
\end{aligned}
$$

avec égalité si et seulement si $L(X^2) = aX + b$, c'est-à-dire $(a, b) = (\alpha, \beta)$ (la famille $(X, 1)$ est libre). Par conséquent :

$$\boxed{m = \|X^2 - \alpha X - \beta\|^2.}$$

### Partie III — Utilisation d'une fonction de deux variables

$$f(a, b) = \int_0^1 \frac{(x^2 - ax - b)^2}{1+x}\,\mathrm{d}x.$$

### Q41

#### Solution

En développant le carré :

$$(x^2 - ax - b)^2 = x^4 + a^2 x^2 + b^2 - 2a x^3 - 2b x^2 + 2ab x.$$

Par linéarité de l'intégrale :

$$
\begin{aligned}
f(a, b) &= I_4 + a^2 I_2 + b^2 I_0 - 2a I_3 - 2b I_2 + 2ab I_1 \\
&= a^2 I_2 + b^2 I_0 + 2ab I_1 - 2a I_3 - 2b I_2 + I_4.
\end{aligned}
$$

$$\boxed{f(a, b) = a^2 I_2 + b^2 I_0 + 2ab I_1 - 2a I_3 - 2b I_2 + I_4.}$$

### Q42

#### Solution

D'après Q41, $f$ est un **polynôme en les deux variables $(a, b)$** (les $I_k$ sont des constantes), donc ses dérivées partielles sont elles-mêmes polynomiales et continues. Ainsi $f$ est de classe $C^1$ sur $\mathbb{R}^2$.

### Q43

#### Solution

Les dérivées partielles de $f$ (Q41) sont :

$$
\begin{aligned}
\frac{\partial f}{\partial a}(a, b) &= 2a I_2 + 2b I_1 - 2I_3, \\
\frac{\partial f}{\partial b}(a, b) &= 2b I_0 + 2a I_1 - 2I_2.
\end{aligned}
$$

Ainsi, $(a,b)$ est un point critique si et seulement si les deux dérivées partielles s'y annulent, ce qui équivaut au système

$$
\begin{cases}
I_2 a + I_1 b = I_3 \\
I_1 a + I_0 b = I_2.
\end{cases}
$$

Son déterminant vaut

$$
\begin{aligned}
D &= I_0 I_2 - I_1^2 = \ln 2 \left(\ln 2 - \frac{1}{2}\right) - (1 - \ln 2)^2 \\
&= (\ln 2)^2 - \frac{1}{2}\ln 2 - 1 + 2\ln 2 - (\ln 2)^2 = \frac{3}{2}\ln 2 - 1.
\end{aligned}
$$

Comme $\ln 2 \in [0.68, 0.7]$, on a $D \in [\frac{3}{2} \times 0.68 - 1,\ \frac{3}{2} \times 0.7 - 1] = [0.02, 0.05]$, donc $D > 0$ : le système admet une unique solution. **$f$ admet un unique point critique sur $\mathbb{R}^2$.**

### Q44

#### Solution

L'énoncé admet que $f$ atteint son minimum en un couple $(a^*,b^*)$. Comme $f$ est de classe $C^1$ sur l'ouvert $\mathbb{R}^2$ (Q42), ses deux dérivées partielles s'y annulent en ce couple. Il s'agit donc de l'unique point critique trouvé en Q43.

Notons $L_1$ et $L_2$ les deux équations de Q43, dans cet ordre. Les combinaisons $I_0 L_1 - I_1 L_2$ et $I_2 L_2 - I_1 L_1$ donnent respectivement

$$
\begin{aligned}
D a^* &= I_0 I_3 - I_1 I_2, \\
D b^* &= I_2^2 - I_1 I_3.
\end{aligned}
$$

En remplaçant les intégrales par leurs valeurs (Q28 et Q30) et en divisant par $D > 0$, on obtient

$$\boxed{(a^*, b^*) = \left(\frac{\frac{1}{2} - \frac{2}{3}\ln 2}{\frac{3}{2}\ln 2 - 1},\ \frac{\frac{5}{6}\ln 2 - \frac{7}{12}}{\frac{3}{2}\ln 2 - 1}\right).}$$

Pour vérification, avec $\ln 2 \approx 0{,}693147$, on trouve $(a^*, b^*) \approx (0{,}954,\,-0{,}144)$. La borne inférieure vaut $m = f(a^*, b^*)$.

## Bilan

- **Exercice** : la minoration $e^x \geq 1+x$ (étude des variations en Q3) appliquée à $x = 1/k$ et le produit télescopique $\prod_{k=1}^n \frac{k+1}{k} = n+1$ donnent $e^{H_n} \geq n+1$, d'où la divergence de la série harmonique ; dans l'urne, $X_k \sim \mathcal{B}(1/k)$, $\mathbb{E}(Z_n) = H_n$, et $n = 54$ garantit $\mathbb{E}(Z_n) > 4$ via $e^4 < 55$.
- **Problème 1** : pour $M_3$, $\chi_{M_3}(X) = (X-1)(X^2-2X+3)$, valeurs propres $1$, $1 \pm i\sqrt{2}$, $\det M_3 = 3$, diagonalisable dans $\mathbb{C}$ seulement ; la conjugaison des vecteurs propres vient des coefficients réels. Pour $M_2$, $\chi_{M_2}(X) = (X-1)^2+1$ : ni diagonalisable ni trigonalisable dans $\mathbb{R}$ lorsque ses coefficients sont réels, diagonalisable dans $\mathbb{C}$, $\det M_2 = 2$. Fibonacci : $F_n = \frac{\varphi^{n+1} - \psi^{n+1}}{\sqrt{5}}$ ; `Fibo` recalcule des sous-arbres entiers tandis que `FiboV2` effectue un nombre linéaire d'additions. Enfin $d_{n+2} = d_{n+1} + d_n$ (développement selon la dernière ligne) avec $d_1 = 1$, $d_2 = 2$, donc $d_n = F_n$.
- **Problème 2** : on calcule $I_0 = \ln 2$, puis la relation $I_n + I_{n+1} = \frac{1}{n+1}$ donne $I_1 = 1 - \ln 2$, $I_2 = \ln 2 - \frac{1}{2}$, $I_3 = \frac{5}{6} - \ln 2$ et $I_4 = \ln 2 - \frac{7}{12}$. La comparaison des intégrandes établit la décroissance de $(I_n)$. Avec la relation de récurrence, on en déduit la limite nulle et l'équivalent $I_n \sim \frac{1}{2n}$. L'identité de Q33 donne alors $\sum_{n\geq 1} \frac{(-1)^n}{n} = -\ln 2$. Le produit scalaire $\int_0^1 \frac{PQ}{1+x}$ fait de la minimisation une projection orthogonale de $X^2$ sur $\mathbb{R}_1[X]$ : $m = \|X^2 - \alpha X - \beta\|^2$ avec $(\alpha, \beta)$ solution du système de Q39. La fonction $f$ admet un unique point critique car $I_0 I_2 - I_1^2 = \frac{3}{2}\ln 2 - 1 > 0$. Le minimum étant atteint par hypothèse en partie III, il l'est en ce point $(a^*, b^*) \approx (0{,}954, -0{,}144)$.

Méthodes à retenir : minoration $e^x \geq 1+x$ et produit télescopique (Q3-Q5) ; loi de Bernoulli dans une urne et linéarité de l'espérance (Q7-Q8) ; déterminant d'une matrice tridiagonale par développement selon la dernière ligne (Q26) ; conjugaison des vecteurs propres d'une matrice réelle (Q17) ; récurrence linéaire d'ordre 2 et équation caractéristique (Q23) ; complexité d'un algorithme récursif naïf vs itératif (Q24) ; relation $I_n + I_{n+1} = \frac{1}{n+1}$ pour télescoper (Q29-Q35) ; Pythagore pour réduire une minimisation à une projection orthogonale (Q40) ; identification du minimiseur par l'unique point critique lorsque le minimum est atteint (Q43-Q44).

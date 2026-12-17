# CCINP TSI — Maths 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/7856f523aa031ad971089e6a8a1b1e97ddeb7877#diff-e6a573202f61ceb724925fcd7689a30618048ca16fe3a0c363e6cc664e6bfd1c) |

## Présentation du sujet

Épreuve spécifique de mathématiques de la filière TSI, durée 4 heures, calculatrices interdites. Le sujet comporte **deux problèmes indépendants**, pour **60 questions** au total (Q1 à Q60).

- **Problème 1 (Q1 à Q20)** — Algèbre polynomiale : l'opérateur de différences finies $\Phi : P(X) \mapsto P(X+1) - P(X)$ sur $\mathbb{R}_n[X]$ ; noyau, image, degré ; la base des polynômes « coefficients binomiaux » $H_i(X) = \frac{X(X-1)\cdots(X-i+1)}{i!}$ ; décomposition de tout polynôme dans cette base ; application au calcul des sommes $\sum k$, $\sum k^2$, $\sum k^3$ et à une fonction Python.
- **Problème 2 (Q21 à Q60)** — Géométrie dans $\mathbb{R}^3$ puis trajectoires orthogonales : le plan $(S) : x+y+z=0$, produits scalaire, vectoriel et mixte, projection orthogonale et distance, changement de base orthonormée directe, matrice d'une projection ; puis, dans le plan $z=0$, détermination des trajectoires orthogonales des droites passant par l'origine (des cercles) et des hyperboles équilatères (des courbes d'équation $x(x^2+3y^2-3)=3\mu$), via des équations différentielles du premier ordre.

Notions mobilisées : formule du binôme de Newton, endomorphismes d'un espace vectoriel de dimension finie (noyau, image, théorème du rang), familles échelonnées de polynômes, produits scalaire/vectoriel/mixte, changement de base et matrices de passage, projection orthogonale et diagonalisabilité, équations différentielles linéaires du premier ordre, changement de variable, étude de courbe paramétrée.

Questions abordables à ne pas laisser passer : Q1, Q3, Q4, Q5, Q9, Q11, Q16, Q18, Q21, Q22, Q25, Q28, Q31 à Q38, Q42, Q43, Q45, Q52, Q54. Questions plus techniques : Q6-Q8 (degré, noyau, image), Q12-Q15 (base et décomposition), Q19 (somme des carrés), Q26-Q27, Q30 (produit mixte, distance), Q39-Q41 (changement de base, projection), Q55-Q60 (équations différentielles). Gestion du temps : compter environ 2 heures par problème.

## Problème 1 — Application sur $\mathbb{R}_n[X]$ : $\Phi(P)(X) = P(X+1) - P(X)$

### Partie I — Préliminaires

### Q1

#### Solution

Formule du binôme de Newton : pour tous réels $a, b$ et tout entier naturel $k$ :

$$\boxed{(a+b)^k = \sum_{i=0}^{k} \binom{k}{i} a^{k-i}\, b^{i}.}$$

Elle se démontre par récurrence sur $k$ à l'aide de la relation de Pascal $\binom{k+1}{i} = \binom{k}{i-1} + \binom{k}{i}$.

### Q2

#### Solution

La démonstration de Q1 par récurrence reste valable pour les polynômes, dont la multiplication est commutative. Avec $a = 1$ et $b = X$, on obtient

$$(X+1)^k = \sum_{i=0}^{k} \binom{k}{i} X^{i}\, 1^{k-i}.$$

Comme $1^{k-i} = 1$ :

$$\boxed{(X+1)^k = \sum_{i=0}^{k} \binom{k}{i} X^{i}.}$$

### Q3

#### Solution

La formule $\Phi(P)(X) = P(X+1) - P(X)$ a un sens pour tout $P \in \mathbb{R}[X]$. On l'utilise aussi lorsque le degré des polynômes de l'exemple dépasse $n$. On obtient

$$\Phi(P_0)(X) = 1 - 1 = 0,$$

$$\Phi(P_1)(X) = (X+1) - X = 1,$$

$$\Phi(P_2)(X) = (X+1)^2 - X^2 = 2X + 1,$$

$$\Phi(P_3)(X) = (X+1)^3 - X^3 = 3X^2 + 3X + 1.$$

### Q4

#### Solution

D'après Q3, $\Phi(P_2)(X) = 2X+1$, donc :

$$\Phi^2(P_2)(X) = \Phi(2X+1)(X) = \big[2(X+1)+1\big] - (2X+1) = 2,$$

puis :

$$\Phi^3(P_2)(X) = \Phi(2)(X) = 2 - 2 = 0.$$

$$\boxed{\Phi^2(P_2)(X) = 2 \quad\text{et}\quad \Phi^3(P_2)(X) = 0.}$$

### Q5

#### Solution

**Linéarité** : pour $P, Q \in \mathbb{R}_n[X]$ et $\lambda \in \mathbb{R}$,

$$\Phi(P+Q)(X) = P(X+1)+Q(X+1) - P(X) - Q(X) = \Phi(P)(X) + \Phi(Q)(X),$$

$$\Phi(\lambda P)(X) = \lambda P(X+1) - \lambda P(X) = \lambda \Phi(P)(X).$$

**Stabilité.** D'après Q2, si $P$ est non nul, $P(X+1)$ a le même terme dominant que $P(X)$.

Ainsi, pour tout $P \in \mathbb{R}_n[X]$, y compris le polynôme nul, $P(X+1)$ appartient à $\mathbb{R}_n[X]$. Il en va donc de même de la différence $\Phi(P)$.

$\Phi$ est donc un endomorphisme de $\mathbb{R}_n[X]$.

### Q6

#### Solution

Soit $P$ non constant de degré $k \geq 1$, de coefficient dominant $a_k \neq 0$. Écrivons $P(X) = a_k X^k + R(X)$ avec $\deg R \leq k-1$. Alors :

$$\Phi(P)(X) = a_k\big[(X+1)^k - X^k\big] + \big[R(X+1) - R(X)\big].$$

D'après Q2, $(X+1)^k - X^k = \sum_{i=0}^{k-1} \binom{k}{i} X^i$ est de degré $k-1$, de coefficient dominant $\binom{k}{k-1} = k$.

Le terme $a_k[(X+1)^k - X^k]$ est donc de degré $k-1$ et de coefficient dominant $k a_k \neq 0$ (car $k \geq 1$ et $a_k \neq 0$).

D'après Q2, $R(X+1)$ et $R(X)$ ont le même coefficient de $X^{k-1}$. Leur différence est donc de degré au plus $k-2$ et elle est nulle si $k=1$.

Ainsi :

$$\boxed{\deg \Phi(P) = k-1.}$$

### Q7

#### Solution

Soit $P \in \ker \Phi$ : $\Phi(P) = 0$, c'est-à-dire $P(X+1) = P(X)$ pour tout $X$. Si $P$ était non constant, de degré $k \geq 1$, Q6 donnerait $\deg \Phi(P) = k-1 \geq 0$, donc $\Phi(P) \neq 0$, contradiction. Donc $P$ est constant.

Réciproquement, toute constante $c$ vérifie $\Phi(c) = c - c = 0$.

$$\boxed{\ker \Phi = \mathbb{R}_0[X] = \mathrm{Vect}(1).}$$

### Q8

#### Solution

D'après Q6, l'image d'un polynôme non constant de degré $k \leq n$ est de degré $k-1 \leq n-1$, et l'image d'une constante est nulle : dans tous les cas $\Phi(P) \in \mathbb{R}_{n-1}[X]$. Donc $\mathrm{Im}\,\Phi \subset \mathbb{R}_{n-1}[X]$.

Par le théorème du rang :

$$\dim \mathrm{Im}\,\Phi = \dim \mathbb{R}_n[X] - \dim \ker \Phi = (n+1) - 1 = n = \dim \mathbb{R}_{n-1}[X].$$

L'inclusion et l'égalité des dimensions donnent :

$$\boxed{\mathrm{Im}\,\Phi = \mathbb{R}_{n-1}[X].}$$

### Q9

#### Solution

Si $\Phi(Q) = P$, alors $Q(X+1) - Q(X) = P(X)$ pour tout $X$. En sommant pour $i = 0, \dots, n$, la somme télescope :

$$\sum_{i=0}^{n} P(i) = \sum_{i=0}^{n} \big[Q(i+1) - Q(i)\big] = Q(n+1) - Q(0).$$

$$\boxed{\sum_{i=0}^{n} P(i) = Q(n+1) - Q(0).}$$

### Partie II — Une famille de polynômes

### Q10

#### Solution

Pour $i \geq 1$, $H_i(X) = \frac{1}{i!}\prod_{k=0}^{i-1}(X-k)$ est un produit de $i$ facteurs de degré 1, donc $\deg H_i = i$ (le coefficient dominant est $\frac{1}{i!} \neq 0$). De plus $H_0 = 1$ est de degré 0.

La famille $(H_i)_{0 \leq i \leq n}$ est donc **échelonnée en degrés** : ses degrés $0, 1, \dots, n$ sont tous distincts. Elle est libre, et son cardinal $n+1$ est égal à $\dim \mathbb{R}_n[X] = n+1$ :

$$\boxed{(H_i)_{0 \leq i \leq n} \text{ est une base de } \mathbb{R}_n[X].}$$

### Q11

#### Solution

Pour $i \in \{1,\dots,n\}$, le produit définissant $H_i$ contient le facteur $X$ (obtenu pour $k=0$) :

$$H_i(0) = \frac{1}{i!} \times 0 \times (-1) \times \cdots \times (-i+1) = 0.$$

$$\boxed{\forall i \in \{1,\dots,n\},\quad H_i(0) = 0.}$$

### Q12

#### Solution

Pour $i \in \{1,\dots,n\}$, on utilise les identités suivantes, où le produit vide vaut $1$ lorsque $i=1$.

$$H_i(X+1) = \frac{1}{i!} \prod_{k=0}^{i-1} (X+1-k) = \frac{1}{i!} (X+1) \prod_{j=0}^{i-2} (X-j),$$

$$H_i(X) = \frac{1}{i!} X \prod_{j=1}^{i-1} (X-j) = \frac{1}{i!} (X-i+1) \prod_{j=0}^{i-2} (X-j).$$

Par différence :

$$\Phi(H_i)(X) = \frac{1}{i!} \big[(X+1) - (X-i+1)\big] \prod_{j=0}^{i-2} (X-j) = \frac{i}{i!} \prod_{j=0}^{i-2} (X-j).$$

$$\boxed{\Phi(H_i)(X) = H_{i-1}(X).}$$

### Q13

#### Solution

Par récurrence sur $i$, en utilisant Q12 : $\Phi^i(H_i) = \Phi^{i-1}\big(\Phi(H_i)\big) = \Phi^{i-1}(H_{i-1})$, et ainsi de suite jusqu'à $\Phi(H_1) = H_0 = 1$. Pour $i = 1$ : $\Phi(H_1)(X) = \Phi(X) = 1$.

$$\boxed{\forall i \in \{1,\dots,n\},\quad \Phi^i(H_i) = 1.}$$

### Q14

#### Solution

On convient que $\Phi^0$ est l'identité. Soit $P = \sum_{k=0}^{n} a_k H_k$. D'après Q11, $H_k(0) = 0$ pour $k \geq 1$ et $H_0(0) = 1$, donc :

$$P(0) = \sum_{k=0}^{n} a_k H_k(0) = a_0.$$

Soit $l \in \{1,\dots,n\}$. Appliquons $\Phi^l$ des deux côtés de $P = \sum a_k H_k$ (linéarité, Q5) :

$$\Phi^l(P) = \sum_{k=0}^{n} a_k \Phi^l(H_k).$$

- Si $k < l$ : $\Phi^l(H_k) = \Phi^{l-k}\big(\Phi^k(H_k)\big)$. Pour $k \geq 1$, Q13 donne $\Phi^k(H_k) = 1$, donc $\Phi^l(H_k) = \Phi^{l-k}(1) = 0$ car $l-k \geq 1$. Pour $k = 0$ : $\Phi^l(H_0) = \Phi^l(1) = 0$.
- Si $k = l$ : $\Phi^l(H_l) = 1$ (Q13).
- Si $k > l$ : Q12 itérée donne $\Phi^l(H_k) = H_{k-l}$, et $H_{k-l}(0) = 0$ d'après Q11 car $k-l \geq 1$.

En évaluant en 0 :

$$\Phi^l(P)(0) = a_l \times 1 = a_l.$$

$$\boxed{P(0) = a_0 \quad\text{et}\quad \forall l \in \{1,\dots,n\},\; a_l = \Phi^l(P)(0).}$$

### Q15

#### Solution

D'après Q14, pour tout $k \in \{0,\dots,n\}$ (le cas $k=0$ étant $a_0 = P(0) = \Phi^0(P)(0)$) :

$$a_k = \Phi^k(P)(0).$$

En reportant dans $P = \sum_{k=0}^{n} a_k H_k$ :

$$\boxed{P(X) = \sum_{k=0}^{n} \Phi^k(P)(0)\, H_k(X).}$$

L'écriture est **unique** car $(H_k)_{0 \leq k \leq n}$ est une base de $\mathbb{R}_n[X]$ (Q10).

### Q16

#### Solution

$H_1(X) = \frac{X}{1!} = X$, donc :

$$0 \times H_0(X) + 1 \times H_1(X) = X.$$

$$\boxed{X = 0 \times H_0(X) + 1 \times H_1(X).}$$

### Q17

#### Solution

Pour les sommes des Q17 à Q20, la borne $n$ peut être inférieure au degré de $Q$. En effet, le télescopage de Q9 vaut pour toute borne entière $n \geq 0$, et les calculs des Q11 et Q12 restent valables pour tout entier $i \geq 1$ en définissant $H_i$ par le même produit.

Appliquons Q9 avec $P = X$ et $Q = H_2$ : d'après Q12, $\Phi(H_2) = H_1 = X = P$. Alors :

$$\sum_{k=0}^{n} k = \sum_{i=0}^{n} P(i) = H_2(n+1) - H_2(0).$$

D'après Q11, $H_2(0) = 0$, et $H_2(n+1) = \frac{(n+1)n}{2!}$ :

$$\boxed{\sum_{k=0}^{n} k = \frac{n(n+1)}{2}.}$$

### Q18

#### Solution

$H_1(X) + 2H_2(X) = X + 2 \times \frac{X(X-1)}{2} = X + X(X-1) = X^2$.

$$\boxed{X^2 = 0 \times H_0(X) + 1 \times H_1(X) + 2 \times H_2(X).}$$

### Q19

#### Solution

Appliquons Q9 avec $P = X^2 = H_1 + 2H_2$ (Q18) et $Q = H_2 + 2H_3$, qui vérifie bien $\Phi(Q) = \Phi(H_2) + 2\Phi(H_3) = H_1 + 2H_2 = P$ (Q12). Alors :

$$\sum_{k=0}^{n} k^2 = Q(n+1) - Q(0) = H_2(n+1) + 2H_3(n+1),$$

car $Q(0) = H_2(0) + 2H_3(0) = 0$ (Q11). Or :

$$H_2(n+1) = \frac{n(n+1)}{2}, \qquad H_3(n+1) = \frac{(n+1)n(n-1)}{6}.$$

Donc :

$$\sum_{k=0}^{n} k^2 = \frac{n(n+1)}{2} + \frac{2n(n+1)(n-1)}{6} = n(n+1)\left[\frac{1}{2} + \frac{n-1}{3}\right] = \frac{n(n+1)(2n+1)}{6}.$$

$$\boxed{\sum_{k=0}^{n} k^2 = \frac{n(n+1)(2n+1)}{6}.}$$

### Q20

#### Solution

On cherche $\sum_{k=0}^{n} k^3$. La décomposition de $X^3$ dans la base $(H_i)$ est $X^3 = H_1 + 6H_2 + 6H_3$ (vérification : $X + 3X(X-1) + X(X-1)(X-2) = X^3$). Avec $Q = H_2 + 6H_3 + 6H_4$, on a $\Phi(Q) = H_1 + 6H_2 + 6H_3 = X^3$, donc par Q9 :

$$\begin{aligned}
\sum_{k=0}^{n} k^3 &= Q(n+1)-Q(0) \\
&= H_2(n+1) + 6H_3(n+1) + 6H_4(n+1) \\
&= \frac{n(n+1)}{4}\big[2+4(n-1)+(n-1)(n-2)\big] \\
&= \left(\frac{n(n+1)}{2}\right)^2.
\end{aligned}$$

D'où la fonction demandée :

```python
def somme_cubes(n):
    """Renvoie la somme 0^3 + 1^3 + ... + n^3 (n entier naturel)."""
    return (n * (n + 1) // 2) ** 2
```

On peut aussi initialiser `s = 0`, puis écrire la boucle `for k in range(n + 1): s += k**3`. La formule fermée utilise un nombre constant d'opérations arithmétiques.

## Problème 2 — Trajectoires orthogonales

Rappel admis par l'énoncé : si la famille $(\Gamma_\lambda)$ vérifie $(ED) : f(x,y,y') = 0$, une équation différentielle des trajectoires orthogonales, là où $y' \neq 0$, est $(EDO) : f\left(x, y, -\frac{1}{y'}\right) = 0$.

### Partie I — Quelques calculs dans le plan $(S)$

Le plan $(S)$ a pour équation $(E) : x + y + z = 0$.

### Q21

#### Solution

Un point $(x,y,z)$ appartient à $(S)$ ssi $x+y+z = 0$ :

- $O = (0,0,0)$ : $0+0+0 = 0$ ;
- $M = (1,0,-1)$ : $1+0-1 = 0$ ;
- $N = \left(-\frac{1}{2}, 1, -\frac{1}{2}\right)$ : $-\frac{1}{2} + 1 - \frac{1}{2} = 0$.

Donc $O$, $M$, $N \in (S)$.

### Q22

#### Solution

D'après Q21, $\overrightarrow{OM} = (1,0,-1)$ et $\overrightarrow{ON} = \left(-\frac{1}{2}, 1, -\frac{1}{2}\right)$ appartiennent à $(S)$. Ils ne sont pas colinéaires : si $\overrightarrow{ON} = \lambda \overrightarrow{OM}$, la deuxième coordonnée donnerait $1 = \lambda \times 0$, impossible. La famille $(\overrightarrow{OM}, \overrightarrow{ON})$ est donc libre. Comme $(S)$ est un plan (dimension 2), c'est une base de $(S)$.

### Q23

#### Solution

$$\overrightarrow{OM} \wedge \overrightarrow{ON} = \begin{vmatrix} \vec i & \vec j & \vec k \\ 1 & 0 & -1 \\ -\frac{1}{2} & 1 & -\frac{1}{2} \end{vmatrix}.$$

$$\begin{aligned}
\overrightarrow{OM} \wedge \overrightarrow{ON} &= \vec i\left(0 \times \left(-\tfrac{1}{2}\right) - (-1) \times 1\right) - \vec j\left(1 \times \left(-\tfrac{1}{2}\right) - (-1)\left(-\tfrac{1}{2}\right)\right) + \vec k\left(1 \times 1 - 0\right) \\
&= \vec i - (-1)\vec j + \vec k.
\end{aligned}$$

$$\boxed{\overrightarrow{OM} \wedge \overrightarrow{ON} = (1, 1, 1).}$$

### Q24

#### Solution

La norme du produit vectoriel :

$$\|\overrightarrow{OM} \wedge \overrightarrow{ON}\| = \sqrt{1^2 + 1^2 + 1^2} = \sqrt{3}$$

est **l'aire du parallélogramme** construit sur les vecteurs $\overrightarrow{OM}$ et $\overrightarrow{ON}$.

### Q25

#### Solution

Pour $A = (0,1,1)$ : $0 + 1 + 1 = 2 \neq 0$. Donc $A \notin (S)$.

### Q26

#### Solution

Le produit mixte est le déterminant des trois vecteurs en colonnes :

$$(\overrightarrow{OM}, \overrightarrow{ON}, \overrightarrow{OA}) = \det\begin{pmatrix} 1 & -\frac{1}{2} & 0 \\ 0 & 1 & 1 \\ -1 & -\frac{1}{2} & 1 \end{pmatrix}.$$

En développant selon la première ligne :

$$\begin{aligned}
(\overrightarrow{OM}, \overrightarrow{ON}, \overrightarrow{OA}) &= 1 \times \begin{vmatrix} 1 & 1 \\ -\frac{1}{2} & 1 \end{vmatrix} - \left(-\frac{1}{2}\right) \begin{vmatrix} 0 & 1 \\ -1 & 1 \end{vmatrix} + 0 \\
&= \left(1 + \frac{1}{2}\right) + \frac{1}{2}(0 + 1) = \frac{3}{2} + \frac{1}{2} = 2.
\end{aligned}$$

$$\boxed{(\overrightarrow{OM}, \overrightarrow{ON}, \overrightarrow{OA}) = 2.}$$

### Q27

#### Solution

La valeur absolue du produit mixte, $|(\overrightarrow{OM}, \overrightarrow{ON}, \overrightarrow{OA})| = 2$, est **le volume du parallélépipède** construit sur les trois vecteurs. Il s'interprète aussi comme le produit de l'aire de la base (le parallélogramme de $\overrightarrow{OM}, \overrightarrow{ON}$, aire $\sqrt{3}$ d'après Q24) par la hauteur, qui est la distance de $A$ au plan $(S)$ : on retrouve ainsi $d(A, (S)) = \frac{2}{\sqrt{3}}$.

### Q28

#### Solution

Les coefficients de l'équation $x+y+z=0$ donnent un vecteur normal :

$$\boxed{\vec n = (1,1,1) \text{ est normal à } (S).}$$

(C'est d'ailleurs le produit vectoriel calculé en Q23.)

### Q29

#### Solution

Le projeté orthogonal $A'$ de $A$ sur $(S)$ est l'unique point de $(S)$ tel que $\overrightarrow{AA'}$ soit colinéaire au vecteur normal $\vec n = (1,1,1)$. On écrit $A' = A + t\vec n = (t, 1+t, 1+t)$ et on impose $A' \in (S)$ :

$$t + (1+t) + (1+t) = 0 \iff 3t + 2 = 0 \iff t = -\frac{2}{3}.$$

$$\boxed{A' = \left(-\frac{2}{3}, \frac{1}{3}, \frac{1}{3}\right).}$$

Vérification : $-\frac{2}{3} + \frac{1}{3} + \frac{1}{3} = 0$, et $\overrightarrow{AA'} = \left(-\frac{2}{3}, -\frac{2}{3}, -\frac{2}{3}\right)$ est bien colinéaire à $(1,1,1)$.

Pour le schéma, on peut se placer dans le plan $(OAA')$. La droite $(AA')$ est perpendiculaire à $(S)$ en $A'$, et $A'$ est le pied de la perpendiculaire issue de $A$.

### Q30

#### Solution

La distance de $A$ à $(S)$ est $\|\overrightarrow{AA'}\|$ :

$$d(A,(S)) = \sqrt{\left(-\frac{2}{3}\right)^2 + \left(-\frac{2}{3}\right)^2 + \left(-\frac{2}{3}\right)^2} = \frac{2}{3}\sqrt{3}.$$

On retrouve la formule du cours :

$$\boxed{d(A,(S)) = \frac{|0+1+1|}{\sqrt{1^2+1^2+1^2}} = \frac{2}{\sqrt{3}} = \frac{2\sqrt{3}}{3}.}$$

### Partie II — Changement de repère

On pose $\tilde B = (u_x, u_y, u_z)$ avec :

$$u_x = \left(\frac{\sqrt{2}}{2}, 0, -\frac{\sqrt{2}}{2}\right), \quad u_y = \left(-\frac{\sqrt{6}}{6}, \frac{\sqrt{6}}{3}, -\frac{\sqrt{6}}{6}\right), \quad u_z = \left(\frac{\sqrt{3}}{3}, \frac{\sqrt{3}}{3}, \frac{\sqrt{3}}{3}\right).$$

### Q31

#### Solution

La matrice dont les colonnes sont les coordonnées de $u_x, u_y, u_z$ dans $B$ est :

$$P_{B,\tilde B} = \begin{pmatrix} \frac{\sqrt{2}}{2} & -\frac{\sqrt{6}}{6} & \frac{\sqrt{3}}{3} \\ 0 & \frac{\sqrt{6}}{3} & \frac{\sqrt{3}}{3} \\ -\frac{\sqrt{2}}{2} & -\frac{\sqrt{6}}{6} & \frac{\sqrt{3}}{3} \end{pmatrix}.$$

En factorisant $\frac{\sqrt{2}}{2}$, $\frac{\sqrt{6}}{6}$ et $\frac{\sqrt{3}}{3}$ dans les trois colonnes :

$$\det P_{B,\tilde B} = \frac{\sqrt{2}}{2} \times \frac{\sqrt{6}}{6} \times \frac{\sqrt{3}}{3} \times \det\begin{pmatrix} 1 & -1 & 1 \\ 0 & 2 & 1 \\ -1 & -1 & 1 \end{pmatrix} = \frac{\sqrt{36}}{36} \times 6 = \frac{6}{36} \times 6 = 1 \neq 0.$$

La famille $\tilde B$ est libre : c'est une base de $\mathbb{R}^3$.

### Q32

#### Solution

Normes :

$$\|u_x\|^2 = \frac{1}{2} + 0 + \frac{1}{2} = 1, \quad \|u_y\|^2 = \frac{6}{36} + \frac{6}{9} + \frac{6}{36} = \frac{1}{6} + \frac{2}{3} + \frac{1}{6} = 1, \quad \|u_z\|^2 = 3 \times \frac{1}{3} = 1.$$

Produits scalaires deux à deux :

$$\langle u_x, u_y \rangle = -\frac{\sqrt{12}}{12} + 0 + \frac{\sqrt{12}}{12} = 0,$$

$$\langle u_x, u_z \rangle = \frac{\sqrt{6}}{6} + 0 - \frac{\sqrt{6}}{6} = 0,$$

$$\langle u_y, u_z \rangle = -\frac{\sqrt{18}}{18} + \frac{2\sqrt{18}}{18} - \frac{\sqrt{18}}{18} = 0.$$

La base $\tilde B$ est orthonormale.

### Q33

#### Solution

D'après Q31, $\det(u_x, u_y, u_z) = \det P_{B,\tilde B} = 1 > 0$ : la base orthonormale $\tilde B$ est **directe**.

### Q34

#### Solution

La matrice de passage de $B$ vers $\tilde B$ a pour colonnes les coordonnées des vecteurs de $\tilde B$ exprimés dans $B$ :

$$\boxed{P_{B,\tilde B} = \begin{pmatrix} \frac{\sqrt{2}}{2} & -\frac{\sqrt{6}}{6} & \frac{\sqrt{3}}{3} \\ 0 & \frac{\sqrt{6}}{3} & \frac{\sqrt{3}}{3} \\ -\frac{\sqrt{2}}{2} & -\frac{\sqrt{6}}{6} & \frac{\sqrt{3}}{3} \end{pmatrix}.}$$

### Q35

#### Solution

Puisque $\tilde B$ est orthonormale (Q32), $P_{B,\tilde B}$ est une matrice orthogonale : $P_{B,\tilde B}^{-1} = P_{B,\tilde B}^{\mathrm T}$. Or $P_{\tilde B, B} = P_{B,\tilde B}^{-1}$, donc :

$$P_{\tilde B, B} = P_{B,\tilde B}^{\mathrm T} = \begin{pmatrix} \frac{\sqrt{2}}{2} & 0 & -\frac{\sqrt{2}}{2} \\ -\frac{\sqrt{6}}{6} & \frac{\sqrt{6}}{3} & -\frac{\sqrt{6}}{6} \\ \frac{\sqrt{3}}{3} & \frac{\sqrt{3}}{3} & \frac{\sqrt{3}}{3} \end{pmatrix},$$

qui est bien la matrice annoncée (ses lignes sont les coordonnées de $u_x, u_y, u_z$ dans $B$).

### Q36

#### Solution

Les coordonnées de $\vec n = (1,1,1)$ dans $\tilde B$ s'obtiennent par $P_{\tilde B, B} \begin{pmatrix} 1 \\ 1 \\ 1 \end{pmatrix}$ :

$$\begin{aligned}
\text{1re coordonnée} &= \frac{\sqrt{2}}{2} + 0 - \frac{\sqrt{2}}{2} = 0, \\
\text{2e coordonnée} &= -\frac{\sqrt{6}}{6} + \frac{\sqrt{6}}{3} - \frac{\sqrt{6}}{6} = 0, \\
\text{3e coordonnée} &= \frac{\sqrt{3}}{3} + \frac{\sqrt{3}}{3} + \frac{\sqrt{3}}{3} = \sqrt{3}.
\end{aligned}$$

On peut aussi le voir directement : $\vec n = (1,1,1) = \sqrt{3}\, u_z$.

$$\boxed{\text{Les coordonnées de } \vec n \text{ dans } \tilde B \text{ sont } (0, 0, \sqrt{3}).}$$

### Q37

#### Solution

Soit $M$ de coordonnées $(x,y,z)$ dans $(O, \tilde B)$ ; ses coordonnées dans $B$ sont $P_{B,\tilde B} \begin{pmatrix} x \\ y \\ z \end{pmatrix}$. La somme des trois coordonnées dans $B$ vaut :

$$x_B + y_B + z_B = \langle \vec n, \overrightarrow{OM} \rangle = \sqrt{3}\, \langle u_z, \overrightarrow{OM} \rangle = \sqrt{3}\, z,$$

puisque $\vec n = \sqrt{3}\, u_z$ (Q36). Ainsi $M \in (S)$ ssi $\sqrt{3}\, z = 0$, c'est-à-dire :

$$\boxed{\text{dans le repère } (O, \tilde B), \text{ l'équation de } (S) \text{ est } z = 0.}$$

### Q38

#### Solution

Dans le repère $(O, \tilde B)$, le plan $(S)$ est le plan $z = 0$. La projection orthogonale sur $(S)$ envoie $(x,y,z)$ sur $(x,y,0)$, donc sa matrice dans $\tilde B$ est :

$$\boxed{R = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 0 \end{pmatrix}.}$$

### Q39

#### Solution

La matrice $Q$ de la même projection dans la base $B$ s'obtient par la formule de changement de base (conjugaison) :

$$\boxed{Q = P_{B,\tilde B}\, R\, P_{\tilde B, B}.}$$

Le calcul donne bien la matrice symétrique annoncée :

$$Q = \begin{pmatrix} \frac{2}{3} & -\frac{1}{3} & -\frac{1}{3} \\ -\frac{1}{3} & \frac{2}{3} & -\frac{1}{3} \\ -\frac{1}{3} & -\frac{1}{3} & \frac{2}{3} \end{pmatrix}.$$

### Q40

#### Solution

$Q$ est la matrice, dans la base orthonormale $B$, de la projection orthogonale $p$ sur le plan $(S)$ : c'est une matrice symétrique ($Q^{\mathrm T} = Q$, visible sur l'énoncé). D'après le théorème spectral, toute matrice réelle symétrique est diagonalisable : **oui**, $Q$ est diagonalisable.

D'après Q38 et Q39, $Q$ est semblable à $R = \mathrm{diag}(1,1,0)$. On lit donc sans calcul ses deux valeurs propres sur la diagonale de $R$. La projection fixe les vecteurs du plan $(S)$ et annule ceux de la droite normale.

$$\boxed{\mathrm{Sp}(Q) = \{0, 1\}.}$$

### Q41

#### Solution

L'espace propre associé à la valeur 1 est $\ker(p - \mathrm{id})$ : ce sont les vecteurs $v$ tels que $p(v) = v$, c'est-à-dire les vecteurs de $(S)$. Or $(S)$ est engendré par $\overrightarrow{OM}$ et $\overrightarrow{ON}$ (Q22) :

$$\boxed{E_1(Q) = \ker(Q - I_3) = \mathrm{Vect}\left(\overrightarrow{OM}, \overrightarrow{ON}\right).}$$

### Partie III — Trajectoires orthogonales de la famille des droites $(D_\lambda)_{\lambda \in \mathbb{R}}$ du plan $(S) : z = 0$

Dans toute la suite, le plan $(S)$ est le plan $z = 0$, identifié au plan $(xOy)$.

### Q42

#### Solution

Dans le plan $z = 0$ muni du repère $(O, x, y)$, la droite $D_\lambda$ passe par l'origine $O$ et par $M_\lambda = (1, \lambda, 0)$, donc elle a pour vecteur directeur $(1, \lambda)$ et pour équation :

$$\boxed{D_\lambda : y = \lambda x.}$$

Schéma pour $\lambda > 0$. Les pointillés repèrent les coordonnées de $M_\lambda$.

```text
         y
         |           /  Dλ
         |         /
       λ + - - - * Mλ(1, λ)
         |     / :
         |   /   :
         | /     :
---------O-------+-------------> x
       / |       1
     /   |
   /     |
```

Pour $\lambda = 0$, on retrouve l'axe $(Ox)$. La verticale $x=0$ donne une direction limite lorsque $\lambda\to\pm\infty$ et ne fait pas partie de la famille.

### Q43

#### Solution

Les droites de la famille ont pour équation $y = \lambda x$. En dérivant, on obtient $y' = \lambda$. On remplace donc $\lambda$ par $y'$ dans l'équation de la droite, ce qui vaut aussi en $x = 0$.

$$\boxed{(ED_1) : y - x\, y' = 0.}$$

### Q44

#### Solution

On applique le résultat admis avec $f(x,y,y') = y - x y'$ : on remplace $y'$ par $-\frac{1}{y'}$ dans $(ED_1)$ :

$$f\left(x, y, -\frac{1}{y'}\right) = y - x\left(-\frac{1}{y'}\right) = y + \frac{x}{y'} = 0.$$

En multipliant par $y'$ (non nul) :

$$\boxed{(EDO_1) : y'\, y + x = 0.}$$

### Q45

#### Solution

Si $\mu = 0$, la fonction est définie seulement en $0$. Son domaine est réduit à $\{0\}$ et son ensemble de dérivabilité est vide.

Supposons désormais $\mu > 0$. La fonction $f_\mu : x \mapsto \sqrt{\mu - x^2}$ est définie ssi $\mu - x^2 \geq 0$, c'est-à-dire $|x| \leq \sqrt{\mu}$ :

$$\boxed{D_{f_\mu} = [-\sqrt{\mu}, \sqrt{\mu}].}$$

Sur l'ouvert $]-\sqrt{\mu}, \sqrt{\mu}[$, on a $\mu - x^2 > 0$ et $f_\mu$ est composée de fonctions $C^1$, donc $f_\mu$ est $C^1$, en particulier dérivable, avec $f_\mu'(x) = \frac{-x}{\sqrt{\mu - x^2}}$. Aux bornes $\pm\sqrt{\mu}$, cette dérivée tend vers $\mp\infty$ (tangentes verticales) : $f_\mu$ n'y est pas dérivable. Donc :

$$\boxed{\text{ensemble de dérivabilité} = \,]-\sqrt{\mu}, \sqrt{\mu}[.}$$

### Q46

#### Solution

Pour $x \in \,]-\sqrt{\mu}, \sqrt{\mu}[$, $f_\mu(x) = \sqrt{\mu - x^2} > 0$ et :

$$f_\mu'(x) = \frac{-x}{\sqrt{\mu - x^2}} = \frac{-x}{f_\mu(x)}.$$

Alors, sur $]-\sqrt{\mu}, 0[ \cup \,]0, \sqrt{\mu}[$ :

$$f_\mu'(x)\, f_\mu(x) + x = \frac{-x}{f_\mu(x)} \times f_\mu(x) + x = -x + x = 0.$$

Donc $f_\mu$ est solution de $(EDO_1)$ sur $]-\sqrt{\mu}, 0[ \cup \,]0, \sqrt{\mu}[$.

### Q47

#### Solution

Si $y = f_\mu(x) = \sqrt{\mu - x^2}$, alors $y^2 = \mu - x^2$, soit $x^2 + y^2 = \mu$. La branche inférieure $y = -\sqrt{\mu - x^2}$ convient aussi : $y' = \frac{x}{\sqrt{\mu - x^2}}$ et $y'y + x = \frac{x}{\sqrt{\mu-x^2}}(-\sqrt{\mu-x^2}) + x = 0$.

Plus généralement, sur tout intervalle de solution de $(EDO_1)$, on a

$$\frac{d}{dx}\bigl(x^2+y(x)^2\bigr) = 2(x+yy') = 0.$$

Ainsi $x^2+y^2$ est constant sur cet intervalle. La constante est strictement positive, car l'intervalle contient au moins un $x$ non nul. Les trajectoires orthogonales vérifient donc

$$\boxed{(EC_1) : x^2 + y^2 = \mu, \quad \mu > 0.}$$

### Q48

#### Solution

$(EC_1)$ est l'équation, dans le plan, d'un **cercle** de centre $O = (0,0)$ et de rayon $\sqrt{\mu}$. En chaque point d'intersection avec $D_\lambda$, le rayon est porté par cette droite. La tangente au cercle est donc perpendiculaire à $D_\lambda$, y compris pour $\lambda=0$ où elle est verticale.

$$\boxed{\text{Ce sont les cercles centrés en } O \text{ de rayon } \sqrt{\mu}.}$$

### Partie IV — Trajectoires orthogonales de la famille des hyperboles équilatères $(H_\lambda)_{\lambda \in \mathbb{R}}$ du plan $(S)$

La courbe paramétrée $C$ est définie par $x(t) = \frac{1}{\cos t}$, $y(t) = \tan t$.

### Q49

#### Solution

$x(t) = \frac{1}{\cos t}$ et $y(t) = \tan t$ sont définies ssi $\cos t \neq 0$, c'est-à-dire $t \neq \frac{\pi}{2} + k\pi$, $k \in \mathbb{Z}$. L'ensemble d'étude maximal est donc la réunion des intervalles $]-\frac{\pi}{2} + k\pi, \frac{\pi}{2} + k\pi[$.

De plus $x(t+\pi) = -x(t)$ et $y(t+\pi) = y(t)$ : la courbe est invariante par la symétrie $(x,y) \mapsto (-x, y)$, c'est-à-dire la **symétrie d'axe $(Oy)$**. Sur $]-\frac{\pi}{2}, \frac{\pi}{2}[$, on a aussi $x(-t) = x(t)$ et $y(-t) = -y(t)$ : symétrie d'axe $(Ox)$.

On peut donc se restreindre à l'étude sur $]-\frac{\pi}{2}, \frac{\pi}{2}[$, puis compléter par les symétries ; en pratique, l'étude sur $[0, \frac{\pi}{2}[$ (Q50) suffit, les autres branches s'en déduisant par symétrie par rapport à $(Ox)$ puis à $(Oy)$.

### Q50

#### Solution

Sur $]0, \frac{\pi}{2}[$ :

$$x'(t) = \frac{\sin t}{\cos^2 t} > 0, \qquad y'(t) = \frac{1}{\cos^2 t} = 1 + \tan^2 t > 0.$$

Table de variations :

| $t$ | $0$ | | $\frac{\pi}{2}$ |
|---|---|---|---|
| $x'(t)$ | $0$ | $+$ | |
| $x(t)$ | $1$ | $\nearrow$ | $+\infty$ |
| $y'(t)$ | $1$ | $+$ | |
| $y(t)$ | $0$ | $\nearrow$ | $+\infty$ |

Tangentes parallèles aux axes : le vecteur tangent est $(x'(t), y'(t)) = \frac{1}{\cos^2 t}(\sin t, 1)$. Il n'est jamais horizontal ($y' > 0$) ; il est vertical lorsque $\sin t = 0$, ce qui n'arrive pas sur l'ouvert $]0, \frac{\pi}{2}[$ mais à la borne $t = 0$, où $(x'(0), y'(0)) = (0,1)$ : **au point $(1,0)$, la tangente est verticale (parallèle à $(Oy)$)**.

Branche infinie : lorsque $t \to \frac{\pi}{2}^-$, $x \to +\infty$, $y \to +\infty$ et :

$$y - x = \tan t - \frac{1}{\cos t} = \frac{\sin t - 1}{\cos t} = \frac{-\cos t}{1 + \sin t} \xrightarrow[t \to \frac{\pi}{2}]{} 0.$$

La droite $D : y = x$ est donc **asymptote** à la courbe en $+\infty$.

### Q51

#### Solution

Dans un repère orthonormé d'unité 1 cm, $D : y = x$ et $D' : y = -x$ sont les deux droites passant par $O$ et faisant un angle de $45^\circ$ avec l'axe $(Ox)$, symétriques l'une de l'autre par rapport à $(Ox)$.

Pour les tracer, relier $O$ à $(1,1)$ pour $D$ et à $(1,-1)$ pour $D'$, puis prolonger les deux droites de part et d'autre de $O$.

```text
      D'                y                D
      \                 |                 /
        \               |               /
          \             |             /
            \           |           /
              \         |         /
                \     1 +       /
                  \     |     /
                    \   |   /
                      \ | /
----------------+-------O-------+--------------> x
               -1     / | \     1
                    /   |   \
                  /     |     \
                /       |       \
              /         |         \
            /           |           \
          /             |             \
        /               |               \
      /                 |                 \
```

### Q52

#### Solution

$D$ et $D'$ ont pour vecteurs directeurs respectifs $(1,1)$ et $(1,-1)$, et :

$$\langle (1,1), (1,-1) \rangle = 1 \times 1 + 1 \times (-1) = 0.$$

Les deux droites sont donc **orthogonales**.

### Q53

#### Solution

Sur $[0,\frac{\pi}{2}[$, la courbe part de $(1,0)$ avec une tangente verticale, puis $x$ et $y$ croissent vers $+\infty$ en restant sous l'asymptote $y = x$, car $y-x=-\cos t/(1+\sin t)<0$ (Q50).

Par symétrie par rapport à $(Ox)$, on obtient l'arc inférieur droit, **au-dessus** de $y = -x$. La symétrie par rapport à $(Oy)$ donne la branche de gauche ($x < 0$). Au total,

$$x^2 - y^2 = \frac{1}{\cos^2 t} - \tan^2 t = 1,$$

et $y=\tan t$ parcourt $\mathbb{R}$ sur $]-\pi/2,\pi/2[$. On obtient donc tous les points de la branche $x=\sqrt{1+y^2}$ et, par symétrie, de la branche $x=-\sqrt{1+y^2}$.

La courbe $C$ est **l'hyperbole équilatère d'équation $x^2-y^2=1$**, d'asymptotes $D$ et $D'$ et de sommets $(1,0)$ et $(-1,0)$.

Sur le repère de Q51, placer les sommets, puis les points d'abscisses $\pm\sqrt{2}$ aux ordonnées $\pm 1$ et ceux d'abscisses $\pm\sqrt{5}$ aux ordonnées $\pm 2$. Les étoiles représentent les deux branches de $C$.

```text
      D'                y                D
    * \                 |                 / *
      * \               |               / *
        * \             |             / *
          * \           |           / *
           *  \         |         /  *
             *  \     1 +       /  *
              *   \     |     /   *
               *    \   |   /    *
                *     \ | /     *
----------------*-------O-------*--------------> x
                *     / | \     *
               *    /   |   \    *
              *   /     |     \   *
             *  /       |       \  *
           *  /         |         \  *
          * /           |           \ *
        * /             |             \ *
      * /               |               \ *
    * /                 |                 \ *
```

### Q54

#### Solution

Sur $C$ : $x^2 - y^2 = \frac{1}{\cos^2 t} - \tan^2 t = 1$ pour tout $t$. L'équation $(EC_2) : x^2 - y^2 + \lambda y = 1$ devient $1 + \lambda \tan t = 1$ pour tout $t$, donc :

$$\boxed{\lambda = 0.}$$

### Q55

#### Solution

Les courbes $(H_\lambda)$ vérifient $(EC_2) : x^2 - y^2 + \lambda y = 1$. En dérivant par rapport à $x$ (avec $y = y(x)$) :

$$2x - 2y y' + \lambda y' = 0 \iff \lambda y' = 2y y' - 2x.$$

Multiplions $(EC_2)$ par $y'$ et remplaçons $\lambda y'$ par l'expression précédente. Ce calcul reste valable même si $y'=0$. On obtient

$$(x^2 - y^2 - 1)y' + 2y^2 y' - 2xy = 0,$$

soit $(x^2 + y^2 - 1)y' - 2xy = 0$, c'est-à-dire :

$$\boxed{(ED_2) : 2xy + (1 - x^2 - y^2)\, y' = 0.}$$

Pour $\lambda=\pm2$, l'équation $(EC_2)$ se réduit à $x^2=(y-\lambda/2)^2$. Elle décrit alors deux droites sécantes. Le calcul reste valable sur chacune d'elles.

### Q56

#### Solution

On applique le résultat admis avec $f(x,y,y') = 2xy + (1 - x^2 - y^2)y'$ : on remplace $y'$ par $-\frac{1}{y'}$ :

$$f\left(x, y, -\frac{1}{y'}\right) = 2xy + (1 - x^2 - y^2)\left(-\frac{1}{y'}\right) = 0.$$

En multipliant par $y' \neq 0$ :

$$2xy y' - (1 - x^2 - y^2) = 0,$$

$$\boxed{(EDO_2) : 2xy y' - 1 + x^2 + y^2 = 0, \quad y' \neq 0.}$$

### Q57

#### Solution

Si $y$ est $C^1$, alors $z = y^2$ est $C^1$ et $z' = 2y y'$. En substituant dans $(EDO_2)$ :

$$2xy y' - 1 + x^2 + y^2 = x z' + z - 1 + x^2 = 0,$$

$$\boxed{(E_1) : x z' + z - 1 + x^2 = 0.}$$

### Q58

#### Solution

Cherchons une solution polynomiale $z_p(x) = ax^2 + bx + c$ (le degré 2 est imposé par le terme $x^2$ du second membre). Alors $z_p' = 2ax + b$ et :

$$x(2ax+b) + ax^2 + bx + c - 1 + x^2 = (3a+1)x^2 + 2bx + (c-1) = 0 \quad \forall x.$$

Par identification : $3a + 1 = 0$, $2b = 0$, $c - 1 = 0$, soit $a = -\frac{1}{3}$, $b = 0$, $c = 1$ :

$$\boxed{z_p(x) = 1 - \frac{x^2}{3}.}$$

### Q59

#### Solution

$(E_1)$ s'écrit $x z' + z = 1 - x^2$. Sur tout intervalle $I$, on reconnaît une dérivée de produit

$$(x z)' = x z' + z = 1 - x^2.$$

En intégrant sur $I$, on obtient

$$xz(x) = x - \frac{x^3}{3} + \mu,\qquad \mu \in \mathbb R.$$

Si $0 \notin I$, on peut diviser par $x$. Les solutions sont

$$\boxed{z(x) = 1 - \frac{x^2}{3} + \frac{\mu}{x}, \quad \mu \in \mathbb{R}, \text{ sur } I.}$$

C'est la somme de la solution particulière $z_p$ (Q58) et de la solution générale de l'équation homogène $x z' + z = 0$, qui est $z_h = \frac{\mu}{x}$.

Si $0 \in I$, l'égalité intégrée évaluée en $0$ impose $\mu = 0$.

Pour $x\ne 0$, il vient $z(x)=1-x^2/3$, et $(E_1)$ donne $z(0)=1$. La solution de Q58 est donc l'unique solution sur un tel intervalle.

### Q60

#### Solution

Pour tout arc solution de $(EDO_2)$ avec $y'\ne 0$, on remplace $z$ par $y^2$ dans l'égalité intégrée de Q59, avant toute division par $x$. On obtient

$$xy^2 = x - \frac{x^3}{3} + \mu.$$

En multipliant par $3$, il vient

$$3x y^2 = 3x - x^3 + 3\mu,$$

soit $x^3 + 3x y^2 - 3x - 3\mu = 0$, c'est-à-dire :

$$\boxed{x(x^2 + 3y^2 - 3) - 3\mu = 0.}$$

Il s'agit d'une condition nécessaire. Un arc solution avec $y'\ne 0$ ne peut traverser $x=0$ car Q59 imposerait $y(0)^2=1$ et $2y(0)y'(0)=z'(0)=0$, donc $y'(0)=0$.

## Bilan

- **Problème 1** : $\Phi$ est un endomorphisme de $\mathbb{R}_n[X]$ ; $\deg \Phi(P) = \deg P - 1$ pour $P$ non constant (Q6) ; $\ker \Phi = \mathrm{Vect}(1)$ et $\mathrm{Im}\,\Phi = \mathbb{R}_{n-1}[X]$ (Q7-Q8) ; la formule de télescopage $\sum_{i=0}^n P(i) = Q(n+1) - Q(0)$ dès que $\Phi(Q) = P$ (Q9) ; la base $(H_i)$ des polynômes « coefficients binomiaux » vérifie $\Phi(H_i) = H_{i-1}$ pour $1 \leq i \leq n$ (Q12), d'où la décomposition $P = \sum_k \Phi^k(P)(0) H_k$ (Q15) ; application : $\sum k = \frac{n(n+1)}{2}$, $\sum k^2 = \frac{n(n+1)(2n+1)}{6}$, $\sum k^3 = \left(\frac{n(n+1)}{2}\right)^2$.
- **Problème 2** : dans $\mathbb{R}^3$, le plan $(S) : x+y+z=0$ a pour vecteur normal $(1,1,1)$ ; $\overrightarrow{OM} \wedge \overrightarrow{ON} = (1,1,1)$ et le produit mixte $(\overrightarrow{OM}, \overrightarrow{ON}, \overrightarrow{OA}) = 2$ donne le volume du parallélépipède et la distance $d(A,(S)) = \frac{2}{\sqrt{3}}$ ; la base $\tilde B$ est orthonormale directe, $P_{\tilde B,B} = P_{B,\tilde B}^{\mathrm T}$, et $(S)$ a pour équation $z=0$ dans $(O,\tilde B)$ ; la projection orthogonale sur $(S)$ a pour matrice $Q = P_{B,\tilde B} R P_{\tilde B,B}$, symétrique, diagonalisable, de valeurs propres 0 et 1. Trajectoires orthogonales : lorsque $y' \neq 0$, remplacer $y'$ par $-1/y'$ dans l'équation différentielle de la famille ; pour les droites $y = \lambda x$ on trouve les cercles $x^2+y^2 = \mu$ ; pour les hyperboles équilatères $x^2 - y^2 + \lambda y = 1$, le changement $z = y^2$ ramène à l'équation linéaire $x z' + z = 1 - x^2$, dont l'intégration donne $xz = x - \frac{x^3}{3} + \mu$. Les trajectoires vérifient $x(x^2 + 3y^2 - 3) = 3\mu$.

Méthodes à retenir : binôme de Newton dans $\mathbb{R}[X]$ (Q2) ; degré de $\Phi(P)$ et conséquences sur noyau/image via le théorème du rang (Q6-Q8) ; somme télescopique (Q9) ; base échelonnée en degrés (Q10) ; relation $\Phi(H_i) = H_{i-1}$ et itération (Q12-Q13) ; produit vectoriel, produit mixte et distance à un plan (Q23, Q26, Q29-Q30) ; l'inverse d'une matrice orthogonale est sa transposée, changement de base d'une projection (Q35, Q39) ; lecture des valeurs propres d'une projection dans une base où sa matrice est diagonale (Q40) ; élimination du paramètre pour trouver l'EDO d'une famille de courbes (Q43, Q55) ; substitution $y' \mapsto -1/y'$ pour les trajectoires orthogonales (Q44, Q56) ; changement de variable $z = y^2$ pour linéariser (Q57) ; résolution de $xz' + z = f(x)$ par le facteur intégrant $x$ (Q59).

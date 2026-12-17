# BCE ECS — Mathématiques S (ESSEC-HEC) 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/7f5db30ed886a543ecc6e321f132aca9726f5f41#diff-b2e4f06a857e39381ffc8fa824352de734a624ffa96e44c8e4998d46ed767b86) |

## Présentation du sujet

Épreuve de mathématiques de l'option scientifique (conception HEC Paris – ESSEC), mercredi 28 avril
2021, de 14 h à 18 h : 4 heures, sans calculatrice ni document. Un seul problème, quatorze questions
(46 sous-questions) en trois parties, sur la transformée de Fourier discrète $F_n$ de $\mathbb{C}^n$
lorsque $n=2^N$. Le sujet ne comporte pas de question Scilab : la partie III fait analyser un
algorithme donné en pseudo-code.

- **Partie I** (questions 1 à 7) : racines $n$-ièmes de l'unité, cas $n=2$ et $n=4$, inversibilité
  de $A_n$, formule de Parseval, valeurs propres de $F_n$.
- **Partie II** (questions 8 à 12) : puissances et réduction de la matrice $J_n$, structure et
  réduction des matrices circulantes, caractérisation par la commutation avec $J_n$.
- **Partie III** (questions 13 et 14) : algorithme récursif de calcul de $F_n(x)$, comptage des
  opérations, application au produit de convolution.

**Notions mobilisées.** Nombres complexes et sommes géométriques, polynômes (racines, degré),
calcul matriciel, polynôme annulateur, valeurs propres et sous-espaces propres, sous-espace stable
et endomorphisme induit, changement de base, dimension, suites arithmétiques, croissances comparées.

**Difficulté et gestion du temps.** Le sujet est long mais très guidé. Presque tous les calculs de
la partie I reposent sur la somme de la question 1(b) : il faut la traiter avec soin, puis écrire
chaque produit matriciel par son coefficient général. Les questions 2, 3, 4, 5, 8 et 13 sont
abordables et rapportent vite. Les passages délicats sont 3(e) (décompte des dimensions), 7 (calculs
avec $e_{\cos}$ et $e_{\sin}$), 12 (argument de dimension) et 14(a) (regroupement d'une somme
double). La partie III est indépendante de la partie II : on peut l'aborder en admettant 5(b).

**Notations du corrigé.** On écrit $\omega$ pour $\omega_n=\mathrm{e}^{2i\pi/n}$. Comme
$\lvert\omega\rvert=1$, on a $\overline{\omega}=\omega^{-1}$. Pour tout réel $\theta$,
$\mathrm{e}^{i\theta}=1$ si et seulement si $\theta\in2\pi\mathbb{Z}$. Lignes et colonnes sont
numérotées de $0$ à $n-1$ ; la colonne d'indice $j$ de $A_n$ est
$F_n(e_j)=\sum_{k=0}^{n-1}\omega^{kj}e_k$.

## Partie I — Premières propriétés de l'application $F_n$

On établit l'outil central (la somme des puissances d'une racine de l'unité), on l'essaie sur $n=2$
et $n=4$, puis on traite le cas général.

### Question 1

> [!INDICATION]
> (a) Écrire $\omega^k=\omega^{k'}$ sous la forme $\mathrm{e}^{i\theta}=1$, puis encadrer $k-k'$.
> Pour la factorisation, compter les racines obtenues et comparer les degrés.

> [!INDICATION]
> (b) La somme est géométrique : tout dépend de la raison, égale à $1$ ou non.

#### Solution

**(a)** $\omega^n=\mathrm{e}^{2i\pi}=1$ et, pour tout $k\in\mathbb{Z}$, **$(\omega^k)^n=(\omega^n)^k=1$**.

Soit $(k,k')\in[\![0,n-1]\!]^2$ tel que $\omega^k=\omega^{k'}$. Alors $\mathrm{e}^{2i\pi(k-k')/n}=1$,
donc $\dfrac{k-k'}{n}$ est un entier. Comme $\lvert k-k'\rvert\leqslant n-1 < n$, cet entier est nul et
$k=k'$. Par contraposée, **si $k\neq k'$, alors $\omega^k\neq\omega^{k'}$**.

Les complexes $\omega^0,\omega^1,\dots,\omega^{n-1}$ sont donc $n$ racines deux à deux distinctes de
$X^n-1$. Ce polynôme est alors divisible par $\prod_{k=0}^{n-1}(X-\omega^k)$, de même degré $n$ : le
quotient est une constante, égale à $1$ puisque les deux polynômes sont unitaires. D'où

$$
X^n-1=\prod_{k=0}^{n-1}\left(X-\omega^k\right)
$$

**(b)** La somme est géométrique, de raison $\omega^s$. Si $s=nm$ avec $m\in\mathbb{Z}$, alors
$\omega^s=(\omega^n)^m=1$ et la somme vaut $n$. Sinon $\dfrac{2\pi s}{n}\notin2\pi\mathbb{Z}$, donc
$\omega^s\neq1$ et, puisque $(\omega^s)^n=1$,

$$
\sum_{q=0}^{n-1}\omega^{sq}=\frac{1-(\omega^s)^n}{1-\omega^s}=0
$$

**La somme vaut $n$ si $s$ est un multiple de $n$, et $0$ sinon.**

> [!METHODE]
> Cette somme sert dans les questions 3, 4, 5 et 6 : chaque coefficient d'un produit de matrices du
> type $A_n$ s'y ramène. Avant de l'appliquer, vérifier dans quel intervalle varie l'exposant $s$
> pour savoir quand il est multiple de $n$.

### Question 2

> [!INDICATION]
> (a) Calculer $A_2^2$ : l'inverse s'en déduit sans résoudre de système.

> [!INDICATION]
> (b) Une propriété visible sur les coefficients de $A_2$ donne la diagonalisabilité ; un polynôme
> annulateur donne les valeurs propres possibles.

#### Solution

**(a)** $\omega_2=\mathrm{e}^{i\pi}=-1$, donc $A_2=\begin{pmatrix}1&1\\1&-1\end{pmatrix}$. Le calcul
donne $A_2^2=2I_2$, c'est-à-dire $A_2\times\frac12A_2=I_2$ : **$A_2$ est inversible et
$A_2^{-1}=\frac12A_2=\frac12\begin{pmatrix}1&1\\1&-1\end{pmatrix}$**.

**(b)** $A_2$ est symétrique réelle, donc **diagonalisable**. Le polynôme $X^2-2$ annule $A_2$ : ses
valeurs propres sont parmi $\sqrt2$ et $-\sqrt2$. Or

$$
A_2\begin{pmatrix}1\\\sqrt2-1\end{pmatrix}=\begin{pmatrix}\sqrt2\\2-\sqrt2\end{pmatrix}=\sqrt2\begin{pmatrix}1\\\sqrt2-1\end{pmatrix}
$$

$$
A_2\begin{pmatrix}1\\-1-\sqrt2\end{pmatrix}=\begin{pmatrix}-\sqrt2\\2+\sqrt2\end{pmatrix}=-\sqrt2\begin{pmatrix}1\\-1-\sqrt2\end{pmatrix}
$$

**Les valeurs propres de $A_2$ sont $\sqrt2$ et $-\sqrt2$**, et
**$\big((1,\sqrt2-1),(1,-1-\sqrt2)\big)$ est une base de vecteurs propres** (deux vecteurs propres
associés à deux valeurs propres distinctes, en dimension 2).

### Question 3

> [!INDICATION]
> (a), (b) Écrire le coefficient d'indice $(k,l)$ de chaque produit : c'est une somme de la question
> 1(b) avec $n=4$, d'exposant $k-l$ ou $k+l$.

> [!INDICATION]
> (d) $F_4(e_j)$ est la colonne d'indice $j$ de $A_4$ ; l'image de $e_\Sigma$ est la somme des
> colonnes. Un vecteur propre de $C_4$ donne les coordonnées d'un vecteur propre de $F_4$ dans la
> base $(e_0,e_\Sigma)$.

> [!INDICATION]
> (e) Compter les dimensions des sous-espaces propres déjà minorées : leur somme ne dépasse pas $4$.

#### Solution

**(a)** $\omega_4=\mathrm{e}^{i\pi/2}=i$, donc $A_4=(i^{kj})$ :

$$
A_4=\begin{pmatrix}1&1&1&1\\1&i&-1&-i\\1&-1&1&-1\\1&-i&-1&i\end{pmatrix}
\qquad
\overline{A_4}=\begin{pmatrix}1&1&1&1\\1&-i&-1&i\\1&-1&1&-1\\1&i&-1&-i\end{pmatrix}
$$

Le coefficient d'indice $(k,l)$ de $A_4\overline{A_4}$ est
$\sum_{j=0}^{3}i^{kj}\,\overline{i^{lj}}=\sum_{j=0}^{3}i^{(k-l)j}$. D'après 1(b) avec $n=4$, il vaut
$4$ si $k=l$ et $0$ sinon, car $\lvert k-l\rvert\leqslant3$. Donc **$A_4\overline{A_4}=4I_4$** :
**$A_4$ est inversible et $A_4^{-1}=\frac14\overline{A_4}$**.

**(b)** Le coefficient d'indice $(k,l)$ de $A_4^2$ est $\sum_{j=0}^{3}i^{(k+l)j}$ : il vaut $4$ si
$k+l$ est multiple de $4$, c'est-à-dire pour $(k,l)\in\{(0,0),(1,3),(2,2),(3,1)\}$, et $0$ sinon.

$$
A_4^2=4\begin{pmatrix}1&0&0&0\\0&0&0&1\\0&0&1&0\\0&1&0&0\end{pmatrix}
$$

La matrice écrite échange les coordonnées d'indices $1$ et $3$ : son carré est $I_4$. Donc
**$A_4^4=16I_4$** et **$X^4-16$ est un polynôme annulateur non nul de $A_4$**.

**(c)** Toute valeur propre de $A_4$ est racine de $X^4-16=(X-2)(X+2)(X-2i)(X+2i)$ : **les valeurs
propres possibles sont $2$, $-2$, $2i$ et $-2i$**.

**(d)** $F_4(e_0)$ est la colonne $0$ de $A_4$ : $F_4(e_0)=e_\Sigma$. $F_4(e_\Sigma)$ est la somme
des colonnes : $F_4(e_\Sigma)=(4,0,0,0)=4e_0$. Les images de $e_0$ et $e_\Sigma$ sont dans $P$ ; par
linéarité, **$P$ est stable par $F_4$**. La famille $(e_0,e_\Sigma)$, formée de deux vecteurs non
colinéaires, est une base de $P$, et

$$
C_4=\begin{pmatrix}0&4\\1&0\end{pmatrix}
$$

$C_4\begin{pmatrix}a\\b\end{pmatrix}=\lambda\begin{pmatrix}a\\b\end{pmatrix}$ s'écrit $4b=\lambda a$
et $a=\lambda b$ ; une solution non nulle impose $\lambda^2=4$. **Les valeurs propres de $C_4$ sont
$2$ et $-2$**, avec pour base de vecteurs propres $\big((2,1),(2,-1)\big)$ : $C_4(2,1)=(4,2)$ et
$C_4(2,-1)=(-4,2)$.

En revenant à $P$ : $2e_0+e_\Sigma=(3,1,1,1)$ vérifie $F_4(2e_0+e_\Sigma)=2(2e_0+e_\Sigma)$, et
$2e_0-e_\Sigma=(1,-1,-1,-1)$ vérifie $F_4(2e_0-e_\Sigma)=-2(2e_0-e_\Sigma)$. Ces vecteurs sont non
nuls : **$2$ et $-2$ sont valeurs propres de $F_4$, de vecteurs propres $(3,1,1,1)$ et
$(1,-1,-1,-1)$**.

**(e)** Avec les colonnes de $A_4$ :

$$
F_4(e_0+e_2)=(2,0,2,0)=2(e_0+e_2)
\qquad
F_4(e_1-e_3)=(0,2i,0,-2i)=2i(e_1-e_3)
$$

Donc $2i$ est valeur propre. Les vecteurs $(3,1,1,1)$ et $(1,0,1,0)$ ne sont pas colinéaires, donc
$\dim E_2(F_4)\geqslant2$ ; de plus $\dim E_{-2}(F_4)\geqslant1$ et $\dim E_{2i}(F_4)\geqslant1$. La
somme des dimensions des sous-espaces propres ne dépasse pas $4$ : ces inégalités sont des égalités
et $-2i$ n'est pas valeur propre. Ainsi **$\operatorname{Sp}(F_4)=\{2,-2,2i\}$**, avec

$$
E_2(F_4)=\operatorname{Vect}\big(e_0+e_2,\;2e_0+e_\Sigma\big)
\qquad
E_{-2}(F_4)=\operatorname{Vect}\big(2e_0-e_\Sigma\big)
\qquad
E_{2i}(F_4)=\operatorname{Vect}\big(e_1-e_3\big)
$$

La somme des dimensions vaut $4=\dim\mathbb{C}^4$ : **$F_4$ est diagonalisable**.

> [!PIEGE]
> Une racine d'un polynôme annulateur n'est qu'une valeur propre *possible* : $-2i$ est racine de
> $X^4-16$ sans être valeur propre de $A_4$. Il faut exhiber un vecteur propre, ou conclure par un
> décompte de dimensions comme ici.

### Question 4

> [!INDICATION]
> (a) Écrire $y_k$ comme une somme sur $j$ : question 1(b) pour i, somme géométrique de raison
> $a\omega^k$ pour ii, formule du binôme pour iii.

> [!INDICATION]
> (b) Partir de $y_{n-k}$ et utiliser $\omega^n=1$ ; le conjugué d'un réel est lui-même.

#### Solution

Par définition, $y_k=\sum_{j=0}^{n-1}\omega^{kj}x_j$.

**(a) i.** $y_k=\sum_{j=0}^{n-1}\omega^{kj}$ vaut $n$ si $k=0$ et $0$ si $k\in[\![1,n-1]\!]$ (question
1(b)) : **$y=n\,e_0$**.

**ii.** $y_k=\sum_{j=0}^{n-1}(a\omega^k)^j$. Comme $\lvert a\omega^k\rvert=\lvert a\rvert\neq1$, la
raison est différente de $1$, et $(a\omega^k)^n=a^n$ :

$$
y_k=\frac{1-a^n}{1-a\,\omega^k}\qquad\text{pour tout }k\in[\![0,n-1]\!]
$$

**iii.** Par la formule du binôme,

$$
y_k=\sum_{j=0}^{n-1}\binom{n-1}{j}\left(\omega^k\right)^j=\left(1+\omega^k\right)^{n-1}
$$

Comme $1+\omega^k=2\cos\!\left(\frac{k\pi}{n}\right)\mathrm{e}^{ik\pi/n}$, on peut aussi écrire
$y_k=(-1)^k\,2^{n-1}\cos^{n-1}\!\left(\frac{k\pi}{n}\right)\mathrm{e}^{-ik\pi/n}$.

**(b)** Soit $k\in[\![1,n-1]\!]$ ; alors $n-k\in[\![1,n-1]\!]$. Comme
$\omega^{(n-k)j}=\omega^{-kj}=\overline{\omega^{kj}}$ et que les $x_j$ sont réels,

$$
y_{n-k}=\sum_{j=0}^{n-1}\overline{\omega^{kj}}\,x_j=\overline{\sum_{j=0}^{n-1}\omega^{kj}x_j}=\overline{y_k}
$$

En conjuguant : **$y_k=\overline{y_{n-k}}$**.

### Question 5

> [!INDICATION]
> (a) Coefficient général du produit, puis question 1(b) ; l'exposant $k-l$ reste strictement entre
> $-n$ et $n$.

> [!INDICATION]
> (c) Transposer le produit $\overline{A_n}\,\overline{X}$ et utiliser la symétrie de $A_n$. Pour
> (d), appliquer la remarque de l'énoncé sur $\sum\lvert x_k\rvert^2$ au vecteur $F_n(x)$.

#### Solution

**(a)** Le coefficient d'indice $(k,l)$ de $A_n\overline{A_n}$ est
$\sum_{j=0}^{n-1}\omega^{kj}\,\overline{\omega^{lj}}=\sum_{j=0}^{n-1}\omega^{(k-l)j}$. Comme
$\lvert k-l\rvert\leqslant n-1$, l'entier $k-l$ est multiple de $n$ seulement si $k=l$ ; d'après
1(b), le coefficient vaut $n$ si $k=l$ et $0$ sinon. Donc **$A_n\overline{A_n}=nI_n$**, **$A_n$ est
inversible et $A_n^{-1}=\frac1n\overline{A_n}$**.

**(b)** La matrice de $F_n$ dans la base $\mathscr{B}_n$ est inversible, donc **$F_n$ est un
automorphisme de $\mathbb{C}^n$**, et $F_n^{-1}$ a pour matrice $\frac1n\overline{A_n}$ :

$$
F_n^{-1}\left(\sum_{k=0}^{n-1}x_ke_k\right)=\frac1n\sum_{k=0}^{n-1}\left(\sum_{j=0}^{n-1}\omega^{-kj}x_j\right)e_k
$$

**(c)** $A_n$ est symétrique ($\omega^{kj}=\omega^{jk}$), donc $\overline{A_n}$ aussi. En conjuguant
l'égalité de (a), $\overline{A_n}A_n=nI_n$. Avec $\overline{A_nX}=\overline{A_n}\,\overline{X}$ :

$$
\begin{aligned}
{}^t\!\left(\overline{A_nX}\right)A_nX&={}^t\!\overline{X}\;{}^t\!\overline{A_n}\;A_nX\\
&={}^t\!\overline{X}\;\overline{A_n}A_n\;X\\
&=n\,{}^t\!\overline{X}X
\end{aligned}
$$

**(d)** Soit $X$ la colonne de $x$ ; $Y=A_nX$ est la colonne de $F_n(x)$, de coefficients
$y_k=\sum_{j=0}^{n-1}\omega^{kj}x_j$. La remarque de l'énoncé donne
$\sum_k\lvert y_k\rvert^2={}^t\overline{Y}Y$ et $\sum_k\lvert x_k\rvert^2={}^t\overline{X}X$ ; la
question (c) s'écrit donc

$$
\sum_{k=0}^{n-1}\left\lvert\sum_{j=0}^{n-1}\omega^{kj}x_j\right\rvert^2=n\sum_{k=0}^{n-1}\lvert x_k\rvert^2
$$

### Question 6

> [!INDICATION]
> (a) Appliquer 5(c) à un vecteur propre $X$ ; ne pas oublier que ${}^t\overline{X}X>0$ parce que
> $X\neq0$.

> [!INDICATION]
> (b), (c) Coefficient général, avec cette fois $k+j$ entre $0$ et $2n-2$. Pour $A_n^4$, lire
> l'effet de $A_n^2$ sur les vecteurs de la base canonique.

#### Solution

**(a)** Soit $X\neq0$ tel que $A_nX=\lambda X$. Alors
${}^t\!\left(\overline{A_nX}\right)A_nX=\overline{\lambda}\lambda\,{}^t\overline{X}X$, soit
$\lvert\lambda\rvert^2\,{}^t\overline{X}X$, et 5(c) donne
$\lvert\lambda\rvert^2\,{}^t\overline{X}X=n\,{}^t\overline{X}X$. Comme
${}^t\overline{X}X=\sum_k\lvert x_k\rvert^2>0$, on obtient $\lvert\lambda\rvert^2=n$ :
**$\lvert\lambda\rvert=\sqrt n$**.

**(b)** Le coefficient d'indice $(k,j)$ de $A_n^2$ est
$b_{k,j}=\sum_{l=0}^{n-1}\omega^{kl}\omega^{lj}=\sum_{l=0}^{n-1}\omega^{(k+j)l}$ : il vaut $n$ si
$k+j$ est multiple de $n$, et $0$ sinon. Or $0\leqslant k+j\leqslant2n-2$ : $k+j$ est multiple de $n$
si et seulement si $k=j=0$, ou $k+j=n$, c'est-à-dire $k\in[\![1,n-1]\!]$ et $j=n-k$. Donc
**$b_{0,0}=n$, $b_{k,n-k}=n$ pour $k\in[\![1,n-1]\!]$, et $b_{k,j}=0$ sinon**.

**(c)** En lisant les colonnes de $A_n^2$ : $A_n^2e_0=n\,e_0$ et $A_n^2e_j=n\,e_{n-j}$ pour
$j\in[\![1,n-1]\!]$. Donc $A_n^4e_0=n^2e_0$ et $A_n^4e_j=n\,A_n^2e_{n-j}=n^2e_j$ :
**$A_n^4=n^2I_n$**.

**$X^4-n^2$ est un polynôme annulateur non nul de $A_n$.** Comme
$X^4-n^2=(X-\sqrt n)(X+\sqrt n)(X-i\sqrt n)(X+i\sqrt n)$, **les valeurs propres possibles de $A_n$
sont $\sqrt n$, $-\sqrt n$, $i\sqrt n$ et $-i\sqrt n$** (toutes de module $\sqrt n$, en accord avec
(a)).

### Question 7

> [!INDICATION]
> (a) Additionner et soustraire les colonnes d'indices $1$ et $n-1$ de $A_n$ ; $\omega^{k(n-1)}$ se
> simplifie, puis formules d'Euler.

> [!INDICATION]
> (b) $G_n=F_n\circ F_n$ : appliquer $F_n$ aux deux égalités de (a).

> [!INDICATION]
> (c), (d) Même démarche qu'en 3(d). Pour la liberté des familles, regarder une coordonnée bien
> choisie : c'est là que sert l'hypothèse $n\geqslant8$.

#### Solution

On pose $u=e_1+e_{n-1}$ et $v=e_1-e_{n-1}$ ; comme $n\geqslant8$, les indices $0$, $1$, $2$ et $n-1$
sont distincts.

**(a)** $F_n(u)$ est la somme des colonnes $1$ et $n-1$ de $A_n$ : sa coordonnée d'indice $k$ est
$\omega^k+\omega^{k(n-1)}=\omega^k+\omega^{-k}=2\cos\!\left(\frac{2k\pi}{n}\right)$. De même, celle de
$F_n(v)$ est $\omega^k-\omega^{-k}=2i\sin\!\left(\frac{2k\pi}{n}\right)$. Donc

$$
F_n(e_1+e_{n-1})=2\,e_{\cos}\qquad F_n(e_1-e_{n-1})=2i\,e_{\sin}
$$

**(b)** $G_n=F_n\circ F_n$, et d'après 6(c) $G_n(e_j)=n\,e_{n-j}$ pour $j\in[\![1,n-1]\!]$. Donc

$$
G_n(e_1+e_{n-1})=n(e_1+e_{n-1})\qquad G_n(e_1-e_{n-1})=-n(e_1-e_{n-1})
$$

Par (a), $e_{\cos}=\frac12F_n(u)$ et $e_{\sin}=\frac1{2i}F_n(v)$, d'où
$F_n(e_{\cos})=\frac12G_n(u)=\frac n2u$ et $F_n(e_{\sin})=\frac1{2i}G_n(v)=-\frac n{2i}v=i\frac n2v$,
car $-\frac1i=i$ :

$$
F_n(e_{\cos})=\frac n2(e_1+e_{n-1})\qquad F_n(e_{\sin})=i\,\frac n2(e_1-e_{n-1})
$$

**(c)** *Dimension.* Si $a\,u+b\,e_{\cos}=0$, la coordonnée d'indice $0$ donne $b\cos0=b=0$, puis
$a\,u=0$ donne $a=0$ car $u\neq0$. La famille $(u,e_{\cos})$ est libre : **$\dim Q=2$**.

*Stabilité.* $F_n(u)=2e_{\cos}\in Q$ et $F_n(e_{\cos})=\frac n2u\in Q$ : **$Q$ est stable par $F_n$**,
et la matrice de $F_{n|Q}$ dans la base $(u,e_{\cos})$ est

$$
\begin{pmatrix}0&\frac n2\\2&0\end{pmatrix}
$$

*Réduction.* L'équation aux éléments propres s'écrit $\frac n2b=\lambda a$ et $2a=\lambda b$ ; une
solution non nulle impose $\lambda^2=n$. **Les valeurs propres de cette matrice sont $\sqrt n$ et
$-\sqrt n$**, avec pour base de vecteurs propres $\big((\sqrt n,2),(\sqrt n,-2)\big)$.

*Conséquence.* Les vecteurs $\sqrt n\,u+2e_{\cos}$ et $\sqrt n\,u-2e_{\cos}$ sont non nuls et

$$
F_n\big(\sqrt n\,u\pm2e_{\cos}\big)=\pm n\,u+2\sqrt n\,e_{\cos}=\pm\sqrt n\,\big(\sqrt n\,u\pm2e_{\cos}\big)
$$

**$\sqrt n$ et $-\sqrt n$ sont valeurs propres de $F_n$, de vecteurs propres
$\sqrt n(e_1+e_{n-1})+2e_{\cos}$ et $\sqrt n(e_1+e_{n-1})-2e_{\cos}$.**

**(d)** Si $a\,v+b\,e_{\sin}=0$, la coordonnée d'indice $2$ donne
$b\sin\!\left(\frac{4\pi}{n}\right)=0$. Or $0<\frac{4\pi}{n}\leqslant\frac\pi2$, donc
$\sin\!\left(\frac{4\pi}{n}\right)>0$ et $b=0$, puis $a=0$ car $v\neq0$ : **$\dim R=2$**. Comme
$F_n(v)=2i\,e_{\sin}$ et $F_n(e_{\sin})=i\frac n2v$, **$R$ est stable par $F_n$** et la matrice de
$F_{n|R}$ dans la base $(v,e_{\sin})$ est

$$
\begin{pmatrix}0&i\frac n2\\2i&0\end{pmatrix}
$$

L'équation aux éléments propres s'écrit $i\frac n2b=\lambda a$ et $2ia=\lambda b$ ; une solution non
nulle impose $\lambda^2=-n$. Les valeurs propres sont $i\sqrt n$ et $-i\sqrt n$, de vecteurs propres
$(\sqrt n,2)$ et $(\sqrt n,-2)$. En effet

$$
F_n\big(\sqrt n\,v\pm2e_{\sin}\big)=\pm i\,n\,v+2i\sqrt n\,e_{\sin}=\pm i\sqrt n\,\big(\sqrt n\,v\pm2e_{\sin}\big)
$$

**$i\sqrt n$ et $-i\sqrt n$ sont valeurs propres de $F_n$, de vecteurs propres
$\sqrt n(e_1-e_{n-1})+2e_{\sin}$ et $\sqrt n(e_1-e_{n-1})-2e_{\sin}$.**

**(e)** D'après 6(c), les valeurs propres de $F_n$ sont parmi $\pm\sqrt n$ et $\pm i\sqrt n$ ; d'après
(c) et (d), ces quatre nombres sont valeurs propres. Pour $n\geqslant8$ :

$$
\operatorname{Sp}(F_n)=\left\{\sqrt n,\,-\sqrt n,\,i\sqrt n,\,-i\sqrt n\right\}
$$

> [!PIEGE]
> Pour $n=4$, $e_{\sin}=e_1-e_3$ : la famille $(e_1-e_{n-1},e_{\sin})$ est liée et $-2i$ n'est pas
> valeur propre (question 3). L'hypothèse $n\geqslant8$ n'est donc pas décorative ; il faut dire où
> elle intervient.

## Partie II — Lien avec les matrices circulantes

Le coefficient d'indice $(i,j)$ de $C(a)$ est $a_r$, où $r$ est le reste de $j-i$ modulo $n$. En
particulier, celui de $J_n$ vaut $1$ si $j-i\equiv1\pmod n$ et $0$ sinon. Toute la partie repose sur
un fait : les matrices circulantes sont les polynômes en $J_n$, et $A_n$ diagonalise $J_n$.

### Question 8

> [!INDICATION]
> (a) $\varphi_n(e_j)$ est la colonne d'indice $j$ de $J_n$ : attention à la première colonne.

> [!INDICATION]
> (b) Récurrence finie sur $k$ ; dans l'hérédité, l'indice $j=k$ passe d'un cas à l'autre et se
> traite à part.

#### Solution

**(a)** En lisant les colonnes de $J_n$ : **$\varphi_n(e_0)=e_{n-1}$ et $\varphi_n(e_j)=e_{j-1}$ pour
$j\in[\![1,n-1]\!]$**. En appliquant deux fois : **$\varphi_n^2(e_0)=e_{n-2}$,
$\varphi_n^2(e_1)=e_{n-1}$ et $\varphi_n^2(e_j)=e_{j-2}$ pour $j\in[\![2,n-1]\!]$**. Les colonnes de
$J_n^2$ sont donc, dans l'ordre, $e_{n-2},e_{n-1},e_0,e_1,\dots,e_{n-3}$ : son coefficient d'indice
$(i,j)$ vaut $1$ si $j-i\equiv2\pmod n$ et $0$ sinon. Pour $n\geqslant4$,
**$J_n^2=C(0,0,1,0,\dots,0)$** (et $J_2^2=I_2$).

**(b)** Par récurrence finie sur $k\in[\![1,n-1]\!]$. Pour $k=1$, c'est (a). Supposons la propriété
vraie au rang $k\leqslant n-2$ et calculons $\varphi_n^{k+1}(e_j)=\varphi_n\big(\varphi_n^k(e_j)\big)$.

- Si $j\in[\![k+1,n-1]\!]$ : $\varphi_n^{k+1}(e_j)=\varphi_n(e_{j-k})=e_{j-(k+1)}$, car $j-k\geqslant1$.
- Si $j=k$ : $\varphi_n^{k+1}(e_k)=\varphi_n(e_0)=e_{n-1}=e_{n-(k+1)+k}$.
- Si $j\in[\![0,k-1]\!]$ : $\varphi_n^{k+1}(e_j)=\varphi_n(e_{n-k+j})=e_{n-(k+1)+j}$, car
  $n-k+j\geqslant1$.

La propriété est vraie au rang $k+1$, donc pour tout $k\in[\![1,n-1]\!]$.

**(c)** Avec $k=n-1$ : $\varphi_n^{n-1}(e_{n-1})=e_0$ et $\varphi_n^{n-1}(e_j)=e_{j+1}$ pour
$j\in[\![0,n-2]\!]$. En appliquant $\varphi_n$ : $\varphi_n^n(e_{n-1})=\varphi_n(e_0)=e_{n-1}$ et
$\varphi_n^n(e_j)=\varphi_n(e_{j+1})=e_j$. Donc **$\varphi_n^n(e_j)=e_j$ pour tout $j$** : les
endomorphismes $\varphi_n^n$ et $\mathrm{id}$ coïncident sur une base, **$\varphi_n^n=\mathrm{id}_{\mathbb{C}^n}$**.

**(d)** Pour $k\in[\![1,n-1]\!]$, les colonnes de $J_n^k$ sont
$e_{n-k},\dots,e_{n-1},e_0,\dots,e_{n-k-1}$ : le coefficient d'indice $(i,j)$ vaut $1$ si
$j-i\equiv k\pmod n$ et $0$ sinon. Autrement dit

$$
J_n^k=\begin{pmatrix}0&I_{n-k}\\I_k&0\end{pmatrix}=C(e_k)\quad\text{pour }k\in[\![1,n-1]\!],\qquad J_n^n=I_n=C(e_0)
$$

où $C(e_k)$ est la matrice circulante associée au vecteur $e_k$ ($a_k=1$, les autres $a_j$ nuls).

### Question 9

> [!INDICATION]
> (a) La question 8(c) fournit un polynôme annulateur ; ses racines sont connues depuis 1(a).

> [!INDICATION]
> (b) Décrire l'effet de $\varphi_n$ sur les coordonnées d'un vecteur : elles sont décalées d'un
> cran. Appliquer au vecteur de coordonnées $\omega^{kl}$.

> [!INDICATION]
> (c) Compter les valeurs propres distinctes obtenues et comparer à la dimension ; la matrice de
> passage se lit sur (b).

#### Solution

**(a)** $J_n^n=I_n$ : le polynôme $X^n-1$ annule $J_n$. D'après 1(a), **les valeurs propres possibles
de $J_n$ sont les $\omega^k$, $k\in[\![0,n-1]\!]$**.

**(b)** D'après 8(a), pour $w=\sum_{l=0}^{n-1}w_le_l$, on a
$\varphi_n(w)=\sum_{l=0}^{n-2}w_{l+1}e_l+w_0e_{n-1}$. Pour $w=F_n(e_k)$, $w_l=\omega^{kl}$ :
$w_{l+1}=\omega^k w_l$ pour $l\leqslant n-2$, et $w_0=1=\omega^{kn}=\omega^kw_{n-1}$. Donc

$$
\varphi_n\big(F_n(e_k)\big)=\omega^k\,F_n(e_k)
$$

et $F_n(e_k)\neq0$ (sa coordonnée d'indice $0$ vaut $1$) : **$F_n(e_k)$ est vecteur propre de
$\varphi_n$ pour la valeur propre $\omega^k$**.

**(c)** $\varphi_n$ admet donc les $n$ valeurs propres distinctes $\omega^0,\dots,\omega^{n-1}$
(question 1(a)) en dimension $n$ : il n'y en a pas d'autre, chaque sous-espace propre est une droite,

$$
E_{\omega^k}(\varphi_n)=\operatorname{Vect}\big(F_n(e_k)\big)=\operatorname{Vect}\left(\sum_{l=0}^{n-1}\omega^{kl}e_l\right)\qquad k\in[\![0,n-1]\!]
$$

et **$\varphi_n$, donc $J_n$, est diagonalisable dans $\mathcal{M}_n(\mathbb{C})$**. La famille
$\big(F_n(e_0),\dots,F_n(e_{n-1})\big)$ est une base de vecteurs propres ; la matrice de passage de
$\mathscr{B}_n$ à cette base est $A_n$. La formule de changement de base donne
$J_n=A_nD_nA_n^{-1}$ et, avec 5(a),

$$
J_n=\frac1nA_nD_n\overline{A_n}
$$

### Question 10

> [!INDICATION]
> (a) Voir $\operatorname{Circ}_n(\mathbb{C})$ comme l'image d'une application linéaire injective
> définie sur $\mathbb{C}^n$ ; la question 8(d) identifie les images des vecteurs de base.

> [!INDICATION]
> (b) Multiplier deux combinaisons linéaires de puissances de $J_n$ et utiliser $J_n^n=I_n$.

#### Solution

**(a)** L'application $C:a\mapsto C(a)$, de $\mathbb{C}^n$ dans $\mathcal{M}_n(\mathbb{C})$, est
linéaire (chaque coefficient de $C(a)$ est une coordonnée de $a$) et
$\operatorname{Circ}_n(\mathbb{C})$ est son image : **c'est un sous-espace vectoriel de
$\mathcal{M}_n(\mathbb{C})$**. $C$ est injective (la première ligne de $C(a)$ est $a$), donc l'image
de la base canonique est une base de l'image. D'après 8(d), **$(I_n,J_n,J_n^2,\dots,J_n^{n-1})$ est
une base de $\operatorname{Circ}_n(\mathbb{C})$, qui est de dimension $n$**.

**(b)** Soient $M=\sum_{k=0}^{n-1}a_kJ_n^k$ et $M'=\sum_{l=0}^{n-1}b_lJ_n^l$ deux matrices circulantes.
Alors $MM'=\sum_{k,l}a_kb_lJ_n^{k+l}$. Comme $J_n^n=I_n$, chaque $J_n^{k+l}$ est égale à une matrice
$J_n^r$ avec $r\in[\![0,n-1]\!]$, donc est circulante. $MM'$ est combinaison linéaire de matrices
circulantes : **$\operatorname{Circ}_n(\mathbb{C})$ est stable pour la multiplication**.

### Question 11

> [!INDICATION]
> (a) Décomposer $a$ dans la base canonique et utiliser la linéarité de $a\mapsto C(a)$.

> [!INDICATION]
> (b) Élever $J_n=A_nD_nA_n^{-1}$ à la puissance $k$, puis factoriser $A_n$ à gauche et $A_n^{-1}$
> à droite. Pour (c), chercher si l'une des valeurs propres est nulle.

#### Solution

**(a)** $a=\sum_{k=0}^{n-1}a_ke_k$ et $C$ est linéaire, donc $C(a)=\sum_ka_kC(e_k)$. D'après 8(d),
$C(e_k)=J_n^k$ (avec $J_n^0=I_n$) :

$$
C(a)=\sum_{k=0}^{n-1}a_kJ_n^k
$$

**(b)** Comme $J_n=A_nD_nA_n^{-1}$, on a $J_n^k=A_nD_n^kA_n^{-1}$ pour tout $k\in\mathbb{N}$, donc

$$
C(a)=A_n\left(\sum_{k=0}^{n-1}a_kD_n^k\right)A_n^{-1}
$$

La matrice entre parenthèses est diagonale. **$C(a)$ est diagonalisable dans
$\mathcal{M}_n(\mathbb{C})$**, et ses valeurs propres sont les coefficients diagonaux

$$
\mu_j=\sum_{k=0}^{n-1}a_k\,\omega^{jk}\qquad j\in[\![0,n-1]\!]
$$

c'est-à-dire **les coordonnées de $F_n(a)$** ; $F_n(e_j)$ est un vecteur propre associé à $\mu_j$.

**(c)** Pour $n\geqslant4$ (les indices $1$ et $n-1$ sont alors distincts), $S_n=J_n+J_n^{n-1}$ et
$\mu_j=\omega^j+\omega^{j(n-1)}=\omega^j+\omega^{-j}$ : **les valeurs propres de $S_n$ sont les
$2\cos\!\left(\frac{2j\pi}{n}\right)$, $j\in[\![0,n-1]\!]$**. Comme $n=2^N$ avec $N\geqslant2$,
$j=\frac n4$ est un entier de $[\![0,n-1]\!]$ et $2\cos\!\left(\frac\pi2\right)=0$ : $0$ est valeur
propre, **$S_n$ n'est pas inversible**. (Pour $n=2$, les indices $1$ et $n-1$ coïncident :
$S_2=C(0,1)=J_2$, de valeurs propres $1$ et $-1$, est inversible.)

> [!METHODE]
> Une matrice diagonalisable est inversible si et seulement si $0$ n'est pas valeur propre. Ici la
> réponse tient à l'hypothèse $n=2^N$ : c'est elle qui rend $\frac n4$ entier.

### Question 12

> [!INDICATION]
> (b) Appliquer $\varphi_n$ à $g\big(F_n(e_k)\big)$ et utiliser la commutation : ce vecteur est dans
> un sous-espace propre de $\varphi_n$, dont la dimension est connue.

> [!INDICATION]
> (c), (d) Reconnaître une formule de changement de base. Pour l'égalité finale, une inclusion et
> une comparaison de dimensions suffisent.

#### Solution

**(a)** Soit $M=\sum_ka_kJ_n^k$ une matrice circulante. Alors
$J_nM=\sum_ka_kJ_n^{k+1}=MJ_n$ : **$\operatorname{Circ}_n(\mathbb{C})\subset\Omega$**.

**(b)** $J_nM=MJ_n$ s'écrit $\varphi_n\circ g=g\circ\varphi_n$. Avec 9(b),

$$
\varphi_n\Big(g\big(F_n(e_k)\big)\Big)=g\Big(\varphi_n\big(F_n(e_k)\big)\Big)=\omega^k\,g\big(F_n(e_k)\big)
$$

Donc $g\big(F_n(e_k)\big)\in E_{\omega^k}(\varphi_n)=\operatorname{Vect}\big(F_n(e_k)\big)$ d'après
9(c) : **il existe $\lambda_k\in\mathbb{C}$ tel que $g\big(F_n(e_k)\big)=\lambda_kF_n(e_k)$**.

**(c)** $\frac1n\overline{A_n}MA_n=A_n^{-1}MA_n$ est la matrice de $g$ dans la base
$\big(F_n(e_0),\dots,F_n(e_{n-1})\big)$. D'après (b), elle est diagonale :

$$
\frac1n\overline{A_n}MA_n=\operatorname{diag}(\lambda_0,\lambda_1,\dots,\lambda_{n-1})
$$

**(d)** $\Omega$ est le noyau de l'application linéaire $M\mapsto J_nM-MJ_n$ : **c'est un sous-espace
vectoriel de $\mathcal{M}_n(\mathbb{C})$**. L'application $\Psi:M\mapsto A_n^{-1}MA_n$ est un
automorphisme de $\mathcal{M}_n(\mathbb{C})$ (de réciproque $N\mapsto A_nNA_n^{-1}$) et, d'après (c),
$\Psi(\Omega)$ est inclus dans l'espace des matrices diagonales, de dimension $n$ : $\dim\Omega\leqslant n$.
D'après (a) et 10(a), $\Omega$ contient $\operatorname{Circ}_n(\mathbb{C})$, de dimension $n$ :
$\dim\Omega\geqslant n$. Donc **$\dim\Omega=n$** et, par inclusion et égalité des dimensions,
**$\Omega=\operatorname{Circ}_n(\mathbb{C})$**.

> [!METHODE]
> Un endomorphisme qui commute avec $\varphi_n$ laisse stable chaque sous-espace propre de
> $\varphi_n$. Quand ces sous-espaces sont des droites, il est diagonal dans la même base.

## Partie III — Construction algorithmique

On découpe le calcul de $F_n(x)$ en deux calculs de taille $\frac n2$, on compte les opérations,
puis on compare deux façons de calculer un produit de convolution.

### Question 13

> [!INDICATION]
> (a) Séparer la somme selon la parité de $j$ ; relier $\omega_n^2$ à $\omega_{n/2}$ et calculer
> $\omega_n^{n/2}$.

> [!INDICATION]
> (b), (c) Dire ce que contient la variable $A$ au début de chaque tour. Compter ensuite les
> opérations d'un tour, ligne par ligne.

> [!INDICATION]
> (d) Diviser la relation de récurrence par $2^N$ : la suite $(v_N)$ est d'un type connu.

#### Solution

On utilise $\omega_{n/2}=\mathrm{e}^{4i\pi/n}=\omega^2$, $\omega^n=1$ et $\omega^{n/2}=\mathrm{e}^{i\pi}=-1$.
Pour $n=2$, $F_1$ est l'identité de $\mathbb{C}$ ($A_1=(1)$), en accord avec $u_0=0$.

**(a)** Soit $k\in[\![0,\frac n2-1]\!]$. On sépare les indices pairs $j=2m$ et impairs $j=2m+1$ :

$$
\begin{aligned}
[F_n(x)]_k&=\sum_{m=0}^{n/2-1}\omega^{2km}x_{2m}+\sum_{m=0}^{n/2-1}\omega^{k(2m+1)}x_{2m+1}\\
&=\sum_{m=0}^{n/2-1}\left(\omega^2\right)^{km}y_m+\omega^k\sum_{m=0}^{n/2-1}\left(\omega^2\right)^{km}z_m\\
&=[F_{n/2}(y)]_k+\omega^k\,[F_{n/2}(z)]_k
\end{aligned}
$$

En remplaçant $k$ par $k+\frac n2$ : $\omega^{2(k+n/2)m}=\omega^{2km}\omega^{nm}=\omega^{2km}$ et
$\omega^{(k+n/2)(2m+1)}=\omega^{k(2m+1)}\,\omega^{nm}\,\omega^{n/2}=-\omega^k\omega^{2km}$, d'où

$$
[F_n(x)]_{k+n/2}=[F_{n/2}(y)]_k-\omega^k\,[F_{n/2}(z)]_k
$$

**(b)** Au début du tour d'indice $k$, la variable $A$ contient $\omega^k$ : c'est vrai pour $k=0$
(ligne 1) et la ligne 6 multiplie $A$ par $\omega$ à chaque tour. Au tour $k$, on a donc
$B=\omega^k[F_{n/2}(z)]_k$, puis, d'après (a), $\alpha_k=[F_n(x)]_k$ et
$\alpha_{k+n/2}=[F_n(x)]_{k+n/2}$. Quand $k$ décrit $[\![0,\frac n2-1]\!]$, les indices $k$ et
$k+\frac n2$ décrivent $[\![0,n-1]\!]$ : **$(\alpha_0,\dots,\alpha_{n-1})=F_n(x)$**.

**(c)** Pour $N\geqslant1$, le calcul de $F_n(x)$ demande celui de $F_{n/2}(y)$ et de $F_{n/2}(z)$,
soit $2u_{N-1}$ opérations, puis la boucle : $\frac n2$ tours de $4$ opérations chacun (une
multiplication ligne 3, une addition ligne 4, une soustraction ligne 5, une multiplication ligne 6),
soit $4\times\frac n2=2n=2^{N+1}$ opérations. Donc

$$
u_N=2u_{N-1}+2^{N+1}
$$

**(d)** Pour $N\geqslant1$, $v_N=\dfrac{2u_{N-1}+2^{N+1}}{2^N}=v_{N-1}+2$ : la suite $(v_N)$ est
arithmétique de raison $2$ et $v_0=u_0=0$, donc $v_N=2N$. Ainsi, avec $N=\log_2n=\dfrac{\ln n}{\ln2}$ :

$$
u_N=N\,2^{N+1}=2n\log_2n=\frac{2\,n\ln n}{\ln2}
$$

> [!PIEGE]
> Chaque tour de boucle compte quatre opérations et non trois : la mise à jour de $A$ (ligne 6) est
> une multiplication de complexes. L'oublier donne $u_N=2u_{N-1}+3\times2^{N-1}$, qui n'est pas la
> relation demandée.

### Question 14

> [!INDICATION]
> (a) Développer le produit des deux sommes et regrouper les termes selon la valeur de $j+l$. Les
> coordonnées nulles de $\widetilde y$ et $\widetilde z$ font disparaître les termes d'indice
> supérieur ou égal à $n$.

> [!INDICATION]
> (b) La transformée inverse a la même forme que $F_n$, avec $\overline{\omega}$ à la place de
> $\omega$ et une division par $n$ : l'algorithme de la question 13 s'adapte.

> [!INDICATION]
> (c) Compter les multiplications et les additions du calcul direct de chaque $x_k$, puis comparer
> les ordres de grandeur.

#### Solution

**(a)** On a $[F_n(\widetilde y)]_k=\sum_{j=0}^{n-1}\omega^{kj}y_j$ et
$[F_n(\widetilde z)]_k=\sum_{l=0}^{n-1}\omega^{kl}z_l$. En développant le produit et en regroupant
selon la valeur de $m=j+l$ :

$$
[F_n(\widetilde y)]_k\,[F_n(\widetilde z)]_k=\sum_{m=0}^{2n-2}\omega^{km}\sum_{j+l=m}y_jz_l
$$

où la somme intérieure porte sur les couples $(j,l)\in[\![0,n-1]\!]^2$ tels que $j+l=m$. Si
$m\geqslant n$, tout couple vérifie $j\geqslant\frac n2$ ou $l\geqslant\frac n2$ (sinon
$j+l\leqslant n-2$), donc $y_jz_l=0$ : ces termes sont nuls. Si $m\leqslant n-1$, la somme intérieure
est $\sum_{j=0}^{m}y_jz_{m-j}=x_m$. Il reste

$$
[F_n(\widetilde y)]_k\,[F_n(\widetilde z)]_k=\sum_{m=0}^{n-1}\omega^{km}x_m=[F_n(x)]_k
$$

**(b)** *Première étape.* Deux transformées par l'algorithme de la question 13 : $2u_N=4n\log_2n$
opérations.

*Deuxième étape.* $n$ multiplications.

*Troisième étape.* D'après 5(b), $[F_n^{-1}(w)]_k=\frac1n\sum_{j=0}^{n-1}\overline{\omega}^{\,kj}w_j$.
L'algorithme de la question 13 s'applique en remplaçant $\omega$ par $\overline{\omega}$ (on a encore
$\overline{\omega}^{\,2}=\overline{\omega_{n/2}}$ et $\overline{\omega}^{\,n/2}=-1$), soit $u_N$
opérations, suivies de $n$ divisions par $n$ : $u_N+n=2n\log_2n+n$ opérations.

Au total, $3u_N+2n=6n\log_2n+2n$ opérations. Comme $2n$ est négligeable devant $n\log_2n$, le nombre
d'opérations est **équivalent à $6n\log_2n=\dfrac{6\,n\ln n}{\ln2}$** quand $n$ tend vers $+\infty$.

**(c)** Par la définition, le calcul de $x_k$ demande $k+1$ multiplications et $k$ additions, soit
$2k+1$ opérations ; au total

$$
\sum_{k=0}^{n-1}(2k+1)=n^2
$$

opérations. Même en ne calculant que les produits $y_jz_l$ non nuls a priori, il en reste
$\left(\frac n2\right)^2$ : le coût direct est de l'ordre de $n^2$. Par croissances comparées,
$\dfrac{6n\log_2n}{n^2}=\dfrac{6\ln n}{n\ln2}$ tend vers $0$ : **pour $n$ grand, la méthode par
transformée de Fourier est beaucoup plus économique**. Précisément, $6n\log_2n+2n < n^2$ équivaut à
$6N+2<2^N$, vrai dès que $N\geqslant6$ ($n\geqslant64$) ; il y a égalité pour $n=32$, et la
définition reste plus économique pour $n\leqslant16$. Pour $n=1024$ : $63\,488$ opérations contre
$1\,048\,576$.

## Bilan

**Résultats à retenir.**

- $A_n\overline{A_n}=nI_n$ : $F_n$ est inversible, d'inverse de matrice $\frac1n\overline{A_n}$, et
  vérifie la formule de Parseval.
- $A_n^4=n^2I_n$ : les valeurs propres de $F_n$ sont parmi $\pm\sqrt n$, $\pm i\sqrt n$ ; toutes les
  quatre sont atteintes dès que $n\geqslant8$, alors que $\operatorname{Sp}(F_4)=\{2,-2,2i\}$.
- Les matrices circulantes sont les polynômes en $J_n$, donc les matrices qui commutent avec $J_n$ ;
  $A_n$ les diagonalise toutes et les valeurs propres de $C(a)$ sont les coordonnées de $F_n(a)$.
- L'algorithme récursif calcule $F_n(x)$ en $2n\log_2n$ opérations ; le produit de convolution coûte
  alors de l'ordre de $6n\log_2n$ opérations, au lieu de $n^2$ par la définition.

**Méthodes à retenir.**

- Écrire le coefficient général d'un produit de matrices plutôt que de calculer case par case, puis
  reconnaître une somme géométrique.
- Polynôme annulateur : il donne les valeurs propres possibles ; on conclut en exhibant des vecteurs
  propres ou en comptant les dimensions.
- Sous-espace stable de dimension 2 : la matrice de l'endomorphisme induit donne des valeurs propres
  et des vecteurs propres de l'endomorphisme de départ.
- Égalité de deux sous-espaces : une inclusion et l'égalité des dimensions.
- Coût d'un algorithme récursif : relation de récurrence, puis changement de suite pour se ramener à
  une suite arithmétique.

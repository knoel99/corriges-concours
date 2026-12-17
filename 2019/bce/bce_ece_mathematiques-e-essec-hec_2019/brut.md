# BCE ECE — Mathématiques E (ESSEC-HEC) 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L’épreuve dure quatre heures, sans calculatrice. L’exercice porte sur les matrices de rang un et les opérations élémentaires. Le problème étudie les fonctions génératrices des moments et des cumulants : identification de lois discrètes, simulation en Scilab, exemples de lois usuelles, puis calcul du cumulant d’ordre quatre. La numérotation reprend à Q1 au début du problème, conformément au sujet.

## Exercice

### Q1
#### Solution

**a) (i)** La $i$-ème ligne de $M=CL$ est $c_iL$, d’où
$$M=\begin{pmatrix}0&0&0\\1&2&-1\\2&4&-2\end{pmatrix}.$$
Le produit $LC$ est le scalaire $0+2-2=0$. Par associativité,
$$\boxed{M^2=C(LC)L=0_{3,3}}.$$

**(ii)** Les colonnes de $M$ sont $C$, $2C$ et $-C$, avec $C\ne0$. Ainsi **$M$ est de rang un**.

**(iii)** Toute valeur propre $\lambda$ de $M$ vérifie $\lambda^2=0$, puisque $M^2=0$. Si $M$ était diagonalisable, elle serait semblable à la matrice diagonale nulle, donc nulle. Or $M\ne0$ : **$M$ n’est pas diagonalisable**.

**b) (i)** Le produit de $P$ par la colonne de coordonnées $(x,y,z)$ a pour coordonnées $(y,x,z-2y)$. Il est nul seulement si $x=y=z=0$. La matrice carrée $P$ est donc inversible, et
$$PC=\begin{pmatrix}1\\0\\0\end{pmatrix}=e_1.$$

**(ii)** La condition demandée équivaut à $LQ=e_1^\top$. On peut choisir
$$Q=\begin{pmatrix}1&-2&1\\0&1&0\\0&0&1\end{pmatrix}.$$
Cette matrice triangulaire à diagonale unité est inversible. Le produit de $L$ par ses colonnes donne respectivement $1$, $0$ et $0$.

**(iii)** Pour toute matrice $Q$ convenable, $PMQ=(PC)(LQ)$. Ainsi
$$\boxed{PMQ=e_1e_1^\top=E_{1,1}}.$$

### Q2
#### Solution

**a)** Les deux fonctions Scilab sont :

```scilab
function B = addlig(b,i,j,A)
    B = A;
    B(i,:) = A(i,:) + b*A(j,:);
endfunction

function B = echlig(i,j,A)
    B = A;
    B(i,:) = A(j,:);
    B(j,:) = A(i,:);
endfunction
```

**b)** Dans `multligmat`, la matrice $D$ est diagonale, avec $D_{ii}=a$ et tous ses autres coefficients diagonaux égaux à $1$. Pour tout indice de ligne $k$ et de colonne $\ell$,
$$(DA)_{k\ell}=D_{kk}A_{k\ell}.$$
Ainsi **seule la ligne $i$ est multipliée par $a$**, exactement comme dans `multlig`.

### Q3
#### Solution

**a) (i)** Prenons pour $C$ une colonne non nulle de $M$. L’espace engendré par les colonnes est de dimension un : toute colonne d’indice $j$ s’écrit $\ell_jC$. La ligne $L=\begin{pmatrix}\ell_1&\cdots&\ell_n\end{pmatrix}$ est non nulle puisque le coefficient de la colonne choisie vaut $1$. Par construction, **$M=CL$**.

**(ii)** Posons $s=\sum_{i=1}^n c_i\ell_i$. Comme $LC=s$,
$$MC=C(LC)=sC.$$
Ainsi **$s$ est une valeur propre de $M$**, de vecteur propre $C$.

**(iii)** D’après le théorème du rang, $\dim\ker M=n-1$. Si $s\ne0$, le vecteur $C$ n’appartient pas à ce noyau. En l’adjoignant à une base du noyau, on obtient une base de vecteurs propres. **$M$ est alors diagonalisable.**

**b) (i)** Complétons $C$ en une base de $\mathbb R^n$ et notons $A$ la matrice de ses colonnes. Avec $P=A^{-1}$, on a $PC=e_1$. De même, soit $B$ une matrice de base de première colonne $L^\top$. Alors $B^{-1}L^\top=e_1$. La matrice $Q=(B^{-1})^\top$ est inversible et vérifie $LQ=e_1^\top$. Il en résulte
$$\boxed{PMQ=E_{1,1}}.$$

**(ii)** Soit $T_k$ la matrice qui échange $e_1$ et $e_k$ en fixant les autres vecteurs de la base canonique, avec $T_1=I_n$. Posons $P_i=T_iP$ et $Q_j=QT_j$. Ces matrices sont inversibles. Comme $T_j$ est symétrique,
$$\begin{aligned}
P_iMQ_j&=T_iE_{1,1}T_j\\
&=e_ie_j^\top\\
&=E_{i,j}.
\end{aligned}$$

## Problème

On note $M_X(t)=E(e^{tX})$ lorsqu’elle est finie, $K_X(t)=\ln M_X(t)$ et $Q_p(X)=K_X^{(p)}(0)$ sous la condition de régularité de l’énoncé.

## Partie I. Fonction génératrice des moments de variables aléatoires discrètes

### Q1
#### Solution

**a)** Par transfert, pour tout $t\in\mathbb R$,
$$M_X(t)=\sum_{k=-n}^n P(X=k)e^{kt}.$$
Cette somme finie de fonctions de classe $C^\infty$ est **de classe $C^\infty$ sur $\mathbb R$**.

**b)** On peut dériver terme à terme la somme finie. À l’ordre $p\ge1$, le terme $e^{kt}$ devient $k^pe^{kt}$, donc
$$\boxed{M_X^{(p)}(0)=\sum_{k=-n}^n k^pP(X=k)=E(X^p)}.$$

**c) (i)** Par le changement d’indice $j=k-n$,
$$\begin{aligned}
G_X(e^t)&=\sum_{j=-n}^n P(X=j)e^{(j+n)t}\\
&=e^{nt}M_X(t).
\end{aligned}$$

**(ii)** La même identité vaut pour $Y$. L’hypothèse $M_X=M_Y$ donne donc $G_X(e^t)=G_Y(e^t)$ pour tout réel $t$.

**(iii)** Le polynôme $G_X-G_Y$ s’annule sur $]0,+\infty[$, donc est nul. L’identification des coefficients donne $P(X=k-n)=P(Y=k-n)$ pour $0\le k\le 2n$. Ainsi **$X$ et $Y$ ont même loi**.

### Q2
#### Solution

**a) (i)** $X_2$ prend les valeurs $0,1,2$, chacune avec une probabilité positive. Le signe $S$ est indépendant et équiprobable sur $\{-1,1\}$. Le support de $Y_2=SX_2$ est donc **$\{-2,-1,0,1,2\}$**.

**(ii)** Les probabilités binomiales de $X_2$ sont respectivement $1/4,1/2,1/4$. Pour $k=1,2$, chacune des valeurs $k$ et $-k$ de $Y_2$ reçoit la moitié de la masse de $X_2$ en $k$. La masse en $0$ reste inchangée.

| $y$ | $-2$ | $-1$ | $0$ | $1$ | $2$ |
|---|---:|---:|---:|---:|---:|
| $P(Y_2=y)$ | $1/8$ | $1/4$ | $1/4$ | $1/4$ | $1/8$ |

**b)** Conditionnellement à $S=-1$, la variable $X_2-(S+1)$ a la loi de $X_2$ ; conditionnellement à $S=1$, elle a celle de $X_2-2$. Or $2-X_2$ a même loi que $X_2$, par symétrie des probabilités binomiales. Ainsi $X_2-2$ a même loi que $-X_2$. Le mélange équiprobable des lois de $X_2$ et $-X_2$ est précisément la loi de $Y_2$ :
$$\boxed{X_2-(S+1)\ \overset{\mathcal L}{=}\ Y_2}.$$

### Q3
#### Solution

**a)** `X` est une matrice $10\times2$ de tirages indépendants de loi $\mathcal B(2,1/2)$. `B` contient des tirages indépendants de loi $\mathcal B(1,1/2)$, indépendants de `X`. La transformation `2*B-ones(n,2)` donne donc dans `S` vingt signes indépendants, équiprobables sur $\{-1,1\}$, indépendants de `X`.

**b)** Dans une ligne, notons $(X_j,S_j)$ le couple de tirages d’indice de colonne $j$. La première colonne de chacune des matrices `Z1` et `Z2` contient $S_1X_1$. La seconde contient $X_1-S_1-1$ pour `Z1`, et $X_2-S_2-1$ pour `Z2` (ici les indices désignent les colonnes). D’après Q2, **chaque coefficient a la loi de $Y_2$**.

**c)** Dans `Z1`, l’égalité des deux coefficients d’une ligne s’écrit $SX=X-S-1$ pour un même couple de tirages. Si $S=1$, elle est impossible. Si $S=-1$, elle équivaut à $X=0$. Sa probabilité est donc $(1/2)(1/4)=1/8$.

Dans `Z2`, les deux coefficients d’une ligne sont indépendants et ont même loi que $Y_2$. La probabilité d’égalité vaut
$$\begin{aligned}
\sum_y P(Y_2=y)^2
&=2\left(\frac18\right)^2+3\left(\frac14\right)^2\\
&=\frac7{32}.
\end{aligned}$$
Les instructions calculent les moyennes des indicatrices d’égalité sur des lignes indépendantes de même loi. D’après la loi faible des grands nombres, **`p1` est proche de $1/8=0{,}125$ et `p2` de $7/32=0{,}21875$** pour $n$ grand, au sens de la convergence en probabilité.

### Q4
#### Solution

**a)** Le support de $X_n$ est fini ; $M_{X_n}$ est définie sur $\mathbb R$. Par la formule du binôme,
$$\begin{aligned}
M_{X_n}(t)&=2^{-n}\sum_{k=0}^n\binom nk e^{kt}\\
&=2^{-n}(1+e^t)^n.
\end{aligned}$$

**b)** En conditionnant par le signe et en utilisant l’indépendance,
$$\begin{aligned}
M_{Y_n}(t)&=\frac{M_{X_n}(t)+M_{X_n}(-t)}{2}\\
&=\frac{(1+e^t)^n+(1+e^{-t})^n}{2^{n+1}}.
\end{aligned}$$

**c)** L’identité fournie donne
$$M_{Y_n}(t)=M_{X_n}(t)\frac{1+e^{-nt}}2.$$
Prenons $H_n=n(S+1)/2$. Cette variable est indépendante de $X_n$ et vaut **$0$ ou $n$ avec probabilités $1/2$ et $1/2$**. Le second facteur est $M_{-H_n}(t)$. Par indépendance, le produit est $M_{X_n-H_n}(t)$. Les deux variables à comparer sont entières à valeurs dans $\{-n,\ldots,n\}$ ; Q1 c) donne
$$\boxed{Y_n\ \overset{\mathcal L}{=}\ X_n-H_n}.$$

## Partie II. Propriétés générales des fonctions génératrices des cumulants et quelques exemples

### Q5
#### Solution

**a)** $M_X(0)=E(1)=1$, donc **$K_X(0)=0$**.

**b)** Pour $at\in\mathcal D_X$, l’égalité $e^{tY}=e^{bt}e^{atX}$ donne $M_Y(t)=e^{bt}M_X(at)$. Les deux membres sont strictement positifs, donc
$$\boxed{K_Y(t)=bt+K_X(at)}.$$

**c)** L’égalité en loi de $X$ et $-X$ rend $\mathcal D_X$ symétrique et $K_X$ paire. Pour tout cumulant défini d’ordre $p$, la dérivation en zéro de $K_X(t)=K_X(-t)$ donne $Q_p(X)=(-1)^pQ_p(X)$. **Tous les cumulants d’ordre impair qui existent sont nuls.**

### Q6
#### Solution

**a)** Pour $t\in\mathcal D_X\cap\mathcal D_Y$, les variables $e^{tX}$ et $e^{tY}$ sont indépendantes et intégrables. L’espérance de leur produit vaut $M_X(t)M_Y(t)$. En prenant le logarithme,
$$\boxed{K_{X+Y}(t)=K_X(t)+K_Y(t)}.$$

**b)** Si $K_X$ et $K_Y$ sont de classe $C^p$ au voisinage de $0$, leur somme l’est également. En dérivant $p$ fois en $0$,
$$\boxed{Q_p(X+Y)=Q_p(X)+Q_p(Y)}.$$

### Q7
#### Solution

**a)** Pour tout réel $t$, la fonction $u\mapsto e^{tu}$ est continue sur $[0,1]$. Par transfert,
$$M_U(t)=\int_0^1e^{tu}\,du.$$
Cette intégrale vaut **$(e^t-1)/t$ si $t\ne0$, et $1$ si $t=0$**.

**b)** Par dérivation du quotient, pour $t\ne0$,
$$\boxed{M_U'(t)=\frac{(t-1)e^t+1}{t^2}}.$$

**c)** Le développement $e^t=1+t+t^2/2+o(t^2)$ donne
$$\frac{M_U(t)-1}{t}=\frac{e^t-1-t}{t^2}\longrightarrow\frac12.$$

**d)** Il en résulte que $M_U'(0)=1/2$. En outre, $(t-1)e^t+1=t^2/2+o(t^2)$, donc $M_U'(t)\to1/2$ en zéro. Ailleurs la dérivée est continue d’après b). Ainsi **$M_U$ est de classe $C^1$ sur $\mathbb R$**.

### Q8
#### Solution

**a)** Posons $h=\beta-\alpha$. La variable $\alpha+hU$ suit la loi uniforme sur $[\alpha,\beta]$. D’après Q5 b), pour tout réel $t$,
$$\boxed{K_X(t)=\alpha t+\ln M_U(ht)}.$$

**b)** $M_U$ est strictement positive et de classe $C^1$ sur $\mathbb R$, donc **$K_X$ est de classe $C^1$ sur $\mathbb R$**. En zéro,
$$\begin{aligned}
K_X'(0)&=\alpha+h\frac{M_U'(0)}{M_U(0)}\\
&=\alpha+\frac h2.
\end{aligned}$$
Comme $E(U)=1/2$, on obtient **$Q_1(X)=(\alpha+\beta)/2=E(X)$**.

### Q9
#### Solution

**a)** Pour tout réel $t$, la série exponentielle converge et donne
$$\begin{aligned}
M_T(t)&=e^{-\lambda}\sum_{k=0}^{\infty}\frac{(\lambda e^t)^k}{k!}\\
&=\exp\bigl(\lambda(e^t-1)\bigr).
\end{aligned}$$
Par conséquent, **$K_T(t)=\lambda(e^t-1)$** sur $\mathbb R$.

**b)** Toute dérivée d’ordre $p\ge1$ de $K_T$ vaut $\lambda e^t$, donc
$$\boxed{Q_p(T)=\lambda\qquad(p\ge1)}.$$

### Q10
#### Solution

**a)** Pour tout $t\in\mathbb R$, on a
$$tx-\frac{x^2}{2}=\frac{t^2}{2}-\frac{(x-t)^2}{2}.$$
La translation $u=x-t$ ramène l’intégrale demandée à $e^{t^2/2}$ fois l’intégrale gaussienne, qui converge et vaut $\sqrt{2\pi}$. **L’intégrale converge pour tout $t$.**

**b)** La densité normale centrée réduite introduit le facteur $1/\sqrt{2\pi}$. Ainsi, sur $\mathbb R$,
$$\boxed{M_Z(t)=e^{t^2/2}}.$$

**c)** Pour $X$ de loi $\mathcal N(\mu,\sigma^2)$, on utilise l’égalité en loi avec $\mu+\sigma Z$. La question 5 donne
$$K_X(t)=\mu t+\frac{\sigma^2t^2}{2}.$$
Par dérivation en zéro, **$Q_1(X)=\mu$, $Q_2(X)=\sigma^2$ et $Q_p(X)=0$ pour $p\ge3$**.

### Q11
#### Solution

**a)** Soient $A_1,A_2,\ldots$ indépendantes de loi de Poisson de paramètre $1$. Par stabilité de la loi de Poisson pour la somme indépendante, $\sum_{i=1}^n A_i$ a la loi de $T_n$. Les $A_i$ ont pour espérance et variance $1$. Le théorème central limite appliqué à leur somme centrée réduite donne donc
$$\boxed{W_n\xrightarrow{\mathcal L}W,\qquad W\sim\mathcal N(0,1)}.$$

**b)** D’après Q5 b) et Q9, pour tout $t\in\mathbb R$,
$$\begin{aligned}
K_{W_n}(t)&=-t\sqrt n+n(e^{t/\sqrt n}-1)\\
&=n\left(e^{t/\sqrt n}-1-\frac{t}{\sqrt n}\right).
\end{aligned}$$

**c)** À $t$ fixé, $e^{t/\sqrt n}=1+t/\sqrt n+t^2/(2n)+o(1/n)$. Par conséquent,
$$\boxed{\lim_{n\to\infty}K_{W_n}(t)=\frac{t^2}{2}=K_W(t)}.$$

## Partie III. Cumulant d’ordre 4

On suppose $M_X$ de classe $C^4$ sur un intervalle ouvert $I$ contenant $0$. On utilise l’identité admise entre ses dérivées en zéro et les moments, jusqu’à l’ordre quatre.

### Q12
#### Solution

Comme $M_X>0$, son logarithme est de classe $C^4$ sur $I$. Les deux premières dérivées sont
$$\begin{aligned}
K_X'&=\frac{M_X'}{M_X},\\
K_X''&=\frac{M_X''}{M_X}-\left(\frac{M_X'}{M_X}\right)^2.
\end{aligned}$$
Avec $M_X(0)=1$, les valeurs en zéro sont respectivement $E(X)$ et $E(X^2)-E(X)^2$. D’où **$Q_1(X)=E(X)$ et $Q_2(X)=V(X)$**.

### Q13
#### Solution

**a)** Posons $m=E(X)$, $A=X_1-m$ et $B=X_2-m$. Ces variables sont indépendantes, centrées, et ont un moment d’ordre quatre fini. Comme $S=A-B$ et $|A-B|^4\le8(|A|^4+|B|^4)$, $S$ possède un moment d’ordre quatre.

Dans le développement de $(A-B)^4$, les termes en $A^3B$ et $AB^3$ ont une espérance nulle par indépendance et centrage. De plus, $E(A^2B^2)=V(X)^2$. Il vient
$$\boxed{E(S^4)=2\mu_4(X)+6V(X)^2}.$$

**b)** Il faut travailler sur **$J=I\cap(-I)$**, voisinage ouvert de zéro, ou choisir $I$ symétrique dès le départ. Par indépendance, pour $t\in J$,
$$M_S(t)=M_X(t)M_X(-t).$$
Le produit est de classe $C^4$ et strictement positif sur $J$, donc $K_S$ y est aussi de classe $C^4$. Sur un $I$ arbitraire, la régularité annoncée sur *tout* $I$ n’est pas garantie : pour $X$ exponentielle de paramètre $1$, on peut prendre $I=]-\infty,1[$, alors que $M_X(-t)$ diverge pour $t\le-1$.

En dérivant trois fois $M_S'=K_S'M_S$, on obtient, sur $J$,
$$M_S^{(4)}=K_S^{(4)}M_S+3K_S^{(3)}M_S'+3K_S''M_S''+K_S'M_S^{(3)}.$$

**c)** Comme $E(S)=0$, on a $M_S'(0)=K_S'(0)=0$. De plus, $M_S(0)=1$ et $M_S''(0)=K_S''(0)=V(S)$. L’identité précédente, évaluée en zéro, donne
$$\boxed{E(S^4)=Q_4(S)+3V(S)^2}.$$

### Q14
#### Solution

Au voisinage de zéro, $K_S(t)=K_X(t)+K_X(-t)$. La dérivée d’ordre quatre en zéro vaut donc $2Q_4(X)$. Par indépendance, $V(S)=2V(X)$. Les deux expressions de $E(S^4)$ établies en Q13 donnent
$$2\mu_4(X)+6V(X)^2=2Q_4(X)+12V(X)^2.$$
Après simplification,
$$\boxed{Q_4(X)=\mu_4(X)-3V(X)^2}.$$

## Bilan

Pour une matrice de rang un $M=CL$, le scalaire $LC$ commande la diagonalisation, tandis que deux changements de base indépendants ramènent toujours $M$ à $E_{1,1}$. En probabilités, le logarithme transforme le produit des fonctions génératrices de variables indépendantes en somme. Cette additivité, appliquée à $X_1-X_2$, permet de distinguer le quatrième cumulant du quatrième moment centré.

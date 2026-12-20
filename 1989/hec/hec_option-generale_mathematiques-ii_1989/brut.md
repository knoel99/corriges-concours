# HEC Option générale — Mathématiques II 1989 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/9568df909cfc027f1be1b5f95734d9c3de3d0d9d#diff-ce344c658b4f8c194df812cf2d94e8050de8e493806cbc330eec566421b4e3f6) |

## Présentation du sujet

Cette épreuve de quatre heures étudie une promenade aléatoire sur quatre cases. Les parties I et II établissent deux outils : la résolution d'un système linéaire avec somme prescrite et la convergence d'une suite définie par des moyennes successives. La partie III en déduit les probabilités de position et les nombres moyens de visites. La partie IV détermine les lois de deux temps de premier passage.

## Partie I — Système linéaire

### Q1
#### Solution

**I.1.** Notons $X=(x_1,x_2,x_3,x_4)^\top$ et $Y=(y_1,y_2,y_3,y_4)^\top$. Le système du sujet s'écrit $(-B)X=Y$, où $B$ est la matrice ci-dessous ; en multipliant ses deux membres par $-1$, on obtient la forme normalisée $BX=Z$, avec $Z=-Y$ :

$$
B=\begin{pmatrix}
3/4&-1&0&0\\
-1/4&1&-1&0\\
-1/4&0&1&-1\\
-1/4&0&0&1
\end{pmatrix}.
$$

Les colonnes de $B$ ont une somme nulle. La somme des quatre équations impose donc $\sum_{i=1}^4 y_i=0$. Réciproquement, si cette somme est nulle, on peut choisir $x_1$ librement : les lignes 4, 3 et 2 déterminent successivement $x_4,x_3,x_2$. La première équation est alors satisfaite puisque son premier membre, comme son second membre, est l'opposé de la somme des trois autres.

La condition nécessaire et suffisante est

$$\boxed{y_1+y_2+y_3+y_4=0.}$$

### Q2
#### Solution

**I.2.** Posons $t=x_1/4$. En remontant les trois dernières lignes de $BX=Z$, on obtient

$$
\begin{aligned}
x_4&=t+z_4,\\
x_3&=2t+z_3+z_4,\\
x_2&=3t+z_2+z_3+z_4.
\end{aligned}
$$

La somme prescrite s'écrit $10t+z_2+2z_3+3z_4=a$. Elle détermine $t$ de manière unique. Pour le système du sujet, $(-B)X=Y$, on a $z_j=-y_j$ : la somme prescrite donne $t=(a+y_2+2y_3+3y_4)/10$, et la solution unique est

$$\boxed{(x_1,x_2,x_3,x_4)=(4t,\ 3t-y_2-y_3-y_4,\ 2t-y_3-y_4,\ t-y_4).}$$

Variante $BX=Y$, dont le second membre est $+Y$ (ce n'est pas le système du sujet) : on remplace $y$ par $-y$, soit $t=(a-y_2-2y_3-3y_4)/10$ et $(x_1,x_2,x_3,x_4)=(4t,\ 3t+y_2+y_3+y_4,\ 2t+y_3+y_4,\ t+y_4)$.

## Partie II — Suite définie par une moyenne

La relation étudiée est

$$p_{n+4}=\frac{p_n+p_{n+1}+p_{n+2}+p_{n+3}}4.$$

On note $m_n$ et $M_n$ le minimum et le maximum de ces quatre termes d'indices $n$ à $n+3$.

### Q3
#### Solution

**II.1.a)** Les termes $p_{n+1},p_{n+2},p_{n+3}$ appartiennent à $[m_n,M_n]$. Il en est de même de $p_{n+4}$, moyenne de quatre nombres de cet intervalle. Le minimum des termes d'indices $n+1$ à $n+4$ est donc au moins $m_n$, et leur maximum au plus $M_n$. Ainsi

$$\boxed{m_{n+1}\ge m_n,\qquad M_{n+1}\le M_n.}$$

### Q4
#### Solution

**II.1.b)** Par définition des extrema, $m_n\le p_n\le M_n$. Les monotonies précédentes donnent l'encadrement demandé :

$$\boxed{m_0\le m_n\le p_n\le M_n\le M_0.}$$

### Q5
#### Solution

**II.1.c)** La suite $(m_n)$ est croissante et majorée par $M_0$ ; la suite $(M_n)$ est décroissante et minorée par $m_0$. Elles convergent donc vers des limites réelles respectives $m$ et $M$. L'inégalité $m_n\le M_n$ passe à la limite :

$$\boxed{m\le M.}$$

### Q6
#### Solution

**II.2.a)** Dans la moyenne qui définit $p_{n+4}$, un des quatre termes vaut $m_n$ et les trois autres sont au plus égaux à $M_n$. Comme $m_n\le m$, il vient

$$
p_{n+4}\le \frac34 M_n+\frac14 m_n\le \frac34 M_n+\frac14 m.
$$

Pour $j\in\{0,1,2,3\}$, on applique la dernière majoration à l'indice $n+j$. Comme $M_{n+j}\le M_n$, chacun des $p_{n+4+j}$ est au plus égal à $(3M_n+m)/4$. Leur maximum vérifie donc

$$\boxed{M_{n+4}\le \frac34 M_n+\frac14 m.}$$

### Q7
#### Solution

**II.2.b)** Les suites $(M_n)$ et $(M_{n+4})$ ont la même limite $M$. La majoration précédente donne $M\le (3M+m)/4$, soit $M\le m$. D'après II.1.c,

$$\boxed{M=m.}$$

### Q8
#### Solution

**II.2.c)** Puisque $m_n\le p_n\le M_n$ et que les deux bornes ont la même limite, le théorème d'encadrement donne

$$\boxed{\lim_{n\to\infty}p_n=m=M.}$$

### Q9
#### Solution

**II.3.a)** Les quatre termes initiaux sont $1$, $1/4$, $1/4+1/16=5/16$ et $1/4+1/8+1/64=25/64$. Voici un algorithme en français :

```text
Lire un entier naturel N.
Former la liste L = [1 ; 1/4 ; 5/16 ; 25/64], indexée à partir de 0.
Pour k allant de 4 à N inclus :
    Ajouter à la fin de L la valeur (L[k-4] + L[k-3] + L[k-2] + L[k-1])/4.
Fin pour.
Pour k allant de 0 à N inclus :
    Afficher k et L[k].
Fin pour.
```

Pour $N<4$, la première boucle est vide. À chaque ajout, les quatre termes nécessaires sont déjà calculés.

### Q10
#### Solution

**II.3.b)** L'application de la récurrence donne les valeurs suivantes (décimales arrondies à dix chiffres après la virgule si nécessaire).

| $n$ | $p_n$ exact | Valeur décimale |
|---:|---:|---:|
| 0 | $1$ | $1$ |
| 1 | $1/4$ | $0{,}25$ |
| 2 | $5/16$ | $0{,}3125$ |
| 3 | $25/64$ | $0{,}390625$ |
| 4 | $125/256$ | $0{,}48828125$ |
| 5 | $369/1024$ | $0{,}3603515625$ |
| 6 | $1589/4096$ | $0{,}3879394531$ |
| 7 | $6665/16384$ | $0{,}4067993164$ |
| 8 | $26925/65536$ | $0{,}4108428955$ |
| 9 | $102625/262144$ | $0{,}3914833069$ |
| 10 | $418661/1048576$ | $0{,}3992662430$ |

Notons $\ell$ la limite. La dernière fenêtre complète, d'indices 7 à 10, a pour minimum $p_9$ et pour maximum $p_8$. Comme $m_7\le\ell\le M_7$, on obtient

$$\boxed{\frac{102625}{262144}\le\ell\le\frac{26925}{65536}.}$$

En particulier, $0{,}39148<\ell<0{,}41085$.

## Partie III — Positions et nombres de visites

### Q11
#### Solution

**III.1.a)** On prend pour $Q_n$ le vecteur colonne de composantes $q(n,i)$, rangées de $i=1$ à $i=4$. Le jeton part de $C_1$, donc $Q_0=(1,0,0,0)^\top$. La première colonne de la matrice de transition correspond au choix uniforme depuis $C_1$. Pour $j\ge2$, la colonne $j$ a son unique $1$ à la ligne $j-1$, puisque le déplacement de $C_j$ vers $C_{j-1}$ est certain. La formule des probabilités totales donne $Q_{n+1}=AQ_n$, avec

$$
A=\begin{pmatrix}
1/4&1&0&0\\
1/4&0&1&0\\
1/4&0&0&1\\
1/4&0&0&0
\end{pmatrix}.
$$

### Q12
#### Solution

**III.1.b)** Notons $u_n=q(n,1)$. Pour $1\le i\le3$, la ligne $i$ de l'équation de transition donne $q(k+1,i)=u_k/4+q(k,i+1)$. En partant de la dernière ligne et en substituant successivement, on obtient

$$
\begin{aligned}
q(n+1,4)&=\frac14 u_n,\\
q(n+2,3)&=\frac14(u_n+u_{n+1}),\\
q(n+3,2)&=\frac14(u_n+u_{n+1}+u_{n+2}),\\
u_{n+4}&=\frac14(u_n+u_{n+1}+u_{n+2}+u_{n+3}).
\end{aligned}
$$

**III.1.c)** Les quatre premières valeurs se calculent par $A$ : $Q_1=(1/4,1/4,1/4,1/4)^\top$, $Q_2=(5/16,5/16,5/16,1/16)^\top$, $Q_3=(25/64,25/64,9/64,5/64)^\top$, donc $q(0,1)=1$, $q(1,1)=1/4$, $q(2,1)=5/16$ et $q(3,1)=25/64$. Ce sont les $p_0,\dots,p_3$ de la partie II. La suite $(u_n)$ vérifie la récurrence de la partie II et ces mêmes conditions initiales : par récurrence forte, $u_n=p_n$ pour tout $n$. Elle converge donc, vers $L=\lim p_n$, encadrée comme en II.3.b. Les limites des quatre composantes de $Q_n$ sont alors respectivement $L,3L/4,L/2,L/4$ : les quatre suites convergent.

**III.1.d)** La somme des quatre composantes vaut $1$ à tout instant, le jeton étant toujours sur une case. À la limite, $5L/2=1$, d'où

$$\boxed{\lim_{n\to\infty}Q_n=\frac1{10}(4,3,2,1)^\top.}$$

### Q13
#### Solution

**III.2.a)** À chaque instant $k$, une seule des quatre indicatrices $Z(k,i)$ vaut $1$. En sommant sur les instants de $0$ à $n$ inclus, on a, pour toute trajectoire,

$$\boxed{\sum_{i=1}^4Y(n,i)=n+1.}$$

### Q14
#### Solution

**III.2.b)** L'espérance d'une indicatrice est la probabilité de l'événement indiqué, donc $\mathbb E[Z(k,i)]=q(k,i)$. Par linéarité,

$$\mathbb E[Y(n,i)]=\sum_{k=0}^n q(k,i).$$

En notant $E_n$ le vecteur colonne de ces quatre espérances, il vient

$$\boxed{E_n=\sum_{k=0}^n Q_k.}$$

### Q15
#### Solution

**III.2.c)** Puisque $AQ_k=Q_{k+1}$, la différence entre $E_n$ et $AE_n$ est télescopique :

$$
\begin{aligned}
(I_4-A)E_n&=\sum_{k=0}^n(Q_k-Q_{k+1})\\
&=Q_0-Q_{n+1}.
\end{aligned}
$$

De façon équivalente, $(A-I_4)E_n=Q_{n+1}-Q_0$. Par espérance dans III.2.a,

$$\sum_{i=1}^4\mathbb E[Y(n,i)]=n+1.$$

Or $I_4-A=B$ est la matrice normalisée de la partie I. Posons $s_j=q(n+1,j)$ pour $j=2,3,4$. Les trois dernières composantes de $Q_0-Q_{n+1}$ sont $-s_2,-s_3,-s_4$. En appliquant la formule générale de I.2 (forme $BX=Z$, avec $z=Q_0-Q_{n+1}$) et $a=n+1$, en notant

$$t_n=\frac{n+1+s_2+2s_3+3s_4}{10},$$

on obtient les **quatre espérances exactes** :

$$
\begin{aligned}
\mathbb E[Y(n,1)]&=4t_n,\\
\mathbb E[Y(n,2)]&=3t_n-s_2-s_3-s_4,\\
\mathbb E[Y(n,3)]&=2t_n-s_3-s_4,\\
\mathbb E[Y(n,4)]&=t_n-s_4.
\end{aligned}
$$

### Q16
#### Solution

**III.2.d)** D'après III.1, $s_2+2s_3+3s_4$ tend vers $3/10+2/5+3/10=1$. Ainsi $t_n=(n+2)/10+o(1)$. La substitution dans les quatre expressions donne $\mathbb E[Y(n,i)]=f_i n+g_i+\varepsilon_i(n)$, avec

$$\boxed{(f_1,f_2,f_3,f_4)=\frac1{10}(4,3,2,1),}$$

$$\boxed{(g_1,g_2,g_3,g_4)=\frac1{10}(8,0,1,1).}$$

Les restes $\varepsilon_i(n)$ tendent vers zéro car ils sont des combinaisons linéaires des différences entre les $s_j$ et leurs limites.

## Partie IV — Temps de premier passage

### Q17
#### Solution

**IV.1.a)** Pour atteindre $C_2$ pour la première fois, le jeton demeure d'abord sur $C_1$, puis en sort, à un instant $k\ge1$, vers $C_j$ avec $j\in\{2,3,4\}$. Pour chaque $j$ fixé, cette sortie à l'instant $k$ a pour probabilité $4^{-k}$ : le jeton reste $k-1$ fois sur $C_1$ (probabilité $4^{-(k-1)}$), puis choisit $C_j$ (probabilité $1/4$). Le jeton atteint alors $C_2$ à l'instant $k+j-2$.

Pour $n=1$, seule une sortie directe vers $C_2$ est possible. Pour $n=2$, on ajoute à la sortie vers $C_2$ à l'instant 2 la sortie vers $C_3$ à l'instant 1. Pour $n\ge3$, les trois cases de sortie sont possibles. En sommant ces probabilités disjointes :

$$
\mathbb P(U=n)=
\begin{cases}
1/4 & n=1,\\
5/16 & n=2,\\
21/4^n & n\ge3.
\end{cases}
$$

En effet, le dernier numérateur est $1+4+16$.

### Q18
#### Solution

**IV.1.b)** Par sommation géométrique,

$$
\begin{aligned}
\sum_{n=1}^\infty\mathbb P(U=n)
&=\frac14+\frac5{16}+21\,\frac{4^{-3}}{1-1/4}\\
&=\frac9{16}+\frac7{16}\\
&=1.
\end{aligned}
$$

**Le premier passage sur $C_2$ a lieu presque sûrement.**

### Q19
#### Solution

**IV.1.c)** Regroupons les trajectoires selon l'instant de sortie $k$ de $C_1$. Les trois contributions à l'espérance sont celles de $k,k+1,k+2$, chacune de poids $4^{-k}$. Ainsi

$$
\begin{aligned}
\mathbb E[U]
&=\sum_{k=1}^\infty (3k+3)4^{-k}\\
&=3\frac{1/4}{(1-1/4)^2}+3\frac{1/4}{1-1/4}.
\end{aligned}
$$

Il vient $\boxed{\mathbb E[U]=7/3}$.

### Q20
#### Solution

**IV.2.a)** La case visée par $V$ est $C_3$. Posons $a_n=r(n,1)$. On a $a_0=1$ et $a_1=1/4$. Pour être en $C_1$ à l'instant $n\ge2$ sans avoir visité $C_3$, le jeton peut rester sur $C_1$ au dernier pas, ou arriver de $C_2$. Dans ce dernier cas, il est nécessairement venu de $C_1$ à l'avant-dernier pas, puisque $C_3$ est exclue. Ainsi

$$\boxed{a_n=\frac14(a_{n-1}+a_{n-2})\qquad(n\ge2).}$$

L'équation caractéristique $4x^2-x-1=0$ a pour racines

$$\lambda_\pm=\frac{1\pm\sqrt{17}}8.$$

Au rang 0, le quotient ci-dessous vaut $1$ ; au rang 1, il vaut $\lambda_++\lambda_-=1/4$. La suite ci-dessous a donc les valeurs initiales $1,1/4$ et satisfait la récurrence :

$$\boxed{r(n,1)=\frac{\lambda_+^{\,n+1}-\lambda_-^{\,n+1}}{\lambda_+-\lambda_-}.}$$

### Q21
#### Solution

**IV.2.b)** À l'instant 0, $r(0,2)=r(0,4)=0$. Pour $n\ge1$, une arrivée en $C_2$ sans passage par $C_3$, comme une arrivée en $C_4$, ne peut se faire que par un choix depuis $C_1$. Pour chacune des deux destinations, ce choix a pour probabilité $1/4$. Ainsi $r(n,2)=r(n,4)=a_{n-1}/4$. Comme $\lambda_+-\lambda_-=\sqrt{17}/4$, on obtient, y compris pour $n=0$,

$$\boxed{r(n,2)=r(n,4)=\frac{\lambda_+^{\,n}-\lambda_-^{\,n}}{\sqrt{17}}.}$$

### Q22
#### Solution

**IV.2.c)** Pour un premier passage en $C_3$ à l'instant $n$, il faut avoir évité $C_3$ jusqu'à $n-1$, puis venir de $C_1$ par un choix de probabilité $1/4$, ou venir de $C_4$ par le déplacement certain. D'où

$$\mathbb P(V=n)=\tfrac14 a_{n-1}+r(n-1,4).$$

Pour $n=1$, cette probabilité vaut $1/4=a_1$. Pour $n\ge2$, elle vaut $(a_{n-1}+a_{n-2})/4=a_n$. Par conséquent

$$\boxed{\mathbb P(V=n)=\frac{\lambda_+^{\,n+1}-\lambda_-^{\,n+1}}{\lambda_+-\lambda_-}\qquad(n\ge1).}$$

Les deux racines sont de module strictement inférieur à $1$, donc $S=\sum_{n=0}^\infty a_n$ converge. En sommant la récurrence à partir de $n=2$, on trouve

$$S-1-\tfrac14=\tfrac14(S-1+S),$$

d'où $S=2$. La loi de $V$ a bien pour masse totale $S-a_0=1$. Pour $n\ge1$, l'événement $\{V>n\}$ se partage entre les trois positions encore possibles, d'où $\mathbb P(V>n)=a_n+a_{n-1}/2$. Comme $\mathbb P(V>0)=1=a_0$, la formule de l'espérance par les probabilités de queue donne

$$\boxed{\mathbb E[V]=S+\tfrac12 S=3.}$$

## Bilan

Les probabilités d'occupation tendent vers $(4,3,2,1)/10$. Ce vecteur donne également les coefficients de croissance des nombres moyens de visites ; les constantes correctives tiennent compte du départ en $C_1$ et du comptage dès l'instant 0. Les temps moyens de première visite sont de $7/3$ pas pour $C_2$ et de $3$ pas pour $C_3$.

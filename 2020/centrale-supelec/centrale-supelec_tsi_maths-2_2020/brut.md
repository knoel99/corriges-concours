# Centrale-Supélec TSI — Maths 2 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L’épreuve dure 4 heures, calculatrice autorisée. Elle comporte deux problèmes indépendants. Le premier (Q1 à Q12) établit la décomposition $QR$ et l’applique à la trigonalisation. Le second (Q13 à Q44) construit une formule de quadrature par interpolation, majore son erreur et compare deux choix de nœuds sur $[-1,1]$.

## Partie I — Décompositions de matrices

### I.A – Un exemple introductif

### Q1
#### Solution

En développant suivant la première ligne de $P$, on obtient
$$
\begin{aligned}
\det P&=1\cdot 3+3(2-2)+4\cdot 6\\
&=27.
\end{aligned}
$$
Le déterminant est non nul : **$P$ est inversible et ses trois colonnes forment une base $\mathcal B_1$ de $\mathbb R^3$.**

### Q2
#### Solution

Comme $\|c_1\|=3$, on prend $u_1=c_1/3$. Le produit scalaire $\langle u_1\mid c_2\rangle$ vaut $-3$. Le deuxième vecteur orthogonalisé est donc
$$
\begin{aligned}
v_2&=c_2+3u_1\\
&=(-2,2,1).
\end{aligned}
$$
Sa norme vaut $3$, d’où $u_2=v_2/3$.

Pour la troisième colonne, $\langle u_1\mid c_3\rangle=0$ et $\langle u_2\mid c_3\rangle=-3$. Ainsi $v_3=c_3+3u_2$ a pour coordonnées $(2,1,2)$ et pour norme $3$. La **base orthonormée** obtenue est donnée par
$$
\begin{aligned}
u_1&=\tfrac13(1,2,-2),\\
u_2&=\tfrac13(-2,2,1),\\
u_3&=\tfrac13(2,1,2).
\end{aligned}
$$

### Q3
#### Solution

Les colonnes de $Q$ sont les coordonnées des $u_i$ dans la base canonique :
$$
Q=\frac13\begin{pmatrix}1&-2&2\\2&2&1\\-2&1&2\end{pmatrix}.
$$
L’entrée $(i,j)$ de $Q^\top Q$ vaut $\langle u_i\mid u_j\rangle=\delta_{i,j}$. Comme $Q$ est carrée, on en déduit
$$\boxed{Q^{-1}=Q^\top}$$

### Q4
#### Solution

Les colonnes de $R$ sont les coordonnées des $c_j$ dans $\mathcal B_2$. La construction de Q2 donne
$$
\begin{aligned}
c_1&=3u_1,\\
c_2&=-3u_1+3u_2,\\
c_3&=-3u_2+3u_3.
\end{aligned}
$$
La **matrice de passage demandée** est donc
$$
R=\begin{pmatrix}3&-3&0\\0&3&-3\\0&0&3\end{pmatrix}.
$$

### Q5
#### Solution

Multiplier la $j$-ième colonne de $R$ par $Q$ exprime $c_j$ dans la base canonique. On retrouve ainsi, colonne par colonne, la matrice $P$ :
$$\boxed{P=QR}$$

### I.B – Cas général : décomposition $QR$

### Q6
#### Solution

Les colonnes $p_1,\ldots,p_n$ de $P$ forment une base. On leur applique Gram-Schmidt dans cet ordre en posant
$$
\begin{aligned}
v_j&=p_j-\sum_{i=1}^{j-1}\langle u_i\mid p_j\rangle u_i,\\
u_j&=\frac{v_j}{\|v_j\|}.
\end{aligned}
$$
En effet, les $u_i$ déjà construits engendrent le même espace que les $p_i$ précédents ; l’indépendance des colonnes assure donc $v_j\ne 0$ à chaque étape. Les $u_j$ forment une base orthonormée, si bien que la matrice $Q$ de colonnes $u_j$ est orthogonale.

L’expression
$$
p_j=\sum_{i=1}^{j-1}\langle u_i\mid p_j\rangle u_i+\|v_j\|u_j
$$
donne la $j$-ième colonne de la matrice $R$ des coordonnées des $p_j$ dans cette base. Elle est nulle au-dessous de la ligne $j$ et son coefficient diagonal vaut $\|v_j\|>0$. Ainsi **$R$ est triangulaire supérieure à diagonale strictement positive et $P=QR$.**

### Q7
#### Solution

En multipliant à gauche par $Q^\top$, on obtient le système équivalent $Rx=y$, où $y=Q^\top b$. Les coefficients diagonaux de $R$ étant non nuls, on résout **par remontée**, pour $i$ allant de $n$ à $1$ :
$$\boxed{x_i=\frac{y_i-\sum_{j=i+1}^n r_{ij}x_j}{r_{ii}}}$$
Il n’est pas nécessaire de calculer $P^{-1}$.

### Q8
#### Solution

Notons $e_1,\ldots,e_n$ les vecteurs de la base canonique. Par triangularité, la première colonne est $m_{11}e_1$. Elle est unitaire et $m_{11}>0$, donc elle vaut $e_1$.

Si les $j-1$ premières colonnes sont $e_1,\ldots,e_{j-1}$, l’orthogonalité de la colonne $j$ à ces vecteurs annule ses $j-1$ premières composantes. Ses composantes d’indice supérieur à $j$ sont nulles par triangularité. Il reste $m_{jj}e_j$, qui, par norme et positivité, vaut $e_j$. La récurrence donne
$$\boxed{M=I_n}$$

### Q9
#### Solution

Les deux matrices triangulaires sont inversibles. De l’égalité des produits on tire
$$
Q_2^\top Q_1=R_2R_1^{-1}.
$$
Le membre de gauche est orthogonal. Celui de droite est triangulaire supérieur ; son $i$-ième coefficient diagonal est le quotient des $i$-ièmes coefficients diagonaux de $R_2$ et $R_1$, donc est strictement positif. D’après Q8, la matrice commune est $I_n$. Par conséquent **$Q_1=Q_2$ et $R_1=R_2$.**

### I.C – Décomposition d’une matrice dont le polynôme caractéristique est scindé sur $\mathbb R$

### Q10
#### Solution

Puisque $\chi_A$ est scindé sur $\mathbb R$, $A$ est trigonalisable sur $\mathbb R$. Il existe donc $S$ inversible et $U$ triangulaire supérieure telles que $A=SUS^{-1}$. Décomposons **$S$** sous la forme $S=QR$ de Q6. Il vient
$$
A=Q(RUR^{-1})Q^\top.
$$
La matrice $T=RUR^{-1}$ est triangulaire supérieure, par les propriétés du produit et de l’inverse des matrices triangulaires. On a bien **$A=QTQ^\top$ avec $Q$ orthogonale.**

### Q11
#### Solution

Prenons $Q=I_3$ et
$$
A=T=\begin{pmatrix}1&1&0\\0&2&0\\0&0&3\end{pmatrix}.
$$
La matrice $A$ a trois valeurs propres réelles distinctes, $1,2,3$, donc elle est diagonalisable. **$A=QTQ^\top$** et $T$ est triangulaire supérieure à diagonale strictement positive, sans être diagonale.

### Q12
#### Solution

Prenons $T=\operatorname{diag}(3,1,2)$ et
$$
Q=\frac1{\sqrt2}\begin{pmatrix}1&1&0\\1&-1&0\\0&0&\sqrt2\end{pmatrix}.
$$
Les colonnes de $Q$ sont orthonormées. Le produit donne
$$
QTQ^\top=\begin{pmatrix}2&1&0\\1&2&0\\0&0&2\end{pmatrix}.
$$
En prenant pour $A$ cette dernière matrice, **$Q^{-1}AQ=T$ est diagonale à éléments diagonaux strictement positifs**, ce qui établit aussi la diagonalisabilité de $A$.

## Partie II — Calcul approché d’intégrales par quadrature

On note $I(f)=\int_{-1}^1 f(x)\,dx$ et $\Sigma_r(f)=\sum_{k=0}^n\omega_k f(r_k)$. Les nœuds $r_0,\ldots,r_n$ sont distincts. Le polynôme nodal est $Q_r(X)=\prod_{k=0}^n(X-r_k)$.

### II.A – Méthode de quadrature

**II.A.1) Détermination des poids $(\omega_i)$**

### Q13
#### Solution

Dans $A_i(X)=\prod_{k\ne i}(X-r_k)/(r_i-r_k)$, les dénominateurs sont non nuls. En $r_i$, tous les facteurs valent $1$ ; en $r_j$ pour $j\ne i$, le facteur d’indice $j$ est nul. Cela inclut le cas du produit vide, égal à $1$. Ainsi
$$\boxed{A_i(r_j)=\delta_{i,j}}$$

### Q14
#### Solution

Les $A_i$ sont de degré au plus $n$. En évaluant une relation $\sum_i a_i A_i=0$ en $r_j$, on trouve $a_j=0$ pour tout $j$. La famille est libre et compte $n+1$ éléments, dimension de $\mathbb R_n[X]$ : **c’est une base**. L’évaluation en chaque $r_j$ donne de même les coordonnées de tout $P\in\mathbb R_n[X]$ :
$$\boxed{P=\sum_{i=0}^n P(r_i)A_i}$$

**a) Analyse**

### Q15
#### Solution

L’exactitude appliquée à $P=A_i$ donne $I(A_i)=\sum_{k=0}^n\omega_k\delta_{i,k}$. Ainsi
$$\boxed{\omega_i=\int_{-1}^{1} A_i(x)\,dx}$$

### Q16
#### Solution

Les nœuds déterminent les polynômes $A_i$. D’après Q15, chaque poids est alors imposé. **Il existe au plus un $(n+1)$-uplet convenable.**

**b) Synthèse**

### Q17
#### Solution

Définissons les poids par Q15. Pour $P\in\mathbb R_n[X]$, la décomposition de Q14 et la linéarité de l’intégrale donnent
$$
\begin{aligned}
I(P)&=\sum_{i=0}^n P(r_i)I(A_i)\\
&=\sum_{i=0}^n\omega_i P(r_i).
\end{aligned}
$$
**Ces poids existent donc et la quadrature est exacte sur $\mathbb R_n[X]$.**

### Q18
#### Solution

Pour $n=0$, $A_0=1$, donc $\omega_0=2$. La somme $2f(0)$ est **l’aire du rectangle de base $[-1,1]$ et de hauteur $f(0)$** : c’est la règle du point milieu.

### Q19
#### Solution

Les polynômes de base sont $A_0=(1-X)/2$ et $A_1=(1+X)/2$. Leurs intégrales valent chacune $1$. La somme $f(-1)+f(1)$ est **l’aire du trapèze** limité par l’axe des abscisses, les verticales aux bornes et le segment joignant $(-1,f(-1))$ à $(1,f(1))$. Les deux côtés parallèles ont pour longueurs $f(-1)$ et $f(1)$ et sont distants de $2$.

### II.A.2) Majoration de l’erreur

### Q20
#### Solution

Puisque $f$ est de classe $\mathcal C^{n+1}$, $|f^{(n+1)}|$ est continue sur le segment $[-1,1]$. Il en est de même de $|Q_r|$, car $Q_r$ est polynomial. Le théorème des bornes atteintes assure **l’existence des deux maxima $N(f^{(n+1)})$ et $N(Q_r)$.**

### Q21
#### Solution

Le polynôme
$$
T_{r,f}=\sum_{k=0}^n f(r_k)A_k
$$
est de degré au plus $n$ et prend, en $r_i$, la valeur $f(r_i)$ par Q13. La différence de deux polynômes répondant à la question serait de degré au plus $n$ avec $n+1$ racines distinctes, donc nulle. **$T_{r,f}$ est l’unique interpolant demandé.**

### Q22
#### Solution

Ordonnons $n+2$ zéros distincts de $g$ : $a_0<\cdots<a_{n+1}$. Sur chaque $[a_i,a_{i+1}]$, les hypothèses du théorème de Rolle sont vérifiées. Il existe donc un zéro de $g'$ dans chacun des $n+1$ intervalles ouverts $]a_i,a_{i+1}[$. Ces intervalles étant disjoints, **les $n+1$ zéros ainsi obtenus sont distincts et intérieurs à $[-1,1]$.**

### Q23
#### Solution

Entre deux zéros consécutifs retenus à un rang de dérivation, Rolle fournit un zéro de la dérivée suivante. Comme $g$ est de classe $\mathcal C^{n+1}$, on en déduit par récurrence que $g^{(k)}$ admet au moins $n+2-k$ zéros distincts dans $]-1,1[$ pour $1\le k\le n+1$. Ainsi **$g^{(n+1)}$ s’annule au moins une fois dans $]-1,1[$.**

### Q24
#### Solution

Si $x=r_i$, alors $T_{r,f}(x)=f(x)$ par Q21. Le membre de gauche de (II.1) est nul et celui de droite est positif ou nul : **(II.1) est vérifiée aux nœuds.**

### Q25
#### Solution

Hors des nœuds, $Q_r(x)\ne0$. L’équation $g_x(x)=0$ admet l’unique solution
$$\boxed{\lambda_x=\frac{f(x)-T_{r,f}(x)}{Q_r(x)}}$$

### Q26
#### Solution

La fonction $g_x$ est de classe $\mathcal C^{n+1}$. Elle s’annule aux $n+1$ nœuds, par interpolation et par définition de $Q_r$, ainsi qu’en $x$ par Q25. Ces points sont distincts, donc Q23 fournit $c_x\in]-1,1[$ tel que $g_x^{(n+1)}(c_x)=0$.

Or $T_{r,f}^{(n+1)}=0$ et $Q_r^{(n+1)}=(n+1)!$, puisque $Q_r$ est unitaire de degré $n+1$. Par conséquent,
$$\boxed{\lambda_x=\frac{f^{(n+1)}(c_x)}{(n+1)!}}$$
En reportant dans Q25 et en majorant les deux facteurs en valeur absolue, on obtient, compte tenu de Q24, pour tout $x\in[-1,1]$,
$$\boxed{|f(x)-T_{r,f}(x)|\le\frac{N(f^{(n+1)})N(Q_r)}{(n+1)!}}$$

### Q27
#### Solution

Par exactitude sur $\mathbb R_n[X]$, $I(T_{r,f})=\Sigma_r(T_{r,f})$. Cette dernière somme vaut $\Sigma_r(f)$ puisque l’interpolant coïncide avec $f$ aux nœuds. L’inégalité triangulaire puis Q26 donnent
$$
\begin{aligned}
|I(f)-\Sigma_r(f)|&\le\int_{-1}^1|f(x)-T_{r,f}(x)|\,dx\\
&\le 2\,\frac{N(f^{(n+1)})N(Q_r)}{(n+1)!}.
\end{aligned}
$$
Le facteur **$2$** est la longueur de l’intervalle d’intégration.

### II.B – Choix d’un jeu de nœuds

**II.B.1) Nœuds équidistants**

### Q28
#### Solution

Ici $n\ge1$. Pour $h=2/n$, on a $s_k=-1+kh$. En posant $x=-1+th$, chaque différence $x-s_k$ vaut $h(t-k)$. D’où
$$\boxed{|Q_s(-1+th)|=h^{n+1}\varphi_{n+1}(t)}$$

### Q29
#### Solution

La fonction $\varphi_{n+1}$ est continue sur le segment $[0,n]$, donc atteint son maximum. Le changement d’indice $j=n-k$ donne
$$
\begin{aligned}
\varphi_{n+1}(n-t)&=\prod_{k=0}^n |n-t-k|\\
&=\prod_{j=0}^n |t-j|\\
&=\varphi_{n+1}(t).
\end{aligned}
$$
Si un maximiseur est supérieur à $n/2$, son symétrique par rapport à $n/2$ est aussi un maximiseur. **Le maximum est donc atteint sur $[0,n/2]$.**

### Q30
#### Solution

Sur $[0,1]$, $\varphi_3(t)=t(1-t)(2-t)$. En posant $u=1-t$, on maximise $u-u^3$ sur $[0,1]$. Sa dérivée $1-3u^2$ est positive avant $1/\sqrt3$ et négative après. Le maximum est atteint en $t=1-1/\sqrt3$ et vaut
$$\boxed{\max_{[0,1]}\varphi_3=\frac{2}{3\sqrt3}}$$

### Q31
#### Solution

Posons $M_n=\max_{[0,n]}\varphi_{n+1}$. Pour $n=1$, la fonction $t(1-t)$ a pour maximum $M_1=1/4$, ce qui donne l’initialisation.

Supposons $M_n\ge(n-1)!/4$. D’après le résultat admis, on peut prendre un maximiseur $t_n\in[0,1]$. Alors
$$
\begin{aligned}
M_{n+1}&\ge\varphi_{n+2}(t_n)\\
&=(n+1-t_n)M_n\\
&\ge n M_n\\
&\ge n!/4.
\end{aligned}
$$
La récurrence établit
$$\boxed{\max_{[0,n]}\varphi_{n+1}\ge\frac{(n-1)!}{4}\qquad(n\ge1)}$$

### Q32
#### Solution

Le changement de variable de Q28 parcourt tout $[-1,1]$ lorsque $t$ parcourt $[0,n]$. On a donc $N(Q_s)=h^{n+1}M_n$. Par Q31,
$$\boxed{N(Q_s)\ge\frac14\left(\frac2n\right)^{n+1}(n-1)!}$$

### II.B.2) Zéros des polynômes de Tchebychev

### Q33
#### Solution

La définition $T_n(x)=\cos(n\arccos x)$ fait intervenir $\arccos$, défini exactement pour $x\in[-1,1]$. Le cosinus extérieur n’apporte pas de restriction. **Le domaine de définition est $[-1,1]$.**

### Q34
#### Solution

Posons $\theta=\arccos x$. On a $\cos\theta=x$. Les formules du cosinus des angles double et triple donnent
$$
\begin{aligned}
T_0(x)&=1,\\
T_1(x)&=x,\\
T_2(x)&=2x^2-1,\\
T_3(x)&=4x^3-3x.
\end{aligned}
$$

### Q35
#### Solution

Les arccosinus de $-1,0,1$ sont respectivement $\pi,\pi/2,0$. Ainsi
$$
\begin{aligned}
T_n(-1)&=(-1)^n,\\
T_n(0)&=\cos(n\pi/2),\\
T_n(1)&=1.
\end{aligned}
$$
En particulier, **$T_n(0)=0$ pour $n$ impair et $T_n(0)=(-1)^{n/2}$ pour $n$ pair.**

### Q36
#### Solution

Puisque $\arccos(-x)=\pi-\arccos x$, la formule du cosinus d’une différence donne
$$
T_n(-x)=(-1)^nT_n(x).
$$
Ainsi **$T_n$ est paire si $n$ est pair et impaire si $n$ est impair.**

### Q37
#### Solution

Pour $n\ge1$, posons $\theta=\arccos x$. La somme $\cos((n+1)\theta)+\cos((n-1)\theta)$ vaut $2\cos(n\theta)\cos\theta$ par les formules d’addition. D’où
$$\boxed{T_{n+1}(x)+T_{n-1}(x)=2xT_n(x)}$$

### Q38
#### Solution

Les fonctions $T_0$ et $T_1$ sont polynomiales de degrés $0$ et $1$. Si $T_n$ et $T_{n-1}$ sont polynomiales de degrés $n$ et $n-1$, la relation $T_{n+1}=2XT_n-T_{n-1}$ montre que $T_{n+1}$ est polynomiale de degré $n+1$. Son coefficient dominant est le double de celui de $T_n$, car le terme de degré $n+1$ ne peut être annulé par $T_{n-1}$.

Par récurrence, **$T_n$ est de degré $n$ ; son coefficient dominant vaut $2^{n-1}$ pour $n\ge1$, et celui de $T_0$ vaut $1$.**

### Q39
#### Solution

Pour $k=0,\ldots,n$, l’angle $\theta_k=(2k+1)\pi/(2(n+1))$ appartient à $]0,\pi[$ et vérifie $\cos((n+1)\theta_k)=0$. Il en résulte les racines
$$\boxed{c_k=\cos\left(\frac{(2k+1)\pi}{2(n+1)}\right)\qquad(0\le k\le n)}$$
Elles sont distinctes car le cosinus est strictement décroissant sur $[0,\pi]$. Ce sont **les $n+1$ racines de $T_{n+1}$**, toutes dans $]-1,1[$, puisque son degré est $n+1$.

### Q40
#### Solution

Les composantes de `T` appartiennent à $[\pi/2,\pi]$ : chacune est l’arccosinus de la composante correspondante de `U`. La fonction complétée est donc :

```python
import numpy as np

def Tchebychev(n):
    T = np.linspace(np.pi/2, np.pi, 1000)
    U = np.cos(T)
    Y = np.cos(n * T)
    return U, Y
```

### Q41
#### Solution

Chaque tracé représente $T_n$ sur $[-1,0]$. Soit $m$ le nombre de zéros visibles dans $]-1,0[$, **sans compter l’origine**. Par Q36 et Q39, les racines non nulles vont par paires opposées, et $0$ est racine exactement pour $n$ impair. Pour chaque courbe, la règle est donc :
$$
n=\begin{cases}
2m & \text{si l’ordonnée en }0\text{ est non nulle},\\
2m+1 & \text{si l’ordonnée en }0\text{ est nulle}.
\end{cases}
$$
**Courbes 1 et 2 :** le texte fourni conserve les graduations mais pas les tracés. Ni les décomptes $m$ ni les ordonnées en $0$ n’y sont lisibles ; les deux valeurs numériques de $n$ ne peuvent pas être attribuées.

### Q42
#### Solution

Le polynôme unitaire $Q_c$ a les mêmes $n+1$ racines que $T_{n+1}$, dont le coefficient dominant vaut $2^n$. Ainsi $Q_c=2^{-n}T_{n+1}$. Or $|T_{n+1}|\le1$ sur $[-1,1]$ et $T_{n+1}(1)=1$. Il vient
$$\boxed{N(Q_c)=2^{-n}}$$

### II.B.3) Comparaison des deux jeux de nœuds

### Q43
#### Solution

Par Q32 et Q42,
$$
0\le\frac{N(Q_c)}{N(Q_s)}\le\frac{2n^{n+2}}{4^n n!}.
$$
La formule de Stirling donne pour le majorant
$$
\frac{2n^{n+2}}{4^n n!}\sim \frac{2}{\sqrt{2\pi}}\,n^{3/2}\left(\frac e4\right)^n.
$$
Comme $e<4$, ce majorant tend vers zéro. Par encadrement,
$$\boxed{\lim_{n\to+\infty}\frac{N(Q_c)}{N(Q_s)}=0}$$

### Q44
#### Solution

À $n$ et $f$ fixés, le majorant de Q27 est le produit du facteur commun $2N(f^{(n+1)})/(n+1)!$ par $N(Q_r)$. Q43 montre que **le choix des nœuds de Tchebychev donne asymptotiquement un majorant d’erreur plus petit** que le choix équidistant : le rapport des facteurs dépendant des nœuds tend vers zéro. Cette comparaison des bornes n’impose pas le même classement des erreurs effectives pour toute fonction $f$.

## Bilan

La positivité de la diagonale de $R$ rend unique la décomposition $QR$ d’une matrice inversible. Appliquée à une matrice de changement de base, cette décomposition rend orthogonale la trigonalisation d’une matrice à polynôme caractéristique scindé. En quadrature, les poids sont les intégrales des polynômes de Lagrange ; dans la borne d’erreur obtenue par Rolle, l’influence des nœuds est isolée dans la norme du polynôme nodal.

# Centrale-Supélec TSI — Maths 1 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L’épreuve « Traitement de signaux discrets » dure 4 heures, calculatrice autorisée. Elle comporte 40 questions en deux parties indépendantes. La première construit une approximation d’une solution d’équation différentielle par une suite définie aux différences finies. La seconde étudie un filtre récursif d’ordre trois : sa sortie est calculée par variation des coordonnées dans une base de solutions homogènes, puis, sur un autre exemple, par transformation en Z.

## Partie I — Discrétisation d’une équation différentielle

**I.A — Opérateurs agissant sur les signaux à temps discret**

### Q1
#### Solution

Par différences successives, pour tout $n\in\mathbb N$,
$$\begin{aligned}
[\Delta x]_n&=(n+1)^2-n^2=2n+1,\\
[\Delta^2x]_n&=(2n+3)-(2n+1)=2,\\
[\Delta^3x]_n&=2-2=0.
\end{aligned}$$

### Q2
#### Solution

Pour tout $n\in\mathbb N$,
$$\begin{aligned}
[\Delta(x\cdot y)]_n
&=x_{n+1}y_{n+1}-x_ny_n\\
&=(x_{n+1}-x_n)y_n+x_{n+1}(y_{n+1}-y_n).
\end{aligned}$$
L’égalité à chaque indice donne
$$\boxed{\Delta(x\cdot y)=\Delta(x)\cdot y+\tau(x)\cdot\Delta(y).}$$

### Q3
#### Solution

Pour $n\geq 1$, la somme est télescopique :
$$\begin{aligned}
\sum_{k=0}^{n-1}[\Delta x]_k
&=\sum_{k=1}^{n}x_k-\sum_{k=0}^{n-1}x_k\\
&=x_n-x_0.
\end{aligned}$$

## I.B — Discrétisation d’une équation différentielle

**I.B.1) Étude d’une équation différentielle linéaire homogène**

### Q4
#### Solution

Pour une fonction $y$ trois fois dérivable sur $\mathbb R$, posons $z=y'$. Alors
$$z''+3z'+2z=y'''+3y''+2y'.$$
L’annulation de l’un des membres sur $\mathbb R$ équivaut à celle de l’autre : **$y$ vérifie (I.1) si et seulement si $y'$ vérifie (I.2).**

### Q5
#### Solution

Le polynôme caractéristique de (I.2) est $X^2+3X+2=(X+1)(X+2)$. Ses racines réelles distinctes donnent toutes les solutions
$$\boxed{z(t)=a e^{-t}+b e^{-2t},\qquad (a,b)\in\mathbb R^2.}$$
Par intégration, les solutions de (I.1) sont les fonctions $t\mapsto c+d e^{-t}+f e^{-2t}$, les trois constantes étant arbitraires. Si une telle combinaison est identiquement nulle, le passage à la limite en $+\infty$ donne $c=0$. Après multiplication par $e^t$, la même limite donne $d=0$, puis $f=0$. Une base est donc
$$\boxed{\big(t\mapsto 1,\ t\mapsto e^{-t},\ t\mapsto e^{-2t}\big).}$$

## I.B.2) Méthode de discrétisation de l’équation différentielle (I.1)

### Q6
#### Solution

Par composition des opérateurs,
$$\Delta^3u+3h\Delta^2u+2h^2\Delta u
=\big(\Delta^2+3h\Delta+2h^2 I_{\mathcal S}\big)(\Delta u).$$
Ainsi **$u$ vérifie (I.3) si et seulement si $\Delta u$ vérifie (I.4).**

### Q7
#### Solution

On a $[\Delta v]_n=v_{n+1}-v_n$ et $[\Delta^2v]_n=v_{n+2}-2v_{n+1}+v_n$. En substituant ces expressions dans (I.4) et en regroupant par indice, on obtient la condition équivalente
$$\boxed{\forall n\in\mathbb N,\quad v_{n+2}+(3h-2)v_{n+1}+(2h^2-3h+1)v_n=0.}$$

### Q8
#### Solution

Le polynôme caractéristique se factorise :
$$X^2+(3h-2)X+2h^2-3h+1=(X-1+2h)(X-1+h).$$
Notons $r_1=1-2h$ et $r_2=1-h$. Les suites $(r_1^n)_n$ et $(r_2^n)_n$ vérifient la récurrence, avec la convention $r^0=1$, même pour $r=0$. Le déterminant de leurs deux premiers termes vaut $r_2-r_1=h\ne0$. Il existe donc une unique combinaison ayant les valeurs prescrites $v_0,v_1$. La récurrence déterminant tous les autres termes, on a
$$\boxed{v_n=C_1(1-2h)^n+C_2(1-h)^n.}$$

### Q9
#### Solution

Pour $v=\Delta u$, Q3 donne $u_n=u_0+\sum_{k=0}^{n-1}v_k$, avec somme vide si $n=0$. Les deux raisons de Q8 étant différentes de $1$, la sommation géométrique donne
$$\boxed{u_n=u_0+C_1\frac{1-(1-2h)^n}{2h}+C_2\frac{1-(1-h)^n}{h}.}$$
Ainsi **$C_0=u_0$**. Réciproquement, la différence d’une telle suite est celle de Q8, donc (I.3) est vérifiée.

## I.B.3) Comparaison des solutions de (I.3) à celles de (I.1)

### Q10
#### Solution

Écrivons $y(t)=c+a e^{-t}+b e^{-2t}$. Les conditions initiales équivalent à
$$\begin{cases}
c+a+b=1,\\
-a-2b=1,\\
a+4b=1.
\end{cases}$$
En ajoutant les deux dernières équations, on trouve $b=1$, puis $a=-3$ et $c=3$. Cet unique triplet donne **l’unique solution demandée** :
$$\boxed{y(t)=e^{-2t}-3e^{-t}+3.}$$

### Q11
#### Solution

On a $u_0=1$, $u_1-u_0=h$ et $u_2-2u_1+u_0=h^2$, d’où
$$\boxed{(u_1,u_2)=(1+h,\ 1+2h+h^2).}$$
Pour $v=\Delta u$, les conditions $v_0=h$ et $[\Delta v]_0=h^2$ donnent, par Q8,
$$\begin{cases}
C_1+C_2=h,\\
-2hC_1-hC_2=h^2.
\end{cases}$$
Comme $h>0$, l’unique solution est $(C_1,C_2)=(-2h,3h)$. Q9 fournit
$$\boxed{u_n=(1-2h)^n-3(1-h)^n+3.}$$

### Q12
#### Solution

Par définition de la partie entière, $\varphi_t(N)\leq t/h_N<\varphi_t(N)+1$. La multiplication par $h_N>0$ conserve le sens des inégalités :
$$\boxed{\varphi_t(N)h_N\leq t<\big(\varphi_t(N)+1\big)h_N.}$$

### Q13
#### Solution

Puisque $0\leq t-\varphi_t(N)h_N<h_N$ et $h_N\to0$, on a $\varphi_t(N)h_N\to t$. Pour $a\in\{1,2\}$ et $N$ assez grand, $1-ah_N>0$. Alors
$$\varphi_t(N)\log(1-ah_N)
=\big(\varphi_t(N)h_N\big)\frac{\log(1-ah_N)}{h_N}
\longrightarrow -at.$$
Par continuité de l’exponentielle,
$$\boxed{\lim_{N\to\infty}(1-ah_N)^{\varphi_t(N)}=e^{-at}\qquad(a=2,\ 1).}$$

### Q14
#### Solution

La combinaison linéaire de Q11 admet une limite par Q13, et
$$\boxed{\lim_{N\to\infty}u^{(N)}_{\varphi_t(N)}=e^{-2t}-3e^{-t}+3=y(t).}$$
À tout instant fixé de $[0,A]$, on retrouve la solution de Q10.

## Partie II — Traitement d’un signal par filtre linéaire récursif

**II.A — Propriétés générales des filtres linéaires récursifs**

### Q15
#### Solution

Pour $x$ donné, les trois premières lignes de (II.1) définissent successivement $y_0$, $y_1$ et $y_2$. Pour tout $n\geq0$, la dernière ligne définit ensuite $y_{n+3}$ à partir de termes déjà construits. Ce procédé donne une suite sur $\mathbb N$ satisfaisant (II.1). Deux solutions ont les mêmes trois premiers termes, puis, par récurrence, coïncident à tout indice. **La sortie existe et est unique.**

### Q16
#### Solution

Pour $x,x'\in\mathcal S$ et $\lambda,\mu\in\mathbb R$, la suite $\lambda T(x)+\mu T(x')$ vérifie toutes les lignes de (II.1) avec l’entrée $\lambda x+\mu x'$. Par Q15, elle est égale à $T(\lambda x+\mu x')$. Ainsi $T:\mathcal S\to\mathcal S$ est linéaire.

Si $T(x)=0$, les trois premières lignes imposent $x_0=x_1=x_2=0$, et la dernière impose $x_{n+3}=0$ pour tout $n\geq0$. Le noyau est réduit à la suite nulle : **$T$ est un endomorphisme injectif.**

### Q17
#### Solution

L’application $L:\mathcal S\to\mathcal S$ définie par
$$[L(y)]_n=y_{n+3}+p_{n+3}y_{n+2}+q_{n+3}y_{n+1}+r_{n+3}y_n$$
est linéaire, les coefficients étant fixés. **$\mathcal H=\ker L$ est un sous-espace vectoriel de $\mathcal S$.**

### Q18
#### Solution

L’application $\psi$ est linéaire par linéarité de l’évaluation à chaque indice. Pour tout triplet de réels, la récurrence homogène définit de proche en proche une unique suite de $\mathcal H$ ayant ce triplet pour premiers termes. Ainsi chaque triplet a un unique antécédent : **$\psi$ est un isomorphisme** et
$$\boxed{\dim\mathcal H=3.}$$

## II.B — Méthode algébrique de calcul du signal de sortie $y$ pour un signal d’entrée $x\in\mathcal S$ donné

### Q19
#### Solution

Notons $e_3=(0,0,1)^{\mathsf T}$. On prend
$$M_n=\begin{pmatrix}
0&1&0\\
0&0&1\\
-r_{n+3}&-q_{n+3}&-p_{n+3}
\end{pmatrix}.$$
Les deux premières composantes de $M_n\mathbf Y_n+x_{n+3}e_3$ sont $y_{n+1}$ et $y_{n+2}$. L’égalité de la troisième avec $y_{n+3}$ est exactement la récurrence proposée. Cela prouve l’équivalence avec
$$\boxed{\mathbf Y_{n+1}=M_n\mathbf Y_n+x_{n+3}e_3\quad(n\geq0).}$$

### Q20
#### Solution

En développant le déterminant suivant la première colonne,
$$\boxed{\det M_n=-r_{n+3}\ne0.}$$
Ainsi **$M_n$ est inversible** pour tout $n$.

### Q21
#### Solution

Les suites $a,b,c$ appartiennent à $\mathcal H$ : leur second membre dans la récurrence de Q19 est nul. Il en résulte
$$\begin{aligned}
\mathbf A_{n+1}&=M_n\mathbf A_n,\\
\mathbf B_{n+1}&=M_n\mathbf B_n,\\
\mathbf C_{n+1}&=M_n\mathbf C_n.
\end{aligned}$$

### Q22
#### Solution

À l’indice $0$, les trois colonnes sont les images de $a,b,c$ par l’isomorphisme $\psi$, écrites en colonnes. Elles forment donc une base. Par Q20 et Q21, la famille au rang $n+1$ est l’image de celle au rang $n$ par un isomorphisme. Par récurrence, **$(\mathbf A_n,\mathbf B_n,\mathbf C_n)$ est une base de $\mathcal M_{3,1}(\mathbb R)$ à tout rang.**

### Q23
#### Solution

Pour chaque $n$, le vecteur $\mathbf Y_n$ admet dans la base de Q22 un unique triplet de coordonnées $(u_n,v_n,w_n)$. Ces coordonnées définissent trois suites réelles et
$$\boxed{\mathbf Y_n=u_n\mathbf A_n+v_n\mathbf B_n+w_n\mathbf C_n.}$$

### Q24
#### Solution

Posons $K_n=(u_n,v_n,w_n)^{\mathsf T}$ et $W_n=(\mathbf A_n\ \mathbf B_n\ \mathbf C_n)$. On a $W_{n+1}=M_nW_n$ d’après Q21. En substituant $\mathbf Y_n=W_nK_n$ dans Q19, on trouve
$$W_{n+1}(K_{n+1}-K_n)=x_{n+3}e_3.$$
Le produit par colonnes donne bien
$$\boxed{[\Delta u]_n\mathbf A_{n+1}+[\Delta v]_n\mathbf B_{n+1}+[\Delta w]_n\mathbf C_{n+1}=x_{n+3}e_3.}$$

### Q25
#### Solution

Par Q22, $W_{n+1}$ est inversible. Les trois différences sont les composantes de
$$\begin{pmatrix}[\Delta u]_n\\[\Delta v]_n\\[\Delta w]_n\end{pmatrix}
=x_{n+3}W_{n+1}^{-1}e_3.$$
Il s’agit donc de **la troisième colonne de $W_{n+1}^{-1}$ multipliée par $x_{n+3}$**.

### Q26
#### Solution

Calculer $y_0=x_0$, puis $y_1=x_1-p_1y_0$ et $y_2=x_2-p_2y_1-q_2y_0$. Former $\mathbf Y_0$ avec ces termes. La sommation de Q25, initialisée par $K_0=W_0^{-1}\mathbf Y_0$, donne
$$\boxed{K_n=W_0^{-1}\mathbf Y_0+\sum_{k=0}^{n-1}x_{k+3}W_{k+1}^{-1}e_3.}$$
Lire enfin la première composante de $W_nK_n$ :
$$\boxed{y_n=a_nu_n+b_nv_n+c_nw_n.}$$

## II.C — Exemple de mise en œuvre de cette méthode algébrique pour un signal d’entrée de type rampe

### Q27
#### Solution

Pour $q\ne1$, on dérive l’identité polynomiale $\sum_{k=0}^n q^k=(q^{n+1}-1)/(q-1)$, puis on multiplie par $q$. On obtient
$$\begin{aligned}
\sum_{k=1}^n kq^k
&=q\frac{(n+1)q^n(q-1)-(q^{n+1}-1)}{(q-1)^2}\\
&=\frac{q\big(nq^{n+1}-(n+1)q^n+1\big)}{(q-1)^2}.
\end{aligned}$$

### Q28
#### Solution

Le polynôme caractéristique est
$$X^3-7X+6=(X-1)(X+3)(X-2).$$
Les suites de raisons $1,-3,2$ appartiennent donc à $\mathcal H$. La matrice de leurs trois premiers termes est
$$W_0=\begin{pmatrix}1&1&1\\1&-3&2\\1&9&4\end{pmatrix}.$$
Son déterminant vaut $(-4)\cdot3-8=-20\ne0$, en retranchant la première ligne aux deux autres. Les suites sont libres et $\dim\mathcal H=3$ par Q18 : **$(a,b,c)$ est une base de $\mathcal H$.**

### Q29
#### Solution

Posons $B=(-3)^{n+1}\beta$ et $C=2^{n+1}\gamma$. Les trois équations deviennent
$$\begin{cases}
\alpha+B+C=0,\\
\alpha-3B+2C=0,\\
\alpha+9B+4C=n+3.
\end{cases}$$
En soustrayant la première ligne aux suivantes, on obtient $C=4B$ et $8B+3C=n+3$. Ainsi $20B=n+3$ et $\alpha=-5B$. L’unique solution est
$$\boxed{(\alpha,\beta,\gamma)=\left(-\frac{n+3}{4},\ \frac{n+3}{20(-3)^{n+1}},\ \frac{n+3}{5\cdot2^{n+1}}\right).}$$

### Q30
#### Solution

Avec $W_0$ de Q28, l’unique solution de $W_0K_0=(0,1,2)^{\mathsf T}$ est $K_0=(-3/4,-1/20,4/5)^{\mathsf T}$, comme on le vérifie par multiplication. D’après Q25, les trois différences de coordonnées sont les valeurs de Q29. En les sommant,
$$\begin{aligned}
u_n&=-\frac34-\frac14\sum_{k=0}^{n-1}(k+3),\\
v_n&=-\frac1{20}+\frac1{20}\sum_{j=1}^{n}(j+2)(-1/3)^j,\\
w_n&=\frac45+\frac15\sum_{j=1}^{n}(j+2)(1/2)^j.
\end{aligned}$$
En ajoutant deux fois la somme géométrique à la somme de Q27 pour les deux dernières lignes, on trouve
$$\begin{aligned}
u_n&=-\frac{(n+2)(n+3)}8,\\
v_n&=-\frac{27}{320}+\frac{4n+11}{320(-3)^n},\\
w_n&=\frac85-\frac{n+4}{5\cdot2^n}.
\end{aligned}$$
La première composante de $W_nK_n$ est $u_n+(-3)^nv_n+2^nw_n$. Ainsi
$$\boxed{y_n=\frac{512\cdot2^n-27(-3)^n-40n^2-260n-485}{320}\qquad(n\geq0).}$$

## II.D — Méthode analytique de calcul d’un signal de sortie

### Q31
#### Solution

Soit $R=\min(\rho_u,\rho_v)>0$. Par le changement de variable $s=1/z$, l’égalité des transformées implique celle des sommes $\sum u_ns^n$ et $\sum v_ns^n$ pour $0<|s|<R$. L’égalité s’étend à $s=0$ par continuité. Par unicité des coefficients du développement en série entière, **$u_n=v_n$ pour tout $n$.**

### Q32
#### Solution

Pour $s\ne0$, l’identité entre sommes partielles
$$s\sum_{n=0}^{m}u_{n+1}s^n=\sum_{n=0}^{m+1}u_ns^n-u_0$$
montre que les deux séries convergent ou divergent simultanément. Elles ont donc le même rayon, y compris s’il est nul ou infini :
$$\boxed{\rho_{\tau(u)}=\rho_u.}$$

### Q33
#### Solution

La série $\sum(-2s)^n$ est géométrique de rayon $1/2$. En prenant $s=1/z$ dans sa somme,
$$\boxed{\rho_u=\tfrac12,\qquad U(z)=\frac{z}{z+2}\quad(|z|>2).}$$

## II.E — Exemple de mise en œuvre de la méthode analytique pour un signal d’entrée exponentiel

### Q34
#### Solution

Par Q32 itérée, $\rho_{\tau^k(y)}=\rho_y>0$. Sur $\mathcal D_y$, le changement d’indice $j=n+k$ donne
$$\begin{aligned}
Y_{\tau^k}(z)
&=\sum_{n=0}^{\infty}y_{n+k}z^{-n}\\
&=z^k\sum_{j=k}^{\infty}y_jz^{-j}\\
&=z^kY(z)-\sum_{j=0}^{k-1}y_jz^{k-j}.
\end{aligned}$$

### Q35
#### Solution

La récurrence donne $\tau^3(y)+\tau^2(y)-\tau(y)-y=\big((-2)^n\big)_{n\geq0}$. Pour $z\in\mathcal D_y$, la combinaison des quatre séries converge et a pour termes $(-2)^nz^{-n}$ : on a donc $|z|>2$. Avec les valeurs initiales, Q34 et Q33 donnent
$$(z^3+z^2-z-1)Y(z)+z^2+2z=\frac{z}{z+2}.$$
Le coefficient de $Y(z)$ vaut $(z-1)(z+1)^2$. Le second membre diminué de $z^2+2z$ vaut $-z(z+1)(z+3)/(z+2)$. Après simplification,
$$\boxed{Y(z)=\frac{-z(z+3)}{(z-1)(z+1)(z+2)}.}$$

### Q36
#### Solution

Après multiplication par le dénominateur commun, on recherche l’identité
$$-z(z+3)=\alpha(z-1)(z+2)+\beta(z-1)(z+1)+\gamma(z+1)(z+2).$$
Les évaluations en $-1,-2,1$ donnent respectivement $2=-2\alpha$, $2=3\beta$ et $-4=6\gamma$. Les polynômes de degré au plus deux coïncidant alors en trois points, l’identité est établie :
$$\boxed{(\alpha,\beta,\gamma)=\left(-1,\tfrac23,-\tfrac23\right).}$$

### Q37
#### Solution

La série géométrique de raison $cz$ a pour somme
$$\boxed{\frac{1}{1-cz}=\sum_{n=0}^{\infty}c^nz^n\qquad(|z|<1/|c|).}$$
Pour $|cz|\geq1$, son terme général ne tend pas vers zéro. **Le rayon est $1/|c|$.**

### Q38
#### Solution

Pour $|z|>|c|$, la raison $-c/z$ a un module strictement inférieur à $1$. En multipliant la série géométrique correspondante par $z^{-1}$, on trouve
$$\boxed{\frac{1}{z+c}=\sum_{n=0}^{\infty}(-c)^nz^{-(n+1)}.}$$

### Q39
#### Solution

Pour $|z|>2$, le module du terme d’indice $n$ est majoré par
$$\frac{1}{|z|}\left(\frac53\left(\frac1{|z|}\right)^n+\frac13\left(\frac2{|z|}\right)^n\right).$$
Les deux séries géométriques majorantes convergent. La série demandée est donc **absolument convergente**.

### Q40
#### Solution

L’hypothèse d’existence de $Y$ est satisfaite : $|y_j|\leq2^j$ aux trois premiers indices, et la récurrence propage cette borne puisque
$$|y_{n+3}|\leq 2^n+2^{n+2}+2^{n+1}+2^n=2^{n+3}$$
dès qu’elle est acquise aux trois indices précédents. Ainsi $\rho_y\geq1/2$. Pour $|z|>2$, Q35, Q36 et Q38 donnent
$$Y(z)=\sum_{m=0}^{\infty}\left(-(-1)^m+\frac23(-2)^m-\frac23\right)z^{-(m+1)}.$$
Par unicité des coefficients en $1/z$, le terme constant est $y_0=0$ et, pour $n\geq1$, le coefficient $y_n$ s’obtient avec $m=n-1$. L’expression simplifiée est aussi valable en $0$ :
$$\boxed{y_n=(-1)^n-\frac{(-2)^n}{3}-\frac23\qquad(n\in\mathbb N).}$$

## Bilan

Les modes discrets de raisons $1-h$ et $1-2h$ restituent, à temps fixé et lorsque le pas tend vers zéro, les modes continus $e^{-t}$ et $e^{-2t}$. Pour le filtre d’ordre trois, la récurrence homogène fournit une base d’états transportée par les matrices $M_n$. Dans l’exemple à coefficients constants de II.E, la transformation en Z remplace la récurrence par une équation algébrique, les conditions initiales intervenant dans les termes de décalage.

# HEC Option générale — Mathématiques I 1995 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

On étudie deux relations polynomiales imposées à un endomorphisme $f$ de $E=\mathbb R^m$, avec $m\geq 2$. On note $I$ l'identité de $E$ et on pose $f^0=I$. Dans chaque partie, il s'agit de calculer les puissances de $f$, d'identifier leur limite et de déterminer toutes les solutions à changement de base près. Les repères de l'énoncé sont indiqués pour chacune des 28 questions.

## Partie I

Dans cette partie, la relation (1) s'écrit $2f^2=f+I$.

### Q1
#### Solution

**I.1 — Recherche de solutions particulières de (1).** Pour $f=aI$, la relation équivaut à $2a^2-a-1=0$, car $I\ne 0$. Le premier membre se factorise en $(a-1)(2a+1)$. Les deux valeurs conviennent :

$$\boxed{a\in\left\{1,-\frac12\right\}.}$$

### Q2
#### Solution

**I.2 (a) — Étude des puissances de $f$ et de son inversibilité.** Dans la question I.2, la famille $(f,I)$ est libre. En multipliant (1) par $f$, puis en réduisant de nouveau chaque terme en $f^2$, on trouve

$$
\begin{aligned}
f^3&=\frac34 f+\frac14 I,\\
f^4&=\frac58 f+\frac38 I.
\end{aligned}
$$

Les représentations de $f^0$ et $f^1$ donnent $(a_0,b_0)=(0,1)$ et $(a_1,b_1)=(1,0)$. Si $f^n=a_nf+b_nI$, la multiplication par $f$ donne

$$f^{n+1}=\left(\frac{a_n}{2}+b_n\right)f+\frac{a_n}{2}I.$$

L'existence du couple est donc établie par récurrence. Son unicité résulte de la liberté de $(f,I)$. Pour tout $n\geq 0$,

$$\boxed{(a_{n+1},b_{n+1})=\left(\frac{a_n}{2}+b_n,\frac{a_n}{2}\right).}$$

### Q3
#### Solution

**I.2 (b).** En composant (1) avec $f^n$ et en identifiant les coefficients de $f$ et de $I$, on obtient, pour chacune des deux suites $u=a$ et $u=b$,

$$2u_{n+2}=u_{n+1}+u_n.$$

Posons $\rho=-1/2$. L'équation caractéristique a pour racines distinctes $1$ et $\rho$. Les suites solutions sont donc de la forme $u_n=A+B\rho^n$ : on peut ajuster $A,B$ aux deux premiers termes, qui déterminent toute la suite. Les valeurs initiales de Q2 donnent

$$
\begin{aligned}
a_n&=\frac23(1-\rho^n),\\
b_n&=\frac13+\frac23\rho^n.
\end{aligned}
$$

Comme $|\rho|<1$,

$$\boxed{\lim_{n\to\infty}(a_n,b_n)=\left(\frac23,\frac13\right).}$$

### Q4
#### Solution

**I.2 (c).** Pour $p=(2f+I)/3$, la relation (1) donne

$$
\begin{aligned}
p^2&=\frac{4f^2+4f+I}{9}\\
&=\frac{6f+3I}{9}\\
&=p.
\end{aligned}
$$

Ainsi $p$ fixe son image et annule $x-p(x)$ pour tout $x$. La décomposition $x=p(x)+(x-p(x))$ est directe, puisque tout élément de l'image appartenant au noyau est à la fois fixé et annulé. **L'endomorphisme $p$ est un projecteur.**

### Q5
#### Solution

**I.2 (d).** La relation (1) donne $f(2f-I)=I$. Puisque $2f-I$ commute avec $f$, le produit dans l'autre ordre vaut également $I$. Ainsi

$$\boxed{f^{-1}=2f-I.}$$

### Q6
#### Solution

**I.3 (a) — Étude des éléments propres de $f$ et des solutions de (1).** Si $f(x)=\lambda x$ avec $x\ne 0$, l'application de (1) à $x$ donne $(2\lambda^2-\lambda-1)x=0$. Le coefficient scalaire est nul. D'après Q1, **les seules valeurs propres possibles sont $1$ et $-1/2$.**

### Q7
#### Solution

**I.3 (b).** Notons $F=\ker(f-I)$ et $G=\ker(f+\tfrac12 I)$. Si $x=y+z$ avec $y\in F$ et $z\in G$, alors $f(x)=y-\tfrac12 z$. En résolvant ces deux équations, on obtient nécessairement

$$
\begin{aligned}
y&=\frac{x+2f(x)}{3},\\
z&=\frac23\bigl(x-f(x)\bigr).
\end{aligned}
$$

Réciproquement, pour tout $x$, ces deux vecteurs ont pour somme $x$. Le produit $(f-I)(2f+I)$ est nul par (1), et les deux facteurs commutent. Il en résulte que $(f-I)y=0$ et $(2f+I)z=0$. Les formules donnent donc une décomposition qui existe et qui est unique :

$$\boxed{E=F\oplus G.}$$

Comme $p(x)=y$, **$p$ est le projecteur sur $F$ dans la direction $G$**. La réunion de bases de $F$ et $G$ est une base de vecteurs propres : **$f$ est diagonalisable sur $\mathbb R$.**

### Q8
#### Solution

**I.3 (c).** Posons $r=\dim F$. Si $r=0$, alors $G=E$ et $f=-\tfrac12 I$. Si $r=m$, alors $F=E$ et $f=I$. Pour $0<r<m$, dans la base indiquée, $f$ fixe les $r$ premiers vecteurs et multiplie les autres par $-1/2$. Sa matrice est

$$M=\begin{pmatrix}I_r&0\\0&-\tfrac12 I_{m-r}\end{pmatrix}.$$

### Q9
#### Solution

**I.3 (d).** Le carré de $M$ est

$$M^2=\begin{pmatrix}I_r&0\\0&\tfrac14 I_{m-r}\end{pmatrix}.$$

La matrice $(M+I_m)/2$ a les mêmes blocs : sur le second, le coefficient est $(1-1/2)/2=1/4$. Ainsi **toute matrice de la forme obtenue vérifie (1)**.

### Q10
#### Solution

**I.3 (e).** On a

$$
\begin{aligned}
\left(f+\tfrac12 I\right)(f-I)&=f^2-\tfrac12 f-\tfrac12 I\\
&=0.
\end{aligned}
$$

Ainsi $\operatorname{Im}(f-I)\subset G$. Le théorème du rang donne $\dim\operatorname{Im}(f-I)=m-r$, qui est aussi la dimension de $G$ d'après Q7. D'où

$$\boxed{\operatorname{Im}(f-I)=\ker\left(f+\tfrac12 I\right).}$$

Le projecteur $p$ a donc aussi pour direction $\operatorname{Im}(f-I)$.

## Partie II

La relation scalaire (2) est $3u_{n+3}=u_{n+2}+u_{n+1}+u_n$. La relation (3) sur les endomorphismes est $3f^3=f^2+f+I$.

### Q11
#### Solution

**II.1 (a) — Étude d'une suite récurrente.** L'équation en $r$ se ramène à $P(r)=0$, avec

$$P(r)=3r^3-r^2-r-1=(r-1)(3r^2+2r+1).$$

Notons $H(r)=3r^2+2r+1$. Son discriminant vaut $-8$. Les trois racines de $P$ sont $1$ et les deux nombres conjugués

$$
\begin{aligned}
\alpha&=\frac{-1+i\sqrt2}{3},\\
\bar\alpha&=\frac{-1-i\sqrt2}{3}.
\end{aligned}
$$

### Q12
#### Solution

**II.1 (b).** Si $u_n=r^n$, la relation au rang zéro impose $P(r)=0$. Réciproquement, pour chaque racine, la multiplication de $P(r)=0$ par $r^n$ donne (2) au rang $n$. Les suites demandées sont donc **la suite constante $(1)$ et les suites $(\alpha^n)$ et $(\bar\alpha^n)$.**

### Q13
#### Solution

**II.1 (c).** Le système porte sur les trois premiers termes :

$$
\begin{cases}
x+y+z=u_0,\\
x+\alpha y+\bar\alpha z=u_1,\\
x+\alpha^2y+\bar\alpha^2z=u_2.
\end{cases}
$$

Dans $3u_2+2u_1+u_0$, les coefficients de $y$ et de $z$ sont nuls car $H(\alpha)=H(\bar\alpha)=0$. Celui de $x$ est $6$. Ainsi

$$x=\frac{u_0+2u_1+3u_2}{6}.$$

Pour cette valeur de $x$, les deux premières équations déterminent $y,z$ de manière unique, leur déterminant étant $\bar\alpha-\alpha\ne0$. La troisième équation est alors satisfaite : trois fois son membre de gauche vaut $6x-2u_1-u_0$, soit $3u_2$.

Par linéarité, $v_n=x+\alpha^ny+\bar\alpha^nz$ vérifie (2). Les suites $u$ et $v$ coïncident aux rangs $0,1,2$ ; si elles coïncident à trois rangs consécutifs, (2) impose l'égalité au suivant. D'où, par récurrence,

$$\boxed{u_n=x+\alpha^ny+\bar\alpha^nz.}$$

Le module de chacune des deux racines non réelles est $\sqrt{1+2}/3=1/\sqrt3<1$. Il en résulte que

$$\boxed{\lim_{n\to\infty}u_n=\frac{u_0+2u_1+3u_2}{6}.}$$

### Q14
#### Solution

**II.2 (a) — Étude des puissances de $f$ et de son inversibilité.** Dans la question II.2, la famille $(I,f,f^2)$ est libre. Pour la représentation $f^n=a_nf^2+b_nf+c_nI$, on a

$$
\begin{aligned}
(a_0,b_0,c_0)&=(0,0,1),\\
(a_1,b_1,c_1)&=(0,1,0),\\
(a_2,b_2,c_2)&=(1,0,0).
\end{aligned}
$$

Si la représentation existe au rang $n$, la multiplication par $f$ et la substitution de (3) à $f^3$ donnent les coefficients suivants :

$$
\begin{aligned}
a_{n+1}&=\tfrac13 a_n+b_n,\\
b_{n+1}&=\tfrac13 a_n+c_n,\\
c_{n+1}&=\tfrac13 a_n.
\end{aligned}
$$

Ceci prouve l'existence par récurrence. **Le triplet est unique** par indépendance linéaire.

### Q15
#### Solution

**II.2 (b).** En composant (3) avec $f^n$, on obtient $3f^{n+3}=f^{n+2}+f^{n+1}+f^n$. L'identification des trois coefficients entraîne que chacune des suites $a_n,b_n,c_n$ vérifie (2). En appliquant Q13 aux valeurs initiales de Q14, on trouve respectivement $3/6$, $2/6$ et $1/6$. Ainsi

$$\boxed{(a,b,c)=\left(\frac12,\frac13,\frac16\right).}$$

### Q16
#### Solution

**II.2 (c).** On a $q=H(f)/6$, où $H(f)=3f^2+2f+I$. Par (3),

$$(f-I)H(f)=3f^3-f^2-f-I=0.$$

Il en résulte que $fq=q$, puis $f^2q=q$. Par conséquent,

$$
\begin{aligned}
q^2&=\frac{3f^2q+2fq+q}{6}\\
&=q.
\end{aligned}
$$

**L'endomorphisme $q$ est un projecteur.** Le calcul est valable pour tout $f$ vérifiant (3).

### Q17
#### Solution

**II.2 (d).** La relation (3) donne $f(3f^2-f-I)=I$. Les facteurs commutent, d'où l'inversibilité de $f$ et

$$\boxed{f^{-1}=3f^2-f-I.}$$

### Q18
#### Solution

**II.3 (a) — Étude du projecteur $q$.** En appliquant (3) à un vecteur propre non nul de valeur propre réelle $\lambda$, on obtient $P(\lambda)=0$. Or $H$ n'a pas de racine réelle : **la seule valeur propre réelle éventuelle est $1$.** Si $f$ est diagonalisable sur $\mathbb R$, il fixe donc une base de $E$ et vaut $I$. Réciproquement, $I$ vérifie (3). **Il existe exactement une solution diagonalisable sur $\mathbb R$ : $f=I$.**

### Q19
#### Solution

**II.3 (b).** Notons désormais $F=\ker(f-I)$ et $K=\ker H(f)$. Si $x=y+z$ avec $y\in F$ et $z\in K$, alors $H(f)y=6y$ et $H(f)z=0$. On en déduit

$$
\begin{aligned}
y&=\frac{3f^2(x)+2f(x)+x}{6},\\
z&=\frac{5x-2f(x)-3f^2(x)}{6}.
\end{aligned}
$$

Pour tout $x$, ces vecteurs sont $q(x)$ et $x-q(x)$. Le premier appartient à $F$ car $fq=q$, et le second à $K$ car $H(f)(I-q)=6q(I-q)=0$. Leur somme est $x$ et les formules imposent l'unicité. Ainsi

$$\boxed{E=F\oplus K.}$$

**Le projecteur $q$ projette sur $\ker(f-I)$ dans la direction $\ker(3f^2+2f+I)$.**

### Q20
#### Solution

**II.3 (c).** Comme $H(f)$ commute avec $f-I$, Q16 donne $H(f)(f-I)=0$. D'où $\operatorname{Im}(f-I)\subset K$. D'après le théorème du rang, la dimension de cette image vaut $m-\dim F$, qui est aussi $\dim K$ par Q19. Par suite,

$$\boxed{\operatorname{Im}(f-I)=\ker(3f^2+2f+I).}$$

C'est donc également la direction du projecteur $q$.

### Q21
#### Solution

**II.4 (a) — Étude des solutions de (3).** Le sous-espace $K$ est stable par $f$, puisque $H(f)$ commute avec $f$. Pour $e_1\in K$ non nul, si $e_1,f(e_1)$ étaient liés, il existerait $t\in\mathbb R$ tel que $f(e_1)=te_1$. On aurait $H(t)e_1=0$, ce qui est impossible car $H$ n'a pas de racine réelle. Ainsi $(e_1,f(e_1))$ est libre dans $K$, d'où

$$\boxed{K\ne\{0\}\ \Longrightarrow\ \dim K\geq 2.}$$

La borne n'est pas stricte : le cas d'égalité se réalise à la question suivante.

### Q22
#### Solution

**II.4 (b).** Pour $m=2$, les couples $(\dim K,\dim F)$ possibles sont **$(0,2)$ et $(2,0)$**. Dans le premier cas, $f=I$. Dans le second, $(e_1,f(e_1))$ est une base de $E$. La relation $H(f)e_1=0$ donne

$$f^2(e_1)=-\tfrac13 e_1-\tfrac23 f(e_1).$$

Les matrices obtenues sont donc $I_2$ ou

$$B=\begin{pmatrix}0&-\tfrac13\\1&-\tfrac23\end{pmatrix}.$$

Le bloc $B$ vérifie $3B^2+2B+I_2=0$ par multiplication, donc aussi (3) par la factorisation de $P$. Il réalise bien $\dim K=2$. Comme $H$ n'a pas de racine réelle, **$B$ n'a pas de valeur propre réelle et n'est pas diagonalisable sur $\mathbb R$.**

### Q23
#### Solution

**II.4 (c).** Pour tout $v\in K$ non nul, $D(v)=\operatorname{Vect}(v,f(v))$ est un plan par Q21. Il est stable par $f$, puisque $f^2(v)=-v/3-2f(v)/3$. Posons $W=D(e_1)$ et prenons $e_2\in K\setminus W$.

Si $W\cap D(e_2)$ contenait $w\ne0$, cette intersection stable contiendrait $w$ et $f(w)$. Ces deux vecteurs sont libres par Q21 ; ils engendrent donc tout le plan $D(e_2)$. Il en résulterait $e_2\in W$, contradiction. Ainsi la somme des deux plans est directe. **La famille $(e_1,f(e_1),e_2,f(e_2))$ est libre dans $K$**, d'où

$$\boxed{\dim K>2\ \Longrightarrow\ \dim K\geq 4.}$$

On ne peut conclure à une inégalité stricte avec $4$ : deux blocs $B$ sur la diagonale réalisent l'égalité.

### Q24
#### Solution

**II.4 (d).** Pour $m=3$, Q21 exclut $\dim K=1$, et Q23 exclut $\dim K=3$. Les couples $(\dim K,\dim F)$ sont **$(0,3)$ et $(2,1)$**. Dans le premier cas, la matrice est $I_3$. Dans le second, on complète la base $(e_1,f(e_1))$ de $K$ par un vecteur non nul de $F$. La matrice est

$$\begin{pmatrix}0&-\tfrac13&0\\1&-\tfrac23&0\\0&0&1\end{pmatrix}.$$

Les deux formes vérifient (3) bloc par bloc. **La seconde n'est pas diagonalisable sur $\mathbb R$** : son seul espace propre réel est $F$, de dimension $1$.

### Q25
#### Solution

**II.4 (e).** Pour $m=4$, les couples $(\dim K,\dim F)$ sont **$(0,4)$, $(2,2)$ et $(4,0)$** par Q19, Q21 et Q23. Si $K=E$, Q23 fournit une base formée de deux couples $(e_j,f(e_j))$. En utilisant dans chaque cas une base de $K$ puis une base de $F$, on obtient respectivement

$$
I_4,\qquad
\begin{pmatrix}B&0\\0&I_2\end{pmatrix},\qquad
\begin{pmatrix}B&0\\0&B\end{pmatrix}.
$$

Les trois formes conviennent, puisque leurs blocs vérifient (3). **Seule l'identité est diagonalisable sur $\mathbb R$.**

### Q26
#### Solution

**II.4 (f).** Notons $s$ l'entier appelé $q$ dans cette question, pour le distinguer du projecteur. Soit $W$ l'espace engendré par les $s$ couples donnés. C'est un sous-espace stable de $K$, somme des plans stables $D(e_j)$. Si $\dim K>2s$, on choisit $e_{s+1}\in K\setminus W$.

Le plan $D(e_{s+1})$ rencontre $W$ seulement en zéro : sinon, leur intersection, stable, contiendrait un couple libre $(w,f(w))$ et donc tout le plan, contrairement au choix de $e_{s+1}$. La famille augmentée de $e_{s+1}$ et $f(e_{s+1})$ est donc **libre de longueur $2s+2$ dans $K$**.

Si $K\ne\{0\}$, Q21 donne un premier couple. Tant que les couples n'engendrent pas $K$, le procédé augmente de deux la dimension de l'espace engendré. En dimension finie, il s'arrête sur une base de $K$. En incluant le cas $K=\{0\}$, on obtient que **$\dim K$ est paire**.

### Q27
#### Solution

**II.4 (g).** Écrivons $2r=\dim K$. Dans la base de $K$ formée des $r$ couples successifs, chacun porte le bloc $B$ de Q22. On complète par une base de $F$, sur laquelle $f$ agit comme l'identité. La matrice cherchée est

$$\boxed{M=\operatorname{diag}\bigl(\underbrace{B,\ldots,B}_{r\ \mathrm{blocs}},I_{m-2r}\bigr).}$$

Un bloc de taille nulle est omis : pour $r=0$ on a $I_m$, et pour $2r=m$ il n'y a que les blocs $B$.

### Q28
#### Solution

**II.4 (h).** On calcule

$$B^2=\begin{pmatrix}-\tfrac13&\tfrac29\\-\tfrac23&\tfrac19\end{pmatrix}.$$

Ainsi $H(B)=0$ et, par conséquent, $P(B)=0$. D'autre part $P(1)=0$. L'évaluation de $P$ sur la matrice diagonale par blocs de Q27 donne donc $P(M)=0$, soit

$$\boxed{M^3=\frac13(M^2+M+I_m).}$$

## Bilan

Pour (1), les solutions sont exactement les endomorphismes semblables à une diagonale de coefficients $1$ et $-1/2$. Pour (3), les blocs réels sont les identités et le bloc $B$ de taille deux. Dans les deux cas, $f$ est inversible et la limite des puissances est le projecteur sur $\ker(f-I)$ dans la direction $\operatorname{Im}(f-I)$.

# X PC — Première composition de mathématiques 1997 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L'épreuve dure quatre heures et se compose de quatre parties. Elle étudie les solutions réelles de $y''+qy=0$ pour un coefficient $q$ continu. Les signes « positif » et « négatif » s'entendent au sens large. La convexité traite le cas où $q\le 0$. Le wronskien et la translation d'une période gouvernent l'étude du cas pair et périodique. La dernière partie porte sur les zéros des solutions.

On utilise l'existence et l'unicité admises dans l'énoncé pour toute donnée de Cauchy. L'équation montre que toute solution est de classe $\mathcal C^2$. On désigne par $S$ l'espace vectoriel réel des solutions.

## Première partie

### Q1

#### Solution

Pour $t\in[t_1,t_2]$, on écrit $t=(1-\lambda)t_1+\lambda t_2$ avec $\lambda\in[0,1]$. Par convexité,

$$
f(t)\le (1-\lambda)f(t_1)+\lambda f(t_2).
$$

Le membre de droite est nul. Comme $f(t)\ge 0$, **la fonction $f$ est nulle sur $[t_1,t_2]$.**

### Q2

#### Solution

Soient $c<s<t$. Le point $s$ est une combinaison convexe de $c$ et $t$. L'inégalité de convexité donne

$$
f(s)-f(c)\le \frac{s-c}{t-c}\bigl(f(t)-f(c)\bigr).
$$

Ainsi $\varphi(s)\le\varphi(t)$. Si $M$ est un majorant de $f$ sur $[c,+\infty[$, alors

$$
\varphi(t)\le \frac{M-f(c)}{t-c}.
$$

Fixons $s>c$. On fait tendre $t$ vers $+\infty$ dans la majoration de $\varphi(s)$ par le membre de droite. On obtient $\varphi(s)\le 0$.

La fonction $\varphi$ est croissante et majorée par zéro. **Elle admet donc en $+\infty$ une limite réelle inférieure ou égale à zéro.**

Soient $c\le x<t$. Puisque $f$ reste convexe et majorée sur $[x,+\infty[$, on applique la même majoration des pentes avec $x$ pour origine. On obtient $(f(t)-f(x))/(t-x)\le 0$.

**La fonction $f$ est décroissante sur $[c,+\infty[$.**

### Q3

#### Solution

Soit $f$ convexe et majorée sur $\mathbb R$. La Q2, appliquée sur toutes les demi-droites $[c,+\infty[$, montre que $f$ est décroissante sur $\mathbb R$.

La fonction $t\mapsto f(-t)$ est aussi convexe et majorée sur $\mathbb R$, donc décroissante. Par conséquent $f$ est croissante et décroissante. **Elle est constante.**

## Deuxième partie

Dans cette partie, $q\le 0$ et $q$ est non identiquement nulle.

### Q4

#### Solution

Pour toute solution $y$, on a

$$
(y^2)''(t)=2\bigl(y'(t)^2-q(t)y(t)^2\bigr).
$$

Les deux termes entre parenthèses sont positifs ou nuls, donc **$y^2$ est convexe sur $\mathbb R$.**

### Q5

#### Solution

Si $y$ possède deux zéros distincts $t_1<t_2$, il en va de même pour la fonction positive et convexe $y^2$. La Q1 montre que $y^2$ et donc $y$ s'annulent sur $[t_1,t_2]$.

En un point intérieur, $y$ et $y'$ sont nulles. L'unicité du problème de Cauchy donne **$y\equiv 0$ sur $\mathbb R$.**

### Q6

#### Solution

Si $y$ est bornée, alors $y^2$ est convexe et majorée sur $\mathbb R$. Elle est donc constante d'après la Q3. Choisissons $t_*$ tel que $q(t_*)<0$. Comme $(y^2)''(t_*)=0$, la Q4 donne

$$
y'(t_*)^2+(-q(t_*))y(t_*)^2=0.
$$

On obtient $y(t_*)=0$, donc la constante $y^2$ est nulle. **La seule solution bornée est la solution nulle.**

### Q7

#### Solution

**a)** La fonction $y^2$ est convexe et sa dérivée en zéro est nulle. Elle est au-dessus de sa tangente horizontale en zéro, donc $y(t)^2\ge y_0^2$ pour tout $t$.

Comme $y_0>0$, cette borne exclut tout zéro de $y$. Par continuité, $y$ garde le signe de $y(0)$. La borne suivante vaut donc pour tout réel $t$.

$$
\boxed{y(t)\ge y_0.}
$$

L'équation donne alors $y''=-qy\ge 0$ et **$y$ est convexe.**

**b)** L'équation à coefficient constant a pour solutions les combinaisons linéaires de $e^{\omega t}$ et $e^{-\omega t}$. Les deux conditions initiales donnent

$$
\boxed{Y(t)=y_0\cosh(\omega t).}
$$

Posons $w=y-Y$ et $g=(-q-\omega^2)y$. D'après a) et l'hypothèse sur $q$, $g\ge 0$. On a $w(0)=w'(0)=0$ et

$$
w''-\omega^2w=g.
$$

Pour $h=w'-\omega w$, on a $h(0)=0$ et

$$
(e^{\omega t}h(t))'=e^{\omega t}g(t).
$$

Le membre de droite est positif ou nul, donc $h(t)\ge 0$ pour $t\ge 0$. Comme

$$
(e^{-\omega t}w(t))'=e^{-\omega t}h(t),
$$

on obtient $w(t)\ge 0$ pour $t\ge 0$.

La fonction $t\mapsto w(-t)$ satisfait la même équation avec second membre $t\mapsto g(-t)\ge 0$ et données initiales nulles. Le même argument donne $w(t)\ge 0$ pour $t\le 0$.

On obtient la comparaison sur toute la droite.

$$
\boxed{y(t)\ge y_0\cosh(\omega t).}
$$

## Troisième partie

### Q8

#### Solution

Pour deux solutions $y,z$, posons $W(y,z)=yz'-y'z$. En dérivant,

$$
W(y,z)'=yz''-y''z.
$$

L'équation donne $z''=-qz$ et $y''=-qy$. Les deux termes se compensent, donc $W(y,z)'=0$. **Le wronskien $W(y,z)$ est constant.**

### Q9

#### Solution

Pour toute solution $y$, la combinaison $y(0)y_1+y'(0)y_2$ a les mêmes données initiales que $y$ en zéro. Elle lui est donc égale.

De plus, la combinaison $a y_1+b y_2$ a pour valeur $a$ et pour dérivée $b$ en zéro. **La famille $(y_1,y_2)$ est une base de $S$.**

La Q8 permet de calculer $W(y_1,y_2)$ en zéro. Les conditions initiales donnent

$$
\boxed{W(y_1,y_2)=1.}
$$

Un zéro commun annulerait le wronskien. **Les fonctions $y_1$ et $y_2$ n'ont aucun zéro commun.**

### Q10

#### Solution

Si $q$ est paire, la fonction $t\mapsto y(-t)$ est solution dès que $y$ l'est. Ses données initiales à l'origine sont $(y(0),-y'(0))$.

Pour $y_1$, ces données coïncident avec celles de $y_1$. Pour $y_2$, elles coïncident avec celles de $-y_2$. Par unicité, **$y_1$ est paire et $y_2$ est impaire.**

### Q11

#### Solution

**a)** La translation $\mu$ définie par $(\mu y)(t)=y(t+\pi)$ est linéaire. Par périodicité de $q$,

$$
(\mu y)''(t)+q(t)(\mu y)(t)=y''(t+\pi)+q(t+\pi)y(t+\pi).
$$

Le membre de droite est nul pour $y\in S$. **Ainsi $\mu$ est un endomorphisme de $S$.**

**b)** La translation par $-\pi$ préserve également $S$, puisque $q(t-\pi)=q(t)$. La composition dans les deux ordres est $\operatorname{Id}_S$, donc **$\mu$ est inversible** et

$$
\boxed{(\mu^{-1}y)(t)=y(t-\pi).}
$$

**c)** Les coordonnées de $\mu y_j$ sont sa valeur et sa dérivée en zéro, d'après la Q9. Ainsi

$$
\boxed{M=\begin{pmatrix}
y_1(\pi)&y_2(\pi)\\
y_1'(\pi)&y_2'(\pi)
\end{pmatrix}.}
$$

Son déterminant est le wronskien $W(y_1,y_2)$ évalué en $\pi$, donc $\det M=1$. La formule d'inversion d'une matrice de taille deux donne

$$
\boxed{M^{-1}=\begin{pmatrix}
y_2'(\pi)&-y_2(\pi)\\
-y_1'(\pi)&y_1(\pi)
\end{pmatrix}.}
$$

**d)** En appliquant le calcul des coordonnées à la translation par $-\pi$, on obtient

$$
\boxed{M^{-1}=\begin{pmatrix}
y_1(-\pi)&y_2(-\pi)\\
y_1'(-\pi)&y_2'(-\pi)
\end{pmatrix}.}
$$

### Q12

#### Solution

**a)** Les deux expressions de l'entrée supérieure gauche de $M^{-1}$ donnent $y_2'(\pi)=y_1(-\pi)$. Par parité de $y_1$, on en déduit

$$
\boxed{y_2'(\pi)=y_1(\pi).}
$$

Ce sont les deux coefficients diagonaux de $M$.

**b)** Dans la suite de cette partie, $q$ est paire et $\pi$-périodique. On note $\alpha$ la valeur commune des coefficients diagonaux. La trace de $M$ vaut $2\alpha$ et son déterminant vaut $1$. Par conséquent,

$$
\boxed{\chi_\mu(X)=X^2-2\alpha X+1.}
$$

### Q13

#### Solution

**a)** Pour $|\alpha|>1$, le polynôme caractéristique possède deux racines réelles distinctes, de produit $1$. On les note $\lambda_1,\lambda_2$ avec $|\lambda_1|>1$ et $|\lambda_2|<1$. Chacune possède un vecteur propre non nul, et les deux vecteurs propres forment une base de $S$.

Soit $u$ l'un de ces vecteurs et $\lambda$ sa valeur propre. Pour tout $t$ et tout entier relatif $n$, l'itération de la relation propre donne

$$
u(t+n\pi)=\lambda^n u(t).
$$

Fixons $t$ tel que $u(t)\ne 0$.

Si $|\lambda|>1$, les valeurs obtenues sont de module arbitrairement grand lorsque $n$ tend vers $+\infty$. Si $|\lambda|<1$, on obtient le même résultat lorsque $n$ tend vers $-\infty$. **Les deux vecteurs propres sont des solutions non bornées.**

**b)** Soit $y$ une solution bornée. Écrivons $y=a u_1+b u_2$ dans la base propre associée à $\lambda_1,\lambda_2$. La fonction $\mu y$ est bornée, donc la fonction suivante l'est aussi

$$
\mu y-\lambda_2 y=a(\lambda_1-\lambda_2)u_1.
$$

Il s'ensuit que $a=0$, puis $b=0$ puisque $u_2$ est non bornée. **La seule solution bornée est la solution nulle.**

### Q14

#### Solution

**a)** Pour $\alpha=1$, le polynôme caractéristique s'annule en $1$. Un vecteur propre $u$ associé vérifie $\mu u=u$. **La fonction $u$ est périodique de période $\pi$.**

**b)** Pour $\alpha=-1$, le polynôme caractéristique s'annule en $-1$. Un vecteur propre $u$ associé vérifie $u(t+\pi)=-u(t)$.

Une seconde translation donne $u(t+2\pi)=u(t)$. **La fonction $u$ est périodique de période $2\pi$.**

### Q15

#### Solution

**a)** Supposons $|\alpha|<1$ et posons $\beta=\sqrt{1-\alpha^2}$. Notons $b$ le coefficient supérieur droit de $M$ et $c$ son coefficient inférieur gauche. Le déterminant donne

$$
bc=-\beta^2.
$$

En particulier, $c\ne 0$. Les fonctions $u_1=y_1$ et $u_2=(c/\beta)y_2$ forment donc une base. En utilisant les colonnes de $M$, on obtient

$$
\mu u_1=\alpha u_1+\beta u_2.
$$

$$
\mu u_2=-\beta u_1+\alpha u_2.
$$

Ainsi

$$
\boxed{\operatorname{Mat}_{(u_1,u_2)}(\mu)=
\begin{pmatrix}
\alpha&-\beta\\
\beta&\alpha
\end{pmatrix}.}
$$

C'est la matrice de la rotation d'angle $\arccos\alpha$, puisque $\beta>0$ et $\alpha^2+\beta^2=1$. Les deux relations de translation donnent

$$
u_1(t+\pi)^2+u_2(t+\pi)^2=u_1(t)^2+u_2(t)^2.
$$

La somme des carrés est continue et $\pi$-périodique, donc bornée sur $\mathbb R$ par son maximum sur $[0,\pi]$. **Les fonctions $u_1,u_2$ et toutes leurs combinaisons linéaires sont bornées.**

**b)** Posons $r=\sqrt{y_1^2+y_2^2}$. La Q9 donne $r(t)>0$. Comme $y_1$ et $y_2$ sont bornées, leur somme de carrés est majorée. Soit $B>0$ un majorant de $r$. Alors

$$
\boxed{\frac{1}{r(t)^2}\ge\frac{1}{B^2}.}
$$

Si $F$ est une primitive de $1/r^2$, alors, pour $t\ge 0$,

$$
F(t)-F(0)\ge\frac{t}{B^2}.
$$

**Aucune de ces primitives n'est majorée sur $[0,+\infty[$.**

**c)** Supposons $y_1$ sans zéro strictement positif. Comme $y_1(0)=1$, la fonction $A=\arctan(y_2/y_1)$ est définie sur $[0,+\infty[$. La règle de dérivation du quotient et de l'arctangente donne

$$
A'(t)=\frac{W(y_1,y_2)(t)}{y_1(t)^2+y_2(t)^2}.
$$

Ainsi $A'=1/r^2$, ce qui contredit la bornitude de l'arctangente d'après b). **Il existe un zéro strictement positif de $y_1$.** Par parité, son opposé est un second zéro distinct.

## Quatrième partie

### Q16

#### Solution

**a)** Si $y(a)=y'(a)=0$, l'unicité donne la solution nulle. Ainsi $y'(a)\ne 0$. Comme

$$
\lim_{t\to a}\frac{y(t)}{t-a}=y'(a),
$$

le quotient reste non nul au voisinage de $a$, pour $t\ne a$. **Le zéro $a$ est isolé.**

**b)** D'après a), on peut choisir $\delta>0$ tel que $y$ ne s'annule pas sur $]a,a+\delta]$. On choisit $\delta$ assez petit pour avoir $a+\delta<a'$.

L'ensemble des zéros de $y$ dans $[a+\delta,a']$ est compact et non vide. Son minimum $b$ est **le premier zéro strictement après $a$.**

**c)** Quitte à remplacer $y$ par son opposée, on a $y>0$ sur $]a,b[$. La simplicité des zéros et le signe intérieur de $y$ donnent $y'(a)>0$ et $y'(b)<0$.

Si $z$ ne s'annulait pas sur $[a,b]$, ses valeurs aux extrémités auraient le même signe strict. Or

$$
W(y,z)(a)=-y'(a)z(a).
$$

$$
W(y,z)(b)=-y'(b)z(b).
$$

Ces deux valeurs seraient de signes opposés, en contradiction avec la Q8. **La fonction $z$ a au moins un zéro dans $[a,b]$.**

### Q17

#### Solution

Les zéros de $y_1$ sont arbitrairement grands. En effet, s'il existait une demi-droite $[A,+\infty[$ dépourvue de zéros de $y_1$, le calcul de la Q15c donnerait sur cette demi-droite

$$
\frac{\mathrm d}{\mathrm dt}\arctan\!\left(\frac{y_2(t)}{y_1(t)}\right)=\frac{1}{r(t)^2}.
$$

La borne inférieure $1/B^2>0$ de la Q15b imposerait alors une croissance au moins linéaire à cette arctangente, ce qui est impossible puisque l'arctangente est bornée.

En partant d'un zéro de $y_1$, la Q16b permet de définir de proche en proche une suite strictement croissante $(a_n)_{n\ge 0}$ de zéros consécutifs. Pour toute solution $z$, la Q16c fournit un zéro de $z$ dans chacun des intervalles $[a_{2n},a_{2n+1}]$. Ils sont deux à deux disjoints. **Toute solution possède donc une infinité de zéros.**

### Q18

#### Solution

Supposons qu'il existe une solution $y$ qui ne s'annule pas sur une demi-droite $[A,+\infty[$. Quitte à remplacer $y$ par $-y$, on a $y>0$ sur cette demi-droite.

La fonction $-y$ y est majorée par zéro et convexe car $(-y)''=qy\ge 0$. D'après la Q2, $-y$ est décroissante.

Ainsi $y(t)\ge y(A)>0$ et $y'(t)\ge 0$ pour $t\ge A$.

Posons

$$
I=\int_A^{A+\pi}q(s)\,\mathrm ds.
$$

La fonction $q$ est continue, positive et non identiquement nulle. Sa périodicité implique $I>0$. Sur $[A,A+n\pi]$, l'intégrale de $q$ vaut $nI$. Pour tout entier $n\ge 1$, l'équation donne

$$
y'(A+n\pi)-y'(A)=-\int_A^{A+n\pi}q(s)y(s)\,\mathrm ds.
$$

Par conséquent,

$$
y'(A+n\pi)\le y'(A)-ny(A)I.
$$

Pour $n$ assez grand, le membre de droite est strictement négatif, ce qui contredit $y'\ge 0$. **Toute solution a donc des zéros arbitrairement grands, et en particulier une infinité de zéros.**

## Bilan

Pour $q\le 0$ et $q$ non identiquement nulle, une solution non nulle est non bornée et possède au plus un zéro.

Pour $q$ paire et $\pi$-périodique, le coefficient diagonal commun $\alpha$ de la matrice de translation distingue trois régimes.

- Si $|\alpha|>1$, seule la solution nulle est bornée.
- Si $\alpha=\pm1$, il existe une solution non nulle de période $\pi$ ou $2\pi$ selon le signe.
- Si $|\alpha|<1$, toutes les solutions sont bornées et ont une infinité de zéros.

Enfin, la positivité et la périodicité de $q$, avec $q$ non identiquement nulle, suffisent à assurer une infinité de zéros à toute solution.

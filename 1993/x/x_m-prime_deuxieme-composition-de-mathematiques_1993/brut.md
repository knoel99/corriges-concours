# X M prime — Deuxième composition de mathématiques 1993 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures comporte quatorze questions réparties en deux parties indépendantes. La partie I reconstruit une courbe plane à partir de sa courbure euclidienne. La partie II normalise le paramètre à l'aide d'un déterminant, puis étudie la courbure associée et son invariance par les transformations affines de déterminant un. On note $v\wedge w$ le déterminant des vecteurs $v$ et $w$ dans la base canonique.

## Partie I

### Q1

#### Solution

Dans le plan complexe, $R$ agit par multiplication par $i$. Posons

$$
\theta(t)=\int_{t^0}^{t}\gamma(u)\,du.
$$

Comme $\gamma$ est continue, $\theta$ est de classe $C^1$ et sa dérivée est $\gamma$. Pour toute solution, la dérivée de $e^{-i\theta(t)}\tau(t)$ est nulle. Comme $I$ est un intervalle, ce produit est constant et sa valeur en $t^0$ est $\tau^0$. La fonction ainsi imposée est de classe $C^1$ et vérifie par dérivation l'équation et la condition initiale. L'unique solution est donc, en notation complexe,

$$
\boxed{\tau(t)=e^{i\theta(t)}\tau^0.}
$$

### Q2

#### Solution

Le facteur $e^{i\theta(t)}$ est de module un et $\tau^0$ est unitaire. Par conséquent,

$$
\boxed{\|\tau(t)\|=1.}
$$

### Q3

#### Solution

La définition intégrale de $x$ donne $x'=\tau$. La vitesse est unitaire, donc $t$ est une abscisse curviligne à une constante près et $\tau$ est le vecteur tangent unitaire. Par définition, la courbure orientée est le coefficient de $R\tau$ dans la dérivée de $\tau$ par rapport à l'abscisse curviligne croissante. L'équation de Q1 donne

$$
\boxed{C(t)=\gamma(t).}
$$

Comme $\gamma$ est positive, la courbure non signée a la même valeur.

### Q4

#### Solution

Avec $\gamma(t)=1/t$ et $t^0=1$, l'angle de rotation est $\ln t$. Puisque $\tau^0$ a pour affixe $1$,

$$
\boxed{\tau(t)=\begin{pmatrix}\cos(\ln t)\\ \sin(\ln t)\end{pmatrix}.}
$$

L'affixe $z$ de $x$ s'obtient en intégrant $e^{i\ln t}$. Une primitive de cette fonction sur $]0,+\infty[$ est $t e^{i\ln t}/(1+i)$. La condition $x(1)=0$ donne

$$
\boxed{z(t)=\frac{t e^{i\ln t}-1}{1+i}.}
$$

Posons $z_*=-1/(1+i)$. Alors

$$
z(t)-z_*=\frac{t}{\sqrt{2}}e^{i(\ln t-\pi/4)}.
$$

Dans les coordonnées polaires de pôle $z_*$, on peut prendre l'angle continu $\alpha=\ln t-\pi/4$. Le rayon vérifie

$$
r=\frac{e^{\alpha+\pi/4}}{\sqrt{2}}.
$$

**La courbe est une spirale logarithmique de pôle $(-1/2,1/2)$.**

## Partie II

La relation $(\mathcal R)$ de l'énoncé est $x'\wedge x''=1$.

### Q5

#### Solution

Écrivons $X=x\circ\varphi^{-1}$, donc $x=X\circ\varphi$. La règle de dérivation des fonctions composées donne

$$
x'(t)=\varphi'(t)X'(\varphi(t)).
$$

$$
x''(t)=\varphi'(t)^2 X''(\varphi(t))+\varphi''(t)X'(\varphi(t)).
$$

Par bilinéarité et alternance du déterminant,

$$
x'(t)\wedge x''(t)=\varphi'(t)^3\,(X'\wedge X'')(\varphi(t)).
$$

Les deux déterminants valent un, donc $\varphi'(t)^3=1$. Il s'ensuit que $\varphi'$ vaut un partout. Les changements de paramètre admissibles sont **exactement les translations** de $I$ sur $J$,

$$
\boxed{\varphi(t)=t+k.}
$$

En effet, toute translation conserve le déterminant d'après la formule précédente.

### Q6

#### Solution

Posons $D=x'\wedge x''$. La fonction $D$ est de classe $C^1$ et strictement positive. Pour $t_0\in I$ et $u_0\in\mathbb R$, prenons

$$
\boxed{\varphi(t)=u_0+\int_{t_0}^{t}D(v)^{1/3}\,dv.}
$$

Cette fonction est de classe $C^2$ et sa dérivée est strictement positive. Elle définit donc un difféomorphisme de classe $C^2$ sur l'intervalle $J=\varphi(I)$. La formule de Q5, qui vaut dès la classe $C^2$, donne pour $X=x\circ\varphi^{-1}$

$$
(X'\wedge X'')(\varphi(t))=\frac{D(t)}{\varphi'(t)^3}.
$$

Le quotient vaut un par construction. **La courbe reparamétrée vérifie $(\mathcal R)$.**

### Q7

#### Solution

En dérivant $(\mathcal R)$, on obtient $x'\wedge x'''=0$. Puisque $(x',x'')$ est une base, il existe un scalaire $\lambda(t)$ tel que $x'''(t)=\lambda(t)x'(t)$. En prenant le déterminant avec $x''(t)$ en première colonne, on obtient $\chi(t)=-\lambda(t)$, où $\chi=x''\wedge x'''$. Ainsi,

$$
\boxed{x'''(t)=-\chi(t)x'(t).}
$$

### Q8

#### Solution

Toute solution doit vérifier, d'après Q7, le problème de Cauchy suivant pour $y=x'$,

$$
y''(t)+\rho(t)y(t)=0,
$$

avec $y(t^0)=b$ et $y'(t^0)=c$. Le théorème de Cauchy linéaire s'applique aux deux composantes, car $\rho$ est continue sur $I$. Il fournit une unique solution $y$ de classe $C^2$ sur $I$. Définissons

$$
x(t)=a+\int_{t^0}^t y(v)\,dv.
$$

Cette fonction est de classe $C^3$ et satisfait les trois conditions initiales. Comme $y''$ est colinéaire à $y$, la dérivée de $y\wedge y'$ est nulle. La valeur initiale est $b\wedge c=1$, donc $x'\wedge x''=1$. Enfin,

$$
x''\wedge x'''=y'\wedge(-\rho y).
$$

Ce dernier déterminant vaut $\rho$, car $y\wedge y'=1$. **La primitive de $y$ prenant la valeur $a$ en $t^0$ est l'unique courbe cherchée.**

### Q9

#### Solution

Ici, chaque composante de $y=x'$ vérifie

$$
y''(t)=\frac{6}{t^2}y(t).
$$

L'essai scalaire $t^m$ donne $m(m-1)=6$, de racines $3$ et $-2$. En notation vectorielle, toute solution s'écrit $y(t)=p\,t^3+q\,t^{-2}$ pour des vecteurs constants $p,q$, puisque ces deux puissances ont des couples de données initiales indépendants en $1$. Les conditions donnent $p+q=b$ et $3p-2q=c$, d'où

$$
p=\frac{c+2b}{5}.
$$

$$
q=\frac{3b-c}{5}.
$$

Avec les valeurs de l'énoncé, $p$ a pour composantes $(1/5,0)$ et $q$ a pour composantes $(0,-1)$. En intégrant à partir de $1$ et en imposant $x(1)=a$, on trouve

$$
\boxed{x(t)=\begin{pmatrix}t^4/20\\ 1/t\end{pmatrix}.}
$$

### Q10

#### Solution

Fixons $t^0\in\mathbb R$ et posons $h=t-t^0$. Écrivons $a=x(t^0)$, $b=x'(t^0)$ et $c=x''(t^0)$. Comme $b\wedge c=1$, les vecteurs $b,c$ forment une base. On résout $y''+\chi y=0$ pour $y=x'$ avec les données $b,c$, puis on intègre.

**Si $\chi>0$**, posons $\omega=\sqrt{\chi}$. La solution, avec sa position initiale, est

$$
x(t)=a+\frac{\sin(\omega h)}{\omega}b+\frac{1-\cos(\omega h)}{\omega^2}c.
$$

Dans le repère d'origine $a+c/\omega^2$ et de base $(b/\omega,c/\omega^2)$, les coordonnées $\sin(\omega h)$ et $-\cos(\omega h)$ parcourent le cercle unité lorsque $h$ varie dans $\mathbb R$. **La courbe parcourt périodiquement une ellipse entière.**

**Si $\chi=0$**, la vitesse vaut $b+hc$, donc

$$
x(t)=a+hb+\frac{h^2}{2}c.
$$

Dans le repère $(a;b,c)$, les coordonnées $(\xi,\eta)$ vérifient $\eta=\xi^2/2$ et $\xi$ parcourt $\mathbb R$. **La courbe est une parabole entière.**

**Si $\chi<0$**, posons $\omega=\sqrt{-\chi}$. On obtient

$$
x(t)=a+\frac{\sinh(\omega h)}{\omega}b+\frac{\cosh(\omega h)-1}{\omega^2}c.
$$

Dans le repère d'origine $a-c/\omega^2$ et de base $(b/\omega,c/\omega^2)$, les coordonnées sont $\xi=\sinh(\omega h)$ et $\eta=\cosh(\omega h)$. Elles vérifient $\eta^2-\xi^2=1$ et $\eta>0$. Puisque $\xi$ parcourt $\mathbb R$, **la courbe décrit exactement une branche d'hyperbole entière.**

### Q11

#### Solution

Notons $(U,V)$ l'application $z\mapsto Uz+V$. La composition et l'inversion donnent

$$
\boxed{(U,V)\circ(W,Z)=(UW,UZ+V).}
$$

$$
\boxed{(U,V)^{-1}=(U^{-1},-U^{-1}V).}
$$

Comme $\det U$ et $\det W$ valent un, $\det(UW)$ et $\det(U^{-1})$ valent également un. L'identité est $(\mathrm{Id}_E,0)$ et la composition est associative. **L'ensemble $G$ est un groupe pour la composition.**

### Q12

#### Solution

Pour $F=(U,V)\in G$, la courbe $X=F\circ x$ est de classe $C^3$ et $X^{(j)}=Ux^{(j)}$ pour $j\in\{1,2,3\}$. Pour deux vecteurs $v,w$, on a

$$
(Uv)\wedge(Uw)=(\det U)(v\wedge w).
$$

Puisque $\det U=1$, on en déduit

$$
\boxed{X'\wedge X''=1.}
$$

$$
\boxed{\chi_X=\chi_x.}
$$

### Q13

#### Solution

Choisissons $t^0\in I$. Il existe une unique application linéaire $U$ envoyant la base $(x'(t^0),x''(t^0))$ sur la base $(X'(t^0),X''(t^0))$. Les deux bases ont pour déterminant un, donc $\det U=1$. Posons

$$
\boxed{F(z)=X(t^0)+U\bigl(z-x(t^0)\bigr).}
$$

Cette transformation est dans $G$. Par construction, $F\circ x$ et $X$ ont en $t^0$ mêmes valeurs et mêmes dérivées d'ordres un et deux. Par Q12, elles ont aussi la même fonction $\chi$ et vérifient $(\mathcal R)$. L'unicité de Q8 donne **$X=F\circ x$ sur $I$**.

### Q14

#### Solution

Posons $h=t-t^0$ et $\chi^0=\chi(t^0)$. Comme $x$ est de classe $C^4$, $\chi$ est de classe $C^1$ et l'équation de Q7 donne

$$
x^{(4)}=-\chi'x'-\chi x''.
$$

Notons $u=\bar x_1(t)-\bar x_1(t^0)$ et $v=\bar x_2(t)-\bar x_2(t^0)$. Dans la base $(x'(t^0),x''(t^0))$, la formule de Taylor-Young donne

$$
u=h-\frac{\chi^0}{6}h^3+o(h^3).
$$

$$
v=\frac{h^2}{2}-\frac{\chi^0}{24}h^4+o(h^4).
$$

La dérivée de $\bar x_1$ vaut un en $t^0$, donc $\bar x_1$ est localement inversible. Comme $h\sim u$, on obtient en réarrangeant le premier développement

$$
h=u+\frac{\chi^0}{6}u^3+o(u^3).
$$

Ainsi $h^2=u^2+\chi^0u^4/3+o(u^4)$ et $h^4=u^4+o(u^4)$. En reportant dans le développement de $v$, il vient

$$
\boxed{\bar x_2(t)=\bar x_2(t^0)+\frac{u^2}{2}+\frac{\chi^0}{8}u^4+o(u^4).}
$$

## Bilan

La courbure euclidienne fixe l'évolution de la tangente unitaire. Avec le paramètre normalisé de la partie II, la fonction $\chi$ fixe l'évolution de la base $(x',x'')$ et détermine la courbe à une transformation de $G$ près.

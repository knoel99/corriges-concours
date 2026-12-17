# X M prime — Deuxième composition de mathématiques 1993 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L'épreuve dure quatre heures. Ses deux parties sont indépendantes et portent sur deux façons de fixer le paramètre d'une courbe plane. La partie I (Q1 à Q4) utilise l'abscisse curviligne usuelle et décrit la rotation de la tangente unitaire. Elle se termine par une identification de courbe à l'aide de l'affixe et des coordonnées polaires. La partie II (Q5 à Q14) normalise le déterminant des deux premières dérivées, reconstruit une courbe à partir d'une fonction de courbure et détermine les transformations affines qui la conservent.

Les principaux outils sont le déterminant, les équations différentielles linéaires et la formule de Taylor-Young. Les Q1 à Q3, Q7, Q11 et Q12 sont courtes. Gardez du temps pour les deux sens du raisonnement en Q8, le lieu exact en Q10 et l'élimination du paramètre en Q14.

On note $v\wedge w$ le déterminant des vecteurs $v$ et $w$ dans la base canonique.

## Partie I

On reconstruit la tangente en accumulant son angle de rotation, puis on intègre la tangente pour obtenir la position.

**Rappel de cours.** Dans le plan identifié à $\mathbb C$, multiplier par $e^{i\theta}$ fait tourner un vecteur d'un angle $\theta$. Pour une courbe régulière, la dérivée de l'abscisse curviligne croissante est la norme du vecteur vitesse. La courbure orientée est la dérivée de l'angle de la tangente unitaire par rapport à cette abscisse.

### Q1

> [!INDICATION]
> Traduisez le quart de tour dans le plan complexe, puis cherchez un facteur multiplicatif qui rende constante une solution.

> [!INDICATION]
> Choisissez ce facteur sous forme exponentielle. Calculez la dérivée du produit et utilisez la donnée en $t^0$.

#### Solution

Dans le plan complexe, $R$ agit par multiplication par $i$. Posons

$$
\theta(t)=\int_{t^0}^{t}\gamma(u)\,du.
$$

Comme $\gamma$ est continue, $\theta$ est de classe $C^1$ et sa dérivée est $\gamma$. Dérivons le produit pour toute solution $\tau$.

$$
\frac{d}{dt}\bigl(e^{-i\theta(t)}\tau(t)\bigr)=e^{-i\theta(t)}\bigl(\tau'(t)-i\gamma(t)\tau(t)\bigr).
$$

L'équation impose l'annulation de cette dérivée. Comme $I$ est un intervalle, ce produit est constant et sa valeur en $t^0$ est $\tau^0$. La fonction ainsi imposée est de classe $C^1$ et vérifie par dérivation l'équation et la condition initiale. L'unique solution est donc, en notation complexe,

$$
\boxed{\tau(t)=e^{i\theta(t)}\tau^0.}
$$

### Q2

> [!INDICATION]
> Prenez le module du produit trouvé en Q1, ou dérivez le carré de la norme en utilisant l'orthogonalité propre au quart de tour.

#### Solution

Le facteur $e^{i\theta(t)}$ est de module un et $\tau^0$ est unitaire. Par conséquent,

$$
\boxed{\|\tau(t)\|=1.}
$$

On peut retrouver cette conservation directement à partir de l'équation différentielle. En dérivant la norme au carré, on obtient

$$
\frac{d}{dt}\|\tau(t)\|^2=2\gamma(t)(\tau(t)\mid R\tau(t)).
$$

Le produit scalaire s'annule puisque $R$ est un quart de tour. La norme est donc constante et l'unité vient de la condition initiale.

### Q3

> [!INDICATION]
> Calculez la vitesse à partir de l'intégrale. Quelle simplification donne sa norme dans la définition de la courbure ?

#### Solution

La définition intégrale de $x$ donne $x'=\tau$. La vitesse est unitaire, donc $t$ est une abscisse curviligne à une constante près et $\tau$ est le vecteur tangent unitaire. Par définition, la courbure orientée est le coefficient de $R\tau$ dans la dérivée de $\tau$ par rapport à l'abscisse curviligne croissante. L'équation de Q1 donne

$$
\boxed{C(t)=\gamma(t).}
$$

Comme $\gamma$ est positive, la courbure non signée a la même valeur.

### Q4

> [!INDICATION]
> Calculez l'angle de rotation en Q1, puis intégrez dans le plan complexe. Cherchez une primitive sous la forme d'une constante multipliée par $t e^{i\ln t}$.

> [!INDICATION]
> Repérez la partie constante de l'affixe obtenue. Prenez le point correspondant pour pôle et reliez le module à un argument continu.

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

Pour lire la position dans la base canonique, on multiplie le numérateur et le dénominateur de l'affixe par $1-i$. On retrouve

$$
x(t)=\frac12\begin{pmatrix}t\bigl(\cos(\ln t)+\sin(\ln t)\bigr)-1\\ t\bigl(\sin(\ln t)-\cos(\ln t)\bigr)+1\end{pmatrix}.
$$

Sur $]0,+\infty[$, l'angle continu parcourt $\mathbb R$. À chaque tour dans le sens des angles croissants, le rayon est multiplié par $e^{2\pi}$.

> [!PIEGE]
> Le pôle se lit dans le terme constant de l'affixe. Ici, c'est la limite de $z(t)$ quand $t$ tend vers zéro.

## Partie II

On cherche un paramètre pour lequel les deux premières dérivées forment une base de déterminant un. Cette base permet ensuite de ramener les données géométriques à une équation différentielle.

**Rappel de cours.** Le déterminant est bilinéaire et alterné. En dimension deux, il est non nul exactement quand les deux vecteurs forment une base. Après application d'un même endomorphisme aux deux vecteurs, le déterminant est multiplié par celui de l'endomorphisme.

La relation $(\mathcal R)$ de l'énoncé est $x'\wedge x''=1$.

### Q5

> [!INDICATION]
> Écrivez l'ancienne courbe comme la composée de la nouvelle avec $\varphi$. Dérivez deux fois avant de prendre le déterminant.

> [!INDICATION]
> Quel terme de la seconde dérivée est parallèle à la première ? Comptez les facteurs $\varphi'$ dans le terme qui reste.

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

> [!INDICATION]
> Reprenez la loi de transformation de Q5. Imposez à la nouvelle courbe la valeur prescrite du déterminant, puis remontez à $\varphi$ en intégrant.

> [!INDICATION]
> Utilisez la stricte positivité pour justifier à la fois la régularité de la dérivée choisie et l'existence d'un inverse.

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

La construction rappelle celle de l'abscisse curviligne euclidienne. Pour la norme de la vitesse, un changement de paramètre croissant fait intervenir la dérivée du changement à la puissance un. Pour le déterminant de la vitesse et de l'accélération, elle intervient à la puissance trois, d'où la racine cubique dans l'intégrande.

> [!PIEGE]
> En Q5, le changement de paramètre est supposé $C^\infty$. En Q6, les hypothèses donnent un déterminant $D$ de classe $C^1$ et donc un changement de paramètre $C^2$. Deux dérivées suffisent pour la relation demandée.

### Q7

> [!INDICATION]
> Dérivez le déterminant constant. Interprétez la relation obtenue sur $x'''$ dans la base $(x',x'')$, puis prenez son déterminant avec $x''$ dans l'ordre indiqué par l'énoncé.

#### Solution

En dérivant $(\mathcal R)$, on obtient $x'\wedge x'''=0$. Puisque $(x',x'')$ est une base, il existe un scalaire $\lambda(t)$ tel que $x'''(t)=\lambda(t)x'(t)$. En prenant le déterminant avec $x''(t)$ en première colonne, on obtient $\chi(t)=-\lambda(t)$, où $\chi=x''\wedge x'''$. Ainsi,

$$
\boxed{x'''(t)=-\chi(t)x'(t).}
$$

> [!PIEGE]
> Le signe vient de l'ordre des colonnes. On passe du déterminant de $(x',x'')$ à celui de $(x'',x')$.

### Q8

> [!INDICATION]
> Utilisez Q7 pour ramener le problème à une équation différentielle linéaire du second ordre en $y=x'$.

> [!INDICATION]
> Dans le sens réciproque, dérivez $y\wedge y'$ pour vérifier que la solution du problème de Cauchy garde le bon déterminant.

#### Solution

Toute solution doit vérifier, d'après Q7, le problème de Cauchy suivant pour $y=x'$,

$$
y''(t)+\rho(t)y(t)=0,
$$

avec $y(t^0)=b$ et $y'(t^0)=c$. Le théorème de Cauchy linéaire s'applique aux deux composantes, car $\rho$ est continue sur $I$. Il fournit une unique solution $y$ de classe $C^2$ sur $I$. Définissons

$$
x(t)=a+\int_{t^0}^t y(v)\,dv.
$$

Cette fonction est de classe $C^3$ et satisfait les trois conditions initiales. Pour vérifier la normalisation, on calcule

$$
(y\wedge y')'=y'\wedge y'+y\wedge y''.
$$

Comme $y''$ est colinéaire à $y$, la dérivée de $y\wedge y'$ est nulle. La valeur initiale est $b\wedge c=1$, donc $x'\wedge x''=1$. Enfin,

$$
x''\wedge x'''=y'\wedge(-\rho y).
$$

Ce dernier déterminant vaut $\rho$, car $y\wedge y'=1$. **La primitive de $y$ prenant la valeur $a$ en $t^0$ est l'unique courbe cherchée.**

> [!METHODE]
> Avec une équation de reconstruction, séparez l'unicité et l'existence. L'équation différentielle est une condition nécessaire pour toute courbe candidate. Pour qu'elle soit suffisante, vérifiez que la solution conserve le déterminant imposé et que les données initiales lui donnent la valeur voulue.

### Q9

> [!INDICATION]
> Essayez des puissances $t^m$ pour l'équation en $y$. La présence du facteur $t^{-2}$ permet de comparer les puissances après dérivation.

> [!INDICATION]
> Imposez d'abord les données de vitesse et d'accélération à cette combinaison de puissances. Fixez la constante de la primitive avec la donnée de position.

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

On peut vérifier directement cette application. La vitesse a pour composantes $t^3/5$ et $-t^{-2}$. Sa dérivée a pour composantes $3t^2/5$ et $2t^{-3}$. Le déterminant de ces deux vecteurs se réduit à $2/5+3/5$. L'équation de la vitesse et Q7 donnent alors la valeur attendue de la courbure affine.

### Q10

> [!INDICATION]
> Résolvez l'équation à coefficients constants pour la vitesse. Les vecteurs vitesse et accélération initiaux forment une base qui permet de lire les coordonnées de la trajectoire.

> [!INDICATION]
> Employez les identités trigonométriques ou hyperboliques pour éliminer $t$. Pour connaître l'image exacte, examinez aussi l'ensemble des valeurs prises par chaque coordonnée.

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

> [!METHODE]
> Après avoir éliminé le paramètre pour identifier la conique, précisez quelle portion est parcourue. Ici, les coordonnées hyperboliques vérifient une condition de signe qui sélectionne une branche.

### Q11

> [!INDICATION]
> Dans une composée de deux transformations affines, identifiez la partie linéaire et l'image de zéro. Pour l'inverse, résolvez $w=Uz+V$ en $z$.

#### Solution

Notons $(U,V)$ l'application $z\mapsto Uz+V$. La composition et l'inversion donnent

$$
\boxed{(U,V)\circ(W,Z)=(UW,UZ+V).}
$$

$$
\boxed{(U,V)^{-1}=(U^{-1},-U^{-1}V).}
$$

Comme $\det U$ et $\det W$ valent un, $\det(UW)$ et $\det(U^{-1})$ valent également un. L'identité est $(\mathrm{Id}_E,0)$ et la composition est associative. **L'ensemble $G$ est un groupe pour la composition.**

> [!PIEGE]
> Dans la composée $(U,V)\circ(W,Z)$, le vecteur $Z$ est transformé par $U$ avant l'ajout de $V$. C'est aussi la présence de la partie linéaire qui impose le facteur $U^{-1}$ dans le vecteur de translation de l'inverse.

### Q12

> [!INDICATION]
> Dérivez $F\circ x$ et appliquez la formule du déterminant de deux vecteurs transformés par le même endomorphisme.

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

> [!INDICATION]
> À un même instant, faites correspondre la position et les deux premières dérivées des courbes. Quelle est la donnée à préserver pour appliquer l'unicité de Q8 ?

> [!INDICATION]
> Construisez d'abord l'application linéaire par son action sur une base. Déterminez ensuite le vecteur de translation.

#### Solution

Choisissons $t^0\in I$. Il existe une unique application linéaire $U$ envoyant la base $(x'(t^0),x''(t^0))$ sur la base $(X'(t^0),X''(t^0))$. Les deux bases ont pour déterminant un, donc $\det U=1$. Posons

$$
\boxed{F(z)=X(t^0)+U\bigl(z-x(t^0)\bigr).}
$$

Cette transformation est dans $G$. Par construction, $F\circ x$ et $X$ ont en $t^0$ mêmes valeurs et mêmes dérivées d'ordres un et deux. Par Q12, elles ont aussi la même fonction $\chi$ et vérifient $(\mathcal R)$. L'unicité de Q8 donne **$X=F\circ x$ sur $I$**.

Le choix de $F$ est de plus unique. Toute transformation qui convient doit, en dérivant $X=F\circ x$ au même instant, envoyer les deux vecteurs de la première base sur ceux de la seconde. Sa partie linéaire est ainsi fixée, puis l'égalité des positions fixe la translation.

### Q14

> [!INDICATION]
> Écrivez les deux développements suivant la base imposée. Dérivez le résultat de Q7 pour identifier la projection d'ordre quatre dans la seconde coordonnée.

> [!INDICATION]
> Centrez l'abscisse en sa valeur en $t^0$ puis exprimez l'incrément de paramètre en fonction de cette abscisse. Demandez-vous jusqu'à quel ordre l'inversion est utile pour développer le terme quadratique.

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

Le terme cubique dans la seconde coordonnée est nul, car $x'''(t^0)$ est porté par le premier vecteur de base. À l'ordre quatre, le terme en $\chi'(t^0)$ est lui aussi porté par ce premier vecteur. Seul le coefficient de $x''(t^0)$ contribue à cet ordre dans $v$.

La dérivée de $\bar x_1$ vaut un en $t^0$, donc $\bar x_1$ est localement inversible. Comme $h\sim u$, on obtient en réarrangeant le premier développement

$$
h=u+\frac{\chi^0}{6}u^3+o(u^3).
$$

Ainsi $h^2=u^2+\chi^0u^4/3+o(u^4)$ et $h^4=u^4+o(u^4)$. En reportant dans le développement de $v$, il vient

$$
\boxed{\bar x_2(t)=\bar x_2(t^0)+\frac{u^2}{2}+\frac{\chi^0}{8}u^4+o(u^4).}
$$

> [!METHODE]
> Pour passer d'une représentation paramétrée à un graphe, inversez d'abord la coordonnée dont la dérivée est non nulle. Ici, connaître l'inverse jusqu'au terme cubique suffit, car la seconde coordonnée centrée démarre au degré deux. Le terme cubique de l'inverse contribue au degré quatre dans le carré.

## Bilan

- En Q1 à Q4, le choix d'un repère qui tourne ramène l'équation de la tangente à la dérivée d'un produit. Dans le plan complexe, on peut ensuite lire le pôle d'une spirale en dégageant la constante de translation.
- En Q5 et Q6, la loi de transformation du déterminant donne à la fois l'unicité du paramètre à translation près et la formule pour le construire. Révisez la dérivation d'une composée et le théorème de la bijection monotone.
- En Q7, Q8 et Q13, la base des dérivées transforme une question géométrique en problème de Cauchy. Le déterminant constant justifie que la base reste utilisable et que la solution reconstruite satisfait la contrainte du problème.
- En Q14, centrez les coordonnées avant d'inverser l'abscisse. Pour obtenir le coefficient d'ordre quatre du graphe, gardez le terme cubique de l'inverse dans le carré.

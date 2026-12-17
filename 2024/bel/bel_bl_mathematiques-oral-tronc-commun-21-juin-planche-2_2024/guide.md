# BEL BL — Mathématiques (oral, tronc commun) — 21 juin, planche 2 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a358d8e7826f89e8d12b61b85290edcd58932a1b#diff-61582ac56106528d1ccced415852e466c8fc60a5c48331b6c7edb8c8b27e71c7) |

## Présentation du sujet

Cette planche de l’oral de mathématiques du concours d’entrée à l’ENS Paris, voie B/L, comporte deux exercices indépendants à présenter dans l’ordre de son choix. La préparation dure 90 minutes et l’interrogation environ 30 minutes. L’énoncé recommande de consacrer 10 à 15 minutes à l’exposé initial, avec un maximum de 15 minutes.

Le premier exercice mobilise la dérivation, les intégrales impropres, la densité normale et les développements limités. Le second porte sur les noyaux, les bases et la projection suivant un supplémentaire. La première question de chaque exercice donne un point d’entrée rapide. La convergence en Q2 de l’exercice 1 et le calcul des bases de l’exercice 2 demandent plus de soin.

Pour l’exposé, préparer le tableau de variations, les identités qui justifient les intégrales et les bases de l’exercice 2. Garder au brouillon le détail des calculs pour l’échange qui suit.

## Exercice 1

**Rappel de cours.** La dérivée de $\exp(g(x))$ est $g'(x)\exp(g(x))$. Pour une intégrale impropre, on étudie la limite d’intégrales à bornes finies. Au voisinage d’une borne impropre, une majoration d’une fonction positive et continue par une fonction intégrable suffit à établir la convergence.

### Q1

> [!INDICATION]
> Dans la dérivée d’une exponentielle composée, repérer le facteur qui en détermine le signe.

> [!INDICATION]
> Mettre le trinôme de l’exposant sous forme canonique pour obtenir les deux limites.

#### Solution

La règle de dérivation d’une fonction composée donne

$$
f'(x)=(1-x)f(x)
$$

Puisque l’exponentielle est strictement positive, le signe de $f'$ est celui de $1-x$. On a $f(1)=\mathrm{e}^{1/2}$.

Pour les limites, la forme canonique est

$$
x-\frac{x^2}{2}=\frac12-\frac{(x-1)^2}{2}
$$

Le carré tend vers $+\infty$ aux deux extrémités de $\mathbb{R}$. L’exposant tend donc vers $-\infty$ et $f$ tend vers $0$ des deux côtés.

| $x$ | $-\infty$ | | $1$ | | $+\infty$ |
| --- | --- | --- | --- | --- | --- |
| $f'(x)$ | | $+$ | $0$ | $-$ | |
| $f(x)$ | $0$ | $\nearrow$ | $\mathrm{e}^{1/2}$ | $\searrow$ | $0$ |

### Q2

> [!INDICATION]
> Réutiliser la dérivée calculée en Q1 pour faire apparaître l’intégrande $xf(x)$.

> [!INDICATION]
> Intégrer d’abord jusqu’à une borne finie. Pour contrôler la convergence, comparer l’exposant de $f$ à $-x$ lorsque $x$ est grand.

#### Solution

Pour $x\geq 4$, on a

$$
x-\frac{x^2}{2}\leq -x
$$

En effet, la différence entre le membre de gauche et celui de droite est $x(4-x)/2$. On a donc $f(x)\leq\mathrm{e}^{-x}$ sur cette demi-droite. La décroissance exponentielle rend le majorant intégrable en $+\infty$. Sur $[0,4]$, la continuité de $f$ donne une intégrale finie. On en déduit la convergence de $\int_0^{+\infty}f(x)\,\mathrm{d}x$.

L’égalité de Q1 s’écrit aussi

$$
xf(x)=f(x)-f'(x)
$$

Pour $R>0$, on intègre cette identité sur $[0,R]$. La contribution de $-f'$ vaut $f(0)-f(R)$ et $f(0)=1$. Ainsi,

$$
\int_0^R xf(x)\,\mathrm{d}x=\int_0^R f(x)\,\mathrm{d}x+1-f(R)
$$

Le membre de droite a une limite finie, car l’intégrale de $f$ converge et $f(R)$ tend vers $0$. Le passage à la limite prouve à la fois la convergence de l’intégrale de $xf(x)$ et l’égalité

$$
\boxed{\int_0^{+\infty}xf(x)\,\mathrm{d}x=1+\int_0^{+\infty}f(x)\,\mathrm{d}x}
$$

> [!PIEGE]
> Une limite nulle à l’infini est compatible avec une intégrale divergente, comme pour $1/x$ sur $[1,+\infty[$. Ici, la comparaison avec l’exponentielle fournit la justification de la convergence.

### Q3

> [!INDICATION]
> Reprendre le carré obtenu en Q1 et choisir la translation qui le centre en zéro.

> [!INDICATION]
> Après translation, reconnaître la forme de la densité de la loi normale centrée réduite.

#### Solution

On pose $y=x-1$, ce qui correspond à $a=-1$ dans le changement de variable suggéré. La translation et la forme canonique de Q1 donnent, pour $A<B$,

$$
\int_A^B f(x)\,\mathrm{d}x=\mathrm{e}^{1/2}\int_{A-1}^{B-1}\mathrm{e}^{-y^2/2}\,\mathrm{d}y
$$

La fonction $y\mapsto \mathrm{e}^{-y^2/2}/\sqrt{2\pi}$ est la densité de la loi normale centrée réduite. Son intégrale vaut $1$, d’où

$$
\int_{-\infty}^{+\infty}\mathrm{e}^{-y^2/2}\,\mathrm{d}y=\sqrt{2\pi}
$$

On peut donc faire tendre la borne inférieure vers $-\infty$ et la borne supérieure vers $+\infty$. Le facteur constant $\mathrm{e}^{1/2}$ donne finalement

$$
\boxed{\int_{-\infty}^{+\infty}f(x)\,\mathrm{d}x=\sqrt{2\pi\mathrm{e}}}
$$

### Q4

> [!INDICATION]
> Composer le développement limité usuel de l’exponentielle avec son argument. Pour le carré de l’argument, calculer aussi le terme de degré trois.

> [!INDICATION]
> Lire l’équation de la tangente dans la partie affine du développement, puis étudier le signe du premier terme de l’écart.

#### Solution

Posons $h=x-x^2/2$. Au voisinage de $0$, le développement limité de l’exponentielle en son argument donne

$$
\exp(h)=1+h+\frac{h^2}{2}+\frac{h^3}{6}+o(h^3)
$$

Le quotient $h/x$ tend vers $1$. Le reste $o(h^3)$ est donc aussi un $o(x^3)$. Les puissances utiles sont

$$
h^2=x^2-x^3+\frac{x^4}{4}
$$

$$
h^3=x^3\left(1-\frac{x}{2}\right)^3
$$

Le terme de degré quatre est négligeable devant $x^3$, et le facteur $(1-x/2)^3$ tend vers $1$.

Les contributions de $h$ et de $h^2/2$ au coefficient de $x^2$ s’annulent. Au degré trois, le terme quadratique de l’exponentielle apporte $-1/2$ et le terme cubique apporte $1/6$. Ainsi,

$$
\boxed{f(x)=1+x-\frac{x^3}{3}+o(x^3)}
$$

La tangente au point $(0,1)$ a pour équation $y=1+x$. Pour déterminer où placer le graphe, on écrit

$$
f(x)-(1+x)=x^3\left(-\frac13+o(1)\right)
$$

Le facteur entre parenthèses reste strictement négatif au voisinage de $0$. D’après Q1, les deux arcs sont croissants. **Au voisinage de $(0,1)$, le graphe est au-dessus de sa tangente pour $x<0$ et au-dessous pour $x>0$.**

En dérivant de nouveau, on obtient

$$
f''(x)=x(x-2)f(x)
$$

Près de $0$, le facteur $x-2$ est négatif et $f$ est positive. La dérivée seconde passe donc du signe positif au signe négatif. **Le point $(0,1)$ est un point d’inflexion, avec un arc convexe à gauche et un arc concave à droite.**

> [!METHODE]
> Après avoir retranché l’équation de la tangente, un premier terme non nul de degré impair fait changer de signe à l’écart. Son coefficient indique quel côté du graphe se situe au-dessus de la tangente.

## Exercice 2

**Rappel de cours.** Le noyau d’une application linéaire est un sous-espace vectoriel. Pour obtenir une base, on vérifie que la famille engendre l’espace et qu’elle est libre. Deux sous-espaces supplémentaires donnent une décomposition unique de chaque vecteur en une composante dans chacun des deux espaces.

### Q1

> [!INDICATION]
> Rassembler les membres de gauche des deux équations dans une application linéaire et interpréter leur annulation simultanée.

#### Solution

On définit $L:\mathbb{R}^4\to\mathbb{R}^2$ par

$$
L(x,y,z,t)=(4x+y-z-t,\,3y-3z+t)
$$

Chaque coordonnée de l’image est une combinaison linéaire des coordonnées de départ, donc $L$ est linéaire. Les deux équations de $G$ disent exactement que l’image est le vecteur nul de $\mathbb{R}^2$. **L’ensemble $G$ est le noyau de $L$, donc un sous-espace vectoriel de $\mathbb{R}^4$.**

### Q2

> [!INDICATION]
> Écrire un vecteur de $F$ à l’aide des deux générateurs et lui appliquer $L$.

> [!INDICATION]
> Calculer séparément les images des générateurs, puis comparer les conditions que les deux coordonnées imposent à leurs coefficients.

#### Solution

En évaluant les deux formes linéaires sur chacun des générateurs, on trouve

$$
L(u_1)=(8-1+3-2,\,-3+9+2)
$$

$$
L(u_2)=(12+1-5,\,3+5)
$$

Ces deux images valent $(8,8)$. Tout vecteur de $F$ s’écrit $au_1+bu_2$, avec $a,b\in\mathbb{R}$. Son image est

$$
L(au_1+bu_2)=8(a+b)(1,1)
$$

Les deux coordonnées s’annulent exactement quand $a+b=0$. La combinaison est alors un multiple de $u_2-u_1$. Réciproquement, tout multiple de cette différence appartient à $F$ et a une image nulle. On peut donc choisir

$$
v=u_2-u_1
$$

$$
v=(1,2,3,3)
$$

Ce vecteur est non nul. **L’intersection $F\cap G$ est la droite vectorielle engendrée par $v$.**

### Q3

> [!INDICATION]
> Pour compléter $v$ dans $F$, essayer l’un des deux générateurs fournis et exprimer l’autre à l’aide de la famille obtenue.

> [!INDICATION]
> Pour $G$, éliminer $t$ en additionnant les deux équations, puis choisir un vecteur dont la première coordonnée est nulle.

#### Solution

Comme $u_1=u_2-v$, la famille $(v,u_2)$ engendre $F$. Ces vecteurs sont indépendants puisque $v$ est non nul, $L(v)=(0,0)$ et $L(u_2)=(8,8)$.

**La famille $(v,u_2)$ est une base de $F$.**

Pour $G$, la somme des équations donne

$$
4x+4y-4z=0
$$

On en tire $z=x+y$. En reportant cette expression dans la deuxième équation, on obtient $t=3x$. Réciproquement, pour tous réels $x$ et $y$, les valeurs ainsi obtenues satisfont les deux équations initiales.

Le choix $x=0$ et $y=1$ donne $g=(0,1,1,0)$. Dans la décomposition d’un vecteur de $G$, on ajuste la première coordonnée avec $v$, puis la deuxième avec $g$.

$$
(x,y,z,t)=xv+(y-2x)g
$$

La famille $(v,g)$ engendre donc $G$. Les deux vecteurs sont non nuls, avec des premières coordonnées respectivement égales à $1$ et $0$. Ils sont donc indépendants. **La famille $(v,g)$ est une base de $G$.**

### Q4

> [!INDICATION]
> Réunir les bases de Q3 en gardant une seule occurrence du vecteur commun. Pour tester la liberté, appliquer $L$ à une relation linéaire.

#### Solution

La réunion des deux bases de Q3 engendre $F+G$. En gardant une seule occurrence de $v$, on obtient la famille génératrice $(v,u_2,g)$.

Soient $a,b,c\in\mathbb{R}$ tels que

$$
av+bu_2+cg=0
$$

Les deux vecteurs de la base de $G$ ont une image nulle par $L$. La relation impose donc

$$
8b(1,1)=(0,0)
$$

On a $b=0$. Comme $(v,g)$ est libre, les deux coefficients restants sont nuls. **La famille $(v,u_2,g)$ est une base de $H$, de dimension $3$.**

### Q5a

> [!INDICATION]
> Identifier la forme linéaire dont $S$ est le noyau et l’évaluer sur le vecteur directeur de $D$.

> [!INDICATION]
> Examiner ce qui se passe pour un multiple de $w$ appartenant à $S$, puis utiliser la somme des dimensions.

#### Solution

On note $\ell$ la forme linéaire définie par

$$
\ell(x,y,z,t)=3x-2y+z+4t
$$

On a $S=\ker\ell$. Comme $\ell(w)=1$, la forme est de rang $1$. Le théorème du rang donne $\dim S=3$.

Si un vecteur appartient à $S\cap D$, il s’écrit $\lambda w$ avec $\ell(\lambda w)=0$. Or la linéarité et la valeur obtenue sur $w$ donnent

$$
\ell(\lambda w)=\lambda
$$

Ainsi, $\lambda=0$ et l’intersection est réduite au vecteur nul. La somme est directe et sa dimension est $3+1$, celle de l’espace ambiant. On conclut

$$
\boxed{\mathbb{R}^4=S\oplus D}
$$

### Q5b

> [!INDICATION]
> Écrire le projeté comme un multiple de $w$. Quel sous-espace doit contenir l’écart entre le vecteur de départ et le projeté ?

> [!INDICATION]
> Appliquer à cet écart la forme linéaire utilisée en Q5a et résoudre l’équation obtenue.

#### Solution

Soit $u=(x,y,z,t)$. La composante suivant $D$ s’écrit $\lambda w$. D’après la décomposition de Q5a, l’écart $u-\lambda w$ appartient à $S$. Pour déterminer $\lambda$, on calcule

$$
\ell(u-\lambda w)=\ell(u)-\lambda
$$

L’annulation de ce membre impose $\lambda=\ell(u)$. Comme $w=(1,1,0,0)$, on obtient

$$
\boxed{p(u)=(3x-2y+z+4t,\,3x-2y+z+4t,\,0,\,0)}
$$

La formule fixe bien $w$ et envoie tout élément de $S$ sur le vecteur nul.

> [!METHODE]
> Pour projeter sur $\operatorname{Vect}(w)$ parallèlement à un hyperplan $\ker\ell$, on impose l’équation de l’hyperplan à $u-\lambda w$. Si $\ell(w)\ne 0$, le coefficient de $w$ est $\ell(u)/\ell(w)$.

## Bilan

- Pour intégrer sur un intervalle non borné, établir la convergence et justifier le passage à la limite. Un carré complété dans l’exposant peut faire apparaître une densité normale.
- Pour tracer près d’une tangente, lire la pente dans le développement limité et étudier le signe du premier terme au-delà de la partie affine.
- Pour construire des bases ou calculer un projeté, utiliser les formes linéaires données. Elles transforment des conditions d’appartenance à un noyau en équations sur les coefficients.

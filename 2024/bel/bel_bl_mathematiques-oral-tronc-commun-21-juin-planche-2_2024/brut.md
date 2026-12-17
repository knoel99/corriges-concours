# BEL BL — Mathématiques (oral, tronc commun) — 21 juin, planche 2 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a358d8e7826f89e8d12b61b85290edcd58932a1b#diff-cff5e98067af2ea0e1c295449d3ab0f367f22ee8a0b6990714385811a33ec47f) |

## Présentation du sujet

Cette planche de l’oral d’entrée à l’ENS Paris, voie B/L, comporte deux exercices indépendants à présenter dans l’ordre de son choix. La préparation dure 90 minutes et l’interrogation environ 30 minutes.

Le premier exercice étudie une exponentielle de trinôme par ses variations, ses intégrales impropres et son développement limité. Le second porte sur l’intersection et la somme de deux sous-espaces de dimension finie, puis sur un projecteur défini par deux supplémentaires.

## Exercice 1

### Q1

#### Solution

La forme canonique de l’exposant est

$$
x-\frac{x^2}{2}=\frac12-\frac{(x-1)^2}{2}
$$

Il tend vers $-\infty$ en $-\infty$ et en $+\infty$. Les deux limites de $f$ valent donc $0$. Par dérivation,

$$
f'(x)=(1-x)f(x)
$$

Comme $f(x)>0$, la dérivée a le signe de $1-x$. On obtient le tableau suivant.

| $x$ | $-\infty$ | | $1$ | | $+\infty$ |
| --- | --- | --- | --- | --- | --- |
| $f'(x)$ | | $+$ | $0$ | $-$ | |
| $f(x)$ | $0$ | $\nearrow$ | $\mathrm{e}^{1/2}$ | $\searrow$ | $0$ |

### Q2

#### Solution

Pour $x\geq 4$, on a

$$
x-\frac{x^2}{2}\leq -x
$$

La fonction $f$ est continue et positive. Elle est majorée sur cette demi-droite par $\mathrm{e}^{-x}$, d’intégrale convergente. Ainsi, $\int_0^{+\infty} f(x)\,\mathrm{d}x$ converge.

D’après Q1,

$$
xf(x)=f(x)-f'(x)
$$

Comme $f(0)=1$, l’intégration sur $[0,R]$ pour $R>0$ donne

$$
\int_0^R xf(x)\,\mathrm{d}x=\int_0^R f(x)\,\mathrm{d}x+1-f(R)
$$

Le membre de droite a une limite finie lorsque $R\to+\infty$ puisque $f(R)\to 0$. L’intégrale de gauche converge donc et

$$
\boxed{\int_0^{+\infty} xf(x)\,\mathrm{d}x=1+\int_0^{+\infty} f(x)\,\mathrm{d}x}
$$

### Q3

#### Solution

La densité de la loi normale centrée réduite est $\mathrm{e}^{-y^2/2}/\sqrt{2\pi}$ et son intégrale sur $\mathbb{R}$ vaut $1$. Avec la forme canonique de Q1, le changement de variable $y=x-1$ donne

$$
\int_{-\infty}^{+\infty} f(x)\,\mathrm{d}x=\mathrm{e}^{1/2}\int_{-\infty}^{+\infty}\mathrm{e}^{-y^2/2}\,\mathrm{d}y
$$

Par conséquent,

$$
\boxed{\int_{-\infty}^{+\infty} f(x)\,\mathrm{d}x=\sqrt{2\pi\mathrm{e}}}
$$

### Q4

#### Solution

Posons $h=x-x^2/2$. Au voisinage de zéro, $h\sim x$. Le reste $o(h^3)$ du développement de l’exponentielle est donc aussi un $o(x^3)$.

$$
\exp(h)=1+h+\frac{h^2}{2}+\frac{h^3}{6}+o(h^3)
$$

En utilisant $h^2=x^2-x^3+o(x^3)$ et $h^3=x^3+o(x^3)$, on obtient

$$
\boxed{f(x)=1+x-\frac{x^3}{3}+o(x^3)}
$$

La tangente en $(0,1)$ a pour équation $y=1+x$. L’écart à la tangente vérifie

$$
f(x)-(1+x)=x^3\left(-\frac13+o(1)\right)
$$

**Au voisinage de $0$, le graphe croissant passe au-dessus de la tangente à gauche et au-dessous à droite.** De plus, en dérivant l’égalité de Q1,

$$
f''(x)=x(x-2)f(x)
$$

Le graphe est donc convexe à gauche de $0$ et concave à sa droite au voisinage de ce point. **Le point $(0,1)$ est un point d’inflexion.**

## Exercice 2

### Q1

#### Solution

L’application $L$ de $\mathbb{R}^4$ dans $\mathbb{R}^2$ définie par

$$
L(x,y,z,t)=(4x+y-z-t,\,3y-3z+t)
$$

est linéaire, car ses deux coordonnées sont des formes linéaires. Comme $G=\ker L$, **$G$ est un sous-espace vectoriel de $\mathbb{R}^4$.**

### Q2

#### Solution

Pour chacun des deux générateurs de $F$, on obtient $L(u_i)=(8,8)$. Pour tous réels $a$ et $b$, la linéarité donne

$$
L(au_1+bu_2)=8(a+b)(1,1)
$$

La combinaison appartient à $G$ exactement lorsque $a+b=0$. Dans ce cas elle s’écrit $b(u_2-u_1)$. Réciproquement, tout multiple de $u_2-u_1$ appartient à $F\cap G$.

Le vecteur $v=u_2-u_1$ a pour coordonnées $(1,2,3,3)$. Il est non nul, donc **$F\cap G$ est la droite vectorielle engendrée par $v$.**

### Q3

#### Solution

La relation $u_1=u_2-v$ montre que $(v,u_2)$ engendre $F$. Ces vecteurs sont indépendants, car $v$ est non nul et seul $u_2$ a une image non nulle par $L$.

**La famille $(v,u_2)$ est une base de $F$.**

La somme des deux équations définissant $G$ donne $z=x+y$. La seconde donne alors $t=3x$. Réciproquement, ces deux conditions entraînent les équations initiales. Posons $g=(0,1,1,0)$, qui appartient donc à $G$. Pour tout $(x,y,z,t)\in G$,

$$
(x,y,z,t)=xv+(y-2x)g
$$

La première coordonnée de $g$ est nulle et celle de $v$ vaut $1$. Les deux vecteurs étant non nuls, ils sont indépendants. **La famille $(v,g)$ est une base de $G$.**

### Q4

#### Solution

Les bases trouvées en Q3 montrent que $(v,u_2,g)$ engendre $H$. Soient $a,b,c\in\mathbb{R}$ tels que $av+bu_2+cg=0$. En appliquant $L$, on obtient

$$
8b(1,1)=(0,0)
$$

Ainsi $b=0$. Puis $a$ et $c$ sont nuls puisque $(v,g)$ est libre. **La famille $(v,u_2,g)$ est une base de $H$.**

### Q5a

#### Solution

Soit $\ell$ la forme linéaire définie par $\ell(x,y,z,t)=3x-2y+z+4t$. On a $S=\ker\ell$. D’après les coordonnées de $w$,

$$
\ell(w)=1
$$

La forme $\ell$ est donc de rang $1$ et le théorème du rang donne $\dim S=3$. Si $\lambda w$ appartient à $S$, alors

$$
\lambda\ell(w)=0
$$

On obtient $\lambda=0$, donc $S\cap D=\{0\}$. Puisque $D$ est de dimension $1$, les dimensions s’additionnent à $4$. On conclut

$$
\boxed{\mathbb{R}^4=S\oplus D}
$$

### Q5b

#### Solution

Soit $u=(x,y,z,t)$. Son projeté s’écrit $\lambda w$, avec $u-\lambda w\in S$.

Comme $\ell(w)=1$, la condition $\ell(u-\lambda w)=0$ donne $\lambda=\ell(u)$. D’où

$$
\boxed{p(u)=(3x-2y+z+4t,\,3x-2y+z+4t,\,0,\,0)}
$$

## Bilan

La dérivée et la mise sous forme canonique de l’exposant fournissent les identités qui ramènent les deux intégrales à des objets connus. Le terme cubique du développement limité détermine la position du graphe par rapport à sa tangente.

En algèbre, appliquer les équations d’un sous-espace aux générateurs de l’autre ramène l’intersection à une condition sur leurs coefficients. Dans la dernière question, l’équation de $S$ détermine de la même façon le coefficient du projeté suivant $w$.

# Bac général Terminale — Mathématiques (spécialité) — Antilles, Guyane jour 2 2026 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/10187b0cf6064151d7be4e84b3bca9ee1dd1704a#diff-ef2b2786461745d9b2cd64b31a398640bf608663ecee89353b43cd6694a901e0) |

## Présentation du sujet

L’épreuve dure quatre heures et comporte quatre exercices obligatoires. Le premier porte sur les probabilités et les suites dans une chaîne de relais. Le deuxième étudie un tétraèdre en géométrie dans l’espace. Le troisième propose quatre affirmations d’analyse à justifier. Le dernier étudie une famille de fonctions à l’aide de dérivées, de primitives et d’une intégrale.

## Exercice 1 (6 points)

## Partie A

### Q1

#### Solution

L’arbre pondéré se complète ainsi, du premier relais au deuxième.

- **Vers $A_1$**, de poids $0{,}96$
  - Vers $A_2$, de poids $0{,}94$.
  - Vers $\overline{A_2}$, de poids $0{,}06$.
- **Vers $\overline{A_1}$**, de poids $0{,}04$
  - Vers $A_2$, de poids $0{,}35$.
  - Vers $\overline{A_2}$, de poids $0{,}65$.

Les poids des branches qui partent d’un même nœud ont pour somme $1$.

### Q2

#### Solution

Les événements $A_1$ et $\overline{A_1}$ forment une partition. D’après la formule des probabilités totales,

$$
\begin{aligned}
P(A_2) &= P(A_1)P_{A_1}(A_2)+P(\overline{A_1})P_{\overline{A_1}}(A_2)\\
       &= 0{,}96\times 0{,}94+0{,}04\times 0{,}35.
\end{aligned}
$$

$$
\boxed{P(A_2)=0{,}9164}
$$

### Q3

#### Solution

En divisant la probabilité du chemin $\overline{A_1}$ puis $A_2$ par celle de $A_2$, on obtient

$$
P_{A_2}(\overline{A_1})=\frac{0{,}04\times 0{,}35}{0{,}9164}.
$$

$$
\boxed{P_{A_2}(\overline{A_1})\approx 0{,}0153}
$$

**Parmi les messages reçus sans erreur au deuxième relais, environ 1,53 % comportaient des erreurs à leur arrivée au premier relais.**

## Partie B

### Q1a

#### Solution

Puisque $X$ suit la loi binomiale de paramètres $50$ et $0{,}04$,

$$
P(X=4)=\binom{50}{4}(0{,}04)^4(0{,}96)^{46}.
$$

$$
\boxed{P(X=4)\approx 0{,}09}
$$

### Q1b

#### Solution

Le complémentaire d’« au moins un test positif » est « aucun test positif ». Ainsi,

$$
P(X\geq 1)=1-(0{,}96)^{50}.
$$

$$
\boxed{P(X\geq 1)\approx 0{,}87}
$$

### Q1c

#### Solution

Pour une variable de loi $\mathcal B(n,p)$, l’espérance vaut $np$ et la variance vaut $np(1-p)$. Ici,

$$
E(X)=50\times 0{,}04.
$$

$$
V(X)=50\times 0{,}04\times 0{,}96.
$$

**L’espérance vaut $2$ et la variance vaut $1{,}92$.**

### Q2a

#### Solution

Par linéarité de l’espérance,

$$
E(M)=\frac{25\times 2}{25}.
$$

L’indépendance des $X_i$ permet d’additionner leurs variances. Le facteur $\frac{1}{25}$ dans la moyenne intervient au carré dans la variance.

$$
V(M)=\frac{25\times 1{,}92}{25^2}.
$$

**On obtient $E(M)=2$ et $V(M)=0{,}0768$.**

### Q2b

#### Solution

Comme $M$ est positive ou nulle, l’événement $M<7$ coïncide avec $-3<M<7$. Cela revient à $|M-2|<5$. L’inégalité de Bienaymé-Tchebychev donne

$$
P(|M-2|\geq 5)\leq\frac{0{,}0768}{5^2}.
$$

En passant à l’événement complémentaire, on en déduit

$$
P(M<7)\geq 1-\frac{0{,}0768}{25}.
$$

La borne vaut $0{,}996928$. **La probabilité demandée est strictement supérieure à $0{,}99$.**

## Partie C

### Q1

#### Solution

Au rang $1$, la relation de récurrence donne

$$
\begin{aligned}
p_2 &= 0{,}59\times 0{,}96+0{,}35\\
    &= 0{,}9164.
\end{aligned}
$$

Ainsi, $p_2\leq p_1$. Supposons $p_{n+1}\leq p_n$ pour un entier $n\geq 1$. En soustrayant les relations de récurrence de rangs $n+1$ et $n$, on trouve

$$
p_{n+2}-p_{n+1}=0{,}59(p_{n+1}-p_n).
$$

Le membre de droite est négatif ou nul, donc $p_{n+2}\leq p_{n+1}$. **Par récurrence, $p_{n+1}\leq p_n$ pour tout entier $n\geq 1$.**

### Q2

#### Solution

La suite $(p_n)$ est décroissante. Chaque $p_n$ étant une probabilité, la suite est minorée par $0$. **Elle est donc convergente.**

### Q3

#### Solution

Soit $\ell$ la limite de $(p_n)$. La suite décalée a la même limite. En passant à la limite dans la relation de récurrence, on obtient

$$
\ell=0{,}59\ell+0{,}35.
$$

$$
0{,}41\ell=0{,}35.
$$

$$
\boxed{\ell=\frac{35}{41}}
$$

## Exercice 2 (5 points)

## Partie A

### Q1a

#### Solution

Comme $A$ est l’origine du repère, $\overrightarrow{AC}$ a pour coordonnées $(\frac94\,;\,3\,;\,0)$. Pour $\overrightarrow{BC}$, on obtient $(-\frac94\,;\,3\,;\,0)$. Dans le repère orthonormé, leurs normes valent toutes deux

$$
\sqrt{\left(\frac94\right)^2+3^2}=\frac{15}{4}.
$$

**Le triangle $ABC$ est donc isocèle en $C$.**

### Q1b

#### Solution

Le milieu $I$ de $[AB]$ a pour coordonnées $(\frac94\,;\,0\,;\,0)$. Le segment $[IC]$ est parallèle à l’axe des ordonnées et $[AB]$ est porté par l’axe des abscisses.

La hauteur issue de $C$ est donc $[CI]$, de longueur $3\,\mathrm m$. Comme $AB=\frac92\,\mathrm m$,

$$
\mathcal A_{ABC}=\frac{1}{2}\times\frac92\times 3\,\mathrm{m}^2.
$$

$$
\boxed{\mathcal A_{ABC}=6{,}75\,\mathrm{m}^2}
$$

### Q2a

#### Solution

Les points $A$, $B$ et $C$ ont une cote nulle. Les deux premiers sont sur l’axe des abscisses et le troisième a pour ordonnée $3$. Les trois points sont donc non alignés et déterminent **le plan d’équation $z=0$**.

### Q2b

#### Solution

La cote de $H$ est nulle, donc ce point appartient au plan $(ABC)$. Les points $D$ et $H$ ont la même abscisse et la même ordonnée.

Ainsi $\overrightarrow{HD}=3\vec k$, vecteur normal au plan d’équation $z=0$. **Le point $H$ est donc le projeté orthogonal de $D$ sur $(ABC)$.**

### Q3

#### Solution

La hauteur relative à la base $ABC$ est $DH=3\,\mathrm m$. Le volume est alors

$$
V=\frac{1}{3}\times\frac{27}{4}\times 3\,\mathrm{m}^3.
$$

$$
\boxed{V=6{,}75\,\mathrm{m}^3}
$$

## Partie B

### Q1a

#### Solution

Le vecteur $\overrightarrow{BC}$ a pour coordonnées $(-\frac94\,;\,3\,;\,0)$. Le vecteur $\overrightarrow{BD}$ a pour coordonnées $(-3\,;\,1\,;\,3)$. Ces deux vecteurs sont non colinéaires, car le premier est non nul de cote nulle et le second a une cote non nulle.

Les produits scalaires avec le vecteur non nul $\vec n$ donnent

$$
\begin{aligned}
\vec n\cdot\overrightarrow{BC} &= -9+9\\
                               &= 0,
\end{aligned}
$$

$$
\begin{aligned}
\vec n\cdot\overrightarrow{BD} &= -12+3+9\\
                               &= 0.
\end{aligned}
$$

**Le vecteur $\vec n$ est normal au plan $(BCD)$.**

### Q1b

#### Solution

Comme $(4\,;\,3\,;\,3)$ sont les coordonnées d’un vecteur normal, le plan admet une équation de la forme $4x+3y+3z+d=0$. En substituant les coordonnées de $B$, on obtient $18+d=0$. On en déduit l’équation

$$
\boxed{4x+3y+3z-18=0}
$$

### Q1c

#### Solution

La droite $\Delta$ passe par $D(\frac32\,;\,1\,;\,3)$ et est dirigée par $\vec n$. Une représentation paramétrique, pour $t\in\mathbb R$, est

$$
\boxed{\begin{cases}
x=\frac32+4t\\
y=1+3t\\
z=3+3t
\end{cases}}
$$

### Q2

#### Solution

À l’intersection avec le plan $z=0$, le paramètre vérifie $3+3t=0$, d’où $t=-1$. En remplaçant dans la représentation de $\Delta$, on trouve **$L(-\frac52\,;\,-2\,;\,0)$**.

### Q3

#### Solution

La droite $(DH)$ est perpendiculaire au plan $(ABC)$, qui contient la droite $(HL)$. Le triangle $DHL$ est donc rectangle en $H$. On a $DH=3\,\mathrm m$ et

$$
HL=\sqrt{(-4)^2+(-3)^2}\,\mathrm m.
$$

On obtient $HL=5\,\mathrm m$. D’après le théorème de Pythagore, $DL=\sqrt{34}\,\mathrm m$. Ainsi,

$$
\cos(\widehat{LDH})=\frac{3}{\sqrt{34}}.
$$

Comme $\sqrt{34}<6$, ce cosinus est strictement supérieur à $\frac12$, qui vaut $\cos(60^\circ)$. Le cosinus étant décroissant sur $[0^\circ\,;\,180^\circ]$, **l’angle $\widehat{LDH}$ est strictement inférieur à $60^\circ$. Le module est adapté aux débutants.**

## Exercice 3 (4 points)

### Q1a

#### Solution

Les solutions de $y'+2y=0$ sont les fonctions $x\mapsto C\mathrm e^{-2x}$ pour $C\in\mathbb R$. La condition $f(0)=1$ donne $C=1$. Alors

$$
\begin{aligned}
f(\ln 2) &= \mathrm e^{-2\ln 2}\\
         &= \frac14.
\end{aligned}
$$

**L’affirmation 1 est fausse**, puisque l’ordonnée annoncée est $\frac12$.

### Q1b

#### Solution

Pour $f(x)=x-\cos x$, on a $f'(x)=1+\sin x$ et $f''(x)=\cos x$. Cette dérivée seconde est négative ou nulle sur $[\frac{\pi}{2}\,;\,\pi]$, donc $f$ y est concave.

En particulier, la tangente en $\pi$ a pour équation $y=x+1$. Pour $x\in[\frac{\pi}{2}\,;\,\pi[$, on a $\cos x>-1$, donc $f(x)<x+1$. **L’affirmation 2 est fausse.**

### Q1c

#### Solution

Pour $x>0$,

$$
\left|\frac{\sin x}{x}\right|\leq \frac1x.
$$

Le membre de droite tend vers $0$ en $+\infty$. Par encadrement,

$$
\lim_{x\to+\infty}f(x)=1.
$$

**L’affirmation 3 est vraie.** La droite d’équation $y=1$ est asymptote horizontale en $+\infty$.

### Q2

#### Solution

Pour tout réel $x$, on a $f'(x)=2-3\mathrm e^{3x}$. En substituant dans le membre de gauche,

$$
\begin{aligned}
f'(x)-3f(x) &= 2-3\mathrm e^{3x}-3(2x-\mathrm e^{3x})\\
            &= 2-6x.
\end{aligned}
$$

**L’affirmation 4 est vraie.**

## Exercice 4 (5 points)

## Partie A — Étude d’un premier cas particulier

### Q1

#### Solution

Comme $F_2'=f_2$, on lit le signe de $f_2$ par rapport à l’axe des abscisses. La courbe $\mathcal C_2$ coupe cet axe deux fois sur l’intervalle donné.

Les intersections ont pour abscisses $a$ et $b$. Le graphique donne environ $0{,}3$ et $2{,}5$ dans cet ordre. La courbe est au-dessus de l’axe entre ces deux points et en dessous de part et d’autre.

**La primitive $F_2$ est décroissante sur $]0\,;\,a]$ et croissante sur $[a\,;\,b]$. Elle est ensuite décroissante sur $[b\,;\,3]$.**

### Q2

#### Solution

Les tangentes à $\mathcal C_2$ ont une pente positive avant le maximum de $f_2$, nulle au maximum et négative ensuite. La **courbe 1** a le signe correspondant, avec un zéro à l’abscisse du maximum.

La courbe $\mathcal C_2$ est concave avant $A$ et convexe après ce point. La **courbe 2** correspond à la dérivée seconde, qui passe du signe négatif au signe positif à l’abscisse de $A$, entre $1$ et $2$.

**La courbe 1 représente $f_2'$ et la courbe 2 représente $f_2''$.**

## Partie B — Étude d’un second cas particulier

### Q1a

#### Solution

Pour $x>0$, la règle de dérivation d’un quotient donne

$$
f_1'(x)=-1+\frac{(1/x)x-(1+\ln x)}{x^2}.
$$

$$
\boxed{f_1'(x)=-1-\frac{\ln x}{x^2}}
$$

### Q1b

#### Solution

Par croissance comparée, $\frac{\ln x}{x}$ tend vers $0$ en $+\infty$. Il en est donc de même de $\frac{\ln x}{x^2}$, produit de ce quotient par $\frac1x$.

$$
\boxed{\lim_{x\to+\infty}f_1'(x)=-1}
$$

### Q2a

#### Solution

Comme $x^3>0$, le signe de $f_1''(x)$ est celui de $2\ln x-1$. Ce terme est négatif avant $\sqrt{\mathrm e}$, nul en ce point et positif après.

**La fonction $f_1'$ est strictement décroissante sur $]0\,;\,\sqrt{\mathrm e}]$ et strictement croissante sur $[\sqrt{\mathrm e}\,;\,+\infty[$.**

En $\sqrt{\mathrm e}$, le logarithme vaut $\frac12$ et le carré vaut $\mathrm e$. Le minimum de $f_1'$ vaut donc

$$
\boxed{f_1'(\sqrt{\mathrm e})=-1-\frac{1}{2\mathrm e}}
$$

### Q2b

#### Solution

En $0^+$, les facteurs $-\ln x$ et $\frac1{x^2}$ divergent tous deux vers l’infini positif. Leur produit tend vers $+\infty$, donc

$$
\boxed{\lim_{x\to 0^+}f_1'(x)=+\infty}
$$

### Q2c

#### Solution

La fonction $f_1'$ est continue et strictement décroissante sur $]0\,;\,\sqrt{\mathrm e}]$. Sa limite en $0^+$ est $+\infty$ et son minimum est négatif. Le théorème des valeurs intermédiaires et la stricte décroissance donnent un unique zéro $\alpha$ sur cet intervalle.

Pour $x\geq\sqrt{\mathrm e}$, le logarithme est positif et l’expression de $f_1'(x)$ est strictement négative. Ainsi $f_1'$ est positive avant $\alpha$ et négative après. **L’équation admet une unique solution et $f_1$ atteint son maximum en $\alpha$.**

### Q2d

#### Solution

```python
from math import log as ln

def d(x):
    return -1 - ln(x) / x**2

def alpha():
    u = 0.5
    while d(u) > 0:
        u = u + 0.01
    return u
```

D’après le signe de la dérivée, le programme avance de $0{,}01$ tant que $u$ est à gauche de $\alpha$. On a $d(0{,}65)>0$ et $d(0{,}66)<0$.

**Le programme renvoie donc environ $0{,}66$, à moins de $0{,}01$ de $\alpha$.**

## Partie C — $k$ quelconque

### Q1

#### Solution

Pour $x>0$, la dérivation de la composée donne

$$
H'(x)=\frac12\times 2(1+\ln x)\times\frac1x.
$$

On obtient $H'(x)=h(x)$. **La fonction $H$ est donc une primitive de $h$ sur $]0\,;\,+\infty[$.**

### Q2

#### Solution

La valeur moyenne est l’intégrale de $f_k$ sur $[1\,;\,\mathrm e]$ divisée par $\mathrm e-1$. Elle est nulle exactement quand l’intégrale est nulle. Par linéarité,

$$
\int_1^{\mathrm e} f_k(x)\,\mathrm dx
= \left[x-\frac{x^2}{2}\right]_1^{\mathrm e}
  + k\bigl(H(\mathrm e)-H(1)\bigr).
$$

Le premier terme vaut $-\frac{(\mathrm e-1)^2}{2}$. Comme $H(\mathrm e)=2$ et $H(1)=\frac12$, l’équation à résoudre est

$$
-\frac{(\mathrm e-1)^2}{2}+\frac{3}{2}k=0.
$$

**Il existe une unique valeur, strictement positive.**

$$
\boxed{k=\frac{(\mathrm e-1)^2}{3}}
$$

## Bilan

La moyenne des tests positifs est inférieure à $7$ avec une probabilité d’au moins $0{,}996928$. Le module de $6{,}75\,\mathrm{m}^3$ satisfait au critère d’angle. Dans le dernier exercice, l’intégrale dépend de façon affine de $k$, ce qui donne l’unicité de la valeur qui annule la moyenne.

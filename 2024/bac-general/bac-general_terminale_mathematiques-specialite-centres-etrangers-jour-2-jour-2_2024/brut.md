# Bac général Terminale — Mathématiques (spécialité) — Centres étrangers, jour 2 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1af759ed4ed925e6de44c91b9f0d1a2fc607230d#diff-0628d1f80b0ab1c69e25541654dd0c74210fcd00244fd8fdd36764aaa49398e3) |

## Présentation du sujet

L’épreuve dure quatre heures. La calculatrice en mode examen actif ou sans mémoire de type collège est autorisée. Le sujet comporte quatre exercices indépendants.

- **Exercice 1 (5 points)** — Dénombrement de tirages ordonnés avec remise, loi uniforme et espérance.
- **Exercice 2 (6 points)** — Limites, variations et concavité d’un quotient contenant l’exponentielle, puis résolution d’une équation.
- **Exercice 3 (5 points)** — Géométrie dans un cube, équations de plan et de droite, projeté orthogonal, volume et aire.
- **Exercice 4 (4 points)** — Point fixe d’une fonction à radical, convergence d’une suite et interprétation d’un seuil en Python.

## Exercice 1

### Q1

#### Solution

À chaque pioche, les huit numéros sont disponibles grâce à la remise. Un tirage étant un triplet ordonné, le nombre de tirages est

$$
\boxed{8^3=512}.
$$

### Q2a

#### Solution

Le premier numéro se choisit parmi huit, le deuxième parmi les sept autres et le troisième parmi les six encore différents des deux premiers. Il y a donc

$$
\boxed{8\times 7\times 6=336}
$$

tirages sans répétition de numéro.

### Q2b

#### Solution

Le complémentaire des tirages sans répétition est constitué de ceux qui contiennent au moins une répétition. Leur nombre est

$$
\boxed{512-336=176}.
$$

### Q3

#### Solution

Chaque jeton est équiprobable lors de la première pioche. La variable $X_1$ suit la **loi uniforme sur $\{1,\ldots,8\}$**. Pour chaque entier $k$ de cet ensemble, la probabilité de l’événement $X_1=k$ vaut **$\frac18$**.

### Q4

#### Solution

En pondérant chaque numéro par sa probabilité, on obtient

$$
E(X_1)=\frac{1+2+3+4+5+6+7+8}{8}.
$$

La somme au numérateur vaut $36$, donc **l’espérance de $X_1$ vaut $\frac92$**.

### Q5

#### Solution

Par linéarité de l’espérance,

$$
E(S)=E(X_1)+E(X_2)+E(X_3).
$$

Les trois variables ont la même loi et donc la même espérance. Ainsi,

$$
\boxed{E(S)=\frac{27}{2}}.
$$

### Q6

#### Solution

Les trois numéros sont au plus égaux à $8$. Pour que leur somme vaille $24$, chacun doit valoir $8$. L’indépendance des pioches donne une probabilité égale à $\left(\frac18\right)^3$, soit **$\frac{1}{512}$**.

### Q7a

#### Solution

Pour un tirage gagnant, la somme des trois écarts des numéros à $8$ vaut $0$, $1$ ou $2$. Cela donne toutes les possibilités suivantes.

$$
\begin{array}{c|c|c}
\text{Somme } S & \text{Triplet à l’ordre près} & \text{Effectif} \\
\hline
24 & (8;8;8) & 1 \\
23 & (7;8;8) & 3 \\
22 & (6;8;8) & 3 \\
22 & (7;7;8) & 3
\end{array}
$$

Pour chaque triplet à deux numéros égaux, on a trois choix pour la position du numéro différent. On compte donc **exactement $10$ tirages gagnants**.

### Q7b

#### Solution

Les $512$ triplets sont équiprobables par indépendance des pioches et uniformité de chacune d’elles. Parmi eux, $10$ sont gagnants. La probabilité de gagner un lot vaut donc $\frac{10}{512}$, soit **$\frac{5}{256}$**.

## Exercice 2

### Q1a

#### Solution

Lorsque $x$ tend vers $1$ par valeurs inférieures, $e^x$ tend vers $e>0$ et $x-1$ tend vers $0$ en restant négatif. Par quotient,

$$
\boxed{\lim_{x\to 1^-}f(x)=-\infty}.
$$

### Q1b

#### Solution

La courbe $\mathcal C$ admet **la droite d’équation $x=1$ pour asymptote verticale**.

### Q2

#### Solution

En $-\infty$, l’exponentielle $e^x$ et l’inverse $\frac{1}{x-1}$ tendent tous deux vers $0$. Leur produit vérifie donc

$$
\boxed{\lim_{x\to-\infty}f(x)=0}.
$$

### Q3a

#### Solution

Le dénominateur ne s’annule pas sur $]-\infty;1[$. La formule de dérivation d’un quotient donne, pour tout $x$ de cet intervalle,

$$
f'(x)=\frac{e^x(x-1)-e^x}{(x-1)^2}.
$$

En factorisant le numérateur, on obtient

$$
\boxed{f'(x)=\frac{(x-2)e^x}{(x-1)^2}}.
$$

### Q3b

#### Solution

Sur $]-\infty;1[$, le facteur $x-2$ est strictement négatif. Les deux facteurs $e^x$ et $(x-1)^2$ sont strictement positifs. La dérivée est donc strictement négative et **$f$ est strictement décroissante sur $]-\infty;1[$**.

$$
\begin{array}{c|ccc}
x & -\infty & & 1^- \\
\hline
\text{Signe de } f'(x) & & - & \\
\hline
\text{Variations de } f & 0 & \searrow & -\infty
\end{array}
$$

### Q4a

#### Solution

Le polynôme du numérateur s’écrit

$$
x^2-4x+5=(x-2)^2+1.
$$

Il est strictement positif, tout comme $e^x$. Le dénominateur $(x-1)^3$ est strictement négatif pour $x<1$. Ainsi, $f''$ est strictement négative sur l’intervalle et **$f$ y est strictement concave**.

### Q4b

#### Solution

On calcule $f(0)=-1$ et $f'(0)=-2$. La tangente au point d’abscisse $0$ a pour équation $y=f(0)+f'(0)x$, soit

$$
\boxed{y=-2x-1}.
$$

### Q4c

#### Solution

La courbe d’une fonction concave est située sous chacune de ses tangentes. Pour tout $x<1$, on a donc

$$
f(x)\leq -2x-1.
$$

En multipliant par $x-1$, qui est strictement négatif, on inverse le sens de l’inégalité et on obtient

$$
\boxed{e^x\geq(-2x-1)(x-1)}.
$$

### Q5a

#### Solution

La fonction $f$ est continue sur $\left[0;\frac12\right]$. La valeur $f(0)=-1$ est supérieure à $-2$. À l’autre extrémité de l’intervalle,

$$
f\left(\frac12\right)=-2e^{1/2}.
$$

Cette dernière valeur est strictement inférieure à $-2$. Le théorème des valeurs intermédiaires donne donc une solution entre $0$ et $\frac12$. Comme $f$ est strictement décroissante sur tout $]-\infty;1[$, **cette solution $\alpha$ y est unique**.

### Q5b

#### Solution

La calculatrice donne

$$
f(0{,}31)\approx -1{,}976
$$

et

$$
f(0{,}32)\approx -2{,}025.
$$

Ainsi, $f(0{,}31)>-2$ et $f(0{,}32)<-2$. D’après la stricte décroissance de $f$, **$\alpha$ appartient à l’intervalle $]0{,}31;0{,}32[$**, d’amplitude $10^{-2}$.

## Exercice 3

### Q1

#### Solution

Dans le repère du sujet, les extrémités de $[AB]$ sont $A(0;0;0)$ et $B(1;0;0)$. Celles de $[CG]$ sont $C(1;1;0)$ et $G(1;1;1)$.

En prenant les moyennes des coordonnées, on obtient **$I\left(\frac12;0;0\right)$** et **$J\left(1;1;\frac12\right)$**.

### Q2

#### Solution

À partir des points $E(0;0;1)$, $F(1;0;1)$ et $H(0;1;1)$, on calcule les coordonnées des vecteurs utiles.

$$
\begin{array}{c|c}
\text{Vecteur} & \text{Coordonnées} \\
\hline
\overrightarrow{EJ} & \left(1;1;-\frac12\right) \\
\overrightarrow{FH} & (-1;1;0) \\
\overrightarrow{FI} & \left(-\frac12;0;-1\right)
\end{array}
$$

Le produit scalaire de $\overrightarrow{EJ}$ avec $\overrightarrow{FH}$ vaut $-1+1$. Celui avec $\overrightarrow{FI}$ vaut $-\frac12+\frac12$. Les deux produits sont nuls.

Les vecteurs $\overrightarrow{FH}$ et $\overrightarrow{FI}$ sont non colinéaires. Le premier est non nul et a une troisième coordonnée nulle. Celle du second vaut $-1$. Ainsi, **$\overrightarrow{EJ}$ est normal au plan $(FHI)$**.

### Q3

#### Solution

Le vecteur $-2\overrightarrow{EJ}$ est un vecteur normal au plan, de coordonnées $(-2;-2;1)$. Le plan a donc une équation de la forme

$$
-2x-2y+z+d=0.
$$

Comme $F(1;0;1)$ appartient au plan, la constante $d$ vaut $1$. D’où l’équation

$$
\boxed{-2x-2y+z+1=0}.
$$

### Q4

#### Solution

La droite passe par $E(0;0;1)$ et possède $\overrightarrow{EJ}$ pour vecteur directeur. Une représentation paramétrique, pour $t\in\mathbb R$, est

$$
\boxed{\begin{cases}
x=t\\
y=t\\
z=1-\dfrac{t}{2}
\end{cases}}.
$$

### Q5a

#### Solution

Puisque $(EJ)$ passe par $E$ et est perpendiculaire à $(FHI)$, le point $K$ est l’intersection de cette droite et de ce plan. L’équation du plan appliquée au point de paramètre $t$ donne

$$
-2t-2t+1-\frac{t}{2}+1=0.
$$

On obtient $t=\frac49$, d’où **$K\left(\frac49;\frac49;\frac79\right)$**.

### Q5b

#### Solution

On prend $EFH$ pour base. Ce triangle est rectangle en $E$ et ses deux côtés de l’angle droit mesurent $1\ \mathrm{cm}$. Son aire vaut donc $\frac12\ \mathrm{cm}^2$.

Le point $L$, milieu de $[EF]$, a pour coordonnées $\left(\frac12;0;1\right)$. L’énoncé donne que $L$ est le projeté orthogonal de $I$ sur $(EFH)$.

La hauteur correspondante est donc $IL$, qui vaut $1\ \mathrm{cm}$. Le volume de la pyramide est

$$
V=\frac13\,\mathcal A(EFH)\,IL.
$$

On en déduit que **$V$ vaut $\frac16\ \mathrm{cm}^3$**.

### Q5c

#### Solution

Avec $FHI$ pour base, la hauteur issue de $E$ est $EK$. Comme $\overrightarrow{EK}$ a pour coordonnées $\left(\frac49;\frac49;-\frac29\right)$, on a

$$
EK=\sqrt{\left(\frac49\right)^2+\left(\frac49\right)^2+\left(-\frac29\right)^2}\ \mathrm{cm}.
$$

La longueur $EK$ vaut donc $\frac23\ \mathrm{cm}$. En isolant l’aire dans la formule du volume, on obtient

$$
\mathcal A(FHI)=\frac{3V}{EK}.
$$

Avec $V=\frac16\ \mathrm{cm}^3$, **l’aire du triangle $FHI$ vaut $\frac34\ \mathrm{cm}^2$**.

## Exercice 4 · Partie A

### Q1

#### Solution

Pour tout $x\geq 0$, avec $f(x)=\sqrt{x+1}$, on a

$$
f'(x)=\frac{1}{2\sqrt{x+1}}.
$$

Cette dérivée est strictement positive. Ainsi, **$f$ est strictement croissante sur $[0;+\infty[$**.

### Q2

#### Solution

Pour $x\geq 0$, l’expression $\sqrt{x+1}+x$ est strictement positive. En utilisant le produit des expressions conjuguées, on obtient

$$
f(x)-x=\frac{(\sqrt{x+1}-x)(\sqrt{x+1}+x)}{\sqrt{x+1}+x}.
$$

Le numérateur se simplifie en $x+1-x^2$, donc

$$
\boxed{f(x)-x=\frac{-x^2+x+1}{\sqrt{x+1}+x}}.
$$

### Q3

#### Solution

Le dénominateur de la fraction précédente est strictement positif. L’équation $f(x)=x$ équivaut donc à $x^2-x-1=0$ sur $[0;+\infty[$.

Le discriminant vaut $5$. La racine $\frac{1-\sqrt5}{2}$ est négative, tandis que $\frac{1+\sqrt5}{2}$ est positive. Il existe ainsi une seule solution sur l’intervalle, donnée par

$$
\boxed{\ell=\frac{1+\sqrt5}{2}}.
$$

## Exercice 4 · Partie B

### Q1

#### Solution

**Initialisation.** On a $u_0=5$ et $u_1=\sqrt6$. Comme $\sqrt6$ est compris entre $1$ et $5$, la propriété est vraie au rang $0$.

**Hérédité.** Supposons qu’à un rang $n$ donné, $u_{n+1}$ soit compris entre $1$ et $u_n$. La croissance de $f$ donne

$$
f(u_{n+1})\leq f(u_n).
$$

Par la relation de récurrence, cela donne $u_{n+2}\leq u_{n+1}$. De plus, $u_{n+1}\geq 1$ entraîne $u_{n+2}\geq\sqrt2$. Ainsi, $u_{n+2}\geq 1$ et la propriété est héréditaire.

**Conclusion.** Pour tout $n\in\mathbb N$, **$u_{n+1}$ est compris entre $1$ et $u_n$**.

### Q2

#### Solution

La propriété précédente montre que la suite $(u_n)$ est décroissante et minorée par $1$. Par le théorème de convergence des suites monotones, **$(u_n)$ converge**.

### Q3

#### Solution

Notons $m$ la limite de $(u_n)$. Comme tous les termes sont supérieurs ou égaux à $1$, on a $m\geq 1$. La continuité de $f$ en $m$ permet de passer à la limite dans la relation de récurrence, d’où

$$
m=f(m).
$$

D’après la partie A, la seule solution non négative de cette équation est $\ell$. Ainsi,

$$
\boxed{\lim_{n\to+\infty}u_n=\frac{1+\sqrt5}{2}}.
$$

### Q4a

#### Solution

Après $i$ tours de boucle, la variable `u` contient $u_i$. Pour `seuil(2)`, on s’arrête au premier écart strictement inférieur à $10^{-2}$. Les écarts calculés sont les suivants, arrondis à $10^{-5}$.

$$
\begin{array}{c|c}
\text{Rang } i & \lvert u_i-\ell\rvert \\
\hline
0 & 3{,}38197 \\
1 & 0{,}83146 \\
2 & 0{,}23925 \\
3 & 0{,}07232 \\
4 & 0{,}02219 \\
5 & 0{,}00684
\end{array}
$$

Le premier écart inférieur à $0{,}01$ est obtenu au rang $5$. **`seuil(2)` renvoie $5$.**

### Q4b

#### Solution

**Le rang $9$ est le premier pour lequel l’écart entre $u_i$ et $\ell$ est strictement inférieur à $10^{-4}$.** On a

$$
\lvert u_9-\ell\rvert<10^{-4}
$$

et, pour tout entier $i$ de $0$ à $8$,

$$
\lvert u_i-\ell\rvert\geq 10^{-4}.
$$

## Bilan

- Le dénombrement des tirages gagnants et l’équiprobabilité des triplets donnent une probabilité de gain de $\frac{5}{256}$.
- L’étude du quotient relie les variations à l’unicité de $\alpha$ dans $]0{,}31;0{,}32[$ et la concavité à la position de la courbe par rapport à sa tangente.
- Le projeté se calcule par intersection d’une droite normale et d’un plan. Deux choix de base pour la même pyramide donnent l’aire de $FHI$, soit $\frac34\ \mathrm{cm}^2$.
- La décroissance et la minoration assurent la convergence de la suite. L’équation de point fixe donne sa limite, et le script détermine le premier rang à la précision demandée.

# Bac général Terminale — Mathématiques (spécialité) (mars) — Amérique du Nord sujet 1, jour 1 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/74d7388c7500cdd13acfed36dbb7fa3e1b09d821#diff-ae4ce962b0ed802c0861ab6b0f42903c4bbc9b938e4785c3639dff196aa8fb48) |

## Présentation du sujet

L’épreuve dure quatre heures et comprend quatre exercices de cinq points. Elle porte sur les probabilités conditionnelles et la loi binomiale, l’étude d’une fonction à l’aide d’une fonction auxiliaire, la géométrie dans l’espace sous forme de QCM et la convergence d’une suite définie par récurrence, appliquée à des rectangles.

## Exercice 1 · Partie A

### Q1

#### Solution

Les trois catégories forment une partition. La probabilité $P(D)$ vaut donc $1-0{,}69-0{,}28$, soit $0{,}03$.

À partir de chaque catégorie, le poids de la branche vers $\overline R$ est le complément à $1$ du poids de la branche vers $R$. On obtient l’**arbre pondéré** suivant, donné par ses branches.

$$
\bullet
\begin{cases}
\xrightarrow{0{,}69} M
\begin{cases}
\xrightarrow{0{,}73} R \\
\xrightarrow{0{,}27} \overline R
\end{cases} \\[6pt]
\xrightarrow{0{,}28} N
\begin{cases}
\xrightarrow{0{,}49} R \\
\xrightarrow{0{,}51} \overline R
\end{cases} \\[6pt]
\xrightarrow{0{,}03} D
\begin{cases}
\xrightarrow{0{,}35} R \\
\xrightarrow{0{,}65} \overline R
\end{cases}
\end{cases}
$$

### Q2

#### Solution

Pour le chemin qui passe par $D$ et se termine en $R$, on applique la formule du produit.

$$
P(D\cap R)=P(D)P_D(R)
$$

Avec les poids $0{,}03$ et $0{,}35$, on obtient

$$
\boxed{P(D\cap R)=0{,}0105}
$$

### Q3

#### Solution

Le chemin passant par $M$ et se terminant en $\overline R$ donne

$$
P(M\cap\overline R)=P(M)P_M(\overline R)
$$

En multipliant $0{,}69$ par $0{,}27$, on obtient

$$
\boxed{P(M\cap\overline R)=0{,}1863}
$$

Le déchet prélevé a **$18{,}63\,\%$ de chances d’être à la fois minéral, non dangereux et non recyclable**.

### Q4

#### Solution

La formule des probabilités totales appliquée à la partition formée par $M$, $N$ et $D$ donne

$$
P(R)=P(M)P_M(R)+P(N)P_N(R)+P(D)P_D(R)
$$

Les trois produits sont $0{,}69\times0{,}73$, $0{,}28\times0{,}49$ et $0{,}03\times0{,}35$.

$$
\boxed{P(R)=0{,}6514}
$$

### Q5

#### Solution

La probabilité cherchée est la probabilité de $N$ sachant $R$.

$$
P_R(N)=\frac{P(N)P_N(R)}{P(R)}
$$

$$
P_R(N)=\frac{0{,}28\times0{,}49}{0{,}6514}
$$

Au dix-millième, on trouve

$$
\boxed{P_R(N)\approx 0{,}2106}
$$

## Exercice 1 · Partie B

### Q1

#### Solution

**a)** Les $20$ tirages assimilés à des tirages avec remise sont indépendants et la probabilité de prélever un déchet recyclable à chaque tirage est $0{,}6514$. Ainsi,

$$
\boxed{X\sim\mathcal{B}(20\,;\,0{,}6514)}
$$

**b)** Soit $E$ l’événement « l’échantillon contient exactement $14$ déchets recyclables ». La formule binomiale donne

$$
P(E)=\binom{20}{14}(0{,}6514)^{14}(0{,}3486)^6
$$

Au dix-millième, on obtient

$$
\boxed{P(E)\approx 0{,}1723}
$$

### Q2

#### Solution

**a)** À chaque tirage, la probabilité d’obtenir un déchet non recyclable vaut $1-0{,}6514$. L’indépendance des $n$ tirages donne

$$
\boxed{p_n=(0{,}3486)^n}
$$

**b)** La probabilité d’obtenir au moins un déchet recyclable vaut $1-p_n$. La condition demandée revient donc à

$$
(0{,}3486)^n\le 10^{-4}
$$

En prenant le logarithme népérien puis en divisant par $\ln(0{,}3486)$, qui est négatif, on obtient

$$
n\ge \frac{\ln(10^{-4})}{\ln(0{,}3486)}
$$

Le quotient vaut environ $8{,}7399$. **Le seuil est de $9$ déchets**.

## Exercice 2 · Partie A — Étude d’une fonction auxiliaire

### Q1

#### Solution

**a)** En $-\infty$, $3e^{2x}$ tend vers $0$. Le terme $-2x-3$ tend vers $+\infty$. Par somme,

$$
\boxed{\lim_{x\to-\infty}g(x)=+\infty}
$$

**b)** On factorise par $e^{2x}$.

$$
g(x)=e^{2x}\left(3-\frac{2x}{e^{2x}}-\frac{3}{e^{2x}}\right)
$$

Par croissance comparée, $2x/e^{2x}$ tend vers $0$ en $+\infty$. Il en va de même pour $3/e^{2x}$.

La parenthèse tend donc vers $3$. Par produit avec $e^{2x}$, qui tend vers $+\infty$, on obtient

$$
\boxed{\lim_{x\to+\infty}g(x)=+\infty}
$$

### Q2

#### Solution

**a)** La dérivée de $e^{2x}$ est $2e^{2x}$. On obtient sur $\mathbb R$

$$
\boxed{g'(x)=6e^{2x}-2}
$$

**b)** En posant $c=-\dfrac{\ln(3)}{2}$, on a $e^{2c}=1/3$. Par stricte croissance de l’exponentielle, **la dérivée est négative avant $c$, nulle en ce point et positive après**.

**c)** La fonction $g$ est strictement décroissante jusqu’à $c$, puis strictement croissante. La valeur au minimum est

$$
g(c)=3\times\frac13+\ln(3)-3
$$

$$
\boxed{g(c)=\ln(3)-2}
$$

$$
\begin{array}{c|ccccc}
x & -\infty & & c & & +\infty \\
\hline
g'(x) & & - & 0 & + & \\
\hline
g(x) & +\infty & \searrow & \ln(3)-2 & \nearrow & +\infty
\end{array}
$$

### Q3

#### Solution

**a)** En remplaçant $x$ par $0$ dans $g$, on obtient

$$
\boxed{g(0)=0}
$$

**b)** À la calculatrice, on trouve

$$
g(-1{,}5)\approx 0{,}14936
$$

$$
g(-1{,}4)\approx -0{,}01757
$$

Les deux bornes sont à gauche de $c\approx-0{,}5493$. Le changement de signe et la continuité de $g$ donnent, par le théorème des valeurs intermédiaires, une racine $\alpha$ entre ces bornes.

La stricte décroissance sur $]-\infty\,;\,c]$ assure l’unicité de cette racine sur cet intervalle. Sur $[c\,;\,+\infty[$, la stricte croissance assure l’unicité de la racine $0$.

$$
\boxed{\alpha\in ]-1{,}5\,;\,-1{,}4[}
$$

### Q4

#### Solution

D’après les variations, $g$ est **strictement positive** sur $]-\infty\,;\,\alpha[$ et $]0\,;\,+\infty[$. Elle est **strictement négative** sur $]\alpha\,;\,0[$ et **s’annule** en $\alpha$ et en $0$.

## Exercice 2 · Partie B — Étude de la fonction $f$

### Q1

#### Solution

La dérivation du produit $(2x+1)e^x$ donne

$$
f'(x)=3e^{3x}-2e^x-(2x+1)e^x
$$

$$
f'(x)=e^x\left(3e^{2x}-2x-3\right)
$$

Le facteur entre parenthèses est $g(x)$, donc

$$
\boxed{f'(x)=e^xg(x)}
$$

### Q2

#### Solution

L’exponentielle étant strictement positive, $f'$ a le signe de $g$. La dérivée s’annule en $\alpha$ et en $0$.

**La fonction croît strictement sur $]-\infty\,;\,\alpha]$ et sur $[0\,;\,+\infty[$. Elle décroît strictement sur $[\alpha\,;\,0]$.**

En $-\infty$, les deux exponentielles et le produit $xe^x$ tendent vers $0$, ce dernier par croissance comparée. En $+\infty$, on écrit

$$
f(x)=e^{3x}\left(1-\frac{2x+1}{e^{2x}}\right)
$$

La parenthèse tend vers $1$ par croissance comparée, donc $f$ tend vers $+\infty$. De plus, $f(0)=0$.

$$
\begin{array}{c|ccccccc}
x & -\infty & & \alpha & & 0 & & +\infty \\
\hline
f'(x) & & + & 0 & - & 0 & + & \\
\hline
f(x) & 0 & \nearrow & f(\alpha) & \searrow & 0 & \nearrow & +\infty
\end{array}
$$

### Q3

#### Solution

Une fonction dérivable et convexe sur un intervalle a une dérivée croissante. Or $\alpha<-1$ et les valeurs de la dérivée sont $f'(\alpha)=0$ et $f'(-1)<0$. **La fonction $f$ n’est donc pas convexe sur $\mathbb R$.**

## Exercice 3 — Questionnaire à choix multiple

### Q1

#### Solution

On a $\overrightarrow{AB}=(4\,;\,4\,;\,-2)$ et $\overrightarrow{AC}=(4\,;\,-2\,;\,4)$. Le produit scalaire vaut $16-8-8$, soit $0$. Chaque vecteur a une norme égale à $6$.

**Réponse a. Le triangle $ABC$ est isocèle rectangle en $A$.**

### Q2

#### Solution

Les vecteurs $\overrightarrow{BC}=(0\,;\,-6\,;\,6)$ et $\overrightarrow{BD}=(5\,;\,-9\,;\,-11)$ sont non colinéaires. Les trois points définissent donc un plan unique.

On évalue le membre de gauche de l’équation proposée en c. En $B$, il vaut $12+6+3-21$. En $C$, il vaut $12+9-21$. En $D$, il vaut $32-3-8-21$. Les trois valeurs sont nulles.

**Réponse c.** Le plan $(BCD)$ a pour équation

$$
\boxed{4x+y+z-21=0}
$$

### Q3

#### Solution

Un vecteur normal à $(ABC)$ est $(1\,;\,-2\,;\,-2)$. La droite perpendiculaire au plan passant par $D$ a pour point courant $(8+t\,;\,-3-2t\,;\,-8-2t)$, avec $t\in\mathbb R$. En remplaçant les coordonnées dans l’équation du plan, on obtient

$$
45+9t=0
$$

Ainsi, $t=-5$. **Réponse b. Le point $H$ a pour coordonnées $(3\,;\,7\,;\,2)$.**

### Q4

#### Solution

Le vecteur $(0\,;\,-6\,;\,6)$ dirige $(BC)$. Le vecteur $(1\,;\,-1\,;\,3)$ dirige $\Delta$. Ils sont non colinéaires.

Tout point de $(BC)$ a pour abscisse $3$ et vérifie $y+z=9$.

Sur $\Delta$, l’abscisse $3$ impose $t=-2$. Le point correspondant est $(3\,;\,5\,;\,-7)$ et vérifie $y+z=-2$. Les droites n’ont donc aucun point commun.

**Réponse d. Les droites sont non coplanaires.**

### Q5

#### Solution

Les vecteurs normaux $(2\,;\,-1\,;\,2)$ et $(1\,;\,-2\,;\,-2)$ ne sont pas colinéaires. Les plans sont donc sécants suivant une droite.

On trouve $0$ en substituant les coordonnées de $A$ dans $2x-y+2z-6$. On obtient la même valeur pour $B$. Les deux points appartiennent aussi à $(ABC)$.

**Réponse b. L’intersection est la droite $(AB)$.**

## Exercice 4 · Partie A — Étude de la suite $(u_n)$

### Q1

#### Solution

La relation de récurrence donne, au premier rang,

$$
u_1=\frac12\left(5+\frac{11}5\right)
$$

$$
\boxed{u_1=\frac{18}5}
$$

Au rang suivant, on utilise cette fraction.

$$
u_2=\frac12\left(\frac{18}5+\frac{55}{18}\right)
$$

$$
\boxed{u_2=\frac{599}{180}}
$$

Les seuls facteurs premiers de $180$ sont deux, trois et cinq. Aucun ne divise $599$. La fraction $18/5$ est également irréductible.

### Q2

#### Solution

Pour tout $x>0$,

$$
f'(x)=\frac{x^2-11}{2x^2}
$$

Sur $[\sqrt{11}\,;\,+\infty[$, le numérateur est positif ou nul et le dénominateur est strictement positif. **La fonction $f$ est donc croissante sur $[\sqrt{11}\,;\,+\infty[$.**

### Q3

#### Solution

À l’initialisation, $u_0=5$ est supérieur à $u_1=18/5$. Cette dernière valeur est supérieure à $\sqrt{11}$, car elle est positive et son carré vaut $324/25$, supérieur à $11$.

Pour l’hérédité, supposons pour un entier naturel $n$ que $u_n\ge u_{n+1}$ et $u_{n+1}\ge\sqrt{11}$. La croissance de $f$ sur $[\sqrt{11}\,;\,+\infty[$ donne

$$
f(u_n)\ge f(u_{n+1})
$$

$$
f(u_{n+1})\ge f(\sqrt{11})
$$

Or $f(\sqrt{11})=\sqrt{11}$ et $u_{k+1}=f(u_k)$ pour tout entier naturel $k$. On obtient donc $u_{n+1}\ge u_{n+2}$ et $u_{n+2}\ge\sqrt{11}$. **Les deux inégalités sont établies par récurrence pour tout rang.**

### Q4

#### Solution

La suite $(u_n)$ est décroissante et minorée par $\sqrt{11}$ d’après Q3. **Elle converge donc vers une limite réelle $a$.**

### Q5

#### Solution

Le minorant donne $a\ge\sqrt{11}$, donc $a$ appartient à l’intervalle où $f$ est continue. La suite $(u_{n+1})$ converge aussi vers $a$. En passant à la limite dans la relation de récurrence, on obtient

$$
a=\frac12\left(a+\frac{11}{a}\right)
$$

En multipliant par $2a$, puis en simplifiant,

$$
a^2=11
$$

Comme $a>0$, on retient

$$
\boxed{a=\sqrt{11}}
$$

## Exercice 4 · Partie B — Application géométrique

### Q1

#### Solution

**a)** Le rectangle a une aire de $11$ et sa longueur vaut $5$. Sa largeur vaut donc $11/5$.

$$
\boxed{\ell_0=2{,}2}
$$

**b)** À chaque rang, l’aire du rectangle donne $L_n\ell_n=11$. Comme $L_n>0$, on en déduit

$$
\boxed{\ell_n=\frac{11}{L_n}}
$$

### Q2

#### Solution

On remplace $\ell_n$ dans la moyenne qui définit $L_{n+1}$.

$$
L_{n+1}=\frac12\left(L_n+\frac{11}{L_n}\right)
$$

On a $L_0=u_0$ et la même relation de récurrence pour les deux suites. **Ainsi, $L_n=u_n$ pour tout entier naturel $n$.**

### Q3

#### Solution

D’après la partie A, $L_n\ge\sqrt{11}$. Les longueurs étant positives, on en déduit

$$
\frac{11}{L_n}\le\frac{11}{\sqrt{11}}
$$

Le membre de gauche vaut $\ell_n$ et celui de droite vaut $\sqrt{11}$. **La largeur est au plus égale à $\sqrt{11}$ et la longueur est au moins égale à $\sqrt{11}$ à chaque rang.**

### Q4

#### Solution

La longueur et la largeur tendent vers la même valeur $\sqrt{11}$. **Les dimensions des rectangles tendent vers celles d’un carré de côté $\sqrt{11}$ et d’aire $11$.**

### Q5

#### Solution

**a)** Après trois tours de boucle, les variables portent la largeur $\ell_3$ et la longueur $L_3$. On calcule $L_3=\dfrac{715201}{215640}$ à partir de $L_2=\dfrac{599}{180}$ et de $\ell_2=\dfrac{1980}{599}$. La largeur vaut $\ell_3=\dfrac{2372040}{715201}$.

L’appel `heron(3)` renvoie, dans l’ordre largeur puis longueur,

```python
(3.316606, 3.316643)
```

**b) Ce sont les dimensions arrondies au millionième du rectangle $R_3$.** Les dimensions exactes encadrent le côté $\sqrt{11}$ du carré d’aire $11$. Le carré de la première valeur affichée est inférieur à $11$ et celui de la seconde est supérieur à $11$, ce qui donne aussi

$$
\boxed{\sqrt{11}\in[3{,}316606\,;\,3{,}316643]}
$$

## Bilan

Le seuil de l’exercice 1 est de $9$ tirages. Les zéros de la fonction auxiliaire de l’exercice 2 déterminent les trois intervalles de variation de $f$. Les réponses au QCM sont **a, c, b, d, b**. La suite de l’exercice 4 converge vers $\sqrt{11}$, côté du carré d’aire $11$.

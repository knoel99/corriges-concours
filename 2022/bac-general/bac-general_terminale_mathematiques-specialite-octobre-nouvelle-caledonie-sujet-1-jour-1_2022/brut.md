# Bac général Terminale — Mathématiques (spécialité) (octobre) — Nouvelle-Calédonie sujet 1, jour 1 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c7c0b55f32927a6fc1a3848f5e5c6ee47a80e3a2#diff-418aaf9c353b01b9878193669889ea7b1b3b890fc724f731e85c364a03cfc625) |

## Présentation du sujet

L’épreuve 22-MATJ1NC1 dure quatre heures et autorise la calculatrice selon les modalités de l’énoncé. Le candidat choisit trois des quatre exercices, chacun noté sur 7 points, puis le total est ramené sur 20. Les quatre exercices sont corrigés ici. Ils portent sur le logarithme et la convexité, les suites et l’exponentielle, la géométrie dans l’espace et les probabilités.

## Exercice 1 — Fonction logarithme et convexité

### Q1.a

#### Solution

À l’approche de $0$ par la droite, $x^2-6x$ tend vers zéro. Le terme $4\ln x$ tend vers $-\infty$. Par somme,

$$
\boxed{\lim_{x\to 0^+} f(x)=-\infty}
$$

**La droite d’équation $x=0$ est une asymptote verticale à $\mathcal C_f$.**

### Q1.b

#### Solution

Les deux facteurs de $x(x-6)$ tendent vers $+\infty$ quand $x\to+\infty$. Le terme $4\ln x$ tend également vers $+\infty$. Ainsi,

$$
\boxed{\lim_{x\to+\infty} f(x)=+\infty}
$$

### Q2.a

#### Solution

Pour $x>0$, la dérivée de $\ln x$ est $1/x$. En dérivant chaque terme, on obtient

$$
\boxed{f'(x)=2x-6+\frac4x}
$$

### Q2.b

#### Solution

Sur $]0\,;\,+\infty[$, on factorise la dérivée.

$$
f'(x)=\frac{2(x-1)(x-2)}{x}
$$

Le facteur $2/x$ est positif. Le produit $(x-1)(x-2)$ est positif en dehors de $[1\,;\,2]$ et négatif entre les deux racines. Il s’annule en $1$ et en $2$.

Les valeurs $f(1)=-5$ et $f(2)=-8+4\ln 2$ complètent le tableau avec les limites de la Q1.

$$
\begin{array}{c|ccccccc}
x & 0^+ & & 1 & & 2 & & +\infty\\
\hline
\text{Signe de } f'(x) & & + & 0 & - & 0 & + & \\
\hline
f(x) & -\infty & \nearrow & -5 & \searrow & -8+4\ln 2 & \nearrow & +\infty
\end{array}
$$

### Q3

#### Solution

La fonction $f$ est continue et strictement croissante sur $[4\,;\,5]$. Les valeurs $f(4)=-8+4\ln 4$ et $f(5)=-5+4\ln 5$ sont de signes opposés. Au millième, elles valent respectivement $-2{,}455$ et $1{,}438$.

Le théorème des valeurs intermédiaires donne l’existence d’une solution de $f(x)=0$ dans $]4\,;\,5[$. La stricte croissance donne son unicité.

### Q4.a

#### Solution

Pour $x>0$, le signe de $f''(x)$ est celui de $2(x-\sqrt2)(x+\sqrt2)$. Ce signe est négatif pour $x<\sqrt2$ et positif pour $x>\sqrt2$.

**La fonction est strictement concave sur $]0\,;\,\sqrt2]$ et strictement convexe sur $[\sqrt2\,;\,+\infty[$.**

La courbe a un unique point d’inflexion en $x=\sqrt2$. En utilisant $\ln(\sqrt2)=\tfrac12\ln 2$, ses coordonnées sont

$$
\boxed{A\left(\sqrt2\,;\,2-6\sqrt2+2\ln 2\right)}
$$

### Q4.b

#### Solution

Si $0<t<\sqrt2$, les deux points sont sur la partie concave de la courbe. **Le segment $[AM]$ est strictement au-dessous de $\mathcal C_f$ pour les abscisses de $]t\,;\,\sqrt2[$.**

Si $t>\sqrt2$, les deux points sont sur la partie convexe. **Le segment $[AM]$ est strictement au-dessus de $\mathcal C_f$ pour les abscisses de $]\sqrt2\,;\,t[$.**

Dans les deux cas, les extrémités $A$ et $M$ sont sur la courbe.

## Exercice 2 — Suites et fonction exponentielle

### Q1.a

#### Solution

En appliquant successivement la relation de récurrence,

$$
\boxed{u_1=-e^{-1}}
$$

$$
u_2=(-e^{-1})^3 e^{-e^{-1}}
$$

$$
\boxed{u_2=-e^{-3-e^{-1}}}
$$

Au millième, **$u_1\approx-0{,}368$** et **$u_2\approx-0{,}034$**.

### Q1.b

#### Solution

`fonc(2)` renvoie, au millième, **$-0{,}034$**.

### Q2.a

#### Solution

On dérive le produit $x^3e^x$. Pour tout $x\in\mathbb R$,

$$
f'(x)=3x^2e^x+x^3e^x
$$

$$
\boxed{f'(x)=x^2e^x(x+3)}
$$

### Q2.b

#### Solution

La dérivée est nulle en $-3$ et en $0$. Ailleurs, elle a le signe de $x+3$ puisque $x^2e^x>0$.

La fonction est strictement décroissante jusqu’à $-3$ puis strictement croissante sur $[-3\,;\,+\infty[$, par croissance stricte de part et d’autre de $0$ sur ce dernier intervalle.

Quand $x\to-\infty$, on pose $s=-x$. Par croissance comparée, $f(x)=-s^3/e^s$ tend vers $0$.

Les deux facteurs de $x^3e^x$ tendent vers $+\infty$ quand $x\to+\infty$. Enfin, $f(-3)=-27e^{-3}$.

$$
\begin{array}{c|ccccc}
x & -\infty & & -3 & & +\infty\\
\hline
f(x) & 0 & \searrow & -27e^{-3} & \nearrow & +\infty
\end{array}
$$

### Q2.c

#### Solution

On prouve par récurrence la propriété $-1\le u_n\le u_{n+1}\le 0$. Au rang initial, on a $u_0=-1$ et $u_1=-e^{-1}$. Comme $-1<-e^{-1}<0$, la propriété est vraie.

Supposons la propriété vraie au rang $n$. La fonction $f$ est croissante sur $[-1\,;\,0]$. En appliquant $f$ à $u_n\le u_{n+1}$, on obtient

$$
u_{n+1}\le u_{n+2}
$$

Comme $u_{n+1}\le 0$, on a également $u_{n+2}\le f(0)$. Or $f(0)=0$ et l’hypothèse donne $-1\le u_{n+1}$. La propriété est donc vraie au rang $n+1$.

**Pour tout entier naturel $n$, on a $-1\le u_n\le u_{n+1}\le 0$.**

### Q2.d

#### Solution

La suite est croissante et majorée par $0$. **Elle converge vers une limite $\ell$ dans $[-1\,;\,0]$**, puisque tous ses termes appartiennent à cet intervalle fermé.

### Q2.e

#### Solution

L’équation $f(x)=x$ équivaut à

$$
x(x^2e^x-1)=0
$$

La seule solution de $x^2e^x-1=0$ est strictement supérieure à $\tfrac12$, d’après l’énoncé. Comme $\ell$ vérifie $f(\ell)=\ell$ et appartient à $[-1\,;\,0]$,

$$
\boxed{\ell=0}
$$

## Exercice 3 — Géométrie dans l’espace

### Q1

#### Solution

Dans le parallélépipède rectangle, le déplacement de $A$ à $G$ s’écrit

$$
\overrightarrow{AG}=3\vec i+2\vec j+\vec k
$$

On en déduit **$G(3\,;\,2\,;\,1)$.**

### Q2

#### Solution

Le vecteur normal $(2\,;\,0\,;\,-3)$ donne une équation de la forme $2x-3z+d=0$. Comme $E(0\,;\,0\,;\,1)$ appartient au plan, $d=3$. Une équation de $(EHI)$ est donc

$$
\boxed{2x-3z+3=0}
$$

### Q3

#### Solution

Notons $I(x_I\,;\,y_I\,;\,z_I)$. Le triangle $EIF$ est isocèle en $I$. Comme $E(0\,;\,0\,;\,1)$ et $F(3\,;\,0\,;\,1)$, l’égalité $IE^2=IF^2$ donne, après simplification,

$$
x_I^2=(x_I-3)^2
$$

On en déduit $x_I=\tfrac32$. En reportant cette valeur dans l’équation du plan $(EHI)$, on obtient $z_I=2$.

Comme le suggère la figure de la page 4, on suppose que le pignon $EIF$ est dans le plan de la façade $ABFE$, d’équation $y=0$. Cette hypothèse donne $y_I=0$. On en déduit

$$
\boxed{I\left(\tfrac32\,;\,0\,;\,2\right)}
$$

### Q4

#### Solution

On obtient $\overrightarrow{IE}=(-\tfrac32\,;\,0\,;\,-1)$ et $\overrightarrow{IF}=(\tfrac32\,;\,0\,;\,-1)$. Leur produit scalaire vaut $-\tfrac54$ et chacune de leurs normes vaut $\tfrac{\sqrt{13}}2$. Il vient

$$
\cos\left(\widehat{EIF}\right)=-\frac{5}{13}
$$

La calculatrice donne une mesure voisine de $112{,}62^\circ$. **Au degré près, $\widehat{EIF}$ mesure $113^\circ$.**

### Q5.a

#### Solution

La droite $\Delta$ passe par $R(6\,;\,-3\,;\,-1)$ et a pour vecteur directeur $(-3\,;\,4\,;\,1)$. Une représentation paramétrique, pour $t\in\mathbb R$, est

$$
\begin{cases}
x=6-3t\\
y=-3+4t\\
z=-1+t
\end{cases}
$$

### Q5.b

#### Solution

L’équation du plan $(BFG)$ impose $6-3t=3$, d’où $t=1$. Les deux autres coordonnées valent alors $1$ et $0$. **Le point d’intersection est $K(3\,;\,1\,;\,0)$.**

### Q5.c

#### Solution

On a $B(3\,;\,0\,;\,0)$ et $C(3\,;\,2\,;\,0)$. Leur milieu a pour coordonnées $(3\,;\,1\,;\,0)$. **Le point $K$ est donc le milieu de l’arête $[BC]$.**

## Exercice 4 — Probabilités

L’énoncé demande les lettres des réponses sur la copie. Les calculs ci-dessous donnent leur justification.

### Q1

#### Solution

On a $P_{E_0}(R_0)=1-0{,}01$. Par la règle du produit,

$$
P(E_0\cap R_0)=0{,}4\times 0{,}99
$$

**Réponse b.** La probabilité vaut $0{,}396$.

### Q2

#### Solution

Les événements $E_0$ et $E_1$ forment une partition. Comme $P(E_1)=0{,}6$, la formule des probabilités totales donne

$$
P(R_0)=0{,}396+0{,}6\times 0{,}02
$$

**Réponse c.** La probabilité vaut $0{,}408$.

### Q3

#### Solution

On a $P(R_1)=1-0{,}408$ et $P(E_0\cap R_1)=0{,}4\times 0{,}01$. Ainsi,

$$
P_{R_1}(E_0)=\frac{0{,}004}{0{,}592}
$$

**Réponse c.** La probabilité arrondie au millième vaut $0{,}007$.

### Q4

#### Solution

Une erreur survient dans les deux cas incompatibles $E_0\cap R_1$ et $E_1\cap R_0$. En notant $T$ l’événement « il y a une erreur de transmission »,

$$
P(T)=0{,}4\times 0{,}01+0{,}6\times 0{,}02
$$

**Réponse b.** La probabilité vaut $0{,}016$.

### Q5

#### Solution

Le nombre $X$ d’octets transmis sans erreur suit la loi binomiale de paramètres $10$ et $0{,}88$. Pour l’événement $X=7$, on calcule

$$
\binom{10}{7}0{,}88^7 0{,}12^3\approx 0{,}085
$$

**Réponse d.**

### Q6

#### Solution

L’événement contraire de « au moins un octet transmis sans erreur » est « chacun des dix octets comporte au moins une erreur ». Sa probabilité vaut $0{,}12^{10}$ par indépendance. **Réponse a.** La probabilité demandée vaut $1-0{,}12^{10}$.

### Q7

#### Solution

Par indépendance, la probabilité que tous les octets soient transmis sans erreur vaut $0{,}88^N$. La croissance de $\ln$ donne la condition

$$
N\ln(0{,}88)\ge \ln(0{,}1)
$$

En divisant par $\ln(0{,}88)<0$, il vient

$$
N\le \frac{\ln(0{,}1)}{\ln(0{,}88)}
$$

Le quotient vaut environ $18{,}0124$. **Réponse b.** Le plus grand entier qui satisfait la condition est $N_0=18$.

## Bilan

- **Exercice 1.** La dérivée donne les variations et la dérivée seconde change de signe en $\sqrt2$, abscisse de l’unique point d’inflexion.
- **Exercice 2.** La suite reste dans $[-1\,;\,0]$, croît et converge vers $0$.
- **Exercice 3.** Le pignon donne $I(\tfrac32\,;\,0\,;\,2)$ et un angle $\widehat{EIF}$ de $113^\circ$ au degré près. La tranchée atteint le milieu de $[BC]$.
- **Exercice 4.** Les réponses du QCM sont **b, c, c, b, d, a, b**.

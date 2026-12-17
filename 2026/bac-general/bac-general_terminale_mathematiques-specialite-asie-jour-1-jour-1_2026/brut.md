# Bac général Terminale — Mathématiques (spécialité) — Asie 2026, jour 1 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/2069d9427fb3787c34a17ab81723e5d38f08b47d#diff-fa188dc537a7bf86098d7fef227dd84e4c1df4f0a16d0eefcb65b783d31847c7) |

## Présentation du sujet

L’épreuve dure quatre heures. Elle comporte quatre exercices indépendants de cinq points, tous obligatoires. Ils portent sur des probabilités conditionnelles et une suite, cinq affirmations à justifier, la géométrie dans l’espace et l’étude d’une fonction trigonométrique.

## Exercice 1 — Probabilités et suites

### Q1

#### Solution

L’énoncé donne $\boxed{p_1=\frac12}$. Les événements $T_1$ et $\overline{T_1}$ forment une partition. Par la formule des probabilités totales,

$$
p_2=\frac12\times\frac45+\frac12\times\frac13
$$

$$
\boxed{p_2=\frac{17}{30}}
$$

### Q2

#### Solution

Les branches issues d’un même nœud portent des probabilités dont la somme vaut $1$.

$$
\bullet\;
\begin{array}{cl}
\overset{p_n}{\nearrow} & T_n\;
\begin{array}{cl}
\overset{4/5}{\nearrow} & T_{n+1}\\
\underset{1/5}{\searrow} & \overline{T_{n+1}}
\end{array}\\[1em]
\underset{1-p_n}{\searrow} & \overline{T_n}\;
\begin{array}{cl}
\overset{1/3}{\nearrow} & T_{n+1}\\
\underset{2/3}{\searrow} & \overline{T_{n+1}}
\end{array}
\end{array}
$$

### Q3

#### Solution

On applique la formule des probabilités totales à la partition formée par $T_n$ et $\overline{T_n}$. Pour tout entier $n\ge 1$,

$$
p_{n+1}=\frac45 p_n+\frac13(1-p_n)
$$

En regroupant les termes en $p_n$, on obtient

$$
\boxed{p_{n+1}=\frac7{15}p_n+\frac13}
$$

### Q4a

#### Solution

Pour tout $n\ge 1$, la définition de $u_{n+1}$ et la relation de récurrence donnent

$$
u_{n+1}=\frac7{15}p_n+\frac13-\frac58
$$

La constante $\frac13-\frac58$ vaut $-\frac7{24}$, soit $-\frac7{15}\times\frac58$. Ainsi,

$$
u_{n+1}=\frac7{15}\left(p_n-\frac58\right)
$$

$$
\boxed{u_{n+1}=\frac7{15}u_n}
$$

La suite $(u_n)$ est donc géométrique de raison $\frac7{15}$.

### Q4b

#### Solution

Le premier terme se calcule à partir de $p_1$.

$$
u_1=\frac12-\frac58
$$

Il vaut $-\frac18$. En appliquant la formule du terme général d’une suite géométrique d’indice initial $1$, on obtient, pour $n\ge 1$,

$$
\boxed{u_n=-\frac18\left(\frac7{15}\right)^{n-1}}
$$

### Q4c

#### Solution

Comme $p_n=u_n+\frac58$, on a, pour $n\ge 1$,

$$
\boxed{p_n=\frac58-\frac18\left(\frac7{15}\right)^{n-1}}
$$

### Q5

#### Solution

La raison $\frac7{15}$ appartient à $]0;1[$, donc ses puissances tendent vers $0$. Il en résulte

$$
\boxed{\lim_{n\to+\infty}p_n=\frac58}
$$

Dans ce modèle, la probabilité de toucher le centre au $n$-ième tir se rapproche de **62,5 %** quand $n$ augmente.

### Q6

#### Solution

La variable `p` vaut $p_n$ pour l’indice stocké dans `n`. On applique la récurrence tant que le seuil reste à atteindre.

```python
def seuil():
    n = 1
    p = 0.5
    while p < 0.6:
        n = n + 1
        p = (7 / 15) * p + 1 / 3
    return n
```

Comme la suite converge vers $\frac58$, valeur supérieure à $0{,}6$, le seuil est atteint. La fonction renvoie le premier rang qui convient.

### Q7

#### Solution

Sur le domaine de la suite, $n\ge 1$. La condition $p_n\ge 0{,}6$ revient, d’après Q4c, à

$$
\frac18\left(\frac7{15}\right)^{n-1}\le \frac58-\frac35
$$

La différence de droite vaut $\frac1{40}$, d’où la condition

$$
\left(\frac7{15}\right)^{n-1}\le\frac15
$$

Les puissances de $\frac7{15}$ décroissent strictement. Pour l’exposant $2$, on obtient $\frac{49}{225}$, supérieur à $\frac15$.

Pour l’exposant $3$, on obtient $\frac{343}{3375}$, inférieur à $\frac15$.

Il faut et il suffit donc que $n-1\ge 3$. L’ensemble des solutions est

$$
\boxed{\{n\in\mathbb{N}\mid n\ge 4\}}
$$

## Exercice 2 — Vrai ou faux

### Q1

#### Solution

**Vraie.** Pour $x>1$, on divise le numérateur et le dénominateur par $x$.

$$
f(x)=\frac{1-\frac1x}{\sqrt{1-\frac1{x^2}}}
$$

Le numérateur et le dénominateur tendent chacun vers $1$ en $+\infty$. Le quotient tend donc vers $1$.

### Q2

#### Solution

**Vraie.** On procède par récurrence. Le terme initial $w_0$ vaut $1$, comme $(0+1)^2$.

Soit $n\ge 0$. Supposons $w_n=(n+1)^2$. La relation de récurrence donne

$$
w_{n+1}=(n+1)^2+2n+3
$$

En développant, on retrouve le carré $(n+2)^2$. La propriété est donc héréditaire et, par récurrence, $w_n=(n+1)^2$ pour tout entier naturel $n$.

### Q3

#### Solution

**Vraie.** La formule de la loi binomiale donne

$$
\mathbb{P}(X=1)=\binom{3}{1}p(1-p)^2
$$

Comme $\binom{3}{1}=3$, le développement donne

$$
\mathbb{P}(X=1)=3p-6p^2+3p^3
$$

### Q4

#### Solution

**Fausse.** Pour $n\ge 1$, une primitive de $x\mapsto\mathrm{e}^{nx}$ est $x\mapsto\frac{\mathrm{e}^{nx}}n$. Par évaluation aux deux bornes,

$$
v_n=\left[\frac{\mathrm{e}^{nx}}n\right]_0^1
$$

$$
\boxed{v_n=\frac{\mathrm{e}^n-1}{n}}
$$

### Q5

#### Solution

**Fausse.** Chacune des $16$ cases offre trois choix, quels que soient les choix faits pour les autres. Le principe multiplicatif donne **$3^{16}$ coloriages**. Ce nombre vaut $43\,046\,721$. L’affirmation donne $\binom{16}{3}=560$.

## Exercice 3 — Géométrie dans l’espace

### Q1a

#### Solution

Les coordonnées des vecteurs issus de $B$ sont

$$
\overrightarrow{BC}=\begin{pmatrix}2\\1\\-2\end{pmatrix}
$$

$$
\overrightarrow{BE}=\begin{pmatrix}1\\-4\\-1\end{pmatrix}
$$

Si $\overrightarrow{BC}=k\overrightarrow{BE}$, les abscisses imposent $k=2$. Or l’ordonnée de $2\overrightarrow{BE}$ vaut $-8$. Celle de $\overrightarrow{BC}$ vaut $1$.

Les vecteurs sont donc non colinéaires et **les trois points ne sont pas alignés**.

### Q1b

#### Solution

On calcule

$$
\overrightarrow{AF}=\begin{pmatrix}3\\0\\3\end{pmatrix}
$$

$$
\overrightarrow{AF}\cdot\overrightarrow{BC}=3\times 2+0\times 1+3\times(-2)
$$

$$
\overrightarrow{AF}\cdot\overrightarrow{BE}=3\times 1+0\times(-4)+3\times(-1)
$$

Les deux produits scalaires sont nuls. Le vecteur $\overrightarrow{AF}$ est non nul et orthogonal à deux vecteurs non colinéaires dirigeant le plan. **Il est normal au plan $(BCE)$.**

### Q1c

#### Solution

Le vecteur de coordonnées $(1;0;1)$ est normal au plan, car c’est un tiers de $\overrightarrow{AF}$. Une équation du plan est donc de la forme $x+z+d=0$. Les coordonnées de $B$ donnent

$$
1+3+d=0
$$

On obtient $d=-4$. Une équation cartésienne de $(BCE)$ est

$$
\boxed{x+z-4=0}
$$

### Q2a

#### Solution

Pour $G(5;1;2)$, on obtient

$$
5+2-4=3
$$

La valeur est non nulle, donc **$G$ n’appartient pas au plan $(BCE)$.**

### Q2b

#### Solution

On calcule

$$
\overrightarrow{AG}=\begin{pmatrix}5\\1\\1\end{pmatrix}
$$

$$
\overrightarrow{AF}\cdot\overrightarrow{AG}=18
$$

Or $\overrightarrow{AF}$ est orthogonal à toute combinaison linéaire de $\overrightarrow{BC}$ et $\overrightarrow{BE}$. Comme ces deux vecteurs sont non colinéaires, la coplanarité imposerait que $\overrightarrow{AG}$ soit une telle combinaison. Le produit scalaire non nul exclut cette possibilité. **Les trois vecteurs ne sont pas coplanaires.**

### Q2c

#### Solution

Le vecteur directeur $\overrightarrow{AG}$ n’est pas parallèle au plan $(BCE)$, d’après Q2b. **La droite $(AG)$ et le plan $(BCE)$ sont donc sécants en un point.**

### Q3a

#### Solution

Un point $M(x;y;z)$ est sur la droite si et seulement si $\overrightarrow{AM}=t\overrightarrow{AG}$ pour un réel $t$.

Le point de départ est $A(0;0;1)$ et le vecteur directeur a pour coordonnées $(5;1;1)$. On obtient, pour $t\in\mathbb{R}$,

$$
\boxed{\begin{cases}
x=5t\\
y=t\\
z=1+t
\end{cases}}
$$

### Q3b

#### Solution

On substitue les coordonnées paramétriques dans l’équation du plan $(BCE)$.

$$
5t+(1+t)-4=0
$$

On obtient $t=\frac12$, d’où

$$
\boxed{P\left(\frac52\,;\,\frac12\,;\,\frac32\right)}
$$

### Q3c

#### Solution

Le milieu de $[EC]$ a pour coordonnées

$$
\left(\frac{2+3}{2}\,;\,\frac{-2+3}{2}\,;\,\frac{2+1}{2}\right)
$$

Elles coïncident avec celles de $P$. **Le point $P$ est le milieu de $[EC]$.**

### Q4

#### Solution

Le seul point de $(AG)$ dans $(BCE)$ est $P$. Le point $C$ appartient à ce dernier plan et est distinct de $P$. Il est donc extérieur à la droite et détermine avec elle le plan $(ACG)$.

Le point $C$ figure dans la définition des deux plans. Le point $P$ appartient à $(BCE)$ par définition. Il appartient aussi à $(ACG)$, puisque ce plan contient $(AG)$.

Les plans sont distincts puisque $G$ appartient à $(ACG)$ et est extérieur à $(BCE)$. Leur intersection est donc la droite $(CP)$. Comme $P$ est le milieu de $[EC]$, on obtient

$$
\boxed{(BCE)\cap(ACG)=(CE)}
$$

## Exercice 4 — Étude de fonctions trigonométriques

### Q1a

#### Solution

Par dérivation du produit $x\cos(x)$ et du terme $\sin(x)$,

$$
g'(x)=\cos(x)-x\sin(x)-\cos(x)
$$

$$
\boxed{g'(x)=-x\sin(x)}
$$

### Q1b

#### Solution

Le sinus est strictement positif sur $]0;\pi[$ et strictement négatif sur $]\pi;2\pi[$. Comme $x>0$ sur ces deux intervalles, $g'$ est strictement négative sur le premier et strictement positive sur le second.

Aux bornes et en $\pi$, le sinus s’annule. À partir de la définition de $g$, on obtient les valeurs

$$
g(0)=0
$$

$$
g(\pi)=-\pi
$$

$$
g(2\pi)=2\pi
$$

Ainsi, $g$ est strictement décroissante sur $[0;\pi]$, puis strictement croissante sur $[\pi;2\pi]$.

$$
\begin{array}{c|ccccc}
x & 0 & & \pi & & 2\pi\\ \hline
g'(x) & 0 & - & 0 & + & 0\\ \hline
g(x) & 0 & \searrow & -\pi & \nearrow & 2\pi
\end{array}
$$

### Q1c

#### Solution

La fonction $g$ est continue et strictement croissante sur $[\pi;2\pi]$. Comme $g(\pi)<0$ et $g(2\pi)>0$, le théorème des valeurs intermédiaires donne une solution et la stricte croissance garantit son unicité.

**L’équation $g(x)=0$ admet une unique solution $\alpha$ sur $[\pi;2\pi]$.** Les signes aux bornes donnent $\alpha\in]\pi;2\pi[$.

### Q1d

#### Solution

Sur $]0;\pi]$, la décroissance à partir de $g(0)=0$ donne $g(x)<0$.

Sur $[\pi;2\pi]$, la croissance et $g(\alpha)=0$ donnent un signe négatif avant $\alpha$ et positif après.

$$
\begin{array}{c|cccc}
x & 0 & ]0;\alpha[ & \alpha & ]\alpha;2\pi]\\ \hline
g(x) & 0 & - & 0 & +
\end{array}
$$

### Q2a

#### Solution

Sur $]0;2\pi]$, la dérivée du quotient $\frac{\sin(x)}x$ s’écrit

$$
f'(x)=\frac{x\cos(x)-\sin(x)}{x^2}
$$

En reconnaissant $g(x)$ au numérateur, on obtient

$$
\boxed{f'(x)=\frac{g(x)}{x^2}}
$$

### Q2b

#### Solution

Le dénominateur $x^2$ est strictement positif sur le domaine de $f$. La dérivée a donc le signe de $g$.

$$
\begin{array}{c|ccc}
x & ]0;\alpha[ & \alpha & ]\alpha;2\pi]\\ \hline
f'(x) & - & 0 & +
\end{array}
$$

### Q2c

#### Solution

D’après le signe de sa dérivée, **$f$ est strictement décroissante sur $]0;\alpha]$ et strictement croissante sur $[\alpha;2\pi]$.**

### Q2d

#### Solution

Pour $x\in]0;2\pi]$, on peut écrire

$$
f(x)=\frac{\sin(x)-\sin(0)}{x-0}
$$

C’est le taux d’accroissement de la fonction sinus entre $0$ et $x$. Quand $x\to 0^+$, ce quotient tend vers la dérivée du sinus en $0$. Celle-ci vaut $\cos(0)=1$.

$$
\boxed{\lim_{x\to 0^+}f(x)=1}
$$

### Q3

#### Solution

Comme $\alpha>\pi$, $f$ est strictement décroissante sur $]0;\pi[$. Pour $0<r<s<\pi$, on a donc

$$
\frac{\sin(r)}r>\frac{\sin(s)}s
$$

Le facteur $\frac{r}{\sin(s)}$ est strictement positif, car $s\in]0;\pi[$. En multipliant l’inégalité par ce facteur, on obtient

$$
\boxed{\frac rs<\frac{\sin(r)}{\sin(s)}}
$$

## Bilan

- La probabilité de toucher le centre tend vers $5/8$ et atteint le seuil de $0{,}6$ au rang $4$.
- Les affirmations 1 à 3 sont vraies. Les affirmations 4 et 5 sont fausses.
- Les plans $(BCE)$ et $(ACG)$ se coupent suivant $(CE)$.
- La fonction $f$ atteint son minimum en $\alpha$. Sa décroissance sur $]0;\pi[$ donne l’inégalité finale.

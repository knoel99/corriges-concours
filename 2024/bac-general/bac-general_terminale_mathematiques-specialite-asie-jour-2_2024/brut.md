# Bac général Terminale — Mathématiques (spécialité) — Asie jour 2 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3f74af933b597ebeb1c640e406b5571127ec203d#diff-169d328171c4edc5106c51128b795e37b11c02d9aced45811769eee1af03097c) |

## Présentation du sujet

L’épreuve dure 4 heures et comporte quatre exercices indépendants, tous obligatoires. La calculatrice est autorisée dans les conditions de l’énoncé.

- L’exercice 1 (5,5 points) étudie une fonction contenant un logarithme, puis une suite récurrente associée.
- L’exercice 2 (5,5 points) modélise les résultats d’un jeu par des probabilités conditionnelles et étudie la suite des probabilités de victoire.
- L’exercice 3 (4 points) propose quatre affirmations à justifier sur les limites, la convexité, le dénombrement et une équation différentielle.
- L’exercice 4 (5 points) relie l’aire d’un triangle à celle de son projeté orthogonal.

## Exercice 1 — Partie A — Étude de la fonction $f$

### Q1

#### Solution

Quand $x$ tend vers zéro par valeurs positives, $x^2$ tend vers zéro. Il en est de même de $x\ln x$ par croissance comparée. Par différence,

$$
\boxed{\lim_{x\to 0^+}f(x)=0}
$$

Pour $x>0$, on écrit

$$
f(x)=x^2\left(1-\frac{\ln x}{x}\right)
$$

En $+\infty$, le quotient $\frac{\ln x}{x}$ tend vers $0$. Le facteur entre parenthèses tend donc vers $1$, tandis que $x^2$ tend vers $+\infty$. Par produit,

$$
\boxed{\lim_{x\to+\infty}f(x)=+\infty}
$$

### Q2

#### Solution

Pour $x>0$, la dérivée de $x\ln x$ est $\ln x+1$ par la règle du produit. On obtient

$$
\boxed{f'(x)=2x-\ln x-1}
$$

### Q3

#### Solution

En dérivant $f'$ sur $]0\,;\,+\infty[$, on obtient $2-\frac1x$. La réduction au même dénominateur donne

$$
\boxed{f''(x)=\frac{2x-1}{x}}
$$

### Q4

#### Solution

Comme le dénominateur $x$ est positif, le signe de $f''(x)$ est celui de $2x-1$. Ainsi $f'$ décroît strictement jusqu’à $\frac12$, puis croît strictement.

À l’abscisse $\frac12$, les termes $2x$ et $-1$ se compensent. Comme $\ln(\frac12)=-\ln 2$, le minimum vaut

$$
\boxed{f'\left(\tfrac12\right)=\ln 2}
$$

$$
\begin{array}{c|ccccc}
x & 0 & & \tfrac12 & & +\infty \\
\hline
\text{Signe de } f''(x) & & - & 0 & + & \\
\hline
\text{Variations de } f' & & \searrow & \ln 2 & \nearrow &
\end{array}
$$

### Q5

#### Solution

Le minimum de $f'$ est $\ln 2$, strictement positif. Ainsi $f'(x)>0$ pour tout $x>0$. **La fonction $f$ est strictement croissante sur $]0\,;\,+\infty[$.**

## Exercice 1 — Partie B — Étude d’une fonction auxiliaire pour la résolution de l’équation $f(x)=x$

### Q1

#### Solution

Pour $x>0$,

$$
\boxed{g'(x)=\frac{x-1}{x}}
$$

Le signe de $g'(x)$ est celui de $x-1$. La fonction $g$ décroît strictement jusqu’à $1$, puis croît strictement. Son minimum est $g(1)=1$, car $\ln 1=0$.

$$
\begin{array}{c|ccccc}
x & 0 & & 1 & & +\infty \\
\hline
\text{Signe de } g'(x) & & - & 0 & + & \\
\hline
\text{Variations de } g & & \searrow & 1 & \nearrow &
\end{array}
$$

### Q2

#### Solution

Pour $x>0$, on a $f(x)=xg(x)$. On peut donc diviser l’équation $f(x)=x$ par $x$ et obtenir l’équation équivalente $g(x)=1$. D’après l’unicité admise dans l’énoncé, **la seule solution est $x=1$.**

## Exercice 1 — Partie C — Étude d’une suite récurrente

### Q1

#### Solution

On prouve par récurrence les trois inégalités demandées.

**Initialisation.** On a $u_0=\frac12$. D’après la factorisation $f(x)=xg(x)$ (partie B, Q2), on obtient

$$
u_1-u_0=u_0\bigl(g(u_0)-1\bigr)
$$

Ce produit est positif ou nul, car $u_0>0$ et $g(u_0)\ge 1$ (partie B, Q1).

De plus, $f$ est croissante et $u_0\le 1$, d’où $u_1\le f(1)$. Or $f(1)=1$. Les trois inégalités sont donc vérifiées au rang $0$.

**Hérédité.** Supposons les inégalités vraies au rang $n$. On a alors $\frac12\le u_{n+1}$ par transitivité. La croissance de $f$ appliquée à $u_n\le u_{n+1}$ donne

$$
u_{n+1}\le u_{n+2}
$$

Appliquée à $u_{n+1}\le1$, elle donne $u_{n+2}\le f(1)$, donc $u_{n+2}\le 1$. La propriété est vraie au rang suivant.

**Conclusion.** Les trois inégalités $\frac12\le u_n$, $u_n\le u_{n+1}$ et $u_{n+1}\le1$ sont vraies pour tout entier naturel.

### Q2

#### Solution

La suite $(u_n)$ est croissante et majorée par $1$. Par le théorème de convergence monotone, **elle converge**.

### Q3

#### Solution

La limite $l$ appartient à $[\frac12\,;\,1]$, par passage à la limite dans l’encadrement. Elle vérifie $f(l)=l$ d’après l’énoncé. La partie B donne l’unique solution positive de cette équation, donc

$$
\boxed{l=1}
$$

## Exercice 2

### Q1

#### Solution

Après une victoire, perdre la partie suivante est le complémentaire de la gagner. Ainsi,

$$
P_{G_1}(D_2)=1-P_{G_1}(G_2)
$$

$$
\boxed{P_{G_1}(D_2)=0{,}3}
$$

### Q2

#### Solution

L’arbre complété est le suivant.

```text
Départ
├─ 0,5 → G₁
│  ├─ 0,7 → G₂
│  └─ 0,3 → D₂
└─ 0,5 → D₁
   ├─ 0,2 → G₂
   └─ 0,8 → D₂
```

### Q3

#### Solution

Les événements $G_1$ et $D_1$ forment une partition. D’après la formule des probabilités totales,

$$
g_2=P(G_1)P_{G_1}(G_2)+P(D_1)P_{D_1}(G_2)
$$

$$
g_2=0{,}5\times 0{,}7+0{,}5\times 0{,}2
$$

$$
\boxed{g_2=0{,}45}
$$

### Q4

#### Solution

**a.** L’arbre complété pour les parties $n$ et $n+1$ est le suivant.

```text
Départ
├─ g_n     → G_n
│  ├─ 0,7 → G_(n+1)
│  └─ 0,3 → D_(n+1)
└─ 1 - g_n → D_n
   ├─ 0,2 → G_(n+1)
   └─ 0,8 → D_(n+1)
```

**b.** Les événements $G_n$ et $D_n$ forment une partition. La formule des probabilités totales appliquée à $G_{n+1}$ donne

$$
g_{n+1}=0{,}7g_n+0{,}2(1-g_n)
$$

En développant,

$$
\boxed{g_{n+1}=0{,}5g_n+0{,}2}
$$

### Q5

#### Solution

**a.** Pour tout entier $n\ge 1$, la relation précédente donne

$$
v_{n+1}=0{,}5g_n+0{,}2-0{,}4
$$

$$
v_{n+1}=0{,}5(g_n-0{,}4)
$$

Donc $v_{n+1}=0{,}5v_n$. De plus, $v_1$ est la différence entre $0{,}5$ et $0{,}4$.

**La suite $(v_n)$ est géométrique de premier terme $v_1=0{,}1$ et de raison $0{,}5$.**

**b.** Le terme général de la suite géométrique est

$$
v_n=0{,}1\times 0{,}5^{n-1}
$$

En revenant à $g_n=v_n+0{,}4$, on obtient

$$
\boxed{g_n=0{,}1\times 0{,}5^{n-1}+0{,}4}
$$

### Q6

#### Solution

Pour tout $n\ge 1$, on a

$$
g_{n+1}-g_n=0{,}1\times 0{,}5^{n-1}(0{,}5-1)
$$

Le produit est strictement négatif, donc **la suite $(g_n)$ est strictement décroissante**.

### Q7

#### Solution

Comme $0{,}5$ est strictement compris entre zéro et un, la puissance $0{,}5^{n-1}$ tend vers zéro. Ainsi,

$$
\boxed{\lim_{n\to+\infty}g_n=0{,}4}
$$

**Selon le modèle de Léa, la probabilité de gagner la $n$-ième partie se rapproche de $40\,\%$ lorsque $n$ augmente.**

### Q8

#### Solution

En remplaçant $g_n$ par son expression et en divisant par $0{,}1$, la condition demandée s’écrit

$$
0{,}5^{n-1}\le 0{,}01
$$

Le logarithme est strictement croissant, donc cette inégalité équivaut à

$$
(n-1)\ln(0{,}5)\le \ln(0{,}01)
$$

Comme $\ln(0{,}5)$ est négatif, la division inverse le sens de l’inégalité.

$$
n\ge 1+\frac{\ln(0{,}01)}{\ln(0{,}5)}
$$

Le membre de droite vaut environ $7{,}644$. **Le plus petit rang est donc $8$.**

### Q9

#### Solution

```python
def seuil(e):
    g = 0.5
    n = 1
    while g > 0.4 + e:
        g = 0.5 * g + 0.2
        n = n + 1
    return n
```

En calcul exact, la variable `g` contient $g_n$ à chaque test. La boucle s’arrête puisque $g_n$ tend vers $0{,}4$ et que $e>0$. Elle s’arrête au premier rang où $g_n\le 0{,}4+e$. Par décroissance, tous les termes suivants satisfont aussi cette inégalité.

En Python, les arrondis peuvent modifier le rang renvoyé pour de très petites valeurs de `e`.

## Exercice 3

### Q1

#### Solution

Pour $n\ge 1$, on divise le numérateur et le dénominateur de la borne supérieure par $n^2$.

$$
\frac{3n^2+4n+7}{6n^2+1}=\frac{3+4/n+7/n^2}{6+1/n^2}
$$

Le quotient tend vers $\frac{3}{6}$, soit $\frac12$. Comme $u_n$ est encadré par $\frac12$ et ce quotient, le théorème des gendarmes donne

$$
\boxed{\lim_{n\to+\infty}u_n=\tfrac12}
$$

**L’affirmation 1 est vraie.**

### Q2

#### Solution

Une fonction dérivable convexe sur un intervalle a une dérivée croissante sur cet intervalle. Sur le graphique du sujet PDF (page 5), le point d’abscisse $1$ est plus haut que le point d’abscisse $3$. On a donc $h'(1)>h'(3)$, ce qui contredit la croissance de la dérivée sur $[-1\,;\,3]$. **L’affirmation 2 est fausse.**

### Q3

#### Solution

Le premier chiffre peut être $0$, comme les trois autres. Il y a $10^4$ suites de quatre chiffres, dont $9^4$ sans aucun zéro. Pour chaque suite de chiffres, il y a $3$ choix pour la première lettre et $2$ pour la seconde, qui doit être distincte. Le nombre $N$ de codes recherchés vaut donc

$$
N=(10^4-9^4)\times 3\times 2
$$

$$
\boxed{N=20\,634}
$$

**L’affirmation 3 est vraie.**

### Q4

#### Solution

Pour $x>0$, la règle du produit donne $f'(x)=\ln x+1$. En remplaçant $f$ et $f'$,

$$
xf'(x)-f(x)=x(\ln x+1)-x\ln x
$$

Après simplification, $xf'(x)-f(x)=x$ pour tout $x>0$. **L’affirmation 4 est vraie.**

## Exercice 4 — Partie A

### Q1

#### Solution

Notons $F(x,y,z)$ l’expression $2x+2y-3z+1$. En substituant les coordonnées des trois points, on obtient

$$
F(1,0,1)=0
$$

$$
F(2,-1,1)=0
$$

$$
F(-4,-6,5)=-34
$$

**Les points $A$ et $B$ appartiennent au plan. Le point $C$ est hors du plan.**

### Q2

#### Solution

En substituant les coordonnées de $C'$, on trouve $F(0,-2,-1)=0$. Le point $C'$ appartient donc à $(P)$. Un vecteur normal $\vec n$ au plan a pour coordonnées $(2\,;\,2\,;\,-3)$. Or

$$
\overrightarrow{CC'}=\begin{pmatrix}4\\4\\-6\end{pmatrix}
$$

$$
\overrightarrow{CC'}=2\vec n
$$

La droite $(CC')$ est perpendiculaire à $(P)$ et le rencontre en $C'$. **Le point $C'$ est le projeté orthogonal de $C$ sur $(P)$.**

### Q3

#### Solution

La droite $(AB)$ passe par $A(1\,;\,0\,;\,1)$. Un vecteur directeur est $\overrightarrow{AB}$, de coordonnées $(1\,;\,-1\,;\,0)$. Une représentation paramétrique, avec $t$ réel, est

$$
\boxed{\begin{pmatrix}x\\y\\z\end{pmatrix}=\begin{pmatrix}1\\0\\1\end{pmatrix}+t\begin{pmatrix}1\\-1\\0\end{pmatrix}}
$$

### Q4

#### Solution

Puisque $H$ appartient à $(AB)$, on l’écrit $H(1+t\,;\,-t\,;\,1)$. Le vecteur $\overrightarrow{HC}$ a alors pour coordonnées $(-5-t\,;\,-6+t\,;\,4)$. Son produit scalaire avec $\overrightarrow{AB}$ est

$$
\overrightarrow{HC}\cdot\overrightarrow{AB}=(-5-t)-(-6+t)
$$

L’orthogonalité impose $1-2t=0$, donc $t=\frac12$. Ainsi,

$$
\boxed{H\left(\tfrac32\,;\,-\tfrac12\,;\,1\right)}
$$

## Exercice 4 — Partie B

### Q1

#### Solution

Dans le repère orthonormé, on additionne les carrés des trois coordonnées de $\overrightarrow{HC}$.

$$
\|\overrightarrow{HC}\|^2=2\left(\tfrac{11}{2}\right)^2+4^2
$$

$$
\|\overrightarrow{HC}\|^2=\frac{153}{2}
$$

Puisque $153=9\times 17$, on obtient

$$
\boxed{\|\overrightarrow{HC}\|=3\sqrt{\frac{17}{2}}}
$$

### Q2

#### Solution

Le point $H$ est le pied de la hauteur issue de $C$ sur $(AB)$.

Les coordonnées de $\overrightarrow{AB}$ sont $(1\,;\,-1\,;\,0)$. La longueur $AB$ vaut donc $\sqrt{2}$. En prenant $[AB]$ comme base,

$$
S=\frac{AB\times HC}{2}
$$

$$
\boxed{S=\frac{3\sqrt{17}}{2}}
$$

## Exercice 4 — Partie C

### Q1

#### Solution

Comme $H$ et $C'$ appartiennent à $(P)$, la droite qui les relie est contenue dans ce plan. Elle est donc perpendiculaire à $(CC')$, la droite de projection. Le triangle $HCC'$ est rectangle en $C'$.

Pour l’angle $\alpha=\widehat{CHC'}$, le côté adjacent est $[HC']$ et l’hypoténuse est $[HC]$. Il vient

$$
\cos(\alpha)=\frac{HC'}{HC}
$$

En utilisant $HC'=\sqrt{\frac{17}{2}}$ et la longueur calculée en partie B,

$$
\boxed{\cos(\alpha)=\frac13}
$$

### Q2

#### Solution

**a.** Le vecteur $\overrightarrow{CC'}$ est orthogonal à $\overrightarrow{AB}$, puisque la droite $(AB)$ est contenue dans le plan de projection. Le vecteur $\overrightarrow{HC}$ est lui aussi orthogonal à $\overrightarrow{AB}$ par définition de $H$. Par la relation de Chasles,

$$
\overrightarrow{HC'}=\overrightarrow{HC}+\overrightarrow{CC'}
$$

Par distributivité, $\overrightarrow{AB}\cdot\overrightarrow{HC'}=0$. Les droites $(C'H)$ et $(AB)$ se coupent en $H$. **Elles sont perpendiculaires.**

**b.** Le triangle $ABC'$ a pour base $[AB]$ et pour hauteur associée $HC'$.

$$
S'=\frac{AB\times HC'}{2}
$$

En utilisant les longueurs $AB=\sqrt{2}$ et $HC'=\sqrt{\frac{17}{2}}$, on obtient

$$
\boxed{S'=\frac{\sqrt{17}}2}
$$

**c.** Les deux triangles ont la même base $[AB]$. Le rapport de leurs aires est donc le rapport $\frac{HC'}{HC}$ de leurs hauteurs, qui vaut $\cos(\alpha)$ d’après la Q1.

$$
\boxed{S'=S\cos(\alpha)}
$$

## Bilan

La croissance de $f$ sert à propager l’encadrement de la suite récurrente et l’unicité du point fixe permet d’identifier sa limite. Dans l’exercice 2, les probabilités totales fournissent la récurrence et l’écart à la limite permet de traiter les questions de seuil. En géométrie, la base commune aux deux triangles ramène le rapport des aires à celui des hauteurs.

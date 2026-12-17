# Bac général Terminale — Mathématiques (spécialité) (septembre) 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/ff1d16e23cf20148f01a503e4b14d2668d3af7b1#diff-314ae988e532ed464c34fbc8bd59a8a78a1c386e8b16d16a34028ae74e85bb9c) |

## Présentation du sujet

L’épreuve de quatre heures comprend trois exercices communs sur les probabilités, la géométrie dans l’espace et l’étude de fonctions. Le quatrième exercice est à choisir entre les suites (A) et le logarithme (B). Les deux options sont corrigées ci-dessous. Les repères Q1 à Q36 se suivent et chaque question porte aussi son numéro dans le sujet. L’annexe de l’exercice 3 est à compléter et à rendre avec la copie.

## Exercice 1 — Commun à tous les candidats (4 points)

### Q1

**Question 1 du sujet**

#### Solution

On branche d’abord selon la nature du courriel, puis selon son classement. « non S » et « non I » désignent les événements contraires.

```text
Départ
├── 0,08 → S
│   ├── 0,9  → I
│   └── 0,1  → non I
└── 0,92 → non S
    ├── 0,01 → I
    └── 0,99 → non I
```

### Q2

**Question 2.a du sujet**

#### Solution

La probabilité de l’intersection est le produit des poids du chemin qui passe par $S$ puis par $I$.

$$
P(S\cap I)=P(S)P(I\mid S)
$$

$$
P(S\cap I)=0{,}08\times0{,}9
$$

$$
\boxed{P(S\cap I)=0{,}072}
$$

### Q3

**Question 2.b du sujet**

#### Solution

Les événements $S$ et $\overline S$ forment une partition. La formule des probabilités totales donne

$$
P(I)=P(S)P(I\mid S)+P(\overline S)P(I\mid\overline S)
$$

$$
P(I)=0{,}072+0{,}92\times0{,}01
$$

$$
\boxed{P(I)=0{,}0812}
$$

### Q4

**Question 2.c du sujet**

#### Solution

Puisque $P(I)$ est strictement positive, la définition de la probabilité conditionnelle donne

$$
P(S\mid I)=\frac{P(S\cap I)}{P(I)}
$$

$$
P(S\mid I)=\frac{0{,}072}{0{,}0812}
$$

$$
\boxed{P(S\mid I)\approx 0{,}89}
$$

### Q5

**Question 3.a du sujet**

#### Solution

Le modèle avec remise donne 50 épreuves de Bernoulli indépendantes de même probabilité de succès $0{,}08$, le succès étant d’obtenir un spam. Comme $Z$ compte les succès, **$Z$ suit la loi binomiale de paramètres $50$ et $0{,}08$.**

### Q6

**Question 3.b du sujet**

#### Solution

L’événement contraire d’« obtenir au moins deux spams » est « obtenir zéro ou un spam ». Si $p_0$ et $p_1$ désignent respectivement les probabilités d’obtenir zéro et un spam, la loi binomiale donne

$$
p_0=0{,}92^{50}
$$

$$
p_1=50\times0{,}08\times0{,}92^{49}
$$

La probabilité demandée est $1-p_0-p_1$. Au centième, elle vaut **$0{,}92$**.

## Exercice 2 — Commun à tous les candidats (5 points)

### Q7

**Question 1 du sujet**

#### Solution

Pour $t=-2$, la représentation paramétrique de $\Delta$ donne

$$
(1+2(-2)\,;-2+(-2)\,;4-(-2))=(-3\,;-4\,;6)
$$

Le point $N$ appartient à $\Delta$. **Réponse B.**

### Q8

**Question 2 du sujet**

#### Solution

On soustrait les coordonnées de $A$ à celles de $B$, dans l’ordre des axes.

$$
\overrightarrow{AB}=\begin{pmatrix}2-1\\1-0\\0-2\end{pmatrix}
$$

$$
\boxed{\overrightarrow{AB}=\begin{pmatrix}1\\1\\-2\end{pmatrix}}
$$

**Réponse C.**

### Q9

**Question 3 du sujet**

#### Solution

La représentation paramétrique proposée en B donne $B$ pour $t=0$. Elle donne $A$ pour $t=1$. Son vecteur directeur est $\overrightarrow{BA}$. Elle représente donc la droite $(AB)$. **Réponse B.**

### Q10

**Question 4 du sujet**

#### Solution

Un vecteur directeur de $\Delta$ a pour coordonnées $(2\,;1\,;-1)$. Il est normal au plan recherché, qui admet donc une équation de la forme $2x+y-z+d=0$. En remplaçant les coordonnées par celles de $C$, on obtient

$$
2\times0+1-2+d=0
$$

Ainsi, $d$ vaut $1$.

$$
\boxed{2x+y-z+1=0}
$$

**Réponse B.**

### Q11

**Question 5 du sujet**

#### Solution

Par la relation de Chasles et la définition de $D$,

$$
\overrightarrow{AD}=\overrightarrow{OD}-\overrightarrow{OA}
$$

$$
\overrightarrow{AD}=2\overrightarrow{OA}-\overrightarrow{OB}-\overrightarrow{OC}
$$

$$
\overrightarrow{AD}=-\overrightarrow{AB}-\overrightarrow{AC}
$$

Le vecteur $\overrightarrow{AD}$ est une combinaison linéaire de $\overrightarrow{AB}$ et $\overrightarrow{AC}$. Les trois vecteurs sont coplanaires. **Réponse A.**

## Exercice 3 — Partie I (exercice commun, 6 points)

### Q12

**Question 1 du sujet**

#### Solution

Quand $x$ tend vers $-\infty$, les termes $x$ et $-\mathrm e^{-2x}$ tendent tous deux vers $-\infty$.

$$
\boxed{\lim_{x\to-\infty}f(x)=-\infty}
$$

Quand $x$ tend vers $+\infty$, le terme $-\mathrm e^{-2x}$ tend vers zéro.

$$
\boxed{\lim_{x\to+\infty}f(x)=+\infty}
$$

### Q13

**Question 2 du sujet**

#### Solution

La fonction $f$ est dérivable sur $\mathbb R$ et, pour tout réel $x$,

$$
f'(x)=1+2\mathrm e^{-2x}
$$

L’exponentielle est strictement positive. La dérivée est donc strictement positive et **$f$ est strictement croissante sur $\mathbb R$**.

$$
\begin{array}{c|ccc}
x & -\infty & & +\infty \\
\hline
f'(x) & & + & \\
\hline
f(x) & -\infty & \nearrow & +\infty
\end{array}
$$

### Q14

**Question 3 du sujet**

#### Solution

La fonction $f$ est continue sur $\mathbb R$. Elle vérifie $f(0)=-1$. De plus, $f(1)=1-\mathrm e^{-2}$ est strictement positif.

Le théorème des valeurs intermédiaires assure l’existence d’une solution $\alpha$ dans $]0\,;1[$. La stricte croissance de $f$ assure son unicité sur $\mathbb R$.

À la calculatrice, $f(0{,}426)$ est négatif et $f(0{,}427)$ est positif. Par croissance,

$$
\alpha\in]0{,}426\,;0{,}427[
$$

$$
\boxed{\alpha\approx0{,}43}
$$

### Q15

**Question 4 du sujet**

#### Solution

Comme $f$ est strictement croissante et s’annule en $\alpha$, comparer $x$ à $\alpha$ donne le signe de $f(x)$.

$$
\begin{array}{c|ccccc}
x & -\infty & & \alpha & & +\infty \\
\hline
\text{Signe de }f(x) & & - & 0 & + &
\end{array}
$$

## Exercice 3 — Partie II

### Q16

**Question 1.a du sujet**

#### Solution

Posons $r(t)=t^2+\mathrm e^{-2t}$. Cette fonction est dérivable et strictement positive sur $\mathbb R$. Ainsi $h=\sqrt r$ est dérivable sur $\mathbb R$, avec

$$
h'(t)=\frac{r'(t)}{2\sqrt{r(t)}}
$$

$$
r'(t)=2t-2\mathrm e^{-2t}
$$

Comme le numérateur $r'(t)$ vaut $2f(t)$, on obtient, pour tout réel $t$,

$$
\boxed{h'(t)=\frac{f(t)}{\sqrt{t^2+\mathrm e^{-2t}}}}
$$

### Q17

**Question 1.b du sujet**

#### Solution

Le dénominateur de $h'(t)$ est strictement positif. D’après le signe de $f$, la distance $h$ décroît strictement sur $]-\infty\,;\alpha]$. Elle croît strictement sur $[\alpha\,;+\infty[$.

Son minimum est atteint uniquement pour $t=\alpha$, au point **$A(\alpha\,;\mathrm e^{-\alpha})$** de la courbe $\mathcal C$.

Sur l’annexe, repérer le point où $\Gamma$ coupe l’axe des abscisses. À la verticale de ce point, placer $A$ sur la courbe $\mathcal C$. Son abscisse est proche de $0{,}43$ et son ordonnée de $0{,}65$.

### Q18

**Question 2.a du sujet**

#### Solution

Le coefficient directeur de la tangente à la courbe de $g$ en $A$ est $g'(\alpha)$. Comme $g'(x)=-\mathrm e^{-x}$, on a

$$
\boxed{m_T=-\mathrm e^{-\alpha}}
$$

### Q19

**Question 2.b du sujet**

#### Solution

Puisque $f(\alpha)=0$, on a

$$
\mathrm e^{-2\alpha}=\alpha
$$

Comme $\alpha$ est strictement positif, $(OA)$ a bien le coefficient directeur $\mathrm e^{-\alpha}/\alpha$. Le produit des coefficients directeurs vaut

$$
m_{(OA)}m_T=-\frac{\mathrm e^{-2\alpha}}{\alpha}
$$

$$
m_{(OA)}m_T=-1
$$

Le repère étant orthonormé, **$(OA)$ et $T$ sont perpendiculaires.**

Sur l’annexe, tracer $(OA)$ en joignant $O$ à $A$. La tangente $T$ a pour équation

$$
y=\mathrm e^{-\alpha}(1+\alpha-x)
$$

Pour la tracer, joindre $A$ au point $(1+\alpha\,;0)$ de l’axe des abscisses, d’abscisse proche de $1{,}43$.

## Exercice A — Au choix (5 points)

### Q20

**Question 1 du sujet**

#### Solution

En appliquant les relations de récurrence au rang zéro, on obtient

$$
u_1=\frac{3\times16+2\times5}{5}
$$

$$
\boxed{u_1=11{,}6}
$$

$$
v_1=\frac{16+5}{2}
$$

$$
\boxed{v_1=10{,}5}
$$

### Q21

**Question 2.a du sujet**

#### Solution

Pour tout entier naturel $n$,

$$
w_{n+1}=\frac{3u_n+2v_n}{5}-\frac{u_n+v_n}{2}
$$

La réduction au dénominateur $10$ donne

$$
w_{n+1}=\frac{u_n-v_n}{10}
$$

Donc $w_{n+1}=0{,}1w_n$. La suite $(w_n)$ est géométrique de raison $0{,}1$ et de premier terme $w_0=16-5$, soit $11$. Pour tout entier naturel $n$,

$$
\boxed{w_n=11(0{,}1)^n}
$$

### Q22

**Question 2.b du sujet**

#### Solution

Le coefficient $11$ et toutes les puissances de $0{,}1$ sont strictement positifs. Comme la raison appartient à $]0\,;1[$, ces puissances tendent vers zéro.

$$
\boxed{w_n>0}
$$

$$
\boxed{\lim_{n\to+\infty}w_n=0}
$$

### Q23

**Question 3.a du sujet**

#### Solution

Pour tout entier naturel $n$,

$$
u_{n+1}-u_n=\frac{3u_n+2v_n}{5}-u_n
$$

$$
u_{n+1}-u_n=\frac{-2(u_n-v_n)}5
$$

$$
\boxed{u_{n+1}-u_n=-0{,}4w_n}
$$

### Q24

**Question 3.b du sujet**

#### Solution

Comme $w_n$ est strictement positif à tout rang, $-0{,}4w_n$ est strictement négatif. Il en résulte que **la suite $(u_n)$ est strictement décroissante**.

### Q25

**Question 3.c du sujet**

#### Solution

Montrons par récurrence que $u_n\geq5$ pour tout entier naturel $n$. Au rang zéro, $u_0$ vaut $16$, donc $u_0\geq5$.

Supposons que $u_n\geq5$ à un rang $n$. Le sujet donne $v_n\geq5$. Les coefficients de $u_n$ et $v_n$ dans la formule de $u_{n+1}$ sont positifs. Ainsi,

$$
u_{n+1}\geq\frac{3\times5+2\times5}{5}
$$

Le membre de droite vaut $5$. La propriété est donc héréditaire. Par récurrence, **$u_n\geq5$ pour tout $n$**.

La suite $(u_n)$ étant décroissante et minorée par $5$, **elle converge vers une limite finie $\ell$**.

### Q26

**Question 4.a du sujet**

#### Solution

La suite $(u_n)$ converge vers $\ell$. Le sujet admet que $(v_n)$ converge vers $\ell'$.

La suite $(w_n)$, leur différence, converge donc vers $\ell-\ell'$. Or sa limite est zéro. Par unicité de la limite, $\ell-\ell'=0$, ce qui donne

$$
\boxed{\ell=\ell'}
$$

### Q27

**Question 4.b du sujet**

#### Solution

Pour tout entier naturel $n$, la définition de $c_{n+1}$ et les relations de récurrence donnent

$$
c_{n+1}=5\times\frac{3u_n+2v_n}{5}+4\times\frac{u_n+v_n}{2}
$$

$$
c_{n+1}=5u_n+4v_n
$$

Ainsi $c_{n+1}=c_n$. Le premier terme $c_0$ vaut $5\times16+4\times5$, soit $100$. La suite $(c_n)$ est constante et, pour tout entier naturel $n$,

$$
\boxed{c_n=100}
$$

### Q28

**Question 4.c du sujet**

#### Solution

On passe à la limite dans l’égalité $5u_n+4v_n=100$.

$$
5\ell+4\ell'=100
$$

Comme $\ell'=\ell$, on obtient

$$
9\ell=100
$$

La valeur commune de $\ell$ et $\ell'$ est **$\dfrac{100}{9}$**.

## Exercice B — Partie I (exercice au choix, 5 points)

### Q29

**Question 1 du sujet**

#### Solution

Sur $]0\,;+\infty[$, le dénominateur $x$ est strictement positif. L’équation $f(x)=0$ équivaut donc à

$$
2\ln(x)-1=0
$$

$$
\ln(x)=\frac12
$$

La fonction exponentielle est la réciproque du logarithme. Il y a ainsi une unique solution.

$$
\boxed{\alpha=\mathrm e^{1/2}}
$$

$$
\boxed{\alpha\approx1{,}65}
$$

### Q30

**Question 2 du sujet**

#### Solution

Sur la figure, la courbe coupe l’axe des abscisses à l’abscisse $\alpha$. Sur la portion représentée, elle est sous l’axe à gauche de $\alpha$ et au-dessus à droite. Sur tout le domaine, cette lecture est confirmée par le signe du numérateur $2\ln(x)-1$, strictement croissant et nul en $\alpha$, puisque le dénominateur $x$ est positif.

$$
\begin{array}{c|ccccc}
x & 0 & & \alpha & & +\infty \\
\hline
\text{Signe de }f(x) & & - & 0 & + &
\end{array}
$$

## Exercice B — Partie II

### Q31

**Question 1.a du sujet**

#### Solution

Quand $x$ tend vers zéro par valeurs positives, $\ln(x)$ tend vers $-\infty$. Les deux termes $\bigl(\ln(x)\bigr)^2$ et $-\ln(x)$ tendent donc vers $+\infty$.

$$
\boxed{\lim_{x\to0^+}g(x)=+\infty}
$$

### Q32

**Question 1.b du sujet**

#### Solution

Pour $x>0$,

$$
g(x)=\ln(x)\bigl(\ln(x)-1\bigr)
$$

Quand $x$ tend vers $+\infty$, chacun des facteurs tend vers $+\infty$.

$$
\boxed{\lim_{x\to+\infty}g(x)=+\infty}
$$

### Q33

**Question 2 du sujet**

#### Solution

La fonction logarithme est dérivable sur $]0\,;+\infty[$, de dérivée $x\mapsto 1/x$. Par dérivation du carré et de la différence, on obtient, pour tout $x>0$,

$$
g'(x)=2\ln(x)\times\frac1x-\frac1x
$$

$$
g'(x)=\frac{2\ln(x)-1}{x}
$$

$$
\boxed{g'(x)=f(x)}
$$

### Q34

**Question 3 du sujet**

#### Solution

Le signe de $g'$ est celui de $f$. Ainsi, $g$ est strictement décroissante jusqu’à $\alpha$, puis strictement croissante. Comme $\ln(\alpha)=1/2$,

$$
g(\alpha)=\left(\frac12\right)^2-\frac12
$$

Le minimum est atteint en $\alpha=\mathrm e^{1/2}$ et vaut **$-\dfrac14$**.

$$
\begin{array}{c|ccccc}
x & 0^+ & & \alpha & & +\infty \\
\hline
g'(x) & & - & 0 & + & \\
\hline
g(x) & +\infty & \searrow & -\dfrac14 & \nearrow & +\infty
\end{array}
$$

### Q35

**Question 4 du sujet**

#### Solution

Soit $m>-1/4$. La limite de $g$ en zéro par valeurs positives est $+\infty$. On peut donc choisir $a$ dans $]0\,;\alpha[$ avec $g(a)>m$.

La limite en $+\infty$ permet de même de choisir $b>\alpha$ avec $g(b)>m$. Comme $g(\alpha)<m$, la continuité et le théorème des valeurs intermédiaires donnent une solution dans $]a\,;\alpha[$ et une dans $]\alpha\,;b[$.

La stricte monotonie de $g$ sur chacun des intervalles $]0\,;\alpha]$ et $[\alpha\,;+\infty[$ assure l’unicité sur chacun d’eux. Ainsi, **l’équation $g(x)=m$ admet exactement deux solutions**.

### Q36

**Question 5 du sujet**

#### Solution

On utilise la factorisation $g(x)=\ln(x)(\ln(x)-1)$. Le produit est nul si et seulement si $\ln(x)=0$ ou $\ln(x)=1$. En appliquant l’exponentielle, on obtient l’ensemble des solutions

$$
\boxed{\mathcal S=\{1,\mathrm e\}}
$$

## Bilan

L’arbre et la loi binomiale donnent les probabilités de l’exercice 1. En géométrie, les cinq réponses sont **B, C, B, B, A**. Dans l’exercice 3, le point de distance minimale se construit à l’abscisse du zéro de $f$ et la tangente en ce point est perpendiculaire à $(OA)$.

L’option A donne une limite commune de $100/9$. Dans l’option B, le minimum vaut $-1/4$ et est atteint en $\sqrt{\mathrm e}$. Les zéros sont $1$ et $\mathrm e$.

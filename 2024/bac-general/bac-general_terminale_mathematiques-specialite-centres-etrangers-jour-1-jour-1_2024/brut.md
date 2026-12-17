# Bac général Terminale — Mathématiques (spécialité) — Centres étrangers, jour 1 — 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | Claude Opus 5.5 | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/0bd076f7d0892ba44fe4fd84a83f9078f91132a4#diff-a399f23421f10e60bcf0b9535a5b067ef7b755dde7e6b02e2d72eaaa7f7504cb) |

## Présentation du sujet

Épreuve écrite de l'enseignement de spécialité mathématiques du baccalauréat général, session 2024, centres étrangers, jour 1 (sujet 24-MATJ1G11). L'épreuve dure 4 heures. Les calculatrices avec mode examen actif et les calculatrices sans mémoire de type « collège » sont autorisées. Le sujet comporte quatre exercices notés chacun sur 5 points :

- **Exercice 1** : dérivée et sens de variation d'une fonction quotient (partie A), puis probabilités conditionnelles appliquées à un test antidopage et à sa valeur prédictive positive (partie B) ;
- **Exercice 2** : étude de la fonction $x\mapsto 2x\,\mathrm{e}^{-x}$ sur $[0\,;1]$, suite récurrente associée, convergence vers $\ln 2$ et algorithme de seuil en Python ;
- **Exercice 3** : équations différentielles $y'=y$ et $y'=y-\cos x-3\sin x$, solution vérifiant une condition initiale, calcul d'une intégrale ;
- **Exercice 4** : géométrie dans l'espace : vecteur normal et équation d'un plan, hauteurs d'un tétraèdre, intersection de deux droites, projeté orthogonal et distance d'un point à un plan.

## Exercice 1 — Partie A

### Q1

#### Solution

Pour tout $x\in[0\,;1]$, on a $0{,}93x+0{,}03\ge 0{,}03$ : le dénominateur ne s'annule pas sur $[0\,;1]$. La fonction $f$ est donc dérivable sur cet intervalle, comme quotient de deux fonctions affines dont le dénominateur ne s'annule pas.

On pose $u(x)=0{,}96x$ et $v(x)=0{,}93x+0{,}03$. Alors $u'(x)=0{,}96$ et $v'(x)=0{,}93$.

Pour tout $x\in[0\,;1]$ :

$$
\begin{aligned}
f'(x) &= \frac{u'(x)\,v(x)-u(x)\,v'(x)}{v(x)^2} \\
&= \frac{0{,}96\,(0{,}93x+0{,}03)-0{,}96x\times 0{,}93}{(0{,}93x+0{,}03)^2} \\
&= \frac{0{,}96\times 0{,}93x+0{,}96\times 0{,}03-0{,}96\times 0{,}93x}{(0{,}93x+0{,}03)^2} \\
&= \frac{0{,}96\times 0{,}03}{(0{,}93x+0{,}03)^2}
\end{aligned}
$$

Comme $0{,}96\times 0{,}03=0{,}0288$, on obtient, pour tout $x\in[0\,;1]$ :

$$
\boxed{f'(x)=\frac{0{,}0288}{(0{,}93x+0{,}03)^2}}
$$

### Q2

#### Solution

Sur $[0\,;1]$, le numérateur $0{,}0288$ est strictement positif. Le dénominateur est le carré d'un nombre non nul, donc il est strictement positif.

Ainsi $f'(x)>0$ pour tout $x\in[0\,;1]$.

**La fonction $f$ est strictement croissante sur $[0\,;1]$.** Elle croît de $f(0)=0$ à $f(1)=1$, car $0{,}93+0{,}03=0{,}96$.

## Exercice 1 — Partie B

### Q1

#### Solution

On suppose d'abord $0<x<1$ pour que les événements $D$ et $\overline{D}$ aient tous deux une probabilité non nulle.

L'énoncé donne $P(D)=x$ et les probabilités conditionnelles $P_D(T)=0{,}96$ et $P_{\overline{D}}(T)=0{,}03$.

Les probabilités des branches issues d'un même nœud ont pour somme $1$. On en déduit $P_D(\overline{T})=0{,}04$ et $P_{\overline{D}}(\overline{T})=0{,}97$.

Arbre complété (« non D » et « non T » désignent les événements contraires $\overline{D}$ et $\overline{T}$) :

```text
Sportif
├── D : x
│   ├── T : 0,96
│   └── non T : 0,04
└── non D : 1 − x
    ├── T : 0,03
    └── non T : 0,97
```

### Q2

#### Solution

D'après la formule des probabilités composées :

$$
P(D\cap T)=P(D)\times P_D(T)
$$

$$
\boxed{P(D\cap T)=0{,}96x}
$$

### Q3

#### Solution

Les événements $D$ et $\overline{D}$ forment une partition de l'univers. D'après la formule des probabilités totales :

$$
\begin{aligned}
P(T) &= P(D\cap T)+P(\overline{D}\cap T) \\
&= 0{,}96x+(1-x)\times 0{,}03 \\
&= 0{,}96x+0{,}03-0{,}03x
\end{aligned}
$$

$$
\boxed{P(T)=0{,}93x+0{,}03}
$$

Les formules des questions 2 et 3 restent valables aux bornes.

- Si $x=0$, aucun sportif n'est dopé, donc $P(D\cap T)=0$ et $P(T)=0{,}03$.
- Si $x=1$, tous sont dopés, donc $D\cap T$ et $T$ ont la même probabilité $0{,}96$.

### Q4

#### Solution

Le sportif est choisi au hasard parmi les $1000$ sportifs testés, dont $50$ sont dopés. Donc $x=\dfrac{50}{1000}$, soit $x=0{,}05$.

La probabilité cherchée est $P_T(D)$. D'après les questions 2 et 3, avec $P(T)>0$ :

$$
\begin{aligned}
P_T(D) &= \frac{P(D\cap T)}{P(T)} \\
&= \frac{0{,}96x}{0{,}93x+0{,}03} \\
&= f(x)
\end{aligned}
$$

Pour $x=0{,}05$, on a donc $P_T(D)=f(0{,}05)$, avec :

$$
\begin{aligned}
f(0{,}05) &= \frac{0{,}96\times 0{,}05}{0{,}93\times 0{,}05+0{,}03} \\
&= \frac{0{,}048}{0{,}0765} \\
&= \frac{32}{51}
\end{aligned}
$$

$$
\boxed{P_T(D)\approx 0{,}63}
$$

### Q5.a

#### Solution

La valeur prédictive positive du test est $P_T(D)$. Pour tout $x\in[0\,;1]$, on a $P(T)\ge 0{,}03>0$. Le calcul de la question 4 donne donc $P_T(D)=f(x)$.

Comme $0{,}93x+0{,}03>0$, l'inéquation $f(x)\ge 0{,}9$ équivaut successivement à :

$$
\begin{aligned}
0{,}96x &\ge 0{,}9\,(0{,}93x+0{,}03) \\
0{,}96x &\ge 0{,}837x+0{,}027 \\
0{,}123x &\ge 0{,}027 \\
x &\ge \frac{27}{123}
\end{aligned}
$$

Or $\dfrac{27}{123}=\dfrac{9}{41}$ et $\dfrac{9}{41}\approx 0{,}2195$.

**La valeur prédictive positive est supérieure ou égale à $0{,}9$ si et seulement si $x\ge\dfrac{9}{41}$.** Le seuil arrondi au centième est **$0{,}22$**, soit environ 22 %.

### Q5.b

#### Solution

En ne testant que les sportifs les plus performants, supposés plus fréquemment dopés, on augmente la proportion $x$ de sportifs dopés parmi les sportifs testés.

La valeur prédictive positive vaut $f(x)$. D'après la partie A (question 2), la fonction $f$ est strictement croissante sur $[0\,;1]$.

**Sous cette hypothèse, le ciblage augmente la valeur prédictive positive du test. Un sportif contrôlé positif a une probabilité plus grande d'être réellement dopé.**

## Exercice 2

### Q1.a

#### Solution

Pour $x\in[0\,;1]$, l'équation $f(x)=x$ équivaut successivement à :

$$
\begin{aligned}
2x\,\mathrm{e}^{-x}-x &= 0 \\
x\left(2\,\mathrm{e}^{-x}-1\right) &= 0
\end{aligned}
$$

Un produit est nul si et seulement si l'un de ses facteurs est nul : $x=0$ ou $2\,\mathrm{e}^{-x}=1$.

La seconde égalité équivaut à $\mathrm{e}^{-x}=\dfrac{1}{2}$, puis à $-x=\ln\dfrac{1}{2}$, c'est-à-dire à $x=\ln 2$.

Les deux valeurs $0$ et $\ln 2\approx 0{,}693$ appartiennent à $[0\,;1]$.

$$
\boxed{\mathcal{S}=\{0\,;\,\ln 2\}}
$$

### Q1.b

#### Solution

On dérive le produit $2x\times\mathrm{e}^{-x}$, sachant que la dérivée de $x\mapsto\mathrm{e}^{-x}$ est $x\mapsto -\mathrm{e}^{-x}$. Pour tout $x\in[0\,;1]$ :

$$
\begin{aligned}
f'(x) &= 2\,\mathrm{e}^{-x}+2x\times\left(-\mathrm{e}^{-x}\right) \\
&= 2\,\mathrm{e}^{-x}-2x\,\mathrm{e}^{-x}
\end{aligned}
$$

$$
\boxed{f'(x)=2(1-x)\,\mathrm{e}^{-x}}
$$

### Q1.c

#### Solution

Pour tout $x\in[0\,;1]$, on a $\mathrm{e}^{-x}>0$ et $1-x\ge 0$. Le facteur $1-x$ ne s'annule qu'en $x=1$.

Donc $f'(x)>0$ sur $[0\,;1[$ et $f'(1)=0$. La fonction $f$ est strictement croissante sur $[0\,;1]$.

On a $f(0)=0$ et $f(1)=\dfrac{2}{\mathrm{e}}\approx 0{,}74$.

$$
\begin{array}{c|ccc}
x & 0 & & 1 \\
\hline
\text{signe de } f'(x) & & + & 0 \\
\hline
\text{variations de } f & 0 & \nearrow & \dfrac{2}{\mathrm{e}}
\end{array}
$$

### Q2.a

#### Solution

Pour tout entier naturel $n$, on note $P(n)$ la propriété : « $0\le u_n<u_{n+1}\le 1$ ».

**Initialisation.** On a $u_0=0{,}1$ et $u_1=0{,}2\,\mathrm{e}^{-0{,}1}$, soit $u_1\approx 0{,}181$. Donc $0\le u_0<u_1\le 1$ : la propriété $P(0)$ est vraie.

**Hérédité.** Soit $n$ un entier naturel tel que $P(n)$ est vraie, c'est-à-dire $0\le u_n<u_{n+1}\le 1$.

Les quatre nombres de cet encadrement appartiennent à $[0\,;1]$, intervalle sur lequel $f$ est strictement croissante (question 1.c). En leur appliquant $f$, on conserve les inégalités : $f(0)\le f(u_n)<f(u_{n+1})\le f(1)$.

Or $f(0)=0$ et $f(1)=\dfrac{2}{\mathrm{e}}<1$ puisque $\mathrm{e}>2$. Par définition de la suite, $f(u_n)=u_{n+1}$ et $f(u_{n+1})=u_{n+2}$.

On obtient $0\le u_{n+1}<u_{n+2}\le 1$ : la propriété $P(n+1)$ est vraie.

**Conclusion.** La propriété est vraie au rang $0$ et héréditaire. Par récurrence, **pour tout entier naturel $n$, $0\le u_n<u_{n+1}\le 1$**.

### Q2.b

#### Solution

D'après la question 2.a, la suite $(u_n)$ est strictement croissante et majorée par $1$.

**D'après le théorème de convergence monotone, la suite $(u_n)$ est convergente.**

### Q3

#### Solution

On note $\ell$ la limite de la suite $(u_n)$.

- Pour tout $n$, $0\le u_n\le 1$ ; par passage à la limite dans ces inégalités larges, $\ell\in[0\,;1]$.
- La fonction $f$ est dérivable, donc continue, sur $[0\,;1]$, et $\ell$ appartient à cet intervalle.
- Par continuité de $f$ en $\ell$, la suite de terme général $f(u_n)$ converge vers $f(\ell)$.
- Or $f(u_n)=u_{n+1}$, qui converge vers $\ell$. Par unicité de la limite, $f(\ell)=\ell$.

D'après la question 1.a, on a donc $\ell=0$ ou $\ell=\ln 2$.

La suite étant croissante, $u_n\ge u_0$ pour tout $n$, avec $u_0=0{,}1$. Par passage à la limite, $\ell\ge 0{,}1$, donc $\ell\ne 0$.

$$
\boxed{\lim_{n\to+\infty}u_n=\ln 2}
$$

### Q4.a

#### Solution

Soit $n$ un entier naturel. La suite étant croissante, $u_p\ge u_n$ pour tout entier $p\ge n$.

Le passage à la limite quand $p$ tend vers $+\infty$ dans cette inégalité large donne $\ln 2\ge u_n$.

**Pour tout entier naturel $n$, $\ln(2)-u_n\ge 0$** : chaque terme $u_n$ est une valeur approchée par défaut de $\ln 2$.

### Q4.b

#### Solution

D'après la question 4.a, l'erreur commise en approchant $\ln 2$ par $u_n$ est $\ln 2-u_n$, positive ou nulle. La boucle doit se répéter tant que cette erreur est strictement supérieure à $10^{-4}$ ; chaque passage remplace $u$ par le terme suivant de la suite.

Script complété :

```python
from math import exp, log as ln

def seuil():
    n=0
    u=0.1
    while ln(2) - u > 0.0001:
        n=n+1
        u=2*u*exp(-u)
    return (u,n)
```

La ligne d'import, ajoutée pour que le script s'exécute, donne accès à l'exponentielle et au logarithme népérien, nommé `log` en Python.

La boucle se termine, car $\ln 2-u_n$ tend vers $0$. À la sortie, $0\le\ln 2-u\le 10^{-4}$ : `u` est une valeur approchée par défaut de $\ln 2$ à $10^{-4}$ près et `n` est le nombre d'étapes effectuées.

### Q4.c

#### Solution

À la calculatrice (mode suite) ou en exécutant le script, on obtient les valeurs arrondies suivantes :

$$
\begin{array}{c|c|c}
n & u_n & \ln 2-u_n \\
\hline
9 & 0{,}692656 & 4{,}9\times 10^{-4} \\
10 & 0{,}692996 & 1{,}5\times 10^{-4} \\
11 & 0{,}693101 & 4{,}6\times 10^{-5}
\end{array}
$$

La suite étant croissante, l'erreur $\ln 2-u_n$ diminue quand $n$ augmente. Elle est strictement supérieure à $10^{-4}$ jusqu'au rang $10$ et devient inférieure à $10^{-4}$ au rang $11$.

**La fonction `seuil()` renvoie $n=11$**, avec $u\approx 0{,}693101$.

## Exercice 3

### Q1

#### Solution

Soit $c$ un réel et $y$ la fonction constante égale à $c$ sur $\mathbb{R}$. Sa dérivée est la fonction nulle.

La fonction $y$ est donc solution de $(E_0)$ si et seulement si $0=c$.

**L'unique fonction constante solution de $(E_0)$ est la fonction nulle.**

### Q2

#### Solution

D'après le cours, les solutions de l'équation différentielle $y'=ay$, où $a$ est un réel, sont les fonctions $x\mapsto C\,\mathrm{e}^{ax}$, où $C$ est un réel. Ici $a=1$.

Justification directe. Pour tout réel $C$, la fonction $x\mapsto C\,\mathrm{e}^{x}$ est égale à sa dérivée : c'est une solution.

Réciproquement, soit $y$ une solution de $(E_0)$ et $z$ la fonction définie sur $\mathbb{R}$ par $z(x)=y(x)\,\mathrm{e}^{-x}$. Pour tout réel $x$ :

$$
\begin{aligned}
z'(x) &= y'(x)\,\mathrm{e}^{-x}-y(x)\,\mathrm{e}^{-x} \\
&= \bigl(y'(x)-y(x)\bigr)\,\mathrm{e}^{-x} \\
&= 0
\end{aligned}
$$

La fonction $z$ est donc constante sur l'intervalle $\mathbb{R}$, égale à un réel $C$. Ainsi $y(x)=C\,\mathrm{e}^{x}$ pour tout réel $x$.

**Les solutions de $(E_0)$ sont les fonctions $x\mapsto C\,\mathrm{e}^{x}$, où $C$ décrit $\mathbb{R}$.**

### Q3

#### Solution

Pour tout réel $x$, $h'(x)=-2\sin x+\cos x$. D'autre part :

$$
\begin{aligned}
h(x)-\cos x-3\sin x &= 2\cos x+\sin x-\cos x-3\sin x \\
&= \cos x-2\sin x
\end{aligned}
$$

On a donc $h'(x)=h(x)-\cos x-3\sin x$ pour tout réel $x$. **La fonction $h$ est solution de $(E)$.**

### Q4

#### Solution

D'après la question 3, pour tout réel $x$ :

$$
h'(x)=h(x)-\cos x-3\sin x
$$

La fonction $f$ est solution de $(E)$ si et seulement si, pour tout réel $x$ :

$$
f'(x)=f(x)-\cos x-3\sin x
$$

On retranche membre à membre l'égalité vérifiée par $h$, ce qui est réversible puisqu'on peut l'ajouter à nouveau. Cette condition équivaut donc à :

$$
f'(x)-h'(x)=f(x)-h(x)
$$

c'est-à-dire, puisque $(f-h)'=f'-h'$ :

$$
(f-h)'(x)=(f-h)(x)
$$

Cette égalité, vraie pour tout réel $x$, signifie que la fonction $f-h$, dérivable sur $\mathbb{R}$, est solution de $(E_0)$.

**Conclusion : $f$ est solution de $(E)$ si et seulement si $f-h$ est solution de $(E_0)$.**

### Q5

#### Solution

D'après la question 4, une fonction dérivable $f$ est solution de $(E)$ si et seulement si $f-h$ est solution de $(E_0)$.

D'après la question 2, cela équivaut à l'existence d'un réel $C$ tel que $f(x)-h(x)=C\,\mathrm{e}^{x}$ pour tout réel $x$.

Les solutions de $(E)$ sont les fonctions définies sur $\mathbb{R}$ par :

$$
\boxed{f(x)=C\,\mathrm{e}^{x}+2\cos x+\sin x}
$$

où $C$ est une constante réelle quelconque.

### Q6

#### Solution

D'après la question 5, il existe un réel $C$ tel que, pour tout réel $x$, $g(x)=C\,\mathrm{e}^{x}+2\cos x+\sin x$.

Comme $\mathrm{e}^{0}=1$, $\cos 0=1$ et $\sin 0=0$, on a $g(0)=C+2$.

La condition $g(0)=0$ équivaut à $C=-2$. Cette valeur de $C$ est unique, d'où l'existence et l'unicité de $g$ :

$$
\boxed{g(x)=-2\,\mathrm{e}^{x}+2\cos x+\sin x}
$$

### Q7

#### Solution

On note $I$ l'intégrale demandée. La fonction intégrée est continue sur $\left[0\,;\dfrac{\pi}{2}\right]$ ; c'est d'ailleurs la fonction $g$ de la question 6.

Elle admet pour primitive sur $\mathbb{R}$ la fonction $G$ définie par :

$$
G(x)=-2\,\mathrm{e}^{x}-\cos x+2\sin x
$$

En effet, $G'(x)=-2\,\mathrm{e}^{x}+\sin x+2\cos x$. Donc :

$$
\begin{aligned}
I &= G\left(\frac{\pi}{2}\right)-G(0) \\
&= \left(-2\,\mathrm{e}^{\frac{\pi}{2}}-\cos\frac{\pi}{2}+2\sin\frac{\pi}{2}\right)-\left(-2\,\mathrm{e}^{0}-\cos 0+2\sin 0\right) \\
&= \left(-2\,\mathrm{e}^{\frac{\pi}{2}}+2\right)-(-3)
\end{aligned}
$$

$$
\boxed{I=5-2\,\mathrm{e}^{\frac{\pi}{2}}}
$$

soit $I\approx -4{,}62$.

## Exercice 4

### Q1

#### Solution

$$
\overrightarrow{AB}\begin{pmatrix}1\\3\\-2\end{pmatrix}
\qquad
\overrightarrow{AC}\begin{pmatrix}3\\-1\\0\end{pmatrix}
$$

S'il existait un réel $k$ tel que $\overrightarrow{AC}=k\,\overrightarrow{AB}$, les abscisses imposeraient $k=3$. Les ordonnées imposeraient $-1=3k$, soit $k=-\dfrac{1}{3}$ : contradiction.

**Les vecteurs $\overrightarrow{AB}$ et $\overrightarrow{AC}$ ne sont pas colinéaires, donc les points $A$, $B$ et $C$ ne sont pas alignés.**

### Q2.a

#### Solution

$$
\begin{aligned}
\vec{n}\cdot\overrightarrow{AB} &= 1\times 1+3\times 3+5\times(-2) \\
&= 0
\end{aligned}
$$

$$
\begin{aligned}
\vec{n}\cdot\overrightarrow{AC} &= 1\times 3+3\times(-1)+5\times 0 \\
&= 0
\end{aligned}
$$

Le vecteur $\vec{n}$ est orthogonal aux vecteurs $\overrightarrow{AB}$ et $\overrightarrow{AC}$. Ces deux vecteurs ne sont pas colinéaires (question 1) et dirigent le plan $(ABC)$.

**Le vecteur $\vec{n}$ est donc orthogonal au plan $(ABC)$** : c'est un vecteur normal à ce plan.

### Q2.b

#### Solution

Le vecteur $\vec{n}\,(1\,;3\,;5)$ étant normal au plan $(ABC)$, ce plan admet une équation cartésienne de la forme $x+3y+5z+d=0$, où $d$ est un réel. Le point $A(-2\,;0\,;2)$ appartient au plan, donc :

$$
-2+3\times 0+5\times 2+d=0
$$

soit $8+d=0$, c'est-à-dire $d=-8$.

$$
\boxed{(ABC)\ :\ x+3y+5z-8=0}
$$

On vérifie que $B$ et $C$ satisfont cette équation : $-1+9+0-8=0$ et $1-3+10-8=0$.

### Q2.c

#### Solution

On remplace les coordonnées de $D(0\,;0\,;3)$ dans l'équation de $(ABC)$ :

$$
0+3\times 0+5\times 3-8=7
$$

Comme $7\ne 0$, le point $D$ n'appartient pas au plan $(ABC)$.

**Les quatre points $A$, $B$, $C$ et $D$ ne sont donc pas coplanaires.**

### Q3.a

#### Solution

La hauteur du tétraèdre $ABCD$ issue de $D$ est la droite passant par $D$ et orthogonale au plan $(ABC)$ de la face opposée.

- Pour $t=0$, on obtient le point $(0\,;0\,;3)$ : la droite $\mathcal{D}_1$ passe par $D$.
- Un vecteur directeur de $\mathcal{D}_1$ est $\vec{u}_1\,(1\,;3\,;5)$, c'est-à-dire $\vec{n}$. Il est normal au plan $(ABC)$ d'après la question 2.a, donc $\mathcal{D}_1$ est orthogonale à ce plan.

**La droite $\mathcal{D}_1$ passe par $D$ et est orthogonale au plan $(ABC)$ : c'est la hauteur du tétraèdre $ABCD$ issue de $D$.**

### Q3.b

#### Solution

Les vecteurs directeurs $\vec{u}_1\,(1\,;3\,;5)$ et $\vec{u}_2\,(3\,;-5\,;-6)$ ne sont pas colinéaires. En effet, la première coordonnée de $\vec{u}_2$ est le triple de celle de $\vec{u}_1$, mais pas la deuxième. Les droites ne sont donc pas parallèles.

On cherche un point commun, c'est-à-dire des réels $t$ et $s$ tels que :

$$
\begin{cases}
t=1+3s\\
3t=-1-5s\\
3+5t=2-6s
\end{cases}
$$

En reportant la première équation dans la deuxième :

$$
\begin{aligned}
3(1+3s) &= -1-5s \\
14s &= -4 \\
s &= -\frac{2}{7}
\end{aligned}
$$

La première équation donne alors $t=1-\dfrac{6}{7}$, soit $t=\dfrac{1}{7}$. On vérifie la troisième équation avec ces valeurs :

$$
3+5\times\frac{1}{7}=\frac{26}{7}
$$

$$
2-6\times\left(-\frac{2}{7}\right)=\frac{26}{7}
$$

Les deux membres sont égaux : le système admet l'unique solution $t=\dfrac{1}{7}$ et $s=-\dfrac{2}{7}$.

**Les droites $\mathcal{D}_1$ et $\mathcal{D}_2$ sont donc sécantes.** Leur point d'intersection $K$ s'obtient avec $t=\dfrac{1}{7}$ dans la représentation de $\mathcal{D}_1$ :

$$
\boxed{K\left(\frac{1}{7}\,;\,\frac{3}{7}\,;\,\frac{26}{7}\right)}
$$

On retrouve le même point avec $s=-\dfrac{2}{7}$ dans la représentation de $\mathcal{D}_2$.

### Q4.a

#### Solution

Le projeté orthogonal $H$ de $D$ sur le plan $(ABC)$ est le point d'intersection de ce plan avec la droite passant par $D$ et orthogonale au plan, c'est-à-dire $\mathcal{D}_1$ (question 3.a).

Le point de $\mathcal{D}_1$ de paramètre $t$ a pour coordonnées $(t\,;3t\,;3+5t)$. Il appartient à $(ABC)$ si et seulement si :

$$
t+3\times 3t+5(3+5t)-8=0
$$

c'est-à-dire $35t+7=0$, soit $t=-\dfrac{1}{5}$. On reporte cette valeur dans la représentation de $\mathcal{D}_1$ :

$$
\boxed{H\left(-\frac{1}{5}\,;\,-\frac{3}{5}\,;\,2\right)}
$$

On vérifie que $-\dfrac{1}{5}-\dfrac{9}{5}+10-8=0$.

### Q4.b

#### Solution

La distance du point $D$ au plan $(ABC)$ est la distance $DH$, où $H$ est le projeté orthogonal de $D$ sur ce plan.

Les coordonnées du vecteur $\overrightarrow{DH}$ sont $\left(-\dfrac{1}{5}\,;-\dfrac{3}{5}\,;-1\right)$, donc :

$$
\begin{aligned}
DH &= \sqrt{\left(-\frac{1}{5}\right)^2+\left(-\frac{3}{5}\right)^2+(-1)^2} \\
&= \sqrt{\frac{1+9+25}{25}} \\
&= \frac{\sqrt{35}}{5}
\end{aligned}
$$

$$
\boxed{DH=\frac{\sqrt{35}}{5}}
$$

**La distance du point $D$ au plan $(ABC)$ vaut environ $1{,}18$ unité de longueur.**

## Bilan

- **Ex. 1, A.1 et A.2** — $f'(x)=\dfrac{0{,}0288}{(0{,}93x+0{,}03)^2}$ ; $f$ strictement croissante sur $[0\,;1]$
- **Ex. 1, B.2 et B.3** — $P(D\cap T)=0{,}96x$ et $P(T)=0{,}93x+0{,}03$
- **Ex. 1, B.4** — $P_T(D)=f(0{,}05)$, soit environ $0{,}63$
- **Ex. 1, B.5** — valeur prédictive positive au moins égale à $0{,}9$ dès que $x\ge\dfrac{9}{41}$ (seuil arrondi à $0{,}22$). Le ciblage l'augmente si la proportion de sportifs dopés est plus élevée dans le groupe testé.
- **Ex. 2, 1** — solutions de $f(x)=x$ : $0$ et $\ln 2$ ; $f$ strictement croissante, $f(1)=\dfrac{2}{\mathrm{e}}$
- **Ex. 2, 2 et 3** — $(u_n)$ strictement croissante, majorée par $1$, de limite $\ln 2$
- **Ex. 2, 4** — condition `ln(2) - u > 0.0001`, mise à jour `u=2*u*exp(-u)`, valeur renvoyée $n=11$
- **Ex. 3, 2 et 5** — solutions $x\mapsto C\,\mathrm{e}^{x}$ de $(E_0)$ ; solutions $x\mapsto C\,\mathrm{e}^{x}+2\cos x+\sin x$ de $(E)$
- **Ex. 3, 6 et 7** — $g(x)=-2\,\mathrm{e}^{x}+2\cos x+\sin x$ ; intégrale égale à $5-2\,\mathrm{e}^{\frac{\pi}{2}}$, environ $-4{,}62$
- **Ex. 4, 1 et 2** — $A$, $B$, $C$ non alignés ; $(ABC)$ : $x+3y+5z-8=0$ ; $D$ hors du plan
- **Ex. 4, 3** — $\mathcal{D}_1$ hauteur issue de $D$ ; intersection $K\left(\frac{1}{7}\,;\frac{3}{7}\,;\frac{26}{7}\right)$
- **Ex. 4, 4** — $H\left(-\frac{1}{5}\,;-\frac{3}{5}\,;2\right)$ ; distance $\dfrac{\sqrt{35}}{5}$, environ $1{,}18$

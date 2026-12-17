# Bac général Terminale — Mathématiques (spécialité) — Nouvelle-Calédonie sujet 2, jour 2 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | Claude Opus 5.5 | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/83ea9645b0acddac4c03a0c664f45b7d6a86c27e#diff-cd5718215a405ccfa397f39ba47ae533112d76c4792c486c54be5e3df85fb6a0) |

## Présentation du sujet

Épreuve écrite de spécialité de quatre heures (sujet 23MATJ2NC1, Nouvelle-Calédonie, jour 2). La calculatrice en mode examen et la calculatrice sans mémoire de type collège sont autorisées. Le sujet comporte quatre exercices indépendants de cinq points :

- **Exercice 1** : géométrie dans l'espace dans un cube d'arête 1 (plan défini par trois points, vecteur normal, équation cartésienne, représentation paramétrique, projeté orthogonal, aire d'un triangle déduite d'un volume) ;
- **Exercice 2** : étude de la fonction $x\mapsto x\mathrm{e}^{-x}$ sur $[0\,;+\infty[$ (asymptote, variations, nombre de solutions d'une équation, convexité, ordonnée à l'origine des tangentes) ;
- **Exercice 3** : suite définie par une relation de récurrence (fonction Python, raisonnement par récurrence, convergence monotone, suite auxiliaire arithmétique, limite) ;
- **Exercice 4** : questionnaire à choix multiples de probabilités (tableau croisé, indépendance, répétition d'épreuves indépendantes).

## Exercice 1

### Q1

#### Solution

Dans le repère orthonormé $(A\,;\overrightarrow{AD},\overrightarrow{AB},\overrightarrow{AE})$, les sommets du cube et le milieu K de [HG] ont pour coordonnées :

$$
\begin{array}{c|ccccccccc}
\text{Point} & A & B & C & D & E & F & G & H & K \\
\hline
\text{Abscisse} & 0 & 0 & 1 & 1 & 0 & 0 & 1 & 1 & 1 \\
\text{Ordonnée} & 0 & 1 & 1 & 0 & 0 & 1 & 1 & 0 & \frac{1}{2} \\
\text{Cote} & 0 & 0 & 0 & 0 & 1 & 1 & 1 & 1 & 1
\end{array}
$$

On en déduit les coordonnées de deux vecteurs :

$$
\overrightarrow{CF}\begin{pmatrix}-1\\0\\1\end{pmatrix}
$$

$$
\overrightarrow{CK}\begin{pmatrix}0\\-\frac{1}{2}\\1\end{pmatrix}
$$

Supposons qu'il existe un réel $k$ tel que $\overrightarrow{CK}=k\,\overrightarrow{CF}$. Les premières coordonnées donnent $0=-k$, donc $k=0$. Les troisièmes coordonnées donnent alors $1=k$, soit $1=0$ : c'est absurde.

Les vecteurs $\overrightarrow{CF}$ et $\overrightarrow{CK}$ ne sont donc pas colinéaires. Les points C, F et K ne sont pas alignés : **ils définissent un plan.**

### Q2

#### Solution

**a.** $KG=\dfrac{1}{2}$, $GF=1$ et $GC=1$.

**b.** Le triangle FGC est contenu dans la face BCGF, qui est un carré : il est rectangle en G. Son aire vaut :

$$
\begin{aligned}
\mathcal{A}_{FGC} &= \frac{GF\times GC}{2} \\
&= \boxed{\frac{1}{2}}
\end{aligned}
$$

**c.** Les arêtes [GH], [GF] et [GC] du cube, issues de G, sont deux à deux orthogonales. La droite (KG), qui est la droite (HG), est donc orthogonale aux deux droites sécantes (GF) et (GC) du plan (FGC) : elle est orthogonale à ce plan. Le point G est ainsi le projeté orthogonal de K sur le plan (FGC), et KG est la hauteur du tétraèdre FGCK relative à la base FGC :

$$
\begin{aligned}
V &= \frac{1}{3}\,\mathcal{A}_{FGC}\times KG \\
&= \frac{1}{3}\times\frac{1}{2}\times\frac{1}{2} \\
&= \boxed{\frac{1}{12}}
\end{aligned}
$$

Le volume du tétraèdre FGCK vaut $\dfrac{1}{12}$ unité de volume.

### Q3

#### Solution

**a.** Le repère étant orthonormé :

$$
\begin{aligned}
\vec{n}\cdot\overrightarrow{CF} &= 1\times(-1)+2\times 0+1\times 1 \\
&= 0
\end{aligned}
$$

$$
\begin{aligned}
\vec{n}\cdot\overrightarrow{CK} &= 1\times 0+2\times\left(-\frac{1}{2}\right)+1\times 1 \\
&= 0
\end{aligned}
$$

Le vecteur $\vec{n}$, non nul, est orthogonal à $\overrightarrow{CF}$ et à $\overrightarrow{CK}$, deux vecteurs non colinéaires du plan (CFK) (question 1). **Le vecteur $\vec{n}$ est donc normal au plan (CFK).**

**b.** Comme $\vec{n}$ est normal au plan (CFK), ce plan admet une équation de la forme $x+2y+z+d=0$, où $d$ est un réel. Le point C(1 ; 1 ; 0) appartient au plan, donc :

$$
1+2\times 1+0+d=0
$$

d'où $d=-3$. Une équation cartésienne du plan (CFK) est :

$$
\boxed{x+2y+z-3=0}
$$

Vérification avec F et K : $0+2+1-3=0$ et $1+1+1-3=0$.

### Q4

#### Solution

La droite Δ est orthogonale au plan (CFK) : elle est dirigée par le vecteur normal $\vec{n}$. Elle passe par G(1 ; 1 ; 1). Un point $M(x\,;y\,;z)$ appartient à Δ si, et seulement si, il existe un réel $t$ tel que $\overrightarrow{GM}=t\,\vec{n}$, c'est-à-dire tel que :

$$
\begin{cases}
x-1=t \\
y-1=2t \\
z-1=t
\end{cases}
$$

Une représentation paramétrique de la droite Δ est donc, avec $t\in\mathbb{R}$ :

$$
\boxed{\begin{cases}
x=1+t \\
y=1+2t \\
z=1+t
\end{cases}}
$$

### Q5

#### Solution

**a.** Le point L appartient à Δ : il existe un réel $t$ tel que L ait pour coordonnées $(1+t\,;1+2t\,;1+t)$. Il appartient aussi au plan (CFK), donc :

$$
(1+t)+2(1+2t)+(1+t)-3=0
$$

En développant, on obtient $1+6t=0$, d'où $t=-\dfrac{1}{6}$. Par conséquent :

$$
\boxed{L\left(\frac{5}{6}\,;\frac{2}{3}\,;\frac{5}{6}\right)}
$$

On vérifie que $\frac{5}{6}+\frac{4}{3}+\frac{5}{6}-3=0$.

**b.** Le vecteur $\overrightarrow{GL}$ a pour coordonnées $\left(-\frac{1}{6}\,;-\frac{1}{3}\,;-\frac{1}{6}\right)$. Dans le repère orthonormé :

$$
\begin{aligned}
LG^2 &= \left(-\frac{1}{6}\right)^2+\left(-\frac{1}{3}\right)^2+\left(-\frac{1}{6}\right)^2 \\
&= \frac{1}{36}+\frac{4}{36}+\frac{1}{36} \\
&= \frac{1}{6}
\end{aligned}
$$

Une distance étant positive :

$$
\begin{aligned}
LG &= \frac{1}{\sqrt{6}} \\
&= \boxed{\frac{\sqrt{6}}{6}}
\end{aligned}
$$

### Q6

#### Solution

La droite Δ passe par G et est orthogonale au plan (CFK), et L est son point d'intersection avec ce plan : L est le projeté orthogonal de G sur le plan (CFK). Ainsi LG est la hauteur du tétraèdre FGCK relative à la base CFK, et le volume de ce tétraèdre s'écrit aussi :

$$
V=\frac{1}{3}\,\mathcal{A}_{CFK}\times LG
$$

Avec $V=\dfrac{1}{12}$ (question 2.c) et $LG=\dfrac{\sqrt{6}}{6}$ (question 5.b) :

$$
\begin{aligned}
\mathcal{A}_{CFK} &= \frac{3V}{LG} \\
&= \frac{3}{12}\times\frac{6}{\sqrt{6}} \\
&= \frac{1}{4}\times\sqrt{6} \\
&= \boxed{\frac{\sqrt{6}}{4}}
\end{aligned}
$$

L'aire du triangle CFK vaut $\dfrac{\sqrt{6}}{4}$ unité d'aire, soit environ 0,61.

## Exercice 2

### Q1

#### Solution

Pour tout réel $x\geqslant 0$, on a $f(x)=\dfrac{x}{\mathrm{e}^{x}}$. Par croissances comparées :

$$
\lim_{x\to+\infty}\frac{\mathrm{e}^{x}}{x}=+\infty
$$

donc, par passage à l'inverse :

$$
\lim_{x\to+\infty}f(x)=0
$$

**La courbe $\mathcal{C}_f$ admet en $+\infty$ une asymptote horizontale, la droite d'équation $y=0$**, c'est-à-dire l'axe des abscisses.

### Q2

#### Solution

On écrit $f=uv$, avec $u(x)=x$ et $v(x)=\mathrm{e}^{-x}$.

Ces fonctions sont dérivables sur $[0\,;+\infty[$, avec $u'(x)=1$ et $v'(x)=-\mathrm{e}^{-x}$. Pour tout $x\geqslant 0$ :

$$
\begin{aligned}
f'(x) &= 1\times\mathrm{e}^{-x}+x\times\left(-\mathrm{e}^{-x}\right) \\
&= \boxed{(1-x)\,\mathrm{e}^{-x}}
\end{aligned}
$$

### Q3

#### Solution

Une exponentielle étant strictement positive, $f'(x)$ a le signe de $1-x$. Il est strictement positif sur $[0\,;1[$, nul en 1 et strictement négatif sur $]1\,;+\infty[$.

De plus $f(0)=0$ et $f(1)=\mathrm{e}^{-1}$, et la limite en $+\infty$ vaut 0 (question 1).

$$
\begin{array}{|c|ccccc|}
\hline
x & 0 & & 1 & & +\infty \\
\hline
\text{signe de } f'(x) & & + & 0 & - & \\
\hline
& & & \mathrm{e}^{-1} & & \\
\text{variations de } f & & \nearrow & & \searrow & \\
& 0 & & & & 0 \\
\hline
\end{array}
$$

**La fonction $f$ est croissante sur $[0\,;1]$ et décroissante sur $[1\,;+\infty[$. Son maximum, atteint en 1, vaut $\mathrm{e}^{-1}=\dfrac{1}{\mathrm{e}}$.**

### Q4

#### Solution

À la calculatrice, $\mathrm{e}^{-1}\approx 0{,}3679$. Ainsi $0<\dfrac{367}{1000}<\mathrm{e}^{-1}$.

- **Sur $[0\,;1]$**, la fonction $f$ est continue (car dérivable) et strictement croissante. De plus $f(0)=0$ et $f(1)=\mathrm{e}^{-1}$, et $\frac{367}{1000}$ est strictement compris entre ces deux valeurs.

  D'après le corollaire du théorème des valeurs intermédiaires, l'équation admet une unique solution $\alpha$ dans $[0\,;1]$.

- **Sur $[1\,;+\infty[$**, la fonction $f$ est continue et strictement décroissante. De plus $f(1)=\mathrm{e}^{-1}$ et $\lim_{x\to+\infty}f(x)=0$, et $\frac{367}{1000}$ est strictement compris entre ces deux valeurs.

  Le même corollaire donne une unique solution $\beta$ dans $[1\,;+\infty[$.

Le réel 1 n'est pas solution, car $f(1)\neq\frac{367}{1000}$. Les solutions $\alpha$ et $\beta$ sont donc distinctes.

**L'équation $f(x)=\dfrac{367}{1000}$ admet exactement deux solutions sur $[0\,;+\infty[$.** À la calculatrice, $\alpha\approx 0{,}93$ et $\beta\approx 1{,}07$.

### Q5

#### Solution

Une exponentielle étant strictement positive, $f''(x)$ a le signe de $x-2$ :

$$
\begin{array}{|c|ccccc|}
\hline
x & 0 & & 2 & & +\infty \\
\hline
\text{signe de } f''(x) & & - & 0 & + & \\
\hline
\text{convexité de } f & & \text{concave} & & \text{convexe} & \\
\hline
\end{array}
$$

**La fonction $f$ est concave sur $[0\,;2]$ et convexe sur $[2\,;+\infty[$.** La dérivée seconde s'annule en 2 en changeant de signe : le point de $\mathcal{C}_f$ d'abscisse 2, de coordonnées $(2\,;2\mathrm{e}^{-2})$, est le point d'inflexion de la courbe.

### Q6

#### Solution

**a.** Le point A a pour coordonnées $(a\,;f(a))$. La tangente $T_a$ a pour équation $y=f'(a)(x-a)+f(a)$, soit :

$$
\begin{aligned}
y &= (1-a)\mathrm{e}^{-a}(x-a)+a\mathrm{e}^{-a} \\
&= (1-a)\mathrm{e}^{-a}\,x-a(1-a)\mathrm{e}^{-a}+a\mathrm{e}^{-a} \\
&= (1-a)\mathrm{e}^{-a}\,x+\left(-a+a^2+a\right)\mathrm{e}^{-a} \\
&= \left((1-a)\mathrm{e}^{-a}\right)\cdot x+a^2\mathrm{e}^{-a}
\end{aligned}
$$

C'est l'équation réduite annoncée.

**b.** Le point $H_a$ est sur l'axe des ordonnées : son abscisse est 0. Son ordonnée s'obtient en remplaçant $x$ par 0 dans l'équation de $T_a$ :

$$
\boxed{g(a)=a^2\mathrm{e}^{-a}}
$$

**c.** La fonction $g:a\mapsto a^2\mathrm{e}^{-a}$ est dérivable sur $[0\,;+\infty[$ comme produit de fonctions dérivables. Pour tout $a\geqslant 0$ :

$$
\begin{aligned}
g'(a) &= 2a\,\mathrm{e}^{-a}+a^2\times\left(-\mathrm{e}^{-a}\right) \\
&= a(2-a)\,\mathrm{e}^{-a}
\end{aligned}
$$

Pour tout réel $a>0$, le produit $a\,\mathrm{e}^{-a}$ est strictement positif. Donc $g'(a)$ a le signe de $2-a$ ; il s'annule en 0 et en 2. Par croissances comparées, $g(a)=\dfrac{a^2}{\mathrm{e}^{a}}$ tend vers 0 en $+\infty$.

$$
\begin{array}{|c|ccccc|}
\hline
a & 0 & & 2 & & +\infty \\
\hline
\text{signe de } g'(a) & 0 & + & 0 & - & \\
\hline
& & & 4\mathrm{e}^{-2} & & \\
\text{variations de } g & & \nearrow & & \searrow & \\
& 0 & & & & 0 \\
\hline
\end{array}
$$

La fonction $g$ est croissante sur $[0\,;2]$ et décroissante sur $[2\,;+\infty[$. Son maximum $g(2)=4\mathrm{e}^{-2}$ est atteint pour $a=2$ uniquement.

D'après la question 5, le point d'inflexion de $\mathcal{C}_f$ est son point d'abscisse 2. **Donc $g(a)$ est maximum lorsque A est le point d'inflexion de $\mathcal{C}_f$.**

## Exercice 3

### Q1

#### Solution

$$
\begin{aligned}
u_1 &= \frac{-u_0-4}{u_0+3} \\
&= -\frac{4}{3}
\end{aligned}
$$

$$
\begin{aligned}
u_2 &= \frac{-u_1-4}{u_1+3} \\
&= \frac{\frac{4}{3}-4}{-\frac{4}{3}+3} \\
&= \frac{-\frac{8}{3}}{\frac{5}{3}} \\
&= -\frac{8}{5}
\end{aligned}
$$

**On obtient $u_1=-\dfrac{4}{3}$ et $u_2=-\dfrac{8}{5}$.**

### Q2

#### Solution

```python
def terme(n):
    u=0
    for i in range(n):
        u=(-u-4)/(u+3)
    return(u)
```

La variable `u` est initialisée à $u_0=0$. À chaque passage dans la boucle, elle est remplacée par le terme suivant de la suite. Après les $n$ passages, elle contient $u_n$ aux erreurs d'arrondi près, car `/` effectue une division en virgule flottante.

### Q3

#### Solution

La fonction $f$ est un quotient de fonctions affines. Son dénominateur ne s'annule pas sur $]-3\,;+\infty[$, donc $f$ y est dérivable. Pour tout $x>-3$ :

$$
\begin{aligned}
f'(x) &= \frac{(-1)\times(x+3)-(-x-4)\times 1}{(x+3)^2} \\
&= \frac{-x-3+x+4}{(x+3)^2} \\
&= \frac{1}{(x+3)^2}
\end{aligned}
$$

Un carré non nul étant strictement positif, $f'(x)>0$ pour tout $x>-3$. **La fonction $f$ est strictement croissante sur $]-3\,;+\infty[$.**

### Q4

#### Solution

Pour tout entier naturel $n$, on note $P(n)$ la propriété : $-2<u_{n+1}\leqslant u_n$.

**Initialisation.** On a $u_0=0$ et $u_1=-\dfrac{4}{3}$. Comme $-2<-\dfrac{4}{3}\leqslant 0$, la propriété $P(0)$ est vraie.

**Hérédité.** Soit $n$ un entier naturel tel que $P(n)$ soit vraie, c'est-à-dire $-2<u_{n+1}\leqslant u_n$. Les réels de cet encadrement sont tous strictement supérieurs à $-3$. Comme $f$ est strictement croissante sur $]-3\,;+\infty[$ (question 3), elle conserve l'ordre :

$$
\begin{aligned}
f(-2) &< f(u_{n+1}) \\
f(u_{n+1}) &\leqslant f(u_n)
\end{aligned}
$$

Or $f(u_{n+1})=u_{n+2}$ et $f(u_n)=u_{n+1}$. De plus :

$$
\begin{aligned}
f(-2) &= \frac{2-4}{-2+3} \\
&= -2
\end{aligned}
$$

On obtient $-2<u_{n+2}\leqslant u_{n+1}$ : la propriété $P(n+1)$ est vraie.

**Conclusion.** La propriété est vraie au rang 0 et héréditaire. **Pour tout entier naturel $n$, $-2<u_{n+1}\leqslant u_n$.**

### Q5

#### Solution

D'après la question 4, $u_{n+1}\leqslant u_n$ pour tout entier naturel $n$ : la suite $(u_n)$ est décroissante.

De plus $u_0=0>-2$. Pour $n\geqslant 1$, la question 4 au rang $n-1$ donne $u_n>-2$. La suite est donc minorée par $-2$.

**Décroissante et minorée, la suite $(u_n)$ est convergente** (théorème de convergence monotone).

### Q6

#### Solution

D'après la question 5, $u_n>-2$ pour tout entier naturel $n$. Ainsi $u_n+2>0$ et $v_n$ est bien défini.

**a.** Par définition :

$$
\begin{aligned}
v_0 &= \frac{1}{u_0+2} \\
&= \boxed{\frac{1}{2}}
\end{aligned}
$$

**b.** Pour tout entier naturel $n$ :

$$
\begin{aligned}
u_{n+1}+2 &= \frac{-u_n-4}{u_n+3}+2 \\
&= \frac{-u_n-4+2(u_n+3)}{u_n+3} \\
&= \frac{u_n+2}{u_n+3}
\end{aligned}
$$

Comme $u_n+2>0$ et $u_n+3>0$, on peut passer à l'inverse :

$$
\begin{aligned}
v_{n+1} &= \frac{u_n+3}{u_n+2} \\
&= \frac{(u_n+2)+1}{u_n+2} \\
&= 1+\frac{1}{u_n+2} \\
&= v_n+1
\end{aligned}
$$

Ainsi $v_{n+1}-v_n=1$ pour tout entier naturel $n$. **La suite $(v_n)$ est arithmétique de raison 1**, de premier terme $v_0=\dfrac{1}{2}$.

**c.** Pour tout entier naturel $n$ :

$$
\begin{aligned}
v_n &= v_0+n\times 1 \\
&= n+0{,}5
\end{aligned}
$$

En particulier $v_n>0$, et la relation $v_n=\dfrac{1}{u_n+2}$ donne $u_n+2=\dfrac{1}{v_n}$. Donc :

$$
\begin{aligned}
u_n &= \frac{1}{v_n}-2 \\
&= \boxed{\frac{1}{n+0{,}5}-2}
\end{aligned}
$$

**d.** Comme $\lim_{n\to+\infty}(n+0{,}5)=+\infty$, on a $\lim_{n\to+\infty}\dfrac{1}{n+0{,}5}=0$. Par somme :

$$
\boxed{\lim_{n\to+\infty}u_n=-2}
$$

## Exercice 4

### Q1

#### Solution

**Réponse b.** L'adhérent est choisi au hasard : on est en situation d'équiprobabilité. Parmi les 75 adhérents qui pratiquent l'aviron, 25 sont des filles :

$$
\begin{aligned}
P_A(F) &= \frac{P(A\cap F)}{P(A)} \\
&= \frac{25}{75}
\end{aligned}
$$

### Q2

#### Solution

**Réponse c.**

$$
\begin{aligned}
P(A\cup F) &= P(A)+P(F)-P(A\cap F) \\
&= \frac{75+105-25}{200} \\
&= \frac{155}{200} \\
&= \frac{31}{40}
\end{aligned}
$$

### Q3

#### Solution

**Réponse d.** On note $B$ l'événement « le bus est en panne » et $T$ l'événement « le train est en panne ». Ces événements sont indépendants, donc $P(B\cap T)=bt$.

$$
\begin{aligned}
p_1 &= P(B\cup T) \\
&= P(B)+P(T)-P(B\cap T) \\
&= b+t-bt
\end{aligned}
$$

### Q4

#### Solution

**Réponse b.** Albert peut se rendre à son travail si au moins l'un des deux moyens de transport n'est pas en panne, c'est-à-dire si l'événement $B\cap T$ n'est pas réalisé :

$$
\begin{aligned}
p_2 &= 1-P(B\cap T) \\
&= 1-bt
\end{aligned}
$$

### Q5

#### Solution

**Réponse d.** Les $n$ lancers sont indépendants et, à chacun, la probabilité de ne pas obtenir FACE vaut $1-x$. La probabilité de n'obtenir FACE à aucun lancer vaut donc $(1-x)^n$. L'événement « obtenir au moins une fois FACE » est son contraire :

$$
p=1-(1-x)^n
$$

## Bilan

- **Ex. 1, Q1** · C, F et K ne sont pas alignés : ils définissent un plan
- **Ex. 1, Q2** · $\mathcal{A}_{FGC}=\frac{1}{2}$ et $V=\frac{1}{12}$
- **Ex. 1, Q3–Q4** · plan (CFK) : $x+2y+z-3=0$ ; Δ passe par G et est dirigée par $\vec{n}$
- **Ex. 1, Q5** · $L\left(\frac{5}{6}\,;\frac{2}{3}\,;\frac{5}{6}\right)$ et $LG=\frac{\sqrt{6}}{6}$
- **Ex. 1, Q6** · $\mathcal{A}_{CFK}=\frac{\sqrt{6}}{4}$
- **Ex. 2, Q1–Q3** · asymptote $y=0$ en $+\infty$ ; maximum $\mathrm{e}^{-1}$ atteint en 1
- **Ex. 2, Q4** · deux solutions, $\alpha\approx 0{,}93$ et $\beta\approx 1{,}07$
- **Ex. 2, Q5** · concave sur $[0\,;2]$, convexe sur $[2\,;+\infty[$, inflexion en 2
- **Ex. 2, Q6** · $g(a)=a^2\mathrm{e}^{-a}$, maximum $4\mathrm{e}^{-2}$ pour $a=2$
- **Ex. 3, Q1–Q3** · $u_1=-\frac{4}{3}$, $u_2=-\frac{8}{5}$ et $f'(x)=\frac{1}{(x+3)^2}$
- **Ex. 3, Q4–Q5** · suite décroissante, minorée par $-2$, donc convergente
- **Ex. 3, Q6** · $v_n=n+0{,}5$, $u_n=\frac{1}{n+0{,}5}-2$ et limite $-2$
- **Ex. 4** · 1 b ; 2 c ; 3 d ; 4 b ; 5 d

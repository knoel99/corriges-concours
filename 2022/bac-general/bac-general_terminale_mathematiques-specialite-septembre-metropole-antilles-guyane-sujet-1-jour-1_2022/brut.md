# Bac général Terminale — Mathématiques (spécialité) (septembre) — Métropole, Antilles-Guyane sujet 1, jour 1 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1e5e74d655971196c351e7f3f9eb222f158cbdcc#diff-8b5a4b2021692cb22bf298281a0d6cf75a0318717ece8d015ddc5396cf3bac6e) |

## Présentation du sujet

L’épreuve dure quatre heures. Elle propose quatre exercices indépendants sur sept points chacun. À l’examen, le candidat en choisit trois et le total est ramené sur 20. Les calculatrices en mode examen actif et les modèles sans mémoire sont autorisés. Les quatre exercices sont corrigés ici.

Le premier exercice est un QCM sur les fonctions et les suites. Le deuxième porte sur les probabilités conditionnelles, l’espérance et la loi binomiale. Le troisième relie une étude de fonction à la convergence d’une suite. Le quatrième porte sur les droites, les plans et le calcul d’un volume dans l’espace.

## Exercice 1 — Fonctions, suites

Le sujet demande le numéro de chaque question et la lettre de la réponse choisie. Les justifications sont données ici pour vérifier les résultats.

### Q1

#### Solution

En divisant le numérateur et le dénominateur par $e^x$, on obtient

$$g(x)=\frac{2}{1+e^{-x}}.$$

Comme $e^{-x}$ tend vers $0$ en $+\infty$, $g(x)$ tend vers $2$. **Réponse b.** L’asymptote est la droite $y=2$.

### Q2

#### Solution

La courbe de $f''$, à la page 2 du sujet, coupe l’axe des abscisses en $-1$ et en $2$. Elle est au-dessus de cet axe sur $]-\infty\,;-1[$ et sur $]2\,;+\infty[$. Elle est en dessous sur $]-1\,;2[$.

**Réponse c.** La fonction $f$ est convexe sur $]-\infty\,;-1]$ et sur $[2\,;+\infty[$.

### Q3

#### Solution

Pour tout entier naturel $n$,

$$\begin{aligned}
v_{n+1}&=\frac12u_n+1-2\\
&=\frac12(u_n-2)\\
&=\frac12v_n.
\end{aligned}$$

**Réponse d.** La suite $(v_n)$ est géométrique de raison $\frac12$.

### Q4

#### Solution

La suite $(1/4)^n$ tend vers $0$. Pour la borne supérieure, on écrit

$$2-\frac{n}{n+1}=1+\frac{1}{n+1}.$$

Les deux bornes de l’encadrement tendent vers $1$. Le théorème des gendarmes donne **la réponse b**.

$$\boxed{\lim_{n\to+\infty}u_n=1}$$

### Q5

#### Solution

Soit $F(x)=\frac{x^3}{3}\left(\ln x-\frac13\right)$ pour $x>0$. La dérivée du produit donne

$$\begin{aligned}
F'(x)&=x^2\left(\ln x-\frac13\right)+\frac{x^3}{3}\cdot\frac1x\\
&=x^2\ln x.
\end{aligned}$$

**Réponse a.** Cette fonction $F$ est une primitive de $f$ sur $]0\,;+\infty[$.

### Q6

#### Solution

Pour tout réel $x$, on met au même dénominateur, puis on multiplie le numérateur et le dénominateur par $e^x$.

$$\begin{aligned}
2+\frac{3e^{-x}-5}{e^{-x}+1}&=\frac{5e^{-x}-3}{e^{-x}+1}\\
&=\frac{5-3e^x}{1+e^x}.
\end{aligned}$$

**Réponse a.**

## Exercice 2 — Probabilités

### Q1.a

#### Solution

Comme $p(M)=0{,}70$, son complément vaut $p(\overline M)=0{,}30$. Par définition de la probabilité conditionnelle,

$$\begin{aligned}
p_{\overline M}(\overline G)&=\frac{p(\overline M\cap\overline G)}{p(\overline M)}\\
&=\frac{0{,}06}{0{,}30}\\
&=\boxed{0{,}20}.
\end{aligned}$$

### Q1.b

#### Solution

On utilise $p_M(G)=0{,}60$ et le résultat de la Q1.a. Les probabilités des branches complémentaires se déduisent en retranchant celles qui sont connues à $1$.

```text
Départ
├─ 0,70 → M
│  ├─ 0,60 → G
│  └─ 0,40 → non G
└─ 0,30 → non M
   ├─ 0,80 → G
   └─ 0,20 → non G
```

### Q1.c

#### Solution

Le chemin passant par $\overline M$, puis par $G$, donne

$$\begin{aligned}
p(\overline M\cap G)&=p(\overline M)\,p_{\overline M}(G)\\
&=0{,}30\times0{,}80\\
&=\boxed{0{,}24}.
\end{aligned}$$

### Q1.d

#### Solution

Les événements $M$ et $\overline M$ forment une partition. Par la formule des probabilités totales,

$$\begin{aligned}
p(G)&=p(M\cap G)+p(\overline M\cap G)\\
&=0{,}70\times0{,}60+0{,}24\\
&=\boxed{0{,}66}.
\end{aligned}$$

### Q2

#### Solution

On conditionne par la visite de la grotte.

$$\begin{aligned}
p_G(M)&=\frac{p(M\cap G)}{p(G)}\\
&=\frac{0{,}42}{0{,}66}\\
&=\frac7{11}.
\end{aligned}$$

Comme $\frac7{11}>\frac12$, **l’affirmation est exacte**.

### Q3.a

#### Solution

Les montants possibles sont $0$, $5$, $12$ et $17$ euros. La probabilité de visiter uniquement le musée vaut $0{,}70\times0{,}40=0{,}28$. Celle de visiter les deux sites vaut $0{,}70\times0{,}60=0{,}42$.

$$\begin{array}{c|cccc}
\text{Montant }t\text{ en euros} & 0 & 5 & 12 & 17 \\ \hline
p(T=t) & 0{,}06 & 0{,}24 & 0{,}28 & 0{,}42
\end{array}$$

### Q3.b

#### Solution

On pondère chaque montant par sa probabilité.

$$\begin{aligned}
\mathbb{E}(T)&=0\times0{,}06+5\times0{,}24+12\times0{,}28+17\times0{,}42\\
&=\boxed{11{,}70\ \text{euros}}.
\end{aligned}$$

### Q3.c

#### Solution

Pour une moyenne de $N$ clients par jour, le modèle donne une recette moyenne quotidienne de $11{,}70N$ euros. L’objectif impose

$$11{,}70N>700.$$

Le seuil est donc $N>\frac{700}{11{,}70}$, avec $\frac{700}{11{,}70}\approx59{,}829$. **Le plus petit effectif quotidien entier qui atteint l’objectif est de 60 clients.**

### Q4

#### Solution

Soit $x$ le prix, en euros, de la visite de la grotte et $T_x$ la dépense correspondante. Les probabilités de visite restent celles de l’énoncé.

$$\begin{aligned}
\mathbb{E}(T_x)&=12\,p(M)+x\,p(G)\\
&=8{,}40+0{,}66x.
\end{aligned}$$

Pour obtenir une espérance de 15 euros, il faut $0{,}66x=15-8{,}40$.

$$\boxed{x=\frac{15-8{,}40}{0{,}66}}$$

**Le prix de la visite de la grotte doit être de 10 euros.**

### Q5

#### Solution

Soit $X$ le nombre de clients qui ont visité la grotte parmi les 100 clients tirés. Le tirage avec remise modélise 100 épreuves de Bernoulli indépendantes de probabilité de succès $0{,}66$. Donc $X$ suit la loi binomiale $\mathcal{B}(100;0{,}66)$.

Le seuil « au moins les trois quarts » correspond à $X\geq 75$. La probabilité cherchée, notée $q$, est la somme $\sum_{k=75}^{100}\binom{100}{k}(0{,}66)^k(0{,}34)^{100-k}$. À $10^{-3}$ près, la calculatrice donne

$$\boxed{q\approx0{,}034}.$$

## Exercice 3 — Partie A

### Q1

#### Solution

Par croissance comparée du logarithme et de la fonction identité,

$$\boxed{\lim_{x\to+\infty}f(x)=0}.$$

### Q2.a

#### Solution

Pour $x\geq1$, la dérivation du quotient donne

$$\begin{aligned}
f'(x)&=\frac{(1/x)\cdot x-\ln x}{x^2}\\
&=\boxed{\frac{1-\ln x}{x^2}}.
\end{aligned}$$

### Q2.b

#### Solution

Le dénominateur $x^2$ est strictement positif. Comme le logarithme est strictement croissant et que $\ln e=1$, le numérateur est positif pour $1\leq x<e$, nul en $e$ et négatif pour $x>e$. **Le tableau de signes de l’énoncé est donc vérifié.**

### Q2.c

#### Solution

On a $f(1)=0$ et $f(e)=1/e$. Le signe de la dérivée et la limite de la Q1 donnent le tableau complet.

$$\begin{array}{c|ccccc}
x & 1 & & e & & +\infty \\ \hline
f'(x) & & + & 0 & - & \\ \hline
f(x) & 0 & \nearrow & \frac1e & \searrow & 0
\end{array}$$

### Q3.a

#### Solution

La fonction $f$ est continue sur $[1\,;e]$. Ses valeurs aux bornes sont $f(1)=0$ et $f(e)=1/e$.

Pour tout $k\in[0\,;1/e]$, le théorème des valeurs intermédiaires assure l’existence d’une solution de $f(x)=k$ sur $[1\,;e]$. La stricte croissance de $f$ sur ce segment assure **l’unicité de cette solution**.

### Q3.b

#### Solution

D’après le tableau de variations, le maximum de $f$ sur $[1\,;+\infty[$ vaut $1/e$. Pour $k>1/e$, l’équation $f(x)=k$ admet donc **zéro solution** sur cet intervalle.

## Exercice 3 — Partie B

### Q1

#### Solution

Sur $\mathbb{R}$,

$$g'(x)=\frac14 e^{x/4}.$$

Cette dérivée est strictement positive. **La fonction $g$ est strictement croissante sur $\mathbb{R}$.**

### Q2

#### Solution

Au rang $0$, $u_0=1$ et $u_1=e^{1/4}$, donc $u_0\leq u_1\leq e$.

Supposons $u_n\leq u_{n+1}\leq e$ pour un entier $n$. Par croissance de $g$, on a $g(u_n)\leq g(u_{n+1})\leq g(e)$.

Puisque $e<4$, on a $g(e)=e^{e/4}<e$. Par la définition de la suite, on obtient $u_{n+1}\leq u_{n+2}\leq e$.

Par récurrence, **$u_n\leq u_{n+1}\leq e$ pour tout entier naturel $n$**.

### Q3

#### Solution

La suite $(u_n)$ est croissante et majorée par $e$. **Elle est donc convergente.** Comme $u_0=1$, sa limite $\ell$ appartient à $[1\,;e]$.

### Q4

#### Solution

Par l’équation admise dans l’énoncé, $e^{\ell/4}=\ell$. Comme $\ell\geq1$, on peut prendre le logarithme et obtenir $\ln \ell=\ell/4$. En divisant par $\ell$,

$$\boxed{f(\ell)=\frac14}.$$

### Q5

#### Solution

La limite $\ell$ est l’unique solution de $f(x)=1/4$ sur $[1\,;e]$, d’après la partie A et l’inégalité $1/4<1/e$.

À la calculatrice, $f(1{,}425)\approx0{,}24854$ et $f(1{,}43)\approx0{,}25012$. La croissance de $f$ donne $1{,}425<\ell<1{,}43$. Au centième,

$$\boxed{\ell\approx 1{,}43}.$$

## Exercice 4 — Géométrie dans l’espace

### Q1.a

#### Solution

On a $\overrightarrow{DE}=(12\,;-15\,;-6)$. Ce vecteur est le triple de $\vec d=(4\,;-5\,;-2)$, qui dirige donc $\Delta$. En prenant $D$ comme point de passage, on obtient la représentation attendue, avec $t\in\mathbb{R}$.

$$\boxed{\begin{cases}
x=-1+4t\\
y=6-5t\\
z=8-2t
\end{cases}}$$

### Q1.b

#### Solution

La droite $\Delta'$ a le même vecteur directeur $\vec d$ et passe par $O$. Une représentation paramétrique, avec $t\in\mathbb{R}$, est

$$\boxed{\begin{cases}
x=4t\\
y=-5t\\
z=-2t
\end{cases}}$$

### Q1.c

#### Solution

La première coordonnée de $F$ impose $t=1{,}36/4=0{,}34$. L’ordonnée obtenue est $-5t=-1{,}70$. La cote correspondante vaut $-2t=-0{,}68$ et diffère de la cote de $F$, qui vaut $-0{,}70$.

$$\boxed{F\notin\Delta'}$$

### Q2.a

#### Solution

On calcule $\overrightarrow{AB}=(2\,;2\,;-1)$ et $\overrightarrow{AC}=(2\,;0\,;4)$. Ces vecteurs ont la même première coordonnée non nulle et des deuxièmes coordonnées différentes. Ils sont donc non colinéaires. **Les points $A$, $B$ et $C$ définissent un plan.**

### Q2.b

#### Solution

Dans le repère orthonormé, les produits scalaires avec le vecteur directeur de $\Delta$ s’écrivent

$$\begin{aligned}
\vec d\cdot\overrightarrow{AB}&=8-10+2\\
&=0\\
\vec d\cdot\overrightarrow{AC}&=8-8\\
&=0.
\end{aligned}$$

Comme $\overrightarrow{AB}$ et $\overrightarrow{AC}$ sont non colinéaires, $\vec d$ est normal au plan $(ABC)$. **La droite $\Delta$ est perpendiculaire au plan $(ABC)$.**

### Q2.c

#### Solution

Le vecteur normal $\vec d$ donne une équation de la forme $4x-5y-2z+c=0$. Comme $A$ appartient au plan, $-4+5-6+c=0$, d’où $c=5$.

$$\boxed{4x-5y-2z+5=0}$$

### Q3.a

#### Solution

Pour $t=2$, la représentation paramétrique de $\Delta$ donne le point $(7\,;-4\,;4)$, qui est $G$. **Le point $G$ appartient à $\Delta$.**

### Q3.b

#### Solution

La droite $\Delta$ passe par $G$ et est perpendiculaire au plan $(ABC)$. Le projeté $H$ est donc leur point d’intersection. On remplace les coordonnées du point de paramètre $t$ dans l’équation du plan.

$$4(-1+4t)-5(6-5t)-2(8-2t)+5=0$$

On obtient $45t-45=0$, donc $t=1$. **Le projeté orthogonal est $H(3\,;1\,;6)$.**

### Q3.c

#### Solution

La distance de $G$ au plan est $GH$. Comme $\overrightarrow{GH}=(-4\,;5\,;2)$,

$$\begin{aligned}
GH&=\sqrt{(-4)^2+5^2+2^2}\\
&=\boxed{3\sqrt5}.
\end{aligned}$$

### Q4.a

#### Solution

Les vecteurs issus de $A$ vérifient

$$\begin{aligned}
\overrightarrow{AB}\cdot\overrightarrow{AC}&=2\times2+2\times0+(-1)\times4\\
&=0.
\end{aligned}$$

**Le triangle $ABC$ est rectangle en $A$.**

### Q4.b

#### Solution

On a $AB=\sqrt{2^2+2^2+(-1)^2}=3$ et $AC=\sqrt{2^2+0^2+4^2}=2\sqrt5$. L’aire $\mathcal{B}$ de la base $ABC$ vaut donc

$$\begin{aligned}
\mathcal{B}&=\frac{AB\times AC}{2}\\
&=3\sqrt5.
\end{aligned}$$

La hauteur issue de $G$ vaut $GH=3\sqrt5$.

$$\begin{aligned}
V&=\frac13\mathcal{B}\,GH\\
&=\frac13(3\sqrt5)^2\\
&=\boxed{15\ \text{unités de volume}}.
\end{aligned}$$

## Bilan

- **Exercice 1.** Les réponses du QCM sont **b, c, d, b, a, a**.
- **Exercice 2.** La probabilité de visiter la grotte vaut $0{,}66$. La dépense moyenne est de 11,70 euros aux tarifs initiaux. Pour la porter à 15 euros, le prix de la grotte est de 10 euros.
- **Exercice 3.** Le maximum de $f$ vaut $1/e$ et la suite converge vers la solution de $f(x)=1/4$ située dans $[1\,;e]$, soit environ $1{,}43$.
- **Exercice 4.** Le projeté de $G$ sur $(ABC)$ est $H(3\,;1\,;6)$. Le volume du tétraèdre est de 15 unités de volume.

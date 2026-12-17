# Bac général Terminale — Mathématiques (spécialité) — Centres étrangers, jour 1 2026 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3a51261e5ac31a04bb7336e8c374e9706cc83c62#diff-0d3cb877f55b7d40a66f8d2056d44b6878424a453fd113dd8f1fb563e53173ae) |

## Présentation du sujet

L’épreuve dure quatre heures et comporte quatre exercices obligatoires. Ils portent sur les probabilités (5 points), cinq affirmations à justifier (5 points), la géométrie dans l’espace (4 points) et l’étude d’une fonction logarithmique suivie d’un calcul intégral (6 points). La calculatrice en mode examen ou sans mémoire est autorisée.

## Exercice 1 (5 points)

## Partie A

### Q1

#### Solution

Le fournisseur $C$ représente $1-0{,}60-0{,}12$, soit $0{,}28$ du stock. À partir de chaque fournisseur, les deux probabilités conditionnelles sont complémentaires. On obtient l’arbre pondéré suivant.

```text
Lame testée
├── 0,60 → A
│   ├── 0,90 → conforme
│   └── 0,10 → non conforme
├── 0,12 → B
│   ├── 0,95 → conforme
│   └── 0,05 → non conforme
└── 0,28 → C
    ├── 0,85 → conforme
    └── 0,15 → non conforme
```

### Q2

#### Solution

Le produit des probabilités le long du chemin passant par $A$ puis $\overline T$ donne

$$P(A\cap\overline T)=0{,}60\times0{,}10$$

$$\boxed{P(A\cap\overline T)=0{,}06}$$

La probabilité que la lame testée provienne du fournisseur $A$ et soit non conforme est **de 6 %**.

### Q3

#### Solution

Les événements $A$, $B$ et $C$ forment une partition. D’après la formule des probabilités totales,

$$P(T)=P(A)P_A(T)+P(B)P_B(T)+P(C)P_C(T)$$

$$P(T)=0{,}60\times0{,}90+0{,}12\times0{,}95+0{,}28\times0{,}85$$

$$\boxed{P(T)=0{,}892}$$

### Q4

#### Solution

On a $P(B\cap\overline T)=0{,}006$ par le produit $0{,}12\times0{,}05$. Par complémentarité, $P(\overline T)=0{,}108$. Ainsi,

$$P_{\overline T}(B)=\frac{P(B\cap\overline T)}{P(\overline T)}$$

$$P_{\overline T}(B)=\frac{0{,}006}{0{,}108}$$

$$\boxed{P_{\overline T}(B)\approx0{,}056}$$

## Partie B

### Q1

#### Solution

L’échantillon correspond à 75 essais indépendants. À chaque essai, le succès « la lame est non conforme » a pour probabilité $0{,}108$. Ainsi,

$$\boxed{X\sim\mathcal B(75\,;\,0{,}108)}$$

### Q2

#### Solution

$$P(X=6)=\binom{75}{6}(0{,}108)^6(0{,}892)^{69}$$

$$\boxed{P(X=6)\approx0{,}120}$$

### Q3

#### Solution

Le complément de « strictement plus de huit » est « au plus huit ». On calcule

$$P(X>8)=1-\sum_{k=0}^{8}\binom{75}{k}(0{,}108)^k(0{,}892)^{75-k}$$

$$P(X>8)\approx0{,}422$$

**L’équipementier a raison**, car cette probabilité est inférieure à 50 %.

## Partie C

### Q1

#### Solution

Pour chaque $i$, la variable $X_i$ suit la loi $\mathcal B(75\,;\,0{,}108)$. On obtient

$$E(X_i)=75\times0{,}108$$

$$V(X_i)=75\times0{,}108\times0{,}892$$

Par linéarité de l’espérance,

$$E(M_n)=\frac{n\times8{,}1}{n}$$

$$\boxed{E(M_n)=8{,}1}$$

Les variables $X_i$ étant indépendantes, les variances s’ajoutent dans la somme. Le facteur $1/n$ se met au carré dans la variance.

$$V(M_n)=\frac{n\times7{,}2252}{n^2}$$

$$\boxed{V(M_n)=\frac{7{,}2252}{n}}$$

### Q2

#### Solution

L’inégalité de Bienaymé–Tchebychev, appliquée à $M_n$ avec un écart de $2$, donne

$$P\bigl(|M_n-8{,}1|\ge2\bigr)\le\frac{V(M_n)}{2^2}$$

$$\boxed{P\bigl(|M_n-8{,}1|\ge2\bigr)\le\frac{1{,}8063}{n}}$$

### Q3

#### Solution

Par passage à l’événement contraire,

$$P\bigl(|M_n-8{,}1|<2\bigr)\ge1-\frac{1{,}8063}{n}$$

Il suffit que le membre de droite atteigne $0{,}95$. Cette condition équivaut à $0{,}05n\ge1{,}8063$, soit $n\ge36{,}126$.

**À partir de 37 compétitions**, la probabilité que le nombre moyen de lames non conformes par échantillon soit strictement compris entre $6{,}1$ et $10{,}1$ est d’au moins 95 %.

## Exercice 2 (5 points)

### Q1

#### Solution

La fonction proposée est $f(x)=4\mathrm e^{-x}+\cos x+\sin x$. Pour tout $x\in\mathbb R$, sa dérivée vaut

$$f'(x)=-4\mathrm e^{-x}-\sin x+\cos x$$

En ajoutant $f(x)$, on obtient

$$f'(x)+f(x)=2\cos x$$

La fonction $f$ vérifie donc l’équation différentielle sur $\mathbb R$. **L’affirmation 1 est vraie.**

### Q2

#### Solution

On pose $h(x)=2x-\sin x$ sur $\mathbb R$. Sa dérivée vérifie

$$h'(x)=2-\cos x$$

Comme $\cos x\le1$, on a $h'(x)\ge1$. La fonction $h$ est strictement croissante sur $\mathbb R$ et $h(0)=0$.

L’équation $f(x)=g(x)$ admet donc l’unique solution $x=0$.

**L’affirmation 2 est vraie.** L’unique intersection est $(0\,;\,0)$.

### Q3

#### Solution

Pour tout $n\in\mathbb N$,

$$v_n-2=\frac{\sin(n)-2}{n+1}$$

Puisque $|\sin(n)|\le1$, on a

$$|v_n-2|\le\frac{3}{n+1}$$

Le majorant tend vers $0$, donc $v_n$ tend vers $2$. **L’affirmation 3 est fausse.**

### Q4

#### Solution

Au rang $1$, on a bien $u_1=1^2$. Supposons $u_n=n^2$ pour un entier $n\ge1$. La relation de récurrence donne

$$u_{n+1}=n^2+2n+1$$

$$u_{n+1}=(n+1)^2$$

Par récurrence, $u_n=n^2$ pour tout entier $n\ge1$. **L’affirmation 4 est vraie.**

### Q5

#### Solution

La suite $(u_n)$ est géométrique de premier terme $u_0=1$ et de raison $q=\mathrm e^{-1}$. La somme des $n+1$ premiers termes vaut

$$S_n=\frac{1-q^{n+1}}{1-q}$$

Comme $0<q<1$, la puissance $q^{n+1}$ tend vers $0$. Ainsi,

$$\lim_{n\to+\infty}S_n=\frac{1}{1-\mathrm e^{-1}}$$

$$\boxed{\lim_{n\to+\infty}S_n=\frac{\mathrm e}{\mathrm e-1}}$$

**L’affirmation 5 est vraie.**

## Exercice 3 (4 points)

### Q1

#### Solution

Dans le repère donné, $E(0\,;\,0\,;\,1)$, $F(1\,;\,0\,;\,1)$ et $H(0\,;\,1\,;\,1)$. En prenant les moyennes des coordonnées des extrémités des segments $[EF]$, $[EH]$ et $[AE]$, on obtient respectivement

$$\boxed{I\left(\frac12\,;\,0\,;\,1\right)}$$

$$\boxed{J\left(0\,;\,\frac12\,;\,1\right)}$$

$$\boxed{K\left(0\,;\,0\,;\,\frac12\right)}$$

### Q2a

#### Solution

Le repère est orthonormal et $A$ est son origine. Le produit scalaire s’obtient donc à partir des coordonnées de $I$ et $J$.

$$\overrightarrow{AI}\cdot\overrightarrow{AJ}=\frac12\times0+0\times\frac12+1\times1$$

$$\boxed{\overrightarrow{AI}\cdot\overrightarrow{AJ}=1}$$

### Q2b

#### Solution

Les normes $\lVert\overrightarrow{AI}\rVert$ et $\lVert\overrightarrow{AJ}\rVert$ valent toutes deux $\sqrt5/2$. D’après la formule du produit scalaire avec l’angle,

$$\cos\bigl(\widehat{IAJ}\bigr)=\frac{1}{(\sqrt5/2)^2}$$

$$\cos\bigl(\widehat{IAJ}\bigr)=\frac45$$

$$\boxed{\widehat{IAJ}\approx36{,}9^\circ}$$

### Q3a

#### Solution

Le sommet $C$ a pour coordonnées $(1\,;\,1\,;\,0)$. Le vecteur $\overrightarrow{KC}$ a donc pour coordonnées $\left(1\,;\,1\,;\,-\frac12\right)$. On calcule

$$\overrightarrow{KC}\cdot\overrightarrow{AI}=\frac12-\frac12$$

$$\overrightarrow{KC}\cdot\overrightarrow{AJ}=\frac12-\frac12$$

Les deux produits scalaires sont nuls. Les vecteurs $\overrightarrow{AI}$ et $\overrightarrow{AJ}$ sont non colinéaires et dirigent le plan $(AIJ)$. Ainsi, **$\overrightarrow{KC}$ est normal au plan $(AIJ)$**.

### Q3b

#### Solution

Pour un point $P(x\,;\,y\,;\,z)$, l’appartenance au plan $(AIJ)$ équivaut à $\overrightarrow{AP}\cdot\overrightarrow{KC}=0$. On en déduit l’équation cartésienne

$$\boxed{x+y-\frac12z=0}$$

### Q4a

#### Solution

La droite $(KC)$ passe par $C$ et est perpendiculaire au plan $(AIJ)$. Le projeté $L$ est donc leur point d’intersection.

En partant de $K$ dans la direction de $\overrightarrow{KC}$, un point de la droite a pour coordonnées $\left(t\,;\,t\,;\,\frac{1-t}{2}\right)$ pour $t\in\mathbb R$. La condition d’appartenance au plan s’écrit

$$2t-\frac{1-t}{4}=0$$

On en tire $t=\frac19$, d’où

$$\boxed{L\left(\frac19\,;\,\frac19\,;\,\frac49\right)}$$

### Q4b

#### Solution

Sur la droite paramétrée à la question précédente, $C$ correspond à $t=1$ et $L$ à $t=\frac19$, ce qui donne

$$\overrightarrow{CL}=-\frac89\overrightarrow{KC}$$

La norme de $\overrightarrow{KC}$ est $\sqrt{1+1+\frac14}$, soit $\frac32$. La distance du point $C$ au plan $(AIJ)$ est la longueur $CL$.

$$CL=\frac89\times\frac32$$

$$\boxed{CL=\frac43}$$

### Q5a

#### Solution

Le vecteur $\overrightarrow{IM}$ a pour coordonnées $\left(\frac12\,;\,m\,;\,0\right)$. Il est non nul et dirige la droite $(IM)$, qui passe par $I$. Pour $s\in\mathbb R$, on obtient

$$
\begin{cases}
x=\dfrac12s+\dfrac12\\
y=ms\\
z=1
\end{cases}
$$

### Q5b

#### Solution

La troisième coordonnée de $\overrightarrow{IM}$ est nulle et celle de $\overrightarrow{KC}$ vaut $-\frac12$. Les deux vecteurs directeurs sont non colinéaires. Les droites sont donc coplanaires exactement lorsqu’elles sont sécantes.

Un point commun doit avoir $z=1$. Sur $(KC)$, la condition $\frac{1-t}{2}=1$ impose $t=-1$. On obtient le point $(-1\,;\,-1\,;\,1)$.

Sur $(IM)$, son abscisse impose $\frac12s+\frac12=-1$, donc $s=-3$. L’ordonnée correspondante vaut $-3m$. Elle est égale à $-1$ exactement pour $m=\frac13$.

**Non, les droites sont coplanaires uniquement pour $m=\frac13$.**

## Exercice 4 (6 points)

## Partie A — Étude de la fonction

### Q1a

#### Solution

La fonction est donnée par $f(x)=x^{-2}\ln x$.

Quand $x$ tend vers $0$ par valeurs positives, le facteur $x^{-2}$ tend vers $+\infty$. Le facteur $\ln x$ tend vers $-\infty$. Ainsi,

$$\boxed{\lim_{x\to0^+}f(x)=-\infty}$$

À l’infini, par croissances comparées, $\ln(x)/x$ tend vers $0$. En multipliant par $1/x$, on obtient

$$\boxed{\lim_{x\to+\infty}f(x)=0}$$

### Q1b

#### Solution

La courbe $\mathcal C_f$ admet **l’asymptote verticale $x=0$** et **l’asymptote horizontale $y=0$ en $+\infty$**.

### Q2

#### Solution

Par dérivation du produit $(\ln x)x^{-2}$ sur $]0\,;\,+\infty[$,

$$f'(x)=\frac1x\,x^{-2}-2(\ln x)x^{-3}$$

$$\boxed{f'(x)=\frac{1-2\ln x}{x^3}}$$

### Q3

#### Solution

Comme $x^3>0$, le signe de $f'(x)$ est celui de $1-2\ln x$. Le logarithme est strictement croissant et prend la valeur $\frac12$ en $\sqrt{\mathrm e}$. On obtient le tableau suivant.

$$
\begin{array}{c|ccccc}
x & 0^+ & & \sqrt{\mathrm e} & & +\infty \\
\hline
f'(x) & & + & 0 & - & \\
\hline
f(x) & -\infty & \nearrow & \dfrac{1}{2\mathrm e} & \searrow & 0
\end{array}
$$

Le maximum de $f$ vaut **$\frac{1}{2\mathrm e}$**, atteint en $\sqrt{\mathrm e}$.

Cette valeur résulte de $\ln(\sqrt{\mathrm e})=\frac12$ et du carré de $\sqrt{\mathrm e}$, qui vaut $\mathrm e$. La limite en $0^+$ exclut un minimum.

### Q4

#### Solution

On a $f(1)=0$ et $f'(1)=1$. La tangente $\Delta$ au point d’abscisse $1$ a pour équation

$$\boxed{y=x-1}$$

### Q5

#### Solution

On dérive $(1-2\ln x)x^{-3}$ pour $x>0$.

$$f''(x)=-\frac2x\,x^{-3}-3(1-2\ln x)x^{-4}$$

$$\boxed{f''(x)=\frac{-5+6\ln x}{x^4}}$$

### Q6a

#### Solution

Le dénominateur $x^4$ est strictement positif. Le numérateur $-5+6\ln x$ s’annule en $c=\mathrm e^{5/6}$ et passe du signe négatif au signe positif en ce point. **$f$ est concave sur $]0\,;\,c]$ et convexe sur $[c\,;\,+\infty[$.**

La courbe possède un unique point d’inflexion d’abscisse $c$. Son ordonnée est le quotient de $\ln c=\frac56$ par $c^2=\mathrm e^{5/3}$. On obtient le point

$$\boxed{\left(\mathrm e^{5/6}\,;\,\frac{5}{6\mathrm e^{5/3}}\right)}$$

### Q6b

#### Solution

Sur $]0\,;\,\mathrm e^{5/6}]$, la fonction est concave, donc sa courbe est en dessous de la tangente en $1$. L’équation de cette tangente donne, pour tout $x$ dans cet intervalle,

$$\boxed{x-1\ge\frac{\ln x}{x^2}}$$

### Q7

#### Solution

Posons $c=\mathrm e^{5/6}$. Puisque $c>\sqrt{\mathrm e}$, la fonction $f$ est décroissante sur $[c\,;\,+\infty[$. Pour $x\ge c$, on a

$$f(x)\le f(c)$$

La question précédente donne $f(c)\le c-1$. Comme $c-1\le x-1$, on en déduit sur $[c\,;\,+\infty[$

$$\boxed{x-1\ge\frac{\ln x}{x^2}}$$

## Partie B — Suite d’intégrales

### Q1

#### Solution

La fonction $f$ est positive ou nulle sur $[1\,;\,+\infty[$. **$I_n$ représente l’aire**, en unités d’aire, du domaine compris entre $\mathcal C_f$ et l’axe des abscisses.

Les droites $x=1$ et $x=n$ limitent ce domaine. Cette aire vaut $0$ pour $n=1$.

### Q2

#### Solution

D’après la relation de Chasles,

$$I_{n+1}-I_n=\int_n^{n+1} f(x)\,\mathrm dx$$

Cette intégrale est strictement positive, car $f$ est continue et strictement positive à l’intérieur de $[n\,;\,n+1]$ pour tout $n\ge1$. **La suite $(I_n)$ est strictement croissante.**

### Q3

#### Solution

Les rectangles ont tous une largeur de $1$. Le premier, sur $[1\,;\,2]$, a pour hauteur le maximum $1/(2\mathrm e)$.

Pour chaque entier $i$ de $2$ à $9$, le rectangle de base $[i\,;\,i+1]$ a pour hauteur $f(i)$, l’ordonnée de la courbe à gauche. Son aire vaut $\ln(i)/i^2$.

```python
from math import *

S = 1 / (2 * exp(1))
for i in range(2, 10):
    S = S + log(i) / i**2
print(S)
```

Le script donne une approximation de $I_{10}$ par excès, égale à **$0{,}7794$** environ.

### Q4

#### Solution

Pour l’intégration par parties, on prend $u(x)=\ln x$ et $v'(x)=1/x^2$. On a donc $u'(x)=1/x$ et on peut prendre $v(x)=-1/x$.

$$I_n=\left[-\frac{\ln x}{x}\right]_1^n+\int_1^n\frac{\mathrm dx}{x^2}$$

$$I_n=\left[-\frac{\ln x+1}{x}\right]_1^n$$

$$I_n=1-\frac{1+\ln n}{n}$$

$$\boxed{I_n=\frac{n-1-\ln n}{n}}$$

### Q5

#### Solution

L’expression précédente donne

$$I_n=1-\frac1n-\frac{\ln n}{n}$$

Le terme $1/n$ tend vers $0$. Le quotient $\ln(n)/n$ tend également vers $0$ par croissances comparées. Donc

$$\boxed{\lim_{n\to+\infty}I_n=1}$$

## Bilan

- Le taux de conformité est $0{,}892$ et le seuil suffisant établi par l’inégalité de Bienaymé–Tchebychev est de 37 compétitions.
- Les affirmations 1, 2, 4 et 5 sont vraies. L’affirmation 3 est fausse.
- Dans le cube, le point $C$ est à une distance $\frac43$ du plan $(AIJ)$. Les droites $(IM)$ et $(KC)$ sont coplanaires pour la seule valeur $m=\frac13$.
- La droite d’équation $y=x-1$ majore la courbe de $f$ sur tout son domaine. La suite des aires $I_n$ est croissante et converge vers $1$.

# Bac général Terminale — Mathématiques (spécialité) — Métropole (2) 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6d9afb62b205b97ee67277870935bb5dac8c19d9#diff-98459f6d48e2a2bd5b16bc3a6ddf2f1e87208b253633a9606ab5f7c38142a591) |

## Présentation du sujet

L’épreuve du 8 juin 2021 dure quatre heures. Elle comprend trois exercices communs sur la géométrie dans l’espace, les probabilités et les suites. Le candidat traite ensuite un seul des exercices A et B, qui portent respectivement sur le logarithme et sur l’exponentielle. Les deux options sont corrigées ci-dessous.

## Exercice 1, commun à tous les candidats (4 points)

### Q1

#### Solution

Pour obtenir l’abscisse $11$ sur $\mathcal D'$, on prend $t=5$. L’ordonnée vaut alors $-9$ et la cote $-22$.

**Réponse b. Le point $M_2(11\,;\,-9\,;\,-22)$ appartient à $\mathcal D'$.**

### Q2

#### Solution

Les coefficients de $t$ dans la représentation paramétrique donnent un vecteur directeur.

$$
\boxed{\vec u_3=\begin{pmatrix}3\\-3\\-6\end{pmatrix}}
$$

**Réponse c.**

### Q3

#### Solution

Les coordonnées du vecteur $\overrightarrow{AB}$ sont $(-2\,;\,2\,;\,4)$. Ainsi,

$$
\overrightarrow{AB}=-\frac23\vec u_3
$$

De plus, $t=\frac53$ donne le point $A$ sur $\mathcal D'$. Les deux droites ont la même direction et passent par $A$.

**Réponse d. Les droites $\mathcal D$ et $\mathcal D'$ sont confondues.**

### Q4

#### Solution

Le plan $\mathcal P$ a pour vecteur normal $\vec n$ de coordonnées $(1\,;\,m\,;\,-2)$. La droite $\mathcal D$ est parallèle au plan si et seulement si le produit scalaire de $\overrightarrow{AB}$ et de $\vec n$ est nul. On calcule

$$
\overrightarrow{AB}\cdot\vec n=2m-10
$$

Il s’annule pour $m=5$. Pour cette valeur, le membre de gauche de l’équation du plan vaut $18$ en $A$. La droite est donc strictement parallèle au plan.

**Réponse c. $m=5$.**

## Exercice 2, commun à tous les candidats (6 points)

### Q1.a

#### Solution

Dans l’arbre pondéré suivant, « non-M » désigne $\overline M$ et « non-T » désigne $\overline T$.

```text
Départ
├─ 0,40 → M
│  ├─ 0,90 → T
│  └─ 0,10 → non-T
└─ 0,60 → non-M
   ├─ 0,15 → T
   └─ 0,85 → non-T
```

### Q1.b

#### Solution

On multiplie les probabilités sur le chemin qui passe par $M$ et aboutit à $T$.

$$
\begin{aligned}
P(M\cap T)&=P(M)\,P(T\mid M)\\
&=0{,}40\times0{,}90\\
&=\boxed{0{,}36}
\end{aligned}
$$

### Q1.c

#### Solution

Les événements $M$ et $\overline M$ forment une partition. D’après la formule des probabilités totales,

$$
\begin{aligned}
P(T)&=P(M\cap T)+P(\overline M\cap T)\\
&=0{,}36+0{,}60\times0{,}15\\
&=\boxed{0{,}45}
\end{aligned}
$$

### Q1.d

#### Solution

La probabilité cherchée est conditionnée par $T$.

$$
\begin{aligned}
P(M\mid T)&=\frac{P(M\cap T)}{P(T)}\\
&=\frac{0{,}36}{0{,}45}\\
&=\boxed{0{,}8}
\end{aligned}
$$

### Q2.a

#### Solution

Le tirage avec remise modélise une répétition de $20$ épreuves de Bernoulli indépendantes. Le succès est l’obtention d’un test positif, de probabilité $0{,}45$ à chaque épreuve. Comme $X$ compte les succès,

$$
\boxed{X\sim\mathcal B(20\,;\,0{,}45)}
$$

### Q2.b

#### Solution

La probabilité d’obtenir exactement cinq tests positifs est

$$
\begin{aligned}
P(X=5)&=\binom{20}{5}(0{,}45)^5(0{,}55)^{15}\\
&\approx\boxed{0{,}036}
\end{aligned}
$$

### Q2.c

#### Solution

« Au plus huit » correspond au cumul de $0$ à $8$ succès.

$$
\begin{aligned}
P(X\leq 8)&=\sum_{k=0}^{8}\binom{20}{k}(0{,}45)^k(0{,}55)^{20-k}\\
&\approx\boxed{0{,}414}
\end{aligned}
$$

### Q2.d

#### Solution

L’espérance d’une variable binomiale est le produit du nombre d’épreuves par la probabilité d’un succès.

$$
\begin{aligned}
\mathbb E(X)&=20\times0{,}45\\
&=\boxed{9}
\end{aligned}
$$

**Sur un grand nombre d’échantillons de vingt chats, le nombre moyen de tests positifs est proche de neuf par échantillon.**

### Q3.a

#### Solution

L’événement contraire d’« au moins un test positif » est « tous les tests sont négatifs ». La probabilité d’un test négatif est $0{,}55$. Par indépendance des tirages, la probabilité de n’obtenir que des tests négatifs est $(0{,}55)^n$. Ainsi,

$$
\boxed{p_n=1-(0{,}55)^n}
$$

### Q3.b

#### Solution

La variable `P` contient $p_n$ au moment de chaque évaluation de la condition `P < 0.99`. Au départ, $p_0=0$. La boucle examine les tailles successives jusqu’à ce que la condition devienne fausse. Comme $(0{,}55)^n$ tend vers $0$, ce seuil est atteint.

**Le programme renvoie le plus petit entier $n$ pour lequel la probabilité d’au moins un test positif atteint ou dépasse $0{,}99$.**

### Q3.c

#### Solution

La suite $(p_n)$ est croissante puisque les puissances de $0{,}55$ décroissent. En calculant les probabilités aux tailles sept et huit, on obtient

$$
\begin{aligned}
p_7&\approx 0{,}985\\
p_8&\approx 0{,}992
\end{aligned}
$$

La première valeur est inférieure à $0{,}99$ et la seconde est supérieure à $0{,}99$. **Le programme renvoie $8$.**

## Exercice 3, commun à tous les candidats (5 points)

### Q1

#### Solution

La colonne des quotients commence à $4$ et augmente de $1$ à chaque ligne. La relation de récurrence donne $u_1=\frac45$ et $u_2=\frac23$, ce qui permet de retrouver les quotients 5 et 6. On conjecture donc

$$
\boxed{\frac{4}{u_n}=n+4}
$$

### Q2

#### Solution

On démontre la positivité par récurrence. Au rang $0$, la valeur $u_0=1$ est strictement positive. Supposons $u_n>0$ à un rang donné. Alors $4u_n$ et $u_n+4$ sont strictement positifs. D’après la relation de récurrence,

$$
u_{n+1}=\frac{4u_n}{u_n+4}
$$

On a donc $u_{n+1}>0$. **Par récurrence, $u_n>0$ pour tout entier naturel $n$.**

### Q3

#### Solution

Pour tout entier naturel $n$,

$$
u_{n+1}-u_n=-\frac{u_n^2}{u_n+4}
$$

La Q2 assure que $u_n^2$ et $u_n+4$ sont strictement positifs. **La suite $(u_n)$ est strictement décroissante.**

### Q4

#### Solution

La suite $(u_n)$ est décroissante et minorée par $0$. D’après le théorème de convergence des suites monotones, **elle converge vers une limite supérieure ou égale à $0$.**

### Q5

#### Solution

Tous les termes $u_n$ sont strictement positifs. On peut donc écrire

$$
\begin{aligned}
v_{n+1}&=\frac{4}{u_{n+1}}\\
&=\frac{u_n+4}{u_n}\\
&=1+\frac{4}{u_n}\\
&=v_n+1
\end{aligned}
$$

La suite $(v_n)$ est arithmétique de raison $1$. Son premier terme est $v_0=4$, puisque $u_0=1$. On en déduit, pour tout entier naturel $n$,

$$
\boxed{v_n=4+n}
$$

### Q6

#### Solution

Par définition de $v_n$ et d’après la Q5, pour tout entier naturel $n$,

$$
\boxed{u_n=\frac{4}{n+4}}
$$

Le dénominateur tend vers $+\infty$. Ainsi,

$$
\boxed{\lim_{n\to+\infty}u_n=0}
$$

## Exercice A — Partie I

### Q1

#### Solution

En zéro par la droite, le logarithme tend vers $-\infty$ et le facteur $\frac1{x^2}$ vers $+\infty$. Leur produit tend vers $-\infty$.

$$
\boxed{\lim_{x\to0^+}h(x)=-\infty}
$$

En $+\infty$, $\frac{\ln(x)}x$ tend vers $0$ par croissance comparée. Le produit de ce quotient par $\frac1x$ tend donc vers $0$.

$$
\boxed{\lim_{x\to+\infty}h(x)=1}
$$

### Q2

#### Solution

En dérivant le produit $\ln(x)x^{-2}$, on obtient pour tout $x>0$

$$
\begin{aligned}
h'(x)&=\frac1x x^{-2}-2\ln(x)x^{-3}\\
&=\boxed{\frac{1-2\ln(x)}{x^3}}
\end{aligned}
$$

### Q3

#### Solution

Le dénominateur de $h'(x)$ est positif. Comme le logarithme est strictement croissant, le numérateur est positif pour $x<\sqrt e$, nul pour $x=\sqrt e$ et négatif pour $x>\sqrt e$.

**La fonction $h$ est strictement croissante sur $]0\,;\,\sqrt e]$ et strictement décroissante sur $[\sqrt e\,;\,+\infty[$.**

### Q4

#### Solution

La fonction $h$ est continue et strictement croissante sur $\left[\frac12\,;\,1\right]$. On a

$$
\begin{aligned}
h\left(\frac12\right)&=1-4\ln(2)\\
&\approx -1{,}773
\end{aligned}
$$

On a aussi $h(1)=1$. Le théorème des valeurs intermédiaires donne une solution dans $\left]\frac12\,;\,1\right[$.

La stricte croissance de $h$ sur $]0\,;\,1]$ garantit l’unicité sur cet intervalle. Pour $x\geq1$, $\ln(x)\geq0$, donc $h(x)\geq1$.

**L’équation admet une unique solution $\alpha$ sur $]0\,;\,+\infty[$, avec $\frac12<\alpha<1$.**

### Q5

#### Solution

Sur $]0\,;\,1]$, la fonction $h$ est strictement croissante et s’annule en $\alpha$. Elle est donc négative avant cette abscisse et positive ensuite jusqu’à 1. Au-delà de 1, on a $h(x)\geq1$.

| $x$ | $]0\,;\,\alpha[$ | $\alpha$ | $]\alpha\,;\,+\infty[$ |
| --- | :---: | :---: | :---: |
| Signe de $h(x)$ | $-$ | $0$ | $+$ |

## Exercice A — Partie II

### Q1

#### Solution

Pour tout réel $x>0$,

$$
\begin{aligned}
f_1(x)-f_2(x)&=x-1-\frac{\ln(x)}{x^2}-\left(x-2-\frac{2\ln(x)}{x^2}\right)\\
&=1+\frac{\ln(x)}{x^2}\\
&=\boxed{h(x)}
\end{aligned}
$$

### Q2

#### Solution

Le signe de $h$ donne la position relative des courbes. **Sur $]0\,;\,\alpha[$, $\mathcal C_1$ est au-dessous de $\mathcal C_2$. Sur $]\alpha\,;\,+\infty[$, elle est au-dessus.**

L’égalité $f_1(x)=f_2(x)$ équivaut à $h(x)=0$, donc l’unique intersection a pour abscisse $\alpha$. Comme $h(\alpha)=0$, on a

$$
\frac{\ln(\alpha)}{\alpha^2}=-1
$$

En remplaçant ce quotient dans $f_1(\alpha)$, on obtient

$$
\begin{aligned}
f_1(\alpha)&=\alpha-1-(-1)\\
&=\alpha
\end{aligned}
$$

**Le point d’intersection a pour coordonnées $(\alpha\,;\,\alpha)$.**

## Exercice B — Partie I

### Q1

#### Solution

Sur la portion tracée, la courbe de $f'$ est au-dessus de l’axe des abscisses avant $-1$ et au-dessous après $-1$. La partie II confirme ce signe puisque $f'(x)=(-x-1)e^{-x}$ et que $e^{-x}$ est strictement positif.

Le signe de $f'$ donne le sens de variation. **On conjecture que $f$ est strictement croissante sur $]-\infty\,;\,-1]$ et strictement décroissante sur $[-1\,;\,+\infty[$.**

### Q2

#### Solution

Le tracé de $f'$ descend jusqu’à son minimum en $x=0$, puis remonte. Ces variations sont confirmées en partie II par $f''(x)=xe^{-x}$, qui a le signe de $x$.

Les variations de $f'$ renseignent sur la convexité. **On conjecture que $f$ est concave sur $]-\infty\,;\,0]$ et convexe sur $[0\,;\,+\infty[$.**

## Exercice B — Partie II

### Q1

#### Solution

Pour tout réel $x$,

$$
\begin{aligned}
f(x)&=(x+2)e^{-x}\\
&=\boxed{\frac{x}{e^x}+2e^{-x}}
\end{aligned}
$$

En $+\infty$, $\frac{x}{e^x}$ tend vers $0$ par croissance comparée. Il en va de même de $2e^{-x}$.

$$
\boxed{\lim_{x\to+\infty}f(x)=0}
$$

**La droite d’équation $y=0$ est une asymptote horizontale à $\mathcal C$ en $+\infty$.**

### Q2.a

#### Solution

La dérivation du produit donne, pour tout réel $x$,

$$
\begin{aligned}
f'(x)&=e^{-x}-(x+2)e^{-x}\\
&=\boxed{(-x-1)e^{-x}}
\end{aligned}
$$

### Q2.b

#### Solution

Le facteur $e^{-x}$ est strictement positif. Le signe de $f'(x)$ est donc celui de $-x-1$. Le maximum est atteint en $-1$ et vaut $f(-1)=e$.

Le tableau rassemble les variations et les limites aux deux bornes du domaine.

| $x$ | $-\infty$ | $]-\infty\,;\,-1[$ | $-1$ | $]-1\,;\,+\infty[$ | $+\infty$ |
| --- | :---: | :---: | :---: | :---: | :---: |
| Signe de $f'(x)$ | | $+$ | $0$ | $-$ | |
| Variations de $f$ | $-\infty$ | $\nearrow$ | $e$ | $\searrow$ | $0$ |

### Q2.c

#### Solution

La fonction $f$ est continue et strictement croissante sur $[-2\,;\,-1]$. On a $f(-2)=0$ et $f(-1)=e$. La valeur $2$ est comprise strictement entre ces deux valeurs. Le théorème des valeurs intermédiaires et la stricte croissance donnent une unique solution $\alpha$ sur cet intervalle.

À la calculatrice, on obtient

$$
\begin{aligned}
f(-1{,}60)&\approx1{,}981\\
f(-1{,}59)&\approx2{,}011
\end{aligned}
$$

La stricte croissance donne $-1{,}60<\alpha<-1{,}59$. **À $10^{-1}$ près, $\alpha\approx-1{,}6$.**

### Q3

#### Solution

En dérivant $f'$, on obtient

$$
\begin{aligned}
f''(x)&=-e^{-x}+(x+1)e^{-x}\\
&=\boxed{xe^{-x}}
\end{aligned}
$$

Le signe de $f''(x)$ est celui de $x$. **La fonction $f$ est concave sur $]-\infty\,;\,0]$ et convexe sur $[0\,;\,+\infty[$.**

La dérivée seconde change de signe en $0$, où $f(0)=2$. **Le point $A(0\,;\,2)$ est un point d’inflexion de $\mathcal C$.**

## Bilan

- Le QCM se résout à partir d’une représentation paramétrique, de la colinéarité et du produit scalaire avec un vecteur normal.
- L’arbre pondéré donne la probabilité d’un test positif. Le tirage avec remise conduit ensuite à une loi binomiale et à un premier seuil atteint pour huit tirages.
- Les quotients $\frac4{u_n}$ forment une suite arithmétique, d’où l’expression de $u_n$ et sa convergence vers $0$.
- Dans l’option A, le signe de $h$ ordonne les deux courbes. Dans l’option B, le signe de $f'$ détermine les variations et celui de $f''$ la convexité.

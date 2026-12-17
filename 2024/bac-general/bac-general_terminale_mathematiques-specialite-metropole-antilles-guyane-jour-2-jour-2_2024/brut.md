# Bac général Terminale — Mathématiques (spécialité) — Métropole, Antilles-Guyane jour 2 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | Claude Opus 5.5 | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/59f2afe57da9deffe6db383c1ac450614f84decd#diff-182df4ed191a3bd6566c07cafc29841b663913d4cd98eee1f4b6a46c8c840dd2) |

## Présentation du sujet

Épreuve écrite d'enseignement de spécialité mathématiques du baccalauréat général, session 2024, jour 2 (sujet 24-MATJ2ME2). Durée : quatre heures, calculatrice en mode examen autorisée. Le candidat traite les quatre exercices :

- **Exercice 1** (5 points) : probabilités conditionnelles, loi binomiale, somme de variables aléatoires indépendantes, inégalité de Bienaymé-Tchebychev ;
- **Exercice 2** (5 points) : taux de chlore d'une piscine, modèle discret par une suite arithmético-géométrique (récurrence, limite, algorithme de seuil en Python), puis modèle continu par une équation différentielle du type $y'=ay+b$ ;
- **Exercice 3** (6 points) : lecture graphique, étude d'une fonction comportant un logarithme (limite, variations, théorème des valeurs intermédiaires, convexité), puis minimisation d'une distance ;
- **Exercice 4** (4 points) : quatre affirmations de géométrie dans l'espace, à justifier.

Comme le demande l'énoncé, les probabilités sont arrondies à $10^{-3}$.

## Exercice 1

### Q1

#### Solution

La proportion de 91,7 % porte sur l'ensemble des étudiants interrogés. Celle de 65 % porte sur les seuls étudiants ayant échoué. Donc :

$$
\boxed{P(Q)=0{,}917}
$$

$$
\boxed{P_{\overline{R}}(\overline{Q})=0{,}65}
$$

### Q2.a

#### Solution

On a $P(R)=x$, donc $P(\overline{R})=1-x$.

Parmi les étudiants ayant réussi, 98 % ont répondu « oui » : $P_R(Q)=0{,}98$ et $P_R(\overline{Q})=0{,}02$.

Parmi les étudiants ayant échoué, 65 % ont répondu « non » : $P_{\overline{R}}(\overline{Q})=0{,}65$ et $P_{\overline{R}}(Q)=0{,}35$.

Arbre pondéré complété (chaque niveau de la liste est un niveau de l'arbre, suivi de la probabilité portée par la branche) :

- $R$ : $x$
  - $Q$ : $0{,}98$
  - $\overline{Q}$ : $0{,}02$
- $\overline{R}$ : $1-x$
  - $Q$ : $0{,}35$
  - $\overline{Q}$ : $0{,}65$

### Q2.b

#### Solution

Les événements $R$ et $\overline{R}$ forment une partition de l'univers. D'après la formule des probabilités totales :

$$
\begin{aligned}
P(Q) &= P(R\cap Q)+P(\overline{R}\cap Q)\\
&= P(R)\times P_R(Q)+P(\overline{R})\times P_{\overline{R}}(Q)\\
&= 0{,}98x+0{,}35(1-x)\\
&= 0{,}63x+0{,}35
\end{aligned}
$$

Comme $P(Q)=0{,}917$, on obtient l'équation $0{,}63x+0{,}35=0{,}917$. Ainsi $0{,}63x=0{,}567$ et $x=\dfrac{0{,}567}{0{,}63}$, d'où :

$$
\boxed{x=0{,}9}
$$

### Q3

#### Solution

On cherche $P_Q(R)$, avec $P(Q)\neq 0$ :

$$
\begin{aligned}
P_Q(R) &= \frac{P(R\cap Q)}{P(Q)}\\
&= \frac{0{,}9\times 0{,}98}{0{,}917}\\
&= \frac{0{,}882}{0{,}917}
\end{aligned}
$$

$$
\boxed{P_Q(R)\approx 0{,}962}
$$

**Sachant que l'étudiant a répondu « oui », la probabilité qu'il ait réussi l'examen est d'environ 0,962.**

### Q4

#### Solution

Si la directrice récompense les étudiants ayant obtenu au moins la note $k$, la proportion d'étudiants récompensés est $P(N\geqslant k)$. Cette probabilité diminue quand $k$ augmente. On compare les probabilités obtenues à $0{,}65$.

La variable $N$ prend des valeurs entières, donc :

$$
P(N\geqslant k)=1-P(N\leqslant k-1)
$$

Avec la fonction de répartition de la loi binomiale $\mathcal{B}(20\,;0{,}615)$, on obtient à la calculatrice les probabilités suivantes, arrondies à $10^{-3}$.

$$
\begin{array}{c|ccc}
k & 11 & 12 & 13\\
\hline
P(N\leqslant k-1) & 0{,}203 & 0{,}351 & 0{,}529\\
P(N\geqslant k) & 0{,}797 & 0{,}649 & 0{,}471
\end{array}
$$

Aucun seuil entier ne donne exactement 65 %. Avec le seuil 12, environ 64,9 % des étudiants sont récompensés, soit 65 % en arrondissant à l'unité. Le seuil 11 en récompenserait près de 80 %, le seuil 13 environ 47 %.

**La directrice doit attribuer les récompenses à partir de la note 12.**

### Q5

#### Solution

Chaque $N_i$ suit la loi binomiale $\mathcal{B}(20\,;0{,}615)$, donc :

$$
\begin{aligned}
E(N_i) &= 20\times 0{,}615\\
&= 12{,}3
\end{aligned}
$$

$$
\begin{aligned}
V(N_i) &= 20\times 0{,}615\times(1-0{,}615)\\
&= 4{,}7355
\end{aligned}
$$

Par linéarité de l'espérance :

$$
\begin{aligned}
E(S) &= E(N_1)+E(N_2)+\dots+E(N_{10})\\
&= 10\times 12{,}3
\end{aligned}
$$

$$
\boxed{E(S)=123}
$$

Les variables $N_1,\dots,N_{10}$ étant indépendantes, la variance de leur somme est la somme de leurs variances :

$$
\begin{aligned}
V(S) &= V(N_1)+V(N_2)+\dots+V(N_{10})\\
&= 10\times 4{,}7355
\end{aligned}
$$

$$
\boxed{V(S)=47{,}355}
$$

### Q6.a

#### Solution

La variable $M$ est la somme des notes des dix étudiants, divisée par 10 :

$$
M=\frac{N_1+N_2+\dots+N_{10}}{10}
$$

**$M$ modélise la moyenne des notes obtenues à l'examen par les dix étudiants interrogés.**

### Q6.b

#### Solution

Pour une variable aléatoire $X$ et un réel $a$, on a $E(aX)=aE(X)$ et $V(aX)=a^2V(X)$. Avec $a=\dfrac{1}{10}$ :

$$
\begin{aligned}
E(M) &= \frac{E(S)}{10}\\
&= \frac{123}{10}\\
&= 12{,}3
\end{aligned}
$$

$$
\begin{aligned}
V(M) &= \frac{V(S)}{10^2}\\
&= \frac{47{,}355}{100}\\
&= 0{,}47355
\end{aligned}
$$

On a bien $E(M)=12{,}3$ et $V(M)=0{,}47355$.

### Q6.c

#### Solution

Inégalité de Bienaymé-Tchebychev : pour toute variable aléatoire $X$ admettant une espérance et une variance, et pour tout réel $\delta>0$,

$$
P\big(\lvert X-E(X)\rvert\geqslant\delta\big)\leqslant\frac{V(X)}{\delta^2}
$$

Les nombres $10{,}3$ et $14{,}3$ sont à égale distance $2$ de $E(M)=12{,}3$.

Pour tout réel $m$, l'encadrement strict $10{,}3<m<14{,}3$ équivaut à $\lvert m-12{,}3\rvert<2$.

L'événement « $10{,}3<M<14{,}3$ » est donc l'événement contraire de « $\lvert M-12{,}3\rvert\geqslant 2$ ». En appliquant l'inégalité à $M$ avec $\delta=2$ :

$$
P\big(\lvert M-12{,}3\rvert\geqslant 2\big)\leqslant\frac{0{,}47355}{2^2}
$$

Or $\dfrac{0{,}47355}{4}=0{,}1183875$. Par passage à l'événement contraire :

$$
\begin{aligned}
P(10{,}3<M<14{,}3) &= 1-P\big(\lvert M-12{,}3\rvert\geqslant 2\big)\\
&\geqslant 1-0{,}1183875\\
&= 0{,}8816125
\end{aligned}
$$

**La probabilité que la moyenne des notes de dix étudiants soit strictement comprise entre 10,3 et 14,3 est supérieure ou égale à 0,88, donc à 0,8 : l'affirmation est justifiée.**

## Exercice 2 — Partie A : étude d'un modèle discret

### Q1

#### Solution

La piscine contient $50\ \text{m}^3$ d'eau, soit $50\,000$ L. On ajoute $15$ g de chlore, soit $15\,000$ mg, qui se répartissent uniformément. Le taux augmente donc de :

$$
\frac{15\,000\ \text{mg}}{50\,000\ \text{L}}=0{,}3\ \text{mg}\cdot\text{L}^{-1}
$$

**L'ajout quotidien de 15 g de chlore fait augmenter le taux de $0{,}3\ \text{mg}\cdot\text{L}^{-1}$.**

### Q2.a

#### Solution

Pour tout entier naturel $n$, on note $\mathcal{P}(n)$ la propriété : « $v_n\leqslant v_{n+1}\leqslant 4$ ».

**Initialisation.** On a $v_0=0{,}7$ et $v_1=0{,}92\times 0{,}7+0{,}3$, soit $v_1=0{,}944$. Comme $0{,}7\leqslant 0{,}944\leqslant 4$, la propriété $\mathcal{P}(0)$ est vraie.

**Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ soit vraie : $v_n\leqslant v_{n+1}\leqslant 4$. Multiplier par le réel positif $0{,}92$ puis ajouter $0{,}3$ conserve l'ordre. De $v_n\leqslant v_{n+1}$, on déduit :

$$
0{,}92v_n+0{,}3\leqslant 0{,}92v_{n+1}+0{,}3
$$

c'est-à-dire $v_{n+1}\leqslant v_{n+2}$. De même, de $v_{n+1}\leqslant 4$, on déduit :

$$
0{,}92v_{n+1}+0{,}3\leqslant 0{,}92\times 4+0{,}3
$$

c'est-à-dire $v_{n+2}\leqslant 3{,}98$, donc $v_{n+2}\leqslant 4$. Ainsi $v_{n+1}\leqslant v_{n+2}\leqslant 4$ : la propriété $\mathcal{P}(n+1)$ est vraie.

**Conclusion.** La propriété est vraie au rang $0$ et elle est héréditaire. **Par récurrence, pour tout entier naturel $n$, $v_n\leqslant v_{n+1}\leqslant 4$.**

### Q2.b

#### Solution

D'après la question 2.a, pour tout entier naturel $n$, $v_n\leqslant v_{n+1}$ : la suite $(v_n)$ est croissante. Elle est de plus majorée par $4$. D'après le théorème de convergence monotone, **la suite $(v_n)$ converge** vers un réel $\ell$.

La fonction $g:x\mapsto 0{,}92x+0{,}3$ est continue sur $\mathbb{R}$ et $v_{n+1}=g(v_n)$ pour tout $n$. En passant à la limite dans cette relation, on obtient $\ell=g(\ell)$ :

$$
\ell=0{,}92\ell+0{,}3
$$

Donc $0{,}08\ell=0{,}3$, puis $\ell=\dfrac{0{,}3}{0{,}08}$ :

$$
\boxed{\lim_{n\to+\infty}v_n=3{,}75}
$$

### Q3

#### Solution

La suite $(v_n)$ converge vers $3{,}75$, valeur extérieure à l'intervalle préconisé $[1\,;3]$.

L'intervalle ouvert $]3\,;4[$ contient $3{,}75$. Par définition de la limite, il contient tous les termes de la suite à partir d'un certain rang : à partir de ce rang, $v_n>3$.

**À long terme, le taux de chlore dépasse $3\ \text{mg}\cdot\text{L}^{-1}$ : il n'est pas conforme à la préconisation des piscinistes.**

### Q4

#### Solution

```python
def alerte_chlore(s):
    n = 0
    v = 0.7
    while v <= s:
        n = n + 1
        v = 0.92*v + 0.3
    return n
```

En calcul exact, la boucle se poursuit tant que $v_n\leqslant s$. À chaque passage, on augmente le rang de 1 et on calcule le terme suivant. Elle s'arrête au premier rang $n$ tel que $v_n>s$, que la fonction renvoie.

Ce rang existe lorsque $s<3{,}75$, limite de la suite. Si $s\geqslant 3{,}75$, la boucle ne s'arrête pas : la suite croissante $(v_n)$ reste inférieure ou égale à sa limite.

En Python, les arrondis peuvent modifier le résultat du test si le seuil est très proche d'un terme.

### Q5

#### Solution

L'instruction `alerte_chlore(3)` renvoie le plus petit entier $n$ tel que $v_n>3$ ; il existe car $3<3{,}75$. Le tableau de valeurs de la calculatrice donne :

$$
v_{16}\approx 2{,}947
$$

$$
v_{17}\approx 3{,}011
$$

La suite étant croissante, $v_n\leqslant v_{16}<3$ pour tout $n\leqslant 16$, et $v_{17}>3$.

**L'instruction `alerte_chlore(3)` renvoie $17$.**

Interprétation : 17 jours après le mercredi 19 juin, c'est-à-dire le samedi 6 juillet, le taux de chlore dépasse pour la première fois $3\ \text{mg}\cdot\text{L}^{-1}$, borne haute de la préconisation. La suite étant croissante, il reste ensuite au-dessus : le protocole d'ajout quotidien de 15 g conduit à un excès de chlore à partir de cette date.

## Exercice 2 — Partie B : étude d'un modèle continu

### Q1

#### Solution

L'équation $(E)$ est du type $y'=ay+b$, avec $a=-0{,}08$ non nul. Ici $b=\dfrac{q}{50}$.

*Solution particulière constante.* Une fonction constante égale à $k$ a une dérivée nulle. Elle est solution de $(E)$ si et seulement si $0=-0{,}08k+\dfrac{q}{50}$, c'est-à-dire :

$$
\begin{aligned}
k &= \frac{q}{50\times 0{,}08}\\
&= \frac{q}{4}
\end{aligned}
$$

*Solutions de $(E)$.* Les solutions de l'équation homogène $y'=-0{,}08y$ sont les fonctions $x\mapsto C\mathrm{e}^{-0{,}08x}$, avec $C$ réel. Les solutions de $(E)$ s'obtiennent en leur ajoutant la solution particulière constante.

La fonction $f$ étant solution de $(E)$, il existe un réel $C$ tel que, pour tout $x$ positif :

$$
\boxed{f(x)=C\mathrm{e}^{-0{,}08x}+\frac{q}{4}}
$$

### Q2.a

#### Solution

Comme $-0{,}08<0$, on a $\lim_{x\to+\infty}(-0{,}08x)=-\infty$. Puisque $\lim_{X\to-\infty}\mathrm{e}^{X}=0$, par composition :

$$
\lim_{x\to+\infty}\mathrm{e}^{-0{,}08x}=0
$$

Par produit par la constante $C$, puis par somme :

$$
\boxed{\lim_{x\to+\infty}f(x)=\frac{q}{4}}
$$

### Q2.b

#### Solution

Le mercredi 19 juin correspond à $x=0$. Comme $\mathrm{e}^0=1$, la condition $f(0)=0{,}7$ s'écrit :

$$
C+\frac{q}{4}=0{,}7
$$

Le taux se stabilise à long terme autour de $2\ \text{mg}\cdot\text{L}^{-1}$ lorsque la limite de $f$ en $+\infty$ vaut $2$. D'après la question 2.a, cette condition s'écrit :

$$
\frac{q}{4}=2
$$

On obtient $q=8$, puis $C=0{,}7-2$ :

$$
\boxed{C=-1{,}3}
$$

$$
\boxed{q=8}
$$

**Il faut ajouter 8 g de chlore par jour ; le taux est alors modélisé par $f(x)=2-1{,}3\,\mathrm{e}^{-0{,}08x}$.**

## Exercice 3 — Partie A : exploitation du graphique

### Q1

#### Solution

Sur le graphique, un carreau vaut $0{,}2$ en abscisse et $0{,}5$ en ordonnée. Le point $B$, d'abscisse $-1$, a pour ordonnée $-2$ :

$$
\boxed{f(-1)=-2}
$$

Le nombre $f'(-1)$ est le coefficient directeur de la tangente $T$ en $B$. Cette droite passe par $A(0\,;-1)$ et $B(-1\,;-2)$ :

$$
\begin{aligned}
f'(-1) &= \frac{y_A-y_B}{x_A-x_B}\\
&= \frac{-1-(-2)}{0-(-1)}
\end{aligned}
$$

$$
\boxed{f'(-1)=1}
$$

On lit d'ailleurs que $T$ coupe l'axe des abscisses au point d'abscisse $1$, ce qui confirme la pente $1$.

### Q2

#### Solution

Si une fonction est convexe sur un intervalle, sa courbe est située au-dessus de chacune de ses tangentes sur cet intervalle.

Or, sur le graphique, la courbe passe sous sa tangente $T$ à l'extrême gauche de la figure, pour des abscisses comprises entre $-2$ et environ $-1{,}7$.

**La courbe $\mathcal{C}_f$ n'est donc pas convexe sur $]-2\,;+\infty[$.** Elle paraît concave près de $-2$, puis convexe, ce que confirme la partie B (question 6).

### Q3

#### Solution

Sur le graphique, la courbe $\mathcal{C}_f$ ne coupe l'axe des abscisses qu'en un seul point, entre les graduations $0$ et $0{,}2$.

On conjecture que l'équation $f(x)=0$ admet **une unique solution**, dont une valeur arrondie à $10^{-1}$ près est :

$$
\boxed{x\approx 0{,}1}
$$

## Exercice 3 — Partie B : étude de la fonction $f$

### Q1

#### Solution

On a $\lim_{x\to-2}\left(x^2+2x-1\right)=-1$, car $(-2)^2+2\times(-2)-1=-1$.

Lorsque $x$ tend vers $-2$ en restant dans l'intervalle, la quantité $x+2$ tend vers zéro par valeurs positives. Comme $\lim_{X\to 0^+}\ln X=-\infty$, par composition :

$$
\lim_{x\to-2^+}\ln(x+2)=-\infty
$$

Par somme :

$$
\boxed{\lim_{x\to-2^+}f(x)=-\infty}
$$

**Interprétation graphique : la droite d'équation $x=-2$ est asymptote verticale à la courbe $\mathcal{C}_f$.**

### Q2

#### Solution

La fonction $u:x\mapsto x+2$ est dérivable et strictement positive sur $]-2\,;+\infty[$. Donc $\ln(u)$ y est dérivable, de dérivée $\dfrac{u'}{u}$. Par somme, $f$ est dérivable sur cet intervalle et, pour tout $x>-2$ :

$$
f'(x)=2x+2+\frac{1}{x+2}
$$

En réduisant au même dénominateur :

$$
\begin{aligned}
f'(x) &= \frac{(2x+2)(x+2)+1}{x+2}\\
&= \frac{2x^2+4x+2x+4+1}{x+2}\\
&= \frac{2x^2+6x+5}{x+2}
\end{aligned}
$$

**Pour tout $x>-2$, $f'(x)=\dfrac{2x^2+6x+5}{x+2}$.**

### Q3

#### Solution

Pour $x>-2$, on a $x+2>0$ : $f'(x)$ est du signe du trinôme $2x^2+6x+5$, de discriminant :

$$
\begin{aligned}
\Delta &= 6^2-4\times 2\times 5\\
&= -4
\end{aligned}
$$

Comme $\Delta<0$, le trinôme ne s'annule pas et garde le signe de son coefficient dominant $2$, strictement positif. Ainsi $f'(x)>0$ pour tout $x>-2$.

**La fonction $f$ est strictement croissante sur $]-2\,;+\infty[$.**

Avec la limite obtenue à la question 1 et la limite admise en $+\infty$, le tableau de variations complet est :

$$
\begin{array}{c|ccc}
x & -2 & & +\infty\\
\hline
\text{signe de }f'(x) & \Vert & + & \\
\hline
\text{variations de }f & -\infty & \nearrow & +\infty
\end{array}
$$

### Q4

#### Solution

Sur l'intervalle $]-2\,;+\infty[$, la fonction $f$ est :

- continue, car dérivable ;
- strictement croissante (question 3) ;
- de limite $-\infty$ en $-2$ et de limite $+\infty$ en $+\infty$.

Le réel $0$ est compris entre ces deux limites. D'après le corollaire du théorème des valeurs intermédiaires, appliqué à une fonction continue et strictement monotone, **l'équation $f(x)=0$ admet une unique solution $\alpha$ dans $]-2\,;+\infty[$.**

Valeurs obtenues à la calculatrice :

$$
\begin{array}{c|ccc}
x & 0{,}11 & 0{,}115 & 0{,}12\\
\hline
f(x) & \approx -0{,}021 & \approx -0{,}008 & \approx 0{,}006
\end{array}
$$

On a $f(0{,}115)<0<f(0{,}12)$, soit $f(0{,}115)<f(\alpha)<f(0{,}12)$. Comme $f$ est strictement croissante, on en déduit $0{,}115<\alpha<0{,}12$, donc :

$$
\boxed{\alpha\approx 0{,}12}
$$

### Q5

#### Solution

La fonction $f$ est strictement croissante sur $]-2\,;+\infty[$ et $f(\alpha)=0$.

- Si $-2<x<\alpha$, alors $f(x)<f(\alpha)$, c'est-à-dire $f(x)<0$.
- Si $x>\alpha$, alors $f(x)>f(\alpha)$, c'est-à-dire $f(x)>0$.

$$
\begin{array}{c|ccccc}
x & -2 & & \alpha & & +\infty\\
\hline
\text{signe de }f(x) & \Vert & - & 0 & + &
\end{array}
$$

**La fonction $f$ est strictement négative sur $]-2\,;\alpha[$, s'annule en $\alpha$ et est strictement positive sur $]\alpha\,;+\infty[$.**

### Q6

#### Solution

Pour tout $x>-2$, $f'(x)=2x+2+\dfrac{1}{x+2}$ (question 2). La fonction $f'$ est dérivable sur cet intervalle. Comme la dérivée de $\dfrac{1}{u}$ est $-\dfrac{u'}{u^2}$, on obtient :

$$
f''(x)=2-\frac{1}{(x+2)^2}
$$

En réduisant au même dénominateur :

$$
\begin{aligned}
f''(x) &= \frac{2(x+2)^2-1}{(x+2)^2}\\
&= \frac{2x^2+8x+7}{(x+2)^2}
\end{aligned}
$$

Le dénominateur est strictement positif : $f''(x)$ est du signe du trinôme $2x^2+8x+7$, de discriminant :

$$
\begin{aligned}
\Delta &= 8^2-4\times 2\times 7\\
&= 8
\end{aligned}
$$

Ses deux racines sont :

$$
\begin{aligned}
x_1 &= \frac{-8-\sqrt{8}}{4}\\
&= -2-\frac{\sqrt{2}}{2}
\end{aligned}
$$

$$
\begin{aligned}
x_2 &= \frac{-8+\sqrt{8}}{4}\\
&= -2+\frac{\sqrt{2}}{2}
\end{aligned}
$$

On a $x_1\approx -2{,}71$, extérieur à l'intervalle, et $x_2\approx -1{,}29$, qui lui appartient. Le trinôme, de coefficient dominant positif, est négatif entre ses racines et positif à l'extérieur. Comme $x_1<-2<x_2$ :

- $f''(x)<0$ pour $-2<x<x_2$ : $f$ est concave sur $]-2\,;x_2]$ ;
- $f''(x)>0$ pour $x>x_2$ : $f$ est convexe sur $[x_2\,;+\infty[$.

La dérivée seconde s'annule en changeant de signe en $x_2$, et seulement en ce point de l'intervalle. **La courbe $\mathcal{C}_f$ admet donc un unique point d'inflexion**, d'abscisse :

$$
\boxed{x_2=-2+\frac{\sqrt{2}}{2}}
$$

soit environ $-1{,}29$.

## Exercice 3 — Partie C : une distance minimale

### Q1

#### Solution

Dans le repère orthonormé $(O\,;I,J)$, on a $J(0\,;1)$ et $M\big(x\,;\ln(x+2)\big)$. La formule de la distance donne :

$$
\begin{aligned}
JM^2 &= (x_M-x_J)^2+(y_M-y_J)^2\\
&= (x-0)^2+\big(\ln(x+2)-1\big)^2
\end{aligned}
$$

Ainsi, pour tout $x>-2$ :

$$
\boxed{h(x)=x^2+\big[\ln(x+2)-1\big]^2}
$$

### Q2.a

#### Solution

Pour tout $x>-2$, le dénominateur $x+2$ est strictement positif. Donc $h'(x)$ est du signe de $f(x)$, étudié à la question 5 de la partie B :

$$
\begin{array}{c|ccccc}
x & -2 & & \alpha & & +\infty\\
\hline
\text{signe de }h'(x) & \Vert & - & 0 & + & \\
\hline
\text{variations de }h & & \searrow & h(\alpha) & \nearrow &
\end{array}
$$

**La fonction $h$ est strictement décroissante sur $]-2\,;\alpha]$ et strictement croissante sur $[\alpha\,;+\infty[$.**

### Q2.b

#### Solution

D'après le tableau, la fonction $h$ admet sur $]-2\,;+\infty[$ un minimum atteint uniquement en $\alpha$. Pour tout $x\neq\alpha$, on a $h(x)>h(\alpha)$.

Une distance étant positive, $JM=\sqrt{h(x)}$. La fonction racine carrée est strictement croissante sur $[0\,;+\infty[$ : la distance $JM$ est minimale exactement lorsque $h(x)$ est minimal.

**La distance $JM$ est minimale pour $x=\alpha$.**

### Q3.a

#### Solution

Par définition, $\alpha$ est solution de l'équation $f(x)=0$ :

$$
\alpha^2+2\alpha-1+\ln(\alpha+2)=0
$$

En isolant le logarithme :

$$
\boxed{\ln(\alpha+2)=1-2\alpha-\alpha^2}
$$

### Q3.b

#### Solution

*Tangente à $\mathcal{C}_g$ en $M_\alpha$.* La fonction $g$ est dérivable sur $]-2\,;+\infty[$, avec $g'(x)=\dfrac{1}{x+2}$. Le coefficient directeur de la tangente en $M_\alpha$ est :

$$
\begin{aligned}
m_1 &= g'(\alpha)\\
&= \frac{1}{\alpha+2}
\end{aligned}
$$

*Droite $(JM_\alpha)$.* D'après la question 4 de la partie B, $0{,}115<\alpha<0{,}12$, donc $\alpha\neq 0$. Les points $J(0\,;1)$ et $M_\alpha\big(\alpha\,;\ln(\alpha+2)\big)$ n'ont donc pas la même abscisse : la droite qui les joint n'est pas parallèle à l'axe des ordonnées. Son coefficient directeur est, d'après la question 3.a :

$$
\begin{aligned}
m_2 &= \frac{\ln(\alpha+2)-1}{\alpha-0}\\
&= \frac{1-2\alpha-\alpha^2-1}{\alpha}\\
&= \frac{-\alpha(\alpha+2)}{\alpha}\\
&= -(\alpha+2)
\end{aligned}
$$

*Produit des coefficients directeurs.* Comme $\alpha+2\neq 0$ :

$$
\begin{aligned}
m_1\times m_2 &= \frac{1}{\alpha+2}\times\big(-(\alpha+2)\big)\\
&= -1
\end{aligned}
$$

Dans un repère orthonormé, deux droites dont le produit des coefficients directeurs vaut $-1$ sont perpendiculaires.

**La tangente à $\mathcal{C}_g$ au point $M_\alpha$ et la droite $(JM_\alpha)$ sont perpendiculaires.**

## Exercice 4

### Q1

#### Solution

**Affirmation 1 : vraie.**

On a $\overrightarrow{AC}\begin{pmatrix}2\\4\\1\end{pmatrix}$ et $\overrightarrow{AD}\begin{pmatrix}-2\\0\\4\end{pmatrix}$.

Ces vecteurs ne sont pas colinéaires : la deuxième coordonnée de $\overrightarrow{AD}$ est nulle mais pas celle de $\overrightarrow{AC}$, alors que $\overrightarrow{AD}$ n'est pas le vecteur nul. Les points $A$, $C$ et $D$ ne sont donc pas alignés : ils définissent un plan.

On vérifie que leurs coordonnées satisfont l'équation proposée. Pour $A(2\,;0\,;0)$ :

$$
8\times 2-5\times 0+4\times 0-16=0
$$

Pour $C(4\,;4\,;1)$ :

$$
8\times 4-5\times 4+4\times 1-16=0
$$

Pour $D(0\,;0\,;4)$ :

$$
8\times 0-5\times 0+4\times 4-16=0
$$

L'équation $8x-5y+4z-16=0$ est celle d'un plan, puisque le vecteur $\begin{pmatrix}8\\-5\\4\end{pmatrix}$ n'est pas nul. Ce plan contient les trois points non alignés $A$, $C$ et $D$ : c'est le plan $(ACD)$, seul plan passant par ces trois points.

### Q2

#### Solution

**Affirmation 2 : fausse.**

D'après l'affirmation 1, le plan $(ACD)$ est le plan $\mathcal{P}$. Les quatre points sont coplanaires si et seulement si $B$ appartient à ce plan. Pour $B(0\,;4\,;3)$ :

$$
8\times 0-5\times 4+4\times 3-16=-24
$$

Comme $-24\neq 0$, le point $B$ n'appartient pas au plan $\mathcal{P}$.

**Les points $A$, $B$, $C$ et $D$ ne sont pas coplanaires.**

### Q3

#### Solution

**Affirmation 3 : vraie.**

La droite $(AC)$ passe par $A(2\,;0\,;0)$ et a pour vecteur directeur $\overrightarrow{AC}\begin{pmatrix}2\\4\\1\end{pmatrix}$. Une représentation paramétrique, avec $t$ réel, est :

$$
\begin{cases}
x=2+2t\\
y=4t\\
z=t
\end{cases}
$$

La droite $(BH)$ passe par $B(0\,;4\,;3)$ et a pour vecteur directeur $\overrightarrow{BH}\begin{pmatrix}-1\\-3\\-1\end{pmatrix}$. Une représentation paramétrique, avec $s$ réel, est :

$$
\begin{cases}
x=-s\\
y=4-3s\\
z=3-s
\end{cases}
$$

Les vecteurs directeurs ne sont pas colinéaires : le rapport des premières coordonnées vaut $-2$, celui des troisièmes vaut $-1$. Les droites ne sont donc pas parallèles ; elles sont sécantes si et seulement si le système suivant admet une solution :

$$
\begin{cases}
2+2t=-s\\
4t=4-3s\\
t=3-s
\end{cases}
$$

La troisième équation donne $t=3-s$. En reportant dans la première :

$$
2+2(3-s)=-s
$$

d'où $8-2s=-s$, soit $s=8$, puis $t=-5$. La deuxième équation est vérifiée :

$$
4\times(-5)=4-3\times 8
$$

car les deux membres valent $-20$. Le système admet donc la solution $t=-5$ et $s=8$. Avec $t=-5$ dans la représentation de $(AC)$, on obtient le point commun de coordonnées $(-8\,;-20\,;-5)$.

**Les droites $(AC)$ et $(BH)$, non parallèles et ayant un point commun, sont sécantes.**

### Q4

#### Solution

**Affirmation 4 : vraie.**

Le plan $(ABC)$ a pour équation $x-y+2z-2=0$ ; le vecteur $\vec{n}\begin{pmatrix}1\\-1\\2\end{pmatrix}$ lui est normal.

*Le point $H$ appartient au plan $(ABC)$.* Pour $H(-1\,;1\,;2)$ :

$$
-1-1+2\times 2-2=0
$$

*La droite $(DH)$ est orthogonale au plan $(ABC)$.* On a $\overrightarrow{DH}\begin{pmatrix}-1\\1\\-2\end{pmatrix}$, donc :

$$
\overrightarrow{DH}=-\vec{n}
$$

Le vecteur $\overrightarrow{DH}$ est colinéaire au vecteur normal $\vec{n}$ : la droite $(DH)$ est orthogonale au plan $(ABC)$.

Le point $H$ appartient au plan $(ABC)$ et la droite $(DH)$ est orthogonale à ce plan. **Le point $H$ est donc le projeté orthogonal de $D$ sur le plan $(ABC)$.**

## Bilan

- **Exercice 1, Q1** — $P(Q)=0{,}917$ et $P_{\overline{R}}(\overline{Q})=0{,}65$
- **Exercice 1, Q2** — arbre complété, $x=0{,}9$
- **Exercice 1, Q3** — $P_Q(R)\approx 0{,}962$
- **Exercice 1, Q4** — récompenses à partir de la note 12, car $P(N\geqslant 12)\approx 0{,}649$
- **Exercice 1, Q5** — $E(S)=123$ et $V(S)=47{,}355$
- **Exercice 1, Q6** — $M$ est la moyenne des dix notes, $P(10{,}3<M<14{,}3)\geqslant 0{,}88$
- **Exercice 2, partie A** — hausse de $0{,}3\ \text{mg}\cdot\text{L}^{-1}$, $(v_n)$ croissante, majorée, de limite $3{,}75$
- **Exercice 2, partie A** — taux non conforme à long terme, `alerte_chlore(3)` renvoie 17, soit le samedi 6 juillet
- **Exercice 2, partie B** — limite $\dfrac{q}{4}$, $C=-1{,}3$ et $q=8$
- **Exercice 3, partie A** — $f(-1)=-2$ et $f'(-1)=1$, courbe non convexe, une solution, environ $0{,}1$
- **Exercice 3, partie B** — asymptote $x=-2$, $f$ strictement croissante, $\alpha\approx 0{,}12$
- **Exercice 3, partie B** — unique point d'inflexion, d'abscisse $-2+\dfrac{\sqrt{2}}{2}$
- **Exercice 3, partie C** — $JM$ minimale pour $x=\alpha$, tangente et droite $(JM_\alpha)$ perpendiculaires
- **Exercice 4** — affirmations 1, 3 et 4 vraies, affirmation 2 fausse

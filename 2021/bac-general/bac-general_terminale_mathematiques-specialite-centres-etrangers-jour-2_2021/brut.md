# Bac général Terminale — Mathématiques (spécialité) — Centres étrangers, jour 2 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/d68b42de054f68e73b05619241964b929fdea0e9#diff-1244d82915dc670a2f2f047c783a306e3d862f9a9677eaf0b5d4da42222c9704) |

## Présentation du sujet

L’épreuve dure quatre heures. Les exercices 1, 2 et 3 sont communs à tous les candidats. Le candidat indique sur sa copie lequel des exercices A et B il a choisi. Chaque exercice vaut cinq points. Les deux options sont corrigées ci-dessous.

Le QCM mobilise la dérivation, les limites, la loi binomiale et le dénombrement. L’exercice 2 compare deux modèles d’évolution du nombre de panneaux solaires. L’exercice 3 étudie un quadrilatère construit dans un cube. L’option A combine probabilités et logarithme, et l’option B porte sur une équation différentielle et des variations.

## Exercice 1 — Commun à tous les candidats

Le sujet demande de recopier la réponse exacte à chaque question.

### Q1

#### Solution

**Réponse a.** $y=7(x-1)$.

### Q2

#### Solution

**Réponse b.** $\displaystyle\lim_{n\to+\infty}v_n=3$.

### Q3

#### Solution

**Réponse c.** $0{,}1115$.

### Q4

#### Solution

**Réponse b.** $\displaystyle\lim_{x\to+\infty}f(x)=+\infty$.

### Q5

#### Solution

**Réponse b.** Environ huit heures.

## Exercice 2 — Partie A — Modélisation à l’aide d’une suite

### Q1.a

#### Solution

Le 1er janvier 2020, la centrale compte $u_0=10\,560$ panneaux. Chaque année, elle conserve $98\,\%$ des panneaux présents et en installe $250$. Ainsi, le nombre de panneaux au 1er janvier suivant est donné par

$$\boxed{u_{n+1}=0{,}98u_n+250}$$

### Q1.b

#### Solution

On calcule les termes successifs à la calculatrice jusqu’au premier dépassement du seuil. On obtient

$$u_{67}\approx11\,998{,}87$$

$$u_{68}\approx12\,008{,}89$$

Le seuil est franchi pour la première fois **au bout de 68 ans, le 1er janvier 2088**.

### Q1.c

#### Solution

```python
u = 10560
n = 0
while u <= 12000:
    u = 0.98 * u + 250
    n = n + 1
```

À chaque test de la boucle, `u` contient $u_n$. Elle s’arrête au premier rang où $u_n>12\,000$. La valeur stockée dans `n` est **68**.

### Q2

#### Solution

Au rang initial, $u_0=10\,560$, donc $u_0\leqslant12\,500$.

Supposons $u_n\leqslant12\,500$ à un rang $n$. Comme $0{,}98$ est positif,

$$u_{n+1}\leqslant 0{,}98\times12\,500+250$$

Or $0{,}98\times12\,500+250=12\,500$. L’inégalité est donc vraie au rang $n+1$. Par récurrence, **$u_n\leqslant12\,500$ pour tout entier naturel $n$**.

### Q3

#### Solution

Pour tout entier naturel $n$,

$$u_{n+1}-u_n=0{,}02(12\,500-u_n)$$

D’après la question précédente, cette différence est positive ou nulle. **La suite $(u_n)$ est croissante.**

### Q4

#### Solution

La suite $(u_n)$ est croissante et majorée par $12\,500$. D’après le théorème de convergence des suites monotones, **elle converge**.

### Q5.a

#### Solution

Pour tout entier naturel $n$,

$$v_{n+1}=0{,}98u_n+250-12\,500$$

Comme $250-12\,500=-0{,}98\times12\,500$, on a

$$\boxed{v_{n+1}=0{,}98v_n}$$

La suite $(v_n)$ est géométrique de raison $0{,}98$. Son premier terme est $v_0=10\,560-12\,500$, soit

$$\boxed{v_0=-1\,940}$$

### Q5.b

#### Solution

La formule du terme général d’une suite géométrique donne, pour tout entier naturel $n$,

$$\boxed{v_n=-1\,940\times0{,}98^n}$$

### Q5.c

#### Solution

Comme $u_n=v_n+12\,500$, on obtient

$$\boxed{u_n=12\,500-1\,940\times0{,}98^n}$$

### Q5.d

#### Solution

La raison $0{,}98$ est strictement comprise entre $0$ et $1$. La puissance $0{,}98^n$ tend donc vers zéro et

$$\boxed{\lim_{n\to+\infty}u_n=12\,500}$$

Selon le modèle, **à long terme le nombre de panneaux se rapproche de $12\,500$**.

## Exercice 2 — Partie B — Modélisation à l’aide d’une fonction

### Q1

#### Solution

Pour tout $x\geqslant0$,

$$f'(x)=10\mathrm{e}^{-0{,}02x+1{,}4}$$

L’exponentielle étant strictement positive, **$f$ est strictement croissante sur $[0\,;\,+\infty[$**.

### Q2

#### Solution

Lorsque $x$ tend vers $+\infty$, l’exposant $-0{,}02x+1{,}4$ tend vers $-\infty$. L’exponentielle correspondante tend donc vers zéro. On obtient

$$\boxed{\lim_{x\to+\infty}f(x)=12\,500}$$

### Q3

#### Solution

L’inégalité $f(x)>12\,000$ équivaut à

$$\mathrm{e}^{-0{,}02x+1{,}4}<1$$

Par stricte croissance de l’exponentielle, cela équivaut à

$$-0{,}02x+1{,}4<0$$

On obtient donc $x>70$. **Le seuil est atteint à 70 ans et dépassé dès que plus de 70 ans se sont écoulés.** Le premier rang entier qui donne un dépassement est **71**, soit le 1er janvier 2091.

## Exercice 3 — Partie A — Cas où $a=\frac{2}{3}$

### Q1

#### Solution

Le point $F$ est l’image de $B$ par la translation de vecteur $\overrightarrow{AE}$, donc **$F(1\,;\,0\,;\,1)$**. Le centre de la face $ADHE$ est le milieu de $[AH]$, donc **$I(0\,;\,\frac12\,;\,\frac12)$**. On passe de $C(1\,;\,1\,;\,0)$ à $J$ en ajoutant $\frac23\overrightarrow{CG}$, d’où **$J(1\,;\,1\,;\,\frac23)$**.

### Q2

#### Solution

La droite $(d)$ passe par $I$ et a pour vecteur directeur

$$\overrightarrow{FJ}=\begin{pmatrix}0\\1\\-\frac13\end{pmatrix}$$

Une représentation paramétrique de $(d)$, de paramètre $t\in\mathbb{R}$, est donc

$$
\begin{cases}
x=0\\
y=\dfrac12+t\\
z=\dfrac12-\dfrac{t}{3}
\end{cases}
$$

### Q3.a

#### Solution

Les points de $(AE)$ vérifient $x=0$ et $y=0$. Sur $(d)$, on obtient $y=0$ uniquement pour $t=-\frac12$. La cote correspondante vaut $\frac12+\frac16$, soit $\frac23$. L’unique intersection est donc **$K(0\,;\,0\,;\,\frac23)$**.

### Q3.b

#### Solution

Les points de $(DH)$ vérifient $x=0$ et $y=1$. Sur $(d)$, on obtient $y=1$ uniquement pour $t=\frac12$. La cote vaut alors $\frac12-\frac16$, soit $\frac13$. Ainsi **$L(0\,;\,1\,;\,\frac13)$**.

### Q4.a

#### Solution

Les vecteurs $\overrightarrow{FJ}$ et $\overrightarrow{KL}$ ont tous deux pour coordonnées $(0\,;\,1\,;\,-\frac13)$. Les vecteurs $\overrightarrow{FJ}$ et $\overrightarrow{FK}$ sont non colinéaires, puisque le premier est non nul avec une abscisse nulle et que le second a pour abscisse $-1$. L’égalité $\overrightarrow{FJ}=\overrightarrow{KL}$ établit que **$FJLK$ est un parallélogramme**.

### Q4.b

#### Solution

On prend l’arête du cube pour unité. Les vecteurs $\overrightarrow{FJ}$ et $\overrightarrow{FK}$, de coordonnées respectives $(0\,;\,1\,;\,-\frac13)$ et $(-1\,;\,0\,;\,-\frac13)$, ont le même carré de norme, $1+\frac19$. Le parallélogramme a donc deux côtés consécutifs de même longueur. **$FJLK$ est un losange.**

### Q4.c

#### Solution

Au sommet $F$, le produit scalaire des vecteurs des deux côtés vaut

$$\overrightarrow{FJ}\cdot\overrightarrow{FK}=\frac19$$

L’angle en $F$ est donc non droit. **$FJLK$ n’est pas un carré.**

## Exercice 3 — Partie B — Cas général

### Q1

#### Solution

On ajoute au point $C(1\,;\,1\,;\,0)$ le vecteur $a\overrightarrow{CG}$, qui a pour coordonnées $(0\,;\,0\,;\,a)$. Ainsi **$J(1\,;\,1\,;\,a)$**.

### Q2

#### Solution

On calcule

$$\overrightarrow{FJ}=\begin{pmatrix}0\\1\\a-1\end{pmatrix}$$

$$\overrightarrow{KL}=\begin{pmatrix}0\\1\\\frac a2-\left(1-\frac a2\right)\end{pmatrix}$$

La dernière coordonnée de $\overrightarrow{KL}$ vaut $a-1$. De plus, $\overrightarrow{FK}$ a pour abscisse $-1$ et ne peut donc être colinéaire à $\overrightarrow{FJ}$, qui est non nul et d’abscisse nulle. L’égalité $\overrightarrow{FJ}=\overrightarrow{KL}$ donne **un parallélogramme $FJLK$ pour tout $a\in[0\,;\,1]$**.

### Q3

#### Solution

Le parallélogramme est un losange exactement lorsque $FJ=FK$. Comme $\overrightarrow{FK}$ a pour coordonnées $(-1\,;\,0\,;\,-\frac a2)$, les carrés des longueurs sont

$$FJ^2=1+(1-a)^2$$

$$FK^2=1+\frac{a^2}{4}$$

Sur $[0\,;\,1]$, les nombres $1-a$ et $\frac a2$ sont positifs ou nuls. L’égalité des carrés équivaut donc à $1-a=\frac a2$, d’où **l’unique valeur $a=\frac23$**.

### Q4

#### Solution

Un carré est un losange. La seule valeur possible est $a=\frac23$ et la partie A montre qu’à cette valeur l’angle en $F$ est non droit. **Aucune valeur de $a$ ne donne un carré.**

## Exercice A — Fonction $\ln$ — Partie A

### Q1

#### Solution

On effectue toujours une analyse du mélange. Si le test est négatif, le processus s’arrête. S’il est positif, on fait en plus une analyse pour chacune des $n$ personnes. **Les deux valeurs possibles de $X_n$ sont $1$ et $n+1$.**

### Q2

#### Solution

Dans le modèle, le résultat du test du mélange est négatif exactement lorsque les $n$ personnes sont indemnes. Chacune l’est avec probabilité $0{,}95$ et les tirages assimilés à des tirages avec remise sont indépendants. Ainsi **$P(X_n=1)=0{,}95^n$**.

| $x_i$ | $1$ | $n+1$ |
| :--- | :---: | :---: |
| $P(X_n=x_i)$ | $0{,}95^n$ | $1-0{,}95^n$ |

### Q3

#### Solution

L’espérance est le nombre moyen d’analyses par échantillon si l’on répète l’expérience sur des échantillons de taille $n$. D’après la loi de $X_n$,

$$E(X_n)=0{,}95^n+(n+1)(1-0{,}95^n)$$

En développant, on obtient

$$\boxed{E(X_n)=n+1-n\times0{,}95^n}$$

## Exercice A — Fonction $\ln$ — Partie B

### Q1

#### Solution

Pour $x\geqslant20$,

$$f'(x)=\frac1x+\ln(0{,}95)$$

Pour établir le signe, posons $h(t)=t-1-\ln t$ pour $t>0$. Sur $]0\,;\,1[$, la dérivée $h'(t)=1-\frac1t$ est strictement négative. Comme $h(1)=0$, on a $h(0{,}95)>0$, d’où $\ln(0{,}95)<-0{,}05$.

Or $\frac1x\leqslant\frac1{20}$, et $\frac1{20}=0{,}05$. Ainsi $f'(x)<0$ et **$f$ est strictement décroissante sur $[20\,;\,+\infty[$**.

### Q2

#### Solution

On écrit

$$f(x)=x\left(\frac{\ln x}{x}+\ln(0{,}95)\right)$$

Le facteur entre parenthèses tend vers $\ln(0{,}95)$, qui est strictement négatif. L’autre facteur tend vers $+\infty$. Ainsi

$$\boxed{\lim_{x\to+\infty}f(x)=-\infty}$$

### Q3

#### Solution

La fonction $f$ est continue et strictement décroissante sur $[20\,;\,+\infty[$. On a $f(20)\approx1{,}970$, valeur positive, et $f$ tend vers $-\infty$. Elle prend donc une valeur négative en un point d’abscisse supérieure à $20$. Le théorème des valeurs intermédiaires appliqué entre ces deux points donne une solution $\alpha$, unique par stricte décroissance.

À la calculatrice,

$$f(87)\approx0{,}00339$$

$$f(87{,}1)\approx-0{,}000589$$

On en déduit l’encadrement d’amplitude $0{,}1$

$$\boxed{\alpha\in]87\,;\,87{,}1[}$$

### Q4

#### Solution

Puisque $f$ est strictement décroissante et s’annule en $\alpha$, son signe est donné par le tableau suivant.

| $x$ | $[20\,;\,\alpha[$ | $\alpha$ | $] \alpha\,;\,+\infty[$ |
| :--- | :---: | :---: | :---: |
| Signe de $f(x)$ | $+$ | $0$ | $-$ |

## Exercice A — Fonction $\ln$ — Partie C

### Q1

#### Solution

L’inégalité $E(X_n)<n$ équivaut à

$$n\times0{,}95^n>1$$

Comme le logarithme est strictement croissant, cela équivaut à

$$\ln n+n\ln(0{,}95)>0$$

Le membre de gauche est $f(n)$. D’après la partie B, l’inégalité est vraie pour $n<\alpha$ parmi les entiers $n\geqslant20$. Comme $\alpha\in]87\,;\,87{,}1[$, le dernier entier admissible est $87$. La première méthode **diminue le nombre moyen d’analyses pour des échantillons de 20 à 87 personnes**.

## Exercice B — Équation différentielle — Partie A — Détermination d’une fonction $f$ et résolution d’une équation différentielle

### Q1

#### Solution

Sur le graphique de la page 8, le point de tangence est $(0\,;\,3)$. Ainsi

$$\boxed{f(0)=3}$$

La tangente passe aussi par $(1\,;\,1)$. Son coefficient directeur vaut $\frac{1-3}{1-0}$, d’où

$$\boxed{f'(0)=-2}$$

### Q2

#### Solution

En remplaçant $x$ par $0$ dans l’expression de $f$,

$$f(0)=1+b$$

La lecture $f(0)=3$ donne **$b=2$**.

### Q3.a

#### Solution

La dérivée de $x\mapsto\mathrm{e}^{-x}$ est $x\mapsto-\mathrm{e}^{-x}$. En dérivant les trois termes, on obtient, pour tout réel $x$,

$$\boxed{f'(x)=\mathrm{e}^{x}+a-b\mathrm{e}^{-x}}$$

### Q3.b

#### Solution

En évaluant la dérivée en $0$, on a $f'(0)=1+a-b$. Avec $b=2$,

$$\boxed{f'(0)=a-1}$$

### Q3.c

#### Solution

Puisque $f'(0)=-2$, on a $a-1=-2$, soit **$a=-1$**. Ainsi

$$\boxed{f(x)=\mathrm{e}^{x}-x+2\mathrm{e}^{-x}}$$

### Q4.a

#### Solution

La fonction $g$ est dérivable sur $\mathbb R$ et

$$g'(x)=\mathrm{e}^x-1-2\mathrm{e}^{-x}$$

En additionnant $g'$ et $g$, on trouve

$$g'(x)+g(x)=2\mathrm{e}^x-x-1$$

**La fonction $g$ est donc solution de $(E)$.**

### Q4.b

#### Solution

L’équation homogène s’écrit $y'=-y$. Par la formule des solutions de $y'=ky$ appliquée à $k=-1$, les solutions sont exactement les fonctions de la forme

$$\boxed{y(x)=C\mathrm{e}^{-x}}$$

où $C$ est une constante réelle.

### Q4.c

#### Solution

Puisque $g$ vérifie $(E)$, une fonction dérivable $y$ vérifie $(E)$ si et seulement si $h=y-g$ vérifie $h'+h=0$. Ainsi $y$ est de la forme $g+\lambda\mathrm{e}^{-x}$, où $\lambda$ est une constante réelle. Comme $2+\lambda$ parcourt $\mathbb R$, les solutions sont exactement les fonctions

$$\boxed{y(x)=\mathrm{e}^{x}-x+C\mathrm{e}^{-x}}$$

où $C$ est une constante réelle.

## Exercice B — Équation différentielle — Partie B — Étude de $g$ sur $[1\,;\,+\infty[$

### Q1

#### Solution

Le développement du produit donne, pour tout réel $x$,

$$(\mathrm{e}^{x}-2)(\mathrm{e}^{x}+1)=\mathrm{e}^{2x}+\mathrm{e}^x-2\mathrm{e}^x-2$$

On obtient après réduction **$\mathrm{e}^{2x}-\mathrm{e}^x-2$**, comme demandé.

### Q2

#### Solution

On utilise l’expression de $g'$ obtenue à la partie A. En mettant $\mathrm{e}^{-x}$ en facteur, on a

$$g'(x)=\mathrm{e}^{-x}(\mathrm{e}^{2x}-\mathrm{e}^{x}-2)$$

D’après la question précédente,

$$\boxed{g'(x)=\mathrm{e}^{-x}(\mathrm{e}^{x}-2)(\mathrm{e}^{x}+1)}$$

### Q3

#### Solution

Sur $[1\,;\,+\infty[$, les facteurs $\mathrm{e}^{-x}$ et $\mathrm{e}^{x}+1$ sont strictement positifs. Le sujet donne aussi $\mathrm{e}^{x}-2>0$ sur cet intervalle. Ainsi $g'$ est strictement positive et **$g$ est strictement croissante sur $[1\,;\,+\infty[$**.

## Bilan

Les deux modèles de l’exercice 2 ont pour limite $12\,500$ panneaux. Le seuil de $12\,000$ panneaux est dépassé au bout de 68 ans dans le modèle discret et au-delà de 70 ans dans le modèle continu. Dans l’exercice 3, le parallélogramme est un losange pour $a=\frac23$ et aucun choix de $a$ ne donne un carré. L’option A établit un gain moyen jusqu’à 87 personnes. L’option B conduit à une famille de solutions obtenue en ajoutant une solution de l’équation homogène à une solution particulière.

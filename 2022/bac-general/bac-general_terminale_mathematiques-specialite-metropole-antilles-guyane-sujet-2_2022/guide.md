# Bac général Terminale — Mathématiques (spécialité) — Métropole Antilles-Guyane sujet 2 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/4528aaf722299bbba13d9fbf1cc75525fb118584#diff-794f2e1b35a8be272252dbc680fe60b517f70703c137f0a1ed639198365a5943) |

## Présentation du sujet

Cette épreuve du 12 mai 2022 dure quatre heures. Le candidat choisit trois des quatre exercices indépendants. Chaque exercice vaut 7 points et le total est ramené sur 20. La calculatrice est autorisée dans les conditions indiquées sur le sujet.

- **Exercice 1.** L’arbre pondéré décrit les résultats d’un test sur un coyote. La loi binomiale prend le relais lorsqu’on répète l’expérience.
- **Exercice 2.** Les trois premières questions exploitent le graphique d’une dérivée. Les trois dernières demandent de tirer des conclusions à partir d’encadrements de suites.
- **Exercice 3.** Le cube fournit un repère orthonormé. On y projette un point sur un plan, puis on utilise plusieurs bases d’un tétraèdre pour relier des longueurs, des aires et des volumes.
- **Exercice 4.** L’étude d’un polynôme et d’une fonction contenant une exponentielle sert à comparer deux modèles de trajectoire à des mesures réelles.

Consacrer une dizaine de minutes au choix des exercices et viser environ 70 minutes par exercice laisse une vingtaine de minutes pour relire la copie. Le QCM demande seulement le numéro et la lettre choisie sur la copie. Dans l’exercice 3, l’aire et le volume demandés à la question 7 peuvent être calculés à partir du cube même si le calcul du projeté a bloqué. Pour travailler avec le corrigé, chercher d’abord seul, puis essayer de poursuivre après lecture de l’indication.

## Exercice 1 — Partie A

**Rappel de cours.** Dans un arbre pondéré, on multiplie les poids le long d’un chemin et on additionne les probabilités des chemins disjoints qui réalisent l’événement cherché. Pour calculer $P(B\mid A)$, le groupe de référence est défini par $A$. Lorsque $P(A)$ est strictement positive,

$$
P(B\mid A)=\frac{P(A\cap B)}{P(A)}.
$$

### Q1

> [!INDICATION]
> Placer la proportion de coyotes malades au premier niveau. Au second niveau, lire chaque pourcentage dans le groupe indiqué par le nœud de départ.

#### Solution

Les poids manquants se déduisent des probabilités données par complément à $1$. L’arbre pondéré est le suivant.

- Coyote capturé
  - $M$ (poids $0{,}70$)
    - $T$ (poids $0{,}97$)
    - $\overline T$ (poids $0{,}03$)
  - $\overline M$ (poids $0{,}30$)
    - $T$ (poids $0{,}05$)
    - $\overline T$ (poids $0{,}95$)

### Q2

> [!INDICATION]
> Suivre le chemin qui réalise à la fois $M$ et $T$. Utiliser les deux poids successifs de ce chemin.

#### Solution

La probabilité du chemin qui passe par $M$ et aboutit à $T$ s’obtient en multipliant les deux poids.

$$
\begin{aligned}
P(M\cap T) &= P(M)P(T\mid M)\\
&=0{,}70\times0{,}97\\
&=\boxed{0{,}679}
\end{aligned}
$$

### Q3

> [!INDICATION]
> Un test positif peut se produire dans chacun des deux groupes de coyotes.

> [!INDICATION]
> Repérer les chemins qui aboutissent à $T$ et réunir leurs probabilités.

#### Solution

Les événements $M$ et $\overline M$ forment une partition. La formule des probabilités totales donne

$$
\begin{aligned}
P(T) &= P(M)P(T\mid M)+P(\overline M)P(T\mid\overline M)\\
&=0{,}679+0{,}30\times0{,}05\\
&=\boxed{0{,}694}
\end{aligned}
$$

### Q4

> [!INDICATION]
> Déterminer quel événement est déjà connu. Ce groupe donne le dénominateur de la probabilité conditionnelle.

#### Solution

La valeur prédictive positive est

$$
\begin{aligned}
P(M\mid T) &= \frac{P(M\cap T)}{P(T)}\\
&=\frac{0{,}679}{0{,}694}\\
&\approx\boxed{0{,}978}.
\end{aligned}
$$

> [!PIEGE]
> Dans $P(T\mid M)$, le groupe de départ est celui des coyotes malades. Dans la valeur prédictive positive, le groupe de départ réunit les coyotes testés positifs. Le dénominateur reflète ce changement de groupe.

### Q5.a

> [!INDICATION]
> Reprendre la construction précédente avec les coyotes testés négatifs comme groupe de référence. Quel est l’état de santé recherché dans ce groupe ?

#### Solution

La valeur prédictive négative est la probabilité que le coyote soit sain sachant que son test est négatif.

$$
\begin{aligned}
P(\overline M\mid\overline T) &= \frac{P(\overline M)P(\overline T\mid\overline M)}{1-P(T)}\\
&=\frac{0{,}30\times 0{,}95}{0{,}306}\\
&\approx\boxed{0{,}931}.
\end{aligned}
$$

### Q5.b

> [!INDICATION]
> Comparer les deux valeurs puis expliquer ce qu’elles représentent chacune parmi les coyotes ayant obtenu le résultat correspondant.

#### Solution

**La valeur prédictive positive est supérieure à la valeur prédictive négative.** Parmi les coyotes testés positifs, environ $97{,}8\,\%$ sont malades. Parmi les coyotes testés négatifs, environ $93{,}1\,\%$ sont sains.

## Exercice 1 — Partie B

**Rappel de cours.** Pour $n$ essais indépendants ayant tous une probabilité de succès $p$, le nombre $X$ de succès suit une loi binomiale. Pour un entier $k$ compris entre $0$ et $n$, on a

$$
P(X=k)=\binom{n}{k}p^k(1-p)^{n-k}.
$$

Le coefficient binomial compte les façons de placer les $k$ succès parmi les $n$ essais.

### Q1.a

> [!INDICATION]
> Isoler une capture et définir le succès. Identifier ce que l’assimilation à un tirage avec remise permet de dire des cinq essais.

#### Solution

Le tirage avec remise modélise cinq épreuves de Bernoulli indépendantes de même probabilité de succès $0{,}694$. Le succès correspond à un test positif. Comme $X$ compte les succès,

$$
\boxed{X\sim\mathcal B(5\,;0{,}694)}.
$$

### Q1.b

> [!INDICATION]
> Choisir la position de l’unique test positif. Compter les positions possibles et associer à chacune la probabilité du résultat complet des cinq tests.

#### Solution

La loi binomiale donne

$$
\begin{aligned}
P(X=1) &= \binom{5}{1}(0{,}694)(0{,}306)^4\\
&\approx\boxed{0{,}03}
\end{aligned}
$$

au centième.

### Q1.c

> [!INDICATION]
> Lister les valeurs entières de $X$ compatibles avec « au moins quatre », puis appliquer la loi à chacune.

#### Solution

Les cas $X=4$ et $X=5$ sont disjoints. Ainsi,

$$
\begin{aligned}
P(X\ge 4) &= P(X=4)+P(X=5)\\
&=5(0{,}694)^4(0{,}306)+(0{,}694)^5\\
&\approx 0{,}516.
\end{aligned}
$$

Cette probabilité dépasse $0{,}5$. **L’affirmation du vétérinaire est vraie.**

### Q2

> [!INDICATION]
> Passer par l’événement contraire d’« au moins un test positif » et exprimer sa probabilité pour un nombre quelconque de captures.

> [!INDICATION]
> Comparer des puissances successives de la probabilité d’un test négatif, ou isoler l’exposant avec le logarithme.

#### Solution

Dans le même modèle, pour $n$ captures, l’événement contraire d’« au moins un test positif » est « tous les tests sont négatifs ». Par indépendance, la probabilité d’obtenir au moins un test positif est $1-(0{,}306)^n$.

Comme $0{,}306$ est strictement compris entre zéro et un, ses puissances décroissent quand $n$ augmente. La probabilité cherchée augmente donc avec $n$.

Pour trois captures, elle vaut environ $0{,}97135$. Pour quatre captures, elle vaut environ $0{,}99123$. **Le seuil de $0{,}99$ est donc dépassé à partir de quatre captures.**

> [!METHODE]
> On peut aussi résoudre $0{,}306^n<0{,}01$ par le logarithme. On obtient $n\ln(0{,}306)<\ln(0{,}01)$. La division par $\ln(0{,}306)$ inverse le sens de l’inégalité, car ce nombre est négatif. Il faut prendre le plus petit entier strictement supérieur au quotient, qui vaut environ $3{,}889$.

## Exercice 2 — Fonctions numériques et suites

**Rappel de cours.** Sur un graphique de $f'$, le signe des ordonnées renseigne sur les variations de $f$. Le sens de variation de $f'$ renseigne sur la convexité de $f$. La pente d’une tangente à la courbe de $f'$ donne une valeur de $f''$. Les questions 4 à 6 utilisent des encadrements valables à tous les rangs indiqués.

### Q1

> [!INDICATION]
> Au voisinage du zéro de la courbe, regarder de quel côté de l’axe des abscisses elle passe avant, puis après.

#### Solution

**Réponse b.** La courbe de $f'$ traverse l’axe des abscisses du haut vers le bas en $-\frac12$. La fonction $f$ passe donc de la croissance à la décroissance et admet un maximum en $-\frac12$.

> [!PIEGE]
> Le sommet de la courbe fournie indique l’abscisse d’un maximum de $f'$. Pour trouver un maximum de $f$, il faut repérer le passage de $f'$ du signe positif au signe négatif.

### Q2

> [!INDICATION]
> Pour la convexité de $f$, suivre le sens de variation de la fonction représentée, de gauche à droite.

#### Solution

**Réponse a.** La courbe montre que $f'$ est croissante sur $\left]-\infty\,;-\frac32\right[$. La fonction $f$ est donc convexe sur cet intervalle.

Après le sommet, $f'$ décroît. La fonction $f$ devient donc concave. Le changement de convexité se produit à l’abscisse du sommet de la courbe de $f'$.

### Q3

> [!INDICATION]
> Identifier la fonction qui atteint le maximum donné dans l’énoncé, puis appliquer la condition sur sa dérivée en un extremum intérieur.

#### Solution

**Réponse c.** La fonction $f'$ est dérivable sur $\mathbb R$ et admet un maximum en $-\frac32$. Sa dérivée s’y annule, d’où

$$
f''\!\left(-\frac32\right)=0.
$$

### Q4

> [!INDICATION]
> Utiliser la définition de la croissance dès le rang zéro et reporter la minoration obtenue dans l’encadrement.

#### Solution

**Réponse b.** Si $(u_n)$ est croissante, alors pour tout $n$, on a $u_n\ge u_0$. Comme $v_n\ge u_n$, la suite $(v_n)$ est minorée par $u_0$.

> [!METHODE]
> Le théorème des gendarmes s’applique lorsque les deux suites qui encadrent ont la même limite. Ici, avec $u_n=1$ et $w_n=3$, on peut choisir la suite constante $v_n=2$, qui converge. On peut aussi choisir $v_n=2+(-1)^n$, qui diverge.

### Q5

> [!INDICATION]
> Chercher un même majorant pour tous les termes à partir du rang 1. Associer cette borne au sens de variation de la suite.

#### Solution

**Réponse b.** Pour $n\ge 1$, l’inégalité $u_n\le u_{n+1}$ rend la suite croissante à partir du rang $1$. Comme $u_n\le 1/n$ et $1/n\le 1$, la suite est majorée par $1$ à partir de ce rang. Le théorème de convergence des suites monotones s’applique.

> [!PIEGE]
> Comme $u_{n+1}\le 1/n$, la limite est inférieure ou égale à zéro. La suite constante de valeur $-1$ satisfait aussi l’hypothèse.

### Q6

> [!INDICATION]
> Écrire l’encadrement aux rangs $n$ et $n+1$. Repérer la borne commune aux deux intervalles.

#### Solution

**Réponse b.** Pour tout entier naturel $n$, on a $u_n<n+1$. Au rang suivant, l’hypothèse donne $n+1<u_{n+1}$. Ainsi $u_n<u_{n+1}$, ce qui prouve que la suite est strictement croissante.

La minoration $u_n>n$ montre aussi, par comparaison, que $(u_n)$ tend vers $+\infty$.

## Exercice 3 — Géométrie dans l’espace

**Rappel de cours.** Un vecteur normal à un plan est orthogonal à deux vecteurs non colinéaires de ce plan. On trouve le projeté orthogonal d’un point en intersectant le plan avec la droite normale passant par ce point. Dans la formule du volume d’un tétraèdre, la hauteur est la distance du sommet opposé au plan de la base choisie.

### Q1

> [!INDICATION]
> Suivre les déplacements parallèles aux trois arêtes issues de $A$. Pour $K$, partir des coordonnées des extrémités de $[BC]$.

#### Solution

Dans le repère du cube, les sommets cherchés sont **$E(0\,;0\,;1)$**, **$F(1\,;0\,;1)$** et **$G(1\,;1\,;1)$**.

Le point $K$ est le milieu de $[BC]$. Ses coordonnées sont les moyennes de celles de $B(1\,;0\,;0)$ et de $C(1\,;1\,;0)$. On obtient **$K(1\,;\frac12\,;0)$**.

### Q2

> [!INDICATION]
> Construire deux vecteurs du plan à partir d’un sommet commun.

> [!INDICATION]
> Calculer leurs produits scalaires avec le vecteur proposé et vérifier que les deux vecteurs choisis engendrent le plan.

#### Solution

Les deux vecteurs du plan sont

$$
\overrightarrow{EG}=\begin{pmatrix}1\\1\\0\end{pmatrix}
$$

et

$$
\overrightarrow{EK}=\begin{pmatrix}1\\\frac12\\-1\end{pmatrix}.
$$

Ils sont non colinéaires d’après leurs composantes verticales. Dans le repère orthonormé du cube, les produits scalaires valent

$$
\begin{aligned}
\vec n\cdot\overrightarrow{EG}&=2-2\\
&=0\\
\vec n\cdot\overrightarrow{EK}&=2-1-1\\
&=0.
\end{aligned}
$$

**Le vecteur $\vec n$ est donc orthogonal au plan $(EGK)$.**

### Q3

> [!INDICATION]
> Repérer quels coefficients sont donnés par un vecteur normal. Utiliser ensuite un point connu du plan pour fixer le terme constant.

#### Solution

Comme $\vec n$ est un vecteur normal à $(EGK)$, le plan admet une équation de la forme $2x-2y+z+c=0$. Le point $E(0\,;0\,;1)$ appartient au plan, d’où $c=-1$. Une équation cartésienne est donc

$$
\boxed{2x-2y+z-1=0}.
$$

### Q4

> [!INDICATION]
> Un point de la droite s’obtient par un déplacement à partir de $F$. Dans quelle direction ce déplacement doit-il se faire ?

#### Solution

La droite $(d)$ passe par $F$ et admet $\vec n$ comme vecteur directeur. Une représentation paramétrique, avec $t$ réel, est

$$
\boxed{\begin{cases}
x=1+2t\\
y=-2t\\
z=1+t
\end{cases}}.
$$

### Q5

> [!INDICATION]
> Caractériser le projeté par deux appartenances. Chercher pour quelle valeur du paramètre le point de la droite satisfait l’équation du plan.

#### Solution

Le projeté $L$ est l’intersection de $(d)$ et de $(EGK)$. En substituant les coordonnées paramétrées dans l’équation du plan, on obtient

$$
2(1+2t)-2(-2t)+(1+t)-1=0.
$$

Cette équation se réduit à $9t+2=0$, d’où $t=-\frac29$. En reportant ce paramètre dans les trois coordonnées de la droite, on trouve **$L(\frac59\,;\frac49\,;\frac79)$**.

> [!METHODE]
> Pour vérifier le point obtenu, contrôler que ses coordonnées satisfont l’équation du plan et les trois expressions paramétriques avec une même valeur de $t$.

### Q6

> [!INDICATION]
> Traduire le paramètre trouvé en un déplacement de $F$ à $L$, puis calculer la norme de ce déplacement.

#### Solution

Par la représentation paramétrique, $\overrightarrow{FL}=-\frac29\vec n$. Or la norme de $\vec n$ vaut $\sqrt{2^2+(-2)^2+1^2}$, soit $3$. Ainsi,

$$
\begin{aligned}
LF&=\frac29\|\vec n\|\\
&=\boxed{\frac23}.
\end{aligned}
$$

> [!PIEGE]
> Le paramètre est signé. La norme est multipliée par sa valeur absolue, ici $\frac29$.

### Q7

> [!INDICATION]
> Choisir $EFG$ comme base. Justifier son angle droit puis déterminer la distance de $K$ au plan de cette face en utilisant la cote.

#### Solution

Le triangle $EFG$ est rectangle en $F$ et les deux côtés de l’angle droit ont pour longueur $1$. Son aire vaut donc $\frac12$ unité d’aire.

Le plan $(EFG)$ a pour équation $z=1$. Comme la cote de $K$ est nulle, la hauteur issue de ce point vaut $1$. Le volume est

$$
\begin{aligned}
V_{EFGK}&=\frac13\times\frac12\times1\\
&=\boxed{\frac16}.
\end{aligned}
$$

La verticale passant par $K$ rencontre le plan $(EFG)$ au milieu de $[FG]$. Ce milieu a pour coordonnées $(1\,;\frac12\,;1)$. Sa distance à $K$ est la différence des cotes, soit une unité de longueur.

### Q8

> [!INDICATION]
> Garder le volume précédent et changer de base. Identifier la hauteur lorsque le sommet opposé est $F$.

#### Solution

Pour la base $EGK$, la hauteur du même tétraèdre est $LF$. Par conséquent,

$$
\begin{aligned}
\mathcal A(EGK)&=\frac{3V_{EFGK}}{LF}\\
&=\frac{3\times\frac16}{\frac23}\\
&=\boxed{\frac34}.
\end{aligned}
$$

### Q9

> [!INDICATION]
> Appliquer le théorème des milieux dans le triangle $EGK$.

> [!INDICATION]
> Passer du rapport des longueurs au rapport des aires. Comparer ensuite les hauteurs issues de $F$.

#### Solution

Dans cette question, $L$ est le milieu de $[EG]$. D’après le théorème des milieux, les côtés de $LMN$ ont pour longueurs la moitié de celles des côtés correspondants de $EGK$. Les deux triangles sont donc semblables, de rapport $\frac12$.

Le rapport des aires est donc $\frac14$. Les deux tétraèdres ont la même hauteur issue de $F$, car les deux bases sont dans le plan $(EGK)$. Ainsi,

$$
\begin{aligned}
V_{FLMN}&=\frac14 V_{EFGK}\\
&=\frac14\times\frac16\\
&=\boxed{\frac1{24}}.
\end{aligned}
$$

> [!METHODE]
> Quand deux tétraèdres ont le même sommet opposé et leurs bases dans le même plan, le rapport des volumes est celui des aires des bases. Le facteur au carré vient ici de la réduction du triangle de base.

## Exercice 4 — Partie A · Études de deux fonctions

**Rappel de cours.** L’exponentielle est strictement positive. Pour dériver $e^{ax}$, le facteur $a$ vient de la dérivée de l’exposant. Pour résoudre une équation par l’étude d’une fonction, la continuité permet d’établir l’existence d’une solution entre deux valeurs de signes opposés. La stricte monotonie sur cet intervalle assure l’unicité.

### Q1.a

> [!INDICATION]
> Mettre $x$ en facteur pour déterminer séparément le comportement des deux facteurs en $+\infty$.

#### Solution

On factorise le polynôme.

$$
f(x)=0{,}06x(13{,}7-x).
$$

En $+\infty$, le facteur $0{,}06x$ tend vers $+\infty$. Le facteur $13{,}7-x$ tend vers $-\infty$. Par produit,

$$
\boxed{\lim_{x\to+\infty}f(x)=-\infty}.
$$

### Q1.b

> [!INDICATION]
> Dériver la fonction et étudier le signe de l’expression affine obtenue. Associer chaque signe à un sens de variation.

#### Solution

La dérivée est

$$
f'(x)=0{,}06(13{,}7-2x).
$$

Elle s’annule en $6{,}85$, est strictement positive avant et strictement négative après. **La fonction $f$ est strictement croissante sur $[0\,;6{,}85]$, puis strictement décroissante sur $[6{,}85\,;+\infty[$.**

### Q1.c

> [!INDICATION]
> Revenir à la forme factorisée, puis appliquer la règle du produit nul.

#### Solution

La factorisation $f(x)=0{,}06x(13{,}7-x)$ ramène l’équation à un produit nul. **Les deux solutions sont $0$ et $13{,}7$.**

### Q2.a

> [!INDICATION]
> Étudier les limites du facteur affine et de l’exponentielle avant de former le produit.

#### Solution

Quand $x$ tend vers $+\infty$, le facteur affine tend vers $-\infty$. L’exponentielle $e^{0{,}2x}$ tend vers $+\infty$. Leur produit tend donc vers $-\infty$.

La soustraction de $2{,}2$ conserve cette limite.

$$
\boxed{\lim_{x\to+\infty}g(x)=-\infty}.
$$

### Q2.b

> [!INDICATION]
> Appliquer la règle du produit. Dans la dérivée de l’exponentielle, tenir compte du coefficient de son exposant.

#### Solution

La formule de dérivation d’un produit donne

$$
\begin{aligned}
g'(x)&=-0{,}15e^{0{,}2x}+0{,}2(-0{,}15x+2{,}2)e^{0{,}2x}\\
&=\boxed{(-0{,}03x+0{,}29)e^{0{,}2x}}.
\end{aligned}
$$

> [!METHODE]
> Dans la formule $(uv)'=u'v+uv'$, on utilise ici $u'=-0{,}15$ et $v'=0{,}2e^{0{,}2x}$. La constante finale se dérive en zéro. Factoriser par l’exponentielle prépare l’étude du signe.

### Q2.c

> [!INDICATION]
> Faire apparaître le facteur qui détermine à lui seul le signe de la dérivée.

> [!INDICATION]
> Compléter le tableau à partir de la valeur initiale et de la limite. Garder l’abscisse exacte du changement de sens pour calculer le maximum.

#### Solution

L’exponentielle étant positive, $g'$ a le signe de $-0{,}03x+0{,}29$. Cette expression s’annule en $\alpha=\frac{29}{3}$, est positive avant et négative après. En tenant compte de $g(0)=0$ et de la limite en $+\infty$, on obtient le tableau suivant.

| $x$ | $0$ | $]0\,;\alpha[$ | $\alpha$ | $]\alpha\,;+\infty[$ | $+\infty$ |
| --- | --- | --- | --- | --- | --- |
| Signe de $g'$ | $+$ | $+$ | $0$ | $-$ | |
| Variations de $g$ | $0$ | $\nearrow$ | $g(\alpha)$ | $\searrow$ | $-\infty$ |

Le maximum est

$$
\begin{aligned}
g(\alpha)&=0{,}75e^{29/15}-2{,}2\\
&\approx\boxed{2{,}98}
\end{aligned}
$$

à $10^{-2}$ près.

### Q2.d

> [!INDICATION]
> Repérer le zéro immédiat puis chercher, dans le tableau de variations, sur quelle branche un autre zéro peut exister.

> [!INDICATION]
> Sur cette branche, utiliser la continuité et encadrer la solution en testant le signe de la fonction à la calculatrice.

#### Solution

On a $g(0)=0$. Comme $g$ est strictement croissante sur $[0\,;\alpha]$, elle est strictement positive sur $]0\,;\alpha]$.

Sur $[\alpha\,;+\infty[$, elle est continue, strictement décroissante et tend vers $-\infty$. Le théorème des valeurs intermédiaires et cette stricte décroissance donnent une unique solution non nulle, notée $\beta$.

À la calculatrice, $g(13{,}72)\approx 0{,}00797$ est positif et $g(13{,}725)\approx -0{,}00150$ est négatif. La racine se situe entre ces deux abscisses. **Elle est égale à $13{,}72$ au centième près.**

> [!METHODE]
> Deux centièmes consécutifs peuvent donner un encadrement à la précision demandée. Pour déterminer le centième le plus proche, on peut aussi tester le signe de la fonction au milieu de ces deux centièmes.

## Exercice 4 — Partie B · Trajectoires d’une balle de golf

Dans les deux modèles, les axes utilisent la même unité, la dizaine de yards. Une hauteur se convertit en yards en multipliant sa valeur par dix. La pente, qui est un rapport de deux longueurs, conserve sa valeur quand les deux axes sont convertis dans la même unité. **Rappel de cours.** Le nombre dérivé donne la pente de la tangente au point choisi. La calculatrice en mode degrés permet de passer de cette pente à l’angle.

### Q1.a

> [!INDICATION]
> Reprendre l’abscisse du maximum et évaluer la hauteur correspondante. Relire l’unité utilisée sur l’axe vertical.

#### Solution

Le maximum de $f$ est atteint en $6{,}85$, dans l’intervalle de la trajectoire. L’unité étant la dizaine de yards, la hauteur maximale $h_f$ vaut

$$
\begin{aligned}
h_f&=10f(6{,}85)\,\text{yards}\\
&=28{,}1535\,\text{yards}\\
&\approx\boxed{28{,}15\,\text{yards}}.
\end{aligned}
$$

### Q1.b

> [!INDICATION]
> Évaluer la dérivée calculée dans la partie A à l’abscisse du départ.

#### Solution

En évaluant la dérivée en $0$, on obtient

$$
\begin{aligned}
f'(0)&=0{,}06\times13{,}7\\
&=\boxed{0{,}822}.
\end{aligned}
$$

### Q1.c

> [!INDICATION]
> Utiliser le lien entre le coefficient directeur et la tangente de l’angle. Garder les décimales jusqu’à l’arrondi demandé.

#### Solution

L’angle de décollage $d$ vérifie $\tan(d)=0{,}822$. La calculatrice en mode degrés donne environ $39{,}42^\circ$. **L’angle arrondi au dixième est $39{,}4^\circ$.**

Le tableau fourni donne également $39{,}42^\circ$ pour la tangente $0{,}822$.

### Q1.d

> [!INDICATION]
> Repérer l’axe qui échange le départ et la chute. Déterminer ce que la symétrie fait à la tangente au départ.

#### Solution

La parabole $\mathcal C_f$ admet pour **axe de symétrie la droite d’équation $x=6{,}85$**, comme le montre l’écriture

$$
f(x)=0{,}06\bigl(6{,}85^2-(x-6{,}85)^2\bigr).
$$

Les points de départ et de chute, d’abscisses $0$ et $13{,}7$, sont symétriques par rapport à cet axe. Leurs tangentes sont donc symétriques aussi. **Elles font le même angle aigu avec l’horizontale.**

On peut vérifier cette symétrie sur les pentes. La formule de la dérivée donne $f'(13{,}7)=-0{,}822$. Les deux angles aigus ont donc la même tangente $0{,}822$.

### Q2.a

> [!INDICATION]
> Reprendre l’expression exacte du maximum, puis convertir la hauteur avant d’arrondir.

#### Solution

Le maximum de $g$ est atteint en $\alpha=\frac{29}{3}$, dans l’intervalle de la trajectoire. En yards, la hauteur maximale est

$$
\begin{aligned}
h_g&=10g(\alpha)\,\text{yards}\\
&=(7{,}5e^{29/15}-22)\,\text{yards}\\
&\approx\boxed{29{,}84\,\text{yards}}.
\end{aligned}
$$

> [!PIEGE]
> La valeur $2{,}98$ obtenue dans la partie A est déjà arrondie. Repartir de la valeur exacte de $g(\alpha)$ permet de calculer la hauteur au centième de yard.

### Q2.b

> [!INDICATION]
> Utiliser la pente donnée au départ et retrouver la mesure en degrés de l’angle qui a cette tangente.

#### Solution

L’angle de décollage $d$ vérifie $\tan(d)=0{,}29$. La calculatrice en mode degrés donne environ $16{,}17^\circ$. **L’angle arrondi au dixième est $16{,}2^\circ$.**

Le tableau fourni donne également $16{,}17^\circ$ pour la tangente $0{,}29$.

### Q2.c

> [!INDICATION]
> Relire la définition de la tangente de l’angle de chute pour choisir le signe qui convient, puis convertir en degrés.

#### Solution

Pour l’angle d’atterrissage $a$, la tangente est l’opposé de la pente à l’abscisse $13{,}7$.

$$
\begin{aligned}
\tan(a)&=-g'(13{,}7)\\
&\approx1{,}87.
\end{aligned}
$$

La calculatrice en mode degrés donne environ $61{,}9^\circ$. **L’angle arrondi à l’unité est $62^\circ$.**

## Exercice 4 — Partie C · Interrogation des modèles

Les quatre mesures de la partie C s’expriment en degrés ou en yards. Comparer chaque prédiction à la mesure de la même grandeur, dans son unité.

### Q1

> [!INDICATION]
> Présenter les quatre valeurs pour chaque modèle, puis comparer les écarts aux valeurs observées grandeur par grandeur.

#### Solution

Avec l’abscisse de chute $13{,}7$ retenue dans la partie B, la distance horizontale est de $137$ yards dans les deux modèles.

| Grandeur | Moyenne observée | Modèle $f$ | Modèle $g$ |
| --- | ---: | ---: | ---: |
| Angle de décollage | $24^\circ$ | $39{,}4^\circ$ | $16{,}2^\circ$ |
| Hauteur maximale (yards) | $32$ | $28{,}15$ | $29{,}84$ |
| Angle d’atterrissage | $52^\circ$ | $39{,}4^\circ$ | $62^\circ$ |
| Distance horizontale (yards) | $137$ | $137$ | $137$ |

Pour $f$, les écarts sur le décollage et l’atterrissage valent respectivement $15{,}4^\circ$ et $12{,}6^\circ$. Pour $g$, ils valent $7{,}8^\circ$ et $10^\circ$.

Les écarts sur la hauteur, dans le même ordre, sont d’environ $3{,}85$ yards et $2{,}16$ yards.

Pour chacun des deux angles et pour la hauteur maximale, la valeur du modèle $g$ est plus proche de la moyenne observée. La distance de chute est identique dans les deux modèles. **Le modèle $g$ est donc le plus adapté aux observations fournies.**

## Bilan

- **Probabilités.** Nommer l’événement connu avant de choisir le dénominateur d’une probabilité conditionnelle. Pour un seuil de type « au moins un », étudier l’événement « aucun » et vérifier l’entier précédent lorsqu’on cherche un minimum.
- **Fonctions et suites.** Sur un graphe de dérivée, relever le signe pour la croissance de la fonction et le sens de variation pour sa convexité. Pour une suite croissante, rechercher un majorant commun avant d’appliquer le théorème de convergence.
- **Géométrie.** Repérer le sommet opposé à chaque base. Un changement de base conserve le volume du tétraèdre et permet de retrouver une aire si la nouvelle hauteur est connue.
- **Modélisation.** Justifier l’existence et l’unicité d’une racine sur l’intervalle étudié. Pour comparer des trajectoires, convertir les hauteurs dans la bonne unité, calculer les angles à partir des pentes et comparer les écarts grandeur par grandeur.

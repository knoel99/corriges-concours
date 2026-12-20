# X TA — Épreuve pratique de mathématiques 1988 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/982509b22cd1466ec9d4f5c9ac9a9cedb38de315#diff-af13e6c8ed41dac06cfddfb787fe4d70103ffb49b0ca6370e2ae7db557c7f8d7) |

## Présentation du sujet

**Matériel de calcul** · calculatrice et tables ; encadrements arrondis vers l'extérieur.

Cette épreuve de deux heures étudie, pour $x>0$ et $p$ entier strictement positif, les fonctions

$$
f_p(x)=\int_1^x\frac{e^t}{t^p}\,\mathrm dt
$$

$$
g(x)=e^{-x}f_1(x).
$$

La partie I établit des estimations de $f_p$ par comparaison d'intégrales et intégration par parties. Dans la partie II, les variations de $g$ découlent de la croissance de $f_2$. Viennent ensuite les approximations par Taylor, le tracé, puis le choix du rang de troncature pour une grande abscisse.

Les premières questions et les variations de $g$ demandent surtout des arguments de signe. Dans les deux heures, il est préférable de traiter ces questions dès la première lecture et de réserver du temps aux encadrements numériques et à l'étude du reste au voisinage de $30$. Pour travailler avec ce guide, chercher la question, ouvrir une indication en cas de blocage, puis reprendre le calcul avant de lire la solution.

## Partie I — Étude des fonctions $f_p$

**Rappel de cours.** Une intégrale à borne supérieure variable d'une fonction continue a pour dérivée l'intégrande évalué à cette borne. Pour comparer des intégrales, on vérifie d'abord l'ordre des bornes. Une intégration par parties pourra ensuite déplacer une dérivée vers la puissance inverse de la variable.

### Q1

**I.1**

> [!INDICATION]
> Utiliser le théorème fondamental de l'analyse pour dériver une intégrale dont la borne supérieure varie.

#### Solution

Le théorème fondamental de l'analyse donne

$$
f_1'(x)=\frac{e^x}{x}.
$$

Cette dérivée est strictement positive sur $]0,+\infty[$. **La fonction $f_1$ est strictement croissante et s'annule en $1$.** Ses limites sont $-\infty$ en $0^+$ (Q2) et $+\infty$ en $+\infty$ (Q10).

Le signe de l'intégrale se lit aussi directement. Pour $x>1$, on intègre une fonction positive entre $1$ et $x$. Pour $x<1$, on inverse les bornes et on change de signe.

### Q2

**I.2 a)**

> [!INDICATION]
> Réécrire l'intégrale sur $[x,1]$, puis comparer l'intégrande à une fonction dont la primitive est le logarithme.

#### Solution

Pour $0<x<1$, on a $e^t\ge 1$ sur $[x,1]$. En changeant le sens de l'intégrale, il vient

$$
f_1(x)\le \ln x.
$$

Ainsi, **$f_1(x)$ tend vers $-\infty$ quand $x$ tend vers $0^+$.**

> [!PIEGE]
> Dans une intégrale de $1$ à $x$ avec $x<1$, il faut inverser l'inégalité obtenue à partir d'une comparaison des intégrandes sur $[x,1]$.

### Q3

**I.2 b)**

> [!INDICATION]
> Séparer la singularité $1/t$ du reste de l'intégrande.

> [!INDICATION]
> Calculer la limite en zéro de ce reste à partir du taux d'accroissement de l'exponentielle.

#### Solution

La fonction $t\mapsto (e^t-1)/t$ se prolonge continûment en $0$ avec la valeur $1$. L'intégrale suivante existe donc.

$$
C=\int_0^1\frac{e^t-1}{t}\,\mathrm dt.
$$

Pour $0<x<1$, en séparant le terme $1/t$, on obtient

$$
f_1(x)=\ln x-C+\int_0^x\frac{e^t-1}{t}\,\mathrm dt.
$$

La dernière intégrale tend vers zéro par continuité de l'intégrande prolongé. En particulier,

$$
\boxed{f_1(x)\sim \ln x}.
$$

On peut préciser que l'intégrale entre $0$ et $x$ est d'ordre $x$ puisque l'intégrande prolongé y est borné. Ainsi $f_1(x)-\ln x$ tend vers $-C$. Pour obtenir l'équivalent, on divise par $\ln x$, dont la valeur absolue tend vers l'infini.

> [!METHODE]
> Si l'intégrande se comporte comme $1/t$ près de zéro, on peut lui soustraire $1/t$. Si la différence se prolonge continûment, on obtient une constante en plus du terme logarithmique.

### Q4

**I.3 a)**

> [!INDICATION]
> Dans l'intégration par parties, dériver le facteur rationnel et prendre une primitive de l'exponentielle.

#### Solution

On intègre par parties avec la primitive $e^t$ de l'exponentielle et la dérivée $-1/t^2$ de $1/t$. Pour tout $x>0$, on trouve

$$
\boxed{f_1(x)=\frac{e^x}{x}-e+f_2(x)}.
$$

La formule reste valable lorsque $x<1$, puisque l'intégration par parties est une identité d'intégrales orientées.

### Q5

**I.3 b)**

> [!INDICATION]
> Sur chacun des deux intervalles proposés, ne majorer qu'un des deux facteurs de l'intégrande.

> [!INDICATION]
> Dans la première intégrale, conserver $1/t$. Dans la seconde, conserver $e^t$.

#### Solution

Pour $x\ge 2$, sur $[1,x/2]$ on majore $e^t$ par $e^{x/2}$, ce qui donne

$$
\int_1^{x/2}\frac{e^t}{t}\,\mathrm dt\le e^{x/2}\ln(x/2).
$$

Sur $[x/2,x]$, on majore $1/t$ par $2/x$ et l'intégrale de l'exponentielle par $e^x$. En additionnant, puis en utilisant $\ln(x/2)\le\ln x$, on obtient

$$
\boxed{f_1(x)\le e^{x/2}\ln x+\frac{2e^x}{x}}.
$$

> [!METHODE]
> Une coupure de l'intervalle permet d'adapter le majorant à la zone. Loin de $x$, l'exponentielle est relativement petite. Près de $x$, la puissance inverse de $t$ se contrôle par une puissance inverse de $x$.

### Q6

**I.3 c)**

> [!INDICATION]
> Pour la minoration, exploiter le signe de $f_2$ au-delà de $1$.

> [!INDICATION]
> Diviser les deux estimations par l'échelle attendue, puis appliquer les croissances comparées.

#### Solution

Pour $x\ge1$, $f_2(x)$ est positive ou nulle, donc (1) donne

$$
f_1(x)\ge \frac{e^x}{x}-e.
$$

D'autre part, le rapport du premier terme de (2) à $e^x/x$ est $x\ln x\,e^{-x/2}$, qui tend vers zéro. On en déduit, pour $x$ assez grand,

$$
\boxed{f_1(x)\in\left[\frac{e^x}{2x}\,;\,\frac{3e^x}{x}\right]}.
$$

On peut donc prendre **$A=1/2$ et $B=3$.**

Le minorant normalisé vaut $1-e\,x\,e^{-x}$, qui tend vers $1$. Le majorant normalisé vaut $2+x\ln x\,e^{-x/2}$, qui tend vers $2$. Chacun des deux côtés de l'encadrement s'obtient dès que le terme qui tend vers zéro est assez petit.

### Q7

**I.4 a)**

> [!INDICATION]
> Vérifier quel coefficient apparaît lorsqu'on dérive $t^{-n}$, puis reprendre Q4.

#### Solution

La même intégration par parties utilise cette fois la dérivée de $t^{-n}$, qui vaut $-nt^{-n-1}$. Pour $x>0$ et même dès $n=1$, elle donne

$$
\boxed{f_n(x)=\frac{e^x}{x^n}-e+n f_{n+1}(x)}.
$$

Le signe de la dérivée de $t^{-n}$ est négatif. Le signe moins de l'intégration par parties rend donc le terme intégral positif dans la récurrence.

### Q8

**I.4 b)**

> [!INDICATION]
> Conserver la coupure de Q5. Comparer $t^{-n}$ à $t^{-1}$ à gauche, puis à sa valeur à l'extrémité gauche du second intervalle.

#### Solution

Pour $x\ge2$, on utilise $t^{-n}\le t^{-1}$ sur $[1,x/2]$ et $t^{-n}\le(2/x)^n$ sur $[x/2,x]$. La même décomposition qu'en Q5 donne

$$
\boxed{f_n(x)\le e^{x/2}\ln x+\frac{2^ne^x}{x^n}}.
$$

### Q9

**I.4 c)**

> [!INDICATION]
> Utiliser la récurrence pour obtenir un minorant dont le premier terme a déjà la bonne échelle.

> [!INDICATION]
> Dans le majorant de Q8, isoler le terme exponentiellement plus petit après division par cette échelle.

#### Solution

Pour $x\ge1$, la relation de Q7 et $f_{n+1}(x)\ge0$ donnent

$$
f_n(x)\ge\frac{e^x}{x^n}-e.
$$

Pour $n$ fixé, $x^n\ln x\,e^{-x/2}$ tend vers zéro. Par Q8, on a donc pour $x$ assez grand

$$
\boxed{f_n(x)\in\left[\frac{e^x}{2x^n}\,;\,(2^n+1)\frac{e^x}{x^n}\right]}.
$$

On peut prendre **$A_n=1/2$ et $B_n=2^n+1$.**

> [!PIEGE]
> Le seuil à partir duquel l'encadrement vaut peut dépendre de $n$. Ici on étudie $x\to+\infty$ avec $n$ fixé.

### Q10

**I.5 a)**

> [!INDICATION]
> Dans l'identité (1), estimer $f_2$ par la borne obtenue au rang $2$ et comparer les trois termes.

#### Solution

D'après Q9, $f_2(x)$ est majorée par une constante fois $e^x/x^2$ à l'infini. Dans (1), $f_2(x)$ et la constante $-e$ sont donc négligeables devant $e^x/x$. Il en résulte

$$
\boxed{f_1(x)\sim\frac{e^x}{x}}.
$$

La division de (1) par $e^x/x$ donne le terme principal $1$, la correction $-e\,x\,e^{-x}$ et un terme positif de taille au plus proportionnelle à $1/x$. Les deux corrections tendent vers zéro.

### Q11

**I.5 b)**

> [!INDICATION]
> Reprendre Q10 en utilisant la borne supérieure à l'indice $n+1$.

#### Solution

Pour $n$ fixé, la majoration de Q9 à l'indice $n+1$ montre que $n f_{n+1}(x)$ est négligeable devant $e^x/x^n$. La constante $-e$ l'est également. La relation de Q7 donne ainsi

$$
\boxed{f_n(x)\sim\frac{e^x}{x^n}}.
$$

> [!METHODE]
> Pour démontrer un équivalent à partir d'une récurrence, il suffit souvent d'une majoration du terme suivant. La comparaison de $x^{-n-1}$ à $x^{-n}$ fournit ici le facteur qui tend vers zéro.

## Partie II — Étude de la fonction $g$

La récurrence de la partie I donne deux expressions de la dérivée. L'une suffit à étudier le signe, l'autre transmet une estimation de $g$ à $g'$. **Rappel de cours.** Avec Taylor-Lagrange, une borne de la dérivée d'ordre $n+1$ donne une borne du reste après le polynôme de degré $n$. Cette borne peut ensuite être intégrée pour contrôler une erreur de quadrature.

### Q12

**II.1 a)**

> [!INDICATION]
> Dériver le produit $e^{-x}f_1(x)$.

> [!INDICATION]
> Remplacer ensuite $g(x)$ à l'aide de (1) et observer quels termes se compensent.

#### Solution

On dérive le produit $e^{-x}f_1(x)$, puis on utilise (1).

$$
g'(x)=\frac1x-g(x).
$$

$$
\boxed{g'(x)=e^{-x}\bigl(e-f_2(x)\bigr)}.
$$

Comme $f_2(1)=0$, **$g'(1)=1$.**

### Q13

**II.1 b)**

> [!INDICATION]
> Appliquer le théorème des valeurs intermédiaires à $f_2$ sur un intervalle qui commence en $1$. Quelle propriété garantit l'unicité ?

#### Solution

On a $f_2'(x)=e^x/x^2>0$. De plus, $f_2(1)=0$ et $f_2(x)$ tend vers $+\infty$ par Q11. Par continuité et stricte croissance, **il existe un unique $\alpha>1$ tel que $f_2(\alpha)=e$.**

On peut choisir une borne supérieure finie $b$ telle que $f_2(b)>e$, puisque $f_2$ diverge vers $+\infty$. L'existence s'obtient sur $[1,b]$ et la stricte croissance assure l'unicité sur tout $]0,+\infty[$.

### Q14

**II.1 c)**

> [!INDICATION]
> Raisonner sur le signe de $e-f_2(x)$ de part et d'autre de $\alpha$.

> [!INDICATION]
> Pour calculer l'ordonnée au sommet, réutiliser la première expression de $g'$.

#### Solution

Le signe de $g'$ est celui de $e-f_2$. **La fonction $g$ est strictement croissante sur $]0,\alpha]$ et strictement décroissante sur $[\alpha,+\infty[$.** Puisque $g'(\alpha)=0$, la première identité de Q12 fournit la valeur du maximum.

$$
\boxed{g(\alpha)=\frac1\alpha}.
$$

> [!METHODE]
> Une équation sur la dérivée peut donner l'ordonnée d'un extremum sans qu'on évalue l'intégrale. Ici l'annulation de la dérivée impose une relation directe entre $g(\alpha)$ et $\alpha$.

### Q15

**II.1 d)**

> [!INDICATION]
> Reprendre les équivalents de $f_1$ aux deux extrémités du domaine et tenir compte du facteur exponentiel.

#### Solution

Au voisinage de $0^+$, le facteur $e^{-x}$ tend vers $1$, donc Q3 donne

$$
\boxed{g(x)\sim\ln x}.
$$

Au voisinage de $+\infty$, on multiplie l'équivalent de Q10 par $e^{-x}$.

$$
\boxed{g(x)\sim\frac1x}.
$$

### Q16

**II.2 a)**

> [!INDICATION]
> Appliquer Taylor-Lagrange au point $0$ et repérer l'intervalle où se trouve le point intermédiaire.

#### Solution

Pour $n\ge0$, on pose $S_n(t)=\sum_{k=0}^n t^k/k!$. La formule de Taylor-Lagrange donne, pour $0<t\le1$ et un certain $\xi\in]0,t[$,

$$
R_n(t)=e^\xi\frac{t^{n+1}}{(n+1)!}.
$$

Comme $e^\xi$ est positif et majoré par $e$, on a sur $[0,1]$, y compris en $0$ où le reste est nul,

$$
\boxed{R_n(t)\in\left[0\,;\,e\frac{t^{n+1}}{(n+1)!}\right]}.
$$

La dérivée d'ordre $n+1$ de l'exponentielle est encore l'exponentielle. En $t=0$, l'égalité $S_n(0)=1$ donne directement le reste.

### Q17

**II.2 b)**

> [!INDICATION]
> Intégrer le polynôme de Taylor après division par $t$.

> [!INDICATION]
> Pour borner l'erreur, intégrer le reste de $x$ à $1$ et traiter à part le terme constant du polynôme.

#### Solution

Pour $0<x\le1$, on définit les deux expressions

$$
T_n(x)=\ln x+\sum_{k=1}^n\frac{x^k-1}{k\,k!}
$$

$$
B_n(x)=\frac{e(1-x^{n+1})}{(n+1)(n+1)!}.
$$

$T_n(x)$ est l'intégrale de $S_n(t)/t$ entre $1$ et $x$. L'écart $T_n(x)-f_1(x)$ est l'intégrale de $R_n(t)/t$ entre $x$ et $1$, donc il est compris entre $0$ et $B_n(x)$ par Q16.

$$
\boxed{f_1(x)\in[T_n(x)-B_n(x)\,;\,T_n(x)]}.
$$

Le terme constant de $S_n$ fournit le logarithme. Chaque terme d'indice $k\ge1$ devient une puissance $t^{k-1}/k!$, intégrable directement. Pour le reste, la division par $t>0$ conserve la borne de Q16 et laisse une puissance $t^n$.

> [!PIEGE]
> À gauche de $1$, le polynôme sous-estime l'exponentielle mais son intégrale orientée surestime $f_1$. Le signe du reste intégré compte dans le choix des deux bornes.

### Q18

**II.2 c)**

> [!INDICATION]
> Choisir un rang qui rend l'intervalle de Q17 assez étroit à $x=1/2$.

> [!INDICATION]
> Propager l'encadrement à $g$, puis se servir de la relation de Q12 pour $g'$.

#### Solution

Pour certifier les arrondis des calculs qui suivent, on encadre l'exponentielle pour $0\le y\le3$ par

$$
e^y\in\left[S_{24}(y)\,;\,S_{24}(y)+\frac{y^{25}}{25!\,(1-y/26)}\right].
$$

La borne supérieure s'obtient en majorant la queue, à partir du terme d'indice $25$, par une série géométrique de raison $y/26$. On en déduit $e^{-y}$ par inversion. Pour $1/2\le x\le3$, on pose $z=(x-1)/(x+1)$. L'intégration de la somme géométrique de raison $u^2$ entre $0$ et $z$ donne

$$
\left|\ln x-2\sum_{j=0}^{23}\frac{z^{2j+1}}{2j+1}\right|
\le \frac{2|z|^{49}}{49(1-z^2)}.
$$

On évalue l'encadrement de Q17 à $x=1/2$ au rang $n=8$, puis on multiplie par $e^{-1/2}$. Avec $g'(1/2)=2-g(1/2)$, on obtient les intervalles suivants.

$$
g(1/2)\in[-0{,}8739491\,;\,-0{,}8739485].
$$

$$
g'(1/2)\in[2{,}8739485\,;\,2{,}8739491].
$$

**À $10^{-3}$ près, $g(1/2)\simeq-0{,}874$ et $g'(1/2)\simeq2{,}874$.**

Au rang $8$, la largeur de l'intervalle pour $f_1(1/2)$ est inférieure à $8{,}31\cdot10^{-7}$. Les bornes décimales données pour $g$ et $g'$ tiennent aussi compte de l'évaluation de l'exponentielle et du logarithme.

> [!METHODE]
> Pour garantir l'erreur d'une valeur arrondie, vérifier que les deux extrémités de l'intervalle certifié sont assez proches de la valeur affichée. La seule largeur de l'intervalle ne contrôle pas l'arrondi.

### Q19

**II.3 a)**

> [!INDICATION]
> Appliquer la même formule de Taylor qu'en Q16 et utiliser les bornes de l'exponentielle entre $0$ et $3$.

#### Solution

La formule de Taylor-Lagrange utilisée en Q16 s'applique à nouveau sur $[1,3]$. Le point intermédiaire $\xi$ appartient à $[0,3]$, d'où

$$
\boxed{R_n(t)\in
\left[\frac{t^{n+1}}{(n+1)!}\,;\,e^3\frac{t^{n+1}}{(n+1)!}\right]}.
$$

Le point intermédiaire peut être inférieur à $1$ puisque le développement est centré en $0$.

### Q20

**II.3 b)**

> [!INDICATION]
> Diviser les bornes du reste par $t^2$, puis les intégrer.

> [!INDICATION]
> Dans la somme intégrée, isoler les puissances d'indice $0$ et $1$ avant de donner la formule générale.

#### Solution

Après division par $t^2$ et intégration sur $[1,x]$, pour $1\le x\le3$ et $n\ge0$,

$$
\boxed{f_2(x)\in[F_n(x)+H_n(x)\,;\,F_n(x)+e^3H_n(x)]},
$$

où $F_n(x)$ est l'intégrale de $S_n(t)/t^2$ sur $[1,x]$ et $H_n(x)$ celle de $t^{n-1}/(n+1)!$ sur le même intervalle. Pour $n\ge1$, on a

$$
F_n(x)=1-\frac1x+\ln x+\sum_{k=2}^n\frac{x^{k-1}-1}{(k-1)k!}
$$

$$
H_n(x)=\frac{x^n-1}{n(n+1)!}.
$$

Pour $n=0$, on a $F_0(x)=1-1/x$ et $H_0(x)=\ln x$.

Ici l'intégration se fait dans le sens croissant, même lorsque $x=1$ où toutes les intégrales sont nulles. Le terme constant, divisé par $t^2$, donne $1-1/x$. Le terme linéaire donne $\ln x$. Pour un indice supérieur ou égal à $2$, le dénominateur $k-1$ provient de la primitive de $t^{k-2}$.

### Q21

**II.3 c)**

> [!INDICATION]
> Calculer d'abord l'intervalle pour $f_2(2)$ et l'utiliser dans les deux expressions de Q12.

> [!INDICATION]
> Repérer de quel côté de $e$ se trouve cet intervalle et utiliser la croissance de $f_2$.

#### Solution

Par (1) et Q12, on calcule

$$
g(x)=\frac1x+e^{-x}\bigl(f_2(x)-e\bigr)
$$

$$
g'(x)=e^{-x}\bigl(e-f_2(x)\bigr).
$$

Au rang $16$, Q20 et les bornes de Q18 donnent les intervalles, arrondis vers l'extérieur, suivants.

| Quantité | Borne inférieure | Borne supérieure | Valeur à $10^{-3}$ près |
|---|---:|---:|---:|
| $f_2(2)$ | 2,08287031 | 2,08287033 | **2,083** |
| $g(2)$ | 0,41400640 | 0,41400641 | **0,414** |
| $g'(2)$ | 0,08599359 | 0,08599360 | **0,086** |

En particulier, $f_2(2)<e$, donc **$\alpha>2$.**

Une borne basse de $f_2$ donne, à valeur fixée de $e$ et $e^{-x}$, une borne basse pour $g$ et une borne haute pour $g'$. Le tableau utilise aussi des intervalles pour ces deux exponentielles et arrondit finalement les trois encadrements vers l'extérieur.

### Q22

**II.3 d)**

> [!INDICATION]
> Comparer les encadrements obtenus aux deux extrémités avec $e$.

> [!INDICATION]
> Pour affiner la valeur de $g(\alpha)$, tester des points plus proches de la racine et appliquer la relation trouvée au maximum.

#### Solution

Le même encadrement au rang $16$ donne

| $x$ | Borne inférieure de $f_2(x)$ | Borne supérieure de $f_2(x)$ |
|---|---:|---:|
| 2,2 | 2,45349984 | 2,45349985 |
| 2,4 | 2,83084412 | 2,83084414 |
| 2,340904 | 2,71828155 | 2,71828156 |
| 2,340905 | 2,71828345 | 2,71828346 |

Les deux premières lignes et la croissance de $f_2$ donnent **$2{,}2<\alpha<2{,}4$.** Les deux suivantes resserrent l'encadrement puisque $2{,}71828182<e<2{,}71828183$.

$$
\alpha\in]2{,}340904\,;\,2{,}340905[.
$$

En inversant les deux bornes de $\alpha$, on obtient

$$
g(\alpha)\in[0{,}42718521\,;\,0{,}42718540].
$$

Ainsi, **$g(\alpha)\simeq0{,}427185$ à $4\cdot10^{-7}$ près.**

Les deux dernières abscisses peuvent être obtenues en resserrant l'intervalle par dichotomie. Pour certifier l'ordonnée, on inverse les bornes positives de $\alpha$, ce qui en renverse l'ordre.

> [!METHODE]
> Pour une équation définie par une intégrale approchée, le signe d'une différence est certifié seulement si son intervalle est entièrement d'un côté de zéro. Si l'intervalle contient zéro, augmenter le rang d'approximation ou choisir un autre point.

### Q23

**II.4**

> [!INDICATION]
> Placer le zéro et le maximum. Utiliser les limites pour choisir les asymptotes.

> [!INDICATION]
> Pour préciser la forme de la branche décroissante, dériver une des relations de Q12 et faire apparaître $f_3$.

#### Solution

La courbe monte de $-\infty$ au maximum $M(\alpha,1/\alpha)$, puis descend vers $0$ par valeurs positives. Elle coupe l'axe des abscisses en $(1,0)$ avec une tangente de pente $1$. Les droites $x=0$ et $y=0$ sont respectivement les asymptotes en $0^+$ et en $+\infty$.

En dérivant la première relation de Q12 puis en utilisant Q7 à l'indice $2$, on trouve

$$
g''(x)=2e^{-x}\bigl(f_3(x)-e\bigr).
$$

La fonction $f_3$ croît de $0$ en $1$ à $+\infty$. Comme $g''(\alpha)=-1/\alpha^2$, l'unique point d'inflexion se situe après le maximum.

Pour un tracé gradué, on peut aussi placer les points suivants. L'ordonnée en $3$ se calcule avec Q20 au rang $16$ et l'identité (1).

| Abscisse | $0{,}5$ | $1$ | $2$ | $\alpha\simeq2{,}341$ | $3$ |
|---|---:|---:|---:|---:|---:|
| Ordonnée | $-0{,}874$ | $0$ | $0{,}414$ | $0{,}427$ | $0{,}400$ |

Voici un croquis schématique.

```text
    g(x)
     ↑                            M
     │                        ╭───●────╮
     │                    ╭───╯        ╰───╮
     │                  ╭─╯                ╰────────────→ 0⁺
  0  ┼───────────────●──╯──────────────────────────────────→ x
     │             ╭─╯
     │           ╭─╯ 1
     │         ╭─╯
     │      ╭──╯
     │   ╭──╯
     │  ↙ −∞
```

### Q24

**II.5 a)**

> [!INDICATION]
> Itérer la relation de Q7, en surveillant le coefficient du reste à chaque étape.

> [!INDICATION]
> Pour écrire l'itération sous forme d'une somme, chercher le multiplicateur qui fera disparaître les termes en $f_p$ aux indices intermédiaires.

#### Solution

On multiplie la relation de Q7 à l'indice $p$ par $(p-1)!\,e^{-x}$ et on somme de $p=1$ à $p=n$. Pour voir le télescopage, on isole la différence de deux termes consécutifs qui contiennent les $f_p$.

$$
(p-1)!e^{-x}f_p(x)-p!e^{-x}f_{p+1}(x)=\frac{(p-1)!}{x^p}-(p-1)!e^{1-x}.
$$

Dans la somme, il reste le terme initial $e^{-x}f_1(x)$ et le dernier terme en $f_{n+1}(x)$. En isolant $g(x)$, on obtient la formule (3) avec

$$
\boxed{a_p=(p-1)!}
$$

$$
\boxed{b_n=-e\sum_{p=1}^n(p-1)!}.
$$

Ces formules valent pour $p\ge1$ ; on prend $a_0=b_0=0$, valeurs sans emploi puisque les sommes commencent à $p=1$.

Explicitement, pour $x>0$,

$$
g(x)=\sum_{p=1}^n\frac{(p-1)!}{x^p}
-e^{1-x}\sum_{p=1}^n(p-1)!
+n!e^{-x}f_{n+1}(x).
$$

À $n$ fixé, Q11 donne un reste d'ordre $x^{-n-1}$ lorsque $x$ tend vers $+\infty$.

> [!METHODE]
> À chaque pas, l'intégration par parties extrait un terme du développement et augmente d'une unité la puissance au dénominateur sous l'intégrale restante. Le produit des coefficients successifs donne la factorielle.

### Q25

**II.5 b)**

> [!INDICATION]
> Sur l'intervalle fixe $[1,x]$, remplacer chaque facteur de l'intégrande par un minorant simple.

> [!INDICATION]
> Comparer la factorielle à la puissance de $x$ au moyen du quotient des termes consécutifs.

#### Solution

On fixe $x>1$. Sur $[1,x]$, on a $e^t\ge e$ et $t^{-n-1}\ge x^{-n-1}$. Pour $r_n=n!e^{-x}f_{n+1}(x)$, il vient

$$
r_n\ge (x-1)e^{1-x}\frac{n!}{x^{n+1}}.
$$

Le quotient de deux termes consécutifs du minorant est $(n+1)/x$, donc il est supérieur à $2$ à partir d'un certain rang. **Par conséquent, $r_n$ tend vers $+\infty$.**

> [!PIEGE]
> Ici, $x$ est fixé et c'est $n$ qui tend vers l'infini. L'équivalent de Q11 concernait $n$ fixé et $x\to+\infty$. Les deux limites n'ont pas le même effet sur le reste.

### Q26

**II.5 c)**

> [!INDICATION]
> Réécrire au moyen de la récurrence le terme en $f_{n+1}$ dans la définition de $r_n$.

> [!INDICATION]
> Déterminer à partir de quel entier le signe s'inverse et examiner séparément le cas d'une égalité.

#### Solution

Pour $n\ge1$, la relation de Q7 donne

$$
\frac{r_n}{r_{n-1}}-1=\frac{e-e^x/x^n}{f_n(x)}.
$$

Comme $f_n(x)>0$ et $\ln x>0$, cette quantité a le signe de $n-\lambda_x$, avec

$$
\lambda_x=\frac{x-1}{\ln x}.
$$

L'inégalité $\ln x<x-1$ assure que $\lambda_x>1$. Si $\lambda_x$ est non entier, la suite décroît jusqu'au rang $\lfloor\lambda_x\rfloor$ et croît ensuite. Si $\lambda_x=m$ est entier, les rangs $m-1$ et $m$ donnent la même valeur minimale. **Dans les deux cas, on peut prendre $n_x=\lfloor\lambda_x\rfloor$.**

Le signe du numérateur est celui de la différence entre $1$ et $e^{x-1}/x^n$. Le logarithme du quotient $e^{x-1}/x^n$ vaut $x-1-n\ln x$. Si $\lambda_x=m$ est entier, le quotient vaut $1$ exactement pour $n=m$, et alors $r_m=r_{m-1}$.

> [!PIEGE]
> Si le signe change entre les indices $k$ et $k+1$, c'est $r_k$ qui est minimal. Le quotient d'indice $k+1$ compare $r_{k+1}$ à $r_k$.

### Q27

**II.5 d)**

> [!INDICATION]
> Comparer le seuil de Q26 aux deux entiers qui l'encadrent.

> [!INDICATION]
> Pour la borne du reste, utiliser la dérivée seconde de $h$. Sur chaque intervalle, calculer l'aire sous la corde joignant les extrémités.

#### Solution

Les bornes de Q18 appliquées à $e$ donnent $30^8<e^{29}<30^9$, donc $8<\lambda_{30}<9$. **Le minimum est atteint au seul rang $8$.**

Pour majorer $r_8$, on étudie $h(t)=e^t/t^9$. Sur $]0,+\infty[$,

$$
h''(t)=h(t)\left[\left(1-\frac9t\right)^2+\frac9{t^2}\right].
$$

La dérivée seconde est positive. Sur $[1,9]$ et $[9,30]$, la courbe est donc sous les cordes joignant les extrémités. L'intégrale de chaque corde est la longueur de son intervalle multipliée par la moyenne de ses valeurs aux extrémités. Il en résulte

$$
r_8\le8!e^{-30}\left[4\bigl(h(1)+h(9)\bigr)+\frac{21}{2}\bigl(h(9)+h(30)\bigr)\right].
$$

En remplaçant les valeurs de $h$, le majorant s'écrit

$$
U=8!\left[4e^{-29}+\frac{29e^{-21}}{2\cdot9^9}+\frac{21}{2\cdot30^9}\right].
$$

L'encadrement de Q18 pour $e$, élevé aux puissances voulues puis inversé, donne $6{,}253430013\cdot10^{-8}\le U\le 6{,}253430014\cdot10^{-8}$. **Une valeur approchée par excès de $r_8$ est $6{,}254\cdot10^{-8}$.**

Les coefficients $4$ et $21/2$ sont les demi-longueurs des deux intervalles. La contribution de $h(9)$ entre dans les deux trapèzes. Une fois le facteur $e^{-30}$ distribué, on encadre les puissances restantes à partir du même intervalle pour $e$.

> [!PIEGE]
> Pour une fonction convexe, le segment entre deux points fournit un majorant, tandis qu'une tangente fournit un minorant. Ici il faut intégrer le majorant pour obtenir une borne par excès.

### Q28

**II.5 e)**

> [!INDICATION]
> Isoler dans (3) la partie connue et le reste positif. Transporter cet intervalle à la dérivée par Q12.

> [!INDICATION]
> Dans chaque intervalle, choisir la valeur qui minimise l'erreur maximale garantie par les deux bornes.

#### Solution

On pose

$$
P_8=\sum_{p=1}^8\frac{(p-1)!}{30^p}-5914e^{-29}.
$$

La partie connue de (3) vérifie $0{,}03452711728854\le P_8\le0{,}03452711728855$, par les bornes utilisées en Q27. Avec $M=6{,}254\cdot10^{-8}$, la formule (3) et Q27 donnent

$$
g(30)\in[P_8\,;\,P_8+M].
$$

$$
g'(30)\in[1/30-P_8-M\,;\,1/30-P_8].
$$

On prend les milieux de ces intervalles et on les arrondit.

$$
\boxed{g(30)\simeq0{,}034527149}.
$$

$$
\boxed{g'(30)\simeq-0{,}001193815}.
$$

L'écart au milieu est au plus $M/2$. L'arrondi à neuf décimales ajoute au plus $5\cdot10^{-10}$. **Chaque erreur absolue est inférieure à $3{,}2\cdot10^{-8}$.**

> [!METHODE]
> Le milieu d'un intervalle de largeur $M$ est à distance au plus $M/2$ de toute valeur qu'il contient. Après avoir arrondi ce milieu, ajouter la borne de l'erreur d'arrondi à $M/2$.

## Bilan

- Pour une singularité logarithmique, isoler le terme élémentaire dont la primitive est connue et étudier séparément la différence. Pour un équivalent à l'infini, comparer chaque terme de la récurrence à la même échelle.
- Pour un calcul à précision donnée, suivre les bornes à travers les opérations, en particulier l'inversion et la soustraction. Les signes certifiés de $f_2-e$ permettent aussi d'encadrer l'abscisse du maximum.
- Pour une formule asymptotique, distinguer la limite à rang fixé de la recherche d'un rang optimal à abscisse fixée. Revoir la comparaison de deux restes consécutifs et la majoration d'une intégrale par des cordes.

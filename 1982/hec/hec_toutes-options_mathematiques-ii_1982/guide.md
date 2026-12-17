# HEC Toutes options — Mathématiques II 1982 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | xhigh · ultrafast | 04/12/2026 | — |

## Présentation du sujet

Le paramètre $\lambda$ est strictement positif. Deux équations auxiliaires servent à situer le maximum de $g_\lambda(x)=e^{-\lambda x}\ln(x+\lambda)$. La difficulté graphique vient du cas $\lambda=5$, dont le maximum dépasse de très loin la fenêtre imposée. L’intégrale finale se traite indépendamment du graphique. Dans les quatre heures prévues, conserver les résultats numériques avec assez de décimales pour certifier les signes et les encadrements.

## Première partie

On va distinguer une constante $\alpha$, indépendante de tout paramètre, et une racine $x_\lambda$ propre à chaque membre de la famille.

### Question 1.a

> [!INDICATION]
> Étudier le signe de la dérivée et les limites aux deux extrémités.

> [!INDICATION]
> À l’infini, comparer la courbe au graphe du logarithme.

#### Solution

Sur $]0,+\infty[$, $\varphi(x)=\ln x-x^{-2}$ a pour dérivée $\varphi'(x)=x^{-1}+2x^{-3}>0$ et pour dérivée seconde $\varphi''(x)=-x^{-2}-6x^{-4}<0$. **Elle croît strictement de $-\infty$ à $+\infty$ et est concave.** L’axe $x=0$ est asymptote verticale. La courbe passe par $(1,-1)$ et rejoint par-dessous la courbe du logarithme en $+\infty$, leur écart valant $-x^{-2}$.

![Courbe de la fonction phi et comparaison avec le logarithme.](figures/auxiliaire-1982.svg)

### Question 1.b

> [!INDICATION]
> Quels résultats de la question précédente assurent respectivement existence et unicité ?

#### Solution

La continuité et les limites de signes opposés assurent l’existence d’un zéro. La stricte croissance assure son unicité. **Il existe donc un unique $\alpha>0$ tel que $\varphi(\alpha)=0$.**

### Question 1.c

> [!INDICATION]
> Évaluer phi aux deux bornes proposées.

#### Solution

$\varphi(1)=-1<0$ et $\varphi(e)=1-e^{-2}>0$. La stricte croissance donne **$1<\alpha<e$**.

### Question 1.d

> [!INDICATION]
> Chercher les deux millièmes consécutifs sur lesquels la fonction change de signe.

#### Solution

La dichotomie sur $[1,e]$ conduit à tester les millièmes $1{,}531$ et $1{,}532$. On trouve $\varphi(1{,}531)\simeq-0{,}000707$ et $\varphi(1{,}532)\simeq0{,}000503$. Ainsi $1{,}531<\alpha<1{,}532$ et **$k=1531$**.

### Question 2.a

> [!INDICATION]
> Translater l’abscisse pour lire le domaine et les limites de la fonction.

#### Solution

Posons $t=x+\lambda>0$. Alors $f_\lambda(x)=1/t-\lambda\ln t$, de dérivée $-1/t^2-\lambda/t<0$. Elle est continue, tend vers $+\infty$ en $-\lambda^+$ et vers $-\infty$ en $+\infty$. **Elle possède un unique zéro $x_\lambda$.**

### Question 2.b

> [!INDICATION]
> Dans l’équation satisfaite par le zéro, contrôler le signe du logarithme.

#### Solution

Si $t_\lambda=\lambda+x_\lambda$, alors $\ln t_\lambda=1/(\lambda t_\lambda)>0$. **Il vient $t_\lambda>1$.**

### Question 2.c

> [!INDICATION]
> Utiliser la minoration de t obtenue en 2.b pour majorer son logarithme.

#### Solution

On a $0<\ln t_\lambda<1/\lambda$, soit $1<t_\lambda<e^{1/\lambda}$. Par encadrement, **$\lambda+x_\lambda\to1$** lorsque $\lambda\to+\infty$.

## Deuxième partie

La dérivée de $g_\lambda$ redonne exactement la fonction auxiliaire de la première partie, à un facteur positif près.

### Question 1.a

> [!INDICATION]
> Différencier le produit sans développer le facteur exponentiel.

#### Solution

Pour $x>-\lambda$,

$$
g'_\lambda(x)=e^{-\lambda x}\left(\frac1{x+\lambda}-\lambda\ln(x+\lambda)\right)=e^{-\lambda x}f_\lambda(x).
$$

Ainsi **$g'_\lambda>0$ sur $]-\lambda,x_\lambda[$, $g'_\lambda(x_\lambda)=0$, et $g'_\lambda<0$ sur $]x_\lambda,+\infty[$**.

### Question 1.b

> [!INDICATION]
> Aux bornes, comparer la vitesse de décroissance de l’exponentielle à la croissance du logarithme.

#### Solution

À gauche, l’exponentielle tend vers $e^{\lambda^2}>0$ et le logarithme vers $-\infty$. À droite, $e^{-\lambda x}\ln(x+\lambda)\to0$ par domination exponentielle. Avec $y_\lambda=g_\lambda(x_\lambda)>0$ puisque $t_\lambda>1$, le tableau est

| Abscisse parcourue | Départ | Variation | Arrivée |
|---|---:|:---:|---:|
| $]-\lambda,x_\lambda]$ | $-\infty$ | croît | $y_\lambda$ |
| $[x_\lambda,+\infty[$ | $y_\lambda$ | décroît | $0$ |

### Question 1.c

> [!INDICATION]
> Exprimer la dérivée à l’origine en fonction de phi, puis repérer l’origine sur le tableau.

#### Solution

On a $g'_\lambda(0)=1/\lambda-\lambda\ln\lambda=-\lambda\varphi(\lambda)$. Quand $0<\lambda<\alpha$, cette dérivée est positive, donc $0<x_\lambda$. Pour $\lambda=\alpha$ elle s’annule, d’où $x_\lambda=0$. Pour $\lambda>\alpha$ elle est négative et **$x_\lambda<0$**.

### Question 1.d

> [!INDICATION]
> Tout point du domaine fournit un minorant du maximum global.

#### Solution

Comme $-\lambda/2>-\lambda$, on obtient

$$
\boxed{y_\lambda\ge g_\lambda(-\lambda/2)=e^{\lambda^2/2}\ln(\lambda/2).}
$$

### Question 1.e

> [!INDICATION]
> Exprimer l’abscisse du maximum comme une différence, puis appliquer le minorant précédent à son ordonnée.

#### Solution

D’après I.2.c, $x_\lambda=t_\lambda-\lambda\to-\infty$. Le minorant $e^{\lambda^2/2}\ln(\lambda/2)$ tend vers $+\infty$. Donc **$x_\lambda\to-\infty$ et $y_\lambda\to+\infty$**.

### Question 2

> [!INDICATION]
> Évaluer la fonction auxiliaire aux centièmes, puis la fonction g au milieu de l’intervalle conservé.

#### Solution

Les signes de $f_\lambda$ et sa décroissance donnent

| $\lambda$ | Borne gauche et signe de $f_\lambda$ | Borne droite et signe de $f_\lambda$ | $p_\lambda$ |
|---|---|---|---:|
| $1$ | $0{,}76$ et $+0{,}002868$ | $0{,}77$ et $-0{,}006008$ | $76$ |
| $5$ | $-3{,}82$ et $+0{,}019885$ | $-3{,}81$ et $-0{,}029430$ | $-382$ |

Les ordonnées demandées sont **$g_1(0{,}765)=e^{-0{,}765}\ln(1{,}765)\simeq0{,}26438$** et **$g_5(-3{,}815)=e^{19{,}075}\ln(1{,}185)\simeq3{,}26557\times10^7$**.

### Question 3.a

> [!INDICATION]
> Repérer les deux abscisses où le logarithme s’annule et identifier le maximum invisible dans la fenêtre.

#### Solution

$g_1$ s’annule en $0$ et $g_5$ en $-4$. La seconde courbe traverse la fenêtre presque verticalement près de $-4$, puis sort par le haut et y rentre sur sa branche décroissante. Le graphique est limité à $[-5,5]^2$ et utilise la même unité sur les deux axes.

![Courbes de g pour lambda égal à un et à cinq, dans le carré imposé.](figures/famille-1982.svg)

### Question 3.b

> [!INDICATION]
> Éliminer d’abord la zone commune où les deux logarithmes sont de signes contraires.

> [!INDICATION]
> Sur les abscisses positives, multiplier par l’exponentielle convenable pour étudier une différence.

#### Solution

Le domaine commun est $]-1,+\infty[$. Pour $-1<x<0$, $\ln(1+x)<0$ tandis que $\ln(5+x)>0$, et en 0 les ordonnées sont également différentes. Pour $x\ge0$, l’égalité équivaut à $h(x)=0$ avec $h(x)=e^{4x}\ln(x+1)-\ln(x+5)$. On a

$$
h'(x)=4e^{4x}\ln(x+1)+\frac{e^{4x}}{x+1}-\frac1{x+5}>0,
$$

car $e^{4x}\ge1$ et $x+1<x+5$. En outre $h(0)=-\ln5<0$ et $h(x)\to+\infty$ (l’exponentielle domine le logarithme). Par continuité et stricte croissance, **il existe exactement un point commun $P$**.

### Question 3.c

> [!INDICATION]
> Encadrer le zéro de h, puis l’ordonnée par monotonie d’une des deux courbes sur ce court intervalle.

#### Solution

On trouve $h(0{,}40)\simeq-0{,}01984$ et $h(0{,}41)\simeq0{,}08301$, donc $0{,}40<x_P<0{,}41$. Sur cet intervalle $g_1$ est croissante puisque $x_1>0{,}76$. Ainsi $0{,}2255<y_P<0{,}2281$. À $0{,}1$ près, **$P\simeq(0{,}4\,;\,0{,}2)$**.

## Troisième partie

On estime l’intégrale sans chercher une primitive du produit. Le morceau voisin de l’origine portera l’essentiel du reste dans l’encadrement numérique.

### Question 1.a

> [!INDICATION]
> La seule borne impropre est l’infini. Comparer le logarithme à une fonction affine.

#### Solution

Pour $n\ge1$ et $x\ge0$, $0\le\ln(n+x)=\ln n+\ln(1+x/n)\le\ln n+x/n$. L’exponentielle $e^{-nx}$ multipliée par ce majorant affine est intégrable sur $[0,+\infty[$. L’intégrande est continu en 0. **$I_n$ converge pour tout entier $n\ge1$.**

### Question 1.b

> [!INDICATION]
> Intégrer par parties sur une borne finie et faire tendre cette borne vers l’infini.

> [!INDICATION]
> Dans l’intégrale restante, comparer le dénominateur à sa valeur en zéro.

#### Solution

En prenant comme primitive de $e^{-nx}$ la fonction $-e^{-nx}/n$, le terme à la borne supérieure tend vers zéro. Le terme en 0 et l’intégrale restante donnent

$$
I_n=\frac{\ln n}{n}+\int_0^{+\infty}\frac{e^{-nx}}{n(n+x)}\,dx.
$$

Le reste est positif et majoré par $n^{-2}\int_0^{+\infty}e^{-nx}\,dx=n^{-3}$. Donc **$(\ln n)/n\le I_n\le(\ln n)/n+1/n^3$**.

### Question 1.c

> [!INDICATION]
> Restreindre le reste à un intervalle où son dénominateur reste proche de sa valeur initiale.

#### Solution

Le reste étant positif, on peut retenir seulement $[0,n/10]$. Sur cet intervalle on a $n+x\le11n/10$, donc

$$
I_n\ge\frac{\ln n}{n}+\int_0^{n/10}\frac{e^{-nx}}{n(n+x)}\,dx
\ge\boxed{\frac{\ln n}{n}+\frac{10}{11n^3}(1-e^{-n^2/10})}.
$$

### Question 2

> [!INDICATION]
> Prendre une valeur placée à moins d’un millième de chacune des deux bornes obtenues.

#### Solution

Pour $n=5$, les bornes précédentes valent respectivement $\ln(5)/5+10(1-e^{-2{,}5})/(11\times125)\simeq0{,}3285633$ et $\ln(5)/5+1/125\simeq0{,}3298876$. Ainsi **$I'_5=0{,}329$** est à moins de $0{,}001$ de toute valeur de l’encadrement, donc de $I_5$.

## Bilan

L’emplacement du maximum résulte de deux études de signe emboîtées. Dans ce problème, une évaluation en un point peut aussi situer le maximum par rapport à l’origine ou minorer son ordonnée. Pour approcher une intégrale, le choix d’un intervalle court donnant un minorant et d’un majorant valable partout fournit une erreur contrôlée, sans quadrature numérique.

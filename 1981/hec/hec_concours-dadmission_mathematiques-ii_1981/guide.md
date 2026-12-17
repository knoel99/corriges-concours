# HEC Concours d’admission — Mathématiques II 1981 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | xhigh · ultrafast | 04/12/2026 | — |

## Présentation du sujet

Les deux familles de courbes diffèrent par une valeur absolue sous le radical. La première partie demande de suivre un point à tangente horizontale lorsque le paramètre varie. Une symétrie permet ensuite de reprendre l’étude pour la seconde famille et de compter les solutions d’une équation graphique. La troisième partie compare une somme et une intégrale, puis en retrouve l’équivalent à partir de sommes de Riemann. Sur les quatre heures prévues, établir soigneusement les trois cas de signe de $a$ dès le début. Ils serviront pour les deux graphiques.

## Première partie

Pour $f_a(x)=x^2/\sqrt{x-a}$, distinguer la borne exclue, le point de tangente horizontale et les abscisses hors du domaine.

### Question 1

> [!INDICATION]
> Une racine carrée qui figure au dénominateur impose une inégalité stricte.

#### Solution

Il faut $x-a>0$. **Le domaine de $f_a$ est $]a,+\infty[$.**

### Question 2

> [!INDICATION]
> Factoriser la dérivée, puis situer chacune de ses racines par rapport à a.

#### Solution

La dérivation donne $f'_a(x)=x(3x-4a)/(2(x-a)^{3/2})$. Son signe est celui de $x(3x-4a)$. En $+\infty$, $f_a(x)\sim x^{3/2}$. Pour $a\ne0$, $f_a(x)\sim a^2/\sqrt{x-a}$ en $a^+$. Posons $h(a)=16a^{3/2}/(3\sqrt3)$ pour $a>0$.

| Paramètre | Variation à partir de la borne gauche | Puis |
|---|---|---|
| $a<0$ | de $+\infty$ à $0$, décroissante sur $]a,0]$ | de $0$ à $+\infty$, croissante sur $[0,+\infty[$ |
| $a=0$ | $f_0(x)=x^{3/2}$, croissante de $0$ à $+\infty$ sur $]0,+\infty[$ | |
| $a>0$ | de $+\infty$ à $h(a)$, décroissante sur $]a,4a/3]$ | de $h(a)$ à $+\infty$, croissante sur $[4a/3,+\infty[$ |

Pour $a<0$, le zéro $4a/3$ de l’expression de la dérivée est extérieur au domaine. Pour $a>0$, le minimum s’obtient en remplaçant $x$ par $4a/3$ dans $f_a$.

### Question 3

> [!INDICATION]
> Examiner la limite en a, puis le rapport de l’ordonnée à l’abscisse en l’infini.

#### Solution

Pour $a\ne0$, **la droite $x=a$ est asymptote verticale** puisque $f_a(x)\to+\infty$ quand $x\downarrow a$. Si $a=0$, la courbe arrive à l’origine exclue avec limite nulle. En $+\infty$, pour tout $a$, $f_a(x)\to+\infty$ et $f_a(x)/x\sim\sqrt{x}\to+\infty$. **La branche infinie est parabolique de direction verticale.**

### Question 4

> [!INDICATION]
> Mettre le numérateur de la dérivée seconde sous une forme dont le signe se lit directement.

#### Solution

Un nouveau calcul de dérivée donne

$$
f''_a(x)=\frac{3x^2-8ax+8a^2}{4(x-a)^{5/2}}.
$$

Le numérateur s’écrit $3(x-4a/3)^2+8a^2/3$. Pour $a=0$, il vaut $3x^2>0$ sur le domaine. Pour $a\ne0$, il est également strictement positif. **Toutes les courbes sont strictement convexes et n’ont aucun point d’inflexion.**

### Question 5

> [!INDICATION]
> Un même point peut correspondre à plusieurs paramètres. Traiter séparément les deux signes de a.

> [!INDICATION]
> Sur la branche mobile, éliminer a grâce à l’abscisse du minimum.

#### Solution

Tout $a<0$ fournit le point $(0,0)$. Pour $a=0$, la dérivée est positive sur son domaine. Pour $a>0$, le minimum a pour abscisse $x=4a/3>0$, d’où $x-a=x/4$ et $y=2x^{3/2}$. Réciproquement, tout $x>0$ provient du paramètre $a=3x/4$. Le lieu entier est donc

$$
\boxed{\Gamma=\{(x,2x^{3/2})\mid x\ge0\}.}
$$

> [!PIEGE]
> L’origine appartient au lieu grâce aux paramètres négatifs, alors que la courbe du paramètre nul exclut ce point.

### Question 6

> [!INDICATION]
> Placer les minimums avant de tracer les branches convexes.

#### Solution

$\mathcal C_{-1}$ part de son asymptote $x=-1$ et passe par le minimum $(0,0)$. $\mathcal C_0$ est la branche $y=x^{3/2}$ pour $x>0$. $\mathcal C_1$ part de son asymptote $x=1$ et passe par $(4/3,16/(3\sqrt3))$. Les points de tangente horizontale des première et troisième courbes appartiennent à $\Gamma$.

![Courbes de f pour les paramètres moins un, zéro et un et lieu des tangentes horizontales.](figures/courbes-f-1981.svg)

## Deuxième partie

La branche ajoutée par la valeur absolue se déduit d’une courbe déjà étudiée. L’identité de symétrie évite de refaire une dérivation qui dépendrait du côté de la borne.

### Question 1

> [!INDICATION]
> Pour x inférieur à a, comparer la courbe à celle du paramètre opposé après réflexion par rapport à l’axe vertical.

> [!INDICATION]
> Recopier les limites et inverser l’ordre de parcours sur la branche réfléchie.

#### Solution

Le domaine de $g_a(x)=x^2/\sqrt{|x-a|}$ est **$\mathbb R\setminus\{a\}$**. Pour $x>a$, $g_a(x)=f_a(x)$. Pour $x<a$, $g_a(x)=f_{-a}(-x)$. Posons $h(b)=16b^{3/2}/(3\sqrt3)$ pour $b>0$. Les variations ci-dessous sont lues dans le sens des abscisses croissantes.

| Paramètre | Branche $x<a$ | Branche $x>a$ |
|---|---|---|
| $a<0$ | descend de $+\infty$ à $h(-a)$ en $4a/3$, puis remonte à $+\infty$ | descend de $+\infty$ à $0$ en $0$, puis remonte à $+\infty$ |
| $a=0$ | décroît de $+\infty$ à $0$ | croît de $0$ à $+\infty$ |
| $a>0$ | descend de $+\infty$ à $0$ en $0$, puis remonte à $+\infty$ | descend de $+\infty$ à $h(a)$ en $4a/3$, puis remonte à $+\infty$ |

En $a$ il existe une asymptote verticale des deux côtés pour $a\ne0$. Pour $a=0$ le point $(0,0)$ manque à $y=|x|^{3/2}$. En $\pm\infty$, $g_a(x)\sim |x|^{3/2}$, ce qui donne deux branches paraboliques de direction verticale. Chaque branche est strictement convexe par la partie I et la réflexion. **Aucune ne possède de point d’inflexion.** Les courbes de paramètres 1 et $-1$ sont symétriques l’une de l’autre par rapport à l’axe des ordonnées.

![Courbes de g pour les paramètres moins un, zéro et un.](figures/courbes-g-1981.svg)

### Question 2

> [!INDICATION]
> Une horizontale rencontre chaque intervalle de stricte monotonie au plus une fois. Compter une seule fois les minimums.

> [!INDICATION]
> Pour les approximations par défaut, encadrer chaque racine entre deux dixièmes consécutifs sur la bonne branche.

#### Solution

Sur $x<1$, le minimum de $g_1$ est 0, atteint en $x=0$. Sur $x>1$, le minimum est $h=16/(3\sqrt3)$, atteint en $4/3$. Les deux branches divergent à chacune de leurs autres extrémités. Par stricte monotonie de chaque côté des minimums, le nombre de points est

| $\lambda$ | $\lambda<0$ | $\lambda=0$ | $0<\lambda<h$ | $\lambda=h$ | $\lambda>h$ |
|---|---:|---:|---:|---:|---:|
| Nombre | 0 | 1 | 2 | 3 | 4 |

Pour $\lambda>0$, l’équation équivaut à $x^4=\lambda^2|x-1|$. À gauche, on teste le signe de $x^4-\lambda^2(1-x)$, à droite celui de $x^4-\lambda^2(x-1)$. Les changements de signe ou la racine exacte donnent les encadrements suivants.

| Valeur | Encadrements des abscisses |
|---|---|
| $\lambda=1$ | $]-1{,}3,-1{,}2[$ et $]0{,}7,0{,}8[$ |
| $\lambda=4$ | $]-2{,}8,-2{,}7[$, $]0{,}9,1[$, $]1,1{,}1[$ et $x=2$ |

Aux deux intervalles bordés par 1 on évalue le **polynôme** en 1, où il vaut 1. Les abscisses demandées par défaut sont donc **$-1{,}3$ et $0{,}7$ pour $\lambda=1$, puis $-2{,}8$, $0{,}9$, $1{,}0$ et $2{,}0$ pour $\lambda=4$.**

> [!PIEGE]
> Une approximation par défaut d’un nombre négatif utilise l’extrémité la plus négative de l’encadrement. Une approximation de l’abscisse peut être la borne exclue 1 sans que 1 soit elle-même une solution.

## Troisième partie

La comparaison intégrale des sommes donne un premier équivalent. Par une seconde méthode, on retire quelques puissances de $x$ à $f_a(x)$ afin de ramener le reste à une série convergente.

### Question 1

> [!INDICATION]
> Identifier séparément la singularité à la borne finie et la croissance en l’infini.

#### Solution

Pour $a\ne0$, $f_a(t)\sim a^2(t-a)^{-1/2}$ en $a^+$. L’intégrale de cette puissance converge au voisinage de $a$. Pour $a=0$, $f_0(t)=t^{3/2}$ se prolonge continûment en 0. Donc **$\int_a^x f_a(t)\,dt$ converge pour tout $x>a$**. À l’infini, $f_a(t)\sim t^{3/2}$ et est positive, donc **$\int_a^{+\infty} f_a(t)\,dt$ diverge vers $+\infty$**.

### Question 2

> [!INDICATION]
> Développer le facteur qui tend vers 1 après mise en facteur de la puissance dominante.

> [!INDICATION]
> Pour la nature de l’intégrale, examiner le premier terme qui subsiste après la soustraction.

#### Solution

En $+\infty$, le développement de $(1-a/x)^{-1/2}$ donne

$$
f_a(x)=x^{3/2}+\frac a2 x^{1/2}+\frac{3a^2}8x^{-1/2}+O(x^{-3/2}).
$$

Pour que $f_a(x)-\sqrt{x}(\alpha x+\beta)$ tende vers zéro, les coefficients de $x^{3/2}$ et de $x^{1/2}$ doivent s’annuler. Ainsi **$\alpha=1$ et $\beta=a/2$**, et ce choix convient. Pour $a\ne0$, le reste est équivalent à $3a^2/(8\sqrt{x})$, donc son intégrale depuis $A>\max(0,a)$ diverge vers $+\infty$. **Pour $a=0$, le reste est identiquement nul et l’intégrale converge.**

### Question 3

> [!INDICATION]
> Quel terme non intégrable a subsisté à la question précédente ?

#### Solution

Après la nouvelle soustraction, le reste vaut $(3a^2/8-\gamma)x^{-1/2}+O(x^{-3/2})$. Si le coefficient entre parenthèses est non nul, l’équivalence au premier terme entraîne la divergence de l’intégrale avec son signe. S’il est nul, le reste est absolument intégrable car $\int_A^{+\infty}x^{-3/2}\,dx<+\infty$. **L’unique choix est $\gamma=3a^2/8$**, y compris lorsque $a=0$.

### Question 4

> [!INDICATION]
> Translater l’origine à la borne singulière et développer le carré du numérateur.

#### Solution

Pour $t=x-a$, on intègre $t^{3/2}+2at^{1/2}+a^2t^{-1/2}$ entre 0 et $n-a$. Cela donne

$$
\boxed{I_n=\frac25(n-a)^{5/2}+\frac{4a}{3}(n-a)^{3/2}+2a^2(n-a)^{1/2}.}
$$

### Question 5

> [!INDICATION]
> Vérifier le sens de variation utilisé pour intercaler la valeur en k entre deux intégrales de largeur 1.

#### Solution

Comme $N>|4a/3|$, on a $N>a$ et $f_a$ est croissante sur $[N,+\infty[$. En outre, $f_a(k)\sim k^{3/2}$ et ses valeurs sont positives. Ainsi **$S_n=\sum_{k=N+1}^n f_a(k)\to+\infty$**. Pour $N<k\le n$, la croissance donne

$$
\int_{k-1}^k f_a(x)\,dx\ \le f_a(k)\ \le \int_k^{k+1}f_a(x)\,dx.
$$

Par sommation, **$I_n-I_N\le S_n\le I_{n+1}-I_{N+1}$**. La question 4 donne $I_n\sim(2/5)n^{5/2}$, même équivalent pour $I_{n+1}$. On conclut par encadrement que **$S_n\sim(2/5)n^{5/2}$**.

### Question 6

> [!INDICATION]
> Rationaliser la différence entre les deux racines, puis la différence restant au numérateur.

> [!INDICATION]
> Les termes avec deux racines consécutives se somment sans estimation.

#### Solution

Avec $u_k=k^{-1/2}-2(\sqrt{k+1}-\sqrt{k})$, la rationalisation donne

$$
u_k=\frac{\sqrt{k+1}-\sqrt{k}}{\sqrt{k}(\sqrt{k+1}+\sqrt{k})}
=\frac{1}{\sqrt{k}(\sqrt{k+1}+\sqrt{k})^2}.
$$

Ainsi $0<u_k\le1/(4k^{3/2})$, ce qui prouve **la convergence de la série**. Pour $T_n=\sum_{k=1}^n k^{-1/2}$, le télescopage donne **$\sum_{k=1}^n u_k=T_n-2\sqrt{n+1}+2$**. Les sommes de $u_k$ étant bornées, $T_n=2\sqrt{n+1}+O(1)$, donc **$T_n\sim2\sqrt n$**.

### Question 7

> [!INDICATION]
> Faire apparaître le pas de la subdivision et les abscisses k/n.

#### Solution

Les fonctions $x^{3/2}$ et $\sqrt x$ sont continues sur $[0,1]$. Pour leurs sommes de Riemann aux extrémités droites,

$$
\frac{V_n}{n^{5/2}}=\frac1n\sum_{k=1}^n(k/n)^{3/2}\longrightarrow\int_0^1 x^{3/2}\,dx=\boxed{\frac25},
$$

$$
\frac{W_n}{n^{3/2}}=\frac1n\sum_{k=1}^n(k/n)^{1/2}\longrightarrow\int_0^1 \sqrt x\,dx=\boxed{\frac23}.
$$

### Question 8

> [!INDICATION]
> Décomposer le terme de la somme comme à la question 3, puis sommer le reste avec une majoration absolue.

#### Solution

La question 3 donne, en $+\infty$,

$$
f_a(k)=k^{3/2}+\frac a2\sqrt{k}+\frac{3a^2}{8\sqrt{k}}+O(k^{-3/2}).
$$

La somme du reste est bornée, puisque $\sum k^{-3/2}$ converge. L’omission des $N$ premiers termes des trois sommes de puissances change leur combinaison d’une constante. On a donc $S_n=V_n+(a/2)W_n+(3a^2/8)T_n+O(1)$. Or $W_n$ est d’ordre $n^{3/2}$ et $T_n$ d’ordre $\sqrt n$, tandis que $V_n\sim(2/5)n^{5/2}$. **On retrouve $S_n\sim(2/5)n^{5/2}$.**

## Bilan

Une valeur absolue sous un radical conduit ici à réfléchir une branche et à changer le signe du paramètre. Pour compter les intersections, il suffit ensuite de localiser les minimums et de traiter leurs niveaux à part. Les deux méthodes pour l’équivalent de $S_n$ ont des hypothèses différentes. L’encadrement par intégrales utilise la monotonie. La décomposition en sommes de puissances utilise un développement dont le reste, une fois sommé, doit rester sous contrôle.

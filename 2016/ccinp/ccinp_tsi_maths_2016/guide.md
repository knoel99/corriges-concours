# CCINP TSI — Maths 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |

## Présentation du sujet

L’épreuve de mathématiques TSI du 3 mai 2016 dure **quatre heures**, calculatrice autorisée. Les trois problèmes sont indépendants. Le sujet comporte 22 questions numérotées. En isolant les sous-questions lettrées, on obtient les 43 étapes du corrigé. Chaque numéro Q est accompagné du repère imprimé sur le sujet.

- **Problème I, Q1 à Q12, 50 min.** Étudier une fonction, construire des itérés et contrôler leur distance à un point fixe.
- **Problème II, Q13 à Q29, 1 h 40.** Calculer des intégrales, définir un produit scalaire et construire une base orthogonale.
- **Problème III, Q30 à Q43, 1 h 10.** Passer de probabilités conditionnelles à des récurrences sur les moments.

Ce découpage réserve vingt minutes à la lecture et à la relecture. **Les débuts des trois problèmes sont accessibles.** Le deuxième est le plus long. Si la recherche des vecteurs propres en II.9 bloque, on peut reprendre en II.10 avec des polynômes quelconques. Dans le troisième, une erreur sur l’ordre des états se propage vite. Il vaut la peine de vérifier la matrice sur le premier pas.

## Problème I

On part de $u_0\in\left]0,1\right[$ et on itère la fonction $f$ définie par $f(x)=\sqrt{x^2-x+1}$. La courbe de $f$ va permettre de construire les premiers termes. Pour prouver la convergence, on cherchera ensuite à majorer l’erreur à chaque application de la relation $u_{n+1}=f(u_n)$.

**Rappel de cours.** Un intervalle est stable par $f$ si l’image de chacun de ses points appartient encore à cet intervalle. Un point fixe est un réel $\ell$ tel que $f(\ell)=\ell$. Graphiquement, on cherche l’intersection de la courbe avec la première bissectrice.

### Q1

**I.1. a) — Forme canonique**

> [!INDICATION]
> Développer le carré proposé et regrouper les deux termes constants.

#### Solution

On utilise l’identité $(a-b)^2=a^2-2ab+b^2$. Avec $a=x$ et $b=1/2$, le double produit vaut $x$. Ainsi, pour tout réel $x$,

$$
\begin{aligned}
\left(x-\frac12\right)^2+\frac34
&=x^2-x+\frac14+\frac34\\
&=\boxed{x^2-x+1}.
\end{aligned}
$$

**Le radicand est la somme d’un carré et d’une constante strictement positive.** Cette écriture donne une minoration valable sur toute la droite réelle.

### Q2

**I.1. b) — Domaine de définition et existence de la suite**

> [!INDICATION]
> Quelle condition doit vérifier le nombre placé sous une racine carrée réelle ?

> [!INDICATION]
> Une fois le domaine de $f$ établi, vérifier que l’on peut appliquer $f$ au terme obtenu à chaque étape.

#### Solution

Pour tout réel $x$, la quantité $(x-1/2)^2$ est positive ou nulle. D’après Q1,

$$
x^2-x+1\ge\frac34.
$$

La racine carrée de ce nombre est réelle. **La fonction $f$ est définie sur $\mathbb R$.**

À présent, raisonnons par récurrence. Le premier terme est donné dans $]0,1[$. Supposons $u_n$ défini et réel. La propriété précédente permet de calculer $f(u_n)$ et fournit un unique réel $u_{n+1}$. Ainsi **la suite est définie à tout rang**.

### Q3

**I.1. c) — Image du segment**

> [!INDICATION]
> Interpréter la valeur absolue de $x-1/2$ comme une distance. Quels sont les points du segment les plus éloignés du milieu ?

#### Solution

Sur le segment $[0,1]$, la distance au milieu est maximale aux extrémités, où elle vaut $1/2$. En élevant cette distance au carré, on obtient

$$
\left(x-\frac12\right)^2\le\frac14.
$$

On ajoute $3/4$ et on utilise Q1. Le radicand est donc compris entre $3/4$ et $1$. La fonction racine carrée est croissante sur les réels positifs ou nuls, d’où

$$
\boxed{f(x)\in\left[\frac{\sqrt3}{2},1\right]}
$$

Ce segment est contenu dans $[0,1]$. **L’intervalle $[0,1]$ est stable par $f$.**

> [!METHODE]
> Conserver la borne inférieure plus précise donnée par la forme canonique. Elle servira à contrôler un dénominateur en I.2. d).

### Q4

**I.1. d) — Encadrement de tous les termes**

> [!INDICATION]
> Formuler une propriété du terme de rang $n$ à laquelle la stabilité établie en Q3 permet d’appliquer une récurrence.

#### Solution

**Initialisation.** L’hypothèse $u_0\in\left]0,1\right[$ entraîne $u_0\in[0,1]$.

**Hérédité.** Supposons $u_n\in[0,1]$. Par Q3, l’image $f(u_n)$ appartient à ce même segment. Il s’agit exactement de $u_{n+1}$.

Le principe de récurrence donne, pour tout entier naturel $n$,

$$
\boxed{u_n\in[0,1]}
$$

> [!PIEGE]
> La borne inférieure $\sqrt3/2$ obtenue pour les images vaut dès le rang $1$. La valeur initiale est libre dans l’intervalle ouvert et peut être beaucoup plus petite.

### Q5

**I.2. a) — Dérivée et variations**

> [!INDICATION]
> Identifier la fonction intérieure de la composée et vérifier que ses valeurs appartiennent au domaine de dérivabilité de la fonction extérieure.

> [!INDICATION]
> Après dérivation, séparer l’étude du signe du numérateur de celle du dénominateur. Calculer les valeurs de $f$ aux bornes et au point critique.

#### Solution

**Rappel de cours.** Pour $s>0$, la dérivée de $h(s)=\sqrt{s}$ est $h'(s)=1/(2\sqrt{s})$. La règle de la chaîne fait ensuite intervenir la dérivée de la fonction intérieure.

Ici $g(x)=x^2-x+1$ est un polynôme. Q2 assure que ses valeurs sont strictement positives. La composée $f=h\circ g$ est donc dérivable sur $\mathbb R$. Comme $g'(x)=2x-1$, on a

$$
\begin{aligned}
f'(x)&=h'(g(x))g'(x)\\
&=\frac{g'(x)}{2\sqrt{g(x)}}\\
&=\boxed{\frac{2x-1}{2\sqrt{x^2-x+1}}}.
\end{aligned}
$$

Le dénominateur est strictement positif. Le numérateur s’annule en $1/2$ et change de signe de moins à plus. Aux extrémités, le radicand vaut $1$. Au milieu, le carré de Q1 s’annule et il reste $3/4$.

$$
\begin{array}{c|ccccc}
x&0&&1/2&&1\\
\hline
f'(x)&-1/2&-&0&+&1/2\\
\hline
f(x)&1&\searrow&\sqrt3/2&\nearrow&1
\end{array}
$$

**La fonction décroît strictement sur $[0,1/2]$ puis croît strictement sur $[1/2,1]$.**

> [!PIEGE]
> La racine carrée est définie en zéro mais n’y possède pas de dérivée finie. La stricte positivité établie en Q2 justifie à la fois la dérivation et la division par $f(x)$.

### Q6

**I.2. b) — Position par rapport à la bissectrice**

> [!INDICATION]
> Comparer les carrés des deux expressions après avoir examiné leurs signes.

#### Solution

Sur $[0,1]$, les deux quantités comparées sont positives ou nulles. La fonction carré y préserve l’ordre. On calcule

$$
\begin{aligned}
f(x)^2-x^2&=(x^2-x+1)-x^2\\
&=1-x.
\end{aligned}
$$

Le dernier terme est positif ou nul, et il s’annule uniquement lorsque $x=1$. On en déduit

$$
\boxed{f(x)\ge x}
$$

Sur le segment étudié, la courbe reste strictement au-dessus de la première bissectrice jusqu’au point de rencontre $(1,1)$. Appliquée à $x=u_n$, l’inégalité montre aussi que la suite est croissante, même si $f$ décroît sur une partie du segment.

### Q7

**I.2. c) — Tracé de la courbe et construction des premiers termes**

> [!INDICATION]
> Exploiter la forme canonique pour limiter le nombre de points à calculer. Reporter sur le dessin le minimum et les informations de Q6.

> [!INDICATION]
> Une verticale sert à lire une image sur la courbe. Quelle droite permet ensuite de transformer cette ordonnée en abscisse pour l’itération suivante ?

#### Solution

**Tracer la courbe.** Dans le repère orthonormé, une unité représente **10 cm sur chaque axe**. Tracer le carré unité, puis la première bissectrice qui relie l’origine au sommet $(1,1)$. Dans la forme canonique, remplacer $x$ par $1-x$ change le signe de $x-1/2$ et conserve son carré. L’axe de symétrie de la courbe est donc la droite $x=1/2$.

$$
\begin{array}{c|ccccc}
x&0&1/4&1/2&3/4&1\\
\hline
f(x)&1&\sqrt{13}/4&\sqrt3/2&\sqrt{13}/4&1
\end{array}
$$

Le point le plus bas $S(1/2,\sqrt3/2)$ se place à $5$ cm à droite de l’origine et à environ $8{,}66$ cm au-dessus de l’axe des abscisses. La dérivée y est nulle.

Tracer la tangente horizontale d’équation $y=\sqrt3/2$. Dessiner les deux arcs en respectant les variations et les pentes aux extrémités, $-1/2$ au bord gauche et $1/2$ au bord droit. Le seul point commun avec la bissectrice est $(1,1)$.

**Construire les itérés.** Pour cette question uniquement, $u_0=1/4$. Placer le point de départ sur l’axe des abscisses à $2{,}50$ cm de l’origine.

1. Monter verticalement jusqu’à la courbe. Le point atteint, $(u_0,u_1)$, a pour ordonnée $f(u_0)$.
2. Suivre l’horizontale jusqu’à la bissectrice. Le point atteint est $(u_1,u_1)$. Son abscisse fournit le nouveau terme.
3. De là, remonter jusqu’à $(u_1,u_2)$ sur la courbe, puis rejoindre $(u_2,u_2)$ sur la bissectrice. Répéter l’opération et projeter les sommets situés sur la bissectrice sur l’axe des abscisses.

Le détail ci-dessous agrandit verticalement la bande supérieure du carré. Les points dessinent la courbe, les tirets marquent la tangente et les traits obliques suivent la bissectrice.

```text
   y
1,00 ●                                                           ●
     │•                                                         ●
0,98 │ ••                                                     ●─┘
     │   •                                                   •│╱
0,96 │    •                                                 • │╱
     │     ••                                             •●──┘
0,94 │       •                                           • │ ╱
     │        ••                                       ••  │ ╱
0,92 │          ••                                   ••    │╱
     │            ••                               ••      │╱
0,90 │              ●──────────────────────────────────────┘
     │              │ •••                     •••         ╱
0,88 │              │    •••               •••            ╱
     │- - - - - - - │ - - - •••••••●••••••• - - - - - - -╱- - - -
0,86 │              │                                    ╱
     │              │                                   ╱
0,84 │              │                                  ╱
     0             0,25           0,50           0,75            1  x
```

**Vérifier les positions.** Les deux premières substitutions dans la récurrence donnent

$$
\begin{aligned}
u_1&=\sqrt{\frac1{16}-\frac14+1}\\
&=\frac{\sqrt{13}}4,\\
u_2&=\sqrt{\frac{13}{16}-\frac{\sqrt{13}}4+1}\\
&=\frac{\sqrt{29-4\sqrt{13}}}4.
\end{aligned}
$$

Le calcul donne les positions suivantes. Sur le dessin, on reporte les distances $10u_n$ en centimètres.

$$
\begin{array}{c|ccccc}
n&0&1&2&3&4\\
\hline
u_n&0{,}2500&0{,}9014&0{,}9545&0{,}9781&0{,}9892\\
10u_n\ \text{(cm)}&2{,}50&9{,}01&9{,}55&9{,}78&9{,}89
\end{array}
$$

> [!METHODE]
> Le passage par la bissectrice fait le lien entre deux évaluations de $f$. À partir du quatrième terme, les marches deviennent très courtes à l’échelle imposée. Les décimales du tableau proviennent du calcul.

### Q8

**I.2. d) — Majoration de la dérivée**

> [!INDICATION]
> Pour majorer une fraction positive, dans quel sens faut-il encadrer séparément le numérateur et le dénominateur ?

#### Solution

D’après Q5,

$$
\lvert f'(x)\rvert=\frac{\lvert 2x-1\rvert}{2f(x)}.
$$

Pour $x\in[0,1]$, le nombre $2x-1$ appartient à $[-1,1]$. La valeur absolue du numérateur ne dépasse donc pas $1$. D’autre part, Q3 donne

$$
2f(x)\ge\sqrt3.
$$

En divisant le majorant du numérateur par le minorant strictement positif du dénominateur, on obtient

$$
\boxed{\lvert f'(x)\rvert\le\frac1{\sqrt3}}
$$

> [!METHODE]
> Les deux bornes peuvent être atteintes en des points différents. On cherche ici une constante uniforme strictement inférieure à $1$, ce qui dispense de déterminer le maximum exact de la valeur absolue de la dérivée.

### Q9

**I.3. a) — Image de l’extrémité droite**

> [!INDICATION]
> Substituer l’abscisse demandée dans l’expression initiale de $f$.

#### Solution

On obtient $f(1)=\sqrt{1^2-1+1}$, d’où

$$
\boxed{f(1)=1}
$$

Ainsi $1$ est un point fixe. Son intérêt est qu’on peut le comparer à chaque itéré en appliquant la même fonction aux deux nombres.

### Q10

**I.3. b) — Erreur après une itération**

> [!INDICATION]
> Écrire la distance étudiée comme une différence en valeur absolue entre deux images de $f$.

> [!INDICATION]
> Sur quel segment peut-on appliquer l’inégalité des accroissements finis avec le majorant de Q8 ?

#### Solution

**Rappel de cours.** Si $f$ est continue sur un segment et dérivable à l’intérieur avec $\lvert f'\rvert\le M$, alors, pour deux points $a$ et $b$ de ce segment,

$$
\lvert f(b)-f(a)\rvert\le M\lvert b-a\rvert.
$$

D’après Q4, $u_n$ et $1$ appartiennent à $[0,1]$. La dérivabilité sur $\mathbb R$ prouvée en Q5 assure la régularité requise. La borne de Q8 vaut sur tout le segment entre les deux points. Avec Q9 et la relation de récurrence,

$$
\begin{aligned}
\lvert 1-u_{n+1}\rvert&=\lvert f(1)-f(u_n)\rvert\\
&\le\frac1{\sqrt3}\lvert 1-u_n\rvert.
\end{aligned}
$$

**Après un pas, l’erreur vaut au plus $1/\sqrt3$ fois l’erreur précédente.**

### Q11

**I.3. c) — Erreur en fonction du rang**

> [!INDICATION]
> Noter $e_n$ la distance à $1$. Écrire l’estimation de Q10 pour deux pas successifs avant de proposer une récurrence.

#### Solution

Posons $e_n=\lvert1-u_n\rvert$ et $q=1/\sqrt3$. Les deux premières applications de Q10 donnent $e_1\le q e_0$, puis $e_2\le q^2e_0$.

Au rang zéro, $e_0=q^0e_0$. Si $e_n\le q^ne_0$, on peut multiplier cette inégalité par $q$ sans en changer le sens, puisque $q>0$. En appliquant Q10, on obtient

$$
\begin{aligned}
e_{n+1}&\le q e_n\\
&\le q^{n+1}e_0.
\end{aligned}
$$

D’où, par récurrence,

$$
\boxed{\lvert 1-u_n\rvert\le\left(\frac1{\sqrt3}\right)^n\lvert 1-u_0\rvert}
$$

### Q12

**I.3. d) — Limite de la suite**

> [!INDICATION]
> Étudier la limite du majorant de la distance. Revenir ensuite à la définition de la convergence d’une suite réelle.

#### Solution

Le réel $q=1/\sqrt3$ est strictement compris entre $0$ et $1$. La suite géométrique de terme général $q^n$ tend donc vers zéro. La distance initiale étant constante, le majorant de Q11 tend lui aussi vers zéro.

La distance $\lvert1-u_n\rvert$ est positive ou nulle. Par encadrement, elle tend vers zéro. Cela signifie exactement que

$$
\boxed{\lim_{n\to+\infty}u_n=1}
$$

> [!PIEGE]
> Résoudre l’équation de point fixe permet de trouver une limite possible. Ici, c’est l’estimation de l’erreur qui prouve l’existence de la limite.

## Problème II — Étude d’une intégrale

Le but est de calculer, pour chaque entier naturel $n$,

$$
I_n=\int_0^{+\infty}t^n e^{-t}\,\mathrm dt.
$$

**Rappel de cours.** Quand la fonction à intégrer est continue sur $[0,+\infty[$, la convergence de l’intégrale signifie que les intégrales sur $[0,A]$ ont une limite finie quand $A$ tend vers $+\infty$. Ici la continuité en zéro est acquise, le seul point à examiner est la borne infinie.

### Q13

**II.1. — Initialisation**

> [!INDICATION]
> Calculer avec une borne supérieure finie, puis faire tendre cette borne vers l’infini.

#### Solution

Une primitive de $t\mapsto e^{-t}$ est $t\mapsto-e^{-t}$. Pour $A>0$,

$$
\begin{aligned}
\int_0^A e^{-t}\,\mathrm dt
&=\left[-e^{-t}\right]_0^A\\
&=1-e^{-A}.
\end{aligned}
$$

Comme $e^{-A}$ tend vers zéro en $+\infty$, cette expression a une limite finie. L’intégrale converge et

$$
\boxed{I_0=1}
$$

### Q14

**II.2. a) — Comparaison de deux intégrales tronquées**

> [!INDICATION]
> Choisir dans le produit le facteur dont la dérivation abaisse l’indice d’une unité.

> [!INDICATION]
> Vérifier le signe de la primitive de l’autre facteur. Calculer les deux valeurs du terme de bord.

#### Solution

Fixons $n\in\mathbb N$ et $A>0$. Sur $[0,A]$, on choisit les fonctions de classe $\mathcal C^1$ suivantes pour l’intégration par parties.

$$
\begin{aligned}
u(t)&=t^{n+1},\\
u'(t)&=(n+1)t^n,\\
v(t)&=-e^{-t},\\
v'(t)&=e^{-t}.
\end{aligned}
$$

L’intégrande est $uv'$. La formule d’intégration par parties fait intervenir le produit $uv$ aux bornes puis l’intégrale de $u'v$ avec un signe moins.

$$
\begin{aligned}
\int_0^A t^{n+1}e^{-t}\,\mathrm dt
&=\left[-t^{n+1}e^{-t}\right]_0^A+(n+1)\int_0^A t^n e^{-t}\,\mathrm dt\\
&=\boxed{-A^{n+1}e^{-A}+(n+1)\int_0^A t^n e^{-t}\,\mathrm dt}.
\end{aligned}
$$

Le terme à l’origine est nul puisque $n+1$ est strictement positif.

> [!METHODE]
> Calculer sur un segment permet de conserver une égalité entre nombres réels avant d’avoir établi la convergence au rang $n+1$.

### Q15

**II.2. b) — Limite du terme de bord**

> [!INDICATION]
> Passer l’exponentielle au dénominateur et préciser quelle grandeur est fixée quand $A$ varie.

#### Solution

L’entier $n$ est fixé. On écrit

$$
A^{n+1}e^{-A}=\frac{A^{n+1}}{e^A}.
$$

Par le théorème des croissances comparées, toute puissance fixée de $A$ est négligeable devant $e^A$ lorsque $A$ tend vers $+\infty$. Par conséquent,

$$
\boxed{\lim_{A\to+\infty}A^{n+1}e^{-A}=0}
$$

### Q16

**II.2. c) — Passage à la limite**

> [!INDICATION]
> Examiner séparément les deux termes du membre de droite de Q14. Lequel fait intervenir l’hypothèse de convergence ?

#### Solution

Pour $k$ entier naturel, posons $J_k(A)=\int_0^A t^ke^{-t}\,\mathrm dt$. L’hypothèse de II.2 dit que $J_n(A)$ tend vers le nombre réel $I_n$. Q14 donne

$$
J_{n+1}(A)=-A^{n+1}e^{-A}+(n+1)J_n(A).
$$

Le premier terme tend vers zéro par Q15 et le second tend vers $(n+1)I_n$. Ainsi $J_{n+1}(A)$ possède une limite finie. **L’intégrale $I_{n+1}$ converge** et

$$
\boxed{I_{n+1}=(n+1)I_n}
$$

### Q17

**II.3. — Formule pour tout entier naturel**

> [!INDICATION]
> Inclure dans la propriété à démontrer par récurrence à la fois l’existence de l’intégrale et sa valeur.

#### Solution

Au rang zéro, Q13 donne la convergence et la valeur $1$, qui est bien $0!$.

Supposons $I_n$ convergente et de valeur $n!$. Q16 assure la convergence de $I_{n+1}$ et donne

$$
\begin{aligned}
I_{n+1}&=(n+1)n!\\
&=(n+1)!.
\end{aligned}
$$

La récurrence est établie. Pour tout entier naturel $n$,

$$
\boxed{\int_0^{+\infty}t^n e^{-t}\,\mathrm dt=n!}
$$

## Problème II — Étude d’un produit scalaire

On travaille dans $E=\mathbb R_3[X]$, l’espace des polynômes réels de degré au plus trois. La forme proposée pour $P$ et $Q$ dans $E$ est

$$
\langle P,Q\rangle=\int_0^{+\infty}P(t)Q(t)e^{-t}\,\mathrm dt.
$$

**Rappel de cours.** Sur un espace vectoriel réel, un produit scalaire est une forme bilinéaire symétrique définie positive. Ici, la première étape consiste à vérifier que l’expression a un sens pour chaque couple de polynômes.

### Q18

**II.4. — Convergence pour un produit de polynômes**

> [!INDICATION]
> Développer $PQ$ dans la base des monômes en tenant compte de son degré maximal. Reconnaître les intégrales de Q17.

#### Solution

Le degré d’un produit de polynômes non nuls est la somme des degrés. On peut donc écrire $PQ=c_0+c_1X+\cdots+c_6X^6$, avec des coefficients éventuellement nuls. Alors, pour $t\ge0$,

$$
\lvert P(t)Q(t)\rvert e^{-t}\le\lvert c_0\rvert e^{-t}+\cdots+\lvert c_6\rvert t^6e^{-t}.
$$

Chacun des sept termes a une intégrale finie par Q17. Par comparaison, **l’intégrale converge absolument**. La linéarité donne en outre

$$
\langle P,Q\rangle=c_0\,0!+c_1\,1!+\cdots+c_6\,6!.
$$

### Q19

**II.5. — Vérification des axiomes**

> [!INDICATION]
> Commencer par les propriétés algébriques. Pour la positivité, particulariser le couple de polynômes.

> [!INDICATION]
> Si un intégrande continu positif ou nul prend une valeur strictement positive en un point, que peut-on dire de son intégrale sur un petit intervalle autour de ce point ?

#### Solution

**Bilinéarité et symétrie.** Pour des polynômes $P,R,Q$ de $E$ et des réels $\lambda,\mu$, la distributivité et la linéarité de l’intégrale donnent

$$
\langle\lambda P+\mu R,Q\rangle=\lambda\langle P,Q\rangle+\mu\langle R,Q\rangle.
$$

La commutativité du produit assure la symétrie. Celle-ci entraîne aussi la linéarité en la seconde variable.

**Positivité.** L’intégrande $P(t)^2e^{-t}$ est positif ou nul, donc $\langle P,P\rangle\ge0$.

**Cas d’égalité.** Supposons $\langle P,P\rangle=0$. Si l’intégrande valait $c>0$ en un point, il serait au moins égal à $c/2$ sur un intervalle de longueur strictement positive par continuité. L’intégrale totale serait strictement positive, ce qui est impossible.

Ainsi $P(t)^2e^{-t}$ s’annule partout sur $[0,+\infty[$. Le poids exponentiel est strictement positif, donc $P$ s’annule sur toute la demi-droite. Un polynôme non nul n’ayant qu’un nombre fini de racines, $P$ est nul.

**L’application est un produit scalaire sur $E$.**

> [!PIEGE]
> Une intégrale nulle peut provenir de compensations de signes. Ici, la positivité et la continuité jouent toutes les deux un rôle dans le cas d’égalité.

## Problème II — Construction d’une base orthogonale

L’application $\Phi$ est donnée par $\Phi(P)=XP''+(1-X)P'$. On va d’abord la représenter dans la base canonique $\mathcal B_c=(1,X,X^2,X^3)$. Pour justifier l’orthogonalité, on reviendra ensuite à la définition intégrale du produit scalaire.

### Q20

**II.6. — Nature de l’application $\Phi$**

> [!INDICATION]
> Vérifier séparément la linéarité de la formule et l’appartenance de ses valeurs à l’espace de départ.

#### Solution

La dérivation est linéaire, tout comme la multiplication par un polynôme fixé. En prenant des composées et une somme, on en déduit la linéarité de $\Phi$. Pour deux polynômes $P,Q$ et deux réels $a,b$, on a donc

$$
\Phi(aP+bQ)=a\Phi(P)+b\Phi(Q).
$$

Pour $P\in E$, la dérivée première appartient à $\mathbb R_2[X]$ et la dérivée seconde à $\mathbb R_1[X]$. Multiplier par un polynôme de degré un augmente le degré d’au plus une unité.

Ainsi $XP''$ est de degré au plus deux et $(1-X)P'$ de degré au plus trois, les termes nuls étant admis.

La somme appartient bien à $E$. **L’application $\Phi$ est un endomorphisme de $E$.**

### Q21

**II.7. — Matrice dans la base canonique**

> [!INDICATION]
> Calculer à part l’image de la constante. Pour les autres monômes, regrouper les termes de même degré.

> [!INDICATION]
> La colonne de rang $j$ contient les coordonnées de l’image du $j$-ième vecteur de la base, dans l’ordre des puissances croissantes.

#### Solution

On a $\Phi(1)=0$. Pour $k\in\{1,2,3\}$, le terme $X(X^k)''$ vaut $k(k-1)X^{k-1}$. Lorsque $k=1$, cette expression est bien nulle, comme la dérivée seconde du monôme de degré un. Donc

$$
\begin{aligned}
\Phi(X^k)&=k(k-1)X^{k-1}+k(1-X)X^{k-1}\\
&=\bigl(k(k-1)+k\bigr)X^{k-1}-kX^k\\
&=k^2X^{k-1}-kX^k.
\end{aligned}
$$

Les quatre images sont donc

$$
\begin{aligned}
\Phi(1)&=0,\\
\Phi(X)&=1-X,\\
\Phi(X^2)&=4X-2X^2,\\
\Phi(X^3)&=9X^2-3X^3.
\end{aligned}
$$

En particulier, le coefficient de $X^2$ dans l’image de $X^3$ est $9$. Il occupe la troisième ligne de la quatrième colonne. On obtient

$$
\boxed{\operatorname{Mat}_{\mathcal B_c}(\Phi)=
\begin{pmatrix}
0&1&0&0\\
0&-1&4&0\\
0&0&-2&9\\
0&0&0&-3
\end{pmatrix}}
$$

### Q22

**II.8. — Spectre et diagonalisation**

> [!INDICATION]
> Utiliser la forme de la matrice pour calculer le polynôme caractéristique. Comparer le nombre de racines distinctes à la dimension de $E$.

#### Solution

Notons $M$ la matrice obtenue en Q21. Le déterminant d’une matrice triangulaire est le produit de ses éléments diagonaux. En appliquant cette règle à $\lambda I_4-M$, on trouve

$$
\begin{aligned}
\chi_{\Phi}(\lambda)&=\det(\lambda I_4-M)\\
&=\lambda(\lambda+1)(\lambda+2)(\lambda+3).
\end{aligned}
$$

Ainsi

$$
\boxed{\operatorname{Sp}(\Phi)=\{0,-1,-2,-3\}}
$$

**Rappel de cours.** Des vecteurs propres associés à des valeurs propres deux à deux distinctes forment une famille libre. En choisissant un vecteur pour chacune des quatre valeurs propres, on obtient une famille libre de quatre vecteurs dans $E$, de dimension quatre. C’est une base de vecteurs propres. **L’endomorphisme est donc diagonalisable sur $\mathbb R$.**

### Q23

**II.9. — Polynômes propres unitaires**

> [!INDICATION]
> Si un polynôme est unitaire de degré $m$, comparer les coefficients de $X^m$ dans $\Phi(P)$ et dans $-kP$.

> [!INDICATION]
> Une fois le degré connu, fixer le coefficient dominant et déterminer les autres en commençant par les puissances les plus élevées.

#### Solution

**Détermination du degré.** Un polynôme unitaire a pour coefficient dominant $1$. Pour un tel polynôme de degré $m$, aucun terme de degré inférieur ne peut produire de terme en $X^m$ dans l’image par $\Phi$.

D’après Q21, le coefficient de $X^m$ dans cette image vaut $-m$. C’est aussi vrai pour $m=0$.

Dans $-kP$, ce même coefficient vaut $-k$. L’équation propre impose donc $m=k$.

**Valeur propre $0$.** Le seul polynôme constant unitaire est $1$ et son image est nulle.

$$
\boxed{P_0=1}
$$

**Valeur propre $-1$.** Posons $P_1=X+a$. La constante disparaît à la dérivation, donc $\Phi(P_1)=1-X$. L’identification avec $-X-a$ donne $1=-a$. Ainsi

$$
\boxed{P_1=X-1}
$$

**Valeur propre $-2$.** Posons $P_2=X^2+aX+b$. Par linéarité,

$$
\begin{aligned}
\Phi(P_2)&=4X-2X^2+a(1-X)\\
&=-2X^2+(4-a)X+a.
\end{aligned}
$$

Le terme de degré deux coïncide déjà avec celui de $-2P_2$. Pour le terme de degré un et le terme constant, il reste

$$
\begin{aligned}
4-a&=-2a,\\
a&=-2b.
\end{aligned}
$$

La première équation donne $a=-4$ et la seconde $b=2$. Finalement,

$$
\boxed{P_2=X^2-4X+2}
$$

L’énoncé ne demande pas de calculer $P_3$. Q22 assure l’existence d’un vecteur propre pour $-3$. Il suffit de le diviser par son coefficient dominant pour obtenir le polynôme unitaire souhaité.

> [!PIEGE]
> « Unitaire » pour un polynôme concerne son coefficient dominant. Un vecteur de norme unitaire doit, lui, avoir une norme égale à $1$ pour le produit scalaire choisi.

### Q24

**II.10. a) — Dérivée d’un produit**

> [!INDICATION]
> Dériver les trois facteurs de la nouvelle fonction $f$ et regrouper les contributions contenant $P'$.

#### Solution

Ici $f(t)=tP'(t)e^{-t}$. Chaque facteur est la restriction à $[0,+\infty[$ d’une fonction de classe $\mathcal C^1$ sur $\mathbb R$. C’est donc aussi le cas du produit, y compris à l’origine.

Pour $t\ge 0$,

$$
\begin{aligned}
f'(t)&=P'(t)e^{-t}+tP''(t)e^{-t}-tP'(t)e^{-t}\\
&=\bigl(tP''(t)+(1-t)P'(t)\bigr)e^{-t}\\
&=\boxed{\Phi(P)(t)e^{-t}}.
\end{aligned}
$$

Le coefficient $1-t$ provient de la dérivation du facteur $t$ et de celle du facteur exponentiel.

### Q25

**II.10. b) — Réécriture du produit scalaire**

> [!INDICATION]
> Écrire le produit scalaire en remplaçant son premier argument par $\Phi(P)$. Repérer dans l’intégrande l’ensemble des facteurs déjà regroupés en Q24.

#### Solution

Puisque $\Phi(P)$ et $Q$ appartiennent à $E$, leur produit scalaire est bien défini par Q18. Q24 permet d’écrire

$$
\begin{aligned}
\langle\Phi(P),Q\rangle
&=\int_0^{+\infty}\Phi(P)(t)Q(t)e^{-t}\,\mathrm dt\\
&=\boxed{\int_0^{+\infty} f'(t)Q(t)\,\mathrm dt}.
\end{aligned}
$$

Le poids exponentiel est inclus dans la dérivée $f'$. La convergence de cette dernière intégrale résulte donc directement de l’égalité des intégrandes.

### Q26

**II.10. c) — Intégration par parties**

> [!INDICATION]
> Intégrer sur $[0,A]$ en choisissant la primitive fournie par Q24. Examiner les deux bornes séparément.

> [!INDICATION]
> Repérer le polynôme qui multiplie l’exponentielle dans l’intégrale restante. Revenir à II.3 pour justifier sa convergence.

#### Solution

Fixons $A>0$. Les fonctions $f$ et $Q$ sont de classe $\mathcal C^1$ sur le segment d’intégration.

Une intégration par parties sur $[0,A]$ transfère la dérivation de $f$ vers $Q$.

$$
\begin{aligned}
\int_0^A f'(t)Q(t)\,\mathrm dt
&=\left[f(t)Q(t)\right]_0^A-\int_0^A f(t)Q'(t)\,\mathrm dt\\
&=AP'(A)Q(A)e^{-A}-\int_0^A tP'(t)Q'(t)e^{-t}\,\mathrm dt.
\end{aligned}
$$

À la borne inférieure, le facteur $t$ annule le produit $f(t)Q(t)$. À la borne supérieure, $AP'(A)Q(A)$ est polynomial en $A$. Les croissances comparées de Q15 s’appliquent à chacun de ses monômes, donc le terme de bord tend vers zéro.

Enfin, $XP'Q'$ est de degré au plus cinq. La convergence de l’intégrale restante résulte de Q17 par linéarité. Le passage à la limite et Q25 donnent

$$
\boxed{\langle\Phi(P),Q\rangle=-\int_0^{+\infty}tP'(t)Q'(t)e^{-t}\,\mathrm dt}
$$

> [!METHODE]
> On peut vérifier le signe en choisissant le monôme $X$ pour les deux polynômes. Le membre de droite vaut alors $-I_1$. Le membre de gauche vaut $I_1-I_2$ d’après Q21. Les deux donnent bien $-1$.

### Q27

**II.10. d) — Échange des polynômes**

> [!INDICATION]
> Comparer la formule de Q26 à celle obtenue en permutant $P$ et $Q$. Utiliser ensuite une propriété du produit scalaire.

#### Solution

La multiplication des dérivées $P'(t)$ et $Q'(t)$ est commutative. L’intégrale de Q26 est donc inchangée par permutation, ce qui donne

$$
\langle\Phi(P),Q\rangle=\langle\Phi(Q),P\rangle.
$$

On échange maintenant les deux arguments du produit scalaire de droite grâce à sa symétrie. Il vient

$$
\boxed{\langle\Phi(P),Q\rangle=\langle P,\Phi(Q)\rangle}
$$

**On peut donc faire passer $\Phi$ du premier argument du produit scalaire au second.**

> [!PIEGE]
> Le produit scalaire du sujet diffère du produit scalaire usuel des colonnes de coefficients. Par exemple, pour les polynômes $1$ et $X$, le calcul intégral donne $\langle 1,X\rangle=1$. Le produit scalaire usuel de leurs colonnes de coefficients donnerait zéro.

### Q28

**II.11. — Orthogonalité des vecteurs propres**

> [!INDICATION]
> Remplacer les deux images par $\Phi$ dans l’égalité de Q27. Extraire les scalaires de chaque côté avant de regrouper les termes.

#### Solution

Fixons deux indices distincts $i$ et $j$ dans $\{0,1,2,3\}$. En utilisant d’abord l’équation propre pour $P_i$, puis Q27 et enfin l’équation propre pour $P_j$, il vient

$$
\begin{aligned}
-i\langle P_i,P_j\rangle&=\langle\Phi(P_i),P_j\rangle\\
&=\langle P_i,\Phi(P_j)\rangle\\
&=-j\langle P_i,P_j\rangle.
\end{aligned}
$$

En regroupant,

$$
(i-j)\langle P_i,P_j\rangle=0.
$$

Comme $i\ne j$, on peut diviser par $i-j$. L’orthogonalité cherchée s’écrit donc

$$
\boxed{\langle P_i,P_j\rangle=0}
$$

### Q29

**II.12. — Obtention d’une base**

> [!INDICATION]
> Partir d’une relation linéaire nulle et chercher à isoler un coefficient en utilisant l’orthogonalité. Comparer ensuite le nombre de vecteurs à la dimension de l’espace.

#### Solution

Les polynômes propres sont tous non nuls. Par Q28, ils sont deux à deux orthogonaux. Supposons que

$$
\lambda_0P_0+\lambda_1P_1+\lambda_2P_2+\lambda_3P_3=0.
$$

Prenons le produit scalaire avec un $P_j$ fixé. Les trois termes d’indice différent de $j$ s’annulent. Il reste

$$
\lambda_j\langle P_j,P_j\rangle=0.
$$

Le second facteur est strictement positif d’après Q19. On en déduit que $\lambda_j=0$ pour chacun des quatre indices. La famille est libre, et l’espace $E$ est de dimension quatre.

**La famille $(P_0,P_1,P_2,P_3)$ est donc une base orthogonale de $\mathbb R_3[X]$.** La preuve s’applique à $P_3$ sans qu’il soit nécessaire de calculer ses coefficients.

## Problème III — Mise en place du problème

On suit deux ampoules indépendantes, toutes deux allumées à l’instant initial. À chaque pas, chacune des ampoules allumées grille avec probabilité $1/2$. Une ampoule grillée le reste. La variable $X_n$ compte les ampoules allumées à l’instant $n$.

On écrira $p_{n,j}=\mathbb P(X_n=j)$. L’énoncé range les trois probabilités dans un vecteur colonne, toujours dans le même ordre,

$$
U_n=\begin{pmatrix}p_{n,0}\\p_{n,1}\\p_{n,2}\end{pmatrix}.
$$

**Rappel de cours.** Pour un événement $B$ de probabilité strictement positive, la probabilité conditionnelle de $C$ sachant $B$ est

$$
\mathbb P_B(C)=\frac{\mathbb P(C\cap B)}{\mathbb P(B)}.
$$

### Q30

**III.1. — Loi initiale, espérance et variance**

> [!INDICATION]
> À l’instant initial, le nombre d’ampoules allumées comporte-t-il encore une part d’incertitude ?

#### Solution

À l’instant zéro, les deux ampoules sont allumées à coup sûr. Les états $0$ et $1$ ont probabilité nulle. Toute la masse est sur l’état $2$. Ainsi

$$
\boxed{U_0=\begin{pmatrix}0\\0\\1\end{pmatrix}}
$$

L’espérance d’une variable constante est cette constante. L’écart à la moyenne est identiquement nul, donc son carré aussi. On obtient

$$
\begin{aligned}
\mathbb E(X_0)&=\boxed{2},\\
V(X_0)&=\boxed{0}.
\end{aligned}
$$

### Q31

**III.2. — Départ avec deux ampoules allumées**

> [!INDICATION]
> Distinguer les deux ampoules, par exemple en les nommant A et B. Énumérer les issues du prochain pas.

> [!INDICATION]
> À quel moment faut-il multiplier les probabilités ? À quel moment faut-il les ajouter ?

#### Solution

Notons $a_{ij}$ la probabilité d’aller de l’état $j$ à l’état $i$ en un pas. Si $p_{n,j}>0$, c’est la probabilité conditionnelle $\mathbb P_{(X_n=j)}(X_{n+1}=i)$.

L’état $2$ est possible à tout rang, puisqu’il suffit que les deux ampoules restent allumées à chaque pas jusqu’au rang considéré. Sachant qu’elles sont encore allumées, le maintien des deux au pas suivant est une intersection d’événements indépendants. Donc

$$
\begin{aligned}
a_{22}&=\frac12\times\frac12\\
&=\boxed{\frac14}.
\end{aligned}
$$

Pour conserver une seule ampoule, soit A reste allumée et B grille, soit A grille et B reste allumée. Ces deux cas sont incompatibles, chacun de probabilité $1/4$. Ainsi

$$
\begin{aligned}
a_{12}&=\frac14+\frac14\\
&=\boxed{\frac12}.
\end{aligned}
$$

### Q32

**III.3. — Sept autres probabilités conditionnelles**

> [!INDICATION]
> Pour chaque état de départ, repérer d’abord les arrivées impossibles. Vérifier ensuite que les probabilités des trois arrivées ont pour somme $1$.

#### Solution

Les **sept autres probabilités de transition** sont données ci-dessous. L’arrivée $i$ se lit en ligne et le départ $j$ en colonne. Les tirets renvoient à Q31.

$$
\begin{array}{c|ccc}
i\backslash j&0&1&2\\
\hline
0&1&1/2&1/4\\
1&0&1/2&\text{—}\\
2&0&0&\text{—}
\end{array}
$$

Ces valeurs sont des probabilités conditionnelles pour tout $n\ge1$. Au rang zéro, les états de départ $0$ et $1$ sont impossibles. Les valeurs correspondantes décrivent la règle de transition, le conditionnement sur ces événements de probabilité nulle étant indéfini.

> [!PIEGE]
> Il faut distinguer l’ensemble des trois états du modèle et les valeurs effectivement possibles à un instant donné. Dès le rang $1$, chaque état est possible. Pour le voir au rang $n$ positif, on peut garder les deux ampoules allumées jusqu’au rang $n-1$, puis envisager les trois issues du dernier pas.

### Q33

**III.4. — Formule des probabilités totales et matrice de transition**

> [!INDICATION]
> Fixer l’état d’arrivée et décomposer l’événement suivant les trois valeurs possibles à l’instant précédent.

> [!INDICATION]
> Dans le produit d’une matrice par $U_n$, à quelle place doit figurer le coefficient de $p_{n,2}$ dans la probabilité d’arrivée à l’état $1$ ?

#### Solution

Les événements correspondant aux différentes valeurs de $X_n$ forment une partition si l’on conserve les états possibles. Pour une arrivée dans l’état $i$, on multiplie la probabilité de chaque départ par la probabilité de transition correspondante, puis on somme.

$$
p_{n+1,i}=a_{i0}p_{n,0}+a_{i1}p_{n,1}+a_{i2}p_{n,2}.
$$

Au rang zéro, cette écriture ne conserve effectivement que le départ de $2$, les deux premiers termes ayant un facteur nul.

Pour arriver à une ampoule, on peut partir d’une seule ampoule qui reste allumée ou de deux dont une grille. D’après Q31 et Q32,

$$
\boxed{p_{n+1,1}=0\,p_{n,0}+\frac12p_{n,1}+\frac12p_{n,2}}
$$

Pour arriver à zéro, toutes les ampoules encore allumées doivent griller. Pour arriver à deux, il faut être parti de deux et les avoir conservées. On a donc

$$
\begin{aligned}
p_{n+1,0}&=p_{n,0}+\frac12p_{n,1}+\frac14p_{n,2},\\
p_{n+1,2}&=\frac14p_{n,2}.
\end{aligned}
$$

Les coefficients d’une même arrivée forment une ligne de la matrice. Ceux d’un même départ forment une colonne. Dans l’ordre $0,1,2$, on obtient

$$
A=\begin{pmatrix}
1&1/2&1/4\\
0&1/2&1/2\\
0&0&1/4
\end{pmatrix}
$$

et, pour tout entier $n\ge0$,

$$
\boxed{U_{n+1}=AU_n}
$$

> [!METHODE]
> Vérifier les sommes par colonne, toutes égales à $1$. Pour contrôler l’ordre des états, multiplier aussi par $U_0$. Le produit sélectionne la dernière colonne de $A$, qui doit redonner la répartition au premier instant.

## Problème III — Espérance et variance des $X_n$

L’objectif est de calculer les moments sans déterminer la loi de $X_n$ à chaque instant. Les deux matrices lignes données dans le sujet sont

$$
\begin{aligned}
L_1&=\begin{pmatrix}0&1&2\end{pmatrix},\\
L_2&=\begin{pmatrix}0&1&4\end{pmatrix}.
\end{aligned}
$$

**Rappel de cours.** La formule de transfert donne l’espérance d’une fonction $g$ d’une variable aléatoire finie en pondérant les valeurs de $g$ par les probabilités correspondantes. Dans notre notation,

$$
\mathbb E\bigl(g(X_n)\bigr)=g(0)p_{n,0}+g(1)p_{n,1}+g(2)p_{n,2}.
$$

### Q34

**III.5. a) — Calcul de l’espérance**

> [!INDICATION]
> Écrire la somme définissant l’espérance dans l’ordre des coordonnées de $U_n$. Reconnaître un produit ligne-colonne.

#### Solution

Le nombre d’ampoules allumées prend ses valeurs parmi $0$, $1$ et $2$. En appliquant le rappel précédent à la fonction identité, on obtient

$$
\begin{aligned}
\mathbb E(X_n)&=0\,p_{n,0}+p_{n,1}+2p_{n,2}\\
&=\boxed{L_1U_n}.
\end{aligned}
$$

Le produit d’une ligne à trois coefficients par une colonne à trois composantes fournit bien un scalaire.

### Q35

**III.5. b) — Évolution de l’espérance**

> [!INDICATION]
> Multiplier $L_1$ par chaque colonne de $A$. Comparer les coordonnées du résultat à celles de $L_1$.

> [!INDICATION]
> Dans le calcul de l’espérance au rang suivant, remplacer $U_{n+1}$ en utilisant Q33 puis regrouper les deux premiers facteurs.

#### Solution

Multiplier $A$ à gauche par $L_1$ revient à prendre sa deuxième ligne et à lui ajouter deux fois sa troisième ligne. On trouve

$$
\begin{aligned}
L_1A&=\begin{pmatrix}0&1/2&1/2+2\times1/4\end{pmatrix}\\
&=\begin{pmatrix}0&1/2&1\end{pmatrix}\\
&=\boxed{\frac12 L_1}.
\end{aligned}
$$

D’après Q34 puis Q33, l’associativité du produit matriciel donne

$$
\begin{aligned}
\mathbb E(X_{n+1})&=L_1U_{n+1}\\
&=(L_1A)U_n\\
&=\frac12L_1U_n\\
&=\boxed{\frac12\mathbb E(X_n)}.
\end{aligned}
$$

### Q36

**III.5. c) — Espérance à l’instant $n$**

> [!INDICATION]
> Identifier le type de récurrence de Q35. Bien repérer le rang auquel la valeur initiale est donnée.

#### Solution

Les espérances forment une suite géométrique de raison $1/2$ dont la valeur au rang zéro est $2$ d’après Q30. En $n$ pas,

$$
\begin{aligned}
\mathbb E(X_n)&=2\left(\frac12\right)^n\\
&=\boxed{2^{1-n}}.
\end{aligned}
$$

À l’instant $1$, on trouve une ampoule allumée en moyenne. Ce nombre est compatible avec la dernière colonne de la matrice de Q33.

### Q37

**III.6. a) — Calcul du moment d’ordre 2**

> [!INDICATION]
> Choisir la fonction à utiliser dans la formule de transfert. Les probabilités sont-elles modifiées par ce choix ?

#### Solution

Notons $m_n=\mathbb E(X_n^2)$. Les trois états possibles ont pour carrés respectifs $0$, $1$ et $4$. La formule de transfert donne

$$
\begin{aligned}
m_n&=0^2p_{n,0}+1^2p_{n,1}+2^2p_{n,2}\\
&=p_{n,1}+4p_{n,2}\\
&=\boxed{L_2U_n}.
\end{aligned}
$$

> [!PIEGE]
> Dans le moment d’ordre deux, on élève au carré chaque valeur de la variable avant d’en faire la moyenne. Dans le carré de l’espérance, le carré intervient après la moyenne.

### Q38

**III.6. b) — Décomposition de la ligne $L_2A$**

> [!INDICATION]
> Refaire le produit de Q35 avec les nouveaux coefficients. Écrire séparément la ligne $\alpha L_1+\beta L_2$.

> [!INDICATION]
> Une des trois coordonnées ne fournit aucune contrainte. Identifier les deux autres et résoudre le système obtenu.

#### Solution

La deuxième ligne de $A$ intervient avec le coefficient $1$ et la troisième avec le coefficient $4$. Il vient

$$
\begin{aligned}
L_2A&=\begin{pmatrix}0&1/2&1/2+4\times1/4\end{pmatrix}\\
&=\begin{pmatrix}0&1/2&3/2\end{pmatrix}.
\end{aligned}
$$

D’autre part,

$$
\alpha L_1+\beta L_2=\begin{pmatrix}0&\alpha+\beta&2\alpha+4\beta\end{pmatrix}.
$$

La première coordonnée concorde pour tous les choix de coefficients. Il faut et il suffit donc de résoudre

$$
\begin{aligned}
\alpha+\beta&=\frac12,\\
2\alpha+4\beta&=\frac32.
\end{aligned}
$$

La deuxième équation diminuée du double de la première donne $2\beta=1/2$. D’où $\beta=1/4$ puis $\alpha=1/4$. On a bien

$$
\boxed{L_2A=\frac14L_1+\frac14L_2}
$$

### Q39

**III.6. c) — Récurrence sur le moment d’ordre deux**

> [!INDICATION]
> Multiplier l’égalité de Q38 à droite par $U_n$. Identifier les deux moments qui apparaissent avant d’utiliser Q36.

#### Solution

De $U_{n+1}=AU_n$ et des formules de Q34 et Q37, on déduit

$$
\begin{aligned}
m_{n+1}&=L_2U_{n+1}\\
&=(L_2A)U_n\\
&=\frac14 L_1U_n+\frac14 L_2U_n\\
&=\frac14\mathbb E(X_n)+\frac14m_n.
\end{aligned}
$$

Or, d’après Q36,

$$
\begin{aligned}
\frac14\mathbb E(X_n)&=2^{-2}2^{1-n}\\
&=2^{-(n+1)}.
\end{aligned}
$$

On a donc établi

$$
\boxed{\mathbb E(X_{n+1}^2)=\frac14\mathbb E(X_n^2)+\left(\frac12\right)^{n+1}}
$$

### Q40

**III.6. d) — Vérification d’une solution particulière**

> [!INDICATION]
> Écrire toutes les puissances en base $2$ et calculer séparément les deux membres de la relation proposée.

#### Solution

La suite $(u_n)$ est redéfinie dans ce troisième problème. Ici $u_n=1/2^{n-1}$, ce que l’on écrit $u_n=2^{1-n}$.

En remplaçant $n$ par $n+1$ dans cette expression, on trouve $u_{n+1}=2^{-n}$.

De l’autre côté,

$$
\begin{aligned}
\frac14 u_n+\left(\frac12\right)^{n+1}
&=2^{1-n-2}+2^{-(n+1)}\\
&=2\cdot2^{-n-1}\\
&=2^{-n}.
\end{aligned}
$$

Les deux expressions coïncident. Ainsi

$$
\boxed{u_{n+1}=\frac14 u_n+\left(\frac12\right)^{n+1}}
$$

### Q41

**III.6. e) — Étude de la différence**

> [!INDICATION]
> Écrire la différence au rang $n+1$ puis remplacer chacun de ses termes par sa relation de récurrence. Quel terme est commun aux deux formules ?

#### Solution

Posons $v_n=m_n-u_n$. Grâce à Q39 et Q40,

$$
\begin{aligned}
v_{n+1}&=m_{n+1}-u_{n+1}\\
&=\left(\frac14m_n+2^{-n-1}\right)-\left(\frac14u_n+2^{-n-1}\right)\\
&=\frac14(m_n-u_n)\\
&=\frac14v_n.
\end{aligned}
$$

**La suite $(v_n)$ est géométrique de raison $1/4$.**

> [!METHODE]
> Quand deux suites vérifient la même relation de la forme $w_{n+1}=aw_n+b_n$, leur différence vérifie une récurrence géométrique. La méthode fonctionne même lorsque le terme ajouté varie avec le rang.

### Q42

**III.6. f) — Expression du second moment**

> [!INDICATION]
> Calculer la valeur initiale de chacune des deux suites dont on a pris la différence. Une fois $v_n$ connu, revenir à sa définition.

#### Solution

À l’instant initial, $X_0$ vaut $2$ avec certitude, d’où $m_0=4$. D’autre part, la formule de Q40 donne $u_0=2$. On en déduit $v_0=2$.

La raison de Q41 permet d’écrire

$$
v_n=2\left(\frac14\right)^n.
$$

On retrouve le second moment en ajoutant la solution particulière. Ainsi

$$
\begin{aligned}
\mathbb E(X_n^2)&=u_n+v_n\\
&=\boxed{2^{1-n}+2\cdot4^{-n}}.
\end{aligned}
$$

### Q43

**III.7. — Variance**

> [!INDICATION]
> Utiliser la formule de la variance qui fait intervenir les deux moments déjà calculés. Écrire le carré de la moyenne à l’aide d’une puissance de $4$.

> [!INDICATION]
> Vérifier la valeur obtenue à l’instant initial, puis au premier pas à l’aide des probabilités de III.2 et III.3.

#### Solution

**Rappel de cours.** La variance est l’espérance du carré de l’écart à la moyenne. En développant ce carré puis en utilisant la linéarité de l’espérance, on obtient la formule de König-Huygens.

$$
V(X_n)=\mathbb E(X_n^2)-\bigl(\mathbb E(X_n)\bigr)^2.
$$

Le carré de la moyenne calculée en Q36 vaut $4\cdot4^{-n}$. À l’aide de Q42,

$$
\begin{aligned}
V(X_n)&=2^{1-n}+2\cdot4^{-n}-4\cdot4^{-n}\\
&=2^{1-n}-2\cdot4^{-n}.
\end{aligned}
$$

En mettant le premier terme en facteur, on trouve

$$
\boxed{V(X_n)=2^{1-n}\left(1-2^{-n}\right)}
$$

**Vérification.** La formule donne zéro au rang initial. Au premier pas, la moyenne vaut $1$. Les deux états extrêmes s’écartent de cette moyenne d’une unité et ont chacun probabilité $1/4$. L’état central ne contribue pas à la variance. On retrouve donc $V(X_1)=1/2$.

## Bilan

- **Suites récurrentes.** Avant de majorer l’erreur, établir la stabilité de l’intervalle où l’on contrôle la dérivée. Le point fixe permet d’écrire l’erreur comme une différence d’images. L’inégalité des accroissements finis transforme alors une borne sur la dérivée en estimation géométrique.
- **Intégrales impropres.** Dans les deux intégrations par parties du problème II, l’étude des termes de bord commande le passage à la limite. La première fournit les factorielles. La seconde fait apparaître un produit de dérivées symétrique en $P$ et $Q$.
- **Algèbre linéaire.** Les valeurs propres se lisent sur la diagonale de la matrice triangulaire. En appliquant l’égalité de II.10. d) à deux vecteurs propres, on fait apparaître la différence des valeurs propres. C’est elle qui permet de conclure à l’orthogonalité lorsqu’elles sont distinctes.
- **Probabilités.** Pour suivre une moyenne, choisir la ligne des valeurs à moyenner et la multiplier par la matrice de transition. Ici, deux lignes suffisent pour suivre les deux premiers moments sans calculer les puissances de la matrice.

Pour refaire les passages les plus utiles, reprendre I.3. b) en justifiant le choix du segment, II.10. c) en détaillant les limites aux bornes et III.6. b) à e) en expliquant comment disparaît le terme ajouté dans la récurrence.

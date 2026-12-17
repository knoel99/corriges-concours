# BEL BL — Mathématiques (oral, tronc commun) — 21 juin, planche 1 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a9c98e732c7109980c262430d6d70a39367fcec4#diff-2800e846e4df6786f7437881b62a8fcf1f8c0c08deed6db848f3e9a66a0987c0) |

## Présentation du sujet

Cette planche de l’oral de mathématiques de l’ENS Paris en voie B/L comporte deux exercices indépendants à présenter dans l’ordre de son choix. Le temps de préparation est de 90 minutes et l’interrogation dure environ 30 minutes. Le sujet conseille de consacrer 10 à 15 minutes à la présentation initiale des deux exercices et indique que le jury reprend la parole au bout de 15 minutes au plus tard.

Les premiers calculs exploitent le support de la loi et les intégrales impropres. Dans le second exercice, la comparaison de deux termes consécutifs donne un point de départ. En préparation, garder du temps pour la limite du minimum et la construction du seuil sur la valeur initiale. Dans l’exposé, présenter l’événement dont l’indépendance permet de calculer la probabilité, puis les inégalités qui se propagent par récurrence.

## Exercice 1

Pour une variable à densité, la probabilité d’un intervalle est l’intégrale de la densité sur cet intervalle. La probabilité en un point est nulle. La **fonction de queue** associe à un seuil $t$ la probabilité de le dépasser. Elle permet aussi de calculer la probabilité d’un intervalle par différence.

### Q1

> [!INDICATION]
> Situer $t$ par rapport à l’intervalle où la densité est non nulle.

> [!INDICATION]
> Pour calculer l’intégrale qui subsiste, dériver $x^{-\alpha}$ et regarder la limite de cette puissance à l’infini.

#### Solution

La densité est nulle sur $]-\infty,1]$, donc $X>1$ presque sûrement. Si $t\le 1$, l’événement $\{X>1\}$ est inclus dans $\{X>t\}$. Ainsi

$$
\boxed{\mathbb{P}(X>t)=1}
$$

Si $t>1$, la probabilité demandée est l’intégrale de $\alpha x^{-\alpha-1}$ de $t$ à $+\infty$. Pour $R>t$, on intègre d’abord sur $[t,R]$ en utilisant la primitive $-x^{-\alpha}$.

$$
\int_t^R\alpha x^{-\alpha-1}\,\mathrm{d}x=t^{-\alpha}-R^{-\alpha}
$$

Comme $\alpha>0$, le terme $R^{-\alpha}$ tend vers $0$ quand $R$ tend vers $+\infty$. On en déduit, pour $t>1$,

$$
\boxed{\mathbb{P}(X>t)=t^{-\alpha}}
$$

### Q2

> [!INDICATION]
> Dans l’intégrale de l’espérance, multiplier la densité par $x$ et simplifier la puissance de $x$.

> [!INDICATION]
> Calculer l’intégrale avec une borne supérieure finie $R$. Distinguer le cas où la primitive est un logarithme.

#### Solution

**Rappel de cours.** Pour une variable aléatoire positive de densité $f$, l’espérance est l’intégrale de $x f(x)$ sur $]0,+\infty[$. Elle peut être infinie. Ici, pour $R>1$, posons

$$
I(R)=\alpha\int_1^R x^{-\alpha}\,\mathrm{d}x
$$

L’espérance est la limite de $I(R)$ lorsque $R$ tend vers $+\infty$. Si $\alpha=1$, on a $I(R)=\ln R$, qui tend vers $+\infty$. Pour $\alpha\ne 1$, l’intégration donne

$$
I(R)=\frac{\alpha}{1-\alpha}\bigl(R^{1-\alpha}-1\bigr)
$$

Si $0<\alpha<1$, la puissance $R^{1-\alpha}$ tend vers $+\infty$ et son coefficient est positif. Si $\alpha>1$, la puissance tend vers $0$. **L’espérance est finie exactement lorsque $\alpha>1$.** Pour ces valeurs,

$$
\boxed{\mathbb{E}[X]=\frac{\alpha}{\alpha-1}}
$$

### Q3

> [!INDICATION]
> Appliquer la définition de la partie entière supérieure à $\ln X$, puis revenir à des bornes sur $X$.

> [!INDICATION]
> Exprimer la probabilité de l’intervalle obtenu comme une différence de deux probabilités calculées en Q1.

#### Solution

Comme $X>1$ presque sûrement, le logarithme $\ln X$ est strictement positif presque sûrement. Sa partie entière supérieure appartient donc à $\mathbb{N}^{*}$.

Pour $k\ge 1$, l’égalité $Y=k$ signifie que $\ln X$ appartient à $]k-1,k]$. L’exponentielle est strictement croissante. L’événement correspondant est donc $\{X\in]\mathrm{e}^{k-1},\mathrm{e}^{k}]\}$. En soustrayant les probabilités des deux événements emboîtés, on trouve

$$
\mathbb{P}(Y=k)=\mathbb{P}(X>\mathrm{e}^{k-1})-\mathbb{P}(X>\mathrm{e}^{k})
$$

Lorsque $k=1$, la première borne vaut $1$ et la première probabilité vaut $1$. La même expression $\mathrm{e}^{-\alpha(k-1)}$ convient donc aussi dans ce cas. La différence des deux termes, après factorisation, donne

$$
\boxed{\mathbb{P}(Y=k)=(1-\mathrm{e}^{-\alpha})\,\mathrm{e}^{-\alpha(k-1)}}
$$

La probabilité vaut $0$ pour tout entier $k\le 0$. Sur $\mathbb{N}^{*}$, une loi géométrique de paramètre $p$ a pour masse au rang $k$ la quantité $p(1-p)^{k-1}$. On reconnaît ainsi **la loi géométrique de paramètre $1-\mathrm{e}^{-\alpha}$**.

### Q4

> [!INDICATION]
> Examiner d’abord les seuils pour lesquels le support des $X_i$ suffit à conclure.

> [!INDICATION]
> Pour les autres seuils, ramener l’inégalité à une comparaison avec $Y_n$, puis traduire le dépassement du minimum en conditions sur les $X_i$.

> [!INDICATION]
> Pour étudier la puissance obtenue, passer au logarithme et utiliser la dérivabilité de $\ln$ en $1$.

#### Solution

Pour tout $n\ge 1$, les $X_i$ sont tous strictement supérieurs à $1$ presque sûrement, donc $Y_n>1$ presque sûrement. Si $t\le 0$, la probabilité demandée vaut $1$ à tout rang et **sa limite vaut $1$**.

Pour $t>0$, franchir le seuil $t$ avec $n(Y_n-1)$ revient à demander que chaque $X_i$ dépasse $1+t/n$. On a donc

$$
\mathbb{P}\bigl(n(Y_n-1)>t\bigr)=\mathbb{P}\!\left(\bigcap_{i=1}^{n}\{X_i>1+t/n\}\right)
$$

L’indépendance donne un produit de $n$ probabilités identiques. D’après Q1, chacune vaut $(1+t/n)^{-\alpha}$, d’où

$$
\mathbb{P}\bigl(n(Y_n-1)>t\bigr)=\left(1+\frac{t}{n}\right)^{-\alpha n}
$$

Par dérivabilité du logarithme en $1$,

$$
\lim_{h\to 0}\frac{\ln(1+h)}{h}=1
$$

Pour utiliser ce résultat avec $h=t/n$, on écrit

$$
n\ln\!\left(1+\frac{t}{n}\right)=t\,\frac{\ln(1+t/n)}{t/n}
$$

Cette quantité tend vers $t$. Le logarithme de la probabilité tend donc vers $-\alpha t$. Par continuité de l’exponentielle, pour $t>0$,

$$
\boxed{\lim_{n\to+\infty}\mathbb{P}\bigl(n(Y_n-1)>t\bigr)=\mathrm{e}^{-\alpha t}}
$$

Les deux cas donnent la fonction de queue d’une loi exponentielle de paramètre $\alpha$.

> [!PIEGE]
> Le minimum est inférieur ou égal à un seuil dès qu’une seule variable est inférieure ou égale à ce seuil. Pour calculer cette probabilité, passer par le complément, où toutes les variables dépassent le seuil et où l’indépendance donne un produit.

## Exercice 2

**Rappel de cours.** Une suite décroissante et minorée converge. Pour une suite à termes strictement positifs, on étudie le sens de variation en comparant $u_{n+1}/u_n$ à $1$. Une propriété établie à un rang se propage si la relation de récurrence permet de la retrouver au rang suivant.

### Q1

> [!INDICATION]
> Commencer par le signe des termes. Dans le cas d’une limite finie, examiner séparément le numérateur et le dénominateur de l’expression de $u_{n+1}$.

#### Solution

L’hypothèse $u_0>0$ initialise une récurrence de positivité. Si $u_n>0$, alors son carré et $n+1$ sont strictement positifs. On a donc $u_{n+1}>0$. Ainsi, tous les termes sont strictement positifs.

Supposons que $(u_n)$ ait une limite finie $\ell$. La suite $(u_n^2)$ est alors bornée. Le produit de $u_n^2$ par $1/(n+1)$ tend vers $0$, donc $u_{n+1}$ tend vers $0$. Comme le décalage d’un rang conserve la limite, on obtient

$$
\boxed{\ell=0}
$$

Si la limite est infinie, la positivité impose qu’elle vaille $+\infty$. **Les seules limites possibles sont $0$ et $+\infty$.**

### Q2

> [!INDICATION]
> Pour (2a), traduire l’hypothèse en une borne sur $u_p$ à l’aide du quotient des termes consécutifs.

> [!INDICATION]
> Pour (2a), comparer la borne obtenue pour $u_{n+1}$ au seuil correspondant au rang $n+1$.

> [!INDICATION]
> Pour (2b), écrire la négation de l’hypothèse en commençant par « pour tout $n$ », puis reprendre le même quotient.

#### Solution

**(2a)** La positivité des termes permet d’écrire, pour tout $n\in\mathbb{N}$,

$$
\frac{u_{n+1}}{u_n}=\frac{u_n}{n+1}
$$

L’hypothèse $u_{p+1}\le u_p$ revient donc à $u_p\le p+1$. Supposons que $u_n\le n+1$ à un rang $n\ge p$. Le quotient montre que $u_{n+1}\le u_n$. La borne $n+1$ vaut donc aussi pour $u_{n+1}$, et elle est inférieure à $n+2$. L’inégalité $u_{n+1}\le n+2$ établit l’hérédité. Ainsi $u_n\le n+1$ pour chaque $n\ge p$, et le quotient assure la décroissance à partir du rang $p$.

La suite est minorée par $0$. Elle converge donc par le théorème de convergence des suites monotones. La Q1 donne **une limite égale à $0$**.

**(2b)** La négation de l’hypothèse de (2a) signifie que $u_{n+1}>u_n$ pour tout $n$. La suite est strictement croissante. À chaque rang, le quotient est strictement supérieur à $1$, ce qui donne

$$
u_n>n+1
$$

Puisque $n+1$ tend vers $+\infty$, **la suite tend vers $+\infty$**.

### Q3

> [!INDICATION]
> Comparer le quotient $u_{p+1}/u_p$ à $1$ sous l’hypothèse de cette question, puis utiliser Q2.

#### Solution

Au rang $p$, l’hypothèse $u_p\le p+1$ donne

$$
\frac{u_p}{p+1}\le 1
$$

Le membre de gauche est le quotient $u_{p+1}/u_p$. En multipliant par $u_p>0$, on obtient $u_{p+1}\le u_p$. Le cas d’égalité est couvert par (2a), puisque la borne augmente au rang suivant. D’après cette question, **la suite converge vers $0$**.

### Q4

> [!INDICATION]
> Chercher à transmettre la minoration de l’énoncé au rang suivant. Écrire le seuil à atteindre pour le terme de rang $n+1$.

> [!INDICATION]
> Minorer le carré à l’aide de l’hypothèse de récurrence. Faire apparaître un multiple de $n+1$ dans le numérateur obtenu.

#### Solution

On veut établir $u_n\ge n+2$ pour tout $n\ge p$. L’hypothèse donne l’initialisation au rang $p$.

Supposons la propriété vraie au rang $n\ge p$. Les deux membres de l’inégalité $u_n\ge n+2$ sont positifs. On peut donc les élever au carré en conservant leur ordre, puis diviser par $n+1$.

$$
u_{n+1}\ge\frac{(n+2)^2}{n+1}
$$

Le seuil à atteindre au rang $n+1$ est $n+3$. La division suivante le fait apparaître.

$$
\frac{(n+2)^2}{n+1}=n+3+\frac{1}{n+1}
$$

On obtient ainsi $u_{n+1}\ge n+3$, ce qui prouve l’hérédité. La minoration $u_n\ge n+2$ valant désormais à tout rang $n\ge p$, **la suite tend vers $+\infty$**.

> [!METHODE]
> Pour exploiter une minoration qui dépend du rang, comparer l’expression minorée au seuil du rang suivant. Ici, la division par $n+1$ rend cette comparaison immédiate.

### Q5

> [!INDICATION]
> Fixer deux valeurs initiales ordonnées et comparer, à chaque rang, les termes des deux suites obtenues. Examiner aussi la continuité par rapport à la valeur initiale.

> [!INDICATION]
> Pour un rang fixé, chercher la valeur initiale qui atteint exactement le seuil de Q3. Utiliser les suites issues de $1$ et de $2$ pour encadrer cette valeur.

> [!INDICATION]
> Avec cette même valeur initiale, calculer le terme au rang suivant et le comparer au seuil de Q3 à ce nouveau rang.

#### Solution

Pour $x>0$, notons $u_n(x)$ le terme de rang $n$ de la suite issue de $x$. La fonction $x\mapsto u_0(x)$ est l’identité. À chaque étape, passer au carré des termes positifs et diviser par $n+1$ conservent la continuité et la stricte croissance. Ainsi $x\mapsto u_n(x)$ est continue et strictement croissante pour tout $n$.

Pour la valeur initiale $1$, on a $u_1(1)=1$. La décroissance établie dans (2a) donne $u_n(1)\le 1$ pour tout $n$. Pour la valeur initiale $2$, la minoration démontrée en Q4 donne $u_n(2)\ge n+2$ pour tout $n$. Le nombre $n+1$ est donc compris entre $u_n(1)$ et $u_n(2)$.

**Rappel de cours.** Une fonction continue sur un segment prend toute valeur comprise entre celles qu’elle prend aux bornes. Si elle est strictement croissante, cette valeur est atteinte une seule fois. On applique ce théorème à $x\mapsto u_n(x)$ sur $[1,2]$. On obtient un unique $a_n$ dans ce segment tel que

$$
u_n(a_n)=n+1
$$

Calculons le terme suivant de la suite issue de cette même valeur $a_n$. Par la récurrence et la valeur de $u_n(a_n)$,

$$
u_{n+1}(a_n)=\frac{(n+1)^2}{n+1}
$$

Ce quotient vaut $n+1$, alors que $u_{n+1}(a_{n+1})=n+2$. Comme $x\mapsto u_{n+1}(x)$ est strictement croissante, il vient $a_n<a_{n+1}$. La suite $(a_n)$ est croissante et majorée par $2$, donc elle converge. Sa limite $a$ vérifie

$$
\boxed{a\in[1,2]}
$$

Si $0<x<a$, alors $x<a_n$ pour au moins un rang $n$, puisque $a_n$ tend vers $a$. À ce rang, la stricte croissance de $u_n(\cdot)$ donne $u_n(x)<n+1$. La condition de Q3 est satisfaite, donc **la suite issue de $x$ converge vers $0$**.

Si $x>a$, la suite $(a_n)$ croît vers $a$, de sorte que $x>a_n$ à chaque rang. On a alors $u_n(x)>n+1$ à chaque rang. La suite $(u_n(x))$ est minorée par une suite qui tend vers $+\infty$, donc **la suite issue de $x$ tend vers $+\infty$**.

## Bilan

- Pour déterminer une loi après une transformation, traduire l’événement sur la variable de départ. Une partie entière conduit à un intervalle semi-ouvert. Pour un minimum de variables indépendantes, un dépassement de seuil se traduit par une intersection, puis l’indépendance permet de calculer sa probabilité par un produit.
- Pour propager une borne dans une récurrence, écrire la borne attendue au rang suivant avant de faire le calcul. Lorsqu’un critère de convergence se vérifie à un rang donné, chercher la valeur initiale qui atteint ce critère à l’égalité. L’étude de ces valeurs selon le rang permet ici de construire le seuil.

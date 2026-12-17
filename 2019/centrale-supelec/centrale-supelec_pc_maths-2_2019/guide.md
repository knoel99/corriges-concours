# Centrale-Supélec PC — Maths 2 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Comment une dérivée de fonction trigonométrique peut-elle compter des permutations ? Le lien se fait par une récurrence : en analyse, le coefficient binomial vient d'une dérivation de produit ; en combinatoire, il compte le choix des valeurs d'un bloc. Reconnaître cette même récurrence permet ensuite de calculer une espérance sans déterminer séparément toutes les probabilités de la loi.

- **Partie I, Q1–Q15.** On construit une série entière, on en justifie la convergence, puis on identifie sa somme à $f$. Il importe de distinguer les dérivées en zéro des coefficients de la série : un facteur $n!$ les sépare.
- **Partie II, Q16–Q31.** Des comparaisons série-intégrale et des intégrations par parties conduisent à un deuxième développement de la tangente. C'est la partie la plus technique : il faut notamment justifier les divisions avant de prendre les dérivées logarithmiques.
- **Partie III, Q32–Q39.** On décompose une permutation de part et d'autre de son maximum. Les dernières questions utilisent l'uniformité de l'ordre relatif d'un préfixe et la formule de l'espérance par les probabilités de queue.

**Organisation possible des 4 heures** : 1 heure pour la partie I, 1 heure 45 pour la partie II, 1 heure pour la partie III et 15 minutes de vérification. La calculatrice est autorisée mais peu utile ici. En cas de blocage en II.B ou II.C, les questions sur les petites permutations, la bijection de Q33 et le dénombrement de Q38 restent accessibles. En Q21, un contrôle de la constante est nécessaire dans le texte transmis.

## Partie I — Introduction d'une fonction auxiliaire

On cherche d'abord des informations de signe sur toutes les dérivées de $f$. Elles permettront de majorer les polynômes de Taylor avant même de savoir si leur limite vaut $f$.

**I.A — Dérivées successives**

### Q1
> [!INDICATION]
> Poser provisoirement $s=\sin x$ et $c=\cos x$. À chaque dérivation, éliminer $c^2$ au numérateur et chercher à conserver le facteur $1+s$.

#### Solution

Sur $I=]-\pi/2,\pi/2[$, le dénominateur $c$ est strictement positif. Par la règle du quotient, le numérateur de la dérivée de $(1+s)/c$ est $c^2+s(1+s)$. Comme $c^2+s^2=1$, on trouve
$$\boxed{f'(x)=\frac{1+s}{c^2}.}$$

Pour dériver à nouveau, écrivons $f'=(1+s)c^{-2}$. Au dénominateur $c^3$, le numérateur de $f''$ vaut $c^2+2s(1+s)$. En remplaçant $c^2$ par $(1-s)(1+s)$, on obtient
$$\boxed{f''(x)=\frac{(1+s)^2}{c^3}.}$$

Enfin, le numérateur de la dérivée au dénominateur $c^4$ est
$$
\begin{aligned}
2(1+s)c^2+3s(1+s)^2
&=(1+s)^2\bigl(2(1-s)+3s\bigr)\\
&=(1+s)^2(2+s).
\end{aligned}
$$
Ainsi
$$\boxed{f^{(3)}(x)=\frac{(1+s)^2(2+s)}{c^4}.}$$

### Q2
> [!INDICATION]
> Supposer connue la forme du quotient au rang $n$. Distinguer le terme venant de la dérivation du polynôme composé et celui venant de la puissance de cosinus.

#### Solution

Le numérateur initial est représenté par $P_0(X)=1+X$. Supposons que $f^{(n)}(x)=P_n(s)c^{-(n+1)}$. La dérivée de $P_n(s)$ est $cP'_n(s)$ ; celle de $c^{-(n+1)}$ est $(n+1)s c^{-(n+2)}$. Ainsi
$$
f^{(n+1)}(x)=\frac{c^2P'_n(s)+(n+1)sP_n(s)}{c^{n+2}}.
$$
Le numérateur est encore un polynôme en $s$ puisque $c^2=1-s^2$. Cela achève la construction par récurrence, avec la règle
$$\boxed{P_{n+1}(X)=(1-X^2)P'_n(X)+(n+1)XP_n(X).}$$

Les numérateurs déjà calculés donnent :

| Rang | Polynôme |
|---|---|
| $0$ | $1+X$ |
| $1$ | $1+X$ |
| $2$ | $(1+X)^2$ |
| $3$ | $(1+X)^2(2+X)$ |

### Q3
> [!INDICATION]
> L'intégralité est visible dans la récurrence, mais pas le signe, à cause du terme $-X^2P'_n$. Tester l'opération sur un seul monôme.

> [!INDICATION]
> Pour le degré, repérer quel monôme de $P_n$ peut produire un terme de degré $n+1$. Calculer son multiplicateur après regroupement.

#### Solution

L'initialisation se fait au rang $1$, avec $P_1(X)=1+X$. Supposons $P_n$ unitaire de degré $n$ et à coefficients entiers naturels. L'opération de Q2 est linéaire. Pour $1\leq k\leq n$, elle transforme $X^k$ en
$$
\begin{aligned}
(1-X^2)kX^{k-1}+(n+1)X^{k+1}
&=kX^{k-1}+(n+1-k)X^{k+1}.
\end{aligned}
$$
Pour $k=0$, elle transforme $1$ en $(n+1)X$. Tous les multiplicateurs sont des entiers naturels, et les coefficients de $P_{n+1}$ sont des sommes de leurs produits avec les coefficients de $P_n$.

Aucun degré supérieur à $n+1$ n'est produit. Le seul terme pouvant donner $X^{n+1}$ est le terme dominant $X^n$, et sa contribution à ce degré a pour coefficient $1$. Les trois propriétés sont donc héréditaires : **$P_n$ est unitaire de degré $n$ et à coefficients entiers naturels pour $n\geq 1$.**

> [!PIEGE]
> Le rang $0$ est exceptionnel : $P_0$ est de degré $1$. Il ne peut pas servir à initialiser l'affirmation « de degré $n$ ».

### Q4
> [!INDICATION]
> Comparer $f^2+1$ à l'expression déjà simplifiée de $f'$ en utilisant le même dénominateur.

#### Solution

Le dénominateur commun est $c^2$. On calcule
$$
\begin{aligned}
(1+s)^2+c^2
&=1+2s+s^2+c^2\\
&=2(1+s).
\end{aligned}
$$
Or $(1+s)/c^2$ est précisément $f'$. On a donc sur $I$ :
$$\boxed{2f'=f^2+1.}$$

### Q5
> [!INDICATION]
> Traiter d'abord l'évaluation en zéro sans dérivation. Ensuite, quelle formule fait intervenir les différentes répartitions de $n$ dérivations entre deux facteurs ?

#### Solution

Au rang zéro, la constante $1$ du second membre de Q4 est présente. On lit
$$\boxed{2\alpha_1=\alpha_0^2+1.}$$
Puisque $f(0)=1$, on a aussi $\alpha_1=1$.

Pour $n\geq 1$, la dérivée d'ordre $n$ de la constante est nulle. La formule de Leibniz donne
$$
2f^{(n+1)}(x)=\sum_{k=0}^n\binom nk f^{(k)}(x)f^{(n-k)}(x).
$$
En zéro, toutes les dérivées du second membre sont des termes de la suite cherchée, d'où
$$\boxed{2\alpha_{n+1}=\sum_{k=0}^n\binom nk\alpha_k\alpha_{n-k}\quad(n\geq 1).}$$

**I.B — Développement en série entière**

### Q6
> [!INDICATION]
> Écrire la différence entre $f$ et son polynôme de Taylor comme une intégrale. Il suffit ici de connaître son signe, pas d'en estimer la taille.

> [!INDICATION]
> Examiner séparément le signe du noyau du reste et celui de la dérivée de $f$ sur le segment reliant $0$ à $x$.

#### Solution

La fonction $f$ est de classe $\mathcal C^\infty$ sur $I$, le cosinus ne s'y annulant pas. Pour $0\leq x<\pi/2$, la formule de Taylor avec reste intégral s'écrit
$$
f(x)=\sum_{n=0}^N\frac{f^{(n)}(0)}{n!}x^n+
\int_0^x\frac{(x-u)^N}{N!}f^{(N+1)}(u)\,du.
$$
Si $0\leq u\leq x$, on évalue $P_{N+1}$ en $\sin u\geq 0$. Par Q3, il s'agit d'une somme de termes positifs ou nuls. Le dénominateur de $f^{(N+1)}(u)$ est strictement positif. Le noyau $(x-u)^N/N!$ étant lui aussi positif ou nul, l'intégrale ne peut être négative. Il vient
$$\boxed{\sum_{n=0}^N\frac{\alpha_n}{n!}x^n\leq f(x).}$$

### Q7
> [!INDICATION]
> Pour un réel $x$ fixé, considérer la suite des sommes partielles en $N$. Quelle information s'ajoute à la majoration de Q6 ?

#### Solution

Les coefficients $\alpha_n=P_n(0)$ sont positifs ou nuls. Pour $x\in[0,\pi/2[$, passer de la somme partielle d'ordre $N$ à la suivante ajoute donc une quantité positive ou nulle. Cette suite croissante est majorée par le nombre fini $f(x)$ ; elle converge.

La série entière converge ainsi pour tout réel positif strictement inférieur à $\pi/2$. Il est impossible que son rayon soit plus petit, car une série entière diverge en tout point de module strictement supérieur à son rayon. Ainsi
$$\boxed{R\geq\pi/2.}$$

> [!PIEGE]
> Une suite croissante majorée par $f(x)$ n'a pas nécessairement pour limite $f(x)$. L'identification de la somme reste à faire.

### Q8
> [!INDICATION]
> Traduire la récurrence de Q5 en une identité sur les coefficients. Pour multiplier les séries, revenir un instant aux coefficients de $x^n$, sans la normalisation par $n!$.

#### Solution

Pour $x\in I$, la dérivation terme à terme est licite à l'intérieur du rayon. Elle donne
$$
2g'(x)=\sum_{n=0}^\infty\frac{2\alpha_{n+1}}{n!}x^n.
$$
Pour le carré, les séries sont absolument convergentes et la règle du produit de Cauchy s'applique. Le coefficient de $x^n$ est
$$
\begin{aligned}
\sum_{k=0}^n\frac{\alpha_k}{k!}\frac{\alpha_{n-k}}{(n-k)!}
&=\frac{1}{n!}\sum_{k=0}^n\binom nk\alpha_k\alpha_{n-k}.
\end{aligned}
$$
Aux degrés $n\geq 1$, Q5 montre que les coefficients de $2g'$ et de $g^2$ sont égaux. Au degré zéro, leur différence est $2\alpha_1-\alpha_0^2=1$. Ainsi
$$\boxed{2g'(x)=g(x)^2+1\quad(x\in I).}$$

### Q9
> [!INDICATION]
> Pour comparer $f$ et $g$, chercher une fonction composée dont la dérivée ne dépend plus de la solution choisie.

#### Solution

Pour $u=f$ comme pour $u=g$, l'équation obtenue s'écrit $u'=(1+u^2)/2$. En composant avec l'arctangente, on obtient
$$
(\arctan u)'=\frac{u'}{1+u^2}=\frac12.
$$
La différence $\arctan f-\arctan g$ a donc une dérivée nulle sur l'intervalle $I$. Elle est constante, et cette constante est nulle : les deux fonctions composées prennent en zéro la valeur $\arctan(1)$. L'arctangente étant strictement croissante sur $\mathbb R$, on en déduit
$$\boxed{f(x)=g(x)\quad(x\in I).}$$

### Q10
> [!INDICATION]
> Supposer que le point $\pi/2$ est intérieur à l'intervalle de convergence. Comparer ce que cela impose à $g$ avec le comportement de $f$ à gauche de ce point.

#### Solution

Si $R>\pi/2$, la somme de la série entière serait en particulier continue en $\pi/2$. Ses valeurs en approchant ce point auraient une limite réelle. Or Q9 identifie ces valeurs, du côté gauche, à celles de $f$. Pour $x\to(\pi/2)^-$, le numérateur $1+\sin x$ tend vers $2$, tandis que $\cos x$ tend vers zéro par valeurs positives. On a donc $f(x)\to+\infty$, contradiction.

Cette fois on a une majoration de $R$. Avec la minoration de Q7,
$$\boxed{R=\pi/2.}$$

**I.C — Partie paire et partie impaire du développement en série entière**

### Q11
> [!INDICATION]
> L'intervalle est symétrique. Évaluer une décomposition éventuelle à la fois en $x$ et en $-x$.

#### Solution

Cherchons d'abord les seules valeurs possibles. Si $h=p+i$, l'évaluation en $-x$ donne $h(-x)=p(x)-i(x)$. La somme des deux équations isole $p(x)$ ; la différence isole $i(x)$. Les formules imposées sont
$$
\begin{aligned}
p(x)&=\tfrac12\bigl(h(x)+h(-x)\bigr),\\
i(x)&=\tfrac12\bigl(h(x)-h(-x)\bigr).
\end{aligned}
$$
Elles établissent l'unicité. Pour l'existence, **on définit** $p$ et $i$ par ces expressions : remplacer $x$ par $-x$ conserve la première et change le signe de la seconde. Enfin leur somme est bien $h$.

### Q12
> [!INDICATION]
> Appliquer Q11 de deux façons : à l'expression trigonométrique de $f$, puis à sa série entière.

#### Solution

En séparant le numérateur de $f$, on obtient deux termes : $1/\cos x$, pair, et $\tan x$, impair. D'autre part, dans la série entière de Q9, le passage de $x$ à $-x$ conserve les puissances paires et change le signe des puissances impaires. Les demi-somme et demi-différence de Q11 sélectionnent donc respectivement ces deux familles de puissances. L'unicité de la décomposition donne sur $I$ :
$$\boxed{\tan x=\sum_{n=0}^\infty\frac{\alpha_{2n+1}}{(2n+1)!}x^{2n+1}.}$$
$$\boxed{\frac1{\cos x}=\sum_{n=0}^\infty\frac{\alpha_{2n}}{(2n)!}x^{2n}.}$$

### Q13
> [!INDICATION]
> Dans la série entière d'une fonction, comment passe-t-on du coefficient de $x^n$ à la dérivée d'ordre $n$ en zéro ?

#### Solution

Si une fonction est somme d'une série entière de coefficient $a_n$ au degré $n$, sa dérivée d'ordre $n$ en zéro vaut $n!a_n$. Dans la série de $t=\tan$, les coefficients pairs sont nuls. Aux degrés impairs, le coefficient de $x^n$ est $\alpha_n/n!$. Par conséquent,
$$
t^{(n)}(0)=
\begin{cases}
0 & \text{si }n\text{ est pair},\\
\alpha_n & \text{si }n\text{ est impair}.
\end{cases}
$$
Cela inclut le cas $n=0$, puisque $t(0)=0$.

### Q14
> [!INDICATION]
> Rappeler la dérivée usuelle de la tangente en l'écrivant sans cosinus.

#### Solution

$$\boxed{t'=1+t^2.}$$

### Q15
> [!INDICATION]
> Choisir l'ordre de dérivation de Q14 pour obtenir $t^{(2n+1)}$ à gauche. Dans le produit à droite, exploiter Q13 avant de changer l'indice de sommation.

#### Solution

On dérive $2n$ fois, avec $n\geq 1$, si bien que la constante disparaît. En appliquant Leibniz à $t^2$ en zéro, il vient
$$
t^{(2n+1)}(0)=\sum_{j=0}^{2n}\binom{2n}{j}t^{(j)}(0)t^{(2n-j)}(0).
$$
Les entiers $j$ et $2n-j$ ont la même parité. Lorsqu'ils sont pairs, leur contribution est nulle. Lorsqu'ils sont impairs, on écrit $j=2k-1$, avec $1\leq k\leq n$ ; l'autre ordre de dérivation vaut alors $2n-2k+1$. Q13 fournit les valeurs de ces deux dérivées, ainsi que celle du membre de gauche. D'où
$$\boxed{\alpha_{2n+1}=\sum_{k=1}^n\binom{2n}{2k-1}\alpha_{2k-1}\alpha_{2n-2k+1}.}$$

## Partie II — Équivalent de $\alpha_{2n+1}$

L'objectif est de comparer **deux séries de la même fonction**. Celle de Q12 contient les entiers cherchés. Pour obtenir l'autre, on va faire apparaître des sommes d'inverses de puissances impaires au dénominateur, plus précisément des sommes de $(2k-1)^{-2p}$.

**II.A — La fonction zêta**

### Q16
> [!INDICATION]
> Se placer à une distance strictement positive de $1$ et chercher une série numérique convergente qui majore les termes, indépendamment de $s$.

#### Solution

Fixons $a>1$. Pour $s\geq a$ et $k\geq 1$, le terme $k^{-s}$ est compris entre $0$ et $k^{-a}$. Or la série $\sum_{k\geq 1}k^{-a}$ converge. La série des fonctions $s\mapsto k^{-s}$ converge donc normalement, et en particulier uniformément, sur $[a,+\infty[$.

Chacune de ces fonctions étant continue, la somme y est continue. Tout point $s_0>1$ est intérieur à un tel intervalle, en choisissant $a$ strictement entre $1$ et $s_0$. Cela établit **la continuité de $\zeta$ sur $]1,+\infty[$**.

### Q17
> [!INDICATION]
> Interpréter $k^{-s}$ comme la hauteur d'un rectangle de largeur $1$. Placer le rectangle une fois à gauche de $k$ et une fois à droite.

#### Solution

Sur $[k,k+1]$, la fonction positive décroissante $u^{-s}$ est majorée par $k^{-s}$. Sur $[k-1,k]$, elle est minorée par ce même nombre. En sommant à partir de $k=2$, on obtient
$$
\int_2^\infty u^{-s}\,du
\leq\sum_{k=2}^\infty k^{-s}
\leq\int_1^\infty u^{-s}\,du .
$$
Comme $s>1$, les intégrales convergent. L'encadrement explicite est
$$
\frac{2^{1-s}}{s-1}\leq \zeta(s)-1\leq\frac{1}{s-1}.
$$
Le majorant tend vers zéro et la quantité encadrée est positive. Ainsi
$$\boxed{\lim_{s\to+\infty}\zeta(s)=1.}$$

### Q18
> [!INDICATION]
> Il est plus simple d'isoler les entiers pairs que de sommer directement sur les impairs.

#### Solution

La série converge absolument pour $s>1$ ; on peut la séparer en deux sous-séries. La contribution des entiers pairs se factorise :
$$
\sum_{k=1}^\infty (2k)^{-s}=2^{-s}\zeta(s).
$$
Le complément, qui est la somme sur les impairs, vaut donc $(1-2^{-s})\zeta(s)$. Le facteur demandé est
$$\boxed{C(s)=1-2^{-s}.}$$

**II.B — Une formule pour la fonction cosinus**

### Q19
> [!INDICATION]
> Dériver deux fois le poids $w_n(t)=\cos^n t$ par rapport à $t$. Remplacer le carré de sinus pour ne garder que des puissances de cosinus.

> [!INDICATION]
> Deux intégrations par parties permettent de transférer ces dérivations sur $t\mapsto\cos(2xt)$. Vérifier aux deux bornes pourquoi le rang $n=2$ est déjà suffisant.

#### Solution

Dans cette question $x$ est un paramètre : les dérivées qui servent à l'intégration par parties portent sur $t$. Pour $n\geq 2$, on calcule
$$
\begin{aligned}
w_n'(t)&=-n\sin t\cos^{n-1}t,\\
w_n''(t)&=n(n-1)\sin^2t\cos^{n-2}t-n\cos^nt\\
&=n(n-1)w_{n-2}(t)-n^2w_n(t).
\end{aligned}
$$
Posons $v(t)=\cos(2xt)$. Dans le transfert de $\int w_n''v$ à $\int w_nv''$, le terme de bord est $[w_n'v-w_nv']_0^{\pi/2}$. À la borne supérieure, $w_n$ et $w_n'$ s'annulent. À la borne inférieure, ce sont $w_n'$ et $v'$ qui s'annulent.

Puisque $v''=-4x^2v$, on obtient
$$
n(n-1)I_{n-2}(x)-n^2I_n(x)=-4x^2I_n(x),
$$
soit
$$\boxed{\left(1-\frac{4x^2}{n^2}\right)I_n(x)=\frac{n-1}{n}I_{n-2}(x).}$$

Pour éliminer le facteur $(n-1)/n$, on écrit cette dernière identité en zéro. Elle y donne $I_n(0)=\frac{n-1}{n}I_{n-2}(0)$, avec des intégrales strictement positives car les poids sont strictement positifs à l'intérieur de l'intervalle. On en déduit
$$\boxed{\left(1-\frac{4x^2}{n^2}\right)\frac{I_n(x)}{I_n(0)}
=\frac{I_{n-2}(x)}{I_{n-2}(0)}.}$$

### Q20
> [!INDICATION]
> Appliquer la relation normalisée de proche en proche, en partant de l'indice zéro et en ne parcourant que les indices pairs.

#### Solution

Notons $A_m(x)=I_m(x)/I_m(0)$. Au rang $2k$, Q19 s'écrit
$$
A_{2k-2}(x)=\left(1-\frac{x^2}{k^2}\right)A_{2k}(x).
$$
En substituant successivement les seconds membres pour $k=1,\ldots,n$, on trouve
$$
A_0(x)=A_{2n}(x)\prod_{k=1}^n\left(1-\frac{x^2}{k^2}\right).
$$
Pour $x\ne 0$, l'intégration de $\cos(2xt)$ en $t$ donne $I_0(x)=\sin(\pi x)/(2x)$. Comme $I_0(0)=\pi/2$, il suffit de multiplier la dernière identité par $\pi x$ :
$$\boxed{\sin(\pi x)=\pi x\,\frac{I_{2n}(x)}{I_{2n}(0)}\prod_{k=1}^n\left(1-\frac{x^2}{k^2}\right).}$$
Pour $x=0$, le résultat est immédiat.

> [!METHODE]
> Le sens de l'itération compte : en exprimant $A_{2k-2}$ à l'aide de $A_{2k}$, on ne divise jamais par un facteur qui pourrait s'annuler. La formule est donc obtenue aussi aux valeurs entières de $x$.

### Q21
> [!INDICATION]
> Utiliser la duplication du sinus. Choisir le nombre de facteurs du produit au numérateur de façon à retrouver tous ceux du dénominateur parmi les indices pairs.

> [!INDICATION]
> Suivre séparément les préfacteurs qui ne sont pas dans les produits. Pour contrôler la constante finale, examiner la limite en zéro.

#### Solution

Pour $0<x<1$, $\sin(\pi x)$ est strictement positif. La formule de Q20 montre de plus que $I_{2n}(x)>0$, puisque $\pi x$ et tous les facteurs du produit sont alors strictement positifs. On peut donc former les quotients nécessaires.

Avec la notation $A_m$ de Q20, l'application de la formule du sinus en $2x$ avec $2n$ facteurs, puis en $x$ avec $n$ facteurs, donne
$$
\frac{\sin(2\pi x)}{2\sin(\pi x)}
=\frac{2\pi x}{2\pi x}\,
\frac{A_{4n}(2x)}{A_{2n}(x)}
\frac{\displaystyle\prod_{j=1}^{2n}(1-4x^2/j^2)}
     {\displaystyle\prod_{k=1}^n(1-x^2/k^2)}.
$$
Le membre de gauche est $\cos(\pi x)$. Pour $j=2k$, le facteur du numérateur vaut exactement $1-x^2/k^2$. Après simplification, seuls les indices impairs demeurent :
$$\boxed{\cos(\pi x)=\frac{I_{4n}(2x)I_{2n}(0)}{I_{4n}(0)I_{2n}(x)}
\prod_{p=1}^n\left(1-\frac{4x^2}{(2p-1)^2}\right).}$$

**Le facteur $1/2$ supplémentaire du texte transmis rend son identité fausse.** En effet, à $n$ fixé, chaque $I_m$ est continue en zéro par continuité de l'intégrande sur les compacts en $(x,t)$. Les quotients normalisés et le produit tendent donc tous vers $1$ lorsque $x\to0^+$. Le cosinus tend lui aussi vers $1$, et non vers $1/2$.

**II.C — Un autre développement de tangente**

### Q22
> [!INDICATION]
> Adapter à la queue de série l'encadrement par rectangles de Q17. Pour majorer, de quel côté de l'entier $k$ faut-il intégrer ?

#### Solution

La fonction $\varphi(u)=(2u-1)^{-s}$ est positive et décroissante pour $u\geq 1$. Pour $k\geq n+1$, l'intégrale sur $[k-1,k]$ est donc au moins égale à $\varphi(k)$. En sommant, on trouve comme borne supérieure l'intégrale sur $[n,+\infty[$ :
$$
\sum_{k=n+1}^\infty(2k-1)^{-s}\leq\int_n^\infty (2u-1)^{-s}\,du .
$$
Le changement de variable $v=2u-1$ donne une borne inférieure d'intégration égale à $2n-1$, ainsi qu'un facteur $1/2$. Pour $s>1$, on obtient
$$\boxed{\sum_{k=n+1}^\infty(2k-1)^{-s}\leq\frac{(2n-1)^{1-s}}{2(s-1)}.}$$

### Q23
> [!INDICATION]
> Majoriser les sommes intérieures par une quantité indépendante de $p$, y compris pour $n=0$. Examiner ensuite le rapport de deux puissances successives de $x$ dans la somme extérieure.

#### Solution

Soit $T_n$ la queue de la série des inverses des carrés impairs :
$$
T_n=\sum_{k=n+1}^\infty\frac{1}{(2k-1)^2}.
$$
Cette quantité est finie pour $n=0$ comme pour $n\geq 1$. Lorsque $p\geq 1$, on a $(2k-1)^{-2p}\leq (2k-1)^{-2}$. Ainsi chaque somme intérieure définissant $S_n(x)$ converge ; elle est comprise entre $0$ et
$$
2^{2p+1}x^{2p-1}T_n=8x(4x^2)^{p-1}T_n.
$$
Pour $x\in J$, la raison $4x^2$ est strictement inférieure à $1$. La série extérieure converge donc elle aussi et fournit l'estimation
$$
0\leq S_n(x)\leq\frac{8xT_n}{1-4x^2}.
$$
En particulier $S_n(0)=0$. **L'existence est établie pour tous les rangs demandés**, sans appliquer Q22 au rang $n=0$, où cette majoration intégrale n'était pas énoncée.

### Q24
> [!INDICATION]
> Dans la majoration de Q23, isoler ce qui dépend de $n$. On peut maintenant se restreindre à $n\geq 1$ et utiliser Q22.

#### Solution

Fixons $x\in J$. Le nombre $8x/(1-4x^2)$ est fini et indépendant de $n$. Or $T_n$ est le reste d'une série convergente, donc il tend vers zéro. Plus explicitement, Q22 au seuil $s=2$ donne
$$
T_n\leq \frac{1}{2(2n-1)}\qquad(n\geq 1).
$$
Le majorant de Q23 tend ainsi vers zéro pour chaque $x$ fixé. Par encadrement,
$$\boxed{\lim_{n\to\infty}S_n(x)=0\quad(x\in J).}$$

> [!METHODE]
> Pour une convergence simple, on fixe d'abord $x$. Le fait que le facteur $1/(1-4x^2)$ ne soit pas borné sur tout $J$ n'empêche pas cette preuve.

### Q25
> [!INDICATION]
> Avant de prendre le logarithme, établir le signe de chaque facteur. Q20 renseigne sur le signe de $I_{2m}(y)$ lorsque $0<y<1$.

> [!INDICATION]
> Dériver une somme de logarithmes. Bien distinguer la dérivée de $I_{4n}$ en $2x$ et la dérivée de la composée $x\mapsto I_{4n}(2x)$.

#### Solution

Sur $0<x<1/2$, le cosinus $\cos(\pi x)$ est positif, de même que tous les facteurs $1-4x^2/(2k-1)^2$. D'après Q20, les intégrales d'indices pairs évaluées en $x$ et en $2x$ sont également positives, puisque ces deux arguments appartiennent à $]0,1[$.

Les fonctions $I_m$ sont de classe $\mathcal C^1$ : la dérivée partielle en $x$ de l'intégrande est continue et sa valeur absolue est majorée par $2t$, intégrable sur $[0,\pi/2]$. Le logarithme de l'identité corrigée de Q21 est, à une constante additive près,
$$
\ln(\cos(\pi x))
=\ln I_{4n}(2x)-\ln I_{2n}(x)
+\sum_{k=1}^n\ln\left(1-\frac{4x^2}{(2k-1)^2}\right)+\text{constante}.
$$
Le membre de gauche a pour dérivée $-\pi\tan(\pi x)$. À droite, le premier terme apporte un facteur $2$ par composition, et la dérivée du $k$-ième logarithme du produit vaut $-8x/((2k-1)^2-4x^2)$. En changeant tous les signes,
$$\boxed{\pi\tan(\pi x)=-\frac{2I'_{4n}(2x)}{I_{4n}(2x)}+\frac{I'_{2n}(x)}{I_{2n}(x)}+\sum_{k=1}^n\frac{8x}{(2k-1)^2-4x^2}.}$$
Les dénominateurs ne s'annulent pas en zéro et les fonctions sont continues ; l'identité vaut donc sur tout $J$. La correction de la constante de Q21 ne change pas cette formule dérivée.

### Q26
> [!INDICATION]
> Dans chaque fraction indexée par $k$, faire apparaître une série géométrique. Réindexer pour que la première puissance de $x$ corresponde à $p=1$.

> [!INDICATION]
> Après sommation sur $1\leq k\leq n$, examiner les indices que l'ajout de $S_n(x)$ restitue. Utiliser alors le calcul de Q18.

#### Solution

Pour $x\in J$, le nombre $4x^2/(2k-1)^2$ est de module strictement inférieur à $1$. Ainsi
$$
\begin{aligned}
\frac{8x}{(2k-1)^2-4x^2}
&=\frac{8x}{(2k-1)^2}\sum_{j=0}^\infty\left(\frac{4x^2}{(2k-1)^2}\right)^j\\
&=\sum_{p=1}^\infty\frac{2^{2p+1}x^{2p-1}}{(2k-1)^{2p}}.
\end{aligned}
$$
Ici $p=j+1$. La somme en $k$ de Q25 est finie : on peut la prendre coefficient par coefficient dans cette série. Pour chaque $p$, il manque alors tous les indices $k\geq n+1$. C'est exactement leur contribution que représente $S_n(x)$, dont la convergence a été établie en Q23.

Après addition, le coefficient de $x^{2p-1}$ provenant de ces sommes vaut
$$
\begin{aligned}
2^{2p+1}\sum_{k=1}^\infty (2k-1)^{-2p}
&=2^{2p+1}(1-2^{-2p})\zeta(2p)\\
&=2(2^{2p}-1)\zeta(2p).
\end{aligned}
$$
En reportant dans Q25, il vient
$$\boxed{\pi\tan(\pi x)+S_n(x)=-\frac{2I'_{4n}(2x)}{I_{4n}(2x)}+\frac{I'_{2n}(x)}{I_{2n}(x)}+\sum_{p=1}^\infty 2(2^{2p}-1)\zeta(2p)x^{2p-1}.}$$

### Q27
> [!INDICATION]
> Comparer l'intégrale du cosinus sur $[0,t]$ à celle de sa plus petite valeur sur ce segment.

#### Solution

Pour $0\leq u\leq t\leq\pi/2$, on a $\cos u\geq\cos t$ par décroissance du cosinus. En intégrant par rapport à $u$ sur $[0,t]$, on obtient directement
$$\boxed{\sin t\geq t\cos t.}$$
L'intérêt de cette écriture est de remplacer, à la question suivante, un facteur $t\cos t$ par un sinus, qui intervient dans la dérivée d'une puissance de cosinus.

### Q28
> [!INDICATION]
> Dériver cette fois par rapport au paramètre $x$. Étudier le signe de $\sin(2xt)$ pour toute la plage de $x$ demandée.

> [!INDICATION]
> Utiliser Q27 sur un seul des $n$ facteurs $\cos t$. Chercher ensuite une intégration par parties qui reconstruit $I_n(x)$.

#### Solution

La justification de la dérivation sous l'intégrale a été donnée en Q25. Elle fournit
$$
-I_n'(x)=\int_0^{\pi/2}2t\sin(2xt)\cos^nt\,dt .
$$
Lorsque $0\leq x\leq 1$, l'angle $2xt$ appartient à $[0,\pi]$ : le sinus est positif ou nul. Par suite $-I_n'(x)\geq 0$. Pour $n\geq 1$, il reste $n-1$ facteurs de cosinus après avoir appliqué Q27 à $t\cos t$. Il vient
$$
-I_n'(x)\leq 2\int_0^{\pi/2}\sin(2xt)\sin t\cos^{n-1}t\,dt .
$$
Comme $(\cos^nt)'=-n\sin t\cos^{n-1}t$, on intègre par parties :
$$
\begin{aligned}
2\int_0^{\pi/2}\sin(2xt)\sin t\cos^{n-1}t\,dt
&=-\frac{2}{n}\bigl[\sin(2xt)\cos^nt\bigr]_0^{\pi/2}
+\frac{4x}{n}\int_0^{\pi/2}\cos(2xt)\cos^nt\,dt\\
&=\frac{4x}{n}I_n(x).
\end{aligned}
$$
Les termes de bord s'annulent, en zéro grâce au sinus et en $\pi/2$ grâce à $\cos^nt$. On a prouvé
$$\boxed{0\leq -I'_n(x)\leq \frac{4x}{n}I_n(x).}$$

Pour diviser, il faut encore un signe **strict**. Si $0<x\leq 1$, l'intégrande de $-I'_n(x)$ est strictement positif sur $]0,\pi/2[$. L'inégalité impose donc $I_n(x)>0$. À $x=0$, l'intégrale $I_n(0)$ est elle aussi strictement positive. Finalement,
$$
-\frac{4x}{n}\leq\frac{I_n'(x)}{I_n(x)}\leq 0,
$$
ce qui donne **une limite nulle pour tout $x\in[0,1]$**.

> [!PIEGE]
> La positivité de $I_n(x)$ ne se lit pas directement sur son intégrande pour $x>1/2$ : $\cos(2xt)$ peut y changer de signe. C'est l'intégrande de $-I_n'(x)$ qui a le bon signe sur toute la plage.

### Q29
> [!INDICATION]
> Dans Q26, distinguer les termes qui dépendent encore de $n$ de la série en $p$. Vérifier que les deux arguments des quotients sont admissibles pour Q28.

#### Solution

Fixons $x\in J$. On a $x\in[0,1]$ et $2x\in[0,1]$. Les quotients $I'_{2n}(x)/I_{2n}(x)$ et $I'_{4n}(2x)/I_{4n}(2x)$ tendent tous deux vers zéro d'après Q28. Par Q24, le terme $S_n(x)$ tend aussi vers zéro.

La série en $p$ de Q26 est déjà la série complète : elle ne dépend pas de $n$. Il n'est donc pas nécessaire de permuter une limite avec cette somme. Le passage à la limite donne
$$\boxed{\pi\tan(\pi x)=\sum_{p=1}^\infty 2(2^{2p}-1)\zeta(2p)x^{2p-1}\quad(x\in J).}$$

**II.D — Un équivalent de $\alpha_{2n+1}$**

### Q30
> [!INDICATION]
> Dans Q12, changer l'argument avant de comparer à Q29. Compter les facteurs $\pi$, y compris celui qui multiplie la tangente.

#### Solution

Pour $|x|<1/2$, on peut appliquer Q12 à $\pi x$. En multipliant par $\pi$, on obtient le développement
$$
\pi\tan(\pi x)=\sum_{n=0}^\infty\frac{\pi^{2n+2}\alpha_{2n+1}}{(2n+1)!}x^{2n+1}.
$$
Dans Q29, la puissance $2n+1$ correspond à $p=n+1$. L'identification des coefficients est légitime : les deux séries convergent pour $|x|<1/2$ (pour la seconde, considérer la convergence en $|x|$) et leurs sommes coïncident pour $0\leq x<1/2$. Elles coïncident aussi pour $-1/2<x<0$ par imparité.

L'unicité du développement donne
$$
\frac{\pi^{2n+2}\alpha_{2n+1}}{(2n+1)!}=2(2^{2n+2}-1)\zeta(2n+2),
$$
d'où, pour tout $n\geq 0$,
$$\boxed{\alpha_{2n+1}=\frac{2(2^{2n+2}-1)(2n+1)!}{\pi^{2n+2}}\zeta(2n+2).}$$

> [!METHODE]
> Un contrôle des indices est possible au premier rang : avec $\alpha_1=1$, la formule donne $\zeta(2)=\pi^2/6$. Cette valeur est ici une conséquence du développement.

### Q31
> [!INDICATION]
> Extraire la puissance dominante du facteur $2^{2n+2}-1$ et examiner séparément le facteur zêta.

#### Solution

La formule exacte de Q30 peut s'écrire comme le produit de $2(2/\pi)^{2n+2}(2n+1)!$ par le facteur correctif
$$
(1-2^{-(2n+2)})\zeta(2n+2).
$$
Le premier facteur de cette correction tend vers $1$, et Q17 donne la même limite pour le second. Le quotient par l'expression proposée tend donc vers $1$ :
$$\boxed{\alpha_{2n+1}\sim 2\left(\frac{2}{\pi}\right)^{2n+2}(2n+1)!.}$$

## Partie III — Permutations alternantes

Dans une permutation montante au sens du sujet, la première comparaison est une montée, mais la deuxième est une descente. La valeur maximale impose le sens des comparaisons autour d'elle : c'est ce qui rend possible la décomposition en deux permutations plus courtes.

**III.A — Dénombrement des permutations alternantes**

### Q32
> [!INDICATION]
> Plutôt que d'examiner toutes les permutations, écrire le motif des inégalités puis placer le maximum aux seules positions autorisées.

#### Solution

En taille $2$, il faut une montée : la seule possibilité est $(1,2)$. En taille $3$, le motif est « montée, descente » : $3$ doit se trouver au milieu, et les deux autres valeurs peuvent être échangées.

En taille $4$, on cherche le motif $a<b>c<d$. Deux cas se présentent :

- Si $b=4$, le choix de $a$ est libre parmi les trois autres valeurs, et les deux restantes se placent nécessairement en ordre croissant en $c,d$.
- Si $d=4$, les trois premières valeurs sont $1,2,3$ en alternance montante : on retrouve les deux listes de taille $3$.

D'où le tableau complet :

| $n$ | Listes montantes | Effectif |
|---|---|---|
| $2$ | $(1,2)$ | $1$ |
| $3$ | $(1,3,2)$ ; $(2,3,1)$ | $2$ |
| $4$ | $(1,4,2,3)$ ; $(2,4,1,3)$ ; $(3,4,1,2)$ ; $(1,3,2,4)$ ; $(2,3,1,4)$ | $5$ |

### Q33
> [!INDICATION]
> Chercher une transformation qui inverse l'ordre des **valeurs** sans déplacer leurs positions.

#### Solution

Dans $\{1,\ldots,n\}$, la transformation $a\mapsto n+1-a$ échange la plus petite et la plus grande valeur, la deuxième et l'avant-dernière, etc. À une permutation $\sigma$, associons
$$
\tau(j)=n+1-\sigma(j).
$$
Deux valeurs consécutives sont dans l'ordre opposé dans $\tau$ et dans $\sigma$. Une alternante montante est donc envoyée sur une descendante, et inversement. En effectuant deux fois la transformation on retrouve $\sigma$, ce qui établit la bijectivité. **Les deux effectifs sont égaux.**

> [!PIEGE]
> Lire la liste de droite à gauche n'est pas la même opération. Par exemple, le motif $a<b>c$ reste de type montant lorsqu'on le lit à l'envers.

### Q34
> [!INDICATION]
> Remplacer chaque élément de $A$ par son rang dans l'ordre croissant de $A$. Quelles informations sur la liste sont conservées ?

#### Solution

Rangeons les éléments de $A$ sous la forme $a_1<\cdots<a_k$. Toute liste de longueur $k$ sans répétition sur $A$ contient tous ces éléments et s'écrit de manière unique
$$
(a_{\sigma(1)},\ldots,a_{\sigma(k)})
$$
pour une permutation $\sigma$ de $\{1,\ldots,k\}$. Comme l'application $j\mapsto a_j$ est strictement croissante, comparer deux termes de la liste revient à comparer leurs indices.

La liste a donc une alternance montante si et seulement si la permutation $\sigma$ en a une. **Il y en a exactement $\beta_k$**, quel que soit l'ensemble $A$ de taille $k$. Le même transport des comparaisons fonctionne pour le sens descendant.

### Q35
> [!INDICATION]
> Compter ensemble les deux sens d'alternance. Une fois fixée la position du maximum, quelle comparaison est imposée avec chacun de ses voisins éventuels ?

> [!INDICATION]
> Distinguer le choix de l'ensemble des valeurs placées à gauche de celui de leur ordre. Après fixation de cet ensemble, reste-t-il un choix d'ensemble à faire à droite ?

#### Solution

Pour $0\leq k\leq n$, plaçons $n+1$ en position $k+1$. À gauche, il faut $k$ des valeurs $1,\ldots,n$, soit $\binom nk$ choix. Les $n-k$ valeurs restantes doivent toutes aller à droite.

Si le bloc gauche est non vide, son dernier élément est plus petit que le maximum. Pour alterner, **la dernière comparaison interne du bloc gauche doit donc être une descente**, si cette comparaison existe. Remontant de proche en proche, cela prescrit tout le motif du bloc. Symétriquement, le pas du maximum vers la droite est une descente dès que le bloc droit est non vide. Sa première comparaison interne, lorsqu'elle existe, est donc une montée. Les motifs internes ne sont pas des choix supplémentaires.

Sur les valeurs choisies, le nombre d'ordres réalisant le motif prescrit vaut $\beta_k$ à gauche et $\beta_{n-k}$ à droite, par Q33 et Q34. Pour un bloc vide ou de longueur $1$, un seul ordre est possible ; les conventions sur $\beta_0,\beta_1$ donnent bien ce nombre. Les deux blocs se raccordent au maximum avec les bonnes inégalités. On a ainsi compté exactement
$$
\binom nk\beta_k\beta_{n-k}
$$
permutations alternantes ayant leur maximum en position $k+1$.

Il reste à sommer sur les positions possibles. À partir de la taille $2$, les familles montante et descendante sont disjointes, et Q33 montre qu'elles ont le même effectif. Le total compté est donc le double de l'effectif montant :
$$\boxed{2\beta_{n+1}=\sum_{k=0}^n\binom nk\beta_k\beta_{n-k}\quad(n\geq 1).}$$

### Q36
> [!INDICATION]
> Comparer les valeurs initiales, puis examiner si la relation commune suffit à calculer de façon unique chaque nouveau terme.

#### Solution

Q5 donne $\alpha_0=\alpha_1=1$, et ce sont précisément les deux valeurs initiales adoptées pour $\beta$. Supposons que les deux suites coïncident jusqu'au rang $n\geq 1$. Les produits intervenant dans les sommes de Q5 et Q35 ne font intervenir que des indices entre $0$ et $n$ ; ils sont donc identiques terme à terme. Il en résulte $2\beta_{n+1}=2\alpha_{n+1}$.

La récurrence forte donne pour tous les rangs
$$\boxed{\beta_n=\alpha_n.}$$
En particulier, on dispose désormais du développement en série de la fonction qui énumère ces permutations avec le poids $1/n!$.

**III.B — Permutations aléatoires**

### Q37
> [!INDICATION]
> Diviser l'effectif favorable par celui de l'univers. Pour traiter tous les rangs et pas seulement les rangs impairs, chercher une série convergente dont $p_n$ est le terme général.

#### Solution

En taille $n\geq 2$, l'uniformité donne $p_n=\beta_n/n!$. Grâce à Q36 et aux conventions initiales, on a en fait
$$
p_n=\frac{\alpha_n}{n!}\qquad(n\geq 0).
$$
La série de terme général $p_n$ est celle qui définit $g$ évaluée en $x=1$. Comme $1$ est strictement inférieur au rayon $\pi/2$, cette série converge. Son terme général tend donc vers zéro :
$$\boxed{\lim_{n\to\infty}p_n=0.}$$

Pour obtenir davantage d'information aux rangs impairs, on utilise Q31. La factorielle figurant dans l'équivalent est exactement celle du dénominateur de $p_{2n+1}$. Il reste
$$\boxed{p_{2n+1}\sim 2\left(\frac{2}{\pi}\right)^{2n+2}.}$$

### Q38
> [!INDICATION]
> Traduire l'inégalité stricte sur $M_n$ en une condition sur la longueur du préfixe montant. Compléter ensuite ce préfixe en permutation sans imposer de condition sur la suite.

#### Solution

Soit $k$ la plus grande longueur de préfixe alternant montant. Comme $M_n=k+1$ et que $i$ est entier, $M_n>i$ équivaut à $k\geq i$. On exige donc que les $i$ premières valeurs alternent en commençant par une montée ; **on n'exige pas que l'alternance s'arrête ensuite**.

Pour $i\geq 2$, il y a $\binom ni$ choix de l'ensemble des valeurs du préfixe. D'après Q34, exactement $\beta_i$ de leurs ordres conviennent. Chacun admet $(n-i)!$ complétions, toutes autorisées, puisque l'événement ne porte que sur le préfixe. Ainsi
$$
\begin{aligned}
\mathbb P(M_n>i)&=\frac{\binom ni\beta_i(n-i)!}{n!}\\
&=\frac{\beta_i}{i!}\\
&=p_i.
\end{aligned}
$$
Pour $i=0,1$, il n'y a aucune comparaison à vérifier et $M_n\geq 2$ ; la probabilité est bien $1$. Le résultat est donc valide **pour tout $0\leq i\leq n$**, y compris $i=n$ où il demande l'alternance de la permutation entière.

> [!METHODE]
> Le calcul explique pourquoi l'ordre relatif des $i$ premières images est uniforme parmi les $i!$ possibilités. Ce principe porte sur leurs rangs relatifs, pas sur l'indépendance des images.

### Q39
> [!INDICATION]
> Pour une valeur entière donnée de $M_n$, compter le nombre de seuils $i$ qu'elle dépasse. Prendre l'espérance de cette décomposition.

> [!INDICATION]
> Reconnaître dans le résultat une somme partielle de la série entière construite en partie I, évaluée en un point précis.

#### Solution

Si $M_n$ prend la valeur $m$, les seuils entiers positifs ou nuls qu'elle dépasse sont $0,1,\ldots,m-1$, soit exactement $m$ seuils. Puisque $m\leq n+1$, cette observation s'écrit, pour toute permutation,
$$
M_n=\sum_{i=0}^n\mathbf 1_{\{M_n>i\}}.
$$
La linéarité de l'espérance et Q38 donnent la formule demandée :
$$\boxed{\mathbb E(M_n)=\sum_{i=0}^n p_i.}$$

La suite des espérances est donc la suite des sommes partielles de $\sum_{i\geq 0}\alpha_i/i!$. Cette série converge vers $g(1)$, et Q9 identifie $g(1)$ à $f(1)$ car $1\in I$. D'où
$$\boxed{\lim_{n\to\infty}\mathbb E(M_n)=\frac{1+\sin(1)}{\cos(1)}.}$$

> [!PIEGE]
> Le seuil $i=n$ compte : sur une permutation entièrement alternante montante, la variable vaut $n+1$, et non $n$.

## Bilan

- **Construire puis identifier une série entière.** Le signe du reste de Taylor donne ici une majoration des sommes partielles, pas leur limite. L'équation différentielle et la valeur initiale identifient la somme ; le comportement au bord détermine ensuite le rayon exact.
- **Maîtriser les produits et leurs constantes.** La normalisation des intégrales par $I_n(0)$ simplifie la récurrence. La limite en zéro contrôle le préfacteur du produit de Q21, alors que la dérivation logarithmique ne pourrait plus détecter une erreur sur ce facteur.
- **Compter par décomposition unique.** Placer le maximum sépare le choix des valeurs des deux blocs et le choix de leur ordre. C'est le premier choix qui explique le coefficient binomial commun aux récurrences de Q5 et Q35.
- **Passer du dénombrement à l'espérance.** La probabilité d'un préfixe alternant ne dépend que de sa longueur. Sommer ces probabilités de queue ramène la dernière question à une évaluation de la série entière, sans calcul de la loi point par point.

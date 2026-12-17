# BEL BL — Mathématiques (oral, tronc commun) — 13 juin, planche 2 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/034c202a81d970f71e12972462cf488f07a13bc2#diff-75b654b0e20dcb95491cddf4ae5d376a4542e49dc2631175b88bce659a18946d) |

## Présentation du sujet

Les deux exercices sont à présenter dans l’ordre de son choix. Après **90 minutes de préparation**, l’interrogation dure environ **30 minutes**. Pour l’exposé initial sans intervention du jury, la planche recommande 10 à 15 minutes. Un exposé plus court est possible. À 15 minutes, le jury reprend la parole.

- **Exercice 1, Q1 à Q4.** Les deux premières questions s’appuient directement sur la loi exponentielle. La difficulté de Q3 tient à la consigne de majorer une probabilité sans la calculer. En Q4, il faut retrouver un événement portant sur $X$ à partir d’une inégalité de degré quatre.
- **Exercice 2.** Les questions (1a) et (1b) étudient le rôle du centrage dans la formule d’une pente. Les questions (2a) à (2c), indépendantes des précédentes, font intervenir les sommes géométriques complexes et les symétries du cercle.

On peut réserver 40 minutes par exercice et les 10 dernières minutes à la préparation de l’exposé. Dans l’exercice 2, si la question (1b) résiste, passer directement à la question (2a) et revenir ensuite à la question (1b).

## Exercice 1 — Loi exponentielle

**Rappel de cours.** Une variable $X$ de loi exponentielle de paramètre $\lambda>0$ est presque sûrement positive ou nulle. Sa fonction de répartition $F_X$ vaut 0 sur les réels négatifs. Pour $t\ge 0$, on a

$$F_X(t)=1-e^{-\lambda t}.$$

Son espérance vaut $1/\lambda$ et sa variance vaut $1/\lambda^2$.

### Q1
> [!INDICATION]
> Représenter les deux événements du conditionnement sur une même droite. Que devient leur intersection ?

> [!INDICATION]
> Écrire la probabilité de l’intervalle comme une différence de probabilités de dépassement, puis simplifier le quotient.

#### Solution

Notons $A=\{5<X\le 7\}$ et $B=\{X>1\}$. Puisque $A$ est inclus dans $B$, leur intersection est $A$.

La probabilité de $B$ vaut $e^{-\lambda}$ et elle est strictement positive. Par définition,

$$\mathbb P(A\mid B)=\frac{\mathbb P(A)}{\mathbb P(B)}.$$

Parmi les valeurs qui dépassent 5, on retire celles qui dépassent 7. On obtient

$$\mathbb P(A)=e^{-5\lambda}-e^{-7\lambda}.$$

La division par $e^{-\lambda}$ retranche une unité à chacun des deux seuils. Ainsi

$$\mathbb P(A\mid B)=e^{-4\lambda}-e^{-6\lambda}.$$

En lisant cette différence comme une probabilité d’intervalle, on conclut

$$\boxed{\mathbb P(5<X\le 7\mid X>1)=\mathbb P(4<X\le 6)}.$$

> [!METHODE]
> C’est l’absence de mémoire de la loi exponentielle. Si $X$ mesure une durée et que l’on sait qu’elle dépasse une unité, la durée restante $X-1$ a, sous cette condition, la même loi que la durée initiale.

### Q2
> [!INDICATION]
> Sur quel intervalle la fonction de répartition est-elle strictement croissante ? Vérifier que la valeur cherchée est atteinte sur cet intervalle.

> [!INDICATION]
> Isoler le terme exponentiel avant de prendre le logarithme.

#### Solution

La fonction $F_X$ est nulle sur $]-\infty,0]$. Sur $[0,+\infty[$, elle est continue, part de 0 et tend vers 1. Le théorème des valeurs intermédiaires assure l’existence d’un antécédent de $1/3$. La stricte croissance de $F_X$ sur ce dernier intervalle assure son unicité.

L’équation $F_X(x)=1/3$ s’écrit $1-e^{-\lambda x}=1/3$. On en tire

$$e^{-\lambda x}=\frac{2}{3}.$$

Le logarithme donne $-\lambda x=\ln(2/3)$. En utilisant le logarithme de l’inverse, on obtient

$$\boxed{x=\frac{1}{\lambda}\ln\!\left(\frac{3}{2}\right)}.$$

Ce seuil laisse un tiers de la probabilité à sa gauche. C’est le **quantile d’ordre $1/3$**, aussi appelé **premier tercile**.

### Q3
> [!INDICATION]
> Pour le paramètre imposé, quelle est la signification du nombre 1 dans le seuil $1+x$ ?

> [!INDICATION]
> Comparer un écart vers la droite à un écart en valeur absolue. Quelle inégalité de cours fait intervenir la variance ?

#### Solution

Pour $\lambda=1$, l’espérance et la variance de $X$ valent 1. Le seuil est donc situé à distance $x$ au-dessus de la moyenne.

**Rappel de cours.** Si $Z$ a une variance finie, l’inégalité de Bienaymé-Tchebychev donne pour tout $r>0$

$$\mathbb P\bigl(|Z-\mathbb E(Z)|\ge r\bigr)\le\frac{\operatorname{Var}(Z)}{r^2}.$$

Appliquons-la à $X$ avec $r=x$. On obtient

$$\mathbb P(|X-1|\ge x)\le\frac{1}{x^2}.$$

Lorsque $X\ge 1+x$, l’écart $X-1$ est au moins égal à $x$, donc sa valeur absolue aussi. La probabilité recherchée est ainsi majorée par celle que l’on vient de borner. Pour tout $x>0$,

$$\boxed{\mathbb P(X\ge 1+x)\le x^{-2}}.$$

> [!PIEGE]
> La majoration par 1 suffit sur $]0,1]$, où $x^{-2}$ est au moins égal à 1. Au-delà, c’est le contrôle de l’écart à la moyenne qui permet de conclure sans calculer la probabilité.

### Q4
> [!INDICATION]
> Pour quels seuils l’événement est-il impossible ? Pour les autres, réécrire la condition sur $X$ comme une inégalité du second degré en $X^2$.

> [!INDICATION]
> Compléter le carré. À chaque extraction de racine, vérifier le signe de la quantité élevée au carré.

#### Solution

On reprend $\lambda>0$ quelconque et on pose $Y=X^2+X^4$. On cherche la probabilité de l’événement $\{Y\le t\}$ pour tout réel $t$. La somme de deux puissances paires est positive ou nulle. Pour $t<0$, on a donc

$$\boxed{F_Y(t)=0}.$$

Supposons maintenant $t\ge 0$. Pour faire apparaître un carré parfait, on écrit

$$1+4Y=(1+2X^2)^2.$$

La quantité $1+2X^2$ est positive. On peut donc prendre la racine carrée des deux membres de l’inégalité transformée. La condition $Y\le t$ équivaut à

$$1+2X^2\le\sqrt{1+4t}.$$

On isole $X^2$. Le majorant obtenu est positif ou nul puisque $\sqrt{1+4t}$ est au moins égal à 1. Comme $X$ est presque sûrement positive ou nulle, il reste à imposer

$$X\le\sqrt{\frac{\sqrt{1+4t}-1}{2}}.$$

En évaluant $F_X$ à ce seuil, on trouve pour $t\ge 0$

$$\boxed{F_Y(t)=1-\exp\!\left(-\lambda\sqrt{\frac{\sqrt{1+4t}-1}{2}}\right)}.$$

> [!METHODE]
> Pour contrôler les deux racines, prendre $t=2$. La valeur $X=1$ donne précisément $Y=2$. La formule doit donc redonner $F_X(1)$, ce qui est bien le cas.

## Exercice 2 — Pente de la droite de régression

Pour $n\ge 2$, les sommes sans bornes portent sur les indices de 1 à $n$. Le sujet donne la pente

$$a=\frac{n\sum_k x_k y_k-\left(\sum_k x_k\right)\left(\sum_k y_k\right)}{n\sum_k x_k^2-\left(\sum_k x_k\right)^2}.$$

**Rappel de cours.** Si $\bar x$ désigne la moyenne des abscisses, le dénominateur $D$ s’écrit, en développant les carrés,

$$D=n\sum_k(x_k-\bar x)^2.$$

Il est donc strictement positif dès que deux abscisses sont différentes. Le sujet exclut le cas où toutes les abscisses coïncident.

### Q1a
> [!INDICATION]
> Repérer les deux termes qui disparaissent lorsque la somme des abscisses s’annule.

> [!INDICATION]
> Pour comparer les sommes restantes, multiplier chaque encadrement par l’abscisse correspondante en tenant compte de son signe.

#### Solution

L’hypothèse $\sum_k x_k=0$ simplifie à la fois le numérateur et le dénominateur. Après division par $n$, on a

$$a=\frac{\sum_k x_k y_k}{\sum_k x_k^2}.$$

Le dénominateur de cette expression est strictement positif puisque $D$ est non nul. Comparons les termes de même indice.

- Si $x_k>0$, l’ordonnée est comprise entre $x_k$ et $2x_k$. La multiplication par $x_k$ conserve l’ordre des bornes.
- Si $x_k<0$, l’ordonnée est comprise entre $2x_k$ et $x_k$. La multiplication par $x_k$ échange la borne inférieure et la borne supérieure.
- Si $x_k=0$, les deux bornes imposent $y_k=0$.

Ainsi, dans les trois cas,

$$x_k y_k\in[x_k^2,2x_k^2].$$

Après sommation, on obtient

$$\sum_k x_k y_k\in\left[\sum_k x_k^2,2\sum_k x_k^2\right].$$

La division par la somme des carrés conserve l’ordre, d’où

$$\boxed{a\in[1,2]}.$$

> [!METHODE]
> Lorsque la somme des abscisses est nulle, la pente est une moyenne des rapports $y_k/x_k$ pondérée par les $x_k^2$. On ne retient que les indices d’abscisse non nulle, les autres ne contribuant à aucune des deux sommes.

### Q1b
> [!INDICATION]
> Avec deux points d’abscisses distinctes, comparer la pente de la droite qui les joint aux pentes des droites qui les relient à l’origine.

> [!INDICATION]
> Pour deux abscisses positives distinctes, chercher si les intervalles d’ordonnées autorisées peuvent avoir un point commun.

#### Solution

Pour l’abscisse 1, les ordonnées permises forment l’intervalle $[1,2]$. Pour l’abscisse 2, elles forment $[2,4]$. On peut donc donner aux deux points la même ordonnée 2. La droite qui joint $(1,2)$ à $(2,2)$ est horizontale.

Vérifions la construction dans la formule du sujet pour **tout** $n\ge 2$. Prenons $n-1$ fois le point $(1,2)$ et une fois le point $(2,2)$. La somme des abscisses vaut $n+1$, donc elles ne sont pas centrées. La somme de leurs carrés vaut $n+3$, ce qui donne

$$D=n(n+3)-(n+1)^2.$$

Après développement, $D$ vaut $n-1$ et est strictement positif. Puisque toutes les ordonnées valent 2, leur somme vaut $2n$ et la somme des produits vaut $2(n+1)$. Les deux termes du numérateur valent donc chacun $2n(n+1)$. Il en résulte

$$\boxed{a=0}.$$

**La pente peut donc sortir de l’intervalle $[1,2]$ lorsque les abscisses ne sont plus centrées.**

### Q2a
> [!INDICATION]
> Multiplier la somme par la raison, puis écrire les deux sommes l’une sous l’autre en faisant correspondre les mêmes puissances.

#### Solution

Soit $z$ un complexe différent de 1. La somme géométrique commence ici à la puissance 1. Posons

$$S=z+z^2+\cdots+z^n.$$

En multipliant par $z$, on décale tous les exposants d’une unité et on obtient

$$zS=z^2+z^3+\cdots+z^{n+1}.$$

Dans la différence $zS-S$, les termes de degré 2 à $n$ se compensent. Il reste

$$(z-1)S=z^{n+1}-z.$$

Puisque $z-1$ est non nul, on peut diviser et conclure

$$\boxed{\sum_{k=1}^{n}z^k=\frac{z^{n+1}-z}{z-1}}.$$

### Q2b
> [!INDICATION]
> Réunir le cosinus et le sinus d’un même angle dans un nombre complexe. Comment cet angle évolue-t-il quand l’indice augmente de 1 ?

> [!INDICATION]
> Avant d’appliquer Q2a, vérifier que la raison choisie est différente de 1, puis calculer sa puissance $n$-ième.

#### Solution

Les coordonnées sont le cosinus et le sinus de l’angle $2k\pi/n$. La formule d’Euler donne

$$x_k+i y_k=e^{2i k\pi/n}.$$

Posons $\omega=e^{2i\pi/n}$. Le membre de droite est $\omega^k$.

Comme $n\ge 2$, l’angle $2\pi/n$ est strictement compris entre 0 et $2\pi$. Ainsi $\omega\ne 1$. À la puissance $n$, on retrouve un tour complet, donc $\omega^n=1$.

La formule de Q2a donne alors

$$\sum_k\omega^k=\frac{\omega(\omega^n-1)}{\omega-1}.$$

Cette somme est nulle. La partie réelle d’une somme est la somme des parties réelles, donc

$$\boxed{\sum_k x_k=0}.$$

### Q2c
> [!INDICATION]
> Revenir à la formule de la pente et utiliser Q2b. Quelle somme reste-t-il à étudier au numérateur ?

> [!INDICATION]
> Sur le cercle unité, chercher l’indice du symétrique d’un point par rapport à l’axe des abscisses. Examiner séparément les points qui se trouvent sur cet axe.

#### Solution

Par Q2b, la pente s’écrit de nouveau

$$a=\frac{\sum_k x_k y_k}{\sum_k x_k^2}.$$

Le point d’indice $n$ a pour coordonnées $(1,0)$. Son abscisse garantit que le dénominateur est strictement positif. Son ordonnée annule sa contribution au numérateur.

Pour les indices de 1 à $n-1$, considérons les angles d’indices $k$ et $n-k$. Leur somme vaut $2\pi$. Ils ont le même cosinus et des sinus opposés. Par conséquent,

$$x_{n-k}y_{n-k}=-x_k y_k.$$

Les contributions s’annulent par paires. Si $n$ est pair, le point d’indice $n/2$ est son propre symétrique. Son ordonnée vaut $\sin\pi$, donc elle est nulle. Cela couvre aussi $n=2$, où les deux points sont sur l’axe des abscisses.

Le numérateur est nul et le dénominateur strictement positif. Finalement,

$$\boxed{a=0}.$$

> [!PIEGE]
> La formule de l’angle double permet aussi d’écrire $2x_k y_k=\sin(4k\pi/n)$. Pour sommer à l’aide de Q2a, la raison serait alors $\omega^2$. Elle vaut 1 lorsque $n=2$, cas à traiter séparément avec cette méthode.

## Bilan

- **Probabilités.** Avant de calculer, chercher une inclusion d’événements comme en Q1 et Q3. Pour inverser une transformation comme en Q4, préciser sur quel intervalle la variable prend ses valeurs.
- **Régression.** Le centrage simplifie la pente en Q1a. Soustraire la moyenne des abscisses en Q1b modifierait les encadrements imposés aux ordonnées.
- **Trigonométrie.** Lorsque les angles sont régulièrement espacés, penser aux sommes géométriques complexes. Pour une somme de produits, chercher une symétrie qui change leur signe.

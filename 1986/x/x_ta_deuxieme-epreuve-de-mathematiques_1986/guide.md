# X TA — Deuxième épreuve de mathématiques 1986 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3dfc3859778fb44eaf3be4cc54e5c576180d11a5#diff-0b501fe72204f6c72a3b3b4fbd7fd2a0ef54a1f4b6b89c9ccc0ae8ee1a0d7704) |

## Présentation du sujet

Cette deuxième épreuve de mathématiques de l'option TA dure quatre heures. Ses deux parties comptent sept questions principales. La Partie I construit une formule pour l'accroissement de $f$ à partir de ses dérivées aux bornes, avec un reste intégral. Des choix de polynômes différents redonnent la formule de Taylor ou des formules symétriques. La Partie II étudie les différences de polynômes, puis retrouve la même équation aux différences pour les coefficients d'un développement limité.

Le calcul des signes et le suivi des indices concentrent la difficulté. En cas de blocage sur le reste intégral, la formule de Taylor pour les polynômes de la Partie I, Q1 d), reste accessible et fournit le point de départ de la Partie II. Dans cette seconde partie, les trois premières questions reposent sur le même calcul de différence. Garder du temps pour développer séparément les trois points de la dernière question.

## Partie I

La dérivée de la somme alternée fait apparaître une intégrale. Ensuite, la multiplicité des zéros du polynôme aux bornes détermine quelles valeurs de dérivées interviennent dans la formule.

**Rappels de cours.** La dérivée en $t$ de $f^{(k)}(x+ht)$ introduit un facteur $h$. Si une fonction est de classe $\mathcal C^1$ sur un segment, l'intégrale de sa dérivée est la différence de ses valeurs aux bornes. Pour un polynôme de degré au plus $n$, le développement de Taylor à l'ordre $n$ est une identité exacte.

### Q1

> [!INDICATION]
> Pour a) et b), dériver avec la règle du produit. Comparer le terme issu de la dérivation de $f^{(k)}(x+ht)$ au terme voisin issu de la dérivation d'un facteur polynomial. Intégrer ensuite la dérivée de $F$.

> [!INDICATION]
> Pour c), examiner la multiplicité de la racine $1$ et distinguer dans (2) le terme intégral de son préfacteur. Pour d), déterminer les coefficients du polynôme en $t$ en le dérivant en zéro.

#### Solution

**a)** L'extrémité $t=1$ fait apparaître les dérivées de $f$ en $x+h$. À l'autre extrémité, elles sont prises en $x$. Les deux évaluations donnent

$$F(1)=\sum_{k=0}^n(-1)^k h^kP^{(n-k)}(1)f^{(k)}(x+h)$$

$$F(0)=\sum_{k=0}^n(-1)^k h^kP^{(n-k)}(0)f^{(k)}(x)$$

Le point $x+ht$ parcourt le segment $[x,x+h]$, inclus dans $I$. Les fonctions $f^{(k)}$ sont de classe $\mathcal C^1$ pour $0\le k\le n$, et les facteurs polynomiaux le sont aussi. Ainsi $F$ est de classe $\mathcal C^1$ sur $I$. La règle du produit fournit

$$F'(t)=\sum_{k=0}^n(-1)^k h^kP^{(n-k+1)}(t)f^{(k)}(x+ht)+\sum_{k=0}^n(-1)^k h^{k+1}P^{(n-k)}(t)f^{(k+1)}(x+ht)$$

Dans la seconde somme, le nouvel indice $j=k+1$ parcourt les entiers de $1$ à $n+1$. Les facteurs polynomiaux et les dérivées de $f$ coïncident alors avec ceux de la première somme aux indices communs, tandis que leurs signes sont opposés. Dans la première somme, le terme d'indice zéro est nul car il contient $P^{(n+1)}$. Dans la seconde, le terme d'indice $j=n+1$ subsiste et contient le facteur $P^{(0)}=P$. On obtient

$$\boxed{F'(t)=(-1)^n h^{n+1}P(t)f^{(n+1)}(x+ht)}$$

**b)** Introduisons l'intégrale désignée dans l'énoncé par

$$R_n(h)=\int_0^1P(t)f^{(n+1)}(x+ht)\,\mathrm dt$$

En intégrant l'expression de $F'$ entre $0$ et $1$, on a

$$F(1)-F(0)=(-1)^n h^{n+1}R_n(h)$$

Calculons la même différence à partir des évaluations en a). Comme $P^{(n)}$ est constante, le terme d'indice zéro est $P^{(n)}(0)$ fois l'accroissement de $f$. Toutes les autres contributions se rangent dans la somme

$$F(1)-F(0)=P^{(n)}(0)\bigl(f(x+h)-f(x)\bigr)+\sum_{k=1}^n(-1)^kh^k\bigl(P^{(n-k)}(1)f^{(k)}(x+h)-P^{(n-k)}(0)f^{(k)}(x)\bigr)$$

On passe la somme dans l'autre membre, ce qui change le signe de chacun de ses termes. Puis on divise par $P^{(n)}(0)$, non nul puisque le degré de $P$ est exactement $n$. Cela donne (2)

$$\boxed{f(x+h)-f(x)=\sum_{k=1}^n\frac{(-1)^{k-1}h^k}{P^{(n)}(0)}\bigl(P^{(n-k)}(1)f^{(k)}(x+h)-P^{(n-k)}(0)f^{(k)}(x)\bigr)+\frac{(-1)^n h^{n+1}}{P^{(n)}(0)}R_n(h)}$$

**c)** Le polynôme $P(t)=(t-1)^n$ a une racine d'ordre $n$ en $1$. Ses dérivées d'ordre strictement inférieur à $n$ s'y annulent. Pour $0\le k\le n$,

$$P^{(n-k)}(t)=\frac{n!}{k!}(t-1)^k$$

On lit donc $P^{(n)}(0)=n!$ et $P^{(n-k)}(0)=n!(-1)^k/k!$. Dans la somme de (2), le signe devant la contribution en $x$ est $(-1)^k$. Il se compense avec le signe de $P^{(n-k)}(0)$. Dans l'intégrale, $(-1)^nP(t)$ devient $(1-t)^n$. On retrouve la **formule de Taylor avec reste intégral**

$$\boxed{f(x+h)=\sum_{k=0}^n\frac{h^k}{k!}f^{(k)}(x)+\frac{h^{n+1}}{n!}\int_0^1(1-t)^n f^{(n+1)}(x+ht)\,\mathrm dt}$$

Par définition de $M_{n+1}(f)$, la valeur absolue de la dérivée dans l'intégrale est majorée uniformément pour $t\in[0,1]$. Comme $\lvert P(t)\rvert=(1-t)^n$ sur ce segment,

$$\lvert R_n(h)\rvert\le M_{n+1}(f)\int_0^1(1-t)^n\,\mathrm dt$$

L'intégrale vaut $1/(n+1)$, d'où

$$\boxed{\lvert R_n(h)\rvert\le \frac{M_{n+1}(f)}{n+1}}$$

**d)** À $a$ fixé, écrivons $Q(a+t)=\sum_{j=0}^n b_jt^j$. Après $k$ dérivations en $t$, les monômes d'indice $j<k$ sont annulés. Les monômes d'indice $j>k$ ont encore un facteur $t$ et s'annulent en zéro. Le monôme d'indice $k$ apporte $k!b_k$, tandis que le membre de gauche évalué après dérivation vaut $Q^{(k)}(a)$. En remplaçant chaque coefficient, on obtient (3) pour tous réels $a$ et $t$

$$\boxed{Q(t+a)=Q(a)+\sum_{k=1}^n\frac{t^k}{k!}Q^{(k)}(a)}$$

> [!PIEGE]
> Dans les notations de l'énoncé, $R_n(h)$ désigne l'intégrale seule. Pour borner l'erreur de Taylor, il faut encore multiplier sa borne par $h^{n+1}/n!$. On obtient alors $h^{n+1}M_{n+1}(f)/(n+1)!$.

### Q2

> [!INDICATION]
> Pour a), développer $(1-t)^p$ et lire les coefficients en zéro à l'aide de (3). Pour l'autre borne, dériver l'identité obtenue en remplaçant $t$ par $1-t$.

> [!INDICATION]
> Pour b), chercher une dérivée dont la primitive s'annule aux deux bornes. Essayer la dérivée de $(2t-1)t^p(1-t)^p$, puis exprimer $(2t-1)^2$ à l'aide de $t(1-t)$.

> [!INDICATION]
> Pour c), utiliser le signe de $P$ sur $[0,1]$ avant de revenir à (2). Dans la somme de (2), partir de l'ordre des dérivées de $P$ aux bornes pour déterminer quelles dérivées de $f$ sont nécessaires.

#### Solution

**a)** Pour $P(t)=t^p(1-t)^p$, le binôme de Newton donne

$$P(t)=\sum_{j=0}^p(-1)^j\binom pj t^{p+j}$$

Dans (3) avec $a=0$, le coefficient de $t^k$ est $P^{(k)}(0)/k!$. Pour $0\le k<p$, ce coefficient est nul. Pour $p\le k\le2p$, le terme recherché correspond à $j=k-p$. Ainsi

$$\boxed{P^{(k)}(0)=(-1)^{k-p}k!\binom p{k-p}}$$

Pour la borne $1$, utilisons $P(1-t)=P(t)$. Chaque dérivation du membre de gauche introduit un signe moins, si bien que

$$(-1)^kP^{(k)}(1-t)=P^{(k)}(t)$$

En évaluant en zéro, pour tout $k$ de $0$ à $2p$, il vient

$$\boxed{P^{(k)}(1)=(-1)^kP^{(k)}(0)}$$

**b)** Posons $w(t)=t(1-t)$, de sorte que $I_p=\int_0^1w(t)^p\,\mathrm dt$. Pour $p\ge1$, le produit $(2t-1)w(t)^p$ vaut zéro aux deux bornes. Comme $w'(t)=1-2t$, sa dérivée vaut

$$\frac{\mathrm d}{\mathrm dt}\bigl((2t-1)w(t)^p\bigr)=2w(t)^p-p(2t-1)^2w(t)^{p-1}$$

L'intégrale de cette dérivée est nulle, d'où

$$2I_p=p\int_0^1(2t-1)^2w(t)^{p-1}\,\mathrm dt$$

L'identité $(2t-1)^2=1-4w(t)$ fait apparaître les deux puissances successives de $w$. On obtient

$$2I_p=p(I_{p-1}-4I_p)$$

En isolant $I_p$, on trouve la récurrence

$$\boxed{I_p=\frac{p}{2(2p+1)}I_{p-1}}$$

L'initialisation est $I_0=1$. Pour l'hérédité, substituer la formule au rang précédent dans la récurrence donne

$$I_p=\frac{p}{2(2p+1)}\frac{((p-1)!)^2}{(2p-1)!}$$

Après simplification des factorielles, on obtient

$$\boxed{I_p=\frac{(p!)^2}{(2p+1)!}}$$

**c)** La dérivée $f^{(2p+1)}(x+ht)$ est majorée en valeur absolue par $M_{2p+1}(f)$. Comme $P$ est positif ou nul sur le segment d'intégration, l'intégrale de $\lvert P\rvert$ vaut $I_p$. D'où

$$\boxed{\lvert R_{2p}(h)\rvert\le \frac{(p!)^2}{(2p+1)!}M_{2p+1}(f)}$$

Pour $n=2$, le terme d'indice $k=2$ disparaît puisque $P$ s'annule aux bornes. La dérivée $P'$ vaut $1$ à gauche et $-1$ à droite. On utilise ces valeurs pour le premier terme de la somme. Le diviseur commun est $P''(0)=-2$. Cela donne

$$\boxed{f(x+h)-f(x)=\frac h2\bigl(f'(x)+f'(x+h)\bigr)-\frac{h^3}{2}R_2(h)}$$

Comme $I_1=1/6$, le terme de reste est majoré en valeur absolue par $h^3M_3(f)/12$.

Pour $n=4$, on développe $P(t)=t^2-2t^3+t^4$. Comme $P$ et $P'$ s'annulent aux bornes, la somme se réduit aux deux premiers termes. La dérivée troisième vaut respectivement $-12$ et $12$ aux bornes. La dérivée seconde y vaut $2$ et la dérivée quatrième vaut $24$. La formule devient

$$\boxed{f(x+h)-f(x)=\frac h2\bigl(f'(x)+f'(x+h)\bigr)-\frac{h^2}{12}\bigl(f''(x+h)-f''(x)\bigr)+\frac{h^5}{24}R_4(h)}$$

Comme $I_2=1/30$, le terme de reste est majoré en valeur absolue par $h^5M_5(f)/720$.

La première somme de bord est la règle des trapèzes pour l'intégrale de $f'$ sur $[x,x+h]$. La seconde la corrige par une différence de valeurs de $f''$. Pour un pas qui tend vers zéro, le reste est respectivement d'ordre $O(h^3)$ ou $O(h^5)$ sous les hypothèses de dérivabilité correspondantes. Il s'annule lorsque $f$ est un polynôme de degré au plus $2$ ou $4$, respectivement.

> [!METHODE]
> Un zéro d'ordre $p$ annule les dérivées de $P$ d'ordre strictement inférieur à $p$. Dans (2), la dérivée $P^{(n-k)}$ est d'ordre $2p-k$ ; elle s'annule aux bornes dès que $2p-k<p$, c'est-à-dire pour $k>p$, et ces termes disparaissent. Pour les termes restants, la symétrie de $P$ fait apparaître une somme des valeurs aux bornes pour les dérivées d'ordre impair et une différence pour celles d'ordre pair.

## Partie II

Les premières questions décrivent l'action de $P(t)\mapsto P(t+1)-P(t)$ sur les monômes. La dernière construit des polynômes qui vérifient une équation de cette forme à partir d'un produit de développements limités.

**Rappels de cours.** Les colonnes d'une matrice représentent les images des vecteurs de la base de départ. Des polynômes non nuls de degrés distincts forment une famille libre, car dans une combinaison non triviale le terme de plus haut degré subsiste. Les coefficients d'un développement limité à ordre fixé sont uniques.

### Q1

> [!INDICATION]
> Développer $P(t+1)$ et $P(t)$ avec (3), puis comparer. Pour la dernière conclusion, examiner ce que donne le binôme de Newton sur le terme dominant de $P$.

#### Solution

Notons $\Delta P(t)=P(t+1)-P(t)$. Dans (3), prendre $a=1$ pour la première évaluation et $a=0$ pour la seconde. En les soustrayant, on obtient

$$\Delta P(t)=\sum_{k=0}^n\frac{t^k}{k!}\bigl(P^{(k)}(1)-P^{(k)}(0)\bigr)$$

Toutes les différences de dérivées sont nulles par hypothèse, donc

$$\boxed{P(t+1)=P(t)}$$

Supposons que le terme dominant de $P$ soit $bt^d$, avec $d\ge1$. La différence des termes dominants est alors $b((t+1)^d-t^d)$. Le terme en $t^d$ s'y annule et celui en $t^{d-1}$ a pour coefficient $bd$. Les monômes de degré au plus $d-1$ ne peuvent apporter de terme de degré $d-1$ dans la différence. Ainsi $\Delta P$ serait non nul. **Le polynôme $P$ est donc constant, et les hypothèses excluent tout polynôme de degré exactement $n\ge1$.**

> [!METHODE]
> On peut aussi exploiter la périodicité en évaluant $P$ aux entiers successifs. Le polynôme $P-P(0)$ s'annule alors en une infinité de points, donc il est nul.

### Q2

> [!INDICATION]
> Reprendre la différence des deux développements polynomiaux de Q1. Pour le coefficient d'ordre maximal, utiliser le degré de $P$.

#### Solution

Les hypothèses sur les dérivées de $P$ annulent les coefficients de $\Delta P$ du terme constant au degré $n-2$. En outre, le coefficient de degré $n$ est nul, car la dérivée $n$-ième de $P$ est constante et prend la même valeur aux deux bornes. Le développement ne garde que le coefficient de degré $n-1$, d'où (4)

$$\boxed{P(t+1)-P(t)=Ct^{n-1}}$$

Le coefficient se lit dans le développement de Q1

$$\boxed{C=\frac{P^{(n-1)}(1)-P^{(n-1)}(0)}{(n-1)!}}$$

Pour $n=1$, aucune égalité aux bornes n'est imposée. La différence d'un polynôme affine est constante et le calcul ci-dessus reste valable avec $0!=1$.

### Q3

> [!INDICATION]
> Développer $u(X^j)$ pour lire sa colonne et relever son degré. Utiliser ensuite le théorème du rang et la dimension de l'espace où se trouvent les images.

> [!INDICATION]
> Pour les conditions (4) et (5), chercher d'abord un antécédent de $CX^{n-1}$. Examiner l'effet de l'ajout d'une constante sur $u(P)$ et sur $P(0)$.

#### Solution

L'espace $E=\mathbb R_n[X]$ a pour base $\mathcal B=(1,X,\ldots,X^n)$ et donc pour dimension $n+1$. La substitution $P(X)\mapsto P(X+1)$ et la soustraction de $P$ sont linéaires. La différence garde un degré inférieur ou égal à $n$, donc $u$ est bien un endomorphisme de $E$.

Pour la première colonne, $u(1)=0$. Pour chacune des autres colonnes, le binôme de Newton donne, pour $1\le j\le n$,

$$u(X^j)=\sum_{i=0}^{j-1}\binom ji X^i$$

Dans la matrice

$$\boxed{\operatorname{Mat}_{\mathcal B}(u)=\bigl(A_{ij}\bigr)_{0\le i,j\le n},\qquad A_{ij}=\binom ji\ \text{si}\ i<j,\qquad A_{ij}=0\ \text{sinon}}$$

on a $A_{ij}=\binom ji$ lorsque $i<j$. Les entrées restantes sont nulles. Par exemple, pour $n=3$, la base $(1,X,X^2,X^3)$ donne

$$\operatorname{Mat}_{\mathcal B}(u)=\begin{pmatrix}0&1&1&1\\0&0&2&3\\0&0&0&3\\0&0&0&0\end{pmatrix}$$

Les images $u(X^j)$ pour $1\le j\le n$ sont de degré $j-1$. Leurs degrés sont distincts, donc elles sont linéairement indépendantes. Elles engendrent l'image par linéarité. Celle-ci est incluse dans $\mathbb R_{n-1}[X]$, de même dimension $n$. Ainsi

$$\boxed{\operatorname{rg}u=n}$$

$$\boxed{\operatorname{Im}u=\mathbb R_{n-1}[X]}$$

Le théorème du rang donne $\dim\ker u=1$. Les polynômes constants sont dans le noyau et forment une droite vectorielle. D'où

$$\boxed{\ker u=\mathbb R\cdot1}$$

Le second membre $CX^{n-1}$ de (4) appartient à l'image. Soit $P_0$ un de ses antécédents. Tous les antécédents s'obtiennent en ajoutant un élément du noyau à $P_0$. La condition (5) choisit précisément la constante $-P_0(0)$. **On obtient exactement une solution pour tout $C\in\mathbb R$.** Elle est de degré $n$ si $C\ne0$, puisque la différence abaisse le degré d'une unité. Si $C=0$, la seule constante qui s'annule en zéro est le polynôme nul. La propriété du degré exclut également des solutions de degré supérieur à $n$.

### Q4

> [!INDICATION]
> Écrire (4) à chaque entier de $0$ à $q-1$ et chercher ce qui se simplifie quand on additionne. Pour calculer les deux sommes de puissances, essayer le même procédé sur les différences de carrés, puis de cubes.

#### Solution

Pour $q\ge1$, on additionne les égalités de la relation (4) prises en $t=j$ pour $0\le j<q$. Tous les termes intérieurs $P(j)$ se compensent. La condition $P(0)=0$ donne

$$\boxed{P(q)=C\sum_{j=0}^{q-1}j^{n-1}}$$

La formule vaut aussi pour $q=0$, avec la convention de la somme vide.

Pour $n=2$, on veut sommer les entiers. En développant $(j+1)^2-j^2$ et en sommant, on trouve

$$q^2=2\sum_{j=0}^{q-1}j+q$$

La somme vaut donc $q(q-1)/2$. Pour $n=3$, on utilise la différence des cubes

$$q^3=3\sum_{j=0}^{q-1}j^2+3\sum_{j=0}^{q-1}j+q$$

En remplaçant la somme des entiers par la valeur précédente et en factorisant, on trouve

$$\sum_{j=0}^{q-1}j^2=\frac{q(q-1)(2q-1)}6$$

Les membres de droite donnent des polynômes en $q$. Pour chaque valeur de $n$, le polynôme proposé coïncide avec $P$ pour tous les entiers $q\ge0$. La différence est donc un polynôme nul. Pour tout réel $t$, il vient, au rang $n=2$,

$$\boxed{P(t)=\frac C2\,t(t-1)}$$

et au rang $n=3$,

$$\boxed{P(t)=\frac C6\,t(t-1)(2t-1)}$$

### Q5

> [!INDICATION]
> Pour a), partir de la série entière de l'exponentielle et comparer les termes consécutifs après division par $t$. Pour b), écrire $g_x$ comme quotient par $h$ et examiner le signe du dénominateur sur $\mathbb R$.

> [!INDICATION]
> Soustraire les expressions de $g_{x+1}$ et $g_x$ pour $t\ne0$, puis comparer leurs développements limités. Pour étudier la dépendance en $x$, isoler dans $g_x$ le facteur $e^{xt}$ et développer les deux facteurs.

> [!INDICATION]
> Pour la dernière relation, multiplier $g_x$ par la série trouvée en a). Repérer le couple d'indices qui produit une puissance donnée de $t$.

#### Solution

**a)** La série entière de l'exponentielle converge pour tout réel $t$. Après suppression du terme de degré zéro puis division par $t$ pour $t\ne0$, elle donne

$$\boxed{h(t)=\sum_{m=0}^{\infty}\frac{t^m}{(m+1)!}}$$

Cette série vaut $1$ en zéro, soit la valeur de prolongement prescrite par l'énoncé. Pour tout $t\ne0$, le rapport des valeurs absolues de deux termes consécutifs est $\lvert t\rvert/(m+2)$, qui tend vers zéro quand $m$ tend vers l'infini. **Le rayon de convergence est $+\infty$.**

**b)** Puisque $h$ est somme d'une série entière de rayon infini, elle est de classe $\mathcal C^\infty$ sur $\mathbb R$. Pour $t\ne0$, les réels $e^t-1$ et $t$ ont le même signe par stricte croissance de l'exponentielle. En zéro, $h$ vaut $1$. Le dénominateur $h(t)$ est donc strictement positif partout. L'écriture

$$g_x(t)=\frac{e^{xt}}{h(t)}$$

est valide pour tout $t$ et montre que $g_x$ appartient à $\mathcal C^\infty(\mathbb R)$. À $x$ fixé, la formule de Taylor-Young donne pour chaque entier $p\ge0$

$$g_x(t)=\sum_{k=0}^p a_k(x)t^k+o(t^p)$$

Ici $a_k(x)=g_x^{(k)}(0)/k!$, avec dérivation en $t$, et $a_0(x)=1$.

Pour $t\ne0$, dans la différence $g_{x+1}(t)-g_x(t)$, la différence des numérateurs est $t e^{xt}(e^t-1)$. La simplification du dénominateur donne

$$g_{x+1}(t)-g_x(t)=t e^{xt}$$

En zéro, les deux membres sont nuls, donc l'identité est valable sur $\mathbb R$. Le coefficient de $t^k$ du membre de droite est celui de $t^{k-1}$ dans le développement de $e^{xt}$. Par unicité des coefficients, on obtient pour $k\ge1$

$$\boxed{a_k(x+1)-a_k(x)=\frac{x^{k-1}}{(k-1)!}}$$

Pour déterminer la dépendance en $x$, on écrit

$$g_x(t)=e^{xt}g_0(t)$$

Les coefficients du développement de $g_0$ sont les nombres $a_j(0)$. Pour le produit à l'ordre $k$, le terme de degré $j$ du premier facteur se combine au terme de degré $k-j$ du second. D'où

$$a_k(x)=\sum_{j=0}^k\frac{x^j}{j!}a_{k-j}(0)$$

Chaque terme est un monôme en $x$. Celui de plus haut degré vient de $j=k$ et a pour coefficient $a_0(0)/k!=1/k!$. **Ainsi $a_k$ est un polynôme de degré exactement $k$ et de coefficient dominant $1/k!$.**

Enfin, on multiplie l'expression de $g_x$ par $h$ pour retrouver $e^{xt}$. Dans le produit, la puissance $t^{k-1}$ provient des termes d'indices $q$ et $k-1-q$ des deux facteurs. Le coefficient du terme de $h$ d'indice $k-1-q$ vaut $1/(k-q)!$. L'identification du coefficient du membre de droite donne, pour tout $k\ge1$,

$$\boxed{\sum_{q=0}^{k-1}\frac{a_q(x)}{(k-q)!}=\frac{x^{k-1}}{(k-1)!}}$$

Cette relation donne par exemple $a_1(x)=x-1/2$ au rang $k=2$, en utilisant $a_0(x)=1$.

> [!PIEGE]
> L'équation aux différences détermine un polynôme à une constante près dans l'espace des polynômes. Parmi les fonctions, toute fonction $1$-périodique peut s'ajouter à une solution. C'est le produit des développements limités qui justifie ici que $a_k$ est polynomial.

## Bilan

- Dans une somme alternée à dériver, réindexer une seule des deux sommes et vérifier séparément les indices extrêmes. La même technique identifie les termes qui restent dans une somme télescopique.
- Pour construire une formule aux bornes, choisir le polynôme en fonction des dérivées à faire disparaître. Un zéro d'ordre $n$ en une borne donne Taylor à l'autre borne. Deux zéros d'ordre $p$ permettent d'utiliser simultanément les valeurs aux deux bornes.
- Pour une équation polynomiale aux différences, déterminer le noyau, l'image et la normalisation. Pour $k\ge1$, le polynôme $a_k-a_k(0)$ est la solution de (4) et (5) au rang $k$. Sa constante vaut $1/(k-1)!$.
- Pour un produit de développements limités, fixer d'abord la puissance recherchée, puis sommer les produits de coefficients dont les degrés s'additionnent à cette puissance.

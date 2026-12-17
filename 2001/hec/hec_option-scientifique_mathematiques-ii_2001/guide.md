# HEC Option scientifique — Mathématiques II 2001 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |

## Présentation du sujet

Une compagnie encaisse des primes régulièrement et verse des indemnités à des dates imprévisibles. Comment son capital initial influe-t-il sur le risque de déficit ? L’épreuve du 9 mai 2001 part de la loi des délais entre sinistres et aboutit à une formule exacte lorsque les primes dépassent en moyenne les coûts.

L’épreuve dure **quatre heures**, sans document, calculatrice ni matériel électronique. Seule la règle graduée est autorisée. Les 19 questions se décomposent en 38 étapes. Chaque solution reprend le repère imprimé. Le tableau propose une répartition du temps qui réserve dix minutes à la relecture.

| Partie | Repères | Travail principal | Temps indicatif |
|---|---|---|---|
| I | Q1 à Q8 | Passer des dates des sinistres à leur nombre | 40 min |
| II | Q9 à Q17 | Calculer une densité puis la probabilité de deux événements liés | 60 min |
| III | Q18 à Q27 | Comparer les trajectoires et étudier deux régimes de primes | 55 min |
| IV | Q28 à Q38 | Encadrer le risque puis résoudre une équation intégrale | 75 min |

**Pour organiser la recherche.** Les calculs de moments de Q1 et Q21–Q22 sont directs. Pour avancer en cas de blocage, la dérivée utilisée en Q15 et l’équation de Q20 sont admises. Q30 est indépendante de la récurrence. Réserver du temps à l’ordre des limites en Q27 et à l’unicité en Q37.

**Notations.** Le délai $\Delta_i$ précède le sinistre de coût $C_i$. Toutes ces variables sont indépendantes. Les délais suivent une loi exponentielle de moyenne $1$ et les coûts une loi exponentielle de moyenne $c>0$. Avec $T_0=0$, la date du $n$-ième sinistre est

$$
T_n=\sum_{i=1}^{n}\Delta_i.
$$

## Partie I — Étude d’une variable aléatoire

On montre d’abord que le nombre de sinistres avant une date fixée est presque sûrement fini. On relie ensuite la fonction de répartition du compteur à celle d’une date de sinistre.

**Rappel de cours.** Pour une loi exponentielle de taux $\beta>0$, la probabilité de dépasser $x\ge 0$ vaut $e^{-\beta x}$. L’espérance vaut $1/\beta$ et la variance $1/\beta^2$.

### Q1
> [!INDICATION]
> Écrire la date comme une somme de délais. Quel calcul requiert l’indépendance ?

#### Solution

**I.1** L’espérance est linéaire. L’indépendance des délais annule leurs covariances deux à deux, donc leurs variances s’ajoutent aussi.

Chacun des $n$ délais a pour espérance et pour variance $1$. Ainsi,

$$
\boxed{\mathbb E(T_n)=n.}
$$

$$
\boxed{\operatorname{Var}(T_n)=n.}
$$

Au rang zéro, $T_0$ est constante et nulle, ce qui donne les mêmes formules.

### Q2
> [!INDICATION]
> Placer $T_n$, $t$ et la moyenne de $T_n$ sur un axe, dans le cas où l’événement de départ est réalisé.

#### Solution

**I.2 a)** On fixe $t\ge 0$ et un entier $n>t$. Lorsque $T_n<t$, la date observée est à gauche du seuil, lui-même à gauche de la moyenne. Sur cet événement,

$$
\begin{aligned}
|T_n-n|&=n-T_n\\
&>n-t.
\end{aligned}
$$

On en déduit en particulier

$$
\boxed{[T_n<t]\subseteq [\,|T_n-n|\ge n-t\,].}
$$

### Q3
> [!INDICATION]
> Appliquer Bienaymé-Tchebychev avec la distance du seuil à la moyenne. Comparer ensuite les degrés en $n$.

#### Solution

**I.2 b)** Pour toute variable $X$ de variance finie et tout $s>0$, l’inégalité de Bienaymé-Tchebychev s’écrit

$$
\mathbb P\left(|X-\mathbb E(X)|\ge s\right)\le \frac{\operatorname{Var}(X)}{s^2}.
$$

Ici on prend $s=n-t$, strictement positif pour les indices considérés. Les deux premières questions donnent

$$
\begin{aligned}
\mathbb P(T_n<t)&\le \mathbb P(|T_n-n|\ge n-t)\\
&\le \frac{n}{(n-t)^2}.
\end{aligned}
$$

Pour $t$ fixé, ce dernier quotient est équivalent à $1/n$. Par positivité de la probabilité,

$$
\boxed{\lim_{n\to+\infty}\mathbb P(T_n<t)=0.}
$$

> [!METHODE]
> Comparer la distance du seuil à la moyenne et l’écart type. Ici, la première est de l’ordre de $n$ et le second vaut $\sqrt n$. Cet écart explique l’efficacité de la majoration.

### Q4
> [!INDICATION]
> Examiner ce que la réalisation de $[T_{k+1}<t]$ impose à la date précédente.

#### Solution

**I.2 c)** Si le sinistre de rang $k+1$ est déjà survenu avant $t$, celui de rang $k$ aussi. Les événements $[T_k<t]$ forment donc une suite décroissante.

**Rappel de cours.** Pour une suite décroissante d’événements, la probabilité de l’intersection est la limite des probabilités. Par Q3,

$$
\begin{aligned}
\mathbb P\left(\bigcap_{k=1}^{+\infty}[T_k<t]\right)&=\lim_{k\to+\infty}\mathbb P(T_k<t)\\
&=0.
\end{aligned}
$$

Ainsi **l’intersection est négligeable**.

### Q5
> [!INDICATION]
> Décrire séparément les antécédents des valeurs strictement positives du compteur et celui de zéro.

> [!INDICATION]
> L’énoncé prévoit un compteur nul dans deux circonstances. Pour étudier le cas où tous les indices conviennent, appliquer Q4 à un seuil un peu plus grand que $t$.

#### Solution

**I.3** Notons $A_k=[T_k\le t]$. Les dates étant croissantes, si une infinité d’indices conviennent, tous les indices conviennent. Cela correspond à l’événement

$$
E_t=\bigcap_{k=1}^{+\infty}A_k.
$$

Or, pour chaque $k$, l’inégalité $T_k\le t$ entraîne $T_k<t+1$. D’après Q4 appliquée à $t+1$, on a $\mathbb P(E_t)=0$.

Pour $n\ge 1$, le compteur vaut $n$ si et seulement si le sinistre de rang $n$ a eu lieu et le suivant reste à venir. Ainsi,

$$
[N(t)=n]=A_n\cap[T_{n+1}>t].
$$

Le compteur vaut zéro avant le premier sinistre ou, par convention, sur $E_t$. D’où la réunion disjointe

$$
[N(t)=0]=[T_1>t]\cup E_t.
$$

Toutes ces fibres sont mesurables par stabilité de la tribu. Pour tout réel $s$, leur réunion sur les indices au plus égaux à $s$ donne l’événement $[N(t)\le s]$. Ainsi **$N(t)$ est une variable aléatoire réelle**. Comme $E_t$ est négligeable,

$$
\boxed{\mathbb P(N(t)=0)=\mathbb P(T_1>t).}
$$

> [!PIEGE]
> La stricte croissance d’une suite de dates ne suffit pas à exclure une accumulation en temps fini. Par exemple, les dates $1-2^{-n}$ sont toutes inférieures à $1$. C’est la question probabiliste Q4 qui permet d’écarter ce cas ici.

### Q6
> [!INDICATION]
> Reconnaître une somme d’exponentielles de même taux. Pour retrouver sa densité, ajouter un délai par convolution.

#### Solution

**I.4 a)** Pour $n\ge 1$, la somme suit **la loi gamma de forme $n$ et de taux $1$**, aussi appelée loi d’Erlang quand la forme est entière. On choisit la densité nulle sur $]-\infty,0]$ et donnée pour $x>0$ par

$$
\boxed{f_{T_n}(x)=\frac{x^{n-1}}{(n-1)!}e^{-x}.}
$$

Pour $n=1$, on retrouve la densité de $\Delta_1$. Supposons la formule établie pour $T_n$. La variable $\Delta_{n+1}$ est indépendante de la somme des délais précédents.

Les arguments $u$ et $x-u$ des deux densités sont simultanément positifs pour $u\in]0,x[$. La convolution donne alors pour $x>0$

$$
\begin{aligned}
f_{T_{n+1}}(x)&=\int_0^x\frac{u^{n-1}}{(n-1)!}e^{-u}e^{-(x-u)}\,du\\
&=\frac{e^{-x}}{(n-1)!}\int_0^x u^{n-1}\,du\\
&=\frac{x^n}{n!}e^{-x}.
\end{aligned}
$$

Pour $x\le 0$, l’intégrale de convolution est nulle, ce qui achève la récurrence.

### Q7
> [!INDICATION]
> Dans le reste intégral, changer de variable de façon à réunir les deux exponentielles. Chercher quelle date a pour densité l’intégrande obtenu.

> [!INDICATION]
> Intégrer par parties pour faire baisser l’exposant de la puissance. Pour la seconde égalité, identifier le premier sinistre qui ferait dépasser le nombre fixé.

#### Solution

**I.4 b)** Soit $t>0$. Pour $n\ge 0$, notons $I_n$ le terme intégral de la formule demandée, facteur $e^{-t}$ compris. Le changement de variable $v=t-u$ permet d’utiliser Q6, car

$$
\begin{aligned}
I_n&=e^{-t}\int_0^t\frac{(t-u)^n}{n!}e^u\,du\\
&=\int_0^t\frac{v^n}{n!}e^{-v}\,dv\\
&=\mathbb P(T_{n+1}\le t).
\end{aligned}
$$

Pour $n\ge 1$, dérivons la puissance et prenons $-e^{-v}$ comme primitive de $e^{-v}$. L’intégration par parties donne

$$
\begin{aligned}
I_n&=\left[-\frac{v^n}{n!}e^{-v}\right]_0^t+\int_0^t\frac{v^{n-1}}{(n-1)!}e^{-v}\,dv\\
&=I_{n-1}-\frac{t^n}{n!}e^{-t}.
\end{aligned}
$$

Comme $I_0=1-e^{-t}$, en sommant les différences on obtient

$$
\boxed{1=\sum_{k=0}^n\frac{t^ke^{-t}}{k!}+e^{-t}\int_0^t\frac{(t-u)^n}{n!}e^u\,du.}
$$

Hors de $E_t$, il y a au plus $n$ sinistres si et seulement si le sinistre de rang $n+1$ n’a pas encore eu lieu. Puisque $E_t$ est négligeable,

$$
\begin{aligned}
\mathbb P(N(t)\le n)&=1-I_n\\
&=\boxed{e^{-t}\sum_{k=0}^{n}\frac{t^k}{k!}}.
\end{aligned}
$$

> [!METHODE]
> On peut aussi reconnaître dans la première égalité la formule de Taylor avec reste intégral pour l’exponentielle entre $0$ et $t$, multipliée par $e^{-t}$.

### Q8
> [!INDICATION]
> Passer des probabilités cumulées aux probabilités ponctuelles par différence. Examiner à part la date initiale.

#### Solution

**I.4 c)** Si $t>0$, Q5 et la loi de $T_1$ donnent $\mathbb P(N(t)=0)=e^{-t}$. Pour tout entier $n\ge 1$, la différence des sommes de Q7 donne

$$
\begin{aligned}
\mathbb P(N(t)=n)&=\mathbb P(N(t)\le n)-\mathbb P(N(t)\le n-1)\\
&=e^{-t}\frac{t^n}{n!}.
\end{aligned}
$$

On reconnaît **la loi de Poisson de paramètre $t$**. Pour $t=0$, le premier délai est strictement positif, donc le compteur est nul avec probabilité un. C’est la loi de Poisson de paramètre nul.

> [!PIEGE]
> Un sinistre survenu à la date exacte $t$ est déjà compté. Cette convention fait intervenir une inégalité stricte pour la date du prochain sinistre en Q7 et garantit que $N(T_n)=n$ dans la suite du problème.

## Partie II — Étude de la probabilité d’être en déficit après le premier ou le second sinistre

Le capital initial $a$ peut être négatif. Les primes augmentent le capital au débit $r>0$. Pour $a$ fixé, on abrège $K_a$ en $K$. Avec la convention de la somme vide, le capital à la date $t$ s’écrit

$$
K(t)=a+rt-\sum_{i=1}^{N(t)}C_i.
$$

Entre deux règlements, le montant encaissé est $r\Delta_i$. La perte nette au règlement suivant est donc $L_i=C_i-r\Delta_i$. Les couples $(C_i,\Delta_i)$ sont indépendants et de même loi, donc les pertes aussi. Comme $N(T_n)=n$, le capital au rang $n$ vaut

$$
K(T_n)=a-\sum_{i=1}^{n}L_i.
$$

On note $D_n(a)$ l’événement $[K_a(T_n)<0]$ et on pose $d=c+r$. Il faut d’abord connaître la loi d’une perte nette, puis tenir compte du fait que la première perte entre dans les deux capitaux.

### Q9
> [!INDICATION]
> Déterminer le signe de la variable étudiée, puis écrire sa fonction de répartition sur chaque demi-droite. Surveiller le sens de l’inégalité lors de la division.

#### Solution

**II.1 a)** Posons $Y=-r\Delta_1$. La variable $Y$ est négative, donc sa fonction de répartition vaut $1$ pour $y\ge 0$. Pour $y<0$, la division par $-r$ renverse le sens de l’inégalité et donne

$$
\begin{aligned}
\mathbb P(Y\le y)&=\mathbb P(\Delta_1\ge -y/r)\\
&=e^{y/r}.
\end{aligned}
$$

La fonction de répartition est continue, de classe $\mathcal C^1$ de chaque côté de zéro. On la dérive hors de zéro et on choisit la densité nulle à l’origine, ce qui donne

$$
\boxed{f_Y(y)=\frac1r e^{y/r}\mathbf 1_{]-\infty,0[}(y).}
$$

### Q10
> [!INDICATION]
> Voir $L_1$ comme la somme de deux variables indépendantes dont les densités sont connues.

> [!INDICATION]
> Choisir le coût comme variable d’intégration. Croiser les contraintes sur son signe et sur celui de $Y$.

#### Solution

**II.1 b)** La loi du coût est exponentielle de moyenne $c$. Sa densité sur $]0,+\infty[$ est $u\mapsto e^{-u/c}/c$.

**Rappel de cours.** La densité d’une somme de variables indépendantes s’obtient par convolution des densités. Ici $u$ doit être positif et $x-u$ négatif. Il faut intégrer à partir de $\max(0,x)$.

En utilisant Q9 puis en regroupant les termes en $u$, il vient

$$
\begin{aligned}
f(x)&=\frac1{cr}\int_{\max(0,x)}^{+\infty}e^{-u/c}e^{(x-u)/r}\,du\\
&=\frac{e^{x/r}}{cr}\int_{\max(0,x)}^{+\infty}e^{-(1/c+1/r)u}\,du\\
&=\frac1d\exp\left(\frac xr-\frac{d}{cr}\max(0,x)\right).
\end{aligned}
$$

Si $x\le 0$, la borne inférieure vaut zéro et

$$
\boxed{f(x)=\frac1d e^{x/r}.}
$$

Si $x\ge 0$, la borne inférieure vaut $x$ et

$$
\boxed{f(x)=\frac1d e^{-x/c}.}
$$

Les deux formules donnent $1/d$ à l’origine. **La densité ainsi choisie est continue sur $\mathbb R$.**

> [!METHODE]
> Contrôler les masses des deux demi-droites. La densité s’intègre en $r/d$ à gauche et en $c/d$ à droite. Leur somme vaut $1$ et la masse des pertes positives augmente avec le coût moyen.

### Q11
> [!INDICATION]
> Pour un seuil négatif, intégrer la densité depuis la gauche. Pour un seuil positif, commencer par la probabilité de dépassement.

> [!INDICATION]
> Exprimer le déficit au premier règlement par une condition sur la perte nette et le capital initial.

#### Solution

**II.1 c)** Écrivons $F(a)=\mathbb P(L_1\le a)$ et $p_1(a)=\mathbb P(D_1(a))$. Le capital juste après le premier sinistre est $a-L_1$. Il est strictement négatif si $L_1>a$, donc $p_1(a)=1-F(a)$.

Pour $a\le 0$, l’intégration de la branche négative donne

$$
\begin{aligned}
F(a)&=\frac1d\int_{-\infty}^{a}e^{x/r}\,dx\\
&=\frac rd e^{a/r}.
\end{aligned}
$$

On en déduit

$$
\boxed{p_1(a)=1-\frac rd e^{a/r}.}
$$

Pour $a>0$, on part de la masse à droite de $a$ pour écrire

$$
\begin{aligned}
1-F(a)&=\frac1d\int_{a}^{+\infty}e^{-x/c}\,dx\\
&=\frac cd e^{-a/c}.
\end{aligned}
$$

On en déduit $F(a)=1-(c/d)e^{-a/c}$ et

$$
\boxed{p_1(a)=\frac cd e^{-a/c}.}
$$

En zéro, les deux expressions de $p_1$ donnent $c/d$. On peut donc employer la dernière formule pour tout $a\ge 0$.

### Q12
> [!INDICATION]
> Traduire l’accroissement de $g$ par la probabilité d’un événement où la première perte est dans un intervalle de longueur $h$.

> [!INDICATION]
> Remplacer le seuil aléatoire imposé à la seconde perte par chacune de ses bornes sur cet intervalle. L’indépendance s’applique une fois les seuils devenus déterministes.

#### Solution

**II.2 a)** Fixons $x$ réel et $h>0$. On étudie la fonction $g(x)=\mathbb P([L_1\le x]\cap[L_1+L_2\le a])$.

Notons $J_h=[x<L_1\le x+h]$. Seule la première contrainte change lorsqu’on passe de $x$ à $x+h$. L’événement initial est inclus dans le nouveau et

$$
g(x+h)-g(x)=\mathbb P(J_h\cap[L_2\le a-L_1]).
$$

Sur $J_h$, on a $a-L_1\ge a-x-h$. Imposer $L_2\le a-x-h$ suffit donc à garantir que la somme est au plus $a$. Comme $J_h$ dépend seulement de $L_1$, l’indépendance donne la minoration

$$
\boxed{g(x+h)-g(x)\ge\mathbb P(J_h)\mathbb P(L_2\le a-x-h).}
$$

Toujours sur $J_h$, on a $a-L_1<a-x$. Respecter le seuil $a-L_1$ impose donc $L_2<a-x$. L’indépendance donne cette fois la majoration

$$
\boxed{g(x+h)-g(x)\le\mathbb P(J_h)\mathbb P(L_2<a-x).}
$$

> [!PIEGE]
> Les pertes cumulées $L_1$ et $L_1+L_2$ ont pour covariance la variance de $L_1$, strictement positive. On ne peut donc pas invoquer leur indépendance pour calculer $g(x)$.

### Q13
> [!INDICATION]
> Diviser les deux inégalités de Q12 par $h$. Reconnaître un taux d’accroissement commun aux bornes et utiliser la régularité de la densité.

#### Solution

**II.2 b)** Comme $L_2$ a une densité, les inégalités stricte et large à seuil fixé ont même probabilité. Les deux bornes de Q12 utilisent donc $F$.

La probabilité de $J_h$ vaut $F(x+h)-F(x)$. Posons

$$
u_h=\frac{F(x+h)-F(x)}h.
$$

Pour $h>0$, Q12 donne

$$
\begin{aligned}
\frac{g(x+h)-g(x)}h&\ge u_h F(a-x-h),\\
\frac{g(x+h)-g(x)}h&\le u_h F(a-x).
\end{aligned}
$$

Puisque $f$ est continue, $F$ est dérivable sur toute la droite avec $F'=f$, même à l’origine.

Ainsi $u_h$ tend vers $f(x)$ quand $h$ tend vers zéro à droite. Les deux bornes ont la même limite par continuité de $F$. Par encadrement,

$$
\boxed{g'_d(x)=f(x)F(a-x).}
$$

L’énoncé admet que la dérivée ordinaire existe avec cette même expression. On peut aussi appliquer Q12 à l’intervalle $]x-h,x]$ pour obtenir la dérivée à gauche.

### Q14
> [!INDICATION]
> Lorsque $n$ augmente, suivre le déplacement de la borne $-n$. Identifier la réunion des événements ainsi obtenus.

#### Solution

**II.3 a)** Posons $B=[L_1\le a]\cap[L_1+L_2\le a]$. Pour l’événement où la première perte est en outre strictement supérieure à $-n$, on écrit

$$
B_n=B\cap[-n<L_1].
$$

La contrainte s’assouplit quand $n$ augmente. Comme $L_1$ est finie, toute issue de $B$ finit par appartenir aux $B_n$. Ces événements croissent donc vers $B$. Par continuité croissante de la probabilité,

$$
\boxed{\mathbb P(B)=\lim_{n\to+\infty}\mathbb P(B_n).}
$$

### Q15
> [!INDICATION]
> Écrire la probabilité tronquée comme une différence de deux valeurs de $g$. Intégrer d’abord sur un segment, puis faire tendre la borne gauche vers $-\infty$.

#### Solution

**II.3 b)** Prenons $n$ tel que $-n<a$. On obtient $B_n$ en retirant de $B$ les issues pour lesquelles $L_1\le -n$. La contrainte sur la somme reste inchangée.

La dérivée admise en Q13 est continue comme produit de fonctions continues. Le théorème fondamental de l’analyse donne

$$
\begin{aligned}
\mathbb P(B_n)&=g(a)-g(-n)\\
&=\int_{-n}^{a} f(x)F(a-x)\,dx.
\end{aligned}
$$

Comme $F$ prend ses valeurs dans $[0,1]$, la fonction intégrée est comprise entre zéro et la densité $f$. L’intégrale impropre converge. Par Q14,

$$
\boxed{\mathbb P(B)=\int_{-\infty}^{a} f(x)F(a-x)\,dx.}
$$

### Q16
> [!INDICATION]
> Pour obtenir la première égalité, décrire l’absence de déficit aux deux dates. Pour la seconde, séparer le déficit immédiat du premier déficit au second règlement.

#### Solution

**II.3 c)** Les capitaux après les deux règlements successifs sont

$$
\begin{aligned}
K(T_1)&=a-L_1,\\
K(T_2)&=a-L_1-L_2.
\end{aligned}
$$

Notons $p_2(a)=\mathbb P(D_1(a)\cup D_2(a))$. Les deux capitaux sont positifs ou nuls exactement sur l’événement $B$ de Q14. Par passage au complémentaire dans Q15, on obtient

$$
\boxed{p_2(a)=1-\int_{-\infty}^{a} f(x)F(a-x)\,dx.}
$$

Pour faire apparaître $p_1(a)$, on utilise la décomposition

$$
1=\mathbb P(L_1>a)+\int_{-\infty}^{a}f(x)\,dx.
$$

Regroupons les intégrales et remplaçons $1-F(a-x)$ par la probabilité que $L_2$ dépasse le capital restant. On obtient

$$
\boxed{p_2(a)=\mathbb P(L_1>a)+\int_{-\infty}^{a} f(x)\mathbb P(L_2>a-x)\,dx.}
$$

> [!METHODE]
> Le second terme compte les trajectoires déficitaires au second règlement seulement. Celles qui sont déficitaires aux deux dates figurent déjà dans le premier terme. Ce découpage sert à nouveau en Q20.

### Q17
> [!INDICATION]
> Commencer par le signe de $a-x$ dans l’intégrale de Q16. Puis repérer la valeur de $x$ où la formule de $f$ change.

> [!INDICATION]
> Extraire le facteur exponentiel indépendant de $x$. Observer les simplifications sur l’intervalle compris entre zéro et $a$.

#### Solution

**II.4** On suppose $a\ge 0$. Sur tout le domaine d’intégration de Q16, le capital restant $a-x$ est positif ou nul. La seconde formule de Q11 donne donc

$$
\mathbb P(L_2>a-x)=\frac cd e^{-a/c}e^{x/c}.
$$

Il reste à multiplier par la densité. Pour $x<0$, l’exponentielle issue de $f$ contribue un facteur $e^{x/r}$. Sur $[0,a]$, son facteur $e^{-x/c}$ compense exactement $e^{x/c}$. Ainsi,

$$
\begin{aligned}
p_2(a)-p_1(a)&=\frac{c}{d^2}e^{-a/c}\left(\int_{-\infty}^0 e^{(1/r+1/c)x}\,dx+\int_0^a 1\,dx\right)\\
&=\frac{c}{d^2}e^{-a/c}\left(\frac{rc}{d}+a\right).
\end{aligned}
$$

En ajoutant $p_1(a)=(c/d)e^{-a/c}$, on obtient

$$
\boxed{p_2(a)=\frac{c}{c+r}\left(1+\frac{a}{c+r}+\frac{rc}{(c+r)^2}\right)e^{-a/c}.}
$$

> [!PIEGE]
> Avec $a=0$, une première perte négative laisse un capital positif que le second sinistre peut absorber. L’intégrale sur la demi-droite négative subsiste donc.

## Partie III — Étude de la probabilité d’être en déficit au cours du temps : deux premiers cas

On rétablit la notation $K_a$ pour comparer des capitaux initiaux différents. La probabilité d’être en déficit à l’un au moins des instants étudiés est

$$
\Pi(a)=\mathbb P\left(\bigcup_{n=0}^{+\infty}D_n(a)\right).
$$

Le rang zéro fait partie de la réunion. On distinguera un capital moyen qui décroît et un capital moyen constant.

### Q18
> [!INDICATION]
> Comparer deux capitaux de départ sur une même suite de dates et de coûts.

#### Solution

**III.1** Soient $a\le b$. Sur chaque trajectoire et à chaque rang $n$, on a

$$
K_b(T_n)-K_a(T_n)=b-a.
$$

Si le capital parti de $b$ est en déficit au rang $n$, celui parti de $a$ l’est aussi. En prenant la réunion sur les rangs, on obtient

$$
\bigcup_{n=0}^{+\infty}D_n(b)\subseteq\bigcup_{n=0}^{+\infty}D_n(a).
$$

Ainsi $\Pi(b)\le\Pi(a)$. **La fonction $\Pi$ est décroissante** au sens large. Elle vaut $1$ sur toute la demi-droite strictement négative.

### Q19
> [!INDICATION]
> Dans la réunion définissant le risque, conserver d’abord le premier rang positif, puis les deux premiers. Vérifier le domaine de validité du calcul de Q17.

#### Solution

**III.2** En supprimant des événements de la réunion, on ne peut qu’en diminuer la probabilité. Pour tout réel $a$,

$$
\begin{aligned}
\Pi(a)&\ge p_2(a),\\
p_2(a)&\ge p_1(a).
\end{aligned}
$$

**Si $a\ge 0$**, Q11 et Q17 donnent, avec $d=c+r$,

$$
\boxed{\Pi(a)\ge\frac cd e^{-a/c}.}
$$

$$
\boxed{\Pi(a)\ge\frac cd\left(1+\frac ad+\frac{rc}{d^2}\right)e^{-a/c}.}
$$

**Si $a<0$**, la formule intégrale de Q16 reste valable. La première perte est intégrée sur $]-\infty,a]$, entièrement à gauche de zéro. En revanche, la différence $a-x$ reste positive ou nulle. On a donc

$$
\begin{aligned}
p_2(a)-p_1(a)&=\frac{c}{d^2}e^{-a/c}\int_{-\infty}^a e^{(1/r+1/c)x}\,dx\\
&=\frac{rc^2}{d^3}e^{a/r}.
\end{aligned}
$$

D’après Q11, les deux minorants s’écrivent alors

$$
\begin{aligned}
p_1(a)&=1-\frac rd e^{a/r},\\
p_2(a)&=1-\frac rd\left(1-\frac{c^2}{d^2}\right)e^{a/r}.
\end{aligned}
$$

Pour ce capital négatif, le déficit initial donne déjà **$\Pi(a)=1$**.

### Q20
> [!INDICATION]
> Reprendre le découpage de Q16 en distinguant les deux positions de la première perte par rapport à $a$.

> [!INDICATION]
> Après un premier règlement sans déficit, identifier le capital restant et la loi des pertes futures.

#### Solution

**III.3** On suppose $a\ge 0$. Raisonnons selon la valeur $x$ de la première perte nette.

- Si $x>a$, le premier règlement met déjà l’assureur en déficit. La contribution de ce cas est $\mathbb P(L_1>a)$.
- Si $x\le a$, le capital après paiement est $a-x$. La suite des pertes futures est indépendante de la première perte et suit la même loi que la suite initiale. Le problème recommence avec le capital restant, d’où un risque ultérieur $\Pi(a-x)$.

En intégrant ce second risque contre la densité de la première perte, on retrouve l’équation admise

$$
\boxed{\Pi(a)=\mathbb P(L_1>a)+\int_{-\infty}^a f(x)\Pi(a-x)\,dx.}
$$

> [!METHODE]
> Comparer avec Q16. Pour un seul règlement à venir, on utilise la queue de la loi de $L_2$. Pour tous les règlements à venir, on réutilise la fonction de risque elle-même au capital restant.

### Q21
> [!INDICATION]
> Écrire le capital au rang $n$ comme la somme du capital de départ et de $n$ gains nets. Étudier le signe de la moyenne d’un gain.

#### Solution

**III.4 a)** Le montant moyen des primes entre deux sinistres vaut $r$ puisque la durée moyenne est $1$. Le coût moyen du sinistre est $c$. Par linéarité,

$$
\begin{aligned}
\mathbb E(K_a(T_n))&=a+\sum_{i=1}^{n}\bigl(r\mathbb E(\Delta_i)-\mathbb E(C_i)\bigr)\\
&=a+n(r-c).
\end{aligned}
$$

La raison de cette suite arithmétique détermine sa limite.

- Pour $c>r$, la raison est négative et la limite est **$-\infty$**.
- Pour $c=r$, l’espérance reste constante égale à **$a$**.
- Pour $c<r$, la raison est positive et la limite est **$+\infty$**.

### Q22
> [!INDICATION]
> Séparer la variance d’un gain net de celle de la somme des gains. Examiner à chaque étape quelles variables sont indépendantes.

#### Solution

**III.4 b)** Une translation ne change pas la variance. Un facteur multiplicatif intervient au carré. Par indépendance de $\Delta_i$ et de $C_i$,

$$
\begin{aligned}
\operatorname{Var}(r\Delta_i-C_i)&=r^2\operatorname{Var}(\Delta_i)+\operatorname{Var}(C_i)\\
&=r^2+c^2.
\end{aligned}
$$

Les gains des différents intervalles sont eux-mêmes indépendants, d’où

$$
\boxed{\operatorname{Var}(K_a(T_n))=n(c^2+r^2).}
$$

> [!PIEGE]
> Quand $c=r$, le gain moyen est nul, mais la variance du gain reste strictement positive.

### Q23
> [!INDICATION]
> Utiliser la condition sur $n$ pour placer la moyenne du capital par rapport à zéro. Chercher lequel des deux événements complémentaires impose un grand écart à la moyenne.

#### Solution

**III.5 a)** On suppose $c>r$ et $a\ge 0$. Pour $n>a/(c-r)$, le capital moyen $m_n=a-n(c-r)$ est strictement négatif. Si le capital réel est positif ou nul, il se situe à une distance de sa moyenne au moins égale à $-m_n$, nombre positif.

Comme en Q3, appliquons Bienaymé-Tchebychev à cette distance. D’après Q22,

$$
\begin{aligned}
\mathbb P(K_a(T_n)\ge 0)&\le\mathbb P(|K_a(T_n)-m_n|\ge -m_n)\\
&\le\frac{n(c^2+r^2)}{m_n^2}.
\end{aligned}
$$

Le passage au complémentaire donne

$$
\boxed{\mathbb P(K_a(T_n)<0)\ge 1-\frac{n(c^2+r^2)}{(a+nr-nc)^2}.}
$$

### Q24
> [!INDICATION]
> Comparer la probabilité au rang $n$ à celle de la réunion, puis faire tendre $n$ vers l’infini.

#### Solution

**III.5 b)** Le dénominateur de la fraction de Q23 est équivalent à $n^2(c-r)^2$. Son numérateur est proportionnel à $n$. Ainsi, le minorant tend vers $1$ et

$$
\lim_{n\to+\infty}\mathbb P(K_a(T_n)<0)=1.
$$

La probabilité $\Pi(a)$ majore chaque terme de cette suite, donc aussi sa limite. Puisqu’elle ne dépasse pas $1$,

$$
\boxed{\Pi(a)=1.}
$$

> [!METHODE]
> Un déficit peut être suivi d’un retour à l’équilibre. Les événements de déficit ne sont donc pas forcément emboîtés. L’inclusion de chacun dans leur réunion suffit.

### Q25
> [!INDICATION]
> Dans le cas d’égalité des deux paramètres, choisir comme variables à sommer les gains nets. Calculer leur écart type avant de normaliser.

> [!INDICATION]
> Soustraire la moyenne et diviser par l’écart type du capital des deux côtés de l’inégalité. Vérifier que le seuil obtenu ne dépend plus de $n$.

#### Solution

**III.6 a)** Supposons maintenant $c=r$ et $a\ge 0$. Posons $X_i=r\Delta_i-C_i$. Ces gains sont indépendants, de même loi, et centrés par Q21. Leur variance est $2c^2$ par Q22. On a

$$
K_a(T_n)-a=\sum_{i=1}^n X_i.
$$

**Rappel de cours.** Pour une somme de variables indépendantes de même loi et de variance finie strictement positive, le théorème central limite donne la convergence en loi de la somme centrée réduite vers la normale centrée réduite. Ici, en posant

$$
Z_n=\frac{K_a(T_n)-a}{c\sqrt{2n}},
$$

on obtient $Z_n\xrightarrow{\mathcal L}\mathcal N(0,1)$. Pour $y$ réel, le seuil pour $Z_n$ est indépendant de $n$ puisque

$$
\frac{a+y\sqrt n-a}{c\sqrt{2n}}=\frac{y}{c\sqrt2}.
$$

La fonction de répartition $\Phi$ de la loi normale centrée réduite est continue partout, ce qui donne

$$
\boxed{\lim_{n\to+\infty}\mathbb P(K_a(T_n)\le a+y\sqrt n)=\Phi\left(\frac{y}{c\sqrt2}\right).}
$$

### Q26
> [!INDICATION]
> Pour un $y$ strictement positif fixé, chercher à partir de quel rang le seuil inférieur est strictement négatif.

#### Solution

**III.6 b)** Dès que $n>(a/y)^2$, on a $y\sqrt n>a$. Ainsi $a-y\sqrt n$ est strictement négatif. Le seuil supérieur $a+y\sqrt n$ est quant à lui strictement positif pour tout $n\ge 1$. Par inclusion des événements,

$$
\boxed{\mathbb P(K_a(T_n)\le a-y\sqrt n)\le\mathbb P(K_a(T_n)<0).}
$$

$$
\boxed{\mathbb P(K_a(T_n)<0)\le\mathbb P(K_a(T_n)\le a+y\sqrt n).}
$$

La première inclusion utilise bien la stricte négativité du seuil inférieur.

### Q27
> [!INDICATION]
> Appliquer Q25 aux deux extrémités de l’encadrement pour une même valeur de $y>0$. Exploiter ensuite la continuité de la fonction de répartition normale en zéro.

#### Solution

**III.6 c)** Pour $y>0$ fixé, la borne de gauche de Q26 tend vers $\Phi(-y/(c\sqrt2))$ et celle de droite vers $\Phi(y/(c\sqrt2))$. Par symétrie de la loi normale, $\Phi(0)=1/2$.

Donnons-nous $\varepsilon>0$. Par continuité en zéro, on peut choisir $y>0$ pour que les deux limites soient à moins de $\varepsilon/2$ de $1/2$.

Pour ce choix de $y$, prenons $n$ assez grand pour que Q26 s’applique et que les deux bornes soient à moins de $\varepsilon/2$ de leurs limites respectives. Alors

$$
\left|\mathbb P(K_a(T_n)<0)-\frac12\right|<\varepsilon.
$$

On a donc

$$
\boxed{\lim_{n\to+\infty}\mathbb P(K_a(T_n)<0)=\frac12.}
$$

En majorant la probabilité de chaque rang par la probabilité de la réunion, comme en Q24, on obtient

$$
\boxed{\Pi(a)\ge\frac12.}
$$

> [!PIEGE]
> Une trajectoire peut avoir connu un déficit avant le rang $n$ et avoir retrouvé un capital positif à ce rang. La limite obtenue fournit donc seulement une minoration du risque global.

## Partie IV — Étude de la probabilité d’être en déficit au cours du temps : le dernier cas

On suppose $c<r$ et $a\ge 0$. Malgré le gain moyen positif, un déficit reste possible. On minore le risque par récurrence, puis on le majore pour déterminer sa limite à l’infini. Cette limite servira dans la preuve d’unicité.

### Q28
> [!INDICATION]
> Pour le rang initial, revenir au premier sinistre. Pour l’hérédité, formuler l’hypothèse de récurrence pour tous les capitaux positifs ou nuls à la fois.

> [!INDICATION]
> Dans l’équation de Q20, conserver seulement la partie de l’intégrale où la perte est positive. Chercher la simplification des exponentielles avant d’intégrer les puissances.

#### Solution

**IV.1 a)** Conservons $d=c+r$. Pour $u\ge 0$, introduisons le polynôme

$$
P_n(u)=\sum_{k=0}^{n}\frac{u^k}{k!\,d^k}.
$$

**Initialisation.** Comme $P_0$ vaut $1$, la minoration par le risque au premier sinistre (Q11) s’écrit pour tout $a\ge 0$

$$
\Pi(a)\ge \frac cd e^{-a/c}P_0(a).
$$

**Hérédité.** Supposons la formule au rang $n$ pour tout capital $u\ge 0$. Dans Q20, la contribution des pertes négatives est positive ou nulle. En la supprimant et en utilisant la densité de Q10 sur $[0,a]$, on obtient

$$
\Pi(a)\ge \frac cd e^{-a/c}+\frac1d\int_0^a e^{-x/c}\Pi(a-x)\,dx.
$$

Pour tout $x$ de cet intervalle, le capital $a-x$ est positif ou nul. On peut lui appliquer l’hypothèse de récurrence. Le produit de $e^{-x/c}$ et de $e^{-(a-x)/c}$ est indépendant de $x$, d’où

$$
\Pi(a)\ge \frac cd e^{-a/c}\left(1+\frac1d\int_0^a P_n(a-x)\,dx\right).
$$

Le changement de variable $u=a-x$ puis l’intégration terme à terme donnent

$$
\begin{aligned}
1+\frac1d\int_0^a P_n(u)\,du&=1+\sum_{k=0}^{n}\frac{a^{k+1}}{(k+1)!\,d^{k+1}}\\
&=P_{n+1}(a).
\end{aligned}
$$

C’est la propriété au rang suivant. Par récurrence, pour tout $n\in\mathbb N$ et tout $a\ge 0$,

$$
\boxed{\Pi(a)\ge\frac{c}{c+r}e^{-a/c}\sum_{k=0}^n\frac{a^k}{k!(c+r)^k}.}
$$

> [!METHODE]
> Le facteur $1/d$ augmente d’une unité l’exposant de $d$ au dénominateur. L’intégration fournit le facteur $1/(k+1)$ qui transforme la factorielle. La probabilité de déficit immédiat redonne le terme constant du polynôme.

### Q29
> [!INDICATION]
> Reconnaître le développement en série d’une fonction usuelle. Faire tendre l’indice de la somme vers l’infini à capital fixé.

#### Solution

**IV.1 b)** La série exponentielle converge en tout réel. À $a$ fixé,

$$
\lim_{n\to+\infty}P_n(a)=e^{a/(c+r)}.
$$

La probabilité $\Pi(a)$ majore toutes les bornes de Q28, donc aussi leur limite. L’exposant se simplifie grâce à

$$
-\frac ac+\frac{a}{c+r}=-\frac{ar}{c(c+r)}.
$$

Ainsi,

$$
\boxed{\Pi(a)\ge\frac{c}{c+r}\exp\left(-\frac{ar}{c(c+r)}\right).}
$$

### Q30
> [!INDICATION]
> Décomposer l’exponentielle de la perte en un facteur dépendant du coût et un autre dépendant du délai. Contrôler la convergence des deux intégrales avant de multiplier.

#### Solution

**IV.2 a)** Soit $\lambda\in[0,1/c[$. L’identité $L_1=C_1-r\Delta_1$ permet de séparer les deux variables indépendantes. Par la formule de transfert, on a pour le coût

$$
\begin{aligned}
\mathbb E(e^{\lambda C_1})&=\frac1c\int_0^{+\infty}e^{-(1/c-\lambda)u}\,du\\
&=\frac{1}{1-c\lambda}.
\end{aligned}
$$

Cette intégrale converge puisque $1/c-\lambda>0$. Pour le délai, le signe moins devant $r\Delta_1$ garantit que le taux $1+r\lambda$ est strictement positif. Ainsi,

$$
\begin{aligned}
\mathbb E(e^{-\lambda r\Delta_1})&=\int_0^{+\infty}e^{-(1+r\lambda)u}\,du\\
&=\frac{1}{1+r\lambda}.
\end{aligned}
$$

Ces deux facteurs aléatoires sont indépendants et intégrables. En multipliant leurs espérances, on trouve

$$
\boxed{\mathbb E(e^{\lambda L_1})=\frac1{(1+r\lambda)(1-c\lambda)}.}
$$

> [!PIEGE]
> Le paramètre de l’exponentielle des coûts est $1/c$, car $c$ est sa moyenne. Au seuil $\lambda=1/c$, l’intégrande de la première intégrale devient constant et l’intégrale diverge.

### Q31
> [!INDICATION]
> Exprimer l’exponentielle d’une somme comme un produit. Justifier l’indépendance des facteurs à partir des couples de départ.

#### Solution

**IV.2 b)** Pour $n\ge 1$, notons $S_n$ la somme des $n$ premières pertes nettes. Pour $\lambda\in[0,1/c[$,

$$
e^{\lambda S_n}=\prod_{k=1}^{n}e^{\lambda L_k}.
$$

Chaque facteur dépend d’un seul couple $(C_k,\Delta_k)$. Les couples étant indépendants, les facteurs le sont aussi. En multipliant les $n$ espérances de Q30, on obtient

$$
\boxed{\mathbb E(e^{\lambda S_n})=\frac1{(1+r\lambda)^n(1-c\lambda)^n}.}
$$

### Q32
> [!INDICATION]
> Chercher une variable positive à laquelle appliquer l’inégalité de Markov. Vérifier séparément le cas d’un paramètre nul.

#### Solution

**IV.3 a)** Pour $\lambda\in]0,1/c[$, la fonction $x\mapsto e^{\lambda x}$ est strictement croissante. L’événement $[S_n>a]$ implique donc $e^{\lambda S_n}>e^{\lambda a}$.

**Rappel de cours.** Pour une variable $Y$ positive intégrable et un seuil $b>0$, l’inégalité de Markov donne

$$
\mathbb P(Y\ge b)\le \frac{\mathbb E(Y)}b.
$$

Q31 assure l’intégrabilité de $Y=e^{\lambda S_n}$. Avec $b=e^{\lambda a}$, il vient

$$
\boxed{\mathbb P(S_n>a)\le e^{-\lambda a}\mathbb E(e^{\lambda S_n}).}
$$

Pour $\lambda=0$, le membre de droite vaut $1$, donc l’inégalité reste vraie.

### Q33
> [!INDICATION]
> Identifier la raison de la série en $n$. Développer le produit du dénominateur et comparer sa valeur à $1$.

> [!INDICATION]
> Pour passer d’un rang à l’ensemble des rangs, utiliser une propriété de la probabilité d’une réunion qui n’exige aucune indépendance.

#### Solution

**IV.3 b)** Posons $\alpha=1/c-1/r$. Comme $c<r$, le nombre $\alpha$ est strictement positif et inférieur à $1/c$. Pour $\lambda\in]0,\alpha[$, le produit au dénominateur de Q30 vérifie

$$
\begin{aligned}
(1+r\lambda)(1-c\lambda)&=1+(r-c)\lambda-cr\lambda^2\\
&=1+cr\lambda(\alpha-\lambda).
\end{aligned}
$$

Le produit dépasse $1$. Son inverse $q$ appartient à $]0,1[$. En sommant la série géométrique convergente à partir du rang un, on obtient

$$
\begin{aligned}
M_\lambda&=\sum_{n=1}^{+\infty}\frac{1}{(1+r\lambda)^n(1-c\lambda)^n}\\
&=\frac{q}{1-q}\\
&=\frac{1}{cr\lambda(\alpha-\lambda)}.
\end{aligned}
$$

L’événement de dépassement du seuil à l’un au moins des rangs positifs s’écrit

$$
U_a=\bigcup_{n=1}^{+\infty}[S_n>a].
$$

La sous-additivité dénombrable, puis Q32 et Q31 appliquées à chaque terme, donnent

$$
\begin{aligned}
\mathbb P(U_a)&\le\sum_{n=1}^{+\infty}\mathbb P(S_n>a)\\
&\le e^{-\lambda a}\sum_{n=1}^{+\infty}\frac{1}{(1+r\lambda)^n(1-c\lambda)^n}\\
&=e^{-\lambda a}M_\lambda.
\end{aligned}
$$

> [!PIEGE]
> Au bord $\lambda=\alpha$, l’espérance de Q30 existe encore, mais elle vaut $1$. La série de Q33 diverge alors. Cette distinction sera utile en Q38.

### Q34
> [!INDICATION]
> Revenir à la condition de déficit au rang $n$ et au rôle du rang zéro. Garder ensuite un même paramètre admissible pour toutes les valeurs de $a$.

#### Solution

**IV.4 i)** Comme $a\ge 0$, l’instant initial ne donne aucun déficit. Au rang $n\ge 1$, le capital est $a-S_n$. Le déficit se produit si la perte cumulée dépasse $a$. Ainsi,

$$
\Pi(a)=\mathbb P\left(\bigcup_{n=1}^{+\infty}[S_n>a]\right).
$$

Prenons par exemple $\lambda=\alpha/2$. La somme $M_\lambda$ calculée en Q33 est une constante finie indépendante de $a$. Or

$$
\Pi(a)\le M_\lambda e^{-\lambda a}.
$$

Le majorant tend vers zéro et la probabilité est positive ou nulle. Par encadrement,

$$
\boxed{\lim_{a\to+\infty}\Pi(a)=0.}
$$

### Q35
> [!INDICATION]
> Le facteur constant de Q34 peut dépasser un. Appliquer Q33 avec un exposant un peu plus grand et comparer les deux exponentielles.

#### Solution

**IV.4 ii)** Fixons $\lambda\in]0,\alpha[$ et choisissons $\mu=(\lambda+\alpha)/2$. On peut appliquer Q33 avec $\mu$, qui est strictement compris entre $\lambda$ et $\alpha$. En multipliant l’inégalité par $e^{\lambda a}$, on obtient

$$
e^{\lambda a}\Pi(a)\le M_\mu e^{-(\mu-\lambda)a}.
$$

Comme $\mu-\lambda>0$, la borne de droite tend vers zéro. Elle est au plus égale à $1$ dès que $a$ est supérieur ou égal au seuil

$$
a_0=\max\left(0,\frac{\ln M_\mu}{\mu-\lambda}\right).
$$

Pour tout $a\ge a_0$, on a donc

$$
\boxed{\Pi(a)\le e^{-\lambda a}.}
$$

### Q36
> [!INDICATION]
> Si la fonction prend une valeur non nulle, comparer sa valeur absolue en ce point à toutes ses valeurs suffisamment loin. Sur quel intervalle suffit-il alors de chercher un maximum ?

#### Solution

**IV.5 a)** Si $\psi$ est identiquement nulle, tout point convient. Sinon, il existe $b\ge 0$ tel que $|\psi(b)|>0$. Comme $|\psi|$ tend vers zéro, on peut choisir $R>b$ de sorte que pour tout $x\ge R$,

$$
|\psi(x)|<\frac{|\psi(b)|}{2}.
$$

Continue sur le segment $[0,R]$, la fonction $|\psi|$ y atteint son maximum en un point $b_0$. En particulier,

$$
|\psi(b_0)|\ge |\psi(b)|.
$$

Toutes les valeurs au-delà de $R$ sont plus petites. **Le maximum en $b_0$ est donc global sur $\mathbb R_+$.**

### Q37
> [!INDICATION]
> Soustraire les deux équations intégrales pour éliminer le terme de déficit immédiat. Appliquer Q36 à la différence des solutions.

> [!INDICATION]
> Évaluer l’équation au point où la valeur absolue de la différence est maximale. Quelle fraction de la masse totale de $f$ intervient dans l’intégrale à ce point ?

#### Solution

**IV.5 b)** Posons $\psi=\Pi_1-\Pi_2$. Cette fonction est continue sur $\mathbb R_+$ et tend vers zéro à l’infini.

D’après Q36, la fonction $|\psi|$ atteint son maximum $M$ en un point $b\ge 0$. Par soustraction des deux équations en ce point,

$$
\psi(b)=\int_{-\infty}^{b} f(x)\psi(b-x)\,dx.
$$

Tout argument $b-x$ rencontré ici est positif ou nul. Ainsi la valeur absolue de l’intégrande est majorée par $Mf(x)$, qui est intégrable. L’inégalité triangulaire donne

$$
\begin{aligned}
M&\le\int_{-\infty}^{b} f(x)|\psi(b-x)|\,dx\\
&\le M\int_{-\infty}^b f(x)\,dx\\
&=M F(b).
\end{aligned}
$$

D’après Q11, $1-F(b)=(c/d)e^{-b/c}$ est strictement positif. Si $M$ était positif, l’inégalité précédente donnerait $1\le F(b)$, ce qui est impossible. Le maximum est donc nul et

$$
\boxed{\Pi_1=\Pi_2\text{ sur }\mathbb R_+.}
$$

> [!METHODE]
> La fonction $F$ tend vers $1$ à l’infini. Pour obtenir une inégalité stricte, il est essentiel de travailler en un point fini où le maximum est effectivement atteint. C’est le rôle de Q36.

### Q38
> [!INDICATION]
> Essayer une fonction exponentielle décroissante dans l’équation de Q20. Sortir de l’intégrale le facteur qui dépend du capital initial.

> [!INDICATION]
> Compléter l’intégrale tronquée en une intégrale sur la droite entière. Utiliser Q30 au paramètre situé à la frontière de convergence de la série de Q33, puis calculer la partie ajoutée.

#### Solution

**IV.5 c)** Cherchons une solution sous la forme $u(a)=B e^{-\alpha a}$ avec $\alpha=1/c-1/r$. Ce paramètre appartient à $]0,1/c[$. Comme $(1+r\alpha)(1-c\alpha)=1$, Q30 donne

$$
\begin{aligned}
\int_{-\infty}^{+\infty} e^{\alpha x} f(x)\,dx&=\mathbb E(e^{\alpha L_1})\\
&=1.
\end{aligned}
$$

Sur $[a,+\infty[$, seule la branche positive de $f$ intervient. Comme $\alpha-1/c=-1/r$,

$$
\begin{aligned}
\int_a^{+\infty} e^{\alpha x}f(x)\,dx&=\frac1d\int_a^{+\infty}e^{-x/r}\,dx\\
&=\frac rd e^{-a/r}.
\end{aligned}
$$

Sur le domaine $x\le a$, on peut écrire $u(a-x)=u(a)e^{\alpha x}$. La différence des deux intégrales précédentes donne donc

$$
\begin{aligned}
\int_{-\infty}^{a} f(x)u(a-x)\,dx&=u(a)\left(1-\frac rd e^{-a/r}\right)\\
&=u(a)-\frac{Br}{d}e^{-a/c}.
\end{aligned}
$$

Pour que $u$ vérifie l’équation de Q20, la quantité retranchée doit être la probabilité de déficit immédiat, soit $(c/d)e^{-a/c}$. On doit donc prendre $Br=c$, ce qui fixe $B=c/r$.

La fonction ainsi obtenue est continue sur $\mathbb R_+$ et tend vers zéro car $\alpha>0$. La continuité de $\Pi$ est admise et sa limite nulle a été établie en Q34. Les deux fonctions vérifient la même équation. Pour tout capital initial $a\ge 0$, Q37 donne donc

$$
\boxed{\Pi(a)=\frac cr\exp\left[-a\left(\frac1c-\frac1r\right)\right].}
$$

> [!METHODE]
> Vérifier deux points. En zéro, le risque $c/r$ appartient à $]0,1[$. Il décroît ensuite vers zéro, conformément à Q18 et Q34.

## Bilan

**Trois raisonnements à savoir refaire.**

- **Passer d’un compteur à une date (Q5 à Q8).** Pour tester si le nombre d’événements est au plus $n$, regarder la date du suivant. Il faut d’abord justifier le traitement des trajectoires où le compteur ne serait pas fini.
- **Isoler le premier sinistre (Q16 et Q20).** La perte nette décide du déficit immédiat et fixe le capital qui sert au calcul du risque ultérieur. Cette décomposition évite de supposer les déficits successifs indépendants.
- **Identifier une solution (Q30 à Q38).** Les moments exponentiels donnent une majoration et la limite à l’infini. Cette limite garantit qu’un maximum est atteint, ce qui permet de prouver l’unicité avant de vérifier la formule candidate.

**Lecture des résultats.** Pour $a<0$, le déficit existe dès l’instant initial. Pour $a\ge 0$, le déficit est presque sûr si $c>r$.

À l’équilibre $c=r$, le théorème central limite donne une probabilité limite de $1/2$ au rang $n$ et donc une borne inférieure pour le risque global. Lorsque $c<r$, la formule de Q38 donne la probabilité exacte.

**Prolongement du cas d’équilibre.** On peut maintenant préciser la minoration de Q27. Gardons les mêmes sinistres et notons $\Pi_s(a)$ le risque correspondant à un débit de primes $s$. Pour $s>c$, une compagnie qui perçoit seulement $c$ par unité de temps dispose à chaque date d’un capital inférieur ou égal à celui de la compagnie qui perçoit $s$. Par inclusion des événements de déficit et par Q38,

$$
\Pi_c(a)\ge \frac cs\exp\left[-a\left(\frac1c-\frac1s\right)\right].
$$

Lorsque $s$ décroît vers $c$, le minorant tend vers $1$. Ainsi, **à l’équilibre aussi, le déficit finit par se produire presque sûrement**. Cette conclusion supplémentaire utilise la comparaison des trajectoires avec le dernier cas résolu.

# Centrale-Supélec TSI — Maths 1 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/ebada86a9ffdb1f3b77879c59a85621abd52ae3c#diff-b30165545424e15050f84211137293ac873c425856a6377cf55b6d33275b8f8a) |

## Présentation du sujet

Comment passer du nombre de partitions ordonnées d’un ensemble de $n$ éléments à une formule asymptotique, puis à des coordonnées dans un espace de polynômes ? Le problème fait jouer trois rôles à un même nombre $F_n$ : c’est un cardinal, la moitié d’un moment probabiliste pour $n\ge 1$, et la valeur en zéro d’un polynôme.

- **I — Préliminaires (Q1–Q5).** On fabrique des séries à coefficients $k^n$ à partir de la série géométrique. L’enjeu est de reconnaître une récurrence de polynômes après dérivation.
- **II — Nombres de Fubini (Q6–Q19).** Le choix du premier bloc explique la récurrence de dénombrement. Les factorielles, puis la loi géométrique, fournissent deux façons d’encadrer $F_n$.
- **III — Équivalent de $F_n$ (Q20–Q26).** On sait calculer une intégrale exactement. Pour en déduire un équivalent de la somme, il faut contrôler l’erreur au voisinage du maximum de l’intégrande.
- **IV — Une suite d’Appell (Q27–Q38).** Un endomorphisme permet de définir les polynômes sans calculer leurs coefficients. La dérivation, la formule de Taylor et le produit scalaire rendent ensuite ces coefficients accessibles.

**Organisation possible des 4 heures** (calculatrice autorisée) : 25 min pour I, 75 min pour II, 60 min pour III, 65 min pour IV et 15 min de vérification. Les Q1–Q4, Q6–Q10 et Q27–Q31 offrent des entrées courtes. Les Q13 et Q25 demandent surtout de relier des résultats antérieurs ; il est utile de garder sous les yeux les facteurs $2$ et les bornes des sommes. On abrégera $\ln 2$ en $L$.

## Partie I — Préliminaires

L’indice $n$ numérote les séries ; l’indice $k$ numérote les termes d’une série fixée. On dérive par rapport à $x$, pas par rapport à l’un de ces indices.

### Q1
> [!INDICATION]
> Partir du polynôme constant. Avant la seconde application de la récurrence, recalculer la dérivée du polynôme obtenu.

#### Solution

La dérivée de $G_0=1$ est nulle. La parenthèse dans la définition de $G_1$ vaut donc $1$, d’où **$G_1=X$**. Sa dérivée vaut maintenant $1$. Par substitution au rang suivant,
$$\begin{aligned}
G_2&=X\bigl(X+(1+X)\cdot 1\bigr)\\
&=2X^2+X.
\end{aligned}$$

### Q2
> [!INDICATION]
> Reconnaître la série géométrique et identifier son premier terme.

#### Solution

Le rayon demandé est **$R_0=1$** et la fonction somme sur $]-1,1[$ est

$$\boxed{D_0(x)=\frac{1}{1-x}}$$

### Q3
> [!INDICATION]
> Fixer $n$. Dans le critère de d’Alembert, c’est $k$ qui doit tendre vers l’infini.

#### Solution

Pour $n\ge 1$ et $x\ne 0$, le quotient associé au terme $k^nx^k$ s’écrit
$$\left|\frac{(k+1)^n x^{k+1}}{k^n x^k}\right|
=|x|\left(1+\frac1k\right)^n.$$

Sa limite est $|x|$. Le critère de d’Alembert donne la convergence absolue si $0<|x|<1$, et la divergence si $|x|>1$. En $x=0$, la convergence est immédiate. Cela détermine $R_n$ ; avec le cas $n=0$ de Q2, la suite des rayons est **constante, égale à $1$**.

> [!METHODE]
> Pour trouver un rayon, il suffit d’établir la convergence à l’intérieur du disque proposé et la divergence à l’extérieur. Le comportement sur le bord ne change pas le rayon.

### Q4
> [!INDICATION]
> Examiner l’effet de la dérivation sur un monôme : quel facteur descend, et comment rétablir la puissance de $x$ de départ ?

#### Solution

À l’intérieur de l’intervalle de convergence d’une série entière, sa somme est dérivable et sa dérivée se calcule terme à terme. Pour $n\ge 1$ et $|x|<1$, on obtient donc
$$D'_n(x)=\sum_{k=1}^{\infty}k^{n+1}x^{k-1}.$$

Au rang $0$, la même écriture est valable : on dérive les termes $x^k$ pour $k\ge 1$, le terme $1$ ayant pour dérivée $0$. La multiplication par $x$ restitue alors exactement la série qui définit $D_{n+1}$ :

$$\boxed{xD'_n(x)=D_{n+1}(x)}$$

### Q5
> [!INDICATION]
> Donner un nom à l’argument de $G_n$. Le facteur qui précède $G_n$ s’exprime lui aussi à l’aide de cette nouvelle variable.

> [!INDICATION]
> Après la règle du produit, regrouper les termes en $G_n$ et $G'_n$ avant de revenir à $x$. Comparer la parenthèse obtenue à la définition de $G_{n+1}$.

#### Solution

Posons $u=x/(1-x)$ pour $|x|<1$. Comme $1+u=1/(1-x)$, la proposition à démontrer devient $D_n(x)=(1+u)G_n(u)$. Elle est vraie pour $n=0$ par Q2.

Supposons-la vraie au rang $n$ sur tout l’intervalle. La dérivée de $u$ vaut $(1-x)^{-2}$. Le facteur provenant de Q4 et de la dérivation composée se simplifie :
$$xu'(x)=u(1+u).$$

Il vient alors
$$\begin{aligned}
D_{n+1}(x)
&=xu'(x)\bigl(G_n(u)+(1+u)G'_n(u)\bigr)\\
&=(1+u)\bigl[u\bigl(G_n(u)+(1+u)G'_n(u)\bigr)\bigr]\\
&=(1+u)G_{n+1}(u).
\end{aligned}$$

C’est la propriété au rang suivant. En remplaçant $u$ par son expression, la récurrence donne

$$\boxed{D_n(x)=\frac{1}{1-x}G_n\!\left(\frac{x}{1-x}\right)}$$

> [!PIEGE]
> La condition $|x|<1$ concerne la série $D_n$. Il n’est pas nécessaire que $|u|<1$ : on évalue en $u$ un polynôme, non une série infinie.

## Partie II — Nombres de Fubini

On part d’une récurrence binomiale. Pour la comprendre, on l’interprète d’abord en termes de choix d’ensembles ; pour l’estimer, on la divise ensuite par $n!$.

### II.A — Dénombrement

### Q6
> [!INDICATION]
> Écrire les termes successifs avec les coefficients binomiaux de la ligne $n$ du triangle de Pascal. Vérifier où s’arrête la somme.

#### Solution

Pour $n=1$, le seul indice de sommation est $k=0$, donc $F_1=\binom10 F_0=1$. Aux deux rangs suivants,
$$\begin{aligned}
F_2&=F_0+2F_1\\
&=3,\\
F_3&=F_0+3F_1+3F_2\\
&=13.
\end{aligned}$$

Les premiers nombres, à partir du rang zéro, sont donc **$1,\ 1,\ 3,\ 13$**.

### Q7
> [!INDICATION]
> Classer les partitions par nombre de blocs. L’ordre des blocs compte, mais pas l’ordre des éléments à l’intérieur d’un bloc.

#### Solution

Notons, par exemple, $1\mid 23$ le couple $(\{1\},\{2,3\})$. À deux blocs, il faut choisir le singleton puis sa position, avant ou après le bloc de taille deux. À trois blocs, seul l’ordre des trois singletons reste à choisir. On obtient la liste exhaustive :

- **Un bloc** — $123$.
- **Deux blocs, singleton en premier** — $1\mid 23,\;2\mid 13,\;3\mid 12$.
- **Deux blocs, singleton en dernier** — $23\mid 1,\;13\mid 2,\;12\mid 3$.
- **Trois blocs** — $1\mid 2\mid 3,\;1\mid 3\mid 2,\;2\mid 1\mid 3,\;2\mid 3\mid 1,\;3\mid 1\mid 2,\;3\mid 2\mid 1$.

Il y a **13 partitions ordonnées** : une à un bloc, six à deux blocs et six à trois blocs.

### Q8
> [!INDICATION]
> Dans une suite ordonnée de blocs, un bloc est distingué sans aucun choix supplémentaire : lequel ?

> [!INDICATION]
> Une fois ses éléments retirés, identifier exactement ce qu’il reste à construire, y compris si l’ensemble restant est vide.

#### Solution

Fixons la taille $k$ du premier bloc. Elle est comprise entre $1$ et $n$ car un bloc n’est pas vide. Le choix de ses éléments se fait de $\binom nk$ façons. Le complémentaire est un ensemble de $n-k$ éléments, qui possède autant de partitions ordonnées que $\{1,\ldots,n-k\}$, par transport par une bijection. Il y a donc $u_{n-k}$ choix pour la suite des blocs, avec $u_0=1$.

Réciproquement, ces deux choix redonnent une partition ordonnée et permettent d’en reconstituer le premier bloc sans ambiguïté. On additionne les effectifs des classes disjointes :
$$u_n=\sum_{k=1}^n\binom nk u_{n-k}.$$

Pour comparer avec la récurrence de $F_n$, prenons $j=n-k$ et utilisons $\binom n{n-j}=\binom nj$. La formule devient
$$u_n=\sum_{j=0}^{n-1}\binom nj u_j.$$

Chaque rang est déterminé par les précédents. Comme $u_0=F_0$, une récurrence donne **$u_n=F_n$ pour tout $n\ge 0$**.

> [!METHODE]
> Pour une récurrence de dénombrement, préciser aussi la reconstruction. Ici, elle explique pourquoi il n’y a ni multiplicité de comptage ni facteur supplémentaire pour mettre les blocs en ordre.

### II.B — Majoration des nombres de Fubini

### Q9
> [!INDICATION]
> Évaluer une série entière usuelle au réel dont l’exponentielle vaut $2$. Isoler le terme constant avant de tronquer.

#### Solution

Le développement de l’exponentielle a un rayon infini : pour tout $z\in\mathbb C$,
$$e^z=\sum_{k=0}^{\infty}\frac{z^k}{k!}.$$

En $z=L$, le membre de gauche vaut $2$. Le terme d’indice $0$ du membre de droite vaut $1$. Ainsi la somme à partir de $k=1$ vaut $1$ ; puisque $L>0$, tous ses termes sont positifs. Toute somme partielle vérifie donc

$$\boxed{\sum_{k=1}^n\frac{L^k}{k!}\le 1}$$

### Q10
> [!INDICATION]
> Déterminer l’ensemble des indices concernés par la propriété au rang zéro.

#### Solution

Il n’y a qu’un indice, $k=0$. Le quotient $F_0/0!$ vaut $1$ et le majorant $1/L^0$ vaut également $1$. L’encadrement demandé est donc vérifié : **$\mathcal P(0)$ est vraie**.

### Q11
> [!INDICATION]
> Diviser la récurrence par $n!$ et écrire le coefficient binomial à l’aide de factorielles. Faire apparaître les quantités auxquelles s’applique l’hypothèse de récurrence.

> [!INDICATION]
> Prendre comme indice la différence $n-k$. Après majoration, chercher la somme partielle étudiée en Q9.

#### Solution

Posons $A_k=F_k/k!$. Il est avantageux de simplifier la récurrence avant toute majoration :
$$\begin{aligned}
A_n
&=\sum_{k=0}^{n-1}\frac{F_k}{k!(n-k)!}\\
&=\sum_{j=1}^n\frac{A_{n-j}}{j!}.
\end{aligned}$$

Pour $1\le j\le n$, le rang $n-j$ appartient à $\{0,\ldots,n-1\}$. Sous l’hypothèse $\mathcal P(n-1)$, chaque terme est donc positif ou nul. Pour la borne supérieure,
$$\begin{aligned}
A_n&\le\sum_{j=1}^n \frac{L^{-(n-j)}}{j!}\\
&=L^{-n}\sum_{j=1}^n\frac{L^j}{j!}\\
&\le L^{-n}.
\end{aligned}$$

La dernière ligne est précisément Q9. On vient de prouver l’encadrement au rang $n$ ; celui de chacun des rangs strictement inférieurs est contenu dans l’hypothèse. Ainsi **$\mathcal P(n)$ est vraie**, ce qui achève la récurrence.

> [!PIEGE]
> La récurrence de $F_n$ utilise tous les termes précédents, pas seulement $F_{n-1}$. C’est la raison du quantificateur « pour tout $k$ de $0$ à $n$ » dans $\mathcal P(n)$.

### Q12
> [!INDICATION]
> Pour un $z$ fixé, majorer les modules des termes par ceux d’une série géométrique. Que peut-on en conclure sur le disque ouvert de convergence ?

#### Solution

Pour $|z|<L$, Q11 donne
$$\left|\frac{F_n}{n!}z^n\right|\le\left(\frac{|z|}{L}\right)^n.$$

Le majorant est sommable, donc la série converge absolument pour tout $z$ dans le disque de rayon $L$. Cela prouve

$$\boxed{R\ge \ln 2}$$

À ce stade, on n’a pas exclu un rayon plus grand : à $|z|=L$, le majorant ne permet pas de conclure.

### II.C — Interprétation probabiliste et minoration des nombres de Fubini

On évalue d’abord une dérivée de $f$ au centre de son développement, puis la fonction $D_n$ en un autre point de son intervalle de convergence.

### Q13
> [!INDICATION]
> En quel point les dérivées d’une somme de série entière donnent-elles directement les coefficients de son développement en puissances de $x$ ?

> [!INDICATION]
> Après avoir utilisé la formule admise, chercher dans Q5 la valeur de $x$ qui donne le bon argument au polynôme $G_n$.

#### Solution

Si $f(x)=\sum_{m\ge 0}a_mx^m$ sur un intervalle ouvert autour de zéro, alors $f^{(n)}(0)=n!a_n$. Cet intervalle existe ici par Q12. Avec $a_n=F_n/n!$, on lit
$$f^{(n)}(0)=F_n.$$

En particulier $f(0)=1$. En $x=0$, l’argument $1/(2e^{-x}-1)$ de la formule admise est égal à $1$. Ainsi $F_n=G_n(1)$.

Pour retrouver cette valeur dans Q5, résolvons $x/(1-x)=1$ : cela donne $x=1/2$, bien dans $]-1,1[$. Le facteur $1/(1-x)$ vaut alors $2$, donc $D_n(1/2)=2F_n$. En développant cette dernière valeur en série, on trouve la relation (II.1) :

$$\boxed{F_n=\frac12\sum_{k=0}^\infty\frac{k^n}{2^k}}$$

Pour $n>0$, l’ajout du terme en $k=0$ ne change rien. Pour $n=0$, il s’agit de la série géométrique commençant en $0$, avec la convention $0^0=1$ du monôme constant.

> [!PIEGE]
> C’est le **polynôme** $G_n$ que l’on évalue en $1$. Évaluer la **série** $D_n$ en $1$ conduirait à une série divergente.

### Q14
> [!INDICATION]
> Penser à l’interprétation en termes de rang du premier succès pour retrouver le support et la formule de la loi géométrique.

#### Solution

Par définition de la loi géométrique de paramètre $p$, **$X(\Omega)=\mathbb N^*$** et la probabilité associée à $k\ge 1$ vaut $(1-p)^{k-1}p$. Ici, $p=1/2$, d’où

$$\boxed{\mathbb P(X=k)=\frac{1}{2^k}\quad (k\ge 1)}$$

### Q15
> [!INDICATION]
> Il n’est pas nécessaire de calculer la loi de $X^n$. Utiliser le théorème qui exprime l’espérance d’une fonction de $X$ à partir de la loi de $X$.

#### Solution

D’après le **théorème de transfert**, l’intégrabilité de $X^n$ se teste par la convergence de la somme des $|k^n|\mathbb P(X=k)$. Pour $n\ge 1$, c’est la série de terme $k^n2^{-k}$ pour $k\ge 1$. Elle converge puisque c’est la série de $D_n$ en $1/2$, de module strictement inférieur au rayon $1$.

Le même théorème donne sa somme comme valeur de l’espérance. Par (II.1), le terme en $k=0$ étant nul,
$$\begin{aligned}
\mathbb E(X^n)&=\sum_{k=1}^{\infty}k^n2^{-k}\\
&=2F_n.
\end{aligned}$$

> [!PIEGE]
> La restriction $n\ge 1$ compte : $\mathbb E(X^0)=1$, et non $2F_0$. La loi de $X$ commence au rang $1$, tandis que la série de Q13 commence au rang $0$.

### Q16
> [!INDICATION]
> Quel est le premier entier qui vérifie l’inégalité lorsque le seuil se situe strictement entre deux entiers consécutifs ?

#### Solution

Posons $m=\lfloor a\rfloor$. Comme $m<a<m+1$ et que $X$ est à valeurs entières, on doit sommer à partir de $m+1$. On obtient
$$\begin{aligned}
\mathbb P(X\ge a)
&=\sum_{k=m+1}^\infty 2^{-k}\\
&=\frac{2^{-(m+1)}}{1-1/2}\\
&=2^{-m}.
\end{aligned}$$

La réponse est donc **$2^{-\lfloor a\rfloor}$**. Pour $0<a<1$, elle donne bien $1$, puisque le premier essai porte le numéro $1$.

> [!PIEGE]
> Pour un seuil entier $m\ge 1$, la somme commencerait en $m$, non en $m+1$ : on aurait $\mathbb P(X\ge m)=2^{1-m}$.

### Q17
> [!INDICATION]
> Étudier le signe de la dérivée sur $]0,+\infty[$. La valeur de la fonction en l’unique changement de sens de variation donne la hauteur cherchée.

#### Solution

Pour $n\ge 1$, $g_n$ est continue sur $[0,+\infty[$ et $g_n(0)=0$. Sur l’intervalle ouvert positif,
$$g'_n(t)=t^{n-1}e^{-Lt}(n-Lt).$$

Les deux premiers facteurs sont strictement positifs. Le dernier est positif avant $t_n=n/L$, nul en $t_n$ et négatif après. Par croissance comparée, la limite de $g_n$ en $+\infty$ vaut $0$. On obtient le tableau suivant.

$$\begin{array}{c|ccccc}
t & 0 && t_n && +\infty\\
\hline
g'_n(t) && + & 0 & - &\\
g_n(t) & 0 & \nearrow & g_n(t_n) & \searrow & 0
\end{array}$$

La croissance jusqu’à $t_n$, puis la décroissance, donnent un maximum **global** en $t_n$. Comme $Lt_n=n$,

$$\boxed{M_n=g_n(t_n)=\left(\frac{n}{eL}\right)^n}$$

### Q18
> [!INDICATION]
> Minorer $X^n$ sur l’événement $\{X\ge a\}$, puis sur son complémentaire. Rassembler les deux minorations avec une indicatrice.

#### Solution

Sur $\{X\ge a\}$, l’élévation à la puissance $n$ conserve l’ordre et donne $X^n\ge a^n$. Ailleurs, on dispose encore de la borne $X^n\ge 0$. Par conséquent,
$$X^n\ge a^n\mathbf 1_{\{X\ge a\}}.$$

Les espérances existent par Q15 et par bornitude de l’indicatrice. La croissance de l’espérance donne

$$\boxed{\mathbb E(X^n)\ge a^n\mathbb P(X\ge a)}$$

### Q19
> [!INDICATION]
> Traiter le seuil comme un paramètre libre. Comparer le facteur qui contient sa partie entière à un facteur exponentiel continu.

> [!INDICATION]
> Chercher à quel seuil la minoration continue est la plus forte, puis vérifier que la formule probabiliste utilisée est valable à ce seuil.

#### Solution

Pour un seuil $a>0$ non entier, Q15, Q16 et Q18 donnent $2F_n\ge a^n2^{-\lfloor a\rfloor}$. Puisque la fonction $u\mapsto 2^{-u}$ est décroissante, remplacer $\lfloor a\rfloor$ par $a$ donne un minorant :
$$2F_n\ge a^n2^{-a}=g_n(a).$$

D’après Q17, le choix le plus favorable dans cette dernière inégalité est $a=n/L$. Il est admissible : si $n/L$ était un entier $m$, on aurait $L=n/m$, contrairement à l’irrationalité admise. On atteint donc la hauteur $M_n$ dans le membre minorant. Après division par $2$,

$$\boxed{F_n\ge\frac12\left(\frac{n}{e\ln 2}\right)^n\quad(n\ge 1)}$$

## Partie III — Équivalent de $F_n$

L’identité (II.1) ramène $2F_n$ à la somme des valeurs de $g_n$ aux entiers. Pour estimer cette somme, on calcule l’intégrale de la même fonction et on compare, intervalle par intervalle, aires sous la courbe et aires de rectangles.

### III.A — Valeur d’une intégrale

### Q20
> [!INDICATION]
> Distinguer la convergence et le calcul. À l’infini, réserver une partie du facteur exponentiel pour construire un majorant intégrable.

> [!INDICATION]
> Effectuer l’intégration par parties sur un segment en dérivant la puissance de $t$. Examiner le terme de bord avant le passage à la limite.

#### Solution

Notons $I_n=\int_0^\infty g_n(t)\,dt$. L’intégrande est continue sur tout segment de $[0,+\infty[$, y compris pour $n=0$ où $g_0(t)=e^{-Lt}$. À l’infini, on écrit
$$g_n(t)=\bigl(t^ne^{-Lt/2}\bigr)e^{-Lt/2}.$$

Le facteur entre parenthèses tend vers $0$. Il est en particulier compris entre $0$ et $1$ à partir d’un certain rang en $t$. Le facteur restant est intégrable en $+\infty$ puisque $L>0$. La comparaison prouve la convergence de $I_n$ pour tout $n$.

Sur $[0,A]$, on dérive $t^{n+1}$ et on primitive $e^{-Lt}$ :
$$\int_0^A g_{n+1}(t)\,dt
=\left[-\frac{t^{n+1}e^{-Lt}}{L}\right]_0^A
+\frac{n+1}{L}\int_0^A g_n(t)\,dt.$$

La borne $0$ ne contribue pas car $n+1>0$. À la borne $A$, la croissance comparée donne $A^{n+1}e^{-LA}\to 0$. En passant à la limite dans les intégrales convergentes, il reste

$$\boxed{I_{n+1}=\frac{n+1}{L}I_n}$$

> [!PIEGE]
> La seule limite $g_n(t)\to 0$ ne prouverait pas l’intégrabilité. C’est la comparaison à une exponentielle intégrable qui justifie ici la convergence.

### Q21
> [!INDICATION]
> Calculer le premier terme directement. Compter ensuite combien de facteurs $1/L$ s’accumulent, y compris celui du premier terme.

#### Solution

Pour $n=0$, une primitive de $e^{-Lt}$ est $-e^{-Lt}/L$, donc $I_0=1/L$. Pour obtenir $I_n$, la récurrence de Q20 multiplie successivement $I_0$ par $1/L$, $2/L$, jusqu’à $n/L$. Le produit des numérateurs est $n!$ et il s’ajoute $n$ facteurs $1/L$ à celui de $I_0$. Ainsi, y compris au rang zéro,

$$\boxed{I_n=\frac{n!}{L^{n+1}}}$$

### III.B — Comparaison série/intégrale

### Q22
> [!INDICATION]
> Encadrer l’abscisse du maximum par deux entiers consécutifs. De chaque côté de l’intervalle ainsi isolé, utiliser Q17.

#### Solution

Fixons $n\ge 1$. L’abscisse du maximum est $t_n=n/L$. Posons
$$N=\lfloor t_n\rfloor.$$

Comme $0<L<1$, on a $t_n>1$, donc $N\ge 1$. L’intervalle $[0,N]$ est contenu dans la zone de croissance $[0,t_n]$ et l’intervalle $[N+1,+\infty[$ dans la zone de décroissance $[t_n,+\infty[$. **Ce choix de $N$ convient.**

> [!METHODE]
> Le découpage n’impose aucun sens de variation sur $[N,N+1]$. C’est précisément l’intervalle qu’il faudra traiter à part.

### Q23
> [!INDICATION]
> Sur un segment de longueur $1$ situé avant le sommet, comparer l’aire sous la courbe aux deux rectangles qui prennent leur hauteur aux extrémités.

#### Solution

Pour $k\in\{0,\ldots,N-1\}$, tout $t\in[k,k+1]$ vérifie $g_n(k)\le g_n(t)\le g_n(k+1)$. En intégrant, les valeurs aux bornes sont multipliées par la longueur $1$ :
$$g_n(k)\le\int_k^{k+1}g_n(t)\,dt\le g_n(k+1).$$

La somme des intégrales reconstitue l’intégrale sur $[0,N]$. À gauche, les indices vont de $0$ à $N-1$ ; à droite, de $1$ à $N$. D’où

$$\boxed{\sum_{k=0}^{N-1}g_n(k)\le\int_0^N g_n(t)\,dt\le\sum_{k=1}^N g_n(k)}$$

### Q24
> [!INDICATION]
> Pour la convergence de la série, reconnaître ses termes aux indices entiers. Pour les bornes, reprendre les rectangles de Q23 en tenant compte du nouveau sens de variation.

#### Solution

Aux entiers, $e^{-kL}=2^{-k}$. La série demandée est donc un reste de la série convergente qui définit $D_n(1/2)$. L’intégrale sur $[N+1,+\infty[$ converge également par Q20.

Pour $k\ge N+1$, la fonction décroît sur $[k,k+1]$ : c’est la valeur en $k+1$ qui est maintenant la plus petite. Pour $K\ge N+1$, l’intégration puis l’addition donnent
$$\sum_{k=N+1}^K g_n(k+1)
\le\int_{N+1}^{K+1}g_n(t)\,dt
\le\sum_{k=N+1}^K g_n(k).$$

On peut passer à la limite dans les trois termes. La première somme commence à la valeur $g_n(N+2)$, donc

$$\boxed{\sum_{k=N+2}^{\infty}g_n(k)\le\int_{N+1}^{\infty}g_n(t)\,dt\le\sum_{k=N+1}^{\infty}g_n(k)}$$

### Q25
> [!INDICATION]
> Séparer l’intégrale en trois morceaux. Sur lesquels dispose-t-on d’une comparaison par rectangles ?

> [!INDICATION]
> Additionner séparément les deux minorants et les deux majorants. Dans chaque somme obtenue, relever les indices manquants par rapport à la somme complète.

#### Solution

Notons $S=\sum_{k=0}^{\infty}g_n(k)$ et $J=\int_N^{N+1}g_n(t)\,dt$. La somme des intégrales de Q23 et Q24 vaut $I_n-J$. Voici les indices des valeurs de $g_n$ utilisées pour l’encadrer :

- De $0$ à $N$, le minorant utilise les indices $0,\ldots,N-1$ et le majorant les indices $1,\ldots,N$.
- De $N+1$ à l’infini, le minorant utilise les indices $N+2,N+3,\ldots$ et le majorant les indices $N+1,N+2,\ldots$.

Le minorant est donc $S-g_n(N)-g_n(N+1)$. Le majorant est $S-g_n(0)$, et $g_n(0)=0$ puisque $n\ge 1$. On a montré
$$S-g_n(N)-g_n(N+1)\le I_n-J\le S.$$

L’inégalité de droite minore $S-I_n$ par $-J$. Celle de gauche majore $S-I_n$ par $g_n(N)+g_n(N+1)-J$. Or $S=2F_n$ par (II.1), tandis que Q21 donne la valeur de $I_n$. Finalement,

$$\boxed{-J\le 2F_n-\frac{n!}{L^{n+1}}\le g_n(N)+g_n(N+1)-J}$$

> [!PIEGE]
> $J$ est une intégrale, non la valeur de $g_n$ en l’un des deux entiers. Sur cet intervalle qui contient le sommet, on n’a pas le droit de reprendre tel quel l’encadrement d’un morceau monotone.

### Q26
> [!INDICATION]
> Quelle aire maximale peut-on obtenir sur un intervalle de longueur $1$ avec une fonction positive dont on connaît le maximum ?

> [!INDICATION]
> Pour passer d’un encadrement additif à un équivalent, comparer la taille de l’erreur au terme principal. Simplifier le quotient avant d’appliquer Stirling.

#### Solution

La positivité de $g_n$ et la majoration par $M_n$ donnent $0\le J\le M_n$. Chacune des hauteurs $g_n(N)$ et $g_n(N+1)$ est aussi au plus $M_n$. Dans Q25, le minorant est donc au moins $-M_n$ et le majorant au plus $2M_n$. La division par $2$ donne

$$\boxed{-\frac{M_n}{2}\le F_n-\frac{n!}{2L^{n+1}}\le M_n}$$

Cela ne dit pas que l’erreur absolue tend vers zéro. Pour l’erreur **relative**, le terme de référence est $I_n/2$. Avec le maximum de Q17 et Stirling, on trouve
$$\begin{aligned}
\frac{M_n}{I_n/2}
&=\frac{2L^{n+1}}{n!}\left(\frac{n}{eL}\right)^n\\
&=\frac{2L(n/e)^n}{n!}\\
&\sim\frac{2L}{\sqrt{2\pi n}}.
\end{aligned}$$

Ce quotient tend vers zéro. L’encadrement montre alors que $F_n/(I_n/2)$ tend vers $1$, d’où

$$\boxed{F_n\underset{n\to\infty}{\sim}\frac{n!}{2(\ln 2)^{n+1}}}$$

> [!METHODE]
> On peut maintenant compléter Q12 : en $z=L$, le terme $F_nL^n/n!$ tend vers $1/(2L)$, et non vers $0$. La divergence en ce point et la convergence dans le disque ouvert donnent le rayon exact $R=L$.

## Partie IV — Une suite d’Appell

La relation $2P(X)-P(X+1)=X^n$ pourrait se traiter en identifiant des coefficients. L’endomorphisme $\varphi_n$ permet plutôt de répondre d’un seul coup aux questions d’existence et d’unicité. Sa compatibilité avec la dérivation donnera ensuite les coefficients sans système à résoudre.

### IV.A — Étude d’un endomorphisme

### Q27
> [!INDICATION]
> Vérifier deux points distincts : la compatibilité avec les combinaisons linéaires et le degré des images.

#### Solution

Pour des polynômes $P,Q$ et des scalaires $a,b$, la substitution de $X+1$ à $X$ transforme $aP+bQ$ en $aP(X+1)+bQ(X+1)$. Il s’ensuit que
$$\varphi_n(aP+bQ)=a\varphi_n(P)+b\varphi_n(Q).$$

Si $P$ est de degré au plus $n$, il en est de même de $P(X+1)$, puis de leur combinaison $2P(X)-P(X+1)$. Le polynôme nul est également envoyé sur le polynôme nul. L’application est donc linéaire de $\mathbb R_n[X]$ dans lui-même : **c’est un endomorphisme**.

### Q28
> [!INDICATION]
> Partir de l’équation propre pour un polynôme non nul et comparer les coefficients d’une puissance de $X$ bien choisie. Ne pas supposer que le vecteur propre est de degré $n$.

#### Solution

Soit $P$ un polynôme propre, de degré $d\le n$ et de coefficient dominant $c\ne 0$. Le terme de degré $d$ de $P(X+1)$ est $cX^d$. Celui de $2P(X)-P(X+1)$ est donc encore $cX^d$. Dans l’identité $\varphi_n(P)=\lambda P$, le coefficient de $X^d$ donne $c=\lambda c$. Par conséquent **$\lambda=1$**.

Cette valeur propre existe, par exemple avec le vecteur propre constant $1$. S’il existait un polynôme non nul dans le noyau, il serait vecteur propre de valeur propre $0$, ce qui est impossible. Ainsi **$\ker\varphi_n=\{0\}$ et $\varphi_n$ est injectif**.

### Q29
> [!INDICATION]
> Imaginer l’action de l’endomorphisme sur une base propre avec le spectre trouvé en Q28. Tester cette action sur un polynôme simple, en tenant compte de l’espace disponible lorsque $n=0$.

#### Solution

Si l’endomorphisme était diagonalisable, sa matrice dans une base propre serait diagonale avec uniquement des $1$ sur la diagonale. Ce serait donc l’identité, qui a la même action dans toute base.

Lorsque $n\ge 1$, le polynôme $X$ appartient à l’espace. Or son image est
$$\varphi_n(X)=X-1.$$

Ce n’est pas $X$, ce qui exclut la diagonalisabilité. Lorsque $n=0$, tous les polynômes sont des constantes $c$, et $\varphi_0(c)=c$. **L’endomorphisme est diagonalisable exactement pour $n=0$.**

> [!PIEGE]
> Avoir une seule valeur propre ne suffit pas pour conclure « non diagonalisable ». Un endomorphisme scalaire est diagonalisable ; c’est pourquoi il faut tester ici s’il s’agit de l’identité.

### Q30
> [!INDICATION]
> L’équation demande un antécédent d’un vecteur donné. Quelle conséquence de la dimension finie s’applique à l’endomorphisme injectif de Q28 ?

#### Solution

L’espace $\mathbb R_n[X]$ a pour dimension finie $n+1$. Par le théorème du rang, un endomorphisme de cet espace dont le noyau est nul a une image de dimension $n+1$, donc est surjectif. Il est ainsi bijectif.

Le vecteur $X^n$ appartient à $\mathbb R_n[X]$. La surjectivité assure l’existence de son antécédent et l’injectivité en assure l’unicité. C’est le polynôme

$$\boxed{P_n=\varphi_n^{-1}(X^n)}$$

### IV.B — Premières propriétés

### Q31
> [!INDICATION]
> Reprendre le calcul du terme dominant de Q28, cette fois sans équation de vecteur propre.

#### Solution

L’image d’un polynôme non nul de degré $d$ et de coefficient dominant $c$ a encore pour terme dominant $cX^d$ : dans la différence qui définit $\varphi_n$, les coefficients de $X^d$ se soustraient en donnant $2c-c$, non zéro. Or l’image de $P_n$ est exactement $X^n$. En particulier $P_n$ n’est pas nul, et l’égalité des degrés donne

$$\boxed{\deg P_n=n}$$

On lit même que le coefficient dominant de $P_n$ est $1$.

### Q32
> [!INDICATION]
> Évaluer la relation polynomiale aux entiers et la diviser par la puissance de $2$ qui intervient dans (II.1).

> [!INDICATION]
> Identifier une différence de deux termes consécutifs. Effectuer la somme avec une borne supérieure finie pour ne pas perdre le premier terme.

#### Solution

L’identité évaluée en $k$ donne $2P_n(k)-P_n(k+1)=k^n$. Après division par $2^k$,
$$\boxed{\frac{k^n}{2^k}=\frac{P_n(k)}{2^{k-1}}-\frac{P_n(k+1)}{2^k}}$$

Pour voir la compensation, posons $b_k=P_n(k)/2^{k-1}$. Le second terme à droite est précisément $b_{k+1}$ avant le signe moins. En sommant,
$$\begin{aligned}
\sum_{k=0}^K\frac{k^n}{2^k}
&=b_0-b_{K+1}\\
&=2P_n(0)-\frac{P_n(K+1)}{2^K}.
\end{aligned}$$

Le polynôme étant de degré fixé, $P_n(K+1)/2^K\to 0$. Par (II.1), la somme du membre de gauche tend vers $2F_n$. Au rang $n=0$, on évalue bien le monôme constant $X^0$ à la valeur $1$, même pour $k=0$. On conclut dans tous les cas que

$$\boxed{P_n(0)=F_n}$$

> [!PIEGE]
> Le terme initial est $b_0=2P_n(0)$, et non $P_n(0)$. Il compense exactement le facteur $2$ dans la somme de (II.1).

### Q33
> [!INDICATION]
> Dériver l’identité au rang $n+1$. Comment identifier un polynôme sans connaître ses coefficients, grâce à Q30 ?

#### Solution

L’identité au rang $n+1$ a pour membre de droite $X^{n+1}$. En la dérivant et en notant que la dérivée de $P_{n+1}(X+1)$ est $P'_{n+1}(X+1)$, on obtient
$$2P'_{n+1}(X)-P'_{n+1}(X+1)=(n+1)X^n.$$

Après division par $n+1$, on reconnaît l’équation qui caractérise $P_n$. Le candidat $P'_{n+1}/(n+1)$ appartient bien à $\mathbb R_n[X]$ puisque la dérivation abaisse le degré. L’unicité dans cet espace donne

$$\boxed{P'_{n+1}=(n+1)P_n}$$

Cette propriété de dérivation est celle d’une suite d’Appell.

### Q34
> [!INDICATION]
> Itérer la relation précédente pour exprimer une dérivée d’ordre quelconque. En quel point faut-il l’évaluer pour utiliser les nombres de Fubini ?

#### Solution

Après $k$ dérivations, les facteurs descendus sont $n,n-1,\ldots,n-k+1$ et l’indice du polynôme a baissé de $k$. Pour $0\le k\le n$,
$$P_n^{(k)}=\frac{n!}{(n-k)!}P_{n-k}.$$

Évaluons en $0$ et appliquons Q32. Le coefficient d’ordre $k$ dans la formule de Taylor est alors
$$\frac{P_n^{(k)}(0)}{k!}=\binom nk F_{n-k}.$$

Comme $P_n$ est un polynôme de degré $n$, Taylor en zéro est une **égalité exacte**, sans terme de reste. On obtient

$$\boxed{P_n=\sum_{k=0}^{n}\binom nk F_{n-k}X^k}$$

> [!METHODE]
> Deux vérifications rapides de l’indexation : le terme constant doit être $F_n$ (Q32), et le coefficient de $X^n$ doit être $1$ (Q31). On retrouve bien $F_n$ et $F_0$ à ces deux places.

### IV.C — Structure euclidienne

Le produit scalaire proposé utilise les dérivées en deux points. La raison de ce choix apparaît si l’on écrit les coefficients du polynôme $\varphi_n(P)$ plutôt que ceux de $P$.

### Q35
> [!INDICATION]
> Examiner le plus haut degré qui pourrait apparaître avec un coefficient non nul dans une relation linéaire entre les $P_k$.

#### Solution

Supposons qu’une combinaison $\sum_{k=0}^n a_kP_k$ soit nulle avec au moins un scalaire non nul. Prenons le plus grand indice $m$ tel que $a_m\ne 0$. Le terme $a_mP_m$ est de degré $m$, alors que tous les termes d’indices strictement inférieurs sont de degré inférieur ou sont nuls. Le coefficient de $X^m$ ne peut donc pas disparaître : contradiction.

La famille est libre et contient $n+1$ éléments dans l’espace $\mathbb R_n[X]$ de dimension $n+1$. Elle en est une base. En particulier **les scalaires $a_0,\ldots,a_n$ de la décomposition de $P$ existent et sont uniques**.

### Q36
> [!INDICATION]
> Dériver une translation du polynôme, puis itérer. Dans l’expression du produit scalaire, quelle évaluation fait intervenir les deux points $0$ et $1$ ?

> [!INDICATION]
> Interpréter les dérivées normalisées par $j!$ comme des coefficients. Quel polynôme doit être nul lorsque tous ces coefficients s’annulent ?

#### Solution

Pour une dérivation, la règle de composition donne $(P(X+1))'=P'(X+1)$. En répétant la règle, on obtient pour tout $j\ge 0$
$$\begin{aligned}
(\varphi_n(P))^{(j)}(X)
&=2P^{(j)}(X)-P^{(j)}(X+1)\\
&=\varphi_n(P^{(j)})(X).
\end{aligned}$$

La formule comprend $j=0$ et reste valable pour $j>n$, auquel cas les deux membres sont nuls.

Notons $\ell_j(P)$ le coefficient de $X^j$ dans $\varphi_n(P)$, pour $0\le j\le n$. Par Taylor en $0$ et par la commutation démontrée,
$$\begin{aligned}
\ell_j(P)
&=\frac{(\varphi_n(P))^{(j)}(0)}{j!}\\
&=\frac{2P^{(j)}(0)-P^{(j)}(1)}{j!}.
\end{aligned}$$

Le produit demandé est donc la somme $\sum_{j=0}^n\ell_j(P)\ell_j(Q)$. Les coefficients dépendent linéairement de $P$ ; cela donne la bilinéarité, et la symétrie se lit terme à terme. Pour $Q=P$, on obtient une somme de carrés, donc un nombre positif ou nul.

Il reste le caractère **défini** : si cette somme de carrés est nulle, tous les coefficients de $\varphi_n(P)$ sont nuls. Alors $\varphi_n(P)=0$, et l’injectivité de Q28 impose $P=0$. Les quatre propriétés prouvent que **$\langle\cdot,\cdot\rangle$ est un produit scalaire**.

> [!METHODE]
> Prendre le produit scalaire usuel des vecteurs de coefficients après une application linéaire donne toujours une forme positive. C’est l’injectivité de cette application qui empêche un vecteur non nul d’avoir une norme nulle.

### Q37
> [!INDICATION]
> Appliquer la dérivation d’ordre $j$ à l’équation qui définit $P_k$. Examiner ce qui reste en zéro selon la position de $j$ par rapport au degré du monôme de droite.

#### Solution

Pour tout $k$, l’équation de départ est $2P_k(X)-P_k(X+1)=X^k$. Après $j$ dérivations et évaluation en $0$, le membre de gauche devient $2P_k^{(j)}(0)-P_k^{(j)}(1)$. Pour le membre de droite :

- si $j<k$, il reste en facteur une puissance strictement positive de $X$, qui s’annule en $0$ ;
- si $j=k$, la dérivée est le polynôme constant $k!$ ;
- si $j>k$, la dérivée est identiquement nulle.

En notant $\delta_{jk}$ le nombre qui vaut $1$ si $j=k$ et $0$ sinon, on a donc bien

$$\boxed{2P_k^{(j)}(0)-P_k^{(j)}(1)=k!\,\delta_{jk}}$$

Pour $j,k\le n$, la division par $j!$ donne $\ell_j(P_k)=\delta_{jk}$ : lorsque le numérateur est non nul, les deux factorielles sont identiques. Ainsi,
$$\langle P_k,P_m\rangle=\sum_{j=0}^n\delta_{jk}\delta_{jm}.$$

La somme vaut $1$ si $k=m$, et $0$ sinon. Les $P_k$ sont donc de norme $1$ et deux à deux orthogonaux. Ils forment déjà une base par Q35 : **cette base est orthonormée**.

### Q38
> [!INDICATION]
> Partir de la décomposition de Q35 et en prendre le produit scalaire avec un vecteur de base. Utiliser l’orthonormalité, puis les coefficients identifiés en Q36.

#### Solution

Écrivons $P=\sum_{m=0}^n a_mP_m$. Par bilinéarité et orthonormalité, $\langle P,P_k\rangle=a_k$ : tous les termes de la somme disparaissent sauf celui d’indice $k$. D’autre part, le calcul du produit scalaire par Q36 donne
$$\begin{aligned}
\langle P,P_k\rangle
&=\sum_{j=0}^n\ell_j(P)\delta_{jk}\\
&=\ell_k(P).
\end{aligned}$$

La coordonnée cherchée est donc le coefficient de $X^k$ dans $\varphi_n(P)$, soit $(\varphi_n(P))^{(k)}(0)/k!$. En réinsérant toutes les coordonnées,

$$\boxed{P=\sum_{k=0}^n\frac{(\varphi_n(P))^{(k)}(0)}{k!}\,P_k}$$

> [!METHODE]
> Vérification algébrique : appliquer $\varphi_n$ à la décomposition remplace chaque $P_k$ par $X^k$. On retrouve exactement le développement de Taylor de $\varphi_n(P)$ en zéro. Les coordonnées sont donc celles de l’image, et non les coefficients du polynôme de départ.

## Bilan

- **Séries entières.** L’opérateur $x\,\frac{d}{dx}$ multiplie le coefficient de $x^k$ par $k$ sans changer l’exposant. Pour récupérer ensuite un coefficient de Taylor, on dérive au centre et on tient compte de la factorielle.
- **Dénombrement et probabilités.** Un premier bloc distingue des classes disjointes de partitions. Pour $n\ge 1$, la formule (II.1) et le théorème du transfert donnent $2F_n=\mathbb E(X^n)$. La probabilité de dépassement d’un seuil donne ensuite une minoration de ce moment.
- **Asymptotique.** La fonction à sommer n’a pas besoin d’être monotone partout. Il suffit ici d’isoler l’intervalle entier qui contient son maximum et de montrer, avec Stirling, que l’erreur des rectangles est petite **relativement** à l’intégrale.
- **Algèbre.** Pour une famille définie par des antécédents, l’injectivité donne l’unicité ; la commutation avec la dérivation identifie ensuite les dérivées sans calcul explicite des polynômes. Le produit scalaire final se comprend entièrement en lisant les coefficients des images.

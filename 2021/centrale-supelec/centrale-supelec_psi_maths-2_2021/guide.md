# Centrale-Supélec PSI — Maths 2 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f53e71f095ee2203e892a0c8b0d4d6ee65472c4d#diff-0282138b6437170d13ee5e3a6699c724be3509386a31c942ea382aabc82a7ee8) |

## Présentation du sujet

Quatre heures, calculatrice autorisée, pour 40 questions autour d'une même idée : **peut-on reconnaître une fonction ou une loi à partir de la relation entre deux coefficients consécutifs ?** La difficulté tient moins à la longueur des calculs qu'aux rangs où un facteur s'annule. Ces rangs peuvent libérer une condition initiale, arrêter une série ou décaler le début du support d'une loi.

- **I, Q1–Q4 :** récurrences linéaires sur des suites. On apprend à distinguer une identité valable à tout rang d'un quotient valable seulement lorsque son dénominateur est non nul.
- **II, Q5–Q8 :** intégrale impropre à paramètre. Cette partie indépendante construit les outils nécessaires pour manipuler des produits de facteurs non entiers.
- **III, Q9–Q23 :** produits de Pochhammer, séries entières, dérivation, sommation en $1$ et résolution d'une équation différentielle au voisinage de $0$. C'est la partie la plus longue.
- **IV, Q24–Q30 :** deux usages de la formule de Leibniz mènent à l'équation différentielle des polynômes de Laguerre.
- **V, Q31–Q40 :** dénombrement, fonction génératrice, indicatrices et comparaison de deux modes de tirage. Cette partie peut être abordée indépendamment de IV.

**Gestion possible du temps :** 20 min pour I, 20 min pour II, 80 min pour III, 40 min pour IV, 65 min pour V et 15 min de relecture. Les questions Q7–Q12 et Q34–Q36 mobilisent directement des résultats du cours. Un blocage sur la fonction génératrice en Q33 n'empêche pas de traiter le reste des probabilités. Dans ce qui suit, $D$ désigne l'ensemble des réels autres que $0,-1,-2,\ldots$.

## Partie I — Suites et séries hypergéométriques

La définition porte sur l'identité $P(n)u_n=Q(n)u_{n+1}$, avec deux **polynômes** non nuls. Elle ne suppose ni que les termes de la suite soient non nuls, ni que les valeurs prises par les polynômes soient non nulles.

### Q1
> [!INDICATION]
> Partir de la définition d'une suite géométrique. Vérifier séparément que les polynômes proposés conviennent si la raison est nulle.

#### Solution

Soit $r$ la raison. Si $r\neq 0$, l'identité $ru_n=u_{n+1}$ est de la forme voulue : on choisit les polynômes constants $P=r$ et $Q=1$.

Si $r=0$, on ne peut pas retenir le polynôme nul pour $P$. En revanche, $u_0$ est le seul terme susceptible d'être non nul. Prenons donc un polynôme qui s'annule *au rang $0$* : avec $P=X$ et $Q=1$, on a bien $nu_n=u_{n+1}$ au rang $0$ comme aux suivants. **Toute suite géométrique convient.**

### Q2
> [!INDICATION]
> Comparer les écritures factorielles aux rangs $n$ et $n+1$ lorsqu'elles s'appliquent. Éliminer les dénominateurs avant d'examiner les petits rangs.

#### Solution

Pour $n\geq p$, on peut diviser et simplifier les factorielles :
$$\frac{\binom{n+1}{p}}{\binom np}=\frac{n+1}{n+1-p}.$$
On retient l'identité sans quotient
$$(n+1)u_n=(n+1-p)u_{n+1}.$$
Si $n+1<p$, les deux termes de la suite sont nuls. Si $n+1=p$, le terme $u_n$ est nul tandis que $u_{n+1}=1$ ; c'est précisément le facteur $n+1-p$ qui assure l'égalité. Pour $p=0$, le premier calcul couvre déjà tous les rangs. **Les polynômes $X+1$ et $X+1-p$ sont associés.**

### Q3
> [!INDICATION]
> Repérer tous les rangs où la relation n'autorise pas à calculer le terme suivant par division.

> [!INDICATION]
> Écrire les conditions aux trois premiers rangs, puis exprimer la queue de la suite en fonction de sa première valeur libre.

#### Solution

L'application qui à une suite $u$ associe la suite des écarts $P(n)u_n-Q(n)u_{n+1}$ est linéaire. Les solutions forment donc un sous-espace vectoriel : son noyau. Pour en trouver la dimension, étudions la relation dans l'ordre des rangs.

- Au rang zéro, $P(0)=Q(0)=0$. La relation ne lie pas $u_0$ et $u_1$.
- Au rang un, $P(1)=0$ et $Q(1)=-1$, donc $u_2=0$.
- Au rang deux, $P(2)=Q(2)=0$. La relation n'impose aucune condition sur $u_3$.
- Pour $n\geq 3$, on simplifie par $n(n-2)$ et on obtient $u_{n+1}=(n-1)u_n$.

Ainsi $u_n=(n-2)!u_3$ pour $n\geq 3$. Réciproquement, quels que soient $u_0,u_1,u_3$, cette formule et $u_2=0$ construisent une solution. L'application $u\mapsto(u_0,u_1,u_3)$ est donc un isomorphisme sur $\mathbb R^3$.

Les antécédents de la base canonique sont $e_0,e_1,w$. La suite $e_j$ vaut un au rang $j$ et zéro ailleurs. La suite $w$ commence par $0,0,0,1,2,6,\ldots$. Pour $n\geq 3$, son terme général est $w_n=(n-2)!$. **La famille $(e_0,e_1,w)$ est donc une base et la dimension vaut $3$.**

> [!PIEGE]
> Simplifier d'emblée les deux polynômes par leur facteur commun $X(X-2)$ changerait l'espace des solutions : aux rangs $0$ et $2$, l'équation simplifiée imposerait des conditions absentes de l'équation initiale.

### Q4
> [!INDICATION]
> Utiliser d'abord la relation exactement au rang où $P$ s'annule. Chercher ensuite dans quel sens la nullité se propage.

#### Solution

À $n=n_0$, le membre de gauche est nul et le facteur $Q(n_0)$ à droite est non nul. C'est donc $u_{n_0+1}$ qui est nul. Si maintenant $m\geq n_0+1$ et $u_m=0$, on a $Q(m)u_{m+1}=0$. L'hypothèse sur $Q$ entraîne $u_{m+1}=0$. L'initialisation et l'hérédité donnent
$$\boxed{u_n=0\quad\text{pour tout }n\geq n_0+1.}$$
La relation au rang $n_0$ n'oblige pas $u_{n_0}$ à être nul.

## Partie II — Extension de la factorielle

Pour une intégrale sur $]0,+\infty[$, la convergence doit être contrôlée à **deux bornes**. Pour sa continuité en un paramètre, il faut en outre un majorant intégrable indépendant du paramètre au voisinage du point considéré.

### Q5
> [!INDICATION]
> Près de $0$, comparer à une puissance. À l'infini, garder une partie de la décroissance exponentielle comme majorant intégrable.

#### Solution

Fixons $x>0$. La fonction $t\mapsto t^{x-1}e^{-t}$ est continue sur tout segment de $]0,+\infty[$. Lorsque $t$ tend vers $0$, le facteur exponentiel tend vers $1$ ; ainsi l'intégrande est équivalent à $t^{x-1}$. Cette puissance a une intégrale finie entre $0$ et $1$ car $x-1>-1$.

À l'infini, le quotient de l'intégrande par $e^{-t/2}$ est $t^{x-1}e^{-t/2}$, de limite nulle par croissances comparées. Comme $e^{-t/2}$ est intégrable sur $[1,+\infty[$, la seconde borne ne pose pas de difficulté. **$\Gamma(x)$ existe pour chaque $x>0$.**

### Q6
> [!INDICATION]
> Pour appliquer le théorème de continuité, enfermer $x$ dans un segment strictement inclus dans $]0,+\infty[$.

> [!INDICATION]
> À $t$ fixé, le sens de variation de $t^{x-1}$ en $x$ dépend de la position de $t$ par rapport à $1$.

#### Solution

Fixons $0<a<b$. Pour chaque $t>0$, la fonction $x\mapsto e^{(x-1)\ln t}e^{-t}$ est continue. Construisons une domination valable pour tout $x\in[a,b]$ :

- si $0<t\leq 1$, le majorant est $t^{a-1}e^{-t}$ ;
- si $t\geq 1$, le majorant est $t^{b-1}e^{-t}$.

La fonction ainsi constituée est intégrable d'après les estimations de Q5. Le théorème de continuité des intégrales à paramètre donne donc la continuité sur $[a,b]$, et le choix du segment donne **la continuité sur $]0,+\infty[$**.

Enfin, pour chaque $x>0$, l'intégrale sur $[1,2]$ d'une fonction continue strictement positive est strictement positive. L'intégrande étant aussi positif ailleurs, **$\Gamma(x)>0$**.

### Q7
> [!INDICATION]
> Écrire l'intégrale qui définit $\Gamma(x+1)$. Choisir le facteur à dériver pour faire diminuer l'exposant de $t$.

#### Solution

Sur $[\varepsilon,R]$ avec $0<\varepsilon<R$, dérivons $t^x$ et primitivons $e^{-t}$. L'intégration par parties donne
$$\int_\varepsilon^R t^xe^{-t}\,\mathrm dt
=\left[-t^xe^{-t}\right]_{\varepsilon}^{R}
+x\int_\varepsilon^R t^{x-1}e^{-t}\,\mathrm dt.$$
Comme $x>0$, le terme de bord tend vers $0$ à gauche. À droite, il tend aussi vers $0$ par croissance comparée. Les deux intégrales convergent par Q5, d'où
$$\boxed{\Gamma(x+1)=x\Gamma(x).}$$

### Q8
> [!INDICATION]
> Calculer directement la première valeur entière avant d'itérer Q7.

#### Solution

Pour $x=1$, la puissance de $t$ dans l'intégrande est nulle. Ainsi $\Gamma(1)=\int_0^\infty e^{-t}\,\mathrm dt=1$. La relation fonctionnelle multiplie ensuite par $1$ pour passer à $\Gamma(2)$, puis par $2$ pour passer à $\Gamma(3)$. Pour $n\geq 2$, le dernier facteur utilisé est $n-1$. Avec la valeur initiale, on obtient pour tout $n\geq 1$
$$\boxed{\Gamma(n)=(n-1)!.}$$

> [!PIEGE]
> C'est $\Gamma(n+1)$ qui prolonge la valeur $n!$, pas $\Gamma(n)$.

## Partie III — Fonctions hypergéométriques

Le symbole de Pochhammer condense les produits qui apparaissent en itérant une récurrence. Dans la fonction de Gauss, deux de ces produits se trouvent au numérateur ; dans la fonction confluente, il n'y en a qu'un. Cette différence se retrouve dans le rayon de convergence.

### III.A — Symbole de Pochhammer

### Q9
> [!INDICATION]
> Écrire $a=-m$ et repérer l'indice du facteur nul dans le produit de $n$ facteurs.

#### Solution

Les facteurs de $[-m]_n$ sont les nombres $-m+j$ pour $0\leq j<n$. Un seul indice peut donner zéro : $j=m$. Il apparaît si et seulement si $n>m$. Ainsi
$$\boxed{[-m]_n=0\ \Longleftrightarrow\ n\geq m+1.}$$
En particulier, le dernier produit non nul est $[-m]_m=(-1)^m m!$, également valable pour $m=0$ par la convention du produit vide.

### Q10
> [!INDICATION]
> Séparer le premier facteur du produit, plutôt que le dernier.

#### Solution

Le produit $[a]_{n+1}$ commence à $a$ et finit à $a+n$. Après son premier facteur, il reste exactement $n$ facteurs consécutifs commençant à $a+1$. D'où
$$\boxed{[a]_{n+1}=a[a+1]_n.}$$
L'identité ne provient pas d'une division par $a$ : elle vaut aussi si $a=0$. Pour $n=0$, elle s'écrit $[a]_1=a[a+1]_0=a$.

### Q11
> [!INDICATION]
> Pour un entier positif, chercher quelle factorielle contient tous les facteurs du produit. Pour un réel de $D$, utiliser la relation fonctionnelle de $\Gamma$ autant de fois qu'il y a de facteurs.

#### Solution

Pour $a\geq 1$ entier, la factorielle $(a+n-1)!$ contient les facteurs de $[a]_n$, précédés des facteurs de $(a-1)!$. Ainsi
$$\boxed{[a]_n=\frac{(a+n-1)!}{(a-1)!}.}$$

Si $a\in D$, on peut appliquer (II.1) successivement en $a,a+1,\ldots,a+n-1$ : ajouter un entier naturel ne fait pas sortir de $D$. On obtient $\Gamma(a+n)=[a]_n\Gamma(a)$. Il reste à justifier la division par $\Gamma(a)$, notamment si $a<0$. Choisissons $m\in\mathbb N$ assez grand pour que $a+m>0$. La même relation exprime $\Gamma(a+m)>0$ comme le produit $[a]_m\Gamma(a)$, donc $\Gamma(a)$ ne peut pas être nul. Finalement,
$$\boxed{[a]_n=\frac{\Gamma(a+n)}{\Gamma(a)}.}$$
Pour $n=0$, les deux quotients valent $1$, comme $[a]_0$.

> [!METHODE]
> La positivité de $\Gamma$ a été prouvée seulement sur les réels strictement positifs. Un décalage entier suffit à établir sa **non-nullité** sur tout $D$, qui est la propriété nécessaire pour les quotients.

### III.B — Fonction hypergéométrique de Gauss

### Q12
> [!INDICATION]
> Demander ce qu'impliquerait l'annulation d'un facteur du dénominateur pour la valeur de $c$.

#### Solution

Si $n\geq 1$, un facteur nul dans $[c]_n$ donnerait $c=-j$ pour un entier $j$ compris entre $0$ et $n-1$. C'est exclu par $c\in D$. Pour $n=0$, le dénominateur vaut $1$. **Le quotient existe donc à tous les rangs.** Ses numérateurs peuvent, eux, s'annuler sans difficulté.

### Q13
> [!INDICATION]
> Écrire le coefficient de $x^{n+1}$ en distinguant, dans chaque produit et dans la factorielle, le facteur supplémentaire par rapport au coefficient de $x^n$.

#### Solution

Posons
$$h_n=\frac{[a]_n[b]_n}{[c]_n n!}.$$
Passer de $[a]_n$ à $[a]_{n+1}$ multiplie par $n+a$, et de même pour $b$. Au dénominateur, les facteurs supplémentaires sont $n+c$ et $n+1$. Ainsi
$$(n+1)(n+c)h_{n+1}=(n+a)(n+b)h_n.$$
Cette identité ne requiert pas que $h_n$ soit non nul. En comparant à (I.1), **on prend $P=(X+a)(X+b)$ au membre de $h_n$ et $Q=(X+1)(X+c)$ au membre de $h_{n+1}$.**

### Q14
> [!INDICATION]
> Contrairement à Q3, peut-on rencontrer un rang où la valeur du terme suivant est libre ? Examiner ensuite la valeur initiale de la série de Gauss.

#### Solution

Une combinaison linéaire de deux suites de coefficients vérifiant la même relation linéaire homogène la vérifie encore. Les séries demandées forment donc un espace vectoriel. Puisque $c\in D$, on sait résoudre la relation en le coefficient d'indice $n+1$ à tous les rangs :
$$d_{n+1}=\frac{(n+a)(n+b)}{(n+1)(n+c)}d_n.$$
Le choix de $d_0$ détermine toute la série. Or la série de Gauss de Q13 a pour premier coefficient $h_0=1$. Par récurrence, les coefficients de toute solution sont donc $d_n=d_0h_n$. Réciproquement, chacun de ces multiples convient. **La série de $F_{a,b,c}$ forme à elle seule une base ; la dimension vaut $1$.**

### Q15
> [!INDICATION]
> Avant de former un quotient de coefficients consécutifs, revenir à Q9. Y a-t-il des séries pour lesquelles ce quotient finit par ne plus avoir de sens ?

#### Solution

Si $a$ ou $b$ est un entier négatif ou nul, Q9 montre que la série est un polynôme. Son rayon de convergence est **infini**.

Si $a,b\in D$, aucun coefficient $h_n$ n'est nul. Le quotient en valeur absolue est celui de deux polynômes en $n$ de degré deux, de même coefficient dominant :
$$\lim_{n\to\infty}\left|\frac{(n+a)(n+b)}{(n+1)(n+c)}\right|=1.$$
Pour les termes $h_nx^n$, la limite du quotient en valeur absolue est donc $|x|$ si $x\neq 0$. Il y a convergence absolue pour $|x|<1$ et divergence pour $|x|>1$. **Le rayon est $1$ dans ce second cas.**

> [!PIEGE]
> Un rayon de convergence égal à $1$ ne décide pas à lui seul de la convergence en $1$ ou en $-1$. Cela importera en Q18.

### Q16
> [!INDICATION]
> Après dérivation, réindexer pour lire le coefficient de $x^k$. Utiliser cette fois la formule de Q10, qui décale le **paramètre** du produit.

#### Solution

Le rayon trouvé en Q15 est au moins $1$. Sur $]-1,1[$, le théorème de dérivation des séries entières assure que la somme est de classe $\mathcal C^1$ et que sa dérivée est la somme des dérivées des termes. Le coefficient de $x^k$ provient du rang $k+1$ :
$$\begin{aligned}
(k+1)h_{k+1}
&=\frac{[a]_{k+1}[b]_{k+1}}{[c]_{k+1}k!}\\
&=\frac{ab}{c}\frac{[a+1]_k[b+1]_k}{[c+1]_k k!}.
\end{aligned}$$
On reconnaît les trois paramètres décalés, avec $c+1\in D$. Il vient
$$\boxed{F'_{a,b,c}(x)=\frac{ab}{c}F_{a+1,b+1,c+1}(x).}$$
Si $a=0$ ou $b=0$, le facteur nul donne bien la dérivée d'une constante.

### Q17
> [!INDICATION]
> Faire une récurrence sur l'ordre de dérivation en suivant séparément le facteur constant et les paramètres de la fonction restante.

#### Solution

La régularité $\mathcal C^\infty$ sur $]-1,1[$ résulte déjà du théorème sur les séries entières. À l'ordre $0$, il n'y a aucun facteur multiplicatif. Si, à l'ordre $n$, les paramètres sont $a+n,b+n,c+n$, Q16 ajoute le facteur $(a+n)(b+n)/(c+n)$ et augmente les trois paramètres de $1$. Le dénominateur ne s'annule à aucune étape. En regroupant tous les facteurs, on obtient
$$\boxed{F^{(n)}_{a,b,c}(x)=\frac{[a]_n[b]_n}{[c]_n}F_{a+n,b+n,c+n}(x).}$$
Le produit donne également zéro, comme il se doit, pour les dérivées d'un polynôme à un ordre supérieur à son degré.

### Q18
> [!INDICATION]
> Écrire quelques facteurs du quotient des deux produits commençant à $1/2$ et à $3/2$. Quelle primitive d'une fonction usuelle fait apparaître des dénominateurs impairs ?

> [!INDICATION]
> Pour vérifier aussi les extrémités du domaine, on peut intégrer l'identité de somme géométrique **finie**, reste compris.

#### Solution

Le produit $[1]_n$ se simplifie avec $n!$. Dans $[1/2]_n/[3/2]_n$, tous les facteurs se simplifient sauf, pour $n\geq 1$, le premier du numérateur et le dernier du dénominateur. Le coefficient est $1/(2n+1)$, également valable au rang $0$. En substituant $-x^2$, on obtient donc des termes $(-1)^nx^{2n}/(2n+1)$.

Pour identifier la somme et son domaine, écrivons
$$\frac{1}{1+t^2}=\sum_{j=0}^{m}(-1)^jt^{2j}+\frac{(-t^2)^{m+1}}{1+t^2}.$$
En intégrant de $0$ à $x$, le membre de gauche donne $\arctan x$ et la somme donne les puissances $x^{2j+1}/(2j+1)$ avec leurs signes alternés. Pour $|x|\leq 1$, la valeur absolue de l'intégrale du reste est majorée par
$$\int_0^{|x|} t^{2m+2}\,\mathrm dt=\frac{|x|^{2m+3}}{2m+3}.$$
Ce majorant tend vers $0$, **y compris pour $|x|=1$**. Après division par $x$, on trouve
$$\boxed{F_{1/2,1,3/2}(-x^2)=\frac{\arctan x}{x}\qquad(0<|x|\leq 1).}$$
La série donne directement $1$ en $0$ et la formule donne $\pi/4$ aux deux extrémités. Pour $|x|>1$, les termes ne tendent pas vers $0$. Le quotient d'arctangente aurait encore un sens, mais ne serait plus la somme de la série donnée dans l'énoncé.

### Q19
> [!INDICATION]
> Développer le logarithme autour de $0$ et diviser par $x$. Chercher à représenter le dénominateur du coefficient obtenu par un quotient de factorielles.

#### Solution

Dans $]-1,1[$ privé de $0$, le développement du logarithme donne
$$\frac{\ln(1+x)}x=\sum_{k=0}^{\infty}\frac{(-1)^kx^k}{k+1}.$$
Il est commode de laisser le signe dans l'argument de la fonction de Gauss. Il reste à produire $1/(k+1)$ à partir de ses paramètres. En choisissant $1,1,2$, on obtient
$$\frac{[1]_k[1]_k}{[2]_k k!}=\frac{k!}{(k+1)!}.$$
C'est le coefficient souhaité. Le terme constant vaut $1$, en accord avec la valeur prescrite en $0$. **La réponse sur tout l'intervalle est $F_{1,1,2}(-x)$.**

### Q20
> [!INDICATION]
> Évaluer la même quantité de deux manières : par sa série, puis par la formule admise. Commencer par vérifier que ces deux évaluations sont permises.

#### Solution

Le paramètre $-N$ rend nuls les termes de rang $k>N$. On évalue donc un **polynôme** en $1$, sans question de convergence au bord. Pour $k\leq N$, les facteurs de $[-N]_k$ ont pour valeurs absolues $N,N-1,\ldots,N-k+1$ ; ainsi
$$\frac{[-N]_k}{k!}=(-1)^k\binom Nk.$$
L'évaluation directe donne
$$F_{a,-N,c}(1)=\sum_{k=0}^{N}(-1)^k\binom Nk\frac{[a]_k}{[c]_k}.$$

Pour l'autre évaluation, $c$ et $c-a$ appartiennent à $D$ par hypothèse, donc $c+N$ et $c-a+N$ aussi. Les valeurs de $\Gamma$ requises existent, et celles du dénominateur ne sont pas nulles d'après Q11. On peut appliquer la formule fournie et regrouper les facteurs par décalages de $N$ :
$$\begin{aligned}
F_{a,-N,c}(1)&=\frac{\Gamma(c-a+N)}{\Gamma(c-a)}\frac{\Gamma(c)}{\Gamma(c+N)}\\
&=\frac{[c-a]_N}{[c]_N}.
\end{aligned}$$
**En égalant les deux évaluations, on obtient l'identité demandée**, également pour $N=0$ où les deux expressions valent $1$.

### Q21
> [!INDICATION]
> Après la substitution indiquée, faire disparaître les signes dans chaque terme. Examiner ce qui manque pour obtenir le coefficient binomial de rang $N-k$ sur $v$ éléments.

#### Solution

Grâce à $N\leq v$, on a $c=v-N+1>0$ ; de plus $c-a=u+v-N+1>0$. On peut donc utiliser Q20. Grâce à $k\leq N\leq u$, le numérateur $(-1)^k[-u]_k$ vaut $u!/(u-k)!$. Au dénominateur, on a
$$[v-N+1]_k=\frac{(v-N+k)!}{(v-N)!}.$$
La factorielle $(v-N+k)!$ est exactement celle qui accompagne $(N-k)!$ dans $\binom v{N-k}$. Pour reconstituer les numérateurs, multiplions toute l'identité par $\binom vN$. Un terme devient
$$\begin{aligned}
\binom vN\binom Nk\frac{(-1)^k[-u]_k}{[v-N+1]_k}
&=\frac{u!}{k!(u-k)!}\frac{v!}{(N-k)!(v-N+k)!}\\
&=\binom uk\binom v{N-k}.
\end{aligned}$$
Dans l'autre membre, le facteur $[u+v-N+1]_N$ vaut $(u+v)!/(u+v-N)!$, tandis que $[v-N+1]_N=v!/(v-N)!$. Après simplification, il reste
$$\boxed{\sum_{k=0}^{N}\binom uk\binom v{N-k}=\binom{u+v}{N}.}$$

### Q22
> [!INDICATION]
> Imaginer deux groupes disjoints. Quelle information supplémentaire peut-on fixer pour classer tous les choix de $N$ objets ?

#### Solution

Prenons deux groupes disjoints de $u$ et $v$ objets distinguables. Un choix non ordonné de $N$ objets dans leur réunion peut se faire de $\binom{u+v}{N}$ façons. Si l'on fixe à $k$ le nombre pris dans le premier groupe, il reste $N-k$ objets à prendre dans le second. Les deux choix se combinent de $\binom uk\binom v{N-k}$ façons.

Chaque sélection intervient dans **une seule** classe, déterminée par $k$. La somme sur $k$ compte donc exactement toutes les sélections. Cette preuve explique aussi la validité sans l'hypothèse $N\leq\min(u,v)$ : les classes impossibles ont un effectif nul.

### III.C — Fonction hypergéométrique confluente

### Q23
> [!INDICATION]
> Introduire des coefficients inconnus et ramener tous les termes de l'équation à la même puissance de $x$. Traiter aussi le coefficient constant.

> [!INDICATION]
> Après identification des coefficients, la solution n'est encore que candidate : étudier le rayon de sa série et vérifier la réciproque.

#### Solution

Cherchons une solution développable en série entière **en $0$**, de coefficients $d_k$. Sur l'intervalle ouvert de convergence, dérivons terme à terme et lisons le coefficient de $x^k$ :

- Le terme $xy''$ contribue pour $k(k+1)d_{k+1}$.
- Le terme $cy'$ contribue pour $c(k+1)d_{k+1}$.
- Le terme $-xy'$ contribue pour $-kd_k$.
- Le terme $-ay$ contribue pour $-ad_k$.

Pour $k=0$, les deux lignes provenant de termes multipliés par $x$ donnent bien zéro. L'unicité des coefficients d'un développement en série entière impose donc, dès $k=0$,
$$(k+1)(k+c)d_{k+1}=(k+a)d_k.$$
Comme $c\in D$, on peut toujours calculer $d_{k+1}$. L'itération multiplie au numérateur par les facteurs successifs de $[a]_k$, au dénominateur par ceux de $[c]_k$ et de $k!$. Ainsi
$$d_k=d_0\frac{[a]_k}{[c]_k k!}.$$

Si $d_0=0$ ou $a\notin D$, la série est un polynôme. Dans les autres cas, le quotient en valeur absolue de deux coefficients successifs tend vers $0$, car le numérateur de la récurrence est de degré un et son dénominateur de degré deux. Le rayon est donc **infini** dans tous les cas. Réciproquement, la série obtenue se dérive sur $\mathbb R$. La récurrence annule tous les coefficients du membre de gauche de (III.1), qui est donc nul sur $\mathbb R$.

Toute solution sur $\mathbb R$ développable en série entière en $0$ coïncide avec cette somme au voisinage de $0$. Sur $]-\infty,0[$ comme sur $]0,+\infty[$, la division de (III.1) par $x$ donne une équation linéaire à coefficients continus. L'unicité du problème de Cauchy prolonge la coïncidence sur chacun de ces deux intervalles.

Prendre $d_0=1$ définit la solution normalisée
$$\boxed{M_{a,c}(x)=\sum_{k=0}^{\infty}\frac{[a]_k}{[c]_k}\frac{x^k}{k!}.}$$
**L'ensemble cherché est un espace vectoriel de dimension $1$, de base $(M_{a,c})$.**

> [!PIEGE]
> Le coefficient de $y''$ s'annule en $0$. Il ne faut pas invoquer en ce point un théorème pour une équation résolue en $y''$. L'unicité établie ici pour $y(0)$ donné est celle de la solution **développable en série entière**.

## Partie IV — Les polynômes de Laguerre

Il y a deux indices à suivre : le rang $n$ de la fonction $\Phi_n$ et l'ordre de dérivation. La stratégie consiste à obtenir deux relations entre rangs voisins, puis à éliminer le rang $n+1$.

### Q24
> [!INDICATION]
> Lors de chaque dérivation, conserver $e^{-x}$ en facteur. Il suffit alors de transformer un polynôme en un autre.

#### Solution

Si $H$ est un polynôme, la dérivation change $e^{-x}H$ en $e^{-x}(H'-H)$. Pour calculer $L_n$, il faut donc partir de $x^n$, appliquer $n$ fois l'opération $H\mapsto H'-H$, puis diviser par $n!$. Par exemple, pour $n=2$, les polynômes obtenus après une puis deux opérations sont $2x-x^2$ puis $2-4x+x^2$. Pour $n=3$, la troisième opération donne $6-18x+9x^2-x^3$. Après normalisation :
$$\begin{aligned}
L_0(x)&=1,\\
L_1(x)&=1-x,\\
L_2(x)&=1-2x+\tfrac12x^2,\\
L_3(x)&=1-3x+\tfrac32x^2-\tfrac16x^3.
\end{aligned}$$
La constance du terme de degré zéro et l'alternance des signes vont se retrouver dans la formule générale.

### Q25
> [!INDICATION]
> Dans Leibniz, choisir l'indice de sommation de sorte que la puissance de $x$ restante soit justement $x^k$.

#### Solution

Leibniz répartit les $n$ dérivations entre les deux facteurs. Pour qu'il reste la puissance $x^k$, il faut dériver $x^n$ exactement $n-k$ fois. On en tire $(n!/k!)x^k$. Les $k$ dérivations affectées à l'exponentielle donnent $(-1)^ke^{-x}$. Il y a $\binom nk$ façons de répartir ainsi les dérivations, d'où
$$\Phi_n^{(n)}(x)=n!e^{-x}\sum_{k=0}^n\binom nk\frac{(-1)^k}{k!}x^k.$$
La normalisation qui définit $L_n$ supprime précisément $n!e^{-x}$. Par conséquent,
$$\boxed{c_{n,k}=\binom nk\frac{(-1)^k}{k!}.}$$
En particulier $c_{n,0}=1$ et $c_{n,n}=(-1)^n/n!\neq 0$. Ce dernier point assure que le degré est **exactement $n$**, et pas seulement au plus $n$.

### Q26
> [!INDICATION]
> Isoler la dérivée d'ordre $n$ dans la définition de $L_n$, puis dériver une seule fois.

#### Solution

En multipliant l'identité définissant $L_n$ par $n!e^{-x}$, on trouve
$$\boxed{\Phi_n^{(n)}(x)=n!e^{-x}L_n(x).}$$
La dérivation supplémentaire peut porter soit sur l'exponentielle, avec un signe moins, soit sur $L_n$. En remettant $n!e^{-x}$ en facteur,
$$\boxed{\Phi_n^{(n+1)}(x)=n!e^{-x}\bigl(L_n'(x)-L_n(x)\bigr).}$$

### Q27
> [!INDICATION]
> Comparer d'abord $\Phi_{n+1}$ et $\Phi_n$ sans dériver. Appliquer ensuite Leibniz en tenant compte du degré du facteur qui les distingue.

#### Solution

La puissance $x^{n+1}$ contient un facteur $x$ de plus que $x^n$, et l'exponentielle est la même. Ainsi $\Phi_{n+1}=x\Phi_n$ ; les deux membres ont donc aussi même dérivée d'ordre $n+1$. Dans Leibniz, ou bien le facteur $x$ n'est pas dérivé, ou bien il l'est une fois, de $n+1$ manières. Tous les autres termes sont nuls :
$$\Phi_{n+1}^{(n+1)}=x\Phi_n^{(n+1)}+(n+1)\Phi_n^{(n)}.$$
Employons maintenant Q26 et divisons par $(n+1)!e^{-x}$. Le premier terme devient $x(L_n'-L_n)/(n+1)$ et le second devient $L_n$. On obtient
$$\boxed{L_{n+1}(x)=\left(1-\frac{x}{n+1}\right)L_n(x)+\frac{x}{n+1}L_n'(x).}$$

### Q28
> [!INDICATION]
> Cette fois, calculer d'abord $\Phi_{n+1}'$ par la règle du produit. Réécrire le résultat avec des fonctions $\Phi$ avant de prendre les $n+1$ dérivées restantes.

#### Solution

La dérivée du facteur $x^{n+1}$ fait apparaître $(n+1)x^n$, tandis que celle de l'exponentielle reproduit le produit initial avec le signe moins. On a donc $\Phi_{n+1}'=(n+1)\Phi_n-\Phi_{n+1}$. Toutes les fonctions étant de classe $\mathcal C^\infty$, la dérivée d'ordre $n+1$ de cette première dérivée est bien celle d'ordre $n+2$ :
$$\Phi_{n+1}^{(n+2)}=(n+1)\Phi_n^{(n+1)}-\Phi_{n+1}^{(n+1)}.$$
À gauche, la deuxième formule de Q26 s'utilise **au rang $n+1$**. À droite, on utilise successivement sa deuxième formule au rang $n$, puis sa première formule au rang $n+1$. Après division par le facteur commun $(n+1)!e^{-x}$,
$$L_{n+1}'-L_{n+1}=L_n'-L_n-L_{n+1}.$$
Les deux termes non dérivés de rang $n+1$ se compensent :
$$\boxed{L_{n+1}'=L_n'-L_n.}$$

### Q29
> [!INDICATION]
> Chercher deux expressions de $L_{n+1}'$. Commencer par chasser le dénominateur dans Q27.

#### Solution

Q27 fournit $(n+1)L_{n+1}=(n+1-x)L_n+xL_n'$. Prenons la dérivée des deux membres. Les termes en $L_n'$ s'ajoutent : l'un provient de la dérivation de $L_n$, l'autre de celle du facteur $x$. Il vient
$$(n+1)L_{n+1}'=-L_n+(n+2-x)L_n'+xL_n''.$$
Remplaçons le membre de gauche par $(n+1)(L_n'-L_n)$, expression disponible grâce à Q28. En regroupant selon l'ordre des dérivées de $L_n$, on trouve sur tout $\mathbb R$
$$\boxed{xL_n''+(1-x)L_n'+nL_n=0.}$$
On n'a pas eu à diviser par $x$ : l'équation est vraie en $0$ également.

### Q30
> [!INDICATION]
> Identifier les paramètres de (III.1), puis chercher quelle condition fixe le multiple de la solution normalisée.

#### Solution

Dans l'équation de Q29, le coefficient de $L_n'$ est $1-x$, ce qui correspond à $c=1$. Le terme non dérivé a pour coefficient $+n$ alors que (III.1) porte $-a$ ; il faut donc prendre $a=-n$. On sait par Q23 que les solutions développables en série entière sont des multiples de $M_{-n,1}$. Or $L_n$ est un polynôme et son terme constant vaut $1$ par Q25. Le multiple est donc $1$ :
$$\boxed{L_n=M_{-n,1}.}$$

> [!METHODE]
> Pour identifier deux fonctions par une équation différentielle, vérifier la classe où l'unicité est connue et la normalisation. Ici, on peut contrôler le résultat sur les coefficients : $[-n]_k/k!=(-1)^k\binom nk$ pour $k\leq n$, et $[1]_k=k!$.

## Partie V — Loi hypergéométrique

Notons $B=pA$ le nombre de boules blanches et $C=qA=A-B$ celui des noires. La distinction essentielle est celle entre **choisir des boules distinctes** dans un sous-ensemble équiprobable et **répéter des tirages indépendants**.

### V.A — Premiers résultats

### Q31
> [!INDICATION]
> Après la positivité, quelle identité de la partie III permet de calculer la somme des masses, même si certains choix de couleurs sont impossibles ?

#### Solution

Par hypothèse $B$ est entier et $C=A-B$ l'est également. Tous deux sont positifs ou nuls. Les coefficients binomiaux au numérateur sont positifs ou nuls ; celui du dénominateur est strictement positif parce que $0\leq n\leq A$. Il reste à sommer :
$$\begin{aligned}
\sum_{k=0}^n\mathbb P(X=k)
&=\frac{1}{\binom An}\sum_{k=0}^n\binom Bk\binom C{n-k}\\
&=\frac{\binom{B+C}{n}}{\binom An}\\
&=1.
\end{aligned}$$
L'avant-dernière égalité est Vandermonde dans sa version générale. **Il s'agit bien d'une loi de probabilité.**

### Q32
> [!INDICATION]
> Dans la somme de l'espérance, absorber le poids $k$ dans le premier coefficient binomial. Réindexer pour reconnaître une nouvelle somme de Vandermonde.

#### Solution

Le cas $n=0$ est immédiat, tout comme $B=0$ : le comptage est nul et $np=0$. Supposons donc $n\geq 1$ et $B\geq 1$. Le terme de rang zéro de l'espérance ne contribue pas. Pour les autres, $k\binom Bk=B\binom{B-1}{k-1}$. Ainsi
$$\binom An\mathbb E(X)=B\sum_{k=1}^n \binom{B-1}{k-1}\binom C{n-k}.$$
En posant $j=k-1$, on voit que les indices inférieurs ont pour somme $n-1$, et que les effectifs supérieurs ont pour somme $A-1$. Vandermonde donne donc $B\binom{A-1}{n-1}$ pour le membre de droite. Après division par $\binom An$, le quotient des factorielles donne $Bn/A$. Comme $B=pA$,
$$\boxed{\mathbb E(X)=np.}$$

### Q33
> [!INDICATION]
> Déterminer le premier et le dernier rang de masse strictement positive avant de comparer deux masses consécutives.

> [!INDICATION]
> Si le support ne commence pas à zéro, extraire la plus petite puissance de la variable dans la fonction génératrice. Appliquer la caractérisation de Q14 aux coefficients restants.

#### Solution

Notons $u_k=\mathbb P(X=k)$. Pour avoir une masse non nulle il faut pouvoir tirer $k$ blanches et $n-k$ noires. Cela impose $k\leq B$ et $n-k\leq C$, en plus de $0\leq k\leq n$. Le support est donc l'intervalle entier de borne inférieure $s=\max(0,n-C)$ et de borne supérieure $m=\min(n,B)$.

Pour $s\leq k<m$, on peut former un quotient. Passer de $k$ à $k+1$ ajoute une blanche et retire une noire ; les deux quotients de coefficients binomiaux donnent
$$\frac{u_{k+1}}{u_k}=\frac{(B-k)(n-k)}{(k+1)(C-n+k+1)}.$$
Après multiplication, on obtient
$$(k-B)(k-n)u_k=(k+1)(k+C-n+1)u_{k+1}.$$
Cette relation vaut au rang $m$, puisqu'un des facteurs du membre de gauche y est nul et $u_{m+1}=0$. Si $s>0$, elle vaut aussi au rang $s-1$ : $u_{s-1}=0$ et $s+C-n=0$. Les autres rangs hors du support ne relient que des masses nulles. Cela prouve **l'hypergéométricité de la suite sur tout $\mathbb N$**.

Pour reconnaître la série de Gauss, deux configurations sont possibles.

- **Si $C\geq n$**, tirer zéro blanche est possible. Le troisième paramètre $C-n+1$ est strictement positif ; Q14 s'applique directement. Le coefficient constant fixe le multiple, d'où $G_X(z)=u_0 F_{-B,-n,C-n+1}(z)$.
- **Si $C<n$**, toute sélection contient au moins $s=n-C$ blanches. Le paramètre $C-n+1$ serait interdit et $u_0$ est nul. Écrivons donc $G_X(z)=z^s\sum_{j\geq0}u_{s+j}z^j$ ; cette fois le premier coefficient de la somme est non nul.

Pour obtenir une formule unique, posons $v_j=u_{s+j}$ dans les deux cas. Les facteurs du membre de $v_{j+1}$ sont $j+s+1$ et $j+s+C-n+1$. L'un vaut $j+1$, l'autre $j+1+|C-n|$. La récurrence devient donc
$$(j+1)(j+1+|C-n|)v_{j+1}=(j+s-B)(j+s-n)v_j.$$
C'est exactement Q13 avec un troisième paramètre admissible. Comme $v_0=u_s$, Q14 donne, pour tout réel $z$,
$$\boxed{G_X(z)=\frac{\binom Bs\binom C{n-s}}{\binom An}\,z^s F_{s-B,s-n,1+|C-n|}(z).}$$
Les paramètres supérieurs sont entiers négatifs ou nuls : la fonction de Gauss dans cette formule est bien un polynôme.

> [!PIEGE]
> L'hypothèse $n\leq A$ n'implique pas $n\leq qA$. Par exemple, si l'on tire toute l'urne et qu'elle contient des blanches, le comptage est déterministe et sa fonction génératrice est $z^B$, de coefficient constant nul. Le décalage du support traite aussi ce cas.

### V.B — Modélisation

### Q34
> [!INDICATION]
> Examiner la composition de la seconde urne au début de chaque tirage. Représenter une couleur tirée par une indicatrice.

#### Solution

Lorsqu'il y a un tirage à effectuer, $A>0$. Après chaque remise, il y a de nouveau $pA$ boules blanches sur $A$ boules. Pour toute suite d'issues précédentes de probabilité non nulle, le tirage suivant est équiprobable et donne une blanche avec probabilité $p$, une noire avec probabilité $q$. Les indicatrices de tirage d'une blanche sont ainsi indépendantes et de loi de Bernoulli de paramètre $p$. Leur somme $Z$ suit **la loi binomiale $\mathcal B(n,p)$**.

L'espérance d'une indicatrice vaut $p$ et sa variance vaut $p(1-p)$. Les espérances s'ajoutent par linéarité ; ici les variances s'ajoutent aussi par indépendance. On obtient
$$\boxed{\mathbb E(Z)=np}$$
et
$$\boxed{\operatorname{Var}(Z)=npq.}$$
Si $n=0$, le comptage est nul. Sa loi est encore $\mathcal B(0,p)$, concentrée en zéro, et les formules restent vraies.

### Q35
> [!INDICATION]
> Dans la première urne, déterminer ce qu'est une issue équiprobable avant de compter les issues favorables.

#### Solution

Pour un tirage simultané sans remise, une issue élémentaire est un **sous-ensemble** de $n$ boules distinguées parmi les $A$ boules. Il y a $\binom An$ tels sous-ensembles, tous équiprobables. Pour que $Y=k$, choisissons les $k$ blanches parmi $B$, puis les $n-k$ noires parmi $C$. Chaque paire de choix donne une et une seule sélection :
$$\mathbb P(Y=k)=\frac{\binom Bk\binom C{n-k}}{\binom An}.$$
Un choix impossible donne zéro par la convention sur les coefficients binomiaux. Comme $Y$ appartient à $\{0,\ldots,n\}$, cette formule démontre exactement **$Y\sim\mathcal H(n,p,A)$**.

### V.C — Calcul de la variance

### Q36
> [!INDICATION]
> Ici, l'indice d'une indicatrice désigne une **boule**, pas un numéro de tirage. Compter les sélections qui contiennent une boule imposée.

#### Solution

Dans la somme des indicatrices des $B$ boules blanches, chaque boule blanche présente compte pour $1$, les autres pour $0$. Ainsi
$$Y=\sum_{i=1}^B Y_i.$$
Si $n\geq 1$ et $B\geq 1$, fixons une boule blanche d'indice $i$. Pour que cette boule soit tirée, il faut compléter la sélection par $n-1$ boules parmi les $A-1$ restantes. On en déduit
$$\begin{aligned}
\mathbb P(Y_i=1)&=\frac{\binom{A-1}{n-1}}{\binom An}\\
&=\frac nA.
\end{aligned}$$
C'est également son espérance puisqu'il s'agit d'une indicatrice. Dans ce cas, par linéarité, l'espérance de $Y$ vaut $Bn/A$, soit $np$. Si $B=0$, la somme est vide. Si $n=0$, toutes les indicatrices sont nulles. Dans ces deux cas, $np=0$ également. On obtient donc
$$\boxed{\mathbb E(Y)=np.}$$
Q34 donne la même espérance pour $Z$. À effectif et à proportion de blanches identiques, la remise ne change donc pas le nombre moyen de blanches obtenues.

### Q37
> [!INDICATION]
> Interpréter l'événement où le produit des deux indicatrices vaut $1$. Combien de places restent-elles dans la sélection une fois cette paire imposée ?

#### Solution

Le produit ne peut prendre que les valeurs $0$ et $1$. Il vaut $1$ si et seulement si **les deux** boules sont présentes. Une paire d'indices blancs distincts ne peut exister que pour $A\geq2$. Si $n\geq 2$, on compte les sélections en complétant la paire par $n-2$ boules prises parmi les $A-2$ autres. Cela donne
$$\begin{aligned}
\mathbb P(Y_iY_j=1)
&=\frac{\binom{A-2}{n-2}}{\binom An}\\
&=\frac{n(n-1)}{A(A-1)}.
\end{aligned}$$
Pour $n=0$ ou $1$, aucune paire ne peut être présente et la dernière expression vaut $0$. **Le produit suit une loi de Bernoulli de paramètre $n(n-1)/(A(A-1))$.**

> [!PIEGE]
> Multiplier les deux probabilités de présence donnerait $(n/A)^2$. Rien ne justifie l'indépendance de deux présences dans une sélection de taille imposée.

### Q38
> [!INDICATION]
> Développer la variance de la somme de Q36. Q37 fournit précisément le terme qui manque pour calculer une covariance.

> [!INDICATION]
> Compter les paires d'indices **de boules blanches**, non les paires de tirages. Examiner à part les tailles d'urne qui annuleraient un dénominateur.

#### Solution

Pour $A\geq2$, posons $h=n/A$. Chaque $Y_i$ est de Bernoulli de paramètre $h$, donc de variance $h(1-h)$. Pour deux indices distincts, la covariance est la différence entre l'espérance du produit et le produit des espérances. Par Q36 et Q37,
$$\begin{aligned}
\operatorname{Cov}(Y_i,Y_j)
&=\frac{n(n-1)}{A(A-1)}-\frac{n^2}{A^2}\\
&=-\frac{n(A-n)}{A^2(A-1)}\\
&=-\frac{h(1-h)}{A-1}.
\end{aligned}$$
La covariance est strictement négative pour $0<n<A$, ce qui traduit la contrainte sur le nombre de places disponibles. Elle est nulle pour un tirage vide ou complet. Il y a $B$ variances individuelles et $\binom B2$ paires non ordonnées. Dans la variance d'une somme, chaque covariance de paire est comptée deux fois. On trouve
$$\begin{aligned}
\operatorname{Var}(Y)
&=Bh(1-h)-B(B-1)\frac{h(1-h)}{A-1}\\
&=Bh(1-h)\frac{A-B}{A-1}.
\end{aligned}$$
Substituons $B=pA$, $A-B=qA$ et $h=n/A$. On obtient le facteur de correction dû à la taille finie de l'urne :
$$\boxed{\operatorname{Var}(Y)=npq\,\frac{A-n}{A-1}\qquad(A\geq2).}$$

Si $n=1$, il n'y a aucune différence entre les deux modes de tirage ; si $n=0$ ou $pq=0$, les deux variances sont nulles. Dans les autres cas, $n\geq2$ et $npq>0$, le facteur correctif est strictement inférieur à $1$. **Sans remise, la variance est alors strictement plus petite.** En particulier, pour $n=A$, elle est nulle : on récupère toute l'urne. Enfin, si $A=0$, alors $n=0$ ; si $A=1$, alors $p\in\{0,1\}$. Dans ces petites urnes les variances sont toutes deux nulles, sans appliquer de formule comportant $A-1$ au dénominateur.

### V.D — Résultats asymptotiques

### Q39
> [!INDICATION]
> Ici $A$ tend vers l'infini mais les indices inférieurs des coefficients binomiaux restent fixes. Préférer des produits de longueur fixe à une approximation des factorielles.

> [!INDICATION]
> Faire apparaître une division par $A$ dans chaque facteur et vérifier combien de puissances de $A$ se simplifient.

#### Solution

Écrivons $\binom Bk$ comme le produit de $k$ facteurs décroissants commençant à $pA$, divisé par $k!$. Faisons de même pour les $n-k$ facteurs commençant à $qA$ et les $n$ facteurs commençant à $A$ dans $\binom An$. Les factorielles restantes donnent $\binom nk$. Pour $A>0$, on peut diviser chacun des facteurs par $A$, puisqu'il y en a $n$ au numérateur et $n$ au dénominateur. Ainsi
$$\mathbb P(X=k)=\binom nk
\frac{\displaystyle\prod_{j=0}^{k-1}(p-j/A)\prod_{j=0}^{n-k-1}(q-j/A)}
{\displaystyle\prod_{j=0}^{n-1}(1-j/A)}.$$
Cette écriture respecte les coefficients binomiaux nuls : si une couleur manque avant d'atteindre le nombre demandé, un facteur du produit est nul. Elle respecte également $k=0$ et $k=n$ grâce aux produits vides.

Chaque facteur tend vers $p$, $q$ ou $1$ suivant le produit. Leur nombre ne dépend pas de $A$ ; le produit du dénominateur tend vers $1$. On en déduit
$$\boxed{\lim_{A\to+\infty}\mathbb P(X=k)=\binom nk p^k(1-p)^{n-k}.}$$
Les puissances d'exposant zéro valent ici $1$, y compris dans les lois déterministes $p=0$ ou $1$.

> [!METHODE]
> Préciser sur quelles tailles porte la limite : $pA$ doit être entier. Si $p$ est rationnel, on peut faire tendre $A$ vers l'infini parmi les multiples de son dénominateur. Si $p$ est irrationnel, la loi de l'énoncé à $p$ strictement fixé n'existe pour aucune taille entière positive.

### Q40
> [!INDICATION]
> Identifier les masses limites. Relire ensuite la comparaison des deux modes de tirage : quelle quantité est déjà identique, et laquelle ne devient identique qu'à la limite en général ?

#### Solution

Les masses limites de Q39 sont celles de $\mathcal B(n,p)$, loi du comptage avec remise. Pour chaque $k\in\{0,\ldots,n\}$, **la probabilité d'obtenir $k$ boules blanches sans remise tend vers celle du même résultat avec remise**. Les deux premiers moments se calculent par des sommes finies dont chaque terme passe aussi à la limite.

Cela concorde avec les résultats exacts : l'espérance vaut déjà $np$ quel que soit le mode de tirage, tandis que la variance $npq(A-n)/(A-1)$ tend vers $npq$ pour $n$ fixé. Pour comprendre cette approximation, imaginons le tirage sans remise effectué dans un ordre aléatoire. Après $r<n$ tirages dont $w$ blancs, la probabilité que le suivant soit blanc est $(pA-w)/(A-r)$. Son écart à $p$ est $(pr-w)/(A-r)$ : le numérateur reste borné et le dénominateur augmente. **Sur un nombre fixé de tirages, la modification des proportions devient négligeable.**

## Bilan

- **Récurrences :** conserver l'égalité sans quotient pour examiner les zéros. En Q3, un zéro commun libère une condition ; en Q15, un zéro du numérateur termine la série ; en Q33, le premier coefficient non nul indique où reprendre la récurrence.
- **Séries entières :** séparer l'identification des coefficients, la preuve de convergence et la vérification de la réciproque. C'est la méthode de Q23, réutilisable pour reconnaître un polynôme solution d'une équation différentielle. Aux extrémités de l'intervalle de convergence, un argument supplémentaire est nécessaire, comme le contrôle du reste en Q18.
- **Produits et dénombrements :** les mêmes factorielles peuvent coder un décalage de $\Gamma$, un coefficient de série ou un choix non ordonné. L'identité de Vandermonde est le passage entre le calcul de Q21 et les dénombrements de la partie V.
- **Probabilités :** bien choisir ce que désigne une indicatrice. Celles des boules donnent l'espérance sans hypothèse d'indépendance ; les probabilités de présence par paires expliquent la correction de variance. C'est la taille d'échantillon **fixe** devant une population croissante qui justifie ici la limite binomiale.

# HEC Option générale — Mathématiques II 1993 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Au tirage numéro $i$, on appelle succès la sortie de la boule numéro $i$. Dans les deux expériences de l'épreuve, un succès a la même probabilité à un rang donné. Cela suffit-il pour que le **nombre total de succès** ait la même loi ? La distinction entre la loi d'une indicatrice et la loi conjointe de toutes les indicatrices est au cœur du problème.

- **I.** Un taux d'accroissement, puis une intégration par parties, préparent deux calculs de limites.
- **II.** Avec remise, la loi exacte se déduit de l'indépendance des tirages.
- **III.** Pour préparer l'autre modèle, on dénombre les permutations qui fixent exactement $k$ éléments. Le passage du dénombrement à la formule explicite demande une récurrence.
- **IV.** Sans remise, un ordre de sortie est une permutation. On peut calculer les moments à partir des indicatrices et la loi à partir du dénombrement.
- **V.** Une récurrence à deux termes permet de construire toute la liste des probabilités, sans refaire une somme pour chaque valeur.

**Gestion des quatre heures.** Les espérances de II.1 et IV.1 et les dénombrements de III.1 sont abordables indépendamment des calculs d'analyse. Les passages à travailler au brouillon sont III.2. c), où il faut organiser une somme double, et V.2. b), où les factorielles changent avec l'indice. Si la preuve de III.2. c) résiste, son résultat peut servir pour poursuivre : il n'est pas nécessaire de bloquer sur cette preuve pour traiter les moments de IV.

## Partie I

La même constante interviendra par deux voies différentes. Pour la puissance de I.1, on travaille sur son logarithme ; pour la somme de I.2, on garde un reste intégral dont on pourra contrôler la taille.

### Q1
> [!INDICATION]
> Quelle fonction a pour taux d'accroissement en zéro le quotient proposé ?

#### Solution

**1. a)** Prenons $f(x)=\ln(1-x)$, définie au voisinage de zéro. Comme $\ln(1)=0$, le numérateur est bien $f(x)-f(0)$. La dérivée de $f$ est $x\mapsto-1/(1-x)$. Le taux d'accroissement tend donc vers $f'(0)$ :

$$\boxed{\lim_{x\to0^+}\frac{\ln(1-x)}{x}=-1}$$

### Q2
> [!INDICATION]
> La base tend vers $1$, mais l'exposant varie. Prendre le logarithme avant de passer à la limite.

> [!INDICATION]
> Dans le logarithme obtenu, faire apparaître le quotient de la question précédente en posant $x=1/n$.

#### Solution

**1. b)** Pour $n\ge2$, la base est strictement positive, et

$$
\begin{aligned}
\ln\left(\left(1-\frac1n\right)^n\right)
&=n\ln\left(1-\frac1n\right)\\
&=\frac{\ln(1-1/n)}{1/n}.
\end{aligned}
$$

Le dénominateur $1/n$ tend vers zéro par valeurs positives. La limite du logarithme vaut donc $-1$, puis la continuité de l'exponentielle donne

$$\boxed{\lim_{n\to\infty}\left(1-\frac1n\right)^n=e^{-1}}$$

> [!METHODE]
> Un décalage **fixe** de l'exposant ne change pas cette limite : remplacer $n$ par $n-r$ dans l'exposant revient à multiplier par $(1-1/n)^{-r}$, qui tend vers $1$. Cette observation resservira en II.

### Q3
> [!INDICATION]
> Isoler l'intégrale sans son signe alterné et la noter $R_n$. Commencer par le rang zéro.

> [!INDICATION]
> Dans une intégration par parties, quel facteur faut-il dériver pour passer du degré $n$ au degré $n-1$ ?

#### Solution

**2. a)** Définissons le reste positif

$$R_n=\int_0^1\frac{(1-u)^n}{n!}e^{-u}\,du.$$

Au rang zéro, on intègre directement l'exponentielle : $R_0=1-e^{-1}$. Ainsi, $e^{-1}=1-R_0$, ce qui est la formule attendue au rang zéro.

Pour $n\ge1$, on dérive $(1-u)^n/n!$, de dérivée $-(1-u)^{n-1}/(n-1)!$, et l'on prend $-e^{-u}$ pour primitive de $e^{-u}$. Il vient

$$
\begin{aligned}
R_n
&=\left[-\frac{(1-u)^n}{n!}e^{-u}\right]_0^1
  -\int_0^1\frac{(1-u)^{n-1}}{(n-1)!}e^{-u}\,du\\
&=\frac1{n!}-R_{n-1}.
\end{aligned}
$$

Si la formule est acquise au rang $n-1$, son dernier terme est $(-1)^nR_{n-1}$. On le remplace par $(-1)^n(1/n!-R_n)$. Le premier terme de cette différence prolonge la somme jusqu'à $n$, le second donne le nouveau reste. On a donc, pour tout $n\ge0$,

$$\boxed{e^{-1}=\sum_{k=0}^n\frac{(-1)^k}{k!}+(-1)^{n+1}R_n}$$

> [!PIEGE]
> C'est $R_n$ qui est positif, et non le reste **signé** $(-1)^{n+1}R_n$. Vérifier le cas $n=0$ permet de choisir le bon signe dès le départ.

### Q4
> [!INDICATION]
> Sur l'intervalle d'intégration, comparer l'exponentielle à une constante, puis intégrer la puissance restante.

#### Solution

**2. b)** Pour $0<u<1$, on a $0<e^{-u}<1$ et $(1-u)^n>0$. L'intégrale est donc strictement positive. En remplaçant l'exponentielle par $1$, on obtient un majorant strict dont la valeur est

$$
\begin{aligned}
\frac1{n!}\int_0^1(1-u)^n\,du
&=\frac1{n!}\left[-\frac{(1-u)^{n+1}}{n+1}\right]_0^1\\
&=\frac1{(n+1)!}.
\end{aligned}
$$

Cela donne l'encadrement demandé, et même

$$\boxed{0<R_n<\frac1{(n+1)!}\le\frac1{n!}}$$

### Q5
> [!INDICATION]
> Écrire la valeur absolue de l'erreur commise en arrêtant la somme au rang $n$. Que devient son majorant ?

#### Solution

**2. c)** La formule exacte de 2. a) donne

$$\left|e^{-1}-\sum_{k=0}^n\frac{(-1)^k}{k!}\right|=R_n.$$

Or $1/(n+1)!$ tend vers zéro. Le théorème d'encadrement, appliqué à 2. b), montre que l'erreur tend vers zéro :

$$\boxed{e^{-1}=\lim_{n\to\infty}\sum_{k=0}^n\frac{(-1)^k}{k!}}$$

On dispose ainsi non seulement de la limite, mais aussi d'une estimation de l'erreur à chaque rang.

## Partie II

Avec remise, le contenu de l'urne est le même au début de chaque tirage et les tirages sont indépendants. Attention à la définition du succès : la boule visée n'est pas toujours la même, puisque son numéro doit être celui du tirage.

### Q6
> [!INDICATION]
> Rappeler l'espérance de l'indicatrice d'un événement. Pour l'espérance de la somme, est-il nécessaire de connaître les probabilités conjointes ?

#### Solution

**1.** Au rang $i$, la boule $B_i$ est une boule précise parmi $N$. La probabilité de sa sortie est $1/N$. L'espérance d'une indicatrice étant la probabilité de l'événement qu'elle indique,

$$\boxed{\mathbb E(X_i)=\frac1N}$$

En additionnant les $N$ espérances, on obtient

$$\boxed{\mathbb E(S_N)=1}$$

> [!METHODE]
> La linéarité de l'espérance ne demande pas l'indépendance. On pourra reprendre cette partie du raisonnement même lorsque les tirages seront effectués sans remise.

### Q7
> [!INDICATION]
> Fixer d'abord les rangs où le succès doit se produire. Quelle condition faut-il imposer à chacun des rangs restants pour avoir **exactement** $k$ succès ?

#### Solution

**2. a)** Il y a au plus $N$ succès, donc **$p(N,k)=0$ si $k>N$**. Supposons $0\le k\le N$. Soit $I$ un ensemble de $k$ rangs. L'événement « les rangs de succès sont exactement ceux de $I$ » impose $k$ succès et $N-k$ échecs. Comme les tirages sont indépendants, sa probabilité est

$$\left(\frac1N\right)^k\left(1-\frac1N\right)^{N-k}.$$

Deux choix différents de $I$ donnent des événements disjoints. En ajoutant les probabilités des $\binom Nk$ choix possibles, on trouve

$$\boxed{p(N,k)=\binom Nk\left(\frac1N\right)^k\left(1-\frac1N\right)^{N-k}}$$

C'est la loi binomiale $\mathcal B(N,1/N)$. Aux extrémités, l'absence de facteur de succès ou d'échec correspond à un produit vide de valeur $1$. En particulier, pour $N=1$, on a directement $S_1=1$ avec probabilité $1$.

### Q8
> [!INDICATION]
> Traiter séparément le facteur $\binom Nk/N^k$ et la puissance de $1-1/N$.

> [!INDICATION]
> Pour le premier facteur, écrire le quotient des factorielles comme un produit. Combien de facteurs ce produit contient-il quand $N$ varie ?

#### Solution

**2. b)** On fixe $k$. Dès que $N>k$, on peut écrire

$$
\begin{aligned}
\frac{\binom Nk}{N^k}
&=\frac1{k!}\prod_{j=0}^{k-1}\frac{N-j}{N}\\
&=\frac1{k!}\prod_{j=0}^{k-1}\left(1-\frac jN\right).
\end{aligned}
$$

Il y a $k$ facteurs dans le produit, et chacun tend vers $1$. Si $k=0$, le produit est déjà égal à $1$. Le premier facteur étudié tend donc vers $1/k!$.

Pour $N\ge2$, on décompose la puissance restante :

$$\left(1-\frac1N\right)^{N-k}=\left(1-\frac1N\right)^N\left(1-\frac1N\right)^{-k}.$$

Le premier terme du produit tend vers $e^{-1}$ d'après I.1. b), le second vers $1$. On conclut que

$$\boxed{\lim_{N\to\infty}p(N,k)=\frac{e^{-1}}{k!}}$$

> [!PIEGE]
> L'argument « chaque facteur tend vers $1$, donc le produit tend vers $1$ » est permis pour le produit de **$k$ facteurs**, car $k$ est fixé. Il ne s'applique pas à la puissance de **$N$ facteurs** étudiée en I.1. b).

## Partie III

Il n'y a ici aucun tirage à modéliser : on compte des bijections. Une permutation sans point fixe s'appelle un **dérangement**. On note $\alpha_m$ leur nombre sur un ensemble de $m$ éléments ; la convention $\alpha_0=1$ compte l'unique permutation de l'ensemble vide.

### Q9
> [!INDICATION]
> Si les images de $N-1$ éléments sont prescrites et distinctes, combien de choix d'image reste-t-il pour le dernier ?

#### Solution

**1. a)** Fixer tout élément $a$, c'est imposer $s(a)=a$ partout : on obtient uniquement l'identité. Si l'on fixe $N-1$ éléments, toutes leurs images sont prises. Le seul élément non encore affecté doit prendre pour image le seul élément encore disponible, à savoir lui-même. Il est donc impossible de fixer **exactement** $N-1$ éléments :

$$\boxed{\bigl(F(N,N),F(N,N-1)\bigr)=(1,0)}$$

### Q10
> [!INDICATION]
> Classer toutes les permutations à l'aide d'un caractère qui prend une seule valeur entière pour chaque permutation.

#### Solution

**1. b)** Chaque permutation a un nombre de points fixes déterminé, compris entre $0$ et $N$. Elle est comptée dans une et une seule des classes d'effectif $F(N,k)$. Or il y a $N$ choix pour la première image, puis $N-1$ pour la suivante, et ainsi de suite jusqu'au dernier choix. La partition a donc pour effectif total

$$\boxed{\sum_{k=0}^N F(N,k)=N!}$$

### Q11
> [!INDICATION]
> Choisir l'ensemble des points fixes avant de construire la permutation. Quelles images et quels points fixes sont encore autorisés sur le complément ?

#### Solution

**2. a)** Soit $I$ l'ensemble des $k$ points que l'on décide de fixer. Il y a $\binom Nk$ choix pour $I$. Une fois ces points fixés, aucun élément extérieur à $I$ ne peut avoir son image dans $I$, puisque cette image aurait deux antécédents. La restriction au complément de $I$ est donc une permutation de ce complément.

Pour que $I$ soit l'ensemble **exact** des points fixes, cette restriction doit être sans point fixe. Réciproquement, tout dérangement du complément se prolonge de façon unique, en fixant $I$. Le nombre de prolongements vaut donc $\alpha_{N-k}$, d'où

$$\boxed{F(N,k)=\binom Nk\alpha_{N-k}\qquad(0\le k\le N)}$$

> [!PIEGE]
> Le facteur $(N-k)!$ compterait toutes les permutations du complément, y compris celles qui y fixent encore des éléments. Il conviendrait si l'on imposait de fixer $I$ **sans interdire d'autres points fixes**.

### Q12
> [!INDICATION]
> Réunir le dénombrement de 2. a) et la partition de 1. b), puis diviser par le nombre total de permutations.

#### Solution

**2. b)** En remplaçant chaque $F(N,k)$ dans la somme de 1. b), on obtient

$$\sum_{k=0}^N\binom Nk\alpha_{N-k}=N!.$$

Après division par $N!$, le coefficient binomial laisse au dénominateur $k!(N-k)!$. Ainsi,

$$\boxed{\sum_{k=0}^N\frac1{k!}\frac{\alpha_{N-k}}{(N-k)!}=1}$$

Le terme correspondant à $k=0$ est $\alpha_N/N!$. Tous les autres ne font intervenir que des indices de dérangement inférieurs à $N$ : l'identité peut donc servir de récurrence.

### Q13
> [!INDICATION]
> Vérifier que la somme alternée proposée satisfait la même récurrence que le quotient cherché. Pourquoi une récurrence forte sera-t-elle adaptée ?

> [!INDICATION]
> Dans la somme double obtenue après substitution, regrouper les couples $(j,k)$ pour lesquels $j+k$ a une même valeur. Chercher alors un développement binomial.

#### Solution

**2. c)** Appelons $u_m=\alpha_m/m!$ la quantité cherchée et $b_m=\sum_{j=0}^m(-1)^j/j!$ sa valeur proposée. La question précédente caractérise $u_n$ à partir des rangs antérieurs :

$$u_n=1-\sum_{k=1}^n\frac{u_{n-k}}{k!}.$$

Vérifions l'identité correspondante pour $b_n$. En substituant sa définition dans la somme, on rencontre les indices $k\ge0$ et $j\ge0$ tels que $j+k\le n$. Si leur somme est $\ell$, alors $k=\ell-j$ et $j$ parcourt tous les entiers de $0$ à $\ell$. Cela donne

$$
\begin{aligned}
\sum_{k=0}^n\frac{b_{n-k}}{k!}
&=\sum_{k=0}^n\sum_{j=0}^{n-k}\frac{(-1)^j}{j!\,k!}\\
&=\sum_{\ell=0}^n\frac1{\ell!}\sum_{j=0}^{\ell}\binom{\ell}{j}(-1)^j.
\end{aligned}
$$

Si $\ell\ge1$, la somme intérieure est le développement de $(1-1)^\ell$ et vaut zéro. Pour $\ell=0$, elle est réduite au terme $1$. Le total vaut donc $1$ : les $b_n$ satisfont bien la même récurrence que les $u_n$.

**Initialisation :** $u_0=b_0=1$. **Hérédité :** si $u_j=b_j$ à tous les rangs $j<n$, les seconds membres des deux récurrences au rang $n$ sont terme à terme identiques ; ainsi $u_n=b_n$. Par récurrence forte,

$$\boxed{\frac{\alpha_N}{N!}=\sum_{k=0}^N\frac{(-1)^k}{k!}}$$

> [!METHODE]
> Lorsqu'une formule est donnée à démontrer, il n'est pas nécessaire de la deviner en résolvant la récurrence. Il suffit de vérifier qu'elle satisfait la relation et les conditions initiales, puis de justifier que celles-ci déterminent tous les termes.

### Q14
> [!INDICATION]
> Où a-t-on déjà déterminé la limite de ces sommes partielles ?

#### Solution

**2. d)** Le quotient $\alpha_N/N!$ n'est autre que la somme partielle au rang $N$ de I.2. c). On en déduit

$$\boxed{\lim_{N\to\infty}\frac{\alpha_N}{N!}=e^{-1}}$$

Le contrôle du reste de I.2. b) donne même, après multiplication par $N!$,

$$\left|\alpha_N-N!e^{-1}\right|<\frac1{N+1}.$$

Ainsi, dès $N\ge1$, l'entier $\alpha_N$ est l'entier le plus proche de $N!e^{-1}$. C'est une conséquence du contrôle de l'erreur, pas de la seule connaissance de la limite.

## Partie IV

Codons un tirage complet par la permutation $\sigma$ telle que $\sigma(i)$ soit le numéro de la boule obtenue au rang $i$. Sans remise, chaque ordre de sortie a la même probabilité $1/N!$. La condition $Y_i=1$ signifie exactement que $\sigma$ fixe $i$.

### Q15
> [!INDICATION]
> Pour un placement prescrit, compter les façons de remplir les places libres. Recommencer avec deux placements prescrits à des rangs distincts.

#### Solution

**1. a)** Si l'on impose $\sigma(i)=i$, on peut encore permuter librement les $N-1$ autres numéros. En divisant l'effectif $(N-1)!$ par $N!$, on obtient la probabilité du succès au rang $i$, donc

$$\boxed{\mathbb E(Y_i)=\frac1N}$$

Le produit de deux indicatrices est l'indicatrice de l'intersection des deux événements. Pour $i<j$, imposons à la fois $\sigma(i)=i$ et $\sigma(j)=j$. Il reste $(N-2)!$ ordres favorables, d'où

$$\boxed{\mathbb E(Y_iY_j)=\frac1{N(N-1)}}$$

Les probabilités marginales sont donc les mêmes qu'avec remise. Pour la probabilité conjointe, en revanche, le deuxième placement ne fait plus intervenir que $N-1$ boules disponibles une fois le premier placement prescrit.

### Q16
> [!INDICATION]
> Dans la définition de la covariance, distinguer l'espérance du produit et le produit des espérances.

#### Solution

**1. b)** Les espérances calculées en 1. a) donnent

$$
\begin{aligned}
\operatorname{Cov}(Y_i,Y_j)
&=\mathbb E(Y_iY_j)-\mathbb E(Y_i)\mathbb E(Y_j)\\
&=\frac1{N(N-1)}-\frac1{N^2}\\
&=\frac1{N^2(N-1)}.
\end{aligned}
$$

**La covariance est positive.** Ce signe s'explique : sachant que $B_i$ occupe bien sa place, $B_j$ a une chance sur $N-1$, au lieu d'une chance sur $N$, d'occuper la sienne.

### Q17
> [!INDICATION]
> Quelle égalité portant sur les espérances devrait-on nécessairement avoir en cas d'indépendance ?

#### Solution

**1. c)** L'indépendance impliquerait $\mathbb E(Y_iY_j)=\mathbb E(Y_i)\mathbb E(Y_j)$, donc une covariance nulle. La covariance de 1. b) étant non nulle, **les deux indicatrices ne sont pas indépendantes**.

> [!PIEGE]
> Dire seulement que « les tirages sont sans remise » ne calcule pas la dépendance entre les événements particuliers étudiés. Ici, deux **boules différentes** sont attendues à deux places différentes : la première réussite favorise la seconde.

### Q18
> [!INDICATION]
> Séparer le calcul de l'espérance de celui de la variance. Pour le second, combien y a-t-il de paires non ordonnées de rangs distincts ?

#### Solution

**2.** L'espérance est la somme de $N$ espérances égales à $1/N$. Ainsi, $\boxed{\mathbb E(T_N)=1}$.

Pour la variance, chaque $Y_i$ est de loi de Bernoulli, donc de variance $(1/N)(1-1/N)$. Dans la variance de la somme, il faut ajouter aux variances individuelles deux fois la somme des covariances pour $i<j$. Cela donne

$$
\begin{aligned}
\operatorname{Var}(T_N)
&=N\frac1N\left(1-\frac1N\right)+2\binom N2\frac1{N^2(N-1)}\\
&=\left(1-\frac1N\right)+\frac1N\\
&=1.
\end{aligned}
$$

On trouve **$\operatorname{Var}(T_N)=1$** pour $N\ge2$. La comparaison avec la loi binomiale de II est instructive : avec remise, la variance était $1-1/N$. Ici, la contribution totale des covariances est précisément le $1/N$ supplémentaire.

### Q19
> [!INDICATION]
> Traduire « $T_N=k$ » dans le vocabulaire des permutations de la partie III, puis passer de l'effectif à la probabilité.

#### Solution

**3. a)** La somme de $N$ indicatrices ne peut dépasser $N$, donc **$q(N,k)=0$ pour $k>N$**. Pour $0\le k\le N$, l'événement considéré est celui où la permutation des numéros possède exactement $k$ points fixes. Par équiprobabilité,

$$
\begin{aligned}
q(N,k)
&=\frac{F(N,k)}{N!}\\
&=\frac{\binom Nk\alpha_{N-k}}{N!}.
\end{aligned}
$$

Après simplification,

$$\boxed{q(N,k)=\frac{\alpha_{N-k}}{k!(N-k)!}}$$

Vérification aux extrémités supérieures : $q(N,N)=1/N!$ car seul l'ordre identité convient, tandis que $q(N,N-1)=0$ par impossibilité d'avoir un seul point non fixe.

### Q20
> [!INDICATION]
> Garder $k$ constant. Quel est l'indice de la suite de III.2. d) dans la formule précédente ?

#### Solution

**3. b)** Le facteur $1/k!$ est constant. L'autre facteur est la proportion de dérangements sur un ensemble de taille $N-k$. Comme cette taille tend vers l'infini, III.2. d) donne

$$\boxed{\lim_{N\to\infty}q(N,k)=\frac{e^{-1}}{k!}}$$

C'est exactement la limite de $p(N,k)$ trouvée en II.2. b). On reconnaît les probabilités d'une loi de Poisson de paramètre $1$. **L'accord porte sur les limites et non sur les lois à $N$ fixé** : par exemple, pour $N\ge2$, obtenir exactement $N-1$ succès est possible avec remise, impossible sans remise.

## Partie V

Pour le calcul de toute la loi, deux changements sont utiles : remplacer les sommes alternées par une récurrence, puis compter les points **non fixes** pour faire progresser l'indice des dérangements de $0$ jusqu'à $N$.

### Q21
> [!INDICATION]
> Soustraire deux sommes partielles consécutives de III.2. c) : un seul terme subsiste.

> [!INDICATION]
> Après multiplication par la factorielle convenable, écrire la relation un rang plus bas. Comment éliminer les signes alternés ?

#### Solution

**1.** La différence des expressions aux rangs $n$ et $n-1$ s'écrit, pour $n\ge1$,

$$\frac{\alpha_n}{n!}-\frac{\alpha_{n-1}}{(n-1)!}=\frac{(-1)^n}{n!}.$$

Après multiplication par $n!$, le membre de gauche devient $\alpha_n-n\alpha_{n-1}$. Pour $n\ge2$, on dispose donc des deux égalités

$$
\begin{aligned}
\alpha_n-n\alpha_{n-1}&=(-1)^n,\\
\alpha_{n-1}-(n-1)\alpha_{n-2}&=(-1)^{n-1}.
\end{aligned}
$$

Leur addition fait disparaître les seconds membres. En regroupant les deux termes en $\alpha_{n-1}$ puis en factorisant,

$$\boxed{\alpha_n=(n-1)(\alpha_{n-1}+\alpha_{n-2})}$$

Au premier rang utilisable, cela donne $\alpha_2=1$ : l'échange des deux éléments est bien le seul dérangement sur deux éléments.

### Q22
> [!INDICATION]
> Interpréter $q(N,N-k)$ en nombre d'éléments déplacés. Examiner les deux plus petites valeurs de ce nombre.

#### Solution

**2. a)** Notons $Q(N,k)=q(N,N-k)$. Désormais, $k$ compte les éléments déplacés et $N-k$ les points fixes. En remplaçant l'indice de IV.3. a) par $N-k$, on obtient

$$Q(N,k)=\frac{\alpha_k}{k!(N-k)!}.$$

Pour $k=0$, aucun élément n'est déplacé : on doit tirer l'ordre identité. Pour $k=1$, on ne peut construire aucune permutation. Ainsi,

$$\boxed{Q(N,0)=\frac1{N!}}$$

$$\boxed{Q(N,1)=0}$$

> [!PIEGE]
> $Q(N,0)$ n'est pas $q(N,0)$. Le premier terme correspond à **aucun déplacement**, le second à **aucun point fixe**.

### Q23
> [!INDICATION]
> Dans la récurrence de V.1 au rang $k$, diviser par le dénominateur qui transforme $\alpha_k$ en $Q(N,k)$.

> [!INDICATION]
> Pour les deux autres termes, écrire séparément les factorielles associées aux indices $k-1$ et $k-2$ avant de simplifier.

#### Solution

**2. b)** Fixons $N$ et écrivons $Q_k=Q(N,k)$. D'après V.1,

$$Q_k=\frac{k-1}{k!(N-k)!}(\alpha_{k-1}+\alpha_{k-2}).$$

Au rang $k-1$, on a $\alpha_{k-1}=(k-1)!(N-k+1)!Q_{k-1}$. Le coefficient de $Q_{k-1}$ devient donc

$$\frac{(k-1)(k-1)!(N-k+1)!}{k!(N-k)!}=\frac{(k-1)(N-k+1)}{k}.$$

Au rang $k-2$, on a $\alpha_{k-2}=(k-2)!(N-k+2)!Q_{k-2}$. Cette fois, le facteur $k-1$ du numérateur se simplifie avec un facteur de $k!$, et le coefficient vaut

$$\frac{(k-1)(k-2)!(N-k+2)!}{k!(N-k)!}=\frac{(N-k+2)(N-k+1)}{k}.$$

En mettant le facteur commun en évidence, on obtient la forme utile au calcul :

$$\boxed{Q_k=\frac{N-k+1}{k}\bigl((k-1)Q_{k-1}+(N-k+2)Q_{k-2}\bigr)\qquad(2\le k\le N)}$$

### Q24
> [!INDICATION]
> Chaque nouvelle case dépend seulement des deux précédentes. Comment éviter tout calcul de somme alternée ou de factorielle à l'intérieur de la boucle ?

> [!INDICATION]
> Toutes les probabilités ont un dénominateur commun naturel : le nombre d'ordres possibles. On peut remplir d'abord un tableau d'effectifs.

#### Solution

**3.** Posons $A_k=N!Q_k$. Cet entier est le nombre de permutations déplaçant exactement $k$ éléments. La récurrence de 2. b) étant linéaire et homogène, la multiplication de tous ses termes par $N!$ ne la change pas. Les deux valeurs initiales pour les effectifs sont simplement $1$ et $0$.

Pour construire $A_k$, on forme le numérateur entier de la relation avant de le diviser par $k$. La division est exacte puisque le résultat est l'effectif $A_k$. Une fois le tableau rempli, sa somme est le nombre total de permutations : elle fournit le dénominateur sans calculer de factorielle.

```python
from fractions import Fraction

def liste(N, fixes=False):
    A = [1] + [0] * N
    for k in range(2, N + 1):
        m = N - k + 1
        numerateur = m * ((k - 1) * A[k - 1] + (m + 1) * A[k - 2])
        A[k] = numerateur // k

    total = sum(A)
    ordre = reversed(A) if fixes else A
    return [Fraction(a, total) for a in ordre]
```

**Correction de la boucle.** Avant l'itération de rang $k$, les cases jusqu'à $k-1$ contiennent les effectifs voulus. La relation de 2. b) appliquée aux deux dernières donne alors le bon effectif au rang $k$. L'initialisation assure cette propriété avant le rang $2$ ; la dernière itération remplit bien la case $N$.

`liste(N)` donne les $Q(N,k)$ par nombre croissant de déplacements. Si l'on veut les $q(N,k)$ par nombre croissant de points fixes, `liste(N, fixes=True)` lit simplement les mêmes effectifs en sens inverse. Le remplissage utilise un nombre constant d'opérations entières par rang, puis il reste une somme et une conversion en fraction par valeur à produire. Le nombre d'étapes est **linéaire en $N$**, hors coût en bits des grands entiers ; il faut de toute façon écrire $N+1$ valeurs.

**Contrôle pour $N=4$.** Les effectifs par nombre croissant de déplacements sont $(1,0,6,8,9)$, de somme $24$. Par nombre croissant de **points fixes**, la liste des probabilités est donc

$$\left(\frac9{24},\frac8{24},\frac6{24},0,\frac1{24}\right).$$

La position du zéro et celle de la probabilité de l'identité permettent de vérifier le sens de lecture.

## Bilan

- **Choisir le bon modèle.** Les tirages avec remise fournissent des indicatrices indépendantes. Sans remise, il est plus simple de voir le tirage complet comme une permutation uniforme et de compter les places encore libres.
- **Distinguer espérance et variance.** Additionner les probabilités marginales suffit pour l'espérance du nombre de succès. Pour sa variance, il faut aussi examiner les succès simultanés à deux rangs distincts.
- **Compter « exactement ».** Une fois choisis les points fixes, le complément doit être dérangé. Cette contrainte explique à la fois le facteur $\alpha_{N-k}$ dans la loi exacte et la présence de $e^{-1}$ dans la loi limite.
- **Passer d'une preuve à un calcul.** La somme alternée donne la limite ; la différence de deux sommes consécutives donne une récurrence ; la récurrence donne un algorithme linéaire. Ce sont trois usages distincts de la même formule.

# HEC Option générale — Mathématiques II 1992 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Une urne contient autant de blanches que de noires au départ. On s'arrête à la première noire ; tant qu'on tire blanc, l'urne s'enrichit en blanches. Deux questions se distinguent : **finit-on par s'arrêter ?** Et, si l'arrêt est presque sûr, **combien de tirages faut-il en moyenne ?**

La partie I, à renforcement constant, fait travailler les probabilités conditionnelles, les séries à termes positifs et le calcul d'une espérance par les probabilités de queue. La partie II autorise un renforcement variable. Il faut alors décider si un produit de probabilités a une limite nulle, puis convertir un encadrement de ce produit en critère d'arrêt pour un programme Pascal.

**Parcours conseillé.** Les calculs de I.1 et de II.1 a) à c) sont accessibles dès que la composition de l'urne est écrite au bon instant. Les passages à soigner sont le comptage de I.4, la sommation de I.6 d) et la borne d'erreur de II.2 b). En cas de blocage sur l'espérance, on peut commencer la partie II sans avoir terminé I.6. Garder du temps pour l'application numérique : le sujet demande non seulement une valeur, mais aussi de quoi garantir sa précision.

## Partie I

La donnée utile au tirage suivant est la composition de l'urne **après une suite de tirages blancs**. Sur cette suite, la composition est déterministe. Cela permet de calculer la probabilité de chaque rang d'arrêt sans supposer les tirages indépendants.

### Q1
**I.1 a) — Loi du premier rang noir lorsque $a=b$.**

> [!INDICATION]
> Séparer « atteindre le tirage $n$ » et « tirer noir à ce tirage ». Faire l'inventaire des boules après $k$ tirages blancs.

#### Solution

Après $k$ blanches, la remise conserve la boule tirée et le renforcement ajoute au total $kb$ blanches à la composition initiale. Il y a donc $(k+1)b$ blanches pour $b$ noires. Au tirage de rang $j$, s'il a lieu, la proportion de blanches vaut $j/(j+1)$.

Pour atteindre le tirage $n$, les tirages de rangs $1$ à $n-1$ doivent être blancs. Les probabilités conditionnelles se multiplient :
$$\mathbb P(\text{atteindre le tirage }n)=\prod_{j=1}^{n-1}\frac{j}{j+1}=\frac1n.$$
Au tirage $n$, il reste alors $b$ noires parmi $(n+1)b$ boules. En multipliant par cette dernière probabilité conditionnelle, on trouve
$$\boxed{p_n=\frac1{n(n+1)}}.$$
En particulier, $p_1=1/2$, comme l'impose la composition initiale.

> [!PIEGE]
> La proportion de noires au moment du tirage $n$ n'est pas $\mathbb P(X=n)$ : cette proportion est calculée sachant qu'on n'a pas déjà tiré noir.

### Q2
**I.1 b) — Décomposition en éléments simples.**

> [!INDICATION]
> Réduire la somme des deux fractions au même dénominateur, puis identifier le numérateur comme polynôme en $n$.

#### Solution

Le numérateur de $\alpha/n+\beta/(n+1)$ sur le dénominateur $n(n+1)$ est $\alpha(n+1)+\beta n$. Pour qu'il soit constamment égal à $1$, son coefficient de $n$ doit être nul et son terme constant doit valoir $1$. D'où $\alpha=1$ et $\beta=-1$ :
$$\frac{1}{n(n+1)}=\frac1n-\frac1{n+1}.$$

### Q3
**I.1 c) — Somme des masses.**

> [!INDICATION]
> Sommer jusqu'à un rang fini. Repérer les deux termes de bord qui ne se simplifient pas.

#### Solution

En additionnant les différences de I.1 b), le terme $-1/(k+1)$ est annulé par le premier terme de la différence suivante. Il reste
$$\sum_{k=1}^np_k=1-\frac1{n+1}.$$
La limite est $1$. Ainsi toute la masse de la loi est portée par les entiers strictement positifs : **dans le cas $a=b$, l'événement « tirer blanc indéfiniment » a une probabilité nulle.**

### Q4
**I.1 d) — Existence d'une espérance.**

> [!INDICATION]
> Pour l'espérance, la contribution d'une issue n'est pas sa seule probabilité : la pondérer par le rang correspondant.

#### Solution

La série à examiner a pour terme général
$$n\mathbb P(X=n)=\frac{1}{n+1}.$$
Ses sommes partielles tendent vers $+\infty$ puisque la série harmonique diverge. La valeur $0$ de $X$ ne contribue pas au premier moment. **Il n'y a pas d'espérance finie**, bien que le rang d'arrêt soit fini presque sûrement.

> [!METHODE]
> Pour un temps d'attente, vérifier séparément que la loi a une masse totale égale à $1$ aux rangs finis et que la série des rangs pondérés converge. La première vérification ne remplace pas la seconde.

### Q5
**I.2 — Probabilité de $n$ blanches dans le cas général.**

> [!INDICATION]
> Sur l'événement $A_k$, combien d'ajouts ont déjà eu lieu juste avant le tirage de rang $k+1$ ?

#### Solution

Prenons $A_0=\Omega$. L'événement $A_{k+1}$ exige d'abord $A_k$, puis une blanche. Sur $A_k$, il y a $b+ka$ blanches et toujours $b$ noires. Par conséquent,
$$\mathbb P(A_{k+1})=\mathbb P(A_k)\frac{b+ka}{2b+ka}.$$
Partant de $\mathbb P(A_0)=1$ et appliquant cette égalité pour $k=0$ jusqu'à $k=n-1$, on obtient
$$\boxed{\mathbb P(A_n)=\prod_{k=0}^{n-1}\frac{b+ka}{2b+ka}}.$$
Le premier facteur vaut $1/2$ et le dernier utilise seulement $n-1$ renforcements.

### Q6
**I.3 a) — Limite de la probabilité de rester sur les blanches.**

> [!INDICATION]
> Dans le développement du produit demandé, isoler le terme constant et les termes du premier degré.

> [!INDICATION]
> Pour utiliser la minoration obtenue, examiner l'inverse de la probabilité. Comparer la somme qui apparaît à une somme harmonique.

#### Solution

Dans le produit des $1+x_k$, choisir $1$ dans chaque facteur donne $1$ ; choisir $x_k$ dans un seul facteur et $1$ ailleurs donne $x_k$. Tous les autres choix ont une contribution positive ou nulle. Cela prouve
$$\prod_{k=0}^{n-1}(1+x_k)\ge 1+\sum_{k=0}^{n-1}x_k.$$
Or le quotient $(2b+ka)/(b+ka)$ vaut $1+b/(b+ka)$. La minoration s'applique donc exactement à l'inverse de $\mathbb P(A_n)$ :
$$\frac1{\mathbb P(A_n)}\ge 1+\sum_{k=0}^{n-1}\frac{b}{b+ka}.$$
Pour avoir une comparaison valable même à $k=0$, on utilise $b+ka\le\max(a,b)(k+1)$. La somme de droite est ainsi minorée, à la constante $1$ près, par la somme harmonique jusqu'à $n$, multipliée par le nombre strictement positif $b/\max(a,b)$. L'inverse de la probabilité tend vers $+\infty$, donc **$\mathbb P(A_n)\to0$.**

> [!PIEGE]
> Chaque facteur de $\mathbb P(A_n)$ est strictement inférieur à $1$, mais cela ne suffit pas à prouver que le produit tend vers $0$. La partie II donnera précisément un cas où cette conclusion est fausse.

### Q7
**I.3 b) — Probabilité d'arrêt.**

> [!INDICATION]
> Décrire le complémentaire de $A_n$ comme une réunion disjointe, en distinguant les rangs possibles de la première noire.

#### Solution

Une trajectoire qui n'appartient pas à $A_n$ a rencontré une noire au plus tard au rang $n$. Elle possède alors un unique rang d'arrêt $k$ entre $1$ et $n$. Ainsi
$$\sum_{k=1}^{n}\mathbb P(X_a=k)=1-\mathbb P(A_n).$$
Le membre de droite tend vers $1$ par I.3 a). L'arrêt est donc presque sûr, pour **tout** renforcement constant $a$, et $\mathbb P(X_a=0)=0$.

Pour la suite du problème, il importe d'identifier $r_n(a)$. Si les $n$ premiers tirages sont blancs, ou bien l'arrêt se produit plus tard, ou bien il n'a jamais lieu. La deuxième possibilité a une probabilité nulle. Ainsi
$$\boxed{r_n(a)=\mathbb P(X_a>n)=\mathbb P(A_n)}.$$
Cela vaut aussi pour $n=0$ avec $r_0(a)=1$.

> [!PIEGE]
> Avec le codage de l'énoncé, la trajectoire « toujours blanc » donne $X_a=0$, et non $X_a=+\infty$. Les événements $A_n$ et $\{X_a>n\}$ ont la même probabilité, mais leur différence est justement cette trajectoire de non-arrêt.

### Q8
**I.4 a) — Compter les masses dans une somme de probabilités de queue.**

> [!INDICATION]
> Fixer une valeur $j$ de $Y$. Pour quels indices $k$ la masse $p_j$ contribue-t-elle à $\mathbb P(Y>k)$ ?

> [!INDICATION]
> Faire le comptage d'abord pour une somme ayant exactement $m$ termes. Cela évite de confondre le dernier indice et le nombre de termes.

#### Solution

On a $\mathbb P(Y>k)=\sum_{j=k+1}^{\infty}p_j$. Pour $k=0,\ldots,m-1$, la masse $p_j$ apparaît chaque fois que $k<j$ :

- si $j\le m$, elle apparaît pour $k=0,\ldots,j-1$, soit $j$ fois ;
- si $j>m$, elle apparaît pour les $m$ indices.

En notant $S_m=\sum_{j=1}^m jp_j$, le résultat est donc
$$\sum_{k=0}^{m-1}\mathbb P(Y>k)=S_m+m\sum_{j>m}p_j.$$
Pour la somme $E_n$ arrêtée à $k=n$, la masse de chaque $j>n$ est comptée $n+1$ fois :
$$\boxed{E_n=S_n+(n+1)\sum_{j>n}p_j}.$$
Si l'on arrête la somme à $k=n-1$, le coefficient de la queue après $S_n$ est $n$ au lieu de $n+1$.

> [!METHODE]
> Une somme des $m$ premières probabilités de queue représente l'espérance de $\min(Y,m)$. Cette variable est bornée : on peut faire le calcul avant même de savoir si $Y$ est intégrable.

### Q9
**I.4 b) — De l'existence de l'espérance à la convergence de $(E_n)$.**

> [!INDICATION]
> Examiner le signe du terme ajouté lorsqu'on passe au rang suivant. Comparer ensuite le nombre de fois où $p_j$ est compté à son coefficient dans l'espérance.

#### Solution

Chaque somme se déduit de la précédente en ajoutant une probabilité. La suite $(E_n)$ est donc croissante au sens large. Si $\mathbb E(Y)$ existe, chaque masse intervient dans $E_n$ avec un coefficient au plus égal à $j$. En sommant ces comparaisons, on trouve
$$E_n\le\sum_{j=1}^{\infty}jp_j=\mathbb E(Y).$$
Une suite réelle croissante et majorée est convergente. La majoration peut être une égalité ; par exemple, si $Y=1$ presque sûrement, la première probabilité de queue vaut $1$ et toutes les suivantes sont nulles.

### Q10
**I.4 c) — Réciproque.**

> [!INDICATION]
> Dans le comptage de I.4 a), conserver seulement les masses correspondant aux valeurs de $Y$ inférieures ou égales à $n$.

#### Solution

Toutes les masses sont positives ou nulles. La contribution de $p_1,\ldots,p_n$ à $E_n$ est déjà $S_n$. Par conséquent,
$$p_1+2p_2+\cdots+np_n\le E_n.$$
Si $(E_n)$ converge, elle est bornée. La suite des sommes partielles $(S_n)$ est donc elle aussi bornée ; elle est croissante car ses accroissements sont positifs ou nuls. Elle admet une limite finie. Or c'est la finitude de cette limite, et non pas seulement la convergence de $np_n$ vers zéro, qui signifie que **$Y$ admet une espérance**.

### Q11
**I.4 d) — Formule de l'espérance par les queues.**

> [!INDICATION]
> Utiliser simultanément la minoration de I.4 c) et la majoration de I.4 b). Que devient la minoration à la limite ?

#### Solution

Sous l'une des deux hypothèses, nous savons désormais qu'elles sont toutes deux satisfaites. L'encadrement est
$$S_n\le E_n\le\mathbb E(Y).$$
Le terme de gauche est une somme partielle de la série définissant $\mathbb E(Y)$ ; il tend donc vers le terme de droite. Le terme central tend vers la somme de la série des probabilités de queue. On a prouvé
$$\boxed{\mathbb E(Y)=\sum_{k=0}^{\infty}\mathbb P(Y>k)}.\tag{1}$$

> [!METHODE]
> Pour un rang d'arrêt, il est souvent plus simple de calculer la probabilité d'attendre encore après $k$ essais que la probabilité de s'arrêter exactement au suivant. La formule (1) permet alors d'étudier la moyenne sans recalculer la loi du rang.

### Q12
**I.5 a) — Comparaison de deux renforcements.**

> [!INDICATION]
> Comparer les facteurs de $r_n(a)$ un à un, en écrivant la probabilité d'une blanche comme le complément de celle d'une noire.

> [!INDICATION]
> Choisir ensuite comme renforcement de référence celui pour lequel le produit se simplifie.

#### Solution

Fixons $k$. Après $k$ tirages blancs, la probabilité conditionnelle d'une nouvelle blanche vaut
$$1-\frac{b}{2b+ka}.$$
Lorsque $a$ augmente, le dénominateur de la fraction augmente au sens large. L'expression entière augmente donc elle aussi. Les facteurs étant positifs, multiplier les comparaisons de $k=0$ à $k=n-1$ donne
$$r_n(a_1)\le r_n(a_2)\qquad(a_1\le a_2).$$
Pour $n=0$ les deux termes valent $1$. Pour le renforcement $a=b$, le produit des facteurs $(k+1)/(k+2)$ donne $r_n(b)=1/(n+1)$. Si $a\ge b$, chaque $r_n(a)$ est donc **au moins** égal au terme d'une série harmonique décalée. Cela prouve la divergence de $\sum_{n\ge0}r_n(a)$.

### Q13
**I.5 b) — Conséquence pour l'espérance.**

> [!INDICATION]
> Utiliser l'équivalence prouvée en I.4, en vérifiant ce qu'il en est de la valeur $0$ prise par $X_a$.

#### Solution

La variable $X_a$ est strictement positive presque sûrement par I.3 b). On peut la redéfinir égale à $1$ sur $\{X_a=0\}$ sans changer sa loi ni son espérance éventuelle. Elle relève donc de I.4 : une espérance finie exigerait la convergence de la série des $r_n(a)$. Cette série diverge par I.5 a). Ainsi **pour $a\ge b$, l'arrêt a lieu presque sûrement mais son temps moyen est infini.**

### Q14
**I.6 a) — Récurrence et monotonie éventuelle.**

> [!INDICATION]
> Extraire le dernier facteur du produit qui donne $r_{n+1}(a)$. Pour la monotonie demandée, former une différence plutôt qu'un quotient.

#### Solution

On suppose désormais $1\le a<b$ et l'on écrit $r_n=r_n(a)$. L'ajout du facteur correspondant au tirage de rang $n+1$ donne
$$r_{n+1}=r_n\frac{b+na}{2b+na}.$$
Le signe à étudier n'est pas celui de $r_{n+1}-r_n$, mais celui de la différence des rangs pondérés :
$$\begin{aligned}
(n+1)r_{n+1}-nr_n
&=\frac{(n+1)(b+na)-n(2b+na)}{2b+na}\,r_n\\
&=\frac{b-n(b-a)}{2b+na}\,r_n.
\end{aligned}$$
Tous les facteurs autres que $b-n(b-a)$ sont strictement positifs. Comme $b-a>0$, la différence est négative dès que $n>b/(b-a)$. La suite $(nr_n)$ est donc strictement décroissante à partir d'un certain rang. Étant minorée par zéro, elle a une limite finie $\ell\ge0$.

### Q15
**I.6 b) — Que se passerait-il si $\ell$ était non nulle ?**

> [!INDICATION]
> Une suite strictement décroissante qui converge approche sa limite d'un seul côté. En déduire une comparaison pour $r_n$.

#### Solution

Supposons $\ell\ne0$. Puisque $\ell\ge0$, la limite serait strictement positive. Sur la partie strictement décroissante de la suite, chaque $nr_n$ est strictement supérieur à $\ell$ : sinon le terme suivant serait déjà inférieur à la limite et la suite ne pourrait plus remonter. Ainsi, pour $n$ assez grand,
$$r_n>\frac{\ell}{n}.$$
Cette minoration par un multiple strictement positif de $1/n$ entraînerait la divergence de $\sum r_n$. Par I.4, **$X_a$ ne pourrait pas avoir d'espérance finie.**

> [!PIEGE]
> Il s'agit d'une implication, pas d'une équivalence. On ne peut pas montrer la convergence de $\sum r_n$ en se contentant de chercher à prouver $nr_n\to0$.

### Q16
**I.6 c) — Identité à sommer.**

> [!INDICATION]
> Chasser le dénominateur dans la récurrence. Rassembler d'abord les deux termes dont le coefficient est $ak$.

#### Solution

La récurrence au rang $k$ équivaut à
$$(2b+ak)r_{k+1}=(b+ak)r_k.$$
On transporte les termes en $b$ d'un côté, pour obtenir $ak(r_{k+1}-r_k)=br_k-2br_{k+1}$. Ajouter $ar_{k+1}$ des deux côtés fait apparaître $a(k+1)r_{k+1}$ et donne
$$\boxed{a(k+1)r_{k+1}-ak r_k=(a-2b)r_{k+1}+br_k}.\tag{2}$$
Il n'y a pas eu de division par $k$ : le rang $k=0$, nécessaire pour la sommation, est bien inclus.

### Q17
**I.6 d) — Existence puis valeur de l'espérance.**

> [!INDICATION]
> Sommer (2) à rang fini. À gauche, repérer une différence télescopique ; à droite, écrire les deux sommes en fonction d'une seule somme partielle.

> [!INDICATION]
> Conserver le terme de bord de rang $n+1$. Sa limite est accessible avant même de connaître la valeur de $\ell$.

#### Solution

Posons $R_n=\sum_{k=0}^n r_k$. Dans la somme des membres de gauche de (2), tous les termes se compensent sauf le dernier, le terme initial étant $0$. À droite, la somme décalée a perdu $r_0=1$ et gagné $r_{n+1}$. Il vient
$$a(n+1)r_{n+1}=(a-2b)(R_n-1+r_{n+1})+bR_n.$$
En isolant $R_n$ avec un coefficient positif, on trouve
$$(b-a)R_n=2b-a-(an+2b)r_{n+1}.$$
Le dernier produit s'écrit $a(n+1)r_{n+1}+(2b-a)r_{n+1}$. Le premier terme tend vers $a\ell$ d'après I.6 a) ; le second tend vers zéro par I.3. Le membre de droite a donc une limite finie. Puisque $b-a>0$, la série des probabilités de queue converge, et **l'espérance existe**.

Il reste à en déterminer la valeur. Si $\ell$ était non nulle, I.6 b) exclurait précisément cette existence : donc $\ell=0$. Le terme de bord disparaît maintenant à la limite, et (1) donne
$$\boxed{\mathbb E(X_a)=\frac{2b-a}{b-a}}.$$

> [!METHODE]
> L'ordre des conclusions évite un raisonnement circulaire : la simple existence de $\ell$ donne celle de l'espérance ; celle de l'espérance impose $\ell=0$ ; c'est seulement alors que la sommation fournit la valeur numérique en fonction de $a$ et $b$.

## Partie II

Le nombre de blanches après $n$ tirages blancs est maintenant $u_n$. Le calcul à horizon fini reste un produit. Pour décider de ce qui arrive sur une suite illimitée de tirages, on étudiera la somme des logarithmes de ses facteurs.

### Q18
**II.1 a) — Produit associé à une suite $(u_n)$.**

> [!INDICATION]
> Pour le facteur de rang $j$, utiliser la composition de l'urne avant le $j$-ième tirage, non celle qui résulte de ce tirage.

#### Solution

Au départ, la probabilité d'une blanche vaut $1/2$. Si $k$ blanches ont été obtenues, l'urne contient $u_k$ blanches et $b$ noires. La probabilité d'obtenir une blanche de plus, conditionnellement à ces $k$ succès, vaut donc $u_k/(b+u_k)$. En multipliant,
$$q_n=\prod_{k=0}^{n-1}\frac{u_k}{b+u_k}.$$
Le facteur de rang $k=0$ est déjà connu puisque $u_0=b$ : on peut aussi écrire $q_n=\tfrac12\prod_{k=1}^{n-1}u_k/(b+u_k)$. En particulier, $q_n$ ne dépend pas de $u_n$ ; ce dernier ne sert que si le tirage suivant a lieu.

### Q19
**II.1 b) — Variation et limite.**

> [!INDICATION]
> Comparer deux produits successifs. Pour encadrer la limite, regarder aussi le premier tirage.

#### Solution

Pour passer de $q_n$ à $q_{n+1}$, on multiplie par $u_n/(b+u_n)$, un nombre strictement compris entre $0$ et $1$. Les $q_n$ étant positifs, la suite est strictement décroissante. Elle est minorée par $0$ et, pour $n\ge1$, majorée par $q_1=1/2$. D'où **l'existence d'une limite $L\in[0,1/2]$.** Il n'est pas encore possible d'exclure la valeur zéro.

### Q20
**II.1 c) — Masse totale des rangs d'arrêt.**

> [!INDICATION]
> Passer de « au moins $n-1$ tirages blancs » à « exactement $n-1$ tirages blancs avant la noire » par une différence d'événements emboîtés.

#### Solution

Avec $A_0=\Omega$ et $q_0=1$, le tirage noir au rang $n$ correspond à $A_{n-1}\setminus A_n$. Sa probabilité est donc $p_n=q_{n-1}-q_n$. La somme télescopique vaut
$$\sum_{k=1}^n p_k=1-q_n.$$
En passant à la limite, on trouve $\sum_{k\ge1}p_k=1-L$. La réunion disjointe de tous ces événements d'arrêt est l'événement « obtenir un jour une noire ». Son complémentaire, « ne jamais obtenir de noire », a donc pour probabilité **$L$**.

### Q21
**II.1 d) — Critère sur les inverses des $u_n$.**

> [!INDICATION]
> Le logarithme transforme un produit en somme. Choisir le signe du logarithme de façon à obtenir des termes positifs.

> [!INDICATION]
> Sur l'intervalle où se trouve $b/u_k$, encadrer la dérivée de $x\mapsto\ln(1+x)$ entre deux constantes strictement positives, puis intégrer.

#### Solution

En inversant le produit de II.1 a), on obtient des facteurs $1+b/u_k$. Ainsi
$$\ln(1/q_n)=\sum_{k=0}^{n-1}\ln(1+b/u_k).$$
La suite $(u_k)$ est croissante au sens large et $u_0=b$, donc $0<b/u_k\le1$. Or, sur $[0,1]$, la fonction $t\mapsto1/(1+t)$ est comprise entre $1/2$ et $1$. Par intégration de $0$ à $x$,
$$\frac{x}{2}\le\ln(1+x)\le x.$$
Ces inégalités valent pour **chaque** facteur ; en les additionnant, on obtient
$$\frac{b}{2}\sum_{k=0}^{n-1}\frac1{u_k}
\le\ln(1/q_n)
\le b\sum_{k=0}^{n-1}\frac1{u_k}.$$

Si la série des $1/u_k$ converge, la suite des logarithmes est croissante et majorée : elle a une limite finie $s$, et $q_n\to e^{-s}>0$. Si la série diverge, la minoration entraîne $\ln(1/q_n)\to+\infty$, donc $q_n\to0$. Finalement,
$$\boxed{\mathbb P(\text{ne jamais obtenir de noire})=0
\ \Longleftrightarrow\ \sum_{k=0}^{\infty}\frac1{u_k}\ \text{diverge}}.$$

> [!PIEGE]
> Utiliser directement $\ln(1+b/u_k)\sim b/u_k$ demanderait de savoir que $u_k\to+\infty$. L'encadrement par intégration fonctionne aussi pour une suite croissante bornée.

### Q22
**II.1 e) — Deux modes de renforcement.**

> [!INDICATION]
> La quantité ajoutée au tirage blanc de rang $n$ est une différence de deux effectifs successifs. Examiner séparément cette différence et la nature de la série du critère.

#### Solution

**Suite arithmétique.** Pour $u_n=b+na$, la différence $u_n-u_{n-1}$ vaut $a$. On remet donc la blanche tirée et on ajoute toujours le même nombre de blanches : c'est la partie I. Comme $1/(b+na)\sim 1/(an)$, le critère donne $L=0$. Une suite infinie sans noire est de probabilité nulle.

**Suite géométrique.** Pour $u_n=ba^n$, la différence vaut
$$u_n-u_{n-1}=b(a-1)a^{n-1}.$$
Au tirage blanc de rang $n$, on remet la boule et on ajoute cette fois $(a-1)$ fois l'effectif blanc présent avant le tirage. L'effectif blanc est ainsi multiplié par $a$. Or $1/u_n=a^{-n}/b$ est le terme d'une série géométrique de raison $1/a<1$. D'après II.1 d), $L>0$ : **avec une probabilité non nulle, tous les tirages seront blancs**, alors même que les $b$ noires restent dans l'urne.

### Q23
**II.2 a) — Expression de $q_n(a)$.**

> [!INDICATION]
> Dans chaque facteur de II.1 a), diviser le numérateur et le dénominateur par le nombre de blanches.

#### Solution

Au rang $k+1$, si ce tirage a lieu, le nombre de blanches est $ba^k$. La probabilité conditionnelle d'une blanche est donc $1/(1+a^{-k})$ : le paramètre $b$ s'élimine. Ainsi
$$\boxed{q_n(a)=\prod_{k=0}^{n-1}(1+a^{-k})^{-1}}.$$
On connaît le premier terme, $q_1(a)=1/2$, et la relation de calcul $q_{n+1}(a)=q_n(a)/(1+a^{-n})$. La limite $L(a)$ est positive, sans qu'il soit nécessaire de la calculer explicitement.

### Q24
**II.2 b) — Vitesse de convergence.**

> [!INDICATION]
> Pour comparer les rangs $n$ et $n+p$, simplifier d'abord les facteurs communs. Quelle somme géométrique reste-t-il à contrôler si l'on majore chaque facteur par une exponentielle ?

> [!INDICATION]
> Pour l'encadrement de $e^x$, penser à la tangente et à la corde. Pour passer d'une borne sur un quotient à une erreur absolue, utiliser l'encadrement de $L(a)$.

#### Solution

**1. Somme des exposants.** Le premier terme est $a^{-n}$, il y a $p$ termes et la raison est $1/a$. Notons $B_n=1/((a-1)a^{n-1})$. Alors
$$\begin{aligned}
\sum_{k=n}^{n+p-1}a^{-k}
&=a^{-n}\frac{1-a^{-p}}{1-a^{-1}}\\
&=B_n(1-a^{-p})\\
&\le B_n.
\end{aligned}$$

**2. Encadrement de l'exponentielle.** Par convexité, $e^x$ est au-dessus de sa tangente en $0$, d'équation $y=1+x$. Pour $x\in[0,1]$, le graphe est aussi au-dessous de la corde entre $(0,1)$ et $(1,e)$, donc $e^x\le1+(e-1)x$. Comme $e<3$, on a bien
$$1+x\le e^x\le1+2x\qquad(0\le x\le1).$$

**3. Du quotient à l'erreur.** Les facteurs d'indices inférieurs à $n$ disparaissent du quotient :
$$\frac{q_n(a)}{q_{n+p}(a)}=\prod_{k=n}^{n+p-1}(1+a^{-k}).$$
Le produit est au moins égal à $1$. En majorant chaque facteur par $e^{a^{-k}}$, puis la somme des exposants par $B_n$, on trouve
$$1\le\frac{q_n(a)}{q_{n+p}(a)}\le \exp(B_n).$$
L'hypothèse $a\ge2$ assure $B_n\le1$ dès $n=1$, ce qui permet d'utiliser l'autre moitié de l'encadrement : $\exp(B_n)\le1+2B_n$. On fait tendre $p$ vers l'infini à $n$ fixé. Puisque $L(a)>0$, le quotient tend vers $q_n(a)/L(a)$ ; en soustrayant $1$ et en multipliant par $L(a)$, on trouve
$$q_n(a)-L(a)\le 2B_n L(a)\le B_n.$$
Enfin, $L(a)\le q_{n+1}(a)<q_n(a)$. L'estimation complète est
$$\boxed{0<q_n(a)-L(a)\le\frac1{(a-1)a^{n-1}}}.\tag{3}$$

### Q25
**II.2 c) — Algorithme Pascal et approximation de $L(2)$.**

> [!INDICATION]
> Ne pas recalculer le produit entier : conserver sa valeur et le seul facteur nécessaire à l'itération suivante.

> [!INDICATION]
> Faire porter le test d'arrêt sur la borne d'erreur prouvée, et vérifier l'indice du tout premier facteur après l'initialisation.

#### Solution

Au début du traitement du rang $n$, on maintient trois valeurs : `q` représente $q_n(a)$, `t` représente $a^{-n}$ et `borne` représente $B_n$. Pour passer au rang suivant, on divise `q` par $1+\texttt{t}$, puis `t` et `borne` par $a$. L'initialisation doit représenter le même rang dans les trois variables : pour $n=1$, le produit vaut $1/2$, mais la puissance à utiliser **pour la prochaine mise à jour** est $1/a$.

```pascal
program Urne(input, output);
var
  a, n: integer;
  eps, q, t, borne: real;
begin
  readln(a, eps);
  n := 1;
  q := 0.5;
  t := 1.0 / a;
  borne := 1.0 / (a - 1);
  while borne >= eps do
  begin
    writeln(n:4, ' ', q:12:9);
    q := q / (1.0 + t);
    t := t / a;
    borne := borne / a;
    n := n + 1
  end;
  writeln(n:4, ' ', q:12:9)
end.
```

La borne tend vers zéro, donc pour tout $\varepsilon>0$ le test finit par échouer. Le dernier affichage est celui d'un produit dont l'erreur est inférieure à $\varepsilon$.

Pour $a=2$, la borne est $2^{-(n-1)}$. Au rang $14$, elle vaut $1/8192$, encore supérieur à $10^{-4}$ ; au rang $15$, elle vaut $1/16384$, inférieur à $10^{-4}$. Le calcul donne $q_{15}(2)\simeq0{,}209724$. Puisqu'il s'agit d'une approximation **par excès**, l'intervalle certifié avant arrondi est
$$q_{15}(2)-2^{-14}\le L(2)<q_{15}(2).$$
En élargissant les bornes décimales, on obtient $0{,}20966<L(2)<0{,}20973$. On peut donc annoncer $\boxed{L(2)\simeq0{,}2097}$ à $10^{-4}$ près.

> [!PIEGE]
> Un petit écart entre deux produits consécutifs ne borne pas à lui seul l'écart à la limite. C'est (3), qui tient compte de tous les facteurs restants, qui certifie l'arrêt du calcul.

### Q26
**II.2 d) — Dépendance en $a$ et limite de $L(a)$.**

> [!INDICATION]
> Cette fois, fixer le rang et faire varier le paramètre. Pour la limite finale, chercher un rang où le produit a la même valeur pour tous les paramètres.

#### Solution

Soient $1\le a_1\le a_2$. À $k$ fixé, $a_1^{-k}\ge a_2^{-k}$. En ajoutant $1$ puis en prenant les inverses, on voit que chaque facteur du produit pour $a_1$ est inférieur ou égal au facteur correspondant pour $a_2$. Par multiplication,
$$q_n(a_1)\le q_n(a_2).$$
L'ordre est conservé au passage à la limite en $n$ : la suite des $L(a)$, pour $a\ge2$, est croissante.

Pour identifier sa limite, il n'est pas nécessaire d'intervertir deux passages à la limite. Au rang $1$, le produit vaut toujours $1/2$. La borne (3) devient
$$0<\frac12-L(a)\le\frac{1}{a-1}.$$
Le majorant tend vers zéro quand $a$ tend vers l'infini. Par encadrement,
$$\boxed{L(a)\longrightarrow\frac12}.$$

Ce résultat a une interprétation : le risque de tirer noir au **premier** tirage reste égal à $1/2$, quel que soit $a$. C'est seulement après une première blanche qu'un renforcement très important peut rendre les tirages noirs ultérieurs très improbables.

## Bilan

- **Pour calculer un rang d'arrêt**, commencer par la probabilité d'atteindre chaque rang. Elle s'obtient en multipliant les probabilités conditionnelles le long de la suite des blanches ; la différence de deux probabilités successives donne la masse au rang exact.
- **Pour passer de l'arrêt presque sûr au temps moyen**, la question n'est plus de savoir si les probabilités de queue tendent vers zéro, mais si leur **série** converge. Le cas $a=b$ sépare nettement ces deux propriétés : l'arrêt est presque sûr et la queue vaut $1/(n+1)$.
- **Pour étudier un produit long**, prendre son logarithme fournit ici un critère en termes de $\sum 1/u_n$. Pour le calcul numérique, comparer plutôt deux produits dont les premiers facteurs se simplifient : on obtient une borne sur tout le reste, exploitable comme test d'arrêt.

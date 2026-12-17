# HEC Générale, économique et technologique — Mathématiques II 1991 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Le problème part d’une question de jeu : **combien le joueur a-t-il gagné au moment où il obtient son $r$-ième pile ?** Même à $r$ fixé, on ne connaît pas à l’avance le nombre de mises qu’il aura payées. Si les mises augmentent, une longue attente, bien que peu probable, peut suffire à faire diverger une espérance.

- **Partie I.** Une somme géométrique, puis une différence de deux polynômes, donnent la somme d’une famille de séries à coefficients binomiaux.
- **Partie II.A et B.** On distingue le nombre de piles en $n$ jets du nombre de jets nécessaires pour obtenir $r$ piles. La même technique de dénombrement sert ensuite à traiter un jeu qui s’arrête dès que l’un des deux côtés a été obtenu $N$ fois.
- **Partie II.C.** Les trois feuillets comportent deux rubriques C), toutes deux corrigées ci-dessous. La mise fixe permet de comprendre la comptabilité du jeu. Avec les mises géométriques, il faut en plus étudier la convergence des séries d’espérance.

**Organisation des 4 heures.** Les sommes finies, les lois usuelles de II.A, le support demandé en II.B et les mises d’un franc sont des questions abordables à traiter sans attendre la fin. Une répartition possible consiste à consacrer environ trois quarts d’heure à l’analyse, une heure à II.A–B, puis à réserver l’essentiel du temps restant aux mises géométriques et à la vérification des conditions d’existence.

On note $p=1-x$ la probabilité de pile ; celle de face est $x$, avec $0<x<1$. « Admettre une espérance » signifie ici être intégrable : la moyenne de la valeur absolue doit être finie.

## Partie I — Résultats préliminaires d’analyse

Le fil conducteur est la multiplication d’une somme par $1-x$. Elle fait apparaître les **différences de deux coefficients consécutifs**, mais aussi un terme au-delà du degré de la somme initiale.

### Q1
> [!INDICATION]
> Aligner la somme des puissances de $x$ et la même somme multipliée par $x$. Quels termes n’ont pas de correspondant ?

#### Solution

**1.** La somme $s(n,0)$ commence en $x^0$ et finit en $x^n$. La somme $x s(n,0)$ commence en $x$ et finit en $x^{n+1}$. En soustrayant, on trouve $(1-x)s(n,0)=1-x^{n+1}$. Comme $x\ne1$,

$$\boxed{s(n,0)=\frac{1-x^{n+1}}{1-x}}$$

À $x$ fixé dans $]0,1[$, le numérateur tend vers $1$. Ainsi,

$$\boxed{\lim_{n\to\infty}s(n,0)=\frac1{1-x}}$$

### Q2
> [!INDICATION]
> Pour comparer une puissance de $n$ à une puissance de $x$, examiner le quotient de deux termes consécutifs.

#### Solution

**2.a)** Pour $u_n=nx^n$ et $n\ge1$,

$$\frac{u_{n+1}}{u_n}=x\left(1+\frac1n\right).$$

La limite de ce quotient est $x$, strictement inférieur à $1$. Choisissons un réel $q$ entre $x$ et $1$. À partir d’un rang $n_0$, on a $u_{n+1}\le q u_n$. Par itération, $0\le u_n\le u_{n_0}q^{n-n_0}$ pour $n\ge n_0$. Le majorant tend vers zéro :

$$\boxed{\lim_{n\to\infty}nx^n=0}$$

> [!METHODE]
> Une autre comparaison consiste à prendre le logarithme. Dans $\ln n+n\ln x$, le terme linéaire négatif l’emporte sur $\ln n$. Cette preuve se généralise aussitôt à $n^r x^n$.

### Q3
> [!INDICATION]
> Dans $s(n,1)-xs(n,1)$, calculer d’abord le coefficient d’une puissance intérieure $x^k$, puis traiter à part les deux extrémités.

#### Solution

**2.b)** Le coefficient de $x^k$ dans $s(n,1)$ vaut $k+1$. Pour $1\le k\le n$, celui de $x^k$ dans $xs(n,1)$ vaut $k$ : la différence est donc $1$. Le terme constant reste égal à $1$. Enfin, le seul terme de degré $n+1$ vient de la somme que l’on retranche. Ainsi,

$$\boxed{(1-x)s(n,1)=s(n,0)-(n+1)x^{n+1}}$$

On peut maintenant passer à la limite : $s(n,0)$ tend vers $1/(1-x)$ et le terme de bord tend vers zéro par 2.a), appliquée au rang $n+1$. Il reste à **diviser** par $1-x$ :

$$\boxed{\lim_{n\to\infty}s(n,1)=\frac1{(1-x)^2}}$$

### Q4
> [!INDICATION]
> De quel monôme $(k+1)x^k$ est-il la dérivée ? Remonter ainsi à une somme géométrique finie avant de dériver.

#### Solution

**2.c)** Introduisons le polynôme $P(t)=1+t+\cdots+t^{n+1}$. Son terme de plus haut degré a pour dérivée $(n+1)t^n$ : c’est bien $P'(x)$ qui vaut $s(n,1)$. Près de $x$, on peut écrire $P(t)=(1-t^{n+2})/(1-t)$. La règle de dérivation d’un quotient donne

$$\begin{aligned}
P'(x)&=\frac{-(n+2)x^{n+1}(1-x)+1-x^{n+2}}{(1-x)^2}\\
&=\frac{1-(n+2)x^{n+1}+(n+1)x^{n+2}}{(1-x)^2}.
\end{aligned}$$

Les termes en $(n+2)x^{n+1}$ et $(n+1)x^{n+2}$ tendent vers zéro par 2.a). On retrouve **$1/(1-x)^2$**.

> [!PIEGE]
> La convergence d’une suite de fonctions ne suffit pas à autoriser la dérivation de sa limite. Ici, on dérive un polynôme pour chaque $n$, puis on passe à la limite dans la formule calculée.

### Q5
> [!INDICATION]
> Comparer deux coefficients binomiaux voisins dans le triangle de Pascal.

> [!INDICATION]
> Appliquer la différence obtenue aux puissances de degrés $1$ à $n$. Pour le degré $n+1$, il n’y a qu’un seul coefficient à prendre en compte.

#### Solution

**3.a)** Posons $c_k=\binom{r+k}{r}$, de sorte que $s(n,r)=\sum_{k=0}^n c_kx^k$. Pour $r,k\ge1$, on veut comparer $c_k$ et $c_{k-1}$. En prenant $\binom{r+k-1}{r-1}$ comme facteur commun dans les écritures factorielles, il vient

$$\begin{aligned}
c_k-c_{k-1}
&=\left(\frac{r+k}{r}-\frac{k}{r}\right)\binom{r+k-1}{r-1}\\
&=\binom{r+k-1}{r-1}.
\end{aligned}$$

C’est l’identité de Pascal sous forme de différence. Or le calcul sur les polynômes donne

$$(1-x)s(n,r)=c_0+\sum_{k=1}^n(c_k-c_{k-1})x^k-c_nx^{n+1}.$$

Puisque $c_0=1$, le terme constant et la somme jusqu’à $n$ reconstituent exactement $s(n,r-1)$. Ainsi,

$$\boxed{(1-x)s(n,r)=s(n,r-1)-\binom{r+n}{r}x^{n+1}}$$

### Q6
> [!INDICATION]
> À $r$ fixé, écrire le coefficient binomial comme le produit de $r$ facteurs dépendant de $n$.

> [!INDICATION]
> Distinguer l’indice qui tend vers l’infini et celui sur lequel porte la récurrence.

#### Solution

**3.b)** Étudions d’abord $n^rx^n$ pour $n\ge1$. Son logarithme s’écrit

$$\ln(n^rx^n)=n\left(r\frac{\ln n}{n}+\ln x\right).$$

La parenthèse a une limite strictement négative. Le logarithme tend donc vers $-\infty$ et **$n^rx^n\to0$**. Pour $r\ge1$, on a aussi

$$\frac1{n^r}\binom{n+r}{r}=\frac1{r!}\prod_{j=1}^r\left(1+\frac jn\right).$$

Le produit contient un nombre fixe de facteurs et tend vers $1$ avant multiplication par $1/r!$. Par conséquent, **$\binom{n+r}{r}x^n\to0$**. Pour $r=0$, c’est simplement la limite de $x^n$.

Passons à la récurrence **sur $r$**. L’initialisation $r=0$ est la question 1. Supposons que la limite de $s(n,r-1)$ soit $(1-x)^{-r}$. Dans la relation de 3.a), le terme de bord tend vers zéro d’après le calcul précédent. Par division par $1-x$, la limite au rang $r$ existe et vaut

$$\boxed{s(r)=\frac1{(1-x)^{r+1}}}$$

### Q7
> [!INDICATION]
> Commencer par les valeurs du paramètre auxquelles s’applique 3.b). Pour les autres, vérifier la condition nécessaire de convergence portant sur le terme général.

#### Solution

**3.c)** Notons $y>0$ le paramètre de la série. Lorsque $0<y<1$, les sommes partielles sont précisément les $s(n,r)$ de 3.b) avec $y$ à la place de $x$. La série converge, et même

$$\sum_{k=0}^{\infty}\binom{r+k}{r}y^k=(1-y)^{-r-1}.$$

Pour $y=1$, les termes sont au moins égaux à $1$, y compris si $r=0$. Pour $y>1$, ils sont minorés par $y^k$. Dans ces deux cas ils ne tendent pas vers zéro et, étant positifs, leur série diverge vers $+\infty$. Le domaine de convergence demandé est donc **$0<y<1$**.

## Partie II — A) Nombre de piles et rang du succès

Deux points de vue sur les mêmes jets : $S_n$ compte des succès pendant une **durée fixée**, tandis que $T_r$ mesure une durée jusqu’à un **nombre fixé de succès**. On utilisera les sommes de la partie I avec $1-x=p$.

### Q8
> [!INDICATION]
> Associer à chaque jet une variable qui vaut $1$ en cas de pile et $0$ en cas de face. Que représente leur somme ?

#### Solution

**A.1.** Notons $I_j$ l’indicatrice de pile au jet $j$. Ces variables sont indépendantes et suivent la loi de Bernoulli de paramètre $p$. On a $S_n=I_1+\cdots+I_n$. Pour obtenir $j$ piles, on choisit leurs $j$ places, et chaque configuration ainsi choisie a pour probabilité $p^j x^{n-j}$. Donc $S_n$ suit la **loi binomiale $\mathcal B(n,p)$** :

$$\mathbb P(S_n=j)=\binom njp^jx^{n-j}\qquad(0\le j\le n).$$

Une indicatrice de paramètre $p$ a pour espérance $p$ et pour variance $p(1-p)$. L’espérance s’additionne par linéarité ; la variance s’additionne ici par indépendance :

$$\boxed{\mathbb E(S_n)=np}$$

$$\boxed{\operatorname{Var}(S_n)=npx}$$

### Q9
> [!INDICATION]
> Décrire tous les résultats des jets jusqu’au premier pile inclus. Pour les moments, décaler l’indice de façon à retrouver les puissances $x^k$ de la partie I.

#### Solution

**A.2.** Si le premier pile arrive au jet $t$, les $t-1$ premiers jets sont tous des faces. Il n’y a qu’une seule suite de résultats possible jusqu’à ce jet inclus, et sa probabilité est

$$\boxed{\mathbb P(T_1=t)=px^{t-1}\qquad(t=1,2,\ldots)}$$

C’est la loi géométrique de paramètre $p$. En écrivant $t=k+1$, on obtient

$$\begin{aligned}
\mathbb E(T_1)&=p\sum_{k=0}^{\infty}(k+1)x^k\\
&=p\,s(1)\\
&=\frac1p.
\end{aligned}$$

Pour le deuxième moment, le produit $(k+1)(k+2)$ vaut $2\binom{k+2}{2}$. Il est donc commode de calculer d’abord $\mathbb E[T_1(T_1+1)]=2p\,s(2)$, qui vaut $2/p^2$. On retranche ensuite $\mathbb E(T_1)$ pour obtenir $\mathbb E(T_1^2)$, puis le carré de l’espérance pour obtenir la variance. Il vient

$$\boxed{\operatorname{Var}(T_1)=\frac{x}{p^2}}$$

> [!PIEGE]
> Le nombre de faces avant le premier pile commence à $0$. Le numéro du jet du premier pile commence à $1$. Ce décalage ne change pas la variance, mais change l’espérance.

### Q10
> [!INDICATION]
> Isoler le résultat du dernier jet. Que doit-on savoir sur les jets précédents : leur ordre exact, ou seulement leur nombre de piles ?

> [!INDICATION]
> Pour vérifier la somme des probabilités, identifier le second indice de $s(n,\cdot)$ correspondant au coefficient binomial obtenu.

#### Solution

**A.3.a)** L’égalité $T_r=k+r$ impose deux conditions : les $k+r-1$ premiers jets ont donné $r-1$ piles, et le jet $k+r$ donne pile. Réciproquement, si les deux conditions sont vérifiées, le dernier pile est bien le $r$-ième. En prenant $S_0=0$, cette équivalence couvre aussi le tout premier jet.

Le nombre de piles antérieures dépend des premiers jets seulement, donc est indépendant du résultat du dernier jet. L’application de la loi binomiale, suivie de la multiplication par $p$, donne

$$\boxed{\mathbb P(T_r=k+r)=\binom{k+r-1}{r-1}p^r x^k\qquad(k\ge0)}$$

Les nombres en dessous de $r$ sont exclus. Vérifions qu’il ne manque pas de probabilité :

$$\begin{aligned}
\sum_{k=0}^{\infty}\mathbb P(T_r=k+r)&=p^r s(r-1)\\
&=p^r(1-x)^{-r}\\
&=1.
\end{aligned}$$

Le temps d’attente $T_r$ est donc fini avec probabilité $1$.

> [!PIEGE]
> Un facteur $\binom{k+r}{r}$ compterait aussi des suites dont le dernier jet est une face. Seules les places des $r-1$ premiers piles sont libres.

### Q11
> [!INDICATION]
> Dans la série de l’espérance, absorber le facteur $k+r$ dans la factorielle du numérateur du coefficient binomial.

#### Solution

**A.3.b)** En multipliant chaque probabilité par la valeur $k+r$ de la variable, on rencontre l’identité

$$(k+r)\binom{k+r-1}{r-1}=r\binom{k+r}{r}.$$

L’intérêt de cette transformation est que le facteur extérieur ne dépend plus de $k$, et que la série restante est exactement celle de la partie I :

$$\begin{aligned}
\mathbb E(T_r)&=rp^r\sum_{k=0}^{\infty}\binom{k+r}{r}x^k\\
&=rp^r s(r)\\
&=\frac rp.
\end{aligned}$$

La convergence est garantie par $x<1$. **En moyenne, obtenir $r$ piles nécessite $r/p$ jets.**

### Q12
> [!INDICATION]
> Pour un rang $t$, regrouper les deux poids $t^2$ et $t$ avant de les multiplier par la probabilité.

#### Solution

**A.3.c)** Pour $t=k+r$, le poids total est $t(t+1)$. Le facteur $t$ vient d’être absorbé en A.3.b) ; le facteur $t+1$ s’absorbe de la même façon. Plus précisément,

$$t(t+1)\binom{k+r-1}{r-1}=r(r+1)\binom{k+r+1}{r+1}.$$

La série qui intervient cette fois est $s(r+1)$. D’où

$$\begin{aligned}
\mathbb E(T_r^2)+\mathbb E(T_r)&=r(r+1)p^r s(r+1)\\
&=\frac{r(r+1)}{p^2}.
\end{aligned}$$

Il faut retrancher $r/p$ pour isoler le moment d’ordre deux. On obtient $\mathbb E(T_r^2)=(r^2+rx)/p^2$. La variance est le moment d’ordre deux **moins le carré de la moyenne**, soit

$$\boxed{\operatorname{Var}(T_r)=\frac{rx}{p^2}}$$

Pour $r=1$, les deux moments redonnent bien ceux de la loi géométrique de A.2.

## Partie II — B) Arrêt au premier côté obtenu N fois

La règle d’arrêt change : un pile peut faire finir le jeu, mais une face le peut également. Il faut donc vérifier dans tout dénombrement qu’aucun des deux côtés n’a déjà atteint le seuil.

### Q13
> [!INDICATION]
> Combien de résultats peut-on accumuler sans qu’aucun des deux compteurs n’atteigne $N$ ? Vérifier aussi que les valeurs intermédiaires sont réalisables.

#### Solution

**B.1.** L’arrêt le plus tôt possible a lieu après $N$ jets : les premiers jets peuvent tous être identiques. Tant que le jeu continue, on a au plus $N-1$ piles et au plus $N-1$ faces. Après $2N-2$ jets sans arrêt, les deux compteurs valent donc nécessairement $N-1$ : le jet suivant termine le jeu.

Pour s’assurer qu’il n’y a pas de trou entre les bornes, fixons $k$ entre $0$ et $N-1$. Si l’on obtient d’abord $k$ faces puis $N$ piles, l’arrêt a lieu au jet $N+k$. Cette suite a une probabilité positive. Le support de $Z$ est bien

$$\boxed{\{N,N+1,\ldots,2N-1\}}$$

### Q14
> [!INDICATION]
> Reprendre le raisonnement du dernier jet imposé. Quelle borne sur le nombre de faces empêche tout arrêt antérieur par face ?

#### Solution

**B.2.** Si le jeu s’arrête sur pile au jet $N+k$, ce jet est le $N$-ième pile. Dans les $N+k-1$ premières positions, on doit donc placer $N-1$ piles et $k$ faces. Si $k<N$, ces deux effectifs sont strictement inférieurs au seuil : **tout ordre** des premiers résultats convient. Il y a $\binom{N+k-1}{k}$ choix des places des faces. En comptant aussi le pile final, chacun de ces choix a pour probabilité $p^N x^k$.

La probabilité cherchée est donc

$$\boxed{\binom{N+k-1}{k}p^N x^k\qquad(0\le k<N)}$$

Pour $k\ge N$, obtenir autant de faces avant le dernier pile aurait déjà terminé le jeu. La probabilité demandée est alors **zéro**, et non la probabilité ordinaire d’avoir $T_N=N+k$.

### Q15
> [!INDICATION]
> Partitionner l’événement d’arrêt suivant le côté sorti au dernier jet. Que devient le dénombrement en échangeant les rôles de pile et de face ?

#### Solution

**B.3.** À une date d’arrêt donnée, le dernier jet est soit pile, soit face, et ces événements sont incompatibles. Pour un arrêt sur face, les $N+k-1$ premiers jets comportent $k$ piles et $N-1$ faces, suivis d’une dernière face. Sa probabilité s’obtient donc en échangeant $x$ et $p$ dans B.2. Par addition,

$$\boxed{\mathbb P(Z=N+k)=\binom{N+k-1}{k}\bigl(p^Nx^k+x^Np^k\bigr)\qquad(0\le k<N)}$$

Toutes les autres probabilités sont nulles. Les deux cas épuisent les possibilités puisque l’arrêt se produit au plus tard au jet $2N-1$. En particulier, si $N=1$, la formule donne $p+x=1$ pour l’arrêt au premier jet.

## Partie II — C) Mise d’un franc (feuillet 2/3)

On revient aux rangs $T_r$ : la règle d’arrêt en $Z$ de la rubrique B ne s’applique plus. Il est utile de compter séparément les **recettes** et les **mises payées**, y compris la mise du jet gagnant.

### Q16
> [!INDICATION]
> Au premier pile, compter le nombre de versements reçus et le nombre de francs déjà misés.

#### Solution

**C.1.** Jusqu’au premier succès inclus, le joueur a joué $T_1$ fois. Ses dépenses sont donc de $T_1$ francs. Il ne reçoit un versement qu’au dernier jet, et ce versement est de $\lambda$ francs. La différence donne

$$\boxed{G_1=\lambda-T_1}$$

L’espérance de $T_1$ étant finie, on peut prendre l’espérance de cette différence :

$$\boxed{\mathbb E(G_1)=\lambda-\frac1p}$$

> [!PIEGE]
> Le paiement est de $\lambda$ francs, mais le bénéfice **du jet gagnant** est de $\lambda-1$ francs. Il ne faut ni oublier sa mise, ni la soustraire deux fois.

### Q17
> [!INDICATION]
> Au moment $T_r$, laquelle des deux quantités est fixée d’avance : le nombre de mises ou le nombre de paiements ?

#### Solution

**C.2.** À l’issue du jet $T_r$, le nombre de succès est exactement $r$, quelle que soit la suite des jets. La recette totale est donc $r\lambda$. En revanche, il a fallu payer une mise à chaque jet jusqu’à $T_r$ inclus. Ainsi,

$$\boxed{G_r=r\lambda-T_r}$$

Il n’est pas nécessaire de chercher la loi du gain : l’expression est affine en $T_r$, dont on connaît déjà la moyenne. Il vient

$$\boxed{\mathbb E(G_r)=r\left(\lambda-\frac1p\right)}$$

### Q18
> [!INDICATION]
> Dans l’espérance précédente, identifier le coefficient de $r$ et discuter son signe.

#### Solution

**C.3.** La moyenne par succès, $\lambda-1/p$, ne dépend pas de $r$. Son signe est aussi celui de $\lambda p-1$, puisque $p>0$. Il y a donc trois cas :

- si $\lambda p<1$, l’espérance du gain tend vers **$-\infty$** ;
- si $\lambda p=1$, l’espérance est **nulle pour tout $r$**, et sa limite est $0$ ;
- si $\lambda p>1$, l’espérance tend vers **$+\infty$**.

Le seuil a une interprétation directe : $\lambda p$ est le paiement moyen pour un franc misé à un jet ; il faut le comparer à la dépense d’un franc.

## Partie II — C) Mises géométriques (feuillet 3/3)

La mise du jet $j$ est maintenant $a^{j-1}$. Ainsi, le premier jet coûte un franc, et le rapport entre deux mises consécutives est $a$. Le paiement en cas de pile vaut $\lambda$ fois la mise du jet concerné.

### Q19
> [!INDICATION]
> Remplacer $a$ par $1$ dans chaque mise, avant de faire un calcul de somme.

#### Solution

**C.1.a)** Lorsque $a=1$, toutes les puissances $a^{j-1}$ valent $1$. Sur les $T_1-1$ faces, le joueur perd un franc à chaque fois ; sur le pile final, son bénéfice est $\lambda-1$. Ainsi,

$$\begin{aligned}
G_1&=-(T_1-1)+(\lambda-1)\\
&=\lambda-T_1.
\end{aligned}$$

Comme $\mathbb E(T_1)=1/p$, l’espérance est **$\lambda-1/p$ francs**.

### Q20
> [!INDICATION]
> Compter les jets qui donnent chacun un bénéfice de $\lambda-1$ francs et ceux qui coûtent un franc sans paiement.

#### Solution

**C.1.b)** Au moment du $r$-ième succès, on a obtenu $r$ piles et $T_r-r$ faces. Avec $a=1$, le gain est donc

$$\begin{aligned}
G_r&=r(\lambda-1)-(T_r-r)\\
&=r\lambda-T_r.
\end{aligned}$$

En remplaçant $T_r$ par sa moyenne dans cette expression affine, on retrouve

$$\boxed{\mathbb E(G_r)=r\left(\lambda-\frac1p\right)}$$

Cette valeur servira de contrôle pour la limite lorsque $a$ tendra vers $1$.

### Q21
> [!INDICATION]
> Calculer d’abord le gain pour une valeur fixée $T_1=t$. La dépense totale est une somme géométrique, la recette dépend de la seule mise finale.

> [!INDICATION]
> Regrouper les termes qui dépendent de $a^t$. Avant de calculer leur espérance, regarder si leur coefficient peut s’annuler.

#### Solution

**C.2.a)** Supposons $a>1$. Si $T_1=t$, le joueur a misé $1,a,\ldots,a^{t-1}$ et reçoit $\lambda a^{t-1}$. Son gain s’écrit donc

$$\begin{aligned}
G_1&=\lambda a^{T_1-1}-\frac{a^{T_1}-1}{a-1}\\
&=\frac1{a-1}+\left(\frac{\lambda}{a}-\frac1{a-1}\right)a^{T_1}.
\end{aligned}$$

Notons $c=1/(a-1)$ et $b=\lambda/a-c$. Comme $a^{T_1}$ prend au moins deux valeurs distinctes avec probabilité positive, le gain est constant exactement si $b=0$. L’équation est $\lambda(a-1)=a$, d’où

$$\boxed{a=\frac{\lambda}{\lambda-1}}$$

Cette valeur est bien supérieure à $1$. Le gain vaut alors **$c=\lambda-1$ francs**, quel que soit le rang du premier pile.

Pour traiter le cas général, utilisons la loi de $T_1$. Le terme de la série de $\mathbb E(a^{T_1})$ correspondant à $T_1=k+1$ vaut $ap(ax)^k$. La raison de la série est donc **$ax$**, et non $a$ :

$$\mathbb E(a^{T_1})=\frac{ap}{1-ax}\quad\text{si }ax<1.$$

Pour $ax\ge1$, la série positive diverge. Dans le domaine $ax<1$, posons $u=ap/(1-ax)$. On peut y prendre l’espérance terme à terme dans $G_1=c+b a^{T_1}$ :

$$\begin{aligned}
\mathbb E(G_1)&=\frac{1-u}{a-1}+\frac{\lambda}{a}u\\
&=\frac{\lambda p-1}{1-ax}.
\end{aligned}$$

Si $ax\ge1$ et $b\ne0$, l’ajout de la constante $c$ ne restaure pas l’intégrabilité : pour $t$ assez grand, $|c+b a^t|\ge |b|a^t/2$. Si $b=0$, au contraire, $G_1$ est une constante et son espérance vaut $\lambda-1$ **sans condition sur $ax$**.

> [!PIEGE]
> On ne peut pas soustraire deux espérances infinies. Il faut d’abord effectuer les simplifications sur le gain lui-même : elles peuvent faire disparaître toute la partie non intégrable.

### Q22
> [!INDICATION]
> Au deuxième succès, il y a eu deux recettes, à des dates différentes, mais une seule somme de toutes les mises depuis le début.

> [!INDICATION]
> Pour étudier la nécessité d’une condition de convergence, on peut fixer le premier résultat à pile et laisser varier l’attente du deuxième pile.

#### Solution

**C.2.b)** Les deux recettes sont $\lambda a^{T_1-1}$ et $\lambda a^{T_2-1}$. On en retranche les mises jusqu’au rang $T_2$. Avec les notations $b,c$ de C.2.a),

$$\begin{aligned}
G_2&=\lambda a^{T_1-1}+\lambda a^{T_2-1}-\frac{a^{T_2}-1}{a-1}\\
&=c+\frac{\lambda}{a}a^{T_1}+b a^{T_2}.
\end{aligned}$$

Si $ax<1$, on sait déjà que $\mathbb E(a^{T_1})=u$. La loi de $T_2$ attribue à $k+2$ la probabilité $(k+1)p^2 x^k$. D’après la partie I,

$$\begin{aligned}
\mathbb E(a^{T_2})&=(ap)^2\sum_{k=0}^{\infty}(k+1)(ax)^k\\
&=u^2.
\end{aligned}$$

Les deux puissances sont intégrables. En regroupant les termes de leur combinaison linéaire, on obtient

$$\begin{aligned}
\mathbb E(G_2)&=\frac{1-u^2}{a-1}+\frac{\lambda}{a}(u+u^2)\\
&=(1+u)\left(\frac{1-u}{a-1}+\frac{\lambda}{a}u\right)\\
&=(1+u)\frac{\lambda p-1}{1-ax}.
\end{aligned}$$

Examinons maintenant $ax\ge1$.

- Si $b=0$, le dernier terme aléatoire a disparu, mais $G_2=c+(\lambda/a)a^{T_1}$ est positif et a une espérance infinie.
- Si $b\ne0$, considérons l’événement $T_1=1$, de probabilité $p>0$. Conditionnellement à cet événement, $T_2=1+D$, où l’attente supplémentaire $D$ suit la loi géométrique de paramètre $p$ : les jets après le premier sont indépendants de celui-ci. Dans $G_2$, tout est alors fixé sauf le terme $b a^{1+D}$. Comme en C.2.a), l’espérance conditionnelle de $|G_2|$ est infinie ; l’espérance de $|G_2|$ est donc infinie elle aussi.

**La condition $ax<1$ est nécessaire et suffisante pour $G_2$.** L’exception du gain constant au premier succès ne se prolonge pas au deuxième.

### Q23
> [!INDICATION]
> Pour $r$ succès, indexer les recettes par les dates $T_1,\ldots,T_r$, et les dépenses par les dates ordinaires $1,\ldots,T_r$.

> [!INDICATION]
> Dans la loi de $T_j$, que devient le facteur $x^k$ après multiplication par $a^{k+j}$ ? Utiliser ensuite deux sommes différentes : la série en $k$, puis la somme finie en $j$.

#### Solution

**C.2.c)** Pour chaque déroulement du jeu, les $r$ recettes sont les paiements aux jets où pile est sorti. Les dépenses forment une seule somme géométrique. On a donc

$$G_r=\frac{\lambda}{a}\sum_{j=1}^r a^{T_j}-\frac{a^{T_r}-1}{a-1}.$$

Commençons par le cas $ax<1$. Pour $1\le j\le r$, la loi de A.3.a) et le résultat de I.3.b) appliqué avec $ax$ à la place de $x$ donnent

$$\begin{aligned}
\mathbb E(a^{T_j})&=(ap)^j\sum_{k=0}^{\infty}\binom{k+j-1}{j-1}(ax)^k\\
&=\frac{(ap)^j}{(1-ax)^j}\\
&=u^j.
\end{aligned}$$

Le gain, somme finie de variables intégrables, est intégrable. Il reste une somme géométrique en $u$. On a $u-1=(a-1)/(1-ax)$, donc $u\ne1$ et $u/(u-1)=ap/(a-1)$. Ainsi,

$$\begin{aligned}
\mathbb E(G_r)&=\frac{\lambda}{a}\sum_{j=1}^r u^j-\frac{u^r-1}{a-1}\\
&=(u^r-1)\left(\frac{\lambda}{a}\frac{u}{u-1}-\frac1{a-1}\right)\\
&=\frac{\lambda p-1}{a-1}(u^r-1).
\end{aligned}$$

En revenant à $x$, c’est bien

$$\boxed{\mathbb E(G_r)=\frac{1-\lambda(1-x)}{a-1}\left[1-\left(\frac{a(1-x)}{1-ax}\right)^r\right]}$$

**Pourquoi $ax<1$ est-il aussi nécessaire pour $r\ge2$ ?** Réécrivons le gain en isolant son dernier terme :

$$G_r=c+\frac{\lambda}{a}\sum_{j=1}^{r-1}a^{T_j}+b\,a^{T_r}.$$

Si $ax\ge1$ et $b\ne0$, fixons les $r-1$ premiers jets à pile. Cet événement a une probabilité $p^{r-1}>0$. Les termes de la somme sont fixés, tandis que $T_r$ vaut $r-1$ plus une attente de même loi que $T_1$. Conditionnellement à cet événement, la valeur absolue du gain a une espérance infinie, par comparaison à $a^{T_r}$ pour une longue attente. Si $b=0$, le gain est positif et contient encore $(\lambda/a)a^{T_1}$ : il n’est pas intégrable non plus.

Pour **$r=1$ seulement**, il faut conserver l’exception $a=\lambda/(\lambda-1)$. Le gain est alors $\lambda-1$. Pour ce choix, $\lambda p-1=(1-ax)/(a-1)$ : si $ax\ne1$, la formule algébrique de rang $1$ redonne la constante après simplification. **Au point $ax=1$, la fraction n’a pas de valeur, mais le gain constant a bien une espérance.**

> [!METHODE]
> Pour prouver la convergence, il suffit ici de montrer que chaque terme est intégrable. Pour prouver la divergence, le raisonnement inverse serait faux : des termes peuvent se compenser. Fixer les premières dates de succès permet de tester isolément le dernier terme qui pourrait diverger.

### Q24
> [!INDICATION]
> Pour la limite en $r$, comparer $u$ à $1$ et conserver le signe du facteur qui multiplie $u^r-1$.

> [!INDICATION]
> Pour la limite en $a$, factoriser $u^r-1$ avant de faire tendre $a$ vers $1$. Ici $r$ reste fixé.

#### Solution

**C.2.d) Limite en $r$.** Prenons $a>1$ tel que $ax<1$. Dans l’identité $u-1=(a-1)/(1-ax)$, le numérateur et le dénominateur sont positifs. Ainsi $u>1$ et $u^r-1$ tend vers $+\infty$. Le facteur restant dans l’espérance est $(\lambda p-1)/(a-1)$. On obtient donc

$$\lim_{r\to\infty}\mathbb E(G_r)=
\begin{cases}
-\infty & \text{si }\lambda p<1,\\
0 & \text{si }\lambda p=1,\\
+\infty & \text{si }\lambda p>1.
\end{cases}$$

Dans le cas central, l’espérance est exactement nulle à chaque rang. Si $ax\ge1$, on n’a pas de suite d’espérances finies à étudier, car dès $r=2$ les gains ne sont pas intégrables.

**Limite en $a$.** Fixons maintenant $r$, $x$ et $\lambda$. Comme $x<1$, les réels $a>1$ suffisamment proches de $1$ vérifient $ax<1$. Alors $u$ tend vers $1$. Pour lever l’indétermination, écrivons

$$\begin{aligned}
\frac{u^r-1}{a-1}
&=\frac{u-1}{a-1}(1+u+\cdots+u^{r-1})\\
&=\frac{1+u+\cdots+u^{r-1}}{1-ax}.
\end{aligned}$$

Il y a $r$ termes au numérateur : la limite du quotient est $r/p$. En multipliant par $\lambda p-1$, on obtient

$$\boxed{\lim_{a\downarrow1}\mathbb E(G_r)=r\left(\lambda-\frac1p\right)}$$

C’est précisément la moyenne calculée directement avec des mises d’un franc.

### Q25
> [!INDICATION]
> Repérer dans la démonstration précédente ce qui imposait une condition de convergence et ce qui n’était qu’un calcul algébrique. Revoir ensuite la comparaison de $u$ à $1$.

#### Solution

**C.3.a)** Supposons $0<a<1$. D’une part, $0<a^{T_j}\le1$ ; d’autre part, le produit $ax$ est strictement inférieur à $1$. On peut donc aussi bien justifier l’existence des moments par bornitude que les calculer par la série de la partie I :

$$\mathbb E(a^{T_j})=\left(\frac{ap}{1-ax}\right)^j.$$

La sommation de C.2.c) n’exigeait pas $a>1$, mais seulement $a\ne1$ et $ax<1$. Elle donne encore $\mathbb E(G_r)=(\lambda p-1)(u^r-1)/(a-1)$. En revanche, le signe de $u-1$ a changé, puisque $a-1<0$ et $1-ax>0$. Ainsi $0<u<1$ et $u^r\to0$. Finalement,

$$\boxed{\lim_{r\to\infty}\mathbb E(G_r)=\frac{\lambda p-1}{1-a}}$$

Ici la limite est finie, quel que soit le signe du gain moyen par franc misé.

### Q26
> [!INDICATION]
> Chercher dans le gain du jet $k$ la partie systématique et celle qui n’est présente que si l’indicatrice du succès vaut $1$.

#### Solution

**C.3.b)** Reprenons $I_k$, l’indicatrice de pile au jet $k$. Elle vaut $1$ avec probabilité $p$ et $0$ avec probabilité $x$. La dépense est toujours $a^{k-1}$, tandis que la recette vaut $\lambda a^{k-1}I_k$. On en déduit

$$\boxed{g_k=a^{k-1}(\lambda I_k-1)}$$

Vérification sur les deux issues : en cas de face, le gain vaut $-a^{k-1}$ ; en cas de pile, il vaut $(\lambda-1)a^{k-1}$.

### Q27
> [!INDICATION]
> Le nombre $m$ de jets est cette fois déterministe. Prendre l’espérance jet par jet, puis additionner les mises avec leurs poids.

#### Solution

**C.3.c)** Comme $\mathbb E(I_k)=p$, le gain moyen du jet $k$ est $(\lambda p-1)a^{k-1}$. Par linéarité dans la somme finie $H_m=g_1+\cdots+g_m$, on obtient

$$\begin{aligned}
\mathbb E(H_m)&=(\lambda p-1)\sum_{k=1}^m a^{k-1}\\
&=(\lambda p-1)\frac{1-a^m}{1-a}.
\end{aligned}$$

La puissance $a^m$ tend vers zéro, donc

$$\boxed{\lim_{m\to\infty}\mathbb E(H_m)=\frac{\lambda p-1}{1-a}}$$

**Pourquoi retrouve-t-on la limite de C.3.a) ?** Posons $M=\max(1,\lambda-1)$. Après le jet $m$, la somme de toutes les valeurs absolues des gains encore possibles est majorée par $Ma^m/(1-a)$. Cette borne tend vers zéro indépendamment des résultats des jets. Après le $r$-ième succès, la même borne s’applique avec $T_r$ à la place de $m$ ; elle est au plus $Ma^r/(1-a)$ puisque $T_r\ge r$. Avec des mises décroissantes, les deux règles de comptage laissent donc de côté un reste de plus en plus petit.

## Bilan

Trois méthodes sont à retenir. **Pour sommer**, travailler sur une somme finie, isoler le terme de bord et justifier sa disparition. **Pour trouver la loi d’un rang**, réserver le dernier jet, dénombrer les succès antérieurs et vérifier qu’aucune règle d’arrêt n’a déjà joué. **Pour calculer un gain**, écrire les encaissements et les mises sur une réalisation avant de prendre une espérance.

Deux seuils répondent à des questions différentes : $\lambda p=1$ concerne l’équilibre moyen d’une mise ; $ax=1$ concerne la convergence du moment exponentiel de l’attente. Les confondre ferait notamment manquer le gain constant au premier succès, qui doit être calculé directement même si les recettes et dépenses séparées ne sont pas intégrables.

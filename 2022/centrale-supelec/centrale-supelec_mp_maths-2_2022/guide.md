# Centrale-Supélec MP — Maths 2 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/50856fbc974ee3493dc2631a63e9f2457ce34fdb#diff-b8b40dab277a5f0bb4f051e05d9a62017b6f52cebd2d23074a89093d1c504c22) |

## Présentation du sujet

Comment dériver $K$ fois une somme de série quand on ne sait rien, au départ, des dérivées intermédiaires ? La dérivée d’ordre $K$ ne distingue pas deux fonctions qui diffèrent d’un polynôme de degré inférieur à $K$. Les valeurs en $K$ points distincts permettent justement de déterminer un tel polynôme. Cette observation relie les quatre parties :

- **I, Q1–Q10.** Après deux cas élémentaires, l’interpolation de Lagrange et le théorème de Rolle fournissent une inégalité pour toutes les dérivées intermédiaires.
- **II, Q11–Q17.** En sommant l’inégalité, on obtient les convergences nécessaires à la dérivation terme à terme. L’application montre pourquoi il peut être plus facile de calculer la dérivée seconde de la somme que la dérivée première.
- **III, Q18–Q29.** Cette partie indépendante relève des probabilités. La variance contrôle la somme à la fin d’un bloc ; il faut encore contrôler le maximum des sommes partielles *à l’intérieur* du bloc.
- **IV, Q30–Q34.** L’interpolation sépare la série aléatoire en deux : un reste traité par convergence normale et un polynôme dont seuls $K$ coefficients aléatoires sont à étudier.

**Organisation des 4 heures.** Une répartition possible est de consacrer 50 minutes à I, 45 à II, 75 à III, 50 à IV et 20 à la relecture. Les Q1–Q7 et Q18–Q22 reposent sur des résultats de cours courts. Le passage le plus délicat est Q23–Q25 : il vaut la peine de poser des notations pour les deux morceaux du bloc. Même si ce passage résiste, son résultat permet d’aborder III.C, puis IV.

On note $\|u\|_I$ la norme uniforme sur le segment $I$, et $\|u\|_\infty$ celle sur $[0,1]$.

## Partie I — Inégalités d’interpolation des dérivées

Une borne sur $u'$ contrôle les **écarts** entre les valeurs de $u$, mais ne contrôle pas la constante que l’on pourrait ajouter à $u$. À l’ordre un, une valeur fixée suffit à lever cette indétermination. À l’ordre $K$, les polynômes remplacent les constantes.

### I.A – Cas particulier $K=1$

### Q1
> [!INDICATION]
> Comparer $f(x)$ à $f(x_1)$ avant de prendre un supremum. Quelle distance sépare au plus ces deux arguments ?

#### Solution

Fixons $x\in[0,1]$. Par le théorème fondamental de l’analyse,
$$f(x)=f(x_1)+\int_{x_1}^x f'(t)\,\mathrm dt.$$
La valeur absolue de l’intégrale est au plus $|x-x_1|\,\|f'\|_\infty$, y compris lorsque $x<x_1$. Comme le segment est de longueur $1$, on dispose d’un majorant indépendant de $x$. Le passage au supremum donne
$$\boxed{\|f\|_\infty\le |f(x_1)|+\|f'\|_\infty}.$$

### Q2
> [!INDICATION]
> Chercher une fonction qui élimine complètement le terme de dérivée sans éliminer le terme de valeur ponctuelle.

#### Solution

Prenons $f(x)=1$ pour tout $x$. La norme de $f$ vaut $1$, sa dérivée est nulle et $f(x_1)=1$. Si (I.2) était vraie, on aurait $1\le C$. **Tout $C<1$ est donc exclu** et le choix fait en Q1 est optimal pour ce coefficient.

### I.B – Cas particulier $K=2$

### Q3
> [!INDICATION]
> Reconnaître dans le quotient de différences une pente de sécante. Quel théorème en fait une valeur de la dérivée ?

> [!INDICATION]
> Comparer ensuite deux valeurs de $f'$, dont l’une est prise au point fourni par ce théorème.

#### Solution

Posons $d=x_2-x_1$ et $s=(f(x_2)-f(x_1))/d$. Le théorème des accroissements finis appliqué à $f$ sur $[x_1,x_2]$ fournit $c\in]x_1,x_2[$ tel que $s=f'(c)$.

La fonction $f'$ est de classe $\mathcal C^1$ sur tout le segment $[0,1]$. Pour tout $x$ de ce segment,
$$|f'(x)-s|\le |x-c|\,\|f''\|_\infty.$$
Or $|x-c|\le1$. On obtient ainsi
$$\boxed{\left|f'(x)-\frac{f(x_2)-f(x_1)}{x_2-x_1}\right|\le\|f''\|_\infty}.$$

> [!PIEGE]
> Le point $c$ appartient à $[x_1,x_2]$, mais pas nécessairement $x$. On ne peut donc pas remplacer systématiquement $|x-c|$ par $x_2-x_1$ dans la majoration.

### Q4
> [!INDICATION]
> Dans la décomposition de $f'(x)$ en sa différence avec la pente et la pente elle-même, majorer les deux termes séparément.

#### Solution

Avec les notations de Q3, $|f'(x)|\le|f'(x)-s|+|s|$. Le premier terme est majoré par $\|f''\|_\infty$. Pour le second, l’inégalité triangulaire au numérateur donne
$$|s|\le\frac{|f(x_1)|+|f(x_2)|}{d}.$$
Ces deux bornes ne dépendent pas de $x$. Ainsi
$$\boxed{\|f'\|_\infty\le\|f''\|_\infty+\frac{|f(x_1)|+|f(x_2)|}{x_2-x_1}}.$$

### Q5
> [!INDICATION]
> Q4 contrôle déjà l’une des deux normes du maximum. Pour obtenir l’autre, revenir au cas d’ordre un.

#### Solution

Notons $M=|f(x_1)|+|f(x_2)|$. Q1 permet de repartir de la valeur de $f$ en $x_1$ :
$$\begin{aligned}
\|f\|_\infty&\le |f(x_1)|+\|f'\|_\infty\\
&\le |f(x_1)|+\|f''\|_\infty+M/d\\
&\le \|f''\|_\infty+(1+1/d)M.
\end{aligned}$$
Par Q4, ce dernier majorant est aussi valable pour $\|f'\|_\infty$. On peut donc prendre le maximum à gauche sans modifier le majorant de droite. **La constante $C=1+1/(x_2-x_1)$ convient.**

### I.C – Cas général par interpolation de Lagrange

### Q6
> [!INDICATION]
> Avant d’envisager un déterminant, comparer les dimensions et examiner les racines d’un polynôme du noyau.

#### Solution

L’application $\Psi$ est linéaire : chaque coordonnée est une évaluation. Si $\Psi(P)=0$, les $K$ points distincts $x_1,\ldots,x_K$ sont racines de $P$. Or un polynôme non nul de degré au plus $K-1$ ne peut avoir autant de racines distinctes. Le noyau est donc réduit à zéro.

La famille $1,X,\ldots,X^{K-1}$ est une base de l’espace de départ, qui a ainsi la même dimension $K$ que $\mathbb R^K$. L’injectivité prouvée suffit : **$\Psi$ est un isomorphisme.**

### Q7
> [!INDICATION]
> Quelles données d’interpolation obtiendrait-on en prenant comme vecteur de valeurs un vecteur de la base canonique de $\mathbb R^K$ ?

#### Solution

Soit $e_j$ le vecteur dont seule la $j$-ième coordonnée vaut $1$, les autres étant nulles. Le polynôme $L_j=\Psi^{-1}(e_j)$ vaut $1$ au nœud $x_j$ et $0$ à tous les autres. On peut aussi le lire sur la formule
$$L_j(X)=\prod_{\substack{1\le i\le K\\ i\ne j}}\frac{X-x_i}{x_j-x_i},$$
avec produit vide égal à $1$ pour $K=1$.

Posons $P=\sum_{j=1}^K f(x_j)L_j$. À l’évaluation en $x_\ell$, seul le terme d’indice $\ell$ subsiste. On a donc **$P(x_\ell)=f(x_\ell)$ aux $K$ nœuds**. Les $L_j$ dépendent des nœuds, pas de $f$ : la même famille servira pour toutes les fonctions d’une série.

### Q8
> [!INDICATION]
> Partir des zéros connus du reste $h=f-P$.

> [!INDICATION]
> Ordonner les zéros de la dérivée courante. Sur quels intervalles appliquer Rolle pour que les nouveaux zéros soient distincts ?

#### Solution

Posons $h=f-P$. À l’ordre $0$, Q7 fournit les $K$ zéros $x_1<\cdots<x_K$ de $h$. Supposons qu’à l’ordre $k<K-1$ on ait trouvé $K-k$ zéros $z_1<\cdots<z_{K-k}$ de $h^{(k)}$. Cette fonction est continue sur chaque $[z_i,z_{i+1}]$ et dérivable à l’intérieur. Par Rolle, il existe un zéro de $h^{(k+1)}$ dans chaque intervalle **ouvert** $]z_i,z_{i+1}[$. Ces intervalles étant disjoints, les $K-k-1$ zéros obtenus sont distincts.

La récurrence établit la propriété jusqu’à $k=K-1$, ordre auquel **il reste encore au moins un zéro**.

### Q9
> [!INDICATION]
> Quel point permet d’appliquer le raisonnement de Q1 à $h^{(k)}$ sans payer de terme de valeur ponctuelle ?

#### Solution

Pour $k<K$, Q8 autorise à choisir $z_k$ tel que $h^{(k)}(z_k)=0$. Pour chaque $x\in[0,1]$,
$$h^{(k)}(x)=\int_{z_k}^x h^{(k+1)}(t)\,\mathrm dt.$$
La longueur d’intégration est au plus $1$. On obtient, en valeur absolue puis au supremum,
$$\boxed{\|f^{(k)}-P^{(k)}\|_\infty\le\|f^{(k+1)}-P^{(k+1)}\|_\infty}.$$
Les points $z_k$ n’ont pas à être les mêmes d’un ordre à l’autre.

### Q10
> [!INDICATION]
> Décomposer chaque dérivée de $f$ en une dérivée du reste et une dérivée de l’interpolant.

> [!INDICATION]
> Jusqu’à quel ordre peut-on remonter avec Q9 ? Pour l’autre terme, utiliser la base fixe construite en Q7.

#### Solution

En itérant Q9 de l’ordre $k$ à l’ordre $K$, on majore $\|h^{(k)}\|_\infty$ par $\|h^{(K)}\|_\infty$. Mais $P$ est de degré strictement inférieur à $K$, si bien que $h^{(K)}=f^{(K)}$. Le coefficient obtenu devant la norme de la dérivée d’ordre $K$ est donc exactement $1$.

Pour la partie polynomiale, posons
$$C=\max_{\substack{1\le j\le K\\0\le k<K}}\|L_j^{(k)}\|_\infty.$$
Il s’agit d’un maximum fini de normes de fonctions continues sur un compact. Il est positif puisque $L_1(x_1)=1$. La formule de Q7 donne
$$\|P^{(k)}\|_\infty\le C\sum_{j=1}^K|f(x_j)|.$$
En additionnant les majorations du reste et de l’interpolant, puis en prenant le maximum sur $k$, on obtient (I.1) :
$$\boxed{\max_{0\le k<K}\|f^{(k)}\|_\infty
\le\|f^{(K)}\|_\infty+C\sum_{j=1}^K|f(x_j)|}.$$

> [!METHODE]
> Pour comprendre le nombre de nœuds, tester l’inégalité sur les polynômes de degré inférieur à $K$. Avec seulement $r<K$ nœuds, le produit des $r$ facteurs $X-x_j$ serait non nul, mais sa dérivée d’ordre $K$ et toutes ses valeurs imposées seraient nulles. Aucune constante ne compenserait cette perte d’information.

## Partie II — Dérivation $\mathcal C^K$ pour les séries de fonctions

**Rappel de cours.** La convergence normale de $\sum u_n$ sur $I$ signifie que la série numérique $\sum\|u_n\|_I$ converge. Elle entraîne la convergence uniforme. Pour dériver une somme, l’enjeu n’est donc pas seulement de majorer chaque fonction : les majorants doivent être sommables.

### II.A – Énoncé général

### Q11
> [!INDICATION]
> Appliquer l’estimation de la partie I à un terme de la série. Vérifier que sa constante ne change pas avec $n$.

#### Solution

Les nœuds sont fixés une fois pour toutes. La constante $C$ de Q10 est donc commune à tous les $f_n$. Pour chaque $k<K$,
$$\|f_n^{(k)}\|_\infty\le \|f_n^{(K)}\|_\infty+C\sum_{\ell=1}^K |f_n(x_\ell)|.$$
Le premier terme du membre de droite est sommable en $n$ par (H1). Pour chaque $\ell$, la suite des valeurs absolues est sommable par (H2) ; additionner ces $K$ séries conserve la finitude de la somme. Par comparaison,
$$\boxed{\sum_{n\ge0}\|f_n^{(k)}\|_\infty<\infty\qquad(0\le k<K)}.$$
L’ordre $k=0$ est inclus : la série des fonctions elles-mêmes converge normalement.

### Q12
> [!INDICATION]
> Transporter à la fois les fonctions et les nœuds sur $[0,1]$.

> [!INDICATION]
> Pour comparer les normes, distinguer le facteur produit par la dérivation et l’effet de la bijection sur le supremum.

#### Solution

Écrivons $d=b-a>0$. La fonction $\sigma(t)=a+dt$ envoie bijectivement $[0,1]$ sur $[a,b]$. Pour $g_n=f_n\circ\sigma$, la règle de dérivation en chaîne donne par récurrence
$$g_n^{(k)}(t)=d^k f_n^{(k)}(\sigma(t)).$$
Comme $\sigma(t)$ parcourt tout $[a,b]$, on a $\|g_n^{(k)}\|_\infty=d^k\|f_n^{(k)}\|_{[a,b]}$. En particulier, (H1) est conservée à l’ordre $K$. Les nœuds transportés sont les $t_\ell=(x_\ell-a)/d$ : ils sont distincts et les valeurs $g_n(t_\ell)$ sont exactement les $f_n(x_\ell)$. L’hypothèse (H2) est donc également conservée.

Q11 appliquée aux $g_n$ donne une série de normes convergente pour chaque ordre inférieur. Il suffit de diviser par le facteur constant $d^k$ : **$\sum_n f_n^{(k)}$ converge normalement sur $[a,b]$ pour tout $0\le k<K$.**

### Q13
> [!INDICATION]
> Pour deux ordres consécutifs, écrire le théorème fondamental de l’analyse sur les sommes partielles. Quel passage à la limite est justifié par la convergence uniforme ?

#### Solution

Par (H1) et Q12, toutes les séries, de l’ordre $0$ à l’ordre $K$, convergent uniformément. Les $F_k$ sont donc continues, comme limites uniformes de fonctions continues.

Fixons $k<K$. Pour chaque $n$, la différence $f_n^{(k)}(x)-f_n^{(k)}(a)$ est l’intégrale de $f_n^{(k+1)}$ de $a$ à $x$. Sommons d’abord cette identité jusqu’au rang $N$. La convergence uniforme de la série à l’ordre $k+1$ permet de passer à la limite sous l’intégrale ; celle à l’ordre $k$ identifie le membre de gauche. Il vient
$$F_k(x)-F_k(a)=\int_a^x F_{k+1}(t)\,\mathrm dt.$$
La continuité de $F_{k+1}$ donne alors $F_k'=F_{k+1}$. En appliquant cette conclusion successivement à $F_0,F_1,\ldots,F_{K-1}$, on obtient **$F_0\in\mathcal C^K([a,b])$** et
$$\boxed{F_0^{(k)}=F_k\qquad(1\le k\le K)}.$$

> [!METHODE]
> Pour justifier une dérivation terme à terme, on peut passer à la limite dans une **intégrale** puis dériver l’identité obtenue. La convergence uniforme des seules fonctions, sans contrôle des dérivées, ne justifierait pas de dériver leur limite.

### II.B – Application sur un exemple

### Q14
> [!INDICATION]
> Il n’est pas nécessaire de connaître une primitive usuelle de la dérivée seconde donnée.

> [!INDICATION]
> Une fois une primitive seconde construite, déterminer quelle fonction on peut lui ajouter sans changer sa dérivée seconde.

#### Solution

La fonction $r_n(t)=(-1)^n2^{-nt^2}$ est continue sur $]0,+\infty[$. Prenons comme primitive seconde
$$u_n(x)=\int_1^x (x-t)r_n(t)\,\mathrm dt.$$
En écrivant l’intégrale comme $x\int_1^x r_n(t)\,\mathrm dt-\int_1^x t r_n(t)\,\mathrm dt$, on vérifie que $u_n'(x)=\int_1^x r_n(t)\,\mathrm dt$, puis que $u_n''=r_n$. On a déjà $u_n(1)=0$.

Toute autre primitive seconde diffère de $u_n$ par une fonction affine, puisque leur différence a une dérivée seconde nulle sur un intervalle. Pour conserver la valeur nulle en $1$, la correction doit être de la forme $\lambda(x-1)$. La valeur en $2$ impose alors $\lambda=-u_n(2)$. Il existe donc exactement une solution :
$$\boxed{f_n(x)=u_n(x)-(x-1)u_n(2)}.$$

### Q15
> [!INDICATION]
> Le segment sur lequel on demande la convergence contient-il nécessairement les deux nœuds de Q14 ?

> [!INDICATION]
> Travailler sur un segment plus grand, mais dont la borne gauche reste strictement positive.

#### Solution

Partons d’un segment arbitraire $[u,v]\subset]0,+\infty[$. Posons $\alpha=\min(u,1)$ et $\beta=\max(v,2)$. Le segment $J=[\alpha,\beta]$ contient les deux zéros imposés et le segment d’étude. Pour tout $n\ge1$,
$$\sup_{x\in J}|f_n''(x)|=(2^{-\alpha^2})^n.$$
Puisque $\alpha>0$, la raison $2^{-\alpha^2}$ est strictement inférieure à $1$. C’est (H1) sur $J$. Quant à (H2), les deux séries numériques aux nœuds $1$ et $2$ ont tous leurs termes nuls.

Par Q12, les séries des $f_n$ et des $f_n'$ convergent normalement sur $J$, donc sur $[u,v]$. Par Q13, la somme y est deux fois continûment dérivable, sa dérivée seconde étant la somme des $f_n''$. Tout point de l’intervalle ouvert appartient à l’intérieur d’un tel segment. **$F$ est donc de classe $\mathcal C^2$ sur $]0,+\infty[$ et $\sum f_n$ converge normalement sur chacun de ses segments.**

> [!PIEGE]
> La borne gauche strictement positive est essentielle à cette majoration géométrique : sur tout $]0,+\infty[$, le supremum de $2^{-nx^2}$ vaut $1$ pour chaque $n$. L’énoncé demande une convergence normale sur tout segment, pas sur l’intervalle ouvert entier.

### Q16
> [!INDICATION]
> À $x$ fixé, identifier la raison de la série des dérivées secondes et vérifier à quel indice elle commence.

#### Solution

La dérivation terme à terme vient d’être justifiée. Fixons $x>0$ et posons $r=2^{-x^2}$. Comme $0<r<1$,
$$F''(x)=\sum_{n=1}^{\infty}(-r)^n.$$
La raison est $-r$ et le premier terme est $-r$, non $1$. La somme vaut donc $-r/(1+r)$. En multipliant numérateur et dénominateur par $2^{x^2}$, il reste
$$\boxed{F''(x)=-\frac{1}{1+2^{x^2}}}.$$

### Q17
> [!INDICATION]
> Utiliser les valeurs de $F$ aux extrémités pour obtenir une information ponctuelle sur $F'$, avant de majorer les variations de $F'$ puis de $F$.

#### Solution

Les fonctions sommées sont toutes nulles en $1$ et $2$. Il en est donc de même de $F$. Par Rolle, il existe $c\in]1,2[$ tel que $F'(c)=0$. Par Q16, la plus grande valeur de $|F''|$ sur $[1,2]$ est atteinte en $1$ et vaut $1/3$.

Pour $x\in[1,2]$, les accroissements finis entre $c$ et $x$ donnent $|F'(x)|\le |x-c|/3$. En particulier, $\|F'\|_{[1,2]}\le1/3$. On repart ensuite de la valeur nulle de $F$ en $1$ :
$$|F(x)|\le (x-1)\|F'\|_{[1,2]}.$$
Comme $x-1\le1$, on a bien **$|F(x)|\le1/3$ sur $[1,2]$**. C’est le même mécanisme qu’en Q8–Q9, sur un autre segment de longueur $1$.

## Partie III — Convergence d’une série aléatoire de Rademacher

Les $X_n$ sont des signes indépendants et équiprobables. Dans toute la partie, pour un bloc d’indice $j$ fixé, on utilisera les abréviations $p=\phi(j)$, $q=\phi(j+1)$ et $t=2^{-j}$. L’événement $A_j$ teste la valeur **terminale** $|S_q-S_p|$ ; l’événement $B_j$ teste le **maximum** de $|S_n-S_p|$ pour $p<n\le q$.

### III.A – Construction de la suite $(\phi(j))_{j\in\mathbb N}$ et majoration de $\mathbb P(A_j)$

### Q18
> [!INDICATION]
> Interpréter la somme à majorer comme le reste d’une série convergente. Construire les indices successivement pour imposer aussi leur stricte croissance.

#### Solution

Posons $R_N=\sum_{n>N}a_n^2$. La convergence de $\sum_n a_n^2$ entraîne $R_N\to0$. Il existe donc un entier $\phi(0)$ tel que $R_{\phi(0)}\le1$. Si $\phi(j)$ est construit, tous les entiers $N$ assez grands vérifient $R_N\le8^{-(j+1)}$. Parmi eux, choisissons-en un strictement supérieur à $\phi(j)$ et nommons-le $\phi(j+1)$.

La construction par récurrence fournit bien **$R_{\phi(j)}\le8^{-j}$ à tous les rangs**, avec des indices strictement croissants. Aucune formule explicite pour $\phi$ n’est nécessaire.

### Q19
> [!INDICATION]
> Dans la différence de deux sommes partielles, quels indices restent ? Distinguer le calcul qui demande l’indépendance de celui qui n’en a pas besoin.

#### Solution

La différence s’écrit
$$S_q-S_p=\sum_{n=p+1}^q a_n X_n.$$
Par symétrie, $\mathbb E(X_n)=0$, et $X_n^2=1$ presque sûrement, donc $\operatorname{Var}(X_n)=1$. La linéarité de l’espérance donne **$\mathbb E(S_q-S_p)=0$**.

Les variables $a_nX_n$ sont indépendantes, donc leurs covariances deux à deux sont nulles. Or $\operatorname{Var}(a_nX_n)=a_n^2$. L’additivité des variances donne
$$\boxed{\operatorname{Var}(S_q-S_p)=\sum_{n=p+1}^q a_n^2}.$$

### Q20
> [!INDICATION]
> Utiliser une inégalité qui majore la probabilité d’un écart à l’espérance à l’aide de la variance. Attention à la puissance du seuil.

#### Solution

Le bloc étant centré, l’événement $A_j$ est un écart à la moyenne de taille strictement supérieure à $t$. L’inégalité de Bienaymé–Tchebychev donne
$$\mathbb P(A_j)\le \frac{\operatorname{Var}(S_q-S_p)}{t^2}.$$
La somme des carrés sur le bloc est au plus le reste complet au-delà de $p$, lui-même au plus $8^{-j}$ par Q18. Le facteur $t^{-2}$ vaut $4^j$. Le produit de ces deux bornes donne
$$\boxed{\mathbb P(A_j)\le 2^{-j}}.$$

### III.B – Inégalité maximale de Lévy $\mathbb P(B_j)\le 2\mathbb P(A_j)$

### Q21
> [!INDICATION]
> Si plusieurs sommes partielles franchissent le seuil, quel indice de franchissement est défini de façon unique ?

#### Solution

Sur $B_j$, au moins un indice $n$ du bloc vérifie $|S_n-S_p|>t$. Prenons le premier de ces indices, noté $m$. Au rang $m$ le seuil est dépassé, tandis que tous les rangs antérieurs du bloc sont restés à distance au plus $t$ de $S_p$ : c’est la définition de $B_{j,m}$. Réciproquement, si $B_{j,m}$ se réalise, le maximum dépasse le seuil.

Enfin, si $m<m'$, l’événement $B_{j,m'}$ exige que le seuil ne soit pas dépassé au rang $m$, contrairement à $B_{j,m}$. D’où la **partition**
$$\boxed{B_j=\bigsqcup_{m=p+1}^q B_{j,m}}.$$

### Q22
> [!INDICATION]
> Que peut-on dire du maximum si la dernière valeur du bloc dépasse le seuil ?

#### Solution

Si $|S_q-S_p|>t$, l’indice $q$ suffit à constater que le maximum dépasse $t$. D’où $A_j\subset B_j$. On peut alors intersecter la partition de Q21 avec $A_j$ : les événements obtenus sont encore disjoints et leur réunion est $A_j$. L’additivité donne
$$\boxed{\mathbb P(A_j)=\sum_{m=p+1}^q \mathbb P(A_j\cap B_{j,m})}.$$

> [!PIEGE]
> L’inclusion inverse n’est pas acquise : après un premier dépassement, la somme peut revenir sous le seuil à la fin du bloc. C’est précisément la difficulté de l’inégalité maximale.

### Q23
> [!INDICATION]
> Raisonner sur les configurations de signes du bloc plutôt que sur les issues de l’espace probabilisé tout entier.

> [!INDICATION]
> Séparer la configuration avant et après $m$. Quelle transformation conserve l’information de premier franchissement mais change en son opposé la contribution postérieure à $m$ ?

#### Solution

Introduisons la somme jusqu’au rang $m$, mesurée depuis le début du bloc, et la somme restante :
$$U_m=S_m-S_p,$$
$$V_m=S_q-S_m.$$
L’événement considéré est
$$D_m(\alpha)=B_{j,m}\cap\{|U_m+\alpha V_m|>t\}.$$

**Valeurs entières.** Les différences de sommes partielles intervenant dans $D_m(\alpha)$ ne font intervenir que les variables $X_{p+1},\ldots,X_q$. Il y a $2^{q-p}$ configurations de ces signes ; chacune a probabilité $2^{-(q-p)}$ par indépendance et équiprobabilité. La quantité $2^{q-p}\mathbb P(D_m(\alpha))$ est donc le nombre de configurations satisfaisant le test, éventuellement zéro.

**Parité.** À une configuration, associons celle qui a les mêmes signes jusqu’à $m$ inclus et tous les signes opposés de $m+1$ à $q$. Cette opération est sa propre inverse. Elle ne change ni $U_m$ ni la réalisation de $B_{j,m}$, puisque le premier franchissement jusqu’au rang $m$ se lit sur le préfixe conservé. En revanche, elle change $V_m$ en $-V_m$. C’est donc une bijection entre les configurations comptées pour $\alpha$ et celles comptées pour $-\alpha$. **Les deux nombres sont égaux : la fonction est paire.**

> [!METHODE]
> La symétrie utile ne consiste pas à changer tous les signes. En ne changeant que ceux qui viennent **après** le franchissement, on conserve l’événement avec lequel on prend l’intersection. La bijection porte sur des vecteurs de signes équiprobables ; elle n’exige aucune transformation de l’espace $\Omega$.

### Q24
> [!INDICATION]
> Fixer une issue qui réalise $B_j$ et prendre pour $m$ le premier franchissement.

> [!INDICATION]
> Comparer $U_m$ à la demi-somme des deux valeurs terminales obtenues en conservant ou en inversant les signes restants.

#### Solution

Fixons une issue qui réalise $B_j$ et prenons pour $m$ le premier indice de franchissement. L’événement $B_{j,m}$ est alors réalisé et $|U_m|>t$. Or
$$2U_m=(U_m+V_m)+(U_m-V_m).$$
Si les deux termes de droite étaient chacun de valeur absolue au plus $t$, l’inégalité triangulaire donnerait $2|U_m|\le2t$, contradiction. Pour au moins l’une des deux valeurs $\alpha=1$ ou $\alpha=-1$, on a donc $|U_m+\alpha V_m|>t$.

Ainsi **l’issue appartient à un $D_m(\alpha)$**. Le choix du signe peut dépendre de l’issue ; on a un recouvrement par des événements, pas le choix d’un signe valable pour tout le bloc dans toutes les réalisations.

### Q25
> [!INDICATION]
> Passer du recouvrement de Q24 à une somme de probabilités. Utiliser ensuite la parité avant de sommer sur les premiers indices de franchissement.

#### Solution

Par sous-additivité,
$$\mathbb P(B_j)\le \sum_{m=p+1}^q\big(\mathbb P(D_m(1))+\mathbb P(D_m(-1))\big).$$
Par Q23, les deux termes entre parenthèses sont égaux. Pour le signe $+1$, on a $U_m+V_m=S_q-S_p$, donc $D_m(1)=B_{j,m}\cap A_j$. Il reste, à un facteur $2$ près, exactement la somme de Q22. Ainsi
$$\boxed{\mathbb P(B_j)\le 2\mathbb P(A_j)}.$$

Le facteur $2$ vient des deux signes ; il n’y a pas de facteur proportionnel à la longueur du bloc, car la somme sur $m$ utilise une partition par **premier** franchissement.

### III.C – Convergence de la série aléatoire $\sum X_na_n$

### Q26
> [!INDICATION]
> Pour que des mauvais blocs se produisent à des indices arbitrairement grands, il faut en particulier qu’il s’en produise au moins un après chaque rang fixé.

#### Solution

Pour chaque entier $J$, on a $B\subset\bigcup_{j\ge J}B_j$. L’inégalité maximale et Q20 donnent $\mathbb P(B_j)\le 2^{1-j}$. Par sous-additivité,
$$\mathbb P(B)\le\sum_{j\ge J}2^{1-j}.$$
La série de droite est un reste géométrique qui tend vers zéro lorsque $J\to\infty$. Puisque la probabilité de gauche ne dépend pas de $J$, **$\mathbb P(B)=0$.** Cette étape ne demande aucune indépendance entre les événements $B_j$.

### Q27
> [!INDICATION]
> Prendre le complémentaire de la définition de $B$, en niant successivement les quantificateurs et le dépassement strict.

#### Solution

Les lois de De Morgan donnent
$$B^c=\bigcup_{J\ge0}\bigcap_{j\ge J} B_j^c.$$
Ne pas réaliser $B_j$ signifie qu’à **tous** les rangs $\phi(j)<n\le\phi(j+1)$ on a $|S_n-S_{\phi(j)}|\le 2^{-j}$. Ainsi, sur $B^c$, il existe un rang $J$ après lequel toutes ces inégalités sont satisfaites ; réciproquement, cette propriété entraîne $B^c$. L’événement de l’énoncé a donc **probabilité $1$** par Q26. Le rang $J$ peut dépendre de l’issue.

### Q28
> [!INDICATION]
> Ne retenir d’abord que le dernier indice de chaque bloc. Chercher plus que la simple tendance vers zéro des accroissements.

#### Solution

Fixons une issue de $B^c$ et le rang $J$ correspondant. Pour $j\ge J$, Q27 au dernier indice du bloc donne
$$|S_{\phi(j+1)}-S_{\phi(j)}|\le2^{-j}.$$
La somme des valeurs absolues de ces accroissements est finie, car $\sum_j2^{-j}$ converge ; les quelques termes avant $J$ n’y changent rien. La série des accroissements converge donc. Or ses sommes partielles télescopent :
$$S_{\phi(r)}=S_{\phi(0)}+\sum_{j=0}^{r-1}\big(S_{\phi(j+1)}-S_{\phi(j)}\big).$$
Il s’ensuit que **$(S_{\phi(r)})$ converge** sur cet événement de probabilité $1$.

### Q29
> [!INDICATION]
> Pour un rang quelconque, comparer la somme partielle à celle du début de son bloc, puis à la limite trouvée en Q28.

#### Solution

Toujours sur $B^c$, notons $L$ la limite des $S_{\phi(j)}$. La suite d’indices $\phi$ est strictement croissante et non bornée. Pour chaque $n>\phi(0)$, il existe un unique $j$ tel que $\phi(j)<n\le\phi(j+1)$, et $j$ tend vers l’infini quand $n$ tend vers l’infini. Pour $j\ge J$, on a
$$\begin{aligned}
|S_n-L|&\le |S_n-S_{\phi(j)}|+|S_{\phi(j)}-L|\\
&\le 2^{-j}+|S_{\phi(j)}-L|.
\end{aligned}$$
Le premier terme tend vers zéro par le choix des seuils, le second par Q28. Toutes les sommes partielles convergent donc vers $L$ sur $B^c$. **La série $\sum_n X_na_n$ converge presque sûrement.**

> [!PIEGE]
> La convergence de la sous-suite des extrémités ne suffirait pas à elle seule : des sommes partielles pourraient faire de grandes excursions entre deux extrémités successives. C’est le contrôle de **tous** les indices en Q27 qui les exclut.

## Partie IV — Dérivation $\mathcal C^K$ pour des séries aléatoires de fonctions

On garde la convergence normale de la série des dérivées d’ordre $K$. En revanche, aux nœuds, seuls les carrés des valeurs sont désormais sommables. Pour utiliser cette information, il faut garder les signes dans les séries numériques au lieu de prendre aussitôt des valeurs absolues.

### Q30
> [!INDICATION]
> Pour une suite qui tend vers zéro, comparer ses valeurs absolues et leurs carrés à partir d’un certain rang. Tester le sens inverse sur une série de Riemann.

#### Solution

Fixons $\ell$ et écrivons $u_n=f_n(x_\ell)$. Sous (H2), la série $\sum_n|u_n|$ converge. Ainsi $u_n\to0$ et, à partir d’un certain rang, $|u_n|\le1$. Dès lors $u_n^2\le|u_n|$ et $\sum_n u_n^2$ converge par comparaison. L’argument vaut à chaque nœud : **(H2) entraîne (H2’).**

Pour voir que (H2’) est strictement plus faible, prenons les fonctions constantes $f_n(x)=1/(n+1)$. Les carrés sont sommables en tout point mais les valeurs absolues ne le sont pas. L’exemple satisfait même (H1), puisque $K\ge1$ et que les dérivées sont nulles.

### Q31
> [!INDICATION]
> Fixer d’abord un seul nœud pour utiliser la partie III ; traiter ensuite le mot « tout » dans l’événement demandé.

#### Solution

Au nœud $x_\ell$, la suite déterministe $a_n=f_n(x_\ell)$ vérifie l’hypothèse de Q29, exactement par (H2’). L’événement $E_\ell$ de convergence de $\sum_n X_nf_n(x_\ell)$ a donc probabilité $1$. L’événement recherché est $E=\bigcap_{\ell=1}^K E_\ell$. Son complémentaire est une réunion finie d’événements de probabilité nulle, donc
$$\boxed{\mathbb P(E)=1}.$$
Les séries aux différents nœuds utilisent les mêmes signes ; aucune indépendance entre les $E_\ell$ n’est supposée ni nécessaire.

### Q32
> [!INDICATION]
> Comparer le reste $f_n-P_n$ à la fonction $h$ de Q8–Q10. Que reste-t-il des termes ponctuels dans l’inégalité d’interpolation ?

> [!INDICATION]
> Une fois l’issue fixée, les signes sont des constantes vis-à-vis de la variable de dérivation $x$.

#### Solution

Notons $R_n=f_n-P_n$. Par définition de l’interpolant, $R_n(x_\ell)=0$ pour tout $\ell$. De plus, $P_n^{(K)}=0$. Appliquons (I.1) à $R_n$ : la somme des valeurs ponctuelles disparaît. Avec l’égalité à l’ordre $K$, on obtient
$$\|R_n^{(k)}\|_\infty\le\|f_n^{(K)}\|_\infty\qquad(0\le k\le K).$$

Soit $\Omega_0$ l’événement sur lequel $|X_n|=1$ pour tout $n$. Il est de probabilité $1$, car il s’agit d’une intersection dénombrable d’événements de probabilité $1$. Fixons $\omega\in\Omega_0$. Multiplier $R_n^{(k)}$ par $X_n(\omega)$ ne change pas sa norme. Or, par (H1), le majorant précédent est sommable en $n$. On a donc **convergence normale, et a fortiori uniforme**, de toutes les séries de dérivées du reste signé, y compris à l’ordre $0$.

Les fonctions $x\mapsto X_n(\omega)R_n(x)$ sont de classe $\mathcal C^K$. Le raisonnement d’intégration de Q13 s’applique : la somme est de classe $\mathcal C^K$ et
$$\boxed{\left(\sum_{n\ge0}X_n(\omega)R_n\right)^{(k)}
=\sum_{n\ge0}X_n(\omega)R_n^{(k)}\qquad(0\le k\le K)}.$$
Toutes les conclusions de Q32 ont donc lieu sur le même événement de probabilité $1$. La convergence aléatoire de Q31 n’a pas encore été utilisée : elle servira pour la partie polynomiale.

### Q33
> [!INDICATION]
> Exprimer tous les $P_n$ dans une même base de Lagrange et y écrire la somme partielle de la série signée.

> [!INDICATION]
> Quelles sont les coordonnées dont Q31 assure la convergence ? Pour en déduire une convergence uniforme après dérivation, exploiter le fait que la base est finie et fixe.

#### Solution

Fixons $\omega\in E\cap\Omega_0$, événement de probabilité $1$. Pour chaque $\ell$, la suite
$$c_{\ell,N}=\sum_{n=0}^N X_n(\omega)f_n(x_\ell)$$
converge vers un réel $c_\ell$. En échangeant les deux sommes **finies** dans la formule d’interpolation, on trouve
$$H_N:=\sum_{n=0}^N X_n(\omega)P_n=\sum_{\ell=1}^K c_{\ell,N}L_\ell.$$
Le candidat limite est donc le polynôme $H=\sum_{\ell=1}^K c_\ell L_\ell$. En dérivant les polynômes et en prenant les normes, on obtient
$$\|H_N^{(k)}-H^{(k)}\|_\infty
\le\sum_{\ell=1}^K |c_{\ell,N}-c_\ell|\,\|L_\ell^{(k)}\|_\infty.$$
Chaque facteur $\|L_\ell^{(k)}\|_\infty$ est une constante finie. La somme de droite a seulement $K$ termes, chacun de limite nulle. Ainsi $H_N^{(k)}$ converge uniformément vers $H^{(k)}$ pour chaque $0\le k\le K$ ; à l’ordre $K$, ces polynômes dérivés sont même tous nuls.

Par Q32, la série signée des $R_n$ a une somme $G$ de classe $\mathcal C^K$ dont les dérivées sont les sommes uniformes correspondantes. En ajoutant les deux parties, on obtient $G+H$ comme somme de la série signée des $f_n$. Cette fonction est de classe $\mathcal C^K$, et pour tout $0\le k\le K$ la série dérivée converge uniformément, avec
$$\boxed{(G+H)^{(k)}=\sum_{n\ge0}X_n(\omega)f_n^{(k)}}.$$
C’est l’ensemble des propriétés demandées, **avec probabilité $1$**.

> [!PIEGE]
> Q31 ne donne pas la convergence absolue des coordonnées. On ne doit pas sommer les normes des termes polynomiaux. C’est la **différence entre une coordonnée partielle et sa limite** qui est petite ; elle suffit pour majorer l’erreur uniforme des sommes partielles.

### Q34
> [!INDICATION]
> Écrire les fonctions comme des composées avec $x\mapsto x/n$. Repérer la puissance de $n^{-1}$ gagnée à chaque dérivation.

> [!INDICATION]
> Pour les valeurs aux nœuds, comparer le logarithme à son argument moins $1$, puis le sinus à son argument.

#### Solution

Posons $h(t)=\ln(1+\sin t)$. Sur $[0,1]$, le logarithme porte sur un réel au moins égal à $1$ ; la fonction $h$ y est de classe $\mathcal C^\infty$. Pour $n\ge1$, le changement d’échelle dans $f_n(x)=h(x/n)$ donne
$$f_n^{(k)}(x)=n^{-k}h^{(k)}(x/n).$$
Choisissons **$K=2$**. La dérivée $h''$ est bornée sur le compact $[0,1]$ ; explicitement, en dérivant $h'(t)=\cos t/(1+\sin t)$, on trouve $h''(t)=-1/(1+\sin t)$. Par conséquent $\|f_n''\|_\infty\le1/n^2$. Cela donne (H1).

D’autre part, pour $0\le x\le1$, les inégalités $\ln(1+y)\le y$ pour $y\ge0$ et $\sin t\le t$ pour $t\ge0$ donnent
$$0\le f_n(x)\le x/n.$$
Ainsi $f_n(x)^2\le 1/n^2$ : (H2’) est vérifiée pour n’importe quels deux nœuds distincts, par exemple $0$ et $1$. Comme $f_0=0$, Q33 s’applique sans restriction supplémentaire. **La somme est presque sûrement de classe $\mathcal C^2$ et les séries dérivées jusqu’à cet ordre convergent uniformément presque sûrement.**

> [!METHODE]
> Ici, prendre un ordre plus élevé facilite la vérification de (H1). À l’ordre $1$, $f_n'(0)=1/n$ empêche la convergence normale exigée par cette hypothèse. À tout ordre fixé $K\ge2$, la borne $\|h^{(K)}\|_\infty/n^K$ est sommable. L’échec du critère à l’ordre $1$ n’est pas un échec de la dérivabilité : celle-ci découle déjà du résultat à l’ordre $2$.

## Bilan

- **Interpolation.** Pour majorer une fonction par une dérivée élevée, identifier d’abord ce que la dérivation annule. Soustraire l’interpolant produit assez de zéros pour appliquer Rolle à plusieurs reprises.
- **Séries de fonctions.** L’inégalité devient utile pour une série parce que sa constante est commune à tous les termes. La convergence normale fournit ensuite la convergence uniforme nécessaire au passage à la limite sous l’intégrale.
- **Probabilités.** Une variance de bloc contrôle son extrémité, pas son maximum. Décomposer selon le premier franchissement et retourner les signes suivants relie ces deux contrôles. La sommabilité des probabilités des mauvais blocs permet alors de conclure sur les trajectoires.
- **Synthèse.** Dans Q33, deux modes de convergence interviennent : la convergence normale pour le reste et la convergence de $K$ séries numériques pour l’interpolant. La seconde suffit parce qu’elle porte sur les coordonnées d’un polynôme dans une base fixe.

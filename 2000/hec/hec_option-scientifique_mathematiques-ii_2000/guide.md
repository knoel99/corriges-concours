# HEC Option scientifique — Mathématiques II 2000 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Le tri étudié prend pour **pivot le premier élément** du tableau courant. Il le compare à tous les autres, puis recommence à gauche et à droite de sa nouvelle position. Le premier passage coûte donc toujours le même nombre de comparaisons pour une taille donnée. Ce qui varie d’un tableau à l’autre, c’est la taille des deux portions obtenues et l’ordre des éléments dans chacune.

- **Partie I, Q1 à Q10.** On résout une récurrence qui fait intervenir tous les termes antérieurs. Les outils sont la soustraction de deux relations consécutives, le télescopage et la comparaison série-intégrale.
- **Partie II, Q11 à Q21.** Le rang du pivot joue le rôle d’une variable de conditionnement. Pour la **moyenne**, on additionne des espérances pondérées. Pour le **minimum**, on étudie les valeurs de probabilité strictement positive et on utilise la convexité.
- **Partie III, Q22 à Q32.** On suit la procédure en Pascal, puis on justifie le modèle de la partie II par un dénombrement. Le point délicat est de prouver l’indépendance des deux ordres obtenus, et pas seulement l’uniformité de chacun.

**Organisation possible des 4 heures, sans calculatrice :** 50 minutes pour la partie I, 1 h 25 pour la partie II, 1 h 25 pour la partie III et 20 minutes de relecture. Les petites lois de II.B et la trace de III.B sont abordables indépendamment de la minoration par convexité. Pour la relecture, deux contrôles sont particulièrement utiles : retrouver les petites espérances par la formule générale et recompter les appels sur des singletons dans la trace.

## Partie I — Étude d’une suite réelle

La difficulté n’est pas de calculer beaucoup de termes : il faut éliminer la somme qui grandit avec $n$. Une fois obtenue une différence de la forme $v_n-v_{n-1}$, on pourra revenir directement à $v_n$ par sommation.

### Q1
> [!INDICATION]
> Écrire les termes présents dans la somme pour les deux premières valeurs autorisées de $n$. À la seconde étape, utiliser le terme que l’on vient de calculer.

#### Solution

**1) a)** La relation de départ est
$$u_n=n-1+\frac2n\sum_{i=1}^{n-1}u_i\qquad(n\ge 2).$$
Au rang 2, la somme se réduit à $u_1$ et son coefficient vaut 1. Au rang 3, elle contient $u_1$ et $u_2$. Ainsi
$$\begin{aligned}
u_2&=1+u_1,\\
u_3&=2+\frac23\bigl(u_1+(1+u_1)\bigr).
\end{aligned}$$
On obtient :
$$\boxed{(u_2,u_3)=\left(1+u_1,\frac{8+4u_1}{3}\right)}$$

### Q2
> [!INDICATION]
> Si l’on passe de $n-1$ à $n$, presque tous les termes de la somme sont les mêmes.

> [!INDICATION]
> Avant de soustraire, multiplier chaque relation par son propre indice pour que les deux sommes aient le même coefficient.

#### Solution

**1) b)** On utilise la récurrence à deux rangs consécutifs ; il faut $n\ge 3$ pour que le rang $n-1$ soit autorisé. On écrit
$$\begin{aligned}
nu_n&=n(n-1)+2(u_1+\cdots+u_{n-1}),\\
(n-1)u_{n-1}&=(n-1)(n-2)+2(u_1+\cdots+u_{n-2}).
\end{aligned}$$
Dans la soustraction, la différence des termes polynomiaux vaut $2(n-1)$ ; celle des sommes vaut $2u_{n-1}$. On trouve donc
$$nu_n-(n-1)u_{n-1}=2(n-1)+2u_{n-1}.$$
En passant le dernier terme à gauche :
$$\boxed{nu_n-(n+1)u_{n-1}=2n-2}$$

> [!METHODE]
> Pour une récurrence contenant une somme partielle, chercher d’abord à isoler cette somme avec un coefficient constant. La soustraction à deux rangs successifs ne laisse alors que le terme de bord.

### Q3
> [!INDICATION]
> Écrire $v_n$ et $v_{n-1}$ en faisant attention au décalage du dénominateur, puis former leur différence.

#### Solution

**2) a)** Le dénominateur de $v_k$ est $k+1$. Au rang $n-1$, c’est donc $n$. On reconnaît le numérateur obtenu en Q2 :
$$\begin{aligned}
v_n-v_{n-1}
&=\frac{u_n}{n+1}-\frac{u_{n-1}}n\\
&=\frac{nu_n-(n+1)u_{n-1}}{n(n+1)}.
\end{aligned}$$
Ainsi :
$$\boxed{v_n-v_{n-1}=\frac{2n-2}{n(n+1)}\qquad(n\ge 3)}$$

### Q4
> [!INDICATION]
> Multiplier l’identité cherchée par $x(x+1)$. Quels sont le coefficient de $x$ et le terme constant de chaque côté ?

#### Solution

**2) b)** Pour $x$ distinct de $0$ et de $-1$, on veut écrire
$$\frac{2x-2}{x(x+1)}=\frac{\alpha}{x}+\frac{\beta}{x+1}.$$
Après multiplication, l’identité demandée est $2x-2=\alpha(x+1)+\beta x$. L’identification des constantes donne $\alpha=-2$, puis celle des coefficients de $x$ donne $\beta=4$. Réciproquement, ces valeurs reconstituent bien le numérateur $2x-2$ :
$$\boxed{(\alpha,\beta)=(-2,4)}$$

### Q5
> [!INDICATION]
> Sommer les différences $v_k-v_{k-1}$ à partir du premier rang où Q3 est valable. Quel terme initial faut-il conserver ?

> [!INDICATION]
> Dans la décomposition de Q4, isoler une différence de deux inverses consécutifs. Traiter séparément ses deux termes de bord.

#### Solution

**2) c)** L’écriture utile pour sommer est
$$\begin{aligned}
v_k-v_{k-1}
&=-\frac2k+\frac4{k+1}\\
&=\frac2k+4\left(\frac1{k+1}-\frac1k\right).
\end{aligned}$$
En sommant de $3$ à $n$, on obtient $v_n-v_2$ à gauche. Dans la parenthèse, les seuls termes qui subsistent sont le dernier terme positif et le premier terme négatif :
$$v_n=v_2+2\sum_{k=3}^n\frac1k+4\left(\frac1{n+1}-\frac13\right).$$
Il reste à changer la borne inférieure de la somme. Inclure le terme d’indice 2 dans la somme multipliée par 2 ajoute 1, qu’il faut retrancher ailleurs. Avec $v_2=(1+u_1)/3$, on trouve
$$\boxed{v_n=2\sum_{k=2}^n\frac1k+\frac{u_1}{3}-2+\frac4{n+1}}$$
Au rang $n=2$, le membre de droite redonne bien $(1+u_1)/3$.

> [!PIEGE]
> La relation sur les différences a été démontrée pour $k\ge 3$, non pour $k\ge 2$. Partir de $v_1$ au lieu de $v_2$ risque de modifier la dépendance en $u_1$.

### Q6
> [!INDICATION]
> Repérer $h_n$ dans la formule précédente, puis revenir à la définition de $v_n$.

#### Solution

**3) a)** Ici $h_n$ commence au rang 2 : c’est exactement la somme de Q5. On a donc
$$v_n=2h_n+\frac{u_1}{3}-2+\frac4{n+1}.$$
Comme $u_n=(n+1)v_n$, le dernier terme donne une constante après multiplication :
$$\boxed{u_n=(n+1)\left(2h_n+\frac{u_1}{3}-2\right)+4}$$

### Q7
> [!INDICATION]
> Sommer la définition de $z_k$. Pour la partie logarithmique, écrire les premiers facteurs du produit associé.

#### Solution

**3) b)** On part de $z_k=1/k-\ln(k/(k-1))$. La somme des premiers termes vaut $h_n$. Pour les seconds, l’identité $\ln(a/b)=\ln a-\ln b$ fait apparaître un télescopage :
$$\begin{aligned}
\sum_{k=2}^n\ln\left(\frac{k}{k-1}\right)
&=\sum_{k=2}^n\bigl(\ln k-\ln(k-1)\bigr)\\
&=\ln n-\ln 1\\
&=\ln n.
\end{aligned}$$
Ainsi $\sum_{k=2}^n z_k=h_n-\ln n$, c’est-à-dire
$$\boxed{h_n=\sum_{k=2}^n z_k+\ln n}$$

### Q8
> [!INDICATION]
> Les deux termes qui définissent $z_n$ sont proches. Pour contrôler leur différence, interpréter le logarithme comme l’intégrale de $1/t$ sur un intervalle de longueur 1.

#### Solution

**3) c)** Sur $[n-1,n]$, la fonction $t\mapsto 1/t$ est comprise entre ses valeurs aux extrémités. En intégrant, on trouve
$$\frac1n\le \ln\left(\frac{n}{n-1}\right)\le\frac1{n-1}.$$
Il en résulte que $z_n\le 0$ et que
$$|z_n|\le\frac1{n-1}-\frac1n.$$
La somme des majorants de $n=2$ à $N$ vaut $1-1/N$, donc elle reste bornée. Par comparaison de séries à termes positifs, **la série des $z_n$ converge absolument**.

> [!METHODE]
> Une autre vérification consiste à écrire $z_n=1/n+\ln(1-1/n)$. Le développement limité du logarithme à l’ordre 2 donne $z_n\sim-1/(2n^2)$. Un développement au seul premier ordre ne suffirait pas à conclure à la convergence.

### Q9
> [!INDICATION]
> Dans l’identité de Q7, comparer une somme partielle de série convergente à une quantité qui tend vers l’infini.

#### Solution

**3) d)** Notons $C=\sum_{k=2}^\infty z_k$. La différence $h_n-\ln n$ tend vers $C$. Pour obtenir un équivalent, c’est le **quotient** qu’il faut examiner :
$$\frac{h_n}{\ln n}=1+\frac{\sum_{k=2}^n z_k}{\ln n}.$$
La fraction ajoutée à 1 tend vers 0, car son numérateur est borné. On conclut que
$$\boxed{h_n\sim\ln n}$$

### Q10
> [!INDICATION]
> Dans l’expression exacte de $u_n$, distinguer le terme qui contient $h_n$ des termes de taille au plus linéaire en $n$.

#### Solution

**3) e)** Le terme $2(n+1)h_n$ est équivalent à $2n\ln n$. Les autres termes de Q6 sont $(n+1)(u_1/3-2)+4$ ; puisque $u_1$ est fixé, ils sont en $O(n)$ et donc négligeables devant $n\ln n$. Ainsi, indépendamment du choix de $u_1$,
$$\boxed{u_n\sim 2n\ln n}$$

## Partie II — Étude d’une suite de variables aléatoires

La partie A donne une formule de moyenne sur une partition. Dans la partie B, on prendra pour partition les événements $\{I_n=i\}$. Il faut garder distincts le **rang** $I_n$, qui détermine les tailles des deux sous-problèmes, et le **coût** $X_n$, qui peut encore varier une fois ce rang connu.

### Q11
> [!INDICATION]
> Développer chaque espérance conditionnelle. Que devient une probabilité conditionnelle lorsqu’on la multiplie par la probabilité de l’événement qui conditionne ?

#### Solution

**A.** Pour tout $i,j$, le facteur $P(A_j)$ transforme $P(Z=z_i\mid A_j)$ en $P(\{Z=z_i\}\cap A_j)$. On peut intervertir les sommes, qui sont finies :
$$\begin{aligned}
\sum_{j=1}^qP(A_j)E(Z\mid A_j)
&=\sum_{j=1}^q\sum_{i=1}^p z_iP(\{Z=z_i\}\cap A_j)\\
&=\sum_{i=1}^p z_i\sum_{j=1}^qP(\{Z=z_i\}\cap A_j).
\end{aligned}$$
À $i$ fixé, les intersections répartissent tout l’événement $\{Z=z_i\}$ en événements disjoints. La somme intérieure vaut donc $P(Z=z_i)$. La somme extérieure est alors la définition de $E(Z)$ :
$$\boxed{E(Z)=\sum_{j=1}^qP(A_j)E(Z\mid A_j)}$$

### Q12
> [!INDICATION]
> Passer en revue les rangs possibles de $I_2$. Pour chacun, la loi dont dépend le calcul est déjà connue.

#### Solution

**B.1) a)** Les deux rangs possibles, 1 et 2, sont extrêmes. Dans les deux cas, $X_2$ a conditionnellement la loi de $1+X_1$. Or $X_1$ est constant égal à 0. Les deux probabilités conditionnelles de $\{X_2=1\}$ valent donc 1. Leur moyenne pondérée vaut également 1 :
$$\boxed{P(X_2=1)=1}$$

### Q13
> [!INDICATION]
> Séparer le rang central des deux rangs extrêmes. Calculer le coût dans chaque cas avant d’utiliser les probabilités des rangs.

#### Solution

**B.1) b)** Pour $n=3$, le coût fixe est 2. Deux situations se présentent :

- Si $I_3=1$ ou $I_3=3$, il reste un problème de taille 2. Son coût est 1 presque sûrement, donc le coût total vaut 3.
- Si $I_3=2$, il reste deux problèmes de taille 1. Leurs coûts sont nuls presque sûrement, donc le coût total vaut 2.

Chaque rang a probabilité $1/3$. La valeur 2 correspond à un rang, la valeur 3 à deux rangs :
$$\begin{aligned}
P(X_3=2)&=\frac13,\\
P(X_3=3)&=\frac23.
\end{aligned}$$
Le calcul d’espérance donne
$$\boxed{U_3=2\cdot\frac13+3\cdot\frac23=\frac83}$$

### Q14
> [!INDICATION]
> Pour $n=4$, certains rangs donnent un coût encore aléatoire, d’autres non. Dresser la liste des tailles restantes dans chaque cas.

#### Solution

**B.2)** Si le rang vaut 1 ou 4, il reste un problème de taille 3. Le coût total a alors la loi de $3+X_3$ : il vaut 5 avec probabilité conditionnelle $1/3$ et 6 avec probabilité conditionnelle $2/3$. Ce groupe de rangs a une probabilité $2/4$.

Si le rang vaut 2 ou 3, les tailles restantes sont 1 et 2. Les coûts correspondants sont 0 et 1 presque sûrement ; le coût total vaut donc 4. Ce groupe a lui aussi probabilité $2/4$. On en déduit la loi :

| Valeur de $X_4$ | Origine de la masse | Probabilité |
|---:|---|---:|
| $4$ | un rang intérieur | $1/2$ |
| $5$ | un rang extrême, coût restant égal à 2 | $(1/2)(1/3)=1/6$ |
| $6$ | un rang extrême, coût restant égal à 3 | $(1/2)(2/3)=1/3$ |

Les masses totalisent 1. Leur pondération par les valeurs du coût donne
$$\boxed{U_4=\frac42+\frac56+\frac63=\frac{29}{6}}$$

### Q15
> [!INDICATION]
> Utiliser une récurrence forte : à un rang intérieur, on ne retombe pas nécessairement sur la taille $n-1$.

> [!INDICATION]
> Si les tailles restantes sont $\ell$ et $r$, que vaut leur somme ? Comparer la borne quadratique à la taille $\ell+r$ à la somme des deux bornes aux tailles $\ell$ et $r$.

#### Solution

**B.3)** Notons $M_m=m(m-1)/2$. On va montrer que $X_n$ est presque sûrement un entier de $0$ à $M_n$. Au rang 1, c’est immédiat car $X_1=0$.

Supposons la propriété vraie à tous les rangs de 1 à $n-1$. Conditionnons par $I_n=i$. Posons $\ell=i-1$ et $r=n-i$. Si l’une des tailles est nulle, omettre le sous-problème correspondant revient à lui attribuer le coût $0=M_0$. Les lois prescrites et l’hypothèse de récurrence assurent que les sous-coûts sont entiers non négatifs et majorés par $M_\ell$ et $M_r$. Avec le coût fixe $n-1$, la majoration cherchée découle du calcul
$$\begin{aligned}
M_n&=n-1+M_{n-1}\\
&=n-1+M_{\ell+r}\\
&=n-1+M_\ell+M_r+\ell r.
\end{aligned}$$
Le produit $\ell r$ est positif ou nul. L’intégralité et la borne sont donc vraies avec probabilité conditionnelle 1 pour **chaque** rang. Les probabilités totales les donnent avec probabilité 1 sans conditionnement, ce qui achève la récurrence.

> [!METHODE]
> Le terme $\ell r$ mesure ici la perte dans la majoration lorsque les deux portions sont non vides. Aux rangs extrêmes ce terme s’annule, ce qui suggère où chercher le pire cas du tri.

### Q16
> [!INDICATION]
> Écrire d’abord l’espérance pour un rang fixé. Pour inclure les rangs extrêmes dans la même formule, adopter une convention pour la taille vide.

> [!INDICATION]
> Quand $i$ parcourt les rangs possibles, énumérer séparément les indices du sous-coût de gauche et ceux du sous-coût de droite.

#### Solution

**B.4) a)** Les variables admettent des espérances car elles sont presque sûrement à valeurs dans des ensembles finis. Posons $U_0=0$. Pour un rang intérieur $i$, la linéarité de l’espérance et les lois de $Z_{n,i}$ et $T_{n,i}$ donnent
$$E(X_n\mid I_n=i)=n-1+U_{i-1}+U_{n-i}.$$
Pour un rang extrême, le second membre est $n-1+U_{n-1}$, comme l’exige la loi conditionnelle : la formule couvre donc tous les rangs.

On applique Q11, avec le poids $1/n$ pour chaque rang. L’indice $i-1$ parcourt les entiers de 0 à $n-1$, et $n-i$ les parcourt en sens inverse. Les deux sommes d’espérances sont identiques, d’où
$$\boxed{U_n=n-1+\frac2n\sum_{j=1}^{n-1}U_j\qquad(n\ge 2)}$$

> [!PIEGE]
> Le facteur 2 vient du parcours des indices dans la somme sur les rangs. On ne prétend pas qu’à rang fixé les deux portions ont la même taille. L’indépendance des sous-coûts n’est pas nécessaire pour additionner leurs espérances.

### Q17
> [!INDICATION]
> Identifier non seulement la récurrence, mais aussi le premier terme, avant de reprendre la formule de la partie I.

#### Solution

**B.4) b)** Le premier terme est $U_1=E(X_1)=0$. La récurrence détermine chaque terme à partir des précédents ; on peut donc prendre $u_1=0$ dans la solution de I. Pour $n\ge 2$, cela donne
$$U_n=(n+1)(2h_n-2)+4.$$
Pour écrire le résultat au moyen de la somme harmonique usuelle $H_n=\sum_{k=1}^n 1/k$, il faut tenir compte du premier terme : $h_n=H_n-1$. Après simplification,
$$\boxed{U_n=2(n+1)H_n-4n}$$
Cette écriture donne aussi 0 pour $n=1$. Par exemple, $H_4=25/12$ redonne bien $U_4=29/6$. Le résultat asymptotique de I devient
$$\boxed{U_n\sim 2n\ln n}$$

### Q18
> [!INDICATION]
> Décomposer la probabilité de la valeur $k$ selon le rang. Des probabilités issues de rangs différents peuvent-elles se compenser ?

> [!INDICATION]
> Pour minorer la plus petite valeur du support, tester un entier strictement inférieur au seuil de chacun des cas conditionnels.

#### Solution

**B.5) a)** Pour $n\ge 3$, chacun des deux rangs extrêmes donne la loi de $n-1+X_{n-1}$. En regroupant ces deux termes, on obtient
$$P(X_n=k)=\frac2nP(n-1+X_{n-1}=k)+\frac1n\sum_{i=2}^{n-1}P(n-1+Z_{n,i}+T_{n,i}=k).$$
Dans cette somme, une seule probabilité strictement positive suffit à rendre le total strictement positif. Réciproquement, si toutes sont nulles, le total est nul. C’est l’équivalence demandée.

Pour un rang extrême, aucune valeur inférieure à $n-1+a_{n-1}$ n’est possible avec probabilité positive. Pour le rang intérieur $i$, les deux sous-coûts sont presque sûrement au moins $a_{i-1}$ et $a_{n-i}$, respectivement. On ne peut donc descendre sous $n-1+a_{i-1}+a_{n-i}$ dans ce cas. En prenant le minimum sur les rangs et en convenant que $a_0=0$, on obtient
$$\boxed{a_n\ge n-1+\min_{1\le i\le n}(a_{i-1}+a_{n-i})}$$

> [!METHODE]
> On a même égalité : pour un rang intérieur, l’indépendance permet aux deux sous-coûts d’atteindre simultanément leurs minima avec une probabilité égale au produit de deux probabilités strictement positives. La minoration seule suffit pour la suite.

### Q19
> [!INDICATION]
> Passer au logarithme népérien pour dériver. Pour l’inégalité à deux termes, repérer le milieu des deux arguments de $g$.

#### Solution

**B.5) b) i)** La fonction est $g(x)=x\log_2 x-2x+2$ pour $x>0$. En utilisant $\log_2 x=\ln x/\ln 2$, on obtient
$$\begin{aligned}
g'(x)&=\log_2 x+\frac1{\ln 2}-2,\\
g''(x)&=\frac1{x\ln 2}.
\end{aligned}$$
La dérivée seconde est strictement positive sur l’intervalle de définition : $g$ est strictement convexe. Pour une fonction convexe, la valeur au milieu d’un segment est inférieure ou égale à la moyenne des valeurs aux extrémités. Ici, les arguments $i$ et $n+1-i$ sont positifs et leur somme ne dépend pas de $i$. Il vient
$$\boxed{g(i)+g(n+1-i)\ge 2g\left(\frac{n+1}{2}\right)}$$
L’égalité a lieu lorsque les deux arguments coïncident : c’est le partage en deux tailles égales.

### Q20
> [!INDICATION]
> Pour majorer une variation sur un intervalle de longueur 1, utiliser la dérivée. On peut comparer $\ln 2$ à $1/2$ sans approximation décimale.

> [!INDICATION]
> Pour comparer ensuite un logarithme de base 2 à un entier, appliquer la fonction $t\mapsto 2^t$. Vérifier séparément les petites valeurs de $n$.

#### Solution

**B.5) b) ii)** Sur $[1,2]$, la fonction $1/t$ est au moins égale à $1/2$ et strictement plus grande sur $[1,2[$. Son intégrale $\ln 2$ est donc strictement supérieure à $1/2$. Ainsi $1/\ln 2-2<0$, de sorte que $g'(x)<\log_2 x$.

Le théorème des accroissements finis donne un réel $c\in(n,n+1)$ tel que $g(n+1)-g(n)=g'(c)$. Puisque le logarithme est croissant, on obtient pour tout $n\ge 1$
$$\boxed{g(n+1)-g(n)<\log_2(n+1)}$$

Pour $n\ge 3$, montrons que $n+1\le 2^{n-1}$. Au rang 3, c’est $4\le 4$. Si la propriété est vraie au rang $n$, alors $2^n\ge 2(n+1)\ge n+2$, ce qui établit le rang suivant. On peut donc majorer $\log_2(n+1)$ par $n-1$ dès $n=3$.

Il reste à calculer les deux premiers accroissements :

- Pour $n=1$, $g(1)$ et $g(2)$ sont tous deux nuls. L’accroissement vaut exactement $n-1$.
- Pour $n=2$, l’accroissement vaut $3\log_2 3-4$. Il est strictement inférieur à 1, car $3^3<2^5$.

Au total,
$$\boxed{g(n+1)-g(n)\le n-1\qquad(n\ge 1)}$$
Le signe large est indispensable au rang 1.

### Q21
> [!INDICATION]
> Dans la récurrence forte, utiliser les seuils de Q18. Un rang extrême laisse une seule portion ; un rang intérieur en laisse deux.

> [!INDICATION]
> Dans le cas à deux portions, appliquer Q19 puis calculer la différence entre $g(2x)$ et $2g(x)$. Dans le cas à une portion, employer la majoration d’un accroissement.

#### Solution

**B.6)** La borne visée s’écrit $a_n\ge g(n+1)$. Pour $n=1$, $a_1=0=g(2)$. Pour $n=2$, $a_2=1$ et Q20 donne $g(3)<1$.

Fixons $n\ge 3$. Supposons que pour chaque taille $m$ comprise entre 1 et $n-1$, on ait $a_m\ge g(m+1)$. On veut vérifier que **chacun** des seuils conditionnels atteint au moins $g(n+1)$.

- **Rang extrême.** Le seuil est $n-1+a_{n-1}$, donc au moins $n-1+g(n)$. D’après Q20, ajouter $n-1$ à $g(n)$ suffit à atteindre ou dépasser $g(n+1)$.
- **Rang intérieur $i$.** Les tailles sont $i-1$ et $n-i$. Par récurrence, leurs minima sont au moins $g(i)$ et $g(n+1-i)$. Par convexité, la somme de ces dernières quantités est au moins $2g((n+1)/2)$.

Pour conclure dans le deuxième cas, utilisons $\log_2(2x)=1+\log_2 x$ dans la définition de $g$. On trouve
$$g(2x)-2g(x)=2x-2.$$
Avec $x=(n+1)/2$, la différence est précisément $n-1$, le coût fixe. Le seuil du rang intérieur est donc lui aussi au moins $g(n+1)$. Par Q18, la borne passe au rang $n$, ce qui achève la preuve :
$$\boxed{a_n\ge g(n+1)=(n+1)\log_2(n+1)-2n}$$

## Partie III — Étude d’un algorithme de tri

La partie A s’intéresse à l’ordre dans lequel apparaissent les valeurs inférieures au premier élément d’une permutation. Ce n’est pas un détail de notation : en partie B, la procédure `Placer` conserve précisément cet ordre dans la portion gauche et fait de même dans la portion droite.

### Q22
> [!INDICATION]
> Fixer la première image d’une permutation. Combien de choix reste-t-il pour remplir toutes les autres places ?

#### Solution

**A.1)** Les $n!$ ordres de $E=\{e_1,\ldots,e_n\}$ sont équiprobables. Si l’on impose $T_1=e_j$, on remplit les $n-1$ places restantes par une permutation quelconque des $n-1$ autres valeurs. Il y a donc $(n-1)!$ ordres favorables, indépendamment de $j$. Ainsi
$$\boxed{P(T_1=e_j)=\frac1n}$$
C’est la loi uniforme sur $E$ ; en particulier le **rang** du premier élément est uniforme sur $\{1,\ldots,n\}$.

### Q23
> [!INDICATION]
> Comparer le choix d’une liste strictement croissante et le choix d’un ensemble de positions. Y a-t-il, une fois les positions choisies, un ordre supplémentaire à fixer ?

#### Solution

**A.2) a)** Les entiers disponibles sont $2,\ldots,n$, au nombre de $n-1$. Tout sous-ensemble à $k$ éléments fournit une unique liste admissible, obtenue en les écrivant en ordre croissant. Réciproquement, une liste admissible détermine ce sous-ensemble. Le nombre de listes est donc
$$\boxed{\binom{n-1}{k}}$$

### Q24
> [!INDICATION]
> Fixer d’abord le pivot. Distinguer les positions des petits éléments, leur ordre dans ces positions et l’ordre des éléments plus grands. Lequel de ces choix est déjà imposé par les $\alpha_j$ ?

#### Solution

**A.2) b)** Notons $D_\alpha$ l’événement que $T'_1,\ldots,T'_k$ valent respectivement $\alpha_1,\ldots,\alpha_k$. On compte les permutations réalisant à la fois cet événement et $\{T_1=e_{k+1}\}$.

Le pivot occupe la première place. Les éléments qui lui sont inférieurs sont exactement $e_1,\ldots,e_k$, et la liste des $\alpha_j$ les contient tous. On choisit dans les $n-1$ places restantes les $k$ places de ces éléments : il y a $\binom{n-1}{k}$ choix. Une fois ce choix fait, le remplissage de ces places est **unique** : la première reçoit $\alpha_1$, la deuxième $\alpha_2$, etc. Les grands éléments occupent les places libres dans n’importe lequel de leurs $(n-1-k)!$ ordres.

En divisant par le nombre total de permutations, on obtient
$$\begin{aligned}
P(D_\alpha\cap\{T_1=e_{k+1}\})
&=\frac{\binom{n-1}{k}(n-1-k)!}{n!}\\
&=\frac1{n\,k!}.
\end{aligned}$$

> [!PIEGE]
> À ce stade la probabilité est **conjointe** : l’événement compté impose aussi le pivot. Le dénominateur est $n!$, non $(n-1)!$.

### Q25
> [!INDICATION]
> Passer de l’intersection au conditionnement en utilisant la loi de $T_1$.

#### Solution

**A.2) c)** La probabilité de la condition est $P(T_1=e_{k+1})=1/n$. Il vient
$$\begin{aligned}
P(D_\alpha\mid T_1=e_{k+1})
&=\frac{P(D_\alpha\cap\{T_1=e_{k+1}\})}{P(T_1=e_{k+1})}\\
&=\frac1{k!}.
\end{aligned}$$
Sous cette condition il y a exactement $k$ petits éléments. Le vecteur $(T'_1,\ldots,T'_k)$ peut donc prendre les $k!$ ordres de ces éléments ; chacun a la même probabilité. **La loi conditionnelle est uniforme.**

### Q26
> [!INDICATION]
> Lire le test d’entrée de la procédure avant de suivre les instructions de son corps.

#### Solution

**B.1) a)** Dans `Tri(T,i,i)`, les deux bornes coïncident. Le test strict `fin > deb` échoue, si bien que le bloc contenant `Placer` et les deux tests récursifs est entièrement ignoré. **Aucune case de `T` n’est modifiée.** Un tel appel existe dans une trace d’exécution, mais il ne coûte aucune comparaison entre éléments.

### Q27
> [!INDICATION]
> À chaque appel de `Placer`, écrire la liste des valeurs inférieures au pivot et celle des valeurs supérieures, chacune dans son ordre de lecture.

> [!INDICATION]
> Pour suivre `Tri`, finir l’appel de gauche avant de commencer celui de droite. Distinguer le tableau, partagé, de la variable `pl`, locale à chaque appel de `Tri`.

#### Solution

**B.1) b)** Le pivot initial est 2. En lisant la suite du tableau, on rencontre un seul élément plus petit, 1 ; les plus grands, dans leur ordre, sont 9, 6, 5. Le pivot arrive donc en position 2. La portion gauche est un singleton, mais elle fait tout de même l’objet d’un appel car `pl > deb`.

Dans la portion de droite, le pivot 9 passe après 6 et 5. Il reste alors à trier les positions 3 et 4, où le pivot 6 passe après 5. Voici la trace complète ; une ligne `Tri` indique l’entrée dans l’appel, une ligne `Placer` indique ses affectations à la sortie :

| Ordre | Appel | `pl` | `T` |
|---:|---|---|---|
| 1 | `Tri(T,1,5)` | pas d’affectation à l’entrée | `[2,9,6,1,5]` |
| 2 | `Placer(T,1,5,pl)` | `pl := 2` | `[1,2,9,6,5]` |
| 3 | `Tri(T,1,1)` | pas d’affectation | `[1,2,9,6,5]` |
| 4 | `Tri(T,3,5)` | pas d’affectation à l’entrée | `[1,2,9,6,5]` |
| 5 | `Placer(T,3,5,pl)` | `pl := 5` | `[1,2,6,5,9]` |
| 6 | `Tri(T,3,4)` | pas d’affectation à l’entrée | `[1,2,6,5,9]` |
| 7 | `Placer(T,3,4,pl)` | `pl := 4` | `[1,2,5,6,9]` |
| 8 | `Tri(T,3,3)` | pas d’affectation | `[1,2,5,6,9]` |

Dans `Tri(T,3,4)` puis dans `Tri(T,3,5)`, le pivot est à la dernière place de la portion : il n’y a pas d’appel droit à effectuer. Les retours ne modifient plus rien. On obtient **`[1,2,5,6,9]`**. Les trois placements ont porté sur des tailles 5, 3 et 2, soit $4+2+1=7$ comparaisons entre éléments.

### Q28
> [!INDICATION]
> Chercher d’abord un entier qui décroît strictement à chaque appel récursif. Pour la correction du tri, raisonner sur le même entier, en utilisant la séparation obtenue autour du pivot.

#### Solution

**B.1) c)** Considérons un appel sur une portion de longueur $m$. Si $m=1$, la procédure termine immédiatement et la portion est triée. Si $m\ge 2$, `Placer` choisit pour pivot la valeur initialement en `T[deb]`. À sa sortie, la case `pl` contient ce pivot, les éléments qui le précèdent sont plus petits et ceux qui le suivent sont plus grands.

Les longueurs des portions récursives sont `pl-deb` et `fin-pl`. Elles ont pour somme $m-1$, donc chacune est strictement inférieure à $m$. Seules les portions non vides donnent lieu à un appel. La longueur est un entier positif qui décroît strictement le long de toute succession d’appels : **la procédure termine**.

Pour son effet, supposons par récurrence que les appels sur des longueurs inférieures à $m$ trient leur portion sans changer les cases extérieures. Après ces appels, la portion gauche est triée, la portion droite aussi, et leurs éléments sont toujours de part et d’autre du pivot selon leur valeur. La concaténation est donc triée. L’ensemble des valeurs de départ est conservé et rien n’a été modifié à l’extérieur. En particulier, **`Tri(T,1,n)` trie le tableau entier en ordre croissant.**

### Q29
> [!INDICATION]
> Le résultat de III.A renseigne sur un seul côté du pivot. Pour prouver l’indépendance, imposer simultanément un ordre des petits et un ordre des grands.

> [!INDICATION]
> Une fois les deux ordres fixés, quelles décisions reste-t-il à prendre pour reconstituer la permutation après le pivot ? Comparer le nombre obtenu au nombre de suites possibles pour ce pivot.

#### Solution

**B.2) a)** On peut remplacer chaque valeur $e_j$ par son rang $j$ : cela donne un tableau d’entiers et ne change aucune comparaison. Notons $I_n$ le rang du premier élément. Il est uniforme d’après Q22 ; pour la taille 1, l’absence de placement donne bien $X_1=0$.

Fixons $I_n=i$. Il y a $\ell=i-1$ petits éléments et $r=n-i$ grands éléments. Pour ce pivot, les $(n-1)!$ ordres du reste du tableau sont équiprobables. Fixons à la fois une liste ordonnée des petits et une liste ordonnée des grands. Pour les entrelacer, il suffit de choisir les $\ell$ positions des petits : le reste est entièrement déterminé. La probabilité conditionnelle de cette **paire** d’ordres est donc
$$\frac{\binom{n-1}{\ell}}{(n-1)!}=\frac{1}{\ell!}\frac{1}{r!}.$$
Par III.A, le premier facteur est la probabilité de l’ordre des petits. On obtient de même le second facteur pour les grands, ou bien on somme la probabilité de la paire sur les $\ell!$ ordres des petits. La factorisation prouve l’indépendance conditionnelle.

La propriété de `Placer` est ici essentielle : elle conserve les deux listes **dans les ordres que l’on vient de compter**. Le traitement de chaque liste a un coût déterminé par son seul ordre relatif. Il en résulte que :

- Pour $i=1$ ou $i=n$, il n’y a qu’une liste restante, uniforme, de taille $n-1$. En ajoutant le coût du premier placement, on obtient la loi de $n-1+X_{n-1}$.
- Pour $2\le i\le n-1$, les deux listes donnent des coûts indépendants sous le conditionnement, de lois celles de $X_\ell$ et $X_r$. Le coût total a la loi de $n-1+Z_{n,i}+T_{n,i}$ de II.B.

Seules ces lois sont prescrites. Si l’on souhaite une réalisation sur un même espace pour toutes les tailles, une uniforme sur $[0,1[$ permet de coder une permutation de taille $m$ en découpant l’intervalle en $m!$ parties égales ; deux uniformes indépendantes supplémentaires permettent de produire les deux copies de sous-coûts. La conclusion de Q17 s’applique :
$$\boxed{E(X_n)\sim 2n\ln n}$$

> [!PIEGE]
> Deux ordres ayant chacun une loi uniforme ne sont pas nécessairement indépendants. C’est le comptage des entrelacements pour **chaque paire fixée**, conditionnellement au rang, qui justifie l’emploi du modèle de II.B.

### Q30
> [!INDICATION]
> Pour faire le plus de comparaisons possible, chercher une entrée qui laisse systématiquement une portion vide, sans que l’entrée restante perde cette propriété.

#### Solution

**B.2) b)** Le tableau déjà croissant **$[1,2,\ldots,n]$** convient. Son premier pivot, 1, est le plus petit : tous les autres éléments restent à droite, dans leur ordre croissant. Le même raisonnement vaut ensuite pour 2, puis pour 3, et ainsi de suite.

Pour une portion de taille $m\ge 2$, `Placer` coûte $m-1$ comparaisons. Comme toutes les tailles de $n$ à 2 sont rencontrées, le coût est
$$\boxed{(n-1)+(n-2)+\cdots+1=\frac{n(n-1)}2}$$
C’est bien le maximum permis par Q15. Le fait que le tableau soit déjà trié n’aide pas cette procédure : elle ne teste pas à l’entrée si le tri est nécessaire.

### Q31
> [!INDICATION]
> Chercher à partager la taille 7 en deux portions de même taille. Puis choisir le premier élément de chacune pour que le partage suivant soit lui aussi équilibré.

#### Solution

**B.2) c)** Choisissons 4 comme premier élément. Pour que les listes restantes de taille 3 soient traitées avec peu de comparaisons, choisissons 2 comme premier petit élément et 6 comme premier grand élément. Cela conduit par exemple à
$$\boxed{[4,2,1,3,6,5,7]}$$
Le premier placement coûte 6 comparaisons. Dans $[2,1,3]$, le pivot 2 demande 2 comparaisons et ne laisse que des singletons. Il en va de même du pivot 6 dans $[6,5,7]$. Le coût total est **10 comparaisons**. On peut le vérifier par la borne de II.B : $g(8)=8\log_2 8-16+2=10$, donc cet exemple réalise même le minimum.

### Q32
> [!INDICATION]
> Inverser la construction : partir d’un singleton et réunir deux portions de même taille autour d’un nouveau pivot médian. Quelle suite de tailles engendre-t-on ainsi ?

> [!INDICATION]
> Écrire le coût du nouveau tableau en fonction de celui de la génération précédente. Chercher dans la preuve de Q21 l’identité qui permet de vérifier l’égalité avec la borne.

#### Solution

**B.2) d)** Appelons $L_p$ la liste de la génération $p$, avec $L_1=[1]$. Si une liste a $m$ termes, deux copies et un pivot donnent une nouvelle taille $2m+1$. En ajoutant 1 aux tailles, on obtient donc un doublement à chaque génération. Les tailles sont
$$n_p=2^p-1\qquad(p\ge 1).$$

Précisons la construction des valeurs, pour que le premier élément soit effectivement la médiane à **chaque** appel. Supposons $L_p$ construite sur $\{1,\ldots,2^p-1\}$. Pour former $L_{p+1}$, écrire successivement :

1. le pivot $2^p$ ;
2. la liste $L_p$ telle quelle ;
3. la liste obtenue en ajoutant $2^p$ à chaque élément de $L_p$.

La dernière liste contient exactement les entiers de $2^p+1$ à $2^{p+1}-1$. Les deux portions séparées par `Placer` ont donc la bonne taille et reproduisent l’ordre de $L_p$. Par exemple, les générations 2 et 3 donnent $[2,1,3]$ et le tableau de Q31.

Si $C_p$ est le coût de $L_p$, le coût fixe à la génération $p+1$ vaut $n_{p+1}-1$. On a donc
$$\begin{aligned}
C_1&=0,\\
C_{p+1}&=2^{p+1}-2+2C_p.
\end{aligned}$$
Or $g(2)=0$ et l’identité $g(2x)=2g(x)+2x-2$ montre que la suite de terme $g(2^p)$ vérifie exactement ces relations. Par récurrence :
$$\boxed{C_p=g(2^p)=g(n_p+1)}$$
**Les tailles $2^p-1$, pour $p\ge 1$, répondent à la question.**

En complément, il ne peut pas y avoir égalité pour une autre taille : si $g(n+1)$ est un coût entier, alors $\log_2(n+1)$ est rationnel. En l’écrivant $a/b$ avec $a,b$ entiers positifs, on aurait $(n+1)^b=2^a$. L’entier $n+1$ ne peut donc avoir aucun facteur premier autre que 2.

## Bilan

Trois raisonnements sont à distinguer :

- **Pour la moyenne**, conditionner sur le rang du pivot, additionner les espérances des sous-coûts, puis moyenner sur les rangs. La somme sur toutes les tailles explique l’apparition du logarithme népérien dans l’équivalent $2n\ln n$.
- **Pour le pire et le meilleur cas**, étudier les tailles produites à chaque placement. Des pivots extrêmes à répétition donnent un coût quadratique ; des pivots médians permettent d’atteindre la borne par convexité lorsque les partages égaux se prolongent jusqu’aux singletons.
- **Pour relier la probabilité au programme**, vérifier ce que la partition fait aux ordres relatifs. Le dénombrement justifie la loi des appels récursifs, tandis que la décroissance des tailles justifie leur terminaison. Ces deux preuves répondent à des questions différentes.

Le coût calculé compte exclusivement les comparaisons effectuées par `Placer` : ni les tests sur les indices, ni les déplacements des éléments, ni les appels sur des singletons ne doivent y être ajoutés.

# X TA — Deuxième épreuve de mathématiques 1987 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a4f7876124b3814b254c3cffeffa1009cb8e3f94#diff-9aeadb4ab367dd8ec85836bcb4188357fc50f1dd76f33f258bbaaced7f32aad8) |

## Présentation du sujet

Ce problème de quatre heures étudie les solutions polynomiales d'une équation différentielle du second ordre. La première partie établit leur existence et leur unicité à normalisation fixée. La seconde obtient une formule explicite par dérivation et montre leur orthogonalité pour un produit scalaire à poids.

Les premières questions reposent sur les degrés et la règle du produit. Il est possible d'avancer rapidement sur ces calculs et de garder du temps pour la récurrence de II.2 b), la normalisation de II.3 et les passages à la limite de II.4. Pour travailler le sujet, cherchez d'abord chaque sous-question, puis ouvrez une indication à la fois avant de lire la solution.

L'énoncé travaille sur l'intervalle $I=]a,b[$. Il fixe $A(t)=(t-a)(t-b)$ et $B(t)=\alpha(t-b)+\beta(t-a)$, avec $\alpha,\beta>0$. On note $s=\alpha+\beta$ et, pour tout entier $m\geq 0$ et tous paramètres positifs $\gamma,\delta$,

$$\lambda_m(\gamma,\delta)=m(m-1+\gamma+\delta)$$

On écrit $\lambda_m$ pour $\lambda_m(\alpha,\beta)$. L'équation $E(\alpha,\beta,\lambda)$ est

$$Ax''+Bx'=\lambda x$$

On note $E_m(\alpha,\beta)$ cette équation lorsque $\lambda=\lambda_m$. Les repères imprimés figurent au début de chaque solution.

## Partie I — Étude algébrique

La comparaison des coefficients donne les valeurs possibles de $\lambda$. La dérivation relie ensuite les équations de deux degrés successifs, ce qui permet de construire les polynômes unitaires.

**Rappels de cours.** Une égalité polynomiale sur un intervalle ouvert permet d'identifier les coefficients, puisqu'un polynôme non nul a un nombre fini de racines. Si un polynôme de degré $n\geq 1$ a pour coefficient dominant $c$, celui de sa dérivée vaut $nc$. Pour obtenir l'unicité avec une normalisation unitaire, la différence de deux solutions fait disparaître leur terme de plus haut degré.

### Q1

> [!INDICATION]
> Comparez les coefficients du degré de $x$ dans les deux membres de l'équation.

> [!INDICATION]
> Pour chacun des produits, repérez les degrés des deux facteurs. Quels termes peuvent contribuer à la plus haute puissance de $t$ ?

#### Solution

Pour I.1, soit $x$ une solution polynomiale non nulle de degré $n$ et de coefficient dominant $c$. L'identité vaut comme identité de polynômes puisqu'elle est vérifiée sur $I$. Le polynôme $A$ est unitaire de degré deux et le coefficient dominant de $B$ vaut $s$. Le coefficient de $t^n$ dans $Ax''+Bx'$ est donc $c[n(n-1)+sn]$. Cela inclut $n=0$ et $n=1$, les dérivées trop élevées étant nulles. Le coefficient de $t^n$ dans $\lambda x$ est $\lambda c$. Comme $c\ne 0$,

$$\boxed{\lambda=n(n-1+s)}$$

### Q2

> [!INDICATION]
> Calculez la différence entre deux termes consécutifs et utilisez la positivité des paramètres.

#### Solution

Pour I.2, on a pour tout $n\geq 0$

$$\lambda_{n+1}-\lambda_n=2n+s$$

Puisque $s>0$, **la suite $(\lambda_n)$ est strictement croissante**. Ses termes sont donc deux à deux distincts.

### Q3

> [!INDICATION]
> Déterminez le degré possible d'une solution non nulle à l'aide des deux premières questions, puis vérifiez l'équation dans ce degré.

#### Solution

Pour I.3 a), on a $\lambda_0=0$. D'après Q1 et Q2, une solution non nulle de $E_0(\alpha,\beta)$ est de degré zéro. Réciproquement, toute constante vérifie l'équation puisque ses dérivées sont nulles. **Les solutions polynomiales sont toutes les constantes, y compris la constante nulle.**

### Q4

> [!INDICATION]
> Dérivez l'équation et regroupez les termes qui multiplient la même dérivée de $y=x'$.

> [!INDICATION]
> Écrivez $A'$ comme la somme des deux facteurs linéaires de $A$. Identifiez ensuite l'indice et les paramètres qui correspondent au nouveau coefficient spectral.

#### Solution

Pour I.3 b), soit $x$ une solution polynomiale de $E_n(\alpha,\beta)$ avec $n\geq 1$. En dérivant son équation et en posant $y=x'$, on obtient

$$Ay''+(A'+B)y'=(\lambda_n-B')y$$

On a $B'=s$. Le polynôme $A'$ est la somme de $t-a$ et de $t-b$. Par conséquent,

$$A'(t)+B(t)=(\alpha+1)(t-b)+(\beta+1)(t-a)$$

De plus,

$$\lambda_n-s=(n-1)(n+s)$$

Ce dernier produit vaut $\lambda_{n-1}(\alpha+1,\beta+1)$. **Le polynôme $y$ vérifie $E_{n-1}(\alpha+1,\beta+1)$.**

### Q5

> [!INDICATION]
> Dérivez l'expression qui définit $x$ et repérez les termes auxquels l'équation de $y$ s'applique.

> [!INDICATION]
> Une fois la dérivée trouvée, réécrivez $y$ et $y'$ en fonction des dérivées de $x$ dans la formule de construction.

#### Solution

Pour I.3 c), soit $y$ une solution polynomiale de $E_{n-1}(\alpha+1,\beta+1)$, avec $n\geq 1$. D'après Q2, $\lambda_n>0$. On peut donc définir $x=(Ay'+By)/\lambda_n$. La règle du produit donne

$$(Ay'+By)'=Ay''+(A'+B)y'+sy$$

L'équation vérifiée par $y$ et les identités de Q4 donnent alors

$$(Ay'+By)'=\lambda_n y$$

On obtient $y=x'$ et, par dérivation, $y'=x''$. La définition de $x$ donne alors $Ax''+Bx'=\lambda_n x$. **Le polynôme $x$ est une solution de $E_n(\alpha,\beta)$ de dérivée $y$.**

> [!METHODE]
> Lorsqu'une dérivation fait perdre une constante, revenez à l'équation de départ pour la fixer. Ici, une fois la dérivée prescrite, l'équation donne directement la valeur de $\lambda_n x$.

### Q6

> [!INDICATION]
> Utilisez la reconstruction de Q5 sur un polynôme unitaire du degré précédent. Suivez le coefficient dominant à travers la dérivation.

> [!INDICATION]
> Formulez l'hypothèse de récurrence de manière à pouvoir l'utiliser avec les paramètres de l'équation vérifiée par la dérivée.

#### Solution

Pour I.3 d), raisonnons par récurrence sur $n$, simultanément pour tous les couples de paramètres positifs. Au rang zéro, $P_0=1$ convient. Soit $n\geq 1$. Appliquons l'hypothèse de récurrence au couple $(\alpha+1,\beta+1)$. On obtient une solution unitaire $y$ de degré $n-1$ pour $E_{n-1}(\alpha+1,\beta+1)$. Q5 donne une solution $x$ de $E_n(\alpha,\beta)$ de dérivée $y$. Le polynôme $x$ a donc pour degré $n$ et pour coefficient dominant $1/n$. Par linéarité, **$P_n=nx$ est une solution unitaire de degré $n$.**

> [!PIEGE]
> Vérifiez à quels paramètres s'applique l'hypothèse de récurrence. La construction sollicite le couple augmenté à chaque descente de degré.

### Q7

> [!INDICATION]
> Soustrayez deux solutions supposées unitaires. Examinez le terme de degré $n$ de leur différence, puis appliquez le résultat de Q1 à cette différence.

#### Solution

Pour I.3 e), la différence de deux solutions unitaires de degré $n$ vérifie $E_n(\alpha,\beta)$ et perd son terme de degré $n$. Si elle est non nulle, son degré $m$ vérifie $m<n$. Q1 impose alors $\lambda_m=\lambda_n$, ce que Q2 exclut. **La solution unitaire $P_n$ est unique.**

## Partie II — Emploi d'un multiplicateur

Soit $\mathcal P$ l'espace des polynômes réels sur $I$. On note $u=u_{\alpha,\beta}$ l'endomorphisme $x\mapsto Ax''+Bx'$ de cet espace. On cherche un poids qui absorbe le terme en $x'$ dans une dérivée de produit. Ce même poids intervient ensuite dans la formule explicite et dans le produit scalaire.

**Rappels de cours.** La formule de Leibniz pour la dérivée d'ordre $n$ d'un produit est

$$D^n(gh)=\sum_{j=0}^n\binom{n}{j}(D^jg)(D^{n-j}h)$$

Le coefficient binomial compte les choix des $j$ dérivations qui touchent le premier facteur. Pour une puissance réelle définie sur un intervalle où sa base est positive, chaque dérivation fait baisser l'exposant d'une unité. Aux bornes de l'intervalle, le critère d'intégrabilité de $x^\nu$ près de $0$ est $\nu>-1$. Pour intégrer par parties sur un intervalle ouvert, on écrit d'abord l'identité sur un segment intérieur, puis on examine les limites des intégrales et du terme de bord.

### Q8

> [!INDICATION]
> Choisissez un polynôme dont la dérivée première est constante et la dérivée seconde nulle.

> [!INDICATION]
> Pour la réciproque, développez le membre qui contient la dérivée d'un produit.

#### Solution

Pour II.1 a), si $f$ est un multiplicateur, appliquer sa définition à $x(t)=t$ donne

$$\boxed{(fA)'=fB}$$

Réciproquement, si cette identité est satisfaite par une fonction $f$ de classe $\mathcal C^\infty$ sur $I$ et non identiquement nulle, la règle du produit donne

$$(fAx')'=(fA)'x'+fAx''$$

Substituons $fB$ à $(fA)'$ dans cette formule. On obtient $(fAx')'=f u(x)$ pour tout $x\in\mathcal P$. **L'identité encadrée caractérise les multiplicateurs parmi ces fonctions.**

### Q9

> [!INDICATION]
> Mettez l'équation de Q8 sous la forme $f'=gf$ et décomposez la fraction rationnelle $g$ en éléments simples.

> [!INDICATION]
> Comparez $g$ à $r'/r$, puis dérivez le quotient $f/r$.

#### Solution

Pour II.1 b), posons $g=(B-A')/A$ sur $I$, où $A$ ne s'annule pas. La condition de Q8 équivaut à $f'=gf$. Les expressions de $A$ et de $B$ donnent

$$g(t)=\frac{\alpha-1}{t-a}+\frac{\beta-1}{t-b}$$

La fonction strictement positive et lisse

$$r(t)=(t-a)^{\alpha-1}(b-t)^{\beta-1}$$

vérifie $r'=gr$ par dérivation. Il en résulte que $(f/r)'=0$ sur l'intervalle $I$, donc $f=Cr$ avec $C\neq0$ puisque $f\neq0$. Réciproquement, $(rA)'=r'A+rA'=r(gA+A')=rB$, donc $Cr$ est un multiplicateur d'après II.1 a). **Les multiplicateurs sont exactement les fonctions $Cr$ avec $C\in\mathbb R\setminus\{0\}$.**

> [!METHODE]
> Pour comparer deux solutions d'une équation de la forme $f'=gf$, prenez le quotient par une solution partout non nulle. Cette preuve vaut pour toute solution $f$, même avant d'avoir établi ses propriétés de signe.

### Q10

> [!INDICATION]
> Exprimez la modification de $B$ sous le décalage des paramètres à l'aide de $A'$.

> [!INDICATION]
> Appliquez la caractérisation de Q8 et développez la dérivée de $A^p(fA)$.

#### Solution

Pour II.2 a), le coefficient associé aux paramètres $(\alpha+p,\beta+p)$ est $B+pA'$. Pour $p\geq 1$, la règle du produit et $(fA)'=fB$ donnent

$$(fA^{p+1})'=A^p(fA)'+pA^{p-1}A'(fA)$$

$$(fA^{p+1})'=fA^p(B+pA')$$

La fonction $fA^p$ est lisse sur $I$ et non identiquement nulle, puisque $A$ y est partout non nul. **Par Q8, $fA^p$ est un multiplicateur de $u_{\alpha+p,\beta+p}$.** Le cas $p=0$ est donné par l'hypothèse.

### Q11

> [!INDICATION]
> Itérez Q4 pour identifier l'équation vérifiée par chaque dérivée de $P_n$.

> [!INDICATION]
> Au rang $j$, associez à cette dérivée le multiplicateur des paramètres décalés. Appliquez sa définition, puis dérivez encore $j$ fois pour faire le passage de récurrence.

#### Solution

Pour II.2 b), fixons $n\geq 1$. En itérant Q4, $D^jP_n$ vérifie $E_{n-j}(\alpha+j,\beta+j)$ pour $0\leq j\leq n$. Posons $F_j=fA^j D^jP_n$ et $\mu_j=\lambda_{n-j}(\alpha+j,\beta+j)$ pour ces indices. Pour $0\leq j<n$, la propriété de multiplicateur de $fA^j$ (Q10 pour $j\geq 1$) donne, en l'appliquant à $D^jP_n$,

$$D F_{j+1}=fA^j u_{\alpha+j,\beta+j}(D^jP_n)$$

$$D F_{j+1}=\mu_j F_j$$

Comme $D^0F_0=fP_n$, une récurrence sur $p$ donne

$$\boxed{D^p(fA^p D^pP_n)=\left(\prod_{j=0}^{p-1}\mu_j\right)fP_n}$$

En effet, pour établir la formule au rang $p+1$, on applique $D^p$ à $DF_{p+1}=\mu_p F_p$. Chaque $\mu_j$ est strictement positif pour $j<n$ d'après Q2 aux paramètres décalés. Le facteur de proportionnalité est donc non nul pour $1\leq p\leq n$.

> [!METHODE]
> Une famille auxiliaire indexée est pratique quand plusieurs objets évoluent ensemble. Au rang $j$, les paramètres de l'équation et du multiplicateur doivent coïncider, tandis que le degré du polynôme a baissé de $j$.

### Q12

> [!INDICATION]
> Prenez le dernier rang permis dans la récurrence précédente. Que devient la dernière dérivée d'un polynôme unitaire ? Traitez le rang zéro directement.

#### Solution

Pour II.2 c), appliquons Q11 avec $p=n$ et $f=r$, multiplicateur d'après Q9. Comme $P_n$ est unitaire, $D^nP_n=n!$. Il vient

$$\boxed{D^n(rA^n)=k_n rP_n}$$

Pour $n\geq 1$, on a $k_n=\frac{1}{n!}\prod_{j=0}^{n-1}\mu_j$, strictement positif d'après Q11. Au rang zéro, la même relation vaut avec $P_0=1$ et $k_0=1$.

### Q13

> [!INDICATION]
> Dans Leibniz, répartissez les $n$ dérivations entre la puissance de $t-a$ et celle de $b-t$. Suivez les exposants qui restent après division par $r$.

> [!INDICATION]
> Pour obtenir le coefficient dominant, relevez celui de chaque produit de la base. Cherchez à retrouver la somme des contributions dans la dérivée en $1$ d'un produit de deux puissances.

#### Solution

Pour II.3, on note $(v)_j=\prod_{i=0}^{j-1}(v+i)$ pour $j\geq 0$, avec $(v)_0=1$. Sur $I$,

$$r(t)A(t)^n=(-1)^n(t-a)^{\alpha+n-1}(b-t)^{\beta+n-1}$$

Dans la formule de Leibniz, prenons $q$ dérivations du premier facteur variable et $p$ du second, avec $p+q=n$. Les coefficients des dérivées sont $(\alpha+p)_q$ et $(-1)^p(\beta+q)_p$. Par exemple, les $q$ dérivations du premier facteur abaissent son exposant à $\alpha+n-1-q$. Après division par $(t-a)^{\alpha-1}$, il reste la puissance $(t-a)^p$. Le deuxième facteur fournit de même $(b-t)^q$. Après extraction de $r$, la puissance $(b-t)^q$ devient $(-1)^q(t-b)^q$. Le signe total est positif puisque $n=p+q$. Ainsi,

$$\boxed{D^n(rA^n)(t)=r(t)\sum_{p+q=n}\binom{n}{p}(\alpha+p)_q(\beta+q)_p(t-a)^p(t-b)^q}$$

Dans les sommes, $p$ et $q$ sont des entiers naturels. Les produits $(t-a)^p(t-b)^q$ forment une base de $\mathcal P_{\leq n}$, l'espace des polynômes de degré au plus $n$. En effet, si une combinaison est nulle et possède un coefficient non nul, on choisit le plus petit indice $p$ correspondant. En divisant l'identité par $(t-a)^p$ puis en évaluant en $a$, on obtient le produit de ce coefficient et de $(a-b)^{n-p}$, qui est non nul. Cela contredit l'identité.

Chaque produit est unitaire de degré $n$. Par Q12, le coefficient de $t^n$ dans $D^n(rA^n)/r$ vaut $k_n$. L'expression précédente donne donc

$$k_n=\sum_{p+q=n}\binom{n}{p}(\alpha+p)_q(\beta+q)_p$$

Cette somme est la dérivée d'ordre $n$ en $v=1$ du produit $v^{\alpha+n-1}v^{\beta+n-1}$, obtenue par Leibniz. En dérivant la puissance $v^{s+2n-2}$, dont la dérivée d'ordre $n$ en $v=1$ vaut $(s+2n-2)(s+2n-3)\cdots(s+n-1)$, on trouve

$$\boxed{k_n=(s+n-1)_n}$$

Finalement, l'expression dans la base demandée est

$$\boxed{P_n(t)=\frac{1}{(s+n-1)_n}\sum_{p+q=n}\binom{n}{p}(\alpha+p)_q(\beta+q)_p(t-a)^p(t-b)^q}$$

On peut contrôler les indices au premier degré. La formule ne laisse alors que les produits $t-b$ et $t-a$ et donne

$$k_1=s$$

$$P_1(t)=\frac{\alpha(t-b)+\beta(t-a)}{s}$$

On retrouve la reconstruction de Q5 avec la dérivée constante $y=1$.

> [!PIEGE]
> Gardez la même orientation des facteurs jusqu'à la fin du calcul. En passant de la puissance de $b-t$ à celle de $t-b$, comptez aussi le signe des dérivations appliquées au deuxième facteur.

### Q14

> [!INDICATION]
> Étudiez les deux bornes séparément et comparez à une puissance intégrable. Pour établir que la forme est définie positive, utilisez la continuité et un point où le polynôme est non nul.

#### Solution

Pour II.4 a), le produit proposé est

$$(x\mid y)=\int_a^b r(t)x(t)y(t)\,dt$$

Les polynômes sont bornés sur $[a,b]$. Près de $a$, le facteur $(b-t)^{\beta-1}$ est borné. La puissance restante est intégrable puisque $\alpha-1>-1$. Près de $b$, on utilise de même $\beta-1>-1$. L'intégrale est donc absolument convergente. Elle définit une forme bilinéaire symétrique positive, puisque $r>0$. Si $x$ est non nul, la continuité assure que $rx^2$ est strictement positif sur un sous-intervalle de $I$. Ainsi $(x\mid x)>0$. **La forme est un produit scalaire sur $\mathcal P$.**

### Q15

> [!INDICATION]
> Appliquez la condition de multiplicateur à $r$ et intégrez par parties sur un segment strictement intérieur.

> [!INDICATION]
> Écrivez $rA$ sous forme de produit de puissances pour étudier le terme de bord. Contrôlez aussi la convergence des intégrales avant de passer à la limite.

#### Solution

Pour II.4 b), Q8 et Q9 donnent $r u(x)=(rAx')'$. On intègre par parties sur $[a+\varepsilon,b-\varepsilon]$ pour $0<\varepsilon<(b-a)/2$. Le facteur

$$r(t)A(t)=-(t-a)^\alpha(b-t)^\beta$$

se prolonge continûment par zéro aux deux bornes. Comme $x'$ et $y$ sont bornés, le terme de bord $[rAx'y]_{a+\varepsilon}^{b-\varepsilon}$ tend vers zéro. L'intégrale de $r u(x)y$ converge par Q14, et celle de $rAx'y'$ converge puisque son intégrande se prolonge continûment sur $[a,b]$. En passant à la limite,

$$\boxed{(u(x)\mid y)=-\int_a^b A(t)r(t)x'(t)y'(t)\,dt}$$

Le membre de droite est symétrique en $x$ et $y$. Par symétrie du produit scalaire, on en déduit

$$\boxed{(u(x)\mid y)=(x\mid u(y))}$$

> [!PIEGE]
> Le poids $r$ peut diverger à une borne lorsque le paramètre correspondant est inférieur à $1$. Le terme de bord contient le produit $rA$ et sa limite se calcule avec les exposants de ce produit.

### Q16

> [!INDICATION]
> Évaluez $(u(P_n)\mid P_m)$ en faisant agir l'opérateur d'abord sur $P_n$, puis sur $P_m$ grâce à la symétrie.

#### Solution

Pour II.4 c), les équations de $P_n$ et de $P_m$ et la symétrie de $u$ donnent

$$(\lambda_n-\lambda_m)(P_n\mid P_m)=0$$

En effet, appliquer $u$ au premier argument extrait le facteur $\lambda_n$ et l'appliquer au second extrait $\lambda_m$. C'est la preuve de l'orthogonalité des vecteurs propres associés à deux valeurs propres distinctes d'un endomorphisme symétrique. Pour $n\ne m$, les valeurs propres sont distinctes par Q2. **Les polynômes $P_n$ sont deux à deux orthogonaux.**

### Q17

> [!INDICATION]
> Transférez les dérivées au polynôme test par intégrations par parties successives. Déterminez jusqu'à quel ordre les dérivées du facteur de bord s'annulent aux extrémités.

> [!INDICATION]
> Utilisez le développement de Leibniz pour justifier le degré du quotient avant d'appliquer l'orthogonalité. Pour écarter le quotient nul, essayez un polynôme test de degré $n$.

#### Solution

Pour II.4 d), posons $G_n=rA^n$ sur $I$ et $S_n=D^nG_n/r$. Le développement de Leibniz de Q13 donne $S_n\in\mathcal P_{\leq n}$ directement, indépendamment de Q11 et Q12. Pour $n=0$, on a $S_0=P_0=1$. Il reste à traiter $n\geq 1$.

Fixons $0\leq j<n$. Chaque terme de $D^jG_n$ est un multiple d'un produit de puissances de $t-a$ et $b-t$. Supposons que $i$ dérivations portent sur le premier facteur. Le premier exposant est $\alpha+n-1-i$ et le second est $\beta+n-1-(j-i)$. Ils sont au moins $\alpha+n-1-j$ et $\beta+n-1-j$, donc strictement positifs. Ces minorations doivent être conservées pour chaque ordre $j<n$, car les intégrations par parties font apparaître tous ces ordres aux bornes. Ainsi $D^jG_n$ tend vers zéro aux deux bornes. Pour tout polynôme $y$, on effectue $n$ intégrations par parties sur $[a+\varepsilon,b-\varepsilon]$. Tous les termes de bord tendent vers zéro, les dérivées de $y$ étant bornées. Les intégrandes restants sont intégrables en valeur absolue, puisque $D^nG_n=rS_n$ et $G_n=rA^n$. On obtient

$$(S_n\mid y)=(-1)^n\int_a^b G_n(t)D^ny(t)\,dt$$

Pour $\deg y<n$, on a $D^ny=0$. Par conséquent,

$$\boxed{\left(\frac{D^n(rA^n)}{r}\,\middle|\,y\right)=0}$$

Pour $y(t)=t^n$, la même identité donne

$$(S_n\mid t^n)=n!\int_a^b r(t)\bigl((t-a)(b-t)\bigr)^n\,dt$$

L'intégrande est strictement positif sur $I$, donc $S_n\ne0$. Notons $c$ le coefficient de $t^n$ dans $S_n$. Comme $P_n$ est unitaire, $S_n-cP_n$ est de degré strictement inférieur à $n$. Les polynômes $P_0,\ldots,P_{n-1}$ forment une base de $\mathcal P_{\leq n-1}$ par leurs degrés distincts. Q16 montre donc que $P_n$ est orthogonal à ce sous-espace. Par l'orthogonalité déjà montrée pour $S_n$, la différence $S_n-cP_n$ est orthogonale à elle-même et vaut zéro. Comme $S_n\ne0$, on a $c\ne0$. **On retrouve $D^n(rA^n)=c\,rP_n$ sans calculer le facteur de proportionnalité.**

> [!METHODE]
> Un polynôme de degré au plus $n$ orthogonal à tous les degrés inférieurs appartient à une droite. Pour le comparer au polynôme unitaire qui engendre cette droite, retirez son terme dominant à l'aide d'un multiple de ce dernier, puis utilisez le caractère défini positif du produit scalaire.

## Bilan

Si $\lambda$ appartient à la suite $(\lambda_n)$, l'espace des solutions polynomiales est la droite engendrée par le polynôme unitaire correspondant. Pour toute autre valeur de $\lambda$, seule la solution nulle subsiste. La famille $(P_n)$ est orthogonale pour le poids $r$ et ses degrés successifs en font une base de $\mathcal P$.

- **Analyse des degrés.** Pour un opérateur différentiel qui laisse stables les espaces de polynômes de degré borné, comparez les coefficients dominants pour identifier les valeurs propres possibles. Q1 à Q7 montrent comment compléter ce test par une construction et une preuve d'unicité.
- **Forme dérivée.** La caractérisation du multiplicateur permet d'écrire $r u(x)$ comme la dérivée de $rAx'$. Le lien entre cette écriture et la symétrie de $u$ passe par le contrôle des termes de bord en Q15.
- **Formule de Rodrigues.** Q11 à Q13 l'obtiennent en suivant les paramètres par dérivation. Q17 utilise la caractérisation du polynôme de degré $n$ par son orthogonalité à tous les polynômes de degré inférieur.
- **À revoir.** La formule de Leibniz, le critère d'intégrabilité des puissances près d'une borne, l'intégration par parties pour les intégrales impropres et l'orthogonalité de vecteurs propres sont les outils les plus réutilisables du sujet.

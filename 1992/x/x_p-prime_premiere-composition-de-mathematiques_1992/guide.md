# X P prime — Première composition de mathématiques 1992 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Ce problème de quatre heures suit une même fonction depuis sa construction par une équation différentielle jusqu'à son approximation par des fractions irréductibles. La singularité en zéro intervient deux fois. Elle sélectionne la solution de l'équation, puis elle fournit un point de calcul pour la constante de Q12.

- **Parties I et II, Q1 à Q4.** Étude d'une intégrale à paramètre, résolution d'une équation différentielle et exclusion des solutions rationnelles par le lemme de Gauss.
- **Partie III, Q5 à Q7.** Récurrence polynomiale, contrôle des coefficients et calcul des termes dominants.
- **Partie IV, Q8 à Q10.** Changements de variable dans des intégrales impropres et majoration uniforme sur une demi-droite.
- **Partie V, Q11 à Q13.** Dérivation répétée de l'équation, combinaison de deux expressions consécutives et calcul d'un PGCD.

Q1, Q3, Q7 et Q11 donnent des points d'appui courts. Réserver du temps aux changements de variable de Q2 et Q8 et aux indices de Q5 et Q6. En cas de blocage sur la récurrence, on peut aborder Q8 et le premier calcul de Q9 avec l'intégrale de départ. Chercher chaque question seul, ouvrir une indication en cas de blocage, puis reprendre le calcul avant de lire la solution.

## Partie I

**Rappel de cours.** Si les intégrandes convergent presque partout et sont dominés en valeur absolue par une même fonction intégrable, on peut passer à la limite sous l'intégrale. Pour $y'+ay=b$, le facteur intégrant $\mu$ est choisi de sorte que $\mu'=a\mu$. On peut alors intégrer $(\mu y)'=\mu b$ sur l'intervalle où la forme normalisée est définie.

### Q1

> [!INDICATION]
> En a), dériver la fraction en tenant $t$ fixé. Comparer ensuite le dénominateur à sa valeur en $x=0$.

> [!INDICATION]
> En b), lire le signe de la dérivée sous l'intégrale. Pour la limite, chercher un majorant intégrable commun à tous les $x$.

#### Solution

**a)** Pour $x,t\geq0$, le noyau de l'intégrale qui définit $f$ est

$$\varphi(x,t)=\frac{e^{-t}}{1+xt}$$

$$f(x)=\int_0^{+\infty}\varphi(x,t)\,\mathrm dt$$

Pour $n\geq0$, on dérive $(1+xt)^{-1}$ en gardant $e^{-t}$ constant. À chaque étape, dériver $(1+xt)^{-n-1}$ multiplie par $-(n+1)t$ et augmente de un la puissance du dénominateur. Cela donne

$$\boxed{\frac{\partial^n\varphi}{\partial x^n}(x,t)=(-1)^n n!\frac{t^ne^{-t}}{(1+xt)^{n+1}}}$$

La valeur absolue est majorée par $n!t^ne^{-t}$, qui est intégrable sur $[0,+\infty[$ par décroissance exponentielle à l'infini. Les intégrales demandées convergent donc absolument. Par intégrations par parties successives, le terme de bord en $+\infty$ étant nul à chaque étape, on obtient les moments

$$\int_0^{+\infty}t^ne^{-t}\,\mathrm dt=n!$$

En effet, pour $n\geq1$, l'intégration par parties ramène le moment d'ordre $n$ à $n$ fois celui d'ordre $n-1$. Le moment d'ordre zéro vaut un.

**b)** Par la formule de dérivation sous l'intégrale admise dans l'énoncé, $f'(x)<0$ car la dérivée de l'intégrande est strictement négative pour $t>0$. Ainsi **$f$ est strictement décroissante** sur $[0,+\infty[$. Les moments d'ordres zéro et un donnent

$$\boxed{f(0)=1}$$

$$\boxed{f'(0)=-1}$$

Pour tout $t>0$, $\varphi(x,t)$ tend vers zéro quand $x$ tend vers $+\infty$. En $t=0$, l'intégrande vaut toujours un. Cette exception ponctuelle laisse la limite sous l'intégrale inchangée. Comme $0\leq\varphi(x,t)\leq e^{-t}$, le théorème de convergence dominée donne

$$\boxed{\lim_{x\to+\infty} f(x)=0}$$

### Q2

> [!INDICATION]
> Ramener l'équation à la forme $y'+ay=b$ sur $]0,+\infty[$. Quelle primitive de $a$ donne le facteur intégrant ?

> [!INDICATION]
> Pour retrouver l'intégrale de Q1, inverser la variable de la primitive, puis décaler la borne inférieure jusqu'à zéro.

> [!INDICATION]
> Pour la limite à l'infini, restreindre l'intégrale de $g$ à un intervalle où l'exponentielle est minorée par une constante positive.

#### Solution

**a)** Sur $]0,+\infty[$, on divise $x^2y'+y=x$ par $x^2$ et on multiplie par le facteur intégrant $e^{-1/x}$. On obtient

$$(e^{-1/x}y(x))'=\frac{e^{-1/x}}{x}$$

L'intégrale issue de zéro converge. En effet, sous $s=1/u$, le voisinage de $u=0$ correspond à $s\to+\infty$ et l'intégrande transformé est $e^{-s}/s$. Le point de départ zéro est donc autorisé pour cette primitive impropre. Les solutions sont donc, pour $C\in\mathbb R$,

$$\boxed{y(x)=e^{1/x}\left(C+\int_0^x \frac{e^{-1/u}}{u}\,\mathrm du\right)}$$

Le changement de variable précédent, suivi de $s=t+1/x$, donne

$$e^{1/x}\int_0^x \frac{e^{-1/u}}{u}\,\mathrm du=e^{1/x}\int_{1/x}^{+\infty}\frac{e^{-s}}{s}\,\mathrm ds$$

$$e^{1/x}\int_{1/x}^{+\infty}\frac{e^{-s}}{s}\,\mathrm ds=\int_0^{+\infty}\frac{e^{-t}}{t+1/x}\,\mathrm dt$$

La dernière intégrale vaut $xf(x)$ et tend vers zéro quand $x\to0^+$ puisque $0<f(x)\leq 1$. Comme $e^{1/x}$ tend vers $+\infty$ au même bord, la condition de limite impose $C=0$. **L'unique solution cherchée est $g(x)=xf(x)$.** Cette formule prolonge $g$ en une fonction de classe $\mathcal C^\infty$ sur $[0,+\infty[$, avec les dérivées à droite en zéro.

**b)** Le dénominateur $t+1/x$ est de plus en plus petit près de $t=0$ quand $x$ grandit. Pour quantifier cette contribution, on garde l'intervalle $[0,1]$. On y a $e^{-t}\geq e^{-1}$. L'intégrande étant positif, on en déduit

$$g(x)\geq e^{-1}\int_0^1\frac{\mathrm dt}{t+1/x}$$

$$e^{-1}\int_0^1\frac{\mathrm dt}{t+1/x}=e^{-1}\log(1+x)$$

Par conséquent,

$$\boxed{\lim_{x\to+\infty}g(x)=+\infty}$$

> [!PIEGE]
> La condition en zéro est une condition de limite. Le coefficient de $y'$ s'y annule, si bien que la forme normalisée de l'équation est définie sur l'intervalle ouvert. C'est après avoir trouvé les solutions sur cet intervalle qu'on sélectionne celle dont la limite est nulle.

## Partie II

**Rappel de cours.** Deux polynômes qui coïncident sur un intervalle sont égaux. Le lemme de Gauss donne $Q\mid B$ lorsque $Q\mid BP$ et que $P$ et $Q$ sont premiers entre eux. Dans cette partie, on transforme ainsi une équation entre fonctions en identités de divisibilité.

### Q3

> [!INDICATION]
> Si un polynôme vérifiait l'équation, quel terme porterait la puissance de $X$ la plus élevée ? Traiter à part les constantes.

#### Solution

Si $g$ coïncidait avec un polynôme $P$, l'équation donnerait l'identité $X^2P'+P=X$. Si $P$ est de degré $d\geq1$, le membre de gauche est de degré $d+1$, car le terme dominant de $X^2P'$ ne peut être compensé par $P$. Si $P$ est constant, le membre de gauche est constant. Dans les deux cas, on contredit le degré du membre de droite. **La fonction $g$ n'est pas polynomiale.**

### Q4

> [!INDICATION]
> Calculer la dérivée de $P/Q$, chasser le dénominateur, puis chercher où la coprimalité intervient.

> [!INDICATION]
> Comparer les degrés dans l'identité faisant intervenir $Q'$. Extraire de $Q$ toute la puissance de $X$ qu'il contient avant d'évaluer en zéro.

> [!INDICATION]
> Après avoir déterminé la forme de $Q$, exploiter en zéro l'autre identité, celle qui met en jeu $P$.

#### Solution

**a)** On substitue $P/Q$ dans l'équation et on multiplie par $Q^2$. L'égalité obtenue sur un intervalle où $Q$ ne s'annule pas donne l'identité polynomiale

$$\boxed{(X^2P'+P-XQ)Q=X^2Q'P}$$

Comme $P$ et $Q$ sont premiers entre eux, le lemme de Gauss donne $Q\mid X^2Q'$. Il existe donc $A\in\mathbb R[X]$ tel que

$$\boxed{X^2Q'=AQ}$$

On substitue dans la première identité et on simplifie par $Q$.

$$\boxed{X^2P'+P-XQ=AP}$$

**b)** Posons $d=\deg Q\geq1$. Le degré de $X^2Q'$ est $d+1$ et son coefficient dominant vaut $d$ fois celui de $Q$. Ainsi $\deg A=1$ et le coefficient de $X$ dans $A$ vaut $d$. Écrivons $Q=X^mR$ avec $R(0)\neq0$. Après simplification par $X^m$, l'identité $X^2Q'=AQ$ donne

$$mXR+X^2R'=AR$$

En évaluant en zéro, on obtient $\boxed{A(0)=0}$. Donc $A=dX$.

**c)** On en déduit

$$XR'=(d-m)R$$

En zéro, comme $R(0)\neq0$, on a $d=m$. Le polynôme $R$ est donc constant. Ainsi $\boxed{Q=qX^d}$, avec $q\neq0$. L'identité $X^2P'+P-XQ=AP$ donne alors $P(0)=0$, ce qui contredit la coprimalité de $P$ et $Q$. Le cas d'un dénominateur constant a été exclu en Q3. **La fonction $g$ n'est pas rationnelle.** L'argument algébrique s'applique dès que $g$ coïncide avec un quotient sur un intervalle ouvert non vide de $]0,+\infty[$.

> [!PIEGE]
> L'évaluation immédiate de $X^2Q'=AQ$ en zéro ne renseigne que sur le produit $A(0)Q(0)$. Il faut d'abord retirer la puissance de $X$ qui pourrait annuler $Q(0)$.

## Partie III

**Rappel de cours.** Si $a_j$ est le coefficient de $X^j$ dans $P$, celui de $X^j$ dans $X^2P'$ est $(j-1)a_{j-1}$ pour $j\geq1$. Une récurrence polynomiale peut donc se lire soit coefficient par coefficient, soit au seul degré qui intéresse la question.

### Q5

> [!INDICATION]
> Partir de l'expression de $g'$ donnée par l'équation. Au rang suivant, dériver la formule et remplacer de nouveau $g'$ par cette expression.

> [!INDICATION]
> Pour l'unicité, soustraire les deux représentations supposées. Si leurs coefficients de $g$ diffèrent, que devient $g$ sur un intervalle où cette différence ne s'annule pas ?

#### Solution

La relation à établir est, sur $]0,+\infty[$,

$$g^{(k+1)}(x)=(-1)^{k+1}\frac{M_k(x)g(x)-xN_k(x)}{x^{2k+2}}$$

L'équation différentielle fournit le rang zéro, avec $M_0=1$ et $N_0=1$. Pour $k\geq1$, au rang $k-1$ on part de

$$(-1)^k g^{(k)}(x)=\frac{M_{k-1}(x)}{x^{2k}}g(x)-\frac{N_{k-1}(x)}{x^{2k-1}}$$

On dérive cette égalité. Les dérivées de $x^{-2k}$ et $x^{-(2k-1)}$ apportent les facteurs $-2k$ et $-(2k-1)$. Le terme issu de la dérivation de $g$ se récrit

$$\frac{M_{k-1}(x)}{x^{2k}}g'(x)=\frac{M_{k-1}(x)}{x^{2k+1}}-\frac{M_{k-1}(x)}{x^{2k+2}}g(x)$$

En regroupant les termes qui multiplient $g(x)$ et les autres, puis en tenant compte du passage de $(-1)^k$ à $(-1)^{k+1}$, on trouve

$$\boxed{M_k=(1+2kX)M_{k-1}-X^2M'_{k-1}}$$

$$\boxed{N_k=M_{k-1}+(2k-1)XN_{k-1}-X^2N'_{k-1}}$$

Ces formules définissent par récurrence deux polynômes au rang $k$ et établissent l'existence. Si deux couples conviennent au même rang, leurs différences vérifient $\Delta M(x)g(x)=x\Delta N(x)$. Si $\Delta M$ est non nul, cette égalité exprime $g$ comme un quotient sur un intervalle où $\Delta M$ ne s'annule pas, ce que Q4 exclut. Ainsi $\Delta M=0$, puis $\Delta N=0$. **Le couple est unique.**

> [!METHODE]
> La relation différentielle permet de réécrire chaque dérivée dans la famille formée par $g$ et la fonction constante $1$, avec des coefficients rationnels. Pour prouver l'unicité d'une telle écriture, une relation linéaire non triviale fournirait directement une expression rationnelle de $g$.

### Q6

> [!INDICATION]
> Extraire le coefficient de $X^j$ dans la première récurrence de Q5. Seuls deux indices du rang précédent interviennent.

> [!INDICATION]
> Diviser la récurrence à vérifier par le coefficient proposé au rang $k$. Pour la dérivée, décaler l'indice d'un cran et comparer avec le rang précédent.

#### Solution

Notons $a_{k,j}$ le coefficient de $X^j$ dans $M_k$. La récurrence de Q5 montre que $\deg M_k\leq k$ et, avec des coefficients nuls hors de leur plage,

$$a_{k,j}=a_{k-1,j}+(2k+1-j)a_{k-1,j-1}$$

Pour $0\leq j\leq k$, posons

$$b_{k,j}=\frac{k!(k+1)!}{(k+1-j)!(k-j)!j!}$$

Dans la récurrence des coefficients, le facteur $2k+1-j$ vient de la différence entre $2k$ pour $2kXM_{k-1}$ et $j-1$ pour $X^2M'_{k-1}$. Le rang zéro donne $b_{0,0}=1$. Pour $k\geq1$, les quotients de coefficients, avec la même convention de nullité hors plage, valent

$$\frac{b_{k-1,j}}{b_{k,j}}=\frac{(k+1-j)(k-j)}{k(k+1)}$$

$$\frac{b_{k-1,j-1}}{b_{k,j}}=\frac{j}{k(k+1)}$$

Or $(k+1-j)(k-j)+(2k+1-j)j=k(k+1)$. Cette vérification couvre les bords. Pour $j=0$, le second quotient s'annule, et pour $j=k$, c'est le premier. Les coefficients proposés vérifient donc la récurrence et la condition initiale, d'où

$$\boxed{M_k(X)=\sum_{j=0}^k\frac{k!(k+1)!}{(k+1-j)!(k-j)!j!}X^j}$$

De plus, le second quotient donne $j b_{k,j}=k(k+1)b_{k-1,j-1}$ pour $1\leq j\leq k$. En dérivant terme à terme, on obtient

$$\boxed{M'_k=k(k+1)M_{k-1}}$$

En particulier, $M_k(0)=1$ et le coefficient dominant de $M_k$ est $(k+1)!$.

### Q7

> [!INDICATION]
> Isoler dans la récurrence de $N_k$ les termes susceptibles de fournir une puissance $X^k$. Vérifier que leurs contributions dominantes ne s'annulent pas.

#### Solution

Le résultat vaut au rang zéro puisque $N_0=1$. Si $N_{k-1}$ est de degré $k-1$ et de coefficient dominant $b$, les termes $(2k-1)XN_{k-1}$ et $-X^2N'_{k-1}$ apportent ensemble $kb$ au coefficient de $X^k$. Le terme $M_{k-1}$ est de degré $k-1$, et aucun terme n'a un degré supérieur à $k$. Comme $kb\neq0$, le degré augmente d'une unité. Le coefficient dominant est multiplié par $k$ à partir de la valeur initiale $1$. On en déduit

$$\boxed{\deg N_k=k}$$

**Le terme dominant de $N_k$ est $k!X^k$.**

## Partie IV

**Rappel de cours.** L'inégalité $|u_k(x)|\leq \varepsilon_k$ pour tout $x$ du domaine donne la convergence uniforme vers zéro si $\varepsilon_k\to0$. Sur une demi-droite, chercher une majoration commune à tous les $x$, en choisissant au besoin une nouvelle variable dans l'intégrale.

### Q8

> [!INDICATION]
> Pour la convergence de l'intégrale, chercher un majorant valable même au bord $x=0$.

> [!INDICATION]
> Dans l'intégrale b), écrire le quotient comme une puissance de $t/(1+t)$ multipliée par le facteur qui apparaît en dérivant cette fraction.

> [!INDICATION]
> Dans c), absorber le produit $xt$ dans la variable d'intégration. Identifier ensuite l'intégrale de b) en majorant le facteur exponentiel.

#### Solution

**a)** Pour $k\geq0$ et $x,t\geq0$, l'intégrande est positif et vérifie

$$\frac{t^ke^{-t}}{(1+xt)^{k+2}}\leq t^ke^{-t}$$

Le majorant est intégrable d'après Q1. **L'intégrale suivante converge.**

$$G_k(x)=\int_0^{+\infty}\frac{t^ke^{-t}}{(1+xt)^{k+2}}\,\mathrm dt$$

La même domination donne la continuité de $G_k$ sur $[0,+\infty[$, et $G_k(0)=k!$.

**b)** Le changement de variable $u=t/(1+t)$ fait croître $u$ de zéro à un. Comme $\mathrm du=\mathrm dt/(1+t)^2$, on a

$$\int_0^{+\infty}\frac{t^k}{(1+t)^{k+2}}\,\mathrm dt=\int_0^1 u^k\,\mathrm du$$

$$\boxed{\int_0^{+\infty}\frac{t^k}{(1+t)^{k+2}}\,\mathrm dt=\frac1{k+1}}$$

**c)** Pour $x>0$, le changement de variable $u=xt$ donne

$$x^{k+1}G_k(x)=\int_0^{+\infty}\frac{u^ke^{-u/x}}{(1+u)^{k+2}}\,\mathrm du$$

Le facteur $x^{k+1}$ compense exactement le facteur du changement de variable, et toute la dépendance en $x$ se retrouve dans l'exponentielle. En majorant $e^{-u/x}$ par $1$, on peut utiliser b). La borne suivante vaut aussi en $x=0$ où le produit s'annule.

$$\boxed{x^{k+1}G_k(x)\leq\frac1{k+1}}$$

Le produit est positif, donc **la convergence vers zéro est uniforme sur $[0,+\infty[$.**

> [!PIEGE]
> Le majorant $t^ke^{-t}$ suffit à définir $G_k$ pour chaque $k$. Une fois multiplié par $x^{k+1}$, il ne fournit aucune borne uniforme en $x$. Le changement de variable traite ce facteur avant la majoration.

### Q9

> [!INDICATION]
> Dériver $xf(x)$ par Leibniz et mettre les deux intégrandes au même dénominateur.

> [!INDICATION]
> Comparer ensuite la dérivée d'ordre $k+1$ obtenue avec sa représentation de Q5. Prolonger l'identité en zéro par continuité.

#### Solution

D'après $g=xf$, la formule de Leibniz donne $g^{(k)}(x)=xf^{(k)}(x)+kf^{(k-1)}(x)$ pour $k\geq1$. Seuls deux termes subsistent car les dérivées de $x$ d'ordre au moins deux sont nulles. Par Q1, les signes des deux intégrandes sont opposés. En mettant le facteur $(1+xt)^{k+1}$ au dénominateur, on obtient

$$g^{(k)}(x)=(-1)^{k-1}k!\int_0^{+\infty}\frac{t^{k-1}e^{-t}\bigl((1+xt)-xt\bigr)}{(1+xt)^{k+1}}\,\mathrm dt$$

$$\boxed{g^{(k)}(x)=(-1)^{k-1}k!G_{k-1}(x)}$$

Pour $x>0$, la relation de Q5, dans laquelle $g(x)=xf(x)$, donne

$$N_k(x)-M_k(x)f(x)=(-1)^k x^{2k+1}g^{(k+1)}(x)$$

La première formule, appliquée au rang $k+1$, fournit alors

$$\boxed{N_k(x)-M_k(x)f(x)=(k+1)!x^{2k+1}G_k(x)}$$

Les deux membres étant continus en zéro, la seconde égalité s'y prolonge. Elle vaut aussi pour $k=0$.

### Q10

> [!INDICATION]
> Diviser l'identité de Q9 par $M_k(x)$. Quel terme de $M_k$ suffit à donner un minorant pour $x>0$ ?

> [!INDICATION]
> Comparer la puissance restante de $x$ à celle de Q8c et examiner séparément la valeur en zéro.

#### Solution

Tous les coefficients de $M_k$ sont positifs, donc $M_k(x)>0$ sur $[0,+\infty[$ et $M_k(x)\geq(k+1)!x^k$ pour $x>0$. Par Q9, l'écart est positif et vérifie, pour $x>0$,

$$\frac{N_k(x)}{M_k(x)}-f(x)\leq x^{k+1}G_k(x)$$

En zéro, l'écart est nul par Q9. Avec Q8, on obtient

$$\boxed{\sup_{x\geq0}\left|\frac{N_k(x)}{M_k(x)}-f(x)\right|\leq\frac1{k+1}}$$

**La suite $N_k/M_k$ converge uniformément vers $f$ sur $[0,+\infty[$.**

La borne est atteinte au sens du supremum. À $k$ fixé, Q6 et Q7 donnent les coefficients dominants du numérateur et du dénominateur, de mêmes degrés. Ainsi

$$\lim_{x\to+\infty}\frac{N_k(x)}{M_k(x)}=\frac{k!}{(k+1)!}$$

Comme $f(x)\to0$ par Q1, l'écart tend vers $1/(k+1)$, ce qui confirme que le supremum vaut exactement $1/(k+1)$.

## Partie V

**Rappel de cours.** La formule de Leibniz donne la dérivée d'ordre $m$ d'un produit en pondérant les termes par $\binom mj$. Si l'un des facteurs est polynomial, la somme se réduit aux dérivées d'ordre inférieur ou égal à son degré. En algèbre, tout diviseur commun de deux polynômes divise aussi chacune de leurs combinaisons polynomiales.

### Q11

> [!INDICATION]
> Choisir le nombre de dérivations qui fait apparaître $g^{(k+2)}$. Dans le produit, repérer les seuls ordres de dérivation utiles de $x^2$.

#### Solution

Pour $k\geq1$, on dérive $k+1$ fois l'équation $x^2g'+g=x$. Dans le terme produit, seules les dérivées d'ordre zéro, un et deux de $x^2$ subsistent par la formule de Leibniz. Le coefficient devant $xg^{(k+1)}$ vaut $2\binom{k+1}{1}$ et celui devant $g^{(k)}$ vaut $2\binom{k+1}{2}$. Le membre de droite s'annule, d'où

$$x^2g^{(k+2)}(x)+\bigl(1+2(k+1)x\bigr)g^{(k+1)}(x)+k(k+1)g^{(k)}(x)=0$$

$$\boxed{\alpha_k=k(k+1)}$$

$$\boxed{\beta_k=2(k+1)}$$

### Q12

> [!INDICATION]
> Exprimer chacun des $N_j$ par Q5. Les contributions en $f$ sont communes aux deux produits du numérateur.

> [!INDICATION]
> Dériver l'expression obtenue, puis utiliser Q11 pour éliminer la dérivée d'ordre le plus élevé. Relier les coefficients restants à Q5 et Q6.

> [!INDICATION]
> Pour trouver la constante, exploiter les valeurs en zéro de $M_k$ et des dérivées de $g$.

#### Solution

Pour $k\geq1$, on considère

$$H(x)=\frac{N_{k-1}(x)M_k(x)-M_{k-1}(x)N_k(x)}{x^{2k-1}}$$

D'après Q5 et $g(x)=xf(x)$, pour $j\geq0$ et $x>0$,

$$N_j(x)=M_j(x)f(x)+(-1)^j x^{2j+1}g^{(j+1)}(x)$$

En substituant cette expression pour $j=k-1$ et $j=k$, les termes en $f$ s'éliminent.

$$H(x)=(-1)^{k-1}\bigl(M_k(x)g^{(k)}(x)+x^2M_{k-1}(x)g^{(k+1)}(x)\bigr)$$

Le facteur $x^2$ vient de la différence entre les exposants $2k+1$ et $2k-1$. En dérivant, on obtient, les fonctions du membre de droite étant évaluées en $x$,

$$(-1)^{k-1}H'=M'_kg^{(k)}+\bigl(M_k+2xM_{k-1}+x^2M'_{k-1}\bigr)g^{(k+1)}+x^2M_{k-1}g^{(k+2)}$$

On élimine $x^2g^{(k+2)}$ par Q11. À un facteur $(-1)^{k-1}$ près, le coefficient de $g^{(k)}$ est $M'_k-k(k+1)M_{k-1}$, nul d'après Q6. Celui de $g^{(k+1)}$ est $M_k-(1+2kx)M_{k-1}+x^2M'_{k-1}$, nul d'après Q5. Ainsi $H$ est constante sur $]0,+\infty[$.

Lorsque $x\to0^+$, le terme contenant $x^2$ tend vers zéro, car $g^{(k+1)}$ se prolonge continûment en zéro. On a $M_k(0)=1$ et, par Q8 et Q9, $g^{(k)}(0)=(-1)^{k-1}k!(k-1)!$. Il vient

$$\boxed{H(x)=k!(k-1)!}$$

On peut aussi calculer cette constante en prenant le coefficient de $X^{2k-1}$ dans le numérateur polynomial de $H$. Les termes dominants de Q6 et Q7 donnent la différence $(k-1)!(k+1)!-(k!)^2$, qui vaut $k!(k-1)!$.

### Q13

> [!INDICATION]
> Un diviseur commun divise le numérateur de $H$. Quels facteurs irréductibles ce polynôme peut-il avoir, et que dit $M_k(0)$ ?

#### Solution

Pour $k\geq1$, l'identité de Q12 vaut dans $\mathbb R[X]$, car elle vaut en tout $x>0$.

$$N_{k-1}M_k-M_{k-1}N_k=k!(k-1)!X^{2k-1}$$

Tout diviseur commun de $M_k$ et $N_k$ divise ce monôme. Comme $M_k(0)=1$, le polynôme $X$ ne divise pas $M_k$. Tout diviseur commun est donc constant. Le cas $k=0$ résulte de $M_0=N_0=1$. **Pour tout $k\geq0$, le PGCD unitaire de $M_k$ et $N_k$ vaut $1$.**

> [!METHODE]
> Pour prouver l'irréductibilité d'une fraction, chercher une combinaison du numérateur et du dénominateur dont les facteurs sont faciles à identifier. Ensuite, une évaluation peut suffire à éliminer ces facteurs.

## Bilan

La condition en zéro sélectionne la solution $g=xf$. La représentation intégrale fournit ses dérivées, et l'équation différentielle les exprime au moyen de polynômes. En comparant ces deux écritures, on obtient un reste dont la taille se contrôle uniformément par un changement d'échelle dans l'intégrale. Le signe du reste indique en plus de quel côté les fractions $N_k/M_k$ approchent $f$.

Trois raisonnements se réutilisent dans d'autres sujets.

- **Équation différentielle à un bord singulier.** Résoudre sur l'intervalle où le facteur intégrant est défini, puis imposer le comportement au bord à la famille complète des solutions.
- **Approximation uniforme.** Transformer le reste pour placer le paramètre dans un facteur borné et faire apparaître une intégrale indépendante de ce paramètre.
- **Divisibilité.** Exploiter une identité entre deux rangs consécutifs pour ramener la recherche de facteurs communs à ceux d'un monôme.

Les calculs les plus formateurs à refaire sont l'extraction des coefficients de Q6 et les deux annulations dans la dérivée de $H$ en Q12.

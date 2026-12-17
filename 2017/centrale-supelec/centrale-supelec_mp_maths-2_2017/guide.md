# Centrale-Supélec MP — Maths 2 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Comment reconnaître, en ne connaissant que les probabilités $\mathbb P(X=k)$, que $X$ a la loi d'une somme de variables indépendantes ? Le problème fait utiliser deux fois la même idée : la fonction génératrice transforme la somme indépendante en produit. Pour **deux** termes, on étudie les facteurs possibles ; pour **un nombre arbitraire de termes de même loi**, on étudie ce qui arrive au logarithme de la génératrice quand on le divise par ce nombre.

- **Partie I, Q1 à Q13.** Les exemples binomiaux et la division euclidienne sont accessibles d'emblée. Le cas d'une uniforme de cardinal premier demande davantage d'algèbre : racines de l'unité, symétrie des coefficients et récurrence.
- **Partie II, Q14 à Q29.** Une estimation de variance élimine les lois bornées non constantes. Les lois de Poisson fournissent ensuite les exemples fondamentaux. Le passage d'une somme finie à une série repose sur une estimation de probabilité, pas sur un calcul de moyenne.
- **Partie III, Q30 à Q49.** Une récurrence construit les coefficients d'une série auxiliaire. Deux points demandent du soin : le domaine sur lequel on identifie cette série à un logarithme, puis la preuve que ses coefficients sont positifs ou nuls dans le cas infiniment divisible.

**Organisation possible des quatre heures.** Réserver environ 55 minutes à la partie I, 70 minutes à la partie II, 100 minutes à la partie III et 15 minutes à la relecture. Un blocage sur les polynômes de I.B.2 n'empêche pas de commencer II.A. En partie III, la récurrence de III.A.1 sert jusqu'à la fin : il est utile de la conserver avec les notations $p_k$ et $p_0$. Les calculatrices sont autorisées, mais aucune approximation n'est nécessaire.

## Partie I — Variables aléatoires entières décomposables

La décomposition est une **égalité de lois**. On peut construire les termes de la somme sur un autre espace probabilisé que celui de $X$. En revanche, les deux termes construits doivent être indépendants et prendre leurs valeurs dans $\mathbb N$.

## I.A — Premiers exemples

### Q1
> [!INDICATION]
> Chercher où, dans la fonction génératrice, se lit la probabilité d'une valeur isolée. Quel théorème sur les séries entières permet de la retrouver à partir de la fonction ?

#### Solution

**I.A.1)** Notons $p_k=\mathbb P(X=k)$. La série des $p_k$ a pour somme $1$. La série entière de $G_X$ est donc absolument convergente sur $[-1,1]$, et dérivable à tout ordre au voisinage de zéro. Son coefficient de degré $k$ est donné par

$$p_k=\frac{G_X^{(k)}(0)}{k!}.$$

Deux fonctions génératrices égales donnent ainsi la même probabilité en chaque entier. Dans l'autre sens, deux lois égales ont terme à terme la même série, ce qui donne l'égalité des fonctions, y compris de leurs domaines de convergence. **Il y a équivalence.**

> [!METHODE]
> Pour identifier deux lois sur $\mathbb N$, l'égalité des génératrices sur un intervalle ouvert contenant zéro suffit. Il n'est pas nécessaire de calculer explicitement leurs dérivées successives.

### Q2
> [!INDICATION]
> Décomposer l'événement « la somme vaut $k$ » suivant la valeur du premier terme. Reconnaître ensuite une opération sur les séries entières.

#### Solution

**I.A.2)** Si la somme vaut $k$, les couples de valeurs possibles sont les $(j,k-j)$ pour $0\le j\le k$. Les événements correspondants sont disjoints. C'est au moment de calculer la probabilité de chaque couple qu'intervient l'indépendance :

$$\mathbb P(X=k)=\sum_{j=0}^{k}\mathbb P(Y=j)\mathbb P(Z=k-j).$$

La somme de droite est précisément le coefficient de degré $k$ du produit des deux génératrices. La convergence absolue sur $[-1,1]$ justifie le produit de Cauchy sur cet intervalle. On obtient

$$\boxed{G_X=G_YG_Z\quad\text{sur }[-1,1].}$$

La formule vaut aussi partout où les deux séries facteurs convergent absolument.

### Q3
> [!INDICATION]
> Interpréter la binomiale comme un comptage de succès. Pour la réciproque, examiner quelles valeurs une somme de deux termes indépendants non constants peut atteindre avec probabilité positive.

#### Solution

**I.A.3)** Si $n\ge2$, séparons le premier des $n$ essais de Bernoulli indépendants des $n-1$ autres. Le premier indicateur et le nombre de succès restant sont indépendants. Ils suivent les lois $\mathcal B(1,p)$ et $\mathcal B(n-1,p)$ et leur somme suit la loi voulue. Chaque terme est non constant puisque succès et échec ont tous deux une probabilité non nulle.

Pour $n=1$, supposons qu'une décomposition non triviale existe. Si un entier aléatoire positif ou nul n'est pas presque sûrement constant, il ne peut en particulier être nul presque sûrement. Les événements $\{Y\ge1\}$ et $\{Z\ge1\}$ auraient donc des probabilités positives. Leur intersection aussi, par indépendance. Or, sur cette intersection, la somme dépasse la plus grande valeur possible d'une variable de Bernoulli. **La binomiale de l'énoncé est décomposable exactement pour $n\ge2$.**

### Q4
> [!INDICATION]
> Commencer par le terme constant du produit. Que peut-on ensuite déduire d'un coefficient nul du produit, en l'absence de coefficients négatifs ?

#### Solution

**I.A.4) a)** Écrivons $u_j,v_j$ pour les coefficients, avec la valeur zéro pour les indices au-delà du degré. De $u_0v_0=1$, on tire $u_0>0$ et $v_0>0$. Le coefficient de degré $2$ de $UV$ est nul ; il contient notamment $u_2v_0$ et $u_0v_2$. Tous ses termes sont positifs ou nuls, donc $u_2=v_2=0$. L'examen du degré $3$ donne de même $u_3=v_3=0$.

Si les deux facteurs étaient non constants, la somme de leurs degrés étant $4$, chacun serait de degré au plus $3$. Avec les annulations précédentes, chacun serait alors de degré au plus $1$. Cela ne permet pas d'obtenir le terme $T^4$. **Un des facteurs est donc constant.**

> [!METHODE]
> Dans un produit à coefficients positifs ou nuls, l'absence d'un monôme interdit chacune des façons de le former. Ce raisonnement serait faux si des termes pouvaient se compenser.

### Q5
> [!INDICATION]
> Lire le polynôme proposé comme la génératrice du carré. Retrouver les valeurs et les probabilités de la variable avant élévation au carré.

#### Solution

**I.A.4) b)** Comme $A(1)=4$, le polynôme $A/4$ est normalisé. Les exposants présents sont $0,1,4$, carrés de $0,1,2$. Les probabilités lues dans cet ordre sont $1/4,1/2,1/4$. Avant élévation au carré, on reconnaît donc la loi $\mathcal B(2,1/2)$. Prenons $X$ de cette loi : elle est décomposable et $G_{X^2}=A/4$.

Il reste à vérifier que l'argument sur les **polynômes** s'applique à toute décomposition hypothétique $X^2\sim Y+Z$. Comme les deux termes sont positifs ou nuls et que leur somme ne dépasse presque sûrement pas $4$, chacun a un support de loi fini. Les génératrices sont donc bien des polynômes. L'égalité $A=(4G_Y)G_Z$ impose, par Q4, que $G_Y$ ou $G_Z$ soit constante. Une telle génératrice vaut $1$ en tout point, car elle vaut $1$ en $1$. Elle correspond à la loi concentrée en zéro. **Le carré n'a pas de décomposition non triviale.**

## I.B — Variables uniformes

**I.B.1) Variables uniformes décomposables**

### Q6
> [!INDICATION]
> L'égalité demandée doit valoir pour chaque issue, pas seulement en loi. Appliquer à la valeur observée de $X$ une opération déterministe sur les entiers.

#### Solution

**I.B.1) a)** Pour chaque $\omega$, la division euclidienne de $X(\omega)$ par $a>0$ donne un unique quotient entier et un unique reste entre $0$ et $a-1$. Autrement dit, il faut et il suffit de poser

$$\begin{aligned}
Q&=\lfloor X/a\rfloor,\\
R&=X-a\lfloor X/a\rfloor.
\end{aligned}$$

Les deux applications ainsi construites sont mesurables : elles sont des fonctions d'une variable discrète. Elles vérifient l'égalité sur l'espace initial $\Omega$ et la condition sur le reste pour tout $\omega$. **Le couple est unique**, sans modification sur un ensemble négligeable à envisager pour la division.

### Q7
> [!INDICATION]
> À un couple quotient-reste admissible, combien de valeurs de $X$ correspondent ? Pour les marginales, sommer la loi conjointe suivant une ligne ou une colonne.

#### Solution

**I.B.1) b)** Dans $\{0,\ldots,ab-1\}$, le quotient varie de $0$ à $b-1$ et le reste de $0$ à $a-1$. Chaque couple $(q,r)$ de ce rectangle représente un seul entier, $aq+r$. Il en résulte

$$\mathbb P(Q=q,R=r)=
\begin{cases}
1/(ab)&\text{si }0\le q<b,\ 0\le r<a,\\
0&\text{sinon}
\end{cases}$$

pour $q,r$ entiers. Pour chaque $q$ admissible, il y a $a$ restes possibles : la masse marginale en $q$ vaut $a/(ab)=1/b$. Pour chaque $r$ admissible, il y a $b$ quotients possibles : la masse en $r$ vaut $1/a$. **Les deux marginales sont uniformes**, sur $\{0,\ldots,b-1\}$ pour $Q$ et sur $\{0,\ldots,a-1\}$ pour $R$.

### Q8
> [!INDICATION]
> Vérifier l'indépendance à l'aide des masses obtenues. Identifier les deux variables qui figurent effectivement dans la somme.

#### Solution

**I.B.1) c)** Pour chaque couple admissible, la masse $1/(ab)$ est le produit des masses marginales ; l'égalité est aussi vraie hors du rectangle, où les deux côtés sont nuls. D'où l'indépendance de $Q$ et $R$. Une fonction de $Q$, en particulier $aQ$, reste indépendante de $R$. Chacune des variables $aQ$ et $R$ prend au moins deux valeurs de probabilité positive. L'identité de division est donc une décomposition non triviale.

Les valeurs de $aQ$ progressent de $a$ en $a$, ce qui explique les puissances espacées dans le premier facteur :

$$\boxed{G_X(t)=\left(\frac{1+t^a+\cdots+t^{a(b-1)}}b\right)\left(\frac{1+t+\cdots+t^{a-1}}a\right).}$$

Chaque puissance de $0$ à $ab-1$ apparaît une fois dans le produit des numérateurs : on retrouve l'unicité du quotient et du reste.

**I.B.2) Variables uniformes non décomposables**

### Q9
> [!INDICATION]
> Partir d'une décomposition en variables aléatoires. Passer aux polynômes, puis distinguer deux normalisations : valeur $1$ au point $1$, ou coefficient dominant égal à $1$.

#### Solution

**I.B.2) a)** Les termes $Y,Z$ d'une décomposition sont positifs ou nuls. Puisque $Y+Z$ est presque sûrement majorée par $n-1$, les lois des termes sont à support dans $\{0,\ldots,n-1\}$. Ainsi $G_Y,G_Z$ sont des polynômes et

$$G_Y(T)G_Z(T)=\frac{1+T+\cdots+T^{n-1}}n.$$

Si $\alpha,\beta$ sont les coefficients dominants respectifs, leur produit vaut $1/n$. En divisant chaque facteur par son propre coefficient dominant, on obtient les deux polynômes unitaires $U,V$ de la question, sans changer les degrés ni les signes des coefficients. Si le résultat annoncé sur ces polynômes est établi, une génératrice est constante. Alors la variable correspondante est nulle presque sûrement. **Cela exclut une décomposition non triviale.**

> [!PIEGE]
> Les facteurs envisagés sont à coefficients **réels** positifs ou nuls. Une propriété d'irréductibilité sur les rationnels ne répondrait pas à elle seule à la question.

### Q10
> [!INDICATION]
> Localiser dans le plan complexe les racines du produit en le multipliant par $T-1$.

> [!INDICATION]
> Pour un facteur réel, comparer ses racines à leurs inverses. Pour conclure à une égalité de polynômes, contrôler aussi le coefficient dominant du polynôme réciproque.

#### Solution

**I.B.2) b)** Multiplier le produit par $T-1$ donne $T^n-1$. Les racines du produit sont donc simples, de module $1$ et distinctes de $1$. Chaque racine de $U$ est l'une d'elles. Le terme constant d'un polynôme unitaire est, au signe près, le produit de ses racines. Ici son module vaut $1$ et son signe est positif, donc $U(0)=1$.

Le polynôme obtenu en renversant les coefficients de $U$ est $T^rU(1/T)$. Il est de degré $r$ et unitaire puisque $U(0)=1$. Ses racines sont les $1/z$ pour $z$ racine de $U$. Or, sur le cercle unité, $1/z=\overline z$ ; et les racines d'un polynôme réel sont stables par conjugaison. Les deux polynômes unitaires ont donc les mêmes racines avec les mêmes multiplicités. En répétant la preuve pour $V$, on trouve

$$\begin{aligned}
U(T)&=T^rU(1/T),\\
V(T)&=T^sV(1/T).
\end{aligned}$$

Ce sont des identités polynomiales : la notation avec $1/T$ ne pose plus de problème en zéro après développement.

### Q11
> [!INDICATION]
> Chercher un coefficient du produit qui contient déjà une contribution égale à $1$ provenant du terme dominant de $U$. Utiliser ensuite la symétrie établie en Q10.

#### Solution

**I.B.2) c)** Convenons que les coefficients extrêmes sont $u_0=u_r=1$ et $v_0=v_s=1$. Regardons le coefficient de degré $r$ ; comme $r\le s$, tous les indices de $V$ de $0$ à $r$ sont disponibles. Ce coefficient est

$$u_rv_0+\sum_{k=1}^{r}u_{r-k}v_k=1.$$

Le produit $u_rv_0$ vaut déjà $1$. Il ne reste qu'une somme nulle de termes positifs ou nuls, donc chacun est nul. Le point de Q10 est que l'indice $r-k$ dans $U$ peut être remplacé par $k$. Cela donne

$$\boxed{u_kv_k=0\qquad(1\le k\le r).}$$

### Q12
> [!INDICATION]
> Dans le coefficient de degré $k$, isoler les deux coefficients encore inconnus au rang $k$. Que sait-on de tous les autres termes si l'on raisonne par récurrence forte ?

#### Solution

**I.B.2) d)** Pour $1\le k\le r$, le coefficient de degré $k$ de $UV$ s'écrit

$$u_k+v_k+\sum_{j=1}^{k-1}u_jv_{k-j}=1.$$

Au rang $1$, la somme intérieure est vide. Aux rangs suivants, si tous les coefficients déjà examinés valent $0$ ou $1$, la somme intérieure est un entier positif ou nul. Par conséquent, $u_k+v_k$ est aussi un entier, et il est compris entre $0$ et $1$. S'il vaut $0$, les deux coefficients sont nuls. S'il vaut $1$, Q11 impose que l'un des deux soit nul et donc que l'autre vaille $1$. Ceci initialise et propage la récurrence. **Tous les coefficients demandés sont dans $\{0,1\}$.**

> [!PIEGE]
> La seule égalité $u_k+v_k=1$ ne suffirait pas pour deux réels positifs ou nuls. L'interdiction d'avoir simultanément $u_k>0$ et $v_k>0$ est indispensable.

### Q13
> [!INDICATION]
> Continuer la comparaison des coefficients lorsque le degré de $U$ est dépassé. Puis choisir une valeur de $T$ pour laquelle le produit fait intervenir la primalité de $n$.

#### Solution

**I.B.2) e)** Pour $r<k\le s$, le seul terme nouveau au degré $k$ est $v_k$, car $U$ ne possède plus de coefficient à ce degré. On lit

$$v_k=1-\sum_{j=1}^{r}u_jv_{k-j}.$$

Les indices $k-j$ sont plus petits que $k$. À partir des valeurs connues jusqu'à $r$, une récurrence donne un entier à droite à chaque étape. Cet entier ne dépasse pas $1$ et ne peut être négatif puisque c'est un coefficient de $V$. Ainsi $V$ entier a ses coefficients dans $\{0,1\}$, tout comme $U$.

Évaluons en $1$. Les nombres $U(1)$ et $V(1)$ comptent les coefficients non nuls de chaque facteur. Si les deux degrés sont strictement positifs, chacun a au moins deux coefficients non nuls : le terme constant et le terme dominant. Or

$$n=U(1)V(1).$$

Cette factorisation entière contredit la primalité. Un facteur est donc constant, et Q9 conclut. **Combinées, les deux études donnent : uniforme décomposable si et seulement si le cardinal $n\ge2$ est composé.**

## Partie II — Variables infiniment divisibles : exemples

Cette fois, pour **chaque** $m$, il faut $m$ termes de **même loi**. Cette loi peut changer avec $m$. Autre changement par rapport à la partie I : les termes sont a priori des variables réelles discrètes, même lorsque la somme suit une loi entière.

## II.A — Variables bornées

### Q14
> [!INDICATION]
> Répartir une quantité déterministe entre les $m$ termes ; vérifier que l'indépendance a bien un sens pour des constantes.

#### Solution

**II.A.1)** Pour $m\ge1$, posons $X_{m,i}=a/m$ pour chaque $i$. Les lois sont identiques. Ces variables sont indépendantes : une condition portant sur l'une d'elles a pour probabilité $0$ ou $1$, et la probabilité d'une intersection de telles conditions est le produit des probabilités. La somme est identiquement égale à $a$. **La définition est satisfaite à tout ordre.**

### Q15
> [!INDICATION]
> Supposer qu'un terme dépasse le seuil proposé avec probabilité positive. Imposer le même dépassement aux $n$ termes en même temps.

> [!INDICATION]
> Une fois la borne supérieure acquise, changer le signe de toutes les variables pour obtenir l'autre borne.

#### Solution

**II.A.2) a)** Posons $q=\mathbb P(X_1>M/n)$. La loi commune donne cette même probabilité pour chaque $X_i$. L'indépendance donne alors

$$\mathbb P\left(\bigcap_{i=1}^n\{X_i>M/n\}\right)=q^n.$$

Sur cette intersection, la somme dépasse $M$, événement de probabilité nulle puisqu'elle a la loi de $X$. Il s'ensuit que $q=0$. La borne supérieure est donc vraie presque sûrement pour chaque terme.

La somme des $-X_i$ a la loi de $-X$, également majorée par $M$. L'argument précédent montre que $-X_i\le M/n$ presque sûrement. Finalement,

$$\boxed{|X_i|\le M/n\quad\text{presque sûrement}.}$$

> [!PIEGE]
> On ne peut pas diviser une borne sur une somme par le nombre de termes pour borner chaque terme. Ce sont l'identité des lois et l'indépendance qui rendent possible le dépassement **simultané** et donnent la contradiction.

### Q16
> [!INDICATION]
> Utiliser la variance plutôt que l'espérance de la valeur absolue : quel est son comportement pour une somme indépendante ?

#### Solution

**II.A.2) b)** Q15 assure que les termes ont des moments d'ordre deux. La variance de leur somme est la somme des variances, car les termes sont indépendants ; toutes ces variances sont égales. Par ailleurs, $\operatorname{Var}(X_1)\le\mathbb E(X_1^2)$, en retranchant le carré de la moyenne dans la formule de la variance. D'où

$$\begin{aligned}
\operatorname{Var}(X)&=n\operatorname{Var}(X_1)\\
&\le n\mathbb E(X_1^2)\\
&\le n(M/n)^2\\
&= M^2/n.
\end{aligned}$$

Le carré dans le second moment est décisif : après multiplication par le nombre de termes, il reste encore un facteur $1/n$.

### Q17
> [!INDICATION]
> Dans la majoration précédente, repérer ce qui dépend du choix de la décomposition et ce qui ne dépend que de $X$.

#### Solution

**II.A.3)** La loi des termes change éventuellement avec $n$. En revanche, $\operatorname{Var}(X)$ et $M$ sont fixés. L'infinie divisibilité permet d'appliquer Q16 pour des $n$ arbitrairement grands. Ainsi $\operatorname{Var}(X)=0$. La variable positive ou nulle $(X-\mathbb E(X))^2$ a donc une espérance nulle, et elle est nulle presque sûrement. **La loi est concentrée en une seule valeur.**

## II.B — Étude du caractère infiniment divisible de quelques variables entières

### Q18
> [!INDICATION]
> N'essayer de construire des termes qu'après avoir examiné le critère sur les variables bornées. Distinguer les paramètres dégénérés.

#### Solution

**II.B.1)** Le support d'une loi binomiale est borné. Si $n\ge1$ et $p\in]0,1[$, sa variance $np(1-p)$ est strictement positive. La propriété de Q17 exclut alors l'infinie divisibilité. Si $p=0$ ou $p=1$, la variable est presque sûrement constante, de même que si $n=0$ est admis. Dans ces seuls cas, Q14 s'applique.

**Une binomiale non dégénérée peut donc être décomposable au sens de I sans être infiniment divisible.** Une somme de $n$ essais ne fournit pas des décompositions à tous les ordres.

### Q19
> [!INDICATION]
> Écrire la série génératrice de Poisson sous forme exponentielle avant de faire le produit.

#### Solution

**II.B.2)** Pour $N$ de loi de Poisson de paramètre $\mu$, la série exponentielle donne

$$\begin{aligned}
G_N(t)&=e^{-\mu}\sum_{k\ge0}\frac{(\mu t)^k}{k!}\\
&=e^{\mu(t-1)}.
\end{aligned}$$

Comme les $X_i$ sont mutuellement indépendantes, la génératrice de la somme est le produit de ces exponentielles. Les exposants s'additionnent et l'on trouve

$$G_{\sum_i X_i}(t)=\exp\left(\left(\sum_{i=1}^n\lambda_i\right)(t-1)\right).$$

La caractérisation de Q1 identifie **la loi de Poisson de paramètre $\lambda_1+\cdots+\lambda_n$**. Le calcul inclut le paramètre zéro, qui donne la génératrice constante $1$.

### Q20
> [!INDICATION]
> Choisir le paramètre d'une loi commune aux termes, de façon que l'addition des paramètres redonne celui de la loi initiale.

#### Solution

**II.B.3)** Soit $\lambda$ le paramètre de $X$. Pour tout $m\ge1$, on peut réaliser $m$ variables mutuellement indépendantes de loi $\mathcal P(\lambda/m)$. D'après Q19, la somme suit la loi $\mathcal P(\lambda)$ ; on a bien construit une égalité **en loi** avec $X$. **Toute loi de Poisson est infiniment divisible.**

> [!PIEGE]
> Diviser le paramètre par $m$ n'est pas diviser la variable de Poisson par $m$. C'est la première opération qui conserve la forme de loi nécessaire dans cette construction.

### Q21
> [!INDICATION]
> Utiliser deux indices : le premier pour le poids $i$, le second pour le rang du terme dans la décomposition à $m$ termes. Examiner les sommes par lignes, puis par colonnes.

#### Solution

**II.B.4)** Fixons $m$. Si le paramètre de $X_i$ est $\lambda_i$, réalisons une famille finie de variables toutes indépendantes $N_{i,j}$, la ligne $i$ étant de loi $\mathcal P(\lambda_i/m)$ dans chacune des $m$ colonnes.

Par Q19, la somme de la ligne $i$ a la loi de $X_i$. Les sommes de lignes sont indépendantes, car obtenues à partir de groupes disjoints de variables indépendantes. Leur vecteur a donc la loi du vecteur $(X_1,\ldots,X_r)$. On peut en prendre la somme avec les poids de l'énoncé :

$$\sum_{i=1}^r iX_i\ \sim\ \sum_{i=1}^r i\sum_{j=1}^m N_{i,j}.$$

Regroupons maintenant par colonnes. Le membre de droite est $\sum_{j=1}^m Y_j$ avec $Y_j=\sum_{i=1}^r iN_{i,j}$. Les colonnes sont indépendantes et ont toutes la même loi vectorielle. Les $Y_j$ sont donc indépendantes et de même loi. **On obtient la décomposition requise pour chaque $m$.**

## II.C — Séries de variables aléatoires à valeurs entières

### Q22
> [!INDICATION]
> Retrancher d'abord ce qui est commun aux deux événements. Les deux différences ensemblistes restantes sont disjointes.

#### Solution

**II.C.1) a)** Écrivons $A$ comme réunion disjointe de $A\cap B$ et de $A\cap B^c$. Pour $B$, le morceau à ajouter à $A\cap B$ est $A^c\cap B$. En retranchant les probabilités des deux réunions, la partie commune disparaît et il reste

$$\mathbb P(A)-\mathbb P(B)=\mathbb P(A\cap B^c)-\mathbb P(A^c\cap B).$$

La valeur absolue de la différence de ces deux nombres positifs ou nuls est au plus leur somme. On obtient bien **la majoration par la probabilité de la différence symétrique** de $A$ et $B$.

### Q23
> [!INDICATION]
> Comparer les masses en chaque entier $k$ par Q22. Pour sommer les erreurs, décrire exactement les issues comptées dans chaque somme.

#### Solution

**II.C.1) b)** Pour $|t|\le1$, on peut majorer la valeur absolue du terme de degré $k$ de la différence des génératrices par $|\mathbb P(X=k)-\mathbb P(Y=k)|$. D'après Q22, on a ensuite

$$\begin{aligned}
|G_X(t)-G_Y(t)|
&\le\sum_{k\ge0}|\mathbb P(X=k)-\mathbb P(Y=k)|\\
&\le\sum_{k\ge0}\mathbb P(X=k,Y\ne k)+\sum_{k\ge0}\mathbb P(Y=k,X\ne k).
\end{aligned}$$

Dans la première somme, une issue où $X\ne Y$ est comptée une fois, à l'indice $k=X$. Dans la seconde, elle l'est une fois, à $k=Y$. Les issues où $X=Y$ ne sont jamais comptées. On conclut :

$$\boxed{|G_X(t)-G_Y(t)|\le2\mathbb P(X\ne Y).}$$

> [!METHODE]
> On peut retrouver cette estimation par $G_X(t)=\mathbb E(t^X)$, avec $t^0=1$. L'écart $t^X-t^Y$ est nul quand les variables coïncident et de valeur absolue au plus $2$ sinon. L'intérêt est que la borne ne dépend pas de $t$.

### Q24
> [!INDICATION]
> Traduire « il existe $i\ge n$ » par une opération ensembliste, puis utiliser une inégalité de probabilité qui ne demande pas l'indépendance.

#### Solution

**II.C.2) a)** L'ensemble $Z_n$ est la réunion dénombrable des événements $\{U_i\ne0\}$ à partir de l'indice $n$, donc est un événement. Lorsque $n$ augmente d'une unité, on retire un événement de la réunion, d'où $Z_{n+1}\subset Z_n$. En outre,

$$\mathbb P(Z_n)\le\sum_{i=n}^{\infty}\mathbb P(U_i\ne0).$$

La série des probabilités est convergente par hypothèse ; son reste tend vers zéro. Par encadrement, **$\mathbb P(Z_n)\to0$.**

### Q25
> [!INDICATION]
> Que signifie « une infinité d'indices » en termes de ce que l'on trouve après chaque rang $n$ ?

#### Solution

**II.C.2) b)** Pour une issue fixée, les indices non nuls sont en nombre infini si et seulement si, après n'importe quel rang, on peut encore en trouver un. C'est exactement l'appartenance à tous les $Z_n$. La suite de ces événements étant décroissante, la continuité décroissante de la probabilité donne

$$\mathbb P\left(\bigcap_{n\ge1}Z_n\right)=\lim_{n\to\infty}\mathbb P(Z_n)=0.$$

**La finitude demandée est donc presque sûre.** Cela ne signifie pas qu'un même rang déterministe convient pour toutes les issues.

### Q26
> [!INDICATION]
> Comparer la somme partielle à la somme totale sur l'événement où tous les termes ultérieurs sont nuls. Appliquer ensuite Q23 aux deux sommes.

#### Solution

**II.C.2) c)** Hors de l'événement de probabilité nulle trouvé en Q25, la somme partielle devient constante passé le dernier terme non nul. Sa limite $S$ est un entier naturel ; on complète par exemple sa définition par $S=0$ sur l'événement exceptionnel. On obtient une variable aléatoire, car il s'agit d'une limite mesurable sur l'événement de convergence.

Pour que $S_n$ diffère de $S$, il faut qu'il existe un terme non nul d'indice au moins $n+1$. Ainsi $\mathbb P(S_n\ne S)\le\mathbb P(Z_{n+1})$. La majoration de Q23 donne directement

$$\|G_{S_n}-G_S\|_{\infty,[-1,1]}\le2\mathbb P(Z_{n+1}).$$

Le membre de droite tend vers zéro : c'est **la convergence uniforme sur l'intervalle fermé**, et non seulement une convergence pour chaque $t$.

### Q27
> [!INDICATION]
> La probabilité à majorer se calcule à partir de la masse en zéro. Utiliser une majoration valable pour tout paramètre positif ou nul.

#### Solution

**II.C.3) a)** Pour une Poisson de paramètre $\lambda_i$, la masse en zéro vaut $e^{-\lambda_i}$. Or, pour $x\ge0$, l'intégrale de $e^{-u}$ entre $0$ et $x$ est au plus $x$. Il en résulte

$$0\le\mathbb P(X_i\ne0)=1-e^{-\lambda_i}\le\lambda_i.$$

Par comparaison avec la série convergente des paramètres, **la série des probabilités de non-nullité converge**. L'argument reste valable pour les paramètres égaux à zéro.

### Q28
> [!INDICATION]
> Séparer deux questions : l'existence de la somme sur les issues, puis son identification en loi. Pour la seconde, commencer par la somme partielle.

#### Solution

**II.C.3) b)** Grâce à Q27, Q25 assure que presque sûrement il n'y a qu'un nombre fini de termes non nuls. La série des $X_i$ converge donc presque sûrement vers un entier $S$. Pour la somme partielle $S_n$, Q19 donne une loi de Poisson de paramètre $\Lambda_n=\sum_{i=1}^n\lambda_i$.

Pour chaque $t\in[-1,1]$, la convergence de $\Lambda_n$ vers $\lambda$ entraîne

$$G_{S_n}(t)\longrightarrow e^{\lambda(t-1)}.$$

D'autre part, Q26 identifie la limite des génératrices à $G_S$. On n'a donc pas seulement une fonction candidate pour la loi limite : c'est la génératrice de la somme presque sûre. Par Q1, **$S$ suit la loi $\mathcal P(\lambda)$.**

### Q29
> [!INDICATION]
> Pour l'existence de la somme pondérée, s'intéresser aux indices actifs et non à la grandeur du poids. Pour sa loi, calculer d'abord la génératrice d'un seul terme pondéré.

> [!INDICATION]
> Dans l'exposant obtenu pour une somme finie, repérer les paramètres que l'on peut partager en $m$ parts. Justifier le passage à la série avant de conclure à l'infinie divisibilité.

#### Solution

**II.C.3) c)** Pour $i\ge1$, multiplier $X_i$ par $i$ ne change pas l'événement où il est non nul. Les conclusions de Q25 et Q26 s'appliquent donc aux $iX_i$. En particulier, $X=\sum_{i\ge1}iX_i$ existe presque sûrement.

Le facteur associé au terme $iX_i$ est $G_{X_i}(t^i)$, puisque chaque exposant de la génératrice est multiplié par $i$. En multipliant les facteurs pour les $h$ premiers termes, on obtient

$$G_{\sum_{i=1}^{h}iX_i}(t)=\exp\left(\sum_{i=1}^{h}\lambda_i(t^i-1)\right).$$

Pour $|t|\le1$, la valeur absolue du terme d'indice $i$ dans l'exposant est majorée par $2\lambda_i$. L'exposant a donc une limite, et Q26 donne

$$\boxed{G_X(t)=\exp\left(\sum_{i\ge1}\lambda_i(t^i-1)\right).}$$

Fixons $m$. Avec des Poisson indépendantes de paramètres $\lambda_i/m$, la même construction donne une variable $W$ dont la génératrice est l'exponentielle du même exposant divisé par $m$. Prenons alors $m$ copies indépendantes de $W$. Le produit de leurs génératrices est $G_X$, donc leur somme a la loi de $X$. **On a prouvé l'infinie divisibilité sans supposer que cette propriété passe automatiquement à la limite.**

Pour expliciter, si nécessaire, la réalisation des Poisson indépendantes pour une suite sommable $(\mu_i)$ de paramètres, prenons l'espace dénombrable des suites $x$ d'entiers naturels nulles à partir d'un certain rang. Attribuons à $x$ la masse

$$e^{-\sum_i\mu_i}\prod_{i:x_i>0}\frac{\mu_i^{x_i}}{x_i!}.$$

En ne sommant que sur les suites nulles après $h$, les $h$ séries exponentielles donnent la masse $e^{-\sum_{i>h}\mu_i}$. À la limite, on obtient $1$. Si l'on fixe les $k$ premières coordonnées à des valeurs $a_1,\ldots,a_k$ avant de sommer sur les autres, le même calcul donne

$$\prod_{i=1}^{k}e^{-\mu_i}\frac{\mu_i^{a_i}}{a_i!},$$

avec la convention $\mu_i^0=1$. On a donc bien toutes les lois jointes requises.

> [!PIEGE]
> On ne suppose pas que $\sum_i i\lambda_i$ converge. Il n'est pas nécessaire que la somme pondérée ait une espérance finie pour qu'elle soit presque sûrement finie.

## Partie III — Variables entières infiniment divisibles : étude générale

Le point de départ est maintenant une loi donnée par ses masses $p_k=\mathbb P(X=k)$, avec $p_0>0$. On va retrouver, à partir de ces seules masses, les éventuels paramètres de Poisson d'une représentation comme en Q29.

## III.A — Série entière auxiliaire

### Q30
> [!INDICATION]
> Lire la relation du rang $k$ comme une équation dont la seule inconnue nouvelle est $\lambda_k$. Identifier son coefficient.

#### Solution

**III.A.1)** Dans la somme prescrite par l'énoncé, le terme $j=k$ est $k\lambda_kp_0$. Tous les autres dépendent de $\lambda_1,\ldots,\lambda_{k-1}$. Ainsi l'équation du rang $k$ est équivalente à

$$\lambda_k=\frac{kp_k-\sum_{j=1}^{k-1}j\lambda_jp_{k-j}}{kp_0}.$$

Comme $kp_0\ne0$, elle admet une unique solution une fois les termes précédents connus. Au premier rang, la somme est vide et $\lambda_1=p_1/p_0$. D'une part, le procédé construit une suite qui vérifie toutes les relations ; d'autre part, aucune suite les vérifiant ne peut faire un autre choix à un rang quelconque. **Il y a existence et unicité.**

### Q31
> [!INDICATION]
> Isoler le dernier terme comme précédemment. Après division par $k$, majorer séparément les rapports d'indices et les masses qui ne sont pas la masse en zéro.

#### Solution

**III.A.2)** Réécrivons l'équation sous la forme

$$p_0\lambda_k=p_k-\sum_{j=1}^{k-1}\frac{j}{k}\lambda_jp_{k-j}.$$

Aucune hypothèse de signe ne porte encore sur les $\lambda_j$. Prenons les valeurs absolues, en utilisant $j/k\le1$. On obtient la première majoration. Pour la seconde, notons que chaque $p_\ell$, pour $\ell\ge1$, est au plus la masse totale hors de zéro, soit $1-p_0$. Les indices $k-j$ dans la somme sont bien non nuls. Finalement,

$$\begin{aligned}
p_0|\lambda_k|
&\le p_k+\sum_{j=1}^{k-1}|\lambda_j|p_{k-j}\\
&\le(1-p_0)\left(1+\sum_{j=1}^{k-1}|\lambda_j|\right).
\end{aligned}$$

### Q32
> [!INDICATION]
> Donner un nom à la quantité entière que l'on cherche à majorer, y compris le terme $1$. Comment passe-t-elle du rang $k-1$ au rang $k$ ?

#### Solution

**III.A.3)** Soit $B_k=1+\sum_{j=1}^k|\lambda_j|$, avec $B_0=1$. Q31 contrôle l'accroissement $B_k-B_{k-1}$ par $(1-p_0)B_{k-1}/p_0$. En ajoutant $B_{k-1}$, il vient

$$\begin{aligned}
B_k&\le\left(1+\frac{1-p_0}{p_0}\right)B_{k-1}\\
&=\frac{B_{k-1}}{p_0}.
\end{aligned}$$

En appliquant cette inégalité $k$ fois à partir du rang zéro, on trouve **$B_k\le p_0^{-k}$**. On n'a pas besoin d'une formule individuelle exacte pour les $\lambda_j$.

### Q33
> [!INDICATION]
> Passer de la borne sur une somme de termes positifs à une borne sur son dernier terme. Utiliser le critère de comparaison avec une série géométrique.

#### Solution

**III.A.4)** On a $|\lambda_k|\le B_k$, donc Q32 donne, pour tout réel $t$,

$$|\lambda_kt^k|\le\left(\frac{|t|}{p_0}\right)^k.$$

Si $|t|<p_0$, le membre de droite est le terme général d'une série géométrique de raison strictement inférieure à $1$. La série auxiliaire converge donc absolument sur cet intervalle, d'où

$$\boxed{\rho(X)\ge p_0>0.}$$

Cette borne suffit à garantir que l'on dispose d'un voisinage de zéro pour travailler sur les coefficients ; elle ne prétend pas être le rayon exact.

### Q34
> [!INDICATION]
> Reconnaître dans la relation de III.A.1 le coefficient de degré $k-1$ d'un produit où figure la dérivée d'une série entière.

> [!INDICATION]
> Le rayon de $G_X$ est a priori seulement connu comme supérieur ou égal à $1$. Pour couvrir tout l'intervalle demandé, étudier le développement en puissances de $t$ de l'exponentielle de $H_X$.

#### Solution

**III.A.5)** Commençons là où les deux séries sont certainement dérivables, soit $|t|<\min(1,\rho(X))$. Dans $G_X'$, le coefficient de degré $k-1$ vaut $kp_k$. Dans $H_X'G_X$, il vaut $\sum_{j=1}^k j\lambda_jp_{k-j}$. Ces coefficients sont égaux par construction. On a donc $G_X'=H_X'G_X$ sur ce premier intervalle. Il s'ensuit que $G_Xe^{-H_X}$ y a une dérivée nulle. Sa valeur en zéro est $p_0e^{-\ln p_0}=1$. Cela identifie $G_X$ à $\exp(H_X)$ près de zéro.

Il reste un point si $\rho(X)>1$. Fixons $0<h<\rho(X)$. Développons

$$\exp(H_X(t))=p_0\sum_{\ell\ge0}\frac{1}{\ell!}\left(\sum_{j\ge1}\lambda_jt^j\right)^\ell.$$

En remplaçant chaque terme par sa valeur absolue et $|t|$ par $h$, la somme de tous les termes développés est majorée par

$$p_0\exp\left(\sum_{j\ge1}|\lambda_j|h^j\right)<\infty.$$

On peut donc regrouper par puissances de $t$ ; on obtient une série entière convergente sur $[-h,h]$. Ses coefficients sont nécessairement les $p_k$, par l'égalité déjà prouvée près de zéro. **C'est donc la série de $G_X$ elle-même qui converge jusqu'à tout $|t|<\rho(X)$.** Sur tout cet intervalle,

$$\begin{aligned}
G_X(t)&=\exp(H_X(t)),\\
G_X'(t)&=H_X'(t)G_X(t).
\end{aligned}$$

> [!PIEGE]
> Si l'on s'arrête au produit de Cauchy de $G_X$ et $H_X'$, on n'a justifié que l'intervalle commun initial. Écrire directement ce produit au-delà du rayon déjà établi pour $G_X$ ferait intervenir une convergence encore à prouver.

### Q35
> [!INDICATION]
> Comparer les exponentielles près de zéro, où tout est défini. Pour étendre l'identité, raisonner sur les coefficients plutôt que de présupposer le rayon de la série de la somme.

#### Solution

**III.A.6)** Les termes sont positifs ou nuls, donc leur somme vaut zéro exactement quand les deux sont nuls. Par indépendance, la masse en zéro de $X+Y$ est le produit des deux masses en zéro et elle est non nulle. La série auxiliaire de $X+Y$ est bien définie.

Sur un voisinage de zéro, les identités de Q2 et Q34 donnent successivement

$$\begin{aligned}
\exp(H_{X+Y}(t))&=G_X(t)G_Y(t)\\
&=\exp(H_X(t)+H_Y(t)).
\end{aligned}$$

Sur les réels, on peut identifier les exposants. Par unicité des coefficients, la série entière de $H_{X+Y}$ est la somme de celles de $H_X$ et $H_Y$. Cette dernière somme de séries converge sur l'intervalle ouvert de rayon $\min(\rho(X),\rho(Y))$. On y a donc bien **$H_{X+Y}=H_X+H_Y$**. Une éventuelle compensation entre coefficients ne ferait qu'augmenter le rayon.

## III.B — Variables aléatoires entières $\lambda$-positives

### Q36
> [!INDICATION]
> Avec la nouvelle hypothèse de signe, la relation exacte donne une meilleure inégalité que la majoration en valeur absolue. Garder un seul terme bien choisi.

#### Solution

**III.B.1)** Dans la relation $kp_k=\sum_{j=1}^k j\lambda_jp_{k-j}$, chaque terme est désormais positif ou nul. La somme est donc au moins égale au terme $j=k$, soit $k\lambda_kp_0$. Après simplification,

$$0\le\lambda_k\le\frac{p_k}{p_0}.$$

Or la somme des $p_k$ pour $k\ge1$ vaut $1-p_0$. Par comparaison, **la série des $\lambda_k$ converge** et sa somme est au plus $(1-p_0)/p_0$. On est passé d'une borne géométrique sur les coefficients à une véritable sommabilité.

### Q37
> [!INDICATION]
> Traiter d'abord l'intervalle ouvert, puis s'assurer de la continuité aux deux extrémités. En quel point la valeur de toute fonction génératrice est-elle fixée par la normalisation d'une loi ?

#### Solution

**III.B.2)** Puisque les $\lambda_k$ sont positifs ou nuls et sommables, les termes $\lambda_kt^k$ sont majorés en valeur absolue sur $[-1,1]$ par une suite sommable. Il y a donc convergence normale, et $H_X$ se prolonge par sa série en une fonction continue sur $[-1,1]$. De même, $G_X$ est continue sur cet intervalle par comparaison avec $\sum p_k$.

La sommabilité donne $\rho(X)\ge1$. On peut donc appliquer Q34 sur $]-1,1[$ et passer à la limite en chacune des deux extrémités. Ainsi **$G_X=\exp(H_X)$ sur $[-1,1]$**. En particulier, $G_X(1)=1$ impose $H_X(1)=0$. En séparant le terme constant, on obtient

$$\boxed{\sum_{k\ge1}\lambda_k=-\ln p_0.}$$

> [!METHODE]
> Une identité de séries sur un intervalle ouvert ne donne pas automatiquement une identité au bord. Ici le bon contrôle est la convergence normale des deux séries sur l'intervalle fermé.

### Q38
> [!INDICATION]
> Dans la formule trouvée pour les sommes pondérées de Poisson, séparer les puissances de $t$ de la partie constante. Utiliser la valeur exacte de la somme des paramètres.

#### Solution

**III.B.3)** Prenons les $\lambda_i$ de la série auxiliaire comme paramètres de Poisson. Q36 assure qu'ils satisfont aux hypothèses de II.C.3. Pour une suite indépendante $(X_i)$ ainsi choisie, la somme $S=\sum_{i\ge1}iX_i$ est presque sûrement finie. Son exposant dans la formule de Q29 se réécrit, pour $|t|\le1$,

$$\begin{aligned}
\sum_{i\ge1}\lambda_i(t^i-1)
&=\sum_{i\ge1}\lambda_i t^i-\sum_{i\ge1}\lambda_i\\
&=\sum_{i\ge1}\lambda_i t^i+\ln p_0\\
&=H_X(t).
\end{aligned}$$

Par Q37, $G_S(t)=G_X(t)$. On conclut à **l'égalité en loi $X\sim S$**. Les paramètres de cette représentation se lisent donc dans le logarithme de la génératrice et sont déterminés par la loi de $X$.

## III.C — Caractérisation des variables entières infiniment divisibles

On suppose maintenant l'infinie divisibilité et on veut en déduire la positivité des coefficients. Pour un ordre $n$, écrivons $S_n=\sum_{j=1}^nX_{n,j}$ et $p_{n,k}=\mathbb P(X_{n,1}=k)$. On sait que $S_n\sim X$ ; on ne sait pas encore, au départ, que les termes sont entiers.

### Q39
> [!INDICATION]
> Reprendre l'argument de dépassement simultané de II.A.2, mais du côté des valeurs interdites par la borne inférieure de la somme.

#### Solution

**III.C.1) a)** Si $q=\mathbb P(X_{n,1}<0)$ était strictement positif, les $n$ termes auraient tous une valeur strictement négative sur un événement de probabilité $q^n>0$, par identité des lois et indépendance. Alors leur somme serait strictement négative avec probabilité positive. C'est impossible, car elle a la loi de $X$ qui est à valeurs dans $\mathbb N$. Donc **$X_{n,1}\ge0$ presque sûrement**, et l'argument vaut pour chaque terme de la même loi.

### Q40
> [!INDICATION]
> Décrire l'événement de somme nulle maintenant que l'on connaît le signe de chaque terme. L'hypothèse $p_0>0$ va servir ici.

#### Solution

**III.C.1) b)** Sur l'événement de probabilité $1$ où tous les termes sont positifs ou nuls, la somme est nulle exactement si chaque terme est nul. Ainsi

$$\begin{aligned}
p_0&=\mathbb P(S_n=0)\\
&=\prod_{j=1}^n\mathbb P(X_{n,j}=0)\\
&=p_{n,0}^{\,n}.
\end{aligned}$$

Le membre de gauche est strictement positif. **La masse en zéro de la loi commune est donc strictement positive.**

### Q41
> [!INDICATION]
> Comment rendre une seule variable visible dans la somme ? Imposer aux autres une valeur dont on vient de montrer qu'elle a une probabilité positive.

#### Solution

**III.C.1) c)** Fixons un rang $i$ et considérons l'événement où $X_{n,i}\notin\mathbb N$ tandis que tous les autres termes sont nuls. Sur cet événement, la somme est égale à $X_{n,i}$ et n'appartient donc pas à $\mathbb N$. Par indépendance, la probabilité de cet événement vaut

$$\mathbb P(X_{n,i}\notin\mathbb N)\,p_{n,0}^{\,n-1}.$$

Elle doit être nulle puisque $S_n\sim X$. Le facteur $p_{n,0}^{\,n-1}$ est strictement positif, y compris pour $n=1$ où il vaut $1$. Ainsi **chaque terme est presque sûrement entier positif ou nul**. On peut désormais utiliser sa fonction génératrice, quitte à le redéfinir sur un événement négligeable.

> [!PIEGE]
> Une somme entière n'impose pas, à elle seule, des termes entiers : deux constantes égales à $1/2$ en donnent un contre-exemple. C'est l'atome en zéro, associé à l'indépendance, qui permet d'isoler un terme.

### Q42
> [!INDICATION]
> Reprendre l'égalité exacte entre la masse en zéro de la somme et celle d'un terme. La première est indépendante de $n$.

#### Solution

**III.C.2) a)** L'unique racine $n$-ième positive de $p_0$ est $p_0^{1/n}$. D'après Q40,

$$p_{n,0}=e^{(\ln p_0)/n}\longrightarrow1.$$

Ainsi, quand l'ordre de décomposition augmente, la loi commune des termes porte une masse de plus en plus grande en zéro. Cela vaut également si $p_0=1$.

### Q43
> [!INDICATION]
> Il n'est pas nécessaire de calculer les masses en chaque $i$ : majorer chacune par la masse totale hors de zéro.

#### Solution

**III.C.2) b)** Pour $i\ge1$, l'événement $\{X_{n,1}=i\}$ est contenu dans $\{X_{n,1}\ne0\}$. Par conséquent,

$$0\le p_{n,i}\le1-p_{n,0}.$$

La borne supérieure tend vers zéro par Q42, donc **$p_{n,i}\to0$ pour tout $i\ge1$**. La suite de questions suivante détermine l'effet d'une multiplication de cette petite probabilité par $n$.

### Q44
> [!INDICATION]
> La série auxiliaire ne dépend que de la loi. Appliquer à une somme de $n$ termes la propriété d'additivité obtenue pour deux termes.

#### Solution

**III.C.3) a)** Q40 et Q41 permettent d'associer une série auxiliaire à chacun des termes. C'est la même série $H_n$ pour tous, puisque la loi est commune. Les sommes partielles ont aussi un atome en zéro par indépendance. En itérant Q35, on trouve que la série de $S_n$ est $nH_n$. Puisque $S_n\sim X$, l'unicité dans la définition de la série auxiliaire donne

$$\boxed{nH_n=H_X.}$$

L'identité est coefficient par coefficient, terme constant inclus. En particulier, la multiplication par le scalaire non nul $n$ ne changeant pas le rayon, $H_n$ et $H_X$ ont le même rayon de convergence.

### Q45
> [!INDICATION]
> Écrire la récurrence de III.A.1 pour la loi d'un terme. Avant de simplifier, bien distinguer ses propres coefficients auxiliaires de ceux de $X$.

#### Solution

**III.C.3) b)** Le coefficient de $t^j$, pour $j\ge1$, dans $H_X$ est $\lambda_j$. Dans $H_n$ il est donc $\lambda_j/n$, d'après Q44. Les masses de la loi à laquelle correspond $H_n$ sont les $p_{n,k}$. La relation de III.A.1 devient

$$kp_{n,k}=\sum_{j=1}^{k}j\frac{\lambda_j}{n}p_{n,k-j}.$$

On obtient en multipliant par $n$ :

$$\boxed{knp_{n,k}=\sum_{j=1}^{k}j\lambda_jp_{n,k-j}.}$$

### Q46
> [!INDICATION]
> Fixer $k$ avant de faire tendre $n$ vers l'infini. Distinguer dans la somme finie le terme qui fait intervenir une probabilité en zéro.

#### Solution

**III.C.4)** Pour un $k\ge1$ donné, la somme de Q45 a exactement $k$ termes, quel que soit $n$. Si $j<k$, la masse $p_{n,k-j}$ correspond à un entier strictement positif ; elle tend vers zéro par Q43. Si $j=k$, la masse est $p_{n,0}$ et tend vers $1$. On obtient ainsi

$$knp_{n,k}\longrightarrow k\lambda_k.$$

En divisant par $k$, on voit que **$\lambda_k$ est la limite de $n\mathbb P(X_{n,1}=k)$**. Il s'agit d'une limite de nombres positifs ou nuls, donc $\lambda_k\ge0$. Ce raisonnement s'applique à chaque $k$ : **la loi est $\lambda$-positive.**

> [!METHODE]
> Le signe des coefficients du logarithme n'était pas connu. L'infinie divisibilité le révèle en identifiant chaque coefficient à une limite de probabilités renormalisées. On n'échange ici aucune limite avec une somme infinie.

**III.C.5) Conclusion**

### Q47
> [!INDICATION]
> Pour trois assertions, chercher un cycle de trois implications. Repérer quelle partie a construit des exemples et quelle partie vient d'établir une condition nécessaire.

#### Solution

**III.C.5) a)** Partons d'une loi sur $\mathbb N$ avec $p_0>0$.

- **(i) $\Rightarrow$ (ii).** Les décompositions à tous les ordres ont permis en Q46 d'établir $\lambda_k\ge0$ pour tout $k$.
- **(ii) $\Rightarrow$ (iii).** La positivité entraîne la sommabilité des paramètres par Q36, puis la représentation de la loi par une somme pondérée de Poisson indépendantes par Q38.
- **(iii) $\Rightarrow$ (i).** Q29 a construit, pour toute somme de cette forme, une décomposition à chaque ordre en divisant tous les paramètres par cet ordre.

**Les trois assertions sont équivalentes.** La loi concentrée en zéro est incluse : tous ses paramètres sont nuls.

### Q48
> [!INDICATION]
> Ramener le plus petit entier de probabilité positive à zéro. Puis vérifier directement sur la définition ce qu'une translation fait aux $m$ termes d'une décomposition.

#### Solution

**III.C.5) b)** Une loi sur $\mathbb N^*$ n'a pas forcément de masse en $1$. Posons donc

$$d=\min\{k\in\mathbb N^*:\mathbb P(X=k)>0\}.$$

Ce minimum existe car les masses ont pour somme $1$. La variable $Y=X-d$ est presque sûrement dans $\mathbb N$ et $\mathbb P(Y=0)>0$.

Si une variable est la somme en loi de $m$ termes indépendants de même loi, sa translatée de $c$ s'obtient en ajoutant $c/m$ à chacun des termes. Ils restent indépendants et de même loi. La réciproque utilise $-c$. Ainsi $X$ est infiniment divisible si et seulement si $Y$ l'est. Q47 donne le critère : **tester la $\lambda$-positivité de $X-d$**, ou de façon équivalente chercher une représentation

$$X\sim d+\sum_{i\ge1}iX_i$$

avec des Poisson indépendantes de paramètres sommables. Dans cette représentation, la somme de Poisson a une masse en zéro strictement positive, ce qui est cohérent avec le choix de $d$.

> [!PIEGE]
> Il est permis d'ajouter $d/m$ aux termes même si ce n'est pas un entier : la définition de l'infinie divisibilité dans ce sujet autorise les termes **réels discrets**. N'imposer ni une division entière du décalage, ni une masse en $1$ non donnée.

### Q49
> [!INDICATION]
> Travailler sur la géométrique décalée, dont la génératrice est une série géométrique ordinaire. Pour appliquer le critère, développer son logarithme au voisinage de zéro.

#### Solution

**III.C.5) c)** Pour $q=1-p$, la loi de $Y=X-1$ a pour masses $pq^k$ sur $\mathbb N$. Sa masse en zéro vaut $p$. En sommant la série géométrique, on trouve $G_Y(t)=p/(1-qt)$ pour $|qt|<1$. Au voisinage de zéro, le logarithme réel de cette expression est la série auxiliaire de $Y$ :

$$\begin{aligned}
H_Y(t)&=\ln p-\ln(1-qt)\\
&=\ln p+\sum_{k\ge1}\frac{q^k}{k}t^k.
\end{aligned}$$

Les coefficients $\lambda_k=q^k/k$ sont positifs. On peut vérifier la normalisation : leur somme est $-\ln(1-q)$, soit $-\ln p$. Par Q47, $Y$ est infiniment divisible et, par translation, **$X$ l'est aussi**.

La preuve indique même la loi possible d'un terme à l'ordre $m$ : ajouter $1/m$ à une somme pondérée de Poisson dont le paramètre au rang $k$ est $q^k/(km)$. La somme de $m$ copies indépendantes restitue le décalage de $1$ et tous les paramètres de $Y$.

## Bilan

- **D'une somme aux coefficients.** L'indépendance transforme la convolution des masses en produit des génératrices. Pour un support fini, les degrés manquants et le signe des coefficients peuvent interdire une factorisation pourtant possible sans contrainte de signe.
- **D'une borne à une impossibilité.** Si des termes indépendants de même loi pouvaient tous franchir un seuil, leur somme le franchirait aussi au seuil multiplié par leur nombre. Combinée à l'additivité de la variance, cette observation résout tout le cas borné.
- **D'une somme finie à une série.** Ici, la bonne quantité à sommer est la probabilité que le terme ne soit pas nul. Le reste de cette série contrôle directement l'erreur uniforme des génératrices ; les poids $i$ peuvent être grands sans affecter cet argument.
- **D'une loi à ses paramètres.** Pour tester une loi entière, ramener son plus petit atome à zéro, calculer le logarithme de la génératrice près de zéro et examiner ses coefficients non constants. Dans le cas positif, ce sont les paramètres des comptages indépendants, et leur somme est imposée par la masse en zéro. L'exemple géométrique met en œuvre toutes ces étapes.

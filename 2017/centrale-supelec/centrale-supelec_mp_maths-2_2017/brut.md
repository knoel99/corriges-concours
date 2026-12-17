# Centrale-Supélec MP — Maths 2 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve dure quatre heures ; les calculatrices sont autorisées. La partie I étudie les décompositions d'une loi sur $\mathbb N$ en somme de deux lois indépendantes. La partie II introduit l'infinie divisibilité et construit des exemples à partir des lois de Poisson. La partie III caractérise les lois entières infiniment divisibles par les coefficients du logarithme de leur fonction génératrice. Les repères Q1 à Q49 distinguent les sous-questions ; la numérotation du sujet est rappelée dans chaque solution.

## Partie I — Variables aléatoires entières décomposables

## I.A — Premiers exemples

### Q1
#### Solution

**I.A.1)** La série définissant $G_X$ converge absolument sur $[-1,1]$, car la somme de ses coefficients vaut $1$. Si $X\sim X'$, les séries ont les mêmes coefficients et donc les mêmes sommes et domaines de convergence. Réciproquement, l'égalité des génératrices au voisinage de zéro suffit : par dérivation en zéro,

$$\boxed{\mathbb P(X=k)=\frac{G_X^{(k)}(0)}{k!}}$$

pour tout $k\in\mathbb N$. **L'égalité des génératrices équivaut à l'égalité des lois.**

### Q2
#### Solution

**I.A.2)** Par indépendance, pour tout $k\in\mathbb N$,

$$\mathbb P(X=k)=\sum_{j=0}^k\mathbb P(Y=j)\mathbb P(Z=k-j).$$

Ce sont les coefficients du produit de Cauchy, donc, en particulier sur $[-1,1]$,

$$\boxed{G_X(t)=G_Y(t)G_Z(t).}$$

### Q3
#### Solution

**I.A.3)** Si $n\ge2$, on peut sommer deux variables indépendantes de lois $\mathcal B(1,p)$ et $\mathcal B(n-1,p)$. Le produit de leurs génératrices vaut $(1-p+pt)^n$, génératrice de $X$, et aucune des deux variables n'est presque sûrement constante.

Si $n=1$, deux variables indépendantes à valeurs dans $\mathbb N$, non presque sûrement constantes, ont chacune une probabilité strictement positive d'être au moins égales à $1$. Leur somme est donc au moins égale à $2$ avec probabilité strictement positive, ce qui exclut la loi de Bernoulli. **La condition est exactement $n\ge2$.**

### Q4
#### Solution

**I.A.4) a)** Les termes constants de $U$ et $V$ sont strictement positifs, leur produit valant $1$. Les coefficients de degrés $2$ et $3$ de $A$ sont nuls. Par positivité des coefficients du produit, ceux de degrés $2$ et $3$ de chacun des facteurs sont donc nuls. Si les deux facteurs étaient non constants, leurs degrés seraient strictement inférieurs à $4$, donc au plus égaux à $1$. Leur produit ne serait pas de degré $4$. **L'un des facteurs est constant.**

### Q5
#### Solution

**I.A.4) b)** Prenons $X\sim\mathcal B(2,1/2)$, décomposable par Q3. Les valeurs $0,1,4$ de $X^2$ ont pour probabilités respectives $1/4,1/2,1/4$, donc

$$G_{X^2}(T)=\frac{A(T)}4.$$

Si $X^2\sim Y+Z$ était une décomposition, $Y$ et $Z$, positives ou nulles, seraient presque sûrement majorées par $4$. Leurs génératrices seraient des polynômes et $(4G_Y)G_Z=A$. Par Q4, une génératrice serait constante, donc égale à $1$ ; la variable correspondante serait nulle presque sûrement. **Ainsi $X$ est décomposable et $X^2$ ne l'est pas.**

## I.B — Variables uniformes

**I.B.1) Variables uniformes décomposables**

### Q6
#### Solution

**I.B.1) a)** La division euclidienne de $X(\omega)$ par $a$ impose, pour tout $\omega$,

$$\begin{aligned}
Q(\omega)&=\left\lfloor X(\omega)/a\right\rfloor,\\
R(\omega)&=X(\omega)-aQ(\omega).
\end{aligned}$$

Ce sont des fonctions de la variable discrète $X$, donc des variables aléatoires. Le reste appartient à $\{0,\ldots,a-1\}$. **L'existence et l'unicité sont point par point.**

### Q7
#### Solution

**I.B.1) b)** Pour $0\le q<b$ et $0\le r<a$ entiers, l'événement $\{Q=q,R=r\}$ est $\{X=aq+r\}$, de probabilité $1/(ab)$. La probabilité est nulle hors de ce rectangle. En sommant sur $r$, puis sur $q$, on trouve

$$\begin{aligned}
Q&\sim\mathcal U(\{0,\ldots,b-1\}),\\
R&\sim\mathcal U(\{0,\ldots,a-1\}).
\end{aligned}$$

**La loi conjointe est uniforme sur le rectangle et est le produit des marginales.**

### Q8
#### Solution

**I.B.1) c)** Par Q7, $Q$ et $R$ sont indépendantes, donc $aQ$ et $R$ aussi. Elles ne sont pas presque sûrement constantes puisque $a,b\ge2$. Ainsi $X=aQ+R$ est une décomposition non triviale, et

$$\boxed{G_X(t)=\left(\frac1b\sum_{q=0}^{b-1}t^{aq}\right)\left(\frac1a\sum_{r=0}^{a-1}t^r\right).}$$

Les facteurs sont de degrés respectifs $a(b-1)$ et $a-1$.

**I.B.2) Variables uniformes non décomposables**

### Q9
#### Solution

**I.B.2) a)** Si $X\sim Y+Z$, les deux termes sont presque sûrement compris entre $0$ et $n-1$. Leurs génératrices sont des polynômes à coefficients positifs ou nuls. Le produit vaut $(1+T+\cdots+T^{n-1})/n$. Les coefficients dominants $\alpha$ de $G_Y$ et $\beta$ de $G_Z$ vérifient donc $\alpha\beta=1/n$.

Les polynômes $U=G_Y/\alpha$ et $V=G_Z/\beta$ sont unitaires et leur produit est celui de l'énoncé. Si l'un est constant, la génératrice correspondante vaut identiquement $1$ et sa variable est nulle presque sûrement. **Le résultat polynomial annoncé suffit.**

### Q10
#### Solution

**I.B.2) b)** Les racines de $1+T+\cdots+T^{n-1}$ sont les racines $n$-ièmes de l'unité autres que $1$, toutes simples. Les racines de $U$ sont donc de module $1$. Comme $U$ est unitaire, $|U(0)|=1$ ; comme ses coefficients sont positifs ou nuls, $U(0)=1$.

Le polynôme $T^rU(1/T)$ est ainsi unitaire. Ses racines sont les inverses des racines de $U$, donc leurs conjuguées ; ce sont les mêmes racines puisque $U$ est réel. D'où, en raisonnant de même pour $V$,

$$\begin{aligned}
U(T)&=T^rU(1/T),\\
V(T)&=T^sV(1/T).
\end{aligned}$$

**Les coefficients de chaque facteur sont symétriques.**

### Q11
#### Solution

**I.B.2) c)** Posons $u_0=u_r=v_0=v_s=1$. Comme $r\le s$, le coefficient de degré $r$ de $UV$ donne

$$1=u_rv_0+\sum_{k=1}^r u_{r-k}v_k.$$

Le premier terme vaut $1$ et tous les autres sont positifs ou nuls, donc nuls. Or $u_{r-k}=u_k$ par Q10. Ainsi

$$\boxed{u_kv_k=0\qquad(1\le k\le r).}$$

### Q12
#### Solution

**I.B.2) d)** Pour $1\le k\le r$, le coefficient de degré $k$ donne

$$u_k+v_k=1-\sum_{j=1}^{k-1}u_jv_{k-j}.$$

Par récurrence forte, la somme de droite est entière : elle est vide pour $k=1$, et ne fait intervenir que des indices strictement inférieurs à $k$. Ainsi $u_k+v_k$ est un entier compris entre $0$ et $1$. Comme $u_kv_k=0$, **$u_k$ et $v_k$ appartiennent à $\{0,1\}$.**

### Q13
#### Solution

**I.B.2) e)** Pour $r<k\le s$, on a

$$v_k=1-\sum_{j=1}^{r}u_jv_{k-j}.$$

Par récurrence, $v_k$ est entier, et il appartient à $[0,1]$ par positivité. Tous les coefficients des deux facteurs valent donc $0$ ou $1$. Comme les facteurs sont supposés de degrés non nuls et ont leurs coefficients extrêmes égaux à $1$, les entiers $U(1)$ et $V(1)$ sont au moins égaux à $2$. Or

$$U(1)V(1)=n,$$

ce qui contredit la primalité de $n$. Par Q9, **la loi uniforme n'est pas décomposable pour $n$ premier.**

## Partie II — Variables infiniment divisibles : exemples

## II.A — Variables bornées

### Q14
#### Solution

**II.A.1)** Pour tout $m\ge1$, prenons $m$ variables constantes égales à $a/m$. Elles sont indépendantes, de même loi, et leur somme vaut $a$. **Une constante est infiniment divisible.**

### Q15
#### Solution

**II.A.2) a)** Notons $q=\mathbb P(X_1>M/n)$. Par indépendance et identité des lois,

$$q^n\le\mathbb P\left(\sum_{i=1}^nX_i>M\right)=0.$$

Ainsi chaque $X_i$ est presque sûrement majorée par $M/n$. En appliquant le même argument aux $-X_i$, dont la somme a la loi de $-X$, on obtient

$$\boxed{|X_i|\le M/n\quad\text{presque sûrement}.}$$

### Q16
#### Solution

**II.A.2) b)** Les variables sont presque sûrement bornées. Par indépendance,

$$\begin{aligned}
\operatorname{Var}(X)&=n\operatorname{Var}(X_1)\\
&\le n\mathbb E(X_1^2)\\
&\le M^2/n.
\end{aligned}$$

### Q17
#### Solution

**II.A.3)** L'infinie divisibilité donne la borne de Q16 pour tout $n\ge1$. La variance de $X$ est donc nulle. **$X=\mathbb E(X)$ presque sûrement.**

## II.B — Étude du caractère infiniment divisible de quelques variables entières

### Q18
#### Solution

**II.B.1)** Une variable binomiale est bornée. Si $n\ge1$ et $0<p<1$, sa variance $np(1-p)$ est strictement positive. Par Q17, **elle n'est pas infiniment divisible**. Les lois binomiales dégénérées ($p=0$, $p=1$, ou $n=0$ si on l'autorise) sont constantes et donc infiniment divisibles.

### Q19
#### Solution

**II.B.2)** La génératrice d'une loi de Poisson de paramètre $\mu$ est $\exp(\mu(t-1))$, par la série exponentielle. En multipliant les génératrices des $X_i$ indépendantes, on obtient

$$G_{\sum_{i=1}^n X_i}(t)=\exp\left((t-1)\sum_{i=1}^n\lambda_i\right).$$

Par Q1, **la somme suit la loi de Poisson de paramètre $\sum_{i=1}^n\lambda_i$.**

### Q20
#### Solution

**II.B.3)** Pour chaque $m\ge1$, la somme de $m$ variables indépendantes de loi $\mathcal P(\lambda/m)$ suit la loi $\mathcal P(\lambda)$, d'après Q19. **La loi de Poisson est infiniment divisible.**

### Q21
#### Solution

**II.B.4)** Notons $\lambda_i$ le paramètre de $X_i$. Pour $m\ge1$, prenons sur un espace produit des variables $N_{i,j}$ mutuellement indépendantes de lois $\mathcal P(\lambda_i/m)$, avec $1\le i\le r$ et $1\le j\le m$. Les sommes de lignes $\sum_j N_{i,j}$ sont indépendantes et de lois respectives $\mathcal P(\lambda_i)$. Par colonnes, les variables $Y_j=\sum_{i=1}^r iN_{i,j}$ sont indépendantes et de même loi. Ainsi

$$\boxed{\sum_{i=1}^r iX_i\ \sim\ \sum_{j=1}^m Y_j.}$$

La construction valant pour tout $m$, **la somme pondérée est infiniment divisible.**

## II.C — Séries de variables aléatoires à valeurs entières

### Q22
#### Solution

**II.C.1) a)** En retranchant la partie commune $A\cap B$,

$$\mathbb P(A)-\mathbb P(B)=\mathbb P(A\cap B^c)-\mathbb P(A^c\cap B).$$

L'inégalité triangulaire donne

$$\boxed{|\mathbb P(A)-\mathbb P(B)|\le\mathbb P(A\cap B^c)+\mathbb P(A^c\cap B).}$$

### Q23
#### Solution

**II.C.1) b)** Appliquons Q22 à $\{X=k\}$ et $\{Y=k\}$. Pour $|t|\le1$,

$$\begin{aligned}
|G_X(t)-G_Y(t)|
&\le\sum_{k\ge0}|\mathbb P(X=k)-\mathbb P(Y=k)|\\
&\le\sum_{k\ge0}\mathbb P(X=k,Y\ne k)+\sum_{k\ge0}\mathbb P(Y=k,X\ne k)\\
&=2\mathbb P(X\ne Y).
\end{aligned}$$

Chacune des deux dernières sommes correspond à une partition de $\{X\ne Y\}$.

### Q24
#### Solution

**II.C.2) a)** L'événement $Z_n$ est l'union des $\{U_i\ne0\}$ pour $i\ge n$, d'où $Z_{n+1}\subset Z_n$. Par sous-additivité,

$$0\le\mathbb P(Z_n)\le\sum_{i\ge n}\mathbb P(U_i\ne0).$$

**La borne supérieure tend vers zéro**, comme reste d'une série convergente.

### Q25
#### Solution

**II.C.2) b)** L'événement « une infinité de $U_i$ sont non nuls » est $\bigcap_{n\ge1} Z_n$. Par continuité décroissante, sa probabilité est $\lim_n\mathbb P(Z_n)=0$. **Presque sûrement, seuls un nombre fini d'indices donnent une valeur non nulle.**

### Q26
#### Solution

**II.C.2) c)** Par Q25, $S_n$ est presque sûrement stationnaire à partir d'un certain rang. Sa limite $S$ est définie presque sûrement ; on peut la poser égale à $0$ sur l'événement exceptionnel. Hors de $Z_{n+1}$, on a $S_n=S$. Par Q23,

$$\boxed{\sup_{|t|\le1}|G_{S_n}(t)-G_S(t)|\le 2\mathbb P(Z_{n+1})\longrightarrow0.}$$

### Q27
#### Solution

**II.C.3) a)** Pour $x\ge0$, $1-e^{-x}\le x$. Donc

$$\mathbb P(X_i\ne0)=1-e^{-\lambda_i}\le\lambda_i.$$

**La série converge** par comparaison à $\sum_i\lambda_i$.

### Q28
#### Solution

**II.C.3) b)** Par Q25, $\sum_iX_i$ a presque sûrement un nombre fini de termes non nuls. Notons $S$ sa somme et $\Lambda_n=\sum_{i=1}^n\lambda_i$. Par Q19, la somme partielle a pour génératrice $\exp(\Lambda_n(t-1))$. Par Q26 et puisque $\Lambda_n\to\lambda$,

$$G_S(t)=\exp(\lambda(t-1))\qquad(|t|\le1).$$

**Ainsi $S\sim\mathcal P(\lambda)$.**

### Q29
#### Solution

**II.C.3) c)** Les événements $\{iX_i\ne0\}$ sont les $\{X_i\ne0\}$. La somme $X=\sum_{i\ge1}iX_i$ est donc presque sûrement finie. Par indépendance des termes et Q26 appliquée aux sommes pondérées,

$$\boxed{G_X(t)=\exp\left(\sum_{i\ge1}\lambda_i(t^i-1)\right)\qquad(|t|\le1).}$$

En effet, le produit fini donne l'exponentielle de la somme partielle à l'exposant, et celle-ci converge absolument puisque $|t^i-1|\le2$.

Pour $m\ge1$, formons une telle somme $W$ avec les paramètres $\lambda_i/m$. Alors $G_W^m=G_X$. La somme de $m$ copies indépendantes de $W$ a donc la loi de $X$. **$X$ est infiniment divisible.**

Pour justifier l'existence des Poisson indépendantes de paramètres sommables $\mu_i$ utilisés dans cette construction, on peut munir l'ensemble dénombrable des suites $x$ d'entiers naturels à support fini des masses

$$w(x)=e^{-\sum_i\mu_i}\prod_{i:x_i>0}\frac{\mu_i^{x_i}}{x_i!}.$$

La masse des suites nulles après le rang $h$ vaut $e^{-\sum_{i>h}\mu_i}$, par la série exponentielle, et tend vers $1$. En fixant les $k$ premières coordonnées et en sommant sur les suivantes de la même manière, on obtient pour marginale le produit des $k$ lois de Poisson prescrites.

## Partie III — Variables entières infiniment divisibles : étude générale

## III.A — Série entière auxiliaire

On note $p_k=\mathbb P(X=k)$, avec $p_0>0$.

### Q30
#### Solution

**III.A.1)** Pour $k\ge1$, la relation demandée équivaut à

$$\boxed{\lambda_k=\frac{kp_k-\sum_{j=1}^{k-1}j\lambda_jp_{k-j}}{kp_0}.}$$

Le dénominateur est non nul. Cette formule définit successivement tous les termes, à commencer par $\lambda_1=p_1/p_0$, et impose leur unicité.

### Q31
#### Solution

**III.A.2)** Après division de la relation de Q30 par le facteur approprié, on a $p_0\lambda_k=p_k-\sum_{j=1}^{k-1}(j/k)\lambda_jp_{k-j}$. Or $j/k\le1$ dans la somme et $p_\ell\le1-p_0$ pour $\ell\ge1$. Il vient

$$\begin{aligned}
p_0|\lambda_k|
&\le p_k+\sum_{j=1}^{k-1}|\lambda_j|p_{k-j}\\
&\le(1-p_0)\left(1+\sum_{j=1}^{k-1}|\lambda_j|\right).
\end{aligned}$$

### Q32
#### Solution

**III.A.3)** Posons $B_k=1+\sum_{j=1}^k|\lambda_j|$. Par Q31, $|\lambda_k|\le(1-p_0)B_{k-1}/p_0$, donc $B_k\le B_{k-1}/p_0$. Comme $B_0=1$, il vient

$$\boxed{1+\sum_{j=1}^k|\lambda_j|\le p_0^{-k}.}$$

### Q33
#### Solution

**III.A.4)** En particulier $|\lambda_k|\le p_0^{-k}$. Pour $|t|<p_0$, les $|\lambda_kt^k|$ sont majorés par les termes d'une série géométrique convergente. **Ainsi $\rho(X)\ge p_0$.**

### Q34
#### Solution

**III.A.5)** Posons $F=\exp(H_X)$. Cette fonction admet un développement en série entière pour $|t|<\rho(X)$ : pour $0<h<\rho(X)$, le développement de $p_0\exp(\sum_{j\ge1}\lambda_jt^j)$ par la série exponentielle est absolument sommable sur $|t|\le h$, avec majorant

$$p_0\exp\left(\sum_{j\ge1}|\lambda_j|h^j\right).$$

On peut donc regrouper les puissances de $t$. Notons $c_k$ les coefficients obtenus. On a $c_0=p_0$. De $F'=H_X'F$, on tire, par produit de Cauchy,

$$kc_k=\sum_{j=1}^k j\lambda_jc_{k-j}.$$

Cette récurrence détermine les $c_k$ à partir de $c_0$ et elle est vérifiée par les $p_k$. Ainsi $c_k=p_k$ pour tout $k$. La série de $G_X$ converge donc sur tout l'intervalle demandé et l'on y a

$$\begin{aligned}
G'_X(t)&=H'_X(t)G_X(t),\\
G_X(t)&=\exp(H_X(t)).
\end{aligned}$$

### Q35
#### Solution

**III.A.6)** L'indépendance donne $\mathbb P(X+Y=0)=\mathbb P(X=0)\mathbb P(Y=0)>0$. Au voisinage de zéro, Q2 et Q34 donnent

$$e^{H_{X+Y}(t)}=e^{H_X(t)+H_Y(t)}.$$

L'exponentielle réelle est injective. Les séries de $H_{X+Y}$ et de $H_X+H_Y$ coïncident donc coefficient par coefficient. La seconde converge pour $|t|<\min(\rho(X),\rho(Y))$ ; il en est donc de même de la première et, sur cet intervalle,

$$\boxed{H_{X+Y}(t)=H_X(t)+H_Y(t).}$$

## III.B — Variables aléatoires entières $\lambda$-positives

### Q36
#### Solution

**III.B.1)** Tous les termes de la récurrence définissant $kp_k$ sont positifs ou nuls. En gardant celui d'indice $k$, on obtient $kp_k\ge k\lambda_kp_0$. Ainsi

$$\boxed{0\le\lambda_k\le p_k/p_0.}$$

La série des $\lambda_k$ converge, sa somme étant majorée par $(1-p_0)/p_0$.

### Q37
#### Solution

**III.B.2)** Par Q36, la série de $H_X$ converge normalement sur $[-1,1]$, de même que celle de $G_X$ puisque $\sum p_k=1$. Le rayon $\rho(X)$ est au moins $1$. L'identité de Q34 sur $]-1,1[$ s'étend par continuité :

$$\boxed{G_X(t)=\exp(H_X(t))\qquad(-1\le t\le1).}$$

En $t=1$, la génératrice vaut $1$, donc $H_X(1)=0$ et

$$\boxed{\sum_{k\ge1}\lambda_k=-\ln p_0.}$$

### Q38
#### Solution

**III.B.3)** Prenons des $X_i$ indépendantes de lois $\mathcal P(\lambda_i)$, ce qui est possible par Q29. Leur somme pondérée a pour génératrice l'exponentielle de $\sum_{i\ge1}\lambda_i(t^i-1)$. Par Q37, cet exposant est $H_X(t)$. Les génératrices coïncident, d'où

$$\boxed{X\sim\sum_{i\ge1}iX_i.}$$

## III.C — Caractérisation des variables entières infiniment divisibles

Dans Q39 à Q46, $X$ est infiniment divisible. Notons $S_n=\sum_{j=1}^n X_{n,j}$, de même loi que $X$, et $p_{n,k}=\mathbb P(X_{n,1}=k)$.

### Q39
#### Solution

**III.C.1) a)** Si $q=\mathbb P(X_{n,1}<0)$, l'événement où tous les termes sont strictement négatifs a pour probabilité $q^n$ et implique $S_n<0$. Or $\mathbb P(S_n<0)=0$. Ainsi **$X_{n,1}\ge0$ presque sûrement.**

### Q40
#### Solution

**III.C.1) b)** Par positivité presque sûre, $S_n=0$ équivaut presque sûrement à la nullité de tous les termes. Par indépendance,

$$\boxed{p_{n,0}^{\,n}=p_0>0.}$$

En particulier $p_{n,0}>0$.

### Q41
#### Solution

**III.C.1) c)** Fixons $i$. Si $X_{n,i}\notin\mathbb N$ et si tous les autres termes sont nuls, alors $S_n\notin\mathbb N$. Par indépendance,

$$\mathbb P(X_{n,i}\notin\mathbb N)\,p_{n,0}^{\,n-1}\le\mathbb P(S_n\notin\mathbb N)=0.$$

Le second facteur à gauche étant non nul, **chaque $X_{n,i}$ est presque sûrement à valeurs dans $\mathbb N$.**

### Q42
#### Solution

**III.C.2) a)** Par Q40,

$$\boxed{p_{n,0}=\exp\left(\frac{\ln p_0}{n}\right)\longrightarrow1.}$$

### Q43
#### Solution

**III.C.2) b)** Pour $i\ge1$, on a $0\le p_{n,i}\le1-p_{n,0}$. Par Q42, **$p_{n,i}\to0$.**

### Q44
#### Solution

**III.C.3) a)** Les séries auxiliaires des $n$ termes de $S_n$ sont définies d'après Q40 et Q41 et sont identiques puisque les lois le sont. Par Q35, leur somme est celle de $S_n$, donc celle de $X$. Ainsi, comme séries entières,

$$\boxed{nH_n=H_X.}$$

En particulier les rayons de $H_n$ et $H_X$ sont égaux.

### Q45
#### Solution

**III.C.3) b)** Par Q44, le coefficient de degré $j\ge1$ de $H_n$ est $\lambda_j/n$. En appliquant la relation de III.A.1 à $X_{n,1}$ et en multipliant par $n$, on obtient

$$\boxed{knp_{n,k}=\sum_{j=1}^k j\lambda_jp_{n,k-j}.}$$

### Q46
#### Solution

**III.C.4)** À $k$ fixé, les termes d'indice $j<k$ à droite de Q45 tendent vers zéro par Q43. Celui d'indice $k$ tend vers $k\lambda_k$ par Q42. Il en résulte

$$\boxed{np_{n,k}\longrightarrow\lambda_k.}$$

Cette limite est positive ou nulle pour chaque $k$. **$X$ est $\lambda$-positive.**

**III.C.5) Conclusion**

### Q47
#### Solution

**III.C.5) a)** Pour une loi sur $\mathbb N$ telle que $p_0>0$, Q46 montre **(i) $\Rightarrow$ (ii)** ; Q36 et Q38 donnent **(ii) $\Rightarrow$ (iii)** avec des paramètres sommables ; Q29 donne **(iii) $\Rightarrow$ (i)**. Les trois propriétés sont donc équivalentes.

### Q48
#### Solution

**III.C.5) b)** Soit $d=\min\{k\ge1:\mathbb P(X=k)>0\}$. Alors $Y=X-d$ est presque sûrement à valeurs dans $\mathbb N$ et possède un atome en zéro. L'infinie divisibilité est invariante par translation réelle : pour translater la somme de $m$ termes de $c$, il suffit d'ajouter $c/m$ à chacun, et la translation inverse donne la réciproque.

Ainsi **$X$ est infiniment divisible si et seulement si $X-d$ est $\lambda$-positive**, ou encore si et seulement si l'on a une représentation

$$\boxed{X\sim d+\sum_{i\ge1}iX_i}$$

avec des Poisson indépendantes de paramètres positifs ou nuls et sommables.

### Q49
#### Solution

**III.C.5) c)** Ici $d=1$. Posons $q=1-p$. La variable $Y=X-1$ vérifie $\mathbb P(Y=k)=pq^k$ pour $k\ge0$, donc $G_Y(t)=p/(1-qt)$ au voisinage de zéro. On en déduit

$$H_Y(t)=\ln p+\sum_{k\ge1}\frac{q^k}{k}t^k$$

par le développement de $-\ln(1-qt)$. Tous les coefficients non constants sont positifs. Par Q47 et Q48, **la variable géométrique sur $\mathbb N^*$ est infiniment divisible.**

## Bilan

La loi uniforme sur $\{0,\ldots,n-1\}$ est décomposable exactement lorsque $n$ est composé. Parmi les lois bornées, seules les constantes presque sûres sont infiniment divisibles. Sur $\mathbb N$, après soustraction du plus petit atome, les lois infiniment divisibles sont exactement les lois des sommes $\sum_{i\ge1}iX_i$ de comptages de Poisson indépendants de paramètres sommables.

# X MP — Deuxième composition de mathématiques 1999 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L’épreuve dure quatre heures et se compose de cinq parties. Elle construit les **fractions continues** des irrationnels à l’aide de récurrences, de matrices et de la partie entière.

- **Première partie (Q1 à Q3)** — Une récurrence linéaire à coefficients constants donne une première suite d’approximations. Cette partie est indépendante.
- **Deuxième partie (Q4 à Q7)** — Le polynôme minimal mesure le degré algébrique. Les homographies à coefficients entiers et de déterminant $\pm1$ laissent ce degré invariant.
- **Troisième partie (Q8 à Q10)** — Les deux colonnes du produit matriciel donnent les récurrences. Son déterminant permet de comparer les fractions successives, puis d’établir la convergence et l’irrationalité de la limite.
- **Quatrième partie (Q11 et Q12)** — L’application $F$ retire le premier coefficient de la fraction continue. La périodicité fournit une équation quadratique.
- **Cinquième partie (Q13 et Q14)** — Une estimation de l’écart entre deux irrationnels dont les itérés ont les mêmes parties entières mène à la construction et à l’unicité du développement.

Commencer par les calculs directs des Q1 à Q4 et des Q8 à Q9 permet de mettre en place les outils. Garder du temps pour Q7, où l’intégralité impose une divisibilité supplémentaire, et pour Q10 et Q13, où les estimations strictes sont décisives. En cas de blocage, déplier une indication, reprendre le calcul, puis consulter la solution.

## Première partie

**Rappel de cours.** Une récurrence linéaire d’ordre deux est déterminée par ses deux premiers termes. Pour une récurrence homogène à coefficients constants, on cherche d’abord les suites géométriques qui la vérifient. Si les deux racines caractéristiques sont distinctes, leurs puissances donnent deux suites indépendantes et les données initiales fixent les deux coefficients de leur combinaison.

Dans un quotient de telles combinaisons, la racine de plus grand module fournit le facteur à extraire. Les puissances du rapport des deux racines tendent alors vers zéro.

### Q1

> [!INDICATION]
> Chercher des solutions géométriques de la récurrence et déterminer leurs bases.

> [!INDICATION]
> Calculer la combinaison qui convient à $(q_n)$. Comparer ensuite les valeurs initiales de $(p_n)$ à des termes successifs de $(q_n)$.

#### Solution

Les racines distinctes du polynôme caractéristique $X^2-\alpha X-1$ sont

$$t_+=\frac{\alpha+\sqrt{\alpha^2+4}}{2}$$

$$t_-=\frac{\alpha-\sqrt{\alpha^2+4}}{2}$$

Les suites de termes $t_+^n$ et $t_-^n$ vérifient la récurrence, ainsi que leurs combinaisons linéaires. La combinaison ci-dessous vaut $1$ au rang zéro et $\alpha$ au rang un, puisque la somme des racines vaut $\alpha$. L’unicité de la suite définie par ces données donne, pour $n\geq0$,

$$\boxed{q_n=\frac{t_+^{n+1}-t_-^{n+1}}{t_+-t_-}}$$

Les suites $(p_n)_{n\geq0}$ et $(q_{n+1})_{n\geq0}$ obéissent à la même récurrence et ont les mêmes deux premiers termes, $\alpha$ et $\alpha^2+1$. Ainsi,

$$\boxed{p_n=\frac{t_+^{n+2}-t_-^{n+2}}{t_+-t_-}}$$

### Q2

> [!INDICATION]
> Comparer les modules des deux racines en utilisant leur produit. Factoriser ensuite les puissances de la racine dominante dans le quotient.

#### Solution

Le produit des racines vaut $-1$ et $t_+>1$ puisque $\alpha>0$. Par suite, $|t_-/t_+|<1$. En divisant le numérateur et le dénominateur de $r_n$ par $t_+^{n+1}$ dans le quotient des expressions de Q1, on obtient

$$r_n=t_+\frac{1-(t_-/t_+)^{n+2}}{1-(t_-/t_+)^{n+1}}$$

$$\boxed{\lambda=\frac{\alpha+\sqrt{\alpha^2+4}}{2}}$$

> [!METHODE]
> Dans une récurrence, « dominante » désigne la racine de plus grand module. Ici le rapport $t_-/t_+$ est négatif, mais sa valeur absolue est strictement inférieure à $1$. La factorisation fait apparaître directement la convergence du quotient.

### Q3

> [!INDICATION]
> Remplacer $\lambda$ par une fraction irréductible dans l’équation caractéristique. Examiner la divisibilité par le dénominateur, puis utiliser le terme constant de l’équation.

#### Solution

Supposons $\alpha$ entier et $\lambda=a/b$ sous forme irréductible, avec $b>0$. L’équation caractéristique donne

$$a^2=\alpha ab+b^2$$

Ainsi $b$ divise $a^2$. Comme $a$ et $b$ sont premiers entre eux, $b=1$. L’entier $\lambda>1$ devrait alors vérifier $\lambda(\lambda-\alpha)=1$, ce qui est impossible. **La limite est irrationnelle pour tout entier $\alpha>0$.**

## Deuxième partie

**Rappel de cours.** Dans $\mathbb Q[X]$, la division euclidienne par un polynôme non nul fournit un reste de degré strictement inférieur à celui du diviseur. Si le dividende et le diviseur s’annulent en un même point, leur reste s’y annule aussi. C’est le mécanisme de minimalité utilisé en Q4.

Une homographie est une fonction de la forme $X\mapsto(aX+b)/(cX+d)$ là où le dénominateur est non nul. L’action sur le vecteur de coordonnées $(x,1)$ permet de retrouver la formule de composition par un simple produit matriciel.

### Q4

> [!INDICATION]
> Choisir un polynôme annulateur de degré minimal. Que se passerait-il s’il se factorisait en deux polynômes de degrés strictement positifs ?

> [!INDICATION]
> Pour établir l’unicité, diviser un second polynôme annulateur par celui que l’on vient de choisir et évaluer le reste en $x$.

#### Solution

Parmi les polynômes rationnels non nuls qui s’annulent en $x$, choisissons-en un de degré minimal et normalisons-le pour qu’il soit unitaire. Son degré est au moins deux, puisque $x$ est irrationnel. Une factorisation en deux polynômes de degrés strictement positifs ferait de $x$ une racine de l’un des facteurs, de degré inférieur. Le polynôme choisi est donc irréductible.

Si $R$ est un polynôme annulateur de $x$, le reste de sa division euclidienne par le polynôme choisi s’annule en $x$. Par minimalité, ce reste est nul. Tout polynôme annulateur est donc divisible par le polynôme choisi. Un autre polynôme annulateur unitaire et irréductible lui serait ainsi égal. **Le polynôme $P_x$ existe et est unique.**

> [!METHODE]
> Pour obtenir l’unicité d’un objet minimal, chercher une propriété qui le relie à tous les objets du même type. Ici cette propriété est la divisibilité de tout polynôme annulateur par $P_x$. La normalisation unitaire élimine ensuite la liberté de multiplier par une constante.

### Q5

> [!INDICATION]
> Pour a), examiner séparément les cas $c=0$ et $c\ne0$. Si l’image était rationnelle, quelle relation à coefficients rationnels vérifierait $x$ ?

> [!INDICATION]
> Pour b), suivre les coordonnées du vecteur $(x,1)$ sous deux produits successifs. Utiliser ensuite l’inverse de la matrice pour la bijectivité.

> [!INDICATION]
> Pour le noyau, écrire la condition de point fixe sous forme polynomiale. Combien de zéros possède ce polynôme quand la matrice appartient au noyau ?

#### Solution

**a)** Soit $g=\begin{pmatrix}a&b\\c&d\end{pmatrix}$ dans $G$. Si $c\ne0$, l’égalité $cx+d=0$ rendrait $x$ rationnel. Si $c=0$, le déterminant impose $d\ne0$. Le quotient $T_g(x)$ est donc défini.

Si $T_g(x)=r$ était rationnel, on aurait

$$(a-rc)x=rd-b$$

L’irrationalité de $x$ impose $a=rc$ puis $b=rd$. Ces relations contredisent $ad-bc\ne0$. **Pour tout $x\in E$, l’image $T_g(x)$ appartient à $E$.**

**b)** On a, pour $x\in E$,

$$g\begin{pmatrix}x\\1\end{pmatrix}=(cx+d)\begin{pmatrix}T_g(x)\\1\end{pmatrix}$$

En appliquant cette identité d’abord à $h$, puis à $g$, et en prenant le quotient des coordonnées, on obtient

$$T_{gh}=T_g\circ T_h$$

Comme $T_{I_2}$ est l’identité, $T_{g^{-1}}$ est l’inverse de $T_g$. L’application est donc un homomorphisme dans le groupe des permutations de $E$.

Si $T_g$ est l’identité, $cX^2+(d-a)X-b$ s’annule sur l’ensemble infini $E$. Ses coefficients sont nuls. On a ainsi $c=b=0$ et $d=a$. La condition sur le déterminant donne $a^2=1$. Les deux matrices correspondantes agissent bien par l’identité, d’où

$$\boxed{\ker(g\mapsto T_g)=\{I_2,-I_2\}}$$

### Q6

> [!INDICATION]
> Exprimer $x$ à partir de $y=T_g(x)$, puis remplacer $x$ dans le polynôme minimal et éliminer le dénominateur.

> [!INDICATION]
> Utiliser la bijectivité sur $E$ pour vérifier que le polynôme obtenu est non nul. Refaire le raisonnement avec l’homographie inverse pour comparer les degrés.

#### Solution

Posons $y=T_g(x)$. L’inverse de $g$ est proportionnel à $\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$, donc $x=(dy-b)/(a-cy)$ avec $a-cy\ne0$. Le polynôme

$$R(Y)=(a-cY)^{d_x}P_x\!\left(\frac{dY-b}{a-cY}\right)$$

est obtenu en développant le membre de droite. Il est à coefficients rationnels, de degré au plus $d_x$, et s’annule en $y$. Il est non nul. En effet, si $R$ était identiquement nul, $P_x$ s’annulerait en $T_{g^{-1}}(z)$ pour tout $z\in E$, donc sur tout $E$ par Q5.

Comme $y$ est irrationnel par Q5, $R$ a au moins le degré deux. Ainsi $y$ est algébrique et $d_y\leq d_x$ par Q4. Le même argument appliqué à $g^{-1}$ donne $d_x\leq d_y$. Finalement,

$$\boxed{d_{T_g(x)}=d_x}$$

> [!METHODE]
> Si $P_x(X)=\sum_{k=0}^{d_x}p_kX^k$, chaque monôme donne dans $R$ un terme $p_k(dY-b)^k(a-cY)^{d_x-k}$. Les exposants s’additionnent en $d_x$, d’où la borne sur le degré. Pour obtenir une égalité, la même borne s’applique après avoir échangé les rôles de $x$ et de $y$.

### Q7

> [!INDICATION]
> Rationaliser le dénominateur pour séparer une partie rationnelle et un multiple rationnel de $\sqrt m$. Développer le carré et étudier sa partie en $\sqrt m$.

> [!INDICATION]
> Le carré entier fournit une condition de divisibilité sur le dénominateur rationalisé. En revenant à l’équation $y(cx+d)=ax+b$, chercher une autre divisibilité, cette fois sur $d$.

#### Solution

Le nombre $x=\sqrt m$ est irrationnel. En effet, si son écriture réduite était $a_0/b_0$, la relation $a_0^2=mb_0^2$ imposerait $b_0=1$, puis $m$ serait un carré entier.

Posons $\varepsilon=ad-bc$ et $D=d^2-mc^2$. Le nombre $D$ est un entier non nul puisque les deux facteurs $d+cx$ et $d-cx$ sont non nuls par Q5. En multipliant par $d-cx$ au numérateur et au dénominateur, on obtient

$$T_g(x)=\frac{bd-mac+\varepsilon x}{D}$$

Si le carré de cette expression est entier, le coefficient de $x$ dans le développement, après substitution de $m$ à $x^2$, est nul, puisque $x$ est irrationnel. Comme $\varepsilon\ne0$, cela force $bd-mac=0$. Pour $y=T_g(x)$, il vient alors

$$y=\frac{\varepsilon x}{D}$$

$$y^2=\frac{m}{D^2}$$

Ainsi $D^2$ divise $m$. En écrivant $D(ax+b)=\varepsilon x(cx+d)$ et en identifiant les coefficients de $x$, on obtient $Da=\varepsilon d$. Donc $D$ divise $d$. Il s’ensuit que $D^2$ divise $d^2-mc^2$, c’est-à-dire $D$. Ainsi $|D|=1$.

Les deux signes sont réalisés par $I_2$ et par $\operatorname{diag}(-1,1)$. Les seules valeurs cherchées sont donc

$$\boxed{y\in\{-\sqrt m,\sqrt m\}}$$

> [!PIEGE]
> Conserver les deux informations sur $D$. Le carré entier fournit $D^2\mid m$. Le déterminant unitaire en valeur absolue et l’identité des coefficients donnent $D\mid d$. C’est leur combinaison qui impose la valeur absolue de $D$, pour tout entier positif $m$ non carré.

## Troisième partie

**Rappel de cours.** Pour toute matrice $M$ à deux colonnes, le produit de $M$ par le premier vecteur de la base canonique extrait sa première colonne. Le produit par le second extrait l’autre colonne. Ici, une colonne du produit au rang $n$ redonne la colonne qui définit la fraction au rang précédent.

Un emboîtement d’intervalles fermés dont les longueurs tendent vers zéro caractérise une limite. L’écart entre deux fractions rationnelles distinctes possède aussi une borne inférieure arithmétique, issue de leur mise au même dénominateur. En Q10, cette borne s’oppose à la précision obtenue par l’emboîtement.

### Q8

> [!INDICATION]
> Appliquer le dernier facteur au second vecteur de la base canonique. Utiliser ensuite les deux colonnes du produit de rang $n-1$ pour calculer celle du rang $n$.

#### Solution

Notons $M_n=A(u_0)\cdots A(u_n)$. Sa première colonne est $\begin{pmatrix}p_n\\q_n\end{pmatrix}$. Comme $A(u_n)\begin{pmatrix}0\\1\end{pmatrix}=\begin{pmatrix}1\\0\end{pmatrix}$, la seconde colonne de $M_n$, pour $n\geq1$, est la première colonne de $M_{n-1}$. Ainsi,

$$M_n=\begin{pmatrix}p_n&p_{n-1}\\q_n&q_{n-1}\end{pmatrix}$$

Pour $n\geq2$, la première colonne de $M_n=M_{n-1}A(u_n)$ donne

$$\boxed{p_n=u_np_{n-1}+p_{n-2}}$$

$$\boxed{q_n=u_nq_{n-1}+q_{n-2}}$$

Le produit à un facteur donne $p_0=u_0$ et $q_0=1$. Celui à deux facteurs donne $p_1=u_0u_1+1$ et $q_1=u_1$.

### Q9

> [!INDICATION]
> Mettre la différence au même dénominateur. Reconnaître le numérateur à l’aide des deux colonnes calculées en Q8, puis exploiter la multiplicativité du déterminant.

#### Solution

Les conditions initiales et la récurrence de Q8 donnent $q_n\geq1$ pour tout $n\geq0$. Comme chaque matrice $A(u_k)$ a pour déterminant $-1$, pour $n\geq1$,

$$p_nq_{n-1}-p_{n-1}q_n=(-1)^{n+1}$$

On divise par $q_nq_{n-1}$ et l’on obtient

$$\boxed{r_n-r_{n-1}=\frac{(-1)^{n+1}}{q_nq_{n-1}}}$$

> [!METHODE]
> Le rang $n$ correspond à $n+1$ facteurs. Pour contrôler le signe, vérifier le rang $1$ directement avec $r_1=u_0+1/u_1$ et $r_0=u_0$. L’écart est alors positif, conformément au signe du produit de deux déterminants égaux à $-1$.

### Q10

> [!INDICATION]
> Pour a), établir la croissance des dénominateurs. Étudier le signe et le module des écarts successifs pour placer $r_{n+2}$ par rapport à $r_n$ et $r_{n+1}$.

> [!INDICATION]
> Pour b), écrire la limite supposée rationnelle sous la forme $a/b$. Mettre la différence avec $r_n$ au même dénominateur et examiner son numérateur entier.

> [!INDICATION]
> Pour c), repartir de l’encadrement obtenu au premier rang et vérifier où se trouvent ses bornes par rapport aux entiers consécutifs.

#### Solution

**a)** Pour $n\geq2$, la récurrence et $u_n\geq1$ donnent $q_n\geq q_{n-1}+q_{n-2}$. En particulier, $q_n\geq q_{n-1}+1$, d’où $q_n\to+\infty$. Les écarts $r_n-r_{n-1}$ alternent de signe par Q9. Leurs modules décroissent strictement vers zéro, puisque $q_{n+1}>q_{n-1}$ pour $n\geq1$.

Par conséquent, $r_{n+2}$ est strictement entre $r_n$ et $r_{n+1}$. Les intervalles fermés de bornes $r_n$ et $r_{n+1}$ sont emboîtés et leurs longueurs tendent vers zéro. Ils ont un unique point commun, noté $\lambda(u)$, vers lequel tend la suite $(r_n)$. Deux emboîtements successifs excluent chacune des deux bornes du premier intervalle considéré. Ainsi, pour tout $n\geq0$,

$$0<|\lambda(u)-r_n|$$

$$|\lambda(u)-r_n|<\frac{1}{q_nq_{n+1}}$$

**b)** Si $\lambda(u)=a/b$ avec $a\in\mathbb Z$ et $b\in\mathbb N^*$, alors $aq_n-bp_n$ est un entier non nul par l’inégalité stricte de a). Donc

$$\left|\lambda(u)-r_n\right|\geq\frac{1}{bq_n}$$

La majoration de a) imposerait $q_{n+1}<b$ pour tout $n$, en contradiction avec $q_n\to+\infty$. **La limite $\lambda(u)$ est irrationnelle.**

**c)** L’encadrement strict de a) au rang zéro donne $\lambda(u)>r_0$ et $\lambda(u)<r_1$. Or $r_0=u_0$ et $r_1=u_0+1/u_1$. Comme $1/u_1\leq1$, on en déduit

$$\boxed{E(\lambda(u))=u_0}$$

> [!PIEGE]
> La stricte inclusion entre les bornes joue deux rôles. En b), elle garantit que le numérateur entier de l’écart est non nul. En c), elle exclut précisément l’entier $u_0+1$ si $u_1=1$, cas où cet entier est la première borne supérieure.

## Quatrième partie

**Rappel de cours.** Pour un réel $x$, sa partie fractionnaire est $x-E(x)$ et appartient à $[0,1[$. Lorsqu’elle est non nulle, son inverse est strictement supérieur à $1$. Pour un rationnel $a/b$ de dénominateur positif, la soustraction de la partie entière revient à prendre le reste de la division euclidienne de $a$ par $b$. Cette propriété reste valable si $a$ est négatif.

La relation de décalage associe à chaque coefficient une homographie. Une période correspond à une composition qui fixe la valeur de la fraction continue.

### Q11

> [!INDICATION]
> Pour un irrationnel, étudier la nature de sa partie fractionnaire puis celle de son inverse.

> [!INDICATION]
> Pour un rationnel, exprimer la partie fractionnaire avec le reste d’une division euclidienne. Suivre le dénominateur après réduction à chaque itération.

#### Solution

Si $x$ est irrationnel, $x-E(x)$ est irrationnel et non nul. Son inverse est encore irrationnel. Par récurrence, tous les itérés de $x$ sont définis.

Un entier est exclu du domaine de $F$. Pour un rationnel non entier $x=a/b$ écrit sous forme irréductible avec $b>0$, posons $s=a-bE(x)$. Par définition de la partie entière, $0<s<b$. On a

$$F(x)=\frac{b}{s}$$

Le dénominateur après réduction est au plus $s$, donc strictement inférieur à $b$. La descente des dénominateurs positifs atteint un entier en un nombre fini d’étapes, et l’itération s’arrête. **Tous les itérés d’ordre strictement positif sont définis exactement pour $x\in E$.**

> [!METHODE]
> À chaque étape où la valeur est rationnelle non entière, le dénominateur réduit est un entier positif qui décroît strictement. Choisir cette quantité comme mesure donne une preuve d’arrêt y compris pour une valeur initiale négative.

### Q12

> [!INDICATION]
> Pour a) et b), isoler le premier facteur matriciel. Former le quotient, vérifier que le passage à la limite est licite, puis utiliser Q10c.

> [!INDICATION]
> Pour c), parcourir une période complète à l’aide de la relation de décalage. Traduire la condition de point fixe par une équation et identifier son coefficient de plus haut degré.

> [!INDICATION]
> Pour d), décaler jusqu’au début de la période. Relier la limite de cette suite à la limite initiale par une composition d’homographies et se ramener à Q6.

#### Solution

**a)** Pour $n\geq1$, isoler le premier facteur $A(u_0)$ dans le produit qui définit $(p_n,q_n)$ donne

$$\begin{pmatrix}p_n\\q_n\end{pmatrix}=A(u_0)\begin{pmatrix}p'_{n-1}\\q'_{n-1}\end{pmatrix}$$

$$\boxed{p_n=u_0p'_{n-1}+q'_{n-1}}$$

$$\boxed{q_n=p'_{n-1}}$$

**b)** Les relations précédentes donnent $r_n=u_0+1/r'_{n-1}$. D’après Q10, la suite décalée $u'$ a une limite $\lambda(u')>u_1\geq1$. On peut donc passer à la limite dans le quotient et obtenir

$$\lambda(u)=u_0+\frac{1}{\lambda(u')}$$

Puisque $E(\lambda(u))=u_0$, on en déduit

$$\boxed{\lambda(u')=F(\lambda(u))}$$

**c)** Pour $k\geq0$, posons $u^{(k)}=(u_{k+j})_{j\geq0}$ et $L_k=\lambda(u^{(k)})$. La relation de b) donne $L_k=T_{A(u_k)}(L_{k+1})$. Si $u$ est de période $\ell\geq1$, on a $L_\ell=L_0$. Posons

$$\begin{pmatrix}a&b\\c&d\end{pmatrix}=A(u_0)\cdots A(u_{\ell-1})$$

La composition des relations aux rangs $0$ à $\ell-1$ et Q5 montrent que $L_0$ est un point fixe de l’homographie associée à ce produit. En multipliant par le dénominateur, non nul par Q5a, on obtient

$$cL_0^2+(d-a)L_0-b=0$$

Le coefficient $c$ vaut $q_{\ell-1}>0$, même pour $\ell=1$. Le polynôme a donc degré deux et $L_0$ est irrationnel par Q10. Ainsi,

$$\boxed{d_{\lambda(u)}=2}$$

**d)** Si $u$ est périodique à partir d’un rang $N\geq1$, la suite $u^{(N)}$ est périodique et $d_{L_N}=2$ par c). On a

$$L_0=T_{A(u_0)\cdots A(u_{N-1})}(L_N)$$

Le produit appartient à $G$. Q6 donne donc **l’algébricité de $\lambda(u)$ et le degré deux**. Pour $N=0$, c) donne directement le résultat.

> [!PIEGE]
> Une condition de point fixe fournit un polynôme en multipliant le dénominateur. Pour garantir ici son degré deux, lire le coefficient de $X^2$ dans la première colonne de la matrice. Cette lecture couvre une période d’un seul terme, pour laquelle le coefficient vaut $1$.

## Cinquième partie

**Rappel de cours.** Pour comparer deux itérations, chercher une relation entre les écarts de deux rangs consécutifs. Lorsque les parties entières coïncident, soustraire ces parties entières laisse l’écart inchangé. L’inversion, elle, introduit un produit de deux parties fractionnaires.

Dans une construction par codage, on vérifie que la suite proposée est admissible, puis que le nombre reconstruit possède le code attendu. Si ce code détermine au plus un nombre, la vérification suffit pour conclure à l’existence.

### Q13

> [!INDICATION]
> Pour a), poser $x_k=F^k(x)$ et $y_k=F^k(y)$. Calculer l’écart au rang $k+1$ avec la différence de deux inverses, puis itérer l’identité.

> [!INDICATION]
> Pour b), borner d’abord l’écart au dernier rang grâce à la partie entière commune. Regrouper ensuite les parties fractionnaires de chaque orbite deux par deux, en utilisant la relation de réciprocité entre deux rangs.

#### Solution

**a)** Posons $x_k=F^k(x)$ et $y_k=F^k(y)$. Notons $a_k$ leur partie entière commune, $s_k=x_k-a_k$ et $t_k=y_k-a_k$. Les deux dernières quantités sont dans $]0,1[$. Par définition de $F$,

$$y_{k+1}-x_{k+1}=\frac{s_k-t_k}{s_kt_k}$$

Comme $t_k-s_k=y_k-x_k$, on obtient $y_k-x_k=-(y_{k+1}-x_{k+1})s_kt_k$. En itérant du rang $0$ au rang $n-1$, il vient

$$\boxed{y-x=(-1)^n\bigl(F^n(y)-F^n(x)\bigr)\prod_{k=0}^{n-1}\Bigl[\bigl(F^k(x)-E(F^k(x))\bigr)\bigl(F^k(y)-E(F^k(y))\bigr)\Bigr]}$$

**b)** Les parties entières de $x_n$ et de $y_n$ étant égales, $|y_n-x_n|<1$. De plus, $x_{k+1}=1/s_k>1$, donc $a_{k+1}\geq1$. Par suite,

$$s_ks_{k+1}=\frac{s_{k+1}}{a_{k+1}+s_{k+1}}$$

Le quotient est strictement inférieur à $1/2$ car $0<s_{k+1}<1\leq a_{k+1}$. Il en est de même pour $t_kt_{k+1}$. En choisissant $n=2m$ et en regroupant par paires consécutives dans chaque produit, on obtient, pour $m\geq1$,

$$|y-x|<4^{-m}$$

En faisant tendre $m$ vers l’infini, on conclut que **$x=y$**.

> [!METHODE]
> Une partie fractionnaire isolée peut s’approcher de $1$. Le gain uniforme se voit sur deux rangs parce qu’une grande partie fractionnaire produit un itéré proche de $1$. Sa partie fractionnaire au rang suivant est alors petite. Le calcul avec $s_ks_{k+1}$ quantifie cette compensation.

### Q14

> [!INDICATION]
> Relire les conditions imposées au premier coefficient. Pour une valeur admissible, appliquer Q12b plusieurs fois à une représentation supposée pour identifier les candidats à tous les rangs.

> [!INDICATION]
> Construire la suite ainsi obtenue et comparer les parties entières des itérés de $x$ à celles des itérés de sa limite. Pour traiter tous les réels irrationnels, étudier l’effet d’une translation entière sur le premier facteur.

#### Solution

Sous les hypothèses de la troisième partie, Q10 donne $E(\lambda(u))=u_0\geq0$. **Un irrationnel négatif ne peut donc pas être représenté dans le cadre de l’énoncé.**

Soit maintenant $x>0$ irrationnel. Posons, pour $k\geq0$,

$$\boxed{u_k=E(F^k(x))}$$

La définition est licite par Q11. On a $u_0\geq0$ et $u_k\geq1$ pour $k\geq1$, puisque $F$ prend ses valeurs dans $]1,+\infty[$. Posons $z=\lambda(u)$. En appliquant Q12b successivement aux suites décalées, on a $F^k(z)=\lambda(u^{(k)})$. Par Q10c,

$$E(F^k(z))=u_k$$

Les parties entières des itérés de $z$ et de $x$ coïncident donc à tout rang. Q13 donne $z=x$. Pour toute suite qui représente $x$, la même application de Q12b et Q10c impose chacun de ses termes par la formule encadrée. **La représentation existe et est unique pour tout irrationnel positif.**

On peut obtenir l’énoncé pour tout $x\in E$ en autorisant $u_0\in\mathbb Z$. En effet, pour un entier $h$,

$$A(h)=\begin{pmatrix}1&h\\0&1\end{pmatrix}A(0)$$

Si $v=(0,u_1,u_2,\ldots)$, cette identité donne $r_n(u)=h+r_n(v)$ à tout rang pour $u=(h,u_1,u_2,\ldots)$. La limite existe et vaut $h+\lambda(v)$. Pour un irrationnel $x$ quelconque, prenons $h=E(x)$ et représentons l’irrationnel $x-h$ par son unique suite $v$. Le premier terme de $v$ est zéro par Q10c. Le remplacer par $h$ représente $x$. Comme $F(x-h)=F(x)$, la formule encadrée pour les coefficients vaut aussi dans ce cadre. Réciproquement, toute représentation de $x$ avec un premier terme entier fixe celui-ci à $E(x)$, puisque $\lambda(v)$ est strictement entre $0$ et $1$. L’unicité de $v$ donne alors celle de la suite étendue.

> [!METHODE]
> La preuve utilise deux formes d’unicité. Q13 identifie deux nombres ayant les mêmes coefficients. Q12b et Q10c identifient les coefficients de deux suites qui représentent le même nombre. Pour la translation, la matrice agit sur le numérateur et conserve le dénominateur.

## Bilan

- **Calculer les réduites.** Extraire les colonnes par multiplication avec les vecteurs de la base canonique. Prendre le déterminant pour obtenir l’écart entre deux fractions consécutives.
- **Prouver qu’une limite est irrationnelle.** Séparer trois étapes en Q10. Établir la convergence, montrer que la limite est distincte de chaque réduite, puis opposer la majoration de l’erreur à la minoration entre fractions distinctes.
- **Comparer des degrés.** Revoir la division euclidienne dans $\mathbb Q[X]$ et l’élimination des dénominateurs. Q6 se transpose à d’autres changements de variable rationnels inversibles.
- **Exploiter une période.** Écrire la composition sur une période, puis l’équation du point fixe. Une période qui commence plus loin se traite par la composition associée aux premiers coefficients.
- **Retrouver les coefficients.** Partir de la partie entière, inverser la partie fractionnaire, puis recommencer. Pour revoir la preuve d’unicité, refaire la majoration par paires de Q13 et préciser le domaine du premier coefficient en Q14.

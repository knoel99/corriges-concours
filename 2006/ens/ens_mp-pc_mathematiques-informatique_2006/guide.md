# ENS MP-PC — Mathématiques-informatique 2006 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures, calculatrice autorisée dans les conditions indiquées par le sujet, comporte vingt questions principales. Elle part d'un problème de calcul formel. Lorsque c'est possible, il faut écrire une intégrale de $h/\sqrt D$ comme le logarithme d'une expression polynomiale en $x$ et $\sqrt D$.

- La partie 1 construit le corps des séries de Laurent formelles. La valuation y mesure le premier ordre auquel un calcul peut donner un coefficient non nul.
- La partie 2 étudie les convergents d'une fraction continue et leur calcul avec une seule inversion.
- La partie 3 construit les fractions continues de polynômes et caractérise leurs approximations les plus précises. La seconde moitié de cette partie transforme le développement formel de $\sqrt D$ en un algorithme polynomial.
- La partie 4 utilise une équation de norme pour sélectionner les candidats, puis vérifie leur adéquation à l'intégrande.

Les parties 1 et 2 sont indépendantes. En cas de blocage dans la construction de l'une, on peut travailler sur l'autre et revenir avec les récurrences établies. Les questions Q1.1 à Q1.4 et Q3.1 donnent des résultats immédiatement réutilisables. Prévoyez du temps pour Q3.4 et Q4.3, où il faut tenir simultanément les indices, les signes et les degrés. Cherchez d'abord la question, puis lisez une indication à la fois.

## Partie 1 — Séries de Laurent formelles

La variable $z$ est formelle. L'objet de la première partie est de justifier les opérations à partir des coefficients, puis de construire une racine carrée par stabilisation de ces coefficients.

**Rappel de cours.** Le produit de Cauchy combine les coefficients dont les indices ont une somme fixée. Dans une série de Laurent, les indices peuvent être négatifs, mais ils sont minorés. Pour étudier la valuation d'une somme, comparez les premiers termes. Pour étudier celle d'un produit, déterminez si un seul produit de coefficients peut atteindre le plus petit exposant.

### Q1.1

> [!INDICATION]
> Pour la somme, partez du plus petit exposant autorisé par les deux séries. Pour le produit, fixez $i$ et encadrez $j$ à partir des bornes inférieures sur les deux indices du produit.

> [!INDICATION]
> Repérez l'indice où l'intervalle des indices du produit se réduit pour la première fois à un singleton. Pour la factorisation, déplacez le premier coefficient non nul à l'indice zéro.

#### Solution

**1.** Pour des séries non nulles de valuations $n_a$ et $n_b$, les coefficients de la somme sont nuls au-dessous de $\min(n_a,n_b)$. Si les valuations diffèrent, le coefficient à cet indice provient exclusivement de la série de plus petite valuation. On obtient donc

$$\boxed{\operatorname{val}(a+b)\geq \min(\operatorname{val}a,\operatorname{val}b)}$$

avec **égalité pour des valuations distinctes**. La convention $\operatorname{val}(0)=+\infty$ couvre aussi les séries nulles.

**2.** Pour contribuer au coefficient $c_i$, le produit $a_jb_{i-j}$ doit avoir un indice satisfaisant $n_a\leq j\leq i-n_b$. La somme est finie. En notant $N_i$ le nombre maximal de termes non nuls, on a

$$\boxed{N_i=\max(0,i-n_a-n_b+1)}$$

Cette borne est atteinte si tous les coefficients à partir de chacun des deux indices initiaux valent $1$. Les coefficients sous l'indice $n_a+n_b$ sont nuls et celui d'indice $n_a+n_b$ vaut $a_{n_a}b_{n_b}\ne 0$. Le produit est une série de Laurent formelle et

$$\boxed{\operatorname{val}(ab)=\operatorname{val}a+\operatorname{val}b}$$

Si un facteur est nul, tous les termes de chaque coefficient sont nuls et la formule s'étend avec $+\infty$.

**3.** Pour $d=\operatorname{val}a$, la série $u(z)=\sum_{i\geq0}a_{d+i}z^i$ a une valuation nulle et vérifie

$$\boxed{a(z)=z^d u(z)}$$

> [!PIEGE]
> Deux séries de même valuation peuvent avoir des coefficients initiaux opposés. Dans ce cas la somme peut commencer plus loin, voire être nulle. Pour le produit, un seul terme contribue au premier coefficient possible.

### Q1.2

> [!INDICATION]
> Écrivez le coefficient d'indice $i$ dans un produit de trois séries. Justifiez la finitude avant de changer l'ordre de sommation. Repérez ensuite la série qui laisse chaque coefficient inchangé par multiplication.

#### Solution

L'addition terme à terme définit un groupe commutatif, de neutre la série nulle et d'opposé donné par la négation de chaque coefficient. La commutativité et la distributivité du produit résultent des propriétés correspondantes dans $K$, par calcul des coefficients. Pour l'associativité, dans les deux groupements de trois facteurs le coefficient d'indice $i$ est la somme des $a_jb_\ell c_m$ pour $j+\ell+m=i$, chaque indice étant minoré par le seuil de sa série. Cette somme est finie. L'unité est la série dont le seul coefficient non nul est $1$ à l'indice $0$. **Les séries forment un anneau commutatif unitaire.**

### Q1.3

> [!INDICATION]
> Commencez par extraire la puissance de $z$ et cherchez l'inverse d'une série à terme constant non nul. Fixez les coefficients du produit que doit donner l'équation $uv=1$.

> [!INDICATION]
> Au rang $n$, isolez le terme qui fait intervenir le coefficient d'indice $n$ de l'inverse. Vérifiez qu'il a un coefficient inversible dans $K$.

#### Solution

Écrivons $a=z^d u$ comme en Q1.1. On cherche l'inverse de $u$ sous la forme $v=\sum_{n\geq0}v_nz^n$. L'équation sur le coefficient constant impose $v_0=u_0^{-1}$. Au rang $n\geq1$, elle donne

$$v_n=-u_0^{-1}\sum_{j=1}^{n}u_jv_{n-j}$$

Le coefficient constant de $uv$ vaut $1$ et tous les suivants sont nuls par construction. L'inverse de $a$ est donc $z^{-d}v$. Comme $v_0\ne 0$, on a

$$\boxed{\operatorname{val}(a^{-1})=-\operatorname{val}a}$$

**L'anneau des séries de Laurent formelles est ainsi un corps.**

> [!METHODE]
> L'inversion d'une série de valuation nulle est un système triangulaire coefficient par coefficient. Au rang $n$ le coefficient de l'inconnue nouvelle est toujours $u_0$, de sorte que son inverse peut être réutilisé à tous les rangs.

### Q1.4

> [!INDICATION]
> Traduisez la récurrence précédente en deux boucles. Dans la boucle intérieure, vérifiez que chaque indice lu dans le tableau de sortie correspond à une valeur déjà calculée.

#### Solution

La récurrence de Q1.3 utilise, au rang $n$, uniquement les coefficients de l'entrée jusqu'à l'indice $n$ et les coefficients de la sortie déjà calculés.

```text
fonction inverse_tronque(a, k)
    créer un tableau b de longueur k
    si k = 0
        retourner b
    inverse_constante ← inverse_dans_K(a[0])
    b[0] ← inverse_constante
    pour n de 1 à k − 1
        somme ← 0
        pour j de 1 à n
            somme ← somme + a[j] * b[n − j]
        b[n] ← −inverse_constante * somme
    retourner b
```

Pour $k\geq 1$, le calcul fait **une inversion et $O(k^2)$ opérations** dans $K$.

> [!METHODE]
> Pour contrôler la boucle, relisez son invariant. Après le rang $n$, le produit de l'entrée par la sortie provisoire a pour coefficients $1,0,\ldots,0$ jusqu'à cet indice. L'invariant justifie aussi le calcul avec une entrée tronquée.

### Q1.5

> [!INDICATION]
> Amorcez une récurrence qui suit à la fois le coefficient constant de $B_j$ et la valuation de $E_j$. La première information doit garantir que l'on peut définir le rang suivant.

> [!INDICATION]
> Développez le carré de la mise à jour de $B_j$, puis utilisez la définition de $E_j$ pour regrouper les termes.

#### Solution

Posons $U=a/z^{2k}$. Son coefficient constant vaut $1$, comme celui de $B_0=1$. On a $\operatorname{val}E_0\geq1$. Supposons que $B_j$ ait un coefficient constant égal à un et que $\operatorname{val}E_j\geq 2^j$. Le quotient $E_j/(2B_j)$ est alors défini et de valuation au moins $2^j$. Ainsi $B_{j+1}$ conserve son coefficient constant $1$. En élevant sa définition au carré et en utilisant $B_j^2-U=E_j$, on obtient

$$E_{j+1}=\frac{E_j^2}{4B_j^2}$$

Il s'ensuit $\operatorname{val}E_{j+1}\geq 2^{j+1}$, y compris lorsque $E_j=0$. Par récurrence, **les deux suites sont définies à tout rang, $\operatorname{val}B_j=0$ et $\operatorname{val}E_j\geq 2^j$**.

> [!METHODE]
> Cette mise à jour est celle de Newton pour le polynôme $Y^2-U$. Quantifier la précision par la valuation explique l'intérêt de la correction. Plus l'erreur commence tard, plus son carré commence tard.

### Q1.6

> [!INDICATION]
> Pour étudier les coefficients d'indices strictement inférieurs à $n$, demandez à partir de quand la correction de Newton ne peut plus les modifier.

> [!INDICATION]
> Fixez un coefficient du carré de la série limite. Relevez les indices dont ce coefficient dépend, puis comparez au carré de $B_j$ à partir d'un rang convenable.

#### Solution

Pour $n\geq 1$, choisissons $J$ tel que $2^J\geq n$. Dès le rang $J$, la formule de mise à jour donne aux différences $B_{j+1}-B_j$ une valuation au moins égale à $n$. Les coefficients d'indices $0$ à $n-1$ sont donc stables dès $J$.

Les coefficients stabilisés définissent une série $B$ de terme constant $1$. Pour calculer le coefficient d'indice $i$ du carré de $B_j$, il suffit de connaître les coefficients jusqu'à cet indice. Pour $j$ assez grand, il coïncide donc avec celui de $B^2$. Il coïncide aussi avec celui de $U$ dès que $2^j>i$. Ainsi $B^2=U$. On obtient

$$\boxed{\sqrt{a}=z^k B}$$

Cette racine a pour coefficient initial $1$. Deux racines de même carré diffèrent au plus par un signe, par factorisation de la différence des carrés dans le corps. La caractéristique différente de $2$ assure donc l'unicité de la racine normalisée.

> [!PIEGE]
> La stabilisation est propre à chaque troncature. Le rang qui convient aux dix premiers coefficients peut différer de celui qui convient aux cent premiers. La limite est définie par ces coefficients stabilisés, indépendamment de toute évaluation numérique de $z$.

## Partie 2 — Fractions continues

Le calcul matriciel permet de suivre deux suites liées par la même récurrence. Il rend aussi visibles les inversions qui sont permises dans le corps de base.

**Rappel de cours.** Le déterminant d'un produit de matrices carrées est le produit de leurs déterminants. Pour une matrice à deux lignes, le déterminant donne le numérateur obtenu en soustrayant deux quotients construits à partir de ses colonnes. Si les différences successives d'une suite réelle forment une série absolument convergente, le télescopage donne la convergence de la suite.

### Q2.1

> [!INDICATION]
> Représentez un quotient par son couple numérateur-dénominateur et faites agir l'opération $t\mapsto a_i+1/t$ sur ce couple.

> [!INDICATION]
> Formez le produit des matrices ainsi obtenues. Observez le rôle joué par la première et la seconde colonne lorsqu'un facteur est rajouté à droite.

#### Solution

Posons $p_{-1}=1$ et $q_{-1}=0$. Pour $i\geq 0$, la matrice $M_i=\begin{pmatrix}a_i&1\\1&0\end{pmatrix}$ représente la transformation $t\mapsto a_i+1/t$ sur les couples homogènes. Un couple $(u,v)$ représente $u/v$ lorsque $v\ne0$. L'action est $(u,v)\mapsto(a_i u+v,u)$. Pour $k\geq 0$, le produit vérifie

$$M_0\cdots M_k=\begin{pmatrix}p_k&p_{k-1}\\q_k&q_{k-1}\end{pmatrix}$$

Au rang $0$ on lit $p_0=a_0$ et $q_0=1$. La multiplication à droite par $M_k$ donne, pour $k\geq1$,

$$p_k=a_kp_{k-1}+p_{k-2}$$

$$q_k=a_kq_{k-1}+q_{k-2}$$

Au rang $1$, ces formules donnent $p_1=a_0a_1+1$ et $q_1=a_1$. Appliquer le produit à $(1,0)$ revient à partir du couple $(a_k,1)$ et à remonter la fraction continue. **Le convergent, lorsqu'il est défini dans $L$, est $p_k/q_k$.** Le produit donne aussi un prolongement par couples, dont la valeur est finie exactement lorsque $q_k\ne 0$.

Sur un corps arbitraire, les hypothèses de l'énoncé ne garantissent pas un convergent dans $L$ à chaque rang. Par exemple, le choix $(a_1,a_2)=(1,-1)$ donne $q_2=0$. Le convergent $[a_0,1,-1]$ est alors indéfini.

Un quotient prolongé fini peut aussi correspondre à une écriture imbriquée indéfinie. Pour $(a_1,a_2,a_3)=(1,1,-1)$, on a $q_3=-1$. Le suffixe $a_2+1/a_3$ est nul et ne peut pas être inversé dans $L$.

> [!PIEGE]
> Un couple homogène peut représenter une étape à l'infini lorsque sa seconde composante est nulle. Garder le couple permet de poursuivre les opérations matricielles. Dans le corps $L$, il faut en revanche que le dénominateur de chaque quotient utilisé soit non nul.

### Q2.2

> [!INDICATION]
> Lisez l'expression imbriquée depuis le dernier terme et gardez un numérateur et un dénominateur à chaque étape. Travaillez sur le couple jusqu'au calcul de la valeur finale.

> [!INDICATION]
> Avant d'appliquer une transformation à un suffixe, demandez ce qui interdit l'opération dans $L$. Comptez séparément les opérations de la boucle et celles du retour.

#### Solution

On évalue le produit de matrices de Q2.1 sur le couple $(1,0)$ en partant de la droite. Le premier facteur appliqué produit $(a_k,1)$. Chaque itération applique ensuite $M_i$ avec une multiplication et une addition.

```text
fonction convergent(a, k)
    numerateur ← a[k]
    denominateur ← 1
    pour i de k − 1 à 0 en décroissant
        si numerateur = 0
            retourner « fraction imbriquée indéfinie »
        nouveau_numerateur ← a[i] * numerateur + denominateur
        denominateur ← numerateur
        numerateur ← nouveau_numerateur
    retourner numerateur * inverse_dans_L(denominateur)
```

À chaque passage, le numérateur du suffixe doit être non nul pour que l'inversion demandée par l'écriture imbriquée soit légitime. Le nouveau dénominateur est ce numérateur, donc il reste non nul jusqu'à la sortie. Les $k$ itérations et la sortie coûtent **$k$ additions, $k+1$ multiplications et une inversion** pour un convergent défini. Cela inclut le rang $0$, pour lequel l'inversion porte sur $1$. En cas d'arrêt anticipé, il n'y a aucune inversion. Pour la lecture prolongée de Q2.1, on remplace le test dans la boucle par un test de non-nullité du dénominateur après la boucle.

> [!METHODE]
> Pour vérifier l'ordre des opérations sur $[1,2,3]$, partez du couple $(3,1)$. Après le traitement du terme $2$, le couple est $(7,3)$. La dernière étape donne $(10,7)$. Les deux composantes sont calculées avant l'inversion finale.

### Q2.3

> [!INDICATION]
> Mettez les deux fractions au même dénominateur. Identifiez le numérateur ainsi obtenu parmi les déterminants de la question précédente.

#### Solution

Chaque $M_i$ a pour déterminant $-1$. Pour $k\geq1$, le déterminant du produit en Q2.1 donne

$$p_kq_{k-1}-p_{k-1}q_k=(-1)^{k-1}$$

Lorsque les deux convergents ont une valeur dans $L$, les mettre au même dénominateur fournit

$$\boxed{C_k-C_{k-1}=\frac{(-1)^{k-1}}{q_kq_{k-1}}}$$

### Q2.4

> [!INDICATION]
> Comparez $q_k$ à la somme des deux dénominateurs précédents. Pour obtenir une minoration géométrique, essayez de comparer les indices espacés de deux rangs.

> [!INDICATION]
> Appliquez ensuite la formule des écarts consécutifs et cherchez une série géométrique qui majore leur valeur absolue.

#### Solution

Tous les quotients imbriqués sont définis par positivité. Les $q_k$ sont des entiers positifs et la récurrence donne $q_k\geq q_{k-1}+q_{k-2}$ pour $k\geq2$. Comme $q_1\geq q_0=1$, la suite est croissante au sens large, d'où $q_k\geq 2q_{k-2}$. Ainsi $q_k\geq2^{\lfloor k/2\rfloor}$ pour tout $k\geq0$. La Q2.3 donne

$$\lvert C_k-C_{k-1}\rvert\leq 2^{-(k-1)}$$

La série des écarts successifs est absolument convergente. Par télescopage, **les convergents tendent vers une limite réelle**.

> [!METHODE]
> Une majoration des écarts terme à terme suffit dès que la série des majorants converge. Pour une suite obtenue par récurrence, comparer des rangs espacés de deux crans évite ici d'introduire une formule explicite pour les dénominateurs.

## Partie 3 — Fractions continues de polynômes

Le changement $x=1/z$ transforme le comportement d'un polynôme à l'infini en un calcul à partir du plus petit exposant en $z$. L'intérêt de la partie est de quantifier la précision du convergent et d'en tirer un critère reconnaissant les convergents parmi les fractions rationnelles.

**Rappel de cours.** Dans une division euclidienne $U=QV+R$ avec $V\ne0$, le reste vérifie $\deg R<\deg V$ lorsqu'il est non nul. Cette inégalité se traduit, après substitution, par une valuation strictement positive de $\varphi(R/V)$. Une matrice polynomiale de déterminant constant non nul possède un inverse polynomial, comme le montre la formule d'inversion des matrices de taille deux.

### Q3.1

> [!INDICATION]
> Déterminez quels coefficients sont lus par $\psi$. Pour tester la multiplicativité, cherchez deux monômes dont les exposants se compensent à la multiplication.

#### Solution

**1.** Le terme de plus haut degré de $U$ donne le terme de plus petit exposant de $\varphi(U)$. Ainsi $\operatorname{val}\varphi(U)=-d$ et, par inversion,

$$\boxed{\operatorname{val}\varphi(1/U)=d}$$

**2.** La construction de $\psi(f)$ associe à chaque coefficient de $z^{-j}$ celui de $x^j$, pour tout indice entier naturel. Cette lecture préserve l'addition coefficient par coefficient. En revanche $\psi(z)=0$ et $\psi(z^{-1})=x$, tandis que $\psi(zz^{-1})=1$. **$\psi$ est additive et n'est pas multiplicative.**

**3.** $\varphi(\psi(f))$ conserve exactement les termes de $f$ d'exposant inférieur ou égal à $0$. **L'égalité demandée équivaut à la nullité de tous les coefficients d'exposant strictement positif.**

> [!PIEGE]
> En substituant $x=1/z$, le terme dominant d'un polynôme devient celui de plus petit exposant. La valuation de l'image d'un polynôme non constant est donc négative et celle de l'image de son inverse est positive.

### Q3.2

> [!INDICATION]
> Dans la récurrence des dénominateurs, comparez les degrés des deux termes. Utilisez ensuite la formule des écarts des convergents et les valuations de Q3.1.

> [!INDICATION]
> Pour construire la limite par télescopage, fixez un exposant et comptez combien d'écarts peuvent encore modifier son coefficient. Vérifiez qu'il existe une borne inférieure commune pour les exposants.

#### Solution

Soit $d_k=\deg q_k$, avec $d_0=0$. On a $d_1=\deg a_1>0$. Si $d_{k-1}>d_{k-2}$, le degré de $a_kq_{k-1}$ est strictement supérieur à celui de $q_{k-2}$. Il s'ensuit par récurrence que tous les $q_k$ sont non nuls et que

$$d_k=\sum_{i=1}^k\deg a_i$$

Dans la fraction imbriquée d'ordre $k$, l'image du suffixe initial $a_k$, si $k\geq1$, a une valuation strictement négative. L'inverse de ce suffixe a une valuation positive. En remontant, tant que $i>0$, le terme $\varphi(a_i)$ de valuation négative domine la contribution de l'inverse. Chaque suffixe à inverser reste donc non nul et toutes les inversions nécessaires sont possibles dans $K(x)$.

Par Q2.3, pour $k\geq1$,

$$\operatorname{val}\bigl(\varphi(C_k)-\varphi(C_{k-1})\bigr)=d_k+d_{k-1}$$

Ces valuations croissent vers l'infini. Les différences ont toutes leur support minoré par $1$, et, pour tout exposant fixé, seul un nombre fini d'entre elles peut contribuer au coefficient correspondant. En ajoutant ces contributions à $\varphi(C_0)$, on définit une série de Laurent formelle $F$. Pour $k\geq0$, sa différence avec $\varphi(C_k)$ a une valuation au moins $d_{k+1}+d_k$. **Les images des convergents tendent donc vers $F$.**

> [!METHODE]
> Un argument de convergence formelle a deux étapes. Il faut que la somme définisse une série à exposants minorés, puis que les coefficients de chaque troncature deviennent stables. Le premier convergent donne la borne inférieure éventuelle en degrés négatifs. Les écarts suivants commencent tous après l'indice zéro.

### Q3.3

> [!INDICATION]
> Considérez le reste obtenu quand on enlève la partie polynomiale de $\alpha_k$. Si l'inverse du reste était dans $\varphi(K(x))$, remontez à $\alpha_k$.

> [!INDICATION]
> Traitez le quotient complet $\alpha_{k+1}$ comme le dernier terme variable d'une fraction continue. Pour en déduire une estimation de l'erreur, revenez au déterminant des deux convergents successifs.

#### Solution

Si $\alpha_k$ est hors de $\varphi(K(x))$, le reste $\alpha_k-\varphi(a_k)$ est non nul et de valuation strictement positive. Son inverse $\alpha_{k+1}$ a une valuation strictement négative et reste hors de $\varphi(K(x))$, faute de quoi $\alpha_k=\varphi(a_k)+1/\alpha_{k+1}$ appartiendrait à ce sous-corps. L'hypothèse sur $F=\alpha_0$ amorce cette récurrence. Comme $\psi$ conserve le terme initial de tout $\alpha_i$ de valuation négative, pour $i\geq1$,

$$\deg a_i=-\operatorname{val}\alpha_i$$

Ce degré est au moins $1$. Les $a_i$ forment ainsi une fraction continue de polynômes. Avec $p_{-1}=1$ et $q_{-1}=0$, on obtient pour $k\geq0$

$$F=\frac{\alpha_{k+1}\varphi(p_k)+\varphi(p_{k-1})}{\alpha_{k+1}\varphi(q_k)+\varphi(q_{k-1})}$$

Pour $k=0$, c'est la définition de $\alpha_1$. Le remplacement de $\alpha_{k+1}$ par $\varphi(a_{k+1})+1/\alpha_{k+2}$ et les récurrences de Q2.1 donnent le rang suivant. Dans le dénominateur affiché, que l'on note $H_k$, le premier terme a pour valuation $-\deg a_{k+1}-d_k$. Le second est de valuation $-d_{k-1}$ pour $k\geq1$ et nul au rang zéro. Le premier terme domine. On a donc $\operatorname{val}H_k=-d_{k+1}$.

En multipliant par $\varphi(q_k)$ puis en soustrayant de $\varphi(p_k)$, le déterminant de Q2.3, prolongé au rang $0$, donne

$$\varphi(p_k)-F\varphi(q_k)=\frac{(-1)^{k-1}}{H_k}$$

Par conséquent,

$$\operatorname{val}\bigl(F-\varphi(C_k)\bigr)=d_{k+1}+d_k$$

**Cette valuation tend vers l'infini**, ce qui donne la convergence annoncée vers $F$.

> [!METHODE]
> Le dénominateur $H_k$ concentre l'information de précision. Dans la différence avec le convergent, le numérateur se réduit à une unité grâce au déterminant. La valuation est alors entièrement gouvernée par les dénominateurs.

### Q3.4

> [!INDICATION]
> Réutilisez l'erreur calculée à la question précédente. Pour la décomposition de $(q,p)$, placez les couples issus de deux convergents successifs en colonnes d'une matrice.

> [!INDICATION]
> Dans $q=aq_{k-1}+bq_k$, examinez les degrés qui doivent se compenser pour que $q$ reste de degré inférieur à celui de $q_k$. Comparez ensuite les deux contributions à l'erreur formelle.

> [!INDICATION]
> Pour la dernière implication, choisissez $k$ en encadrant $\deg q$. Si $q$ est proportionnel à $q_{k-1}$, examinez la valuation de l'image de la différence des numérateurs correspondants.

#### Solution

**1.** En notant $\varepsilon_j=\varphi(p_j)-F\varphi(q_j)$, la formule précédente donne, dès $j=0$,

$$\boxed{\operatorname{val}\varepsilon_j=d_{j+1}}$$

Cette valuation est strictement supérieure à $d_j$.

**2.** Posons

$$T_k=\begin{pmatrix}q_{k-1}&q_k\\p_{k-1}&p_k\end{pmatrix}$$

Cette matrice a pour déterminant $(-1)^{k-1}$. Son inverse a donc des coefficients dans $K[x]$. Elle transforme un unique couple $(a,b)$ de polynômes en le couple $(q,p)$, ce qui donne la décomposition demandée.

**3.** Si $b=0$, alors $a$ est un diviseur commun du couple $(p,q)$. La coprimalité imposerait $a$ constant non nul et $q$ proportionnel à $q_{k-1}$. Si $a=0$, le degré de $q=bq_k$ serait au moins $d_k$. Les deux coefficients sont donc non nuls et, pour que $\deg q<d_k$, les termes dominants de $a q_{k-1}$ et $b q_k$ doivent se compenser. D'où

$$\deg a+d_{k-1}=\deg b+d_k$$

Dans $\varphi(p)-F\varphi(q)=\varphi(a)\varepsilon_{k-1}+\varphi(b)\varepsilon_k$, les valuations des deux termes sont $d_k-\deg a$ et $d_{k+1}-\deg b$. La seconde excède la première, leur différence étant $d_{k+1}-d_{k-1}$. Ainsi

$$\boxed{\operatorname{val}(\varphi(p)-F\varphi(q))=d_k-\deg a}$$

**4.** Soit $q\ne0$ et choisissons l'unique $k\geq1$ tel que $d_{k-1}\leq\deg q<d_k$. Si $q$ n'est pas proportionnel à $q_{k-1}$, le résultat précédent borne la valuation de l'erreur par $d_{k-1}-\deg b\leq \deg q$, ce qui contredit l'hypothèse. On a donc $q=\lambda q_{k-1}$ pour $\lambda\in K^\times$. La série

$$\varphi(p-\lambda p_{k-1})=\bigl(\varphi(p)-F\varphi(q)\bigr)-\lambda\varepsilon_{k-1}$$

a une valuation strictement positive, car les deux termes de droite ont des valuations strictement supérieures à $\deg q$. L'image d'un polynôme non nul a une valuation négative ou nulle. Ainsi $p=\lambda p_{k-1}$ et **$p/q=C_{k-1}$**.

> [!PIEGE]
> Deux compensations sont à distinguer. Les termes dominants doivent se compenser dans la décomposition de $q$ quand $b$ est non nul. Dans la décomposition de l'erreur, les valuations sont différentes, et le terme de plus faible valuation subsiste.

### Q3.5

> [!INDICATION]
> Pour $\deg D=2m$, décalez la racine formelle de $m$ puissances de $z$. Demandez jusqu'à quel indice calculer cette série décalée pour reconstruire la partie polynomiale.

> [!INDICATION]
> Comparez les coefficients dans l'équation du carré. Vous pouvez reconstruire le polynôme cherché dans l'ordre décroissant des degrés, sans former la série entière.

#### Solution

Soit $2m=\deg D$. Notons $d_j$ le coefficient de $x^j$ dans le polynôme d'entrée. La série $B=z^m\sqrt D$ a pour coefficient constant $1$ et vérifie $B^2=z^{2m}D(1/z)$. Si $b_i$ désigne son coefficient d'indice $i$, la comparaison des coefficients donne, pour $1\leq i\leq m$,

$$b_i=\frac{d_{2m-i}-\sum_{j=1}^{i-1}b_jb_{i-j}}{2}$$

La partie polynomiale cherchée est $\sum_{i=0}^m b_i x^{m-i}$. La récurrence constitue un calcul direct de cette troncature.

```text
fonction partie_polynomiale_racine(D)
    m ← degre(D) / 2
    b[0] ← 1
    pour i de 1 à m
        somme ← 0
        pour j de 1 à i − 1
            somme ← somme + b[j] * b[i − j]
        b[i] ← (coefficient(D, 2*m − i) − somme) / 2
    A ← 1
    pour i de 1 à m
        A ← x * A + b[i]
    retourner A
```

**Le degré maximal est $2m$ en comptant l'entrée, et $m$ parmi les polynômes construits.** La récurrence des coefficients coûte $O(m^2)$ opérations dans $K$.

> [!METHODE]
> Supposons que la série normalisée commence par les coefficients $1,b_1,b_2$. Le carré a pour coefficients $2b_1$ et $2b_2+b_1^2$ après le terme constant. Le même mécanisme permet de poursuivre en gardant seulement le tableau des coefficients connus.

### Q3.6

> [!INDICATION]
> Pour la polynomialité, cherchez une divisibilité à conserver d'un rang au suivant. La définition de $P_{k+1}$ donne une congruence modulo $Q_k$.

> [!INDICATION]
> Séparez d'abord la partie polynomiale et le reste de $F$. Divisez la première par $Q$ et examinez ce que deviennent les deux restes sous $\psi$.

> [!INDICATION]
> Dans la récurrence sur les quotients complets, rationalisez l'inverse obtenu avec le conjugué. Repérez l'identité qui simplifie le nouveau dénominateur.

#### Solution

On note $S=\sqrt D$ et $A=\psi(S)$. Supposons $S=\varphi(U/V)$ avec $U,V$ premiers entre eux. De $D V^2=U^2$, on déduit que $V$ divise le carré de $U$. La coprimalité force donc le dénominateur à être constant. Cela ferait de $D$ un carré. Ainsi $S$ est hors de $\varphi(K(x))$ et Q3.3 s'applique.

**1.** Initialement $P_0=0$ et $Q_0=1$, donc $Q_0\mid D-P_0^2$. Supposons $P_k,Q_k$ polynomiaux, $Q_k\ne0$ et $Q_k\mid D-P_k^2$. Le quotient euclidien $a'_k$ est un polynôme. La définition de $P_{k+1}$ donne la congruence $P_{k+1}\equiv-P_k\pmod{Q_k}$. Ainsi $Q_k\mid D-P_{k+1}^2$. Comme $D$ n'est pas un carré, $D-P_{k+1}^2$ est non nul. En divisant par $Q_k$, on obtient un quotient polynomial $Q_{k+1}$ non nul. Enfin $Q_{k+1}\mid D-P_{k+1}^2$, ce qui ferme la récurrence.

**2.** Écrivons $F=\varphi(\psi(F))+E$ avec $\operatorname{val}E>0$. La division euclidienne donne $\psi(F)=UQ+R$, où $R=0$ ou $\deg R<\deg Q$. Alors

$$\frac{F}{\varphi(Q)}=\varphi(U)+\varphi(R/Q)+\frac E{\varphi(Q)}$$

Les deux dernières séries sont de valuation strictement positive. Pour $\varphi(R/Q)$, cela vient de la condition sur le degré du reste. Pour $E/\varphi(Q)$, on ajoute $\deg Q\geq0$ à la valuation de $E$. On obtient $\psi(F/\varphi(Q))=U$. En appliquant ce résultat à $\varphi(P_k)+S$ et $Q_k$, avec $\psi(\varphi(P_k)+S)=P_k+A$, il vient

$$\boxed{a'_k=\psi\!\left(\frac{\varphi(P_k)+S}{\varphi(Q_k)}\right)}$$

**3.** L'identité $\alpha_k=(\varphi(P_k)+S)/\varphi(Q_k)$ est vraie pour $k=0$. Si elle est vraie au rang $k$, le point 2 donne $a_k=a'_k$. Par définition de $P_{k+1}$,

$$\alpha_k-\varphi(a_k)=\frac{S-\varphi(P_{k+1})}{\varphi(Q_k)}$$

On inverse et on multiplie numérateur et dénominateur par $S+\varphi(P_{k+1})$. La relation $D-P_{k+1}^2=Q_kQ_{k+1}$ donne alors

$$\boxed{\alpha_{k+1}=\frac{\varphi(P_{k+1})+S}{\varphi(Q_{k+1})}}$$

Par récurrence, **l'algorithme polynomial calcule bien tous les quotients partiels $a_k=a'_k$**.

> [!METHODE]
> La formule du quotient complet donne un invariant de représentation. À chaque étape, deux polynômes et la même racine formelle suffisent à le décrire. La divisibilité du numérateur de la mise à jour garantit que les opérations restent dans l'anneau des polynômes.

## Partie 4 — Application aux intégrales pseudo-hyperelliptiques

On emploie la racine réelle positive pour dériver un logarithme sur l'intervalle d'intégration. La racine formelle, normalisée par son coefficient initial, intervient quand on compare des valuations. Le polynôme $D$ est commun aux deux calculs.

**Rappel de cours.** Pour une fonction positive $g$, la dérivée de $\log g$ vaut $g'/g$. Dans un calcul contenant $\sqrt D$, on regroupe les termes comme combinaison de $1$ et de $\sqrt D$. Ces deux éléments sont linéairement indépendants sur les fractions rationnelles lorsque $D$ n'est pas un carré. Multiplier par l'expression où la racine change de signe permet de revenir à une expression rationnelle.

### Q4.1

> [!INDICATION]
> Dérivez l'identité logarithmique et débarrassez-vous des dénominateurs. Regroupez les termes selon qu'ils contiennent ou non la racine réelle.

> [!INDICATION]
> Pour établir que la norme est constante, calculez sa dérivée avec les deux identités obtenues. Traitez ensuite le cas où cette constante serait nulle.

#### Solution

Dans cette question, $s(x)=\sqrt{D(x)}>0$ désigne la racine réelle. Une égalité entre $s$ et une fraction de polynômes sur un intervalle non réduit à un point conduirait, en élevant au carré, à une identité polynomiale. L'argument de coprimalité de Q3.6 ferait alors de $D$ un carré.

En dérivant l'identité logarithmique, puis en multipliant par $s(a+bs)$, il vient

$$(a'-hb)s+\left(Db'+\tfrac12D'b-ha\right)=0$$

Par l'irrationalité de $s$, les deux coefficients polynomiaux s'annulent. Ainsi

$$a'=hb$$

$$Db'+\tfrac12D'b=ha$$

On en déduit

$$(a^2-Db^2)'=2a(hb)-2b(ha)$$

Cette dérivée est nulle, donc la norme $a^2-Db^2$ est constante. Si elle était nulle et $b\ne0$, $D$ serait le carré de la fraction $a/b$, ce qui est impossible. Si elle était nulle avec $b=0$, on aurait aussi $a=0$, incompatible avec le logarithme. Par conséquent,

$$\boxed{a^2-Db^2=\mu}$$

Ici $\mu\in\mathbb R^\times$.

> [!PIEGE]
> Les identités polynomiales proviennent d'une égalité sur un intervalle. Si le coefficient de la racine était un polynôme non nul, on pourrait l'inverser sur un sous-intervalle et exprimer la racine comme une fraction rationnelle. C'est cet argument qui autorise l'identification des deux coefficients.

### Q4.2

> [!INDICATION]
> Factorisez la norme en utilisant la racine formelle. Pourquoi les deux termes de plus haut degré de l'identité de norme doivent-ils se compenser ?

> [!INDICATION]
> Choisissez le signe de $a$ pour connaître la valuation de la somme. Utilisez le produit des deux facteurs pour évaluer la valuation de la différence qui entre dans Q3.4.

#### Solution

On reprend $S=\sqrt D$ au sens formel et $2m=\deg D$. Comme $h\ne0$, les deux identités de Q4.1 excluent $a=0$ et $b=0$. L'identité de norme implique que $a,b$ sont premiers entre eux, que $\deg a=m+\deg b$ et que leurs coefficients dominants sont égaux au signe près, car $D$ est unitaire. Choisissons le signe $\epsilon$ de sorte que $u=\epsilon a$ ait le même coefficient dominant que $b$.

Les premiers termes de $\varphi(u)$ et $S\varphi(b)$ s'ajoutent dans leur somme, de valuation $-\deg a$. Leur somme multipliée par leur différence vaut $\mu$. Par additivité de la valuation sur un produit,

$$\operatorname{val}(\varphi(u)-S\varphi(b))=\deg a$$

Comme $\deg a>\deg b$, Q3.4 s'applique et **$\epsilon a/b$ est un convergent de la fraction continue de $S$**.

> [!METHODE]
> Pour appliquer la meilleure approximation, évaluez l'erreur multipliée par le dénominateur. Le produit avec le conjugué en donne la valuation sans développer la racine coefficient par coefficient.

### Q4.3

> [!INDICATION]
> Isolez $\alpha_k$ dans la formule de Q3.3 au rang $k-1$. Rationalisez et comparez le coefficient de la racine avec celui donné par Q3.6.

> [!INDICATION]
> Si un $Q_k$ est constant, examinez la division euclidienne qui produit $a'_k$ et le couple polynomial au rang suivant. Comparez le quotient complet obtenu à celui de rang $1$.

> [!INDICATION]
> Suivez ce que devient une multiplication par un scalaire lorsqu'on retire la partie polynomiale, puis qu'on inverse le reste.

#### Solution

Fixons $k\geq1$ et posons $(p,q)=(p_{k-1},q_{k-1})$ et $(r,t)=(p_{k-2},q_{k-2})$. Les indices $-1$ ont le sens donné en Q2.1. Dans le calcul formel qui suit, les polynômes sont identifiés à leur image par $\varphi$. Q3.3 au rang $k-1$ donne

$$\alpha_k=\frac{r-St}{Sq-p}$$

Le dénominateur est non nul par irrationalité de $S$. Après multiplication par $-Sq-p$ au numérateur et au dénominateur, le coefficient de $S$ dans cette expression est $(pt-rq)/(p^2-Dq^2)$. Le déterminant de Q2.3 donne $pt-rq=(-1)^k$, y compris pour $k=1$. Dans Q3.6, le coefficient de $S$ dans $\alpha_k$ est $1/Q_k$. L'irrationalité de $S$ permet d'identifier ces coefficients, d'où

$$\boxed{p_{k-1}^2-Dq_{k-1}^2=(-1)^kQ_k}$$

Sous l'hypothèse d'existence d'une intégrale pseudo-hyperelliptique pour ce $D$, Q4.2 donne $\epsilon a/b=p_j/q_j$ pour un certain $j$. Le déterminant de Q2.3 montre que $p_j$ et $q_j$ sont premiers entre eux. Les couples $(\epsilon a,b)$ et $(p_j,q_j)$ sont donc proportionnels par une constante non nulle. La norme du second couple est alors constante non nulle, comme celle du premier. Par l'identité encadrée, $Q_{j+1}$ est constant.

Supposons $Q_k=c\in\mathbb R^\times$ pour un rang $k\geq1$. Avec $A=\psi(S)$, la division par la constante $c$ donne $a'_k=(P_k+A)/c$. Ainsi $P_{k+1}=A$ et $Q_{k+1}=(D-A^2)/c=Q_1/c$. Par Q3.6,

$$\alpha_{k+1}=c\,\alpha_1$$

Pour tout scalaire $u\ne0$, $\psi(uF)=u\psi(F)$ par lecture des coefficients. Si $\alpha_{k+i}=u\alpha_i$ au rang $i\geq1$, alors $a_{k+i}=u a_i$. La définition des quotients complets donne ensuite $\alpha_{k+i+1}=u^{-1}\alpha_{i+1}$. On a ainsi, pour tout $i\geq1$,

$$\boxed{a_{k+i}=c^{(-1)^{i-1}}a_i}$$

**La fraction continue est quasi-périodique dès l'indice $1$.**

> [!PIEGE]
> Le retour à un quotient complet proportionnel est plus fort qu'une simple répétition de degrés. À chaque étape le facteur scalaire s'inverse. La conclusion demandée porte sur les quotients partiels modulo un facteur non nul.

### Q4.4

> [!INDICATION]
> Utilisez Q4.2 pour choisir une famille de candidats et Q4.1 pour formuler des tests polynomiaux. Pensez aux deux signes et à l'effet d'un facteur constant appliqué au couple.

> [!INDICATION]
> Une fois la dérivée vérifiée, imposez la valeur de l'intégrale en $x_0$. Utilisez la norme pour contrôler le signe de l'argument du logarithme sur l'intervalle.

#### Solution

On calcule $A=\psi(\sqrt D)$ par Q3.5, puis on engendre indéfiniment les quotients partiels par Q3.6 et les convergents $p_j/q_j$ par les récurrences de Q2.1, à partir de $j=0$. À chaque rang, on essaie les couples $(u,v)=(p_j,q_j)$ et $(u,v)=(-p_j,q_j)$.

Pour chaque couple, on vérifie que $u^2-Dv^2$ est une constante non nulle. On teste ensuite les deux identités polynomiales

$$u'=hv$$

$$Dv'+\tfrac12D'v=hu$$

Lorsqu'elles sont satisfaites, on fixe $w_0=u(x_0)+v(x_0)\sqrt{D(x_0)}$ et on **renvoie $(a,b)=(u/w_0,v/w_0)$**. La norme non nulle empêche $w_0$ et $u+v\sqrt D$ de s'annuler sur l'intervalle. Le rapport $(u+v\sqrt D)/w_0$ est donc positif par continuité, et vaut $1$ en $x_0$. Les deux identités donnent pour la dérivée de son logarithme $h/\sqrt D$. Le logarithme est ainsi exactement l'intégrale demandée. Le point $x_0$ est celui fixé dans l'intégrale et intervient seulement dans la normalisation finale.

Si une solution existe, Q4.2 assure qu'un couple testé est proportionnel à $(a,b)$ par un scalaire non nul. La norme constante et les deux identités, homogènes en les deux polynômes, seront alors vérifiées. Si aucune solution n'existe, aucun test complet ne peut réussir et **la boucle se poursuit indéfiniment**, comme demandé.

> [!METHODE]
> Les tests de dérivation dépendent du couple seulement à un facteur commun près. La normalisation en $x_0$ se fait après ces tests. Elle fixe la constante d'intégration et rend positif l'argument du logarithme sur tout l'intervalle.

## Bilan

Pour reprendre le sujet, refaire d'abord l'inversion coefficient par coefficient de Q1.3 et le calcul du déterminant de Q2.3. Ces deux gestes servent autant à prouver les propriétés des fractions continues qu'à écrire les algorithmes.

- En calcul formel, une troncature signifie que l'on contrôle les coefficients jusqu'à un ordre choisi. L'utilité de la valuation est de rendre cet ordre explicite, que l'on étudie l'erreur de Newton ou celle d'un convergent.
- Pour appliquer le lemme de meilleure approximation dans un autre problème, repérer la forme de l'erreur qui y figure. Dans Q3.4, on compare à $\deg q$ la valuation de $\varphi(p)-F\varphi(q)$.
- Pour vérifier une primitive logarithmique, dériver, identifier les deux coefficients en $1$ et en $\sqrt D$, puis exploiter la norme et la valeur au point de départ. Ces étapes expliquent à la fois les tests de l'algorithme et sa correction.

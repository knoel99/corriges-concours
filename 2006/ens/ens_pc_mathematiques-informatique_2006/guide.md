# ENS PC — Mathématiques-informatique 2006 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

Comment un logiciel de calcul formel peut-il trouver deux polynômes à l’intérieur d’un logarithme à partir du seul intégrande ? C’est la question de cette épreuve de quatre heures, commune aux ENS de Paris et Lyon pour le groupe I de PC. On cherche une identité en $x$ de la forme

$$
\int_{x_0}^x\frac{h(t)}{\sqrt{D(t)}}\,dt=\log\bigl(a(x)+b(x)\sqrt{D(x)}\bigr).
$$

Le sujet construit les objets nécessaires au fil de vingt questions. Les parties 1 et 2 sont indépendantes. La partie 3 les réunit pour approcher une racine carrée par des fractions rationnelles. La partie 4 explique pourquoi certaines de ces fractions donnent les polynômes cherchés.

- **Partie 1 · 45 min.** Construire un inverse et une racine, coefficient par coefficient.
- **Partie 2 · 35 min.** Calculer les convergents et comparer deux rangs voisins.
- **Partie 3 · 1 h 30.** Passer des séries aux polynômes et démontrer le lemme d’approximation.
- **Partie 4 · 1 h.** Dériver le logarithme et organiser la recherche.

Cette répartition indicative laisse dix minutes de relecture. Les questions 1.1, 1.4, 2.2 et 3.1 offrent des points d’entrée directs. La difficulté principale se situe en Q3.4. Si la preuve du lemme résiste, relever son hypothèse exacte et passer à Q3.5. On pourra reprendre le lemme en Q4.2.

Les outils de cours les plus utiles sont les produits de polynômes, les suites et séries réelles, le déterminant en dimension deux, la division euclidienne et la dérivation d’une fonction composée. Les algorithmes sont écrits dans le pseudo-langage demandé, avec des tableaux indexés à partir de zéro.

## Partie 1 — Séries de Laurent formelles

Une série formelle est donnée par ses coefficients. On peut la multiplier dès lors qu’on sait calculer chaque coefficient du produit en un nombre fini d’opérations. On travaille sur le corps commutatif $K$ de l’énoncé, où $2$ est inversible.

**Rappel de cours.** Pour un polynôme usuel, le degré repère le plus grand exposant de coefficient non nul. Ici, les exposants sont minorés. La valuation $v$ repère le plus petit exposant de coefficient non nul, avec la convention $v(0)=+\infty$. Dans $3z^{-2}+1+z$ à coefficients réels, la valuation vaut $-2$.

### Q1.1

> [!INDICATION]
> Placer sur une droite graduée les premiers indices pouvant porter un coefficient non nul. Examiner d’abord une somme dont ces deux indices sont différents.

> [!INDICATION]
> Dans le coefficient du produit d’indice $i$, écrire le second indice en fonction du premier. Traduire les deux seuils de non-nullité en bornes sur un même entier.

#### Solution

**1. Somme.** Supposons d’abord les deux séries non nulles et notons $n_a=v(a)$ et $n_b=v(b)$. À tout indice antérieur à ces deux seuils, les coefficients $a_i$ et $b_i$ sont tous deux nuls. La somme est bien une série de Laurent et

$$
\boxed{v(a+b)\geq\min(n_a,n_b)}.
$$

Si $n_a<n_b$, le coefficient d’indice $n_a$ de la somme est exactement $a_{n_a}$. Il est non nul, ce qui prouve l’égalité. Le cas inverse s’obtient en échangeant les séries. Si l’une est nulle, la somme est l’autre série, ce qui donne aussi la formule avec la convention sur l’infini.

**2. Produit.** On cherche les contributions non nulles à

$$
c_i=\sum_{j\in\mathbb Z}a_j b_{i-j}.
$$

La première composante exige $j\geq n_a$. Pour la seconde, $i-j\geq n_b$ impose $j\leq i-n_b$. Le nombre d’entiers entre ces deux bornes, extrémités incluses, est

$$
\boxed{N_i=\max(0,i-n_a-n_b+1)}.
$$

Il s’agit bien du maximum du nombre de contributions non nulles. Il suffit, pour l’atteindre, de mettre tous les coefficients égaux à $1$ à partir de chaque seuil. Même si leur somme s’annule dans le corps, les contributions prises séparément restent non nulles.

Sous l’indice $n_a+n_b$, l’intervalle est vide. À cet indice, il ne reste que $a_{n_a}b_{n_b}$, non nul puisque $K$ est un corps. Le produit est une série de Laurent et

$$
\boxed{v(ab)=v(a)+v(b)}.
$$

Si un facteur est nul, chaque contribution est nulle à tout rang. La formule des valuations s’étend au produit nul.

**3. Factorisation.** Le décalage de tous les exposants de $-d$ unités, où $d=v(a)$ est fini, place le premier coefficient à l’indice zéro. Posons

$$
u=\sum_{j\geq0}a_{d+j}z^j.
$$

Son terme constant est non nul. On a donc **$a=z^d u$ avec $v(u)=0$**, même si $d$ est négatif.

> [!PIEGE]
> Deux séries de même valuation peuvent se compenser au premier indice. À coefficients réels, la somme de $1+z$ et de $-1+z^2$ commence par $z$. Pour le produit, l’unique terme au premier indice interdit une telle compensation.

### Q1.2

> [!INDICATION]
> Pour l’associativité de la multiplication, fixer un indice et développer entièrement les deux produits de trois séries. Justifier le changement d’ordre des sommes.

#### Solution

Par addition terme à terme, les séries forment un groupe commutatif. La suite nulle est neutre, et l’opposé d’une série s’obtient en remplaçant chaque coefficient par son opposé. Les opérations restent dans l’ensemble des séries d’après Q1.1.

Dans le coefficient du produit, échanger les indices des deux facteurs prouve la commutativité. Développer chaque produit de coefficients par rapport à une somme donne la distributivité.

Pour l’associativité, supposons les trois facteurs non nuls. Dans $(ab)c$ comme dans $a(bc)$, le coefficient d’indice $i$ s’écrit

$$
\sum_{j+\ell+r=i}a_j b_\ell c_r.
$$

Notons $n_c$ la valuation de $c$. Dans une contribution non nulle, $j$ est minoré par $n_a$ et majoré par $i-n_b-n_c$. Les deux autres indices sont également bornés. La somme est finie, donc son regroupement ne change pas sa valeur. S’il y a un facteur nul, les deux produits sont nuls.

Enfin la série de coefficient $1$ en zéro et nul partout ailleurs est neutre pour la multiplication. En effet, dans le coefficient de rang $i$ du produit par cette série, seul subsiste le coefficient de rang $i$ de l’autre facteur. C’est **un anneau commutatif unitaire**.

### Q1.3

> [!INDICATION]
> Séparer le monôme de Q1.1. Pour inverser le facteur restant, écrire successivement les équations imposées par les coefficients d’indices zéro, un et deux du produit.

#### Solution

Le monôme $z^d$ a pour inverse $z^{-d}$. Il suffit donc de traiter le facteur $u$ de valuation nulle. Cherchons $w$ sans exposants négatifs tel que $uw=1$. Les trois premières équations sont

$$
u_0w_0=1,
$$

$$
u_0w_1+u_1w_0=0,
$$

$$
u_0w_2+u_1w_1+u_2w_0=0.
$$

Comme $u_0\ne0$, on trouve $w_0=u_0^{-1}$. À chaque étape suivante, seul le coefficient multiplié par $u_0$ reste inconnu. On peut donc définir, pour tout $n\geq1$,

$$
\boxed{w_n=-u_0^{-1}\sum_{j=1}^{n}u_jw_{n-j}}.
$$

Cette construction annule exactement le coefficient d’indice $n$ du produit et conserve tous les coefficients déjà imposés. On obtient $uw=1$ dans l’anneau de Q1.2. Pour $a=z^du$, l’inverse est $z^{-d}w$. Puisque $w_0$ est non nul,

$$
\boxed{v(a^{-1})=-v(a)}.
$$

Tout élément non nul étant inversible, l’anneau est un corps. On le note $K((z))$.

> [!METHODE]
> Quand l’inconnue est une série, écrire l’égalité coefficient par coefficient peut fournir à la fois la preuve d’existence et l’ordre de calcul. C’est aussi ce qui permettra de calculer une racine en Q3.5.

### Q1.4

> [!INDICATION]
> Reprendre la récurrence de Q1.3 avec le tableau d’entrée. Repérer l’unique quantité à inverser et la mémoriser avant la boucle.

#### Solution

L’entrée a une valuation nulle. On peut donc appliquer directement le calcul précédent à $a$. L’indice maximal fourni est $k-1$.

```text
fonction inverse_tronque(a, k)
    si k = 0 alors retourner []
    b ← tableau de longueur k
    b[0] ← inverse(a[0])
    pour n de 1 à k − 1
        somme ← 0
        pour j de 1 à n
            somme ← somme + a[j] * b[n − j]
        b[n] ← −b[0] * somme
    retourner b
```

À la fin du tour $n$, le produit par la troncature de l’inverse vaut $1$ jusqu’à l’indice $n$ inclus. En effet, la boucle intérieure n’utilise que les cases déjà calculées de $b$, et la dernière affectation annule le coefficient d’indice $n$ du produit. **Les $k$ cases retournées sont celles demandées.**

Pour $k$ positif, la longueur cumulée des boucles intérieures vaut $k(k-1)/2$. On effectue une inversion et $O(k^2)$ opérations dans $K$. Une entrée vide conduit à la sortie vide.

**Vérification courte.** Pour les trois premiers coefficients de $1-z$, le tableau retourné est $(1,1,1)$. Le produit de $1-z$ par $1+z+z^2$ vaut $1-z^3$. Le premier écart apparaît bien après les trois indices demandés.

### Q1.5

> [!INDICATION]
> Normaliser la série à extraire en enlevant la puissance paire de $z$. Suivre à la fois le terme constant de $B_j$ et les premiers coefficients nuls de l’erreur.

> [!INDICATION]
> Développer le carré de l’itéré suivant avant d’estimer sa valuation. Utiliser la définition de $E_j$ pour simplifier le terme croisé.

#### Solution

**Rappel de cours.** Une étape de Newton pour l’équation $f(t)=0$ remplace $t$ par $t-f(t)/f'(t)$ lorsque le dénominateur est inversible. Ici le polynôme considéré est $f(T)=T^2-U$ avec $U=z^{-2k}a$. Tout le calcul se fait par des opérations algébriques dans $K((z))$.

Pour suivre le calcul, on introduit l’erreur $E_j=B_j^2-U$. L’étape de Newton du sujet s’écrit

$$
B_{j+1}=B_j-\frac{E_j}{2B_j}.
$$

La série $U$ n’a pas d’exposants négatifs et son terme constant vaut $1$. C’est aussi le cas de $B_0=1$. L’erreur initiale $E_0=1-U$ a donc une valuation au moins égale à $1$.

Supposons que $B_j$ commence par $1$ à l’indice zéro et que $v(E_j)\geq2^j$. La série $2B_j$ a pour terme initial $2$ à l’indice zéro. Elle est inversible par Q1.3 et son inverse a valuation nulle. Ainsi la correction $E_j/(2B_j)$ commence au plus tôt à l’indice $2^j$. L’itéré $B_{j+1}$ existe et commence encore par $1$ à l’indice zéro.

En développant, on obtient

$$
E_{j+1}=B_j^2-U-E_j+\frac{E_j^2}{4B_j^2}.
$$

La définition de l’erreur élimine les trois premiers termes. Il reste

$$
\boxed{E_{j+1}=\frac{E_j^2}{4B_j^2}}.
$$

Le dénominateur est de valuation zéro, tandis que le carré au numérateur double la valuation de l’erreur. Si celle-ci est déjà nulle, elle le demeure. La récurrence prouve l’existence de toutes les séries annoncées et donne

$$
\boxed{v(B_j)=0},
$$

$$
\boxed{v(E_j)\geq2^j}.
$$

### Q1.6

> [!INDICATION]
> Fixer le nombre de coefficients à conserver et chercher quand les corrections cessent de les modifier. Pour passer au carré, se demander quels coefficients suffisent à déterminer un coefficient donné du produit.

#### Solution

Pour $n\geq1$, choisissons un entier $J$ tel que $2^J\geq n$. D’après la définition de l’itération et Q1.5, dès que $j\geq J$,

$$
v(B_{j+1}-B_j)\geq n.
$$

Deux itérés consécutifs ont donc les mêmes coefficients aux indices $0$ à $n-1$ à partir de ce rang. **Ces $n$ coefficients sont stabilisés.** Par exemple, dès $B_3$, les huit premiers coefficients ne changeront plus.

Définissons $B$ sans puissances négatives en donnant à chaque coefficient sa valeur stabilisée. Pour vérifier $B^2=U$, fixons un indice $i\geq0$. Le coefficient correspondant dans $B^2$ est une somme de produits de coefficients d’indices compris entre $0$ et $i$. Prenons $j$ tel que $2^j>i$.

- Par stabilisation, cette somme est la même dans $B^2$ et $B_j^2$.
- Par la borne sur $v(E_j)$, les coefficients de $B_j^2$ et $U$ à cet indice coïncident.

L’égalité est donc établie à tout indice. Il reste à restituer la puissance de $z$ retirée en Q1.5. La série

$$
\boxed{b=z^k B}
$$

a pour carré $a$ et pour terme initial $z^k$. L’autre racine est $-b$, puisque le produit de la différence et de la somme de deux racines est nul dans un corps. Le coefficient initial $1$ distingue les deux signes en caractéristique différente de $2$.

> [!METHODE]
> La convergence formelle vers une série $G$ signifie que, pour chaque seuil entier fixé, les coefficients d’indices inférieurs au seuil finissent tous par coïncider avec ceux de $G$. On n’attribue aucune valeur numérique à $z$.

## Partie 2 — Fractions continues

On repart ici d’un corps commutatif $L$. Le terme $a_i$ s’appelle un quotient partiel et $C_k$ désigne la fraction arrêtée après $a_k$. Deux sens de calcul vont servir. Pour un seul rang fixé, on peut remonter de $a_k$ à $a_0$. Pour obtenir tous les rangs successifs, on a intérêt à conserver les deux derniers couples numérateur-dénominateur.

### Q2.1

> [!INDICATION]
> Écrire une fraction intermédiaire comme le quotient de deux éléments de $L$. Que devient ce couple lorsqu’on prend l’inverse de la fraction puis qu’on lui ajoute un terme ?

> [!INDICATION]
> Chercher une matrice de taille deux qui effectue ce changement sur une colonne. Comparer les deux colonnes d’un produit de telles matrices avant et après une multiplication à droite.

#### Solution

Un couple $(u,w)$ avec $w\ne0$ représente $u/w$. Pour $u$ non nul, l’ajout d’un étage de valeur $t$ donne

$$
t+\frac1{u/w}=\frac{tu+w}{u}.
$$

Le passage d’un couple à l’autre est linéaire et s’écrit

$$
\begin{pmatrix}t&1\\1&0\end{pmatrix}
\begin{pmatrix}u\\w\end{pmatrix}
=\begin{pmatrix}tu+w\\u\end{pmatrix}.
$$

Notons $M(t)$ la matrice de gauche. La colonne de départ, de composantes $a_k$ et $1$, est la première colonne de $M(a_k)$. En lui appliquant successivement $M(a_{k-1})$ jusqu’à $M(a_0)$, on obtient la première colonne du produit $M(a_0)\cdots M(a_k)$.

Calculons ce produit dans l’autre sens, en ajoutant les facteurs à droite. Pour le premier facteur, fixons $p_0=a_0$ et $q_0=1$. Notons $p_{-1}=1$ et $q_{-1}=0$ les composantes de la seconde colonne. Les deux premiers facteurs donnent

$$
M(a_0)M(a_1)=
\begin{pmatrix}a_0a_1+1&a_0\\a_1&1\end{pmatrix}.
$$

On lit $p_1=a_0a_1+1$ et $q_1=a_1$. À chaque multiplication à droite par $M(a_k)$, l’ancienne première colonne devient la seconde. La nouvelle première colonne est la somme de l’ancienne première multipliée par $a_k$ et de l’ancienne seconde. Ainsi, par récurrence,

$$
M(a_0)\cdots M(a_k)=\begin{pmatrix}p_k&p_{k-1}\\q_k&q_{k-1}\end{pmatrix},
$$

où, pour $k\geq1$,

$$
\boxed{p_k=a_kp_{k-1}+p_{k-2}},
$$

$$
\boxed{q_k=a_kq_{k-1}+q_{k-2}}.
$$

La lecture de la première colonne prouve que **$C_k=p_k/q_k$ dès que l’écriture imbriquée est définie**. La seconde colonne permettra de calculer l’écart de deux convergents.

**Limite sur un corps quelconque.** Les $a_i$ d’indices positifs peuvent tous être non nuls sans que les divisions successives soient licites. Sur $\mathbb Q$, prenons $a_1=1$ et $a_2=-1$. Le suffixe $1+1/(-1)$ est nul et l’étage suivant exige son inverse. La récurrence donne alors $q_2=0$.

Il peut même arriver que le quotient des composantes finales existe malgré une division intermédiaire impossible. Pour $[a_0,1,1,-1]$, le même suffixe nul apparaît, alors que la récurrence donne $q_3=-1$. Le produit matriciel reste calculable dans les deux exemples.

> [!PIEGE]
> La paire initiale $(1,0)$ sert à décrire une colonne. Lui attribuer une valeur dans le corps reviendrait à diviser par zéro. Le premier quotient utilisé pour la remontée est $a_k/1$.

### Q2.2

> [!INDICATION]
> La question demande uniquement le dernier convergent. Partir du dernier étage et conserver deux composantes sans former leur quotient avant la sortie.

#### Solution

L’étage courant est stocké sous la forme $(u,w)$. Au moment d’ajouter l’étage $a_i$, on devra pouvoir inverser la valeur $u/w$. On teste donc $u$ avant de le placer au dénominateur.

```text
fonction convergent(a, k)
    (u, w) ← (a[k], 1)
    pour i de k − 1 à 0 par pas de −1
        si u = 0 alors arrêter avec l’erreur « inversion de zéro »
        (u, w) ← (a[i] * u + w, u)
    retourner u * inverse(w)
```

**Justification.** Avant l’étape $i$, le quotient $u/w$ vaut $[a_{i+1},\ldots,a_k]$ et son dénominateur est non nul. C’est vrai à l’initialisation. La formule de Q2.1 ajoute $a_i$ à gauche et transforme l’ancien numérateur, non nul après le test, en nouveau dénominateur. La propriété se propage donc jusqu’à l’étage $0$.

Prenons $[2,3,4]$ dans $\mathbb Q$. Les états successifs sont $(4,1)$, puis $(13,4)$, puis $(30,13)$. On ne forme que le dernier quotient, soit $30/13$.

**Décompte pour une entrée valide.** Le corps de la boucle contient exactement un produit et une addition. La sortie exige une inversion suivie d’une multiplication. Les affectations et tests ne sont pas des opérations arithmétiques dans $L$.

On compte donc au total **$k$ additions, $k+1$ multiplications et une inversion** dans $L$.

Le cas $k=0$ est inclus, avec une inversion de $1$. Un arrêt pour suffixe nul signale que la valeur demandée dans $L$ n’existe pas au sens imbriqué.

> [!METHODE]
> Le calcul de droite à gauche économise des opérations pour une seule valeur. Si l’on doit essayer tous les rangs jusqu’à trouver une solution, comme en Q4.4, les deux récurrences de Q2.1 permettent de réutiliser le travail précédent.

### Q2.3

> [!INDICATION]
> Réduire la différence des deux quotients au même dénominateur. Retrouver le numérateur dans la matrice de Q2.1.

#### Solution

**Rappel de cours.** Le déterminant d’une matrice de taille deux est le produit des termes diagonaux diminué du produit des termes de l’autre diagonale. Le déterminant d’un produit est le produit des déterminants.

Chaque $M(a_i)$ a pour déterminant $-1$. Les indices allant de $0$ à $k$, il y a $k+1$ facteurs. Ainsi

$$
p_kq_{k-1}-p_{k-1}q_k=(-1)^{k+1}.
$$

C’est aussi le numérateur obtenu en soustrayant $C_{k-1}$ de $C_k$. Pour $k\geq1$, dès que les deux convergents existent dans $L$, on obtient par parité des exposants

$$
\boxed{C_k-C_{k-1}=\frac{(-1)^{k-1}}{q_kq_{k-1}}}.
$$

Au premier rang, la différence vaut $1/a_1$, ce qui confirme le signe. Avec la convention de Q2.1, l’identité de déterminant vaut aussi pour $k=0$.

### Q2.4

> [!INDICATION]
> Les quotients partiels sont maintenant des entiers positifs. Chercher une minoration simple de $q_k$ en fonction de $k$, puis étudier la série des écarts successifs.

#### Solution

Ici $L=\mathbb Q$ et les $a_i$ sont des entiers strictement positifs. La positivité interdit tout suffixe nul. Les valeurs $q_0=1$ et $q_1=a_1$ sont des entiers positifs. Par récurrence, il en va de même pour tous les $q_k$. Pour $k\geq2$, on peut donc utiliser $a_k\geq1$ et $q_{k-2}\geq1$ dans la récurrence, ce qui donne

$$
q_k\geq q_{k-1}+1.
$$

En partant de $q_1\geq1$, il suit que $q_k\geq k$ pour tout $k\geq1$. La formule de Q2.3 donne alors, dès $k=2$,

$$
|C_k-C_{k-1}|\leq\frac1{k(k-1)}.
$$

Pour vérifier que le majorant est sommable, il suffit d’écrire

$$
\frac1{k(k-1)}=\frac1{k-1}-\frac1k.
$$

Par télescopage, ses sommes partielles à partir de $2$ sont majorées par $1$. La série des différences est absolument convergente. Comme la somme des différences jusqu’au rang $n$ vaut $C_n-C_0$, **les convergents ont une limite réelle**.

> [!PIEGE]
> Montrer seulement que l’écart entre deux termes consécutifs tend vers zéro ne suffit pas. Les sommes partielles de la série harmonique ont aussi cette propriété. C’est la sommabilité du majorant qui permet de conclure ici.

## Partie 3 — Fractions continues de polynômes

On travaille dans $L=K(x)$. Le changement de variable formel $x=1/z$ transforme l’étude des termes de plus haut degré d’un polynôme en celle des termes de plus petits exposants d’une série. On abrège $\varphi(U)$ en $\widehat U$ pour toute fraction rationnelle $U$.

**Repère de notation.** Les minuscules $p_k,q_k$ représentent les composantes du convergent. Les majuscules $P_k,Q_k$ de Q3.6 serviront à calculer ce qu’il reste à développer après les premiers quotients partiels.

### Q3.1

> [!INDICATION]
> Écrire l’image d’un polynôme de degré deux pour repérer son premier exposant. Pour étudier $\psi$, chercher deux monômes dont les exposants se compensent à la multiplication.

#### Solution

**1. Inverse d’un polynôme.** Supposons que le terme dominant de $U$ soit $u_dx^d$. Le terme initial de $\widehat U$ est alors $u_d z^{-d}$. Par conséquent $v(\widehat U)=-d$. Comme $\varphi$ respecte l’inversion, Q1.3 donne

$$
\boxed{v\bigl(\varphi(1/U)\bigr)=d}.
$$

Plus généralement, si $U,V$ sont deux polynômes non nuls, la règle du produit donne

$$
v\bigl(\varphi(U/V)\bigr)=\deg V-\deg U.
$$

**2. Additivité et produit.** Pour chaque entier naturel $j$, la troncature lit le coefficient de $z^{-j}$ et en fait le coefficient de $x^j$. Lire ce coefficient dans la somme $a+b$ donne $a_{-j}+b_{-j}$. On a donc

$$
\boxed{\psi(a+b)=\psi(a)+\psi(b)}.
$$

La même lecture montre que $\psi$ commute avec la multiplication par un scalaire de $K$. En revanche, prenons $a=z$ et $b=z^{-1}$. On obtient $\psi(a)=0$ et $\psi(b)=x$. Le produit $ab$ vaut $1$, donc $\psi(ab)=1$, tandis que le produit des images est nul.

**3. Identité après troncature.** La série $\varphi(\psi(f))$ reprend exactement les termes d’exposants négatifs ou nuls de $f$. L’égalité avec $f$ équivaut à **l’absence de tout terme d’exposant strictement positif**. Cela revient à dire que $f$ est un polynôme en $z^{-1}$, car les exposants sont minorés.

> [!METHODE]
> On peut décomposer toute série en l’image de sa partie polynomiale et un reste de valuation strictement positive. En Q3.6, cette décomposition permettra de calculer une troncature par une division euclidienne.

### Q3.2

> [!INDICATION]
> Comparer les degrés des deux termes de la récurrence des dénominateurs. Contrôler aussi les inversions intérieures de la fraction à l’aide des valuations.

> [!INDICATION]
> Écrire les convergents comme des sommes d’écarts successifs. Pour un indice de coefficient fixé, chercher à partir de quel rang ces écarts ne contribuent plus.

#### Solution

**Les fractions sont définies.** Fixons un rang $k\geq1$. L’image du dernier suffixe $a_k$ a une valuation négative car $\deg a_k\geq1$. En remontant d’un étage, on ajoute à $\widehat a_i$ l’inverse du suffixe suivant. Cet inverse a une valuation positive. Tant que $i\geq1$, le terme initial de $\widehat a_i$, de valuation négative, subsiste par Q1.1. Ainsi tous les suffixes qu’il faut inverser sont non nuls. Le rang zéro se réduit à $a_0$ sans aucune division.

**Degré des dénominateurs.** Écrivons $d_k=\deg q_k$. Au départ $d_0=0$, et $d_1$ est le degré strictement positif de $a_1$. Supposons $d_{k-1}>d_{k-2}$. Dans

$$
q_k=a_kq_{k-1}+q_{k-2},
$$

le premier terme a un degré strictement supérieur à celui du second. Le terme dominant ne peut donc disparaître. Ainsi $q_k$ est non nul et son degré augmente de $\deg a_k$ par rapport au précédent. Par récurrence,

$$
\boxed{d_k=\sum_{i=1}^{k}\deg a_i}.
$$

Les degrés sont strictement croissants et vérifient $d_k\geq k$.

**Construction de la limite.** Pour $k\geq1$, notons $\Delta_k$ la différence $\widehat C_k-\widehat C_{k-1}$. L’identité de Q2.3 donne un numérateur constant non nul et un dénominateur de degré $d_k+d_{k-1}$. D’après Q3.1,

$$
v(\Delta_k)=d_k+d_{k-1}.
$$

Cette suite d’entiers strictement positifs croît strictement vers l’infini. Par conséquent, dans la somme

$$
F=\widehat C_0+\sum_{k\geq1}\Delta_k,
$$

chaque coefficient d’indice fixé ne reçoit qu’un nombre fini de contributions. Les puissances négatives proviennent toutes de $\widehat C_0$. Leurs exposants sont donc minorés et $F$ est bien une série de Laurent.

La somme arrêtée à $k$ vaut $\widehat C_k$ par télescopage. La différence avec la série complète commence par le terme initial de $\Delta_{k+1}$, car tous les écarts suivants ont une valuation strictement supérieure. On obtient même l’égalité

$$
\boxed{v(F-\widehat C_k)=d_{k+1}+d_k}.
$$

Le membre de droite tend vers $+\infty$. C’est la convergence demandée.

> [!PIEGE]
> En Q2.4, la positivité et les valeurs absolues intervenaient dans une preuve sur les réels. Ici $K$ peut être un corps quelconque de caractéristique différente de $2$. Le raisonnement porte sur des indices entiers de coefficients.

### Q3.3

> [!INDICATION]
> Si un quotient complet était rationnel, remonter d’une étape dans sa définition. Utiliser ensuite la nature des exposants que $\psi$ élimine.

> [!INDICATION]
> Dans la fraction arrêtée à $a_k$, rétablir ce qui manque en utilisant $\alpha_{k+1}$. Pour comparer à $p_k/q_k$, multiplier en croix et reconnaître un déterminant.

#### Solution

Cette fois, la série $F$ est connue et on cherche ses quotients partiels. On part de $\alpha_0=F$ et on pose $a_k=\psi(\alpha_k)$. Le reste à inverser est

$$
R_k=\alpha_k-\widehat a_k.
$$

**Existence à tout rang.** Supposons $\alpha_k$ hors du sous-corps $\varphi(K(x))$. Alors $R_k$ est non nul puisque $\widehat a_k$ appartient à ce sous-corps. La troncature a enlevé tous les exposants négatifs ou nuls, donc $v(R_k)>0$. Son inverse existe et donne $\alpha_{k+1}$ de valuation négative.

Si cet inverse était dans le sous-corps, il en irait de même de

$$
\alpha_k=\widehat a_k+\frac1{\alpha_{k+1}}.
$$

C’est impossible. La propriété, vraie au rang zéro par l’hypothèse sur $F$, se propage par récurrence. Pour tout $i\geq1$, $\psi$ lit notamment le terme initial de $\alpha_i$, d’où

$$
\deg a_i=-v(\alpha_i).
$$

Ainsi **tous les quotients partiels après le premier sont de degré au moins un**.

**Remontée exacte.** Le quotient complet $\alpha_{k+1}$ représente la partie encore à développer. Les transformations de Q2.1, avec les coefficients $\widehat a_i$, agissent maintenant sur la colonne de composantes $\alpha_{k+1}$ et $1$. On obtient

$$
\boxed{F=\frac{\alpha_{k+1}\widehat p_k+\widehat p_{k-1}}{\alpha_{k+1}\widehat q_k+\widehat q_{k-1}}}.
$$

Au rang zéro, cette formule donne bien $\widehat a_0+1/\alpha_1$ puisque $p_{-1}=1$ et $q_{-1}=0$. On peut aussi la prolonger d’un rang en remplaçant $\alpha_{k+1}$ par $\widehat a_{k+1}+1/\alpha_{k+2}$ et en appliquant les récurrences aux deux lignes du quotient.

**Erreur exacte.** Notons $H_k$ le dénominateur de la formule encadrée. Le premier terme a pour valuation $-\deg a_{k+1}-d_k$, soit $-d_{k+1}$ par Q3.2. L’autre terme a pour valuation $-d_{k-1}$ si $k\geq1$, et il est nul au rang zéro. Le premier terme impose donc

$$
v(H_k)=-d_{k+1}.
$$

Dans le calcul de l’erreur, les deux termes contenant $\alpha_{k+1}$ s’éliminent. On trouve

$$
\widehat p_k-F\widehat q_k
=\frac{\widehat p_k\widehat q_{k-1}-\widehat p_{k-1}\widehat q_k}{H_k}.
$$

Le numérateur est le déterminant de Q2.3, qui vaut $(-1)^{k+1}$. La valuation du quotient vaut donc $d_{k+1}$. Il reste à diviser par $\widehat q_k$, de valuation $-d_k$, pour obtenir

$$
\boxed{v(F-\widehat C_k)=d_{k+1}+d_k}.
$$

Cela tend vers $+\infty$. La limite des convergents construits à partir de $F$ est donc **précisément $F$**.

> [!METHODE]
> Distinguer l’erreur sur la fraction et l’erreur après multiplication par le dénominateur. Ce facteur de valuation négative fait perdre $d_k$ unités de valuation. Le lemme suivant utilise l’erreur après multiplication.

### Q3.4

> [!INDICATION]
> Pour décomposer un couple de polynômes, réunir deux couples de convergents voisins en une matrice. Vérifier que l’on peut inverser celle-ci sans introduire de dénominateur polynomial de degré positif.

> [!INDICATION]
> Comparer le degré de $q$ à ceux des deux termes qui le composent. Si les termes dominants doivent se compenser, traduire cette compensation en une relation sur les degrés des multiplicateurs.

> [!INDICATION]
> Pour conclure, placer le degré de $q$ entre deux degrés consécutifs. Dans le cas proportionnel, soustraire les erreurs après avoir mis les dénominateurs à la même échelle.

#### Solution

**1. L’erreur des convergents.** On note

$$
\varepsilon_j=\widehat p_j-F\widehat q_j.
$$

Le calcul de Q3.3 a donné un quotient de numérateur constant non nul et de dénominateur de valuation $-d_{j+1}$. Par conséquent,

$$
\boxed{v(\varepsilon_j)=d_{j+1}}.
$$

Cette valuation est strictement supérieure à $d_j$ par Q3.2. L’identité vaut même pour $j=0$, cas utile si le degré de $q$ est inférieur à celui de $q_1$.

**2. Décomposition de $(q,p)$.** Pour $k\geq1$, posons

$$
T_k=\begin{pmatrix}q_{k-1}&q_k\\p_{k-1}&p_k\end{pmatrix}.
$$

Son déterminant $\delta_k$ vaut $(-1)^{k-1}$ par Q2.3. Par la formule d’inversion en dimension deux,

$$
T_k^{-1}=\frac1{\delta_k}\begin{pmatrix}p_k&-q_k\\-p_{k-1}&q_{k-1}\end{pmatrix}.
$$

Le facteur $1/\delta_k$ est un scalaire non nul. Appliquer cette matrice à la colonne de composantes $q,p$ fournit des **polynômes** $a,b$, uniques, tels que

$$
q=aq_{k-1}+bq_k,
$$

$$
p=ap_{k-1}+bp_k.
$$

**3. Le cas où $q$ n’est pas proportionnel à $q_{k-1}$.** Les polynômes $p,q$ sont premiers entre eux et $\deg q$ appartient à $[d_{k-1},d_k[$.

- Si $a=0$, le polynôme non nul $q$ est multiple de $q_k$. Son degré serait alors au moins égal à $d_k$.
- Si $b=0$, le polynôme $a$ est un diviseur commun des deux polynômes. Il est donc constant non nul, d’où la proportionnalité exclue.

Les deux termes de la décomposition de $q$ sont donc non nuls. Le terme $bq_k$ a un degré au moins égal à $d_k$, strictement supérieur à celui de la somme. Pour que son terme dominant disparaisse, il faut que les deux termes de la somme aient même degré. Cela impose

$$
\deg a+d_{k-1}=\deg b+d_k.
$$

L’erreur se décompose elle aussi en deux contributions.

$$
\widehat p-F\widehat q=\widehat a\,\varepsilon_{k-1}+\widehat b\,\varepsilon_k.
$$

Utilisons le point 1 et la règle du produit de Q1.1.

$$
v(\widehat a\,\varepsilon_{k-1})=d_k-\deg a,
$$

$$
v(\widehat b\,\varepsilon_k)=d_{k+1}-\deg b.
$$

La relation sur les degrés donne $d_k-\deg a=d_{k-1}-\deg b$. En soustrayant la première valuation de la seconde, on trouve $d_{k+1}-d_{k-1}$, strictement positif. Les termes initiaux des deux erreurs ne peuvent donc se compenser. La plus petite valuation est celle du premier terme. Cela prouve

$$
\boxed{v(\widehat p-F\widehat q)=d_k-\deg a}.
$$

**4. Réciproque.** Supposons $p,q$ premiers entre eux, $q$ non nul, et

$$
v(\widehat p-F\widehat q)>\deg q.
$$

La suite des $d_i$ est strictement croissante, part de zéro et tend vers l’infini. Choisissons $k$ comme le premier indice tel que $d_k>\deg q$. Alors $k\geq1$ et $d_{k-1}\leq\deg q$.

Si $q$ n’est pas proportionnel à $q_{k-1}$, le point 3 donne pour valuation $d_{k-1}-\deg b$. Puisque $b$ est un polynôme non nul, cette valeur est au plus $d_{k-1}$, donc au plus $\deg q$. L’hypothèse l’interdit.

Il existe donc un scalaire non nul $\lambda$ tel que $q=\lambda q_{k-1}$. Pour identifier le numérateur, formons la différence

$$
\varphi(p-\lambda p_{k-1})=(\widehat p-F\widehat q)-\lambda\varepsilon_{k-1}.
$$

La première erreur a par hypothèse une valuation strictement supérieure à $\deg q$. La seconde a pour valuation $d_k$, également strictement supérieure à $\deg q$. La différence est donc de valuation strictement positive. Or l’image par $\varphi$ d’un polynôme non nul commence à un exposant négatif ou nul. Le polynôme $p-\lambda p_{k-1}$ est donc nul, et

$$
\boxed{\frac pq=\frac{p_{k-1}}{q_{k-1}}}.
$$

C’est le **lemme de meilleure approximation**.

> [!PIEGE]
> Connaître le dénominateur à un facteur près ne détermine pas le numérateur. La dernière soustraction utilise l’hypothèse sur l’erreur une seconde fois pour lever cette ambiguïté.

### Q3.5

> [!INDICATION]
> Retirer la puissance initiale de $z$ de la racine formelle. Repérer jusqu’à quel indice le développement ainsi décalé contribue encore à la partie polynomiale.

> [!INDICATION]
> Écrire le coefficient d’indice $i$ d’un carré. Les deux termes extrêmes du produit de convolution permettent d’isoler le nouveau coefficient.

#### Solution

On suppose $D$ unitaire, non carré, de degré $2m$ avec $m\geq1$. Notons $D_j$ le coefficient de $x^j$ dans $D$. Comme $D$ est unitaire, $\widehat D$ commence par $z^{-2m}$. D’après Q1.6, sa racine formelle normalisée $S$ commence par $z^{-m}$. Posons

$$
B=z^mS.
$$

Son coefficient constant $b_0$ vaut $1$. Le carré est connu explicitement,

$$
B^2=1+D_{2m-1}z+\cdots+D_0z^{2m}.
$$

Comme $S=z^{-m}B$, le coefficient $b_i$ est décalé à l’exposant $i-m$. Les termes conservés par $\psi$ correspondent donc aux indices allant de $0$ à $m$ **inclus**. Pour chaque indice $i$ de $1$ à $m$, on a

$$
D_{2m-i}=2b_i+\sum_{j=1}^{i-1}b_j b_{i-j}.
$$

En effet, les termes extrêmes de la convolution sont $b_0b_i$ et $b_ib_0$. Les autres utilisent uniquement des coefficients déjà calculés. Puisque $2$ est inversible dans $K$, cette équation donne $b_i$ et conduit au calcul de

$$
\boxed{\psi(S)=\sum_{i=0}^{m}b_i x^{m-i}}.
$$

```text
fonction partie_racine(D)
    m ← degre(D) / 2
    b ← tableau de longueur m + 1
    b[0] ← 1
    A ← 1
    pour i de 1 à m
        somme ← 0
        pour j de 1 à i − 1
            somme ← somme + b[j] * b[i − j]
        b[i] ← (coefficient(D, 2*m − i) − somme) / 2
        A ← x * A + b[i]
    retourner A
```

À la fin du tour $i$, le polynôme $A$ vaut $b_0x^i+b_1x^{i-1}+\cdots+b_i$. C’est la construction de Horner. Le tableau ne stocke que des scalaires et la somme intérieure ne demande aucun produit de polynômes. **On ne construit aucun polynôme de degré supérieur à $m$. Le degré maximal en incluant l’entrée est $2m$.**

**Exemple du sujet.** Pour le quartique de la page 6,

$$
D=x^4+4x^3-6x^2+4x+1,
$$

il suffit de calculer deux coefficients après $b_0$. L’équation $2b_1=4$ donne $b_1=2$. L’équation $2b_2+b_1^2=-6$ donne $b_2=-5$. La partie polynomiale est donc

$$
\boxed{A=x^2+2x-5}.
$$

On peut contrôler le dernier coefficient en vérifiant que $D-A^2$ est de degré strictement inférieur à $m$. Ici ce reste vaut $24(x-1)$.

> [!METHODE]
> La question propose de s’inspirer de Newton. On peut aussi exploiter directement l’équation du carré, car seule une troncature est requise. On obtient ainsi un calcul triangulaire en $O(m^2)$ opérations dans le corps.

### Q3.6

> [!INDICATION]
> Pour prouver qu’une division est exacte à chaque étape, chercher une divisibilité vraie au départ et examiner ce que devient le carré de $P_{k+1}$ modulo $Q_k$.

> [!INDICATION]
> Pour calculer une partie polynomiale, effectuer une division euclidienne sur les polynômes disponibles. Contrôler séparément le reste de cette division et les puissances de $z$ supprimées par $\psi$.

> [!INDICATION]
> Après avoir soustrait la partie polynomiale du quotient complet, inverser puis multiplier le numérateur et le dénominateur par l’expression conjuguée.

#### Solution

Conservons $S$ et $A=\psi(S)$ de Q3.5. Il faut pouvoir appliquer à $S$ la construction infinie de Q3.3.

**Rappel de cours.** Une fraction rationnelle peut s’écrire $U/V$ avec $U,V$ premiers entre eux. Si son carré est un polynôme $D$, alors $U^2=DV^2$. Tout facteur irréductible du dénominateur diviserait le carré du numérateur et donc le numérateur. Ainsi $V$ est constant et $D$ est un carré dans $K[x]$. Ici $D$ n’est pas un carré. L’injectivité de $\varphi$ exclut donc que $S$ appartienne à $\varphi(K(x))$.

**1. Les divisions exactes.** La récurrence part de $P_0=0$ et $Q_0=1$. On veut conserver à la fois la non-nullité de $Q_k$ et la divisibilité

$$
Q_k\mid D-P_k^2.
$$

C’est vrai au départ. Supposons ces propriétés établies au rang $k$ avec des polynômes $P_k,Q_k$. On peut former le quotient euclidien $a'_k$ de $P_k+A$ par $Q_k$. Le polynôme suivant est

$$
P_{k+1}=a'_kQ_k-P_k.
$$

En réduisant modulo $Q_k$, on voit que $P_{k+1}$ est congru à $-P_k$. Les deux carrés sont donc congrus, ce qui assure la divisibilité de $D-P_{k+1}^2$ par $Q_k$. De plus ce numérateur ne peut s’annuler identiquement, puisque $D$ n’est pas un carré. Il en résulte que

$$
Q_{k+1}=\frac{D-P_{k+1}^2}{Q_k}
$$

est un polynôme non nul. Il divise à son tour $D-P_{k+1}^2$, ce qui achève la récurrence.

**2. Calcul de la partie polynomiale.** Décomposons la série $F$ en

$$
F=\varphi(\psi(F))+E
$$

avec $v(E)>0$. Pour un polynôme $Q$ non nul, écrivons $\psi(F)=UQ+R$, où le reste est nul ou de degré strictement inférieur à celui de $Q$. En divisant l’égalité entre séries par $\widehat Q$, on obtient

$$
\frac{F}{\widehat Q}=\widehat U+\varphi(R/Q)+\frac E{\widehat Q}.
$$

Le dernier terme a pour valuation $v(E)+\deg Q$, strictement positive. Le terme central est nul si le reste est nul. Sinon sa valuation vaut $\deg Q-\deg R$, strictement positive elle aussi. Seul $\widehat U$ contribue après troncature, donc

$$
\boxed{\psi(F/\widehat Q)=U}.
$$

Pour $F=\widehat P_k+S$, l’additivité de $\psi$ donne le dividende $P_k+A$ de la récurrence. Le quotient est donc

$$
\boxed{a'_k=\psi\left(\frac{\widehat P_k+S}{\widehat Q_k}\right)}.
$$

**3. Identification des deux algorithmes.** Au rang zéro, $\alpha_0=S$ est bien le quotient obtenu avec les valeurs initiales de $P_0,Q_0$. Au rang $k$, supposons

$$
\alpha_k=\frac{\widehat P_k+S}{\widehat Q_k}.
$$

Le point 2 donne $a_k=a'_k$. Après soustraction de $\widehat a_k$, la relation définissant $P_{k+1}$ donne

$$
\alpha_k-\widehat a_k=\frac{S-\widehat P_{k+1}}{\widehat Q_k}.
$$

L’inversion du reste conduit à

$$
\alpha_{k+1}=\frac{\widehat Q_k(S+\widehat P_{k+1})}{\varphi(D-P_{k+1}^2)}.
$$

Or $D-P_{k+1}^2=Q_kQ_{k+1}$. On simplifie par $\widehat Q_k$ et on obtient

$$
\boxed{\alpha_{k+1}=\frac{\widehat P_{k+1}+S}{\widehat Q_{k+1}}}.
$$

L’hérédité est établie. Les deux procédés produisent **les mêmes quotients partiels à chaque rang**.

> [!PIEGE]
> Pour obtenir $a'_k$, on garde le quotient d’une division euclidienne dont le reste peut être non nul. Pour obtenir $Q_{k+1}$, la division est exacte. Une fois $A$ connu, toutes les opérations portent sur des polynômes de taille finie.

## Partie 4 — Application aux intégrales pseudo-hyperelliptiques

On travaille sur $\mathbb R$. Le polynôme $h$ est non nul. Le polynôme $D$, unitaire de degré $2m\geq4$, n’est pas un carré et reste strictement positif sur l’intervalle considéré.

Deux objets interviennent. La fonction $s(x)=\sqrt{D(x)}$ est réelle et positive. La série $S$ est la racine formelle de $\widehat D$ de terme initial $z^{-m}$. Pour passer de l’une à l’autre, on établira une **identité entre polynômes**, que l’on pourra ensuite transporter par $\varphi$.

### Q4.1

> [!INDICATION]
> Dériver l’égalité en $x$. Éliminer les dénominateurs, puis regrouper les termes en fonction de la présence ou de l’absence de la racine carrée.

> [!INDICATION]
> Justifier pourquoi les deux coefficients polynomiaux doivent s’annuler séparément. Chercher ensuite comment les faire apparaître dans la dérivée de la quantité étudiée.

#### Solution

**Rappel de cours.** Pour une fonction continue, l’intégrale à borne supérieure variable est une primitive qui s’annule au point de départ. Pour une fonction dérivable positive $g$, la dérivée de $\log g$ est $g'/g$.

Ici $g=a+bs$ est strictement positive par l’hypothèse logarithmique. La dérivée de $s^2=D$ donne $s'=D'/(2s)$, car $s$ est partout positive sur l’intervalle. L’égalité des dérivées s’écrit donc

$$
\frac h s=\frac{a'+b's+bD'/(2s)}{a+bs}.
$$

Multiplions par $s(a+bs)$ et remplaçons $s^2$ par $D$. On obtient

$$
(a'-hb)s+Db'+\frac12D'b-ha=0.
$$

Pourquoi séparer les deux termes ? Si le polynôme $a'-hb$ était non nul, il existerait un sous-intervalle de longueur positive où il ne s’annulerait pas. On pourrait y exprimer $s$ comme fraction rationnelle. En élevant au carré puis en éliminant les dénominateurs, l’égalité serait polynomiale et vraie en une infinité de points, donc identique. Comme en Q3.6, $D$ serait alors un carré. Cette contradiction donne successivement

$$
\boxed{a'=hb},
$$

$$
\boxed{Db'+\frac12D'b=ha}.
$$

Posons $N=a^2-Db^2$. On appellera ce polynôme la norme du couple. Sa dérivée se regroupe sous la forme

$$
N'=2aa'-2b\left(Db'+\frac12D'b\right).
$$

Les deux identités encadrées transforment les deux produits en une même expression $2ahb$. Ainsi $N'=0$ et $N$ est constant.

Si cette constante était nulle, un polynôme $b$ non nul conduirait à $D=(a/b)^2$, ce que l’on vient d’exclure. Si $b$ était nul, $a$ le serait aussi et l’argument du logarithme serait nul. Il existe donc un réel $\mu$ non nul tel que

$$
\boxed{a^2-Db^2=\mu}.
$$

> [!METHODE]
> Conserver les deux identités différentielles. La norme ne contient plus $h$. Pour reconnaître l’intégrale précise donnée en entrée, il faudra réintroduire cette information.

### Q4.2

> [!INDICATION]
> Comparer les termes dominants dans l’identité de Q4.1. Examiner aussi ce qui arriverait à un diviseur commun de $a$ et $b$.

> [!INDICATION]
> Factoriser la norme dans le corps des séries de Laurent. Choisir le signe qui permet de lire immédiatement la valuation de la somme, puis en déduire celle de la différence.

#### Solution

Pour appliquer Q3.4, il faut obtenir une fraction irréductible et une erreur de valuation strictement supérieure au degré de son dénominateur.

**Irréductibilité.** Si $b$ était nul, la seconde identité différentielle de Q4.1 imposerait $ha=0$ et donc $a=0$. Inversement, si $a$ était nul, la première identité imposerait $b=0$. Les deux possibilités contredisent la norme non nulle. De plus, tout diviseur commun de $a$ et $b$ diviserait la constante $\mu$. Ainsi les deux polynômes sont premiers entre eux.

**Choix du signe.** Le degré de $Db^2$ est strictement positif. Pour que la différence avec $a^2$ soit constante, les deux termes dominants doivent s’annuler. La comparaison des degrés donne

$$
\deg a=m+\deg b.
$$

La comparaison des coefficients dominants, puisque $D$ est unitaire, montre que ceux de $a$ et $b$ sont égaux au signe près. Choisissons $\sigma\in\{-1,1\}$ pour que $u=\sigma a$ ait le même coefficient dominant que $b$.

**Calcul formel.** Les termes initiaux de $\widehat u$ et de $S\widehat b$ ont maintenant même exposant et même coefficient. Dans la somme, le coefficient double et reste non nul. Ainsi

$$
v(\widehat u+S\widehat b)=-\deg a.
$$

L’identité polynomiale de Q4.1, transportée par $\varphi$, donne

$$
(\widehat u-S\widehat b)(\widehat u+S\widehat b)=\mu.
$$

La constante non nulle est de valuation zéro. La règle du produit donne donc

$$
v(\widehat u-S\widehat b)=m+\deg b.
$$

Comme $m>0$, cette valuation dépasse strictement $\deg b$. Le lemme de Q3.4 s’applique à la série irrationnelle $S$ et au couple $(u,b)$. On conclut que **$a/b$ est, au signe près, un convergent de $S$**.

> [!PIEGE]
> Dans la différence, les premiers termes se compensent. Le seul examen de ces termes ne renseigne pas sur le premier coefficient qui subsiste. Le produit constant permet de trouver l’ordre exact en étudiant la somme.

### Q4.3

> [!INDICATION]
> Appliquer Q3.3 à l’indice qui fait intervenir $\alpha_k$, puis remplacer ce quotient complet par l’expression de Q3.6. Séparer les coefficients rationnels et ceux de la racine.

> [!INDICATION]
> Éliminer $P_k$ entre les deux égalités. Identifier le déterminant de deux convergents voisins avant de fixer le signe.

> [!INDICATION]
> Lorsqu’un diviseur $Q_k$ est constant, examiner la division euclidienne suivante. Comparer les quotients complets obtenus après cette étape et après la toute première étape.

#### Solution

**Identité de norme.** Pour alléger le calcul, identifions les polynômes à leurs images par $\varphi$. Posons $(p,q)=(p_{k-1},q_{k-1})$ et $(r,t)=(p_{k-2},q_{k-2})$. Au rang $k=1$, le second couple vaut $(1,0)$. Q3.3 s’écrit

$$
S=\frac{\alpha_kp+r}{\alpha_kq+t}.
$$

En multipliant par le dénominateur et en isolant les termes qui contiennent $\alpha_k$, on trouve

$$
\alpha_k(p-Sq)=St-r.
$$

La formule de Q3.6 donne alors

$$
(P_k+S)(p-Sq)=Q_k(St-r).
$$

Développons en utilisant $S^2=D$ après identification. La série $S$ étant irrationnelle sur $K(x)$, ses coefficients dans les deux membres coïncident, de même que les termes rationnels. Cela donne

$$
p-P_kq=Q_kt,
$$

$$
P_kp-Dq=-Q_kr.
$$

La première ligne multipliée par $p$ et la seconde par $q$ font apparaître deux termes opposés en $P_kpq$. En additionnant,

$$
p^2-Dq^2=Q_k(pt-qr).
$$

Le déterminant a ici pour dernier indice $k-1$. Le produit matriciel correspondant a donc $k$ facteurs, chacun de déterminant $-1$. On obtient l’identité polynomiale

$$
\boxed{p_{k-1}^2-Dq_{k-1}^2=(-1)^k Q_k}.
$$

Au premier rang, $p_0=A$ et $q_0=1$. On retrouve bien le signe négatif puisque $Q_1=D-A^2$.

**Existence d’un indice positif avec $Q_k$ constant.** C’est ici que l’on reprend l’hypothèse de Q4.1, à savoir l’existence d’une primitive de la forme demandée. Par Q4.2, pour un certain $j\geq0$,

$$
\frac{\sigma a}{b}=\frac{p_j}{q_j}.
$$

Le déterminant de Q2.3 est une constante non nulle. Tout diviseur commun à $p_j,q_j$ la divise aussi, donc ces polynômes sont premiers entre eux. Les deux fractions sont irréductibles. Par produit en croix et coprimalité, leurs numérateurs se divisent mutuellement. Il existe alors un scalaire $\lambda\ne0$ tel que $(\sigma a,b)=\lambda(p_j,q_j)$. L’identité de Q4.1 entraîne

$$
p_j^2-Dq_j^2=\frac{\mu}{\lambda^2}.
$$

Il s’ensuit que **$Q_{j+1}$ est une constante non nulle**.

**Retour à un quotient complet déjà rencontré, à un facteur près.** Fixons un rang $k\geq1$ pour lequel $Q_k$ est une constante $c$. Le quotient euclidien de $P_k+A$ par $c$ est simplement $(P_k+A)/c$. Par les relations de Q3.6,

$$
P_{k+1}=A,
$$

$$
Q_{k+1}=\frac{D-A^2}{c}.
$$

Or $P_1=A$ et $Q_1=D-A^2$. En comparant les expressions des quotients complets, on en déduit

$$
\alpha_{k+1}=c\alpha_1.
$$

Supposons $\alpha_{k+i}=\lambda\alpha_i$ pour un certain $i\geq1$ et un scalaire non nul. La linéarité de $\psi$ donne $a_{k+i}=\lambda a_i$. Le reste est lui aussi multiplié par $\lambda$. Son inverse est donc multiplié par $\lambda^{-1}$, d’où

$$
\alpha_{k+i+1}=\lambda^{-1}\alpha_{i+1}.
$$

À partir du rang un, les facteurs successifs alternent entre $c$ et $1/c$. Pour tout $i\geq1$, on a donc

$$
\boxed{a_{k+i}=c^{(-1)^{i-1}}a_i}.
$$

La suite des quotients partiels est **quasi-périodique dès le rang $1$**, avec décalage $k$.

> [!PIEGE]
> L’identité de norme s’établit pour tout $D$ admissible. C’est le couple fourni par l’hypothèse de Q4.1 qui permet ici d’obtenir un $Q_k$ constant de rang strictement positif. Le fait que $Q_0$ vaille toujours $1$ ne donne aucun retour à un rang antérieur.

### Q4.4

> [!INDICATION]
> Distinguer trois tâches. Énumérer les fractions candidates, reconnaître celles qui correspondent au polynôme $h$ donné, puis fixer le facteur commun des deux polynômes grâce à la borne inférieure de l’intégrale.

> [!INDICATION]
> Examiner ce que donne la dérivation d’une norme constante si l’une des deux identités différentielles de Q4.1 est déjà vérifiée. Pour le logarithme réel, étudier les zéros de son argument sur tout l’intervalle.

#### Solution

**Organisation du calcul.** Les questions 4.2 et 4.3 permettent d’essayer les convergents dans l’ordre en conservant uniquement les rangs $j$ où $Q_{j+1}$ est constant. On doit essayer les deux signes relatifs entre numérateur et dénominateur. Un changement de signe commun disparaît lors de la normalisation finale.

Fixons $x_0$ comme dans l’intégrale. Le calcul suivant utilise des opérations exactes. Pour traiter le rang zéro par la même récurrence que les autres, on ajoute deux couples initiaux. Le couple de rang $-2$ vaut $(0,1)$. Celui de rang $-1$ vaut $(1,0)$.

```text
fonction primitive(D, h)
    A ← partie_racine(D)
    (P, Q) ← (0, 1)
    (p_ancien, q_ancien) ← (0, 1)
    (p, q) ← (1, 0)
    tant que vrai
        t ← quotient_euclidien(P + A, Q)
        P ← t * Q − P
        Q ← quotient_exact(D − P * P, Q)
        (p_ancien, p) ← (p, t * p + p_ancien)
        (q_ancien, q) ← (q, t * q + q_ancien)
        si degre(Q) = 0
            pour signe dans [1, −1]
                u ← signe * p
                w ← q
                si derivee(u) = h * w
                    c ← u(x₀) + w(x₀) * racine(D(x₀))
                    retourner (u / c, w / c)
```

Les affectations par couples sont simultanées. Au premier tour, $t=A$ et le couple calculé est $(A,1)$. À chaque tour de rang $j$, le quotient $t$ est $a_j$. Les variables $P,Q$ passent au rang $j+1$. Le couple $(p,q)$ passe au rang $j$. Le test porte donc sur le bon indice de Q4.3.

**Pourquoi un seul test de dérivée suffit.** Pour un candidat $(u,w)$ retenu par le test de degré, la norme $u^2-Dw^2$ est constante non nulle. Sa dérivation donne

$$
uu'=w\left(Dw'+\frac12D'w\right).
$$

Si $u'=hw$, on simplifie l’identité polynomiale par $w$, non nul puisque c’est un dénominateur de convergent. On obtient automatiquement

$$
Dw'+\frac12D'w=hu.
$$

Cette simplification dans $\mathbb R[x]$ est valable même si $w$ a des racines réelles. En reprenant le calcul de Q4.1 dans l’autre sens, la fonction $g=u+ws$ vérifie

$$
g'=\frac{h}{s}g.
$$

**Valeur au point de départ.** Le produit de $g$ par $u-ws$ vaut la constante non nulle de Q4.3. Ainsi $g$ ne s’annule jamais sur l’intervalle. Par continuité, son signe est constant, même si ce signe est négatif. On pose $c=g(x_0)$ et l’on renvoie

$$
\boxed{(a,b)=\left(\frac uc,\frac wc\right)}.
$$

L’argument du logarithme est alors la fonction positive $g/c$. Sa valeur en $x_0$ est $1$, et son logarithme a pour dérivée $h/s$. On a bien

$$
\boxed{\int_{x_0}^x\frac{h(t)}{s(t)}\,dt=\log\bigl(a(x)+b(x)s(x)\bigr)}.
$$

Seule cette mise à l’échelle dépend de $x_0$. On peut garder la valeur de $c$ sous forme symbolique si la borne inférieure reste un paramètre.

**Arrêt.** Si la solution existe, un des couples énumérés lui est proportionnel par Q4.2 et Q4.3. Le caractère constant non nul de la norme et la relation sur la dérivée sont préservés par un même facteur scalaire non nul. Cet essai réussira donc au plus tard au rang correspondant. Inversement, tout retour vient d’être justifié. **En l’absence de solution, la boucle ne s’arrête jamais**, puisque Q3.6 fournit des quotients à tout rang.

**Vérification sur l’exemple de la page 6.** Reprenons le quartique de Q3.5 et $h=6x$. Suivons le quotient partiel et le nouveau dénominateur à chaque division.

- Au rang $0$, le quotient est $x^2+2x-5$ et l’on trouve $Q_1=24(x-1)$.
- Au rang $1$, le quotient est $(x+3)/12$ et l’on trouve $Q_2=-x/3$.
- Au rang $2$, le quotient est $-6(x+2)$ et l’on trouve $Q_3=36x$.
- Au rang $3$, le quotient est $(x+2)/18$ et l’on trouve $Q_4=2(1-x)/9$.
- Au rang $4$, le quotient est $-9(x+3)$ et l’on trouve $Q_5=-108$.

Le premier rang à examiner est donc $4$. Pour éviter les fractions, multiplions les deux composantes du convergent par $4$. On retrouve ainsi les deux polynômes imprimés dans l’énoncé.

$$
u=x^6+12x^5+45x^4+44x^3-33x^2+43,
$$

$$
w=x^4+10x^3+30x^2+22x-11.
$$

Le signe est confirmé par $u'=6xw$. La norme de $(p_4,q_4)$ vaut $108$. Après multiplication des deux polynômes par $4$, elle vaut $1728$. Diviser l’argument par sa valeur en $x_0$ explique le terme constant ajouté au logarithme dans l’énoncé.

> [!PIEGE]
> Un premier retour à une norme constante peut correspondre à un autre intégrande. Prenons $D=x^4-1$ sur $[2,3]$. Le premier couple $(x^2,1)$ a pour norme $1$ et correspond à $h=2x$. Pour $h=4x$, il faut poursuivre. En changeant les deux signes du couple suivant, on obtient $(2x^4-1,2x^2)$, de norme $1$, qui vérifie cette fois le test de dérivation.

## Bilan

- **Calcul formel.** Fixer l’indice à calculer avant d’agir sur une série infinie. En Q1.4 et Q3.5, cet indice donne la taille du tableau. En Q1.6 et Q3.2, il permet de prouver la stabilisation.
- **Fractions continues.** Retenir que les deux colonnes du produit matriciel sont deux couples consécutifs. Leur déterminant contrôle à la fois les écarts, l’irréductibilité et le changement de base utilisé en Q3.4.
- **Meilleure approximation.** Pour deux polynômes premiers entre eux, comparer la valuation de l’erreur après multiplication par le dénominateur au degré de celui-ci. Le signe strict de l’inégalité est essentiel.
- **Primitives.** La norme donne les candidats, la dérivation choisit l’intégrande, puis la valeur en $x_0$ fixe le logarithme réel. Ces trois contrôles répondent à trois conditions différentes de l’identité cherchée.

Pour reprendre la partie la plus difficile, on peut refaire Q3.4 en écrivant côte à côte les degrés égaux des termes qui se compensent et les valuations distinctes des deux contributions à l’erreur. En Q4.2, repérer ensuite où intervient le caractère unitaire de $D$.

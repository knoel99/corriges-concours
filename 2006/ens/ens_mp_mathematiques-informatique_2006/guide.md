# ENS MP — Mathématiques-informatique 2006 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

Comment un logiciel de calcul formel peut-il retrouver les polynômes qui figurent dans le logarithme de la page 6 ? L’épreuve de **quatre heures** du groupe I comporte **20 questions**. Elle fait intervenir deux racines carrées de nature différente. L’une est une fonction sur un intervalle réel. L’autre se calcule coefficient par coefficient en remplaçant $x$ par $1/z$. L’identité polynomiale établie en Q4.1 permet de passer de l’une à l’autre.

- **Partie 1.** On définit les opérations sur les séries de Laurent et on construit une racine carrée par approximations successives.
- **Partie 2.** On évalue une fraction continue avec une seule inversion et on compare deux convergents consécutifs.
- **Partie 3.** On relie degrés et valuations. On prouve qu’une approximation assez précise figure nécessairement parmi les convergents, puis on apprend à les calculer avec des polynômes.
- **Partie 4.** On retrouve les candidats au logarithme, on démontre une quasi-périodicité et on contrôle que le numérateur de l’intégrande est bien celui demandé.

Les deux premières parties sont indépendantes. On peut leur consacrer environ 45 et 35 minutes, réserver 90 minutes à la partie 3 et 60 à la partie 4, puis garder 10 minutes pour relire les indices et les signes. La Q3.4 est la plus délicate. En cas de blocage, son énoncé permet de poursuivre. Les Q3.1, Q3.5 et Q4.1 offrent trois occasions de reprendre le problème par un calcul direct.

## Partie 1 — Séries de Laurent formelles

**Rappel de cours.** Une série de Laurent formelle peut comporter un nombre fini de puissances négatives de $z$. Sa valuation $v$ est l’indice du premier coefficient non nul, avec $v(0)=+\infty$. La notation $[z^i]f$ désigne le coefficient de $z^i$ dans $f$. L’égalité de deux séries signifie l’égalité de tous leurs coefficients.

### Q1.1

> [!INDICATION]
> Pour la somme, regarder d’abord les indices situés strictement avant les deux premiers coefficients non nuls. Examiner ensuite ce qui se passe au premier indice possible.

> [!INDICATION]
> Pour le produit, fixer $i$ et remplacer le second indice de la convolution par $i-j$. Traduire les deux conditions de non-nullité en bornes sur $j$.

#### Solution

**1. Somme.** Considérons d’abord deux séries non nulles, de valuations $r$ et $s$. Dès que $i<\min(r,s)$, les deux coefficients d’indice $i$ sont nuls. C’est bien une borne inférieure du support de la somme. Ainsi

$$
\boxed{v(a+b)\geq\min(v(a),v(b))}
$$

Si $r<s$, le coefficient d’indice $r$ de la somme est exactement $a_r$, qui est non nul. Si $s<r$, il suffit d’échanger les rôles. L’égalité est donc acquise pour des valuations différentes. Si une série est nulle, on retrouve l’autre.

**2. Produit.** Pour que $a_jb_{i-j}$ soit non nul, il faut $j\geq r$ et $i-j\geq s$. Les entiers possibles vont de $r$ à $i-s$, bornes comprises. Cet intervalle peut être vide. Il y a au maximum

$$
\boxed{N_i=\max(0,i-r-s+1)}
$$

termes non nuls. On atteint cette borne en prenant toutes les valeurs des coefficients égales à $1$ à partir des indices respectifs $r$ et $s$. On a ainsi justifié la finitude de chaque somme, même pour deux séries ayant une infinité de coefficients non nuls.

Si $i<r+s$, il n’y a aucun terme. Au rang $r+s$, il ne reste que le produit $a_rb_s$, non nul car $K$ est un corps. On en déduit

$$
\boxed{v(ab)=v(a)+v(b)}
$$

Si l’un des facteurs est nul, aucun terme ne contribue et la valuation du produit est infinie, conformément à la formule.

**3. Décalage.** Pour placer le premier coefficient non nul à l’indice zéro, on extrait la puissance correspondante de $z$.

$$
\begin{aligned}
u&=\sum_{j\geq 0}a_{r+j}z^j\\
a&=z^r u.
\end{aligned}
$$

Le terme constant de $u$ est $a_r\ne 0$. Ainsi **$u$ est de valuation nulle**, même si $r$ était négatif.

> [!PIEGE]
> Lorsque les deux valuations sont égales, les premiers coefficients peuvent s’annuler dans la somme. Avec $a=1+z$ et $b=-1$, les deux valuations valent zéro et la somme a pour valuation un. Cette distinction sera décisive en Q3.4.

### Q1.2

> [!INDICATION]
> Distinguer les propriétés qui se vérifient coefficient par coefficient de celles qui demandent de regrouper des sommes. Pour l’associativité, fixer le degré du produit de trois séries.

#### Solution

Pour l’addition, les lois de groupe abélien se lisent dans $K$ à chaque indice. La suite identiquement nulle sert de neutre et celle des $-a_i$ est l’opposée de $a$. La Q1.1 donne la stabilité pour les deux opérations.

Dans la formule du produit, échanger les deux indices et utiliser la commutativité dans $K$ donne $ab=ba$. La distributivité se vérifie en développant chaque somme finie. Pour l’associativité, notons $r,s,t$ des bornes inférieures des supports de $a,b,c$. Dans les deux parenthésages, le coefficient d’indice $i$ se ramène à

$$
\sum_{j+\ell+n=i}a_jb_\ell c_n
$$

En effet, un terme non nul impose notamment $j\leq i-s-t$, et de même pour les deux autres indices. Chaque variable est donc comprise entre deux bornes finies. Les deux regroupements donnent exactement le même coefficient.

Enfin, prenons la série qui vaut $1$ en degré zéro et $0$ ailleurs. Sa convolution avec $a$ ne conserve que $a_i$ au degré $i$. Elle est neutre pour le produit. **On obtient un anneau commutatif unitaire.**

> [!METHODE]
> Lorsqu’on multiplie des séries formelles, la justification d’un changement d’ordre tient au nombre de termes qui contribuent à un coefficient fixé. Aucune valeur numérique de $z$ n’intervient.

### Q1.3

> [!INDICATION]
> Commencer par une série de valuation nulle grâce à la factorisation de Q1.1. Chercher son inverse parmi les séries sans exposant négatif.

> [!INDICATION]
> Au degré $n$ dans le produit, isoler le terme qui contient le coefficient encore inconnu de l’inverse. Quel est son multiplicateur ?

#### Solution

Écrivons $a=z^r u$ avec $v(u)=0$. Pour construire un inverse de $u$, cherchons une série $w$ sans puissances négatives telle que $uw=1$.

Le coefficient constant impose $u_0w_0=1$. Pour chaque $n\geq 1$, le coefficient du produit doit être nul, ce qui s’écrit

$$
u_0w_n+\sum_{i=1}^{n}u_iw_{n-i}=0
$$

Le second terme ne fait intervenir que des coefficients de $w$ déjà connus. Le scalaire $u_0$ est inversible. On peut donc définir successivement

$$
\begin{aligned}
w_0&=u_0^{-1}\\
w_n&=-u_0^{-1}\sum_{i=1}^{n}u_iw_{n-i}.
\end{aligned}
$$

Les coefficients négatifs du produit sont tous nuls et les autres ont la valeur voulue. Ceci prouve l’existence de $w$. Il a pour valuation zéro puisque son terme constant est non nul. En réintroduisant le facteur extrait, on trouve

$$
\begin{aligned}
a^{-1}&=z^{-r}w\\
v(a^{-1})&=-v(a).
\end{aligned}
$$

**Toute série non nulle est inversible.** On note $K((z))$ le corps ainsi obtenu.

> [!METHODE]
> Dans ce corps, pour un dénominateur $g$ non nul, on pourra utiliser $v(f/g)=v(f)-v(g)$. Cette règle résulte immédiatement de Q1.1 et Q1.3.

### Q1.4

> [!INDICATION]
> Reprendre la récurrence de Q1.3 en mémorisant les coefficients déjà calculés. Vérifier les deux indices extrêmes de la somme intérieure.

#### Solution

Les tableaux sont indexés à partir de zéro. Pour $k>0$, le premier coefficient de l’entrée est non nul par hypothèse. On peut réutiliser son inverse à toutes les étapes.

```text
fonction inverse_tronque(a)
    k ← longueur(a)
    si k = 0 alors retourner []
    w ← tableau de taille k
    w[0] ← inverse(a[0])
    pour n de 1 à k − 1
        somme ← 0
        pour i de 1 à n
            somme ← somme + a[i] × w[n − i]
        w[n] ← −w[0] × somme
    retourner w
```

À l’entrée du tour $n$, les coefficients de $w$ jusqu’à l’indice $n-1$ sont corrects. Le premier produit de la boucle intérieure est $a_1w_{n-1}$ et le dernier $a_nw_0$. La Q1.3 prouve donc que la nouvelle case est correcte et établit l’invariant au rang suivant.

On renvoie **les $k$ premiers coefficients de l’inverse**. La boucle intérieure effectue au total $k(k-1)/2$ passages. Le coût est quadratique en $k$ et l’espace du résultat est linéaire.

> [!PIEGE]
> Commencer la somme intérieure à zéro ferait lire la case que l’on est en train de construire. Le terme $a_0w_n$ a déjà été isolé dans l’équation de Q1.3.

### Q1.5

> [!INDICATION]
> Pour justifier la division à chaque rang, suivre le terme constant de $B_j$. Examiner d’abord les deux séries au rang zéro.

> [!INDICATION]
> Développer le carré de la nouvelle approximation avant de majorer ou minorer une valuation. Repérer le terme croisé qui fait disparaître l’ancienne erreur.

#### Solution

Posons $U=z^{-2k}a$. Par hypothèse, $U$ ne contient que des puissances positives ou nulles et son coefficient constant est $1$. Au départ $B_0=1$, de sorte que $E_0=1-U$ est de valuation au moins $1$.

Supposons $B_j$ sans puissance négative et de terme constant $1$, avec $v(E_j)\geq 2^j$. Comme le corps est de caractéristique différente de $2$, la série $2B_j$ a pour valuation zéro et admet un inverse. La correction $E_j/(2B_j)$ a donc la même valuation que $E_j$. En la retranchant à $B_j$, on ne modifie pas le terme constant et on ne crée aucune puissance négative.

Il reste à calculer l’erreur. Par définition de $E_j$,

$$
\begin{aligned}
E_{j+1}&=\left(B_j-\frac{E_j}{2B_j}\right)^2-U\\
&=B_j^2-U-E_j+\frac{E_j^2}{4B_j^2}\\
&=\frac{E_j^2}{4B_j^2}.
\end{aligned}
$$

Le dénominateur a pour valuation zéro. La valuation de l’erreur est donc doublée et atteint au moins $2^{j+1}$. Si une erreur est nulle, toutes les suivantes le sont aussi. La récurrence prouve l’existence des deux suites et les estimations

$$
\begin{aligned}
\boxed{v(B_j)=0}\\
\boxed{v(E_j)\geq 2^j}
\end{aligned}
$$

> [!METHODE]
> On reconnaît l’itération de Newton pour annuler $Y^2-U$. Ici, gagner en précision signifie faire disparaître davantage de coefficients de l’erreur. L’identité exacte du carré suffit à le prouver.

### Q1.6

> [!INDICATION]
> Pour fixer les coefficients d’indices $0$ à $n-1$, déterminer à partir de quand une correction ne peut plus toucher aucun de ces indices.

> [!INDICATION]
> Construire la série limite coefficient par coefficient. Pour vérifier son carré, comparer ce carré à celui d’une approximation de rang suffisamment grand.

#### Solution

Choisissons un entier $J\geq 0$ tel que $2^J\geq n$. Pour chaque $j\geq J$, la correction calculée en Q1.5 donne

$$
v(B_{j+1}-B_j)\geq n
$$

Cela signifie exactement que les $n$ premiers coefficients restent inchangés. Par exemple, pour garder les coefficients de degrés $0$ à $7$, il suffit de partir de $B_3$.

Pour chaque indice $i\geq 0$, appelons $\beta_i$ la valeur que prend définitivement le coefficient correspondant. Formons

$$
B=\sum_{i\geq 0}\beta_i z^i
$$

Cette série a pour terme constant $1$. Pour vérifier qu’elle convient, écrivons

$$
B^2-U=(B-B_j)(B+B_j)+E_j
$$

Le premier facteur $B-B_j$ a une valuation au moins égale à $n$ dès que $j\geq J$. L’autre facteur ne contient aucune puissance négative. Quant à $E_j$, sa valuation est au moins $n$. La somme a donc une valuation au moins égale à $n$, quel que soit $n$. Seule la série nulle possède cette propriété.

Il vient $B^2=U$, puis $(z^kB)^2=a$. Ainsi la racine cherchée est

$$
\boxed{\sqrt a=z^kB}
$$

Le choix du premier coefficient égal à $1$ assure l’unicité. Deux racines d’un même élément d’un corps sont égales ou opposées par factorisation de la différence des carrés, et $1$ est distinct de $-1$ dans $K$.

> [!PIEGE]
> La notation $\sqrt a$ désigne ici une série caractérisée par son premier coefficient. Elle a un sens même lorsque $K$ ne possède aucun ordre. La racine carrée réelle positive n’interviendra qu’en partie 4.

## Partie 2 — Fractions continues

**Rappel de cours.** Pour représenter un quotient, il suffit de connaître son numérateur et son dénominateur à un facteur commun non nul près. Cette liberté permet de repousser les divisions à la fin du calcul. Le déterminant d’un produit de matrices est le produit des déterminants.

### Q2.1

> [!INDICATION]
> Partir de la fin de l’expression. Si le dernier morceau est représenté par un couple de composantes $N$ et $T$, écrire le couple obtenu en remontant d’un niveau.

> [!INDICATION]
> Traduire cette transformation du couple par une matrice à deux lignes. Comparer la multiplication à gauche d’une colonne et la multiplication à droite du produit déjà formé.

#### Solution

**Domaine de définition.** Le sujet impose $a_i\ne 0$ pour $i>0$. Cela rend possible l’inversion du dernier terme. Pour les autres inversions, il faut aussi que chaque expression intermédiaire à inverser soit non nulle. Dans $\mathbb Q$, les termes $1$ et $-1$ sont non nuls. Pourtant $[1,-1]=0$. Le convergent $[a_0,1,-1]$ est donc indéfini. On démontre l’égalité pour tous les convergents qui ont un sens.

**Représentation par des colonnes.** Le passage du quotient $N/T$ au quotient $t+T/N$ se traduit par

$$
\begin{pmatrix}tN+T\\N\end{pmatrix}=\begin{pmatrix}t&1\\1&0\end{pmatrix}\begin{pmatrix}N\\T\end{pmatrix}
$$

Notons $M(t)$ la matrice de cette transformation. La première colonne de $M(a_k)$ représente le quotient $a_k/1$. En multipliant successivement à gauche par les matrices des termes précédents, on remonte les étages de la fraction. Le rapport des deux composantes de la première colonne du produit $M(a_0)\cdots M(a_k)$ est donc $C_k$.

**Calcul du produit dans l’autre ordre de regroupement.** Posons $p_{-1}=1$ et $q_{-1}=0$. Au rang zéro, le produit est $M(a_0)$, d’où $p_0=a_0$ et $q_0=1$. Supposons que les colonnes du produit au rang $k-1$ correspondent aux indices $k-1$ et $k-2$. L’ajout du dernier facteur donne

$$
\begin{pmatrix}p_{k-1}&p_{k-2}\\q_{k-1}&q_{k-2}\end{pmatrix}
M(a_k)=\begin{pmatrix}a_kp_{k-1}+p_{k-2}&p_{k-1}\\a_kq_{k-1}+q_{k-2}&q_{k-1}\end{pmatrix}.
$$

On reconnaît les récurrences du sujet. En particulier, le premier pas donne $p_1=a_0a_1+1$ et $q_1=a_1$. On a donc, pour tout $k\geq 0$,

$$
M(a_0)\cdots M(a_k)=\begin{pmatrix}p_k&p_{k-1}\\q_k&q_{k-1}\end{pmatrix}
$$

La lecture de la première colonne fournit la valeur demandée.

$$
\boxed{C_k=\frac{p_k}{q_k}}
$$

> [!METHODE]
> La remontée à partir de $a_k$ convient au calcul d’un seul convergent. La récurrence qui part de $a_0$ conserve les deux dernières colonnes et permet de produire tous les convergents à la suite. On utilisera cette deuxième possibilité en Q4.4.

### Q2.2

> [!INDICATION]
> Les $k+1$ données sont disponibles dès le départ. Choisir le sens de lecture qui ne demande de mettre à jour qu’un seul couple à la fois.

> [!INDICATION]
> Dans le décompte, traiter à part la conversion du dernier couple en un élément du corps.

#### Solution

Le couple initial représente le suffixe réduit à $a_k$. Avant le tour d’indice $i$, le rapport $N/T$ représente $[a_{i+1},\ldots,a_k]$. En supposant $N$ non nul, le nouveau rapport doit être

$$
a_i+\frac{T}{N}=\frac{a_iN+T}{N}
$$

Il suffit donc de conserver le numérateur et le dénominateur de droite, sans les diviser. Le remplacement du couple se fait simultanément, de sorte que l’ancien $N$ reste disponible pour la seconde composante.

```text
fonction convergent(a, k)
    (N, T) ← (a[k], 1)
    pour i de k − 1 à 0 par pas de −1
        si N = 0 alors signaler « convergent non défini »
        (N, T) ← (a[i] × N + T, N)
    retourner N × inverse(T)
```

L’identité précédente prouve l’invariant à chaque étape et donc le résultat au sortir de la boucle. Le dénominateur final est non nul puisque chaque nouveau dénominateur a été testé comme numérateur au tour correspondant.

Chacun des $k$ tours demande une multiplication et une addition. Le retour ajoute une inversion et une multiplication. Au total, on effectue **$k$ additions, $k+1$ multiplications et une seule inversion** dans $L$. Ce décompte vaut aussi pour $k=0$ avec le programme écrit, qui inverse alors $1$.

> [!PIEGE]
> Seul un quotient que l’on va inverser doit être non nul. Une valeur finale nulle est parfaitement admissible. Le test est donc placé avant la mise à jour du couple.

### Q2.3

> [!INDICATION]
> Réduire la différence au même dénominateur. Reconnaître au numérateur une expression attachée au produit de matrices de Q2.1.

#### Solution

Pour $k\geq 1$, lorsque les convergents existent, on a

$$
C_k-C_{k-1}=\frac{p_kq_{k-1}-p_{k-1}q_k}{q_kq_{k-1}}
$$

Notons $\Delta_k$ le numérateur. C’est le déterminant de la matrice de Q2.1. Le produit contient $k+1$ facteurs, chacun de déterminant $-1$. Ainsi, y compris au rang zéro avec les conventions de Q2.1,

$$
\Delta_k=(-1)^{k+1}
$$

Les exposants $k+1$ et $k-1$ ont même parité. Il vient

$$
\boxed{C_k-C_{k-1}=\frac{(-1)^{k-1}}{q_kq_{k-1}}}
$$

Au rang $1$, la différence doit valoir $1/a_1$, ce qui confirme le signe.

> [!METHODE]
> L’identité sur le déterminant reste valable avant toute division. Pour des $a_i$ polynomiaux, elle montrera que tout diviseur commun à $p_k$ et $q_k$ divise une constante non nulle.

### Q2.4

> [!INDICATION]
> Utiliser le fait qu’un entier strictement positif vaut au moins un. Chercher une minoration simple des dénominateurs, sans résoudre leur récurrence.

> [!INDICATION]
> Comparer la valeur absolue de la différence de deux convergents à un terme que l’on sait sommer par télescopage.

#### Solution

La positivité stricte se conserve quand on inverse puis qu’on ajoute un entier strictement positif. Tous les convergents sont donc définis. Les dénominateurs sont des entiers strictement positifs par récurrence à partir de $q_0=1$ et $q_1=a_1$.

Dès $k=2$, on a $a_k\geq 1$ et $q_{k-2}\geq 1$. Ainsi $q_k\geq q_{k-1}+1$. En partant de $q_1\geq 1$, on en déduit $q_k\geq k$ pour tout $k\geq 1$. La Q2.3 entraîne, pour $k\geq 2$,

$$
\begin{aligned}
|C_k-C_{k-1}|&=\frac{1}{q_kq_{k-1}}\\
&\leq\frac{1}{k(k-1)}\\
&=\frac{1}{k-1}-\frac{1}{k}.
\end{aligned}
$$

La somme de ces majorants de $2$ à $n$ vaut $1-1/n$. La série des différences converge donc absolument dans $\mathbb R$. Ses sommes partielles, à partir du rang $1$, valent $C_n-C_0$. **Les convergents ont une limite réelle.**

> [!PIEGE]
> Que les écarts successifs tendent vers zéro ne suffit pas à prouver la convergence. Les sommes partielles de la série harmonique en fournissent un contre-exemple. Ici, on contrôle la somme des valeurs absolues des écarts.

## Partie 3 — Fractions continues de polynômes

On écrit $\widehat U=\varphi(U)$ pour une fraction rationnelle $U$ et on pose $\deg 0=-\infty$. Le corps de base reste de caractéristique différente de $2$.

**Rappel de cours.** Si $U$ et $V$ sont des polynômes non nuls, le terme dominant du produit provient du produit des termes dominants. Dans une somme, le terme de plus haut degré subsiste si les degrés sont différents. Ces deux propriétés correspondent à celles de la valuation en Q1.1, avec un changement de sens dû au remplacement de $x$ par $1/z$.

### Q3.1

> [!INDICATION]
> Suivre le monôme de plus haut degré de $U$ quand on remplace $x$ par $1/z$. Se servir ensuite de la règle d’inversion de Q1.3.

> [!INDICATION]
> Pour tester la multiplicativité de $\psi$, prendre deux monômes qui se compensent dans le produit et dont un seul est conservé par $\psi$.

#### Solution

**Propriétés élémentaires de $\varphi$ et $\psi$.**

**1. Image d’un inverse.** Soit $U$ de degré $d$. Son terme dominant $u_dx^d$ devient $u_dz^{-d}$. C’est le terme de plus petit exposant de $\widehat U$. Par Q1.3,

$$
\boxed{v(\widehat{1/U})=d}
$$

Plus généralement, pour deux polynômes non nuls,

$$
v(\widehat{U/V})=\deg V-\deg U
$$

**2. Somme et produit.** L’application $\psi$ conserve les coefficients d’indice négatif ou nul. Pour $i\geq 0$, elle affecte à $x^i$ le coefficient de $z^{-i}$. Le choix des coefficients et le changement de variable commutent avec l’addition et la multiplication par un scalaire. Ainsi $\psi$ est $K$-linéaire et en particulier

$$
\psi(a+b)=\psi(a)+\psi(b)
$$

Pour le produit, prenons $a=z$ et $b=z^{-1}$. Alors

$$
\begin{aligned}
\psi(a)\psi(b)&=0\\
\psi(ab)&=1.
\end{aligned}
$$

**L’application n’est pas multiplicative.**

**3. Séries inchangées.** L’application $\varphi$ remet les termes retenus à leur place initiale. On a donc $f=\varphi(\psi(f))$ exactement lorsque tous les coefficients d’indice strictement positif sont nuls. Il ne reste qu’un nombre fini de termes puisque le support de $f$ est minoré. Les séries cherchées sont **les éléments de $K[z^{-1}]$**, y compris zéro.

> [!METHODE]
> Pour tout $F$, écrire $F=\widehat{\psi(F)}+H$ avec $v(H)>0$. Cette décomposition est unique, puisqu’un polynôme non nul évalué en $1/z$ a une valuation négative ou nulle. Elle servira à reconnaître un quotient euclidien en Q3.6.

### Q3.2

> [!INDICATION]
> Dans la récurrence des $q_k$, comparer les degrés des deux termes additionnés. Déterminer lequel fournit le terme de plus haut degré.

> [!INDICATION]
> Appliquer $\varphi$ à l’identité de Q2.3. Pour un exposant fixé, regarder à partir de quel rang les différences successives ne peuvent plus modifier son coefficient.

#### Solution

**Existence des convergents.** Pour une fraction rationnelle non nulle, appelons degré la différence des degrés du numérateur et du dénominateur. Tout suffixe $[a_i,\ldots,a_k]$ avec $1\leq i\leq k$ est défini et de degré strictement positif. En effet, on part du polynôme $a_k$ de degré au moins un. En remontant d’une place, on ajoute à un polynôme de degré positif l’inverse du suffixe déjà évalué, qui a un degré strictement négatif. Le terme dominant du polynôme subsiste. On peut donc effectuer toutes les inversions, y compris celle qui précède l’addition de $a_0$.

**Contrôle des degrés.** Posons $d_k=\deg q_k$. Au départ $d_0=0$ puis $d_1=\deg a_1$, qui est strictement positif. Si les degrés ont crû strictement jusqu’à l’indice $k-1$, le produit $a_kq_{k-1}$ est de degré strictement supérieur à celui de $q_{k-2}$. Il n’y a donc aucune compensation dans la récurrence. Par induction, pour $k\geq 1$,

$$
\begin{aligned}
d_k&=d_{k-1}+\deg a_k\\
&=\sum_{i=1}^k\deg a_i.
\end{aligned}
$$

En particulier $d_k\geq k$.

**Construction de la limite.** Notons $H_k=\widehat C_k-\widehat C_{k-1}$ pour $k\geq 1$. Par Q2.3 et Q3.1,

$$
v(H_k)=d_k+d_{k-1}
$$

Ces valuations croissent strictement vers l’infini. Tous les $H_k$ ont donc une valuation positive. La partie de $\widehat C_k$ en puissances négatives ou nulles reste celle de $\widehat C_0$, ce qui donne une même borne inférieure pour tous les exposants qui apparaissent.

Fixons maintenant un indice $n$. À partir du moment où $v(H_k)>n$, les coefficients d’indices au plus $n$ ne changent plus. On peut ainsi définir une série de Laurent $F$ en gardant pour chaque coefficient sa valeur définitive. Plus précisément, dans la différence entre $F$ et $\widehat C_k$, le premier terme de $H_{k+1}$ subsiste puisque tous les accroissements suivants commencent plus loin. Ainsi

$$
\boxed{v(F-\widehat C_k)=d_k+d_{k+1}}
$$

Cette quantité tend vers l’infini, ce qui prouve **la convergence au sens de la partie 1**.

> [!PIEGE]
> La stabilisation séparée de chaque coefficient ne donnerait pas à elle seule une série de Laurent. Il faut aussi une borne inférieure pour les exposants. Ici, elle vient de la partie commune à tous les convergents en puissances négatives ou nulles.

### Q3.3

> [!INDICATION]
> Se demander ce que deviendrait l’irrationalité de $\alpha_k$ si, après soustraction de sa partie polynomiale, on obtenait zéro ou l’inverse d’une fraction rationnelle.

> [!INDICATION]
> Reprendre la matrice de Q2.1 en l’appliquant à une colonne qui représente le quotient complet suivant. Soustraire ensuite le convergent ordinaire.

> [!INDICATION]
> Dans le dénominateur obtenu, calculer séparément les valuations des deux termes. Vérifier qu’elles sont différentes avant de prendre la plus petite.

#### Solution

**L’algorithme ne s’arrête pas.** On dit ici qu’une série est irrationnelle si elle n’appartient pas au sous-corps $\varphi(K(x))$. Par hypothèse, $\alpha_0=F$ est irrationnelle. Supposons que ce soit aussi le cas de $\alpha_k$. On lui retranche la série rationnelle $\widehat a_k$ où $a_k=\psi(\alpha_k)$. La différence est irrationnelle, donc non nulle, et elle a une valuation strictement positive par le choix de $a_k$.

Son inverse $\alpha_{k+1}$ est défini. Il est irrationnel, puisque le sous-corps est stable par inversion, et sa valuation est strictement négative. Pour $i\geq 1$, la partie polynomiale de $\alpha_i$ conserve donc son premier terme. On a

$$
\deg a_i=-v(\alpha_i)
$$

En particulier tous ces degrés sont au moins égaux à $1$. La Q3.2 assure déjà une convergence. Il reste à identifier la limite.

**Réintroduction du quotient complet.** Par définition de l’algorithme,

$$
\alpha_i=\widehat a_i+\frac{1}{\alpha_{i+1}}
$$

Le passage de $\alpha_{i+1}$ à $\alpha_i$ est exactement la transformation de Q2.1. Après application de $\varphi$ aux coefficients de la matrice, on la fait agir sur la colonne de composantes $\alpha_{k+1}$ et $1$. Le rapport obtenu après les $k+1$ transformations est $\alpha_0$. Il vient

$$
\boxed{F=\frac{\alpha_{k+1}\widehat p_k+\widehat p_{k-1}}{\alpha_{k+1}\widehat q_k+\widehat q_{k-1}}}
$$

La convention du rang $-1$ donne encore cette identité pour $k=0$. Elle se réduit alors à $F=\widehat a_0+1/\alpha_1$.

**Précision du convergent.** Notons $T_k$ le dénominateur dans l’expression précédente. Pour son premier terme, la Q3.2 donne

$$
\begin{aligned}
v(\alpha_{k+1}\widehat q_k)&=-\deg a_{k+1}-d_k\\
&=-d_{k+1}.
\end{aligned}
$$

L’autre terme a pour valuation $-d_{k-1}$ pour $k\geq 1$, et il est nul pour $k=0$. Dans les deux cas, c’est le premier terme qui a la plus petite valuation. On a donc $v(T_k)=-d_{k+1}$.

Pour comparer $F$ à $\widehat C_k$, les deux termes en $\alpha_{k+1}$ s’annulent au numérateur de la différence. Il reste le déterminant de Q2.3.

$$
\begin{aligned}
\widehat C_k-F&=\frac{\widehat p_k\widehat q_{k-1}-\widehat p_{k-1}\widehat q_k}{\widehat q_k T_k}\\
&=\frac{\Delta_k}{\widehat q_k T_k}.
\end{aligned}
$$

Le numérateur est de valuation zéro. Il en résulte

$$
\boxed{v(\widehat C_k-F)=d_k+d_{k+1}}
$$

Le membre de droite tend vers l’infini. La limite des images des convergents est donc **la série $F$ de départ**.

### Q3.4

> [!INDICATION]
> Pour le premier point, passer de l’erreur sur le quotient à l’erreur sur le numérateur. Pour le deuxième, examiner le déterminant du système plutôt que de faire des divisions dans $K(x)$.

> [!INDICATION]
> Si le terme en $q_k$ est présent dans l’écriture de $q$, son degré dépasse celui du résultat final. En déduire une contrainte sur les degrés des multiplicateurs.

> [!INDICATION]
> Comparer les valuations des deux contributions à l’erreur en utilisant cette contrainte. Identifier précisément les étapes du calcul qui restent valables lorsque $q$ est proportionnel à $q_{k-1}$.

#### Solution

**1. Erreur après multiplication par le dénominateur.** Posons $R_j=\widehat p_j-F\widehat q_j$. En multipliant l’expression de $\widehat C_j-F$ de Q3.3 par $\widehat q_j$, il vient

$$
R_j=\frac{\Delta_j}{T_j}
$$

Ainsi

$$
\boxed{v(R_j)=d_{j+1}}
$$

Cette valuation dépasse strictement $d_j$. Le calcul vaut aussi pour $j=0$, ce qui permettra d’utiliser $R_{k-1}$ dès $k=1$.

**2. Décomposition d’un couple.** Le système de l’énoncé s’écrit

$$
\begin{pmatrix}q\\p\end{pmatrix}=\begin{pmatrix}q_{k-1}&q_k\\p_{k-1}&p_k\end{pmatrix}\begin{pmatrix}a\\b\end{pmatrix}
$$

Le déterminant est $\Delta_k$, donc vaut $1$ ou $-1$. L’inversion de la matrice ne demande qu’une division par ce scalaire. On trouve

$$
\begin{aligned}
a&=\frac{p_kq-q_kp}{\Delta_k}\\
b&=\frac{q_{k-1}p-p_{k-1}q}{\Delta_k}.
\end{aligned}
$$

Les deux coefficients sont bien des **polynômes**.

**3. Étude des compensations.** On suppose maintenant $p,q$ premiers entre eux et $d_{k-1}\leq\deg q<d_k$. On suppose aussi que $q$ n’est pas proportionnel à $q_{k-1}$.

- Si $a=0$, alors $q=bq_k$. Le polynôme $q$ étant non nul, son degré serait au moins $d_k$.
- Si $b=0$, alors $q=aq_{k-1}$ et $p=ap_{k-1}$. Leur coprimalité impose que $a$ soit une constante non nulle. Cela contredit la non-proportionnalité.

Ainsi **$a$ et $b$ sont non nuls**. Dans $q=aq_{k-1}+bq_k$, le second terme a un degré au moins égal à $d_k$. Pour que la somme ait un degré strictement inférieur à $d_k$, les termes de plus haut degré doivent se détruire. D’où

$$
\deg a+d_{k-1}=\deg b+d_k
$$

Regardons maintenant la même combinaison dans l’erreur.

$$
\widehat p-F\widehat q=\widehat aR_{k-1}+\widehat bR_k
$$

Les valuations des termes de droite se calculent séparément au moyen du point 1.

$$
\begin{aligned}
v(\widehat aR_{k-1})&=d_k-\deg a\\
&=d_{k-1}-\deg b\\
v(\widehat bR_k)&=d_{k+1}-\deg b.
\end{aligned}
$$

Comme $d_{k-1}<d_{k+1}$, aucune compensation n’est possible dans l’erreur. C’est la première valuation qui l’emporte et

$$
\boxed{v(\widehat p-F\widehat q)=d_k-\deg a}
$$

**4. Lemme de meilleure approximation.** Soit $q$ non nul. Comme les degrés des dénominateurs partent de zéro et croissent strictement vers l’infini, il existe un unique $k\geq 1$ tel que $d_{k-1}\leq\deg q<d_k$.

Décomposons le couple comme au point 2. Le seul contrôle du degré de $q$ exclut déjà $a=0$. Si $b\ne 0$, le calcul du point 3 s’applique dès l’étape de compensation des termes dominants. À partir de cette étape, on n’a plus utilisé la non-proportionnalité. On obtient

$$
\begin{aligned}
v(\widehat p-F\widehat q)&=d_{k-1}-\deg b\\
&\leq d_{k-1}\\
&\leq\deg q.
\end{aligned}
$$

Si la valuation dépasse strictement $\deg q$, il faut donc que $b=0$. Le couple $(p,q)$ est alors un multiple de $(p_{k-1},q_{k-1})$. C’est le résultat annoncé.

$$
\boxed{\frac pq=C_{k-1}}
$$

> [!PIEGE]
> Savoir que les dénominateurs sont proportionnels ne suffit pas à identifier deux fractions. L’argument final doit aussi porter sur les numérateurs. Ici, l’annulation de $b$ règle simultanément les deux composantes.

### Q3.5

> [!INDICATION]
> Si $D$ est unitaire de degré $2m$, quel est le premier terme de sa racine formelle ? Repérer le dernier exposant qu’il faut connaître pour appliquer $\psi$.

> [!INDICATION]
> Chercher un polynôme unitaire $A$ et construire ses coefficients par degrés décroissants. Quel est le plus haut degré auquel l’ajout de $cx^j$ à $A$ peut modifier son carré ?

#### Solution

**Combien de coefficients faut-il ?** Notons $S=\sqrt{\widehat D}$ avec $\deg D=2m$. La Q1.6 donne son premier terme $z^{-m}$. On veut conserver les coefficients jusqu’à celui de $z^0$, soit $m+1$ coefficients, dont le premier est déjà connu.

Soit $A$ un polynôme unitaire de degré $m$. On a

$$
(S-\widehat A)(S+\widehat A)=\widehat D-\widehat A^2
$$

Le second facteur de gauche a pour premier terme $2z^{-m}$. Il a donc une valuation égale à $-m$. On en déduit

$$
v(S-\widehat A)=m-\deg(D-A^2)
$$

Pour que $A$ soit la partie polynomiale de $S$, il faut et il suffit que cette valuation soit strictement positive. Il s’agit donc de construire $A$ de telle sorte que **le reste $D-A^2$ soit de degré strictement inférieur à $m$**.

**Construction.** On part de $A=x^m$, dont le carré a déjà le bon coefficient dominant. Fixons un indice $j<m$ et supposons les coefficients de degrés supérieurs à $m+j$ déjà corrects dans le carré. On calcule

$$
(A+cx^j)^2-A^2=2cx^jA+c^2x^{2j}
$$

Comme $2j<m+j$, le coefficient de degré $m+j$ de l’accroissement est $2c$, et aucun degré supérieur n’est modifié. On choisit donc $c$ en divisant par deux le coefficient correspondant du reste.

```text
fonction partie_racine(D)
    m ← degré(D) div 2
    A ← x^m
    pour j de m − 1 à 0 par pas de −1
        c ← coefficient(D − A × A, m + j) / 2
        A ← A + c × x^j
    retourner A
```

Après le tour $j=0$, tous les coefficients de degrés au moins $m$ du reste sont nuls. Le résultat est bien $\boxed{A=\psi(S)}$. Pendant le calcul, $A$ est de degré $m$ et seuls son carré et le polynôme donné atteignent le degré maximal **$2m$**.

> [!METHODE]
> La suggestion de l’énoncé consiste à approcher la racine par corrections successives. Ici, on corrige un seul coefficient à la fois. La bibliothèque n’a ainsi besoin que de polynômes, et chaque correction peut être vérifiée sur le reste.

**Exemple de la page 6.** Dans $\mathbb R[x]$, prenons

$$
D=x^4+4x^3-6x^2+4x+1
$$

On part de $x^2$. La correction de degré un vaut $2x$ puisque le coefficient de $x^3$ à rétablir vaut $4$. Le carré de $x^2+2x$ a pour coefficient $4$ en degré deux, alors que l’on vise $-6$. La correction constante vaut donc $-5$. On vérifie

$$
\begin{aligned}
A&=x^2+2x-5\\
D-A^2&=24(x-1).
\end{aligned}
$$

Le reste est de degré un, strictement inférieur à deux.

### Q3.6

> [!INDICATION]
> Pour la première question, chercher une propriété de divisibilité du couple $(P_k,Q_k)$ qui soit vraie au départ et permette de construire le couple suivant.

> [!INDICATION]
> Pour la deuxième, effectuer la division euclidienne dans la partie polynomiale de $F$. Étudier ce que deviennent le reste et les puissances strictement positives de $z$ après division par $\widehat Q$.

> [!INDICATION]
> Pour la récurrence sur les quotients complets, soustraire le quotient partiel avant d’inverser. Faire apparaître une différence de carrés dans le dénominateur.

#### Solution

Gardons $S$ et $A$ de Q3.5. Vérifions d’abord que la Q3.3 s’applique à $S$. Supposons que $S$ soit l’image d’une fraction réduite $U/V$. L’injectivité de $\varphi$ donnerait $U^2=DV^2$. Tout facteur irréductible de $V$ diviserait alors $U$. Le dénominateur serait donc constant, et $D$ serait un carré de polynôme. C’est exclu par l’énoncé.

**1. Divisibilité et non-annulation.** On conserve à chaque rang la propriété

$$
Q_k\mid D-P_k^2
$$

Elle est vraie au rang zéro puisque $Q_0=1$. Supposons-la vraie pour deux polynômes $P_k,Q_k$, avec $Q_k$ non nul. La division euclidienne de $P_k+A$ par $Q_k$ fournit le polynôme $a'_k$. Celui-ci donne $P_{k+1}=a'_kQ_k-P_k$. En particulier

$$
P_{k+1}\equiv -P_k\pmod{Q_k}
$$

Les carrés ont donc même reste modulo $Q_k$. La divisibilité se transmet à $D-P_{k+1}^2$, et l’on peut poser

$$
Q_{k+1}=\frac{D-P_{k+1}^2}{Q_k}
$$

Le numérateur n’est pas nul, car $D$ n’est pas un carré. On a bien construit un polynôme non nul qui divise $D-P_{k+1}^2$. **Les suites sont définies à tout rang.**

**2. Partie polynomiale d’un quotient.** Pour une série formelle $F$ et un polynôme non nul $Q$, effectuons les deux décompositions

$$
\begin{aligned}
F&=\widehat{\psi(F)}+H\\
\psi(F)&=UQ+V.
\end{aligned}
$$

La première est telle que $v(H)>0$. La deuxième est la division euclidienne, donc $\deg V<\deg Q$. En divisant la première égalité par $\widehat Q$ après substitution, il vient

$$
\frac F{\widehat Q}=\widehat U+\frac{\widehat V}{\widehat Q}+\frac H{\widehat Q}
$$

Si $V$ est non nul, la valuation du premier quotient résiduel est $\deg Q-\deg V$, strictement positive. Si $V$ est nul, elle est infinie. La valuation du dernier quotient est $v(H)+\deg Q$, elle aussi strictement positive. L’opérateur $\psi$ ne garde donc que $U$.

Appliquons le résultat à $\widehat P_k+S$, de partie polynomiale $P_k+A$, et au diviseur $Q_k$. Le quotient calculé par division euclidienne est bien

$$
\boxed{a'_k=\psi\left(\frac{\widehat P_k+S}{\widehat Q_k}\right)}
$$

**3. Identification des quotients complets.** Au rang zéro, $P_0=0$ et $Q_0=1$ donnent la série initiale $S$. Supposons que

$$
\alpha_k=\frac{\widehat P_k+S}{\widehat Q_k}
$$

Le point 2 donne aussitôt $a_k=\psi(\alpha_k)$ égal à $a'_k$. Pour le quotient suivant, on calcule d’abord le reste.

$$
\alpha_k-\widehat a_k=\frac{S-\widehat P_{k+1}}{\widehat Q_k}
$$

On inverse, puis on multiplie numérateur et dénominateur par $S+\widehat P_{k+1}$.

$$
\begin{aligned}
\alpha_{k+1}&=\frac{\widehat Q_k}{S-\widehat P_{k+1}}\\
&=\frac{\widehat Q_k(S+\widehat P_{k+1})}{\widehat D-\widehat P_{k+1}^{\,2}}\\
&=\frac{S+\widehat P_{k+1}}{\widehat Q_{k+1}}.
\end{aligned}
$$

La récurrence est établie. **À tout rang, $a'_k$ est le quotient partiel $a_k$ recherché.**

> [!PIEGE]
> Deux divisions différentes interviennent. Celle de $P_k+A$ par $Q_k$ peut laisser un reste. Celle qui fournit $Q_{k+1}$ est exacte par le point 1. Avec le polynôme de Q3.5, on peut contrôler le premier pas en retrouvant $P_1=A$ puis $Q_1=24(x-1)$.

## Partie 4 — Application aux intégrales pseudo-hyperelliptiques

On travaille sur $\mathbb R$. Le polynôme $D$ est unitaire de degré $2m$ avec $m\geq 2$, non carré, et strictement positif sur l’intervalle considéré. On garde deux notations distinctes.

- $s(x)=\sqrt{D(x)}$ est la fonction réelle positive sur l’intervalle. On peut la dériver.
- $S$ est la série de Laurent de premier terme $z^{-m}$ construite en partie 1. On peut calculer sa valuation.

Dans les calculs formels, on écrit désormais $U$ au lieu de $\widehat U$ pour un polynôme. **Rappel de cours.** Une identité entre polynômes sur un intervalle d’intérieur non vide est une identité polynomiale, puisqu’un polynôme non nul n’a qu’un nombre fini de racines. C’est ce qui permettra de transporter les égalités obtenues avec $s$ vers les calculs avec $S$.

### Q4.1

> [!INDICATION]
> Dériver l’égalité en fonction de la borne supérieure, puis éliminer les dénominateurs. Regrouper les termes suivant qu’ils contiennent ou non $s$.

> [!INDICATION]
> Si un polynôme multiplié par $s$ est égal à un autre polynôme sur tout un intervalle, examiner le cas où le premier polynôme est non nul. Comparer ensuite les équations obtenues à la dérivée de l’expression proposée.

#### Solution

Le théorème fondamental de l’analyse donne $h(x)/s(x)$ pour dérivée de l’intégrale. L’argument du logarithme est strictement positif par hypothèse. En dérivant, on obtient

$$
\frac hs=\frac{a'+b's+bs'}{a+bs}
$$

La dérivée de $s^2=D$ donne $2ss'=D'$. Multiplions l’égalité précédente par $s(a+bs)$ et regroupons les termes.

$$
(a'-hb)s+Db'+\frac{D'}2b-ha=0
$$

Si le coefficient de $s$ n’était pas le polynôme nul, on pourrait choisir un sous-intervalle où il ne s’annule pas et y exprimer $s$ comme une fraction rationnelle. En élevant au carré et en chassant les dénominateurs, on obtiendrait sur ce sous-intervalle une identité entre polynômes. Elle serait donc vraie dans $\mathbb R[x]$ et rendrait $D$ carré dans $\mathbb R(x)$, ce que la preuve de Q3.6 exclut.

Les deux coefficients de la relation sont donc identiquement nuls. Retenons les deux équations qui serviront aussi au test final.

$$
\begin{aligned}
\boxed{a'=hb}\\
\boxed{2Db'+D'b=2ha}
\end{aligned}
$$

On en déduit

$$
\begin{aligned}
(a^2-Db^2)'&=2aa'-b(2Db'+D'b)\\
&=2ahb-2bha\\
&=0.
\end{aligned}
$$

Le polynôme $a^2-Db^2$ est donc constant. Si $b$ était nul, la seconde équation donnerait $ha=0$. Comme $h$ est non nul, on aurait $a=0$. Le logarithme serait alors indéfini. Comme $b$ est non nul, une constante égale à zéro donnerait encore $D=(a/b)^2$, impossible. Il existe donc un réel non nul $\mu$ tel que

$$
\boxed{a^2-Db^2=\mu}
$$

> [!METHODE]
> On appelle conjuguée de l’expression $a+bs$ l’expression $a-bs$. Leur produit élimine la racine carrée. Ici, le produit est même constant, ce qui va imposer la précision d’une approximation formelle.

### Q4.2

> [!INDICATION]
> Reprendre les hypothèses du lemme de Q3.4 une par une. Que peut diviser un facteur commun à $a$ et $b$ ?

> [!INDICATION]
> Factoriser le polynôme constant de Q4.1 en utilisant $S$. Choisir le signe de $a$ de manière à connaître sans ambiguïté le premier terme de l’un des facteurs.

#### Solution

Tout diviseur commun à $a$ et $b$ divise $\mu$. Les deux polynômes sont donc premiers entre eux, et l’on sait déjà que $b$ est non nul.

Posons $r=\deg b$. Le terme dominant de $Db^2$ est de degré $2m+2r$, strictement positif. Comme $a^2-Db^2$ est constant, le terme dominant de $a^2$ est le même. On en déduit $\deg a=m+r$. Comme $D$ est unitaire, les coefficients dominants de $a$ et $b$ ont même carré. On peut donc choisir un signe $\varepsilon\in\{-1,1\}$ de sorte que $\varepsilon a$ et $b$ aient le même coefficient dominant. Notons ce coefficient $\beta$.

Dans le corps des séries de Laurent, le premier terme de $\varepsilon a+bS$ est alors $2\beta z^{-(m+r)}$. La somme est le facteur dont on connaît exactement la valuation. L’identité polynomiale de Q4.1 donne

$$
(\varepsilon a-bS)(\varepsilon a+bS)=\mu
$$

Comme $\mu$ a pour valuation zéro, la règle du produit de Q1.1 donne

$$
\begin{aligned}
v(\varepsilon a-bS)&=-v(\varepsilon a+bS)\\
&=m+r\\
&>\deg b.
\end{aligned}
$$

Le lemme de Q3.4 s’applique au numérateur $\varepsilon a$ et au dénominateur $b$. Pour un certain indice $j\geq 0$,

$$
\boxed{\frac ab=\varepsilon\frac{p_j}{q_j}}
$$

> [!PIEGE]
> L’identité avec la constante ne précise pas lequel des deux facteurs commence par une puissance positive de $z$. C’est le choix de $\varepsilon$ qui place la compensation dans la différence examinée par le lemme.

### Q4.3

> [!INDICATION]
> Écrire la formule de Q3.3 au rang $k-1$, puis remplacer le quotient complet par l’expression de Q3.6. Après multiplication en croix, utiliser l’irrationalité de $S$.

> [!INDICATION]
> Chercher une combinaison des deux relations obtenues qui élimine $P_k$. Reconnaître le déterminant de deux convergents consécutifs et vérifier le signe pour $k=1$.

> [!INDICATION]
> Lorsqu’un $Q_k$ est constant, revenir au reste qui définit $\alpha_{k+1}$. Examiner ensuite l’effet d’une multiplication par un scalaire sur l’extraction de la partie polynomiale puis sur l’inversion.

#### Solution

**Identité valable pour tout $k\geq 1$.** Notons $(p,q)$ le couple $(p_{k-1},q_{k-1})$. Notons $(u,w)$ le couple précédent, d’indice $k-2$. Les Q3.3 et Q3.6 donnent respectivement

$$
\begin{aligned}
S&=\frac{\alpha_kp+u}{\alpha_kq+w}\\
\alpha_k&=\frac{P_k+S}{Q_k}.
\end{aligned}
$$

Substituons la seconde expression dans la première. Après multiplication par les dénominateurs et utilisation de $S^2=D$, on trouve

$$
Dq+S(P_kq+Q_kw)=P_kp+Q_ku+Sp
$$

La série $S$ est irrationnelle sur $\mathbb R(x)$. On peut donc identifier séparément les coefficients de $1$ et de $S$. Ainsi

$$
\begin{aligned}
p&=P_kq+Q_kw\\
Dq&=P_kp+Q_ku.
\end{aligned}
$$

Multiplions la première égalité par $p$, la seconde par $q$, puis soustrayons. Les termes en $P_kpq$ disparaissent.

$$
\begin{aligned}
p^2-Dq^2&=Q_k(pw-uq)\\
&=Q_k\Delta_{k-1}.
\end{aligned}
$$

Par Q2.3, $\Delta_{k-1}=(-1)^k$. En revenant aux indices de l’énoncé,

$$
\boxed{p_{k-1}^2-Dq_{k-1}^2=(-1)^kQ_k}
$$

Pour $k=1$, la formule donne $A^2-D=-Q_1$, ce que l’on retrouve dans l’initialisation de Q3.6.

**Existence d’un $Q_k$ constant sous l’hypothèse de Q4.1.** Prenons $k=j+1$ avec $j$ donné par Q4.2. La fraction $\varepsilon a/b$ est réduite, tout comme $p_j/q_j$ par Q2.3. Deux écritures réduites de la même fraction rationnelle sont proportionnelles par un scalaire non nul. En effet, le produit en croix et le lemme de Gauss montrent que chacun des dénominateurs divise l’autre, puis le même facteur relie les numérateurs.

Pour un réel $\lambda\ne 0$, on a donc $(\varepsilon a,b)=\lambda(p_j,q_j)$. En substituant dans l’identité de Q4.1, il vient

$$
\mu=\lambda^2(-1)^kQ_k
$$

Le polynôme $Q_k$ est ainsi une **constante non nulle** que l’on note $c$.

**Quasi-périodicité.** Le quotient euclidien de $P_k+A$ par le scalaire $c$ est exact. En retranchant la partie polynomiale au quotient complet, on obtient

$$
\begin{aligned}
\alpha_k-a_k&=\frac{S-A}{c}\\
\alpha_{k+1}&=\frac{c}{S-A}\\
&=c\alpha_1.
\end{aligned}
$$

Si un quotient complet est multiplié par un scalaire non nul $\rho$, sa partie polynomiale est multipliée par $\rho$ par linéarité de $\psi$. Le reste est donc lui aussi multiplié par $\rho$, et son inverse par $1/\rho$. Au rang $k+1$, le facteur vaut $c$. Les facteurs alternent donc entre $c$ et $1/c$. On a pour tout $i\geq 1$

$$
\boxed{a_{k+i}=c^{(-1)^{i-1}}a_i}
$$

C’est **la quasi-périodicité dès l’indice $1$**.

> [!PIEGE]
> L’identité reliant $Q_k$ aux convergents se démontre pour tout $D$ du sujet. L’existence d’un indice positif où $Q_k$ est constant utilise, elle, l’existence de la primitive logarithmique.

### Q4.4

> [!INDICATION]
> Distinguer ce qui dépend uniquement de $D$ de ce qui dépend aussi de $h$. La Q4.3 permet de sélectionner des indices. Quelle information de Q4.1 reste-t-il à vérifier ?

> [!INDICATION]
> Deux couples de polynômes proportionnels satisfont les mêmes identités différentielles. Utiliser la valeur de l’intégrale à sa borne inférieure pour fixer le facteur commun.

> [!INDICATION]
> Pour justifier l’algorithme, prouver séparément que tout retour donne une solution et qu’aucune solution éventuelle ne peut échapper à la recherche.

#### Solution

**Organisation de la recherche.** On fixe la borne $x_0$ de l’énoncé. La recherche des candidats utilise seulement $D$ et $h$. La valeur de $x_0$ servira à normaliser le couple retenu et peut être conservée symboliquement.

Le programme calcule $A=\psi(S)$ par Q3.5. Il maintient ensuite deux couples de polynômes pour les numérateurs et les dénominateurs consécutifs. Les valeurs de départ correspondent aux indices $-2$ et $-1$. Elles permettent d’obtenir $p_0=A$ et $q_0=1$ par une première application de la récurrence ordinaire.

```text
fonction integrale(D, h)
    A ← partie_racine(D)
    (P, Q) ← (0, 1)
    (u, p) ← (0, 1)
    (w, q) ← (1, 0)
    répéter indéfiniment
        t ← quotient_euclidien(P + A, Q)
        (u, p) ← (p, t × p + u)
        (w, q) ← (q, t × q + w)
        P ← t × Q − P
        Q ← quotient_exact(D − P × P, Q)
        si degré(Q) = 0 alors
            pour ε dans [1, −1]
                (U, V) ← (ε × p, q)
                si U' ≠ h × V alors passer au signe suivant
                si 2 × D × V' + D' × V = 2 × h × U alors
                    L ← U(x₀) + V(x₀) × racine(D(x₀))
                    retourner (U / L, V / L)
```

Les affectations de couples sont simultanées. Au début du passage de numéro $k$, le couple disponible est $(P_{k-1},Q_{k-1})$, le premier passage étant numéroté $1$. On calcule $t=a_{k-1}$, puis le convergent d’indice $k-1$ et enfin les polynômes $P_k,Q_k$. Au moment du test, c’est donc bien **$Q_k$ qui accompagne le couple d’indice $k-1$**.

**Justification d’un retour.** Quand le test de degré réussit, l’identité de Q4.3 garantit que $U^2-DV^2$ est une constante non nulle, quel que soit le signe choisi. La fonction $G=U+Vs$ ne peut s’annuler, car son produit avec $U-Vs$ ne s’annule jamais. Elle est continue sur l’intervalle, donc de signe constant. Ainsi $G(x)/G(x_0)$ est strictement positif, même si $G(x_0)$ est négatif.

Si les deux tests polynomiaux réussissent, les calculs de Q4.1 se lisent en sens inverse.

$$
\begin{aligned}
sG'&=sU'+DV'+\tfrac12D'V\\
&=shV+hU\\
&=hG.
\end{aligned}
$$

Le logarithme de $G(x)/G(x_0)$ a donc pour dérivée $h(x)/s(x)$ et vaut zéro en $x_0$. Par le théorème fondamental de l’analyse,

$$
\boxed{\int_{x_0}^{x}\frac{h(t)}{\sqrt{D(t)}}\,dt=\log\left(\frac{G(x)}{G(x_0)}\right)}
$$

Le couple renvoyé est bien celui qui fait entrer la constante d’intégration dans le logarithme.

**Comportement de la boucle.** Si une solution existe, Q4.2 fournit un convergent et un signe tels que le couple testé soit proportionnel à la solution. D’après Q4.3, le filtre sur $Q$ laisse passer cet indice. Les deux équations différentielles sont homogènes en $U,V$, donc le programme renvoie une solution au plus tard à ce passage. En l’absence de solution, la validité de chaque retour exclut tout arrêt. La Q3.6 garantit que le calcul du prochain candidat reste possible à chaque tour.

> [!PIEGE]
> Un dénominateur $Q_k$ constant est une condition qui porte uniquement sur $D$. Si les deux signes échouent au test faisant intervenir $h$, la recherche doit continuer, y compris après un retour de la suite à des quotients proportionnels.

**Vérification sur l’exemple de la page 6.** Reprenons le polynôme de Q3.5 avec $h(x)=6x$. Les divisions de Q3.6 fournissent le tableau suivant. Chaque ligne utilise le quotient partiel de gauche pour calculer le nouveau couple de droite.

```text
k    a[k−1]          P[k]            Q[k]
1    x² + 2x − 5     x² + 2x − 5     24(x − 1)
2    (x + 3)/12      x² + 2x − 1     −x/3
3    −6(x + 2)       x² + 2x + 1     36x
4    (x + 2)/18      x² + 2x − 1     −2(x − 1)/9
5    −9(x + 3)       x² + 2x − 5     −108
```

Le premier test de degré réussi se produit pour $k=5$. La récurrence de Q2.1 donne alors

$$
4p_4=x^6+12x^5+45x^4+44x^3-33x^2+43
$$

$$
4q_4=x^4+10x^3+30x^2+22x-11
$$

On retrouve les deux polynômes de l’énoncé à un même facteur près. Le signe positif convient, comme le montrent la dérivation du premier polynôme et l’identité de Q4.3.

$$
\begin{aligned}
p_4'&=6xq_4\\
p_4^2-Dq_4^2&=108.
\end{aligned}
$$

En dérivant la deuxième égalité et en utilisant la première, on peut simplifier par le polynôme non nul $q_4$. On obtient $2Dq_4'+D'q_4=12xp_4$, qui est bien le second test. Prenons par exemple $x_0=0$. Comme $D(0)=1$, l’argument du logarithme imprimé sur le sujet vaut en zéro $43-11$, soit $32$. Sur l’intervalle de positivité de $D$ contenant zéro, **diviser les deux polynômes imprimés par $32$** donne donc l’intégrale issue de zéro sous la forme d’un seul logarithme.

## Bilan

- **Pour construire une série**, fixer l’ordre de précision recherché. La Q1.4 donne une récurrence triangulaire et la Q1.5 une itération qui double la valuation de l’erreur.
- **Pour étudier des convergents**, conserver le déterminant des deux colonnes successives. Il contrôle aussi bien la différence de deux convergents que leur coprimalité et la décomposition de Q3.4.
- **Pour passer des degrés aux valuations**, remplacer $x$ par $1/z$ et surveiller les compensations. En Q3.4, une compensation imposée sur les degrés rend les valuations des deux contributions à l’erreur distinctes.
- **Pour retrouver la primitive**, séparer la sélection des candidats, la vérification de la dérivée et la valeur en $x_0$. L’exemple de la page 6 permet de refaire ces trois étapes à la main.

Pour retravailler le sujet, les prérequis les plus utiles sont la division euclidienne, le lemme de Gauss dans $K[x]$, les déterminants d’ordre deux et la dérivation d’un logarithme. Un bon exercice consiste à refaire les Q3.5, Q3.6 et Q4.4 pour $D=x^4+1$ et $h=2x$, puis à changer le signe de $h$ pour voir quel test en dépend.

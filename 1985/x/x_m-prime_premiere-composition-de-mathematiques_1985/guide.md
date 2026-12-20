# X M prime — Première composition de mathématiques 1985 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3c91c14dd2db80ac6bf0943805f8bc08af0ed1ea#diff-f62beecbdb886a140c79ae736359f10dd6cbf0c43beea22ddb770fead1a1fd9d) |

## Présentation du sujet

Cette épreuve de quatre heures porte sur les endomorphismes d’un espace vectoriel réel de dimension finie. Elle mobilise le théorème du rang, le dual, les polynômes d’endomorphismes, la réduction et la trace. Les trois parties sont liées.

- La partie I étudie la croissance des noyaux d’un endomorphisme nilpotent. Elle caractérise ses sous-espaces stables lorsque son noyau est une droite, puis utilise le dual pour obtenir un supplément stable dans le cas général.
- La partie II part de la relation $[A,B]=\alpha B$. La règle du produit conduit à la nilpotence de $B$. Lorsque $B$ est de rang $n-1$, une même base permet de diagonaliser $A$ et d’écrire $B$ comme un décalage.
- La partie III calcule le spectre de $A$ et la matrice de $C$ lorsque $B$ est de rang $n-1$. Elle termine en retrouvant ce rang lorsque $\alpha=2$, sous l’hypothèse que $\{0\}$ et $E$ sont les seuls sous-espaces stables communs.

Vingt-cinq sous-questions, dont douze en I, sept en II et six en III ; la difficulté croît d’une partie à l’autre, III combinant les trois relations. Les questions I.1, II.1a–b et II.2c donnent des points d’appui rapides. I.4b–c demande de bien distinguer vecteurs et formes linéaires. Pour la dernière question, il faut réunir la nilpotence, le déplacement des valeurs propres et la stabilité commune. Sur quatre heures, vise environ 1 h 15 pour I, 1 h pour II et 1 h 30 pour III, puis réserve 15 minutes à la relecture des indices et des signes. Essaie chaque question, ouvre une indication si tu bloques, puis reprends la recherche avant de lire la solution.

## Partie I

On note $p$ l’indice de nilpotence de $L$, $K_i=\ker L^i$ et $J_i=\operatorname{Im} L^i$ pour $i\ge 0$.

Le théorème du rang, le fait qu’un sous-espace inclus dans un autre de même dimension lui soit égal, et le noyau d’une restriction (intersection avec le noyau initial) suffisent pour I.1–I.3. I.4 ajoute l’annulateur et le transposé : l’évaluation d’une forme itérée sur un vecteur itéré se ramène à une seule puissance de $L$.

### Q1a

> [!INDICATION]
> Commence par écrire les inclusions entre deux noyaux successifs et entre deux images successives.

> [!INDICATION]
> Passe aux dimensions par le théorème du rang. Pour propager une égalité d’images, applique une puissance de $L$ aux deux membres.

#### Solution

On a $K_i\subseteq K_{i+1}$ et $J_{i+1}\subseteq J_i$. Dans chaque inclusion, l’égalité équivaut à l’égalité des dimensions. Le théorème du rang donne $\dim K_i+\dim J_i=n$. Ainsi, **$K_i=K_{i+1}$ si et seulement si $J_i=J_{i+1}$**.

Si $J_i=J_{i+1}$, on obtient $J_{i+k}=J_{i+k+1}$ en appliquant $L^k$ pour tout entier $k\ge 0$. Ainsi **$J_j=J_i$ pour tout $j\ge i$**.

> [!METHODE]
> Pour faire durer un palier, les images offrent un calcul direct, car $L(J_i)=J_{i+1}$. Le théorème du rang permet ensuite de reporter la stabilisation sur les noyaux.

### Q1b

> [!INDICATION]
> Raisonne par contraposition et compare l’image au rang de stabilisation avec une image assez tardive pour utiliser la nilpotence.

#### Solution

Si $K_i=K_{i+1}$, Q1a donne $J_i=J_j$ pour tout $j\ge i$. Pour $j\ge\max(i,p)$, on a $J_j=\{0\}$. Ainsi $L^i=0$ et $K_i=E$. Par contraposition, **si $K_i\ne E$, alors $K_i\subsetneq K_{i+1}$**.

### Q1c

> [!INDICATION]
> Compte les sauts de dimension jusqu’au premier noyau égal à $E$.

> [!INDICATION]
> Dans le cas limite, que peux-tu dire d’entiers strictement positifs dont la somme vaut leur nombre ?

#### Solution

Pour $i<p$, $L^i\ne 0$, donc Q1b rend stricte l’inclusion $K_i\subseteq K_{i+1}$. Les dimensions croissent strictement de $\dim K_0=0$ à $\dim K_p=n$, d’où $p\le n$ et **$L^n=0$**. Si $p=n$, les $n$ accroissements, entiers strictement positifs de somme $n$, valent tous $1$. Pour $0\le i\le n$, on obtient

$$\boxed{\dim\ker L^i=i}$$

### Q2a

> [!INDICATION]
> Traduis la valeur du rang au temps $h$ en dimension d’un noyau. Utilise la stricte croissance depuis $K_0$.

#### Solution

L’hypothèse $\operatorname{rg}L^h=n-h>0$ donne $h<p$. Le théorème du rang donne $\dim K_h=h$. De $K_0$ à $K_h$, il y a donc $h$ accroissements entiers strictement positifs de somme $h$. Ils valent tous $1$, d’où, pour $1\le j\le h$,

$$\boxed{\operatorname{rg}L^j=n-j}$$

### Q2b

> [!INDICATION]
> Cherche une application surjective de $J_i$ vers $J_{i+1}$. Identifie soigneusement son noyau dans le domaine $J_i$.

#### Solution

La restriction de $L$ à $J_i$, considérée à valeurs dans $J_{i+1}$, est surjective et son noyau est $J_i\cap\ker L$. Le théorème du rang donne

$$\boxed{\dim J_i=\dim J_{i+1}+\dim(J_i\cap\ker L)}$$

### Q2c

> [!INDICATION]
> Utilise Q2a à l’indice $1$. Dans Q2b, majore la dimension de l’intersection par celle de $\ker L$.

#### Solution

D’après Q2a, $\dim\ker L=1$. Pour $0\le i<p$, le rang diminue strictement de $J_i$ à $J_{i+1}$, par Q1c. D’après Q2b, cette diminution vaut au plus $1$, donc elle vaut $1$. Le rang passe ainsi de $n$ à $0$ en $p$ étapes, ce qui donne **$p=n$**.

> [!METHODE]
> Le même raisonnement vaut pour tout nilpotent dont le noyau est une droite. La nilpotence empêche un palier avant zéro et la dimension du noyau empêche une chute de plus d’une unité. C’est le mécanisme à réutiliser sur la restriction de Q3a.

### Q3a

> [!INDICATION]
> Écris le noyau de chaque puissance de la restriction comme une intersection avec $F$.

> [!INDICATION]
> Applique à $M$ le mécanisme de Q2b–c dès que tu connais la dimension de son noyau. Il reste à comparer avec les dimensions obtenues pour $L$.

#### Solution

Soit $F$ le sous-espace stable de dimension $r\ge 1$ et $M=L|_F$. La restriction $M$ est nilpotente. Son noyau vaut $F\cap\ker L$ et est non nul, donc il est de dimension $1$. Le théorème du rang appliqué à $M:\operatorname{Im}M^i\to\operatorname{Im}M^{i+1}$ donne une diminution d’au plus une unité à chaque étape. Elle vaut une unité jusqu’à zéro par Q1b appliquée à $M$. Ainsi, pour $1\le j\le r$, $\dim\ker M^j=j$.

Pour $L$ aussi, $\dim\ker L^j=j$ dans cet intervalle, par Q2c avec $h=1$ puis Q1c. Puisque $\ker M^j=F\cap\ker L^j$, l’inclusion et l’égalité des dimensions donnent, pour $1\le j\le r$,

$$\boxed{\ker M^j=\ker L^j}$$

En particulier, $\ker M^r=F$, donc **$\ker L^r=F$**.

### Q3b

> [!INDICATION]
> Si un sous-espace stable a dimension $r$, que dit Q3a de ce sous-espace ? Vérifie ensuite la stabilité de chaque candidat.

#### Solution

Tous les sous-espaces stables non nuls sont de la forme $K_r$ par Q3a. Réciproquement, $L$ commute avec $L^r$, donc $K_r$ est stable par $L$ pour tout $0\le r\le n$. Comme $K_0=\{0\}$, **les sous-espaces stables par $L$ sont exactement $\ker L^r$ pour $0\le r\le n$**.

> [!PIEGE]
> Un sous-espace quelconque peut avoir dimension $r$. La stabilité par $L$ est essentielle pour que la restriction $M$ soit un endomorphisme de ce sous-espace et pour lui appliquer le raisonnement sur les noyaux.

### Q4a

> [!INDICATION]
> Dans une relation entre les termes de la chaîne, repère le plus petit indice de coefficient non nul. Cherche une puissance de $L$ qui isole ce terme.

#### Solution

Choisissons $e$ tel que $L^{p-1}e\ne 0$. Si $\sum_{j=0}^{p-1}a_j L^j e=0$ est une relation à coefficients non tous nuls, soit $j_0$ le plus petit indice tel que $a_{j_0}\ne 0$. En appliquant $L^{p-1-j_0}$, on obtient $a_{j_0}L^{p-1}e=0$, une contradiction. **La famille $(e,Le,\ldots,L^{p-1}e)$ est libre.** Elle engendre un sous-espace $\mathcal B$ de dimension $p$, stable par $L$ puisque $L^p e=0$.

### Q4b

> [!INDICATION]
> Évalue les deux endomorphismes transposés sur une forme puis sur un vecteur. Relis ensuite Q4a dans l’espace dual.

> [!INDICATION]
> Pour la dimension de $X$, réunis les évaluations des formes indépendantes dans une seule application et applique le théorème du rang.

#### Solution

Sur $E^*$, posons $T={}^{t}L$, défini par $T\varphi=\varphi\circ L$. Pour tout $i\ge 0$, une récurrence donne $T^i\varphi=\varphi\circ L^i$. Ainsi

$$\boxed{T^i={}^{t}(L^i)}$$

Soit $e^*\in E^*$ tel que $e^*(L^{p-1}e)\ne 0$. On a $T^p=0$ et $(T^{p-1}e^*)(e)\ne 0$. Le même argument qu’en Q4a, appliqué à $T$ et à $e^*$, montre que les $p$ formes $e^*,Te^*,\ldots,T^{p-1}e^*$ sont libres. Elles engendrent $X^*$, puisque toutes les suivantes sont nulles.

Le sous-espace $X$ est l’annulateur de $X^*$ dans $E$. Les $p$ formes indépendantes qui engendrent $X^*$ définissent une application de $E$ vers $\mathbb R^p$ de rang $p$, de noyau $X$. D’où

$$\boxed{\dim X^*=p}$$

$$\boxed{\dim X=n-p}$$

Pour justifier le rang $p$ dans cet argument, notons $\Phi$ l’application d’évaluation. Si son image était propre dans $\mathbb R^p$, une forme linéaire non nulle sur $\mathbb R^p$ s’y annulerait, en complétant une base de l’image. Ses coefficients fourniraient alors une combinaison linéaire nulle des $p$ formes indépendantes.

> [!PIEGE]
> Ici, « orthogonal » signifie que la forme s’annule sur le vecteur. L’accouplement utilisé est l’évaluation du dual, disponible sur tout espace vectoriel réel de dimension finie.

### Q4c

> [!INDICATION]
> Transporte l’action de $L$ sur les vecteurs vers l’action de $T$ sur les formes.

> [!INDICATION]
> Pour tester un vecteur non nul de $\mathcal B$, cherche une forme de la famille qui ne retienne que son premier coefficient non nul.

#### Solution

Pour $x\in X$ et tout $i\ge 0$, on a

$$(T^ie^*)(Lx)=(T^{i+1}e^*)(x)$$

Le second membre est nul, donc $Lx\in X$. D’autre part, si $u=\sum_{j=0}^{p-1}a_jL^je$ est un vecteur non nul de $\mathcal B$, soit $j_0$ le premier indice tel que $a_{j_0}\ne 0$. Alors

$$(T^{p-1-j_0}e^*)(u)=a_{j_0}e^*(L^{p-1}e)$$

Cette valeur est non nulle, donc $u\notin X$. Ainsi $\mathcal B\cap X=\{0\}$, et $\dim\mathcal B+\dim X=p+(n-p)=n$ : **$X$ est stable par $L$ et $E=\mathcal B\oplus X$**.

> [!METHODE]
> Un choix quelconque de vecteurs complétant la base de $\mathcal B$ donne un supplémentaire vectoriel. Le choix par l’annulateur garantit la stabilité, parce que la famille des formes utilisée pour définir $X$ est stable par $T$.

### Q4d

> [!INDICATION]
> Repars du supplément stable de Q4c et poursuis la construction par récurrence sur la dimension.

> [!INDICATION]
> Traite séparément les deux valeurs extrêmes de l’indice avant de réutiliser la construction pour une restriction.

#### Solution

Raisonnons par récurrence forte sur la dimension. Si $p=1$, $L=0$ et les droites d’une base donnent la décomposition. Si $p=n$, le seul terme $E$ convient. Ces cas couvrent notamment la dimension $1$.

Pour $1<p<n$, Q4a–Q4c donnent $E=\mathcal B\oplus X$. La restriction à $\mathcal B$ a pour indice $p=\dim\mathcal B$, car $L^{p-1}e\ne 0$ et $L^p=0$. La restriction à $X$ est nilpotente et $\dim X<n$, donc l’hypothèse de récurrence s’applique à $X$. En ajoutant $\mathcal B$ à la décomposition obtenue, **on décompose $E$ en somme directe de sous-espaces stables dont chacun a pour dimension l’indice de nilpotence de la restriction correspondante**.

Chaque sous-espace obtenu possède une base formée par une chaîne d’itérés. En effet, si sa dimension et son indice valent $d$, on peut y prendre un vecteur dont l’itéré d’ordre $d-1$ est non nul et appliquer Q4a. La réunion des bases ainsi obtenues est une base de $E$ dans laquelle $L$ agit par décalages à l’intérieur de chaque chaîne.

## Partie II

On note $[U,V]=UV-VU$ ; $A$, $B$ et $\alpha$ sont non nuls et vérifient $[A,B]=\alpha B$. Les puissances de $B$ commutent entre elles, mais le produit d’endomorphismes quelconques dépend de l’ordre de composition. Une base adaptée à une suite croissante de sous-espaces stables de dimensions $1,2,\ldots,n$ donne une matrice triangulaire supérieure : le polynôme caractéristique se lit sur la diagonale, et la restriction à un sous-espace engendré par les premiers vecteurs se lit sur le bloc supérieur gauche.

### Q1a

> [!INDICATION]
> Développe le membre de droite en respectant l’ordre des facteurs. Repère les termes qui se compensent.

#### Solution

Dans $(UV-VU)W+V(UW-WU)$, les deux termes en $VUW$ se compensent. Il reste $UVW-VWU$, d’où

$$\boxed{[U,VW]=[U,V]W+V[U,W]}$$

### Q1b

> [!INDICATION]
> Démontre d’abord le cas monomial par récurrence, en écrivant $B^{k+1}$ comme un produit.

> [!INDICATION]
> Pour la stabilité, applique l’identité obtenue à un vecteur tué par $B^k$ et isole le terme où $A$ agit en premier.

#### Solution

Par récurrence, $[A,B^k]=k\alpha B^k$ pour tout $k\ge 0$. Le cas $k=0$ est immédiat et Q1a donne l’étape suivante par

$$[A,B^{k+1}]=[A,B^k]B+B^k[A,B]$$

En sommant avec les coefficients de $P$, il vient

$$\boxed{[A,P(B)]=\alpha BP'(B)}$$

Pour $x\in\ker B^k$, l’identité $B^kAx=AB^kx-k\alpha B^kx$ donne $B^kAx=0$. **Ainsi $\ker B^k$ est stable par $A$ pour tout $k\ge 0$.**

> [!METHODE]
> Quand $[A,B]$ est un multiple de $B$, le passage des puissances aux polynômes revient à remplacer chaque monôme $X^k$ par $kX^k$, soit $X(X^k)'$. Cela explique la présence de $B$ devant $P'(B)$.

### Q1c

> [!INDICATION]
> Utilise la dimension de $\operatorname{End}(E)$ pour trouver une relation linéaire entre les puissances de $B$.

> [!INDICATION]
> Insère un polynôme annulateur de degré minimal dans Q1b. Combine ensuite ce polynôme avec sa dérivée pour supprimer le terme dominant et exploiter la minimalité.

#### Solution

La famille $(I,B,\ldots,B^{n^2})$ est liée dans $\operatorname{End}(E)$, de dimension $n^2$. Il existe donc un polynôme annulateur non nul $P_0$, que l’on choisit de degré minimal $d$. Comme $I\ne 0$, $d\ge 1$. Par Q1b et $\alpha\ne 0$, on a $BP_0'(B)=0$.

Le polynôme $dP_0-XP_0'$ annule donc $B$. Son coefficient de degré $d$ est nul, donc par minimalité c’est le polynôme nul. Le coefficient de degré $j<d$ y vaut $(d-j)$ fois celui de $P_0$, ce qui impose $P_0=a_dX^d$. Ainsi **$B^d=0$ et $B$ est nilpotent**.

> [!PIEGE]
> La minimalité s’utilise sur le degré du nouveau polynôme. Il faut d’abord vérifier qu’il annule $B$, puis qu’il est de degré strictement inférieur à $d$ si ce polynôme est non nul. La condition $\alpha\ne 0$ intervient précisément pour obtenir l’annulation de $BP'_0(B)$.

### Q2a

> [!INDICATION]
> Reviens à la partie I avec $h=1$ et choisis $x$ hors du noyau de la dernière puissance non nulle.

> [!INDICATION]
> Dans une relation entre les $x_j$, repère cette fois le plus grand indice de coefficient non nul. Comment ramener le vecteur correspondant à $x_1$ ?

#### Solution

Si $\operatorname{rg}B=n-1$, les résultats de la partie I donnent l’indice $n$ et $\dim\ker B^k=k$ pour $0\le k\le n$. En particulier, **$\operatorname{rg}B^{n-1}=1$**.

Choisissons $x\notin\ker B^{n-1}$ et posons $x_k=B^{n-k}x$ pour $1\le k\le n$. Alors $Bx_1=0$ et $Bx_k=x_{k-1}$ pour $k\ge 2$. Ainsi $x_1,\ldots,x_k$ appartiennent à $\ker B^k$. Dans une relation non triviale, l’application de $B^{j-1}$, où $j$ est le plus grand indice de coefficient non nul, ne laisse que ce coefficient multiplié par $x_1\ne 0$. Cela prouve que **$(x_1,\ldots,x_k)$ est une base de $\ker B^k$ pour tout $1\le k\le n$**.

> [!METHODE]
> En I.4a, l’indice de la chaîne augmentait avec la puissance appliquée, alors qu’ici il diminue. Le bon choix du coefficient s’identifie en regardant quel vecteur atteint en dernier l’extrémité non nulle de la chaîne.

### Q2b

> [!INDICATION]
> Utilise la stabilité du drapeau des noyaux pour repérer la forme de la matrice.

> [!INDICATION]
> Compare le coefficient de $x_{k-1}$ dans $ABx_k$ et $BAx_k$. La relation de commutation te donne la différence entre deux termes diagonaux successifs.

#### Solution

Les sous-espaces $\ker B^k$ étant stables par $A$, sa matrice dans $(x_1,\ldots,x_n)$ est triangulaire supérieure. Notons $a_k$ son $k$-ième coefficient diagonal. En particulier, $Ax_1=a_1x_1$ et $a_1=\lambda$.

Pour $2\le k\le n$, le coefficient de $x_{k-1}$ dans $ABx_k$ est $a_{k-1}$. Dans $BAx_k$, il est $a_k$, puisque $B$ décale chaque vecteur de la base d’un rang. En identifiant ce coefficient dans $[A,B]x_k=\alpha x_{k-1}$, on obtient $a_{k-1}-a_k=\alpha$. Ainsi, pour $1\le k\le n$,

$$\boxed{a_k=\lambda-(k-1)\alpha}$$

Les éléments de la diagonale d’une matrice triangulaire sont ses valeurs propres. En particulier, **$\lambda-(n-1)\alpha$ est une valeur propre de $A$**.

La stabilité de $\ker B^k$ assure que $Ax_k$ s’écrit $a_kx_k+w$ avec $w\in\ker B^{k-1}$. Comme $Bw\in\ker B^{k-2}$, ce terme ne contribue pas au coefficient de $x_{k-1}$ dans $BAx_k$. Cette lecture de deux coefficients successifs dispense de calculer tous les termes au-dessus de la diagonale.

### Q2c

> [!INDICATION]
> Exprime $A(Bx)$ à partir de $B(Ax)$, puis remplace $Ax$ par le multiple de $x$ donné.

#### Solution

Si $Ax=\mu x$, la relation $AB=BA+\alpha B$ donne

$$A(Bx)=(\mu+\alpha)Bx$$

**Si $Bx$ est non nul, c’est un vecteur propre de $A$ de valeur propre $\mu+\alpha$.**

### Q2d

> [!INDICATION]
> Compare la dernière valeur propre à celles de la restriction de $A$ à $\ker B^{n-1}$.

> [!INDICATION]
> Réutilise les critères de Q2a pour la base et l’effet sur les valeurs propres trouvé en Q2c.

#### Solution

Soit $e_n$ un vecteur propre associé à $\lambda-(n-1)\alpha$. La restriction de $A$ à $\ker B^{n-1}$ est triangulaire dans $(x_1,\ldots,x_{n-1})$. Elle a pour valeurs propres les $n-1$ premiers termes de la diagonale calculée en Q2b. Comme $\alpha\ne 0$, $\lambda-(n-1)\alpha$ en est distincte. Ainsi $e_n\notin\ker B^{n-1}$.

Par Q2a, les $e_k=B^{n-k}e_n$ forment une base $\mathcal E=(e_1,\ldots,e_n)$. Par Q2c, $e_k$ est de valeur propre $\lambda-(k-1)\alpha$. Notons $u_1,\ldots,u_n$ les colonnes de la base canonique de $\mathbb R^n$ et $a_k=\lambda-(k-1)\alpha$. La matrice de $A$ est diagonale. Celle de $B$ a des $1$ sur sa surdiagonale et des zéros ailleurs. Leurs colonnes sont données par

$$\boxed{\operatorname{Mat}_{\mathcal E}(A)=\begin{pmatrix}a_1u_1&\cdots&a_nu_n\end{pmatrix}}$$

$$\boxed{\operatorname{Mat}_{\mathcal E}(B)=\begin{pmatrix}\mathbf{0}&u_1&\cdots&u_{n-1}\end{pmatrix}}$$

> [!PIEGE]
> Le dernier terme de la diagonale fournit une valeur propre, mais il faut encore montrer que le vecteur choisi survit à $B^{n-1}$. C’est l’examen de la restriction au noyau de $B^{n-1}$ qui le garantit.

## Partie III

Les endomorphismes $A,B,C$ et les réels $\alpha,\beta$ sont non nuls, avec $[A,B]=\alpha B$, $[A,C]=\beta C$ et $[B,C]=A$. Les outils sont la trace, qui satisfait $\operatorname{tr}(UV)=\operatorname{tr}(VU)$, et le rang d’une matrice diagonale, égal à son nombre de coefficients non nuls. Dans une base de vecteurs propres associés à des valeurs distinctes, chaque espace propre est une droite.

### Q1

> [!INDICATION]
> Remplace $[B,C]$ par $A$ dans $[A,[B,C]]$, puis développe la même expression avec II.1a.

#### Solution

En développant $[A,BC]$ et $[A,CB]$ par II.1a, on obtient

$$[A,[B,C]]=[[A,B],C]+[B,[A,C]]$$

Selon les hypothèses, le membre de gauche vaut $[A,A]=0$ et celui de droite vaut $(\alpha+\beta)[B,C]$. Comme $[B,C]=A\ne 0$, on a

$$\boxed{\beta=-\alpha}$$

### Q2a

> [!INDICATION]
> Prends la trace dans la relation entre $B$ et $C$. Utilise la progression arithmétique de II.2b pour trouver son premier terme.

#### Solution

La trace de $BC$ égale celle de $CB$. Ainsi $\operatorname{tr}A=0$ et **la somme des valeurs propres vaut $0$**. Dans la base de II.2d, cette somme vaut $n\lambda-\alpha n(n-1)/2$. On en déduit, avec $a_k$ la valeur propre de $e_k$,

$$\lambda=\frac{\alpha(n-1)}{2}$$

$$\boxed{a_k=\frac{\alpha}{2}(n+1-2k)}$$

Cette liste s’annule exactement pour $k=(n+1)/2$ lorsque $n$ est impair. Ainsi **le rang de $A$ vaut $n$ si $n$ est pair, et $n-1$ si $n$ est impair**.

L’arithmétique du spectre est indépendante du signe de $\alpha$. Les termes sont symétriques deux à deux autour de zéro. Quand $n$ est impair, le terme central est le seul à s’annuler.

### Q2b

> [!INDICATION]
> Applique à $(A,C)$ le raisonnement de II.2c. Repère, dans la liste des valeurs propres, où peut aller chaque $Ce_k$.

> [!INDICATION]
> Applique maintenant le troisième commutateur à chaque vecteur de base. Compare les contributions de $BC$ et $CB$ et pense aux deux extrémités.

#### Solution

De $[A,C]=-\alpha C$ on déduit $A(Ce_k)=(a_k-\alpha)Ce_k$. Pour $k<n$, $a_k-\alpha=a_{k+1}$ et l’espace propre correspondant est la droite $\mathbb R e_{k+1}$. Pour $k=n$, $a_n-\alpha$ est absent du spectre, donc $Ce_n=0$.

Écrivons $Ce_k=c_ke_{k+1}$ pour $k<n$ et posons $c_0=c_n=0$. En appliquant $[B,C]=A$ à $e_k$, avec $Be_1=0$ et $Be_k=e_{k-1}$ pour $k\ge 2$, on obtient

$$c_k-c_{k-1}=a_k$$

En sommant les $k$ premiers termes de la progression arithmétique $(a_k)$, on trouve, pour $0\le k\le n$,

$$\boxed{c_k=\frac{\alpha}{2}k(n-k)}$$

Seule la sous-diagonale de la matrice demandée peut être non nulle. Avec les colonnes canoniques $u_k$ de II.2d, on obtient

$$\boxed{\operatorname{Mat}_{\mathcal E}(C)=\begin{pmatrix}c_1u_2&\cdots&c_{n-1}u_n&\mathbf{0}\end{pmatrix}}$$

Pour $k\ge 2$, $[A,B]e_k$ vaut $(a_{k-1}-a_k)Be_k$, soit $\alpha Be_k$. La relation reste vraie en $k=1$ puisque $Be_1=0$. Pour $k<n$, $[A,C]e_k$ vaut $(a_{k+1}-a_k)Ce_k$, soit $-\alpha Ce_k$. Pour $k=n$, les deux membres sont nuls puisque $Ce_n=0$. Enfin, $[B,C]e_k$ vaut $(c_k-c_{k-1})e_k$, soit $a_ke_k$, pour tout $k$ grâce à $c_0=c_n=0$. Comme les $n-1$ coefficients $c_k$ intermédiaires sont non nuls, **$\operatorname{rg}C=n-1$**.

Le calcul du troisième commutateur fournit un contrôle des signes. À l’entrée de la chaîne, $BCe_1=c_1e_1$ et $CBe_1=0$. À la sortie, $BCe_n=0$ et $CBe_n=c_{n-1}e_n$. Les différences aux deux extrémités sont donc bien $c_1$ et $-c_{n-1}$, en accord avec les deux valeurs propres extrêmes.

> [!METHODE]
> Les relations avec $A$ déterminent les emplacements des coefficients dans les matrices de $B$ et $C$. La relation entre $B$ et $C$ détermine les coefficients qui restent à calculer. Procéder dans cet ordre évite de résoudre un système sur tous les coefficients matriciels.

### Q2c

> [!INDICATION]
> Utilise la classification de I.3b pour $B$ et teste la stabilité par $C$ sur le dernier vecteur de base de chaque candidat.

#### Solution

D’après I.3b appliquée à $B$, tout sous-espace de dimension $0<r<n$ stable par $B$ vaut $\ker B^r=\operatorname{Vect}(e_1,\ldots,e_r)$. Or $Ce_r=c_re_{r+1}$ est extérieur à ce sous-espace, car $c_r\ne 0$. **Les seuls sous-espaces stables simultanément par $A,B,C$ sont $\{0\}$ et $E$.**

L’obstruction provient déjà du couple $(B,C)$. Le sous-espace candidat contient tout le début de la chaîne dans la base $(e_1,\ldots,e_n)$. Les coefficients non nuls de $C$ le prolongent alors d’un rang, ce qui exclut tout sous-espace stable par les deux, distinct de $\{0\}$ et de $E$.

### Q3a

> [!INDICATION]
> Développe le commutateur avec une puissance de $C$ par la règle du produit. Déplace ensuite chaque occurrence de $A$ à droite.

> [!INDICATION]
> Lorsque la puissance de $C$ est la première à s’annuler, regarde ce que l’identité impose à l’image du facteur de droite.

#### Solution

Ici $\alpha=2$ et $\beta=-2$. Par II.1b appliquée au couple $(A,C)$, on a, pour $k\ge 0$,

$$AC^k=C^k(A-2kI)$$

En développant le commutateur par II.1a et en utilisant $[B,C]=A$, pour $i\ge 1$,

$$[B,C^i]=\sum_{j=0}^{i-1}C^jAC^{i-1-j}$$

Le terme d’indice $j$ vaut $C^{i-1}(A-2(i-1-j)I)$. La somme donne

$$\boxed{[B,C^i]=iC^{i-1}(A-(i-1)I)}$$

Par II.1c appliquée à $(A,C)$, $C$ est nilpotent. Si $q$ est son indice, le membre de gauche est nul pour $i=q$. Alors

$$\operatorname{Im}(A-(q-1)I)\subseteq\ker C^{q-1}$$

Comme $C^{q-1}\ne 0$, le noyau de droite est strictement inclus dans $E$. L’endomorphisme $A-(q-1)I$ est donc non surjectif, puis non injectif, et **$q-1$ est une valeur propre réelle de $A$**.

Dans la somme, le facteur indépendant de $j$ apporte $i$ copies de $C^{i-1}A$. Les entiers $i-1-j$ parcourent de $i-1$ à $0$, donc leur somme est $i(i-1)/2$. Cela donne le terme correctif $-i(i-1)C^{i-1}$.

> [!PIEGE]
> Un produit nul n’impose pas qu’un facteur soit nul : ici $C^{q-1}$ n’est pas inversible, on ne peut donc pas simplifier par lui. C’est pour cela que le raisonnement passe par l’image de $A-(q-1)I$, incluse dans $\ker C^{q-1}$.

### Q3b

> [!INDICATION]
> Pars du vecteur propre de Q3a. Applique $B$ tant que le résultat est non nul, puis construis une chaîne en appliquant $C$ au dernier vecteur obtenu.

> [!INDICATION]
> Montre que l’espace engendré par cette chaîne est stable par les trois endomorphismes. Pour déterminer les coefficients de $B$, utilise aussi l’identité de Q3a sur le premier vecteur de la chaîne, celui que $B$ annule.

#### Solution

Par II.1c, $B$ est nilpotent. Partons d’un vecteur propre réel de $A$ fourni par Q3a. En lui appliquant $B$ jusqu’à sa dernière image non nulle, on obtient, par II.2c, un vecteur propre $u$ de $A$ dans $\ker B$. Notons $\mu$ sa valeur propre et $r$ le premier entier positif tel que $C^ru=0$.

Pour $v_j=C^ju$ avec $0\le j<r$, Q3a donne

$$Av_j=(\mu-2j)v_j$$

Pour $1\le j\le r$, la même question donne, puisque $Bu=0$,

$$BC^ju=j(\mu-j+1)C^{j-1}u$$

La famille $(v_0,\ldots,v_{r-1})$ est libre, car ses vecteurs propres ont des valeurs propres distinctes. Son espace engendré est stable par $A$, par $C$ et, selon la dernière formule, par $B$. L’hypothèse sur les sous-espaces stables communs impose que cet espace soit $E$. Ainsi $r=n$ et la famille est une base qui diagonalise $A$.

En prenant $j=n$ dans la formule pour $BC^ju$, on a $\mu=n-1$, puisque $C^{n-1}u\ne 0$. Pour $1\le j<n$, $Bv_j=j(n-j)v_{j-1}$, avec un coefficient non nul. Puisque $Bv_0=0$, **$A$ est diagonalisable et $\operatorname{rg}B=n-1$**.

Le choix de $u$ garantit que, dans le commutateur de Q3a, le terme $C^jBu$ s’annule. C’est ainsi que l’on obtient une action de $B$ sur la chaîne calculable à chaque rang. L’espace engendré est stable par $C$ car le dernier vecteur est envoyé sur zéro. Il est stable par $B$ car le premier vecteur est tué par $B$ et les autres sont envoyés sur des multiples de leur prédécesseur. Il est stable par $A$ car tous ses vecteurs générateurs sont propres.

> [!METHODE]
> Le passage de la chaîne à une base repose sur deux arguments distincts. Les valeurs propres distinctes donnent l’indépendance linéaire. L’hypothèse sur les sous-espaces stables communs donne la génération de $E$.

## Bilan

- **Noyaux et rangs.** I.1–I.3 offrent une méthode pour étudier les puissances d’un endomorphisme nilpotent à partir de la dimension de son noyau. Revois le théorème du rang pour une application dont le domaine est une image ou un sous-espace stable.
- **Dualité.** I.4 montre comment construire un supplémentaire stable en choisissant les formes qui l’annulent. À retravailler en priorité, le passage de l’indépendance des formes à la dimension du noyau commun et le choix de l’itéré qui isole un coefficient.
- **Polynômes d’endomorphismes.** II.1 utilise une relation de commutation pour fabriquer un nouveau polynôme annulateur. L’argument du degré minimal est transposable dès qu’on sait éliminer le terme dominant.
- **Réduction et commutateurs.** Pour refaire II.2 et III.2, dessine au brouillon les flèches données par $B$ et $C$ entre les vecteurs propres, puis vérifie les deux extrémités. Pour refaire III.3, retrouve l’ordre logique suivant dans ton calcul. Extraire un vecteur propre réel, obtenir un vecteur propre dans $\ker B$, puis engendrer $E$ à l’aide des itérés par $C$.

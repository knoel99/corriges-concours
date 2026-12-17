# ENS Cycle master mathématiques — Mathématiques 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/14cf6461236eb584004984b613660c5e261016d0#diff-aaedc247900e6e3e953189dbe19b04a2bba2744c1353b9cf08ee9213ed2711cc) |

## Présentation du sujet

L’écrit de mathématiques du 18 mars 2022 dure cinq heures. Les deux problèmes sont indépendants et comptent chacun pour la moitié de la note. On peut donc commencer par l’un ou l’autre.

Le problème A relie les quotients de polynômes et le Frobenius à un test matriciel d’irréductibilité. Le problème B établit un théorème d’inversion globale par compacité, inversion locale et équations différentielles.

Les préliminaires A.1 à A.7 et les preuves de compacité de la partie I du problème B peuvent être abordés avant les calculs matriciels et l’étude des trajectoires.

> [!INDICATION]
> Pour répartir le temps, on peut consacrer 10 minutes à la lecture des deux problèmes, prévoir 2 h 15 pour chacun et garder 20 minutes pour la relecture. Si une question bloque la suite du premier problème abordé, les questions du second restent accessibles indépendamment des résultats déjà obtenus.

## Problème A — I. Préliminaires

On construit les corps qui interviennent dans les quotients et on étudie les éléments que fixe le Frobenius.

### Question A.1

> [!INDICATION]
> Considérer l’idéal principal engendré par un élément non nul et chercher une écriture de l’unité.

> [!INDICATION]
> Partir de la projection sur le quotient. Construire l’idéal image d’un idéal contenant $I$, puis prendre l’image réciproque pour vérifier la correspondance.

#### Solution

Dans un anneau commutatif unitaire non nul dont les seuls idéaux sont $\{0\}$ et l’anneau entier, tout élément $a\ne 0$ engendre l’anneau entier. L’égalité $1=ab$ pour un certain $b$ montre que $a$ est inversible. Réciproquement, un idéal non nul d’un corps contient un élément inversible, donc contient $1$.

Pour $I\ne A$, la projection $A\to A/I$ donne, par image réciproque, une bijection entre les idéaux de $A/I$ et les idéaux de $A$ contenant $I$.

Les idéaux nul et total correspondent à $I$ et à $A$. Le critère précédent montre que $A/I$ est un corps si et seulement si $I$ est maximal. Si $I=A$, le quotient est l’anneau nul et $I$ est impropre.

> [!METHODE]
> L’argument par les idéaux principaux fonctionne aussi dans un quotient susceptible d’avoir des diviseurs de zéro. Il faut vérifier que le quotient est non nul avant de l’appliquer.

### Question A.2

> [!INDICATION]
> Traduire l’inclusion de deux idéaux principaux en relation de divisibilité. Penser aussi aux cas $P=0$ et $P$ constant non nul.

#### Solution

L’anneau $K[X]$ est principal par division euclidienne. Si $P$ est irréductible et $(P)\subseteq(D)$, alors $D$ divise $P$.

Ainsi $D$ est inversible ou associé à $P$. Comme $(P)$ est propre, il est maximal.

Réciproquement, si $(P)$ est maximal, $P$ est non inversible. Il est non nul puisque $(0)\subsetneq(X)\subsetneq K[X]$. Dans toute décomposition $P=DE$, on a $(P)\subseteq(D)$.

Si $(D)=K[X]$, alors $D$ est inversible. Si $(D)=(P)$, alors $D$ est associé à $P$ et $E$ est inversible.

Cela donne l’irréductibilité de $P$.

> [!PIEGE]
> L’inclusion est orientée à l’inverse de la divisibilité des générateurs. Par exemple, $(X^2)$ est contenu dans $(X)$.

### Question A.3

> [!INDICATION]
> Supposer que le plus petit entier positif du noyau possède deux facteurs stricts. Appliquer le morphisme à leur produit.

#### Solution

Soit $m$ le plus petit entier strictement positif de $\ker\varphi$, s’il existe. On a $m>1$ puisque $\varphi(1)=1_A\ne0$.

Si $m=ab$ avec $1<a,b<m$, alors $\varphi(a)\varphi(b)=0$ par multiplicativité.

L’intégrité de $A$ donne $\varphi(a)=0$ ou $\varphi(b)=0$, ce qui contredit la minimalité de $m$. Ainsi $m$ est premier.

### Question A.4

> [!INDICATION]
> Vérifier que le choix du représentant ne change pas son image. Pour le sous-corps, distinguer le cas où $\ker\varphi$ est nul de celui où il est non nul.

> [!INDICATION]
> Tout sous-corps contient les multiples entiers de l’unité. Interroger la stabilité de ces multiples par inversion dans le cas $K=\mathbb Q$.

#### Solution

L’application $\overline{k}\mapsto\varphi(k)$ de $\mathbb Z/\ker\varphi$ dans $A$ est bien définie puisque deux représentants d’une classe diffèrent d’un élément du noyau. C’est un morphisme d’anneaux dont le noyau est nul.

Si $A=K$ est de caractéristique $p>0$, alors $\ker\varphi=p\mathbb Z$ par la division euclidienne par $p$. L’image est donc un corps isomorphe à $\mathbb F_p$.

Tout sous-corps de $K$ contient $1_K$ et ses multiples entiers, donc contient cette image.

En caractéristique nulle, l’image est isomorphe à $\mathbb Z$ et l’affirmation sur le plus petit sous-corps est fausse sous cette forme. Par exemple, pour $K=\mathbb Q$, l’image est $\mathbb Z$. Le plus petit sous-corps est alors l’ensemble des quotients $\varphi(a)/\varphi(b)$ pour $a,b\in\mathbb Z$ et $b\ne0$.

Cet ensemble est un sous-corps isomorphe à $\mathbb Q$ et tout sous-corps de $K$ le contient.

> [!PIEGE]
> En caractéristique nulle, l’image de $\mathbb Z$ est le plus petit sous-anneau unitaire. Pour obtenir le plus petit sous-corps, il faut y ajouter les inverses des éléments non nuls.

### Question A.5

> [!INDICATION]
> Utiliser la finitude une première fois sur le morphisme issu de $\mathbb Z$, puis compter les choix possibles pour les coordonnées sur une base.

#### Solution

Si $K$ est fini, deux entiers distincts ont même image par $\varphi$. Le noyau est donc non nul et $K$ possède un sous-corps isomorphe à $\mathbb F_p$ d’après A.3 et A.4.

L’espace vectoriel $K$ sur ce sous-corps est de dimension finie $n\ge1$, puisqu’il est fini et contient $1$. Les coordonnées sur une base donnent $|K|=p^n$.

### Question A.6

> [!INDICATION]
> En degrés $2$ et $3$, une factorisation non triviale comporte un facteur linéaire. Évaluer les polynômes en les deux éléments de $\mathbb F_2$.

> [!INDICATION]
> Pour le quartique, une fois les racines exclues, ramener le test au reste de la division par le polynôme de (a). Pour les quotients, utiliser les restes comme représentants.

#### Solution

**(a)** Un polynôme de degré $2$ est réductible si et seulement s’il a une racine. Dans $\mathbb F_2[X]$, un polynôme de degré $2$ sans racine en $0$ a la forme $X^2+aX+1$.

Sa valeur en $1$ vaut $a$. Le seul polynôme irréductible de degré $2$ est donc $X^2+X+1$.

**(b)** Posons $P=X^3+X+1$ et $Q=X^4+X+1$. Ces polynômes valent $1$ en $0$ et en $1$.

Ainsi $P$ est irréductible, car un polynôme réductible de degré $3$ a un facteur linéaire. Pour $Q$, il reste à exclure un diviseur de degré $2$. Posons $T=X^2+X+1$.

Modulo $T$, la classe $x$ de $X$ vérifie $x^2=x+1$, puis $x^3=1$ et $x^4=x$.

Le reste de $Q$ modulo $T$ est donc $1$. D’après (a), $Q$ ne peut avoir de facteur irréductible de degré $2$.

Comme tout quartique réductible a un facteur irréductible de degré au plus $2$, $Q$ est irréductible.

**(c)** Par A.1 et A.2, les quotients $\mathbb F_2[X]/(P)$ et $\mathbb F_2[X]/(Q)$ sont des corps. Les restes de la division par $P$ et $Q$ sont les représentants uniques de degrés respectivement inférieurs à $3$ et à $4$.

Les quotients ont donc $2^3=8$ et $2^4=16$ éléments.

> [!PIEGE]
> Un quartique sans racine peut encore être un produit de deux quadratiques irréductibles. En degré $4$, le test des racines est insuffisant.

### Question A.7

> [!INDICATION]
> Dans le développement de $(u+v)^p$, examiner la divisibilité des coefficients binomiaux intermédiaires. Pour $\mathbb F_p$, déterminer d’abord ce que fait le morphisme sur $1$.

> [!INDICATION]
> Pour les points fixes, comparer les degrés dans $\mathbb F_p[X]$ et utiliser une borne sur le nombre de racines dans $\mathbb F_q$.

#### Solution

**(a)** Les coefficients binomiaux intermédiaires $\binom pk$, pour $1\le k<p$, sont multiples de $p$. En caractéristique $p$, on a donc $(u+v)^p=u^p+v^p$.

La commutativité donne $(uv)^p=u^pv^p$, et $1^p=1$. Le Frobenius est un morphisme d’anneaux unitaires. Cet argument s’applique à tout anneau commutatif unitaire de caractéristique $p$.

**(b)** Sur $\mathbb F_p$, le Frobenius fixe $1$ et, par additivité, tous ses multiples entiers. C’est l’identité.

**(c)** Le Frobenius est additif et fixe les constantes, d’où sa $\mathbb F_p$-linéarité. Si $g$ est non constant de degré $d$, le degré de $g^p$ vaut $pd>d$. Les points fixes sont donc exactement les polynômes constants.

**(d)** Les éléments du sous-corps canonique $\mathbb F_p$ sont fixes. Dans $\mathbb F_q$, les points fixes sont les racines de $T^p-T$, polynôme de degré $p$. Il y a donc au plus $p$ points fixes, et ils forment exactement le sous-corps canonique.

## Problème A — II. Irréducibilité de polynômes dans $\mathbb F_p[X]$

On relie la factorisation d’un polynôme au noyau d’un endomorphisme. Les deux derniers calculs exploitent cette relation dans des bases de restes.

### Question A.8

> [!INDICATION]
> Isoler une puissance $f_i^{\alpha_i}$ dans $f$, puis dériver le produit. Comparer l’exposant de $f_i$ dans $f$ et dans $f'$.

> [!INDICATION]
> Si la dérivée d’un polynôme est nulle, examiner les exposants qui peuvent subsister. Pour relier ces monômes à une puissance, reprendre le calcul du Frobenius sur les coefficients.

#### Solution

Écrivons $f=\prod_{i=1}^r f_i^{\alpha_i}$ avec les $f_i$ irréductibles, unitaires et deux à deux distincts.

**(a)** Si $h'=0$ dans $\mathbb F_p[X]$, les exposants des monômes non nuls de $h$ sont tous multiples de $p$. Puisque le Frobenius fixe les coefficients, on a

$$
\sum_j a_{pj}X^{pj}=\left(\sum_j a_{pj}X^j\right)^p.
$$

En particulier, $f_i'\ne0$ puisque $f_i$ est irréductible et non constant. De plus, $\deg f_i'<\deg f_i$, donc $f_i$ ne divise pas $f_i'$.

Écrivons $f=f_i^{\alpha_i}g_i$ avec $f_i\nmid g_i$. On obtient

$$
f'=f_i^{\alpha_i-1}\bigl(\alpha_i f_i'g_i+f_i g_i'\bigr).
$$

Si $p\nmid\alpha_i$, le terme entre parenthèses a une classe non nulle dans le corps $\mathbb F_p[X]/(f_i)$. L’exposant de $f_i$ dans $f'$ est alors $\alpha_i-1$.

Si $p\mid\alpha_i$, alors $f_i^{\alpha_i}\mid f'$. Avec le PGCD unitaire, il vient

$$
\boxed{\frac{f}{\operatorname{pgcd}(f,f')}=\prod_{i:\,p\nmid\alpha_i} f_i.}
$$

**(b)** Si $f'=0$, le calcul sur les exposants dans (a) donne $f=g^p$ où $g=\sum_j a_{pj}X^j$. Comme $\deg f\ge1$, le polynôme $g$ est non constant et cette puissance est réductible.

> [!METHODE]
> Le PGCD avec la dérivée teste les répétitions. Lorsque $p$ divise une multiplicité, le terme qui dérive la puissance disparaît, et le facteur correspondant peut disparaître entièrement du quotient.

### Question A.9

> [!INDICATION]
> Commencer par étudier le noyau de la réduction simultanée modulo les $f_i$. La division euclidienne permet ensuite de comparer les dimensions.

#### Solution

À partir d’ici, $f=f_1\cdots f_r$. On pose $K_i=\mathbb F_p[X]/(f_i)$ et on note $\psi$ la réduction simultanée modulo les $f_i$.

Deux représentants égaux modulo $f$ sont égaux modulo chaque $f_i$, car $f_i\mid f$. Les réductions modulo $f_i$ respectent la somme, le produit et l’unité, donc $\psi$ est un morphisme d’anneaux.

Si la classe de $g$ est dans le noyau, tous les $f_i$ divisent $g$. Ils sont deux à deux premiers entre eux, donc $f$ divise $g$ et $\psi$ est injective.

Le domaine et le codomaine de $\psi$ ont tous deux pour dimension $\deg f$ sur $\mathbb F_p$. En effet, les restes de la division euclidienne donnent une base dans chaque quotient et $\deg f=\sum_i\deg f_i$. L’application $\psi$, qui est aussi $\mathbb F_p$-linéaire, est donc surjective.

> [!METHODE]
> La comparaison des dimensions est une façon de terminer le théorème chinois ici. Il suffit d’établir l’injectivité et de calculer les dimensions à partir des restes.

### Question A.10

> [!INDICATION]
> Transporter l’équation $g^p=g$ sur le produit par $\psi$. Chercher les points fixes dans chacun des corps facteurs.

#### Solution

On note $\varphi=\operatorname{Frob}-\operatorname{id}$ dans $\mathbb F_p[X]/(f)$. Le Frobenius y est $\mathbb F_p$-linéaire par le même argument qu’en A.7. L’isomorphisme $\psi$ transforme la puissance $p$ en la puissance $p$ coordonnée par coordonnée.

Ainsi, $\ker\varphi$ correspond au produit des espaces de points fixes sur les $K_i$.

Chaque $K_i$ est un corps fini contenant $\mathbb F_p$, et les racines de $T^p-T$ y sont exactement les éléments de $\mathbb F_p$ d’après A.7(d). Par conséquent, $\dim_{\mathbb F_p}\ker\varphi=r$.

### Question A.11

> [!INDICATION]
> Vérifier par la dérivée que le résultat de A.10 s’applique. Chaque colonne s’obtient en réduisant $X^{2j}-X^j$ modulo $f$.

> [!INDICATION]
> Utiliser la relation de degré $4$ pour calculer la réduction de $X^6$. Une fois le rang obtenu, passer par le théorème du rang pour lire le nombre de facteurs.

#### Solution

Pour $f=X^4+X+1$, on a $f'=1$, donc $f$ est sans facteur répété par A.8(a).

Dans le quotient de $\mathbb F_2[X]$ par $(f)$, la classe $x$ de $X$ vérifie $x^4=x+1$, d’où $x^6=x^3+x^2$.

Dans la base $(1,x,x^2,x^3)$, les images sont

$$
\begin{aligned}
\varphi(1)&=0,\\
\varphi(x)&=x+x^2,\\
\varphi(x^2)&=1+x+x^2,\\
\varphi(x^3)&=x^2.
\end{aligned}
$$

La matrice est donc

$$
M=
\begin{pmatrix}
0&0&1&0\\
0&1&1&0\\
0&1&1&1\\
0&0&0&0
\end{pmatrix}.
$$

Les trois dernières colonnes sont indépendantes. Dans une relation linéaire, les coefficients se déterminent successivement par la ligne de $1$, celle de $x$, puis celle de $x^2$. Le rang vaut $3$, donc le noyau est de dimension $1$. Par A.10, **$f$ est irréductible**.

> [!METHODE]
> Le test de la dimension du noyau concerne les polynômes sans facteur répété. La vérification du PGCD avec la dérivée précède le calcul matriciel.

### Question A.12

> [!INDICATION]
> Vérifier le PGCD de $f$ et de sa dérivée avant d’utiliser A.10. Réduire les puissances successives à partir de la relation vérifiée par $X^5$ dans le quotient.

> [!INDICATION]
> Comparer les colonnes correspondant aux monômes de degrés $2$, $3$ et $4$. Identifier un ensemble indépendant de colonnes avant de conclure sur le rang.

#### Solution

Pour $f=X^5+X^4+1$, on a $f'=X^4$ et $f(0)=1$.

Le PGCD de $f$ et $f'$ vaut $1$, donc $f$ est sans facteur répété par A.8(a). Dans le quotient, on a

$$
\begin{aligned}
x^5&=x^4+1,\\
x^6&=x^4+x+1,\\
x^7&=x^4+x^2+x+1,\\
x^8&=x^4+x^3+x^2+x+1.
\end{aligned}
$$

En retranchant $x^j$ à $x^{2j}$ pour chaque $j$, on obtient dans la base $(1,x,x^2,x^3,x^4)$

$$
M=
\begin{pmatrix}
0&0&0&1&1\\
0&1&0&1&1\\
0&1&1&0&1\\
0&0&0&1&1\\
0&0&1&1&0
\end{pmatrix}.
$$

Les colonnes correspondant à $x$, $x^2$ et $x^3$ sont indépendantes, comme le montrent les lignes de $1$, de $x$ et de $x^4$.

La colonne de $x^4$ est la somme de celles de $x^2$ et de $x^3$, tandis que celle de $1$ est nulle. Le rang vaut $3$ et le noyau est de dimension $2$.

Par A.10, **$f$ a deux facteurs irréductibles distincts**.

> [!METHODE]
> On peut contrôler le résultat séparément en développant $(X^2+X+1)(X^3+X+1)$. Les deux facteurs ont été étudiés en A.6.

## Problème B — Partie I

On considère $\varphi:\mathbb R^n\to\mathbb R^n$ de classe $C^2$. Les hypothèses i et ii sont l’inversibilité de $d\varphi_x$ en tout point et $\|\varphi(x)\|\to+\infty$ quand $\|x\|\to+\infty$.

L’inversion locale décrit les fibres au voisinage de chaque antécédent. La croissance à l’infini donne le contrôle global nécessaire pour montrer que ces fibres sont finies et non vides.

### Question B.1

> [!INDICATION]
> Chercher d’abord une fonction strictement croissante dont l’image est un intervalle strict. Puis chercher une fonction paire qui croît en norme aux deux extrémités.

#### Solution

L’exponentielle satisfait i, puisque sa dérivée est strictement positive. Elle ne satisfait pas ii, puisque sa limite en $-\infty$ vaut $0$, et son image est $]0,+\infty[$.

L’application $x\mapsto x^2$ vérifie ii. Sa dérivée s’annule en $0$, donc i échoue, et elle prend la même valeur en $1$ et en $-1$. Aucune des deux applications n’est bijective sur $\mathbb R$.

### Question B.2

> [!INDICATION]
> En dimension finie, décomposer la compacité en fermeture et bornitude. Pour la réciproque, raisonner par l’absurde en fixant une boule fermée dans l’espace d’arrivée.

#### Solution

Soit $f:\mathbb R^n\to\mathbb R^d$ continue.

Supposons que $\|f(x)\|\to+\infty$ lorsque $\|x\|\to+\infty$. Pour un compact $C$ de $\mathbb R^d$, l’ensemble $f^{-1}(C)$ est fermé par continuité de $f$.

Il est borné, car $\|f(x)\|$ finit par dépasser toute borne de la norme sur $C$ lorsque $\|x\|$ croît. Il est donc compact.

Réciproquement, si la limite prescrite échoue, il existe $R>0$ et une suite $(x_k)$ avec $\|x_k\|\ge k$ et $\|f(x_k)\|\le R$. L’image réciproque de $\overline B_R(0)$, compacte par hypothèse, contiendrait cette suite non bornée. C’est impossible.

> [!METHODE]
> Cette équivalence permet de transformer une croissance à l’infini en possibilité d’extraire des sous-suites dès que l’image reste dans un compact.

### Question B.3

> [!INDICATION]
> Prendre une suite convergente de valeurs atteintes. Pour extraire une sous-suite de leurs antécédents, chercher d’abord un seul compact qui les contienne tous.

#### Solution

Soit $(y_k)$ une suite de l’image de $\varphi$ qui converge vers $y$, et choisissons des points $x_k$ tels que $\varphi(x_k)=y_k$. Tous les $y_k$ appartiennent à une même boule fermée bornée.

Par ii et B.2, son image réciproque est compacte, donc une sous-suite de $(x_k)$ converge vers un point $x$. Par continuité, $\varphi(x)=y$. L’image de $\varphi$ est fermée.

### Question B.4

> [!INDICATION]
> Appliquer le théorème d’inversion locale en un antécédent quelconque du point considéré.

#### Solution

En tout $x$, l’hypothèse i et le théorème d’inversion locale fournissent un voisinage ouvert de $x$ dont $\varphi$ donne un difféomorphisme sur un voisinage ouvert de $\varphi(x)$. Tout point de l’image est donc intérieur à l’image.

### Question B.5

> [!INDICATION]
> Utiliser la propriété topologique de $\mathbb R^n$ qui exclut les parties ouvertes et fermées non triviales.

#### Solution

L’image de $\varphi$ est non vide, ouverte et fermée dans l’espace connexe $\mathbb R^n$. **Elle vaut $\mathbb R^n$.**

> [!METHODE]
> L’inversion locale apporte l’ouverture de l’image, et la compacité des images réciproques apporte sa fermeture. La connexité permet de combiner les deux.

### Question B.6

> [!INDICATION]
> Localement, l’injectivité permet d’isoler chaque antécédent. Examiner ce que donne un recouvrement de la fibre par ces voisinages.

#### Solution

**(a)** Si $\varphi(x)=y$, l’inversion locale fournit un ouvert contenant $x$ sur lequel $\varphi$ est injective. Une boule $B_{\varepsilon_x}(x)$ incluse dans cet ouvert ne contient alors que $x$ dans la fibre de $y$.

**(b)** La fibre est non vide par B.5 et compacte par B.2 appliqué à $\{y\}$. Les boules de (a) forment un recouvrement ouvert de la fibre. Chaque boule rencontre celle-ci en un seul point, donc l’existence d’un sous-recouvrement fini donne une fibre finie.

> [!PIEGE]
> Un ensemble dont tous les éléments sont isolés peut être infini. Ici, c’est la compacité de la fibre elle-même qui assure sa finitude.

## Problème B — Partie II

Notons $\{p_1,\ldots,p_\ell\}=\varphi^{-1}(\{0\})$ et posons $F(x)=(d\varphi_x)^{-1}(\varphi(x))$.

On suit les trajectoires dont l’image par $\varphi$ décroît exponentiellement vers zéro. Les comportements à long terme serviront à établir l’injectivité.

### Question B.7

> [!INDICATION]
> Déterminer la régularité de $F$ à l’aide de celle de la matrice jacobienne et de la formule de l’inverse matriciel.

> [!INDICATION]
> Vérifier l’hypothèse de Lipschitz locale du théorème de Cauchy-Lipschitz. Préciser quel intervalle maximal est considéré.

#### Solution

La fonction $x\mapsto d\varphi_x$ est de classe $C^1$. L’inversion matricielle est lisse sur les matrices inversibles, par la formule de la comatrice et du déterminant. Il en résulte que $F$ est de classe $C^1$ sur $\mathbb R^n$ et donc localement lipschitzienne.

Le théorème de Cauchy-Lipschitz donne, pour chaque $p$, une unique solution maximale vers les temps positifs $x_p:[0,b[\to\mathbb R^n$, avec $b>0$.

### Question B.8

> [!INDICATION]
> Dériver $\varphi\circ x_p$ et simplifier le produit entre la différentielle et son inverse. Résoudre l’équation obtenue dans l’espace d’arrivée.

> [!INDICATION]
> La formule obtenue enferme les images de la trajectoire dans un segment. Appliquer B.2 avant d’examiner le critère de prolongement à temps fini.

#### Solution

**(a)** Posons $y(t)=\varphi(x_p(t))$. Par la règle de la chaîne,

$$
\begin{aligned}
y'(t)&=-d\varphi_{x_p(t)}\bigl(F(x_p(t))\bigr)\\
&=-y(t).
\end{aligned}
$$

La dérivée de $e^t y(t)$ est nulle. On obtient $\varphi(x_p(t))=e^{-t}\varphi(p)$.

**(b)** Pour $t\in[0,b[$, la trajectoire est contenue dans l’image réciproque du segment compact reliant $0$ à $\varphi(p)$. Cette image réciproque est compacte par B.2. Si $b$ était fini, le critère de sortie des compacts pour le champ défini sur tout $\mathbb R^n$ contredirait la maximalité.

Donc $b=+\infty$ et la formule de (a) donne $\varphi(x_p(t))\to0$.

> [!METHODE]
> Si le temps maximal était fini, la borne de $F$ sur le compact rendrait $x_p$ lipschitzienne jusqu’à ce temps. Elle admettrait une limite à laquelle on pourrait reprendre l’équation par existence locale.

### Question B.9

> [!INDICATION]
> Choisir un voisinage de $0$ dans l’espace d’arrivée stable par multiplication par $e^{-t}$ pour $t\ge0$. Restreindre la branche inverse locale à ce voisinage.

> [!INDICATION]
> Construire une trajectoire candidate avec cette branche et vérifier l’équation de Cauchy. L’unicité permettra de l’identifier à $x_p$.

#### Solution

Par inversion locale en $p_i$, il existe une branche inverse $g_i$ de $\varphi$ sur un voisinage ouvert de $0$.

Prenons une boule ouverte $B_i$ centrée en $0$ contenue dans ce voisinage, et posons $V_i=g_i(B_i)$. La restriction de $\varphi$ à $V_i$ est un difféomorphisme sur $B_i$.

Pour $p\in V_i$ et $t\ge0$, le point $e^{-t}\varphi(p)$ appartient à $B_i$. Posons $z(t)=g_i(e^{-t}\varphi(p))$.

Alors $z(0)=p$ et, en dérivant $\varphi(z(t))=e^{-t}\varphi(p)$, on trouve $d\varphi_{z(t)}(z'(t))=-\varphi(z(t))$. Ainsi $z'(t)=-F(z(t))$. Par unicité, $z(t)=x_p(t)$ pour tout $t\ge0$.

La continuité de $g_i$ en $0$ donne $x_p(t)\to g_i(0)=p_i$.

> [!PIEGE]
> Une expression faisant intervenir un inverse local exige que son argument reste dans le domaine de cet inverse. Une boule centrée en $0$ assure cette stabilité pour tout $t\ge0$.

### Question B.10

> [!INDICATION]
> Comparer les conditions initiales des trajectoires après décalage par $T$. Se servir du caractère autonome de l’équation.

> [!INDICATION]
> Pour atteindre un des $V_i$, commencer par extraire une valeur d’adhérence de la trajectoire. Déterminer son image par $\varphi$ à l’aide de B.8.

#### Solution

**(a)** Pour $T\ge0$, la courbe $t\mapsto x_p(T+t)$ satisfait la même équation autonome avec condition initiale $x_p(T)$ à l’instant $0$. L’unicité donne $x_{x_p(T)}(t)=x_p(T+t)$ pour tout $t\ge0$.

**(b)** La trajectoire est contenue dans le compact de B.8(b). La suite $(x_p(k))_{k\in\mathbb N}$ admet une sous-suite convergeant vers un point $z$. Comme $\varphi(x_p(k))\to0$, la continuité donne $\varphi(z)=0$, donc $z=p_i$ pour un certain $i$.

L’ouvert $V_i$ contient un terme de la sous-suite, ce qui fournit $T$.

**(c)** Notons $W_i$ l’ensemble des $p$ tels que $x_p(t)\to p_i$ quand $t\to+\infty$. Par (a), la trajectoire à partir de l’instant $T$ coïncide avec la solution issue de $x_p(T)\in V_i$.

Elle converge vers $p_i$ par B.9. Ainsi $p\in W_i$, et $\mathbb R^n=\bigcup_{i=1}^{\ell}W_i$.

> [!PIEGE]
> La compacité donne d’abord une valeur d’adhérence. Le passage par $V_i$ et l’unicité de la trajectoire décalée permettent ensuite d’obtenir une limite.

### Question B.11

> [!INDICATION]
> Avant d’utiliser Grönwall, chercher une seule constante de Lipschitz qui convienne à toutes les trajectoires issues d’un voisinage de $p$.

> [!INDICATION]
> Pour (b), fixer un temps $T$ où la trajectoire issue de $p$ est entrée dans $V_i$. Pour (c), regarder comment les ensembles $W_i$ recouvrent $\mathbb R^n$.

#### Solution

**(a)** Fixons $p\in\mathbb R^n$, $T>0$ et $\delta>0$.

La continuité de $\varphi$ sur $\overline B_1(p)$ donne une borne $R>0$ de $\|\varphi(q)\|$ sur cette boule. Par B.8(a), toutes les trajectoires issues de cette boule sont contenues dans le compact $\varphi^{-1}(\overline B_R(0))$. Choisissons une boule fermée contenant ce compact.

La dérivée continue de $F$ est bornée sur cette boule convexe, donc $F$ y est lipschitzienne de constante $L\ge0$ par l’inégalité des accroissements finis.

Pour $q\in \overline B_1(p)$ et $0\le t\le T$, l’équation sous forme intégrale donne

$$
\|x_p(t)-x_q(t)\|\le\|p-q\|+L\int_0^t\|x_p(s)-x_q(s)\|\,ds.
$$

Le lemme de Grönwall majore cette différence par $e^{Lt}\|p-q\|$. Il suffit de prendre $\varepsilon=\min(1,\delta e^{-LT})$.

**(b)** Soit $p\in W_i$. Pour un certain $T>0$, $x_p(T)\in V_i$. Prenons $\delta>0$ tel que $\overline B_\delta(x_p(T))\subset V_i$.

Par (a), pour tout $q$ assez proche de $p$, $x_q(T)\in V_i$. Par B.10(a) et B.9, $x_q(t)$ converge vers $p_i$, donc $q\in W_i$.

Ainsi $W_i$ est ouvert.

**(c)** Les $W_i$ sont deux à deux disjoints par unicité de la limite. Chacun contient $p_i$, puisque $F(p_i)=0$ et que la trajectoire issue de $p_i$ est constante.

Si $\ell\ge2$, alors $W_1$ et la réunion des autres $W_i$ sépareraient $\mathbb R^n$ en deux ouverts non vides, par B.10(c). La connexité donne $\ell=1$.

> [!METHODE]
> Le contrôle sur une boule convexe permet d’intégrer la dérivée de $F$ sur les segments entre deux points des trajectoires. L’exponentielle dans l’estimation de Grönwall ne dépend alors pas du choix de $q$ dans la boule initiale.

### Question B.12

> [!INDICATION]
> Pour deux points dont les images coïncident, comparer leurs trajectoires à un même instant assez grand pour utiliser une seule branche inverse.

> [!INDICATION]
> Une fois les trajectoires réunies, remonter le temps en écrivant l’équation différentielle des courbes renversées.

#### Solution

Soient $p,q$ tels que $\varphi(p)=\varphi(q)$. Par B.10(c) et B.11(c), les deux trajectoires convergent vers $p_1$.

Pour un même $T>0$ suffisamment grand, $x_p(T)$ et $x_q(T)$ appartiennent à $V_1$, où $\varphi$ est injective. Leurs images sont égales par B.8(a), d’où $x_p(T)=x_q(T)$.

Les courbes $s\mapsto x_p(T-s)$ et $s\mapsto x_q(T-s)$ satisfont l’équation $z'=F(z)$ sur $[0,T]$ avec la même valeur initiale. L’unicité donne $p=q$. L’application $\varphi$ est donc injective, et elle est surjective par B.5.

Ses inverses locaux de classe $C^2$ coïncident avec sa réciproque sur leurs domaines. **L’application $\varphi$ est un difféomorphisme global de classe $C^2$ de $\mathbb R^n$ sur lui-même.**

> [!PIEGE]
> La fibre de $0$ contient un seul point par B.11. Pour en déduire l’injectivité globale, il faut encore comparer deux antécédents d’une même valeur arbitraire.

## Bilan

En algèbre, le critère associe deux vérifications. La dérivée permet de contrôler les facteurs répétés. Une fois ceux-ci exclus, la dimension du noyau de $\operatorname{Frob}-\operatorname{id}$ donne le nombre de facteurs irréductibles distincts. Le calcul des colonnes revient à réduire les puissances dans le quotient.

En analyse, l’inversion locale et la compacité des images réciproques donnent d’abord la surjectivité et la finitude des fibres. L’équation différentielle ramène ensuite les trajectoires au voisinage d’un zéro. Leur dépendance continue à la condition initiale rend ouverts les ensembles de points qui convergent vers chacun des zéros. La connexité impose un seul zéro, et l’unicité à temps renversé permet finalement de distinguer les antécédents d’une valeur quelconque.

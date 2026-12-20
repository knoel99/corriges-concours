# X M prime — Deuxième composition de mathématiques 1986 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/ebc07cdce9c7b68e7e2d9fb41ff73e035d70276a#diff-fe355dd1b5322162d6f719f5ae6b8f04b51a26bef91aa8822662537494889682) |

## Présentation du sujet

Cette épreuve de quatre heures étudie la manière d’inverser une matrice sur le sous-espace où elle agit de façon bijective. Les 29 repères Q1 à Q29 suivent l’ordre du sujet, dont les numéros et lettres figurent dans les solutions.

- **Partie I — Groupes multiplicatifs.** On part de l’élément neutre du groupe, qui est un projecteur. On en déduit le rôle de l’image et du noyau, puis on calcule deux inverses à partir de formes par blocs.
- **Partie II — Extension de l’inverse.** Les images des puissances finissent par se stabiliser. La restriction de la matrice à cet espace est inversible, tandis que sa restriction au noyau stabilisé est nilpotente. L’identité de Bézout permet de calculer l’inverse ainsi défini sans changer de base.
- **Partie III — Équation différentielle.** La même décomposition sépare les composantes qui évoluent par une équation différentielle ordinaire de celles que l’équation impose nulles. Le déterminant de la famille $\alpha L+M$ intervient ensuite dans la discussion de l’unicité.

Les premières questions sur le rang, les cas inversible et nilpotent de la partie II, puis le changement d’inconnue de la partie III donnent des points d’entrée rapides. Le calcul polynomial de Q22 demande davantage de temps. Si le calcul des puissances bloque, on peut poursuivre la partie III en réutilisant directement l’expression par blocs de Q18.

## Partie I

**Rappel de cours.** Un projecteur est un endomorphisme $E$ qui vérifie $E^2=E$. Tout vecteur dans son image est fixé par $E$. Dans une base adaptée à $\operatorname{Im}E$ et à $\ker E$, sa matrice est l’identité sur le premier espace et zéro sur le second. Un produit matriciel a un rang inférieur ou égal à celui de chacun de ses facteurs. On s’en sert ici pour relier le rang de chaque élément au rang de l’élément neutre.

### Q1

> [!INDICATION]
> Comparez les rangs du neutre et d’un élément du groupe à partir des deux produits figurant dans la définition.

> [!INDICATION]
> Dans un produit, le rang ne peut dépasser celui d’aucun facteur. Trouvez une factorisation de $A$ qui fait intervenir $E$. Cherchez ensuite une factorisation du neutre qui fait intervenir $A$.

#### Solution

**I.1.** Notons $E$ le neutre du groupe $\mathcal G$. Pour un élément $A$, on note $A'$ son inverse dans le groupe. L'identité $A=EA$ donne $\operatorname{rg}A\leq\operatorname{rg}E$.

L'identité $E=AA'$ donne l'inégalité inverse. Si $E$ était nul, l'identité $A=EA$ imposerait à tout élément du groupe d’être nul. Ainsi $\operatorname{rg}E\geq 1$ et

$$\boxed{\operatorname{rg}A=\operatorname{rg}E}$$

### Q2

> [!INDICATION]
> Appliquez la définition de l’élément neutre à $E$ lui-même.

> [!INDICATION]
> Pour tout $x$, séparez le vecteur $Ex$ du reste $x-Ex$. Étudiez ensuite un vecteur appartenant à la fois à l’image et au noyau.

#### Solution

**I.2.a.** Puisque $E^2=E$, tout vecteur $x$ se décompose de la façon suivante.

$$x=Ex+(x-Ex)$$

Le premier terme appartient à $\operatorname{Im}E$ et le second à $\ker E$. De plus, $E$ fixe les vecteurs de son image, donc le seul vecteur commun à l'image et au noyau est nul.

$$\boxed{\mathbb R^n=\operatorname{Im}E\oplus\ker E}$$

### Q3

> [!INDICATION]
> Écrivez les images des vecteurs d’une base adaptée à la décomposition obtenue à la question précédente.

#### Solution

**I.2.b.** Dans une base obtenue en concaténant une base de $\operatorname{Im}E$ et une base de $\ker E$, la matrice de $E$ est

$$\boxed{\begin{pmatrix}I_r&0\\0&0\end{pmatrix}}$$

En effet, $E$ fixe son image et annule son noyau. Si $r=n$, son image est tout l'espace et **$E=I_n$**.

### Q4

> [!INDICATION]
> Exploitez les deux positions de $E$ dans les identités faisant intervenir $A$.

> [!INDICATION]
> Dans la même base pour tout le groupe, restreignez à $\operatorname{Im}E$ les deux relations entre $A$ et son inverse. Pour la réciproque, transportez par similitude un sous-groupe de matrices par blocs.

#### Solution

**I.2.c.** Écrivons $U=\operatorname{Im}E$ et $K=\ker E$. L'identité $EA=A$ donne $\operatorname{Im}A\subset U$. L’identité $AE=A$ donne $K\subset\ker A$.

Les deux produits de $A$ et de $A'$ valent $E$. Les restrictions à $U$ sont donc inverses l’une de l’autre. Dans la base de Q3, la matrice de $A$ est donc

$$\begin{pmatrix}A_1&0\\0&0\end{pmatrix}$$

où $A_1\in \mathrm{GL}_r(\mathbb R)$. La même base convient à tous les éléments. La loi se lit sur le bloc $A_1$ et le groupe est isomorphe au sous-groupe $H$ de $\mathrm{GL}_r(\mathbb R)$ formé par ces blocs. Réciproquement, pour tout tel $H$ et toute matrice de passage $P\in \mathrm{GL}_n(\mathbb R)$, l'ensemble

$$\boxed{\left\{P\begin{pmatrix}B&0\\0&0\end{pmatrix}P^{-1}\ \middle|\ B\in H\right\}}$$

est un groupe multiplicatif de matrices de rang $r$, par multiplication des blocs. Pour $r=n$, on omet le bloc nul et on obtient les sous-groupes de $\mathrm{GL}_n(\mathbb R)$.

> [!METHODE]
> Les deux égalités jouent des rôles complémentaires. $EA=A$ place toutes les valeurs de $A$ dans $\operatorname{Im}E$. $AE=A$ impose que $A$ s’annule sur $\ker E$. On peut ensuite lire la loi de groupe sur le seul bloc qui reste.

### Q5

> [!INDICATION]
> Comparez d’abord les images et les noyaux d’une matrice et de son carré à l’aide des inclusions naturelles.

> [!INDICATION]
> Appliquez le théorème du rang à la restriction de $A$ à son image. Pour revenir au groupe, choisissez une base issue des deux sous-espaces en jeu.

#### Solution

**I.3.a.** Si $A$ appartient à un groupe multiplicatif, $A^2$ appartient au même groupe et Q1 donne l'égalité de leurs rangs. Cela montre (i) $\Rightarrow$ (ii).

On a $\operatorname{Im}A^2\subset\operatorname{Im}A$ et $\ker A\subset\ker A^2$. Par inclusion et dimension, et par le théorème du rang pour les noyaux, (ii), (iii) et (iv) sont équivalentes.

Appliquons le théorème du rang à la restriction de $A$ à son image.

$$\dim\operatorname{Im}A=\dim(\operatorname{Im}A\cap\ker A)+\operatorname{rg}A^2$$

L'égalité des rangs équivaut ainsi à $\operatorname{Im}A\cap\ker A=\{0\}$. Comme les dimensions de $\operatorname{Im}A$ et de $\ker A$ ont pour somme $n$, cela équivaut à (v).

Enfin, sous (v), $A$ est un automorphisme de son image $U$ et s'annule sur son noyau $K$. Le groupe des endomorphismes agissant par un automorphisme sur $U$ et par zéro sur $K$ contient donc $A$. Son neutre est le projecteur $p$ sur $U$ parallèlement à $K$, et ses éléments sont les $g\circ p$ avec $g$ automorphisme de $U$, d'inverse $g^{-1}\circ p$. Comme $A\neq 0$, $U\neq\{0\}$ : ce groupe n'est pas réduit à $\{0\}$.

On obtient (v) $\Rightarrow$ (i), ce qui établit **l'équivalence des cinq propriétés**.

> [!METHODE]
> Utilisez l’inclusion naturelle des images ou des noyaux avant de comparer leurs dimensions. Sur $\operatorname{Im}A$, le noyau de la restriction est exactement l’intersection qui intervient dans la somme directe. Cette lecture explique le lien entre les cinq formulations.

### Q6

> [!INDICATION]
> Cherchez une matrice non nulle de taille deux dont le carré est beaucoup plus simple. Vous pouvez regarder son action sur les deux vecteurs de la base canonique.

#### Solution

**I.3.b.** La matrice

$$J=\begin{pmatrix}0&1\\0&0\end{pmatrix}$$

est de rang $1$, et $J^2=0$ est de rang $0$. Par Q5, **$J$ n'appartient à aucun groupe multiplicatif de matrices**.

> [!PIEGE]
> La singularité ordinaire ne suffit pas à exclure une matrice de tous les groupes multiplicatifs. Par exemple, le groupe à un seul élément formé d’un projecteur non nul a ce projecteur pour neutre.

### Q7

> [!INDICATION]
> Testez l’inverse multiplicatif fourni par la partie précédente.

> [!INDICATION]
> Dans le sens réciproque, interprétez $A^2X=A$ comme une inclusion entre images.

#### Solution

**I.3.c.** Par Q5, les cinq propriétés reviennent à dire que $A$ appartient à un groupe $\mathcal G$ : supposons-le et prenons $X=A'$. Les deux produits $AX$ et $XA$ valent $E$.

Par associativité et par la propriété du neutre, on obtient $X^2A=XE$, puis $X^2A=X$. De même, $A^2X=AE$ donne $A^2X=A$.

Réciproquement, si $X$ satisfait les trois identités, $A^2X=A$ donne $\operatorname{Im}A\subset\operatorname{Im}A^2$. L'autre inclusion est immédiate. Q5 donne alors **les cinq propriétés**.

### Q8

> [!INDICATION]
> Comparez l’action de deux candidats sur $\ker A$ puis sur $\operatorname{Im}A$.

> [!INDICATION]
> Sur le noyau, utilisez l’identité où apparaît $X^2$. Sur l’image, représentez un vecteur sous la forme $Av$ et exploitez la commutation.

#### Solution

**I.3.d.** La relation $X^2A=X$ impose que $X$ s'annule sur $\ker A$. De plus, la commutation avec $A$ implique que $X$ préserve $\operatorname{Im}A$.

Si $u=Av$ appartient à cette image, on a

$$AXu=A^2Xv$$

Or $A^2Xv=Av$, par hypothèse. Comme $A$ est injective sur $\operatorname{Im}A$ (car $\operatorname{Im}A\cap\ker A=\{0\}$ par (v)), $Xu$ est l'unique antécédent de $u$ dans $\operatorname{Im}A$ : la restriction de $X$ à $\operatorname{Im}A$ est donc l'inverse de la restriction de $A$ à ce sous-espace. **Ces deux restrictions déterminent $X$ sur la somme directe $\operatorname{Im}A\oplus\ker A$.**

> [!METHODE]
> Une identité sur le noyau et une identité sur l’image donnent une unicité globale dès que ces espaces sont supplémentaires. Sur l’image, le bon objet à inverser est la restriction de $A$.

### Q9

> [!INDICATION]
> Identifiez la matrice qui satisfait les trois équations dans le groupe et utilisez le résultat d’unicité sur les matrices ambiantes.

#### Solution

**I.3.e.** L'inverse $A'$ vérifie les trois identités de Q7. L'unicité de Q8 donne $A'=X$. Dans la même base que celle de Q4, la matrice de $A'$ est

$$\boxed{\begin{pmatrix}A_1^{-1}&0\\0&0\end{pmatrix}}$$

Pour $r=n$, cette formule donne $A'=A^{-1}$. **L'inverse $A'$ est indépendant du groupe contenant $A$.**

### Q10

> [!INDICATION]
> Lisez l’image de $B$ dans sa forme par blocs avant d’écrire des équations pour $B'$.

> [!INDICATION]
> L’identité $B^2B'=B$ permet de calculer les blocs recherchés à partir d’une matrice carrée inversible.

#### Solution

**I.4.a.** L'image de $B$ est $U=\mathbb R^r\times\{0\}$, car $B_1$ est inversible. La restriction de $B$ à cet espace a pour matrice $B_1$, donc $\operatorname{Im}B^2=U$.

Par Q5, $B$ appartient à un groupe multiplicatif. Par Q8 et Q9, $B'$ agit par $B_1^{-1}$ sur $U$ et a son image dans ce même espace. Il est donc de la forme cherchée, avec $C_1=B_1^{-1}$. Le bloc supérieur droit de $B^2B'=B$ donne

$$B_1^2 C_2=B_2$$

Ainsi,

$$\boxed{B'=\begin{pmatrix}B_1^{-1}&B_1^{-2}B_2\\0&0\end{pmatrix}}$$

> [!METHODE]
> La forme triangulaire suffit pour le calcul. L’image est déjà un espace de coordonnées. La connaissance de cette image impose la ligne inférieure de blocs de l’inverse, puis l’équation matricielle se résout sur la ligne supérieure.

### Q11

> [!INDICATION]
> Repérez deux colonnes indépendantes de $A$, puis cherchez une base simple de leur espace engendré. Complétez-la en une base de $\mathbb R^3$.

> [!INDICATION]
> Exprimez les images des trois vecteurs de cette base dans cette même base, puis utilisez Q10 et revenez aux coordonnées canoniques.

#### Solution

**I.4.b.** La matrice de l'énoncé est

$$A=\begin{pmatrix}1&2&1\\2&4&2\\1&0&0\end{pmatrix}$$

Posons $u=(1,2,0)$ et $v=(0,0,1)$. Les trois colonnes de la matrice sont $u+v$, $2u$ et $u$. Son image a donc pour base $(u,v)$.

On complète cette base par $w=(0,1,0)$. Les relations $Au=5u+v$, $Av=u$ et $Aw=2u$ donnent pour blocs

$$B_1=\begin{pmatrix}5&1\\1&0\end{pmatrix}$$

$$B_2=\begin{pmatrix}2\\0\end{pmatrix}$$

Le bloc $B_1$ est inversible. D'après Q10, la matrice de $A'$ dans la base $(u,v,w)$ est

$$\begin{pmatrix}0&1&2\\1&-5&-10\\0&0&0\end{pmatrix}$$

Un vecteur de coordonnées canoniques $(x,y,z)$ a pour coordonnées $(x,z,y-2x)$ dans cette base. En appliquant la matrice précédente et en revenant aux coordonnées canoniques, on obtient

$$\boxed{A'=\begin{pmatrix}-4&2&1\\-8&4&2\\21&-10&-5\end{pmatrix}}$$

On peut déjà obtenir une expression polynomiale de cet inverse. Le polynôme caractéristique du bloc $B_1$ est $\xi^2-5\xi-1$. Par Cayley-Hamilton, $B_1^2-5B_1=I_2$. Sur $\operatorname{Im}A$, la matrice $A^2-5A$ agit donc par l’identité. Sur $\ker A$, elle est nulle.

C’est le projecteur $E$ associé à cette somme directe. Sur l’image, l’inverse est donné par $B_1-5I_2$, en multipliant l’identité de Cayley-Hamilton par $B_1^{-1}$. Ainsi $A'=A-5E$, d’où une vérification supplémentaire du calcul dans la base canonique.

$$A'=26A-5A^2$$

## Partie II

**Rappel de cours.** Lorsqu’un endomorphisme préserve deux sous-espaces supplémentaires, sa matrice dans une base adaptée est diagonale par blocs. Les puissances et l’évaluation d’un polynôme s’effectuent alors bloc par bloc. Dans cette partie, on commence par les cas où il n’y a qu’une sorte de bloc, puis on traite la coexistence d’un bloc inversible et d’un bloc nilpotent.

**Rappel sur les polynômes.** Deux polynômes premiers entre eux vérifient une identité de Bézout. Pour trouver les coefficients de cette identité, on peut employer l’algorithme d’Euclide ou résoudre une congruence en identifiant les coefficients. Le théorème de Cayley-Hamilton permet ensuite d’évaluer la congruence sur une matrice.

On fixe $A\in\mathcal M_n(\mathbb R)$ et on cherche une matrice $X$ satisfaisant les trois conditions suivantes, avec un entier $i\geq 0$ pour la dernière.

$$AX=XA$$

$$X^2A=X$$

$$A^{i+1}X=A^i$$

### Q12

> [!INDICATION]
> Comparez les expressions pour deux exposants consécutifs en faisant apparaître $X^2A$.

#### Solution

**II.1.a.** Pour $\ell=0$, l’identité cherchée est immédiate. Si $X^{\ell+1}A^\ell=X$, on multiplie cette égalité à gauche par $X$ et à droite par $A$. On obtient $X^{\ell+2}A^{\ell+1}=X^2A$, qui vaut $X$ par hypothèse.

La récurrence donne, pour tout $\ell\geq 0$,

$$\boxed{X^{\ell+1}A^\ell=X}$$

### Q13

> [!INDICATION]
> Relevez les deux identités à un exposant commun, puis simplifiez le produit proposé dans les deux ordres.

> [!INDICATION]
> Repérez le projecteur associé à $X$ au sein du facteur $X^{m+1}A^{m+1}$. Choisissez un exposant qui permette d’identifier ce facteur à la première puissance du projecteur.

#### Solution

**II.1.b.** Soit $m\geq\max(i,j)$. En multipliant $A^{j+1}Y=A^j$ par $A^{m-j}$, on obtient $A^{m+1}Y=A^m$. Par commutation, le produit $YA^{m+1}$ vaut aussi $A^m$. Ainsi,

$$X^{m+1}A^{m+1}Y=X^{m+1}A^m$$

$$YA^{m+1}X^{m+1}=A^mX^{m+1}$$

Les deux membres de droite valent $X$ d’après Q12 et la commutation de $A$ avec $X$. Comme $A^{m+1}$ commute avec les deux autres facteurs, toutes les permutations du produit ont la même valeur.

En multipliant l’identité de Q12 à droite par $A$, on obtient $X^{m+1}A^{m+1}=XA$. Le produit dans l’ordre inversé s’écrit alors $YAX$, d’où $X=YAX$.

En échangeant les rôles de $X$ et de $Y$, le produit dans l’ordre direct donne $Y=YAX$. Ainsi **$X=Y$**.

L’identité de Q12 utilisée après multiplication par $A$ revient à dire que toutes les puissances strictement positives de $XA$ valent $XA$. On peut aussi le constater par $(XA)^2=X^2A^2$ et $X^2A=X$. C’est le même mécanisme d’idempotence que dans la partie I.

> [!PIEGE]
> La commutation avec $A$ est donnée pour chacun des deux candidats. Pour inverser l’ordre du produit demandé, faites d’abord glisser les puissances de $A$ vers $Y$. La commutation de $X$ avec $Y$ n'est pas utilisée : seule compte l'égalité des deux ordres du produit.

### Q14

> [!INDICATION]
> Dans le premier cas, utilisez l’inversibilité ordinaire. Dans le second, comparez les identités demandées à celles de la partie I en choisissant l’exposant le plus petit qui convienne.

#### Solution

**II.1.c.** Si $\operatorname{Im}A=\mathbb R^n$, la matrice est inversible. Son inverse $A^{-1}$ vérifie les trois conditions avec $i=0$. Ainsi **$X=A^{-1}$**.

Si $\operatorname{Im}A=\operatorname{Im}A^2\ne\{0\}$, la partie I donne l’inverse de groupe $A'$. D’après Q7 et Q9, il commute avec $A$, satisfait $(A')^2A=A'$ et vérifie $A^2A'=A$. Il convient donc avec $i=1$.

Dans ce cas, **$X=A'$**.

### Q15

> [!INDICATION]
> Choisissez dans l’identité de Q12 un exposant auquel la puissance de $A$ s’annule. Vérifiez aussi l’existence.

#### Solution

**II.1.d.** Si $A$ est nilpotente, il existe un entier $d\geq 1$ tel que $A^d=0$. L’identité de Q12 au rang $d$ impose $X=0$.

Réciproquement, la matrice nulle vérifie les deux premières conditions ainsi que la troisième avec $i=d$. **On obtient $X=0$.**

> [!PIEGE]
> L’identité imposée à l’exposant $i$ peut devenir triviale pour une matrice nilpotente. Dans ce cas, c’est l’identité valable pour tous les exposants en Q12 qui force le candidat à s’annuler.

### Q16

> [!INDICATION]
> Suivez les dimensions des images successives. Expliquez pourquoi une égalité à un rang se propage aux rangs suivants.

> [!INDICATION]
> Pour tester l’intersection de l’image et du noyau stabilisés, étudiez la restriction de $A^k$ à son image.

#### Solution

**II.2.a.** Jusqu’à la fin de cette partie, $A$ est singulière et non nilpotente. Les images des puissances de $A$ forment une suite décroissante de sous-espaces dont les dimensions se stabilisent. Soit $k$ le premier indice tel que $\operatorname{Im}A^{k+1}=\operatorname{Im}A^k$. En appliquant $A$ aux deux membres, l’égalité se propage à toutes les puissances suivantes.

Posons $U=\operatorname{Im}A^k$ et $W=\ker A^k$. La restriction de $A$ à $U$ est surjective de $U$ dans lui-même et donc bijective.

La restriction de $A^k$ à $U$ est également bijective, ce qui donne $U\cap W=\{0\}$. D’après le théorème du rang, les dimensions de $U$ et de $W$ ont pour somme $n$. Ainsi,

$$\boxed{\mathbb R^n=\operatorname{Im}A^k\oplus\ker A^k}$$

De plus, chaque inclusion stricte avant le premier indice stable fait perdre au moins une dimension. Entre $\operatorname{Im}A^0=\mathbb R^n$ et l’image stabilisée de dimension $s$, cela donne $k\leq n-s$. Cette borne explique pourquoi l’exposant $n-s$ peut servir au calcul de Q22.

> [!METHODE]
> Une suite décroissante de sous-espaces de dimension finie se stabilise parce que toute inclusion stricte diminue la dimension. Pour les images successives d’une même matrice, dès qu’une égalité apparaît, l’application de $A$ la transmet au rang suivant.

### Q17

> [!INDICATION]
> Dans cette décomposition, examinez l’action de $A$ sur chacun des sous-espaces.

> [!INDICATION]
> Dans une base adaptée, isolez successivement les deux blocs et multipliez les deux matrices ainsi obtenues.

#### Solution

**II.2.b.** Posons $s=\dim U$. Si $s=0$, alors $A^k=0$, ce qui donnerait une matrice nilpotente. Si $s=n$, alors $A^k$ serait inversible.

Comme $k\geq 1$ en raison de la singularité de $A$, cela rendrait $A$ inversible. On a donc $1\leq s\leq n-1$.

Les sous-espaces $U$ et $W$ sont stables par $A$. Pour $W$, cela résulte de la commutation de $A$ avec $A^k$.

On note $R$ la matrice dont les colonnes forment une base de $U$ suivie d’une base de $W$. Dans cette base,

$$R^{-1}AR=\begin{pmatrix}C_1&0\\0&N_1\end{pmatrix}$$

Le bloc $C_1$ est inversible par Q16. On a $N_1^k=0$ puisque $A^k$ s’annule sur $W$. Avec les matrices de l’énoncé,

$$C=R\begin{pmatrix}C_1&0\\0&0\end{pmatrix}R^{-1}$$

$$N=R\begin{pmatrix}0&0\\0&N_1\end{pmatrix}R^{-1}$$

La multiplication des blocs donne $CN=0$ et $NC=0$. Leur addition donne $A=C+N$. Comme $C_1$ et son carré sont inversibles, les images de $C$ et de $C^2$ coïncident.

Elles valent $U$.

### Q18

> [!INDICATION]
> Cherchez le candidat dont l’action sur chaque bloc permet de vérifier immédiatement la commutation et l’équation avec les puissances d’exposants $k$ et $k+1$.

> [!INDICATION]
> Comparez ce candidat à l’inverse que l’on obtiendrait en appliquant la partie I à la composante $C$.

#### Solution

**II.2.c.** La matrice $C$ a un inverse de groupe $C'$ d’après la partie I et Q17. Q9 donne

$$C'=R\begin{pmatrix}C_1^{-1}&0\\0&0\end{pmatrix}R^{-1}$$

La multiplication par blocs donne $AC'=C'A$ et $(C')^2A=C'$. Les matrices $A^{k+1}C'$ et $A^k$ ont le même bloc $C_1^k$ sur l’image stabilisée. Elles s’annulent toutes deux sur le noyau stabilisé : $A^k$ parce que $N_1^k=0$, et $A^{k+1}C'$ parce que $C'$ s’annule sur ce noyau.

Ainsi $C'$ vérifie la dernière condition avec $i=k$. Par unicité, la matrice $X$ de la partie II vaut $C'$ ; on la note $A''$ :

$$\boxed{A''=C'}$$

### Q19

> [!INDICATION]
> Comparez d’abord le spectre des deux blocs sur les sous-espaces stabilisés.

> [!INDICATION]
> Pour les valeurs propres non nulles, mettez en relation les équations propres d’une matrice inversible et de son inverse.

#### Solution

**II.2.d.** Les valeurs propres de $A$ sont celles de $C_1$ auxquelles s’ajoute zéro avec multiplicité $n-s$.

Celles de $A''$ sont celles de $C_1^{-1}$ auxquelles s’ajoute zéro avec la même multiplicité. **Les valeurs propres non nulles de $A''$ sont les inverses de celles de $A$.** Les multiplicités algébriques sont conservées car, pour $t\ne 0$,

$$\det(tI_s-C_1^{-1})=(-1)^s t^s\det(C_1)^{-1}\det(t^{-1}I_s-C_1)$$

Cette identité vaut pour tout $t\in\mathbb C$ non nul, valeurs propres complexes comprises.

> [!PIEGE]
> Traitez la valeur propre zéro séparément. Elle a la même multiplicité algébrique, car les blocs sur le noyau stabilisé ont le même polynôme caractéristique. La comparaison ne suppose aucune diagonalisation.

### Q20

> [!INDICATION]
> Évaluez un polynôme sur la matrice diagonale par blocs fournie par Q17, en tenant compte du terme constant.

#### Solution

**II.3.a.** L’évaluation polynomiale commute à la similitude et s’effectue bloc par bloc sur une matrice diagonale par blocs. Ainsi, $p(A)=A''$ équivaut aux deux conditions suivantes.

$$\boxed{p(C_1)=C_1^{-1}}$$

$$\boxed{p(N_1)=0}$$

Le terme constant de $p$ est nul : en écrivant $p(\xi)=p(0)+\xi q(\xi)$, $p(N_1)=0$ donne $p(0)I=-N_1q(N_1)$, matrice nilpotente, donc $p(0)=0$. Dans l’argument de Q21, la divisibilité par $\xi^k$ est un moyen suffisant d’obtenir zéro sur le bloc nilpotent.

### Q21

> [!INDICATION]
> Cherchez ce que l’inversibilité de $C_1$ impose à la valeur de $q_1$ en zéro.

> [!INDICATION]
> Évaluez l’identité de Bézout sur $C_1$. Pour que le polynôme recherché s’annule sur $N_1$, utilisez la puissance de l’indéterminée que cette matrice annule.

#### Solution

**II.3.b.** Le polynôme caractéristique $q_1$ de $C_1$ a un terme constant non nul puisque $C_1$ est inversible. Les polynômes $q_1$ et $\xi^{k+1}$ sont donc premiers entre eux.

Il existe des polynômes réels $u$ et $v$ tels que

$$u(\xi)q_1(\xi)+v(\xi)\xi^{k+1}=1$$

Le théorème de Cayley-Hamilton donne $q_1(C_1)=0$. En évaluant l’identité de Bézout en $C_1$ puis en multipliant par $C_1^{-1}$, on obtient $v(C_1)C_1^k=C_1^{-1}$. Comme $N_1^k=0$, le polynôme suivant vérifie aussi la condition sur le bloc nilpotent et convient par Q20.

$$\boxed{p(\xi)=\xi^k v(\xi)}$$

> [!METHODE]
> Le polynôme est soumis à deux contraintes. Sa divisibilité par une puissance suffisante de l’indéterminée annule le bloc nilpotent. La congruence de son produit avec l’indéterminée, modulo $q_1$, impose l’inversion sur l’autre bloc. L’identité de Bézout permet de satisfaire ces deux contraintes à la fois.

### Q22

> [!INDICATION]
> Développez le déterminant en exploitant la forme par blocs. Dans l’exemple, les deux premières lignes rendent le début du calcul particulièrement court.

> [!INDICATION]
> Une congruence modulo le carré d’un facteur linéaire équivaut à deux conditions scalaires. Pensez à la valeur et à la dérivée au point correspondant.

#### Solution

**II.3.c.** Le polynôme caractéristique de la matrice nilpotente $N_1$ est $\xi^{n-s}$. La forme diagonale par blocs donne donc

$$\boxed{q(\xi)=\xi^{n-s}q_1(\xi)}$$

On calcule $q$ et on en retire la puissance maximale de $\xi$ qui le divise, ce qui donne $q_1$. On détermine $k$ en trouvant le premier indice où deux puissances successives de $A$ ont même rang.

Pour le calcul de $A''$, on peut aussi employer l’exposant $n-s$, puisque Cayley-Hamilton donne $N_1^{n-s}=0$. L’algorithme d’Euclide étendu fournit ensuite $v$ dans l’identité de Q21 avec l’exposant choisi, puis on évalue le polynôme $p$ en $A$.

La matrice donnée est

$$A=\begin{pmatrix}0&0&0&0\\1&0&0&0\\0&1&0&-1\\0&0&1&2\end{pmatrix}$$

En développant le déterminant caractéristique suivant les deux premières lignes successives, on trouve

$$q(\xi)=\xi^2(\xi-1)^2$$

On a $q_1(\xi)=(\xi-1)^2$ et $n-s=2$. On emploie donc l’exposant $2$. Modulo $(\xi-1)^2$, le développement autour de $1$ donne $\xi^3\equiv 1+3(\xi-1)$.

Son inverse modulo $(\xi-1)^2$ est $v(\xi)=1-3(\xi-1)$. Le polynôme de Q21 est alors

$$p(\xi)=4\xi^2-3\xi^3$$

Les produits matriciels donnent

$$A^2=\begin{pmatrix}0&0&0&0\\0&0&0&0\\1&0&-1&-2\\0&1&2&3\end{pmatrix}$$

$$A^3=\begin{pmatrix}0&0&0&0\\0&0&0&0\\0&-1&-2&-3\\1&2&3&4\end{pmatrix}$$

On en déduit

$$\boxed{A''=\begin{pmatrix}0&0&0&0\\0&0&0&0\\4&3&2&1\\-3&-2&-1&0\end{pmatrix}}$$

Pour $v(\xi)=4-3\xi$, le produit $\xi^3v(\xi)$ vaut un au point $\xi=1$. Sa dérivée s’y annule. C’est une vérification scalaire de la congruence modulo $(\xi-1)^2$. L’évaluation matricielle se vérifie aussi directement sur la décomposition de Q17.

En effet, les colonnes de $A^2$ engendrent $\operatorname{Vect}(e_3,e_4)$, et $A$ y a pour matrice

$$\begin{pmatrix}0&-1\\1&2\end{pmatrix}$$

Sur ce sous-espace, les deux dernières colonnes du résultat représentent bien l’inverse de ce bloc. Les deux premières décrivent son action sur les projections de $e_1$ et $e_2$ parallèlement au noyau stabilisé.

## Partie III

**Rappel de cours.** Pour une matrice constante $D$, la série exponentielle définit une matrice $e^{tD}$ qui commute avec $D$. Sa dérivée est $De^{tD}$ et son inverse est $e^{-tD}$. Dans le système différentiel de l’énoncé, la matrice $L$ est singulière. La réduction par blocs permet de déterminer sur quel sous-espace appliquer ce rappel et quelles conditions initiales sont compatibles avec l’équation.

On étudie l’équation $\mathcal E$ pour une fonction dérivable $x\colon\mathbb R\to\mathbb R^n$. Les matrices $L$ et $M$ sont constantes et la première est singulière.

$$Lx'+Mx=0$$

### Q23

> [!INDICATION]
> Multipliez l’équation par une matrice qui permet d’isoler $x$ en fonction de $x'$.

> [!INDICATION]
> Appliquez la décomposition de la partie II à la matrice qui multiplie $x'$ et examinez aussi le cas où cette matrice est nilpotente.

#### Solution

**III.1.a.** Supposons $M$ inversible et posons $A=-M^{-1}L$. L’équation $\mathcal E$ équivaut à $x=Ax'$. Comme $L$ est singulière, $A$ l’est aussi.

Si $A$ est nilpotente, on prend $R=I_n$ et $N_1=A$. On obtient le cas (i) de l’énoncé.

$$y=N_1y'$$

Sinon, Q17 donne une matrice $R$ telle que

$$R^{-1}AR=\begin{pmatrix}C_1&0\\0&N_1\end{pmatrix}$$

Le bloc $C_1$ est inversible et $N_1$ est nilpotente. La matrice $R$ est constante. Ainsi le changement $x=Ry$ donne $x'=Ry'$.

Par substitution dans les deux sens, $x$ résout $\mathcal E$ si et seulement si $y=R^{-1}x$ résout l’équation du cas (ii).

$$y=\begin{pmatrix}C_1&0\\0&N_1\end{pmatrix}y'$$

> [!PIEGE]
> Le signe de la matrice réduite vient de $Mx=-Lx'$. Le vérifier avant la réduction évite de changer le signe de la matrice dans l’exponentielle.

### Q24

> [!INDICATION]
> Multipliez l’équation par les puissances de $N_1$, en partant d’un exposant où la puissance est nulle.

> [!INDICATION]
> Pour une puissance donnée, dérivez la fonction obtenue en appliquant une matrice constante à $y$. Remontez jusqu’à la puissance zéro.

#### Solution

**III.1.b.** Dans le cas (i), soit $h\geq 1$ tel que $N_1^h=0$. Pour tout entier $j\geq 0$, l’équation de $y$ donne

$$N_1^j y=(N_1^{j+1}y)'$$

La fonction $N_1^hy$ est identiquement nulle. En descendant de $j=h-1$ jusqu’à zéro, on obtient $y=0$, donc $x=0$. **La solution nulle, qui vérifie l’équation, est l’unique solution du cas (i).**

> [!METHODE]
> La descente ne demande que la dérivabilité de $y$. À chaque étape, on dérive une fonction vectorielle, $N_1^{j+1}y$, déjà reconnue identiquement nulle (au départ, $N_1^hy=0$).

### Q25

> [!INDICATION]
> Séparez les deux composantes de $y$ et réutilisez Q24 sur le bloc nilpotent.

> [!INDICATION]
> Sur le bloc restant, isolez la dérivée, puis comparez la matrice obtenue à l’action de $A''$ en base adaptée.

#### Solution

**III.1.c.** Dans le cas (ii), écrivons $y=(u,v)$ selon les deux blocs. On a $v=N_1v'$ et donc $v=0$ par Q24. L’autre composante vérifie $u'=C_1^{-1}u$. Les données initiales admissibles sont donc les vecteurs du sous-espace

$$U=R(\mathbb R^s\times\{0\})$$

Il s’agit de l’image stabilisée $\operatorname{Im}A^k$. Dans la base adaptée, la matrice $A''$ a pour blocs diagonaux $C_1^{-1}$ et le bloc nul. Si $a\in U$, la fonction suivante vérifie $x(0)=a$.

$$\boxed{x(t)=\exp(tA'')a}$$

En effet, ses composantes en base adaptée sont $\exp(tC_1^{-1})u_0$ et $0$, où $(u_0,0)=R^{-1}a$. Elles satisfont les deux équations du cas (ii), donc $x$ est solution de $\mathcal E$.

Une vérification directe est aussi possible. Le produit $AA''$ est le projecteur sur $U$ parallèlement à $W$, par multiplication des blocs de Q17 et Q18. Pour $a\in U$, la trajectoire $x(t)=e^{tA''}a$ reste dans ce sous-espace et vérifie $x'=A''x$.

On obtient alors $Ax'=x$, qui est l’équation à résoudre.

> [!PIEGE]
> On peut calculer l’exponentielle sur tout $\mathbb R^n$. Pour que sa trajectoire résolve le système du sujet, la donnée initiale doit satisfaire la contrainte issue du bloc nilpotent. Vérifiez l’équation différentielle et la condition initiale sur les deux composantes.

### Q26

> [!INDICATION]
> Pour le bloc inversible, dérivez le produit de la solution par l’exponentielle de la matrice opposée. Pour l’autre bloc, retrouvez la contrainte de Q24.

#### Solution

**III.1.d.** Dans le cas (i), la seule solution est nulle. Dans le cas (ii), toute solution vérifie $x'=A''x$ d’après les équations par blocs de Q25. En dérivant $\exp(-tA'')x(t)$, on trouve zéro. Ce produit est constant et vaut $x(0)$, qui détermine $x$ sur $\mathbb R$. **La solution du problème de Cauchy est unique dès qu’elle existe.**

### Q27

> [!INDICATION]
> Essayez de multiplier une nouvelle inconnue par une exponentielle scalaire. Calculez la dérivée du produit et regroupez les termes qui ne contiennent pas la dérivée de cette nouvelle inconnue.

#### Solution

**III.2.** Soit $\alpha\in\mathbb R$ tel que $\alpha L+M$ soit inversible. Posons $x(t)=e^{\alpha t}z(t)$. La dérivation du produit donne

$$Lx'+Mx=e^{\alpha t}\bigl(Lz'+(\alpha L+M)z\bigr)$$

Le facteur exponentiel est partout non nul. On applique donc Q23 à Q26 à l’équation en $z$, dont la matrice sans dérivée est $\alpha L+M$. La donnée initiale à l’instant zéro est conservée puisque $x(0)=z(0)$.

Plus explicitement, on applique Q23 à $B=-(\alpha L+M)^{-1}L$. Si $B$ est nilpotente, seule la donnée nulle est admissible. Sinon, on prend $a$ dans l’image stabilisée de $B$. Après résolution pour $z$, on retrouve dans ce second cas

$$x(t)=e^{\alpha t}\exp(tB'')a$$

### Q28

> [!INDICATION]
> Insérez d’abord un seul terme exponentiel dans l’équation et déterminez la condition sur son coefficient vectoriel.

> [!INDICATION]
> Choisissez un vecteur non nul pour chaque terme, puis exploitez le fait qu’il y en a plus que la dimension de l’espace. Utilisez la distinction des exposants pour vérifier que la solution obtenue est non nulle.

#### Solution

**III.3.a.** Pour $x(t)=\sum_{i=0}^n e^{\alpha_i t}x_i$, la substitution donne

$$Lx'+Mx=\sum_{i=0}^{n} e^{\alpha_i t}(\alpha_i L+M)x_i$$

Les exponentielles d’exposants réels distincts sont indépendantes, même avec des coefficients vectoriels. Dans une relation nulle, on divise par l’exponentielle de plus grand exposant et on laisse $t$ tendre vers $+\infty$. Le coefficient correspondant est nul et on recommence avec les autres. Une somme de cette forme résout donc l’équation si et seulement si $x_i\in\ker(\alpha_i L+M)$ pour chaque indice. La valeur initiale nulle équivaut à

$$\sum_{i=0}^n x_i=0$$

Pour chaque $i$, prenons $v_i\ne 0$ dans $\ker(\alpha_i L+M)$. Ces $n+1$ vecteurs de $\mathbb R^n$ sont liés. Il existe donc une relation $\sum_{i=0}^n c_i v_i=0$ avec des coefficients non tous nuls.

Le choix $x_i=c_i v_i$ satisfait les conditions. L’indépendance des exponentielles garantit que la solution obtenue est non identiquement nulle, puisque l’un des $x_i$ est non nul. La solution nulle convient aussi. **Le problème de Cauchy admet donc plusieurs solutions.**

> [!PIEGE]
> La dépendance linéaire porte sur les vecteurs coefficients dans $\mathbb R^n$ à l’instant initial. L’indépendance porte sur les fonctions exponentielles de $t$. Les deux propriétés permettent respectivement d’annuler la solution en zéro et de garantir qu’elle prend ailleurs une valeur non nulle.

### Q29

> [!INDICATION]
> Comparez la conclusion de Q28 au résultat d’unicité si une combinaison $\alpha L+M$ était inversible.

> [!INDICATION]
> Pour la preuve directe, considérez le déterminant comme un polynôme en $\alpha$ et comparez son degré au nombre de racines données.

#### Solution

**III.3.b.** Si une matrice $\alpha L+M$ était inversible, Q27 donnerait l’unicité pour la donnée $(0,0)$ dans le cas où $M$ est singulière. Si $M$ est inversible, Q26 donne directement cette unicité. Cela contredit Q28. **Aucun réel $\alpha$ ne rend $\alpha L+M$ inversible.**

La réponse à la seconde question est oui : on peut aussi le démontrer algébriquement, sans faire intervenir $\mathcal E$. Par multilinéarité du déterminant en ses colonnes, $\det(\xi L+M)$ est un polynôme en $\xi$ de degré au plus $n$. Comme il a $n+1$ racines distinctes, il est identiquement nul.

> [!METHODE]
> La preuve différentielle s’appuie sur le contraste entre unicité et non-unicité du problème de Cauchy. La preuve algébrique est un argument de degré. Le nombre de valeurs testées suffit à déterminer que le déterminant est identiquement nul.

## Bilan

- **Matrices d’un groupe multiplicatif.** Commencer par le projecteur neutre et choisir une seule base adaptée pour tout le groupe. Pour reconnaître un élément possible, examiner le rang de son carré ou l’action de sa restriction à son image.
- **Matrices singulières et puissances.** Chercher la première stabilisation des images. Retenir que l’on inverse la restriction sur l’image stabilisée et que l’on met zéro sur le noyau stabilisé. Le calcul polynomial offre une deuxième voie lorsque le polynôme caractéristique se factorise facilement.
- **Systèmes différentiels.** Chercher les conditions de compatibilité sur la donnée initiale avant d’écrire l’exponentielle. Reconnaître le changement $x(t)=e^{\alpha t}z(t)$ lorsque le coefficient de l’inconnue devient inversible après ajout d’un multiple du coefficient de la dérivée.
- **À retravailler.** Q5 pour passer d’égalités de rang à une somme directe, Q13 pour manier les produits avec des hypothèses de commutation précises, Q22 pour calculer un inverse par des congruences et Q28 pour combiner dépendance vectorielle et indépendance de fonctions.

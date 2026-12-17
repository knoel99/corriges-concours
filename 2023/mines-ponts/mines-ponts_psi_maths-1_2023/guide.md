# Mines-Ponts PSI — Maths 1 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3d0c1a959bc70ccde5f8cd89521b8a2712dba399#diff-5a27870a32723b78304c5170cc7193ba31211bb25426a0915ff015e9da0d05fe) |

## Présentation du sujet

Comment appliquer une inégalité de convexité à des matrices dont on ne connaît pas les coefficients ? Pour une matrice symétrique, le théorème spectral ramène la question à ses valeurs propres. Pour une paire de matrices, le choix d’une même transformation pour les deux est le point décisif du problème.

- **Q1 à Q4** : caractériser la positivité, construire une racine carrée et passer de la convexité à deux points à l’inégalité de Jensen pondérée.
- **Q5 à Q7** : comparer trace et déterminant, puis mesurer l’écart entre les deux membres à l’aide de la norme donnée par l’énoncé.
- **Q8 à Q12** : réduire une paire de formes quadratiques et montrer la concavité du logarithme du déterminant.
- **Q13 et Q14** : étudier $\det(I_n+tA)$ et comparer son logarithme à une fonction affine.
- **Q15 à Q24** : perturber $A$ dans une direction symétrique $M$, calculer deux dérivées et déterminer de quel côté de sa tangente se trouve la courbe obtenue.

**Gestion des trois heures, sans calculatrice.** Une répartition possible est de consacrer 40 minutes aux deux premières parties, 45 minutes à la troisième, 10 minutes à la quatrième, puis 75 minutes à la dernière, ce qui laisse 10 minutes de relecture. Les Q1 à Q3, Q6, Q9 et Q13 à Q15 sont abordables directement. Les questions qui demandent le plus d’initiative sont les Q8 et Q10 ; même si l’on bloque sur leur démonstration, leurs conclusions peuvent servir pour poursuivre.

## Partie 1 : Questions préliminaires

**Rappel de cours.** Le théorème spectral fournit une base *orthonormée* de vecteurs propres pour toute matrice symétrique réelle. On peut donc calculer dans cette même base les valeurs propres, les produits scalaires et les formes quadratiques.

### Q1
> [!INDICATION]
> Pour obtenir une condition nécessaire, choisir un vecteur test qui simplifie au maximum $SX$.

> [!INDICATION]
> Pour la réciproque, il faut tester tous les vecteurs : exprimer leurs coordonnées dans une base propre orthonormée.

#### Solution

Si $S$ est positive, prenons un vecteur propre non nul $X$ de valeur propre $\lambda$. Le produit $X^\top SX$ vaut $\lambda\|X\|^2$. Le premier nombre est positif ou nul et $\|X\|^2$ est non nul, donc $\lambda\ge 0$. Ceci vaut pour chaque valeur propre.

Réciproquement, écrivons $S=PDP^\top$ avec $P$ orthogonale et $D$ diagonale de coefficients $\lambda_i\ge 0$. Pour un vecteur quelconque $X$, posons $Y=P^\top X$. Alors
$$\begin{aligned}
X^\top SX&=Y^\top DY\\
&=\sum_{i=1}^n\lambda_i y_i^2.
\end{aligned}$$
Chaque terme est positif ou nul. On a donc bien
$$\boxed{S\in S_n^+(\mathbb R)\ \Longleftrightarrow\ \operatorname{Sp}(S)\subset[0,+\infty[.}$$

### Q2
> [!INDICATION]
> Revenir à la définition avec un vecteur test pour la convexité. Pour la question sur les sous-espaces, tester la stabilité par passage à l’opposé.

#### Solution

Soient $S,T$ dans l’un des deux ensembles et soit $t\in[0,1]$. La combinaison $C=(1-t)S+tT$ reste symétrique. Pour $X\ne 0$,
$$X^\top CX=(1-t)X^\top SX+tX^\top TX.$$
Dans le cas positif, les deux termes sont positifs ou nuls. Dans le cas défini positif, les deux formes quadratiques sont strictement positives en $X$ ; au moins un poids est strictement positif puisque la somme des poids vaut $1$. La combinaison reste donc définie positive, y compris aux extrémités du segment.

**Les deux ensembles sont convexes et aucun n’est un sous-espace vectoriel** : ils contiennent $I_n$, mais $-I_n$ a pour valeur propre $-1$.

### Q3
> [!INDICATION]
> Construire la matrice dans une base où $A$ est diagonale. Quel choix faire sur chaque coefficient pour satisfaire aussi la condition de signe ?

#### Solution

Le théorème spectral donne $A=PDP^\top$, où $P$ est orthogonale. Notons $\lambda_i$ les coefficients diagonaux de $D$ : ils sont tous strictement positifs car $A$ est définie positive. La matrice diagonale $R=\operatorname{diag}(\sqrt{\lambda_1},\ldots,\sqrt{\lambda_n})$ vérifie $R^2=D$.

Posons $S=PRP^\top$. Elle est symétrique et ses valeurs propres sont strictement positives. De plus,
$$\begin{aligned}
S^2&=PR(P^\top P)RP^\top\\
&=PDP^\top.
\end{aligned}$$
Ainsi **$S$ est symétrique définie positive et $S^2=A$**.

> [!PIEGE]
> On prend la racine carrée des valeurs propres, non des coefficients de $A$ dans la base de départ. Même une matrice définie positive peut avoir des coefficients hors diagonale négatifs.

### Q4
> [!INDICATION]
> Regrouper les $p-1$ premiers points en un point intermédiaire, pour se ramener à la définition de la convexité à deux points.

> [!INDICATION]
> Pour appliquer la récurrence au premier groupe, normaliser ses poids. Traiter à part le cas où leur somme est nulle.

#### Solution

Pour $p=1$, on a $f(x_1)$ des deux côtés. Supposons l’assertion vraie pour $p-1$ points et considérons $p\ge 2$ points affectés des poids de l’énoncé. Si $\lambda_p=1$, tous les autres poids sont nuls, et il n’y a rien à prouver.

Sinon, posons $s=1-\lambda_p>0$. Les nombres $\mu_i=\lambda_i/s$ pour $i<p$ sont de somme $1$. Le point $y=\sum_{i<p}\mu_i x_i$ appartient à $I$ car un intervalle est convexe. L’hypothèse de récurrence donne
$$f(y)\le\sum_{i<p}\mu_i f(x_i).$$
Or la moyenne initiale s’écrit $sy+\lambda_p x_p$. On applique la convexité à ces deux points :
$$\begin{aligned}
f(sy+\lambda_p x_p)&\le s f(y)+\lambda_p f(x_p)\\
&\le s\sum_{i<p}\mu_i f(x_i)+\lambda_p f(x_p).
\end{aligned}$$
Puisque $s\mu_i=\lambda_i$, on obtient au rang $p$, et donc pour tout entier $p\ge 1$,
$$\boxed{f\left(\sum_{i=1}^p\lambda_i x_i\right)\le\sum_{i=1}^p\lambda_i f(x_i).}$$

**Cas d’égalité pour une fonction strictement convexe.** Si les points de poids strictement positif ne coïncident pas tous, on renumérote les points pour que $x_p$ soit le plus petit de ces points. Alors $0<\lambda_p<1$ et la moyenne $y$ des autres points est strictement supérieure à $x_p$. La première inégalité du calcul est donc stricte. Si tous les points de poids strictement positif coïncident, l’égalité est immédiate.

> [!METHODE]
> Pour une fonction concave, appliquer cette inégalité à son opposé : le sens est alors inversé. C’est la version qui servira pour le logarithme.

## Partie 2 : Une première inégalité de convexité

La trace fournit la somme des valeurs propres, le déterminant leur produit. La norme $\|\cdot\|_2$ choisie dans l’énoncé fera apparaître une troisième quantité : la somme de leurs carrés.

### Q5
> [!INDICATION]
> Traduire d’abord les deux quantités en moyennes des valeurs propres. Quel outil transforme un produit en somme ?

> [!INDICATION]
> Avant d’utiliser un logarithme, distinguer le cas où la matrice est singulière.

#### Solution

Notons $\lambda_i$ les valeurs propres de $M$, comptées avec multiplicité. Elles sont réelles positives ou nulles par la Q1. Si l’une est nulle, $\det M=0$ tandis que $\operatorname{Tr}(M)\ge 0$ : l’inégalité est acquise.

Supposons-les toutes strictement positives et notons $a=\operatorname{Tr}(M)/n$. La dérivée seconde de $-\ln$ est strictement positive sur $]0,+\infty[$. Appliquons la Q4 à cette fonction en prenant les $n$ points $\lambda_i$, tous de poids $1/n$. Il vient
$$-\ln a\le-\frac{1}{n}\sum_{i=1}^n\ln\lambda_i.$$
Après changement de signe puis exponentiation, $a$ est supérieur ou égal à la racine $n$-ième du produit des $\lambda_i$. Autrement dit,
$$\boxed{\frac{\operatorname{Tr}(M)}{n}\ge(\det M)^{1/n}.}$$

**Cas d’égalité.** Si $M$ est singulière et non nulle, l’une au moins des valeurs propres est strictement positive, donc la trace est strictement positive. Si $M$ est inversible, la stricte convexité de $-\ln$ permet d’utiliser le cas d’égalité de la Q4. L’égalité impose donc que toutes les valeurs propres coïncident. Elle caractérise ainsi les matrices $M=cI_n$ avec $c>0$ dans le cadre de cette partie.

### Q6
> [!INDICATION]
> Dans la définition de la norme, simplifier $M^\top M$ en utilisant la symétrie. Prendre ensuite la trace en base propre.

#### Solution

La norme de l’énoncé vérifie $\|M\|_2^2=\operatorname{Tr}(M^\top M)$. Comme $M$ est symétrique, il faut donc calculer la trace de $M^2$. En base propre orthonormée de $M$, cette matrice est diagonale de coefficients $\lambda_1^2,\ldots,\lambda_n^2$. En prenant la racine positive, on obtient
$$\boxed{\|M\|_2=\left(\sum_{i=1}^n\lambda_i^2\right)^{1/2}.}$$
La positivité des valeurs propres n’est pas utilisée ici : on pourra reprendre la formule pour une matrice symétrique dont certaines valeurs propres sont négatives.

> [!PIEGE]
> La norme notée $\|\cdot\|_2$ dans ce sujet est la norme de Frobenius. Ne pas la remplacer par la plus grande valeur absolue des valeurs propres : celle-ci ne représente en général qu’un des termes contribuant à la norme.

### Q7
> [!INDICATION]
> Utiliser les valeurs propres comme variables dans l’inégalité scalaire admise. De quelle matrice les différences qui figurent au carré sont-elles les valeurs propres ?

> [!INDICATION]
> Comparer le plus grand coefficient d’un vecteur à sa norme euclidienne, en vérifiant le sens utile pour un dénominateur.

#### Solution

Posons $d=(\det M)^{1/n}$ et $m=\max_i\lambda_i$. Le choix $x_i=\lambda_i$ est autorisé car les valeurs propres sont positives ou nulles. Leur moyenne géométrique est $d$, si bien que l’inégalité admise s’écrit
$$2m\left(\frac{\operatorname{Tr}(M)}{n}-d\right)\ge\frac{1}{n}\sum_{i=1}^n(\lambda_i-d)^2.$$
Dans une base propre de $M$, soustraire $dI_n$ revient à soustraire $d$ à chaque coefficient diagonal. La somme des carrés est donc $\|M-dI_n\|_2^2$, par la Q6.

La positivité et la non-nullité de $M$ assurent qu’au moins une $\lambda_i$ est strictement positive, donc $m>0$. On peut diviser par $2m$. Enfin $m^2\le\sum_i\lambda_i^2$ : remplacer $m$ par $\|M\|_2$ au dénominateur donne un minorant plus petit, donc encore valable. On a prouvé
$$\boxed{\frac{\operatorname{Tr}(M)}{n}-d\ge\frac{\|M-dI_n\|_2^2}{2n\|M\|_2}.}$$

## Partie 3 : On continue avec de la convexité

La difficulté nouvelle est que $A$ et $B$ n’ont pas nécessairement une base propre commune. La Q8 propose de les transformer par **congruence** plutôt que par similitude. C’est suffisant pour calculer les déterminants des sommes.

### Q8
> [!INDICATION]
> Commencer par la racine carrée définie positive de $A$. Chercher un changement qui transforme la forme associée à $A$ en la forme de matrice $I_n$.

> [!INDICATION]
> Appliquer le même changement à $B$. Exploiter la symétrie de la matrice obtenue et revenir ensuite aux matrices initiales.

#### Solution

Soit $S$ la matrice construite en Q3, avec $S^2=A$. Son inverse existe et est symétrique. Multiplier $A$ à gauche et à droite par $S^{-1}$ donne $I_n$. Faisons la même opération sur $B$ en posant $C=S^{-1}BS^{-1}$. La transposition laisse $C$ inchangée : on peut donc écrire $C=PDP^\top$ avec $P$ orthogonale et $D$ diagonale réelle.

Pour revenir à $B$, on multiplie par $S$ de part et d’autre. Posons alors $Q=SP$, inversible. Les deux identités se vérifient séparément :
$$\begin{aligned}
QDQ^\top&=SCS\\
&=B,\\
QQ^\top&=SPP^\top S\\
&=A.
\end{aligned}$$
Enfin, si $B$ est définie positive, $X^\top CX$ est la valeur de la forme quadratique de $B$ au vecteur $S^{-1}X$. Pour $X\ne 0$, ce vecteur est non nul : $C$ est définie positive. Les éléments diagonaux de $D$, valeurs propres de $C$, sont donc **strictement positifs**.

> [!METHODE]
> Une similitude $PDP^{-1}$ conserve les valeurs propres. Une congruence $QDQ^\top$ transporte une forme quadratique et conserve sa positivité si $Q$ est inversible. Ici $Q$ n’est pas nécessairement orthogonale : les éléments diagonaux de $D$ ne sont pas, en général, les valeurs propres de $B$.

### Q9
> [!INDICATION]
> La fonction est régulière sur toute la droite réelle. Utiliser le critère de la dérivée seconde.

#### Solution

Pour $h(t)=\ln(1+e^t)$, l’argument du logarithme est strictement positif. On dérive :
$$\begin{aligned}
h'(t)&=\frac{e^t}{1+e^t},\\
h''(t)&=\frac{e^t(1+e^t)-e^{2t}}{(1+e^t)^2}\\
&=\frac{e^t}{(1+e^t)^2}.
\end{aligned}$$
Le numérateur et le dénominateur sont strictement positifs. Donc **$h$ est strictement convexe sur $\mathbb R$**.

### Q10
> [!INDICATION]
> Avec la Q8, exprimer $\det A$, $\det B$ et $\det(A+B)$ en faisant apparaître un facteur commun. Que reste-t-il à comparer une fois ce facteur retiré ?

> [!INDICATION]
> Choisir les arguments de la fonction de la Q9 de façon que leurs exponentielles soient les coefficients diagonaux de $D$.

#### Solution

Écrivons $A=QQ^\top$ et $B=QDQ^\top$ comme à la Q8. Notons $d_i>0$ les coefficients diagonaux de $D$. Le déterminant de $A$ est $(\det Q)^2$. Celui de $B$ et celui de $A+B=Q(I_n+D)Q^\top$ comportent le même facteur :
$$\begin{aligned}
\det B&=(\det A)\prod_{i=1}^n d_i,\\
\det(A+B)&=(\det A)\prod_{i=1}^n(1+d_i).
\end{aligned}$$

Pour comparer les produits, posons $u_i=\ln d_i$ et notons $\bar u$ leur moyenne. La Q4 appliquée à $h(t)=\ln(1+e^t)$ donne
$$\ln(1+e^{\bar u})\le\frac{1}{n}\sum_{i=1}^n\ln(1+d_i).$$
L’exponentielle de $\bar u$ est la moyenne géométrique des $d_i$. L’exponentielle du membre de droite est celle des $1+d_i$. Il vient
$$1+\left(\prod_{i=1}^n d_i\right)^{1/n}\le\left(\prod_{i=1}^n(1+d_i)\right)^{1/n}.$$
Multiplions les deux membres par $(\det A)^{1/n}$. Les identités de déterminants donnent exactement
$$\boxed{(\det(A+B))^{1/n}\ge(\det A)^{1/n}+(\det B)^{1/n}.}$$

**Complément.** Comme $h$ est strictement convexe et que tous les poids sont non nuls, le cas d’égalité de la Q4 montre qu’il y a égalité si et seulement si les $u_i$ coïncident. Cela revient à $D=cI_n$ pour un $c>0$, c’est-à-dire à $B=cA$.

### Q11
> [!INDICATION]
> Appliquer la question précédente aux deux termes de la combinaison convexe, en tenant compte de l’effet d’une multiplication par un scalaire sur le déterminant.

> [!INDICATION]
> Il reste à passer d’une moyenne arithmétique pondérée à une moyenne géométrique pondérée. Pour l’extension, regarder d’abord ce que vaut le produit demandé si un déterminant est nul.

#### Solution

Supposons $A,B$ définies positives et $0<t<1$. Les deux matrices $(1-t)A$ et $tB$ sont encore définies positives. La racine $n$-ième du déterminant est homogène de degré un pour les scalaires positifs ; par exemple, $(\det(tB))^{1/n}=t(\det B)^{1/n}$. Notant $u=(\det A)^{1/n}$ et $v=(\det B)^{1/n}$, on déduit de la Q10 :
$$(\det((1-t)A+tB))^{1/n}\ge (1-t)u+tv.$$
Par concavité du logarithme,
$$\ln((1-t)u+tv)\ge(1-t)\ln u+t\ln v.$$
En exponentiant, la moyenne arithmétique du membre de droite de la première inégalité est donc au moins $u^{1-t}v^t$. On conclut en élevant à la puissance $n$ :
$$\boxed{\det((1-t)A+tB)\ge(\det A)^{1-t}(\det B)^t.}$$

Passons à $A,B$ positives. Si elles sont toutes deux inversibles, leurs valeurs propres sont strictement positives, si bien que le résultat précédent s’applique. Si l’une au moins est singulière et que $0<t<1$, le produit des puissances vaut zéro. La combinaison convexe est positive par la Q2, donc son déterminant est positif ou nul. Aux deux extrémités, on lit respectivement l’égalité pour $\det A$ et pour $\det B$, sans faire intervenir de puissance $0^0$.

> [!METHODE]
> Autre passage possible aux matrices positives : ajouter $\varepsilon I_n$ à chacune, appliquer l’inégalité aux matrices devenues définies positives, puis faire tendre $\varepsilon$ vers zéro. À $0<t<1$ fixé, le déterminant et les deux puissances d’exposants strictement positifs sont continus jusque sur le bord.

### Q12
> [!INDICATION]
> Prendre le logarithme de l’inégalité obtenue et comparer son sens avec les définitions de la convexité et de la concavité.

#### Solution

La Q2 garantit que le segment entre $A$ et $B$ reste dans $S_n^{++}(\mathbb R)$. On peut donc prendre le logarithme de son déterminant. Le logarithme étant croissant, la Q11 donne
$$\ln\det((1-t)A+tB)\ge(1-t)\ln\det A+t\ln\det B.$$
L’image d’une combinaison convexe est **au-dessus** de la combinaison des images : **$\ln\circ\det$ est concave sur $S_n^{++}(\mathbb R)$**.

On peut même préciser la stricte concavité. Pour $0<t<1$, l’égalité dans la première étape de la Q11 impose que les matrices soient proportionnelles (cas d’égalité de la Q10). L’égalité dans la seconde impose $u=v$ par stricte concavité de $\ln$. Deux matrices définies positives proportionnelles et de même déterminant sont égales.

> [!PIEGE]
> La concavité porte sur le **logarithme** du déterminant. Sur les matrices $xI_n$ avec $x>0$, le déterminant lui-même vaut $x^n$, qui n’est pas concave pour $n\ge 2$.

## Partie 4 : Encore de la convexité !

On étudie maintenant une fonction d’une seule variable réelle. L’identité est diagonale dans toute base : contrairement au cas de deux matrices quelconques, une base propre de $A$ suffit.

### Q13
> [!INDICATION]
> Appliquer $I_n+tA$ à chacun des vecteurs d’une base propre de $A$. Le raisonnement exige-t-il que $t$ soit positif ?

#### Solution

Si $Av_i=\lambda_i v_i$, alors $(I_n+tA)v_i=(1+t\lambda_i)v_i$. Les $v_i$ peuvent être choisis pour former une base, indépendante de $t$. On en déduit l’expression du déterminant $g(t)=\det(I_n+tA)$ pour tout réel $t$.
$$\boxed{g(t)=\prod_{i=1}^n(1+t\lambda_i).}$$
Ce produit fini de fonctions affines est un polynôme. Son coefficient dominant est le produit des $\lambda_i$, strictement positif. Ainsi $g$ est de degré $n$, et en particulier **de classe $C^\infty$ sur $\mathbb R$**.

### Q14
> [!INDICATION]
> Transformer le produit de la Q13 en une somme. Pour la majorer par une fonction affine, chercher la tangente en zéro de la fonction obtenue.

#### Solution

Pour $t\ge 0$, tous les $1+t\lambda_i$ sont strictement positifs. La fonction $f$ est donc définie et vaut $\sum_i\ln(1+t\lambda_i)$. Ces termes sont aussi définis au voisinage de $0$, et l’on peut dériver :
$$\begin{aligned}
f'(t)&=\sum_{i=1}^n\frac{\lambda_i}{1+t\lambda_i},\\
f''(t)&=-\sum_{i=1}^n\frac{\lambda_i^2}{(1+t\lambda_i)^2}.
\end{aligned}$$
La dérivée seconde est négative sur $[0,+\infty[$. La courbe de cette fonction concave est sous sa tangente en $0$. Or $f(0)=0$ et $f'(0)=\operatorname{Tr}(A)$. On obtient
$$\boxed{\ln\det(I_n+tA)\le t\operatorname{Tr}(A)\qquad(t\ge 0).}$$

**Version courte.** La même comparaison à une tangente s’applique terme à terme : dans $\ln(1+u)\le u$, prendre $u=t\lambda_i$ puis sommer. La régularité de $g$ sur $\mathbb R$ ne signifierait pas, à elle seule, que son logarithme est défini partout.

## Partie 5 : Et pour finir... de la convexité !

Deux questions de domaine doivent être distinguées : un déterminant existe pour toute matrice, mais un inverse ou une puissance réelle du déterminant demande une vérification supplémentaire. Les Q15 et Q16 font cette distinction avant les calculs de dérivées.

### Q15
> [!INDICATION]
> Observer les colonnes de $A+tM$ plutôt que d’essayer de suivre ses valeurs propres en fonction de $t$.

#### Solution

Notons $a_j$ et $m_j$ les colonnes de même indice de $A$ et $M$. La colonne $j$ de $A+tM$ est $a_j+tm_j$. Par multilinéarité, le déterminant se développe en une somme finie : le choix de $k$ colonnes issues de $tM$ fournit un terme constant multiplié par $t^k$. Ainsi **$f_A$ est polynomiale de degré au plus $n$, donc de classe $C^\infty$ sur $\mathbb R$**. L’éventuelle non-inversibilité en certaines valeurs de $t$ n’affecte pas ce raisonnement.

### Q16
> [!INDICATION]
> Il faut un voisinage de zéro qui convienne à tous les vecteurs tests. Chercher une minoration de $X^\top AX$ uniforme pour les vecteurs de norme un.

> [!INDICATION]
> Pour contrôler la perturbation, utiliser la plus grande valeur absolue des valeurs propres de $M$.

#### Solution

Notons $a$ la plus petite valeur propre de $A$ et $m$ le maximum des valeurs absolues des valeurs propres de $M$. Le premier nombre est strictement positif. Pour tout $X$, le calcul de la Q1 dans une base propre orthonormée de $A$ donne $X^\top AX\ge a\|X\|^2$. Le même calcul, cette fois dans une base propre orthonormée de $M$, donne $|X^\top MX|\le m\|X\|^2$. Il n’est pas nécessaire que ces bases coïncident.

Pour tout réel $t$, on dispose donc de la minoration
$$X^\top(A+tM)X\ge(a-|t|m)\|X\|^2.$$
Prenons $\varepsilon_0=a/(1+m)$, choix qui convient aussi lorsque $M=0$. Pour $|t|<\varepsilon_0$, le coefficient $a-|t|m$ est strictement positif. Puisque $A+tM$ est symétrique, on a bien
$$\boxed{A+tM\in S_n^{++}(\mathbb R)\qquad(|t|<\varepsilon_0).}$$
On notera $J=]-\varepsilon_0,\varepsilon_0[$ dans la suite.

> [!PIEGE]
> Pour chaque $X\ne 0$ fixé, la positivité près de $t=0$ découle de la continuité. Cela ne fournit pas encore un même rayon pour tous les $X$. La minoration par un multiple de $\|X\|^2$ donne précisément cette uniformité.

### Q17
> [!INDICATION]
> Ramener le calcul à un déterminant dont la valeur en zéro est celle de l’identité, en factorisant $A$.

> [!INDICATION]
> Dans le développement par multilinéarité des colonnes, quels choix produisent un terme de degré exactement un ?

#### Solution

Commençons par $\det(I_n+tN)$ pour une matrice réelle quelconque $N=(n_{ij})$. La colonne $j$ vaut $e_j+tNe_j$, où $e_j$ est le $j$-ième vecteur de la base canonique. Le terme constant est $1$. Pour obtenir le coefficient de $t$, il faut remplacer une seule colonne $e_j$ par $Ne_j$, les autres restant inchangées.

Or $Ne_j=\sum_k n_{kj}e_k$. Dans le déterminant où seule la colonne $j$ est remplacée, chaque $e_k$ avec $k\ne j$ donne deux colonnes égales. La contribution restante vaut donc $n_{jj}$. En sommant sur $j$, on trouve la trace. Tous les autres termes sont de degré au moins deux :
$$\det(I_n+tN)=1+t\operatorname{Tr}(N)+O(t^2).$$

Comme $A$ est inversible, on peut écrire $A+tM=A(I_n+tA^{-1}M)$. On applique la formule à $N=A^{-1}M$, puis on multiplie par $\det A$. Le reste en $O(t^2)$ est en particulier un $o(t)$ :
$$\boxed{f_A(t)=\det A+\det(A)\operatorname{Tr}(A^{-1}M)t+o(t)\qquad(t\to 0).}$$

> [!METHODE]
> Le calcul au voisinage de l’identité ne fait intervenir aucune symétrie de $N$. C’est important : la symétrie de $A$ et de $M$ n’implique pas celle du produit $A^{-1}M$.

### Q18
> [!INDICATION]
> Déplacer le point de départ du développement de la Q17. Distinguer le paramètre fixé et l’accroissement qui tend vers zéro.

#### Solution

Fixons $t_0\in J$ et posons $C=A+t_0M$. La Q16 assure que $C$ est définie positive, donc qu’elle peut jouer le rôle de $A$ dans la Q17. Lorsque $h$ tend vers zéro,
$$\begin{aligned}
f_A(t_0+h)&=\det(C+hM)\\
&=\det C+h\det(C)\operatorname{Tr}(C^{-1}M)+o(h).
\end{aligned}$$
Le terme constant est $f_A(t_0)$ et le coefficient de $h$ est $f_A'(t_0)$. Le point $t_0$ étant quelconque dans $J$, cela donne
$$\boxed{f_A'(t)=\det(A+tM)\operatorname{Tr}\big((A+tM)^{-1}M\big)\qquad(t\in J).}$$

### Q19
> [!INDICATION]
> Dériver l’identité du produit en conservant l’ordre des facteurs. De quel côté faut-il multiplier par l’inverse pour isoler la dérivée ?

#### Solution

On sait que $\Phi$ est de classe $C^1$ sur $J$. La dérivation du produit $\Phi(t)(A+tM)$ donne
$$\Phi'(t)(A+tM)+\Phi(t)M=0.$$
On multiplie **à droite** par $\Phi(t)$, ce qui donne $\Phi'(t)=-\Phi(t)M\Phi(t)$. En particulier, la valeur en $0$ est $A^{-1}$ pour $\Phi$ et $-A^{-1}MA^{-1}$ pour sa dérivée. Par définition de la dérivabilité,
$$\boxed{\Phi(t)=A^{-1}-tA^{-1}MA^{-1}+o(t)\qquad(t\to 0).}$$
Le reste est ici matriciel : sa norme divisée par $|t|$ tend vers zéro.

> [!PIEGE]
> Le facteur $M$ reste entre les deux inverses. Aucun résultat ne permet de simplifier $A^{-1}MA^{-1}$ en $A^{-2}M$ dans le cas général.

### Q20
> [!INDICATION]
> Vérifier le domaine de la puissance réelle. Appliquer ensuite la dérivation d’une composée en utilisant la Q18 pour la fonction intérieure.

#### Solution

Fixons $\alpha\in]-1/n,+\infty[\setminus\{0\}$. Sur $J$, la matrice $A+tM$ est définie positive et, par suite, $f_A(t)>0$. La fonction $x\mapsto x^{-\alpha}/\alpha$ est de classe $C^\infty$ sur $]0,+\infty[$, donc $\varphi_\alpha$ est de classe $C^\infty$ sur $J$.

La dérivation fournit $\varphi_\alpha'(t)=-f_A(t)^{-\alpha-1}f_A'(t)$. Dans la formule de la Q18, $f_A'(t)$ contient précisément un facteur $f_A(t)$ ; il reste
$$\boxed{\varphi_\alpha'(t)=-\det(A+tM)^{-\alpha}\operatorname{Tr}\big((A+tM)^{-1}M\big).}$$

### Q21
> [!INDICATION]
> Séparer les deux fonctions qui constituent le produit de la Q20. L’une se dérive à l’aide du déterminant, l’autre à l’aide de l’inverse.

> [!INDICATION]
> Dans la dérivée du facteur trace, conserver l’ordre des matrices jusqu’au bout pour identifier le terme quadratique.

#### Solution

Posons $N=A^{-1}M$. Écrivons $\varphi_\alpha'=-HT$, où $H(t)=f_A(t)^{-\alpha}$ et $T(t)=\operatorname{Tr}(\Phi(t)M)$. Ces deux fonctions sont dérivables : pour $T$, on utilise la dérivabilité de $\Phi$ et la linéarité de la trace.

D’une part, par la Q18, $H'(t)=-\alpha H(t)T(t)$. Comme $T(0)=\operatorname{Tr}N$, cela donne
$$H'(0)=-\alpha(\det A)^{-\alpha}\operatorname{Tr}N.$$
D’autre part, la Q19 donne
$$\begin{aligned}
T'(0)&=\operatorname{Tr}\big(\Phi'(0)M\big)\\
&=-\operatorname{Tr}(A^{-1}MA^{-1}M)\\
&=-\operatorname{Tr}(N^2).
\end{aligned}$$
On calcule enfin $-H'(0)T(0)-H(0)T'(0)$. La seconde dérivée existe et vaut
$$\boxed{\varphi_\alpha''(0)=(\det A)^{-\alpha}\left[\alpha\big(\operatorname{Tr}N\big)^2+\operatorname{Tr}(N^2)\right].}$$

> [!PIEGE]
> $(\operatorname{Tr}N)^2$ est le carré d’un nombre ; $\operatorname{Tr}(N^2)$ est la trace d’un produit matriciel. Le premier vient de la dérivation de la puissance du déterminant, le second de la dérivation de l’inverse.

### Q22
> [!INDICATION]
> Utiliser la racine carrée définie positive de $A$ pour répartir les deux facteurs de $A^{-1}$ de part et d’autre de $M$.

#### Solution

Prenons $S$ symétrique définie positive telle que $A=S^2$. Alors $A^{-1}=S^{-2}$. La conjugaison de $N=A^{-1}M$ par $S$ donne
$$SNS^{-1}=S^{-1}MS^{-1}.$$
La transposée du membre de droite lui est égale : les deux facteurs extérieurs sont la même matrice symétrique, et le facteur central $M$ est aussi symétrique. Puisque $S$ est inversible, **$N$ est semblable à une matrice symétrique réelle**. En particulier, $N$ est diagonalisable sur $\mathbb R$, même si elle n’est pas elle-même symétrique.

### Q23
> [!INDICATION]
> Écrire les deux traces de la Q21 à l’aide des valeurs propres. Quelle propriété de ces valeurs la Q22 garantit-elle ?

> [!INDICATION]
> Le paramètre $\alpha$ peut être négatif. Pour étudier le signe sans multiplier une inégalité par $\alpha$, séparer la moyenne des valeurs propres de leurs écarts à la moyenne.

#### Solution

Notons $\mu_i$ les valeurs propres réelles de $N$. En base propre, $\operatorname{Tr}(N)$ est la somme des $\mu_i$ et $\operatorname{Tr}(N^2)$ la somme de leurs carrés. Posons $\bar\mu=(\sum_i\mu_i)/n$. En développant les carrés et en utilisant $\sum_i(\mu_i-\bar\mu)=0$, on obtient
$$\sum_{i=1}^n\mu_i^2+\alpha\left(\sum_{i=1}^n\mu_i\right)^2
=\sum_{i=1}^n(\mu_i-\bar\mu)^2+n(1+n\alpha)\bar\mu^2.$$
Cette décomposition fait apparaître le seuil de l’énoncé : $1+n\alpha>0$. Le membre de droite est positif ou nul. Le facteur $(\det A)^{-\alpha}$ de la Q21 étant strictement positif, on a
$$\boxed{\varphi_\alpha''(0)\ge 0.}$$

**Quand l’inégalité est-elle stricte ?** Pour avoir zéro, il faut que tous les écarts soient nuls et que la moyenne soit nulle. Tous les $\mu_i$ sont alors nuls. Comme $N$ est *diagonalisable*, cela entraîne $N=0$, puis $M=0$. Réciproquement, si $M=0$, la fonction est constante. Ainsi toute direction $M$ non nulle donne ici une dérivée seconde strictement positive.

### Q24
> [!INDICATION]
> Soustraire l’équation de la tangente à la fonction. À quel ordre faut-il développer pour voir un terme qui garde le même signe des deux côtés de zéro ?

> [!INDICATION]
> Utiliser la définition du petit $o$ pour obtenir une inégalité valable dans tout un voisinage, et non une simple approximation.

#### Solution

Notons $c=\varphi_\alpha''(0)$, supposé strictement positif. La régularité établie en Q20 permet d’appliquer la formule de Taylor–Young à l’ordre deux. Pour $t\ne 0$ voisin de zéro, elle s’écrit
$$\varphi_\alpha(t)-\varphi_\alpha(0)-t\varphi_\alpha'(0)
=t^2\left(\frac{c}{2}+r(t)\right),$$
avec $r(t)\to 0$. Choisissons $\eta\in]0,\varepsilon_0]$ tel que $|r(t)|\le c/4$ pour $0<|t|<\eta$. La différence entre la fonction et sa tangente est alors minorée par $ct^2/4$, donc positive pour ces $t$. Elle est nulle en $0$.

Il reste à identifier la tangente. Sa valeur à l’origine est $(\det A)^{-\alpha}/\alpha$ ; sa pente est donnée par la Q20 en $0$. Pour tout $|t|<\eta$, on a bien
$$\boxed{\frac{1}{\alpha}\det(A+tM)^{-\alpha}\ge\frac{1}{\alpha}(\det A)^{-\alpha}-(\det A)^{-\alpha}\operatorname{Tr}(A^{-1}M)t.}$$

> [!METHODE]
> Une dérivée seconde strictement positive en un point permet cette comparaison **locale** par Taylor. Pour conclure à la convexité sur un intervalle, il faut un argument en chaque point. Ici, on peut appliquer la Q23 avec $A+t_0M$ à la place de $A$ pour chaque $t_0\in J$ : la dérivée seconde en zéro de la fonction translatée est précisément $\varphi_\alpha''(t_0)$.

## Bilan

Trois méthodes peuvent être reprises dans d’autres problèmes :

1. **Choisir la réduction adaptée à la quantité étudiée.** Pour une matrice symétrique, une diagonalisation orthogonale donne à la fois la trace, le déterminant et la norme de Frobenius. Pour une paire, la congruence de la Q8 préserve la positivité et introduit un facteur de déterminant commun aux deux matrices.
2. **Reconnaître la moyenne avant de choisir la fonction convexe.** Le logarithme compare une moyenne arithmétique à une moyenne géométrique. En Q10, c’est la présence simultanée de $d_i$ et de $1+d_i$ qui explique l’introduction de $t\mapsto\ln(1+e^t)$.
3. **Recentrer les développements.** Le premier ordre du déterminant se calcule à l’identité en ne modifiant qu’une colonne, puis se transporte en $A$ par factorisation et en $A+t_0M$ par translation. Au second ordre, la distinction entre trace du carré et carré de la trace est ce qui permet de comprendre le seuil $\alpha>-1/n$.

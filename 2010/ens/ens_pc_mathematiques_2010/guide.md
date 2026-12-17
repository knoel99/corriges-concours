# ENS PC — Mathématiques 2010 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve commune aux ENS de Paris, Lyon et Cachan dure quatre heures, sans calculatrice. Elle mobilise les barycentres, le produit scalaire, la compacité dans les espaces euclidiens et les suites de Cauchy. Les parties I et II fournissent des outils pour deux applications. La partie III étudie la boule circonscrite et la partie IV prolonge une application lipschitzienne définie sur un ensemble fini. La partie IV peut être abordée dès que les résultats de I et II sont acquis.

Les premières questions des parties I et II se prêtent à des preuves courtes. Gardez du temps pour le passage au premier paramètre d'intersection en II.6–9 et pour les identités de sommes pondérées en IV.3. Les questions III.2 et III.4 offrent des calculs que l'on peut chercher séparément. En IV.4, distinguez dès le départ l'ajout d'un seul point et le passage à l'espace entier.

## I. Préliminaires

Une combinaison convexe a des poids positifs ou nuls de somme $1$. Une partie est convexe si elle contient le segment joignant deux quelconques de ses points, ce qui équivaut à être stable par combinaison convexe de deux points. Dans un espace euclidien, une fonction continue à valeurs réelles atteint ses extrema sur un compact non vide. On va utiliser cette propriété pour séparer un point d'un compact convexe.

### Q1

> [!INDICATION]
> Choisir un point de $F$ au-dessus de chacune de deux coordonnées données, puis examiner l'image du segment qui joint ces points.

#### Solution

Soient $s,t\in\pi_j(F)$ et choisissons $x,y\in F$ tels que $\pi_j(x)=s$ et $\pi_j(y)=t$. Pour $\lambda\in[0,1]$, le point $(1-\lambda)x+\lambda y$ appartient à $\operatorname{co}_2(F)=F$. Par linéarité de $\pi_j$, son image est $(1-\lambda)s+\lambda t$. **Ainsi $\pi_j(F)$ est un intervalle**, éventuellement vide.

> [!METHODE]
> Pour montrer la convexité d'une image par une application linéaire, remonter deux points de l'image à deux antécédents. L'application envoie leur segment sur le segment qui joint les images. Sur la droite réelle, la convexité est exactement la propriété d'intervalle.

### Q2

> [!INDICATION]
> Relire la définition de $\mathbb R^+$ et regarder quels coefficients peuvent servir à compléter la liste.

#### Solution

Si $x\in\operatorname{co}_p(F)$, on complète sa représentation jusqu'à $q$ termes en répétant l'un des $p$ points avec des coefficients nuls. La somme des coefficients et le barycentre sont inchangés. Ainsi **$\operatorname{co}_p(F)\subseteq\operatorname{co}_q(F)$**.

> [!PIEGE]
> La notation $\mathbb R^+$ inclut $0$ dans le sujet. Un même point peut occuper plusieurs places dans une combinaison. On peut donc écrire une combinaison à quatre termes même si elle utilise un seul point distinct.

### Q3

> [!INDICATION]
> Développer une combinaison de combinaisons. Vérifier le signe des nouveaux poids et calculer leur somme par paquets.

#### Solution

Soit $x\in\operatorname{co}(\operatorname{co}(F))$. Écrivons $x=\sum_{i=1}^m\lambda_i y^i$ avec les $y^i$ dans $\operatorname{co}(F)$ et les $\lambda_i$ positifs ou nuls de somme $1$. Pour chaque $i$, écrivons $y^i=\sum_{k=1}^{m_i}\mu_{ik}x^{ik}$ avec les $x^{ik}$ dans $F$ et les $\mu_{ik}$ positifs ou nuls de somme $1$. Alors

$$x=\sum_{i=1}^m\sum_{k=1}^{m_i}\lambda_i\mu_{ik}x^{ik}.$$

Les produits $\lambda_i\mu_{ik}$ sont positifs ou nuls et leur somme vaut $\sum_i\lambda_i=1$. D'où $x\in\operatorname{co}(F)$. L'inclusion inverse vient de $\operatorname{co}_1(\operatorname{co}(F))=\operatorname{co}(F)$. Ainsi **$\operatorname{co}(\operatorname{co}(F))=\operatorname{co}(F)$**.

> [!METHODE]
> La somme des produits de poids se calcule en sommant d'abord sur $k$. Chaque somme intérieure vaut $\lambda_i$. Cette vérification garantit que la combinaison développée est encore convexe.

### Q4

> [!INDICATION]
> Faire varier les poids selon la direction donnée et chercher quel poids décroissant s'annule en premier.

> [!INDICATION]
> Pour cinq points, exploiter les deux égalités de la dépendance affine. Pour un nombre quelconque de points, isoler cinq termes et commencer par examiner la somme de leurs poids.

#### Solution

**(a)** La somme porte sur les indices $1$ à $p$. Puisque les $\mu_j$ sont de somme nulle et non tous nuls, il en existe au moins un strictement négatif. Posons

$$t=\min_{\mu_j<0}\frac{\lambda_j}{-\mu_j}.$$

Ce nombre est positif ou nul. Si $\mu_j\ge0$, alors $\lambda_j+t\mu_j\ge0$. Si $\mu_j<0$, cette inégalité découle de $t\le\lambda_j/(-\mu_j)$. Pour un indice qui réalise le minimum, **$\lambda_j+t\mu_j=0$**.

**(b)** Écrivons $x\in\operatorname{co}_5(F)$ sous la forme $x=\sum_{i=1}^5\lambda_i x^i$. Prenons une relation de dépendance affine $(\alpha_i)_{i=1}^5$ entre les $x^i$. D'après (a), on peut choisir $t$ de sorte que les nouveaux coefficients $\lambda'_i=\lambda_i+t\alpha_i$ soient positifs ou nuls et que l'un d'eux s'annule. Les deux égalités de la dépendance affine donnent

$$\sum_{i=1}^5\lambda'_i=1.$$

$$\sum_{i=1}^5\lambda'_i x^i=x.$$

On omet un terme de coefficient nul, ce qui donne $x\in\operatorname{co}_4(F)$. L'inclusion inverse résulte de Q2, d'où **$\operatorname{co}_5(F)=\operatorname{co}_4(F)$**.

**(c)** Dans une combinaison à $p>4$ termes, soit $s$ la somme des cinq premiers poids. Si $s=0$, ces cinq termes sont de poids nuls et l'on en supprime au moins un. Si $s>0$, on normalise les cinq premiers poids en les divisant par $s$. On représente le barycentre ainsi obtenu à l'aide de quatre points par (b), puis on multiplie les nouveaux poids par $s$. La somme des poids et la combinaison initiale sont conservées, avec au plus $p-1$ termes. En itérant puis, au besoin, en utilisant Q2, toute combinaison appartient à $\operatorname{co}_4(F)$. Par définition de $\operatorname{co}(F)$, **$\operatorname{co}(F)=\operatorname{co}_4(F)$**.

> [!METHODE]
> Pour cinq points, les vecteurs obtenus en ajoutant une coordonnée $1$ à chacun sont dans $\mathbb R^4$. Une relation linéaire entre ces cinq vecteurs encode à la fois la conservation de la somme des poids et celle du barycentre. Cette lecture explique pourquoi on peut effacer un poids tout en conservant les deux contraintes.

> [!PIEGE]
> Le premier poids qui s'annule peut être nul dès le départ. Le minimum choisi en (a) peut donc valoir zéro. Dans (c), un groupe de cinq poids de somme nulle se supprime directement.

### Q5

> [!INDICATION]
> Appliquer le théorème des extrema à la distance au point extérieur.

> [!INDICATION]
> Tester la distance au carré le long du segment issu du minimiseur. Quelle information donne la dérivée à droite au départ ?

> [!INDICATION]
> Pour construire le vecteur unitaire, partir de la direction du point extérieur vers le minimiseur et utiliser les projections sur cette direction.

#### Solution

**(a)** L'énoncé requiert $K$ non vide, car aucun $\hat a\in K$ n'existe si $K=\varnothing$. Sur le compact non vide $K$, la fonction continue $v\mapsto\|v-a\|$ atteint son minimum en un point **$\hat a\in K$**.

**(b)** Soit $y\in K$. Pour $t\in[0,1]$, le point $\hat a+t(y-\hat a)$ est dans $K$. La fonction $t\mapsto\|\hat a-a+t(y-\hat a)\|^2$ est donc minimale en $t=0$ sur $[0,1]$. Sa dérivée à droite en ce point est positive ou nulle, d'où

$$\boxed{\langle y-\hat a,\hat a-a\rangle\ge0.}$$

**(c)** Posons $d=\|\hat a-a\|>0$ et $u=(\hat a-a)/d$. Pour tout $y\in K$, (b) donne $\langle u,y\rangle\ge\langle u,\hat a\rangle$. L'infimum est atteint en $\hat a$, et

$$\inf_{y\in K}\langle u,y\rangle=\langle u,a\rangle+d.$$

**Le vecteur $u$ est unitaire et réalise la séparation stricte demandée.**

> [!METHODE]
> En développant l'écart de distance au carré entre le point de paramètre $t$ du segment et le point de départ, on obtient un terme linéaire en $t$ et un terme quadratique. L'inégalité sur le terme linéaire place $K$ dans le demi-espace délimité par le plan passant par $\hat a$ et perpendiculaire à $\hat a-a$.

## II. Un lemme technique

À chaque paramètre $t$ correspond une intersection de boules dont les rayons croissent proportionnellement à $t$. Une intersection quelconque de fermés est fermée, et une partie fermée et bornée de $\mathbb R^3$ est compacte. Le produit scalaire permet de mesurer le gain obtenu en passant de deux points de l'intersection à leur milieu. Ce gain commande l'existence et l'unicité du premier point commun.

### Q1

> [!INDICATION]
> Comparer d'abord les deux rayons d'une même boule, puis garder la même famille d'indices pour les intersections.

#### Solution

Pour $0\le s<t$ et tout $(a,r)\in P$, on a $B(a;rs)\subseteq B(a;rt)$. On intersecte ces inclusions sur $P$ et on obtient **$Y_s\subseteq Y_t$**.

### Q2

> [!INDICATION]
> Traiter séparément la fermeture et la bornitude. Pour cette dernière, choisir un seul couple de $P$.

#### Solution

$Y_t$ est une intersection de fermés et il est borné, car $P$ est non vide et $Y_t$ est inclus dans l'une des boules de l'intersection. **Il est compact dans $\mathbb R^3$.**

### Q3

> [!INDICATION]
> Appliquer l'inégalité triangulaire à la combinaison de deux points de l'intersection, puis utiliser I.1 pour sa projection.

#### Solution

Pour $y,z\in Y_t$, $\lambda\in[0,1]$ et $(a,r)\in P$, l'inégalité triangulaire donne

$$\|(1-\lambda)y+\lambda z-a\|\le (1-\lambda)\|y-a\|+\lambda\|z-a\|.$$

Le second membre est au plus $rt$. On obtient $\operatorname{co}_2(Y_t)\subseteq Y_t$, et l'inclusion inverse vient de Q2 de la partie I. D'après I.1, $\pi_j(Y_t)$ est un intervalle. Comme $\pi_j$ est continue et $Y_t$ compact, **$\pi_j(Y_t)$ est un intervalle compact**, éventuellement vide.

> [!PIEGE]
> Quand $Y_t$ est vide, sa projection est vide aussi. Le caractère non vide des intervalles utilisés en Q7 viendra du choix $t>c$.

### Q4

> [!INDICATION]
> Fixer un point candidat, par exemple l'origine, et chercher un seuil qui fonctionne simultanément pour tous les couples.

#### Solution

La fonction $(a,r)\mapsto\|a\|/r$ est continue sur le compact non vide $P$ puisque $r>0$. Soit $T$ son maximum. Pour tout $(a,r)\in P$, on a $\|a\|\le rT$, donc **$0\in Y_T$**.

> [!METHODE]
> Le quotient $\|a\|/r$ mesure le paramètre dès lequel la boule de centre $a$ contient l'origine. Prendre le plus grand seuil revient à satisfaire simultanément toutes les contraintes. Le dénominateur est strictement positif sur $P$ et, par compacité, son minimum l'est également.

### Q5

> [!INDICATION]
> Développer les normes au carré des deux vecteurs écrits à partir du milieu. Regarder ce qui s'annule en les additionnant.

#### Solution

L'identité du parallélogramme appliquée à $y-a$ et $z-a$ donne

$$\left\|\frac{y+z}{2}-a\right\|^2+\left\|\frac{y-z}{2}\right\|^2=\frac{\|y-a\|^2+\|z-a\|^2}{2}.$$

Comme $y$ et $z$ appartiennent à $B(a;rt)$, **ce dernier membre est majoré par $r^2t^2$**.

> [!METHODE]
> Dans le développement autour du milieu, les termes mixtes ont des signes opposés. Le terme qui fait intervenir $y-z$ mesure la marge gagnée sur la contrainte lorsque l'on remplace $y$ et $z$ par leur milieu.

### Q6

> [!INDICATION]
> La marge obtenue en Q5 est indépendante du centre de chaque boule. Envisager un nouveau paramètre pour lequel le milieu resterait admissible.

> [!INDICATION]
> Pour que la diminution du paramètre fonctionne pour tous les rayons, comparer chaque $r$ à $r_+$. Relier ensuite le nouveau paramètre à l'infimum.

#### Solution

Si $t>c$, la définition de l'infimum fournit un paramètre inférieur à $t$ pour lequel l'intersection est non vide. Ainsi $Y_t\ne\varnothing$ par croissance. Soient $y,z\in Y_t$, $d=\|y-z\|$ et $m=(y+z)/2$. Le maximum $r_+$ existe par compacité de $P$. Par Q5, $d^2/4\le r^2t^2$ pour tout $(a,r)\in P$, donc $d^2/(4r_+^2)\le t^2$. Posons

$$s=\sqrt{t^2-\frac{d^2}{4r_+^2}}.$$

Pour tout $(a,r)\in P$, Q5 et $r\le r_+$ donnent

$$\|m-a\|^2\le r^2t^2-\frac{d^2}{4}.$$

$$r^2t^2-\frac{d^2}{4}\le r^2s^2.$$

Ainsi $m\in Y_s$ et $s\ge c$. On isole $d$ et on prend la borne supérieure sur $y,z$ pour obtenir

$$\boxed{\operatorname{diam}(Y_t)\le 2r_+\sqrt{t^2-c^2}.}$$

> [!PIEGE]
> Il faut vérifier le signe du radicand avant de définir $s$. Pour la comparaison suivante, remarquer que $r^2s^2$ retranche à $r^2t^2$ une quantité égale à $r^2d^2/(4r_+^2)$. Cette quantité est au plus la marge $d^2/4$ de Q5. On peut donc appliquer le même paramètre $s$ à toutes les boules.

### Q7

> [!INDICATION]
> Commencer par des paramètres en suite décroissante qui tend vers $c$ et chercher un point commun aux projections correspondantes.

> [!INDICATION]
> Comparer les diamètres des projections à ceux des ensembles de départ. Déduire séparément l'existence et l'unicité du point commun.

#### Solution

Fixons $j$ et posons $I_n=\pi_j(Y_{c+1/n})$ pour $n\ge1$. Ces intervalles compacts non vides sont emboîtés. En prenant un point dans chacun et en extrayant une sous-suite convergente dans $I_1$, on obtient une limite appartenant à chaque $I_n$, car les $I_n$ sont fermés et emboîtés. Leur intersection est aussi celle des $\pi_j(Y_t)$ pour $t>c$, puisque, pour chaque $t>c$, il existe $n$ tel que $c+1/n<t$. Enfin,

$$\operatorname{diam}(I_n)\le 2r_+\sqrt{(c+1/n)^2-c^2}.$$

En effet, une différence de coordonnées est majorée en valeur absolue par la distance entre les points correspondants, puis on applique Q6. Ce majorant tend vers zéro, donc **l'intersection est un singleton $\{x_j\}$**.

> [!METHODE]
> La suite $c+1/n$ suffit pour tester l'appartenance à toutes les projections à droite de $c$. En effet, chaque projection à un paramètre $t>c$ contient une projection de cette suite. L'extraction dans le premier intervalle établit l'existence, tandis que le diamètre qui tend vers zéro empêche deux limites distinctes.

### Q8

> [!INDICATION]
> Comparer les trois coordonnées séparément pour montrer la convergence.

> [!INDICATION]
> Une fois la limite trouvée, fixer un couple de $P$ et exploiter l'inégalité définissant sa boule. Pour l'unicité, revenir aux projections de Q7.

#### Solution

Pour $t>c$, les réels $\pi_j(y_t)$ et $x_j$ appartiennent tous deux à $\pi_j(Y_t)$. D'après Q6, pour chaque $j$,

$$|\pi_j(y_t)-x_j|\le 2r_+\sqrt{t^2-c^2}.$$

Ainsi $y_t$ tend vers $x=(x_1,x_2,x_3)$ lorsque $t$ tend vers $c$ par valeurs supérieures. Pour tout $(a,r)\in P$, on passe à la limite dans $\|y_t-a\|\le rt$ et l'on obtient $\|x-a\|\le rc$. Donc $x\in Y_c$. Réciproquement, tout point de $Y_c$ appartient à tous les $Y_t$ pour $t>c$ et a par Q7 les coordonnées de $x$. **On a $Y_c=\{x\}$.**

> [!PIEGE]
> L'appartenance de chaque $x_j$ à la projection correspondante fournit, pour chaque coordonnée, un témoin dans $Y_t$. Ces témoins peuvent être différents. L'appartenance du vecteur $x$ à $Y_c$ s'établit ensuite en passant à la limite dans les contraintes des boules.

### Q9

> [!INDICATION]
> Positionner le point déplacé par rapport à $Y_c$, puis revenir à la définition de l'intersection.

> [!INDICATION]
> Faire tendre le déplacement vers zéro par valeurs positives. Extraire une sous-suite de couples et développer la différence des carrés des deux distances.

> [!INDICATION]
> Si le point $b$ est hors de l'enveloppe convexe des centres de contact, appliquer I.5 et comparer la direction du séparateur à celle du déplacement.

#### Solution

**(a)** Puisque $u$ est unitaire et $\varepsilon\ne0$, le point $b-\varepsilon u$ est distinct de $b$. Il est donc extérieur à $Y_c=\{b\}$. Une boule de l'intersection l'exclut, tandis qu'elle contient $b$. Pour le couple $(a_\varepsilon,r_\varepsilon)\in P$ correspondant, on a

$$\|b-a_\varepsilon\|\le r_\varepsilon c.$$

$$r_\varepsilon c<\|b-\varepsilon u-a_\varepsilon\|.$$

**(b)** Pour $\varepsilon_n=1/n$, on extrait par finitude une sous-suite sur laquelle le couple est constant, égal à $(a,r)$. En passant à la limite dans (a), on trouve **$\|b-a\|=rc$**. Par ailleurs, pour tout $\varepsilon>0$, la comparaison des carrés des deux distances dans (a) donne

$$2\langle u,b-a_\varepsilon\rangle<\varepsilon.$$

Sur la sous-suite retenue, on passe à la limite et on obtient **$\langle u,b-a\rangle\le0$**.

**(c)** La conclusion de (b) vaut aussi pour $P$ compact. Pour un $u$ unitaire fixé, on extrait de la suite des couples associés à $\varepsilon_n=1/n$ une sous-suite qui converge dans $P$ vers un couple $(a,r)$. Les deux limites de (b) s'appliquent par continuité et fournissent un $a\in Q$ tel que $\langle u,b-a\rangle\le0$.

$Q$ est non vide d'après cette propriété. C'est l'image par projection de la partie fermée de $P$ définie par $\|b-a\|=rc$, donc $Q$ est compact. Par I.4(c), $\operatorname{co}(Q)$ est l'image continue du produit de $Q^4$ et du simplexe compact des quatre poids positifs ou nuls de somme $1$. Par I.3, $\operatorname{co}(Q)$ est convexe. Si $b$ était extérieur à ce compact convexe, I.5(c) donnerait un vecteur unitaire $v$ avec $\langle v,b\rangle<\langle v,a\rangle$ pour tout $a\in Q$. Pour $u=-v$, cela contredirait l'existence d'un $a\in Q$ tel que $\langle u,b-a\rangle\le0$. Ainsi **$b\in\operatorname{co}(Q)$**.

> [!METHODE]
> La boule qui exclut le point déplacé dépend a priori du déplacement. En gardant le couple sur une sous-suite, ou en faisant converger les couples dans le cas compact, on obtient une contrainte qui demeure saturée à la limite.

> [!PIEGE]
> Le séparateur $v$ de I.5(c) donne $\langle v,b-a\rangle<0$. Pour contredire la propriété établie sur les centres actifs, il faut tester $u=-v$. Le changement de signe donne alors un produit scalaire strictement positif pour tous les centres actifs.

## III. Application : la boule circonscrite

Sur une sphère de rayon $c$, le développement des distances au carré entre les points fait apparaître un terme constant et un produit scalaire. Un barycentre placé à l'origine annule ce produit scalaire dans une somme convenablement pondérée. Le centre de la boule circonscrite donne précisément cette situation après translation.

### Q1

> [!INDICATION]
> Dans $Y_t$ pour $P=S\times\{1\}$, interpréter chaque inégalité comme une condition sur le centre d'une boule de rayon $t$.

#### Solution

Pour $P=S\times\{1\}$, compact non vide, la condition $y\in Y_t$ équivaut à $\|y-a\|\le t$ pour tout $a\in S$, donc à $S\subseteq B(y;t)$. Par II.8, **$B(b;c)$ est l'unique boule de rayon minimal contenant $S$**, où $c$ est le premier paramètre réalisable et $b$ l'unique point de $Y_c$.

> [!METHODE]
> La distance entre $a$ et $y$ est symétrique. Le même test signifie que $y$ est dans la boule centrée en $a$ ou que $a$ est dans la boule centrée en $y$. Il permet de passer des intersections du lemme au problème de la boule circonscrite.

### Q2

> [!INDICATION]
> Développer la somme pondérée des distances au carré à $x^k$. Utiliser successivement la norme commune et l'hypothèse de barycentre nul.

> [!INDICATION]
> Repérer le terme nul dans cette somme, puis choisir l'indice $k$ en fonction des quatre poids.

#### Solution

Pour $k\in\{0,1,2,3\}$, on développe

$$\sum_{j=0}^3\lambda_j\|x^k-x^j\|^2=2c^2-2\left\langle x^k,\sum_{j=0}^3\lambda_jx^j\right\rangle.$$

Le produit scalaire est nul. Le terme d'indice $j=k$ est nul et les autres distances sont au plus $R$, d'où

$$\boxed{2c^2\le (1-\lambda_k)R^2.}$$

Au moins un poids est supérieur ou égal à $1/4$, puisque les quatre poids ont pour somme $1$. En choisissant cet indice,

$$\boxed{c^2\le\frac38R^2.}$$

> [!METHODE]
> Dans une somme pondérée où une distance est nulle, conserver le poids de ce terme jusqu'à la majoration. Il réduit la masse totale des termes qui peuvent atteindre le majorant $R^2$. L'indice le plus favorable est donc celui du plus grand poids.

### Q3

> [!INDICATION]
> Repérer des points de $S$ à distance $c$ du centre. Utiliser II.9(c) et I.4(c), puis effectuer une translation pour appliquer la question précédente.

#### Solution

Soient $b$ et $c$ le centre et le rayon de la boule circonscrite. D'après II.9(c) pour $P=S\times\{1\}$, puis I.4(c), $b$ est une combinaison convexe de quatre points $a^0,\ldots,a^3$ de $S$ situés à distance $c$ de $b$. Les vecteurs $x^i=a^i-b$ ont une combinaison convexe nulle, une norme $c$ et des distances mutuelles au plus $R=\operatorname{diam}(S)$. Par Q2, $c^2\le3R^2/8$. Le diamètre de la boule vaut $2c$, par l'inégalité triangulaire et le choix de deux points diamétralement opposés. Ainsi

$$\boxed{\operatorname{diam}(B(b;c))\le\sqrt{\frac32}\operatorname{diam}(S).}$$

> [!PIEGE]
> Pour appliquer III.2, les quatre points doivent être choisis parmi les contacts. C'est leur appartenance à la frontière qui donne la norme commune $c$ après translation. La borne sur leurs distances mutuelles vient de leur appartenance à $S$.

### Q4

> [!INDICATION]
> Chercher quatre sommets judicieusement répartis parmi ceux d'un cube centré à l'origine.

> [!INDICATION]
> Relier la moyenne des carrés des distances à un centre quelconque et le rayon d'une boule qui contient les quatre sommets.

#### Solution

Prenons pour $S$ les quatre points $(1,1,1)$, $(1,-1,-1)$, $(-1,1,-1)$ et $(-1,-1,1)$. Ils ont pour somme le vecteur nul et pour norme $\sqrt{3}$. Deux points distincts diffèrent de $2$ en valeur absolue en exactement deux coordonnées, donc $\operatorname{diam}(S)=2\sqrt{2}$. Pour tout centre $z$, on développe les carrés et on utilise la somme nulle des sommets pour obtenir

$$\frac14\sum_{a\in S}\|a-z\|^2=3+\|z\|^2.$$

Au moins une des distances à $z$ vaut au moins $\sqrt{3}$, et $B(0;\sqrt{3})$ contient $S$. Le diamètre circonscrit vaut $2\sqrt{3}$. **Le rapport $\sqrt{3/2}$ est atteint par ce tétraèdre régulier.**

> [!METHODE]
> Avec des points de même norme et de barycentre nul, la moyenne des distances au carré augmente de $\|z\|^2$ quand on déplace le centre de l'origine en $z$. Cette identité permet de vérifier l'optimalité du centre à partir des coordonnées des sommets.

## IV. Prolongement des applications lipschitziennes

Une application $1$-lipschitzienne contracte au sens large les distances. Elle envoie donc les suites de Cauchy sur des suites de Cauchy. Pour ajouter un point à son domaine, sa future image doit satisfaire une inégalité pour chaque point déjà présent. Chacune impose l'appartenance à une boule, ce qui ramène le problème au lemme de la partie II.

### Q1

> [!INDICATION]
> Vérifier les trois propriétés d'un ordre en traitant à chaque fois le domaine, puis les valeurs de la fonction.

#### Solution

La relation $\prec$ est réflexive puisque tout domaine est inclus dans lui-même et que la restriction à ce domaine conserve la fonction. Dans les deux sens à la fois, les inclusions donnent l'égalité des domaines, et l'égalité des restrictions donne celle des fonctions. Enfin, pour trois couples en relation successive, les inclusions se composent et la restriction au plus petit domaine s'obtient en deux étapes. **La relation est donc un ordre.**

> [!PIEGE]
> Bien que son symbole soit $\prec$, la relation définie dans le sujet autorise l'égalité des domaines. Cette convention donne la réflexivité demandée.

### Q2

> [!INDICATION]
> Recoller les fonctions sur la réunion des domaines. Pour comparer les valeurs en deux points, chercher un indice auquel les deux sont présents.

#### Solution

Posons $T_0=\bigcup_k S_k$. Pour $x\in T_0$, définissons $g_0(x)=f_k(x)$ pour un indice $k$ tel que $x\in S_k$. La valeur est indépendante de l'indice, puisque les couples sont croissants. Pour $x,y\in T_0$, un même $S_k$ contient $x$ et $y$, ce qui donne $\|g_0(y)-g_0(x)\|\le\|y-x\|$. Le couple $(g_0,T_0)$ est de classe $L$ et prolonge chaque $(f_k,S_k)$. Tout prolongement commun contient $T_0$ dans son domaine et coïncide avec $g_0$ sur $T_0$. **$(g_0,T_0)$ est le plus petit prolongement commun.**

> [!METHODE]
> Pour un recollement sur une union croissante, on contrôle d'abord la cohérence point par point. Pour vérifier une propriété portant sur deux points, on monte jusqu'à un indice commun. Cette preuve donne également l'égalité avec la restriction de tout prolongement commun à l'union.

### Q3

> [!INDICATION]
> Chercher une représentation de $b$ faisant intervenir seulement des centres de boules dont la frontière contient $b$.

> [!INDICATION]
> Développer une somme double de distances au carré après avoir centré les images en $b$. Reprendre le même développement avec les points translatés de $-\xi$.

> [!INDICATION]
> Identifier une somme strictement positive par laquelle on peut diviser. Tenir compte de la position de $\xi$ par rapport à $F$.

#### Solution

On suppose $F$ non vide pour utiliser les objets de la partie II. Si $F=\varnothing$, ceux-ci ne sont pas définis et l'intersection de (d) vaut directement $\mathbb R^3$.

**(a)** Comme $\xi\notin F$, le $P$ de l'énoncé est fini non vide et ses rayons de base sont strictement positifs. Par II.9(c) puis I.4(c), $b$ est une combinaison convexe de quatre centres de contact. En choisissant pour chacun un antécédent $x^i\in F$ qui fournit un couple actif de $P$, on obtient des coefficients $\lambda_i\ge0$ de somme $1$ tels que

$$b=\sum_{i=1}^4\lambda_i g(x^i).$$

Pour chaque indice $i$, le contact donne

$$\|b-g(x^i)\|=c\|x^i-\xi\|.$$

**(b)** Pour quatre vecteurs $v_i$, le développement des carrés et $\sum_i\lambda_i=1$ donnent

$$\sum_{i,j=1}^4\lambda_i\lambda_j\|v_i-v_j\|^2=2\sum_{i=1}^4\lambda_i\|v_i\|^2-2\left\|\sum_{i=1}^4\lambda_i v_i\right\|^2.$$

Pour $v_i=g(x^i)-b$, le dernier terme est nul d'après (a). On trouve

$$\boxed{2\sum_{i=1}^4\lambda_i\|b-g(x^i)\|^2=\sum_{i,j=1}^4\lambda_i\lambda_j\|g(x^i)-g(x^j)\|^2.}$$

**(c)** Posons $u_i=x^i-\xi$ et $D=\sum_{i,j=1}^4\lambda_i\lambda_j\|x^i-x^j\|^2$. Par (b), les égalités de contact et le caractère $1$-lipschitzien de $g$ donnent

$$2c^2\sum_{i=1}^4\lambda_i\|u_i\|^2\le D.$$

L'identité de (b), appliquée aux $u_i$, réécrit le membre de gauche et donne

$$\boxed{2c^2\left\|\sum_{i=1}^4\lambda_i(x^i-\xi)\right\|^2+c^2 D\le D.}$$

**(d)** Posons $A=\sum_{i=1}^4\lambda_i\|x^i-\xi\|^2$. Comme aucun $x^i$ n'est égal à $\xi$ et qu'au moins un poids est strictement positif, on a $A>0$. L'identité de (b) appliquée aux $u_i$ donne

$$2A=D+2\left\|\sum_{i=1}^4\lambda_i u_i\right\|^2.$$

Avec (c), on obtient les deux inégalités

$$2c^2 A\le D.$$

$$D\le 2A.$$

D'où **$c\le1$**. Comme $b\in Y_c$ et $Y_c\subseteq Y_1$, on a

$$\boxed{b\in\bigcap_{x\in F}B(g(x);\|x-\xi\|).}$$

**L'intersection demandée est non vide.**

> [!METHODE]
> Le développement de (b) décompose la moyenne des carrés des normes en deux contributions, celle du barycentre et celle des distances entre les points. Du côté des images centrées en $b$, la première contribution s'annule. Du côté des points translatés de $-\xi$, elle doit être conservée dans (c).

> [!PIEGE]
> La somme $D$ des carrés des distances mutuelles peut s'annuler. En (d), le dénominateur $2A$ est strictement positif car il utilise les distances à $\xi$, qui est extérieur à $F$.

### Q4

> [!INDICATION]
> Pour ajouter un point, interpréter sa valeur possible comme l'intersection vue en Q3. Choisir un point précis à ajouter.

> [!INDICATION]
> Pour obtenir un domaine dense, énumérer un ensemble dense dénombrable et recoller les étapes finies.

> [!INDICATION]
> Approcher un point de l'espace par une suite du domaine dense et contrôler les écarts entre les images des termes de la suite.

#### Solution

**(a)** Choisissons $\xi\notin S$ et posons $T=S\cup\{\xi\}$. Si $S$ est non vide, choisissons $z$ dans l'intersection de Q3(d) pour $(g,F)=(f,S)$. Si $S=\varnothing$, prenons $z=0$. Définissons $g$ sur $T$ par $g|_S=f$ et $g(\xi)=z$. Pour toute paire formée de $\xi$ et de $x\in S$, on a $\|g(\xi)-g(x)\|\le\|\xi-x\|$ par le choix de $z$. Les paires dans $S$ satisfont déjà la condition. **$(g,T)$ est de classe $L$ et prolonge strictement $(f,S)$.**

**(b)** Énumérons $\mathbb Q^3$ par une suite $(q_k)_{k\ge1}$. Partons de $(f_0,S_0)=(f,S)$ et construisons des prolongements successifs de classe $L$ sur $S_k=S\cup\{q_1,\ldots,q_k\}$. Si $q_k\in S_{k-1}$, on garde la fonction. Sinon, on applique la construction de (a) en choisissant $\xi=q_k$. Par Q2, on obtient une fonction $g$ de classe $L$ sur $T_0=S\cup\mathbb Q^3$ qui prolonge $f$.

Pour $x\in\mathbb R^3$, soit $(x_n)$ une suite de $T_0$ convergeant vers $x$. La suite $(g(x_n))$ est de Cauchy par l'inégalité lipschitzienne, donc elle converge dans $\mathbb R^3$. Sa limite est indépendante de la suite choisie, car, si $x'_n\to x$ aussi, $\|g(x_n)-g(x'_n)\|\le\|x_n-x'_n\|\to0$. On définit $h(x)$ par cette limite. Une suite constante montre $h|_{T_0}=g$. Pour $x,y\in\mathbb R^3$, en passant à la limite dans l'inégalité pour deux suites de $T_0$ convergeant respectivement vers $x$ et $y$, on obtient

$$\boxed{\|h(x)-h(y)\|\le\|x-y\|.}$$

**Ainsi $h$ est un prolongement $1$-lipschitzien de $f$ à $\mathbb R^3$.**

> [!METHODE]
> Le contrôle lipschitzien assure à la fois la convergence des images et l'indépendance du choix des approximations. Le premier point utilise la complétude de l'espace d'arrivée. Le second consiste à comparer terme à terme deux suites qui approchent le même point. Sur le domaine dense, une suite constante retrouve la valeur déjà fixée.

## Bilan

- **Combinaisons convexes.** Vérifier le signe et la somme des coefficients. Pour raccourcir une représentation, se déplacer dans une direction qui conserve à la fois la masse et le barycentre.
- **Compacité et séparation.** Revoir le théorème des extrema, l'extraction d'une sous-suite dans un compact et la différence entre l'existence d'un point et son unicité. Reprendre I.5 pour la séparation et II.7 pour les compacts emboîtés.
- **Géométrie du produit scalaire.** Refaire le calcul du milieu en II.5 et le développement pondéré en IV.3(b). Ce dernier se généralise à tout nombre fini de termes.
- **Contraintes actives et constantes optimales.** En II.9, suivre les boules qui bloquent un déplacement. En III.4, vérifier une égalité en justifiant à la fois une boule candidate et une borne inférieure de son rayon.
- **Prolongement.** En IV.4(b), retenir le recollement sur un domaine dense, puis le passage à la limite grâce à la complétude.

# Centrale-Supélec PSI — Maths 1 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/35cce033f76d7ee85dc99e0d8abdf6decacb9ee8#diff-317dc77354ca16c7c9924618d020d8ac6630d7adf66aa5b2e74494d402beed31) |

## Présentation du sujet

Le problème pose une question de convergence : **si l’on suit au hasard les arêtes d’un graphe, finit-on par oublier le sommet de départ ?** Pour le classement des pages du web, la question est décisive : un score obtenu après une longue navigation ne doit pas dépendre de la première page visitée.

- **Partie I, Q1–Q11.** La formule des probabilités totales traduit un déplacement par une multiplication matricielle. Sur le tétraèdre, une décomposition orthogonale donne la limite. Sur la pyramide tronquée, le bon argument consiste au contraire à suivre la probabilité d’un *ensemble* de sommets.
- **Partie II, Q12–Q28.** Les premières questions fixent les règles de calcul avec les matrices stochastiques. Viennent ensuite une localisation des valeurs propres, une preuve d’unicité et une preuve de convergence par encadrements. La difficulté centrale, en Q21–Q25, est de choisir des indices qui permettent de mesurer le rapprochement des extrêmes d’une colonne.
- **Partie III, Q29–Q35.** Il faut interpréter une loi invariante comme un système d’équations pour les pertinences, puis programmer et comparer deux calculs de puissances. Le bloc d’informatique peut être traité indépendamment de la preuve de convergence.

**Organisation possible des 4 heures** : 50 minutes pour la partie I, 1 h 50 pour la partie II, une heure pour la partie III, les 20 minutes restantes pour la lecture et les vérifications. Les Q1–Q5, Q12–Q16 et Q29–Q31 reposent directement sur les définitions. En cas de blocage sur les estimations de la partie II, noter la conclusion de Q28 et passer à son application. La calculatrice est autorisée, mais ce sont surtout les indices, les sens des produits et les cas de base du code qui demandent un contrôle.

## Partie I — Marche aléatoire sur un graphe

On note $X_k$ le sommet occupé à l’étape $k$. La convention est celle des **lois en ligne** : le premier indice de $t_{ij}$ est le départ, le second est l’arrivée. On réserve $\mathbf{1}_n$ au vecteur colonne dont toutes les coordonnées valent $1$.

### I.A — Résultats généraux

### Q1
> [!INDICATION]
> À un instant fixé, examiner la réunion et les intersections deux à deux des événements « être au sommet $i$ ».

#### Solution

À l’étape $k$, le point est sur un sommet, et sur un seul. Les événements $\{X_k=i\}$ forment donc un système complet d’événements. La probabilité de leur réunion est $1$ ; comme ils sont deux à deux incompatibles, elle est aussi la somme des probabilités $p_i^{(k)}$. Ainsi

$$\boxed{\sum_{i=1}^n p_i^{(k)}=1}$$

### Q2
> [!INDICATION]
> Fixer le sommet d’arrivée $j$. Décomposer l’événement d’arrivée d’après la position à l’instant précédent.

> [!INDICATION]
> Dans la somme obtenue, repérer l’indice qui disparaît : il sert à reconnaître le produit matriciel dans le bon ordre.

#### Solution

D’après Q1, les événements $\{X_k=i\}$ forment un système complet d’événements. L’événement $\{X_{k+1}=j\}$ est la réunion disjointe des événements « être en $i$ au rang $k$ et passer en $j$ ».

La probabilité de chacun est $p_i^{(k)}t_{ij}$ par la règle de déplacement. Si la probabilité d’être en $i$ est nulle, ce terme est nul. La formule des probabilités totales donne

$$p_j^{(k+1)}=\sum_{i=1}^n p_i^{(k)}t_{ij}.$$

On a multiplié chaque coordonnée de la ligne $P^{(k)}$ par le coefficient correspondant de la **colonne $j$** de $T$. L’égalité étant valable pour tout $j$,

$$\boxed{P^{(k+1)}=P^{(k)}T}$$

### Q3
> [!INDICATION]
> Itérer la relation d’un pas. Vérifier l’initialisation avec la convention de la puissance zéro.

#### Solution

Pour $k=0$, multiplier $P^{(0)}$ par $T^0=I_n$ ne le modifie pas. Si $P^{(k)}=P^{(0)}T^k$, une étape supplémentaire multiplie le membre de droite par $T$, à droite. L’associativité donne alors $P^{(0)}T^{k+1}$. La récurrence établit

$$\boxed{P^{(k)}=P^{(0)}T^k}$$

### Q4
> [!INDICATION]
> Passer à la limite dans deux identités différentes : la relation d’évolution et la relation de normalisation. Que devient par ailleurs le signe d’une coordonnée ?

#### Solution

La convergence du vecteur est celle de chacune de ses coordonnées. En particulier $p_i=\lim_k p_i^{(k)}$ est positif ou nul. Comme il n’y a que $n$ termes, on peut prendre la limite de leur somme dans Q1 : $\sum_i p_i=1$.

La suite décalée converge elle aussi vers $P$. Dans Q2, le produit par la matrice fixe $T$ passe à la limite : chaque coordonnée du produit est une somme finie de multiples des coordonnées de $P^{(k)}$. On a donc

$$\boxed{P=PT}$$

La limite, si elle existe, est une **loi invariante** : une étape supplémentaire ne la modifie plus.

> [!PIEGE]
> Le passage à la limite est une implication dans un seul sens. Résoudre $PT=P$ ne prouve pas que les lois successives tendent vers $P$.

### I.B — Marche aléatoire sur un tétraèdre

### Q5
> [!INDICATION]
> Écrire mentalement la première ligne : l’immobilité est-elle possible ? Comment passer de la matrice des uns à une matrice qui distingue uniquement la diagonale ?

#### Solution

Depuis $i$, les trois autres sommets sont atteints chacun avec probabilité $1/3$ ; le sommet $i$ n’est pas une destination. Soustraire $I_4$ à $J_4$ efface exactement ses quatre coefficients diagonaux. Il reste à diviser chaque ligne par le nombre de choix :

$$\boxed{T=\frac13(J_4-I_4)}$$

### Q6
> [!INDICATION]
> Chercher ce que calcule $J_4x$ pour une colonne $x$ quelconque, plutôt que de développer un déterminant.

> [!INDICATION]
> Comparer l’action sur les vecteurs de somme nulle et sur leur direction normale. Normaliser le dernier vecteur de la base.

#### Solution

Posons $e=(1,1,1,1)^\top$. Le produit $J_4x$ a quatre coordonnées égales à la somme des coordonnées de $x$. Autrement dit,

$$J_4x=(e^\top x)e.$$

Pour $x\in e^\perp$, cette expression est nulle : Q5 donne $Tx=-x/3$. Pour $x=e$, la somme des coordonnées vaut $4$ ; ainsi $J_4e=4e$ et $Te=e$. La droite et l’hyperplan considérés sont orthogonaux et leurs dimensions ont pour somme $4$.

Choisissons une base orthonormée de l’hyperplan, puis complétons-la par $e/2$, qui est unitaire. La matrice $Q$ de ces quatre colonnes est orthogonale. Dans cette base, les coefficients diagonaux de $T$ sont ses valeurs propres, dans l’ordre demandé. Le retour à la base canonique donne

$$\boxed{T=\frac13Q\operatorname{diag}(-1,-1,-1,3)Q^\top}$$

> [!METHODE]
> Pour la matrice des uns en dimension $n$, la formule $J_nx=(\mathbf{1}_n^\top x)\mathbf{1}_n$ donne en même temps l’image, le noyau et l’action sur la droite des vecteurs constants.

### Q7
> [!INDICATION]
> Décomposer un vecteur suivant la droite et l’hyperplan de Q6. Étudier séparément le sort des deux composantes après $k$ applications.

#### Solution

Écrivons $x=x_\parallel+x_\perp$ avec $x_\parallel\in\mathbb R e$ et $x_\perp\in e^\perp$. D’après Q6,

$$T^k x=x_\parallel+\left(-\frac13\right)^k x_\perp.$$

La composante suivant la droite reste inchangée ; la composante orthogonale tend vers zéro. Pour expliciter la matrice, la première composante s’obtient par la formule de projection

$$x_\parallel=\frac{e^\top x}{e^\top e}e.$$

Ainsi, avec $L=J_4/4$, on a $T^k=L+(-1/3)^k(I_4-L)$. Cela prouve la convergence des coefficients de $T^k$ et identifie la limite : **$L$ représente la projection orthogonale sur $\mathbb R e$**, de noyau $e^\perp$.

### Q8
> [!INDICATION]
> Utiliser Q3 avant de passer à la limite. Dans le produit par $J_4$, quelle information sur la distribution initiale subsiste ?

#### Solution

Le produit de la ligne fixe $P^{(0)}$ par $T^k$ converge vers son produit par $L$. Chacune des colonnes de $L$ est $e/4$. Le produit scalaire ligne-colonne fait donc intervenir $P^{(0)}e$, somme des probabilités initiales, qui vaut $1$. D’où

$$\boxed{\lim_{k\to\infty}P^{(k)}=(1/4,1/4,1/4,1/4)}$$

On peut même lire la vitesse dans Q7 : en notant $U=(1/4,1/4,1/4,1/4)$, on trouve $P^{(k)}-U=(-1/3)^k(P^{(0)}-U)$. L’alternance du signe n’empêche pas la convergence, car l’amplitude décroît.

### I.C — Marche aléatoire sur une pyramide tronquée à base carrée

### Q9
> [!INDICATION]
> Distinguer les liaisons qui restent dans une base carrée de celles qui joignent les deux bases. On peut ainsi remplir la matrice en quatre blocs.

> [!INDICATION]
> Pour multiplier à gauche par la ligne des uns, déterminer quelles sommes de coefficients il faut vérifier.

#### Solution

La figure 2 montre deux carrés. Le carré extérieur est numéroté $1,2,3,4$ dans l’ordre, le carré intérieur $5,6,7,8$ dans le même ordre. Les liaisons entre les deux bases joignent les sommets correspondants. Les flèches aux deux extrémités des traits indiquent que chaque liaison se parcourt dans les deux sens.

Dans une même base, chaque sommet a pour voisins le précédent et le suivant dans l’ordre cyclique. Le tableau des voisinages internes est

$$C=\begin{pmatrix}
0&1&0&1\\
1&0&1&0\\
0&1&0&1\\
1&0&1&0
\end{pmatrix}.$$

Entre bases, le seul voisin d’un sommet est celui de même rang dans l’autre carré : le bloc correspondant est $I_4$. Au total, il y a trois voisins par sommet. La matrice de transition complète, dans l’ordre $1$ à $8$, est donc

$$T=\frac13\begin{pmatrix}C&I_4\\I_4&C\end{pmatrix}.$$

Par exemple, la première ligne donne du poids aux colonnes $2,4,5$. La matrice est symétrique et chaque ligne somme à $1$ ; chaque colonne somme donc aussi à $1$. Le produit demandé vaut

$$\boxed{\mathbf{1}_8^\top T=(1,1,1,1,1,1,1,1)}$$

> [!PIEGE]
> Des sommes de lignes égales à $1$ sont automatiques pour une matrice de transition. Pour le produit demandé à gauche, ce sont les sommes de **colonnes** qui interviennent ; ici la symétrie permet de conclure.

### Q10
> [!INDICATION]
> Colorier mentalement les sommets selon la partie à laquelle ils appartiennent. Vérifier l’effet du déplacement pour les deux types de liaisons de Q9.

#### Solution

Dans le premier carré, les sommets $1$ et $3$ de $S_1$ alternent avec $2$ et $4$ de $S_2$. Dans l’autre carré, ce sont $6$ et $8$ de $S_1$ qui alternent avec $5$ et $7$ de $S_2$. Parcourir un côté change donc de partie.

Enfin, les paires entre bases sont $\{1,5\}$, $\{2,6\}$, $\{3,7\}$ et $\{4,8\}$ ; chacune contient un sommet de chaque partie. Cela épuise les arêtes possibles. **Tous les voisins d’un sommet de $S_1$ sont dans $S_2$, et réciproquement.**

### Q11
> [!INDICATION]
> Il n’est pas nécessaire de calculer chaque $p_i^{(k)}$. Chercher une somme de coordonnées dont le comportement soit imposé par la parité de $k$.

#### Solution

La quantité utile est la masse totale de $S_1$ :

$$u_k=\sum_{i\in S_1}p_i^{(k)}.$$

Elle vaut $1$ initialement puisque le point part de $1$. D’après Q10, toute la masse change de partie à chaque pas. Par conséquent $u_{2r}=1$ et $u_{2r+1}=0$ pour tout $r$. Les deux sous-suites n’ont pas la même limite.

Si $P^{(k)}$ convergeait, chaque coordonnée convergerait et leur somme sur l’ensemble fixe $S_1$ aussi. C’est impossible. **Il n’y a pas convergence pour la condition initiale donnée.**

> [!METHODE]
> Pour réfuter une convergence vectorielle, on peut suivre une seule forme linéaire du vecteur. Ici la loi uniforme est pourtant invariante par Q9 : le défaut de convergence ne vient pas d’une absence de loi invariante.

## Partie II — Matrices stochastiques et distributions de probabilité

Un produit interviendra dans les deux sens : $M\mathbf{1}_n$ teste les sommes de lignes, alors que $XM$ fait évoluer une loi. Pour les puissances, on exploitera successivement les deux écritures $MM^k$ et $M^kM$ ; leur intérêt dépend de l’indice que l’on veut garder fixe.

### II.A

### Q12
> [!INDICATION]
> Calculer la coordonnée $i$ du produit indiqué. Quelle partie de la définition est déjà garantie par l’hypothèse sur les signes ?

#### Solution

Le produit d’une ligne par la colonne $\mathbf{1}_n$ additionne ses coefficients. Ainsi $(M\mathbf{1}_n)_i=\sum_j m_{ij}$. Si $M$ est stochastique, toutes ces sommes valent $1$, ce qui donne $M\mathbf{1}_n=\mathbf{1}_n$. Réciproquement cette égalité impose les sommes de lignes ; comme les coefficients sont supposés positifs ou nuls, chaque ligne est bien une distribution.

$$\boxed{M\ge 0\ \text{coefficient par coefficient}:\quad M\text{ stochastique}\ \Longleftrightarrow\ M\mathbf{1}_n=\mathbf{1}_n}$$

### Q13
> [!INDICATION]
> Comparer une ligne de $T$ à la liste des issues d’un déplacement depuis un sommet fixé. Pour la loi à un instant donné, revenir à Q1.

#### Solution

Depuis $i$, si $d_i$ est le nombre de voisins accessibles, la règle de la partie I donne $d_i$ coefficients égaux à $1/d_i$ et des zéros ailleurs ; la marche suppose qu’une destination est définie à chaque pas. La ligne a donc des coefficients positifs ou nuls de somme $1$. Cela vaut pour toute ligne : **$T$ est stochastique**.

À l’instant $k$, la coordonnée $p_i^{(k)}$ est une probabilité ; la liste de toutes ces probabilités somme à $1$ par Q1. **$P^{(k)}$ est une distribution**, sans qu’il soit nécessaire de calculer $T^k$.

### II.B

### Q14
> [!INDICATION]
> Faire deux vérifications distinctes : le signe des coordonnées, puis leur somme. Pour la seconde, utiliser l’associativité et Q12.

#### Solution

La coordonnée $j$ de $XM$ est $\sum_i x_i m_{ij}$. Les facteurs sont positifs ou nuls, donc cette coordonnée l’est aussi. Additionnons maintenant toutes les coordonnées à l’aide de $\mathbf{1}_n$ :

$$\begin{aligned}
(XM)\mathbf{1}_n&=X(M\mathbf{1}_n)\\
&=X\mathbf{1}_n\\
&=1.
\end{aligned}$$

La deuxième ligne utilise la stochasticité de $M$, la troisième la normalisation de $X$. On a montré que **$XM$ est une distribution de probabilité**.

### Q15
> [!INDICATION]
> Au lieu de reprendre un calcul à trois indices, examiner la ligne $i$ d’un produit de matrices. À quelle question peut-on l’identifier ?

#### Solution

Notons $L_i$ la ligne $i$ de $M$. La ligne $i$ de $MN$ est $L_iN$. Or $L_i$ est une distribution puisque $M$ est stochastique ; par Q14, son produit à droite par $N$ est encore une distribution. Toutes les lignes de $MN$ ont la propriété voulue : **$MN$ est stochastique**.

En particulier, une répétition de déplacements conserve la stochasticité : pour la suite du sujet, chaque puissance $M^k$ est stochastique, y compris $M^0=I_n$.

### Q16
> [!INDICATION]
> Examiner le rôle des deux propriétés des poids : ils sont de même signe et leur somme est fixée.

#### Solution

Les poids $\alpha$ et $1-\alpha$ sont positifs ou nuls, donc aucun coefficient de la combinaison ne devient négatif. En ligne $i$, la somme des coefficients est

$$\begin{aligned}
\sum_j\bigl(\alpha m_{ij}+(1-\alpha)n_{ij}\bigr)
&=\alpha\sum_j m_{ij}+(1-\alpha)\sum_j n_{ij}\\
&=\alpha+(1-\alpha)\\
&=1.
\end{aligned}$$

Ainsi **$\alpha M+(1-\alpha)N$ est stochastique**, y compris aux deux extrémités de l’intervalle des poids.

### II.C

### II.C.1)

### Q17
> [!INDICATION]
> Écrire seulement la ligne $h$ de l’équation propre, en isolant son terme diagonal avant de prendre le module.

> [!INDICATION]
> Comparer chaque module du membre de droite à celui de la composante choisie. Justifier la division finale.

#### Solution

Comme $u$ est un vecteur propre, il n’est pas nul. La plus grande des quantités $|u_i|$ est donc strictement positive. En ligne $h$, l’équation $Mu=\lambda u$ s’écrit, après déplacement du terme diagonal,

$$(\lambda-m_{hh})u_h=\sum_{i\ne h}m_{hi}u_i.$$

La positivité au sens large des coefficients permet de conserver $m_{hi}$ sans valeur absolue. On obtient

$$\begin{aligned}
|\lambda-m_{hh}|\,|u_h|&\le \sum_{i\ne h}m_{hi}|u_i|\\
&\le |u_h|\sum_{i\ne h}m_{hi}\\
&=|u_h|(1-m_{hh}).
\end{aligned}$$

En divisant par $|u_h|$, on trouve $\boxed{|\lambda-m_{hh}|\le 1-m_{hh}}$. Enfin, pour majorer $|\lambda|$, on écrit $\lambda=(\lambda-m_{hh})+m_{hh}$. La somme des deux majorants est $1$, d’où $\boxed{|\lambda|\le 1}$.

> [!METHODE]
> Isoler le terme diagonal *avant* l’inégalité triangulaire conserve une information sur la position de $\lambda$ par rapport à $m_{hh}$. Une majoration directe de $|\lambda u_h|$ ne donnerait que le disque unité.

### Q18
> [!INDICATION]
> Passer du centre $m_{hh}$ au centre $\delta$ par l’inégalité triangulaire. Comparer ensuite le disque obtenu au cercle unité.

> [!INDICATION]
> Pour traiter rigoureusement un point de module $1$, développer le carré de sa distance au réel $\delta$.

#### Solution

Le choix de $h$ dépend du vecteur propre, mais le minimum diagonal $\delta$ ne dépend que de $M$. Comme $m_{hh}-\delta\ge 0$,

$$\begin{aligned}
|\lambda-\delta|&\le|\lambda-m_{hh}|+(m_{hh}-\delta)\\
&\le (1-m_{hh})+(m_{hh}-\delta)\\
&=1-\delta.
\end{aligned}$$

Toutes les valeurs propres appartiennent donc au **disque fermé de centre réel $\delta$ et de rayon $1-\delta$**. Son point le plus à droite est $1$. Pour $0<\delta<1$, il est intérieurement tangent au cercle unité en ce point. Pour $\delta=0$, on retrouve tout le disque unité ; pour $\delta=1$, il ne reste que le point $1$.

Vérifions l’assertion de tangence utile au problème. Si $|\lambda|=1$ et $\delta>0$, le développement de l’inégalité au carré donne

$$1-2\delta\operatorname{Re}(\lambda)+\delta^2\le 1-2\delta+\delta^2.$$

Il faut donc $\operatorname{Re}(\lambda)\ge 1$. Sur le cercle unité, seul $\lambda=1$ convient. Ce point appartient effectivement au spectre puisque $\mathbf{1}_n$ est un vecteur propre. Dès que tous les termes diagonaux sont strictement positifs, $\delta>0$ et **$1$ est la seule valeur propre de module $1$**.

### II.C.2)

À partir d’ici, l’hypothèse porte sur **tous** les coefficients, et pas seulement sur la diagonale.

### Q19
> [!INDICATION]
> Choisir une composante minimale d’un vecteur réel fixé. Comment une moyenne pondérée des composantes pourrait-elle atteindre cette valeur minimale ?

#### Solution

Soit $u\in\mathbb R^n$ tel que $Mu=u$. Choisissons $h$ tel que $u_h=\min_i u_i$.

La coordonnée $u_h$ est la moyenne des $u_i$ avec les poids de la ligne $h$. En utilisant la somme des poids, on écrit cette égalité sous la forme

$$0=\sum_i m_{hi}(u_i-u_h).$$

Chaque différence est positive ou nulle. S’il existait un indice $i$ tel que $u_i>u_h$, son terme dans la somme serait strictement positif, car $m_{hi}>0$. C’est impossible. Toutes les composantes valent donc $u_h$.

Cela donne l’inclusion du noyau dans $\mathbb R\mathbf{1}_n$. L’inclusion réciproque résulte de Q12. Finalement,

$$\boxed{\ker(M-I_n)=\mathbb R\mathbf{1}_n}$$

La dimension demandée est **$1$**.

> [!PIEGE]
> Si certains poids étaient nuls, la somme ne renseignerait pas sur les composantes correspondantes. Pour $n\ge 2$, l’identité illustre ce cas. Sa diagonale est strictement positive, ses coefficients hors diagonale sont nuls et elle fixe tous les vecteurs.

### Q20
> [!INDICATION]
> Distinguer l’équation d’un vecteur propre colonne de celle d’une loi invariante ligne. Quel résultat sur le rang relie les deux noyaux utiles ?

#### Solution

La relation d’invariance, transposée, est $M^\top X^\top=X^\top$. Il s’agit donc du noyau de $M^\top-I_n$, et non directement de celui de Q19. Mais $M^\top-I_n$ est la transposée de $M-I_n$ ; les deux matrices ont même rang. Comme elles agissent sur des espaces de même dimension, leurs noyaux ont même dimension, ici $1$.

Si $X$ et $Y$ sont deux distributions invariantes, elles sont donc proportionnelles : $Y=tX$. En sommant les coordonnées, on obtient $1=t$. Ainsi **deux distributions invariantes ne peuvent pas être distinctes**.

> [!PIEGE]
> L’égalité des dimensions ne dit pas que les deux noyaux sont la même droite. En particulier, le vecteur propre colonne $\mathbf{1}_n$ n’impose pas une distribution invariante uniforme. L’existence d’une distribution invariante reste aussi à établir.

### Q21
> [!INDICATION]
> Pour suivre une colonne fixée de $M^k$, choisir dans quel ordre écrire le produit donnant $M^{k+1}$. Chercher une moyenne dont les poids soient pris dans une ligne de $M$.

#### Solution

Pour les questions qui suivent, gardons $j$ fixé et abrégeons les bornes en $a_k=\alpha_j^{(k)}$ et $c_k=\beta_j^{(k)}$. Dans l’écriture $M^{k+1}=MM^k$, on lit

$$m_{ij}^{(k+1)}=\sum_{\ell=1}^n m_{i\ell}m_{\ell j}^{(k)}.$$

Dans la somme, la colonne $j$ reste la même ; seule la ligne $\ell$ varie dans $M^k$. Ainsi chaque valeur mélangée appartient à $[a_k,c_k]$. Les poids $m_{i\ell}$ sont positifs ou nuls et somment à $1$ : le résultat est encore dans cet intervalle. Cela vaut pour toute nouvelle ligne $i$, donc pour le minimum et le maximum des nouvelles valeurs :

$$\boxed{a_k\le a_{k+1}\le c_{k+1}\le c_k}$$

Les intervalles associés à une colonne sont ainsi emboîtés. Il reste à prouver qu’ils se resserrent jusqu’à un seul point.

### Q22
> [!INDICATION]
> Partir d’une ligne où le **nouveau** minimum est atteint. Soustraire l’ancien minimum à l’intérieur de la moyenne.

> [!INDICATION]
> Dans la somme de différences obtenue, quelle ancienne ligne donne la plus grande différence ? Peut-on écarter tous les autres termes pour minorer ?

#### Solution

Les extrêmes sont atteints car il n’y a que $n$ lignes. Prenons $i_0$ tel que $m_{i_0j}^{(k+1)}=a_{k+1}$ et $j_0$ tel que $m_{j_0j}^{(k)}=c_k$. L’indice $j_0$, malgré son nom, est bien un indice de **ligne** dans la colonne $j$ de $M^k$.

Le nombre $a_k$ peut s’écrire $\sum_\ell m_{i_0\ell}a_k$ puisque les poids somment à $1$. En retranchant cette expression à la moyenne de Q21,

$$a_{k+1}-a_k=\sum_\ell m_{i_0\ell}\bigl(m_{\ell j}^{(k)}-a_k\bigr).$$

Toutes les différences sont positives ou nulles. Le terme correspondant à l’ancien maximum contient à lui seul l’écart $c_k-a_k$ multiplié par son poids. On a donc bien

$$\boxed{a_{k+1}-a_k\ge m_{i_0j_0}(c_k-a_k)}$$

### Q23
> [!INDICATION]
> Renverser le rôle du haut et du bas de l’intervalle, mais conserver des différences positives ou nulles. Quel terme de la moyenne est alors utile ?

#### Solution

Cette fois prenons $i_1$ tel que $m_{i_1j}^{(k+1)}=c_{k+1}$ et $j_1$ tel que $m_{j_1j}^{(k)}=a_k$. Pour mesurer la baisse du maximum, on retranche la moyenne au nombre $c_k$ écrit avec les mêmes poids :

$$c_k-c_{k+1}=\sum_\ell m_{i_1\ell}\bigl(c_k-m_{\ell j}^{(k)}\bigr).$$

Aucun terme n’est négatif. Celui de rang $j_1$ utilise l’ancien minimum et suffit à donner

$$\boxed{c_k-c_{k+1}\ge m_{i_1j_1}(c_k-a_k)}$$

Si $c_k>a_k$, le minimum augmente strictement parce que l’ancienne valeur maximale participe à sa moyenne, et le maximum diminue strictement parce que l’ancienne valeur minimale participe à la sienne. Si $c_k=a_k$, les deux bornes restent fixes d’après Q21.

### Q24
> [!INDICATION]
> Exprimer la perte de largeur de l’intervalle comme la somme de deux déplacements d’extrémités. Chercher ensuite un minorant des poids qui soit indépendant des indices choisis.

#### Solution

Soit $\Delta_k=c_k-a_k$. La différence des deux largeurs se décompose en

$$\Delta_k-\Delta_{k+1}=(c_k-c_{k+1})+(a_{k+1}-a_k).$$

La première parenthèse est minorée par Q23 et la seconde par Q22. Leur somme est donc au moins $(m_{i_1j_1}+m_{i_0j_0})\Delta_k$. Les indices peuvent changer avec $j$ et $k$, mais chaque poids est au moins $\varepsilon=\min_{i,\ell}m_{i\ell}>0$. Ainsi $\Delta_k-\Delta_{k+1}\ge 2\varepsilon\Delta_k$, soit

$$\boxed{\Delta_{k+1}\le(1-2\varepsilon)\Delta_k}$$

### Q25
> [!INDICATION]
> Commencer par faire converger séparément les deux suites d’extrêmes. Que peut valoir la limite de leur différence, d’après Q24 ?

> [!INDICATION]
> Une fois une limite trouvée pour chaque colonne, revenir aux coefficients individuels, puis aux sommes de lignes.

#### Solution

Toutes les puissances sont stochastiques par Q15, et leurs coefficients appartiennent à $[0,1]$. D’après Q21, la suite des minima est croissante et majorée, celle des maxima décroissante et minorée. Elles ont donc chacune une limite. Notons $d$ la différence entre la limite du maximum et celle du minimum. On a $d\ge 0$.

Dans Q24, les largeurs aux rangs $k$ et $k+1$ tendent toutes deux vers $d$. À la limite, $d\le(1-2\varepsilon)d$, ce qui donne $2\varepsilon d\le 0$. La stricte positivité de $\varepsilon$ force $d=0$. Appelons $b_j$ la valeur commune des deux limites pour la colonne considérée.

Le coefficient $m_{ij}^{(k)}$ est pris entre les deux extrêmes, donc tend vers $b_j$, **quel que soit $i$**. Comme il n’y a qu’un nombre fini de coefficients, c’est la convergence matricielle :

$$\boxed{M^k\longrightarrow B=\mathbf{1}_n(b_1,\ldots,b_n)}$$

Chaque $b_j$ est positif ou nul. Dans une ligne de $M^k$ fixée, on passe à la limite dans la somme des $n$ coefficients : $\sum_j b_j=1$. La matrice limite est donc stochastique.

> [!METHODE]
> L’emboîtement seul ne suffit pas : un intervalle de longueur non nulle pourrait subsister. C’est l’estimation sur la largeur qui l’exclut. Pour $n\ge 2$, on obtient même une estimation géométrique : comme $\varepsilon\le 1/n$, le facteur de Q24 appartient à $[0,1[$ et peut être itéré. Le passage à la limite ci-dessus couvre aussi $n=1$.

### Q26
> [!INDICATION]
> La limite de nombres strictement positifs peut être nulle. Trouver un minorant strictement positif valable à partir du rang $1$.

#### Solution

Au rang $1$, les coefficients de la colonne sont ceux de $M$ elle-même. Ainsi $a_1=\min_i m_{ij}\ge\varepsilon$. Aux rangs suivants, le minimum ne fait qu’augmenter par Q21. En prenant sa limite,

$$\boxed{b_j\ge a_1\ge\varepsilon>0}$$

C’est ce minorant uniforme, et non le seul signe des coefficients avant la limite, qui donne la stricte positivité.

### Q27
> [!INDICATION]
> Interpréter $P^{(0)}B$ comme une combinaison des lignes de la matrice limite. Que reste-t-il des poids si les lignes à combiner sont identiques ?

#### Solution

Le produit par la ligne fixe $P^{(0)}$ est continu ; Q25 donne donc la limite $P^{(0)}B$. Posons $P^\infty=(b_1,\ldots,b_n)$. L’écriture du produit est particulièrement simple :

$$\begin{aligned}
P^{(0)}B&=P^{(0)}(\mathbf{1}_nP^\infty)\\
&=(P^{(0)}\mathbf{1}_n)P^\infty\\
&=P^\infty.
\end{aligned}$$

La dernière égalité utilise la normalisation de la loi initiale. **Toute loi initiale converge, après itérations, vers la même ligne $P^\infty$.**

### Q28
> [!INDICATION]
> Pour obtenir l’invariance d’une **ligne**, choisir de quel côté placer le facteur $M$ avant le passage à la limite. Quelle question donne déjà l’unicité éventuelle ?

#### Solution

Prenons $M^{k+1}=M^kM$ et faisons tendre $k$ vers l’infini. On trouve $B=BM$, dont chaque ligne dit $P^\infty=P^\infty M$. Cette ligne est une distribution d’après Q25 : on dispose maintenant de l’existence qui manquait en Q20. Cette dernière question donne l’unicité. Ainsi

$$\boxed{P^\infty\text{ est l’unique distribution invariante par }M}$$

On peut aussi retrouver l’unicité à partir de Q27 : si une distribution $Y$ est invariante, alors $YM^k=Y$ pour tout $k$ ; sa limite est donc à la fois $Y$ et $P^\infty$.

## Partie III — Le graphe du web

La matrice $A$ traduit un suivi des liens, avec maintien sur place quand il n’existe aucune destination. La **nouvelle** matrice $B$ de cette partie mélange ce déplacement avec un choix uniforme parmi toutes les pages. Pour interpréter ses scores, il faut distinguer un lien hypertexte, un maintien sur place et un saut uniforme.

### III.A — Premier modèle de navigation sur le web

### Q29
> [!INDICATION]
> Construire la ligne du sommet de départ $i$. Traiter le cas d’une liste de liens vide avant toute division par le nombre de destinations.

#### Solution

Si $\lambda_i=0$, le surfeur reste avec certitude en $i$. On inscrit donc $1$ en colonne $i$ et des zéros ailleurs. Si $\lambda_i>0$, on partage l’unité entre les $\lambda_i$ destinations liées : chacune reçoit $1/\lambda_i$ et les autres reçoivent zéro. En particulier la diagonale reçoit zéro dans ce cas, puisqu’il n’y a pas de lien d’une page vers elle-même. On retrouve

$$a_{ij}=\begin{cases}
1 & \text{si }i=j\text{ et }\lambda_i=0,\\
1/\lambda_i & \text{si }i\to j,\\
0 & \text{dans les autres cas}.
\end{cases}$$

Le coefficient diagonal $1$ d’une page sans lien représente donc une **règle de navigation**, pas un lien hypertexte.

### III.B — L’algorithme PageRank

### III.B.1)

### Q30
> [!INDICATION]
> Identifier les deux matrices entre lesquelles se fait le mélange. Laquelle fournit un minorant valable dans toutes les cases, même en l’absence de lien ?

#### Solution

La matrice uniforme $J_n/n$ a $n$ coefficients $1/n$ par ligne ; elle est stochastique, comme $A$. Les poids $1-\alpha$ et $\alpha$ sont positifs et de somme $1$. Par Q16, le mélange est stochastique. Pour un coefficient individuel,

$$b_{ij}=(1-\alpha)a_{ij}+\frac{\alpha}{n}.$$

Le premier terme est positif ou nul et le second strictement positif. On a donc **$b_{ij}\ge\alpha/n>0$ pour tout couple $(i,j)$**. C’est cette vérification supplémentaire qui permet d’utiliser Q25–Q28.

### Q31
> [!INDICATION]
> Un saut uniforme peut-il ramener sur la page que l’on voulait quitter ? Calculer soit la probabilité de rester, soit la somme des probabilités hors diagonale.

#### Solution

Sur une page $i$ sans lien, la branche de navigation associée à $A$ laisse le surfeur sur place. La branche uniforme, choisie avec probabilité $\alpha$, offre $n$ destinations possibles, dont $n-1$ seulement sont différentes de $i$. Ainsi

$$\boxed{\Pr(\text{quitter la page au pas suivant})=\alpha\frac{n-1}{n}}$$

Vérification matricielle : le coefficient $b_{ii}$ vaut $1-\alpha+\alpha/n$ ; le résultat est son complément à $1$.

### Q32
> [!INDICATION]
> Séparer deux tâches : justifier la convergence sans calculer la limite, puis exploiter l’équation d’invariance coordonnée par coordonnée.

> [!INDICATION]
> Dans la colonne $j$ de $A$, compter les contributions des liens entrants. Chercher ensuite s’il existe un terme diagonal supplémentaire, et dans quel cas le ramener dans le membre de gauche.

#### Solution

Q30 donne exactement les hypothèses de la partie II : $B$ est stochastique et tous ses coefficients sont strictement positifs. Par Q27, $Q^{(k)}=QB^k$ converge pour toute loi de départ, vers la même distribution $Q^\infty$. Par Q26 et Q28, cette distribution est strictement positive et vérifie $Q^\infty B=Q^\infty$.

Notons $\mu_j$ sa coordonnée $j$. Dans l’équation d’invariance, l’apport uniforme à cette coordonnée est $\sum_i\mu_i\alpha/n=\alpha/n$. Pour l’autre apport, chaque page $i$ qui pointe vers $j$ répartit sa masse entre ses $\lambda_i$ destinations. On peut écrire sans division par zéro

$$s_j=\sum_{i\to j}\frac{\mu_i}{\lambda_i},$$

puisque l’existence du lien implique $\lambda_i>0$. Reste à regarder la situation de la **page qui reçoit**, $j$.

- **La page $j$ pointe vers au moins une page.** Son coefficient $a_{jj}$ est nul. Les seuls termes de la colonne $j$ de $A$ viennent des liens entrants, d’où
  $$\boxed{\mu_j=\frac{\alpha}{n}+(1-\alpha)s_j}$$
- **La page $j$ ne pointe vers aucune page.** On a $a_{jj}=1$. Outre les liens entrants, la branche de poids $1-\alpha$ maintient la masse déjà présente en $j$. L’équation est $\mu_j=\alpha/n+(1-\alpha)s_j+(1-\alpha)\mu_j$. En isolant $\alpha\mu_j$ puis en divisant par $\alpha>0$, on trouve
  $$\boxed{\mu_j=\frac1n+\frac{1-\alpha}{\alpha}s_j}$$

Dans chaque formule, le multiplicateur de $s_j$ est strictement positif. À autres termes fixés, augmenter la pertinence d’une page entrante augmente donc celle de $j$ : c’est **(i)**. La contribution de $i$ a la forme d’un facteur positif propre au cas de $j$, multiplié par $\mu_i/\lambda_i$. À pertinence émettrice fixée, cette contribution décroît avec le nombre de destinations : c’est **(ii)**.

> [!PIEGE]
> L’absence de liens **sortants** de $j$ ne signifie pas que $s_j$ est nul : d’autres pages peuvent pointer vers $j$. Ce qui change dans son équation est le terme de maintien sur place.

### III.B.2) Calcul de $B^k$

### Q33
> [!INDICATION]
> Choisir une valeur de départ qui convient aussi à une boucle vide. Après chaque tour, quel exposant a été atteint ?

#### Solution

On part de l’identité de la taille de $B$ ; à chaque tour, on effectue exactement le produit de la récurrence naïve. Le module NumPy est déjà importé sous le nom `np`.

```python
def puissance1(B, k):
    R = np.identity(B.shape[0])
    for _ in range(k):
        R = np.dot(B, R)
    return R
```

L’invariant de boucle est : après $r$ tours, `R` représente $B^r$. Il est vrai à l’initialisation et la multiplication à gauche augmente l’exposant d’une unité. Après $k$ tours, on renvoie donc bien **$B^k$**. Si $k=0$, aucun tour n’est exécuté.

### Q34
> [!INDICATION]
> Écrire $k=2q+r$ en utilisant le quotient et le reste entiers. Quel problème de taille plus petite est commun aux deux valeurs possibles de $r$ ?

> [!INDICATION]
> Effectuer une seule fois le calcul récursif commun. Prévoir un arrêt pour les exposants dont le résultat est déjà disponible sans produit.

#### Solution

Le quotient `k // 2` est $q$ pour les deux parités. Calculer $(B^2)^q$ suffit quand le reste est nul ; s’il vaut $1$, il manque encore un facteur $B$. On traite $k=1$ à part pour éviter tout produit dans ce cas.

```python
def puissance2(B, k):
    if k == 0:
        return np.identity(B.shape[0])
    if k == 1:
        return B
    C = puissance2(np.dot(B, B), k // 2)
    if k % 2 == 0:
        return C
    return np.dot(B, C)
```

Pour $k\ge 2$, le quotient est strictement inférieur à $k$, donc la récursion termine. Si l’appel d’exposant $q$ est correct pour la matrice $B^2$, `C` vaut $B^{2q}$ et les deux retours donnent respectivement $B^{2q}$ et $B^{2q+1}$. Avec les cas $0$ et $1$, c’est une preuve par récurrence forte.

> [!PIEGE]
> Pour un tableau NumPy à deux dimensions, `B * B` multiplie les coefficients case par case. Le carré matriciel utilisé dans la preuve est `np.dot(B, B)`.

### Q35
> [!INDICATION]
> Compter d’abord les carrés, qui ne dépendent que du nombre de divisions par deux. Distinguer ensuite les produits qui dépendent de la parité.

> [!INDICATION]
> En écriture binaire, une division entière par $2$ retire le chiffre de droite. Quel chiffre n’est jamais traité par le corps récursif de Q34 ?

#### Solution

Pour `puissance1`, le corps de la boucle est exécuté exactement $k$ fois. Il contient un seul `np.dot` : **à $k$ donné, meilleur et pire coûts sont tous deux $k$**, indépendamment des coefficients. Si l’on compare tous les exposants ayant le même $p$, ce coût va de $2^p$ à $2^{p+1}-1$.

Pour `puissance2`, le nombre $k$ a $p+1$ chiffres binaires, le premier étant $1$. Chaque appel d’exposant au moins $2$ calcule un carré et retire un chiffre à l’exposant. On s’arrête lorsqu’il ne reste que le $1$ de tête. Il y a donc **$p$ carrés**.

Si le chiffre retiré est $1$, l’exposant de cet appel est impair et il faut compter en plus `np.dot(B, C)`. Notons $s_2(k)$ le nombre de chiffres égaux à $1$ dans toute l’écriture de $k$. Parmi les chiffres retirés, il y en a $s_2(k)-1$ égaux à $1$. Le coût exact est

$$\boxed{N_2(k)=p+s_2(k)-1}$$

Pour les exposants tels que $2^p\le k<2^{p+1}$, les deux fonctions atteignent leurs extrêmes aux mêmes exposants.

- **Meilleur cas, $k=2^p$.** On compte $2^p$ appels pour `puissance1` et $p$ pour `puissance2`.
- **Pire cas, $k=2^{p+1}-1$.** On compte $2^{p+1}-1$ appels pour `puissance1` et $2p$ pour `puissance2`.

Par exemple, $13$ s’écrit $1101$ en base deux. L’exposant suit les valeurs $13,6,3,1$ : trois carrés, et deux produits supplémentaires pour $13$ et $3$, soit cinq appels. On retrouve le coût logarithmique pour la méthode rapide, contre un coût linéaire en $k$ pour la méthode naïve, en comptant les produits matriciels.

> [!METHODE]
> Compter le code écrit, pas seulement la formule mathématique. Si l’on supprime le test `k == 1` de Q34, le dernier appel non nul calcule un carré, descend jusqu’à zéro, puis multiplie par l’identité : cela ajoute exactement deux appels. De même, une boucle naïve initialisée à $B$ pour $k\ge 1$ économiserait le premier produit par l’identité.

## Bilan

- **Pour une marche sur un graphe**, fixer d’abord la convention ligne-colonne. Une loi limite doit être invariante ; pour prouver qu’elle est effectivement atteinte, il faut un argument supplémentaire. Le tétraèdre fournit un argument spectral, la pyramide un contre-exemple par alternance.
- **Pour les matrices stochastiques**, la colonne des uns teste la conservation de la masse. Une composante de module maximal localise les valeurs propres ; une composante réelle minimale permet d’exploiter le cas d’égalité dans une moyenne.
- **Pour une convergence de puissances**, suivre une colonne à la fois. L’emboîtement encadre toutes ses entrées ; la stricte positivité fournit un poids minimal, qui réduit l’écart entre les deux bornes. L’indépendance vis-à-vis de la loi initiale se lit ensuite sur l’égalité des lignes limites.
- **Pour PageRank**, séparer le suivi d’un lien, le maintien faute de lien et le saut uniforme. Cette séparation donne à la fois la bonne probabilité de sortie et la bonne équation de pertinence aux pages sans liens sortants.
- **Pour le calcul rapide**, associer à chaque division de l’exposant un carré de matrice. Chaque chiffre binaire égal à $1$ retiré par la division entraîne un produit supplémentaire. Les cas de base déterminent les constantes du décompte exact.

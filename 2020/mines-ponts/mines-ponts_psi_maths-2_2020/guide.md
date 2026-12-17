# Mines-Ponts PSI — Maths 2 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Pourquoi l'égalité $\|AX\|=\|A^\top X\|$, imposée à tout vecteur réel $X$, renseigne-t-elle sur la forme de $A$ dans une base orthonormée ? C'est le point central de cette épreuve de 3 heures, sans calculatrice. Une fois cette forme trouvée, deux problèmes de calcul matriciel, exprimer la transposée et calculer l'exponentielle, se ramènent à des problèmes sur des nombres réels ou complexes.

Les quatre conditions à relier sont :

- $(C_1)$ : $A^\top=P(A)$ pour un certain polynôme **réel** $P$ ;
- $(C_2)$ : $A$ commute avec $A^\top$ ; on dit que $A$ est normale ;
- $(C_3)$ : pour tout $X\in E_n$, les vecteurs $AX$ et $A^\top X$ ont même norme euclidienne ;
- $(C_4)$ : dans une base orthonormée, la matrice est diagonale par blocs, chaque bloc étant un scalaire réel ou un multiple strictement positif d'une rotation plane.

**Parcours et gestion du temps.** Un découpage possible des 180 minutes est le suivant :

| Partie | Travail à accomplir | Temps indicatif |
|---|---|---|
| I, II et III · Q1 à Q6 | Manipuler les changements de base, vérifier les exemples, obtenir deux implications. | 25 min |
| IV · Q7 à Q12 | Passer de l'égalité de normes à une décomposition orthogonale ; la difficulté est Q11. | 50 min |
| V · Q13 à Q15 | Construire par interpolation un seul polynôme valable sur tous les blocs. | 30 min |
| VI · Q16 à Q22 | Définir l'exponentielle par une série, puis caractériser son image, dans les deux sens. | 65 min |
| Relecture | Contrôler les sens réciproques et les cas des blocs nuls ou négatifs. | 10 min |

Les premières questions et Q16 à Q18 sont abordables indépendamment de la récurrence de la partie IV. Les outils à avoir sous la main sont le théorème spectral réel, la formule du produit scalaire avec une transposée, l'interpolation polynomiale et la série de l'exponentielle complexe. On note $\mathcal E_n$ l'ensemble des matrices normales, pour le distinguer de l'espace $E_n$ des vecteurs colonnes.

## Partie I — Question préliminaire

Une similitude orthogonale exprime un changement de base orthonormée. La matrice de passage est donc inversible et son inverse est sa transposée.

### Q1
> [!INDICATION]
> Traduire « ne pas changer de base », « revenir à la base initiale » et « changer deux fois de base » en opérations sur les matrices de passage.

#### Solution

Pour la réflexivité, on utilise $I_n^\top A I_n=A$.

Pour la symétrie, partons de $B=Q^\top A Q$. En multipliant à gauche par $Q$ et à droite par $Q^\top$, on trouve $A=QBQ^\top$. C'est une similitude orthogonale de $B$ vers $A$, de matrice de passage $Q^\top$.

Enfin, si $C=U^\top BU$, la substitution de l'expression de $B$ donne
$$
\begin{aligned}
C&=U^\top Q^\top A Q U\\
&=(QU)^\top A(QU).
\end{aligned}
$$
Le produit $QU$ est orthogonal. La transitivité est donc établie, et **la relation ORTS est une relation d'équivalence**.

## Partie II — Exemples

On ne dispose pas encore de l'équivalence générale. Pour les familles usuelles, il s'agit de vérifier les conditions à partir de leurs définitions. Le théorème spectral fournit déjà une réduction pour les matrices symétriques réelles.

### Q2
> [!INDICATION]
> Dans les deux familles, exprimer la transposée en fonction de la matrice elle-même. Pour la dernière condition, se demander dans quel cas le théorème spectral s'applique.

#### Solution

Si $A$ est symétrique ou antisymétrique, il existe un signe $\varepsilon$ tel que $A^\top=\varepsilon A$. Ce signe vaut $1$ dans le premier cas et $-1$ dans le second.

- Pour $(C_1)$, il suffit de prendre $P(X)=\varepsilon X$.
- Pour $(C_2)$, remplacer $A^\top$ par $\varepsilon A$ dans les deux produits : on trouve dans les deux cas $\varepsilon A^2$.
- Pour $(C_3)$, les vecteurs $A^\top X$ et $AX$ ne diffèrent que par un facteur $\varepsilon$ de valeur absolue $1$.

Enfin, pour $A$ symétrique réelle, il existe une base orthonormée de vecteurs propres. La matrice de $A$ dans cette base est diagonale, donc satisfait l'exigence de $(C_4)$ en n'utilisant que des blocs d'ordre $1$. **Les quatre conditions sont établies pour les matrices symétriques, les trois premières pour les antisymétriques.**

### Q3
> [!INDICATION]
> Utiliser les deux lectures de l'orthogonalité d'une matrice : l'une porte sur son inverse, l'autre sur les longueurs des vecteurs.

#### Solution

Si $A$ est orthogonale, sa transposée est son inverse. On a donc $AA^\top=I_n$ et $A^\top A=I_n$, d'où $(C_2)$. Par ailleurs, $A$ conserve la norme euclidienne. Sa transposée est également orthogonale, si bien que $\|A^\top X\|$ et $\|AX\|$ valent toutes deux $\|X\|$. C'est **$(C_3)$**.

> [!PIEGE]
> Pour une matrice quelconque, $(C_3)$ ne dit pas que la norme commune vaut $\|X\|$. Cette précision est propre ici aux isométries.

### Q4
> [!INDICATION]
> Séparer les deux familles décrites dans le rappel sur $O_2$. Laquelle permet de réutiliser Q2 ?

> [!INDICATION]
> Pour une rotation, additionner sa matrice à celle de la rotation d'angle opposé et examiner les coefficients hors diagonale.

#### Solution

Posons $A=rT$, avec $r>0$. Il y a deux cas.

- Si $T=R(\theta)$, la matrice $A$ forme à elle seule un bloc permis par $(C_4)$. Comme $R(\theta)^\top=R(-\theta)$, les termes en sinus s'annulent dans la somme et l'on obtient
  $$A^\top=2r\cos\theta\,I_2-A.$$
  Pour cette matrice fixée, le polynôme réel $P(X)=2r\cos\theta-X$ répond à $(C_1)$.
- Si $T=S(\theta)$, ses deux coefficients hors diagonale sont égaux à $\sin\theta$. Ainsi $A$ est symétrique ; sa transposée est donnée par $P(X)=X$ et sa diagonalisation orthogonale donne $(C_4)$.

**Les deux conditions sont vraies pour toute matrice $rT$ considérée.** Le deuxième cas n'exige pas qu'une réflexion soit une rotation : il utilise la possibilité de remplacer un bloc plan par deux blocs réels de taille $1$.

## Partie III — Deux premières implications

La première implication est algébrique, la seconde euclidienne. Elles ne nécessitent aucune hypothèse sur le spectre de $A$.

### Q5
> [!INDICATION]
> Développer un polynôme en puissances de $A$. Que se passe-t-il lorsqu'on multiplie un monôme par $A$, à gauche ou à droite ?

#### Solution

Pour chaque entier $k\ge0$, $A A^k$ et $A^k A$ valent $A^{k+1}$. Par combinaison linéaire, $A$ commute avec $P(A)$ pour tout polynôme $P$. Si $(C_1)$ est satisfaite, on peut choisir un tel polynôme avec $P(A)=A^\top$ : on en déduit $AA^\top=A^\top A$, soit **$(C_2)$**.

### Q6
> [!INDICATION]
> Élever les normes au carré et les écrire comme produits d'un vecteur ligne, d'une matrice et d'un vecteur colonne.

#### Solution

Les deux carrés de normes s'écrivent
$$
\begin{aligned}
\|AX\|^2&=X^\top A^\top A X,\\
\|A^\top X\|^2&=X^\top AA^\top X.
\end{aligned}
$$
Si $A$ est normale, les matrices entre $X^\top$ et $X$ sont les mêmes. Il y a donc égalité des carrés, puis des normes. Ainsi **$(C_2)\Rightarrow(C_3)$**.

> [!METHODE]
> Dans une identité de formes quadratiques, tester un vecteur de base permet de lire un coefficient diagonal. Tester la somme de deux vecteurs de base fait apparaître un terme croisé : c'est le principe de Q7.

## Partie IV — La condition $(C_3)$ implique la condition $(C_4)$

En dimension $2$, deux tests de l'égalité de normes vont suffire. En dimension supérieure, il faudra isoler une droite ou un plan stable **et** montrer que son orthogonal est stable, pour pouvoir recommencer en dimension plus petite.

### Q7
> [!INDICATION]
> Respecter la disposition des coefficients donnée dans le sujet. Comparer d'abord la première colonne à la première ligne, en norme.

> [!INDICATION]
> Une fois les carrés de $b$ et de $c$ comparés, le test sur le vecteur de coordonnées $(1,1)$ doit départager les signes possibles. Factoriser ce qui reste après développement.

#### Solution

Avec $A=\begin{pmatrix}a&c\\b&d\end{pmatrix}$, les images de $e_1$ par $A$ et $A^\top$ ont pour coordonnées respectives $(a,b)$ et $(a,c)$. L'égalité des normes donne $b^2=c^2$.

Sur $e_1+e_2$, les coordonnées des images sont $(a+c,b+d)$ et $(a+b,c+d)$. La différence des carrés de leurs normes vaut
$$
\begin{aligned}
&(a+c)^2+(b+d)^2-(a+b)^2-(c+d)^2\\
&\hspace{2em}=2(a-d)(c-b).
\end{aligned}
$$
Elle est nulle. **Si $c=b$**, la matrice est symétrique et Q2 assure sa réduction. **Si $c\ne b$**, l'égalité des carrés impose $c=-b$ avec $b\ne0$, et l'annulation du produit impose $a=d$. La matrice devient
$$A=\begin{pmatrix}a&-b\\b&a\end{pmatrix}.$$
Le nombre $a+ib$ n'étant pas nul, on peut écrire $a=r\cos\theta$ et $b=r\sin\theta$ avec $r>0$. On reconnaît $A=rR(\theta)$. Dans tous les cas, **$A$ vérifie $(C_4)$.**

### Q8
> [!INDICATION]
> Développer le carré de la norme après translation. Pour le terme croisé, utiliser le produit scalaire réel et la définition de la transposée.

#### Solution

Fixons $\lambda\in\mathbb R$. On a
$$\|(A-\lambda I_n)X\|^2=\|AX\|^2-2\lambda(AX\mid X)+\lambda^2\|X\|^2.$$
Écrivons la même formule pour $A^\top$. Les premiers termes coïncident d'après $(C_3)$. Pour les termes croisés, la transposition donne $(AX\mid X)=(X\mid A^\top X)$, et le produit scalaire réel est symétrique. Les derniers termes sont identiques.

Les normes sont donc égales pour tout $X$. Comme la transposée de la matrice translatée est $A^\top-\lambda I_n$, **$A-\lambda I_n$ conserve la propriété $(C_3)$.**

### Q9
> [!INDICATION]
> Pour comparer deux noyaux, traduire l'appartenance à chacun par l'annulation d'une norme.

> [!INDICATION]
> Pour l'orthogonalité, prendre deux vecteurs propres associés à des valeurs propres distinctes. Évaluer le même produit scalaire en faisant agir la matrice tantôt sur le premier vecteur, tantôt, après transposition, sur le second.

#### Solution

Le sous-espace propre réel associé à $\lambda$ est le noyau de $A-\lambda I_n$ lorsque ce noyau n'est pas nul. Or Q8 affirme que $(A-\lambda I_n)X$ et $(A^\top-\lambda I_n)X$ ont la même norme. L'un est nul exactement quand l'autre l'est. Donc
$$\boxed{\ker(A-\lambda I_n)=\ker(A^\top-\lambda I_n).}$$
En particulier, les valeurs propres réelles et les sous-espaces propres correspondants coïncident.

Prenons $AX=\lambda X$ et $AY=\mu Y$ avec $\lambda\ne\mu$. Nous savons maintenant que $A^\top Y=\mu Y$. Dans l'identité $(AX\mid Y)=(X\mid A^\top Y)$, on peut donc sortir $\lambda$ à gauche et $\mu$ à droite :
$$(\lambda-\mu)(X\mid Y)=0.$$
On obtient l'orthogonalité annoncée. **Elle concerne deux sous-espaces propres de valeurs propres distinctes**, non deux vecteurs quelconques d'un même sous-espace propre.

### Q10
> [!INDICATION]
> Si une base réelle de vecteurs propres existe, comparer l'action de $A$ et celle de $A^\top$ sur cette base. Pour la réciproque, chercher un théorème de diagonalisation en base orthonormée.

#### Solution

Supposons $A$ diagonalisable sur $\mathbb R$. Il existe une base $(X_1,\ldots,X_n)$ de vecteurs propres, avec $AX_i=\lambda_i X_i$. Par Q9, on a aussi $A^\top X_i=\lambda_i X_i$. Ainsi, $A$ et $A^\top$ définissent deux applications linéaires égales sur une base, donc égales partout. La matrice $A$ est symétrique.

En sens inverse, le théorème spectral des matrices symétriques réelles donne une diagonalisation, et même une diagonalisation orthogonale. Par conséquent, sous $(C_3)$,
$$\boxed{A\text{ est diagonalisable sur }\mathbb R\iff A\text{ est symétrique}.}$$

> [!PIEGE]
> Il est essentiel de préciser le corps. La rotation $R(\pi/2)$ vérifie $(C_3)$, mais n'a même pas de valeur propre réelle. C'est pourquoi les plans sont indispensables dans $(C_4)$.

### Q11
> [!INDICATION]
> Avant de choisir une base adaptée, vérifier que le changement de base orthonormée ne modifie pas la propriété de norme.

> [!INDICATION]
> Le théorème 1 ne fournit au départ qu'un seul sous-espace stable. Dans une base commençant par une base de ce sous-espace, repérer lequel des deux blocs hors diagonale est déjà nul.

> [!INDICATION]
> Tester $(C_3)$ sur chacun des premiers vecteurs de base, puis additionner. Comparer la somme des carrés des normes des colonnes d'une matrice carrée à celle de ses lignes.

#### Solution

**Invariance de $(C_3)$.** Pour $B=Q^\top A Q$, la transposée est $B^\top=Q^\top A^\top Q$. La multiplication par $Q^\top$ conserve la norme. On obtient, pour tout $X$,
$$
\begin{aligned}
\|BX\|&=\|A QX\|\\
&=\|A^\top QX\|\\
&=\|B^\top X\|.
\end{aligned}
$$
La propriété est donc utilisable dans n'importe quelle base orthonormée.

**Annulation du deuxième bloc hors diagonale.** Supposons $n\ge3$. Prenons, grâce au théorème 1, un sous-espace stable $V$ de dimension $p$ égale à $1$ ou $2$. Complétons une base orthonormée de $V$ en une base orthonormée de $E_n$. La stabilité de $V$ dit que les $p$ premières colonnes n'ont pas de composante suivant $V^\perp$. La matrice dans cette base et sa transposée ont donc les formes
$$
B=\begin{pmatrix}C&K\\0&H\end{pmatrix},
\qquad
B^\top=\begin{pmatrix}C^\top&0\\K^\top&H^\top\end{pmatrix}.
$$
Pour le vecteur $(e_i,0)$, où $e_i$ est un vecteur de la base canonique de $\mathbb R^p$, l'égalité des carrés de normes s'écrit
$$\|Ce_i\|^2=\|C^\top e_i\|^2+\|K^\top e_i\|^2.$$
En sommant sur $i$, on compte tous les carrés des coefficients de $C$, colonne par colonne à gauche et ligne par ligne à droite. Ils se compensent. On obtient
$$\sum_{i=1}^p\|K^\top e_i\|^2=0.$$
Chaque terme est positif ou nul, donc $K^\top$ annule tous les vecteurs de base : $K=0$.

**Propriété des restrictions.** Maintenant que $B$ est diagonale par blocs, on teste $(C_3)$ sur $(x,0)$ pour obtenir $\|Cx\|=\|C^\top x\|$. Le test sur $(0,y)$ donne la même propriété pour $H$. Ainsi **$A_1=C$ et $A_2=H$ ont les tailles demandées et vérifient $(C_3)$.**

> [!METHODE]
> Un sous-espace stable donne une matrice triangulaire par blocs. C'est l'annulation de $K$, et non le seul choix d'une base orthonormée, qui prouve la stabilité de l'orthogonal. La preuve vaut dès $n=3$, ce qui sera utile pour initialiser la réduction en toute dimension.

### Q12
> [!INDICATION]
> Le premier bloc retiré peut être une droite ou un plan. Choisir une récurrence qui couvre les deux diminutions possibles de dimension.

#### Solution

On démontre par récurrence forte que toute matrice d'ordre $n$ vérifiant $(C_3)$ admet la réduction demandée. L'ordre $1$ est immédiat, puisqu'un scalaire réel est un bloc autorisé. L'ordre $2$ est Q7.

Supposons $n\ge3$ et le résultat acquis en toute dimension strictement inférieure. D'après Q11, $A$ est orthogonalement semblable à $\operatorname{diag}(A_1,A_2)$, avec deux blocs de tailles strictement inférieures satisfaisant $(C_3)$. Notons $U_1$ et $U_2$ les matrices orthogonales qui les réduisent, données par l'hypothèse de récurrence. Alors $U=\operatorname{diag}(U_1,U_2)$ est orthogonale et
$$U^\top\operatorname{diag}(A_1,A_2)U
=\operatorname{diag}(U_1^\top A_1U_1,U_2^\top A_2U_2).$$
On a ainsi juxtaposé les listes de blocs autorisés. La composition avec le changement de base de Q11 est licite par Q1. **L'implication $(C_3)\Rightarrow(C_4)$ est démontrée.**

## Partie V — La condition $(C_4)$ implique la condition $(C_1)$

Sur une droite réelle, la transposition laisse le bloc inchangé. Sur un plan identifié à $\mathbb C$, elle correspondra à la conjugaison d'un nombre complexe. L'interpolation sert à réaliser ces opérations à la fois avec un seul polynôme.

### Q13
> [!INDICATION]
> Séparer les deux tâches : construire un polynôme avec les valeurs prescrites, puis montrer que deux tels polynômes de degré convenable ne peuvent différer.

> [!INDICATION]
> Pour la réalité des coefficients, former le polynôme à coefficients conjugués. Évaluer ce nouveau polynôme en un nœud en utilisant ce que l'on sait au nœud conjugué.

#### Solution

On cherche à prescrire $P(z_k)=\overline{z_k}$ pour chacun des $n$ nœuds. Introduisons les polynômes fondamentaux de Lagrange
$$L_k(X)=\prod_{j\ne k}\frac{X-z_j}{z_k-z_j}.$$
Les dénominateurs sont non nuls. Le polynôme $L_k$ vaut $1$ en $z_k$ et $0$ en tout autre nœud. Il en résulte que
$$P=\sum_{k=1}^n\overline{z_k}\,L_k$$
convient et est de degré au plus $n-1$. Si un autre polynôme de ce même espace convient, leur différence s'annule en $n$ points distincts. Elle est donc nulle, d'où **l'unicité**.

Écrivons maintenant $P(X)=\sum_\ell a_\ell X^\ell$ et posons $P^\#(X)=\sum_\ell\overline{a_\ell}X^\ell$. Pour tout nombre complexe $z$,
$$P^\#(z)=\overline{P(\bar z)}.$$
Si l'ensemble des nœuds est stable par conjugaison, $\bar z_k$ est lui-même un nœud. La prescription d'interpolation en ce point donne $P(\bar z_k)=z_k$. Ainsi $P^\#(z_k)=\bar z_k$ : le nouveau polynôme résout le même problème et son degré est encore au plus $n-1$. Par unicité, $P^\#=P$, donc tous les coefficients $a_\ell$ sont réels.

> [!PIEGE]
> Les valeurs interpolées ne sont pas nécessairement réelles. C'est la compatibilité des valeurs aux deux nœuds d'une paire conjuguée qui permet de conclure.

### Q14
> [!INDICATION]
> Associer au vecteur de coordonnées $(s,t)$ le complexe $s+it$. À quelle opération correspond alors l'action de $rR(\theta)$ ?

#### Solution

Dans le plan identifié à $\mathbb C$, multiplier par $x+iy$ transforme $s+it$ en $(xs-yt)+i(ys+xt)$. La matrice de cette application réelle est donc
$$\Phi(x+iy)=\begin{pmatrix}x&-y\\y&x\end{pmatrix}.$$
Pour $z=re^{i\theta}$, on reconnaît $\Phi(z)=rR(\theta)$. Une puissance $\Phi(z)^k$ représente la multiplication par $z^k$, y compris pour $k=0$ où l'on obtient l'identité. Par combinaison linéaire **réelle**, $P(\Phi(z))$ représente donc la multiplication par $P(z)$.

Or $P(z)=\bar z$ par hypothèse. Dans la formule de $\Phi$, remplacer $y$ par $-y$ transpose la matrice. Il en résulte
$$\boxed{P(rR(\theta))=(rR(\theta))^\top.}$$
Cet argument couvre aussi $\sin\theta=0$, sans avoir à diviser par un sinus.

> [!METHODE]
> Variante polynomiale : si $z$ n'est pas réel, le polynôme réel $P(X)+X-2r\cos\theta$ s'annule en $z$ et $\bar z$. Il est donc divisible par $(X-z)(X-\bar z)$, polynôme caractéristique du bloc. Cayley-Hamilton redonne la formule de la transposée de Q4. Si $z$ est réel, le bloc est $zI_2$ et $P(z)=z$ suffit.

### Q15
> [!INDICATION]
> Un polynôme choisi séparément pour chaque bloc ne répondrait pas encore à la question. Dresser la liste des nœuds nécessaires pour la matrice entière.

> [!INDICATION]
> Avant d'interpoler, vérifier deux points sur cette liste : les répétitions et la stabilité par conjugaison.

#### Solution

Soit $D=Q^\top A Q$ une forme réduite fournie par $(C_4)$. Pour chacun de ses blocs :

- s'il s'agit de $(\lambda)$, inscrire le réel $\lambda$ ;
- s'il s'agit de $rR(\theta)$, inscrire $re^{i\theta}$ et $re^{-i\theta}$.

Après suppression des répétitions, on obtient un ensemble de $m\le n$ complexes deux à deux distincts, stable par conjugaison. Q13, appliquée avec $m$ nœuds, fournit un polynôme réel $P$ qui envoie chacun de ces nombres sur son conjugué. En particulier, $P(\lambda)=\lambda$ pour les blocs scalaires. Q14 règle chacun des blocs plans.

Les puissances d'une diagonale par blocs se calculent bloc par bloc, donc il en va de même de $P(D)$. On en déduit $P(D)=D^\top$. Le théorème 2 permet de revenir à la base initiale :
$$
\begin{aligned}
P(A)&=QP(D)Q^\top\\
&=QD^\top Q^\top\\
&=A^\top.
\end{aligned}
$$
**La dernière implication $(C_4)\Rightarrow(C_1)$ ferme le cycle.** La construction donne même un polynôme de degré au plus $m-1$.

## Partie VI — Exponentielle d'une matrice normale

La convergence de la série exponentielle doit être établie pour **toute** matrice réelle ; la normalité n'intervient qu'ensuite. La norme $\|A\|_\infty$ utilisée dans cette partie est le maximum des valeurs absolues des coefficients de $A$.

### Q16
> [!INDICATION]
> Comparer les valeurs absolues à des termes d'une série exponentielle réelle. Pour le calcul, réunir ensuite les deux séries en une seule série complexe.

#### Solution

Posons $z=re^{i\theta}$. Les deux termes de rang $k$ de l'énoncé sont majorés en valeur absolue par $|r|^k/k!$. Comme la somme des majorants vaut $e^{|r|}$, les deux séries convergent absolument.

Les coefficients $r^k\cos(k\theta)$ et $r^k\sin(k\theta)$ sont respectivement les parties réelle et imaginaire de $z^k$. On utilise
$$
\begin{aligned}
\sum_{k=0}^\infty\frac{z^k}{k!}&=e^z\\
&=e^{r\cos\theta}\bigl(\cos(r\sin\theta)+i\sin(r\sin\theta)\bigr).
\end{aligned}
$$
La prise des parties réelle et imaginaire, qui sont continues, donne
$$\boxed{\sum_{k=0}^{\infty}\frac{r^k\cos(k\theta)}{k!}=e^{r\cos\theta}\cos(r\sin\theta).}$$
$$\boxed{\sum_{k=0}^{\infty}\frac{r^k\sin(k\theta)}{k!}=e^{r\cos\theta}\sin(r\sin\theta).}$$

### Q17
> [!INDICATION]
> Partir de la formule d'un coefficient du produit. Compter les termes à majorer avant de prendre le maximum.

#### Solution

Pour des indices $i,j$ fixés, l'inégalité triangulaire donne
$$|(AB)_{ij}|\le\sum_{k=1}^n |A_{ik}|\,|B_{kj}|.$$
Chaque produit dans cette somme est majoré par $\|A\|_\infty\|B\|_\infty$. Il y en a $n$ et le majorant obtenu ne dépend plus de $i,j$. D'où
$$\boxed{\|AB\|_\infty\le n\|A\|_\infty\|B\|_\infty.}$$

> [!PIEGE]
> Cette norme n'est pas la norme matricielle du maximum des sommes de lignes. Le facteur $n$ ne peut pas être supprimé : si $A$ et $B$ ont tous leurs coefficients égaux à $1$, chaque coefficient de $AB$ vaut $n$.

### Q18
> [!INDICATION]
> Itérer Q17 en commençant à $k=1$. Le facteur dû à la dimension empêche-t-il la convergence après division par $k!$ ?

> [!INDICATION]
> Pour le changement de base, commencer par une identité sur les sommes finies. Identifier ensuite l'application dont la continuité autorise le passage à la limite.

#### Solution

L'inégalité de Q17 entraîne, par récurrence pour $k\ge1$,
$$\|A^k\|_\infty\le n^{k-1}\|A\|_\infty^k.$$
En effet, le cas $k=1$ est une égalité, et le passage de $A^k$ à $A^kA$ introduit au plus le facteur $n\|A\|_\infty$. Pour chaque coefficient, on dispose donc de la majoration
$$\frac{|(A^k)_{ij}|}{k!}\le\frac{1}{n}\frac{(n\|A\|_\infty)^k}{k!}.$$
Le membre de droite est le terme d'une série convergente. Le terme d'ordre zéro, qui provient de $I_n$, ne pose pas de difficulté. Ainsi toutes les séries de coefficients convergent absolument. Notons $L$ la matrice de leurs sommes. Puisque le nombre de coefficients est fini, le maximum des écarts entre les coefficients de $S_p(A)$ et ceux de $L$ tend vers zéro. C'est exactement la convergence en norme $\|\cdot\|_\infty$. **On définit $\operatorname{Exp}(A)=L$.**

Les sommes partielles sont des polynômes réels en leur argument. Pour $Q\in O_n$, le théorème 2 donne donc
$$S_p(Q^\top A Q)=Q^\top S_p(A)Q.$$
À $Q$ fixé, l'application $M\mapsto Q^\top M Q$ est linéaire en dimension finie, donc continue. En prenant la limite, on trouve
$$\boxed{\operatorname{Exp}(Q^\top A Q)=Q^\top\operatorname{Exp}(A)Q.}$$

### Q19
> [!INDICATION]
> Écrire l'ensemble des matrices normales comme le lieu des zéros d'une fonction continue.

> [!INDICATION]
> Un fermé contient les limites des suites de ses éléments. Il reste donc à examiner une somme partielle et sa transposée, avant de passer à la limite.

#### Solution

Considérons l'application $f$ de $M_n$ dans $M_n$ définie par $f(A)=AA^\top-A^\top A$. Chacun des coefficients de $f(A)$ est une somme de produits de coefficients de $A$, donc en dépend continûment. Comme $\mathcal E_n=f^{-1}(\{0\})$ et que le singleton $\{0\}$ est fermé, **$\mathcal E_n$ est fermé**.

Pour en tirer une conclusion sur l'exponentielle, prenons $A\in\mathcal E_n$. Les matrices $A$ et $A^\top$ commutent, donc leurs puissances commutent entre elles au sens où $A^k(A^\top)^j=(A^\top)^jA^k$ pour tous $j,k$. Par combinaison linéaire, pour tout polynôme réel $P$, la matrice $P(A)$ commute avec $P(A^\top)$. Or cette dernière matrice est précisément $P(A)^\top$. Ainsi tout polynôme réel en $A$ est normal.

En particulier, $S_p(A)\in\mathcal E_n$ pour tout $p$. Q18 et la fermeture donnent
$$\boxed{\operatorname{Exp}(A)\in\mathcal E_n.}$$

> [!PIEGE]
> Il ne suffit pas d'observer que les puissances de $A$ sont normales : la normalité d'une somme ne découle pas en général de celle de ses termes. C'est la commutation avec les puissances de la transposée qui justifie le raisonnement.

### Q20
> [!INDICATION]
> Pour le calcul sur un plan, examiner la puissance d'ordre $k$ d'une rotation. Identifier les deux sommes de Q16 dans les coefficients.

> [!INDICATION]
> Pour décrire une image, prouver aussi que chaque bloc annoncé possède un antécédent. Chercher séparément quelle coordonnée du nombre complexe associé à l'antécédent règle le facteur d'échelle et laquelle règle l'angle.

#### Solution

**Calcul sur un bloc.** La composition des rotations planes ajoute les angles. Pour $r\ne0$,
$$(rR(\theta))^k=r^kR(k\theta).$$
En divisant par $k!$ et en sommant, les deux coefficients diagonaux sont donnés par la série en cosinus de Q16. Le coefficient en bas à gauche est donné par la série en sinus ; celui en haut à droite est son opposé. La matrice obtenue est donc
$$\boxed{\operatorname{Exp}(rR(\theta))=e^{r\cos\theta}R(r\sin\theta).}$$
Si $r=0$, la série matricielle se réduit à $I_2$ et la formule donne bien $R(0)=I_2$.

**Forme de toute exponentielle normale.** Soit $A\in\mathcal E_n$. On réduit $A$ suivant $(C_4)$. Dans cette base, les puissances et les sommes partielles se calculent sur chaque bloc séparément ; il en va donc de même de leur limite. En taille $1$, $(a)$ donne $(e^a)$, un scalaire strictement positif. En taille $2$, le calcul précédent donne un bloc $\alpha R(\beta)$ avec $\alpha>0$. Q18 garantit que l'exponentielle dans la base de départ est orthogonalement semblable à cette diagonale par blocs.

**Construction d'un antécédent.** Donnons-nous maintenant une telle diagonale par blocs. Pour chaque scalaire $\mu>0$, prenons le bloc réel $(\ln\mu)$. Pour un bloc plan $\alpha R(\beta)$, posons
$$L=\begin{pmatrix}\ln\alpha&-\beta\\\beta&\ln\alpha\end{pmatrix}.$$
Cette matrice représente la multiplication par $z=\ln\alpha+i\beta$ comme en Q14. En écrivant $z=\rho e^{i\varphi}$, on obtient $L=\rho R(\varphi)$ ; si $z=0$, on prend simplement $\rho=0$ et $\varphi=0$. La matrice est normale, comme tout multiple d'une rotation. La formule directe donne
$$
\begin{aligned}
\operatorname{Exp}(L)&=e^{\rho\cos\varphi}R(\rho\sin\varphi)\\
&=\alpha R(\beta).
\end{aligned}
$$
La diagonale formée par tous les antécédents est normale, car la commutation avec sa transposée se vérifie bloc par bloc. En la transportant par le même changement de base orthonormée que la matrice cible, on conserve la normalité et l'on obtient, par Q18, l'antécédent voulu. **La description de l'image est donc exacte dans les deux sens.**

> [!METHODE]
> Dans le plan, le logarithme construit ici utilise deux coordonnées cartésiennes : $\ln\alpha$ et $\beta$. Ce n'est pas l'angle de l'antécédent qui vaut $\beta$, mais sa coordonnée imaginaire. Remplacer $\beta$ par $\beta+2\pi$ donne un autre antécédent du même bloc.

### Q21
> [!INDICATION]
> Dans la description de Q20, séparer sur chaque bloc l'étirement positif et la partie orthogonale. Examiner sur quels blocs une valeur propre négative peut apparaître.

> [!INDICATION]
> Dans l'autre sens, ne pas chercher à prendre le logarithme d'un produit. Calculer plutôt $BB^\top$ et $B^\top B$ à partir de la factorisation proposée.

> [!INDICATION]
> Après réduction, faire le compte des blocs scalaires pour une valeur négative **fixée**. Tenir compte de ce que les blocs plans ont déjà apporté à sa multiplicité.

#### Solution

**De l'exponentielle vers $F_n$.** Soit $B\in\operatorname{Exp}(\mathcal E_n)$. Dans une base adaptée fournie par Q20, constituons deux matrices diagonales par blocs $S_0$ et $T_0$ suivant le tableau :
    
| Bloc de la matrice réduite | Bloc de $S_0$ | Bloc de $T_0$ |
|---|---|---|
| $(\mu)$ avec $\mu>0$ | $(\mu)$ | $(1)$ |
| $\alpha R(\beta)$ avec $\alpha>0$ | $\alpha I_2$ | $R(\beta)$ |

Les blocs de $S_0$ sont des scalaires strictement positifs multipliant l'identité de chaque espace ; ceux de $T_0$ sont orthogonaux de déterminant $1$. Les deux matrices commutent. Par retour à la base initiale, nous obtenons $S\in S_n^{++}$ et $T\in SO_n$ tels que $B=ST=TS$.

Il reste à contrôler les valeurs propres négatives. Le polynôme caractéristique d'un bloc plan est
$$X^2-2\alpha\cos\beta\,X+\alpha^2.$$
Ses racines sont $\alpha e^{i\beta}$ et $\alpha e^{-i\beta}$. Elles ne sont négatives réelles que pour $\beta=\pi$ modulo $2\pi$, auquel cas le bloc est $-\alpha I_2$ et apporte deux occurrences de $-\alpha$. Les blocs scalaires de Q20 sont positifs. Pour chaque valeur négative, la multiplicité algébrique totale est donc paire. On a bien $B\in F_n$.

**De $F_n$ vers l'exponentielle.** Supposons maintenant $B=ST=TS$ comme dans la définition de $F_n$, avec la condition de parité. La matrice $S$ est inversible, puisque ses valeurs propres sont strictement positives. La matrice $T$ l'est aussi, puisque orthogonale. Donc $B$ est inversible. En utilisant $S^\top=S$, calculons
$$
\begin{aligned}
BB^\top&=STT^\top S\\
&=S^2,\\
B^\top B&=T^\top S^2 T\\
&=T^\top T S^2\\
&=S^2.
\end{aligned}
$$
La commutation intervient dans le passage de $T^\top S^2T$ à $T^\top T S^2$. Nous avons ainsi obtenu la normalité de $B$, et pouvons lui appliquer $(C_4)$.

Ses blocs plans sont déjà du type voulu dans Q20. Ses scalaires sont non nuls par inversibilité, mais certains pourraient être négatifs. Fixons $\lambda<0$. Dans la forme réduite de $B$, tout bloc plan contenant $\lambda$ est $\lambda I_2$ et contribue donc pour deux. Le nombre de blocs d'ordre $1$ égaux à $(\lambda)$ a, par conséquent, la même parité que la multiplicité totale de $\lambda$ : il est pair. On peut rapprocher ces blocs deux à deux par permutation des vecteurs de la base orthonormée. Chaque paire devient
$$\lambda I_2=|\lambda|R(\pi).$$
Cette opération est faite séparément pour chaque valeur négative. Il ne reste alors que des scalaires positifs et des blocs plans du type autorisé. Q20 assure l'existence d'un antécédent normal. Finalement,
$$\boxed{\operatorname{Exp}(\mathcal E_n)=F_n.}$$

> [!PIEGE]
> Un déterminant positif ne suffit pas. Par exemple, $\operatorname{diag}(-1,-2)$ a un déterminant positif, mais ses deux valeurs propres négatives sont **distinctes et simples** : elles ne peuvent pas constituer un bloc $-\alpha I_2$.

### Q22
> [!INDICATION]
> Faire agir la matrice sur un vecteur colonne avant de chercher son polynôme caractéristique. Identifier la permutation et ce que donne son itération.

> [!INDICATION]
> Une fois l'obstruction éventuelle de déterminant examinée, utiliser une puissance de la matrice pour contrôler ses valeurs propres réelles.

#### Solution

Sur les coordonnées d'un vecteur, l'action est
$$(x_1,x_2,\ldots,x_n)\longmapsto(x_2,\ldots,x_n,x_1).$$
On reconnaît une permutation cyclique : $B$ est orthogonale et $B^n=I_n$. Son déterminant est la signature d'un cycle de longueur $n$, soit $(-1)^{n-1}$.

- **Si $n$ est pair**, ce déterminant est négatif. Or, pour $B'=ST\in F_n$, le déterminant de $S$ est le produit de valeurs propres strictement positives et celui de $T$ vaut $1$. La matrice du sujet ne peut donc appartenir à $F_n$.
- **Si $n$ est impair**, on a $B\in SO_n$. En prenant $S=I_n$ et $T=B$, on dispose déjà des deux facteurs qui commutent. Pour une valeur propre réelle $\lambda$, l'identité $B^n=I_n$ impose $\lambda^n=1$. Lorsque $n$ est impair, ceci exclut toute valeur négative. La condition de parité est donc satisfaite.

Par Q21, **la réponse est oui exactement pour $n$ impair**, y compris $n=1$, où $B=(1)$ est l'exponentielle de $(0)$.

> [!METHODE]
> L'identité $B^n=I_n$ ne dit pas à elle seule que toutes les racines $n$-ièmes de l'unité sont valeurs propres. Il n'est pas nécessaire de le démontrer ici : pour exclure une valeur réelle négative en dimension impaire, la seule condition nécessaire $\lambda^n=1$ suffit.

## Bilan

Trois idées relient les différentes parties du problème :

1. **Passer d'une égalité de normes à une information sur les sous-espaces.** Après translation, l'annulation d'une norme caractérise les espaces propres. Dans une base adaptée à un sous-espace stable, la somme des carrés de normes permet d'annuler le bloc qui empêche son orthogonal d'être stable.
2. **Travailler sur les blocs, mais construire un objet global.** Pour la transposition, il faut un même polynôme sur tous les blocs : l'interpolation sur un ensemble stable par conjugaison l'assure. Pour l'exponentielle, au contraire, on peut choisir les antécédents indépendamment puis les réunir.
3. **Distinguer une condition nécessaire d'une description exacte de l'image.** La fermeture de $\mathcal E_n$ prouve que l'exponentielle reste normale. La construction de Q20 et l'appariement de Q21 disent précisément quelles matrices normales sont atteintes : elles sont inversibles et chaque valeur propre négative a une multiplicité paire.

Pour retravailler le sujet, les deux preuves à refaire sans indication sont celle de l'annulation du bloc hors diagonale en Q11 et celle du sens réciproque en Q21. Elles expliquent respectivement l'origine de la décomposition orthogonale et celle de la condition de parité.

# Centrale-Supélec MP — Maths 1 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/361296dcbcbe833e61b5ba746a43319e4cfd09dd#diff-fa5c320d33dcc64fa81e4c297e787773456dabc6972f7adf056f278b64c2ee7c) |

## Présentation du sujet

Pourquoi des matrices construites à partir de lois différentes peuvent-elles avoir, après normalisation, la même répartition limite des valeurs propres ? Le sujet répond en calculant ce qui reste des coefficients dans la trace d'une grande puissance : les facteurs isolés disparaissent par centrage, et les facteurs qui déterminent la limite n'interviennent que par leur variance.

- **Partie I, Q1–Q8.** En algèbre linéaire, on cherche comment apparier les valeurs propres de deux matrices symétriques. Le classement décroissant est décisif.
- **Partie II, Q9–Q16.** Une décomposition de mots conduit à un produit de Cauchy, puis au calcul des nombres de Catalan.
- **Partie III, Q17–Q35.** On retrouve ces mêmes nombres par deux voies : une intégration et un dénombrement de parcours fermés. On passe des monômes aux fonctions continues bornées par approximation.
- **Partie IV, Q36–Q43.** Une troncature ramène au cas précédent, mais elle modifie la moyenne et la variance. Après avoir corrigé ces deux effets, on utilise la partie I pour comparer les valeurs propres.

**Organisation des 4 heures.** Un partage possible est de consacrer 45 minutes à I, 30 minutes à II, 100 minutes à III, 50 minutes à IV et de garder 15 minutes pour la relecture. Les calculs de Q1–Q4, Q9–Q12, Q17–Q18 et Q36–Q38 peuvent être abordés même si un argument plus difficile manque. Aux Q6 et Q28, un dessin au brouillon d'une ligne et d'une colonne, puis d'un parcours sur quelques sommets, aide à repérer l'argument à démontrer.

On utilisera $[n]=\{1,\ldots,n\}$ et $e_k(x)=x^k$, avec $e_0=1$. Pour ne pas répéter les sommes, posons, lorsque cela a un sens,
$$L_n(h)=\mathbb E\left[\frac1n\sum_{i=1}^n h(\Lambda_{i,n})\right].$$
Il s'agit d'un nombre déterministe : l'espérance est déjà prise. On le compare à
$$L(h)=\frac1{2\pi}\int_{-2}^2 h(x)\sqrt{4-x^2}\,dx.$$

## Partie I — Inégalité de Hoffman-Wielandt

Le théorème spectral permet de choisir une base orthonormée pour chaque matrice. La difficulté vient de ce que ces deux bases ne sont en général pas les mêmes. Il faut conserver la matrice de passage entre elles.

### I.A

### Q1
> [!INDICATION]
> Travailler avec le carré de la norme. Quelle matrice orthogonale se simplifie directement dans le produit, et laquelle faut-il déplacer sous la trace ?

#### Solution
Par définition, on calcule la trace du produit de $PMQ$ par sa transposée. On obtient
$$\begin{aligned}
\|PMQ\|_F^2
&=\operatorname{tr}(PMQQ^\top M^\top P^\top)\\
&=\operatorname{tr}(PMM^\top P^\top)\\
&=\operatorname{tr}(P^\top P MM^\top)\\
&=\|M\|_F^2.
\end{aligned}$$
On a utilisé successivement $QQ^\top=I_n$, la cyclicité de la trace et $P^\top P=I_n$. Les normes étant positives ou nulles, **$\|PMQ\|_F=\|M\|_F$**.

### Q2
> [!INDICATION]
> Diagonaliser séparément $A$ et $B$. Multiplier la différence à gauche par la transposée de la première matrice de vecteurs propres, et à droite par la seconde.

#### Solution
Soit $U$ la matrice dont les colonnes forment une base orthonormée de vecteurs propres de $A$, rangés selon les valeurs propres de $D_A$. Construisons $V$ de même pour $B$. On dispose de $U^\top A=D_AU^\top$ et de $BV=VD_B$. Par conséquent,
$$U^\top(A-B)V=D_A(U^\top V)-(U^\top V)D_B.$$
Le produit $P=U^\top V$ est orthogonal. D'après Q1, la matrice du membre de gauche a la norme de $A-B$, d'où
$$\boxed{\|A-B\|_F^2=\|D_AP-PD_B\|_F^2}$$

> [!PIEGE]
> Remplacer directement $A-B$ par $D_A-D_B$ reviendrait à supposer qu'une même base diagonalise les deux matrices dans l'ordre voulu. Cette hypothèse n'est pas donnée.

### Q3
> [!INDICATION]
> Repérer l'effet d'une multiplication par une matrice diagonale sur une ligne, puis sur une colonne.

#### Solution
Écrivons $a_i=\lambda_i(A)$ et $b_j=\lambda_j(B)$. Le produit à gauche par $D_A$ multiplie la ligne $i$ de $P$ par $a_i$ ; le produit à droite par $D_B$ multiplie sa colonne $j$ par $b_j$. Le coefficient qui intervient dans la différence est donc $p_{ij}(a_i-b_j)$.

Pour toute matrice réelle $N$, le terme diagonal $(NN^\top)_{ii}$ est la somme des carrés des coefficients de sa ligne $i$. En sommant sur $i$ et en utilisant Q2, on trouve
$$\boxed{\|A-B\|_F^2=\sum_{i,j=1}^n p_{ij}^2(a_i-b_j)^2}$$

### I.B

### Q4
> [!INDICATION]
> Dans un espace de dimension finie, quelles vérifications permettent d'appliquer le théorème des bornes atteintes ?

#### Solution
Les sommes des lignes et des colonnes sont des fonctions continues des coefficients. Leur imposer la valeur $1$ donne des conditions fermées. Il en va de même de chaque inégalité $m_{ij}\ge0$. L'intersection de ces fermés est donc fermée. En outre, aucun coefficient ne peut dépasser $1$, puisqu'il figure dans une somme de termes positifs ou nuls égale à $1$. L'ensemble est borné.

Ainsi $\mathcal B_n(\mathbb R)$ est compact en dimension finie, et il n'est pas vide puisque $I_n$ en fait partie. La fonction $f$ est linéaire, donc continue en dimension finie. **Son minimum sur ce compact est atteint.**

### Q5
> [!INDICATION]
> La variation de $f$ ne dépend que des quatre cases du transfert. Développer leurs coûts et observer quels termes s'annulent.

#### Solution
Pour $\Delta=x(E_{ii}+E_{jk}-E_{ik}-E_{ji})$, la linéarité donne $f(M+\Delta)-f(M)=f(\Delta)$. Ainsi
$$\begin{aligned}
f(\Delta)&=x\bigl((a_i-b_i)^2+(a_j-b_k)^2-(a_i-b_k)^2-(a_j-b_i)^2\bigr)\\
&=2x(a_i-a_j)(b_k-b_i).
\end{aligned}$$
Comme $i\le j$, la première différence est positive ou nulle. Comme $i\le k$, la seconde est négative ou nulle. Avec $x\ge0$, on conclut que **le transfert n'augmente pas $f$**. L'argument ne demande aucune inégalité stricte entre valeurs propres.

### Q6
> [!INDICATION]
> Que reste-t-il dans la ligne et la colonne d'un coefficient diagonal déjà égal à $1$ ? Examiner ensuite où se trouve la masse qui manque à $m_{ii}$.

> [!INDICATION]
> Utiliser le transfert de Q5 en choisissant le plus grand $x$ compatible avec la positivité des deux cases débitées. Chercher une quantité entière qui décroît.

#### Solution
Pour $h<i$, le coefficient $m_{hh}=1$ absorbe toute la somme de la ligne $h$ et celle de la colonne $h$. Ces lignes et colonnes sont donc déjà celles de l'identité. Dans la ligne $i$, il manque $1-m_{ii}>0$ sur la diagonale : une case $(i,k)$ avec $k>i$ est strictement positive. De même, il existe $j>i$ tel que $m_{ji}>0$.

Choisissons $x=\min(m_{ik},m_{ji})$. On ajoute $x$ en $(i,i)$ et en $(j,k)$ et on le retranche en $(i,k)$ et en $(j,i)$. Chaque ligne ou colonne touchée gagne exactement ce qu'elle perd. Le choix de $x$ assure la positivité large de tous les coefficients. La matrice reste donc bistochastique et son coût n'augmente pas, par Q5.

Pour justifier l'arrêt, comptons les **cases strictement positives hors diagonale dans la ligne $i$ et dans la colonne $i$**. L'une au moins des deux cases débitées disparaît de ce compte. La case créditée $(j,k)$ est extérieure à la ligne et à la colonne examinées. Le compte diminue donc strictement. Si $m_{ii}$ était encore inférieur à $1$, une nouvelle opération serait possible. Après un nombre fini d'opérations, il vaut donc $1$. **La matrice finale convient**, car aucun des indices antérieurs à $i$ n'a été touché.

> [!METHODE]
> Pour prouver qu'une procédure s'achève en un nombre fini de pas, la croissance d'un réel borné ne suffit pas. Ici, c'est la disparition d'au moins une case positive qui assure l'arrêt.

### Q7
> [!INDICATION]
> Après Q6, reprendre au premier coefficient diagonal qui n'est pas encore fixé. Combien de fois le préfixe déjà fixé peut-il s'allonger ?

#### Solution
Partons de n'importe quel $M$ bistochastique. S'il n'est pas égal à l'identité, Q6 permet d'allonger strictement le préfixe des coefficients diagonaux égaux à $1$, sans augmenter $f$. En au plus $n$ applications, tous les coefficients diagonaux valent $1$. Les contraintes de sommes imposent alors que tous les autres soient nuls.

On est arrivé à $I_n$ avec un coût au plus égal au coût initial. Pour $n=1$, il n'existe d'ailleurs que $I_1$. Puisque $I_n$ est elle-même admissible,
$$\boxed{\min_{M\in\mathcal B_n(\mathbb R)} f(M)=f(I_n)}$$
On n'a pas besoin d'affirmer que le minimiseur est unique.

### I.C

### Q8
> [!INDICATION]
> Revenir à la formule de Q3 : quelle matrice y joue le rôle des coefficients de la forme linéaire $f$ ?

#### Solution
Prenons $S=(p_{ij}^2)_{i,j}$. Ses entrées sont positives ou nulles. La somme de sa ligne $i$ est la norme au carré de la ligne $i$ de $P$, donc vaut $1$ ; il en va de même pour chaque colonne. Ainsi $S$ est bistochastique. Q3 donne sa valeur de coût, tandis que le coût de l'identité ne retient que les termes $i=j$. Par Q7,
$$\boxed{\sum_{i=1}^n(a_i-b_i)^2\le\|A-B\|_F^2}$$

> [!PIEGE]
> La matrice utilisée est celle des **carrés des coefficients**, pas le produit matriciel $P^2$. Le classement des deux spectres est celui qui a permis de signer le transfert de Q5.

## Partie II — Dénombrement des mots bien parenthésés

Pour lire un mot, associer $+1$ à une ouverture et $-1$ à une fermeture. La somme courante, ou hauteur, doit rester positive ou nulle et finir à zéro. Réciproquement, dans ces conditions, on peut associer chaque fermeture à la dernière ouverture encore libre et toutes les ouvertures sont appariées à la fin. Le premier retour à zéro fournit le découpage utile pour la série génératrice.

### II.A

### Q9
> [!INDICATION]
> Construire les mots de gauche à droite. Éliminer un début de mot dès que la hauteur est négative ou qu'il ne reste pas assez de places pour fermer.

#### Solution
À longueur $2$, seule la paire `()` convient. À longueur $4$, la première paire peut se fermer au deuxième ou au quatrième caractère, d'où `()()` et `(())`.

À longueur $6$, classons les possibilités suivant la position de la fermeture de la première parenthèse :

| Position | Mots |
|---|---|
| 2 | `()()()`, `()(())` |
| 4 | `(())()` |
| 6 | `(()())`, `((()))` |

Ces positions épuisent les possibilités, car le premier retour à zéro se fait à un rang pair. Donc **$C_1=1$, $C_2=2$ et $C_3=5$**.

### Q10
> [!INDICATION]
> Oublier la contrainte de parenthésage pour obtenir un majorant simple, puis comparer les valeurs absolues des termes à ceux d'une série géométrique.

#### Solution
Un mot arbitraire de longueur $2n$ sur cet alphabet s'obtient par $2n$ choix entre deux caractères. Les mots qui nous intéressent n'en forment qu'une partie, d'où $C_n\le 4^n$, y compris pour $n=0$. Ainsi $|C_nx^n|\le(4|x|)^n$. Pour $4|x|<1$, la série majorante est convergente, donc la série entière converge absolument. **Le rayon $R$ vérifie $R\ge1/4$.**

> [!PIEGE]
> Un majorant des coefficients fournit un **minorant** du rayon. Il ne prouve pas à lui seul que la série diverge pour $|x|>1/4$.

### Q11
> [!INDICATION]
> Une coupure arbitraire en deux mots bien parenthésés n'est pas unique. Choisir la coupure imposée par la première parenthèse ouvrante.

#### Solution
Lisons le mot jusqu'au premier retour de la hauteur à zéro. La dernière lettre de ce préfixe est la fermeture associée à la toute première ouverture. Entre ces deux lettres, la hauteur, diminuée de $1$, reste positive ou nulle et revient à zéro : l'intérieur est donc un mot bien parenthésé $m$. Le reste $m'$ du mot en est également un.

La décomposition $(m)m'$ est unique ; inversement, deux mots bien parenthésés placés ainsi en donnent toujours un. Une fois fixée la longueur $2i$ de $m$, celle de $m'$ est $2(k-1-i)$, parce qu'une paire a été réservée pour entourer $m$. Les deux choix sont libres. On en déduit
$$\boxed{C_k=\sum_{i=0}^{k-1}C_iC_{k-1-i}}$$
Le choix $C_0=1$ compte correctement un intérieur vide ou un suffixe vide.

### II.B

### Q12
> [!INDICATION]
> Comparer la convolution de Q11 au coefficient de degré $k-1$ d'un produit de séries.

#### Solution
Sur $|x|<1/4$, la convergence absolue autorise le produit de Cauchy. Le coefficient de $x^{k-1}$ dans $F(x)^2$ est la somme des $C_iC_j$ pour $i+j=k-1$. Par Q11, ce coefficient est $C_k$. La multiplication par $x$ donne donc tous les termes de $F$ sauf son terme constant :
$$xF(x)^2=\sum_{k=1}^\infty C_kx^k.$$
Comme $C_0=1$, on a bien **$F(x)=1+xF(x)^2$**.

### Q13
> [!INDICATION]
> Former le carré de la fonction proposée et éliminer $F(x)^2$ à l'aide de Q12, sans diviser par $x$.

#### Solution
En utilisant $xF(x)^2-F(x)=-1$, on trouve
$$\begin{aligned}
(2xF(x)-1)^2&=1+4x\bigl(xF(x)^2-F(x)\bigr)\\
&=1-4x.
\end{aligned}$$
Pour tout $x$ de l'intervalle étudié, $x<1/4$, donc ce carré est strictement positif. **La fonction ne s'annule nulle part sur cet intervalle**, zéro compris.

### Q14
> [!INDICATION]
> La série entière définit une fonction continue sur l'intervalle ouvert de convergence. Utiliser la valeur au centre pour choisir le signe de la racine.

#### Solution
La fonction $g:x\mapsto2xF(x)-1$ est continue et ne s'annule pas d'après Q13. Elle a donc un signe constant sur l'intervalle. Or $g(0)=-1$ : c'est la racine **négative** de $1-4x$ qu'il faut prendre. Pour $x\ne0$, cela donne
$$F(x)=\frac{1-\sqrt{1-4x}}{2x}.$$
En multipliant le numérateur et le dénominateur par $1+\sqrt{1-4x}$, on obtient une expression sans division par $x$. Elle prend en zéro la valeur $C_0$, d'où sur tout l'intervalle
$$\boxed{F(x)=\frac2{1+\sqrt{1-4x}}}$$

### Q15
> [!INDICATION]
> Partir du développement de $(1+z)^\alpha$ autour de zéro. Séparer le signe du coefficient et le produit de facteurs impairs.

#### Solution
Le développement binomial converge sur $|z|<1$ et son coefficient de rang $j$ est $\alpha(\alpha-1)\cdots(\alpha-j+1)/j!$. Pour $\alpha=1/2$ et $z=-u$, le terme constant est $1$. Pour $j\ge1$, les $j-1$ facteurs négatifs du coefficient binomial se combinent au signe $(-1)^j$ : **tous les coefficients non constants sont négatifs**.

En valeur absolue, le numérateur, une fois sorti le facteur $2^{-j}$, est le produit des impairs de $1$ à $2j-3$ (produit vide pour $j=1$). On le tire de $(2j-2)!$ en divisant par le produit des pairs, $2^{j-1}(j-1)!$. Finalement,
$$\boxed{\sqrt{1-u}=1-\sum_{j=1}^\infty\frac{(2j-2)!}{2^{2j-1}(j-1)!\,j!}\,u^j\qquad(|u|<1)}$$
Le rapport des modules des coefficients de rangs $j+1$ et $j$ vaut $(2j-1)/(2j+2)$, donc le rayon est $1$. Le terme linéaire $-u/2$ vérifie le signe et la première puissance de $2$.

### Q16
> [!INDICATION]
> Utiliser l'expression de Q14 avec dénominateur $2x$. Quel terme de la racine contribue à $x^n$ après division par $x$ ?

#### Solution
Dans $1-\sqrt{1-4x}$, le terme constant disparaît et les autres coefficients sont positifs. Diviser par $2x$ décale le degré de $1$. Le coefficient de $x^n$ dans $F$ provient donc du terme de rang $j=n+1$ de Q15, multiplié par $4^{n+1}/2$ en valeur absolue. On obtient
$$\begin{aligned}
C_n&=\frac{4^{n+1}(2n)!}{2\cdot2^{2n+1}n!\,(n+1)!}\\
&=\boxed{\frac{(2n)!}{n!\,(n+1)!}} .
\end{aligned}$$
L'identification est légitime par unicité des coefficients d'une série entière. On retrouve bien $C_0=1$ et $C_3=5$.

> [!METHODE]
> La formule exacte permet aussi de compléter Q10 : le rapport $C_{n+1}/C_n$ tend vers $4$, d'où un rayon exactement égal à $1/4$.

## Partie III — Loi du demi-cercle, cas uniformément borné

Ici $|X_{ij}|\le K$ pour tous les indices. On va d'abord calculer les moments de la densité proposée, puis les comparer aux espérances des moments spectraux. La borne $K$ servira à majorer les termes du développement de la trace, pas à enfermer toutes les valeurs propres dans $[-2,2]$.

### III.A

### Q17
> [!INDICATION]
> Avant de calculer une intégrale sur un segment centré en zéro, examiner la parité de l'intégrande.

#### Solution
La racine $\sqrt{4-x^2}$ est paire. Le facteur $x^{2k+1}$ est impair. Les contributions de $x$ et $-x$ s'annulent donc dans l'intégrale, ce qui donne $\boxed{m_{2k+1}=0}$ pour tout $k\ge0$.

### Q18
> [!INDICATION]
> Choisir pour $t$ un intervalle où $\sin$ est croissante et où le signe de $\cos t$ est connu.

#### Solution
Le changement de variable $x=2\sin t$ envoie $[-\pi/2,\pi/2]$ sur $[-2,2]$. La racine vaut $2|\cos t|$, soit $2\cos t$ sur l'intervalle choisi, et $dx=2\cos t\,dt$. D'où
$$\begin{aligned}
m_0&=\frac2\pi\int_{-\pi/2}^{\pi/2}\cos^2t\,dt\\
&=\frac1\pi\int_{-\pi/2}^{\pi/2}(1+\cos(2t))\,dt\\
&=\boxed{1}.
\end{aligned}$$
Le facteur $1/(2\pi)$ donne donc bien à la densité une masse totale égale à $1$.

### Q19
> [!INDICATION]
> Dans $x^{2k+2}\sqrt{4-x^2}$, réserver un facteur $x$ pour intégrer la racine. Après intégration par parties, faire réapparaître la racine initiale.

#### Solution
Écrivons l'intégrande sous la forme $x^{2k+1}\cdot x\sqrt{4-x^2}$. On dérive $x^{2k+1}$ et on primitive le second facteur en $-(4-x^2)^{3/2}/3$. Cette primitive est nulle aux bornes, de sorte qu'il ne reste que l'intégrale :
$$m_{2k+2}=\frac{2k+1}{6\pi}\int_{-2}^2 x^{2k}(4-x^2)^{3/2}\,dx.$$
Or $(4-x^2)^{3/2}=(4-x^2)\sqrt{4-x^2}$. Les deux termes obtenus après développement ont exactement la forme des moments définis dans l'énoncé. On en tire
$$3m_{2k+2}=(2k+1)(4m_{2k}-m_{2k+2}).$$
Le coefficient de $m_{2k+2}$ après regroupement est $2k+4$, d'où
$$\boxed{m_{2k+2}=\frac{2(2k+1)}{k+2}m_{2k}}$$

### Q20
> [!INDICATION]
> Pour identifier deux suites de termes pairs, comparer leurs valeurs initiales et leurs relations de passage d'un rang au suivant.

#### Solution
La formule de Q16 donne
$$\begin{aligned}
\frac{C_{r+1}}{C_r}&=\frac{(2r+2)(2r+1)}{(r+1)(r+2)}\\
&=\frac{2(2r+1)}{r+2}.
\end{aligned}$$
Ainsi les suites $(m_{2r})_{r\ge0}$ et $(C_r)_{r\ge0}$ vérifient la même récurrence multiplicative. Leurs premiers termes sont égaux à $1$. Par récurrence, **$m_{2r}=C_r$** ; par Q17, **$m_{2r+1}=0$**. L'indice de Catalan est donc la moitié de l'ordre du moment pair.

### III.B

### Q21
> [!INDICATION]
> La somme demandée est symétrique en les valeurs propres. L'exprimer par la trace d'une puissance, puis écrire le coefficient diagonal d'un produit matriciel.

> [!INDICATION]
> Comptabiliser séparément le facteur venant de la moyenne et celui venant de la normalisation de la matrice.

#### Solution
Le théorème spectral donne $\sum_i\Lambda_{i,n}^k=\operatorname{tr}((M_n/\sqrt n)^k)$. Pour vérifier l'intégrabilité, on peut borner chaque valeur propre en module par la norme de Frobenius de la matrice normalisée. Celle-ci vaut au plus $K\sqrt n$ puisque la matrice non normalisée a $n^2$ coefficients de module au plus $K$. Pour $n$ et $k$ fixés, la variable étudiée est donc bornée.

Supposons $k\ge1$. Dans le terme diagonal d'indice $i_1$ de $M_n^k$, les indices intermédiaires sont $i_2,\ldots,i_k$, puis il faut revenir à $i_1$. Pour $\mathbf i=(i_1,\ldots,i_k)$, posons $i_{k+1}=i_1$ et
$$X_{\mathbf i}=\prod_{s=1}^k X_{i_si_{s+1}}.$$
Le facteur de normalisation de la puissance est $n^{-k/2}$ ; celui de la moyenne est $n^{-1}$. En prenant l'espérance d'une somme finie, on a donc
$$\begin{aligned}
L_n(e_k)&=\frac1{n^{1+k/2}}\mathbb E[\operatorname{tr}(M_n^k)]\\
&=\frac1{n^{1+k/2}}\sum_{\mathbf i\in[n]^k}\mathbb E[X_{\mathbf i}].
\end{aligned}$$
À l'ordre zéro, on s'arrête à la trace de $I_n$, égale à $n$. Cela donne **$L_n(e_0)=1$** sans avoir à définir un produit d'arêtes. Si l'on parle de parcours de longueur zéro, il reste encore à choisir son sommet de départ.

### Q22
> [!INDICATION]
> Choisir d'abord un alphabet de sommets, puis un mot de longueur $k$ sur cet alphabet. Pour un majorant, on peut oublier une contrainte dans la deuxième étape.

#### Solution
Un cycle à $\ell$ sommets distincts détermine un ensemble de $\ell$ étiquettes parmi $[n]$. Pour chaque tel ensemble, il y a $\ell^k$ suites de $k$ étiquettes si l'on n'exige plus que toutes soient utilisées. Il n'y a aucun choix supplémentaire pour le terme de fermeture du cycle : c'est nécessairement le premier.

Pour $\ell\le n$, le nombre cherché est ainsi majoré par $\binom n\ell\ell^k$, donc par **$n^\ell\ell^k$**. Si $\ell>n$, il est nul. Le point important pour la suite est l'exposant $\ell$ de $n$, non la précision de la constante.

### Q23
> [!INDICATION]
> Majorer le poids de chaque cycle indépendamment de ses sommets. Comparer ensuite la puissance de $n$ du dénombrement au dénominateur de Q21.

#### Solution
La borne uniforme donne $|\mathbb E[X_{\mathbf i}]|\le K^k$. Pour les cycles à exactement $\ell$ sommets, le numérateur de la somme à majorer est donc au plus $K^k n^\ell\ell^k$. Notons $d=\lfloor(k+1)/2\rfloor$. Après sommation et normalisation,
$$\begin{aligned}
\frac1{n^{1+k/2}}\sum_{|\mathbf i|\le d}|\mathbb E[X_{\mathbf i}]|
&\le K^k\sum_{\ell=1}^d \ell^k n^{\ell-1-k/2}\\
&\le K^k n^{-1/2}\sum_{\ell=1}^d\ell^k .
\end{aligned}$$
En effet, même pour la plus grande valeur autorisée de $\ell$, l'exposant de $n$ est au plus $-1/2$. La dernière somme ne dépend que de $k$, **la limite est donc zéro**.

> [!METHODE]
> Dans une somme de moments, séparer le nombre de configurations et le poids d'une configuration. Une puissance de $n$ perdue dans le dénombrement peut suffire à éliminer toute une famille.

### Q24
> [!INDICATION]
> L'indépendance porte sur les arêtes non ordonnées. Isoler la variable correspondant à l'arête qui n'est utilisée qu'une fois.

#### Solution
Soit $\{u,v\}$ cette arête et prenons $u\le v$. Le produit s'écrit $X_{\mathbf i}=X_{uv}Y$, où $Y$ ne dépend que de variables du triangle supérieur d'indices différents de $(u,v)$. Cela utilise la symétrie pour remplacer un éventuel $X_{ba}$ avec $a<b$ par $X_{ab}$. Par indépendance mutuelle, $X_{uv}$ est indépendante de $Y$. Les produits sont intégrables dans cette partie. Ainsi
$$\mathbb E[X_{\mathbf i}]=\mathbb E[X_{uv}]\,\mathbb E[Y].$$
Le premier facteur est nul par centrage, donc **tout cycle de $\mathcal A_k$ a un poids nul**. Une boucle $\{u,u\}$ présente une seule fois se traite de la même façon.

### Q25
> [!INDICATION]
> Introduire le nombre d'arêtes distinctes. Le relier d'une part aux découvertes de sommets, d'autre part au nombre total de traversées.

#### Solution
Notons $a$ le nombre d'arêtes distinctes et $v$ le nombre de sommets distincts. Après le sommet initial, chacune des $v-1$ découvertes de sommets nécessite une première traversée d'arête. Ces découvertes utilisent des arêtes distinctes, donc $v-1\le a$.

Dans $\mathcal C_k$, chaque arête a été parcourue au moins deux fois et l'une d'elles au moins une fois de plus. Il faut donc au minimum $2a+1$ traversées. Il en résulte $a\le(k-1)/2$ et
$$\boxed{v\le\frac{k+1}{2}}$$
C'est précisément le seuil de négligibilité obtenu en Q23.

### Q26
> [!INDICATION]
> Compter la longueur totale d'un cycle de $\mathcal B_k$ à partir des multiplicités, puis examiner séparément les deux autres classes.

#### Solution
Si un cycle est dans $\mathcal B_k$, chacune de ses arêtes distinctes compte pour deux dans sa longueur. Cette longueur est nécessairement paire. Pour $k$ impair, **$\mathcal B_k$ est vide**.

Dans la somme de Q21, les termes de $\mathcal A_k$ sont nuls, et tous les cycles de $\mathcal C_k$ entrent dans la somme de Q23 grâce à Q25. Même la somme normalisée des valeurs absolues de leurs poids tend vers zéro. Il ne reste donc aucune contribution à la limite :
$$\boxed{\lim_{n\to\infty}L_n(e_k)=0\qquad(k\text{ impair})}$$
La loi du coefficient $X_{ij}$ n'a pas besoin d'être symétrique autour de zéro pour obtenir ce résultat.

### Q27
> [!INDICATION]
> À un instant intermédiaire du parcours, comparer chaque seconde traversée à la première traversée de la même arête.

#### Solution
Écrivons $k=2r$. Pour un cycle de $\mathcal B_{2r}$, le mot contient une paire de signes par arête distincte, soit $r$ ouvertures et $r$ fermetures au total. Dans un préfixe quelconque, chaque fermeture désigne une arête qui a déjà eu son ouverture. Deux fermetures ne peuvent pas désigner la même arête. Le nombre de fermetures du préfixe est donc toujours majoré par le nombre d'ouvertures.

Ce sont les deux conditions de bon parenthésage : hauteur positive ou nulle à chaque instant et hauteur finale nulle. **Le mot obtenu est bien parenthésé et a longueur $k$.** L'hypothèse de $r+1$ sommets sera surtout utile pour le décodage du mot.

### Q28
> [!INDICATION]
> Comparer le nombre de premières traversées au nombre de sommets à découvrir après le départ. Une première traversée peut-elle alors conduire à un sommet déjà vu ?

> [!INDICATION]
> Tenir la liste des arêtes traversées une fois mais pas encore deux. Quelle forme a cette liste, du point de départ jusqu'au sommet courant ?

#### Solution
Il y a $r$ premières traversées et $r$ nouveaux sommets à découvrir après le sommet initial. Comme chaque découverte nécessite une première traversée, **toute ouverture mène à un sommet neuf**. En particulier, une boucle est impossible dans ce cas d'égalité.

Montrons que les arêtes en attente de seconde traversée forment, dans l'ordre des ouvertures non refermées, un chemin simple du sommet de départ au sommet courant. Au départ, ce chemin est vide. En cas d'ouverture, un sommet neuf est ajouté à l'extrémité, donc le chemin reste simple. En cas de fermeture, il faut emprunter une arête en attente incidente au sommet courant : on ne peut pas utiliser une arête déjà parcourue deux fois. À l'extrémité du chemin, seule sa dernière arête convient. Le parcours la remonte et le chemin perd sa dernière arête. Cela prouve la propriété par récurrence.

Il reste à choisir les **étiquettes**. Fixons le mot et une liste ordonnée de $r+1$ étiquettes distinctes. On part de la première, on utilise l'étiquette neuve suivante à chaque ouverture, et on recule d'un cran sur le chemin à chaque fermeture. Le bon parenthésage interdit de reculer sur un chemin vide et impose le retour final au départ. On construit ainsi exactement un cycle admissible ; inversement, ce cycle redonne la liste dans son ordre de découverte. Par exemple, pour `(()())` et la liste $a,b,c,d$, le parcours est $a,b,c,b,d,b,a$.

Pour $n\ge r+1$, le nombre de listes, donc de cycles pour **un** mot, vaut
$$\boxed{n(n-1)\cdots(n-r)}$$
Il est nul si $n<r+1$.

> [!PIEGE]
> Le cycle de l'énoncé est une suite avec un premier terme désigné, pas une classe de suites modulo rotation. Il ne faut pas diviser ce décompte par la longueur du cycle.

### Q29
> [!INDICATION]
> Dans $\mathcal B_{2r}$, isoler les cycles ayant le plus grand nombre possible de sommets. Pour chacun, calculer l'espérance du produit avant de sommer.

#### Solution
Dans $\mathcal B_{2r}$, le nombre d'arêtes distinctes vaut $r$, donc le nombre de sommets est au plus $r+1$ par l'argument de découverte de Q25. Pour un tel cycle, le produit contient un carré par arête. Les variables attachées aux arêtes distinctes sont indépendantes, et leur moment d'ordre deux vaut $1$ puisque leur variance vaut $1$ et leur moyenne est nulle. Le poids $\mathbb E[X_{\mathbf i}]$ est donc exactement $1$.

Répartissons les termes :

- Les poids des cycles de $\mathcal A_{2r}$ sont nuls.
- Les cycles de $\mathcal C_{2r}$ et ceux de $\mathcal B_{2r}$ à au plus $r$ sommets ont une contribution normalisée tendant vers zéro, par Q23 et Q25.
- Les cycles à $r+1$ sommets de $\mathcal B_{2r}$ se répartissent entre les $C_r$ mots ; pour chaque mot, Q28 donne le même nombre de cycles.

Il s'ensuit, pour $n>r$,
$$L_n(e_{2r})=C_r\prod_{j=0}^r\left(1-\frac jn\right)+o(1).$$
Le produit a un nombre fixé de facteurs, tous de limite $1$. Ainsi **$L_n(e_{2r})\to C_r=m_{2r}$**. Pour $r=0$, l'égalité avec $1$ est déjà exacte à tout rang $n$.

### III.C

### Q30
> [!INDICATION]
> Un polynôme est une combinaison linéaire **finie** des fonctions déjà traitées.

#### Solution
Écrivons $P=\sum_{k=0}^d c_ke_k$. Les fonctions $L_n$ sont linéaires sur les polynômes dans le cas borné. Les limites de Q26 pour les impairs et de Q29 pour les pairs sont les moments $m_k$ calculés en Q20. Le passage à la limite se fait dans une somme finie :
$$\begin{aligned}
\lim_{n\to\infty} L_n(P)&=\sum_{k=0}^d c_k m_k\\
&=\frac1{2\pi}\int_{-2}^2P(x)\sqrt{4-x^2}\,dx.
\end{aligned}$$
On connaît donc la convergence pour tous les polynômes ; le passage à des fonctions plus générales demande encore de contrôler les valeurs propres éloignées.

### III.D

### Q31
> [!INDICATION]
> Sur l'événement de dépassement, fabriquer un facteur supérieur ou égal à $1$ à partir de $|\Lambda_{i,n}|/A$.

#### Solution
Lorsque $|x|\ge A$, multiplier $|x|^p$ par $(|x|/A)^{p+2q}$ ne peut que l'augmenter. L'exposant ainsi obtenu au numérateur est $2(p+q)$, donc un exposant pair. Si $|x|<A$, le terme à contrôler est nul à cause de l'indicatrice. On a ainsi sur toute la droite
$$|x|^p\mathbf{1}_{\{|x|\ge A\}}\le A^{-p-2q}|x|^{2(p+q)}.$$
L'inégalité est valable pour chaque valeur propre, sans aucune indépendance entre valeurs propres. Après somme et espérance, elle donne
$$\boxed{\mathbb E\left[\sum_{|\Lambda_{i,n}|\ge A}|\Lambda_{i,n}|^p\right]\le A^{-p-2q}\mathbb E\left[\sum_{i=1}^n|\Lambda_{i,n}|^{2(p+q)}\right]}$$

### Q32
> [!INDICATION]
> Majorer le moment limite en utilisant le support de la densité. Quel choix de $q$ rend cette borne petite ? Appliquer ensuite la convergence des moments à l'ordre choisi.

#### Solution
Posons
$$T_{n,p}(A)=\frac1n\mathbb E\left[\sum_{|\Lambda_{i,n}|\ge A}|\Lambda_{i,n}|^p\right].$$
En divisant Q31 par $n$, on obtient
$$0\le T_{n,p}(A)\le A^{-p-2q}L_n(e_{2(p+q)}).$$
À $p,q$ fixés, le majorant tend par Q30 vers $A^{-p-2q}m_{2(p+q)}$. Sur $[-2,2]$, le monôme qui définit ce moment est au plus $2^{2(p+q)}$. La masse totale valant $1$, on obtient
$$A^{-p-2q}m_{2(p+q)}\le\frac{4^p}{A^p}\left(\frac4{A^2}\right)^q.$$
Pour $\varepsilon>0$, choisissons $q$ tel que cette borne soit inférieure à $\varepsilon/2$. Ce choix est possible puisque $4/A^2<1$. Pour ce $q$ fixé et $n$ assez grand, le majorant de $T_{n,p}(A)$ est inférieur à $\varepsilon$. Ainsi **$T_{n,p}(A)$ tend vers zéro**.

> [!PIEGE]
> Les moments spectraux ont été calculés à ordre fixé. Une fois $q$ choisi en fonction de $\varepsilon$, la convergence de Q30 donne un rang à partir duquel le majorant est assez petit.

### Q33
> [!INDICATION]
> Comparer chaque monôme du polynôme à son monôme dominant en valeur absolue lorsque $|x|>1$.

#### Solution
Avec $P(x)=\sum_{j=0}^p c_jx^j$, l'inégalité triangulaire donne
$$|f(x)-P(x)|\le\|f\|_\infty+\sum_{j=0}^p|c_j||x|^j.$$
Si $|x|\ge A>2$, les facteurs $1$ et $|x|^j$ sont tous majorés par $|x|^p$. Une constante qui convient est donc
$$\boxed{D=\|f\|_\infty+\sum_{j=0}^p|c_j|}$$
Elle est indépendante du point $x$ et de la taille de la matrice. Seule l'écriture jusqu'au degré $p$ intervient, avec éventuellement des coefficients nuls. En particulier, $p=0$ convient pour tout polynôme constant, y compris le polynôme nul.

### Q34
> [!INDICATION]
> Reconnaître, dans le majorant de Q33 sommé sur les valeurs propres extérieures, la quantité traitée en Q32.

#### Solution
Appliquons Q33 seulement aux indices tels que $|\Lambda_{i,n}|\ge A$, là où sa majoration est valide. Après sommation et normalisation,
$$\frac1n\mathbb E\left[\sum_{|\Lambda_{i,n}|\ge A}|f-P|(\Lambda_{i,n})\right]\le D T_{n,p}(A).$$
Pour $P$ fixé, $D$ et $p$ sont fixés. Le membre de droite tend vers zéro par Q32 ; le membre de gauche est positif ou nul. **La contribution extérieure de l'erreur d'approximation tend donc vers zéro.**

### III.E

### Q35
> [!INDICATION]
> Le théorème d'approximation polynomiale s'applique sur un segment. Choisir un segment contenant le support de la densité et partager l'erreur spectrale en deux morceaux.

> [!INDICATION]
> Intercaler la moyenne spectrale du polynôme et son intégrale limite entre les deux quantités à comparer.

#### Solution
Fixons $A>2$. Pour $\varepsilon>0$, la fonction $f$ est continue sur le segment $[-A,A]$. Le théorème de Weierstrass donne un polynôme $P$ tel que $\sup_{[-A,A]}|f-P|\le\varepsilon$. On a trois erreurs à estimer :
$$|L_n(f)-L(f)|\le L_n(|f-P|)+|L_n(P)-L(P)|+L(|P-f|).$$

Dans le premier terme, chaque valeur propre de module inférieur à $A$ donne une erreur au plus $\varepsilon$. Comme on divise par $n$, leur contribution totale est au plus $\varepsilon$. Pour les valeurs propres restantes, Q34 donne une contribution qui tend vers zéro. Le deuxième terme tend vers zéro par Q30. Enfin, le troisième ne fait intervenir que $[-2,2]$, inclus dans le segment d'approximation, et $L(1)=1$ : il est au plus $\varepsilon$.

Pour $n$ assez grand, la somme des deux contributions qui tendent vers zéro est au plus $\varepsilon$. On obtient alors $|L_n(f)-L(f)|\le3\varepsilon$. Comme $\varepsilon$ est arbitraire, **la loi du demi-cercle est démontrée pour les coefficients uniformément bornés.**

> [!METHODE]
> Le polynôme dépend de la précision demandée. Il faut le fixer avant de faire tendre $n$ vers l'infini : les estimations extérieures n'ont pas été établies uniformément sur tous les polynômes.

## Partie IV — Loi du demi-cercle, cas général

On n'a plus de borne commune ni nécessairement de moments d'ordre supérieur à deux. L'idée est de modifier chaque coefficient sur la même expérience aléatoire : la matrice initiale et la matrice modifiée pourront ainsi être soustraites avant de prendre l'espérance.

### IV.A

### Q36
> [!INDICATION]
> Écrire l'espérance comme une série sur les valeurs prises par $X$. Quelle série positive contrôle l'erreur de troncature ?

#### Solution
L'existence d'une espérance finie pour la variable discrète réelle $X$ signifie que la famille de termes $t\mathbb P(X=t)$ est absolument sommable. L'erreur de troncature vérifie
$$\left|\mathbb E[X]-\mathbb E[X\mathbf{1}_{|X|\le C}]\right|\le\sum_{|t|>C}|t|\mathbb P(X=t).$$
Pour tout $\varepsilon>0$, on peut choisir un ensemble **fini** de valeurs de $X$ en dehors duquel la somme de droite, sans la restriction de seuil, est au plus $\varepsilon$. Pour $C$ assez grand, toutes les valeurs de cet ensemble sont dans $[-C,C]$. La somme restante est donc au plus $\varepsilon$. Cela prouve **la convergence vers $\mathbb E[X]$ de l'espérance tronquée**.

### Q37
> [!INDICATION]
> Exprimer une variance à l'aide de deux moments. Ne pas oublier que les seuils pour $|X|$ et pour $X^2$ ne s'écrivent pas de la même manière.

#### Solution
Posons $X=X_{ij}$ et $Y_C=X\mathbf{1}_{|X|\le C}$. Par Q36, $\mu_C=\mathbb E[Y_C]$ tend vers $\mathbb E[X]=0$. Le moment d'ordre deux de $X$ est fini et vaut $1$. Comme $Y_C^2=X^2\mathbf{1}_{X^2\le C^2}$, la même question appliquée à $X^2$ donne $\mathbb E[Y_C^2]\to1$. Ainsi
$$\sigma_{ij}(C)^2=\mathbb E[Y_C^2]-\mu_C^2\longrightarrow1.$$
En prenant la racine positive, on trouve **$\sigma_{ij}(C)\to1$**. Les valeurs de $\mu_C$ et de $\sigma_{ij}(C)$ sont communes à tous les indices puisqu'elles ne dépendent que de la loi.

### Q38
> [!INDICATION]
> Pour un seuil fixé, décrire la transformation comme une fonction déterministe d'un coefficient. Vérifier séparément le dénominateur, la borne et l'indépendance.

#### Solution
Notons $\sigma_C$ la valeur commune des écarts-types. La limite de Q37 fournit un seuil au-delà duquel $\sigma_C>1/2$, simultanément pour tous les coefficients. La renormalisation est donc définie. Elle soustrait la moyenne exacte de $Y_C$ puis divise par son écart-type exact : **la nouvelle variable est centrée et de variance $1$**.

On a $|Y_C|\le C$ et $|\mu_C|\le C$. Ainsi
$$|\widehat X_{ij}(C)|\le\frac{2C}{\sigma_C}.$$
C'est bien une borne uniforme en $(i,j)$ à $C$ fixé. Enfin la transformation est la même fonction de $X_{ij}$ pour chaque couple. Elle conserve la symétrie $X_{ij}=X_{ji}$ et l'égalité des lois. Les images de variables mutuellement indépendantes par des fonctions déterministes appliquées séparément sont mutuellement indépendantes. Cela s'applique à toute sous-famille finie du triangle supérieur.

> [!PIEGE]
> Il ne s'agit pas d'une moyenne ou d'un écart-type calculés sur les coefficients observés de la matrice : $\mu_C$ et $\sigma_C$ sont déterministes. C'est pourquoi la transformation ne mélange pas les coefficients.

### Q39
> [!INDICATION]
> Noter séparément ce que garde la troncature et ce qu'elle enlève. Leurs espérances sont reliées par le centrage de la variable initiale.

#### Solution
Gardons $X=X_{ij}$ et posons $T_C=X\mathbf{1}_{|X|>C}$, la partie enlevée. L'égalité $X=Y_C+T_C$ et la nullité de $\mathbb E[X]$ donnent $\mu_C=-\mathbb E[T_C]$. Le numérateur de la variable renormalisée s'écrit donc
$$Y_C-\mu_C=X-T_C+\mathbb E[T_C].$$
En divisant par $\sigma_C$ puis en retranchant le résultat à $X$, on obtient
$$\boxed{X_{ij}-\widehat X_{ij}(C)=(1-\sigma_C^{-1})X_{ij}+\sigma_C^{-1}(T_C-\mathbb E[T_C])}$$
La première erreur provient du changement d'échelle ; la seconde est la partie enlevée, après centrage.

### Q40
> [!INDICATION]
> Pour majorer le carré d'une somme, il n'est pas nécessaire de calculer son terme croisé. Chercher une borne faisant intervenir le moment d'ordre deux de la partie enlevée.

#### Solution
Par Q39 et $(a+b)^2\le2a^2+2b^2$, on a
$$\mathbb E[(X_{ij}-\widehat X_{ij}(C))^2]\le2(1-\sigma_C^{-1})^2\mathbb E[X_{ij}^2]+2\sigma_C^{-2}\operatorname{Var}(T_C).$$
Le premier terme tend vers zéro par Q37 et $\mathbb E[X_{ij}^2]=1$. Pour le second, la variance est majorée par $\mathbb E[T_C^2]$. Or
$$\mathbb E[T_C^2]=\mathbb E[X_{ij}^2]-\mathbb E[X_{ij}^2\mathbf{1}_{|X_{ij}|\le C}],$$
qui tend vers zéro par Q36 appliquée au carré. Le facteur $\sigma_C^{-2}$ reste borné. **L'espérance du carré de l'écart tend donc vers zéro.** Cet argument n'a pas supposé $T_C$ indépendant de $X_{ij}$.

### IV.B

### Q41
> [!INDICATION]
> Comparer d'abord les deux moyennes pour une issue fixée. Comment passer d'une somme de modules de différences de valeurs propres à la somme de leurs carrés ?

> [!INDICATION]
> Vérifier à quelles matrices s'applique exactement l'inégalité de la partie I : les valeurs propres du sujet sont celles des matrices normalisées.

#### Solution
Écrivons $\widehat L_{n,C}(h)=n^{-1}\mathbb E[\sum_i h(\widehat\Lambda_{i,n})]$. Ici $f$ est lipschitzienne mais pas forcément bornée. Vérifions l'intégrabilité. Par le théorème spectral et la symétrie de $M_n$,
$$\begin{aligned}
L_n(e_2)&=\frac1{n^2}\mathbb E[\|M_n\|_F^2]\\
&=\frac1{n^2}\sum_{i,j=1}^n\mathbb E[X_{ij}^2]\\
&=1.
\end{aligned}$$
La même identité vaut pour $\widehat L_{n,C}$. Les valeurs propres ont donc, à $n$ fixé, des moments d'ordre deux finis, et aussi des moments absolus d'ordre un finis. La majoration $|f(x)|\le|f(0)|+K|x|$ assure l'existence des espérances.

Pour une réalisation donnée, notons $d_i=|\Lambda_{i,n}-\widehat\Lambda_{i,n}|$. La moyenne des écarts en image par $f$ est majorée par $K n^{-1}\sum_i d_i$. Cauchy-Schwarz, appliquée aux $d_i$ et aux $n$ nombres $1$, donne
$$\frac1n\sum_i d_i\le\frac1{\sqrt n}\left(\sum_i d_i^2\right)^{1/2}.$$
Par Q8 pour $M_n/\sqrt n$ et $\widehat M_n(C)/\sqrt n$, dont les spectres sont rangés dans le même ordre,
$$\left(\sum_i d_i^2\right)^{1/2}\le\frac1{\sqrt n}\|M_n-\widehat M_n(C)\|_F.$$
Il reste à prendre l'espérance. Le module de la différence des espérances est au plus l'espérance de la moyenne des modules, donc
$$\boxed{|L_n(f)-\widehat L_{n,C}(f)|\le\frac K n\mathbb E[\|M_n-\widehat M_n(C)\|_F]}$$

> [!METHODE]
> Le facteur $1/n$ du majorant vient de deux facteurs $1/\sqrt n$ différents : l'un compare la moyenne arithmétique à la moyenne quadratique, l'autre est l'échelle spectrale de l'énoncé.

### Q42
> [!INDICATION]
> Comparer l'espérance d'une norme à la racine de l'espérance de son carré. Quelle est l'erreur quadratique pour chacune des $n^2$ cases ?

> [!INDICATION]
> Fixer d'abord le seuil de troncature pour appliquer la partie III. Examiner si l'erreur de comparaison dépend encore de $n$.

#### Solution
Définissons $\delta_C=\sqrt{\mathbb E[(X_{11}-\widehat X_{11}(C))^2]}$. Comme les coefficients initiaux sont de même loi et que leur transformation est identique, chaque case contribue pour $\delta_C^2$ dans l'espérance du carré de la norme de Frobenius de la différence. Il y a $n^2$ cases, si bien que
$$\mathbb E[\|M_n-\widehat M_n(C)\|_F^2]=n^2\delta_C^2.$$
Cette égalité utilise la linéarité de l'espérance, **pas** une indépendance entre les $n^2$ cases. Cauchy-Schwarz donne $\mathbb E[\|M_n-\widehat M_n(C)\|_F]\le n\delta_C$. Q41 majore ainsi l'écart entre les deux moyennes spectrales par $K\delta_C$, uniformément en $n$.

Maintenant $f$ est en outre bornée. Pour $\varepsilon>0$, Q40 permet de choisir $C$ assez grand pour que $K\delta_C\le\varepsilon/2$. On prend aussi $C$ assez grand pour que les coefficients modifiés remplissent, par Q38, toutes les hypothèses de la partie III.

Pour ce $C$ fixé, Q35 donne $\widehat L_{n,C}(f)\to L(f)$. Pour $n$ assez grand, l'écart correspondant est donc au plus $\varepsilon/2$. Par l'inégalité triangulaire, $|L_n(f)-L(f)|\le\varepsilon$. **La convergence est acquise pour toute fonction lipschitzienne bornée.**

### IV.C

### Q43
> [!INDICATION]
> Sur un segment, on peut approcher une fonction continue par interpolation affine. Quelle information manque-t-il pour que cette approximation suffise à comparer les moyennes sur toute la droite ?

> [!INDICATION]
> Construire une fonction test lipschitzienne, nulle sur $[-2,2]$, qui majore l'indicatrice de l'extérieur d'un segment un peu plus grand.

#### Solution
Fixons $R>2$. Pour mesurer la part de valeurs propres hors de $[-R,R]$, prenons la fonction
$$\chi_R(x)=\min\left(1,\max\left(0,\frac{|x|-2}{R-2}\right)\right).$$
Elle est bornée, lipschitzienne, nulle sur $[-2,2]$ et égale à $1$ pour $|x|\ge R$. Son intégrale limite est donc nulle. Q42 et la positivité de $L_n$ donnent
$$L_n(\mathbf{1}_{\{|x|\ge R\}})\le L_n(\chi_R)\longrightarrow0.$$
Cet argument n'invoque pas la convergence pour l'indicatrice, qui n'est pas continue.

Soit maintenant $f$ continue bornée. Sur $[-R,R]$, elle est uniformément continue. Pour $\varepsilon>0$, prenons une subdivision assez fine pour que l'oscillation de $f$ sur chaque sous-intervalle soit au plus $\varepsilon$. Soit $g$ la fonction qui interpole ses valeurs aux nœuds par des segments et que l'on prolonge constamment de chaque côté. Les valeurs interpolées sont comprises entre les deux valeurs aux nœuds. Ainsi $\|g\|_\infty\le\|f\|_\infty$ sur toute la droite et $|f-g|\le\varepsilon$ sur le segment. De plus, $g$ est globalement lipschitzienne : on peut prendre le maximum des valeurs absolues des pentes de ses finitement nombreux morceaux.

Dans $L_n(|f-g|)$, la contribution du segment vaut au plus $\varepsilon$. Celle de l'extérieur est majorée par $2\|f\|_\infty L_n(\mathbf{1}_{\{|x|\ge R\}})$ et tend vers zéro. Dans $L(|f-g|)$, il n'y a que le segment à considérer, donc l'erreur est au plus $\varepsilon$. Entre les deux s'insère $|L_n(g)-L(g)|$, qui tend vers zéro par Q42.

Pour $n$ assez grand, la somme de la contribution extérieure et de cet écart est au plus $\varepsilon$. L'inégalité triangulaire donne alors $|L_n(f)-L(f)|\le3\varepsilon$. Comme $\varepsilon$ est arbitraire, cela démontre
$$\boxed{\lim_{n\to\infty}\mathbb E\left[\frac1n\sum_{i=1}^n f(\Lambda_{i,n})\right]=\frac1{2\pi}\int_{-2}^2 f(x)\sqrt{4-x^2}\,dx}$$

> [!METHODE]
> Une autre façon de traiter l'extérieur est d'utiliser le calcul exact $L_n(e_2)=1$ de Q41 : la proportion moyenne de valeurs propres de module supérieur à $R$ est au plus $1/R^2$, uniformément en $n$. Avec cette borne, on choisit un grand $R$ avant de construire l'interpolation.

## Bilan

- **Comparer deux spectres.** Les bases orthonormées donnent une matrice de passage ; les carrés de ses coefficients donnent une matrice bistochastique. Le transfert de Q5 explique pourquoi apparier les valeurs propres dans le même ordre minimise le coût quadratique.
- **Calculer un moment de trace.** Il faut distinguer les sommets, les arêtes non ordonnées et leurs multiplicités. Le nombre de sommets règle la puissance de $n$ ; les multiplicités règlent l'espérance du produit. À l'ordre dominant, une ouverture découvre un sommet et une fermeture impose le chemin du retour.
- **Étendre une classe de fonctions tests.** Une approximation uniforme sur un segment ne dit rien à elle seule sur les valeurs propres extérieures. En Q35, les moments pairs contrôlent l'extérieur malgré la croissance du polynôme. En Q43, une fonction de coupure suffit parce que les fonctions comparées sont bornées.
- **Identifier la portée du résultat.** La loi obtenue décrit la limite de la répartition spectrale **en moyenne**. Elle ne donne ici ni convergence presque sûre ni limite de la plus grande valeur propre.

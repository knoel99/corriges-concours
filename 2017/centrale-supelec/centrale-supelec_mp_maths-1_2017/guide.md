# Centrale-Supélec MP — Maths 1 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

**Sur la partie symétrique d’une matrice** — Ce problème de 4 heures, calculatrices autorisées, repose sur une distinction : la forme quadratique $x\mapsto x^\top Ax$ ne voit que $A_s$, alors que ni le déterminant ni les valeurs propres de $A$ ne sont en général ceux de $A_s$. Jusqu’où la connaissance de cette partie symétrique permet-elle de conclure ?

- **I — Résultats préliminaires.** Projection orthogonale, théorème spectral réel, racine carrée d’une matrice définie positive. La caractérisation des parties symétriques des matrices orthogonales demande en outre de raisonner sur les espaces propres, pas seulement sur les valeurs propres.
- **II — Matrices $F$-singulières.** On traduit une condition géométrique par un noyau, puis par un déterminant. Les calculs pour un hyperplan se réutilisent en codimension deux. Il importe de distinguer les colonnes qui engendrent $F^\perp$ des vecteurs testés dans $F$.
- **III — Matrices positivement stables.** On passe sur $\mathbb C$, puis d’une équation différentielle scalaire à une équation matricielle. La dernière intégrale construit un produit scalaire adapté à $A$.

**Organisation possible :** 50 minutes pour I, 1 h 30 pour II, 1 h 25 pour III, puis 15 minutes de relecture. Les parties II et III sont largement indépendantes. Si la fin de I.C résiste, on peut aborder II.A ; si un calcul par blocs bloque la progression en II, les exemples de III.A et la récurrence de III.B restent accessibles. Les repères Q1 à Q53 comptent séparément les items a), b), c) ; le repère d’origine ouvre chaque solution.

## Partie I — Résultats préliminaires

On utilise deux produits scalaires différents : $\operatorname{tr}(M^\top N)$ sur les matrices, et $x^\top y$ sur les colonnes réelles. La norme $\|\cdot\|_2$ du sujet est celle du premier produit scalaire, c’est-à-dire la norme de Frobenius.

### I.A — Distance de $A$ à $A_s$

### Q1
> [!INDICATION]
> Partir de la décomposition fournie par l’énoncé. Pour l’orthogonalité, chercher ce que devient le produit scalaire si l’on transpose sous la trace.

#### Solution
**I.A.1)** L’écriture $M=M_s+M_a$ donne la somme des deux espaces. Une matrice appartenant à leur intersection vérifie à la fois $M^\top=M$ et $M^\top=-M$, donc est nulle : la somme est directe.

Pour $S^\top=S$ et $K^\top=-K$, le produit scalaire vaut $\operatorname{tr}(SK)$. Or
$$
\begin{aligned}
\operatorname{tr}(SK)&=\operatorname{tr}((SK)^\top)\\
&=-\operatorname{tr}(KS)\\
&=-\operatorname{tr}(SK).
\end{aligned}
$$
Les sous-espaces sont donc **orthogonaux et supplémentaires**. Les $n(n-1)/2$ coefficients strictement au-dessus de la diagonale déterminent ceux du dessous. La diagonale apporte $n$ degrés de liberté dans le cas symétrique, aucun dans le cas antisymétrique. On trouve respectivement **$n(n+1)/2$ et $n(n-1)/2$**.

### Q2
> [!INDICATION]
> Dans le triangle de sommets $A,S,A_s$, identifier les deux différences qui appartiennent aux espaces de Q1.

#### Solution
**I.A.2)** Le vecteur matriciel $A-A_s=A_a$ est antisymétrique, tandis que $A_s-S$ est symétrique. Le théorème de Pythagore donne donc la distance exacte :
$$\|A-S\|_2^2=\|A-A_s\|_2^2+\|A_s-S\|_2^2.$$
Le dernier terme est positif ou nul, et nul seulement pour $S=A_s$. **$A_s$ est l’unique matrice symétrique la plus proche de $A$.**

> [!METHODE]
> Pour prouver qu’un candidat est la meilleure approximation dans un sous-espace, vérifier qu’il appartient au sous-espace et que l’erreur lui est orthogonale. Pythagore fournit alors à la fois l’inégalité et le cas d’égalité.

### I.B — Valeurs propres de $A_s$

### Q3
> [!INDICATION]
> Écrire la forme quadratique dans une base orthonormée propre. Pour le sens réciproque, il suffit de bien choisir les vecteurs tests.

#### Solution
**I.B.1)** Le théorème spectral fournit une base orthonormée $(e_i)$ de vecteurs propres de $A_s$. Si $x=\sum_i x_i e_i$ et $A_se_i=\lambda_i e_i$, l’orthonormalité donne
$$x^\top A_sx=\sum_{i=1}^n\lambda_i x_i^2.$$
Si tous les $\lambda_i$ sont positifs ou nuls, la somme est positive ou nulle pour tout $x$. S’ils sont strictement positifs, la somme est strictement positive dès qu’un $x_i$ est non nul. Pour les réciproques, évaluer en $x=e_i$ : on récupère $\lambda_i$ avec le signe prescrit. Cela prouve **le critère de positivité et celui de positivité stricte**.

### Q4
> [!INDICATION]
> Pour un vecteur propre de $A$, examiner le scalaire $x^\top Ax$. Que vaut la contribution de la partie antisymétrique ?

> [!INDICATION]
> Normaliser le vecteur avant d’utiliser l’expression obtenue en Q3.

#### Solution
**I.B.2)** Pour toute colonne réelle, $x^\top A_ax$ est un scalaire égal à sa transposée. L’antisymétrie le rend donc égal à son opposé : il est nul. Si $Ax=\lambda x$ avec $\lambda$ réelle, on peut choisir un vecteur propre réel de norme $1$. On obtient
$$\lambda=x^\top A_sx.$$
Dans la base propre de Q3, ce nombre est la somme des $\lambda_i x_i^2$, avec des poids $x_i^2$ positifs ou nuls de somme $1$. D’où
$$\boxed{\min\operatorname{sp}_{\mathbb R}(A_s)\leq\lambda\leq\max\operatorname{sp}_{\mathbb R}(A_s)}$$
Si $A_s$ est définie positive, le membre de gauche est strictement positif. En particulier $0$ est exclu du spectre de $A$, ce qui suffit pour **l’inversibilité**.

> [!PIEGE]
> On n’a pas supposé $A$ diagonalisable ni son spectre entièrement réel. Pour l’inversibilité, seule la valeur propre éventuelle $0$ importe.

### Q5
> [!INDICATION]
> Construire une racine dans une base propre de $A_s$. Pour l’unicité, partir au contraire d’une racine inconnue $C$.

> [!INDICATION]
> Toute matrice commute avec son carré. Étudier alors $C$ sur un espace propre de $A_s$, même si cet espace est de dimension supérieure à un.

#### Solution
**I.B.3.a)** Écrivons $A_s=PDP^\top$ avec $P$ orthogonale et $D$ diagonale de coefficients $\lambda_i>0$. Posons
$$B=P\operatorname{diag}(\sqrt{\lambda_1},\ldots,\sqrt{\lambda_n})P^\top.$$
Cette matrice est symétrique, a des valeurs propres strictement positives et vérifie $B^2=A_s$.

Soit maintenant $C$ une solution dans $\mathcal S_n^{++}(\mathbb R)$. Puisqu’elle commute avec $A_s=C^2$, chaque espace propre $E_\lambda$ de $A_s$ est stable par $C$. Sur cet espace, la restriction de $C$ est encore symétrique définie positive. Chacune de ses valeurs propres $\mu$ vérifie $\mu^2=\lambda$ et $\mu>0$. La restriction est donc diagonalisable avec pour seule valeur propre $\sqrt\lambda$, autrement dit c’est $\sqrt\lambda I$. Cela détermine $C$ sur toute la somme directe des $E_\lambda$ : **$C=B$**.

### Q6
> [!INDICATION]
> Chercher une factorisation de $A$ avec une copie de la racine carrée à gauche et une autre à droite. Que reste-t-il entre les deux ?

#### Solution
**I.B.3.b)** La matrice $B$ de Q5 est inversible. Multiplier $A=B^2+A_a$ à gauche et à droite par $B^{-1}$ donne
$$B^{-1}AB^{-1}=I_n+B^{-1}A_aB^{-1}.$$
Le dernier terme, noté $Q$, est antisymétrique : la transposition conserve les facteurs extrêmes et change le signe du facteur central. Ainsi $A=B(I_n+Q)B$. Comme $\det(B)^2=\det(A_s)$, on obtient
$$\boxed{\det A=\det(A_s)\det(I_n+Q)}$$

> [!METHODE]
> Il s’agit d’une congruence, non d’une similitude. Employer le même facteur symétrique des deux côtés permet de ramener $A_s$ à l’identité tout en conservant l’antisymétrie de l’autre terme.

### Q7
> [!INDICATION]
> Pour évaluer le carré du déterminant de $I_n+Q$, multiplier cette matrice par sa transposée.

> [!INDICATION]
> Pour retrouver le signe perdu en élevant au carré, relier $I_n+Q$ à $I_n$ par un chemin de matrices dont le noyau est facile à étudier.

#### Solution
**I.B.3.c)** Comme $Q^\top=-Q$, les termes linéaires se simplifient :
$$(I_n+Q)^\top(I_n+Q)=I_n+Q^\top Q.$$
Pour tout $x$, la forme quadratique de $Q^\top Q$ vaut $\|Qx\|^2$. Ses valeurs propres sont donc positives ou nulles. Les valeurs propres de $I_n+Q^\top Q$ sont au moins égales à $1$, d’où $|\det(I_n+Q)|\geq1$.

Reste le signe. Pour $0\leq t\leq1$ et $x\ne0$, le scalaire $x^\top(I_n+tQ)x$ vaut $\|x\|^2>0$. La matrice $I_n+tQ$ est donc inversible. Son déterminant est continu en $t$ et vaut $1$ en $0$ ; il reste positif. Finalement $\det(I_n+Q)\geq1$, et Q6 donne **$\det A\geq\det(A_s)$**.

**Complément.** L’égalité impose que toutes les valeurs propres de $Q^\top Q$ soient nulles. Cette matrice symétrique est alors nulle, donc $Q=0$ : l’égalité a lieu exactement lorsque $A$ est symétrique.

### Q8
> [!INDICATION]
> Développer le produit suggéré avant de prendre le déterminant. Ne pas distribuer le déterminant sur une somme.

#### Solution
**I.B.4)** Notons $A^{-\top}=(A^{-1})^\top$. On a
$$
\begin{aligned}
A(A^{-1})_sA^\top
&=\tfrac12 A(A^{-1}+A^{-\top})A^\top\\
&=\tfrac12(A^\top+A)\\
&=A_s.
\end{aligned}
$$
Les déterminants de $A$ et de $A^\top$ sont égaux, d’où
$$\boxed{(\det A)^2\det((A^{-1})_s)=\det(A_s)}$$

> [!METHODE]
> Conserver aussi l’identité matricielle : $(A^{-1})_s=A^{-1}A_sA^{-\top}$. Elle transporte la positivité définie par changement de variable dans la forme quadratique. Elle ne signifie pas que $(A^{-1})_s$ est l’inverse de $A_s$.

### I.C — Partie symétrique des matrices orthogonales

### Q9
> [!INDICATION]
> Prendre cette fois un vecteur propre de $A_s$, puis utiliser la conservation de la norme par $A$.

#### Solution
**I.C.1)** Soit $A_sx=\lambda x$ avec $x$ unitaire réel. La disparition de la partie antisymétrique donne $\lambda=x^\top Ax$. Par Cauchy-Schwarz,
$$|\lambda|\leq\|x\|\,\|Ax\|.$$
Les deux normes valent $1$. Ainsi **toutes les valeurs propres de $A_s$ appartiennent à $[-1,1]$**.

### Q10
> [!INDICATION]
> Essayer une diagonale dont un coefficient vaut $1$. Cette valeur laisse-t-elle de la place aux autres coefficients de la même colonne d’une matrice orthogonale ?

#### Solution
**I.C.2)** Prenons $S=\operatorname{diag}(1,0)$. Son spectre est bien inclus dans l’intervalle. Si $A_s=S$, alors $A$ diffère de $S$ par une matrice antisymétrique, donc s’écrit
$$A=\begin{pmatrix}1&-a\\a&0\end{pmatrix}.$$
La première colonne doit être de norme $1$ si $A$ est orthogonale. Cela force $a=0$, mais la seconde colonne serait de norme $0$. **Cette matrice $S$ n’a donc pas d’antécédent orthogonal.**

### Q11
> [!INDICATION]
> Dans le plan, calculer la partie symétrique d’une rotation. Chercher à reproduire cette construction sur les espaces propres dont parle l’hypothèse de parité.

#### Solution
**I.C.3.a)** Le théorème spectral décompose l’espace en somme orthogonale des espaces propres de $S$. Sur $E_1$ et $E_{-1}$, les applications respectives $I$ et $-I$ donnent déjà la partie symétrique voulue.

Pour $-1<\lambda<1$, groupons par paires les vecteurs d’une base orthonormée de $E_\lambda$. Sur le plan de chaque paire, utilisons la rotation de cosinus $\lambda$ et de sinus $\sqrt{1-\lambda^2}$ :
$$R_\lambda=\begin{pmatrix}\lambda&-\sqrt{1-\lambda^2}\\\sqrt{1-\lambda^2}&\lambda\end{pmatrix}.$$
Les colonnes sont orthonormées, et la demi-somme de ce bloc et de sa transposée est $\lambda I_2$. La juxtaposition des blocs est orthogonale. Le retour à la base canonique par une matrice orthogonale $P$ préserve aussi les parties symétriques, puisque $(PMP^\top)_s=PM_sP^\top$. On obtient donc **$A\in O_n(\mathbb R)$ avec $A_s=S$**.

### Q12
> [!INDICATION]
> L’orthogonalité fait de $A^\top$ une matrice qui commute avec $A$. Qu’en résulte-t-il pour $S$ et $K=A_a$ ?

> [!INDICATION]
> Restreindre l’identité issue de $A^\top A=I_n$ à $E_\lambda$, puis prendre le déterminant sur cet espace réel.

#### Solution
**I.C.3.b)** Par Q9, le spectre de $S$ est dans $[-1,1]$. Comme $A$ commute avec $A^{-1}=A^\top$, les matrices $S$ et $K$, combinaisons linéaires de ces deux matrices, commutent. Le produit $(S-K)(S+K)=I_n$ se simplifie alors en $S^2-K^2=I_n$.

La commutation assure que $K$ agit sur $E_\lambda$ : pour $x$ dans cet espace, $S(Kx)=K(Sx)=\lambda Kx$. Si $d=\dim E_\lambda$, on obtient sur cet espace
$$(K_{|E_\lambda})^2=(\lambda^2-1)I_{E_\lambda}.$$
Le déterminant à gauche est le carré d’un réel. À droite, il vaut $(\lambda^2-1)^d$. Lorsque $|\lambda|<1$, ce nombre serait négatif pour $d$ impair. **La dimension est donc paire.** Aux deux extrémités de l’intervalle, l’argument n’impose pas de parité, en accord avec Q11.

## Partie II — Matrices $F$-singulières

La condition porte sur deux objets : $X$ doit appartenir à $F$, mais c’est **son image** $AX$ qui doit être orthogonale à $F$. Elle n’exige pas que $F$ soit stable par $A$.

### II.A — Cas où $F$ est un hyperplan

### Q13
> [!INDICATION]
> Quel est le seul vecteur orthogonal à tous les vecteurs de l’espace euclidien ?

#### Solution
**II.A.1)** Dire que $Z^\top AX=0$ pour tout $Z\in E_n$, c’est dire que $AX\in E_n^\perp$. Ce dernier espace est nul ; on peut également choisir $Z=AX$ et obtenir $\|AX\|^2=0$. Il existe donc un tel $X\ne0$ exactement lorsque le noyau de $A$ est non trivial, **c’est-à-dire lorsque $A$ est singulière**.

### Q14
> [!INDICATION]
> Remplacer le quantificateur « pour tout $Z\in H$ » par une appartenance à l’orthogonal de $H$.

#### Solution
**II.A.2)** Puisque $N$ est normal et unitaire, $H=N^\perp$ et $H^\perp=\mathbb RN$. La condition sur $AX$ est donc simplement $AX\in\mathbb RN$. En conservant les conditions sur $X$, on trouve **l’existence de $X\in H$ non nul et de $\lambda\in\mathbb R$ tels que $AX=\lambda N$**. Le réel $\lambda$ peut être nul à ce stade.

### Q15
> [!INDICATION]
> Introduire le coefficient de la normale comme inconnue supplémentaire. Vérifier qu’une solution non nulle du système augmenté ne peut pas être portée par cette seule inconnue.

#### Solution
**II.A.3)** L’action de la matrice bordée est
$$A_N\begin{pmatrix}X\\t\end{pmatrix}=\begin{pmatrix}AX+tN\\N^\top X\end{pmatrix}.$$
La dernière ligne s’annule exactement pour $X\in H$. La première ligne donne alors l’équation de Q14 avec $\lambda=-t$. Si $X=0$, l’annulation de la première ligne donne $tN=0$, donc $t=0$. Ainsi une solution non nulle du système fournit bien un témoin non nul dans $H$. Réciproquement, un témoin de Q14 fournit le couple $(X,-\lambda)$ dans le noyau. **Les deux singularités sont équivalentes.**

### Q16
> [!INDICATION]
> Chercher une matrice triangulaire supérieure par blocs. Choisir sa dernière colonne pour annuler le bloc supérieur droit du produit.

#### Solution
**II.A.4)** On suppose maintenant $A$ inversible. Pour produire $I_n$ en haut à gauche, on choisit $B_1=A^{-1}$ et $B_3=0$. Avec $B_4=1$, l’annulation en haut à droite exige $AB_2+N=0$. D’où
$$B=\begin{pmatrix}A^{-1}&-A^{-1}N\\0&1\end{pmatrix}.$$
La ligne inférieure de $A_N$ est $(N^\top,0)$, ce qui donne exactement
$$A_N B=\begin{pmatrix}I_n&0\\N^\top A^{-1}&-N^\top A^{-1}N\end{pmatrix}.$$

### Q17
> [!INDICATION]
> Utiliser les blocs diagonaux de chacun des deux produits triangulaires obtenus, sans oublier le déterminant du multiplicateur $B$.

#### Solution
**II.A.5)** Le déterminant de $B$ est $\det A^{-1}$. Celui du produit $A_NB$ est le scalaire $-N^\top A^{-1}N$ puisque son premier bloc diagonal est l’identité. Par multiplicativité,
$$\boxed{\det A_N=-(N^\top A^{-1}N)\det A}$$
Le facteur $\det A$ ne s’annule pas ici ; toute la question de singularité se ramène donc à un scalaire.

### Q18
> [!INDICATION]
> Le déterminant nul de la matrice symétrique fournit un vecteur. L’utiliser comme normale, et non comme vecteur de l’hyperplan.

#### Solution
**II.A.6)** Prenons $N$ unitaire dans le noyau de $(A^{-1})_s$ et posons $H=N^\perp$. Comme pour toute forme quadratique réelle, la partie antisymétrique de $A^{-1}$ ne contribue pas :
$$N^\top A^{-1}N=N^\top(A^{-1})_sN=0.$$
Ainsi $\det A_N=0$ par Q17. L’équivalence de Q15 montre que **$A$ est $H$-singulière**.

> [!PIEGE]
> On utilise ici « vecteur du noyau $\Rightarrow$ forme quadratique nulle ». L’implication inverse n’est pas vraie pour une matrice symétrique quelconque : la forme de $\operatorname{diag}(1,-1)$ s’annule en $(1,1)^\top$.

### Q19
> [!INDICATION]
> Rechercher dans la partie I l’identité qui concerne la partie symétrique de l’inverse.

#### Solution
**II.A.7)** Q8 exprime $\det(A_s)$ comme le produit de $(\det A)^2$ et de $\det((A^{-1})_s)$. Le premier facteur étant non nul, l’hypothèse $\det(A_s)=0$ entraîne exactement l’hypothèse de Q18. **Il existe donc un hyperplan de singularité.**

### Q20
> [!INDICATION]
> Deux voies sont possibles : examiner la forme quadratique de l’inverse sur la normale, ou bien choisir un vecteur test particulier dans la définition.

#### Solution
**II.A.8)** Par Q4, $A$ est inversible. L’identité de Q8 donne, pour une normale unitaire $N$,
$$N^\top A^{-1}N=(A^{-\top}N)^\top A_s(A^{-\top}N).$$
Le vecteur $A^{-\top}N$ n’est pas nul, donc le membre de droite est strictement positif. Q17 et Q15 montrent que **$A$ est $H$-régulière**, quelle que soit la normale.

La voie directe consiste à supposer $X$ témoin de singularité : parmi les tests $Z\in H$ figure $Z=X$. On aurait alors $X^\top A_sX=0$ avec $X\ne0$, ce qui contredit la positivité définie. Cet argument ne dépend en fait pas de la dimension de $H$.

### II.B — Exemple

### Q21
> [!INDICATION]
> Avant de développer le déterminant, regarder les deux dernières entrées de la dernière ligne. Une addition de colonnes peut simplifier cette ligne.

#### Solution
**II.B.1)** On effectue $C_2\leftarrow C_2+C_3$, opération qui conserve le déterminant :
$$\begin{pmatrix}2-\mu&\mu-1&\mu\\-1&1&\mu-1\\0&0&1\end{pmatrix}.$$
Le développement suivant la dernière ligne donne
$$\det A(\mu)=(2-\mu)\cdot1-(-1)(\mu-1)=1.$$
**Aucun réel $\mu$ ne rend $A(\mu)$ singulière.**

### Q22
> [!INDICATION]
> Moyenner les coefficients symétriques deux à deux ; le coefficient d’indice $(2,3)$ reçoit aussi une contribution de la dernière ligne.

> [!INDICATION]
> Une fois obtenu le polynôme du déterminant, exploiter la racine annoncée $\mu=1$ pour le factoriser.

#### Solution
**II.B.2)** La diagonale ne change pas. En particulier, les deux coefficients $\mu-1$ et $-1$ donnent une moyenne $(\mu-2)/2$. Ainsi
$$S=A(\mu)_s=\begin{pmatrix}2-\mu&-1&\mu/2\\-1&2-\mu&(\mu-2)/2\\\mu/2&(\mu-2)/2&1\end{pmatrix}.$$
Pour détailler le calcul, posons $m=2-\mu$, de sorte que $S_{23}=-m/2$. Le développement donne
$$
\begin{aligned}
\det S&=m^2-1-\frac{m}{4}(\mu^2+m^2)+\frac{\mu m}{2}\\
&=\tfrac12(\mu^3-3\mu^2+2)\\
&=\tfrac12(\mu-1)\big((\mu-1)^2-3\big).
\end{aligned}
$$
Les trois paramètres demandés **$1$, $1-\sqrt3$ et $1+\sqrt3$** sont donc les seuls qui annulent ce déterminant. Cela ne contredit pas Q21 : $S$ et $A(\mu)$ ne sont pas la même matrice.

### Q23
> [!INDICATION]
> Pour $\mu=1$, une somme de deux colonnes de $A(1)$ donne un vecteur particulièrement simple. Chercher un plan qui contienne le vecteur de départ et soit normal au vecteur d’arrivée.

#### Solution
**II.B.3)** Les colonnes 1 et 2 ont pour somme $-e_3$. Autrement dit, pour $u=e_1+e_2$,
$$A(1)u=-e_3.$$
Or $u$ appartient au plan $H=e_3^\perp$, tandis que son image est orthogonale à ce plan. Par Q14, **le plan d’équation $x_3=0$ convient**. Le vecteur $u$ est un témoin de $H$-singularité, pas un vecteur du noyau de $A(1)$.

### II.C — Cas où $F$ est de dimension $n-2$

### Q24
> [!INDICATION]
> Reprendre Q14 : combien de coefficients faut-il maintenant pour décrire un vecteur de $F^\perp$ ?

#### Solution
**II.C.1)** Les colonnes $N_1,N_2$ forment une base de $F^\perp$, pas nécessairement orthonormée. La condition $Z^\top AX=0$ pour tout $Z\in F$ signifie que $AX$ est dans leur espace engendré. Ainsi **$A$ est $F$-singulière exactement lorsqu’il existe $X\in F$ non nul et deux réels $\lambda_1,\lambda_2$ tels que**
$$AX=\lambda_1N_1+\lambda_2N_2.$$

### Q25
> [!INDICATION]
> Interpréter les deux lignes du bas comme des contraintes sur $X$. Où intervient l’indépendance de $N_1$ et $N_2$ ?

#### Solution
**II.C.2)** Pour $t\in\mathbb R^2$, le système homogène bordé est
$$\begin{pmatrix}A&N\\N^\top&0\end{pmatrix}\begin{pmatrix}X\\t\end{pmatrix}=\begin{pmatrix}AX+Nt\\N^\top X\end{pmatrix}=0.$$
Le bloc du bas dit que $X$ est orthogonal à $N_1$ et $N_2$, donc appartient à $F$. Le bloc du haut dit que $AX$ est une combinaison des normales. Si $X=0$, on a $Nt=0$ ; comme $N$ a deux colonnes indépendantes, $t=0$. Un élément non nul du noyau fournit donc un $X$ comme en Q24. Inversement, pour tout témoin de Q24, prendre pour $t$ les opposés des deux coefficients. On obtient **l’équivalence avec la singularité de $A_N$**.

### Q26
> [!INDICATION]
> Adapter Q16 en vérifiant les tailles : le scalaire libre du dernier bloc y représentait l’identité sur l’espace des coefficients des normales.

#### Solution
**II.C.3)** On veut que le premier bloc diagonal du produit soit $I_n$ et le bloc supérieur droit nul. Comme $A$ est inversible, les choix $B_1=A^{-1}$ et $B_2=-A^{-1}N$ réalisent ces conditions en prenant $B_3=0$ et $B_4=I_2$. On vérifie le produit :
$$\begin{pmatrix}A&N\\N^\top&0\end{pmatrix}\begin{pmatrix}A^{-1}&-A^{-1}N\\0&I_2\end{pmatrix}=\begin{pmatrix}I_n&0\\N^\top A^{-1}&-N^\top A^{-1}N\end{pmatrix}.$$
Le bloc inférieur droit est désormais une matrice d’ordre $2$.

### Q27
> [!INDICATION]
> Un signe moins devant une matrice d’ordre $r$ multiplie son déterminant par quel facteur ?

#### Solution
**II.C.4)** La matrice multiplicatrice de Q26 est triangulaire par blocs de déterminant $(\det A)^{-1}$. La matrice produit a pour déterminant $\det(-N^\top A^{-1}N)$. Ici on change le signe de **deux** lignes : le facteur est $(-1)^2=1$. Il en résulte
$$\boxed{\det A_N=\det A\,\det(N^\top A^{-1}N)}$$

### Q28
> [!INDICATION]
> Chercher un changement de colonnes entre $P$ et $P'$ qui absorbe $A^{-1}$. Une transposition du résultat ne change pas son déterminant.

#### Solution
**II.C.5)** Étant donné $P$ de rang $2$, posons $P'=A^{-1}P$. Puisque $A$ est inversible, $P'$ reste de rang $2$ ; réciproquement tout $P'$ de rang $2$ est obtenu ainsi, en partant de $P=AP'$. Calculons :
$$
\begin{aligned}
P^\top A^{-1}P
&=(AP')^\top A^{-1}(AP')\\
&=P'^\top A^\top P'\\
&=(P'^\top AP')^\top.
\end{aligned}
$$
La transposition préserve le déterminant. **Ce changement bijectif conserve donc la valeur du déterminant**, ce qui est plus fort que l’équivalence de nullité demandée.

### Q29
> [!INDICATION]
> Écrire les quatre coefficients de la petite matrice. Les contributions de $A_a$ dans les deux coefficients hors diagonale ont des signes opposés.

#### Solution
**II.C.6)** Notons $u=N'_1$, $v=N'_2$. Sur la diagonale n’interviennent que $a=u^\top A_su$ et $b=v^\top A_sv$. Hors diagonale, posons $c=u^\top A_sv$ et $d=u^\top A_av$. La symétrie donne $v^\top A_su=c$, l’antisymétrie $v^\top A_au=-d$. D’où
$$N'^\top AN'=\begin{pmatrix}a&c+d\\c-d&b\end{pmatrix}.$$
Le déterminant vaut $ab-(c+d)(c-d)$. En revenant aux vecteurs :
$$\boxed{\det(N'^\top AN')=(u^\top A_su)(v^\top A_sv)-(u^\top A_sv)^2+(u^\top A_av)^2}$$

### Q30
> [!INDICATION]
> Dans Q29, les trois facteurs qui dépendent de $A_s$ évoquent une inégalité de produit scalaire. Vérifier la condition de stricte inégalité.

> [!INDICATION]
> Reprendre le changement de colonnes précis de Q28 : la seule équivalence abstraite de nullité ne donnerait pas le signe.

#### Solution
**II.C.7)** La matrice $A_s$ symétrique définie positive permet de munir $\mathbb R^n$ du produit scalaire $\langle u,v\rangle_s=u^\top A_sv$. Prenons pour $u,v$ les colonnes de $A^{-1}N$. Elles sont linéairement indépendantes, car celles de $N$ le sont et $A^{-1}$ est inversible. Ainsi Cauchy-Schwarz donne
$$\langle u,u\rangle_s\langle v,v\rangle_s-\langle u,v\rangle_s^2>0.$$
Le dernier terme de la formule de Q29 est le carré d’un réel, donc positif ou nul. Le déterminant associé à $A^{-1}N$ et à $A$ est donc strictement positif. Q28 l’identifie au déterminant demandé :
$$\boxed{\det(N^\top A^{-1}N)>0}$$

### Q31
> [!INDICATION]
> Relier le petit déterminant, le déterminant bordé et la définition géométrique à l’aide des équivalences déjà établies.

#### Solution
**II.C.8)** Avec $A_s$ définie positive, $A$ est inversible par Q4. Pour toute base de $F^\perp$, Q30 assure que le second facteur du déterminant bordé de Q27 est non nul. Donc $A_N$ est inversible et, par Q25, **$A$ est $F$-régulière**. Le raisonnement s’applique à tous les sous-espaces de codimension deux.

### II.D — Exemple

### Q32
> [!INDICATION]
> Réutiliser le plan trouvé en Q23. Que représente $N'^\top A N'$ si les colonnes de $N'$ sont deux vecteurs de la base canonique ?

#### Solution
**II.D.1)** Prenons $N'=(e_1\ e_2)$. On extrait ainsi les deux premières lignes et colonnes de $A(1)$ :
$$N'^\top A(1)N'=\begin{pmatrix}1&-1\\-1&1\end{pmatrix}.$$
Les colonnes sont opposées : **le déterminant est nul**. Plus généralement, prendre n’importe quelle base du plan $x_3=0$ revient à remplacer $N'$ par $N'C$ avec $C$ inversible d’ordre $2$. Le déterminant est multiplié par $(\det C)^2$ et reste nul.

**Complément : caractérisation au rang deux.** Si une autre matrice $N'$ de rang deux convient, son plan de colonnes $P$ contient un $w\ne0$ tel que $A(1)w\in P^\perp$ : prendre $w=N'y$ pour $y\ne0$ dans le noyau de $N'^\top A(1)N'$. En particulier $w^\top A(1)w=0$. Or, d’après Q22,
$$w^\top A(1)w=(w_1-w_2+w_3/2)^2+3w_3^2/4.$$
Il faut donc que $w$ soit proportionnel à $e_1+e_2$. Son image étant un multiple non nul de $e_3$, on retrouve nécessairement $P=e_3^\perp$.

### Q33
> [!INDICATION]
> Sur une droite engendrée par $u$, tous les vecteurs tests sont proportionnels à $u$. Reprendre le témoin de Q23.

#### Solution
**II.D.2)** Pour $F=\mathbb Ru$, la condition de singularité se ramène à $u^\top Au=0$. En effet, si cette égalité tient, $X=u$ convient pour tous les tests $Z=cu$. Or $u=e_1+e_2$ a pour image $-e_3$, orthogonale à $u$. La droite cherchée est donc par exemple
$$\boxed{F=\mathbb R(1,1,0)^\top}$$

### II.E — Cas général

### Q34
> [!INDICATION]
> Commencer avec une base de $F^\perp$. Quand $A$ est inversible, comment paramétrer tous les vecteurs dont l’image est dans $F^\perp$ ?

> [!INDICATION]
> Il reste à imposer l’appartenance de ces vecteurs à $F$. Écrire cette deuxième condition sur les paramètres, puis identifier la transposée de la matrice obtenue.

#### Solution
**II.E.1)** On reprend le cadre $A$ inversible de la réduction en II.C ; cette hypothèse sera automatique dès II.E.2. Soit $N$ la matrice d’une base de $F^\perp$ en colonnes. Elle a $p$ colonnes indépendantes. Posons
$$\boxed{N'=A^{-1}N}$$
La matrice $N'$ est bien dans $\mathcal G_{n,p}(\mathbb R)$. La condition $AX\in F^\perp$ signifie que $AX=Ny$, soit $X=N'y$. Ce $X$ est non nul exactement pour $y\ne0$. Il reste à imposer $X\in F$, soit $N^\top N'y=0$. Comme $N=AN'$, on obtient
$$N^\top N'=N'^\top A^\top N'=(N'^\top AN')^\top.$$
Il existe un $y$ non nul dans le noyau de cette matrice si et seulement si son déterminant est nul. On a ainsi démontré **une équivalence**, qui servira en Q38.

> [!PIEGE]
> Ici $p$ est la **codimension** de $F$ : $N'$ ne désigne pas en général une base de $F$. Si l’on ne suppose pas $A$ inversible, le critère demandé avec $p$ colonnes n’est pas valable en général. Par exemple, pour $A=\operatorname{diag}(1,0,0)$ et $F=\mathbb R e_1$, $A$ est $F$-régulière, alors que toute compression d’ordre $p=2$ a un déterminant nul, par le rang. Sans hypothèse sur $A$, on peut toujours tester directement $\det(U^\top AU)$ avec pour colonnes de $U$ une base de $F$, donc avec $n-p$ colonnes.

### Q35
> [!INDICATION]
> La forme quadratique demandée est celle de $A$ calculée sur un autre vecteur. Justifier que ce vecteur n’est pas nul.

#### Solution
**II.E.2)** Prenons $x\in\mathbb R^p$ non nul. Les colonnes de $N'$ sont indépendantes, donc $y=N'x\ne0$. Par associativité du produit et annulation de la partie antisymétrique,
$$
\begin{aligned}
x^\top N'^\top AN'x&=y^\top Ay\\
&=y^\top A_sy\\
&>0.
\end{aligned}
$$
La dernière ligne utilise précisément l’hypothèse nouvelle $A_s\in\mathcal S_n^{++}(\mathbb R)$.

### Q36
> [!INDICATION]
> Pour une valeur propre réelle, appliquer Q35 à un vecteur propre réel associé. Ne pas supposer que la petite matrice est symétrique.

#### Solution
**II.E.3)** Posons $D=N'^\top AN'$. Si $\lambda$ est une valeur propre réelle de $D$, le noyau réel de $D-\lambda I_p$ contient un $x\ne0$. En multipliant $Dx=\lambda x$ à gauche par $x^\top$, on trouve
$$\lambda=\frac{x^\top D x}{\|x\|^2}>0.$$
**Toutes les valeurs propres réelles sont strictement positives** ; cela ne dit pas encore qu’il n’y a que des valeurs propres réelles.

### Q37
> [!INDICATION]
> Dans le produit des racines du polynôme caractéristique, regrouper les racines non réelles en tenant compte de leurs multiplicités.

#### Solution
**II.E.4)** Le déterminant est le produit de toutes les valeurs propres complexes comptées avec multiplicité. Les facteurs réels sont positifs au sens strict par Q36. Le polynôme caractéristique étant à coefficients réels, une valeur propre non réelle $\lambda$ et sa conjuguée ont la même multiplicité ; chaque paire apporte $|\lambda|^2>0$. D’où **$\det(N'^\top AN')>0$**, sans hypothèse de diagonalisabilité.

### Q38
> [!INDICATION]
> Utiliser les deux sens du critère de Q34. Quel sous-espace non nul n’est pas couvert par l’intervalle indiqué pour $p$ ?

#### Solution
**II.E.5)** Pour tout $F$ de codimension $p$ entre $1$ et $n-1$, le déterminant de la matrice de Q34 est strictement positif par Q37. Il n’y a donc pas de témoin de $F$-singularité. Pour le sous-espace restant, $F=E_n$, la régularité signifie l’inversibilité de $A$, déjà acquise en Q4. **La conclusion vaut pour tout $F\ne\{0\}$.**

> [!METHODE]
> Pour retrouver cette conclusion sans calcul, tester un prétendu témoin $X$ contre lui-même : $X^\top AX$ devrait être nul. La partie déterminantielle du problème donne davantage que cette contradiction : elle permet aussi de reconnaître des sous-espaces de singularité lorsque $A_s$ n’est pas définie positive.

## Partie III — Matrices positivement stables

Le sens du mot « positive » change d’objet : la stabilité positive porte sur **la partie réelle des valeurs propres complexes**. Elle ne suppose ni symétrie ni diagonalisabilité. On écrira $X^*=\overline X^\top$ pour une colonne complexe.

### III.A — Exemples

### Q39
> [!INDICATION]
> Distinguer les deux configurations possibles des racines d’un polynôme réel de degré deux.

#### Solution
**III.A.1)** Le polynôme caractéristique est $z^2-\operatorname{tr}(A)z+\det A$. Si ses deux racines sont réelles, le déterminant strictement positif impose qu’elles soient non nulles et de même signe. La trace strictement positive impose alors que ce signe soit positif. La réciproque est immédiate par somme et produit.

Si les racines sont non réelles, elles sont de la forme $\lambda,\bar\lambda$. Le déterminant vaut $|\lambda|^2>0$ et la trace $2\Re\lambda$. La trace est alors strictement positive exactement dans le cas stable. Ainsi, **en dimension deux, le critère est $\operatorname{tr}A>0$ et $\det A>0$**.

### Q40
> [!INDICATION]
> Une matrice triangulaire permet de fixer son spectre tout en laissant libre un coefficient hors diagonale. L’associer à une matrice triangulaire dans l’autre sens.

#### Solution
**III.A.2.a)** Prenons
$$A=\begin{pmatrix}1&3\\0&1\end{pmatrix},$$
et pour $B$ sa transposée. Les deux matrices triangulaires ont seulement la valeur propre $1$, mais leur somme est
$$A+B=\begin{pmatrix}2&3\\3&2\end{pmatrix}.$$
Sa trace est positive, mais son déterminant vaut $4-9=-5$. Par Q39, **la somme n’est pas nécessairement positivement stable**. Ici les directions hors diagonale choisies font apparaître une valeur propre négative dans la somme.

### Q41
> [!INDICATION]
> Partir d’une valeur propre de la somme, pas de deux valeurs propres choisies séparément. Utiliser la commutation pour trouver un sous-espace stable.

> [!INDICATION]
> Sur un espace complexe non nul, un endomorphisme possède toujours au moins un vecteur propre.

#### Solution
**III.A.2.b)** Fixons une valeur propre complexe $\nu$ de $A+B$ et son espace propre $E$. De $A(A+B)=(A+B)A$, on déduit que $E$ est stable par $A$. L’endomorphisme induit par $A$ sur $E$ possède un vecteur propre $x\ne0$, soit $Ax=\lambda x$. Puisque $x\in E$,
$$Bx=(A+B)x-Ax=(\nu-\lambda)x.$$
Or $\lambda$ est valeur propre de $A$ et $\nu-\lambda$ est valeur propre de $B$. Leurs parties réelles sont strictement positives, donc celle de leur somme $\nu$ aussi. **$A+B$ est positivement stable.**

> [!PIEGE]
> La commutation n’autorise pas à écrire que le spectre de la somme contient toutes les sommes possibles de deux valeurs propres. L’argument construit un vecteur propre commun pour la décomposition de la valeur propre $\nu$ considérée.

### Q42
> [!INDICATION]
> Développer le produit en séparant les colonnes réelles $Y,Z$. Identifier les deux termes qui portent un facteur $i$.

#### Solution
**III.A.3.a)** Pour $X=Y+iZ$, la ligne conjuguée-transposée est $Y^\top-iZ^\top$. On calcule
$$X^*AX=Y^\top AY+Z^\top AZ+i(Y^\top AZ-Z^\top AY).$$
Tous les produits figurant à droite, hors facteur $i$, sont réels. La partie réelle est donc
$$\Re(X^*AX)=Y^\top A_sY+Z^\top A_sZ.$$
Les deux termes sont positifs ou nuls, et l’un au moins est strictement positif lorsque $X\ne0$. C’est la **stricte positivité demandée**.

> [!PIEGE]
> Sur $\mathbb C$, $X^\top X$ peut être nul pour un vecteur non nul. La conjugaison dans $X^*AX$ est essentielle ; c’est elle qui produit le signe « plus » devant $Z^\top AZ$.

### Q43
> [!INDICATION]
> Tester le résultat précédent sur un vecteur propre complexe. Quel réel positif peut-on mettre en facteur ?

#### Solution
**III.A.3.b)** Pour toute valeur propre complexe $\lambda$, il existe $X\ne0$ tel que $AX=\lambda X$. La multiplication à gauche par $X^*$ donne $X^*AX=\lambda X^*X$. Le scalaire $X^*X$ est la somme des carrés des modules des coefficients, donc est réel strictement positif. Par Q42,
$$\Re\lambda=\frac{\Re(X^*AX)}{X^*X}>0.$$
Ainsi **$A$ est positivement stable**. L’argument ne demande pas de choisir une base de vecteurs propres.

### Q44
> [!INDICATION]
> Réutiliser la matrice triangulaire de Q40. Le grand coefficient hors diagonale reste-t-il sans effet après symétrisation ?

#### Solution
**III.A.4)** Pour cette matrice, le spectre est $\{1\}$ mais
$$A_s=\begin{pmatrix}1&3/2\\3/2&1\end{pmatrix}.$$
Le vecteur $(1,-1)^\top$ est propre pour la valeur $1-3/2=-1/2$. **La stabilité positive n’entraîne donc pas que $A_s$ soit définie positive.**

### III.B — Exponentielle de matrice

### Q45
> [!INDICATION]
> Résoudre l’équation scalaire par un facteur intégrant, puis prendre les modules en conservant dans l’intégrale le décalage $t-s$.

#### Solution
**III.B.1)** En multipliant $u'+\lambda u=v$ par $e^{\lambda t}$, le membre de gauche devient la dérivée de $e^{\lambda t}u(t)$. Après intégration,
$$u(t)=e^{-\lambda t}u(0)+\int_0^t e^{-\lambda(t-s)}v(s)\,ds.$$
Notons $a=\Re\lambda>0$ et $M=\sup_{\mathbb R_+}|v|$. Comme $0\leq s\leq t$, le module du noyau est $e^{-a(t-s)}$ ; son intégrale est $(1-e^{-at})/a$. Il en résulte
$$|u(t)|\leq e^{-at}|u(0)|+\frac{M}{a}(1-e^{-at}).$$
Le membre de droite est borné indépendamment de $t$. **$u$ est bornée sur toute la demi-droite.**

### Q46
> [!INDICATION]
> Dans un système triangulaire supérieur, repérer d’abord la ligne dont l’équation n’utilise qu’une seule composante.

#### Solution
**III.B.2)** La dernière composante satisfait $u_n'+T_{nn}u_n=0$, donc $u_n(t)=e^{-tT_{nn}}u_n(0)$ est bornée. Pour remonter le système, écrivons la $j$-ième ligne :
$$u_j'+T_{jj}u_j=-\sum_{k=j+1}^nT_{jk}u_k.$$
Si $u_{j+1},\ldots,u_n$ sont bornées, la combinaison linéaire à droite est bornée. La partie réelle de $T_{jj}$ est strictement positive, ce qui permet d’appliquer Q45 à $u_j$. La récurrence de $n$ vers $1$ établit **la bornitude de toutes les fonctions $u_j$**.

### Q47
> [!INDICATION]
> Absorber le facteur exponentiel scalaire dans la matrice, puis trigonaliser sur le corps où le polynôme caractéristique est scindé.

> [!INDICATION]
> Pour appliquer Q46 à une exponentielle matricielle, en considérer les colonnes une à une.

#### Solution
**III.B.3)** La matrice scalaire $\alpha I_n$ commute avec $A$, donc la fonction à borner est $\exp(-t(A-\alpha I_n))$. Sur $\mathbb C$, écrivons $A-\alpha I_n=PTP^{-1}$ avec $T$ triangulaire supérieure. Ses coefficients diagonaux sont les $\lambda_j-\alpha$, de parties réelles strictement positives.

Pour tout vecteur canonique $e_j$, la colonne $U(t)=\exp(-tT)e_j$ vérifie $U'=-TU$. Par Q46, tous ses coefficients sont bornés. Il en va donc de même de la matrice entière, puis de sa conjuguée par les matrices fixes $P$ et $P^{-1}$. En dimension finie cela donne, en particulier pour la norme de Frobenius,
$$\boxed{\|\exp(-tA)\|_2\leq C_\alpha e^{-\alpha t}\quad(t\geq0)}$$

> [!METHODE]
> Le décalage par $\alpha I_n$ transforme une preuve de bornitude en une estimation de décroissance. La stricte inégalité sur $\alpha$ évite de supposer que $A$ est diagonalisable : un bloc triangulaire de valeur propre $\lambda$ peut faire apparaître un facteur polynomial devant $e^{-\lambda t}$.

### III.C — Une caractérisation des matrices positivement stables

### Q48
> [!INDICATION]
> Pour tester une valeur propre complexe de l’endomorphisme, autoriser des matrices propres complexes. Chercher une évolution de $M$ qui fasse agir $A^\top$ à gauche et $A$ à droite lors de la dérivation.

> [!INDICATION]
> Comparer la limite déduite de Q47 à celle de la solution d’une équation $G'=-\nu G$.

#### Solution
**III.C.1)** L’extension complexe de $\Phi$ à $\mathcal M_n(\mathbb C)$ est donnée par la même formule. Soit $M\ne0$ telle que $\Phi(M)=\nu M$. Posons $E(t)=\exp(-tA)$, puis $G(t)=E(t)^\top ME(t)$. Puisque $E$ commute avec $A$, la dérivation donne
$$
\begin{aligned}
G'(t)&=-E(t)^\top(A^\top M+MA)E(t)\\
&=-\nu G(t).
\end{aligned}
$$
La condition initiale est $G(0)=M$, d’où $G(t)=e^{-\nu t}M$. Par ailleurs $E(t)\to0$ par Q47, et donc $G(t)\to0$. En prenant un coefficient non nul de $M$, on en déduit que $e^{-\nu t}\to0$, ce qui exige $\Re\nu>0$. **Toutes les valeurs propres de $\Phi$ ont une partie réelle strictement positive.** Comme un changement de base ne modifie pas le spectre, la conclusion est indépendante de la base choisie.

### Q49
> [!INDICATION]
> Traduire l’équation cherchée en une question d’antécédent. Quelle valeur propre empêcherait la bijectivité ?

#### Solution
**III.C.2.a)** L’équation est $\Phi(B)=I_n$, dans l’espace réel des matrices d’ordre $n$. Q48 exclut la valeur propre $0$, donc le noyau de $\Phi$ est nul. Comme l’espace est de dimension finie et que $\Phi$ est un endomorphisme, elle est bijective. Il y a **une unique solution réelle $B$**.

### Q50
> [!INDICATION]
> Pour la symétrie, transposer l’équation et utiliser l’unicité plutôt que de résoudre à nouveau.

> [!INDICATION]
> Une fois la symétrie acquise, lire l’équation comme une information sur la partie symétrique du produit $BA$. Reprendre le résultat déterminantiel de la partie I.

#### Solution
**III.C.2.b)** La transposition donne $B^\top A+A^\top B^\top=I_n$. C’est la même équation pour $B^\top$, donc **$B^\top=B$** par Q49. Maintenant $(BA)^\top=A^\top B$, de sorte que
$$(BA)_s=I_n/2.$$
Cette partie symétrique étant définie positive, Q7 donne $\det(BA)\geq2^{-n}>0$. Il reste à diviser par $\det A$ **de signe connu** : $A$ étant positivement stable, ses valeurs propres réelles sont strictement positives, et ses valeurs propres non réelles apportent des facteurs $|\lambda|^2>0$. Ainsi $\det A>0$, puis **$\det B>0$**.

> [!PIEGE]
> Pour une matrice symétrique, un déterminant strictement positif ne suffit pas à prouver la positivité définie. Cette dernière propriété de $B$ sera obtenue en testant tous les vecteurs non nuls.

### Q51
> [!INDICATION]
> Reconnaître dans $V(t)$ un produit « transposée fois matrice ». Pour $W(t)$, intervertir l’évaluation de la forme quadratique et l’intégration.

#### Solution
**III.C.3.a)** La transposition terme à terme de la série exponentielle donne $\exp(-tA^\top)=E(t)^\top$, avec $E(t)=\exp(-tA)$. Donc $V(t)=E(t)^\top E(t)$ est symétrique. Pour tout $t$ réel et tout $x\ne0$,
$$x^\top V(t)x=\|E(t)x\|^2>0,$$
car $E(t)$ a pour inverse $\exp(tA)$. Par intégration coefficient par coefficient, $W(t)$ est symétrique aussi. Pour $t>0$,
$$x^\top W(t)x=\int_0^t\|E(s)x\|^2\,ds.$$
C’est l’intégrale d’une fonction continue strictement positive sur un intervalle de longueur strictement positive. Ainsi **$V(t)$ est définie positive pour tout $t$ et $W(t)$ pour $t>0$**. En $0$, $W(0)$ est la matrice nulle.

### Q52
> [!INDICATION]
> Dériver le produit qui définit $V$. Placer le facteur $A^\top$ à l’extrême gauche et le facteur $A$ à l’extrême droite, sans faire commuter les deux exponentielles.

#### Solution
**III.C.3.b)** Dérivons le premier facteur sous la forme $-A^\top\exp(-tA^\top)$ et le second sous la forme $-\exp(-tA)A$. Il vient
$$V'(t)=-A^\top V(t)-V(t)A.$$
En intégrant depuis $0$, les matrices constantes restent de leur côté du produit ; le membre de gauche intégré est $V(t)-V(0)$. Comme $V(0)=I_n$, on obtient
$$\boxed{A^\top W(t)+W(t)A=I_n-V(t)}$$

> [!PIEGE]
> On utilise qu’une matrice commute avec sa propre exponentielle, pas que $A$ commute avec $A^\top$. En général, on ne peut pas remplacer $V(t)$ par $\exp(-t(A^\top+A))$.

### Q53
> [!INDICATION]
> Tirer de Q47 une majoration intégrable de $V$. Identifier la matrice limite par l’unicité établie en Q49.

> [!INDICATION]
> Pour obtenir la positivité stricte après passage à la limite, conserver l’expression intégrale de la forme quadratique et examiner son intégrande près de $0$.

#### Solution
**III.C.3.c)** Fixons $\alpha$ comme en Q47. La norme de Frobenius est sous-multiplicative et invariante par transposition. Ainsi
$$\|V(t)\|_2\leq C_\alpha^2e^{-2\alpha t}.$$
Le majorant est intégrable sur $\mathbb R_+$ : l’intégrale matricielle converge coefficient par coefficient, et $V(t)\to0$. Notons $W_\infty$ la limite de $W(t)$. La linéarité en dimension finie rend $\Phi$ continue ; en passant à la limite en Q52, on obtient $\Phi(W_\infty)=I_n$. Par unicité,
$$\boxed{B=W_\infty=\int_0^\infty \exp(-sA^\top)\exp(-sA)\,ds}$$
Pour tout $x\ne0$, il reste à étudier le nombre
$$x^\top Bx=\int_0^\infty\|\exp(-sA)x\|^2\,ds.$$
L’intégrande est positive ou nulle, continue, et vaut $\|x\|^2>0$ en $s=0$. Son intégrale est donc strictement positive. La symétrie étant déjà démontrée, **$B\in\mathcal S_n^{++}(\mathbb R)$**.

> [!PIEGE]
> Une limite de matrices définies positives peut être singulière, comme le montre $I_n/k$ lorsque $k\to\infty$. Ici la stricte positivité vient de l’intégrale sur un intervalle initial, pas de la seule convergence de $W(t)$.

## Bilan

**Trois méthodes à retenir.** Pour étudier $A_s$, choisir le bon test : un vecteur réel fait disparaître $A_a$ dans $x^\top Ax$ ; un vecteur complexe permet de lire la partie réelle dans $X^*AX$. Pour une condition sur un sous-espace, traduire séparément $X\in F$ et $AX\in F^\perp$ avant d’introduire une matrice bordée. Enfin, pour un système différentiel non diagonalisable, la trigonalisation et une récurrence descendante peuvent suffire à obtenir la décroissance exponentielle.

**Ce que caractérise la dernière équation.** On a construit, pour $A$ positivement stable, l’unique $B$ symétrique définie positive telle que $A^\top B+BA=I_n$. Réciproquement, si une telle $B$ existe et si $AX=\lambda X$ avec $X\ne0$ complexe, l’évaluation entre $X^*$ et $X$ donne
$$2\Re(\lambda)\,X^*BX=X^*X.$$
Les deux formes $X^*BX$ et $X^*X$ sont strictement positives, donc $\Re\lambda>0$. On comprend ainsi la différence avec l’hypothèse initiale : la stabilité n’impose pas que $x^\top Ax$ soit strictement positif dans le produit scalaire usuel, mais elle fournit un produit scalaire $(x,y)\mapsto x^\top By$ dans lequel $x^\top BAx=\|x\|^2/2$.

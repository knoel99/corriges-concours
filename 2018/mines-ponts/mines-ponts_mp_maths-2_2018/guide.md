# Mines-Ponts MP — Maths 2 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Comment choisir une solution de $X^2=A$, puis la calculer sans supposer $A$ diagonalisable ? Le problème fait intervenir deux applications qu'il importe de distinguer : l'application de Newton pour l'équation matricielle, et une itération plus simple qui coïncide avec elle **sous une hypothèse de commutation**. Cette distinction explique le résultat de stabilité de la dernière partie.

- **A — Quelques exemples (Q1–Q3).** Des familles explicites montrent la diversité des racines. Le théorème spectral permet ensuite d'en choisir une dans le cas symétrique défini positif.
- **B — Existence et calcul d'une racine carrée (Q4–Q5).** Une résolution sur les diagonales successives d'une matrice triangulaire remplace la diagonalisation.
- **C — Algorithme de Newton (Q6–Q13).** Le polynôme minimal et une matrice de rang un fournissent un critère d'inversibilité pour la différentielle. Une identité exacte sur l'erreur donne ensuite la convergence locale.
- **D — Forme équivalente (Q14–Q18).** Lorsque l'itéré commute avec $A$, le pas de Newton se simplifie. Dans une base propre orthonormée, on retrouve des itérations scalaires.
- **E — Stabilité (Q19–Q21).** Une perturbation portée par deux vecteurs propres se propage selon un facteur calculable exactement.

**Gestion des quatre heures, sans calculatrice.** On peut réserver 45 minutes aux parties A et B, 1 h 30 à la partie C, 55 minutes à la partie D, 35 minutes à la partie E et 15 minutes à la relecture. Q6 et Q16–Q18 sont de bons points de reprise : leurs calculs ne demandent pas d'avoir achevé la preuve locale de Newton. La difficulté principale de Q10–Q13 est de passer d'un pas isolé à une estimation valable à **tous** les rangs.

On note $\sigma(M)$ le spectre de $M$ et $\widetilde{\mathbb C}=\mathbb C\setminus(-\infty,0]$.

## Partie A — Quelques exemples

Pour prouver qu'il existe une infinité de racines, une famille à un paramètre suffit. Pour prouver l'unicité dans une classe donnée, il faut au contraire partir d'une racine quelconque de cette classe.

### Q1
> [!INDICATION]
> Une symétrie n'a pas besoin d'être orthogonale. Essayer de fixer une droite de vecteurs invariants et de faire varier la direction renversée.

> [!INDICATION]
> Pour la seconde demande, que devient un polynôme lorsqu'on l'évalue sur une matrice scalaire ?

#### Solution

Notons $e_1,e_2$ les deux vecteurs de base. Fixons $e_1$ et envoyons $e_2$ sur $te_1-e_2$. Une seconde application envoie $te_1-e_2$ sur $e_2$. Ainsi, pour tout $t\in\mathbb C$,
$$S_t=\begin{pmatrix}1&t\\0&-1\end{pmatrix}$$
est une racine carrée de $I_2$. Le coefficient supérieur droit distinguant les matrices de cette famille, il y en a une infinité.

Toutes les puissances de $I_2$ valent $I_2$, d'où $P(I_2)=P(1)I_2$. Cette matrice est une racine carrée si et seulement si le scalaire $P(1)$ a pour carré $1$. Les deux possibilités sont réalisées par les polynômes constants correspondants : **les racines polynomiales sont exactement $\pm I_2$**.

### Q2
> [!INDICATION]
> La matrice donnée envoie le troisième vecteur de base sur le premier. Comment obtenir ce déplacement en deux étapes en passant par le deuxième vecteur ?

> [!INDICATION]
> Pour examiner tous les polynômes en $A$ à la fois, commencer par calculer $A^2$.

#### Solution

On lit $A=E_{13}$. Pour $t\ne0$, imposons à $X_t$ d'envoyer $e_3$ sur $t^{-1}e_2$, d'envoyer $e_2$ sur $te_1$ et d'annuler $e_1$. Alors $X_t^2e_3=e_1$ tandis que $X_t^2$ annule $e_1$ et $e_2$. Autrement dit, les matrices
$$X_t=\begin{pmatrix}0&t&0\\0&0&t^{-1}\\0&0&0\end{pmatrix}$$
sont des racines carrées de $A$, toutes distinctes pour $t\in\mathbb C^*$.

Il ne suffit pas de constater que les $X_t$ ne sont pas des polynômes en $A$ : la question porte sur **toutes** les racines. Puisque $A^2=0$, un candidat polynomial est nécessairement de la forme $aI_3+bA$. Son carré vaut
$$(aI_3+bA)^2=a^2I_3+2abA.$$
Pour obtenir $A$, la diagonale impose $a=0$. Mais le carré de $bA$ est nul, alors que $A$ ne l'est pas. **Aucun candidat polynomial ne convient.**

> [!METHODE]
> Une relation polynomiale satisfaite par $A$ réduit le nombre de coefficients à chercher. Ici, seules les puissances d'indices $0$ et $1$ peuvent contribuer à $P(A)$.

### Q3
> [!INDICATION]
> Construire la racine dans une base orthonormée propre de $A$. Pour l'unicité, examiner l'action d'une autre racine positive sur un espace propre entier, même de dimension supérieure à un.

> [!INDICATION]
> Si $R^2=A$, factoriser $A-\lambda I_n$ à l'aide de $R$. Quel facteur la positivité de $R$ rend-elle inversible ?

#### Solution

Le théorème spectral donne une matrice orthogonale $P$ telle que $P^TAP$ soit diagonale, avec des coefficients $\lambda_i>0$. Dans cette même base, prenons les racines carrées réelles positives de ces coefficients. On obtient
$$S=P\operatorname{diag}(\sqrt{\lambda_1},\ldots,\sqrt{\lambda_n})P^T.$$
Comme $P^TP=I_n$, le carré de $S$ est $A$. La matrice $S$ est symétrique réelle et ses valeurs propres sont strictement positives.

Soit maintenant $R$ une racine ayant les mêmes propriétés de symétrie et de positivité. Fixons une valeur propre $\lambda$ de $A$. On a
$$A-\lambda I_n=(R+\sqrt{\lambda}I_n)(R-\sqrt{\lambda}I_n).$$
La valeur $-\sqrt{\lambda}$ n'est pas propre pour $R$, donc le premier facteur est inversible. Il reste l'égalité de noyaux
$$\ker(A-\lambda I_n)=\ker(R-\sqrt{\lambda}I_n).$$
Ainsi $R$ vaut $\sqrt{\lambda}$ fois l'identité sur **tout** l'espace propre de $A$ associé à $\lambda$. Son action est déterminée sur une base de $\mathbb R^n$ et coïncide avec celle de $S$. **La racine symétrique réelle définie positive est unique.**

## Partie B — Existence et calcul d'une racine carrée

Une matrice complexe quelconque n'est pas nécessairement diagonalisable, mais elle est trigonalisable. Pour une matrice triangulaire supérieure, la diagonale du carré ne dépend que de la diagonale initiale ; les coefficients au-dessus de la diagonale se calculent ensuite dans un ordre précis.

### Q4
> [!INDICATION]
> Dans le produit donnant le coefficient $(i,j)$, repérer les deux termes qui contiennent l'inconnue $u_{ij}$. À quelle distance de la diagonale se trouvent les autres coefficients ?

> [!INDICATION]
> Pour éviter les annulations, il faut départager deux racines opposées. Si leurs parties réelles ne permettent pas de trancher, quelle information reste disponible ?

#### Solution

Pour $i>j$, aucune vérification n'est nécessaire : $T$ et $U^2$ sont nulles sous la diagonale. Pour $i=j$, il reste un seul terme dans le produit, d'où $u_{ii}^2=t_{ii}$. Enfin, pour $i<j$,
$$(U^2)_{ij}=u_{ii}u_{ij}+\sum_{k=i+1}^{j-1}u_{ik}u_{kj}+u_{ij}u_{jj}.$$
Tous les coefficients étant des scalaires, le premier et le dernier termes se regroupent. On obtient l'équivalence avec les équations diagonales et
$$(u_{ii}+u_{jj})u_{ij}=t_{ij}-\sum_{k=i+1}^{j-1}u_{ik}u_{kj}\qquad(i<j).$$

L'inversibilité de $T$ assure $t_{ii}\ne0$. Parmi ses deux racines carrées, on choisit celle de partie réelle strictement positive si elles ne sont pas imaginaires pures. Si elles le sont, on choisit celle de partie imaginaire strictement positive. Avec cette convention, une somme de deux racines choisies a une partie réelle positive dès que l'une des deux en a une. Sinon, elle a une partie imaginaire positive. **Aucun dénominateur $u_{ii}+u_{jj}$ ne s'annule.**

Pour $j=i+1$, la somme du membre de droite est vide : on obtient la première surdiagonale par division. Puis, si $j-i=d$, les écarts $k-i$ et $j-k$ dans la somme sont tous deux strictement inférieurs à $d$. Les coefficients utiles sont donc déjà connus. En parcourant $d=1,\ldots,n-1$, on construit toute la racine $U$.

> [!PIEGE]
> Demander seulement une partie réelle positive ou nulle ne suffit pas : les deux racines d'un réel strictement négatif ont une partie réelle nulle. Il faut une même convention pour ces termes diagonaux.

### Q5
> [!INDICATION]
> Comment transporter une équation polynomiale par similitude ? Sur la diagonale triangulaire, identifier ensuite les valeurs qui pourraient avoir une racine de partie réelle nulle.

#### Solution

Écrivons $A=PTP^{-1}$ avec $T$ triangulaire supérieure. Cette matrice est inversible car elle est semblable à $A$. La construction de Q4 fournit $U$ telle que $U^2=T$. La similitude respecte les produits, donc la matrice $PUP^{-1}$ a pour carré $A$. **L'existence est acquise sans hypothèse de diagonalisabilité.**

Supposons de plus $\sigma(A)\subset\widetilde{\mathbb C}$. Les termes $t_{ii}$ sont précisément les valeurs propres de $A$ comptées avec multiplicité. Aucun n'étant réel négatif ou nul, aucun n'est le carré d'un imaginaire pur. Le choix de Q4 donne donc $\operatorname{Re}(u_{ii})>0$ pour tout $i$. Or le spectre de $PUP^{-1}$ est celui de $U$, lisible sur la diagonale. Nous avons construit **une racine dont toutes les valeurs propres ont une partie réelle strictement positive**. Le sujet admet son unicité et la note $\sqrt A$.

## Partie C — Algorithme de Newton

La différentielle agit ici sur l'espace des matrices : l'inverser n'est pas la même opération qu'inverser la matrice en laquelle on dérive. On utilisera la norme de l'énoncé pour les matrices et la norme d'opérateur associée, notée $\|\cdot\|_{\mathrm{op}}$, pour les applications linéaires sur cet espace.

### Q6
> [!INDICATION]
> Appliquer Cauchy-Schwarz au produit d'une ligne de $A$ par une colonne de $B$, avant de sommer sur les deux indices libres.

#### Solution

Posons $r_i=\sum_k|a_{ik}|^2$ et $c_j=\sum_k|b_{kj}|^2$. Pour chaque coefficient, Cauchy-Schwarz donne
$$\left|\sum_k a_{ik}b_{kj}\right|^2\le r_i c_j.$$
La quantité $r_i$ ne dépend pas de $j$ et $c_j$ ne dépend pas de $i$. Il vient
$$\begin{aligned}
\|AB\|^2&\le\sum_{i,j}r_i c_j\\
&=\left(\sum_i r_i\right)\left(\sum_j c_j\right)\\
&=\|A\|^2\|B\|^2.
\end{aligned}$$
Les normes étant positives ou nulles, **$\|AB\|\le\|A\|\,\|B\|$**. En particulier, un reste de la forme $H^2$ a une norme au plus égale à $\|H\|^2$.

### Q7
> [!INDICATION]
> Dans une base de trigonalisation de $B$, regarder la diagonale de $m_A(B)$. De quels nombres complexes le polynôme minimal de $A$ s'annule-t-il exactement ?

> [!INDICATION]
> Partir de $AM=MB$ et faire passer de l'autre côté de $M$ une puissance de $A$, puis un polynôme en $A$.

#### Solution

Justifions le lien entre polynôme minimal et spectre. Si $Ax=\alpha x$ avec $x\ne0$, alors $m_A(A)x=m_A(\alpha)x$. Le membre de gauche est nul, donc $m_A(\alpha)=0$. Dans l'autre sens, si $\alpha$ est racine de $m_A$, écrivons $m_A(z)=(z-\alpha)Q(z)$. On a
$$(A-\alpha I_n)Q(A)=0.$$
Si $A-\alpha I_n$ était inversible, le polynôme non nul $Q$ annulerait $A$ en ayant un degré inférieur à celui de $m_A$. C'est impossible. Les racines de $m_A$ sont donc exactement les éléments de $\sigma(A)$.

Trigonalisons maintenant **$B$**, puisque c'est sur $B$ que l'on évalue le polynôme. Si les coefficients diagonaux de la forme triangulaire sont $\beta_1,\ldots,\beta_n$, ceux de son image par $m_A$ sont les $m_A(\beta_i)$. Une matrice triangulaire est inversible si et seulement si aucun de ses termes diagonaux n'est nul. Ainsi
$$\boxed{m_A(B)\text{ inversible}\ \Longleftrightarrow\ \sigma(A)\cap\sigma(B)=\varnothing}$$

Enfin, $AM=MB$ donne par récurrence $A^pM=MB^p$, puis $P(A)M=MP(B)$ pour tout polynôme $P$. Prenons $P=m_A$ : il vient $M m_A(B)=0$. Si $m_A(B)$ était inversible, une multiplication à droite par son inverse donnerait $M=0$. Pour **$M\ne0$**, on conclut que **les deux spectres se rencontrent**.

### Q8
> [!INDICATION]
> Dans un produit « colonne fois ligne », $A$ agira sur la colonne, tandis que $B$ agira à droite sur la ligne. Comment fabriquer une ligne propre à partir d'un vecteur colonne ?

#### Solution

Soit $\lambda$ une valeur propre commune à $A$ et $B$. Choisissons une colonne $X\ne0$ telle que $AX=\lambda X$. Comme la transposition conserve le polynôme caractéristique, $\lambda$ est aussi valeur propre de $B^T$. Il existe donc $Y\ne0$ tel que $B^TY=\lambda Y$. En transposant cette dernière égalité, on obtient $Y^TB=\lambda Y^T$.

La matrice $M=XY^T$ n'est pas nulle : si $Y_j\ne0$, sa colonne $j$ est $Y_j X\ne0$. Les deux produits cherchés valent alors
$$\begin{aligned}
AM&=(AX)Y^T=\lambda M,\\
MB&=X(Y^TB)=\lambda M.
\end{aligned}$$
**Cette matrice de rang un convient.**

> [!PIEGE]
> Il s'agit d'une transposition, pas d'une transposition conjugaison. Avec $B^T$, la valeur propre de la ligne reste $\lambda$, même si $\lambda$ n'est pas réelle.

### Q9
> [!INDICATION]
> Développer le carré en gardant l'ordre des produits, puis utiliser Q6 pour distinguer la partie linéaire du reste.

> [!INDICATION]
> Écrire l'équation du noyau sous la forme étudiée en Q7–Q8. Quelles sont ici les deux matrices dont il faut comparer les spectres ?

#### Solution

La différence $F(X+H)-F(X)$ se développe en $XH+HX+H^2$. L'application $H\mapsto XH+HX$ est linéaire ; par Q6, sa norme en $H$ est au plus $2\|X\|\,\|H\|$. Elle est donc continue. Le reste a une norme au plus égale à $\|H\|^2$, donc négligeable devant $\|H\|$ lorsque $H\to0$. C'est la définition de la différentielle :
$$\boxed{L_X(H):=dF_X(H)=XH+HX}$$

Cette application va de $M_n(\mathbb C)$ dans lui-même. En dimension finie, il suffit de tester son injectivité. Un élément de son noyau vérifie $XH=H(-X)$. D'après les deux sens établis en Q7 et Q8, il existe un tel $H$ **non nul** si et seulement si $X$ et $-X$ ont une valeur propre commune. Autrement dit,
$$\boxed{L_X\text{ inversible}\ \Longleftrightarrow\ \text{aucune paire de valeurs propres de }X\text{ n'a pour somme }0}$$
Les valeurs de la paire peuvent être égales. En particulier, $0$ serait son propre opposé : la condition implique que **$X$ est inversible**. L'inversibilité de $X$ seule n'exclut pas deux valeurs propres opposées non nulles.

### Q10
> [!INDICATION]
> Placer dans le plan complexe les valeurs propres de la racine choisie et leurs opposées.

> [!INDICATION]
> Pour passer au voisinage, comparer $L_X$ à $L_{X^\ast}$ en norme d'opérateur. Une minoration de $\|L_X(Z)\|$ peut empêcher l'apparition d'un noyau.

#### Solution

Le symbole $X^\ast$ désigne désormais $\sqrt A$. Son spectre est contenu dans le demi-plan $\operatorname{Re}z>0$, et le spectre de $-X^\ast$ dans le demi-plan $\operatorname{Re}z<0$. Q9 donne donc l'inversibilité de $L_{X^\ast}$.

Donnons un rayon qui servira aussi en Q12. Notons $K=\|L_{X^\ast}^{-1}\|_{\mathrm{op}}>0$. Pour toute matrice $Z$, on a $\|L_{X^\ast}(Z)\|\ge\|Z\|/K$, en appliquant l'inverse à $L_{X^\ast}(Z)$. Écrivons $X=X^\ast+H$. Puisque $L_X=L_{X^\ast}+L_H$, l'inégalité triangulaire et Q6 donnent
$$\begin{aligned}
\|L_X(Z)\|&\ge \|L_{X^\ast}(Z)\|-\|HZ+ZH\|\\
&\ge (K^{-1}-2\|H\|)\|Z\|.
\end{aligned}$$
Prenons $r=1/(4K)$. Pour $\|H\|\le r$, le dernier membre est au moins $\|Z\|/(2K)$. Il ne peut être nul si $Z\ne0$. Ainsi **$L_X$ est injectif, donc inversible, sur toute la boule fermée $\overline B(X^\ast,r)$**.

### Q11
> [!INDICATION]
> Au lieu de dériver l'application qui prend l'inverse de la différentielle, appliquer la différentielle du point courant à l'erreur après un pas.

> [!INDICATION]
> Pour l'identité sur les inverses, factoriser d'abord la somme de deux opérateurs. Tenir compte de l'ordre des compositions.

#### Solution

Comme $(X^\ast)^2=A$, le terme correctif de Newton est nul en $X^\ast$. Ainsi **$G(X^\ast)=X^\ast$**. Plaçons-nous en $Y=X^\ast+H$ dans la boule de Q10. Il faut comparer deux développements :
$$\begin{aligned}
F(Y)&=X^\ast H+HX^\ast+H^2,\\
L_Y(H)&=X^\ast H+HX^\ast+2H^2.
\end{aligned}$$
Or $G(Y)-X^\ast=H-L_Y^{-1}(F(Y))$. En lui appliquant $L_Y$, les termes du premier degré s'éliminent :
$$L_Y\bigl(G(Y)-X^\ast\bigr)=L_Y(H)-F(Y)=H^2.$$
L'opérateur étant inversible, on obtient l'identité exacte
$$\boxed{G(X^\ast+H)-G(X^\ast)=L_{X^\ast+H}^{-1}(H^2)}$$

Pour exprimer cet inverse, écrivons
$$L_{X^\ast+H}=L_{X^\ast}\circ\bigl(\operatorname{Id}+L_{X^\ast}^{-1}\circ L_H\bigr).$$
Le produit et le facteur de gauche sont inversibles, donc le facteur de droite l'est aussi. L'inverse d'une composition se prend dans l'ordre opposé :
$$\boxed{L_{X^\ast+H}^{-1}=\bigl(\operatorname{Id}+L_{X^\ast}^{-1}\circ L_H\bigr)^{-1}\circ L_{X^\ast}^{-1}}$$
Ici $\operatorname{Id}$ est l'identité de l'espace des matrices.

### Q12
> [!INDICATION]
> Dans l'identité d'erreur, le carré de $H$ a déjà le bon ordre. Quel facteur doit encore être majoré indépendamment du point courant ?

#### Solution

Il faut une borne **uniforme** de la norme de l'inverse. La minoration de Q10 vaut pour tous les $X$ de la boule et tous les $Z$ :
$$\|Z\|\le 2K\|L_X(Z)\|.$$
En prenant $Z=L_X^{-1}(W)$, il vient $\|L_X^{-1}(W)\|\le 2K\|W\|$. Appliquons cette borne à $W=(X-X^\ast)^2$ et utilisons Q11, puis la sous-multiplicativité de Q6 :
$$\begin{aligned}
\|G(X)-X^\ast\|&\le 2K\|(X-X^\ast)^2\|\\
&\le 2K\|X-X^\ast\|^2.
\end{aligned}$$
On peut donc prendre **$C=2K$ pour le rayon choisi en Q10**.

> [!METHODE]
> Autre façon d'obtenir une constante uniforme : choisir une boule **fermée** entièrement contenue dans l'ouvert d'inversibilité. En dimension finie, elle est compacte et la norme de l'inverse, continue, y atteint son maximum. La continuité sur une boule ouverte ne suffirait pas à elle seule.

### Q13
> [!INDICATION]
> Choisir une boule assez petite pour qu'un pas n'en fasse pas sortir. Ensuite, chercher un multiple de l'erreur pour lequel la majoration de Q12 s'itère par simples élévations au carré.

#### Solution

Posons $e_k=\|X_k-X^\ast\|$ lorsque $X_k$ est défini et choisissons
$$\rho=\min\left(r,\frac{1}{2C}\right).$$
Si $e_k\le\rho$, le pas de Newton existe puisque $\rho\le r$. La borne de Q12 donne
$$e_{k+1}\le C e_k^2\le (C\rho)e_k.$$
Or $C\rho\le1/2$, donc $e_{k+1}\le\rho$. À partir de $e_0\le\rho$, la récurrence établit simultanément l'existence des itérés et leur maintien dans la boule.

Pour la vitesse, la même borne s'écrit $Ce_{k+1}\le(Ce_k)^2$. Après $k$ étapes, on a $Ce_k\le(Ce_0)^{2^k}$, d'où
$$\boxed{\|X_k-X^\ast\|\le\frac{(C\rho)^{2^k}}{C}}$$
La base $C\rho$ étant strictement inférieure à $1$, le majorant tend vers zéro. Ainsi **$X_k\to\sqrt A$ pour tout départ suffisamment proche, avec convergence au moins quadratique** : l'erreur suivante est majorée par une constante fois le carré de l'erreur présente.

> [!PIEGE]
> L'estimation de Q12 n'est disponible que dans une boule. L'itérer avant d'avoir vérifié que la suite y reste laisserait un défaut dans la preuve d'existence elle-même.

## Partie D — Forme équivalente

Le pas de Newton peut s'écrire comme une équation linéaire dont l'inconnue est la correction, et non le prochain itéré. Lorsque l'itéré commute avec $A$, on peut proposer une correction explicite et la vérifier dans cette équation.

### Q14
> [!INDICATION]
> Comparer l'équation de (I) à la définition d'un pas de Newton. Dans le sens réciproque, qu'arriverait-il à l'unicité de la correction si le noyau de la différentielle contenait un vecteur non nul ?

#### Solution

Supposons (N) bien définie. Au rang $0$, les deux itérés sont égaux par hypothèse. Si $U_k=X_k$, l'équation sur la correction dans (I) s'écrit
$$L_{X_k}(H_k)=-F(X_k).$$
Or (N) utilise l'inverse de $L_{X_k}$ : cet inverse existe donc au rang considéré. L'équation a exactement une solution, celle que Newton ajoute à $X_k$. Les deux itérés suivants sont par conséquent égaux. Cela démontre par récurrence que (I) est bien définie et donne la même suite.

Réciproquement, que (I) soit **bien définie** signifie qu'à partir de $U_k$ elle détermine un unique $H_k$. Pour tout $D$ tel que $L_{U_k}(D)=0$, la matrice $H_k+D$ résout la même équation que $H_k$. L'unicité impose $D=0$, donc $L_{U_k}$ est injectif et, en dimension finie, bijectif. On retrouve
$$H_k=-L_{U_k}^{-1}\bigl(F(U_k)\bigr).$$
À partir de $X_0=U_0$, c'est exactement (N). **Les deux formulations sont équivalentes et $X_k=U_k$ à tout rang.**

> [!PIEGE]
> La seule existence d'une correction ne suffit pas. Par exemple, pour $A=I_2$ et $U_0=\operatorname{diag}(1,-1)$, le second membre de (I) est nul : $H_0=0$ convient, mais $H_0=E_{12}$ aussi. Le premier pas de (N) n'est pas défini.

### Q15
> [!INDICATION]
> Commencer par justifier qu'on peut inverser $U_k$. Chercher ensuite une correction qui commute avec $U_k$, et la tester dans (I) plutôt que de supposer que toute correction commute.

#### Solution

D'après Q14, $L_{U_k}$ est inversible à tout rang. Q9 implique alors que $U_k$ est inversible. Supposons que $V_k=U_k$ et que $U_k$ commute avec $A$ ; c'est vrai au rang initial. Son inverse commute lui aussi avec $A$. Le candidat
$$G_k=\tfrac12(U_k^{-1}A-U_k)$$
commute avec $U_k$ : en particulier, les deux produits de $U_k^{-1}A$ par $U_k$, à gauche et à droite, valent $A$. On peut donc écrire pour **ce candidat**
$$\begin{aligned}
U_kG_k+G_kU_k&=2U_kG_k\\
&=A-U_k^2.
\end{aligned}$$
C'est l'équation qui caractérise $H_k$. Par unicité, $H_k=G_k$, donc
$$U_{k+1}=\tfrac12(U_k+U_k^{-1}A).$$
Le membre de droite définit le pas de (II) à partir de $V_k$ et commute encore avec $A$. Les hypothèses se propagent, ce qui prouve **l'existence de tous les $V_k$, leur égalité aux $U_k$ et leur commutation avec $A$**.

> [!METHODE]
> Ne pas simplifier d'emblée $U_kH_k+H_kU_k$ en $2U_kH_k$. Ici, c'est l'unicité de la solution de l'équation linéaire qui permet d'identifier la correction après avoir vérifié un candidat commutant.

### Q16
> [!INDICATION]
> Dans quelle base $A$ et la matrice initiale sont-elles toutes deux diagonales ? Suivre dans cette base un seul coefficient et vérifier son signe avant de passer au rang suivant.

#### Solution

La matrice symétrique réelle définie positive $A$ admet une base orthonormée $(e_\ell)$ de vecteurs propres, avec des valeurs propres $\lambda_\ell>0$. L'initialisation par $\mu I_n$ agit sur chacun de ces vecteurs par le même scalaire $\lambda_{0,\ell}=\mu>0$.

Supposons qu'au rang $k$, chaque $e_\ell$ soit propre pour $V_k$ avec une valeur $\lambda_{k,\ell}>0$. L'inverse de $V_k$ existe et agit sur $e_\ell$ par le scalaire $1/\lambda_{k,\ell}$. Dans (II), on a donc
$$V_{k+1}e_\ell=\tfrac12\left(\lambda_{k,\ell}+\frac{\lambda_\ell}{\lambda_{k,\ell}}\right)e_\ell.$$
On obtient la récurrence scalaire
$$\boxed{\lambda_{k+1,\ell}=\tfrac12\left(\lambda_{k,\ell}+\frac{\lambda_\ell}{\lambda_{k,\ell}}\right)}$$
Les deux termes de la somme sont positifs. Ainsi $V_{k+1}$ est encore diagonale réelle à coefficients positifs dans la même base orthonormée : **elle est symétrique réelle définie positive**. L'induction prouve la propriété à tout rang. Il s'agit d'une base propre commune, non d'une affirmation que les espaces propres ont toujours la même dimension : $V_0$, par exemple, est scalaire.

### Q17
> [!INDICATION]
> Mettre la récurrence scalaire au même dénominateur. Former séparément la différence et la somme avec $\sqrt{\lambda_\ell}$, puis chercher une identité remarquable dans chacun des numérateurs.

#### Solution

Fixons $\ell$ et écrivons $s=\sqrt{\lambda_\ell}$, $u=\lambda_{k,\ell}$ et $u'=\lambda_{k+1,\ell}$. On sait que $u>0$. La récurrence donne $u'=(u^2+s^2)/(2u)$, d'où
$$\begin{aligned}
u'-s&=\frac{(u-s)^2}{2u},\\
u'+s&=\frac{(u+s)^2}{2u}.
\end{aligned}$$
En divisant les deux identités, le dénominateur commun disparaît. Le quotient $q_{k,\ell}=(\lambda_{k,\ell}-s)/(\lambda_{k,\ell}+s)$ vérifie exactement $q_{k+1,\ell}=q_{k,\ell}^2$. Le premier pas donne la puissance $2$ du quotient initial, le deuxième la puissance $4$, et chaque pas double l'exposant. Puisque le quotient initial utilise $\lambda_{0,\ell}=\mu$,
$$\boxed{\frac{\lambda_{k+1,\ell}-\sqrt{\lambda_\ell}}{\lambda_{k+1,\ell}+\sqrt{\lambda_\ell}}=\left(\frac{\mu-\sqrt{\lambda_\ell}}{\mu+\sqrt{\lambda_\ell}}\right)^{2^{k+1}}}$$

### Q18
> [!INDICATION]
> Comparer la valeur absolue du numérateur initial au dénominateur. Lorsque la limite du quotient est connue, revenir à la valeur propre, puis à la matrice.

#### Solution

Posons $s_\ell=\sqrt{\lambda_\ell}$. Puisque $\mu$ et $s_\ell$ sont strictement positifs, on a $|\mu-s_\ell|<\mu+s_\ell$. Le quotient initial a donc un module strictement inférieur à $1$, y compris si $\mu<s_\ell$. Les puissances de Q17 entraînent $q_{k,\ell}\to0$. On en déduit
$$\lambda_{k,\ell}=s_\ell\frac{1+q_{k,\ell}}{1-q_{k,\ell}}\longrightarrow s_\ell.$$

Le retour aux matrices se fait dans une base qui ne dépend pas de $k$ :
$$V_k=\sum_{\ell=1}^n\lambda_{k,\ell}e_\ell e_\ell^T.$$
Cette somme étant finie, on peut passer à la limite terme à terme. La limite est la racine symétrique réelle définie positive de Q3 :
$$\boxed{\lim_{k\to\infty}V_k=P\operatorname{diag}(s_1,\ldots,s_n)P^T=\sqrt A}$$

> [!METHODE]
> Remplacer une récurrence par son équation de point fixe ne prouve pas la convergence. C'est ici le quotient de Q17 qui l'établit, et cela pour **tout** $\mu>0$, pas seulement pour un départ proche de la limite.

## Partie E — Stabilité

On repart maintenant du point fixe exact et on introduit une erreur initiale $\Delta=\varepsilon C_iC_j^T$. La multiplication à gauche agit sur la colonne $C_i$, tandis que la multiplication à droite agit sur la ligne $C_j^T$ : garder cette distinction permettra de trouver le bon rapport de valeurs propres.

### Q19
> [!INDICATION]
> Extraire $V_0$ en facteur dans la matrice à inverser. Que vaut le carré de $V_0^{-1}\Delta$ compte tenu de l'orthogonalité des colonnes $C_i,C_j$ ?

#### Solution

Notons $S=V_0=\sqrt A$. Le pas non perturbé ne change pas $S$, puisque $S^{-1}A=S$. On a donc $V_k=S$ pour tout $k$.

Les colonnes de $P$ vérifient $SC_i=s_i C_i$ avec $s_i=\sqrt{\lambda_i}$. Ainsi $S^{-1}\Delta=s_i^{-1}\Delta$. D'autre part,
$$\Delta^2=\varepsilon^2 C_i(C_j^TC_i)C_j^T=0,$$
car $i\ne j$. Le produit $N=S^{-1}\Delta$ a donc lui aussi un carré nul. On dispose dès lors d'un inverse **exact** : le produit de $I_n+N$ par $I_n-N$ vaut $I_n$ dans les deux ordres. En inversant $S+\Delta=S(I_n+N)$, on obtient
$$\begin{aligned}
(S+\Delta)^{-1}&=(I_n-N)S^{-1}\\
&=S^{-1}-S^{-1}\Delta S^{-1}.
\end{aligned}$$

Pour calculer la variation du premier pas, il faut faire varier les **deux** termes de (II) :
$$\Delta_1=\tfrac12\left(\Delta+\bigl((S+\Delta)^{-1}-S^{-1}\bigr)A\right).$$
En reportant l'identité précédente, il vient
$$\boxed{\Delta_1=\tfrac12\left(\Delta-S^{-1}\Delta S^{-1}A\right)}$$

> [!PIEGE]
> La formule d'inversion n'est pas un développement limité où l'on aurait négligé les puissances de $\varepsilon$. C'est le carré nul de $S^{-1}\Delta$ qui la rend exacte.

### Q20
> [!INDICATION]
> Reprendre Q19 avec un multiple arbitraire de $\Delta$. Dans le terme correctif, faire agir l'inverse de la racine sur la colonne à gauche et la racine sur la ligne à droite.

#### Solution

Soit $\Phi(W)=\tfrac12(W+W^{-1}A)$ l'application de (II). Pour tout $t\in\mathbb R$, le carré de $S^{-1}(t\Delta)$ est nul. Ainsi $S+t\Delta$ est inversible, et le même calcul qu'en Q19 donne
$$\Phi(S+t\Delta)-S=\tfrac{t}{2}\left(\Delta-S^{-1}\Delta S^{-1}A\right).$$

Il reste à reconnaître la direction du second terme. Comme $S^{-1}A=S$ et comme $S$ est symétrique, on a $C_j^TS=s_jC_j^T$. Ainsi
$$\begin{aligned}
S^{-1}\Delta S^{-1}A
&=\varepsilon(S^{-1}C_i)(C_j^TS)\\
&=\frac{s_j}{s_i}\Delta.
\end{aligned}$$
Par conséquent, $\Phi(S+t\Delta)=S+\eta t\Delta$, où
$$\boxed{\eta=\frac12\left(1-\frac{s_j}{s_i}\right)=\frac12\left(1-\sqrt{\frac{\lambda_j}{\lambda_i}}\right)}$$

L'erreur initiale a pour coefficient $t_0=1$. À chaque pas, ce coefficient est multiplié par $\eta$, et toutes les inversions nécessaires existent. D'où
$$\boxed{\widehat V_k=\sqrt A+\eta^k\Delta}$$
La valeur de $\eta$ est imposée dès $k=1$ car $\Delta\ne0$. Si $s_i=s_j$, l'erreur disparaît dès le premier pas.

### Q21
> [!INDICATION]
> Examiner d'abord la suite géométrique pour la paire $(i,j)$ choisie. Pour obtenir ensuite une garantie qui ne dépend pas de la paire, rechercher le plus défavorable des rapports possibles. Ne pas oublier le cas frontière.

#### Solution

Comme $\Delta\ne0$, la convergence de $\widehat V_k$ équivaut à celle du coefficient réel $\eta^k$. Ici $\eta<1/2$, donc le cas d'un coefficient constamment égal à $1$ ne peut pas se produire. Il faut et il suffit que $-1<\eta<1$. La borne supérieure est automatique et la borne inférieure donne
$$\sqrt{\lambda_j/\lambda_i}<3.$$
Ainsi, **pour la paire fixée**, la condition exacte est **$\lambda_j/\lambda_i<9$**. Dans ce cas la perturbation tend vers zéro et la limite est $S$.

Si l'on veut que le choix de deux indices distincts ne puisse empêcher la convergence, il faut tester le rapport maximal. Les valeurs propres étant rangées par ordre croissant, il est atteint pour $i=1$ et $j=n$. Le critère uniforme est donc
$$\boxed{\kappa(A)<9}$$

La stricte inégalité est essentielle. Si $\kappa(A)=9$, la paire extrême donne $\eta=-1$ : les deux sous-suites de parités opposées sont constantes et distinctes. Si $\kappa(A)>9$, cette même paire donne $|\eta|>1$ : la norme de l'erreur tend vers l'infini. En revanche, même alors, prendre les indices dans l'ordre inverse donne un rapport inférieur à $1$ et une perturbation qui décroît.

> [!PIEGE]
> Il n'y a pas de contradiction avec la convergence locale de Newton en Q13. Quand $\lambda_i\ne\lambda_j$, la perturbation $C_iC_j^T$ ne commute pas avec $A$. La formule simplifiée (II) n'est donc plus identifiée au pas de Newton par Q15.

## Bilan

Trois méthodes du sujet sont réutilisables :

- **Construire dans une base adaptée.** La diagonalisation orthogonale suffit en Q3 ; la trigonalisation et le parcours par surdiagonales prennent le relais en Q4. Le choix des racines scalaires protège les divisions qui suivent.
- **Prouver une convergence locale.** Identifier le noyau de la différentielle, borner uniformément son inverse, puis choisir une boule invariante. Ces trois étapes justifient à la fois l'existence de l'algorithme et sa vitesse.
- **Tester une formule numérique hors de ses hypothèses de simplification.** Sur les matrices commutantes de la partie D, l'erreur scalaire transformée est mise au carré. Dans la direction de rang un de la partie E, elle est multipliée par un facteur qui peut dépasser $1$ en module. Le seuil $\kappa(A)<9$ concerne précisément la garantie de convergence pour toutes les paires d'indices de ce modèle de perturbation.

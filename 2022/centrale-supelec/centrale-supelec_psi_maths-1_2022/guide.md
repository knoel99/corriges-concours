# Centrale-Supélec PSI — Maths 1 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/87bfab99251fefbcd1d27e352be0a338e33d95a5#diff-9ccf5ccb37f382b2871dfc7f419cab81344bc5b1c9eb909dcd1162349d76d03c) |

## Présentation du sujet

Pourquoi choisir des coefficients au hasard pour démontrer un résultat d'algèbre ou de géométrie ? Le sujet montre qu'une matrice de signes a une probabilité non nulle d'être inversible et établit l'existence d'une famille dont les produits scalaires entre vecteurs d'indices distincts sont **tous** petits en valeur absolue.

- **Partie I, Q1–Q12.** La trace relie le calcul matriciel, le produit scalaire sur les matrices et la réduction des matrices nilpotentes. Le critère en dimension deux sert à Q23.
- **Partie II, Q13–Q32.** On commence par compter les vecteurs de signes susceptibles d'appartenir à un sous-espace. On étudie ensuite la trace, le déterminant et la liberté des colonnes d'une matrice aléatoire. Les points délicats sont le carré d'un développement par cofacteurs (Q22) et le passage d'un sous-espace aléatoire à un sous-espace fixé (Q30).
- **Partie III, Q33–Q35.** Trois fonctions Python simulent un processus qui ne suit pas le modèle de la partie II : un coefficient passé à $-1$ ne revient jamais à $1$.
- **Partie IV, Q36–Q46.** Les séries entières, l'indépendance et l'inégalité de Markov conduisent à une preuve d'existence, sans avoir à exhiber les vecteurs un par un.

**Gestion des 4 heures, calculatrice autorisée.** Une répartition possible est de consacrer 45 minutes à I, 95 minutes à II, 20 minutes à III, 65 minutes à IV et 15 minutes à la relecture. Les calculs sur un signe (Q17–Q19), le code et les deux premières questions de géométrie (Q36–Q37) sont accessibles indépendamment des calculs les plus longs. En cas de blocage à Q22, on peut reprendre à Q23 sans connaître la variance du déterminant.

On note $\mathcal S=\mathcal V_{n,1}$ l'ensemble des colonnes de signes, identifié à $\{-1,1\}^n$. La loi d'un signe équiprobable est notée $\mathcal R$.

## Partie I

Deux lectures de la trace seront utiles : comme somme de coefficients diagonaux pour les calculs de produits, et comme somme des valeurs propres avec multiplicités pour la nilpotence.

**I.A – Quelques résultats préliminaires**

### Q1
> [!INDICATION]
> Pour la linéarité, regarder ce qui arrive à un coefficient diagonal dans une combinaison linéaire. Pour le produit, écrire le coefficient d'indice $(i,i)$, puis changer l'ordre des deux sommes.

#### Solution

Si $M=(m_{ij})$, sa trace est $\sum_i m_{ii}$. L'extraction du coefficient d'indice $(i,i)$ est linéaire ; en sommant, on obtient une application linéaire à valeurs dans $\mathbb R$, donc une **forme linéaire**.

Dans le produit $AB$, le coefficient diagonal d'indice $i$ utilise la ligne $i$ de $A$ et la colonne $i$ de $B$. Il vient
$$\begin{aligned}
\operatorname{tr}(AB)
&=\sum_{i=1}^n\sum_{j=1}^n a_{ij}b_{ji}\\
&=\sum_{j=1}^n\sum_{i=1}^n b_{ji}a_{ij}\\
&=\operatorname{tr}(BA).
\end{aligned}$$
Dans la dernière somme, c'est $j$ qui désigne la position diagonale.

> [!PIEGE]
> On a commuté des **réels** dans la somme, pas les matrices. L'égalité des traces n'implique pas $AB=BA$.

### Q2
> [!INDICATION]
> Développer comme à Q1 en tenant compte de la transposition. Comparer l'expression obtenue au produit scalaire canonique de deux listes de réels.

#### Solution

Pour chaque $j$, le coefficient diagonal $(A^\top B)_{jj}$ est le produit scalaire des colonnes de même indice $j$ de $A$ et $B$. Ainsi
$$\operatorname{tr}(A^\top B)=\sum_{j=1}^n\sum_{i=1}^n a_{ij}b_{ij}.$$
L'expression est linéaire par rapport à chacune des matrices et ne change pas si on les échange. Enfin,
$$\operatorname{tr}(A^\top A)=\sum_{j=1}^n\sum_{i=1}^n a_{ij}^2.$$
Cette quantité est positive ou nulle. Si elle est nulle, chaque carré est nul, donc $A=0_n$. La forme est bilinéaire, symétrique et définie positive. C'est le **produit scalaire demandé**.

### Q3
> [!INDICATION]
> Quel est le carré de la norme de $A$ pour le produit scalaire de Q2 ?

#### Solution

De $A^\top A=0_n$ on déduit que $\operatorname{tr}(A^\top A)=0$. Le carré de la norme de $A$ est nul. Comme le produit scalaire de Q2 est défini positif, **$A=0_n$**.

**I.B – Quelques propriétés de $\mathcal N_n$**

### Q4
> [!INDICATION]
> Séparer deux points : prouver l'existence d'un noyau non trivial, puis appliquer une puissance de $A$ à un vecteur propre complexe quelconque.

#### Solution

Soit $r\ge 1$ tel que $A^r=0_n$. Si $A$ était inversible, $A^r$ serait inversible, ce que la matrice nulle d'ordre $n\ge 1$ n'est pas. Le noyau de $A$ contient donc un vecteur non nul : $0$ est bien valeur propre, déjà sur $\mathbb R$.

Pour une valeur propre complexe $\lambda$, prenons $x\ne 0$ tel que $Ax=\lambda x$. L'itération donne $A^rx=\lambda^rx$. Comme $A^r$ est nulle, nécessairement $\lambda^r=0$ et donc $\lambda=0$. Ainsi **le spectre complexe est le singleton $\{0\}$**.

### Q5
> [!INDICATION]
> Sur quel corps le polynôme caractéristique est-il toujours scindé ? Lire la trace et le déterminant à partir de ses racines, en tenant compte de leurs multiplicités.

#### Solution

Le polynôme caractéristique $\chi_A(T)=\det(TI_n-A)$ est unitaire de degré $n$. Sur $\mathbb C$, il a $n$ racines comptées avec multiplicités. Q4 montre que toutes sont nulles ; on a donc $\chi_A(T)=T^n$. La trace, somme de ces $n$ racines, et le déterminant, produit de ces racines, sont **tous les deux nuls**. Cette lecture du polynôme caractéristique ne suppose pas $A$ diagonalisable.

### Q6
> [!INDICATION]
> Partir d'un exposant qui annule $M$ et calculer la puissance de même exposant de $M^2$.

#### Solution

Il existe $r\ge 1$ tel que $M^r=0_n$. Par associativité du produit, $(M^2)^r=M^{2r}$. Cette dernière matrice vaut $(M^r)^2$, qui est nulle. On a bien trouvé une puissance nulle de $M^2$, donc **$M^2$ est nilpotente**.

### Q7
> [!INDICATION]
> Repérer à quels endroits la commutation permet de regrouper les facteurs.

> [!INDICATION]
> Dans le binôme, chercher un degré total assez grand pour qu'il soit impossible que les deux exposants restent strictement inférieurs aux deux exposants d'annulation.

#### Solution

Fixons $r,s\ge 1$ tels que $M^r=0_n$ et $N^s=0_n$. La commutation permet de ranger les facteurs d'un produit par type ; en particulier $(MN)^r=M^rN^r$. Cette puissance est nulle, d'où la nilpotence de $MN$.

Pour la somme, si un terme $M^\ell N^k$ a simultanément $\ell<r$ et $k<s$, alors $\ell+k\le r+s-2$. On choisit donc $h=r+s-1$. La formule du binôme pour des matrices qui commutent s'écrit
$$(M+N)^h=\sum_{\ell=0}^h \binom h\ell M^\ell N^{h-\ell}.$$
Dans chaque terme, soit $\ell\ge r$, soit $h-\ell\ge s$. L'un des facteurs est donc nul. **Le produit et la somme sont tous deux nilpotents.**

### Q8
> [!INDICATION]
> Développer le carré sans réunir les deux termes mixtes. Quelle opération permet ensuite de les identifier ?

#### Solution

Sans supposer que $M$ et $N$ commutent, on obtient
$$(M+N)^2-M^2-N^2=MN+NM.$$
Par hypothèse, les matrices dont on a pris le carré à gauche sont toutes trois nilpotentes. Q6 s'applique à chacune, puis Q5 donne une trace nulle pour chacun des carrés. La trace du membre de droite est donc nulle. Or Q1 donne $\operatorname{tr}(NM)=\operatorname{tr}(MN)$. Il reste $2\operatorname{tr}(MN)=0$, soit **$\operatorname{tr}(MN)=0$**.

> [!METHODE]
> Pour montrer qu'une trace est nulle, on peut reconnaître une identité matricielle dont les autres termes ont des traces connues. Il n'est pas nécessaire de prouver que la matrice elle-même est nulle.

### Q9
> [!INDICATION]
> Un sens est déjà acquis. Dans l'autre, écrire tout le polynôme caractéristique d'une matrice d'ordre deux et utiliser un polynôme annulateur.

#### Solution

Si $M$ est nilpotente, Q5 donne les deux annulations. Inversement, en ordre deux le polynôme caractéristique n'a que deux coefficients à déterminer en plus du coefficient dominant :
$$\chi_M(T)=T^2-\operatorname{tr}(M)T+\det(M).$$
Quand la trace et le déterminant sont nuls, il reste $T^2$. D'après le théorème de Cayley-Hamilton, $\chi_M(M)=0_2$, c'est-à-dire ici $M^2=0_2$. On a prouvé **l'équivalence** et même obtenu un exposant d'annulation.

### Q10
> [!INDICATION]
> Que permet d'affirmer le théorème spectral qu'on ne pourrait pas affirmer pour une matrice nilpotente quelconque ?

#### Solution

Le théorème spectral fournit, pour une matrice symétrique réelle $A$, une base orthonormée de vecteurs propres. Si $A$ est nilpotente, chacun des éléments diagonaux dans cette base est nul par Q4. L'endomorphisme est donc nul sur une base, d'où $A=0_n$. Réciproquement, **la matrice nulle** est bien symétrique et nilpotente.

### Q11
> [!INDICATION]
> Même si $A$ n'est pas symétrique, quelle symétrie possède $A^\top A$ ?

> [!INDICATION]
> Utiliser l'antisymétrie pour exprimer cette nouvelle matrice en fonction d'une puissance de $A$, puis rapprocher Q10 et Q3.

#### Solution

Posons $B=A^\top A$. La règle de transposition d'un produit donne $B^\top=B$. Comme $A^\top=-A$, on dispose également de $B=-A^2$. Si $A^r=0_n$, alors
$$B^r=(-1)^r A^{2r}.$$
Cette matrice est nulle. Ainsi $B$ satisfait exactement les deux hypothèses de Q10 : elle est symétrique réelle et nilpotente. On obtient d'abord **$A^\top A=0_n$**, puis **$A=0_n$** par Q3.

### Q12
> [!INDICATION]
> Essayer une matrice diagonale. Prévoir un coefficient pour annuler le produit et d'autres pour annuler la somme sans rendre toute la diagonale nulle.

#### Solution

Pour $n\ge 3$, prenons
$$D=\operatorname{diag}(1,-1,0,\ldots,0),$$
avec $n-2$ coefficients nuls. Les deux premiers termes se compensent dans la trace. La présence d'au moins un zéro impose $\det(D)=0$. Le premier vecteur canonique est vecteur propre pour $1$, donc **$D$ n'est pas nilpotente** d'après Q4.

> [!METHODE]
> Pour tester une réciproque portant sur la trace, le déterminant et le spectre, commencer par des matrices diagonales : on cherche alors une liste de réels dont on contrôle la somme et le produit.

## Partie II — Matrices aléatoires à coefficients dans $\{-1,1\}$

On distingue deux étapes dans le calcul d'une probabilité : décrire les configurations de signes favorables, puis leur attribuer un poids. C'est l'indépendance des coefficients qui rend les colonnes uniformes sur $\mathcal S$.

**II.A – Quelques résultats algébriques**

### Q13
> [!INDICATION]
> Comparer les coordonnées des deux colonnes proposées : à quelles positions leur différence peut-elle être non nulle ?

#### Solution

La colonne $V$ n'a que des $1$. La colonne $V-2E_i$ ne diffère de $V$ qu'à la position $i$, où son coefficient est $-1$. Leur différence vaut donc $2E_i$. Ainsi
$$E_i=\frac{V-(V-2E_i)}{2}.$$
On a exprimé $E_i$ comme combinaison linéaire de deux éléments de $\mathcal S$. Cela vaut pour tout $i$, donc $\operatorname{Vect}(\mathcal S)$ contient une base de l'espace des colonnes et **engendre tout cet espace**. En particulier, on pourra extraire de $\mathcal S$ une base de $\mathbb R^n$.

### Q14
> [!INDICATION]
> Allonger le préfixe d'une colonne à la fois. Une fois qu'il est lié, peut-il redevenir libre ?

> [!INDICATION]
> Étudier le coefficient de la dernière colonne dans une relation de dépendance au premier échec de la liberté.

#### Solution

Le préfixe de longueur un est libre puisque $C_1\ne 0$. Puisque la famille complète est liée, il existe un premier indice $k$ pour lequel $(C_1,\ldots,C_k)$ est liée, et $2\le k\le n$. Dans une relation non triviale entre ces $k$ colonnes, le coefficient de $C_k$ est non nul : sinon la relation contredirait la liberté du préfixe de longueur $k-1$. On peut donc exprimer $C_k$ en fonction des colonnes précédentes. L'indice $j=k-1$ convient.

Pour l'unicité, tout indice qui convient donne une première famille libre, suivie d'une colonne qui la rend liée. Un indice plus petit ne correspond pas encore à un échec ; à un indice plus grand, le préfixe n'est déjà plus libre. **Il y a exactement un tel indice.**

### Q15
> [!INDICATION]
> Former la matrice qui paramètre $H$ à partir des coordonnées dans la base $(U_1,\ldots,U_d)$. Son rang se lit aussi sur ses lignes.

> [!INDICATION]
> Après avoir choisi les lignes, résoudre le problème inverse : comment retrouver le paramètre à partir des $d$ coordonnées conservées ?

#### Solution

Soit $B$ la matrice de taille $n\times d$ de colonnes $U_1,\ldots,U_d$. Ces colonnes sont libres, donc $B$ a rang $d$. Le rang des lignes étant égal à celui des colonnes, on peut choisir $d$ lignes indépendantes. On les garde dans l'ordre croissant de leurs indices $i_1,\ldots,i_d$ ; la matrice carrée $B_I$ constituée de ces lignes est inversible.

Un vecteur $x\in H$ s'écrit de manière unique $B\alpha$, où $\alpha\in\mathbb R^d$. Prélever les coordonnées indiquées de $x$ donne $B_I\alpha$. Si l'on prescrit une colonne $y$ de $d$ valeurs, il existe un unique choix $\alpha=B_I^{-1}y$, donc un unique $x$. **La projection sur les coordonnées choisies est bijective**, d'inverse $y\mapsto BB_I^{-1}y$.

> [!PIEGE]
> Ce ne sont pas nécessairement les $d$ premières coordonnées qui conviennent. Par exemple, la première coordonnée est identiquement nulle sur la droite engendrée par le deuxième vecteur canonique.

### Q16
> [!INDICATION]
> Utiliser Q15 pour coder un vecteur du sous-espace par quelques-unes de ses coordonnées. Pour un majorant, suffit-il que ce codage soit injectif ?

#### Solution

Si $d\ge 1$, on applique Q15 à une base de $\mathcal W$. On obtient une liste de $d$ positions telle que deux éléments distincts de $\mathcal W$ ne peuvent pas avoir les mêmes coordonnées à toutes ces positions. Pour un élément de $\mathcal W\cap\mathcal S$, ces $d$ valeurs forment un mot de $d$ signes. Il ne peut donc y avoir plus d'éléments dans l'intersection que de mots disponibles :
$$\boxed{\operatorname{card}(\mathcal W\cap\mathcal S)\le 2^d}.$$
Si $d=0$, le seul vecteur de $\mathcal W$ est nul et n'est pas une colonne de signes ; la majoration demeure valable.

> [!METHODE]
> La bijection de Q15 porte sur des espaces réels. Pour les vecteurs de signes, on ne garde que l'injectivité : prescrire $d$ signes ne garantit pas que les coordonnées restantes de l'antécédent soient aussi des signes.

**II.B – Une loi de probabilité**

### Q17
> [!INDICATION]
> Établir la correspondance entre les valeurs possibles de $X$ et celles de la variable transformée.

#### Solution

Si $X=-1$, la variable $(X+1)/2$ vaut $0$ ; si $X=1$, elle vaut $1$. Chaque cas a probabilité $1/2$. La variable transformée suit donc **la loi de Bernoulli de paramètre $1/2$** sur $\{0,1\}$.

### Q18
> [!INDICATION]
> Utiliser la symétrie pour le premier moment. Pour le second, regarder $X^2$ avant de prendre une espérance.

#### Solution

Dans $\mathbb E(X)$, les contributions $-1/2$ et $1/2$ s'annulent. Par ailleurs, $X^2$ est la constante $1$. La formule $\mathbb V(X)=\mathbb E(X^2)-\mathbb E(X)^2$ donne donc **une espérance nulle et une variance égale à $1$**. Il s'agit ici du signe $X$, non de la variable de Bernoulli de Q17.

### Q19
> [!INDICATION]
> Décrire l'événement où le produit est positif à partir du couple des signes.

#### Solution

Le produit ne peut prendre que les valeurs $-1$ et $1$. Pour qu'il vaille $1$, il faut et il suffit que le couple soit $(1,1)$ ou $(-1,-1)$. Ces deux cas disjoints ont chacun probabilité $1/4$ par indépendance. La probabilité de $1$ est donc $1/2$ ; celle de $-1$ vaut également $1/2$. **La loi du produit est $\mathcal R$.**

> [!PIEGE]
> L'indépendance est indispensable : deux variables de même loi $\mathcal R$ pourraient être égales, auquel cas leur produit serait constant.

**II.C – Un premier procédé de génération de matrices aléatoires à coefficients dans $\{-1,1\}$**

### Q20
> [!INDICATION]
> Identifier les coefficients qui interviennent effectivement dans la trace. Pour laquelle des deux opérations, espérance ou variance d'une somme, l'indépendance est-elle utile ?

#### Solution

Par définition, $\tau_n=\sum_{i=1}^n m_{ii}$. Chaque terme suit la loi $\mathcal R$. Par Q18 et par linéarité de l'espérance, **$\mathbb E(\tau_n)=0$**. Pour la variance, les coefficients diagonaux distincts sont indépendants, donc leurs covariances sont nulles. Il reste la somme des $n$ variances unitaires, soit **$\mathbb V(\tau_n)=n$**.

### Q21
> [!INDICATION]
> Chercher une transformation de la matrice qui préserve la probabilité de chaque configuration, mais dont l'effet sur le déterminant est simple.

#### Solution

Multiplions uniquement la première ligne par $-1$. Les coefficients de cette ligne restent des signes équiprobables indépendants, indépendants aussi du reste de la matrice. La matrice obtenue a donc la même loi que $M_n$. En revanche, par linéarité du déterminant en la première ligne, son déterminant est $-\delta_n$.

L'espérance existe puisque les matrices possibles sont en nombre fini. Elle doit être égale à son opposée, d'où
$$\boxed{\mathbb E(\delta_n)=0}.$$

### Q22
> [!INDICATION]
> Après Q21, quel moment reste-t-il à calculer ? Développer le déterminant selon une ligne avant d'en prendre le carré.

> [!INDICATION]
> Pour un terme croisé, séparer les variables de la ligne supprimée de toutes celles qui apparaissent dans les deux mineurs. Il n'est pas nécessaire de séparer les mineurs entre eux.

#### Solution

Notons $s_n=\mathbb E(\delta_n^2)$. C'est la variance cherchée car le déterminant est centré. En ordre un, le déterminant est un signe, donc $s_1=1$.

Pour $n\ge 2$, en notant $D_j$ le déterminant de la sous-matrice privée de la ligne $1$ et de la colonne $j$, on a
$$\delta_n=\sum_{j=1}^n(-1)^{1+j}m_{1j}D_j.$$
Au carré, il y a deux types de termes :

- Pour un indice $j$ répété, la contribution est $D_j^2$, puisque le coefficient de première ligne et le signe du cofacteur ont tous deux pour carré $1$. La sous-matrice a exactement la loi d'une matrice de signes indépendants d'ordre $n-1$. La contribution moyenne est donc $s_{n-1}$.
- Pour $j\ne k$, le produit $D_jD_k$ dépend des coefficients hors de la première ligne. Le lemme des coalitions garantit l'indépendance de ce produit et de $m_{1j}m_{1k}$, car ils sont fonctions de groupes disjoints de coefficients mutuellement indépendants. Ainsi,
  $$\mathbb E(m_{1j}m_{1k}D_jD_k)=\mathbb E(m_{1j}m_{1k})\,\mathbb E(D_jD_k).$$
  Le premier facteur est nul car $m_{1j}$ et $m_{1k}$ sont indépendants et centrés. Le signe du terme croisé n'a donc pas d'effet.

Seuls les $n$ termes diagonaux subsistent en espérance. La récurrence $s_n=ns_{n-1}$ et la condition initiale donnent $\boxed{\mathbb V(\delta_n)=n!}$.

> [!PIEGE]
> Les déterminants $D_j$ et $D_k$ peuvent utiliser des coefficients communs. C'est la séparation **première ligne / autres lignes** qui justifie la factorisation.

### Q23
> [!INDICATION]
> Utiliser le critère propre à l'ordre deux. Imposer d'abord la condition sur la diagonale, puis simplifier celle sur le déterminant.

#### Solution

Écrivons $M_2=\begin{pmatrix}a&b\\c&d\end{pmatrix}$. D'après Q9, la nilpotence équivaut à l'annulation de la trace et du déterminant. La trace s'annule si et seulement si $d=-a$. Alors le produit diagonal $ad$ vaut $-1$. Pour annuler le déterminant $ad-bc$, il faut et il suffit que $bc=-1$, c'est-à-dire $c=-b$.

On doit donc avoir des signes opposés dans le couple $(a,d)$ et dans le couple $(b,c)$. Chaque condition a probabilité $1/2$ par Q19. Le lemme des coalitions donne leur indépendance, car les couples portent sur des coefficients disjoints. Finalement,
$$\boxed{\mathbb P(M_2\in\mathcal N_2)=\tfrac14}.$$

### Q24
> [!INDICATION]
> Pour l'inversibilité, oublier la trace. Comparer les deux produits de signes qui figurent dans le déterminant.

#### Solution

Avec les notations précédentes, $M_2$ est inversible exactement si $ad\ne bc$. Les variables $ad$ et $bc$ suivent la loi $\mathcal R$ par Q19. Le lemme des coalitions donne leur indépendance, car elles sont fonctions de deux groupes disjoints de coefficients indépendants. Une fois la valeur du premier produit fixée, le second a une chance sur deux de prendre le signe opposé. Donc
$$\boxed{\mathbb P(M_2\in\mathrm{GL}_2(\mathbb R))=\tfrac12}.$$

> [!PIEGE]
> Le complémentaire de « nilpotente » n'est pas « inversible ». Une matrice peut être singulière sans être nilpotente : le calcul de Q23 imposait une condition de trace supplémentaire.

**II.D – Une généralisation**

**II.D.1)**

### Q25
> [!INDICATION]
> Imposer successivement les valeurs des coordonnées. Les probabilités à multiplier concernent-elles des variables indépendantes ?

#### Solution

Chaque événement $\{c_i=\varepsilon_i\}$ a probabilité $1/2$. L'indépendance mutuelle des $c_i$ donne
$$\mathbb P\left(\bigcap_{i=1}^n\{c_i=\varepsilon_i\}\right)=2^{-n}.$$
Chaque colonne de signes ayant ce même poids, **la colonne $C$ est uniforme sur les $2^n$ éléments de $\mathcal S$**. C'est vrai aussi de $C'$.

### Q26
> [!INDICATION]
> Caractériser la dépendance de deux vecteurs dont aucun n'est nul, puis regarder une seule coordonnée pour restreindre le coefficient de proportionnalité.

#### Solution

Fixons $\omega$. Les deux colonnes sont non nulles car toutes leurs coordonnées ont valeur absolue $1$. Une relation de dépendance entre elles revient donc à une égalité $C'(\omega)=\lambda C(\omega)$. À la première coordonnée, le rapport $c'_1(\omega)/c_1(\omega)$ est bien défini et vaut $1$ ou $-1$ ; c'est nécessairement $\lambda$. Réciproquement, si l'une des égalités $C'(\omega)=C(\omega)$ ou $C'(\omega)=-C(\omega)$ est vraie, la famille est liée. **Ce critère est déterministe**, valable avant tout calcul de probabilité.

### Q27
> [!INDICATION]
> Fixer la première colonne. Parmi les colonnes équiprobables possibles pour la seconde, compter celles qui satisfont le critère de Q26.

#### Solution

Pour toutes les colonnes de signes $v$ et $w$, les indicatrices des événements $\{C=v\}$ et $\{C'=w\}$ dépendent de groupes disjoints de signes mutuellement indépendants. Le lemme des coalitions donne l'indépendance des deux événements. Ainsi, sachant $C=v$, la seconde colonne reste uniforme sur $\mathcal S$. Q26 ne laisse que deux valeurs favorables, $v$ et $-v$, qui sont distinctes. La probabilité conditionnelle est donc $2/2^n$ pour chaque $v$. En moyennant sur $C$, on obtient la même valeur.
$$\boxed{\mathbb P\bigl((C,C')\text{ est liée}\bigr)=2^{1-n}}.$$

**II.D.2)**

### Q28
> [!INDICATION]
> Pour chaque matrice réalisée, distinguer une famille libre et une famille liée. Dans le second cas, Q14 isole une étape bien précise.

#### Solution

Chaque colonne contient des signes, donc $C_1$ ne peut être nulle. Pour une issue donnant une famille libre, tous les préfixes sont libres : l'événement réalisé dans la liste est $R_n$ et aucun autre. Pour une famille liée, Q14 donne exactement un indice $j<n$ où le préfixe est encore libre mais la colonne suivante appartient déjà à son sous-espace engendré. C'est précisément $R_j$. Ainsi **chaque issue appartient à un et un seul événement de la liste**.

Ces événements sont même tous de probabilité positive. On peut prescrire une base extraite de $\mathcal S$ par Q13 pour réaliser $R_n$. Pour réaliser $R_j$, on prescrit les $j$ premières colonnes de cette base puis une répétition de la première. Ces prescriptions ont un poids positif par indépendance et Q25. Les $R_j$ forment un système complet.

**II.D.3)**

### Q29
> [!INDICATION]
> Écrire d'abord une égalité avec les événements de Q28. Quelle condition peut-on ensuite retirer pour ne garder qu'une majoration ?

#### Solution

Une matrice carrée est singulière si et seulement si sa famille de colonnes est liée. Par Q28, cela donne la réunion disjointe des $R_j$ pour $1\le j<n$. Introduisons
$$E_j=\{C_{j+1}\in\operatorname{Vect}(C_1,\ldots,C_j)\}.$$
En abandonnant la condition de liberté du préfixe qui figure dans $R_j$, on obtient un événement éventuellement plus grand : $R_j\subset E_j$. Ainsi
$$\begin{aligned}
\mathbb P(M_n\notin\mathrm{GL}_n(\mathbb R))
&=\sum_{j=1}^{n-1}\mathbb P(R_j)\\
&\le\sum_{j=1}^{n-1}\mathbb P(E_j).
\end{aligned}$$
La première somme est exacte ; les événements de la seconde ne sont pas nécessairement disjoints.

### Q30
> [!INDICATION]
> La difficulté est que le sous-espace à atteindre est aléatoire. Utiliser une partition sur laquelle il prend une valeur connue.

> [!INDICATION]
> Sur un élément de cette partition, identifier un événement qui ne fasse intervenir que la nouvelle colonne.

#### Solution

Fixons $j$. Pour chaque $v=(v_1,\ldots,v_j)\in\mathcal S^j$, posons
$$F_v=\bigcap_{\ell=1}^j\{C_\ell=v_\ell\}.$$
Les événements $F_v$ forment un système complet. Notons $H_v=\operatorname{Vect}(v_1,\ldots,v_j)$. Il s'agit maintenant d'un espace **fixé**. On a l'identité d'événements
$$E_j\cap F_v=\{C_{j+1}\in H_v\}\cap F_v.$$
À droite, le premier événement ne dépend que de la colonne $j+1$, et le second seulement des colonnes $1$ à $j$. Le lemme des coalitions s'applique à leurs indicatrices, puisque les coefficients concernés sont disjoints et mutuellement indépendants. En sommant les probabilités des intersections, on trouve
$$\boxed{\mathbb P(E_j)=\sum_{v\in\mathcal S^j}\mathbb P(C_{j+1}\in H_v)\,\mathbb P(F_v)}.$$

> [!METHODE]
> Lorsqu'une variable doit appartenir à un ensemble aléatoire, fixer d'abord les données qui définissent l'ensemble. L'indépendance permet ici de conserver la loi initiale de la variable que l'on teste.

### Q31
> [!INDICATION]
> Pour chaque sous-espace fixé à Q30, transformer la probabilité en un quotient de cardinaux. Distinguer le nombre de colonnes fixées et leur rang.

#### Solution

Pour $v$ fixé, $H_v$ est engendré par $j$ vecteurs ; sa dimension $d_v$ est donc **au plus** $j$. Par Q16, $H_v$ contient au plus $2^{d_v}$ colonnes de signes. En utilisant la loi uniforme de Q25,
$$\begin{aligned}
\mathbb P(C_{j+1}\in H_v)
&=\frac{\operatorname{card}(H_v\cap\mathcal S)}{2^n}\\
&\le 2^{d_v-n}\\
&\le 2^{j-n}.
\end{aligned}$$
Le dernier majorant ne dépend plus de $v$. Dans Q30, il sort donc de la somme, et les probabilités des $F_v$ ont pour somme $1$. Il en résulte $\boxed{\mathbb P(E_j)\le 2^{j-n}}$.

### Q32
> [!INDICATION]
> Sommer les majorants, en vérifiant le premier et le dernier indice. Revenir ensuite de la singularité à l'inversibilité.

#### Solution

Par Q29 et Q31, la probabilité de singularité est majorée par la somme géométrique
$$\begin{aligned}
\sum_{j=1}^{n-1}2^{j-n}
&=2^{-n}(2^n-2)\\
&=1-2^{1-n}.
\end{aligned}$$
L'événement complémentaire a donc une probabilité au moins égale à
$$\boxed{\mathbb P(M_n\in\mathrm{GL}_n(\mathbb R))\ge 2^{1-n}}.$$
Pour $n=2$, on retrouve la valeur exacte de Q24. Pour l'ordre général, le raisonnement fournit un **minorant**, et non une formule exacte.

## Partie III — Un autre procédé de construction de matrices aléatoires à coefficients dans $\{-1,1\}$

Il faut distinguer trois niveaux de boucle : visiter les cases pour simuler **une étape**, répéter les étapes pour obtenir **une durée**, puis répéter les expériences pour obtenir **une moyenne**.

### Q33
> [!INDICATION]
> Distinguer le test qui détermine si une case est modifiable du tirage qui décide si elle est effectivement modifiée.

#### Solution

On parcourt les indices du tableau. Si le coefficient est $1$, un succès du tirage de Bernoulli de paramètre $p$ le fait passer à $-1$. Un coefficient déjà égal à $-1$ ne doit subir aucune affectation.

```python
import numpy as np
import numpy.random as rd

def modifie_matrice(p, A):
    for i in range(A.shape[0]):
        for j in range(A.shape[1]):
            if A[i, j] == 1 and rd.binomial(1, p) == 1:
                A[i, j] = -1
```

Le test `and` évite le tirage lorsque la première condition est fausse. Le tableau passé en argument est modifié **en place** ; il n'est pas nécessaire de le renvoyer.

> [!PIEGE]
> Un seul tirage de Bernoulli pour toute la matrice ferait évoluer ensemble toutes les cases encore positives. Ici, chaque case concernée a son propre tirage.

### Q34
> [!INDICATION]
> Chercher une valeur de la somme des coefficients qui caractérise l'état final. À quel moment faut-il incrémenter le compteur ?

#### Solution

Si une matrice de $n^2$ signes possède $r$ coefficients positifs, sa somme vaut $2r-n^2$. Elle est donc égale à `-A.size` exactement pour $r=0$. Le tableau de départ représente $A_0$, et le compteur doit commencer à zéro.

```python
def nb_tours(p, n):
    A = np.ones((n, n), dtype=int)
    k = 0
    while A.sum() != -A.size:
        modifie_matrice(p, A)
        k += 1
    return k
```

Après chaque passage dans le corps de la boucle, `A` représente $A_k$ pour la nouvelle valeur de `k`. La sortie se produit donc au **premier rang** où la matrice ne contient plus de $1$.

Avec les tirages renouvelés du programme, une case donnée a probabilité $(1-p)^k$ d'être encore positive après $k$ étapes. La probabilité qu'il en reste au moins une est donc au plus $n^2(1-p)^k$, qui tend vers zéro. La boucle termine presque sûrement, sans qu'on ait à lui imposer un nombre maximal de tours.

### Q35
> [!INDICATION]
> Identifier l'appel qui simule une expérience complète. Vérifier que deux expériences successives ne partagent pas leur matrice finale.

#### Solution

La quantité observée lors d'un essai est la valeur renvoyée par `nb_tours(p, n)`. Chaque appel construit sa propre matrice initiale. On accumule les observations, puis on divise par `nbe`, qui doit être strictement positif pour que la moyenne soit définie.

```python
def moyenne_tours(p, n, nbe):
    total = 0
    for _ in range(nbe):
        total += nb_tours(p, n)
    return total / nbe
```

Le résultat est une **moyenne empirique** : il peut varier d'une exécution à l'autre.

## Partie IV — Vecteurs aléatoires unitaires

L'orthogonalité exacte limite la taille d'une famille à la dimension de l'espace. Pour passer à l'orthogonalité approchée, on remplace une question de construction par une question de probabilité : peut-on rendre strictement inférieure à $1$ la probabilité qu'au moins une paire soit mauvaise ?

### Q36
> [!INDICATION]
> Pour appliquer le théorème de la borne supérieure, examiner l'ensemble des valeurs admissibles. Utiliser la normalisation des vecteurs.

#### Solution

L'ensemble dont on cherche la borne supérieure n'est pas vide, puisque $I$ contient au moins deux indices. Pour toute paire distincte, Cauchy-Schwarz donne
$$|\langle u_i\mid u_j\rangle|\le \|u_i\|\,\|u_j\|.$$
Les vecteurs étant unitaires, le membre de droite vaut $1$. L'ensemble est donc une partie non vide de $[0,1]$ ; par la propriété de la borne supérieure dans $\mathbb R$, son supremum existe. Il est au plus $1$, et au moins $0$ puisque toutes les valeurs sont positives ou nulles. Ainsi **$C(u)\in[0,1]$**, même si $I$ est infini.

### Q37
> [!INDICATION]
> Traduire la nullité de la borne supérieure pour chaque paire. Que se passerait-il si l'on pouvait choisir $n+1$ indices ?

#### Solution

Si la borne supérieure est nulle, chaque valeur absolue, positive ou nulle, est nulle. Les vecteurs d'indices distincts sont donc orthogonaux. Comme ils sont unitaires, toute sous-famille finie est orthonormale et en particulier libre : dans une relation linéaire nulle, le produit scalaire avec l'un des vecteurs isole son coefficient.

S'il y avait $n+1$ indices distincts, on aurait une famille libre de $n+1$ vecteurs dans $\mathbb R^n$, ce qui est impossible. Il y a donc **au plus $n$ indices et, a fortiori, au plus $n$ vecteurs distincts**.

### Q38
> [!INDICATION]
> Les deux fonctions sont paires. Écrire leurs développements en puissances paires et chercher une comparaison entre les coefficients.

> [!INDICATION]
> Dans la factorielle d'un entier pair, regrouper séparément les facteurs pairs et les facteurs impairs.

#### Solution

Pour $k\ge 1$, on a
$$(2k)!=2^kk!\prod_{\ell=1}^k(2\ell-1).$$
Le produit restant vaut au moins $1$. On en déduit $(2k)!\ge 2^kk!$, inégalité encore vraie pour $k=0$. Comme $t^{2k}\ge 0$ pour tout $t$ réel, on peut comparer les séries terme à terme :
$$\begin{aligned}
\operatorname{ch}(t)
&=\sum_{k=0}^\infty\frac{t^{2k}}{(2k)!}\\
&\le\sum_{k=0}^\infty\frac{t^{2k}}{2^kk!}\\
&=\exp(t^2/2).
\end{aligned}$$
Les deux séries convergent pour tout réel $t$. On obtient bien une **inégalité globale**, et non un équivalent au voisinage de zéro.

### Q39
> [!INDICATION]
> Écrire le produit scalaire coordonnée par coordonnée. Identifier les groupes de variables disjoints avant de passer à l'exponentielle.

> [!INDICATION]
> Calculer d'abord l'espérance exponentielle d'un seul produit de signes à l'aide de Q19.

#### Solution

La normalisation de chacun des deux vecteurs apporte un facteur $1/\sqrt n$. On a donc
$$\langle X\mid Y\rangle=\frac1n\sum_{i=1}^n X_iY_i.$$
Posons $Z_i=X_iY_i$. Pour chaque $i$, Q19 donne la loi $\mathcal R$ de $Z_i$. De plus, les $Z_i$ sont mutuellement indépendantes : elles sont fonctions de couples disjoints de la famille de signes mutuellement indépendants (lemme des coalitions, appliqué successivement).

Pour un seul signe $Z_i$, on a $\mathbb E(e^{sZ_i})=(e^s+e^{-s})/2$, soit $\operatorname{ch}(s)$. L'exponentielle de la somme est le produit des exponentielles et l'indépendance permet de factoriser :
$$\begin{aligned}
\mathbb E\bigl(e^{t\langle X\mid Y\rangle}\bigr)
&=\mathbb E\left(\prod_{i=1}^n e^{(t/n)Z_i}\right)\\
&=\prod_{i=1}^n\mathbb E\bigl(e^{(t/n)Z_i}\bigr)\\
&=\bigl(\operatorname{ch}(t/n)\bigr)^n.
\end{aligned}$$

### Q40
> [!INDICATION]
> Dans Q38, quel argument faut-il substituer à $t$ ? Tenir compte seulement ensuite de la puissance extérieure.

#### Solution

Q38 donne $\operatorname{ch}(t/n)\le\exp(t^2/(2n^2))$. Les deux membres sont positifs, donc on peut élever l'inégalité à la puissance $n$. L'exposant du majorant est alors multiplié par $n$. Avec Q39, il vient
$$\boxed{\mathbb E\bigl(e^{t\langle X\mid Y\rangle}\bigr)\le\exp(t^2/(2n))}.$$
Le facteur $1/n$ dans l'exposant final est cohérent avec le fait que le produit scalaire est une **moyenne** de $n$ signes indépendants.

### Q41
> [!INDICATION]
> Markov concerne une variable positive. Transformer l'événement à majorer en utilisant une fonction strictement croissante si $t>0$.

#### Solution

Pour $t>0$, l'exponentielle de paramètre $t$ conserve l'ordre :
$$\{Z\ge\lambda\}=\{e^{tZ}\ge e^{t\lambda}\}.$$
La variable $e^{tZ}$ est positive et intégrable par hypothèse. L'inégalité de Markov au seuil $e^{t\lambda}>0$ donne
$$\begin{aligned}
\mathbb P(Z\ge\lambda)
&\le \frac{\mathbb E(e^{tZ})}{e^{t\lambda}}\\
&\le\exp\left(\frac{\sigma^2t^2}{2}-\lambda t\right).
\end{aligned}$$
Pour $t=0$, l'égalité d'événements utilisée au début n'est pas requise : le majorant à prouver est simplement $1$. **Tous les $t\ge 0$ sont couverts.**

### Q42
> [!INDICATION]
> Q41 donne toute une famille de majorants. Pour quel choix du paramètre le majorant est-il le plus petit ?

> [!INDICATION]
> Pour la seconde queue, vérifier l'hypothèse sur la fonction exponentielle de $-Z$ ; ne pas supposer que la loi de $Z$ est symétrique.

#### Solution

À $\lambda$ fixé, minimisons l'exposant $f(t)=\sigma^2t^2/2-\lambda t$. Sa dérivée vaut $\sigma^2t-\lambda$ et sa dérivée seconde est strictement positive. Le minimum est atteint en $t_*=\lambda/\sigma^2$, qui est admissible car positif. En l'utilisant dans Q41,
$$\mathbb P(Z\ge\lambda)\le\exp\left(-\frac{\lambda^2}{2\sigma^2}\right).$$

Pour $-Z$, l'espérance de $e^{t(-Z)}$ est contrôlée par l'hypothèse évaluée en $-t$. Comme le majorant dépend de $t^2$, il est inchangé. On obtient dès lors la même borne pour $\mathbb P(-Z\ge\lambda)$. Les événements $\{Z\ge\lambda\}$ et $\{-Z\ge\lambda\}$ recouvrent $\{|Z|\ge\lambda\}$, d'où
$$\boxed{\mathbb P(|Z|\ge\lambda)\le 2\exp\left(-\frac{\lambda^2}{2\sigma^2}\right)}.$$

> [!METHODE]
> Le paramètre $t$ est un auxiliaire de preuve : après Markov, il est libre. Ne pas le fixer avant d'avoir vu comment le majorant dépend du seuil $\lambda$.

### Q43
> [!INDICATION]
> Comparer les coefficients de $t^2/2$ dans Q40 et dans l'hypothèse de Q41. Distinguer $\sigma$ de $\sigma^2$.

#### Solution

Pour $Z=\langle X\mid Y\rangle$, l'espérance exponentielle existe pour tout réel $t$ ; la variable a même un support fini. Dans Q40, le coefficient de $t^2/2$ est $1/n$. On peut donc prendre $\sigma^2=1/n$. Pour $\varepsilon>0$, on applique Q42 au seuil $\lambda=\varepsilon$ :
$$\boxed{\mathbb P\bigl(|\langle X\mid Y\rangle|\ge\varepsilon\bigr)\le 2\exp(-n\varepsilon^2/2)}.$$
Pour $\varepsilon=0$, la probabilité vaut $1$ et le majorant vaut $2$ ; l'inégalité demeure vraie.

### Q44
> [!INDICATION]
> Nommer l'événement défavorable pour une paire. Combien y a-t-il de paires non ordonnées et quelle inégalité s'applique à leur réunion sans hypothèse d'indépendance ?

#### Solution

Pour $1\le i<j\le N$, notons $B_{ij}$ l'événement $|\langle X^i\mid X^j\rangle|\ge\varepsilon$. Les coordonnées non normalisées des deux vecteurs en jeu sont $2n$ signes mutuellement indépendants. La probabilité de $B_{ij}$ admet donc le majorant de Q43.

Il y a $\binom N2$ choix de la paire. La sous-additivité de la probabilité donne
$$\begin{aligned}
\mathbb P\left(\bigcup_{i<j}B_{ij}\right)
&\le \sum_{i<j}\mathbb P(B_{ij})\\
&\le \binom N2\,2\exp(-n\varepsilon^2/2)\\
&=N(N-1)\exp(-n\varepsilon^2/2).
\end{aligned}$$
Pour $N=1$, il n'y a aucune paire : la réunion est vide et le majorant est nul.

> [!PIEGE]
> Les événements concernant plusieurs paires peuvent faire intervenir des vecteurs communs. On ne multiplie pas leurs probabilités : la somme est une majoration qui ne demande aucune indépendance entre événements.

### Q45
> [!INDICATION]
> Faire apparaître un logarithme dans l'exposant du majorant de Q44. Conserver le nombre exact de paires pour obtenir une inégalité stricte.

#### Solution

Supposons $\varepsilon>0$, comme le requiert l'écriture de l'hypothèse avec $\varepsilon^2$ au dénominateur. Cette hypothèse donne $n\varepsilon^2/2\ge 2\ln N$, donc
$$\exp(-n\varepsilon^2/2)\le N^{-2}.$$
En substituant dans Q44 et en simplifiant,
$$\mathbb P\left(\bigcup_{i<j} B_{ij}\right)\le 1-\frac1N.$$
Le nombre $N$ étant un entier strictement positif, **cette probabilité est strictement inférieure à $1$**. C'est le facteur $N-1$ et non $N$ dans Q44 qui assure la stricte inégalité, même lorsque $n\varepsilon^2=4\ln N$.

### Q46
> [!INDICATION]
> Décrire une issue qui n'appartient à aucun événement défavorable. Pourquoi suffit-il de prouver que le complémentaire a une probabilité positive ?

> [!INDICATION]
> Vérifier la norme de chaque vecteur obtenu. Pour le seuil nul ou une famille à un seul vecteur, revenir à la condition portant sur les paires.

#### Solution

Dans le cas $N\ge 2$, l'hypothèse $N\le\exp(n\varepsilon^2/4)$ impose $\varepsilon>0$. En prenant le logarithme, on retrouve précisément l'hypothèse de Q45. Avec les notations de Q44,
$$\mathbb P\left(\bigcap_{i<j}B_{ij}^{\,c}\right)>0.$$
Cet événement ne peut pas être vide. Prenons-y une issue $\omega$ et fixons les vecteurs déterministes $u_i=X^i(\omega)$. Chacun est unitaire : la somme des carrés de ses coordonnées est $n\times(1/n)$. De plus, pour cette **même issue**, chaque paire distincte vérifie $|\langle u_i\mid u_j\rangle|<\varepsilon$. Comme il y a un nombre fini de paires, le maximum de ces valeurs est encore strictement inférieur à $\varepsilon$. On obtient en particulier **la famille demandée, de cohérence au plus $\varepsilon$**.

Si $N=1$, un vecteur unitaire quelconque convient au sens de la condition sur les paires, qui est vide. Formellement, Q36 ne définit $C(u)$ que pour au moins deux indices ; on peut prolonger la cohérence par $0$ pour un singleton. Le cas $\varepsilon=0$ ne permet pas de valeur de $N$ strictement supérieure à $1$ sous la borne annoncée. Enfin, si « entier naturel » inclut $N=0$ dans la conclusion, la famille vide vérifie la même condition sans paire.

> [!METHODE]
> Pour prouver une existence simultanée, il ne suffirait pas de choisir séparément une issue favorable à chaque paire. C'est le contrôle de la **réunion de tous les échecs** qui assure une réalisation convenant à toutes les paires à la fois.

## Bilan

- **Lire une preuve de nilpotence par son exposant.** Pour un produit ou une somme, préciser quelle puissance est nulle et où intervient la commutation. Pour la réciproque de Q9, c'est le degré deux du polynôme caractéristique qui est décisif.
- **Choisir les bons groupes de variables.** À Q22, on sépare une ligne du reste de la matrice ; à Q30, on fixe le sous-espace construit avec les colonnes précédentes ; à Q39, on groupe les signes par indice de coordonnée.
- **Passer d'une dimension à un cardinal.** Les $d$ coordonnées bien choisies de Q15 déterminent tout un vecteur du sous-espace. Pour des vecteurs de signes, cela donne au plus $2^d$ possibilités, même si le sous-espace est situé dans un espace de bien plus grande dimension.
- **Passer d'une probabilité à une existence.** Pour une paire, l'inégalité exponentielle se renforce avec $n$. Pour une famille, il faut payer le nombre de paires. L'équilibre de ces deux quantités explique l'apparition du seuil $\ln N$ dans la condition sur la dimension.

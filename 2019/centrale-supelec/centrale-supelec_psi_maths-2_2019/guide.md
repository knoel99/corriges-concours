# Centrale-Supélec PSI — Maths 2 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L’épreuve comporte **49 questions en 4 heures**, calculatrice autorisée. Son objet est de classer les matrices nilpotentes : dans quelle base sont-elles simples à écrire, et comment reconnaître sans connaître cette base que deux d’entre elles sont semblables ?

- **Partie I, Q1 à Q26.** L’indice 2 fait apparaître des paires de vecteurs $(e,u(e))$. Les questions sur le spectre, le polynôme caractéristique et les polynômes annulateurs fournissent ensuite des outils pour l’étude des racines carrées.
- **Partie II, Q27 à Q49.** Les paires deviennent des chaînes de longueur quelconque. Il faut prouver que les chaînes peuvent former une base, puis retrouver leurs longueurs à partir des rangs. Le problème se termine par un dénombrement et sa traduction en Python.

**Prérequis.** Théorème du rang, bases adaptées, matrices semblables, trigonalisation, théorème de Cayley-Hamilton, raisonnement par récurrence et bijections entre ensembles finis. On utilise la convention $\chi_A(X)=\det(XI_n-A)$.

**Gestion du temps.** Un découpage possible est de réserver 1 h 40 à la partie I, 1 h 20 à la construction et à l’unicité de la forme réduite, 45 min aux applications et à l’algorithme, puis 15 min à la relecture. Les deux passages qui demandent de construire quelque chose, et pas seulement de calculer, sont Q23 et Q30. En cas de blocage sur Q30, son résultat permet de poursuivre dès Q31 ; le dénombrement de Q44 à Q48 peut aussi être cherché séparément.

## Partie I — Premiers résultats

L’indice est un **premier** exposant d’annulation. Il fournit donc deux informations : une puissance est nulle, et celle qui la précède ne l’est pas. C’est la seconde information qui permettra de construire les bases.

### Q1
> [!INDICATION]
> Revenir à la puissance figurant dans la définition, en distinguant $u^1$ de $u^0$.

#### Solution
Dire que l’indice est 1 impose déjà $u^1=0$, c’est-à-dire $u=0$. Réciproquement, pour l’endomorphisme nul, le premier exposant positif qui convient est bien 1. **C’est exactement l’endomorphisme nul.**

## I.A — Réduction d’une matrice de $\mathcal M_2(\mathbb C)$ nilpotente d’indice 2

### Q2
> [!INDICATION]
> Que signifierait, pour l’application $u^{p-1}$, l’échec du choix de $x$ ?

#### Solution
Si $u^{p-1}(x)$ était nul pour tout $x\in E$, on aurait $u^{p-1}=0$. Comme $p\ge 2$, cela fournirait un exposant positif annulateur strictement inférieur à $p$. Par minimalité, **il existe $x$ tel que $u^{p-1}(x)\ne 0$**. On conserve ce choix dans les questions suivantes.

### Q3
> [!INDICATION]
> Dans une relation entre les itérés de $x$, repérer le premier coefficient non nul.

> [!INDICATION]
> Choisir la puissance de $u$ qui envoie le vecteur correspondant sur le dernier vecteur non nul de la chaîne.

#### Solution
Considérons une relation
$$\sum_{k=0}^{p-1}a_k u^k(x)=0.$$
Si elle n’est pas triviale, soit $h$ le plus petit indice tel que $a_h\ne 0$. Après application de $u^{p-1-h}$, le terme d’indice $h$ devient $a_hu^{p-1}(x)$. Les termes d’indice supérieur font intervenir des puissances d’exposant au moins $p$, donc disparaissent. Ceux d’indice inférieur avaient déjà un coefficient nul.

Il resterait $a_hu^{p-1}(x)=0$, en contradiction avec Q2. La famille est **libre**. Son cardinal $p$ ne dépasse pas la dimension 2, et l’hypothèse exclut $p=1$. Ainsi $\boxed{p=2}$.

> [!METHODE]
> La preuve de liberté ne dépend pas de la dimension 2. En dimension $n$, un vecteur dont le dernier itéré non nul est $u^{p-1}(x)$ fournit $p$ vecteurs libres, donc $p\le n$.

### Q4
> [!INDICATION]
> Commencer par une inclusion valable pour toute application de carré nul. Utiliser la dimension 2 seulement ensuite.

#### Solution
Si $y=u(z)$, alors $u(y)=u^2(z)=0$. Ainsi $\operatorname{Im}u\subseteq\ker u$. De plus, $u(x)$ est non nul par Q2 et Q3. L’image et le noyau ont donc chacun une dimension au moins égale à 1. Or le théorème du rang dit que la somme de ces deux dimensions vaut 2. Elles valent toutes deux 1 : l’inclusion est une égalité.
$$\boxed{\operatorname{Im}u=\ker u}$$

### Q5
> [!INDICATION]
> L’ordre des deux vecteurs de la base doit placer le $1$ du bloc du côté demandé de la diagonale.

#### Solution
Posons $e_1=x$ et $e_2=u(x)$. Ces deux vecteurs sont libres d’après Q3 et forment donc une base de $E$. On a $u(e_1)=e_2$ et $u(e_2)=0$. Les colonnes de la matrice sont les coordonnées de ces deux images :
$$\operatorname{Mat}_{(e_1,e_2)}(u)=\begin{pmatrix}0&0\\1&0\end{pmatrix}=J_2.$$

> [!PIEGE]
> En écrivant la base dans l’ordre inverse, on trouverait $J_2^\top$. Dans tout ce sujet, une chaîne est écrite du vecteur initial vers son dernier itéré non nul.

### Q6
> [!INDICATION]
> Utiliser une base adaptée pour le sens direct. Pour la réciproque, chercher un polynôme annulateur à l’aide des deux données scalaires.

#### Solution
Une matrice nilpotente de taille 2 est soit nulle, soit d’indice au moins 2. Dans ce dernier cas, Q3 et Q5 montrent qu’elle est semblable à $J_2$. La trace et le déterminant, invariants de similitude, sont nuls dans les deux cas.

Inversement, la formule en taille 2 est
$$\chi_A(X)=X^2-\operatorname{tr}(A)X+\det A.$$
Si les deux scalaires sont nuls, $\chi_A=X^2$. Le théorème de Cayley-Hamilton donne alors $A^2=0$, ce qui suffit, même si $A=0$. **En taille 2, trace nulle et déterminant nul caractérisent ensemble la nilpotence.**

## I.B — Réduction d’une matrice de $\mathcal M_n(\mathbb C)$ nilpotente d’indice 2

En dimension supérieure, l’image peut être strictement plus petite que le noyau. Il s’agit de comprendre quels vecteurs ajouter aux paires de Q5 pour obtenir une base complète.

### Q7
> [!INDICATION]
> Écrire un élément de l’image sous la forme $u(x)$, puis traduire l’inclusion obtenue en termes de dimensions.

#### Solution
Si $y=u(x)$, l’hypothèse $u^2=0$ donne $u(y)=0$. Ainsi $\operatorname{Im}u\subseteq\ker u$. Le théorème du rang donne $\dim\ker u=n-r$. La dimension $r$ de l’image est donc au plus $n-r$, soit $\boxed{2r\le n}$.

### Q8
> [!INDICATION]
> Pour construire les paires, est-il plus simple de choisir les antécédents ou leurs images en premier ?

> [!INDICATION]
> Tester la liberté de la famille entière en appliquant $u$ à une relation linéaire.

#### Solution
Choisissons d’abord une base $(f_1,\ldots,f_r)$ de l’image. Chaque $f_i$ possède au moins un antécédent $e_i$. Puisque l’image est le noyau, $u(f_i)=0$ et le théorème du rang donne $n=2r$.

Supposons que $\sum_i(a_i e_i+b_i f_i)=0$. En appliquant $u$, il vient $\sum_i a_i f_i=0$. La liberté des $f_i$ impose $a_i=0$ pour tout $i$. La relation initiale se réduit à $\sum_i b_i f_i=0$, donc les $b_i$ sont nuls à leur tour. Il y a $n$ vecteurs libres : **les paires $(e_i,u(e_i))$, placées les unes après les autres, forment une base**.

> [!METHODE]
> Il n’est pas nécessaire de chercher des antécédents « bien choisis ». Que leurs images soient libres suffit à séparer leurs coefficients dans la relation.

### Q9
> [!INDICATION]
> Lire les colonnes deux par deux : quelles coordonnées peuvent être non nulles dans chacune des images ?

#### Solution
Le vecteur occupant la place $2i-1$ est envoyé sur celui de place $2i$, et celui de place $2i$ est envoyé sur zéro. Il n’y a aucun coefficient reliant deux paires différentes. La matrice est donc
$$\boxed{\operatorname{diag}(\underbrace{J_2,\ldots,J_2}_{r\text{ blocs}})}$$

### Q10
> [!INDICATION]
> Chercher où compléter la base de l’image pour conserver la propriété « être annulé par $u$ ».

#### Solution
Comme $\operatorname{Im}u\subsetneq\ker u$, une base $(f_1,\ldots,f_r)$ de l’image peut être complétée dans le noyau par une famille $(v_1,\ldots,v_{n-2r})$. Le nombre $n-2r$ est la différence entre la dimension $n-r$ du noyau et le nombre $r$ de vecteurs déjà choisis.

Prenons un antécédent $e_i$ de chaque $f_i$. Pour tester la liberté, écrivons
$$\sum_{i=1}^r(a_i e_i+b_i f_i)+\sum_{j=1}^{n-2r}c_jv_j=0.$$
L’application de $u$ laisse seulement la relation $\sum_i a_i f_i=0$, donc les $a_i$ sont tous nuls. Les autres coefficients portent alors sur la base du noyau et s’annulent tous. La famille est libre ; elle contient $2r+(n-2r)$ vecteurs, donc **c’est la base demandée**, dans l’ordre $e_1,f_1,\ldots,e_r,f_r,v_1,\ldots,v_{n-2r}$.

### Q11
> [!INDICATION]
> Séparer le rôle d’une paire et celui d’un vecteur ajouté à la fin de la base.

#### Solution
Chaque paire fournit un bloc $J_2$, comme en Q9. Les vecteurs $v_j$ appartiennent au noyau ; chacun donne donc une colonne nulle et constitue à lui seul une chaîne de longueur 1. La matrice cherchée est
$$\boxed{\operatorname{diag}(\underbrace{J_2,\ldots,J_2}_{r},\underbrace{J_1,\ldots,J_1}_{n-2r})}$$

## I.C — Valeurs propres, polynôme caractéristique, polynômes annulateurs d’une matrice nilpotente

Deux faits de cours sont utiles : sur $\mathbb C$, le polynôme caractéristique est scindé ; le théorème de Cayley-Hamilton affirme que $\chi_A(A)=0$, sans hypothèse de diagonalisabilité.

### Q12
> [!INDICATION]
> Appliquer une puissance annulatrice de $A$ à un vecteur propre. Vérifier ensuite que la seule valeur possible est effectivement présente.

#### Solution
Soient $\lambda$ une valeur propre et $v$ un vecteur propre associé. Si $A^p=0$, alors $A^pv=\lambda^pv$ donne $\lambda^pv=0$. Comme $v\ne 0$, cela impose $\lambda=0$.

D’autre part, $A$ ne peut être inversible : sa puissance $A^p$ serait alors inversible, ce qui est faux puisque $n\ge 1$. Son noyau contient donc un vecteur non nul. On a bien l’égalité $\boxed{\operatorname{Sp}(A)=\{0\}}$, et pas seulement une inclusion.

### Q13
> [!INDICATION]
> Examiner les termes diagonaux dans une base de diagonalisation.

#### Solution
Si $A$ est diagonalisable, elle est semblable à une matrice diagonale formée de ses valeurs propres. Si elle est en outre nilpotente, ces valeurs sont toutes nulles d’après Q12. La diagonale est la matrice nulle, laquelle n’est semblable qu’à elle-même. Réciproquement, $0$ est diagonalisable et nilpotente. **La seule matrice cherchée est $0_n$.**

### Q14
> [!INDICATION]
> À l’aller, utiliser les racines et le degré du polynôme caractéristique. Au retour, utiliser son évaluation sur la matrice.

#### Solution
Si $A$ est nilpotente, Q12 impose que $0$ soit la seule racine de $\chi_A$. Le polynôme est scindé sur $\mathbb C$, unitaire et de degré $n$, donc il vaut $X^n$. Dans l’autre sens, si $\chi_A=X^n$, Cayley-Hamilton donne $A^n=0$, définition de la nilpotence. On obtient
$$\boxed{A\text{ nilpotente}\ \Longleftrightarrow\ \chi_A=X^n}$$

Cela fournit aussi une puissance annulatrice connue à partir de la seule taille de la matrice.

### Q15
> [!INDICATION]
> Dans quel cas la connaissance du spectre, même sans liste de multiplicités, suffit-elle à retrouver ici tout le polynôme caractéristique ?

#### Solution
Si $0$ est l’unique valeur propre, le polynôme caractéristique, scindé sur $\mathbb C$, n’a que des facteurs linéaires égaux à $X$ lorsqu’on les prend unitaires. Il est donc égal à $X^n$. La réciproque de Q14 donne alors **la nilpotence de $A$**.

> [!PIEGE]
> « $0$ est valeur propre » signifie seulement que la matrice n’est pas inversible. C’est le mot « unique », joint au fait que le polynôme est scindé, qui permet de conclure.

### Q16
> [!INDICATION]
> Se rappeler comment se calcule le déterminant d’une triangulaire et sous quelle hypothèse une matrice est trigonalisable.

#### Solution
Si $A$ est triangulaire à diagonale nulle, $XI_n-A$ est triangulaire de diagonale constante $X$. Son déterminant vaut $X^n$, donc $A$ est nilpotente d’après Q14.

Inversement, si $A$ est nilpotente, son polynôme caractéristique est $X^n$. Il est scindé, ce qui autorise la trigonalisation. Les valeurs sur la diagonale de la matrice triangulaire obtenue sont ses valeurs propres, donc sont toutes nulles. **La nilpotence équivaut ainsi à la similitude avec une triangulaire à diagonale nulle.**

### Q17
> [!INDICATION]
> Écrire le multiple sous forme factorisée avant de substituer la matrice à l’indéterminée.

#### Solution
Si $P=X^pH$ dans $\mathbb C[X]$, alors $P(A)=A^pH(A)$. Le facteur $A^p$ est nul par hypothèse, d’où $P(A)=0$. **Tous les multiples de $X^p$ sont donc annulateurs.**

### Q18
> [!INDICATION]
> Tester l’action du polynôme sur un vecteur pour lequel tous les termes de degré positif disparaissent.

#### Solution
Par Q12, il existe $v\in\ker A$ non nul. Sur ce vecteur, chaque puissance $A^k$ avec $k\ge 1$ est nulle, mais $A^0v=v$. Ainsi $P(A)v=P(0)v$. Puisque $P$ annule $A$, le membre de gauche est nul. On en déduit $\boxed{P(0)=0}$.

### Q19
> [!INDICATION]
> Passer à la matrice triangulaire de Q16. Que devient sa diagonale lorsqu’on évalue un polynôme ?

> [!INDICATION]
> Dans la factorisation de $P(A)$, identifier le facteur que l’on peut simplifier.

#### Solution
Supposons d’abord $P\ne 0$, afin que la multiplicité $m$ soit définie. Écrivons $A=STS^{-1}$ avec $T$ triangulaire à diagonale nulle. L’évaluation des polynômes respecte la similitude :
$$Q(A)=S Q(T) S^{-1}.$$
Toute puissance strictement positive de $T$ est triangulaire à diagonale nulle. Le terme constant de $Q$ fournit donc à lui seul la diagonale de $Q(T)$, égale à $Q(0)$ en chaque position. Comme $Q(0)\ne 0$, le déterminant est non nul, et **$Q(A)$ est inversible**.

Puis $0=P(A)=A^mQ(A)$. En multipliant à droite par $Q(A)^{-1}$, il vient $A^m=0$. Le premier exposant annulateur étant $p$, on a $m\ge p$, soit **$X^p\mid P$**. Pour $P=0$, la divisibilité est immédiate sans parler de multiplicité.

> [!METHODE]
> Q17 et Q19 donnent les deux sens : pour trouver tous les polynômes annulateurs, il suffit ici de connaître l’indice, pas les coefficients de la matrice.

## I.D — Racines carrées de matrices nilpotentes

Chercher une racine ne revient pas à extraire la racine de chaque coefficient. Deux contraintes sont plus efficaces : une racine commute avec son carré, et ses puissances paires sont les puissances de ce carré.

### I.D.1) Étude de la matrice $A$ d’ordre 3

### Q20
> [!INDICATION]
> Comparer les colonnes avant tout calcul de déterminant.

> [!INDICATION]
> Compléter une base du noyau en une base de l’espace. Combien de termes diagonaux faut-il encore connaître ?

#### Solution
La première colonne est $w=(1,2,1)^\top$ ; les suivantes sont $3w$ et $-7w$. Ainsi $A$ est de **rang 1**. La diagonale donne **$\operatorname{tr}(A)=0$**, car $1+6-7=0$.

Le noyau est de dimension 2. Dans une base commençant par deux vecteurs du noyau, la matrice possède deux premières colonnes nulles. Elle est donc triangulaire ; son troisième terme diagonal est égal à la trace, les deux autres étant nuls. On en déduit **$\chi_A=X^3$** sans développer de déterminant. Q14 assure la nilpotence.

Pour l’indice, l’image est la droite $\mathbb Cw$. Or, avec $L=\begin{pmatrix}1&3&-7\end{pmatrix}$, on a $A=wL$ et $Lw=0$. Donc $Aw=0$ : toute l’image est annulée dès l’application suivante de $A$. Ainsi $A^2=0$ mais $A\ne 0$, d’où **l’indice 2**.

> [!PIEGE]
> De $\chi_A=X^3$, on déduit $A^3=0$, mais pas que l’indice est 3. Il faut tester si une puissance antérieure est déjà nulle.

### Q21
> [!INDICATION]
> Reprendre la construction de Q10. Comme vecteur initial de la paire, essayer un vecteur canonique dont la colonne est non nulle.

#### Solution
Choisissons $e=(1,0,0)^\top$ ; son image est $f=w$ et $u(f)=0$. Pour le dernier vecteur, il faut un élément de $\ker u$ indépendant de $f$. Le noyau est défini par l’équation $x+3y-7z=0$ ; on peut donc prendre $v=(-3,1,0)^\top$.

En plaçant les nouvelles coordonnées de base sous forme de colonnes exprimées dans la base canonique, on obtient
$$P=\begin{pmatrix}1&1&-3\\0&2&1\\0&1&0\end{pmatrix}.$$
Son déterminant vaut $-1$, donc ces colonnes forment bien une base. Dans l’ordre $(e,f,v)$, on lit $D=\operatorname{diag}(J_2,J_1)$. La relation sur les colonnes est $AP=PD$, soit
$$\boxed{A=PDP^{-1}}$$

### Q22
> [!INDICATION]
> Une application commute avec ses puissances. Traduire cette commutation sur les vecteurs de l’image, puis sur ceux du noyau.

#### Solution
On a $\rho u=\rho^3=u\rho$. Pour un élément $y=u(x)$ de l’image, $\rho(y)=u(\rho(x))$ est encore une image. Pour un élément $y$ du noyau, $u(\rho(y))=\rho(u(y))=0$ montre que $\rho(y)$ appartient au noyau. **Les deux sous-espaces sont stables par $\rho$.**

Enfin, $\rho^4=(\rho^2)^2=u^2=0$. Cela suffit pour conclure que **$\rho$ est nilpotent**, sans avoir à calculer sa matrice.

### Q23
> [!INDICATION]
> Ordonner provisoirement les vecteurs de Q21 en commençant par une base de l’image, puis en la complétant dans le noyau.

> [!INDICATION]
> Exploiter la diagonale de la matrice de $\rho$ dans cet ordre. Pour imposer l’équation finale, calculer le carré sur les vecteurs de base.

#### Solution
Les sous-espaces stables repérés en Q22 sont emboîtés :
$$\mathbb C f=\operatorname{Im}u\ \subset\ \operatorname{Vect}(f,v)=\ker u.$$
Dans la base $(f,v,e)$, la matrice de $\rho$ est donc triangulaire supérieure. Sa diagonale est nulle puisque $\rho$ est nilpotent. Cela donne successivement
$$\begin{aligned}
\rho(f)&=0,\\
\rho(v)&=c f,\\
\rho(e)&=b f+t v
\end{aligned}$$
pour des scalaires $b,c,t$. Le carré annule déjà $f$ et $v$, comme $u$. Sur le dernier vecteur, $\rho^2(e)=tc f$, alors que $u(e)=f$. Il reste donc l’unique condition $tc=1$ ; le coefficient $b$ est quelconque.

Revenons à **l’ordre $(e,f,v)$**, qui est celui des colonnes de $P$. Dans cette base, la matrice de $\rho$ s’écrit
$$S(b,t)=\begin{pmatrix}0&0&0\\ b&0&1/t\\ t&0&0\end{pmatrix}.$$
Réciproquement, pour tout $b\in\mathbb C$ et tout $t\ne 0$, les images précédentes montrent que $S(b,t)^2=D$. La conjugaison par $P$ donne ainsi toutes les racines, sans solution supplémentaire :
$$\boxed{\{P S(b,t)P^{-1}: b\in\mathbb C,\ t\in\mathbb C^\ast\}}$$

> [!METHODE]
> Le changement temporaire d’ordre sert à voir les zéros imposés par la stabilité. Revenir à l’ordre initial avant de conjuguer évite de devoir recalculer une matrice de passage.

### I.D.2) Équation $R^2=J_3$

### Q24
> [!INDICATION]
> Comparer ce que disent les puissances paires et ce que permet la dimension de l’espace.

#### Solution
Si $R^2=J_3$, deux élévations à une puissance donnent
$$R^4=J_3^2=\begin{pmatrix}0&0&0\\0&0&0\\1&0&0\end{pmatrix}$$
et $R^6=J_3^3=0$. La seconde égalité rend $R$ nilpotente. Or une matrice nilpotente de taille 3 a pour polynôme caractéristique $X^3$ et vérifie $R^3=0$ par Cayley-Hamilton. On aurait en particulier $R^4=0$, contrairement à la première égalité. **Il n’y a aucune solution.**

### I.D.3) Équation $R^2=V$ en dimension $n$

### Q25
> [!INDICATION]
> Traduire les deux informations contenues dans l’indice de $V$ en informations sur des puissances de $R$, puis utiliser la taille de $R$.

#### Solution
Supposons $R^2=V$. Comme $V^p=0$, on a $R^{2p}=0$. Comme $V^{p-1}\ne 0$, on a aussi $R^{2p-2}\ne 0$. Ainsi $R$ est nilpotente et son indice $q$ vérifie
$$2p-1\le q\le 2p.$$
La borne de dimension de Q3, ou Q14 avec Cayley-Hamilton, donne $q\le n$. L’existence d’une racine nécessiterait donc $2p-1\le n$. **Si $2p-1>n$, l’équation n’a pas de solution.**

> [!PIEGE]
> La preuve donne une condition nécessaire d’existence. Elle ne construit pas de racine lorsque cette condition est vérifiée.

### Q26
> [!INDICATION]
> Inverser le point de vue : choisir d’abord une matrice à élever au carré, en veillant à ce que le carré ne soit pas nul.

#### Solution
Prenons $R=J_n$ et posons $V=R^2$. Dans la base canonique, $J_n$ décale $e_i$ sur $e_{i+1}$ tant que $i<n$, puis annule $e_n$. Après $k$ applications de $V$, le décalage est de $2k$ places. Toute la base est annulée exactement lorsque $2k\ge n$ : si $2k<n$, le vecteur $e_1$ a encore une image non nulle.

Ainsi **$V=J_n^2$** est nilpotente d’indice $\lceil n/2\rceil$, avec la racine carrée $J_n$. Pour chaque $n\ge 3$, cet indice est au moins 2, comme demandé.

## Partie II — Deuxième partie

La partie I construisait des paires ; on cherche maintenant une base formée de chaînes plus longues. L’existence de cette base et l’unicité de la liste des longueurs sont deux questions distinctes, traitées respectivement en II.A et II.B.

## II.A — Réduction des matrices nilpotentes

### Q27
> [!INDICATION]
> Avant d’itérer l’application induite, écrire tout vecteur de son espace de départ sous la forme $u(z)$.

#### Solution
Posons $F=\operatorname{Im}u$. Si $y\in F$, alors $u(y)$ est une image par $u$ et appartient à $F$. On peut donc définir $w=u|_F$ comme endomorphisme de $F$.

Pour $y=u(z)$, on a $w^k(y)=u^{k+1}(z)$. Tout vecteur de $F$ s’écrivant ainsi, la puissance $w^{p-1}$ est nulle. Mais il existe $z$ tel que $u^{p-1}(z)\ne 0$ ; pour ce choix, $w^{p-2}(u(z))\ne 0$. Par conséquent
$$\boxed{\text{l’indice de }w\text{ est }p-1}$$
Le raisonnement vaut aussi pour $p=2$ : la puissance $w^0$ est alors l’identité de l’image, qui n’est pas l’espace nul.

### Q28
> [!INDICATION]
> Tester la stabilité sur les générateurs. Pour l’existence du premier exposant, chercher un exposant qui convient déjà pour tout vecteur.

#### Solution
L’espace $C_u(x)$ est engendré par les $u^k(x)$ pour $k\ge 0$. L’image du générateur de rang $k$ est celui de rang $k+1$. Par linéarité, l’image de toute combinaison linéaire de générateurs reste dans cet espace : **il est stable**.

L’ensemble des exposants positifs qui annulent $x$ contient $p$ ; c’est une partie non vide de $\mathbb N$ et elle admet un plus petit élément $s(x)$. Comme $x\ne 0$, on a bien $u^{s(x)-1}(x)\ne 0$, y compris si $s(x)=1$. Le nombre $s(x)$ est une longueur propre au vecteur choisi, pas nécessairement l’indice de $u$.

### Q29
> [!INDICATION]
> Reprendre la preuve de liberté de Q3 avec le dernier itéré non nul du vecteur choisi, puis vérifier séparément que la famille engendre l’espace demandé.

#### Solution
Notons $s=s(x)$. Les itérés d’exposant au moins $s$ sont nuls. Par la définition même de $C_u(x)$, la famille
$$(x,u(x),\ldots,u^{s-1}(x))$$
est donc génératrice. Si elle satisfaisait une relation non triviale, on prendrait le plus petit indice $h$ de coefficient non nul. En appliquant $u^{s-1-h}$, il resterait un multiple non nul de $u^{s-1}(x)$ égal à zéro, ce qui est impossible. La famille est **une base de $C_u(x)$**.

L’application induite décale chaque vecteur vers le suivant et annule le dernier. Sa matrice dans cette base est **$J_{s(x)}$**. Pour $x$ dans le noyau, il s’agit simplement de $J_1$ sur une droite.

### Q30
> [!INDICATION]
> Formuler la récurrence pour tous les espaces de dimension finie à indice fixé. Q27 indique à quel espace appliquer l’hypothèse.

> [!INDICATION]
> Considérer une chaîne de l’image. De quel côté peut-on lui ajouter un vecteur en prenant un antécédent ?

> [!INDICATION]
> Dans la famille ainsi construite, distinguer les vecteurs dont les images constituent la base déjà connue et ceux qui sont annulés. Où compléter cette seconde famille ?

#### Solution
**Initialisation.** À l’indice 1, $u=0$. Si $(b_1,\ldots,b_n)$ est une base de $E$, chaque $C_u(b_i)$ est la droite $\mathbb C b_i$ et ces droites ont pour somme directe $E$.

**Construction à l’indice $p$.** Supposons le résultat établi à l’indice $p-1$ et posons $F=\operatorname{Im}u$. La restriction de $u$ à $F$ est de cet indice par Q27. L’hypothèse de récurrence et Q29 fournissent une base de $F$ faite de chaînes. Écrivons la chaîne numéro $i$ sous la forme
$$(y_i,u(y_i),\ldots,u^{s_i-1}(y_i)),$$
et notons $z_i$ son dernier vecteur. Comme $y_i\in F$, il existe $x_i\in E$ tel que $u(x_i)=y_i$. On prolonge la chaîne **par le début**, en plaçant $x_i$ devant $y_i$.

Chaque $z_i$ appartient au noyau, et les $z_i$ sont libres car ce sont des vecteurs distincts de la base de $F$. Complétons la famille des $z_i$ en une base de $\ker u$ par des vecteurs $v_j$. Chacun de ces nouveaux vecteurs constitue une chaîne à lui seul.

**Vérification.** Dans la famille réunissant les chaînes prolongées et les vecteurs $v_j$, on distingue deux groupes :

- les vecteurs non terminaux, dont les images sont, chacune une fois, **tous les vecteurs de la base de $F$** ;
- les vecteurs terminaux, à savoir les $z_i$ et les $v_j$, qui forment **une base du noyau**.

En appliquant $u$ à une relation sur toute la famille, la liberté de la base de $F$ impose que tous les coefficients du premier groupe soient nuls. La liberté de la base du noyau annule ensuite ceux du second groupe. La famille est libre, et son cardinal vaut $\dim F+\dim\ker u=n$. C’est une base de $E$.

Chaque groupe de vecteurs d’une même chaîne est la base d’un espace cyclique, engendré par $x_i$ ou par $v_j$. En regroupant la base par chaînes, on obtient **une somme directe d’espaces cycliques égale à $E$**. La récurrence est achevée.

> [!PIEGE]
> Un supplémentaire pris arbitrairement dans $E$ n’est pas nécessairement stable. Ici, les vecteurs qui manquent sont choisis dans le noyau : les droites qu’ils engendrent sont bien stables.

### Q31
> [!INDICATION]
> Concaténer les bases de Q29. Dans quel sous-espace se trouve l’image d’un vecteur de chaque groupe ?

#### Solution
Dans une somme directe, la concaténation des bases des termes est une base de l’espace total. Comme chaque $C_u(x_i)$ est stable, aucune coordonnée de l’image d’un de ses vecteurs n’apparaît dans un autre groupe. Les seuls blocs non nuls possibles sont donc sur la diagonale ; Q29 identifie ces blocs. La matrice est
$$\boxed{\operatorname{diag}\bigl(J_{s(x_1)},\ldots,J_{s(x_t)}\bigr)}$$

## II.B — Partitions d’entiers

Il est maintenant possible d’oublier les vecteurs de la base et de ne retenir que les longueurs de chaînes. Pour prouver que ces nombres sont des invariants, on va les reconstruire à partir des rangs des puissances, qui se mesurent dans n’importe quelle base.

### Q32
> [!INDICATION]
> Que représente la somme des longueurs ? Quel ordre faut-il adopter pour satisfaire la définition d’une partition ?

#### Solution
Q30 et Q31 donnent des chaînes de longueurs strictement positives. Leur réunion est une base : la somme des longueurs est donc $n$. Permuter des chaînes entières dans la base ne fait que permuter les blocs diagonaux. On peut ainsi ranger leurs longueurs dans l’ordre $\alpha_1\ge\cdots\ge\alpha_k$.

La suite $\sigma=(\alpha_1,\ldots,\alpha_k)$ est une partition de $n$, et la matrice dans cette base est bien
$$\boxed{N_\sigma=\operatorname{diag}(J_{\alpha_1},\ldots,J_{\alpha_k})}$$
Pour l’endomorphisme nul, on prend la partition dont toutes les parts valent 1.

### Q33
> [!INDICATION]
> Suivre un vecteur canonique après $j$ décalages, en tenant compte de l’extrémité de la base.

#### Solution
Pour $1\le i\le\alpha$, l’action de la puissance est
$$J_\alpha^j e_i=
\begin{cases}
e_{i+j} & \text{si }i+j\le\alpha,\\
0 & \text{sinon}.
\end{cases}$$
Lorsque $j<\alpha$, l’image a donc pour base $(e_{j+1},\ldots,e_\alpha)$. Lorsque $j\ge\alpha$, elle est nulle. La formule unique est
$$\boxed{\operatorname{rg}(J_\alpha^j)=\max(\alpha-j,0)}$$
Elle donne le rang $\alpha$ pour $j=0$ et le premier rang nul pour $j=\alpha$. **L’indice de nilpotence vaut $\alpha$.**

### Q34
> [!INDICATION]
> Une puissance de la matrice entière peut-elle être nulle alors que la même puissance d’un de ses blocs ne l’est pas ?

#### Solution
La puissance d’une diagonale par blocs est la diagonale des puissances des blocs. Il faut donc atteindre ou dépasser tous les indices locaux. Le plus grand d’entre eux est la taille de la plus longue chaîne, puisque le bloc $J_\alpha$ est d’indice $\alpha$. Les tailles étant triées, $\boxed{\alpha_1=p}$.

### Q35
> [!INDICATION]
> Additionner les dimensions des images dans les différents espaces de coordonnées. Repérer les blocs qui ne peuvent plus contribuer.

#### Solution
Sur le sous-espace associé à la part $\alpha_i$, le rang de la puissance $j$ vaut $\max(\alpha_i-j,0)$. Les images de blocs différents sont en somme directe, donc leurs dimensions s’ajoutent. Les indices tels que $\alpha_i<j$ peuvent être supprimés de la somme, ce qui donne
$$\boxed{\operatorname{rg}(N_\sigma^j)=\sum_{i\in\Lambda_j}(\alpha_i-j)}$$
L’énoncé conserve dans $\Lambda_j$ les indices pour lesquels $\alpha_i=j$ : c’est cohérent, puisque leur contribution est nulle. Pour $j=0$, on retrouve la somme de toutes les parts, donc $n$.

### Q36
> [!INDICATION]
> Avant de soustraire deux sommes, étudier la perte de rang d’un seul bloc entre les exposants $j-1$ et $j$.

#### Solution
Écrivons $r_j=\operatorname{rg}(u^j)$. La suite des rangs du bloc $J_\alpha$ décroît d’une unité à chaque étape jusqu’à atteindre zéro, puis reste nulle. Plus précisément,
$$\max(\alpha-j+1,0)-\max(\alpha-j,0)=
\begin{cases}
1 & \text{si }\alpha\ge j,\\
0 & \text{si }\alpha<j.
\end{cases}$$
Les rangs de $u^j$ se calculent dans la base de Q32 ; on additionne donc ces pertes bloc par bloc. Cela donne
$$\boxed{d_j=r_{j-1}-r_j=\#\{i:\alpha_i\ge j\}}$$

> [!METHODE]
> À l’étape $j$, chaque chaîne qui possédait encore un vecteur dans l’image à l’étape $j-1$ perd exactement un vecteur. Voilà pourquoi une différence de **dimensions** compte des **chaînes**.

### Q37
> [!INDICATION]
> Choisir le seuil de taille qui permet de compter tous les blocs, même ceux réduits à une droite.

#### Solution
Toutes les tailles sont des entiers positifs. Le nombre total de blocs est donc $d_1$. Or $u^0$ est l’identité de rang $n$, et $u$ est de rang $r$. On obtient $\boxed{k=n-r}$. C’est aussi $\dim\ker u$ : chaque chaîne fournit un dernier vecteur dans le noyau.

### Q38
> [!INDICATION]
> Passer d’un dénombrement « au moins » à un dénombrement « exactement » en comparant deux seuils successifs.

#### Solution
Parmi les $d_j$ blocs de taille au moins $j$, il y en a $d_{j+1}$ dont la taille dépasse strictement $j$. La différence compte donc les blocs de taille exactement $j$. En remplaçant chaque $d$ par sa valeur en fonction des rangs, on obtient
$$\boxed{m_j=d_j-d_{j+1}=r_{j-1}-2r_j+r_{j+1}}$$
À l’extrémité $j=n$, il n’y a aucun bloc de taille au moins $n+1$ ; la même formule s’applique.

### Q39
> [!INDICATION]
> Identifier dans Q38 des quantités calculables sans faire référence aux vecteurs de la base de réduction.

#### Solution
Les rangs $r_j$ sont ceux des endomorphismes $u^j$ ; ils ne changent pas avec la base. La formule de Q38 donne donc la même multiplicité $m_j$ pour chaque taille $j$, que l’on parte de $N_\sigma$ ou de $N_{\sigma'}$. Les deux partitions ont les mêmes parts avec les mêmes multiplicités. Comme leur ordre est imposé, **$\sigma=\sigma'$**.

> [!PIEGE]
> L’unicité porte sur la partition, pas sur la base. Changer les antécédents dans une construction de chaînes peut changer la base sans changer les tailles.

### Q40
> [!INDICATION]
> Pour prouver un maximum, chercher d’une part ce qu’on ne peut pas dépasser, d’autre part une famille qui réalise la borne.

#### Solution
À chaque matrice nilpotente de taille $n$, Q32 et Q39 associent une partition unique. Deux matrices associées à la même partition sont semblables : elles sont toutes deux semblables au même $N_\sigma$. Un ensemble dont les éléments sont deux à deux non semblables contient donc au plus $|\Gamma_n|$ matrices.

Inversement, pour chaque partition, on peut construire $N_\sigma$. Des partitions distinctes donnent des matrices non semblables, par l’unicité de Q39. La famille de tous ces représentants atteint la borne. **Le maximum est $|\Gamma_n|$.**

## II.C — Applications

### Q41
> [!INDICATION]
> Lire l’image sur les colonnes en repérant les colonnes opposées ou proportionnelles.

> [!INDICATION]
> Pour connaître l’image de la puissance suivante, appliquer $u$ à une base de l’image déjà trouvée, au lieu de multiplier deux matrices d’ordre 5.

#### Solution
Dans la base canonique, appelons $w=-e_1+e_3+e_4+e_5$ la deuxième colonne et $z=2e_1-e_5$ la troisième. La lecture des cinq colonnes donne
$$\begin{aligned}
u(e_1)&=0,\\
u(e_2)&=w,\\
u(e_3)&=z,\\
u(e_4)&=-z,\\
u(e_5)&=-e_1.
\end{aligned}$$
Ainsi l’image est engendrée par $w,z,e_1$. Ces trois vecteurs sont libres : dans une relation, la coordonnée sur $e_3$ annule d’abord le coefficient de $w$, puis la coordonnée sur $e_5$ annule celui de $z$. Le rang est donc 3.

Appliquons $u$ à ces trois générateurs. Dans $u(w)$, les contributions de $e_3$ et $e_4$ se compensent, et il reste $-e_1$. On a aussi $u(z)=e_1$ et $u(e_1)=0$. Donc $\operatorname{Im}u^2=\mathbb C e_1$ et $u^3=0$, ce qui vérifie la nilpotence.

| Exposant $j$ | 0 | 1 | 2 | 3 |
|---:|---:|---:|---:|---:|
| Rang $r_j$ | 5 | 3 | 1 | 0 |
| Perte $d_j$ | — | 2 | 2 | 1 |

Il y a deux blocs de taille au moins 1, encore deux de taille au moins 2, mais un seul de taille au moins 3. Aucun n’est plus long. On en déduit $\boxed{\sigma=(3,2)}$, puis
$$N_\sigma=\operatorname{diag}(J_3,J_2)=\begin{pmatrix}
0&0&0&0&0\\
1&0&0&0&0\\
0&1&0&0&0\\
0&0&0&0&0\\
0&0&0&1&0
\end{pmatrix}.$$

### Q42
> [!INDICATION]
> Utiliser Q31 pour ramener les deux similitudes à des changements de base sur un seul bloc.

> [!INDICATION]
> Essayer d’une part un redimensionnement des vecteurs de la chaîne, d’autre part un renversement de leur ordre.

#### Solution
Soit $J_\alpha$ un des blocs. Posons $D_\alpha=\operatorname{diag}(1,2,\ldots,2^{\alpha-1})$, où le terme en position $i$ est $2^{i-1}$. Dans $D_\alpha J_\alpha D_\alpha^{-1}$, le coefficient en position $(i+1,i)$ est multiplié par le quotient du terme diagonal en position $i+1$ par celui en position $i$. Ce quotient vaut 2. Comme les autres coefficients restent nuls,
$$D_\alpha J_\alpha D_\alpha^{-1}=2J_\alpha.$$

Pour la transposée, prenons $H_\alpha$ qui envoie $e_i$ sur $e_{\alpha+1-i}$. Renverser ainsi la chaîne change le décalage vers l’indice suivant en décalage vers l’indice précédent. D’où
$$H_\alpha J_\alpha H_\alpha^{-1}=J_\alpha^\top.$$

Si $N$ est la forme par blocs de $M$, on assemble les $D_\alpha$ en une matrice diagonale par blocs, et de même les $H_\alpha$. On en déduit $2N\sim N$ et $N^\top\sim N$, où $\sim$ désigne la similitude. Enfin, de $M=PNP^{-1}$ on tire $2M=P(2N)P^{-1}$ ainsi que
$$M^\top=(P^{-1})^\top N^\top P^\top.$$
Par transitivité, **les trois matrices $M$, $2M$ et $M^\top$ sont semblables**.

### Q43
> [!INDICATION]
> Quel serait le devenir d’une valeur propre non nulle si l’on itérait l’égalité des spectres ?

#### Solution
Notons $S$ le spectre de $M$. Le spectre de $2M$ est $2S$, et la similitude impose $S=2S$. Si $\lambda\ne 0$ appartenait à $S$, les nombres $2^k\lambda$ y appartiendraient pour tout $k\ge 0$. Leurs modules sont strictement croissants, donc ils sont tous distincts. Cela contredit la finitude du spectre.

Comme on travaille sur $\mathbb C$ en dimension non nulle, le spectre n’est pas vide. Sa seule valeur est donc $0$. Q15 s’applique : **$M$ est nilpotente**.

## II.D — Un algorithme de calcul du nombre de partitions de $n$

Pour dénombrer les partitions d’un entier, on ajoute un paramètre : une borne sur la plus grande part. Elle permet de séparer les partitions en deux familles dont les cardinaux ont déjà été calculés.

### Q44
> [!INDICATION]
> Quelles parts positives sont autorisées par la borne imposée ?

#### Solution
Si le premier terme est au plus 1, tous les termes le sont. Chacun vaut donc 1, et il faut exactement $n$ termes pour obtenir la somme $n$. Il y a une unique possibilité, d’où $\boxed{y_{n,1}=1}$ pour $n\ge 1$.

### Q45
> [!INDICATION]
> Comparer les partitions admises par la borne $n$ à celles qui étaient déjà admises par la borne $n-1$.

#### Solution
Pour $n\ge 2$, passer de la borne $n-1$ à la borne $n$ ajoute uniquement les partitions dont le premier terme vaut $n$. Or il ne reste aucune somme à répartir après ce terme : la seule partition ajoutée est $(n)$. Avec la convention $y_{0,0}=1$, on trouve
$$\boxed{y_{n,n}=y_{n,n-1}+y_{0,0}}$$
C’est exactement le cas $j=n$ de la relation de l’énoncé, car le reste $n-j$ est nul.

### Q46
> [!INDICATION]
> Dans les partitions comptées à la borne $j$, distinguer celles qui atteignent la borne et celles qui ne l’atteignent pas.

> [!INDICATION]
> Pour la famille qui atteint la borne, retirer un seul terme puis décrire comment inverser cette opération.

#### Solution
Supposons $2\le j<n$. Les partitions de $Y_{n,j}$ qui ne contiennent pas $j$ sont précisément celles de $Y_{n,j-1}$. Toutes les autres commencent par $j$, car les parts sont rangées dans l’ordre décroissant au sens large.

En enlevant le premier $j$, on obtient une partition de $n-j$ dont toutes les parts sont au plus $j$. Réciproquement, en plaçant $j$ devant une telle partition, on retrouve une partition de $n$ qui atteint la borne. Les deux opérations sont inverses, même si la partition commence par plusieurs occurrences de $j$. D’où
$$y_{n,j}=y_{n,j-1}+y_{n-j,j}.$$
Si $j>n-j$, la borne $j$ sur les parts restantes peut être abaissée à $n-j$ sans rien exclure. Dans tous les cas, on peut donc utiliser $\min(j,n-j)$ pour le deuxième indice. Avec Q45 :
$$\boxed{y_{n,j}=y_{n,j-1}+y_{n-j,\min(j,n-j)}\qquad(2\le j\le n)}$$

> [!PIEGE]
> Retirer **toutes** les occurrences de $j$ ferait varier la somme restante. La bijection en retire exactement une ; les occurrences suivantes restent autorisées.

### Q47
> [!INDICATION]
> Remplir les lignes par sommes croissantes et, dans une ligne, travailler de gauche à droite.

#### Solution
La première colonne est remplie de 1 par Q44. À titre d’exemple, pour la case $(5,3)$, on conserve les partitions déjà comptées dans la case $(5,2)$, au nombre de 3. On y ajoute les partitions commençant par 3 : leur reste est une partition de 2, et il y en a $y_{2,2}=2$. La case vaut donc 5.

| $n$ / $j$ | 1 | 2 | 3 | 4 | 5 |
|---:|---:|---:|---:|---:|---:|
| 1 | 1 | — | — | — | — |
| 2 | 1 | 2 | — | — | — |
| 3 | 1 | 2 | 3 | — | — |
| 4 | 1 | 3 | 4 | 5 | — |
| 5 | 1 | 3 | 5 | 6 | 7 |

Les tirets désignent des cases non demandées, pas des cardinaux nuls. **La diagonale donne les nombres de partitions sans restriction.**

### Q48
> [!INDICATION]
> Donner une signification aux deux indices du tableau Python avant de choisir les bornes des boucles.

> [!INDICATION]
> Prévoir une ligne pour la somme nulle afin que la même instruction traite aussi la dernière case de chaque ligne.

#### Solution
Construisons une liste de lignes : `y[m][j]` représente le nombre de partitions de $m$ dont les parts sont au plus $j$. Seules les bornes de 1 à $m$ sont nécessaires pour $m\ge 1$. La ligne 0 contient la valeur conventionnelle de Q45.

```python
def nombre_partitions(n):
    y = [[0] * (m + 1) for m in range(n + 1)]
    y[0][0] = 1
    for m in range(1, n + 1):
        y[m][1] = 1
        for j in range(2, m + 1):
            s = m - j
            y[m][j] = y[m][j - 1] + y[s][min(j, s)]
    return y[n][n]
```

**Justification de l’ordre de calcul.** La première colonne de chaque ligne est correcte par Q44. Dans la boucle intérieure, la case `y[m][j - 1]` vient d’être remplie sur la même ligne. Comme $s=m-j<m$, la ligne `y[s]` est déjà complète, et `min(j, s)` est un indice valide de cette ligne. La récurrence de Q46 donne donc la bonne valeur, y compris si $s=0$. Pour $n=1$, la boucle intérieure est vide et la valeur renvoyée est bien 1.

Le tableau demande $O(n^2)$ emplacements entiers et le nombre d’additions est $O(n^2)$. Par exemple, `nombre_partitions(5)` renvoie `7`.

> [!METHODE]
> Une récurrence à deux indices se programme sans appels récursifs si l’on repère d’abord les dépendances des cases. Ici la borne $\min(j,s)$ sert aussi à ne stocker qu’un tableau triangulaire.

### Q49
> [!INDICATION]
> Quelle restriction sur une partition de $n$ subsiste lorsque la borne choisie est $n$ lui-même ?

#### Solution
Aucune part d’une partition de $n$ ne peut dépasser la somme $n$. Donc $Y_{n,n}=\Gamma_n$, et la fonction renvoie le nombre de toutes les partitions de $n$. Par Q40, **c’est le nombre de classes de similitude nilpotentes en taille $n$, donc le cardinal maximal demandé**. Par exemple, en taille 5, il y a sept classes ; la partition $(3,2)$ de Q41 désigne l’une d’elles.

## Bilan

Trois méthodes relient les deux parties de l’épreuve :

- **Construire une chaîne.** Choisir un vecteur dont le dernier itéré non nul est connu ; dans une relation de dépendance, isoler le premier coefficient non nul en appliquant une puissance bien choisie. Pour obtenir une base entière, prolonger les chaînes de l’image et compléter leurs extrémités dans le noyau.
- **Lire les tailles sans changer de base.** Le premier rang nul donne l’indice ; la perte entre deux rangs consécutifs compte les blocs atteignant une taille donnée. Une seconde différence donne le nombre de blocs de taille exacte. C’est cette lecture, et non le choix des vecteurs, qui prouve l’unicité.
- **Dénombrer les classes.** À chaque partition correspond un représentant par blocs. Distinguer les partitions qui atteignent une borne de celles qui ne l’atteignent pas fournit une bijection, puis une récurrence directement programmable.

Pour les équations matricielles, Q23 à Q25 illustrent deux réflexes complémentaires : exploiter les sous-espaces stables pour **construire toutes les solutions**, ou comparer un indice à la dimension pour **prouver qu’il n’y en a aucune**.

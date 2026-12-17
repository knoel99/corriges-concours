# Centrale-Supélec MP — Maths 1 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Comment reconnaître qu'un seul vecteur et ses images successives décrivent tout un espace ? L'épreuve part de cette question de base pour construire une décomposition valable pour tout endomorphisme. Elle comporte **37 questions en 4 heures**, calculatrice autorisée ; les calculs décisifs portent sur des polynômes et des dimensions.

- **Partie I, Q1–Q11.** Lire une matrice compagnon, reconnaître sa base cyclique et démontrer Cayley-Hamilton. Il faut donc se passer de ce théorème dans les premières questions.
- **Partie II, Q12–Q19.** Construire une chaîne pour un nilpotent, puis assembler des chaînes sur les sous-espaces caractéristiques complexes. La difficulté est de trouver *un même vecteur* qui convienne pour tous les itérés.
- **Partie III, Q20–Q33.** Calculer le commutant dans le cas cyclique, puis construire un supplémentaire stable pour obtenir les blocs de Frobenius. Les questions Q25 et Q28–Q31 demandent de suivre précisément sur quel espace agit chaque endomorphisme.
- **Partie IV, Q34–Q37.** Passer de la similitude à la similitude orthogonale. La réduction des isométries réelles et les bases adaptées à des sous-espaces emboîtés sont les deux outils à revoir.

**Organisation possible.** Consacrer environ 50 minutes à I, 45 minutes à II, 1 h 25 à III et 45 minutes à IV laisse 15 minutes de relecture. Q1–Q2, Q8–Q9 et Q20–Q23 sont de bons points d'entrée. Si la construction de III.B résiste, on peut en admettre le résultat pour chercher Q32, ou reprendre à Q34 sans perdre le fil.

## Partie I — Matrices compagnons et endomorphismes cycliques

Dans une matrice d'endomorphisme, la colonne $j$ contient les coordonnées de l'image du vecteur de base numéro $j$. Cette convention explique à la fois la position des $1$ d'un compagnon et l'intérêt de sa **transposée** pour le calcul des espaces propres.

### I.A

Soit $M\in\mathcal M_n(\mathbb K)$.

### Q1
> [!INDICATION]
> Comparer les matrices dont les déterminants définissent les deux polynômes caractéristiques.

#### Solution

La matrice $XI_n-M^\top$ est la transposée de $XI_n-M$. Leurs déterminants sont égaux, donc $\chi_{M^\top}=\chi_M$. Le spectre est l'ensemble des racines du polynôme caractéristique **dans le corps de base**, d'où
$$\boxed{\operatorname{sp}(M^\top)=\operatorname{sp}(M)}$$

### Q2
> [!INDICATION]
> Partir d'une diagonalisation et transposer le produit, en surveillant l'ordre des facteurs.

#### Solution

Supposons qu'il existe une matrice inversible $P$ et une diagonale $D$ telles que $M=PDP^{-1}$. En transposant et en utilisant $D^\top=D$, on trouve
$$M^\top=(P^{-1})^\top D P^\top.$$
Les deux facteurs qui encadrent $D$ sont inverses l'un de l'autre : $M^\top$ est diagonalisable sur le même corps. Si c'est $M^\top$ qui est diagonalisable, le même raisonnement appliqué à cette matrice donne la diagonalisabilité de $M$.

> [!PIEGE]
> Avoir le même polynôme caractéristique ne suffit pas, en général, pour avoir la même diagonalisabilité. Ici, l'argument est la transposition de la relation de similitude.

### I.B — Matrices compagnons

### Q3
> [!INDICATION]
> Observer les deux termes non nuls de chacune des $n-1$ premières colonnes de $XI_n-C_Q$.

> [!INDICATION]
> Chercher une combinaison de lignes, de premier coefficient $1$, qui annule ces $n-1$ colonnes dans la nouvelle première ligne.

#### Solution

La colonne $j$, pour $j<n$, a $X$ sur la ligne $j$ et $-1$ sur la suivante. Pour que ces deux contributions se compensent, il faut donner à la ligne suivante un poids $X$ fois plus grand. On fait donc l'opération qui conserve le déterminant :
$$L_1\leftarrow L_1+XL_2+\cdots+X^{n-1}L_n.$$
Dans la dernière colonne, les coefficients initiaux sont $a_0,a_1,\ldots,a_{n-2},X+a_{n-1}$. Leur combinaison avec les poids choisis vaut $Q(X)$. La première ligne est désormais nulle sauf à cette dernière place.

En développant sur cette ligne, on trouve le mineur constitué des lignes $2$ à $n$ et des colonnes $1$ à $n-1$. Il est triangulaire supérieur avec $-1$ sur la diagonale. Son déterminant $(-1)^{n-1}$, multiplié par le signe de développement $(-1)^{1+n}$, vaut $1$. Par conséquent
$$\boxed{\chi_{C_Q}(X)=Q(X)}$$

### Q4
> [!INDICATION]
> Dans les équations aux coordonnées d'un vecteur propre de la transposée, commencer par les $n-1$ premières lignes. À quoi sert la dernière ?

#### Solution

Écrivons $z=(z_1,\ldots,z_n)^\top$. Sur la ligne $i<n$, l'équation propre se lit $z_{i+1}=\lambda z_i$. Ainsi toutes les coordonnées sont imposées par la première :
$$z=z_1 u_\lambda,\qquad u_\lambda=(1,\lambda,\ldots,\lambda^{n-1})^\top.$$
La dernière ligne demande que $-\sum_{j=0}^{n-1}a_j\lambda^j z_1=\lambda^n z_1$. C'est exactement la condition $Q(\lambda)z_1=0$. Or Q1 et Q3 assurent $Q(\lambda)=0$. Le scalaire $z_1$ est donc libre et $u_\lambda$ est non nul, même si $\lambda=0$.

**L'espace propre est la droite de base $(u_\lambda)$.**

> [!PIEGE]
> La formule des coordonnées concerne $C_Q^\top$. Q1 ne permet pas d'affirmer que $C_Q$ et $C_Q^\top$ ont les mêmes vecteurs propres.

### I.C — Endomorphismes cycliques

### Q5
> [!INDICATION]
> Dans une base d'itérés, quelles colonnes sont connues sans aucun calcul ? Pour le sens réciproque, partir du premier vecteur de la base donnée.

#### Solution

Si $x_0$ est cyclique, posons $e_j=f^{j-1}(x_0)$ pour $1\le j\le n$. Jusqu'à l'avant-dernier vecteur, l'action de $f$ consiste à passer au suivant : les $n-1$ premières colonnes sont celles du compagnon. Il reste à écrire une image dans la base :
$$f^n(x_0)=-a_0 e_1-a_1e_2-\cdots-a_{n-1}e_n.$$
Les signes sont choisis pour que le polynôme associé soit $Q=X^n+\sum_{i=0}^{n-1}a_iX^i$. La dernière colonne complète exactement $C_Q$.

Inversement, dans une base où la matrice vaut $C_Q$, les premières colonnes donnent successivement $f(e_1)=e_2$, puis $f^2(e_1)=e_3$, et ainsi de suite jusqu'à $f^{n-1}(e_1)=e_n$. **La base donnée est bien la base cyclique de $e_1$.**

### Q6
> [!INDICATION]
> Pour appliquer Q4 à un compagnon, quel passage est autorisé par Q2 ? Compter ensuite les dimensions disponibles pour une base propre.

#### Solution

Dans une base cyclique, $f$ a pour matrice $C_Q$ et Q3 identifie $Q$ à $\chi_f$. Il suffit de tester si $C_Q^\top$ est diagonalisable, par Q2. Or chacun de ses espaces propres est de dimension $1$ par Q4.

Les espaces propres pour des valeurs propres distinctes sont en somme directe. La dimension de leur somme est donc exactement le nombre de valeurs propres distinctes dans $\mathbb K$. Pour que la somme soit tout $\mathbb K^n$, il faut et il suffit que ce nombre soit $n$. Puisque $\chi_f$ est de degré $n$, la condition cherchée est :
$$\boxed{\chi_f\text{ scindé sur }\mathbb K\text{ à racines toutes simples}}$$

> [!PIEGE]
> La nécessité des racines simples utilise la cyclicité. L'identité en dimension $n\ge2$ est diagonalisable mais son polynôme caractéristique a une racine multiple.

### Q7
> [!INDICATION]
> Pour tester une relation entre endomorphismes, l'appliquer à un vecteur bien choisi.

> [!INDICATION]
> Pour construire un annulateur, reprendre la relation donnée par la dernière colonne du compagnon. Pourquoi se propage-t-elle à toute la base ?

#### Solution

Si $\sum_{j=0}^{n-1}c_j f^j=0$, l'évaluation en un vecteur cyclique $x_0$ donne une relation de coefficients $c_j$ entre les $n$ vecteurs d'une base. Tous ces coefficients sont nuls. Cela prouve la liberté des endomorphismes et interdit un annulateur non nul de degré inférieur à $n$.

Il reste à obtenir un annulateur de degré $n$. Avec le polynôme $Q$ de Q5, la dernière colonne dit précisément que $Q(f)(x_0)=0$. Pour chaque $j$, la commutation donne
$$Q(f)(f^j(x_0))=f^j(Q(f)(x_0))=0.$$
Ainsi $Q(f)$ est nul sur une base, donc est l'endomorphisme nul. Comme $\pi_f$ divise $Q$ et ne peut avoir un degré plus petit, ces deux polynômes unitaires sont égaux. En particulier **$\deg\pi_f=n$** ; on obtient même $\pi_f=\chi_f$.

### I.D — Application à une démonstration du théorème de Cayley-Hamilton

### Q8
> [!INDICATION]
> Allonger la famille d'itérés d'un vecteur non nul jusqu'au premier échec de liberté. Quel coefficient doit alors intervenir dans la relation ?

#### Solution

Le départ $(x)$ est libre. En revanche, il est impossible que les $n+1$ vecteurs $x,\ldots,f^n(x)$ soient libres en dimension $n$. Il existe donc un premier $p$, entre $1$ et $n$, pour lequel l'adjonction de $f^p(x)$ rend la famille liée.

Dans une dépendance non triviale, le coefficient de ce dernier vecteur ne peut être nul : ce serait une dépendance entre les précédents. On divise par ce coefficient et on obtient la relation demandée, avec des $\alpha_j$ uniques puisque les précédents sont libres :
$$f^p(x)+\sum_{j=0}^{p-1}\alpha_j f^j(x)=0.$$

### Q9
> [!INDICATION]
> Pour montrer qu'un espace engendré est stable, que suffit-il de vérifier sur ses générateurs ?

#### Solution

Posons $V_x=\operatorname{Vect}(x,f(x),\ldots,f^{p-1}(x))$. L'image de $f^j(x)$ pour $j<p-1$ est déjà le générateur suivant. Pour $j=p-1$, la relation de Q8 exprime $f^p(x)$ comme combinaison des générateurs. Ainsi tous ont leur image dans $V_x$ ; par linéarité, **$f(V_x)\subset V_x$**.

### Q10
> [!INDICATION]
> Identifier la restriction à $V_x$ puis compléter sa base. Quel bloc de la grande matrice s'annule par stabilité ?

#### Solution

Notons $P_x=X^p+\sum_{j=0}^{p-1}\alpha_jX^j$. Les itérés de $x$ forment une base de $V_x$ et la relation de Q8 donne la dernière colonne de $f|_{V_x}$. Sa matrice est $C_{P_x}$, donc son polynôme caractéristique est $P_x$.

Si $p=n$, c'est déjà tout le polynôme caractéristique de $f$. Sinon, dans une base de $E$ prolongeant celle de $V_x$, on a
$$\operatorname{Mat}(f)=\begin{pmatrix}C_{P_x}&A\\0&B\end{pmatrix}.$$
Le bloc inférieur gauche est nul car les images des premiers vecteurs restent dans $V_x$. Le déterminant de la matrice caractéristique est donc le produit des déterminants diagonaux, soit $\chi_f=P_x\chi_B$. **Dans les deux cas, $P_x$ divise $\chi_f$.**

> [!METHODE]
> Un sous-espace stable fournit un facteur du polynôme caractéristique. Inutile d'affirmer que le supplémentaire choisi est stable : le bloc $A$ peut être non nul.

### Q11
> [!INDICATION]
> Tester l'endomorphisme à annuler sur un vecteur arbitraire, en utilisant la factorisation qui convient à ce vecteur.

#### Solution

Fixons $x\ne0$. Q10 permet d'écrire $\chi_f=H_xP_x$. L'évaluation en $f$ transforme les produits en compositions. Avec Q8, il vient
$$\chi_f(f)(x)=H_x(f)\bigl(P_x(f)(x)\bigr)=0.$$
Le facteur $P_x$ peut changer quand $x$ change, mais le membre de gauche est toujours l'action du **même** endomorphisme $\chi_f(f)$. Il s'annule sur tous les vecteurs non nuls et, par linéarité, sur $0$. C'est le théorème de **Cayley-Hamilton** :
$$\boxed{\chi_f(f)=0_{\mathcal L(E)}}$$

## Partie II — Étude des endomorphismes cycliques

Pour un nilpotent, la longueur d'une chaîne libre se lit sur sa dernière image non nulle. Sur $\mathbb C$, on va appliquer cette idée séparément à chaque valeur propre, puis chercher comment réunir les chaînes obtenues.

### II.A — Endomorphismes cycliques nilpotents

### Q12
> [!INDICATION]
> Exploiter la différence entre $f^r=0$ et $f^{r-1}\ne0$ pour choisir le vecteur initial.

> [!INDICATION]
> Dans une relation entre ses itérés, isoler le terme de plus petit indice par l'application d'une puissance de $f$.

#### Solution

Comme $f^{r-1}$ n'est pas l'endomorphisme nul, on peut choisir $v$ tel que $f^{r-1}(v)\ne0$. Supposons qu'une relation non triviale lie les vecteurs $v,f(v),\ldots,f^{r-1}(v)$. Soit $s$ le plus petit exposant de coefficient non nul $c_s$. En appliquant $f^{r-1-s}$, tous les termes d'indices supérieurs disparaissent, leurs exposants devenant au moins $r$. Il reste $c_s f^{r-1}(v)=0$, contradiction.

Cette chaîne libre a longueur $r$, donc $r\le n$. Si $f$ est cyclique, le dernier vecteur $f^{n-1}(x_0)$ d'une base cyclique est non nul : on doit avoir $n\le r$. Réciproquement, pour $r=n$, notre chaîne libre est une base et $v$ est cyclique. L'image du dernier vecteur est nulle : **la matrice compagnon est $C_{X^n}$**, le décalage avec dernière colonne nulle.

> [!METHODE]
> Pour prouver la liberté d'une chaîne nilpotente, appliquer la puissance qui envoie son premier terme de coefficient non nul sur la dernière image non nulle. Cette preuve donne en même temps la borne « indice de nilpotence $\le$ dimension ».

### II.B

On suppose maintenant $\mathbb K=\mathbb C$ et $(\mathrm{Id}_E,f,\ldots,f^{n-1})$ libre. On garde les notations $m_k$ pour la multiplicité de $\lambda_k$ et $F_k=\ker(f-\lambda_k\mathrm{Id}_E)^{m_k}$ pour le noyau de la puissance indiquée.

### Q13
> [!INDICATION]
> Pour la stabilité, utiliser une commutation. Pour la somme directe, considérer les facteurs du polynôme caractéristique auxquels appartiennent les noyaux.

#### Solution

Posons $P_k=(X-\lambda_k)^{m_k}$. Si $P_k(f)(x)=0$, alors
$$P_k(f)(f(x))=f(P_k(f)(x))=0.$$
Cela prouve la stabilité de $F_k$. Les $\lambda_k$ étant distincts, les polynômes $P_k$ sont deux à deux premiers entre eux. Le lemme de décomposition des noyaux s'applique : le noyau du produit évalué en $f$ est la somme directe des noyaux des facteurs évalués en $f$. Le produit est ici $\chi_f$ ; son évaluation est nulle par Cayley-Hamilton. Le noyau du produit est donc $E$ tout entier :
$$\boxed{E=F_1\oplus\cdots\oplus F_p}$$

### Q14
> [!INDICATION]
> Calculer sur un vecteur de $F_k$ la puissance de la restriction qui correspond à l'exposant dans la définition de $F_k$.

#### Solution

Puisque $f$ et l'identité stabilisent $F_k$, leur combinaison $f-\lambda_k\mathrm{Id}_E$ y induit bien un endomorphisme $\varphi_k$. Pour $x\in F_k$,
$$\varphi_k^{m_k}(x)=(f-\lambda_k\mathrm{Id}_E)^{m_k}(x)=0.$$
**La restriction est nilpotente** et son indice est au plus $m_k$. Rien ne dit encore à ce stade que cet exposant soit le plus petit possible.

### Q15
> [!INDICATION]
> Utiliser dans $F_k$ la chaîne construite en Q12, en remplaçant $f$ par l'endomorphisme adéquat.

#### Solution

Le sous-espace $F_k$ n'est pas nul puisqu'il contient les vecteurs propres pour $\lambda_k$. La minimalité de $\nu_k$ permet de choisir $v\in F_k$ tel que $\varphi_k^{\nu_k-1}(v)\ne0$. Comme en Q12, si une relation entre les $\nu_k$ premiers itérés était non triviale, une puissance de $\varphi_k$ en isolerait un multiple non nul de cette dernière image. Les itérés sont donc libres et
$$\boxed{\nu_k\le\dim F_k}$$

### Q16
> [!INDICATION]
> Fabriquer un polynôme global à partir des indices locaux $\nu_k$. Tester son action sur chacune des composantes stables.

> [!INDICATION]
> Traduire la liberté des puissances de $f$ en une contrainte sur le degré d'un polynôme annulateur non nul.

#### Solution

Considérons le polynôme unitaire
$$A(X)=\prod_{k=1}^p(X-\lambda_k)^{\nu_k}.$$
Si $x\in F_j$, le facteur associé à $j$ dans $A(f)$ annule $x$. Comme les facteurs commutent, on peut faire agir celui-ci en premier. On en déduit que $A(f)$ est nul sur chaque $F_j$, donc nul sur $E$ par Q13.

Si le degré de $A$ était inférieur à $n$, ses coefficients donneraient une dépendance non triviale entre $\mathrm{Id}_E,f,\ldots,f^{n-1}$. Ainsi $\sum_k\nu_k\ge n$. Mais Q14 donne $\nu_k\le m_k$ et la somme des multiplicités $m_k$ vaut $n$. Une seule inégalité stricte $\nu_k<m_k$ rendrait la somme strictement inférieure à $n$. Par conséquent **$\nu_k=m_k$ pour chaque $k$**.

### Q17
> [!INDICATION]
> Additionner les minorations des dimensions trouvées précédemment. Sur chaque composante, construire ensuite une base pour la partie nilpotente.

#### Solution

Les questions Q15 et Q16 fournissent $\dim F_k\ge m_k$. Si l'une des dimensions dépassait $m_k$, leur somme dépasserait $\sum_k m_k=n$, ce qui contredirait Q13. Donc **$\dim F_k=m_k$**.

Dans $F_k$, prenons un vecteur $v_k$ dont l'image par $\varphi_k^{m_k-1}$ est non nulle. Les vecteurs
$$v_k,\ \varphi_k(v_k),\ \ldots,\ \varphi_k^{m_k-1}(v_k)$$
sont libres par Q12 et leur nombre est la dimension de $F_k$. Dans cette base, $\varphi_k$ a pour matrice $C_{X^{m_k}}$. Or $f|_{F_k}$ s'obtient en ajoutant $\lambda_k\mathrm{Id}_{F_k}$. Son bloc est donc
$$J_k=\lambda_k I_{m_k}+C_{X^{m_k}}.$$
Les $1$ sont **sous** la diagonale, car on a rangé les itérés dans l'ordre croissant. Pour $m_k=1$, le bloc est simplement $(\lambda_k)$. En juxtaposant les bases dans l'ordre des $F_k$, on obtient la base $\mathcal B$ demandée ; la stabilité de chaque composante donne les zéros hors des blocs.

### Q18
> [!INDICATION]
> Identifier, dans chaque composante $F_k$, le terme de la somme qui définit $x_0$. Les images par $Q(f)$ des différents termes peuvent-elles se compenser ?

> [!INDICATION]
> Pour calculer un reste qui agira sur $F_k$, choisir les puissances de $X-\lambda_k$ plutôt que celles de $X$.

#### Solution

Le premier vecteur du bloc $k$ est celui que nous avons appelé $v_k$. La formule de l'énoncé est donc $x_0=\sum_k v_k$. En évaluant $Q(f)$, chaque $Q(f)(v_k)$ reste dans $F_k$. Par unicité des composantes dans une somme directe, $Q(f)(x_0)=0$ équivaut à $Q(f)(v_k)=0$ pour tout $k$.

Fixons $k$. Divisons $Q$ par $(X-\lambda_k)^{m_k}$ et notons $R$ son reste. La partie multiple du diviseur agit par zéro sur $F_k$. De plus, les puissances de $X-\lambda_k$ d'ordres $0$ à $m_k-1$ forment une base des polynômes de degré inférieur à $m_k$. Écrivons $R=\sum_{j=0}^{m_k-1}b_j(X-\lambda_k)^j$. Alors
$$Q(f)(v_k)=\sum_{j=0}^{m_k-1}b_j\varphi_k^j(v_k).$$
C'est une écriture dans la base de Q17 : la nullité du vecteur est exactement celle de tous les $b_j$. Il faut et il suffit donc que $(X-\lambda_k)^{m_k}$ divise $Q$.

Enfin, ces puissances sont premières entre elles deux à deux. Être divisible par chacune équivaut à être divisible par leur produit :
$$\boxed{\{Q\in\mathbb C[X]\mid Q(f)(x_0)=0\}=\chi_f\,\mathbb C[X]}$$

### Q19
> [!INDICATION]
> Traduire une dépendance entre les $n$ premiers itérés en une condition sur le degré d'un des polynômes de Q18.

#### Solution

Si $\sum_{j=0}^{n-1}a_jf^j(x_0)=0$, le polynôme $Q=\sum_{j=0}^{n-1}a_jX^j$ appartient à l'ensemble de Q18. Aucun multiple non nul de $\chi_f$ ne peut avoir un degré inférieur à $n$. Ainsi $Q=0$, donc tous les $a_j$ sont nuls. Les $n$ vecteurs sont libres dans $E$ de dimension $n$ : **$x_0$ est cyclique pour $f$.**

> [!METHODE]
> La liberté d'une famille d'applications ne garantit pas par définition la liberté de leurs valeurs en un même point. Ici, c'est le calcul de l'annulateur de $x_0$, et non la seule hypothèse de II.B, qui justifie la conclusion.

## Partie III — Endomorphismes commutants, décomposition de Frobenius

Un endomorphisme qui commute avec $f$ est déterminé sur toute une chaîne dès qu'on connaît son action au début de la chaîne. Pour passer au cas général, on construira des chaînes qui engendrent des sous-espaces **en somme directe et stables**.

### Q20
> [!INDICATION]
> Séparer les vérifications relatives à la structure vectorielle et celles qui portent sur le produit de l'algèbre.

#### Solution

L'application $g\mapsto fg-gf$ est linéaire et $\mathcal C(f)$ est son noyau. Le commutant est donc un sous-espace vectoriel. Il contient l'identité. Si $g,h\in\mathcal C(f)$, on peut déplacer $f$ successivement au-delà de $g$ puis de $h$ :
$$f(gh)=g(fh)=(gh)f.$$
Cela prouve la stabilité par composition, donc **$\mathcal C(f)$ est une sous-algèbre unitaire**. Il n'est pas nécessaire que $g$ et $h$ commutent l'un avec l'autre.

### III.A — Commutant d'un endomorphisme cyclique

### Q21
> [!INDICATION]
> Comment décrire un vecteur arbitraire de $E$ quand un vecteur cyclique $x_0$ est fixé ?

#### Solution

Les vecteurs $x_0,f(x_0),\ldots,f^{n-1}(x_0)$ forment une base. Le vecteur $g(x_0)$ y admet donc des coordonnées uniques $\lambda_0,\ldots,\lambda_{n-1}$ :
$$g(x_0)=\sum_{k=0}^{n-1}\lambda_k f^k(x_0).$$
Cette étape est purement vectorielle : la commutation de $g$ et $f$ n'est pas encore intervenue.

### Q22
> [!INDICATION]
> Interpréter les coordonnées précédentes comme les coefficients d'un polynôme. Comment transporter l'égalité obtenue en $x_0$ aux autres vecteurs de la base ?

#### Solution

Posons $R=\sum_{k=0}^{n-1}\lambda_k X^k$. Nous savons que $g(x_0)=R(f)(x_0)$. Puisque $g$ commute avec $f$, il commute par récurrence avec chacune de ses puissances. Il en est de même du polynôme $R(f)$. Pour $0\le j<n$, on obtient
$$\begin{aligned}
g(f^j(x_0))&=f^j(g(x_0))\\
&=f^j(R(f)(x_0))\\
&=R(f)(f^j(x_0)).
\end{aligned}$$
Les deux applications linéaires coïncident sur une base, d'où **$g=R(f)$**.

### Q23
> [!INDICATION]
> Dans quel sens de l'équivalence la conclusion découle-t-elle de la seule forme de $g$, sans utiliser la cyclicité ?

#### Solution

Partant d'un $g$ qui commute avec $f$, Q21 et Q22 produisent un $R$ de degré au plus $n-1$ tel que $g=R(f)$. Dans l'autre sens, si $g=R(f)$, chaque puissance intervenant dans $R(f)$ commute avec $f$, donc leur combinaison aussi. Nous avons bien
$$\boxed{\mathcal C(f)=\{R(f)\mid R\in\mathbb K_{n-1}[X]\}=\mathbb K[f]}$$
Dans cette représentation de degré borné, deux polynômes donnant le même $g$ auraient une différence qui annule $f$ ; par Q7, cette différence serait nulle. On dispose donc de $n$ coefficients libres et uniques pour décrire le commutant cyclique.

### III.B — Décomposition de Frobenius

### Q24
> [!INDICATION]
> Dans la réunion supposée vectorielle, enlever les membres inutiles du recouvrement avant de choisir des vecteurs.

> [!INDICATION]
> Si plusieurs membres restent nécessaires, considérer une droite passant par un point extérieur au premier et dont la direction n'appartient qu'au premier.

#### Solution

Notons $U$ la réunion. Parmi les sous-familles qui recouvrent encore $U$, choisissons-en une de cardinal minimal, notée $F_1,\ldots,F_s$. Supposons $s\ge2$. On peut alors prendre $a\in F_1$ en dehors de tous les autres membres, sinon $F_1$ serait inutile. On peut aussi prendre $b\in U\setminus F_1$, sinon $F_1$ suffirait à lui seul.

Pour tout scalaire $t$, le point $b+ta$ appartient à $U$ car $U$ est un espace. Aucun de ces points n'est dans $F_1$ : en retranchant $ta$, on y trouverait $b$. Fixons $i\ge2$. Si $F_i$ contenait deux points de paramètres distincts, il contiendrait leur différence, un multiple non nul de $a$. Ce serait contraire au choix de $a$.

Ainsi les $s-1$ autres sous-espaces couvrent au plus $s-1$ points de la droite. Mais $\mathbb R$ et $\mathbb C$ sont infinis, et $a\ne0$. D'où la contradiction. Il reste un seul membre dans le recouvrement minimal : **il est égal à $U$ et contient tous les sous-espaces initiaux.**

### Q25
> [!INDICATION]
> Distinguer un polynôme qui annule $f$ partout d'un polynôme qui n'annule que le vecteur $x$ par évaluation en $f$.

> [!INDICATION]
> Lorsque $x$ varie, combien de diviseurs unitaires de $\pi_f$ peuvent apparaître ? Appliquer Q24 aux noyaux correspondants.

#### Solution

Pour $x\ne0$, l'ensemble $I_x$ des $P$ tels que $P(f)(x)=0$ est stable par différence. Si $P\in I_x$, alors $(HP)(f)(x)=H(f)(P(f)(x))=0$ pour tout $H$ : c'est bien un idéal de $\mathbb K[X]$. Il contient $\pi_f$ et admet un générateur unitaire $\pi_{f,x}$. L'appartenance de $\pi_f$ à cet idéal signifie
$$\pi_{f,x}\mid \pi_f.$$
Il n'y a qu'un nombre fini de choix possibles pour $\pi_{f,x}$ : dans la factorisation en irréductibles de $\pi_f$, l'exposant de chaque facteur dans un diviseur est borné, et la normalisation unitaire fixe la constante multiplicative.

Chaque $x\ne0$ appartient à $\ker\pi_{f,x}(f)$. Les noyaux ainsi obtenus forment donc un recouvrement **fini** de $E$ (ils contiennent aussi $0$). D'après Q24, il existe $x_1$ pour lequel ce noyau vaut $E$. Cette fois, $\pi_{f,x_1}$ annule l'endomorphisme lui-même, donc $\pi_f\mid\pi_{f,x_1}$. La double divisibilité donne
$$\pi_{f,x_1}=\pi_f.$$

Une dépendance non triviale entre les $d$ premiers itérés de $x_1$ donnerait un élément non nul de $I_{x_1}$ de degré strictement inférieur à celui de son générateur. C'est impossible : **ces $d$ vecteurs sont libres**.

> [!METHODE]
> Le vecteur utile est celui dont l'annulateur local est exactement l'annulateur global. Il n'est pas nécessaire de décomposer $\pi_f$ en facteurs linéaires ; la preuve vaut aussi sur $\mathbb R$.

### Q26
> [!INDICATION]
> Pour décrire tous les vecteurs $P(f)(x_1)$, peut-on borner le degré utile de $P$ avant de l'évaluer ?

#### Solution

Par définition, les combinaisons linéaires de $e_1,\ldots,e_d$ sont exactement les $R(f)(x_1)$ pour $R$ de degré au plus $d-1$, polynôme nul compris. Pour un $P$ quelconque, écrivons $P=H\pi_f+R$ par division euclidienne. Comme $\pi_f(f)=0$, il reste seulement $P(f)(x_1)=R(f)(x_1)$. On obtient donc
$$E_1=\{P(f)(x_1)\mid P\in\mathbb K[X]\}.$$
Cette dernière description rend la stabilité immédiate : appliquer $f$ revient à remplacer $P$ par $XP$, qui est encore un polynôme.

### Q27
> [!INDICATION]
> Dans la définition de la cyclicité de $\psi_1$, quelle est la dimension à prendre en compte ?

#### Solution

Ici l'espace de départ est $E_1$, de dimension $d$. Pour chaque $j$, les itérés $\psi_1^j(x_1)$ sont les mêmes que $f^j(x_1)$ puisque $x_1\in E_1$ et que cet espace est stable. Pour $j$ de $0$ à $d-1$, ils donnent la base $(e_1,\ldots,e_d)$. **Le vecteur $x_1$ est cyclique pour $\psi_1$**, sans que l'on suppose $d=n$.

### Q28
> [!INDICATION]
> Dans la définition de $F$, que devient l'indice de l'observation $\Phi(f^i(x))$ lorsqu'on remplace $x$ par $f(x)$ ?

> [!INDICATION]
> Pour un vecteur non nul de $E_1$, repérer son dernier coefficient non nul. Combien d'itérations lui faut-il pour arriver juste en position $d$ ?

#### Solution

Chaque condition $\Phi(f^i(x))=0$ est linéaire en $x$. L'intersection de leurs noyaux définit donc un sous-espace $F$. Si $x\in F$, toutes les observations d'indices $i+1$ sont nulles ; ce sont précisément les observations d'indices $i\ge0$ pour $f(x)$. Donc $F$ est stable.

Soit à présent $z\in E_1$ non nul. Écrivons $z=\sum_{j=1}^s c_j e_j$ en nous arrêtant au dernier coefficient non nul. En appliquant $f^{d-s}$, même le terme d'indice le plus élevé ne dépasse pas $e_d$. Nous pouvons donc utiliser le décalage sans jamais avoir à calculer $f(e_d)$ :
$$f^{d-s}(z)=\sum_{j=1}^s c_j e_{j+d-s}.$$
Seul le terme $j=s$ contribue à la coordonnée suivant $e_d$, et donne $c_s$. Une des observations de $z$ est non nulle, donc $z\notin F$. Cela prouve **$E_1\cap F=\{0\}$**. Il restera à vérifier que la somme remplit $E$.

### Q29
> [!INDICATION]
> L'observation non nulle produite en Q28 a-t-elle nécessairement un indice parmi ceux que retient $\Psi$ ?

#### Solution

Pour $z\ne0$ dans $E_1$, l'indice construit était $d-s$ avec $1\le s\le d$. Il est donc dans l'intervalle de $0$ à $d-1$. La coordonnée $\Phi(f^{d-s}(z))$ figure bien dans le $d$-uplet $\Psi(z)$, qui n'est pas nul. Ainsi la restriction $\Psi|_{E_1}$ est injective. Le domaine et le but sont tous deux de dimension $d$ ; **la restriction est bijective**.

On peut aussi lire ce point sur une matrice : en prenant la base de départ dans l'ordre $e_d,e_{d-1},\ldots,e_1$, la première observation non nulle de $e_{d+1-j}$ a l'indice $j-1$ et vaut $1$. La matrice est triangulaire inférieure à diagonale de $1$.

### Q30
> [!INDICATION]
> Comparer les conditions qui définissent $F$ et $\ker\Psi$. Utiliser le polynôme minimal pour traiter les indices qui n'apparaissent pas dans $\Psi$.

> [!INDICATION]
> Pour un vecteur quelconque, soustraire un élément de $E_1$ qui ait les mêmes $d$ observations.

#### Solution

On a aussitôt $F\subset\ker\Psi$. Pour l'autre inclusion, divisons chaque $X^i$ par $\pi_f$. Après évaluation en $f$, cela exprime $f^i$ comme combinaison linéaire de $\mathrm{Id}_E,\ldots,f^{d-1}$. Si $\Psi(x)=0$, les $d$ premières observations sont nulles et la linéarité de $\Phi$ montre que toutes les autres le sont aussi. D'où $F=\ker\Psi$.

Pour $x\in E$, l'isomorphisme de Q29 permet de prendre l'unique $y\in E_1$ tel que $\Psi(y)=\Psi(x)$. Alors $\Psi(x-y)=0$, donc $x-y\in F$. On a écrit $x=y+(x-y)$ dans $E_1+F$. L'intersection étant nulle par Q28, on a bien
$$\boxed{E=E_1\oplus F}$$

### Q31
> [!INDICATION]
> Répéter la construction sur le supplémentaire stable. Pour prouver la divisibilité demandée, comparer le polynôme minimal du bloc extrait à celui de l'espace où l'on vient de travailler.

#### Solution

Au premier stade, $\pi_f$ annule $\psi_1$ par restriction. Inversement, tout annulateur de $\psi_1$ annule en particulier $x_1$ et est donc multiple de $\pi_{f,x_1}=\pi_f$. Ainsi le polynôme minimal du bloc extrait est **le polynôme minimal de l'espace avant extraction**.

Partons de $H_1=E$. Tant que $H_i$ est non nul, appliquons Q25–Q30 à la restriction $f|_{H_i}$. On obtient une décomposition
$$H_i=E_i\oplus H_{i+1}$$
en deux sous-espaces stables, où la restriction $\psi_i$ à $E_i$ est cyclique. Le raisonnement du premier stade donne $P_i=\pi_{f|_{H_i}}$. Si $H_{i+1}\ne\{0\}$, ce polynôme annule encore $f|_{H_{i+1}}$, donc son polynôme minimal divise $P_i$. Or ce nouveau polynôme minimal sera celui du bloc suivant : **$P_{i+1}\mid P_i$**.

Le bloc extrait étant de dimension au moins $1$, la dimension du reste décroît strictement. Un reste de dimension $1$ constitue lui-même un dernier bloc cyclique. Le procédé s'arrête donc et donne $E=E_1\oplus\cdots\oplus E_r$. En réunissant les bases cycliques des blocs, on obtient une matrice diagonale par blocs compagnons : c'est la décomposition de Frobenius annoncée.

> [!PIEGE]
> Un supplémentaire arbitraire d'un espace stable ne permet pas de poursuivre la construction : il faut pouvoir y restreindre $f$. C'est ce qui justifiait le choix de $F$ à l'aide de la forme $\Phi$.

### III.C — Commutant d'un endomorphisme quelconque

### Q32
> [!INDICATION]
> Il s'agit d'une minoration. Chercher seulement des éléments du commutant agissant séparément sur les blocs.

> [!INDICATION]
> Sur chaque bloc, combien de coefficients indépendants peut-on choisir pour un polynôme de la restriction ?

#### Solution

Dans la décomposition de Q31, posons $d_i=\dim E_i$. Pour chaque bloc, on peut choisir indépendamment un polynôme $R_i$ de degré inférieur à $d_i$, ou nul. Définissons $g$ par sa valeur sur un vecteur décomposé :
$$g\left(\sum_i x_i\right)=\sum_i R_i(\psi_i)(x_i),\qquad x_i\in E_i.$$
Cette définition est sans ambiguïté par somme directe. Sur $E_i$, l'égalité $gf=fg$ vient de ce que $R_i(\psi_i)$ commute avec $\psi_i$. Elle est donc vraie sur tout $E$.

L'application $(R_i)_i\mapsto g$ est linéaire et injective. En effet, si $g=0$, sa restriction à chaque bloc est nulle, et la liberté des premières puissances du cyclique $\psi_i$ donne $R_i=0$. On a ainsi construit dans le commutant un sous-espace de dimension $\sum_i d_i=n$. Par conséquent **$\dim\mathcal C(f)\ge n$**.

> [!PIEGE]
> Cette construction ne décrit pas forcément tout le commutant. Par exemple, si $f=\mathrm{Id}_E$, tout endomorphisme commute avec $f$, d'où une dimension $n^2$.

### Q33
> [!INDICATION]
> Calculer la dimension de $\mathbb K[f]$ par division euclidienne, puis utiliser un critère d'existence d'une chaîne valable sur les deux corps.

#### Solution

Tout polynôme en $f$ se représente par un reste de degré inférieur à $d=\deg\pi_f$. Ce représentant est unique : si leur différence s'annulait en $f$, elle serait multiple de $\pi_f$. Ainsi l'évaluation $R\mapsto R(f)$ réalise un isomorphisme vectoriel de $\mathbb K_{d-1}[X]$ sur $\mathbb K[f]$.

Sous l'hypothèse $\mathcal C(f)=\mathbb K[f]$, Q32 force $d\ge n$. Or $\pi_f$ divise le polynôme annulateur $\chi_f$, de degré $n$. Donc $d=n$. La Q25 donne alors un vecteur dont les $n$ premiers itérés sont libres ; ils constituent une base. **L'endomorphisme est cyclique.**

> [!METHODE]
> Q19 n'avait été établie que sur $\mathbb C$. Le recours à Q25 conclut ici aussi sur $\mathbb R$, sans changer de corps.

## Partie IV — Endomorphismes orthocycliques

La base ne peut désormais être changée que par une transformation orthogonale. Dans une base orthonormale, préserver le produit scalaire se traduit par l'orthonormalité des colonnes de la matrice, ou de certaines d'entre elles si l'isométrie ne porte que sur un sous-espace.

### IV.A — Isométries vectorielles orthocycliques

### Q34
> [!INDICATION]
> Rappeler les blocs de la réduction réelle d'une isométrie. Pour un bloc de dimension $2$, réfléchir à l'effet d'un changement d'orientation de la base du plan.

#### Solution

Le théorème de réduction des isométries vectorielles réelles donne une décomposition orthogonale en droites où $f$ vaut $\mathrm{Id}$ ou $-\mathrm{Id}$, et en plans de rotation. On réserve les droites aux valeurs propres $1$ et $-1$ ; sur les plans restants, la matrice est
$$R(\theta)=\begin{pmatrix}\cos\theta&-\sin\theta\\ \sin\theta&\cos\theta\end{pmatrix}$$
pour un angle non multiple de $\pi$. Changer le signe du second vecteur de la base du plan remplace $\theta$ par $-\theta$. On peut ainsi normaliser tous les angles dans $(0,\pi)$.

Les droites contribuent respectivement pour $X-1$ et $X+1$ au polynôme caractéristique. Un plan contribue pour $X^2-2\cos\theta\,X+1$, irréductible sur $\mathbb R$ puisque $|\cos\theta|<1$. La factorisation dans $\mathbb R[X]$ détermine donc le nombre de droites de chaque type et tous les $\cos\theta$ avec leurs multiplicités. Sur l'intervalle choisi, elle détermine les angles eux-mêmes.

Appliquons cela à $f'$ : son polynôme caractéristique étant le même, il suffit de ranger les blocs dans le même ordre pour obtenir **la même matrice dans deux bases orthonormales**. En particulier, l'isométrie qui envoie une base sur l'autre entrelace les deux endomorphismes.

### Q35
> [!INDICATION]
> Si un compagnon est orthogonal, que peut-on dire de sa dernière colonne à partir des autres ?

> [!INDICATION]
> Pour le sens réciproque, construire une isométrie modèle à partir du polynôme caractéristique puis transférer sa base.

#### Solution

Supposons d'abord $f$ orthocyclique. Sa matrice $C_Q$ en base orthonormale est une matrice orthogonale. Les premières colonnes étant $e_2,\ldots,e_n$ dans les coordonnées canoniques, la dernière doit être unitaire et perpendiculaire à toutes celles-ci. Elle vaut donc $\pm e_1$, ce qui impose $a_1=\cdots=a_{n-1}=0$ et $a_0\in\{-1,1\}$. Q3 donne $\chi_f=Q$.

Inversement, supposons $\chi_f=X^n-1$ ou $\chi_f=X^n+1$. Choisissons une base orthonormale de $E$ et définissons $h$ par la matrice $C_{\chi_f}$ dans cette base. Ses colonnes sont $e_2,\ldots,e_n,\pm e_1$ : $h$ est une isométrie et Q3 lui donne le même polynôme caractéristique que $f$. Par Q34, il existe une isométrie $u$ telle que $fu=uh$. Si $(b_j)$ est la base orthonormale utilisée pour définir $h$, la base $(u(b_j))$ est orthonormale et $f$ y a la même matrice que $h$ dans $(b_j)$. C'est bien un compagnon, d'où
$$\boxed{f\text{ orthocyclique}\ \Longleftrightarrow\ \chi_f\in\{X^n-1,X^n+1\}}$$

### IV.B — Endomorphismes nilpotents orthocycliques

### Q36
> [!INDICATION]
> Construire une base orthonormale adaptée à la suite croissante des noyaux de $f^j$.

> [!INDICATION]
> Dans quel sens l'action de $f$ fait-elle parcourir ces noyaux ? Ajuster l'ordre final des vecteurs de base.

#### Solution

Soit $r$ l'indice de nilpotence et $K_j=\ker f^j$. On a une suite emboîtée de sous-espaces commençant par $K_0=\{0\}$ et finissant par $K_r=E$. En complétant à chaque étape une base orthonormale de $K_{j-1}$ en une base orthonormale de $K_j$, on obtient une base orthonormale de $E$ dont les segments initiaux engendrent ces noyaux.

Pour $x\in K_j$, on a $f^{j-1}(f(x))=0$, donc $f(x)\in K_{j-1}$. L'image de tout vecteur nouvellement ajouté s'exprime ainsi à l'aide de vecteurs placés strictement avant lui. Cela donne une matrice strictement triangulaire supérieure. Dans la base prise en ordre inverse, ces images font intervenir seulement les vecteurs placés **après** : la matrice est **strictement triangulaire inférieure**, comme souhaité.

### Q37
> [!INDICATION]
> Pour le sens nécessaire, identifier le polynôme du compagnon nilpotent. Pour la réciproque, dans la base de Q36, quel vecteur engendre le noyau si le rang est $n-1$ ?

> [!INDICATION]
> Examiner successivement les images de l'avant-dernier vecteur, puis de son prédécesseur. Utiliser à la fois leur position dans la base et leurs produits scalaires.

#### Solution

**Nécessité.** Q36 donne $\chi_f=X^n$ car la matrice est triangulaire à diagonale nulle. Si $f$ est orthocyclique, Q3 identifie donc son compagnon à $C_{X^n}$. Dans la base orthonormale correspondante, les images des $n-1$ premiers vecteurs sont les vecteurs du deuxième au dernier ; l'image du dernier est nulle. Le rang est $n-1$ et le noyau est la droite du dernier vecteur. Sur son orthogonal, une base orthonormale a pour image une famille orthonormale : les produits scalaires y sont bien conservés.

**Suffisance.** Supposons les conditions de l'énoncé et prenons une base orthonormale $(b_1,\ldots,b_n)$ de triangularisation inférieure stricte. La dernière colonne est nulle, donc $b_n\in\ker f$. Le rang impose que ce noyau soit de dimension $1$ : c'est exactement $\mathbb R b_n$. Les $n-1$ premiers vecteurs forment alors une base orthonormale de $(\ker f)^\perp$. L'hypothèse de conservation du produit scalaire affirme que leurs images sont orthonormées.

La triangularité donne une autre information sur ces mêmes images :
$$f(b_j)\in\operatorname{Vect}(b_{j+1},\ldots,b_n)\qquad (1\le j<n).$$
En particulier, $f(b_{n-1})$ est unitaire sur la droite $\mathbb R b_n$, donc vaut $\pm b_n$. Descendons maintenant de $j=n-2$ à $1$. Si les images de $b_{j+1},\ldots,b_{n-1}$ sont, à des signes près, $b_{j+2},\ldots,b_n$, alors $f(b_j)$ est perpendiculaire à ces derniers vecteurs. Dans le sous-espace permis par la triangularité, il ne reste que la direction $b_{j+1}$. Sa norme étant $1$, on a $f(b_j)=\pm b_{j+1}$.

Il reste à éliminer les signes, car le compagnon a des **$1$** sur la sous-diagonale. Partons de $e_1=b_1$ et posons $e_{j+1}=f(e_j)$. Par construction, chaque $e_j$ vaut $b_j$ à un signe près : la nouvelle base est encore orthonormale. Elle vérifie $f(e_j)=e_{j+1}$ pour $j<n$ et $f(e_n)=0$. Ainsi **$f$ a pour matrice $C_{X^n}$ en base orthonormale**, ce qui achève l'équivalence.

> [!PIEGE]
> Le rang seul ne contrôle pas les normes. En base orthonormale, la matrice $2C_{X^n}$ donne un nilpotent de rang $n-1$, mais double la norme du premier vecteur, qui appartient à l'orthogonal du noyau.

## Bilan

- **D'une chaîne à un polynôme.** La première dépendance entre les itérés fournit un polynôme et une restriction compagnon. Distinguer « annuler un vecteur » et « annuler l'endomorphisme » ; sur une base cyclique, la commutation permet précisément de passer du premier au second.
- **D'un degré à une base.** La liberté des premières puissances porte d'abord sur des endomorphismes. Pour obtenir un vecteur cyclique, on construit un vecteur dont l'annulateur a le degré maximal : somme de débuts de chaînes en Q18, réunion finie de noyaux en Q25.
- **D'un bloc à la décomposition.** Pour obtenir des blocs diagonaux et non seulement triangulaires, il faut un supplémentaire stable. Les observations $\Phi(f^i(x))$ en construisent un ; la division par $\pi_f$ explique pourquoi les $d$ premières suffisent.
- **Du linéaire à l'euclidien.** Une base d'itérés libre n'est pas nécessairement orthonormale. Vérifier les produits scalaires sur la bonne famille de colonnes, puis choisir les signes de la base, est ce qui transforme la chaîne nilpotente de Q37 en base orthocyclique.

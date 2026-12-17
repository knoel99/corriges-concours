# Mines-Ponts PSI — Maths 1 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Dans « Marche aléatoire dans un labyrinthe », on trouve dès la première partie une loi de probabilité qui ne change pas quand le rat se déplace. Pourquoi ne peut-il pas y en avoir une autre ? Pour répondre, le sujet fait passer d'un problème de probabilités à un problème de projection en algèbre linéaire.

| Partie | Questions | Travail à effectuer |
|---|---|---|
| I — Premiers pas | Q1 à Q5 | Conditionner sur la salle de départ, propager une loi en colonne, distinguer stationnarité et indépendance. |
| II — Convergence dans $M_n(\mathbb R)$ | Q6 à Q10 | Étudier les moyennes des itérés sur deux sous-espaces, puis identifier leur limite sur l'espace entier. |
| III — Matrices stochastiques | Q11 à Q22 | Exploiter les sommes de lignes, une norme et la stricte positivité d'une puissance pour décrire le projecteur limite. |
| IV — Application au labyrinthe | Q23 et Q24 | Revenir à la loi initiale à l'aide d'une transposition. |

**Difficulté et temps.** L'épreuve dure 3 heures, sans calculatrice. Un partage possible est de consacrer 25 minutes à la partie I, 40 à la partie II, 80 à la partie III, 20 à l'application et 15 à la relecture. Les questions Q3, Q5, Q6 et Q11 à Q14 demandent peu de calculs. Pour Q18 à Q24, noter au brouillon l'image et le noyau de la projection trouvée en Q9 évite de recommencer les démonstrations.

## Partie I — Premiers pas

Les lois sont écrites en **colonnes**. L'indice que l'on fixe pour décrire un déplacement est celui de la salle de départ. Les traits du dessin n'apparaissant pas dans l'extrait, la solution de Q1 précise comment retrouver les voisinages nécessaires.

### Q1
> [!INDICATION]
> Quelle partition de l'univers décrit la situation juste avant le déplacement ?

> [!INDICATION]
> Pour calculer la contribution d'un tube à la probabilité d'arrivée, distinguer la probabilité d'être à son point de départ et celle de le choisir une fois sur place.

#### Solution

Écrivons $p_i(k)=\mathbb P(S_k=i)$. Les événements $\{S_k=j\}$ forment un système complet d'événements. Si la salle $j$ possède $d_j$ voisines, la fraction de sa probabilité qui passe dans une voisine donnée est $1/d_j$. Une salle non voisine ne reçoit rien de $j$. En notant $j\sim i$ pour deux salles reliées, on obtient, pour toute arrivée $i$,
$$
p_i(k+1)=\sum_{j\sim i}\frac{p_j(k)}{d_j}.
$$
C'est déjà une combinaison linéaire des probabilités de départ.

**Reconstitution des données du dessin.** L'exemple de l'énoncé donne toutes les voisines de 2 mais ne suffit pas, isolément, à renseigner les autres salles. Cherchons quels degrés sont compatibles avec la propriété annoncée en Q4. Si les poids $w_i$ de (1) sont stationnaires, la formule des probabilités totales ci-dessus, divisée par $d_i$, impose
$$
\frac{w_i}{d_i}=\frac1{d_i}\sum_{j\sim i}\frac{w_j}{d_j}.
$$
Autrement dit, en chaque salle, le rapport poids/degré est la moyenne des rapports de ses voisines. Prenons une salle où il est maximal. Un seul voisin de rapport inférieur rendrait la moyenne strictement inférieure au maximum : tous ses voisins réalisent donc ce maximum. Cette propriété se propage à tout le graphe, car la positivité des coefficients de $A^2$, donnée en partie IV, assure un trajet en deux pas entre deux salles quelconques.

Le rapport commun se lit en salle 2 : son poids est $3/16$ et elle a trois voisines. Il vaut donc $1/16$. La salle 1 a alors quatre voisines et chacune des autres en a trois. Cette utilisation de Q4 sert à restaurer le dessin ; le calcul de Q4 vérifiera la propriété sans la supposer.

Pour arriver en salle 1, on peut ainsi partir de chacune des salles 2 à 5, avec une probabilité de transition $1/3$. On obtient
$$
\boxed{\mathbb P(S_{k+1}=1)=\frac13\sum_{j=2}^{5}\mathbb P(S_k=j)}.
$$

### Q2
> [!INDICATION]
> Imaginer que la position initiale est certaine : si $X_0=e_j$, où la loi de $S_1$ doit-elle se trouver dans la matrice $B$ ?

#### Solution

Le produit $Be_j$ est la colonne $j$ de $B$. On y place donc la distribution des **arrivées** pour le **départ** $j$.

La salle 1 communique avec toutes les autres. On sait que 2 communique avec 1, 3 et 5, donc pas avec 4. Pour que 4 ait trois voisines, il ne lui reste que 1, 3 et 5. Les salles 3 et 5 ont ainsi leurs trois voisines, sans tube entre elles. La liste complète est :

| Départ | Arrivées possibles | Probabilité de chaque arrivée possible |
|---|---|---|
| 1 | 2, 3, 4, 5 | $1/4$ |
| 2 | 1, 3, 5 | $1/3$ |
| 3 | 1, 2, 4 | $1/3$ |
| 4 | 1, 3, 5 | $1/3$ |
| 5 | 1, 2, 4 | $1/3$ |

La formule des probabilités totales, écrite pour les cinq arrivées, donne $X_{k+1}=BX_k$ avec
$$
B=\frac1{12}
\begin{pmatrix}
0&4&4&4&4\\
3&0&4&0&4\\
3&4&0&4&0\\
3&0&4&0&4\\
3&4&0&4&0
\end{pmatrix}.
$$

> [!PIEGE]
> Les tubes sont utilisables dans les deux sens, mais $B$ n'est pas symétrique. Le tube entre 1 et 2 est choisi avec probabilité $1/4$ en partant de 1 et $1/3$ en partant de 2.

### Q3
> [!INDICATION]
> Quel produit matrice-vecteur permet de sommer, en une seule fois, les coefficients de chaque ligne de la transposée ?

#### Solution

Prenons $U=\begin{pmatrix}1&1&1&1&1\end{pmatrix}^{\mathsf T}$. Pour tout $i$,
$$
(B^{\mathsf T}U)_i=\sum_{j=1}^{5}b_{ji}.
$$
C'est la somme des probabilités de toutes les destinations possibles pour le départ $i$. Elle vaut 1. La colonne obtenue est donc $U$ lui-même :
$$
\boxed{B^{\mathsf T}U=U}.
$$
La colonne $U$ n'étant pas nulle, c'est un vecteur propre de $B^{\mathsf T}$ pour la valeur propre 1.

### Q4
> [!INDICATION]
> Avant toute récurrence, vérifier ce que devient la loi proposée en un pas. Peut-on regrouper les contributions reçues par les salles extérieures ?

#### Solution

Appelons $\pi$ la colonne de l'énoncé. La masse initiale en salle 1 est $1/4$ et se partage entre quatre voisines. La masse initiale dans chaque salle extérieure est $3/16$ et se partage entre trois voisines. **Chaque départ envoie donc exactement $1/16$ le long de chacun de ses tubes.**

La salle 1 reçoit quatre contributions de cette taille : elle retrouve $1/4$. Chacune des autres en reçoit trois : elle retrouve $3/16$. On vient de vérifier $B\pi=\pi$. Si $X_k=\pi$, la récurrence de Q2 redonne alors $X_{k+1}=\pi$. Comme $X_0=\pi$, on en déduit
$$
\boxed{X_k=\pi\quad(k\in\mathbb N)}.
$$

> [!METHODE]
> Pour une marche uniforme sur les voisines dans un graphe non orienté, essayer des masses proportionnelles aux degrés. La masse envoyée par tube ne dépend alors plus du point de départ ; chaque salle reçoit autant qu'elle a distribué.

### Q5
> [!INDICATION]
> Chercher deux événements de probabilités positives, l'un relatif à $S_0$ et l'autre à $S_1$, qui ne puissent pas se produire ensemble.

#### Solution

Le rat doit changer de salle. L'événement $\{S_0=1,\ S_1=1\}$ a donc une probabilité nulle. Or, par Q4, les deux événements $\{S_0=1\}$ et $\{S_1=1\}$ ont chacun pour probabilité $1/4$. Le produit de leurs probabilités vaut $1/16$ et non zéro. **$S_0$ et $S_1$ ne sont pas indépendantes.**

> [!PIEGE]
> L'égalité des lois donne les probabilités à chaque instant pris séparément. L'indépendance est une affirmation sur la loi du couple.

## Partie II — Convergence dans $M_n(\mathbb R)$

On quitte le labyrinthe. L'hypothèse $\|u(x)\|\le\|x\|$ assure que les itérés d'un vecteur restent bornés, pas nécessairement qu'ils convergent. L'objet à étudier est leur **moyenne** $r_k(x)$.

### Q6
> [!INDICATION]
> Décrire les termes dont on prend la moyenne lorsque $x$ est un point fixe.

#### Solution

L'appartenance à $\ker(u-I_E)$ signifie $u(x)=x$. Par itération, chaque terme $u^\ell(x)$ est égal à $x$, y compris celui d'indice zéro. En divisant leur somme par leur nombre $k$, on retrouve $x$. Ainsi
$$
\boxed{r_k(x)\longrightarrow x}.
$$

### Q7
> [!INDICATION]
> Traduire l'appartenance de $x$ à l'image par l'existence d'un antécédent $y$.

> [!INDICATION]
> Appliquer $u^\ell$ à l'expression obtenue. Comparer les indices des itérés de $y$ dans deux termes successifs de la somme.

#### Solution

Il existe $y\in E$ tel que $x=u(y)-y$. Par linéarité, le terme d'indice $\ell$ est une différence entre deux itérés successifs de $y$. La somme se télescope :
$$
\begin{aligned}
k r_k(x)&=\sum_{\ell=0}^{k-1}\bigl(u^{\ell+1}(y)-u^\ell(y)\bigr)\\
&=u^k(y)-y.
\end{aligned}
$$
Par récurrence, l'hypothèse sur la norme donne $\|u^k(y)\|\le\|y\|$. L'inégalité triangulaire entraîne donc
$$
\|r_k(x)\|\le\frac{2\|y\|}{k}.
$$
Le vecteur $y$ est fixé quand $k$ varie. Le majorant tend vers zéro, d'où **$r_k(x)\to0_E$**.

> [!METHODE]
> Dans une moyenne d'itérés, écrire le vecteur de départ comme une différence $u(y)-y$ ramène toute la somme à deux termes de bord. Il suffit de les borner : on n'a pas à établir leur convergence.

### Q8
> [!INDICATION]
> Pour un vecteur appartenant aux deux sous-espaces, comparer les réponses de Q6 et de Q7.

> [!INDICATION]
> Une fois l'intersection déterminée, quel théorème permet de vérifier que la somme remplit tout $E$ ?

#### Solution

Notons $F=\ker(u-I_E)$ et $G=\operatorname{Im}(u-I_E)$. Si $z$ est dans l'intersection, alors $r_k(z)$ tend vers $z$ puisqu'il est dans $F$, mais aussi vers $0_E$ puisqu'il est dans $G$. Par unicité de la limite, $z=0_E$ : la somme est directe.

Le théorème du rang, appliqué à l'endomorphisme **$u-I_E$**, fournit
$$
\dim F+\dim G=\dim E.
$$
La somme directe, déjà incluse dans $E$, a donc sa dimension. Finalement,
$$
\boxed{E=F\oplus G}.
$$

### Q9
> [!INDICATION]
> Décomposer $x$ selon Q8 avant de lui appliquer $r_k$. Quelle composante détermine la limite ?

#### Solution

Écrivons $x=f+g$ selon l'unique décomposition de Q8. L'endomorphisme $r_k$ est linéaire, étant une moyenne d'endomorphismes. Sur $f$, il agit comme l'identité ; sur $g$, Q7 assure que $r_k(g)$ tend vers zéro. Il en résulte que
$$
\boxed{p(f+g)=f\quad(f\in F,\ g\in G)}.
$$
Cette formule est précisément celle de la projection sur $F$ parallèlement à $G$. Elle montre que $p$ est linéaire, que son image est $F$ et que son noyau est $G$. Un vecteur de l'image étant déjà fixé, $p^2=p$.

> [!PIEGE]
> Il n'est pas question de projection orthogonale. Aucun produit scalaire n'a été choisi ; c'est le sous-espace $G$ qui précise la direction de projection.

### Q10
> [!INDICATION]
> Sur quels vecteurs suffit-il de connaître l'action d'une matrice pour reconstituer toutes ses colonnes ?

#### Solution

Considérons $u_A:X\mapsto AX$. Il satisfait exactement l'hypothèse faite sur $u$, et $R_k$ est la matrice de sa moyenne d'itérés. Soit $P$ la matrice de la projection $p$ de Q9 dans la base canonique.

Pour chaque vecteur canonique $e_j$, Q9 donne $R_ke_j\to Pe_j$. Or $R_ke_j$ est la colonne $j$ de $R_k$. La convergence dans $\mathbb R^n$ entraîne celle de chacune des coordonnées de cette colonne. Ainsi, tous les coefficients de $R_k$ tendent vers ceux de $P$. C'est la convergence dans $M_n(\mathbb R)$, car en dimension finie toutes les normes sont équivalentes.

Enfin, l'identité $p^2=p$ se traduit par **$P^2=P$**. Pour la suite, retenons aussi les deux espaces qui caractérisent cette matrice :
$$
\begin{aligned}
\operatorname{Im}P&=\ker(A-I_n),\\
\ker P&=\operatorname{Im}(A-I_n).
\end{aligned}
$$

## Partie III — Matrices stochastiques

Ici, « stochastique » porte sur les **lignes** : les coefficients sont positifs ou nuls et chaque ligne a pour somme 1. Q11 à Q14 exploitent cette définition seule. À partir de Q15, une hypothèse supplémentaire porte sur **une puissance** de $A$.

### Q11
> [!INDICATION]
> Écrire la coordonnée $i$ du produit avec la colonne $U$.

#### Solution

Chaque coordonnée de $U$ vaut 1. La coordonnée $i$ de son image est donc
$$
(AU)_i=\sum_{j=1}^{n}a_{ij}.
$$
Demander que cette coordonnée soit égale à $U_i$ revient à demander que la ligne $i$ ait pour somme 1. L'équivalence étant vraie pour chaque ligne, **(4) équivaut à $AU=U$**. Cette équivalence ne dispense pas de vérifier les signes si l'on veut conclure qu'une matrice est stochastique.

### Q12
> [!INDICATION]
> Traiter séparément les signes des coefficients du produit et son action sur $U$.

#### Solution

Prenons deux matrices stochastiques $C$ et $D$. Le coefficient d'indices $i,j$ de $CD$ est
$$
(CD)_{ij}=\sum_{\ell=1}^{n}c_{i\ell}d_{\ell j}.
$$
C'est une somme de termes positifs ou nuls. Pour les sommes de lignes, appliquons le produit à $U$ : $D$ fixe $U$, puis $C$ fixe également $U$. Ainsi $(CD)U=U$. D'après Q11, les deux conditions sont remplies : **le produit est stochastique**.

### Q13
> [!INDICATION]
> Pour la fermeture, passer à la limite dans chacune des contraintes. Pour la convexité, examiner ces mêmes contraintes sur un segment entre deux matrices.

#### Solution

Soit $(A_m)$ une suite de matrices stochastiques qui converge vers $A$. Chaque coefficient est limite de réels positifs ou nuls, donc reste positif ou nul. Sur une ligne fixée, la somme ne porte que sur $n$ termes ; sa limite est la somme des limites, donc la ligne de $A$ a encore pour somme 1. Cela établit la fermeture.

Pour la convexité, soient $C,D$ stochastiques et $t\in[0,1]$. Chaque coefficient de $tC+(1-t)D$ est positif ou nul. Par linéarité, son action sur $U$ est donnée par
$$
\bigl(tC+(1-t)D\bigr)U=tU+(1-t)U.
$$
Le membre de droite vaut $U$. Le segment entier est donc formé de matrices stochastiques. **L'ensemble considéré est fermé et convexe.**

### Q14
> [!INDICATION]
> Partir d'une coordonnée du produit. Par quel même nombre peut-on majorer toutes les valeurs absolues $|x_j|$ ?

#### Solution

Chaque coordonnée de $AX$ est une moyenne pondérée des coordonnées de $X$. Pour toute ligne $i$, l'inégalité triangulaire donne
$$
\begin{aligned}
\left|\sum_{j=1}^{n}a_{ij}x_j\right|
&\le \sum_{j=1}^{n}a_{ij}|x_j|\\
&\le \sum_{j=1}^{n}a_{ij}\|X\|_\infty\\
&=\|X\|_\infty.
\end{aligned}
$$
Le majorant ne dépend pas de la ligne. En prenant le maximum des membres de gauche, il vient
$$
\boxed{\|AX\|_\infty\le\|X\|_\infty}.
$$
On ne peut pas remplacer en général l'inégalité par une inégalité stricte pour les vecteurs non nuls : le vecteur $U$ conserve sa norme.

### Q15
> [!INDICATION]
> Écrire l'équation de point fixe sur la ligne où la coordonnée de $X$ est la plus grande.

> [!INDICATION]
> Comparer cette coordonnée à la moyenne pondérée qui lui est égale. Étudier les signes des termes de leur différence.

#### Solution

Posons $C=A^p$. Par Q12, c'est une matrice stochastique ; par hypothèse, chacun de ses coefficients est strictement positif. Soit $X$ fixé par $C$, et choisissons $s$ tel que $x_s=\max_j x_j$. L'équation $CX=X$ exprime $x_s$ comme une moyenne des $x_j$, avec les poids de la ligne $s$. Puisque la somme de ces poids vaut 1, on peut écrire
$$
0=\sum_{j=1}^{n}c_{sj}(x_s-x_j).
$$
Chaque différence est positive ou nulle. Si une seule était strictement positive, son poids étant strictement positif, toute la somme serait strictement positive. Toutes les coordonnées sont donc égales et $X=x_sU$.

Cela montre l'inclusion dans $\operatorname{Vect}(U)$. La réciproque tient à $CU=U$, puisque $C$ est stochastique. On a bien
$$
\boxed{\dim\ker(A^p-I_n)=1}.
$$

> [!METHODE]
> Pour un vecteur réel fixé par une matrice de moyennes, examiner une coordonnée maximale. L'égalité avec sa moyenne impose l'égalité de toutes les coordonnées qui ont un poids non nul dans cette ligne. Ici, c'est la puissance $A^p$ qui permet de les atteindre toutes à la fois.

### Q16
> [!INDICATION]
> Dans quel sens est-il immédiat de comparer l'ensemble des vecteurs fixés par $A$ à celui des vecteurs fixés par son itérée ?

#### Solution

Partons de $AX=X$. Une nouvelle application de $A$ ne change pas $X$, et par itération $A^pX=X$. D'où l'inclusion
$$
\ker(A-I_n)\subseteq\ker(A^p-I_n).
$$
Or, à droite, Q15 a donné la droite $\operatorname{Vect}(U)$. À gauche, on a au moins cette droite puisque $AU=U$. On conclut :
$$
\boxed{\ker(A-I_n)=\operatorname{Vect}(U)}.
$$

### Q17
> [!INDICATION]
> Identifier une combinaison convexe. Penser à la puissance d'exposant zéro.

#### Solution

La première matrice de la somme est $A^0=I_n$, qui est stochastique. Pour les autres puissances, on applique la stabilité par produit de Q12. Dans $R_k$, chacune des $k$ matrices porte le poids $1/k$ ; ces poids sont positifs et leur somme vaut 1. Par convexité de l'ensemble étudié en Q13, **$R_k$ est stochastique**. Cette preuve vaut aussi pour $k=1$ et ne nécessite pas la stricte positivité de $A^p$.

### Q18
> [!INDICATION]
> Relier l'inégalité de Q14 à l'hypothèse de la partie II.

> [!INDICATION]
> Séparer trois points : l'existence de la limite, l'identification de son image et le passage à la limite des contraintes stochastiques.

#### Solution

- **Convergence.** L'inégalité de Q14 permet d'appliquer Q10 pour la norme infinie. Les moyennes $R_k$ convergent donc vers une matrice de projection $P$.
- **Rang.** L'image de cette projection est l'ensemble des vecteurs fixés par $A$. C'est la droite $\operatorname{Vect}(U)$ par Q16 : le rang de $P$ vaut 1.
- **Stochasticité.** Chaque $R_k$ est stochastique par Q17 et l'ensemble des matrices stochastiques est fermé par Q13. La limite appartient donc à cet ensemble.

Ainsi **$R_k$ converge vers une matrice $P$ stochastique de rang 1**.

> [!PIEGE]
> Ce n'est pas un passage à la limite sur le rang qui donne le rang de $P$. C'est la description de l'image du projecteur.

### Q19
> [!INDICATION]
> Où se trouvent les colonnes $Pe_j$ ? Une fois les colonnes décrites, lire une ligne de $P$.

#### Solution

L'image de $P$ est engendrée par $U$. Pour chaque indice $j$, il existe donc un scalaire $\lambda_j$ tel que $Pe_j=\lambda_j U$. La colonne $j$ est constante, de valeur $\lambda_j$. Si l'on range ces valeurs dans la ligne $L=\begin{pmatrix}\lambda_1&\cdots&\lambda_n\end{pmatrix}$, le produit $UL$ reconstitue exactement les colonnes décrites :
$$
\boxed{P=UL}.
$$
En lisant maintenant par lignes, on voit que **toutes les lignes de $P$ sont égales à $L$**. Comme chacune est à coefficients positifs ou nuls de somme 1, $L$ est stochastique.

### Q20
> [!INDICATION]
> Pour comparer $PA$ et $P$, où se trouve le vecteur $(A-I_n)X$ par rapport au noyau du projecteur ?

> [!INDICATION]
> Pour l'unicité, partir d'une autre ligne invariante. La multiplier à droite par la moyenne $R_k$, puis faire intervenir sa somme de coefficients.

#### Solution

D'après Q10, le noyau de $P$ est $\operatorname{Im}(A-I_n)$. Ainsi, pour tout $X$, l'application de $P$ à $(A-I_n)X$ donne zéro. Cela fournit l'identité matricielle $P(A-I_n)=0$, soit
$$
\boxed{PA=P}.
$$
Toutes les lignes de $P$ valant $L$, celles de $PA$ valent $LA$. En les comparant, on obtient $LA=L$ : l'existence d'une ligne stochastique invariante est établie.

Pour l'unicité, soit $H$ une ligne stochastique vérifiant $HA=H$. Par récurrence, $HA^\ell=H$ pour tout $\ell\ge0$. La moyenne de ces identités donne $HR_k=H$. En passant à la limite, par continuité du produit, on trouve $HP=H$. Or
$$
HP=(HU)L.
$$
Le scalaire $HU$ est la somme des coefficients de $H$ ; il vaut 1. On a donc nécessairement **$H=L$**.

> [!METHODE]
> Le calcul sépare deux rôles : l'invariance force $H$ à être proportionnelle à $L$ ; la normalisation des probabilités fixe le coefficient de proportionnalité.

### Q21
> [!INDICATION]
> Itérer la relation d'invariance de $L$ jusqu'à la puissance pour laquelle on dispose d'une information de signe stricte.

#### Solution

En itérant $LA=L$, on obtient $LA^p=L$. Pour une colonne $j$ fixée, posons $m_j=\min_i(A^p)_{ij}$. Ce minimum est strictement positif puisqu'il porte sur un nombre fini de coefficients strictement positifs. Alors
$$
\begin{aligned}
\lambda_j&=\sum_{i=1}^n\lambda_i(A^p)_{ij}\\
&\ge m_j\sum_{i=1}^n\lambda_i\\
&=m_j.
\end{aligned}
$$
On a utilisé la positivité au sens large des $\lambda_i$ dans l'inégalité et leur normalisation dans la dernière ligne. On obtient bien **$\lambda_j>0$ pour tout $j$**, sans avoir supposé que $A$ elle-même ne comportait aucun zéro.

### Q22
> [!INDICATION]
> La dimension du sous-espace propre et la multiplicité dans le polynôme caractéristique sont deux informations distinctes. Laquelle reste-t-il à établir ?

> [!INDICATION]
> Reprendre le supplémentaire fourni par Q8. Vérifier sa stabilité et étudier les points fixes de la restriction de $A$ à ce supplémentaire.

#### Solution

Par Q8 appliquée grâce à Q14, l'espace $\mathbb R^n$ est la somme directe de l'espace propre pour 1 et de $G=\operatorname{Im}(A-I_n)$. Le premier est la droite $\operatorname{Vect}(U)$.

Le second est stable : si $Y=(A-I_n)X$, alors $AY=(A-I_n)AX$, donc $AY\in G$. De plus, un vecteur de $G$ fixé par $A$ appartiendrait aux deux termes de la somme directe. Il serait donc nul. Il s'ensuit que la restriction de $A$ à $G$ n'a pas la valeur propre 1.

Dans une base constituée de $U$ puis d'une base de $G$, la matrice de l'endomorphisme est de la forme
$$
\begin{pmatrix}
1&0\\
0&C
\end{pmatrix},
$$
où $C$ représente la restriction à $G$. Le déterminant par blocs donne
$$
\chi_A(t)=(t-1)\chi_C(t).
$$
Comme $\chi_C(1)\ne0$, le facteur $t-1$ apparaît exactement une fois. **1 est une valeur propre simple de $A$.**

> [!PIEGE]
> S'arrêter à Q16 ne suffirait pas. Par exemple, la matrice $\begin{pmatrix}1&1\\0&1\end{pmatrix}$ a un espace propre de dimension 1 pour la valeur propre 1, mais celle-ci est racine double de son polynôme caractéristique.

## Partie IV — Application au labyrinthe

On reprend $A=B^{\mathsf T}$. La stricte positivité des coefficients de $A^2$ est donnée ; il n'est pas nécessaire de calculer ce carré ni de diagonaliser une matrice.

### Q23
> [!INDICATION]
> Transposer la relation de point fixe vérifiée en partie I. À quel résultat d'unicité de la partie III peut-on alors la confronter ?

#### Solution

La matrice $A$ est stochastique puisque ce sont les colonnes de $B$ qui ont pour somme 1 et que ses coefficients sont positifs ou nuls. Avec la puissance $p=2$, on a donc toutes les hypothèses assurant que la limite est $UL$, où $L$ est l'unique ligne stochastique vérifiant $LA=L$.

On connaît déjà une candidate. En effet, la colonne $\pi$ de la loi de Q4 satisfait $B\pi=\pi$. La transposition donne
$$
\pi^{\mathsf T}A=\pi^{\mathsf T}.
$$
Cette ligne est normalisée et positive, donc Q20 permet de l'identifier à $L$. Le produit à gauche par $U$ la recopie cinq fois. Ainsi **la limite des moyennes des puissances de $A$ est**
$$
P=\frac1{16}
\begin{pmatrix}
4&3&3&3&3\\
4&3&3&3&3\\
4&3&3&3&3\\
4&3&3&3&3\\
4&3&3&3&3
\end{pmatrix}.
$$

> [!PIEGE]
> Le sujet demande les moyennes des puissances de $A$, et non de $B$. Pour $B$, on obtiendrait la matrice transposée, à colonnes identiques.

### Q24
> [!INDICATION]
> Traduire l'égalité des lois au premier pas par une équation matricielle. Expliquer ensuite pourquoi ce premier pas suffit pour tous les autres.

#### Solution

Notons $X$ la colonne d'une loi initiale quelconque sur les cinq salles. Si la loi reste la même, elle ne change notamment pas entre les instants 0 et 1, donc $BX=X$. Réciproquement, si cette équation est satisfaite, une application de plus de $B$ ne change rien ; par récurrence, toutes les lois sont égales à $X$.

Il faut ainsi déterminer les colonnes de probabilité fixées par $B$. En transposant, il revient au même de déterminer les lignes stochastiques fixées par multiplication à droite par $A$. Q20 prouve qu'il n'y en a qu'une, et Q23 l'a identifiée. L'existence a aussi été vérifiée directement en Q4. **L'unique loi est donc donnée par les masses $1/4$ en salle 1 et $3/16$ dans chacune des autres salles.**

La probabilité de présence est constante **dans le temps** pour chaque salle ; cela ne veut pas dire qu'elle est la même **d'une salle à l'autre**.

## Bilan

Trois méthodes se complètent :

- **Propager une loi.** Choisir une orientation des vecteurs de probabilité, puis contrôler la matrice avec un départ certain. Ici $Be_j$ décrit les destinations depuis $j$.
- **Identifier la limite d'une moyenne.** Séparer les vecteurs fixes des différences $u(y)-y$. Le télescopage traite les différences ; le théorème du rang permet ensuite de traiter tous les vecteurs.
- **Exploiter des poids positifs.** Une moyenne qui atteint la plus grande des valeurs qu'elle combine impose l'égalité sur tous les indices de poids strictement positif. C'est l'argument qui réduit l'espace des vecteurs fixes à une droite.

Enfin, il faut distinguer deux effets du résultat. Partant d'une loi quelconque de colonne $Y$, la **moyenne des lois** des instants 0 à $k-1$ vaut $R_k^{\mathsf T}Y$ et tend vers $L^{\mathsf T}$, puisque $U^{\mathsf T}Y=1$. Partant précisément de $L^{\mathsf T}$, c'est **chaque loi**, sans prendre de moyenne, qui est égale à la loi initiale. La convergence d'une moyenne ne constitue pas, à elle seule, une preuve de convergence des puissances.

# Mines-Ponts MP — Maths 1 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Comment comparer les valeurs propres de deux matrices symétriques dont les bases propres sont différentes ? Le problème fait apparaître une matrice bistochastique qui décrit la position relative des bases, puis ramène la comparaison à un appariement de deux listes de réels.

- **Partie A, Q1–Q5.** Une permutation cyclique permet de calculer la loi limite d’une marche aléatoire. Les outils sont les racines de l’unité, les probabilités totales et les puissances d’une matrice symétrique.
- **Partie B, Q6–Q14.** Deux constructions sont à distinguer. Un *cycle de coefficients* sert à tester l’extrémalité ; un *chemin strictement positif*, au sens de l’énoncé, sert à extraire une matrice de permutation.
- **Partie C, Q15–Q19.** Le théorème spectral et la norme euclidienne sur les matrices font le lien avec la partie B. La dernière question demande en plus d’identifier la permutation optimale et de réaliser un couple de variables aléatoires.

**Gestion des trois heures.** Une répartition possible est de consacrer 30 minutes à A, 75 minutes à B, 60 minutes à C et 15 minutes à la relecture. A n’est pas nécessaire pour aborder B ou C. Q6–Q8 et Q15–Q17 sont de bons points d’entrée. En cas de blocage à Q9, on peut poursuivre à Q11 : le critère d’existence du chemin positif y est fourni.

## Partie A — Un exemple

Notons $e_1,\ldots,e_n$ les vecteurs canoniques et $\mathbf{1}$ le vecteur colonne de coordonnées toutes égales à $1$. Pour une permutation cyclique, le calcul de $Jx$ renseigne à la fois sur les valeurs propres et sur les vecteurs propres, sans développer de déterminant.

### Q1
> [!INDICATION]
> Pour identifier la permutation avec la convention de l’énoncé, lire les colonnes de $J$, en commençant par celle qui se distingue des autres.

> [!INDICATION]
> Écrire l’équation propre coordonnée par coordonnée. Après un tour complet, quelle condition permet de retrouver la première coordonnée ?

#### Solution

La première colonne est $e_n$. Pour $j\ge 2$, la colonne $j$ est $e_{j-1}$. Les indices ainsi obtenus décrivent chacun des entiers de $1$ à $n$ une seule fois. C’est donc bien **la matrice de la permutation** qui envoie $1$ sur $n$ et tout $j\ge 2$ sur $j-1$.

Passons des colonnes aux lignes. Pour calculer $Jx$, on décale la liste des coordonnées de $x$ : la première coordonnée du résultat est $x_2$ et la dernière est $x_1$. L’équation propre s’écrit donc
$$
\begin{aligned}
x_{i+1}&=\lambda x_i &&(1\le i<n),\\
x_1&=\lambda x_n.
\end{aligned}
$$
Les premières relations donnent $x_i=\lambda^{i-1}x_1$. Un vecteur propre ne peut avoir $x_1=0$, car il serait nul. La dernière relation impose alors $\lambda^n=1$. Inversement, si cette condition est vérifiée, on peut choisir la première coordonnée égale à $1$ : toutes les équations, y compris la dernière, sont satisfaites.

Avec $\omega=\exp(2\pi\mathrm{i}/n)$, le spectre complexe est
$$\boxed{\operatorname{Sp}_{\mathbb C}(J)=\{\omega^k:0\le k<n\}.}$$
Les seules racines réelles possibles sont $1$ et $-1$ ; la seconde convient exactement lorsque $n$ est pair. Les $n$ racines complexes étant distinctes, **$J$ est diagonalisable sur $\mathbb C$**.

> [!PIEGE]
> L’identité $J^n=I_n$ impose une condition nécessaire aux valeurs propres. À elle seule, elle ne prouve pas que toutes les racines $n$-ièmes apparaissent : $I_n$ vérifie la même identité.

### Q2
> [!INDICATION]
> Reprendre la récurrence sur les coordonnées pour chaque valeur propre. Pour prouver que les vecteurs obtenus forment une base, faut-il vraiment calculer leur déterminant ?

#### Solution

Fixons $k$ entre $0$ et $n-1$ et choisissons $x_1=1$ dans l’équation propre associée à $\omega^k$. On obtient le vecteur colonne
$$
v_k=\begin{pmatrix}
1\\
\omega^k\\
\omega^{2k}\\
\vdots\\
\omega^{(n-1)k}
\end{pmatrix}.
$$
Le décalage multiplie chaque coordonnée par $\omega^k$, y compris lors du retour à la première puisque $\omega^{nk}=1$. Ainsi $Jv_k=\omega^k v_k$. Une famille de vecteurs propres associés à des valeurs propres deux à deux distinctes est libre. Comme la famille a la bonne taille, **$(v_0,\ldots,v_{n-1})$ est la base cherchée**.

On retiendra que $v_0=\mathbf{1}$ et que la norme euclidienne hermitienne de chaque $v_k$ vaut $\sqrt n$, car chacune de ses coordonnées est de module $1$.

### Q3
> [!INDICATION]
> Fixer l’état d’arrivée, et non l’état de départ. Quels états à l’instant $m$ peuvent contribuer à sa probabilité à l’instant $m+1$ ?

> [!INDICATION]
> Comparer les deux changements d’indice obtenus avec les actions de la permutation cyclique et de sa réciproque.

#### Solution

L’état initial est $0$ avec probabilité $1$. Or l’état $0$ correspond à la **première** coordonnée du vecteur des probabilités : **$U_0=e_1$**.

Notons $p_m(k)=\mathbb P(X_m=k)$. Pour arriver en $k$, on vient de $k-1$ ou de $k+1$, chaque transition concernée ayant probabilité $1/2$. Les états sont lus modulo $n$, de sorte que la formule vaut aussi pour $k=0$ et $k=n-1$ :
$$
p_{m+1}(k)=\frac12p_m(k-1)+\frac12p_m(k+1).
$$
Dans la coordonnée correspondant à $k$, le vecteur $JU_m$ donne $p_m(k+1)$ ; le vecteur $J^{-1}U_m$ donne $p_m(k-1)$. On obtient $U_{m+1}=AU_m$, avec
$$\boxed{A=\frac12(J+J^{-1}).}$$
En particulier $A$ est symétrique : $J$ permute une base orthonormée, donc son inverse est sa transposée.

### Q4
> [!INDICATION]
> Il n’est pas nécessaire de chercher une nouvelle base : partir d’un vecteur propre de $J$ et calculer l’action de l’inverse sur ce vecteur.

> [!INDICATION]
> Pour étudier le module maximal, examiner à quels angles le cosinus peut atteindre les deux extrémités de son intervalle de valeurs.

#### Solution

L’identité $Jv_k=\omega^k v_k$ entraîne $J^{-1}v_k=\omega^{-k}v_k$. D’où le calcul sur un même vecteur :
$$
\begin{aligned}
Av_k&=\frac{\omega^k+\omega^{-k}}{2}v_k\\
&=\cos(2\pi k/n)\,v_k.
\end{aligned}
$$
Puisque les $v_k$ forment une base, la liste des valeurs propres avec multiplicité est **$c_k=\cos(2\pi k/n)$ pour $0\le k<n$**. Le cosinus vaut $1$ seulement pour $k=0$ dans cette liste. Pour obtenir $-1$, il faudrait $k=n/2$, ce qui est impossible puisque $n$ est impair.

Ainsi la seule valeur propre de module maximal est **$1$**, de multiplicité un. Pour les autres, les indices $k$ et $n-k$ se correspondent ; sur les indices de $1$ à $(n-1)/2$, les cosinus sont distincts par stricte décroissance sur $[0,\pi]$. Enfin, on normalise le vecteur réel $v_0$ :
$$\boxed{u=\frac{\mathbf{1}}{\sqrt n}.}$$

### Q5
> [!INDICATION]
> Décomposer le vecteur initial en une composante sur la droite propre de la valeur propre dominante et une composante orthogonale. Que deviennent-elles après $m$ itérations ?

#### Solution

Par la relation de Q3, $U_m=A^m e_1$. Le théorème spectral donne une base orthonormée réelle de vecteurs propres de $A$, dont on peut choisir $u$ comme premier vecteur. Décomposons
$$
e_1=(u^{\mathsf T}e_1)u+w,\qquad w\perp u.
$$
La première composante est conservée par $A$. Sur les autres vecteurs de la base, les facteurs sont les valeurs propres de module strictement inférieur à $1$. Si $\rho$ est le plus grand de ces modules, la décomposition orthogonale donne
$$
\|A^m w\|_2\le \rho^m\|w\|_2.
$$
Cette quantité tend vers zéro. Comme $u^{\mathsf T}e_1=1/\sqrt n$, il reste
$$\boxed{\lim_{m\to+\infty}U_m=\frac1n\mathbf{1}.}$$
La limite représente bien une loi : chaque état a masse $1/n$.

> [!PIEGE]
> Trouver une loi invariante ne suffit pas à prouver la convergence vers elle. Sur un cycle de longueur paire, la loi uniforme est encore invariante, mais la marche issue de $0$ alterne entre les deux classes de parité.

## Partie B — Théorème de Birkhoff-Von Neumann

Les contraintes de somme ont deux usages différents : elles empêchent de modifier isolément un coefficient, mais elles permettent de modifier plusieurs coefficients en compensant les variations. Pour prouver qu’une matrice **n’est pas** extrémale, il suffit d’en faire le milieu de deux matrices admissibles distinctes.

### Q6
> [!INDICATION]
> Séparer les conditions d’inégalité des conditions d’égalité. Examiner leur stabilité par combinaison convexe, puis leur comportement lors d’un passage à la limite.

#### Solution

Soient $M,N\in B_n$ et $t\in[0,1]$. Chaque coefficient de $tM+(1-t)N$ est positif ou nul. Par linéarité de la somme d’une ligne, celle-ci vaut $t+(1-t)=1$ ; le même calcul vaut pour une colonne. Ceci établit la **convexité**.

Pour la fermeture, les applications qui donnent un coefficient, une somme de ligne ou une somme de colonne sont continues. Les coefficients doivent appartenir au fermé $[0,+\infty[$ et les sommes au fermé $\{1\}$. L’ensemble $B_n$, intersection des images réciproques correspondantes, est donc fermé. Par ailleurs, aucun coefficient ne dépasse la somme de sa ligne, donc ne dépasse $1$. Ainsi $B_n$ est borné dans l’espace de dimension $n^2$ des matrices, donc **compact**.

Enfin, **ce n’est pas un espace vectoriel** : la matrice nulle ne vérifie pas les conditions de somme.

### Q7
> [!INDICATION]
> Pour le produit, suivre l’image du vecteur $e_j$ par les deux matrices successives. Pour la diagonalisabilité, chercher un polynôme annulateur à l’aide de la finitude du groupe des permutations.

> [!INDICATION]
> Pour tester la convexité, comparer l’identité à une permutation qui ne change que deux vecteurs de base.

#### Solution

La colonne $j$ de $M_\sigma$ est $e_{\sigma(j)}$. Chaque colonne a donc un unique $1$, et chaque ligne aussi par bijectivité de $\sigma$. Ceci donne **$P_n\subset B_n$**.

Pour la composition, on a
$$
M_\sigma M_\tau e_j=e_{\sigma(\tau(j))}.
$$
L’action sur toute la base détermine le produit : $M_\sigma M_\tau=M_{\sigma\circ\tau}$. La permutation identité donne $I_n$, et la permutation inverse donne l’inverse de la matrice. Ainsi **$P_n$ est un sous-groupe de $\mathrm{GL}_n(\mathbb R)$**.

Pour chaque $\sigma$, il existe un entier $d\ge 1$ tel que $\sigma^d=\mathrm{id}$. Alors $M_\sigma^d=I_n$. Le polynôme $X^d-1$ est scindé sur $\mathbb C$ et n’a aucune racine commune avec sa dérivée $dX^{d-1}$. Le critère du polynôme annulateur scindé à racines simples s’applique : **$M_\sigma$ est diagonalisable sur $\mathbb C$**.

Pour la convexité, prenons la transposition $(1\,2)$, qui existe car $n\ge 2$. Le milieu de sa matrice et de l’identité envoie $e_1$ sur $(e_1+e_2)/2$, qui n’est pas un vecteur de la base canonique. **Le segment ne reste pas dans $P_n$.**

### Q8
> [!INDICATION]
> Dans une décomposition convexe à deux poids strictement positifs, commencer par regarder les positions où le résultat vaut zéro.

#### Solution

Soit $M_\sigma=tM+(1-t)N$ avec $0<t<1$ et $M,N$ bistochastiques. Lorsque $i\ne\sigma(j)$, on a
$$
0=tM_{ij}+(1-t)N_{ij}.
$$
Chaque terme est positif ou nul et les deux poids sont non nuls. Cela impose $M_{ij}=N_{ij}=0$. Dans la colonne $j$, le seul coefficient éventuellement non nul de chaque matrice se situe donc sur la ligne $\sigma(j)$. Comme la colonne doit avoir pour somme $1$, ce coefficient vaut $1$ dans les deux matrices.

On a prouvé $M=N=M_\sigma$, donc **$M_\sigma$ est extrémale**.

> [!METHODE]
> Dans une décomposition convexe de matrices à coefficients positifs ou nuls, les zéros de la matrice décomposée imposent des zéros à tous les termes de poids strictement positif. Ici, les contraintes de colonne suffisent ensuite à reconstituer chaque terme.

### Q9
> [!INDICATION]
> Partir d’une case de valeur strictement comprise entre $0$ et $1$. Que peut-on dire du reste de sa ligne ? De sa colonne ?

> [!INDICATION]
> Représenter les lignes et les colonnes par deux types de sommets, les cases retenues par des arêtes. Examiner l’extrémité d’un chemin aussi long que possible sans sommet répété.

#### Solution

Appelons *fractionnaire* une case de valeur strictement comprise entre $0$ et $1$. Il en existe une, car une matrice bistochastique à valeurs dans $\{0,1\}$ est une matrice de permutation. Si une telle case vaut $a$, il reste sur sa ligne une somme $1-a$ strictement comprise entre $0$ et $1$. Une autre case est donc positive et, étant au plus égale à $1-a$, elle est fractionnaire elle aussi. Le raisonnement s’applique à la colonne.

Formons le graphe dont les sommets sont les lignes $L_i$ et les colonnes $C_j$, avec une arête entre $L_i$ et $C_j$ pour chaque case fractionnaire $(i,j)$. Tout sommet utilisé a au moins deux voisins. Dans ce graphe fini, choisissons un chemin à sommets distincts de longueur maximale, contenant au moins une arête. Son dernier sommet a un voisin différent du sommet qui le précède. Ce voisin ne peut pas être nouveau : sinon le chemin se prolongerait. La portion de chemin entre ce voisin et le dernier sommet, refermée par l’arête qui les relie, est un cycle sans répétition intérieure.

Partons d’une colonne du cycle et lisons-le dans l’ordre suivant :
$$
C_{j_1}\ \longrightarrow\ L_{i_1}\ \longrightarrow\ C_{j_2}\
\longrightarrow\ \cdots\ \longrightarrow\ C_{j_r}\
\longrightarrow\ L_{i_r}\ \longrightarrow\ C_{j_1}.
$$
Chaque ligne $i_k$ est reliée aux deux colonnes $j_k$ et $j_{k+1}$, avec la convention $j_{r+1}=j_1$. **Les deux cases correspondantes sont fractionnaires.** Le cycle étant simple, il n’y a de répétition ni dans la liste des lignes ni dans celle des colonnes. Il passe par au moins deux colonnes : $r\ge 2$.

> [!PIEGE]
> Une suite quelconque de cases visitées peut repasser immédiatement par la case précédente. Ce va-et-vient ne fournit pas les indices distincts nécessaires en Q10. L’argument du chemin maximal élimine ce cas.

### Q10
> [!INDICATION]
> Repérer les deux signes présents dans une colonne du cycle. Quelle perturbation de $A$ conserverait à la fois les sommes de lignes et les sommes de colonnes ?

> [!INDICATION]
> Régler l’amplitude de la perturbation en ne considérant que les cases effectivement modifiées.

#### Solution

Dans la ligne $i_k$ de $B$, on trouve $+1$ en colonne $j_k$ et $-1$ en colonne $j_{k+1}$. Dans la colonne $j_k$, on trouve $+1$ sur la ligne $i_k$ et $-1$ sur la ligne précédente du cycle. Les sommes de $B$ sont donc nulles ligne par ligne et colonne par colonne.

Toute case où $B$ est non nulle correspond à un coefficient strictement positif de $A$. On peut donc prendre
$$
\varepsilon=\frac12\min\{A_{ij}:B_{ij}\ne 0\}.
$$
Les deux matrices $A+\varepsilon B$ et $A-\varepsilon B$ restent à coefficients positifs ou nuls. Leurs sommes valent toujours $1$ ; cela garantit aussi qu’aucun coefficient ne dépasse $1$. Ce sont donc deux matrices bistochastiques. Or
$$
A=\frac12(A+\varepsilon B)+\frac12(A-\varepsilon B),
$$
et les deux termes moyennés sont distincts. Toute matrice bistochastique qui n’est pas de permutation est ainsi non extrémale. La réciproque a été établie en Q8 :
$$\boxed{\operatorname{Ext}(B_n)=P_n.}$$

### Q11
> [!INDICATION]
> Supposer qu’un rectangle de $p$ lignes et $q$ colonnes soit nul. Comparer la somme à répartir dans le reste des $p$ lignes à la somme que peuvent contenir les colonnes restantes.

#### Solution

Choisissons des ensembles de lignes $I$ et de colonnes $H$, de tailles $p$ et $q$, avec $p+q=n+1$. Dans les lignes de $I$, la somme totale vaut $p$. La partie de cette somme située **hors** des colonnes de $H$ est majorée par la somme totale des $n-q$ colonnes correspondantes, car les coefficients sont positifs ou nuls. Ainsi
$$
\begin{aligned}
\sum_{i\in I,\,j\in H} A_{ij}
&=p-\sum_{j\notin H}\sum_{i\in I}A_{ij}\\
&\ge p-(n-q)\\
&=1.
\end{aligned}
$$
Le rectangle considéré contient donc au moins un coefficient non nul. Comme ceci vaut pour tout rectangle de la taille prescrite, le critère admis dans l’énoncé s’applique : **il existe une permutation $\sigma$ telle que $A_{\sigma(j),j}>0$ pour tout $j$**.

> [!METHODE]
> Pour une matrice bistochastique, la somme d’une famille de lignes est connue exactement. Comparer cette somme à la capacité des colonnes complémentaires donne une information sur un rectangle, sans avoir à localiser ses coefficients positifs.

### Q12
> [!INDICATION]
> Examiner les deux valeurs qui empêcheraient d’utiliser le minimum du chemin comme poids strictement compris entre $0$ et $1$. Puis suivre séparément les anciennes cases nulles et les cases du chemin.

#### Solution

Les $n$ coefficients choisis par $\sigma$ sont strictement positifs, donc leur minimum $\lambda_0$ est strictement positif. Aucun ne dépasse $1$. Si le minimum valait $1$, ils seraient tous égaux à $1$ ; il n’y aurait de place pour aucun autre coefficient positif dans leurs colonnes. On aurait alors $A=M_\sigma$, ce qui est exclu. Ainsi $1-\lambda_0>0$.

En soustrayant $\lambda_0 M_\sigma$, on retranche exactement $\lambda_0$ une fois par ligne et une fois par colonne. Les sommes deviennent $1-\lambda_0$. Aucune entrée ne devient négative, car on n’a soustrait que sur le chemin, et partout au plus la valeur présente. Donc
$$
A_0=\frac{A-\lambda_0 M_\sigma}{1-\lambda_0}
$$
**est bien définie et bistochastique**.

Une position nulle de $A$ ne fait pas partie du chemin ; elle reste nulle. Au moins une des cases du chemin vaut exactement $\lambda_0$ et devient nulle. La division par un scalaire strictement positif conserve ces zéros. **Le nombre de zéros augmente strictement.**

### Q13
> [!INDICATION]
> L’opération de Q12 ne change pas la taille de la matrice. Chercher plutôt un paramètre entier qui décroît, et caractériser les matrices pour lesquelles il est minimal.

> [!INDICATION]
> Quand on substitue la décomposition de $A_0$ dans celle de $A$, suivre le facteur commun aux poids issus de $A_0$.

#### Solution

Soit $h(A)$ le nombre de coefficients strictement positifs de $A$. Chaque ligne contient au moins un tel coefficient, donc $h(A)\ge n$. Si $h(A)=n$, chaque ligne en contient exactement un. Il en va de même pour chaque colonne, qui doit aussi avoir une somme égale à $1$. Les coefficients en question valent $1$ : c’est le cas d’une matrice de permutation, déjà décomposée avec un seul poids $1$.

Supposons la propriété de décomposition acquise pour toute matrice bistochastique ayant moins de $h$ coefficients positifs et considérons-en une qui en a $h>n$. Les Q11–Q12 fournissent la première étape
$$
A=\lambda_0 M_\sigma+(1-\lambda_0)A_0.
$$
Comme $h(A_0)<h$, la récurrence donne une écriture de $A_0$ en matrices de permutation $M_k$, de poids $\mu_k>0$ et de somme des poids égale à $1$. En substituant, on trouve
$$
A=\lambda_0M_\sigma+\sum_{k=1}^s(1-\lambda_0)\mu_k M_k.
$$
Chaque nouveau poids est strictement positif. Leur somme, premier terme inclus, vaut
$$
\lambda_0+(1-\lambda_0)\sum_{k=1}^s\mu_k=1.
$$
Cela achève la récurrence. **$B_n$ est l’enveloppe convexe de $P_n$** : l’inclusion inverse résulte de la convexité de $B_n$ et de Q7.

> [!METHODE]
> La preuve donne un procédé fini, sans argument de convergence : tant que la matrice restante n’est pas de permutation, au moins un coefficient positif disparaît. Il y a au plus $h(A)-n$ étapes de soustraction.

### Q14
> [!INDICATION]
> Distinguer deux faits : l’existence d’une plus petite valeur sur un ensemble fini et l’effet d’une moyenne pondérée sur une minoration.

#### Solution

Le nombre de matrices de permutation est $n!$. Comme il y en a au moins une, l’ensemble de leurs images par $\varphi$ est une partie finie non vide de $\mathbb R$. Son infimum est un minimum, noté $m$, réalisé en une matrice $M_*$.

Soit à présent $H\in B_n$. Écrivons sa décomposition de Q13, de matrices $M_k$ et de poids $\lambda_k$. Par linéarité,
$$
\begin{aligned}
\varphi(H)&=\sum_k\lambda_k\varphi(M_k)\\
&\ge \sum_k\lambda_k m\\
&=m.
\end{aligned}
$$
Or $M_*$ est aussi un élément de $B_n$. La borne est donc atteinte dans les deux ensembles :
$$\boxed{\min_{H\in B_n}\varphi(H)=\min_{M\in P_n}\varphi(M).}$$

> [!PIEGE]
> On a prouvé qu’**au moins un** minimiseur est une matrice de permutation, non que tous le sont. Pour la forme linéaire nulle, toute matrice bistochastique minimise.

## Partie C — Inégalité de Hoffman-Wielandt

La norme de l’énoncé est celle de Frobenius : son carré est la somme des carrés de **tous** les coefficients. Le théorème spectral fournira deux bases orthonormées, l’une pour $A$, l’autre pour $B$. Le point important est de ne pas les supposer identiques.

### Q15
> [!INDICATION]
> Travailler sur le carré de la norme. Après transposition du produit, quels facteurs orthogonaux se simplifient directement, et lesquels nécessitent de déplacer un facteur dans la trace ?

#### Solution

Pour toute matrice réelle $H$, la définition du produit scalaire donne $\|H\|^2=\operatorname{tr}(H^{\mathsf T}H)$. En l’appliquant au produit de la question, on obtient
$$
\begin{aligned}
\|PAQ\|^2
&=\operatorname{tr}(Q^{\mathsf T}A^{\mathsf T}P^{\mathsf T}PAQ)\\
&=\operatorname{tr}(Q^{\mathsf T}A^{\mathsf T}AQ)\\
&=\operatorname{tr}(A^{\mathsf T}AQQ^{\mathsf T})\\
&=\operatorname{tr}(A^{\mathsf T}A).
\end{aligned}
$$
À la deuxième ligne, on a utilisé $P^{\mathsf T}P=I_n$. À la troisième, on a déplacé le premier facteur en dernière position par cyclicité de la trace, avant d’utiliser $QQ^{\mathsf T}=I_n$. En prenant les racines carrées,
$$\boxed{\|PAQ\|=\|A\|.}$$

### Q16
> [!INDICATION]
> Écrire une diagonalisation orthogonale pour chacune des deux matrices. Multiplier la différence à gauche et à droite de façon à exploiter, pour chaque terme, la base qui lui convient.

#### Solution

Soient $U$ une matrice dont les colonnes forment une base orthonormée de vecteurs propres de $A$, et $V$ son analogue pour $B$. Leur existence résulte de la symétrie réelle. Les matrices diagonales des valeurs propres vérifient
$$
\begin{aligned}
U^{\mathsf T}A&=D_AU^{\mathsf T},\\
BV&=VD_B.
\end{aligned}
$$
Ces deux égalités suggèrent de calculer la matrice $U^{\mathsf T}(A-B)V$, plutôt que de conjuguer $A-B$ par un unique changement de base. En posant $P=U^{\mathsf T}V$, il vient
$$
\begin{aligned}
U^{\mathsf T}(A-B)V
&=D_A U^{\mathsf T}V-U^{\mathsf T}V D_B\\
&=D_A P-P D_B.
\end{aligned}
$$
La matrice $P$ est orthogonale comme produit de matrices orthogonales. Par Q15, la multiplication de $A-B$ à gauche par $U^{\mathsf T}$ et à droite par $V$ ne change pas sa norme. Donc
$$\boxed{\|A-B\|^2=\|D_AP-PD_B\|^2.}$$

> [!PIEGE]
> Le théorème spectral s’applique à chaque matrice séparément. Il ne dit pas qu’une même base diagonalise deux matrices symétriques quelconques. C’est précisément l’écart entre les bases qui explique la présence de $P$.

### Q17
> [!INDICATION]
> Écrire la norme d’une ligne puis d’une colonne de $P$. Pour la formule de coût, comparer la multiplication par une matrice diagonale à gauche et à droite.

#### Solution

Comme $P$ est orthogonale, $PP^{\mathsf T}$ et $P^{\mathsf T}P$ sont toutes deux égales à l’identité. Leurs coefficients diagonaux fournissent respectivement
$$
\begin{aligned}
\sum_{j=1}^n P_{ij}^2&=1 &&\text{pour chaque ligne }i,\\
\sum_{i=1}^n P_{ij}^2&=1 &&\text{pour chaque colonne }j.
\end{aligned}
$$
Avec $R_{ij}=P_{ij}^2$, ce sont exactement les conditions de somme de $B_n$, et les coefficients de $R$ sont positifs ou nuls. **La matrice $R$ est bistochastique.**

Numérotons les valeurs propres, avec leurs multiplicités, comme dans les matrices diagonales. Dans le produit $D_A P$, la ligne $i$ est multipliée par $\lambda_i(A)$. Dans $P D_B$, la colonne $j$ est multipliée par $\lambda_j(B)$. Par soustraction,
$$
(D_A P-PD_B)_{ij}=(\lambda_i(A)-\lambda_j(B))P_{ij}.
$$
En prenant le carré de la norme de Frobenius et en utilisant Q16, on obtient
$$\boxed{\|A-B\|^2=\sum_{i,j=1}^n R_{ij}|\lambda_i(A)-\lambda_j(B)|^2.}$$

> [!PIEGE]
> $R$ est obtenue par élévation au carré **coefficient par coefficient**. Le produit matriciel $P^2$ ne répond pas à la question.

### Q18
> [!INDICATION]
> Dans la somme de Q17, garder les écarts de valeurs propres fixés et laisser varier la matrice de poids. Que devient l’expression si cette matrice est une matrice de permutation ?

#### Solution

Posons $c_{ij}=|\lambda_i(A)-\lambda_j(B)|^2$. La fonction de la matrice $H$ définie par
$$
\varphi(H)=\sum_{i,j=1}^n H_{ij}c_{ij}
$$
est linéaire : les $c_{ij}$ ne dépendent pas de $H$. Q17 exprime la valeur $\|A-B\|^2$ sous la forme $\varphi(R)$, pour un élément particulier de $B_n$. Elle est au moins égale au minimum de $\varphi$ sur tout $B_n$.

Par Q14, il suffit d’évaluer la forme sur les permutations pour obtenir ce minimum. Dans chaque colonne $j$, une seule case contribue, d’où
$$
\varphi(M_\sigma)=\sum_{j=1}^n c_{\sigma(j),j}.
$$
Cela prouve l’**inégalité de Hoffman-Wielandt** demandée :
$$\boxed{\min_{\sigma\in\mathfrak S_n}\sum_{j=1}^n|\lambda_{\sigma(j)}(A)-\lambda_j(B)|^2\le \|A-B\|^2.}$$

> [!METHODE]
> Pour minorer une valeur obtenue en un point $R$, on peut minimiser sur un ensemble plus grand contenant ce point. Il n’est pas nécessaire de savoir quelles matrices bistochastiques peuvent s’écrire comme les carrés coefficient par coefficient d’une matrice orthogonale.

### Q19
> [!INDICATION]
> Pour deux variables de lois fixées, organiser les probabilités conjointes en un tableau. Que donnent les sommes marginales ? Si une valeur figure plusieurs fois dans une liste, distinguer sa masse totale de celle d’une occurrence.

> [!INDICATION]
> Pour comparer deux permutations, commencer par deux petites listes de longueur deux. Calculer la différence entre le coût de l’appariement croisé et celui de l’appariement dans le même ordre.

> [!INDICATION]
> Une borne inférieure pour tous les couples ne suffit pas. Chercher à réaliser l’appariement choisi à l’aide d’un seul indice aléatoire et préciser sur quel espace on peut le faire.

#### Solution

**1. Préciser les lois.** La formule demandée donne le même poids à chaque *indice*. On considère donc les lois empiriques : si $u$ apparaît $m(u)$ fois parmi les $a_i$, sa probabilité est $m(u)/n$. De même, on note $\ell(v)$ la multiplicité de $v$ parmi les $b_j$. Pour l’atteinte de l’infimum, on travaillera sur un espace portant un indice uniforme sur $\{1,\ldots,n\}$, ou, de manière équivalente pour le calcul du minimum, on autorisera toutes les lois conjointes de ces marginales. La question de l’espace fixé est examinée ci-dessous.

**2. Obtenir une minoration valable pour tout couple.** Soient $X,Y$ de lois respectives $P_1,P_2$. Posons $\gamma(u,v)=\mathbb P(X=u,Y=v)$. Si les valeurs de chaque liste étaient distinctes, le tableau des $\gamma(a_i,b_j)$ aurait des sommes de lignes et de colonnes égales à $1/n$. En présence de répétitions, on répartit la masse $\gamma(u,v)$ à parts égales entre les $m(u)\ell(v)$ cases qui représentent la même paire de valeurs. Après multiplication par $n$, cela donne le tableau
$$
H_{ij}=\frac{n\,\gamma(a_i,b_j)}{m(a_i)\ell(b_j)}.
$$
Il s’agit d’un calcul sur des nombres, qui ne demande pas de partager les événements de l’espace probabilisé. Pour une ligne, en sommant sur les valeurs *distinctes* $v$ à la deuxième étape, on trouve
$$
\begin{aligned}
\sum_{j=1}^n H_{ij}
&=\frac{n}{m(a_i)}\sum_v\gamma(a_i,v)\\
&=\frac{n}{m(a_i)}\mathbb P(X=a_i)\\
&=1.
\end{aligned}
$$
Le calcul en colonne utilise la marginale de $Y$ et donne aussi $1$. Donc $H\in B_n$. De plus, toutes les cases associées à $(u,v)$ portent le même coût $|u-v|^2$. En les regroupant, puis en appliquant Q14 à la forme linéaire de coefficients $|a_i-b_j|^2$, on obtient
$$
\begin{aligned}
n\,\mathbb E(|X-Y|^2)
&=\sum_{i,j=1}^n H_{ij}|a_i-b_j|^2\\
&\ge \min_{\sigma\in\mathfrak S_n}\sum_{j=1}^n|a_{\sigma(j)}-b_j|^2.
\end{aligned}
$$

**3. Identifier le meilleur appariement.** Rangeons les $b$ par ordre croissant. Pour $x\le x'$ et $y\le y'$, développons les quatre carrés :
$$
(x-y')^2+(x'-y)^2-(x-y)^2-(x'-y')^2
=2(x'-x)(y'-y).
$$
Le membre de droite est positif ou nul. Si deux termes voisins de la liste des $a$ affectés aux $b$ sont dans l’ordre décroissant strict, leur échange supprime donc une inversion sans augmenter la somme des coûts. En répétant ces échanges, on trie la liste des $a$. L’appariement par rang a ainsi un coût au plus égal à celui de toute permutation initiale. Puisqu’il est lui-même une permutation des indices, **son coût est le minimum**. Des égalités entre valeurs ne gênent pas cette preuve.

**4. Réaliser le coût, puis revenir aux matrices.** Pour $K$ uniforme sur les indices, choisissons $X=a_{(K)}$ et $Y=b_{(K)}$. Ces variables ont les bonnes lois, même avec répétitions, et le couple prend les paires de rangs correspondants, avec un poids $1/n$ par rang. Son coût atteint la borne que l’on vient d’établir. Ainsi
$$\boxed{d_2(P_1,P_2)=\frac1n\sum_{i=1}^n|a_{(i)}-b_{(i)}|^2.}$$
En particulier, si les listes sont les spectres de $A$ et de $B$, le minimum de Q18 est exactement $n\,d_2(P_1,P_2)$. On en déduit
$$\boxed{n\,d_2(P_1,P_2)\le \|A-B\|^2.}$$
Il n’y a pas de racine carrée dans ces formules : $d_2$ est défini dans l’énoncé comme un **coût quadratique**.

> [!PIEGE]
> Un espace probabilisé fixé arbitrairement peut ne pas réaliser le couplage par rang, même si les deux lois empiriques y existent séparément. Prenons deux atomes de masses $2/3$ et $1/3$, et les listes $(0,0,1)$ et $(0,1,1)$. Sur le gros atome, $X$ vaut nécessairement $0$ et $Y$ nécessairement $1$ ; sur le petit, c’est l’inverse. Le coût est donc $1$, alors que le couplage par rang donnerait $1/3$. L’hypothèse de réalisation, ou le passage aux lois conjointes sans restriction d’espace, est bien utile. Autre distinction : sur un espace suffisamment riche, les lois uniformes sur les seuls **supports distincts** de ces listes seraient identiques et auraient un coût minimal nul. Il faut donc bien compter les multiplicités pour l’application aux spectres.

## Bilan

Trois méthodes se dégagent du problème :

- **Étudier des puissances en séparant les espaces propres.** Pour la marche sur le cycle impair, la composante constante est conservée et toutes les autres s’éteignent. La projection du vecteur initial donne la bonne normalisation de la loi limite.
- **Exploiter les contraintes de ligne et de colonne.** Sur un cycle, une perturbation à signes alternés conserve les sommes et teste l’extrémalité. Sur un chemin positif au sens du sujet, la soustraction d’un multiple de matrice de permutation crée un zéro et fait avancer une récurrence finie.
- **Passer d’une norme à un problème d’appariement.** Les carrés des coefficients du changement de bases propres fournissent les poids bistochastiques. La linéarité ramène à une permutation ; le calcul à quatre carrés de Q19 montre ensuite pourquoi il faut comparer les spectres triés dans le même ordre.

Un bon exercice de reprise consiste à refaire Q16–Q19 en distinguant, à chaque étape, ce qui donne une **égalité**, ce qui donne seulement une **minoration**, et ce qui prouve que cette minoration est **atteinte**.

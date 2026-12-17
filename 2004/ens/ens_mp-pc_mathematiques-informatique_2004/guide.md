# ENS MP-PC — Mathématiques-informatique 2004 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures est commune aux ENS de Paris, Lyon et Cachan en MP (groupe I), et aux ENS de Paris et Lyon en PC (groupe I). Ses 23 questions relient l'orthogonalisation de Gram–Schmidt, l'homologie des complexes simpliciaux et le nombre de questions nécessaires à un algorithme de reconnaissance.

Les cinq parties passent du calcul du rang à la définition des nombres de Betti, puis à leur calcul et à leur invariance par contraction. Les deux dernières parties établissent les inégalités de Morse discrètes et les appliquent à l'évasivité.

**Difficulté et gestion du temps.** Les deux premières parties mobilisent le produit scalaire et le théorème du rang. Les parties 3 et 4 demandent ensuite de suivre les dimensions et les appariements avec précision. La partie 5 introduit un ordre sur des listes de rangs pour prouver l'acyclicité. Il est possible d'avancer sur les questions de calcul (Q1.1–Q1.6, Q2.4 et Q3.1–Q3.2), puis de consacrer du temps aux preuves globales de Q4.3 et Q5.4. Entre les deux, Q3.3 et Q4.1 donnent les outils qui relient les résultats numériques à la combinatoire.

## Partie 1 — Quelques calculs matriciels

Le fil conducteur est l'orthogonalisation de Gram–Schmidt. On conserve l'espace engendré par les colonnes tout en passant à une famille dont le rang se lit par un comptage. **Rappel de cours.** Pour $u$ non nul, le projeté de $v$ sur la droite portée par $u$ est $(u\cdot v)u/|u|^2$. Pour des directions orthogonales, le projeté sur leur somme est la somme des projetés sur chaque direction.

### Q1.1

> [!INDICATION]
> Tester le produit scalaire de $v'$ avec une direction fixée. L'orthogonalité doit éliminer presque tous les termes.

> [!INDICATION]
> Pour comparer les espaces engendrés, écrire la différence des deux derniers générateurs.

#### Solution

Soit $J$ l'ensemble des indices $j$ compris entre $1$ et $k-1$ tels que $v_j\ne 0$. Pour $i\in J$, l'orthogonalité deux à deux donne

$$
v_i\cdot v' = v_i\cdot v-\frac{v_i\cdot v}{|v_i|^2}|v_i|^2.
$$

Ainsi $v_i\cdot v'=0$, ce qui vaut aussi si $v_i=0$. **Le vecteur $v'$ est orthogonal à toutes les colonnes précédentes.**

La différence $v-v'$ appartient à $\operatorname{Vect}(v_1,\ldots,v_{k-1})$. On obtient les deux inclusions en écrivant successivement $v'$ en fonction de $v$ et $v$ en fonction de $v'$, d'où

$$
\boxed{\operatorname{Vect}(v_1,\ldots,v_{k-1},v')=\operatorname{Vect}(v_1,\ldots,v_{k-1},v)}.
$$

Le calcul est celui du reste après projection. Pour comprendre la deuxième conclusion, poser $U=\operatorname{Vect}(v_1,\ldots,v_{k-1})$. De $v'\in U+\mathbb Rv$, on tire l'une des inclusions. De $v\in U+\mathbb Rv'$, on tire la réciproque. En particulier, si $v$ est déjà dans $U$, son reste est nul. La construction s'applique donc aussi à une famille liée.

> [!PIEGE]
> Une direction de norme non nulle peut avoir n'importe quelle longueur. La division par son carré de norme est indispensable tant que la direction n'a pas été normalisée.

### Q1.2

> [!INDICATION]
> Traduire les accumulateurs $s$ et $x$ en produit scalaire et en norme. Distinguer la colonne d'entrée de la colonne courante.

> [!INDICATION]
> Prendre le produit scalaire de la colonne $j$ avec chacune des corrections effectuées aux itérations précédentes.

#### Solution

À l'itération $j$, désignons par $w$ la colonne $k$ dans son état courant. Les lignes 3 à 5 calculent le produit scalaire $s=v_j\cdot w$ et le carré de norme $x=|v_j|^2$.

Lorsque $x\ne 0$, la colonne est remplacée par $w-\frac{s}{x}v_j$. La différence $w-v_k$ est une combinaison des colonnes précédemment traitées, toutes orthogonales à $v_j$. Par conséquent $v_j\cdot w=v_j\cdot v_k$.

En notant $J$ l'ensemble des indices des colonnes non nulles parmi les $k-1$ premières, la seule colonne modifiée, la colonne $k$, devient

$$
\boxed{v_k'=v_k-\sum_{j\in J}\frac{v_j\cdot v_k}{|v_j|^2}v_j}.
$$

C'est la composante de $v_k$ orthogonale à l'espace engendré par les colonnes précédentes.

Plus précisément, juste avant l'itération $j$, les termes soustraits concernent des indices strictement inférieurs à $j$. Ils sont donc orthogonaux à $v_j$. Cela justifie l'emploi du coefficient calculé sur la valeur courante dans le programme. Si la colonne $j$ est nulle, le test sur $x$ évite une division par zéro.

### Q1.3

> [!INDICATION]
> Suivre l'état des premières colonnes juste avant un appel à $\mathrm{GS1}$. À part, suivre l'espace engendré par le tableau entier.

> [!INDICATION]
> Compter les passages dans la boucle en $i$ pour un appel donné, puis sommer selon l'indice de la colonne traitée.

#### Solution

Avant l'appel d'indice $k$, les $k-1$ premières colonnes sont deux à deux orthogonales. L'invariant est vrai pour $k=1$ et se propage par les questions 1.1 et 1.2. Chaque appel conserve l'espace engendré par les colonnes, puisque la colonne modifiée diffère de sa valeur d'entrée par une combinaison de colonnes laissées intactes. **En sortie, les $n$ colonnes sont deux à deux orthogonales et engendrent l'espace initial.**

Pour $m,n\ge 1$, chaque itération de la boucle en $j$ dans $\mathrm{GS1}$ coûte $O(m)$ opérations. Le coût de l'appel d'indice $k$ est donc majoré par une constante fois $m(k-1)+1$.

Sur les $n$ appels, on somme les $k-1$, dont la somme vaut $n(n-1)/2$. Le coût total de $\mathrm{GS}$ est **$O(mn^2)$**.

Pour vérifier la conservation de l'espace global à une étape, écrire l'ancienne colonne $k$ comme somme de la nouvelle et de la combinaison retranchée. La boucle ne touche qu'à cette colonne, de sorte que les deux tableaux ont le même espace engendré.

> [!METHODE]
> Dans une preuve de boucle en place, distinguer une propriété du préfixe déjà traité et un invariant sur le tableau entier. Ici, le préfixe gagne l'orthogonalité et le tableau garde son espace engendré.

### Q1.4

> [!INDICATION]
> Après l'orthogonalisation, utiliser le produit scalaire pour reconnaître une famille libre parmi les colonnes. Relier ensuite le rang à la dimension cherchée.

#### Solution

On applique $\mathrm{GS}$ à $A$ et on compte le nombre $r$ de colonnes non nulles du résultat. Ces colonnes orthogonales sont libres et engendrent l'image de la matrice d'entrée. Le théorème du rang donne

$$
\boxed{\dim\ker A=n-r}.
$$

Le comptage coûte $O(mn)$, donc le coût total est **$O(mn^2)$**.

Pour justifier la liberté, prendre le produit scalaire d'une combinaison nulle avec l'une des colonnes non nulles. Son coefficient multiplié par le carré de sa norme est nul, donc ce coefficient est nul. Le comptage peut s'effectuer directement en parcourant les entrées de chaque colonne.

### Q1.5

> [!INDICATION]
> Transposer dans le produit scalaire. Caractériser les vecteurs du noyau de la transposée par leur orthogonalité à un sous-espace associé à $A$.

#### Solution

Pour tout $y\in\mathbb R^m$, $A^{\mathsf t}y=0$ équivaut à l'annulation de $y\cdot Ax$ pour tout $x\in\mathbb R^n$. Par conséquent

$$
\ker A^{\mathsf t}=(\operatorname{Im}A)^\perp.
$$

On forme la transposée en $O(mn)$ opérations et on applique la question 1.4 à cette matrice à $n$ lignes et $m$ colonnes pour obtenir $d=\dim\ker A^{\mathsf t}$ en $O(m^2n)$. Il vient

$$
\boxed{\dim\ker A=n-m+d}.
$$

Le coût total est **$O(m^2n)$**.

Le nombre $d$ mesure la codimension de l'image dans l'espace d'arrivée de dimension $m$. On récupère donc le rang comme $m-d$, puis on soustrait ce rang à la dimension $n$ de l'espace de départ.

> [!PIEGE]
> Le passage à la transposée préserve le rang. Le nombre de colonnes peut changer, ce qui modifie le calcul de la dimension du noyau.

### Q1.6

> [!INDICATION]
> Quel paramètre intervient au carré dans le coût de Gram–Schmidt ? Choisir l'orientation du tableau en conséquence.

#### Solution

Dans l'algorithme `DimKer(A, m, n)`, on retourne $n$ si l'une des dimensions est nulle. Sinon, si $n\le m$, on applique l'algorithme de la Q1.4 à $A$. Si $m<n$, on applique celui de la Q1.5. Pour des dimensions positives, le coût est

$$
\boxed{O\bigl(\min(m,n)^2\max(m,n)\bigr)}.
$$

Si $n\le m$, le terme de coût est $mn^2$. Si $m<n$, il est $nm^2$. Les deux branches font donc jouer le même rôle à la petite dimension. Cette décision peut se prendre sur les dimensions, avant de lire les coefficients ou de construire la transposée.

## Partie 2 — Complexes simpliciaux et homologie

Un triangle plein et ses trois arêtes forment des objets différents pour l'opérateur bord. Une chaîne est un vecteur dont chaque coordonnée pondère un simplexe de dimension donnée. **Rappel de cours.** Un sous-espace $B$ d'un espace euclidien $Z$ admet un supplémentaire orthogonal dans $Z$, de dimension $\dim Z-\dim B$. On applique ce résultat aux cycles et aux bords.

### Q2.1

> [!INDICATION]
> Écrire la liste ordonnée des sommets après une première suppression et suivre l'indice du sommet que l'on veut encore retirer.

#### Solution

Soit $\alpha=\{x_0,\ldots,x_p\}$, avec $x_0<\cdots<x_p$. Comme $i<j$, retirer d'abord $x_j$ laisse $x_i$ à la position $i$.

Retirer d'abord $x_i$ déplace $x_j$ à la position $j-1$.

Les deux compositions donnent donc $\alpha\setminus\{x_i,x_j\}$, d'où

$$
\boxed{\partial_{p-1}^{i}\partial_p^{j}\alpha=\partial_{p-1}^{j-1}\partial_p^{i}\alpha}.
$$

Pour $p=1$, l'identité est une égalité d'ensembles dont la valeur commune est l'ensemble vide.

Le décalage porte sur $x_j$ lorsqu'un sommet situé avant lui a déjà disparu. Par exemple, dans une liste à quatre sommets, retirer le sommet d'indice $1$ fait passer celui d'indice $3$ à l'indice $2$. Cette règle explique pourquoi les deux compositions écrites avec les mêmes indices bruts donneraient en général des faces différentes.

### Q2.2

> [!INDICATION]
> Développer la composition sur un vecteur de base. Grouper les termes qui retirent la même paire de sommets.

> [!INDICATION]
> Utiliser la renumérotation de la question 2.1 pour comparer les deux signes d'une même paire.

#### Solution

Si $p=1$, la composition est nulle puisque $d_0=0$. Posons $I_q=\{0,\ldots,q\}$. Pour $p\ge 2$, le calcul sur un vecteur de base donne

$$
d_{p-1}d_p(\widehat\alpha)=\sum_{j\in I_p}\sum_{i\in I_{p-1}}(-1)^{i+j}\widehat{\partial_{p-1}^{i}\partial_p^{j}\alpha}.
$$

Chaque couple d'indices $(i,j)$ avec $i<j$ s'apparie bijectivement avec le couple $(j-1,i)$, dont le premier indice est supérieur ou égal au second. D'après la question 2.1, les deux termes portent sur la même face et leurs exposants $i+j$ et $j-1+i$ ont des parités opposées. La somme s'annule. Par linéarité, **$d_{p-1}\circ d_p$ est l'application nulle**, donc

$$
\boxed{\operatorname{Im}d_p\subseteq\ker d_{p-1}}.
$$

Pour voir que toutes les contributions sont traitées, le couple transformé $(i',j')=(j-1,i)$ satisfait $i'\ge j'$. La transformation inverse envoie un tel couple sur $(j',i'+1)$. Chaque face obtenue par deux suppressions reçoit ainsi une contribution dans chaque ordre.

> [!METHODE]
> Sur un triangle ordonné, tracer les signes des trois arêtes puis les deux extrémités de chacune. Chaque sommet apparaît deux fois avec des signes opposés. L'appariement d'indices formalise le même mécanisme en dimension quelconque.

### Q2.3

> [!INDICATION]
> Exprimer chaque dimension à partir de la décomposition orthogonale ou du théorème du rang, puis former la somme alternée.

> [!INDICATION]
> Examiner la contribution d'un même rang aux degrés voisins. Traiter l'extrémité en degré zéro.

#### Solution

Posons $r_p=\operatorname{rg}d_p$. Par décomposition orthogonale de $Z_p$, on a

$$
\beta_p=\dim Z_p-r_{p+1}.
$$

Le théorème du rang appliqué à $d_p$ donne alors

$$
\operatorname{card}K_p=\beta_p+r_p+r_{p+1}.
$$

Les sommes sont finies, puisque $K$ est fini. Dans la somme alternée, le terme en $r_0$ est nul et chaque $r_p$ pour $p\ge 1$ intervient deux fois avec des signes opposés. On obtient

$$
\boxed{\chi(K)=\sum_{p\ge 0}(-1)^p\beta_p}.
$$

Chaque degré $p$ fournit une décomposition numérique en trois termes. Le rang entrant $r_{p+1}$ compte les bords dans $C_p$. Le rang sortant $r_p$ compte ce qui disparaît lorsqu'on passe des chaînes aux cycles. Le terme intermédiaire $\beta_p$ compte les directions de cycles orthogonales aux bords.

Dans la somme alternée, un rang sortant en degré $p$ réapparaît comme rang entrant en degré $p-1$, avec l'autre signe.

### Q2.4

> [!INDICATION]
> Lister les simplexes de chaque dimension du complexe de gauche. Écrire le bord d'une arête orientée du plus petit sommet au plus grand.

> [!INDICATION]
> Calculer le rang de la matrice du bord et appliquer la relation de dimensions établie à la question 2.3.

#### Solution

Dans les bases ordonnées par $u,v,w$ et par les arêtes $uv,uw,vw$, la matrice de $d_1$ est

$$
[d_1]=\begin{pmatrix}-1&-1&0\\1&0&-1\\0&1&1\end{pmatrix}.
$$

Ses deux premières colonnes sont indépendantes et la troisième est la deuxième moins la première. Ainsi $\operatorname{rg}d_1=2$. Le complexe ne contient aucun simplexe de dimension supérieure ou égale à $2$, donc $d_2$ est nul. Avec $d_0=0$, on obtient

$$
\boxed{\beta_0=1}.
$$

$$
\boxed{\beta_1=1}.
$$

Pour tout $p\ge 2$, on a

$$
\boxed{\beta_p=0}.
$$

Les trois sommets et les trois arêtes contribuent avec des signes opposés. Ainsi

$$
\boxed{\chi(K)=0}.
$$

Une chaîne d'arêtes qui engendre le noyau de $d_1$ est

$$
\widehat{uv}-\widehat{uw}+\widehat{vw}.
$$

Son bord s'annule sommet par sommet. Elle représente une direction d'homologie puisque l'espace des bords de dimension $1$ est nul. En dimension $0$, $\widehat u+\widehat v+\widehat w$ engendre l'orthogonal de l'image de $d_1$.

> [!PIEGE]
> Les trois arêtes du contour appartiennent à $K$. Le triangle plein serait un élément supplémentaire de $K_2$, dont le bord aurait précisément les signes de la chaîne ci-dessus.

## Partie 3 — Calcul des nombres de Betti

On ramène d'abord le calcul de l'homologie à un calcul de noyau, puis on étudie l'effet d'une opération qui ajoute ou retire des simplexes. Le **théorème du rang** transforme une variation de dimension ou de rang en une variation du nombre de Betti. Pour la dernière question, une suite de contractions bien choisie ramène le dessin à un complexe déjà étudié.

### Q3.1

> [!INDICATION]
> Traduire séparément les conditions « être un cycle » et « être orthogonal à tous les bords ». Pour la seconde, faire passer l'opérateur de bord d'un membre du produit scalaire à l'autre.

#### Solution

Dans les bases canoniques orthonormées, un vecteur $x$ de $C_p$ est orthogonal à $B_p=\operatorname{Im}d_{p+1}$ si et seulement si $d_{p+1}^{t}x=0$. En effet, pour tout $y\in C_{p+1}$, on a

$$
\langle x,d_{p+1}y\rangle=\langle d_{p+1}^{t}x,y\rangle
$$

L'orthogonal de $B_p$ dans $Z_p$ est donc l'intersection des noyaux de $d_{p+1}^{t}$ et de $d_p$.

$$
\boxed{H_p=\ker\begin{pmatrix}d_{p+1}^{t}\\d_p\end{pmatrix}}
$$

### Q3.2

> [!INDICATION]
> Déterminer les dimensions des deux blocs avant de construire le tableau. Dans le bord d'un simplexe de numéro $j$, repérer quels coefficients sont imposés par la donnée `face`.

> [!INDICATION]
> Pour remplir directement le tableau, se demander quel indice devient l'indice de colonne après transposition. Pour majorer le coût du remplissage, exploiter le fait que les faces directes d'un simplexe sont distinctes.

#### Solution

Posons $c[q]=0$ hors de $[0,n]$. Écrivons $r=c[p-1]$ et $s=c[p+1]$. Traitons le cas $p\le n$.

La matrice de Q3.1 a alors $t=c[p]$ colonnes et $m=r+s$ lignes.

Pour $p\ge1$, la colonne $j$ de $d_p$ contient le coefficient $(-1)^i$ à la ligne $\mathrm{face}[p,j,i]$.

En haut de $A$, la transposition échange le numéro du simplexe de dimension $p+1$ et celui de sa face directe. En bas, les lignes de $d_p$ sont décalées de $s$.

```text
Betti(n, c, face, p)
  si p > n alors retourner 0
  t := c[p]
  si t = 0 alors retourner 0

  r := 0
  s := 0
  si p > 0 alors r := c[p - 1]
  si p < n alors s := c[p + 1]
  m := r + s
  si m = 0 alors retourner t

  créer le tableau A de m lignes et t colonnes
  pour i de 1 à m faire
    pour j de 1 à t faire
      A[i, j] := 0

  pour j de 1 à s faire
    signe := 1
    pour i de 0 à p + 1 faire
      A[j, face[p + 1, j, i]] := signe
      signe := -signe

  si p > 0 alors
    pour j de 1 à t faire
      signe := 1
      pour i de 0 à p faire
        A[s + face[p, j, i], j] := signe
        signe := -signe

  retourner DimKer(A, m, t)
```

Les faces directes d'un simplexe sont distinctes. Le premier remplissage effectue au plus $st$ écritures et le second au plus $rt$. Avec la mise à zéro, la construction coûte donc $O(mt)$ dans le cas $m,t\ge 1$. L'algorithme `DimKer` de Q1.6 domine ce coût. Notons $T$ le nombre total d'opérations élémentaires.

$$
\boxed{T\in O\bigl(1+mt\min(m,t)\bigr)}
$$

Le terme constant couvre les retours immédiats. L'exactitude découle de $\beta_p=\dim\ker A$.

> [!METHODE]
> Quand une matrice décrit une application linéaire, sa colonne $j$ est l'image du $j$-ième vecteur de base. Ici, il suffit donc de parcourir une fois les faces de chaque simplexe pour placer les coefficients. Pour le triangle de sommets $b,c,d$, prendre ses faces directes dans l'ordre donné par le tableau. Les trois arêtes sont numérotées 4, 3 et 2. Dans le bloc transposé, ces numéros désignent les colonnes de la ligne du triangle, avec les signes $+,-,+$.

> [!PIEGE]
> Pour $p=0$, le bord inférieur n'apporte aucune ligne puisque $C_{-1}=0$. Au degré maximal, c'est le bloc du haut qui est vide. Si les deux blocs sont vides, la matrice représente l'application nulle sur un espace de dimension $t$. Chaque vecteur de cet espace appartient à son noyau.

### Q3.3

> [!INDICATION]
> Utiliser le théorème du rang pour exprimer $\beta_q$ à l'aide de la taille de $C_q$ et des rangs des deux opérateurs de bord voisins.

> [!INDICATION]
> Se demander comment le rang d'une matrice réagit à l'ajout d'une colonne. Pour le degré supérieur, examiner si un ancien simplexe peut avoir $\gamma$ pour face.

#### Solution

Les faces propres non vides de $\gamma$ sont dans $K$. Posons $p=\dim\gamma$ et $r_q=\operatorname{rg}d_q$. Le théorème du rang et la décomposition orthogonale de $Z_q$ donnent

$$
\beta_q=\dim C_q-r_q-r_{q+1}
$$

Seul $C_p$ gagne une dimension. Aucun ancien simplexe ne peut avoir pour face $\gamma$. Les images par $d'_{p+1}$ restent donc dans $C_p$, et le rang est celui de $d_{p+1}$.

Les opérateurs de degrés autres que $p$ et $p+1$ restent identiques. En degré $p$, on ajoute à l'image de $d_p$ le vecteur $d'_p(\widehat\gamma)$.

- Si $\gamma$ crée un cycle au sens de l'énoncé, ce vecteur appartient déjà à $\operatorname{Im}d_p$. Tous les rangs restent constants. **Seul $\beta_p$ augmente de $1$.**
- Sinon, le rang de $d_p$ gagne une unité. Ce cas impose $p\ge 1$, car $d'_0$ est nul. En degré $p$, le gain de dimension est compensé par celui du rang. **Seul $\beta_{p-1}$ diminue de $1$.**

On peut aussi voir directement le nouveau cycle dans le premier cas. Choisissons $u\in C_p$ tel que $d_pu=d'_p(\widehat\gamma)$. Alors la chaîne $\widehat\gamma-u$ est un cycle. Sa coordonnée en $\widehat\gamma$ vaut $1$, tandis que cette coordonnée est nulle pour les anciens cycles et pour les bords de $K'$.

Dans le second cas, $d'_p(\widehat\gamma)$ est un cycle de degré $p-1$ par Q2.2. L'adjonction de $\gamma$ le fait devenir un bord.

> [!PIEGE]
> L'expression « crée un cycle » désigne le premier cas de l'énoncé. Le **cycle nouveau est de degré $p$**. Le degré $p-1$ est celui du bord de $\gamma$.

### Q3.4

> [!INDICATION]
> Reconstituer $K'$ par les deux ajouts successifs permis par la condition de stabilité par passage aux faces. Suivre les coefficients du bord de $\beta$.

> [!INDICATION]
> Isoler le terme en $\widehat\alpha$ dans le bord de $\beta$, puis appliquer encore l'opérateur de bord. Pour le second ajout, comparer la coordonnée en $\widehat\alpha$ des vecteurs concernés.

#### Solution

Écrivons $p=\dim\alpha$, de sorte que $\dim\beta=p+1$.

Toute face propre non vide de $\alpha$ appartient à $K$, puisqu'elle appartient à $K'$ et diffère des deux simplexes supprimés. Ainsi $\widetilde K=K\cup\{\alpha\}$ est un complexe.

En revanche, $K\cup\{\beta\}$ contient $\beta$ tout en omettant sa face $\alpha$.

Notons $d'$ le bord de $K'$. Le coefficient de la face directe $\alpha$ dans le bord de $\beta$ est $\varepsilon\in\{-1,1\}$.

Dans la somme ci-dessous, $\eta$ parcourt les autres faces directes de $\beta$, toutes dans $K$.

$$
d'_{p+1}(\widehat\beta)=\varepsilon\widehat\alpha+\sum_\eta\varepsilon_\eta\widehat\eta
$$

Puisque $d'_p\circ d'_{p+1}=0$, on a

$$
d'_p(\widehat\alpha)=-\varepsilon\sum_\eta\varepsilon_\eta d_p(\widehat\eta)
$$

Ainsi $\alpha$ crée un cycle dans $K$. En revanche, l'image du bord de degré $p+1$ de $\widetilde K$ est contenue dans $C_p(K)$.

Le coefficient non nul en $\widehat\alpha$ montre que $\beta$ ne crée pas de cycle dans $\widetilde K$.

Par Q3.3, les deux ajouts successifs augmentent puis diminuent $\beta_p$ de $1$. **$K$ et $K'$ ont les mêmes nombres de Betti.**

> [!METHODE]
> Le coefficient de la face directe dans le bord vaut $\pm1$, donc il permet d'exprimer le bord de cette face avec les bords restants. Cette même coordonnée, dans l'espace des chaînes de degré $p$ au moment du second ajout, permet de détecter une augmentation de rang. C'est la combinaison des deux effets qui rend la contraction possible sans modifier les nombres de Betti.

### Q3.5

> [!INDICATION]
> Commencer par chercher une arête de triangle qui appartient à un seul triangle. Après quelques contractions, repérer les sommets de degré $1$.

> [!INDICATION]
> Comparer ce qu'il reste à la figure de gauche. Calculer aussi la caractéristique d'Euler à partir des nombres de simplexes du complexe initial.

#### Solution

Chaque contraction préserve tous les nombres de Betti par Q3.4. Il en va de même du passage inverse, donc **deux complexes simplement homotopes ont les mêmes nombres de Betti**.

Dans le complexe de droite de la figure 1, contractons les paires de simplexes $(\alpha,\beta)$ dans l'ordre suivant.

| Étape | Face directe $\alpha$ | Simplexe $\beta$ |
|---|---|---|
| 1 | $\{e,f\}$ | $\{d,e,f\}$ |
| 2 | $\{b,d\}$ | $\{b,c,d\}$ |
| 3 | $\{a\}$ | $\{a,b\}$ |
| 4 | $\{g\}$ | $\{e,g\}$ |
| 5 | $\{f\}$ | $\{d,f\}$ |
| 6 | $\{b\}$ | $\{b,c\}$ |

À chaque étape, $\beta$ est le seul simplexe contenant strictement $\alpha$. Le retrait de la paire conserve donc toutes les faces des simplexes restants. On obtient les trois sommets $c,d,e$ et les trois arêtes du triangle non rempli, comme à gauche de la figure 1. Par Q2.4,

$$
\boxed{\beta_0=1}
$$

$$
\boxed{\beta_1=1}
$$

Pour $p\ge 2$, il reste

$$
\boxed{\beta_p=0}
$$

Le complexe initial compte sept sommets, neuf arêtes et deux triangles. Sa caractéristique d'Euler est

$$
\chi(K)=7-9+2
$$

$$
\boxed{\chi(K)=0}
$$

On peut contrôler le résultat sans effectuer de contractions. Pour chaque arête orientée, les coefficients de son bord sont de somme nulle. Pour tout sommet $v\ne a$, un chemin de $a$ à $v$ donne, en additionnant les bords avec le signe de parcours, le vecteur $\widehat v-\widehat a$.

Ces six vecteurs sont libres puisque leur coefficient au sommet $v\ne a$ distingue chacun d'eux. On obtient donc $\operatorname{rg}d_1=6$.

Les deux bords des triangles sont libres grâce aux coordonnées des arêtes $\{b,d\}$ et $\{e,f\}$, chacune présente dans un seul bord. D'où $\operatorname{rg}d_2=2$. Avec les trois dimensions $7$, $9$ et $2$ rappelées ci-dessus, la formule de Q3.3 redonne les nombres de Betti annoncés.

> [!PIEGE]
> Une arête partagée par deux triangles ne peut pas servir de face à supprimer tant que les deux triangles sont présents. Après chaque retrait, vérifier quelle arête de triangle ou quel sommet est devenu libre.

## Partie 4 — Champs de vecteurs discrets

Les appariements portent sur des incidences entre simplexes de dimensions consécutives. Dans le graphe orienté de l'énoncé, une incidence appariée donne une flèche montante et toute autre incidence donne une flèche descendante. Le but est de choisir un ordre dans lequel ces appariements deviennent des contractions et de suivre les simplexes critiques au cours des suppressions.

**Rappel de cours.** Dans un graphe orienté acyclique, la relation « il existe un chemin orienté de longueur positive » est transitive et irréflexive. Sur un ensemble fini de sommets, elle admet un élément minimal. Ici, on applique ce principe à l'ensemble des simplexes de dimension maximale, en tenant compte des chemins qui traversent des dimensions inférieures.

### Q4.1

> [!INDICATION]
> Commencer par utiliser la normalité, puis comparer la dimension de $\alpha$ à celle de son partenaire.

> [!INDICATION]
> Prendre une autre coface directe éventuelle de $\beta$ et suivre les deux incidences qui la relient à $\alpha$. Déterminer le sens de chaque flèche.

#### Solution

Soit $m$ la dimension maximale des simplexes de $K'$. La normalité impose $\beta\in K'$. La flèche appariée monte d'une dimension. Si elle partait de $\alpha$, son partenaire aurait dimension $m+1$, ce qui est impossible dans $K'$.

Ainsi $\beta\triangleright\alpha$ et $\dim\beta=m-1$.

Supposons que $\beta$ ait dans $K'$ une autre coface directe $\gamma$. Comme $\beta$ est déjà apparié avec $\alpha$, cette incidence donne la flèche descendante $\gamma\to\beta$.

La paire fournit la flèche montante $\beta\to\alpha$. On a donc un chemin de longueur deux.

$$
\gamma\to^+\alpha
$$

Or $\gamma$ est elle aussi de dimension $m$. Ce chemin contredit la propriété qui définit $\alpha_{\max}(K')$.

Par maximalité de $m$, il n'existe ni coface de $\beta$ de dimension supérieure à $m$, ni coface stricte de $\alpha$.

Ainsi, parmi les simplexes de $K'$, $\alpha$ est la seule coface stricte de $\beta$.

Toute face non vide d'un simplexe restant est donc encore présente après le retrait de $\alpha$ et $\beta$. En outre, tout simplexe apparié restant conserve son partenaire, puisque l'unique appariement qui rencontre l'ensemble supprimé est la paire supprimée elle-même. **Le complexe $K'\setminus\{\alpha,\beta\}$ est normal.**

> [!METHODE]
> Pour justifier une contraction, repérer une face libre, c'est-à-dire une face qui ne dépend que du simplexe maximal à supprimer. Ici, l'absence d'un chemin depuis une autre coface fournit précisément cette propriété.

### Q4.2

> [!INDICATION]
> Vérifier séparément la stabilité par passage aux faces et la stabilité par appariement.

#### Solution

Puisque $\alpha$ est de dimension maximale, aucun autre simplexe de $K'$ ne la contient. En retirant $\alpha$, on conserve donc la propriété de fermeture par passage aux faces non vides. Comme $\alpha$ est critique, son retrait ne coupe aucune paire. La normalité de $K'$ se transmet à l'ensemble restant. **Le complexe $K'\setminus\{\alpha\}$ est normal.**

### Q4.3

> [!INDICATION]
> Faire une récurrence sur le nombre de simplexes. À chaque étape, choisir le simplexe de dimension maximale distingué par la Q4.1.

> [!INDICATION]
> Comparer les différences $c_p-\beta_p$ avant et après réinsertion. Examiner ce qu'une somme arrêtée au degré $m$ retient lorsque deux degrés consécutifs sont modifiés.

#### Solution

Pour un sous-complexe normal $L$, notons $c_p(L)$ le nombre de simplexes critiques de degré $p$. On introduit l'écart entre les deux sommes alternées arrêtées en $m$.

$$
D_m(L)=\sum_{p=0}^m(-1)^{m-p}\bigl(c_p(L)-\beta_p(L)\bigr)
$$

Tous les écarts du complexe vide sont nuls. Supposons que les écarts soient positifs ou nuls pour les sous-complexes normaux ayant moins de simplexes que $L$ et prenons $\alpha=\alpha_{\max}(L)$.

Si $\alpha$ est apparié, on retire la paire par la Q4.1 et on obtient un sous-complexe normal $M$. Les deux simplexes sont non critiques, donc aucun $c_p$ ne change. La Q3.4 montre qu'une telle contraction conserve aussi les nombres de Betti. On a donc $D_m(L)=D_m(M)$.

Si $\alpha$ est critique, on le retire par la Q4.2 et on obtient $M=L\setminus\{\alpha\}$. Notons $k$ sa dimension. Lors de sa réinsertion dans $M$, le seul nombre critique qui change est $c_k$, qui augmente de $1$. Il reste à appliquer les deux cas de la Q3.3.

- Lorsque $\alpha$ crée un cycle, $\beta_k$ augmente de $1$. L'augmentation de $c_k$ est compensée, donc aucun écart ne change.
- Dans l'autre cas, $k\ge1$ et $\beta_{k-1}$ diminue d'une unité. Dans les deux degrés concernés, la différence entre le nombre critique et le nombre de Betti augmente de $1$. Si $m<k-1$, la somme ne contient aucun des deux termes. Si $m\ge k$, elle les contient tous deux avec des signes opposés. À la coupure $m=k-1$, seul le terme positif compte.

Ainsi $D_m(L)$ est toujours égal à $D_m(M)$ ou à $D_m(M)+1$. L'hypothèse de récurrence donne les **inégalités de Morse**.

$$
\boxed{D_m(K')\ge0}
$$

Pour l'égalité de Morse, on calcule directement la somme d'Euler en regroupant les simplexes de $K'$ par paires et en laissant seuls les simplexes critiques. La normalité garantit que chaque partenaire est dans $K'$. Les deux simplexes d'une paire ont des dimensions consécutives et leurs contributions s'annulent, ce qui donne

$$
\boxed{\chi(K')=\sum_{p\ge0}(-1)^p c_p(K')}
$$

> [!PIEGE]
> Les inégalités portent sur des sommes tronquées. En réinsérant un simplexe critique qui comble un cycle, regarder si la coupure sépare les deux degrés modifiés. Une somme jusqu'à la dimension maximale ferait disparaître cette contribution.

### Q4.4

> [!INDICATION]
> Aligner les écarts des deux troncatures arrêtées aux degrés $p$ et $p-1$. Comparer les signes de leurs termes communs.

#### Solution

Le complexe $K$ est un sous-complexe normal de lui-même. On peut donc utiliser les inégalités fortes de la Q4.3 avec $L=K$. On convient que $D_{-1}(K)=0$ pour traiter aussi $p=0$.

Dans $D_p(K)$, le terme de degré $p$ vaut $c_p(K)-\beta_p(K)$. Pour chaque degré inférieur à $p$, le terme correspondant dans $D_{p-1}(K)$ porte le signe opposé. On en déduit

$$
c_p(K)-\beta_p(K)=D_p(K)+D_{p-1}(K)
$$

Chaque terme à droite est positif ou nul. On obtient les **inégalités de Morse faibles**.

$$
\boxed{c_p(K)\ge\beta_p(K)}
$$

> [!METHODE]
> Pour isoler un terme dans une somme alternée dont l'exposant dépend de la borne, additionner deux troncatures consécutives. Le changement de borne inverse le signe de tous les termes communs.

## Partie 5 — Évasivité

L’ordre des questions peut dépendre des réponses déjà reçues. On représente cette stratégie par un arbre de décision dont chaque nœud interne demande si un sommet appartient à la partie inconnue. Si le reconnaisseur s’arrête avant d’interroger tous les sommets, on peut compléter la suite des questions restantes dans un ordre fixé à chaque feuille pour définir la permutation de l’énoncé. Deux entrées qui diffèrent par un seul sommet suivent la même branche jusqu’à la question sur ce sommet.

### Q5.1

> [!INDICATION]
> Pour deux parties qui diffèrent sur un seul sommet, appliquer (‡) en partant de la plus grande. Examiner ensuite le cas d’une différence sur la dernière question.

> [!INDICATION]
> Quand la dernière réponse est non, ajouter le sommet interrogé. Pour comparer les deux permutations, commencer par repérer le rang de ce sommet dans la permutation de la partie agrandie.

#### Solution

Soient deux parties de $V$ qui diffèrent seulement par un sommet $x$. Dans la permutation de la plus grande partie, soit $k$ le rang de la question sur $x$. Par (‡), retirer ce sommet conserve les $k$ premières questions. En particulier, la question sur $x$ garde son rang dans la plus petite partie.

Pour toute partie $\alpha$, basculons l’appartenance du sommet interrogé en dernier.

$$
\widetilde\alpha=\alpha\mathbin{\Delta}\{v_{\sigma_\alpha(n)}\}
$$

D’après le résultat sur les rangs, ce sommet est interrogé en dernier aussi pour $\widetilde\alpha$. Les deux permutations coïncident donc sur leurs $n$ termes. Si $\alpha$ contient ce sommet, alors $\widetilde\alpha\triangleright\alpha$. Sinon, c’est $\alpha\triangleright\widetilde\alpha$. Dans les deux cas $\alpha\bowtie\widetilde\alpha$.

Réciproquement, si $\alpha\bowtie\beta$, la définition de $\triangleright$ dit que le sommet par lequel les deux parties diffèrent est interrogé en dernier pour la plus grande des deux. Il l’est donc aussi pour $\alpha$. Cela identifie **l’unique partenaire** de $\alpha$, à savoir $\widetilde\alpha$. Basculer deux fois redonne la partie de départ.

> [!METHODE]
> Pour utiliser une hypothèse formulée seulement pour les retraits, commencer systématiquement par la plus grande des deux parties. On obtient ainsi une information symétrique sur leur première divergence.

### Q5.2

> [!INDICATION]
> Reformuler la règle du préfixe en donnant une valeur fictive à la première case qui suit une suite finie. Choisir cette valeur pour que la comparaison reste lexicographique.

#### Solution

Prolongeons chaque suite par des termes $+\infty$, supérieurs à tous les entiers naturels. Si deux suites distinctes diffèrent avant de se terminer, leur comparaison reste celle des termes à leur premier indice de différence. Si l’une est un préfixe strict de l’autre, le premier terme comparé après ce préfixe est fini seulement pour la plus longue. Dans les deux cas, $a\prec b$ signifie que le terme de $a$ à l’indice de première différence est le plus petit. La suite vide est donc la plus grande.

Une suite ne diffère à aucun indice d’elle-même, d’où l’irréflexivité. Supposons $a\prec b$ et $b\prec c$. Appelons $j$ et $k$ les premiers indices de différence pour les paires successives. Avant $\min(j,k)$, les trois prolongements ont les mêmes termes.

- Si $j<k$, au rang $j$, le terme de $a$ est strictement inférieur à celui de $b$, lequel égale celui de $c$.
- Si $k<j$, au rang $k$, le terme de $a$ égale celui de $b$, lequel est strictement inférieur à celui de $c$.
- Si $j=k$, les deux comparaisons strictes donnent l’inégalité stricte entre les termes de $a$ et de $c$.

On conclut dans les trois cas à $a\prec c$. **La relation $\prec$ est donc un ordre strict.**

> [!PIEGE]
> Quand deux listes concordent jusqu’à la fin de la plus courte, relire la première possibilité de la condition (b). Ici le préfixe est classé après son prolongement.

### Q5.3

> [!INDICATION]
> Distinguer les flèches montantes et descendantes. Étudier l’effet de chaque type de flèche sur les réponses successives du reconnaisseur.

> [!INDICATION]
> Dans le cas descendant, chercher le rang du sommet retiré dans l’ordre de la plus grande partie. Se demander ce que serait la relation entre les deux parties si ce rang était $n$.

#### Solution

Notons $L(\gamma)$ la suite entre doubles crochets de l’énoncé. Ses termes sont des **rangs de questions**, et le sommet interrogé au rang $i$ est $v_{\sigma_\gamma(i)}$. Par Q5.1, $\gamma$ et $\widetilde\gamma$ partagent la même permutation. Jusqu’au rang $n-1$, remplacer l’une par l’autre conserve donc la liste des réponses.

**Flèche montante.** Si $\beta\triangleright\alpha$, les deux parties sont partenaires. Le basculement échange donc $\beta$ et $\alpha$. La partie $\alpha$ ajoute à $\beta$ le sommet interrogé au rang $n$.

Ainsi $L(\widetilde\beta)$ prolonge strictement $L(\widetilde\alpha)$ par le terme $n$. La règle du préfixe de Q5.2 classe alors $L(\widetilde\beta)$ en premier.

**Flèche descendante.** La partie $\alpha$ est une face directe de $\beta$. Le sommet retiré s’écrit $v_{\sigma_\beta(k)}$. Si $k=n$, on aurait $\alpha\triangleright\beta$ et seule la flèche montante serait orientée entre elles. Ainsi $k<n$.

Par (‡), les deux permutations coïncident jusqu’au rang $k$. Les réponses sont identiques avant ce rang.

Au rang $k$, la réponse vaut oui pour $\beta$ et non pour $\alpha$. Les basculements préservent les permutations et ces réponses. Les listes partagent donc leurs termes inférieurs à $k$. La première liste contient ensuite $k$, tandis que la seconde se termine ou reprend avec un terme plus grand.

Les deux cas donnent la même comparaison.

$$
\boxed{L(\widetilde\beta)\prec L(\widetilde\alpha)}
$$

Dans $K$, chaque appariement monte d’une face directe à une coface, et Q5.1 assure qu’aucun simplexe n’appartient à deux paires. C’est bien un champ de vecteurs discret. Sur un éventuel cycle, on enchaînerait les inégalités strictes le long de toutes les flèches pour revenir à la liste de départ. La transitivité et l’irréflexivité établies à Q5.2 excluent ce cycle. **Le champ est acyclique.**

> [!METHODE]
> Pour prouver qu’un graphe orienté est acyclique, chercher une quantité à valeurs dans un ensemble ordonné qui augmente strictement sur chaque flèche. Cette quantité peut prendre la même valeur sur deux sommets indépendants.

### Q5.4

> [!INDICATION]
> Dans le champ restreint à $K$, caractériser les simplexes critiques par la position de leur partenaire. Utiliser ensuite les inégalités de Morse faibles.

> [!INDICATION]
> Compter par paires. Repérer pourquoi la paire qui contient $\varnothing$ doit être traitée à part dans la définition de l’évasivité.

#### Solution

Sur l’ensemble des parties de $V$, le basculement de Q5.1 partage toutes les entrées en paires disjointes. Après restriction à $K$, un simplexe est **critique** si et seulement si son partenaire sort de $K$. Pour une paire formée d’un simplexe critique et d’un partenaire non vide, le simplexe est évasif par le premier cas de la définition et le partenaire est évasif par le second. Une paire entièrement contenue dans $K$ ou disjointe de $K$ ne contribue pas.

Le seul simplexe critique exclu de ce décompte est celui dont le partenaire serait $\varnothing$. Il y en a au plus un puisque $\varnothing$ a un unique partenaire. Notons $\varepsilon$ le nombre de simplexes critiques de ce type et $C=\sum_{p\geq0}c_p(K)$ le nombre total de simplexes critiques. On obtient exactement

$$
N_{\text{év}}=2(C-\varepsilon)
$$

Le champ est acyclique par Q5.3. Les inégalités de Morse faibles s’appliquent à chacun de ses nombres de simplexes critiques.

$$
C\geq \sum_{p\geq0}\beta_p(K)
$$

Comme $\varepsilon\leq1$, on obtient le théorème de Kahn–Saks–Sturtevant.

$$
\boxed{N_{\text{év}}\geq 2\left(\sum_{p\geq0}\beta_p(K)-1\right)}
$$

Si la somme des nombres de Betti vaut au moins deux, une paire évasive existe pour tout reconnaisseur. Ses deux entrées sont non vides, suivent la même branche pendant les $n-1$ premières questions et exigent deux décisions différentes. La dernière question est donc indispensable sur cette branche, même si l’entrée vide fait aussi partie du domaine de décision. **Aucun reconnaisseur efficace n’existe dans ce cas.**

Dans la figure 1, le contour du triangle de gauche a une composante connexe et un cycle indépendant, comme le confirment les calculs de Q2.4. Pour le complexe de droite, Q3.5 donne les mêmes valeurs, avec un seul cycle indépendant et une seule composante connexe. Tous les autres nombres de Betti sont nuls dans les deux cas. **Les deux complexes sont donc dépourvus de reconnaisseur efficace.**

> [!PIEGE]
> Q5.4 exclut la partie vide de la définition de l’évasivité, ce qui correspond à la reconnaissance sous la promesse que l’entrée est non vide. Si l’algorithme doit aussi rejeter $\varnothing$, une branche peut avoir à distinguer $\varnothing$ d’un singleton. Le théorème force des paires d’entrées non vides et sa conclusion vaut sous les deux conventions.

## Bilan

- **Rang et noyau.** Suivre l'espace engendré pendant une modification de colonnes, puis compter les colonnes orthogonales non nulles. Pour une matrice rectangulaire, choisir l'orientation qui met la plus petite dimension au carré dans le coût.
- **Bords et homologie.** Repérer les deux ordres dans lesquels on peut retirer les mêmes sommets. Les signes opposés donnent l'identité du bord du bord. Le théorème du rang fait ensuite apparaître les rangs des deux bords voisins dans chaque nombre de Betti.
- **Contractions et signes.** Pour contracter une paire, vérifier qu'aucun simplexe restant ne contient la face supprimée. Pour retrouver une inégalité faible à partir des inégalités alternées, additionner deux troncatures consécutives.
- **Arbres de décision.** Comparer deux entrées au premier rang où leurs réponses divergent. Une quantité strictement croissante le long des flèches donne l'acyclicité, et une paire qui exige deux décisions différentes force une dernière question commune.

La Q3.3 et la Q5.3 offrent deux exercices de transfert. Dans la première, reprendre les deux cas en adjoignant une arête, selon que ses extrémités sont déjà reliées ou non. Dans la seconde, reprendre le raisonnement avec un ordre des questions fixé à l'avance pour distinguer ce qui tient au classement des listes et ce qui tient à l'adaptation de l'ordre aux réponses.

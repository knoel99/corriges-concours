# ENS PC — Mathématiques-informatique 2004 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

Un programme doit décider si une partie d’un ensemble de sommets appartient à une famille donnée. Il peut demander si tel sommet est présent, puis choisir la question suivante en fonction des réponses. Peut-il toujours économiser au moins une question ? L’épreuve des ENS de Paris et de Lyon (PC, groupe I) construit un critère qui permet de prouver que c’est impossible dans certains cas.

**Parcours des cinq parties.** La première fait calculer une dimension de noyau à partir de Gram–Schmidt. La deuxième définit les chaînes, les cycles et les bords pour donner un sens aux nombres de Betti. La troisième propose un calcul matriciel puis une simplification géométrique. La quatrième relie les nombres de Betti à des appariements de simplexes. La cinquième construit l’un de ces appariements à partir d’un programme.

**Difficulté et organisation des quatre heures.** Les 23 questions utilisent surtout les espaces euclidiens, le théorème du rang, les récurrences et les boucles. Le sujet introduit lui-même les notions d’homologie. La difficulté augmente avec la superposition des notations, en particulier en Q3.4, Q4.3 et Q5.3.

On peut consacrer 35 minutes à la première partie, 40 à la deuxième, 55 à la troisième, 45 à la quatrième et 50 à la dernière, puis garder 15 minutes pour relire. Q2.1, Q2.4, Q4.2 et Q5.2 sont de bons points de reprise. Les préliminaires permettent d’utiliser un résultat antérieur même si l’on n’a pas achevé sa preuve.

## Partie 1 — Quelques calculs matriciels

On travaille en arithmétique exacte, avec le coût élémentaire de l’énoncé. L’enjeu est de transformer les colonnes sans perdre l’information sur le rang.

**Rappel de cours.** Pour un sous-espace $F$ d’un espace euclidien, tout vecteur se décompose de manière unique en une composante dans $F$ et une composante dans $F^\perp$. La projection de $v$ sur la droite engendrée par un vecteur non nul $u$ vaut $(u\cdot v)u/\lVert u\rVert^2$.

### Q1.1

> [!INDICATION]
> Calculer le produit scalaire demandé pour un seul indice fixé.

> [!INDICATION]
> Pour comparer les espaces engendrés, localiser la différence entre le vecteur avant et après transformation.

#### Solution

Les $v_i$ sont non nuls dans cette question. On peut donc utiliser sans restriction chacun des dénominateurs de la formule donnée.

Posons $F=\operatorname{Vect}(v_1,\ldots,v_{k-1})$. Dans le produit scalaire de $v_i$ avec la somme soustraite à $v$, l’orthogonalité ne laisse que le terme d’indice $i$. Pour chaque $i$ de $1$ à $k-1$,

$$
v_i\cdot v'=v_i\cdot v-\frac{v_i\cdot v}{\lVert v_i\rVert^2}\lVert v_i\rVert^2.
$$

Ce produit est nul, donc **$v'$ est orthogonal à $F$**. Comme $v-v'$ appartient à $F$, chacun des deux vecteurs appartient à l’espace engendré par $F$ et l’autre vecteur. Ainsi

$$
\boxed{F+\mathbb R v'=F+\mathbb R v}.
$$

Géométriquement, la partie retranchée est la projection de $v$ sur $F$. Les coefficients sont simples parce que chaque direction de la famille est orthogonale aux autres.

> [!PIEGE]
> Les vecteurs donnés ne sont pas nécessairement unitaires. Le carré de la norme au dénominateur est indispensable.

### Q1.2

> [!INDICATION]
> Traduire les accumulateurs `s` et `x` en produits scalaires. Quelle colonne change pendant les tours successifs ?

> [!INDICATION]
> Comparer la colonne courante à sa valeur au début de l’appel. Examiner séparément la branche où le test de la ligne 6 échoue.

#### Solution

La colonne $k$ vaut $v_k$ à l’entrée de `GS1`. Notons $w$ sa valeur au début du tour d’indice $j$. La boucle sur les lignes calcule $s=v_j\cdot w$ et $x=\lVert v_j\rVert^2$. Or $w-v_k$ est une combinaison des colonnes d’indices strictement inférieurs à $j$. Elles sont toutes orthogonales à $v_j$, donc $s=v_j\cdot v_k$.

Si $v_j$ est nul, le test de la ligne 6 évite la division par zéro. Sinon, le programme retranche à $w$ le vecteur $(s/x)v_j$. Soit $J$ l’ensemble des indices des colonnes non nulles précédant la colonne $k$. **Seule la colonne $k$ peut être réécrite par `GS1`**, avec pour valeur finale

$$
\boxed{v_k'=v_k-\sum_{j\in J}\frac{v_j\cdot v_k}{\lVert v_j\rVert^2}v_j}.
$$

C’est la projection orthogonale de $v_k$ sur l’orthogonal de l’espace engendré par les colonnes précédentes.

Pour $k=1$, il n’y a aucun tour et la première colonne est conservée. Si la colonne initiale est déjà dans l’espace des précédentes, sa projection sur l’orthogonal est nulle. Il faudra donc accepter des colonnes nulles lors des appels suivants.

> [!METHODE]
> Quand un tableau est modifié sur place, donner un nom distinct à la valeur d’entrée et à la valeur lue au début d’un tour. Ici, c’est l’orthogonalité qui permet de retrouver le produit scalaire avec la valeur d’entrée.

### Q1.3

> [!INDICATION]
> Chercher une propriété des premières colonnes qui reste vraie d’un appel au suivant.

> [!INDICATION]
> Pour la complexité, compter d’abord les couples d’indices des colonnes que le programme compare.

#### Solution

Après $k$ appels, les $k$ premières colonnes sont deux à deux orthogonales et engendrent le même espace que les $k$ premières colonnes initiales. Les suivantes sont intactes.

La propriété est vraie avant tout appel. Si elle vaut après $k-1$ appels, on applique Q1.1 aux colonnes non nulles déjà traitées et à la colonne $k$. D’après Q1.2, `GS1` effectue exactement cette opération. Omettre les colonnes nulles ne change ni l’espace engendré ni l’orthogonalité. La propriété est donc héréditaire. Pour $k=n$, on obtient **une famille orthogonale qui engendre l’image de la matrice initiale**.

Pour $m,n$ strictement positifs, chaque couple $j<k$ entraîne un parcours de $m$ lignes et, au plus, un second parcours. Chaque ligne demande un nombre borné d’opérations élémentaires. Il y a $n(n-1)/2$ couples et $n$ appels, d’où

$$
\boxed{T_{\mathrm{GS}}(m,n)=O(mn^2)}.
$$

Le premier parcours est effectué même si le test sur $x$ échoue. Pour $n\ge 2$, ces seuls parcours imposent au moins $mn(n-1)/2$ passages à la ligne 5 de `GS1`. Cela explique la dépendance quadratique en la largeur de la matrice.

> [!PIEGE]
> `GS` ne divise jamais une colonne finale par sa norme. Le résultat est orthogonal, sans garantie de normalisation ni de liberté de la famille entière.

### Q1.4

> [!INDICATION]
> Extraire une base de l’image parmi les colonnes obtenues. Quelle dimension du domaine intervient dans le théorème du rang ?

#### Solution

**Rappel de cours.** Pour une matrice à $n$ colonnes, le domaine de l’application associée est $\mathbb R^n$. Sa dimension est la somme du rang et de la dimension du noyau.

Soit $r$ le nombre de colonnes non nulles après `GS`. Elles engendrent l’image initiale et sont libres, car le produit scalaire d’une relation de dépendance avec l’une d’elles annule tous les autres termes. Ainsi $r$ est le rang de $A$. Par le théorème du rang,

$$
\boxed{\dim\ker A=n-r}.
$$

Le comptage par lecture des colonnes demande $O(mn)$ opérations. Le coût total reste **$O(mn^2)$**.

Par exemple, avec deux colonnes initiales égales à un même vecteur $u$ non nul, `GS` fournit les colonnes $u$ et $0$. Le noyau initial est engendré par $(1,-1)$ et celui de la matrice transformée par $(0,1)$. Les deux ont bien dimension $1$.

> [!PIEGE]
> La conservation de l’image garantit celle de la dimension du noyau. Les vecteurs du noyau, eux, peuvent changer.

### Q1.5

> [!INDICATION]
> Appliquer Q1.4 à la transposée et repérer la dimension du nouvel espace de départ.

> [!INDICATION]
> Utiliser la définition du produit matriciel pour comparer le noyau de la transposée à l’image de la matrice initiale.

#### Solution

Dans les bases canoniques, la définition de la transposée donne

$$
\langle A^t y,x\rangle=\langle y,Ax\rangle.
$$

Fixons $y\in\mathbb R^m$. La nullité de $A^t y$ équivaut à celle de $\langle y,Ax\rangle$ pour tout $x\in\mathbb R^n$. Ainsi $\ker A^t$ est l’orthogonal de l’image de $A$. En posant $d=\dim\ker A^t$, on obtient $\operatorname{rg} A=m-d$, puis

$$
\boxed{\dim\ker A=n-m+d}.
$$

On forme $A^t$ en $O(mn)$ opérations. On applique Q1.4 aux $m$ colonnes de longueur $n$ pour obtenir $d$. Le coût total est donc **$O(m^2n)$**.

Un contrôle simple consiste à prendre une matrice à deux lignes et cinq colonnes de rang deux. La transposée est injective, donc $d=0$, alors que le noyau de la matrice initiale a dimension trois.

### Q1.6

> [!INDICATION]
> Dans chacun des deux coûts, repérer la dimension élevée au carré. Garder en mémoire le nombre initial de colonnes.

#### Solution

Le choix de la matrice se fait avant toute orthogonalisation. Il suffit de comparer les deux dimensions positives, puis d’effectuer un seul appel à `GS`.

On orthogonalise celle des deux matrices qui a le moins de colonnes. Dans les deux cas, le nombre de colonnes non nulles obtenu est le rang de $A$.

```text
DimKer(A, m, n)
    si m = 0 ou n = 0 alors retourner n
    si n ≤ m alors
        B ← A
        h ← m
        l ← n
    sinon
        B ← transposée de A
        h ← n
        l ← m
    GS(B, h, l)
    r ← 0
    pour j de 1 à l faire
        x ← 0
        pour i de 1 à h faire
            x ← x + B[i,j] × B[i,j]
        si x ≠ 0 alors r ← r + 1
    retourner n - r
```

Pour des dimensions positives, la copie éventuelle et le comptage sont absorbés par le coût de `GS`. On obtient

$$
\boxed{T(m,n)=O\bigl(\min(m,n)^2\max(m,n)\bigr)}.
$$

Si une dimension est nulle, le rang est nul et le retour est immédiat.

Dans la première branche, la longueur des colonnes vaut $m$ et il y en a $n$. Dans la seconde, la longueur vaut $n$ et il y en a $m$. On retrouve bien les coûts de Q1.4 et Q1.5. Le même sous-programme servira en Q3.2 pour une matrice dont les dimensions peuvent être très différentes.

> [!METHODE]
> Pour une matrice très large, il est rentable de traiter les lignes comme des vecteurs. La dimension à retrancher du nombre initial de colonnes est toujours le rang.

## Partie 2 — Complexes simpliciaux et homologie

On note $xy$ le simplexe $\{x,y\}$ et de même pour trois sommets. Le chapeau désigne le vecteur de base associé au simplexe. On pose $n_p=\operatorname{card} K_p$ et $r_p=\operatorname{rg}d_p$.

**Rappel de cours.** Dans $\mathbb R^E$, les fonctions indicatrices des singletons forment une base orthonormée. Ici, $E$ est l’ensemble des simplexes d’un degré donné. Une chaîne est donc un vecteur de coefficients réels, un coefficient par simplexe. Un simplexe de dimension $p$ a $p+1$ sommets.

Pour calculer le bord d’un simplexe de dimension positive, on retire à tour de rôle chacun de ses sommets et l’on additionne les faces obtenues avec des signes alternés, en commençant par le signe positif. Cette règle sur les vecteurs de base définit une application linéaire entre deux espaces de chaînes.

### Q2.1

> [!INDICATION]
> Écrire la liste ordonnée des sommets qui restent après le premier retrait, dans chacun des deux ordres possibles.

#### Solution

Écrivons les sommets de $\alpha$ dans l’ordre croissant, à partir de l’indice zéro. Si $i<j$, la suppression de $x_j$ laisse $x_i$ à sa place initiale. Dans l’ordre inverse, la suppression de $x_i$ fait passer $x_j$ à la place $j-1$. Les deux opérations donnent $\alpha\setminus\{x_i,x_j\}$, donc

$$
\boxed{\partial_{p-1}^i\partial_p^j\alpha=\partial_{p-1}^{j-1}\partial_p^i\alpha}.
$$

Pour $p=1$, les deux ensembles obtenus sont vides.

Prenons la liste $[a,b,c,d]$. Le retrait de $d$ puis de $b$ utilise les indices trois puis un. Si l’on commence par $b$, il reste $[a,c,d]$ et il faut ensuite retirer l’élément d’indice $2$.

> [!PIEGE]
> L’indice d’une face dans le bord commence à zéro. En partie 3, le numéro d’un simplexe dans le tableau commence à un.

### Q2.2

> [!INDICATION]
> Commencer par une arête. Pour les degrés supérieurs, classer les termes du double développement par la paire de sommets retirés.

> [!INDICATION]
> Écrire les signes successifs associés à chacun des deux ordres de suppression de Q2.1.

#### Solution

Pour une arête $xy$ avec $x<y$, le bord est $\widehat y-\widehat x$. Chacun de ces deux vecteurs est envoyé sur zéro par $d_0$. On n’introduit aucun vecteur de base associé à l’ensemble vide.

Pour $p=1$, la composée est nulle par définition de $d_0$. Pour $p\ge 2$, développons $d_{p-1}d_p(\widehat\alpha)$ sur un vecteur de base. Chaque face obtenue en retirant deux sommets $x_i,x_j$ avec $i<j$ intervient exactement deux fois. Par Q2.1, son coefficient total est

$$
(-1)^j(-1)^i+(-1)^i(-1)^{j-1}=0.
$$

L’annulation sur la base et la linéarité donnent, pour tout $p\ge 1$,

$$
\boxed{d_{p-1}\circ d_p=0}.
$$

Tout vecteur de la forme $d_p(x)$ est donc annulé par $d_{p-1}$, soit

$$
\boxed{\operatorname{Im}d_p\subseteq\ker d_{p-1}}.
$$

On peut vérifier les signes sur un triangle plein de sommets $x<y<z$. Son bord est

$$
d_2(\widehat{xyz})=\widehat{yz}-\widehat{xz}+\widehat{xy}.
$$

Dans le bord de cette chaîne, chaque sommet intervient une fois avec chaque signe.

> [!METHODE]
> Pour prouver la nullité d’une composée linéaire, choisir une base du domaine. Ici le calcul sur chaque élément de cette base permet de grouper les termes deux à deux.

### Q2.3

> [!INDICATION]
> Exprimer la dimension de l’espace des cycles de deux manières.

> [!INDICATION]
> Dans la somme alternée, relever les deux degrés où intervient le rang d’un même opérateur bord.

#### Solution

**Rappel de cours.** Soit $B$ un sous-espace de $Z$. Son orthogonal dans $Z$ est $Z\cap B^\perp$. Il est supplémentaire de $B$ dans $Z$. Sa dimension est donc la différence des dimensions de $Z$ et de $B$.

Par Q2.2, $B_p$ est un sous-espace de $Z_p$. La définition de $H_p$ donne la décomposition orthogonale $Z_p=B_p\oplus H_p$. Or $\dim B_p=r_{p+1}$ et le théorème du rang donne $\dim Z_p=n_p-r_p$. Par différence,

$$
\boxed{\beta_p=n_p-r_p-r_{p+1}}.
$$

Remplaçons les effectifs par cette expression dans la somme d’Euler. Chaque rang $r_q$ d’indice strictement positif apparaît en degrés $q-1$ et $q$, avec des signes opposés. De plus $r_0$ est nul et les sommes sont finies puisque $V$ est fini. Il vient le théorème d’Euler–Poincaré

$$
\boxed{\chi(K)=\sum_{p\in\mathbb N}(-1)^p\beta_p}.
$$

Pour voir directement la compensation en petit degré, si la dimension maximale vaut deux, on peut écrire

$$
\begin{aligned}
n_0&=\beta_0+r_1,\\
n_1&=\beta_1+r_1+r_2,\\
n_2&=\beta_2+r_2.
\end{aligned}
$$

En formant $n_0-n_1+n_2$, chacun des deux rangs disparaît.

> [!PIEGE]
> La dimension de l’espace des bords de degré $p$ fait intervenir le rang de l’application qui arrive en $C_p$. L’application qui part de $C_p$ sert, elle, à calculer la dimension de l’espace des cycles.

### Q2.4

> [!INDICATION]
> Relever les simplexes de gauche sur la figure 1. Vérifier en particulier si une face de dimension deux est indiquée.

> [!INDICATION]
> Pour construire une colonne, retirer d’abord le sommet de plus petit indice. Chercher ensuite une relation entre les colonnes.

#### Solution

L’arête $uv$ a pour bord $\widehat v-\widehat u$. La première colonne porte donc les coefficients $(-1,1)$ aux lignes de $u$ et $v$ respectivement. Le même procédé détermine les deux autres colonnes.

À gauche de la figure 1, il y a trois sommets et trois arêtes. L’intérieur du triangle ne fait pas partie du complexe. Pour les sommets dans l’ordre $u,v,w$ et les arêtes dans l’ordre $uv,uw,vw$, on a

$$
[d_1]=\begin{pmatrix}
-1&-1&0\\
1&0&-1\\
0&1&1
\end{pmatrix}.
$$

Les deux premières colonnes sont indépendantes. En retranchant la première de la deuxième, on obtient la troisième. Le rang vaut donc $2$. Comme $d_0$ et $d_2$ sont nuls, Q2.3 donne

$$
\boxed{(\beta_0,\beta_1,\beta_2,\ldots)=(1,1,0,\ldots)}.
$$

Le cycle $\widehat{uv}-\widehat{uw}+\widehat{vw}$ engendre $H_1$. Les trois arêtes compensent les trois sommets dans la somme d’Euler, d’où

$$
\boxed{\chi(K)=0}.
$$

Le chemin suit les arêtes $uv$ puis $vw$. Pour le refermer, on revient de $w$ vers $u$, d’où le signe négatif devant $\widehat{uw}$. Si l’on ajoutait la face pleine $uvw$, cette même chaîne serait son bord. Le rang de $d_2$ deviendrait un et le nombre de Betti de degré un deviendrait nul.

## Partie 3 — Calcul des nombres de Betti

La question 3.2 traite le cas général d’un complexe donné par les tableaux $c$ et $\mathrm{face}$. Les trois questions suivantes cherchent à simplifier le complexe lui-même. La formule de Q2.3 permet de suivre l’effet d’un ajout sans recommencer tous les calculs.

### Q3.1

> [!INDICATION]
> Décomposer l’appartenance à $H_p$ en une condition de cycle et une condition d’orthogonalité.

> [!INDICATION]
> Transformer chacune des conditions en un système homogène. Vérifier quelles matrices ont le même nombre de colonnes.

#### Solution

**Rappel de cours.** Une matrice à $t$ colonnes définit des équations en $t$ inconnues. Superposer deux matrices à $t$ colonnes impose simultanément leurs deux systèmes d’équations. Le noyau de la matrice obtenue est donc l’intersection des deux noyaux.

Dans les bases canoniques orthonormées, pour $x\in C_p$ et $y\in C_{p+1}$, on a

$$
\langle x,d_{p+1}y\rangle=\langle d_{p+1}^t x,y\rangle.
$$

L’annulation pour tout $y$ équivaut à $d_{p+1}^t x=0$. Pour que $x$ appartienne à $H_p$, il faut et il suffit qu’il vérifie cette condition d’orthogonalité aux bords et qu’il soit un cycle, donc que $d_p x=0$. En superposant les deux matrices, il vient

$$
\boxed{H_p=\ker\begin{pmatrix}d_{p+1}^t\\d_p\end{pmatrix}}.
$$

Si $p=0$, le bloc du bas n’a aucune ligne car $C_{-1}$ est nul. Au degré maximal, c’est le bloc du haut qui est vide. L’écriture par blocs reste valable dans ces deux situations.

### Q3.2

> [!INDICATION]
> Dessiner les deux blocs en indiquant le degré des simplexes qui numérotent les lignes et les colonnes.

> [!INDICATION]
> Partir d’une incidence donnée par `face[q,j,i]`. Suivre sa position après transposition dans un bloc et après décalage des lignes dans l’autre.

> [!INDICATION]
> Pour borner le temps de remplissage, utiliser le fait que les faces directes d’un même simplexe sont distinctes.

#### Solution

Convenons que $c[q]$ vaut zéro hors de l’intervalle des degrés représentés. Posons $r=c[p-1]$, $t=c[p]$ et $s=c[p+1]$. La matrice $A$ de Q3.1 a $m=r+s$ lignes et $t$ colonnes.

Pour le bloc supérieur, le simplexe de degré $p+1$ donne la ligne et sa face donne la colonne. Dans le bloc inférieur, le simplexe de degré $p$ donne la colonne et sa face donne la ligne, décalée de $s$. Le signe alterne à chaque retrait. Les faces directes d’un même simplexe étant distinctes, aucune écriture de signe n’écrase la précédente.

```text
Betti(n, c, face, p)
    si p > n alors retourner 0
    t ← c[p]
    si t = 0 alors retourner 0
    r ← 0
    s ← 0
    si p > 0 alors r ← c[p - 1]
    si p < n alors s ← c[p + 1]
    m ← r + s
    si m = 0 alors retourner t

    créer A à m lignes et t colonnes
    pour i de 1 à m faire
        pour j de 1 à t faire
            A[i,j] ← 0

    pour j de 1 à s faire
        signe ← 1
        pour i de 0 à p + 1 faire
            A[j,face[p + 1,j,i]] ← signe
            signe ← -signe

    si p > 0 alors
        pour j de 1 à t faire
            signe ← 1
            pour i de 0 à p faire
                A[s + face[p,j,i],j] ← signe
                signe ← -signe

    retourner DimKer(A, m, t)
```

Si le domaine est nul, le résultat vaut zéro. En l’absence de lignes, le noyau est tout le domaine. Dans les autres cas, Q1.6 et Q3.1 justifient le retour de **$\dim H_p$, soit $\beta_p$**.

La mise à zéro coûte $O(mt)$. Le bloc supérieur reçoit au plus $st$ coefficients non nuls et le bloc inférieur au plus $rt$. La construction coûte donc $O(mt)$ pour des dimensions positives. Le calcul du noyau domine et, en incluant les retours immédiats, on obtient

$$
\boxed{T=O\bigl(1+mt\min(m,t)\bigr)}.
$$

**Vérification sur le tableau du sujet.** Pour le complexe de droite et $p=1$, il y a neuf colonnes, deux lignes en haut et sept en bas. Pour $bcd$, les numéros de faces sont $(4,3,2)$. Pour $def$, ce sont $(8,7,6)$. Le bloc supérieur est donc

$$
d_2^t=\begin{pmatrix}
0&1&-1&1&0&0&0&0&0\\
0&0&0&0&0&1&-1&1&0
\end{pmatrix}.
$$

L’arête $ce$ est la cinquième colonne. Dans le bloc inférieur, son bord place $+1$ à la ligne du sommet $e$. La ligne de $c$ reçoit $-1$. Une fois les deux blocs réunis, on doit donc lire $A[7,5]=1$ et $A[5,5]=-1$.

Pour le coût, on peut aussi compter exactement les affectations de signes. La boucle du haut en effectue $s(p+2)$. Celle du bas en effectue $t(p+1)$ si $p$ est positif et aucune sinon. Ces nombres sont bornés par les tailles des deux blocs respectifs.

> [!PIEGE]
> Au degré zéro, il peut y avoir des sommets sans aucune arête. Un tableau sans ligne peut donc avoir un nombre strictement positif de colonnes. Il faut conserver cette largeur pour calculer la dimension du noyau.

### Q3.3

> [!INDICATION]
> Comparer les matrices de bord avant et après l’ajout. Quel ancien simplexe pourrait contenir le nouveau ?

> [!INDICATION]
> Distinguer les deux possibilités pour le rang d’une matrice à laquelle on adjoint une colonne. Reporter chaque variation dans la formule de Q2.3.

#### Solution

**Rappel de cours.** Le rang d’une matrice est la dimension de l’espace engendré par ses colonnes. Adjoindre une colonne augmente ce rang d’une unité exactement quand elle n’appartient pas à l’espace déjà engendré.

Soit $p=\dim\gamma$. On suppose que toutes les faces propres non vides de $\gamma$ appartiennent à $K$. Au passage à $K'$, seul $n_p$ augmente d’une unité. La matrice de $d_p$ gagne la colonne $b=d'_p(\widehat\gamma)$. Celle de $d_{p+1}$ gagne une ligne nulle, car aucun ancien simplexe ne peut avoir pour face $\gamma$. Tous les autres opérateurs sont inchangés.

**Si $b\in\operatorname{Im}d_p$**, le rang ne change pas. Prenons $u\in C_p(K)$ tel que $d_pu=b$. La chaîne $\widehat\gamma-u$ est un cycle de degré $p$. Son coefficient en $\widehat\gamma$ vaut un, alors que tout bord a un coefficient nul à cette place. Par Q2.3,

$$
\boxed{\beta'_p=\beta_p+1}.
$$

Tous les autres nombres de Betti restent inchangés.

**Si $b\notin\operatorname{Im}d_p$**, on a nécessairement $p\ge 1$ puisque $d'_0$ est nul. Le rang $r_p$ augmente d’une unité, ce qui compense l’augmentation de $n_p$ dans $\beta'_p$. En degré $p-1$, on obtient

$$
\boxed{\beta'_{p-1}=\beta_{p-1}-1}.
$$

Là encore, tous les autres nombres de Betti sont conservés.

Dans ce second cas, le vecteur $b$ était déjà un cycle dans $K$ par Q2.2, mais il n’y était pas un bord. L’ajout de $\gamma$ en fait un bord. C’est la raison du changement en degré $p-1$.

On peut suivre les deux situations sur les sommets $u,v,w$. Une fois les arêtes $uv$ et $vw$ présentes, ajouter $uw$ referme le contour, car son bord est la somme des bords de ces deux arêtes. Ajouter ensuite la face $uvw$ remplit ce contour. Le calcul de Q2.4 donne le degré où apparaissent ces deux variations successives.

> [!PIEGE]
> Le bord de la nouvelle face est une chaîne de degré $p-1$ pour $p$ positif. Quand ce bord peut déjà s’écrire comme le bord d’une ancienne chaîne, le nouveau cycle s’obtient en soustrayant cette chaîne à la nouvelle face. Il est de degré $p$.

### Q3.4

> [!INDICATION]
> Reconstituer le grand complexe en deux ajouts. La fermeture par faces impose leur ordre.

> [!INDICATION]
> Isoler la coordonnée de la face retirée dans le bord du grand simplexe, puis prendre à nouveau le bord.

> [!INDICATION]
> Pour le deuxième ajout, examiner cette même coordonnée sur tous les bords disponibles juste avant l’ajout.

#### Solution

Posons $p=\dim\alpha$ et $L=K\cup\{\alpha\}$. Les faces propres non vides de $\alpha$ sont dans $K'$, et aucune n’a été retirée pour former $K$. Ainsi **$L$ est un complexe**. L’ensemble $K\cup\{\beta\}$ contient $\beta$ sans sa face $\alpha$. **Cet ensemble n’est donc pas un complexe.**

Dans $K'$, la face directe $\alpha$ apparaît une seule fois dans le bord de $\beta$. Pour un signe $\varepsilon\in\{-1,1\}$ et une chaîne $u\in C_p(K)$, on a donc

$$
d'_{p+1}(\widehat\beta)=\varepsilon\widehat\alpha+u.
$$

Appliquons $d'_p$. Le bord d’un bord étant nul, il vient

$$
d'_p(\widehat\alpha)=-\varepsilon d_p(u).
$$

Ce vecteur appartient à l’image de $d_p$ sur $K$. Ainsi **$\alpha$ crée un cycle dans $K$**.

Les simplexes de dimension $p+1$ de $L$ étaient tous dans $K$. Toute chaîne de l’image du bord de degré $p+1$ de $L$ a donc un coefficient nul en $\widehat\alpha$. Le bord de $\beta$ a pour coefficient $\varepsilon$ à cette place. Il est donc extérieur à cette image et **$\beta$ ne crée pas de cycle dans $L$**.

Par Q3.3, le passage de $K$ à $L$ augmente uniquement le nombre de Betti de degré $p$, d’une unité. Le passage de $L$ à $K'$ le diminue d’autant, sans autre changement. Ainsi

$$
\boxed{\beta_q(K)=\beta_q(K')\text{ pour tout degré }q}.
$$

**Lecture de la figure 2.** Le retrait représenté concerne $ef$ et $def$. Avec l’ordre alphabétique, le bord à décomposer vaut

$$
d'_2(\widehat{def})=\widehat{ef}-\widehat{df}+\widehat{de}.
$$

Dans le petit complexe, $\widehat{df}-\widehat{de}$ a le même bord que l’arête $ef$ lorsqu’on la réintroduit. En revanche, aucun triangle du petit complexe ne peut avoir de terme en $\widehat{ef}$ dans son bord. Ce sont exactement les deux tests de la preuve générale.

> [!METHODE]
> Une opération qui enlève deux simplexes se prête à une étude en sens inverse. L’ajout d’un seul simplexe a déjà été entièrement analysé en Q3.3.

### Q3.5

> [!INDICATION]
> Partir des deux triangles hachurés. Choisir pour chacun une arête qui ne soit pas nécessaire au contour central.

> [!INDICATION]
> Repérer ensuite les sommets qui ne sont plus incidents qu’à une arête. Comparer le résultat à Q2.4.

#### Solution

L’égalité de Q3.4 se conserve à chaque contraction et à chaque opération inverse. Par transitivité, **deux complexes simplement homotopes ont les mêmes nombres de Betti**.

À droite de la figure 1, on peut effectuer les retraits suivants dans l’ordre du tableau.

| Étape | Face retirée | Simplexe retiré avec elle |
|---|---|---|
| 1 | $ef$ | $def$ |
| 2 | $bd$ | $bcd$ |
| 3 | $a$ | $ab$ |
| 4 | $g$ | $eg$ |
| 5 | $f$ | $df$ |
| 6 | $b$ | $bc$ |

Les deux premières arêtes n’appartiennent chacune qu’au triangle indiqué. Les sommets retirés ensuite n’appartiennent, au moment de leur retrait, qu’à l’arête indiquée. Chaque ligne est donc une contraction licite. Il reste le contour $cd,ce,de$ sur les trois sommets $c,d,e$. Par Q2.4,

$$
\boxed{(\beta_0,\beta_1,\beta_2,\ldots)=(1,1,0,\ldots)}.
$$

Le complexe initial compte sept sommets, neuf arêtes et deux triangles. La somme alternée $7-9+2$ donne directement

$$
\boxed{\chi(K)=0}.
$$

**Contrôle par les rangs sur le complexe de départ.** Les colonnes de $d_1$ ont toutes une somme nulle. Son image est donc contenue dans un hyperplan de dimension six. Le graphe est connexe, car les arêtes $ab,bc,cd,de,ef,eg$ relient tous les sommets. Le long d’un chemin de $a$ à $x$, la somme des bords des arêtes, avec les signes du parcours, vaut $\widehat x-\widehat a$. En faisant varier $x$ parmi les six autres sommets, on obtient six vecteurs libres. Le rang de $d_1$ vaut donc six.

Les deux colonnes de $d_2$ sont non nulles et les deux triangles n’ont aucune arête commune. Ces colonnes sont donc indépendantes et le rang vaut deux. Le calcul de Q2.3 donne bien en degré un

$$
\beta_1=9-6-2.
$$

La somme alternée des effectifs de la figure vaut $7-9+2$, en accord avec la caractéristique d’Euler obtenue après contraction.

## Partie 4 — Champs de vecteurs discrets

Le champ apparie une face directe avec un simplexe qui la contient. La flèche d’une paire monte de la face vers le simplexe. Toute autre incidence directe donne une flèche descendante. Un sous-complexe normal contient le partenaire de chacun de ses simplexes appariés.

**Rappel de cours.** Dans un graphe orienté fini sans cycle, on ne peut pas remonter indéfiniment d’un sommet à un prédécesseur. Une répétition formerait un cycle. Parmi les simplexes de dimension maximale du sous-complexe courant, on choisit $\alpha_{\max}$ de telle façon qu’aucun chemin de longueur positive issu d’un simplexe de cette même dimension du sous-complexe ne l’atteigne. Le sujet admet l’existence d’un tel choix.

On va retirer des simplexes jusqu’à épuisement du complexe. À chaque étape il faut vérifier deux propriétés distinctes, la fermeture par faces et la conservation des paires entières.

### Q4.1

> [!INDICATION]
> Utiliser la normalité avant de comparer les dimensions des deux partenaires.

> [!INDICATION]
> Supposer qu’un autre simplexe contient la face appariée. Orienter ses incidences et exploiter le choix de $\alpha_{\max}$.

#### Solution

Un simplexe de dimension maximale n’est contenu dans aucun simplexe plus grand du sous-complexe. Cela permet de retirer $\alpha$ seul du point de vue des faces. Il reste à justifier le retrait simultané de son partenaire.

La normalité de $K'$ entraîne **$\beta\in K'$**. Comme $\alpha=\alpha_{\max}(K')$ est de dimension maximale $m$, son partenaire ne peut être de dimension $m+1$. On a donc **$\beta\triangleright\alpha$** et $\dim\beta=m-1$.

Supposons qu’un autre simplexe $\gamma$ de $K'$ contienne strictement $\beta$. Il serait lui aussi de dimension $m$. La face $\beta$ est déjà appariée avec $\alpha$. Il y aurait donc une flèche descendante de $\gamma$ vers $\beta$, puis une flèche montante vers $\alpha$. Ce chemin issu d’un simplexe de dimension maximale contredirait le choix de $\alpha$.

Ainsi $\alpha$ est le seul simplexe de $K'$ contenant strictement $\beta$. Aucun simplexe conservé ne perd de face et aucune paire n’est scindée. **$K'\setminus\{\alpha,\beta\}$ est un sous-complexe normal de $K$.**

Dans les diagrammes (3) et (4), on peut prendre $\alpha=bcd$ et $\beta=bd$. Les autres arêtes du triangle sont conservées, et $bd$ ne figure dans aucun autre triangle. On retrouve une contraction de Q3.5, avec les lettres $\alpha$ et $\beta$ interverties par rapport à Q3.4.

> [!PIEGE]
> La seule dimension maximale de $\alpha$ n’empêcherait pas un autre simplexe de même dimension de partager $\beta$. Le choix imposé parmi les simplexes de cette dimension exclut précisément cette situation.

### Q4.2

> [!INDICATION]
> Vérifier séparément ce qu’il advient des faces et des appariements quand on supprime un simplexe critique.

#### Solution

Aucun simplexe de $K'$ ne contient strictement $\alpha$, par maximalité de sa dimension. Son retrait préserve donc la fermeture par faces non vides. Comme $\alpha$ est critique, il n’a aucun partenaire. Toutes les paires de $K'$ subsistent et **$K'\setminus\{\alpha\}$ est un sous-complexe normal de $K$**.

On peut aussi appliquer cet argument à un sous-complexe réduit à un sommet critique. La suppression donne le complexe vide, qui est normal. C’est le cas d’arrêt dont on a besoin pour la question suivante.

### Q4.3

> [!INDICATION]
> Raisonner sur le nombre de simplexes. Répéter les deux types de retraits autorisés, puis reconstruire le complexe.

> [!INDICATION]
> Classer les réinsertions isolées selon le nombre de Betti qu’elles modifient et le sens de la variation.

> [!INDICATION]
> Pour les sommes tronquées, écrire les contributions de deux degrés consécutifs avant d’effectuer la somme alternée.

#### Solution

Le raisonnement consiste à compter les variations de dimension en partant du complexe vide. Pour trouver un ordre d’ajout qui garantisse à chaque étape la fermeture par faces et la normalité, on construit d’abord l’ordre de retrait.

Notons $c_p(K')$ le nombre de simplexes critiques de dimension $p$ dans $K'$. Tant que le sous-complexe courant est non vide, choisissons son $\alpha_{\max}$ et retirons sa paire par Q4.1 ou ce seul simplexe par Q4.2. Le cardinal décroît strictement et tous les sous-complexes restent normaux. Aucune paire n’étant scindée, les simplexes qui restent conservent leur statut critique ou apparié. On aboutit au complexe vide.

Reparcourons les étapes en sens inverse. Les réinsertions de paires laissent les nombres de Betti inchangés par Q3.4. Pour les réinsertions de simplexes critiques, distinguons les deux cas de Q3.3. Notons

- $b_p$ le nombre de réinsertions qui augmentent $\beta_p$,
- $a_p$ le nombre de réinsertions qui diminuent $\beta_p$.

On pose $a_{-1}=0$. Le complexe vide a tous ses nombres de Betti nuls. À l’arrivée,

$$
\beta_p(K')=b_p-a_p.
$$

Chaque simplexe critique de dimension $p$ a été réinséré seul une fois. Cet ajout a augmenté $\beta_p$ ou, si $p$ est positif, diminué $\beta_{p-1}$. Un sommet ajouté seul relève toujours du premier cas. Ainsi

$$
c_p(K')=b_p+a_{p-1}.
$$

Par soustraction,

$$
c_p(K')-\beta_p(K')=a_{p-1}+a_p.
$$

Dans la somme alternée arrêtée à $m$, il reste seulement $a_m$, qui est positif ou nul. Pour tout entier naturel $m$, posons $I_m=\{0,\ldots,m\}$. On obtient les **inégalités de Morse**

$$
\boxed{\sum_{p\in I_m}(-1)^{m-p}c_p(K')\ge \sum_{p\in I_m}(-1)^{m-p}\beta_p(K')}.
$$

Enfin, dans la somme d’Euler, les deux simplexes d’une même paire ont des dimensions consécutives et leurs contributions s’annulent. Par normalité, tous les simplexes non critiques sont ainsi comptés par paires. Il reste l’**égalité de Morse**

$$
\boxed{\chi(K')=\sum_{p\in\mathbb N}(-1)^p c_p(K')}.
$$

**Vérification des signes.** Supposons qu’une réinsertion isolée de degré $k$ fasse baisser $\beta_{k-1}$. La différence entre effectif critique et nombre de Betti augmente alors d’une unité en chacun des degrés $k-1$ et $k$. Si la somme s’arrête avant ces deux degrés, on ne voit aucun changement. Si elle s’arrête au premier, on gagne une unité. Si elle inclut les deux, les signes sont opposés. Cette vérification explique pourquoi le terme final est bien $a_m$.

**Retour au champ donné dans le sujet.** Les six paires de l’exemple sont celles retirées en Q3.5. Les simplexes critiques sont les trois sommets $c,d,e$ et les trois arêtes $cd,ce,de$. La différence entre les deux effectifs est nulle, ce qui retrouve la caractéristique d’Euler. Les deux effectifs valent trois, bien que les nombres de Betti des mêmes degrés ne valent qu’un.

### Q4.4

> [!INDICATION]
> Comparer les signes des coefficients dans deux inégalités fortes consécutives. Traiter aussi le degré zéro.

#### Solution

Prenons $K'=K$, qui est normal. Notons $D_m$ la différence entre les deux membres de l’inégalité de Q4.3, avec $D_{-1}=0$. En ajoutant deux différences consécutives, tous les termes de degré strictement inférieur à $p$ disparaissent. Ainsi

$$
c_p(K)-\beta_p(K)=D_p+D_{p-1}.
$$

Les deux termes de droite étant positifs ou nuls, pour tout $p\in\mathbb N$ on a

$$
\boxed{c_p(K)\ge\beta_p(K)}.
$$

Aux deux premiers degrés, les inégalités fortes s’écrivent

$$
\begin{aligned}
c_0(K)&\ge\beta_0(K),\\
c_1(K)-c_0(K)&\ge\beta_1(K)-\beta_0(K).
\end{aligned}
$$

Les additionner donne le résultat en degré un. La même opération vaut pour les troncatures suivantes.

> [!METHODE]
> Pour isoler le dernier terme d’une somme alternée dont le signe final est positif, ajouter la somme arrêtée un rang plus tôt avec cette même convention de signe.

## Partie 5 — Évasivité

On note $\sigma_\alpha$ la permutation des indices des sommets interrogés pour l’entrée $\alpha$. On mémorise les réponses pour éviter les répétitions. En cas d’arrêt anticipé, on complète fictivement la liste par les sommets non interrogés dans leur ordre initial. Ces choix respectent la propriété (‡) de l’énoncé.

**Rappel de cours.** Dans un arbre de décision déterministe, le prochain sommet interrogé dépend uniquement des réponses déjà obtenues. Deux entrées donnant les mêmes réponses suivent donc le même chemin jusqu’à la première réponse différente.

Ici $n$ désigne le nombre de sommets. Il faut d’abord considérer toutes les parties de $V$, y compris l’ensemble vide. C’est seulement ensuite qu’on garde les paires entièrement contenues dans le complexe.

### Q5.1

> [!INDICATION]
> Examiner le sommet interrogé en dernier. Que permet d’affirmer (‡) lorsque l’on enlève un sommet présent ?

> [!INDICATION]
> Pour traiter le cas d’un sommet absent, appliquer (‡) à la plus grande des deux parties envisagées.

#### Solution

Si deux parties diffèrent par un seul sommet $x$, appliquons (‡) à celle qui contient $x$. Leurs permutations coïncident jusqu’au rang de $x$ inclus. Ce rang est donc le même pour les deux parties.

Posons $x_\alpha=v_{\sigma_\alpha(n)}$ et introduisons la notation de Q5.3,

$$
\breve{\alpha}=\alpha\mathbin{\Delta}\{x_\alpha\}.
$$

Le sommet $x_\alpha$ est interrogé en dernier pour $\alpha$, donc aussi pour $\breve{\alpha}$. Les deux permutations coïncident entièrement. La plus grande des deux parties contient leur dernier sommet et la plus petite s’obtient en le supprimant. Elles sont donc appariées.

Réciproquement, si $\alpha\bowtie\beta$, le sommet qui les distingue est le dernier pour la plus grande d’entre elles, donc aussi pour $\alpha$. **L’unique partenaire de $\alpha$ est ainsi $\breve{\alpha}$**, et l’opération est une involution sur toutes les parties de $V$.

Plus explicitement, si le dernier sommet est présent, on le retire. S’il est absent, on l’ajoute. Dans le second cas, notons $k$ le rang de ce sommet pour la partie agrandie. La propriété (‡) oblige le sommet à être interrogé au rang $k$ pour la partie de départ. Comme il y était en dernière position, $k$ vaut nécessairement $n$.

> [!PIEGE]
> Le reconnaisseur peut changer l’ordre de ses questions après une réponse différente. L’égalité des permutations complètes provient ici de la position de l’unique réponse qui change.

### Q5.2

> [!INDICATION]
> Comparer les suites comme au premier désaccord dans un dictionnaire. Quel symbole de fin convient à la règle sur les préfixes ?

> [!INDICATION]
> Pour la transitivité, examiner la plus petite des deux positions où une première différence est observée.

#### Solution

Complétons chaque suite finie par une infinité de symboles $+\infty$, supérieurs à tout entier. Pour deux suites distinctes, la relation $\prec$ compare leurs prolongements au premier indice où ils diffèrent. Si l’une est un préfixe strict de l’autre, la plus courte présente alors $+\infty$ face à un entier. C’est donc le prolongement strict qui précède son préfixe. Dans les autres cas de suites distinctes, on compare deux entiers.

Aucune suite ne diffère d’elle-même, d’où l’irréflexivité. Supposons $u\prec v$ et $v\prec w$. Notons $j$ et $k$ les premiers indices de différence respectifs. Avant le plus petit de ces indices, les trois suites prolongées coïncident.

- Si $j<k$, on a $u_j<v_j$ et $v_j=w_j$.
- Si $k<j$, on a $u_k=v_k$ et $v_k<w_k$.
- Si $j=k$, les deux comparaisons à cet indice sont strictes.

Dans chaque cas, le premier terme qui distingue $u$ de $w$ est plus petit dans $u$. Ainsi $u\prec w$, ce qui établit la transitivité. **La relation $\prec$ est un ordre strict.**

Par exemple, $[2,3]$ précède $[2]$. Au deuxième rang, on compare $3$ à $+\infty$. De même $[2]$ précède $[3]$ dès le premier rang. La suite vide vient après toute suite non vide.

### Q5.3

> [!INDICATION]
> Distinguer une flèche montante d’une flèche descendante. Dans quel cas les deux parties sont-elles partenaires ?

> [!INDICATION]
> Pour une descente, repérer le rang où le sommet supprimé a été interrogé. Jusqu’où les deux permutations sont-elles nécessairement identiques ?

> [!INDICATION]
> Une fois les listes comparées, suivre leur évolution le long d’un chemin fermé hypothétique.

#### Solution

Il faut distinguer le numéro d’un sommet et le rang de la question qui porte sur lui. Dans l’exemple donné, les sommets sont demandés dans l’ordre $v_3,v_2,v_1$. Pour $\alpha=\{v_1,v_2\}$, les réponses sont non, oui, oui. La liste associée est donc $[2,3]$.

Notons $L(\gamma)$ la suite $\llbracket\gamma\rrbracket$ des rangs des réponses positives pour $\gamma$. D’après Q5.1, remplacer $\gamma$ par $\breve{\gamma}$ conserve l’ordre des sommets interrogés et inverse seulement la dernière réponse.

Considérons une flèche $\beta\to\alpha$.

**Flèche montante.** On a $\beta\triangleright\alpha$. Par Q5.1, $\breve{\beta}=\alpha$ et $\breve{\alpha}=\beta$. La liste $L(\alpha)$ prolonge $L(\beta)$ par le terme $n$. D’après Q5.2, un prolongement strict précède son préfixe.

**Flèche descendante.** On retire de $\beta$ le sommet interrogé à un certain rang $k$ pour former $\alpha$. Ce rang est strictement inférieur à $n$, sans quoi la paire serait orientée de $\alpha$ vers $\beta$. D’après (‡), les questions coïncident jusqu’à $k$ inclus. Les réponses sont identiques avant $k$. À ce rang, la réponse est positive pour $\beta$ et négative pour $\alpha$.

Ces premières réponses sont conservées quand on inverse la dernière. Après le préfixe commun, le terme suivant de $L(\breve{\beta})$ est donc $k$. À cet endroit, $L(\breve{\alpha})$ s’arrête ou présente un terme strictement plus grand.

Dans les deux cas, on a bien

$$
\boxed{\llbracket\breve{\beta}\rrbracket\prec\llbracket\breve{\alpha}\rrbracket}.
$$

Les paires dont les deux membres appartiennent à $K$ sont disjointes par Q5.1. Chacune relie une face directe au simplexe obtenu en lui ajoutant le dernier sommet interrogé. Elles définissent un champ de vecteurs discret. Un cycle de flèches donnerait par transitivité une liste strictement antérieure à elle-même. **Le champ restreint à $K$ est donc acyclique.**

Reprenons l’exemple pour la flèche montante. La partie $\beta=\{v_2\}$ est appariée à $\alpha=\{v_1,v_2\}$. Après inversion de la réponse finale, la liste associée au départ de la flèche vaut $[2,3]$ et celle associée à son arrivée vaut $[2]$. C’est précisément la comparaison entre un prolongement et son préfixe vue en Q5.2.

> [!METHODE]
> Pour exclure des cycles, il suffit d’associer à chaque sommet du graphe une quantité qui croît strictement le long de chaque flèche. Une suite munie d’un ordre strict convient aussi bien qu’un nombre.

### Q5.4

> [!INDICATION]
> Identifier les simplexes qui perdent leur partenaire quand on restreint le champ à $K$.

> [!INDICATION]
> Comparer les paires ainsi coupées à la définition de l’évasivité. Isoler celle qui pourrait faire intervenir l’ensemble vide.

> [!INDICATION]
> Sommer les inégalités de Q4.4 et utiliser les calculs des deux exemples.

#### Solution

On appelle évasive chacune des deux parties d’une paire dont les membres sont non vides et dont un seul membre est un simplexe. C’est cette définition précise qui détermine le décompte.

Dans le champ de Q5.3, les simplexes critiques sont exactement ceux dont le partenaire dans l’ensemble des parties de $V$ est extérieur à $K$. Soit $C$ leur nombre total et $\varepsilon$ le nombre de ceux dont le partenaire est vide. Par Q5.1, $\varepsilon$ vaut zéro ou un.

Chacun des $C-\varepsilon$ autres simplexes critiques fournit deux parties évasives, à savoir le simplexe lui-même et son partenaire non vide hors de $K$. Les paires sont disjointes et toute partie évasive appartient à l’une d’elles par définition. Le nombre de parties évasives vérifie donc

$$
N_{\text{év}}=2(C-\varepsilon).
$$

Comme $C$ est la somme des $c_p(K)$, les inégalités faibles de Q4.4 donnent

$$
C\ge\sum_{p\in\mathbb N}\beta_p(K).
$$

On peut perdre au plus une paire du fait de l’ensemble vide. Il vient le **théorème de Kahn–Saks–Sturtevant**

$$
\boxed{N_{\text{év}}\ge 2\left(\sum_{p\in\mathbb N}\beta_p(K)-1\right)}.
$$

Dès que la somme des nombres de Betti vaut au moins $2$, il existe une paire évasive pour tout reconnaisseur. Ses deux entrées non vides ont les mêmes réponses aux $n-1$ premières questions et exigent des décisions opposées. Il faut poser la dernière question. **Aucun reconnaisseur efficace n’existe dans ce cas.**

D’après Q2.4 et Q3.5, la somme vaut $2$ pour chacun des complexes de la figure 1. **Ni le complexe de gauche ni celui de droite n’admet de reconnaisseur efficace.** Dans le pire cas, les trois sommets à gauche et les sept sommets à droite doivent tous être interrogés.

**Exemple concret à gauche.** Si l’ordre des questions est fixé à $u,v,w$, l’entrée $uv$ donne deux premières réponses positives. Il faut encore demander si $w$ est présent pour distinguer l’arête $uv$ de la partie $uvw$, qui n’est pas un simplexe. La paire formée du vide et de $\{w\}$ est exclue du décompte. Les deux autres paires relient un sommet à une arête. Il y a donc exactement deux parties évasives dans cet exemple d’ordre, ce qui atteint la borne.

> [!PIEGE]
> L’exception liée au vide relève de la définition de Q5.4. Si l’on doit aussi reconnaître l’entrée vide à l’aide des seules questions, la distinguer d’un singleton peut exiger une question supplémentaire. La preuve d’impossibilité donnée ici utilise deux entrées non vides.

## Bilan

**Du rang au nombre de Betti.** La première méthode consiste à imposer simultanément l’annulation du bord d’une chaîne de degré $p$ et son orthogonalité aux bords des chaînes de degré $p+1$. La seconde calcule les rangs de deux applications consécutives et les retranche au nombre de simplexes du degré étudié. Refaire Q2.4 par ces deux voies permet de contrôler l’ordre des blocs et les signes d’orientation.

**Des contractions aux inégalités de Morse.** Pour justifier une contraction, repérer une face directe qui n’appartient à aucun autre simplexe plus grand. Pour passer aux inégalités fortes, séparer les retraits par paires des retraits isolés et suivre les variations lors de la reconstruction. La somme alternée fait apparaître ce qui reste au dernier degré retenu.

**Des décisions à l’évasivité.** Les réponses avant le premier désaccord déterminent un préfixe commun. C’est ce qui permet à la fois de construire l’appariement, de comparer les listes de Q5.3 et de prouver qu’un programme doit aller jusqu’à la dernière question sur deux entrées de décisions opposées.

**Pour s’entraîner**, reprendre le triangle de gauche avec sa face pleine. On obtient alors un seul nombre de Betti non nul, celui de degré zéro. La borne de Q5.4 devient nulle. Sur les entrées promises non vides, le reconnaisseur peut effectivement accepter sans poser de question, puisque toutes les parties non vides sont des simplexes.

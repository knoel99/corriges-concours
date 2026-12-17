# ENS MP — Mathématiques-informatique 2004 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

Peut-on reconnaître un simplexe sans interroger tous les sommets ? Le sujet donne deux exemples où c'est impossible. Il construit les outils de la preuve à partir du produit scalaire et du théorème du rang.

Les **23 questions** se répartissent en cinq parties.

- **Q1.1 à Q1.6.** Orthogonaliser les colonnes d'une matrice pour calculer la dimension de son noyau.
- **Q2.1 à Q2.4.** Construire les opérateurs de bord et calculer les nombres de Betti du contour d'un triangle.
- **Q3.1 à Q3.5.** Calculer ces nombres à partir du tableau des faces ou en simplifiant le complexe par contractions.
- **Q4.1 à Q4.4.** Déduire les inégalités de Morse d'un ordre de retrait des simplexes.
- **Q5.1 à Q5.4.** Associer un champ acyclique à un programme adaptatif pour compter les entrées évasives.

**Organisation des quatre heures.** On peut consacrer 35 minutes à chacune des deux premières parties, une heure à la troisième, 45 minutes à la quatrième et 55 à la dernière. Il reste dix minutes pour relire les indices et les signes. Les questions 1.4 à 1.6, 2.4, 3.1 et 4.4 sont accessibles en admettant au besoin les résultats précédents, comme le permettent les préliminaires. Prévoir du temps pour les variations de rang en Q3.3 et la comparaison des listes en Q5.3.

On désigne un simplexe par la juxtaposition de ses sommets. Par exemple, $xyz$ désigne le triangle $\{x,y,z\}$. Le chapeau signale le vecteur de base associé à un simplexe.

## Partie 1 — Quelques calculs matriciels

**Rappel de cours.** Pour un vecteur non nul $u$, le projeté orthogonal de $v$ sur la droite $\mathbb R u$ vaut

$$
\operatorname{proj}_{\mathbb R u}(v)=\frac{u\cdot v}{\lVert u\rVert^2}u.
$$

Que se passe-t-il lorsqu'on soustrait successivement plusieurs projections en modifiant le tableau sur place ?

### Q1.1

> [!INDICATION]
> Fixer un indice $i$ et prendre le produit scalaire de la formule de $v'$ avec $v_i$. Combien de termes de la somme peuvent intervenir ?

> [!INDICATION]
> Pour l'égalité des espaces engendrés, localiser la différence des deux derniers vecteurs dans un espace commun aux deux familles.

#### Solution

Posons $F=\operatorname{Vect}(v_1,\ldots,v_{k-1})$. Pour tout indice $i$ de cette famille, on obtient

$$
v_i\cdot v'=v_i\cdot v-\sum_{j=1}^{k-1}\frac{v_j\cdot v}{\lVert v_j\rVert^2}(v_i\cdot v_j).
$$

Seul le terme d'indice $i$ subsiste. Le carré de la norme de $v_i$ s'y simplifie, donc la somme vaut $v_i\cdot v$. Ainsi **$v'$ est orthogonal à chaque $v_i$**.

La somme $f$ des corrections appartient à $F$. L'écriture $v'=v-f$ donne une inclusion entre espaces engendrés, et $v=v'+f$ donne l'autre. Ainsi

$$
\boxed{F+\mathbb R v'=F+\mathbb R v.}
$$

Le raisonnement reste valable lorsque $v$ appartient déjà à $F$. Dans ce cas, $v'$ appartient à la fois à $F$ et à son orthogonal, donc il est nul.

> [!METHODE]
> Remplacer un vecteur d'une famille par ce vecteur augmenté d'une combinaison des autres conserve l'espace engendré. Pour établir la seconde inclusion, il suffit d'inverser l'opération.

### Q1.2

> [!INDICATION]
> Au début du tour $j$, donner un nom à la valeur courante de la colonne $k$. Reconnaître les deux sommes accumulées à la ligne 5 de `GS1`.

> [!INDICATION]
> Comparer le produit scalaire avec la colonne $j$ avant et après les corrections des tours précédents.

#### Solution

Notons $v$ la valeur initiale de la colonne $k$. Au début du tour $j$, appelons $w$ sa valeur courante. La colonne $v_j$ reste fixe. La boucle sur les lignes calcule

$$
s=v_j\cdot w.
$$

$$
x=\lVert v_j\rVert^2.
$$

Si $x=0$, le vecteur $v_j$ est nul. Il n'y a rien à retrancher. Sinon la dernière boucle soustrait à $w$ le vecteur $(s/x)v_j$.

Avant ce tour, seuls des multiples des colonnes d'indices inférieurs à $j$ ont été soustraits. La différence $w-v$ est donc orthogonale à $v_j$. L'accumulateur $s$ vaut bien $v_j\cdot v$.

Notons $J$ l'ensemble des indices des colonnes non nulles précédant la colonne $k$. **Seule la colonne $k$ peut changer.** Sa valeur finale est

$$
\boxed{v-\sum_{j\in J}\frac{v_j\cdot v}{\lVert v_j\rVert^2}v_j.}
$$

Par Q1.1, c'est le projeté de $v$ sur l'orthogonal de l'espace engendré par les colonnes précédentes. Pour $k=1$, la boucle est vide et la colonne reste identique.

> [!PIEGE]
> Lorsqu'une colonne est devenue nulle, elle reste dans le tableau. Le test sur $x$ évite une division par zéro lors des appels suivants.

### Q1.3

> [!INDICATION]
> Énoncer une propriété des $k$ premières colonnes après le tour $k$. Préciser aussi l'état des colonnes qui attendent leur tour.

> [!INDICATION]
> Pour compter le travail, associer les parcours de lignes aux couples d'indices de colonnes effectivement comparées.

#### Solution

Utilisons l'invariant suivant après $k$ tours de `GS`.

1. Les $k$ premières colonnes sont deux à deux orthogonales.
2. Elles engendrent le même sous-espace que les $k$ premières colonnes du tableau initial.
3. Les autres colonnes n'ont pas changé.

Avant tout appel, l'invariant est vrai. Supposons-le établi après $k-1$ tours. La colonne $k$ est encore celle d'entrée. Par Q1.2, elle devient orthogonale aux colonnes précédentes, y compris aux colonnes nulles. Par Q1.1, les soustractions préservent l'espace engendré. Les colonnes suivantes restent intactes, ce qui établit l'invariant au rang $k$.

Après $n$ tours, **les colonnes sont orthogonales et engendrent l'image de la matrice d'entrée**.

Pour un couple $j<k$, un premier parcours des $m$ lignes calcule les deux sommes et un éventuel second effectue la correction. Chaque ligne coûte un nombre borné d'opérations. Le nombre de couples traités est

$$
\sum_{k=1}^{n}(k-1)=\frac{n(n-1)}2.
$$

Avec les initialisations et la boucle principale, le coût pour $m,n$ positifs est

$$
\boxed{O(n^2m).}
$$

### Q1.4

> [!INDICATION]
> Quelle sous-famille du tableau final est à la fois libre et génératrice de l'image ? Appliquer ensuite le théorème du rang à la matrice d'entrée.

#### Solution

Une famille orthogonale de vecteurs non nuls est libre. Dans une combinaison linéaire nulle, prendre le produit scalaire avec un vecteur de la famille prouve que son coefficient est nul.

Après `GS`, ôter les colonnes nulles ne modifie pas l'espace engendré. Les $r$ colonnes restantes forment donc une base de $\operatorname{Im}A$. Or le domaine de $A$ est de dimension $n$, d'où

$$
\boxed{\dim\ker A=n-r.}
$$

On peut ainsi compter directement les colonnes nulles. Pour chacune, on teste si la somme des carrés des $m$ coefficients est nulle. Cela ajoute $O(mn)$ opérations aux $O(n^2m)$ de `GS`. Le total reste **$O(n^2m)$**.

> [!PIEGE]
> Les opérations de `GS` conservent l'image et la dimension du noyau. Le noyau lui-même peut changer. Pour la matrice ligne $\begin{pmatrix}1&1\end{pmatrix}$, son équation passe de $x+y=0$ à $x=0$.

### Q1.5

> [!INDICATION]
> Écrire le théorème du rang pour la matrice et pour sa transposée. Repérer la quantité qui a la même valeur dans les deux écritures.

#### Solution

La transposée a $m$ colonnes de hauteur $n$. Si $z$ d'entre elles sont nulles après `GS`, son rang vaut $m-z$. C'est aussi le rang de $A$. Le domaine de $A$ étant de dimension $n$, on a

$$
\boxed{\dim\ker A=n-m+z.}
$$

Former la transposée coûte $O(mn)$, puis la question précédente avec les rôles des dimensions échangés donne un coût de **$O(m^2n)$** pour des dimensions positives.

Si une matrice de deux lignes et cinq colonnes est de rang deux, sa transposée a un noyau nul. La formule redonne bien trois pour la dimension du noyau de la matrice initiale.

### Q1.6

> [!INDICATION]
> Dans le coût de `GS`, distinguer la dimension qui intervient au carré et celle qui mesure la longueur d'un parcours.

#### Solution

Pour minimiser le nombre de couples de colonnes, on traite $A$ si $n\le m$, sa transposée sinon. Dans les deux cas, on compte les colonnes non nulles pour obtenir le rang.

```text
DimensionNoyau(A, m, n)
    si m = 0 ou n = 0 alors retourner n
    si n ≤ m alors
        T ← A
        h ← m
        l ← n
    sinon
        T ← transposée(A)
        h ← n
        l ← m
    GS(T, h, l)
    r ← 0
    pour j de 1 à l faire
        s ← 0
        pour i de 1 à h faire
            s ← s + T[i,j] × T[i,j]
        si s ≠ 0 alors r ← r + 1
    retourner n − r
```

Le tableau de travail a `l` colonnes de hauteur `h`. Le calcul demande $O(l^2h)$ opérations, transposition et comptage compris. Pour des dimensions positives, cela donne

$$
\boxed{O\bigl(\min(m,n)^2\max(m,n)\bigr).}
$$

Si l'une des dimensions est nulle, la matrice représente l'application nulle. Le premier test renvoie alors la dimension du domaine en temps constant.

> [!METHODE]
> Pour réutiliser cet algorithme, conserver le nombre de colonnes de la matrice initiale jusqu'au retour. C'est particulièrement utile quand on empile des blocs de hauteurs différentes en Q3.2.

## Partie 2 — Complexes simpliciaux et homologie

Un simplexe de dimension $p$ a $p+1$ sommets. Le complexe contient toutes ses faces non vides. La réciproque est fausse, comme le montre le contour du triangle de gauche.

**Rappel de cours.** Dans un espace euclidien, la dimension de l'orthogonal d'un sous-espace est la dimension ambiante diminuée de celle du sous-espace. En Q2.3, l'espace ambiant sera celui des cycles.

### Q2.1

> [!INDICATION]
> Repérer les deux sommets à supprimer dans la liste initiale, numérotée à partir de zéro. Observer ce qui arrive à l'indice du second quand on commence par le premier.

#### Solution

Les sommets $x_0,\ldots,x_p$ d'$\alpha$ sont rangés par ordre croissant. Fixons $i<j$.

- Retirer $x_j$ laisse $x_i$ à l'indice $i$.
- Retirer $x_i$ déplace $x_j$ à l'indice $j-1$ puisqu'il perd un prédécesseur.

Dans les deux cas, il reste exactement $\alpha\setminus\{x_i,x_j\}$. Ainsi

$$
\boxed{\partial_{p-1}^i\partial_p^j\alpha=\partial_{p-1}^{j-1}\partial_p^i\alpha.}
$$

Dans $bcd$, retirer le dernier sommet puis le premier laisse $c$. Si l'on retire d'abord $b$, le sommet $d$ passe à l'indice $1$.

Pour $p=1$, il ne reste que l'ensemble vide après les deux retraits. L'identité ensembliste vaut encore.

### Q2.2

> [!INDICATION]
> Par linéarité, choisir un seul vecteur de base. Dans le double développement, regrouper les termes selon la paire de sommets qu'ils font disparaître.

> [!INDICATION]
> Calculer les deux signes avec les indices utilisés au moment de chaque suppression. Traiter séparément le cas où le premier bord est une chaîne de sommets.

#### Solution

Pour $p\ge1$, le bord d'un vecteur de base est donné par la somme alternée

$$
d_p(\widehat\alpha)=\sum_{i=0}^p(-1)^i\widehat{\partial_p^i\alpha}.
$$

Sur le triangle $bcd$, par exemple, on obtient

$$
d_2(\widehat{bcd})=\widehat{cd}-\widehat{bd}+\widehat{bc}.
$$

Le bord de chaque arête est le sommet final moins le sommet initial. Les trois différences se compensent, car chaque sommet intervient avec les deux signes.

Supposons $p\ge2$ et fixons $i<j$. Retirer $x_j$ puis $x_i$ donne le signe $(-1)^{j+i}$. Dans l'ordre inverse, Q2.1 donne le même vecteur de base avec le signe $(-1)^{i+j-1}$. Toutes les contributions du double bord se regroupent ainsi en paires qui s'annulent.

Pour $p=1$, le premier bord est dans $C_0$ et $d_0$ est nul par définition. Dans tous les cas, par linéarité,

$$
\boxed{d_{p-1}\circ d_p=0.}
$$

Chaque élément de l'image de $d_p$ est donc annulé par $d_{p-1}$, soit

$$
\boxed{\operatorname{Im}d_p\subseteq\ker d_{p-1}.}
$$

> [!PIEGE]
> Le retrait du seul sommet d'un singleton donne l'ensemble vide en Q2.1. En Q2.2, l'espace $C_{-1}$ est réduit au vecteur nul. Il n'y a donc aucun vecteur de base associé au vide.

### Q2.3

> [!INDICATION]
> Appliquer le théorème du rang à $d_p$, puis décomposer son noyau en deux sous-espaces orthogonaux.

> [!INDICATION]
> Former la somme alternée des dimensions. Pour un rang fixé, repérer les deux degrés auxquels il intervient.

#### Solution

Notons $f_p=|K_p|$ et $r_p=\operatorname{rg}d_p$. L'espace $C_p$ a dimension $f_p$. Les cycles formant le noyau de $d_p$, le théorème du rang donne

$$
\dim Z_p=f_p-r_p.
$$

Par Q2.2, les bords de chaînes du degré supérieur sont des cycles. À l'intérieur de $Z_p$, le sujet définit $H_p$ comme l'orthogonal de $B_p=\operatorname{Im}d_{p+1}$. On a donc

$$
Z_p=B_p\oplus H_p.
$$

Comme $B_p$ est de dimension $r_{p+1}$, on en tire la formule de calcul

$$
\boxed{\beta_p=f_p-r_p-r_{p+1}.}
$$

Dans la somme alternée des effectifs, les deux premiers termes donnent

$$
f_0-f_1=(\beta_0+r_0+r_1)-(\beta_1+r_1+r_2).
$$

Le rang $r_1$ disparaît. Tout $r_q$ pour $q\ge1$ intervient avec les signes opposés de deux degrés consécutifs. Comme $r_0$ est nul et que les sommes sont finies, il reste

$$
\boxed{\chi(K)=\sum_{p\ge0}(-1)^p\beta_p.}
$$

> [!METHODE]
> Pour calculer un nombre de Betti, partir du nombre de simplexes au degré considéré. Retrancher le rang du bord qui part de ce degré, puis le rang du bord qui y arrive. Cette distinction sera utile lors de l'ajout d'un simplexe en Q3.3.

### Q2.4

> [!INDICATION]
> Dresser la liste des simplexes réellement présents à gauche de la figure 1. Écrire chaque bord d'arête dans la base des sommets, avec l'orientation donnée par l'ordre.

#### Solution

Les sommets sont $u,v,w$ dans cet ordre. Les arêtes sont $uv,uw,vw$ et le triangle n'est pas rempli. Ainsi $f_0$ et $f_1$ valent chacun trois. Tous les effectifs suivants sont nuls.

Dans $uv$, supprimer le sommet d'indice zéro laisse $v$ avec le signe positif. Supprimer celui d'indice un laisse $u$ avec le signe négatif. On remplit ainsi les trois colonnes dans l'ordre des arêtes ci-dessus et on obtient

$$
d_1=\begin{pmatrix}
-1&-1&0\\
1&0&-1\\
0&1&1
\end{pmatrix}.
$$

Les deux dernières lignes montrent que les deux premières colonnes sont indépendantes. La différence de la deuxième et de la première donne la troisième. Ainsi $r_1=2$. Comme $d_0$ est nul et qu'il n'y a aucun triangle, tous les autres rangs sont nuls.

En degré zéro, les trois sommets forment une base des cycles et les bords d'arêtes engendrent un sous-espace de dimension deux. En degré un, la droite des cycles est engendrée par

$$
z=\widehat{uv}-\widehat{uw}+\widehat{vw}.
$$

Ce vecteur n'est pas un bord puisque $C_2$ est nul. La formule de Q2.3 donne

$$
\boxed{(\beta_0,\beta_1,\beta_2,\ldots)=(1,1,0,\ldots).}
$$

Les trois sommets compensent les trois arêtes, d'où **$\chi(K)=0$**, en accord avec Q2.3.

> [!PIEGE]
> Ajouter le triangle plein introduirait précisément $z$ comme bord de la nouvelle face. La matrice $d_1$ resterait identique, mais le rang de $d_2$ passerait de zéro à un.

## Partie 3 — Calcul des nombres de Betti

Le tableau des faces donne accès aux matrices de bord. Les contractions fourniront une autre voie, sans calcul matriciel.

**Rappel de cours.** Les colonnes d'une matrice sont les images des vecteurs de base. Dans des bases orthonormées, prendre le produit scalaire avec chacune de ces colonnes revient à multiplier par la transposée.

### Q3.1

> [!INDICATION]
> Écrire séparément les deux conditions imposées à un élément de $H_p$. Pour l'orthogonalité, faire intervenir un vecteur arbitraire de $C_{p+1}$.

#### Solution

Un élément $x$ de $H_p$ est un cycle, donc $d_px=0$. Il est aussi orthogonal à tout bord de la forme $d_{p+1}y$. Or, pour tout $y\in C_{p+1}$,

$$
x\cdot(d_{p+1}y)=(d_{p+1}^{\mathsf T}x)\cdot y.
$$

L'annulation pour tout $y$ équivaut à $d_{p+1}^{\mathsf T}x=0$. Pour le sens direct, prendre pour $y$ ce vecteur lui-même et obtenir le carré de sa norme.

Les deux matrices ont autant de colonnes que $C_p$ a de vecteurs de base. Les deux conditions s'écrivent donc ensemble sous la forme

$$
\boxed{H_p=\ker\begin{pmatrix}d_{p+1}^{\mathsf T}\\ d_p\end{pmatrix}.}
$$

> [!METHODE]
> Lorsque plusieurs conditions linéaires homogènes portent sur la même inconnue, on peut rassembler les lignes des systèmes. Le noyau de la matrice obtenue est l'intersection des noyaux.

### Q3.2

> [!INDICATION]
> Donner une signification à chaque ligne et à chaque colonne du tableau final. Identifier le bloc où un simplexe de dimension supérieure fournit une ligne entière.

> [!INDICATION]
> Suivre la contribution de la face numéro $i$ d'un simplexe numéroté $j$. Distinguer le numéro de la face dans sa propre dimension et sa position dans le tableau empilé.

#### Solution

Notons $a=c[p-1]$, $b=c[p]$ et $h=c[p+1]$. Les effectifs hors de $[0,n]$ valent zéro par convention. Le programme teste les indices avant tout accès.

| Bloc | Nombre de lignes | Nombre de colonnes | Place du signe de la face $i$ du simplexe $j$ |
|---|---|---|---|
| $d_{p+1}^{\mathsf T}$ | $h$ | $b$ | Ligne $j$, colonne `face[p+1,j,i]` |
| $d_p$ | $a$ | $b$ | Ligne `h+face[p,j,i]`, colonne $j$ |

Le tableau total a $m=a+h$ lignes. Dans chaque bord, la face d'indice zéro reçoit le signe positif, puis le signe alterne. Les numéros de simplexes commencent à un.

```text
Betti(n, c, face, p)
    si p > n alors retourner 0
    b ← c[p]
    si b = 0 alors retourner 0
    a ← 0
    h ← 0
    si p > 0 alors a ← c[p−1]
    si p < n alors h ← c[p+1]
    m ← a + h
    si m = 0 alors retourner b
    allouer A de m lignes et b colonnes
    pour i de 1 à m faire
        pour j de 1 à b faire
            A[i,j] ← 0
    pour j de 1 à h faire
        s ← 1
        pour i de 0 à p+1 faire
            A[j,face[p+1,j,i]] ← s
            s ← −s
    si p > 0 alors
        pour j de 1 à b faire
            s ← 1
            pour i de 0 à p faire
                A[h+face[p,j,i],j] ← s
                s ← −s
    retourner DimensionNoyau(A, m, b)
```

**Vérification des indices.** À droite de la figure 1, en degré un, le tableau a neuf colonnes d'arêtes et neuf lignes, deux pour les triangles puis sept pour les sommets. Les faces de $bcd$ portent les numéros $4,3,2$ dans l'ordre des suppressions. Celles de $def$ portent les numéros $8,7,6$. On obtient en haut du tableau

$$
d_2^{\mathsf T}=\begin{pmatrix}
0&1&-1&1&0&0&0&0&0\\
0&0&0&0&0&1&-1&1&0
\end{pmatrix}.
$$

La première colonne correspond à l'arête $ab$. On écrit le signe positif à la ligne $2+2$ pour $b$. Le signe négatif va à la ligne $2+1$ pour $a$. Le décalage protège les deux lignes des triangles.

**Correction.** Les faces d'un même simplexe ont des numéros distincts. Chaque coefficient non nul est donc écrit une fois à la bonne place. Ailleurs les zéros subsistent. Par Q3.1, `DimensionNoyau` renvoie **$\beta_p$**.

En degré zéro, le bloc inférieur est vide. Au degré $n$, le bloc supérieur est vide. Si les deux sont vides, le noyau est tout $C_p$. Si $p>n$ ou si $b=0$, cet espace est nul.

**Coût.** Après les $mb$ mises à zéro, on écrit $(p+2)h$ signes en haut. Si $p>0$, on écrit aussi $(p+1)b$ signes en bas. Les écritures de signes concernent des cases distinctes. Leur nombre ne dépasse donc pas $mb$.

Posons $s=\min(m,b)$ et $t=\max(m,b)$. `GS` examine $s(s-1)/2$ couples de colonnes en parcourant chaque fois les $t$ lignes, même si une colonne est nulle. Pour $s=1$, la construction coûte déjà un temps proportionnel à $t$. Par Q1.6, pour des dimensions positives, le coût total est de l'ordre de

$$
\boxed{\min(m,b)^2\max(m,b).}
$$

Les sorties précédant l'allocation sont de coût constant.

> [!PIEGE]
> La ligne du premier bloc est indexée par le simplexe du degré supérieur. Un remplissage par colonnes dans les deux blocs oublierait la transposition. L'exemple donne une matrice totale carrée, ce qui peut masquer une erreur d'indices.

### Q3.3

> [!INDICATION]
> Reprendre la formule de Q2.3 et dresser la liste des effectifs et des rangs susceptibles de varier quand on ajoute $\gamma$.

> [!INDICATION]
> Pour le bord partant du degré de $\gamma$, étudier la dépendance d'une nouvelle colonne. Pour le bord arrivant à ce degré, chercher si un ancien simplexe pouvait avoir $\gamma$ comme face.

#### Solution

Posons $p=\dim\gamma$. L'hypothèse porte sur les sous-ensembles stricts **non vides**. Plaçons $\widehat\gamma$ à la fin de la base de degré $p$. L'effectif $f_p$ est le seul qui varie, en augmentant d'une unité.

On ajoute à $d_p$ la colonne

$$
u=d'_p(\widehat\gamma).
$$

Ce bord est dans l'ancien $C_{p-1}$ puisque les faces étaient déjà présentes. Aucun simplexe de $K$ ne peut contenir $\gamma$, sinon la fermeture par faces imposerait sa présence. La ligne ajoutée à $d_{p+1}$ est donc nulle. Les autres matrices restent inchangées.

**Premier cas.** Si $u\in\operatorname{Im}d_p$, la nouvelle colonne est combinaison des anciennes. Aucun rang ne change. Dans la formule de Q2.3, seul $f_p$ augmente. Ainsi

$$
\boxed{\beta'_p=\beta_p+1.}
$$

Les autres nombres de Betti sont inchangés. Pour voir le cycle créé, choisissons $x\in C_p(K)$ tel que $d_px=u$. On a

$$
d'_p(\widehat\gamma-x)=0.
$$

Cette chaîne de degré $p$ ne peut être un bord puisqu'elle a une coordonnée égale à un sur le nouveau simplexe. Pour $p=0$, la colonne $u$ est nulle et l'on est toujours dans ce premier cas.

**Second cas.** Si $u\notin\operatorname{Im}d_p$, alors $p\ge1$. La hausse d'une unité du rang $r_p$ compense celle de $f_p$ au degré $p$. Au degré précédent, seul le rang du bord arrivant à ce degré augmente. Ainsi

$$
\boxed{\beta'_{p-1}=\beta_{p-1}-1.}
$$

Aucun autre nombre de Betti ne change.

> [!METHODE]
> Sur trois sommets, deux arêtes consécutives forment un chemin. Ajouter l'arête qui le ferme crée un cycle de degré un. Ajouter ensuite le triangle plein fait de ce cycle un bord. Ce sont les deux cas de la question, appliqués successivement avec des degrés différents.

### Q3.4

> [!INDICATION]
> Reconstruire $K'$ en deux ajouts à partir de $K$. Lequel peut-on effectuer en premier en respectant la fermeture par faces ?

> [!INDICATION]
> Isoler dans le bord de $\beta$ le terme porté par $\alpha$. D'une part prendre le bord de cette décomposition, d'autre part examiner la coordonnée d'$\alpha$ dans les anciens bords.

#### Solution

Posons $r=\dim\alpha$. Toutes les faces strictes non vides d'$\alpha$ sont dans $K'$ et distinctes des deux simplexes retirés, donc dans $K$. Ainsi $L=K\cup\{\alpha\}$ est un complexe. En revanche, $K\cup\{\beta\}$ contient $\beta$ sans sa face directe $\alpha$ et ne forme donc pas un complexe.

La face $\alpha$ intervient une seule fois dans le bord de $\beta$. Les autres faces directes appartiennent à $K$. On écrit donc

$$
d_{r+1}^{K'}\widehat\beta=\varepsilon\widehat\alpha+z,
$$

où $\varepsilon\in\{-1,1\}$ et $z\in C_r(K)$.

**Ajout d'$\alpha$.** Prenons le bord de cette égalité. Le membre de gauche s'annule par Q2.2. Le bord de $z$ se calcule déjà dans $K$. Celui de $\widehat\alpha$ se calcule dans $L$. Comme $\varepsilon$ est son propre inverse,

$$
d_r^L\widehat\alpha=-\varepsilon d_r^K z.
$$

Le nouveau bord appartient donc à l'ancienne image. Par Q3.3, $\alpha$ crée un cycle et le nombre de Betti de degré $r$ augmente d'une unité.

**Ajout du second simplexe.** Les simplexes de degré $r+1$ de $L$ sont dans $K$. Aucun ne contient $\alpha$. Tous leurs bords ont une coordonnée nulle sur $\widehat\alpha$. Le bord de $\beta$, de coordonnée $\varepsilon$, est donc hors de l'image de $d_{r+1}^L$. Par Q3.3, le nombre de Betti de degré $r$ diminue d'une unité.

Les deux modifications se compensent. Pour chaque degré $q$, on a

$$
\boxed{\beta_q(K')=\beta_q(K).}
$$

> [!METHODE]
> Dans la figure 2, on peut refaire le raisonnement avec l'arête $ef$ et le triangle $def$. Au retour, l'arête ferme le chemin de $e$ à $f$ passant par $d$. Le triangle apporte ensuite le bord qui manquait.

### Q3.5

> [!INDICATION]
> Commencer par la contraction dessinée à la figure 2. Après chaque retrait, chercher un sommet porté par une seule arête ou une arête portée par un seul triangle.

#### Solution

Par Q3.4, une contraction comme son inverse conserve les nombres de Betti. L'égalité se transmet le long d'une suite finie, donc **les complexes simplement homotopes ont les mêmes nombres de Betti**.

Dans le complexe de droite, les triangles pleins sont $bcd$ et $def$. Les arêtes supplémentaires sont $ab,ce,eg$. Le triangle central $cde$ n'est pas rempli. Voici une suite de contractions.

| Face retirée | Simplexe retiré avec elle | Validité au moment du retrait |
|---|---|---|
| $ef$ | $def$ | Seul ce triangle contient l'arête $ef$. |
| $f$ | $df$ | L'arête $ef$ a disparu. |
| $g$ | $eg$ | Le sommet $g$ n'a que le voisin $e$. |
| $a$ | $ab$ | Le sommet $a$ n'a que le voisin $b$. |
| $bd$ | $bcd$ | L'arête $bd$ n'est dans aucun autre triangle. |
| $b$ | $bc$ | Les arêtes $ab$ et $bd$ ont disparu. |

Il reste $c,d,e$ et les trois côtés $cd,ce,de$. En identifiant ces sommets à ceux de Q2.4 dans l'ordre, on retrouve les mêmes matrices de bord. On en déduit

$$
\boxed{(\beta_0,\beta_1,\beta_2,\ldots)=(1,1,0,\ldots).}
$$

Les effectifs initiaux donnent directement **$\chi(K)=0$**, puisque les sept sommets et les deux triangles compensent les neuf arêtes.

**Vérification par les rangs.** Les colonnes de $d_1$ ont une somme nulle, donc son rang est au plus six. Les arêtes $ab,bc,cd,de,df,eg$ forment un arbre reliant les sept sommets. Leurs bords sont indépendants. Dans une relation nulle, la coordonnée d'un sommet terminal impose un coefficient nul pour son unique arête. On retire ce sommet et cette arête et on recommence. Le rang vaut donc six. Les deux bords de triangles sont indépendants car leurs supports sont disjoints. On retrouve bien une dimension en degré un en retranchant six puis deux aux neuf arêtes.

## Partie 4 — Champs de vecteurs discrets

Le champ apparie certains simplexes à une face directe, sans utiliser deux fois le même simplexe. Une incidence appariée est orientée de la face vers le simplexe, les autres du simplexe vers la face. Un simplexe sans partenaire est **critique**. Un sous-complexe **normal** garde ensemble les deux membres de chaque paire qui le rencontre.

**Rappel de cours.** Dans un graphe orienté fini sans circuit, on ne peut pas remonter indéfiniment une chaîne de prédécesseurs. Ici, le choix admis de $\alpha_{\max}$ porte sur les simplexes de dimension maximale et tient compte de tous les chemins orientés entre eux.

### Q4.1

> [!INDICATION]
> Utiliser successivement la normalité et la dimension maximale pour situer le partenaire d'$\alpha$.

> [!INDICATION]
> S'il restait un autre simplexe contenant strictement ce partenaire, quel serait le sens de l'incidence qui les relie ? Prolonger le chemin ainsi obtenu.

#### Solution

Soit $\alpha=\alpha_{\max}(K')$ de dimension $q$. Par normalité, tout partenaire $\beta$ d'$\alpha$ appartient aussi à $K'$. Une paire relie deux dimensions consécutives. Si la flèche appariée partait d'$\alpha$, son extrémité aurait dimension $q+1$ dans $K'$, ce qui est impossible. Donc

$$
\boxed{\beta\triangleright\alpha.}
$$

Ainsi $\beta$ a dimension $q-1$. Vérifions la fermeture par faces après le retrait.

- Aucun simplexe de $K'$ ne contient strictement $\alpha$ par maximalité de sa dimension.
- Si $\gamma\in K'$ contient strictement $\beta$, il est de dimension $q$. S'il diffère d'$\alpha$, son incidence avec $\beta$ est descendante car la face est déjà appariée. On peut alors aller de $\gamma$ à $\alpha$ en passant par $\beta$. Un tel chemin entre simplexes de dimension maximale contredit le choix d'$\alpha_{\max}$.

On peut donc retirer la paire entière sans supprimer de face nécessaire ni séparer une autre paire. **$K'\setminus\{\alpha,\beta\}$ est un sous-complexe normal.**

> [!PIEGE]
> La dimension maximale d'$\alpha$ suffit pour écarter une coface d'$\alpha$. Pour écarter une autre coface de $\beta$, c'est la condition sur les chemins qui intervient.

### Q4.2

> [!INDICATION]
> Vérifier séparément les deux propriétés à conserver. L'une concerne les inclusions de faces et l'autre les paires du champ.

#### Solution

Par maximalité de sa dimension, $\alpha$ n'est face d'aucun simplexe conservé. Son retrait préserve donc la fermeture par faces.

Comme $\alpha$ est critique, son retrait ne sépare aucune paire. **$K'\setminus\{\alpha\}$ est encore un sous-complexe normal.**

### Q4.3

> [!INDICATION]
> Vider le sous-complexe en utilisant les deux questions précédentes. Pour exploiter Q3.3, dans quel sens faut-il ensuite parcourir la suite des sous-complexes ?

> [!INDICATION]
> Suivre la différence entre les deux sommes alternées avec une borne supérieure $m$ fixée. Si deux degrés voisins sont modifiés, examiner les positions possibles de $m$ par rapport à ces degrés.

#### Solution

Pour un sous-complexe normal $L$, $c_p(L)$ compte les simplexes critiques **de dimension $p$**. La normalité garantit que le champ restreint à $L$ a exactement pour critiques ceux du champ initial qui sont dans $L$.

Fixons $m$ et soustrayons le membre de droite de l'inégalité voulue à son membre de gauche. Appelons cette différence

$$
D_m(L)=\sum_{p=0}^m(-1)^{m-p}\bigl(c_p(L)-\beta_p(L)\bigr).
$$

**Construction de la suite.** Dans $K'$ puis dans chaque sous-complexe restant, retirons $\alpha_{\max}$ avec son partenaire s'il en a un, seul sinon. Q4.1 et Q4.2 autorisent chaque nouvelle étape. Le nombre de simplexes décroît strictement. On atteint donc le vide, où tous les $D_m$ sont nuls. Relisons la suite en sens inverse.

**Réinsertion d'une paire.** L'inverse d'une contraction conserve les nombres de Betti par Q3.4. Les deux nouveaux simplexes sont appariés, donc aucun critique n'apparaît.

**Réinsertion d'un critique de degré $q$.** Ses faces strictes non vides étaient présentes juste après son retrait. On est donc dans les conditions de Q3.3. Le nombre $c_q$ augmente d'une unité.

- Si l'ajout crée un cycle, $\beta_q$ augmente aussi d'une unité. Tous les écarts $c_p-\beta_p$ sont inchangés.
- Sinon, $q\ge1$ et $\beta_{q-1}$ diminue d'une unité. Il y a alors deux hausses d'une unité dans la suite des écarts, aux degrés $q-1$ et $q$.

Dans ce dernier cas, la position de la borne $m$ commande l'effet sur la somme.

| Borne de la somme | Termes modifiés pris en compte | Variation de $D_m$ |
|---|---|---|
| $m<q-1$ | Aucun | $0$ |
| $m=q-1$ | Seulement celui de degré $q-1$, avec le signe positif | $1$ |
| $m\ge q$ | Les deux, avec signes opposés | $0$ |

Ainsi $D_m(K')$ compte les réinsertions de critiques de degré $m+1$ qui ne créent pas de cycle. Cette quantité est positive ou nulle, ce qui donne les **inégalités de Morse**

$$
\boxed{\sum_{p=0}^m(-1)^{m-p}c_p(K')\ge \sum_{p=0}^m(-1)^{m-p}\beta_p(K').}
$$

**Égalité de Morse.** Les membres d'une paire ont des dimensions consécutives. Leurs contributions à la caractéristique d'Euler se compensent. On a donc

$$
\boxed{\chi(K')=\sum_{p\ge0}(-1)^pc_p(K').}
$$

> [!METHODE]
> Pour vérifier un signe dans une somme alternée partielle, isoler son dernier terme. Ici son signe est toujours positif. C'est ce qui fixe le sens de l'inégalité lorsque seul le degré inférieur des deux degrés modifiés est retenu.

### Q4.4

> [!INDICATION]
> Appliquer Q4.3 au complexe entier. Chercher à éliminer tous les termes antérieurs au degré $p$ à l'aide de la somme arrêtée un degré plus tôt.

#### Solution

Le complexe $K$ est normal puisque tous les partenaires sont dans $K$. Appliquons-lui Q4.3. Pour $p\ge1$, les contributions des degrés précédents ont des signes opposés dans $D_p(K)$ et $D_{p-1}(K)$. En posant $D_{-1}(K)=0$, on a aussi au degré zéro l'identité

$$
D_p(K)+D_{p-1}(K)=c_p(K)-\beta_p(K).
$$

Les deux termes de gauche étant positifs ou nuls, on obtient les **inégalités de Morse faibles**

$$
\boxed{c_p(K)\ge\beta_p(K).}
$$

Dans le diagramme (3), les sommets critiques sont $c,d,e$ et les arêtes critiques sont $cd,ce,de$. Aucun triangle n'est critique. Les effectifs trois et trois majorent bien les deux premiers nombres de Betti, qui valent chacun un. Cet exemple montre que les inégalités faibles peuvent être strictes dans plusieurs degrés à la fois.

## Partie 5 — Évasivité

On interroge les sommets un à un pour savoir si l'entrée $\alpha$ appartient à $K$. L'ordre des questions peut dépendre des réponses déjà reçues. Le sujet associe à chaque entrée une permutation $\sigma_\alpha$ des indices des sommets. Le sommet interrogé au rang $i$ est $v_{\sigma_\alpha(i)}$.

**Rappel de cours.** Dans un arbre de décision déterministe, des réponses identiques entraînent le même choix de question suivante. On mémorise les réponses pour éviter les répétitions. Après un arrêt anticipé, on peut compléter la permutation par les indices inutilisés en ordre croissant sans poser de question supplémentaire. La propriété $(\ddagger)$ formalise la coïncidence des préfixes.

### Q5.1

> [!INDICATION]
> Considérer deux parties qui diffèrent par un seul sommet. Regarder à quel rang ce sommet est interrogé pour la plus grande des deux parties.

> [!INDICATION]
> Appliquer $(\ddagger)$ à ce rang. Exploiter l'observation aussi dans le cas où le dernier sommet interrogé est absent de l'entrée de départ.

#### Solution

Supposons que $B$ s'obtienne en retirant un sommet $x$ à $A$. Soit $k$ le rang de $x$ dans la permutation de $A$. Par $(\ddagger)$, les permutations ont les mêmes $k$ premiers termes. Le sommet $x$ a donc aussi le rang $k$ pour $B$.

**Existence.** Notons $t_\alpha=v_{\sigma_\alpha(n)}$ le dernier sommet de la permutation associée à $\alpha$. Posons

$$
\check\alpha=\alpha\mathbin{\Delta}\{t_\alpha\}.
$$

On retire $t_\alpha$ s'il est présent et on l'ajoute sinon. Dans les deux cas, ce sommet occupe le même rang pour les deux parties, donc le rang $n$. Les deux permutations sont identiques. La définition de $\triangleright$ apparie donc la plus petite partie à la plus grande.

**Unicité.** Dans toute paire, le sommet qui fait la différence vient en dernier dans la permutation de la plus grande partie, donc aussi dans celle de la plus petite. Pour une paire contenant $\alpha$, seul $t_\alpha$ convient. Ainsi

$$
\boxed{\beta=\check\alpha\ \text{est l'unique partenaire de }\alpha.}
$$

Un second basculement du même sommet redonne l'entrée initiale. On a donc une involution sans point fixe sur l'ensemble des parties de $V$.

> [!PIEGE]
> La propriété $(\ddagger)$ est formulée pour un retrait. Si le dernier sommet est absent d'$\alpha$, partir de la partie agrandie et y chercher le rang du sommet ajouté. Il faut justifier que ce rang est bien le dernier.

### Q5.2

> [!INDICATION]
> Comparer d'abord deux suites dont l'une est un préfixe strict de l'autre. Choisir un symbole de fin qui permette d'utiliser la comparaison lexicographique habituelle.

#### Solution

Prolongeons chaque suite finie par une infinité de symboles $+\infty$, plus grands que tous les entiers. Comparons les prolongements à leur premier désaccord.

Un désaccord entre entiers se traite comme dans l'énoncé. Si la seconde suite a longueur $j-1$, son terme au rang $j$ vaut désormais $+\infty$ et dépasse tout entier de la première. Ainsi **un prolongement strict précède son préfixe**. Par exemple, $[2,3]\prec[2]$ et $[2]\prec[\,]$.

Une suite ne diffère jamais d'elle-même, d'où l'irréflexivité.

Supposons $A\prec B$ et $B\prec C$. Notons $i$ et $j$ les rangs respectifs des premiers désaccords. Les trois prolongements coïncident jusqu'au plus petit de ces indices exclu.

- Si $i<j$, la première inégalité subsiste au premier désaccord car $B$ et $C$ y coïncident.
- Si $j<i$, la seconde inégalité subsiste au premier désaccord car $A$ et $B$ y coïncident.
- Si $i=j$, les deux inégalités strictes portent sur le même rang et se composent dans l'ensemble ordonné des symboles.

Dans les trois cas, $A\prec C$. On a donc **un ordre strict**.

### Q5.3

> [!INDICATION]
> Écrire la liste des rangs des réponses positives d'une partie et celle de sa partenaire. Quelle position de la permutation peut fournir un terme différent ?

> [!INDICATION]
> Distinguer une montée et une descente. Dans une descente, repérer le rang du sommet qui disparaît et justifier sa position par rapport à la dernière question.

#### Solution

Notons $L(\alpha)$ la liste $[\![\alpha]\!]$ des rangs des réponses positives. Avec l'ordre $v_3,v_2,v_1$ et l'entrée $\{v_1,v_2\}$, on obtient $[2,3]$. Pour la partenaire on obtient $[2]$.

Par Q5.1, seule la dernière réponse est inversée, donc seul le terme $n$ est ajouté ou retiré.

Soit une flèche de $\beta$ vers $\alpha$.

**Montée.** Si $\beta\triangleright\alpha$, alors $\check\beta=\alpha$ et $\check\alpha=\beta$. La plus grande partie contient en plus le dernier sommet de la permutation. Ainsi $L(\check\beta)$ prolonge $L(\check\alpha)$ par $n$ et la précède au sens de Q5.2.

**Descente.** On retire un sommet $x$ à $\beta$ pour obtenir $\alpha$. Soit $k$ son rang pour $\beta$. On a $k<n$ car le retrait du dernier sommet donnerait une incidence appariée et donc une montée depuis $\alpha$.

D'après $(\ddagger)$, les questions coïncident jusqu'à $k$ inclus. Avant $k$, les réponses sont les mêmes, car seul $x$ distingue les deux entrées. Au rang $k$, la réponse est positive pour $\beta$ et négative pour $\alpha$. Passer aux partenaires ne touche aucune de ces réponses puisque $k<n$.

Après les termes communs strictement inférieurs à $k$, la liste $L(\check\beta)$ continue par $k$. L'autre s'achève ou continue par un rang strictement supérieur.

Ainsi, sur **chaque flèche** de $\beta$ vers $\alpha$,

$$
\boxed{L(\check\beta)\prec L(\check\alpha).}
$$

Un circuit est impossible par transitivité et irréflexivité. Dans $K$, les paires conservées restent disjointes et relient un simplexe à une face directe. Les incidences internes gardent leur orientation. **Le champ sur $K$ est donc acyclique.**

> [!METHODE]
> Pour exclure les circuits, chercher une quantité strictement croissante sur toute flèche. Elle peut prendre ses valeurs dans un ensemble de listes. La transitivité et l'irréflexivité suffisent, sans qu'il soit nécessaire de majorer la longueur des chemins.

### Q5.4

> [!INDICATION]
> Comparer l'appariement de toutes les parties de $V$ avec celui que l'on conserve sur $K$. Où se trouve le partenaire d'un simplexe devenu critique ?

> [!INDICATION]
> Revenir à la définition d'une partie évasive avant de compter. Traiter à part la paire contenant le vide, puis déterminer combien d'entrées fournit chacune des autres paires qui rencontrent $K$ en un seul élément.

#### Solution

Un simplexe est critique dans $K$ si et seulement si son partenaire est extérieur à $K$. Le nombre total $C$ de critiques est donc le nombre de paires rencontrant $K$ en un seul élément.

**La paire exceptionnelle.** Posons $\varepsilon=1$ si le partenaire du vide est dans $K$ et $\varepsilon=0$ sinon. La paire contenant le vide contribue pour $\varepsilon$ à $C$. La définition exclut ses deux membres des parties évasives.

**Les autres paires.** Il reste $C-\varepsilon$ paires de parties non vides ayant un seul membre dans $K$. Dans chaque paire, une partie vérifie le premier cas de la définition de l'évasivité et l'autre le second. Réciproquement, chacune des parties évasives figure dans une telle paire. Les paires étant disjointes, le nombre $N$ de parties évasives satisfait

$$
N=2(C-\varepsilon).
$$

Par Q5.3, le champ sur $K$ est acyclique. En additionnant les inégalités de Q4.4 sur tous les degrés, on obtient

$$
C\ge\sum_{p\ge0}\beta_p(K).
$$

Puisque $\varepsilon$ vaut au plus un, on obtient la borne de **Kahn-Saks-Sturtevant**

$$
\boxed{N\ge2\left(\sum_{p\in\mathbb N}\beta_p(K)-1\right).}
$$

**Conséquence pour le programme.** Si la somme des nombres de Betti est au moins deux, la borne donne au moins deux parties évasives. Dans une même paire, les $n-1$ premières questions ont des réponses identiques. Or l'une des entrées doit être acceptée et l'autre refusée. Tout arrêt avant la dernière question donnerait la même décision pour les deux. Il n'existe donc **aucun reconnaisseur efficace**.

D'après Q2.4 et Q3.5, les deux premiers nombres de Betti valent un et les autres sont nuls dans chacun des deux exemples. **Aucun des deux complexes de la figure 1 n'admet de reconnaisseur efficace.** Le premier exige dans le pire cas trois questions, le second sept.

**Vérification sur le contour de gauche.** Fixons l'ordre $u,v,w$ pour toutes les entrées. On obtient les quatre paires suivantes.

| Sans $w$ | Avec $w$ | Statut |
|---|---|---|
| $\varnothing$ | $\{w\}$ | Paire exclue du décompte |
| $\{u\}$ | $\{u,w\}$ | Deux simplexes |
| $\{v\}$ | $\{v,w\}$ | Deux simplexes |
| $\{u,v\}$ | $\{u,v,w\}$ | Deux parties évasives |

Seule la dernière paire contribue. Après deux réponses positives sur $u$ et $v$, c'est la réponse sur $w$ qui distingue l'arête du triangle plein, absent du complexe. La borne est atteinte pour cet ordre.

> [!PIEGE]
> La paire contenant le vide est exclue du décompte. Si le programme doit identifier aussi l'entrée vide par ses seules questions, cette paire peut elle aussi imposer la dernière question. La preuve précédente s'appuie sur deux entrées non vides.

## Bilan

Trois raisonnements permettent de refaire l'essentiel de l'épreuve.

- **Passer d'un noyau à un rang.** Une orthogonalisation sans normalisation suffit pour compter des directions indépendantes. Pour le calcul de l'homologie, on rassemble la condition de cycle et celle d'orthogonalité aux bords dans une seule matrice.
- **Suivre une modification locale.** Une nouvelle colonne peut augmenter le rang ou laisser ce rang inchangé. Ces deux possibilités expliquent la variation d'un nombre de Betti, l'invariance par contraction, puis le signe des sommes alternées de Morse.
- **Passer d'une exécution à une paire d'entrées.** Deux entrées qui ne diffèrent que par la dernière réponse sont indiscernables avant cette réponse. L'ordre sur les listes permet d'appliquer les inégalités de Morse à l'appariement ainsi construit.

Pour s'entraîner, refaire Q2.4 avec le triangle plein et vérifier le résultat par Q3.3. En Q5.4, changer l'ordre des trois sommets et repérer la nouvelle paire évasive.

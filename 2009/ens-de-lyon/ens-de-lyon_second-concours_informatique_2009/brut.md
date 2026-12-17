# ENS de Lyon Second concours — Informatique 2009 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

L’épreuve de trois heures « Graphes de communications » comprend 18 questions en quatre parties. Elle traite des distances dans un graphe non orienté, de la sélection de relais, de l’élection d’un ensemble dominant, puis de la coloration distribuée d’un arbre. Les algorithmes sont donnés en pseudo-code, comme l’autorise l’énoncé.

## Partie 1 — Chemins et distance

### Q1.1

#### Solution

Une route de $x$ à $y$ peut être prolongée par l’arête $\{y,z\}$. On arrive ainsi à $z$ en une arête de plus. La même construction vaut en sens inverse.

$$
d_G(x,z)\le d_G(x,y)+1
$$

$$
d_G(x,y)\le d_G(x,z)+1
$$

Si $x$ atteint l’un de ces sommets, il atteint aussi l’autre et **les deux distances diffèrent d’au plus 1**. Sinon, elles valent toutes deux $+\infty$.

### Q1.2

#### Solution

On effectue un parcours en largeur. Le tableau $d$ sert à la fois au marquage et au stockage des distances.

```text
pour tout v dans V
    d[v] ← +∞
d[x] ← 0
F ← file contenant x
tant que F est non vide
    u ← défiler F
    si u = y
        renvoyer d[u]
    pour tout v dans N(u)
        si d[v] = +∞
            d[v] ← d[u] + 1
            enfiler v dans F
renvoyer +∞
```

La file traite les étiquettes dans l’ordre croissant. Chaque étiquette attribuée est la longueur d’une route depuis $x$. Après le traitement de la couche de distance $k$, tout sommet à distance $k+1$ a été découvert par un voisin à distance $k$ sur un plus court chemin. Par récurrence, la première étiquette de chaque sommet atteint est sa distance. Si la file se vide sans extraire $y$, il est inaccessible.

Chaque sommet est enfilé au plus une fois et chaque arête est examinée au plus deux fois. On note $n=|V|$ et $m=|E|$.

**Le temps est en $O(n+m)$ et l’espace supplémentaire en $O(n)$.**

## Partie 2 — Multi-points relais, routage et diffusion

On note $U$ l’ensemble des sommets à distance exactement deux du sommet $x$ étudié. Pour chaque $v\in N(x)$, on pose

$$
S(v)=N(v)\setminus\bigl(N(x)\cup\{x\}\bigr).
$$

Un ensemble $A\subseteq N(x)$ appartient à $\operatorname{MPR}(x)$ si et seulement si

$$
\bigcup_{v\in A} S(v)=U.
$$

### Q2.1

#### Solution

La figure 1 donne $N(x)=\{x_1,\ldots,x_7\}$. La lecture des arêtes vers les sommets à distance deux donne le tableau suivant.

| Relais candidat | Sommets couverts dans $U$ |
| --- | --- |
| $x_1$ | $x_8$, $x_9$, $x_{19}$, $x_{20}$, $x_{22}$ |
| $x_2$ | $x_9$, $x_{10}$, $x_{11}$, $x_{23}$, $x_{24}$ |
| $x_3$ | $x_{11}$, $x_{12}$ |
| $x_4$ | $x_{12}$, $x_{13}$ |
| $x_5$ | $x_{14}$, $x_{15}$, $x_{16}$ |
| $x_6$ | $x_{15}$, $x_{16}$, $x_{17}$, $x_{18}$ |
| $x_7$ | $x_{17}$, $x_{18}$, $x_{19}$ |

Les sommets $x_8,x_{10},x_{13},x_{14}$ imposent respectivement les relais $x_1,x_2,x_4,x_5$. Ces quatre relais laissent $x_{17}$ et $x_{18}$ à couvrir. L’ajout de $x_6$ les couvre, d’où un ensemble **optimum de cardinal 5**.

$$
\boxed{A=\{x_1,x_2,x_4,x_5,x_6\}}
$$

### Q2.2

#### Solution

On prend quatre branches de longueur deux issues de $x$. Pour chaque $i$ de 1 à 4, les seules arêtes de la branche sont $\{x,a_i\}$ et $\{a_i,b_i\}$, les huit sommets ajoutés étant distincts.

Chaque $b_i$ est à distance deux du centre et son seul voisin est $a_i$. **Tout ensemble de relais contient donc les quatre voisins de $x$.**

### Q2.3

#### Solution

On prend l’étoile de centre $x$ et à quatre feuilles. Tous les autres sommets sont voisins de $x$, donc $U=\varnothing$. **L’ensemble vide est un ensemble de multi-points relais de $x$.**

### Q2.4

#### Solution

On calcule $U$ et les $S(v)$, puis on énumère les parties par cardinal croissant.

```text
pour k de 0 à |N(x)|
    pour chaque partie A de N(x) de cardinal k
        couverts ← ensemble vide
        pour tout v dans A
            ajouter tous les sommets de S(v) à couverts
        si |couverts| = |U|
            renvoyer A
```

L’arrêt est assuré puisque $N(x)$ couvre $U$. Chaque union est incluse dans $U$, si bien que le test de cardinal caractérise la couverture. **Le premier ensemble accepté a le cardinal minimum.**

Soient $d=|N(x)|$ et $s=\sum_{v\in N(x)}|S(v)|$. On marque $\{x\}\cup N(x)$ dans un tableau indexé par les sommets, puis on parcourt les listes d’adjacence des voisins de $x$. Le prétraitement coûte $O(n+\sum_{v\in N(x)}|N(v)|)$.

Pour un candidat, on réinitialise les marques sur $U$, puis on les met à jour en parcourant les listes $S(v)$ sélectionnées. Comme $|U|\le s$, le temps par candidat est en $O(1+d+s)$, énumération comprise.

**Le temps total est en $O(n+\sum_{v\in N(x)}|N(v)|+2^d(1+d+s))$**, avec $O(n+s)$ d’espace supplémentaire en construisant un candidat à la fois.

### Q2.5

#### Solution

On part de tous les voisins et on supprime gloutonnement chaque relais dont le retrait laisse $U$ couvert. Pour $z\in U$, le compteur $c[z]$ donne le nombre de relais courants qui le couvrent.

```text
A ← copie de N(x)
pour tout z dans U
    c[z] ← 0
pour tout v dans N(x)
    pour tout z dans S(v)
        c[z] ← c[z] + 1
pour tout v dans N(x)
    si pour tout z dans S(v), c[z] ≥ 2
        retirer v de A
        pour tout z dans S(v)
            c[z] ← c[z] - 1
renvoyer A
```

Une suppression préserve la couverture. Lorsqu’un relais est gardé, il couvre seul au moins un sommet de $U$. Les compteurs décroissent au fil des suppressions, donc ce témoin reste couvert uniquement par ce relais jusqu’à la fin. **Le résultat est optimal au sens de l’inclusion.**

Après le prétraitement, chaque liste $S(v)$ est parcourue au plus trois fois. Avec des marques pour $A$ et des compteurs indexés, **le temps total est en $O(n+\sum_{v\in N(x)}|N(v)|)$**, donc en $O(n+m)$.

### Q2.6

#### Solution

Fixons $x$. Tout sommet à distance 1 est relié à la source dans $G_M(x)$. Soit $y$ à distance $k\ge 2$.

Sur un plus court chemin de la source à $y$, le sommet $w$ situé deux arêtes avant l’arrivée est à distance deux de $y$.

Il existe donc un relais $u\in M(y)$ adjacent à $w$. L’arête $\{u,y\}$ appartient à $G_M(x)$.

Le chemin jusqu’à $w$, prolongé vers $u$, donne $d_G(x,u)\le k-1$. L’arête $\{u,y\}$ donne $d_G(x,u)\ge k-1$. Ainsi, le relais est dans la couche précédente.

Par récurrence sur la distance à la source, tout sommet à distance finie est relié à $x$ dans le sous-graphe. **Si $G$ est connexe, $G_M(x)$ est connexe.**

### Q2.7

#### Solution

Le sous-graphe $G_M(x)$ ne contient que des arêtes de $G$, d’où

$$
d_G(x,y)\le d_{G_M(x)}(x,y).
$$

Lorsque $d_G(x,y)$ est fini, la construction de Q2.6 fait décroître la distance à $x$ d’une unité à chaque arête suivie depuis $y$. Elle fournit ainsi un chemin dont la longueur est $d_G(x,y)$. Dans le cas d’une distance infinie dans $G$, la distance dans le sous-graphe est également infinie.

$$
\boxed{d_{G_M(x)}(x,y)=d_G(x,y)}
$$

### Q2.8

#### Solution

Dans le modèle de diffusion radio, on traite chaque émission comme une réception par tous les voisins de l’émetteur. Supposons qu’à la fin il reste des sommets qui ignorent le message. Par connexité, il existe un tel sommet $y$ voisin d’un sommet $v$ qui connaît le message, la source le connaissant dès le départ. Le sommet $v$ n’a pas émis, car $y$ aurait reçu le message. Il a donc reçu le message d’un émetteur situé à distance exactement deux de $y$.

Soit $z$ le premier émetteur à distance deux de $y$. Il a choisi un relais $u\in M(z)$ adjacent à $y$. Si ce relais avait reçu le message auparavant d’un émetteur $z'$, celui-ci serait à distance au plus deux de $y$.

Cette distance serait exactement deux, car $y$ n’a rien reçu et n’est pas la source. Cela contredit le choix de $z$. Le sommet $u$ reçoit donc le message pour la première fois de $z$ et le réémet vers son voisin $y$. **Tous les sommets connaissent le message.**

## Partie 3 — Ensembles dominants

### Q3.1

#### Solution

On lit la condition imprimée $N(x)\in N(Y)$ comme l’inclusion $N(x)\subseteq N(Y)$, où $Y$ est l’ensemble des voisins de plus petit identifiant. On suppose le graphe connexe et de taille au moins deux, comme le requiert la définition de la domination par des voisins.

Supprimons dans l’ordre décroissant des identifiants les sommets déclarés éliminés dans le graphe initial. Lorsqu’on supprime $x$, tous les sommets de $Y$ sont encore présents. Pour préserver la connexité, toute portion de chemin passant par $x$ entre deux voisins conservés peut passer par $Y$ à la place. En effet, chacun de ces voisins est adjacent à un sommet de $Y$, et $Y$ est connexe.

Au départ chaque sommet du graphe a un voisin. Après chaque suppression, tout sommet dont un voisin encore présent était $x$ possède un voisin dans $Y$ en vertu de l’inclusion. Ainsi, même un sommet déjà supprimé conserve un voisin parmi les sommets présents.

**À la fin, $D$ est connexe et tous les sommets, y compris ceux de $D$, ont un voisin dans $D$.** Pour un graphe simple réduit à un sommet, la domination telle que définie dans le sujet est impossible.

### Q3.2

#### Solution

On suppose les positions indépendantes et uniformes dans le rectangle, les identifiants étant fixés indépendamment de ces positions. On partitionne le terrain en $K\ge 2$ rectangles de même aire, de diamètre au plus $\delta=1/8$. Le nombre $K$ est indépendant de $n$.

Supposons que chaque cellule contienne au moins deux sommets de plus petit identifiant que $x$. Soit $W$ l’ensemble de ces sommets dans les cellules qui rencontrent le disque de centre $x$ et de rayon $1/2$.

Tout sommet de $W$ est à distance au plus $1/2+\delta<1$ de $x$. Un témoin de la cellule de $x$ est à distance au plus $1/2+2\delta<1$ de chacun des autres sommets de $W$.

Ainsi $W$ est connexe et inclus dans l’ensemble $Y$ des voisins de plus petit identifiant. Pour un voisin $y$ de $x$, le milieu de $[x,y]$ appartient au terrain et se trouve à moins d’un demi des deux extrémités.

Sa cellule contient un sommet de $W$ distinct de $y$. Par l’inégalité triangulaire, sa distance à $y$ est au plus $1/2+\delta<1$.

Donc $N(x)\subseteq N(W)$. En particulier, tout sommet de $Y\setminus W$ est adjacent à $W$. Ainsi $Y$ est connexe et couvre $N(x)$. Le sommet $x$ est éliminé.

Pour le sommet d’identifiant $k$, le nombre de sommets d’identifiant inférieur dans une cellule suit une loi binomiale de paramètres $k$ et $p=1/K$. Sa survie implique qu’au moins une cellule en contient au plus un. On note $P_k$ la probabilité qu’il soit conservé. Par majoration de la probabilité d’une union,

$$
P_k\le K\bigl((1-p)^k+kp(1-p)^{k-1}\bigr).
$$

Le second terme est nul pour $k=0$. En sommant sur les identifiants, puis en prolongeant les deux sommes jusqu’à l’infini, on obtient

$$
\boxed{\mathbb E(|D|)\le 2K^2}.
$$

En effet, la série géométrique de raison $1-p$ a pour somme $1/p$. Il en va de même pour la série de terme général $kp(1-p)^{k-1}$ à partir de $k=1$. **La taille moyenne reste bornée quand $n$ augmente.**

En ajoutant les sommets par identifiant croissant dans une même suite de tirages, on laisse inchangé l’ensemble $Y$ de chaque ancien sommet. Une absence de connexité de $Y$ ou un défaut de couverture d’un voisin déjà présent persiste. Les sommets conservés le restent donc lors d’un ajout. L’espérance est croissante et majorée, donc converge vers une limite finie.

Si l’on conditionne le modèle à la connexité, cette limite est la même. Lorsque chaque cellule contient au moins un sommet, le graphe est connexe par les contacts entre cellules de côté commun, car la distance entre deux points de ces cellules est au plus $2\delta$. La probabilité d’un graphe non connexe est donc au plus $K(1-p)^n$ et sa contribution à l’espérance est au plus $nK(1-p)^n$, qui tend vers zéro.

## Partie 4 — Coloration

### Q4.1

#### Solution

Un graphe connexe à $n$ sommets a au moins $n-1$ arêtes, car la découverte successive de nouveaux sommets depuis la racine nécessite $n-1$ arêtes distinctes. Une arête d’un cycle pourrait être supprimée en préservant la connexité. Avec exactement $n-1$ arêtes, l’arbre est donc acyclique. Entre deux sommets, deux chemins simples distincts formeraient un cycle, donc le chemin simple est unique.

Pour $x$ distinct de la racine, l’avant-dernier sommet du chemin issu de la racine est un voisin de $x$ à distance inférieure. Le plus court chemin vers un voisin plus proche de la racine évite $x$. En le prolongeant d’une arête, on obtient le chemin simple de la racine à $x$, qui est unique. **L’avant-dernier sommet est donc le parent recherché.**

### Q4.2

#### Solution

Les indices de bits partent du bit de poids faible. On utilise les couleurs du début du tour pour calculer toutes celles de la fin du tour. La concaténation de $i_v$ et de $b_v$ donne la couleur entière $2i_v+b_v$. L’arbre compte neuf sommets et le paramètre $L$ vaut 4 au départ, puis 3. La boucle effectue un tour ordinaire et un tour supplémentaire.

| Sommet | Parent | Couleur initiale en binaire | Après le tour à $L=4$ | Après le tour supplémentaire |
| --- | --- | --- | ---: | ---: |
| $R$ | — | $\mathtt{1010}$ | 0 | 0 |
| $A$ | $R$ | $\mathtt{1101}$ | 1 | 1 |
| $B$ | $R$ | $\mathtt{1100}$ | 2 | 3 |
| $C$ | $R$ | $\mathtt{1000}$ | 2 | 3 |
| $D$ | $B$ | $\mathtt{0011}$ | 1 | 1 |
| $E$ | $B$ | $\mathtt{0001}$ | 1 | 1 |
| $F$ | $D$ | $\mathtt{0010}$ | 0 | 0 |
| $G$ | $D$ | $\mathtt{0100}$ | 0 | 0 |
| $H$ | $G$ | $\mathtt{0110}$ | 3 | 1 |

Au premier tour, $B$ et $R$ diffèrent d’abord au bit d’indice 1, qui vaut 0 chez $B$. Au second, leurs couleurs sont $\mathtt{010}$ et $\mathtt{000}$. Ils diffèrent encore d’abord à l’indice 1, dont le bit vaut cette fois 1 chez $B$.

### Q4.3

#### Solution

Les identifiants forment initialement un coloriage valide. Supposons le coloriage valide au début d’un tour. Pour la racine, le calcul d’indice 0 et du bit correspondant s’effectue sans réception. Pour un autre sommet $v$, la couleur du parent $p$ diffère de la sienne, donc l’indice $i_v$ existe.

Si $i_p$ et $i_v$ diffèrent, les nouvelles couleurs diffèrent, car le quotient entier par 2 de chacune est son indice. S’ils sont égaux, le bit choisi par $v$ diffère du bit du parent à cet indice, qui est précisément le bit choisi par $p$. Les nouvelles couleurs diffèrent également dans ce cas. Toute arête relie un parent et un fils. **Le coloriage reste valide à chaque tour, y compris le dernier.**

### Q4.4

#### Solution

Le logarithme est en base 2. Avec des couleurs codées sur au plus $L$ bits, l’indice $i_v$ est compris entre 0 et $L-1$. Il demande au plus $\lceil\log_2 L\rceil$ bits. Le bit concaténé donne la borne suivante pour le tour d’après.

$$
L'=\lceil\log_2 L\rceil+1
$$

Pour $L\ge 4$, on a $2^{L-2}\ge L$, par récurrence à partir de $L=4$. Il s’ensuit que $L'\le L-1$. La boucle atteint donc $L\le 3$. Le tour supplémentaire utilise des indices dans $\{0,1,2\}$, d’où

$$
\boxed{C_v\in\{0,1,2,3,4,5\}}.
$$

Avec Q4.3, cela donne **un coloriage valide avec au plus six couleurs**. Pour l’arbre à un seul sommet, on attribue directement la couleur 0 afin d’éviter le calcul de $\log_2 0$ dans la mise à jour de $L$.

### Q4.5

#### Solution

On prend les couleurs initiales de la figure 4, en gardant les noms donnés aux positions en Q4.2. Chaque colonne est calculée à partir de la précédente.

| Sommet | Parent | Figure 4 | Après $c=5$ | Après $c=4$ | Après $c=3$ |
| --- | --- | ---: | ---: | ---: | ---: |
| $R$ | — | 3 | 0 | 1 | 0 |
| $A$ | $R$ | 2 | 3 | 0 | 1 |
| $B$ | $R$ | 4 | 3 | 0 | 1 |
| $C$ | $R$ | 5 | 3 | 0 | 1 |
| $D$ | $B$ | 1 | 4 | 3 | 0 |
| $E$ | $B$ | 2 | 4 | 3 | 0 |
| $F$ | $D$ | 5 | 1 | 0 | 1 |
| $G$ | $D$ | 0 | 1 | 0 | 1 |
| $H$ | $G$ | 3 | 0 | 1 | 0 |

Au tour $c=5$, les deux sommets initialement de couleur 5 sont des feuilles, donc aucun sommet n’a un parent de cette couleur. Seuls $F$ et $G$ ont un parent de la couleur à éliminer lors des deux tours suivants. Au tour $c=4$, ils évitent tous deux leur ancienne couleur 1 et l’ancienne couleur 3 de $B$. Au tour $c=3$, les deux couleurs interdites coïncident en 0.

### Q4.6

#### Solution

Soit $C_v$ la couleur au début d’un tour d’élimination de $c$. On décompose ce tour en deux opérations. D’abord, on décale les couleurs. La racine prend la plus petite couleur différente de $C_R$ et chaque autre sommet prend l’ancienne couleur de son parent. On note $\widetilde C$ le coloriage ainsi obtenu. Il est valide. Sur une arête issue de la racine, cela découle du choix de $\widetilde C_R$. Sur toute autre arête parent-fils, les nouvelles couleurs sont les anciennes couleurs du parent et du grand-parent du fils, qui étaient adjacents.

Puis on recolorie les sommets dont la couleur décalée vaut $c$. Ils forment un ensemble indépendant. Pour un tel sommet $v$, ses fils ont tous la couleur décalée $C_v$.

Si son parent est distinct de la racine, la couleur décalée du parent est l’ancienne couleur du grand-parent de $v$. Si $v$ est un fils de la racine, le grand-parent est absent et le second interdit est **la nouvelle couleur de la racine**, que $v$ peut calculer à partir de $C_R$. Cette convention complète le pseudo-code du sujet.

Au plus deux couleurs sont interdites à chaque sommet recolorié, donc la plus petite couleur autorisée est dans $\{0,1,2\}$. Les sommets recoloriés étant deux à deux non adjacents, ce choix simultané préserve la validité et élimine $c$. La racine, de couleur décalée 0 ou 1, ne nécessite pas cette seconde opération. Les trois tours préservent aussi l’absence des couleurs déjà éliminées. **Le résultat est un coloriage valide de palette $\{0,1,2\}$.**

## Bilan

Le parcours en largeur calcule les distances depuis la source, que le sous-graphe des relais préserve. Le choix des relais repose sur une couverture du voisinage à deux sauts, de cardinal minimal par énumération ou minimale pour l’inclusion par suppressions gloutonnes. L’élection préserve la domination et la connexité grâce aux voisins de plus petit identifiant. Les deux algorithmes de coloration conservent la validité par tour et réduisent successivement la palette à six puis à trois couleurs disponibles.

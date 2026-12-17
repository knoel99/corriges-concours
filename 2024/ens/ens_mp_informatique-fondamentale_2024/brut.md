# ENS MP — Informatique fondamentale 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a5f73d700ef064ac0e580dfefc76fd882f367d69#diff-9c06ebfd51db04c7126f2c8468e3a9a5984cfbf7189106e66f4cfa983fd2d261) |

## Présentation du sujet

L’épreuve **Couverture minimale d’un graphe**, commune aux filières MP et MPI, dure quatre heures, sans calculatrice. Ses 37 questions portent sur la recherche d’un ensemble de sommets rencontrant chaque arête. Après les premières bornes et la résolution exacte sur les arbres, le sujet étudie les approximations, la décision à paramètre fixé et deux réductions de la taille de l’instance.

On note $n=|V(G)|$ le nombre de sommets et on abrège $\{u,v\}$ en $uv$. Une couverture est un ensemble de sommets. Sa taille minimale est $\tau(G)$. Chaque solution porte aussi le repère de l’énoncé.

## Partie I

### Q1

#### Solution

**I.1.** Le graphe a pour ensemble d’arêtes $\{ab,bc,bd,cd\}$.

- Les arêtes disjointes $ab$ et $cd$ imposent deux sommets distincts. L’ensemble $\{b,c\}$ couvre bien les quatre arêtes.
- Un indépendant prend au plus un sommet dans le triangle $bcd$ et peut lui adjoindre au plus $a$. L’ensemble $\{a,c\}$ convient.
- Le couplage $\{ab,cd\}$ utilise les quatre sommets. Un couplage plus grand en demanderait au moins six.

$$
\begin{aligned}
\boxed{\tau(G)=2}\\
\boxed{\alpha(G)=2}\\
\boxed{\mu(G)=2}
\end{aligned}
$$

### Q2

#### Solution

**I.2. Graphe complet.** Deux sommets omis laisseraient leur arête découverte. Omettre un seul sommet convient, même pour le graphe réduit à un sommet.

$$
\boxed{\tau(K_n)=n-1}
$$

**Chemin.** Les arêtes de rangs impairs, reliant successivement 1 à 2, 3 à 4, etc., sont disjointes. Il faut au moins un sommet par paire. Les sommets pairs couvrent aussi les arêtes intermédiaires et l’éventuelle dernière arête.

$$
\boxed{\tau(P_n)=\lfloor n/2\rfloor}
$$

**Cycle.** Pour $n\ge 3$, il y a $n$ arêtes et chaque sommet en couvre deux. Il faut au moins $\lceil n/2\rceil$ sommets. Prendre les sommets pairs suffit si $n$ est pair. Si $n$ est impair, on ajoute le sommet 1 pour couvrir l’arête de retour. Pour $n=2$, le graphe simple a une seule arête. Le sujet ne définit pas $C_1$.

$$
\boxed{\tau(C_n)=\lceil n/2\rceil}
$$

**Graphe biparti complet.** Si une couverture omettait un sommet de chaque part, l’arête entre ces deux sommets serait découverte. Il faut donc inclure une part entière, et la plus petite suffit.

$$
\boxed{\tau(K_{a,b})=\min(a,b)}
$$

### Q3

#### Solution

**I.3.** Une arête échappe à $X$ exactement quand ses deux extrémités sont dans $V(G)\setminus X$. Ainsi **les couvertures sont les complémentaires des indépendants**. La complémentation change une taille $s$ en $n-s$ et échange minimum et maximum.

$$
\boxed{\tau(G)=n-\alpha(G)}
$$

### Q4

#### Solution

**I.4.** Pour chaque arête d’un couplage, choisissons une extrémité dans une couverture donnée. Les extrémités ainsi choisies sont distinctes puisque les arêtes du couplage sont disjointes. En prenant un couplage maximum et une couverture minimum, il vient

$$
\boxed{\tau(G)\ge \mu(G)}
$$

### Q5

#### Solution

**I.5.** Énumérer les $2^n$ vecteurs binaires de longueur $n$. Pour chacun, examiner le triangle supérieur de la matrice d’adjacence. Rejeter le vecteur dès qu’une arête a ses deux bits à zéro. Parmi les vecteurs acceptés, conserver celui qui contient le moins de bits à 1, puis **renvoyer l’ensemble des sommets correspondant à ces bits**.

Tous les ensembles sont testés et au moins l’ensemble de tous les sommets est accepté. Le test coûte $O(n^2)$ par vecteur. La génération du vecteur, le décompte des bits à 1 et la copie éventuelle coûtent $O(n)$.

$$
\boxed{T(n)=O(2^n n^2)}
$$

## Partie II

Dans cette partie, on parcourt un ensemble de voisins en temps proportionnel à son cardinal, à un coût fixe près. On peut chaîner les entrées d’une structure d’ensemble à accès constant. Chaque entrée donne directement accès à son maillon dans une liste doublement chaînée, ce qui permet de le retirer en temps constant.

### Q6

#### Solution

**II.1.** Soit $C$ une couverture minimum. Si elle contient $u$, elle omet $v$, car on pourrait sinon retirer cette feuille sans découvrir d’arête. Si elle omet $u$, elle contient $v$ pour couvrir $uv$. Remplaçons alors $v$ par $u$. La seule arête incidente à $v$ reste couverte et le cardinal est inchangé. **Il existe donc un optimum contenant le voisin de la feuille et omettant la feuille.**

### Q7

#### Solution

**II.2.** On place dans une file tous les sommets initialement de degré un. Ensuite, on y ajoute chaque sommet qui atteint ce degré. Pour chaque arête supprimée, on met à jour les deux ensembles de voisins.

```text
fonction CouvrirArbre(T)
    C ← ensemble vide
    F ← file des v tels que taille(T[v]) = 1
    tant que F n'est pas vide
        v ← défiler(F)
        si taille(T[v]) = 1
            u ← unique élément de T[v]
            ajouter u à C
            L ← copie des éléments de T[u]
            pour chaque w dans L
                retirer u de T[w]
                retirer w de T[u]
                si taille(T[w]) = 1
                    enfiler(F, w)
    renvoyer C
```

Le graphe restant est une forêt. S’il reste une arête, une extrémité d’un plus long chemin est de degré un. En effet, un autre voisin prolongerait le chemin ou créerait un cycle. Cette feuille est dans la file, car elle y est entrée en atteignant le degré un et son traitement supprimerait sa dernière arête. Un sommet devenu isolé avant son passage est ignoré.

À chaque choix, II.1 appliquée à la composante de $v$ assure qu’un optimum peut contenir $u$. Enlever $u$ de cet optimum couvre le résidu, et ajouter $u$ à toute couverture du résidu couvre la forêt précédente. Le minimum baisse donc exactement d’une unité. À la fin il vaut zéro et **l’ensemble renvoyé est une couverture minimum**.

Chaque sommet entre au plus une fois dans la file, car les degrés décroissent. Chaque arête est copiée dans une liste $L$ puis supprimée une seule fois. L’initialisation et le traitement des $n-1$ arêtes coûtent au total **$O(n)$**.

### Q8

#### Solution

**II.3.** Enracinons l’arbre en $r$. Pour chaque sommet $v$, notons $F(v)$ l’ensemble de ses enfants. Dans le sous-arbre enraciné en $v$, les coûts $D_{\in}(v)$ et $D_{\notin}(v)$ sont les tailles minimales avec et sans sa racine. Prendre $v$ laisse le choix dans chaque sous-arbre. L’omettre impose de prendre chaque enfant. Les sous-arbres sont disjoints et sans arête entre eux.

$$
\begin{aligned}
D_{\in}(v)&=1+\sum_{w\in F(v)}D(w)\\
D_{\notin}(v)&=\sum_{w\in F(v)}D_{\in}(w)\\
D(v)&=\min\bigl(D_{\in}(v),D_{\notin}(v)\bigr)
\end{aligned}
$$

Les tableaux `avec`, `sans` et `minimum` représentent ces trois valeurs dans cet ordre. Ils sont partagés entre les appels, tout comme `T`.

```text
procédure Calculer(v, parent)
    avec[v] ← 1
    sans[v] ← 0
    pour chaque w dans T[v]
        si w ≠ parent
            Calculer(w, v)
            avec[v] ← avec[v] + minimum[w]
            sans[v] ← sans[v] + avec[w]
    minimum[v] ← min(avec[v], sans[v])

fonction TailleArbre(T)
    si T est vide
        renvoyer 0
    choisir une racine r
    Calculer(r, aucun)
    renvoyer minimum[r]
```

La procédure est appelée une fois par sommet, car il existe un unique chemin depuis la racine. Les boucles examinent au total $2(n-1)$ entrées pour un arbre non vide. Le temps est **$O(n)$** et la valeur renvoyée est **$D(r)=\tau(T)$**.

## Partie III

On note $\mathrm{OPT}(G)=\tau(G)$. Pour un algorithme à choix multiples, la taille retenue est la plus grande parmi toutes ses exécutions. Sur un graphe sans arête, les trois algorithmes renvoient l’ensemble vide et on écrit la garantie sous la forme $\mathrm{ALG}(G)\le c\,\mathrm{OPT}(G)$.

### Q9

#### Solution

**III.1.** Chaque itération supprime un sommet et au moins une arête. Toute arête qui disparaît est incidente au sommet ajouté à $S$. Il ne reste aucune arête à l’arrêt, donc **Heuristique couvre toutes les arêtes initiales**.

### Q10

#### Solution

**III.2.** Dans l’étoile $K_{1,n-1}$, le centre couvre à lui seul toutes les arêtes et il en existe au moins une. Heuristique peut choisir successivement les $n-1$ feuilles, chacune étant encore de degré un au moment de son choix. La dernière suppression laisse le centre isolé. Aucune exécution ne peut choisir le dernier sommet restant.

$$
\boxed{\frac{\mathrm{Heuristique}(G)}{\mathrm{OPT}(G)}=n-1}
$$

### Q11

#### Solution

**III.3.** Prenons pour $A_4$ les quatre sommets $a_i$. Dans $B_4$, les quatre $p_i$ forment la première classe et les deux $q_i$ la deuxième. Les sommets $r$ et $s$ forment chacun une classe, de degrés respectifs trois et quatre. Les coudes des traits ne sont pas des sommets.

```text
                p1
                │
    ┌───────────a1──────────┐
    │           │           │
    │           q1          │
    │           │           │
    r───────────a2──────────s───────────┐
    │           │           │           │
    │           p2          │           │
    │                       │           │
    └───────────a3──────────┘           │
               ╱│                       │
             p3 q2──────────────────────a4
                                        │
                                        p4
```

$$
\begin{aligned}
\boxed{\mathrm{OPT}(G_4)=4}\\
\boxed{\mathrm{Glouton}(G_4)=8}
\end{aligned}
$$

Les arêtes $a_i p_i$ forment un couplage de taille quatre et $A_4$ couvre le graphe. Glouton peut choisir dans l’ordre $s,r,q_1,q_2$, puis les quatre $p_i$. Il ne peut prendre les deux sommets d’une même paire $a_i,p_i$. Choisir $a_i$ isole $p_i$. Pour choisir $p_i$, il faut que le degré maximum soit tombé à 1, si bien que ce choix isole $a_i$. On choisit donc au plus quatre sommets dans ces paires et il ne reste que quatre autres sommets. On obtient bien le pire cas.

### Q12

#### Solution

**III.4.** Ici, $n$ désigne la taille de $A_n$. Les $n$ arêtes issues de $B_n^1$ sont disjointes et $A_n$ est couvrant. Ainsi $\mathrm{OPT}(G_n)=n$.

Faisons choisir tous les sommets de $B_n$ par classes d’indices décroissants. Pendant le traitement de la classe $j$, chaque sommet de $A_n$ a au plus un voisin dans chacune des $j$ classes restantes. Son degré vaut au plus $j$. Tout sommet encore présent de $B_n^j$ a gardé ses $j$ voisins et ceux des classes inférieures ont des degrés plus faibles. Ce choix est donc toujours autorisé.

Posons $H_n=\sum_{j=1}^n 1/j$. La minoration de chaque partie entière par son argument diminué d’une unité donne

$$
\begin{aligned}
\frac{\mathrm{Glouton}(G_n)}{\mathrm{OPT}(G_n)}&\ge \frac{1}{n}\sum_{j=1}^n\left\lfloor\frac{n}{j}\right\rfloor\\
&\ge H_n-1
\end{aligned}
$$

La série harmonique diverge. **Aucune constante d’approximation ne convient à Glouton.**

### Q13

#### Solution

**III.5.** Chaque tour supprime deux sommets, donc la boucle termine. Le graphe final d’Approx est le sous-graphe induit par $V(G)\setminus S$. Il est sans arête. Le complément de $S$ est donc indépendant dans le graphe initial. Par la caractérisation établie en I.3, **$S$ est couvrant**.

### Q14

#### Solution

**III.6.** Les arêtes choisies constituent un couplage $M$ puisque leurs deux extrémités disparaissent à chaque étape. D’après I.4, toute couverture a au moins $|M|$ sommets. Pour chaque exécution,

$$
\begin{aligned}
|S|&=2|M|\\
&\le 2\tau(G)
\end{aligned}
$$

**Approx est une 2-approximation.**

### Q15

#### Solution

**III.7.** Pour tout $m\ge 1$, prenons la réunion disjointe de $m$ arêtes. Une extrémité par arête est nécessaire et suffisante. Approx prend les deux extrémités de chacune, quel que soit l’ordre. **Le rapport vaut exactement deux** sur cette famille infinie, ce qui exclut tout $c<2$.

## Partie IV

On note $R(G,k)$ la réponse à la question « $\tau(G)\le k$ ? ». Un budget négatif donne immédiatement NON. Les coûts sont exprimés en fonction du nombre initial $n$ de sommets et du budget initial non négatif.

### Q16

#### Solution

**IV.1.** Pour $k\ge n$, répondre OUI. Sinon, une couverture d’au plus $k$ sommets peut être complétée jusqu’à exactement $k$ sommets. Énumérer donc tous les sous-ensembles de taille $k$ et tester chacun au moyen de la matrice comme en I.5. Répondre OUI au premier succès, NON après épuisement.

On peut parcourir les $n^k$ suites de $k$ indices et ne tester que les suites strictement croissantes. Le cas $k=0$ donne une unique suite vide. La génération et le test coûtent au plus $O(n^2)$ par suite.

$$
\boxed{T(n,k)=O(n^{k+2})}
$$

### Q17

#### Solution

**IV.2.** Toute couverture contient au moins une extrémité $w$ de l’arête $uv$. Si elle respecte le budget $k$, on obtient en retirant $w$ un ensemble de taille au plus $k-1$. L’ensemble restant couvre $G-\{w\}$. Inversement, ajouter $w$ à une telle couverture rétablit la couverture de toutes les arêtes supprimées. D’où

$$
\boxed{R(G,k)\iff R(G-\{u\},k-1)\lor R(G-\{v\},k-1)}
$$

### Q18

#### Solution

**IV.3.**

```text
fonction ParArete(G, k)
    si k < 0
        renvoyer NON
    chercher une arête uv dans G
    si aucune arête n'existe
        renvoyer OUI
    si k = 0
        renvoyer NON
    si ParArete(G − {u}, k − 1) = OUI
        renvoyer OUI
    renvoyer ParArete(G − {v}, k − 1)
```

Le graphe sans arête admet la couverture vide. Une arête interdit une couverture de taille nulle. Dans les autres cas, les appels font décroître le budget et IV.2 donne la correction par récurrence.

L’arbre binaire de profondeur au plus $k$ a au plus $2^{k+1}-1$ nœuds. La recherche d’une arête et la création des matrices des fils coûtent au plus $O(n^2)$ par nœud.

$$
\boxed{T(n,k)=O(2^k n^2)}
$$

### Q19

#### Solution

**IV.4.** Les composantes connexes sont **des chemins, sommets isolés compris, ou des cycles**. En partant d’un sommet de degré un et en poursuivant sans rebrousser chemin, on ne peut ni bifurquer ni rejoindre un cycle, ce qui exigerait un troisième voisin. Le chemin s’arrête à une autre extrémité. Si tous les degrés valent deux, le parcours se referme sur son point de départ. Dans les deux cas, aucune arête ne peut sortir des sommets parcourus. Par connexité, la composante est épuisée.

Avec les listes de voisins, parcourir et marquer chaque composante. Compter ses $s$ sommets et tester si tous ses degrés valent deux. D’après I.2, ajouter $\lceil s/2\rceil$ dans ce cas, et $\lfloor s/2\rfloor$ sinon. Les minima s’additionnent, car les composantes sont disjointes et sans arêtes entre elles. Répondre OUI si la somme ne dépasse pas $k$. Il y a au plus $2n$ entrées de voisinage, d’où **$O(n)$ une fois les voisins accessibles**.

**Avec la seule matrice d’adjacence imposée, le temps linéaire est impossible en général.** Considérons un $P_3$ et $n-3$ isolés, avec $k=1$. La réponse est OUI. Si les deux cases d’une paire d’isolés restent non lues, on peut ajouter l’arête correspondante sans changer les observations. Le degré maximum reste deux mais la réponse devient NON. Il faut donc examiner au moins une case pour chacune des $\binom{n-3}{2}$ paires. Un balayage de la matrice suffit, d’où un temps optimal **$\Theta(n^2)$** dans ce modèle.

### Q20

#### Solution

**IV.5.** Soit $v$ de degré au moins trois. Notons $N[v]=N(v)\cup\{v\}$ son voisinage fermé. Si la couverture contient $v$, on peut le retirer en diminuant le budget d’une unité et en supprimant $v$ du graphe. Si elle omet $v$, chacune des arêtes incidentes impose son autre extrémité. En retirant ces $d(v)$ voisins de la couverture, on couvre encore $G-N[v]$.

Réciproquement, dans le premier cas on ajoute $v$ à la couverture résiduelle. Dans le second, on ajoute $N(v)$, ce qui couvre toute arête touchant un voisin ainsi que toute arête incidente à $v$. Ainsi

$$
\boxed{R(G,k)\iff R(G-\{v\},k-1)\lor R(G-N[v],k-d(v))}
$$

### Q21

#### Solution

**IV.6.** On utilise IV.3 pour les budgets de zéro à deux et la procédure par composantes de IV.4 sur les listes de voisins.

```text
fonction ParSommet(G, k)
    si k < 0
        renvoyer NON
    si k ≤ 2
        renvoyer ParArete(G, k)
    construire les listes de voisins et les degrés à partir de la matrice
    si tous les degrés sont au plus 2
        renvoyer la décision par composantes de IV.4
    choisir v de degré d au moins 3
    a ← ParSommet(G − {v}, k − 1)
    b ← ParSommet(G − N[v], k − d)
    renvoyer a OU b
```

Les cas terminaux sont exacts par IV.3 et IV.4 ou par impossibilité d’une solution de taille négative. Dans les autres cas, les budgets décroissent strictement, donc IV.5 prouve la correction par récurrence.

Comptons comme une feuille chaque appel terminal de `ParSommet`, y compris celui qui délègue à `ParArete` pour un budget borné. Soit $f$ la suite de l’énoncé, prolongée par la valeur 1 aux indices négatifs. Elle est positive et croissante au sens large par sa récurrence. Montrons que le nombre de feuilles pour un budget $i$ est au plus $f(i)$. C’est immédiat pour un appel terminal. Sinon, par récurrence, le nombre de feuilles est majoré par

$$
\begin{aligned}
f(i-1)+f(i-d)&\le f(i-1)+f(i-3)\\
&=f(i)
\end{aligned}
$$

Un arbre ayant deux fils par nœud interne et $L$ feuilles compte $2L-1$ nœuds. Le travail local d’un nœud coûte $O(n^2)$, y compris la construction des listes et des sous-matrices. Cette borne inclut aussi le cas terminal traité par IV.3, car le facteur exponentiel vaut alors au plus quatre. La majoration admise de $f(k)$ donne

$$
\boxed{T(n,k)=O(1{,}4656^{k}n^2)}
$$

## Partie V

### Q22

#### Solution

**V.1.** Répondons d’abord NON si $k<0$ et OUI si $k\ge n$. Il reste le cas $0\le k<n$.

Calculons le noyau $(G',k')$ et posons $n'=|V(G')|$. Si le seuil $f(k)$ se calcule en temps polynomial en $k$, **rejeter dès que $n'>f(k)$** coûte alors un temps polynomial en $n$ et est licite par contraposition de la condition (ii).

Si ce test ne rejette pas l’instance, appliquer IV.1 à la sortie, équivalente à l’entrée par (i). Après traitement direct des budgets résiduels négatifs et des graphes d’au plus un sommet, (iii) donne

$$
(n')^{k'+2}\le f(k)^{k+2}
$$

La borne d’existence reste vraie sans hypothèse sur le coût de calcul de $f$. Si $f$ est bornée, fixer une constante entière qui la majore. On rejette les sorties plus grandes et on traite les autres en temps constant par I.5. Si $f$ est non bornée, sa croissance assure $f(k)\ge 4$ à partir d’un certain rang. L’algorithme de IV.3 sur le graphe initial suffit alors, puisque

$$
2^k n^2\le \frac{4^k+n^4}{2}
$$

Pour les grands $k$, le terme $4^k$ est dominé par $f(k)^{k+2}$. Pour les autres, le temps est polynomial en $n$ avec une constante uniforme. Dans tous les cas, il existe donc un polynôme $P$ tel que

$$
\boxed{T(n,k)=O\bigl(P(n)+f(k)^{k+2}\bigr)}
$$

### Q23

#### Solution

**V.2.** Supprimer un sommet isolé ne change aucune arête. Une couverture du graphe réduit couvre encore le graphe initial, et on peut ôter l’isolé de toute couverture initiale sans découvrir d’arête. Les minima sont égaux, d’où

$$
\boxed{R(G,k)\iff R(G-\{v\},k)}
$$

### Q24

#### Solution

**V.3.** Une couverture omettant $v$ contient tous ses voisins. Pour $d(v)\ge k+1$, elle excède le budget. Toute solution de taille au plus $k$ contient donc $v$ et sa restriction couvre le graphe réduit avec au plus $k-1$ sommets. Dans l’autre sens, réintroduire $v$ couvre toutes les arêtes supprimées.

$$
\boxed{R(G,k)\iff R(G-\{v\},k-1)}
$$

### Q25

#### Solution

**V.4.** Calculer les degrés par sommation des lignes de la matrice et marquer tous les sommets actifs. À chaque tour, parcourir le tableau des degrés des sommets actifs pour trouver une règle applicable avec le budget courant. Désactiver le sommet supprimé, parcourir sa ligne pour diminuer les degrés de ses voisins actifs et ajuster le budget selon la règle.

L’initialisation et la construction de la matrice finale coûtent chacune $O(n^2)$. On effectue au plus $n$ suppressions de coût $O(n)$ et un dernier test. Pour cette implantation qui lit toute la matrice initiale,

$$
\boxed{T(n)=\Theta(n^2)}
$$

### Q26

#### Solution

**V.5.** À l’arrêt, la première règle exclut tout sommet isolé et la seconde exclut tout degré strictement supérieur au budget courant. Pour chaque sommet restant,

$$
\begin{aligned}
d_{G'}(v)&\ge 1\\
d_{G'}(v)&\le k'
\end{aligned}
$$

Si l’instance réduite est positive, soit $C$ une couverture de taille au plus $k'$. Chacune des arêtes est comptée au moins une fois dans la somme des degrés sur $C$. Ainsi

$$
\begin{aligned}
|E(G')|&\le \sum_{v\in C}d_{G'}(v)\\
&\le k'|C|\\
&\le (k')^2
\end{aligned}
$$

Tout sommet hors de $C$ a un voisin et celui-ci est dans $C$. En choisissant pour chacun une arête vers $C$, on obtient des arêtes distinctes. Par conséquent,

$$
\begin{aligned}
|V(G')|&\le |C|+|E(G')|\\
&\le k'+(k')^2
\end{aligned}
$$

### Q27

#### Solution

**V.6.** Renvoyer le couple obtenu après épuisement des deux règles. Par V.2 et V.3, la réponse est préservée à chaque étape et le budget ne croît jamais. Le calcul est polynomial par V.4. Si l’entrée est positive, la sortie l’est aussi, donc son budget est non négatif et V.5 donne

$$
\begin{aligned}
|V(G')|&\le (k')^2+k'\\
&\le k^2+k
\end{aligned}
$$

Les trois conditions sont satisfaites. **On obtient un noyau de taille $k^2+k$.**

## Partie VI

### Q28

#### Solution

**VI.1.** Le dessin est un carré $abce$ surmonté du triangle $cde$. L’arête $ce$ est commune aux deux. Le système $\mathrm{OLNEEC}(G)$ s’écrit

$$
\begin{aligned}
x_a+x_b&\ge 1\\
x_b+x_c&\ge 1\\
x_c+x_d&\ge 1\\
x_d+x_e&\ge 1\\
x_e+x_a&\ge 1\\
x_c+x_e&\ge 1\\
(x_a,x_b,x_c,x_d,x_e)&\in\{0,1\}^5
\end{aligned}
$$

La quantité à minimiser est **$x_a+x_b+x_c+x_d+x_e$**.

### Q29

#### Solution

**VI.2.** Les coordonnées sont dans $[0,1]$ pour les quatre vecteurs. Testons les six arêtes dans l’ordre de VI.1.

| Vecteur | Sommes sur les six arêtes | Conclusion |
| --- | --- | --- |
| $(1/2,1/2,1/2,1/2,1/2)$ | $(1,1,1,1,1,1)$ | **Oui**, taille $5/2$ |
| $(1/3,1/3,2/3,2/3,1/3)$ | $(2/3,1,4/3,1,2/3,1)$ | **Non**, défaut sur $ab$ et $ea$ |
| $(1,1,0,1,0)$ | $(2,1,1,1,1,0)$ | **Non**, défaut sur $ce$ |
| $(1,0,1,1,0)$ | $(1,1,2,1,1,1)$ | **Oui**, taille $3$ |

### Q30

#### Solution

**VI.3.** Attribuer $1/2$ à chaque sommet donne une somme égale à 1 sur chaque arête. Cette solution fractionnaire a pour taille $n/2$, d’où

$$
\boxed{\tau_f(G)\le n/2}
$$

Sur le graphe complet, I.2 entraîne

$$
\tau(K_n)-\tau_f(K_n)\ge n/2-1
$$

Ce minorant tend vers l’infini. **L’écart additif n’est pas majoré par une constante.**

### Q31

#### Solution

**VI.4.** On classe les coordonnées de l’optimum fractionnaire $x$ par rapport au seuil $1/2$. Les ensembles $V_0$, $V_{1/2}$ et $V_1$ regroupent respectivement les sommets de valeur inférieure, égale et supérieure à ce seuil, les deux inégalités étant strictes. Si $u$ est dans $V_0$, chaque voisin $v$ vérifie

$$
\begin{aligned}
x_v&\ge 1-x_u\\
&>1/2
\end{aligned}
$$

Ainsi **$V_0$ est indépendant et aucune arête ne le relie à $V_{1/2}$**.

### Q32

#### Solution

**VI.5.** Posons $C=V_{1/2}\cup V_1$. Son complément est indépendant par VI.4, donc $C$ est couvrant. Chaque sommet retenu contribue au moins $1/2$ à l’objectif. Toute solution entière étant admissible pour la relaxation, on obtient

$$
\begin{aligned}
|C|&\le 2\sum_{v\in C}x_v\\
&\le 2\tau_f(G)\\
&\le 2\tau(G)
\end{aligned}
$$

Calculer un optimum fractionnaire par l’algorithme polynomial admis, puis renvoyer les sommets de valeur au moins $1/2$ par un parcours du vecteur. **C’est une 2-approximation polynomiale.**

### Q33

#### Solution

**VI.6.** Soit $S^*$ une couverture minimum et posons

$$
S=(V_{1/2}\cap S^*)\cup V_1
$$

Toute arête touchant $V_1$ est couverte par $S$. D’après VI.4, toute autre arête a ses deux extrémités dans $V_{1/2}$. L’une au moins appartient à $S^*$, donc à $S$. Ainsi **$S$ est couvrant**.

### Q34

#### Solution

**VI.7.** Posons $A=V_1\setminus S^*$ et $B=V_0\cap S^*$. Construisons $y$ à partir de $x$. On retranche $\varepsilon$ sur $A$, on l’ajoute sur $B$ et on laisse les autres coordonnées inchangées. Si $V_0\cup V_1$ est vide, le vecteur ne change pas. Sinon, le pas est le minimum d’un ensemble fini non vide de distances strictement positives.

$$
\varepsilon=\min_{v\in V_0\cup V_1}\left|x_v-\frac12\right|
$$

Les coordonnées modifiées se rapprochent de $1/2$ sans le franchir. Toutes restent donc dans $[0,1]$.

Toute arête sans extrémité dans $A$ conserve une somme au moins égale à 1. Considérons maintenant une arête $uv$ avec $u$ dans $A$. Puisque $S^*$ couvre cette arête et omet $u$, il contient $v$. Deux cas subsistent.

- Si $v$ appartient à $V_0$, il appartient à $B$. Son gain compense exactement la perte en $u$, donc $y_u+y_v=x_u+x_v$.
- Sinon, $v$ garde une valeur au moins égale à $1/2$. La nouvelle valeur en $u$ est elle aussi au moins égale à ce seuil.

Chaque contrainte d’arête est respectée. **Le vecteur $y$ est une couverture fractionnaire.**

### Q35

#### Solution

**VI.8.** Comparons $S$ à $S^*$. Avec les notations de VI.7, la construction de VI.6 retire les sommets de $B$ et ajoute ceux de $A$. Or $x$ est optimal et $y$ est admissible, donc

$$
\begin{aligned}
0&\le \sum_{v\in V(G)}(y_v-x_v)\\
&=\varepsilon\bigl(|B|-|A|\bigr)
\end{aligned}
$$

Pour un pas strictement positif, on en déduit $|A|\le |B|$. Si le pas est nul, les deux ensembles sont vides et cette inégalité reste vraie. Il vient

$$
\begin{aligned}
|S|&=|S^*|-|B|+|A|\\
&\le |S^*|
\end{aligned}
$$

Puisque $S$ couvre le graphe par VI.6 et que $S^*$ est minimum, **$S$ est aussi une couverture minimum**.

### Q36

#### Solution

**VI.9.** En cas de rejet à la ligne 3, le minimum fractionnaire dépasse $k$. Or le minimum entier lui est supérieur ou égal. Si la condition de la ligne 4 est satisfaite, la seule contribution des sommets de valeur $1/2$ donne

$$
\begin{aligned}
\tau_f(G)&\ge \frac{|V_{1/2}|}{2}\\
&> k
\end{aligned}
$$

**Les deux tests impliquent $\tau(G)>k$.** La ligne 4 est redondante. Si sa condition est vraie, la ligne 3 a déjà provoqué le rejet.

### Q37

#### Solution

**VI.10.** Posons $H=G-V_0-V_1$, le graphe induit par $V_{1/2}$. D’après VI.8, il existe une couverture minimum de $G$ contenant tout $V_1$ et aucun sommet de $V_0$. En retirer $V_1$ laisse une couverture de $H$. Donc

$$
\tau(H)\le \tau(G)-|V_1|
$$

Réciproquement, adjoindre $V_1$ à une couverture de $H$ couvre toutes les autres arêtes par VI.4. Ainsi

$$
\tau(G)\le \tau(H)+|V_1|
$$

On obtient l’identité et la décision demandée.

$$
\boxed{\tau(G)=|V_1|+\tau(H)}
$$

$$
\boxed{R(G,k)\iff R(H,k-|V_1|)}
$$

Renvoyons **le couple $(H,k-|V_1|)$**. Son calcul est polynomial par l’hypothèse de VI.5 et le budget ne croît pas. Si l’entrée est positive, VI.9 assure que $H$ a au plus $2k$ sommets. Cette condition de taille suffit par la définition de V, même si des instances négatives donnent un budget négatif. On a donc **un noyau de taille $2k$**. La recherche exhaustive de la ligne 5 sert ensuite à le résoudre.

## Bilan

Sur un arbre, l’échange au voisin d’une feuille et la programmation dynamique donnent deux algorithmes linéaires. Sur un graphe quelconque, le couplage et la relaxation fractionnaire fournissent deux approximations de facteur deux. Pour la décision, le branchement sur un sommet de degré au moins trois ramène le temps à $O(1{,}4656^k n^2)$. Les réductions par les degrés puis par l’optimum fractionnaire donnent deux noyaux. Sur les instances positives, ils ont respectivement au plus $k^2+k$ et $2k$ sommets.

# ENS MPI — Informatique fondamentale 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/e9ec4bed80d7c3aedc964ac2be85c83a045dd227#diff-8bb25d7725b38f16e57c3c8c690abfadf5924458d1cf4aa9318959a5a4f01d2b) |

## Présentation du sujet

**Couverture minimale d’un graphe** est l’épreuve de quatre heures commune à MP et MPI. Les 37 questions sont numérotées en continu, avec le repère du sujet au début de chaque solution. On note $n$ le nombre de sommets de $G$ et $m$ son nombre d’arêtes. On écrit $uv$ pour l’arête $\{u,v\}$.

Un ensemble couvrant rencontre toute arête. Son cardinal minimum est $\tau(G)$. Après le calcul de cette valeur sur quelques familles, on étudie les arbres, l’approximation puis la décision avec un budget $k$. On construit enfin deux noyaux, l’un de taille quadratique, l’autre de taille linéaire en ce budget.

## Partie I — Couverture, indépendance et couplage

### Q1

#### Solution

**I.1.** Le dessin donne le triangle $bcd$ et l’arête $ab$.

- Deux sommets au moins sont nécessaires pour le triangle et $\{b,c\}$ couvre aussi $ab$. Ainsi **$\tau(G)=2$**.
- Un indépendant contient au plus un sommet du triangle, en plus de $a$. L’ensemble $\{a,c\}$ convient, donc **$\alpha(G)=2$**.
- Les arêtes $ab$ et $cd$ sont disjointes. Tout couplage utilise deux sommets par arête et il n’y a que quatre sommets. Ainsi **$\mu(G)=2$**.

### Q2

#### Solution

**I.2.** Dans le **graphe complet**, deux sommets omis formeraient une arête non couverte. On peut en omettre un, y compris pour $n=1$.

$$\boxed{\tau(K_n)=n-1}$$

**Chemin.** Les $\lfloor n/2\rfloor$ arêtes de la forme $\{2i-1,2i\}$ sont disjointes et exigent chacune un sommet distinct. Les sommets de numéro pair rencontrent toutes les arêtes. Pour $n=1$, cette couverture est vide.

$$\boxed{\tau(P_n)=\lfloor n/2\rfloor}$$

**Cycle.** Pour $n\ge 3$, chacun des sommets choisis couvre au plus deux des $n$ arêtes. Les sommets pairs suffisent si $n$ est pair. Si $n$ est impair, on y ajoute le sommet $1$ pour couvrir l’arête de fermeture. Pour $n=2$, la simplicité du graphe fait que l’ajout de l’arête existante ne change pas $P_2$. Sur le domaine de définition du sujet, soit $n\ge 2$, on a donc

$$\boxed{\tau(C_n)=\lceil n/2\rceil}$$

**Graphe biparti complet.** Une classe entière suffit. Si aucune des deux classes n’est entièrement choisie, deux sommets omis, un dans chaque classe, forment une arête non couverte. D’où

$$\boxed{\tau(K_{a,b})=\min(a,b)}$$

### Q3

#### Solution

**I.3.** Soit $X\subseteq V(G)$. Une arête échappe à $X$ exactement quand ses deux extrémités appartiennent à $V(G)\setminus X$. Ainsi **$X$ couvre le graphe si et seulement si son complément est indépendant**. Le passage au complément échange les couvertures de taille $t$ et les indépendants de taille $n-t$. En minimisant $t$, on obtient

$$\boxed{\tau(G)=n-\alpha(G)}$$

### Q4

#### Solution

**I.4.** Soient $M$ un couplage et $X$ une couverture. À chaque arête de $M$, associons une de ses extrémités dans $X$. Cette application est injective car les arêtes de $M$ sont disjointes. En choisissant un couplage maximum et une couverture minimum, on trouve

$$\boxed{\tau(G)\ge\mu(G)}$$

### Q5

#### Solution

**I.5.** Énumérer les $2^n$ vecteurs binaires de longueur $n$. Pour chacun, examiner le triangle supérieur de la matrice d’adjacence. Pour chaque arête $uv$ ainsi lue, rejeter le vecteur si ses coordonnées en $u$ et en $v$ sont toutes deux nulles. Parmi les vecteurs acceptés, mémoriser celui de plus petit poids et **renvoyer l’ensemble des indices de ses bits à un**.

Chaque partie est examinée et le test accepte exactement les couvertures. Le calcul du poids, le passage au vecteur suivant et la copie éventuelle coûtent $O(n)$ par vecteur. Le test coûte $O(n^2)$, soit au total

$$\boxed{O(2^n n^2)}$$

## Partie II — Deux algorithmes pour les arbres

### Q6

#### Solution

**II.1.** Soit $X$ une couverture minimum. Si $u\in X$, alors $v$ ne peut appartenir à $X$. On pourrait en effet retirer la feuille sans découvrir son unique arête, ce qui contredirait la minimalité. Si $u\notin X$, il faut $v\in X$ pour couvrir $uv$. Remplaçons $v$ par $u$. Aucune autre arête n’était couverte par $v$ et le cardinal est conservé. **Il existe donc un optimum contenant $u$ et excluant $v$.**

### Q7

#### Solution

**II.2.** On conserve les ensembles $T[v]$ initiaux. Un sommet actif est encore présent et $d[v]$ compte ses voisins actifs. Désactiver $u$ supprime donc implicitement toutes ses arêtes.

```text
CouvertureArbre(T)
    S ← ensemble vide
    F ← file vide
    pour chaque sommet v
        actif[v] ← vrai
        d[v] ← cardinal(T[v])
        si d[v] = 1 alors enfiler(F, v)
    tant que F n'est pas vide
        v ← défiler(F)
        si actif[v] et d[v] = 1 alors
            u ← l'unique élément actif de T[v]
            ajouter u à S
            actif[u] ← faux
            pour chaque w dans T[u]
                si actif[w] alors
                    d[w] ← d[w] - 1
                    si d[w] = 1 alors enfiler(F, w)
    renvoyer S
```

Le graphe actif $H$ reste une forêt. Par II.1 appliquée à la composante de $v$, un optimum de $H$ contient $u$. Le retirer donne une couverture du reste et, réciproquement, l’ajouter couvre les arêtes supprimées. Ainsi

$$\tau(H)=1+\tau(H-\{u\})$$

Chaque degré actif passe au plus une fois par $1$. Toute feuille de degré un est donc mise en file et, si elle est encore de degré un à sa sortie, elle devient isolée pendant ce tour. À file vide, aucune composante ne peut contenir d’arête, car elle aurait une feuille de degré un. Les choix successifs forment donc **une couverture minimum**.

On utilise le parcours usuel de $T[v]$ en temps proportionnel à $1+|T[v]|$. Chaque liste est parcourue au plus une fois pour chercher un voisin actif et au plus une fois pour mettre à jour des degrés. La somme des longueurs vaut $2(n-1)$ et la file reçoit au plus $n$ entrées. **Le temps est en $O(n)$.**

### Q8

#### Solution

**II.3.** Enracinons l’arbre en $r$ et notons $F_v$ l’ensemble des enfants de $v$. Si l’on prend $v$, chaque sous-arbre peut être couvert librement. Sinon tous les enfants doivent être pris. Notons $D_1$ le coût $D_{\in}$ avec le sommet. Notons $D_0$ le coût $D_{\notin}$ sans le sommet. Dans les deux sommes, $w$ parcourt $F_v$. On obtient

$$
\begin{aligned}
D_1(v)&=1+\sum_w D(w)\\
D_0(v)&=\sum_w D_1(w)\\
D(v)&=\min\bigl(D_1(v),D_0(v)\bigr)
\end{aligned}
$$

```text
Calculer(v, parent)
    avec[v] ← 1
    sans[v] ← 0
    pour chaque w dans T[v]
        si w ≠ parent alors
            Calculer(w, v)
            avec[v] ← avec[v] + D[w]
            sans[v] ← sans[v] + avec[w]
    D[v] ← min(avec[v], sans[v])

TailleArbre(T)
    choisir une racine r
    Calculer(r, aucun)
    renvoyer D[r]
```

Pour une feuille sans enfant, les trois valeurs sont $1,0,0$ dans cet ordre. L’absence de cycle permet d’éviter les retours en excluant seulement le parent. On suppose, comme en II.2, que l’énumération des voisins de $v$ coûte $O(1+|T[v]|)$. Il y a un appel par sommet et chaque arête est lue dans deux voisinages, avec travail constant par lecture. On obtient **$\tau(T)=D(r)$ en temps $O(n)$**.

## Partie III — Heuristiques et approximation

### Q9

#### Solution

**III.1.** Après chaque tour, le graphe courant est le graphe initial privé des sommets de $S$. En effet, chaque ajout à $S$ s’accompagne de la suppression du même sommet et de toutes ses arêtes. Comme on supprime un sommet par tour, la boucle termine. S’il restait une arête initiale sans extrémité dans $S$, elle serait encore présente à l’arrêt. **Heuristique renvoie une couverture.**

### Q10

#### Solution

**III.2.** Pour $n\ge 2$, prenons l’étoile $K_{1,n-1}$. Le centre seul couvre le graphe et il existe une arête, donc l’optimum vaut $1$. On peut choisir une feuille après l’autre, car chacune reste de degré un tant que le centre est présent. Il y a alors $n-1$ choix, le maximum possible puisque le dernier sommet serait isolé. Ainsi

$$\boxed{\frac{\mathrm{Heuristique}(G)}{\mathrm{OPT}(G)}=n-1}$$

### Q11

#### Solution

**III.3.** Voici $G_4$. Les sommets $1,2,3,4$ forment $A_4$. La classe $B_4^1$ contient les feuilles $a,b,c,d$. Les trois classes suivantes sont $\{p,q\}$, $\{r\}$ et $\{s\}$. Les signes `+` marquent de simples coudes.

```text
              a
              |
    +---------1---------+
    |         |         |
    |         p         |
    |         |         |
    r---------2---------s---------+
    |         |         |         |
    |         b         |         |
    +---------3---------+         |
             /|                   |
            c |                   |
              q-------------------4---d
```

$$
\begin{aligned}
\boxed{\mathrm{OPT}(G_4)=4}\\
\boxed{\mathrm{Glouton}(G_4)=8}
\end{aligned}
$$

### Q12

#### Solution

**III.4.** Les arêtes issues de $B_n^1$ forment un couplage de taille $n$ puisque leurs voisins sont tous distincts. Comme $A_n$ couvre le graphe, **$\mathrm{OPT}(G_n)=n$**.

Faisons choisir à Glouton tous les sommets de $B_n$ par classes d’indices décroissants. Pendant le traitement de $B_n^k$, chaque sommet de $A_n$ a au plus un voisin par classe restante, donc au plus $k$ voisins. Les sommets encore présents de $B_n^k$ ont gardé leurs $k$ voisins, et les classes d’indice inférieur ont des degrés plus faibles. Chaque choix est donc autorisé, jusqu’au dernier sommet de la classe.

Sommons pour $j$ allant de $1$ à $n$. Notons $H_n$ la somme des inverses de ces entiers. En utilisant la minoration $\lfloor x\rfloor\ge x-1$, on obtient

$$
\begin{aligned}
\frac{\mathrm{Glouton}(G_n)}{\mathrm{OPT}(G_n)}&\ge \frac{1}{n}\sum_j\left\lfloor\frac{n}{j}\right\rfloor\\
&\ge H_n-1
\end{aligned}
$$

La série harmonique diverge. **Glouton n’admet aucun facteur d’approximation constant.**

### Q13

#### Solution

**III.5.** Approx ajoute à $S$ les deux extrémités de chaque arête choisie et retire ces deux sommets du graphe. La boucle finit après au plus $\lfloor n/2\rfloor$ tours. Le graphe résiduel, induit par $V(G)\setminus S$, n’a alors aucune arête. Ce complément est indépendant. Par la caractérisation de I.3, **$S$ est une couverture**.

### Q14

#### Solution

**III.6.** Deux arêtes choisies à des tours différents sont disjointes puisque leurs extrémités sont supprimées aussitôt. Leur ensemble $M$ est un couplage. D’après I.4 et III.5, la couverture obtenue vérifie

$$
\begin{aligned}
|S|&=2|M|\\
&\le 2\mu(G)\\
&\le 2\tau(G)
\end{aligned}
$$

Cette borne vaut pour tout ordre de choix. **Approx est une 2-approximation**, y compris au sens multiplicatif sur le graphe sans arête, où elle renvoie l’ensemble vide.

### Q15

#### Solution

**III.7.** Pour tout entier $t\ge 1$, soit $M_t$ la réunion disjointe de $t$ arêtes. Une extrémité par arête est nécessaire et suffisante pour une couverture minimum. Approx traite chacune des $t$ arêtes et prend les deux extrémités. Le rapport vaut donc

$$\boxed{\frac{\mathrm{Approx}(M_t)}{\mathrm{OPT}(M_t)}=2}$$

Cette famille infinie **exclut toute constante strictement inférieure à $2$**.

## Partie IV — Décision et complexité paramétrée

### Q16

#### Solution

**IV.1.** Répondre NON si $k<0$ et OUI si $k\ge n$. Dans les autres cas, énumérer les parties de taille exactement $k$ et répondre OUI dès que l’une couvre toutes les arêtes. Répondre NON si aucune ne convient. Une couverture de taille inférieure peut toujours être complétée à taille $k$ en ajoutant des sommets.

Il y a au plus $n^k$ candidats. Chacun se génère en $O(n)$ par passage à la combinaison suivante et se vérifie en $O(n^2)$ par I.5. Le cas $k=0$ teste la partie vide. **Le coût est $O(n^{k+2})$ pour un budget naturel.**

### Q17

#### Solution

**IV.2.** Une couverture de taille au plus $k$ rencontre l’arête $uv$. Si elle contient $u$, le retirer laisse une couverture de $G-\{u\}$ de taille au plus $k-1$. Le même argument vaut si elle contient $v$.

Réciproquement, toute couverture de l’un des deux graphes réduits de taille au plus $k-1$ se prolonge en ajoutant le sommet retiré, qui couvre toutes les arêtes disparues. **Les deux sous-problèmes sont donc reliés par un « ou » inclusif.**

### Q18

#### Solution

**IV.3.** On applique IV.2 à une arête quelconque, en partant de la même matrice initiale pour former les deux sous-problèmes.

```text
Décider(G, k)
    si k < 0 alors renvoyer NON
    chercher une arête dans la matrice de G
    si aucune arête n'existe alors renvoyer OUI
    si k = 0 alors renvoyer NON
    soit {u, v} l'arête trouvée
    si Décider(G privé de u, k - 1) = OUI alors renvoyer OUI
    renvoyer Décider(G privé de v, k - 1)
```

Les cas terminaux traduisent la contrainte de budget et le fait que l’ensemble vide couvre exactement les graphes sans arête. Chaque appel récursif diminue le budget d’une unité. Par récurrence sur ce budget, IV.2 prouve que **l’algorithme décide bien si $\tau(G)\le k$**.

L’arbre binaire des appels a une profondeur au plus égale à $k$, donc au plus $2^{k+1}-1$ nœuds. La recherche d’une arête et même la copie des matrices réduites coûtent $O(n^2)$ par nœud. Le temps total est

$$\boxed{O(2^k n^2)}$$

### Q19

#### Solution

**IV.4.** Si tous les degrés sont au plus deux, chaque composante est **un sommet isolé, un chemin ou un cycle de longueur au moins trois**. En effet, si elle contient un cycle, les sommets du cycle ont déjà leurs deux voisins et la connexité interdit tout autre sommet. Sinon c’est un arbre. Si un plus long chemin ne contenait pas toute la composante, une arête le relierait à un sommet extérieur. Elle prolongerait le chemin à une extrémité ou donnerait un troisième voisin à un sommet intérieur.

**Avec des listes de voisins**, parcourir chaque composante une fois. Pour une composante de taille $t$, compter $\lceil t/2\rceil$ si tous les degrés valent deux, et $\lfloor t/2\rfloor$ sinon, isolés compris. D’après I.2, la somme de ces coûts, que l’on compare à $k$, est l’optimum. En effet, toute couverture se restreint à chaque composante et on peut réunir leurs optima. Le parcours est en $O(n)$ car la somme des degrés est au plus $2n$.

**Avec la seule matrice imposée, le temps linéaire demandé est impossible.** Considérons un chemin à trois sommets et $n-3$ isolés, avec $k=1$. La réponse est OUI. Ajouter une arête entre deux isolés la change en NON et laisse le degré maximum égal à deux. Si aucune des deux cases symétriques de cette paire n’a été lue, les deux entrées sont indiscernables. Un algorithme exact doit donc lire au moins $\binom{n-3}{2}$ cases dans le pire cas. Un balayage de la matrice fournit les listes, d’où un coût optimal **$\Theta(n^2)$** sur cette représentation.

### Q20

#### Solution

**IV.5.** Soit $X$ une couverture de taille au plus $k$.

- Si $v\in X$, son retrait laisse une couverture de $G-\{v\}$ de taille au plus $k-1$.
- Si $v$ est absent de $X$, chaque arête incidente impose son autre extrémité. Ainsi $N(v)\subseteq X$. En retirant ces voisins de $X$, on couvre encore $G-N[v]$ avec au plus $k-d(v)$ sommets.

Réciproquement, on complète la première solution par $v$ et la seconde par $N(v)$. Dans le second cas, même les arêtes incidentes à $v$ sont couvertes par ses voisins. **L’existence d’une des deux solutions réduites avec son budget équivaut à celle d’une couverture de taille au plus $k$.**

### Q21

#### Solution

**IV.6.** On utilise Décider de IV.3 pour les petits budgets et le calcul par composantes de IV.4 lorsque tous les degrés sont au plus deux.

```text
DéciderRapide(G, k)
    si k < 0 alors renvoyer NON
    si k < 3 alors renvoyer Décider(G, k)
    construire les listes et les degrés à partir de la matrice
    si tous les degrés sont au plus 2 alors
        t ← somme des coûts des composantes de IV.4
        renvoyer OUI si t ≤ k, sinon NON
    choisir v de degré d au moins 3
    si DéciderRapide(G privé de v, k - 1) = OUI alors renvoyer OUI
    si d > k alors renvoyer NON
    renvoyer DéciderRapide(G privé de N[v], k - d)
```

Les cas de base sont corrects par IV.3 et IV.4. Ailleurs, IV.5 justifie les appels et l’élimination de la seconde branche lorsque son budget serait négatif. Le budget décroît strictement, ce qui prouve la terminaison et la correction par récurrence.

Pour majorer le coût, comptons les deux branches même en cas de succès précoce et comptons une branche impossible comme une feuille NON. Pour les budgets $0,1,2$, le traitement complet de IV.3 tient en $O(n^2)$ et compte comme une feuille. La fonction $f$ du sujet vaut un aux trois premiers rangs. Elle reste positive et croît ensuite, puisqu’à chaque étape on ajoute à la valeur précédente un terme positif.

Raisonnons par récurrence pour $k\ge 3$. Une feuille isolée respecte la borne. En cas de branchement, le premier budget vaut $k-1$ et le second ne dépasse pas $k-3$. Les deux sous-arbres ont donc au plus $f(k-1)$ et $f(k-3)$ feuilles respectivement, même si le second se réduit à une feuille NON. Ces majorants ont pour somme

$$f(k-1)+f(k-3)=f(k)$$

L’arbre binaire ainsi complété a au plus $2f(k)-1$ nœuds. Chaque nœud coûte $O(n^2)$ hors appels, construction des listes et copies comprises. La borne admise sur $f$ donne

$$\boxed{O\bigl(1{,}4656^{k}n^2\bigr)}$$

## Partie V — Réduction à un noyau de taille quadratique

### Q22

#### Solution

**V.1.** Calculons le noyau $(G',k')$ en temps polynomial en $n$ et posons $n'=|V(G')|$. Si $n'>f(k)$, la condition (ii) du sujet impose NON. Un budget négatif impose aussi NON et un budget au moins égal à $n'$ donne OUI. Sinon, IV.1 appliquée au noyau suffit par équivalence. Lorsque la comparaison à $f(k)$ est possible en temps polynomial en $n$, le coût de cette dernière étape est en $O((n')^{k'+2})$. Comme $n'\le f(k)$ et $k'\le k$, le temps total est, pour un polynôme $P$,

$$\boxed{O\bigl(P(n)+f(k)^{k+2}\bigr)}$$

Même sans hypothèse de calcul rapide de $f$, l’existence annoncée se justifie. Si $f$ est bornée, il suffit d’utiliser un majorant entier constant à la place de $f(k)$ pour le rejet, puis de résoudre le noyau de taille bornée par I.5. Si $f$ est croissante et non bornée, elle vaut au moins $8$ à partir d’un rang fixe. Utilisons alors IV.3 sur le graphe initial. Lorsque $2^k\le n$, son coût est en $O(n^3)$. Dans le cas contraire, $2^k n^2$ est inférieur à $8^k$, absorbé par $f(k)^{k+2}$ à partir de ce rang. Pour les valeurs de $k$ inférieures à ce rang fixe, le coût reste en $O(n^2)$.

### Q23

#### Solution

**V.2.** Si $v$ est isolé, le retirer d’une couverture éventuelle ne découvre aucune arête. Inversement, une couverture de $G-\{v\}$ rencontre déjà toutes les arêtes de $G$. On a même

$$\boxed{\tau(G)=\tau(G-\{v\})}$$

**La décision est inchangée à budget constant.**

### Q24

#### Solution

**V.3.** Si $d(v)\ge k+1$, omettre $v$ exige de prendre ses voisins distincts, donc plus de $k$ sommets. Toute couverture de taille au plus $k$ contient alors $v$. Le retirer laisse une couverture de $G-\{v\}$ de taille au plus $k-1$. Inversement, ajouter $v$ à une telle couverture suffit à retrouver une solution pour $G$. **Supprimer $v$ et diminuer le budget d’une unité préserve la réponse.**

### Q25

#### Solution

**V.4.** Initialiser les degrés en sommant les lignes de la matrice et marquer tous les sommets actifs. À chaque étape, parcourir le tableau des degrés pour trouver un sommet actif de degré nul ou strictement supérieur au budget courant. Si aucun ne convient, arrêter. Sinon désactiver le sommet, décrémenter les degrés de ses voisins actifs en lisant sa ligne et actualiser le budget selon la règle choisie.

L’initialisation coûte $O(n^2)$. Il y a au plus $n$ suppressions, chacune en $O(n)$, puis une dernière recherche et, au besoin, une extraction de la matrice des sommets actifs en $O(n^2)$. **Cette implantation prend un temps $\Theta(n^2)$** puisque l’initialisation lit la matrice entière.

### Q26

#### Solution

**V.5.** À l’arrêt, aucun sommet de $G'$ n’est isolé et aucun n’a de degré strictement supérieur à $k'$. Pour tout sommet restant,

$$
\begin{aligned}
d_{G'}(v)&\ge 1\\
d_{G'}(v)&\le k'
\end{aligned}
$$

Supposons qu’il existe une couverture $X$ de taille au plus $k'$. Toutes les arêtes touchent $X$ et chacun de ses sommets en rencontre au plus $k'$. Ainsi

$$\boxed{|E(G')|\le (k')^2}$$

Pour chaque sommet hors de $X$, choisissons une arête incidente. Son autre extrémité appartient à $X$. Les arêtes choisies sont donc distinctes et le nombre de sommets hors de $X$ est au plus $|E(G')|$. En ajoutant les sommets de $X$, on obtient

$$\boxed{|V(G')|\le k'+(k')^2}$$

### Q27

#### Solution

**V.6.** Chaque suppression préserve la réponse par V.2 et V.3. Le calcul est polynomial par V.4 et le budget n’augmente jamais. Si l’entrée est positive, la sortie l’est aussi, de sorte que $k'$ est non négatif. Comme $k'\le k$, V.5 donne

$$|V(G')|\le k^2+k$$

**Le couple $(G',k')$ est un noyau de taille $k^2+k$.**

## Partie VI — Optimisation linéaire et noyau de taille linéaire

### Q28

#### Solution

**VI.1.** Le graphe est le carré $abce$ complété par le triangle $cde$ sur le côté commun $ce$. Avec les coordonnées dans l’ordre $a,b,c,d,e$, le système **$\mathrm{OLNEEC}(G)$** s’écrit

$$
\begin{aligned}
(x_a,x_b,x_c,x_d,x_e)&\in\{0,1\}^5\\
x_a+x_b&\ge 1\\
x_b+x_c&\ge 1\\
x_c+x_d&\ge 1\\
x_d+x_e&\ge 1\\
x_e+x_a&\ge 1\\
x_c+x_e&\ge 1
\end{aligned}
$$

Pour obtenir la couverture minimale, on minimise $x_a+x_b+x_c+x_d+x_e$ sous ces contraintes.

### Q29

#### Solution

**VI.2.** Toutes les coordonnées proposées sont dans $[0,1]$. Il reste à vérifier les six contraintes d’arête.

- $(1/2,1/2,1/2,1/2,1/2)$ est **admissible, de taille $5/2$**. Chaque somme d’arête vaut un.
- $(1/3,1/3,2/3,2/3,1/3)$ est **non admissible**. Les sommes sur $ab$ et $ae$ ne valent que $2/3$.
- $(1,1,0,1,0)$ est **non admissible**. La somme sur $ce$ est nulle.
- $(1,0,1,1,0)$ est **admissible, de taille $3$**. Les deux seuls zéros sont en $b$ et $e$, non adjacents.

### Q30

#### Solution

**VI.3.** Le vecteur constant de valeur $1/2$ est admissible, puisque la somme vaut un sur chaque arête. Son coût donne

$$\boxed{\tau_f(G)\le n/2}$$

D’après I.2, le graphe complet a pour couverture minimale $n-1$. Par conséquent,

$$\tau(K_n)-\tau_f(K_n)\ge n/2-1$$

Ce minorant tend vers l’infini. **Il n’existe aucune constante additive $A$ convenant à tous les graphes.**

### Q31

#### Solution

**VI.4.** Fixons un optimum fractionnaire $x$ et répartissons les sommets selon la position de leur poids par rapport à $1/2$. Les classes $V_0$, $V_{1/2}$ et $V_1$ correspondent respectivement aux poids strictement inférieurs, égaux et strictement supérieurs au seuil. Soit $uv$ une arête avec $u\in V_0$. La contrainte impose

$$
\begin{aligned}
x_v&\ge 1-x_u\\
&>1/2
\end{aligned}
$$

Donc **tout voisin d’un sommet de $V_0$ appartient à $V_1$**. Cela prouve à la fois l’indépendance de $V_0$ et l’absence d’arête entre $V_0$ et $V_{1/2}$.

### Q32

#### Solution

**VI.5.** Soit $R=V_{1/2}\cup V_1$. Son complément $V_0$ est indépendant par VI.4, donc $R$ est couvrant par I.3. Chaque sommet retenu contribue pour au moins $1/2$ à l’objectif et les autres contributions sont positives ou nulles. D’où

$$
\begin{aligned}
|R|&\le 2\sum_v x_v\\
&=2\tau_f(G)\\
&\le 2\tau(G)
\end{aligned}
$$

La dernière inégalité tient à ce que toute couverture entière est admissible pour la relaxation. **Calculer un optimum fractionnaire par l’algorithme polynomial admis, puis renvoyer les sommets de coordonnée au moins $1/2$, donne une 2-approximation polynomiale.** Le parcours final coûte $O(n)$.

### Q33

#### Solution

**VI.6.** Soit $S^\ast$ une couverture entière minimum. On pose, comme dans le sujet,

$$S=(V_{1/2}\cap S^\ast)\cup V_1$$

Toute arête qui touche $V_1$ est couverte par $S$. D’après VI.4, une arête qui évite $V_1$ a ses deux extrémités dans $V_{1/2}$. Au moins une appartient à $S^\ast$, donc à $S$. **Ainsi $S$ couvre $G$.**

### Q34

#### Solution

**VI.7.** Écrivons $A=V_1\setminus S^\ast$ et $B=V_0\cap S^\ast$. Si $V_0\cup V_1$ est vide, le pas vaut zéro et $y=x$. Sinon, posons $U=V_0\cup V_1$. Le pas du sujet est la plus petite distance au seuil lorsque $v$ parcourt $U$.

$$\varepsilon=\min_{v\in U}\left|x_v-\tfrac12\right|$$

Dans ce cas, le pas est strictement positif puisque les distances sont toutes non nulles et en nombre fini. En retranchant $\varepsilon$ sur $A$, on reste au moins à $1/2$. En l’ajoutant sur $B$, on reste au plus à $1/2$. Les autres coordonnées ne changent pas. Toutes restent ainsi dans $[0,1]$.

Une arête qui ne touche pas $A$ ne subit aucune baisse. Considérons une arête $uv$ avec $u\in A$. Puisque $u$ est absent de la couverture $S^\ast$, on a $v\in S^\ast$. Deux cas suffisent.

- Si $v\in V_0$, alors $v\in B$. Son augmentation compense exactement la baisse en $u$, donc $y_u+y_v=x_u+x_v$.
- Sinon, $v$ reste au moins au seuil, tout comme $u$. La somme est donc au moins un.

**Le vecteur $y$ est une couverture fractionnaire admissible.**

### Q35

#### Solution

**VI.8.** Reprenons les ensembles $A$ et $B$ de VI.7. Pour obtenir $S$ à partir de $S^\ast$, on ajoute les sommets du premier et on retire ceux du second. Si le pas est nul, les deux ensembles sont vides et $S=S^\ast$. Sinon, l’optimalité fractionnaire de $x$ et l’admissibilité de $y$ donnent

$$
\begin{aligned}
0&\le\sum_v(y_v-x_v)\\
&=\varepsilon\bigl(|B|-|A|\bigr)
\end{aligned}
$$

Comme $\varepsilon>0$, on a $|A|\le |B|$. Par conséquent

$$
\begin{aligned}
|S|&=|S^\ast|+|A|-|B|\\
&\le |S^\ast|
\end{aligned}
$$

Or $S$ couvre $G$ par VI.6 et $S^\ast$ est minimum. L’égalité est donc nécessaire. **$S$ est une couverture minimum qui contient tout $V_1$ et évite $V_0$.**

### Q36

#### Solution

**VI.9.** Si la ligne 3 renvoie NON, le coût fractionnaire minimum est strictement supérieur à $k$. Comme $\tau(G)\ge\tau_f(G)$, la réponse est NON.

À la ligne 4, chacun des sommets de $V_{1/2}$ contribue exactement pour un demi à ce coût. Si $|V_{1/2}|>2k$, alors

$$
\begin{aligned}
\tau(G)&\ge\tau_f(G)\\
&\ge \tfrac12|V_{1/2}|\\
&>k
\end{aligned}
$$

**Les deux motifs de rejet sont valides.** Le second est déjà exclu quand on a franchi le premier test.

### Q37

#### Solution

**VI.10.** Posons $H=G-V_0-V_1$. C’est le graphe induit par $V_{1/2}$. Par VI.8, il existe une couverture minimum $S$ du graphe initial contenant tout $V_1$ et évitant $V_0$. En lui retirant $V_1$, on couvre $H$. Ainsi

$$\tau(H)\le \tau(G)-|V_1|$$

Réciproquement, ajoutons $V_1$ à une couverture minimum de $H$. Toute arête hors de $H$ touche $V_1$ par VI.4. Aucun sommet ajouté n’appartient à $H$, d’où

$$\tau(G)\le |V_1|+\tau(H)$$

On a donc **$\tau(G)=|V_1|+\tau(H)$**. En comparant à $k$, on obtient l’équivalence demandée entre $\tau(G)\le k$ et $\tau(H)\le k-|V_1|$.

Le calcul de l’optimum fractionnaire est polynomial par hypothèse. Le classement des sommets et l’extraction de la sous-matrice le sont aussi. **Le noyau est le couple $(H,k-|V_1|)$**, dont le budget ne dépasse pas $k$. Sur toute entrée positive, VI.9 garantit

$$\boxed{|V(H)|\le 2k}$$

On peut donc renvoyer ce couple avant toute recherche exhaustive. En cas de rejet anticipé, on peut aussi renvoyer le graphe vide avec budget $-1$ pour un budget initial naturel. **Le noyau est de taille $2k$.**

## Bilan

La complémentation relie couverture et indépendant, et tout couplage fournit un minorant. Ces deux outils suffisent à certifier de nombreux optima et à prouver le facteur deux d’Approx. Sur un arbre, l’échange en une feuille et la programmation dynamique donnent deux algorithmes linéaires.

Pour la décision, le choix entre un sommet et tous ses voisins conduit au temps $O(1{,}4656^k n^2)$. Les réductions locales laissent au plus $k^2+k$ sommets sur une instance positive. La relaxation linéaire donne à la fois une seconde 2-approximation et, grâce à l’échange de VI.8, un noyau de taille $2k$.

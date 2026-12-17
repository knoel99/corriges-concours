# ENS MPI — Informatique fondamentale 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/e9ec4bed80d7c3aedc964ac2be85c83a045dd227#diff-7a91c557c8d9363c702c5e91222516a1d46583153e33eb98a35429a19a821a5a) |

## Présentation du sujet

Dans **Couverture minimale d’un graphe**, on cherche à choisir aussi peu de sommets que possible tout en touchant chaque arête. Une étoile illustre l’enjeu. Choisir son centre suffit, mais on peut aussi prendre toutes les feuilles sans qu’aucune devienne superflue. Comment garantir la qualité d’un choix local ?

L’épreuve commune à MP et MPI dure **quatre heures, sans calculatrice**. Les 37 questions sont repérées en continu et chaque solution porte aussi son numéro d’origine. On pose $n=|V(G)|$ et $m=|E(G)|$. On abrège l’arête $\{u,v\}$ en $uv$. Le nombre $\tau(G)$ est le plus petit cardinal d’un ensemble couvrant.

- **Partie I, Q1 à Q5.** Prouver des valeurs exactes en donnant des bornes dans les deux sens.
- **Partie II, Q6 à Q8.** Tirer parti de l’absence de cycle et compter le coût des parcours.
- **Partie III, Q9 à Q15.** Construire de mauvaises exécutions puis garantir un facteur d’approximation.
- **Partie IV, Q16 à Q21.** Remplacer l’énumération des choix par des branchements sur un budget décroissant.
- **Partie V, Q22 à Q27.** Réduire le graphe par des choix forcés et borner la taille restante.
- **Partie VI, Q28 à Q37.** Arrondir une solution fractionnaire puis prouver qu’on peut fixer certains choix sans perdre l’optimum.

**Gestion du temps.** On peut consacrer 50 minutes aux deux premières parties, 40 à la troisième, 45 à la quatrième, 30 à la cinquième et une heure à la dernière. Il reste un quart d’heure pour relire les preuves et les conditions d’arrêt. Les questions Q9, Q10, Q13 à Q15 et Q28 à Q31 permettent de reprendre le fil même si une construction précédente résiste. Les étapes les plus délicates sont le pire cas de Glouton, la récurrence de Q21 et la perturbation de Q34 à Q35.

## Partie I — Couverture, indépendance et couplage

**Rappel de cours.** Un indépendant est un ensemble de sommets deux à deux non adjacents. Un couplage est un ensemble d’arêtes deux à deux sans extrémité commune. On maximise leurs tailles respectives $\alpha(G)$ et $\mu(G)$, alors que l’on minimise la taille d’une couverture. Un exemple de couverture donne donc une borne supérieure sur $\tau(G)$.

### Q1

> [!INDICATION]
> Isoler le triangle. Combien de ses sommets peut-on laisser simultanément hors d’une couverture ?

> [!INDICATION]
> Pour le couplage, commencer par l’arête incidente au sommet de degré un.

#### Solution

**I.1.** Le dessin donne le triangle $bcd$ et l’arête $ab$.

- Deux sommets au moins sont nécessaires pour le triangle et $\{b,c\}$ couvre aussi $ab$. Ainsi **$\tau(G)=2$**.
- Un indépendant contient au plus un sommet du triangle, en plus de $a$. L’ensemble $\{a,c\}$ convient, donc **$\alpha(G)=2$**.
- Les arêtes $ab$ et $cd$ sont disjointes. Tout couplage utilise deux sommets par arête et il n’y a que quatre sommets. Ainsi **$\mu(G)=2$**.

Les trois témoins ne s’interprètent pas de la même manière. Pour la couverture et l’indépendant on compte des sommets. Pour le couplage les quatre sommets sont utilisés, mais on compte seulement les arêtes choisies.

### Q2

> [!INDICATION]
> Pour chaque famille, construire une couverture puis trouver une raison pour laquelle on ne peut pas faire mieux.

> [!INDICATION]
> Sur le chemin, repérer des arêtes disjointes. Sur le cycle, compter le nombre d’arêtes que peut rencontrer un sommet. Sur le biparti complet, raisonner sur les sommets oubliés.

#### Solution

**I.2.** Dans le **graphe complet**, deux sommets omis formeraient une arête non couverte. On peut en omettre un, y compris pour $n=1$.

$$\boxed{\tau(K_n)=n-1}$$

**Chemin.** Les $\lfloor n/2\rfloor$ arêtes de la forme $\{2i-1,2i\}$ sont disjointes et exigent chacune un sommet distinct. Les sommets de numéro pair rencontrent toutes les arêtes. Pour $n=1$, cette couverture est vide.

$$\boxed{\tau(P_n)=\lfloor n/2\rfloor}$$

**Cycle.** Pour $n\ge 3$, chacun des sommets choisis couvre au plus deux des $n$ arêtes. Les sommets pairs suffisent si $n$ est pair. Si $n$ est impair, on y ajoute le sommet $1$ pour couvrir l’arête de fermeture. Pour $n=2$, la simplicité du graphe fait que l’ajout de l’arête existante ne change pas $P_2$. Sur le domaine de définition du sujet, soit $n\ge 2$, on a donc

$$\boxed{\tau(C_n)=\lceil n/2\rceil}$$

**Graphe biparti complet.** Une classe entière suffit. Si aucune des deux classes n’est entièrement choisie, deux sommets omis, un dans chaque classe, forment une arête non couverte. D’où

$$\boxed{\tau(K_{a,b})=\min(a,b)}$$

Sur $P_5$, les sommets $2$ et $4$ suffisent. En fermant le chemin, l’arête entre $5$ et $1$ leur échappe. On pourrait chercher à déplacer ces deux choix, mais deux sommets ne peuvent toucher que quatre arêtes au plus. C’est ce qui rend indispensable le troisième choix dans $C_5$.

> [!PIEGE]
> Ne pas confondre la borne obtenue avec des arêtes disjointes et celle obtenue en comptant les incidences. Sur un cycle impair, la première seule laisse une unité d’incertitude.

### Q3

> [!INDICATION]
> Écrire la négation de « chaque arête touche $X$ » en ne parlant que des sommets du complément.

#### Solution

**I.3.** Soit $X\subseteq V(G)$. Une arête échappe à $X$ exactement quand ses deux extrémités appartiennent à $V(G)\setminus X$. Ainsi **$X$ couvre le graphe si et seulement si son complément est indépendant**. Le passage au complément échange les couvertures de taille $t$ et les indépendants de taille $n-t$. En minimisant $t$, on obtient

$$\boxed{\tau(G)=n-\alpha(G)}$$

On peut aussi suivre les deux inégalités. Le complément d’une couverture minimum a taille $n-\tau(G)$, donc ne dépasse pas $\alpha(G)$. Le complément d’un indépendant maximum donne en retour une couverture de taille $n-\alpha(G)$.

> [!METHODE]
> Conserver l’équivalence portant sur les ensembles. En Q13 il faudra reconnaître une couverture particulière, sans connaître sa taille optimale.

### Q4

> [!INDICATION]
> Pour chacune des arêtes du couplage, marquer une extrémité dans la couverture. Un même sommet pourrait-il être marqué deux fois ?

#### Solution

**I.4.** Soient $M$ un couplage et $X$ une couverture. À chaque arête de $M$, associons une de ses extrémités dans $X$. Cette application est injective car les arêtes de $M$ sont disjointes. En choisissant un couplage maximum et une couverture minimum, on trouve

$$\boxed{\tau(G)\ge\mu(G)}$$

L’inégalité peut être stricte. Sur le triangle, deux arêtes quelconques ont une extrémité commune. Le couplage maximum a taille un et la couverture minimum a taille deux.

> [!METHODE]
> Pour prouver qu’une couverture donnée est optimale, il suffit souvent d’exhiber un couplage de même taille. On n’a alors besoin d’aucun algorithme de couplage maximum.

### Q5

> [!INDICATION]
> Choisir une représentation qui permette de tester en temps constant si une extrémité est sélectionnée. Distinguer coût du test et nombre de candidats.

#### Solution

**I.5.** Énumérer les $2^n$ vecteurs binaires de longueur $n$. Pour chacun, examiner le triangle supérieur de la matrice d’adjacence. Pour chaque arête $uv$ ainsi lue, rejeter le vecteur si ses coordonnées en $u$ et en $v$ sont toutes deux nulles. Parmi les vecteurs acceptés, mémoriser celui de plus petit poids et **renvoyer l’ensemble des indices de ses bits à un**.

Chaque partie est examinée et le test accepte exactement les couvertures. Le calcul du poids, le passage au vecteur suivant et la copie éventuelle coûtent $O(n)$ par vecteur. Le test coûte $O(n^2)$, soit au total

$$\boxed{O(2^n n^2)}$$

Le poids d’un vecteur binaire est le nombre de ses bits à un. On peut initialiser la meilleure solution avec tous les sommets. Si le graphe n’a aucune arête, le vecteur nul sera accepté et remplacera cette première solution.

> [!PIEGE]
> La question demande un ensemble. Un compteur du meilleur poids ne permet pas à lui seul d’en retrouver les sommets.

## Partie II — Deux algorithmes pour les arbres

Deux propriétés des arbres seront utiles. Un arbre à $n$ sommets a $n-1$ arêtes, et la somme de ses degrés vaut donc $2(n-1)$. Par ailleurs, entre deux sommets d’un arbre, il existe un unique chemin. Après enracinement, les sous-arbres issus de deux enfants distincts ne communiquent que par leur parent.

**Rappel de cours.** Une forêt est une union disjointe d’arbres. Dans une composante ayant au moins une arête, une extrémité d’un plus long chemin a degré un. Un autre voisin permettrait de prolonger le chemin ou fermerait un cycle.

### Q6

> [!INDICATION]
> Partir d’une couverture minimum quelconque. Si elle fait le mauvais choix sur l’arête de la feuille, chercher un échange qui ne modifie pas sa taille.

#### Solution

**II.1.** Soit $X$ une couverture minimum. Si $u\in X$, alors $v$ ne peut appartenir à $X$. On pourrait en effet retirer la feuille sans découvrir son unique arête, ce qui contredirait la minimalité. Si $u\notin X$, il faut $v\in X$ pour couvrir $uv$. Remplaçons $v$ par $u$. Aucune autre arête n’était couverte par $v$ et le cardinal est conservé. **Il existe donc un optimum contenant $u$ et excluant $v$.**

Sur un arbre réduit à une arête, les deux singletons sont optimaux. Cet exemple précise la portée du résultat. On peut imposer le voisin de la feuille dans un optimum, mais d’autres optima peuvent contenir la feuille.

> [!METHODE]
> Un argument d’échange justifie une décision gloutonne dès qu’il permet de transformer un optimum quelconque en un optimum compatible avec cette décision.

### Q7

> [!INDICATION]
> Après avoir pris le voisin d’une feuille, quelles arêtes restent à couvrir ? La réponse peut comporter plusieurs composantes.

> [!INDICATION]
> Conserver les degrés courants et une file de feuilles possibles. Que devient une feuille en attente si son voisin a déjà été choisi ?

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

**Trace sur l’arbre du sujet.** Les feuilles de degré un sont initialement $2$, $4$ et $5$. Si $2$ sort la première, on choisit $1$. Le sommet $3$ a encore deux voisins. En traitant $4$, on choisit $3$ et le degré de $5$ tombe à zéro. L’entrée de $5$ est ignorée. La couverture renvoyée est $\{1,3\}$. Sur un arbre réduit à sa racine, la file est vide dès le départ et on renvoie l’ensemble vide.

L’énumération des voisins est la convention usuelle du tableau d’ensembles. Les seules opérations de cardinal, d’appartenance, d’ajout et de retrait ne donnent pas à elles seules un moyen de trouver le nom de l’unique voisin en temps constant. Le parcours des listes initiales évite d’exiger cette dernière opération.

> [!PIEGE]
> Une recherche de feuille parmi tous les sommets à chaque tour peut coûter un temps quadratique. La file permet de ne réexaminer un sommet qu’au moment utile.

### Q8

> [!INDICATION]
> Fixer la décision au sommet courant avant de combiner les sous-arbres. Dans quel cas l’arête vers un enfant est-elle déjà couverte ?

> [!INDICATION]
> Effectuer les additions au retour des appels récursifs. Les sommes vides permettent de traiter les feuilles sans branche spéciale.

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

**Exemple.** Enracinons en $1$ l’arbre de l’énoncé. Calculons de bas en haut le coût en prenant le sommet, le coût en l’excluant et le minimum.

- Pour chacun des sommets $2$, $4$ et $5$, on obtient $(1,0,0)$.
- Pour le sommet $3$, on obtient $(1,2,1)$.
- Pour le sommet $1$, on obtient $(2,2,2)$.

Les deux dernières valeurs conditionnelles de la racine coïncident. Prendre $1$ permet de choisir librement dans les sous-arbres de $2$ et de $3$. L’exclure oblige à choisir ces deux enfants. Les deux options ont ici le même coût. Les tableaux et la pile récursive occupent $O(n)$ cases, y compris lorsque l’arbre est un chemin.

> [!METHODE]
> Une valeur optimale seule peut perdre une information indispensable au parent. Conserver les coûts conditionnels revient à expliciter les deux contraintes que le parent peut imposer.

## Partie III — Heuristiques et approximation

**Rappel de cours.** Pour un problème de minimisation, une garantie de facteur $c$ signifie que le coût produit est au plus $c$ fois l’optimum. Cette formulation couvre aussi les graphes sans arête, pour lesquels l’optimum est nul. Le sujet retient la plus grande taille renvoyée quand il y a des choix possibles. Pour réfuter une garantie il suffit donc d’une mauvaise exécution. Pour la prouver il faut les contrôler toutes.

### Q9

> [!INDICATION]
> Décrire exactement les arêtes encore présentes après plusieurs suppressions et utiliser la condition de sortie.

#### Solution

**III.1.** Après chaque tour, le graphe courant est le graphe initial privé des sommets de $S$. En effet, chaque ajout à $S$ s’accompagne de la suppression du même sommet et de toutes ses arêtes. Comme on supprime un sommet par tour, la boucle termine. S’il restait une arête initiale sans extrémité dans $S$, elle serait encore présente à l’arrêt. **Heuristique renvoie une couverture.**

On peut aussi dater la disparition de chaque arête. Au premier tour où elle disparaît, le sommet choisi est l’une de ses extrémités et reste dans $S$ jusqu’au retour. La condition de degré positif garantit de plus qu’on fait disparaître au moins une arête à chaque tour.

### Q10

> [!INDICATION]
> Chercher un graphe où toutes les arêtes se couvrent par un même sommet, puis éviter ce sommet aussi longtemps que possible.

#### Solution

**III.2.** Pour $n\ge 2$, prenons l’étoile $K_{1,n-1}$. Le centre seul couvre le graphe et il existe une arête, donc l’optimum vaut $1$. On peut choisir une feuille après l’autre, car chacune reste de degré un tant que le centre est présent. Il y a alors $n-1$ choix, le maximum possible puisque le dernier sommet serait isolé. Ainsi

$$\boxed{\frac{\mathrm{Heuristique}(G)}{\mathrm{OPT}(G)}=n-1}$$

Pour $n=2$, on obtient une seule arête et un rapport un, comme demandé. Quand $n$ grandit, le rapport augmente sans qu’aucun sommet choisi ait été inutile au moment du choix.

> [!PIEGE]
> L’existence d’une exécution parfaite, celle qui commence par le centre, ne renseigne pas sur la pire exécution.

### Q11

> [!INDICATION]
> Pour chaque classe d’indice $k$, grouper les quatre sommets de $A_4$ en paquets disjoints de taille $k$, en laissant de côté le reste éventuel.

> [!INDICATION]
> Pour évaluer Glouton, surveiller les égalités de degrés entre les deux côtés après chaque suppression.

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

Le sommet $p$ relie $1$ à $2$. De même, $q$ relie $3$ à $4$. Le sommet $r$ est adjacent aux trois premiers numéros et $s$ aux quatre. Les quatre arêtes incidentes à $a,b,c,d$ forment un couplage, et $A_4$ couvre tout le graphe. Ces deux témoins déterminent l’optimum.

L’ordre $s,r,p,q,a,b,c,d$ est permis. Les degrés maximums successifs sont $4,3,2,2,1,1,1,1$. Pour vérifier qu’on ne peut faire pire, associons à chaque numéro sa feuille. Prendre le numéro isole sa feuille. Si Glouton prend la feuille d’abord, le degré maximum est alors un, donc son voisin devient isolé. Une seule sélection au plus est possible dans chacune des quatre paires, auxquelles s’ajoutent au plus les quatre sommets $p,q,r,s$.

> [!PIEGE]
> Le nombre de sommets de $G_4$ est douze. L’indice de $G_n$ indique la taille de la seule classe $A_n$.

### Q12

> [!INDICATION]
> Trouver d’abord une petite couverture évidente. Puis chercher à faire choisir à Glouton tous les sommets du côté opposé.

> [!INDICATION]
> Quelle borne sur le degré d’un sommet de $A_n$ donne la disjonction des voisinages à l’intérieur d’une même classe ?

> [!INDICATION]
> Pour estimer le nombre total de sommets choisis, minorer chaque partie entière en perdant au plus une unité.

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

**Pourquoi la minoration diverge-t-elle ?** Pour chaque entier $i$ positif, regroupons les termes dont les indices vont de $2^{i-1}+1$ à $2^i$. Il y a $2^{i-1}$ termes, chacun au moins égal à $2^{-i}$. Chaque groupe apporte donc au moins une demi-unité. En prenant assez de groupes, on dépasse n’importe quelle constante fixée.

Le raisonnement par paires de III.3 s’étend à tout $n$. Il interdit de sélectionner plus de $n$ sommets dans $A_n\cup B_n^1$. L’exécution construite atteint donc même le pire cas exact, bien qu’une minoration suffise ici.

> [!METHODE]
> Vérifier la légalité du choix en cours de classe. Un contrôle limité au premier sommet de chaque classe ne justifierait pas toute l’exécution.

### Q13

> [!INDICATION]
> Reprendre la preuve de I.3. Quel est, dans le graphe initial, le complément de l’ensemble renvoyé ?

#### Solution

**III.5.** Approx ajoute à $S$ les deux extrémités de chaque arête choisie et retire ces deux sommets du graphe. La boucle finit après au plus $\lfloor n/2\rfloor$ tours. Le graphe résiduel, induit par $V(G)\setminus S$, n’a alors aucune arête. Ce complément est indépendant. Par la caractérisation de I.3, **$S$ est une couverture**.

Le mot « induit » est important ici. Une arête dont les deux extrémités seraient restées n’aurait jamais été supprimée. L’indépendance vaut donc bien dans le graphe de départ.

### Q14

> [!INDICATION]
> Conserver à part les arêtes successivement choisies. Quelle propriété commune ont-elles et que dit I.4 de leur nombre ?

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

On peut lire la preuve tour par tour. Toute couverture optimale paie au moins un sommet sur l’arête choisie. Comme les arêtes sont disjointes, on ne lui facture jamais deux fois le même sommet. L’algorithme paie exactement deux sommets par tour.

> [!PIEGE]
> Le couplage construit est maximal pour l’inclusion. Il peut être plus petit qu’un couplage maximum. Sur le chemin à quatre sommets, choisir l’arête centrale donne immédiatement un exemple.

### Q15

> [!INDICATION]
> Chercher un graphe où prendre les deux extrémités d’une arête n’aide à couvrir aucune autre arête. Puis faire varier la taille du graphe.

#### Solution

**III.7.** Pour tout entier $t\ge 1$, soit $M_t$ la réunion disjointe de $t$ arêtes. Une extrémité par arête est nécessaire et suffisante pour une couverture minimum. Approx traite chacune des $t$ arêtes et prend les deux extrémités. Le rapport vaut donc

$$\boxed{\frac{\mathrm{Approx}(M_t)}{\mathrm{OPT}(M_t)}=2}$$

Cette famille infinie **exclut toute constante strictement inférieure à $2$**.

Ici, l’ordre des choix ne joue aucun rôle. Toutes les inégalités de III.6 deviennent des égalités. Une étoile ayant au moins une arête aurait aussi fourni un rapport deux, car le premier tour la prive de toutes ses arêtes.

## Partie IV — Décision et complexité paramétrée

On demande désormais une réponse OUI ou NON. Le budget $k$ indique combien de sommets on peut encore choisir. À tout moment un budget négatif impose NON, et un budget au moins égal au nombre de sommets permet de tout prendre.

**Définition de l’énoncé.** Un temps $O(f(k)n^c)$ est dit FPT si l’exposant $c$ est une constante indépendante de $k$. L’enjeu est de placer la dépendance la plus coûteuse en $k$ dans le nombre des appels, tout en gardant un traitement polynomial de degré fixe à chaque appel.

### Q16

> [!INDICATION]
> Que devient une couverture quand on lui ajoute un sommet ? En déduire quelles tailles il suffit de tester.

#### Solution

**IV.1.** Répondre NON si $k<0$ et OUI si $k\ge n$. Dans les autres cas, énumérer les parties de taille exactement $k$ et répondre OUI dès que l’une couvre toutes les arêtes. Répondre NON si aucune ne convient. Une couverture de taille inférieure peut toujours être complétée à taille $k$ en ajoutant des sommets.

Il y a au plus $n^k$ candidats. Chacun se génère en $O(n)$ par passage à la combinaison suivante et se vérifie en $O(n^2)$ par I.5. Le cas $k=0$ teste la partie vide. **Le coût est $O(n^{k+2})$ pour un budget naturel.**

Par exemple, pour passer à la combinaison suivante, on garde les indices choisis dans l’ordre strictement croissant. On incrémente le dernier indice qui peut encore augmenter en laissant assez de place à sa droite, puis on complète par les entiers consécutifs. On ne parcourt donc pas les $2^n$ parties avant d’écarter celles de mauvaise taille.

> [!PIEGE]
> Pour toute valeur fixée de $k$, la borne obtenue est polynomiale en $n$. L’exposant dépend encore de $k$, donc cette analyse ne fournit pas de borne FPT.

### Q17

> [!INDICATION]
> Partir d’une arête précise et considérer ce que la couverture doit nécessairement faire à l’une de ses extrémités. Pour le retour, réinsérer un sommet.

#### Solution

**IV.2.** Une couverture de taille au plus $k$ rencontre l’arête $uv$. Si elle contient $u$, le retirer laisse une couverture de $G-\{u\}$ de taille au plus $k-1$. Le même argument vaut si elle contient $v$.

Réciproquement, toute couverture de l’un des deux graphes réduits de taille au plus $k-1$ se prolonge en ajoutant le sommet retiré, qui couvre toutes les arêtes disparues. **Les deux sous-problèmes sont donc reliés par un « ou » inclusif.**

On peut exprimer le même raisonnement directement sur les optima. Avec $G_u=G-\{u\}$ et $G_v=G-\{v\}$, il donne

$$\tau(G)=1+\min\bigl(\tau(G_u),\tau(G_v)\bigr)$$

Si un optimum contient les deux extrémités, les deux branches peuvent réussir. Dans une branche, l’autre extrémité reste disponible pour les arêtes restantes.

### Q18

> [!INDICATION]
> Utiliser l’arête de IV.2 comme point de branchement. Prévoir une réponse quand il n’y a plus d’arête ou plus de budget.

> [!INDICATION]
> Compter les nœuds par profondeur, puis borner le coût local d’un nœud par rapport à la taille initiale.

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

Sur une arête isolée avec un budget d’un sommet, le premier choix laisse un graphe sans arête avec un budget nul. C’est une instance positive. Tester $k=0$ en refusant immédiatement aurait donné une réponse fausse.

> [!PIEGE]
> Si on modifie la matrice sur place, restaurer les arêtes du premier sommet avant de lancer la seconde branche. Sinon cette branche profite d’une suppression qu’elle n’a pas payée.

### Q19

> [!INDICATION]
> Étudier séparément les composantes contenant un cycle et celles sans cycle. Les arêtes peuvent-elles relier deux composantes différentes ?

> [!INDICATION]
> Distinguer le nombre d’arêtes présentes et le nombre de cases qu’il faut inspecter pour les découvrir. Tester une entrée avec beaucoup de sommets isolés.

#### Solution

**IV.4.** Si tous les degrés sont au plus deux, chaque composante est **un sommet isolé, un chemin ou un cycle de longueur au moins trois**. En effet, si elle contient un cycle, les sommets du cycle ont déjà leurs deux voisins et la connexité interdit tout autre sommet. Sinon c’est un arbre. Si un plus long chemin ne contenait pas toute la composante, une arête le relierait à un sommet extérieur. Elle prolongerait le chemin à une extrémité ou donnerait un troisième voisin à un sommet intérieur.

**Avec des listes de voisins**, parcourir chaque composante une fois. Pour une composante de taille $t$, compter $\lceil t/2\rceil$ si tous les degrés valent deux, et $\lfloor t/2\rfloor$ sinon, isolés compris. D’après I.2, la somme de ces coûts, que l’on compare à $k$, est l’optimum. En effet, toute couverture se restreint à chaque composante et on peut réunir leurs optima. Le parcours est en $O(n)$ car la somme des degrés est au plus $2n$.

**Avec la seule matrice imposée, le temps linéaire demandé est impossible.** Considérons un chemin à trois sommets et $n-3$ isolés, avec $k=1$. La réponse est OUI. Ajouter une arête entre deux isolés la change en NON et laisse le degré maximum égal à deux. Si aucune des deux cases symétriques de cette paire n’a été lue, les deux entrées sont indiscernables. Un algorithme exact doit donc lire au moins $\binom{n-3}{2}$ cases dans le pire cas. Un balayage de la matrice fournit les listes, d’où un coût optimal **$\Theta(n^2)$** sur cette représentation.

**Exemple de calcul.** Une union disjointe d’un chemin à cinq sommets, d’un triangle et de deux isolés demande deux choix sur le chemin, deux sur le triangle et aucun ailleurs. Un budget de trois échoue. Calculer une seule moitié arrondie sur l’ensemble des dix sommets aurait donné une valeur différente.

> [!METHODE]
> Un parcours de graphe coûte $O(n+m)$ si l’on sait énumérer les voisins directement. La promesse « très peu de voisins » ne dit pas à quelles colonnes de la matrice ils se trouvent.

### Q20

> [!INDICATION]
> Séparer les couvertures selon la présence de $v$. Si on l’exclut, examiner chacune de ses arêtes incidentes.

> [!INDICATION]
> Dans la seconde branche, distinguer les sommets retirés du graphe et les sommets ajoutés à la couverture.

#### Solution

**IV.5.** Soit $X$ une couverture de taille au plus $k$.

- Si $v\in X$, son retrait laisse une couverture de $G-\{v\}$ de taille au plus $k-1$.
- Si $v$ est absent de $X$, chaque arête incidente impose son autre extrémité. Ainsi $N(v)\subseteq X$. En retirant ces voisins de $X$, on couvre encore $G-N[v]$ avec au plus $k-d(v)$ sommets.

Réciproquement, on complète la première solution par $v$ et la seconde par $N(v)$. Dans le second cas, même les arêtes incidentes à $v$ sont couvertes par ses voisins. **L’existence d’une des deux solutions réduites avec son budget équivaut à celle d’une couverture de taille au plus $k$.**

La distinction entre voisinage ouvert et voisinage fermé explique le budget de la seconde branche. On retire du graphe $d(v)+1$ sommets, car $v$ ne joue plus aucun rôle après la prise des voisins. On ne paie que les $d(v)$ voisins. La condition sur le degré va servir à estimer la rapidité de cette diminution.

### Q21

> [!INDICATION]
> Combiner le cas de degré borné avec le branchement de IV.5. Pour les trois premières valeurs du budget, chercher un appel dont le coût reste quadratique en $n$.

> [!INDICATION]
> La fonction donnée par l’énoncé peut compter les feuilles de l’arbre des appels. Comment passer ensuite au nombre total de nœuds ?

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

**Rappel de cours.** Dans un arbre où tout nœud interne a deux enfants, notons $I$ le nombre de nœuds internes et $L$ le nombre de feuilles. On compte les arêtes une fois par enfant et une fois par parent, d’où

$$2I=I+L-1$$

Le nombre total de nœuds vaut donc $2L-1$. Pour un degré quatre et un budget trois, la seconde possibilité est éliminée. La compter tout de même comme une feuille ne peut qu’augmenter le coût estimé, et ce compte tient bien dans $f(0)$.

On a remplacé les deux pertes de budget unitaires de IV.3 par une perte d’une unité et une perte d’au moins trois. C’est cette dissymétrie qui améliore la base de l’exponentielle.

> [!PIEGE]
> Un balayage quadratique aux feuilles est compatible avec la borne globale demandée. Il n’est donc pas nécessaire de supposer en IV.6 que les listes de voisins sont fournies en entrée.

## Partie V — Réduction à un noyau de taille quadratique

**Définition de l’énoncé.** Un noyau est ici une instance équivalente obtenue en temps polynomial, dont le budget ne croît pas. La définition du sujet ne borne le nombre de sommets de sortie en fonction de $k$ que pour les instances positives. Cette nuance permet d’utiliser une borne dépassée comme test de rejet.

On note $(G',k')$ la sortie et $n'$ son nombre de sommets. Le budget courant change pendant les suppressions. La lettre $k$ désignera le budget initial lorsqu’on compare l’entrée à la sortie.

### Q22

> [!INDICATION]
> Relire la condition (ii) du noyau dans le sens de sa contraposée. À quel moment peut-on arrêter le calcul avant toute recherche exhaustive ?

> [!INDICATION]
> Appliquer IV.1 au graphe réduit. Comparer séparément le nombre de sommets et le budget aux bornes données par la définition.

#### Solution

**V.1.** Calculons le noyau $(G',k')$ en temps polynomial en $n$ et posons $n'=|V(G')|$. Si $n'>f(k)$, la condition (ii) du sujet impose NON. Un budget négatif impose aussi NON et un budget au moins égal à $n'$ donne OUI. Sinon, IV.1 appliquée au noyau suffit par équivalence. Lorsque la comparaison à $f(k)$ est possible en temps polynomial en $n$, le coût de cette dernière étape est en $O((n')^{k'+2})$. Comme $n'\le f(k)$ et $k'\le k$, le temps total est, pour un polynôme $P$,

$$\boxed{O\bigl(P(n)+f(k)^{k+2}\bigr)}$$

Même sans hypothèse de calcul rapide de $f$, l’existence annoncée se justifie. Si $f$ est bornée, il suffit d’utiliser un majorant entier constant à la place de $f(k)$ pour le rejet, puis de résoudre le noyau de taille bornée par I.5. Si $f$ est croissante et non bornée, elle vaut au moins $8$ à partir d’un rang fixe. Utilisons alors IV.3 sur le graphe initial. Lorsque $2^k\le n$, son coût est en $O(n^3)$. Dans le cas contraire, $2^k n^2$ est inférieur à $8^k$, absorbé par $f(k)^{k+2}$ à partir de ce rang. Pour les valeurs de $k$ inférieures à ce rang fixe, le coût reste en $O(n^2)$.

**Lecture de la borne.** Si un noyau de taille $2k$ produit 17 sommets pour un budget initial de 8, la réponse est déjà NON. S’il en produit 16, on peut lancer la recherche sur ces 16 sommets, même si le graphe initial en comptait plusieurs milliers. Le temps de réduction s’ajoute au coût de cette recherche, car on ne réduit le graphe qu’une fois.

La première preuve est celle qui sert pour les deux fonctions explicites du sujet. La seconde traite la formulation générale, qui n’indique aucun coût pour évaluer une fonction de taille arbitraire.

> [!PIEGE]
> La garantie de taille porte sur $f(k)$, avec le budget d’entrée. Rejeter dès que le nombre de sommets dépasse $f(k')$ demanderait une propriété supplémentaire.

### Q23

> [!INDICATION]
> Comparer les ensembles d’arêtes avant et après suppression d’un isolé. Faut-il lui réserver une unité de budget ?

#### Solution

**V.2.** Si $v$ est isolé, le retirer d’une couverture éventuelle ne découvre aucune arête. Inversement, une couverture de $G-\{v\}$ rencontre déjà toutes les arêtes de $G$. On a même

$$\boxed{\tau(G)=\tau(G-\{v\})}$$

**La décision est inchangée à budget constant.**

Le cas d’un graphe constitué d’un seul sommet illustre la règle. Il disparaît entièrement et l’ensemble vide convient encore pour le budget zéro.

### Q24

> [!INDICATION]
> Reprendre la branche de IV.5 qui exclut le sommet. Peut-elle respecter le budget courant ?

#### Solution

**V.3.** Si $d(v)\ge k+1$, omettre $v$ exige de prendre ses voisins distincts, donc plus de $k$ sommets. Toute couverture de taille au plus $k$ contient alors $v$. Le retirer laisse une couverture de $G-\{v\}$ de taille au plus $k-1$. Inversement, ajouter $v$ à une telle couverture suffit à retrouver une solution pour $G$. **Supprimer $v$ et diminuer le budget d’une unité préserve la réponse.**

Le raisonnement s’applique aussi aux petits degrés quand le budget est faible. À budget zéro, le moindre sommet incident à une arête entraîne ainsi un budget négatif après réduction.

> [!PIEGE]
> Le seuil est strict. Sur $P_5$ avec un budget de deux, les sommets $2$ et $4$ suffisent. Si l’on impose le sommet $3$ de degré deux, il faut encore couvrir les deux arêtes disjointes aux extrémités du chemin. Une seule unité de budget n’y suffit pas.

### Q25

> [!INDICATION]
> Il est inutile de recalculer tous les degrés après chaque suppression. Identifier les seules entrées dont le degré a pu changer.

> [!INDICATION]
> Le seuil, lui, a pu changer pour tous les sommets. Combien coûte une recherche complète dans un tableau de degrés ?

#### Solution

**V.4.** Initialiser les degrés en sommant les lignes de la matrice et marquer tous les sommets actifs. À chaque étape, parcourir le tableau des degrés pour trouver un sommet actif de degré nul ou strictement supérieur au budget courant. Si aucun ne convient, arrêter. Sinon désactiver le sommet, décrémenter les degrés de ses voisins actifs en lisant sa ligne et actualiser le budget selon la règle choisie.

L’initialisation coûte $O(n^2)$. Il y a au plus $n$ suppressions, chacune en $O(n)$, puis une dernière recherche et, au besoin, une extraction de la matrice des sommets actifs en $O(n^2)$. **Cette implantation prend un temps $\Theta(n^2)$** puisque l’initialisation lit la matrice entière.

Un sommet qui n’est pas voisin du sommet supprimé conserve son degré. Il peut néanmoins devenir obligatoire si le budget baisse. Le parcours du tableau des degrés détecte aussi ce cas. Une nouvelle lecture complète de la matrice à chaque tour donnerait seulement une borne cubique.

> [!METHODE]
> Pour estimer un algorithme de suppressions, séparer l’initialisation du coût d’une mise à jour et majorer le nombre de suppressions par le nombre d’objets initiaux.

### Q26

> [!INDICATION]
> Traduire l’impossibilité d’appliquer chaque règle. Puis supposer donnée une petite couverture et compter les arêtes qu’elle peut toucher.

> [!INDICATION]
> Pour les sommets hors de la couverture, choisir une arête incidente à chacun. Deux sommets peuvent-ils en choisir une même ?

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

Le passage par le complément de $X$ évite de perdre un facteur deux. La seule absence d’isolés aurait donné $|V(G')|\le 2|E(G')|$. Ici chaque arête a au plus une extrémité hors de $X$, d’où le comptage plus précis de ces seuls sommets.

> [!PIEGE]
> La borne supérieure sur les degrés est vraie dès l’arrêt. Les deux bornes de taille utilisent en plus l’existence d’une couverture conforme au budget.

### Q27

> [!INDICATION]
> Vérifier dans l’ordre les trois conditions de la définition. Pour laquelle a-t-on besoin de supposer la réponse positive ?

#### Solution

**V.6.** Chaque suppression préserve la réponse par V.2 et V.3. Le calcul est polynomial par V.4 et le budget n’augmente jamais. Si l’entrée est positive, la sortie l’est aussi, de sorte que $k'$ est non négatif. Comme $k'\le k$, V.5 donne

$$|V(G')|\le k^2+k$$

**Le couple $(G',k')$ est un noyau de taille $k^2+k$.**

Si le budget devient négatif, on sait que la réponse est NON. Avec la convention du sujet sur les budgets entiers, on peut alors renvoyer le graphe vide muni du budget $-1$ pour une entrée de budget naturel. Plus généralement, une fois la borne prouvée, une sortie qui la dépasse certifie immédiatement une réponse négative.

Pour voir l’intérêt du terme quadratique, prenons $k$ étoiles disjointes à $k$ feuilles chacune, avec $k$ positif. Aucun degré ne dépasse le budget, il n’y a pas d’isolé et les $k$ centres couvrent le graphe. On a bien $k^2+k$ sommets. Les deux règles seules peuvent donc laisser autant de sommets sur une instance positive.

## Partie VI — Optimisation linéaire et noyau de taille linéaire

**Modèle de l’énoncé.** Le vecteur indicateur d’un ensemble a pour coordonnée un sur cet ensemble et zéro ailleurs. La relaxation autorise des coordonnées réelles dans $[0,1]$. Elle agrandit l’ensemble admissible tout en conservant l’objectif à minimiser. L’optimum fractionnaire $\tau_f(G)$ est donc un minorant de $\tau(G)$.

La partie exploite deux propriétés différentes du seuil $1/2$. D’abord on arrondit pour produire rapidement une couverture. Puis on cherche quels sommets peuvent être fixés dans une solution entière optimale. Pour cette seconde étape, il faudra distinguer les coordonnées exactement au seuil.

### Q28

> [!INDICATION]
> Faire le tour extérieur de la figure, puis chercher l’arête intérieure. Écrire la condition qui interdit que les deux extrémités d’une arête soient simultanément absentes.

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

Une contrainte d’arête ne fixe pas laquelle de ses deux extrémités sera retenue. Les possibilités $(1,0)$, $(0,1)$ et $(1,1)$ satisfont toutes la contrainte. On ne doit donc pas exiger une somme exactement égale à un.

> [!METHODE]
> Pour vérifier la transcription du dessin, compter les degrés. Deux sommets ont degré trois et trois sommets ont degré deux. La somme douze correspond bien à six contraintes d’arête.

### Q29

> [!INDICATION]
> Fixer l’ordre des coordonnées avant de calculer. Pour un vecteur binaire, il suffit d’inspecter les arêtes éventuelles entre sommets de coordonnée nulle.

#### Solution

**VI.2.** Toutes les coordonnées proposées sont dans $[0,1]$. Il reste à vérifier les six contraintes d’arête.

- $(1/2,1/2,1/2,1/2,1/2)$ est **admissible, de taille $5/2$**. Chaque somme d’arête vaut un.
- $(1/3,1/3,2/3,2/3,1/3)$ est **non admissible**. Les sommes sur $ab$ et $ae$ ne valent que $2/3$.
- $(1,1,0,1,0)$ est **non admissible**. La somme sur $ce$ est nulle.
- $(1,0,1,1,0)$ est **admissible, de taille $3$**. Les deux seuls zéros sont en $b$ et $e$, non adjacents.

On peut vérifier les deux dernières lignes en comparant les zéros. Dans le troisième vecteur, ils occupent les deux extrémités du segment qui sépare le carré du triangle. Dans le quatrième, l’un des zéros est passé de $c$ à $b$. Aucune arête ne joint alors les deux positions nulles.

> [!PIEGE]
> Un total élevé ne garantit pas l’admissibilité. Les deux derniers vecteurs ont la même somme, mais seul l’un des deux couvre toutes les arêtes.

### Q30

> [!INDICATION]
> Commencer par attribuer la même valeur à tous les sommets. Chercher ensuite dans I.2 une famille dont la couverture entière est proche du nombre de sommets.

#### Solution

**VI.3.** Le vecteur constant de valeur $1/2$ est admissible, puisque la somme vaut un sur chaque arête. Son coût donne

$$\boxed{\tau_f(G)\le n/2}$$

D’après I.2, le graphe complet a pour couverture minimale $n-1$. Par conséquent,

$$\tau(K_n)-\tau_f(K_n)\ge n/2-1$$

Ce minorant tend vers l’infini. **Il n’existe aucune constante additive $A$ convenant à tous les graphes.**

Pour une constante proposée $A$, il suffit de prendre un entier $n$ strictement plus grand que $2(A+1)$. La minoration précédente contredit alors l’inégalité demandée, sans qu’il soit nécessaire de connaître la valeur exacte de l’optimum fractionnaire.

> [!METHODE]
> Un écart additif non borné reste compatible avec un rapport borné. Une différence qui croît avec la taille du graphe ne suffit donc pas à exclure une approximation de facteur constant.

### Q31

> [!INDICATION]
> Fixer une extrémité d’une arête dont la coordonnée est strictement inférieure au seuil. Isoler la coordonnée de l’autre extrémité dans la contrainte.

#### Solution

**VI.4.** Fixons un optimum fractionnaire $x$ et répartissons les sommets selon la position de leur poids par rapport à $1/2$. Les classes $V_0$, $V_{1/2}$ et $V_1$ correspondent respectivement aux poids strictement inférieurs, égaux et strictement supérieurs au seuil. Soit $uv$ une arête avec $u\in V_0$. La contrainte impose

$$
\begin{aligned}
x_v&\ge 1-x_u\\
&>1/2
\end{aligned}
$$

Donc **tout voisin d’un sommet de $V_0$ appartient à $V_1$**. Cela prouve à la fois l’indépendance de $V_0$ et l’absence d’arête entre $V_0$ et $V_{1/2}$.

Seule l’admissibilité de $x$ intervient ici. L’optimalité sera nécessaire en VI.5 pour la garantie de taille et en VI.8 pour justifier un échange.

> [!PIEGE]
> Les indices $0$ et $1$ désignent des classes. Une coordonnée valant $1/3$ appartient à la première et une coordonnée valant $2/3$ appartient à la seconde.

### Q32

> [!INDICATION]
> Reprendre le critère par complément de I.3. Pour estimer la taille de l’ensemble obtenu, minorer la contribution de chaque sommet retenu à la somme des coordonnées.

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

L’arrondi est effectué séparément sur chaque coordonnée. Si une coordonnée est arrondie à un, son nouveau coût est au plus le double de son ancien coût. Si elle est arrondie à zéro, son coût ne peut qu’avoir diminué. On peut donc additionner ces inégalités sans connaître la structure du graphe.

> [!PIEGE]
> L’égalité au seuil doit être incluse. Si les deux poids d’une arête valent un demi, l’arrondi avec un seuil strict rejetterait simultanément les deux extrémités.

### Q33

> [!INDICATION]
> Classer les arêtes selon qu’elles touchent ou non $V_1$. Dans le second cas, utiliser l’interdiction établie en VI.4 avant de faire intervenir $S^\ast$.

#### Solution

**VI.6.** Soit $S^\ast$ une couverture entière minimum. On pose, comme dans le sujet,

$$S=(V_{1/2}\cap S^\ast)\cup V_1$$

Toute arête qui touche $V_1$ est couverte par $S$. D’après VI.4, une arête qui évite $V_1$ a ses deux extrémités dans $V_{1/2}$. Au moins une appartient à $S^\ast$, donc à $S$. **Ainsi $S$ couvre $G$.**

Par rapport à $S^\ast$, on ajoute tous les sommets de $V_1$ qui manquaient et on enlève ceux de $V_0$ qui étaient présents. On ne change rien dans $V_{1/2}$. Il reste à comparer le nombre d’ajouts et le nombre de retraits. Cette comparaison ne découle pas de la seule admissibilité de $S$.

### Q34

> [!INDICATION]
> Repérer les seules coordonnées qui diminuent. Contrôler d’abord leurs valeurs individuelles grâce à la distance au seuil.

> [!INDICATION]
> Sur une arête incidente à une coordonnée diminuée, que garantit la couverture $S^\ast$ à l’autre extrémité ? Distinguer alors les voisins en dessous du seuil et les autres.

#### Solution

**VI.7.** Écrivons $A=V_1\setminus S^\ast$ et $B=V_0\cap S^\ast$. Si $V_0\cup V_1$ est vide, le pas vaut zéro et $y=x$. Sinon, posons $U=V_0\cup V_1$. Le pas du sujet est la plus petite distance au seuil lorsque $v$ parcourt $U$.

$$\varepsilon=\min_{v\in U}\left|x_v-\tfrac12\right|$$

Dans ce cas, le pas est strictement positif puisque les distances sont toutes non nulles et en nombre fini. En retranchant $\varepsilon$ sur $A$, on reste au moins à $1/2$. En l’ajoutant sur $B$, on reste au plus à $1/2$. Les autres coordonnées ne changent pas. Toutes restent ainsi dans $[0,1]$.

Une arête qui ne touche pas $A$ ne subit aucune baisse. Considérons une arête $uv$ avec $u\in A$. Puisque $u$ est absent de la couverture $S^\ast$, on a $v\in S^\ast$. Deux cas suffisent.

- Si $v\in V_0$, alors $v\in B$. Son augmentation compense exactement la baisse en $u$, donc $y_u+y_v=x_u+x_v$.
- Sinon, $v$ reste au moins au seuil, tout comme $u$. La somme est donc au moins un.

**Le vecteur $y$ est une couverture fractionnaire admissible.**

L’hypothèse que $S^\ast$ couvre le graphe écarte en particulier une arête joignant deux sommets de $A$. Elle empêche aussi qu’une petite coordonnée voisine d’un sommet de $A$ reste inchangée. Sans cette seconde propriété, une arête initialement à somme un risquerait de passer en dessous de un.

> [!METHODE]
> Pour valider une perturbation, vérifier les bornes des variables puis les contraintes qui pourraient se dégrader. On ne compare les objectifs qu’une fois tous ces contrôles faits.

### Q35

> [!INDICATION]
> Calculer la variation de l’objectif fractionnaire en regroupant les coordonnées par signe de leur variation. Quel signe l’optimalité de $x$ impose-t-elle au total ?

> [!INDICATION]
> Écrire ensuite la variation du cardinal entier à l’aide des mêmes ensembles. Avant de diviser par le pas, traiter le cas où il est nul.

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

Le signe s’explique par le choix des deux modifications. Un sommet que l’on ajoute à la solution entière subit une baisse de poids fractionnaire. Un sommet que l’on retire subit une hausse. Si les ajouts étaient les plus nombreux, la solution fractionnaire serait donc améliorée strictement, ce qui est impossible.

> [!PIEGE]
> La conclusion assure l’existence d’un optimum avec ces choix. Elle n’affirme pas que toute couverture minimum contient $V_1$. Sur une unique arête avec les poids $(1,0)$, on peut aussi choisir la seconde extrémité.

### Q36

> [!INDICATION]
> Trouver un minorant de l’optimum entier. Pour la ligne 4, n’en conserver que la contribution des coordonnées égales au seuil.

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

Si le poids total vaut exactement $k$, la ligne 3 laisse continuer le calcul. C’est nécessaire, car une solution entière de taille $k$ est permise. De même, une classe de taille exactement $2k$ peut subsister. Un ensemble de $k$ arêtes disjointes portant chacune deux demi-poids réalise les deux égalités.

> [!METHODE]
> Un test redondant peut faire apparaître une information utile. Ici, la ligne 4 indique directement la taille maximale du graphe sur lequel portera la recherche exhaustive.

### Q37

> [!INDICATION]
> Identifier exactement les sommets du graphe résiduel. Pour passer du graphe initial au résidu, choisir avec soin la couverture minimum à restreindre.

> [!INDICATION]
> Dans le sens inverse, prolonger une couverture du résidu en contrôlant toutes les arêtes qui ont disparu. À quelle étape l’algorithme a-t-il déjà construit une instance équivalente ?

#### Solution

**VI.10.** Posons $H=G-V_0-V_1$. C’est le graphe induit par $V_{1/2}$. Par VI.8, il existe une couverture minimum $S$ du graphe initial contenant tout $V_1$ et évitant $V_0$. En lui retirant $V_1$, on couvre $H$. Ainsi

$$\tau(H)\le \tau(G)-|V_1|$$

Réciproquement, ajoutons $V_1$ à une couverture minimum de $H$. Toute arête hors de $H$ touche $V_1$ par VI.4. Aucun sommet ajouté n’appartient à $H$, d’où

$$\tau(G)\le |V_1|+\tau(H)$$

On a donc **$\tau(G)=|V_1|+\tau(H)$**. En comparant à $k$, on obtient l’équivalence demandée entre $\tau(G)\le k$ et $\tau(H)\le k-|V_1|$.

Le calcul de l’optimum fractionnaire est polynomial par hypothèse. Le classement des sommets et l’extraction de la sous-matrice le sont aussi. **Le noyau est le couple $(H,k-|V_1|)$**, dont le budget ne dépasse pas $k$. Sur toute entrée positive, VI.9 garantit

$$\boxed{|V(H)|\le 2k}$$

On peut donc renvoyer ce couple avant toute recherche exhaustive. En cas de rejet anticipé, on peut aussi renvoyer le graphe vide avec budget $-1$ pour un budget initial naturel. **Le noyau est de taille $2k$.**

**Lien avec la décision.** Pour résoudre l’instance après réduction, on peut appliquer I.5 sur au plus $2k$ sommets. Cela demande au plus $2^{2k}$ essais, avec un test quadratique en la taille du résidu. Cette étape peut coûter un temps exponentiel en $k$. Elle ne fait pas partie de la construction polynomiale du noyau.

Si toutes les coordonnées de l’optimum fractionnaire sont binaires, $H$ est vide et l’identité prouvée donne immédiatement la taille de l’optimum entier. À l’autre extrême, si toutes valent un demi, le graphe est conservé intégralement. Le test sur le poids assure alors qu’il a déjà la taille voulue ou que la réponse est NON.

> [!PIEGE]
> Déduire le budget résiduel du nombre de sommets entiers fixés. Soustraire la somme de leurs poids fractionnaires ne compterait pas le coût de leur sélection effective.

## Bilan

**Trois preuves à savoir refaire.**

- Pour établir un optimum, proposer une solution puis une borne qui la rejoint. Sur $G_n$, la couverture par $A_n$ et les arêtes incidentes aux feuilles jouent ces deux rôles. Sur un cycle impair, le comptage des incidences donne la borne qui manque au couplage.
- Pour justifier une réduction, écrire les deux transformations de solutions. La feuille de II.1 autorise un choix dans au moins un optimum. Le grand degré de V.3 impose un choix dans toute solution respectant le budget. La perturbation de VI.7 permet à nouveau de fixer des choix dans au moins un optimum.
- Pour borner un temps récursif, séparer le nombre de nœuds du travail local et identifier le paramètre qui décroît. En IV.6, le budget contrôle les branches et la matrice détermine le coût par nœud.

**À revoir après l’épreuve.** Refaire le parcours en profondeur avec calcul au retour, la somme des degrés, la divergence de la série harmonique et les preuves par échange. Pour tester la partie VI, reprendre le graphe de VI.1. Les cinq arêtes du contour, sommées dans la relaxation, donnent deux fois le poids total, donc un poids au moins égal à $5/2$. Le vecteur uniforme atteint cette borne. Une couverture entière a ainsi au moins trois sommets, et le dernier vecteur de VI.2 en fournit trois. Sur cet exemple, le même raisonnement vérifie l’optimum fractionnaire et l’optimum entier.

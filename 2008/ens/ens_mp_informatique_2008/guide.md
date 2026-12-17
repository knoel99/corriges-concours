# ENS MP — Informatique 2008 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

Dans un réseau de routes, on sait facilement créer un circuit en ajoutant une liaison à un arbre couvrant. Si les routes ont un coût, ces circuits forment-ils la famille la moins chère permettant de reconstituer tous les autres par différence symétrique ? Cette épreuve de quatre heures construit une méthode pour résoudre ce problème de minimisation.

- **Partie 1, Q1.1 à Q1.3.** On travaille sur un graphe simple, non orienté et connexe. Les listes d’adjacence permettent de construire un arbre puis d’énumérer les cycles fondamentaux. Une difficulté est de mesurer le temps passé à écrire le résultat.
- **Partie 2, Q2.1 à Q2.5.** On traduit les ensembles d’arêtes en vecteurs binaires. Une preuve d’échange justifie le choix successif des cycles. On réalise ensuite ce choix par des recherches de plus courtes chaînes et on accélère les calculs d’algèbre linéaire par blocs.

**Organisation possible des quatre heures.** Consacrer une heure à la première partie, puis une heure à Q2.1–Q2.3. Réserver environ 45 minutes au graphe signé, une heure à Q2.5 et le dernier quart d’heure à la vérification des coûts et des indices. Q1.1, Q1.2, Q2.1.1 et le dessin de Q2.4.1 sont accessibles séparément. On peut aborder toute la seconde partie en admettant la construction d’un arbre couvrant.

Les pseudo-programmes utilisent des tableaux indexés à partir de 1. Une insertion en tête de liste, une opération dans le corps à deux éléments et un accès à une case ont un coût constant. Les coûts annoncés sont ceux du pire cas.

## Partie 1. Arbres couvrants et cycles fondamentaux

**Rappel de cours.** Une chaîne élémentaire ne répète aucun sommet. Dans un cycle élémentaire, seul le sommet de départ est répété, pour fermer la chaîne, et la longueur est au moins trois. Un arbre est un graphe connexe sans cycle élémentaire. Il est couvrant lorsqu’il utilise tous les sommets de $G$ et seulement des arêtes de $G$.

### Q1.1

> [!INDICATION]
> Pour compter les cycles, enlever la dernière occurrence du sommet de départ. Quelle contrainte reste-t-il sur la liste des sommets ?

> [!INDICATION]
> Construire un sous-graphe connexe en rattachant à chaque étape un seul nouveau sommet. Appliquer ensuite la même construction au cas où le graphe de départ est déjà un arbre.

> [!INDICATION]
> Pour le test algorithmique, chercher une caractérisation numérique qui utilise l’hypothèse de connexité. Combien de fois une arête se lit-elle dans les listes ?

#### Solution

**1. (a) Finitude.** Un cycle élémentaire de longueur $\lambda$ se code par les $\lambda$ premiers sommets parcourus. Le sommet suivant est imposé. Les sommets du code sont deux à deux distincts, donc $\lambda\leq n$. Pour une longueur donnée, on a au plus $n$ choix pour le premier, puis $n-1$ pour le second, et ainsi de suite. Le nombre total de codes est majoré par

$$\sum_{\lambda=3}^{n}\frac{n!}{(n-\lambda)!}.$$

Certaines suites peuvent manquer d’une arête pour former un cycle et plusieurs codes peuvent décrire le même cycle par décalage de l’origine. On a donc bien **un nombre fini de cycles élémentaires**. La somme vide couvre les graphes à un ou deux sommets.

**1. (b) Existence.** Retenons le sommet 1 seul. Si un sommet reste à l’extérieur, une chaîne le relie au sommet 1 par connexité. La première arête de cette chaîne qui sort de l’ensemble déjà retenu permet de rattacher un nouveau sommet.

Le sous-graphe construit reste connexe. Aucun cycle ne peut apparaître, puisque tout nouveau cycle devrait passer par le dernier sommet, auquel une seule arête a été ajoutée. En répétant l’opération, on atteint les $n$ sommets. **On a construit un arbre couvrant** avec $n-1$ arêtes.

**2. Nombre d’arêtes d’un arbre quelconque.** Soit $T$ un arbre couvrant quelconque. Appliquons l’algorithme précédent à $T$. Le sous-arbre obtenu, noté $T_0$, couvre tous les sommets et possède $n-1$ arêtes.

Supposons qu’il reste une arête de $T$ extérieure à $T_0$. Ses extrémités sont reliées dans $T_0$. Une chaîne de longueur minimale entre elles ne répète aucun sommet, car on pourrait supprimer la portion entre deux occurrences. Elle comporte au moins deux arêtes puisque le graphe est simple et que l’arête directe a été laissée de côté. En la fermant par cette arête, on obtient un cycle élémentaire de $T$, ce qui est impossible. Ainsi $T_0$ épuise les arêtes de $T$ et **tout arbre couvrant a $n-1$ arêtes**.

**3. Test d’absence de cycle.** Si $G$ est sans cycle, sa connexité en fait un arbre et $m=n-1$. Réciproquement, si le graphe possède ce nombre d’arêtes, l’arbre couvrant de 1. (b) les utilise toutes. Le graphe est cet arbre.

Pour compter les arêtes, additionnons les tailles des listes en examinant leurs entrées. Chaque arête non orientée en fournit deux. Dès que le seuil visé est dépassé, la suite de la lecture ne peut plus changer la réponse.

```text
SansCycleElem(Adj)
    compteur ← 0
    pour s de 1 à n
        pour t dans Adj[s]
            compteur ← compteur + 1
            si compteur > 2(n - 1)
                renvoyer faux
    renvoyer compteur = 2(n - 1)
```

On examine au plus $2(n-1)+1$ entrées et $n$ listes. Le coût est **$O(n)$** avec un compteur et un nombre constant de variables auxiliaires. Une lecture intégrale sans arrêt anticipé coûterait $O(n+m)$. Pour un sommet isolé, le compteur reste à zéro et le test renvoie vrai.

> [!PIEGE]
> La connexité est essentielle à la réciproque. Un triangle accompagné d’un sommet isolé a quatre sommets et trois arêtes, tout en contenant un cycle.

### Q1.2

> [!INDICATION]
> Dans l’exemple, chercher un sommet adjacent à tous les autres. Pour le cas général, repérer l’instant où un parcours atteint un sommet pour la première fois.

> [!INDICATION]
> Distinguer le moment où le sommet entre dans la file de celui où il en sort. À quel moment faut-il arrêter de lui chercher un père ?

#### Solution

**1. Exemple.** Dans la liste des arêtes du graphe, le sommet 3 a pour voisins 1, 2, 4 et 5. Retenons ses quatre arêtes incidentes. Elles forment une étoile de centre 3. Ce sous-graphe connexe à quatre arêtes sur cinq sommets est un arbre d’après Q1.1.

```text
B[1] = [3]
B[2] = [3]
B[3] = [1, 2, 4, 5]
B[4] = [3]
B[5] = [3]
```

**2. Construction générale.** Utilisons un parcours en largeur à partir de 1. La file contient les sommets découverts dont il reste à examiner les voisins. On écrit dans `B` une arête uniquement lorsqu’elle sert à découvrir un sommet.

```text
ArbreCouvrant(Adj)
    pour s de 1 à n
        vu[s] ← faux
        B[s] ← liste vide
    F ← file vide
    vu[1] ← vrai
    enfiler(F, 1)
    tant que F est non vide
        s ← défiler(F)
        pour t dans Adj[s]
            si non vu[t]
                vu[t] ← vrai
                ajouter t en tête de B[s]
                ajouter s en tête de B[t]
                enfiler(F, t)
    renvoyer B
```

**Correction.** Initialement, l’arbre sur les sommets marqués se réduit à 1. Lorsqu’un voisin encore inconnu est découvert, les deux insertions dans `B` codent une seule arête non orientée. Cette arête rattache un sommet extérieur, donc conserve l’invariant « les sommets marqués, munis des arêtes retenues, forment un arbre ».

Chaque sommet entre au plus une fois dans la file, car on le marque dès son insertion. La file finit par se vider. S’il restait un sommet non marqué, une chaîne issue de 1 comporterait une première arête passant d’un sommet marqué à un sommet non marqué. L’examen des voisins du premier aurait découvert le second. Cette contradiction prouve que **l’arbre renvoyé est couvrant**.

**Coût.** L’initialisation et les opérations de file demandent $O(n)$ opérations. Toutes les listes sont lues exactement une fois, soit $2m$ entrées. Chaque insertion en tête coûte un temps constant. Le coût total est **$\Theta(n+m)$** et l’espace supplémentaire, arbre compris, est $O(n)$.

> [!METHODE]
> Une preuve de parcours sépare deux propriétés. L’invariant indique ce que représentent les données déjà construites. L’argument de la première arête sortante prouve qu’à la fin elles couvrent tout le graphe. L’ordre des voisins peut changer l’arbre obtenu.

### Q1.3

> [!INDICATION]
> Dans un arbre, imaginer deux chaînes élémentaires différentes de même départ et de même arrivée. Suivre l’une à partir du premier endroit où elles se séparent.

> [!INDICATION]
> Pour le graphe complet, comparer un arbre très ramifié et un arbre où les sommets sont alignés. Regrouper les paires de sommets selon leur distance dans l’arbre.

> [!INDICATION]
> Pour programmer `Phi`, étudier les appels actifs d’un parcours en profondeur récursif au moment où il examine une arête déjà rencontrée. Peut-on reconstruire la chaîne en ne visitant que les sommets qui y figurent ?

#### Solution

**1. Chaîne dans l’arbre.** Fixons les extrémités $s,t$ d’une arête extérieure à $T$. L’arbre est connexe. Parmi les chaînes allant de $s$ à $t$, une de longueur minimale est élémentaire par suppression des répétitions.

Supposons qu’il en existe deux élémentaires distinctes. Elles ont un préfixe commun qui se termine en un sommet $u$ où leurs pas suivants diffèrent. Suivons la première jusqu’au premier sommet $v$ où elle retrouve la seconde après $u$. Un tel sommet existe puisque les deux chaînes arrivent en $t$. Entre $u$ et $v$, les deux portions n’ont aucun sommet intérieur commun. En suivant l’une puis l’autre à rebours, on obtient un cycle élémentaire de $T$. L’absurdité donne **l’unicité de la chaîne**.

Appelons *corde* une arête $a$ du graphe extérieure à $T$. La chaîne de l’arbre entre ses extrémités a au moins deux arêtes. En notant $d_T$ la distance en nombre d’arêtes dans $T$, la longueur du cycle fondamental associé à la corde $a=(s,t)$ vaut

$$\ell(\varphi_a)=d_T(s,t)+1.$$

**2. (a) Majoration.** Q1.1 donne $N=m-n+1$ cordes. Chacun des cycles fondamentaux contient une seule corde, ce qui les distingue deux à deux. Un cycle élémentaire contient au plus $n$ arêtes. On en déduit $L_T\leq nN$. Le graphe simple possède au plus une arête par paire de sommets, soit au plus $n(n-1)/2$ arêtes. Finalement,

$$\boxed{L_T\leq \frac{n(n-1)(n-2)}{2}}.$$

**2. (b) Influence de l’arbre.** L’égalité $m=n(n-1)/2$ impose que toutes les paires de sommets soient voisines dans $G$. On peut donc y choisir les deux arbres suivants.

- Dans une **étoile**, toutes les cordes joignent deux feuilles. Le trajet dans l’arbre passe par le centre et comporte deux arêtes. Il y a autant de triangles que de paires de feuilles.

$$\boxed{L_{\text{étoile}}=\frac{3(n-1)(n-2)}{2}}.$$

- Dans le **chemin** $(1,2,\ldots,n)$, les paires à distance $d$ sont de la forme $(s,s+d)$. Il y a donc $n-d$ choix pour le premier sommet. Les paires à distance 1 sont déjà dans l’arbre. Toutes les autres fournissent un cycle de longueur $d+1$. La longueur totale des cycles fondamentaux vaut

$$\sum_{d=2}^{n-1}(n-d)(d+1).$$

Pour effectuer la somme, on inclut provisoirement $d=1$, puis on retire sa contribution $2(n-1)$. Le terme général développé est $-d^2+(n-1)d+n$. Les sommes des entiers et de leurs carrés donnent

$$L_{\text{chemin}}=-\frac{(n-1)n(2n-1)}{6}+\frac{n(n-1)^2}{2}+n(n-1)-2(n-1).$$

Après factorisation,

$$\boxed{L_{\text{chemin}}=\frac{(n-1)(n-2)(n+6)}{6}}.$$

Ainsi le même graphe conduit à **un ordre quadratique pour l’étoile et cubique pour le chemin**. Par exemple, sur quatre sommets, les trois triangles de l’étoile donnent 9, tandis que le chemin donne deux triangles et un quadrilatère, soit 10.

**3. (a) Construction de `Phi`.** Le choix de l’arbre est libre. Prenons celui d’un parcours en profondeur récursif. Quand un appel découvre un voisin, il termine tout le traitement de ce voisin avant de passer au voisin suivant. Les appels actifs suivent donc une branche de l’arbre. On mémorise le père et la profondeur de chaque sommet dès son entrée dans le parcours.

```text
Phi(Adj)
    vu[1..n] ← faux
    résultat ← liste vide

    procédure Visiter(x, p, h)
        vu[x] ← vrai
        père[x] ← p
        prof[x] ← h
        pour y dans Adj[x]
            si non vu[y]
                Visiter(y, x, h + 1)
            sinon si y ≠ p et prof[y] < h
                cycle ← [y]
                z ← x
                tant que z ≠ y
                    ajouter z en tête de cycle
                    z ← père[z]
                ajouter y en tête de cycle
                ajouter cycle en tête de résultat

    Visiter(1, 0, 0)
    renvoyer résultat
```

Le père de la racine est 0, valeur qui n’identifie aucun sommet. Les arêtes de découverte forment un arbre couvrant par le même invariant qu’en Q1.2.

Pour justifier le test sur la profondeur, considérons une arête dont $y$ est la première extrémité découverte et $x$ la seconde. L’appel sur $y$ examine forcément $x$ avant de se terminer. Ou bien il le découvre lui-même, ou bien un de ses appels récursifs l’a déjà fait. Ainsi $x$ est un descendant de $y$. Pour une corde, $y$ ne peut pas être le père de $x$. L’examen de la corde depuis $x$ déclenche alors la remontée. Depuis $y$, le test de profondeur l’exclut.

Pour une branche $y,u,v,x$, la liste commence par le seul sommet $y$, destiné à fermer le cycle. On insère en tête les sommets dans l’ordre de remontée $(x,v,u,y)$. La liste finale est $(y,u,v,x,y)$. Cette procédure restitue exactement le trajet dans l’arbre suivi de la corde. **Chaque cycle fondamental est produit une fois**, avec le sens fixé par la remontée.

**3. (b) Coût.** Le parcours, hors écriture des cycles, coûte $\Theta(n+m)$. Pour une corde, on fait une insertion à chaque pas de la remontée, puis une dernière pour fermer le cycle. Le surcoût est proportionnel à la longueur du cycle. Au total, on dépense $\Theta(n+m+L_T)$. La connexité donne $n\leq m+1$, donc

$$\boxed{\text{coût de Phi}=\Theta(1+m+L_T)}.$$

Pour $n\geq 2$, on peut omettre le terme constant. Il couvre le cas où le graphe a un seul sommet et où la liste résultat est vide.

> [!PIEGE]
> Relancer un parcours complet de l’arbre pour chaque corde peut coûter de l’ordre de $n$ opérations pour reconstruire un seul triangle. La remontée par les pères permet de facturer chaque pas à un sommet effectivement écrit dans la réponse.

## Partie 2. Bases minimales de l’espace des cycles

Le graphe possède désormais au moins un cycle et les poids des arêtes sont positifs ou nuls. On fixe un arbre couvrant $T=(S,A')$. Les $N=m-n+1$ premières arêtes sont les cordes. Un **support** est un sous-ensemble non vide de ces cordes. On les utilisera pour formuler des contraintes sur les cycles successifs.

**Rappel de cours.** Dans $\mathbb K=\mathbb F_2$, un élément est un bit. L’addition est le « ou exclusif » et la multiplication le « et ». On identifie un ensemble d’arêtes à son vecteur d’incidence de longueur $m$. Le poids, lui, est une somme de nombres réels. L’annulation de deux bits dans une somme de vecteurs ne traduit aucune soustraction de poids entre deux cycles d’une base.

### Q2.1

> [!INDICATION]
> Pour interpréter les opérations binaires, fixer une seule arête et examiner ses quatre appartenances possibles à deux ensembles.

> [!INDICATION]
> Regarder seulement les coordonnées correspondant aux cordes. Pour chacune, quelle particularité possède le cycle fondamental associé ?

> [!INDICATION]
> Pour montrer que la famille engendre, éliminer les cordes d’un vecteur de l’espace des cycles. Étudier les degrés des sommets dans ce qui reste.

#### Solution

**1. (a) Opérations sur les ensembles.** Le vecteur nul code l’ensemble vide. Ainsi $0e=\varnothing$ et $1e=e$. Dans le corps à deux éléments, chaque vecteur additionné à lui-même donne zéro, donc **$-e=e$**.

Pour une arête fixée, notons $u$ et $v$ ses deux bits d’appartenance.

```text
u   v    somme    produit
0   0      0         0
0   1      1         0
1   0      1         0
1   1      0         1
```

La colonne de la somme sélectionne les arêtes présentes dans un seul des deux ensembles. Il s’agit de la **différence symétrique**.

$$\boxed{e+f=(e\setminus f)\cup(f\setminus e)}.$$

**1. (b) Produit scalaire.** La dernière colonne sélectionne les arêtes communes. En la sommant sur toutes les arêtes dans le corps à deux éléments, on trouve

$$\langle e,f\rangle=\lvert e\cap f\rvert\bmod 2.$$

Le produit vaut donc 1 si et seulement si **le nombre d’arêtes communes est impair**.

**2. Trouver un cycle qui rencontre le support en un nombre impair d’arêtes.** Le support $S$ est non vide. Choisissons l’une de ses cordes $a$. Le cycle $\varphi_a$ utilise cette corde et, pour tout le reste, des arêtes de l’arbre. Ces dernières sont exclues du support. L’intersection se réduit donc à $\{a\}$, ce qui donne immédiatement **$\langle\varphi_a,S\rangle=1$**.

**3. Liberté.** Chaque corde indexe un cycle fondamental. En projetant ces cycles sur les premières coordonnées, on obtient les $N$ vecteurs de la base canonique de $\mathbb K^N$. Dans toute combinaison nulle de cycles fondamentaux, la coordonnée de la corde $a$ donne directement le coefficient de $\varphi_a$. Chaque coefficient est donc nul.

**Caractérisation des ensembles d’arêtes de l’espace des cycles.** Pour un sommet donné, la parité de son degré est la somme, dans $\mathbb K$, des coordonnées des arêtes qui lui sont incidentes. C’est une forme linéaire du vecteur d’incidence. Elle s’annule sur chaque cycle élémentaire, qui passe par le sommet avec deux arêtes ou n’y passe pas. Tout élément de $\mathcal C(G)$ a donc tous ses degrés pairs.

Réciproquement, soit un ensemble non vide d’arêtes à degrés pairs. Prenons une chaîne élémentaire de longueur maximale dans une composante contenant une arête. Son extrémité a un degré positif et pair, donc au moins deux voisins. L’un est le prédécesseur. Un autre est aussi sur la chaîne, sans quoi on pourrait la prolonger. Cette seconde arête ferme un cycle élémentaire.

Retirons toutes les arêtes de ce cycle. Chaque degré baisse de deux ou reste constant. Si des arêtes subsistent, on peut recommencer. Comme leur nombre diminue strictement, on obtient **une décomposition en cycles élémentaires disjoints en arêtes**. Les cycles peuvent avoir des sommets communs.

**Génération.** Partons d’un vecteur $D$ de l’espace des cycles. Ajoutons-lui le cycle fondamental de chacune des cordes qu’il contient. Chaque corde disparaît et les autres coordonnées hors arbre restent nulles. Le reste est à degrés pairs et inclus dans l’arbre. S’il contenait une arête, le raisonnement précédent y exhiberait un cycle, ce que l’arbre interdit. Le reste est donc nul et

$$D=\sum_{a\in D\setminus A'}\varphi_a.$$

La famille est libre et génératrice. Ainsi **les cycles fondamentaux forment une base** et

$$\boxed{\dim\mathcal C(G)=m-n+1}.$$

> [!METHODE]
> Pour décomposer un cycle dans cette base, il suffit de lire les bits des cordes. Par exemple, avec l’étoile de centre 3 de Q1.2, le contour $(1,2,3,4,1)$ utilise les cordes $(1,2)$ et $(1,4)$. Les deux triangles associés ont l’arête $(1,3)$ en commun. Elle disparaît dans leur somme et il reste exactement le contour voulu.

### Q2.2

> [!INDICATION]
> Appliquer à une éventuelle relation de dépendance la forme linéaire définie par le support de l’itération courante.

> [!INDICATION]
> Pour la minimalité, partir d’une base optimale contenant déjà les premiers choix. Chercher dans la décomposition du nouveau cycle un terme qui pourra lui céder sa place.

> [!INDICATION]
> Le terme à retirer doit avoir un coefficient non nul dans la décomposition et permettre une comparaison des poids. Comment le produit scalaire avec le support courant garantit-il les deux propriétés à la fois ?

#### Solution

**1. Indépendance.** Dans `BaseMinimale1`, le support $S_i$ est choisi de manière que le produit avec chacun des cycles précédents soit nul. Par linéarité, la forme

$$D\longmapsto\langle D,S_i\rangle$$

s’annule sur tout ce qu’ils engendrent. Le cycle $C_i$ est choisi parmi les cycles où elle vaut 1. Par conséquent,

$$\boxed{C_i\notin\operatorname{Vect}(C_1,\ldots,C_{i-1})}.$$

Le premier cycle est non nul puisque son produit avec $S_1$ vaut 1. En ajoutant les suivants un à un, on obtient donc une famille libre de taille $N$, soit une base par Q2.1.

**2. Minimalité.** Le point à montrer est plus fort que l’indépendance. À chaque étape, nous allons conserver la possibilité de compléter les cycles déjà fixés en une base de poids minimal.

Au rang zéro, il existe une base optimale, car Q2.1 donne une base et l’ensemble des bases possibles est fini. Supposons maintenant qu’une base minimale $B$ contienne déjà les $i-1$ premiers cycles de l’algorithme. Si $C_i$ y figure, il n’y a rien à faire. Sinon, écrivons sa décomposition dans $B$.

$$C_i=\sum_{D\in B}\alpha_D D.$$

Prenons le produit des deux membres avec $S_i$. On obtient

$$1=\sum_{D\in B}\alpha_D\langle D,S_i\rangle.$$

Au moins un terme de cette somme vaut 1. Choisissons le vecteur $D$ correspondant.

- **L’échange est possible.** Son coefficient $\alpha_D$ vaut 1. On peut donc isoler $D$ dans la première égalité et le réécrire à l’aide de $C_i$ et des autres éléments de $B$. La famille obtenue par substitution engendre encore le même espace avec le même nombre de vecteurs, donc c’est une base.
- **Les choix précédents sont préservés.** Le produit de $D$ avec $S_i$ vaut 1. Aucun des cycles déjà imposés ne peut être ce $D$, puisqu’ils ont tous un produit nul avec le support courant.
- **Le poids ne croît pas.** Le cycle $D$ est admissible pour le choix de $C_i$. On peut aussi décomposer $D$ comme en Q2.1. L’un de ses cycles élémentaires a un produit impair avec $S_i$, et la positivité au sens large des poids assure que son poids ne dépasse pas celui de $D$. Ainsi $w(C_i)\leq w(D)$.

La nouvelle base est de poids au plus égal au minimum. Elle est donc optimale et contient les $i$ premiers choix. La récurrence aboutit au rang $N$, où **la famille entière est une base minimale**.

> [!PIEGE]
> La contrainte de produit impair dépend de l’itération. Rien dans la preuve n’exige que les poids choisis soient croissants. C’est l’échange avec un vecteur bien déterminé d’une base minimale qui justifie le choix local.

### Q2.3

> [!INDICATION]
> Traduire les orthogonalités en un système linéaire homogène. Combien de coordonnées de cordes suffit-il d’autoriser pour être certain de disposer d’une inconnue libre ?

> [!INDICATION]
> Pour éviter de recommencer une élimination à chaque tour, conserver plusieurs supports vérifiant déjà les contraintes passées. Examiner ce qui se passe quand on ajoute à l’un d’eux le support qui vient de servir.

> [!INDICATION]
> Pour prouver la liberté après la mise à jour, garder provisoirement le support utilisé et vérifier que les opérations réalisées sur la famille sont réversibles.

#### Solution

**1. (a) Une résolution par support.** On cherche un vecteur $x$ non nul, nul sur les arêtes de l’arbre, orthogonal à $C_1,\ldots,C_{i-1}$. Restreignons les coordonnées potentiellement non nulles aux $i$ premières, qui sont toutes des cordes puisque $i\leq N$. Cela laisse $i-1$ équations et $i$ inconnues.

**Rappel de cours.** Un système homogène dont le rang est strictement inférieur au nombre d’inconnues admet une solution non nulle. Dans une matrice échelonnée, on peut fixer une variable libre à 1, laisser les autres variables libres à zéro et calculer les variables pivots en remontant. Sur $\mathbb F_2$, le seul pivot non nul est 1.

Formons la matrice $H$ dont les lignes sont les restrictions des cycles aux $i$ premières coordonnées. Les additions de lignes et la remontée suivantes se font modulo deux.

```text
Support(C, i)
    H ← copie des lignes C[1], ..., C[i-1] limitées aux colonnes 1..i
    r ← 0
    pour j de 1 à i
        chercher k entre r + 1 et i - 1 tel que H[k,j] = 1
        si un tel k existe
            r ← r + 1
            échanger les lignes k et r de H
            pivot[r] ← j
            pour t de r + 1 à i - 1
                si H[t,j] = 1
                    H[t] ← H[t] + H[r]
    x[1..m] ← 0
    choisir f dans 1..i absent de pivot[1..r]
    x[f] ← 1
    pour t de r à 1 par pas de -1
        j ← pivot[t]
        pour k de j + 1 à i
            x[j] ← x[j] + H[t,k] × x[k]
    renvoyer x
```

Les échanges et les additions de lignes ne changent pas les solutions. À la fin de l’échelonnement, chaque ligne non nulle commence par un 1 dans sa colonne pivot. Comme $r\leq i-1$, au moins une colonne n’a pas de pivot et le choix de `f` est possible. Pour la ligne $t$ de pivot $j$, l’équation à résoudre en remontant est

$$x_j=\sum_{k>j}H_{t,k}x_k.$$

Toutes les coordonnées de droite sont connues à cette étape. La variable libre choisie reste égale à 1 et les coordonnées au-delà de $i$ restent nulles. On obtient donc **un support qui vérifie toutes les orthogonalités demandées**.

**1. (b) Coût.** Il faut $O(i^2)$ opérations pour copier la matrice et rechercher les pivots. Chaque pivot peut provoquer jusqu’à $i-1$ additions de lignes de taille $i$. Le coût de l’élimination est donc $O(i^3)$. La remontée coûte $O(i^2)$ et l’initialisation du vecteur complet $O(m)$. Un appel coûte **$O(i^3+m)$**.

On peut prendre pour $S_1$ le singleton de la première corde. En sommant le coût précédent jusqu’à $N$, on obtient $O(N^4+mN)$. Comme $N\leq m$, le total pour les supports est **$O(m^4)$**.

**2. (a) Conservation d’une famille libre.** Commençons avec les vecteurs d’incidence des singletons $R_j^{(1)}=\{a_j\}$. Ils sont libres et aucune orthogonalité n’est encore imposée. Au début de l’étape $i$, supposons que les vecteurs restants sont libres et orthogonaux aux cycles d’indices inférieurs à $i$.

Choisissons $S_i=R_i^{(i)}$. Une fois $C_i$ calculé, on sait que $\langle C_i,S_i\rangle=1$. Pour chaque autre support, on veut annuler un bit de plus. Si ce bit vaut 1, ajouter $S_i$ le fait passer à zéro. S’il vaut 0, on conserve le support. Les deux cas s’écrivent, pour $j>i$,

$$\boxed{R_j^{(i+1)}=R_j^{(i)}+\langle C_i,R_j^{(i)}\rangle S_i}.$$

**Vérification des invariants.** Pour les cycles antérieurs, les deux termes de droite ont un produit nul. Pour $C_i$, les produits des deux termes sont égaux, donc leur somme est nulle dans $\mathbb K$. Quant à la liberté, en conservant provisoirement la colonne $S_i$, on vient d’ajouter cette colonne à certaines autres. Répéter les mêmes additions restitue la famille initiale. Ces opérations préservent donc la liberté, puis la suppression de $S_i$ laisse une sous-famille libre. Aucun vecteur restant n’est nul et aucune arête de l’arbre n’a été introduite.

**2. (b) Réécriture.** Au début du tour $i$, la case `R[j]` représente $R_j^{(i)}$ pour chaque indice encore actif. `CycleMinimum` choisit un cycle de poids minimal dont le produit avec le support vaut 1. Son existence découle de Q2.1 et son calcul sera donné en Q2.4.

```text
BaseMinimale1(G, T)
    pour j de 1 à N
        R[j] ← vecteur d’incidence de {a_j}
    pour i de 1 à N
        S[i] ← R[i]
        C[i] ← CycleMinimum(G, S[i])
        pour j de i + 1 à N
            si produit(C[i], R[j]) = 1
                R[j] ← R[j] + S[i]
    renvoyer C
```

Le tableau initial nécessite $O(mN)$ opérations. Chaque paire $i<j$ est traitée une seule fois. Son traitement demande un produit scalaire et éventuellement une addition, soit $O(m)$ opérations. Le coût des supports est donc **$O(mN^2)$, majoré par $O(m^3)$**.

> [!METHODE]
> Supposons qu’au premier tour le cycle choisi contienne les deux premières cordes. Le produit avec le deuxième singleton vaut 1. La mise à jour le remplace par la paire des deux cordes, dont l’intersection avec le cycle a maintenant une taille paire. Cette correction d’un seul bit est l’opération que Q2.5 regroupera par blocs.

### Q2.4

> [!INDICATION]
> Pour dessiner le graphe signé, placer les deux copies du sommet central à gauche et à droite. Suivre ce que deviennent les deux sens de parcours de chaque triangle initial.

> [!INDICATION]
> En oubliant les signes, on peut retrouver plusieurs fois la même arête. Quelle information sur son nombre de passages faut-il conserver pour calculer le produit scalaire ?

> [!INDICATION]
> Pour obtenir le minimum, raisonner dans les deux sens. Après avoir projeté une chaîne, chercher comment relever un cycle élémentaire dont le produit avec le support vaut 1. Le choix du sommet de départ est-il imposé ?

#### Solution

**1. Les deux graphes.** Le premier dessin comporte les arêtes reliant 1 à tous les autres sommets, puis les deux arêtes du support, une de chaque côté. Les six poids sont nuls.

```text
2       4
| \   / |
|   1   |
| /   \ |
3       5
```

Pour $G_i$, les arêtes issues de 1 conservent le signe. En revanche, parcourir $(2,3)$ ou $(4,5)$ change le signe. Un premier trajet possible est $(1^+,2^+,3^-,1^-)$. Les quatre possibilités se dessinent ainsi.

```text
          2+ -------- 3-
         /              \
        / 3+ -------- 2- \
       / /              \ \
      1+                  1-
       \ \              / /
        \ 4+ -------- 5- /
         \              /
          5+ -------- 4-
```

Chaque ligne horizontale correspond à une copie d’une arête du support. Les huit arêtes obliques correspondent aux copies des quatre arêtes issues de 1. On retrouve bien **dix sommets et douze arêtes**, tous les poids étant nuls. Les quatre branches ont pour seules extrémités communes $1^+$ et $1^-$.

**Rappel de cours.** Une chaîne dans $G$ et un signe de départ déterminent une unique chaîne dans $G_i$. À chaque arête parcourue, on garde ou on change le signe selon son appartenance au support. Le poids est inchangé. Le signe final mémorise donc la parité du nombre de traversées d’arêtes du support, en comptant les répétitions.

**2. (a) Projeter une chaîne.** Oublions les signes des sommets de $\sigma$. On part de $s$ et on revient en $s$. La chaîne fermée obtenue peut répéter des sommets et des arêtes. Pour chaque arête $a$, notons $b_a$ son nombre de traversées, dans les deux sens confondus. Définissons $C$ en gardant exactement les arêtes pour lesquelles $b_a$ est impair.

Trois propriétés sont à vérifier.

- **Parité des degrés.** Chaque visite à un sommet associe une arrivée et un départ, le départ initial étant apparié à l’arrivée finale au sommet $s$. Le nombre d’incidences comptées avec répétition est donc pair en tout sommet. Le remplacer arête par arête par sa parité conserve la parité du total. Tous les degrés dans $C$ sont pairs.
- **Produit avec le support.** Le signe final diffère du signe initial. La chaîne a donc changé de signe un nombre impair de fois. Éliminer des paires de traversées ne change pas cette parité. On en déduit $\langle C,S_i\rangle=1$. En particulier, $C$ n’est pas vide. La décomposition de Q2.1 montre alors que c’est un cycle au sens de la partie 2.
- **Poids.** Le poids de la chaîne compte chaque arête $b_a$ fois. Le poids de $C$ la compte zéro ou une fois, et seulement si elle a été traversée. Comme chaque poids est positif ou nul,

$$\boxed{w(C)\leq w(\sigma)}.$$

**2. (b) Calcul à partir de `chaine`.** Le tableau donne pour chaque pas le numéro de l’arête du graphe de départ. Le signe et le sens de parcours ne sont plus nécessaires. On peut mettre à jour le bit de chaque arête au fur et à mesure de la lecture.

```text
Projection(chaine, m)
    x[1..m] ← 0
    pour j de 1 à longueur(chaine)
        k ← chaine[j]
        x[k] ← 1 - x[k]
    renvoyer x
```

Après $j$ itérations, la case d’indice $k$ donne la parité du nombre d’occurrences de cet indice dans le préfixe déjà lu de `chaine`. C’est vrai pour le préfixe vide et l’instruction `1 - x[k]` réalise exactement le changement de parité attendu. L’initialisation écrit $m$ cases et la boucle traite $\lambda$ passages. Le coût est **$\Theta(m+\lambda)$**.

**Exemple de projection.** Sur le premier dessin, la chaîne projetée $(1,4,1,2,3,1)$ traverse deux fois l’arête $(1,4)$. La conserver une seule fois donnerait un degré impair en 4. En basculant le bit deux fois, on l’efface et on retrouve le triangle sur les sommets 1, 2 et 3.

**2. (c) Justification du minimum.** Appelons admissible un élément $D$ de $\mathcal C(G)$ tel que $\langle D,S_i\rangle=1$. Notons $\mu$ la plus petite des $n$ distances entre les deux copies d’un même sommet, dans le graphe signé.

$$\mu=\min_{t\in S}\delta(t^+,t^-).$$

*Du graphe initial au graphe signé.* Décomposons un $D$ admissible en cycles élémentaires disjoints en arêtes. Leurs produits avec le support s’ajoutent dans $\mathbb K$ et la somme vaut 1. L’un au moins de ces cycles élémentaires, noté $F$, a un produit égal à 1. Le poids de $F$ ne dépasse pas celui de $D$.

Choisissons un sommet $t$ sur $F$. En relevant le tour de $F$ depuis $t^+$, on termine en $t^-$ puisque le nombre de changements de signe est impair. Cela fournit la borne

$$\delta(t^+,t^-)\leq w(F).$$

Comme $\mu$ est le minimum sur les sommets, on en déduit **$\mu\leq w(D)$ pour tout $D$ admissible**. Au moins un tel $D$ existe par Q2.1. De plus, depuis n’importe quel sommet $s$, on peut rejoindre $t$, parcourir $F$, puis revenir en sens inverse. Les changements de signe de l’aller et du retour se compensent. Toutes les distances utilisées sont donc finies.

*Du graphe signé au graphe initial.* Prenons une chaîne $\sigma$ de poids $\mu$ entre deux copies d’un même sommet. Sa projection par parité est admissible d’après 2. (a). Son poids ne dépasse pas $\mu$. La borne précédente appliquée à cette projection donne l’inégalité inverse. On a donc

$$\boxed{w(C)=\mu}.$$

C’est exactement **le poids minimal parmi tous les éléments admissibles**. Les deux sens de l’argument expliquent la nécessité de considérer tous les sommets. Le sommet $t$ choisi sur le cycle $F$ dépend du candidat $D$.

**3. (a) Calcul de $C_i$.** L’algorithme `PlusCourteChaine` est fourni. On l’appelle une fois pour chaque sommet, avec le même support. On conserve le tableau qui réalise la meilleure distance rencontrée et on n’effectue la projection qu’une fois. On passe $S_i$ en argument `support`.

```text
CycleMinimum(G, support)
    meilleur ← +∞
    pour s de 1 à n
        (d, chaine) ← PlusCourteChaine(G, support, s)
        si d < meilleur
            meilleur ← d
            témoin ← chaine
    renvoyer Projection(témoin, m)
```

Après le traitement des $s$ premiers sommets, `meilleur` est le minimum des distances examinées et `témoin` décrit une chaîne qui l’atteint. Le test strict permet de garder n’importe quel témoin en cas d’égalité. La partie 2. (c) justifie le résultat final.

On mémorise une référence au tableau témoin. Le coût d’un appel à `PlusCourteChaine` inclut l’écriture de son tableau explicite, donc la longueur de celui-ci est $O(m+n\log n)$. Même en ajoutant le coût d’initialisation de la projection, le travail final est du même ordre qu’un seul appel. Pour un cycle, on obtient

$$\boxed{O\bigl(n(m+n\log n)\bigr)}.$$

**3. (b) Coût complet de `BaseMinimale1`.** Q2.3 ne comptait que le travail sur les supports. On y ajoute maintenant $N$ recherches de cycles, chacune comportant $n$ appels à la routine de plus courte chaîne.

- L’initialisation et les mises à jour des supports coûtent $O(mN^2)$.
- La recherche et la projection des cycles coûtent $O(Nmn+Nn^2\log n)$.

On utilise $N\leq m$. De plus, le graphe est connexe et contient un cycle, ce qui entraîne $n\leq m$. Le terme $m^2n$ est donc absorbé par $m^3$. On obtient

$$\boxed{O(m^3+mn^2\log n)}.$$

La dernière question vise le terme cubique dû aux opérations sur les supports.

> [!PIEGE]
> Si des poids sont nuls, une chaîne de poids minimal peut effectuer des détours gratuits. On peut choisir une chaîne minimale élémentaire en supprimant ces détours dans le graphe signé. La preuve par le coût d’écriture du tableau reste valable pour le témoin effectivement fourni.

### Q2.5

> [!INDICATION]
> Pour le produit rectangulaire, découper la dimension commune. Pour le système triangulaire à plusieurs seconds membres, chercher à réutiliser les calculs sur les deux blocs diagonaux.

> [!INDICATION]
> Écrire chaque nouveau support de droite comme l’ancien corrigé par une combinaison des supports de gauche. Quels produits scalaires doivent s’annuler ? Examiner ensuite la position du dernier 1 de chaque colonne.

> [!INDICATION]
> Sur un intervalle d’indices, déterminer à quel moment les supports de la première moitié ont acquis toutes les propriétés requises par `MiseAJour`. Pour le coût, additionner les travaux de tous les appels d’une même profondeur, en examinant séparément le cas limite de l’exposant.

#### Solution

**1. (a) Produit rectangulaire.** L’algorithme `MulMat` porte sur des matrices carrées. Les deux facteurs ont pour dimensions respectives $p\times q$ et $q\times p$. La dimension commune $q$ est la plus grande.

Posons $b=\lceil q/p\rceil$. Découpons $P$ en blocs de $p$ colonnes. Faisons de même pour $Q$ en regroupant ses lignes par paquets de $p$. Si le dernier bloc est incomplet, ajoutons des colonnes nulles à droite de $P$ et autant de lignes nulles en bas de $Q$. Cela ne change pas le produit. On dispose alors des blocs carrés suivants.

$$\widetilde P=\begin{pmatrix}P_1&P_2&\cdots&P_b\end{pmatrix}.$$

$$\widetilde Q=\begin{pmatrix}Q_1\\ Q_2\\ \vdots\\ Q_b\end{pmatrix}.$$

La règle de multiplication par blocs donne

$$PQ=P_1Q_1+\cdots+P_bQ_b.$$

On initialise une matrice résultat nulle de taille $p$ et on lui ajoute successivement les produits renvoyés par `MulMat`. Les produits coûtent $O(bp^\omega)$, les copies et additions $O(bp^2)$. Le premier coût absorbe le second puisque $\omega\geq 2$. Comme $q\geq p$, le nombre de blocs est au plus $2q/p$. On obtient

$$\boxed{\text{coût du produit rectangulaire}=O(qp^{\omega-1})}.$$

**1. (b) Résolution triangulaire.** Le système $PX=Q$ possède $p$ seconds membres. Calculons une seule fois l’inverse de $P$, puis effectuons un produit carré par $Q$.

On peut travailler avec un ordre puissance de deux. Pour cela, complétons $P$ en lui adjoignant un bloc diagonal identité, les deux autres blocs ajoutés étant nuls. L’inverse de la matrice complétée possède alors $P^{-1}$ comme premier bloc diagonal. La taille augmente d’un facteur strictement inférieur à deux.

Supposons $P$ triangulaire inférieure. Coupons-la en quatre blocs de même taille. Les blocs diagonaux $A$ et $D$ sont triangulaires à diagonales non nulles, donc inversibles.

$$P=\begin{pmatrix}A&0\\ B&D\end{pmatrix}.$$

Calculons récursivement les inverses de $A$ et de $D$. Le cas d’une matrice d’ordre un est immédiat. Il reste à effectuer deux produits carrés pour construire le bloc inférieur gauche dans la formule

$$\boxed{P^{-1}=\begin{pmatrix}A^{-1}&0\\ D^{-1}BA^{-1}&D^{-1}\end{pmatrix}}.$$

En multipliant à gauche par $P$, les blocs diagonaux deviennent des identités. En bas à gauche, on additionne deux fois $BA^{-1}$, ce qui donne zéro dans $\mathbb K$. Si $P$ est triangulaire supérieure, on applique ce calcul à sa transposée et on transpose le résultat.

Pour les ordres puissances de deux, le coût de l’inversion vérifie

$$I(p)=2I(p/2)+O(p^\omega).$$

À profondeur $d$, les $2^d$ sous-problèmes ont une taille $p/2^d$. Leurs produits et copies coûtent ensemble $O(p^\omega 2^{d(1-\omega)})$. La série des majorants est géométrique, de raison au plus $1/2$. L’inversion prend donc $O(p^\omega)$ opérations, y compris si $\omega=2$. Le dernier produit `MulMat` donne **$X=P^{-1}Q$ avec le même coût total $O(p^\omega)$**.

Les inverses des deux blocs diagonaux servent à toutes les colonnes du second membre. C’est ce partage qui permet de limiter la récursion à deux appels de taille moitié.

**2. (a) Corriger simultanément plusieurs supports.** Les cycles $C_1,\ldots,C_p$ ont déjà été traités. Le bloc suivant de $q$ cycles vient d’être calculé à partir des supports $U_1,\ldots,U_q$. Les $q$ supports $V_1,\ldots,V_q$ doivent maintenant devenir orthogonaux à ces nouveaux cycles, tout en conservant leurs orthogonalités antérieures.

Notons $U$ et $V$ les deux matrices à $m$ lignes dont les colonnes sont les vecteurs d’incidence des supports correspondants. Cherchons le nouveau support numéro $\ell$ sous la forme

$$W_\ell=V_\ell+\sum_{j}X_{j\ell}U_j.$$

Cette écriture garantit déjà l’orthogonalité aux $p$ premiers cycles. En effet, les colonnes de $V$ et celles de $U$ satisfont toutes ces contraintes. Pour imposer les suivantes, plaçons en ligne $r$ de $H$ le transposé du vecteur d’incidence de $C_{p+r}$. Multiplier un vecteur colonne par $H$ calcule d’un coup ses $q$ produits scalaires avec les nouveaux cycles.

On cherche à annuler $H(V+UX)$. Sur le corps à deux éléments, cela conduit au système $PX=Q$. Les deux matrices carrées d’ordre $q$ sont $P=HU$ et $Q=HV$. Explicitement,

$$P_{r\ell}=\langle C_{p+r},U_\ell\rangle.$$

$$Q_{r\ell}=\langle C_{p+r},V_\ell\rangle.$$

Pour $r<\ell$, le cycle testé précède celui associé à $U_\ell$. Le produit est donc nul. Sur la diagonale, il vaut 1 par hypothèse. Par exemple, à l’ordre trois, les coefficients qui peuvent rester inconnus sont figurés par des étoiles.

$$P=\begin{pmatrix}1&0&0\\ *&1&0\\ *&*&1\end{pmatrix}.$$

La matrice $P$ est **triangulaire inférieure inversible**. On peut résoudre le système, puis former

$$\boxed{W=V+UX}.$$

Les nouveaux produits sont les entrées de $Q+PX$, matrice nulle. Les contraintes sont donc satisfaites.

**Vérification de la condition de support.** L’orthogonalité seule autoriserait la colonne nulle. L’hypothèse sur la matrice $M$ permet de l’exclure. Les colonnes de $U$ ont tous leurs coefficients nuls après la ligne $p+q$. Toute combinaison de ces colonnes a la même propriété. Or le dernier 1 de $V_\ell$ est situé à la ligne $p+q+\ell$. Il ne peut donc pas être modifié par l’addition. Les lignes suivantes restent nulles. Comme cette position est au plus $N$, chaque colonne de $W$ est non nulle et portée par les cordes. Les positions des derniers 1 sont même toutes distinctes, ce qui assure la liberté des colonnes.

**2. (b) Algorithme `MiseAJour`.** Si $q=0$, on renvoie directement la famille vide. Pour $q$ positif, les données sont accessibles par indices. Seuls les $q$ cycles qui viennent d’être obtenus sont à placer dans $H$.

```text
MiseAJour(C, p, U, V, q)
    former H avec les transposés de C[p+1], ..., C[p+q]
    P ← ProduitRectangulaire(H, U)
    Q ← ProduitRectangulaire(H, V)
    X ← RésolutionTriangulaire(P, Q)
    pour début de 1 à m par pas de q
        J ← début..min(début + q - 1, m)
        W[J] ← V[J] + MulMat(U[J], X)
    renvoyer W
```

Les indices `J` désignent des tranches de lignes consécutives, sans recouvrement. Un dernier bloc trop court est complété par des zéros pour le calcul, puis on conserve seulement les lignes demandées. Les coûts se lisent sur les dimensions.

- On forme $H$ en copiant $q$ lignes de longueur $m$. Le coût est $O(mq)$.
- Dans chacun des produits $HU$ et $HV$, la dimension commune vaut $m$. Par 1. (a), le coût est $O(mq^{\omega-1})$.
- La résolution triangulaire d’ordre $q$ coûte $O(q^\omega)$.
- Pour $UX$, on effectue $\lceil m/q\rceil$ produits carrés d’ordre $q$. Leur coût total est $O(mq^{\omega-1})$.
- L’addition finale de $V$ coûte $O(mq)$.

Pour $UX$, le découpage porte sur les lignes de $U$. Chaque bloc de la sortie se calcule séparément avec la même matrice $X$. Pour $HU$ et $HV$, on additionne les contributions issues du découpage de la dimension commune comme en 1. (a). Puisque $q\leq m$ et $\omega\geq 2$, le coût global est

$$\boxed{\text{coût de MiseAJour}=O(mq^{\omega-1})}.$$

**3. (a) Algorithme `BaseMinimale2`.** On suppose $N=2^\nu$. On stocke tous les supports dans un tableau de colonnes `R` et les cycles dans `C`. L’appel `Traiter(p, r)` prend en charge les $r$ positions qui viennent après le préfixe de longueur $p$. Les tranches sont indiquées par leurs deux indices inclus. Il est inutile de recopier les cycles du préfixe.

```text
BaseMinimale2(G, T)
    pour j de 1 à N
        R[j] ← vecteur d’incidence de {a_j}

    procédure Traiter(p, r)
        si r = 1
            C[p+1] ← CycleMinimum(G, R[p+1])
        sinon
            q ← r / 2
            Traiter(p, q)
            U ← R[p+1..p+q]
            V ← R[p+q+1..p+2q]
            R[p+q+1..p+2q] ← MiseAJour(C, p, U, V, q)
            Traiter(p+q, q)

    Traiter(0, N)
    renvoyer C
```

Pour comprendre l’ordre des opérations, prenons $N=4$. On commence par fixer le premier cycle. On met à jour le deuxième support, puis on calcule le deuxième cycle. On dispose alors des deux supports qui ont effectivement servi aux choix de gauche. Ils permettent de corriger ensemble les supports 3 et 4. Après avoir choisi le troisième cycle, on corrige une dernière fois le support 4 avant de choisir le dernier cycle.

**3. (b) Preuve de correction.** Formulons le contrat de `Traiter(p, r)`.

- À l’entrée, chaque colonne d’indice global $j$ du bloc a son dernier 1 en ligne $j$ et est orthogonale aux $p$ premiers cycles.
- À la sortie, elle conserve cette position et est orthogonale à tous les cycles d’indices strictement inférieurs à $j$. Le cycle $C_j$ est de poids minimal parmi ceux de produit 1 avec cette colonne. Aucune colonne extérieure au bloc n’a changé.

Le contrat d’entrée est vérifié au départ grâce aux singletons. Pour un bloc de taille un, il suffit d’appliquer Q2.4 au support déjà prêt. Supposons maintenant le contrat établi pour les blocs de taille $q$ et appelons la procédure sur $2q$ colonnes.

1. Le bloc de gauche vérifie les hypothèses d’entrée. À son retour, ses colonnes $U_\ell$ sont orthogonales aux cycles qui précèdent $C_{p+\ell}$. Leur produit avec leur propre cycle vaut 1.
2. Le bloc de droite n’a encore subi aucune modification dans cet appel. Ses colonnes $V_\ell$ sont toujours orthogonales aux $p$ premiers cycles. Les deux blocs ont les derniers 1 aux positions prescrites. Toutes les hypothèses de `MiseAJour` sont donc réunies.
3. La mise à jour rend les colonnes de droite orthogonales aux $p+q$ premiers cycles et conserve les derniers 1. Le second appel traite alors la droite en laissant intacte la gauche.

La propriété est établie par récurrence. À la fin, chaque support et chaque cycle ont satisfait les conditions de l’itération correspondante de `BaseMinimale1`. La preuve d’échange de Q2.2 s’applique donc et **la base produite est minimale**.

**Coût des feuilles.** Chacune des $N$ feuilles effectue une recherche de cycle selon Q2.4. Leur coût cumulé est

$$O\bigl(Nn(m+n\log n)\bigr).$$

Comme $N\leq m$, cette contribution est déjà majorée par la borne demandée.

**Coût des appels internes.** À profondeur $d$, il y a $2^d$ blocs. Chacun utilise `MiseAJour` avec une demi-taille $q=N/2^{d+1}$. Les opérations locales de gestion et de copie des colonnes sont incluses dans son coût. Une borne pour l’ensemble du niveau est

$$O\left(2^d m\left(\frac{N}{2^{d+1}}\right)^{\omega-1}\right).$$

En isolant le facteur qui dépend de la profondeur, cela donne

$$O\left(mN^{\omega-1}2^{-d(\omega-2)}\right).$$

Il y a $\nu$ niveaux internes. Si $N=1$, le traitement se réduit à une feuille. Sinon, la somme dépend de l’exposant.

- **Si $\omega>2$**, la raison géométrique est strictement inférieure à 1. Le coût cumulé est $O(mN^{\omega-1})$, donc $O(m^\omega)$. Le graphe simple vérifie $m\leq n^2$, d’où

$$m^{\omega-2}\leq n^{2(\omega-2)}.$$

L’hypothèse $\omega<2{,}39$ entraîne $2(\omega-2)<1$. Le membre de droite est donc au plus $n$. Le coût des mises à jour est bien $O(m^2n)$.

- **Si $\omega=2$**, chaque niveau coûte $O(mN)$. Le nombre de niveaux est $\log_2 N$, donc le total est $O(mN\log N)$. Comme $N\leq m$ et $m\leq n^2$, le logarithme est $O(\log n)$. Cette contribution est encore $O(m^2n)$.

En ajoutant l’initialisation des colonnes, de coût $O(mN)$, et les recherches effectuées aux feuilles, on obtient la borne annoncée.

$$\boxed{\text{coût de BaseMinimale2}=O(m^2n+mn^2\log n)}.$$

> [!PIEGE]
> Les colonnes de $U$ se lisent **après** l’appel de gauche. Dans l’exemple à quatre colonnes, le deuxième support initial peut avoir changé lors du traitement du premier cycle. Le reprendre dans son état initial ferait perdre une des orthogonalités qui donnent la forme triangulaire de $P$.

## Bilan

Pour refaire le sujet, on peut s’entraîner à justifier séparément trois passages.

- **De l’arbre aux coordonnées.** Retirer mentalement les arêtes de l’arbre d’un cycle permet de lire sa décomposition dans la base fondamentale. À l’inverse, remonter les pères dans l’arbre de profondeur permet d’écrire les cycles en temps proportionnel à la taille de la sortie, une fois payé le parcours.
- **Des coordonnées à l’optimalité.** Le produit avec un support teste une parité. Il certifie l’indépendance du nouveau cycle et désigne, dans une base optimale, un vecteur échangeable. Le graphe signé convertit cette même parité en une condition sur les extrémités d’une chaîne.
- **D’une mise à jour à plusieurs.** L’addition d’une colonne en Q2.3 devient un système triangulaire en Q2.5. La position du dernier 1 garantit que chaque support reste non nul. La somme des coûts par niveau explique le gain sur les graphes denses.

**Pour réviser les preuves**, reprendre les invariants de parcours et l’échange dans une base. Pour les questions de coût, refaire le comptage de Q1.3 puis les deux récurrences de Q2.5. À l’exposant 2, l’inversion garde une somme géométrique décroissante alors que les mises à jour ont le même majorant à chaque niveau.

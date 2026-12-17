# ENS MP — Informatique fondamentale 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a5f73d700ef064ac0e580dfefc76fd882f367d69#diff-d9f625000d08a7bf1744c2c34e82067cc061f65104518de99d1d8a56d3ae0480) |

## Présentation du sujet

L’épreuve **Couverture minimale d’un graphe** est commune aux filières MP et MPI. En quatre heures, sans calculatrice, on cherche à choisir le moins possible de sommets de façon à toucher chaque arête. Le sujet compte **37 questions**. Le repère d’origine figure au début de chaque solution.

On note $n=|V(G)|$ le nombre de sommets et $uv$ l’arête $\{u,v\}$. Une **couverture** désigne ici un ensemble de sommets. Son cardinal minimum se note $\tau(G)$. Dans les questions algorithmiques, il faut distinguer les trois demandes possibles. Renvoyer une couverture suppose de fournir ses sommets. Calculer sa taille ne demande qu’un entier. Décider si un budget suffit ne demande qu’une réponse OUI ou NON.

**Parcours conseillé.** Les premières questions de chaque partie donnent des points d’entrée même si une preuve précédente manque. Les arguments les plus délicats concernent les choix à égalité en III, le décompte des appels en IV et le passage d’un optimum fractionnaire à un optimum entier compatible en VI. Voici une répartition possible des quatre heures.

| Partie | Questions | Travail principal | Temps indicatif |
| --- | --- | --- | --- |
| I | Q1 à Q5 | Trouver des témoins et prouver des bornes | 25 min |
| II | Q6 à Q8 | Écrire et analyser deux algorithmes sur les arbres | 35 min |
| III | Q9 à Q15 | Comparer le pire choix à l’optimum | 40 min |
| IV | Q16 à Q21 | Construire et compter les branches récursives | 45 min |
| V | Q22 à Q27 | Réduire le graphe et le budget | 30 min |
| VI | Q28 à Q37 | Arrondir puis perturber une solution fractionnaire | 55 min |

Les dix dernières minutes permettent de vérifier les cas limites et le coût des parcours. En cas de blocage sur III.4, reprendre directement à III.5. En VI, écrire dès le départ les six contraintes du dessin pour sécuriser les deux premières réponses.

## Partie I

**Rappel de cours.** Un indépendant est un ensemble de sommets sans arête intérieure. Un couplage est un ensemble d’arêtes sans sommet commun. Les nombres $\alpha(G)$ et $\mu(G)$ sont leurs tailles maximales respectives. Pour un minimum, un exemple réalisable donne un majorant. Pour un maximum, il donne un minorant. Dans les deux cas, une preuve de l’autre borne est indispensable.

### Q1

> [!INDICATION]
> Commencer par repérer le triangle et la seule arête extérieure. Quels choix ce triangle interdit-il à un indépendant ?

> [!INDICATION]
> Chercher deux arêtes disjointes. Utiliser le même dessin pour minorer la couverture et pour construire un couplage.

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

> [!METHODE]
> Pour relire une réponse, demander ce qu’établit chaque objet exhibé. La paire $\{b,c\}$ montre qu’il **suffit** de deux sommets. Les deux arêtes disjointes montrent qu’il en **faut** deux. Ces deux phrases concluent ensemble.

### Q2

> [!INDICATION]
> Pour chaque famille, tracer les deux plus petits exemples utiles. Conjecturer une taille optimale, puis chercher pourquoi moins de sommets ne suffisent pas.

> [!INDICATION]
> Sur le chemin, grouper les sommets par paires consécutives. Sur le cycle, compter combien d’arêtes un sommet peut couvrir et reprendre le dessin selon la parité.

> [!INDICATION]
> Pour le graphe biparti complet, essayer d’omettre un sommet de chaque côté.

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

**Vérification sur cinq sommets.** Dans le chemin, les sommets 2 et 4 couvrent déjà les quatre arêtes. Fermer ce chemin ajoute l’arête entre 5 et 1, qui leur échappe. Deux sommets couvrent au plus quatre des cinq arêtes du cycle, quel que soit leur placement.

> [!PIEGE]
> Le décompte de deux arêtes par sommet sur un cycle utilise $n\ge 3$. Dans le graphe simple obtenu à partir de $P_2$, l’arête de retour est déjà présente.

### Q3

> [!INDICATION]
> Traduire « il existe une arête non couverte » en une propriété du complément de l’ensemble choisi.

#### Solution

**I.3.** Une arête échappe à $X$ exactement quand ses deux extrémités sont dans $V(G)\setminus X$. Ainsi **les couvertures sont les complémentaires des indépendants**. La complémentation change une taille $s$ en $n-s$ et échange minimum et maximum.

$$
\boxed{\tau(G)=n-\alpha(G)}
$$

On peut aussi contrôler le sens des bornes. Si $I$ est un indépendant maximum, son complément fournit une couverture de taille $n-\alpha(G)$. Si $C$ est une couverture minimum, son complément a au plus $\alpha(G)$ sommets. On retrouve les deux inégalités recherchées.

### Q4

> [!INDICATION]
> Fixer simultanément une couverture et un couplage quelconques. À chaque arête du second, associer un élément de la première.

#### Solution

**I.4.** Pour chaque arête d’un couplage, choisissons une extrémité dans une couverture donnée. Les extrémités ainsi choisies sont distinctes puisque les arêtes du couplage sont disjointes. En prenant un couplage maximum et une couverture minimum, il vient

$$
\boxed{\tau(G)\ge \mu(G)}
$$

> [!PIEGE]
> L’égalité n’est pas générale. Dans un triangle, les arêtes se rencontrent deux à deux, ce qui limite le couplage à une arête. Couvrir le triangle demande deux sommets.

### Q5

> [!INDICATION]
> Reconnaître le nombre de sous-ensembles de sommets dans la borne annoncée. Comment tester l’un d’eux sans construire de sous-graphe ?

#### Solution

**I.5.** Énumérer les $2^n$ vecteurs binaires de longueur $n$. Pour chacun, examiner le triangle supérieur de la matrice d’adjacence. Rejeter le vecteur dès qu’une arête a ses deux bits à zéro. Parmi les vecteurs acceptés, conserver celui qui contient le moins de bits à 1, puis **renvoyer l’ensemble des sommets correspondant à ces bits**.

Tous les ensembles sont testés et au moins l’ensemble de tous les sommets est accepté. Le test coûte $O(n^2)$ par vecteur. La génération du vecteur, le décompte des bits à 1 et la copie éventuelle coûtent $O(n)$.

$$
\boxed{T(n)=O(2^n n^2)}
$$

**Détail du test.** Pour une case non nulle de coordonnées $(i,j)$, on lit directement les deux bits de rangs $i$ et $j$. Avec une liste non indexée des sommets choisis, une recherche séquentielle de chaque extrémité pourrait introduire un facteur $n$ supplémentaire. Garder le vecteur gagnant permet aussi de restituer la couverture demandée.

## Partie II

On peut exploiter l’absence de cycle de deux façons. On peut traiter une feuille, puis reprendre sur les composantes restantes. On peut aussi enraciner l’arbre et faire remonter les résultats des enfants vers leur parent.

**Rappel de cours.** Un arbre non vide à $n$ sommets possède $n-1$ arêtes. La somme de ses degrés vaut donc $2(n-1)$, car chaque arête contribue à ses deux extrémités. Cette somme permet de borner le coût cumulé des parcours, même si un sommet particulier a beaucoup de voisins.

On suppose qu’on peut énumérer les éléments de chaque ensemble `T[v]` en temps proportionnel à leur nombre, à un coût fixe près. Pour cela, on peut chaîner les entrées d’une structure d’ensemble à accès constant. Chaque entrée donne directement accès à son maillon dans une liste doublement chaînée, ce qui permet de le retirer en temps constant. La partie II est la seule où l’on travaille directement sur ce tableau de voisinages.

### Q6

> [!INDICATION]
> Partir d’une solution de taille minimum et examiner les sommets qu’elle prend sur l’arête de la feuille.

> [!INDICATION]
> Si un échange est nécessaire, dresser la liste des arêtes qui risquent de perdre leur unique extrémité sélectionnée.

#### Solution

**II.1.** Soit $C$ une couverture minimum. Si elle contient $u$, elle omet $v$, car on pourrait sinon retirer cette feuille sans découvrir d’arête. Si elle omet $u$, elle contient $v$ pour couvrir $uv$. Remplaçons alors $v$ par $u$. La seule arête incidente à $v$ reste couverte et le cardinal est inchangé. **Il existe donc un optimum contenant le voisin de la feuille et omettant la feuille.**

> [!METHODE]
> Cet argument est un **échange**. Il suffit de transformer une solution optimale en une autre qui respecte le choix souhaité, sans augmenter sa taille. Dans l’arbre à une arête, les deux extrémités sont interchangeables. L’énoncé demande bien l’existence d’un optimum ayant la propriété.

### Q7

> [!INDICATION]
> Après le choix indiqué par II.1, supprimer exactement les arêtes déjà couvertes. Quelle est la structure du graphe restant ?

> [!INDICATION]
> Utiliser une file pour retrouver une feuille sans rechercher à chaque tour le minimum des degrés. Tester à nouveau le degré d’un sommet à sa sortie de la file.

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

**Exécution sur l’arbre de l’énoncé.** Les voisins de 1 sont 2 et 3. Ceux de 3 sont 1, 4 et 5. En initialisant la file par ordre croissant, on obtient le déroulement suivant.

| Sommet défilé | Action | Arêtes restantes |
| --- | --- | --- |
| 2 | Choisir 1 et supprimer ses deux arêtes | $\{3,4\}$ et $\{3,5\}$ |
| 4 | Choisir 3 et supprimer ses deux arêtes | Aucune |
| 5 | Ignorer le sommet désormais isolé | Aucune |

La sortie est $\{1,3\}$. Les arêtes disjointes $\{1,2\}$ et $\{3,4\}$ en certifient indépendamment l’optimalité.

> [!PIEGE]
> Supprimer toutes les arêtes d’un sommet peut déconnecter l’arbre. La file doit rester commune à toute la forêt. La copie locale de la liste des voisins évite également de modifier un ensemble pendant son parcours.

### Q8

> [!INDICATION]
> Couper mentalement l’arête qui relie un sommet à son parent. Quelle information sur le sommet suffit pour combiner son sous-arbre avec le reste ?

> [!INDICATION]
> Pour chaque état du parent, déterminer les états autorisés pour chaque enfant. Les valeurs des enfants doivent être disponibles au moment d’effectuer les additions.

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

**Vérification de la récurrence.** Pour un sommet sans enfant, les deux sommes sont vides. Le prendre coûte une unité et l’omettre ne coûte rien. Reprenons l’arbre du sujet avec 1 pour racine.

| Sommet | Enfants | $D_{\in}$ | $D_{\notin}$ | $D$ |
| --- | --- | --- | --- | --- |
| 2, 4 ou 5 | Aucun | 1 | 0 | 0 |
| 3 | 4 et 5 | 1 | 2 | 1 |
| 1 | 2 et 3 | 2 | 2 | 2 |

À la racine les deux états sont optimaux. Prendre 1 permet de choisir 3 seul dans son sous-arbre. Omettre 1 oblige à choisir 2 et 3. On voit ainsi comment deux couvertures différentes peuvent avoir le même coût.

> [!METHODE]
> Dans un parcours postfixe, les appels sur les enfants se terminent avant le calcul de la valeur définitive du parent. Le paramètre `parent` suffit à empêcher un retour en arrière puisque le graphe est un arbre.

## Partie III

Les deux premières stratégies choisissent un sommet à chaque tour. La troisième commence par choisir une arête. Il faut d’abord justifier la couverture, puis évaluer sa taille.

**Rappel de cours.** Pour une minimisation, une garantie de facteur $c$ doit valoir sur tout graphe et pour tout choix autorisé. Ici $\mathrm{OPT}(G)=\tau(G)$ et $\mathrm{ALG}(G)$ désigne la plus grande taille que puisse renvoyer l’algorithme. Une seule exécution qui dépasse la borne suffit donc à réfuter une garantie. Pour la démontrer, il faut contrôler toutes les exécutions. Quand le graphe est sans arête, on emploie $\mathrm{ALG}(G)\le c\,\mathrm{OPT}(G)$ pour éviter un quotient indéfini. Les trois algorithmes renvoient alors l’ensemble vide.

### Q9

> [!INDICATION]
> Suivre une arête fixée du graphe initial jusqu’à la première itération où elle disparaît.

#### Solution

**III.1.** Chaque itération supprime un sommet et au moins une arête. Toute arête qui disparaît est incidente au sommet ajouté à $S$. Il ne reste aucune arête à l’arrêt, donc **Heuristique couvre toutes les arêtes initiales**.

On peut écrire un invariant après chaque tour. Le graphe courant est celui qu’induisent les sommets qui n’ont pas encore été choisis, et chaque arête absente du graphe courant a une extrémité dans $S$. Cette formulation vaudra aussi quand on choisira deux sommets à la fois.

### Q10

> [!INDICATION]
> Chercher une famille dont une couverture ne demande qu’un sommet, puis éviter ce sommet aussi longtemps que le permet la ligne 3.

#### Solution

**III.2.** Dans l’étoile $K_{1,n-1}$, le centre couvre à lui seul toutes les arêtes et il en existe au moins une. Heuristique peut choisir successivement les $n-1$ feuilles, chacune étant encore de degré un au moment de son choix. La dernière suppression laisse le centre isolé. Aucune exécution ne peut choisir le dernier sommet restant.

$$
\boxed{\frac{\mathrm{Heuristique}(G)}{\mathrm{OPT}(G)}=n-1}
$$

> [!PIEGE]
> Sur une étoile, choisir immédiatement le centre produit également une exécution autorisée. Son existence ne réfute pas le contre-exemple. Le sujet retient celle qui rend l’ensemble le plus grand.

### Q11

> [!INDICATION]
> Calculer les effectifs des quatre classes de la seconde part. Les voisinages doivent être disjoints à l’intérieur d’une même classe.

> [!INDICATION]
> Essayer de départager les sommets de degré maximum toujours en faveur de la même part. Pour vérifier le pire cas, suivre chaque sommet de la première part et son voisin de degré un.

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

**Comment lire le dessin.** Les voisins de $q_1$ forment la première paire de sommets de $A_4$, ceux de $q_2$ la seconde. Le sommet $r$ est relié aux trois premiers, et $s$ aux quatre. On peut vérifier l’ordre de choix annoncé en conservant les degrés du côté $A_4$.

| Avant le choix de | Degrés de $a_1,a_2,a_3,a_4$ | Degré du sommet choisi |
| --- | --- | --- |
| $s$ | $(4,4,4,3)$ | 4 |
| $r$ | $(3,3,3,2)$ | 3 |
| $q_1$ | $(2,2,2,2)$ | 2 |
| $q_2$ | $(1,1,2,2)$ | 2 |
| $p_1$ | $(1,1,1,1)$ | 1 |

À la dernière ligne, il reste quatre arêtes disjointes. Une fois une de ces arêtes supprimée, chacune des autres est encore disponible.

### Q12

> [!INDICATION]
> Reprendre le déroulement de III.3 en traitant les classes l’une après l’autre. À chaque instant, borner les degrés sur le côté opposé.

> [!INDICATION]
> Pour comparer le nombre total de choix à la taille de la première part, minorer les parties entières et identifier une somme connue.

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

**Pourquoi le rapport diverge-t-il ?** Pour $n=2^m$, regroupons les termes de la somme harmonique par paquets d’indices allant de $2^{i-1}+1$ à $2^i$. Chacun des $2^{i-1}$ termes du paquet vaut au moins $1/2^i$. Chaque paquet apporte donc au moins une demi-unité.

$$
H_{2^m}\ge 1+\frac m2
$$

Même après la perte due aux parties entières, le rapport dépasse toute constante prescrite.

> [!METHODE]
> Vérifier la légalité du choix au **moment où il est fait**. Le degré d’un sommet de la première part diminue au fur et à mesure des suppressions. Celui d’un sommet restant de l’autre part ne change pas pendant l’exécution construite.

### Q13

> [!INDICATION]
> Identifier le sous-graphe restant au moment de la sortie de la boucle. Reprendre l’équivalence entre ensembles utilisée dans la preuve de I.3.

#### Solution

**III.5.** Chaque tour supprime deux sommets, donc la boucle termine. Le graphe final d’Approx est le sous-graphe induit par $V(G)\setminus S$. Il est sans arête. Le complément de $S$ est donc indépendant dans le graphe initial. Par la caractérisation établie en I.3, **$S$ est couvrant**.

> [!PIEGE]
> L’égalité numérique entre $\tau(G)$ et $n-\alpha(G)$ ne certifie pas qu’un ensemble particulier couvre le graphe. C’est la correspondance par complémentation démontrée en I.3 qui sert ici.

### Q14

> [!INDICATION]
> Conserver sur le papier la liste des arêtes choisies. Pourquoi deux d’entre elles ne peuvent-elles pas partager un sommet ?

#### Solution

**III.6.** Les arêtes choisies constituent un couplage $M$ puisque leurs deux extrémités disparaissent à chaque étape. D’après I.4, toute couverture a au moins $|M|$ sommets. Pour chaque exécution,

$$
\begin{aligned}
|S|&=2|M|\\
&\le 2\tau(G)
\end{aligned}
$$

**Approx est une 2-approximation.**

**Rappel de cours.** Un couplage est *maximal* si aucune arête ne peut y être ajoutée, et *maximum* si son cardinal est le plus grand possible. Sur $P_4$, choisir l’arête centrale produit un couplage maximal d’une arête, alors que les deux arêtes extrêmes forment un couplage de taille deux. La preuve utilise seulement le fait que les arêtes choisies sont disjointes.

### Q15

> [!INDICATION]
> Chercher une petite composante où l’algorithme choisit plus de sommets que nécessaire, puis la reproduire sans ajouter de liaison entre les copies.

#### Solution

**III.7.** Pour tout $m\ge 1$, prenons la réunion disjointe de $m$ arêtes. Une extrémité par arête est nécessaire et suffisante. Approx prend les deux extrémités de chacune, quel que soit l’ordre. **Le rapport vaut exactement deux** sur cette famille infinie, ce qui exclut tout $c<2$.

La même famille permet de comprendre où la borne de III.6 est atteinte. Le couplage choisi est déjà aussi grand qu’une couverture minimum, et aucune extrémité ajoutée par l’algorithme ne sert à couvrir une deuxième arête.

## Partie IV

On note $R(G,k)$ la réponse à la question « $\tau(G)\le k$ ? ». Le paramètre $k$ est le nombre de sommets qu’on peut encore prendre. Une valeur négative donne immédiatement NON. On analyse les temps en fonction du budget initial non négatif et du nombre initial $n$ de sommets.

**Rappel de cours.** Un temps de la forme $f(k)n^c$ avec $c$ constant, indépendant de $k$, donne un algorithme dit FPT, ou tractable à paramètre fixé. Un arbre d’appels permet de séparer le coût du travail local et le nombre de fois qu’il est effectué. Ici chaque sous-graphe est donné par sa matrice d’adjacence, sauf lorsqu’on vient d’en extraire les voisinages.

### Q16

> [!INDICATION]
> Se demander si une couverture trop petite peut toujours être agrandie. Chercher alors un seul cardinal à tester.

#### Solution

**IV.1.** Pour $k\ge n$, répondre OUI. Sinon, une couverture d’au plus $k$ sommets peut être complétée jusqu’à exactement $k$ sommets. Énumérer donc tous les sous-ensembles de taille $k$ et tester chacun au moyen de la matrice comme en I.5. Répondre OUI au premier succès, NON après épuisement.

On peut parcourir les $n^k$ suites de $k$ indices et ne tester que les suites strictement croissantes. Le cas $k=0$ donne une unique suite vide. La génération et le test coûtent au plus $O(n^2)$ par suite.

$$
\boxed{T(n,k)=O(n^{k+2})}
$$

> [!METHODE]
> L’exposant $k+2$ vient de deux opérations différentes. Le choix des indices demande jusqu’à $n^k$ essais, puis chaque essai peut lire la matrice entière. Le temps est polynomial pour chaque valeur fixée de $k$, mais le degré du polynôme dépend du paramètre.

### Q17

> [!INDICATION]
> Fixer une arête et distinguer les extrémités qu’une solution utilise. Pour la réciproque, reconstruire une couverture du graphe de départ.

#### Solution

**IV.2.** Toute couverture contient au moins une extrémité $w$ de l’arête $uv$. Si elle respecte le budget $k$, on obtient en retirant $w$ un ensemble de taille au plus $k-1$. L’ensemble restant couvre $G-\{w\}$. Inversement, ajouter $w$ à une telle couverture rétablit la couverture de toutes les arêtes supprimées. D’où

$$
\boxed{R(G,k)\iff R(G-\{u\},k-1)\lor R(G-\{v\},k-1)}
$$

**Vérification du « ou ».** Une même couverture peut prendre les deux extrémités. La preuve demande seulement qu’au moins une des possibilités fonctionne. Elle autorise donc que les deux appels récursifs réussissent.

### Q18

> [!INDICATION]
> Transformer le « ou » de IV.2 en appels récursifs. Distinguer un graphe sans arête d’un budget épuisé.

> [!INDICATION]
> Évaluer séparément la hauteur de l’arbre des appels et le temps que prend la recherche d’une arête.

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

**Contrôle des coûts.** Les effectifs des niveaux sont majorés successivement par $1,2,4,\ldots,2^k$. Leur somme explique pourquoi on ne multiplie pas une nouvelle fois le nombre de feuilles par la profondeur. Quant à la matrice, mettre à zéro une ligne et une colonne coûte $O(n)$, mais chercher une arête peut déjà demander un balayage complet.

> [!PIEGE]
> Chacun des deux appels doit partir du même graphe parent. Avec une modification sur place, il faut rétablir les arêtes supprimées par le premier essai avant de commencer le second. Une copie indépendante pour chaque essai respecte la borne annoncée.

### Q19

> [!INDICATION]
> Suivre les arêtes d’une composante sans revenir en arrière, d’abord à partir d’un sommet de degré un, puis en son absence.

> [!INDICATION]
> Utiliser les formules de I.2 composante par composante. Distinguer le coût du parcours de celui de l’accès aux voisins.

> [!INDICATION]
> Pour tester la borne demandée, examiner ce qui peut changer si l’on modifie deux cases symétriques que l’algorithme n’a jamais lues.

#### Solution

**IV.4.** Les composantes connexes sont **des chemins, sommets isolés compris, ou des cycles**. En partant d’un sommet de degré un et en poursuivant sans rebrousser chemin, on ne peut ni bifurquer ni rejoindre un cycle, ce qui exigerait un troisième voisin. Le chemin s’arrête à une autre extrémité. Si tous les degrés valent deux, le parcours se referme sur son point de départ. Dans les deux cas, aucune arête ne peut sortir des sommets parcourus. Par connexité, la composante est épuisée.

Avec les listes de voisins, parcourir et marquer chaque composante. Compter ses $s$ sommets et tester si tous ses degrés valent deux. D’après I.2, ajouter $\lceil s/2\rceil$ dans ce cas, et $\lfloor s/2\rfloor$ sinon. Les minima s’additionnent, car les composantes sont disjointes et sans arêtes entre elles. Répondre OUI si la somme ne dépasse pas $k$. Il y a au plus $2n$ entrées de voisinage, d’où **$O(n)$ une fois les voisins accessibles**.

**Avec la seule matrice d’adjacence imposée, le temps linéaire est impossible en général.** Considérons un $P_3$ et $n-3$ isolés, avec $k=1$. La réponse est OUI. Si les deux cases d’une paire d’isolés restent non lues, on peut ajouter l’arête correspondante sans changer les observations. Le degré maximum reste deux mais la réponse devient NON. Il faut donc examiner au moins une case pour chacune des $\binom{n-3}{2}$ paires. Un balayage de la matrice suffit, d’où un temps optimal **$\Theta(n^2)$** dans ce modèle.

**Exemple de parcours.** Prenons un chemin sur cinq sommets, un cycle sur cinq autres et un sommet isolé. Les deux grandes composantes ont le même nombre de sommets, mais les degrés des extrémités du chemin les distinguent. Le chemin contribue pour deux, le cycle pour trois et l’isolé pour zéro. L’instance est donc positive dès que le budget atteint cinq.

> [!METHODE]
> Pour prouver une borne inférieure sur le temps de lecture, choisir d’abord une entrée sur laquelle les réponses aux lectures sont fixées. Construire ensuite une deuxième entrée qui donne exactement les mêmes réponses aux lectures effectuées, mais exige la décision opposée. Ce raisonnement laisse l’algorithme libre de l’ordre dans lequel il inspecte les cases.

### Q20

> [!INDICATION]
> Examiner les conséquences du refus d’un sommet sur toutes ses arêtes incidentes à la fois.

> [!INDICATION]
> Distinguer le nombre de sommets qui disparaissent de l’instance et celui des sommets que l’on met dans la couverture.

#### Solution

**IV.5.** Soit $v$ de degré au moins trois. Notons $N[v]=N(v)\cup\{v\}$ son voisinage fermé. Si la couverture contient $v$, on peut le retirer en diminuant le budget d’une unité et en supprimant $v$ du graphe. Si elle omet $v$, chacune des arêtes incidentes impose son autre extrémité. En retirant ces $d(v)$ voisins de la couverture, on couvre encore $G-N[v]$.

Réciproquement, dans le premier cas on ajoute $v$ à la couverture résiduelle. Dans le second, on ajoute $N(v)$, ce qui couvre toute arête touchant un voisin ainsi que toute arête incidente à $v$. Ainsi

$$
\boxed{R(G,k)\iff R(G-\{v\},k-1)\lor R(G-N[v],k-d(v))}
$$

**Exemple.** Dans une étoile à trois feuilles, si l’on refuse le centre, ses trois feuilles sont nécessaires. Le sous-graphe restant ne contient plus aucun des quatre sommets. Le budget diminue pourtant de trois seulement. C’est la raison du voisinage fermé dans le graphe résiduel et du degré dans la soustraction au budget.

### Q21

> [!INDICATION]
> Choisir la règle de séparation en fonction du degré maximum. Pour les petits budgets, on dispose déjà d’un algorithme exact.

> [!INDICATION]
> Faire coïncider les cas d’arrêt avec les valeurs initiales de la suite fournie. Compter d’abord les feuilles puis en déduire le nombre de nœuds.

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

**Comment utiliser la récurrence donnée.** Pour un budget de trois, les deux fils ont des budgets d’au plus deux et zéro. Ils terminent tous deux sans nouveau branchement de `ParSommet`. Pour quatre, la première branche peut encore se diviser et la seconde est déjà terminale. Les deux premières bornes non triviales sont donc deux puis trois feuilles.

La transition utilise la croissance de $f$ parce que le degré peut être supérieur à trois. Pour les indices à partir de trois, la quantité ajoutée à la valeur précédente est positive. Pour relier le nombre de feuilles au nombre total de nœuds, si $I$ désigne le nombre de nœuds internes, on compte les arêtes de l’arbre de deux manières.

$$
2I=I+L-1
$$

> [!PIEGE]
> La suite fournie majore ici le nombre de feuilles. Chaque appel interne effectue aussi un travail. Le comptage des nœuds garantit que ce travail conserve le même facteur exponentiel.

## Partie V

**Rappel de la définition.** Un noyau est une instance $(G',k')$ calculée en temps polynomial en $n$. Elle doit donner la même réponse que l’instance initiale et le budget ne peut pas augmenter. La définition de ce sujet ne garantit la borne de taille $f(k)$ sur le nombre de sommets de sortie que lorsque la réponse est OUI.

Deux preuves distinctes seront utiles. L’équivalence se vérifie à chaque suppression. La petite taille exige d’exploiter le fait que toutes les suppressions possibles ont été effectuées.

### Q22

> [!INDICATION]
> Repérer à quelles instances la borne de taille s’applique. Que déduire quand la sortie de la réduction dépasse le seuil ?

> [!INDICATION]
> Une fois le nombre de sommets contrôlé, reprendre l’énumération de IV.1 avec le nouveau budget.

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

**Pourquoi la taille d’une sortie négative importe.** Une instance négative peut rester très grande après la réduction. L’équivalence des réponses, à elle seule, ne donne donc aucune borne sur le temps d’une recherche exhaustive lancée sans contrôle. Le test préalable est ce qui permet de remplacer le nombre de sommets par $f(k)$ dans le coût.

**Portée de la preuve.** Pour les deux fonctions de taille qui seront construites dans ce sujet, on calcule le seuil directement. L’argument général du second paragraphe traite aussi la définition abstraite qui suppose seulement $f$ croissante. L’inégalité utilisée s’obtient en développant le carré de $2^k-n^2$, qui est positif ou nul.

### Q23

> [!INDICATION]
> Comparer les ensembles d’arêtes avant et après suppression. Traiter les deux sens de l’équivalence.

#### Solution

**V.2.** Supprimer un sommet isolé ne change aucune arête. Une couverture du graphe réduit couvre encore le graphe initial, et on peut ôter l’isolé de toute couverture initiale sans découvrir d’arête. Les minima sont égaux, d’où

$$
\boxed{R(G,k)\iff R(G-\{v\},k)}
$$

Un graphe composé uniquement d’isolés se réduit donc au graphe vide. Cette règle jouera un rôle dans le décompte de V.5. Sans elle, un graphe sans arête pourrait avoir autant de sommets que l’on veut, même avec un budget nul.

### Q24

> [!INDICATION]
> Supposer qu’une solution respecte le budget mais omet le sommet indiqué. Compter alors les sommets qu’elle doit contenir.

#### Solution

**V.3.** Une couverture omettant $v$ contient tous ses voisins. Pour $d(v)\ge k+1$, elle excède le budget. Toute solution de taille au plus $k$ contient donc $v$ et sa restriction couvre le graphe réduit avec au plus $k-1$ sommets. Dans l’autre sens, réintroduire $v$ couvre toutes les arêtes supprimées.

$$
\boxed{R(G,k)\iff R(G-\{v\},k-1)}
$$

> [!PIEGE]
> Le seuil est strict. Dans une étoile à $k$ feuilles, prendre toutes les feuilles permet encore d’omettre le centre avec un budget $k$. Dès qu’il y a une feuille de plus, cet argument ne fonctionne plus.

### Q25

> [!INDICATION]
> Décider quelles informations conserver entre deux suppressions pour ne pas recalculer tous les degrés.

> [!INDICATION]
> Après la suppression d’un sommet, quelle partie de la matrice suffit pour actualiser ces informations ?

#### Solution

**V.4.** Calculer les degrés par sommation des lignes de la matrice et marquer tous les sommets actifs. À chaque tour, parcourir le tableau des degrés des sommets actifs pour trouver une règle applicable avec le budget courant. Désactiver le sommet supprimé, parcourir sa ligne pour diminuer les degrés de ses voisins actifs et ajuster le budget selon la règle.

L’initialisation et la construction de la matrice finale coûtent chacune $O(n^2)$. On effectue au plus $n$ suppressions de coût $O(n)$ et un dernier test. Pour cette implantation qui lit toute la matrice initiale,

$$
\boxed{T(n)=\Theta(n^2)}
$$

**Pourquoi réexaminer les degrés après une suppression ?** Prenons deux étoiles disjointes à trois et deux feuilles avec un budget de deux. La première impose son centre. Après sa suppression, le budget vaut un. Le centre de la seconde étoile a toujours son degré initial, mais il devient à son tour obligatoire.

Recalculer toutes les sommes de lignes à chaque tour donnerait une borne en $O(n^3)$. Le tableau des degrés permet de n’actualiser que les voisins du sommet retiré, tout en comparant l’ensemble des degrés au nouveau seuil.

### Q26

> [!INDICATION]
> Traduire l’impossibilité d’appliquer chacune des deux règles. Supposer ensuite qu’une petite couverture existe.

> [!INDICATION]
> Sommer les degrés sur cette couverture. Pour contrôler les autres sommets, chercher une arête par laquelle chacun se rattache à la couverture.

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

> [!METHODE]
> Le sens de la première inégalité dépend du nombre de fois que chaque arête est vue. Une arête interne à $C$ est comptée deux fois et une arête qui sort de $C$ une seule fois. Aucune n’est oubliée. Diviser systématiquement la somme par deux ne donnerait que la moitié de la contribution de chaque arête sortante.

### Q27

> [!INDICATION]
> Reprendre une à une les trois conditions définissant un noyau. Distinguer le paramètre de départ du budget résiduel.

#### Solution

**V.6.** Renvoyer le couple obtenu après épuisement des deux règles. Par V.2 et V.3, la réponse est préservée à chaque étape et le budget ne croît jamais. Le calcul est polynomial par V.4. Si l’entrée est positive, la sortie l’est aussi, donc son budget est non négatif et V.5 donne

$$
\begin{aligned}
|V(G')|&\le (k')^2+k'\\
&\le k^2+k
\end{aligned}
$$

Les trois conditions sont satisfaites. **On obtient un noyau de taille $k^2+k$.**

**Contrôle de la borne.** Pour $k\ge 1$, la réunion de $k$ étoiles disjointes ayant chacune $k$ feuilles vérifie les conditions d’arrêt dès le départ. Les centres forment une couverture de taille $k$. Il y a $k^2$ feuilles et $k$ centres. Avec ces deux seules règles, l’estimation du nombre de sommets est donc atteinte.

## Partie VI

Chaque variable indique d’abord si un sommet est choisi. Le problème entier cherche à minimiser la somme des variables binaires. Une contrainte par arête oblige à choisir au moins une de ses extrémités.

**Rappel de cours.** Relâcher les contraintes d’un problème de minimisation élargit le domaine admissible. Le minimum diminue ou reste inchangé. Ici on remplace les valeurs binaires par l’intervalle $[0,1]$. On obtient un minorant de l’optimum entier. Pour produire une couverture entière, il restera à vérifier que les contraintes survivent à l’arrondi.

### Q28

> [!INDICATION]
> Suivre le contour du dessin, puis vérifier s’il reste une arête intérieure. Ajouter le domaine des variables.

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

**Lecture du système.** Sur l’arête $ab$, on peut retenir une seule extrémité avec les couples $(1,0)$ ou $(0,1)$. La contrainte autorise aussi le couple $(1,1)$. Le domaine binaire restitue l’appartenance à un ensemble et la somme des variables en donne le cardinal.

### Q29

> [!INDICATION]
> Fixer l’ordre des arêtes avant de calculer les sommes. Pour les vecteurs binaires, observer les sommets qui portent un zéro.

#### Solution

**VI.2.** Les coordonnées sont dans $[0,1]$ pour les quatre vecteurs. Testons les six arêtes dans l’ordre de VI.1.

| Vecteur | Sommes sur les six arêtes | Conclusion |
| --- | --- | --- |
| $(1/2,1/2,1/2,1/2,1/2)$ | $(1,1,1,1,1,1)$ | **Oui**, taille $5/2$ |
| $(1/3,1/3,2/3,2/3,1/3)$ | $(2/3,1,4/3,1,2/3,1)$ | **Non**, défaut sur $ab$ et $ea$ |
| $(1,1,0,1,0)$ | $(2,1,1,1,1,0)$ | **Non**, défaut sur $ce$ |
| $(1,0,1,1,0)$ | $(1,1,2,1,1,1)$ | **Oui**, taille $3$ |

> [!PIEGE]
> Les troisième et quatrième vecteurs ont la même somme de coordonnées. Seul le quatrième couvre le graphe. Dans le troisième, les deux zéros se trouvent précisément aux extrémités de l’arête intérieure du dessin.

### Q30

> [!INDICATION]
> Chercher une solution constante qui fonctionne sans même connaître les arêtes.

> [!INDICATION]
> Pour l’écart, reprendre une famille de I.2 sur laquelle presque tous les sommets doivent appartenir à une couverture entière.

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

**Contrôle facultatif.** Pour $n\ge 2$, on peut déterminer la valeur fractionnaire exacte sur le graphe complet. En additionnant toutes les contraintes, chaque variable apparaît $n-1$ fois, une fois par voisin.

$$
(n-1)\sum_{v\in V(K_n)}x_v\ge \frac{n(n-1)}2
$$

La solution constante atteint ce minorant après division par $n-1$. Ce calcul confirme la taille de l’écart, mais la seule majoration du minimum fractionnaire suffisait pour répondre.

### Q31

> [!INDICATION]
> Fixer un sommet de la première classe et isoler le poids d’un de ses voisins dans la contrainte de l’arête.

#### Solution

**VI.4.** On classe les coordonnées de l’optimum fractionnaire $x$ par rapport au seuil $1/2$. Les ensembles $V_0$, $V_{1/2}$ et $V_1$ regroupent respectivement les sommets de valeur inférieure, égale et supérieure à ce seuil, les deux inégalités étant strictes. Si $u$ est dans $V_0$, chaque voisin $v$ vérifie

$$
\begin{aligned}
x_v&\ge 1-x_u\\
&>1/2
\end{aligned}
$$

Ainsi **$V_0$ est indépendant et aucune arête ne le relie à $V_{1/2}$**.

> [!PIEGE]
> Les indices 0 et 1 désignent les deux côtés du seuil. Une coordonnée de valeur $1/4$ appartient à la classe basse, bien qu’elle soit strictement positive. De même, une coordonnée de valeur $3/4$ appartient à la classe haute.

### Q32

> [!INDICATION]
> Identifier le complément de l’ensemble proposé. Ensuite, minorer dans la somme des poids la contribution des sommets retenus.

> [!INDICATION]
> Pour la comparaison finale, rappeler le sens de l’inégalité entre optimum relâché et optimum entier.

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

**Exemple sur une arête isolée.** Le vecteur $(1/2,1/2)$ est optimal pour la relaxation, car la contrainte impose une somme au moins égale à 1. L’arrondi conserve les deux sommets, alors qu’un seul suffit. Exclure les sommets exactement au seuil laisserait l’arête sans couverture. L’exemple explique à la fois le choix de l’inégalité large et la possibilité d’atteindre le facteur deux.

### Q33

> [!INDICATION]
> Séparer les arêtes rencontrant la classe supérieure et celles qui l’évitent. Où peuvent se trouver les deux extrémités des secondes ?

#### Solution

**VI.6.** Soit $S^*$ une couverture minimum et posons

$$
S=(V_{1/2}\cap S^*)\cup V_1
$$

Toute arête touchant $V_1$ est couverte par $S$. D’après VI.4, toute autre arête a ses deux extrémités dans $V_{1/2}$. L’une au moins appartient à $S^*$, donc à $S$. Ainsi **$S$ est couvrant**.

**Rôle de la couverture de départ.** À ce stade, on a seulement construit une couverture. Pour en connaître la taille, il faut comparer les sommets de la classe basse que l’on retire à ceux de la classe haute que l’on ajoute. L’optimum entier de départ sert à cette démonstration. L’algorithme qui calculera le noyau n’aura pas à le connaître.

### Q34

> [!INDICATION]
> Commencer par justifier que le pas choisi respecte l’intervalle des valeurs autorisées pour chaque sommet.

> [!INDICATION]
> Ne reprendre le test d’une arête que si la valeur d’une de ses extrémités diminue. Utiliser alors la couverture entière de départ pour localiser l’autre extrémité.

> [!INDICATION]
> Pour cette autre extrémité, séparer le cas où sa valeur initiale est sous le seuil et celui où elle l’atteint ou le dépasse.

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

**Calcul sur une arête.** Considérons les poids $(3/4,1/4)$ sur les sommets $u,v$ d’une unique arête. La somme des deux poids vaut 1, le minimum permis par la contrainte. Prenons pour couverture entière minimum le seul sommet $v$. Le poids de $u$ baisse et celui de $v$ augmente. Les deux distances au seuil valent $1/4$, si bien que les deux nouveaux poids valent $1/2$. La somme sur l’arête est préservée.

> [!METHODE]
> Une contrainte d’arête peut échouer seulement si un poids diminue. Concentrer la preuve sur ces arêtes évite de dresser une liste de toutes les paires de classes. Contrôler séparément les bornes individuelles empêche d’oublier une partie du système.

### Q35

> [!INDICATION]
> Écrire la variation de l’objectif fractionnaire en comptant les sommets de chaque groupe modifié, puis exploiter l’optimalité initiale.

> [!INDICATION]
> Comparer ces mêmes effectifs au nombre de sommets perdus et gagnés par la couverture entière. Vérifier si l’on peut diviser par le pas.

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

**Lecture du signe.** Si l’on ajoutait plus de sommets à la couverture entière qu’on n’en retire, la baisse totale sur $A$ serait plus forte que la hausse totale sur $B$. Dès que le pas est positif, on obtiendrait un vecteur admissible de somme strictement inférieure à l’optimum fractionnaire. C’est impossible.

> [!PIEGE]
> On a démontré qu’**il existe** une couverture minimum compatible avec les deux classes strictes. Sur l’arête de l’exemple précédent, chacun des deux sommets peut à lui seul former une couverture minimum. Un seul de ces choix respecte la classe haute du vecteur de départ.

### Q36

> [!INDICATION]
> Relier chaque motif de rejet à un minorant de la taille d’une couverture entière. Quelle contribution provient des sommets exactement au seuil ?

#### Solution

**VI.9.** En cas de rejet à la ligne 3, le minimum fractionnaire dépasse $k$. Or le minimum entier lui est supérieur ou égal. Si la condition de la ligne 4 est satisfaite, la seule contribution des sommets de valeur $1/2$ donne

$$
\begin{aligned}
\tau_f(G)&\ge \frac{|V_{1/2}|}{2}\\
&> k
\end{aligned}
$$

**Les deux tests impliquent $\tau(G)>k$.** La ligne 4 est redondante. Si sa condition est vraie, la ligne 3 a déjà provoqué le rejet.

À l’égalité $|V_{1/2}|=2k$, la contribution de cette classe vaut exactement le budget. Cela ne suffit donc pas à rejeter.

### Q37

> [!INDICATION]
> Choisir avec soin l’optimum entier de départ pour le restreindre au graphe résiduel.

> [!INDICATION]
> Dans l’autre sens, compléter une couverture quelconque du résidu. Identifier les arêtes qui n’y apparaissent plus.

> [!INDICATION]
> Séparer la fabrication de l’instance de la résolution de cette instance. Reprendre la définition précise de la partie V.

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

**Exemple de réduction complète.** Prenons la réunion disjointe d’une étoile à trois feuilles et d’un triangle. Un optimum fractionnaire attribue 1 au centre, 0 aux feuilles et un demi à chaque sommet du triangle. Une seule arête de l’étoile impose déjà une somme d’au moins 1 sur cette composante. Additionner les trois contraintes du triangle impose une somme d’au moins $3/2$ sur ce triangle.

Pour $k=3$, aucune des deux conditions de rejet n’est satisfaite. Le centre est ajouté à la couverture et les trois feuilles disparaissent avec lui. On obtient le triangle seul, avec un budget de deux. Le calcul de I.2 sur le triangle permet alors de conclure. Le graphe initial a bien une couverture minimum de taille trois.

> [!METHODE]
> Le prétraitement polynomial se termine quand le graphe réduit et son budget sont disponibles. Résoudre ensuite cette instance par force brute donne un algorithme de décision. Inclure l’énumération dans le coût du prétraitement ferait perdre la justification du temps polynomial.

## Bilan

**Trois questions à se poser en relisant une preuve.**

- **Qu’est-ce qui certifie l’optimalité ?** Un couplage donne une borne inférieure, comme en I.4. L’échange de II.1 conserve le cardinal. En VI.8, c’est l’impossibilité d’améliorer l’objectif fractionnaire qui permet de contrôler un échange entier.
- **Que mesure le coût ?** Dans l’arbre, il faut sommer les tailles des voisinages parcourus. Dans la récursion de IV.6, on compte les nœuds d’appels puis on tient compte du balayage de la matrice à chacun. Le choix de la représentation est décisif en IV.4.
- **Quelle réponse faut-il préserver ?** Les deux approximations autorisent jusqu’à deux fois la taille optimale. Les réductions des parties V et VI préservent exactement la réponse pour le budget donné. Sur une instance positive, elles laissent respectivement au plus $k^2+k$ et $2k$ sommets.

**Pour retravailler le sujet**, refaire d’abord II.2 et II.3 sur un chemin de cinq sommets en changeant la racine. Rejouer ensuite III.3 en modifiant les choix à égalité. Enfin, retrouver le signe de la variation de coût en VI.8 sans consulter la formule. Ces exercices permettent de revoir les parcours d’arbres, les preuves de bornes et le raisonnement par échange.

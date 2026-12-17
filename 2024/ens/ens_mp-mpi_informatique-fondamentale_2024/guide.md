# ENS MP-MPI — Informatique fondamentale 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/534b0ebdfd9c98efc7ef1aa379dee7271b216aef#diff-9cf5fd006da9f45aaec9483f7fd27dbee481e418348f9c07325966c3640ed6f3) |

## Présentation du sujet

L’épreuve dure quatre heures, sans calculatrice. Elle étudie un seul problème sous plusieurs angles. On veut choisir le moins de sommets possible parmi ceux d’un graphe, de façon que chaque arête ait au moins une extrémité choisie. Le sujet exploite le fait qu’une même difficulté peut être abordée par une preuve combinatoire, un parcours, une recherche récursive ou une relaxation linéaire.

- **Partie I, I.1 à I.5.** On calcule le minimum sur quatre familles de graphes et on le relie aux indépendants et aux couplages.
- **Partie II, II.1 à II.3.** La structure des arbres autorise deux méthodes exactes, l’une gloutonne par échange et l’autre par programmation dynamique.
- **Partie III, III.1 à III.7.** On construit des contre-exemples à deux heuristiques, puis on justifie une garantie multiplicative à l’aide d’un couplage.
- **Partie IV, IV.1 à IV.6.** On passe de l’énumération à des arbres de recherche dont la taille dépend du budget.
- **Partie V, V.1 à V.6.** Deux règles de suppression préservent la décision et bornent la taille de l’instance réduite lorsque la réponse est positive.
- **Partie VI, VI.1 à VI.10.** La relaxation fractionnaire sert à approcher le problème, puis à prouver que certains sommets peuvent être fixés dans un optimum entier.

Les calculs sur les familles de graphes, les équivalences de branchement et les premières questions de relaxation se traitent rapidement une fois les définitions posées. Gardez du temps pour II.2, où le choix de la structure de données fait partie de la preuve, et pour VI.7–VI.10, qui enchaînent admissibilité, optimalité et réduction. Les sections suivent l’ordre du sujet et chaque solution porte son repère d’origine. Essayez une question avant de découvrir son indication, puis reprenez la recherche avant de lire la solution.

## Partie I

Pour certifier un minimum, exhibez une solution et fournissez un argument qui interdit toute solution plus petite. Une couverture suffit à donner la borne supérieure. Un ensemble d’arêtes disjointes donne un certificat de borne inférieure, car une même extrémité ne peut servir à deux de ces arêtes. Un indépendant est un ensemble dont le sous-graphe induit ne contient aucune arête.

### Q1

> [!INDICATION]
> Repérez deux arêtes sans extrémité commune. Que peut retenir une couverture ou un indépendant sur chacune d’elles ?

> [!INDICATION]
> Cherchez des ensembles qui atteignent les bornes ainsi obtenues.

#### Solution

*I.1.* Les arêtes sont $ab$, $bc$, $bd$ et $cd$. La paire d’arêtes disjointes $\{ab,cd\}$ forme un couplage de taille maximale sur quatre sommets et impose au moins deux sommets dans toute couverture. L’ensemble $\{b,c\}$ couvre les quatre arêtes.

Un indépendant prend au plus un sommet dans chacune des paires $\{a,b\}$ et $\{c,d\}$. L’ensemble $\{a,c\}$ atteint cette borne.

$$
\boxed{\tau(G)=2}
$$

$$
\boxed{\alpha(G)=2}
$$

$$
\boxed{\mu(G)=2}
$$

### Q2

> [!INDICATION]
> Essayez de construire une couverture régulière dans un chemin et un cycle, puis examinez la fermeture du cycle.

> [!INDICATION]
> Pour une borne inférieure, comparez les arêtes disjointes disponibles ou le nombre d’arêtes qu’un sommet peut couvrir.

#### Solution

*I.2.* Dans $K_n$, omettre deux sommets laisse leur arête sans couverture. Omettre un seul sommet convient.

$$
\boxed{\tau(K_n)=n-1}
$$

Dans $P_n$, les sommets pairs couvrent toutes les arêtes. Les arêtes $\{1,2\},\{3,4\},\ldots$ sont disjointes et imposent autant de sommets distincts dans toute couverture.

$$
\boxed{\tau(P_n)=\left\lfloor\frac n2\right\rfloor}
$$

Pour $n\ge3$, le cycle a $n$ arêtes et chaque sommet en couvre au plus deux. Pour atteindre la borne, prendre les sommets pairs et, si $n$ est impair, ajouter $n$ pour couvrir $\{n,1\}$.

Pour $n=2$, l’ajout de l’arête des extrémités de $P_2$ laisse le graphe simple à une seule arête. La formule vaut donc pour tout cycle défini dans le sujet, à partir de $n=2$.

$$
\boxed{\tau(C_n)=\left\lceil\frac n2\right\rceil}
$$

Dans $K_{a,b}$, la plus petite partie est une couverture. Associer chacun de ses sommets à un sommet distinct de l’autre partie donne autant d’arêtes disjointes.

$$
\boxed{\tau(K_{a,b})=\min(a,b)}
$$

> [!METHODE]
> Sur un chemin, les arêtes alternées fournissent une borne qui tient compte de l’arrondi. Sur un cycle impair, le comptage global des arêtes fournit une borne plus forte que le couplage. Le choix du certificat dépend donc de la structure que l’on veut exploiter.

### Q3

> [!INDICATION]
> Reformulez la propriété « toute arête touche $X$ » en parlant uniquement du complément de $X$.

#### Solution

*I.3.* Un ensemble $X$ couvre le graphe si et seulement si aucune arête n’a ses deux extrémités dans $V(G)\setminus X$, autrement dit si ce complémentaire est indépendant. Les deux tailles étant complémentaires, minimiser la première revient à maximiser la seconde.

$$
\boxed{\tau(G)=|V(G)|-\alpha(G)}
$$

### Q4

> [!INDICATION]
> Pour chaque arête d’un couplage, choisissez une extrémité dans une couverture quelconque. Comparez les sommets choisis.

#### Solution

*I.4.* Toute couverture doit rencontrer chaque arête d’un couplage. Les arêtes du couplage étant disjointes, chacune exige un sommet différent. En prenant un couplage maximum, on obtient

$$
\boxed{\tau(G)\ge\mu(G)}
$$

> [!PIEGE]
> Un couplage maximum a le plus grand cardinal possible. Un couplage maximal par inclusion bloque seulement l’ajout d’une nouvelle arête. La borne inférieure reste valable pour tout couplage, même si son cardinal est inférieur au maximum.

### Q5

> [!INDICATION]
> Décrivez un candidat par une décision binaire pour chaque sommet, puis évaluez le coût de sa vérification sur la matrice.

#### Solution

*I.5.* Énumérer les sous-ensembles de sommets en décidant pour chacun des $n$ sommets s’il appartient au candidat. Pour chaque candidat, marquer ses sommets et parcourir le triangle supérieur de la matrice pour vérifier que chaque arête possède une extrémité marquée. Conserver le plus petit candidat accepté. Tous les ensembles couvrants sont examinés, et $V(G)$ est un candidat accepté. Les $2^n$ candidats coûtent chacun $O(n^2)$ à préparer et à vérifier.

$$
\boxed{T(n)=O(2^n n^2)}
$$

> [!METHODE]
> Pour justifier la force brute, précisez à la fois pourquoi la liste des candidats contient un optimum et comment on reconnaît un candidat valide. La matrice teste chaque paire en temps constant, mais le nombre de paires à examiner est quadratique.

## Partie II

Dans un arbre enraciné, chaque sommet autre que la racine a un parent et les sous-arbres des enfants sont disjoints. Un parcours en profondeur peut calculer une information sur un sommet après avoir traité ses descendants. Dans une forêt, une composante qui possède une arête possède une feuille de degré un, comme le montre une extrémité d’un chemin de longueur maximale. Pour analyser un algorithme linéaire, comptez les entrées d’adjacence réellement visitées sur l’ensemble de l’exécution.

### Q6

> [!INDICATION]
> Partez d’une couverture minimum et examinez si elle contient le voisin de la feuille.

> [!INDICATION]
> Si vous échangez deux sommets, recensez les arêtes susceptibles de perdre leur couverture.

#### Solution

*II.1.* Soit $S$ une couverture minimum. Si $u$ appartient à $S$, alors $v$ en est absent, car on pourrait sinon retirer $v$ et l’arête $uv$ resterait couverte.

Si $u$ est absent de $S$, l’arête $uv$ impose $v\in S$.

Remplacer $v$ par $u$ conserve la taille et couvre encore cette arête, la seule incidente à $v$. **Il existe donc une couverture minimum contenant $u$ et omettant $v$.**

> [!METHODE]
> Une preuve par échange part d’un optimum arbitraire et le transforme pour qu’il soit compatible avec le choix de l’algorithme. L’argument doit contrôler les arêtes qui pourraient perdre leur unique extrémité choisie.

### Q7

> [!INDICATION]
> Après avoir choisi le voisin d’une feuille, déterminez quelles arêtes sont déjà couvertes et quelles informations locales changent.

> [!INDICATION]
> Quand un degré passe à un, mémorisez le sommet pour pouvoir le traiter sans rescanner tout l’arbre.

#### Solution

*II.2.* Pour les deux algorithmes, on suppose que la représentation fournie permet d’énumérer les éléments de $T[i]$ en $O(1+|T[i]|)$, par exemple grâce à une liste des voisins. Les quatre opérations en temps constant de l’énoncé ne garantissent pas ce parcours. Avec une simple table de présence et un compteur par sommet, tester toutes les paires pour construire les listes demanderait un temps quadratique.

On conserve des listes fixes $L$ des voisins initiaux et on utilise les ensembles $T$ pour maintenir les voisinages résiduels. Les sommets isolés restent dans le tableau.

```text
S ← ensemble vide
F ← file des sommets de degré résiduel 1
tant que F n’est pas vide
    v ← défiler F
    si taille(T[v]) = 1
        u ← l’unique élément de L[v] présent dans T[v]
        ajouter u à S
        pour chaque w dans L[u]
            si w appartient à T[u]
                retirer w de T[u]
                retirer u de T[w]
                si taille(T[w]) = 1
                    enfiler w dans F
renvoyer S
```

Le résidu est une forêt. Si $v$ est une feuille de degré un, II.1 s’applique dans sa composante et assure l’existence d’une couverture minimum du résidu contenant $u$. En retirer $u$ donne une couverture du nouveau résidu. Réciproquement, ajouter $u$ à toute couverture du nouveau résidu couvre les arêtes supprimées. Le minimum résiduel diminue donc d’exactement un à chaque ajout à $S$. La file contient tous les sommets de degré un, avec éventuellement des entrées devenues isolées. Lorsqu’elle se vide, le résidu est sans arête, car toute composante d’une forêt possédant une arête a une feuille de degré un. **L’ensemble renvoyé est une couverture minimum.**

L’initialisation parcourt $n$ sommets et $2(n-1)$ entrées d’adjacence. Les degrés décroissent, donc un sommet entre au plus une fois dans la file. On parcourt sa liste initiale au plus une fois pour identifier son voisin lorsqu’il est une feuille et au plus une fois lorsqu’on le choisit pour couvrir ses arêtes résiduelles. Chaque test d’appartenance et chaque mise à jour coûtent un temps constant. **Le temps total est $O(n)$.**

> [!PIEGE]
> Une entrée dans la file indique qu’un sommet a eu degré un. Il peut être isolé au moment où on le retire de la file, par exemple lorsque les deux extrémités d’une composante réduite à une arête y figuraient. D’où le test du degré courant.

### Q8

> [!INDICATION]
> Enracinez l’arbre et raisonnez sur la présence du sommet courant dans la couverture.

> [!INDICATION]
> Dans chaque cas, déterminez si l’arête vers un enfant est déjà couverte ou si elle impose un choix dans son sous-arbre.

#### Solution

*II.3.* Soit $r$ une racine et $F(v)$ l’ensemble des enfants de $v$. Inclure $v$ laisse le choix dans chaque sous-arbre enfant. Exclure $v$ impose d’inclure tous ses enfants. Les sous-arbres sont disjoints et leurs coûts s’additionnent.

$$
D_{\in}(v)=1+\sum_{w\in F(v)}D(w)
$$

$$
D_{\notin}(v)=\sum_{w\in F(v)}D_{\in}(w)
$$

$$
D(v)=\min\bigl(D_{\in}(v),D_{\notin}(v)\bigr)
$$

```text
procédure calculer(v, parent)
    avec ← 1
    sans ← 0
    pour chaque voisin w de v
        si w ≠ parent
            calculer(w, v)
            avec ← avec + D[w]
            sans ← sans + D_dedans[w]
    D_dedans[v] ← avec
    D_dehors[v] ← sans
    D[v] ← min(avec, sans)

choisir une racine r
calculer(r, aucun)
renvoyer D[r]
```

Chaque sommet reçoit un appel. Avec le coût d’énumération précisé en II.2, le travail hors appels récursifs est constant par sommet et par entrée d’adjacence. Il y a $2(n-1)$ entrées. **On obtient $\tau(T)=D(r)$ en temps $O(n)$.**

> [!METHODE]
> Les sommes sur les enfants portent sur des sous-arbres indépendants une fois le statut de leur parent fixé. Pour un sommet sans enfant, les sommes sont vides et le pseudo-code prend en charge le cas de base grâce à ses valeurs initiales.

## Partie III

Un algorithme d’approximation doit toujours produire une solution admissible. Pour réfuter un facteur constant, une famille d’instances et une exécution admissible par instance suffisent ici, puisque le sujet mesure le pire choix en cas d’égalité. Écrivez les garanties sous la forme multiplicative $|S|\le c\,\mathrm{OPT}(G)$ pour inclure naturellement le graphe sans arête, sur lequel la couverture renvoyée est vide.

### Q9

> [!INDICATION]
> Suivez une arête quelconque de l’entrée jusqu’à l’itération où elle disparaît.

#### Solution

*III.1.* À chaque itération, toute arête supprimée possède le sommet choisi pour extrémité. Comme le graphe résiduel ne contient plus d’arête à la fin, chaque arête initiale a ainsi rencontré un sommet de $S$. **L’ensemble $S$ est couvrant.**

### Q10

> [!INDICATION]
> Cherchez un graphe dont toutes les arêtes ont une extrémité commune et dont beaucoup d’autres sommets restent admissibles successivement.

#### Solution

*III.2.* Pour $n\ge2$, prendre l’étoile $K_{1,n-1}$. Le sommet de la première partie joue le rôle de centre, même pour $n=2$. Ce sommet suffit à couvrir le graphe et l’existence d’une arête impose au moins un sommet. On peut choisir successivement les $n-1$ sommets de l’autre partie, car chacun reste de degré un jusqu’à son choix.

$$
\boxed{\frac{\mathrm{Heuristique}(K_{1,n-1})}{\mathrm{OPT}(K_{1,n-1})}\ge n-1}
$$

### Q11

> [!INDICATION]
> Pour chaque classe, répartissez les voisins dans des groupes disjoints de la taille imposée.

#### Solution

*III.3.* Le dessin suivant donne une réalisation de $G_4$. Les occurrences d’un même sommet $a_i$ désignent le même sommet.

```text
Classe B^1                    Classe B^2

a1 --- b11                    a1 --- b21 --- a2
a2 --- b12                    a3 --- b22 --- a4
a3 --- b13
a4 --- b14

Classe B^3                    Classe B^4

a1 --- b31 --- a2             a1 --- b41 --- a2
        |                             / \
        a3                           a3 a4
```

$$
\boxed{\mathrm{OPT}(G_4)=4}
$$

$$
\boxed{\mathrm{Glouton}(G_4)=8}
$$

Pour expliquer les valeurs, les quatre arêtes de la première classe forment un couplage et la partie $A_4$ couvre tout le graphe. Le parcours de la partie $B_4$ par classes décroissantes est admissible d’après III.4. Pour la borne supérieure sur le pire cas, chaque paire formée de $a_i$ et de sa feuille $b_{1,i}$ fournit au plus un choix. Si $a_i$ est pris en premier, sa feuille devient isolée. Si la feuille est prise en premier, le degré maximum à cet instant vaut un et la suppression isole $a_i$. Les quatre autres sommets sont les seuls choix supplémentaires possibles.

### Q12

> [!INDICATION]
> Essayez de traiter les classes par indice décroissant. Bornez le degré d’un sommet de $A_n$ au début de chaque classe.

> [!INDICATION]
> Comparez le nombre de sommets de $B_n$ à une somme dont le comportement asymptotique est connu.

#### Solution

*III.4.* La classe $B_n^1$ fournit $n$ arêtes disjointes, et $A_n$ couvre toutes les arêtes. Ainsi $\mathrm{OPT}(G_n)=n$.

Considérons une exécution qui choisit les sommets de $B_n$ par classe d’indice décroissant. Quand elle traite $B_n^k$, les classes d’indice supérieur ont disparu. Chaque sommet de $A_n$ a au plus un voisin par classe restante, donc a degré au plus $k$.

Chaque sommet encore présent dans $B_n^k$ a ses $k$ voisins initiaux, puisque $A_n$ reste intact. Les sommets des classes d’indice inférieur ont un degré strictement inférieur à $k$.

Le choix d’un sommet de $B_n^k$ est donc autorisé. Cette exécution sélectionne tout $B_n$, si bien que

$$
\frac{\mathrm{Glouton}(G_n)}{\mathrm{OPT}(G_n)}
\ge \frac{1}{n}\sum_{k=1}^n\left\lfloor\frac nk\right\rfloor
$$

Comme $\lfloor x\rfloor\ge x/2$ lorsque $x\ge1$, on obtient

$$
\frac{\mathrm{Glouton}(G_n)}{\mathrm{OPT}(G_n)}
\ge \frac12\sum_{k=1}^n\frac1k
$$

La somme harmonique diverge. **Le rapport n’est borné par aucune constante.**

On peut retrouver la divergence sans approximation de la somme. Pour tout entier $j\ge1$, entre les indices $2^{j-1}+1$ et $2^j$, chaque terme est au moins $1/2^j$. Comme le groupe contient $2^{j-1}$ termes, sa contribution est au moins $1/2$. Le nombre de groupes complets croît sans borne.

> [!METHODE]
> Dans un contre-exemple glouton, montrez que chacun des choix proposés est autorisé dans le graphe résiduel. Il peut exister plusieurs sommets de degré maximum. La convention de pire exécution suffit pour imposer l’ordre défavorable.

### Q13

> [!INDICATION]
> Identifiez le sous-graphe induit par les sommets qui restent à la sortie et reprenez l’équivalence de I.3.

#### Solution

*III.5.* Le graphe final est le sous-graphe induit par $V(G)\setminus S$. Il n’a plus d’arête, donc $V(G)\setminus S$ est indépendant. L’équivalence établie en I.3 montre que **$S$ couvre $G$**.

### Q14

> [!INDICATION]
> Examinez si deux arêtes choisies à des tours différents peuvent partager un sommet. Utilisez ensuite I.4.

#### Solution

*III.6.* Les arêtes choisies forment un couplage $M$, car les deux extrémités d’une arête choisie sont aussitôt supprimées du résidu. Chaque arête contribue exactement deux sommets à $S$.

$$
|S|=2|M|
$$

D’après I.4, $|M|\le\tau(G)$. Ainsi

$$
\boxed{|S|\le2\,\mathrm{OPT}(G)}
$$

> [!PIEGE]
> Approx peut produire un couplage de cardinal inférieur à $\mu(G)$. La preuve se fonde sur la validité du couplage effectivement construit. Le coût de la solution est lié à ce couplage-là.

### Q15

> [!INDICATION]
> Cherchez une composante où le choix des deux extrémités d’une arête coûte davantage que l’optimum. Répétez-la indépendamment.

#### Solution

*III.7.* Pour tout $n\ge1$, soit $H_n$ la réunion disjointe de $n$ arêtes. Une couverture minimum prend exactement une extrémité par arête. Toute exécution d’Approx sélectionne les deux extrémités de chaque arête.

$$
\boxed{\frac{\mathrm{Approx}(H_n)}{\mathrm{OPT}(H_n)}=2}
$$

Le rapport exclut toute constante $c<2$.

## Partie IV

Dans la borne d’un algorithme FPT, le paramètre peut figurer dans un facteur exponentiel. L’exposant de la taille du graphe est une constante. Les appels récursifs forment un arbre de recherche. Pour compter son coût, trouvez séparément une borne sur le travail par nœud et une borne sur le nombre de nœuds. Ici la matrice d’adjacence facilite la suppression d’arêtes le long d’une ligne et d’une colonne, et sa lecture entière coûte un temps quadratique.

### Q16

> [!INDICATION]
> Une couverture reste-t-elle couvrante si on lui ajoute des sommets ? Déduisez-en une seule taille de candidats à tester.

#### Solution

*IV.1.* Un budget négatif donne NON et un budget au moins égal à $n$ donne OUI. Pour $0\le k<n$, il suffit d’énumérer les ensembles de taille exactement $k$, car on peut compléter toute couverture plus petite en lui ajoutant des sommets. On teste chaque candidat par balayage de la matrice, en $O(n^2)$, et on accepte si l’un couvre le graphe. Le nombre de candidats est au plus $n^k$, et la génération de chaque candidat peut se faire en $O(n)$.

$$
\boxed{T(n,k)=O(n^{k+2})}
$$

> [!METHODE]
> Énumérer uniquement les ensembles de taille $k$ évite de compter séparément les tailles inférieures. La monotonie par ajout de sommets est précisément ce qui autorise ce raccourci.

### Q17

> [!INDICATION]
> Considérez les choix qu’impose l’arête $uv$ à une couverture. Dans le sens réciproque, recensez les arêtes qui ont disparu.

#### Solution

*IV.2.* Toute couverture de taille au plus $k$ contient $u$ ou $v$ pour couvrir $uv$.

Si elle contient $u$, le retirer donne une couverture de $G-\{u\}$ de taille au plus $k-1$. Le cas de $v$ est symétrique.

Réciproquement, une couverture de $G-\{u\}$ de taille au plus $k-1$ s’étend en ajoutant $u$, qui couvre les arêtes supprimées. Le même argument vaut pour $v$.

En notant $R(H,b)$ l’existence d’une couverture de $H$ d’au plus $b$ sommets, on a

$$
\boxed{R(G,k)\ \Longleftrightarrow\ R(G-\{u\},k-1)\ \lor\ R(G-\{v\},k-1)}
$$

### Q18

> [!INDICATION]
> Traduisez la disjonction de IV.2 en appels récursifs et déterminez quand l’exploration peut s’arrêter.

> [!INDICATION]
> Bornez la profondeur à partir du nombre de sommets choisis le long d’une branche.

#### Solution

*IV.3.*

```text
fonction décider(G, k)
    si k < 0
        renvoyer NON
    chercher une arête uv de G
    si aucune arête n’est trouvée
        renvoyer OUI
    si k = 0
        renvoyer NON
    si décider(G − {u}, k − 1) renvoie OUI
        renvoyer OUI
    renvoyer décider(G − {v}, k − 1)
```

Les arrêts traitent exactement les budgets négatifs, les graphes sans arête et les budgets nuls avec au moins une arête. Dans les autres cas, l’équivalence de IV.2 et la décroissance du budget prouvent la correction par récurrence. L’arbre de recherche est binaire et de profondeur au plus $k$ pour un budget initial non négatif. Chaque nœud coûte $O(n^2)$, y compris la recherche d’une arête et la copie éventuelle de la matrice. On peut conserver les mêmes indices et mettre à zéro la ligne et la colonne du sommet supprimé.

$$
\boxed{T(n,k)=O(2^k n^2)}
$$

### Q19

> [!INDICATION]
> Dans une composante, partez d’un sommet de degré un s’il existe et suivez les arêtes sans rebrousser chemin.

> [!INDICATION]
> Comparez le coût du parcours une fois les voisins connus au coût nécessaire pour les extraire de la matrice.

#### Solution

*IV.4.* Les composantes sont des sommets isolés, des chemins et des cycles. Dans une composante non triviale ayant un sommet de degré un, on part de ce sommet et on poursuit sans revenir en arrière. Le degré maximal empêche toute bifurcation et toute entrée dans un cycle par un chemin extérieur. Le chemin obtenu s’arrête à une autre extrémité et contient toute la composante par connexité. Dans une composante dont tous les sommets ont degré deux, le parcours se referme en un cycle qui contient toute la composante.

Avec des listes de voisins, marquer les sommets parcourus, compter la taille $s$ de chaque composante et repérer si tous ses sommets ont degré deux. D’après I.2, ajouter $\lfloor s/2\rfloor$ pour un chemin (y compris un sommet isolé) et $\lceil s/2\rceil$ pour un cycle. Les minima s’additionnent sur les composantes. Comparer leur somme à $k$. Le parcours coûte **$O(n)$ avec les listes de voisins**, puisqu’il y a au plus $2n$ entrées.

Avec la seule matrice imposée par l’énoncé, le coût est **$O(n^2)$**, et ce coût est nécessaire dans le pire cas. À budget nul, sur le graphe vide, toute paire non inspectée pourrait être l’unique arête et changer la réponse. Même si l’on exige un degré maximum exactement égal à deux, on obtient la même borne en partant d’un $P_3$ fixé, avec $k=1$, et en plaçant l’arête éventuelle entre deux des autres sommets.

> [!METHODE]
> Pour prouver une borne inférieure de lecture, fixez une entrée et demandez-vous si une seule information non lue permettrait de modifier le verdict. Il faut que l’entrée ainsi modifiée respecte encore la promesse sur les degrés.

### Q20

> [!INDICATION]
> Examinez séparément la présence et l’absence de $v$ dans la couverture. Si $v$ est absent, quels sommets deviennent obligatoires ?

#### Solution

*IV.5.* Si une couverture contient $v$, son reste couvre $G-\{v\}$. Réciproquement, ajouter $v$ à une couverture de ce résidu couvre $G$.

Si la couverture omet $v$, elle contient tous les sommets de $N(v)$ pour couvrir les arêtes incidentes à $v$. En retirant ces $d(v)$ sommets, il reste une couverture de $G-N[v]$.

Réciproquement, ajouter $N(v)$ à une couverture de $G-N[v]$ couvre toutes les arêtes supprimées, y compris celles incidentes à $v$. Avec la notation $R$ de IV.2, les deux possibilités donnent

$$
\boxed{R(G,k)\ \Longleftrightarrow\ R(G-\{v\},k-1)\ \lor\ R(G-N[v],k-d(v))}
$$

> [!PIEGE]
> Dans le second cas, le graphe résiduel perd aussi $v$. Le budget baisse du nombre de voisins choisis, tandis que $v$ est omis de la couverture.

### Q21

> [!INDICATION]
> Utilisez IV.4 comme cas terminal et IV.5 pour produire les instances filles.

> [!INDICATION]
> Comparez les deux baisses de budget à celles de la récurrence fournie. Exprimez ensuite le nombre de nœuds en fonction des feuilles.

#### Solution

*IV.6.*

```text
fonction décider(G, k)
    si k < 0
        renvoyer NON
    calculer les degrés en parcourant la matrice de G
    si aucun sommet n’a un degré au moins 3
        renvoyer la décision par composantes de IV.4
    choisir v de degré d au moins 3
    r1 ← décider(G − {v}, k − 1)
    r2 ← décider(G − N[v], k − d)
    renvoyer r1 OU r2
```

On peut construire les listes de voisins pendant le balayage de la matrice. L’appel de IV.4 est alors linéaire après ce balayage. Les autres appels sont corrects par IV.5 et par récurrence sur le budget, avec rejet dès qu’il devient négatif.

Chaque nœud coûte $O(n^2)$ au plus, même si l’on copie la matrice. Pour tout budget entier $b$, le nombre de feuilles du sous-arbre correspondant est au plus $f(b+3)$, où $f$ est celle de l’énoncé. Pour $b<0$, le nœud est une feuille et $f(b+3)=1$. Un appel terminal à budget non négatif vérifie aussi la borne.

Sinon, les budgets fils sont $b-1$ et $b-d$. La fonction $f$ est croissante au sens large par sa récurrence et $d\ge3$. La somme des bornes des deux fils est donc au plus

$$
f(b+2)+f(b)=f(b+3)
$$

Comme chaque nœud interne a deux fils, le nombre total de nœuds est inférieur à deux fois le nombre de feuilles. La borne admise sur $f(k+3)$ donne

$$
\boxed{T(n,k)=O(1{,}4656^{k} n^2)}
$$

La monotonie utilisée pour $f$ se lit dans la récurrence. Jusqu’à l’indice $2$ la fonction est constante. À partir de l’indice $3$, elle ajoute le terme positif $f(i-3)$ à la valeur précédente $f(i-1)$. L’induction s’applique ainsi même quand $d$ dépasse le budget et que le second appel rejette immédiatement.

> [!METHODE]
> Dans un arbre binaire plein, compter les feuilles contrôle aussi les nœuds internes. Le décalage de l’indice de $f$ permet de compter uniformément les appels terminaux à budget négatif.

## Partie V

Un noyautage est un prétraitement qui transforme une instance en une instance équivalente pour la décision. Une règle de réduction doit donc être démontrée dans les deux sens. Dans la définition de cet énoncé, la borne de taille n’est garantie que pour les instances positives. Une sortie dont la taille dépasse cette borne constitue alors un certificat de rejet.

### Q22

> [!INDICATION]
> Repérez à quel type d’instance s’applique la borne de taille du noyau. Que pouvez-vous conclure quand la sortie la dépasse ?

> [!INDICATION]
> Dans les autres cas, utilisez le coût de IV.1 avec la taille et le budget réduits.

#### Solution

*V.1.* Soit $(G',k')$ le noyau calculé en temps polynomial, et posons $n'=|V(G')|$. Lorsque le seuil $f(k)$ est disponible en temps polynomial, on rejette si $n'>f(k)$, puisque le cas positif satisfait la borne de taille.

Si $n'\le f(k)$, on applique IV.1, en traitant directement les budgets négatifs et les graphes d’au plus un sommet. Pour $n'\ge2$ et $k'\ge0$, le coût de cette décision est majoré à partir de

$$
(n')^{k'+2}\le f(k)^{k+2}
$$

On peut obtenir la borne même sans calculer $f$. Par croissance, les $k$ tels que $f(k)\ge4$ forment un segment terminal dont le seuil, s’il existe, est une constante. Avant ce seuil, ou pour tout budget si ce segment est vide, un noyau positif a au plus trois sommets. Il suffit donc de rejeter les sorties à partir de quatre sommets et de décider directement sur les autres. À partir du seuil, IV.3 sur le graphe initial suffit, car

$$
2^k n^2\le\frac{4^k+n^4}{2}
$$

Le terme $4^k$ est dominé par $f(k)^{k+2}$ dans ce cas. Dans les deux régimes, pour un polynôme $P$ adapté, on obtient

$$
\boxed{T(n,k)=O\bigl(P(n)+f(k)^{k+2}\bigr)}
$$

### Q23

> [!INDICATION]
> Comparez les arêtes des deux graphes et étudiez la restriction ou l’extension d’une couverture.

#### Solution

*V.2.* Un sommet isolé ne participe à aucune arête. Retirer $v$ d’une couverture de $G$ conserve la couverture des mêmes arêtes et toute couverture de $G-\{v\}$ couvre $G$. Ainsi **les deux graphes ont le même minimum**, et la réponse avec budget $k$ est préservée.

### Q24

> [!INDICATION]
> Si $v$ est omis, combien de sommets faut-il prendre pour couvrir ses arêtes incidentes ?

#### Solution

*V.3.* Si une couverture omet $v$, elle contient tous ses voisins, donc au moins $k+1$ sommets. Toute couverture de taille au plus $k$ doit alors contenir $v$.

Retirer $v$ de cette couverture laisse une couverture de $G-\{v\}$ de taille au plus $k-1$. Réciproquement, ajouter $v$ à une couverture de $G-\{v\}$ couvre les arêtes incidentes à $v$.

**La suppression de $v$ avec décrémentation du budget préserve la réponse.**

### Q25

> [!INDICATION]
> Stockez les degrés au lieu de les reconstruire. À chaque suppression, quels degrés changent et comment les retrouver dans la matrice ?

#### Solution

*V.4.* Calculer tous les degrés initiaux en parcourant la matrice. Maintenir un tableau de sommets actifs et leurs degrés courants. À chaque étape, balayer les $n$ indices pour repérer une règle applicable au budget courant, puis balayer la ligne du sommet supprimé pour décrémenter les degrés de ses voisins actifs. Le calcul initial coûte $O(n^2)$ et il y a au plus $n$ suppressions à $O(n)$ chacune. La matrice réduite peut être extraite en $O(n^2)$.

$$
\boxed{T(n)=O(n^2)}
$$

> [!METHODE]
> La complexité d’une réduction itérée dépend du nombre d’itérations et du coût d’une mise à jour. Le budget peut changer, donc une règle inapplicable à une étape peut devenir applicable ensuite.

### Q26

> [!INDICATION]
> Dans un résidu positif, fixez une couverture de taille au plus $k'$. Comptez les incidences d’arêtes sur cette couverture.

> [!INDICATION]
> Pour borner le nombre de sommets extérieurs, utilisez l’absence de sommets isolés et la propriété de couverture.

#### Solution

*V.5.* À l’arrêt, aucune règle ne s’applique. Pour tout $v\in V(G')$, on a donc

$$
1\le d_{G'}(v)
$$

$$
d_{G'}(v)\le k'
$$

Supposons que $C$ couvre $G'$ et ait au plus $k'$ sommets. Chaque arête est incidente à un sommet de $C$, d’où

$$
|E(G')|\le\sum_{v\in C}d_{G'}(v)
$$

$$
\sum_{v\in C}d_{G'}(v)\le(k')^2
$$

Tout sommet hors de $C$ a au moins un voisin, qui doit être dans $C$. Il y a donc au plus $\sum_{v\in C}d_{G'}(v)$ sommets hors de $C$. On obtient les deux bornes requises.

$$
\boxed{|E(G')|\le(k')^2}
$$

$$
\boxed{|V(G')|\le k'+(k')^2}
$$

> [!METHODE]
> La somme des degrés sur la couverture peut compter une arête interne deux fois. Cela convient pour une majoration. Pour les sommets hors de la couverture, une seule arête témoin par sommet suffit.

### Q27

> [!INDICATION]
> Vérifiez les trois clauses de la définition du noyau dans l’ordre. Distinguez le budget initial du budget restant.

#### Solution

*V.6.* Les règles préservent l’équivalence des instances et le budget ne croît pas. Le résultat de V.4 assure un temps polynomial. Si l’instance initiale est positive, l’instance finale l’est aussi, donc $k'\ge0$. Par V.5,

$$
|V(G')|\le k'+(k')^2
$$

$$
k'+(k')^2\le k+k^2
$$

Pour un budget initial négatif, on peut immédiatement retourner l’instance négative $(\varnothing,k)$. **On obtient un noyau de taille $k^2+k$ pour les budgets non négatifs.**

## Partie VI

Une relaxation agrandit l’ensemble des solutions autorisées. En minimisation, sa valeur optimale est donc une borne inférieure de l’optimum avec les contraintes initiales. Un arrondi doit ensuite être justifié à la fois pour la faisabilité et pour le coût. Les dernières questions exploitent un argument différent, la comparaison de deux vecteurs admissibles dont l’un minimise la somme des coordonnées.

### Q28

> [!INDICATION]
> Associez une variable à chaque sommet. Relevez une fois chaque arête du dessin pour écrire une contrainte.

#### Solution

*VI.1.* Les arêtes du dessin sont $ab$, $bc$, $cd$, $de$, $ea$ et $ce$. Le système OLNEEC est

$$
x_a+x_b\ge1
$$

$$
x_b+x_c\ge1
$$

$$
x_c+x_d\ge1
$$

$$
x_d+x_e\ge1
$$

$$
x_e+x_a\ge1
$$

$$
x_c+x_e\ge1
$$

Pour chacun des cinq sommets $v$, on ajoute la contrainte

$$
x_v\in\{0,1\}
$$

Pour obtenir la couverture minimale, minimiser la somme des cinq variables sous ces contraintes.

### Q29

> [!INDICATION]
> Vérifiez d’abord le domaine des coordonnées. Pour chaque vecteur, cherchez ensuite une arête dont la somme des coordonnées serait trop petite.

#### Solution

*VI.2.* Toutes les coordonnées proposées appartiennent à $[0,1]$. On vérifie les contraintes d’arêtes dans l’ordre des vecteurs de l’énoncé.

| Vecteur | Admissibilité et justification | Taille |
| --- | --- | ---: |
| $(\tfrac12,\tfrac12,\tfrac12,\tfrac12,\tfrac12)$ | **Oui.** La somme vaut $1$ sur chaque arête. | $\tfrac52$ |
| $(\tfrac13,\tfrac13,\tfrac23,\tfrac23,\tfrac13)$ | **Non.** Sur $ab$ et $ae$, la somme vaut $\tfrac23$. | — |
| $(1,1,0,1,0)$ | **Non.** Sur $ce$, la somme vaut $0$. | — |
| $(1,0,1,1,0)$ | **Oui.** Chaque arête rencontre $\{a,c,d\}$. | $3$ |

### Q30

> [!INDICATION]
> Essayez la même coordonnée sur tous les sommets. Cherchez ensuite une famille où le minimum entier est proche du nombre total de sommets.

#### Solution

*VI.3.* Le vecteur constant égal à $1/2$ est admissible puisque chaque contrainte d’arête est saturée. Sa taille donne

$$
\boxed{\tau_f(G)\le\frac{|V(G)|}{2}}
$$

Pour $K_n$, la question I.2 donne $\tau(K_n)=n-1$. On en déduit

$$
\tau(K_n)-\tau_f(K_n)\ge\frac n2-1
$$

Le membre de droite tend vers l’infini. **Il n’existe pas de majorant uniforme de l’écart additif.**

> [!PIEGE]
> La question porte sur un écart additif. Un écart qui croît avec la taille du graphe est compatible avec un rapport borné, comme celui que démontre VI.5.

### Q31

> [!INDICATION]
> Comparez la somme d’une coordonnée strictement inférieure au seuil et d’une coordonnée au plus égale au seuil à ce qu’exige une arête.

#### Solution

*VI.4.* Pour un sommet de $V_0$ et un sommet de $V_0\cup V_{1/2}$, la première coordonnée est strictement inférieure à $1/2$ et la seconde au plus égale à $1/2$. Leur somme est donc strictement inférieure à $1$, ce que la contrainte d’arête interdit pour deux sommets adjacents.

**$V_0$ est indépendant et n’a aucune arête vers $V_{1/2}$.**

### Q32

> [!INDICATION]
> Utilisez le complémentaire pour établir que l’ensemble est couvrant.

> [!INDICATION]
> Pour borner sa taille, minorez sa contribution à la somme optimale des coordonnées.

#### Solution

*VI.5.* Posons $C=V_{1/2}\cup V_1$. Son complément $V_0$ étant indépendant, $C$ couvre toutes les arêtes. Chaque sommet de $C$ porte une coordonnée d’au moins $1/2$, et les autres coordonnées sont non négatives. Ainsi

$$
\frac{|C|}{2}\le\tau_f(G)
$$

$$
\tau_f(G)\le\tau(G)
$$

$$
\boxed{|C|\le2\tau(G)}
$$

Calculer un optimum fractionnaire par l’algorithme polynomial admis, puis retenir les sommets de coordonnée au moins $1/2$, donne **une 2-approximation en temps polynomial**.

> [!METHODE]
> Le seuil d’arrondi intervient à deux endroits. L’inégalité sur une arête garantit qu’au moins une extrémité est retenue et la valeur de chaque coordonnée retenue borne le prix de l’arrondi.

### Q33

> [!INDICATION]
> Séparez les arêtes touchant $V_1$ des autres. Dans quelles classes VI.4 place-t-elle les extrémités de ces dernières ?

#### Solution

*VI.6.* Les arêtes qui touchent $V_1$ sont couvertes par $V_1\subseteq S$.

Toutes les autres arêtes ont leurs deux extrémités dans $V_{1/2}$ par VI.4. Comme $S^*$ les couvre, elles sont couvertes par $V_{1/2}\cap S^*$, qui est inclus dans $S$. **L’ensemble $S$ couvre donc $G$.**

### Q34

> [!INDICATION]
> Identifiez les seules arêtes dont la somme des coordonnées risque de diminuer.

> [!INDICATION]
> Pour une telle arête dont l’autre extrémité est dans $V_0$, utilisez le fait que $S^*$ est couvrant pour déterminer comment cette coordonnée varie.

#### Solution

*VI.7.* Posons $A=V_1\setminus S^*$ et $B=V_0\cap S^*$. Si $V_0\cup V_1$ est vide, $\varepsilon$ vaut zéro. Sinon, elle est la plus petite distance au seuil $1/2$ parmi les coordonnées hors de $V_{1/2}$.

$$
\varepsilon=\min_{v\in V_0\cup V_1}\left|x_v-\frac12\right|
$$

Le passage de $x$ à $y$ enlève $\varepsilon$ sur $A$ et l’ajoute sur $B$.

Les coordonnées de $A$ restent au moins égales à $1/2$ et celles de $B$ restent au plus égales à $1/2$. Toutes restent donc dans $[0,1]$.

Une arête sans extrémité dans $A$ conserve ou augmente la somme de ses coordonnées. Pour une arête ayant une extrémité dans $A$, si l’autre est dans $V_{1/2}\cup V_1$, les deux valeurs finales sont au moins égales à $1/2$.

Si l’autre extrémité est dans $V_0$, elle appartient nécessairement à $S^*$, puisque la première est hors de $S^*$. Elle est donc dans $B$ et les deux variations s’annulent. **Le vecteur $y$ satisfait toutes les contraintes de la relaxation.**

> [!METHODE]
> Lors d’une perturbation, commencez par les contraintes qui peuvent se dégrader. Pour chaque arête qui touche $A$, les deux coordonnées finales sont au moins égales à $1/2$ ou leur somme reste inchangée.

### Q35

> [!INDICATION]
> Comparez les valeurs de l’objectif en $x$ et $y$, en regroupant les coordonnées selon le signe de leur variation.

> [!INDICATION]
> Reliez les deux effectifs que vous obtenez aux ajouts et aux retraits qui font passer de $S^*$ à $S$.

#### Solution

*VI.8.* Avec les notations de VI.7, la variation de l’objectif est

$$
\sum_{v\in V(G)}(y_v-x_v)=\varepsilon\bigl(|B|-|A|\bigr)
$$

Elle est non négative, puisque $x$ est optimal et $y$ admissible.

Si $V_0\cup V_1$ est non vide, $\varepsilon>0$ et donc $|B|\ge|A|$. Sinon, $A$ et $B$ sont vides et cette inégalité vaut encore.

Or $S$ s’obtient en retirant $B$ de $S^*$ puis en ajoutant $A$. On a donc $|S|\le|S^*|$.

Comme VI.6 établit que $S$ est couvrant, **$S$ est une couverture minimum**.

> [!PIEGE]
> Vérifiez que la perturbation a un pas strictement positif avant de déduire une inégalité entre effectifs. Lorsque le pas est nul, les deux ensembles intervenant dans la comparaison sont vides.

### Q36

> [!INDICATION]
> Reliez chaque test à une borne inférieure sur la taille d’une couverture entière. Quelle contribution minimale la classe $V_{1/2}$ impose-t-elle ?

#### Solution

*VI.9.* La ligne 3 rejette si $\tau_f(G)>k$. Dans ce cas, $\tau(G)>k$ puisque le minimum fractionnaire minore le minimum entier. La ligne 4 rejette si $|V_{1/2}|>2k$. Les coordonnées étant non négatives, on a

$$
\tau_f(G)\ge\frac{|V_{1/2}|}{2}
$$

Un rejet à cette ligne implique encore $\tau_f(G)>k$. **Dans les deux cas, $\tau(G)>k$.**

Le même raisonnement montre que le deuxième test est redondant pour un optimum fractionnaire exact. Si la ligne 4 pouvait rejeter, la ligne 3 aurait déjà constaté un optimum fractionnaire strictement supérieur au budget. En revanche, la borne sur la classe du milieu est utile pour certifier la taille du noyau.

### Q37

> [!INDICATION]
> Restreignez au graphe résiduel la couverture minimum obtenue en VI.8, puis construisez l’extension inverse.

> [!INDICATION]
> Repérez le moment où une instance équivalente de taille bornée est disponible dans OLNoyau.

#### Solution

*VI.10.* Posons $H=G-V_0-V_1$. Par VI.8, il existe une couverture minimum contenant $V_1$ et évitant $V_0$. En lui retirant $V_1$, on obtient une couverture de $H$.

Inversement, toute couverture de $H$ s’étend à $G$ en lui ajoutant $V_1$, puisque VI.4 assure que toute arête hors de $H$ touche $V_1$. Ces deux constructions donnent

$$
\boxed{\tau(G)=|V_1|+\tau(H)}
$$

Avec la notation $R$ de IV.2, l’égalité donne

$$
\boxed{R(G,k)\ \Longleftrightarrow\ R(H,k-|V_1|)}
$$

Pour construire le noyau, on calcule l’optimum fractionnaire, forme $H$ et renvoie $(H,k-|V_1|)$ à la place de l’appel à la force brute. Le calcul est polynomial par l’hypothèse de la partie VI. Le nouveau budget est au plus $k$ et, si l’instance est positive, VI.9 donne $|V(H)|\le2k$. **On obtient un noyau de taille $2k$.**

> [!METHODE]
> La sortie du prétraitement est le graphe résiduel muni de son budget. La force brute sert à décider sur cette sortie. Son coût ne fait pas partie du calcul du noyau.

## Bilan

Sur les arbres, refaites les deux algorithmes de la partie II sans vous reporter au corrigé. Pour l’algorithme par feuilles, formulez l’égalité qui relie le minimum avant et après la suppression des arêtes. Pour la programmation dynamique, retrouvez les états en vous demandant quelle information sur le sommet courant peut être utile à son parent.

Pour les graphes généraux, gardez les trois objectifs en tête. Un algorithme exact doit explorer assez de cas pour atteindre un optimum. Une approximation peut accepter un coût plus élevé si elle prouve un facteur uniforme. Un noyautage garantit la conservation de la réponse à une question de décision et, pour les instances positives, borne le nombre de sommets du graphe réduit en fonction du budget initial.

Les arguments de III.6, IV.6 et VI.8 se réutilisent dans d’autres sujets. Le premier borne une dépense par un objet combinatoire simple. Le deuxième convertit des baisses de budget en une récurrence de recherche. Le dernier transforme l’optimalité d’une solution continue en une inégalité sur des cardinaux. Pour les retravailler, distinguez les hypothèses qui assurent la faisabilité de celles qui interviennent dans la borne finale.

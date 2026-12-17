# ENS MP-PC — Informatique 2008 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures étudie la structure cyclique d'un graphe connexe non orienté, donné par ses listes d'adjacence. La calculatrice de poche est autorisée sous les conditions de l'énoncé. Le pseudo-langage est libre, les tableaux commencent à l'indice 1 et tous les coûts demandés sont des coûts dans le pire cas.

- **Partie 1, Q1.1 à Q1.3.** On passe de la définition d'un arbre couvrant à sa construction par parcours. La dernière question compare deux arbres très différents, puis demande un algorithme dont le coût dépend de la longueur totale de la sortie.
- **Partie 2, Q2.1 à Q2.5.** La différence symétrique devient l'addition dans un espace vectoriel sur $\mathbb F_2$. Une preuve d'échange donne la minimalité, puis deux problèmes algorithmiques occupent la suite. Il faut construire les supports et trouver des cycles de plus petit poids. La fin regroupe les mises à jour des supports en produits matriciels.

Q1.1, Q1.2 et Q2.1 offrent des résultats accessibles pour prendre pied dans l'épreuve. Après avoir obtenu la base fondamentale, on peut aborder Q2.2 et le graphe signé de Q2.4, même si le coût de Q1.3 reste à établir. La récurrence de Q2.5 demande davantage de temps. Il est utile d'y consigner l'invariant du bloc avant d'écrire la récursion.

## Partie 1 — Arbres couvrants et cycles fondamentaux

**Rappel de cours.** Un parcours sur listes d'adjacence coûte $O(n+m)$ quand chaque sommet est marqué une fois et que sa liste est lue une fois. Dans un arbre enraciné, le père est le voisin qui rapproche de la racine et la profondeur est le nombre d'arêtes jusqu'à celle-ci. Ces deux tableaux suffisent pour reconstruire des chaînes entre sommets.

### Q1.1

> [!INDICATION]
> Pour 1(a), borne la longueur d'un cycle par le nombre de sommets. Pour 1(b), demande-toi comment remplacer une arête retirée du cycle dans une chaîne qui l'empruntait.

> [!INDICATION]
> Pour 2, fais croître un sous-graphe connexe de $T$ en ajoutant un sommet à la fois. Examine ensuite ce que ferait une arête de $T$ absente de ce sous-graphe.

> [!INDICATION]
> Pour 3, exploite la connexité et le nombre d'arêtes d'un arbre couvrant. Comment obtenir le nombre d'arêtes à partir des listes ?

#### Solution

**1. (a)** Un cycle élémentaire de longueur $\ell$ est représenté par une liste de $\ell$ sommets distincts, suivis du sommet de départ. Il y a au plus $n^\ell$ telles listes pour une longueur fixée et les seules longueurs possibles vont de 3 à $n$. Le nombre de cycles élémentaires est donc fini.

La définition déclare équivalents certains parcours du même cycle. Le décompte des listes suffit ici, car toute classe est représentée par une liste et le nombre de classes est au plus le nombre de représentants possibles.

**1. (b)** Tant qu'un cycle élémentaire existe, on supprime l'une de ses arêtes. Toute chaîne utilisant cette arête peut emprunter les autres arêtes du cycle pour relier ses extrémités, si bien que la suppression conserve la connexité. Le nombre d'arêtes décroît à chaque étape. À l'arrêt, le graphe est connexe, sans cycle élémentaire et possède tous les sommets de $G$. C'est un arbre couvrant.

Dans l'argument de suppression, la propriété à maintenir est la connexité. L'arête supprimée appartient au cycle considéré au moment de la suppression. Les autres arêtes de ce cycle sont encore disponibles pour remplacer un passage par l'arête dans chaque chaîne qui en dépend.

**2.** Dans un arbre couvrant $T$, partons d'un sommet et ajoutons, à chaque étape, une arête de $T$ reliant un sommet déjà atteint à un nouveau sommet. La connexité de $T$ permet d'atteindre les $n$ sommets. Le sous-graphe obtenu est connexe et possède $n-1$ arêtes. Toute arête supplémentaire de $T$ fermerait une chaîne élémentaire de ce sous-graphe en un cycle. Ainsi **$T$ possède exactement $n-1$ arêtes**.

Le sous-graphe que l'on fait croître est un arbre à chaque étape. Le sommet ajouté est incident à une seule nouvelle arête, donc il ne peut faire partie d'un cycle créé à cette étape. À la fin, la connexité permet de fermer une chaîne par chaque éventuelle arête supplémentaire.

**3.** Un arbre couvrant existe et possède $n-1$ arêtes. Si $G$ a exactement ce nombre d'arêtes, il se confond avec un tel arbre. Si $G$ n'a aucun cycle élémentaire, c'est lui-même un arbre couvrant.

```text
SansCycleElem(Adj)
    total ← 0
    pour s de 1 à n faire
        pour chaque t dans Adj[s] faire
            total ← total + 1
    renvoyer (total = 2 × (n − 1))
```

Chaque arête figure deux fois dans les listes. L'algorithme parcourt toutes les listes en **$\Theta(n+m)$**.

### Q1.2

> [!INDICATION]
> Dans 1, pars du sommet 1 et rattache les sommets par des arêtes de l'énoncé. Pour chaque arête choisie, complète les deux listes d'adjacence.

> [!INDICATION]
> Dans 2, pendant un parcours, conserve le lien par lequel chaque sommet est découvert. À quel moment faut-il le marquer pour qu'il n'acquière qu'un seul lien de découverte ?

#### Solution

**1.** On peut choisir les arêtes $(1,2)$, $(1,3)$, $(1,4)$ et $(3,5)$. Leur structure d'adjacence est la suivante.

| Sommet | Voisins dans l'arbre |
| --- | --- |
| 1 | 2, 3, 4 |
| 2 | 1 |
| 3 | 1, 5 |
| 4 | 1 |
| 5 | 3 |

Dans cet exemple, l'arête $(3,5)$ rattache le seul sommet absent de l'étoile sur $1,2,3,4$. Les listes vérifient la symétrie de l'adjacence. Par exemple, la présence de 5 chez 3 impose celle de 3 chez 5.

**2.** On construit l'arbre de découverte d'un parcours à pile.

```text
ArbreCouvrant(Adj)
    Arb ← tableau de n listes vides
    vu ← tableau de n faux
    vu[1] ← vrai
    empiler 1 dans une pile vide
    tant que la pile est non vide faire
        s ← dépiler
        pour chaque t dans Adj[s] faire
            si non vu[t] alors
                vu[t] ← vrai
                ajouter t en tête de Arb[s]
                ajouter s en tête de Arb[t]
                empiler t
    renvoyer Arb
```

> [!METHODE]
> Le marquage est effectué à l'empilement. Si deux sommets découverts partagent un voisin encore en attente dans la pile, le second examen rencontrera déjà une marque. Ce choix garantit un père unique et borne le nombre d'empilements par $n$.

Chaque sommet découvert est relié à 1 par les arêtes retenues. S'il restait un sommet non découvert, une chaîne depuis 1 contiendrait une première arête d'un sommet découvert vers un sommet non découvert. L'examen de cette arête aurait découvert son autre extrémité. Chaque arête retenue rattache un nouveau sommet, ce qui préserve l'absence de cycle. **Le résultat est un arbre couvrant, calculé en $\Theta(n+m)$** par un seul examen de chacune des $2m$ entrées d'adjacence.

### Q1.3

> [!INDICATION]
> Pour 1, compare deux chaînes élémentaires distinctes entre les mêmes extrémités. Observe ce que forment leurs tronçons entre une séparation et une nouvelle rencontre.

> [!INDICATION]
> Pour 2, sépare le nombre d'arêtes hors de l'arbre et la longueur de la chaîne que chacune ferme. Dans le graphe complet, compare un arbre très ramifié à un arbre de grande hauteur.

> [!INDICATION]
> Pour 3, enracine l'arbre. Cherche comment remonter des extrémités d'une arête en évitant de dépasser le premier sommet commun. Impute le travail aux arêtes que tu dois effectivement écrire dans la sortie.

#### Solution

**1.** Dans $T$, une chaîne de longueur minimale entre $s$ et $t$ est élémentaire, car tout passage répété en un sommet permet d'enlever un détour. Si deux chaînes élémentaires étaient distinctes, on pourrait suivre leur préfixe commun jusqu'à leur séparation, puis prendre sur la seconde chaîne le premier retour sur la première. Les deux tronçons ainsi délimités formeraient un cycle élémentaire dans $T$. La chaîne est donc unique. Ses extrémités sont distinctes et elle a au moins deux arêtes, puisque leur arête $a$ est hors de $T$. L'arête $a$ la ferme en un cycle élémentaire dont elle est la seule arête hors de $T$.

**2. (a)** Chacun des $m-n+1$ cycles fondamentaux a une longueur au plus $n$. Comme $m\le n(n-1)/2$, on obtient

$$\boxed{L_T\le \frac{n(n-1)(n-2)}{2}}$$

La majoration distingue deux quantités. Le nombre de cycles fondamentaux dépend seulement de $n$ et $m$, tandis que la longueur d'un cycle dépend de la position dans $T$ des extrémités de l'arête qui le ferme.

**2. (b)** L'hypothèse sur $m$ fait de $G$ le graphe complet. Si $T$ est une étoile, chaque arête hors de $T$ relie deux feuilles et ferme un cycle de longueur 3. Ainsi

$$L_{\text{étoile}}=3\binom{n-1}{2}$$

Si $T$ est la chaîne $1,2,\ldots,n$, il y a $n-d$ paires de sommets à distance $d$. Pour $d\ge 2$, chacune donne un cycle de longueur $d+1$. Par les sommes des entiers et de leurs carrés,

$$L_{\text{chaîne}}=\sum_{d=2}^{n-1}(n-d)(d+1)$$

$$L_{\text{chaîne}}=\frac{(n-1)(n-2)(n+6)}{6}$$

Pour vérifier le calcul de la somme, on peut ajouter provisoirement les paires à distance 1. La somme de toutes les distances vaut

$$\sum_{d=1}^{n-1}(n-d)d=\frac{n(n-1)(n+1)}6$$

Les contributions des $1$ dans les facteurs $d+1$ comptent $\binom n2$ paires. On retranche ensuite $2(n-1)$ pour les paires à distance 1, puisque chacune a contribué 2. Pour $n=5$, l'étoile donne 18, tandis que la chaîne donne 22.

Les deux valeurs sont respectivement **d'ordres $\Theta(n^2)$ et $\Theta(n^3)$**.

**3. (a)** On enracine l'arbre à 1. Un parcours fixe pour la racine un père fictif 0 et une profondeur 0, puis explore $T$ comme en Q1.2. Si $t$ est découvert depuis $s$, on affecte $\text{père}[t]=s$ et $\text{prof}[t]=\text{prof}[s]+1$. On lit chaque arête non orientée de la plus petite à la plus grande de ses extrémités pour fixer un sens de parcours de son cycle.

```text
Phi(Adj)
    Arb ← ArbreCouvrant(Adj)
    (père, prof) ← tableaux obtenus par un parcours de Arb depuis 1
    cycles ← liste vide
    pour s de 1 à n faire
        pour chaque t dans Adj[s] faire
            si s < t et père[s] ≠ t et père[t] ≠ s alors
                u ← s
                v ← t
                gauche, droite ← deux listes vides
                tant que u ≠ v faire
                    si prof[u] ≥ prof[v] alors
                        ajouter u en tête de gauche
                        u ← père[u]
                    sinon
                        ajouter v en tête de droite
                        v ← père[v]
                cycle ← concaténer(renverser(gauche), [u], droite, [s])
                ajouter cycle en tête de cycles
    renvoyer cycles
```

Le test retient chaque arête hors de l'arbre une fois. La remontée du sommet le plus profond amène les deux sommets à leur premier ancêtre commun. Aucun des deux ne remonte au-dessus de cet ancêtre, car dès que l'un y est arrivé, l'autre est soit plus profond, soit déjà au même sommet. Les deux tronçons reconstituent la chaîne de $s$ à $t$. Le dernier sommet $s$ ferme le cycle par l'arête $(t,s)$.

Par exemple, pour $s=1$ et $t=4$ dans l'arbre chaîne $1,2,3,4$ enraciné en 1, la liste droite devient successivement $[4]$, $[3,4]$, puis $[2,3,4]$. La liste gauche reste vide. On reconstitue ainsi $1,2,3,4,1$ si $(1,4)$ est une arête de $G$.

> [!PIEGE]
> Chercher de nouveau par parcours de tout l'arbre pour chaque paire peut coûter $O(n)$ par arête hors de l'arbre, même lorsque la chaîne recherchée est courte. Avec les deux remontées, chaque sommet ajouté aux listes appartient à la chaîne qui sera renvoyée.

**3. (b)** La construction de l'arbre, son enracinement et l'examen des listes coûtent $\Theta(n+m)$. Les remontées et la construction des listes coûtent un temps proportionnel à la longueur de chaque cycle. Comme $n\le m+1$, le **coût total est $\Theta(1+m+L_T)$**, soit $\Theta(m+L_T)$ si $m\ge 1$.

## Partie 2 — Bases minimales de l'espace des cycles

**Rappel de cours.** Un vecteur d'incidence mémorise une appartenance par coordonnée. Sur $\mathbb F_2$, l'addition de deux bits donne leur parité et $1+1=0$. La dimension du noyau d'une matrice est le nombre de colonnes diminué de son rang. Pour une base, le remplacement d'un vecteur par une combinaison dans laquelle il a un coefficient non nul conserve la propriété de base.

Dans cette partie, le mot « support » désigne un ensemble non vide d'arêtes hors de l'arbre. Les $S_i$ en sont des exemples. Le $S$ de la notation $G=(S,A)$ désigne l'ensemble des sommets.

### Q2.1

> [!INDICATION]
> Pour 1, fais la table des cas pour une coordonnée, selon que l'arête appartient ou non à chacun des deux ensembles.

> [!INDICATION]
> Pour 2 et la liberté en 3, regarde seulement la coordonnée d'une arête hors de l'arbre dans les cycles fondamentaux.

> [!INDICATION]
> Pour montrer que la famille engendre, annule ces coordonnées dans un vecteur de l'espace des cycles. Compare alors la parité des degrés aux propriétés d'une forêt non vide.

#### Solution

**1. (a)** Pour $\alpha=0$, le sous-ensemble $\alpha e$ est vide. Pour $\alpha=1$, c'est $e$. Comme le corps est de caractéristique 2, $-e$ représente $e$. La somme $e+f$ représente la **différence symétrique** $e\mathbin{\triangle}f$.

**1. (b)** La somme des produits des coordonnées compte, modulo 2, les arêtes présentes dans les deux ensembles. Donc **$\langle e,f\rangle=1$ si et seulement si $|e\cap f|$ est impair**.

Par exemple, si $e$ et $f$ sont les ensembles d'arêtes de deux triangles qui partagent exactement un côté, ce côté s'efface dans $e+f$. Les quatre autres côtés subsistent, et le côté commun donne un produit scalaire égal à 1. Le calcul se fait arête par arête.

**2.** Pour une arête $a$ d'un support $S$, le cycle fondamental $\varphi_a$ a $a$ pour seule arête hors de l'arbre. Comme $S$ est porté par les arêtes hors de l'arbre, son intersection avec $\varphi_a$ est le singleton $\{a\}$. **Le cycle $\varphi_a$ convient.**

**3.** Dans la famille des cycles fondamentaux, les coordonnées sur les $N$ arêtes hors de l'arbre forment la matrice identité. La famille est libre. Soit $D\in\mathcal C(G)$. Chaque cycle de l'énoncé est la somme de ses composantes élémentaires. La parité du degré en chaque sommet est nulle sur les cycles élémentaires et se conserve par addition, donc $D$ a tous ses degrés pairs. En lui ajoutant les cycles fondamentaux associés aux arêtes hors de l'arbre présentes dans $D$, on obtient un sous-graphe de $T$ à degrés pairs. S'il avait une arête, une composante non triviale de cette forêt aurait un sommet de degré 1, par exemple l'extrémité d'une chaîne élémentaire maximale. Ce sous-graphe est donc vide. **Les cycles fondamentaux forment une base de $\mathcal C(G)$, de dimension $N$.**

On peut lire cette preuve comme une reconstruction. On lit d'abord les coefficients de $D$ directement sur les arêtes hors de l'arbre. On reconstitue la combinaison correspondante, puis la propriété de parité interdit qu'il subsiste un écart porté par l'arbre. La restriction aux seules arêtes hors de l'arbre est donc suffisante pour coder un cycle.

On utilisera aussi la réciproque. Tout ensemble d'arêtes à degrés pairs se décompose en cycles élémentaires disjoints en arêtes. En effet, si l'ensemble est non vide, l'extrémité d'une chaîne élémentaire maximale dans une composante non triviale possède un voisin autre que son prédécesseur. Ce voisin est déjà sur la chaîne, ce qui fournit un cycle élémentaire. On en retire les arêtes, ce qui préserve la parité, et on recommence. Les poids des composantes de cette décomposition s'additionnent.

### Q2.2

> [!INDICATION]
> Applique la forme linéaire définie par $S_i$ à une combinaison des cycles déjà choisis.

> [!INDICATION]
> Pars d'une base optimale qui contient le préfixe. Développe $C_i$ dans cette base et cherche un terme que l'on peut retirer en conservant la liberté et en contrôlant le poids.

#### Solution

**1.** Toute combinaison des $C_k$ pour $k<i$ a un produit scalaire nul avec $S_i$. Or $\langle C_i,S_i\rangle=1$. Donc $C_i$ est indépendant des cycles précédents. De plus, $C_1$ est non nul pour la même raison. Les $N$ cycles obtenus forment ainsi une base.

Un support à l'étape $i$ définit une forme linéaire qui annule tout l'espace engendré par le préfixe. Une valeur 1 certifie que le nouveau vecteur est en dehors de cet espace. Pour démontrer la liberté de la famille entière, on répète cet argument à chaque ajout.

**2.** Il existe une base de poids minimal par finitude. Montrons par récurrence qu'une telle base peut contenir $C_1,\ldots,C_i$. Soit $B$ une base minimale contenant $C_1,\ldots,C_{i-1}$. Dans l'expression de $C_i$ dans $B$, il existe un terme $D\in B$ de coefficient 1 vérifiant $\langle D,S_i\rangle=1$, puisque le produit scalaire de la somme vaut 1. Il est distinct des cycles du préfixe.

Deux propriétés sont nécessaires pour choisir $D$. Sa coordonnée non nulle dans le développement autorise le remplacement, car on pourra réexprimer $D$ à l'aide de $C_i$ et des vecteurs conservés. Son produit scalaire 1 rend la comparaison de poids possible. La linéarité donne un même $D$ satisfaisant ces deux propriétés.

La décomposition de $D$ en cycles élémentaires contient un cycle de produit scalaire 1 avec $S_i$ et de poids au plus $w(D)$, car les poids sont non négatifs. Le choix de $C_i$ implique $w(C_i)\le w(D)$. En remplaçant $D$ par $C_i$ dans $B$, on garde une base, car le coefficient de $D$ dans $C_i$ est 1. Son poids est au plus celui de $B$ et elle contient le préfixe prolongé. Au rang $N$, **la base calculée par `BaseMinimale1` est minimale**.

### Q2.3

> [!INDICATION]
> Écris les contraintes sur $S_i$ comme un système homogène. Identifie les seules coordonnées inconnues et compare leur nombre au nombre d'équations.

> [!INDICATION]
> Pour éviter de résoudre un nouveau système à chaque tour, conserve une famille de vecteurs qui vérifient déjà les anciennes contraintes.

> [!INDICATION]
> Au tour $i$, utilise le support choisi pour corriger un autre vecteur qui échoue à la nouvelle contrainte. Examine ensuite la liberté de la famille restante.

#### Solution

**1. (a)** On cherche un vecteur non nul à $N$ coordonnées sur les arêtes hors de l'arbre. La matrice $H$ est formée des $i-1$ vecteurs d'incidence donnés, restreints à ces arêtes. On résout le système homogène $Hx=0$ par pivot de Gauss sur $\mathbb F_2$. Il reste une colonne libre puisque $i-1<N$.

```text
Support(C[1], ..., C[i − 1])
    H ← matrice des i − 1 lignes C[k] restreintes aux colonnes 1 à N
    r ← 0
    pour j de 1 à N faire
        chercher une ligne h > r telle que H[h, j] = 1
        si une telle ligne existe alors
            r ← r + 1
            échanger les lignes r et h
            pivot[r] ← j
            pour h de r + 1 à i − 1 faire
                si H[h, j] = 1 alors
                    H[h] ← H[h] + H[r] sur F₂
    x ← vecteur de m zéros
    f ← une colonne de 1 à N absente de pivot[1..r]
    x[f] ← 1
    pour k de r à 1 en ordre décroissant faire
        j ← pivot[k]
        x[j] ← somme des H[k, l] × x[l] pour j < l ≤ N, sur F₂
    renvoyer x
```

Les opérations de ligne préservent le noyau, et la remontée satisfait les équations échelonnées, puisque l'opposé d'une somme est la somme elle-même dans $\mathbb F_2$. La coordonnée libre choisie assure que le support est non vide.

Sur un échelonnement homogène, le choix de toutes les variables libres à zéro donnerait le vecteur nul. Avec une variable libre mise à 1, les variables de pivot sont calculées en remontant parce que les coordonnées strictement à droite du pivot de la ligne sont déjà connues. Les $m-N$ coordonnées restantes correspondent à l'arbre et restent à zéro.

**1. (b)** La recherche des pivots et la remontée coûtent chacune $O((i-1)N)$. Il y a au plus $(i-1)^2$ additions de lignes de longueur $N$. L'initialisation de la sortie coûte $O(m)$. Le coût d'un appel est donc $O(m+(i-1)^2N)$. Pour $S_1$, on prend $\{a_1\}$. La somme sur les itérations est $O(Nm+N^4)$, donc **$O(m^4)$**.

Le premier calcul échelonne un système différent à chaque itération, alors que les équations antérieures sont conservées d'une étape à l'autre. Une famille indépendante de solutions de ce système antérieur peut être mise à jour en n'examinant que la contrainte nouvellement ajoutée.

**2. (a)** On part de $R_j^{(1)}=\{a_j\}$ et on pose $S_i=R_i^{(i)}$. À l'étape $i$, pour $j>i$, on définit

$$R_j^{(i+1)}=R_j^{(i)}+\langle C_i,R_j^{(i)}\rangle R_i^{(i)}$$

Les produits avec les cycles d'indice inférieur à $i$ restent nuls. Le produit avec $C_i$ s'annule par la relation $\langle C_i,R_i^{(i)}\rangle=1$. Une combinaison nulle des nouveaux supports a sur chaque ancien $R_j^{(i)}$ avec $j>i$ le même coefficient que sur le nouveau $R_j^{(i+1)}$. La liberté des anciens supports impose que ces coefficients soient nuls. Les nouveaux vecteurs sont donc libres, en particulier non nuls.

On peut voir le calcul comme un pivot du côté des colonnes. Le vecteur $R_i^{(i)}$ a une valeur 1 pour la nouvelle forme linéaire et une valeur 0 pour les anciennes. Ajouter ce vecteur à un support qui vaut 1 pour la nouvelle forme fait passer cette valeur à $1+1$, donc à zéro. Le nombre de vecteurs disponibles diminue exactement d'une unité par cycle choisi.

**2. (b)** Cette mise à jour s'intègre à l'algorithme comme suit.

```text
BaseMinimale1(G, T)
    pour j de 1 à N faire
        R[j] ← vecteur d'incidence de {a_j}
    pour i de 1 à N faire
        S[i] ← R[i]
        C[i] ← cycle de coût minimal de produit 1 avec S[i]
        pour j de i + 1 à N faire
            si produit(C[i], R[j]) = 1 alors
                R[j] ← R[j] + S[i] sur F₂
    renvoyer C
```

L'invariant précédent garantit la validité de chaque $S_i$. La Q2.1.2 et la finitude garantissent l'existence du cycle demandé. L'initialisation coûte $O(mN)$ et chaque mise à jour $O(m)$. Il y a $N(N-1)/2$ mises à jour à examiner. Le **coût des supports est $O(mN^2)$, donc $O(m^3)$**.

### Q2.4

> [!INDICATION]
> Dans le dessin, construis d'abord les liens qui restent dans chaque couche, puis ceux qui traversent d'une couche à l'autre.

> [!INDICATION]
> Pour une chaîne du graphe signé, suis la parité des changements de signe. En la projetant, quelles répétitions d'arêtes n'ont aucun effet sur cette parité ?

> [!INDICATION]
> Pour l'inégalité réciproque de 2(c), décompose un cycle admissible en cycles élémentaires. Cherche une composante dont le relèvement impose un changement de couche. Justifie pourquoi il faut examiner les différents sommets de départ.

#### Solution

**1.** Le dessin de $G$ est l'union de deux triangles ayant le sommet 1 en commun.

```text
    2 --- 3
     \   /
       1
     /   \
    4 --- 5
```

Le dessin de $G_i$ s'obtient en identifiant entre les quatre lignes ci-dessous les occurrences de $1^+$ et celles de $1^-$. Chaque trait est une arête de poids nul.

```text
1+ --- 2+ --- 3- --- 1-
1+ --- 3+ --- 2- --- 1-
1+ --- 4+ --- 5- --- 1-
1+ --- 5+ --- 4- --- 1-
```

Dans le dessin, la chaîne de $1^+$ à $1^-$ passant par $2^+$ et $3^-$ se projette sur le triangle $1,2,3,1$. L'arête $(2,3)$ est la seule arête de ce triangle qui change la couche, ce qui explique les signes aux extrémités. Les quatre arêtes incidentes à 1 se relèvent chacune à l'intérieur des deux couches.

**2. (a)** Projetons $\sigma$ sur $G$ en oubliant les signes. On obtient une chaîne fermée. Soit $C$ l'ensemble des arêtes parcourues un nombre impair de fois. Chaque arrivée à un sommet est compensée par un départ, donc chaque degré est pair dans $C$. La décomposition de Q2.1.3 en fait une union de cycles élémentaires disjoints en arêtes. Puisque la chaîne change de signe exactement lors du franchissement d'une arête de $S_i$, le passage de $+$ à $-$ donne $\langle C,S_i\rangle=1$. En particulier $C$ est non vide. Chaque arête de $C$ a été comptée au moins une fois dans $w(\sigma)$ et les poids sont non négatifs. Ainsi **$w(C)\le w(\sigma)$**.

**2. (b)** Le tableau des parités se calcule directement à partir des indices de la chaîne.

```text
CycleProjete(chaine, m)
    C ← tableau de m zéros
    pour j de 1 à longueur(chaine) faire
        k ← chaine[j]
        C[k] ← 1 − C[k]
    renvoyer C
```

Le **coût est $\Theta(m+\lambda)$**, avec $\lambda$ entrées dans `chaine`.

Inverser un bit à chaque lecture encode exactement la parité, même si une arête est empruntée en sens inverse lors d'un passage ultérieur. La projection peut faire coïncider deux sommets distincts du graphe signé. Elle peut donc produire une chaîne fermée qui repasse par un sommet, même en partant d'une chaîne élémentaire dans $G_i$.

**2. (c)** Posons $\Delta=\min_{t\in S}\delta(t^+,t^-)$. Pour tout $D\in\mathcal C(G)$ de produit 1 avec $S_i$, un de ses cycles élémentaires dans la décomposition en a aussi le produit 1. Ce cycle est de poids au plus $w(D)$. En le relevant depuis $t^+$ pour un de ses sommets $t$, on arrive à $t^-$ après un nombre impair de changements de signe. Le poids est conservé, d'où $\Delta\le w(D)$. D'après (a), la chaîne $\sigma$ de poids $\Delta$ fournit un $C$ admissible avec $w(C)\le\Delta$. **Ce $C$ est donc de poids minimal parmi les éléments de $\mathcal C(G)$ de produit 1 avec $S_i$.**

L'argument établit les deux sens de la réduction. Une chaîne entre les couches fournit un cycle admissible à un poids qui ne dépasse pas celui de la chaîne. Un cycle admissible fournit une chaîne entre les couches à partir d'un sommet bien choisi, via l'une de ses composantes élémentaires. Le minimum doit donc porter sur tous les sommets de départ.

**3. (a)** Les arêtes de $T$ donnent dans $G_i$ un arbre dans chaque couche et toute arête du support relie les deux couches. Les distances considérées sont donc finies.

```text
CycleMinimal(G, S_i)
    meilleure_distance ← +∞
    pour s de 1 à n faire
        (d, chaine) ← PlusCourteChaine(G, S_i, s)
        si d < meilleure_distance alors
            meilleure_distance ← d
            meilleure_chaine ← chaine
    renvoyer CycleProjete(meilleure_chaine, m)
```

La Q2.4.2(c) garantit la minimalité de la sortie. Le coût de la projection est absorbé par celui des appels, puisque la chaîne est fournie sous forme de tableau et que sa longueur est bornée par le coût de sa production. On obtient **$O(nm+n^2\log n)$** par cycle.

> [!PIEGE]
> Certains poids peuvent être nuls. Effacer les détours d'une chaîne de plus petit poids dans $G_i$ permet de choisir un chemin élémentaire de même poids. L'effacement des arêtes répétées dans la projection est une opération distincte et repose sur leur parité.

**3. (b)** Avec les mises à jour de Q2.3.2, le coût total vérifie

$$T_1=O(mN^2+Nnm+Nn^2\log n)$$

Dans cette partie $N\le m$ et $n\le m$, car $G$ est connexe et contient un cycle. Par conséquent

$$\boxed{T_1=O(m^3+mn^2\log n)}$$

### Q2.5

> [!INDICATION]
> Pour 1(a), coupe les matrices le long de la dimension commune, puis additionne des produits carrés. Pour 1(b), découpe la matrice triangulaire en quatre blocs et cherche d'abord à inverser ses blocs diagonaux.

> [!INDICATION]
> Pour 2, écris chaque nouveau support comme un ancien support augmenté d'une combinaison des $U_\ell$. Traduis les nouvelles contraintes en équations sur les coefficients et regarde où sont situés les derniers 1.

> [!INDICATION]
> Pour 3, traite le bloc gauche avant le bloc droit. Détermine quels supports du bloc gauche doivent servir à la mise à jour, puis compte le nombre de mises à jour et la taille des blocs à une même profondeur.

#### Solution

**1. (a)** On découpe les colonnes de $P$ et les lignes de $Q$ suivant les mêmes blocs de taille $p$. On complète le dernier bloc par des zéros si nécessaire. Le produit $PQ$ est la somme des $\lceil q/p\rceil$ produits carrés correspondants. Chaque produit coûte $O(p^\omega)$ et son addition au total coûte $O(p^2)$. Puisque $q\ge p$ et $\omega\ge 2$, le **coût est $O(qp^{\omega-1})$**.

Pour voir le découpage de 1(a), prends $p=2$ et $q=5$. La dimension commune est découpée en groupes de tailles 2, 2 et 1. Dans le dernier produit, la colonne de zéros à gauche et la ligne de zéros à droite préservent le terme correspondant au cinquième indice.

**1. (b)** On complète au besoin $P$ par un bloc identité diagonal pour atteindre la puissance de deux supérieure. La taille est alors inférieure à $2p$ si un complément est nécessaire. Pour une matrice triangulaire inférieure, l'identité suivante donne le calcul récursif de l'inverse, avec l'inversion scalaire en taille 1.

$$
\begin{pmatrix}
A & 0\\
B & D
\end{pmatrix}^{-1}
=
\begin{pmatrix}
A^{-1} & 0\\
-D^{-1}BA^{-1} & D^{-1}
\end{pmatrix}
$$

L'identité se vérifie par multiplication de blocs. Les blocs $A$ et $D$ sont triangulaires et héritent d'une diagonale sans zéros, donc sont inversibles. Dans le cas triangulaire supérieur, on transpose avant l'inversion puis on transpose le résultat. Pour une taille $h$ puissance de deux, l'inversion est de coût $I(h)\le 2I(h/2)+O(h^\omega)$. La somme par niveau est géométrique de raison $2^{1-\omega}<1$. On extrait l'inverse de la matrice de taille initiale et on le multiplie par $Q$. Le **coût total est $O(p^\omega)$**.

Dans le bloc inférieur gauche de la multiplication, le terme $BA^{-1}$ est annulé par le terme provenant de la multiplication du bloc inconnu par $D$. Cette équation explique le facteur $-D^{-1}$ placé à gauche. Le calcul par inversion est valable même au bord $\omega=2$, puisqu'il n'y a que deux sous-inversions diagonales.

**2. (a)** Pour $q=0$, il n'y a aucun support à transformer. Pour $q\ge 1$, définissons les deux matrices par

$$P_{r\ell}=\langle C_{p+r},U_\ell\rangle$$

$$Q_{rj}=\langle C_{p+r},V_j\rangle$$

Les indices $r,\ell,j$ vont de 1 à $q$. La matrice $P$ est triangulaire inférieure à diagonale 1, par les hypothèses sur les $U_\ell$. Soit $X$ la solution de $PX=Q$. On pose

$$W_j=V_j+\sum_{\ell=1}^{q}X_{\ell j}U_\ell$$

Les produits avec $C_1,\ldots,C_p$ sont nuls pour chaque terme. Pour $C_{p+r}$, le produit vaut $Q_{rj}+(PX)_{rj}$, donc zéro. La coordonnée $p+q+j$ de $V_j$ vaut 1 et aucun $U_\ell$ n'a de coordonnée non nulle au-delà de $p+q$. Ainsi $W_j$ est un support dont la dernière coordonnée non nulle est encore $p+q+j$.

Dans $P$, une ligne correspond à un cycle et une colonne à un support déjà choisi. Avec deux supports, la première ligne contient 1 puis 0, car le second support annule le premier cycle du bloc. Le coefficient sous le premier 1 peut être quelconque. Résoudre le système triangulaire revient à effectuer ensemble les éliminations nécessaires sur la moitié droite.

> [!METHODE]
> Observe la coordonnée du dernier 1 avant de mettre un support à jour. Une combinaison de supports dont les derniers 1 sont plus à gauche ne change pas cette coordonnée. Cet invariant fournit à la fois la non-nullité et la structure qui sera nécessaire au niveau récursif suivant.

**2. (b)** Notons $\mathbf U$ et $\mathbf V$ les matrices $m\times q$ des colonnes de supports, et $D$ la matrice $q\times m$ des lignes $C_{p+1},\ldots,C_{p+q}$. L'algorithme `MiseAJour` calcule $P=D\mathbf U$ et $Q=D\mathbf V$ par 1(a), puis résout $PX=Q$ par 1(b). Il renvoie les colonnes de

$$\mathbf W=\mathbf V+\mathbf U X$$

Pour le dernier produit, on découpe les lignes de $\mathbf U$ en blocs de $q$ lignes, avec un complément par zéros au besoin. On effectue ainsi $\lceil m/q\rceil$ produits carrés de taille $q$. Les trois produits coûtent $O(mq^{\omega-1})$, la résolution coûte $O(q^\omega)$ et l'addition $O(mq)$. Pour $q\ge 1$, puisque $q\le m$ et $\omega\ge 2$, le **coût total est $O(mq^{\omega-1})$**.

**3. (a)** On utilise un tableau de supports $R$ initialisé par les singletons $\{a_j\}$. `Traiter(p, r)` traite les indices $p+1,\ldots,p+r$, dans l'ordre, et ne modifie dans $R$ que les cases de ce bloc. Les tableaux $C$ et $S$ consignent les cycles et les supports choisis.

```text
BaseMinimale2(G, T)
    pour j de 1 à N faire
        R[j] ← vecteur d'incidence de {a_j}
    Traiter(0, N)
    renvoyer C

Traiter(p, r)
    si r = 1 alors
        i ← p + 1
        S[i] ← R[i]
        C[i] ← CycleMinimal(G, S[i])
    sinon
        q ← r / 2
        Traiter(p, q)
        U ← S[p + 1 .. p + q]
        V ← R[p + q + 1 .. p + 2q]
        W ← MiseAJour(p, q, C[p + 1 .. p + q], U, V)
        R[p + q + 1 .. p + 2q] ← W
        Traiter(p + q, q)
```

Pour suivre la récursion, pense à quatre positions. Après le traitement des positions 1 et 2, les supports sélectionnés pour ces positions servent à corriger ceux des positions 3 et 4 ensemble. À l'intérieur du bloc gauche, le support sélectionné en position 1 a déjà pu servir à modifier celui de la position 2. La mise à jour du bloc droit utilise bien les supports finaux de ces deux positions.

**3. (b)** À l'entrée de `Traiter(p, r)`, le support $R[j]$ a sa dernière coordonnée non nulle en $j$ et annule les $p$ cycles déjà choisis. Cette propriété est vraie à la racine, puis à l'entrée du fils gauche. Après cet appel, les supports $U$ effectivement choisis annulent chacun les cycles précédant leur indice et ont un produit 1 avec leur propre cycle. La moitié droite $V$ n'a pas encore changé et annule les $p$ premiers cycles. Les conditions de Q2.5.2 sont réunies, et `MiseAJour` rétablit l'invariant pour le fils droit. À chaque feuille, le support est non nul et le cycle est de poids minimal pour ce support. Les feuilles réalisent donc une exécution de `BaseMinimale1` dans l'ordre des indices. **La correction résulte de Q2.2.**

Les recherches se font aux feuilles et les mises à jour aux nœuds internes. Lorsque la profondeur augmente d'un cran, le nombre de nœuds double et la taille des matrices est divisée par deux. Avec la majoration uniforme en $q^{3/2}$, le coût total à ce niveau diminue donc d'un facteur $2^{-1/2}$. Cette majoration laisse la preuve valable pour toutes les valeurs de $\omega$ autorisées.

Pour sommer les mises à jour, on utilise $q^{\omega-1}\le q^{3/2}$ pour $q\ge1$, puisque $\omega<2{,}39<5/2$. À la profondeur $d$, il y a $2^d$ mises à jour avec $q=N/2^{d+1}$. Leur coût cumulé à ce niveau est $O(mN^{3/2}2^{-d/2})$. La somme est $O(mN^{3/2})$. Comme $N\le m$ et $\sqrt m\le n$, elle est $O(m^2n)$. L'initialisation en $O(mN)$ est absorbée dans cette borne. Les $N$ appels à `CycleMinimal` coûtent au total $O(Nnm+Nn^2\log n)$. En réunissant les deux contributions,

$$\boxed{T_2=O(m^2n+mn^2\log n)}$$

## Bilan

- **Parcours et arbres.** Mémorise un père au moment de la découverte et justifie les invariants de connexité et d'absence de cycle. Dans une énumération, compte aussi le coût d'écriture. Q1.3 montre comment obtenir un temps proportionnel à la taille des cycles produits après un parcours initial.
- **Parité et algèbre linéaire.** Entraîne-toi à passer de la différence symétrique au calcul sur $\mathbb F_2$, puis à traduire des contraintes d'orthogonalité en système homogène. Refaire Q2.2 avec des poids égaux permet de vérifier que la preuve d'échange accepte les ex æquo.
- **Plus courts chemins.** Le graphe signé associe un bit de parité à chaque sommet. Le même principe de duplication est transposable aux problèmes de chemin qui mémorisent une information binaire. Revoir la différence entre une chaîne fermée, son vecteur de parité et un cycle élémentaire.
- **Complexité de la récursion.** Écris l'invariant d'entrée du bloc, puis isole les coûts des feuilles et des mises à jour. Refaire Q2.5 pour huit supports aide à vérifier l'ordre des appels et le nombre de mises à jour à chaque profondeur.

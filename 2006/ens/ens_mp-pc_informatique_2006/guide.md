# ENS MP-PC — Informatique 2006 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L’épreuve dure quatre heures et comporte trois parties. La première étudie le tri topologique et deux algorithmes de fermeture réflexive transitive. La deuxième caractérise les ensembles de portes capables de calculer toutes les fonctions booléennes. La troisième construit un circuit d’accessibilité et établit des bornes inférieures de taille.

Les premières questions de chaque partie se prêtent à un démarrage rapide. Q1.1–Q1.3 demandent de manipuler les listes et les rangs. Q2.1 et Q2.3 font intervenir des tables de vérité et des arbres de portes. Q3.1 donne une construction de circuit à partir d’un calcul matriciel. En quatre heures, on peut traiter ces étapes puis revenir aux preuves plus longues de Q1.5 et Q3.3–Q3.5. La partie 2 reste abordable dès que la définition d’un ordre topologique est acquise. Dans la partie 3, Q3.1 puis Q3.5 se traitent sans résoudre les questions d’élimination de portes.

Pour chaque question, cherchez d’abord les objets à conserver au cours du raisonnement. Dans la partie 1, ce sont souvent des invariants de boucle. Dans les deux autres, suivez les signaux et le nombre de portes en jeu. Les questions de construction et les questions de minoration demandent des justifications différentes. Une construction impose de préciser les branchements et leurs coûts. Une minoration doit valoir pour tout circuit qui calcule la fonction.

## 1 — Ordre topologique et applications

Dans cette partie, on note $n=|S|$, $m=|A|$ et $m^-=|A^-|$. Le pseudo-code reprend les tableaux indexés à partir de 1 et les primitives de listes de l’énoncé.

**Rappel de cours.** Une liste d’adjacence permet de parcourir les arcs en un temps proportionnel à leur nombre, auquel s’ajoute le balayage des cases du tableau. Ajouter un élément en tête est une opération de coût constant. Un ordre topologique classe les sommets avant tous leurs descendants. Il donne deux parcours complémentaires. Avec les rangs croissants, on retire les entrées au fur et à mesure. Avec les rangs décroissants, on commence par les sorties et on dispose déjà des résultats calculés chez les fils.

### Q1.1

> [!INDICATION]
> Parcourez les deux graphes à partir de leurs entrées. Pour passer d’une liste de sommets au tableau demandé, repérez ce que représente l’indice d’une case.

> [!INDICATION]
> Pour l’existence dans un graphe sans cycle, essayez de remonter de parent en parent. Pour coder l’inverse, profitez du fait que chaque rang apparaît une seule fois.

#### Solution

**1.** Dans le graphe de gauche, la lecture par rang croissant est $3,2,4,1$. Les arcs sont $3\to4$, $3\to2$, $2\to4$, $2\to1$ et $4\to1$. Ils vont tous d’un rang inférieur à un rang supérieur. Dans le graphe de droite, les arcs sont $1\to6$, $2\to6$, $3\to5$, $4\to5$, $5\to7$ et $6\to7$. Les deux tableaux d’ordre sont donc

$$\boxed{o_{\mathrm{gauche}}=[4,2,1,3]}$$

$$\boxed{o_{\mathrm{droite}}=[1,2,3,4,5,6,7]}$$

**2.** Si un ordre topologique existe, les rangs croissent strictement le long de tout chemin. Un cycle ramènerait au rang de départ, ce qui est impossible.

Réciproquement, un graphe non vide sans cycle possède une entrée. Si chaque sommet avait un parent, on pourrait remonter indéfiniment de parent en parent. Comme le graphe est fini, un sommet se répéterait et fournirait un cycle. On place une entrée au premier rang puis on la supprime. Le graphe restant est sans cycle et, par récurrence sur son nombre de sommets, admet un ordre topologique. On décale ses rangs d’une unité. L’ordre obtenu respecte aussi les arcs issus de l’entrée supprimée.

**3.** On place chaque sommet à la case donnée par son rang. La bijectivité de $o$ assure qu’on remplit chaque case une fois.

```text
Fonction Inverse(o)
    n ← taille(o)
    inv ← CréerTableau(0, n)
    Pour i de 1 à n Faire
        inv[o[i]] ← i
    Fin Pour
    Renvoyer inv
Fin Fonction
```

La création du tableau et son remplissage coûtent **$O(n)$**.

> [!PIEGE]
> La suite dans laquelle on visite les sommets représente $o^{-1}$. Dans le graphe de gauche, le sommet 3 arrive en premier, donc la case 3 du tableau $o$ contient 1. Pour vérifier un tableau, contrôlez d’abord qu’il contient une fois chaque rang puis testez les inégalités sur les arcs.

### Q1.2

> [!INDICATION]
> Relisez chaque arc du point de vue de son extrémité. Cela donne à la fois une liste à enrichir et un compteur auquel cet arc contribue.

> [!INDICATION]
> Après avoir placé une entrée, demandez-vous quels degrés du graphe restant ont changé et à quel moment il faut enregistrer les nouvelles entrées.

#### Solution

**1.** Chaque arc de $i$ vers $j$ donne une occurrence de $i$ dans la liste des parents de $j$.

```text
Fonction Parents(t)
    n ← taille(t)
    u ← CréerTableau(nil, n)
    Pour i de 1 à n Faire
        l ← t[i]
        Tant que l ≠ nil Faire
            j ← tête(l)
            u[j] ← concat(i, u[j])
            l ← queue(l)
        Fin Tant que
    Fin Pour
    Renvoyer u
Fin Fonction
```

Une liste d’adjacence est sans répétition, donc une liste de parents l’est aussi. Le coût est **$O(n+m)$**.

**2.** Après `Parents(t)`, un balayage des listes donne leurs longueurs, qui sont les degrés entrants. Construction comprise, le coût est $O(n+m)$. À partir de ce tableau, on construit la liste des entrées en préfixant les sommets de degré nul lors d’un balayage en $O(n)$. Le calcul de cette liste à partir de $t$ coûte donc **$O(n+m)$**.

**3.** On conserve les degrés entrants du graphe résiduel et une pile des sommets encore présents de degré résiduel nul. Initialement, la pile contient toutes les entrées. À chaque retrait d’un sommet $i$, on lui attribue le prochain rang. On décrémente le degré résiduel de ses fils et on empile chacun d’eux lorsqu’il atteint zéro. Le retrait d’un sommet respecte tous ses arcs entrants car ses parents ont déjà été numérotés. Si la pile se vide alors qu’il reste des sommets, le graphe résiduel est non vide et sans entrée. Il contient donc un cycle par Q1.1. Chaque sommet est empilé au plus une fois et chaque arc est examiné au plus une fois. **On obtient un ordre topologique ou un constat de cycle en $O(n+m)$.**

> [!METHODE]
> L’invariant de la pile porte sur le graphe résiduel. Lorsqu’un sommet est retiré, seuls les degrés de ses fils changent. Ainsi un fils de deux entrées n’est disponible qu’après le traitement de la seconde. Un balayage de toutes les listes à chaque extraction perdrait le coût linéaire.

### Q1.3

> [!INDICATION]
> Vous disposez d’une insertion rapide en tête de liste. Quel ordre de traitement des destinations permet de s’en servir pour obtenir une liste croissante chez chaque origine ?

#### Solution

On calcule les parents avant de remplacer les listes de $t$. On traite les destinations par rang décroissant et on les ajoute en tête des listes de leurs parents. Toute destination nouvellement insérée a un rang inférieur aux rangs de celles déjà présentes dans la liste.

```text
Fonction TriSuccesseurs(o, t)
    n ← taille(t)
    p ← Parents(t)
    inv ← Inverse(o)
    Pour i de 1 à n Faire
        t[i] ← nil
    Fin Pour
    Pour rang de n à 1 Faire
        j ← inv[rang]
        l ← p[j]
        Tant que l ≠ nil Faire
            i ← tête(l)
            t[i] ← concat(j, t[i])
            l ← queue(l)
        Fin Tant que
    Fin Pour
    Renvoyer t
Fin Fonction
```

Chaque arc est utilisé une fois après le calcul des parents. **Le coût total est $O(n+m)$.**

> [!METHODE]
> Changez le parcours global quand une contrainte d’ordre est la même pour toutes les listes. Ici, on trie implicitement leurs éléments par la visite des destinations. Un même passage dans l’ordre des rangs profite à tous les parents de la destination. Cette technique évite de comparer entre eux les éléments d’une liste d’adjacence.

Pour Q1.4 et Q1.5, la numérotation est elle-même un ordre topologique et les listes d’adjacence sont triées par indice croissant, comme dans l’énoncé.

### Q1.4

> [!INDICATION]
> Numérotez les itérations de la plus grande à la plus petite. Pour tracer les listes, suivez l’effet de chaque préfixage et relisez la boucle de remise à zéro avant de passer à l’itération suivante.

> [!INDICATION]
> Avant l’examen d’un fils, interprétez une marque vraie. Si ce fils est déjà accessible par un premier arc différent, que pouvez-vous dire de ses descendants ?

> [!INDICATION]
> Pour estimer le nombre d’arcs irréductibles, comparez les indices des parents d’un sommet. Pour obtenir beaucoup de tels arcs, cherchez un graphe où un détour est impossible.

#### Solution

**1.** Le graphe de la page 3 donne les listes triées $[2,3,4]$, $[3,4]$, $[4,5]$, $[5]$ et $[]$, dans cet ordre. Voici les états avant l’exécution du corps de la boucle externe et à la fin. On lit la ligne 25 comme la remise à `faux` de la case `Q[k]`.

| État | `R[1]` | `R[2]` | `R[3]` | `R[4]` | `R[5]` | `Q` |
|---|---|---|---|---|---|---|
| Entrée pour $i=5$ | [] | [] | [] | [] | [] | Tout faux |
| Entrée pour $i=4$ | [] | [] | [] | [] | [5] | Tout faux |
| Entrée pour $i=3$ | [] | [] | [] | [5, 4] | [5] | Tout faux |
| Entrée pour $i=2$ | [] | [] | [4, 5, 3] | [5, 4] | [5] | Tout faux |
| Entrée pour $i=1$ | [] | [3, 5, 4, 2] | [4, 5, 3] | [5, 4] | [5] | Tout faux |
| Fin | [2, 4, 5, 3, 1] | [3, 5, 4, 2] | [4, 5, 3] | [5, 4] | [5] | Tout faux |

**2.** On raisonne par récurrence sur $i$ décroissant. Chaque fils $j$ est d’indice supérieur à $i$, donc `R[j]` représente déjà tous les sommets accessibles depuis $j$, y compris $j$. Au cours du balayage des fils, `R[i]` contient $i$ et l’union des listes d’accessibilité des fils déjà examinés. Les cases vraies de `Q` marquent exactement les éléments de cette liste. C’est vrai avant le premier fils. Si $j$ est déjà marqué, il est atteint par un fils précédent, lequel atteint par transitivité tous les éléments de `R[j]`. Si $j$ est absent, le balayage de `R[j]` préfixe et marque ses seuls éléments encore absents. L’invariant est donc préservé dans les deux cas. En fin de boucle, on a atteint exactement les sommets accessibles depuis $i$ et on efface toutes les marques grâce à `R[i]`. **Le tableau `R` décrit $G^*$ sans répétition.**

**3.** Chaque sommet interne $v$ possède une arête entrante dans $A^-$. En effet, pour son parent $u$ de plus grand indice, un détour de $u$ à $v$ se terminerait par un arc issu d’un parent d’indice strictement supérieur à $u$. En choisissant une telle arête par sommet interne, on obtient des arêtes distinctes. Chaque couple de $A^*$ hors diagonale a pour extrémité un sommet interne. Ainsi,

$$\boxed{|A^*|\le n m^-+n}$$

Quand le fils $j$ est examiné, il est marqué si et seulement s’il est accessible depuis un fils précédent $\ell$. Tout détour de $i$ vers $j$ commence en effet par un fils $\ell<j$ et, réciproquement, une telle accessibilité fournit un détour. Les lignes 10–18 sont donc exécutées exactement pour les arêtes de $A^-$. Leur coût est au plus $O(nm^-)$. Le reste coûte $O(n+m+|A^*|)$, en incluant le balayage des listes et la remise à zéro des marques. Comme $A\subseteq A^*$, **le coût total est $O(n(1+m^-))$.**

**4.** On répartit les sommets sur deux niveaux de tailles $\lfloor n/2\rfloor$ et $\lceil n/2\rceil$. On relie chaque sommet du premier niveau à chacun du second. Tout chemin a au plus une arête, donc

$$|A^-|=\lfloor n/2\rfloor\lceil n/2\rceil$$

Cette quantité est d’ordre $n^2$. **Aucun exposant $\alpha<2$ ne donne de majoration universelle de la forme demandée.**

> [!METHODE]
> Dans la trace pour $i=3$, le premier fils est 4 et sa liste a pour tête 5. On ajoute donc 5 en tête de $[3]$, puis 4 en tête. Au passage du deuxième fils, 5 est déjà marqué. Cet exemple donne à la fois l’ordre exact des préfixages et la raison pour laquelle l’algorithme saute la fusion de certaines listes.

> [!PIEGE]
> La boucle extérieure initialise le résultat d’un sommet à sa liste singleton. Cela enregistre le chemin de longueur nulle. Les marques décrivent la liste de l’itération en cours. Si elles survivaient à l’itération suivante, un sommet pourrait être considéré comme déjà atteint depuis la mauvaise origine.

### Q1.5

> [!INDICATION]
> Pour fabriquer les chaînes, partez d’un sommet libre et prolongez le chemin. Si deux chaînes produites pouvaient fusionner, regardez où leur union passe pour la première fois de l’une à l’autre.

> [!INDICATION]
> Une fois atteint un sommet dans une chaîne, suivez les arcs du chemin qui la définit. Demandez-vous quelle information minimale enregistre alors tous les sommets atteignables dans cette chaîne.

> [!INDICATION]
> Dans le balayage des fils d’un sommet, distinguez les minima dus aux fils déjà trouvés du cas où le sommet est atteint par réflexivité.

#### Solution

**1.** On parcourt les sommets dans l’ordre croissant. À chaque sommet encore libre, on ouvre une chaîne qu’on prolonge tant que son dernier sommet possède un fils libre. On choisit le fils libre de plus petit indice grâce à la liste triée. Les chaînes sont construites à l’envers, puis inversées par préfixage. Le tableau provisoire peut contenir $n$ cases. À la fin, on recopie ses $k$ premières cases dans un tableau de taille $k$.

```text
Fonction Chaines(t)
    n ← taille(t)
    pris ← CréerTableau(faux, n)
    listes ← CréerTableau(nil, n)
    k ← 0
    Pour i de 1 à n Faire
        Si non pris[i] Alors
            k ← k + 1
            envers ← nil
            j ← i
            Tant que j ≠ 0 Faire
                pris[j] ← vrai
                envers ← concat(j, envers)
                l ← t[j]
                Tant que l ≠ nil et pris[tête(l)] Faire
                    l ← queue(l)
                Fin Tant que
                Si l = nil Alors
                    j ← 0
                Sinon
                    j ← tête(l)
                Fin Si
            Fin Tant que
            Tant que envers ≠ nil Faire
                listes[k] ← concat(tête(envers), listes[k])
                envers ← queue(envers)
            Fin Tant que
        Fin Si
    Fin Pour
    résultat ← CréerTableau(nil, k)
    Pour h de 1 à k Faire
        résultat[h] ← listes[h]
    Fin Pour
    Renvoyer résultat
Fin Fonction
```

Le `et` du test est évalué de gauche à droite avec court-circuit. On marque chaque sommet une fois et on parcourt au plus une fois sa liste d’adjacence. **Le coût est $O(n+m)$.**

Supposons que l’union de deux chaînes soit une chaîne. Son chemin suit l’ordre croissant et commence dans la chaîne créée la première, car celle-ci part du plus petit des deux minima. Soit $u\to v$ l’arc du premier passage vers la seconde chaîne. Lors de la construction de la première, $v$ était libre. Si $u$ terminait cette première chaîne, on aurait pu la prolonger par $v$. Sinon, son successeur dans la première chaîne est d’indice supérieur à $v$ selon l’ordre de l’union. La règle du plus petit fils libre aurait exclu ce choix. Les deux cas sont contradictoires.

**2(a).** Tout arc de $A$ peut être remplacé par un chemin d’arêtes de $A^-$. On le démontre par récurrence sur l’écart entre les indices de ses extrémités. Un arc réductible possède un détour dont chaque arc a un écart strictement inférieur. Par ailleurs, les sommets d’une chaîne atteints depuis $i$ forment un suffixe de cette chaîne, car depuis son premier sommet atteint on peut suivre les arcs de la chaîne.

Si $i$ appartient à $S_h$, il est le plus petit de ses sommets accessibles puisque les indices augmentent le long des chemins. Dans ce cas,

$$R(h,i)=i$$

Si $i$ n’appartient pas à $S_h$, tout chemin de $i$ vers $S_h$ peut commencer par un arc de $A^-$. Avec la convention $\min\varnothing=n+1$, on obtient

$$R(h,i)=\min_{(i,j)\in A^-}R(h,j)$$

**2(b).** Si $(i,j)$ est réductible, on prend un détour et on remplace ses arcs par des chemins d’arêtes irréductibles. Le premier fils $\ell$ satisfait $\ell<j$ et atteint $j$, donc $\ell\in B$ et $r\le j$. Réciproquement, si $r\le j$, un $\ell\in B$ atteint le sommet d’indice $r$ dans la chaîne de $j$. Il peut suivre la chaîne jusqu’à $j$. Comme $\ell<j$, le chemin qui commence par $i\to\ell$ a au moins deux arcs. On a donc **l’équivalence entre l’irréductibilité de l’arc et l’inégalité $j<r$.**

**2(c).** On traite les colonnes de $R$ par $i$ décroissant. Lorsqu’on examine le fils $j$, le tableau provisoire $T$ contient les minima par chaîne dus aux fils irréductibles précédemment lus. On teste l’irréductibilité avec $T[C[j]]$ et on ne fusionne une colonne que si le test réussit. On ajoute le cas réflexif après le balayage.

```text
Fonction MinimaChaines(t, chaînes)
    n ← taille(t)
    k ← taille(chaînes)
    C ← CréerTableau(0, n)
    Pour h de 1 à k Faire
        l ← chaînes[h]
        Tant que l ≠ nil Faire
            C[tête(l)] ← h
            l ← queue(l)
        Fin Tant que
    Fin Pour
    R ← CréerTableau(nil, n)
    Pour i de n à 1 Faire
        T ← CréerTableau(n + 1, k)
        l ← t[i]
        Tant que l ≠ nil Faire
            j ← tête(l)
            Si j < T[C[j]] Alors
                Pour h de 1 à k Faire
                    T[h] ← min(T[h], R[j][h])
                Fin Pour
            Fin Si
            l ← queue(l)
        Fin Tant que
        T[C[i]] ← i
        R[i] ← T
    Fin Pour
    Renvoyer R
Fin Fonction
```

Ici `R[i][h]` représente $R(h,i)$. Le calcul de $C$ prend $O(n+k)$, l’initialisation des colonnes $O(nk)$, le balayage des arcs $O(m)$ et les fusions $O(km^-)$. **Le coût est $O(m+k(n+m^-))$ pour un graphe non vide.**

**3.** On calcule les chaînes puis les minima. En parcourant les listes de chaînes, on mémorise pour chaque $j$ un pointeur vers le suffixe qui commence en $j$. Pour chaque $i$ et chaque $h$ dont le minimum $R(h,i)$ est au plus $n$, on parcourt le suffixe correspondant et on ajoute ses sommets à la liste d’adjacence de $i$ dans $G^*$. La propriété de suffixe donne l’exactitude et la disjonction des chaînes garantit l’absence de répétition. Le décodage coûte $O(nk+|A^*|)$. Chaînes comprises, **le coût total est $O(m+k(n+m^-)+|A^*|)$**.

> [!PIEGE]
> Deux chaînes pourraient s’entrelacer en ordre croissant. C’est la raison pour laquelle la preuve de minimalité examine le premier passage d’une chaîne à l’autre. Cette propriété porte sur la fusion de deux chaînes produites et laisse ouverte la possibilité de réarranger plusieurs chaînes pour obtenir une partition plus petite.

> [!METHODE]
> À l’intérieur d’une colonne, le test pour l’arc $i\to j$ porte sur les chemins qui ont déjà pris leur premier arc. Si on inscrivait $i$ dans le minimum de sa propre chaîne dès le début, un arc vers cette même chaîne serait déclaré réductible sur la foi du minimum réflexif, qui n’atteste aucun détour. En fin de colonne, la concaténation des suffixes permet de produire les listes explicites. Ce décodage doit prendre au moins le temps d’écrire les $|A^*|$ éléments du résultat.

## 2 — Fonctions booléennes et circuits booléens

**Rappel de cours.** Une table de vérité binaire contient quatre valeurs. Un littéral est une variable ou sa négation. Fixer certaines variables revient à sélectionner une tranche de la table, tandis que mettre deux variables à égalité revient à en lire la diagonale. Pour une fonction affine, le XOR joue le rôle d’addition modulo 2. Il permet de représenter une négation et d’annuler deux occurrences d’une même variable.

Un circuit décrit par un graphe sans cycle se calcule dans l’ordre topologique. La sortie d’une porte peut alimenter plusieurs portes. La taille compte les portes internes une seule fois et la profondeur mesure la longueur du plus long enchaînement de dépendances.

### Q2.1

> [!INDICATION]
> Pour reconnaître un ET signé, repérez les valeurs des entrées qui rendent vrais les deux littéraux. Puis examinez l’effet du signe appliqué au résultat.

> [!INDICATION]
> Pour les fonctions affines, énumérez les supports possibles. Pour la dernière sous-question, commencez par calculer l’expression avant le signe extérieur.

#### Solution

**1.** La conjonction $x_1^a\wedge x_2^b$ vaut 1 uniquement en $(a,b)$. Après application du signe $c$, cette case vaut $c$ et les trois autres valent $\neg c$. **Les huit fonctions de type ET sont les tables ayant exactement un 1 ou exactement un 0.** Les deux fonctions de type XOR sont $x_1\oplus x_2$ et sa négation. Elles ont chacune deux 1 et deux 0. **Les deux types sont disjoints.**

**2.** La négation d’un bit $u$ s’écrit $1\oplus u$. Le XOR et sa négation sont donc affines, avec support $\{1,2\}$. Les autres supports, de cardinal 0 ou 1, donnent **les deux constantes, les deux projections et leurs négations**. La liste des huit fonctions affines est ainsi complète.

**3.** Pour $x_1=\neg a$, le premier littéral vaut 0. On obtient

$$\boxed{(x_1^a\wedge x_2^b)^c=\neg c}$$

Pour $x_1=x_2$, le XOR des deux bits vaut 0. On obtient

$$\boxed{(x_1\oplus x_2)^a=\neg a}$$

> [!METHODE]
> Compter les 1 permet de classer les tables de type ET. Le critère est invariant si l’on permute les entrées ou si on en nie une, puisque ces opérations permutent simplement les quatre cases. Nier la sortie remplace le nombre de 1 par son complément à 4. Ces observations resserviront en Q3.4.

### Q2.2

> [!INDICATION]
> Pour la récurrence, coupez la table en deux en fixant la dernière variable à chacun de ses deux états. Comparez le rôle d’une même coordonnée dans les deux tranches.

> [!INDICATION]
> Pour la monotonie, décomposez une comparaison $u\le v$ en une suite de comparaisons où une seule coordonnée change.

#### Solution

**1.** Pour $n=2$, les huit tables affines et les huit tables de type ET couvrent les seize possibilités. Pour $n>2$, on examine les deux tranches $f_b$ obtenues en fixant $x_n$ à $b$, avec $b\in\{0,1\}$. Si l’une des tranches est non affine, l’hypothèse de récurrence s’y applique.

Sinon les deux tranches sont affines. Si elles ont le même support, elles ne diffèrent éventuellement que par leur constante, et $f$ s’écrit

$$f(x)=f_0(x_1,\ldots,x_{n-1})\oplus\bigl((f_0(0)\oplus f_1(0))\wedge x_n\bigr)$$

Cette expression est affine puisque le coefficient de $x_n$ est constant, ce qui contredit l’hypothèse. On choisit donc une coordonnée $x_i$ dans la différence symétrique des deux supports et on fixe à 0 toutes les autres variables sauf $x_n$. La restriction dépend de $x_i$ pour une valeur de $x_n$ seulement. Cela exclut une fonction affine binaire, pour laquelle l’effet de changer $x_i$ est constant. **La restriction est de type ET par le cas $n=2$.**

**2.** Puisque $f$ est non monotone, il existe $u\le v$ avec $f(u)=1$ et $f(v)=0$. On passe de $u$ à $v$ en mettant à 1 une coordonnée à la fois. Il existe deux étapes consécutives où $f$ passe de 1 à 0. Si $i$ est la coordonnée modifiée à cette étape, on fixe toutes les autres aux valeurs communes de ces deux étapes. **La restriction obtenue est $x_i\mapsto\neg x_i$.**

> [!METHODE]
> Dans une fonction affine, changer une coordonnée modifie toujours la sortie si cette coordonnée appartient au support, et la laisse toujours inchangée sinon. On peut donc lire le support dans la table en comparant la valeur au tuple nul à sa valeur sur chacun des tuples de poids 1. Pour déceler la non-affinité, cherchez une coordonnée dont l’effet change d’une tranche à l’autre.

### Q2.3

> [!INDICATION]
> Suivez vers l’amont les deux arcs entrant dans la porte entourée. Pour tester une affectation, commencez par tester chaque coordonnée isolément.

> [!INDICATION]
> Quand un ET ou un OU doit combiner beaucoup de résultats, construisez deux sous-circuits de taille voisine. Pour une fonction quelconque, repérez quelles lignes de sa table doivent être reconnues.

#### Solution

**1.** Dans la figure, la porte ET de gauche reçoit $x_1$ et $x_2$. L’autre porte ET reçoit $x_3$ ainsi que le OU de $x_1$ et $x_2$. Le sommet entouré deux fois calcule la fonction $f$ donnée par

$$\boxed{f(x_1,x_2,x_3)=(x_1\wedge x_2)\vee\bigl((x_1\vee x_2)\wedge x_3\bigr)}$$

C’est la fonction majorité de trois bits.

**2.** À l’entrée $y$, le circuit teste, pour chaque $i$, si $y_i=x_i$. Le littéral vaut $y_i$ si $x_i=1$ et $\neg y_i$ sinon. Le ET de ces $n$ littéraux vaut 1 exactement lorsque $y=x$. Pour le calculer, on coupe la liste des littéraux en deux blocs de tailles aussi proches que possible et on combine récursivement leurs résultats par un ET. L’arbre possède $n-1$ portes ET et sa hauteur est au plus $\lceil\log_2 n\rceil$. La production des littéraux ajoute au plus $n$ portes et une couche de profondeur. **On obtient une taille $O(n)$ et une profondeur $O(\log n)$ asymptotiquement**, avec une profondeur au plus $1+\lceil\log_2 n\rceil$ pour tout $n\ge1$.

**3.** Soit $E$ l’ensemble des affectations $x$ pour lesquelles $f(x)=1$, de cardinal $r$. On prend le OU des fonctions $f_x$ pour $x\in E$, dans un arbre équilibré. Si $r=0$, on applique la porte constante unaire 0 à une entrée. Si $r\ge1$, on peut partager les négations des entrées entre les différents termes. On utilise au plus $n+r(n-1)+(r-1)$ portes et une profondeur au plus $1+\lceil\log_2 n\rceil+\lceil\log_2 r\rceil$. **Pour toute fonction, cette construction donne une taille $O(n2^n)$ et une profondeur $O(n)$.**

> [!METHODE]
> Un arbre équilibré et une chaîne de portes binaires combinent $n$ littéraux avec le même nombre de portes ET. La différence porte sur la profondeur. L’arbre ne requiert qu’un nombre logarithmique de niveaux, car on divise par deux la longueur de la liste à chaque étape de la construction. La même idée s’applique au OU des termes.

### Q2.4

> [!INDICATION]
> Pour la nécessité, cherchez quelles propriétés passent des entrées et des portes à la fonction calculée. Pour construire une identité interne, partez d’un circuit unaire déjà imposé par la complétude.

> [!INDICATION]
> Dans la réciproque, examinez les deux valeurs d’une porte le long de sa diagonale. Puis demandez-vous comment câbler plusieurs occurrences d’une même valeur avec des parents distincts.

> [!INDICATION]
> Pour les deux dernières conditions, exploitez un couple de tuples complémentaires, puis réutilisez la spécialisation des fonctions non affines.

#### Solution

**1.** Q2.3.3 établit la complétude de $\{0,1,\vee,\wedge,\neg\}$. **L’ensemble $\{\wedge,\neg\}$ est complet et minimal pour l’inclusion.** On réalise le OU par De Morgan et la constante 0 par $x\wedge\neg x$. On obtient la constante 1 en niant cette dernière. Au besoin, deux négations successives produisent un nouveau sommet de même valeur. Cela permet d’alimenter deux ports par des sommets distincts même quand on veut y présenter le même signal. On peut ainsi réaliser chaque porte de la construction de Q2.3.3. Une famille réduite à $\wedge$ préserve la monotonie. Une famille réduite à $\neg$ produit seulement des fonctions dépendant d’au plus une entrée. Aucune des deux familles réduites n’est complète.

**2(a).** Les cinq propriétés suivantes sont vérifiées par les projections. Préserver 0 ou 1 revient à faire circuler la même constante sur chaque fil quand toutes les entrées la reçoivent. La monotonie se propage porte par porte en comparant deux affectations ordonnées. Pour l’auto-adjonction, complémenter toutes les entrées complémente les signaux reçus par chaque porte, donc leur résultat. Une composition affine reste affine par substitution de XOR de variables et de constantes. Si toutes les portes possédaient l’une de ces propriétés, toute fonction calculée la posséderait. Le tableau donne un contre-exemple dans chaque cas.

| Condition nécessaire | Propriété commune aux portes si la condition échoue | Fonction qui la viole |
|---|---|---|
| (i) | Préserver le tuple tout à 0 | Constante 1 |
| (ii) | Préserver le tuple tout à 1 | Constante 0 |
| (iii) | Être monotone | $\neg$ |
| (iv) | Être auto-adjointe | Constante 0 |
| (v) | Être affine | $\wedge$ |

La complétude fournit un circuit à une entrée qui calcule $\neg$ en un sommet interne. On compose deux copies de ce circuit en identifiant l’entrée de la seconde au sommet résultat de la première. Le sommet résultat de la seconde est interne et calcule l’identité, d’où (vi).

**2(b).** La condition (vi) permet de produire une copie d’une valeur en un nouveau sommet. Pour alimenter les ports ordonnés d’une porte, on construit un exemplaire de ce circuit identité par port, dans l’ordre des ports. Les sommets obtenus sont distincts et leurs indices sont croissants, même si les valeurs à fournir proviennent du même sommet. Cette construction permet aussi de substituer des circuits à des portes en suivant l’ordre topologique.

- **Négation.** Pour une porte $g$, on peut donc former sa diagonale unaire $g(x,\ldots,x)$. Si l’une des portes vérifie à la fois $g(0,\ldots,0)=1$ et $g(1,\ldots,1)=0$, sa diagonale est $\neg$. Sinon, les diagonales des témoins de (i) et (ii) fournissent respectivement 1 et 0. On utilise alors (iii) et Q2.2.2. Les constantes permettent de fixer les autres arguments de la porte non monotone, et le dernier argument libre fournit la négation.
- **Constantes.** Par (iv), pour une porte $g$ il existe un tuple $a$ tel que $g(a)=g(\neg a)$. À l’argument $j$, on fournit $x$ si $a_j=0$ et $\neg x$ si $a_j=1$. Les tuples aux deux valeurs de $x$ sont $a$ et $\neg a$. La sortie est constante et sa négation fournit l’autre constante.
- **Conjonction.** Par (v) et Q2.2.1, la spécialisation par les constantes d’une porte non affine donne une fonction $g(u,v)=(u^a\wedge v^b)^c$. On lui fournit $u^a$ et $v^b$, puis on applique à la sortie le signe $c$. Chaque signe appliqué deux fois rend le bit initial, ce qui donne $u\wedge v$.

Les circuits ainsi construits réalisent les portes de la famille complète de la question précédente. **Les six conditions sont nécessaires et suffisantes.**

> [!PIEGE]
> Une porte binaire a deux parents distincts dans ce modèle. Par exemple, une base composée uniquement du NAND binaire laisse un circuit à une entrée sans premier sommet interne possible. L’argument usuel du NAND câblé deux fois sur la même entrée nécessite un sommet auxiliaire que cette base seule ne permet pas de construire.

> [!METHODE]
> Les conditions (i) à (v) détectent des invariants sémantiques par composition. La condition (vi) porte sur la manière de réaliser une composition dans le graphe. Pour (iv), chaque port doit recevoir à $x=0$ le bit de $a$ qui lui correspond, puis son complément à $x=1$. Ce câblage explique pourquoi une même valeur en deux points complémentaires produit une constante unaire.

## 3 — Bornes supérieures et bornes inférieures

Dans cette partie, $\Omega=\Gamma_1\cup\Gamma_2$. Toutes les tables unaires et binaires sont donc disponibles.

**Rappel de cours.** Pour évaluer une famille de circuits, on compte les portes et les niveaux séparément. Des calculs sur le même niveau s’exécutent en parallèle. Pour établir une borne inférieure, on peut partir d’un circuit optimal et chercher les simplifications qui en diminueraient la taille. Une économie contredirait alors l’optimalité. Un second procédé consiste à majorer le nombre de descriptions de circuits d’une certaine taille, même si plusieurs descriptions représentent le même circuit ou calculent la même fonction.

### Q3.1

> [!INDICATION]
> Dans le produit booléen, l’indice de sommation désigne un sommet intermédiaire. Quelle opération sur les chemins représente le fait d’ajouter l’identité à la matrice ?

> [!INDICATION]
> Bornez la longueur nécessaire pour établir l’accessibilité. Cherchez ensuite comment atteindre un exposant assez grand avec peu de produits successifs et comment paralléliser un produit.

#### Solution

**1.** L’entrée $(i,j)$ de $I_n+X$ vaut 1 si $i=j$ ou si $(i,j)$ est un arc. Par le produit booléen, l’entrée de $(I_n+X)^m$ vaut 1 s’il existe une marche de $m$ pas de $i$ vers $j$ où chaque pas est un arc ou une immobilité. Cela se déduit par récurrence de la définition du produit, avec pour cas $m=0$ la matrice identité. En supprimant les immobilités ou, dans l’autre sens, en en ajoutant pour atteindre $m$ pas, on obtient **la condition $i=j$ ou l’existence d’un chemin de $i$ à $j$ de longueur au plus $m$.**

**2.** Un chemin entre deux sommets distincts, s’il existe, peut être raccourci en supprimant les portions comprises entre deux occurrences d’un même sommet. Il en résulte un chemin d’au plus $n-1$ arcs. Pour $n\ge2$, on calcule donc l’entrée voulue de la puissance d’exposant $2^{\lceil\log_2(n-1)\rceil}$ par mises au carré successives à partir de $I_n+X$. L’associativité du produit booléen résulte de la distributivité du ET sur le OU. Les entrées diagonales de la matrice de départ s’obtiennent par des portes constantes unaires. Un produit de matrices utilise $n^2$ arbres de OU équilibrés sur $n$ produits ET, d’où un coût $O(n^3)$ et une profondeur $O(1+\log n)$ par produit. Si deux arguments d’une même porte proviennent du même sommet, on emploie la porte unaire diagonale correspondante. On peut réutiliser chaque sortie intermédiaire pour tous les produits qui la demandent. **Le circuit a une taille $O(n^3\log n)$ et une profondeur $O((\log n)^2)$.** Lorsque $n=1$, l’accessibilité se calcule par la constante 1.

> [!METHODE]
> Le produit de deux matrices peut calculer tous ses coefficients au même niveau de la construction. Chaque coefficient requiert d’abord des ET en parallèle puis plusieurs niveaux de OU. Dans la mise au carré suivante, les mêmes coefficients sont disponibles pour tous les réemplois. Le partage vient du graphe du circuit, où un sommet peut avoir plusieurs fils.

### Q3.2

> [!INDICATION]
> Comparez les sommes des degrés entrants et sortants. Pour chacune, choisissez une contribution de référence et repérez les sommets qui s’en écartent.

> [!INDICATION]
> Un circuit optimal laisse peu de place aux portes répétées, inutiles ou qui modifient seulement le signe d’un signal. Cherchez comment absorber ces signes dans les tables des portes qui les reçoivent.

#### Solution

**1.** Soit $q$ le nombre de sommets internes. La somme des degrés entrants est au plus $2q$. Il y a $n+q-m$ sommets de degré sortant au moins 1, et $p$ d’entre eux ont un degré sortant au moins 2. En comptant les arêtes par degrés sortants, puis par degrés entrants, on obtient

$$|A|\ge n+q-m+p$$

$$|A|\le 2q$$

Il vient

$$\boxed{q\ge n-m+p}$$

**2(a).** Si deux sommets calculent la même fonction, on conserve le premier dans l’ordre topologique et on redirige les usages du second vers lui. Le second est interne, puisque deux entrées distinctes calculent des projections distinctes et que les entrées précèdent les sommets internes. Si l’ordre des parents change, on permute les arguments dans la table de la porte. Si deux parents sont identifiés, la porte devient sa diagonale unaire. Les tables ainsi obtenues sont dans $\Omega$. On supprime le second sommet et on choisit le premier comme résultat s’il y a lieu, ce qui contredit l’optimalité.

Il existe donc un unique sommet $s$ calculant $f$. On peut conserver les entrées et les seuls sommets internes qui sont $s$ ou des ancêtres de $s$. Cela suffit à calculer $f$. L’optimalité impose que ces sommets soient déjà tous les sommets internes du circuit initial. **Le sommet $s$ est une sortie, et c’est la seule sortie interne s’il est interne.** Si $s$ est une entrée, le circuit optimal est de taille nulle.

**2(b).** Une porte binaire d’aucun des deux types de Q2.1 est constante, une projection ou sa négation. On simule le circuit dans son ordre topologique, en représentant la valeur de chaque sommet par une constante ou par un sommet du nouveau circuit muni d’un signe, identité ou négation. Les portes unaires et les portes binaires d’aucun des deux types se traitent sans ajouter de sommet. Une porte binaire dont un argument est constant se réduit à une fonction unaire de l’autre. De même, deux arguments provenant du même représentant, avec des signes éventuellement différents, ramènent à une fonction unaire. Dans les autres cas, une seule nouvelle porte binaire suffit. Sa table absorbe les signes et l’éventuelle permutation des parents.

Le signal final est non constant. S’il est une entrée signée, ce ne peut être qu’une projection positive par hypothèse. S’il est un sommet interne avec signe négatif, on supprime ses descendants puis on complémente sa table pour obtenir $f$ sans porte supplémentaire. Au moins les $k$ sommets internes mentionnés dans la question ont été économisés. On obtient la borne

$$\boxed{L_\Omega(f)+k\le\operatorname{taille}(C)}$$

L’inégalité est large. Par exemple, si le circuit calcule $x_1\wedge x_2$ en appliquant d’abord l’identité à $x_1$, puis le ET, sa taille vaut 2, avec $k=1$ et un optimum de 1.

> [!METHODE]
> Dans le comptage des arêtes, un sommet interne peut recevoir deux arcs et un sommet qui n’est pas une sortie contribue au moins un arc sortant. Un branchement ajoute au moins une unité au second comptage. Ces deux estimations se rejoignent parce que toute arête doit être comptée une fois par son origine et une fois par son extrémité.

> [!PIEGE]
> En éliminant une porte de négation, conserver le signe du signal dans la description évite de recréer une porte dès qu’une autre porte lit ce signal. Si une table reçoit deux occurrences du même nouveau signal, elle prend une forme unaire même si l’un des ports reçoit le signal et l’autre son complément.

### Q3.3

> [!INDICATION]
> Sur les autres adresses de $Z$, comparez la sortie obtenue pour les deux valeurs de $x_i$. Cette observation indique quelles informations restent valables après avoir imposé une valeur à cette entrée.

> [!INDICATION]
> Si l’entrée a un seul fils, examinez la table de sa porte. Revenez aux deux façons d’obtenir une constante dans Q2.1.3 et vérifiez ce que devient le premier fils en aval.

#### Solution

Toute fonction $f\in A_z$ avec $z\ge2$ dépend d’au moins trois entrées. Elle dépend de $x_i$ et de $x_j$ pour deux indices distincts de $Z$, en choisissant les adresses correspondantes. En fixant les données de sorte que $x_i$ et $x_j$ diffèrent, la sortie change entre ces deux adresses, donc au moins un bit d’adresse est essentiel également. En particulier, le sommet résultat d’un circuit optimal est interne. L’entrée $x_i$ a au moins un fils. On conserve son emplacement parmi les entrées de la fonction construite et on la rend indépendante de ce bit.

- Si $x_i$ a au moins deux fils, on le fixe à 0. Chaque fils se réduit à une constante ou à un signal signé existant, puisque sa porte a au plus deux arguments. La construction de Q3.2.2(b) économise au moins ces deux portes.
- Si $x_i$ a un unique fils $s$, l’optimalité et Q3.2.2(b) imposent que sa porte soit binaire de type ET ou XOR. Dans le cas ET, on fixe $x_i$ à la valeur qui rend faux son littéral. Dans le cas XOR, on fixe $x_i$ à la valeur de l’autre parent $u$ de $s$. Il s’agit d’une substitution par la fonction calculée en $u$, indépendante de $x_i$ car tout chemin de longueur positive issu de cette entrée commence par $s$. Dans les deux cas, Q2.1.3 rend $s$ constant. En rendant $s$ constant, on conserve la sortie $x_j$ pour toute adresse $j\in Z\setminus\{i\}$, donc la sortie de la fonction obtenue reste non constante, ce qui exclut $s$ comme sommet résultat. Par Q3.2.2(a), il n’est donc pas une sortie. On économise $s$ et au moins un de ses fils en propageant la constante comme en Q3.2.2(b).

Dans chaque cas, pour toute adresse $j\in Z\setminus\{i\}$, la sortie originale égale $x_j$ quelle que soit la valeur de $x_i$. La nouvelle fonction $f'$ appartient donc à $A_{z-1}$. Elle dépend d’un $x_j$ avec son signe positif sur cette adresse, ce qui exclut une constante et une projection niée et autorise l’absorption du signe final de Q3.2.2(b). Ainsi,

$$\boxed{L_\Omega(f')\le L_\Omega(f)-2}$$

On part de $f_k\in A_n$ et on itère jusqu’à $A_1$. La fonction finale a une taille minimale au moins nulle. On en déduit

$$\boxed{L_\Omega(f_k)\ge 2n-2}$$

> [!METHODE]
> Pour minorer une taille par récurrence, l’ensemble $A_z$ garde uniquement le comportement sur les adresses encore garanties. La construction peut modifier la sortie sur les autres adresses. Dans le cas XOR, la valeur imposée peut varier avec les autres entrées. Sur une adresse encore garantie, cette valeur est sans effet puisque la sortie y vaut $x_j$ pour toutes les données. Le bit $x_i$ reste un argument formel de la fonction simplifiée.

### Q3.4

> [!INDICATION]
> Si les deux chemins ne se branchent pas avant leur première rencontre, que sait-on des variables qui peuvent influencer les deux parents du sommet de rencontre ? Examinez le nombre de signaux distincts propagés après ce sommet.

> [!INDICATION]
> Pour obtenir des branchements distincts, associez à chaque entrée un sommet choisi par une règle commune. Cherchez une contradiction si deux entrées conduisent au même sommet de cette façon.

> [!INDICATION]
> Pour la dernière sous-question, fixez le poids des $n-2$ autres bits et calculez la table qui subsiste sur les deux bits libres.

#### Solution

**1.** Supposons qu’aucun sommet des deux préfixes de $w_i,w_j$ avant leur première rencontre $s$ n’ait de degré sortant au moins 2. Les chemins partant de $i$ et $j$ suivent alors ces préfixes jusqu’à $s$. Ils y arrivent par deux parents distincts. Après fixation de toutes les autres variables, chaque parent dépend au plus de la variable d’entrée de son propre préfixe. En aval, l’influence de $x_i,x_j$ passe entièrement par $s$. Pour le voir, on remplace la valeur de $s$ par un bit indépendant. Dès lors, les chemins depuis $i$ ou $j$ sont coupés au niveau de $s$ et la sortie ne dépend que du bit de remplacement et des autres entrées fixées.

Pour chacune des deux spécialisations de l’énoncé, les deux variables restent essentielles. Chacun des parents doit donc transmettre sa variable par l’identité ou la négation, et la transformation unaire après $s$ doit elle aussi être l’identité ou la négation. Les types ET et XOR sont stables sous ces signes appliqués aux deux arguments ou au résultat. Le type de la fonction spécialisée est donc imposé par la table fixe $g(s)$. Les deux spécialisations exigent des types disjoints, ce qui est impossible. **L’un des deux chemins se branche strictement avant $s$.**

**2.** Toute entrée de $Z$ est essentielle d’après les spécialisations et possède donc un chemin jusqu’à $s_f$. Si deux de ces entrées avaient chacune un chemin sans branchement, on contredirait la question précédente. On retient $|Z|-1$ entrées pour lesquelles tout chemin contient un sommet de degré sortant au moins 2. Pour chacune d’elles, on suit l’unique arc sortant tant qu’il est unique. Le premier sommet où il existe un choix est commun à tous ses chemins vers $s_f$. Ces premiers sommets sont distincts. Sinon, deux chemins venant des entrées correspondantes se rencontreraient au plus tard à leur premier sommet de branchement commun, et Q3.4.1 imposerait un branchement strictement avant cette rencontre.

On retire les entrées isolées pour appliquer Q3.2.1. Il reste au moins $|Z|$ entrées et au moins $|Z|-1$ sommets de degré sortant au moins 2. Par Q3.2.2(a), la seule sortie restante est $s_f$, qui est interne puisque $f$ dépend d’au moins deux entrées. Le nombre de sommets internes n’a pas changé. Il vient

$$\boxed{L_\Omega(f)\ge 2|Z|-2}$$

**3.** On prend $Z=\{1,\ldots,n\}$. Pour chaque paire $i,j$, on fixe les autres bits à un poids total $c-1$, possible puisque $1\le c\le n-1$. La condition restante est $x_i+x_j=1$, donc la restriction est le XOR. Pour $c\le n-2$, on fixe les autres bits à un poids $c$, ce qui donne une restriction vraie seulement en $(0,0)$. Pour $c=n-1$, on les fixe à un poids $c-2$, possible car $n\ge3$. La restriction est alors vraie seulement en $(1,1)$. Ces deux dernières restrictions sont de type ET. On conclut

$$\boxed{L_\Omega(f_c)\ge 2n-2}$$

> [!METHODE]
> La première rencontre permet d’isoler une porte dont la table est fixe. Même si les deux spécialisations changent les calculs effectués autour d’elle, l’essentialité des deux bits force les fonctions unaires qui l’encadrent à transmettre l’information, éventuellement en la niant. Dans la deuxième sous-question, le premier branchement a l’avantage d’être déterminé tant que la route depuis l’entrée est forcée.

### Q3.5

> [!INDICATION]
> Comparez le nombre de tables de vérité de taille $2^n$ au nombre de descriptions possibles d’une liste de portes numérotées. Prévoyez aussi comment désigner le résultat.

> [!INDICATION]
> Passez au logarithme en base 2 avant de comparer. Dans l’estimation du nombre de parents possibles, conservez le facteur $1/n$ du seuil demandé.

#### Solution

Il existe $2^{2^n}$ fonctions de $n$ bits. Posons $L=\lfloor 2^{n-1}/n\rfloor$ et $N=n+L$. Pour compter les circuits de taille au plus $L$, on les complète si nécessaire à taille $L$ en ajoutant des portes identités, tout en conservant le sommet résultat. On numérote les sommets par ordre topologique, les $n$ entrées en premier. Chaque porte est décrite par sa table et ses parents. Il y a au plus $4N$ choix unaires et $16N^2$ choix binaires, donc au plus $20N^2$ choix au total. Il y a au plus $N$ choix du sommet résultat. Si $M$ désigne le nombre de fonctions calculables avec au plus $L$ portes, on obtient

$$M\le N(20N^2)^L$$

Pour $n$ assez grand, $N\le 2^n/n$. Alors $\log_2 N\le n-\log_2 n$ et

$$\log_2 M\le n+\frac{2^{n-1}}{n}\bigl(2n-2\log_2 n+\log_2 20\bigr)$$

Le membre de droite est strictement inférieur à $2^n$ dès que $(2\log_2 n-\log_2 20)2^{n-1}/n>n$, ce qui est vrai pour $n$ assez grand. Ainsi $M<2^{2^n}$. Une fonction absente du dénombrement exige au moins $L+1$ portes. D’où

$$\boxed{L_\Omega(f_n)>\frac{2^{n-1}}{n}}$$

> [!METHODE]
> Une description trop généreuse convient pour majorer le nombre de circuits. On peut compter des choix de parents impossibles et numéroter plusieurs fois un même circuit. Pour obtenir le seuil précis, utilisez le logarithme du nombre de sommets disponibles. Près de la taille envisagée, il est plus petit que $n$ d’une quantité qui tend vers l’infini. Cet écart compense les choix de tables et du sommet résultat.

## Bilan

Le tri topologique permet de propager l’accessibilité en ordre inverse et d’écarter les arcs réductibles. Une partition en chaînes représente les ensembles accessibles par des suffixes. Pour les circuits booléens, les spécialisations font apparaître la négation ou une conjonction signée, ce qui construit une famille complète. Les bornes inférieures reposent sur l’élimination de portes, le nombre de branchements nécessaires et le comptage des circuits.

Pour refaire le sujet, travaillez d’abord les questions Q1.4 et Q1.5. Essayez de reformuler l’invariant intérieur avant d’écrire l’invariant qui porte sur les sommets. Reprenez ensuite Q2.2.1 en écrivant les supports des deux tranches, puis construisez une table particulière de Q2.4 sous forme de circuit, en numérotant ses parents.

Les méthodes de la dernière partie se transposent à d’autres modèles de calcul. À Q3.2, cherchez ce que permettent l’arité des portes et le décompte des arcs. À Q3.3–Q3.4, identifiez où circule l’information d’une variable et ce qui arrive quand on la fixe ou qu’on l’identifie à un signal. À Q3.5, entraînez-vous à donner le nombre de descriptions d’un circuit pour un nombre fixé de portes avant de choisir la taille que vous voulez exclure.

# ENS MP-PC — Informatique 2005 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve commune aux ENS dure quatre heures, sans calculatrice. Les onze questions se répartissent en trois parties largement indépendantes. La lettre $n$ compte les mots dans la première partie, puis désigne l’ordre du cycle dans la deuxième. Les tableaux représentant les mots contiennent leur longueur en case 0. Les quatre primitives de listes données par le sujet sont de coût unitaire.

- La partie 1 part d’un tri comparatif et cherche à exploiter l’alphabet fini. Les traces de Q1.2 et Q1.3 font apparaître l’invariant qui justifie les tris par paquets.
- La partie 2 passe d’une lecture cyclique des mots à une marche dans un graphe. Le décompte des fenêtres de Q2.1 et l’équilibre des arrivées et des départs servent à prouver que le choix glouton aboutit.
- La partie 3 caractérise les classes de rotation, puis exploite la factorisation en primaires pour énumérer les colliers. La construction finale demande de prouver à la fois que toutes les fenêtres sont présentes et que l’ordre lexicographique est minimal.

Commencer par les traces, les dénombrements et la preuve sur les rotations de Q3.2 donne des résultats réutilisables. Garder du temps pour Q3.4 et Q3.5 avant de tenter le raccordement des circuits en Q3.6.4. Pour travailler en autonomie, lire une indication, reprendre la recherche, puis ouvrir la solution.

## Partie 1. Tri par paquets et ordre lexicographique

**Rappel de cours.** Un tri est stable s’il laisse dans leur ordre initial deux éléments dont les clés sont égales. Pour des clés composées, des passes stables successives peuvent trier de la clé la moins significative à la plus significative. La preuve identifie précisément la portion de la clé qui est déjà triée après chaque passe.

### Q1.1

> [!INDICATION]
> Chercher la première lettre où les deux mots diffèrent. Que reste-t-il à examiner lorsque cette position n’existe pas dans la partie commune ?

> [!INDICATION]
> Pour le tri, distinguer les mots à comparer des entiers que doit contenir SIG. Choisir un tri dont le nombre de comparaisons au pire est connu.

#### Solution

**1.** On renvoie un signe négatif, nul ou positif suivant l’ordre des deux mots.

```text
fonction compare(s, t)
    limite ← min(s[0], t[0])
    pour i de 1 à limite
        si s[i] < t[i] alors renvoyer −1
        si s[i] > t[i] alors renvoyer 1
    si s[0] < t[0] alors renvoyer −1
    si s[0] > t[0] alors renvoyer 1
    renvoyer 0
```

En l’absence de différence sur les lettres communes, les longueurs départagent les mots. Le pire cas parcourt le préfixe commun jusqu’à épuisement du mot le plus court, pour un coût **$\Theta(\min(|s|,|t|))$**.

**2.** On initialise SIG avec les indices de 1 à $n$, puis on applique à ces indices un tri fusion. Lors d’une fusion, la comparaison de $i$ et $j$ se fait par `compare(tab[i], tab[j])`. On choisit l’indice de la moitié gauche en cas d’égalité. L’invariant de la fusion est que le tableau résultat contient, en ordre, les plus petits éléments déjà extraits des deux moitiés. SIG est donc une permutation triée. Le tri effectue $O(n\log n)$ comparaisons pour $n\ge 2$, chacune en $O(\ell_{\max})$. Le coût au pire du tri fusion usuel est **$\Theta(n\ell_{\max}\log n)$** pour $n\ge 2$. Des mots tous identiques de longueur $\ell_{\max}$ rendent chaque comparaison maximale et exigent $\Theta(n\log n)$ comparaisons au total. Pour $n=1$, on écrit directement l’unique indice.

> [!METHODE]
> Dans une analyse de tri par comparaison, multiplier le nombre de comparaisons par le coût d’une comparaison donne une majoration. Pour justifier ici un pire cas du même ordre, il faut des mots pour lesquels les comparaisons sont chères au cours du même tri. L’égalité prolongée jusqu’à la dernière case fournit ce cas.

### Q1.2

> [!INDICATION]
> Suivre les indices. Pour une position donnée, remplir les paquets dans l’ordre actuel de Q et recopier leur contenu dans l’ordre des lettres.

> [!INDICATION]
> Après deux passes, quelles positions décident de l’ordre ? Examiner séparément deux indices d’un même paquet et deux indices de paquets différents.

#### Solution

**1.** La file initiale est $(1,2,3,4,5)$. Le tableau donne les paquets après répartition, puis leur concaténation en ordre croissant. Les paquets d’indice supérieur à 2, si l’alphabet en comporte, restent vides.

| Position $j$ | $P[0]$ | $P[1]$ | $P[2]$ | File $Q$ obtenue |
| --- | --- | --- | --- | --- |
| 3 | $(1,2,5)$ | $\varnothing$ | $(3,4)$ | $(1,2,5,3,4)$ |
| 2 | $(2,4)$ | $(1,5,3)$ | $\varnothing$ | $(2,4,1,5,3)$ |
| 1 | $\varnothing$ | $(2,4,5,3)$ | $(1)$ | $(2,4,5,3,1)$ |

**SIG vaut $(2,4,5,3,1)$**, ce qui donne $100,102,110,112,210$.

**2.** Former puis restituer la file coûte $O(n)$. Sur chacune des $\ell$ passes, initialiser et concaténer les paquets coûte $O(k)$, et transférer les $n$ indices coûte $O(n)$. Le coût total est **$O((k+n)\ell)$**.

**3.** Après la première passe, $Q$ contient tous les indices, triés suivant la dernière lettre. Deux indices dont la dernière lettre est identique restent dans leur ordre initial, puisque les insertions se font en fin de paquet.

**4.** Après la $r$-ième passe, la position traitée est $j=\ell-r+1$. La file est triée par les suffixes $s_i[j..\ell]$, avec stabilité en cas d’égalité. La première passe établit cet invariant. À la suivante, les paquets rangent les suffixes par leur nouvelle première lettre, puis l’ordre conservé à l’intérieur du paquet les range par le reste du suffixe. En fin de boucle, $j=1$ et **SIG trie les mots entiers**.

**5.** La dernière passe donne la clé prioritaire, et chaque passe stable conserve les clés déjà ordonnées entre lettres égales. La première lettre doit donc être traitée en dernier. Dans l’autre sens, les mots $01$ et $10$ sortiraient dans l’ordre $10,01$ après le tri sur la dernière lettre.

> [!PIEGE]
> Quand on écrit « après la $r$-ième passe », $r$ compte les passes déjà effectuées. La boucle de l’énoncé utilise $j$ pour la position de lettre et le décrémente. Une preuve qui confond les deux indices trie un suffixe dont la longueur évolue dans le mauvais sens.

### Q1.3

> [!INDICATION]
> Comparer un mot à l’un de ses prolongements. Quelle lettre de remplissage reproduirait la priorité du plus court ?

> [!INDICATION]
> Pour préparer Présent, exploiter le fait que l’on connaît l’ordre des lettres de l’alphabet. Chercher un moyen de traiter ensemble toutes les occurrences d’une même lettre.

> [!INDICATION]
> Dans l’invariant de TriPaquets2, préciser à quel moment un indice entre dans Q et par combien de passes il y reste.

#### Solution

**1.** On ajoute à l’alphabet une sentinelle $-1$, de rang inférieur à celui de $0$, et on complète chaque mot à droite jusqu’à $\ell_{\max}$. Une différence entre lettres originales est conservée. Si un mot est un préfixe propre de l’autre, sa sentinelle le fait précéder. On décale les codes d’une unité pour indexer les $k+1$ paquets à partir de 0. Le remplissage coûte $O(n\ell_{\max})$ et le coût total reste **$O((k+n)\ell_{\max})$**.

**2(a).** Les deux préparations donnent les listes suivantes.

| $j$ | Présent[$j$] | Longueur[$j$] |
| --- | --- | --- |
| 1 | $(0,1,2)$ | $(2)$ |
| 2 | $(0,1)$ | $(1)$ |
| 3 | $(1,2)$ | $(3,4)$ |

| $j$ | $Q$ après ajout de Longueur[$j$] | $P[0]$ | $P[1]$ | $P[2]$ | $Q$ après réunion |
| --- | --- | --- | --- | --- | --- |
| 3 | $(3,4)$ | $\varnothing$ | $(4)$ | $(3)$ | $(4,3)$ |
| 2 | $(1,4,3)$ | $(4)$ | $(1,3)$ | $\varnothing$ | $(4,1,3)$ |
| 1 | $(2,4,1,3)$ | $(2,3)$ | $(4)$ | $(1)$ | $(2,3,4,1)$ |

**SIG vaut $(2,3,4,1)$**, ce qui donne $0,012,101,21$.

**2(b).** On prépare $k$ listes Occ initialement vides. En parcourant les $M$ lettres des mots, on ajoute $j$ à Occ[$p$] à chaque occurrence de la lettre $p$ en position $j$. On initialise les listes Présent à NIL et les cases d’un tableau Dernier à $-1$. Pour chaque $p$ dans l’ordre croissant, on parcourt Occ[$p$]. Pour chaque position $j$ rencontrée, si Dernier[$j$] diffère de $p$, on ajoute $p$ en fin de Présent[$j$] et on pose Dernier[$j$] égal à $p$. Chaque lettre présente à cette position est ajoutée exactement une fois et dans l’ordre voulu. Le coût est $O(k+M+\ell_{\max})$, soit **$O(k+M)$**.

**2(c).** On initialise les $\ell_{\max}$ listes puis, pour chaque indice $i$ dans l’ordre croissant, on l’ajoute à la liste désignée par `tab[i][0]`. Le coût est **$O(\ell_{\max}+n)$**. Si $\ell_{\max}$ doit être calculé, un premier parcours des longueurs suffit.

**2(d).** Après la passe $j$, $Q$ contient exactement les indices des mots de longueur au moins $j$, triés par leur suffixe à partir de $j$. Avant la répartition, les indices apportés par Longueur[$j$] précèdent ceux de la passe $j+1$. Ils correspondent à des suffixes vides à partir de $j+1$, donc à des clés inférieures à tout suffixe non vide. Ce raisonnement vaut aussi à la première passe, où $Q$ est initialement vide. Le regroupement stable par la lettre de position $j$ étend le tri aux nouveaux suffixes. Présent[$j$] recense exactement les paquets à concaténer, en ordre croissant, et ceux-ci sont tous vidés. À $j=1$, tous les indices sont présents et leurs clés sont les mots entiers.

**2(e).** L’indice $i$ est distribué une fois pour chacune des $|s_i|$ positions de son mot, d’où $M$ distributions. Chaque entrée de Présent est attestée par au moins une des $M$ occurrences de lettres. La réunion et la remise à vide des paquets coûtent donc au total $O(M)$. En ajoutant les préparations, les $k$ initialisations, le parcours des positions et la restitution de SIG, on obtient **$O(k+M)$**.

> [!METHODE]
> Le coût de la version à longueurs variables dépend de la somme des tailles réellement traitées. Le détour par des listes d’occurrences indexées par lettre évite de balayer un tableau de $k$ cases pour chacune des $\ell_{\max}$ positions. Après une position donnée, les seuls paquets non vides sont attestés dans Présent, ce qui permet également une remise à zéro proportionnelle au travail fait.
>
> Le rôle du suffixe vide se voit sur $0$ et $012$. À la première position, ils rejoignent tous deux le paquet $0$. Le mot $0$ doit déjà précéder $012$ à l’entrée du paquet, puisque la dernière concaténation ne peut plus départager les deux indices.

## Partie 2. Cycles de De Bruijn

**Rappel de cours.** Une marche dans un graphe orienté est une suite d’arêtes compatibles. Pour compter ses arrivées et ses départs en un sommet, grouper chaque arrivée avec le départ qui la suit. Seuls le départ initial et l’arrivée finale peuvent rester sans partenaire. Une marche fermée qui utilise chaque arête exactement une fois est un circuit eulérien.

On suppose $k,n\ge 1$. Un mot lu cycliquement est prolongé par répétition si nécessaire. En particulier, pour $n=1$, un contexte de longueur $n-1$ est le mot vide.

### Q2.1

> [!INDICATION]
> Associer une fenêtre à chaque position du cycle. Pour compter les occurrences d’une lettre, ne regarder qu’une position fixée dans chaque fenêtre.

> [!INDICATION]
> Pour le test, compter les fenêtres possibles, puis chercher un codage entier qui permet de mémoriser directement celles déjà lues. Quelles lettres changent lorsqu’on avance d’une case ?

> [!INDICATION]
> Dans le mot infini, repérer les blocs qui s’achèvent par une nouvelle lettre répétée. Examiner également les paires qui traversent une frontière de blocs.

#### Solution

**1.** Les $k^n$ fenêtres cycliques de longueur $n$ sont toutes distinctes et représentent tous les mots de longueur $n$. Pour chaque lettre $a$, exactement $k^{n-1}$ de ces mots commencent par $a$. Chaque position du cycle est le début d’une fenêtre. **Chaque lettre apparaît donc $k^{n-1}$ fois.**

**2.** On vérifie la longueur $k^n$ et l’appartenance des lettres à l’alphabet. On peut comparer deux à deux les fenêtres de longueur $n$, lues par indices cycliques dans le tableau d’entrée. Dès qu’une égalité est détectée, on rejette. Si toutes les fenêtres diffèrent, on accepte, puisqu’il y en a exactement autant que de mots possibles. Le coût est **$O(nk^{2n})$**, avec $O(1)$ mots de mémoire auxiliaire.

Pour accélérer le test lorsque $k\ge 2$, on utilise un tableau de $k^n$ booléens, initialement faux. La clé d’une fenêtre est le rang entier de ses $n$ lettres en base $k$. On construit le premier rang par $n$ décalages et ajouts. Si le rang courant est $r$ et que la lettre entrante est $a$, le rang suivant vaut

$$r_{\mathrm{suiv}}=k\bigl(r\bmod k^{n-1}\bigr)+a.$$

Un booléen déjà vrai indique une répétition. Dans le modèle usuel des opérations unitaires sur les indices de tableau, cela donne **$O(n+k^n)$ en temps et $O(k^n)$ en mémoire auxiliaire**. Pour $k=1$, l’unique cycle est le mot $0$, quel que soit $n$.

**3.** On lit la construction comme une concaténation de blocs $B_j$. On a $B_0=0$. Pour $j\ge 1$, on écrit successivement chaque paire $a\,j$ pour $a$ de $0$ à $j-1$, puis une dernière lettre $j$. Ainsi $B_1=011$ et $B_2=02122$. Les entiers sont ici des lettres de l’alphabet infini.

Supposons que $B_0\cdots B_{j-1}$ soit un cycle d’ordre 2 sur $\{0,\ldots,j-1\}$. Son ancienne paire de fermeture, $(j-1)\,0$, apparaît à la jonction avec $B_j$. Les nouvelles paires sont les $a\,j$ pour $0\le a<j$, les $j\,a$ pour $1\le a<j$, puis $j\,j$ et la paire de fermeture $j\,0$. Ce sont exactement les paires comprenant la nouvelle lettre. L’initialisation est le cycle unaire $0$. Comme $|B_j|=2j+1$, **le préfixe de $m$ de longueur $k^2$ est un cycle de De Bruijn d’ordre 2 sur $\{0,\ldots,k-1\}$**. Les paires de fermeture deviennent internes au bloc suivant. Tout couple ordonné d’entiers naturels apparaît donc exactement une fois comme facteur de longueur 2 de $m$.

> [!METHODE]
> Ainsi, pour une fenêtre binaire $1011$, son rang est 11. Lorsqu’entre un $0$, garder le reste modulo $2^3$ conserve le code de $011$. Le doubler et ajouter le nouveau chiffre donne 6, le rang de $0110$. Le décalage s’effectue même en présence de zéros initiaux, car toutes les fenêtres ont une longueur fixée.
>
> Pour la variante sur l’alphabet infini, distinguer une paire visible immédiatement d’une paire visible après le retour au début. La paire de fermeture d’un préfixe fini est réalisée à la frontière suivante dans le mot infini.

### Q2.2

> [!INDICATION]
> En prolongeant d’une lettre, une seule fenêtre devient nouvelle. Dans les fenêtres anciennes, rechercher celles qui partagent son contexte de longueur $n-1$.

> [!INDICATION]
> À l’arrêt, comparer au contexte final le nombre de fenêtres dont il est préfixe et le nombre de fenêtres dont il est suffixe. Tenir compte de la première fenêtre.

> [!INDICATION]
> Pour la récurrence, partir d’une fenêtre déjà rencontrée qui se termine par zéro. Quelles autres lettres aurait-on pu ajouter au même contexte à ce moment-là ?

#### Solution

**1.** Le tableau $s$ contient le préfixe courant et $s[0]=i$. Une fenêtre déjà présente interdit sa dernière lettre si ses $n-1$ premières lettres coïncident avec le suffixe courant.

```text
fonction suivant(s, n, k)
    i ← s[0]
    Interdit[0..k−1] ← faux
    pour debut de 1 à i−n+1
        j ← 0
        tant que j < n−1 et s[debut+j] = s[i−n+2+j]
            j ← j+1
        si j = n−1
            Interdit[s[debut+n−1]] ← vrai
    pour a de k−1 à 0 en ordre décroissant
        si non Interdit[a] alors renvoyer a
    renvoyer ÉCHEC
```

Une comparaison échouée termine la boucle interne. Pour un appel, le coût est $O(k+n(i-n+1))$. En initialisant le mot avec $n$ zéros, en ajoutant chaque lettre en fin de tableau et en comptant le dernier appel en échec, on obtient, avec $D=|s|-n+1$, un coût **$O(n+kD+nD^2)$**, donc aussi $O(k|s|+n|s|^2)$.

On peut maintenir un compteur décroissant par contexte de longueur $n-1$, dans un tableau adressé en base $k$. Au contexte non nul les lettres disponibles sont servies de $k-1$ jusqu’à $0$. Au contexte nul, $0$ est déjà pris par la fenêtre initiale $0^n$ et on s’arrête avant de le resservir. Avec mise à jour roulante du contexte, le coût du calcul complet devient **$O(n+k^{n-1}+|s|)$** en opérations sur les indices. Le compteur unique du cas $n=1$ est celui du contexte vide. Pour $k=1$, il suffit d’écrire les $n$ zéros initiaux.

**2(a).** Représentons chaque fenêtre de longueur $n$ par une arête allant de son préfixe à son suffixe de longueur $n-1$. Les fenêtres de $s$, toutes distinctes, forment une marche partant de $0^{n-1}$. Au sommet final $z$, les $k$ arêtes sortantes ont été utilisées, sinon la construction continuerait. Si $z$ différait du sommet initial, il aurait une arrivée de plus qu’un départ dans la marche. Cela exigerait $k+1$ arêtes entrantes distinctes alors qu’il n’en existe que $k$. **$z$ vaut donc $0^{n-1}$.** La marche est fermée, et ses $k$ départs de $z$ impliquent $k$ arrivées. Ce sont exactement les arêtes $az$ pour $a\in\mathcal A$.

**2(b).** On raisonne par récurrence sur $r$ de 1 à $n$. Le cas $r=1$ est établi par 2(a). Supposons que toute fenêtre finissant par $n-r$ zéros soit présente, avec $r<n$. Soit $x$ un contexte de longueur $n-1$ finissant par $n-r-1$ zéros. La fenêtre $x0$ est présente. Si elle n’est pas la fenêtre initiale, le choix glouton impose que toutes les autres sorties $xb$ du contexte $x$, de lettre $b>0$, aient déjà été utilisées à cet instant. Si $x0$ est la fenêtre initiale, $x=0^{n-1}$ et toutes ses sorties ont été utilisées à l’arrêt, d’après 2(a). Dans les deux cas, la marche fermée est entrée $k$ fois en $x$. Toutes les fenêtres $ax$ sont donc présentes. Cela établit l’étape $r+1$.

Pour $r=n$, toutes les $k^n$ fenêtres ont été utilisées exactement une fois, et leur nombre dans $s$ est $|s|-n+1$. Ainsi

$$\boxed{|s|=k^n+n-1}.$$

Les $n-1$ lettres ajoutées après $s[1..k^n]$ coïncident avec la fin prescrite par sa lecture cyclique, puisque ce sont des zéros et que $s$ commence par des zéros. **Le préfixe $s[1..k^n]$ appartient à $\mathcal{DB}(n)$.**

> [!PIEGE]
> Un contexte peut être rencontré plusieurs fois. C’est la fenêtre entière de longueur $n$ qui doit rester distincte. Dans la récurrence, la fenêtre initiale $0^n$ fait exception au raisonnement « le choix de 0 atteste que toutes les lettres plus grandes ont déjà été essayées », car elle a été imposée avant le premier choix.
>
> Dans le cas binaire d’ordre 3, la marche part de $00$ et utilise d’abord la boucle $000$. Quand on voit une fenêtre $x0$ plus loin, on dispose alors d’une information sur les sorties de $x$. L’équilibre de la marche fermée transforme cette information sur les sorties en connaissance des fenêtres $ax$ qui y entrent.

## Partie 3. Colliers, primaires et cycles

**Rappel de cours.** Les rotations de longueur $N$ se composent en additionnant les décalages modulo $N$. Une orbite est l’ensemble des mots que l’on atteint depuis un mot donné par ces rotations. Le plus petit mot de l’orbite donne un représentant unique. Pour étudier les tailles des orbites, on cherche d’abord quels décalages laissent un mot invariant.

On appelle rotation de décalage $m$ le déplacement des $m$ premières lettres à la fin du mot, avec réduction du décalage modulo la longueur. On note $H=k-1$ la lettre maximale et $p^\infty$ la répétition infinie de $p$. Dans les décompositions auxiliaires, un bloc d’exposant 0 et un préfixe de longueur 0 désignent le mot vide.

### Q3.1

> [!INDICATION]
> Numéroter cycliquement les positions dans la racine d’une puissance. Cela permet de suivre une rotation du mot entier.

> [!INDICATION]
> Lister par longueur et par nombre d’occurrences de chaque lettre. Pour chaque classe, identifier son représentant minimal et vérifier s’il reste une puissance propre.

#### Solution

**1.** Si $s=u^p$ avec $p\ge 2$, une rotation de décalage $m$ produit $v^p$, où $v$ est la rotation de $u$ de décalage $m\bmod |u|$. **Toute rotation d’un mot périodique est périodique.**

**2.** Les listes complètes, rangées par longueur, sont les suivantes. On les obtient en prenant le plus petit mot de chaque orbite de rotation et en écartant les puissances propres.

| Longueur | Alphabet binaire, jusqu’à 4 | Alphabet ternaire, jusqu’à 3 |
| --- | --- | --- |
| 1 | $0,1$ | $0,1,2$ |
| 2 | $01$ | $01,02,12$ |
| 3 | $001,011$ | $001,002,011,012,021,022,112,122$ |
| 4 | $0001,0011,0111$ | |

En longueur 2, les deux lettres doivent différer et apparaissent dans l’ordre croissant. En longueur 3, seule une puissance d’une lettre est périodique. Avec deux lettres distinctes, chaque classe a pour représentant $aab$ ou $abb$, avec $a<b$. Avec trois lettres, les deux représentants ternaires sont $012$ et $021$. En longueur 4 binaire, un seul 1 ou un seul 0 donne un représentant dans chacun des deux cas. Avec deux 1, le cas alterné est périodique, et le cas des 1 adjacents donne $0011$.

**3.** Dans le cas binaire, on concatène $0,0001,0011,01,0111,1$. On obtient **$0000100110101111\in\mathcal{DB}(4)$**. Ses fenêtres cycliques sont

```text
0000 0001 0010 0100 1001 0011 0110 1101
1010 0101 1011 0111 1111 1110 1100 1000
```

Dans le cas ternaire, on concatène $0,001,002,011,012,021,022,1,112,122,2$. On obtient **$000100201101202102211121222\in\mathcal{DB}(3)$**. Ses fenêtres cycliques sont

```text
000 001 010 100 002 020 201 011 110
101 012 120 202 021 210 102 022 221
211 111 112 121 212 122 222 220 200
```

Dans les deux cas, les fenêtres sont distinctes et leur nombre est $k^n$.

> [!METHODE]
> Une énumération manuelle se contrôle par les types de répétition possibles. Par exemple, en longueur 4 binaire, les mots constants ont une racine d’une lettre. Les deux mots alternés forment une classe de racine de longueur 2. Les deux types de répétition épuisent les classes périodiques, puisque 1 et 2 sont les seuls diviseurs propres de 4.

### Q3.2

> [!INDICATION]
> Identifier où sont rangées les deux copies de $x$ et les deux copies de $y$ dans les écritures $xy$ et $yx$.

> [!INDICATION]
> Itérer le décalage ainsi obtenu. Chercher quel décalage plus court est une combinaison entière du premier décalage et de la longueur totale.

#### Solution

**1.** Posons $n=|s|$ et $m=|x|$. Dans $s=yx$, les $n-m$ premières lettres sont celles de $y$. Dans $s=xy$, les mêmes lettres apparaissent $m$ positions plus loin. Ainsi, pour $1\le i\le n-m$,

$$s[i]=s[i+m].$$

De même, pour $n-m+1\le i\le n$, on compare la copie finale de $x$ dans $yx$ à sa copie initiale dans $xy$.

$$s[i]=s[i+m-n].$$

**2.** Le mot est invariant par la rotation de $m$ positions. Il l’est donc par ses itérés, y compris les itérés inverses, ainsi que par le décalage entier $n$. D’après Bézout, il est invariant par $d=\operatorname{pgcd}(m,n)$. Comme $d$ divise $n$, les blocs consécutifs de longueur $d$ sont identiques, et $d<n$. Avec $z=s[1..d]$, on a **$s=z^{n/d}$** et $n/d\ge 2$.

> [!METHODE]
> Les décalages constituent des opérations réversibles. Ainsi, si les décalages $m$ et $n$ conservent un mot, on peut aussi soustraire $n$ plusieurs fois à un multiple de $m$. La combinaison donnée par Bézout atteint le premier pas positif pertinent sans qu’il soit nécessaire de suivre chaque lettre séparément.

### Q3.3

> [!INDICATION]
> Chercher le plus petit décalage positif fixant le mot. Utiliser la division euclidienne pour comparer ce décalage à tous les autres.

> [!INDICATION]
> Pour trouver un décalage fixant $s$, chercher $s$ dans sa répétition avec un départ après la première case. En cas d’échec partiel, quel préfixe correspond encore à la fin de ce qui a été lu ?

> [!INDICATION]
> Pour les sommes, distinguer l’objet qui représente chaque classe et le nombre de mots différents de la classe.

#### Solution

**1.** Soit $d$ le plus petit décalage strictement positif qui fixe $s$, en autorisant le décalage $N=|s|$. Tous les décalages qui fixent $s$ sont des multiples de $d$. En effet, la division euclidienne d’un tel décalage par $d$ donne un reste qui fixe encore $s$, et ce reste est nul par minimalité. En particulier $d$ divise $N$, et $s$ est la puissance du préfixe $t$ de longueur $d$. Si $t$ était périodique, un décalage positif inférieur à $d$ fixerait $s$.

Réciproquement, toute écriture $s=u^q$ avec $u$ non périodique donne un décalage fixant $s$ de longueur $|u|$. Ce dernier est multiple de $d$, donc le préfixe $u$ est une puissance de $t$. La non-périodicité impose $u=t$ et $q=N/d$. **L’écriture est unique.**

**2.** On cherche la première occurrence de $s$ dans $ss$ dont le début est entre les positions 2 et $N+1$. Une occurrence commençant en position $d+1$ équivaut à une rotation de décalage $d$ qui fixe $s$. Le tableau $\pi$ retient, pour chaque préfixe de $s$, la longueur de son plus long bord propre, c’est-à-dire de son plus long préfixe propre qui est aussi suffixe. La longueur 0 est autorisée.

```text
fonction racine(s)
    N ← s[0]
    pi[1] ← 0
    j ← 0
    pour i de 2 à N
        tant que j > 0 et s[j+1] ≠ s[i]
            j ← pi[j]
        si s[j+1] = s[i] alors j ← j+1
        pi[i] ← j

    j ← 0
    pour i de 2 à 2N
        a ← s[1 + ((i−1) modulo N)]
        tant que j > 0 et s[j+1] ≠ a
            j ← pi[j]
        si s[j+1] = a alors j ← j+1
        si j = N
            d ← i−N
            t[0] ← d
            pour h de 1 à d
                t[h] ← s[h]
            renvoyer t
```

Dans la première boucle, les candidats plus courts se déduisent par bords successifs du bord courant. La même recherche dans la deuxième boucle maintient la longueur du plus long préfixe de $s$ qui termine le texte déjà lu. Le premier succès se produit au plus tard à l’indice $2N$. Dans chaque boucle, $j$ augmente d’au plus une unité par lettre et chaque repli le diminue strictement. Le temps et l’espace sont **$O(N)$**.

**3.** Si le collier $s=t^p$ a pour racine non périodique $t$, les rotations de $s$ sont les puissances des rotations de $t$. L’élévation à une même puissance préserve l’ordre entre blocs de même longueur, car le premier bloc suffit à les départager. Ainsi $t$ est le plus petit de ses décalés, donc primaire. Réciproquement, pour chaque primaire $t$ de longueur $d$ divisant $n$, le mot $t^{n/d}$ est un collier de longueur $n$. L’unicité de la racine donne une bijection, d’où

$$\boxed{C_n=\sum_{d\mid n}L_d}.$$

**4.** Un primaire de longueur $d$ a exactement $d$ rotations distinctes. Une coïncidence entre deux rotations produirait un décalage non trivial qui fixe le mot, puis une puissance propre par Q3.2. Les puissances d’exposant $n/d$ de ces rotations sont encore distinctes. Elles forment la classe du collier correspondant de longueur $n$. Ces classes partagent les $k^n$ mots, donc

$$\boxed{\sum_{d\mid n}d\,L_d=k^n}.$$

> [!METHODE]
> Lorsqu’un préfixe a déjà été reconnu et que la lettre suivante échoue, essayer d’abord le plus long bord de ce préfixe. Un bord plus court encore est à son tour un bord du premier bord. C’est la raison pour laquelle le parcours de la table des bords couvre tous les candidats sans relire les lettres du texte. Par exemple, pour $s=010101$, l’occurrence suivante dans $ss$ débute en position 3 et la racine renvoyée est $01$.
>
> Dans le dénombrement, chaque collier apporte une seule unité à $C_n$. Il apporte autant de mots à la somme pondérée que sa racine a de lettres. Une puissance de longueur $n$ peut donc contribuer avec un poids strictement inférieur à $n$.

### Q3.4

> [!INDICATION]
> Quand on compare un mot à son suffixe, traiter à part le cas où le suffixe est aussi un préfixe. Une autre coupure du mot fait alors apparaître une deuxième rotation.

> [!INDICATION]
> Pour le produit de deux primaires, classer les suffixes selon le facteur où ils commencent. Si un facteur est préfixe de l’autre, supprimer la portion commune de la comparaison.

> [!INDICATION]
> Chercher une construction qui impose l’ordre des facteurs à partir du début du mot. Pour l’unicité, essayer au contraire de caractériser le dernier facteur en fonction du mot entier.

#### Solution

**1.** Pour **(i) $\Rightarrow$ (ii)**, un primaire est minimal parmi ses rotations, et toute égalité avec un décalé non trivial contredirait sa non-périodicité par Q3.2. Pour **(ii) $\Rightarrow$ (i)**, les inégalités strictes donnent la minimalité et excluent une puissance propre, qui serait fixée par le décalage de la longueur de sa racine.

Pour **(ii) $\Rightarrow$ (iii)**, écrivons $s=uv$ avec $u,v$ non vides. Si $v$ était plus petit que $s$ par un premier écart avant la fin de $v$, la rotation $vu$ serait plus petite que $s$. Le seul autre cas à exclure est que $v$ soit un préfixe de $s$. Écrivons alors $s=vw$. L’inégalité $s<_{\rm lex}vu$ donne $w<_{\rm lex}u$. Comme $w$ et $u$ ont même longueur, $wv<_{\rm lex}uv$. Or $wv$ est un décalé de $s=vw$, contradiction.

Pour **(iii) $\Rightarrow$ (ii)**, on a $s<_{\rm lex}v$ pour tout suffixe propre $v$. Puisque $v$ est plus court, cette inégalité provient d’un premier écart dans $v$. Le même écart donne $s<_{\rm lex}vu$. **Les trois propriétés sont équivalentes.**

**2(a).** Soient $u,v$ primaires avec $u<_{\rm lex}v$. Si $u$ diffère de $v$ sur leurs positions communes, l’écart donne $uv<_{\rm lex}v$. Sinon $v=ut$ avec $t$ non vide. La propriété des suffixes donne $v<_{\rm lex}t$, donc $uv<_{\rm lex}ut=v$. Ainsi $uv$ est aussi inférieur à tous les suffixes propres de $v$. Les autres suffixes propres de $uv$ sont de la forme $wv$, où $w$ est un suffixe propre non vide de $u$. L’inégalité $u<_{\rm lex}w$ est décidée avant la fin de $w$, d’où $uv<_{\rm lex}wv$. **$uv$ est primaire.**

**2(b).** On extrait le plus long préfixe primaire du mot restant, et on recommence jusqu’à épuisement du mot. Une lettre est toujours primaire. Si deux facteurs consécutifs vérifiaient $p_i<_{\rm lex}p_{i+1}$, leur produit serait primaire d’après 2(a). Il aurait constitué un préfixe primaire plus long à l’étape $i$, ce qui est impossible. On obtient une factorisation en primaires d’ordre décroissant au sens large.

**2(c).** Tout suffixe non vide $v$ de $s$, en admettant ici le mot entier, commence par un suffixe non vide $w$ d’un facteur $p_i$, éventuellement $p_i$ lui-même. On a $p_i\le_{\rm lex}w$ par le critère des suffixes, et $w\le_{\rm lex}v$ puisqu’il en est un préfixe. Comme $p_m\le_{\rm lex}p_i$, le dernier facteur $p_m$ est **le plus petit suffixe non vide**. Il est donc imposé par $s$. En le retirant puis en répétant l’argument, on obtient l’unicité de la factorisation.

**2(d).** La factorisation construite en 2(b) commence par le plus long préfixe primaire du mot. Par unicité, c’est $p_1$. Lorsque $s$ n’est pas primaire, ce préfixe est propre.

> [!PIEGE]
> Un suffixe propre est plus court que le mot. Si les lettres coïncident sur tout le suffixe, le suffixe est plus petit. Prouver qu’un mot précède un suffixe exige donc un premier écart effectivement rencontré. Dans une factorisation, le dernier facteur peut lui-même constituer le suffixe qui atteint le minimum, ou être le mot entier s’il n’y a qu’un facteur.

### Q3.5

> [!INDICATION]
> Pour prolonger une puissance en primaire, utiliser une lettre qui départage les suffixes commençant à une frontière entre deux copies.

> [!INDICATION]
> Dans une comparaison avec un suffixe du mot modifié, repérer la seule lettre qui a changé. Que se passe-t-il si les lettres précédentes sont toutes égales ?

> [!INDICATION]
> Pour comparer un préprimaire à la répétition de son premier facteur, examiner les deux sens possibles du premier écart. Puis, pour reconnaître un collier, essayer une rotation qui place en tête le dernier bloc incomplet.

#### Solution

**1.** Si un primaire $p$ commence par $H$, alors $p=H$, car tout mot plus long commençant ainsi possède un suffixe inférieur ou égal à lui (un suffixe commençant par une lettre plus petite, ou le suffixe $H$ du mot constant). Dans ce cas, $p^m$ est préprimaire par définition.

Dans l’autre cas, $p[1]<H$. Pour tout entier $m\ge 1$, le mot $p^mH$ est primaire. Un suffixe commençant strictement à l’intérieur d’une copie de $p$ est battu par le mot entier au même premier écart que dans la comparaison de $p$ avec son suffixe propre correspondant. Pour un suffixe commençant au début d’une copie ultérieure, on compare d’abord les copies communes, puis $p[1]$ à $H$. Le suffixe d’une seule lettre $H$ est également plus grand. Donc **$p^m$ est préprimaire**, puisqu’il est préfixe propre de $p^mH$.

**2.** Notons $\ell=|u|$. L’hypothèse $s<_{\rm lex}u$ entraîne $s[\ell]<a$, les $\ell-1$ lettres précédentes étant communes. Comparons $u$ à son suffixe commençant en position $h+1$, avec $1\le h<\ell$. Jusqu’à la dernière lettre de ce suffixe, la comparaison suit celle de $s$ à son suffixe commençant en $h+1$. Tout premier écart dans cette partie favorise le mot entier puisque $s$ est primaire. S’il n’y a pas eu d’écart, la comparaison dans $s$ à la position $\ell-h$ donne $s[\ell-h]\le s[\ell]$. Pour $u$, la lettre de gauche est inchangée, tandis que celle de droite est $a>s[\ell]$. Le mot entier est donc strictement plus petit que chaque suffixe propre. **$u$ est primaire.**

**3.** Pour tout préprimaire, lors d’une comparaison à un suffixe propre, un premier écart dans la partie commune ne peut favoriser le suffixe. Cela résulte du critère des suffixes du primaire dont il est le préfixe, ou de l’égalité de toutes les lettres si le mot est constant égal à $H$.

Soit $p=p_1$ le plus long préfixe primaire de $s$, d’après Q3.4.2(d) ou parce que $s$ est lui-même primaire. Si $s$ diffère de $p^\infty$, la première différence arrive à un indice $i>|p|$. La comparaison de $s$ avec son suffixe décalé de $|p|$ impose

$$s[i]>p^\infty[i].$$

En effet, les lettres comparées avant cet écart coïncident par périodicité de la répétition. Une telle augmentation est impossible si $p=H$. Sinon on prend $m$ assez grand pour que $p^mH$, primaire d’après 1, coïncide avec $p^\infty$ jusqu’en $i$. Son préfixe de longueur $i-1$ suivi de $s[i]$ est primaire par 2. Ce serait un préfixe primaire de $s$ plus long que $p$. **$s$ est donc la $|s|$-extension de $p_1$.**

**4.** La nécessité résulte de 3. Pour la suffisance, une extension de $p$ avec $p[1]<H$ est préfixe propre de $p^mH$ pour $m$ assez grand. Si $p=H$, l’extension est constante égale à $H$, donc préprimaire.

Si $s$ est une extension d’un primaire $p$ et $|p|\le |s|$, tout préfixe de $s$ plus long que $p$ a pour suffixe, après suppression des $|p|$ premières lettres, un de ses propres préfixes stricts. Ce suffixe est lexicographiquement plus petit que le préfixe considéré, qui ne peut donc être primaire. Ainsi **$p$ est l’unique primaire recherché**, puisqu’il doit être le plus long préfixe primaire de $s$.

**5.** Si $s$ est primaire, son plus long préfixe primaire est $s$, et si $s=p$, il est primaire. Si $|p|$ divise $|s|$, le mot $s$ est une puissance du primaire $p$, donc un collier par Q3.3.3. Réciproquement, si $|p|$ ne divise pas $|s|$, écrivons $s=p^q a$ avec $q\ge 1$ et $p=ab$, où $a,b$ sont non vides. La rotation $a p^q$ est plus petite que $s=a b p^{q-1}a$. Après le préfixe $a$, on compare $p$ à son suffixe $b$, et le premier écart dans $b$ favorise $p$. **$s$ est donc un collier exactement lorsque $|p|$ divise $|s|$.**

> [!METHODE]
> Une extension périodique peut s’arrêter au milieu d’une copie. Dans ce cas, le plus long préfixe primaire identifie toujours le bloc répété. Mais la coupure peut empêcher le mot obtenu d’être minimal parmi ses rotations. Par exemple, $010$ est une extension du primaire $01$. Le décalage qui place le dernier $0$ au début donne $001$, plus petit que $010$.

### Q3.6

> [!INDICATION]
> Pour dépasser un mot en changeant le moins possible son préfixe, chercher la dernière lettre que l’on peut augmenter. Quelle propriété doit ensuite avoir le début augmenté ?

> [!INDICATION]
> Chaque collier fournit un circuit de rotations dans le graphe de Q2.2. Chercher quels circuits se rejoignent lorsqu’on augmente une seule lettre et gardent le même contexte avant cette lettre.

> [!INDICATION]
> Pour la minimalité, examiner les sorties d’un contexte dans l’ordre du parcours. Après avoir choisi la coupure qui fait commencer le mot par des zéros, comparer un autre cycle au premier écart.

#### Solution

**1.** Soit $j$ la dernière position de $s$ dont la lettre est strictement inférieure à $H$. Formons le mot de longueur $j$

$$v=s[1..j-1]\cdot(s[j]+1).$$

Il est primaire. Pour $j=1$, c’est une lettre. Sinon $s$, qui n’est pas constant égal à $H$, est un préfixe d’un primaire. On applique Q3.5.2 à ce primaire, en augmentant la lettre en position $j$. Soit $t$ la $n$-extension de $v$. Elle est préprimaire par Q3.5.4 et dépasse $s$ au premier écart, en position $j$.

Pour tout $u\in\mathcal P(n)$ avec $s<_{\rm lex}u$, le premier écart avec $s$ a lieu au plus tard en position $j$, car les lettres suivantes de $s$ sont maximales. S’il a lieu avant $j$, ou si $u[j]>v[j]$, alors $t<_{\rm lex}u$. Sinon $u$ commence par $v$. Au premier éventuel écart $i>j$ entre $u$ et $t$, la valeur attendue $t[i]$ est $u[i-j]$. Une lettre $u[i]$ inférieure à cette valeur contredirait la propriété des comparaisons aux suffixes d’un préprimaire, établie en Q3.5.3, avec le décalage $j$. Ainsi **le successeur est la $n$-extension de $v$**.

**2.** L’entrée vérifie $s\ne H^n$. On construit un nouveau tableau.

```text
fonction successeur(s, k)
    n ← s[0]
    j ← n
    tant que s[j] = k−1
        j ← j−1
    t[0] ← n
    pour i de 1 à j−1
        t[i] ← s[i]
    t[j] ← s[j]+1
    pour i de j+1 à n
        t[i] ← t[i−j]
    renvoyer t
```

Le coût est **$O(n)$**. La longueur de la racine primaire est $j$, donnée disponible lors de la construction.

**3.** On part de $0^n$, qui est préprimaire par Q3.5, et on itère jusqu’à $H^n$, également préprimaire. Le calcul du successeur garantit un parcours exhaustif en ordre croissant. Pour énumérer les primaires de longueur divisant $n$, on retient les préprimaires dont la longueur de racine divise $n$, et on émet leur racine. La racine initiale est $0$, et à chaque appel suivant sa longueur est le $j$ de la question précédente. Q3.5.5 caractérise ainsi les colliers de longueur $n$, qui correspondent aux primaires recherchés par Q3.3.3.

L’ordre des racines est celui de leurs extensions. Soient $p<_{\rm lex}q$ deux primaires de longueur au plus $n$. Un premier écart dans la partie commune aux deux longueurs se retrouve tel quel dans leurs extensions. Dans le cas restant, $p$ est un préfixe propre de $q$. Comparons $q$ au suffixe obtenu en supprimant ses $|p|$ premières lettres. Le premier écart est dans ce suffixe et favorise $q$ dans cette comparaison, par Q3.4.1. Avant la position de cet écart dans $q$ décalé, les égalités assurent que $q$ suit la répétition de $p$. À cette position, la lettre de $q$ est plus grande que celle de la répétition. L’extension de $p$ précède donc celle de $q$.

**4.** Pour $k=1$, le seul primaire est $0$ et le seul cycle est $0$. Pour $n=1$, la concaténation des lettres croissantes est la plus petite permutation de l’alphabet. Supposons désormais $k,n\ge 2$.

**Circuits des colliers.** Dans le graphe de Q2.2, chaque collier $w$ de longueur $n$ engendre un circuit formé de ses rotations. Si $w=p^{n/d}$ avec $d=|p|$, ce circuit a $d$ arêtes distinctes et émet une rotation de $p$. En effet, après avoir émis la lettre en position $i$ de $w$, la prochaine arête de son circuit émet la lettre en position $i+1$, avec retour cyclique. Le contexte de départ à la position $i$ est formé des $n-1$ lettres qui précèdent cette position cycliquement. Les circuits des différents colliers partagent ainsi l’ensemble des arêtes.

**Arbre de raccordement.** Si $w\ne H^n$, notons $j(w)$ sa dernière position non maximale. Son parent s’obtient en augmentant cette lettre d’une unité, en gardant les lettres finales égales à $H$. C’est encore un collier. En effet, le préfixe jusqu’à la lettre augmentée est primaire par 1. Si sa première lettre est inférieure à $H$, le prolonger par des $H$ préserve les comparaisons strictes à tout suffixe commençant dans le préfixe, et les suffixes commençant dans la fin constante sont plus grands. Si sa première lettre est $H$, ce préfixe est la lettre $H$ et le parent est $H^n$. Les parents étant strictement croissants, ils définissent un arbre enraciné en $H^n$. À la position $j=j(w)$, les circuits de $w$ et de son parent partent du même contexte, formé de $H^{n-j}$ et du préfixe commun de longueur $j-1$.

On parcourt le circuit de la racine depuis $H^{n-1}$. Avant d’émettre une lettre à la position $h$ dans le circuit d’un collier, on parcourt récursivement son enfant de pivot $h$, s’il existe, depuis leur contexte commun. On revient à ce même contexte pour poursuivre le circuit du parent. Pour un collier non racine, le tour commence en $j(w)$. Les enfants ont des pivots $h\ge j(w)$, puisque le mot parent est maximal après $h$, et il y a au plus un enfant pour chaque $h$. Toutes ces positions sont rencontrées dans le premier tour, en ordre croissant et avant le retour au début du mot. En effet, la fin constante de $w$ a longueur $n-j(w)<d$, car son bloc primitif de longueur $d$ contient une lettre non maximale. Pour la racine, l’unique enfant est $(H-1)H^{n-1}$, de pivot 1. Une diminution en toute autre position donnerait un mot ayant une rotation plus petite.

**Mot émis.** Dans chaque sous-arbre, les descendants d’un enfant de pivot $h$ gardent le préfixe du parent jusqu’à $h-1$, puisque les pivots ne décroissent pas en descendant. Un enfant de pivot plus petit, et tous ses descendants, précèdent donc lexicographiquement ceux d’un enfant de pivot plus grand. Le parent vient après tous ses descendants. L’ordre obtenu en traitant entièrement les enfants avant le parent, avec les pivots croissants, est donc l’ordre lexicographique.

Pour un collier non racine $w$, notons $B_w=w[1..j(w)-1]$, $E_w$ le mot émis par son parcours récursif, et $L_w$ la concaténation des racines des colliers de son sous-arbre en ordre lexicographique. On montre par récurrence que

$$B_w E_w=L_w B_w.$$

En commençant par $B_w$ et en ajoutant les lettres du circuit de $w$, on reconstitue, à la première greffe en $h$, le préfixe $w[1..h-1]$. C’est aussi le préfixe $B_c$ de l’enfant $c$ greffé là. L’identité pour $c$ remplace $B_c E_c$ par $L_c B_c$, en laissant le préfixe disponible pour les lettres suivantes du parent. On répète l’opération à chaque greffe. Une fois les blocs $L_c$ mis en tête, il reste $B_w$ suivi d’un tour de $d$ lettres du circuit de $w$. Par périodicité, c’est $p B_w$, où $p$ est la racine de $w$. Cet argument couvre aussi une feuille. À la racine de l’arbre, son enfant a un préfixe $B_c$ vide, et son parcours est suivi de la seule lettre $H$. Le mot émis est donc précisément $z$, compte tenu de l’ordre des racines démontré en 3. **$z$ est un cycle de De Bruijn**, puisque le parcours raccorde les circuits en utilisant chaque arête exactement une fois.

**Ordre des sorties.** Fixons un contexte $x$ et deux lettres $a<b$. Le collier $U$ de l’arête $xa$ est strictement inférieur au collier $V$ de l’arête $xb$. En effet, la rotation de $xa$ correspondant à la rotation minimale de $xb$ est strictement plus petite que cette dernière. Si $U$ et $V$ sont dans deux sous-arbres disjoints, le parcours visite entièrement celui de $U$ avant celui de $V$. Sinon $V$ est un ancêtre de $U$. Soit $c$ l’enfant de $V$ menant à $U$, et $h$ son pivot. Si l’arête $xb$ était parcourue avant l’entrée dans $c$, sa position $i$ dans le circuit de $V$ vérifierait $i<h$, avant tout retour au début de $V$. En remplaçant $b$ par $a$ à cette position dans $V$, on obtiendrait une rotation de $xa$. Comme $U$ coïncide avec $V$ jusqu’à $h-1$, cette rotation serait strictement plus petite que $U$, contradiction. Si $V=H^n$, son unique arête est parcourue après son sous-arbre. Les sorties de chaque contexte sont donc prises dans l’ordre croissant des lettres. Le parcours est glouton depuis $H^{n-1}$.

**Minimum parmi toutes les rotations et tous les cycles.** Le parcours glouton émet d’abord $n$ zéros, puisque les fenêtres ainsi créées depuis $H^{n-1}$ sont distinctes. Pour $0\le r\le n-1$, posons $x_r=H^r0^{n-1-r}$. Les $n-1$ premières arêtes sont $e_r=x_r0$, dans l’ordre $r=n-1,\ldots,1$, et la suivante est $0^n$. On peut les reporter à la fin pour comparer les circuits qui commencent au sommet $x_0$ par $0^n$. Sur les mots commençant par $0^n$, cela revient à enlever le préfixe commun de longueur $n-1$ et à le remettre à la fin. Cette opération préserve leur ordre lexicographique.

Pour chaque $r\ge 1$, toutes les sorties de $x_{r-1}$ ont été prises dans le parcours initial avant la première sortie positive de $x_r$. En effet, le collier de $e_r$ est $0^{n-r}H^r$ et contient aussi l’arête $x_{r-1}H$, sa sortie maximale. Le collier de $x_r1$ est son parent $0^{n-1-r}1H^r$. Le tour de l’enfant est achevé avant cette arête du parent, au pivot $n-r$. Comme les sorties d’un sommet sont croissantes, le passage de $x_{r-1}H$ conclut l’argument.

Supposons qu’un autre cycle débutant par $0^n$ soit plus petit. Dans les parcours comparés depuis $x_0$, au premier écart, ce cycle choisit une lettre plus petite que celle de la référence. Hors de la fin reportée, le caractère glouton du parcours initial impose que l’arête choisie soit une arête reportée $e_r$ encore disponible. L’arrivée en $x_{r-1}$ est alors prématurée. Toutes les sorties de ce sommet ont été consommées dans le préfixe commun, à l’exception éventuelle de $e_{r-1}$ si $r>1$. Comme les sorties positives de $x_{r-1}$ ont déjà été prises, le même argument s’applique de proche en proche aux sommets suivants. En suivant les arêtes reportées, le concurrent aboutit à $x_0$ sans sortie disponible, alors qu’il n’a pas pris l’arête positive que la référence prenait au premier écart. Il ne peut donc achever son cycle. Au cours de la fin reportée, la référence n’émet que des zéros et aucun choix plus petit n’existe. Les cycles dont le mot ne commence pas par $0^n$ sont déjà plus grands. Ainsi **$z$ est le plus petit élément de $\mathcal{DB}(n)$**.

> [!METHODE]
> Dans la construction finale, le sommet de greffe voit les lettres en ordre cyclique. Pour le collier binaire $0011$, le pivot est en position 2. Le parent est $0111$. Avant la lettre de pivot, les deux circuits ont le contexte $110$, constitué de la fin $11$ puis du premier $0$. On parcourt le circuit de l’enfant à ce sommet avant d’emprunter la sortie du parent.
>
> L’identité des mots émis explique pourquoi commencer un circuit à son pivot ne fait pas perdre l’ordre des racines. Le préfixe déjà disponible est commun aux deux circuits au moment de descendre vers un enfant. Après la substitution par l’identité de cet enfant, le même préfixe reste disponible pour la suite. À la racine, ce préfixe est vide.
>
> Pour se représenter le dernier argument, prendre $n=3$ en binaire. Depuis le contexte $11$, les premières arêtes sont $110$, $100$, puis $000$. Dans la comparaison après le recentrage sur $00$, les deux premières arêtes sont disponibles à la fin. Emprunter $100$ trop tôt, à la place de la sortie positive de $10$, ramène à $00$ alors que ses sorties ont déjà été consommées. Le même mécanisme, avec une chaîne de contextes plus longue, règle le cas général.

## Bilan

Pour refaire l’épreuve, essayer de reconstituer trois arguments sans la solution.

- Dans un tri à plusieurs passes, écrire l’invariant avec la position exacte du suffixe. Retrouver dans la trace de Q1.3 pourquoi un indice nouvellement inséré doit précéder les indices déjà présents avant la répartition.
- Dans un problème de fenêtres glissantes, tracer les contextes et indiquer précisément ce qui représente une arête. Utiliser ensuite le bilan des entrées et sorties à un sommet arbitraire et au sommet terminal.
- Pour les mots périodiques, passer d’une égalité après rotation à l’existence d’une racine. Pour les primaires, réutiliser la comparaison aux suffixes dans la factorisation, l’énumération et la preuve de l’ordre des raccordements.

Les deux constructions des parties 2 et 3 utilisent le même graphe. En Q2.2, l’ordre décroissant des lettres permet de propager la saturation des contextes contenant des zéros. En Q3.6, les circuits de rotation sont insérés dans un ordre qui impose les sorties croissantes, puis la coupure du mot demande un argument supplémentaire de minimalité.

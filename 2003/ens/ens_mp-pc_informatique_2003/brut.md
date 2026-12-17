# ENS MP-PC — Informatique 2003 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures traite de l’algorithmique des mots. La partie 1 pose les problèmes de recherche de motif, de sous-chaîne commune et de répétition maximale. La partie 2 construit un algorithme linéaire de recherche de motif à partir de longueurs de préfixes communs. La partie 3 construit l’arbre des suffixes et la partie 4 l’applique aux problèmes précédents. La numérotation repart à 1 dans chaque partie.

Les positions commencent à 1 et les bornes de $s[a..b]$ sont incluses. Dans les définitions imprimées de la recherche de motif et de la sous-chaîne commune, il faut retrancher 1 à la borne de fin pour obtenir la longueur annoncée. On note $\varepsilon$ le mot vide. Le pseudo-code utilise les primitives du sujet. Un résultat qui est un facteur d’un mot connu peut être représenté par ses bornes.

## Partie 1 — Quelques problèmes d’algorithmique des mots

### Q1

#### Solution

```text
COMPARE_SOUS_CHAÎNE(s, t, i, j, k)
    si i = 0 ou j = 0 ou i + k > |s| ou j + k > |t|
        renvoyer faux
    pour r de 0 à k inclus
        si s[i+r] ≠ t[j+r]
            renvoyer faux
    renvoyer vrai
```

Après le contrôle des bornes, la boucle compare les $k+1$ lettres homologues et s’arrête au premier désaccord. Le temps au pire sur des indices valides est **$\Theta(k+1)$** et l’espace auxiliaire est constant.

### Q2

#### Solution

Les mots contenant $c$ forment le langage rationnel

$$\boxed{\mathcal A^*\{c\}\mathcal A^*}$$

L’alphabet et le singleton $\{c\}$ sont des langages rationnels. L’étoile et la concaténation préservent la rationalité. Les mots qui évitent $c$ forment le complémentaire dans $\mathcal A^*$. On déterminise et complète un automate du premier langage, puis on échange les états finaux et non finaux. **Les deux langages sont rationnels.** Avec les bornes imprimées prises à la lettre, toute tranche comparée a une lettre de trop et les deux langages seraient respectivement $\varnothing$ et $\mathcal A^*$.

### Q3

#### Solution

```text
OCCURRENCES(c, t)
    m, n ← |c|, |t|
    résultat ← liste vide
    si m = 0
        renvoyer la liste des positions de 1 à n+1
    pour i de 1 à n-m+1 inclus
        si COMPARE_SOUS_CHAÎNE(c, t, 1, i, m-1)
            ajouter i en fin de résultat
    renvoyer résultat
```

Une boucle dont la borne supérieure est inférieure à 1 est vide. Chaque début possible d’une occurrence non vide est testé une fois. Avec ajout en fin de liste en temps constant amorti, le temps est **$O(mn)$** pour des longueurs positives. Le motif vide a $n+1$ occurrences, une par coupure, et leur liste coûte $O(n+1)$.

### Q4

#### Solution

Initialiser le meilleur facteur à $\varepsilon$. Pour chaque longueur $\ell$ de 1 à $m$, énumérer les $m-\ell+1$ facteurs $t[j..j+\ell-1]$. Tester chacun avec l’algorithme de Q3 dans $s$. Lorsqu’il apparaît et qu’il est plus long que le meilleur facteur mémorisé, mémoriser ses bornes à sa place. Tout facteur commun non vide est testé. Le résultat vaut $\varepsilon$ si aucun n’existe.

Pour chaque longueur $\ell$, le coût est $O(n\ell(m-\ell+1))$. La somme sur les $m$ longueurs donne **$O(nm^3)$**. Si l’un des mots est vide, on renvoie directement $\varepsilon$.

### Q5

#### Solution

Pour chaque décalage $d$ de 1 à $n-1$, parcourir les indices $a$ de 1 à $n-d$ en testant $s[a]=s[a+d]$. Émettre une répétition pour chaque plage maximale non vide $[u,v]$ de tests vrais, y compris la dernière plage si elle atteint $n-d$. Le triplet associé est $(u,u+d,v-u)$ et le facteur est $s[u..v]$. Chaque plage maximale s’arrête à un désaccord ou à une borne, à gauche comme à droite. Réciproquement, un triplet maximal de facteur non vide détermine une telle plage pour son décalage. Les occurrences peuvent se chevaucher.

Le balayage coûte **$\Theta(n^2)$**. Pour détecter les doublons, insérer les facteurs dans un arbre de préfixes et compter combien de facteurs s’achèvent à chaque sommet. Un compteur supérieur à 1 signale un doublon. L’alphabet étant fixe, une transition coûte $O(1)$. Pour un décalage donné, les plages sont disjointes et leurs longueurs totalisent au plus $n-d$. La détection conserve donc **le temps $O(n^2)$**, avec $O(n^2)$ d’espace dans cette implémentation.

## Partie 2 — Algorithme avancé pour la recherche de motifs

### Q1

#### Solution

On compare chaque suffixe de `aabcaabdaaabc` au début du mot, lettre par lettre. Pour $g_i$ et $d_i$, on garde l’intervalle précédent tant que le nouveau préfixe apparié ne finit pas strictement plus loin à droite.

| $i$ | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $L(i)$ | 1 | 0 | 0 | 3 | 1 | 0 | 0 | 2 | 4 | 1 | 0 | 0 |
| $g_i$ | 2 | 2 | 2 | 5 | 5 | 5 | 5 | 9 | 10 | 10 | 10 | 10 |
| $d_i$ | 2 | 2 | 2 | 7 | 7 | 7 | 7 | 10 | 13 | 13 | 13 | 13 |

### Q2

#### Solution

Si le suffixe $s[k..n]$ est entièrement reconnu, on donne à $i$ la valeur $n-k+2$ sans lire de lettre hors du mot. Avec cette convention, la comparaison de gauche à droite donne

$$\boxed{L(k)=i-1}$$

Si $i=1$, la longueur est nulle et on garde $(g_{k-1},d_{k-1})$. Sinon le nouvel intervalle commence strictement après $d_{k-1}$ et devient donc le meilleur.

$$\boxed{g_k=k}$$

$$\boxed{d_k=k+i-2}$$

### Q3

#### Solution

**a.** Notons $g=g_{k-1}$ et $d=d_{k-1}$. Puisque $k\le d$, l’intervalle $[g,d]$ est non vide. Par définition,

$$s[g..d]=s[1..L(g)]$$

En supprimant les $k-g$ premiers caractères de ces deux facteurs, on obtient

$$\boxed{s[k..d]=s[k-g+1..L(g)]}$$

**b.** Posons $p=k-g+1$ et $b=d-k+1$. Comme $2\le g<k$, $p$ appartient aux indices déjà traités. Si $L(p)<b$, les $L(p)$ premières lettres puis la lettre de désaccord sont toutes dans le facteur identifié en a. Il vient

$$\boxed{L(k)=L(p)}$$

Le nouveau facteur apparié, s’il est non vide, finit avant $d$. **Les deux bornes $g$ et $d$ sont conservées.**

**c.** Si $L(p)\ge b$, les $b$ premières lettres concordent. Dans la définition imprimée de $j$, il faut commencer au premier indice encore inconnu, comparer à l’indice relatif au début $k$ et traiter la fin du mot par $n+1$. Soit $E$ l’ensemble des indices $r$ de $d+1$ à $n$ tels que $s[r]\ne s[r-k+1]$. Le premier désaccord ou l’épuisement du mot donne

$$j=\min\bigl(E\cup\{n+1\}\bigr)$$

$$\boxed{L(k)=j-k}$$

$$\boxed{d_k=j-1}$$

Si $j=d+1$, l’ancien intervalle se termine aussi à $j-1$ et $g_k=g$. Si $j>d+1$, le nouveau facteur finit plus à droite et $g_k=k$.

### Q4

#### Solution

Les tableaux ont des indices commençant à 1.

```text
PRÉFIXES(s)
    n ← |s|
    si n < 2
        renvoyer trois tableaux de résultats vides
    g[1], d[1] ← 0, 0
    pour k de 2 à n inclus
        g[k], d[k] ← g[k-1], d[k-1]
        longueur ← 0
        si k ≤ d[k-1]
            p ← k - g[k-1] + 1
            longueur ← d[k-1] - k + 1
            si L[p] < longueur
                L[k] ← L[p]
                passer à l'itération suivante
        tant que k + longueur ≤ n
            si s[k+longueur] ≠ s[1+longueur]
                sortir de la boucle tant que
            longueur ← longueur + 1
        L[k] ← longueur
        si longueur > 0 et k + longueur - 1 > d[k-1]
            g[k], d[k] ← k, k + longueur - 1
    renvoyer les tableaux L, g, d sur les indices 2 à n
```

Les branches appliquent Q2, Q3b et Q3c. Chaque comparaison réussie concerne un indice strictement au-delà de l’ancien $d$ et l’indice du dernier succès est couvert par le nouveau $d$. Les succès se chargent donc à des indices distincts. Il y a au plus un échec par itération. **Le temps et l’espace sont $O(n)$.**

### Q5

#### Solution

Posons $m=|P|$ et $n=|T|$. Calculer les longueurs $L$ du mot $P\#T$. Pour un motif de longueur positive, une occurrence à la position $i$ de $T$ est reconnue exactement lorsque

$$\boxed{L(m+1+i)=m}$$

Les $m$ premières lettres doivent coïncider avec celles de $P$. La lettre suivante du préfixe est $\#$, absente de $T$, donc la longueur mesurée ne dépasse pas $m$. On parcourt les $n$ positions du texte et on renvoie celles qui satisfont le test. **La complexité est $O(m+n)$.** Pour $P=\varepsilon$, on renvoie directement les $n+1$ coupures de $T$.

## Partie 3 — Arbre des suffixes

Dans cette partie, $n=|s|$. Pour $s$ vide, on initialise l’arbre à la racine seule. Pour $s$ non vide, une arête porte le facteur indiqué par le couple attaché à son nœud d’arrivée. On distingue l’étiquette du chemin jusqu’au père, qui est l’« étiquette depuis la racine » définie page 4, du **mot du sommet**, qui inclut sa propre arête. Un chemin peut s’arrêter à un sommet explicite ou à l’intérieur d’une arête.

### Q1

#### Solution

Pour `mississipi`, on obtient l’arbre suivant. Les nombres entre crochets indiquent les bornes inclusives de chaque étiquette. Les nombres après les flèches sont les positions initiales des suffixes aux feuilles.

```text
racine [1,0]
├─ [9,10] pi → 9
├─ [3,3] s
│  ├─ [4,5] si
│  │  ├─ [6,10] ssipi → 3
│  │  └─ [9,10] pi → 6
│  └─ [5,5] i
│     ├─ [6,10] ssipi → 4
│     └─ [9,10] pi → 7
├─ [2,2] i
│  ├─ [3,5] ssi
│  │  ├─ [6,10] ssipi → 2
│  │  └─ [9,10] pi → 5
│  └─ [9,10] pi → 8
└─ [1,10] mississipi → 1
```

Le suffixe commençant en position 10 s’arrête au sommet de mot `i`. Les neuf autres s’arrêtent chacun à leur propre feuille.

### Q2

#### Solution

À l’initialisation, le chemin du mot $s[1..1]$ est présent. Si, avant un appel, $s[j..i-1]$ existe, `ajoute` laisse l’arbre intact quand $s[j..i]$ existe déjà. Sinon elle ajoute une feuille au point où se termine $s[j..i-1]$, après avoir éventuellement scindé l’arête qui le porte. Le chemin $s[j..i]$ existe après l’appel et tous les anciens chemins sont conservés. En fin d’étape $i-1$, on dispose ainsi de $s[j..i-1]$ pour tout $j<i$. Si $j=i$, le mot vide s’arrête à la racine. **L’invariant demandé suit par récurrence sur les étapes.**

### Q3

#### Solution

La racine n’a initialement qu’un fils. L’ajout à un sommet introduit une lettre initiale encore absente parmi ses fils, puisque le chemin prolongé manquait. Une scission donne deux fils de lettres initiales distinctes pour la même raison. Le morceau de l’ancienne arête qui mène au nouveau branchement garde son initiale et la suite de l’ancienne arête garde ses fils. **Les initiales des fils d’un même sommet sont donc toujours distinctes.**

Un chemin se détermine alors sans ambiguïté en choisissant à chaque sommet le seul fils compatible. Pour désigner le nœud où finit une lecture non vide, on prend l’arête sur laquelle la dernière lettre a été lue, fin incluse. Si $e$ est le mot de son père, $e$ doit donc être un **préfixe strict** de $t$. Le chemin vide s’arrête à la racine et le résultat de `trouve` peut désigner une feuille comme le requiert le cas 1. Avec deux conditions de préfixe non strictes, la conclusion littérale de Q3 est fausse. Par exemple `s` dans l’arbre de Q1 peut aussi être considéré comme un préfixe arrêté avant la première lettre de l’arête `si`.

### Q4

#### Solution

Le nombre d’appels est $\sum_{i=2}^n i$, soit $\Theta(n^2)$ au total. Chaque chemin parcouru par `trouve` comporte au plus $n$ arêtes, leurs étiquettes étant non vides. Les modifications finales sont en nombre constant. **Le coût est $O(n^3)$** dans le modèle de l’énoncé.

### Q5

#### Solution

Une feuille d’origine $q$ porte le suffixe complet $s[q..n]$. Les scissions changent le découpage de son chemin en arêtes et conservent son mot. Si la feuille a été créée à l’étape $h$, le préfixe $s[q..h]$ était absent avant l’insertion. Ce préfixe ne peut donc pas apparaître en une position $p<q$. Une telle occurrence finirait en $p+h-q<h$ et son chemin serait déjà présent d’après Q2. La propriété vaut aussi pour la feuille initiale d’origine 1.

Au stade $j$ de l’étape $i$, toute feuille dont le chemin porte $s[j..i]$ a une origine $q\le j$. En effet, si $q>j$, elle a été créée à une étape $h<i$. Son préfixe de création, de longueur $h-q+1$, serait reconnu en $j$, contrairement à la propriété précédente. De plus, si la feuille d’origine $j$ existe, aucune feuille d’origine $q<j$ ne peut aussi porter ce chemin, par la même propriété appliquée cette fois à la feuille $j$. Le point d’arrêt est donc sur l’arête de cette seule feuille, à la position $i$ dans son intervalle, ce qui caractérise le cas 1. **Cette feuille persiste et le cas 1 se répète à ce stade à toutes les étapes ultérieures.**

### Q6

#### Solution

Au cas 3, le chemin de $s[j..i]$ existe mais ne s’arrête pas sur l’arête de la feuille d’origine $j$ à la position $i$. Il est donc porté par une feuille d’origine $q<j$, d’après Q5. Pour $j'>j$ à la même étape, le facteur $s[j'..i]$ apparaît aussi à la position $q+j'-j$. Cette position est inférieure à $j'$ et l’occurrence finit avant $i$, donc son chemin était déjà présent avant l’étape $i$. Le cas 2 est exclu. Une feuille d’origine $j'$ est également exclue, car son préfixe de création serait reconnu en une position strictement plus petite. **Tous les stades suivants de cette étape relèvent donc du cas 3.**

### Q7

#### Solution

Conserver le plus petit indice $j$ pour lequel aucune feuille n’a été créée. On démarre en $j=2$ et on reprend cet indice à chaque étape. Un cas 2 crée la feuille d’origine $j$ et fait avancer $j$ d’une unité. Au premier cas 3 on termine l’étape en laissant $j$ inchangé. S’il ne reste aucun stade à traiter, on passe aussi à l’étape suivante. Q5 permet d’omettre les stades précédant $j$ et Q6 ceux qui suivent le premier cas 3.

On visite ainsi **$O(n)$ stades** au total, car chaque visite crée une feuille ou termine une étape. On obtient en particulier le **temps $O(n^2)$** avec `trouve` en $O(n)$ par appel. Le pseudo-code initial avait déjà $O(n^2)$ itérations et sa borne d’opérations est cubique.

### Q8

#### Solution

On considère une vraie scission au stade $j$ de l’étape $i+1$. Pour les liens suffixes, le libellé d’un sommet est son mot à la fin de son arête. Soit $\alpha=s[j..i]$, soit $c=s[i+1]$ et soit $b$ la lettre qui prolongeait $\alpha$ sur l’ancienne arête. On a $b\ne c$. Cette arête est portée par une ancienne feuille d’origine $q$. Si $q>j$, sa création a eu lieu au plus tard à l’étape $i$ et son préfixe de création serait reconnu en $j$, comme dans Q5. Si $q=j$, la lettre suivante serait $c$. Ainsi $q<j$.

Posons $\alpha'=s[j+1..i]$. Le chemin $\alpha'b$ existait avant l’étape $i+1$, car l’occurrence commençant en $q+1$ finit en $q+i-j+1\le i$. Au plus tard à la fin du stade $j+1$, le chemin $\alpha'c$ existe aussi. Comme les continuations sont distinctes, **$\alpha'$ atteint un sommet explicite de branchement**, ou la racine si $\alpha'$ est vide.

### Q9

#### Solution

Dans un arbre dont les liens suffixes ont été établis, considérons un lien du sommet de mot $\alpha$ vers celui de mot $\alpha'$ obtenu en supprimant la première lettre. Chaque sommet non racine du chemin vers $\alpha$, sommet final compris, est un branchement. Il a, par Q8, un sommet homologue pour son mot privé de la première lettre. Ces mots sont des préfixes de $\alpha'$ de longueurs distinctes. Ils correspondent donc à autant de sommets différents sur le chemin vers $\alpha'$. Il manque au plus un sommet par rapport au chemin initial, d’où

$$\boxed{\operatorname{Prof}(v_1)-\operatorname{Prof}(v_2)\le 1}$$

### Q10

#### Solution

Utiliser les stades de Q7. Les arêtes sont des couples d’indices. On garde, pour chaque sommet, son père, son lien suffixe s’il existe et un tableau de fils indexé par première lettre. Ce tableau a taille constante puisque l’alphabet est fixe. Une position sur un chemin se représente par un sommet explicite ou par une arête et un décalage. Une scission insère un sommet au milieu de l’arête en préservant l’identité du sommet situé à l’ancienne extrémité, ce qui préserve les liens déjà établis.

Au stade $j$ de l’étape $i+1$, la position active est celle de $s[j..i]$. À la première étape utile, $i=1$ et $j=2$, elle est à la racine. On teste l’unique lettre $s[i+1]$ à partir de cette position en temps constant, par lecture sur l’arête ou par accès au tableau des fils. Si elle est présente, le cas 3 termine l’étape avec la position prolongée, qui sera active à l’étape suivante. Sinon, on ajoute la feuille, avec une scission si nécessaire.

Après un ajout, pour passer au stade suivant de la même étape, il faut atteindre $s[j+1..i]$. Si la position précédente était un ancien sommet non racine, suivre son lien suffixe. Si elle a été créée par scission, partir du lien suffixe de son père $F$ et redescendre avec le morceau d’arête qui allait de $F$ à la position précédente. Si $F$ est la racine, on part de la racine et on retire la première lettre de ce morceau. Le mot recherché est connu et son chemin existe. On choisit donc le fils par sa première lettre, on compare la longueur restante à la longueur de l’arête, puis on saute l’arête ou on s’arrête dedans. Si le nouveau sommet issu d’une scission attend un lien, on l’affecte lors de cette descente quand la cible est déjà explicite, ou après le stade suivant sinon, par Q8. Quand le dernier stade d’une étape crée une feuille à la racine, l’étape suivante repart de la racine.

Pour le coût total, prendre comme potentiel le nombre d’arêtes complètes jusqu’à la position active. Un lien direct le fait baisser d’au plus 1 par Q9. Après une scission, se placer au père coûte au plus une unité de potentiel, puis suivre le lien de ce père en coûte au plus une autre. Les liens nécessaires sont disponibles, car on utilise le lien d’un sommet dont le mot est plus court que celui du sommet fraîchement scindé. Si un lien de l’itération précédente attendait sa cible, sa source était plus longue que la position active, et ne pouvait donc être ce père ni un de ses ancêtres. Les prolongements réussis ne font pas baisser le potentiel. Chaque arête entière sautée augmente le potentiel de 1. Il y a $O(n)$ stades, le potentiel est compris entre 0 et $n$, et le total de ses baisses est $O(n)$. Il y a donc $O(n)$ sauts d’arêtes et au plus un dernier pas partiel par descente. **La construction prend $O(n)$ temps et $O(n)$ espace.**

### Q11

#### Solution

Dans $s\#$, deux suffixes non vides distincts sont incomparables pour l’ordre préfixe. En effet, $\#$ est leur dernière lettre et apparaît une seule fois dans le mot. Si un suffixe était un préfixe d’un autre, tous deux atteindraient $\#$ après le même nombre de lettres et auraient le même début. Par Q2 et l’insertion du dernier stade, tous les suffixes de $s\#$ ont un chemin. Chacun s’achève sur une feuille distincte, car tout chemin se prolonge jusqu’à une feuille et toute feuille porte un suffixe complet. **Il y a $n+1$ feuilles**, celles des $n$ suffixes non vides de $s$ prolongés par $\#$ et celle du suffixe $\#$ seul.

## Partie 4 — Applications de l’arbre des suffixes

### Q1

#### Solution

Fixer un ordre sur l’alphabet et placer $\#$ avant toutes les lettres. Parcourir l’arbre en profondeur en visitant les fils dans l’ordre de leur première lettre. Pour deux feuilles, leur première divergence est le premier caractère de deux arêtes issues du même sommet. L’ordre de parcours est donc lexicographique. Le rang de $\#$ assure qu’un suffixe de $s$ précède ses prolongements éventuels. Ignorer la feuille $\#$ et **renvoyer les indices initiaux des suffixes**. Chaque nœud coûte un temps constant, d’où **$O(n)$** avec alphabet fixe.

### Q2

#### Solution

Soit $m=|P|$. Pour $m>n$, renvoyer la liste vide. Sinon, lire $P$ dans l’arbre des suffixes de $T$, en cherchant chaque arête par sa première lettre et en vérifiant l’égalité caractère par caractère sur l’arête. Au premier désaccord, il n’y a aucune occurrence. Si le chemin existe, les feuilles sous le point atteint donnent exactement les positions voulues, y compris si ce point est à l’intérieur d’une arête. Pour le motif vide, elles donnent les $n+1$ coupures.

La lecture coûte $O(m+1)$. Le sous-arbre parcouru a $k$ feuilles et chaque nœud non terminal a au moins deux fils, à l’exception possible de sa racine. On en extrait les positions en $O(k+1)$. Le coût après construction est ainsi **$O(m+k+1)$** si $m\le n$, ce qui donne la borne demandée **$O(n+k)$** pour un texte non vide. La partie 2 coûte $O(n+m+1)$ à chaque recherche. L’arbre coûte $O(n+1)$ à construire une seule fois et évite de reparcourir tout le texte pour chaque motif.

### Q3

#### Solution

Notons $\ell$ la longueur du facteur répété. Dans la partie 1, le troisième paramètre est un décalage égal à $\ell-1$. La formule imprimée dans cette question emploie ce paramètre comme une longueur. Soit $u=T[i_1..i_1+\ell-1]$, qui apparaît aussi en $i_2$. Les deux lettres à droite de ces occurrences sont distinctes en comptant $\#$ en fin de texte. Sinon, le triplet se prolongerait à droite. Dans l’arbre, le point atteint après lecture de $u$ est donc un sommet de branchement. **Le mot $u$ est bien l’étiquette depuis la racine de deux fils distincts**, selon la définition de la page 4.

Chaque répétition maximale distincte donne ainsi un sommet de branchement différent, et l’arbre a $n+1$ feuilles. Il y a donc **$O(n)$ mots répétés maximaux distincts**.

### Q4

#### Solution

Attribuer à chaque feuille d’origine $i$ le caractère $T[i-1]$, sauf si $i=1$, auquel cas on lui attribue un symbole spécial de début. En parcours postfixe, calculer pour chaque sommet l’ensemble des caractères précédant les suffixes de ses feuilles. On le représente par un ensemble sur l’alphabet augmenté, de taille constante.

Pour chaque sommet de branchement non racine dont l’ensemble contient au moins deux caractères, émettre le mot du sommet. La condition est nécessaire par maximalité à gauche. Elle est suffisante, car il existe alors deux feuilles de fils distincts ayant des caractères précédents distincts. En effet, si chaque paire de feuilles de fils différents avait le même caractère précédent, fixer des feuilles dans deux fils différents imposerait ce caractère dans tous les fils et toutes leurs feuilles. La paire obtenue ne peut être prolongée ni à gauche, grâce à ces caractères, ni à droite, grâce aux deux arêtes distinctes.

La profondeur en lettres et l’origine d’une feuille témoin donnent les bornes du mot en temps constant. **Le parcours et la sortie en références prennent $O(n)$**, avec une seule émission par mot. Recopier les lettres ou énumérer tous les triplets peut prendre davantage de temps.

### Q5

#### Solution

Construire le trie comprimé de tous les suffixes du mot obtenu en écrivant $s$, un séparateur $\#_1$, puis $t$ et un séparateur final $\#_2$. Les séparateurs sont distincts et absents de l’alphabet. Le second tient lieu de caractère terminal unique. Marquer chaque feuille selon que son suffixe commence à une lettre de $s$ ou de $t$, et ignorer celles qui commencent aux séparateurs. Une marque de chaque couleur sous un même point indique un facteur commun. Un tel facteur ne traverse pas de séparateur, puisque les deux suffixes partent de mots différents et que chaque séparateur est unique.

Calculer en parcours d’arbre les marques présentes sous chaque sommet et sa profondeur en lettres par addition des longueurs d’arêtes. Sur l’intérieur d’une arête, toutes les feuilles descendantes sont celles du sommet à son extrémité. Un plus long facteur commun est donc représenté par **un sommet de profondeur maximale portant les deux couleurs**. Si aucun facteur commun non vide n’existe, renvoyer $\varepsilon$, ce qui couvre aussi le cas où l’un des mots est vide. Les bornes se lisent à l’aide de la profondeur et de l’origine d’une feuille témoin. **Le temps est $O(|s|+|t|+1)$.**

## Bilan

Le calcul des préfixes communs en partie 2 fournit une recherche de motif linéaire pour un texte et un motif donnés. L’arbre des suffixes indexe un texte en temps linéaire. Ses branchements caractérisent les divergences à droite, ses feuilles renseignent les occurrences et les caractères précédant les feuilles permettent de tester les prolongements à gauche.

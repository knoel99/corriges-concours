# ENS MP — Informatique 2003 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures étudie la recherche de motifs, les facteurs communs et les répétitions maximales. Aux recherches directes de la partie 1 succèdent deux constructions linéaires, le calcul de longueurs de préfixes en partie 2 et celui d’un arbre des suffixes en partie 3. La partie 4 exploite cet arbre. Les 26 questions sont numérotées par partie.

Les indices commencent à 1, les deux bornes de $s[i..j]$ sont incluses et $\varepsilon$ désigne le mot vide. Le pseudo-code utilise les primitives du préambule. Un facteur est représenté par le mot source et ses bornes. L’alphabet est de taille fixe.

## Partie 1 — Quelques problèmes d’algorithmique des mots

### Q1

#### Solution

```text
COMPARE_SOUS_CHAÎNE(s, t, i, j, k)
    si i = 0 ou j = 0 ou i + k > |s| ou j + k > |t|
        renvoyer faux
    pour r de 0 à k inclus
        si s[i + r] ≠ t[j + r]
            renvoyer faux
    renvoyer vrai
```

Les bornes sont contrôlées avant tout accès. S’il n’y a aucun désaccord, les $k+1$ couples de lettres sont examinés. Le temps maximal pour des indices valides est **$\Theta(k+1)$** et l’espace auxiliaire est constant. Un rejet sur les bornes coûte un temps constant.

### Q2

#### Solution

Un facteur de longueur $m$ débutant en $i$ finit en $i+m-1$. On prend donc pour dernier départ $n-m+1$. Avec les bornes imprimées, le facteur aurait une lettre de trop et les langages demandés seraient trivialement $\varnothing$ et $\mathcal A^*$.

Avec les bornes corrigées, avoir au moins une occurrence de $c$ équivaut à pouvoir écrire le texte sous la forme $xcy$. Le langage correspondant est

$$\boxed{L_+=\mathcal A^*\{c\}\mathcal A^*}$$

Le membre de droite est rationnel par finitude de l’alphabet, étoile et concaténation. Le langage des textes sans occurrence est son complémentaire dans $\mathcal A^*$. On le reconnaît en échangeant les états finaux et non finaux d’un automate déterministe complet du premier langage. **Les deux langages sont rationnels.**

### Q3

#### Solution

```text
OCCURRENCES(c, t)
    m ← |c|
    n ← |t|
    si m = 0
        renvoyer la liste des entiers de 1 à n + 1
    R ← []
    pour i de n - m + 1 à 1 par pas de -1
        si COMPARE_SOUS_CHAÎNE(c, t, 1, i, m - 1)
            R ← i :: R
    renvoyer R
```

Chaque départ admissible est essayé une seule fois, y compris en cas de chevauchement. L’ajout en tête donne la liste croissante. Si $m>n$, la boucle est vide. Pour des longueurs positives, les $n$ essais au plus coûtent chacun $O(m)$, soit **$O(mn)$**. Le motif vide est présent aux $n+1$ coupures, à énumérer en temps linéaire.

### Q4

#### Solution

Comme en Q2, un facteur de longueur $\ell$ occupe les indices de $i$ à $i+\ell-1$. On examine les longueurs possibles dans l’ordre décroissant.

```text
FACTEUR_COMMUN(s, t)
    n ← |s|
    m ← |t|
    pour ℓ de min(n, m) à 1 par pas de -1
        pour j de 1 à m - ℓ + 1
            pour i de 1 à n - ℓ + 1
                si COMPARE_SOUS_CHAÎNE(s, t, i, j, ℓ - 1)
                    renvoyer s[i..i + ℓ - 1]
    renvoyer ε
```

Toutes les paires de départs des longueurs supérieures à la première longueur retenue ont échoué. Le facteur renvoyé est donc de longueur maximale. En sommant pour les longueurs de 1 à $m$, on majore le nombre de comparaisons par

$$n\sum_{\ell}\ell(m-\ell+1)=\frac{nm(m+1)(m+2)}{6}$$

On obtient **$O(nm^3)$** pour des mots non vides et une réponse immédiate si l’un est vide.

### Q5

#### Solution

Le dernier décalage du triplet est pris positif ou nul. Fixons la distance $d=i_2-i_1$. Une répétition maximale correspond exactement à une plage maximale de comparaisons vraies entre les lettres d’indices $a$ et $a+d$. On émet le facteur et l’on peut conserver son triplet témoin.

```text
pour d de 1 à n - 1
    a ← 1
    tant que a ≤ n - d
        si s[a] ≠ s[a + d]
            a ← a + 1
        sinon
            u ← a
            tant que a ≤ n - d et alors s[a] = s[a + d]
                a ← a + 1
            émettre s[u..a - 1] avec le triplet (u, u + d, a - 1 - u)
```

Le test `et alors` n’évalue la seconde condition que si la première est vraie. À chaque extrémité d’une plage, un bord du mot ou un désaccord interdit le prolongement correspondant. Réciproquement, tout triplet maximal de longueur positive détermine une plage entière pour sa distance.

Le coût du balayage est **$\Theta(n^2)$**. Pour détecter les doublons, insérer les facteurs émis dans un arbre de préfixes et incrémenter un compteur au sommet où se termine chaque insertion. Un compteur dépassant 1 identifie un mot répété dans la liste. Pour chaque distance, la somme des longueurs insérées est au plus $n-d$ par disjonction des plages. Avec un tableau de fils par lettre, **le temps total reste quadratique** et l’espace utilisé est $O(n^2)$.

## Partie 2 — Algorithme avancé pour la recherche de motifs

### Q1

#### Solution

Pour `aabcaabdaaabc`, les préfixes non vides retrouvés aux positions 2, 5, 6, 9, 10 et 11 sont respectivement `a`, `aab`, `a`, `aa`, `aabc` et `a`. On ne change de départ qu’en cas de progrès strict de l’extrémité droite.

| $i$ | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $L(i)$ | 1 | 0 | 0 | 3 | 1 | 0 | 0 | 2 | 4 | 1 | 0 | 0 |
| $g_i$ | 2 | 2 | 2 | 5 | 5 | 5 | 5 | 9 | 10 | 10 | 10 | 10 |
| $d_i$ | 2 | 2 | 2 | 7 | 7 | 7 | 7 | 10 | 13 | 13 | 13 | 13 |

### Q2

#### Solution

Si le suffixe entier concorde, on pose $i=n-k+2$, premier rang après ce suffixe. Dans tous les cas, le nombre de succès précédant l’arrêt donne

$$\boxed{L(k)=i-1}$$

- Si $i=1$, la longueur est nulle et **$(g_k,d_k)=(g_{k-1},d_{k-1})$**.
- Si $i>1$, l’intervalle non vide commence après l’ancien bord droit. **$(g_k,d_k)=(k,k+i-2)$**.

### Q3

#### Solution

**a.** Écrivons $g=g_{k-1}$ et $d=d_{k-1}$. L’hypothèse $k\le d$ garantit l’existence d’un intervalle non vide. Par définition,

$$s[g..d]=s[1..L(g)]$$

On retire les $k-g$ premières lettres des deux membres.

$$\boxed{s[k..d]=s[k-g+1..L(g)]}$$

**b.** Posons $p=k-g+1$ et $b=d-k+1$. Puisque $2\le g<k$, la valeur $L(p)$ est déjà calculée. Si $L(p)<b$, l’égalité établie en a transporte à la fois les lettres concordantes et le premier désaccord. Ainsi

$$\boxed{L(k)=L(p)}$$

Le nouveau préfixe finit strictement avant $d$ s’il est non vide. On garde **$(g_k,d_k)=(g,d)$**.

**c.** Si $L(p)\ge b$, la concordance est acquise jusqu’à $d$ inclus. La définition imprimée de $j$ est circulaire. On examine les indices $r$ de $d+1$ à $n$. On note $j$ le premier pour lequel $s[r]\ne s[r-k+1]$, avec la valeur $n+1$ en l’absence de désaccord. Alors

$$\boxed{L(k)=j-k}$$

$$\boxed{d_k=j-1}$$

Si $j>d+1$, le nouveau maximum est strict et $g_k=k$. Si $j=d+1$, il y a égalité et **$g_k=g$** par priorité au plus petit départ. Les seuls indices $j$ et $k$ ne déterminent donc pas toujours $g_k$.

### Q4

#### Solution

```text
PRÉFIXES(s)
    n ← |s|
    si n < 2
        renvoyer trois tableaux vides
    g ← 0
    d ← 0
    pour k de 2 à n
        h ← 0
        si k ≤ d
            h ← min(L[k - g + 1], d - k + 1)
        si k + h > d
            tant que k + h ≤ n et alors s[k + h] = s[1 + h]
                h ← h + 1
        L[k] ← h
        si h > 0 et k + h - 1 > d
            g ← k
            d ← k + h - 1
        G[k] ← g
        D[k] ← d
    renvoyer L, G, D sur les indices de 2 à n
```

Au début de l’itération, les variables $g,d$ décrivent l’intervalle retenu à l’indice précédent. Si $k+h\le d$, le désaccord est déjà connu par Q3b. Dans les autres cas, on poursuit les comparaisons à la première lettre inconnue, conformément à Q2 et Q3c.

Chaque succès explicite porte sur une position au-delà de l’ancien bord droit, couverte ensuite par le nouveau. Ce bord ne recule jamais. Il y a au plus $n$ succès et un échec par départ au plus. **Le nombre de comparaisons, le temps et l’espace sont en $O(n)$.**

### Q5

#### Solution

Former $s=P\#T$ et calculer sa table $L$. Posons $m=|P|$. Pour $m>0$, parcourir les positions $i$ de $T$ et retenir exactement celles vérifiant

$$\boxed{L(m+1+i)=m}$$

En effet, la position $i$ du texte devient $m+1+i$ dans $s$. Une concordance de longueur $m$ donne exactement le motif et ne peut se prolonger, car $\#$ est absent de $T$. Pour le motif vide, on renvoie les $n+1$ coupures. Le coût total est **$O(m+n)$** pour une entrée non vide.

## Partie 3 — Arbre des suffixes

On pose $n=|s|$. Une arête porte le facteur décrit par son sommet d’arrivée. On note $W(v)$ le mot lu jusqu’à ce sommet **arête entrante comprise**. L’« étiquette depuis la racine » d’un fils de $u$ au sens de la page 4 est donc $W(u)$. Les liens suffixes porteront sur les mots $W$. Pour un mot vide, on prend la racine seule.

### Q1

#### Solution

Pour `mississipi`, les intervalles ci-dessous sont ceux des arêtes et les flèches indiquent les départs des suffixes aux feuilles. L’ordre respecte les insertions en tête et l’ordre des deux fils lors d’une scission.

```text
[1,0] racine
├── [9,10] pi                          → 9
├── [3,3] s
│   ├── [4,5] si
│   │   ├── [6,10] ssipi               → 3
│   │   └── [9,10] pi                  → 6
│   └── [5,5] i
│       ├── [6,10] ssipi               → 4
│       └── [9,10] pi                  → 7
├── [2,2] i
│   ├── [3,5] ssi
│   │   ├── [6,10] ssipi               → 2
│   │   └── [9,10] pi                  → 5
│   └── [9,10] pi                      → 8
└── [1,10] mississipi                  → 1
```

À l’étape 9, la lettre `p` provoque les scissions après `issi`, `ssi`, `si` et `i`, puis la création de la branche `p` à la racine. **Il y a neuf feuilles.** Le suffixe de départ 10 finit au sommet de mot `i`.

### Q2

#### Solution

Le premier chemin $s[1..1]$ existe dès l’initialisation. Supposons qu’au début d’une étape $i$ tous les mots $s[j..i-1]$ pour $j<i$ aient leur chemin. Pour $j=i$, le mot vide a le sien à la racine.

Tout appel qui réussit à lire la lettre supplémentaire conserve l’arbre. En cas d’échec, `ajoute` greffe la feuille d’étiquette $s[i..n]$ au bout du chemin déjà connu. Une éventuelle scission conserve par concaténation l’ancienne étiquette et tous les chemins existants. Ainsi, **avant chaque appel le chemin requis subsiste**, et en fin d’étape tous les mots $s[j..i]$ ont un chemin. Cela prouve l’invariant par récurrence.

### Q3

#### Solution

Initialement, la racine a un seul fils. L’insertion en fin d’arête se fait précisément parce qu’il manque un fils commençant par $s[i]$. Lors d’une scission, les deux nouveaux départs portent les lettres différentes $s[z+1]$ et $s[i]$. L’initiale de l’arête raccourcie reste inchangée et les anciens fils restent groupés. **Deux arêtes issues d’un même sommet ont toujours des initiales distinctes.**

À chaque branchement, la prochaine lettre impose donc le fils. Pour un mot non vide, le nœud terminal est celui dont l’arête porte la dernière lettre lue, extrémité droite comprise. L’étiquette $e$ avant cette arête est un préfixe **strict** du mot. Le mot vide finit à la racine. Il faut autoriser une feuille pour `trouve`, comme au cas 1.

Avec les deux préfixes larges de la formulation littérale, l’unicité du nœud est fausse. Pour le mot `s` en Q1, les deux sommets internes de mots `ssi` et `si` ont tous deux `s` pour étiquette avant leur arête.

### Q4

#### Solution

La double boucle effectue $\sum_{i=2}^n i$ appels. Un chemin a au plus $n$ arêtes non vides. Un appel à `trouve` coûte donc $O(n)$ et les modifications de listes et d’indices coûtent $O(1)$. **Le coût total est $O(n^3)$.**

### Q5

#### Solution

Toute feuille créée au stade $q$ de l’étape $h$ porte, sur son chemin complet, $s[q..n]$. Son arête terminale commence à l’indice $h$. Une scission peut en déplacer le début vers la droite, sans changer le suffixe ni la correspondance des indices. On appelle $q$ l’origine de la feuille. La feuille initiale a pour origine 1.

Le facteur $s[q..h]$ n’a aucune occurrence de départ plus petit que $q$. Une telle occurrence finirait avant $h$ et, d’après Q2, son chemin existerait déjà, ce qui exclurait la création. Cette propriété est immédiate pour la feuille initiale.

Si l’on est au cas 1 au stade $j$ de l’étape $i$, la lecture finit à l’indice $i$ sur une feuille. Son origine est donc $j$. À toute étape ultérieure $m$, le chemin $s[j..m]$ subsiste sur cette feuille. Aucune feuille d’origine inférieure à $j$ ne le porte, d’après la propriété précédente. Une feuille d’origine $q>j$ créée à une étape $h\le m$ aurait un préfixe de création de longueur $h-q+1\le m-j+1$. Il serait reproduit en $j$, ce qui est impossible.

Ce chemin ne mène donc qu’à la feuille d’origine $j$. Tout sommet interne non racine ayant au moins deux fils, la lecture finit sur l’arête de cette feuille, à l’indice $m$. **Le cas 1 persiste.**

### Q6

#### Solution

Au cas 3, choisissons une feuille dont le chemin commence par $s[j..i]$. Son origine $q$ ne peut dépasser $j$ par l’argument du préfixe de création de Q5. Si elle valait $j$, cette feuille serait la seule possible et l’on aurait le cas 1. Ainsi $q<j$.

Considérons un stade ultérieur de la même étape, de rang $j'$. Le facteur $s[j'..i]$ apparaît en $q+j'-j$ et finit alors en $q+i-j<i$. D’après Q2, son chemin existe déjà. Cette occurrence plus ancienne interdit aussi une feuille d’origine $j'$ par Q5. Les cas 2 et 1 sont donc exclus. **Tous les stades suivants de l’étape sont au cas 3.**

### Q7

#### Solution

Le programme initial comporte déjà $O(n^2)$ itérations. On réduit aussi le nombre d’opérations à cet ordre. Une insertion au stade $j$ crée la feuille d’origine $j$. Dès lors le préfixe de création distingue cette feuille de toutes les autres, et l’argument de Q5 donne le cas 1 aux étapes suivantes. On mémorise le premier stade restant à traiter et l’on arrête chaque étape au premier cas 3, d’après Q6.

```text
initialiser A comme dans l’énoncé pour n ≥ 1
j ← 2
pour i de 2 à n
    tant que j ≤ i
        si le chemin s[j..i] existe dans A
            sortir de la boucle tant que
        insérer la feuille [i,n] au point atteint pour s[j..i-1]
        j ← j + 1
renvoyer A
```

Il y a au plus $n-1$ insertions et au plus un arrêt sur succès par étape. **On visite $O(n)$ stades**, d’où **$O(n^2)$ opérations** avec la recherche initiale.

### Q8

#### Solution

Supposons qu’une scission crée le sommet de mot $x=s[j..i]$. Notons $y=s[j+1..i]$ et $c=s[i+1]$. L’ancienne arête prolongeait $x$ par une lettre $b\ne c$. Une ancienne feuille témoin de $xb$ a une origine $q<j$. En effet, l’insertion traite le premier stade dépourvu de feuille, les origines déjà insérées étant consécutives d’après Q7.

Le mot $yb$ commence en $q+1$ et se termine en $q+i+1-j$. Il finit au plus en $i$, donc son chemin existe avant l’étape courante. À la fin du stade $j+1$, celui de $yc$ existe aussi. Ces deux continuations distinctes imposent **un sommet explicite de mot $y$**, la racine si $y$ est vide. C’est la cible du lien suffixe du nouveau sommet.

### Q9

#### Solution

Sur le chemin jusqu’à $v_1$, prenons chaque sommet explicite autre que la racine, y compris $v_1$. En supprimant la première lettre de son mot, on obtient par Q8 un sommet explicite du chemin jusqu’à $v_2$. Ces préfixes ont des longueurs distinctes. On a donc injecté tous les sommets du premier chemin, sauf la racine, dans le second.

$$\boxed{\operatorname{Prof}(v_1)-\operatorname{Prof}(v_2)\le 1}$$

Cette preuve s’applique dans l’arbre achevé et, en cours de construction, dès que les cibles des liens sur le chemin source existent.

### Q10

#### Solution

**Position active.** On applique Q7 en conservant, avant le stade $j$ de l’étape $m$, la position du mot $x=s[j..m-1]$. On la code par le dernier sommet explicite atteint $B$ et un reste $w$ tel que $x=W(B)w$. Ce reste, donné par ses indices, est vide ou un préfixe strict d’une arête issue de $B$. On commence à la racine avec un reste vide. Chaque sommet possède un tableau de fils par initiale, un père et, pour les branchements, un lien suffixe.

**Test et mise à jour.** On teste $s[m]$ en temps constant, au moyen du tableau ou de la lettre suivante sur l’arête. En cas de succès, on avance d’une lettre et on passe à l’étape suivante avec le même $j$. Sinon, on ajoute la feuille $[m,n]$ au bout de $x$, en scindant si nécessaire. On conserve lors d’une scission l’identité de l’ancienne extrémité pour préserver les liens existants.

**Passage au suffixe.** Après insertion, on incrémente $j$. Si $x$ est vide, l’étape est finie et l’on repart à la racine. Sinon, en utilisant le sommet $B$ mémorisé avant la scission éventuelle, on procède ainsi.

- Si $B$ est différent de la racine, suivre son lien suffixe puis lire $w$.
- Si $B$ est la racine, repartir de celle-ci et lire $w$ privé de sa première lettre.

Le chemin recherché existe par Q2. On peut donc sauter chaque arête entière en choisissant son initiale et en retranchant sa longueur, sans relire ses lettres. On termine éventuellement par un seul déplacement partiel.

**Liens.** Si une scission vient de créer un sommet, sa cible est la position obtenue par cette descente. On le relie aussitôt si elle est explicite, sinon dès la scission du stade suivant, garantie par Q8. Le seul lien éventuellement en attente en début de stade part d’un mot de longueur $|x|+1$. Il ne manque donc aucun lien sur le chemin jusqu’à $B$.

**Coût.** Prenons comme potentiel le nombre d’arêtes entières menant à $B$. Le départ par lien suffixe le diminue d’au plus une unité par Q9. Partir de la racine quand $B$ est la racine ne le diminue pas. Une extension réussie ne le réduit pas non plus. Chaque arête entière sautée ajoute une unité. Le potentiel, initialement nul, est majoré par $n$ et il y a $O(n)$ stades. La somme des nombres de sauts est donc $O(n)$. Le reste coûte un temps constant par stade, sur alphabet fixe. **La construction prend $O(n)$ opérations et $O(n)$ espace**, avec au plus une feuille et un branchement nouveaux par insertion.

### Q11

#### Solution

Après la dernière étape, tous les suffixes non vides de $s\#$ ont un chemin par Q2. Deux suffixes distincts ne sont jamais préfixes l’un de l’autre, car l’unique $\#$ doit clore chacun d’eux. Or tout chemin se prolonge jusqu’à une feuille et chaque feuille porte un suffixe complet. Chaque suffixe finit donc sur sa propre feuille. **On compte $n+1$ feuilles**, une pour chaque suffixe non vide de $s$ prolongé par le marqueur, et une pour $\#$ seul.

## Partie 4 — Applications de l’arbre des suffixes

### Q1

#### Solution

Placer $\#$ avant toutes les lettres de l’alphabet ordonné. Effectuer un parcours en profondeur, les fils étant visités par ordre croissant de leur initiale. Émettre à chaque feuille le départ du suffixe, sauf pour $\#$ seul. Si ces départs n’ont pas été conservés, celui d’une feuille de profondeur en lettres $h$ est $n+2-h$.

Deux suffixes divergent sur les initiales de deux arêtes issues d’un même sommet. Le premier visité est le plus petit, y compris si un suffixe de $s$ est préfixe de l’autre, grâce au rang de $\#$. Avec $n+1$ feuilles et au moins deux fils par branchement, le nombre de sommets est linéaire. **La liste ordonnée des suffixes par leurs indices est obtenue en $O(n)$**, l’alphabet étant fixe.

### Q2

#### Solution

Si $m=|P|$ dépasse $n$, la réponse est vide. Sinon, descendre en suivant $P$ depuis la racine. Choisir les arêtes par leur initiale et comparer leurs lettres avec celles du motif jusqu’à épuisement de celui-ci. Une arête manquante ou un désaccord donne la liste vide. En cas de succès, énumérer les origines des feuilles sous le point atteint, y compris lorsqu’il est intérieur à une arête.

Ce sont exactement les départs des suffixes préfixés par $P$. Le motif vide donne toutes les feuilles, soit les $n+1$ coupures. La descente coûte $O(m+1)$ et le sous-arbre de $k$ feuilles se parcourt en $O(k+1)$ car ses branchements ont au moins deux fils. La requête coûte donc **$O(m+k+1)$**, ce qui implique la borne demandée $O(n+k)$ pour $n>0$.

La partie 2 traite une recherche en $O(n+m)$ sans index. Ici, les $O(n)$ opérations de construction sont mutualisées entre toutes les recherches sur le même texte.

### Q3

#### Solution

Notons $t$ la **longueur** répétée, comme dans le facteur de cette question. Le troisième paramètre de la partie 1 vaut alors $t-1$. Posons

$$u=T[i_1..i_1+t-1]$$

Les occurrences en $i_1$ et $i_2$ sont suivies de deux lettres distinctes, en comptant $\#$ lorsqu’une occurrence finit en fin de texte. Sinon, on pourrait prolonger à droite. Le mot $u$ mène donc à un sommet ayant deux fils distincts. **Ces deux fils ont $u$ pour étiquette depuis la racine** au sens de la page 4.

Deux mots différents conduisent à deux sommets différents. Or, avec $n+1$ feuilles, il y a au plus $n$ branchements, car chaque branchement a au moins deux fils. Il existe ainsi **$O(n)$ répétitions maximales distinctes**. Cette borne concerne les mots, les couples d’occurrences pouvant être plus nombreux.

### Q4

#### Solution

À une feuille d’origine $i$, associer le caractère précédent $T[i-1]$ si $i>1$, un symbole de début sinon. En parcours postfixe, chaque sommet reçoit l’union des ensembles de caractères précédents de ses fils. **Émettre le mot de chaque branchement non racine réunissant au moins deux caractères précédents distincts.**

La nécessité vient de Q3 et de l’impossibilité de prolonger à gauche. Réciproquement, prenons deux feuilles de précédents différents. Si elles appartiennent à des fils différents, leurs suites à droite diffèrent aussi. Si elles sont sous le même fils, prenons une troisième feuille sous un autre fils. Son précédent diffère de celui d’au moins une des deux premières. On a donc dans tous les cas une même paire non prolongeable des deux côtés.

Les unions coûtent un temps constant sur alphabet fixe. En conservant une origine de feuille et la profondeur en lettres par sommet, on émet les bornes du facteur en temps constant et une seule fois. **Temps et espace sont en $O(n)$.**

### Q5

#### Solution

Si l’un des mots est vide, renvoyer $\varepsilon$. Sinon, construire l’arbre des suffixes de $s\#_1t\#_2$, où les deux marqueurs sont nouveaux et distincts, le second jouant le rôle de terminaison. Colorer les feuilles selon le mot où commence leur suffixe et laisser sans couleur les départs aux marqueurs. Propager les ensembles de couleurs des fils vers le père.

Le mot d’un point de l’arbre est commun aux deux textes si et seulement si ce point a des feuilles des deux couleurs sous lui. En effet, un préfixe commun à deux suffixes de couleurs différentes ne peut contenir un marqueur unique. Si un point bicolore est intérieur à une arête, l’extrémité de cette arête a les mêmes feuilles et donne un mot plus long.

On retient donc **un sommet bicolore de profondeur maximale en lettres**. On renvoie le facteur défini par une feuille témoin de la première couleur et cette longueur, ou $\varepsilon$ si aucun facteur commun non vide n’existe. Construction et parcours prennent **$O(|s|+|t|+1)$** opérations.

## Bilan

Le calcul des préfixes réduit la recherche d’un motif à un balayage linéaire. Les liens suffixes permettent d’indexer un texte en temps linéaire. Les feuilles de cet index donnent les occurrences, ses branchements distinguent les prolongements à droite et des informations remontées des feuilles suffisent pour tester la maximalité à gauche ou l’appartenance à deux textes.

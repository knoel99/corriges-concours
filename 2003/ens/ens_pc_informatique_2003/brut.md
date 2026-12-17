# ENS PC — Informatique 2003 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

L’épreuve de quatre heures des ENS de Paris et Lyon (PC, groupe I) porte sur l’algorithmique des mots. Les quatre parties traitent successivement des algorithmes naïfs, de la recherche linéaire d’un motif, de la construction d’un arbre des suffixes et de ses applications. La numérotation reprend à 1 dans chaque partie.

Les indices commencent à 1 et les deux bornes d’une tranche sont incluses. Un facteur de longueur $\ell$ débutant en $i$ s’écrit donc $s[i..i+\ell-1]$. On rectifie en ce sens les bornes des définitions d’occurrence et de sous-chaîne commune. En revanche, le paramètre $k$ de Q1 et le troisième terme $j$ d’un triplet de la partie 1 sont des **décalages**.

On utilise le pseudo-code du sujet, avec évaluation de gauche à droite et arrêt dès que la valeur d’un test est connue. L’alphabet est de taille fixe. Un facteur se représente en temps constant par ses bornes.

## Partie 1 — Quelques problèmes d’algorithmique des mots

### Q1

#### Solution

```text
COMPARE_SOUS_CHAÎNE(s, t, i, j, k)
    si i = 0 ou j = 0 ou i + k > |s| ou j + k > |t|
        renvoyer faux
    pour h de 0 à k
        si s[i + h] ≠ t[j + h]
            renvoyer faux
    renvoyer vrai
```

Les bornes sont testées avant tout accès. Les $k+1$ couples de lettres sont examinés si les facteurs sont égaux. Le coût est **$\Theta(k+1)$ au pire**, avec un espace auxiliaire constant.

### Q2

#### Solution

Pour le motif fixé $c$, la présence d’une occurrence équivaut à une décomposition du texte en un mot quelconque, puis $c$, puis un mot quelconque. Le langage cherché est donc

$$\boxed{\mathcal L=\mathcal A^*\{c\}\mathcal A^*}$$

Il est rationnel par concaténation. **Le langage des textes sans occurrence est aussi rationnel**. On l’obtient en échangeant états finals et non finals dans un automate déterministe complet reconnaissant $\mathcal L$. Pour le motif vide, les deux langages sont respectivement $\mathcal A^*$ et $\varnothing$.

### Q3

#### Solution

```text
RECHERCHE(c, t)
    m ← |c|
    n ← |t|
    si m = 0
        renvoyer la liste des entiers de 1 à n + 1
    R ← []
    pour i de n − m + 1 à 1 par pas de −1
        si COMPARE_SOUS_CHAÎNE(t, c, i, 1, m − 1)
            R ← i :: R
    renvoyer R
```

Chaque départ admissible est testé exactement une fois, même en cas de chevauchement. La boucle est vide si $m>n$. Pour $1\le m\le n$, le coût au pire est **$O((n-m+1)m)$**, donc $O(nm)$. Le motif vide donne les $n+1$ coupures du texte en temps $O(n+1)$.

### Q4

#### Solution

Avec $n=|s|$ et $m=|t|$, on énumère les facteurs de $t$ par longueur décroissante.

```text
pour ℓ de min(n, m) à 1 par pas de −1
    pour j de 1 à m − ℓ + 1
        u ← t[j..j + ℓ − 1]
        si RECHERCHE(u, s) ≠ []
            renvoyer u
renvoyer ε
```

Le premier succès donne **une plus longue sous-chaîne commune** puisque toutes les longueurs supérieures possibles ont été éliminées. On teste au plus $m(m+1)/2$ facteurs, chacun en $O(nm)$, soit **$O(nm^3)$** pour des mots non vides. Si l’un est vide, la réponse est immédiate.

### Q5

#### Solution

Posons $n=|s|$. Pour un écart $d>0$ fixé, les triplets maximaux correspondent aux plages maximales consécutives de positions $p$ vérifiant $s[p]=s[p+d]$.

```text
R ← []
pour d de 1 à n − 1
    p ← 1
    tant que p ≤ n − d
        si s[p] ≠ s[p + d]
            p ← p + 1
        sinon
            a ← p
            tant que p ≤ n − d et s[p] = s[p + d]
                p ← p + 1
            R ← (a, a + d, p − a − 1) :: R
renvoyer R
```

Le triplet émis désigne le mot $s[a..p-1]$. Une borne ou une différence interdit toute extension de chaque côté. Réciproquement, tout triplet maximal correspond à une plage entière pour son écart. Les chevauchements sont admis. Le coût est **$\Theta(n^2)$** puisque, pour chaque écart, le parcours des $n-d$ positions est linéaire.

Pour détecter les mots produits plusieurs fois, on insère tous les suffixes de $s$ dans un arbre de préfixes à une lettre par arête. On mémorise dans $V[a,\ell]$ le sommet atteint après $\ell$ lettres du suffixe de départ $a$. Pour chaque triplet $(a,b,j)$ on incrémente le compteur de $V[a,j+1]$. Deux mots coïncident exactement quand ils atteignent le même sommet. **Un compteur supérieur à 1 signale un doublon.** Construction et comptage coûtent $O(n^2)$ en temps et en espace.

## Partie 2 — Algorithme avancé pour la recherche de motifs

### Q1

#### Solution

Pour `aabcaabdaaabc`, les préfixes non vides retrouvés aux départs 2, 5, 6, 9, 10 et 11 sont respectivement `a`, `aab`, `a`, `aa`, `aabc` et `a`. On conserve le plus ancien départ en cas d’égalité des extrémités droites.

```text
i     |  2  3  4  5  6  7  8  9 10 11 12 13
s[i]  |  a  b  c  a  a  b  d  a  a  a  b  c
L(i)  |  1  0  0  3  1  0  0  2  4  1  0  0
g_i   |  2  2  2  5  5  5  5  9 10 10 10 10
d_i   |  2  2  2  7  7  7  7 10 13 13 13 13
```

### Q2

#### Solution

Notons $g=g_{k-1}$ et $d=d_{k-1}$, initialement nuls. Pour $k>d$, on compare le suffixe au préfixe à partir de leur première lettre. Si le suffixe entier coïncide avec un préfixe, on prend $i=n-k+2$ sans lire de lettre hors du mot. Il y a dans tous les cas $i-1$ succès.

$$\boxed{L(k)=i-1}$$

Si $i=1$, aucune nouvelle occurrence non vide ne compte et **$(g_k,d_k)=(g,d)$**. Si $i>1$, la nouvelle occurrence commence au-delà de $d$ et finit en $k+i-2$. Ainsi **$(g_k,d_k)=(k,k+i-2)$**.

### Q3

#### Solution

**a.** On suppose ici $k\le d$. Posons $r=k-g+1$ et $b=d-k+1$. Comme $s[g..d]$ est le préfixe de longueur $L(g)$, la suppression de ses $k-g$ premières lettres donne

$$\boxed{s[k..d]=s[r..L(g)]}$$

**b.** Si $L(r)<b$, les $L(r)$ égalités et la première différence se situent toutes dans la zone de coïncidence établie en a. On obtient donc

$$\boxed{L(k)=L(r)}$$

Le nouveau facteur finit avant $d$ s’il est non vide. **$(g_k,d_k)=(g,d)$**.

**c.** Sinon, les $b$ premières lettres sont acquises. Dans le minimum imprimé, l’indice de comparaison avec le préfixe doit se compter depuis $k$. On définit $j$ comme la première position $\ell$ de $d+1$ à $n$ telle que $s[\ell]\ne s[\ell-k+1]$, avec $j=n+1$ à défaut.

$$\boxed{L(k)=j-k}$$

$$\boxed{d_k=j-1}$$

Si $j>d+1$, **$g_k=k$**. Si $j=d+1$, **$g_k=g$** car le premier départ réalisant le maximum reste prioritaire. Dans ce dernier cas $j$ et $k$ seuls ne suffisent pas à retrouver $g_k$.

### Q4

#### Solution

```text
PRÉFIXES(s)
    n ← |s|
    g ← 0
    d ← 0
    pour k de 2 à n
        h ← 0
        si k ≤ d
            h ← min(L[k − g + 1], d − k + 1)
        si k + h > d
            tant que k + h ≤ n et s[k + h] = s[h + 1]
                h ← h + 1
        L[k] ← h
        si h > 0 et k + h − 1 > d
            g ← k
            d ← k + h − 1
        G[k] ← g
        D[k] ← d
    renvoyer L, G, D sur les indices de 2 à n
```

Dans la fenêtre, l’indice $k-g+1$ est compris entre 2 et $k-1$. Si $k+h\le d$, la première différence est connue par Q3b. Sinon, seules des positions strictement au-delà de $d$ sont examinées. Chaque succès fait gagner une nouvelle position à la borne droite et chaque départ occasionne au plus un échec. Il y a **$O(n)$ comparaisons et opérations**, pour $O(n)$ cases.

### Q5

#### Solution

On calcule la table de $S=P\#T$, avec $m=|P|$ et $n=|T|$. Pour tout départ admissible $i$ du texte, la première lettre testée a pour indice $m+1+i$ dans $S$. Le séparateur est absent de $T$, donc la coïncidence ne peut dépasser $m$ lettres. Pour $P$ non vide, on renvoie exactement les indices satisfaisant

$$\boxed{L(m+1+i)=m}$$

Le motif vide donne toutes les coupures. Le calcul et le parcours de la table prennent **$O(m+n)$** en temps et en espace.

## Partie 3 — Arbre des suffixes

On note $N=|s|$. Pour le mot vide, on renvoie la racine seule. La construction du sujet s’applique pour $N\ge1$. On lit l’intervalle d’un nœud sur son arête entrante. On distingue $E(v)$, l’étiquette depuis la racine **avant** de lire le nœud $v$ au sens de la page 4, et $W(v)$, le mot lu **jusqu’au bout** de son étiquette. Pour tout fils $w$ de $v$, on a $E(w)=W(v)$. Un branchement et les liens suffixes se repèrent par le mot $W$.

### Q1

#### Solution

Pour `mississipi`, de longueur 10, on obtient l’arbre suivant. Les numéros après les feuilles sont les départs des suffixes. L’ordre des fils est celui que produit la fonction `ajoute`.

```text
[1,0] ε
├── [9,10] pi                   (9)
├── [3,3] s
│   ├── [4,5] si
│   │   ├── [6,10] ssipi        (3)
│   │   └── [9,10] pi           (6)
│   └── [5,5] i
│       ├── [6,10] ssipi        (4)
│       └── [9,10] pi           (7)
├── [2,2] i
│   ├── [3,5] ssi
│   │   ├── [6,10] ssipi        (2)
│   │   └── [9,10] pi           (5)
│   └── [9,10] pi               (8)
└── [1,10] mississipi           (1)
```

Après l’initialisation, les appels qui modifient l’arbre sont $(2,2)$, $(3,3)$ et $(5,4)$, puis ceux de l’étape 9 aux stades 5 à 9. **Le suffixe `i` de départ 10 s’arrête à un sommet interne.**

### Q2

#### Solution

Une adjonction de feuille conserve les anciens chemins. Une scission les conserve aussi puisqu’elle découpe une étiquette en deux morceaux consécutifs et reporte les anciens fils sous le second. Après l’appel $(i,j)$, le chemin $s[j..i]$ existe, soit auparavant, soit grâce à l’ajout de l’arête $[i,N]$.

À l’étape 2, le chemin de la première lettre existe par initialisation. Pour $j<i$, le chemin requis a été assuré à l’étape précédente et conservé. Pour $j=i$, c’est le chemin vide à la racine. **L’invariant est donc établi avant chaque appel.** En particulier, en fin d’étape $i$, tous les facteurs de $s[1..i]$ se lisent, comme préfixes de ses suffixes.

### Q3

#### Solution

Initialement la racine a un seul fils. Si une arête est ajoutée à un sommet, sa première lettre $s[i]$ y manquait. Si une arête est scindée en $z$, les deux nouveaux fils commencent par $s[z+1]$ et $s[i]$, distinctes par échec du prolongement. L’initiale vue du père est conservée. **Les initiales des fils sont donc deux à deux distinctes.**

Chaque lettre à une bifurcation impose au plus un fils. On localise un mot non vide dans le nœud qui porte sa dernière lettre, éventuellement une feuille. Le mot vide finit à la racine. **Avec cette convention, la position est unique si elle existe.** Il faut exiger que $E(v)$ soit préfixe strict du mot non vide dans le critère imprimé. Sinon `i` en Q1 conviendrait à la fois au nœud `i` et à son fils interne `ssi`.

### Q4

#### Solution

L’étape $i$ comporte $i$ appels, donc le nombre total d’appels est $N(N+1)/2-1$ pour $N\ge1$. Chaque arête hors racine consomme au moins une lettre. Ainsi `trouve` visite au plus $N+1$ nœuds, et la modification locale est de coût constant. **Le coût total est $O(N^3)$.**

### Q5

#### Solution

Une feuille d’origine $p$ représente le suffixe $s[p..N]$ tout entier. Sur son arête terminale $[b,N]$, la position $z$ est l’indice absolu dans ce suffixe, car l’arête et le suffixe finissent tous deux en $N$.

Montrons, avec Q6, l’invariant suivant. Au début de l’étape $m$, les origines des feuilles sont exactement $1,\ldots,h$, et leurs arêtes terminales commencent au plus en $m-1$. C’est vrai pour $m=2$ avec $h=1$.

Aux stades $\ell\le h$, le chemin $s[\ell..m]$ finit donc dans sa propre feuille en $z=m$. C’est le cas 1, sans modification. Ensuite, chaque échec (cas 2) ajoute une feuille d’origine $\ell$ et d’intervalle $[m,N]$, ce qui ajoute la prochaine origine à la liste. Si l’arête d’une ancienne feuille d’origine $p<\ell$ est coupée après $m-\ell$ lettres comptées depuis la racine, son reste commence en $p+m-\ell<m$. Une scission plus haut ne modifie pas les arêtes terminales.

D’après Q6, après le premier succès sans feuille propre, il n’y a plus de modification à cette étape. L’invariant est rétabli pour $m+1$ avec un $h$ qui ne décroît jamais. **Tout stade en cas 1 le reste aux étapes ultérieures.**

### Q6

#### Solution

Considérons le premier succès après les feuilles déjà traitées et les éventuels cas 2. Au stade $\ell$, les origines présentes sont $1,\ldots,\ell-1$. Une feuille témoin d’origine $p<\ell$ fournit une occurrence de $s[\ell..m]$ finissant en $p+m-\ell\le m-1$. Si le chemin finit sur une arête terminale, sa position est donc strictement inférieure à $m$. C’est le cas 3.

Pour chaque stade suivant, le mot demandé est un suffixe de cette occurrence, donc un facteur du préfixe traité à l’étape $m-1$. Il existe déjà par Q2. Comme aucune feuille de cette nouvelle origine n’est présente, le même raisonnement exclut le cas 1. **Tous les stades restants sont en cas 3**, ce qui achève aussi la récurrence de Q5.

### Q7

#### Solution

On saute les cas 1 et on interrompt l’étape au premier cas 3. Pour $N\ge1$, on initialise $A$ comme dans le sujet et on fait renvoyer par `ajoute` la valeur de `flag`.

```text
h ← 1
pour m de 2 à N
    tant que h < m
        si ajoute(A, s, m, h + 1) = faux
            sortir de la boucle tant que
        h ← h + 1
renvoyer A
```

Chaque cas 2 augmente $h$ et chaque étape rencontre au plus un cas 3 explicite. On passe donc à **$O(N)$ appels**, chacun de coût $O(N)$ en repartant de la racine, soit **$O(N^2)$ opérations**. La double boucle initiale comptait déjà $O(N^2)$ appels.

### Q8

#### Solution

À l’étape $i+1$, la scission crée un branchement de mot $X=s[j..i]$. Écrivons $X=aY$, où $Y=s[j+1..i]$. L’ancienne continuation $c$ diffère de $s[i+1]$. Sur une feuille ancienne d’origine $p<j$, le facteur $Xc$ finit en $p+i+1-j$, au plus en $i$. Par Q2, $Yc$ est déjà lisible. Au plus tard après le stade $j+1$, le chemin $Y\,s[i+1]$ existe aussi.

**Les deux continuations distinctes imposent un sommet explicite de mot $Y$**, la racine si $Y$ est vide. C’est le sommet visé par le lien suffixe. Ses fils ont pour étiquette $E$ le mot $Y$. La scission ne garantit pas que les fils soient internes. Par exemple, pour `aab`, le branchement `a` a deux feuilles pour fils.

Si l’hypothèse porte littéralement sur un nouveau fils interne d’étiquette $E$ égale à $X$, ce fils reprend un ancien branchement de mot $XZ$ avec $Z$ non vide. Le résultat précédent appliqué à la création de ce branchement assure qu’au stade $j$ au plus tard, $YZ$ est déjà un branchement. Après le stade suivant, le premier fils sur le chemin de $Y$ à $YZ$ est donc interne et son étiquette $E$ vaut $Y$.

### Q9

#### Solution

Soit un lien de $v_1$ vers $v_2$ qui efface la première lettre de $W(v_1)$. En fin d’étape, par Q8, tout sommet interne non racine a sa cible. Les sommets du chemin de la racine à $v_1$, racine exclue et $v_1$ compris, fournissent après suppression de la première lettre des préfixes de $W(v_2)$ de longueurs strictement croissantes. Leurs cibles sont donc des sommets distincts du chemin vers $v_2$, racine éventuellement comprise. Ainsi

$$\boxed{\operatorname{Prof}(v_1)-\operatorname{Prof}(v_2)\le 1}$$

Pour exprimer le lien avec les étiquettes $E$ de deux fils, on applique la borne à leurs pères. Les deux profondeurs augmentent alors de un et l’écart est inchangé. Le même argument vaut en cours d’étape dès que tous les liens du chemin source sont disponibles, ce qui suffit pour Q10.

### Q10

#### Solution

On conserve la boucle de Q7 et le **point actif** du mot $X=s[j..m-1]$ avant le test du stade $j=h+1$. On écrit $X=W(v)u$, où $v$ est le dernier sommet entièrement atteint et $u$ un préfixe strict, éventuellement vide, de l’arête suivante. On stocke $u$ par ses bornes dans $s$. Le point initial est la racine. Le sommet $v$ est interne, car toute feuille témoin a une origine $p<j$ et son suffixe est donc strictement plus long que $X$.

- **Test.** Si $u$ est vide, chercher un fils d’initiale $s[m]$. Sinon comparer cette lettre à la suivante sur l’arête. Le degré est borné et le test coûte un temps constant.
- **Succès.** Avancer d’une lettre, en passant au fils si son arête est épuisée. Le point obtenu représente $s[j..m]$. On le garde pour l’étape suivante au même stade et on termine l’étape courante.
- **Échec.** Rendre $X$ explicite par scission si nécessaire et ajouter la feuille $[m,N]$. Si $X$ est vide, l’étape est finie et on reprend à la racine. Sinon il faut atteindre $s[j+1..m-1]$. Depuis le sommet $v$ d’avant la scission, suivre son lien suffixe puis descendre en lisant $u$. Si $v$ est la racine, y rester et descendre en lisant $u$ privé de sa première lettre. Le chemin existe par Q2. On saute chaque arête entière à l’aide de son initiale et de sa longueur, puis on conserve le reste éventuel.

Une scission portant sur un mot non vide, il reste toujours au moins un stade dans l’étape. Chaque scission laisse un lien à compléter au stade suivant. Sa cible est le point $X$ de ce nouveau stade, rendu explicite au plus tard lors du test et de l’éventuelle scission (Q8). On raccorde le lien en attente au sommet de mot $X$ avant d’avancer en cas de succès ou de mémoriser un nouveau lien en cas de scission. Son origine avait une lettre de plus que le mot courant. Elle ne peut donc être $v$ ni l’un de ses ancêtres. Les anciens sommets gardent leur identité lors d’une scission.

Comptons les arêtes entières sautées. La profondeur en arêtes de $v$, initialement nulle et au plus $N$, augmente d’une unité par saut. Une scission sous $v$ ne la diminue pas. Un lien la diminue d’au plus un d’après Q9, et un changement d’étape ne la diminue pas. Il y a $O(N)$ liens suivis, donc $O(N)$ sauts au total. Les autres opérations prennent un temps constant par appel. **La construction prend $O(N)$ en temps et en espace**, avec un coût constant amorti par appel conservé.

### Q11

#### Solution

Posons $n=|s|$. Tout suffixe non vide de $s\#$ est lisible à la dernière étape. Comme $\#$ apparaît une seule fois, aucun suffixe non vide ne peut être préfixe strict d’un autre. Chacun aboutit donc à une feuille distincte, et toute feuille représente un suffixe par construction. **Il y a exactement $n+1$ feuilles**, celles des $n$ suffixes non vides de $s$ prolongés par $\#$ et celle de $\#$ seul.

## Partie 4 — Applications de l’arbre des suffixes

### Q1

#### Solution

On choisit $\#$ inférieur à toute lettre et on parcourt en profondeur l’arbre de $s\#$ en visitant les fils par initiales croissantes. À la première divergence de deux chemins, l’ordre des fils est l’ordre lexicographique. Le choix de $\#$ range un préfixe strict avant ses prolongements.

Pour une feuille à profondeur **en lettres** $D$ (somme des longueurs des arêtes), le départ du suffixe est

$$\boxed{p=n+2-D}$$

On émet $s[p..n]$ par ses bornes, en omettant la feuille de $\#$ seul. Chaque sommet interne a au moins deux fils pour $n\ge1$, et le degré est borné. **Le temps est $O(n)$**, sans recopier les lettres des suffixes.

### Q2

#### Solution

Soit $m=|P|$. Si $m>n$, la liste est vide. Sinon on suit $P$ depuis la racine de l’arbre de $T\#$ en vérifiant les lettres des arêtes. Une différence ou l’absence d’un fils donne la liste vide. Si le motif est épuisé au milieu d’une arête, on retient le sous-arbre du fils au bout de celle-ci. S’il l’est à un sommet, on retient ce sommet et ses descendants.

Les feuilles retenues sont exactement les suffixes ayant $P$ pour préfixe. On émet leurs départs. Pour $P$ vide, on part de la racine et on obtient les $n+1$ coupures. Le sous-arbre à $k$ feuilles a $O(k)$ sommets. **La requête coûte $O(m+k)$** pour $m\le n$, donc $O(n+k)$ comme demandé. Le rejet par la longueur prend un temps constant.

L’index coûte $O(n)$ une fois pour toutes. La partie 2 demande $O(m+n)$ pour chaque motif et parcourt de nouveau le texte.

### Q3

#### Solution

Ici $t$ est la longueur du facteur, donc le triplet de la partie 1 s’écrit $(i_1,i_2,t-1)$. Soit $U=T[i_1..i_1+t-1]$. Les caractères qui suivent les deux occurrences dans $T\#$ sont distincts, sinon on pourrait prolonger à droite. Il existe donc un sommet $v$ tel que $W(v)=U$ et deux fils distincts de $v$ dont **l’étiquette depuis la racine est $U$** au sens de $E$.

À chaque mot maximal distinct correspond ainsi un branchement distinct. Avec $n+1$ feuilles et au moins deux fils par sommet interne pour $n\ge1$, il y a au plus $n$ sommets internes. **Le nombre de mots répétés maximaux est $O(n)$**. Cette borne ne porte pas sur les triplets témoins.

### Q4

#### Solution

À la feuille de départ $p$, on associe $T[p-1]$ si $p>1$, et un symbole de début distinct des lettres sinon. En parcours postfixe, chaque sommet interne reçoit l’union des ensembles de symboles de ses fils et le départ d’une feuille témoin.

On émet **chaque branchement hors racine dont l’ensemble contient au moins deux symboles**. La condition est nécessaire par maximalité à gauche et par Q3. Pour la suffisance, prenons deux feuilles dans des fils distincts. Si leurs symboles gauches coïncident, choisissons une troisième feuille de symbole différent. Elle se trouve dans un fils différent de celui d’au moins l’une des deux premières. La paire ainsi formée diffère des deux côtés.

Pour un sommet retenu, de profondeur en lettres $D$ et de témoin $p$, on renvoie le facteur $T[p..p+D-1]$ par ses bornes. Les ensembles et le degré sont de taille bornée. **Temps et espace sont $O(n)$**, sans doublon.

### Q5

#### Solution

Posons $n=|s|$ et $m=|t|$. On construit l’arbre de $s\#t\diamond$, avec deux séparateurs distincts étrangers à l’alphabet. On colore les feuilles selon que leur suffixe commence dans $s$ ou dans $t$, et on ignore les deux départs sur séparateur. En remontant, on réunit les couleurs des fils et on mémorise un départ témoin dans $s$ quand il en existe un.

Un sommet bicolore désigne un facteur des deux mots, puisqu’aucun séparateur unique ne peut appartenir à deux occurrences. Réciproquement, un facteur commun se lit sur deux chemins de couleurs différentes. S’il se termine dans une arête, il se prolonge jusqu’au bout de celle-ci sur les deux chemins. **Une plus longue sous-chaîne commune est donc donnée par un sommet bicolore de profondeur maximale en lettres.** On renvoie le facteur correspondant à partir du témoin, ou $\varepsilon$ si aucun facteur commun non vide n’existe. La construction et les parcours coûtent **$O(n+m)$**.

## Bilan

La table des préfixes ramène une recherche de motif à $O(m+n)$ opérations. Les liens suffixes permettent de construire l’arbre en temps linéaire. Sur cet index, une requête ne visite que le chemin du motif et le sous-arbre des occurrences. Le tri des suffixes, l’énumération des mots répétés maximaux et la recherche d’un plus long facteur commun s’obtiennent par des parcours linéaires, avec des sorties représentées par indices.

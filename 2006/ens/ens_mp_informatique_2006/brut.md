# ENS MP — Informatique 2006 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

L’épreuve « Ordre topologique et circuits booléens » dure quatre heures, sans calculatrice. Les quatorze questions se répartissent en trois parties. On construit deux algorithmes de fermeture réflexive transitive, puis on caractérise les familles complètes de portes booléennes. Enfin, on majore le coût de l’accessibilité et on minore la taille de circuits par élimination, par étude des chemins et par dénombrement.

## 1 — Ordre topologique et applications

On note $n=|S|$, $m=|A|$ et $d=|A^-|$ lorsque cet ensemble est défini. Les tableaux commencent à l’indice 1. L’opération `concat(a, L)` ajoute `a` en tête de `L`.

### Q1.1

#### Solution

**1.** À gauche, le chemin $3\to 2\to 4\to 1$ impose tous les rangs. Les deux autres arcs, de 3 à 4 et de 2 à 1, les respectent. Le tableau des rangs, lu par numéro de sommet, est

$$\boxed{o_{\mathrm{gauche}}=[4,2,1,3]}$$

À droite, 1 et 2 envoient leurs arcs vers 6, 3 et 4 vers 5, puis 5 et 6 vers 7. La numérotation convient déjà.

$$\boxed{o_{\mathrm{droite}}=[1,2,3,4,5,6,7]}$$

**2.** Le long d’un chemin, les rangs d’un ordre topologique croissent strictement. Un cycle donnerait un rang strictement inférieur à lui-même.

Inversement, tout graphe fini non vide sans cycle a une entrée. Sinon, en choisissant successivement un parent de chaque sommet rencontré, on finirait par répéter un sommet, donnant un cycle. On place une entrée au rang 1 et on la retire avec ses arcs. Le graphe restant est sans cycle. Par récurrence à partir du graphe vide, il admet un ordre topologique dont on augmente tous les rangs d’une unité. Tous les arcs retirés partent du sommet de rang 1, donc l’ordre obtenu convient. **L’existence d’un ordre topologique équivaut à l’absence de cycle.**

**3.** La case de rang $o[i]$ du tableau inverse doit contenir $i$.

```text
Fonction Inverse(o)
    n ← taille(o)
    v ← CréerTableau(0, n)
    Pour i de 1 à n Faire
        v[o[i]] ← i
    Fin Pour
    Renvoyer v
Fin Fonction
```

La bijectivité garantit une écriture dans chaque case. Création comprise, le coût est **$O(n)$**.

### Q1.2

#### Solution

**1.** On range chaque origine dans la liste de parents de la destination.

```text
Fonction Parents(t)
    n ← taille(t)
    u ← CréerTableau(nil, n)
    Pour i de 1 à n Faire
        Pour chaque j de t[i] Faire
            u[j] ← concat(i, u[j])
        Fin Pour
    Fin Pour
    Renvoyer u
Fin Fonction
```

Chaque arc est lu une fois et provoque un unique ajout. Comme `t[i]` contient au plus une fois `j`, la liste `u[j]` contient au plus une fois `i`. Le temps est **$O(n+m)$**.

**2.** Les longueurs des listes de `Parents(t)` donnent les degrés entrants. On peut aussi partir de compteurs nuls et incrémenter celui de la destination à chaque arc lu. Le coût est $O(n+m)$. Il suffit ensuite de réunir dans une liste les indices des compteurs nuls, en $O(n)$ supplémentaire. **Chaque résultat se calcule en $O(n+m)$ à partir de $t$.**

**3.** On empile les entrées et on conserve le tableau des degrés entrants. Tant que la pile est non vide, on dépile un sommet, on lui attribue le prochain rang et on décrémente le compteur de chacun de ses fils. On empile chaque fils dont le compteur vient de s’annuler.

Les compteurs mesurent les degrés entrants dans le graphe restant. Ainsi tous les parents d’un sommet ont déjà reçu leur rang au moment où on le numérote. Si la pile s’épuise avant l’attribution des $n$ rangs, le graphe restant est non vide et sans entrée, donc contient un cycle par Q1.1. Chaque sommet est empilé au plus une fois et chaque liste est parcourue au plus une fois après l’initialisation. **Le tri ou la détection d’un cycle prend $O(n+m)$.**

### Q1.3

#### Solution

On mémorise les parents avant de vider les listes de successeurs. On visite ensuite les destinations par rang décroissant.

```text
Fonction TriSuccesseurs(o, t)
    p ← Parents(t)
    v ← Inverse(o)
    n ← taille(t)
    Pour i de 1 à n Faire
        t[i] ← nil
    Fin Pour
    Pour r de n à 1 par pas de −1 Faire
        j ← v[r]
        Pour chaque i de p[j] Faire
            t[i] ← concat(j, t[i])
        Fin Pour
    Fin Pour
    Renvoyer t
Fin Fonction
```

Chaque arc est rétabli exactement une fois. À l’insertion de $j$, tous les éléments déjà placés dans la même liste ont un rang plus grand. **Les listes finales sont triées en temps $O(n+m)$**, calcul des deux tableaux auxiliaires compris.

### Q1.4

#### Solution

**1.** On suppose désormais les indices topologiques et les listes triées. Sur le dessin de la page 3, les cinq listes sont, dans l’ordre, `[2,3,4]`, `[3,4]`, `[4,5]`, `[5]` et `[]`. À la ligne 25 de la figure 1, on lit `Q[k] ← faux`. Le code `F` désigne le vecteur de cinq valeurs fausses. Les lignes numérotées donnent les états à l’entrée de la boucle externe.

```text
 i    R[1]          R[2]        R[3]      R[4]    R[5]   Q
 5    []            []          []        []      []     F
 4    []            []          []        []      [5]    F
 3    []            []          []        [5,4]   [5]    F
 2    []            []          [4,5,3]   [5,4]   [5]    F
 1    []            [3,5,4,2]   [4,5,3]   [5,4]   [5]    F
Fin   [2,4,5,3,1]   [3,5,4,2]   [4,5,3]   [5,4]   [5]    F
```

**2.** Raisonnons par récurrence descendante sur $i$. Tous les fils $j$ vérifient $j>i$. Leurs listes `R[j]` contiennent donc déjà exactement les sommets accessibles depuis $j$, y compris $j$. Au départ du traitement de $i$, toutes les marques sont fausses.

Après les lignes 3–4, puis après chaque fils, `R[i]` représente sans doublon la réunion de $\{i\}$ et des ensembles accessibles depuis les fils déjà lus. Les indices des cases vraies de `Q` sont exactement les éléments de cette réunion. En effet, l’initialisation convient et deux cas préservent cette propriété.

- Si $j$ est déjà marqué, un fils précédent atteint $j$, donc atteint aussi tout sommet de `R[j]`.
- Sinon, les lignes 10–18 ajoutent et marquent précisément les éléments encore absents de `R[j]`.

Tout chemin non vide issu de $i$ commence par un fils. La liste est donc complète à la fin du balayage, y compris lorsque $i$ est sans fils, cas qui amorce la récurrence. Les lignes 21–26 effacent toutes les marques posées. **Le tableau $R$ décrit bien $G^*$ par listes d’adjacence.**

**3.** Un arc est dit irréductible s’il n’existe aucun autre chemin de longueur au moins deux entre ses extrémités. Ces arcs forment $A^-$. Notons $I$ l’ensemble des sommets internes. Pour chaque $v\in I$, choisissons son parent $u$ de plus grand indice. Un chemin de longueur au moins deux de $u$ à $v$ se terminerait par un arc issu d’un parent strictement plus grand que $u$. Ainsi $(u,v)\in A^-$. Les extrémités choisies sont distinctes, d’où

$$\boxed{|I|\le d}$$

Tout couple hors diagonale de $A^*$ aboutit à un sommet interne, avec au plus $n$ origines possibles. On ajoute les $n$ couples diagonaux.

$$\boxed{|A^*|\le nd+n}$$

Au test de la ligne 9, $j$ est déjà marqué exactement lorsqu’un fils précédent de $i$ atteint $j$. Un tel fils donne un détour, et tout détour commence par un fils d’indice strictement inférieur à $j$, déjà examiné grâce au tri. **Les lignes 10–18 sont exécutées exactement pour les arcs de $A^-$.**

Chaque balayage des lignes 10–18 coûte au plus $O(n)$. Le reste prend $O(n+m+|A^*|)$, remise à zéro comprise. Comme $A\subseteq A^*$, le temps total vérifie

$$\boxed{T=O\bigl(n(1+d)\bigr)}$$

**4.** Répartissons les sommets en deux niveaux de tailles aussi proches que possible. Plaçons tous les arcs du premier niveau vers le second et aucun autre. Il n’y a aucun chemin de longueur deux. Tous les arcs sont irréductibles et

$$\boxed{d=\lfloor n/2\rfloor\lceil n/2\rceil}$$

Ce nombre est d’ordre quadratique. **Aucun exposant strictement inférieur à 2 ne convient.**

### Q1.5

#### Solution

**1.** On part du plus petit sommet libre et on prolonge le chemin par le plus petit fils libre tant qu’il en existe. La fonction locale `Prolonger` partage le tableau `pris` avec `Chaines`.

```text
Fonction Chaines(t)
    n ← taille(t)
    pris ← CréerTableau(faux, n)
    débuts ← CréerTableau(nil, n)

    Fonction Prolonger(u)
        pris[u] ← vrai
        Pour chaque v de t[u] dans l'ordre de la liste Faire
            Si non pris[v] Alors
                Renvoyer concat(u, Prolonger(v))
            Fin Si
        Fin Pour
        Renvoyer concat(u, nil)
    Fin Fonction

    k ← 0
    Pour u de 1 à n Faire
        Si non pris[u] Alors
            k ← k + 1
            débuts[k] ← Prolonger(u)
        Fin Si
    Fin Pour
    chaînes ← CréerTableau(nil, k)
    Pour h de 1 à k Faire
        chaînes[h] ← débuts[h]
    Fin Pour
    Renvoyer chaînes
Fin Fonction
```

L’indice augmente à chaque appel récursif. Chaque sommet est pris une fois et figure dans une unique liste croissante formée en suivant des arcs. Chaque liste d’adjacence est examinée au plus une fois, d’où un **coût $O(n+m)$**.

Soient $P$ et $Q$ deux chaînes produites dans cet ordre. Un chemin de sommets $P\cup Q$ devrait les parcourir par indices croissants. Le chemin commencerait dans $P$ puisque $\min P<\min Q$. Le premier sommet $v$ de $Q$ y aurait donc un prédécesseur $u$ dans la première chaîne. Lors de la construction de $P$, le fils $v$ de $u$ était libre. L’algorithme aurait donc continué après $u$ et, puisqu’il n’a pas pris $v$, aurait choisi un fils libre strictement inférieur à $v$. Il y aurait un sommet de $P$ entre $u$ et $v$, contradiction. **Aucune paire de chaînes ne peut être réunie en une chaîne.**

**2(a).** Entre deux sommets distincts reliés par un chemin, choisissons un chemin de longueur maximale. Il existe car les indices augmentent strictement. Chacun de ses arcs appartient à $A^-$, sinon le remplacer par un détour allongerait le chemin.

Notons $C[j]$ l’indice de la chaîne contenant $j$. Le minimum $R(h,i)$ est le plus petit indice d’un sommet de $S_h$ accessible depuis $i$. Il vaut $n+1$ si aucun ne l’est. Sur la chaîne $S_h$, le premier sommet atteint donne accès à tous les suivants. Si $i\in S_h$, la réflexivité et l’ordre croissant donnent

$$\boxed{R(h,i)=i}$$

Sinon, chaque sommet accessible de $S_h$ peut être atteint en commençant par un arc irréductible. Réciproquement, tout sommet accessible depuis un tel fils est accessible depuis $i$. Avec la convention $\min\varnothing=n+1$, il vient

$$\boxed{R(h,i)=\min_{(i,j)\in A^-} R(h,j)}$$

**2(b).** Considérons l’arc $(i,j)$. L’ensemble $B$ réunit les fils irréductibles de $i$ strictement inférieurs à $j$. On pose

$$r=\min_{\ell\in B}R(C[j],\ell)$$

S’il existe un détour de $i$ vers $j$, un plus long chemin commence par un fils $\ell\in B$. Ce fils atteint la destination de l’arc. On a donc $r\le j$. Inversement, si $r\le j$, un tel fils atteint le sommet $r$ de la chaîne de $j$. En suivant cette chaîne jusqu’à $j$, on obtient un détour puisque $\ell<j$. **L’arc $(i,j)$ est donc irréductible si et seulement si**

$$\boxed{j<r}$$

**2(c).** La case `R[i][h]` contient $R(h,i)$. On calcule les lignes par $i$ décroissant. Avant d’examiner $j$, `M[h]` est le minimum des valeurs $R(h,\ell)$ pour les fils irréductibles $\ell$ déjà examinés.

```text
Fonction Minima(t, chaînes)
    n ← taille(t)
    k ← taille(chaînes)
    C ← CréerTableau(0, n)
    Pour h de 1 à k Faire
        Pour chaque v de chaînes[h] Faire
            C[v] ← h
        Fin Pour
    Fin Pour
    R ← CréerTableau(nil, n)
    Pour i de n à 1 par pas de −1 Faire
        M ← CréerTableau(n + 1, k)
        Pour chaque j de t[i] dans l'ordre croissant Faire
            Si j < M[C[j]] Alors
                Pour h de 1 à k Faire
                    M[h] ← min(M[h], R[j][h])
                Fin Pour
            Fin Si
        Fin Pour
        M[C[i]] ← i
        R[i] ← M
    Fin Pour
    Renvoyer R
Fin Fonction
```

Initialement, aucun fils n’a été lu. Le tri des listes assure qu’au test sur $j$, les fils qui ont contribué sont exactement ceux de $B$. Le test de **2(b)** sélectionne donc les arcs irréductibles et la mise à jour maintient l’invariant. Les lignes utilisées sont disponibles puisque $j>i$. L’affectation finale sur la chaîne de $i$ complète la formule de **2(a)**.

Le calcul de $C$ coûte $O(n+k)$. Les initialisations prennent $O(nk)$ et les tests $O(m)$. Seuls les $d$ arcs irréductibles déclenchent une fusion, pour un coût cumulé de $O(kd)$. Pour un graphe non vide,

$$\boxed{T_{\mathrm{minima}}=O\bigl(m+k(n+d)\bigr)}$$

**3.** On calcule les chaînes puis les minima. En parcourant chaque chaîne une fois, on mémorise pour chaque sommet $v$ la référence à la sous-liste qui commence en $v$. Pour chaque origine $i$, on part d’une liste vide. Pour chaque chaîne dont le minimum $R(h,i)$ est au plus $n$, on lit la sous-liste qui commence à ce minimum et on préfixe ses éléments à la liste de $i$.

Les suffixes donnent tous les sommets accessibles et sont disjoints, donc il n’y a ni oubli ni répétition. On examine $nk$ minima et on effectue exactement $|A^*|$ ajouts. **Le temps total**, construction des chaînes comprise, est

$$\boxed{T_{\mathrm{fermeture}}=O\bigl(m+k(n+d)+|A^*|\bigr)}$$

## 2 — Fonctions booléennes et circuits booléens

### Q2.1

#### Solution

**1.** La conjonction $x_1^a\wedge x_2^b$ vaut 1 sur le seul couple $(a,b)$. Avec le signe de sortie $c$, la valeur en cette case est $c$ et les trois autres valeurs sont $\neg c$. Réciproquement, la case exceptionnelle et sa valeur déterminent les trois paramètres. **Les huit tables ayant un seul 1 ou un seul 0 sont exactement celles de type ET.**

Les fonctions de **type XOR** sont le OU exclusif $x_1\oplus x_2$ et son complément $\neg(x_1\oplus x_2)$. Chacune vaut 1 pour deux couples. **Aucune fonction n’est des deux types.**

**2.** Puisque $\neg u=1\oplus u$, ces deux dernières fonctions sont affines de support $\{1,2\}$. Le support vide et les deux singletons donnent les six autres fonctions affines, à savoir **les deux constantes, les deux projections et leurs deux négations**.

**3.** Lorsque $x_1=\neg a$, le premier littéral est faux, quel que soit $x_2$. On en déduit

$$\boxed{(x_1^a\wedge x_2^b)^c=\neg c}$$

Lorsque $x_1=x_2$, le XOR avant application du signe vaut 0. Par conséquent,

$$\boxed{(x_1\oplus x_2)^a=\neg a}$$

### Q2.2

#### Solution

**1.** À deux variables, les huit fonctions affines ont des tables distinctes à nombre pair de 1. Les huit autres sont de type ET par Q2.1. Cela initialise la récurrence.

Supposons $n>2$ et la propriété établie au rang précédent. Pour chacun des deux bits possibles, notons $f_b$ la restriction à $x_n=b$. On la voit comme une fonction des $n-1$ premières variables. Si l’une des deux restrictions est non affine, on lui applique l’hypothèse de récurrence et on conserve la valeur de $x_n$ utilisée.

Sinon, écrivons les deux restrictions sous la forme

$$f_b(y)=c_b\oplus\bigoplus_{i\in S_b}y_i$$

Si les supports coïncidaient, on aurait

$$f(y,x_n)=f_0(y)\oplus\bigl((c_0\oplus c_1)\wedge x_n\bigr)$$

Le dernier terme étant nul ou égal à $x_n$, la fonction serait affine. Il existe donc un indice $i$ dans un seul des deux supports. Fixons à zéro toutes les variables sauf $x_i$ et $x_n$. Pour l’une des valeurs de $x_n$, la restriction est constante en $x_i$. Pour l’autre, elle est un littéral de $x_i$. Sa table à quatre cases contient donc un ou trois 1. **La spécialisation est de la forme $(x_i^a\wedge x_n^b)^c$**, ce qui achève la récurrence.

**2.** La non-monotonie donne deux points $u\le v$ avec $f(u)=1$ et $f(v)=0$. Passons de $u$ à $v$ en changeant une à une les coordonnées qui diffèrent, toutes de 0 vers 1. Sur au moins un pas, la valeur de $f$ tombe de 1 à 0. Fixons toutes les coordonnées communes aux deux extrémités de ce pas. Si $i$ est la coordonnée modifiée, la spécialisation vérifie

$$\boxed{f'(x)=\neg x_i}$$

### Q2.3

#### Solution

**1.** Le ET de gauche reçoit les entrées 1 et 2. Le OU de droite reçoit les mêmes entrées et son résultat est combiné par un ET avec l’entrée 3. Le OU doublement entouré calcule

$$\boxed{h(x)=(x_1\wedge x_2)\vee\bigl(x_3\wedge(x_1\vee x_2)\bigr)}$$

C’est **la majorité de trois bits**. La sortie vaut 1 dès que deux au moins des trois bits valent 1, et seulement alors.

**2.** Pour le mot fixé $x$, chaque bit de $x'$ est testé par le littéral qui vaut 1 lorsqu’il coïncide avec le bit attendu. En prenant la conjonction sur les $n$ positions, on obtient

$$\boxed{f_x(x')=\bigwedge_i(x'_i)^{x_i}}$$

Un bloc de longueur 1 demande au plus une négation. Pour un bloc plus long, on coupe en deux blocs de tailles $\lfloor n/2\rfloor$ et $\lceil n/2\rceil$, on réalise leurs tests en parallèle et on les relie par un ET. L’égalité des mots équivaut à celle des deux paires de blocs. Un arbre binaire à $n$ feuilles ainsi construit comporte $n-1$ portes ET et sa hauteur est au plus $\lceil\log_2 n\rceil$. Avec au plus $n$ négations, **la taille est $O(n)$ et la profondeur $O(\log n)$**.

**3.** Soit $P$ l’ensemble des mots où $f$ vaut 1 et posons $p=|P|$. Si $p=0$, une porte constante $\mathbf 0$ appliquée à la première entrée suffit. Sinon, parmi tous les mots $x$, seul $x=x'$ donne un test positif. On obtient donc

$$\boxed{f(x')=\bigvee_{x\in P} f_x(x')}$$

On partage les négations des entrées et on réunit les tests par un arbre équilibré de OU. Il y a au plus $n$ négations, $p(n-1)$ portes ET et $p-1$ portes OU. En notant $T$ la taille et $H$ la profondeur de ce circuit pour $p>0$, on obtient

$$T\le np+n-1$$

$$H\le 1+\lceil\log_2 n\rceil+\lceil\log_2 p\rceil$$

Comme $p\le 2^n$, **toute fonction est calculable avec une taille $O(n2^n)$ et une profondeur $O(n)$**.

### Q2.4

#### Solution

**1.** La question précédente établit la complétude de $\{\mathbf 0,\mathbf 1,\vee,\wedge,\neg\}$. On peut réaliser $\mathbf 0$ par $x\wedge\neg x$, puis $\mathbf 1$ par négation. La loi de De Morgan donne

$$u\vee v=\neg(\neg u\wedge\neg v)$$

Deux négations successives fournissent au besoin une copie d’un signal sur un nouveau sommet. Ainsi **$\{\wedge,\neg\}$ est complet et minimal pour l’inclusion**. Sans la négation, tout circuit est monotone. Sans la conjonction, chaque sommet dépend d’au plus une entrée.

**2(a). Nécessité.** Les projections d’entrée préservent 0 et 1, sont monotones, auto-adjointes et affines. Chacune de ces cinq propriétés est stable par composition.

- La conservation de 0 ou de 1 se transmet en évaluant toutes les entrées au bit considéré.
- Pour la monotonie, des arguments ordonnés fournissent des résultats intermédiaires ordonnés, puis des sorties ordonnées.
- Pour l’auto-adjonction, complémenter toutes les entrées complémente chaque argument de la porte suivante, donc aussi son résultat.
- Pour l’affinité, substituer des sommes modulo 2 à des variables redonne une somme de ce type après annulation des paires.

Si (i), (ii), (iii), (iv) ou (v) échouait, tous les sommets vérifieraient par récurrence topologique la propriété correspondante. Or $\mathbf 1$ ne préserve pas 0, $\mathbf 0$ ne préserve pas 1, la négation n’est pas monotone, une constante n’est pas auto-adjointe et le ET n’est pas affine. **Les cinq conditions sont nécessaires.**

Pour (vi), la complétude donne un circuit à une entrée calculant la négation. Son résultat est interne. En faisant suivre ce circuit d’un second exemplaire alimenté par ce résultat, on obtient **l’identité sur un sommet interne**.

**2(b). Suffisance.** Grâce à (vi), on peut recopier une valeur déjà calculée en remplaçant l’unique entrée du circuit d’identité par le sommet qui porte cette valeur. Pour alimenter une porte d’arité $r$, on ajoute $r$ copies disjointes de la partie interne de ce circuit, dans l’ordre des arguments souhaité. Leurs résultats sont distincts et numérotés dans cet ordre, y compris lorsque plusieurs arguments doivent être égaux. On peut donc réaliser les compositions et les identifications de variables qui suivent.

**Négation.** Soient $p$ et $q$ des témoins de (i) et (ii). La diagonale d’une fonction $g$ est l’application $t\mapsto g(t,\ldots,t)$. Celle de $p$ vaut 1 en 0, donc c’est la négation ou la constante 1. Celle de $q$ vaut 0 en 1, donc c’est la négation ou la constante 0. Si aucune ne donne la négation, les deux constantes sont disponibles. On peut alors réaliser la spécialisation de Q2.2.2 sur un témoin de (iii). **Dans tous les cas, on sait calculer NON.**

**Constantes.** Pour un témoin $g$ de (iv), il existe un mot $a$ tel que $g(a)=g(\neg a)$, car les valeurs sont binaires. Pour le $j$-ième argument, envoyons $t$ si $a_j=0$. Dans le cas contraire, envoyons $\neg t$. La porte reçoit $a$ pour $t=0$, et son complément pour $t=1$. Sa sortie est donc constante. En la niant, on obtient l’autre constante. **Les deux constantes unaires sont réalisables.**

**Conjonction.** On applique Q2.2.1 au témoin non affine de (v), dont l’arité est au moins deux puisque toute fonction unaire est affine. Les constantes réalisent la spécialisation. Le circuit obtenu calcule $(u^a\wedge v^b)^c$. Chaque signe étant involutif, on applique les mêmes signes aux entrées et au résultat pour retrouver $u\wedge v$. D’après **1**, on dispose ainsi d’une famille complète. **Les conditions (i) à (vi) sont nécessaires et suffisantes.**

## 3 — Bornes supérieures et bornes inférieures

On travaille sur $\Omega=\Gamma_1\cup\Gamma_2$. Toute table unaire ou binaire est donc disponible. On note $L_\Omega(f)$ la taille minimale d’un circuit calculant $f$. La taille $T$ compte les sommets internes et la profondeur $H$ compte les arcs d’un plus long chemin.

### Q3.1

#### Solution

**1.** Posons $B=I_n+X$. **Le coefficient $(B^m)_{ij}$ vaut 1 exactement lorsque les deux indices sont égaux ou qu’un chemin de longueur au plus $m$ relie le premier sommet au second.**

Pour $m=0$, c’est la définition de l’identité. Au rang suivant, le produit fait intervenir les $n$ sommets intermédiaires possibles.

$$(B^{m+1})_{ij}=\bigvee_{\ell}\bigl(B_{i\ell}\wedge(B^m)_{\ell j}\bigr)$$

Un terme vrai permet soit de rester en $i$, soit de suivre l’arc $(i,\ell)$. Par l’hypothèse de récurrence, on peut ensuite atteindre $j$ en au plus $m$ arcs. Réciproquement, on décompose tout trajet admissible de cette manière, en restant sur place pour un trajet sans arc.

**2.** Un plus court chemin entre sommets distincts ne répète aucun sommet, car on pourrait supprimer le segment entre deux occurrences. Sa longueur est donc au plus $n-1$, même si le graphe a des cycles.

Pour $n\ge 2$, on produit $B$ à partir des $n^2$ entrées en remplaçant chaque terme diagonal par un 1 fourni par une porte constante. Puis on effectue $q=\lceil\log_2 n\rceil$ élévations au carré. Après $r$ étapes, la matrice obtenue est $B^{2^r}$ par associativité du produit booléen, qui découle de la distributivité de la conjonction sur la disjonction. Puisque $2^q\ge n-1$, chaque coefficient final calcule $\mathrm{Acc}_{i,j}$.

Un carré demande pour chaque coefficient au plus $n$ ET en parallèle, suivis de $n-1$ OU en arbre équilibré. Si deux opérandes d’un ET proviennent du même sommet, on utilise une identité unaire pour ce terme, puisque $u\wedge u=u$. On peut ainsi produire chaque terme sur un sommet distinct. Les $n^2$ coefficients sont calculés simultanément à partir de la même matrice intermédiaire.

À raison de $O(n^3)$ portes et de $O(\log n)$ niveaux par carré, on obtient

$$\boxed{T=O(n^3\log n)}$$

$$\boxed{H=O\bigl((\log n)^2\bigr)}$$

Pour $n=1$, l’unique fonction d’accessibilité est la constante 1.

### Q3.2

#### Solution

**1.** Notons $q$ le nombre de sommets internes. La somme des degrés entrants est au plus $2q$. Parmi les $n+q$ sommets, les $m$ sorties ne fournissent aucun arc. Tous les autres en fournissent au moins un, et les $p$ sommets de degré sortant au moins deux en fournissent au moins un de plus. Ainsi

$$|A|\ge n+q-m+p$$

$$|A|\le 2q$$

Par comparaison,

$$\boxed{q\ge n-m+p}$$

**2(a).** Supposons que deux sommets distincts calculent la même fonction. Le plus tardif est interne, puisque les entrées viennent en premier et calculent des projections distinctes. Remplaçons-le chez tous ses fils par le plus ancien. L’ordre topologique reste respecté. Si l’ordre des parents change, on permute les arguments de la table. Si deux parents se confondent, on remplace la table binaire $g$ par la table unaire $u\mapsto g(u,u)$. Ces opérations sont permises sur $\Omega$.

On peut alors supprimer le sommet le plus tardif, quitte à prendre le plus ancien comme résultat. Cela contredit l’optimalité. **Les fonctions calculées aux différents sommets sont deux à deux distinctes.**

Il existe donc un unique sommet $s_f$ qui calcule $f$. Gardons toutes les entrées, ce sommet et ses ancêtres. Cela suffit à calculer $f$, donc aucun sommet interne n’a pu disparaître. Un fils de $s_f$ ne saurait en être un ancêtre, car le graphe est sans cycle. Ainsi **$s_f$ est une sortie et il y a au plus une sortie interne**. Si $s_f$ est une entrée, aucune porte n’est nécessaire.

**2(b).** D’après Q2.1, les tables binaires qui ne sont ni de type ET ni de type XOR se réduisent à des constantes ou à des littéraux. Parcourons le circuit par ordre topologique. On représente chaque signal par une constante ou par un sommet du nouveau circuit, accompagné d’un signe indiquant une éventuelle négation.

- Une entrée est représentée par elle-même. Une porte unaire ou une des tables binaires dégénérées ci-dessus se traite en modifiant la représentation, sans créer de porte.
- Si un parent représente une constante ou si les deux parents utilisent le même sommet, le résultat est encore constant ou fonction d’un seul bit. On fait de même.
- Dans tous les autres cas, on crée une porte binaire dont la table incorpore les signes et l’ordre des deux parents.

Le résultat n’est pas constant. S’il est représenté par une entrée, le signe est positif puisque $f$ n’est pas une projection niée. S’il est représenté par une porte avec signe négatif, on ne conserve que ses ancêtres et cette porte, puis on complémente sa table. Aucun sommet supplémentaire n’est nécessaire. Les $k$ portes mentionnées dans l’énoncé ont toutes été économisées, d’où

$$\boxed{L_\Omega(f)+k\le \operatorname{taille}(C)}$$

**L’égalité est possible.** Une identité appliquée à $x_1$, suivie d’un ET avec $x_2$, donne un circuit de taille 2 avec $k=1$. Une porte suffit pour calculer cette conjonction, et aucune entrée seule ne la calcule. La lecture stricte de « plus petit que » serait donc fausse.

### Q3.3

#### Solution

Les $k$ bits d’adresse désignent l’une des $n=2^k$ données. En sommant sur les positions $\ell$ de 1 à $k$, on obtient son indice

$$\bar\alpha=1+\sum_{\ell}\alpha_\ell 2^{\ell-1}$$

Pour $f\in A_z$, il existe un ensemble $Z$ de $z$ adresses garanties. Cela signifie que la sortie vaut $x_{\bar\alpha}$ pour toutes les données dès que $\bar\alpha\in Z$. Choisissons $i\in Z$. En sélectionnant successivement les adresses de $Z$, on voit que $f$ dépend de chacune des données correspondantes. Comme $z\ge 2$, elle n’est ni constante ni une projection niée. Dans un circuit optimal, Q3.2.2(b) impose alors que toutes les portes soient de type ET ou XOR. L’entrée $x_i$ a au moins un fils.

**Principe de la fixation.** On impose à $x_i$ une valeur déterminée par les autres entrées et on appelle $f'$ la fonction obtenue, en gardant les $k+n$ entrées formelles. Pour toute adresse de $Z\setminus\{i\}$, la sortie était $x_{\bar\alpha}$ quelle que soit la valeur de $x_i$. Elle le reste. Ainsi $f'\in A_{z-1}$. Une adresse conservée suffit à exclure une constante ou une projection niée, puisque la sortie à cette adresse est un bit de donnée libre avec son signe positif.

**Au moins deux fils.** Fixons $x_i$ à 0. On garde le graphe et on remplace la table de chaque fils par celle obtenue en imposant 0 à l’argument correspondant. Ces tables ignorent désormais cet argument. Au moins deux portes sont donc éliminables par Q3.2.2(b).

**Un fils unique $s$.** Soit $u$ son autre parent. Il est indépendant de $x_i$. En effet, tout chemin issu de cette entrée commence par $s$ et un retour vers $u$ formerait un cycle.

- Pour un ET signé, on choisit $x_i=\neg a$, où $a$ est le signe du littéral de $x_i$. La porte devient constante.
- Pour un XOR signé, on impose $x_i=h(u)$, la valeur de l’autre parent. D’après Q2.1.3, la porte devient également constante. Cette substitution ne demande aucun câblage supplémentaire, puisqu’on remplace directement la table de $s$ par la constante obtenue.

Comme $f'$ n’est pas constante, $s$ n’était pas le sommet résultat. D’après Q3.2.2(a), il a donc un fils. On impose aussi dans la table de ce fils la valeur constante de $s$, en laissant le graphe inchangé. Les tables de $s$ et de ce fils sont maintenant toutes deux dégénérées. Dans les deux cas de degré sortant, Q3.2.2(b) appliquée au circuit modifié donne

$$\boxed{L_\Omega(f')\le L_\Omega(f)-2}$$

La fonction d’adressage $f_k$ appartient à $A_n$ avec $n=2^k$. On répète le procédé $n-1$ fois en prenant à chaque étape un circuit optimal pour la nouvelle fonction. La taille finale est positive ou nulle, donc

$$\boxed{L_\Omega(f_k)\ge 2n-2}$$

**Portée de « en fixant $x_i$ ».** Imposer une constante indépendante des autres bits, comme dans une spécialisation de Q2.2, ne suffit pas toujours. Prenons $k=2$, écrivons $\alpha=(t,v)$ et considérons la fonction suivante, calculable avec quatre portes

$$F(\alpha,x)=x_1\oplus\bigl(t\wedge(x_2\oplus(x_1\oplus v))\bigr)$$

Les adresses $(0,0)$ et $(1,0)$ sélectionnent les deux premières données dans cet ordre. Ainsi $F\in A_2$. Imposons la constante $b$ à $x_2$. Pour $t=0$, la sortie est $x_1$. Pour $t=1$, elle vaut $v\oplus b$.

Cette fonction de trois variables essentielles demande au moins trois portes. En effet, avec deux portes, la dernière devrait combiner une variable isolée et le résultat d’une porte sur les deux autres. En fixant ces deux autres variables, on obtiendrait au plus deux fonctions unaires de la variable isolée. Or pour $t$ on obtient les quatre fonctions unaires, et pour $x_1$ ou $v$ on obtient les deux constantes et un littéral. Ainsi chaque fixation constante de $x_2$ exige au moins trois portes, alors que $L_\Omega(F)-2\le 2$. **Le choix dépendant des autres bits est donc essentiel en général.**

### Q3.4

#### Solution

**1.** Soient $i,j$ deux indices distincts de $Z$. Le sujet donne pour ces deux variables une spécialisation de type ET et une autre de type XOR. Dans un circuit optimal, prenons deux chemins des entrées $i$ et $j$ au sommet résultat $s_f$. Notons $s$ leur premier sommet commun. Supposons qu’avant $s$ aucun des deux chemins ne contienne de sommet de degré sortant au moins deux. Chaque chemin est alors forcé jusqu’à $s$. Les deux prédécesseurs immédiats de $s$ sur ces chemins sont distincts et constituent ses deux seuls parents.

Une fois les autres variables fixées, le premier parent dépend au plus de $x_i$, et le second au plus de $x_j$. En effet, l’influence de l’autre entrée ne peut quitter son propre chemin avant $s$. Toute influence des deux variables sur la sortie passe par $s$. En remplaçant le signal en $s$ par un bit libre, la suite du circuit calcule donc une fonction unaire de ce bit. À permutation des arguments près, chaque fonction spécialisée s’écrit donc

$$f_{\mathrm{sp}}(x_i,x_j)=D\bigl(g(s)(U(x_i),V(x_j))\bigr)$$

où $U,V,D$ sont unaires. Les deux variables restent essentielles pour chacune des spécialisations imposées. Aucune des trois fonctions unaires n’est donc constante. Ce sont des identités ou des négations.

Nier des arguments permute les cases de la table et nier la sortie échange les 0 et les 1. Le nombre de 1 reste donc de même parité que pour la table fixe de $g(s)$. Or il est impair pour le type ET et pair pour le type XOR. Cette contradiction prouve **l’existence d’un sommet de degré sortant au moins deux, d’indice strictement inférieur à celui de $s$, sur l’un des deux chemins.**

**2.** Chaque variable de $Z$ est essentielle par les spécialisations, donc son entrée possède un chemin vers $s_f$. Au plus une de ces entrées peut avoir un chemin sans branchement, sinon deux tels chemins contrediraient **1**. On peut donc retenir $|Z|-1$ entrées pour lesquelles tout chemin vers $s_f$ rencontre un branchement.

Depuis chacune, suivons le chemin tant que le fils est unique. Le premier sommet de degré sortant au moins deux, éventuellement l’entrée elle-même, est commun à tous les chemins issus de cette entrée vers $s_f$. Si deux premiers branchements coïncidaient, les deux chemins se rencontreraient au plus tard en ce sommet, sans branchement strictement avant leur première rencontre. C’est encore contraire à **1**. **Les $|Z|-1$ sommets ainsi choisis sont distincts.**

Retirons les entrées isolées. Il reste au moins $|Z|$ entrées et une seule sortie, le résultat interne $s_f$ d’après Q3.2.2(a). Le nombre de sommets internes n’a pas changé. Avec au moins $|Z|-1$ branchements, Q3.2.1 donne

$$\boxed{L_\Omega(f)\ge 2|Z|-2}$$

**3.** La fonction $f_c$ teste si le nombre de bits égaux à 1 est exactement $c$. Prenons pour $Z$ l’ensemble des $n$ indices. Pour deux indices distincts $i,j$, fixons les $n-2$ autres bits en donnant la valeur 1 à exactement $c-1$ d’entre eux. C’est possible pour tout $c$ de 1 à $n-1$. Il faut alors qu’un seul des deux bits libres vaille 1. La restriction est donc $x_i\oplus x_j$.

Si $c\le n-2$, on peut aussi fixer les autres bits à un poids total de $c$. On obtient $\neg x_i\wedge\neg x_j$. Si $c=n-1$, on choisit un poids de $c-2$, ce qui est possible car $n\ge 3$. On obtient alors $x_i\wedge x_j$. La seconde restriction est toujours de type ET. Ainsi

$$\boxed{L_\Omega(f_c)\ge 2n-2}$$

### Q3.5

#### Solution

Il y a $2^n$ mots d’entrée, pour chacun desquels on choisit indépendamment un bit. D’où

$$|\Gamma_n|=2^{2^n}$$

Posons $L=\lfloor 2^{n-1}/n\rfloor$ et $N=n+L$. Tout circuit de taille au plus $L$ peut être complété à cette taille par des portes identité inutilisées, en gardant son sommet résultat.

Numérotons les portes par ordre topologique après les entrées. Chaque porte unaire offre au plus $4N$ choix de parent et de table. Pour une porte binaire, la paire des parents détermine aussi leur ordre de lecture. Le nombre total de choix pour une porte est donc majoré par

$$4N+16\binom{N}{2}\le 8N^2$$

Avec au plus $N$ choix de sommet résultat, le nombre $M$ de fonctions calculées avec au plus $L$ portes vérifie

$$M\le N(8N^2)^L$$

Pour $n$ assez grand, $n^2<2^{n-1}$, donc $N\le 2^n/n$. On en déduit successivement

$$\log_2 N\le n-\log_2 n$$

$$\log_2 M\le n+\frac{2^{n-1}}{n}\bigl(3+2n-2\log_2 n\bigr)$$

En isolant le terme dominant, il vient

$$2^n-\log_2 M\ge \frac{2^{n-1}}{n}(2\log_2 n-3)-n$$

Pour $n$ assez grand, le facteur $2\log_2 n-3$ est au moins 1 et $2^{n-1}/n>n$. Le membre de droite est donc strictement positif. Il existe une fonction $f_n$ absente de ce dénombrement. Sa taille minimale est au moins $L+1$, d’où

$$\boxed{L_\Omega(f_n)>\frac{2^{n-1}}{n}}$$

## Bilan

L’ordre topologique permet un tri linéaire des listes et le calcul de l’accessibilité en ordre inverse. Les arcs irréductibles déterminent les fusions utiles, et un minimum par chaîne suffit à décrire les sommets atteints. Les six conditions de Q2.4 caractérisent les familles complètes dans le modèle imposé. Sur la base de toutes les portes unaires et binaires, l’accessibilité se calcule en profondeur $O((\log n)^2)$. L’adressage de $n$ données et le test de poids exact non trivial exigent au moins $2n-2$ portes. Le dénombrement donne, pour certaines fonctions de $n$ bits, une borne strictement supérieure à $2^{n-1}/n$.

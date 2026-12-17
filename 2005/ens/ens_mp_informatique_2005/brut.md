# ENS MP — Informatique 2005 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

L’épreuve de quatre heures, sans calculatrice, comporte trois parties largement indépendantes. On trie des mots par ordre lexicographique, on construit des cycles de De Bruijn par un choix glouton, puis on détermine le plus petit de ces cycles à l’aide des mots primaires.

Les lettres sont les entiers de $0$ à $k-1$. Un tableau `s` contient sa longueur en case 0 et ses lettres à partir de la case 1. Les tests composés sont évalués de gauche à droite avec arrêt dès que leur valeur est connue. Les primitives de listes du sujet ont un coût unitaire. On abrège l’ordre lexicographique des mots en $<$ et $\le$.

## Partie 1. Tri par paquets et ordre lexicographique

### Q1.1

#### Solution

**1. Comparaison.** Les lettres d’indices strictement inférieurs à $i$ sont égales dans les deux mots au début de chaque tour. Le premier désaccord décide de l’ordre. À défaut, le mot le plus court précède l’autre, sauf égalité des longueurs qui donne l’égalité des mots.

```text
fonction compare(s, t)
    i ← 1
    m ← min(s[0], t[0])
    tant que i ≤ m et s[i] = t[i]
        i ← i + 1
    si i ≤ m
        si s[i] < t[i] alors renvoyer −1
        sinon renvoyer 1
    si s[0] = t[0] alors renvoyer 0
    si s[0] < t[0] alors renvoyer −1
    renvoyer 1
```

La fonction renvoie le signe de la comparaison de $s$ à $t$. Le pire cas, atteint lorsque les mots coïncident jusqu’à la fin du plus court, coûte **$\Theta(\min(|s|,|t|))$**.

**2. Tri.** On initialise `SIG` par les indices de 1 à $n$. On le coupe en deux moitiés de tailles aussi proches que possible, on les trie récursivement jusqu’au cas d’un seul indice et on les fusionne dans un tableau auxiliaire.

À chaque fusion, on prend la plus petite des deux têtes selon `compare(tab[i], tab[j])`, celle de gauche en cas d’égalité. On recopie le reste lorsque l’une des moitiés est épuisée, puis on reporte le résultat dans la tranche de `SIG` correspondante. On extrait ainsi à chaque fois le plus petit mot restant, sans perdre ni répéter d’indice.

Chaque niveau coûte $O(n\ell_{\max})$ et il y a $O(\log n)$ niveaux. Sur des mots identiques de longueur maximale, chaque fusion de taille $m$ fait au moins $\lfloor m/2\rfloor$ comparaisons complètes. Le coût au pire de ce tri fusion pour $n\ge 2$ est donc **$\Theta(n\ell_{\max}\log n)$**. Pour un seul mot, on écrit l’indice 1.

### Q1.2

#### Solution

**1. Exécution de `TriPaquets1`.** La liste initiale est $(1,2,3,4,5)$. Seuls les paquets de rangs 0, 1 et 2 peuvent être occupés.

| $j$ | $P[0]$ | $P[1]$ | $P[2]$ | $Q$ en fin de passe |
| --- | --- | --- | --- | --- |
| 3 | $(1,2,5)$ | $\varnothing$ | $(3,4)$ | $(1,2,5,3,4)$ |
| 2 | $(2,4)$ | $(1,5,3)$ | $\varnothing$ | $(2,4,1,5,3)$ |
| 1 | $\varnothing$ | $(2,4,5,3)$ | $(1)$ | $(2,4,5,3,1)$ |

$$
\boxed{\mathrm{SIG}=(2,4,5,3,1)}
$$

Les mots lus dans cet ordre sont $100,102,110,112,210$.

**2. Coût.** La formation de $Q$ et la copie finale dans `SIG` coûtent $O(n)$. Chaque passe initialise puis réunit $k$ paquets et distribue $n$ indices. Le coût des $\ell$ passes et des deux copies est **$O((k+n)\ell)$**.

**3. Première passe.** Les indices sont triés par dernière lettre croissante. Ceux d’une même lettre sont restés en ordre initial, car `ajoute-fin` conserve leur ordre d’arrivée.

**4. Invariant.** À la fin du tour de rang $r$, la position traitée est $j=\ell-r+1$. Les indices sont triés de façon stable selon les $r$ dernières lettres, soit les blocs $s_i[j..\ell]$. C’est acquis pour $r=1$. À la passe suivante, on trie d’abord selon la nouvelle lettre de gauche par le choix du paquet. Dans un même paquet, l’ordre antérieur départage les blocs restants par hypothèse de récurrence. L’invariant est conservé. Après la position 1, **`SIG` donne l’ordre lexicographique des mots**.

**5. Sens du parcours.** La dernière clé traitée est prioritaire. On doit donc terminer par la première lettre. En parcourant de gauche à droite, un tri global à chaque passe placerait $10$ avant $01$ à cause de leurs dernières lettres.

### Q1.3

#### Solution

**1. Complétion.** On recode chaque lettre $a$ par $a+1$ et on complète les mots à droite par des zéros jusqu’à $\ell_{\max}$. La première différence entre lettres est conservée. Si un mot est préfixe propre de l’autre, le premier zéro ajouté le classe avant l’autre mot. La préparation coûte $O(n\ell_{\max})$. Avec les $k+1$ paquets, le total est **$O((k+n)\ell_{\max})$**.

**2(a). Exécution des trois étapes.** Pour $21,0,012,101$, les deux premières étapes donnent les listes suivantes.

| $j$ | `Présent[j]` | `Longueur[j]` |
| --- | --- | --- |
| 1 | $(0,1,2)$ | $(2)$ |
| 2 | $(0,1)$ | $(1)$ |
| 3 | $(1,2)$ | $(3,4)$ |

À chaque passe de `TriPaquets2`, on place `Longueur[j]` en tête de $Q$.

| $j$ | $Q$ avant distribution | $P[0]$ | $P[1]$ | $P[2]$ | $Q$ reconstituée |
| --- | --- | --- | --- | --- | --- |
| 3 | $(3,4)$ | $\varnothing$ | $(4)$ | $(3)$ | $(4,3)$ |
| 2 | $(1,4,3)$ | $(4)$ | $(1,3)$ | $\varnothing$ | $(4,1,3)$ |
| 1 | $(2,4,1,3)$ | $(2,3)$ | $(4)$ | $(1)$ | $(2,3,4,1)$ |

$$
\boxed{\mathrm{SIG}=(2,3,4,1)}
$$

L’ordre obtenu est $0,012,101,21$.

**2(b). Listes de lettres.** On crée $k$ listes vides `Positions[a]`. Pour chaque occurrence d’une lettre $a$ en position $j$ dans un mot, on ajoute $j$ en fin de `Positions[a]`. On initialise les listes `Présent[j]` à `NIL` et chaque `Dernier[j]` à $-1$. On lit les listes `Positions[a]` par $a$ croissant. À chaque position $j$ lue, si `Dernier[j]` diffère de $a$, on ajoute la lettre à la fin de `Présent[j]` et on la mémorise dans `Dernier[j]`.

Les occurrences d’une même lettre sont traitées ensemble. Cette lettre est donc inscrite une seule fois à chaque position concernée, après toutes les lettres plus petites. On écrit puis on relit $M$ positions. Comme $\ell_{\max}\le M$, le coût est **$O(k+M)$**.

**2(c). Listes de longueurs.** On lit les $n$ longueurs pour trouver leur maximum, on crée les $\ell_{\max}$ listes vides et on ajoute chaque indice $i$ à la liste de numéro `tab[i][0]`. Le coût est **$\Theta(n+\ell_{\max})$**.

**2(d). Correction.** Après la passe de position $j$, la file contient exactement les indices des mots de longueur au moins $j$, triés sur la partie du mot commençant en $j$. Tous les paquets sont alors vides.

Avant la première passe, la file et les paquets sont vides. À chaque passe, les mots nouvellement introduits ont une partie vide après $j$. Ils précèdent donc dans $Q$ les mots déjà triés sur la partie commençant en $j+1$. La distribution stable fait de la lettre en $j$ la clé prioritaire. La liste `Présent[j]` énumère exactement les paquets occupés dans l’ordre voulu, et chacun est vidé après concaténation. Cela établit l’invariant par récurrence descendante. Pour $j=1$, **tous les mots sont triés**.

**2(e). Coût total.** Le mot $s_i$ intervient dans exactement $|s_i|$ distributions, donc il y en a $M$ au total. Chaque élément d’une liste `Présent[j]` correspond à au moins une occurrence en position $j$. La somme des tailles de ces listes est donc au plus $M$. Les $k$ paquets sont initialisés une seule fois. En comptant les préparations, les $\ell_{\max}$ passes et l’écriture des $n$ indices, on obtient

$$
\boxed{T=O(k+M)}.
$$

## Partie 2. Cycles de De Bruijn

On prend $k,n\ge 1$. Une fenêtre est un bloc de $n$ lettres consécutives. Pour la lecture cyclique, on répète le mot autant que nécessaire. Un bloc de longueur nulle désigne le mot vide.

### Q2.1

#### Solution

**1. Multiplicités.** Il y a $k^n$ départs de fenêtres et autant de mots à faire apparaître. Chacun apparaît donc exactement une fois. Pour une lettre fixée, il y a $k^{n-1}$ choix des lettres qui la suivent. En comptant les débuts de fenêtres, **chaque lettre apparaît $k^{n-1}$ fois**.

**2. Vérification.** On rejette toute longueur différente de $N=k^n$ et toute lettre hors de l’alphabet. Il suffit ensuite de détecter une répétition parmi les $N$ fenêtres cycliques. On peut comparer toutes les paires de fenêtres, lettre à lettre, avec retour à la position 1 après la position $N$. Cela coûte **$O(nk^{2n})$ en temps et $O(1)$ en espace auxiliaire**.

Pour $k\ge 2$, on peut plutôt initialiser à faux un tableau de $N$ booléens. On code chaque fenêtre par l’entier de base $k$ dont elle donne les $n$ chiffres. On calcule le premier code en $O(n)$. À chaque départ, un code déjà marqué fait rejeter le mot, sinon on le marque. Pour passer du code $c$ au suivant, en faisant entrer la lettre $a$, on utilise

$$
c'=k(c\bmod k^{n-1})+a.
$$

Le reste efface le premier chiffre et la multiplication libère la dernière place. On accepte après $N$ marquages distincts. Avec $k^{n-1}$ précalculé et des opérations unitaires sur les indices, le test coûte **$O(n+k^n)$ en temps et $O(k^n)$ en espace auxiliaire**. Pour $k=1$, seul le mot $0$ convient.

**3. Mot infini.** Son découpage est $0\mid 011\mid 02122\mid 0313233\mid\cdots$. Le premier bloc est $B_0=0$. Pour construire $B_j$, on écrit les couples $(a,j)$ par ordre croissant de leur première lettre. Celle-ci va de 0 à $j-1$. On termine par la lettre $j$. Chaque entier représente une lettre.

Le premier bloc donne le cycle unaire d’ordre 2. Supposons que les blocs précédant $B_j$ constituent un cycle d’ordre 2 sur les $j$ premières lettres. À la jonction, l’ancienne paire de fermeture $(j-1,0)$ devient intérieure. On ajoute les couples $(a,j)$ pour $0\le a<j$. Aux jonctions de ces couples apparaissent les $(j,a)$ pour $1\le a<j$. Enfin viennent $(j,j)$ et la nouvelle fermeture $(j,0)$. Ce sont exactement les couples contenant $j$. Comme $B_j$ a longueur $2j+1$, on obtient par récurrence

$$
\boxed{m[1..k^2]\in\mathcal{DB}(2)}
$$

sur l’alphabet à $k$ lettres. Chaque fermeture devenant intérieure au stade suivant, **chaque couple ordonné d’entiers naturels apparaît exactement une fois dans $m$**.

### Q2.2

#### Solution

**1. Calcul de `suivant`.** On appelle contexte le bloc de $n-1$ lettres précédant une lettre. Il faut exclure exactement les lettres qui ont déjà suivi le contexte final du préfixe courant.

```text
fonction suivant(s, n, k)
    i ← s[0]
    pour a de 0 à k−1
        interdit[a] ← faux
    pour b de 1 à i−n+1
        h ← 0
        tant que h < n−1 et s[b+h] = s[i−n+2+h]
            h ← h+1
        si h = n−1
            interdit[s[b+n−1]] ← vrai
    pour a de k−1 à 0 par pas de −1
        si non interdit[a] alors renvoyer a
    renvoyer ÉCHEC
```

Au départ, on écrit $n$ zéros. Après chaque succès, on inscrit la lettre à la première place libre et on augmente `s[0]` d’une unité. On s’arrête au premier échec. Les fenêtres déjà écrites sont distinctes, donc le processus se termine. À longueur $i$, le coût est $O(k+n(i-n+1))$. En posant $D=|s|-n+1$, les nombres de fenêtres examinées aux appels successifs, échec compris, vont de 1 à $D$. Le coût total est

$$
\boxed{T=O(n+kD+nD^2)}.
$$

Pour éviter ces balayages répétés, on peut conserver pour chacun des $k^{n-1}$ contextes un compteur initialisé à $k-1$. On rend son contenu puis on le décrémente, sauf s’il est négatif ou si le contexte nul propose $0$, déjà utilisé dans la fenêtre initiale. Dans ces deux cas, on signale l’échec. Cela reproduit l’ordre décroissant des choix disponibles.

Le codage glissant de Q2.1 sur $n-1$ lettres donne **$O(n+k^{n-1}+|s|)$** pour le calcul complet, avec les mêmes conventions de coût. Si $n=1$, le contexte reste vide, et si $k=1$, les $n$ zéros suffisent.

**2(a). Contexte terminal.** Prenons comme sommets les contextes. L’arc de mot $xa$ part de $x$ et arrive au bloc de ses $n-1$ dernières lettres. Chaque sommet a $k$ arcs entrants et $k$ sortants. Les fenêtres successives de $s$ forment un parcours sans répétition d’arc, issu de $0^{n-1}$.

Au sommet final $z$, les $k$ sorties ont été prises, sinon `suivant` réussirait. Les $k$ départs imposent au moins autant d’arrivées, puisqu’on finit en $z$. Il y a donc exactement $k$ arrivées, et **tous les $az$ apparaissent**. Comme le nombre d’arrivées égale celui des départs au sommet final, c’est aussi le sommet initial.

$$
\boxed{z=0^{n-1}}
$$

**2(b). Exhaustivité.** Le parcours étant fermé, les nombres d’entrées et de sorties utilisées sont égaux en chaque sommet. Si $x0$ apparaît, toutes les sorties de $x$ sont prises. En effet, pour $x\ne 0^{n-1}$, le choix de $0$ suppose les lettres plus grandes déjà utilisées. Pour le contexte initial, la première lettre émise était imposée, mais l’épuisement des sorties résulte de 2(a). Donc la présence de $x0$ entraîne celle de tous les $ax$.

Par 2(a), toutes les fenêtres terminées par $n-1$ zéros sont présentes. Supposons le résultat acquis pour $n-r$ zéros, avec $1\le r<n$. Dans un mot $ax$ terminé par $n-r-1$ zéros, le contexte $x$ se termine par ces zéros. Le mot $x0$ est présent par hypothèse, donc $ax$ aussi. Au rang $r=n$, aucune lettre finale n’est imposée. Les $k^n$ fenêtres apparaissent chacune une fois. Leur nombre est $|s|-n+1$, d’où

$$
\boxed{|s|=k^n+n-1}.
$$

Les $n-1$ derniers zéros assurent la jonction avec le début de $s$. On a donc

$$
\boxed{s[1..k^n]\in\mathcal{DB}(n)}.
$$

## Partie 3. Colliers, primaires et cycles

On note $H=k-1$ la lettre maximale. Une rotation de décalage $m$ reporte les $m$ premières lettres à la fin du mot. Un collier est le minimum d’une classe de rotations. Il est primaire s’il n’est pas une puissance propre.

### Q3.1

#### Solution

**1. Périodicité.** Soit $s=u^p$ avec $p\ge 2$. Notons $v$ la rotation de $u$ de décalage $m\bmod |u|$. La rotation de $s$ de décalage $m$ donne $v^p$. En effet, on lit $p$ blocs de longueur $|u|$ à partir de la même position relative dans chaque copie. **La périodicité est conservée.**

**2. Listes des primaires.**

| Longueur | $k=2$ | $k=3$ |
| --- | --- | --- |
| 1 | $0,1$ | $0,1,2$ |
| 2 | $01$ | $01,02,12$ |
| 3 | $001,011$ | $001,002,011,012,021,022,112,122$ |
| 4 | $0001,0011,0111$ | Hors de la plage demandée |

En longueur 2, il faut deux lettres distinctes en ordre croissant. En longueur 3, on exclut les mots constants. Pour deux lettres $a<b$, les minima des classes sont $aab$ et $abb$. Pour trois lettres distinctes, on place la plus petite en tête et les deux autres dans les deux ordres possibles. En longueur 4 binaire, un symbole isolé donne une classe pour chaque choix de ce symbole. Avec deux occurrences de chaque symbole, la disposition alternée est périodique et l’autre classe a pour minimum $0011$.

**3. Concaténations.** Voici dans chaque cas la décomposition ordonnée, le mot obtenu et ses fenêtres successives, jonction comprise.

Pour $n=4$ et $k=2$, on retient les longueurs 1, 2 et 4.

```text
0 | 0001 | 0011 | 01 | 0111 | 1
0000100110101111

0000 0001 0010 0100 1001 0011 0110 1101
1010 0101 1011 0111 1111 1110 1100 1000
```

Pour $n=3$ et $k=3$, on retient les longueurs 1 et 3.

```text
0 | 001 | 002 | 011 | 012 | 021 | 022 | 1 | 112 | 122 | 2
000100201101202102211121222

000 001 010 100 002 020 201 011 110
101 012 120 202 021 210 102 022 221
211 111 112 121 212 122 222 220 200
```

Les 16 fenêtres binaires et les 27 fenêtres ternaires sont deux à deux distinctes dans chaque liste. **Les deux mots sont des cycles de De Bruijn**, respectivement d’ordre 4 et d’ordre 3.

### Q3.2

#### Solution

**1. Décalage.** Posons $n=|s|$ et $m=|x|$. Dans $s=yx$, les $n-m$ premières lettres constituent $y$. Dans $s=xy$, ce bloc commence en $m+1$. Pour $1\le i\le n-m$, on obtient

$$
s[i]=s[i+m].
$$

La fin de $yx$ est le bloc $x$ qui commence $xy$. Pour $n-m+1\le i\le n$, cela donne

$$
s[i]=s[i+m-n].
$$

**2. Puissance.** La rotation de décalage $m$ fixe donc $s$, de même que ses puissances entières, car elle est inversible. La rotation de décalage $n$ est l’identité. Par Bézout, $d=\operatorname{pgcd}(m,n)$ est une combinaison linéaire entière de ces décalages, donc la rotation de décalage $d$ fixe $s$. Les blocs consécutifs de longueur $d$ sont identiques et $d$ divise $n$. En prenant $z=s[1..d]$, on obtient

$$
\boxed{s=z^{n/d}}.
$$

Comme $d\le m<n$, l’exposant est au moins 2.

### Q3.3

#### Solution

**1. Racine non périodique.** Notons $N=|s|$ et $r$ le plus petit décalage positif qui fixe $s$ par rotation. Il existe puisque $N$ convient. La différence de deux décalages qui fixent $s$ le fixe encore. En divisant chacun de ces décalages par $r$, le reste fixe donc $s$ et doit être nul. En particulier $r$ divise $N$.

Ainsi $s$ est la puissance de son bloc initial $t$ de longueur $r$. Ce bloc est non périodique, sinon un décalage positif plus petit fixerait $s$. Considérons une autre écriture $s=u^q$ à base non périodique. La rotation de décalage $|u|$ fixe $s$, donc ce décalage est multiple de $r$. Le bloc $u$ est alors une puissance de $t$, nécessairement d’exposant 1. **La racine $t$ et l’exposant $N/r$ sont uniques.**

**2. Calcul de `racine`.** Pour chaque début de longueur $i$, `bord[i]` est la longueur de son plus long préfixe propre également suffixe, avec 0 si nécessaire.

```text
fonction racine(s)
    N ← s[0]
    bord[1] ← 0
    j ← 0
    pour i de 2 à N
        tant que j > 0 et s[j+1] ≠ s[i]
            j ← bord[j]
        si s[j+1] = s[i] alors j ← j+1
        bord[i] ← j
    d ← N − bord[N]
    si N modulo d ≠ 0 alors d ← N
    t[0] ← d
    pour i de 1 à d
        t[i] ← s[i]
    renvoyer t
```

Un bord non vide du début de longueur $i$ provient d’un bord de celui de longueur $i-1$ prolongé par la lettre courante. Les bords plus courts que le plus long sont exactement les bords de celui-ci, puisqu’il coïncide aux deux extrémités. Les replis `j ← bord[j]` testent donc toutes les longueurs utiles par ordre décroissant.

Avant le test de divisibilité, $d$ est le plus petit décalage positif vérifiant $s[i]=s[i+d]$ sur les positions communes, car ce recouvrement équivaut à un bord de longueur $N-d$. On a $d\le r$ car la rotation de décalage $r$ donne en particulier un recouvrement. Si $d$ divise $N$, les blocs sont identiques. Le décalage circulaire $d$ fixe donc $s$, ce qui donne $d=r$.

Supposons maintenant que $d$ ne divise pas $N$ et que $r<N$. Alors $2r\le N$ et $d\le r$. Les égalités de décalage $d$ valent sur les $r$ premières positions. Elles montrent que la rotation de décalage $d$ fixe la racine $t$. Par minimalité de $r$ pour $s$, on aurait $d=r$, impossible. On doit donc prendre $r=N$.

Chaque augmentation de `j` vaut 1 et chaque repli le diminue strictement. Il y a au plus $N-1$ augmentations, donc autant de replis au plus. Le calcul et la copie coûtent **$\Theta(N)$ en temps et $O(N)$ en espace**.

**3. Colliers.** Les rotations de $t^p$ sont exactement les puissances d’exposant $p$ des rotations de $t$. Entre mots de même longueur, l’ordre de leurs puissances de même exposant est celui des premiers blocs. Ainsi un collier a pour racine non périodique un collier, donc un primaire. Réciproquement, chaque primaire de longueur $d$ divisant $n$ fournit un collier en le répétant $n/d$ fois. L’unicité donne la bijection, donc

$$
\boxed{C_n=\sum_{d\mid n}L_d}.
$$

**4. Taille des classes.** Pour un primaire de longueur $d$, les $d$ rotations sont distinctes, car une égalité donnerait un décalage non trivial fixant ce primaire. Leurs puissances de longueur $n$ sont encore distinctes et constituent toute la classe du collier. En partitionnant les mots de longueur $n$ par classes, il vient

$$
\boxed{\sum_{d\mid n}dL_d=k^n}.
$$

### Q3.4

#### Solution

**1. Caractérisations.** Un primaire est minimal parmi ses rotations et, par Q3.2, aucune rotation non triviale ne le fixe. Inversement, les inégalités strictes avec les rotations donnent la minimalité et excluent toute puissance propre, fixée par le décalage d’un bloc. Ainsi **(i) et (ii) sont équivalentes**.

Supposons (ii) et écrivons $s=uv$ avec $u,v$ non vides. Puisque $s<vu$, un premier désaccord avec $v$ donne $s<v$. Reste à exclure que $v$ soit préfixe de $s$. Si $s=vw$, la comparaison à $vu$ donnerait $w<u$. Comme ces deux mots ont même longueur, on aurait $wv<uv$, en contradiction avec (ii) appliquée à la coupure $v,w$. On obtient (iii). Réciproquement, $s<v$ et $v<vu$ entraînent $s<vu$. **Les trois propriétés sont équivalentes.**

**2(a). Produit.** Soient $u<v$ primaires. On a $uv<v$ si $u$ et $v$ diffèrent sur leurs positions communes. Si $v=ut$ avec $t$ non vide, on a $v<t$ par (iii). Il vient $uv<ut$, ce qui donne encore $uv<v$. Le mot $uv$ précède ainsi $v$ et tous ses suffixes propres. Tout autre suffixe propre est de la forme $wv$ avec $w$ suffixe propre de $u$. Le premier écart qui donne $u<w$ se produit dans le bloc le plus court, donc $uv<wv$. Par (iii), **$uv$ est primaire**.

**2(b). Existence.** On décompose $s$ en lettres, toutes primaires. Tant que deux facteurs consécutifs sont en ordre strictement croissant, on les remplace par leur produit, primaire par 2(a). Le nombre de facteurs décroît strictement. À l’arrêt on a **une factorisation en primaires décroissants au sens large**.

**2(c). Dernier facteur et unicité.** Considérons $s$ et ses suffixes propres. Chacun de ces mots $v$ commence par une fin non vide $w$ d’un facteur $p_i$, éventuellement le facteur entier. Par (iii), $w\ge p_i$. Or $v\ge w$ et $p_i\ge p_m$. Comme $p_m$ appartient à l’ensemble considéré, **$p_m$ en est le minimum**. Il est imposé, même dans le cas d’un seul facteur. En le retirant et en appliquant le même argument au reste jusqu’à épuisement, on obtient l’unicité.

**2(d). Premier facteur.** Si $s$ n’est pas primaire, $p_1$ en est un préfixe propre. Soit $v$ un début plus long. Il se termine par un début non vide $b$ d’un facteur $p_i$ avec $i\ge 2$, éventuellement ce facteur entier. On a $b\le p_i\le p_1$ et $p_1<v$. Le suffixe propre $b$ de $v$ interdit donc à $v$ d’être primaire. Ainsi **$p_1$ est le plus long préfixe primaire de $s$**.

### Q3.5

#### Solution

**1. Puissances.** Un primaire commençant par $H$ est réduit à $H$, car sinon une lettre plus petite donnerait un suffixe plus petit, ou le mot serait constant et périodique. Dans ce cas, $p^m$ est préprimaire par définition. Dans les autres cas, $p<H$, donc $pH$ est primaire par Q3.4.2(a). On peut encore placer $p$ à gauche, car il est préfixe propre du mot obtenu, donc plus petit. Par récurrence $p^mH$ est primaire. Son préfixe propre **$p^m$ est préprimaire**.

**2. Augmentation d’une lettre.** Écrivons $s=tbR$ où $b$ est une lettre et $R$ éventuellement vide. Comme $s<ta$, on a $b<a$. Un suffixe propre de $u=ta$ s’écrit $ca$. Ici $c$ est une fin de $t$ de longueur strictement moindre, éventuellement vide.

Comparons $s$ à son suffixe propre $cbR$. Si le premier écart a lieu dans $c$, il donne $u<ca$. En effet, $s$ est primaire et les lettres comparées restent inchangées dans $u$. Sinon $s[|c|+1]\le b$. Cette lettre appartient encore à $t$, donc elle est strictement inférieure à $a$ dans $u$. On obtient encore $u<ca$. Par le critère des suffixes, **$u$ est primaire**.

**3. Forme des préprimaires.** Pour tout préprimaire $w$ de longueur $N$ et tout décalage $0<h<N$, on a

$$
w[1..N-h]\le w[h+1..N].
$$

Il suffit de tronquer à la même longueur la comparaison d’un primaire prolongeant $w$ avec son suffixe décalé de $h$. Pour $H^N$, les deux blocs sont égaux.

Soit $p=p_1$, le plus long début primaire de $s$, en admettant le mot entier. Posons $d=|p|$. Supposons qu’il existe un premier écart d’indice $i>d$ avec la répétition de $p$. La comparaison précédente au décalage $d$ impose alors $s[i]>s[i-d]$. En effet toutes les comparaisons antérieures concordent.

C’est impossible pour $p=H$. Sinon on choisit dans le point 1 le primaire $p^mH$ avec $md\ge i$. Il coïncide avec $s$ jusqu’en $i-1$. À la position $i$, il porte la lettre $s[i-d]$. Par 2, le début $s[1..i]$ est primaire, ce qui contredit la maximalité de $p$. Ainsi **$s$ est la $|s|$-extension de $p_1$**.

**4. Équivalence et unicité.** Le sens direct vient de 3. Réciproquement, l’extension d’un primaire $p\ne H$ est préfixe propre de $p^mH$ pour $m$ assez grand. L’extension de $H$ est préprimaire par définition.

Supposons que $s$ soit engendré par la répétition de $p$ avec $|p|\le |s|$. Dans tout début de $s$ plus long que $p$, la suppression du premier bloc laisse un suffixe propre non vide également préfixe propre de ce début. Ce suffixe est donc plus petit que le début en question, qui ne peut être primaire. Ainsi **$p$ est nécessairement le plus long début primaire, d’où son unicité**.

**5. Deux critères.** Si $s$ est primaire, il fournit lui-même une extension admissible, donc $p=s$ par unicité. La réciproque est immédiate. Si $|p|$ divise $|s|$, le mot $s$ est une puissance de primaire, donc un collier. Réciproquement, un collier est par Q3.3.3 une puissance d’un primaire qui doit être $p$ par 4. Ainsi **$s$ est primaire si et seulement si $p=s$**. De même, **$s$ est un collier si et seulement si $|p|$ divise $|s|$**.

### Q3.6

#### Solution

**1. Successeur.** On prend le dernier indice $j$ tel que $s[j]<H$ et on forme

$$
v=s[1..j-1]\cdot(s[j]+1).
$$

Si $j=1$, c’est une lettre. Sinon, $s\ne H^n$ est préfixe d’un primaire auquel on applique Q3.5.2 en position $j$. Dans les deux cas $v$ est primaire. Notons $t$ sa $n$-extension. Elle appartient à $\mathcal P(n)$ et vérifie $s<t$.

Soit $u$ préprimaire de longueur $n$ strictement supérieur à $s$. Son premier écart avec $s$ apparaît au plus tard en $j$, puisque les lettres suivantes sont maximales. S’il apparaît avant $j$, on a $t<u$. La même conclusion vaut pour un premier écart en $j$ avec $u[j]>v[j]$.

Sinon $u$ commence par $v$. Soit $i>j$ le premier écart éventuel avec $t$. La comparaison de Q3.5.3 appliquée aux deux blocs de $u$ décalés de $j$ impose $u[i]>u[i-j]$. Or $u[i-j]$ est la lettre $t[i]$. Ainsi $t\le u$ dans tous les cas. **Le successeur est la $n$-extension de $v$.**

**2. Pseudo-programme.** Le balayage arrière s’arrête au plus tard en case 1 par l’hypothèse sur $s$.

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

Le coût est **$\Theta(n)$** pour produire le nouveau tableau.

**3. Énumérations.** On émet $0^n$ puis on applique `successeur` en émettant chaque mot obtenu jusqu’à $H^n$ inclus. Les deux extrémités sont préprimaires et aucun élément intermédiaire ne peut être sauté d’après 1.

Pour la seconde énumération, on mémorise la longueur $d$ du primaire dont on vient de prendre l’extension, initialement 1 puis égale à $j$ à chaque appel. On émet uniquement le début de longueur $d$ lorsque $d$ divise $n$. D’après Q3.5.5 et Q3.3.3, ce filtre parcourt les colliers de longueur $n$ et livre **exactement une fois chaque primaire demandé**.

L’ordre est préservé. Pour deux primaires $p<q$, le produit $pq$ est primaire, d’où $pq<qp$. Si leurs longueurs divisent $n$, posons $P=p^{n/|p|}$ et $Q=q^{n/|q|}$. Dans $PQ$, on fait passer un à un tous les blocs $q$ à gauche de tous les blocs $p$. Chaque échange de $pq$ en $qp$ augmente strictement le mot. Donc $PQ<QP$, soit $P<Q$ puisque les blocs $P,Q$ ont même longueur.

**4. Construction du cycle minimal.** Pour $k=1$, le résultat est $0$. Pour $n=1$, l’ordre croissant des lettres donne la plus petite permutation de l’alphabet. On suppose désormais $n,k\ge 2$.

**Circuits de rotations.** Reprenons le graphe de Q2.2 et donnons à l’arc $xa$ l’étiquette $a$. Soit $w=p^{n/d}$ un collier de primaire $p$ de longueur $d$. Il fournit un circuit de $d$ arcs. On lit $w$ cycliquement, chaque lettre étant émise depuis le contexte des $n-1$ lettres qui la précèdent. En $d$ pas, on a lu les $d$ rotations distinctes de $w$ et on revient au même contexte. Ces circuits partitionnent les arcs par Q3.3.4.

**Raccordement.** À chaque collier $w\ne H^n$, associons son dernier indice $j(w)$ de lettre non maximale. Son père est le mot obtenu en augmentant cette lettre de 1 et en conservant les $H$ qui suivent.

Le début modifié est primaire par le point 1, car tout collier est préprimaire. S’il est réduit à $H$, le père est $H^n$. Sinon, il commence par une lettre inférieure à $H$ et reste primaire en lui ajoutant des $H$ à droite, par Q3.4.2(a). On obtient bien un collier. Le père étant strictement plus grand, on définit ainsi un arbre de racine $H^n$.

Au rang $j=j(w)$, le père et l’enfant émettent depuis le même contexte

$$
X_w=H^{n-j}w[1..j-1].
$$

On commence le circuit de chaque collier à son rang $j$, avec $j(H^n)=1$. Avant l’émission du père au rang $h$, on parcourt récursivement le circuit de l’enfant de rang $h$ s’il existe, puis on reprend celui du père. L’enfant est unique pour ce rang puisqu’on doit diminuer la lettre de 1.

Pour un père $w\ne H^n$, les rangs d’insertion vérifient $h\ge j(w)$, car tout ce qui suit $h$ est maximal. Les $d$ dernières lettres contiennent une lettre non maximale. La plage de $j(w)$ à $n$ tient donc dans les $d$ émissions du circuit. Tous les enfants sont rencontrés dans l’ordre des rangs, avant de revenir à la position 1 du mot.

La racine a pour seul enfant $(H-1)H^{n-1}$, une diminution ailleurs donnant une rotation plus petite que le mot obtenu. Chaque insertion revient au contexte de départ. **Le circuit total utilise chaque arc une fois.**

**Identification du mot lu.** Dans le sous-arbre d’un enfant de rang $h$, tous les colliers conservent les $h-1$ premières lettres du père et sont strictement plus petits en $h$, car les rangs ne décroissent pas en descendant. Les sous-arbres sont donc ordonnés par rang croissant, suivis du père, en ordre lexicographique.

Notons $B_w=w[1..j(w)-1]$, $E_w$ le mot émis dans le parcours du sous-arbre et $Z_w$ la concaténation de ses primaires dans cet ordre. Montrons par récurrence sur le sous-arbre que

$$
B_w E_w=Z_w B_w.
$$

Sans les insertions, $B_w$ suivi des $d$ émissions de $w$ commence comme la répétition de sa racine. Ce début de longueur $|B_w|+d$ vaut donc $pB_w$.

À la première insertion de rang $h$, les lettres disponibles à gauche sont $w[1..h-1]$. Elles forment $B_c$ pour l’enfant $c$. Par récurrence on remplace $B_cE_c$ par $Z_cB_c$. Le bloc $Z_c$ est placé en tête et le même préfixe demeure à sa droite. Chaque insertion suivante agit de même, après les blocs déjà placés. Il reste finalement $pB_w$ après les concaténations des enfants. Cela prouve l’identité, y compris pour les feuilles.

À la racine $B_w$ est vide. D’après 3, le parcours émet donc exactement la concaténation $z$ demandée. Le circuit fermé restitue comme contextes les $n-1$ lettres précédentes dans la lecture cyclique. Ses arcs sont les fenêtres de $z$, d’où

$$
\boxed{z\in\mathcal{DB}(n)}.
$$

**Ordre des sorties.** Fixons un contexte $x$ et deux lettres $a<b$. Notons $U,V$ les colliers respectifs des arcs $xa,xb$. On obtient $U<V$ en appliquant à $xa$ la rotation qui minimise $xb$. Si les sous-arbres sont disjoints, $xa$ est parcouru en premier. Sinon $V$ est ancêtre de $U$. Soit $h$ le rang de l’enfant de $V$ menant à $U$.

Si $xb$ était émis avant l’entrée dans cet enfant, son rang $i$ vérifierait $i<h$. En effet, l’insertion précède l’émission et a lieu avant tout retour en position 1. Or $U$ et $V$ coïncident jusqu’en $h-1$. Dans ce préfixe de $V$, changeons la lettre de rang $i$ en $a$. On obtiendrait une rotation de $xa$ strictement inférieure à $U$, contradiction. Ainsi **les sorties de chaque contexte sont prises dans l’ordre croissant**, depuis le départ en $H^{n-1}$.

**Comparaison des cycles.** Posons $x_r=H^r0^{n-1-r}$ pour $0\le r<n$. Le parcours commence par $n$ zéros, car il rencontre successivement les contextes distincts $x_{n-1},\ldots,x_0$ et y prend la sortie 0. Pour $1\le r<n$, l’arc $x_{r-1}H$ appartient au collier $0^{n-r}H^r$. Celui-ci est l’enfant inséré juste avant l’arc $x_r1$ dans son père $0^{n-r-1}1H^r$, au rang $n-r$. Ainsi la dernière sortie de $x_{r-1}$ précède la première sortie positive de $x_r$.

Un cycle $z'$ plus petit commencerait aussi par $0^n$. Comparons $z0^{n-1}$ et $z'0^{n-1}$ en prenant comme contexte initial $x_0$. Les émissions comparées commencent donc à la position $n$. Au premier écart le concurrent prend un arc plus petit. Dans le parcours original depuis $H^{n-1}$, cet arc a donc déjà servi. Il ne peut avoir servi depuis la position $n$ dans le préfixe commun, car $z'$ répéterait une fenêtre. C’est donc un des $n-1$ premiers arcs, de la forme $x_r0$ avec $r\ge 1$.

La référence prend alors une sortie positive de $x_r$. Toutes les sorties positives de $x_{r-1}$ ont donc déjà servi dans la partie commune, et de proche en proche celles des sommets suivants de la chaîne jusqu’à $x_0$. Le concurrent arrive en $x_{r-1}$, doit descendre par des zéros et se bloque en $x_0$, où même $0^n$ est pris. Il peut encore émettre au plus $r-1$ lettres après l’écart alors qu’il en reste au moins $n-1$ en comptant le retour cyclique. C’est impossible. Pour tout $z'$ de $\mathcal{DB}(n)$, on a donc

$$
\boxed{z\le_{\mathrm{lex}}z'}.
$$

## Bilan

La stabilité permet de trier en $O(k+M)$ en ne traitant chaque lettre qu’une fois lors des distributions. L’équilibre entre entrées et sorties, combiné au choix de la plus grande lettre disponible, prouve que la construction gloutonne de la partie 2 couvre toutes les fenêtres. Enfin, les primaires de longueur divisant $n$ représentent les circuits de rotations. Leur concaténation en ordre lexicographique donne le plus petit cycle de De Bruijn.

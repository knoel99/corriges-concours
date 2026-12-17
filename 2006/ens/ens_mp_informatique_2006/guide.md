# ENS MP — Informatique 2006 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

Comment décider si un sommet est accessible depuis un autre ? L’épreuve **« Ordre topologique et circuits booléens »** répond deux fois à cette question. La partie 1 calcule toutes les listes d’accessibilité d’un graphe sans cycle. La partie 3 construit un circuit qui répond pour un couple de sommets, même en présence de cycles. Entre les deux, la partie 2 précise ce que l’on peut calculer à l’aide d’une famille de portes.

Les **quatorze questions** sont à traiter en quatre heures, sans calculatrice. Une répartition possible réserve 80 minutes à la première partie, 65 à la deuxième, 85 à la dernière et 10 à la relecture. Les débuts des trois parties sont accessibles séparément. Si le calcul par chaînes de Q1.5 résiste, passer aux tables de Q2.1 et au circuit de Q2.3. En partie 3, le double comptage de Q3.2.1 et la dernière question peuvent se chercher indépendamment de l’élimination de portes.

Les principales difficultés sont de justifier qu’un parcours peut être évité en Q1.4 et Q1.5, de respecter les contraintes de câblage en Q2.4, puis de prouver qu’une économie de portes est inévitable en Q3.3 et Q3.4. Les algorithmes sont rédigés en pseudo-code français, comme le permet l’énoncé.

## 1 — Ordre topologique et applications

On note $n=|S|$, $m=|A|$ et $d=|A^-|$ lorsque cet ensemble est défini. Les tableaux commencent à l’indice 1. L’opération `concat(a, L)` ajoute `a` en tête de `L`.

**Rappel de cours.** Avec des listes d’adjacence, on peut parcourir tous les arcs en lisant une liste par sommet. La somme des longueurs de ces listes vaut $m$, même si une liste particulière contient presque tous les sommets. Le coût total est donc $O(n+m)$. Une affectation de liste copie une référence en temps constant, comme le précise l’énoncé.

### Q1.1

> [!INDICATION]
> Sur le dessin de gauche, repérer un chemin qui passe par les quatre sommets. Distinguer la position d’un sommet du numéro du sommet occupant cette position.

> [!INDICATION]
> Pour le sens difficile de l’équivalence, essayer de remonter les arcs indéfiniment dans un graphe fini. Quelle opération permet ensuite de raisonner par récurrence ?

#### Solution

**1.** À gauche, le chemin $3\to 2\to 4\to 1$ impose tous les rangs. Les deux autres arcs, de 3 à 4 et de 2 à 1, les respectent. Le tableau des rangs, lu par numéro de sommet, est

$$\boxed{o_{\mathrm{gauche}}=[4,2,1,3]}$$

À droite, 1 et 2 envoient leurs arcs vers 6, 3 et 4 vers 5, puis 5 et 6 vers 7. La numérotation convient déjà.

$$\boxed{o_{\mathrm{droite}}=[1,2,3,4,5,6,7]}$$

Par exemple, le sommet 1 de gauche est visité en dernier. La première case du tableau vaut donc 4. Le premier sommet visité est le 3, qui recevra le rang 1.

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

> [!METHODE]
> Pour contrôler l’inversion, construire la ligne des sommets par rang croissant. Sur le graphe de gauche, on doit retrouver `[3, 2, 4, 1]`. Cette ligne sera utile en Q1.3.

### Q1.2

> [!INDICATION]
> Lors de la lecture d’un arc, se demander dans quelle liste inscrire son origine et quel compteur incrémenter.

> [!INDICATION]
> Pour éviter de rechercher une entrée dans tout le graphe à chaque suppression, repérer le moment précis où un sommet devient disponible.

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

**Invariant.** Juste avant un dépilement, le compteur d’un sommet encore présent est le nombre de ses parents encore présents. La pile réunit exactement les sommets restants dont ce nombre est nul. Au retrait de $i$, seuls les fils de $i$ perdent un parent et ils en perdent exactement un. La mise à jour préserve donc les deux assertions.

Les compteurs mesurent les degrés entrants dans le graphe restant. Ainsi tous les parents d’un sommet ont déjà reçu leur rang au moment où on le numérote. Si la pile s’épuise avant l’attribution des $n$ rangs, le graphe restant est non vide et sans entrée, donc contient un cycle par Q1.1. Chaque sommet est empilé au plus une fois et chaque liste est parcourue au plus une fois après l’initialisation. **Le tri ou la détection d’un cycle prend $O(n+m)$.**

> [!PIEGE]
> Recalculer les degrés après chaque retrait ferait perdre la borne demandée. Sur un chemin de $n$ sommets, il faudrait déjà relire des graphes de tailles successives $n,n-1,\ldots,1$.

### Q1.3

> [!INDICATION]
> Essayer de trier toutes les listes en un seul parcours des destinations. Quel tableau permet de retrouver les listes auxquelles appartient une destination ?

> [!INDICATION]
> Le dernier élément inséré par `concat` sera le premier à la lecture. En déduire le sens de parcours des rangs.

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

Sur le premier dessin, les fils de 3 sont 4 et 2. Le rang de 4 vaut 3 et celui de 2 vaut 2. On ajoute donc 4, puis 2 en tête, ce qui donne bien `[2, 4]`. Le même parcours des rangs trie aussi les fils de 2, dans l’ordre `[4, 1]`.

> [!METHODE]
> Des clés entières toutes comprises entre 1 et $n$ permettent un tri par répartition. Ici, les listes de parents regroupent les arcs de même destination et le tableau inverse donne directement l’ordre des groupes.

### Q1.4

> [!INDICATION]
> Distinguer les instants où l’on observe les tableaux des instants où l’on ajoute un élément. Simuler à la main le traitement du sommet 3 en respectant l’ordre des insertions.

> [!INDICATION]
> Pour prouver la correction, décrire l’ensemble marqué après un préfixe de la liste des fils. Pour le coût, comparer le premier pas d’un détour vers $j$ à l’indice de $j$.

> [!INDICATION]
> Pour la dernière question, chercher un graphe dense dans lequel aucun chemin ne peut se prolonger après son premier arc.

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

Pour $i=3$, on part de `[3]`. Le premier fils est 4. La lecture de `R[4]` donne successivement 5 et 4, d’où les listes `[5,3]` puis `[4,5,3]`. Le fils suivant, 5, est déjà marqué. Sa liste est ignorée. Les marques des trois sommets sont effacées avant de passer à 2.

**Rappel de cours.** La fermeture réflexive transitive ajoute les couples diagonaux et tous les couples reliés par un chemin. Si $D(i)$ est l’ensemble accessible depuis $i$, sommet de départ inclus, la décomposition d’un chemin selon son premier arc donne

$$D(i)=\{i\}\cup\bigcup_{j\in t[i]}D(j)$$

Sur un graphe sans cycle, cette formule devient un algorithme dès que tous les fils sont traités avant leur père.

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

On peut maintenant attribuer chaque opération à un parcours précis.

- L’initialisation et les débuts d’itération coûtent $O(n)$.
- On lit les $m$ arcs, y compris ceux qu’on ignore ensuite.
- Les listes des fils retenus fournissent au plus $nd$ éléments à examiner.
- L’effacement des marques parcourt $|A^*|$ cellules au total.

Sur le dessin, seuls les arcs entre indices consécutifs sont irréductibles. Depuis 1, le seul balayage de `R[2]` suffit à marquer également les fils 3 et 4.

Chaque balayage des lignes 10–18 coûte au plus $O(n)$. Le reste prend $O(n+m+|A^*|)$, remise à zéro comprise. Comme $A\subseteq A^*$, le temps total vérifie

$$\boxed{T=O\bigl(n(1+d)\bigr)}$$

**4.** Répartissons les sommets en deux niveaux de tailles aussi proches que possible. Plaçons tous les arcs du premier niveau vers le second et aucun autre. Il n’y a aucun chemin de longueur deux. Tous les arcs sont irréductibles et

$$\boxed{d=\lfloor n/2\rfloor\lceil n/2\rceil}$$

Ce nombre est d’ordre quadratique. **Aucun exposant strictement inférieur à 2 ne convient.**

> [!PIEGE]
> Le tri des listes intervient dans l’analyse du coût. Si l’on lit le fils 3 avant le fils 2 dans le triangle d’arcs $1\to 2$, $2\to 3$ et $1\to 3$, on explore inutilement la liste de 3. La réunion finale reste correcte.

### Q1.5

> [!INDICATION]
> Pour construire les chaînes, exploiter l’ordre des listes. Si deux chaînes pouvaient se réunir, examiner le premier passage de l’une à l’autre sur le chemin de leur réunion.

> [!INDICATION]
> Sur une chaîne, que sait-on des sommets qui suivent un sommet accessible ? Pour comprendre le rôle de $A^-$, considérer un chemin de longueur maximale entre deux sommets fixés.

> [!INDICATION]
> Dans la boucle sur les fils de $i$, distinguer ce qu’on atteint en empruntant un premier arc de ce qu’on atteint en restant sur place. À quel moment introduire la contribution de $i$ lui-même ?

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

**Cas de chaînes entrelacées.** Vérifier seulement que la fin d’une chaîne ne rejoint pas le début d’une autre laisse de côté les entrelacements. Avec les arcs $1\to 3$, $1\to 2$ et $2\to 3$, les listes `[1,3]` et `[2]` se réunissent en un chemin. Le choix du plus petit fils libre évite précisément cette situation. La condition demandée porte sur les paires de chaînes, sans exiger le moins de chaînes possible.

**2(a).** Entre deux sommets distincts reliés par un chemin, choisissons un chemin de longueur maximale. Il existe car les indices augmentent strictement. Chacun de ses arcs appartient à $A^-$, sinon le remplacer par un détour allongerait le chemin.

Notons $C[j]$ l’indice de la chaîne contenant $j$. Le minimum $R(h,i)$ est le plus petit indice d’un sommet de $S_h$ accessible depuis $i$. Il vaut $n+1$ si aucun ne l’est. Sur la chaîne $S_h$, le premier sommet atteint donne accès à tous les suivants. Si $i\in S_h$, la réflexivité et l’ordre croissant donnent

$$\boxed{R(h,i)=i}$$

Sinon, chaque sommet accessible de $S_h$ peut être atteint en commençant par un arc irréductible. Réciproquement, tout sommet accessible depuis un tel fils est accessible depuis $i$. Avec la convention $\min\varnothing=n+1$, il vient

$$\boxed{R(h,i)=\min_{(i,j)\in A^-} R(h,j)}$$

**Exemple.** Supposons qu’une chaîne se lise `[2,5,8]`. Depuis un sommet qui atteint 5 sans atteindre 2, le minimum mémorisé est 5. Il représente à lui seul les deux sommets 5 et 8. Le nombre $n+1$ représente un suffixe vide et ne gêne aucun minimum.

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

**Pourquoi attendre pour ajouter le sommet de départ ?** Sur la chaîne `[1,2]` avec pour seul arc $1\to 2$, inscrire 1 dans la case de sa chaîne avant le test ferait comparer 2 à 1. L’algorithme rejetterait l’unique arc irréductible. On reporte donc le cas réflexif après la boucle. L’égalité $j=r$ doit elle aussi être traitée avec soin. Elle signifie que $j$ est déjà atteint.

**3.** On calcule les chaînes puis les minima. En parcourant chaque chaîne une fois, on mémorise pour chaque sommet $v$ la référence à la sous-liste qui commence en $v$. Pour chaque origine $i$, on part d’une liste vide. Pour chaque chaîne dont le minimum $R(h,i)$ est au plus $n$, on lit la sous-liste qui commence à ce minimum et on préfixe ses éléments à la liste de $i$.

Les suffixes donnent tous les sommets accessibles et sont disjoints, donc il n’y a ni oubli ni répétition. On examine $nk$ minima et on effectue exactement $|A^*|$ ajouts. **Le temps total**, construction des chaînes comprise, est

$$\boxed{T_{\mathrm{fermeture}}=O\bigl(m+k(n+d)+|A^*|\bigr)}$$

> [!METHODE]
> Distinguer le coût du calcul des minima de celui de l’écriture des listes. Sur un chemin de $n$ sommets, une seule chaîne suffit et les minima se calculent en temps linéaire. Les listes explicites contiennent pourtant au total $n(n+1)/2$ éléments.

## 2 — Fonctions booléennes et circuits booléens

On part des seize tables à deux variables pour dégager deux opérations utiles, puis on les retrouve dans des circuits à davantage d’entrées. Le point délicat est de réaliser les substitutions avec des arcs autorisés.

**Rappel de cours.** Le XOR est l’addition modulo 2. Une fonction affine est une somme de variables distinctes et d’une constante pour cette addition. Deux occurrences d’une même variable s’annulent. Dans la notation de l’énoncé, $u^1=u$ et $u^0=\neg u$. Ainsi le littéral $u^a$ vaut 1 exactement lorsque $u=a$.

### Q2.1

> [!INDICATION]
> Écrire les quatre lignes de la table d’une conjonction de littéraux. Suivre l’effet d’une négation du résultat sur le nombre de cases vraies.

> [!INDICATION]
> Pour les fonctions affines, classer les supports possibles du XOR suivant leur cardinal.

#### Solution

**1.** La conjonction $x_1^a\wedge x_2^b$ vaut 1 sur le seul couple $(a,b)$. Avec le signe de sortie $c$, la valeur en cette case est $c$ et les trois autres valeurs sont $\neg c$. Réciproquement, la case exceptionnelle et sa valeur déterminent les trois paramètres. **Les huit tables ayant un seul 1 ou un seul 0 sont exactement celles de type ET.**

Les fonctions de **type XOR** sont le OU exclusif $x_1\oplus x_2$ et son complément $\neg(x_1\oplus x_2)$. Chacune vaut 1 pour deux couples. **Aucune fonction n’est des deux types.**

**2.** Puisque $\neg u=1\oplus u$, ces deux dernières fonctions sont affines de support $\{1,2\}$. Le support vide et les deux singletons donnent les six autres fonctions affines, à savoir **les deux constantes, les deux projections et leurs deux négations**.

Les quatre valeurs d’une table, lues dans l’ordre $00,01,10,11$, suffisent pour vérifier le classement.

```text
Classe       Tables                                  Effectif
Constantes   0000 1111                                      2
Type ET      0001 0010 0100 1000 1110 1101 1011 0111        8
Littéraux    0011 1100 0101 1010                            4
Type XOR     0110 1001                                      2
```

En particulier, le OU appartient au type ET puisque sa table a un seul 0. Cette classification sera utile pour reconnaître les portes qui dépendent effectivement de leurs deux parents.

**3.** Lorsque $x_1=\neg a$, le premier littéral est faux, quel que soit $x_2$. On en déduit

$$\boxed{(x_1^a\wedge x_2^b)^c=\neg c}$$

Lorsque $x_1=x_2$, le XOR avant application du signe vaut 0. Par conséquent,

$$\boxed{(x_1\oplus x_2)^a=\neg a}$$

> [!PIEGE]
> Un exposant nul complémente le bit. En particulier, $0^0$ vaut 1 avec la convention de ce sujet.

### Q2.2

> [!INDICATION]
> Pour la récurrence, couper la table en deux suivant la dernière variable. Si les deux moitiés sont affines, comparer les variables qui interviennent dans leurs expressions.

> [!INDICATION]
> Pour la monotonie, relier deux points comparables du cube par une suite de changements portant chacun sur un seul bit.

#### Solution

**1.** À deux variables, les huit fonctions affines ont des tables distinctes à nombre pair de 1. Les huit autres sont de type ET par Q2.1. Cela initialise la récurrence.

Supposons $n>2$ et la propriété établie au rang précédent. Pour chacun des deux bits possibles, notons $f_b$ la restriction à $x_n=b$. On la voit comme une fonction des $n-1$ premières variables. Si l’une des deux restrictions est non affine, on lui applique l’hypothèse de récurrence et on conserve la valeur de $x_n$ utilisée.

Sinon, écrivons les deux restrictions sous la forme

$$f_b(y)=c_b\oplus\bigoplus_{i\in S_b}y_i$$

Si les supports coïncidaient, on aurait

$$f(y,x_n)=f_0(y)\oplus\bigl((c_0\oplus c_1)\wedge x_n\bigr)$$

Le dernier terme étant nul ou égal à $x_n$, la fonction serait affine. Il existe donc un indice $i$ dans un seul des deux supports. Fixons à zéro toutes les variables sauf $x_i$ et $x_n$. Pour l’une des valeurs de $x_n$, la restriction est constante en $x_i$. Pour l’autre, elle est un littéral de $x_i$. Sa table à quatre cases contient donc un ou trois 1. **La spécialisation est de la forme $(x_i^a\wedge x_n^b)^c$**, ce qui achève la récurrence.

**Pourquoi comparer les supports ?** Une différence entre les termes constants des deux tranches se traduit simplement par l’ajout de $x_n$ dans une somme modulo 2. En revanche, si une variable apparaît dans une tranche seulement, son effet est commandé par $x_n$. Prenons par exemple les tranches $y_1\oplus y_2$ et $1\oplus y_2$. Elles deviennent $y_1$ et 1 après fixation de $y_2$ à zéro. La table restante est celle du OU.

**2.** La non-monotonie donne deux points $u\le v$ avec $f(u)=1$ et $f(v)=0$. Passons de $u$ à $v$ en changeant une à une les coordonnées qui diffèrent, toutes de 0 vers 1. Sur au moins un pas, la valeur de $f$ tombe de 1 à 0. Fixons toutes les coordonnées communes aux deux extrémités de ce pas. Si $i$ est la coordonnée modifiée, la spécialisation vérifie

$$\boxed{f'(x)=\neg x_i}$$

> [!METHODE]
> Un défaut de monotonie peut porter sur deux points éloignés. La décomposition en pas élémentaires le ramène à une arête du cube. La fonction sur cette arête est alors déterminée par deux valeurs seulement.

### Q2.3

> [!INDICATION]
> Lire le dessin en remontant depuis le double cercle. Décrire ensuite le résultat en fonction du nombre de bits égaux à 1.

> [!INDICATION]
> Pour reconnaître un mot donné, traiter séparément deux moitiés de tailles aussi proches que possible. Pour une fonction quelconque, partir des lignes vraies de sa table.

#### Solution

**1.** Le ET de gauche reçoit les entrées 1 et 2. Le OU de droite reçoit les mêmes entrées et son résultat est combiné par un ET avec l’entrée 3. Le OU doublement entouré calcule

$$\boxed{h(x)=(x_1\wedge x_2)\vee\bigl(x_3\wedge(x_1\vee x_2)\bigr)}$$

C’est **la majorité de trois bits**. La sortie vaut 1 dès que deux au moins des trois bits valent 1, et seulement alors.

**Rappel de cours.** Une entrée ne coûte aucune porte. La taille compte chaque sommet interne une fois, même si sa valeur est utilisée à plusieurs endroits. La profondeur est la longueur d’un plus long chemin. Pour une porte, on ajoute 1 au maximum des profondeurs de ses parents. Sur le dessin, le chemin qui passe par le OU de droite, le ET voisin et le OU final est de longueur 3.

**2.** Pour le mot fixé $x$, chaque bit de $x'$ est testé par le littéral qui vaut 1 lorsqu’il coïncide avec le bit attendu. En prenant la conjonction sur les $n$ positions, on obtient

$$\boxed{f_x(x')=\bigwedge_i(x'_i)^{x_i}}$$

Un bloc de longueur 1 demande au plus une négation. Pour un bloc plus long, on coupe en deux blocs de tailles $\lfloor n/2\rfloor$ et $\lceil n/2\rceil$, on réalise leurs tests en parallèle et on les relie par un ET. L’égalité des mots équivaut à celle des deux paires de blocs. Un arbre binaire à $n$ feuilles ainsi construit comporte $n-1$ portes ET et sa hauteur est au plus $\lceil\log_2 n\rceil$. Avec au plus $n$ négations, **la taille est $O(n)$ et la profondeur $O(\log n)$**.

En effet, après $r$ divisions sur une branche, il reste au plus $\lceil n/2^r\rceil$ bits à tester. Quant au nombre de ET, chaque combinaison fait diminuer d’une unité le nombre de résultats partiels, de $n$ à 1. Pour huit bits, les sept ET se répartissent sur trois niveaux de quatre, deux puis une porte.

**3.** Soit $P$ l’ensemble des mots où $f$ vaut 1 et posons $p=|P|$. Si $p=0$, une porte constante $\mathbf 0$ appliquée à la première entrée suffit. Sinon, parmi tous les mots $x$, seul $x=x'$ donne un test positif. On obtient donc

$$\boxed{f(x')=\bigvee_{x\in P} f_x(x')}$$

On partage les négations des entrées et on réunit les tests par un arbre équilibré de OU. Il y a au plus $n$ négations, $p(n-1)$ portes ET et $p-1$ portes OU. En notant $T$ la taille et $H$ la profondeur de ce circuit pour $p>0$, on obtient

$$T\le np+n-1$$

$$H\le 1+\lceil\log_2 n\rceil+\lceil\log_2 p\rceil$$

Comme $p\le 2^n$, **toute fonction est calculable avec une taille $O(n2^n)$ et une profondeur $O(n)$**.

> [!METHODE]
> Pour des sous-circuits parallèles disjoints, les tailles s’additionnent et les profondeurs se comparent par un maximum. À l’inverse, les niveaux d’un arbre placé après les tests s’ajoutent à la profondeur de ces tests. Le cas $p=1$ ne demande aucune porte OU.

### Q2.4

> [!INDICATION]
> Pour la nécessité, chercher ce qui se transmet de porte en porte lorsque l’une des cinq premières conditions échoue. Pour la sixième, raisonner sur un circuit qui n’a qu’une entrée.

> [!INDICATION]
> Avant de composer des fonctions, vérifier comment une même valeur peut arriver à plusieurs places d’une porte dont les parents doivent être distincts et rangés par numéro.

> [!INDICATION]
> Examiner les valeurs diagonales des témoins de (i) et (ii). Une fois la négation disponible, exploiter deux mots complémentaires qui témoignent de l’échec de l’auto-adjonction.

#### Solution

**1.** La question précédente établit la complétude de $\{\mathbf 0,\mathbf 1,\vee,\wedge,\neg\}$. On peut réaliser $\mathbf 0$ par $x\wedge\neg x$, puis $\mathbf 1$ par négation. La loi de De Morgan donne

$$u\vee v=\neg(\neg u\wedge\neg v)$$

Deux négations successives fournissent au besoin une copie d’un signal sur un nouveau sommet. Ainsi **$\{\wedge,\neg\}$ est complet et minimal pour l’inclusion**. Sans la négation, tout circuit est monotone. Sans la conjonction, chaque sommet dépend d’au plus une entrée.

**Rappel de cours.** Une famille complète permet de produire toute fonction booléenne, quelle que soit son arité positive. Pour la minimalité par inclusion, il suffit de montrer que la suppression de chaque membre de la famille fait perdre cette propriété.

Dans ce modèle, une porte binaire a deux parents distincts puisque les arcs forment un ensemble. Avec une seule entrée, il est impossible de construire une première porte si la famille ne contient que des fonctions binaires. En particulier, la recette habituelle qui relie deux fois une entrée à un même NON-ET ne respecte pas le modèle.

**2(a). Nécessité.** Les projections d’entrée préservent 0 et 1, sont monotones, auto-adjointes et affines. Chacune de ces cinq propriétés est stable par composition.

- La conservation de 0 ou de 1 se transmet en évaluant toutes les entrées au bit considéré.
- Pour la monotonie, des arguments ordonnés fournissent des résultats intermédiaires ordonnés, puis des sorties ordonnées.
- Pour l’auto-adjonction, complémenter toutes les entrées complémente chaque argument de la porte suivante, donc aussi son résultat.
- Pour l’affinité, substituer des sommes modulo 2 à des variables redonne une somme de ce type après annulation des paires.

Si (i), (ii), (iii), (iv) ou (v) échouait, tous les sommets vérifieraient par récurrence topologique la propriété correspondante. Or $\mathbf 1$ ne préserve pas 0, $\mathbf 0$ ne préserve pas 1, la négation n’est pas monotone, une constante n’est pas auto-adjointe et le ET n’est pas affine. **Les cinq conditions sont nécessaires.**

Pour (vi), la complétude donne un circuit à une entrée calculant la négation. Son résultat est interne. En faisant suivre ce circuit d’un second exemplaire alimenté par ce résultat, on obtient **l’identité sur un sommet interne**.

**2(b). Suffisance.** Grâce à (vi), on peut recopier une valeur déjà calculée en remplaçant l’unique entrée du circuit d’identité par le sommet qui porte cette valeur. Pour alimenter une porte d’arité $r$, on ajoute $r$ copies disjointes de la partie interne de ce circuit, dans l’ordre des arguments souhaité. Leurs résultats sont distincts et numérotés dans cet ordre, y compris lorsque plusieurs arguments doivent être égaux. On peut donc réaliser les compositions et les identifications de variables qui suivent.

Par exemple, supposons que le sommet de $u$ précède celui de $v$ et qu’on veuille calculer $g(v,u,v)$. On crée successivement trois sommets portant $v$, puis $u$, puis $v$. La lecture des parents par numéro croissant donne exactement les arguments demandés. Le nombre de portes ajoutées n’est pas contraint dans cette question.

**Négation.** Soient $p$ et $q$ des témoins de (i) et (ii). La diagonale d’une fonction $g$ est l’application $t\mapsto g(t,\ldots,t)$. Celle de $p$ vaut 1 en 0, donc c’est la négation ou la constante 1. Celle de $q$ vaut 0 en 1, donc c’est la négation ou la constante 0. Si aucune ne donne la négation, les deux constantes sont disponibles. On peut alors réaliser la spécialisation de Q2.2.2 sur un témoin de (iii). **Dans tous les cas, on sait calculer NON.**

**Constantes.** Pour un témoin $g$ de (iv), il existe un mot $a$ tel que $g(a)=g(\neg a)$, car les valeurs sont binaires. Pour le $j$-ième argument, envoyons $t$ si $a_j=0$. Dans le cas contraire, envoyons $\neg t$. La porte reçoit $a$ pour $t=0$, et son complément pour $t=1$. Sa sortie est donc constante. En la niant, on obtient l’autre constante. **Les deux constantes unaires sont réalisables.**

**Conjonction.** On applique Q2.2.1 au témoin non affine de (v), dont l’arité est au moins deux puisque toute fonction unaire est affine. Les constantes réalisent la spécialisation. Le circuit obtenu calcule $(u^a\wedge v^b)^c$. Chaque signe étant involutif, on applique les mêmes signes aux entrées et au résultat pour retrouver $u\wedge v$. D’après **1**, on dispose ainsi d’une famille complète. **Les conditions (i) à (vi) sont nécessaires et suffisantes.**

> [!PIEGE]
> Les étapes de la réciproque sont cumulatives. Le passage par les deux mots complémentaires utilise le NON déjà obtenu. À elles seules, (iv) et (vi) ne donneraient pas les constantes. Par exemple, l’identité et le ET vérifient ces deux conditions et préservent tous deux 0 et 1.

## 3 — Bornes supérieures et bornes inférieures

On travaille sur $\Omega=\Gamma_1\cup\Gamma_2$. Toute table unaire ou binaire est donc disponible. On note $L_\Omega(f)$ la taille minimale d’un circuit calculant $f$. La taille $T$ compte les sommets internes et la profondeur $H$ compte les arcs d’un plus long chemin.

**Rappel de cours.** Pour une borne supérieure, il suffit d’exhiber un circuit et d’évaluer sa taille. Une borne inférieure doit s’appliquer à tous les circuits qui calculent la fonction. On peut alors partir d’un circuit optimal et montrer que sa structure est contrainte, ou compter les fonctions accessibles avec un budget de portes fixé. Les logarithmes de cette partie sont en base 2.

### Q3.1

> [!INDICATION]
> Interpréter le facteur $I_n$ comme la possibilité de rester sur place à une étape. Quelle longueur suffit si l’on choisit un plus court chemin ?

> [!INDICATION]
> Pour construire le circuit, déterminer ce que devient la longueur accessible lorsqu’on élève la matrice au carré. Séparer les calculs simultanés de ceux qui dépendent du résultat précédent.

#### Solution

**1.** Posons $B=I_n+X$. **Le coefficient $(B^m)_{ij}$ vaut 1 exactement lorsque les deux indices sont égaux ou qu’un chemin de longueur au plus $m$ relie le premier sommet au second.**

Pour $m=0$, c’est la définition de l’identité. Au rang suivant, le produit fait intervenir les $n$ sommets intermédiaires possibles.

$$(B^{m+1})_{ij}=\bigvee_{\ell}\bigl(B_{i\ell}\wedge(B^m)_{\ell j}\bigr)$$

Un terme vrai permet soit de rester en $i$, soit de suivre l’arc $(i,\ell)$. Par l’hypothèse de récurrence, on peut ensuite atteindre $j$ en au plus $m$ arcs. Réciproquement, on décompose tout trajet admissible de cette manière, en restant sur place pour un trajet sans arc.

**Rappel de cours.** Dans un produit booléen, le OU exprime l’existence d’un indice intermédiaire et le ET exige que les deux étapes soient possibles. Par exemple, pour le chemin $1\to 2\to 3$ sans autre arc, on obtient

$$B=\begin{pmatrix}1&1&0\\0&1&1\\0&0&1\end{pmatrix}$$

$$B^2=\begin{pmatrix}1&1&1\\0&1&1\\0&0&1\end{pmatrix}$$

Le coefficient en position $(1,3)$ devient vrai grâce à l’intermédiaire 2. Les arcs de longueur 1 restent présents grâce à la diagonale.

**2.** Un plus court chemin entre sommets distincts ne répète aucun sommet, car on pourrait supprimer le segment entre deux occurrences. Sa longueur est donc au plus $n-1$, même si le graphe a des cycles.

Pour $n\ge 2$, on produit $B$ à partir des $n^2$ entrées en remplaçant chaque terme diagonal par un 1 fourni par une porte constante. Puis on effectue $q=\lceil\log_2 n\rceil$ élévations au carré. Après $r$ étapes, la matrice obtenue est $B^{2^r}$ par associativité du produit booléen, qui découle de la distributivité de la conjonction sur la disjonction. Puisque $2^q\ge n-1$, chaque coefficient final calcule $\mathrm{Acc}_{i,j}$.

Un carré demande pour chaque coefficient au plus $n$ ET en parallèle, suivis de $n-1$ OU en arbre équilibré. Si deux opérandes d’un ET proviennent du même sommet, on utilise une identité unaire pour ce terme, puisque $u\wedge u=u$. On peut ainsi produire chaque terme sur un sommet distinct. Les $n^2$ coefficients sont calculés simultanément à partir de la même matrice intermédiaire.

Pour un carré, le nombre de portes est donc au plus $n^2(2n-1)$ et l’augmentation de profondeur au plus $1+\lceil\log_2 n\rceil$. Chaque étage lit la matrice produite par l’étage précédent. Les circuits qui ont servi à produire celle-ci sont partagés entre tous les coefficients.

À raison de $O(n^3)$ portes et de $O(\log n)$ niveaux par carré, on obtient

$$\boxed{T=O(n^3\log n)}$$

$$\boxed{H=O\bigl((\log n)^2\bigr)}$$

Pour $n=1$, l’unique fonction d’accessibilité est la constante 1.

> [!PIEGE]
> Un OU de $n$ termes n’est pas une porte de la base $\Omega$. Le calcul en arbre est indispensable pour conserver une profondeur logarithmique par produit.

### Q3.2

> [!INDICATION]
> Compter les arcs une fois par leur origine et une fois par leur extrémité. Dans le premier comptage, isoler les sorties et les sommets ayant plusieurs fils.

> [!INDICATION]
> Pour l’optimalité, essayer de supprimer un sommet qui répète un calcul déjà disponible. Examiner le cas où un de ses fils recevrait alors deux fois le même signal.

> [!INDICATION]
> Une négation intermédiaire peut être absorbée dans la table de toute porte qui la lit. Reste à examiner ce qui se passe si ce signal fournit lui-même le résultat.

#### Solution

**1.** Notons $q$ le nombre de sommets internes. La somme des degrés entrants est au plus $2q$. Parmi les $n+q$ sommets, les $m$ sorties ne fournissent aucun arc. Tous les autres en fournissent au moins un, et les $p$ sommets de degré sortant au moins deux en fournissent au moins un de plus. Ainsi

$$|A|\ge n+q-m+p$$

$$|A|\le 2q$$

Par comparaison,

$$\boxed{q\ge n-m+p}$$

Un arbre binaire à $n$ entrées et une sortie atteint la borne avec $n-1$ portes et aucun branchement vers plusieurs fils. Dans le double comptage, chaque sommet qui diffuse son résultat vers deux fils augmente d’au moins une unité le nombre minimal d’arcs à recevoir.

**2(a).** Supposons que deux sommets distincts calculent la même fonction. Le plus tardif est interne, puisque les entrées viennent en premier et calculent des projections distinctes. Remplaçons-le chez tous ses fils par le plus ancien. L’ordre topologique reste respecté. Si l’ordre des parents change, on permute les arguments de la table. Si deux parents se confondent, on remplace la table binaire $g$ par la table unaire $u\mapsto g(u,u)$. Ces opérations sont permises sur $\Omega$.

On peut alors supprimer le sommet le plus tardif, quitte à prendre le plus ancien comme résultat. Cela contredit l’optimalité. **Les fonctions calculées aux différents sommets sont deux à deux distinctes.**

Il existe donc un unique sommet $s_f$ qui calcule $f$. Gardons toutes les entrées, ce sommet et ses ancêtres. Cela suffit à calculer $f$, donc aucun sommet interne n’a pu disparaître. Un fils de $s_f$ ne saurait en être un ancêtre, car le graphe est sans cycle. Ainsi **$s_f$ est une sortie et il y a au plus une sortie interne**. Si $s_f$ est une entrée, aucune porte n’est nécessaire.

**2(b).** D’après Q2.1, les tables binaires qui ne sont ni de type ET ni de type XOR se réduisent à des constantes ou à des littéraux. Parcourons le circuit par ordre topologique. On représente chaque signal par une constante ou par un sommet du nouveau circuit, accompagné d’un signe indiquant une éventuelle négation.

- Une entrée est représentée par elle-même. Une porte unaire ou une des tables binaires dégénérées ci-dessus se traite en modifiant la représentation, sans créer de porte.
- Si un parent représente une constante ou si les deux parents utilisent le même sommet, le résultat est encore constant ou fonction d’un seul bit. On fait de même.
- Dans tous les autres cas, on crée une porte binaire dont la table incorpore les signes et l’ordre des deux parents.

Par exemple, supposons que les valeurs attendues soient $\neg u$ et $v$ et que le second sommet porte le plus petit numéro. La table choisie est alors $(a,b)\mapsto g(\neg b,a)$. Si les deux valeurs attendues sont $u$ et $\neg u$, il suffit d’examiner les deux valeurs de $g(u,\neg u)$. L’hypothèse sur la base $\Omega$ autorise ces changements de table.

Le résultat n’est pas constant. S’il est représenté par une entrée, le signe est positif puisque $f$ n’est pas une projection niée. S’il est représenté par une porte avec signe négatif, on ne conserve que ses ancêtres et cette porte, puis on complémente sa table. Aucun sommet supplémentaire n’est nécessaire. Les $k$ portes mentionnées dans l’énoncé ont toutes été économisées, d’où

$$\boxed{L_\Omega(f)+k\le \operatorname{taille}(C)}$$

**L’égalité est possible.** Une identité appliquée à $x_1$, suivie d’un ET avec $x_2$, donne un circuit de taille 2 avec $k=1$. Une porte suffit pour calculer cette conjonction, et aucune entrée seule ne la calcule. La lecture stricte de « plus petit que » serait donc fausse.

> [!METHODE]
> Dans un circuit optimal calculant une fonction qui dépend d’au moins deux variables, cette inégalité impose $k=0$. En particulier, toute porte interne est binaire et dépend réellement de ses deux arguments. Ce fait réduit le nombre de cas en Q3.3.

### Q3.3

> [!INDICATION]
> Que vaut la sortie à une adresse garantie différente de $i$ lorsque l’on modifie $x_i$ ? Lire précisément ce que la définition de $A_{z-1}$ impose aux autres adresses.

> [!INDICATION]
> Chercher à rendre deux portes successivement inutiles. Dans le cas d’un fils unique, utiliser Q2.1.3 et vérifier de quelles entrées peut dépendre son autre parent.

#### Solution

Les $k$ bits d’adresse désignent l’une des $n=2^k$ données. En sommant sur les positions $\ell$ de 1 à $k$, on obtient son indice

$$\bar\alpha=1+\sum_{\ell}\alpha_\ell 2^{\ell-1}$$

Pour $f\in A_z$, il existe un ensemble $Z$ de $z$ adresses garanties. Cela signifie que la sortie vaut $x_{\bar\alpha}$ pour toutes les données dès que $\bar\alpha\in Z$. Choisissons $i\in Z$. En sélectionnant successivement les adresses de $Z$, on voit que $f$ dépend de chacune des données correspondantes. Comme $z\ge 2$, elle n’est ni constante ni une projection niée. Dans un circuit optimal, Q3.2.2(b) impose alors que toutes les portes soient de type ET ou XOR. L’entrée $x_i$ a au moins un fils.

**Principe de la fixation.** On impose à $x_i$ une valeur déterminée par les autres entrées et on appelle $f'$ la fonction obtenue, en gardant les $k+n$ entrées formelles. Pour toute adresse de $Z\setminus\{i\}$, la sortie était $x_{\bar\alpha}$ quelle que soit la valeur de $x_i$. Elle le reste. Ainsi $f'\in A_{z-1}$. Une adresse conservée suffit à exclure une constante ou une projection niée, puisque la sortie à cette adresse est un bit de donnée libre avec son signe positif.

L’entier $\bar\alpha$ est numéroté à partir de 1 et le premier bit d’adresse est le moins significatif. La condition sur $A_z$ porte sur toutes les données possibles pour les $z$ adresses de $Z$. Ailleurs, elle n’impose aucune sortie. C’est cette liberté qui permet de choisir la valeur de $x_i$ séparément pour chaque affectation des autres bits.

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

Pour vérifier ce dernier argument, les deux valeurs de sortie possibles quand $t$ varie sont $x_1$ et $v\oplus b$. On peut choisir ces deux valeurs indépendamment. Laissons maintenant varier $x_1$. Le choix $t=0$ transmet ce bit et $t=1$ permet de choisir l’une ou l’autre constante au moyen de $v$. Si l’on laisse varier $v$, les deux rôles s’échangent.

Dans ce même exemple, le choix $x_2=x_1\oplus v$ annule le XOR intérieur qui reçoit $x_2$. La sortie devient simplement $x_1$, ce qui convient à la première adresse.

> [!PIEGE]
> Un XOR avec une entrée constante peut encore transmettre son autre entrée, éventuellement niée. Pour gagner la porte suivante, il faut justifier que le signal qui lui arrive est devenu constant.

### Q3.4

> [!INDICATION]
> Raisonner par l’absurde sur les deux chemins avant leur première rencontre. Après fixation des autres variables, quelle information sur $x_i$ et $x_j$ peut encore parvenir au résultat ?

> [!INDICATION]
> Partir de chaque entrée concernée et avancer tant que le chemin est forcé. Comparer les premiers sommets où un choix devient possible, puis refaire le comptage de Q3.2.

> [!INDICATION]
> Pour $f_c$, faire varier le nombre de 1 parmi les $n-2$ bits fixés. Vérifier séparément les valeurs extrêmes de $c$.

#### Solution

**1.** Soient $i,j$ deux indices distincts de $Z$. Le sujet donne pour ces deux variables une spécialisation de type ET et une autre de type XOR. Dans un circuit optimal, prenons deux chemins des entrées $i$ et $j$ au sommet résultat $s_f$. Notons $s$ leur premier sommet commun. Supposons qu’avant $s$ aucun des deux chemins ne contienne de sommet de degré sortant au moins deux. Chaque chemin est alors forcé jusqu’à $s$. Les deux prédécesseurs immédiats de $s$ sur ces chemins sont distincts et constituent ses deux seuls parents.

Une fois les autres variables fixées, le premier parent dépend au plus de $x_i$, et le second au plus de $x_j$. En effet, l’influence de l’autre entrée ne peut quitter son propre chemin avant $s$. Toute influence des deux variables sur la sortie passe par $s$. En remplaçant le signal en $s$ par un bit libre, la suite du circuit calcule donc une fonction unaire de ce bit. À permutation des arguments près, chaque fonction spécialisée s’écrit donc

$$f_{\mathrm{sp}}(x_i,x_j)=D\bigl(g(s)(U(x_i),V(x_j))\bigr)$$

où $U,V,D$ sont unaires. Les deux variables restent essentielles pour chacune des spécialisations imposées. Aucune des trois fonctions unaires n’est donc constante. Ce sont des identités ou des négations.

Si $s$ est déjà la sortie, on prend simplement $D$ égale à l’identité. S’il existe plusieurs chemins entre $s$ et la sortie, ils transportent tous de l’information issue du même bit, les autres entrées étant fixées. Cela suffit pour que $D$ soit unaire.

Nier des arguments permute les cases de la table et nier la sortie échange les 0 et les 1. Le nombre de 1 reste donc de même parité que pour la table fixe de $g(s)$. Or il est impair pour le type ET et pair pour le type XOR. Cette contradiction prouve **l’existence d’un sommet de degré sortant au moins deux, d’indice strictement inférieur à celui de $s$, sur l’un des deux chemins.**

**2.** Chaque variable de $Z$ est essentielle par les spécialisations, donc son entrée possède un chemin vers $s_f$. Au plus une de ces entrées peut avoir un chemin sans branchement, sinon deux tels chemins contrediraient **1**. On peut donc retenir $|Z|-1$ entrées pour lesquelles tout chemin vers $s_f$ rencontre un branchement.

Depuis chacune, suivons le chemin tant que le fils est unique. Le premier sommet de degré sortant au moins deux, éventuellement l’entrée elle-même, est commun à tous les chemins issus de cette entrée vers $s_f$. Si deux premiers branchements coïncidaient, les deux chemins se rencontreraient au plus tard en ce sommet, sans branchement strictement avant leur première rencontre. C’est encore contraire à **1**. **Les $|Z|-1$ sommets ainsi choisis sont distincts.**

Retirons les entrées isolées. Il reste au moins $|Z|$ entrées et une seule sortie, le résultat interne $s_f$ d’après Q3.2.2(a). Le nombre de sommets internes n’a pas changé. Avec au moins $|Z|-1$ branchements, Q3.2.1 donne

$$\boxed{L_\Omega(f)\ge 2|Z|-2}$$

**Pourquoi retirer les entrées isolées ?** Dans le comptage de Q3.2.1, une entrée isolée compterait aussi comme sortie. La retirer fait baisser les deux effectifs d’une unité et laisse leur différence inchangée. L’unicité de la sortie interne permet alors de prendre exactement une sortie dans le graphe réduit.

**3.** La fonction $f_c$ teste si le nombre de bits égaux à 1 est exactement $c$. Prenons pour $Z$ l’ensemble des $n$ indices. Pour deux indices distincts $i,j$, fixons les $n-2$ autres bits en donnant la valeur 1 à exactement $c-1$ d’entre eux. C’est possible pour tout $c$ de 1 à $n-1$. Il faut alors qu’un seul des deux bits libres vaille 1. La restriction est donc $x_i\oplus x_j$.

Si $c\le n-2$, on peut aussi fixer les autres bits à un poids total de $c$. On obtient $\neg x_i\wedge\neg x_j$. Si $c=n-1$, on choisit un poids de $c-2$, ce qui est possible car $n\ge 3$. On obtient alors $x_i\wedge x_j$. La seconde restriction est toujours de type ET. Ainsi

$$\boxed{L_\Omega(f_c)\ge 2n-2}$$

Pour $n=3$, il ne reste qu’un bit à fixer. Avec $c=1$, le choix 0 donne le XOR et le choix 1 impose deux zéros. Avec $c=2$, le choix 1 donne le XOR et le choix 0 impose deux uns. Ces deux essais contrôlent les cas limites de la construction.

### Q3.5

> [!INDICATION]
> Comparer le nombre de tables de vérité au nombre de descriptions de circuits. Dans une description, préciser les parents, la table de chaque porte et le sommet qui fournit la réponse.

> [!INDICATION]
> Après passage au logarithme, conserver la dépendance en $n$ du dénominateur du seuil. Une majoration trop large du nombre de sommets ferait perdre l’inégalité stricte.

#### Solution

Il y a $2^n$ mots d’entrée, pour chacun desquels on choisit indépendamment un bit. D’où

$$|\Gamma_n|=2^{2^n}$$

Posons $L=\lfloor 2^{n-1}/n\rfloor$ et $N=n+L$. Tout circuit de taille au plus $L$ peut être complété à cette taille par des portes identité inutilisées, en gardant son sommet résultat.

Numérotons les portes par ordre topologique après les entrées. Chaque porte unaire offre au plus $4N$ choix de parent et de table. Pour une porte binaire, la paire des parents détermine aussi leur ordre de lecture. Le nombre total de choix pour une porte est donc majoré par

$$4N+16\binom{N}{2}\le 8N^2$$

Avec au plus $N$ choix de sommet résultat, le nombre $M$ de fonctions calculées avec au plus $L$ portes vérifie

$$M\le N(8N^2)^L$$

**Pourquoi ce décompte est-il suffisant ?** Une table unaire a deux cases, donc quatre remplissages possibles. Une table binaire a quatre cases, donc seize remplissages. On a autorisé comme parents des sommets qui ne sont pas encore disponibles et compté plusieurs fois certaines fonctions. Ces excès augmentent le majorant, ce qui reste compatible avec la preuve cherchée.

Pour $n$ assez grand, $n^2<2^{n-1}$, donc $N\le 2^n/n$. On en déduit successivement

$$\log_2 N\le n-\log_2 n$$

$$\log_2 M\le n+\frac{2^{n-1}}{n}\bigl(3+2n-2\log_2 n\bigr)$$

En isolant le terme dominant, il vient

$$2^n-\log_2 M\ge \frac{2^{n-1}}{n}(2\log_2 n-3)-n$$

Pour $n$ assez grand, le facteur $2\log_2 n-3$ est au moins 1 et $2^{n-1}/n>n$. Le membre de droite est donc strictement positif. Il existe une fonction $f_n$ absente de ce dénombrement. Sa taille minimale est au moins $L+1$, d’où

$$\boxed{L_\Omega(f_n)>\frac{2^{n-1}}{n}}$$

> [!PIEGE]
> Remplacer $N$ par $2^n$ dans le décompte laisserait le terme positif issu des tables sans compensation. Le gain de $\log_2 n$ sur le codage de chaque parent fournit précisément la marge nécessaire. Le raisonnement prouve l’existence d’une fonction difficile sans en désigner une particulière.

## Bilan

**Trois raisonnements à savoir refaire.**

- **Choisir le sens d’un parcours.** Pour numéroter les sommets, on attend que leurs parents soient traités. Pour connaître leurs descendants, on attend leurs fils. En Q1.4, l’ordre entre les fils détermine en outre les lectures de listes que l’on peut éviter.
- **Extraire une opération d’une table.** Une arête décroissante du cube donne la négation. Une table à deux variables avec un nombre impair de 1 donne un ET signé. Pour transformer ces observations en circuits, vérifier que les constantes, les signes et les copies nécessaires sont tous réalisables.
- **Choisir une preuve de borne inférieure.** En Q3.3, on perd une adresse garantie et on économise deux portes. En Q3.4, les deux types de restrictions imposent un branchement avant la première rencontre de deux chemins. On peut ainsi compter des branchements distincts. Les deux preuves aboutissent à $2n-2$ portes pour les familles étudiées. En Q3.5, le dénombrement donne une borne exponentielle pour une fonction dont on ne connaît pas la table.

**Pour s’entraîner**, reprendre le graphe de Q1.4 en inversant l’ordre de lecture des fils et relever les parcours supplémentaires. Refaire ensuite le circuit de Q3.1 en distinguant la taille d’un étage et sa profondeur. Ces deux exercices permettent de vérifier que l’on sait compter séparément le travail total et les dépendances entre calculs.

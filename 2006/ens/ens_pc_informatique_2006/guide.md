# ENS PC — Informatique 2006 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

Dans **Ordre topologique et circuits booléens**, un même graphe orienté sert à organiser un calcul, puis à établir ce que ce calcul coûte au minimum. Le sujet de PC, commun aux ENS de Paris et de Lyon, comporte quatorze questions principales. L’épreuve dure quatre heures, sans calculatrice.

- **Q1.1 à Q1.5.** L’ordre topologique permet de trier les listes de successeurs et de calculer l’accessibilité. Les premières fonctions sont courtes. La difficulté augmente quand il faut expliquer pourquoi on peut ignorer certains arcs.
- **Q2.1 à Q2.4.** Les tables à deux variables servent de point de départ pour construire des portes logiques. Le point délicat est de respecter la convention du sujet sur les arguments d’une porte.
- **Q3.1 à Q3.5.** On construit d’abord un circuit d’accessibilité, puis on cherche des limites valables pour tous les circuits possibles. Les questions 3.3 et 3.4 demandent des preuves plus longues.

**Gestion du temps.** On peut consacrer 75 minutes aux graphes, 65 aux fonctions booléennes et 90 aux bornes, en gardant 10 minutes de relecture. Si les minima de Q1.5 résistent, Q2.1 et Q2.3 offrent des points de reprise. Le dénombrement de Q3.5 est indépendant des preuves d’élimination de portes.

## 1 — Ordre topologique et applications

**Rappel de cours.** Un sommet sans parent est une entrée, un sommet sans fils une sortie. Un sommet isolé vérifie les deux définitions. Dans un ordre topologique, chaque arc va d’un rang strictement plus petit vers un rang plus grand. On pourra donc calculer une propriété à partir des parents dans l’ordre croissant, ou à partir des fils dans l’ordre décroissant.

On note $n=|S|$ et $m=|A|$. À partir de Q1.4, on pose $d=|A^-|$. Les tableaux commencent à l’indice 1. En pseudo-code, `concat(a, L)` ajoute `a` en tête de `L` en temps constant. Une boucle « pour chaque » parcourt une liste de la tête vers la fin.

### Q1.1

> [!INDICATION]
> Dans le premier dessin, chercher un chemin qui visite tous les sommets. Écrire à part les deux lignes « sommet » et « rang ».

> [!INDICATION]
> Pour prouver l’existence d’un ordre, chercher quel sommet on aurait le droit de placer en premier. Que produirait une suite de parents si l’on ne trouvait aucun tel sommet ?

#### Solution

**1.** À gauche, le chemin $3\to2\to4\to1$ impose tous les rangs. Les deux autres arcs, de 3 vers 4 et de 2 vers 1, les respectent. À droite, 1 et 2 précèdent 6, 3 et 4 précèdent 5, et 5 et 6 précèdent 7. Comme $o[i]$ donne le rang du sommet $i$, on peut prendre

$$\boxed{o_{\mathrm{gauche}}=[4,2,1,3]}$$

$$\boxed{o_{\mathrm{droite}}=[1,2,3,4,5,6,7]}$$

Sur le premier graphe, la permutation et sa lecture inverse peuvent être vérifiées l’une à partir de l’autre.

| Indice | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Rang du sommet de cet indice | 4 | 2 | 1 | 3 |
| Sommet occupant ce rang | 3 | 2 | 4 | 1 |

**2.** Dans un ordre topologique, le rang croît strictement à chaque arc, ce qui exclut tout cycle. Pour la réciproque, le graphe vide admet l’ordre vide. Un graphe fini non vide sans cycle possède une entrée. Sinon, en remontant de chaque sommet à un parent, on finirait par répéter un sommet, d’où un cycle. On retire une entrée, on ordonne par récurrence le graphe restant, toujours sans cycle, puis on place l’entrée retirée au premier rang en décalant tous les autres. Tous les arcs qui la touchent partent d’elle. **L’existence d’un ordre topologique équivaut donc à l’absence de cycle.**

**3.** La permutation $o$ indique directement où ranger chaque sommet.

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

Chaque case reçoit son unique antécédent. Création comprise, **le coût est $O(n)$**.

> [!PIEGE]
> Un ordre topologique est ici une fonction des sommets vers les rangs. Sur le premier dessin, le sommet 3 apparaît en tête du parcours, donc `o[3]` vaut 1, tandis que `Inverse(o)[1]` vaut 3. Le deuxième dessin, où l’identité convient, ne permettrait pas de déceler une inversion de convention.

### Q1.2

> [!INDICATION]
> Lire les listes comme une succession de couples origine-destination. Dans quelle liste de parents faut-il inscrire l’origine ?

> [!INDICATION]
> Pour ordonner les sommets, imaginer qu’un sommet classé disparaît du graphe. Identifier les seuls degrés entrants à modifier à cet instant.

#### Solution

**1.** On inverse les rôles de l’origine et de l’extrémité de chaque arc.

```text
Fonction Parents(t)
    n ← taille(t)
    u ← CréerTableau(nil, n)
    Pour i de 1 à n Faire
        Pour chaque j dans t[i] Faire
            u[j] ← concat(i, u[j])
        Fin Pour
    Fin Pour
    Renvoyer u
Fin Fonction
```

Le sommet $i$ est inséré dans `u[j]` exactement une fois si $j$ figure dans `t[i]`, jamais sinon. Les $n$ listes contiennent au total $m$ éléments. **Le coût est $O(n+m)$.**

**2.** On initialise $n$ compteurs à zéro. Pour chaque occurrence de $j$ dans les listes de successeurs, on augmente son compteur de 1. On obtient les degrés entrants en $O(n+m)$. On parcourt ensuite le tableau en préfixant à une liste les indices dont le compteur est nul. Le coût supplémentaire est $O(n)$, donc **chacun des deux calculs à partir de $t$ coûte $O(n+m)$**.

**3.** On utilise la liste des entrées comme pile. On dépile un sommet, on lui attribue le premier rang encore libre puis on décrémente le compteur de chacun de ses fils. On empile tout fils dont le compteur vient d’atteindre zéro. On poursuit jusqu’à épuisement de la pile.

Le compteur d’un sommet restant compte ses parents encore présents. On ne classe donc un sommet qu’après tous ses parents. Si des sommets restent à la fin, le graphe résiduel n’a aucune entrée et contient un cycle par Q1.1. Sinon les rangs donnent l’ordre voulu. Un sommet est empilé au plus une fois et chaque liste de fils est parcourue au plus une fois après l’initialisation. **Le coût est $O(n+m)$.**

**Exécution sur le premier graphe.** Les compteurs initiaux, dans l’ordre des sommets 1 à 4, sont `[2,1,0,2]`. Le retrait de 3 libère 2 et abaisse à 1 le compteur de 4. Le retrait de 2 libère 4 et laisse à 1 le compteur de 1. Enfin 4 libère 1. Ce déroulement retrouve les rangs de Q1.1.

> [!METHODE]
> Pour justifier le coût d’un parcours de listes d’adjacence, imputer chaque passage dans la boucle externe à un sommet et chaque élément lu à un arc. Les longueurs des listes s’additionnent. Rechercher à chaque tour une entrée en parcourant les $n$ compteurs pourrait en revanche coûter un temps quadratique, même pour un graphe sans arc.

### Q1.3

> [!INDICATION]
> Chercher à trier toutes les listes en un nombre constant de parcours des arcs. Utiliser les deux tableaux calculés aux questions précédentes pour distribuer une même destination à tous ses parents.

> [!INDICATION]
> Faire un essai avec trois fils de rangs distincts. Dans quel sens faut-il les lire si chaque insertion se fait en tête ?

#### Solution

On regroupe les arcs par destination grâce à `Parents`. On traite les destinations par rang décroissant pour les insérer en tête des listes de leurs parents.

```text
Fonction TriSuccesseurs(o, t)
    n ← taille(t)
    u ← Parents(t)
    v ← Inverse(o)
    Pour i de 1 à n Faire
        t[i] ← nil
    Fin Pour
    Pour r de n à 1 Faire
        j ← v[r]
        Pour chaque i dans u[j] Faire
            t[i] ← concat(j, t[i])
        Fin Pour
    Fin Pour
    Renvoyer t
Fin Fonction
```

Chaque arc est rétabli une fois. Lors d’une insertion, les sommets déjà présents ont tous un rang supérieur à celui du nouveau sommet. **Les listes sont donc triées par rang croissant en $O(n+m)$.**

**Exemple.** Ajoutons l’arc de 3 vers 1 au premier dessin de Q1.1. Le même ordre reste valable. Les fils de 3 sont alors 1, 2 et 4, de rangs respectifs 4, 2 et 3. Les insertions successives de 1, de 4 puis de 2 produisent `[2,4,1]`. Les numéros peuvent donc décroître à l’intérieur du résultat.

> [!METHODE]
> Un même classement des destinations est valable pour toutes les listes. Le travail consiste à distribuer chaque destination aux bonnes listes une fois son tour venu. Le tableau des parents rend cette distribution proportionnelle au nombre de copies à faire.

### Q1.4

> [!INDICATION]
> Distinguer l’ordre de lecture d’une liste de l’ordre produit par `concat`. Relever les marques juste avant de passer au sommet suivant.

> [!INDICATION]
> Au milieu du traitement de $i$, caractériser les sommets déjà marqués à partir des fils examinés. Si un fils est marqué, que sait-on de ses descendants ?

> [!INDICATION]
> Pour le coût, repérer les arcs qui déclenchent le second « tant que ». Pour la dernière question, essayer un graphe à beaucoup d’arcs où aucun arc ne peut être contourné.

#### Solution

**1.** Les numéros sont désormais les rangs et les listes de fils sont triées par indice croissant. Sur le graphe à cinq sommets, les listes de fils, dans l’ordre des indices, sont

$$t=([2,3,4],[3,4],[4,5],[5],[])$$

La ligne 25 est l’affectation `Q[k] ← faux`. On note `F` la valeur `faux` et `[]` la liste vide. Les états sont pris avant la ligne 3, puis après la dernière itération.

| Tour | `R[1]` | `R[2]` | `R[3]` | `R[4]` | `R[5]` | `Q` |
|---|---|---|---|---|---|---|
| 5 | [] | [] | [] | [] | [] | FFFFF |
| 4 | [] | [] | [] | [] | [5] | FFFFF |
| 3 | [] | [] | [] | [5,4] | [5] | FFFFF |
| 2 | [] | [] | [4,5,3] | [5,4] | [5] | FFFFF |
| 1 | [] | [3,5,4,2] | [4,5,3] | [5,4] | [5] | FFFFF |
| Fin | [2,4,5,3,1] | [3,5,4,2] | [4,5,3] | [5,4] | [5] | FFFFF |

**Détail du tour 3.** On démarre avec `[3]`. Le premier fils est 4. Sa liste `[5,4]` fait passer la liste courante par `[5,3]` puis `[4,5,3]`. Le fils suivant, 5, a donc déjà été marqué. Enfin on parcourt `[4,5,3]` pour effacer les trois marques. Au tour 2, c’est précisément cette liste qui sera lue et préfixée élément par élément devant 2.

**Rappel de cours.** La fermeture réflexive ajoute la possibilité de rester sur place. La transitivité autorise à juxtaposer deux chemins dont l’arrivée du premier est le départ du second. Pour atteindre un sommet différent du point de départ, on peut donc isoler le premier arc, puis réutiliser une réponse déjà calculée.

**2.** Notons $D(i)$ l’ensemble des sommets accessibles depuis $i$, lui-même compris. Au début du tour $i$, toutes les marques sont fausses et les lignes d’indice supérieur décrivent déjà les ensembles correspondants. C’est vrai initialement pour $i=n$.

Après traitement d’un préfixe $P$ de la liste des fils, l’ensemble des éléments de `R[i]`, sans répétition, est

$$U(P)=\{i\}\cup\bigcup_{j\in P}D(j)$$

Les marques vraies désignent exactement ces éléments. Les lignes 3 et 4 initialisent cet invariant. Si le fils suivant $j$ est marqué, un fils déjà traité atteint $j$, donc atteint aussi tout $D(j)$. Sinon on lit `R[j]`, déjà calculée puisque $j>i$, et on marque et préfixe chaque élément manquant. L’invariant subsiste.

Tout chemin non vide part par un fils. En fin de balayage, la liste représente donc $D(i)$. Les lignes 21 à 26 effacent exactement les marques posées, ce qui établit la récurrence. **Le tableau renvoyé décrit $G^*$ par listes d’adjacence.**

**3.** Appelons irréductible un arc de $A^-$, donc sans autre chemin de longueur au moins deux entre ses extrémités. Pour chaque sommet interne $v$, on choisit son parent $u$ de plus grand indice. Tout détour entre ces deux sommets passerait juste avant $v$ par un parent d’indice supérieur à $u$. Ainsi l’arc choisi est irréductible. Ces arcs ont des extrémités distinctes, donc **il y a au plus $d$ sommets internes**.

Hors diagonale, toute paire de $A^*$ a pour extrémité un sommet interne. Pour chacune de ces extrémités il y a au plus $n$ origines, d’où

$$\boxed{|A^*|\le n+nd}$$

Au test de la ligne 9, $j$ est marqué exactement lorsqu’un fils précédent de $i$ atteint $j$. Cela équivaut à l’existence d’un détour, car son premier fils a un indice strictement inférieur à $j$ et les fils sont triés.

Les lignes 10 à 18 sont donc exécutées exactement pour les $d$ arcs irréductibles. Chaque exécution lit au plus $n$ éléments. Le reste coûte $O(n+m+|A^*|)$, effacement des marques compris. Comme $A\subseteq A^*$, le temps total vérifie

$$\boxed{T=O\bigl(n(1+d)\bigr)}$$

**4.** Pour $n=2p$, on relie chaque sommet de la première moitié à tous les sommets de la seconde moitié, sans autre arc. Aucun chemin n’a deux arcs. Les $p^2$ arcs sont tous irréductibles et $d=n^2/4$. **Aucune borne uniforme en $O(n^\alpha)$ avec $\alpha<2$ n’est possible.**

> [!PIEGE]
> Les deux tests de marquage ont des rôles différents. Si les deux seuls fils sont incomparables et atteignent un même sommet, les deux listes doivent être lues, mais le sommet commun ne doit être ajouté qu’une fois. Le test de la ligne 14 empêche ce doublon. Celui de la ligne 9 économise la lecture d’une liste entière.

**Vérification du coût sur deux cas extrêmes.** Sans arc, il reste à créer les tableaux et à écrire les $n$ singletons. Cela explique le terme linéaire. Dans un graphe où chaque sommet pointe vers tous ceux de plus grand indice, seuls les arcs entre indices consécutifs sont irréductibles. Pour chaque $i<n$, la lecture de la première liste suffit à marquer tous ses fils. L’algorithme lit alors des listes de longueurs successives 1 à $n-1$, ce qui donne un coût quadratique, du même ordre que la taille de la fermeture.

### Q1.5

> [!INDICATION]
> Construire les chaînes dans le sens qui permet de les prolonger par `concat`. Pour la minimalité, se demander dans quel ordre les sommets d’une éventuelle union devraient apparaître.

> [!INDICATION]
> Dans une chaîne, que deviennent les sommets situés après un sommet accessible ? Pour ne garder que des arcs irréductibles, considérer la longueur d’un chemin maximal entre deux sommets fixés.

> [!INDICATION]
> Donner un sens à chaque minimum provisoire juste avant d’examiner un fils. Pour restituer les listes à la fin, prévoir un accès direct à la partie utile de chaque chaîne.

#### Solution

**1.** Le sujet demande une partition dont on ne peut fusionner aucune paire. Il ne demande pas d’optimiser le nombre de chaînes parmi toutes les partitions. Une chaîne est ici un singleton ou l’ensemble exact des sommets d’un chemin. Deux sommets consécutifs de sa liste croissante doivent donc être reliés par un arc direct.

On lit les sommets par indice décroissant et on ajoute le sommet courant en tête d’une chaîne dès qu’il pointe vers sa tête. Le tableau `début` donne le numéro de la chaîne commençant en un sommet, ou 0 si ce sommet n’est pas une tête.

```text
Fonction Chaines(t)
    n ← taille(t)
    début ← CréerTableau(0, n)
    L ← CréerTableau(nil, n)
    k ← 0
    Pour i de n à 1 Faire
        h ← 0
        Pour chaque j dans t[i] Faire
            Si h = 0 et début[j] ≠ 0 Alors
                h ← début[j]
                début[j] ← 0
            Fin Si
        Fin Pour
        Si h = 0 Alors
            k ← k + 1
            h ← k
        Fin Si
        L[h] ← concat(i, L[h])
        début[i] ← h
    Fin Pour
    Renvoyer les k premières cases de L
Fin Fonction
```

Chaque insertion utilise un arc vers la tête existante ou crée un singleton. On obtient une partition en chemins croissants. Le parcours des sommets et de leurs listes, copie des $k$ cases comprise, coûte **$O(n+m)$**.

Soient deux chaînes finales de maxima $a<b$. Si leur union était une chaîne, son chemin suivrait l’ordre croissant. Le sommet qui suit $a$ serait donc le plus petit élément de la seconde chaîne supérieur à $a$. C’était précisément la tête de cette chaîne lors du traitement de $a$. L’arc vers cette tête aurait empêché $a$ de créer une nouvelle chaîne. Or seuls les sommets qui créent une chaîne en restent le maximum. **Aucune paire de chaînes ne peut donc être réunie en une chaîne.**

> [!METHODE]
> Tester la minimalité avec le plus petit indice de la partie du second chemin qui dépasse $a$. Il peut y avoir des sommets de ce chemin en dessous de $a$ aussi. Se contenter de vérifier si l’on peut mettre bout à bout les deux listes manquerait les chaînes qui s’entrelacent.

**2(a).** Considérons une partition en $k$ chaînes. Dans une chaîne $S_h$, les sommets accessibles depuis $i$ forment un suffixe, car on peut continuer le long du chemin qui définit la chaîne. Le premier indice atteint est $R(h,i)$, avec $n+1$ pour un suffixe vide. Si $i\in S_h$, la réflexivité et la croissance des indices donnent

$$\boxed{R(h,i)=i}$$

Entre deux sommets distincts reliés par un chemin, choisissons un chemin de longueur maximale, qui existe par finitude et absence de cycle. Tous ses arcs sont irréductibles, car un détour l’allongerait. Ainsi, pour $i\notin S_h$, on peut atteindre tout sommet accessible de $S_h$ en commençant par un arc irréductible. Réciproquement, chaque sommet atteint depuis un tel fils est atteint depuis $i$. Avec la convention du minimum vide, on a

$$\boxed{R(h,i)=\min_{(i,j)\in A^-} R(h,j)}$$

**2(b).** On note $C[j]$ le numéro de la chaîne qui contient $j$. Considérons l’arc $(i,j)$. Soit $B$ l’ensemble des fils de $i$ reliés à lui par un arc irréductible et d’indice inférieur à $j$.

On note $r$ le minimum des $R(C[j],\ell)$ pour $\ell\in B$. Si cet ensemble de fils est vide, on prend $r=n+1$.

Si l’arc admet un détour, un chemin de longueur maximale de $i$ à $j$ a au moins deux arcs. Son premier fils $\ell$ appartient à $B$ et atteint $j$. On a donc $r\le j$.

Inversement, supposons $r\le j$. Un fils $\ell$ de $B$ atteint le sommet d’indice $r$. De là on rejoint $j$ en suivant la chaîne, éventuellement sans faire un pas de plus. Comme $\ell<j$, cela donne un détour d’au moins deux arcs. Ainsi, **l’arc considéré est irréductible si et seulement si**

$$\boxed{j<r}$$

**2(c).** On veut éviter de calculer $A^-$ séparément. Pour un père $i$ fixé, les fils sont présentés dans l’ordre croissant. Quand arrive $j$, l’ensemble $B$ de 2(b) correspond donc exactement aux fils que l’on a déjà reconnus comme irréductibles. Il suffit de retenir ce qu’ils permettent d’atteindre, chaîne par chaîne.

On stocke $R(h,i)$ dans `R[i][h]`. Au moment de lire $j$, la colonne provisoire de $i$ contient les minima dus aux seuls fils irréductibles déjà lus. La case de la chaîne de $j$ contient donc $r$. Le test de 2(b) autorise exactement les fusions voulues. On ajoute le sommet $i$ lui-même après le dernier test.

```text
Fonction Minima(t, L)
    n ← taille(t)
    k ← taille(L)
    C ← CréerTableau(0, n)
    Pour h de 1 à k Faire
        Pour chaque j dans L[h] Faire
            C[j] ← h
        Fin Pour
    Fin Pour
    R ← CréerTableau(nil, n)
    Pour i de n à 1 Faire
        R[i] ← CréerTableau(n + 1, k)
        Pour chaque j dans t[i] Faire
            Si j < R[i][C[j]] Alors
                Pour h de 1 à k Faire
                    R[i][h] ← min(R[i][h], R[j][h])
                Fin Pour
            Fin Si
        Fin Pour
        R[i][C[i]] ← i
    Fin Pour
    Renvoyer R
Fin Fonction
```

Les colonnes des fils sont définitives lorsque l’on traite le père. La formule de 2(a) prouve donc la correction par récurrence décroissante. Pour un graphe non vide, la répartition des sommets et l’initialisation coûtent $O(kn)$, les tests $O(m)$ et les fusions $O(kd)$. Ainsi

$$\boxed{T_{\mathrm{minima}}=O\bigl(m+k(n+d)\bigr)}$$

**3.** On exécute `Chaines` puis `Minima`. En un passage sur les chaînes, on conserve pour chaque sommet $v$ la référence à la liste commençant en $v$ dans sa chaîne.

Pour chaque $i$, on part de la liste vide. Pour chaque chaîne, on lit $v=R(h,i)$. Si $v\ne n+1$, on parcourt le suffixe référencé par $v$ et on ajoute ses éléments en tête de la liste de $i$.

Les suffixes sont disjoints et recouvrent exactement $D(i)$. La restitution prend $O(nk+|A^*|)$, car chaque couple restitué est écrit une seule fois. **Le coût total, listes de sortie comprises, est**

$$\boxed{T_{\mathrm{fermeture}}=O\bigl(m+k(n+d)+|A^*|\bigr)}$$

**Exemple complet du calcul des minima.** Prenons les cinq listes `[2,3,4,5]`, `[4]`, `[5]`, `[]`, `[]`. Le balayage décroissant crée deux chaînes en 5 et 4, place 3 devant 5, puis 2 devant 4. Le sommet 1 choisit le premier fils disponible, soit 2. Les chaînes finales dans l’ordre de création sont `[3,5]` et `[1,2,4]`. La sentinelle vaut 6.

| Étape pour le sommet 1 | Minimum dans la première chaîne | Minimum dans la seconde | Justification |
|---|---|---|---|
| Départ | 6 | 6 | Aucun fils traité |
| Après 2 | 6 | 2 | 2 donne accès à 2 et à 4 |
| Après 3 | 3 | 2 | 3 donne accès à 3 et à 5 |
| Après 4 | 3 | 2 | 4 est déjà atteint via 2 |
| Après 5 | 3 | 2 | 5 est déjà atteint via 3 |
| Ajout de 1 | 3 | 1 | Prise en compte du chemin vide |

On retrouve les deux suffixes `[3,5]` et `[1,2,4]`. Pour le sommet 2, seul le suffixe `[2,4]` est retenu. Une valeur 6 n’entraîne aucune lecture de liste.

> [!PIEGE]
> Si le minimum de la seconde chaîne valait 1 dès le départ, le test sur le fils 2 échouerait. Or l’arc de 1 à 2 est irréductible. La définition finale des minima inclut le sommet de départ, tandis que le test d’un détour doit s’appuyer sur un premier arc déjà examiné.

> [!METHODE]
> Distinguer le coût de la représentation compacte et celui de l’écriture de la réponse. Pour une seule chaîne de $n$ sommets avec les seuls arcs consécutifs, $n$ minima suffisent. Les listes explicites contiennent au total $n(n+1)/2$ éléments.

## 2 — Fonctions booléennes et circuits booléens

Les deux premières questions isolent des fonctions simples en fixant des variables. Les deux suivantes transforment ces fixations en constructions de circuits.

**Rappel de cours.** Une somme de bits par OU exclusif est la parité de leur somme ordinaire. Une fonction affine s’obtient en prenant la parité des variables d’une partie des indices, appelée ici support, et en lui ajoutant éventuellement 1 modulo deux. Une fonction est monotone si relever un ou plusieurs bits ne peut pas faire baisser sa valeur. Elle est auto-adjointe si complémenter simultanément tous ses arguments complémente son résultat.

On note $\Gamma_n$ l’ensemble des fonctions de $n$ bits à valeurs dans $\{0,1\}$. Dans $u^a$, l’exposant est un signe. On conserve le bit $u$ si $a=1$ et on le complémente sinon. Les constantes du sujet sont des fonctions unaires.

### Q2.1

> [!INDICATION]
> Pour deux entrées, dessiner une table à quatre cases. Commencer par chercher où les deux littéraux sont vrais simultanément, puis faire agir le signe extérieur.

> [!INDICATION]
> Énumérer les parties de l’ensemble des deux indices. Pour chacune, examiner les deux valeurs de la constante dans la définition d’une fonction affine.

#### Solution

**1.** Le littéral $x_1^a$ vaut 1 exactement pour $x_1=a$. La conjonction des deux littéraux vaut donc 1 uniquement au couple $(a,b)$. Après application du signe extérieur, la table de $(x_1^a\wedge x_2^b)^c$ vaut $c$ sur ce couple et $\neg c$ sur les trois autres. **Les huit fonctions de type ET ont un seul 1 ou un seul 0 dans leur table.** On peut choisir librement la position et la valeur de cette case exceptionnelle.

**Les deux fonctions de type XOR sont le OU exclusif et son complément**, le test d’égalité. Chacune vaut 1 en deux points. **Aucune fonction n’est des deux types.**

**2.** Comme $\neg u=1\oplus u$, les deux fonctions de type XOR sont affines de support $\{1,2\}$. Le support vide donne les constantes et les supports à un élément donnent les littéraux. Les six autres fonctions affines sont donc **$0$, $1$, les deux projections et leurs négations**. Ces huit fonctions affines sont toutes distinctes. Leurs tables ont un nombre pair de 1, si bien que les huit fonctions restantes de $\Gamma_2$ sont exactement celles de type ET.

**3.** Si $x_1=\neg a$, le premier littéral est nul, quel que soit le second. Il vient

$$\boxed{(x_1^a\wedge x_2^b)^c=\neg c}$$

Si $x_1=x_2$, le OU exclusif est nul. Il vient

$$\boxed{(x_1\oplus x_2)^a=\neg a}$$

**Contrôle sur les tables de vérité.** En rangeant les arguments dans l’ordre $00,01,10,11$, chaque mot de quatre bits ci-dessous représente une table entière.

| Famille | Tables |
|---|---|
| ET avec une seule valeur 1 | `1000`, `0100`, `0010`, `0001` |
| ET avec une seule valeur 0 | `0111`, `1011`, `1101`, `1110` |
| XOR et son complément | `0110`, `1001` |
| Constantes | `0000`, `1111` |
| Projections et projections niées | `0011`, `1100`, `0101`, `1010` |

> [!PIEGE]
> Compter deux 1 ne suffit pas à reconnaître le type XOR. La projection sur la première variable a elle aussi deux 1. Pour le XOR et son complément, les deux 1 occupent deux coins opposés de la table à double entrée.

### Q2.2

> [!INDICATION]
> Découper la table suivant la dernière coordonnée. Dans quel cas la récurrence s’applique-t-elle immédiatement ?

> [!INDICATION]
> Si les deux restrictions sont affines, comparer les indices qui interviennent dans chacune. Que se passerait-il si les listes d’indices coïncidaient ?

> [!INDICATION]
> Pour la monotonie, relier deux tuples comparables par des changements d’une seule coordonnée et suivre les valeurs de la fonction en chemin.

#### Solution

**Rappel de cours.** Une spécialisation remplace certaines variables par des constantes. La fonction obtenue peut toujours être vue comme une fonction des $n$ variables initiales, mais changer l’une des coordonnées fixées est alors sans effet. Pour la récurrence, on ne garde temporairement que les coordonnées libres.

**1.** La classification de Q2.1 donne l’initialisation à deux variables. Supposons le résultat acquis à $n-1$ variables et soit $f$ non affine à $n>2$ variables. Pour chaque bit $b$, notons $f_b$ la restriction obtenue en imposant $x_n=b$, vue comme fonction des autres variables.

Si l’une d’elles est non affine, il suffit de prolonger la fixation de $x_n$ par les fixations obtenues par récurrence. Sinon, écrivons, pour chaque bit $b$,

$$f_b(y)=c_b\oplus\bigoplus_{i\in S_b}y_i$$

Si les deux supports coïncidaient, on aurait

$$f(y,x_n)=f_0(y)\oplus\bigl((c_0\oplus c_1)\wedge x_n\bigr)$$

En effet, à $x_n=0$ on retrouve la première tranche. À $x_n=1$ le terme ajouté change sa constante $c_0$ en $c_1$. Le dernier terme est nul ou égal à $x_n$, ce qui rendrait $f$ affine.

Il existe donc un indice $i$ appartenant à un seul des supports. On laisse libres $x_i$ et $x_n$ et on fixe toutes les autres variables à zéro. Pour une valeur de $x_n$, la ligne obtenue est constante et, pour l’autre, elle prend les deux valeurs. Il y a donc un seul 1 ou un seul 0. Par Q2.1, **la spécialisation est de la forme $(x_i^a\wedge x_n^b)^c$**.

**2.** La non-monotonie fournit deux tuples $u\le v$ tels que $f(u)=1$ et $f(v)=0$. De $u$ à $v$, on fait passer de 0 à 1 une seule coordonnée à chaque étape. Il existe un premier passage de la valeur 1 à la valeur 0 de la fonction.

Si $i$ est la coordonnée changée lors de ce passage, on fixe les autres à leurs valeurs communes aux deux étapes. **La spécialisation vaut $\neg x_i$**, y compris pour $n=1$ où aucune fixation n’est nécessaire.

**Exemple de la récurrence.** Prenons $f(x_1,x_2,x_3)=x_1\oplus(x_2\wedge x_3)$. Les deux tranches obtenues en fixant $x_3$ sont $x_1$ et $x_1\oplus x_2$. Leurs supports diffèrent sur l’indice 2.

Fixer $x_1$ à 0 fait apparaître le ET de $x_2$ et $x_3$. Fixer $x_1$ à 1 donnerait le complément de ce ET, tout aussi utilisable.

> [!METHODE]
> Une fonction affine a un effet de bascule constant pour chaque variable. Changer un bit de son support inverse toujours le résultat, changer un autre bit ne le modifie jamais. Deux tranches où une même variable a des effets différents révèlent donc une interaction entre les deux variables laissées libres.

### Q2.3

> [!INDICATION]
> Pour le dessin, partir des flèches qui sortent des entrées, puis calculer chaque porte dont les parents ont déjà une valeur.

> [!INDICATION]
> Pour reconnaître un mot fixé, séparer le test en deux moitiés. Compter d’une part les opérations des deux moitiés et d’autre part les niveaux qu’on doit attendre avant de les réunir.

> [!INDICATION]
> Quelles lignes de la table de vérité faut-il reconnaître pour que la fonction vaille 1 ? Traiter aussi le cas d’une table sans une telle ligne.

#### Solution

**1.** Le ET de gauche et le OU de droite reçoivent chacun les entrées 1 et 2. Le second ET combine le OU avec l’entrée 3. Le OU doublement entouré donne donc

$$\boxed{f(x_1,x_2,x_3)=(x_1\wedge x_2)\vee\bigl(x_3\wedge(x_1\vee x_2)\bigr)}$$

Si les deux premiers bits coïncident, ils imposent leur valeur. S’ils diffèrent, le troisième décide. C’est **la majorité de trois bits**.

**2.** Le mot à reconnaître est une donnée de construction du circuit. Ainsi, reconnaître `101` sur une entrée de trois bits consiste à former $y_1\wedge\neg y_2\wedge y_3$. On n’a pas besoin d’un second groupe de trois entrées pour le mot de référence.

Pour un mot fixé $x$, sur l’entrée $y$ on calcule

$$f_x(y)=y_1^{x_1}\wedge\cdots\wedge y_n^{x_n}$$

Chaque littéral teste l’égalité des bits de même indice. On divise le mot en deux blocs de longueurs aussi proches que possible, on calcule les tests de bloc en parallèle et on réunit leurs résultats par un ET. À longueur 1, seul le littéral est nécessaire.

L’arbre à $n$ feuilles comporte $n-1$ portes ET. La taille du plus grand bloc est divisée par deux avec arrondi supérieur à chaque découpage. Les négations initiales coûtent au plus $n$ portes sur une couche.

On obtient **au plus $2n-1$ portes et une profondeur au plus $1+\lceil\log_2 n\rceil$**. Ces bornes donnent $O(n)$ en taille et $O(\log n)$ en profondeur.

**3.** Soit $E$ l’ensemble des mots sur lesquels $f$ vaut 1 et soit $r$ son cardinal. Si $E$ est vide, une porte constante 0 appliquée à la première entrée suffit. Sinon le seul test de mot qui puisse réussir sur $y$ est celui de $y$ lui-même, d’où

$$f(y)=\bigvee_{x\in E} f_x(y)$$

On partage les négations initiales, on construit les $r$ tests en parallèle puis on effectue le OU dans un arbre équilibré. On compte au plus $n$ négations, $r(n-1)$ portes ET et $r-1$ portes OU.

La profondeur est au plus $1+\lceil\log_2 n\rceil+\lceil\log_2 r\rceil$. Comme $r\le 2^n$, **toute fonction admet un tel circuit de taille $O(n2^n)$ et de profondeur $O(n)$**.

> [!METHODE]
> Avec deux sous-circuits indépendants suivis d’une porte, la taille s’obtient en additionnant les tailles puis en ajoutant 1. La profondeur s’obtient en prenant leur maximum puis en ajoutant 1. Par exemple, réunir huit littéraux par un arbre binaire utilise sept ET, mais un arbre équilibré les dispose sur trois niveaux au lieu des sept d’un calcul en chaîne.

> [!PIEGE]
> Un signal peut servir à plusieurs portes. Le compte des négations dans la construction complète repose sur ce partage. En revanche, deux arcs du même parent vers la même porte ne sont pas permis par la définition du graphe.

### Q2.4

> [!INDICATION]
> Pour prouver la nécessité d’une condition, supposer qu’elle échoue pour toute la famille. Chercher alors une propriété des entrées qui resterait vraie à chaque nouveau sommet.

> [!INDICATION]
> Sur une entrée unique, quelle fonction la complétude oblige-t-elle à produire ailleurs qu’à l’entrée ? Composer deux exemplaires de ce calcul.

> [!INDICATION]
> Pour la réciproque, examiner les deux valeurs d’une porte quand tous ses arguments sont égaux. Si la négation est disponible, essayer ensuite de présenter à une porte deux tuples complémentaires.

#### Solution

**1.** La question 2.3.3 établit que $\{\mathbf 0,\mathbf 1,\vee,\wedge,\neg\}$ est complet. On peut se restreindre à **la famille complète minimale pour l’inclusion $\{\wedge,\neg\}$**. En effet, $x\wedge\neg x$ réalise 0 et sa négation réalise 1. La loi de De Morgan donne

$$u\vee v=\neg(\neg u\wedge\neg v)$$

Deux négations successives permettent si nécessaire de créer une nouvelle occurrence d’un signal. Avec le seul ET, toutes les fonctions calculées sont monotones. Avec la seule négation, chaque valeur dépend d’au plus une entrée. Supprimer l’une ou l’autre porte détruit donc la complétude.

**2(a). Nécessité.** Dans ce modèle, une fonction est calculée dès qu’elle apparaît en un sommet. En particulier, toute projection est disponible d’emblée. Pour démontrer une impossibilité par récurrence, il faut inclure ces projections dans l’initialisation.

Si l’une des conditions (i) à (v) échoue, toutes les portes ont la propriété correspondante du tableau. Les projections la possèdent aussi.

| Condition en défaut | Propriété conservée | Fonction inaccessible |
|---|---|---|
| (i) | Vaut 0 sur le tuple tout à 0 | Constante 1 |
| (ii) | Vaut 1 sur le tuple tout à 1 | Constante 0 |
| (iii) | Monotone | Négation |
| (iv) | Auto-adjointe | Constante 0 |
| (v) | Affine | ET |

Ces propriétés se transmettent par composition. Dans les deux premiers cas, chaque porte reçoit le tuple constant et en restitue le bit. Pour (iii), deux entrées ordonnées produisent des tuples ordonnés à chaque porte. Pour (iv), complémenter toutes les entrées complémente chaque résultat intermédiaire. Pour (v), substituer des sommes modulo deux dans une telle somme redonne une somme modulo deux, les termes doubles s’annulant. Une récurrence sur les sommets exclut donc la complétude dans chacun des cinq cas.

Enfin, une famille complète calcule la négation avec une seule entrée. Le sommet qui la calcule est interne puisque l’entrée calcule l’identité. En branchant sur ce sommet un deuxième exemplaire du circuit, on obtient **une identité calculée en un sommet interne**, ce qui prouve (vi).

**2(b). Suffisance.** Le graphe a un ensemble d’arcs et les arguments d’une porte sont rangés par indice croissant de leurs origines. Il faut donc justifier que l’on peut imposer à la fois la multiplicité d’un signal et sa place dans les arguments.

Par (vi), à partir d’un signal déjà disponible, on peut produire le même signal en un sommet neuf. Pour fournir les arguments d’une porte, on ajoute successivement un circuit identité par argument dans l’ordre demandé. Les sommets servant de parents sont alors distincts et leurs indices croissent dans l’ordre des arguments, y compris lorsque plusieurs arguments ont même valeur.

Pour obtenir la suite d’arguments $(y,x,y)$, on crée successivement trois copies dans cet ordre. Même si le sommet de $x$ précède celui de $y$, les indices des trois nouveaux sommets ont l’ordre voulu.

**Négation.** On peut en particulier former la diagonale $x\mapsto g(x,\ldots,x)$ de toute porte. Celle d’un témoin de (i) est soit la négation, soit la constante 1. Celle d’un témoin de (ii) est soit la négation, soit la constante 0. Si aucune des deux ne donne la négation, on dispose donc des deux constantes. On les utilise dans la spécialisation de Q2.2.2 appliquée à un témoin de (iii), ce qui fournit la négation.

Les deux possibilités précédentes épuisent les cas, car une fonction d’un bit est déterminée par le couple de ses valeurs sur 0 et 1.

| Témoin choisi | Couples possibles pour sa diagonale |
|---|---|
| (i) | $(1,0)$ ou $(1,1)$ |
| (ii) | $(1,0)$ ou $(0,0)$ |

**Constantes.** Par (iv), il existe une porte $g$ et un tuple $a$ tels que $g(a)=g(\neg a)$, puisque deux bits qui ne sont pas complémentaires sont égaux. On présente le signal $x$ aux positions où le tuple $a$ vaut 0 et le signal $\neg x$ aux autres positions. Les deux valeurs possibles du bit fournissent le tuple choisi et son complément. La sortie est constante et sa négation donne l’autre constante.

**Conjonction.** Grâce aux constantes, un témoin de (v) fournit par Q2.2.1 une porte composée de la forme $H(u,v)=(u^a\wedge v^b)^c$. Chaque signe est involutif, donc

$$\bigl(H(u^a,v^b)\bigr)^c=u\wedge v$$

On peut désormais reproduire tout circuit de la famille complète de la première question en suivant l’ordre topologique. **Les six conditions sont nécessaires et suffisantes.**

> [!PIEGE]
> La négation du ET, utilisée seule comme porte binaire, satisfait les conditions (i) à (v). Pourtant, avec une unique entrée, on ne dispose pas des deux parents distincts nécessaires pour construire le premier sommet interne. L’écriture habituelle qui branche deux fois le même fil sur cette porte n’est pas réalisable dans le modèle du sujet. Voilà précisément ce que détecte (vi).

> [!METHODE]
> La nécessité se démontre en recherchant une propriété commune à tous les signaux. La suffisance se démontre en construisant effectivement les portes d’une famille déjà reconnue complète. Les témoins des différentes conditions peuvent être des fonctions différentes.

## 3 — Bornes supérieures et bornes inférieures

La première question demande de construire un circuit. Pour les suivantes, il faudra raisonner sur un circuit quelconque ou sur un circuit optimal. Une économie dans un circuit optimal fournit une contradiction, et une économie après modification de la fonction compare deux tailles minimales.

**Rappel de cours.** Une variable est essentielle si changer cette variable seule peut changer la sortie pour au moins une affectation. Elle doit alors avoir un chemin jusqu’au sommet résultat. En effet, la fonction d’un sommet ne dépend que des entrées dont il descend, par récurrence sur son rang.

On dispose ici de toutes les portes unaires et binaires, soit $\Omega=\Gamma_1\cup\Gamma_2$. La taille compte les sommets internes et la profondeur compte les arcs d’un plus long chemin. On note $L_\Omega(f)$ la taille minimale pour $f$.

### Q3.1

> [!INDICATION]
> Interpréter un produit booléen comme un choix de sommet intermédiaire. Quel pas supplémentaire la diagonale de l’identité autorise-t-elle ?

> [!INDICATION]
> Borner la longueur d’un plus court chemin entre deux sommets distincts. Chercher ensuite une suite de puissances qui atteint rapidement cette longueur, en partageant les résultats intermédiaires.

#### Solution

**1.** Dans le calcul booléen, le OU remplace l’addition et le ET remplace la multiplication. Un coefficient d’un produit vaut donc 1 dès qu’un des termes du OU vaut 1. Pour deux matrices booléennes $U,V$, la règle est

$$(UV)_{i,j}=(U_{i,1}\wedge V_{1,j})\vee\cdots\vee(U_{i,n}\wedge V_{n,j})$$

Posons $B=I_n+X$. Un coefficient de $B$ vaut 1 lorsqu’on peut rester au même sommet ou emprunter un arc. Dans le produit booléen, choisir un indice intermédiaire dont les deux facteurs valent 1 revient à enchaîner deux déplacements. Pour zéro pas, $B^0=I_n$ traduit l’obligation de rester au sommet de départ. La multiplication à gauche par $B$ ajoute un premier pas. Ainsi, par récurrence, le coefficient $(B^m)_{i,j}$ vaut 1 exactement quand on peut aller du premier sommet au second en $m$ pas de ce genre. En retirant les immobilités ou en en ajoutant, on obtient la caractérisation suivante.

**Le coefficient vaut 1 si et seulement si les deux indices coïncident ou s’il existe un chemin de $i$ à $j$ de longueur au plus $m$.**

**2.** En supprimant les portions entre deux occurrences d’un même sommet, on réduit tout chemin entre sommets distincts à un chemin d’au plus $n-1$ arcs. Pour $n\ge2$, on effectue donc $q=\lceil\log_2(n-1)\rceil$ mises au carré à partir de $B$. Chaque mise au carré double la longueur autorisée par concaténation des chemins. La matrice finale contient tous les bits $\mathrm{Acc}_{i,j}$.

Pour former $B$, on reprend les entrées hors diagonale et on produit les 1 diagonaux par des portes constantes unaires. Pour mettre une matrice au carré, on forme en parallèle, pour chaque case, les $n$ ET des produits correspondants, puis leur OU par un arbre équilibré. Si les deux facteurs proviennent d’un même sommet, on réutilise sa valeur puisque $u\wedge u=u$. Les résultats d’une couche sont partagés par les calculs de la suivante.

Un carré coûte au plus $n^2(2n-1)$ portes et ajoute au plus $1+\lceil\log_2 n\rceil$ niveaux. Pour $n=1$, la constante 1 suffit. On obtient simultanément pour tous les couples

$$\boxed{\mathrm{taille}=O(n^3\log n)}$$

$$\boxed{\mathrm{profondeur}=O\bigl((\log n)^2\bigr)}$$

**Exemple.** Sur le chemin $1\to2\to3\to4$, le premier carré suffit pour aller de 1 à 3. Le second carré autorise quatre pas, donc aussi le trajet de 1 à 4 complété par une immobilité. Le calcul fonctionnerait encore si l’on ajoutait l’arc de 4 vers 1.

> [!METHODE]
> Un circuit n’a pas de cycle. Le graphe décrit par ses données d’entrée peut, lui, en contenir. Ici on ordonne les portes par étapes de mise au carré, sans jamais chercher d’ordre topologique sur le graphe reçu en entrée.

### Q3.2

> [!INDICATION]
> Compter les arcs à l’arrivée et au départ. Dans le second comptage, distinguer les sorties des sommets qui émettent un ou plusieurs arcs.

> [!INDICATION]
> Si deux sommets ont la même fonction, tenter de rediriger les fils de l’un vers l’autre. Examiner ce qui arrive si une porte perd ainsi l’un de ses deux parents distincts.

> [!INDICATION]
> Reprendre la classification des seize tables binaires. Comment mémoriser une éventuelle négation d’un fil jusqu’à la prochaine porte qui combine réellement deux informations ?

#### Solution

**1.** Soit $q$ le nombre de sommets internes. La somme des degrés entrants donne

$$|A|\le 2q$$

Parmi les $n+q$ sommets, chaque sommet autre qu’une des $m$ sorties émet au moins un arc et les $p$ sommets de degré sortant au moins deux en émettent au moins un de plus. La somme des degrés sortants donne

$$|A|\ge n+q-m+p$$

En comparant, on trouve

$$\boxed{q\ge n-m+p}$$

**2(a).** On peut modifier une table binaire quand l’ordre de deux parents change. Si la table initiale était $g(u,v)$ et que les deux signaux arrivent dans l’ordre inverse, il suffit d’étiqueter la porte par la fonction $(a,b)\mapsto g(b,a)$. La base de la troisième partie contient la table ainsi permutée.

Supposons que deux sommets calculent la même fonction. Le plus tardif est interne car les projections d’entrée sont distinctes et viennent en premier. On remplace chez tous ses fils ce parent par le plus ancien des deux. Cela préserve l’ordre topologique. Si l’ordre des arguments change, on permute les arguments de la table. Si les deux parents deviennent identiques, on emploie la table unaire $u\mapsto g(u,u)$. Ces tables appartiennent à $\Omega$. On peut alors effacer le second sommet, même si c’était le résultat, puisque le premier fournit la même fonction. Cela contredit l’optimalité. **Les fonctions calculées aux différents sommets sont donc distinctes.**

Il existe ainsi un unique sommet $s_f$ calculant $f$. Il suffit de garder les entrées, $s_f$ et ses ancêtres. L’optimalité interdit donc tout sommet interne hors de cet ensemble.

Un fils de $s_f$ ne pourrait être son ancêtre sans créer de cycle. Ainsi **$s_f$ est une sortie**. Tout autre sommet interne a un chemin non vide vers $s_f$, donc **il y a au plus une sortie interne**. Si $s_f$ est une entrée, la taille optimale est nulle.

**2(b).** Les portes binaires qui ne sont ni de type ET ni de type XOR sont, par Q2.1, les constantes et les projections éventuellement niées. On reconstruit le circuit par ordre topologique. Chaque signal est représenté soit par une constante, soit par un sommet déjà construit avec un signe indiquant s’il faut en complémenter la valeur.

- Une porte unaire ou une des portes binaires précédentes ne demande qu’une mise à jour de cette représentation.
- Une porte binaire alimentée par une constante ou par deux signes d’un même sommet se ramène aussi à une fonction d’au plus un bit.
- Dans les autres cas, une seule porte binaire suffit. Sa table tient compte des signes et de l’ordre des deux parents.

**Exemple de suppression.** Une porte de négation suivie d’un ET avec un autre bit calcule $\neg u\wedge v$. La table binaire qui vaut 1 uniquement sur le couple $(0,1)$ effectue ce même calcul en une porte. Si le deuxième bit provenait aussi de $u$, le résultat serait la constante 0 et on pourrait continuer la simplification.

La valeur finale ne peut être constante. Si elle est portée par une entrée, elle est positive par hypothèse. Si elle est le complément d’un sommet interne, on conserve uniquement ce sommet, ses ancêtres et les entrées, puis on complémente sa table. Il n’y a donc aucun surcoût final. Les $k$ portes signalées ont toutes été économisées, d’où

$$\boxed{L_\Omega(f)+k\le\operatorname{taille}(C)}$$

**L’inégalité est large.** Une identité sur $x_1$ suivie d’un ET avec $x_2$ donne une taille de 2, avec $k=1$. L’optimum du ET vaut 1 puisqu’une entrée seule ne suffit pas.

> [!PIEGE]
> Une entrée isolée est une sortie. Lorsqu’une fonction ne dépend que de quelques variables, laisser ces entrées dans le graphe tout en comptant une seule sortie fausserait l’application de la première inégalité.

> [!METHODE]
> L’élimination des portes unaires n’exige pas de payer une négation par usage d’un fil. Si deux portes utilisent l’une $v$ et l’autre $\neg v$, on adapte séparément les deux tables. On peut le faire ici parce que la base contient toutes les tables d’au plus deux arguments.

### Q3.3

> [!INDICATION]
> Écrire ce que doit faire la nouvelle fonction à chacune des adresses qu’on veut conserver. Quelle liberté cela laisse-t-il sur la donnée d’indice $i$ ?

> [!INDICATION]
> Séparer les cas selon le nombre de fils de cette donnée. Dans le cas d’un fils unique, chercher comment économiser une porte supplémentaire en agissant sur ses descendants.

> [!INDICATION]
> Pour le XOR, revenir au deuxième calcul de Q2.1.3. Avant de l’utiliser, vérifier de quelles variables peut dépendre l’autre parent du fils unique.

#### Solution

Les $k$ bits d’adresse désignent l’une des $n=2^k$ données. Le premier bit d’adresse est celui de poids faible, et la numérotation commence à 1. Soit $f\in A_z$. Il existe donc un ensemble $Z$ de $z$ adresses sur lesquelles la fonction renvoie toujours la donnée désignée.

Supposons $z\ge2$ et fixons $i\in Z$. À l’adresse $i$, la sortie reproduit $x_i$. Chaque donnée d’indice dans $Z$ est donc essentielle. Par Q3.2.2(b), un circuit optimal pour $f$ ne comporte que des portes de type ET ou XOR.

On cherche à conserver la réponse pour les adresses de $Z\setminus\{i\}$. À chacune de ces adresses, **la sortie est indépendante de la valeur fournie à la place de $x_i$**. On garde les $k+n$ entrées, quitte à laisser $x_i$ isolée. Le résultat $f'$ restera non constant et différent de toute projection niée puisqu’à une adresse restante il reproduit un bit de donnée libre avec son signe positif. On pourra donc appliquer la simplification de Q3.2.2(b).

**Exemple d’adressage.** Pour deux bits d’adresse, l’indice vaut $1+\alpha_1+2\alpha_2$. La fonction d’adressage complète est donc décrite par le tableau suivant.

| $(\alpha_1,\alpha_2)$ | Indice | Résultat de $f_2$ | Obligation après abandon de l’indice 1 |
|---|---|---|---|
| $(0,0)$ | 1 | $x_1$ | Aucune |
| $(1,0)$ | 2 | $x_2$ | $x_2$ |
| $(0,1)$ | 3 | $x_3$ | $x_3$ |
| $(1,1)$ | 4 | $x_4$ | $x_4$ |

Dans le cas général, seules les lignes de $Z$ étaient garanties au départ. On perd une seule de ces garanties. Il reste à en tirer une économie de taille, et c’est là qu’intervient le nombre de fils de $x_i$.

**Au moins deux fils.** On fixe $x_i$ à 0. Chacun de ses fils devient une fonction d’au plus un bit. On économise au moins deux portes en reportant les constantes et les signes dans les tables suivantes.

**Un seul fils $s$.** Soit $H$ le signal de son autre parent. Il ne dépend pas de $x_i$, car tout chemin issu de cette entrée commence par $s$ et ne peut revenir à un parent de $s$.

- Si $s$ calcule $(x_i^a\wedge H^b)^c$, on impose $x_i=\neg a$. Le signal en $s$ devient la constante $\neg c$.
- Si $s$ calcule $(x_i\oplus H)^a$, on impose $x_i=H$ pour chaque affectation des autres entrées. D’après Q2.1.3, on peut alors remplacer cette porte par la constante $\neg a$.

Dans ce dernier cas, la valeur fournie à la place de $x_i$ dépend éventuellement des autres entrées. À toute adresse conservée, chacune des deux valeurs de $x_i$ donne la réponse requise. Cette substitution par un signal suffit donc pour obtenir un membre de $A_{z-1}$.

Dans le cas XOR, on peut aussi commencer par fixer l’entrée à 0, puis forcer la valeur du fils à $\neg a$. Pour justifier cette seconde opération, on raisonne à une adresse conservée et à valeurs fixées de toutes les autres entrées. Avant la fixation, seul $s$ pouvait transmettre l’influence de $x_i$. Les deux choix du bit faisaient prendre à $s$ ses deux valeurs possibles, tout en donnant la même sortie. On peut donc imposer l’une de ces valeurs en $s$ sur toutes les lignes conservées. Il suffit de propager la constante, sans introduire d’arc double.

Dans les deux cas, $s$ ne peut être le résultat puisque la fonction obtenue reste non constante. Il a donc un fils par Q3.2.2(a). La constante économise la porte $s$ et réduit au moins un de ses fils à une fonction d’au plus un bit. On économise donc au moins deux portes. Si le sommet économisé en aval donne directement le résultat, la règle de Q3.2.2(b) permet aussi de traiter son signe final. Le degré sortant nul était exclu par la dépendance en $x_i$. On a ainsi construit $f'\in A_{z-1}$ avec

$$\boxed{L_\Omega(f')\le L_\Omega(f)-2}$$

La fonction d’adressage $f_k$ appartient à $A_n$. On atteint donc $A_1$ en $n-1$ étapes. Toute taille est positive ou nulle. Pour $n=2^k$, il vient

$$\boxed{L_\Omega(f_k)\ge 2n-2}$$

**Portée du mot « fixant ».** Exiger toujours une spécialisation par un bit constant serait trop fort. Pour $k=2$, considérons la fonction

$$F(\alpha,x)=\bigl((x_1\oplus\alpha_1)\wedge\neg\alpha_2\bigr)\vee(x_3\wedge\alpha_2)$$

Elle est dans $A_2$ avec $Z=\{1,3\}$ et se calcule en quatre portes, le premier ET intégrant la négation. Les adresses 1 et 3 ont précisément $\alpha_1=0$, ce qui fait disparaître ce bit du XOR à ces deux adresses.

Fixons $x_1=b$. La fonction choisit alors entre $b\oplus\alpha_1$ et $x_3$ selon $\alpha_2$. Elle dépend de trois variables.

Un circuit à deux portes qui dépend de trois bits a nécessairement deux portes binaires. La première reçoit deux des bits. La seconde reçoit son résultat et le troisième bit. La fonction devrait donc être de la forme $B(A(p,q),r)$ pour une permutation de ces trois variables. Fixer $p,q$ donnerait au plus deux fonctions unaires de $r$, suivant la valeur du bit $A(p,q)$.

Or on en obtient quatre si $r$ est le sélecteur, et trois si $r$ est un bit de donnée, les deux constantes et le littéral correspondant.

Plus précisément, si le sélecteur reste libre, on choisit séparément les deux valeurs de sortie qu’il sélectionne. Si une donnée reste libre, on peut soit la sélectionner, soit sélectionner l’autre donnée et imposer à celle-ci l’une des deux constantes. Aucune fixation constante de $x_1$ ne ramène donc la taille à deux. En revanche la substitution $x_1=\alpha_1$ laisse simplement $x_3\wedge\alpha_2$.

> [!METHODE]
> Pour itérer une réduction, il est souvent utile d’élargir la famille étudiée. Ici les adresses abandonnées peuvent donner des réponses arbitraires. L’hypothèse qui se transmet porte uniquement sur les adresses restantes. On conserve ainsi le même nombre de variables, même lorsque le nombre d’adresses garanties cesse d’être une puissance de deux.

### Q3.4

> [!INDICATION]
> Raisonner par l’absurde sur les deux préfixes de chemins. En l’absence de branchement, par où pourrait encore passer l’information issue des deux variables ?

> [!INDICATION]
> Fixer toutes les autres variables et étudier les transformations d’un seul bit qui interviennent avant et après la rencontre. Comparer les deux spécialisations proposées.

> [!INDICATION]
> Pour le dénombrement, examiner le premier choix de direction possible en partant d’une entrée. Pour le test de poids, faire varier le nombre de 1 parmi les coordonnées fixées.

#### Solution

**1.** Appelons branchement un sommet de degré sortant au moins deux. Les spécialisations de l’hypothèse dépendent de chacune des deux variables libres. Les entrées concernées ont donc un chemin jusqu’à $s_f$.

Supposons qu’avant leur premier sommet commun $s$, les deux chemins choisis n’aient aucun branchement. Leurs préfixes sont alors imposés à tout chemin issu de $i$ ou de $j$ qui va au résultat. Ils arrivent en $s$ par deux parents distincts, les seuls possibles puisque le degré entrant est au plus deux.

Après fixation des autres variables, le premier parent dépend au plus de $x_i$, le second au plus de $x_j$. En effet, une influence croisée ferait se rencontrer les préfixes plus tôt. Toute influence des deux entrées sur la sortie passe ensuite par $s$. La fonction spécialisée s’écrit donc, à permutation des arguments près,

$$H(x_i,x_j)=w\bigl(g(s)(u(x_i),v(x_j))\bigr)$$

Pour préciser le rôle de $w$, remplaçons mentalement la sortie de $s$ par une entrée libre $b$. Les préfixes issus de $i$ et $j$ s’arrêtent alors avant cette nouvelle entrée. Les autres entrées étant fixées, le résultat ne peut plus dépendre que de $b$. Ce raisonnement reste valable même si plusieurs chemins issus du point de rencontre se rejoignent plus loin.

Les fonctions unaires $u,v,w$ ne peuvent être constantes puisque les deux variables sont essentielles. Chacune est l’identité ou la négation. Permuter les arguments, complémenter un argument ou le résultat préserve chacun des types ET et XOR. La porte fixe en $s$ devrait donc appartenir aux deux types, en contradiction avec Q2.1. **Un des deux chemins contient un branchement d’indice strictement inférieur à celui de $s$.**

On peut aussi relire la contradiction sur les tables de Q2.1. Les transformations d’entrée ne font que permuter les cases. La négation finale échange le nombre de 1 et le nombre de 0. Une table à un ou trois 1 ne peut donc devenir une table à deux 1.

**2.** Deux entrées de $Z$ ne peuvent chacune admettre un chemin sans aucun branchement, d’après 1. On peut donc retenir $|Z|-1$ entrées telles que tous leurs chemins vers le résultat contiennent un branchement.

Depuis chacune, on suit l’unique arc sortant tant qu’il n’y en a qu’un. Le premier branchement est ainsi commun à tous ses chemins vers le résultat, éventuellement dès l’entrée. Si deux entrées retenues avaient le même premier branchement, leurs chemins se rencontreraient au plus tard en ce sommet, sans branchement avant la rencontre. Cela contredirait 1. **Les $|Z|-1$ premiers branchements sont distincts.**

On retire les entrées isolées. Il reste au moins $|Z|$ entrées et, par Q3.2.2(a), une seule sortie, le sommet interne $s_f$. La taille ne change pas. En appliquant Q3.2.1 avec au moins $|Z|-1$ branchements, on trouve

$$\boxed{L_\Omega(f)\ge 2|Z|-2}$$

**3.** La fonction $f_c$ teste si la somme ordinaire des bits vaut exactement $c$. Pour chaque paire $i,j$, on impose aux $n-2$ autres bits un nombre choisi de 1.

| Nombre de 1 fixé | Domaine d’utilisation | Fonction des deux bits restants |
|---|---|---|
| $c-1$ | Tous les seuils de l’énoncé | $x_i\oplus x_j$ |
| $c$ | $c\le n-2$ | $\neg x_i\wedge\neg x_j$ |
| $c-2$ | $c=n-1$ | $x_i\wedge x_j$ |

En effet, si les autres bits totalisent $p$ unités, les deux bits laissés libres doivent totaliser $c-p$. Un total de 1 laisse deux possibilités, tandis qu’un total de 0 ou de 2 ne laisse qu’un seul couple. Le dernier poids vaut $n-3$, admissible car $n\ge3$. On dispose ainsi des deux types pour chaque paire. En prenant $Z$ égal à l’ensemble des indices, on obtient pour tout $c$ considéré

$$\boxed{L_\Omega(f_c)\ge 2n-2}$$

**Vérification à trois variables.** Pour le test « exactement un 1 », fixer le troisième bit à 0 exige exactement un 1 parmi les deux premiers. Le fixer à 1 impose au contraire que les deux premiers soient nuls. On obtient bien les deux types prévus et la borne donne au moins quatre portes.

> [!PIEGE]
> Un sommet de degré sortant deux peut être une entrée. Le comptage porte sur toutes les origines d’arcs. De plus, pour additionner les contributions de plusieurs chemins, il faut prouver que les sommets comptés sont distincts. C’est la raison du choix du premier branchement.

### Q3.5

> [!INDICATION]
> Comparer le nombre de tables de vérité au nombre de descriptions de circuits. Une même fonction peut admettre plusieurs descriptions. Dans quel sens cela donne-t-il une inégalité ?

> [!INDICATION]
> Décrire une porte par ses parents et sa table. Ne pas oublier de désigner le sommet qui donne le résultat. Conserver le facteur $1/n$ du seuil lorsque l’on majore le nombre de sommets.

#### Solution

**Rappel de cours.** Pour définir une application d’un ensemble à $a$ éléments vers un ensemble à $b$ éléments, on choisit indépendamment une image pour chaque élément de départ. Il existe donc $b^a$ applications. Ici les arguments sont eux-mêmes des mots binaires.

Une table de vérité de $n$ variables contient $2^n$ bits libres, donc

$$|\Gamma_n|=2^{2^n}$$

Posons $L=\lfloor 2^{n-1}/n\rfloor$ et $N=n+L$. Tout circuit de taille au plus $L$ se complète à taille $L$ par des identités inutilisées, en conservant le sommet résultat. Numérotons ses portes dans l’ordre topologique après les entrées.

À chaque rang, on a au plus $4N$ choix pour une porte unaire et $16\binom N2$ pour une porte binaire, car l’ordre des deux parents distincts est fixé par leurs indices. La somme vaut $8N^2-4N$. Il reste au plus $N$ choix du sommet résultat. Le nombre $M$ de fonctions calculables avec au plus $L$ portes vérifie donc

$$M\le N(8N^2)^L$$

Cette estimation autorise même des choix de parents qui seraient trop tardifs dans l’ordre topologique. En outre, deux descriptions peuvent produire la même fonction. Dans les deux cas le dénombrement surestime le nombre de fonctions accessibles, ce qui convient pour prouver qu’il en manque.

Pour $n\ge8$, on a $n^2\le 2^{n-1}$ par récurrence, puisque le carré croît alors d’un facteur inférieur à 2. Ainsi $N\le 2^n/n$, donc $N\le 2^{n-3}$.

Le logarithme binaire du nombre de choix par porte est alors majoré par $3+2(n-3)$, soit $2n-3$. Le facteur $N$ qui désigne le résultat ajoute au plus $n$ au logarithme total. En remplaçant ensuite $L$ par le seuil non arrondi, on obtient successivement

$$\log_2 M\le n+(2n-3)L$$

$$\log_2 M\le 2^n+n-\frac{3\cdot 2^{n-1}}{n}$$

Le dernier terme soustrait vaut au moins $3n$. On a donc $\log_2 M<2^n$. Au moins une table échappe à ces circuits. Sa taille minimale est un entier supérieur ou égal à $L+1$, d’où

$$\boxed{L_\Omega(f_n)>\frac{2^{n-1}}{n}}$$

> [!METHODE]
> Le dénombrement établit l’existence d’une fonction difficile sans en donner la table. La borne est bien plus grande que les bornes linéaires précédentes, mais elle ne s’applique pas automatiquement à une fonction précise telle que le test de poids.

## Bilan

**Trois méthodes à retenir**

- **Choisir le sens d’un parcours.** En Q1.2 on attend que les parents soient classés. En Q1.4 et Q1.5 il faut au contraire disposer des résultats des fils. Le bon ordre se lit dans les données qu’utilise une itération.
- **Réduire le nombre de variables.** En Q2.2 une spécialisation met en évidence une porte utile. En Q3.4 deux spécialisations incompatibles obligent le circuit à comporter des branchements. En Q3.3 la liberté sur les adresses abandonnées permet une substitution plus générale.
- **Préciser ce que l’on compte.** Pour une taille, compter les portes distinctes et tenir compte des calculs partagés. Pour une profondeur, suivre un chemin le plus long. Pour une borne inférieure, expliquer pourquoi tout circuit admissible est concerné.

**Pour reprendre le sujet.** Refaire la trace de Q1.4 en inversant provisoirement l’ordre des fils. La fermeture reste correcte, mais un détour peut être découvert après l’arc direct et la justification du coût change. Refaire ensuite Q2.4 avec une seule entrée, en dessinant les copies nécessaires. Enfin, reprendre Q3.5 en inscrivant séparément le coût du choix des parents, de la table et du sommet résultat.

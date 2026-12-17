# ENS PC — Informatique 2004 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

L’épreuve dure **quatre heures**. Pour la filière PC, groupe I, elle est commune aux ENS de Paris et Lyon. Elle comporte 13 questions. Deux mots, **choisir** et **vérifier**, résument la différence entre les sommets OU et ET. Dans un graphe on cherche à atteindre une cible. Dans un automate on cherche à lire un même mot avec succès sur toutes les branches imposées.

- **Q1 à Q7.** On passe des équations d’accessibilité au calcul d’une relation entière, puis à un algorithme linéaire pour un seul couple de sommets. Les outils utiles sont l’inclusion, la récurrence, les tableaux de booléens et les listes de prédécesseurs.
- **Q8 à Q13.** On étudie des arbres de calcul et leur traduction en opérations sur les ensembles d’états. On en déduit la complémentation, un test d’acceptation et une conversion en automate non déterministe. La dernière question fait intervenir l’addition binaire.

**Organisation possible.** Prévoir 1 h 15 pour Q1 à Q5, 40 min pour Q6 et Q7, 55 min pour Q8 à Q11, 1 h pour Q12 et Q13 et 10 min de relecture. Q4 et Q8 sont de bons points d’entrée. Si une preuve de Q1 ou Q2 résiste, tester la formule sur un très petit graphe avant de poursuivre. La difficulté principale de Q13 est de traduire une opération sur les bits avec un seul type de transition par état et par lettre.

Le sujet laisse le choix du langage. On emploie Python. Les programmes de la première partie se complètent d’une question à l’autre. Dans les coûts, $N$ désigne le nombre de sommets et $M$ le nombre d’arêtes. La lecture d’une case coûte une opération. Les ajouts en fin de liste prennent un temps total linéaire en leur nombre.

## 1 — Accessibilité dans les graphes ET/OU

**Rappel de cours.** Fixons un sommet $s$ et une cible $t$ distincte de $s$. Dans une application compatible, pour que $t$ figure dans l’image de $s$, il faut et il suffit de la trouver chez **au moins un** successeur dans le cas OU, chez **tous** dans le cas ET. La cible $s$ elle-même est toujours incluse par l’ajout du singleton $\{s\}$.

### Q1

> [!INDICATION]
> Remplacer les images de tous les successeurs par $V$. Distinguer le cas où la liste des successeurs est vide.

> [!INDICATION]
> Pour une cible différente du sommet, écrire la condition d’appartenance à une union en utilisant « il existe ». Que permet la définition du graphe sur le degré sortant ?

#### Solution

Notons $C$ l’application constante de valeur $V$. En un sommet qui possède au moins un successeur, on réunit ou on intersecte une famille non vide dont chaque terme vaut $V$. On trouve $V$, et y ajouter le sommet ne change rien.

Si $s$ n’a aucun successeur, la condition « tous les successeurs conviennent » est vraie pour chaque cible, et « il existe un successeur qui convient » est fausse pour chaque cible. Ainsi, en travaillant dans $V$,

$$\bigcap_{u\in\varnothing} C(u)=V.$$

$$\bigcup_{u\in\varnothing} C(u)=\varnothing.$$

Au sommet ET la formule reste vérifiée. Au sommet OU elle redonne seulement $\{s\}$. Pour deux sommets isolés 1 et 2 avec 1 de type OU, elle donnerait en 1 le singleton $\{1\}$, alors que $C(1)$ contient aussi 2.

**Lorsque $N\ge 2$, la constante est compatible si et seulement si chaque sommet OU a au moins un successeur.** Avec un seul sommet, son singleton est déjà $V$. Avec zéro sommet, aucune condition n’est à vérifier.

> [!METHODE]
> Pour retrouver les conventions de famille vide, chercher l’élément neutre de l’opération. Réunir un ensemble avec l’ensemble vide le conserve. L’intersecter avec l’univers le conserve aussi.

### Q2

> [!INDICATION]
> Choisir une cible $t$ et examiner séparément les sommets ET et OU. Dans le cas OU, repérer les deux choix de successeur permis par les deux applications.

> [!INDICATION]
> Essayer un sommet qui se sépare en deux branches, chacune munie d’une boucle sur elle-même. Quelles libertés donne la formule de compatibilité sur une telle boucle ?

#### Solution

Notons $h$ l’intersection point par point de $g_1$ et $g_2$. Au sommet ET, pour une cible autre que le sommet lui-même, demander que chaque successeur contienne la cible dans les deux applications revient bien à la demander pour chaque application chez tous les successeurs.

Au sommet OU, les deux applications peuvent obtenir la même cible par des branches différentes. Construisons un graphe où ce choix est indispensable. Tous les sommets sont OU. Le sommet $r$ a deux successeurs $x,y$, et les trois sommets $x,y,t$ ont chacun pour unique successeur eux-mêmes. Sur une telle boucle, la seule condition est que l’image du sommet le contienne. Prenons les ensembles suivants.

| Sommet | $g_1$ | $g_2$ | $h$ |
|---|---|---|---|
| $r$ | $V$ | $V$ | $V$ |
| $x$ | $\{x,t\}$ | $\{x\}$ | $\{x\}$ |
| $y$ | $\{y\}$ | $\{y,t\}$ | $\{y\}$ |
| $t$ | $\{t\}$ | $\{t\}$ | $\{t\}$ |

Les trois boucles satisfont la condition. Pour $g_1$, le sommet $x$ apporte la cible $t$ à la racine. Pour $g_2$, c’est $y$ qui l’apporte. Dans les deux cas l’union, complétée par $\{r\}$, vaut bien $V$.

En revanche, la formule appliquée aux successeurs dans $h$ donne

$$\{r\}\cup h(x)\cup h(y)=\{r,x,y\}.$$

Or $h(r)$ contient aussi $t$. **L’intersection n’est donc pas nécessairement compatible**, même lorsque tous les sommets ont un successeur.

> [!PIEGE]
> « Chacune des deux applications admet un témoin » ne garantit pas l’existence d’un témoin commun. Pour invalider la fermeture par intersection, il faut aussi vérifier les équations aux autres sommets, d’où les boucles.

### Q3

> [!INDICATION]
> Partir de ce que toute application compatible doit contenir en chaque sommet. Appliquer simultanément toutes les équations pour produire une suite d’approximations.

> [!INDICATION]
> Comparer deux approximations successives, puis chaque approximation à une application compatible arbitraire. Les deux comparaisons n’ont pas le même rôle.

#### Solution

**Rappel de cours.** Un point fixe d’une transformation $F$ est un objet $g$ tel que $F(g)=g$. Ici, on compare les applications par inclusion en chaque sommet. La notation $g\subseteq h$ signifie que $g(s)\subseteq h(s)$ pour tout $s$.

Soit $H_s(g)$ l’union des images des successeurs de $s$ quand $s$ est OU, leur intersection quand il est ET. On regroupe les équations de compatibilité dans la transformation

$$F(g)(s)=\{s\}\cup H_s(g).$$

Agrandir chaque image ne peut faire disparaître une cible déjà présente chez un successeur, ni une cible déjà présente chez tous. La transformation $F$ est donc croissante.

**Existence.** Tout point fixe contient le sommet de départ dans son image. On prend donc pour première approximation

$$U_0(s)=\{s\}.$$

On effectue ensuite les mises à jour simultanées

$$U_{k+1}=F(U_k).$$

Le singleton de départ est conservé, donc $U_0\subseteq U_1$. En appliquant successivement la croissance de $F$, on obtient $U_k\subseteq U_{k+1}$ pour tout $k$. Or une inclusion stricte ajoute au moins un couple (départ, cible) à une relation qui ne peut en compter que $N^2$. Une égalité survient donc à un rang fini. La valeur obtenue, notée $U$, est compatible.

**Minimalité.** Fixons une application compatible $g$. Elle contient $U_0$. Si elle contient $U_k$, la croissance montre que $F(g)$ contient $F(U_k)$. Comme $F(g)=g$, la récurrence se poursuit. Au rang de stabilisation, on en déduit $U\subseteq g$.

**Unicité.** Deux applications compatibles contenues dans toutes les autres sont en particulier contenues l’une dans l’autre. La construction donne donc bien

$$\boxed{A_{\mathcal G}=U}.$$

> [!METHODE]
> Sur un ensemble fini, une suite croissante finit par s’arrêter. Il faut établir cette croissance dès le premier pas. La seule croissance de la transformation justifie ensuite l’hérédité. La comparaison à toute solution prouve que le point fixe atteint est le plus petit.

### Q4

> [!INDICATION]
> Représenter un ensemble par les réponses aux $N$ questions d’appartenance. Pour deux ensembles, déterminer l’opération à effectuer sur une paire de cases de même indice.

> [!INDICATION]
> Pour combiner plusieurs lignes, prévoir un accumulateur qui convienne même si aucune ligne n’est lue. Pour le coût du dernier test, dénombrer les lignes lues sur l’ensemble du graphe.

#### Solution

Un sommet est un entier de 1 à $N$. Les ensembles sont des listes de booléens de longueur $N+1$, dont la case 0 est inutilisée. Pour un ensemble `S`, `S[x]` vaut vrai exactement si $x$ appartient à $S$. Chaque `g[s]` est ainsi une ligne de la relation. Pour les arêtes, `G[s]` est la liste sans répétition des successeurs de $s$. Enfin `est_et[s]` vaut vrai pour les sommets ET.

**1 à 3. Tests et union de deux ensembles.**

```python
def appartient(x, S):
    return S[x]

def egaux(S, T):
    for x in range(1, len(S)):
        if S[x] != T[x]:
            return False
    return True

def union(S, T):
    U = [False] * len(S)
    for x in range(1, len(S)):
        U[x] = S[x] or T[x]
    return U
```

1. La lecture d’une case est précisément le test demandé. Elle coûte **$O(1)$**.
2. Un seul indice où les réponses diffèrent suffit à exclure l’égalité. Si la boucle va au bout, les ensembles ont les mêmes éléments. Dans le pire cas, celui de deux ensembles égaux par exemple, on lit les $N$ paires de cases, en **$O(N)$**.
3. Pour chaque indice, le OU traduit l’appartenance à l’un ou l’autre des ensembles, y compris aux deux. L’initialisation et le parcours du résultat coûtent **$O(N)$**.

**4. Union des images.** On écrit une fonction de calcul de l’union qui pourra aussi servir au test de compatibilité dans le cas ET.

```python
def fusion(indices, g, conjonction):
    R = [conjonction] * len(g)
    R[0] = False
    for s in indices:
        for x in range(1, len(g)):
            if conjonction:
                R[x] = R[x] and g[s][x]
            else:
                R[x] = R[x] or g[s][x]
    return R

def union_images(S, g):
    indices = [s for s in range(1, len(S)) if S[s]]
    return fusion(indices, g, False)
```

Après lecture des $k$ premiers indices, une case de `R` vaut vrai si la cible correspondante appartient à au moins une des $k$ lignes dans le cas OU, à chacune dans le cas ET. C’est vrai dès $k=0$ grâce au choix de `conjonction` comme bit initial. Ajouter une ligne par OU ou par ET conserve la propriété.

Le premier parcours de `S` fournit ses indices en temps $O(N)$. On initialise `R` puis on parcourt $|S|$ lignes, ce qui donne le coût total

$$\boxed{O(N(1+|S|))}.$$

**5. Compatibilité.** Pour retrouver $F(g)(s)$, on calcule d’abord la combinaison demandée par le type de $s$, puis on force à vrai la case du sommet lui-même.

```python
def compatible(G, est_et, g):
    for s in range(1, len(G)):
        R = fusion(G[s], g, est_et[s])
        R[s] = True
        if not egaux(R, g[s]):
            return False
    return True
```

On refuse dès qu’une équation échoue. Si la boucle se termine, chaque ligne est bien celle d’un point fixe. Pour $s$ fixé, l’initialisation et la comparaison coûtent $O(N)$, et les lectures des lignes des successeurs coûtent $O(N|G(s)|)$. Chaque arête a une unique origine, donc la somme des degrés sortants vaut $M$. Le pire coût est

$$\boxed{O(N(N+M))}.$$

> [!PIEGE]
> Si le sommet est OU, sa propre case doit valoir vrai. Réutiliser la ligne entière `g[s]` comme valeur initiale de l’union masquerait des cibles injustifiées. Par exemple, le tableau $h$ de Q2 risquerait alors de passer le test.

### Q5

> [!INDICATION]
> Relever d’abord les flèches qui partent de chaque sommet, puis la forme du sommet. Pour les carrés à plusieurs successeurs, regarder les éléments communs aux lignes du rang précédent.

> [!INDICATION]
> Pour majorer le nombre de tours, fixer une seule cible $t$. Que faut-il savoir au rang $k$ pour décider quels sommets pourront l’atteindre au rang suivant ?

> [!INDICATION]
> Comparer la suite de Q3 à celle du sujet. Utiliser la croissance de la première pour expliquer pourquoi la conservation de toute la ligne précédente est permise.

#### Solution

**1. Les sept rangs.** Les carrés 1, 4, 6 et 8 sont de type ET. Les cercles sont de type OU. Entre 6 et 9 il y a une flèche dans chaque sens. Sur la diagonale entre 8 et 3, la flèche va de 8 vers 3.

À partir des singletons, une ligne OU incorpore tout ce que l’on trouve dans les lignes de ses successeurs. Ainsi 3 a pour successeurs 4 et 6, donc $A_1(3)=\{3,4,6\}$. Pour une ligne ET, on cherche ce que tous les successeurs ont en commun. Le sommet 6 a deux successeurs distincts. Leurs singletons sont disjoints, donc $A_1(6)=\{6\}$. Au tour suivant,

$$A_1(7)\cap A_1(9)=\{7,8\}\cap\{6,8,9\}.$$

Le seul élément commun est 8. On obtient $A_2(6)=\{6,8\}$.

Dans le tableau, les chiffres d’une case donnent les sommets de l’ensemble. La colonne $G(s)$ permet de refaire le calcul sans la figure.

| $s$ | Type | $G(s)$ | $A_0$ | $A_1$ | $A_2$ | $A_3$ | $A_4$ | $A_5$ | $A_6$ |
|---|---|---|---|---|---|---|---|---|---|
| 1 | ET | 3 | 1 | 13 | 1346 | 1346 | 13468 | 13468 | 13468 |
| 2 | OU | 1 | 2 | 12 | 123 | 12346 | 12346 | 123468 | 123468 |
| 3 | OU | 46 | 3 | 346 | 346 | 3468 | 3468 | 3468 | 3468 |
| 4 | ET | 25 | 4 | 4 | 4 | 34 | 346 | 346 | 3468 |
| 5 | OU | 8 | 5 | 58 | 358 | 34568 | 34568 | 34568 | 34568 |
| 6 | ET | 79 | 6 | 6 | 68 | 368 | 3468 | 3468 | 3468 |
| 7 | OU | 8 | 7 | 78 | 378 | 34678 | 34678 | 34678 | 34678 |
| 8 | ET | 3 | 8 | 38 | 3468 | 3468 | 3468 | 3468 | 3468 |
| 9 | OU | 68 | 9 | 689 | 3689 | 34689 | 34689 | 34689 | 34689 |

Pour vérifier la dernière modification, regarder la ligne 4. Ses successeurs sont 2 et 5. Le sommet 8 apparaît au rang 1 chez 5, mais seulement au rang 5 chez 2. Il peut donc entrer en ligne 4 au rang 6. À partir de cette dernière colonne, une nouvelle mise à jour ne change plus rien.

**2. Un rang valable pour toutes les lignes.** La relation au rang $k$ peut se lire comme un tableau dont les lignes sont les départs et les colonnes les cibles. Prenons la colonne de $t$ et notons

$$X_k(t)=\{s\in V\mid t\in A_k(s)\}.$$

Initialement, $X_0(t)$ contient uniquement $t$. En un tour, on conserve la colonne et on complète les cases selon deux règles.

- Un sommet OU entre dans la colonne quand au moins un de ses successeurs y était.
- Un sommet ET entre dans la colonne quand tous ses successeurs y étaient.

Ces règles utilisent uniquement la colonne de $t$. Lorsqu’elle reste inchangée pendant un tour, le tour suivant lui applique la même opération avec les mêmes données. Elle est donc définitivement stable. Avant cela, chaque tour ajoute au moins un sommet aux précédents. Il reste au départ $N-1$ sommets possibles. Toutes les colonnes avançant ensemble, on peut prendre, pour un graphe non vide,

$$\boxed{M_{\mathrm{stab}}=N-1}.$$

Pour un graphe vide, on prend 0. La borne pour un graphe non vide est atteinte sur une chaîne OU de $N$ sommets, chaque arête allant vers le sommet suivant. La dernière cible progresse d’une place par tour en remontant la chaîne.

**3. Pourquoi retrouve-t-on le bon point fixe ?** La stabilisation de la récurrence du sujet garantit que la combinaison des successeurs est incluse dans la ligne stable. Pour avoir une égalité avec l’équation de compatibilité, on compare directement les itérés à ceux de Q3.

Par croissance de la suite $U_k$, la ligne $U_{k+1}(s)$ contient déjà $U_k(s)$. Elle contient aussi $H_s(U_k)$ par définition. Inversement, réunir ces deux ensembles fournit en particulier le singleton $\{s\}$ et la combinaison des lignes des successeurs. On a donc

$$U_{k+1}(s)=U_k(s)\cup H_s(U_k).$$

C’est la récurrence de l’énoncé avec les mêmes singletons de départ. Les deux suites coïncident à chaque rang. La limite de Q3 est la plus petite application compatible, d’où

$$\boxed{A=A_{\mathcal G}}.$$

**4. Calcul simultané.** Les fonctions `fusion` et `union` viennent de Q4.

```python
def accessibilite(G, est_et):
    N = len(G) - 1
    g = [[False] * (N + 1) for _ in range(N + 1)]
    for s in range(1, N + 1):
        g[s][s] = True
    for _ in range(N - 1):
        h = [None] * (N + 1)
        for s in range(1, N + 1):
            R = fusion(G[s], g, est_et[s])
            h[s] = union(g[s], R)
        g = h
    return g
```

Au début d’un tour d’indice $k$ compté depuis 0, `g` représente $A_k$. Toutes les lectures de successeurs se font dans `g`, toutes les écritures dans `h`. L’affectation finale rend donc disponible exactement le rang suivant. La borne prouvée en 2 dispense d’un test d’arrêt supplémentaire.

L’initialisation coûte $O(N^2)$. Un tour calcule $N$ unions avec les anciennes lignes et parcourt une ligne par arête, en $O(N(N+M))$. Au total, le temps est **$O(N^2(N+M))$**. Deux tableaux de $N$ lignes suffisent, soit **$O(N^2)$** cases auxiliaires.

> [!PIEGE]
> Une modification sur place peut propager une information le long de plusieurs arêtes au même tour. Sur la figure, si l’on actualise la ligne 1 avant la ligne 2, le sommet 3 risque d’apparaître en ligne 2 dès le rang 1. Il faut attendre le rang 2.

### Q6

> [!INDICATION]
> Traduire la condition d’intersection non vide en choisissant un élément $t$ de cette intersection. Reprendre ensuite la lecture par colonnes de Q5.

> [!INDICATION]
> Pour éprouver une méthode qui regrouperait toutes les cibles au départ, essayer un sommet ET de successeurs $x$ et $y$, chacun ne pouvant atteindre que lui-même.

#### Solution

Un départ $s$ convient s’il existe une cible commune à $S$ et à $A_{\mathcal G}(s)$. On sait calculer l’ensemble de ces départs pour une cible fixée. D’après Q5, pour $N\ge 1$,

$$\boxed{A_{\mathcal G}^{-1}(S)=\bigcup_{t\in S} X_{N-1}(t)}.$$

Pour une cible, on n’a besoin que de deux colonnes successives. `any` vaut vrai dès qu’un terme est vrai et `all` exige que chaque terme soit vrai. Sur une liste vide, leurs valeurs respectives sont faux et vrai.

```python
def inverse(G, est_et, S):
    N = len(G) - 1
    resultat = [False] * len(G)
    for t in range(1, len(G)):
        if not S[t]:
            continue
        X = [False] * len(G)
        X[t] = True
        for _ in range(N - 1):
            Y = X.copy()
            for s in range(1, len(G)):
                valeurs = (X[u] for u in G[s])
                ok = all(valeurs) if est_et[s] else any(valeurs)
                Y[s] = X[s] or ok
            X = Y
        resultat = union(resultat, X)
    return resultat
```

La colonne `X` est initialisée au singleton de la cible. La copie `Y` conserve les cases déjà vraies et gagne précisément celles autorisées par les deux règles. Par récurrence, après $k$ tours `X` représente $X_k(t)$. Après chaque cible, `resultat` réunit toutes les colonnes définitives déjà traitées. S’il n’y a aucune cible, il garde sa valeur vide.

Un tour parcourt les sommets et au plus les $M$ arêtes. Il coûte $O(N+M)$, copie de la colonne comprise. On exécute $N-1$ tours puis une union par cible, après un parcours de $S$ en $O(N)$. Le temps est **$O(N+|S|N(N+M))$**, l’espace auxiliaire **$O(N)$**.

> [!PIEGE]
> Soit $r$ de type ET, avec deux successeurs $x$ et $y$ munis chacun de sa seule boucle. Dans la plus petite solution, les images de ces deux sommets sont les singletons $\{x\}$ et $\{y\}$. Leur intersection est vide, donc $r$ n’atteint que lui-même. Avec $S=\{x,y\}$, une colonne initialisée à tout $S$ ferait pourtant entrer $r$. On a besoin de la **même cible** sur les deux branches.

### Q7

> [!INDICATION]
> Pour la complexité, suivre un compteur pendant toute l’exécution. Combien de fois une décrémentation peut-elle le faire passer exactement par zéro ?

> [!INDICATION]
> Distinguer les sommets en attente dans $S$ de ceux déjà traités dans $T$. Relier les décrémentations du compteur d’un sommet aux successeurs déjà traités. Examiner à part la cible et les compteurs initialement nuls.

> [!INDICATION]
> Prouver les deux inclusions séparément. À l’insertion, chercher ce qui justifie l’accessibilité. À l’arrêt, décrire ce que l’on sait d’un sommet qui manque encore à $T$.

#### Solution

**1. Coût du programme imprimé.** La pile $S$ contient au départ la cible $s_0$, dont le compteur est mis à zéro. À chaque tour, on retire un sommet $u$ de la pile, on l’ajoute à $T$, puis on décrémente le compteur de chacun de ses prédécesseurs. On empile un prédécesseur quand la nouvelle valeur est zéro.

Un compteur modifié décroît strictement. Après avoir pris la valeur zéro, il peut devenir négatif, mais il ne revient plus à zéro. La cible elle-même ne peut donc pas être empilée une seconde fois. Il y a au plus $N$ retraits. Chaque liste de prédécesseurs n’est parcourue qu’au retrait de son sommet, soit au plus $M$ entrées au total. La complexité est **$O(N+M)$**.

**2. Validité du résultat.** Le programme imprimé attend une décrémentation pour découvrir tout sommet autre que la cible. Or, en un sommet ET sans successeur, la condition universelle est vraie dès le départ. Prenons deux sommets isolés $s_0$ et $u$, avec $u$ de type ET. Le programme rend $\{s_0\}$. La compatibilité impose pourtant $A_{\mathcal G}(u)=V$, donc $u$ doit aussi être rendu.

Il suffit de **mettre dans la pile initiale tous les compteurs nuls après avoir annulé celui de la cible**, chaque sommet une seule fois. Cela coûte $O(N)$. On retrouve exactement la figure 2 si aucun autre sommet ET n’est sans successeur.

**Rappel de cours.** Un invariant de boucle doit être vrai à l’initialisation et être rétabli avant le test suivant. Ici, on l’énonce entre deux retraits, quand la liste des prédécesseurs du sommet précédent a été entièrement traitée.

Notons $d(s)$ le compteur avant forçage. Il vaut le nombre de successeurs pour ET et 1 pour OU. Pour tout sommet distinct de $s_0$, l’invariant est

$$n(s)=d(s)-|G(s)\cap T|.$$

Il est vrai pour $T$ vide. Quand on ajoute $u$ à $T$, seuls ses prédécesseurs gagnent un successeur traité, et chacun subit exactement une décrémentation. Pour la cible, l’initialisation forcée donne à la place

$$n(s_0)=-|G(s_0)\cap T|.$$

**Tout sommet empilé accède à la cible.** C’est vrai des sommets initiaux par réflexivité et par intersection vide. Si un nouveau sommet OU passe à zéro, un de ses successeurs est déjà traité. Pour un ET, ils le sont tous. Ces successeurs ont déjà été empilés et accèdent à la cible par récurrence. La compatibilité de $A_{\mathcal G}$ justifie l’insertion.

**Tout sommet qui accède à la cible est traité.** À l’arrêt, un sommet absent de $T$ n’a jamais été empilé et possède un compteur strictement positif. S’il est OU, aucun de ses successeurs n’est dans $T$. S’il est ET, au moins un successeur manque à $T$. Ainsi $T$ contient $s_0$ et l’application des deux règles de Q5 ne peut plus l’agrandir. Il contient par récurrence toutes les colonnes $X_k(s_0)$ et donc la colonne stable.

$$\boxed{T=A_{\mathcal G}^{-1}(\{s_0\})}.$$

**3. Construction des prédécesseurs et des seuils.** On lit chaque arête une fois dans le sens direct et on l’enregistre dans le sens inverse.

```python
def preparer(G, est_et):
    prec = [[] for _ in G]
    n = [0] * len(G)
    for s in range(1, len(G)):
        for u in G[s]:
            prec[u].append(s)
            n[s] += 1
        if not est_et[s]:
            n[s] = 1
    return prec, n
```

La liste `prec[u]` reçoit $s$ pour chaque arête de $s$ vers $u$. Une telle arête ne figure qu’une fois dans les données. Les listes sont donc sans répétition. Le compteur totalise le degré sortant, puis la valeur 1 le remplace sur les sommets OU, y compris ceux sans successeur. La construction prend **$O(N+M)$** en temps et en espace.

**4. Test pour un couple.** On représente $T$ par un tableau de booléens. La liste `pile` joue le rôle de $S$. On copie les seuils pour pouvoir réutiliser la même préparation avec différentes cibles.

```python
def colonne(prec, seuils, t):
    n = seuils.copy()
    n[t] = 0
    pile = [s for s in range(1, len(n)) if n[s] == 0]
    traite = [False] * len(n)
    while pile:
        u = pile.pop()
        traite[u] = True
        for s in prec[u]:
            n[s] -= 1
            if n[s] == 0:
                pile.append(s)
    return traite

def accessible(G, est_et, s, t):
    prec, seuils = preparer(G, est_et)
    return colonne(prec, seuils, t)[s]
```

Pour tester si $s$ accède à $t$, on remonte les arêtes **depuis $t$**. La case d’indice $s$ de la colonne de $t$ donne la réponse. Toutes les étapes tiennent dans **$O(N+M)$** opérations.

Sur la figure 1, pour la cible 8, on découvre d’abord 5, 7 et 9. Les deux derniers permettent ensemble de valider 6, puis on remonte par 3, 1 et 2. Le sommet 4 attend que 2 et 5 aient été traités. On retrouve ainsi les neuf départs de la colonne de cible 8.

> [!METHODE]
> Quand un calcul répète des balayages complets, chercher l’événement qui rend une nouvelle case vraie. Ici, chaque sommet traité informe exactement ses prédécesseurs. Pour accélérer Q6, on prépare les listes une fois, puis on appelle `colonne` pour chaque cible de $S$ et on réunit les réponses. Le temps devient $O((1+|S|)(N+M))$.

## 2 — Automates alternants

**Rappel de cours.** La profondeur d’un nœud indique combien de lettres ont déjà été lues sur sa branche. Sur la lettre suivante $a$, le type $\tau(q,a)$ impose de choisir un successeur si c’est un OU, ou de construire un fils par successeur si c’est un ET. Les choix des branches peuvent être différents, mais à profondeur égale toutes lisent la même lettre.

Il y a deux façons de finir une branche avec succès. Si le mot est épuisé, l’état doit être final. S’il reste une lettre, une transition `true`, c’est-à-dire un ET vide, arrête la branche sur place. Un OU vide, noté `false`, ne fournit aucun choix possible.

### Q8

> [!INDICATION]
> Lire la case de la table correspondant à la racine et à la première lettre. Quelle partie de l’arbre est commune aux trois mots ?

> [!INDICATION]
> Repérer les cases `true`. Pour choisir un fils sur une disjonction, regarder si la lettre suivante permettra d’atteindre une de ces cases.

#### Solution

En $q_0$, le premier 0 impose $q_1\land q_0$. On doit donc réussir sur le suffixe de trois lettres depuis **chacun** de ces deux états. Aucun état n’est final. Il faut terminer toutes les branches avant la profondeur 4.

Les deux possibilités de réussite immédiate sont $q_1$ sur 0 et $q_2$ sur 1. Dans le tableau, chaque couple indique l’état du nœud et le suffixe restant à ce nœud. Les deux colonnes d’un même mot sont les deux branches qui descendent de la racine. La dernière paire de chaque case indique le nœud où l’on utilise `true`.

| Mot | Branche issue de $q_1$ | Branche issue de $q_0$ |
|---|---|---|
| $0101$ | $(q_1,101)$, $(q_1,01)$ | $(q_0,101)$, $(q_3,01)$, $(q_2,1)$ |
| $0110$ | $(q_1,110)$, $(q_1,10)$, $(q_1,0)$ | $(q_0,110)$, $(q_2,10)$ |
| $0111$ | $(q_1,111)$, $(q_0,11)$, $(q_2,1)$ | $(q_0,111)$, $(q_2,11)$ |

- **Sur $0101$**, le fils $q_1$ peut rester en $q_1$ sur 1 puis s’arrêter sur 0. Le fils $q_0$ choisit $q_3$ sur 1. Depuis $q_3$, le 0 impose $q_2$, qui s’arrête sur le dernier 1.
- **Sur $0110$**, le fils $q_1$ reste deux fois en $q_1$ pour atteindre le 0. Le fils $q_0$ choisit $q_2$ sur le premier 1 du suffixe et s’arrête sur le second. Le 0 final n’a plus à être lu sur cette branche.
- **Sur $0111$**, le fils $q_1$ choisit $q_0$. On choisit ensuite $q_2$ pour s’arrêter sur le dernier 1. L’autre fils choisit immédiatement $q_2$ et s’arrête sur le 1 suivant.

Ces trois arbres ne contiennent aucune feuille de profondeur 4. **Les trois mots sont acceptés.**

> [!PIEGE]
> `true` n’est pas un état final ajouté à l’arbre. Il indique que le nœud courant n’a aucun fils à produire. C’est pourquoi une branche peut réussir avec plusieurs lettres encore disponibles.

### Q9

> [!INDICATION]
> Comparer ce qui se passe en présence de plusieurs transitions possibles dans un automate non déterministe et dans chacun des deux types de nœud de l’automate alternant.

#### Solution

Dans un automate fini non déterministe à transitions étiquetées par des lettres, un mot est accepté s’il existe un chemin qui lit toutes les lettres depuis un état initial et aboutit à un état final. On cherche donc à conserver un choix de chemin.

Supposons d’abord l’état initial unique. Conservons l’ensemble des états, l’état initial, les états finaux et les destinations sur chaque lettre. Donnons le type OU à tous les couples état-lettre.

Chaque transition non vide produit un seul fils choisi parmi les destinations autorisées. Une transition sans destination vaut `false` et ne peut pas abréger le calcul avec succès. Les arbres réussis sont donc exactement les chemins acceptants de l’automate de départ. Pour le mot vide, la racine suffit et le test de finalité est inchangé.

Le nombre d’états est conservé. Chaque transition du premier automate contribue une fois à une liste de destinations du second. Avec cette convention, les tailles sont égales.

Si plusieurs états initiaux sont autorisés, on les garde comme états ordinaires et on ajoute un départ unique. Sur chaque lettre, il peut aller vers toutes les destinations possibles depuis l’un des anciens départs. Il est final si au moins un ancien départ est final, ce qui règle le mot vide. Cette opération ajoute un état et au plus autant de destinations qu’il y avait de transitions au départ.

$$\boxed{|\mathcal A_2|=O(|\mathcal A_1|)}.$$

### Q10

> [!INDICATION]
> Définir le succès pour un état de départ quelconque. Raisonner par récurrence sur la longueur du mot et commencer par le mot vide.

> [!INDICATION]
> Nier la phrase « au moins un des fils réussit », puis « tous les fils réussissent ». Vérifier aussi ce que donnent ces négations si la famille est vide.

#### Solution

**Rappel de cours.** Les lois de De Morgan échangent une disjonction et une conjonction lorsqu’on nie aussi chaque terme. Il faut ici que la négation soit réalisée à la fois par les transitions et par la condition de fin du mot.

Pour tout mot $v$, appelons $B(v)$ l’ensemble des états d’où l’on peut réussir sur $v$. Pour une lettre $a$ et un ensemble $Y$ d’états, on définit $\Phi_a(Y)$ en examinant chaque état.

- Dans le cas OU, on retient $q$ s’il existe une destination dans $Y$.
- Dans le cas ET, on retient $q$ si toutes ses destinations sont dans $Y$.

Un calcul sur le mot vide ne contient que sa racine. Pour lire $av$, chaque fils retenu doit réussir sur $v$. Réciproquement, on peut greffer sous la racine les calculs réussis de ces fils. On a donc les deux règles suivantes.

$$B(\epsilon)=Q_f$$

$$B(av)=\Phi_a(B(v))$$

Construisons $\mathcal A^c$ en conservant les états, l’état initial, l’alphabet et les destinations. Pour chaque couple état-lettre, on échange ET et OU. Les nouveaux états finaux sont ceux de $Q\setminus Q_f$.

Sur le mot vide, les ensembles d’états qui réussissent sont bien complémentaires. Supposons cette propriété acquise sur $v$.

- En un OU, échouer sur $av$ signifie que chaque destination échoue sur $v$. Par hypothèse de récurrence, toutes réussissent sur $v$ dans l’automate dual. C’est exactement le succès du ET dual.
- En un ET, échouer signifie qu’au moins une destination échoue sur $v$. Dans le dual, on peut la choisir pour réussir le OU.

L’argument est réversible dans les deux cas, y compris quand la liste est vide. En particulier, `true` et `false` sont échangés. La récurrence donne

$$B_{\mathcal A^c}(w)=Q\setminus B_{\mathcal A}(w).$$

En regardant l’appartenance de $q_0$, on conclut que

$$\boxed{L(\mathcal A^c)=A^*\setminus L(\mathcal A)}.$$

Il y a au plus deux lettres par état. Changer les types et les indicateurs de finalité coûte $O(|Q|)$, et même en recopiant toutes les destinations on reste en **$O(|\mathcal A|)$**.

### Q11

> [!INDICATION]
> Si plusieurs branches arrivent au même état à la même profondeur, de quelles données dépend encore leur succès ?

> [!INDICATION]
> Reprendre les ensembles de Q10. Déterminer l’ordre de parcours du mot qui permet de disposer des réponses des fils au moment de traiter le père.

#### Solution

Le succès d’un sous-arbre dépend de son état de départ et du suffixe restant. Il est donc inutile de construire toutes les branches qui posent la même question. On évalue d’abord le suffixe vide, puis celui formé de la dernière lettre, et ainsi de suite jusqu’au mot complet.

Les états sont numérotés à partir de 0. Le tableau `final` contient leurs indicateurs de finalité. Pour un état `q` et une lettre `a`, les destinations sont dans `delta[q][a]` et le type est donné par `est_et[q][a]`.

```python
def accepte(mot, initial, final, delta, est_et):
    apres = final
    for a in reversed(mot):
        avant = [False] * len(final)
        for q in range(len(final)):
            valeurs = (apres[r] for r in delta[q][a])
            avant[q] = all(valeurs) if est_et[q][a] else any(valeurs)
        apres = avant
    return apres[initial]
```

Avant un tour, `apres` représente $B(v)$ pour le suffixe déjà traité. C’est vrai initialement par le test sur le mot vide. Si la lettre précédente est $a$, les opérations `all` et `any` calculent les cases de $\Phi_a(B(v))$, donc celles de $B(av)$. Elles donnent aussi les bonnes valeurs sur les listes vides. Le test final porte ainsi sur l’appartenance de l’état initial à $B(w)$.

Pour une lettre, on initialise et on remplit $|Q|$ cases. Chaque liste de destinations de cette lettre est parcourue au plus une fois. La somme des longueurs de ces listes est majorée par le nombre de destinations de l’automate tout entier. Pour un mot non vide, le temps est donc

$$\boxed{O(|w|\,|\mathcal A|)}.$$

Seuls deux tableaux de **$O(|Q|)$** cases sont nécessaires. Le mot vide ne déclenche aucun tour et son test coûte **$O(1)$**.

> [!METHODE]
> Pour contrôler le sens du parcours, reprendre Q8. Sur le suffixe vide, aucun état ne réussit. Sur le suffixe $1$, seul $q_2$ réussit. Sur $01$, le nouvel ensemble est $\{q_1,q_3\}$. En effet, $q_1$ s’arrête et $q_3$ impose précisément $q_2$.

### Q12

> [!INDICATION]
> Le tableau de Q11 peut prendre un nombre fini de valeurs. Imaginer un état pour chacune. Dans quel sens le calcul de Q11 parcourt-il les lettres ?

> [!INDICATION]
> Pour lire $av$ de gauche à droite, déterminer quel ensemble doit figurer avant la lettre $a$ et quel ensemble doit figurer après. Déterminer aussi où le chemin doit se terminer.

#### Solution

Le test de Q11 calcule de droite à gauche les ensembles d’états qui acceptent chaque suffixe. Pour en faire un automate lisant de gauche à droite, on va lui permettre de choisir à chaque fois l’ensemble associé au suffixe restant. On vérifiera que ce choix concorde avec la lettre lue.

**Construction.** Les états sont tous les sous-ensembles de $Q$. Pour chaque sous-ensemble $Y$ et chaque lettre $a$, on calcule $\Phi_a(Y)$ puis on ajoute la transition

$$\Phi_a(Y)\xrightarrow{a}Y.$$

On prend pour états initiaux tous les ensembles qui contiennent $q_0$. On prend pour unique état final le sous-ensemble $Q_f$, car il correspond au suffixe vide. Plusieurs ensembles $Y$ peuvent avoir la même image par $\Phi_a$, d’où le non-déterminisme.

**Preuve.** Montrons que pour tout mot $v$, il existe un unique état depuis lequel ce mot mène à $Q_f$. Cet état est $B(v)$.

- Pour le mot vide, le seul départ possible est $Q_f$ lui-même.
- Supposons la propriété acquise pour $v$. Un chemin de mot $av$ qui se termine en $Q_f$ doit se trouver en $B(v)$ après sa première lettre. Or la construction place un arc de lettre $a$ vers $B(v)$ à partir d’une seule origine, $\Phi_a(B(v))$. Cette origine est $B(av)$. Réciproquement, cet arc suivi du chemin fourni par l’hypothèse donne bien un chemin complet.

Le mot $w$ est donc accepté si et seulement si $B(w)$ est un départ autorisé. Cela revient à demander que $q_0$ appartienne à $B(w)$. Les langages sont égaux.

Pour un unique départ, on ajoute comme en Q9 un état qui réunit les transitions sortantes des départs autorisés. Cet état est final si $q_0$ appartient à $Q_f$. On préserve ainsi le test du mot vide.

**Coût.** Posons $r=|Q|$. Les $2^r$ sous-ensembles sont décrits par des suites de $r$ bits. Pour les identifier, on peut construire un arbre binaire complet de profondeur $r$. Chaque bit indique à quel fils descendre, et la feuille désigne l’état. Trouver un état à partir de ses bits coûte donc $O(r)$.

Pour chaque tableau et chaque lettre, un tour de Q11 calcule l’origine de l’arc en $O(|\mathcal A_1|)$. L’identification de l’état et l’ajout de l’arc tiennent dans ce coût. Il y a $2^r$ tableaux et au plus deux lettres. Le regroupement éventuel des départs ajoute au plus une copie de chaque arc. L’algorithme prend donc un temps

$$\boxed{O(2^{|Q|}\,|\mathcal A_1|)}.$$

> [!PIEGE]
> L’arc dirigé de $Y$ vers $\Phi_a(Y)$ correspondrait à la lecture de droite à gauche. Même si $Q_f$ est vide, l’automate construit possède bien un état final, celui qui représente l’ensemble vide. Q8 montre pourquoi cette distinction est nécessaire.

### Q13

> [!INDICATION]
> Pour la première question, choisir un chemin acceptant et comparer les états visités à deux positions différentes. Que permettrait une coïncidence ?

> [!INDICATION]
> Pour la seconde, suivre l’indication de l’énoncé sur les longueurs impaires. Lorsqu’on passe de $k$ à $k+1$, dans quel cas une retenue parvient-elle au bit $i$ ?

> [!INDICATION]
> Deux lettres permettent de consacrer un niveau de l’arbre à un choix et le suivant à plusieurs vérifications simultanées. Prévoir aussi un test qui empêche de reconnaître une deuxième fois la même configuration binaire.

#### Solution

**1. Borne pour un automate non déterministe.** Prenons un chemin acceptant le seul mot de $L_n$. En comptant son départ et chaque arrivée, il présente $2^n+1$ positions. Si deux positions différentes portent le même état, on peut effacer le tronçon entre elles et poursuivre le chemin depuis cet état. On accepte alors un mot strictement plus court, ce qui contredit la définition de $L_n$. Les positions correspondent donc à **au moins $2^n+1$ états distincts**.

**2. Construction alternante.** Supposons $n\ge 1$ et posons $m=n-1$. Une fois le premier 1 lu, il doit rester un nombre impair de lettres, de la forme $2k+1$. La valeur voulue de $k$ est $2^m-1$, dont les $m$ bits de poids faible valent tous 1.

**Rappel de cours.** Ajouter 1 à un entier inverse le bit de poids faible. Un bit d’indice $i$ s’inverse exactement quand tous les bits d’indice strictement inférieur valent 1. Si l’un d’eux vaut 0, la retenue s’arrête avant le bit $i$.

Pour le mot $1^{2k+1}$, on lit les bits de $k$. On veut que l’état $B_{i,b}$ réussisse exactement quand le bit $i$ vaut $b$. On teste séparément les valeurs 0 et 1, car les transitions ne disposent pas d’une opération de négation. Un état $H$ doit garantir que $k$ est encore strictement inférieur à $2^m$.

Le seul état final est $z$. L’état initial est $p$. On abrège $\delta(q,1)$ en $\delta(q)$. Les indices de bit vont de $0$ à $m-1$, du poids faible au poids fort. L’indice $b$ vaut 0 ou 1.

$$\delta(z)=\mathrm{false}$$

$$\delta(p)=H\land\bigwedge_{i<m} B_{i,1}$$

$$\delta(H)=z\lor\bigvee_{j<m} D_j$$

$$\delta(D_j)=H\land B_{j,0}$$

Pour chaque bit, on introduit les transitions suivantes, avec un état $Y_{i,b,j}$ par indice $j<i$.

$$\delta(B_{i,0})=z\lor X_{i,0}\lor\bigvee_{j<i}Y_{i,0,j}$$

$$\delta(B_{i,1})=X_{i,1}\lor\bigvee_{j<i}Y_{i,1,j}$$

$$\delta(X_{i,b})=B_{i,1-b}\land\bigwedge_{j<i}B_{j,1}$$

$$\delta(Y_{i,b,j})=B_{i,b}\land B_{j,0}$$

Les indices commencent à 0. Dans chaque ligne, une famille vide de termes est simplement omise. Chaque transition ne comporte ainsi qu’un seul type d’opération. Si 0 fait partie de l’alphabet, toutes les transitions sur 0 sont `false`. Aucun calcul réussi ne peut s’arrêter avant un tel 0, car aucune transition sur 1 n’est `true`.

**Vérification sur les mots formés de 1.** Seul $z$ accepte le mot vide, et il refuse tout mot non vide. À longueur 1, la possibilité de choisir $z$ rend vrais $H$ et les $B_{i,0}$. Les $B_{i,1}$ sont faux. On a bien initialisé le compteur à zéro.

À longueur au moins 2, choisir $z$ échoue. Les états intermédiaires $X,Y,D$ conduisent en deux lettres à des tests sur un suffixe raccourci de deux lettres. À longueur paire, $H$ et les états de bits échouent donc par récurrence à partir du mot vide. En effet, chaque état intermédiaire impose au moins un de ces tests.

Passons de la longueur $2k+1$ à la longueur $2(k+1)+1$. Pour que $B_{i,b}$ réussisse, il y a deux possibilités.

- Choisir $X_{i,b}$ impose deux conditions sur $k$. Le bit $i$ doit valoir $1-b$ et tous les bits inférieurs doivent valoir 1. La retenue inverse alors ce bit. Au rang zéro, il n’y a aucun bit inférieur à contrôler.
- Choisir $Y_{i,b,j}$ exige un bit nul en position $j$ dans $k$. Le bit $i$ doit alors valoir déjà $b$. Il n’y a alors aucune retenue en position $i$.

Ces cas couvrent exactement la règle d’addition. Les tests de bits sont prouvés par récurrence. Quant à $H$, il réussit au pas suivant si et seulement s’il réussissait déjà et qu’un choix de $D_j$ atteste la présence d’un bit nul. Le dernier succès de $H$ a donc lieu pour $k=2^m-1$. Dès le pas suivant, $H$ échoue et ne peut plus redevenir vrai.

Par exemple, pour $n=3$, les deux bits se lisent du poids fort au poids faible dans ce tableau.

| Longueur restante | $k$ | Bits | $H$ |
|---|---|---|---|
| 1 | 0 | 00 | vrai |
| 3 | 1 | 01 | vrai |
| 5 | 2 | 10 | vrai |
| 7 | 3 | 11 | vrai |
| 9 | 4 | 00 | faux |

Depuis $p$, il faut lire une lettre puis satisfaire $H$ et tous les tests de bit à 1. Il reste donc exactement $2k+1$ lettres avec $k=2^m-1$. La longueur totale est

$$\boxed{1+(2(2^m-1)+1)=2^n}.$$

Pour $n=1$, il n’y a aucun bit. De l’état initial, on passe à $H$ puis à $z$, ce qui accepte exactement $11$. Pour $n=0$, on garde seulement l’arc de $p$ vers $z$ sur 1.

**Taille.** Pour un indice $i$ fixé, il y a deux valeurs de $b$ et $i$ choix du bit inférieur. En sommant, on trouve $m(m-1)$ états $Y$ de deux destinations chacun. Les autres familles totalisent $O(m+1)$ états, avec $O(m+1)$ destinations par état. En comptant les états et toutes leurs destinations, on obtient bien **$O(n^2)$**.

> [!PIEGE]
> Sans $H$, les bits de poids faible vaudraient de nouveau tous 1 à intervalles réguliers. Pour $n=3$, le test accepterait aussi la longueur 16. Vérifier le premier débordement est indispensable pour reconnaître un singleton.

## Bilan

Trois raisonnements relient les deux parties.

- **Fixer ce qui doit être commun aux branches.** Dans Q6, c’est la cible. Dans Q8, c’est le suffixe du mot. Les témoins du choix OU peuvent en revanche varier, comme le montre Q2.
- **Choisir le bon sens de calcul.** Q7 remonte les arêtes depuis une cible. Q11 part du suffixe vide et ajoute les lettres à gauche. Q12 inverse cette dernière opération pour lire le mot dans le sens usuel.
- **Contrôler les cas limites.** Pour les graphes, essayer un sommet sans successeur et une boucle. Pour les automates, essayer le mot vide, une transition sans destination et, pour un compteur, la première valeur qui déborde.

Pour s’entraîner, refaire la colonne de la cible 8 dans la figure 1 avec les compteurs de Q7, puis retrouver les deux branches de $0101$ à partir des ensembles d’états de Q11. Ces deux exercices permettent de réviser les invariants de boucle, les quantificateurs et les coûts de parcours.

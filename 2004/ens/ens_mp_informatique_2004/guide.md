# ENS MP — Informatique 2004 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

À un carrefour, suffit-il qu’une route conduise au but, ou faut-il pouvoir l’atteindre quelle que soit la route empruntée ? C’est la distinction entre **OU** et **ET**. Le sujet la fait intervenir deux fois.

- **Q1 à Q7.** Dans un graphe qui peut comporter des cycles, on cherche les couples de sommets dont l’accessibilité est justifiée par les règles. On passe d’un calcul de la relation entière à un parcours linéaire pour une cible donnée.
- **Q8 à Q13.** Un automate lit un mot. Il peut choisir une branche de calcul ou en imposer plusieurs en parallèle. On apprend à tester l’acceptation, à passer au langage complémentaire et à simuler l’alternance. La dernière question compare deux façons de compter les lettres d’un mot.

**Organisation des quatre heures.** On peut consacrer environ 1 h 45 à la première partie, 1 h 15 aux Q8 à Q12, 45 minutes à Q13 et un quart d’heure à la relecture. Q4, Q8 et Q9 sont des points d’entrée assez directs. Q5.1 demande du soin, Q7.2 une preuve dans les deux sens et Q13.2 une construction plus longue. Si une preuve résiste, le sujet autorise à poursuivre en admettant les résultats précédents.

Le langage est libre. Les programmes ci-dessous sont en Python. Les définitions de l’énoncé sont importantes jusque dans les cas limites, en particulier en Q1, Q2 et Q7.2.

## Partie 1 — Accessibilité dans les graphes ET/OU

**Rappel de cours.** Une cible appartient à une union dès qu’on peut exhiber un indice qui convient. Pour une intersection, elle doit convenir pour tous les indices. Sans indice disponible, la première condition échoue et la seconde est satisfaite pour toute cible.

On pose $N=|V|$ et $m=|E|$. On note $G(s)$ l’ensemble des successeurs de $s$. Les unions et intersections sont prises dans $V$, donc l’union vide vaut $\varnothing$ et l’intersection vide vaut $V$.

Soit $g$ une application de $V$ dans $2^V$. Pour chaque sommet $s$, on combine les images de ses successeurs. On note $D_s(g)$ le résultat, obtenu par union en un sommet OU et par intersection en un sommet ET. Posons

$$F(g)(s)=\{s\}\cup D_s(g).$$

La compatibilité s’écrit $F(g)=g$. Les inclusions entre applications s’entendent sommet par sommet.

### Q1

> [!INDICATION]
> Remplacer chaque image d’un successeur par $V$ dans les deux équations. Quel rôle joue le nombre de successeurs ?

> [!INDICATION]
> Vérifier ce que la définition d’un graphe autorise pour la liste $G(s)$. Essayer un graphe à deux sommets.

#### Solution

Pour un sommet $s$ fixé, l’équation contient déjà $s$ dans son membre de droite. Toute la difficulté porte donc sur les autres cibles. Si $V$ est réduit à un singleton, il n’y a aucune autre cible à vérifier. C’est pourquoi un essai sur un seul sommet ne permet pas de déceler la difficulté.

Soit $c$ l’application constante de valeur $V$. En un sommet ET, l’intersection vaut $V$, même en l’absence de successeur. En un sommet OU qui a au moins un successeur, l’union vaut également $V$.

En revanche, en un sommet OU sans successeur, $F(c)(s)=\{s\}$. Deux sommets OU isolés donnent donc un contre-exemple.

**Pour un graphe d’au moins deux sommets, la constante est compatible si et seulement si tout sommet OU a un successeur.** Pour zéro ou un sommet, elle est toujours compatible.

### Q2

> [!INDICATION]
> Pour suivre une cible $t$ en un sommet OU, écrire ce que son appartenance à chacune des deux images impose aux successeurs.

> [!INDICATION]
> Comparer « pour chacune des deux applications il existe un successeur » et « il existe un successeur qui convient aux deux ». Une boucle sur un seul sommet laisse une grande liberté dans le choix de son image.

#### Solution

Fixons un sommet OU $s$ et une cible $t$ distincte de ce sommet. Chaque application peut justifier la présence de cette cible en choisissant son propre successeur. Pour que l’intersection soit compatible, il faudrait qu’au moins un même successeur puisse justifier ce choix dans les deux applications.

**L’intersection de deux applications compatibles peut être incompatible.** Prenons quatre sommets OU. Le sommet $s$ a pour successeurs $a$ et $b$. Chacun des trois autres sommets a pour seul successeur lui-même. Considérons les applications du tableau et leur intersection $h$.

| Sommet | $g_1$ | $g_2$ | $h$ |
|---|---|---|---|
| $s$ | $V$ | $V$ | $V$ |
| $a$ | $\{a,t\}$ | $\{a\}$ | $\{a\}$ |
| $b$ | $\{b\}$ | $\{b,t\}$ | $\{b\}$ |
| $t$ | $\{t\}$ | $\{t\}$ | $\{t\}$ |

Sur chaque boucle, l’équation exige seulement que l’image contienne le sommet. En $s$, chacune des deux unions contient $a,b,t$. Les deux applications sont donc compatibles. Pourtant,

$$F(h)(s)=\{s,a,b\}.$$

L’image $h(s)$ contient aussi $t$. Les successeurs qui justifiaient sa présence dans les deux applications étaient différents. Le contre-exemple vérifie même l’hypothèse suffisante de Q1.

> [!PIEGE]
> En un sommet ET, on peut permuter deux intersections. En un sommet OU, ce raisonnement reviendrait à imposer un témoin commun pour deux choix indépendants. Dans le tableau, le témoin pour $t$ passe de $a$ à $b$.

### Q3

> [!INDICATION]
> On cherche une application qui soit contenue dans toutes les solutions. Examiner ce que la croissance de $F$ permet de conserver en prenant une intersection.

> [!INDICATION]
> Relâcher l’égalité de compatibilité en une inclusion qui exprime que toutes les conséquences des règles sont déjà présentes. Une fois l’intersection $B$ formée, étudier aussi $F(B)$.

#### Solution

**Rappel de cours.** Une application croissante respecte l’ordre. Cela ne l’oblige pas à conserver les intersections. La Q2 invite donc à chercher quelle moitié de l’égalité de compatibilité résiste à une intersection.

Dire que les images contiennent leur sommet et toutes les cibles imposées par leurs successeurs revient à demander $F(g)\subseteq g$. Une famille vérifiant cette inclusion peut, a priori, contenir des cibles supplémentaires. On va montrer que ces cibles superflues disparaissent lorsqu’on prend l’intersection de toutes ces familles.

Agrandir chaque image d’un successeur ne peut faire perdre une cible, qu’il faille un témoin ou qu’il faille tous les témoins. Ainsi $F$ est croissant. Notons $\mathcal C$ la famille des applications qui vérifient l’inclusion ci-dessus. Elle est non vide car l’image $V$ contient tout résultat possible d’une règle locale. Définissons

$$B(s)=\bigcap_{g\in\mathcal C}g(s).$$

Pour tout $g$ de cette famille, $B\subseteq g$, donc $F(B)\subseteq F(g)$. Comme $F(g)\subseteq g$, on en déduit en prenant l’intersection

$$F(B)\subseteq B.$$

Par croissance, $F(F(B))\subseteq F(B)$. Ainsi $F(B)$ appartient lui-même à $\mathcal C$, d’où $B\subseteq F(B)$ par définition de l’intersection. Il y a donc égalité.

C’est ici que le choix de $\mathcal C$ intervient. L’intersection a d’abord fourni une application fermée sous les règles. Lui appliquer $F$ donne encore une application fermée, qui ne peut descendre strictement sous l’intersection.

Tout point fixe appartient à $\mathcal C$ et contient $B$. Deux points fixes ayant cette propriété se contiendraient mutuellement. **Il existe donc un unique plus petit point fixe**, donné par

$$\boxed{A_{\mathcal G}=B}.$$

### Q4

> [!INDICATION]
> Choisir une représentation qui permette de tester une appartenance immédiatement. Pour les unions et les intersections, fixer la cible et raisonner sur un seul booléen.

> [!INDICATION]
> Dans le calcul d’une ligne, que doit contenir le tableau avant le traitement du premier successeur ? Pour le coût total, compter le nombre de listes et la somme de leurs longueurs.

#### Solution

Pour un ensemble $U$, imaginer une rangée de cases, une par cible. Lorsque l’on traite plusieurs ensembles, une colonne concerne toujours la même cible. On peut donc réaliser l’union ou l’intersection avec une opération logique sur chaque colonne.

Les lignes `U`, `W` et `g[s]` sont des tableaux de booléens. On numérote les sommets de 1 à $N$ et on ignore la case 0. Les ensembles à parcourir, `S` et les `G[s]`, sont des listes sans répétition. Les types sont `"ET"` et `"OU"`.

```python
def appartient(x, U):
    return U[x]

def egaux(U, W):
    for x in range(1, len(U)):
        if U[x] != W[x]:
            return False
    return True

def union(U, W):
    R = [False] * len(U)
    for x in range(1, len(U)):
        R[x] = U[x] or W[x]
    return R

def agreger(S, g, et):
    R = [et] * len(g)
    for u in S:
        for x in range(1, len(g)):
            if et:
                R[x] = R[x] and g[u][x]
            else:
                R[x] = R[x] or g[u][x]
    return R

def union_images(S, g):
    return agreger(S, g, False)

def ligne(s, G, f, g):
    R = agreger(G[s], g, f[s] == "ET")
    R[s] = True
    return R

def compatible(G, f, g):
    for s in range(1, len(G)):
        if not egaux(ligne(s, G, f, g), g[s]):
            return False
    return True
```

1. **Appartenance.** La case lue est l’indicatrice de l’ensemble en $x$. Coût $O(1)$.
2. **Égalité.** Une différence de cases fournit un élément de la différence symétrique. En son absence les ensembles sont égaux. Coût $O(N)$ au pire.
3. **Union.** Chaque case est vraie si la cible appartient à l’un au moins des ensembles. Coût $O(N)$.
4. **Union des images.** Après chaque tour extérieur, `R` représente l’union des images déjà parcourues, initialement vide. L’initialisation et les $|S|$ parcours coûtent $O(N(1+|S|))$.
5. **Compatibilité.** En mode ET, le même invariant vaut pour l’intersection, initialisée à $V$. La fonction `ligne` ajoute le sommet lui-même et calcule donc $F(g)(s)$. Chaque test de ligne coûte $O(N(1+|G(s)|))$. La somme des degrés sortants vaut $m$, d’où un coût total **$O(N(N+m))$**.

> [!PIEGE]
> Les lignes d’un tableau de booléens doivent pouvoir changer indépendamment. En Python, `[ligne] * N` répète la référence à un même objet. En Q5, une compréhension de liste créera une ligne neuve à chaque tour.

### Q5

> [!INDICATION]
> Sur la figure, relever les arcs sortants avant de calculer les ensembles. Examiner notamment la diagonale passant par le sommet 8 et les deux traits entre 6 et 9.

> [!INDICATION]
> Pour borner le nombre de tours, choisir une cible et observer dans quelles lignes elle apparaît. Que peut-il se passer après un tour sans changement pour cette cible ?

> [!INDICATION]
> Pour identifier la limite, utiliser la famille de Q3 dans un sens et une récurrence sur les étapes dans l’autre. Séparer en mémoire le tableau lu du tableau en cours de calcul.

#### Solution

**1. Les sept étapes.** Les carrés de la figure 1 sont les sommets ET. Chaque groupe de chiffres représente un ensemble. Ainsi $368$ désigne $\{3,6,8\}$. À chaque rang, on remplit toute la colonne en utilisant uniquement la colonne précédente.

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

**Détail d’un calcul.** Les deux flèches entre $6$ et $9$ sont de sens opposés. En $6$, les successeurs sont donc $7$ et $9$. Pour calculer le rang 1, on intersecte deux singletons disjoints, ce qui ne fournit aucune cible nouvelle. Au tour suivant, on obtient

$$A_1(7)\cap A_1(9)=\{7,8\}\cap\{6,8,9\}.$$

Le seul élément commun est $8$. En conservant les éléments précédents, il vient

$$A_2(6)=\{6,8\}.$$

Au sommet OU numéro 3, il faut au contraire réunir les lignes de 4 et de 6. Au passage du rang 2 au rang 3, on obtient ainsi

$$A_3(3)=\{3,4,6,8\}.$$

**Dernière modification.** Le sommet 4 est un ET. La cible 8 apparaît en 5 dès le rang 1 et en 2 seulement au rang 5. C’est donc au rang 6 qu’elle entre en 4. Un passage supplémentaire laisse toutes les lignes inchangées.

**2. Borne de stabilisation.** Fixons une cible $t$ et suivons sa colonne dans la relation, c’est-à-dire l’ensemble

$$X_n(t)=\{s\in V\mid t\in A_n(s)\}.$$

Ici, le mot « colonne » se rapporte au tableau des couples départ-cible à un rang fixé. Dans le tableau numérique ci-dessus, on suit cette même cible en cherchant son chiffre dans les neuf lignes d’un rang, puis dans les neuf lignes du rang suivant.

L’ensemble $X_n(t)$ part de $\{t\}$. À chaque étape, on conserve ses éléments, on ajoute les OU ayant au moins un successeur dans cet ensemble et les ET dont tous les successeurs y appartiennent. Cette évolution ne dépend que de la colonne considérée. Toute égalité entre deux rangs consécutifs est donc définitive.

Chaque étape stricte ajoute au moins un sommet. Il y en a au plus $N-1$ pour chaque cible. La borne est uniforme, et le cas vide est immédiat.

$$\boxed{M=\max(0,N-1)}$$

Pour une chaîne orientée de $N$ sommets OU, la cible située en bout de chaîne gagne exactement un prédécesseur par étape jusqu’au premier sommet. La borne est atteinte.

**Pourquoi la stabilisation ne suffit-elle pas à conclure ?** La récurrence conserve tout ce qui a été acquis. L’arrêt dit donc que la règle n’ajoute plus rien. Il reste à prouver qu’aucune cible n’a été conservée à tort.

**3. Limite.** À stabilisation, chaque ligne contient son propre sommet et toutes les cibles fournies par la règle locale. Ainsi $F(A)\subseteq A$, d’où $A_{\mathcal G}\subseteq A$ par la caractérisation de Q3.

Réciproquement, les singletons initiaux sont inclus dans $A_{\mathcal G}$. Si $A_n\subseteq A_{\mathcal G}$, la croissance de chaque $D_s$ garantit que les cibles ajoutées figurent déjà dans $A_{\mathcal G}(s)$. L’inclusion est préservée à chaque étape et passe à la limite. Ainsi

$$\boxed{A=A_{\mathcal G}}.$$

**4. Calcul de la relation.** On initialise chaque ligne au singleton du sommet correspondant. Comme $s$ appartient déjà à sa ligne, l’union de cette ligne avec `ligne(s, G, f, A)` réalise exactement la récurrence.

```python
def accessibilites(G, f):
    N = len(G) - 1
    A = [[False] * (N + 1) for _ in range(N + 1)]
    for s in range(1, N + 1):
        A[s][s] = True
    for _ in range(N - 1):
        B = [None] * (N + 1)
        for s in range(1, N + 1):
            B[s] = union(A[s], ligne(s, G, f, A))
        A = B
    return A
```

Les deux tableaux séparent les rangs successifs. Après l’initialisation en $O(N^2)$, chaque passage coûte $O(N(N+m))$ par Q4. Pour un graphe non vide, le temps total est **$O(N^2(N+m))$** et l’espace auxiliaire **$O(N^2)$**.

> [!METHODE]
> Pour contrôler une étape à la main, vérifier la cible qui arrive le plus tard. Un OU peut utiliser le premier successeur qui l’obtient. Un ET doit attendre le dernier. Dans les deux cas, la nouvelle cible ne remonte que d’un arc par tour.

### Q6

> [!INDICATION]
> Fixer un sommet de départ. Que signifie la non-vacuité de l’intersection de son image avec $S$ ?

> [!INDICATION]
> Examiner un sommet ET avec deux successeurs qui atteignent chacun un élément différent de $S$. À quel moment peut-on oublier l’identité de la cible ?

#### Solution

**Ordre des quantificateurs.** On cherche les sommets $s$ pour lesquels une cible de $S$ appartient à $A_{\mathcal G}(s)$. Cette cible est choisie avant de vérifier les conditions de propagation.

Considérons par exemple un sommet ET $s$ dont les deux successeurs $a$ et $b$ n’ont chacun qu’une boucle sur eux-mêmes. Pour $S=\{a,b\}$, les deux successeurs sont dans $S$. Pourtant leurs images minimales sont les singletons disjoints $\{a\}$ et $\{b\}$. L’image de $s$ reste donc $\{s\}$ et $s$ ne fait pas partie de la réponse.

Calculons séparément $X_M(t)$ pour chaque $t$ de $S$, puis prenons leur union. Le tableau `X` représente une colonne de Q5 et `R` réunit les colonnes achevées.

```python
def antecedents(G, f, S):
    N = len(G) - 1
    R = [False] * (N + 1)
    for t in S:
        X = [False] * (N + 1)
        X[t] = True
        for _ in range(N - 1):
            Y = X.copy()
            for s in range(1, N + 1):
                valeurs = (X[u] for u in G[s])
                ok = all(valeurs) if f[s] == "ET" else any(valeurs)
                Y[s] = X[s] or ok
            X = Y
        R = union(R, X)
    return R
```

Les fonctions `all` et `any` expriment les règles ET et OU, y compris pour une liste vide. Le calcul d’une colonne suit donc la récurrence de Q5. Le résultat est bien

$$\boxed{A_{\mathcal G}^{-1}(S)=\bigcup_{t\in S}X_M(t)}.$$

Chaque passage parcourt au plus tous les sommets et tous les arcs. Le coût est **$O(N+|S|N(N+m))$** en temps et **$O(N)$** en espace auxiliaire. Si $S$ est vide, le tableau reste partout faux.

> [!PIEGE]
> Si on lançait une seule propagation depuis tous les éléments de $S$, le témoin pourrait changer d’un successeur à l’autre. Un ET doit transmettre une même cible commune à tous ses successeurs.

### Q7

> [!INDICATION]
> Distinguer les sommets en attente dans $S$ de ceux dont les prédécesseurs ont été traités, rangés dans $T$. Quand un compteur peut-il déclencher un ajout ?

> [!INDICATION]
> Tester l’invariant proposé au tout premier tour sur la cible, puis examiner un ET de degré sortant nul, distinct de la cible.

> [!INDICATION]
> Pour une preuve d’égalité d’ensembles, justifier d’abord chaque insertion. À l’arrêt, chercher pourquoi l’ensemble obtenu contient chaque étape de Q5. Pour construire les listes inverses, raisonner arc par arc.

#### Solution

**Lecture de la figure 2.** La pile $S$ rassemble les sommets déjà reconnus dont on doit encore examiner les prédécesseurs. Chaque tour transfère un sommet de $S$ dans $T$ et décrémente les compteurs de ses prédécesseurs. Un prédécesseur est empilé lorsque son compteur vient d’atteindre zéro.

Le compteur initial d’un OU vaut 1. Celui d’un ET est son degré sortant. Un ET à deux successeurs, par exemple, ne doit être empilé qu’une fois le deuxième successeur traité, sauf si ce sommet est déjà la cible.

**1. Complexité de la figure 2.** Le compteur de $s_0$ est forcé à zéro avant le parcours. Ensuite les compteurs ne font que décroître. Chacun peut passer de 1 à 0 au plus une fois et celui de la cible ne le peut plus. Chaque sommet est donc empilé puis dépilé au plus une fois. Chaque arc n’est examiné que lors du traitement de son extrémité d’arrivée. Le coût est **$O(N+m)$**.

**2. Résultat du parcours.** Prenons deux sommets ET, la cible $s_0$ munie d’une boucle et un sommet isolé $u$. La boucle est le seul arc. L’intersection vide impose $A_{\mathcal G}(u)=V$. Or la figure 2 ne dépile que $s_0$. **L’algorithme imprimé oublie les sommets ET sans successeur.**

Notons $Z$ l’ensemble des sommets ET sans successeur. Plaçons initialement dans la pile, sans répétition, les éléments de

$$S_0=\{s_0\}\cup Z.$$

Forçons leurs compteurs à zéro. Le coût demeure linéaire. Si tous les ET ont au moins un successeur, on retrouve exactement la figure 2.

À l’entrée de chaque tour extérieur, $T$ contient les sommets déjà traités. Pour $u$ hors de $S_0$, le compteur d’un sommet ET vérifie

$$n(u)=|G(u)\setminus T|.$$

Pour un sommet OU hors de $S_0$, il vérifie

$$n(u)=1-|G(u)\cap T|.$$

En effet, traiter un sommet décrémente une fois le compteur de chacun de ses prédécesseurs. Pour un élément de $S_0$, le compteur vaut donc $-|G(u)\cap T|$. L’indication de l’énoncé doit exclure la cible si c’est un ET de degré sortant positif.

Dans le contre-exemple, au premier test de la boucle, $T$ est vide. La formule proposée dans le sujet donnerait 1 pour le compteur de $s_0$ alors que celui-ci vient d’être annulé. Quand la boucle de $s_0$ sera traitée, il descendra même à $-1$. Cela ne provoquera aucun nouvel empilement.

**Première inclusion.** Tout élément de $S_0$ atteint $s_0$. À chaque empilement ultérieur, un OU dispose d’un successeur déjà traité, ou un ET de tous ses successeurs déjà traités. Par récurrence, tous les sommets empilés appartiennent à $X_M(s_0)$.

**Inclusion réciproque.** À l’arrêt, chaque sommet empilé a été traité. Un OU ayant un successeur dans $T$ a été empilé au plus tard au traitement du premier de ces successeurs. Un ET de degré positif dont tous les successeurs sont dans $T$ l’a été au plus tard au traitement du dernier. Les ET de degré nul sont dans $S_0$. Donc $T$ contient la cible et est fermé sous les deux règles de Q5. Par récurrence il contient chaque $X_n(s_0)$. Finalement, pour le parcours corrigé,

$$\boxed{T=A_{\mathcal G}^{-1}(\{s_0\})}.$$

**Essai sur la figure 1.** Si la cible est 8, ses prédécesseurs 5, 7 et 9 sont tous OU et sont empilés dès le premier tour. Lorsque 7 et 9 ont tous deux été traités, le compteur de 6 est nul. La cible remonte alors par 3, puis 1, puis 2. Il faut que 2 et 5 aient été traités pour ajouter 4. On retrouve exactement les neuf lignes contenant 8 au dernier rang de Q5.

**3. Préparation.** Pour chaque arc $(u,v)$, on ajoute $u$ à la liste des prédécesseurs de $v$. On incrémente aussi le compteur de $u$ si ce sommet est ET. Un OU conserve le compteur 1.

```python
def preparer(G, f):
    prec = [[] for _ in G]
    n = [0] * len(G)
    for u in range(1, len(G)):
        if f[u] == "OU":
            n[u] = 1
        for v in G[u]:
            prec[v].append(u)
            if f[u] == "ET":
                n[u] += 1
    return prec, n
```

Les listes de successeurs n’ont pas de répétition, donc les listes inverses non plus. L’initialisation et l’unique parcours des arcs prennent **$O(N+m)$** en temps et en espace. Les ajouts en fin de liste Python ont un coût amorti constant.

**4. Test d’accessibilité.** On emploie $t$ comme cible. On représente $T$ par un tableau de booléens.

```python
def colonne(prec, compteurs, t):
    n = compteurs.copy()
    pile = []
    T = [False] * len(n)
    for u in range(1, len(n)):
        if u == t or n[u] == 0:
            n[u] = 0
            pile.append(u)
    while pile:
        v = pile.pop()
        T[v] = True
        for u in prec[v]:
            n[u] -= 1
            if n[u] == 0:
                pile.append(u)
    return T

def accessible(G, f, s, t):
    prec, n = preparer(G, f)
    return colonne(prec, n, t)[s]
```

Avant la remise à zéro de la cible, seuls les ET sans successeur ont un compteur nul. La preuve précédente s’applique donc. Le test renvoie **vrai exactement si $t\in A_{\mathcal G}(s)$**, en **$O(|\mathcal G|)$**. Pour Q6, une préparation unique suivie d’un parcours par cible ramène le temps à $O((1+|S|)(N+m))$.

> [!METHODE]
> Quand une boucle contient un parcours de liste, compter les visites d’une même case pendant toute l’exécution. Ici, comme on ne dépile jamais deux fois un même sommet, chaque arc contribue au plus une fois au coût total.

## Partie 2 — Automates alternants

Dans la première partie, un cycle pouvait ramener au même sommet avec la même question à résoudre. Ici chaque transition vers un fils raccourcit le mot restant. On pourra donc raisonner par récurrence sur sa longueur.

**Rappel de cours.** La racine d’un calcul est à profondeur zéro. Au bout de $k$ arêtes, les $k$ premières lettres ont été consommées. Un état final permet de conclure quand le mot restant est vide. Tant qu’il y a une lettre à traiter, c’est le type de la transition qui fixe le nombre de fils.

On note $B_q(v)$ le booléen « il existe un calcul réussi sur $v$ depuis $q$ ». Sur $\varepsilon$, il indique si $q$ est final. Sur $av$, la racine choisit un fils en mode OU et doit réussir depuis tous ses fils en mode ET. Ainsi, en mode OU,

$$B_q(av)=\bigvee_{p\in\delta(q,a)} B_p(v).$$

En mode ET,

$$B_q(av)=\bigwedge_{p\in\delta(q,a)} B_p(v).$$

Le type est $\tau(q,a)$. Un OU vide bloque le calcul. Un ET vide termine la branche avec succès, même s’il reste des lettres.

### Q8

> [!INDICATION]
> Commencer par la transition imposée sur la première lettre, commune aux trois mots. Écrire ensuite le suffixe à traiter à côté de chaque fils.

> [!INDICATION]
> Aucun état n’est final. Chercher dans la table à quelle occasion une branche peut s’arrêter sans engendrer de fils.

#### Solution

La table autorise un arrêt immédiat sur 0 en $q_1$ et sur 1 en $q_2$. Aucun état n’étant final, il faut provoquer un de ces arrêts sur chaque branche. Les trois mots commencent de la même façon, ce qui permet de traiter les branches par paires.

Pour chacun des trois mots, la lecture du premier 0 en $q_0$ impose deux fils étiquetés $q_1$ et $q_0$. Le tableau décrit les deux branches issues de ces fils. La flèche vers $\top$ signale une transition `true` sans création de fils supplémentaire.

| Mot | Depuis le fils $q_1$ | Depuis le fils $q_0$ |
|---|---|---|
| $0101$ | $q_1\xrightarrow{1}q_1\xrightarrow{0}\top$ | $q_0\xrightarrow{1}q_3\xrightarrow{0}q_2\xrightarrow{1}\top$ |
| $0110$ | $q_1\xrightarrow{1}q_1\xrightarrow{1}q_1\xrightarrow{0}\top$ | $q_0\xrightarrow{1}q_2\xrightarrow{1}\top$ |
| $0111$ | $q_1\xrightarrow{1}q_0\xrightarrow{1}q_2\xrightarrow{1}\top$ | $q_0\xrightarrow{1}q_2\xrightarrow{1}\top$ |

Chaque choix est autorisé par la table. Les feuilles se trouvent toutes à la profondeur 2 ou 3. La condition de finalité à la profondeur 4 est donc satisfaite, bien que l’ensemble des états finaux soit vide. **Les trois calculs réussissent.**

Pour lire la première ligne, il reste $101$ après le dédoublement. Le fils $q_1$ utilise le premier 1 pour rester en $q_1$, puis termine sur 0. La dernière lettre n’intervient plus sur cette branche. Pour le fils $q_0$, choisir $q_2$ sur 1 conduirait à `false` dès le 0 suivant. Le choix de $q_3$ donne au contraire accès à $q_2$ au moment où il reste un $1$ à traiter.

> [!PIEGE]
> Sur la dernière lettre, une transition `true` ne crée aucun fils. Une transition vers un état, même unique, crée en revanche une feuille à la profondeur du mot. Cet état devrait alors être final.

### Q9

> [!INDICATION]
> Dans un automate non déterministe, combien de chemins réussis faut-il produire pour prouver qu’un mot est accepté ? Comparer avec le nombre de fils requis à chaque étape.

#### Solution

**Rappel de cours.** Pour un automate fini non déterministe, l’acceptation est existentielle. Si plusieurs états sont accessibles après un préfixe, il suffit que l’un d’eux permette de terminer la lecture dans un état final. Une branche qui échoue n’empêche donc pas une autre de réussir.

Dans un automate non déterministe à transitions étiquetées par des lettres, conservons les états, les états finaux, l’état initial et chaque liste de successeurs. Donnons **le type OU à toute transition**. Un calcul est alors un chemin lisant le mot en entier, car un OU sans successeur échoue. Il réussit exactement lorsque le chemin aboutit dans un état final. Cela vaut aussi pour le chemin vide.

Chaque arc apporte une unité à la somme des tailles des ensembles de successeurs. Avec un seul état initial, on obtient

$$\boxed{|\mathcal A_2|=|\mathcal A_1|}.$$

En présence de plusieurs états initiaux, un état initial neuf reprend pour chaque lettre l’union de leurs transitions. Il est final si au moins un des anciens états initiaux l’est. Ce choix simule le premier pas et traite $\varepsilon$. Il ajoute au plus un état et autant d’arcs qu’il y en avait, donc la taille reste linéaire.

### Q10

> [!INDICATION]
> Formuler une propriété de complémentation depuis un état arbitraire, sur un mot quelconque. Traiter le mot vide avant de passer d’un suffixe $v$ au mot $av$.

> [!INDICATION]
> Appliquer les lois de De Morgan à la transition de tête. Examiner aussi les listes de successeurs vides et le coût de traitement des couples état-lettre.

#### Solution

Nier « au moins un fils réussit » donne « chaque fils échoue ». Nier « tous les fils réussissent » donne « au moins un fils échoue ». Le complément doit donc porter à la fois sur ce qui est demandé à la dernière profondeur et sur le mode de combinaison aux niveaux précédents.

On conserve l’état initial et les ensembles de successeurs. On remplace $Q_f$ par $Q\setminus Q_f$ et on échange ET et OU pour chaque couple état-lettre. Prouvons pour tout mot $v$ et tout état $q$ l’identité

$$B^c_q(v)=\neg B_q(v).$$

Elle vaut sur le mot vide par le choix des états finaux. Supposons-la établie sur $v$. Pour une transition OU de l’automate initial, la valeur duale sur $av$ est

$$B^c_q(av)=\bigwedge_{p\in\delta(q,a)}\neg B_p(v).$$

Par la loi de De Morgan, c’est la négation du OU initial. L’autre loi traite une transition ET. Les deux formules restent vraies pour un ensemble vide de successeurs, puisque `true` et `false` s’échangent.

En particulier,

$$\boxed{L(\mathcal A^c)=A^*\setminus L(\mathcal A)}.$$

L’alphabet comporte au plus deux lettres. Inverser les types et les bits de finalité, puis recopier les listes, coûte **$O(|\mathcal A|)$**.

> [!PIEGE]
> Inverser seulement les états finaux laisserait inchangés les succès précoces de Q8. Sur une transition vide, tout dépend du type, qu’il faut aussi inverser.

### Q11

> [!INDICATION]
> Des nœuds distincts du même niveau peuvent poser exactement le même problème d’acceptation. Quelles données suffisent pour le reconnaître ?

> [!INDICATION]
> Partir des valeurs connues pour le suffixe vide. Lorsqu’on ajoute une lettre en tête, quelles valeurs faut-il garder intactes jusqu’à la fin du calcul ?

#### Solution

**Rappel de cours.** En programmation dynamique, on repère les sous-problèmes qui se répètent et on les évalue une seule fois. À profondeur donnée, toutes les branches ont le même suffixe à lire. Deux occurrences du même état y ont donc le même booléen d’acceptation. Il suffit de mémoriser une valeur par état et par suffixe pour éviter de construire l’arbre.

On calcule simultanément les booléens de tous les états pour chaque suffixe, en commençant par le suffixe vide. On numérote ici les états à partir de 0. Le tableau `finaux` indique les états finaux et `mot` contient les lettres dans l’ordre de lecture. Pour un état `q` et une lettre `a`, `delta[q][a]` liste les successeurs et `types[q][a]` vaut `"ET"` ou `"OU"`.

```python
def avant(a, B, delta, types):
    C = [False] * len(B)
    for q in range(len(B)):
        valeurs = (B[p] for p in delta[q][a])
        C[q] = all(valeurs) if types[q][a] == "ET" else any(valeurs)
    return C

def accepte(mot, q0, finaux, delta, types):
    B = finaux
    for a in reversed(mot):
        B = avant(a, B, delta, types)
    return B[q0]
```

Si `B` représente les valeurs sur $v$, `avant` construit celles sur $av$ par les deux formules de la partie 2. Le tableau des états finaux convient pour $\varepsilon$. Par récurrence sur le nombre de lettres traitées, la dernière case consultée vaut $B_{q_0}(w)$.

Pour une lettre, on visite chaque état et au plus une fois chaque arc portant cette lettre. Le temps est donc **$O(|w|\,|\mathcal A|)$** pour un mot non vide, avec **$O(|Q|)$** cases auxiliaires. Sur le mot vide, le test direct de la finalité de $q_0$ coûte $O(1)$.

**Application à Q8.** Voici les états qui réussissent sur chaque suffixe de $0101$. Les valeurs se calculent en descendant dans le tableau, donc en ajoutant une lettre à gauche du suffixe précédent.

| Suffixe | États qui acceptent ce suffixe |
|---|---|
| $\varepsilon$ | $\varnothing$ |
| $1$ | $\{q_2\}$ |
| $01$ | $\{q_1,q_3\}$ |
| $101$ | $\{q_0,q_1,q_2\}$ |
| $0101$ | $\{q_0,q_1,q_3\}$ |

Le premier 0 du mot complet exige que les deux états $q_1$ et $q_0$ réussissent sur $101$. La ligne de ce suffixe les contient bien tous les deux. On retrouve donc le succès de la première ligne de Q8 sans construire l’arbre.

> [!METHODE]
> Le calcul a besoin de deux lignes de booléens, une pour le suffixe déjà traité et une pour le suffixe allongé. Les réutiliser suffit si l’on cherche seulement une décision. Pour retrouver ensuite les choix d’un calcul réussi, on peut garder toutes les lignes.

### Q12

> [!INDICATION]
> Dans Q11, interpréter un tableau de booléens comme une partie de $Q$. Pour un suffixe donné, laquelle de ces parties est connue à l’avance sans lire la moindre lettre ?

> [!INDICATION]
> Écrire au-dessus de chaque coupure du mot les états qui acceptent le suffixe restant. Deux coupures consécutives sont reliées par le calcul de Q11. Dans quel sens doit aller l’arc si l’on veut lire le mot de gauche à droite ?

> [!INDICATION]
> Traiter à part le premier arc si l’on exige un unique état initial. Pour estimer le coût, compter les arcs en fixant leur destination.

#### Solution

En Q11, on lit les lettres en sens inverse, car l’information connue au départ concerne la fin du mot. Un automate non déterministe doit lire les lettres dans l’ordre normal. Il peut proposer à chaque pas l’ensemble correspondant au suffixe suivant et faire vérifier sa cohérence par l’arc emprunté.

Dans $\mathcal A_1$, notons $H(v)$ l’ensemble des états depuis lesquels le mot $v$ est accepté. Fixons une lettre $a$. Pour toute partie $Y$ de $Q$, notons $\Phi_a(Y)$ l’ensemble obtenu en appliquant `avant` à cette lettre et à l’indicatrice de la partie. D’après Q11,

$$H(\varepsilon)=Q_f,$$

$$H(av)=\Phi_a(H(v)).$$

Prenons pour états les parties de $Q$ et pour unique état final parmi ces parties $Q_f$. Pour toute partie $Y$ et toute lettre $a$, introduisons l’arc

$$\Phi_a(Y)\xrightarrow{a}Y.$$

Montrons par récurrence sur la longueur du mot que **la seule partie d’où part un chemin étiqueté $v$ aboutissant à $Q_f$ est $H(v)$**. C’est immédiat pour le mot vide. Pour $av$, l’état après la première lettre doit être $H(v)$. L’unique arc sur $a$ qui y entre depuis une partie vient de $\Phi_a(H(v))$. Réciproquement, cet arc suivi du chemin fourni par la récurrence convient.

Ajoutons un état initial $I$. Pour chaque lettre $a$, il possède un arc vers chaque partie $Y$ vérifiant $q_0\in\Phi_a(Y)$. Il est final si $q_0\in Q_f$. Un chemin acceptant étiqueté $av$ part donc de $I$ si et seulement si $q_0\in H(av)$. La finalité de $I$ règle le cas vide. **Le langage est conservé.**

**Vérification du sens des arcs.** Reprenons les trois premières lignes du tableau de Q11. L’automate alternant n’a aucun état final, et le suffixe $1$ réussit précisément depuis $q_2$. Le dernier arc du chemin qui lit $0101$ est donc

$$\{q_2\}\xrightarrow{1}\varnothing.$$

L’avant-dernier est

$$\{q_1,q_3\}\xrightarrow{0}\{q_2\}.$$

Les arcs se parcourent ainsi dans l’ordre des lettres du mot. Pour compter les arcs, fixons une destination et une lettre. Il y a exactement un arc venant d’une partie et au plus un arc supplémentaire venant de $I$.

Posons $d=|Q|$. Il y a $2^d+1$ états et au plus $2|A|2^d$ arcs. On énumère les vecteurs de $d$ bits et on identifie chaque partie par la feuille correspondante d’un arbre binaire de profondeur $d$. Le calcul de $\Phi_a(Y)$ coûte $O(|\mathcal A_1|)$ et retrouver la feuille associée coûte $O(d)$. Comme l’alphabet est de taille au plus deux, le temps de construction est

$$\boxed{O(2^d\,|\mathcal A_1|)}.$$

> [!PIEGE]
> La partie vide est un état à part entière. Si $Q_f$ est vide, elle devient même l’état final parmi les parties. La supprimer ferait perdre les trois mots de Q8.

### Q13

> [!INDICATION]
> Pour la première question, marquer l’état visité à chaque coupure du mot le long d’un calcul réussi. Que permettrait une répétition ?

> [!INDICATION]
> Pour la seconde, suivre l’indication sur les longueurs impaires. Décrire le passage de $k$ à $k+1$ au rang $i$ selon la présence d’une retenue. Pourquoi disposer de deux lettres par incrément aide-t-il à séparer les types de transition ?

> [!INDICATION]
> Un compteur à un nombre fixé de bits repasse par les mêmes valeurs. Chercher une condition supplémentaire qui cesse définitivement d’être satisfaite lors du premier débordement.

#### Solution

**1. Automate non déterministe.** Sur un chemin acceptant le mot $1^{2^n}$, relevons l’état de départ puis l’état atteint après chaque lettre. Si deux de ces états coïncident, on peut supprimer le segment qui les sépare. On obtient un chemin acceptant un mot strictement plus court, en contradiction avec la définition de $L_n$. Il faut donc **au moins $2^n+1$ états distincts**.

**2. Automate alternant.** Pour $n=0$, on prend deux états distincts et une transition OU sur $1$ de l’état initial vers le seul état final. Toutes les autres transitions sont `false`. Pour $n\ge 1$, posons $r=n-1$. Après la première lettre, il faudra reconnaître une longueur impaire $2k+1$ avec $k=2^r-1$.

**Pourquoi des longueurs impaires ?** Deux lettres supplémentaires font passer de $k$ à $k+1$. La première sert à choisir l’une des explications possibles pour la nouvelle valeur d’un bit. La seconde permet de vérifier simultanément les conditions de cette explication. On peut ainsi réaliser un OU de plusieurs ET tout en respectant l’exigence d’un type unique pour chaque couple état-lettre.

**Rappel de cours.** Pour ajouter 1 à un entier binaire, on part du poids faible, on change tous les 1 consécutifs en 0, puis le premier 0 en 1. Un bit bascule donc exactement quand tous les bits de rang inférieur sont à 1. Au rang zéro, il n’y a aucun bit inférieur et le bit bascule à chaque incrément.

**États et transitions.** On utilise un état initial $I$, un unique état final $e$ et un état $P$ chargé de détecter le dépassement. Chaque rang $0\le i<r$ possède deux états $B_{i,0}$ et $B_{i,1}$. Les bits sont numérotés depuis le poids faible. Sur le mot $1^{2k+1}$, on s’intéresse aux bits de $k$. L’état $B_{i,b}$ teste si le bit de rang $i$ vaut $b$. L’état $P$ teste si $k<2^r$.

Toutes les transitions sur $0$, si cette lettre appartient à l’alphabet, ainsi que celles de $e$ sont `false`. Sur $1$, les transitions suivantes sont des OU. Pour le choix direct de l’état final, on pose $E_0=\{e\}$ et $E_1=\varnothing$. Dans les deux formules, les familles de $D$ ou de $R$ sont vides lorsque le nombre d’indices est nul.

$$\delta(B_{i,b},1)=E_b\cup\{C_{i,b}\}\cup\{D_{i,b,0},\ldots,D_{i,b,i-1}\}.$$

$$\delta(P,1)=\{e\}\cup\{R_0,\ldots,R_{r-1}\}.$$

Les états auxiliaires $C,D,R$ sont non finaux. Leurs transitions sur $1$ sont des ET, de même que celle de $I$.

$$\delta(C_{i,b},1)=B_{i,1-b}\land\bigwedge_{j<i} B_{j,1}.$$

$$\delta(D_{i,b,j},1)=B_{i,b}\land B_{j,0}.$$

$$\delta(R_j,1)=P\land B_{j,0}.$$

$$\delta(I,1)=P\land\bigwedge_{i<r} B_{i,1}.$$

Dans ces formules, les indices de rang commencent à zéro. Même lorsqu’une famille est vide, il reste le premier facteur. Aucune transition ne termine donc une branche prématurément avec `true`. Tout mot contenant un $0$ est rejeté.

Depuis $B_{i,b}$ ou $P$, chaque branche réussie lit des paires de lettres en passant par les auxiliaires, puis une dernière lettre vers $e$. Les longueurs paires sont donc rejetées depuis ces états. À la longueur 1, seuls $P$ et les $B_{i,0}$ réussissent parmi ces états, ce qui initialise le compteur à zéro.

Passons de $2k+1$ à $2k+3$. Les deux premières lettres permettent de tester les bits de $k$ sur le suffixe restant.

- Si tous les bits inférieurs au rang $i$ valent 1, une retenue arrive au rang $i$. Le choix $C_{i,b}$ exige alors l’ancien bit $1-b$.
- Sinon, un rang inférieur $j$ porte un zéro. Le choix $D_{i,b,j}$ vérifie ce zéro et exige que le bit $i$ ait déjà la valeur $b$.

Ces deux cas établissent par récurrence le test des bits de $k+1$. Quant à $P$, il réussit à l’étape suivante exactement s’il réussissait déjà et qu’un des $r$ bits était nul. Il devient donc faux pour la première fois à $k=2^r$ et reste faux ensuite.

Après le premier $1$, l’état initial exige simultanément que $P$ réussisse et que les $r$ bits soient tous à 1. Cela impose exactement $k=2^r-1$, et réciproquement. Pour $r=0$, seul $P$ est demandé et il reconnaît la longueur 1. Dans tous les cas avec $n\ge 1$, la longueur totale vérifie

$$2k+2=2^n.$$

**Exemple pour $n=3$.** Les deux bits suivis permettent de distinguer quatre valeurs. On lit dans la dernière colonne la décision de $I$ sur le mot formé en ajoutant un premier $1$ au suffixe.

| $k$ | Longueur du suffixe | Bits de rangs 1 et 0 | $P$ | Décision depuis $I$ |
|---|---|---|---|---|
| 0 | 1 | `00` | vrai | refus à la longueur 2 |
| 1 | 3 | `01` | vrai | refus à la longueur 4 |
| 2 | 5 | `10` | vrai | refus à la longueur 6 |
| 3 | 7 | `11` | vrai | acceptation à la longueur 8 |
| 4 | 9 | `00` | faux | refus à la longueur 10 |
| 7 | 15 | `11` | faux | refus à la longueur 16 |

À la dernière ligne, les deux bits ont repris la valeur voulue, mais $P$ est resté faux. Cela explique pourquoi les tests des bits seuls reconnaîtraient aussi des mots trop longs.

**Taille.** Au rang $i$, les deux états $C$ ont chacun $i+1$ successeurs. Les $2i$ états $D$ en ont chacun deux. Les deux états associés au bit ont chacun au plus $i+2$ successeurs. Le coût par rang est donc $O(i+1)$, états et arcs compris. Le reste coûte $O(r+1)$. Ainsi **l’automate reconnaît exactement $L_n$ et sa taille est $O(n^2)$**.

## Bilan

| Problème | Information à conserver | Argument décisif |
|---|---|---|
| Plus petit point fixe, Q3 et Q5 | Familles qui contiennent toutes les conséquences des règles | La croissance donne une inclusion. Appliquer à nouveau l’opérateur donne l’autre. |
| Test pour une cible, Q6 et Q7 | Sommets déjà traités et compteurs | Le passage par zéro est unique. Chaque arc est examiné au plus une fois. |
| Acceptation et complément, Q10 et Q11 | Une valeur de vérité par état pour le suffixe restant | La récurrence commence au mot vide et reste valide pour les transitions sans successeur. |
| Simulation, Q12 | Ensemble des états acceptant le suffixe | La destination de l’arc et sa lettre déterminent son origine parmi les parties de $Q$. |
| Comptage, Q13 | Bits, retenue et premier dépassement | Deux lettres réalisent deux niveaux logiques. La condition de dépassement élimine les autres périodes. |

**Pour refaire le sujet.** Commencer par justifier sans le tableau de Q5 pourquoi la cible 8 arrive si tard en 4. Retrouver ensuite le calcul de $0101$ de deux façons, par ses branches puis par ses suffixes. Enfin, pour le compteur à deux bits, expliquer pourquoi deux suffixes qui affichent tous deux $11$ en binaire ne donnent pas nécessairement la même décision.

Les prérequis à revoir en priorité sont les quantificateurs sur une famille vide, les preuves par double inclusion, les invariants de boucle, les lois de De Morgan et l’addition binaire.

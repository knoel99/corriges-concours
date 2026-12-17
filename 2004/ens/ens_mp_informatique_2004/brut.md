# ENS MP — Informatique 2004 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

Ce problème de quatre heures comporte 13 questions. Dans un graphe ET/OU, chaque sommet est accessible depuis lui-même. Pour toute autre cible, un sommet OU exige qu’au moins un successeur puisse l’atteindre. Un sommet ET l’exige de tous ses successeurs. La partie 1 définit la plus petite relation qui satisfait ces règles et donne un test d’accessibilité linéaire. La partie 2 applique les mêmes opérations logiques à la lecture des mots par un automate alternant. Elle compare en particulier les tailles d’automates nécessaires pour reconnaître un singleton.

Le sujet laisse le choix du langage. Les algorithmes sont écrits en Python. Les affirmations des questions 1, 2 et 7.2 sont examinées à partir des définitions imprimées.

## Partie 1 — Accessibilité dans les graphes ET/OU

On pose $N=|V|$ et $m=|E|$. On note $G(s)$ l’ensemble des successeurs de $s$. Les unions et intersections sont prises dans $V$, donc l’union vide vaut $\varnothing$ et l’intersection vide vaut $V$.

Soit $g$ une application de $V$ dans $2^V$. Pour chaque sommet $s$, on combine les images de ses successeurs. On note $D_s(g)$ le résultat, obtenu par union en un sommet OU et par intersection en un sommet ET. Posons

$$F(g)(s)=\{s\}\cup D_s(g).$$

La compatibilité s’écrit $F(g)=g$. Les inclusions entre applications s’entendent sommet par sommet.

### Q1

#### Solution

Soit $c$ l’application constante de valeur $V$. En un sommet ET, l’intersection vaut $V$, même en l’absence de successeur. En un sommet OU qui a au moins un successeur, l’union vaut également $V$.

En revanche, en un sommet OU sans successeur, $F(c)(s)=\{s\}$. Deux sommets OU isolés donnent donc un contre-exemple.

**Pour un graphe d’au moins deux sommets, la constante est compatible si et seulement si tout sommet OU a un successeur.** Pour zéro ou un sommet, elle est toujours compatible.

### Q2

#### Solution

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

### Q3

#### Solution

L’opérateur $F$ est croissant pour l’inclusion, par croissance des unions et des intersections. Considérons toutes les applications $g$ vérifiant **l’inclusion** $F(g)\subseteq g$. Cette famille $\mathcal C$ contient la constante de valeur $V$. Définissons

$$B(s)=\bigcap_{g\in\mathcal C}g(s).$$

Pour tout $g$ de cette famille, $B\subseteq g$, donc $F(B)\subseteq F(g)$. Comme $F(g)\subseteq g$, on en déduit en prenant l’intersection

$$F(B)\subseteq B.$$

Par croissance, $F(F(B))\subseteq F(B)$. Ainsi $F(B)$ appartient lui-même à $\mathcal C$, d’où $B\subseteq F(B)$ par définition de l’intersection. Il y a donc égalité.

Tout point fixe appartient à $\mathcal C$ et contient $B$. Deux points fixes ayant cette propriété se contiendraient mutuellement. **Il existe donc un unique plus petit point fixe**, donné par

$$\boxed{A_{\mathcal G}=B}.$$

### Q4

#### Solution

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

### Q5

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

Ainsi, la cible 8 apparaît au sommet 4 au rang 6, car il faut l’avoir obtenue à la fois en 2 et en 5 au rang précédent. Un passage supplémentaire laisse toutes les lignes inchangées.

**2. Borne de stabilisation.** Fixons une cible $t$ et suivons sa colonne dans la relation, c’est-à-dire l’ensemble

$$X_n(t)=\{s\in V\mid t\in A_n(s)\}.$$

Il part de $\{t\}$. À chaque étape, on conserve ses éléments, on ajoute les OU ayant au moins un successeur dans cet ensemble et les ET dont tous les successeurs y appartiennent. Cette évolution ne dépend que de la colonne considérée. Toute égalité entre deux rangs consécutifs est donc définitive.

Chaque étape stricte ajoute au moins un sommet. Il y en a au plus $N-1$ pour chaque cible. La borne est uniforme, et le cas vide est immédiat.

$$\boxed{M=\max(0,N-1)}$$

Pour une chaîne orientée de $N$ sommets OU, la cible située en bout de chaîne gagne exactement un prédécesseur par étape jusqu’au premier sommet. La borne est atteinte.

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

### Q6

#### Solution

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

### Q7

#### Solution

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

Tout élément de $S_0$ atteint $s_0$. À chaque empilement ultérieur, un OU dispose d’un successeur déjà traité, ou un ET de tous ses successeurs déjà traités. Par récurrence, tous les sommets empilés appartiennent à $X_M(s_0)$.

Inversement, à l’arrêt, chaque sommet empilé a été traité. Un OU ayant un successeur dans $T$ a été empilé au plus tard au traitement du premier de ces successeurs. Un ET de degré positif dont tous les successeurs sont dans $T$ l’a été au plus tard au traitement du dernier. Les ET de degré nul sont dans $S_0$. Donc $T$ contient la cible et est fermé sous les deux règles de Q5. Par récurrence il contient chaque $X_n(s_0)$. Finalement, pour le parcours corrigé,

$$\boxed{T=A_{\mathcal G}^{-1}(\{s_0\})}.$$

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

## Partie 2 — Automates alternants

On note $B_q(v)$ le booléen « il existe un calcul réussi sur $v$ depuis $q$ ». Sur $\varepsilon$, il indique si $q$ est final. Sur $av$, la racine choisit un fils en mode OU et doit réussir depuis tous ses fils en mode ET. Ainsi, en mode OU,

$$B_q(av)=\bigvee_{p\in\delta(q,a)} B_p(v).$$

En mode ET,

$$B_q(av)=\bigwedge_{p\in\delta(q,a)} B_p(v).$$

Le type est $\tau(q,a)$. Un OU vide bloque le calcul. Un ET vide termine la branche avec succès, même s’il reste des lettres.

### Q8

#### Solution

Pour chacun des trois mots, la lecture du premier 0 en $q_0$ impose deux fils étiquetés $q_1$ et $q_0$. Le tableau décrit les deux branches issues de ces fils. La flèche vers $\top$ signale une transition `true` sans création de fils supplémentaire.

| Mot | Depuis le fils $q_1$ | Depuis le fils $q_0$ |
|---|---|---|
| $0101$ | $q_1\xrightarrow{1}q_1\xrightarrow{0}\top$ | $q_0\xrightarrow{1}q_3\xrightarrow{0}q_2\xrightarrow{1}\top$ |
| $0110$ | $q_1\xrightarrow{1}q_1\xrightarrow{1}q_1\xrightarrow{0}\top$ | $q_0\xrightarrow{1}q_2\xrightarrow{1}\top$ |
| $0111$ | $q_1\xrightarrow{1}q_0\xrightarrow{1}q_2\xrightarrow{1}\top$ | $q_0\xrightarrow{1}q_2\xrightarrow{1}\top$ |

Chaque choix est autorisé par la table. Les feuilles se trouvent toutes à la profondeur 2 ou 3. La condition de finalité à la profondeur 4 est donc satisfaite, bien que l’ensemble des états finaux soit vide. **Les trois calculs réussissent.**

### Q9

#### Solution

Dans un automate non déterministe à transitions étiquetées par des lettres, conservons les états, les états finaux, l’état initial et chaque liste de successeurs. Donnons **le type OU à toute transition**. Un calcul est alors un chemin lisant le mot en entier, car un OU sans successeur échoue. Il réussit exactement lorsque le chemin aboutit dans un état final. Cela vaut aussi pour le chemin vide.

Chaque arc apporte une unité à la somme des tailles des ensembles de successeurs. Avec un seul état initial, on obtient

$$\boxed{|\mathcal A_2|=|\mathcal A_1|}.$$

En présence de plusieurs états initiaux, un état initial neuf reprend pour chaque lettre l’union de leurs transitions. Il est final si au moins un des anciens états initiaux l’est. Ce choix simule le premier pas et traite $\varepsilon$. Il ajoute au plus un état et autant d’arcs qu’il y en avait, donc la taille reste linéaire.

### Q10

#### Solution

On conserve l’état initial et les ensembles de successeurs. On remplace $Q_f$ par $Q\setminus Q_f$ et on échange ET et OU pour chaque couple état-lettre. Prouvons pour tout mot $v$ et tout état $q$ l’identité

$$B^c_q(v)=\neg B_q(v).$$

Elle vaut sur le mot vide par le choix des états finaux. Supposons-la établie sur $v$. Pour une transition OU de l’automate initial, la valeur duale sur $av$ est

$$B^c_q(av)=\bigwedge_{p\in\delta(q,a)}\neg B_p(v).$$

Par la loi de De Morgan, c’est la négation du OU initial. L’autre loi traite une transition ET. Les deux formules restent vraies pour un ensemble vide de successeurs, puisque `true` et `false` s’échangent.

En particulier,

$$\boxed{L(\mathcal A^c)=A^*\setminus L(\mathcal A)}.$$

L’alphabet comporte au plus deux lettres. Inverser les types et les bits de finalité, puis recopier les listes, coûte **$O(|\mathcal A|)$**.

### Q11

#### Solution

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

### Q12

#### Solution

Dans $\mathcal A_1$, notons $H(v)$ l’ensemble des états depuis lesquels le mot $v$ est accepté. Fixons une lettre $a$. Pour toute partie $Y$ de $Q$, notons $\Phi_a(Y)$ l’ensemble obtenu en appliquant `avant` à cette lettre et à l’indicatrice de la partie. D’après Q11,

$$H(\varepsilon)=Q_f,$$

$$H(av)=\Phi_a(H(v)).$$

Prenons pour états les parties de $Q$ et pour unique état final parmi ces parties $Q_f$. Pour toute partie $Y$ et toute lettre $a$, introduisons l’arc

$$\Phi_a(Y)\xrightarrow{a}Y.$$

Montrons par récurrence sur la longueur du mot que **la seule partie d’où part un chemin étiqueté $v$ aboutissant à $Q_f$ est $H(v)$**. C’est immédiat pour le mot vide. Pour $av$, l’état après la première lettre doit être $H(v)$. L’unique arc sur $a$ qui y entre depuis une partie vient de $\Phi_a(H(v))$. Réciproquement, cet arc suivi du chemin fourni par la récurrence convient.

Ajoutons un état initial $I$. Pour chaque lettre $a$, il possède un arc vers chaque partie $Y$ vérifiant $q_0\in\Phi_a(Y)$. Il est final si $q_0\in Q_f$. Un chemin acceptant étiqueté $av$ part donc de $I$ si et seulement si $q_0\in H(av)$. La finalité de $I$ règle le cas vide. **Le langage est conservé.**

Posons $d=|Q|$. Il y a $2^d+1$ états et au plus $2|A|2^d$ arcs. On énumère les vecteurs de $d$ bits et on identifie chaque partie par la feuille correspondante d’un arbre binaire de profondeur $d$. Le calcul de $\Phi_a(Y)$ coûte $O(|\mathcal A_1|)$ et retrouver la feuille associée coûte $O(d)$. Comme l’alphabet est de taille au plus deux, le temps de construction est

$$\boxed{O(2^d\,|\mathcal A_1|)}.$$

### Q13

#### Solution

**1. Automate non déterministe.** Sur un chemin acceptant le mot $1^{2^n}$, relevons l’état de départ puis l’état atteint après chaque lettre. Si deux de ces états coïncident, on peut supprimer le segment qui les sépare. On obtient un chemin acceptant un mot strictement plus court, en contradiction avec la définition de $L_n$. Il faut donc **au moins $2^n+1$ états distincts**.

**2. Automate alternant.** Pour $n=0$, on prend deux états distincts et une transition OU sur $1$ de l’état initial vers le seul état final. Toutes les autres transitions sont `false`. Pour $n\ge 1$, posons $r=n-1$. Après la première lettre, il faudra reconnaître une longueur impaire $2k+1$ avec $k=2^r-1$.

On utilise un état initial $I$, un unique état final $e$ et un état $P$ chargé de détecter le dépassement. Chaque rang $0\le i<r$ possède deux états $B_{i,0}$ et $B_{i,1}$. Les bits sont numérotés depuis le poids faible. Sur le mot $1^{2k+1}$, on s’intéresse aux bits de $k$. L’état $B_{i,b}$ teste si le bit de rang $i$ vaut $b$. L’état $P$ teste si $k<2^r$.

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

Au rang $i$, les deux états $C$ ont chacun $i+1$ successeurs. Les $2i$ états $D$ en ont chacun deux. Les deux états associés au bit ont chacun au plus $i+2$ successeurs. Le coût par rang est donc $O(i+1)$, états et arcs compris. Le reste coûte $O(r+1)$. Ainsi **l’automate reconnaît exactement $L_n$ et sa taille est $O(n^2)$**.

## Bilan

L’accessibilité est le plus petit point fixe des règles ET/OU. Une cible fixée se traite en temps linéaire en propageant les résultats vers les prédécesseurs. Pour un automate alternant, la même logique s’évalue sur les suffixes du mot. La complémentation conserve la taille, tandis que le passage au non-déterminisme peut exiger au moins $2^n+1$ états pour un langage décrit par un automate alternant de taille quadratique en $n$.

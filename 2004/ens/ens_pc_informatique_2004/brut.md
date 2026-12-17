# ENS PC — Informatique 2004 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

L’épreuve de quatre heures des ENS de Paris et Lyon, filière PC, groupe I, comporte **13 questions**. On calcule d’abord la plus petite relation d’accessibilité d’un graphe ET/OU (Q1 à Q7). On étudie ensuite les calculs, les langages et la taille des automates alternants (Q8 à Q13).

Le langage est libre. On utilise Python et le modèle de coût de l’énoncé. On note $N$ le nombre de sommets et $M$ le nombre d’arêtes. Les sommets sont numérotés de 1 à $N$. Chaque `G[s]` est la liste sans répétition des successeurs de $s$. Dans $V$, l’union vide vaut $\varnothing$ et l’intersection vide vaut $V$.

## 1 — Accessibilité dans les graphes ET/OU

### Q1

#### Solution

Notons $C$ l’application constante de valeur $V$. Si $s$ possède un successeur, l’union comme l’intersection des $C(u)$ sur ses successeurs vaut $V$. L’ajout de $s$ ne change rien. Pour un sommet ET sans successeur, l’intersection vide donne encore $V$.

En revanche, en un sommet OU sans successeur, le membre de droite se réduit à $\{s\}$. Sur deux sommets isolés dont l’un est OU, on n’obtient donc pas $V$.

**Pour $N\ge 2$, l’affirmation est vraie exactement en l’absence de sommet OU sans successeur.** Pour $N\le 1$, elle est toujours vraie.

### Q2

#### Solution

**L’affirmation est fausse, même si chaque sommet possède un successeur.** Prenons quatre sommets OU $r,x,y,t$. Les successeurs de $r$ sont $x$ et $y$. Chacun des trois autres sommets a pour seul successeur lui-même.

| Sommet | $g_1$ | $g_2$ | $h=g_1\cap g_2$ |
|---|---|---|---|
| $r$ | $V$ | $V$ | $V$ |
| $x$ | $\{x,t\}$ | $\{x\}$ | $\{x\}$ |
| $y$ | $\{y\}$ | $\{y,t\}$ | $\{y\}$ |
| $t$ | $\{t\}$ | $\{t\}$ | $\{t\}$ |

Sur chaque boucle, les images par les deux applications contiennent le sommet lui-même, ce qui suffit. En $r$, chacune donne bien $V$ en réunissant les images des deux successeurs avec $\{r\}$. Pour $h$, ce calcul donne

$$\{r\}\cup h(x)\cup h(y)=\{r,x,y\}.$$

Or $t$ appartient à $h(r)$. Les deux applications utilisaient des successeurs différents pour obtenir $t$.

### Q3

#### Solution

Notons $H_s(g)$ la combinaison des images des successeurs de $s$ par $g$. C’est leur union pour OU et leur intersection pour ET. Posons

$$F(g)(s)=\{s\}\cup H_s(g).$$

La compatibilité signifie $F(g)=g$. On ordonne les applications par inclusion en chaque sommet. Les unions et les intersections préservent cet ordre, donc $F$ est croissante.

Partons de $U_0(s)=\{s\}$ et posons $U_{k+1}=F(U_k)$. L’inclusion $U_0\subseteq U_1$ se propage par croissance de $F$. Chaque étape stricte ajoute au moins un couple de $V\times V$, donc la suite se stabilise en un point fixe $U$.

Toute application compatible $g$ contient $U_0$. Si elle contient $U_k$, elle contient aussi $F(U_k)$ puisque $F(g)=g$. Elle contient donc $U$. Deux applications ayant cette propriété et compatibles se contiennent mutuellement.

$$\boxed{A_{\mathcal G}=U}$$

### Q4

#### Solution

Les ensembles sont des tableaux booléens de longueur $N+1$ dont la case 0 est ignorée. Ainsi `g[s][x]` indique l’appartenance de $x$ à $g(s)$. Le booléen `est_et[s]` code le type ET.

**1 à 3. Appartenance, égalité et union.**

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

L’appartenance lit une case en **$O(1)$**. Deux ensembles sont égaux si et seulement si aucun bit ne diffère. Le OU des bits exprime l’appartenance à l’union. Ces deux derniers traitements coûtent chacun **$O(N)$** au pire.

**4. Union des images.**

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

Après chaque indice, `R` contient l’union ou l’intersection des lignes déjà lues, par le choix de l’élément neutre puis l’opération effectuée sur chaque bit. Extraire les indices de $S$ et initialiser le résultat coûtent $O(N)$. Chaque ligne retenue coûte $O(N)$, d’où **$O(N(1+|S|))$**.

**5. Compatibilité.**

```python
def compatible(G, est_et, g):
    for s in range(1, len(G)):
        R = fusion(G[s], g, est_et[s])
        R[s] = True
        if not egaux(R, g[s]):
            return False
    return True
```

La ligne comparée à `g[s]` est exactement $F(g)(s)$. Pour le sommet $s$, le coût est $O(N(1+|G(s)|))$. Comme chaque arête figure dans une seule liste, le coût total est **$O(N(N+M))$**.

### Q5

#### Solution

**1. Calcul sur la figure 1.** Les chiffres d’une case énumèrent les éléments de l’ensemble, par exemple $346$ désigne $\{3,4,6\}$. Chaque colonne est calculée à partir de la précédente.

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

Ainsi les lignes 7 et 9 ont pour seul élément commun au rang 1 le sommet 8, d’où $A_2(6)=\{6,8\}$. Le dernier ajout est celui de 8 à la ligne 4 au rang 6. Un passage supplémentaire ne modifie rien.

**2. Stabilisation.** Fixons une cible $t$ et posons

$$X_k(t)=\{s\in V\mid t\in A_k(s)\}.$$

Cet ensemble part de $\{t\}$. À chaque tour il conserve ses éléments et gagne les sommets OU ayant au moins un successeur dans $X_k(t)$ et les sommets ET dont tous les successeurs y figurent. La règle ne dépend que de cette colonne. Un tour sans gain la fixe définitivement. Il y a au plus $N-1$ tours stricts par cible, menés en parallèle. On peut donc prendre comme rang commun, pour $N\ge 1$,

$$\boxed{M_{\mathrm{stab}}=N-1}.$$

Pour le graphe vide, le rang 0 convient.

**3. Identification.** La suite de Q3 est croissante et contient les singletons. Dans $U_k(s)\cup H_s(U_k)$, les deux termes sont inclus dans $U_{k+1}(s)$. Réciproquement, la réunion contient $\{s\}$ et $H_s(U_k)$, donc $U_{k+1}(s)$. Ainsi $U_k$ suit la récurrence de $A_k$ avec la même initialisation. Par Q3,

$$\boxed{A=A_{\mathcal G}}.$$

**4. Algorithme.**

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

Le tableau `h` reçoit le rang suivant sans altérer le précédent. Après $N-1$ tours, le tableau est stable. Chaque tour coûte $O(N(N+M))$ par le décompte de Q4. Initialisation comprise, le temps est **$O(N^2(N+M))$** et l’espace auxiliaire **$O(N^2)$**.

### Q6

#### Solution

On applique séparément la récurrence de Q5 à chaque cible de $S$, puis on réunit les colonnes obtenues.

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

Après $k$ tours pour $t$, `X` représente $X_k(t)$. Les tests `any` et `all` réalisent les deux conditions de Q5, y compris sur la liste vide. Un sommet est retenu dès qu’une des colonnes finales le contient, ce qui donne bien

$$\boxed{A_{\mathcal G}^{-1}(S)=\bigcup_{t\in S}X_{N-1}(t)}.$$

Pour $N\ge 1$, un tour coûte $O(N+M)$. Le coût total est donc **$O(N+|S|N(N+M))$** en temps et **$O(N)$** en espace auxiliaire. Si $S$ est vide, le résultat est vide.

On ne peut pas initialiser une seule colonne à $S$. Si un sommet ET $r$ a pour successeurs deux sommets distincts $x,y$ munis chacun de sa seule boucle, alors $A_{\mathcal G}(r)=\{r\}$. Partir de $\{x,y\}$ en bloc ferait entrer $r$ à tort.

### Q7

#### Solution

**1. Complexité de la figure 2.** Le compteur de la cible $s_0$ est forcé à zéro. Ensuite les compteurs décroissent à chaque modification. Chaque sommet peut donc être empilé et dépilé au plus une fois, même si un compteur devient négatif. Chaque liste de prédécesseurs est parcourue au plus une fois. Le coût est **$O(N+M)$**.

**2. Correction et cas des sommets sans successeur.** Prenons deux sommets isolés, la cible $s_0$ et un sommet ET $u$. La figure 2 ne traite que la cible. Pourtant l’intersection vide impose $A_{\mathcal G}(u)=V$. Le compteur de $u$ est déjà nul et ne subira aucune décrémentation.

**Il faut empiler initialement la cible et tous les sommets ET sans successeur, sans doublon.** En l’absence de tels sommets hors de la cible, c’est l’algorithme imprimé.

Soit $T$ l’ensemble des sommets dépilés. À chaque entrée dans la boucle externe, pour $s\ne s_0$, si $d(s)$ est le seuil initial (degré sortant pour ET, 1 pour OU), on a

$$n(s)=d(s)-|G(s)\cap T|.$$

En effet, chaque successeur dépilé entraîne exactement une décrémentation. Pour $s_0$, il faut remplacer $d(s_0)$ par zéro dans cette formule.

La cible et les sommets ET sans successeur accèdent à $s_0$. Pour tout autre sommet, le passage à zéro atteste qu’au moins un successeur a été traité dans le cas OU, ou que tous l’ont été dans le cas ET. Par récurrence sur les insertions et par compatibilité, tous les sommets insérés accèdent à $s_0$.

À la fin, tout sommet hors de $T$ a encore un compteur strictement positif. Ainsi $T$ contient la cible et est fermé sous les deux règles de Q5. Il contient donc $X_k(s_0)$ pour tout $k$ par récurrence. Les deux inclusions donnent

$$\boxed{T=A_{\mathcal G}^{-1}(\{s_0\})}.$$

**3. Préparation.**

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

Chaque arête de $s$ vers $u$ ajoute exactement une fois $s$ à `prec[u]` et contribue au degré sortant de son origine. Les seuils OU sont ensuite mis à 1. Le temps total et la place occupée sont **$O(N+M)$**.

**4. Test d’accessibilité.**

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

On part de la cible **$t$**. D’après la question 7.2, le sommet **$s$** est traité si et seulement si $t$ appartient à $A_{\mathcal G}(s)$. La préparation et la propagation coûtent ensemble **$O(N+M)$**. En réutilisant la préparation pour Q6 et en réunissant les résultats, on obtient le temps $O((1+|S|)(N+M))$.

## 2 — Automates alternants

Pour un mot $v$, notons $B(v)$ l’ensemble des états depuis lesquels il existe un calcul réussi sur $v$. Pour une lettre $a$ et un ensemble $Y$ d’états, définissons $\Phi_a(Y)$ comme suit. On retient un état si sa liste de destinations sur $a$ rencontre $Y$ dans le cas OU ou est incluse dans $Y$ dans le cas ET. Le type est $\tau(q,a)$.

$$B(\epsilon)=Q_f$$

$$B(av)=\Phi_a(B(v))$$

En effet, à la racine, il faut choisir un fils qui réussit ou faire réussir tous les fils. Une liste vide donne `false` pour OU et `true` pour ET. Dans ce dernier cas la branche s’arrête au nœud courant.

### Q8

#### Solution

Pour chacun des trois mots, le premier 0 impose les deux fils $q_1$ et $q_0$. Chaque case donne, dans l’ordre, les nœuds d’une branche après la racine, sous la forme (état, suffixe restant). Au dernier nœud de chaque case, la première lettre du suffixe donne `true`.

| Mot | Branche issue de $q_1$ | Branche issue de $q_0$ |
|---|---|---|
| $0101$ | $(q_1,101)$, $(q_1,01)$ | $(q_0,101)$, $(q_3,01)$, $(q_2,1)$ |
| $0110$ | $(q_1,110)$, $(q_1,10)$, $(q_1,0)$ | $(q_0,110)$, $(q_2,10)$ |
| $0111$ | $(q_1,111)$, $(q_0,11)$, $(q_2,1)$ | $(q_0,111)$, $(q_2,11)$ |

Les choix sur 1 depuis $q_1$ et $q_0$ sont autorisés par leurs disjonctions. Le passage depuis $q_3$ sur 0 impose $q_2$. Toutes les branches finissent en $q_1$ sur 0 ou en $q_2$ sur 1. **Les trois calculs réussissent** sans feuille à profondeur 4, comme l’exige ici l’absence d’état final.

### Q9

#### Solution

Pour un automate non déterministe à transitions étiquetées par des lettres, gardons les états, l’état initial et les états finaux. Pour chaque couple état-lettre, prenons les mêmes destinations et le type OU. Sans destination, la transition est `false`.

Chaque calcul réussi est alors un chemin lisant tout le mot et aboutissant en un état final. Réciproquement, tout chemin acceptant fournit les choix de ce calcul, y compris pour le mot vide. Les nombres d’états et de transitions sont conservés.

Si plusieurs états sont initiaux, on ajoute un état initial unique qui réunit leurs destinations pour chaque lettre. Il est final si l’un d’eux l’est. On recopie au plus une fois chaque transition concernée. Dans les deux conventions,

$$\boxed{|\mathcal A_2|=O(|\mathcal A_1|)}.$$

### Q10

#### Solution

Conservons l’alphabet, les états, l’état initial et les listes de destinations. Échangeons ET et OU pour chaque couple état-lettre et prenons $Q\setminus Q_f$ comme ensemble final.

Pour le mot vide, les ensembles de départ gagnants sont complémentaires. Supposons-les complémentaires sur $v$. Sur $av$, l’échec de tous les choix d’un OU devient la réussite de tous les fils du ET dual. L’échec d’au moins un fils d’un ET devient la réussite d’un choix du OU dual. Ces négations valent aussi sur une liste vide. Par récurrence,

$$B_{\mathcal A^c}(w)=Q\setminus B_{\mathcal A}(w).$$

En testant l’état initial, on obtient **le complémentaire dans $A^*$**. L’alphabet compte au plus deux lettres. Le parcours des états et des listes prend **$O(|\mathcal A|)$**.

### Q11

#### Solution

On numérote ici les états à partir de 0. `final` est leur tableau d’appartenance à $Q_f$. Les transitions et les types sont indexés par état puis par lettre.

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

Avant chaque tour, `apres` représente $B(v)$ pour le suffixe déjà parcouru, initialement vide. Le tour calcule $\Phi_a(B(v))$ dans un tableau distinct, donc le dernier test porte sur $B(w)$.

Pour une lettre, le coût est au plus proportionnel à $|Q|$ plus la somme des longueurs des listes de cette lettre. Le temps est **$O(|w|\,|\mathcal A|)$** pour un mot non vide et l’espace auxiliaire **$O(|Q|)$**. Pour le mot vide, on lit directement le bit initial en temps constant.

### Q12

#### Solution

Prenons pour états les sous-ensembles de $Q$. Pour chaque lettre $a$ et chaque sous-ensemble $Y$, créons l’arc

$$\Phi_a(Y)\xrightarrow{a}Y.$$

Les états initiaux sont les ensembles contenant $q_0$. L’unique état final est le sous-ensemble $Q_f$, même s’il est vide.

Pour tout mot $v$, **le seul état d’où ce mot mène à $Q_f$ est $B(v)$**. C’est vrai pour le mot vide. Pour $av$, le premier arc doit aboutir à $B(v)$ par hypothèse de récurrence. Par construction, cet arc existe et son origine est précisément $\Phi_a(B(v))$. Le mot est donc reconnu si et seulement si $q_0$ appartient à $B(v)$.

Pour avoir un seul état initial, on applique le regroupement de Q9. Le nouvel état est final exactement si $q_0$ appartient à $Q_f$.

Avec $r=|Q|$, on énumère $2^r$ tableaux de bits. Un arbre binaire de profondeur $r$ permet de retrouver chaque état en suivant ses bits en $O(r)$. Pour chaque tableau et chaque lettre, calculer $\Phi_a$ coûte $O(|\mathcal A_1|)$. Il y a au plus deux lettres et un arc par couple $(a,Y)$ avant regroupement. Le temps de construction est donc

$$\boxed{O(2^{|Q|}\,|\mathcal A_1|)}.$$

### Q13

#### Solution

**1. Automate non déterministe.** Un chemin acceptant le mot $1^{2^n}$ visite $2^n+1$ états en comptant les occurrences. Si deux d’entre elles coïncident, supprimer le tronçon entre elles donne un chemin acceptant un mot plus court. C’est impossible pour ce singleton. Il faut donc **au moins $2^n+1$ états distincts**.

**2. Automate alternant.** Pour $n\ge 1$, posons $m=n-1$. On compte par pas de deux lettres. Sur $1^{2k+1}$, on teste l’écriture binaire de $k$. L’état $B_{i,b}$ indique si le bit $i$ vaut $b$. L’état $H$ teste si $k<2^m$. Les états intermédiaires permettent de séparer les opérations ET et OU.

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

Les indices de toutes les grandes disjonctions ou conjonctions commencent à 0. On omet les familles vides. Si l’alphabet contient 0, toutes les transitions sur 0 valent `false`. Aucune transition sur 1 ne vaut `true`, donc aucune branche réussie ne peut s’arrêter avant un éventuel 0.

Seul $z$ accepte le mot vide et il ne réussit sur aucun autre mot. Considérons désormais les mots formés de 1. Sur une lettre, $H$ et tous les $B_{i,0}$ réussissent, tandis que les $B_{i,1}$ échouent. À longueur au moins 2, les transitions via $X,Y,D$ ramènent les tests à une longueur diminuée de deux. Ainsi $H$ et les $B_{i,b}$ échouent à toute longueur paire, par récurrence à partir de 0.

Passons de $2k+1$ à $2(k+1)+1$. Si tous les bits inférieurs à $i$ valent 1, la retenue inverse le bit $i$, ce que teste $X_{i,b}$. Sinon un indice inférieur de bit nul permet de choisir $Y_{i,b,j}$ et le bit reste inchangé. Cela prouve la propriété des bits par récurrence.

Le test $H$ reste vrai exactement s’il l’était au pas précédent et si un des $m$ bits était nul. Il devient donc faux à $k=2^m$ et le reste. Depuis $p$, il faut lire une lettre puis réussir $H$ avec tous les bits à 1. Le seul entier possible est $k=2^m-1$. La longueur totale vaut alors

$$\boxed{1+(2(2^m-1)+1)=2^n}.$$

Pour $m=0$, on passe par $H$ puis par $z$. On reconnaît bien le seul mot $11$. Pour $n=0$, on garde seulement l’arc de $p$ vers $z$ sur 1.

Les états $Y$ sont en nombre $m(m-1)$ et ont deux destinations chacun. Il y a $O(m+1)$ autres états, avec chacun $O(m+1)$ destinations. La taille, états et destinations compris, est donc **$O(n^2)$**.

## Bilan

La plus petite relation compatible se calcule par itération croissante. Avec les listes de prédécesseurs, une cible fixée ne demande qu’un parcours en **$O(N+M)$**. Pour les automates, le calcul sur les suffixes décide l’acceptation en **$O(|w|\,|\mathcal A|)$** pour un mot non vide. Les deux modèles reconnaissent les mêmes langages, mais la famille des singletons $L_n$ exige au moins $2^n+1$ états non déterministes pour une taille alternante quadratique.

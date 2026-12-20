# BCE ECG — Maths appliquées (ESSEC-HEC) 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/80f155f13629af1a837fe3ccf6107cf98dc2fe50#diff-0fb688d4a92a8454abeb99192297f7a6b3d3036cfdeb0fc48d5c941d97956b20) |
| Révision | Claude Fable 5.2 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c46e28d2857acd863a938eed5b4825666736a105#diff-0fb688d4a92a8454abeb99192297f7a6b3d3036cfdeb0fc48d5c941d97956b20) |

## Présentation du sujet

Épreuve de Maths appliquées de la BCE, filière ECG (conception ESSEC–HEC Paris), session 2024 (code sujet 288, 7 pages, **20 questions**). Cadre : un espace probabilisé $(\Omega,\mathcal A,P)$, un entier $n\geq 3$, un réel $p\in\,]0,1[$.

Le **graphe aléatoire d’Erdős–Rényi** $G(n,p)$ a pour sommets $\llbracket 0,n-1\rrbracket$. L'arête $\{u,v\}$ est présente si et seulement si $T_{u,v}=1$ ($u<v$), les $T_{u,v}$ étant des Bernoulli$(p)$ indépendantes.

**Découpage et notions mobilisées** — quatre parties :

- **Partie I — Nombre aléatoire de triangles (Q1–Q5)** : $Z_n$ = nombre de triangles de $G(n,p)$. Dénombrement ($r=\binom{n}{3}$), espérance, puis **variance exacte** par décomposition en covariances : hors diagonale, seules les paires de triangles partageant une arête contribuent. Notions : variables de Bernoulli, indépendance, espérance, variance, covariance, linéarité.
- **Partie 2 — Étude informatique (Q6–Q8)** : listes d'adjacence en Python — suppression du dernier sommet, comptage des triangles par paires de voisins, puis **simulation de Monte-Carlo** de $P(Z_n=0)$ pour $p=1/n$. Notions : listes Python, boucles imbriquées, fréquence empirique.
- **Partie 3 — Inégalité de Harris (Q9–Q10)** : corrélation positive $E(Y_kZ_k)\geq E(Y_k)E(Z_k)$ pour deux fonctions $k$-croissantes de variables indépendantes. Preuve en $k=1$ par double espérance, puis **récurrence** par conditionnement sur la dernière variable. Notions : fonctions croissantes de plusieurs variables, théorème de transfert, espérance itérée.
- **Partie 4 — Inégalité de Janson (Q11–Q20)** : encadrement de $P(Z_n=0)$, limite $e^{-c^3/6}$ pour $p=c/n$, cohérence avec la simulation, et preuve de la corrélation conditionnelle (1). Notions : probabilité conditionnelle, inégalité de Boole, $1-x\leq e^{-x}$, équivalents ($\ln(1-x)\sim -x$), théorème des gendarmes.

**Difficulté et gestion du temps** : sujet long mais très guidé ; les questions courtes (Q1, Q2b, Q5, Q11, Q12, Q14, Q18, Q19) rapportent vite. Les questions charnières à soigner : Q3–Q4 (variance), Q7 (fonction Python), Q9–Q10 (Harris, cœur du sujet), Q16–Q17 (Janson), Q20 (preuve de (1)). Questions d'informatique abordables directement (Q6–Q8). Prévoir de garder 20–30 minutes pour la relecture des formules encadrées.

**Questions abordables à ne pas laisser passer** : Q1, Q2, Q5, Q11, Q12, Q14, Q18, Q19 (calculs directs) ; Q6–Q8 si vous êtes à l'aise en Python.

## Partie I — Nombre aléatoire de triangles

Cette partie met en place le modèle $G(n,p)$ et calcule les deux premiers moments de $Z_n$.

**Rappel de cours** : la variable de Bernoulli associée à un événement $A$ vaut 1 si cet événement est réalisé et 0 sinon. On l'appelle aussi son indicatrice, notée $\mathbf 1_A$. Elle suit la loi de Bernoulli de paramètre $P(A)$, d'où $E(\mathbf 1_A)=P(A)$ et $V(\mathbf 1_A)=P(A)(1-P(A))$.

**Variance d'une somme** : $V(\sum_i Y_i)=\sum_i V(Y_i)+2\sum_{i<j}\operatorname{cov}(Y_i,Y_j)$, ou directement $V(\sum_i Y_i)=\sum_{(i,j)}\operatorname{cov}(Y_i,Y_j)$ par bilinéarité ; deux variables indépendantes ont une covariance nulle.

### Q1
> [!INDICATION]
> $r$ est le nombre de parties à trois éléments d'un ensemble qui en compte $n$.

#### Solution
$\mathcal T$ est l'ensemble des parties à trois éléments de $\llbracket 0,n-1\rrbracket$, qui en compte $n$, donc :

$$\boxed{r=\binom{n}{3}}$$

c'est-à-dire $r=\frac{n(n-1)(n-2)}{6}$.

### Q2
> [!INDICATION]
> Exprimer l'événement « $t_k$ est un triangle » à l'aide des trois variables $T$ des arêtes de $t_k$ ; pour $u<v$, on convient de noter $T_{v,u}=T_{u,v}$.

> [!INDICATION]
> Pour la loi de $Y_k$ : produit de variables de Bernoulli indépendantes à valeurs dans $\{0,1\}$.

#### Solution
a) Soit $t_k=\{u,v,w\}$ avec $u<v<w$. $t_k$ est un triangle si et seulement si $T_{u,v}=T_{v,w}=T_{u,w}=1$. Les variables étant à valeurs dans $\{0,1\}$ :

$$Y_k=T_{u,v}\,T_{v,w}\,T_{u,w}$$

b) Les trois variables $T_{u,v},T_{v,w},T_{u,w}$ sont indépendantes et suivent la loi de Bernoulli$(p)$, donc :

$$P(Y_k=1)=p^3$$

Comme $Y_k\in\{0,1\}$, $Y_k$ suit la loi de Bernoulli de paramètre $p^3$ ; en particulier $E(Y_k)=p^3$ et $V(Y_k)=p^3(1-p^3)$.

c) Chaque triangle de $G$ correspond à exactement un élément $t_k$ de $\mathcal T$, donc $Z_n=\sum_{k=1}^{r}Y_k$, et par linéarité, avec $r=\binom{n}{3}$ :

$$\boxed{E(Z_n)=\binom{n}{3}p^3}$$

> [!METHODE]
> Pour calculer l'espérance d'un nombre d'objets, le décomposer en somme d'indicatrices et utiliser la linéarité, même si les indicatrices sont dépendantes.

### Q3
> [!INDICATION]
> Écrire la variance de la somme comme une double somme de covariances (bilinéarité).

> [!INDICATION]
> Pour $(i,j)\in\mathcal F$ : comparer les ensembles d'arêtes de $t_i$ et $t_j$ ; conclure à l'indépendance, donc à une covariance nulle.

#### Solution
a) On a $V(Z_n)=\operatorname{cov}(Z_n,Z_n)$ et $Z_n=\sum_{k=1}^{r}Y_k$ (Q2c), donc :

$$V(Z_n)=\operatorname{cov}\!\left(\sum_{i=1}^{r}Y_i,\ \sum_{j=1}^{r}Y_j\right)$$

puis, par bilinéarité de la covariance :

$$V(Z_n)=\sum_{(i,j)\in\llbracket 1,r\rrbracket^2}\operatorname{cov}(Y_i,Y_j)$$

b) Si $(i,j)\in\mathcal F$, $t_i$ et $t_j$ ont au plus un sommet commun, donc aucune arête commune : les trois variables $T$ qui définissent $Y_i$ sont distinctes des trois qui définissent $Y_j$.

Les $T_{u,v}$ étant mutuellement indépendantes, $Y_i$ et $Y_j$ sont indépendantes (lemme des coalitions), d'où $\operatorname{cov}(Y_i,Y_j)=0$.

Les couples de $\llbracket 1,r\rrbracket^2$ se répartissent entre la diagonale $i=j$, où $\operatorname{cov}(Y_i,Y_i)=V(Y_i)$, l'ensemble $\mathcal E$ et l'ensemble $\mathcal F$, où la covariance est nulle. La somme de a) se réduit donc à :

$$V(Z_n)=\sum_{i=1}^{r}V(Y_i)+\sum_{(i,j)\in\mathcal E}\operatorname{cov}(Y_i,Y_j)$$

c) Pour $(i,j)\in\mathcal E$, $\operatorname{cov}(Y_i,Y_j)=E(Y_iY_j)-p^6$ et $V(Y_i)=p^3(1-p^3)$. Avec $a_n=\mathrm{Card}(\mathcal E)$ et $\Delta_n=\sum_{(i,j)\in\mathcal E}E(Y_iY_j)$ :

$$\boxed{V(Z_n)=r\,p^3(1-p^3)+\Delta_n-a_n p^6}$$

> [!PIEGE]
> Ne pas oublier le terme $-a_n p^6$ : la covariance n'est pas $E(Y_iY_j)$, il faut retrancher $E(Y_i)E(Y_j)=p^6$.

### Q4
> [!INDICATION]
> Si $i\equiv j$, écrire $t_i=\{u,v,w\}$, $t_j=\{u,v,x\}$ et développer $Y_iY_j$ ; utiliser $T^2=T$ pour les variables à valeurs dans $\{0,1\}$.

> [!INDICATION]
> Combien d'arêtes distinctes reste-t-il dans le produit ? Conclure pour $E(Y_iY_j)$, puis réinjecter dans Q3c.

#### Solution
Pour $a<b$, on pose $T_{b,a}=T_{a,b}$. Si $i\equiv j$ : $t_i=\{u,v,w\}$, $t_j=\{u,v,x\}$ avec $u,v,w,x$ distincts, et :

$$Y_iY_j=T_{u,v}^{2}\,T_{v,w}\,T_{u,w}\,T_{v,x}\,T_{u,x}$$

qui se réduit, puisque $T_{u,v}^2=T_{u,v}$, à :

$$Y_iY_j=T_{u,v}\,T_{v,w}\,T_{u,w}\,T_{v,x}\,T_{u,x}$$

Produit de **cinq** variables de Bernoulli indépendantes, donc :

$$E(Y_iY_j)=p^5$$

Ainsi $\Delta_n=a_n p^5$, et :

$$\boxed{V(Z_n)=\binom{n}{3}\left(p^3-p^6\right)+a_n\left(p^5-p^6\right)}$$

> [!METHODE]
> Idempotence des indicatrices : $T^2=T$ fait passer de 6 facteurs à 5 facteurs distincts — c'est toute la différence entre $p^6$ et $p^5$.

### Q5
> [!INDICATION]
> Compter les triplets $(\{u,v\},w,y)$ : choisir d'abord la paire non ordonnée, puis $w$ et $y$ ordonnés parmi les sommets restants.

> [!INDICATION]
> Pour $a_n$ : associer à chaque couple $(i,j)\in\mathcal E$ le triplet $(t_i\cap t_j, w, y)$ et vérifier que c'est une bijection.

#### Solution
a) Nombre de triplets $(\{u,v\},w,y)$ avec $u,v,w,y$ distincts dans $\llbracket 0,n-1\rrbracket$ : $\binom{n}{2}$ choix de $\{u,v\}$, puis $(n-2)(n-3)$ choix ordonnés de $(w,y)$ :

$$\binom{n}{2}(n-2)(n-3)=\frac{n(n-1)(n-2)(n-3)}{2}$$

b) L'application $(i,j)\mapsto (\{u,v\},w,y)$, où $t_i\cap t_j=\{u,v\}$, $t_i=\{u,v,w\}$, $t_j=\{u,v,y\}$, est bijective de $\mathcal E$ sur l'ensemble des triplets de a). En effet, les deux parties ainsi reconstruites déterminent un unique couple ordonné d'indices. On en déduit

$$\boxed{a_n=\frac{n(n-1)(n-2)(n-3)}{2}}$$

#### Compléments de cours — Partie I (moments d'une somme d'indicatrices)

**Indicatrices et Bernoulli.** Si $A$ est un événement, $Y=\mathbf 1_A$ suit la loi de Bernoulli$(P(A))$ : $E(Y)=P(A)$, $V(Y)=P(A)(1-P(A))$, et $Y^2=Y$.

Le produit de deux indicatrices est toujours l'indicatrice de l'intersection. Ici, $E(Y_iY_j)=P(Y_i=1,Y_j=1)$. Cette probabilité vaut $p^d$ si les deux triangles requièrent au total $d$ arêtes distinctes, par indépendance des variables d'arête.

**Variance d'une somme.** $V(\sum_i Y_i)=\sum_{i,j}\operatorname{cov}(Y_i,Y_j)$. Les termes diagonaux valent $V(Y_i)$. Pour $i\ne j$, la covariance est nulle sauf si les deux triangles partagent une arête. Elle vaut alors $p^5(1-p)>0$. Pour chaque arête fixée, il existe $(n-2)(n-3)$ couples ordonnés de sommets supplémentaires, d'où $a_n=\binom{n}{2}(n-2)(n-3)$.

**Résultat final.** $V(Z_n)=\binom{n}{3}(p^3-p^6)+\frac{n(n-1)(n-2)(n-3)}{2}(p^5-p^6)$.

## Partie 2 — Étude informatique

Cette partie traduit le comptage des triangles en Python, sur les **listes d'adjacence** : $L[s]$ est la liste des voisins du sommet $s$. **Rappel de cours** : dans un graphe non orienté représenté par listes d'adjacence, $s'\in L[s]$ équivaut à $s\in L[s']$ ; `L.pop()` supprime et renvoie le dernier élément ; `a.remove(s)` supprime la première occurrence de $s$ dans la liste `a`.

### Q6
> [!INDICATION]
> Un triangle contenant $s$ est déterminé par une paire de voisins de $s$ qui sont reliés entre eux : parcourir les paires $(i,j)$ avec $i<j$ dans `adj`.

> [!INDICATION]
> Tester si le second voisin appartient à la liste d'adjacence du premier : `... in L[...]`.

#### Solution
```python
def triangle2s(s, L):
    cpt = 0
    adj = L[s]
    for i in range(len(adj)):
        for j in range(i+1, len(adj)):
            if adj[j] in L[adj[i]]:
                cpt += 1
    return cpt
```

Chaque paire de voisins distincts $\{a,b\}$ de $s$ reliés forme un unique triangle $\{s,a,b\}$.

> [!PIEGE]
> `range(i+1, len(adj))` (et non `range(len(adj))`) : sinon chaque triangle est compté deux fois.

### Q7
> [!INDICATION]
> Utiliser `supprimeDer` : compter les triangles contenant le dernier sommet, supprimer ce sommet, recommencer.

> [!INDICATION]
> Pourquoi chaque triangle n'est-il compté qu'une seule fois ? Penser au plus grand sommet du triangle.

#### Solution
```python
def nbTriangles(L):
    cpt = 0
    while len(L) > 0:
        cpt += triangle2s(len(L)-1, L)
        supprimeDer(L)
    return cpt
```

Un triangle $\{u,v,w\}$ avec $u<v<w$ est compté exactement une fois, au moment où le sommet $w$ est le dernier sommet de la liste (alors $u$ et $v$ sont encore présents et reliés à $w$).

> [!METHODE]
> Suppression successive du dernier sommet : technique générale pour compter des sous-structures « une fois chacune » (le plus grand élément joue le rôle de témoin).

> [!PIEGE]
> `supprimeDer` modifie `L` en place : après l'appel `nbTriangles(L)`, la liste est vide. C'est sans conséquence dans `fonctionMystere`, qui construit un nouveau graphe à chaque tour de boucle.

### Q8
> [!INDICATION]
> Lire la fonction ligne à ligne : que vaut `graphe(n, 1/n)` ? que teste `nbTriangles(L) == 0` ? que renvoie `cpt/1000` ?

#### Solution
`fonctionMystere(n)` effectue 1000 tirages indépendants de $G(n,1/n)$ et renvoie la fréquence empirique `cpt/1000` de l'événement « aucun triangle ». D'après la loi faible des grands nombres, cette fréquence est une **valeur approchée de $P(Z_n=0)$ pour $p=\dfrac{1}{n}$** (estimation de Monte-Carlo).

En posant $q=P(Z_n=0)$, le compteur suit la loi binomiale de paramètres $1000$ et $q$. La fréquence a donc pour écart-type $\sqrt{q(1-q)/1000}$.

#### Compléments de cours — Partie 2 (listes d'adjacence et Monte-Carlo)

**Listes d'adjacence.** Pour un graphe non orienté à $n$ sommets, `L[s]` contient les voisins de `s`. L'arête $\{a,b\}$ est présente si et seulement si `b in L[a]` (et `a in L[b]`). `supprimeDer(L)` retire le sommet `s = len(L)-1` : `L.pop()` enlève sa liste, puis `a.remove(s)` nettoie les listes des anciens voisins. Le test d'appartenance et la suppression peuvent chacun parcourir une liste entière. Avec $n-1$ listes de longueur au plus $n-1$, le coût peut donc être quadratique en $n$.

**Comptage des triangles.** `triangle2s(s,L)` compte les arêtes entre voisins de $s$. Si $s$ a $d$ voisins, la fonction effectue $\binom{d}{2}$ tests d'appartenance. Chaque test peut examiner jusqu'à $n-1$ éléments, d'où un coût au pire cubique en $n$.

`nbTriangles(L)` somme sur les sommets supprimés un à un : chaque triangle $\{u,v,w\}$ n'est compté qu'au passage du plus grand des trois sommets.

**Monte-Carlo.** Estimer $P(A)$ par la fréquence empirique sur $N$ tirages indépendants : l'écart-type de cette fréquence vaut $\sqrt{P(A)(1-P(A))/N}$, soit environ $0{,}011$ pour $N=1000$ et $P(A)\approx 0{,}85$ comme en Q19.

## Partie 3 — Inégalité de Harris

Cette partie démontre l'inégalité de **Harris** : deux fonctions croissantes (au sens $k$-croissant) de variables indépendantes sont positivement corrélées. Le sujet admet le théorème de transfert d'ordre $k$. Ainsi, si $Y_k=f(X_1,\dots,X_k)$, alors $E(Y_k)=\sum_{(x_1,\dots,x_k)}f(x_1,\dots,x_k)P(X_1=x_1,\dots,X_k=x_k)$. Ce résultat s'applique également à la fonction des $k$ premières variables obtenue en fixant la dernière à $x$. L'indépendance sert en Q10a à factoriser la probabilité conjointe.

### Q9
> [!INDICATION]
> Pour $(x,y)$ fixés, discuter selon le signe de $x-y$ : croissance de $f$ et de $g$.

> [!INDICATION]
> Développer le produit, puis moyenner sur $x$ à $y$ fixé avec les poids $P(X=x)$. Recommencer sur $y$ avec les poids $P(X=y)$.

#### Solution
a) Si $x\geq y$ : $f(x)\geq f(y)$ et $g(x)\geq g(y)$ ; si $x\leq y$ : $f(x)\leq f(y)$ et $g(x)\leq g(y)$. Dans les deux cas :

$$(f(x)-f(y))(g(x)-g(y))\geq 0$$

b) En développant le produit : $f(x)g(x)+f(y)g(y)\geq g(y)f(x)+f(y)g(x)$. À $y$ fixé, on multiplie par $P(X=x)\geq 0$ et on somme sur $x\in X(\Omega)$. Comme $\sum_{x\in X(\Omega)}P(X=x)=1$, le théorème de transfert donne

$$E(f(X)g(X))+f(y)g(y)\geq g(y)E(f(X))+f(y)E(g(X))$$

c) On pondère par $P(X=y)$ et on somme sur $y\in X(\Omega)$ : à gauche $2E(f(X)g(X))$, à droite $2E(f(X))E(g(X))$. D'où :

$$\boxed{E(f(X)g(X))\geq E(f(X))\,E(g(X))}$$

$(H_1)$ est vraie.

> [!METHODE]
> « Double espérance » : prouver une inégalité ponctuelle en $(x,y)$, moyenner une première fois en $x$, puis une seconde fois en $y$.

### Q10
> [!INDICATION]
> Transfert d'ordre $k+1$ sur $fg$, regrouper selon la valeur $x$ de $X_{k+1}$, utiliser l'indépendance pour faire apparaître un transfert d'ordre $k$.

> [!INDICATION]
> Pour b) : à $x$ fixé, les fonctions partielles sont $k$-croissantes, appliquer $(H_k)$. Pour c) : la $(k+1)$-croissance dans la dernière coordonnée passe à l'espérance. Pour d) : appliquer $(H_1)$ à $u(X_{k+1})$ et $v(X_{k+1})$.

#### Solution
a) Posons $U=(X_1,\dots,X_k)$. Pour $z=(x_1,\dots,x_k)$, on note $[U=z]$ l'événement $[X_1=x_1]\cap\dots\cap[X_k=x_k]$.

On applique le théorème de transfert d'ordre $k+1$ à la fonction $fg$. Par indépendance mutuelle des $k+1$ variables, la probabilité de $[U=z]\cap[X_{k+1}=x]$ est le produit $P(U=z)\,P(X_{k+1}=x)$. En regroupant les termes selon la dernière coordonnée $x$, on obtient

$$E(Y_{k+1}Z_{k+1})=\sum_{x\in X_{k+1}(\Omega)}P(X_{k+1}=x)\sum_{z\in X_1(\Omega)\times\dots\times X_k(\Omega)} f(z,x)g(z,x)P(U=z).$$

À $x$ fixé, le théorème de transfert d'ordre $k$, appliqué à la fonction $z\mapsto f(z,x)g(z,x)$, identifie la somme intérieure à l'espérance du produit. Ainsi,

$$E(Y_{k+1}Z_{k+1})=\sum_{x\in X_{k+1}(\Omega)}E\!\left(f(X_1,\dots,X_k,x)g(X_1,\dots,X_k,x)\right)P(X_{k+1}=x)$$

b) Pour $x$ fixé, les fonctions $z\mapsto f(z,x)$ et $z\mapsto g(z,x)$ sont $k$-croissantes. On applique donc $(H_k)$ aux variables indépendantes $X_1,\dots,X_k$. Il vient

$$E\!\left(f(X_1,\dots,X_k,x)g(X_1,\dots,X_k,x)\right)\geq E\!\left(f(X_1,\dots,X_k,x)\right)E\!\left(g(X_1,\dots,X_k,x)\right)$$

c) $u(x)=E(f(X_1,\dots,X_k,x))$, $v(x)=E(g(X_1,\dots,X_k,x))$.

Si $x\leq x'$, alors $f(x_1,\dots,x_k,x)\leq f(x_1,\dots,x_k,x')$ pour tout $(x_1,\dots,x_k)$ (croissance en la dernière coordonnée), donc $u(x)\leq u(x')$ par croissance de l'espérance. Le même raisonnement vaut pour $v$ : les deux fonctions sont croissantes sur $X_{k+1}(\Omega)$.

D'après a) et b), puisque $P(X_{k+1}=x)\geq 0$, on a $E(Y_{k+1}Z_{k+1})\geq\sum_{x\in X_{k+1}(\Omega)}u(x)v(x)P(X_{k+1}=x)$. Le théorème de transfert, appliqué à $X_{k+1}$, reconnaît dans cette somme l'espérance de $u(X_{k+1})v(X_{k+1})$ :

$$E(Y_{k+1}Z_{k+1})\geq E(u(X_{k+1})v(X_{k+1}))$$

d) Par $(H_1)$ appliqué à $u,v$ croissantes et $X_{k+1}$ :

$$E(u(X_{k+1})v(X_{k+1}))\geq E(u(X_{k+1}))E(v(X_{k+1}))$$

$$E(u(X_{k+1}))E(v(X_{k+1}))=E(Y_{k+1})E(Z_{k+1})$$

(dernier membre obtenu en regroupant comme en a)). Donc $(H_{k+1})$ est vraie ; par récurrence depuis $(H_1)$, $(H_k)$ est vraie pour tout $k\geq 1$.

e) Dans les espérances, $f$ et $g$ désignent leurs valeurs en $(X_1,\ldots,X_k)$.

Si $f,g$ sont $k$-décroissantes, $-f,-g$ sont $k$-croissantes donc $E(fg)=E((-f)(-g))\geq E(-f)E(-g)=E(f)E(g)$ : **$(H_k)$ reste vraie**.

Si $f$ est $k$-croissante et $g$ $k$-décroissante, Harris appliqué à $f$ et $-g$ donne $E(-fg)\geq E(f)E(-g)$, soit :

$$E(fg)\leq E(f)E(g)$$

l'inégalité est **renversée**.

> [!PIEGE]
> Distinguer les variables que l'on fait varier. À $x$ fixé, les fonctions $z\mapsto f(z,x)$ et $z\mapsto g(z,x)$ sont $k$-croissantes en $z$. Après la prise d'espérance, $u$ et $v$ sont croissantes en $x$.

#### Compléments de cours — Partie 3 (inégalité de Harris)

**Énoncé.** Si $X_1,\dots,X_k$ sont des variables aléatoires finies **indépendantes** et $f,g$ des fonctions $k$-croissantes sur $X_1(\Omega)\times\cdots\times X_k(\Omega)$, alors, en posant $X=(X_1,\dots,X_k)$, $E(f(X)g(X))\geq E(f(X))E(g(X))$. Intuition : deux fonctions qui « montent ensemble » sont positivement corrélées.

**Variantes (Q10e).** Deux fonctions $k$-décroissantes : même inégalité $\geq$ (appliquer Harris à $-f,-g$). Une $k$-croissante et une $k$-décroissante : inégalité renversée $\leq$. La Q13b utilise deux fonctions décroissantes. La Q20d associe une fonction croissante et une fonction décroissante.

**Schéma de preuve.** Dimension 1 (Q9) : inégalité ponctuelle $(f(x)-f(y))(g(x)-g(y))\geq 0$, double moyenne. Dimension $k+1$ : récurrence, conditionnement sur la dernière coordonnée, transfert d'ordre $k+1$ puis d'ordre $k$. Le théorème de transfert est l'outil qui échange « somme sur les valeurs » et « espérance ».

## Partie 4 — Inégalité de Janson et application

Cette partie encadre $P(Z_n=0)$ (probabilité que $G(n,p)$ soit sans triangle) et détermine sa limite pour $p=c/n$.

**Rappel de cours** : $1-x\leq e^{-x}$ pour tout $x\in\mathbb R$ (tangente de l'exponentielle en 0) ; inégalité de Boole $P(\bigcup B_i)\leq\sum P(B_i)$ ; probabilité conditionnelle $P_A(B)=P(A\cap B)/P(A)$, pour $P(A)>0$.

Pour appliquer Harris sous $P_A$, il faudra vérifier l'indépendance sous cette probabilité. Enfin, $\ln(1-x)\sim -x$ en 0.

### Q11
> [!INDICATION]
> Si tous les $T_{u,v}$ valent 0, quelles arêtes reste-t-il ? Combien de triangles ?

> [!INDICATION]
> Croissance de $P$, puis indépendance des $\binom{n}{2}$ variables pour calculer la probabilité de l'intersection.

#### Solution
Si tous les $T_{u,v}$ valent 0, le graphe n'a aucune arête, donc aucun triangle :

$$\bigcap_{0\leq u<v\leq n-1}[T_{u,v}=0]\subset[Z_n=0]$$

D'où, par croissance de $P$ puis indépendance des $\binom{n}{2}$ variables $T_{u,v}$, qui vérifient $P(T_{u,v}=0)=1-p>0$ :

$$\boxed{P(Z_n=0)\geq(1-p)^{\binom{n}{2}}>0}$$

### Q12
> [!INDICATION]
> Pour une variable à valeurs dans $\{0,1\}$, $1-Y$ est l'indicatrice de $[Y=0]$.

> [!INDICATION]
> $Z_{n,i}=0$ équivaut à « tous les $Y_k$, $k\leq i$, valent 0 » ; écrire l'indicatrice de cet événement comme un produit.

#### Solution
Comme $Y_i$ ne prend que les valeurs 0 et 1, la variable $1-Y_i$ vaut 1 si $Y_i=0$ et 0 sinon : c'est l'indicatrice de $[Y_i=0]$. Son espérance est la probabilité de cet événement, donc $P(Y_i=0)=E(1-Y_i)$.

Comme $Z_{n,i}$ est la somme des $i$ premières indicatrices, qui sont positives, il est nul exactement quand elles sont toutes nulles. Le produit $\prod_{k=1}^i(1-Y_k)$ est donc l'indicatrice de $[Z_{n,i}=0]$. Ainsi,

$$P(Z_{n,i}=0)=E\!\left(\prod_{k=1}^{i}(1-Y_k)\right)$$

### Q13
> [!INDICATION]
> $m=\binom{n}{2}$ est le nombre de variables $T_{u,v}$ ; écrire $Y_k$ comme fonction de ces $m$ variables et vérifier la monotonie coordonnée par coordonnée sur $\{0,1\}^m$.

> [!INDICATION]
> Pour b) : appliquer Harris (Q10e, cas deux fonctions décroissantes) à $1-Y_i$ et au produit des $(1-Y_k)$, puis itérer.

#### Solution
a) Pour $t_k=\{u,v,w\}$ avec $u<v<w$, $Y_k=T_{u,v}T_{v,w}T_{u,w}$ s'exprime comme une fonction des variables d'arête, de $\{0,1\}^m$ dans $\{0,1\}$, où $m=\binom{n}{2}$.

Elle est constante en toute coordonnée extérieure au triangle. Pour chacune de ses trois arêtes, la fonction partielle est de la forme $t\mapsto at$, où $a$ est le produit des deux autres facteurs, donc $a\geq 0$. Ainsi $Y_k$ est $m$-croissante.

Par conséquent $1-Y_k$ est $m$-décroissante, et $\prod_{k=1}^{i-1}(1-Y_k)$ est $m$-décroissante (produit de fonctions $m$-décroissantes à valeurs dans $[0,1]$).

b) Les $T_{u,v}$ étant indépendantes, Harris (Q10e, deux fonctions $m$-décroissantes) donne :

$$P(Z_{n,i}=0)=E\!\left[(1-Y_i)\prod_{k=1}^{i-1}(1-Y_k)\right]\geq E(1-Y_i)E\!\left(\prod_{k=1}^{i-1}(1-Y_k)\right)$$

$$E(1-Y_i)E\!\left(\prod_{k=1}^{i-1}(1-Y_k)\right)=P(Y_i=0)P(Z_{n,i-1}=0)$$

Comme $Z_{n,1}=Y_1$, on peut itérer cette inégalité jusqu'à $i=r$. Avec $P(Y_k=0)=1-p^3$, on obtient

$$\boxed{P(Z_n=0)\geq\prod_{k=1}^{r}P(Y_k=0)=(1-p^3)^{\binom{n}{3}}}$$

> [!METHODE]
> L'inégalité de **Harris** donne la minoration par le produit des probabilités. Les indicatrices des événements $[Y_k=0]$ sont toutes décroissantes en chacune des variables d'arête.

### Q14
> [!INDICATION]
> Récurrence sur $k$ ; au rang $k+1$, écrire $\bigcup_{i=1}^{k+1}B_i=\left(\bigcup_{i=1}^{k}B_i\right)\cup B_{k+1}$ et utiliser $P(A\cup B)\leq P(A)+P(B)$.

#### Solution
Initialisation ($k=2$) : $P(B_1\cup B_2)=P(B_1)+P(B_2)-P(B_1\cap B_2)\leq P(B_1)+P(B_2)$.

Hérédité : supposons l'inégalité vraie au rang $k\geq 2$ et soit $B_1,\dots,B_{k+1}$ des événements. Le cas de deux événements, appliqué à $\bigcup_{i=1}^{k}B_i$ et à $B_{k+1}$, donne :

$$P\!\left(\bigcup_{i=1}^{k+1}B_i\right)\leq P\!\left(\bigcup_{i=1}^{k}B_i\right)+P(B_{k+1})$$

puis l'hypothèse de récurrence :

$$P\!\left(\bigcup_{i=1}^{k+1}B_i\right)\leq\sum_{i=1}^{k+1}P(B_i)$$

ce qui conclut la récurrence.

### Q15
> [!INDICATION]
> Tout exprimer avec $P(A\cap B\cap C)$, $P(B\cap C)$ et $P(C)$ ; conclure par l'inclusion $B\cap C\subset C$.

#### Solution
Les trois probabilités conditionnelles sont bien définies, car $P(C)\geq P(A\cap C)>0$. Par définition :

$$P_{B\cap C}(A)=\frac{P(A\cap B\cap C)}{P(B\cap C)}$$

Dans le produit, les facteurs $P(A\cap C)$ se simplifient :

$$P_C(A)P_{A\cap C}(B)=\frac{P(A\cap B\cap C)}{P(C)}$$

Comme $B\cap C\subset C$, on a $0<P(B\cap C)\leq P(C)$. Le numérateur commun étant positif ou nul, on en déduit :

$$\boxed{P_{B\cap C}(A)\geq P_C(A)P_{A\cap C}(B)}$$

### Q16
> [!INDICATION]
> Pour l'indépendance de $A_i$ et $C_i$ : comparer les arêtes de $t_i$ et celles des $t_j$, $j\in J_i$ (au plus un sommet commun, donc aucune arête commune).

> [!INDICATION]
> Appliquer Q15 à $A_i^c$, $B_i$, $C_i$ ; puis Boole sous $P_{A_i^c\cap C_i}$ à $B_i^c=\bigcup_{j\in I_i}A_j^c$ ; utiliser (1) ; conclure avec $1-x\leq e^{-x}$.

#### Solution
Rappel : $A_i=[Y_i=0]$, $B_i=\bigcap_{j\in I_i}A_j$, $C_i=\bigcap_{j\in J_i}A_j$, $B_i\cap C_i=\bigcap_{j=1}^{i-1}A_j$.

Le complémentaire $\overline{A_i}$ du sujet est noté $A_i^c=[Y_i=1]$.

a) $A_i$ ne dépend que des variables $T$ des trois arêtes de $t_i$. Chaque $t_j$ ($j\in J_i$) partage au plus un sommet avec $t_i$, donc aucune arête.

Ainsi $C_i$ ne dépend que de variables $T$ distinctes de celles de $t_i$. Les $T_{u,v}$ étant mutuellement indépendantes, le lemme des coalitions montre que $A_i$ et $C_i$ sont indépendants.

Il en va de même de $A_i^c$ et $C_i$, donc $P_{C_i}(A_i^c)=P(A_i^c)$. Q15 appliquée à $(A_i^c,B_i,C_i)$ donne alors

$$P_{B_i\cap C_i}(A_i^c)\geq P(A_i^c)\,P_{A_i^c\cap C_i}(B_i)$$

b) On applique l'inégalité de Boole à $B_i^c=\bigcup_{j\in I_i}A_j^c$ sous $P_{A_i^c\cap C_i}$. Par passage au complémentaire, on obtient $P_{A_i^c\cap C_i}(B_i)\geq 1-\sum_{j\in I_i}P_{A_i^c\cap C_i}(A_j^c)$.

Si $I_i$ est vide ou réduit à un élément, on a directement l'égalité.

c) Avec (1) : $P_{A_i^c\cap C_i}(A_j^c)\leq P_{A_i^c}(A_j^c)$, on minore le membre de droite de b). On reporte cette borne dans a), puis on passe au complémentaire de $A_i$. Il vient

$$P_{B_i\cap C_i}(A_i)\leq 1-P(A_i^c)\left(1-\sum_{j\in I_i}P_{A_i^c}(A_j^c)\right)$$

$$1-P(A_i^c)\left(1-\sum_{j\in I_i}P_{A_i^c}(A_j^c)\right)=P(A_i)+\sum_{j\in I_i}P(A_i^c\cap A_j^c)$$

d) Par convexité, la courbe de l'exponentielle est au-dessus de sa tangente en $0$. En $-x$, on obtient $1-x\leq e^{-x}$ pour tout réel $x$. Appliquons cette inégalité à $x=P(A_i^c)-\sum_{j\in I_i}P(A_i^c\cap A_j^c)$ dans la borne de c). On trouve

$$\boxed{P_{B_i\cap C_i}(A_i)\leq\exp\!\left(-P(A_i^c)+\sum_{j\in I_i}P(A_i^c\cap A_j^c)\right)}$$

> [!PIEGE]
> La chaîne travaille avec les **complémentaires** $A_i^c=[Y_i=1]$ : c'est $P(A_i^c)=P(Y_i=1)$ qui fera apparaître $E(Z_n)$ en Q17b, et $P(A_i^c\cap A_j^c)=E(Y_iY_j)$ qui fera apparaître $\Delta_n$.

### Q17
> [!INDICATION]
> Formule des probabilités composées avec $B_i\cap C_i=\bigcap_{j=1}^{i-1}A_j$ ; télescopage du produit.

> [!INDICATION]
> Majorer chaque facteur conditionnel par Q16d, et $P(A_1)$ par $e^{-P(A_1^c)}$ ; compter combien de fois chaque paire $\{i,j\}$ avec $i\equiv j$ apparaît dans la double somme.

#### Solution
a) Comme les $Y_i$ sont positifs ou nuls, $[Z_n=0]=\bigcap_{i=1}^r A_i$. Pour $i\geq 2$, les événements précédents ont pour intersection $B_i\cap C_i=\bigcap_{j=1}^{i-1}A_j$. La formule des probabilités composées donne donc

$$P(Z_n=0)=P(A_1)\prod_{i=2}^{r}P_{B_i\cap C_i}(A_i)$$

b) Pour $i\geq 2$, on majore les facteurs conditionnels par Q16d. Pour le premier facteur, $P(A_1)=1-P(A_1^c)\leq e^{-P(A_1^c)}$. En multipliant ces bornes, avec $A_i^c=[Y_i=1]$, on obtient

$$P(Z_n=0)\leq\exp\!\left(-\sum_{i=1}^{r}P(Y_i=1)+\sum_{i=2}^{r}\sum_{j\in I_i}P(Y_i=1,Y_j=1)\right)$$

La première somme vaut $E(Z_n)$ par Q2c. La double somme parcourt chaque paire non ordonnée $\{i,j\}$, $i\equiv j$, une fois puisque $j<i$.

Comme $P(Y_i=1,Y_j=1)=E(Y_iY_j)$, elle vaut $\Delta_n/2$, car $\mathcal E$ contient à la fois $(i,j)$ et $(j,i)$. Donc :

$$\boxed{P(Z_n=0)\leq\exp\!\left(-E(Z_n)+\frac{\Delta_n}{2}\right)}$$

c) Avec $E(Z_n)=\binom{n}{3}p^3$, $\Delta_n=a_np^5$ et Q13b :

$$\boxed{(1-p^3)^{\binom{n}{3}}\leq P(Z_n=0)\leq\exp\!\left(-\binom{n}{3}p^3+\frac{a_np^5}{2}\right)}$$

### Q18
> [!INDICATION]
> Équivalents usuels : $\binom{n}{3}\sim n^3/6$ et $a_n\sim n^4/2$ ; poser $p=c/n$ dans l'exposant de la majoration.

> [!INDICATION]
> Pour b) : écrire $(1-(c/n)^3)^{\binom{n}{3}}=\exp(\binom{n}{3}\ln(1-(c/n)^3))$ et utiliser $\ln(1-x)\sim -x$. Pour c) : gendarmes entre la minoration et la majoration de Q17c.

#### Solution
a) $\binom{n}{3}/n^3\to 1/6$, $a_n/n^5\to 0$, donc :

$$\lim_{n\to+\infty}\left[-\binom{n}{3}\frac{c^3}{n^3}+\frac{a_nc^5}{2n^5}\right]=-\frac{c^3}{6}$$

b) Comme $c^3/n^3\to 0$ et $\ln(1-x)\sim -x$ au voisinage de $0$, on a $\ln(1-c^3/n^3)\sim -c^3/n^3$. Avec $\binom{n}{3}\sim n^3/6$, il vient par produit :

$$\binom{n}{3}\ln\left(1-\frac{c^3}{n^3}\right)\underset{+\infty}{\sim}-\frac{c^3}{6}$$

d'où :

$$\lim_{n\to+\infty}\binom{n}{3}\ln\left(1-\frac{c^3}{n^3}\right)=-\frac{c^3}{6}$$

c) Pour $p=c/n$ avec $n>c$, la borne inférieure de Q17c s'écrit $\exp\!\left(\binom{n}{3}\ln(1-c^3/n^3)\right)$. Par continuité de l'exponentielle, elle tend vers $e^{-c^3/6}$ d'après b), tout comme la borne supérieure d'après a). Le théorème des gendarmes donne

$$\boxed{\lim_{n\to+\infty}P(Z_n=0)=e^{-c^3/6}}$$

> [!METHODE]
> Pour $p=c/n$, le nombre moyen de triangles tend vers $\lambda=c^3/6$. On retrouve en $0$ la probabilité $e^{-\lambda}$ d'une loi de Poisson de paramètre $\lambda$. Ce seul calcul ne démontre pas la convergence en loi de $Z_n$.

### Q19
> [!INDICATION]
> Quelle valeur de $c$ correspond à $p=1/100$ ? Appliquer l'approximation de l'énoncé à la limite de Q18c.

> [!INDICATION]
> Pour apprécier l'écart, estimer l'écart-type de la fréquence sur les 1000 tirages à l'aide de la Q8.

#### Solution
`fonctionMystere(100)` estime $P(Z_{100}=0)$ pour $p=1/100$ ($c=1$). La limite théorique vaut $e^{-1/6}\approx 0{,}8465$. L'approximation proposée en $x=1/6$ donne

$$1-\frac16+\frac1{72}\approx 0{,}8472.$$

Avec $q=P(Z_{100}=0)$ estimé à environ $0{,}85$, l'écart-type de la fréquence est estimé à $\sqrt{0{,}85\times0{,}15/1000}\approx 0{,}011$. L'écart entre $0{,}849$ et la limite est d'environ $0{,}0025$, bien inférieur à cet ordre de grandeur. **C'est cohérent.**

### Q20
> [!INDICATION]
> Pour a), distinguer selon qu'un des $x_i$ pour $i\in I$ est nul ou qu'ils valent tous $1$. Quelles coordonnées l'événement $A$ impose-t-il ?

> [!INDICATION]
> Pour c), écrire $A_i^c$ à l'aide des trois variables d'arête du triangle, puis identifier l'indicatrice de $A_j^c\cap C_i$. Pour d), repérer le sens de variation de chacun des deux facteurs avant d'appliquer Harris sous $P_{A_i^c}$.

#### Solution
a) Pour $x=(x_1,\dots,x_m)\in\{0,1\}^m$, posons $D_x=\bigcap_{\ell=1}^m[X_\ell=x_\ell]$. Comme les $X_\ell$ valent 0 ou 1, on a $A=\bigcap_{\ell\in I}[X_\ell=1]$, avec $P(A)>0$ comme admis dans le sujet.

Si $x_i=0$ pour un $i\in I$, $D_x\cap A=\varnothing$ donc $P_A(D_x)=0$.

Sinon $D_x\cap A=\bigcap_{i\in J}[X_i=x_i]\cap A$, et $P(D_x\cap A)=P(A)\prod_{i\in J}P(X_i=x_i)$ par indépendance, d'où $P_A(D_x)=\prod_{i\in J}P(X_i=x_i)$.

b) Pour $\ell\in I$, on a $A\subset[X_\ell=1]$, donc $P_A(X_\ell=1)=1$ et $P_A(X_\ell=0)=0$.

Pour $\ell\in J$, $X_\ell$ est indépendante de $A$, qui ne dépend que des variables d'indice dans $I$ (lemme des coalitions), donc $P_A(X_\ell=x_\ell)=P(X_\ell=x_\ell)$.

Dans les deux cas de a), on a donc

$$P_A(D_x)=\prod_{\ell=1}^m P_A(X_\ell=x_\ell).$$

C'est l'indépendance des $X_1,\ldots,X_m$ sous $P_A$.

c) Pour $t_i=\{u,v,w\}$ avec $u<v<w$, on a

$$A_i^c=[T_{u,v}=1]\cap[T_{u,w}=1]\cap[T_{v,w}=1].$$

D'après b), les $m=\binom{n}{2}$ variables d'arête restent donc indépendantes sous $P_{A_i^c}$.

Pour $1\leq j<i$, $Y_j$ est l'indicatrice de $A_j^c$ et $\prod_{k\in J_i}(1-Y_k)$ celle de $C_i$. Leur produit est l'indicatrice de $A_j^c\cap C_i$.

En conditionnant par $C_i$ sous $P_{A_i^c}$, on obtient

$$P_{A_i^c\cap C_i}(A_j^c)=\frac{P_{A_i^c}(A_j^c\cap C_i)}{P_{A_i^c}(C_i)}.$$

Le dénominateur vaut $P(C_i)>0$ par Q16a et Q11. L'espérance de l'indicatrice donne alors

$$P_{A_i^c\cap C_i}(A_j^c)=\frac{E_{A_i^c}\!\left[Y_j\prod_{k\in J_i}(1-Y_k)\right]}{P_{A_i^c}(C_i)}$$

d) Sous $P_{A_i^c}$, $Y_j$ est $m$-croissante et $\prod_{k\in J_i}(1-Y_k)$ est $m$-décroissante, donc par Harris (Q10e, sens renversé) :

$$E_{A_i^c}\!\left[Y_j\prod_{k\in J_i}(1-Y_k)\right]\leq P_{A_i^c}(A_j^c)\,P_{A_i^c}(C_i)$$

d'où $P_{A_i^c\cap C_i}(A_j^c)\leq P_{A_i^c}(A_j^c)$ : c'est l'inégalité (1) de Q16c.

> [!PIEGE]
> C'est $[Y_i=1]$ (et non $[Y_i=0]$) qui s'écrit comme intersection d'événements $[T_{u,v}=1]$, forme exigée par Q20a ; c'est pourquoi toute la chaîne de Q16 travaille avec les complémentaires $A_i^c$.

#### Compléments de cours — Partie 4 (Janson, conditionnement, gendarmes)

**Inégalité de Janson (résultat).** Pour $Z_n=\sum Y_k$ somme d'indicatrices de triangles de $G(n,p)$ :

$$(1-p^3)^{\binom{n}{3}}\leq P(Z_n=0)\leq\exp\!\left(-\binom{n}{3}p^3+\frac{a_np^5}{2}\right)$$

La minoration vient de Harris (Q13) ; la majoration de la chaîne conditionnelle Q15–Q17 : $P(Z_n=0)=P(A_1)\prod_{i=2}^rP_{B_i\cap C_i}(A_i)$, chaque facteur conditionnel étant majoré via Boole, la corrélation (1) et $1-x\leq e^{-x}$.

**Conditionnement et indépendance (Q20).** Si $X_1,\dots,X_m$ sont des Bernoulli indépendantes et si $A=\bigcap_{i\in I}[X_i=1]$ est de probabilité strictement positive, les variables restent indépendantes sous $P_A$.

Pour $i\in I$, on a alors $P_A(X_i=1)=1$. Comme $A_i^c=[Y_i=1]$ est de cette forme, on peut appliquer Harris sous $P_{A_i^c}$ en Q20d.

**Absence de triangles (Q18–Q19).** Pour $p=c/n$ : $E(Z_n)=\binom{n}{3}(c/n)^3\to c^3/6$ et $\Delta_n/2=a_n(c/n)^5/2\to 0$, donc la majoration tend vers $e^{-c^3/6}$. La minoration $(1-c^3/n^3)^{\binom{n}{3}}$ a la même limite, d'où $P(Z_n=0)\to e^{-c^3/6}$ par encadrement.

Numériquement, $e^{-1/6}\approx 0{,}8465$ (et $1-\frac16+\frac{1}{72}\approx 0{,}8472$), cohérent avec la fréquence observée $0{,}849$ et son écart-type estimé à $0{,}011$.

## Bilan

**Méthodes à retenir** :

- **Somme d'indicatrices** (Q2–Q3) : $Z_n=\sum Y_k$, linéarité de l'espérance, variance par double somme de covariances ; hors diagonale, seules les paires de triangles partageant une arête contribuent ($E(Y_iY_j)=p^5$ via $T^2=T$), dénombrées par bijection (Q5). Résultat : $V(Z_n)=\binom{n}{3}(p^3-p^6)+\frac{n(n-1)(n-2)(n-3)}{2}(p^5-p^6)$.
- **Python sur listes d'adjacence** (Q6–Q8) : test d'arête `b in L[a]` ; comptage par paires de voisins avec `range(i+1, len(adj))` ; suppression successive du dernier sommet (`supprimeDer`) pour compter chaque triangle une fois ; Monte-Carlo : fréquence empirique sur 1000 tirages, d'écart-type $\sqrt{q(1-q)/1000}$ pour $q=P(Z_n=0)$.
- **Harris** (Q9–Q10, Q13, Q20) : $E(fg)\geq E(f)E(g)$ pour $f,g$ croissantes de variables indépendantes (preuve : double moyenne en dimension 1, récurrence par conditionnement). Décroissantes × décroissantes : $\geq$ ; croissante × décroissante : $\leq$. Valable aussi sous une probabilité conditionnelle $P_A$ où $A=\bigcap_{i\in I}[X_i=1]$ est de probabilité positive (les variables restent indépendantes).
- **Janson** (Q11–Q17) : Boole + Q15 + (1) + $1-x\leq e^{-x}$ donnent $P(Z_n=0)\leq\exp(-E(Z_n)+\Delta_n/2)$ ; la minoration $(1-p^3)^{\binom{n}{3}}$ vient de Harris. La corrélation (1) se prouve en Q20 par indépendance sous $P_{A_i^c}$ + Harris.
- **Limite** (Q18–Q19) : pour $p=c/n$, $P(Z_n=0)\to e^{-c^3/6}$ (gendarmes, $\ln(1-x)\sim-x$, $a_n\sim n^4/2$) ; cohérent avec `fonctionMystere(100)` qui a renvoyé $0{,}849$ dans l'exemple du sujet.

**Prérequis à revoir** : Bernoulli et indépendance, espérance/variance/covariance, probabilité conditionnelle, inégalité de Boole, fonctions croissantes de plusieurs variables et théorème de transfert, équivalents usuels ($\ln(1-x)\sim -x$), listes Python.

**Questions classiques transposables** : Q2c (espérance d'une somme d'indicatrices), Q3–Q4 (variance avec dépendance locale), Q5 (dénombrement par bijection), Q7 (compter en supprimant le dernier sommet), Q9–Q10 (preuve type de Harris), Q13 (Harris sur des événements décroissants), Q16–Q17 (chaîne conditionnelle de Janson), Q18 (limite de la probabilité d'absence de triangle pour $p=c/n$), Q20 (indépendance après fixation de certaines coordonnées).

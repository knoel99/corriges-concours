# BCE ECG — Maths appliquées (ESSEC-HEC) 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Maths appliquées de la BCE, filière ECG (voie ESSEC-HEC), session 2024 (code sujet 288, 7 pages, **20 questions**). Cadre : un espace probabilisé $(\Omega,\mathcal A,P)$, un entier $n\geq 3$, un réel $p\in\,]0,1[$, et le **graphe aléatoire de Erdős–Rényi** $G(n,p)$ : sommets $\llbracket 0,n-1\rrbracket$, arête $\{u,v\}$ présente si et seulement si $T_{u,v}=1$ ($u<v$), les $T_{u,v}$ étant des Bernoulli$(p)$ indépendantes.

**Découpage et notions mobilisées** — quatre parties :

- **Partie I — Nombre aléatoire de triangles (Q1–Q5)** : $Z_n$ = nombre de triangles de $G(n,p)$. Dénombrement ($r=\binom{n}{3}$), espérance, puis **variance exacte** par décomposition en covariances : seules les paires de triangles partageant une arête contribuent. Notions : variables de Bernoulli, indépendance, espérance, variance, covariance, linéarité.
- **Partie 2 — Étude informatique (Q6–Q8)** : listes d'adjacence en Python — suppression du dernier sommet, comptage des triangles par paires de voisins, puis **simulation de Monte-Carlo** de $P(Z_n=0)$ pour $p=1/n$. Notions : listes Python, boucles imbriquées, fréquence empirique.
- **Partie 3 — Inégalité de Harris (Q9–Q10)** : corrélation positive $E(Y_kZ_k)\geq E(Y_k)E(Z_k)$ pour deux fonctions $k$-croissantes de variables indépendantes. Preuve en $k=1$ par double espérance, puis **récurrence** par conditionnement sur la dernière variable. Notions : fonctions croissantes de plusieurs variables, théorème de transfert, espérance itérée.
- **Partie 4 — Inégalité de Janson (Q11–Q20)** : encadrement de $P(Z_n=0)$, limite $e^{-c^3/6}$ pour $p=c/n$, cohérence avec la simulation, et preuve de la corrélation conditionnelle (1). Notions : probabilité conditionnelle, inégalité de Boole, $1-x\leq e^{-x}$, équivalents ($\ln(1-x)\sim -x$), théorème des gendarmes.

**Difficulté et gestion du temps** : sujet long mais très guidé ; les questions courtes (Q1, Q2b, Q5, Q11, Q12, Q14, Q18, Q19) rapportent vite. Les questions charnières à soigner : Q3–Q4 (variance), Q7 (fonction Python), Q9–Q10 (Harris, cœur du sujet), Q16–Q17 (Janson), Q20 (preuve de (1)). Questions d'informatique abordables directement (Q6–Q8). Prévoir de garder 20–30 minutes pour la relecture des formules encadrées.

**Questions abordables à ne pas laisser passer** : Q1, Q2, Q5, Q11, Q12, Q14, Q18, Q19 (calculs directs) ; Q6–Q8 si vous êtes à l'aise en Python.

**Limite de la source** : extraction texte où les coefficients binomiaux et certains exposants « c » ont été aplatis (Q3a, Q16–Q18) ; les formules du corrigé sont celles déductibles du texte et des résultats annoncés (Q17b, Q17c, Q18). La figure de l'exemple $n=5$ est illustrative ($Z_5=3$ est donné dans le texte).

## Partie I — Nombre aléatoire de triangles

Cette partie met en place le modèle $G(n,p)$ et calcule les deux premiers moments de $Z_n$. **Rappel de cours** : si $Y=\mathbf 1_A$ est une indicatrice, $Y$ suit la Bernoulli$(P(A))$, $E(Y)=P(A)$ et $V(Y)=P(A)(1-P(A))$. **Variance d'une somme** : $V(\sum_i Y_i)=\sum_i V(Y_i)+2\sum_{i<j}\operatorname{cov}(Y_i,Y_j)$, ou directement $V(\sum_i Y_i)=\sum_{(i,j)}\operatorname{cov}(Y_i,Y_j)$ par bilinéarité ; deux variables indépendantes ont une covariance nulle.

### Q1
> [!INDICATION]
> $r$ est le nombre de parties à trois éléments d'un ensemble qui en compte $n$.

#### Solution
$\mathcal T$ est l'ensemble des parties à trois éléments de $\llbracket 0,n-1\rrbracket$, qui en compte $n$, donc :

$$\boxed{r=\binom{n}{3}}$$

c'est-à-dire $r=\frac{n(n-1)(n-2)}{6}$.

### Q2
> [!INDICATION]
> Exprimer l'événement « $t_k$ est un triangle » à l'aide des trois variables $T$ des arêtes de $t_k$ ; penser à la convention $T_{v,u}=T_{u,v}$.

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
> Pour compter des objets aléatoires : somme d'indicatrices, puis linéarité de l'espérance — jamais de calcul direct sur $Z_n$.

### Q3
> [!INDICATION]
> Écrire la variance de la somme comme une double somme de covariances (bilinéarité).

> [!INDICATION]
> Pour $(i,j)\in F$ : comparer les ensembles d'arêtes de $t_i$ et $t_j$ ; conclure à l'indépendance, donc à une covariance nulle.

#### Solution
a) Par bilinéarité de la covariance :

$$V(Z_n)=\operatorname{cov}\!\left(\sum_{i=1}^{r}Y_i,\ \sum_{j=1}^{r}Y_j\right)$$

$$V(Z_n)=\sum_{(i,j)\in\llbracket 1,r\rrbracket^2}\operatorname{cov}(Y_i,Y_j)$$

b) Si $(i,j)\in F$, $t_i$ et $t_j$ ont au plus un sommet commun, donc les variables $T$ définissant $Y_i$ et $Y_j$ sont deux à deux distinctes ; par indépendance globale des $T_{u,v}$, $Y_i\perp Y_j$ et $\operatorname{cov}(Y_i,Y_j)=0$. Il reste :

$$V(Z_n)=\sum_{i=1}^{r}V(Y_i)+\sum_{(i,j)\in E}\operatorname{cov}(Y_i,Y_j)$$

c) Pour $(i,j)\in E$, $\operatorname{cov}(Y_i,Y_j)=E(Y_iY_j)-p^6$ et $V(Y_i)=p^3(1-p^3)$. Avec $a_n=\mathrm{Card}(E)$ et $\Delta_n=\sum_{(i,j)\in E}E(Y_iY_j)$ :

$$\boxed{V(Z_n)=r\,p^3(1-p^3)+\Delta_n-a_n p^6}$$

> [!PIEGE]
> Ne pas oublier le terme $-a_n p^6$ : la covariance n'est pas $E(Y_iY_j)$, il faut retrancher $E(Y_i)E(Y_j)=p^6$.

### Q4
> [!INDICATION]
> Si $i\equiv j$, écrire $t_i=\{u,v,w\}$, $t_j=\{u,v,x\}$ et développer $Y_iY_j$ ; utiliser $T^2=T$ pour les variables à valeurs dans $\{0,1\}$.

> [!INDICATION]
> Combien d'arêtes distinctes reste-t-il dans le produit ? Conclure pour $E(Y_iY_j)$, puis réinjecter dans Q3c.

#### Solution
Si $i\equiv j$ : $t_i=\{u,v,w\}$, $t_j=\{u,v,x\}$ avec $u,v,w,x$ distincts, et :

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
> Compter les quadruplets $(\{u,v\},w,y)$ : choisir d'abord la paire non ordonnée, puis $w$ et $y$ ordonnés parmi les sommets restants.

> [!INDICATION]
> Pour $a_n$ : associer à chaque couple $(i,j)\in E$ le quadruplet $(t_i\cap t_j, w, y)$ et vérifier que c'est une bijection.

#### Solution
a) Nombre de quadruplets $(\{u,v\},w,y)$ avec $u,v,w,y$ distincts dans $\llbracket 0,n-1\rrbracket$ : $\binom{n}{2}$ choix de $\{u,v\}$, puis $(n-2)(n-3)$ choix ordonnés de $(w,y)$ :

$$\binom{n}{2}(n-2)(n-3)=\frac{n(n-1)(n-2)(n-3)}{2}$$

b) L'application $(i,j)\in E\mapsto(\{u,v\},w,y)$, où $t_i\cap t_j=\{u,v\}$, $t_i=\{u,v,w\}$, $t_j=\{u,v,y\}$, est bijective, donc :

$$\boxed{a_n=\frac{n(n-1)(n-2)(n-3)}{2}}$$

#### Compléments de cours — Partie I (moments d'une somme d'indicatrices)

**Indicatrices et Bernoulli.** Si $A$ est un événement, $Y=\mathbf 1_A$ suit la loi de Bernoulli$(P(A))$ : $E(Y)=P(A)$, $V(Y)=P(A)(1-P(A))$, et $Y^2=Y$. Un produit d'indicatrices indépendantes est l'indicatrice de l'intersection : $E(Y_iY_j)=P(A_i\cap A_j)=p^{|\text{arêtes distinctes}|}$.

**Variance d'une somme.** $V(\sum_i Y_i)=\sum_{i,j}\operatorname{cov}(Y_i,Y_j)$ ; seules les paires dépendantes contribuent. Ici, $Y_i$ et $Y_j$ dépendent si et seulement si $t_i$ et $t_j$ partagent une arête, c'est-à-dire deux sommets ($i\equiv j$). Le nombre de paires ordonnées telles que $t_i\cap t_j=\{u,v\}$ fixé s'obtient en choisissant $w\neq y$ : d'où $a_n=\binom{n}{2}(n-2)(n-3)$.

**Résultat final.** $V(Z_n)=\binom{n}{3}(p^3-p^6)+\frac{n(n-1)(n-2)(n-3)}{2}(p^5-p^6)$.

## Partie 2 — Étude informatique

Cette partie traduit le comptage des triangles en Python, sur les **listes d'adjacence** : $L[s]$ est la liste des voisins du sommet $s$. **Rappel de cours** : dans un graphe non orienté représenté par listes d'adjacence, $s'\in L[s]$ équivaut à $s\in L[s']$ ; `L.pop()` supprime et renvoie le dernier élément ; `a.remove(s)` supprime la première occurrence de $s$ dans la liste `a`.

### Q6
> [!INDICATION]
> Un triangle contenant $s$ est une paire de voisins de $s$ qui sont reliés entre eux : parcourir les paires $(i,j)$ avec $i<j$ dans `adj`.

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

### Q8
> [!INDICATION]
> Lire la fonction ligne à ligne : que vaut `graphe(n, 1/n)` ? que teste `nbTriangles(L) == 0` ? que renvoie `cpt/1000` ?

#### Solution
`fonctionMystere(n)` effectue 1000 tirages indépendants de $G(n,1/n)$ et renvoie la fréquence empirique `cpt/1000` de l'événement « aucun triangle ». C'est une **estimation de Monte-Carlo de $P(Z_n=0)$ pour $p=\dfrac{1}{n}$** ; l'erreur statistique est de l'ordre de $\sqrt{\frac{P(1-P)}{1000}}$.

#### Compléments de cours — Partie 2 (listes d'adjacence et Monte-Carlo)

**Listes d'adjacence.** Pour un graphe non orienté à $n$ sommets, `L = [liste des voisins de s for s in range(n)]` ; arête $\{a,b\}$ présente ssi `b in L[a]` (et `a in L[b]`). `supprimeDer(L)` retire le sommet `s = len(L)-1` : `L.pop()` enlève sa liste, puis `a.remove(s)` nettoie les listes des anciens voisins. Coût : $O(n+\deg(s))$.

**Comptage des triangles.** `triangle2s(s,L)` compte les arêtes entre voisins de $s$ : complexité $O(\deg(s)^2)$ avec des listes (test d'appartenance linéaire). `nbTriangles(L)` somme sur les sommets supprimés un à un : chaque triangle $\{u,v,w\}$ n'est compté qu'au passage du plus grand des trois sommets.

**Monte-Carlo.** Estimer $P(A)$ par la fréquence empirique sur $N$ tirages indépendants : l'erreur standard vaut $\sqrt{P(A)(1-P(A))/N}$, ici $\approx 0{,}011$ pour $N=1000$ et $P\approx 0{,}85$. C'est l'ordre de grandeur des fluctuations observées en Q19.

## Partie 3 — Inégalité de Harris

Cette partie démontre l'inégalité de **Harris** : deux fonctions croissantes (au sens $k$-croissant) de variables indépendantes sont positivement corrélées. **Rappel de cours** : théorème de transfert d'ordre $k$ : si $Y_k=f(X_1,\dots,X_k)$, alors $E(Y_k)=\sum_{(x_1,\dots,x_k)}f(x_1,\dots,x_k)P(X_1=x_1,\dots,X_k=x_k)$ ; il se réécrit $E(f(X_1,\dots,X_k,x))=\sum_{x_1,\dots,x_k}f(x_1,\dots,x_k,x)P(X_1=x_1,\dots,X_k=x_k)$ pour $x$ fixé, par indépendance.

### Q9
> [!INDICATION]
> Pour $(x,y)$ fixés, discuter selon le signe de $x-y$ : croissance de $f$ et de $g$.

> [!INDICATION]
> Développer le produit, prendre l'espérance en $X=x$ ($y$ fixé), puis moyenner sur $y$ pondéré par $P(X=y)$.

#### Solution
a) Si $x\geq y$ : $f(x)\geq f(y)$ et $g(x)\geq g(y)$ ; si $x\leq y$ : $f(x)\leq f(y)$ et $g(x)\leq g(y)$. Dans les deux cas :

$$(f(x)-f(y))(g(x)-g(y))\geq 0$$

b) En développant et en prenant l'espérance pour $X=x$ ($y$ fixé) :

$$E(f(X)g(X))+f(y)g(y)\geq g(y)E(f(X))+f(y)E(g(X))$$

c) On pondère par $P(X=y)$ et on somme sur $y\in X(\Omega)$ : à gauche $2E(f(X)g(X))$, à droite $2E(f(X))E(g(X))$. D'où :

$$\boxed{E(f(X)g(X))\geq E(f(X))\,E(g(X))}$$

$(H_1)$ est vraie.

> [!METHODE]
> « Double espérance » : prouver une inégalité ponctuelle en $(x,y)$, moyenner une première fois en $x$, puis une seconde fois en $y$. C'est le schéma de toutes les preuves de corrélation positive en dimension 1.

### Q10
> [!INDICATION]
> Transfert d'ordre $k+1$ sur $fg$, regrouper selon $x=X_{k+1}$, utiliser l'indépendance pour faire apparaître un transfert d'ordre $k$.

> [!INDICATION]
> Pour b) : à $x$ fixé, les fonctions partielles sont $k$-croissantes, appliquer $(H_k)$. Pour c) : la $(k+1)$-croissance dans la dernière coordonnée passe à l'espérance. Pour d) : appliquer $(H_1)$ à $u(X_{k+1})$ et $v(X_{k+1})$.

#### Solution
a) Par transfert d'ordre $k+1$ puis regroupement selon $x$ (indépendance de $X_{k+1}$ et de $(X_1,\dots,X_k)$) :

$$E(Y_{k+1}Z_{k+1})=\sum_{x\in X_{k+1}(\Omega)}E\!\left(f(X_1,\dots,X_k,x)g(X_1,\dots,X_k,x)\right)P(X_{k+1}=x)$$

b) Pour $x$ fixé, $(x_1,\dots,x_k)\mapsto f(x_1,\dots,x_k,x)$ et $g$ analogue sont $k$-croissantes ; avec $(H_k)$ sur $X_1,\dots,X_k$ indépendantes :

$$E\!\left(f(X_1,\dots,X_k,x)g(X_1,\dots,X_k,x)\right)\geq E\!\left(f(X_1,\dots,X_k,x)\right)E\!\left(g(X_1,\dots,X_k,x)\right)$$

c) $u(x)=E(f(X_1,\dots,X_k,x))$, $v(x)=E(g(X_1,\dots,X_k,x))$. Si $x\leq x'$, alors $f(x_1,\dots,x_k,x)\leq f(x_1,\dots,x_k,x')$ pour tout $(x_1,\dots,x_k)$ (dernière coordonnée), donc $u(x)\leq u(x')$ : $u$ et $v$ sont croissantes. De a) et b) :

$$E(Y_{k+1}Z_{k+1})\geq E(u(X_{k+1})v(X_{k+1}))$$

d) Par $(H_1)$ appliqué à $u,v$ croissantes et $X_{k+1}$ :

$$E(u(X_{k+1})v(X_{k+1}))\geq E(u(X_{k+1}))E(v(X_{k+1}))$$

$$E(u(X_{k+1}))E(v(X_{k+1}))=E(Y_{k+1})E(Z_{k+1})$$

(dernier membre obtenu en regroupant comme en a)). Donc $(H_{k+1})$ est vraie ; par récurrence depuis $(H_1)$, $(H_k)$ est vraie pour tout $k\geq 1$.

e) Si $f,g$ sont $k$-décroissantes, $-f,-g$ sont $k$-croissantes donc $E(fg)=E((-f)(-g))\geq E(-f)E(-g)=E(f)E(g)$ : **$(H_k)$ reste vraie**. Si $f$ est $k$-croissante et $g$ $k$-décroissante, Harris appliqué à $f$ et $-g$ donne $E(-fg)\geq E(f)E(-g)$, soit :

$$E(fg)\leq E(f)E(g)$$

l'inégalité est **renversée**.

> [!PIEGE]
> Dans la récurrence, c'est le conditionnement sur la **dernière** variable qui fait marcher l'hérédité : les fonctions partielles $x\mapsto f(\cdot,x)$ héritent de la $k$-croissance, et les fonctions $u,v$ héritent de la croissance en $x$.

#### Compléments de cours — Partie 3 (inégalité de Harris / FKG)

**Énoncé.** Si $X_1,\dots,X_k$ sont des variables aléatoires finies **indépendantes** et $f,g$ des fonctions $k$-croissantes sur $X_1(\Omega)\times\cdots\times X_k(\Omega)$, alors $E(f(X)g(X))\geq E(f(X))E(g(X))$. Intuition : deux fonctions qui « montent ensemble » sont positivement corrélées.

**Variantes (Q10e).** Deux fonctions $k$-décroissantes : même inégalité $\geq$ (appliquer Harris à $-f,-g$). Une $k$-croissante et une $k$-décroissante : inégalité renversée $\leq$. C'est ce cas « croissant × décroissant » qui servira en Q13b et Q20d.

**Schéma de preuve.** Dimension 1 (Q9) : inégalité ponctuelle $(f(x)-f(y))(g(x)-g(y))\geq 0$, double moyenne. Dimension $k$ : récurrence, conditionnement sur la dernière coordonnée, transfert d'ordre $k$ puis $k+1$. Le théorème de transfert est l'outil qui échange « somme sur les valeurs » et « espérance ».

## Partie 4 — Inégalité de Janson et application

Cette partie encadre $P(Z_n=0)$ (probabilité que $G(n,p)$ soit sans triangle) et en déduit un seuil de apparition des triangles. **Rappel de cours** : $1-x\leq e^{-x}$ pour tout $x\in\mathbb R$ (tangente de l'exponentielle en 0) ; inégalité de Boole $P(\bigcup B_i)\leq\sum P(B_i)$ ; probabilité conditionnelle $P_A(B)=P(A\cap B)/P(A)$, qui vérifie les mêmes propriétés que $P$ (dont Boole et Harris) ; $\ln(1-x)\sim -x$ en 0.

### Q11
> [!INDICATION]
> Si tous les $T_{u,v}$ valent 0, quelles arêtes reste-t-il ? Combien de triangles ?

> [!INDICATION]
> Croissance de $P$, puis indépendance des $\binom{n}{2}$ variables pour calculer la probabilité de l'intersection.

#### Solution
Si tous les $T_{u,v}$ valent 0, le graphe n'a aucune arête, donc aucun triangle :

$$\bigcap_{0\leq u<v\leq n-1}[T_{u,v}=0]\subset[Z_n=0]$$

D'où, par croissance de $P$ et indépendance :

$$\boxed{P(Z_n=0)\geq(1-p)^{\binom{n}{2}}>0}$$

### Q12
> [!INDICATION]
> Pour une variable à valeurs dans $\{0,1\}$, $1-Y$ est l'indicatrice de $[Y=0]$.

> [!INDICATION]
> $Z_{n,i}=0$ équivaut à « tous les $Y_k$, $k\leq i$, valent 0 » ; écrire l'indicatrice de cet événement comme un produit.

#### Solution
Comme $Y_k\in\{0,1\}$, $1-Y_k=\mathbf 1_{[Y_k=0]}$, donc $P(Y_i=0)=E(1-Y_i)$. De même :

$$P(Z_{n,i}=0)=E\!\left(\prod_{k=1}^{i}(1-Y_k)\right)$$

### Q13
> [!INDICATION]
> $m=\binom{n}{2}$ est le nombre de variables $T_{u,v}$ ; écrire $Y_k$ comme fonction de ces $m$ variables et vérifier la monotonie coordonnée par coordonnée sur $\{0,1\}^m$.

> [!INDICATION]
> Pour b) : appliquer Harris (Q10e, cas deux fonctions décroissantes) à $1-Y_i$ et au produit des $(1-Y_k)$, puis itérer.

#### Solution
a) Chaque $Y_k=T_{u,v}T_{v,w}T_{u,w}$ est une fonction des $m$ variables $(T_{u,v})_{u<v}\in\{0,1\}^m$, $m$-croissante (sur $\{0,1\}^m$, chaque coordonnée est croissante). Donc $1-Y_k$ est $m$-décroissante, et $\prod_{k=1}^{i-1}(1-Y_k)$ est $m$-décroissante (produit de fonctions $m$-décroissantes à valeurs dans $[0,1]$).

b) Les $T_{u,v}$ étant indépendantes, Harris (Q10e, deux fonctions $m$-décroissantes) donne :

$$P(Z_{n,i}=0)=E\!\left[(1-Y_i)\prod_{k=1}^{i-1}(1-Y_k)\right]\geq E(1-Y_i)E\!\left(\prod_{k=1}^{i-1}(1-Y_k)\right)$$

$$E(1-Y_i)E\!\left(\prod_{k=1}^{i-1}(1-Y_k)\right)=P(Y_i=0)P(Z_{n,i-1}=0)$$

Par récurrence, avec $P(Y_k=0)=1-p^3$ :

$$\boxed{P(Z_n=0)\geq(1-p^3)^{\binom{n}{3}}}$$

> [!METHODE]
> C'est l'inégalité de **FKG** (Harris) qui donne la minoration « produit des probabilités » : les événements $[Y_k=0]$ sont des événements décroissants, positivement corrélés.

### Q14
> [!INDICATION]
> Récurrence sur $k$ ; au rang $k+1$, écrire $\bigcup_{i=1}^{k+1}B_i=\left(\bigcup_{i=1}^{k}B_i\right)\cup B_{k+1}$ et utiliser $P(A\cup B)\leq P(A)+P(B)$.

#### Solution
Initialisation ($k=2$) : $P(B_1\cup B_2)=P(B_1)+P(B_2)-P(B_1\cap B_2)\leq P(B_1)+P(B_2)$. Hérédité : si le rang $k$ est acquis :

$$P\!\left(\bigcup_{i=1}^{k+1}B_i\right)\leq P\!\left(\bigcup_{i=1}^{k}B_i\right)+P(B_{k+1})$$

$$P\!\left(\bigcup_{i=1}^{k+1}B_i\right)\leq\sum_{i=1}^{k+1}P(B_i)$$

### Q15
> [!INDICATION]
> Tout exprimer avec $P(A\cap B\cap C)$, $P(B\cap C)$ et $P(C)$ ; conclure par l'inclusion $B\cap C\subset C$.

#### Solution
$$P_{B\cap C}(A)=\frac{P(A\cap B\cap C)}{P(B\cap C)}$$

$$P_C(A)P_{A\cap C}(B)=\frac{P(A\cap B\cap C)}{P(C)}$$

Comme $P(B\cap C)\leq P(C)$ :

$$\boxed{P_{B\cap C}(A)\geq P_C(A)P_{A\cap C}(B)}$$

### Q16
> [!INDICATION]
> Pour l'indépendance de $A_i$ et $C_i$ : comparer les arêtes de $t_i$ et celles des $t_j$, $j\in J_i$ (au plus un sommet commun, donc aucune arête commune).

> [!INDICATION]
> Appliquer Q15 à $A_i^c$, $B_i$, $C_i$ ; puis Boole sous $P_{A_i^c\cap C_i}$ à $B_i^c=\bigcup_{j\in I_i}A_j^c$ ; utiliser (1) ; conclure avec $1-x\leq e^{-x}$.

#### Solution
Rappel : $A_i=[Y_i=0]$, $B_i=\bigcap_{j\in I_i}A_j$, $C_i=\bigcap_{j\in J_i}A_j$, $B_i\cap C_i=\bigcap_{j=1}^{i-1}A_j$.

a) $A_i$ ne dépend que des trois arêtes de $t_i$ ; chaque $t_j$ ($j\in J_i$) partage au plus un sommet avec $t_i$, donc aucune arête : $C_i$ ne dépend que de variables $T$ disjointes. Par indépendance des $T_{u,v}$, $A_i\perp C_i$. Q15 appliquée à $(A_i^c,B_i,C_i)$ donne $P_{B_i\cap C_i}(A_i^c)\geq P(A_i^c)P_{A_i^c\cap C_i}(B_i)$.

b) Boole sous $P_{A_i^c\cap C_i}$ : $P_{A_i^c\cap C_i}(B_i)\geq 1-\sum_{j\in I_i}P_{A_i^c\cap C_i}(A_j^c)$.

c) Avec (1) : $P_{A_i^c\cap C_i}(A_j^c)\leq P_{A_i^c}(A_j^c)$, on obtient :

$$P_{B_i\cap C_i}(A_i)\leq 1-P(A_i^c)\left(1-\sum_{j\in I_i}P_{A_i^c}(A_j^c)\right)$$

$$1-P(A_i^c)\left(1-\sum_{j\in I_i}P_{A_i^c}(A_j^c)\right)=P(A_i)+\sum_{j\in I_i}P(A_i^c\cap A_j^c)$$

d) Avec $1-x\leq e^{-x}$ appliqué à $x=P(A_i^c)-\sum_{j\in I_i}P(A_i^c\cap A_j^c)$ :

$$\boxed{P_{B_i\cap C_i}(A_i)\leq\exp\!\left(-P(A_i^c)+\sum_{j\in I_i}P(A_i^c\cap A_j^c)\right)}$$

> [!PIEGE]
> La chaîne travaille avec les **complémentaires** $A_i^c=[Y_i=1]$ : c'est $P(A_i^c)=P(Y_i=1)$ qui fera apparaître $E(Z_n)$ en Q17b, et $P(A_i^c\cap A_j^c)=E(Y_iY_j)$ qui fera apparaître $\Delta_n$.

### Q17
> [!INDICATION]
> Formule des probabilités composées avec $B_i\cap C_i=\bigcap_{j=1}^{i-1}A_j$ ; télescopage du produit.

> [!INDICATION]
> Majorer chaque facteur conditionnel par Q16d, et $P(A_1)$ par $e^{-P(A_1^c)}$ ; compter combien de fois chaque paire $\{i,j\}$ avec $i\equiv j$ apparaît dans la double somme.

#### Solution
a) Par télescopage du produit des probabilités composées :

$$P(Z_n=0)=P(A_1)\prod_{i=2}^{r}P_{B_i\cap C_i}(A_i)$$

b) D'où :

$$P(Z_n=0)\leq\exp\!\left(-\sum_{i=1}^{r}P(Y_i=1)+\sum_{i=2}^{r}\sum_{j\in I_i}P(Y_i=1,Y_j=1)\right)$$

La double somme parcourt chaque paire non ordonnée $\{i,j\}$, $i\equiv j$, une fois : elle vaut $\Delta_n/2$ (car $E$ compte les couples ordonnés). Donc :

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

b) Par $\ln(1-x)\sim -x$ :

$$\binom{n}{3}\ln\left(1-\frac{c^3}{n^3}\right)\underset{+\infty}{\sim}-\frac{c^3}{6}$$

d'où :

$$\lim_{n\to+\infty}\binom{n}{3}\ln\left(1-\frac{c^3}{n^3}\right)=-\frac{c^3}{6}$$

c) Pour $p=c/n$ : minoration $\to e^{-c^3/6}$ (b), majoration $\to e^{-c^3/6}$ (a), donc par gendarmes :

$$\boxed{\lim_{n\to+\infty}P(Z_n=0)=e^{-c^3/6}}$$

> [!METHODE]
> « Seuil » classique : avec $p=c/n$, le nombre moyen de triangles vaut $\binom{n}{3}p^3\to c^3/6$, et $P(Z_n=0)\to e^{-c^3/6}$ — loi limite de Poisson de paramètre $c^3/6$ en $0$.

### Q19
> [!INDICATION]
> Quelle valeur de $c$ correspond à $p=1/100$ ? Comparer $0{,}849$ à $e^{-1/6}$ et à son développement $1-x+x^2/2$.

> [!INDICATION]
> Tenir compte de la fluctuation statistique de l'estimation (1000 tirages) : écart-type $\sqrt{P(1-P)/1000}$.

#### Solution
`fonctionMystere(100)` estime $P(Z_{100}=0)$ pour $p=1/100$ ($c=1$). Limite théorique : $e^{-1/6}\approx 0{,}8465$ ; avec $e^{-x}\approx 1-x+x^2/2$ en $x=1/6$ : $\approx 0{,}8472$. Écart-type de l'estimation : $\sqrt{0{,}85\times0{,}15/1000}\approx 0{,}011$. La valeur $0{,}849$ est à moins d'un écart-type de $e^{-1/6}$ : **cohérent**.

### Q20
> [!INDICATION]
> Pour a) : distinguer selon que $x_i=0$ pour un $i\in I$ ; utiliser l'indépendance pour factoriser $P(E\cap A)$.

> [!INDICATION]
> Pour c) : appliquer a)–b) aux $T_{u,v}$ et à $A_i^c=[Y_i=1]=\bigcap_{e\in t_i}[T_e=1]$, qui est bien une intersection d'événements $[T_e=1]$. Pour d) : Harris sous $P_{A_i^c}$ entre $Y_j$ ($m$-croissante) et $\prod_{k\in J_i}(1-Y_k)$ ($m$-décroissante).

#### Solution
a) Si $x_i=0$ pour un $i\in I$, $E\cap A=\varnothing$ donc $P_A(E)=0$ ; sinon $P(E\cap A)=P(A)\prod_{i\in J}P(X_i=x_i)$ par indépendance, d'où $P_A(E)=\prod_{i\in J}P(X_i=x_i)$.

b) Alors $P_A(\bigcap_i[X_i=x_i])=\prod_{i=1}^m P_A(X_i=x_i)$ : les $X_i$ restent indépendantes sous $P_A$.

c) Avec les $T_{u,v}$ et $A=A_i^c=[Y_i=1]$ (intersection des $[T_e=1]$ sur les 3 arêtes de $t_i$) : sous $P_{A_i^c}$ les $T_{u,v}$ sont indépendantes, et pour $j<i$ :

$$P_{A_i^c\cap C_i}(A_j^c)=\frac{E_{A_i^c}\!\left[Y_j\prod_{k\in J_i}(1-Y_k)\right]}{P_{A_i^c}(C_i)}$$

d) Sous $P_{A_i^c}$, $Y_j$ est $m$-croissante et $\prod_{k\in J_i}(1-Y_k)$ est $m$-décroissante, donc par Harris (Q10e, sens renversé) :

$$E_{A_i^c}\!\left[Y_j\prod_{k\in J_i}(1-Y_k)\right]\leq P_{A_i^c}(A_j^c)\,P_{A_i^c}(C_i)$$

d'où $P_{A_i^c\cap C_i}(A_j^c)\leq P_{A_i^c}(A_j^c)$ : c'est l'inégalité (1) de Q16c.

> [!PIEGE]
> C'est $[Y_i=1]$ (et non $[Y_i=0]$) qui s'écrit comme intersection d'événements $[T_e=1]$, forme exigée par Q20a ; c'est pourquoi toute la chaîne de Q16 travaille avec les complémentaires $A_i^c$.

#### Compléments de cours — Partie 4 (Janson, conditionnement, gendarmes)

**Inégalité de Janson (résultat).** Pour $Z_n=\sum Y_k$ somme d'indicatrices de triangles de $G(n,p)$ :
$$(1-p^3)^{\binom{n}{3}}\leq P(Z_n=0)\leq\exp\!\left(-\binom{n}{3}p^3+\frac{a_np^5}{2}\right)$$
La minoration vient de Harris/FKG (Q13) ; la majoration de la chaîne conditionnelle Q15–Q17 : $P(Z_n=0)=P(A_1)\prod_{i\geq2}P_{B_i\cap C_i}(A_i)$, chaque facteur étant majoré via Boole, la corrélation (1) et $1-x\leq e^{-x}$.

**Conditionnement et indépendance (Q20).** Si $X_1,\dots,X_m$ sont des Bernoulli indépendantes et $A=\bigcap_{i\in I}[X_i=1]$, alors sous $P_A$ les $X_i$ restent indépendantes (les $i\in I$ valent 1 p.s.). Conséquence : Harris et Boole restent valables sous $P_A$. Ici $A_i^c=[Y_i=1]$ est de cette forme, ce qui prouve (1).

**Seuil de triangles (Q18–Q19).** Pour $p=c/n$ : $E(Z_n)=\binom{n}{3}(c/n)^3\to c^3/6$ et $\Delta_n/2=a_n(c/n)^5/2\to 0$, donc $P(Z_n=0)\to e^{-c^3/6}$. Interprétation : limite de Poisson. Numériquement, $e^{-1/6}\approx 0{,}8465$ (et $1-\frac16+\frac{1}{72}\approx 0{,}8472$), cohérent avec la simulation $0{,}849\pm 0{,}011$.

## Bilan

**Méthodes à retenir** :

- **Somme d'indicatrices** (Q2–Q3) : $Z_n=\sum Y_k$, linéarité de l'espérance, variance par double somme de covariances ; seules les paires de triangles partageant une arête contribuent ($E(Y_iY_j)=p^5$ via $T^2=T$), dénombrées par bijection (Q5). Résultat : $V(Z_n)=\binom{n}{3}(p^3-p^6)+\frac{n(n-1)(n-2)(n-3)}{2}(p^5-p^6)$.
- **Python sur listes d'adjacence** (Q6–Q8) : test d'arête `b in L[a]` ; comptage par paires de voisins avec `range(i+1, len(adj))` ; suppression successive du dernier sommet (`supprimeDer`) pour compter chaque triangle une fois ; Monte-Carlo : fréquence empirique sur 1000 tirages, erreur $\approx\sqrt{P(1-P)/1000}$.
- **Harris / FKG** (Q9–Q10, Q13, Q20) : $E(fg)\geq E(f)E(g)$ pour $f,g$ croissantes de variables indépendantes (preuve : double moyenne en dimension 1, récurrence par conditionnement). Décroissantes × décroissantes : $\geq$ ; croissante × décroissante : $\leq$. Valable aussi sous une probabilité conditionnelle $P_A$ où $A=\bigcap[X_i=1]$ (les variables restent indépendantes).
- **Janson** (Q11–Q17) : Boole + Q15 + (1) + $1-x\leq e^{-x}$ donnent $P(Z_n=0)\leq\exp(-E(Z_n)+\Delta_n/2)$ ; la minoration $(1-p^3)^{\binom{n}{3}}$ vient de Harris. La corrélation (1) se prouve en Q20 par indépendance sous $P_{A_i^c}$ + Harris.
- **Seuil et limite** (Q18–Q19) : pour $p=c/n$, $P(Z_n=0)\to e^{-c^3/6}$ (gendarmes, $\ln(1-x)\sim-x$, $a_n\sim n^4/2$) ; cohérent avec `fonctionMystere(100)` $=0{,}849\approx e^{-1/6}\pm 0{,}011$.

**Prérequis à revoir** : Bernoulli et indépendance, espérance/variance/covariance, probabilité conditionnelle, inégalité de Boole, fonctions croissantes de plusieurs variables et théorème de transfert, équivalents usuels ($\ln(1-x)\sim -x$), listes Python.

**Questions classiques transposables** : Q2c (espérance d'une somme d'indicatrices), Q3–Q4 (variance avec dépendance locale), Q5 (dénombrement par bijection), Q7 (compter en supprimant le dernier sommet), Q9–Q10 (preuve type de Harris), Q13 (FKG sur des événements décroissants), Q16–Q17 (chaîne conditionnelle de Janson), Q18 (seuil $p=c/n$ et limite poissonnienne), Q20 (indépendance préservée par conditionnement).

**Limites** : extraction texte où coefficients binomiaux et exposants « c » ont été aplatis (Q3a, Q16–Q18) ; les formules retenues sont celles déductibles du texte et des résultats annoncés (Q17b, Q17c, Q18). La figure de l'exemple $n=5$ est illustrative ($Z_5=3$ donné dans le texte) ; la revue détaille ces points.

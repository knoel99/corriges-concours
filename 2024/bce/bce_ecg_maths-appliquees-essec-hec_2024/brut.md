# BCE ECG — Maths appliquées (ESSEC-HEC) 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/80f155f13629af1a837fe3ccf6107cf98dc2fe50#diff-a7137579d5364a24142a6ea666662d138bae580012a1da56af4bd253296ee000) |
| Révision | Claude Fable 5.2 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c46e28d2857acd863a938eed5b4825666736a105#diff-a7137579d5364a24142a6ea666662d138bae580012a1da56af4bd253296ee000) |

## Présentation du sujet

Épreuve de Maths appliquées de la BCE, filière ECG (conception ESSEC–HEC Paris), session 2024 (code sujet 288, 7 pages, 20 questions). Dans tout le sujet, $(\Omega,\mathcal A,P)$ est un espace probabilisé fixé, $n\geq 3$ est un entier et $p\in\,]0,1[$.

Le sujet s'appuie sur le **graphe aléatoire d’Erdős–Rényi** $G(n,p)$ : les sommets sont $\llbracket 0,n-1\rrbracket$ et, pour chaque paire $\{u,v\}$ avec $u<v$, l'arête est présente si et seulement si $T_{u,v}=1$, les $T_{u,v}$ étant des variables de Bernoulli$(p)$ indépendantes.

Le sujet comporte **quatre parties et 20 questions** :

- **Partie I — Nombre aléatoire de triangles (Q1 à Q5)** : si $Z_n$ est le nombre de triangles de $G(n,p)$, on établit $E(Z_n)=\binom{n}{3}p^3$ puis la variance exacte de $Z_n$, en distinguant les variances individuelles et les covariances entre triangles distincts partageant une arête ;
- **Partie 2 — Étude informatique (Q6 à Q8)** : fonctions Python sur les listes d'adjacence (suppression du dernier sommet, comptage des triangles) et simulation de Monte-Carlo de $P(Z_n=0)$ pour $p=1/n$ ;
- **Partie 3 — Inégalité de Harris (Q9 à Q10)** : preuve, par récurrence sur la dimension, que $E(Y_kZ_k)\geq E(Y_k)E(Z_k)$ pour deux fonctions $k$-croissantes de variables indépendantes ;
- **Partie 4 — Inégalité de Janson et application (Q11 à Q20)** : encadrement de $P(Z_n=0)$, limite $e^{-c^3/6}$ lorsque $p=c/n$, cohérence avec la simulation de la Q8, et démonstration de la corrélation conditionnelle admise en Q16 (Q20).

## Partie I — Nombre aléatoire de triangles

### Q1
#### Solution
$\mathcal T$ est l'ensemble des parties à trois éléments de $\llbracket 0,n-1\rrbracket$, qui en compte $n$, donc :

$$\boxed{r=\binom{n}{3}}$$

c'est-à-dire $r=\frac{n(n-1)(n-2)}{6}$.

### Q2
#### Solution
a) Soit $t_k=\{u,v,w\}$ avec $u<v<w$. D'après la définition des arêtes de $G$ (avec la convention $T_{v,u}=T_{u,v}$), $t_k$ est un triangle si et seulement si $T_{u,v}=T_{v,w}=T_{u,w}=1$. Les variables étant à valeurs dans $\{0,1\}$ :

$$Y_k=T_{u,v}\,T_{v,w}\,T_{u,w}$$

b) Les trois variables $T_{u,v},T_{v,w},T_{u,w}$ sont indépendantes et suivent la loi de Bernoulli$(p)$, donc :

$$P(Y_k=1)=P(T_{u,v}=1,T_{v,w}=1,T_{u,w}=1)$$

$$P(Y_k=1)=p^3$$

Comme $Y_k\in\{0,1\}$, $Y_k$ suit la loi de Bernoulli de paramètre $p^3$ ; en particulier $E(Y_k)=p^3$ et $V(Y_k)=p^3(1-p^3)$.

c) La variable de Bernoulli $Y_k$ vaut 1 si $t_k$ est un triangle et 0 sinon : c'est l'indicatrice de cet événement. Le nombre de triangles de $G$ est donc la somme de ces indicatrices :

$$Z_n=\sum_{k=1}^{r}Y_k$$

Par linéarité de l'espérance, avec $r=\binom{n}{3}$ :

$$\boxed{E(Z_n)=\binom{n}{3}p^3}$$

### Q3
#### Solution
a) On a $V(Z_n)=\operatorname{cov}(Z_n,Z_n)$ et $Z_n=\sum_{k=1}^{r}Y_k$ (Q2c), donc :

$$V(Z_n)=\operatorname{cov}\!\left(\sum_{i=1}^{r}Y_i,\ \sum_{j=1}^{r}Y_j\right)$$

puis, par bilinéarité de la covariance :

$$V(Z_n)=\sum_{(i,j)\in\llbracket 1,r\rrbracket^2}\operatorname{cov}(Y_i,Y_j)$$

b) Si $(i,j)\in\mathcal F$, $t_i$ et $t_j$ ont au plus un sommet commun, donc aucune arête commune : les trois variables $T$ qui définissent $Y_i$ sont distinctes des trois qui définissent $Y_j$.

Les $T_{u,v}$ étant mutuellement indépendantes, $Y_i$ et $Y_j$ sont indépendantes (lemme des coalitions), d'où $\operatorname{cov}(Y_i,Y_j)=0$.

Les couples de $\llbracket 1,r\rrbracket^2$ se répartissent entre la diagonale $i=j$, où $\operatorname{cov}(Y_i,Y_i)=V(Y_i)$, l'ensemble $\mathcal E$ et l'ensemble $\mathcal F$, où la covariance est nulle. La somme de a) se réduit donc à :

$$V(Z_n)=\sum_{i=1}^{r}V(Y_i)+\sum_{(i,j)\in\mathcal E}\operatorname{cov}(Y_i,Y_j)$$

c) Pour $(i,j)\in\mathcal E$, $\operatorname{cov}(Y_i,Y_j)=E(Y_iY_j)-E(Y_i)E(Y_j)=E(Y_iY_j)-p^6$, et $V(Y_i)=p^3(1-p^3)$. Avec $a_n=\mathrm{Card}(\mathcal E)$ et $\Delta_n=\sum_{(i,j)\in\mathcal E}E(Y_iY_j)$ :

$$\boxed{V(Z_n)=r\,p^3(1-p^3)+\Delta_n-a_n p^6}$$

### Q4
#### Solution
Si $i\equiv j$, $t_i$ et $t_j$ ont exactement deux sommets communs : on écrit $t_i=\{u,v,w\}$ et $t_j=\{u,v,x\}$ avec $u,v,w,x$ distincts. Alors :

$$Y_iY_j=T_{u,v}^{2}\,T_{v,w}\,T_{u,w}\,T_{v,x}\,T_{u,x}$$

et, puisque $T_{u,v}^2=T_{u,v}$ :

$$Y_iY_j=T_{u,v}\,T_{v,w}\,T_{u,w}\,T_{v,x}\,T_{u,x}$$

C'est le produit de cinq variables de Bernoulli indépendantes, donc :

$$E(Y_iY_j)=p^5$$

Ainsi $\Delta_n=a_n p^5$, et d'après Q3c :

$$\boxed{V(Z_n)=\binom{n}{3}\left(p^3-p^6\right)+a_n\left(p^5-p^6\right)}$$

### Q5
#### Solution
a) Choisir la paire $\{u,v\}$ : $\binom{n}{2}$ possibilités ; puis choisir $w$ puis $y$, ordonnés, parmi les $n-2$ sommets restants : $(n-2)(n-3)$ possibilités. D'où le nombre de triplets $(\{u,v\},w,y)$ :

$$\binom{n}{2}(n-2)(n-3)=\frac{n(n-1)(n-2)(n-3)}{2}$$

b) L'application qui à $(i,j)\in\mathcal E$ associe $(\{u,v\},w,y)$, où $t_i\cap t_j=\{u,v\}$, $t_i=\{u,v,w\}$ et $t_j=\{u,v,y\}$, est une bijection de $\mathcal E$ sur l'ensemble des triplets de a).

En effet, chaque triplet détermine en retour les deux parties $\{u,v,w\}$ et $\{u,v,y\}$ dans cet ordre, donc un unique couple $(i,j)$. On obtient

$$\boxed{a_n=\frac{n(n-1)(n-2)(n-3)}{2}}$$

## Partie 2 — Étude informatique

### Q6
#### Solution
Les triangles contenant $s$ correspondent aux paires de voisins de $s$ reliés par une arête.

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

### Q7
#### Solution
On compte les triangles contenant le dernier sommet, puis on le supprime avec `supprimeDer` ; chaque triangle $\{u,v,w\}$ (avec $u<v<w$) est compté exactement une fois, au moment où $w$ est le dernier sommet restant :

```python
def nbTriangles(L):
    cpt = 0
    while len(L) > 0:
        cpt += triangle2s(len(L)-1, L)
        supprimeDer(L)
    return cpt
```

L'appel vide la liste `L`, que `supprimeDer` modifie en place. C'est sans conséquence dans `fonctionMystere`, qui construit un nouveau graphe à chaque tour de boucle.

### Q8
#### Solution
`fonctionMystere(n)` effectue 1000 tirages indépendants de $G(n,1/n)$ et renvoie `cpt/1000`, la fréquence empirique de l'événement « le graphe n'a aucun triangle ». D'après la loi faible des grands nombres, cette fréquence est une **valeur approchée de $P(Z_n=0)$ pour $p=\dfrac{1}{n}$** (estimation de Monte-Carlo).

## Partie 3 — Inégalité de Harris

### Q9
#### Solution
a) Si $x\geq y$, la croissance de $f$ et de $g$ donne $f(x)\geq f(y)$ et $g(x)\geq g(y)$ ; si $x\leq y$, $f(x)\leq f(y)$ et $g(x)\leq g(y)$. Dans les deux cas :

$$(f(x)-f(y))(g(x)-g(y))\geq 0$$

b) En développant : $f(x)g(x)+f(y)g(y)\geq g(y)f(x)+f(y)g(x)$. Pour $y$ fixé, on multiplie par $P(X=x)\geq 0$ et on somme sur $x\in X(\Omega)$. Comme $\sum_{x\in X(\Omega)}P(X=x)=1$, le théorème de transfert donne

$$E(f(X)g(X))+f(y)g(y)\geq g(y)E(f(X))+f(y)E(g(X))$$

c) On multiplie cette inégalité par $P(X=y)$ et on somme sur $y\in X(\Omega)$. À gauche : $2E(f(X)g(X))$. À droite : $E(g(X))E(f(X))+E(f(X))E(g(X))=2E(f(X))E(g(X))$. D'où :

$$\boxed{E(f(X)g(X))\geq E(f(X))\,E(g(X))}$$

La propriété $(H_1)$ est vraie.

### Q10
#### Solution
a) Posons $U=(X_1,\dots,X_k)$. Pour $z=(x_1,\dots,x_k)$, on note $[U=z]$ l'événement $[X_1=x_1]\cap\dots\cap[X_k=x_k]$.

On applique le théorème de transfert d'ordre $k+1$ à la fonction $fg$. Par indépendance mutuelle des $k+1$ variables, la probabilité de $[U=z]\cap[X_{k+1}=x]$ est le produit $P(U=z)\,P(X_{k+1}=x)$. En regroupant les termes selon la dernière coordonnée $x$, on obtient

$$E(Y_{k+1}Z_{k+1})=\sum_{x\in X_{k+1}(\Omega)}P(X_{k+1}=x)\sum_{z\in X_1(\Omega)\times\dots\times X_k(\Omega)} f(z,x)g(z,x)P(U=z).$$

À $x$ fixé, le théorème de transfert d'ordre $k$, appliqué à la fonction $z\mapsto f(z,x)g(z,x)$, identifie la somme intérieure à l'espérance du produit. Ainsi,

$$E(Y_{k+1}Z_{k+1})=\sum_{x\in X_{k+1}(\Omega)}E\!\left(f(X_1,\dots,X_k,x)\,g(X_1,\dots,X_k,x)\right)P(X_{k+1}=x)$$

b) Pour $x$ fixé, les fonctions $(x_1,\dots,x_k)\mapsto f(x_1,\dots,x_k,x)$ et $(x_1,\dots,x_k)\mapsto g(x_1,\dots,x_k,x)$ sont $k$-croissantes. Comme $X_1,\dots,X_k$ sont indépendantes, $(H_k)$ donne :

$$E\!\left(f(X_1,\dots,X_k,x)g(X_1,\dots,X_k,x)\right)\geq E\!\left(f(X_1,\dots,X_k,x)\right)E\!\left(g(X_1,\dots,X_k,x)\right)$$

c) Posons $u(x)=E(f(X_1,\dots,X_k,x))$ et $v(x)=E(g(X_1,\dots,X_k,x))$.

Si $x\leq x'$, la croissance en la dernière coordonnée donne $f(x_1,\dots,x_k,x)\leq f(x_1,\dots,x_k,x')$ pour tout $(x_1,\dots,x_k)$, donc $u(x)\leq u(x')$ par croissance de l'espérance. Le même raisonnement vaut pour $v$ : les deux fonctions sont croissantes sur $X_{k+1}(\Omega)$.

D'après a) et b), puisque $P(X_{k+1}=x)\geq 0$, on a $E(Y_{k+1}Z_{k+1})\geq\sum_{x\in X_{k+1}(\Omega)}u(x)v(x)P(X_{k+1}=x)$. Le théorème de transfert, appliqué à $X_{k+1}$, reconnaît dans cette somme l'espérance de $u(X_{k+1})v(X_{k+1})$ :

$$E(Y_{k+1}Z_{k+1})\geq E\!\left(u(X_{k+1})v(X_{k+1})\right)$$

d) Les fonctions $u$ et $v$ sont croissantes sur $X_{k+1}(\Omega)$, donc $(H_1)$ (Q9) appliquée à $X_{k+1}$ donne :

$$E(u(X_{k+1})v(X_{k+1}))\geq E(u(X_{k+1}))\,E(v(X_{k+1}))$$

Or, en regroupant comme en a), $E(u(X_{k+1}))=E(Y_{k+1})$ et $E(v(X_{k+1}))=E(Z_{k+1})$. Donc $E(Y_{k+1}Z_{k+1})\geq E(Y_{k+1})E(Z_{k+1})$ : $(H_{k+1})$ est vraie. Par récurrence depuis $(H_1)$, $(H_k)$ est vraie pour tout $k\geq 1$.

e) Dans les espérances, $f$ et $g$ désignent leurs valeurs en $(X_1,\ldots,X_k)$.

Si $f$ et $g$ sont $k$-décroissantes, $-f$ et $-g$ sont $k$-croissantes, donc $E(fg)=E((-f)(-g))\geq E(-f)E(-g)=E(f)E(g)$ : **$(H_k)$ reste vraie**.

Si $f$ est $k$-croissante et $g$ $k$-décroissante, on applique Harris à $f$ et $-g$ : $E(-fg)\geq E(f)E(-g)$, soit :

$$E(fg)\leq E(f)\,E(g)$$

l'inégalité est **renversée**.

## Partie 4 — Inégalité de Janson et application

### Q11
#### Solution
Si tous les $T_{u,v}$ valent 0, le graphe n'a aucune arête, donc a fortiori aucun triangle :

$$\bigcap_{0\leq u<v\leq n-1}[T_{u,v}=0]\ \subset\ [Z_n=0]$$

Par croissance de $P$, puis indépendance des $\binom{n}{2}$ variables $T_{u,v}$, qui vérifient $P(T_{u,v}=0)=1-p>0$ :

$$\boxed{P(Z_n=0)\geq(1-p)^{\binom{n}{2}}>0}$$

### Q12
#### Solution
Comme $Y_i$ ne prend que les valeurs 0 et 1, la variable $1-Y_i$ vaut 1 si $Y_i=0$ et 0 sinon : c'est l'indicatrice de $[Y_i=0]$. Son espérance est la probabilité de cet événement :

$$P(Y_i=0)=E(1-Y_i)$$

De même, les $Y_k$ étant positifs, $Z_{n,i}=0$ si et seulement si $Y_k=0$ pour tout $k\in\llbracket 1,i\rrbracket$. Le produit $\prod_{k=1}^{i}(1-Y_k)$ vaut 1 dans ce cas et 0 sinon : c'est l'indicatrice de $[Z_{n,i}=0]$, d'où :

$$P(Z_{n,i}=0)=E\!\left(\prod_{k=1}^{i}(1-Y_k)\right)$$

### Q13
#### Solution
a) Pour $t_k=\{u,v,w\}$ avec $u<v<w$, $Y_k=T_{u,v}T_{v,w}T_{u,w}$ s'exprime comme une fonction des variables d'arête, de $\{0,1\}^m$ dans $\{0,1\}$, où $m=\binom{n}{2}$.

Elle est constante en toute coordonnée extérieure au triangle. Pour chacune de ses trois arêtes, la fonction partielle est de la forme $t\mapsto at$, où $a$ est le produit des deux autres facteurs, donc $a\geq 0$. Ainsi $Y_k$ est $m$-croissante.

Par conséquent $1-Y_k$ est $m$-décroissante, et $\prod_{k=1}^{i-1}(1-Y_k)$ est $m$-décroissante comme produit de fonctions $m$-décroissantes à valeurs dans $[0,1]$.

b) Les $m$ variables $T_{u,v}$ ($u<v$) sont indépendantes. D'après Q10e, l'inégalité de Harris s'applique à deux fonctions $m$-décroissantes. Avec $f=1-Y_i$ et $g=\prod_{k=1}^{i-1}(1-Y_k)$, et en utilisant Q12 :

$$P(Z_{n,i}=0)=E\!\left[(1-Y_i)\prod_{k=1}^{i-1}(1-Y_k)\right]\geq E(1-Y_i)\,E\!\left(\prod_{k=1}^{i-1}(1-Y_k)\right)$$

$$P(Z_{n,i}=0)\geq P(Y_i=0)\,P(Z_{n,i-1}=0)$$

Comme $Z_{n,1}=Y_1$, on peut itérer cette inégalité jusqu'à $i=r$. Avec $P(Y_k=0)=1-p^3$, on obtient

$$\boxed{P(Z_n=0)\geq\prod_{k=1}^{r}P(Y_k=0)=(1-p^3)^{\binom{n}{3}}}$$

### Q14
#### Solution
Initialisation ($k=2$) : $P(B_1\cup B_2)=P(B_1)+P(B_2)-P(B_1\cap B_2)\leq P(B_1)+P(B_2)$.

Hérédité : supposons l'inégalité vraie au rang $k\geq 2$ et soit $B_1,\dots,B_{k+1}$ des événements. Le cas de deux événements, appliqué à $\bigcup_{i=1}^{k}B_i$ et à $B_{k+1}$, donne :

$$P\!\left(\bigcup_{i=1}^{k+1}B_i\right)\leq P\!\left(\bigcup_{i=1}^{k}B_i\right)+P(B_{k+1})$$

puis l'hypothèse de récurrence :

$$P\!\left(\bigcup_{i=1}^{k+1}B_i\right)\leq\sum_{i=1}^{k+1}P(B_i)$$

ce qui conclut la récurrence.

### Q15
#### Solution
Par définition des probabilités conditionnelles :

$$P_{B\cap C}(A)=\frac{P(A\cap B\cap C)}{P(B\cap C)}$$

et le produit se simplifie (les $P(A\cap C)$ se compensent) :

$$P_C(A)\,P_{A\cap C}(B)=\frac{P(A\cap B\cap C)}{P(C)}$$

Comme $B\cap C\subset C$, on a $P(B\cap C)\leq P(C)$, donc (les deux membres sont nuls si $P(A\cap B\cap C)=0$) :

$$\boxed{P_{B\cap C}(A)\geq P_C(A)\,P_{A\cap C}(B)}$$

### Q16
#### Solution
On rappelle $A_i=[Y_i=0]$, $I_i=\{j\in\llbracket 1,i-1\rrbracket : j\equiv i\}$, $J_i=\{j\in\llbracket 1,i-1\rrbracket : j\not\equiv i\}$, $B_i=\bigcap_{j\in I_i}A_j$, $C_i=\bigcap_{j\in J_i}A_j$, d'où $B_i\cap C_i=\bigcap_{j=1}^{i-1}A_j$.

Le complémentaire $\overline{A_i}$ du sujet est noté $A_i^c=[Y_i=1]$.

a) $A_i=[Y_i=0]$ ne dépend que des trois variables $T$ des arêtes de $t_i$. Pour $j\in J_i$, $t_j$ partage au plus un sommet avec $t_i$, donc aucune arête commune.

Ainsi $C_i$ ne dépend que de variables $T$ distinctes de celles de $t_i$. Les $T_{u,v}$ étant mutuellement indépendantes, le lemme des coalitions montre que **$A_i$ et $C_i$ sont indépendants**.

Il en va de même de $A_i^c$ et $C_i$, donc $P_{C_i}(A_i^c)=P(A_i^c)$. En appliquant Q15 à $(A_i^c,B_i,C_i)$ :

$$P_{B_i\cap C_i}(A_i^c)\geq P(A_i^c)\,P_{A_i^c\cap C_i}(B_i)$$

b) Sous $P_{A_i^c\cap C_i}$, l'inégalité de Boole (Q14) appliquée à $B_i^c=\bigcup_{j\in I_i}A_j^c$ donne :

$$P_{A_i^c\cap C_i}(B_i)\geq 1-\sum_{j\in I_i}P_{A_i^c\cap C_i}(A_j^c)$$

Si $I_i$ est vide ou réduit à un élément, on a directement l'égalité.

c) En admettant provisoirement (1) : $P_{A_i^c\cap C_i}(A_j^c)\leq P_{A_i^c}(A_j^c)$ pour $j\in\llbracket 1,i-1\rrbracket$, on déduit de a) et b) :

$$P_{B_i\cap C_i}(A_i)=1-P_{B_i\cap C_i}(A_i^c)\leq 1-P(A_i^c)\left(1-\sum_{j\in I_i}P_{A_i^c}(A_j^c)\right)$$

c'est-à-dire, puisque $P(A_i^c)P_{A_i^c}(A_j^c)=P(A_i^c\cap A_j^c)$ :

$$P_{B_i\cap C_i}(A_i)\leq P(A_i)+\sum_{j\in I_i}P(A_i^c\cap A_j^c)$$

d) Pour tout $x\in\mathbb R$, la convexité de l'exponentielle (tangente en 0) donne $1-x\leq e^{-x}$. Appliquée à $x=P(A_i^c)-\sum_{j\in I_i}P(A_i^c\cap A_j^c)$ :

$$\boxed{P_{B_i\cap C_i}(A_i)\leq\exp\!\left(-P(A_i^c)+\sum_{j\in I_i}P(A_i^c\cap A_j^c)\right)}$$

### Q17
#### Solution
a) Comme les $Y_i$ sont positifs ou nuls, $[Z_n=0]=\bigcap_{i=1}^r A_i$. Pour $i\geq 2$, les événements précédents ont pour intersection $B_i\cap C_i=\bigcap_{j=1}^{i-1}A_j$. La formule des probabilités composées donne donc

$$P(Z_n=0)=P(A_1)\prod_{i=2}^{r}P_{B_i\cap C_i}(A_i)$$

b) D'après Q16d, et avec $P(A_1)=1-P(A_1^c)\leq e^{-P(A_1^c)}$ :

$$P(Z_n=0)\leq\exp\!\left(-\sum_{i=1}^{r}P(A_i^c)+\sum_{i=2}^{r}\sum_{j\in I_i}P(A_i^c\cap A_j^c)\right)$$

Or $\sum_{i=1}^{r}P(A_i^c)=\sum_{i=1}^{r}P(Y_i=1)=E(Z_n)$, et $P(A_i^c\cap A_j^c)=P(Y_iY_j=1)=E(Y_iY_j)$.

La double somme parcourt chaque paire non ordonnée $\{i,j\}$ avec $i\equiv j$ exactement une fois. Elle vaut donc la moitié de $\Delta_n=\sum_{(i,j)\in\mathcal E}E(Y_iY_j)$, car $\mathcal E$ contient à la fois $(i,j)$ et $(j,i)$. Donc :

$$\boxed{P(Z_n=0)\leq\exp\!\left(-E(Z_n)+\frac{\Delta_n}{2}\right)}$$

(inégalité de Janson).

c) Avec $E(Z_n)=\binom{n}{3}p^3$ et $\Delta_n=a_np^5$, et la minoration de Q13b :

$$\boxed{(1-p^3)^{\binom{n}{3}}\leq P(Z_n=0)\leq\exp\!\left(-\binom{n}{3}p^3+\frac{a_n p^5}{2}\right)}$$

### Q18
#### Solution
a) On a $\binom{n}{3}/n^3\to 1/6$ et $a_n/n^5\to 0$ (car $a_n\sim n^4/2$). Avec $p=c/n$, l'exposant de la majoration de Q17c vaut $-\binom{n}{3}\frac{c^3}{n^3}+\frac{a_n}{2}\frac{c^5}{n^5}$, donc :

$$\lim_{n\to+\infty}\left[-\binom{n}{3}\frac{c^3}{n^3}+\frac{a_n c^5}{2n^5}\right]=-\frac{c^3}{6}$$

b) Comme $c^3/n^3\to 0$ et $\ln(1-x)\sim -x$ au voisinage de 0, on a $\ln(1-c^3/n^3)\sim -c^3/n^3$. Avec $\binom{n}{3}\sim n^3/6$, il vient par produit :

$$\binom{n}{3}\ln\!\left(1-\frac{c^3}{n^3}\right)\underset{+\infty}{\sim}-\frac{c^3}{6}$$

d'où :

$$\lim_{n\to+\infty}\binom{n}{3}\ln\!\left(1-\frac{c^3}{n^3}\right)=-\frac{c^3}{6}$$

c) Pour $p=\dfrac{c}{n}$ avec $n>c$ : la minoration de Q17c s'écrit $(1-(c/n)^3)^{\binom{n}{3}}=\exp\!\left(\binom{n}{3}\ln(1-(c/n)^3)\right)$, qui tend vers $e^{-c^3/6}$ d'après b) ; la majoration tend vers $e^{-c^3/6}$ d'après a). Par le théorème des gendarmes :

$$\boxed{\lim_{n\to+\infty}P(Z_n=0)=e^{-c^3/6}}$$

### Q19
#### Solution
`fonctionMystere(100)` estime $P(Z_{100}=0)$ pour $p=1/100$, c'est-à-dire $c=1$. La limite théorique de Q18c est $e^{-1/6}\approx 0{,}8465$ ; avec $e^{-x}\approx 1-x+\frac{x^2}{2}$ en $x=\frac16$ : $1-\frac16+\frac{1}{72}\approx 0{,}8472$. L'estimation porte sur 1000 tirages indépendants, avec un écart-type d'environ $\sqrt{\frac{0{,}85\times 0{,}15}{1000}}\approx 0{,}011$ : la valeur affichée $0{,}849$ est à moins d'un écart-type de $e^{-1/6}$. **C'est cohérent.**

### Q20
#### Solution
a) Pour $x=(x_1,\dots,x_m)\in\{0,1\}^m$, posons $D_x=\bigcap_{\ell=1}^m[X_\ell=x_\ell]$. Comme les $X_\ell$ valent 0 ou 1, on a $A=\bigcap_{\ell\in I}[X_\ell=1]$, avec $P(A)>0$ comme admis dans le sujet.

Si $x_i=0$ pour un $i\in I$, alors $D_x\cap A=\varnothing$, donc $P_A(D_x)=0$.

Sinon, $D_x\cap A=\bigcap_{i\in J}[X_i=x_i]\cap A$, et par indépendance $P(D_x\cap A)=P(A)\prod_{i\in J}P(X_i=x_i)$. D'où, lorsque $x_i=1$ pour tout $i\in I$ :

$$P_A(D_x)=\prod_{i\in J}P(X_i=x_i)$$

et $P_A(D_x)=0$ sinon.

b) Pour $i\in I$, on a $A\subset[X_i=1]$, donc $P_A(X_i=1)=1$ et $P_A(X_i=0)=0$.

Pour $i\in J$, $X_i$ est indépendante de $A$, qui ne dépend que des variables d'indice dans $I$ (lemme des coalitions), donc $P_A(X_i=x_i)=P(X_i=x_i)$.

Dans les deux cas de a), on a donc, pour tout $(x_1,\dots,x_m)\in\{0,1\}^m$ :

$$P_A(D_x)=\prod_{i=1}^{m}P_A(X_i=x_i)$$

**Les $X_i$ sont indépendantes sous $P_A$.**

c) Pour $t_i=\{u,v,w\}$ avec $u<v<w$, on a

$$A_i^c=[T_{u,v}=1]\cap[T_{u,w}=1]\cap[T_{v,w}=1].$$

D'après b), les $m=\binom{n}{2}$ variables d'arête restent donc indépendantes sous $P_{A_i^c}$.

Pour $1\leq j<i$, $Y_j$ est l'indicatrice de $A_j^c$ et $\prod_{k\in J_i}(1-Y_k)$ celle de $C_i$. Leur produit est l'indicatrice de $A_j^c\cap C_i$.

En conditionnant par $C_i$ sous $P_{A_i^c}$, on obtient

$$P_{A_i^c\cap C_i}(A_j^c)=\frac{P_{A_i^c}(A_j^c\cap C_i)}{P_{A_i^c}(C_i)}.$$

Le dénominateur vaut $P(C_i)>0$ par Q16a et Q11. L'espérance de l'indicatrice donne alors

$$P_{A_i^c\cap C_i}(A_j^c)=\frac{E_{A_i^c}\!\left[Y_j\prod_{k\in J_i}(1-Y_k)\right]}{P_{A_i^c}(C_i)}$$

d) Sous $P_{A_i^c}$, les $T_{u,v}$ sont indépendantes ; $Y_j$ est $m$-croissante et $\prod_{k\in J_i}(1-Y_k)$ est $m$-décroissante (Q13a). Par l'inégalité de Harris dans le cas croissant × décroissant (Q10e) :

$$E_{A_i^c}\!\left[Y_j\prod_{k\in J_i}(1-Y_k)\right]\leq E_{A_i^c}(Y_j)\,E_{A_i^c}\!\left(\prod_{k\in J_i}(1-Y_k)\right)$$

$$E_{A_i^c}\!\left[Y_j\prod_{k\in J_i}(1-Y_k)\right]\leq P_{A_i^c}(A_j^c)\,P_{A_i^c}(C_i)$$

En reportant dans c) : $P_{A_i^c\cap C_i}(A_j^c)\leq P_{A_i^c}(A_j^c)$, ce qui est exactement l'inégalité (1) admise en Q16c.

## Bilan

- **Partie I (Q1–Q5)** : pour $Z_n=\sum_{k=1}^r Y_k$ avec $r=\binom{n}{3}$, $E(Z_n)=\binom{n}{3}p^3$ et $V(Z_n)=\binom{n}{3}(p^3-p^6)+\frac{n(n-1)(n-2)(n-3)}{2}(p^5-p^6)$. Méthode : bilinéarité de la covariance ; hors diagonale, seules comptent les paires de triangles partageant une arête ($E(Y_iY_j)=p^5$ sur 5 arêtes distinctes) ; $a_n$ se dénombre par bijection avec les triplets $(\{u,v\},w,y)$.
- **Partie 2 (Q6–Q8)** : `triangle2s` compte les paires de voisins reliés par une arête ; `nbTriangles` supprime successivement le dernier sommet (`supprimeDer`), chaque triangle étant compté une fois ; `fonctionMystere(n)` estime $P(Z_n=0)$ pour $p=1/n$ par Monte-Carlo (1000 tirages).
- **Partie 3 (Q9–Q10)** : inégalité de Harris $E(fg)\geq E(f)E(g)$ pour $f,g$ croissantes de variables indépendantes (preuve en $k=1$ par double prise d'espérance, récurrence par conditionnement sur la dernière variable). Deux fonctions décroissantes : même sens ; croissante × décroissante : sens renversé.
- **Partie 4 (Q11–Q20)** : $(1-p^3)^{\binom{n}{3}}\leq P(Z_n=0)\leq\exp\!\left(-\binom{n}{3}p^3+\frac{a_np^5}{2}\right)$ (Janson), obtenu via Boole, l'inégalité conditionnelle de Q15 et la corrélation (1) prouvée en Q20 (indépendance conservée sous $P_{A_i^c}$ + Harris). Pour $p=c/n$ : $P(Z_n=0)\to e^{-c^3/6}$, cohérent avec `fonctionMystere(100)` $=0{,}849\approx e^{-1/6}$.
- **Prérequis mobilisés** : variables de Bernoulli, indépendance, espérance/variance/covariance, probabilité conditionnelle, inégalité de Boole, récurrence, logarithme et équivalents, listes Python.

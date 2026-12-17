# Centrale-Supélec PSI — Maths 1 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/35cce033f76d7ee85dc99e0d8abdf6decacb9ee8#diff-7abebf5369efe2758c864e1d6afbfbd7d2bbab651aa4ae149b8744ffb260ba5a) |

## Présentation du sujet

L’épreuve comporte 35 questions, pour une durée de 4 heures, calculatrice autorisée. La partie I compare deux marches aléatoires dont les comportements à long terme diffèrent. La partie II établit la convergence des puissances d’une matrice stochastique à coefficients strictement positifs. La partie III applique ce résultat au classement des pages du web et compare deux algorithmes de calcul d’une puissance matricielle.

On note $\mathbf{1}_n=(1,\ldots,1)^\top$ le vecteur **colonne** des uns. Les distributions de probabilité sont écrites en **ligne**.

## Partie I — Marche aléatoire sur un graphe

### I.A — Résultats généraux

### Q1
#### Solution

Notons $X_k$ le sommet occupé à l’étape $k$. Les événements $\{X_k=i\}$, pour $1\le i\le n$, forment une partition de l’univers. La somme de leurs probabilités vaut donc

$$\boxed{\sum_{i=1}^n p_i^{(k)}=1}$$

### Q2
#### Solution

Les événements $\{X_k=i\}$ forment un système complet d’événements d’après Q1. Si $p_i^{(k)}>0$, la probabilité conditionnelle d’atteindre $j$ à l’étape suivante sachant que le point est en $i$ vaut $t_{ij}$. Si $p_i^{(k)}=0$, le terme correspondant est nul. La formule des probabilités totales donne

$$p_j^{(k+1)}=\sum_{i=1}^n p_i^{(k)}t_{ij}.$$

Le membre de droite est la coordonnée $j$ du produit ligne-matrice. Ainsi

$$\boxed{P^{(k+1)}=P^{(k)}T}$$

### Q3
#### Solution

Au rang zéro, $P^{(0)}I_n=P^{(0)}$. Si $P^{(k)}=P^{(0)}T^k$, Q2 donne $P^{(k+1)}=(P^{(0)}T^k)T$. Par récurrence,

$$\boxed{P^{(k)}=P^{(0)}T^k\quad(k\in\mathbb N)}$$

### Q4
#### Solution

La suite décalée $P^{(k+1)}$ a la même limite $P$ que $P^{(k)}$. La multiplication à droite par $T$ est continue en dimension finie. À la limite dans Q2, on obtient $\boxed{PT=P}$.

Chaque $p_i$ est limite d’une suite de réels positifs ou nuls, donc $p_i\ge 0$. La somme de Q1 étant finie, son passage à la limite donne $\sum_i p_i=1$. Ainsi **$P$ est une distribution de probabilité invariante**.

### I.B — Marche aléatoire sur un tétraèdre

### Q5
#### Solution

La diagonale est nulle et chacun des trois coefficients hors diagonale d’une ligne vaut $1/3$. Ainsi

$$\boxed{T=\frac{J_4-I_4}{3}}$$

### Q6
#### Solution

Posons $e=\mathbf{1}_4$. Comme $J_4=ee^\top$, cette matrice est nulle sur $e^\perp$ et vérifie $J_4e=4e$. D’après Q5, $T$ agit donc par multiplication par $-1/3$ sur $e^\perp$ et fixe $e$.

Prenons pour colonnes de $Q$ une base orthonormée de $e^\perp$, puis $e/2$. Elles forment une base orthonormée de $\mathbb R^4$, d’où $Q\in\mathcal O_4(\mathbb R)$ et

$$\boxed{T=\frac13 Q\operatorname{diag}(-1,-1,-1,3)Q^\top}$$

### Q7
#### Solution

Soit $L=ee^\top/4$ la matrice du projecteur orthogonal sur $\mathbb R e$. D’après les actions de $T$ sur $\mathbb R e$ et sur $e^\perp$,

$$T^k=L+\left(-\frac13\right)^k(I_4-L).$$

Le second terme tend vers zéro. Ainsi

$$\boxed{\lim_{k\to\infty}T^k=\frac14J_4}$$

L’endomorphisme limite est **la projection orthogonale sur la droite engendrée par $(1,1,1,1)^\top$**.

### Q8
#### Solution

Par Q3 et Q7, la limite cherchée est $P^{(0)}J_4/4$. Chaque coordonnée de $P^{(0)}J_4$ est la somme des coordonnées de $P^{(0)}$, soit $1$. Par conséquent,

$$\boxed{\lim_{k\to\infty}P^{(k)}=(1/4,1/4,1/4,1/4)}$$

### I.C — Marche aléatoire sur une pyramide tronquée à base carrée

### Q9
#### Solution

La lecture géométrique du squelette de la pyramide tronquée donne les deux cycles $1,2,3,4,1$ et $5,6,7,8,5$, et les liaisons entre sommets correspondants $i$ et $i+4$ pour $1\le i\le 4$. En parcourant dans les deux sens les arêtes entre sommets reliés, on a trois destinations équiprobables par ligne. Dans l’ordre numérique,

$$T=\frac13\begin{pmatrix}
0&1&0&1&1&0&0&0\\
1&0&1&0&0&1&0&0\\
0&1&0&1&0&0&1&0\\
1&0&1&0&0&0&0&1\\
1&0&0&0&0&1&0&1\\
0&1&0&0&1&0&1&0\\
0&0&1&0&0&1&0&1\\
0&0&0&1&1&0&1&0
\end{pmatrix}.$$

Chaque colonne contient également trois coefficients $1/3$, donc

$$\boxed{(1,1,1,1,1,1,1,1)T=(1,1,1,1,1,1,1,1)}$$

### Q10
#### Solution

Sur chacun des deux cycles, les sommets appartiennent alternativement à $S_1$ et $S_2$. Chaque liaison entre bases joint également un sommet de $S_1$ à un sommet de $S_2$. Aucune arête n’est donc interne à l’une des deux parties : **à chaque étape, le point change de partie avec probabilité $1$**.

### Q11
#### Solution

Puisque $X_0=1$ appartient à $S_1$, Q10 donne, par récurrence,

$$\sum_{i\in S_1}p_i^{(k)}=
\begin{cases}
1 & \text{si }k\text{ est pair},\\
0 & \text{si }k\text{ est impair}.
\end{cases}$$

Cette somme ne converge pas, alors qu’elle convergerait si toutes les coordonnées de $P^{(k)}$ convergeaient. **La suite $(P^{(k)})$ n’est pas convergente.**

## Partie II — Matrices stochastiques et distributions de probabilité

### II.A

### Q12
#### Solution

La coordonnée $i$ de $M\mathbf{1}_n$ est $\sum_{j=1}^n m_{ij}$. La non-négativité étant acquise, la stochasticité équivaut à ce que chacune de ces sommes vaille $1$. Ainsi

$$\boxed{M\text{ stochastique}\ \Longleftrightarrow\ M\mathbf{1}_n=\mathbf{1}_n}$$

### Q13
#### Solution

Pour un sommet de départ donné, les probabilités des destinations possibles sont positives ou nulles et leur somme vaut $1$, puisque le point effectue un déplacement. **La matrice de transition est stochastique.** Les coordonnées de $P^{(k)}$ sont des probabilités et leur somme vaut $1$ par Q1. **Chaque $P^{(k)}$ est une distribution de probabilité.**

### II.B

### Q14
#### Solution

Le produit $XM$ est à coordonnées positives ou nulles. La somme de ses coordonnées vaut

$$\begin{aligned}
(XM)\mathbf{1}_n&=X(M\mathbf{1}_n)\\
&=X\mathbf{1}_n\\
&=1.
\end{aligned}$$

Donc **$XM$ est une distribution de probabilité**.

### Q15
#### Solution

Chaque ligne de $MN$ est de la forme $XN$, où $X$ est une ligne de $M$, donc une distribution. D’après Q14 appliquée à $N$, cette ligne est une distribution. **$MN$ est stochastique.**

### Q16
#### Solution

Posons $C=\alpha M+(1-\alpha)N$. Ses coefficients sont positifs ou nuls puisque les deux poids le sont. De plus,

$$C\mathbf{1}_n=\alpha\mathbf{1}_n+(1-\alpha)\mathbf{1}_n=\mathbf{1}_n.$$

Par Q12, **$C$ est stochastique**.

### II.C

### II.C.1)

### Q17
#### Solution

Le vecteur propre $u$ étant non nul, $|u_h|>0$. L’équation propre en ligne $h$ donne

$$(\lambda-m_{hh})u_h=\sum_{i\ne h}m_{hi}u_i.$$

Par inégalité triangulaire et maximalité de $|u_h|$,

$$\begin{aligned}
|\lambda-m_{hh}|\,|u_h|&\le \sum_{i\ne h}m_{hi}|u_i|\\
&\le (1-m_{hh})|u_h|.
\end{aligned}$$

On divise par $|u_h|$ : $\boxed{|\lambda-m_{hh}|\le 1-m_{hh}}$. En ajoutant $m_{hh}$ au majorant, l’inégalité triangulaire donne $\boxed{|\lambda|\le 1}$.

### Q18
#### Solution

Comme $m_{hh}\ge\delta$, Q17 donne

$$\begin{aligned}
|\lambda-\delta|&\le |\lambda-m_{hh}|+(m_{hh}-\delta)\\
&\le 1-\delta.
\end{aligned}$$

**Le spectre est inclus dans le disque fermé de centre $\delta$ et de rayon $1-\delta$**, contenu dans le disque unité. Pour $0<\delta<1$, ces deux disques sont intérieurement tangents en $1$ ; pour $\delta=1$, le premier est réduit à $\{1\}$.

En effet, si $\delta>0$ et $|\lambda|=1$, l’inégalité au carré donne $1-2\delta\operatorname{Re}(\lambda)+\delta^2\le (1-\delta)^2$. Ainsi $\operatorname{Re}(\lambda)\ge 1$, donc $\lambda=1$. Enfin $M\mathbf{1}_n=\mathbf{1}_n$ assure que **$1$ est bien valeur propre, et c’est la seule de module $1$ si la diagonale est strictement positive**.

### II.C.2)

On suppose désormais $m_{ij}>0$ pour tous $i,j$.

### Q19
#### Solution

Soit $u\in\ker(M-I_n)$ réel et soit $h$ un indice où $u_h$ est minimal. Puisque la ligne $h$ somme à $1$, l’équation en ligne $h$ s’écrit

$$\sum_{i=1}^n m_{hi}(u_i-u_h)=0.$$

Tous les termes sont positifs ou nuls et chaque $m_{hi}$ est strictement positif. Donc $u_i=u_h$ pour tout $i$. Réciproquement, $\mathbf{1}_n$ est fixé par $M$. Par suite $\ker(M-I_n)=\mathbb R\mathbf{1}_n$ et

$$\boxed{\dim\ker(M-I_n)=1}$$

### Q20
#### Solution

La condition $XM=X$ équivaut à $X^\top\in\ker(M^\top-I_n)$. Une matrice et sa transposée ont le même rang ; par le théorème du rang, ce noyau a la même dimension que $\ker(M-I_n)$, soit $1$. Deux distributions invariantes seraient donc proportionnelles. Comme la somme de leurs coordonnées vaut $1$ dans les deux cas, le facteur de proportionnalité serait $1$. **Il existe au plus une distribution invariante.**

### Q21
#### Solution

Fixons la colonne $j$ et notons $a_k=\alpha_j^{(k)}$, $c_k=\beta_j^{(k)}$. En écrivant $M^{k+1}=MM^k$, on obtient

$$m_{ij}^{(k+1)}=\sum_{\ell=1}^n m_{i\ell}m_{\ell j}^{(k)}.$$

Cette moyenne pondérée de nombres de $[a_k,c_k]$ reste dans cet intervalle. En prenant les deux extrêmes sur $i$, il vient

$$\boxed{a_k\le a_{k+1}\le c_{k+1}\le c_k}$$

### Q22
#### Solution

Choisissons $i_0$ réalisant le minimum $a_{k+1}$ dans la colonne $j$ de $M^{k+1}$ et $j_0$ réalisant le maximum $c_k$ dans la colonne $j$ de $M^k$. Puisque la ligne $i_0$ de $M$ somme à $1$,

$$\begin{aligned}
a_{k+1}-a_k&=\sum_{\ell=1}^n m_{i_0\ell}\bigl(m_{\ell j}^{(k)}-a_k\bigr)\\
&\ge m_{i_0j_0}(c_k-a_k).
\end{aligned}$$

La minoration consiste à **conserver le terme d’indice $j_0$ dans une somme à termes positifs ou nuls**.

### Q23
#### Solution

Choisissons $i_1$ réalisant $c_{k+1}$ et $j_1$ réalisant $a_k$ dans les colonnes respectives. Cette fois,

$$\begin{aligned}
c_k-c_{k+1}&=\sum_{\ell=1}^n m_{i_1\ell}\bigl(c_k-m_{\ell j}^{(k)}\bigr)\\
&\ge m_{i_1j_1}(c_k-a_k).
\end{aligned}$$

**Le couple $(i_1,j_1)$ convient.**

### Q24
#### Solution

Posons $\Delta_k=c_k-a_k$. En additionnant Q22 et Q23, on trouve $\Delta_k-\Delta_{k+1}\ge (m_{i_0j_0}+m_{i_1j_1})\Delta_k$. Chaque coefficient de $M$ est au moins égal à $\varepsilon$, et $\Delta_k\ge 0$. Donc

$$\boxed{\beta_j^{(k+1)}-\alpha_j^{(k+1)}\le (1-2\varepsilon)\bigl(\beta_j^{(k)}-\alpha_j^{(k)}\bigr)}$$

### Q25
#### Solution

Toutes les puissances de $M$ sont stochastiques par Q15 et $M^0=I_n$. Les suites $(a_k)$ et $(c_k)$ sont donc à valeurs dans $[0,1]$ ; par Q21, la première croît et la seconde décroît. Elles convergent. Si $d$ est la limite de $\Delta_k$, Q24 entraîne $d\le(1-2\varepsilon)d$. Comme $\varepsilon>0$ et $d\ge 0$, on a $d=0$.

Notons $b_j$ la limite commune de $a_k$ et $c_k$. Pour tout $i$, l’encadrement de $m_{ij}^{(k)}$ entre ces deux nombres donne $m_{ij}^{(k)}\to b_j$. Ainsi

$$\boxed{M^k\longrightarrow B=\mathbf{1}_n(b_1,\ldots,b_n)}$$

Les limites sont positives ou nulles ; le passage à la limite dans la somme d’une ligne donne $\sum_j b_j=1$. **$B$ est stochastique et toutes ses lignes sont égales.**

### Q26
#### Solution

Par croissance du minimum de colonne à partir du rang $1$,

$$\boxed{b_j\ge\alpha_j^{(1)}=\min_i m_{ij}\ge\varepsilon>0}$$

### Q27
#### Solution

Notons $P^\infty=(b_1,\ldots,b_n)$. Par Q25, $P^{(0)}M^k$ tend vers $P^{(0)}B$. Or $B=\mathbf{1}_n P^\infty$ et $P^{(0)}\mathbf{1}_n=1$. Donc, pour toute distribution initiale,

$$\boxed{P^{(0)}M^k\longrightarrow P^\infty}$$

### Q28
#### Solution

En passant à la limite dans $M^{k+1}=M^kM$, on obtient $BM=B$. La lecture d’une ligne donne $P^\infty M=P^\infty$. Cette ligne est une distribution d’après Q25 ; Q20 établit l’unicité. Ainsi **$P^\infty$ est l’unique distribution de probabilité invariante par $M$**.

## Partie III — Le graphe du web

### III.A — Premier modèle de navigation sur le web

### Q29
#### Solution

Si $\lambda_i=0$, le surfeur reste sur $i$ avec probabilité $1$. Sinon il choisit l’une des $\lambda_i$ destinations, toutes distinctes de $i$, avec probabilité $1/\lambda_i$. La matrice de transition est donc bien **la matrice $A$ de coefficients**

$$a_{ij}=\begin{cases}
1 & \text{si }i=j\text{ et }\lambda_i=0,\\
1/\lambda_i & \text{si }i\to j,\\
0 & \text{sinon}.
\end{cases}$$

### III.B — L’algorithme PageRank

### III.B.1)

### Q30
#### Solution

La matrice $J_n/n$ est stochastique. La matrice $B$ est sa combinaison convexe avec $A$, donc elle est stochastique par Q16. De plus,

$$b_{ij}=(1-\alpha)a_{ij}+\frac{\alpha}{n}\ge\frac{\alpha}{n}>0.$$

Ainsi **$B$ est stochastique à coefficients strictement positifs**.

### Q31
#### Solution

Si $\lambda_i=0$, on a $a_{ii}=1$. La probabilité de rester vaut donc $b_{ii}=1-\alpha+\alpha/n$. La probabilité de quitter la page au pas suivant est

$$\boxed{1-b_{ii}=\alpha\frac{n-1}{n}}$$

### Q32
#### Solution

D’après Q27 et Q28 appliquées à $B$, la suite $QB^k$ converge, indépendamment de $Q$, vers l’unique distribution invariante $Q^\infty$. Ses coordonnées $\mu_j$ sont strictement positives par Q26. Posons

$$s_j=\sum_{i\to j}\frac{\mu_i}{\lambda_i}.$$

Dans la coordonnée $j$ de $Q^\infty B$, la partie uniforme apporte $\alpha/n$ puisque $\sum_i\mu_i=1$. La partie issue de $A$ comprend les liens entrants et, si $\lambda_j=0$, le maintien sur place. Ainsi

$$\mu_j=\frac{\alpha}{n}+(1-\alpha)\bigl(s_j+\mathbf{1}_{\{\lambda_j=0\}}\mu_j\bigr).$$

On obtient les deux expressions :

- si $\lambda_j>0$, $\displaystyle\boxed{\mu_j=\frac{\alpha}{n}+(1-\alpha)s_j}$ ;
- si $\lambda_j=0$, $\displaystyle\boxed{\mu_j=\frac1n+\frac{1-\alpha}{\alpha}s_j}$.

Dans les deux cas, chaque pertinence entrante $\mu_i$ intervient avec un coefficient strictement positif : c’est (i). À pertinence $\mu_i$ fixée, sa contribution est proportionnelle à $1/\lambda_i$, donc décroissante en $\lambda_i$ : c’est (ii). **Les coordonnées de $Q^\infty$ fournissent des pertinences.**

### III.B.2) Calcul de $B^k$

### Q33
#### Solution

```python
def puissance1(B, k):
    R = np.identity(B.shape[0])
    for _ in range(k):
        R = np.dot(B, R)
    return R
```

Après $r$ itérations, `R` vaut $B^r$, par récurrence à partir de l’identité. **Le résultat renvoyé est $B^k$, y compris pour $k=0$.**

### Q34
#### Solution

```python
def puissance2(B, k):
    if k == 0:
        return np.identity(B.shape[0])
    if k == 1:
        return B
    C = puissance2(np.dot(B, B), k // 2)
    if k % 2 == 0:
        return C
    return np.dot(B, C)
```

Pour $k\ge 2$, l’exposant de l’appel récursif est strictement plus petit. En posant $q=\lfloor k/2\rfloor$, le résultat intermédiaire est $C=(B^2)^q$. Il vaut $B^k$ si $k=2q$ et doit être multiplié à gauche par $B$ si $k=2q+1$. Les cas de base étant corrects, **la fonction calcule $B^k$**.

### Q35
#### Solution

`puissance1` effectue **exactement $k$ appels** à `np.dot`, quel que soit $B$. À $p$ fixé, le minimum est donc $2^p$ et le maximum $2^{p+1}-1$.

Pour `puissance2`, il y a $p$ divisions entières par $2$ avant d’atteindre $1$, donc $p$ carrés. Chaque exposant impair rencontré avant $1$ ajoute un produit. Notons $s_2(k)$ le nombre de chiffres $1$ de $k$ en base deux. Chaque division enlève le dernier chiffre, et le $1$ de tête est traité sans produit. Le nombre d’appels vaut donc

$$\boxed{N_2(k)=p+s_2(k)-1}$$

À $p$ fixé, le **meilleur cas** est $k=2^p$, avec **$p$ appels** ; le **pire cas** est $k=2^{p+1}-1$, avec **$2p$ appels**. Ces nombres correspondent au test `k == 1` de Q34 ; sans ce test, cette même fonction ferait deux produits supplémentaires au rang $1$.

## Bilan

L’existence d’une distribution invariante ne garantit pas la convergence depuis un sommet fixé : la pyramide tronquée l’illustre. En revanche, la stricte positivité d’une matrice stochastique force les extrêmes de chaque colonne de ses puissances à se rejoindre. La ligne limite commune est l’unique distribution invariante. Le terme uniforme de PageRank assure précisément cette positivité, et l’exponentiation rapide ramène le nombre de produits matriciels à un ordre logarithmique en l’exposant.

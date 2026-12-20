# BCE ECG — Maths approfondies (ESSEC-HEC) 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b33088d1f2f143781d2da807b4103c8dc4936a4d#diff-9783d4ecf15fd36e9c4e245befccae7b8fc1a7176a41fd8bb511e07364865b86) |
| Révision | Claude Fable 5.2 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/e8fbe5c96e4fca7839c4a680d970dcbbf97ef6a8#diff-9783d4ecf15fd36e9c4e245befccae7b8fc1a7176a41fd8bb511e07364865b86) |

## Présentation du sujet

Comment reconnaître une matrice de Hadamard dans un problème de probabilités ou d’optimisation ? Dans les trois parties de cette épreuve de quatre heures, sans calculatrice, le même calcul revient. Le produit scalaire de deux colonnes de signes compte les accords entre leurs coefficients et retranche les désaccords.

- **Partie I (Q1 à Q14).** Les opérations sur les lignes et les colonnes permettent d’étudier les tailles possibles, puis de construire et de tester des matrices en Python.
- **Partie II (Q15 à Q22).** Sur un univers fini, on cherche combien de variables non constantes peuvent être indépendantes deux à deux. Le cas où la borne est atteinte fait intervenir une matrice carrée.
- **Partie III (Q23 à Q35).** On minimise et on maximise la somme des valeurs absolues des coefficients d’une matrice orthogonale. Les cas d’égalité relient ces extrema à la première partie.

Les 35 questions sont de longueur très inégale. On peut consacrer une heure à la première partie, puis environ une heure et demie à chacune des deux suivantes. La Q22, avec ses sept étapes, demande à elle seule un temps de recherche conséquent. En cas de blocage, les Q23 à Q28 se traitent indépendamment à partir des définitions.

## Partie I — Existence des matrices de Hadamard

Une matrice de Hadamard est carrée, à coefficients dans $\{-1,1\}$, avec des colonnes deux à deux orthogonales. Pour exploiter cette définition sur les lignes, on commence par la traduire en une égalité matricielle.

On suppose qu’il existe une matrice de Hadamard $H$ d’ordre $n\ge 2$.

### Q1

> [!INDICATION]
> Repérer la position de l’unique coefficient égal à $1$ dans la colonne $j$ de $P$.

> [!INDICATION]
> Pour la transposée, transformer la condition $j=\sigma(i)$ en une condition sur $i$.

#### Solution

Si $P$ est associée à la permutation $\sigma$, sa colonne $j$ est le vecteur $e_{\sigma(j)}$ de la base canonique.

Comme $\sigma$ est bijective, ces colonnes forment une base orthonormée. Ainsi ${}^tP P=I_n$ et **$P$ est orthogonale**.

De plus, $({}^tP)_{i,j}=\delta_{j,\sigma(i)}$. Ce coefficient vaut $1$ exactement lorsque $i=\sigma^{-1}(j)$, et $0$ sinon. **La transposée est la matrice de permutation associée à $\sigma^{-1}$.**

### Q2

> [!INDICATION]
> Distinguer les coefficients diagonaux de ${}^tQ Q$ des autres. Que mesure chacun d’eux ?

#### Solution

Notons $q_j$ la colonne $j$ de $Q$. Le coefficient d’indices $(i,j)$ de ${}^tQ Q$ vaut $\langle q_i,q_j\rangle$.

Si $Q$ est de Hadamard, les coefficients hors diagonale du produit sont nuls. Chaque entrée de $Q$ a pour carré $1$, donc chaque colonne a pour norme au carré $n$. Ainsi ${}^tQ Q=nI_n$.

Réciproquement, si ${}^tQ Q=nI_n$, les colonnes sont deux à deux orthogonales. Si de plus $Q_{i,j}^2=1$ pour tous $i,j$, les entrées sont toutes égales à $1$ ou à $-1$. **Ces deux conditions caractérisent donc les matrices de Hadamard.**

> [!PIEGE]
> L’égalité matricielle seule fixe les normes et les produits scalaires. Par exemple, $\sqrt n\,I_n$ la vérifie alors qu’elle contient des zéros pour $n\ge 2$.

### Q3

> [!INDICATION]
> Déduire de la Q2 un inverse à gauche de $H$ et utiliser le fait que $H$ est carrée.

#### Solution

D’après la Q2, $\frac1n\,{}^tH$ est un inverse à gauche de $H$. Comme $H$ est carrée, c’est aussi son inverse à droite. On en déduit

$$
\boxed{H\,{}^tH=nI_n}.
$$

Les coefficients de ${}^tH$ sont encore des signes. Par la Q2, **${}^tH$ est de Hadamard**.

> [!METHODE]
> On peut désormais appliquer aux lignes toute propriété des colonnes démontrée à partir de la définition. En particulier, deux lignes distinctes sont orthogonales.

### Q4

> [!INDICATION]
> Examiner séparément l’effet sur les coefficients et l’effet sur les produits scalaires.

> [!INDICATION]
> Pour $R=P$ ou $R=D$, calculer les deux produits de la Q2 associés à $RH$ et $HR$.

#### Solution

Par la Q1, $P$ est orthogonale. Il en va de même pour $D$, car ${}^tD=D$ et $D^2=I_n$. Pour $R\in\{P,D\}$, la Q2 donne

$$
\begin{aligned}
{}^t(RH)(RH)&={}^tH\,{}^tR R H\\
&=nI_n,\\
{}^t(HR)(HR)&={}^tR\,{}^tH H R\\
&=n\,{}^tR R\\
&=nI_n.
\end{aligned}
$$

Multiplier par $P$ permute les lignes à gauche et les colonnes à droite. Multiplier par $D$ change les signes de certaines lignes à gauche et de certaines colonnes à droite. Les coefficients restent donc dans $\{-1,1\}$.

Par la Q2, **les quatre matrices $PH$, $DH$, $HP$ et $HD$ sont de Hadamard**.

### Q5

> [!INDICATION]
> Choisir le signe de chaque colonne d’après son premier coefficient.

#### Solution

Prenons $D$ diagonale de coefficients $D_{j,j}=H_{1,j}$. D’après la Q4, $S=HD$ est de Hadamard et, pour tout $j$,

$$
\boxed{S_{1,j}=H_{1,j}^2=1}.
$$

### Q6

> [!INDICATION]
> Calculer le produit scalaire d’une ligne avec la première ligne obtenue en Q5.

#### Solution

Par la Q3, chaque ligne de $S$ après la première est orthogonale à celle-ci. Si elle contient $p$ coefficients égaux à $1$, son produit scalaire avec la première ligne est donc

$$
p-(n-p)=0.
$$

Ainsi $n=2p$. **L’entier $n$ est pair** et chaque ligne après la première contient autant de $1$ que de $-1$.

### Q7

> [!INDICATION]
> Développer le produit sous la somme et reconnaître trois produits scalaires de lignes.

#### Solution

Pour $i,m\ge 2$ distincts, les lignes de rangs $1,i,m$ de $S$ sont deux à deux orthogonales par la Q3. La première étant constante égale à $1$, on obtient

$$
\begin{aligned}
\sum_{k=1}^n(S_{i,k}+1)(S_{m,k}+1)
&=\sum_{k=1}^n S_{i,k}S_{m,k}+\sum_{k=1}^n S_{i,k}+\sum_{k=1}^n S_{m,k}+n\\
&=\boxed{n}.
\end{aligned}
$$

### Q8

> [!INDICATION]
> Quelles valeurs peut prendre un terme de la somme de la Q7 ? Vérifier quand il est possible de choisir les deux indices.

#### Solution

Si $n>2$, appliquons la Q7 aux deuxième et troisième lignes de la matrice de la Q5. Chaque facteur vaut $0$ ou $2$. La somme vaut donc quatre fois le nombre de colonnes où les deux lignes portent un $1$.

Comme cette somme vaut $n$, on conclut, en tenant compte du cas $n=2$,

$$
\boxed{n=2\ \text{ou}\ 4\mid n}.
$$

> [!PIEGE]
> Deux lignes distinctes en plus de la première sont nécessaires. La matrice d’ordre $2$ construite en Q12 montre que cette exception est réelle.

### Q9

> [!INDICATION]
> La première ligne de la Q5 reste inchangée par permutation des colonnes. Pour classer ces colonnes, regarder ensemble les signes des deuxième et troisième lignes.

#### Solution

Pour $n>2$, partons de $S$ obtenue en Q5. Une permutation des colonnes regroupe les couples $(S_{2,j},S_{3,j})$ dans l’ordre suivant.

$$
(1,1),\quad (1,-1),\quad (-1,1),\quad (-1,-1).
$$

Par la Q4, la matrice reste de Hadamard. Ses trois premières lignes ont donc **la forme demandée**, chaque signe du tableau étant répété sur tout son bloc.

$$
\begin{array}{c|c|c|c}
1&1&1&1\\
1&1&-1&-1\\
1&-1&1&-1
\end{array}
$$

### Q10

> [!INDICATION]
> Nommer les quatre effectifs et traduire l’orthogonalité de chacune des trois paires de lignes.

> [!INDICATION]
> Ajouter les équations deux à deux pour éliminer deux effectifs à chaque fois.

#### Solution

Soient $a,b,c,d$ les largeurs successives des quatre blocs. Les produits scalaires des lignes de rangs $(1,2)$, $(1,3)$ et $(2,3)$ donnent respectivement

$$
\begin{cases}
a+b-c-d=0,\\
a-b+c-d=0,\\
a-b-c+d=0.
\end{cases}
$$

En ajoutant ces équations deux à deux, on obtient successivement $a=d$, $a=c$ et $a=b$. La somme des quatre largeurs vaut $n$. **Chaque bloc a donc $n/4$ colonnes** et $4\mid n$.

> [!METHODE]
> Dans la Q8, on comptait les colonnes du premier bloc. Ici, les trois produits scalaires déterminent les quatre effectifs dès qu’on ajoute la contrainte sur leur somme.

### Q11

> [!INDICATION]
> Une colonne est repérée par le numéro du bloc de colonnes et la position dans ce bloc.

> [!INDICATION]
> Dans le produit scalaire de deux colonnes, sommer d’abord sur les $k$ lignes d’un même bloc.

#### Solution

Dans $A\otimes B$, notons $C_{j,s}$ la colonne de rang $(j-1)k+s$. Les indices vérifient $1\le j\le n$ et $1\le s\le k$.

Pour $1\le i\le n$ et $1\le r\le k$, le coefficient de rang $(i-1)k+r$ est $A_{i,j}B_{r,s}$, donc vaut $\pm1$.

D’après la Q2 appliquée à $A$ et à $B$,

$$
\begin{aligned}
\langle C_{j,s},C_{j',s'}\rangle
&=\sum_{i=1}^n\sum_{r=1}^k A_{i,j}B_{r,s}A_{i,j'}B_{r,s'}\\
&=\left(\sum_{i=1}^n A_{i,j}A_{i,j'}\right)
  \left(\sum_{r=1}^k B_{r,s}B_{r,s'}\right)\\
&=nk\,\delta_{j,j'}\delta_{s,s'}.
\end{aligned}
$$

Le produit est nul dès que les colonnes sont distinctes. **$A\otimes B$ est donc de Hadamard d’ordre $nk$.**

> [!METHODE]
> La factorisation vient de l’indépendance des indices de sommation. Elle traite aussi le cas de deux colonnes distinctes à l’intérieur d’un même bloc.

### Q12

> [!INDICATION]
> Construire d’abord deux colonnes orthogonales de longueur $2$. Chercher ensuite comment doubler l’ordre grâce à la Q11.

#### Solution

La matrice

$$
H_1=\begin{pmatrix}1&1\\1&-1\end{pmatrix}
$$

est de Hadamard car ses colonnes sont orthogonales et ses entrées valent $\pm1$. Si $H_m$ est de Hadamard d’ordre $2^m$, la Q11 montre que

$$
\begin{aligned}
H_{m+1}&=H_1\otimes H_m\\
&=\begin{pmatrix}H_m&H_m\\H_m&-H_m\end{pmatrix}
\end{aligned}
$$

est de Hadamard d’ordre $2^{m+1}$. Par récurrence, **il existe une matrice de Hadamard d’ordre $2^m$ pour tout $m\ge 1$**.

> [!PIEGE]
> La Q8 donne une condition nécessaire. La récurrence de la Q12 prouve l’existence pour les puissances de deux seulement.

### Q13

> [!INDICATION]
> Respecter l’ordre des contrôles du sujet. Un coefficient incorrect doit être repéré avant tout test d’orthogonalité.

> [!INDICATION]
> La tranche `M[:, j]` représente la colonne d’indice `j`. Parcourir chaque paire de colonnes distinctes une seule fois.

#### Solution

```python
import numpy as np

def test_hadamard(M):
    n, p = np.shape(M)
    if n != p:
        return -2
    else:
        for i in range(0, n):
            for j in range(0, p):
                if abs(M[i, j]) != 1:
                    return -1
        for j in range(0, n - 1):
            for k in range(j + 1, n):
                if np.dot(M[:, j], M[:, k]) != 0:
                    return 0
    return 1
```

Une fois la forme carrée et les coefficients vérifiés, les deux dernières boucles testent toutes les paires $j<k$. Les coefficients étant entiers, chaque produit scalaire est calculé exactement, ce qui rend fiable la comparaison à $0$.

Le programme atteint donc le dernier `return 1` exactement pour les matrices de Hadamard.

> [!PIEGE]
> Commencer la boucle sur `k` à `j` conduirait à comparer une colonne à elle-même. Son produit scalaire avec elle-même vaut $n$.

### Q14

> [!INDICATION]
> **(a)** Après `j` tirages, exprimer le nombre de $-1$ à partir de `j` et de `nb_un`. Examiner ce qui reste à écrire lorsque l’un des deux effectifs atteint la moitié de la ligne.

> [!INDICATION]
> **(b)** Placer le test après la construction de toutes les lignes et distinguer la sortie en cas de succès de la sortie après épuisement des essais.

#### Solution

On reprend `np` et `test_hadamard` de la Q13.

```python
import numpy.random as rd

def rand_hadam(m, Nmax):
    n = 4*m
    for tst in range(0, Nmax):
        matpm = np.ones((n, n), dtype=int)
        for i in range(1, n):
            nb_un = 0
            j = 0
            while 2*nb_un < n and 2*(j - nb_un) < n:
                val = rd.randint(0, 2)
                nb_un += val
                matpm[i, j] = 2*val - 1
                j = j + 1
            if 2*nb_un == n:
                for k in range(j, n):
                    matpm[i, k] = -1
        if test_hadamard(matpm) == 1:
            return matpm
    return np.zeros((n, n), dtype=int)
```

**(a)** La première ligne reste égale à $1$. Pour les suivantes, `val` vaut $1$ exactement quand le signe tiré est positif. Après `j` tirages, les deux effectifs sont donc `nb_un` et `j - nb_un`.

L’un atteint $n/2$ au plus tard après $n-1$ tirages. Si ce sont les $1$, on complète par des $-1$. Dans l’autre cas, les $1$ déjà en place conviennent.

**(b)** Chaque essai porte sur une nouvelle matrice. Le premier succès provoque le retour immédiat de cette matrice. Après `Nmax` échecs, la fonction renvoie la matrice nulle d’ordre $4m$.

> [!PIEGE]
> Une ligne équilibrée est orthogonale à la première. Deux lignes équilibrées peuvent pourtant être identiques, ce qui rend indispensable le test de la matrice entière.

## Partie II — Variables aléatoires deux à deux indépendantes sur un espace probabilisé fini

On associe à chaque variable la liste de ses valeurs sur les $n$ issues. Le bon produit scalaire doit tenir compte du poids de chacune. On pourra alors traduire des égalités d’espérances en relations d’orthogonalité et compter les vecteurs obtenus.

On écrit $\Omega=\{\omega_1,\ldots,\omega_n\}$ et $p_k=\mathbb P(\{\omega_k\})$. Par hypothèse, chaque $p_k$ est strictement positif. On note $u_0=(1,\ldots,1)$.

### Q15

> [!INDICATION]
> Dans l’étude de $\langle u,u\rangle$, repérer précisément où intervient l’hypothèse sur les probabilités des événements non vides.

#### Solution

L’application $(u,v)\mapsto \sum_{k=1}^n p_ku_kv_k$ est symétrique et linéaire en chaque variable par distributivité. De plus,

$$
\begin{aligned}
\langle u,u\rangle&=\sum_{k=1}^n p_k u_k^2\\
&\ge 0.
\end{aligned}
$$

La somme est nulle si et seulement si chaque terme est nul. Comme $p_k>0$ pour tout $k$, cela équivaut à $u=0$. **On a donc un produit scalaire sur $\mathbb R^n$.**

### Q16

> [!INDICATION]
> Écrire la moyenne et la variance après une transformation affine. Commencer par l’équation qui ne dépend pas de la translation.

> [!INDICATION]
> Justifier que la variance initiale est strictement positive et tenir compte du signe imposé à $a_i$.

#### Solution

Posons $\mu_i=\mathbb E(Z_i)$ et $\sigma_i=\sqrt{\mathbb V(Z_i)}$. Par transfert, $\mathbb V(Z_i)$ est la somme des termes $(z-\mu_i)^2\,\mathbb P(Z_i=z)$ pour $z\in Z_i(\Omega)$. Ces termes sont positifs ou nuls.

Comme $Z_i$ prend au moins deux valeurs, l’une d’elles diffère de $\mu_i$. Elle est prise avec une probabilité strictement positive, puisque tout événement non vide est de probabilité non nulle. Ainsi $\sigma_i>0$.

La linéarité de l’espérance et la formule de la variance d’une transformation affine donnent les conditions équivalentes

$$
\begin{cases}
a_i\mu_i+b_i=0,\\
a_i^2\sigma_i^2=1.
\end{cases}
$$

Puisque $a_i>0$, la seconde équation fixe $a_i$, puis la première fixe $b_i$. L’unique solution est

$$
\boxed{(a_i,b_i)=\left(\frac1{\sigma_i},-\frac{\mu_i}{\sigma_i}\right)}.
$$

On a donc $X_i=(Z_i-\mu_i)/\sigma_i$. On note $x_i$ le vecteur de ses valeurs sur $\Omega$.

### Q17

> [!INDICATION]
> Écrire l’espérance comme une somme sur les issues, même si certaines donnent la même valeur de la variable.

#### Solution

Notons $v_k=V(\omega_k)$ et $w_k=W(\omega_k)$. La probabilité $\mathbb P(V=x)$ est la somme des $p_k$ sur les issues où $V$ prend la valeur $x$. Chaque issue est comptée pour une seule valeur. En regroupant les termes dans la définition de l’espérance, on obtient

$$
\begin{aligned}
\mathbb E(V)&=\sum_{x\in V(\Omega)}x\,\mathbb P(V=x)\\
&=\sum_{k=1}^n p_k v_k\cdot 1\\
&=\boxed{\langle v,u_0\rangle}.
\end{aligned}
$$

La variable $VW$ vaut $v_kw_k$ en $\omega_k$. Le même calcul donne donc

$$
\begin{aligned}
\mathbb E(VW)&=\sum_{k=1}^n p_k v_k w_k\\
&=\boxed{\langle v,w\rangle}.
\end{aligned}
$$

### Q18

> [!INDICATION]
> Appliquer la Q17 à une variable centrée réduite, à son carré, puis au produit de deux variables distinctes.

> [!INDICATION]
> Pour une paire donnée, que devient l’indépendance après deux transformations affines séparées ?

#### Solution

La Q16 donne $\mathbb E(X_i)=0$ et $\mathbb V(X_i)=1$, donc $\mathbb E(X_i^2)=1$.

Pour $i\ne j$, les variables $Z_i$ et $Z_j$ sont indépendantes. Leurs transformées affines respectives $X_i$ et $X_j$ le sont donc aussi. Ainsi $\mathbb E(X_iX_j)=\mathbb E(X_i)\mathbb E(X_j)=0$.

La Q17 donne alors, pour $i\ne j$,

$$
\boxed{\begin{aligned}
\langle x_i,u_0\rangle&=0,\\
\langle x_i,x_i\rangle&=1,\\
\langle x_i,x_j\rangle&=0.
\end{aligned}}
$$

> [!PIEGE]
> Le produit scalaire nul des vecteurs centrés exprime une covariance nulle. En général, cette propriété ne suffit pas à prouver l’indépendance.

### Q19

> [!INDICATION]
> Penser à inclure le vecteur constant dans la famille dont on cherche à borner la taille.

#### Solution

Comme $\langle u_0,u_0\rangle=\sum_k p_k=1$, la Q18 montre que $(u_0,x_1,\ldots,x_\ell)$ est une famille orthonormée. Elle est libre dans $\mathbb R^n$, donc compte au plus $n$ vecteurs. L’hypothèse $\ell\ge 2$ donne l’autre borne,

$$
\boxed{3\le \ell+1\le n}.
$$

### Q20

> [!INDICATION]
> **(a)** Interpréter les deux sommes comme les composantes d’une application linéaire. Comparer la dimension de son domaine au nombre d’équations.

> [!INDICATION]
> **(b)** Étudier le noyau de $T$ à l’aide du nombre de racines d’un polynôme non nul.

> [!INDICATION]
> **(c)** Prescrire les valeurs du polynôme aux points $\alpha_k$ en utilisant le vecteur de la question (a).

#### Solution

**(a)** Posons $q_k=\mathbb P(Z=\alpha_k)$. L’application linéaire

$$
\begin{aligned}
L\colon\mathbb R^m&\longrightarrow\mathbb R^2\\
\beta&\longmapsto
\left(\sum_{k=1}^m q_k\beta_k,\ \sum_{k=1}^m q_k\alpha_k\beta_k\right)
\end{aligned}
$$

est de rang au plus $2$. Par la formule du rang, $\dim\ker L\ge m-2>0$. Il existe donc **un vecteur $\beta$ non nul qui annule les deux sommes**.

**(b)** L’évaluation en chaque $\alpha_k$ est linéaire, donc $T$ est linéaire. Tout polynôme de son noyau est de degré au plus $m-1$ et s’annule aux $m$ points distincts $\alpha_1,\ldots,\alpha_m$. Il est donc nul.

L’application $T$ est injective entre deux espaces de même dimension $m$. **C’est un isomorphisme.**

**(c)** Prenons $Q=T^{-1}(\beta)$, de degré au plus $m-1$. Par transfert et par (a),

$$
\begin{aligned}
\mathbb E(Q(Z))&=\sum_{k=1}^m q_k\beta_k\\
&=0,\\
\mathbb E(Q(Z)Z)&=\sum_{k=1}^m q_k\alpha_k\beta_k\\
&=0.
\end{aligned}
$$

Un des $\beta_k$ est non nul et la valeur $\alpha_k$ correspondante est atteinte par $Z$. Ainsi **$Q(Z)(\Omega)\ne\{0\}$**.

> [!METHODE]
> Les conditions portent sur les valeurs du polynôme aux points du support. En choisissant d’abord ces valeurs, on résout un système linéaire à deux équations sans avoir à calculer les coefficients du polynôme.

### Q21

> [!INDICATION]
> **(a)** Pour chaque indice compté par $r$, utiliser la Q20 pour enrichir la famille de la Q19.

> [!INDICATION]
> Distinguer les produits de deux fonctions d’une même variable de ceux qui font intervenir deux indices différents.

> [!INDICATION]
> **(b)** Comparer $r$ au nombre total de variables avant d’utiliser la borne de (a).

#### Solution

**(a)** Soit $J=\{i\in\{1,\ldots,\ell\}\mid \#X_i(\Omega)>2\}$, de cardinal $r$. Pour $i\in J$, la variable $X_i$ est centrée et prend plus de deux valeurs. Par la Q20, il existe $Y_i=Q_i(X_i)$ dont le vecteur des valeurs $y_i$ est non nul et vérifie, par la Q17,

$$
\begin{aligned}
\langle y_i,u_0\rangle&=\mathbb E(Y_i)=0,\\
\langle y_i,x_i\rangle&=\mathbb E(Y_iX_i)=0.
\end{aligned}
$$

Pour $j\ne i$, l’indépendance de $X_i$ et $X_j$ se conserve lorsqu’on applique une fonction à chacune des variables. Comme $Y_i$ est centrée, on a donc

$$
\begin{aligned}
\mathbb E(Y_iX_j)&=\mathbb E(Y_i)\mathbb E(X_j)=0,\\
\mathbb E(Y_iY_j)&=\mathbb E(Y_i)\mathbb E(Y_j)=0\quad(j\in J).
\end{aligned}
$$

Ainsi, en ajoutant les $y_i$ à la famille de la Q19, on obtient $1+\ell+r$ vecteurs non nuls deux à deux orthogonaux. Ils sont libres dans $\mathbb R^n$, d’où

$$
\boxed{\ell+r\le n-1}.
$$

**(b)** Comme $r\le\ell$, on a $2r\le\ell+r\le n-1$. Ainsi

$$
\boxed{r\le\frac{n-1}{2}}.
$$

> [!PIEGE]
> Chaque $Y_i$ dépend de $X_i$. C’est la construction de la Q20 qui annule leur produit scalaire. L’indépendance ne sert qu’entre indices distincts.

### Q22

> [!INDICATION]
> **(a) et (b)** Que permet encore la borne de la Q21 lorsque $\ell=n-1$ ? Pour une variable à deux valeurs, former le polynôme unitaire de degré deux qui s’annule sur ces deux valeurs.

> [!INDICATION]
> **(c) à (e)** Lire les produits scalaires des lignes de $MD$, puis les normes de ses colonnes. Pour éliminer les poids $p_k$ dans une espérance, utiliser la variable $Y$ du sujet.

> [!INDICATION]
> **(f) et (g)** Calculer le troisième moment à l’aide du polynôme de (b). Comparer avec (e), puis, sous l’hypothèse uniforme, traduire une probabilité en proportion d’issues.

#### Solution

On suppose $\ell=n-1$, avec $n\ge 3$ par la Q19.

**(a)** La Q21 impose $r=0$. Chaque $X_i$ prend donc au plus deux valeurs. Comme sa variance vaut $1$, elle n’est pas constante. Ainsi

$$
\boxed{\#X_i(\Omega)=2}.
$$

**(b)** Puisque les deux valeurs ont des probabilités strictement positives, la relation $\theta_i\alpha_i+(1-\theta_i)\beta_i=0$ et l’ordre $\alpha_i>\beta_i$ imposent $\alpha_i>0>\beta_i$.

L’identité $(X_i-\alpha_i)(X_i-\beta_i)=0$ donne, en prenant l’espérance et en utilisant la Q16,

$$
\begin{aligned}
0&=\mathbb E(X_i^2)-(\alpha_i+\beta_i)\mathbb E(X_i)+\alpha_i\beta_i\\
&=1+\alpha_i\beta_i.
\end{aligned}
$$

En remplaçant $\beta_i$ dans la relation de centrage, on obtient $\theta_i\alpha_i^2=1-\theta_i$. Le signe de $\alpha_i$ donne

$$
\boxed{\begin{aligned}
\alpha_i&=\sqrt{\frac{1-\theta_i}{\theta_i}},\\
\beta_i&=-\frac1{\alpha_i}.
\end{aligned}}
$$

**(c)** Posons $A=MD$, avec $D_{j,j}=\sqrt{p_j}$. Le produit scalaire canonique des lignes $i$ et $k$ de $A$ vaut

$$
\sum_{j=1}^n p_j M_{i,j}M_{k,j}.
$$

C’est le produit scalaire pondéré des lignes correspondantes de $M$. Celles-ci sont $x_1,\ldots,x_{n-1},u_0$, orthonormées d’après la Q19.

Donc $A\,{}^tA=I_n$. La matrice $A$ étant carrée, ${}^tA$ est son inverse, d’où ${}^tA A=I_n$. **La matrice $MD$ est orthogonale.**

**(d)** La colonne $j$ de $A$ a pour norme au carré

$$
p_j\left(1+\sum_{k=1}^{n-1}X_k(\omega_j)^2\right)=1.
$$

En divisant par $p_j>0$, on reconnaît $Y(\omega_j)=1/p_j$. L’égalité vaut pour chaque issue, donc

$$
\boxed{Y=1+\sum_{k=1}^{n-1}X_k^2}.
$$

**(e)** Calculons de deux façons l’espérance du produit $X_iY$. Par la Q17 et la définition de $Y$,

$$
\begin{aligned}
\mathbb E(X_iY)&=\sum_{k=1}^n p_k X_i(\omega_k)\frac1{p_k}\\
&=\sum_{k=1}^n X_i(\omega_k).
\end{aligned}
$$

D’autre part, en utilisant (d), on trouve

$$
\mathbb E(X_iY)=\mathbb E(X_i)+\mathbb E(X_i^3)
+\sum_{\substack{1\le k\le n-1\\k\ne i}}\mathbb E(X_iX_k^2).
$$

Pour $k\ne i$, les variables $X_i$ et $X_k^2$ sont indépendantes. Chaque terme de la somme vaut donc $\mathbb E(X_i)\mathbb E(X_k^2)=0$. Comme $X_i$ est centrée, seul le troisième moment subsiste, d’où

$$
\boxed{\mathbb E(X_i^3)=\sum_{k=1}^n X_i(\omega_k)}.
$$

**(f)** Multiplions l’identité polynomiale de (b) par $X_i$ et prenons l’espérance. On trouve

$$
\begin{aligned}
\mathbb E(X_i^3)
&=(\alpha_i+\beta_i)\mathbb E(X_i^2)-\alpha_i\beta_i\mathbb E(X_i)\\
&=\alpha_i+\beta_i.
\end{aligned}
$$

Or la somme de (e) contient $m_i$ termes égaux à $\alpha_i$ et $n-m_i$ égaux à $\beta_i$. En identifiant les deux expressions puis en utilisant (b), il vient

$$
\begin{aligned}
(m_i-1)\alpha_i+(n-m_i-1)\beta_i&=0,\\
(m_i-1)\alpha_i^2&=n-m_i-1.
\end{aligned}
$$

Les deux valeurs sont atteintes, donc $1\le m_i\le n-1$. Si $m_i=1$, la dernière égalité impose $n=2$. Si $m_i=n-1$, elle impose $(n-2)\alpha_i^2=0$.

Ces deux cas sont exclus car $n\ge3$ et $\alpha_i>0$. Les deux bornes sur $m_i$ doivent être compatibles, ce qui donne successivement **(A3)** et **(A2)**,

$$
\boxed{\begin{aligned}
2&\le m_i\le n-2,\\
n&\ge4.
\end{aligned}}
$$

On peut donc diviser par $m_i-1$. En prenant la racine positive puis en utilisant $\theta_i=1/(1+\alpha_i^2)$ d’après (b), on obtient **(A1)**,

$$
\boxed{\begin{aligned}
\alpha_i&=\sqrt{\frac{n-m_i-1}{m_i-1}},\\
\theta_i&=\frac{m_i-1}{n-2}.
\end{aligned}}
$$

**(g) (a)** Si $p_j=1/n$ pour tout $j$, les $m_i$ issues donnant $\alpha_i$ ont une probabilité totale $m_i/n$. D’après (A1),

$$
\frac{m_i}{n}=\frac{m_i-1}{n-2}.
$$

Le produit en croix donne $2m_i=n$. Ainsi **$n$ est pair et $\theta_i=1/2$ pour tout $i$**.

**(g) (b)** La Q22(b) donne alors $\alpha_i=1$ et $\beta_i=-1$. La dernière ligne de $M$ est constante égale à $1$, donc toute la matrice est à coefficients dans $\{-1,1\}$.

Comme $D=I_n/\sqrt n$, la question (c) donne ${}^tM M=nI_n$. Par la Q2, **$M$ est une matrice de Hadamard**.

> [!METHODE]
> Multiplier la colonne $j$ par $\sqrt{p_j}$ fait apparaître $p_j$ dans chaque produit de deux coefficients de cette colonne. C’est ce qui permet de passer du produit scalaire pondéré au produit scalaire canonique.

> [!PIEGE]
> Le nombre $m_i$ compte des issues, alors que $\theta_i$ additionne leurs probabilités. L’égalité $\theta_i=m_i/n$ n’est justifiée qu’à l’étape (g) par l’hypothèse d’équiprobabilité.

## Partie III — Deux propriétés des matrices de Hadamard

On étudie d’abord l’existence des extrema dans un espace de coordonnées. Le minimum se lit ensuite ligne par ligne. Pour le maximum, on compare une matrice orthogonale à la matrice obtenue en gardant ses signes et en donnant la même valeur absolue à tous ses coefficients.

On suppose $n\ge 3$. On note $F(A)=\sum_{i,j}|A_{i,j}|$ et $S(A)$ la matrice des signes des coefficients de $A$, avec $\operatorname{sgn}(0)=1$. La norme matricielle est celle du produit scalaire de l’énoncé.

### Q23

> [!INDICATION]
> Pour une ligne $i$ fixée, énumérer les indices de $x$ utilisés quand $j$ parcourt les colonnes. Puis faire varier $i$.

#### Solution

Le coefficient d’indices $(i,j)$ de $\varphi(x)$ est $x_{(i-1)n+j}$, une fonction linéaire de $x$. **L’application $\varphi$ est donc linéaire.**

Pour chaque ligne $i$, les indices parcourus vont de $(i-1)n+1$ à $in$. Chaque entier de $1$ à $n^2$ apparaît ainsi exactement une fois. On a donc

$$
\begin{aligned}
\|\varphi(x)\|^2
&=\sum_{i=1}^n\sum_{j=1}^n x_{(i-1)n+j}^2\\
&=\sum_{k=1}^{n^2}x_k^2\\
&=\|x\|^2.
\end{aligned}
$$

Les normes étant positives ou nulles, **$\|\varphi(x)\|=\|x\|$**. Inversement, la lecture des lignes successives d’une matrice fournit son unique antécédent par $\varphi$.

### Q24

> [!INDICATION]
> Écrire le coefficient diagonal de rang $j$ de ${}^tA A$ comme un produit scalaire.

#### Solution

Le coefficient $({}^tA A)_{j,j}$ est le carré de la norme de la colonne $j$ de $A$. Par définition de la trace,

$$
\begin{aligned}
\operatorname{Tr}({}^tA A)
&=\sum_{j=1}^n\sum_{i=1}^n A_{i,j}^2\\
&=\boxed{\|A\|^2}.
\end{aligned}
$$

### Q25

> [!INDICATION]
> Pour la minoration, travailler sur une seule ligne et développer le carré de la somme des valeurs absolues.

> [!INDICATION]
> Pour la majoration, appliquer Cauchy-Schwarz à la liste de toutes les valeurs absolues et à une liste de $1$ de même longueur.

#### Solution

Pour chaque ligne $i$, on a

$$
\begin{aligned}
\left(\sum_{j=1}^n|A_{i,j}|\right)^2
&=\sum_{j=1}^n A_{i,j}^2+2\sum_{1\le j<k\le n}|A_{i,j}A_{i,k}|\\
&\ge\sum_{j=1}^n A_{i,j}^2.
\end{aligned}
$$

En prenant la racine carrée puis en sommant sur les lignes, on obtient la première inégalité. Pour la seconde, l’inégalité de Cauchy-Schwarz dans $\mathbb R^{n^2}$ donne

$$
\begin{aligned}
F(A)&\le\left(\sum_{i,j}1^2\right)^{1/2}
             \left(\sum_{i,j} A_{i,j}^2\right)^{1/2}\\
&=n\|A\|.
\end{aligned}
$$

Finalement,

$$
\boxed{\begin{aligned}
\sum_{i=1}^n\left(\sum_{j=1}^n A_{i,j}^2\right)^{1/2}
&\le F(A)\\
&\le n\left(\sum_{i,j} A_{i,j}^2\right)^{1/2}.
\end{aligned}}
$$

> [!METHODE]
> Conserver le développement du premier carré pour la Q30. Ses termes croisés sont tous positifs ou nuls, ce qui permettra de caractériser l’égalité.

### Q26

> [!INDICATION]
> Traduire l’orthogonalité en équations polynomiales sur les coordonnées, puis réunir les équations en une somme de carrés.

> [!INDICATION]
> Pour la borne, utiliser les Q23 et Q24 en prenant $A=\varphi(x)$.

#### Solution

Posons $A=\varphi(x)$ et considérons la fonction

$$
g(x)=\sum_{j,k}
\left(\sum_{i=1}^n A_{i,j} A_{i,k}-\delta_{j,k}\right)^2.
$$

Les coefficients de $A$ sont des coordonnées de $x$. Ainsi $g$ est une fonction polynomiale, donc continue.

La somme de carrés est nulle exactement lorsque ${}^tA A=I_n$. Comme $g$ est positive ou nulle, $\mathcal K_n=\{x\in\mathbb R^{n^2}\mid g(x)\le 0\}$ est un fermé.

Pour $x\in\mathcal K_n$, les Q23 et Q24 donnent

$$
\begin{aligned}
\|x\|^2&=\|A\|^2\\
&=\operatorname{Tr}(I_n)\\
&=n.
\end{aligned}
$$

Tous ces vecteurs ont donc pour norme $\sqrt n$. **L’ensemble $\mathcal K_n$ est fermé et borné.**

### Q27

> [!INDICATION]
> Faire entrer la valeur absolue de la différence sous la somme par une inégalité triangulaire.

> [!INDICATION]
> Majorer chaque différence de valeurs absolues par la valeur absolue de la différence. Quelle inégalité de la Q25 peut-on alors appliquer ?

#### Solution

Notons $A=\varphi(x)$ et $B=\varphi(y)$. Par l’inégalité triangulaire puis sa forme inverse,

$$
\begin{aligned}
|F(A)-F(B)|&\le\sum_{i,j}\bigl|\,|A_{i,j}|-|B_{i,j}|\,\bigr|\\
&\le \sum_{i,j}|A_{i,j}-B_{i,j}|\\
&=F(A-B).
\end{aligned}
$$

Par la Q25, $F(A-B)\le n\|A-B\|$. La linéarité et la conservation de la norme établies en Q23 donnent donc

$$
\boxed{|F(\varphi(x))-F(\varphi(y))|\le n\|x-y\|}.
$$

### Q28

> [!INDICATION]
> Rassembler les hypothèses du théorème des extrema pour la fonction $F\circ\varphi$. Vérifier aussi que l’ensemble sur lequel on l’applique contient un point.

#### Solution

L’inégalité de la Q27 entraîne la continuité de $F\circ\varphi$ sur $\mathbb R^{n^2}$. Par la Q26, $\mathcal K_n$ est fermé et borné. Il est non vide, car il contient l’antécédent de $I_n$ par $\varphi$.

Le théorème des extrema assure que $F\circ\varphi$ atteint son minimum et son maximum sur $\mathcal K_n$. Par la Q23, $\varphi(\mathcal K_n)=\mathcal O_n$. Ainsi **$F$ atteint ses deux extrema globaux sur $\mathcal O_n$**.

> [!PIEGE]
> Les bornes de la Q25 ne suffisent pas à garantir qu’il existe une matrice maximisante. Son existence interviendra dans le sens direct de la Q32.

### Q29

> [!INDICATION]
> Dans la minoration de la Q25, que vaut la norme d’une ligne de $Q$ ? Chercher une matrice simple atteignant la borne obtenue.

#### Solution

Si $Q\in\mathcal O_n$, alors ${}^tQ=Q^{-1}$, donc $Q\,{}^tQ=I_n$. Chaque ligne de $Q$ a pour norme $1$. La première inégalité de la Q25 donne ainsi $F(Q)\ge n$.

La matrice identité est orthogonale et vérifie $F(I_n)=n$. Par conséquent,

$$
\boxed{M_n^-=n}.
$$

### Q30

> [!INDICATION]
> Revenir aux termes croisés de la Q25. L’égalité après sommation laisse-t-elle une marge sur une seule ligne ?

> [!INDICATION]
> Utiliser l’orthogonalité des lignes pour relier les positions des coefficients non nuls d’une ligne à l’autre.

#### Solution

La somme des valeurs absolues sur chaque ligne est au moins $1$ par les Q25 et Q29. Si $F(Q)=n$, elle vaut donc $1$ sur chaque ligne. Dans le développement de la Q25, tous les produits $|Q_{i,j}Q_{i,k}|$ pour $j<k$ sont alors nuls.

Il y a donc au plus un coefficient non nul par ligne, et il y en a exactement un, égal à $\pm1$, puisque la ligne est de norme $1$. Deux lignes ne peuvent avoir leur coefficient non nul dans la même colonne, car leur produit scalaire vaudrait alors $\pm1$. Chaque colonne est donc utilisée une fois.

Les solutions sont **les matrices de permutation signées**,

$$
\boxed{Q=DP},
$$

où $P$ est une matrice de permutation et $D$ une matrice diagonale à coefficients diagonaux dans $\{-1,1\}$. Réciproquement, une telle matrice a des colonnes orthonormées et exactement $n$ coefficients de valeur absolue $1$, tous les autres étant nuls. Elle convient donc.

### Q31

> [!INDICATION]
> Développer le carré de la norme de la différence. Que vaut le produit d’un réel par son signe, y compris lorsque ce réel est nul ?

#### Solution

Chaque coefficient de $S(Q)$ vaut $\pm1$, donc $\|S(Q)\|^2=n^2$. D’après la Q24, $\|Q\|^2=n$.

Enfin, puisque $a\operatorname{sgn}(a)=|a|$ pour tout réel $a$, on a $\langle Q,S(Q)\rangle=F(Q)$. Il vient

$$
\begin{aligned}
\left\|Q-\frac{S(Q)}{\sqrt n}\right\|^2
&=\|Q\|^2+\frac1n\|S(Q)\|^2-\frac2{\sqrt n}\langle Q,S(Q)\rangle\\
&=2n-\frac2{\sqrt n}F(Q).
\end{aligned}
$$

On en tire

$$
\boxed{F(Q)=n\sqrt n-\frac{\sqrt n}{2}
\left\|Q-\frac{S(Q)}{\sqrt n}\right\|^2}.
$$

> [!PIEGE]
> Le sujet fixe $\operatorname{sgn}(0)=1$. Même aux positions où $Q$ s’annule, le carré du coefficient de $S(Q)$ vaut donc $1$.

### Q32

> [!INDICATION]
> Pour le sens direct, choisir une matrice qui atteint le maximum et interpréter l’annulation du carré de la Q31.

> [!INDICATION]
> Pour la réciproque, partir d’une matrice de Hadamard et ramener ses colonnes à la norme $1$.

#### Solution

Le carré de la Q31 est positif ou nul pour toute matrice orthogonale. Ainsi

$$
\boxed{M_n^+\le n\sqrt n}.
$$

Si l’égalité a lieu, choisissons, grâce à la Q28, $Q\in\mathcal O_n$ telle que $F(Q)=n\sqrt n$. La Q31 impose $S(Q)=\sqrt n\,Q$. Les colonnes de $S(Q)$ sont donc orthogonales et ses coefficients valent $\pm1$. C’est une matrice de Hadamard.

Réciproquement, si $H$ est de Hadamard d’ordre $n$, la Q2 montre que $Q=H/\sqrt n$ est orthogonale. Ses $n^2$ coefficients ont tous pour valeur absolue $1/\sqrt n$. On a ainsi $F(Q)=n\sqrt n$.

**L’égalité a donc lieu si et seulement s’il existe une matrice de Hadamard d’ordre $n$.**

### Q33

> [!INDICATION]
> Revenir à la restriction sur l’ordre obtenue en Q8 et vérifier l’hypothèse sur $n$ en début de partie.

#### Solution

Ici $n\ge3$. Si $4$ ne divise pas $n$, la Q8 exclut l’existence d’une matrice de Hadamard d’ordre $n$. Le cas d’égalité de la Q32 est donc impossible, d’où

$$
\boxed{M_n^+<n\sqrt n}.
$$

### Q34

> [!INDICATION]
> Comparer les trois normes des colonnes et calculer les trois produits scalaires. Factoriser ces derniers avant de discuter les cas.

> [!INDICATION]
> Évaluer $F$ sur les matrices obtenues. Pour quelle borne de $M_3^+$ ces exemples sont-ils utiles ?

#### Solution

Les trois colonnes de $U(\alpha,\beta)$ ont pour norme au carré $\alpha^2+2\beta^2$. Les produits scalaires des paires $(1,2)$ et $(1,3)$ valent $2\alpha\beta-\beta^2$. Celui de la paire $(2,3)$ vaut son opposé.

Ainsi $U(\alpha,\beta)$ est orthogonale si et seulement si

$$
\begin{cases}
\alpha^2+2\beta^2=1,\\
\beta(2\alpha-\beta)=0.
\end{cases}
$$

Si $\beta=0$, on trouve $\alpha=\pm1$. Si $\beta=2\alpha$, il vient $9\alpha^2=1$. Les quatre couples sont donc

$$
\boxed{(1,0),\quad(-1,0),\quad
\left(\frac13,\frac23\right),\quad
\left(-\frac13,-\frac23\right)}.
$$

La somme $F(U)=3|\alpha|+6|\beta|$ vaut $3$ pour les deux premiers couples et $5$ pour les deux derniers. Cette dernière valeur est donc atteinte sur $\mathcal O_3$. Avec la Q33, on obtient

$$
\boxed{5\le M_3^+<3\sqrt 3}.
$$

> [!PIEGE]
> Les quatre matrices trouvées épuisent les possibilités dans la famille proposée. Pour conclure que $5$ est le maximum sur tout $\mathcal O_3$, il faudrait encore majorer $F$ par $5$ sur cet ensemble.

### Q35

> [!INDICATION]
> **(a)** Compter les indices où les signes diffèrent et utiliser la parité de $n$.

> [!INDICATION]
> **(b)** Intercaler le produit scalaire $\langle u,y\rangle$, puis appliquer Cauchy-Schwarz à chaque différence et à la somme des deux majorants.

> [!INDICATION]
> **(c) et (d)** Repérer deux colonnes de $S(Q)$ qui empêchent cette matrice d’être de Hadamard. Après normalisation, les comparer aux colonnes de $Q$ de mêmes indices, puis revenir à la Q31.

#### Solution

On suppose $n$ pair.

**(a)** Soit $d$ le nombre d’indices où $x_i\ne y_i$. Les coordonnées de chaque vecteur valent $\pm1$. Le produit $x_i y_i$ vaut donc $-1$ en cas de désaccord et $1$ en cas d’accord.

Ainsi $\langle x,y\rangle=n-2d$. C’est un entier pair, non nul par hypothèse. Par conséquent,

$$
\boxed{|\langle x,y\rangle|\ge 2}.
$$

**(b)** Par bilinéarité,

$$
\langle x,y\rangle-\langle u,v\rangle
=\langle x-u,y\rangle+\langle u,y-v\rangle.
$$

Par l’inégalité triangulaire et celle de Cauchy-Schwarz, la valeur absolue de cette différence est majorée par $a+b$, où $a=\|x-u\|\|y\|$ et $b=\|u\|\|y-v\|$. Comme $(a-b)^2\ge0$, on a $(a+b)^2\le2(a^2+b^2)$. On en déduit

$$
\boxed{|\langle x,y\rangle-\langle u,v\rangle|
\le\sqrt{2\left(\|y\|^2\|x-u\|^2+\|u\|^2\|y-v\|^2\right)}}.
$$

**(c)** Notons $q_j$ et $s_j$ les colonnes de rang $j$ de $Q$ et de $S(Q)$.

La matrice des signes est carrée et à coefficients dans $\{-1,1\}$. Si elle n’est pas de Hadamard, deux colonnes distinctes $s_j,s_k$ ont un produit scalaire non nul. Par (a), sa valeur absolue est au moins $2$.

Posons $x=s_j/\sqrt n$ et $y=s_k/\sqrt n$. Ces vecteurs sont unitaires, tout comme $q_j$ et $q_k$. Par bilinéarité, $|\langle x,y\rangle|\ge 2/n$.

Puisque les deux colonnes choisies dans $Q$ sont orthogonales, (b) donne

$$
\begin{aligned}
\frac4{n^2}
&\le |\langle x,y\rangle-\langle q_j,q_k\rangle|^2\\
&\le 2\left(\|x-q_j\|^2+\|y-q_k\|^2\right)\\
&\le 2\sum_{h=1}^n\left\|q_h-\frac{s_h}{\sqrt n}\right\|^2.
\end{aligned}
$$

La somme est le carré de la norme matricielle de la différence, d’où

$$
\boxed{\left\|Q-\frac{S(Q)}{\sqrt n}\right\|^2\ge\frac2{n^2}}.
$$

**(d)** S’il n’existe aucune matrice de Hadamard d’ordre $n$, la minoration de (c) vaut pour tout $Q\in\mathcal O_n$. La Q31 donne alors

$$
\begin{aligned}
F(Q)&\le n\sqrt n-\frac{\sqrt n}{2}\cdot\frac2{n^2}\\
&=n\sqrt n-\frac1{n\sqrt n}.
\end{aligned}
$$

En prenant le maximum sur $\mathcal O_n$, on conclut que

$$
\boxed{M_n^+\le n\sqrt n-\frac1{n\sqrt n}}.
$$

> [!METHODE]
> L’ordre des opérations en (c) explique la constante finale. On utilise la parité sur les colonnes de signes, puis on divise chacune par $\sqrt n$. Le produit scalaire est alors divisé par $n$, et son carré par $n^2$.

## Bilan

Trois lectures du produit scalaire relient les parties.

- **Compter des signes.** Dans les Q6 à Q10, une ligne de $1$ transforme un produit scalaire en somme. Dans la Q35, le nombre de désaccords donne une borne dès que le produit scalaire est non nul.
- **Compter des vecteurs.** Dans les Q19 à Q21, le centrage et l’indépendance fournissent une famille orthogonale. Pour améliorer la borne sur sa taille, on cherche un vecteur supplémentaire pour chaque variable prenant au moins trois valeurs.
- **Étudier une égalité.** Dans la Q30, la somme des termes croisés s’annule. Dans la Q31, c’est une distance au carré qui mesure l’écart au majorant $n\sqrt n$. Dans les deux cas, revenir à la preuve de l’inégalité permet de reconnaître les matrices cherchées.

Pour reprendre le sujet sans aide, on peut construire la matrice d’ordre $4$ de la Q12, supprimer sa première ligne et lire les trois autres comme des variables sur quatre issues équiprobables. Vérifier leur indépendance deux à deux en comptant les couples de signes, puis calculer le produit des trois variables. Cet exemple permet de distinguer indépendance deux à deux et indépendance mutuelle.

# HEC Option scientifique — Mathématiques II 1997 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |

## Présentation du sujet

L’épreuve du 24 avril 1997 dure quatre heures. Une suite de prélèvements aléatoires modifie les proportions de deux types de bactéries. Le problème étudie la loi de la proportion de type A et le temps nécessaire pour qu’un seul type subsiste.

Après le préliminaire, la partie 1 traite par diagonalisation le cas de trois bactéries. La partie 2 utilise des espérances pour étudier un effectif quelconque, puis revient à l’exemple initial. Les repères du sujet figurent dans les solutions.

On note $N$ l’effectif d’un prélèvement et $k_0$ la valeur certaine de $X_0$. Les proportions initiales sont $p=k_0/N$ et $q=1-p$.

On écrit $F_n=X_n/N$ et $\pi_n(i)=\mathbb P(X_n=i)$.

## Préliminaire

### Q1
#### Solution

$X_n$ compte les bactéries de type A parmi les $N$ bactéries du $n$-ième prélèvement. Au départ, l’exemple donne $N=10$ et $k_0=4$.

Sachant que $X_n=k$, la proportion de type A reste $k/N$ pendant la multiplication. Le prélèvement sans remise dans une population finie relèverait exactement d’une loi hypergéométrique. L’effectif prélevé étant très petit devant celui de la population, on assimile les tirages à des tirages indépendants avec remise.

En comptant comme succès l’obtention du type A, $X_{n+1}$ compte les succès de $N$ épreuves de Bernoulli de même paramètre. Sa loi conditionnelle est donc

$$
\boxed{\mathcal B\left(N,\frac{k}{N}\right)}.
$$

**L’hypothèse (H)** signifie que, lorsque le dernier effectif de type A est connu, les effectifs antérieurs n’apportent aucune information supplémentaire sur la loi du prélèvement suivant.

## Partie 1

On prend $N=3$. Les coordonnées des vecteurs sont indexées par $0,1,2,3$ et $e_i$ désigne le vecteur de la base canonique d’indice $i$.

### Q2
#### Solution

**1)** Les lois $\mathcal B(3,0)$ et $\mathcal B(3,1)$ sont concentrées respectivement en 0 et en 3. Chacun de ces deux états est donc absorbant. Si l’on part de l’un d’eux, on y reste avec probabilité 1 à chaque rang par récurrence, donc à tous les rangs par intersection dénombrable.

**Si $k_0=0$, la suite est presque sûrement constante égale à 0. Si $k_0=3$, elle est presque sûrement constante égale à 3.**

Dans la suite de cette partie, $k_0=1$.

### Q3
#### Solution

**2)** La colonne d’indice $k$ de la matrice de transition donne, dans l’ordre des états d’arrivée, les probabilités de la loi $\mathcal B(3,k/3)$. Pour $k=1$, le terme d’indice $i$ vaut $\binom{3}{i}2^{3-i}/27$.

Pour $k=2$, l’échange des deux types inverse l’ordre des quatre probabilités. Les deux autres colonnes sont $e_0$ et $e_3$. Ainsi

$$
A=\frac1{27}
\begin{pmatrix}
27&8&1&0\\
0&12&6&0\\
0&6&12&0\\
0&1&8&27
\end{pmatrix}.
$$

Par la formule des probabilités totales, pour chaque état d’arrivée $i$,

$$
\pi_{n+1}(i)=\sum_{k=0}^3 A_{ik}\,\pi_n(k).
$$

En regroupant ces quatre égalités pour le vecteur colonne $U_n$ de la loi de $X_n$, on obtient

$$
\boxed{U_{n+1}=AU_n}.
$$

Les états de probabilité nulle ont un poids nul. Au rang zéro, $U_0=e_1$ et la colonne d’indice 1 donne bien la loi imposée à $X_1$.

### Q4
#### Solution

**3) a)** Soit $V=\begin{pmatrix}0&1&2&3\end{pmatrix}$. La composante d’indice $k$ du produit est l’espérance d’une variable de loi $\mathcal B(3,k/3)$, soit $k$. Ainsi

$$
\boxed{VA=V}.
$$

### Q5
#### Solution

**3) b)** Par définition de l’espérance,

$$
\begin{aligned}
\mathbb E(X_n)&=\sum_{i=0}^3 i\,\pi_n(i)\\
&=VU_n.
\end{aligned}
$$

Comme $VA=V$, la relation de Q3 entraîne $VU_{n+1}=VU_n$. Cette suite est constante, de valeur initiale $Ve_1=1$. Pour tout entier naturel $n$,

$$
\boxed{\mathbb E(X_n)=1}.
$$

### Q6
#### Solution

**4) a)** Les colonnes proposées s’écrivent $Y_2=e_0-3e_1+3e_2-e_3$ et $Y_3=e_0-e_1-e_2+e_3$. Par combinaison des colonnes de la matrice de Q3, il vient

$$
\begin{aligned}
AY_2&=\frac1{27}\begin{pmatrix}6\\-18\\18\\-6\end{pmatrix}\\
&=\boxed{\frac29Y_2},\\
AY_3&=\frac1{27}\begin{pmatrix}18\\-18\\-18\\18\end{pmatrix}\\
&=\boxed{\frac23Y_3}.
\end{aligned}
$$

### Q7
#### Solution

**4) b)** Les colonnes extrêmes de $A$ donnent $Ae_0=e_0$ et $Ae_3=e_3$. Ces deux vecteurs sont indépendants. Les sous-espaces propres associés à des valeurs propres distinctes étant en somme directe, Q6 fournit une base propre

$$
\boxed{(e_0,e_3,Y_2,Y_3)}.
$$

**La matrice est diagonalisable.** Ses valeurs propres, dans l’ordre de cette base, sont $1,1,2/9,2/3$.

### Q8
#### Solution

**4) c)** Posons $a_n=(2/3)^n$ et $b_n=(2/9)^n$. Les expressions de Q6 donnent la somme et la différence des deux vecteurs canoniques centraux,

$$
\begin{aligned}
e_1+e_2&=e_0+e_3-Y_3,\\
e_1-e_2&=\frac13(e_0-e_3-Y_2).
\end{aligned}
$$

On en déduit leurs décompositions dans la base propre,

$$
\begin{aligned}
e_1&=\frac23e_0+\frac13e_3-\frac16Y_2-\frac12Y_3,\\
e_2&=\frac13e_0+\frac23e_3+\frac16Y_2-\frac12Y_3.
\end{aligned}
$$

La puissance $A^n$ fixe $e_0$ et $e_3$. D’après Q6, on a aussi $A^nY_2=b_nY_2$ et $A^nY_3=a_nY_3$.

Les quatre images des vecteurs canoniques donnent, pour tout entier naturel $n$,

$$
\boxed{A^n=\frac16
\begin{pmatrix}
6&4-3a_n-b_n&2-3a_n+b_n&0\\
0&3(a_n+b_n)&3(a_n-b_n)&0\\
0&3(a_n-b_n)&3(a_n+b_n)&0\\
0&2-3a_n+b_n&4-3a_n-b_n&6
\end{pmatrix}}.
$$

### Q9
#### Solution

**5) a)** Par récurrence à partir de Q3, $U_n=A^ne_1$. La deuxième colonne de Q8 donne la loi cherchée,

$$
\boxed{\begin{aligned}
\pi_n(0)&=\frac23-\frac12a_n-\frac16b_n,\\
\pi_n(1)&=\frac12(a_n+b_n),\\
\pi_n(2)&=\frac12(a_n-b_n),\\
\pi_n(3)&=\frac13-\frac12a_n+\frac16b_n.
\end{aligned}}
$$

### Q10
#### Solution

**5) b)** Les deux suites géométriques tendent vers zéro. Les masses de $F_n$ aux points $0,1/3,2/3,1$ tendent donc respectivement vers $2/3,0,0,1/3$. Sur ce support fini, les fonctions de répartition convergent par sommation. Ainsi

$$
\boxed{F_n\xrightarrow{\mathcal L}\operatorname{Bernoulli}(1/3)}.
$$

### Q11
#### Solution

**6) a)** Soit $D_k$ l’événement où les $k$ premiers prélèvements donnent chacun un seul individu de type A. Sa probabilité est $y_k$. On note $x_{k+1}$ la probabilité de réaliser $D_k$ puis d’obtenir 0.

Au premier rang, $x_1=8/27$ et $y_1=4/9$. Tant que $y_k>0$, l’hypothèse (H) ramène le conditionnement par le parcours complet au conditionnement par son dernier état, ici 1. La formule des probabilités composées et la colonne d’indice 1 de $A$ donnent

$$
\begin{aligned}
x_{k+1}&=\frac8{27}y_k,\\
y_{k+1}&=\frac49y_k.
\end{aligned}
$$

La seconde relation assure par récurrence que chaque $y_k$ est strictement positif. Pour tout $n$ non nul, on obtient

$$
\boxed{\begin{aligned}
x_n&=\frac8{27}\left(\frac49\right)^{n-1},\\
y_n&=\left(\frac49\right)^n.
\end{aligned}}
$$

### Q12
#### Solution

**6) b)** Sur $B_n$, les effectifs restent dans $\{0,1\}$ jusqu’au rang $n$. Ou bien ils valent tous 1, ou bien le premier 0 survient à un rang $k$ entre 1 et $n$. Dans ce dernier cas, les effectifs suivants sont presque sûrement nuls. Ces cas sont disjoints, d’où

$$
\begin{aligned}
\mathbb P(B_n)&=\sum_{k=1}^n x_k+y_n\\
&=\frac8{27}\frac{1-(4/9)^n}{1-4/9}+\left(\frac49\right)^n\\
&=\frac8{15}+\frac7{15}\left(\frac49\right)^n.
\end{aligned}
$$

Par conséquent,

$$
\boxed{\lim_{n\to\infty}\mathbb P(B_n)=\frac8{15}}.
$$

### Q13
#### Solution

**6) c)** La fréquence dépasse $1/2$ exactement quand l’effectif atteint au moins 2. La fréquence initiale vaut $1/3$. L’événement cherché $G$ est donc le complémentaire de l’intersection des $B_n$. Comme $B_{n+1}\subseteq B_n$, la continuité décroissante donne

$$
\begin{aligned}
\mathbb P(G)&=1-\lim_{n\to\infty}\mathbb P(B_n)\\
&=\boxed{\frac7{15}}.
\end{aligned}
$$

## Partie 2 — A. Loi de $X_n$

Désormais $N\ge 2$ et $k_0\in\{1,\ldots,N-1\}$. On pose $u_n=\pi_n(0)+\pi_n(N)$ et $v_n=1-u_n$. Ainsi $v_n$ est la probabilité que les deux types soient encore présents au rang $n$.

### Q14
#### Solution

**1)** Notons $t_{ik}$ la probabilité d’obtenir $i$ sous la loi $\mathcal B(N,k/N)$. Si le départ a une probabilité positive, la probabilité conjointe des états successifs $k$ et $i$ vaut $\pi_n(k)t_{ik}$.

Cette écriture reste vraie lorsque $\pi_n(k)=0$, les deux membres étant nuls. En sommant sur l’état de départ, il vient

$$
\boxed{\pi_{n+1}(i)=\sum_{k=0}^N\pi_n(k)\binom Ni
\left(\frac{k}{N}\right)^i\left(1-\frac{k}{N}\right)^{N-i}}.
$$

On prend $0^0=1$ comme dans l’énoncé. Au rang zéro, seul le terme d’indice $k_0$ subsiste et redonne la loi de $X_1$.

### Q15
#### Solution

**2)** L’espérance de la binomiale de paramètres $N$ et $k/N$ vaut $k$. En intervertissant deux sommes finies dans la formule de Q14,

$$
\begin{aligned}
\mathbb E(X_{n+1})&=\sum_{k=0}^N\pi_n(k)\sum_{i=0}^N i\,t_{ik}\\
&=\sum_{k=0}^N k\,\pi_n(k)\\
&=\mathbb E(X_n).
\end{aligned}
$$

L’initialisation donne donc $\boxed{\mathbb E(X_n)=k_0}$ pour tout $n$.

### Q16
#### Solution

**3) a)** Soit $Y$ de loi $\mathcal B(N,k/N)$. Son espérance vaut $k$ et sa variance vaut $k(1-k/N)$. Ainsi

$$
\begin{aligned}
\mathbb E[Y(N-Y)]&=N\mathbb E(Y)-\mathbb E(Y^2)\\
&=Nk-k^2-k(1-k/N)\\
&=\frac{N-1}{N}k(N-k).
\end{aligned}
$$

En pondérant cette identité par les $\pi_n(k)$ et en sommant comme en Q15, on obtient

$$
\mathbb E[X_{n+1}(N-X_{n+1})]=\sum_{k=0}^N\pi_n(k)\frac{N-1}{N}k(N-k).
$$

On reconnaît alors l’espérance au rang précédent,

$$
\boxed{\mathbb E[X_{n+1}(N-X_{n+1})]=\frac{N-1}{N}\mathbb E[X_n(N-X_n)]}.
$$

### Q17
#### Solution

**3) b)** La suite précédente est géométrique et son terme initial vaut $k_0(N-k_0)$. Par suite,

$$
\boxed{\mathbb E[X_n(N-X_n)]=k_0(N-k_0)\left(1-\frac1N\right)^n}.
$$

### Q18
#### Solution

**4)** Les états 0 et $N$ sont absorbants. En sommant les deux formules de Q14 pour ces états, on obtient

$$
u_{n+1}-u_n=\sum_{k=1}^{N-1}\pi_n(k)
\left[\left(1-\frac{k}{N}\right)^N+\left(\frac{k}{N}\right)^N\right].
$$

Chaque terme est positif ou nul. Celui d’indice $k_0$ est même strictement positif, car la transition de $k_0$ vers lui-même a une probabilité strictement positive. Par Q14, la masse en cet état reste donc positive par récurrence. Comme $u_n$ est une probabilité, **la suite est croissante, majorée par 1, donc convergente**.

### Q19
#### Solution

**5) a)** Pour $a>0$, posons $D=\{X\ge a\}$. Par positivité de $X$, on a partout $X\ge a\,\mathbf 1_D$. En prenant les espérances, on obtient

$$
\mathbb E(X)\ge a\,\mathbb P(D).
$$

On divise par le seuil strictement positif pour conclure,

$$
\boxed{\mathbb P(D)\le \frac{\mathbb E(X)}a}.
$$

### Q20
#### Solution

**5) b)** La fonction $f$ définie par $f(x)=x(N-x)$ a pour dérivée $f'(x)=N-2x$. Si $N>2$, elle croît strictement sur $[1,N/2]$ puis décroît strictement sur $[N/2,N-1]$. Son minimum est atteint aux deux extrémités et son maximum au milieu,

$$
\begin{aligned}
\min_{[1,N-1]} f&=N-1,\\
\max_{[1,N-1]} f&=\frac{N^2}{4}.
\end{aligned}
$$

Si $N=2$, l’intervalle se réduit à $\{1\}$ et les deux extrema valent 1.

### Q21
#### Solution

**5) c)** La variable $Z_n=X_n(N-X_n)$ est nulle aux deux états extrêmes. Elle vaut au moins $N-1$ ailleurs d’après Q20. Ainsi $v_n=\mathbb P(Z_n\ge N-1)$. Par Q19 puis Q17,

$$
\begin{aligned}
v_n&\le \frac{\mathbb E(Z_n)}{N-1}\\
&=\frac{k_0(N-k_0)}{N-1}\left(1-\frac1N\right)^n.
\end{aligned}
$$

Avec $k_0=Np$ et $N-k_0=Nq$, on en déduit l’encadrement

$$
\boxed{\begin{aligned}
0&\le v_n,\\
v_n&\le pq\,\frac{N^2}{N-1}\left(1-\frac1N\right)^n.
\end{aligned}}
$$

### Q22
#### Solution

**6) a)** La raison $1-1/N$ appartient à $]0,1[$. Par encadrement,

$$
\boxed{\lim_{n\to\infty}v_n=0}.
$$

Il s’ensuit que $u_n$ tend vers 1.

### Q23
#### Solution

**6) b)** Pour chaque $k\in\{1,\ldots,N-1\}$, l’événement $\{X_n=k\}$ implique la coexistence. Sa probabilité est donc comprise entre 0 et $v_n$. D’après Q22,

$$
\boxed{\lim_{n\to\infty}\pi_n(k)=0}.
$$

### Q24
#### Solution

**6) c)** En isolant le terme d’indice $N$ dans l’espérance de Q15,

$$
k_0=N\pi_n(N)+\sum_{k=1}^{N-1}k\,\pi_n(k).
$$

La somme finie tend vers zéro d’après Q23. On divise par $N$, puis on utilise $\pi_n(0)=u_n-\pi_n(N)$ pour obtenir

$$
\boxed{\begin{aligned}
\lim_{n\to\infty}\pi_n(N)&=p,\\
\lim_{n\to\infty}\pi_n(0)&=q.
\end{aligned}}
$$

### Q25
#### Solution

**6) d)** La fréquence $F_n$ prend chaque valeur $k/N$ avec probabilité $\pi_n(k)$. Pour tout réel fixé, sa fonction de répartition s’obtient par une somme finie de ces masses.

Par Q23 et Q24, cette somme tend vers 0 sur $]-\infty,0[$ et vers $q$ sur $[0,1[$. Elle vaut 1 sur $[1,+\infty[$. Ainsi

$$
\boxed{F_n\xrightarrow{\mathcal L}\operatorname{Bernoulli}(p)}.
$$

## Partie 2 — B. Temps d’arrêt

On note $\tau_n=\mathbb P(T=n)$. Le temps $T$ est le premier rang où l’effectif atteint 0 ou $N$. Il vaut 0 si aucun tel rang n’existe.

### Q26
#### Solution

**1)** Notons $I_n$ l’événement de coexistence des deux types au rang $n$. Puisque l’état initial est intérieur, $T=0$ signifie que tous les $I_n$ se réalisent. La probabilité de leur intersection est majorée par chaque $v_n$. D’après Q22,

$$
\boxed{\tau_0=0}.
$$

À chaque rang, la probabilité de quitter un état extrême est nulle. En excluant la réunion dénombrable de ces événements négligeables, on a $I_n\subseteq I_{n-1}$ pour tout $n\ge 1$. La première absorption au rang $n$ correspond donc presque sûrement à $I_{n-1}\setminus I_n$. Il en résulte

$$
\boxed{\tau_n=v_{n-1}-v_n}.
$$

### Q27
#### Solution

**2) a)** En utilisant Q26 puis en décalant l’indice de la première somme, on obtient

$$
\begin{aligned}
\sum_{k=1}^n k\,\tau_k&=\sum_{k=1}^n k(v_{k-1}-v_k)\\
&=\sum_{j=0}^{n-1}(j+1)v_j-\sum_{j=1}^n jv_j\\
&=\boxed{\sum_{j=0}^{n-1}v_j-nv_n}.
\end{aligned}
$$

### Q28
#### Solution

**2) b)** D’après Q21, la série de terme général $v_n$ converge par comparaison à une série géométrique et $nv_n$ tend vers zéro. En passant à la limite dans Q27, on obtient une série convergente à termes positifs ou nuls. Ainsi $T$ admet une espérance et

$$
\begin{aligned}
\mathbb E(T)&=\sum_{j=0}^{\infty}v_j\\
&\le pq\,\frac{N^2}{N-1}\sum_{j=0}^{\infty}\left(1-\frac1N\right)^j\\
&=pq\,\frac{N^2}{N-1}\times N.
\end{aligned}
$$

On conclut que

$$
\boxed{\mathbb E(T)\le pq\,\frac{N^3}{N-1}}.
$$

## Partie 2 — C. Retour aux bactéries

### Q29
#### Solution

Dans le modèle proposé, l’absorption a lieu en temps fini presque sûrement d’après Q26. L’événement « le type A finit par être seul » est, à un événement négligeable près, la réunion croissante des événements $\{X_n=N\}$. Sa probabilité est donc la limite de $\pi_n(N)$. Le même raisonnement s’applique au type B.

Pour $N=10$ et $k_0=4$, on a $p=4/10$. La probabilité de coexistence après $n$ prélèvements vérifie d’après Q21

$$
v_n\le\frac83\left(\frac9{10}\right)^n.
$$

**Un seul type subsiste définitivement, presque sûrement.** D’après Q24,

$$
\boxed{\begin{aligned}
\mathbb P(\text{seul le type A subsiste})&=0{,}4,\\
\mathbb P(\text{seul le type B subsiste})&=0{,}6.
\end{aligned}}
$$

## Bilan

La fréquence moyenne de type A reste égale à sa valeur initiale $p$. La probabilité que les deux types coexistent décroît vers zéro et le temps d’absorption a une espérance finie. Pour trois bactéries dont une de type A, ce type devient majoritaire au moins une fois avec probabilité $7/15$ et subsiste seul à terme avec probabilité $1/3$.

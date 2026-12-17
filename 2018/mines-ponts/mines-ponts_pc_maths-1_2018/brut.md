# Mines-Ponts PC — Maths 1 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/64f3660eefac2effc28fd36282768be8868cd5d4#diff-3d5b285fad6735bda9b12f26d2c088c073b0f2e569a67a81fe11fc1a1f61ac77) |

## Présentation du sujet

Épreuve de 3 heures sans calculatrice du concours Mines-Ponts, filière PC, session 2018. Le problème, en six parties et 27 questions, démontre le **théorème de Komlós** : une matrice aléatoire $n \times n$ à coefficients de Rademacher (indépendants, $\pm 1$ équirépartis) est inversible avec probabilité tendant vers 1 :

$$\lim_{n\to\infty} \mathbb P(\det M^{(n)} = 0) = 0.$$

- **Partie A (Q1–Q4)** : coefficients binomiaux — monotonie, équivalent du coefficient central via la formule de Stirling, borne $\binom{n}{[n/2]} \le 2^n/\sqrt{n}$, et $\binom{n}{k}2^{k-1} \le n^k$ ; puis $\mathrm{Vect}(\{-1,1\}^n) = \mathbb R^n$ ;
- **Partie B (Q5–Q7)** : le cas $n = 2$ (espérance, variance, probabilité de singularité du déterminant) ;
- **Partie C (Q8–Q13)** : bornes élémentaires — deux lignes égales ou opposées, critère de liaison, inégalité de l'union, caractérisation d'un sous-espace par $n-d$ équations et pivot de Gauss, borne $2^{j-n}$, existence d'un vecteur entier dans l'orthogonal ;
- **Partie D (Q14–Q20)** : théorème de Sperner (anti-chaînes) puis théorème d'Erdős–Littlewood–Offord : $\mathbb P(\langle L_1, v\rangle \in J) \le 1/\sqrt{n}$ pour un intervalle ouvert $J$ de longueur 2 ;
- **Partie E (Q21–Q26)** : $k$-universalité d'un ensemble de vecteurs de Rademacher et bornes de probabilité associées ;
- **Partie F (Q27)** : conclusion, théorème de Komlós.

**Notations** : l'énoncé identifie $\Omega_{1,n}$ à une partie de $\mathbb R^n$ ; on écrit donc $\{-1,1\}^n$ pour $\Omega_{1,n}$. On abrège $L_i^{(n)}$ en $L_i$, et $[x]$ désigne la partie entière de $x$. Aucune figure n'est présente dans le sujet.

## Partie A — Coefficients binomiaux

### Q1
#### Solution

Pour $0 \le k \le n-1$ :

$$\frac{\binom{n}{k+1}}{\binom{n}{k}} = \frac{n-k}{k+1}.$$

Ce rapport est $\ge 1$ si et seulement si $k \le \frac{n-1}{2}$. Or tout $k \le [n/2]-1$ vérifie $k \le \frac{n-1}{2}$, car $[n/2]-1 \le \frac{n}{2}-1 < \frac{n-1}{2}$ : la suite $k \mapsto \binom{n}{k}$ est croissante sur $\{0,\dots,[n/2]\}$.

Soit $k \in \{0,\dots,n\}$. Si $k \le [n/2]$, la croissance conclut. Sinon $k > \frac{n}{2}$, donc l'entier $n-k < \frac{n}{2}$ vérifie $n-k \le [n/2]$, et la symétrie $\binom{n}{k} = \binom{n}{n-k}$ ramène au premier cas. Dans tous les cas :

$$\boxed{\binom{n}{k} \le \binom{n}{[n/2]}}$$

### Q2
#### Solution

D'après la formule de Stirling $n! \sim \sqrt{2\pi n}\,(n/e)^n$. Si $n = 2m$ :

$$\begin{aligned}
\binom{2m}{m} &= \frac{(2m)!}{(m!)^2}\\
&\sim \frac{\sqrt{4\pi m}\,(2m/e)^{2m}}{2\pi m\,(m/e)^{2m}}\\
&= \frac{4^m}{\sqrt{\pi m}}
\end{aligned}$$

Si $n = 2m+1$, alors $\binom{2m+1}{m} = \frac{2m+1}{m+1}\binom{2m}{m} \sim \frac{2\cdot 4^m}{\sqrt{\pi m}}$. Dans les deux cas :

$$\boxed{\binom{n}{[n/2]} \sim \frac{2^n}{\sqrt{\pi n/2}} = 2^n\sqrt{\frac{2}{\pi n}}}\,.$$

Le rapport $\binom{n}{[n/2]}\sqrt{n}/2^n$ tend vers $\sqrt{2/\pi} < 1$, donc il existe $n_0$ tel que pour tout $n \ge n_0$ :

$$\boxed{\binom{n}{[n/2]} \le \frac{2^n}{\sqrt{n}}}\,. \tag{1}$$

### Q3
#### Solution

On a $\binom{n}{k} = \frac{n(n-1)\cdots(n-k+1)}{k!} \le \frac{n^k}{k!}$, et $k! \ge 2^{k-1}$ : pour $k \ge 1$, chacun des $k-1$ facteurs $2,\dots,k$ vaut au moins 2 ; pour $k = 0$, $0! = 1 \ge \frac12$. Donc :

$$\boxed{\binom{n}{k} 2^{k-1} \le n^k}$$

En particulier $\binom{n}{k}2^k \le 2n^k$, ce qui servira en Q23.

### Q4
#### Solution

Le vecteur $v = \sum_{i=1}^n e_i$ et les vecteurs $v - 2e_i$ ont toutes leurs coordonnées dans $\{-1,1\}$ : ce sont des éléments de $\Omega_{1,n} = \{-1,1\}^n$. Or :

$$v - (v - 2e_i) = 2e_i$$

donc $e_i = \frac{v - (v-2e_i)}{2}$. Chaque $e_i$ est combinaison linéaire de deux éléments de $\{-1,1\}^n$, donc :

$$\boxed{\mathrm{Vect}(\Omega_{1,n}) = \mathbb R^n}$$

## Partie B — Dimension 2

### Q5
#### Solution

On a $\det M^{(2)} = M_{1,1}M_{2,2} - M_{1,2}M_{2,1}$. Les quatre variables sont indépendantes et centrées, donc :

$$\boxed{\mathbb E[\det M^{(2)}] = 0}$$

### Q6
#### Solution

Comme $\mathbb E[\det M^{(2)}] = 0$ (Q5), la variance vaut $\mathbb E[(\det M^{(2)})^2]$. En développant le carré (les $M_{i,j}^2$ valent 1, et le produit des quatre variables distinctes est d'espérance nulle par indépendance) :

$$\begin{aligned}
\mathbb E[(\det M^{(2)})^2] &= \mathbb E[M_{1,1}^2 M_{2,2}^2] + \mathbb E[M_{1,2}^2 M_{2,1}^2] - 2\,\mathbb E[M_{1,1}M_{2,2}M_{1,2}M_{2,1}]\\
&= 1 + 1 - 0
\end{aligned}$$

$$\boxed{\mathrm{Var}(\det M^{(2)}) = 2}$$

### Q7
#### Solution

$\det M^{(2)} = 0$ si et seulement si $M_{1,1}M_{2,2} = M_{1,2}M_{2,1}$. Les deux membres sont des variables de Rademacher indépendantes ; elles coïncident avec probabilité $\frac12$ (on peut aussi compter : 8 des 16 matrices équiprobables sont singulières). Donc :

$$\boxed{\mathbb P(\det M^{(2)} = 0) = \frac12}$$

## Partie C — Quelques bornes

### Q8
#### Solution

Conditionnellement à $L_1$, l'événement $\{L_2 = L_1\}$ (resp. $\{L_2 = -L_1\}$) correspond à un seul choix de $L_2$ parmi $2^n$, et ils sont disjoints :

$$\begin{aligned}
\mathbb P(L_1 = L_2 \text{ ou } L_1 = -L_2) &= 2\cdot 2^{-n}\\
&= 2^{1-n}
\end{aligned}$$

Si $L_1 = \pm L_2$, la matrice est singulière, donc pour $n \ge 2$ :

$$\boxed{\mathbb P(\det M^{(n)} = 0) \ge 2^{1-n}}$$

### Q9
#### Solution

Si $l_{j+1} \in \mathrm{Vect}(l_1,\dots,l_j)$ pour un $j$, la famille est liée. Réciproquement, si un tel $j$ n'existe pas, alors $\dim\mathrm{Vect}(l_1,\dots,l_{j+1}) = \dim\mathrm{Vect}(l_1,\dots,l_j)+1$ pour tout $j$, avec $\dim\mathrm{Vect}(l_1) = 1$ car $l_1 \ne 0$, d'où $\dim\mathrm{Vect}(l_1,\dots,l_n) = n$ : la famille est libre. Ainsi :

$$\boxed{l_1,\dots,l_n \text{ liés} \iff \exists j \in \{1,\dots,n-1\},\ l_{j+1} \in \mathrm{Vect}(l_1,\dots,l_j)}$$

Les lignes $L_i$ de $M^{(n)}$ sont non nulles, donc $\det M^{(n)} = 0$ équivaut à ce qu'elles soient liées, soit :

$$\{\det M^{(n)} = 0\} = \bigcup_{j=1}^{n-1} \{L_{j+1} \in \mathrm{Vect}(L_1,\dots,L_j)\}$$

et par inégalité de l'union (Boole) :

$$\boxed{\mathbb P(\det M^{(n)} = 0) \le \sum_{j=1}^{n-1} \mathbb P\bigl(L_{j+1} \in \mathrm{Vect}(L_1,\dots,L_j)\bigr)}\,. \tag{2}$$

### Q10
#### Solution

$H^\perp$ est de dimension $n-d$ ; soit $(h_1,\dots,h_{n-d})$ une base de $H^\perp$ et posons $\alpha_{i,j} = (h_i)_j$ (la $j$-ième coordonnée de $h_i$). Comme $(H^\perp)^\perp = H$, on a $x \in H \iff x \perp H^\perp \iff \langle h_i, x\rangle = 0$ pour tout $i$, c'est-à-dire :

$$x = (x_1,\dots,x_n) \in H \iff \begin{pmatrix} \alpha_{1,1} & \cdots & \alpha_{1,n}\\ \vdots & & \vdots\\ \alpha_{n-d,1} & \cdots & \alpha_{n-d,n} \end{pmatrix} \begin{pmatrix} x_1\\ \vdots\\ x_n \end{pmatrix} = \begin{pmatrix} 0\\ \vdots\\ 0 \end{pmatrix}$$

### Q11
#### Solution

Soit $A$ la matrice $(n-d)\times n$ de Q10 ; ses lignes forment une base de $H^\perp$, donc $\mathrm{rg}(A) = n-d$. Le pivot de Gauss fournit $n-d$ colonnes pivots $p_1 < \dots < p_{n-d}$ telles que la sous-matrice $A_P$ extraite de ces colonnes soit inversible. Posons $\{i_1 < \dots < i_d\} = \{1,\dots,n\} \setminus \{p_1,\dots,p_{n-d}\}$. Pour $x \in H = \ker A$, en écrivant $x = (x_P, x_I)$ selon les colonnes pivots et les colonnes $i_k$ :

$$A_P x_P + A_I x_I = 0$$

Comme $A_P$ est inversible :

$$x_P = -A_P^{-1} A_I x_I.$$

Ainsi $x \in H$ est entièrement déterminé par $(x_{i_1},\dots,x_{i_d})$, et réciproquement tout $(y_1,\dots,y_d) \in \mathbb R^d$ fournit un unique $x \in H$ tel que $x_{i_k} = y_k$ pour $k = 1,\dots,d$ (prendre $x_I = y$ et $x_P = -A_P^{-1}A_I y$) :

$$\boxed{\forall (y_1,\dots,y_d)\in\mathbb R^d,\ \exists!\, x\in H,\ x_{i_k}=y_k \ (k=1,\dots,d)}$$

### Q12
#### Solution

D'après Q11, un élément de $H$ est déterminé par ses $d$ coordonnées d'indices $i_1,\dots,i_d$. Or les valeurs de $(L_1)_{i_k}$ appartiennent à $\{-1,1\}$, au nombre de $2^d$ au plus, donc :

$$|H \cap \{-1,1\}^n| \le 2^d$$

Comme chaque point de $\{-1,1\}^n$ a probabilité $2^{-n}$ :

$$\boxed{\mathbb P(L_1 \in H) \le 2^{d-n}}$$

Soit $j \in \{1,\dots,n-1\}$. Par la formule des probabilités totales appliquée aux valeurs $(l_1,\dots,l_j)$ des $j$ premières lignes, puis indépendance des lignes de $M^{(n)}$ :

$$\mathbb P(L_{j+1}\in\mathrm{Vect}(L_1,\dots,L_j)) = \sum_{l_1,\dots,l_j} \mathbb P\bigl(L_{j+1}\in\mathrm{Vect}(l_1,\dots,l_j)\bigr)\,\mathbb P(L_1=l_1,\dots,L_j=l_j).$$

Le sous-espace $\mathrm{Vect}(l_1,\dots,l_j)$ est de dimension $d \le j$ et $L_{j+1}$ a la même loi que $L_1$, donc chaque probabilité vaut au plus $2^{d-n} \le 2^{j-n}$ (première inégalité) ; la somme des poids vaut 1, d'où :

$$\boxed{\mathbb P\bigl(L_{j+1}\in\mathrm{Vect}(L_1,\dots,L_j)\bigr) \le 2^{j-n}}\,. \tag{3}$$

### Q13
#### Solution

On a $\dim\mathrm{Vect}(l_1,\dots,l_q) \le q < n$, donc $(\mathrm{Vect}(l_1,\dots,l_q))^\perp \ne \{0\}$. Cet orthogonal est le noyau de la matrice $q \times n$ à coefficients entiers dont les lignes sont $l_1,\dots,l_q$ ; le pivot de Gauss sur cette matrice fournit une base du noyau à coefficients rationnels. En multipliant chaque vecteur de base par le ppcm des dénominateurs, on obtient :

$$\boxed{\exists\, v \in \mathbb Z^n \setminus \{0\},\quad v \perp \mathrm{Vect}(l_1,\dots,l_q)}$$

## Partie D — Théorème d'Erdős–Littlewood–Offord

### Q14
#### Solution

Deux parties distinctes de même cardinal $k$ ne peuvent pas être incluses l'une dans l'autre : $\mathcal A_k$ est une anti-chaîne, et :

$$|\mathcal A_k| = \binom{n}{k}.$$

D'après Q1 et (1), pour $n \ge n_0$ :

$$\begin{aligned}
\binom{n}{k} &\le \binom{n}{[n/2]}\\
&\le \frac{2^n}{\sqrt{n}}
\end{aligned}$$

d'où :

$$\boxed{|\mathcal A_k| \le \frac{2^n}{\sqrt{n}}}$$

### Q15
#### Solution

Une bijection $\sigma \in S_A$ s'obtient en choisissant d'abord la bijection de $\{1,\dots,|A|\}$ sur $A$ ($|A|!$ choix), puis la bijection du complémentaire sur le complémentaire ($(n-|A|)!$ choix). Donc :

$$\boxed{|S_A| = |A|!\,(n-|A|)!}$$

### Q16
#### Solution

Soit $\sigma \in S_A \cap S_B$. Alors $\sigma(\{1,\dots,|A|\}) = A$ et $\sigma(\{1,\dots,|B|\}) = B$. Si $|A| \le |B|$, on en déduit $A = \sigma(\{1,\dots,|A|\}) \subseteq \sigma(\{1,\dots,|B|\}) = B$, ce qui contredit l'incomparabilité de $A$ et $B$ (anti-chaîne, $A \ne B$) ; le cas $|B| \le |A|$ est symétrique. Donc :

$$\boxed{S_A \cap S_B = \varnothing}$$

### Q17
#### Solution

Les $S_A$, pour $A \in \mathcal A$, sont deux à deux disjoints (Q16) et inclus dans l'ensemble des $n!$ bijections de $\{1,\dots,n\}$. Notant $a_k$ le nombre d'éléments de $\mathcal A$ de cardinal $k$, et utilisant Q15 :

$$\sum_{k=0}^{n} a_k\, k!\,(n-k)! = \sum_{A\in\mathcal A} |S_A|$$

$$\sum_{A\in\mathcal A} |S_A| \le n!$$

En divisant par $n!$ :

$$\boxed{\sum_{k=0}^{n} \frac{a_k}{\binom{n}{k}} \le 1}$$

### Q18
#### Solution

D'après Q1, $\binom{n}{k} \le \binom{n}{[n/2]}$, donc $\frac{1}{\binom{n}{k}} \ge \frac{1}{\binom{n}{[n/2]}}$. Avec Q17 :

$$\begin{aligned}
1 &\ge \sum_{k=0}^{n} \frac{a_k}{\binom{n}{k}}\\
&\ge \sum_{k=0}^{n} \frac{a_k}{\binom{n}{[n/2]}}\\
&= \frac{|\mathcal A|}{\binom{n}{[n/2]}}
\end{aligned}$$

d'où :

$$\boxed{|\mathcal A| \le \binom{n}{[n/2]}}\quad\text{(théorème de Sperner)}$$

### Q19
#### Solution

On a $s_A = \sum_{j\in A} v_j - \sum_{j\notin A} v_j = 2\sum_{j\in A} v_j - \sum_{j=1}^{n} v_j$. Si $A \subsetneq B$ :

$$s_B - s_A = 2\sum_{j\in B\setminus A} v_j$$

Comme $B\setminus A \ne \varnothing$ et $v_j \ge 1$ pour tout $j$ :

$$\boxed{s_B - s_A \ge 2}$$

### Q20
#### Solution

On identifie $\{-1,1\}^n$ à $\mathcal P(\{1,\dots,n\})$ par $\varepsilon \mapsto A_\varepsilon = \{j : \varepsilon_j = 1\}$ ; alors $\langle L_1, v\rangle = \sum_j \varepsilon_j v_j = s_{A_\varepsilon}$.

Soit $\mathcal F = \{A : s_A \in J\}$. Si $A \subsetneq B$ étaient deux éléments de $\mathcal F$, Q19 donnerait $s_B - s_A \ge 2$, impossible car $J$ est ouvert de longueur 2 (deux points de $J$ diffèrent de strictement moins de 2). Donc $\mathcal F$ est une anti-chaîne, et par Q18 et (1), pour $n \ge n_0$ :

$$\begin{aligned}
|\mathcal F| &\le \binom{n}{[n/2]}\\
&\le \frac{2^n}{\sqrt{n}}
\end{aligned}$$

Comme $\mathbb P(\langle L_1, v\rangle \in J) = |\mathcal F|/2^n$ :

$$\boxed{\mathbb P(\langle L_1, v\rangle \in J) \le \frac{1}{\sqrt{n}}}$$

Si l'on suppose seulement $|v_j| \ge 1$ : notons $|v| = (|v_1|,\dots,|v_n|)$. Le changement de signes $\varepsilon_j \mapsto \varepsilon_j\,\mathrm{sign}(v_j)$ est une bijection de $\{-1,1\}^n$ : il préserve la loi uniforme et transforme $\langle L_1, v\rangle$ en $\langle L_1, |v|\rangle$. Le résultat précédent appliqué à $|v|$ conclut.

## Partie E — Universalité

### Q21
#### Solution

Si $V = \{L_1,\dots,L_d\}$ n'est pas $k$-universel, il existe des colonnes $j_1 < \dots < j_k$ et un motif $\varepsilon \in \{-1,1\}^k$ tels qu'aucun $L_i$ ne réalise $\varepsilon$ sur ces colonnes, c'est-à-dire $\forall i \in \{1,\dots,d\},\ \exists m \in \{1,\dots,k\} : M_{i,j_m} \ne \varepsilon_m$. D'où l'inclusion :

$$\boxed{\{L_1,\dots,L_d \text{ non } k\text{-universel}\} \subseteq \bigcup_{j_1<\dots<j_k}\ \bigcup_{\varepsilon\in\{-1,1\}^k}\ \bigcap_{i=1}^{d}\ \bigcup_{m=1}^{k} \{M_{i,j_m}\ne\varepsilon_m\}}$$

### Q22
#### Solution

Inégalité de l'union sur les $\binom{n}{k}$ choix de colonnes et les $2^k$ choix de motif. Pour $(j_1,\dots,j_k)$ et $\varepsilon$ fixés, par indépendance des $d$ lignes, et comme pour une ligne fixée $\mathbb P(\forall m,\ M_{i,j_m} = \varepsilon_m) = 2^{-k}$ :

$$\mathbb P\Bigl(\bigcap_{i=1}^{d}\bigcup_{m=1}^{k}\{M_{i,j_m}\ne\varepsilon_m\}\Bigr) = (1-2^{-k})^d$$

D'où :

$$\boxed{\mathbb P(\{L_1,\dots,L_d\}\text{ non }k\text{-universel}) \le \binom{n}{k} 2^k (1-2^{-k})^d}$$

### Q23
#### Solution

Notons $p$ la probabilité que $\{L_1,\dots,L_d\}$ ne soit pas $k$-universel. D'après Q22, Q3 ($\binom{n}{k}2^k \le 2n^k$) et $\ln(1-x) \le -x$ :

$$\begin{aligned}
p &\le \binom{n}{k}2^k e^{-d/2^k}\\
&\le 2n^k e^{-d/2^k}\\
&\le 2\exp\Bigl((\ln n)^2 - \tfrac12 n^{1-\ln 2}\Bigr)
\end{aligned}$$

la dernière ligne valant pour $d \ge n/2$ et $k \le \ln n$, car alors $n^k \le n^{\ln n} = e^{(\ln n)^2}$ et $\frac{d}{2^k} \ge \frac{n}{2}\,2^{-\ln n} = \frac12 n^{1-\ln 2}$. Ce majorant ne dépend ni de $d$ ni de $k$. Comme $1-\ln 2 > 0$, par croissances comparées :

$$(\ln n)^2 + \ln n + \ln 2 - \tfrac12 n^{1-\ln 2} \xrightarrow[n\to\infty]{} -\infty$$

Le majorant est donc inférieur à $\frac1n$ à partir d'un rang qui ne dépend ni de $d$ ni de $k$ :

$$\boxed{\mathbb P(\{L_1,\dots,L_d\}\text{ non }k\text{-universel}) \le \frac{1}{n}}\,. \tag{4}$$

### Q24
#### Solution

Raisonnons par l'absurde : si $v$ a au plus $k$ coordonnées non nulles, complétons son support $S$ en un $k$-uplet de colonnes $j_1 < \dots < j_k$ (possible car $k \le n$). Par $k$-universalité de $V$, pour le motif $\varepsilon$ défini par $\varepsilon_m = \mathrm{sign}(v_{j_m})$ si $v_{j_m} \ne 0$ (et $\varepsilon_m = 1$ sinon), il existe $v' \in V$ tel que $v'_{j_m} = \varepsilon_m$ pour tout $m$. Alors :

$$\begin{aligned}
\langle v, v'\rangle &= \sum_{m=1}^{k} v_{j_m}\varepsilon_m\\
&= \sum_{m=1}^{k} |v_{j_m}|\\
&> 0
\end{aligned}$$

puisque $v \ne 0$ et que son support est contenu dans $\{j_1,\dots,j_k\}$. Mais $v \in V^\perp$ impose $\langle v, v'\rangle = 0$ : contradiction. Donc :

$$\boxed{v \text{ possède au moins } k+1 \text{ coordonnées non nulles}}$$

### Q25
#### Solution

Puisque $V \subseteq \mathrm{Vect}(V)$ et $v \in V^\perp$, on a $v \in \mathrm{Vect}(V)^\perp$, donc $L_1 \in \mathrm{Vect}(V)$ entraîne $\langle L_1, v\rangle = 0$. D'où :

$$\mathbb P(L_1 \in \mathrm{Vect}(V)) \le \mathbb P(\langle L_1, v\rangle = 0).$$

Par Q13, on peut supposer $v \in \mathbb Z^n\setminus\{0\}$ ; par Q24, $v$ a $m \ge k+1$ coordonnées non nulles, chacune de valeur absolue $\ge 1$. Soit $J = \mathopen{]-1},1\mathclose{[}$, intervalle ouvert de longueur 2. Le produit $\langle L_1, v\rangle$ ne dépend que des $m$ coordonnées de $L_1$ situées dans le support de $v$, qui forment un vecteur de Rademacher de taille $m$. Q20 s'applique donc en dimension $m$ (avec $|v_j| \ge 1$), pour $m$ assez grand :

$$\begin{aligned}
\mathbb P(\langle L_1, v\rangle = 0) &\le \mathbb P(\langle L_1, v\rangle \in J)\\
&\le \frac{1}{\sqrt{m}}\\
&\le \frac{1}{\sqrt{k+1}}
\end{aligned}$$

Pour $k$ assez grand (de sorte que $m \ge k+1$ soit assez grand au sens de Q20) :

$$\boxed{\mathbb P(L_1 \in \mathrm{Vect}(V)) \le k^{-1/2}}\,. \tag{5}$$

### Q26
#### Solution

Soit $k = [\ln n]$. Comme $t_n/n \to 0$, pour $n$ assez grand $t_n \le n/2$, donc $n - t_n \ge n/2$ et tout $j \ge n-t_n+1$ vérifie $j \ge n/2$.

Fixons $j \in \{n-t_n+1,\dots,n-1\}$ et posons $V_j = \{L_1,\dots,L_j\}$. On sépare selon que $V_j$ est $k$-universel ou non :

$$\mathbb P\bigl(L_{j+1}\in\mathrm{Vect}(V_j)\bigr) \le \mathbb P(V_j \text{ non } k\text{-universel}) + \mathbb P\bigl(L_{j+1}\in\mathrm{Vect}(V_j) \text{ et } V_j\ k\text{-universel}\bigr)$$

- Premier terme : par (4), avec $d = j \ge n/2$ et $k = [\ln n] \le \ln n$, il est au plus $\frac1n$ pour $n$ assez grand.
- Second terme : par la formule des probabilités totales et l'indépendance des lignes (comme en Q12), c'est la somme, sur les valeurs $(l_1,\dots,l_j)$ qui forment un ensemble $k$-universel, des produits :

$$\mathbb P\bigl(L_{j+1}\in\mathrm{Vect}(l_1,\dots,l_j)\bigr)\,\mathbb P(L_1=l_1,\dots,L_j=l_j)$$

Pour une telle valeur, $V = \{l_1,\dots,l_j\}$ est $k$-universel et, comme $j \le n-1$, Q13 fournit $v \in V^\perp\setminus\{0\}$ à coordonnées entières. La ligne $L_{j+1}$ a la même loi que $L_1$, donc (5) donne, dès que $k = [\ln n]$ est assez grand :

$$\mathbb P\bigl(L_{j+1}\in\mathrm{Vect}(l_1,\dots,l_j)\bigr) \le k^{-1/2}$$

La somme des poids est au plus 1 : le second terme est au plus $k^{-1/2}$. La somme étudiée comporte $t_n - 1$ termes, donc pour $n$ assez grand :

$$\sum_{j=n-t_n+1}^{n-1} \mathbb P\bigl(L_{j+1}\in\mathrm{Vect}(L_1,\dots,L_j)\bigr) \le t_n\Bigl(\frac{1}{n} + \frac{1}{\sqrt{[\ln n]}}\Bigr)$$

Or $\ln n - 1 < [\ln n] \le \ln n$, donc $\sqrt{\ln n}\,\bigl(\frac1n + \frac{1}{\sqrt{[\ln n]}}\bigr)$ tend vers 1 : cette quantité est inférieure à 2 pour $n$ assez grand, d'où :

$$\boxed{\sum_{j=n-t_n+1}^{n-1} \mathbb P\bigl(L_{j+1}\in\mathrm{Vect}(L_1,\dots,L_j)\bigr) \le \frac{2t_n}{\sqrt{\ln n}}}\,. \tag{6}$$

## Partie F — Théorème de Komlós

### Q27
#### Solution

D'après (2), en coupant la somme au rang $j = n-t_n$ :

$$\mathbb P(\det M^{(n)} = 0) \le \sum_{j=1}^{n-t_n} \mathbb P\bigl(L_{j+1}\in\mathrm{Vect}(L_1,\dots,L_j)\bigr) + \sum_{j=n-t_n+1}^{n-1} \mathbb P\bigl(L_{j+1}\in\mathrm{Vect}(L_1,\dots,L_j)\bigr).$$

Par (3), la première somme vérifie :

$$\sum_{j=1}^{n-t_n} 2^{j-n} \le 2^{-n}\cdot 2^{n-t_n+1}$$

soit $2^{1-t_n}$. Par (6), la seconde somme est au plus $\frac{2t_n}{\sqrt{\ln n}}$ pour $n$ assez grand. Choisissons $t_n = [\ln\ln n]$ pour $n \ge 3$ (et $t_n = 0$ pour $n \le 2$) : c'est une suite croissante d'entiers, $t_n \to\infty$ et $t_n/n \to 0$. Alors pour $n$ assez grand :

$$\mathbb P(\det M^{(n)} = 0) \le 2^{1-t_n} + \frac{2t_n}{\sqrt{\ln n}}$$

Ce majorant tend vers 0, car $t_n \to \infty$ et $\frac{t_n}{\sqrt{\ln n}} \le \frac{\ln\ln n}{\sqrt{\ln n}} \to 0$ (croissances comparées), d'où :

$$\boxed{\lim_{n\to\infty} \mathbb P(\det M^{(n)} = 0) = 0}\quad\text{(théorème de Komlós)}$$

## Bilan

- **Partie A** : monotonie de $k \mapsto \binom{n}{k}$ jusqu'à $[n/2]$ (rapport $\frac{n-k}{k+1}$) et symétrie $\binom{n}{k}=\binom{n}{n-k}$ ; équivalent central $\binom{n}{[n/2]} \sim 2^n\sqrt{2/(\pi n)}$ (Stirling), d'où (1) $\binom{n}{[n/2]} \le 2^n/\sqrt{n}$ ; et $\binom{n}{k}2^{k-1} \le n^k$ (Q3). Q4 : $\mathrm{Vect}(\{-1,1\}^n) = \mathbb R^n$ via $e_i = \frac12(v - (v-2e_i))$.
- **Partie B** ($n = 2$) : $\mathbb E[\det M^{(2)}] = 0$, $\mathrm{Var}(\det M^{(2)}) = 2$, $\mathbb P(\det M^{(2)} = 0) = \frac12$.
- **Partie C** : Q8 $\mathbb P(\det M^{(n)} = 0) \ge 2^{1-n}$ ; critère de liaison (Q9) et inégalité (2) ; $H$ défini par $n-d$ équations (Q10), unicité par $d$ coordonnées via le pivot de Gauss (Q11), d'où $\mathbb P(L_1 \in H) \le 2^{d-n}$ et (3) $\mathbb P(L_{j+1} \in \mathrm{Vect}(L_1,\dots,L_j)) \le 2^{j-n}$ (Q12) ; vecteur entier dans l'orthogonal (Q13).
- **Partie D** : Sperner $|\mathcal A| \le \binom{n}{[n/2]}$ par les $S_A$ deux à deux disjoints (Q15–Q18) ; Erdős–Littlewood–Offord : $\mathbb P(\langle L_1,v\rangle \in J) \le 1/\sqrt{n}$ pour $|v_j| \ge 1$ et $J$ ouvert de longueur 2 (Q19–Q20).
- **Partie E** : $k$-universalité ; $\mathbb P(\text{non }k\text{-universel}) \le \binom{n}{k}2^k(1-2^{-k})^d \le 1/n$ si $d \ge n/2$ et $k \le \ln n$, pour $n$ assez grand (Q21–Q23) ; un vecteur de $V^\perp$ a au moins $k+1$ coordonnées non nulles (Q24), d'où (5) $\mathbb P(L_1 \in \mathrm{Vect}(V)) \le k^{-1/2}$ (Q25) ; somme sur les $t_n$ derniers rangs $\le 2t_n/\sqrt{\ln n}$ (Q26).
- **Partie F** : avec $t_n = [\ln\ln n]$, (2) + (3) + (6) donnent $\mathbb P(\det M^{(n)} = 0) \le 2^{1-t_n} + 2t_n/\sqrt{\ln n} \to 0$ : théorème de Komlós (Q27).

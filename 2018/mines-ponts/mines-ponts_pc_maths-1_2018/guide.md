# Mines-Ponts PC — Maths 1 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/64f3660eefac2effc28fd36282768be8868cd5d4#diff-a042ec4f8fe15078fa774657454911d7849509a05c2bba076effe0bd1d4d9a66) |

## Présentation du sujet

Épreuve de **3 heures sans calculatrice** du concours Mines-Ponts, filière PC, session 2018 : un problème en **six parties et 27 questions** qui démontre le **théorème de Komlós** — une matrice aléatoire $n\times n$ à coefficients de Rademacher (indépendants, $\pm1$ équirépartis) est inversible avec probabilité tendant vers 1 :

$$\lim_{n\to\infty} \mathbb P(\det M^{(n)} = 0) = 0.$$

**Découpage et notions mobilisées** :

- **Partie A — Coefficients binomiaux (Q1–Q4)** : monotonie et maximum de $\binom{n}{k}$, formule de Stirling, équivalent du coefficient central, borne $\binom{n}{[n/2]} \le 2^n/\sqrt{n}$ ; application : $\mathrm{Vect}(\{-1,1\}^n) = \mathbb R^n$ ;
- **Partie B — Dimension 2 (Q5–Q7)** : espérance, variance et loi du déterminant $2\times2$ de Rademacher (indépendance, centrage, dénombrement) ;
- **Partie C — Quelques bornes (Q8–Q13)** : probabilités élémentaires (lignes égales/opposées), critère de liaison d'une famille, formule des probabilités totales, sous-espaces et pivot de Gauss, borne $\mathbb P(L_1 \in H) \le 2^{d-n}$, vecteur entier dans un orthogonal ;
- **Partie D — Erdős–Littlewood–Offord (Q14–Q20)** : anti-chaînes, théorème de Sperner (démontré en Q18), et inégalité d'Erdős–Littlewood–Offord $\mathbb P(\langle L_1,v\rangle \in J) \le 1/\sqrt{n}$ ;
- **Partie E — Universalité (Q21–Q26)** : $k$-universalité, inégalité de l'union, bornes $\binom{n}{k}2^k(1-2^{-k})^d$, argument du vecteur de l'orthogonal et Littlewood–Offord local ;
- **Partie F — Théorème de Komlós (Q27)** : synthèse des bornes (2), (3), (6) et choix de $t_n$.

**Difficulté et gestion du temps** : 3 h pour 27 questions, soit un peu moins de 7 minutes par question. Les parties A, B, C sont très abordables et posent les outils ; la partie D (Sperner + Erdős–Littlewood–Offord) est le cœur classique ; la partie E demande de bien manier l'inégalité de l'union et le conditionnement ; Q27 n'est qu'une conclusion. **Questions à ne pas manquer** : Q1–Q3 (calculs directs), Q5–Q8 (très rapides), Q14–Q18 (Sperner, double dénombrement soigné), Q19–Q20 (l'anti-chaîne clé), Q24 (raisonnement par l'absurde court), Q27 (synthèse). **Méthode générale** : dans tout le problème, $\{-1,1\}^n$ est muni de la probabilité uniforme ($2^n$ points équiprobables) et les lignes de $M^{(n)}$ sont des vecteurs de Rademacher indépendants.

**Notations** : l'énoncé identifie $\Omega_{1,n}$ à une partie de $\mathbb R^n$ ; on écrit donc $\{-1,1\}^n$ pour $\Omega_{1,n}$. On abrège $L_i^{(n)}$ en $L_i$, et $[x]$ désigne la partie entière de $x$. Aucune figure n'est présente dans le sujet.

## Partie A — Coefficients binomiaux

**Rappel de cours.** Pour $0 \le k \le n-1$, $\frac{\binom{n}{k+1}}{\binom{n}{k}} = \frac{n-k}{k+1}$ ; la suite $\binom{n}{k}$ est symétrique ($\binom{n}{k} = \binom{n}{n-k}$). **Formule de Stirling** : $n! \sim \sqrt{2\pi n}\,(n/e)^n$ (rappelée par l'énoncé, d'usage libre). On utilisera aussi $k! \ge 2^{k-1}$.

### Q1
> [!INDICATION]
> Étudier le rapport $\binom{n}{k+1}/\binom{n}{k}$ et déterminer précisément les $k$ pour lesquels il vaut au moins 1.

> [!INDICATION]
> Pour conclure sur tout $\{0,\dots,n\}$ et pas seulement jusqu'à $[n/2]$, utiliser la symétrie $\binom{n}{k} = \binom{n}{n-k}$.

#### Solution

Pour $0 \le k \le n-1$ :

$$\frac{\binom{n}{k+1}}{\binom{n}{k}} = \frac{n-k}{k+1}.$$

Ce rapport est $\ge 1$ si et seulement si $k \le \frac{n-1}{2}$. Or tout $k \le [n/2]-1$ vérifie $k \le \frac{n-1}{2}$, car $[n/2]-1 \le \frac{n}{2}-1 < \frac{n-1}{2}$ : la suite $k \mapsto \binom{n}{k}$ est croissante sur $\{0,\dots,[n/2]\}$.

Soit $k \in \{0,\dots,n\}$. Si $k \le [n/2]$, la croissance conclut. Sinon $k > \frac{n}{2}$, donc l'entier $n-k < \frac{n}{2}$ vérifie $n-k \le [n/2]$, et la symétrie $\binom{n}{k} = \binom{n}{n-k}$ ramène au premier cas. Dans tous les cas :

$$\boxed{\binom{n}{k} \le \binom{n}{[n/2]}}$$

### Q2
> [!INDICATION]
> Appliquer la formule de Stirling à $n!$, $[n/2]!$ et $(n-[n/2])!$, en discutant selon la parité de $n$ (poser $n = 2m$, puis $n = 2m+1$).

> [!INDICATION]
> Pour obtenir (1), examiner la limite du rapport $\binom{n}{[n/2]}\sqrt{n}/2^n$ et la comparer à 1.

#### Solution

Si $n = 2m$, avec Stirling $n! \sim \sqrt{2\pi n}\,(n/e)^n$ :

$$\begin{aligned}
\binom{2m}{m} &= \frac{(2m)!}{(m!)^2}\\
&\sim \frac{\sqrt{4\pi m}\,(2m/e)^{2m}}{2\pi m\,(m/e)^{2m}}\\
&= \frac{4^m}{\sqrt{\pi m}}
\end{aligned}$$

Si $n = 2m+1$, alors $\binom{2m+1}{m} = \frac{2m+1}{m+1}\binom{2m}{m} \sim \frac{2\cdot 4^m}{\sqrt{\pi m}}$. Dans les deux cas :

$$\boxed{\binom{n}{[n/2]} \sim \frac{2^n}{\sqrt{\pi n/2}} = 2^n\sqrt{\frac{2}{\pi n}}}\,.$$

Le rapport $\binom{n}{[n/2]}\sqrt{n}/2^n$ tend vers $\sqrt{2/\pi} \approx 0{,}80 < 1$, donc il existe $n_0$ tel que pour tout $n \ge n_0$ :

$$\boxed{\binom{n}{[n/2]} \le \frac{2^n}{\sqrt{n}}}\,. \tag{1}$$

> [!METHODE]
> Pour majorer un coefficient binomial « central », retenir l'équivalent $\binom{n}{[n/2]} \sim 2^n\sqrt{2/(\pi n)}$ : toute anti-chaîne de $\mathcal P(\{1,\dots,n\})$ a au plus environ $2^n/\sqrt{n}$ éléments.

### Q3
> [!INDICATION]
> Majorer $\binom{n}{k}$ par $\frac{n^k}{k!}$, puis minorer $k!$ (penser à $k! = 1\cdot 2 \cdots k$).

#### Solution

On a $\binom{n}{k} = \frac{n(n-1)\cdots(n-k+1)}{k!} \le \frac{n^k}{k!}$, et $k! \ge 2^{k-1}$ : pour $k \ge 1$, chacun des $k-1$ facteurs $2,\dots,k$ vaut au moins 2 ; pour $k = 0$, $0! = 1 \ge \frac12$. Donc :

$$\boxed{\binom{n}{k} 2^{k-1} \le n^k}$$

En particulier $\binom{n}{k}2^k \le 2n^k$, ce qui servira en Q23.

> [!PIEGE]
> L'inégalité utile en Q23 est $\binom{n}{k}2^k \le 2n^k$ : ne pas garder un facteur $2^n$ parasite, il empêcherait toute conclusion.

### Q4
> [!INDICATION]
> Remarquer que $v$ et $v - 2e_i$ ont leurs coordonnées dans $\{-1,1\}$ ; exprimer $e_i$ à l'aide de ces deux vecteurs.

#### Solution

$v = \sum_{i=1}^n e_i$ et $v - 2e_i$ sont des éléments de $\Omega_{1,n} = \{-1,1\}^n$, et :

$$v - (v - 2e_i) = 2e_i$$

donc $e_i = \frac{v - (v-2e_i)}{2}$. Chaque $e_i$ est combinaison linéaire de deux éléments de $\{-1,1\}^n$, donc :

$$\boxed{\mathrm{Vect}(\Omega_{1,n}) = \mathbb R^n}$$

## Partie B — Dimension 2

**Rappel de cours.** Si des variables aléatoires sont indépendantes, l'espérance d'un produit de variables centrées prises dans des blocs disjoints est nulle. Ici les $M_{i,j}$ sont indépendantes, $\mathbb E[M_{i,j}] = 0$ et $M_{i,j}^2 = 1$. Le déterminant $2\times2$ vaut $ad - bc$.

### Q5
> [!INDICATION]
> Écrire $\det M^{(2)}$ comme combinaison de produits de $M_{i,j}$, et utiliser l'indépendance puis le centrage.

#### Solution

On a $\det M^{(2)} = M_{1,1}M_{2,2} - M_{1,2}M_{2,1}$. Les quatre variables étant indépendantes et centrées :

$$\boxed{\mathbb E[\det M^{(2)}] = 0}$$

### Q6
> [!INDICATION]
> Développer $(\det M^{(2)})^2$ ; identifier le terme croisé et montrer qu'il est d'espérance nulle (quatre variables distinctes, indépendantes, centrées).

#### Solution

Comme $\mathbb E[\det M^{(2)}] = 0$ (Q5), la variance vaut $\mathbb E[(\det M^{(2)})^2]$. Les $M_{i,j}^2$ valent 1 et le produit des quatre variables est d'espérance nulle par indépendance :

$$\begin{aligned}
\mathbb E[(\det M^{(2)})^2] &= \mathbb E[M_{1,1}^2 M_{2,2}^2] + \mathbb E[M_{1,2}^2 M_{2,1}^2] - 2\,\mathbb E[M_{1,1}M_{2,2}M_{1,2}M_{2,1}]\\
&= 1 + 1 - 0
\end{aligned}$$

$$\boxed{\mathrm{Var}(\det M^{(2)}) = 2}$$

### Q7
> [!INDICATION]
> $\det M^{(2)} = 0$ se réécrit $M_{1,1}M_{2,2} = M_{1,2}M_{2,1}$ ; comparer deux variables de Rademacher indépendantes (ou compter les 16 matrices).

#### Solution

$\det M^{(2)} = 0$ si et seulement si $M_{1,1}M_{2,2} = M_{1,2}M_{2,1}$. Les deux membres sont des variables de Rademacher indépendantes, égales avec probabilité $\frac12$ (8 matrices singulières sur 16) :

$$\boxed{\mathbb P(\det M^{(2)} = 0) = \frac12}$$

## Partie C — Quelques bornes

**Rappel de cours.** **Formule des probabilités totales** et indépendance des lignes de $M^{(n)}$. Un sous-espace $H$ de dimension $d$ de $\mathbb R^n$ a un orthogonal de dimension $n-d$, et $H = \ker A$ où les lignes de $A$ forment une base de $H^\perp$. **Pivot de Gauss** : une matrice à $r$ lignes et de rang $r$ possède $r$ colonnes pivots formant une sous-matrice carrée inversible. La probabilité uniforme sur $\{-1,1\}^n$ charge chaque point de $2^{-n}$.

### Q8
> [!INDICATION]
> Conditionner par $L_1$ : combien de choix de $L_2$ réalisent $L_2 = L_1$, puis $L_2 = -L_1$ ?

> [!INDICATION]
> Relier l'événement « deux premières lignes égales ou opposées » à la singularité de $M^{(n)}$.

#### Solution

Conditionnellement à $L_1$, chaque événement $\{L_2 = L_1\}$ et $\{L_2 = -L_1\}$ correspond à un seul choix de $L_2$ parmi $2^n$, et ils sont disjoints :

$$\begin{aligned}
\mathbb P(L_1 = L_2 \text{ ou } L_1 = -L_2) &= 2\cdot 2^{-n}\\
&= 2^{1-n}
\end{aligned}$$

Si $L_1 = \pm L_2$, la matrice est singulière, donc pour $n \ge 2$ :

$$\boxed{\mathbb P(\det M^{(n)} = 0) \ge 2^{1-n}}$$

### Q9
> [!INDICATION]
> Pour la réciproque, raisonner par la contraposée : si aucun $l_{j+1}$ n'est dans le Vect des précédents, que vaut $\dim\mathrm{Vect}(l_1,\dots,l_{j+1})$ ?

> [!INDICATION]
> Appliquer le critère aux lignes de $M^{(n)}$ (qui sont non nulles) : $\det M^{(n)} = 0$ équivaut à la liaison ; conclure par l'inégalité de l'union.

#### Solution

Si $l_{j+1} \in \mathrm{Vect}(l_1,\dots,l_j)$, la famille est liée. Réciproquement, si un tel $j$ n'existe pas, les dimensions augmentent de 1 à chaque étape à partir de $\dim\mathrm{Vect}(l_1) = 1$ (car $l_1 \ne 0$), d'où $\dim\mathrm{Vect}(l_1,\dots,l_n) = n$ : la famille est libre. Ainsi :

$$\boxed{l_1,\dots,l_n \text{ liés} \iff \exists j \in \{1,\dots,n-1\},\ l_{j+1} \in \mathrm{Vect}(l_1,\dots,l_j)}$$

Les lignes de $M^{(n)}$ étant non nulles, $\det M^{(n)} = 0 \iff$ elles sont liées, soit :

$$\{\det M^{(n)} = 0\} = \bigcup_{j=1}^{n-1} \{L_{j+1} \in \mathrm{Vect}(L_1,\dots,L_j)\}$$

et par inégalité de Boole :

$$\boxed{\mathbb P(\det M^{(n)} = 0) \le \sum_{j=1}^{n-1} \mathbb P\bigl(L_{j+1} \in \mathrm{Vect}(L_1,\dots,L_j)\bigr)}\,. \tag{2}$$

> [!METHODE]
> Pour minorer $\mathbb P(\det = 0)$, exhiber un événement simple de singularité (deux lignes proportionnelles) ; pour la majorer, décomposer selon le **premier rang de liaison** $j$ et utiliser l'inégalité de l'union — c'est (2), le point de départ de toute la démonstration.

### Q10
> [!INDICATION]
> Penser à $H^\perp$ : en prendre une base $(h_1,\dots,h_{n-d})$ et poser $\alpha_{i,j} = (h_i)_j$. Pourquoi $x \in H$ équivaut-il à $\langle h_i, x\rangle = 0$ pour tout $i$ ?

#### Solution

$H^\perp$ est de dimension $n-d$ ; soit $(h_1,\dots,h_{n-d})$ une base de $H^\perp$ et $\alpha_{i,j} = (h_i)_j$. Comme $(H^\perp)^\perp = H$, on a $x \in H \iff x \perp H^\perp \iff \langle h_i, x\rangle = 0$ pour tout $i$, c'est-à-dire :

$$x = (x_1,\dots,x_n) \in H \iff \begin{pmatrix} \alpha_{1,1} & \cdots & \alpha_{1,n}\\ \vdots & & \vdots\\ \alpha_{n-d,1} & \cdots & \alpha_{n-d,n} \end{pmatrix} \begin{pmatrix} x_1\\ \vdots\\ x_n \end{pmatrix} = \begin{pmatrix} 0\\ \vdots\\ 0 \end{pmatrix}$$

### Q11
> [!INDICATION]
> Appliquer le pivot de Gauss à la matrice $A$ de Q10 (rang $n-d$) : isoler les $n-d$ colonnes pivots et les $d$ colonnes restantes $i_1 < \dots < i_d$. Exprimer $x_P$ en fonction de $x_I$ pour $x \in \ker A$.

#### Solution

Soit $A$ la matrice $(n-d)\times n$ de Q10 : ses lignes forment une base de $H^\perp$, donc $\mathrm{rg}(A) = n-d$. Le pivot de Gauss fournit des colonnes pivots $p_1 < \dots < p_{n-d}$ telles que $A_P$ (sous-matrice extraite) soit inversible. Posons $\{i_1 < \dots < i_d\} = \{1,\dots,n\} \setminus \{p_1,\dots,p_{n-d}\}$. Pour $x \in H = \ker A$, on note $x_P$ et $x_I$ les coordonnées de $x$ sur les colonnes pivots et sur les colonnes $i_k$, et $A_I$ la sous-matrice des colonnes $i_k$ :

$$A_P x_P + A_I x_I = 0$$

Comme $A_P$ est inversible :

$$x_P = -A_P^{-1} A_I x_I$$

Donc $x \in H$ est déterminé par $(x_{i_1},\dots,x_{i_d})$, et tout $(y_1,\dots,y_d) \in \mathbb R^d$ fournit un unique tel $x$ :

$$\boxed{\forall (y_1,\dots,y_d)\in\mathbb R^d,\ \exists!\, x\in H,\ x_{i_k}=y_k \ (k=1,\dots,d)}$$

### Q12
> [!INDICATION]
> Q11 montre qu'un élément de $H$ est déterminé par $d$ coordonnées ; combien de valeurs $\pm1$ peuvent prendre ces $d$ coordonnées ?

> [!INDICATION]
> Pour la seconde inégalité : formule des probabilités totales sur $(l_1,\dots,l_j) \in (\{-1,1\}^n)^j$, indépendance des lignes (la loi conditionnelle de $L_{j+1}$ est sa loi), et dimension de $\mathrm{Vect}(l_1,\dots,l_j)$ au plus $j$.

#### Solution

D'après Q11, les valeurs de $L_1 \in H$ sont déterminées par $(L_1)_{i_1},\dots,(L_1)_{i_d} \in \{-1,1\}$, soit au plus $2^d$ possibilités :

$$|H \cap \{-1,1\}^n| \le 2^d$$

Comme chaque point de $\{-1,1\}^n$ a probabilité $2^{-n}$ :

$$\boxed{\mathbb P(L_1 \in H) \le 2^{d-n}}$$

Pour $j \in \{1,\dots,n-1\}$, par probabilités totales puis indépendance des lignes :

$$\mathbb P(L_{j+1}\in\mathrm{Vect}(L_1,\dots,L_j)) = \sum_{l_1,\dots,l_j} \mathbb P\bigl(L_{j+1}\in\mathrm{Vect}(l_1,\dots,l_j)\bigr)\,\mathbb P(L_1=l_1,\dots,L_j=l_j)$$

Comme $L_{j+1}$ a la même loi que $L_1$ et que $d = \dim\mathrm{Vect}(l_1,\dots,l_j) \le j$, chaque probabilité vaut au plus $2^{d-n} \le 2^{j-n}$. La somme des poids vaut 1, d'où :

$$\boxed{\mathbb P\bigl(L_{j+1}\in\mathrm{Vect}(L_1,\dots,L_j)\bigr) \le 2^{j-n}}\,. \tag{3}$$

> [!PIEGE]
> La dimension de $\mathrm{Vect}(l_1,\dots,l_j)$ est **au plus** $j$, pas égale à $j$ : c'est l'inégalité qui rend (3) valable sans hypothèse de rang.

### Q13
> [!INDICATION]
> L'orthogonal de $\mathrm{Vect}(l_1,\dots,l_q)$ est le noyau d'une matrice $q\times n$ à coefficients entiers ; que donne le pivot de Gauss sur les coefficients ?

> [!INDICATION]
> Pour obtenir des coordonnées entières, multiplier par le ppcm des dénominateurs.

#### Solution

$\dim\mathrm{Vect}(l_1,\dots,l_q) \le q < n$, donc l'orthogonal est non trivial. C'est le noyau de la matrice à coefficients entiers de lignes $l_1,\dots,l_q$ ; le pivot de Gauss fournit une base à coefficients rationnels du noyau, et en multipliant par le ppcm des dénominateurs :

$$\boxed{\exists\, v \in \mathbb Z^n \setminus \{0\},\quad v \perp \mathrm{Vect}(l_1,\dots,l_q)}$$

## Partie D — Théorème d'Erdős–Littlewood–Offord

**Rappel de cours.** Sur $\mathcal P(\{1,\dots,n\})$, deux parties sont **incomparables** si aucune n'est incluse dans l'autre ; une **anti-chaîne** est une partie dont les éléments sont deux à deux incomparables. Le **théorème de Sperner** affirme que $|\mathcal A| \le \binom{n}{[n/2]}$ ; on le démontre ici (Q15–Q18) par double dénombrement. L'**inégalité d'Erdős–Littlewood–Offord** borne la probabilité qu'une somme de Rademacher pondérée tombe dans un petit intervalle.

### Q14
> [!INDICATION]
> Deux parties distinctes de même cardinal ne peuvent pas être incluses l'une dans l'autre ; appliquer ensuite Q1 et (1) à $|\mathcal A_k| = \binom{n}{k}$.

#### Solution

Deux parties distinctes de même cardinal $k$ ne peuvent pas être incluses l'une dans l'autre : $\mathcal A_k$ est une anti-chaîne, et :

$$|\mathcal A_k| = \binom{n}{k}.$$

Pour $n \ge n_0$, d'après Q1 et (1) :

$$\begin{aligned}
\binom{n}{k} &\le \binom{n}{[n/2]}\\
&\le \frac{2^n}{\sqrt{n}}
\end{aligned}$$

d'où :

$$\boxed{|\mathcal A_k| \le \frac{2^n}{\sqrt{n}}}$$

### Q15
> [!INDICATION]
> Compter les bijections $\sigma$ telles que $\sigma(\{1,\dots,|A|\}) = A$ : décomposer selon l'image de $\{1,\dots,|A|\}$ puis celle du complémentaire.

#### Solution

Il y a $|A|!$ bijections de $\{1,\dots,|A|\}$ sur $A$, puis $(n-|A|)!$ bijections du complémentaire sur le complémentaire :

$$\boxed{|S_A| = |A|!\,(n-|A|)!}$$

### Q16
> [!INDICATION]
> Si $\sigma \in S_A \cap S_B$, comparer $|A|$ et $|B|$ pour exhiber une inclusion entre $A$ et $B$, et conclure avec la définition d'anti-chaîne.

#### Solution

Si $\sigma \in S_A \cap S_B$ et $|A| \le |B|$, alors $A = \sigma(\{1,\dots,|A|\}) \subseteq \sigma(\{1,\dots,|B|\}) = B$, ce qui contredit l'incomparabilité de $A \ne B$ dans l'anti-chaîne ; le cas $|B| \le |A|$ est symétrique. Donc :

$$\boxed{S_A \cap S_B = \varnothing}$$

### Q17
> [!INDICATION]
> Les $S_A$ sont deux à deux disjoints (Q16) et inclus dans l'ensemble des $n!$ permutations ; écrire $\sum_{A\in\mathcal A}|S_A| \le n!$ avec Q15, puis diviser par $n!$.

#### Solution

Avec $a_k$ = nombre d'éléments de $\mathcal A$ de cardinal $k$ :

$$\sum_{k=0}^{n} a_k\, k!\,(n-k)! = \sum_{A\in\mathcal A} |S_A|$$

$$\sum_{A\in\mathcal A} |S_A| \le n!$$

d'où, après division par $n!$ :

$$\boxed{\sum_{k=0}^{n} \frac{a_k}{\binom{n}{k}} \le 1}$$

### Q18
> [!INDICATION]
> Dans l'inégalité de Q17, minorer chaque $\frac{1}{\binom{n}{k}}$ par $\frac{1}{\binom{n}{[n/2]}}$ (Q1), puis reconnaître $|\mathcal A| = \sum_k a_k$.

#### Solution

Comme $\binom{n}{k} \le \binom{n}{[n/2]}$, on a $\frac{1}{\binom{n}{k}} \ge \frac{1}{\binom{n}{[n/2]}}$, donc :

$$\begin{aligned}
1 &\ge \sum_{k=0}^{n} \frac{a_k}{\binom{n}{k}}\\
&\ge \sum_{k=0}^{n} \frac{a_k}{\binom{n}{[n/2]}}\\
&= \frac{|\mathcal A|}{\binom{n}{[n/2]}}
\end{aligned}$$

d'où :

$$\boxed{|\mathcal A| \le \binom{n}{[n/2]}}\quad\text{(Sperner)}$$

> [!METHODE]
> La preuve de Sperner par les $S_A$ est un **double dénombrement** classique : deux à deux disjointes, les $S_A$ ont pour cardinaux $k!(n-k)!$. C'est la technique à retenir.

### Q19
> [!INDICATION]
> Réécrire $s_A = 2\sum_{j\in A} v_j - \sum_{j=1}^n v_j$, puis calculer $s_B - s_A$ lorsque $A \subsetneq B$ (utiliser $v_j \ge 1$).

#### Solution

$s_A = \sum_{j\in A} v_j - \sum_{j\notin A} v_j = 2\sum_{j\in A} v_j - \sum_{j=1}^{n} v_j$. Si $A \subsetneq B$ :

$$s_B - s_A = 2\sum_{j\in B\setminus A} v_j$$

Comme $B\setminus A \ne \varnothing$ et $v_j \ge 1$ :

$$\boxed{s_B - s_A \ge 2}$$

### Q20
> [!INDICATION]
> Identifier $\{-1,1\}^n$ à $\mathcal P(\{1,\dots,n\})$ par $\varepsilon \mapsto \{j : \varepsilon_j = 1\}$ ; alors $\langle L_1, v\rangle = s_{A_\varepsilon}$.

> [!INDICATION]
> Montrer que $\{A : s_A \in J\}$ est une anti-chaîne : si $A \subsetneq B$ étaient dans $J$, Q19 contredirait le fait que $J$ est ouvert de longueur 2. Conclure par Sperner (Q18) et (1).

> [!INDICATION]
> Cas $|v_j| \ge 1$ seulement : se ramener à $|v|$ par le changement de signes $\varepsilon_j \mapsto \varepsilon_j\,\mathrm{sign}(v_j)$, qui préserve la loi uniforme.

#### Solution

On identifie $\{-1,1\}^n$ à $\mathcal P(\{1,\dots,n\})$ par la bijection $\varepsilon \mapsto A_\varepsilon = \{j : \varepsilon_j = 1\}$ ; alors $\langle L_1, v\rangle = \sum_j \varepsilon_j v_j = s_{A_\varepsilon}$. Soit $\mathcal F = \{A : s_A \in J\}$. Si $A \subsetneq B$ dans $\mathcal F$, Q19 donne $s_B - s_A \ge 2$, impossible dans un intervalle ouvert de longueur 2. Donc $\mathcal F$ est une anti-chaîne, d'où pour $n \ge n_0$ :

$$\begin{aligned}
|\mathcal F| &\le \binom{n}{[n/2]}\\
&\le \frac{2^n}{\sqrt{n}}
\end{aligned}$$

Comme $\mathbb P(\langle L_1, v\rangle \in J) = |\mathcal F|/2^n$ :

$$\boxed{\mathbb P(\langle L_1, v\rangle \in J) \le \frac{1}{\sqrt{n}}}$$

Pour le cas $|v_j| \ge 1$, notons $|v| = (|v_1|,\dots,|v_n|)$. Le changement de signes bijectif $\varepsilon_j \mapsto \varepsilon_j\,\mathrm{sign}(v_j)$ échange $\langle L_1,v\rangle$ et $\langle L_1,|v|\rangle$ sans changer la loi uniforme : le résultat précédent s'applique à $|v|$.

> [!PIEGE]
> C'est le caractère **ouvert** de $J$ qui compte : deux points d'un intervalle ouvert de longueur 2 diffèrent de strictement moins de 2, ce qui est incompatible avec $s_B - s_A \ge 2$ : l'ensemble $\{A : s_A \in J\}$ ne contient aucune inclusion stricte.

## Partie E — Universalité

**Rappel de cours.** **Inégalité de l'union (Boole)** : $\mathbb P(\bigcup A_i) \le \sum \mathbb P(A_i)$. Pour $\varepsilon$ fixé, $\mathbb P(\forall m,\ M_{i,j_m} = \varepsilon_m) = 2^{-k}$ par indépendance. On utilisera $\ln(1-x) \le -x$ et $2^{\ln n} = n^{\ln 2}$.

### Q21
> [!INDICATION]
> Nier la définition de la $k$-universalité : il existe des colonnes $j_1<\dots<j_k$ et un motif $\varepsilon$ tels qu'aucun $L_i$ ne réalise $\varepsilon$ sur ces colonnes.

> [!INDICATION]
> Traduire « $L_i$ ne réalise pas $\varepsilon$ » par : $\exists m \in \{1,\dots,k\}$ tel que $M_{i,j_m} \ne \varepsilon_m$ ; écrire alors l'événement comme une union sur $(j,\varepsilon)$ d'une intersection sur $i$.

#### Solution

Si $V = \{L_1,\dots,L_d\}$ n'est pas $k$-universel, il existe $j_1 < \dots < j_k$ et $\varepsilon \in \{-1,1\}^k$ tels que $\forall i \in \{1,\dots,d\},\ \exists m : M_{i,j_m} \ne \varepsilon_m$. D'où :

$$\boxed{\{L_1,\dots,L_d \text{ non } k\text{-universel}\} \subseteq \bigcup_{j_1<\dots<j_k}\ \bigcup_{\varepsilon\in\{-1,1\}^k}\ \bigcap_{i=1}^{d}\ \bigcup_{m=1}^{k} \{M_{i,j_m}\ne\varepsilon_m\}}$$

### Q22
> [!INDICATION]
> Inégalité de l'union sur les $\binom{n}{k}$ choix de colonnes et les $2^k$ motifs.

> [!INDICATION]
> Pour $(j,\varepsilon)$ fixés, utiliser l'indépendance des $d$ lignes : la probabilité vaut $(1-2^{-k})^d$, car $\mathbb P(\forall m,\ M_{i,j_m}=\varepsilon_m) = 2^{-k}$.

#### Solution

Pour $(j,\varepsilon)$ fixés, par indépendance des $d$ lignes :

$$\mathbb P\Bigl(\bigcap_{i=1}^{d}\bigcup_{m=1}^{k}\{M_{i,j_m}\ne\varepsilon_m\}\Bigr) = (1-2^{-k})^d$$

d'où, par inégalité de l'union :

$$\boxed{\mathbb P(\{L_1,\dots,L_d\}\text{ non }k\text{-universel}) \le \binom{n}{k} 2^k (1-2^{-k})^d}$$

### Q23
> [!INDICATION]
> Majorer $(1-2^{-k})^d$ par $e^{-d/2^k}$ et $\binom{n}{k}2^k$ par $2n^k$ grâce à Q3.

> [!INDICATION]
> Avec $d \ge n/2$ et $k \le \ln n$, minorer $d/2^k$ par $\frac12 n^{1-\ln 2}$ et conclure en comparant $n^{1-\ln 2} = n^{0{,}30\dots}$ à $(\ln n)^2$.

#### Solution

Notons $p$ la probabilité que $\{L_1,\dots,L_d\}$ ne soit pas $k$-universel. On applique Q22, Q3 et $(1-2^{-k})^d \le e^{-d/2^k}$. Puis $d \ge n/2$ et $k \le \ln n$ donnent $n^k \le e^{(\ln n)^2}$ et $\frac{d}{2^k} \ge \frac12 n^{1-\ln 2}$ :

$$\begin{aligned}
p &\le \binom{n}{k}2^k e^{-d/2^k}\\
&\le 2n^k e^{-d/2^k}\\
&\le 2\exp\Bigl((\ln n)^2 - \tfrac12 n^{1-\ln 2}\Bigr)
\end{aligned}$$

Ce majorant ne dépend ni de $d$ ni de $k$. Comme $1-\ln 2 > 0$, par croissances comparées :

$$(\ln n)^2 + \ln n + \ln 2 - \tfrac12 n^{1-\ln 2} \xrightarrow[n\to\infty]{} -\infty$$

Le majorant est donc inférieur à $\frac1n$ à partir d'un rang qui ne dépend ni de $d$ ni de $k$ :

$$\boxed{\mathbb P(\{L_1,\dots,L_d\}\text{ non }k\text{-universel}) \le \frac{1}{n}}\,. \tag{4}$$

> [!METHODE]
> Dès qu'un événement est « il existe un mauvais motif parmi $2^k$ », penser inégalité de l'union d'abord, puis $(1-2^{-k})^d \le e^{-d/2^k}$ : la borne devient petite quand $d \gg 2^k$.

### Q24
> [!INDICATION]
> Raisonner par l'absurde : si $v$ a au plus $k$ coordonnées non nulles, compléter son support en un $k$-uplet de colonnes $j_1<\dots<j_k$.

> [!INDICATION]
> Choisir le motif $\varepsilon_m = \mathrm{sign}(v_{j_m})$ ; la $k$-universalité fournit $v' \in V$ tel que $\langle v, v'\rangle > 0$, contredisant $v \in V^\perp$.

#### Solution

Si le support $S$ de $v$ a au plus $k$ éléments, on le complète en $j_1 < \dots < j_k$ (possible car $k \le n$). Pour $\varepsilon_m = \mathrm{sign}(v_{j_m})$ si $v_{j_m}\ne0$ (et $1$ sinon), la $k$-universalité donne $v' \in V$ avec $v'_{j_m} = \varepsilon_m$ pour tout $m$, d'où :

$$\begin{aligned}
\langle v, v'\rangle &= \sum_{m=1}^{k} |v_{j_m}|\\
&> 0
\end{aligned}$$

car $v \ne 0$ et son support est contenu dans $\{j_1,\dots,j_k\}$. Cela contredit $v \in V^\perp$. Donc :

$$\boxed{v \text{ a au moins } k+1 \text{ coordonnées non nulles}}$$

> [!PIEGE]
> La $k$-universalité porte sur des $k$-uplets de colonnes exactement : si le support de $v$ a moins de $k$ éléments, il faut le compléter, avec un signe arbitraire là où $v_{j_m} = 0$.

### Q25
> [!INDICATION]
> Justifier $L_1 \in \mathrm{Vect}(V) \Rightarrow \langle L_1,v\rangle = 0$ (car $v \in V^\perp \subseteq \mathrm{Vect}(V)^\perp$).

> [!INDICATION]
> Appliquer Q13 (coordonnées entières de $v$), Q24 ($m \ge k+1$ coordonnées non nulles), puis Q20 en dimension $m$ avec $J = \mathopen{]-1},1\mathclose{[}$ : seules comptent les coordonnées de $L_1$ situées dans le support de $v$.

#### Solution

$v \in V^\perp$ entraîne $v \in \mathrm{Vect}(V)^\perp$, donc $L_1 \in \mathrm{Vect}(V) \Rightarrow \langle L_1,v\rangle = 0$, d'où :

$$\mathbb P(L_1 \in \mathrm{Vect}(V)) \le \mathbb P(\langle L_1, v\rangle = 0).$$

Par Q13 on prend $v \in \mathbb Z^n\setminus\{0\}$ ; par Q24 il a $m \ge k+1$ coordonnées non nulles, de valeur absolue $\ge 1$. Avec $J = \mathopen{]-1},1\mathclose{[}$ (ouvert, longueur 2). Le produit $\langle L_1, v\rangle$ ne dépend que des $m$ coordonnées de $L_1$ situées dans le support de $v$, qui forment un vecteur de Rademacher de taille $m$. Par Q20 en dimension $m$, pour $m$ assez grand :

$$\begin{aligned}
\mathbb P(\langle L_1, v\rangle = 0) &\le \mathbb P(\langle L_1, v\rangle \in J)\\
&\le \frac{1}{\sqrt{m}}\\
&\le \frac{1}{\sqrt{k+1}}
\end{aligned}$$

Pour $k$ assez grand (alors $m \ge k+1$ est assez grand au sens de Q20) :

$$\boxed{\mathbb P(L_1 \in \mathrm{Vect}(V)) \le k^{-1/2}}\,. \tag{5}$$

> [!METHODE]
> Chaîne d'implications clé : $L_1 \in \mathrm{Vect}(V) \Rightarrow \langle L_1,v\rangle = 0$, puis Q20 restreinte aux $m \ge k+1$ coordonnées non nulles de $v$ : c'est cette borne en $k^{-1/2}$ qui fera fonctionner Q26.

### Q26
> [!INDICATION]
> Poser $k = [\ln n]$. Pour chaque $j$ de la somme, distinguer selon que $V_j = \{L_1,\dots,L_j\}$ est $k$-universel ou non ; dans le cas non universel, utiliser Q23 avec $d = j \ge n-t_n+1 \ge n/2$.

> [!INDICATION]
> Dans le cas $k$-universel : comme $j \le n-1$, $\mathrm{Vect}(V_j)^\perp \ne \{0\}$ ; choisir $v$ dans cet orthogonal et appliquer Q24–Q25 à $L_{j+1}$, indépendante de $L_1,\dots,L_j$ et de même loi.

> [!INDICATION]
> Sommer les $t_n - 1$ termes. Pour obtenir la constante 2, étudier la limite de $\sqrt{\ln n}\,\bigl(\frac1n + \frac{1}{\sqrt{[\ln n]}}\bigr)$ à l'aide de $[\ln n] > \ln n - 1$.

#### Solution

Soit $k = [\ln n]$. Comme $t_n/n \to 0$, pour $n$ assez grand $t_n \le n/2$, donc $n-t_n \ge n/2$ et $j \ge n/2$ dans toute la somme. Pour $j \in \{n-t_n+1,\dots,n-1\}$, posons $V_j = \{L_1,\dots,L_j\}$ et séparons selon que $V_j$ est $k$-universel ou non :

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

> [!PIEGE]
> Dans le cas non $k$-universel, Q25 ne s'applique pas : on majore la probabilité conditionnelle par 1, mais ce cas ne pèse que $\mathbb P(V_j \text{ non } k\text{-universel}) \le \frac1n$ par (4).

## Partie F — Théorème de Komlós

**Rappel de cours.** Stratégie : minorer $\mathbb P(\det = 0)$ par un événement simple (Q8) et la majorer par (2) ; couper la somme (2) en « petits rangs » (borne (3), géométrique) et « grands rangs » (borne (6), via la $k$-universalité).

### Q27
> [!INDICATION]
> Partir de (2), couper la somme à $j = n-t_n$ : utiliser (3) sur $\{1,\dots,n-t_n\}$ (somme géométrique) et (6) sur $\{n-t_n+1,\dots,n-1\}$.

> [!INDICATION]
> Choisir $t_n$ croissante avec $t_n \to \infty$, $t_n/n \to 0$ et $t_n/\sqrt{\ln n} \to 0$, par exemple $t_n = [\ln\ln n]$. Conclure.

#### Solution

D'après (2) :

$$\mathbb P(\det M^{(n)} = 0) \le \sum_{j=1}^{n-t_n} \mathbb P\bigl(L_{j+1}\in\mathrm{Vect}(L_1,\dots,L_j)\bigr) + \sum_{j=n-t_n+1}^{n-1} \mathbb P\bigl(L_{j+1}\in\mathrm{Vect}(L_1,\dots,L_j)\bigr).$$

Par (3), la première somme est majorée par une somme géométrique :

$$\sum_{j=1}^{n-t_n} 2^{j-n} \le 2^{-n}\cdot 2^{n-t_n+1}$$

soit $2^{1-t_n}$. Par (6), la seconde est au plus $\frac{2t_n}{\sqrt{\ln n}}$ pour $n$ assez grand. On choisit $t_n = [\ln\ln n]$ pour $n \ge 3$ et $t_n = 0$ pour $n \le 2$ : c'est une suite croissante d'entiers, $t_n \to\infty$ et $t_n/n \to 0$. Alors pour $n$ assez grand :

$$\mathbb P(\det M^{(n)} = 0) \le 2^{1-t_n} + \frac{2t_n}{\sqrt{\ln n}}$$

Ce majorant tend vers 0, car $t_n \to \infty$ et $\frac{t_n}{\sqrt{\ln n}} \le \frac{\ln\ln n}{\sqrt{\ln n}} \to 0$ (croissances comparées), d'où :

$$\boxed{\lim_{n\to\infty} \mathbb P(\det M^{(n)} = 0) = 0}\quad\text{(théorème de Komlós)}$$

## Bilan

**Méthodes à retenir** :

- **Binomiaux (A)** : rapport $\frac{\binom{n}{k+1}}{\binom{n}{k}} = \frac{n-k}{k+1}$, symétrie, Stirling pour l'équivalent central $\binom{n}{[n/2]} \sim 2^n\sqrt{2/(\pi n)}$ (Q1–Q2) ; $\binom{n}{k}2^k \le 2n^k$ (Q3).
- **Probabilités sur $\{-1,1\}^n$ (B, C)** : indépendance et centrage des coefficients de Rademacher (Q5–Q7) ; $\det = 0 \iff$ lignes liées, d'où la décomposition (2) par premier rang de liaison (Q9) ; $\mathbb P(L_1 \in H) \le 2^{d-n}$ par le pivot de Gauss (Q10–Q12), et (3) par probabilités totales ; vecteur entier dans l'orthogonal (Q13).
- **Sperner et Erdős–Littlewood–Offord (D)** : double dénombrement des $S_A$ (Q15–Q18) ; l'ensemble $\{A : s_A \in J\}$ est une anti-chaîne quand $J$ est ouvert de longueur 2 et $v_j \ge 1$ (Q19–Q20), d'où $\mathbb P(\langle L_1,v\rangle \in J) \le 1/\sqrt{n}$.
- **Universalité (E)** : inégalité de l'union sur colonnes et motifs (Q21–Q22), borne $\le 1/n$ si $d \ge n/2$, $k \le \ln n$ et $n$ assez grand (Q23) ; un vecteur de $V^\perp$ d'un ensemble $k$-universel a $\ge k+1$ coordonnées non nulles (Q24), d'où $\mathbb P(L_1 \in \mathrm{Vect}(V)) \le k^{-1/2}$ (Q25) ; somme des grands rangs $\le 2t_n/\sqrt{\ln n}$ (Q26).
- **Conclusion (F)** : $t_n = [\ln\ln n]$, (2) + (3) + (6) donnent $\mathbb P(\det M^{(n)} = 0) \le 2^{1-t_n} + 2t_n/\sqrt{\ln n} \to 0$ (Q27).

**Pré-requis à revoir** : formule de Stirling et coefficients binomiaux ; indépendance, formule des probabilités totales, inégalité de l'union ; rang, pivot de Gauss, orthogonal et noyau. Les anti-chaînes, le théorème de Sperner et l'inégalité d'Erdős–Littlewood–Offord sont hors programme : le sujet les définit et les fait démontrer.

**Questions classiques transposables à d'autres sujets** : Q2 (équivalent du coefficient central), Q9 (décomposition par premier rang de liaison), Q11–Q12 (pivot de Gauss et borne $2^{d-n}$ sur $\mathbb P(L \in H)$), Q17–Q18 (Sperner par double dénombrement), Q20 (Erdős–Littlewood–Offord), Q22–Q23 (inégalité de l'union sur les motifs), Q24–Q25 (orthogonal d'un ensemble universel et Erdős–Littlewood–Offord local), Q26–Q27 (choix de $t_n$ et conclusion).
# Mines-Ponts MP — Maths 2 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Problème unique, « Norme d'une matrice aléatoire », en **quatre parties mutuellement indépendantes** et **20 questions** (épreuve de 4 heures, calculatrices interdites). L'objectif est une **inégalité de concentration** pour la norme opérationnelle d'une matrice aléatoire dont les coefficients sont mutuellement indépendants et « uniformément sous-gaussiens ».

- **Partie A (Q1–Q7)** : norme d'opérateur $\|M\|_{op} = \max_{x \in S^{n-1}} \|Mx\|$ — compacité de la sphère, axiomes de norme, cas symétrique (rayon spectral), matrice $J_n$, encadrement $\max_{i,j}|M_{ij}| \leq \|M\|_{op} \leq \|M\|_F$ et condition de rang pour l'égalité, matrices de $\Sigma_n$ atteignant $n$ ;
- **Partie B (Q8–Q14)** : variables aléatoires $\alpha$-sous-gaussiennes — $\operatorname{ch}(t) \leq e^{t^2/2}$, inégalité de convexité, variables bornées centrées, stabilité par combinaison à coefficients de norme 1 et par indépendance, inégalité de Chernoff, lien espérance/queue $\sum_k \mathbb{P}(X \geq k)$, inégalité d'Orlicz $\mathbb{E}[e^{X^2/(4\alpha^2)}] \leq 5$ ;
- **Partie C (Q15–Q18)** : recouvrements de la sphère — recouvrement fini d'un compact (Bolzano-Weierstrass), ensembles $\varepsilon$-séparés, cardinal $\leq ((2+\varepsilon)/\varepsilon)^n$ par le volume, existence d'un $1/2$-recouvrement de $S^{n-1}$ par au plus $5^n$ points ;
- **Partie D (Q19–Q20)** : application — chaque composante de $y = M^{(n)}x$ est $\alpha$-sous-gaussienne, $\mathbb{E}[e^{\gamma\|y\|^2}] \leq 5^n$, puis $P(\|M^{(n)}\|_{op} \geq 2r\sqrt{n}) \leq 25^n e^{-\gamma r^2 n}$ avec $\gamma = 1/(4\alpha^2)$.

Notions mobilisées : compacité, norme euclidienne et norme d'opérateur, diagonalisation des matrices symétriques réelles, rang, probabilités discrètes (Markov, indépendance, espérance), séries entières et fonction $\zeta$, volume abstrait sur les compacts.

**Limite de la source** : extraction texte du sujet avec des signes OCR dégradés ($\geq$ lu « Ê », $\leq$ lu « É », exposants perdus) ; les lectures retenues, cohérentes avec l'énoncé et redémontrées ici, sont listées dans la revue. Aucune figure dans le sujet.

## Partie A — Norme d'opérateur d'une matrice

### Q1
#### Solution

La sphère $S^{n-1} = \{x \in \mathbb{R}^n : \|x\| = 1\}$ est l'image réciproque du fermé $\{1\}$ par l'application continue $x \mapsto \|x\|$ : elle est **fermée** ; elle est **bornée** puisque la norme y vaut constamment 1. En dimension finie, fermée et bornée équivaut à compact (théorème de Heine) : **$S^{n-1}$ est un compact de $\mathbb{R}^n$**.

L'application $x \mapsto \|Mx\|$ est continue sur $\mathbb{R}^n$ (composée de l'endomorphisme $M$, continu en dimension finie, et de la norme, continue). Toute fonction continue réelle sur un compact atteint ses bornes : il existe $x_0 \in S^{n-1}$ tel que

$$\|Mx_0\| = \max_{x \in S^{n-1}} \|Mx\|$$

ce qui fonde la définition

$$\boxed{\|M\|_{op} = \max_{x \in S^{n-1}} \|Mx\|}$$

### Q2
#### Solution

Vérifions les trois axiomes d'une norme sur $M_n(\mathbb{R})$.

**Séparation.** Si $\|M\|_{op} = 0$, alors $\|Mx\| = 0$ pour tout $x \in S^{n-1}$. Si $x \neq 0$, alors $x/\|x\| \in S^{n-1}$ et, par positivité de la norme,

$$\begin{aligned}
\|Mx\| &= \|x\|\, \|M(x/\|x\|)\| \\
&= 0
\end{aligned}$$

donc $Mx = 0$ pour tout $x \in \mathbb{R}^n$, c'est-à-dire $M = 0$.

**Homogénéité.** Pour $\lambda \in \mathbb{R}$ et $x \in S^{n-1}$ :

$$\|\lambda M x\| = |\lambda|\, \|Mx\|$$

et en passant au maximum sur $S^{n-1}$ : $\|\lambda M\|_{op} = |\lambda|\, \|M\|_{op}$.

**Inégalité triangulaire.** Pour $M, N \in M_n(\mathbb{R})$ et $x \in S^{n-1}$ :

$$\begin{aligned}
\|(M+N)x\| &\leq \|Mx\| + \|Nx\| \\
&\leq \|M\|_{op} + \|N\|_{op}
\end{aligned}$$

d'où, au max, $\|M+N\|_{op} \leq \|M\|_{op} + \|N\|_{op}$.

**Inégalité demandée.** Si $x = y$, elle est triviale. Sinon $u = (x-y)/\|x-y\| \in S^{n-1}$, donc

$$\begin{aligned}
\|Mx - My\| &= \|M(x-y)\| \\
&= \|x-y\|\, \|Mu\| \\
&\leq \|x-y\|\, \|M\|_{op}
\end{aligned}$$

### Q3
#### Solution

**Cas d'une matrice diagonale.** Soit $M = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$. Pour $x \in S^{n-1}$ :

$$\begin{aligned}
\|Mx\|^2 &= \sum_{i=1}^n \lambda_i^2 x_i^2 \\
&\leq \max_{1 \leq i \leq n} \lambda_i^2
\end{aligned}$$

car $\sum_i x_i^2 = 1$. En prenant $x = e_j$ où $j$ réalise le max de $|\lambda_i|$, on obtient $\|Me_j\| = |\lambda_j|$ : la borne est atteinte, donc

$$\|M\|_{op} = \max_{1 \leq i \leq n} |\lambda_i|$$

**Cas symétrique général.** $M$ symétrique réelle est diagonalisable dans une base orthonormée : $M = P D P^{-1}$ avec $P$ orthogonale et $D = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$ où les $\lambda_i$ sont les valeurs propres. Pour $x \in S^{n-1}$, posons $y = P^{-1}x$. Une matrice orthogonale conserve la norme, donc $\|y\| = \|x\| = 1$, et

$$\begin{aligned}
\|Mx\| &= \|P D P^{-1} x\| \\
&= \|D y\|
\end{aligned}$$

L'application $x \mapsto P^{-1}x$ est une bijection de $S^{n-1}$ sur elle-même, d'où

$$\begin{aligned}
\|M\|_{op} &= \max_{y \in S^{n-1}} \|Dy\| \\
&= \max_{1 \leq i \leq n} |\lambda_i|
\end{aligned}$$

Comme $\sigma(M) = \{\lambda_1, \dots, \lambda_n\}$ :

$$\boxed{\|M\|_{op} = \max\{ |\lambda| : \lambda \in \sigma(M) \}}$$

### Q4
#### Solution

Pour $x \in \mathbb{R}^n$, $J_n x = \big(\sum_{j=1}^n x_j\big) \mathbf{1}$ où $\mathbf{1} = (1, \dots, 1)^T$. Ainsi :

- $J_n \mathbf{1} = n \mathbf{1}$ : **$n$ est valeur propre**, et l'espace propre associé est la droite $E_n = \operatorname{Vect}(\mathbf{1})$, de **dimension 1** ;
- $\ker J_n = \{ x \in \mathbb{R}^n : \sum_{j=1}^n x_j = 0 \} = \mathbf{1}^{\perp}$ : c'est un hyperplan, de **dimension $n-1$**, associé à la valeur propre **0**.

Les dimensions sommant à $n$, on a $\sigma(J_n) = \{0, n\}$ (0 avec multiplicité $n-1$, $n$ avec multiplicité 1 ; pour $n = 1$, seul 1 apparaît). $J_n$ est symétrique, donc par Q3 :

$$\boxed{\|J_n\|_{op} = n}$$

### Q5
#### Solution

Fixons $i, j$. Le vecteur $e_j$ est sur la sphère, et $(Me_j)_i = M_{ij}$, donc

$$\begin{aligned}
|M_{ij}| &\leq \|Me_j\| \\
&\leq \max_{x \in S^{n-1}} \|Mx\| \\
&= \|M\|_{op}
\end{aligned}$$

d'où, pour tous $i, j$ :

$$\boxed{\max_{1 \leq i,j \leq n} |M_{ij}| \leq \|M\|_{op}}$$

### Q6
#### Solution

Pour $x \in S^{n-1}$, appliquons Cauchy-Schwarz dans $\mathbb{R}^n$ à chaque ligne de $M$ :

$$\begin{aligned}
\|Mx\|^2 &= \sum_{i=1}^n \Big(\sum_{j=1}^n M_{ij} x_j\Big)^2 \\
&\leq \sum_{i=1}^n \Big(\sum_{j=1}^n M_{ij}^2\Big) \Big(\sum_{j=1}^n x_j^2\Big) \\
&= \sum_{i=1}^n \sum_{j=1}^n M_{ij}^2
\end{aligned}$$

puisque $\sum_j x_j^2 = \|x\|^2 = 1$. En passant au max sur $S^{n-1}$ :

$$\boxed{\|M\|_{op} \leq \sqrt{\sum_{i=1}^n \sum_{j=1}^n M_{ij}^2}}$$

**Condition d'égalité.** Notons $\|M\|_F = \sqrt{\sum_{i,j} M_{ij}^2}$. L'égalité $\|M\|_{op} = \|M\|_F$ signifie qu'il existe $x \in S^{n-1}$ avec $\|Mx\| = \|M\|_F$. Or le calcul ci-dessus est une somme d'inégalités de Cauchy-Schwarz (une par ligne) : l'égalité globale exige l'égalité dans chaque ligne, donc chaque ligne de $M$ est colinéaire au vecteur $x$. Toutes les lignes sont alors colinéaires entre elles :

$$\operatorname{rang}(M) \leq 1$$

Réciproquement, si $\operatorname{rang}(M) \leq 1$, écrivons $M = u\, {}^t v$ avec $u, v \in \mathbb{R}^n$. Si $M = 0$, l'égalité est réalisée. Sinon, prenons $x = v/\|v\| \in S^{n-1}$ :

$$\begin{aligned}
\|Mx\| &= \|u\|\, \frac{|{}^t v\, v|}{\|v\|} \\
&= \|u\|\, \|v\| \\
&= \|M\|_F
\end{aligned}$$

**L'égalité a lieu si et seulement si $\operatorname{rang}(M) \leq 1$.**

### Q7
#### Solution

Si $M \in \Sigma_n$, alors $|M_{ij}| \leq 1$ pour tous $i, j$, donc par Q6 :

$$\begin{aligned}
\|M\|_{op} &\leq \sqrt{\sum_{i,j} M_{ij}^2} \\
&\leq \sqrt{n^2} \\
&= n
\end{aligned}$$

**Caractérisation de l'égalité.** $\|M\|_{op} = n$ exige les deux égalités dans la chaîne précédente : d'une part $\sum_{i,j} M_{ij}^2 = n^2$ avec $|M_{ij}| \leq 1$, donc tous les $M_{ij} = \pm 1$ ; d'autre part $\|M\|_{op} = \|M\|_F$, donc par Q6 $\operatorname{rang}(M) \leq 1$. Un rang $\leq 1$ avec toutes les entrées $\pm 1$ s'écrit $M = u\, {}^t v$ avec $u, v \in \{\pm 1\}^n$.

Réciproquement, si $M = u\, {}^t v$ avec $u, v \in \{\pm 1\}^n$, alors $M \in \Sigma_n$ et, pour $x = v/\sqrt{n} \in S^{n-1}$ :

$$\begin{aligned}
(Mx)_i &= u_i \sum_{j=1}^n v_j \frac{v_j}{\sqrt{n}} \\
&= u_i \sqrt{n}
\end{aligned}$$

donc $\|Mx\| = n$, d'où $\|M\|_{op} = n$.

**Les matrices de $\Sigma_n$ telles que $\|M\|_{op} = n$ sont exactement les $M = u\, {}^t v$ avec $u, v \in \{\pm 1\}^n$.** Deux couples $(u, v)$ et $(-u, -v)$ donnent la même matrice, et il n'y a pas d'autre redondance : leur nombre est

$$\boxed{\frac{2^n \times 2^n}{2} = 2^{2n-1}}$$

## Partie B — Variables aléatoires sous-gaussiennes

### Q8
#### Solution

La fonction ch est développable en série entière sur $\mathbb{R}$, de rayon infini :

$$\operatorname{ch}(t) = \sum_{k=0}^{+\infty} \frac{t^{2k}}{(2k)!}$$

et

$$\begin{aligned}
\exp\Big(\frac{t^2}{2}\Big) &= \sum_{k=0}^{+\infty} \frac{1}{k!} \Big(\frac{t^2}{2}\Big)^k \\
&= \sum_{k=0}^{+\infty} \frac{t^{2k}}{2^k k!}
\end{aligned}$$

Pour tout $k \geq 0$ :

$$\begin{aligned}
(2k)! &= 2^k k! \times \big(1 \cdot 3 \cdot 5 \cdots (2k-1)\big) \\
&\geq 2^k k!
\end{aligned}$$

donc $\frac{1}{(2k)!} \leq \frac{1}{2^k k!}$. Les termes $t^{2k}$ étant tous positifs, la comparaison terme à terme licite :

$$\boxed{\operatorname{ch}(t) \leq \exp\Big(\frac{t^2}{2}\Big) \quad \text{pour tout } t \in \mathbb{R}}$$

### Q9
#### Solution

La fonction $x \mapsto e^{tx}$ est convexe sur $\mathbb{R}$ (sa dérivée seconde $t^2 e^{tx}$ est positive). Pour $x \in [-1, 1]$ :

$$x = \frac{1+x}{2} \cdot 1 + \frac{1-x}{2} \cdot (-1)$$

avec des poids $\frac{1+x}{2} \geq 0$ et $\frac{1-x}{2} \geq 0$ dont la somme vaut 1. La convexité donne exactement :

$$\boxed{\exp(tx) \leq \frac{1+x}{2} \exp(t) + \frac{1-x}{2} \exp(-t)}$$

### Q10
#### Solution

Soit $X$ bornée par 1 ($|X| \leq 1$ presque sûrement) et centrée. Pour tout $t \in \mathbb{R}$ et tout $\omega \in \Omega$, $X(\omega) \in [-1, 1]$, donc par Q9 :

$$\exp(t X(\omega)) \leq \frac{1+X(\omega)}{2} e^t + \frac{1-X(\omega)}{2} e^{-t}$$

Par positivité et linéarité de l'espérance, et comme $\mathbb{E}[X] = 0$ :

$$\begin{aligned}
\mathbb{E}\big[e^{tX}\big] &\leq \frac{1+\mathbb{E}[X]}{2} e^t + \frac{1-\mathbb{E}[X]}{2} e^{-t} \\
&= \frac{e^t + e^{-t}}{2} \\
&= \operatorname{ch}(t)
\end{aligned}$$

Par Q8, $\mathbb{E}[e^{tX}] \leq e^{t^2/2}$ pour tout $t$ : **$X$ est 1-sous-gaussienne**.

Si maintenant $|X| \leq \alpha$ avec $\alpha > 0$ et $X$ centrée, posons $Y = X/\alpha$. Alors $|Y| \leq 1$ et $\mathbb{E}[Y] = 0$, donc $Y$ est 1-sous-gaussienne. Pour tout $t \in \mathbb{R}$ :

$$\begin{aligned}
\mathbb{E}\big[e^{tX}\big] &= \mathbb{E}\big[e^{(t\alpha) Y}\big] \\
&\leq \exp\Big(\frac{(t\alpha)^2}{2}\Big) \\
&= \exp\Big(\frac{\alpha^2 t^2}{2}\Big)
\end{aligned}$$

**$X$ est $\alpha$-sous-gaussienne.**

### Q11
#### Solution

Soit $t \in \mathbb{R}$. Par indépendance mutuelle des $X_i$, les variables $e^{t\mu_i X_i}$ sont mutuellement indépendantes, donc

$$\mathbb{E}\Big[\exp\Big(t \sum_{i=1}^n \mu_i X_i\Big)\Big] = \prod_{i=1}^n \mathbb{E}\big[e^{t \mu_i X_i}\big]$$

Chaque $X_i$ étant $\alpha$-sous-gaussienne :

$$\mathbb{E}\big[e^{t\mu_i X_i}\big] \leq \exp\Big(\frac{\alpha^2 t^2 \mu_i^2}{2}\Big)$$

d'où

$$\begin{aligned}
\mathbb{E}\Big[\exp\Big(t\sum_{i=1}^n \mu_i X_i\Big)\Big] &\leq \exp\Big(\frac{\alpha^2 t^2}{2} \sum_{i=1}^n \mu_i^2\Big) \\
&= \exp\Big(\frac{\alpha^2 t^2}{2}\Big)
\end{aligned}$$

car $\sum_{i=1}^n \mu_i^2 = 1$. **La variable $\sum_{i=1}^n \mu_i X_i$ est $\alpha$-sous-gaussienne.**

### Q12
#### Solution

Soit $t > 0$. La fonction $u \mapsto e^{tu}$ étant strictement croissante, $\{X \geq \lambda\} = \{e^{tX} \geq e^{t\lambda}\}$. L'inégalité de Markov appliquée à la variable positive $e^{tX}$ donne :

$$\begin{aligned}
\mathbb{P}(X \geq \lambda) &\leq e^{-t\lambda}\, \mathbb{E}\big[e^{tX}\big] \\
&\leq \exp\Big(\frac{\alpha^2 t^2}{2} - t\lambda\Big)
\end{aligned}$$

La fonction $t \mapsto \frac{\alpha^2 t^2}{2} - t\lambda$ est un trinôme minimal en $t_0 = \lambda/\alpha^2 > 0$, où il vaut $-\frac{\lambda^2}{2\alpha^2}$. En prenant $t = t_0$ :

$$\mathbb{P}(X \geq \lambda) \leq \exp\Big(-\frac{\lambda^2}{2\alpha^2}\Big)$$

La variable $-X$ est aussi $\alpha$-sous-gaussienne, car $\mathbb{E}[e^{t(-X)}] = \mathbb{E}[e^{(-t)X}] \leq e^{\alpha^2 t^2/2}$. Donc $\mathbb{P}(-X \geq \lambda) \leq \exp(-\lambda^2/(2\alpha^2))$, et par réunion des deux événements disjoints $\{X \geq \lambda\}$ et $\{-X \geq \lambda\}$ :

$$\boxed{\mathbb{P}(|X| \geq \lambda) \leq 2 \exp\Big(-\frac{\lambda^2}{2\alpha^2}\Big)}$$

### Q13
#### Solution

Posons $Y = \lfloor X \rfloor$, à valeurs dans $\mathbb{N}$. Pour tout entier $k \geq 1$ :

$$\{Y \geq k\} = \{X \geq k\}$$

En effet, $Y \geq k \iff X \geq k$ puisque $k$ est entier. D'après le résultat admis appliqué à $Y$, $Y$ est d'espérance finie si et seulement si $\sum_{k \geq 1} \mathbb{P}(Y \geq k)$ converge, et alors $\mathbb{E}[Y] = \sum_{k=1}^{+\infty} \mathbb{P}(Y \geq k)$.

Or $Y \leq X < Y + 1$, donc, les espérances étant à valeurs dans $\mathbb{R}^+ \cup \{+\infty\}$ :

$$\begin{aligned}
\mathbb{E}[Y] &\leq \mathbb{E}[X] \\
&\leq \mathbb{E}[Y] + 1
\end{aligned}$$

Ainsi $X$ est d'espérance finie si et seulement si $Y$ l'est, c'est-à-dire si et seulement si $\sum_{k \geq 1} \mathbb{P}(X \geq k)$ converge, et dans ce cas :

**Encadrement :**

$$\begin{aligned}
\sum_{k=1}^{+\infty} \mathbb{P}(X \geq k) &\leq \mathbb{E}[X] \\
&\leq 1 + \sum_{k=1}^{+\infty} \mathbb{P}(X \geq k)
\end{aligned}$$

### Q14
#### Solution

L'événement $\{\exp(\beta^2 X^2/2) \geq k\}$ s'écrit $\{|X| \geq \lambda_k\}$ avec

$$\lambda_k = \frac{\sqrt{2 \ln k}}{\beta}$$

En appliquant Q12 :

$$\mathbb{P}\Big(\exp\Big(\frac{\beta^2 X^2}{2}\Big) \geq k\Big) \leq 2 \exp\Big(-\frac{\lambda_k^2}{2\alpha^2}\Big)$$

Or

$$\begin{aligned}
\frac{\lambda_k^2}{2\alpha^2} &= \frac{2 \ln k / \beta^2}{2 \alpha^2} \\
&= \frac{\ln k}{\alpha^2 \beta^2} \\
&= \eta \ln k
\end{aligned}$$

donc

$$\boxed{\mathbb{P}\Big(\exp\Big(\frac{\beta^2 X^2}{2}\Big) \geq k\Big) \leq 2 k^{-\eta} \quad \text{pour tout entier } k > 0}$$

Si $\alpha \beta < 1$, alors $\eta = \alpha^{-2} \beta^{-2} > 1$ et la série $\zeta(\eta) = \sum_{k \geq 1} k^{-\eta}$ converge. Appliquons Q13 à $Z = \exp(\beta^2 X^2/2)$, à valeurs dans $\mathbb{R}^+$ :

$$\begin{aligned}
\mathbb{E}[Z] &\leq 1 + \sum_{k=1}^{+\infty} \mathbb{P}(Z \geq k) \\
&\leq 1 + 2 \sum_{k=1}^{+\infty} k^{-\eta}
\end{aligned}$$

d'où

$$\boxed{\mathbb{E}\Big[\exp\Big(\frac{\beta^2 X^2}{2}\Big)\Big] \leq 1 + 2\zeta(\eta)}$$

En particulier, avec $\alpha\beta = 1/\sqrt{2}$, c'est-à-dire $\beta^2 = 1/(2\alpha^2)$ et $\eta = 2$ :

$$\mathbb{E}\Big[\exp\Big(\frac{X^2}{4\alpha^2}\Big)\Big] \leq 1 + 2\zeta(2)$$

et comme $1 + 2\zeta(2) \leq 5$, on obtient l'inégalité d'Orlicz admise ensuite :

$$\boxed{\mathbb{E}\Big[\exp\Big(\frac{X^2}{4\alpha^2}\Big)\Big] \leq 5}$$

## Partie C — Recouvrements de la sphère

### Q15
#### Solution

Raisonnons par l'absurde. Si aucun sous-ensemble fini $A$ de $K$ ne convient, construisons une suite $(x_p)_{p \in \mathbb{N}}$ d'éléments de $K$ deux à deux distants de plus de $\varepsilon/2$ : on prend $x_0 \in K$ quelconque ($K$ est non vide) ; une fois $x_0, \dots, x_p$ choisis, le sous-ensemble fini $\{x_0, \dots, x_p\}$ ne recouvre pas $K$ par hypothèse, donc il existe $x_{p+1} \in K$ tel que $\|x_{p+1} - x_i\| > \varepsilon/2$ pour tout $i \leq p$.

La suite $(x_p)$ est à valeurs dans le compact $K$ : par le théorème de Bolzano-Weierstrass, elle admet une sous-suite convergente, donc de Cauchy. Il existe alors deux indices $p \neq q$ tels que $\|x_p - x_q\| \leq \varepsilon/2$, ce qui contredit la construction. L'hypothèse absurde est fausse :

$$\boxed{\text{il existe un sous-ensemble fini } A \subset K \text{ tel que } K \subset \bigcup_{a \in A} B_{a, \varepsilon/2}}$$

### Q16
#### Solution

**Finitude de $\Lambda$.** Si $\Lambda$ était infini, on en extrairait une suite $(x_p)$ d'éléments deux à deux distincts. Par Bolzano-Weierstrass dans le compact $K$, une sous-suite converge, donc est de Cauchy : deux indices $p \neq q$ vérifient $\|x_p - x_q\| \leq \varepsilon$, ce qui contredit la condition $\|x - y\| > \varepsilon$ pour $x \neq y$. **$\Lambda$ est donc fini.**

**Majoration du cardinal.** Soit $A$ fini tel que $K \subset \bigcup_{a \in A} B_{a, \varepsilon/2}$ (Q15). À chaque $x \in \Lambda$, associons un élément $a(x) \in A$ tel que $\|x - a(x)\| \leq \varepsilon/2$. Si $x \neq y$ dans $\Lambda$ vérifiaient $a(x) = a(y)$, on aurait

$$\begin{aligned}
\|x - y\| &\leq \|x - a(x)\| + \|a(y) - y\| \\
&\leq \frac{\varepsilon}{2} + \frac{\varepsilon}{2} \\
&= \varepsilon
\end{aligned}$$

en contradiction avec $\|x - y\| > \varepsilon$. L'application $x \mapsto a(x)$ est donc injective de $\Lambda$ dans $A$, d'où

$$\boxed{|\Lambda| \leq |A|}$$

**Cas du cardinal maximal.** Supposons $\Lambda$ de cardinal maximal parmi les parties de $K$ vérifiant la condition de séparation. Si $K \not\subset \bigcup_{a \in \Lambda} B_{a, \varepsilon}$, il existe $x \in K$ tel que $\|x - a\| > \varepsilon$ pour tout $a \in \Lambda$ ; alors $\Lambda \cup \{x\}$ satisfait encore la condition de séparation, ce qui contredit la maximalité de $|\Lambda|$. Donc :

$$\boxed{K \subset \bigcup_{a \in \Lambda} B_{a, \varepsilon}}$$

### Q17
#### Solution

Soit $a \in \Lambda \subset S^{n-1}$. Si $x \in B_{a, \varepsilon/2}$, alors

$$\begin{aligned}
\|x\| &\leq \|x - a\| + \|a\| \\
&\leq \frac{\varepsilon}{2} + 1
\end{aligned}$$

donc $B_{a, \varepsilon/2} \subset B_{0, 1+\varepsilon/2}$ pour tout $a \in \Lambda$.

De plus, si $a \neq b$ dans $\Lambda$, les boules $B_{a, \varepsilon/2}$ et $B_{b, \varepsilon/2}$ sont disjointes : un point $x$ commun donnerait $\|a - b\| \leq \|a - x\| + \|x - b\| \leq \varepsilon$, contre l'hypothèse $\|a - b\| > \varepsilon$.

Les boules $B_{a, \varepsilon/2}$ ($a \in \Lambda$) sont compactes, deux à deux disjointes, et contenues dans $B_{0, 1+\varepsilon/2}$. Par les propriétés (ii), (iii) puis (i) du volume $\mu$ :

$$\begin{aligned}
|\Lambda| \Big(\frac{\varepsilon}{2}\Big)^n &= \sum_{a \in \Lambda} \mu(B_{a, \varepsilon/2}) \\
&= \mu\Big(\bigcup_{a \in \Lambda} B_{a, \varepsilon/2}\Big) \\
&\leq \mu\big(B_{0, 1+\varepsilon/2}\big) \\
&= \Big(1 + \frac{\varepsilon}{2}\Big)^n
\end{aligned}$$

d'où

$$\boxed{|\Lambda| \leq \Big(\frac{2+\varepsilon}{\varepsilon}\Big)^n}$$

### Q18
#### Solution

Appliquons Q16 au compact $K = S^{n-1}$ (Q1) avec $\varepsilon = 1/2$ : il existe une partie finie $\Lambda_n \subset S^{n-1}$, de cardinal maximal pour la condition $\|x - y\| > 1/2$, telle que

$$S^{n-1} \subset \bigcup_{a \in \Lambda_n} B_{a, 1/2}$$

Par Q17 appliqué avec $\varepsilon = 1/2$ :

$$\begin{aligned}
|\Lambda_n| &\leq \Big(\frac{2 + 1/2}{1/2}\Big)^n \\
&= 5^n
\end{aligned}$$

**Il existe donc une partie finie $\Lambda_n$ de $S^{n-1}$, de cardinal au plus $5^n$, telle que $S^{n-1} \subset \bigcup_{a \in \Lambda_n} B_{a, 1/2}$.**

## Partie D — Norme d'une matrice aléatoire

### Q19
#### Solution

Fixons $x \in S^{n-1}$. Alors $y_i = \sum_{j=1}^n M_{i,j}^{(n)} x_j$. Les variables $M_{i,j}^{(n)}$ sont mutuellement indépendantes et $\alpha$-sous-gaussiennes, et $\sum_{j=1}^n x_j^2 = \|x\|^2 = 1$ : par Q11, **$y_i$ est $\alpha$-sous-gaussienne** pour tout $i \in \{1, \dots, n\}$.

Chaque $y_i$ ne dépend que de la $i$-ième ligne de $M^{(n)}$ ; les lignes étant mutuellement indépendantes, les $y_1, \dots, y_n$ sont mutuellement indépendantes. Par l'inégalité d'Orlicz admise (Q14), avec $\gamma = 1/(4\alpha^2)$ :

$$\mathbb{E}\big[e^{\gamma y_i^2}\big] \leq 5$$

Par indépendance :

$$\begin{aligned}
\mathbb{E}\big[e^{\gamma \|y\|^2}\big] &= \mathbb{E}\Big[\prod_{i=1}^n e^{\gamma y_i^2}\Big] \\
&= \prod_{i=1}^n \mathbb{E}\big[e^{\gamma y_i^2}\big] \\
&\leq 5^n
\end{aligned}$$

**Majoration de la queue.** Pour $r > 0$, par Markov appliqué à $e^{\gamma\|y\|^2}$ :

$$\begin{aligned}
\mathbb{P}\big(\|y\| \geq r\sqrt{n}\big) &= \mathbb{P}\big(e^{\gamma\|y\|^2} \geq e^{\gamma r^2 n}\big) \\
&\leq e^{-\gamma r^2 n}\, \mathbb{E}\big[e^{\gamma\|y\|^2}\big]
\end{aligned}$$

d'où

$$\boxed{\mathbb{P}\big(\|y\| \geq r\sqrt{n}\big) \leq 5^n e^{-\gamma r^2 n}}$$

### Q20
#### Solution

Soit $\Lambda_n$ une partie de $S^{n-1}$ vérifiant les conditions de Q18. Fixons $r > 0$ et supposons $\|M^{(n)}\|_{op} \geq 2r\sqrt{n}$. Il existe $x \in S^{n-1}$ tel que $\|M^{(n)} x\| = \|M^{(n)}\|_{op}$, et il existe $a \in \Lambda_n$ tel que $\|x - a\| \leq 1/2$. Par Q2 :

$$\begin{aligned}
\|M^{(n)} x\| &\leq \|M^{(n)} a\| + \|M^{(n)}(x-a)\| \\
&\leq \|M^{(n)} a\| + \|M^{(n)}\|_{op}\, \|x - a\| \\
&\leq \|M^{(n)} a\| + \frac{1}{2} \|M^{(n)}\|_{op}
\end{aligned}$$

d'où

$$\begin{aligned}
\|M^{(n)} a\| &\geq \frac{1}{2} \|M^{(n)}\|_{op} \\
&\geq r\sqrt{n}
\end{aligned}$$

**Si $\|M^{(n)}\|_{op} \geq 2r\sqrt{n}$, il existe $a \in \Lambda_n$ tel que $\|M^{(n)} a\| \geq r\sqrt{n}$.**

**Inégalité de concentration.** Par l'implication qui précède, puis Q19 appliquée au vecteur $a \in S^{n-1}$, puis la croissance de la probabilité (réunion) :

$$\begin{aligned}
\mathbb{P}\big(\|M^{(n)}\|_{op} \geq 2r\sqrt{n}\big) &\leq \mathbb{P}\Big(\bigcup_{a \in \Lambda_n} \{\|M^{(n)} a\| \geq r\sqrt{n}\}\Big) \\
&\leq \sum_{a \in \Lambda_n} \mathbb{P}\big(\|M^{(n)} a\| \geq r\sqrt{n}\big) \\
&\leq |\Lambda_n| \cdot 5^n e^{-\gamma r^2 n}
\end{aligned}$$

Enfin $|\Lambda_n| \leq 5^n$ (Q18), donc :

$$\boxed{\mathbb{P}\big(\|M^{(n)}\|_{op} \geq 2r\sqrt{n}\big) \leq 25^n e^{-\gamma r^2 n}}$$

## Bilan

- **Partie A (norme d'opérateur)** : $S^{n-1}$ est un compact, la norme d'opérateur est un **max atteint** ; c'est une norme, et $M$ est $\|M\|_{op}$-lipschitzienne (Q1–Q2). Matrice symétrique : $\|M\|_{op}$ égale le **rayon spectral**, via le cas diagonal et la réduction orthogonale (Q3). $J_n$ : valeurs propres $0$ (espace propre de dimension $n-1$) et $n$ (dimension 1), d'où $\|J_n\|_{op} = n$ (Q4). Encadrement $\max_{i,j}|M_{ij}| \leq \|M\|_{op} \leq \|M\|_F$ (Q5–Q6), avec égalité à droite si et seulement si $\operatorname{rang}(M) \leq 1$ ; sur $\Sigma_n$, $\|M\|_{op} \leq n$, avec égalité exactement pour les $u\,{}^t v$, $u, v \in \{\pm1\}^n$, soit $2^{2n-1}$ matrices (Q7).
- **Partie B (sous-gaussiennes)** : $\operatorname{ch}(t) \leq e^{t^2/2}$ par comparaison des séries entières (Q8) ; convexité de l'exponentielle sur $[-1,1]$ (Q9) → toute variable centrée bornée par $\alpha$ est $\alpha$-sous-gaussienne (Q10) ; stabilité par combinaison à coefficients de norme euclidienne 1 et par indépendance (Q11) ; inégalité de Chernoff $P(X \geq \lambda) \leq e^{-\lambda^2/(2\alpha^2)}$, version bilatérale $P(|X| \geq \lambda) \leq 2e^{-\lambda^2/(2\alpha^2)}$ (Q12) ; espérance et queue : $E[X] \approx \sum_{k\geq1} P(X \geq k)$ via la partie entière (Q13) ; queue $P(e^{\beta^2 X^2/2} \geq k) \leq 2k^{-\eta}$ puis inégalité d'Orlicz $E[e^{X^2/(4\alpha^2)}] \leq 5$ par $\zeta$ (Q14).
- **Partie C (recouvrements)** : tout compact admet un recouvrement fini par des boules de rayon $\varepsilon/2$ (Q15, Bolzano-Weierstrass par l'absurde) ; les parties $\varepsilon$-séparées sont finies et leur cardinal est majoré par celui d'un tel recouvrement ; si le cardinal est maximal, on a recouvrement en boules de rayon $\varepsilon$ (Q16). Par le volume : les boules $B_{a,\varepsilon/2}$ disjointes empilées dans $B_{0,1+\varepsilon/2}$ donnent $|\Lambda| \leq ((2+\varepsilon)/\varepsilon)^n$ (Q17), d'où un $1/2$-recouvrement de $S^{n-1}$ par au plus $5^n$ points (Q18).
- **Partie D (matrice aléatoire)** : pour $x \in S^{n-1}$, chaque $y_i = \sum_j M_{i,j}^{(n)} x_j$ est $\alpha$-sous-gaussienne (Q11) ; les $y_i$ sont indépendantes, donc $E[e^{\gamma\|y\|^2}] \leq 5^n$ et $P(\|y\| \geq r\sqrt{n}) \leq 5^n e^{-\gamma r^2 n}$ (Q19). Par le recouvrement de Q18, $\|M^{(n)}\|_{op} \geq 2r\sqrt{n}$ force $\max_{a \in \Lambda_n} \|M^{(n)}a\| \geq r\sqrt{n}$, et la réunion bornée donne $P(\|M^{(n)}\|_{op} \geq 2r\sqrt{n}) \leq 25^n e^{-\gamma r^2 n}$ (Q20) : la norme d'opérateur est d'ordre $\sqrt{n}$ avec grande probabilité dès que $r^2 > \ln(25)/\gamma = 4\alpha^2 \ln 25$.
- **Limites** : extraction texte du sujet avec signes OCR dégradés (voir la revue) ; aucune figure dans le sujet, aucune donnée inventée.

# CCINP TPC — Maths 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Mathématiques du concours CCINP, filière TPC, session 2015 (TPCMA02, durée 4 heures, calculatrices autorisées). Le sujet comporte **deux exercices et un problème** (les parties I et II du problème sont indépendantes ; la partie III réutilise les résultats des parties I et II), soit **34 questions** :

- **Exercice 1** : étude de l'endomorphisme $f(P) = (2X-1)P' + (X^2-X-2)P''$ de $\mathbb{R}_n[X]$ (linéarité, stabilité, matrice, spectre, diagonalisation, base de polynômes propres unitaires), puis du produit scalaire $\langle P,Q\rangle = \int_{-1}^{2} P(t)Q(t)\,dt$ (auto-adjonction de $f$, orthogonalité de la famille $(P_k)$, projection orthogonale) ;
- **Exercice 2** : probabilités — loi de Poisson, loi binomiale, formule de Bayes, puis chaîne de Markov à quatre états (matrice de transition, puissance $A^n$, loi stationnaire, localisation d'un participant à 4 h 00) ;
- **Problème** : série de Fourier de $x \mapsto x^2$ (valeur de $\sum 1/n^2$), étude de $f(t) = \ln(1-t)/t$ sur $]-\infty,1[$, fonction dilogarithme $L$ et calcul de sommes de séries numériques.

Notions mobilisées : algèbre linéaire (réduction d'endomorphismes), intégration et produits scalaires, probabilités discrètes et chaînes de Markov finies, séries de Fourier et séries entières.

## Exercice 1 — Partie I : étude d'un endomorphisme de R_n[X]

### Q1
#### Solution
Soient $P, Q \in \mathbb{R}[X]$ et $\lambda \in \mathbb{R}$. Par linéarité de la dérivation :

$$f(P+Q) = (2X-1)(P'+Q') + (X^2-X-2)(P''+Q'') = f(P) + f(Q)$$

$$f(\lambda P) = (2X-1)\lambda P' + (X^2-X-2)\lambda P'' = \lambda f(P)$$

**$f$ est une application linéaire de $\mathbb{R}[X]$.**

### Q2
#### Solution
Soit $P \in \mathbb{R}_n[X]$, $\deg P \leq n$. Alors $\deg P' \leq n-1$, donc $\deg\big((2X-1)P'\big) \leq n$ ; et $\deg P'' \leq n-2$, donc $\deg\big((X^2-X-2)P''\big) \leq n$. Ainsi $f(P) \in \mathbb{R}_n[X]$ :

$$\boxed{f(\mathbb{R}_n[X]) \subset \mathbb{R}_n[X]}$$

La restriction $f_n = f|_{\mathbb{R}_n[X]}$ est donc un **endomorphisme** de $\mathbb{R}_n[X]$.

### Q3
#### Solution
Pour $k \in \mathbb{N}$ :

$$f(X^k) = (2X-1)kX^{k-1} + (X^2-X-2)k(k-1)X^{k-2}$$

$$\boxed{f(X^k) = k(k+1)X^k - k^2 X^{k-1} - 2k(k-1)X^{k-2}}$$

(avec la convention que les termes de degré négatif sont nuls). Dans la base canonique $(1, X, \dots, X^n)$, la colonne d'indice $k$ de $M_n$ a donc au plus trois coefficients non nuls : $k(k+1)$ sur la ligne $k$, $-k^2$ sur la ligne $k-1$, $-2k(k-1)$ sur la ligne $k-2$. La matrice est **triangulaire supérieure** ; pour $n \geq 4$ :

$$M_n = \begin{pmatrix}
0 & -1 & -4 & 0 & \cdots & 0 \\
0 & 2 & -4 & -12 & \ddots & \vdots \\
0 & 0 & 6 & -9 & \ddots & 0 \\
\vdots & & \ddots & \ddots & \ddots & -2n(n-1) \\
\vdots & & & \ddots & n(n-1) & -n^2 \\
0 & \cdots & \cdots & 0 & 0 & n(n+1)
\end{pmatrix}$$

### Q4
#### Solution
$M_n$ étant triangulaire supérieure, ses valeurs propres sont ses coefficients diagonaux :

$$\boxed{\operatorname{Sp}(f_n) = \{k(k+1),\ k \in [\![0,n]\!]\}}$$

Pour $k \geq 1$, $k(k+1) - (k-1)k = 2k > 0$ : les $n+1$ valeurs propres $0, 2, 6, \dots, n(n+1)$ sont **distinctes**. Un endomorphisme d'un espace de dimension $n+1$ possédant $n+1$ valeurs propres distinctes est diagonalisable :

$$\boxed{f_n \text{ est diagonalisable}}$$

### Q5
#### Solution
Puisque $f_n$ est diagonalisable, la dimension de chaque sous-espace propre égale la multiplicité de la valeur propre. En particulier, d'après le spectre :

$$\boxed{\dim \ker f_n = \text{multiplicité de } 0 \text{ dans le spectre} = 1}$$

$$\boxed{\operatorname{rg} f_n = (n+1) - \dim \ker f_n = n}$$

Méthode générale : **à partir du spectre, $\dim\ker f_n$ est la multiplicité de la valeur propre $0$, et le rang s'en déduit par le théorème du rang.** Ici $\ker f_n = \operatorname{Vect}(1)$ (polynômes constants).

### Q6
#### Solution
Les valeurs propres rangées par ordre croissant sont $\lambda_k = k(k+1)$ pour $k \in [\![0,n]\!]$, car $k \mapsto k(k+1)$ est strictement croissante sur $\mathbb{N}$ :

$$\boxed{\lambda_k = k(k+1)}$$

Soit $P \neq 0$ un vecteur propre de $f_n$ pour $\lambda_k$, de degré $d$ et de coefficient dominant $a_d \neq 0$. D'après la formule de Q3, le coefficient de $X^d$ dans $f(P)$ vaut $d(d+1)a_d$ (seul le terme $j=d$ contribue au degré $d$). L'égalité $f(P) = \lambda_k P$ donne, en identifiant les coefficients dominants :

$$d(d+1)a_d = \lambda_k a_d$$

Comme $a_d \neq 0$ et que $x \mapsto x(x+1)$ est injective sur $\mathbb{N}$ :

$$\boxed{\deg P = d = k}$$

### Q7
#### Solution
Chaque valeur propre $\lambda_k$ étant simple et $f_n$ diagonalisable, le sous-espace propre $E_{\lambda_k}$ est une droite. D'après Q6, tout polynôme non nul de $E_{\lambda_k}$ est de degré exactement $k$. Si $P$ et $Q$ sont deux polynômes unitaires de $E_{\lambda_k}$, alors $P - Q \in E_{\lambda_k}$ est de degré $\leq k-1$ (les termes dominants se simplifient), donc $P - Q = 0$ : **l'unicité** est acquise. Pour l'**existence**, on prend un vecteur propre non nul $P$ de $E_{\lambda_k}$ (il en existe car $\lambda_k$ est valeur propre) et on le rend unitaire en le divisant par son coefficient dominant.

$$\boxed{\text{Il existe une unique famille } (P_k)_{0 \leq k \leq n} \text{ de polynômes unitaires de degré } k, \text{ vecteurs propres de } f.}$$

### Q8
#### Solution
Pour $n = 3$, d'après Q3 (colonnes $f(1), f(X), f(X^2), f(X^3)$) :

$$M_3 = \begin{pmatrix}
0 & -1 & -4 & 0 \\
0 & 2 & -4 & -12 \\
0 & 0 & 6 & -9 \\
0 & 0 & 0 & 12
\end{pmatrix}$$

$$\boxed{\operatorname{Sp}(f_3) = \{0,\ 2,\ 6,\ 12\}}$$

Par résolution coefficient par coefficient de $f(P) = \lambda_k P$ avec $P$ unitaire de degré $k$ :

$$\boxed{P_0 = 1}$$

$$\boxed{P_1 = X - \frac{1}{2}}$$

$$\boxed{P_2 = X^2 - X - \frac{1}{2}}$$

$$\boxed{P_3 = X^3 - \frac{3}{2}X^2 - \frac{3}{5}X + \frac{11}{20}}$$

(Vérification : $f(P_3) = 12X^3 - 18X^2 - \frac{36}{5}X + \frac{33}{5} = 12P_3$.)

## Exercice 1 — Partie II : étude d'un produit scalaire de R_n[X]

### Q9
#### Solution
$\phi(P,Q) = \int_{-1}^{2} P(t)Q(t)\,dt$.

- **Bilinéarité** : évidente par linéarité de l'intégrale.
- **Symétrie** : $\phi(Q,P) = \phi(P,Q)$.
- **Positivité** : $\phi(P,P) = \int_{-1}^{2} P(t)^2\,dt \geq 0$.
- **Caractère défini positif** : si $\phi(P,P) = 0$, la fonction continue $t \mapsto P(t)^2 \geq 0$ a une intégrale nulle sur $[-1,2]$, donc $P(t) = 0$ pour tout $t \in [-1,2]$ ; le polynôme $P$ a une infinité de racines, donc $P = 0$.

$$\boxed{\phi \text{ est un produit scalaire sur } \mathbb{R}[X]}$$

### Q10
#### Solution
**a)** On remarque que $2t-1 = (t^2-t-2)'$ et que $t^2-t-2 = (t+1)(t-2)$ s'annule en $t=-1$ et $t=2$. Par intégration par parties :

$$\int_{-1}^{2} (2t-1)P'(t)Q(t)\,dt = \Big[(t^2-t-2)P'(t)Q(t)\Big]_{-1}^{2} - \int_{-1}^{2} (t^2-t-2)\big(P''(t)Q(t) + P'(t)Q'(t)\big)\,dt$$

Le terme de bord est nul, donc :

$$\int_{-1}^{2} (2t-1)P'Q\,dt = -\int_{-1}^{2} (t^2-t-2)P''Q\,dt - \int_{-1}^{2} (t^2-t-2)P'Q'\,dt$$

En ajoutant $\int_{-1}^{2}(t^2-t-2)P''Q\,dt$, il vient :

$$\boxed{\langle f(P), Q \rangle = -\int_{-1}^{2} (t^2-t-2)P'(t)Q'(t)\,dt}$$

**b)** La formule obtenue est symétrique en $P$ et $Q$, donc $\langle f(P), Q\rangle = \langle P, f(Q)\rangle$ :

$$\boxed{\langle f(P), Q \rangle = \langle P, f(Q) \rangle \quad \forall (P,Q)}$$

**$f$ est un endomorphisme symétrique (autoadjoint) pour $\langle\cdot,\cdot\rangle$.**

**c)** Pour $k \neq j$ : $\lambda_k \langle P_k, P_j\rangle = \langle f(P_k), P_j\rangle = \langle P_k, f(P_j)\rangle = \lambda_j \langle P_k, P_j\rangle$, donc $(\lambda_k - \lambda_j)\langle P_k, P_j\rangle = 0$. Comme $\lambda_k \neq \lambda_j$ :

$$\boxed{\langle P_k, P_j \rangle = 0 \ \text{dès que } k \neq j \ \Rightarrow\ (P_k)_{0 \leq k \leq n} \text{ est orthogonale}}$$

### Q11
#### Solution
**a)** La famille $(P_0, \dots, P_{k-1})$ est une famille de polynômes de degrés échelonnés $0, \dots, k-1$ : c'est une base de $\mathbb{R}_{k-1}[X]$. Tout $Q \in \mathbb{R}_{k-1}[X]$ s'écrit $Q = \sum_{j<k} a_j P_j$, et par orthogonalité $\langle P_k, Q\rangle = \sum_{j<k} a_j \langle P_k, P_j\rangle = 0$ :

$$\boxed{P_k \in (\mathbb{R}_{k-1}[X])^\perp}$$

**b)** D'après Q8, $X^2 = P_2 + \big(X + \frac{1}{2}\big)$ avec $P_2 \in (\mathbb{R}_1[X])^\perp$ (Q11a) et $X + \frac{1}{2} \in \mathbb{R}_1[X]$. Par unicité de la décomposition orthogonale :

$$\boxed{\operatorname{proj}_{\mathbb{R}_1[X]}(X^2) = X + \frac{1}{2}}$$

(On peut aussi projeter directement sur $\operatorname{Vect}(1, X) = \operatorname{Vect}(P_0, P_1)$ : les coefficients sont $\frac{\langle X^2, P_0\rangle}{\langle P_0,P_0\rangle} = 1$ et $\frac{\langle X^2, P_1\rangle}{\langle P_1,P_1\rangle} = 1$.)

## Exercice 2 — Partie I : modélisation du nombre de participants

### Q12
#### Solution
**1)** $N$ prend ses valeurs dans $\mathbb{N}$ tout entier :

$$\boxed{N(\Omega) = \mathbb{N}}$$

$$\boxed{\mathbb{P}(N = k) = e^{-3000}\,\frac{3000^k}{k!}, \quad k \in \mathbb{N}}$$

**2)** Pour une loi de Poisson de paramètre $\lambda = 3000$ :

$$\boxed{\mathbb{E}(N) = 3000}$$

Pour les organisateurs, $\mathbb{E}(N)$ représente le **nombre moyen (attendu) de participants** à la soirée, la valeur à retenir pour dimensionner la salle et le vestiaire.

### Q13
#### Solution
On suppose 2500 participants, chacun choisissant indépendamment un vestiaire parmi $V_1, V_2, V_3$ avec probabilité $\frac{1}{3}$.

**a)** $X$ compte le nombre de participants dans $V_1$ :

$$\boxed{X(\Omega) = \{0, 1, \dots, 2500\}}$$

**b)** Aucun participant dans $V_1$ signifie que chacun des 2500 choisit $V_2$ ou $V_3$ (probabilité $\frac{2}{3}$ chacun, indépendamment) :

$$\boxed{\mathbb{P}(X = 0) = \left(\frac{2}{3}\right)^{2500}}$$

**c)** Tous choisissent $V_1$ :

$$\boxed{\mathbb{P}(X = 2500) = \left(\frac{1}{3}\right)^{2500}}$$

**d)** $X$ est le nombre de succès d'une épreuve de Bernoulli de paramètre $\frac{1}{3}$ répétée 2500 fois :

$$\boxed{X \sim \mathcal{B}\Big(2500, \frac{1}{3}\Big), \qquad \mathbb{P}(X = k) = \binom{2500}{k}\left(\frac{1}{3}\right)^k \left(\frac{2}{3}\right)^{2500-k}}$$

## Exercice 2 — Partie II : où est Séverine ?

### Q14
#### Solution
Par la formule de Bayes, avec $\mathbb{P}(E) = 0{,}8$, $\mathbb{P}(E_1 | E) = 0{,}7$ (fiabilité de Léa) et $\mathbb{P}(E_1 | \bar{E}) = 0{,}3$ :

$$\mathbb{P}(E | E_1) = \frac{\mathbb{P}(E_1|E)\,\mathbb{P}(E)}{\mathbb{P}(E_1|E)\,\mathbb{P}(E) + \mathbb{P}(E_1|\bar{E})\,\mathbb{P}(\bar{E})}$$

$$\mathbb{P}(E | E_1) = \frac{0{,}7 \times 0{,}8}{0{,}7 \times 0{,}8 + 0{,}3 \times 0{,}2} = \frac{0{,}56}{0{,}62}$$

$$\boxed{\mathbb{P}(E | E_1) = \frac{28}{31} \approx 0{,}903}$$

### Q15
#### Solution
On conditionne par $E$ et $\bar{E}$, en utilisant l'indépendance des affirmations de Léa et Benoît : $\mathbb{P}(E_1 \cap \bar{E}_2 | E) = 0{,}7 \times 0{,}1$ et $\mathbb{P}(E_1 \cap \bar{E}_2 | \bar{E}) = 0{,}3 \times 0{,}9$. D'où :

$$\mathbb{P}(E | E_1 \cap \bar{E}_2) = \frac{0{,}7 \times 0{,}1 \times 0{,}8}{0{,}7 \times 0{,}1 \times 0{,}8 + 0{,}3 \times 0{,}9 \times 0{,}2} = \frac{0{,}056}{0{,}110}$$

$$\boxed{\mathbb{P}(E | E_1 \cap \bar{E}_2) = \frac{28}{55} \approx 0{,}509}$$

Les deux témoignages contradictoires ramènent la probabilité à environ une chance sur deux.

## Exercice 2 — Partie III : quatre salles, quatre ambiances

### Q16
#### Solution
Depuis une grande salle, les probabilités des trois issues possibles ($S_3$, $S_4$, l'autre grande salle) somment à 1 :

$$q + q + 2q = 4q = 1$$

$$\boxed{q = \frac{1}{4}}$$

### Q17
#### Solution
Depuis une petite salle : l'autre petite salle avec probabilité $q'$, chacune des deux grandes avec probabilité $2q'$ :

$$q' + 2q' + 2q' = 5q' = 1$$

$$\boxed{q' = \frac{1}{5}}$$

### Q18
#### Solution
$Z$ est dans $S_1$ à l'instant $n+1$ s'il était à l'instant $n$ dans $S_2$ (probabilité de passer de $S_2$ à $S_1$ : $2q = \frac{1}{2}$), dans $S_3$ ou dans $S_4$ (probabilité de passer d'une petite salle à $S_1$ : $2q' = \frac{2}{5}$) :

$$\boxed{\mathbb{P}(Y_{n+1} = S_1) = \frac{1}{2}\,\mathbb{P}(Y_n = S_2) + \frac{2}{5}\,\mathbb{P}(Y_n = S_3) + \frac{2}{5}\,\mathbb{P}(Y_n = S_4)}$$

### Q19
#### Solution
Par le même raisonnement :

$$\mathbb{P}(Y_{n+1} = S_2) = \frac{1}{2}\,\mathbb{P}(Y_n = S_1) + \frac{2}{5}\,\mathbb{P}(Y_n = S_3) + \frac{2}{5}\,\mathbb{P}(Y_n = S_4)$$

$$\mathbb{P}(Y_{n+1} = S_3) = \frac{1}{4}\,\mathbb{P}(Y_n = S_1) + \frac{1}{4}\,\mathbb{P}(Y_n = S_2) + \frac{1}{5}\,\mathbb{P}(Y_n = S_4)$$

$$\mathbb{P}(Y_{n+1} = S_4) = \frac{1}{4}\,\mathbb{P}(Y_n = S_1) + \frac{1}{4}\,\mathbb{P}(Y_n = S_2) + \frac{1}{5}\,\mathbb{P}(Y_n = S_3)$$

(De $S_1$ ou $S_2$, on atteint $S_3$ ou $S_4$ avec probabilité $q = \frac{1}{4}$ ; de $S_4$, on atteint $S_3$ avec probabilité $q' = \frac{1}{5}$, etc.)

### Q20
#### Solution
Avec $V_n = \begin{pmatrix} \mathbb{P}(Y_n=S_1) \\ \mathbb{P}(Y_n=S_2) \\ \mathbb{P}(Y_n=S_3) \\ \mathbb{P}(Y_n=S_4) \end{pmatrix}$, les relations de Q18–Q19 donnent $V_{n+1} = A V_n$ avec :

$$\boxed{A = \begin{pmatrix}
0 & \frac{1}{2} & \frac{2}{5} & \frac{2}{5} \\
\frac{1}{2} & 0 & \frac{2}{5} & \frac{2}{5} \\
\frac{1}{4} & \frac{1}{4} & 0 & \frac{1}{5} \\
\frac{1}{4} & \frac{1}{4} & \frac{1}{5} & 0
\end{pmatrix}}$$

(Chaque colonne somme à 1 : $A$ est stochastique en colonnes.)

### Q21
#### Solution
Par récurrence immédiate, pour tout $n \in \mathbb{N}$ :

$$\boxed{V_n = A^n V_0}$$

### Q22
#### Solution
**a)** Au début de la soirée, 50 % des participants sont dans $S_1$ et 50 % dans $S_3$ :

$$\boxed{V_0 = \begin{pmatrix} \frac{1}{2} \\ 0 \\ \frac{1}{2} \\ 0 \end{pmatrix}}$$

**b)** D'après la formule admise pour $A^n$, les termes en $a_n, b_n, c_n$ tendent vers 0 quand $n \to +\infty$ (valeurs propres de module $< 1$), donc chaque colonne de $A^n$ tend vers $\pi = \begin{pmatrix} 4/13 \\ 4/13 \\ 5/26 \\ 5/26 \end{pmatrix}$ (vecteur stationnaire, $A\pi = \pi$, somme des composantes = 1). Comme la somme des composantes de $V_0$ vaut 1 :

$$\boxed{\lim_{n \to +\infty} V_n = \begin{pmatrix} 4/13 \\ 4/13 \\ 5/26 \\ 5/26 \end{pmatrix} \approx \begin{pmatrix} 0{,}308 \\ 0{,}308 \\ 0{,}192 \\ 0{,}192 \end{pmatrix}}$$

**c)** De 22 h 00 à 4 h 00, le participant change de salle toutes les heures, soit **6 changements** ($n = 6$). Par récurrence $V_{n+1} = A V_n$ (ou avec la formule admise), on obtient :

$$\mathbb{P}(Y_6 = S_1) = \frac{623113}{2000000} \approx 0{,}3116$$

$$\mathbb{P}(Y_6 = S_2) = \frac{607488}{2000000} \approx 0{,}3037$$

$$\mathbb{P}(Y_6 = S_3) = \frac{769463}{4000000} \approx 0{,}1924$$

$$\mathbb{P}(Y_6 = S_4) = \frac{769335}{4000000} \approx 0{,}1923$$

$$\boxed{\text{À 4 h 00, } Z \text{ se trouve dans la salle } S_1 \text{ avec la plus forte probabilité } \frac{623113}{2000000} \approx 0{,}3116.}$$

## Problème — Partie I : décomposition en série de Fourier

### Q23
#### Solution
$g$ est $2\pi$-périodique, définie par $g(x) = x^2$ sur $[-\pi, \pi[$. Sur $[-2\pi, 2\pi]$, le graphe est constitué de trois arches de parabole $y = x^2$ sur $[-2\pi,-\pi[$, $[-\pi,\pi[$ et $[\pi, 2\pi]$, raccordées continûment aux points $-\pi$ et $\pi$ (valeur $\pi^2$) avec un **point anguleux** en chaque multiple impair de $\pi$ (dérivées à gauche et à droite opposées). La fonction prolongée est continue sur $\mathbb{R}$ et continue par morceaux de classe $C^1$.

### Q24
#### Solution
$g$ est paire, donc $b_n = 0$ pour tout $n \geq 1$. Calcul de $a_0$ :

$$a_0 = \frac{1}{\pi}\int_{-\pi}^{\pi} x^2\,dx = \frac{2\pi^2}{3}$$

Pour $n \geq 1$, deux intégrations par parties donnent :

$$a_n = \frac{1}{\pi}\int_{-\pi}^{\pi} x^2 \cos(nx)\,dx = \frac{4(-1)^n}{n^2}$$

D'où la série de Fourier de $g$ :

$$\boxed{g(x) \sim \frac{\pi^2}{3} + \sum_{n=1}^{+\infty} \frac{4(-1)^n}{n^2}\cos(nx)}$$

### Q25
#### Solution
$g$ est $2\pi$-périodique, **continue** sur $\mathbb{R}$ et **continue par morceaux de classe $C^1$** (les seuls points anguleux sont les multiples impairs de $\pi$). Par le théorème de Dirichlet, la série de Fourier de $g$ converge en tout point $x$ vers $\frac{g(x^+) + g(x^-)}{2} = g(x)$. De plus $\sum |a_n| = 4\sum \frac{1}{n^2} < +\infty$ : la convergence est même **normale**.

$$\boxed{\forall x \in \mathbb{R}, \quad \frac{\pi^2}{3} + \sum_{n=1}^{+\infty} \frac{4(-1)^n}{n^2}\cos(nx) = g(x)}$$

### Q26
#### Solution
En $x = \pi$, la somme vaut $g(\pi) = \pi^2$ (continuité) et $\cos(n\pi) = (-1)^n$, donc :

$$\pi^2 = \frac{\pi^2}{3} + \sum_{n=1}^{+\infty} \frac{4(-1)^n}{n^2}(-1)^n = \frac{\pi^2}{3} + 4\sum_{n=1}^{+\infty} \frac{1}{n^2}$$

$$\boxed{\sum_{n=1}^{+\infty} \frac{1}{n^2} = \frac{\pi^2}{6}}$$

## Problème — Partie II : étude d'une fonction définie par morceaux

### Q27
#### Solution
Pour $t \neq 0$ sur $]-\infty, 1[$, $f$ est un quotient de fonctions $C^1$, donc $f$ est $C^1$ sur $]-\infty,0[\ \cup\ ]0,1[$. En $t = 0$ : $\lim_{t\to 0} \frac{\ln(1-t)}{t} = -1 = f(0)$, donc $f$ est continue en 0. Pour $t \neq 0$ :

$$f'(t) = \frac{-\frac{t}{1-t} - \ln(1-t)}{t^2}$$

Avec $\ln(1-t) = -t - \frac{t^2}{2} - \frac{t^3}{3} + O(t^4)$ et $\frac{t}{1-t} = t + t^2 + t^3 + O(t^4)$, le numérateur vaut $-\frac{t^2}{2} - \frac{2t^3}{3} + O(t^4)$, d'où :

$$\lim_{t \to 0} f'(t) = -\frac{1}{2}$$

Par le théorème de prolongement de la dérivée (f continue en 0, $C^1$ au voisinage, $f'$ admettant une limite finie en 0), $f$ est dérivable en 0 avec $f'(0) = -\frac{1}{2}$, et $f'$ est continue en 0 :

$$\boxed{f \text{ est de classe } C^1 \text{ sur } ]-\infty, 1[}$$

### Q28
#### Solution
Pour $|t| < 1$, $\ln(1-t) = -\sum_{k=1}^{+\infty} \frac{t^k}{k}$, donc :

$$f(t) = -\sum_{k=1}^{+\infty} \frac{t^{k-1}}{k} = \sum_{n=0}^{+\infty} \frac{-1}{n+1}\,t^n$$

Sur $]-1,1[$, $f$ **coïncide avec une série entière de rayon de convergence 1**, donc $f$ est $C^\infty$ sur $]-1,1[$. Sur $]-\infty, -1]$, $t \neq 0$ et $1-t > 0$ : $f$ est un quotient de fonctions $C^\infty$, donc $C^\infty$. Conclusion :

$$\boxed{f \text{ est de classe } C^\infty \text{ sur } ]-\infty, 1[}$$

### Q29
#### Solution
Par unicité des coefficients d'une série entière, pour $n \geq 1$ :

$$\frac{f^{(n)}(0)}{n!} = \frac{-1}{n+1}$$

$$\boxed{f^{(n)}(0) = -\frac{n!}{n+1}, \qquad n \in \mathbb{N}^*}$$

## Problème — Partie III : dilogarithme et sommes de séries

### Q30
#### Solution
**a)** $f$ étant continue sur $]-\infty,1[$, pour tout $x < 1$ l'intégrale $\int_x^0 f(t)\,dt$ existe (intégrale d'une fonction continue sur le segment $[x,0]$) :

$$\boxed{L \text{ est définie sur } ]-\infty, 1[}$$

**b)** En $t = 0$, $\frac{\ln(1-t)}{t} \to -1$ (problème de raccordement seulement) ; en $t = 1$, $\frac{\ln(1-t)}{t} \sim \ln(1-t)$, et $\int^{1} \ln(1-t)\,dt$ converge (primitive $(1-t)\ln(1-t) - (1-t)$, limite finie en 1). Donc :

$$\boxed{\int_0^1 \frac{\ln(1-t)}{t}\,dt \text{ converge}}$$

**c)** On a $L(x) = -\int_0^x f(t)\,dt$. Quand $x \to 1^-$, cette intégrale généralisée admet une limite finie d'après **b)**, égale à $L(1) = -\int_0^1 f(t)\,dt$. Ainsi $L$ se prolonge continûment en 1 :

$$\boxed{L \text{ est continue sur } ]-\infty, 1]}$$

**d)** Pour $|x| < 1$, en intégrant terme à terme la série entière de $f$ (Q28) :

$$L(x) = -\int_0^x \left(-\sum_{k=1}^{+\infty} \frac{t^{k-1}}{k}\right) dt = \sum_{k=1}^{+\infty} \frac{x^k}{k^2}$$

$$\boxed{I = \mathopen{]-1,1[}, \qquad L(x) = \sum_{k=1}^{+\infty} \frac{x^k}{k^2}}$$

### Q31
#### Solution
**a)** Pour $x \in \mathopen{]0,1[}$, posons $u = \ln(1-t)$, $dv = \frac{dt}{t}$ (donc $v = \ln t$) dans $\int_0^x \frac{\ln(1-t)}{t}dt$ :

$$\int_0^x \frac{\ln(1-t)}{t}\,dt = \Big[\ln(1-t)\ln t\Big]_0^x + \int_0^x \frac{\ln t}{1-t}\,dt$$

Le terme de bord en 0 tend vers 0 car $\ln(1-t)\ln t \sim -t\ln t \to 0$. Dans la deuxième intégrale, le changement de variable $s = 1-t$ donne $\int_{1-x}^{1} \frac{\ln(1-s)}{s}\,ds = -L(1) + L(1-x)$. Au total $\int_0^x \frac{\ln(1-t)}{t}dt = \ln(1-x)\ln x + L(1-x) - L(1)$, et comme $L(x) = -\int_0^x \frac{\ln(1-t)}{t}dt$ :

$$\boxed{\forall x \in \mathopen{]0,1[}, \quad L(x) = -\ln(1-x)\ln x + L(1) - L(1-x)}$$

**b)** En $x = \frac{1}{2}$ : $L(\frac{1}{2}) = -(\ln 2)^2 + L(1) - L(\frac{1}{2})$, donc $2L(\frac{1}{2}) = L(1) - (\ln 2)^2$. Or $L(1) = \sum_{k\geq 1} \frac{1}{k^2} = \frac{\pi^2}{6}$ (Q26 et continuité en 1) :

$$\boxed{L\Big(\frac{1}{2}\Big) = \frac{\pi^2}{12} - \frac{(\ln 2)^2}{2}}$$

**c)** Par la série entière de $L$ en $x = \frac{1}{2}$ :

$$\boxed{\sum_{n=1}^{+\infty} \frac{1}{2^n n^2} = \frac{\pi^2}{12} - \frac{(\ln 2)^2}{2}}$$

### Q32
#### Solution
**a)** Pour $x \in \mathopen{]-1,1[}$, d'après la série entière :

$$L(x) + L(-x) = \sum_{k=1}^{+\infty} \frac{x^k + (-x)^k}{k^2} = 2\sum_{j=1}^{+\infty} \frac{x^{2j}}{(2j)^2} = \frac{1}{2}\sum_{j=1}^{+\infty} \frac{(x^2)^j}{j^2}$$

$$\boxed{\forall x \in \mathopen{]-1,1[}, \quad L(x) + L(-x) = \frac{L(x^2)}{2}}$$

**b)** Par continuité de $L$ en 1 et en $-1$ (Abel / continuité), on fait tendre $x \to 1^-$ dans la relation : $L(1) + L(-1) = \frac{L(1)}{2}$, donc $L(-1) = -\frac{L(1)}{2} = -\frac{\pi^2}{12}$. Comme $L(-1) = \sum_{n\geq 1} \frac{(-1)^n}{n^2}$ :

$$\boxed{\sum_{n=1}^{+\infty} \frac{(-1)^n}{n^2} = -\frac{\pi^2}{12}}$$

### Q33
#### Solution
**a)** Pour $x \in \mathopen{]0,1[}$, $\frac{1-x}{1+x} \in \mathopen{]0,1[}$ (positif et $< 1$ car $1-x < 1+x$).

**b)** $\frac{x-1}{x+1} = -\frac{1-x}{1+x} \in \mathopen{]-1,0[}$.

**c)** Tous les arguments de $L$ dans $\phi$ appartiennent à $]-\infty,1[$, et $\ln\frac{1+x}{1-x}$, $\ln x$ sont définis sur $\mathopen{]0,1[}$ : $\phi$ est définie sur $\mathopen{]0,1[}$. De plus $L'(x) = -\frac{\ln(1-x)}{x}$, et en dérivant $\phi$ (avec $u = \frac{1-x}{1+x}$, $u' = \frac{-2}{(1+x)^2}$, et $v = -u$) :

$$\phi'(x) = \frac{1}{x}\ln\frac{1+x}{1-x} + \frac{2\ln x}{1-x^2} - \frac{2\ln x}{1-x^2} - \frac{1}{x}\ln\frac{1+x}{1-x} = 0$$

$$\boxed{\phi \text{ est constante sur } \mathopen{]0,1[}}$$

**d)** Quand $x \to 0^+$ : $L(x) \to 0$, $L(-x) \to 0$, $\frac{1-x}{1+x} \to 1^-$ donc $L\big(\frac{1-x}{1+x}\big) \to L(1) = \frac{\pi^2}{6}$ (continuité en 1), $\frac{x-1}{x+1} \to -1$ donc $L\big(\frac{x-1}{x+1}\big) \to L(-1) = -\frac{\pi^2}{12}$, et $\ln\frac{1+x}{1-x}\ln x \sim 2x\ln x \to 0$. Ainsi :

$$\phi(0^+) = \frac{\pi^2}{6} + \frac{\pi^2}{12} - \frac{\pi^2}{4} = 0$$

La constante vaut 0, d'où l'identité demandée.

**e)** $x = \frac{1-x}{1+x}$ équivaut à $x^2 + 2x - 1 = 0$, dont l'unique solution dans $\mathopen{]0,1[}$ est :

$$\boxed{x_0 = \sqrt{2} - 1}$$

En $x = x_0$, on a $\frac{1-x_0}{1+x_0} = x_0$ et $\frac{x_0-1}{x_0+1} = -x_0$, donc l'identité donne $2\big(L(x_0) - L(-x_0)\big) = \frac{\pi^2}{4} + \ln\frac{1+x_0}{1-x_0}\ln x_0$. Or $\frac{1+x_0}{1-x_0} = \sqrt{2}+1 = \frac{1}{x_0}$, donc $\ln\frac{1+x_0}{1-x_0} = -\ln x_0$. Enfin $L(x_0) - L(-x_0) = 2\sum_{n=0}^{+\infty} \frac{x_0^{2n+1}}{(2n+1)^2}$. D'où :

$$\boxed{\sum_{n=0}^{+\infty} \frac{(\sqrt{2}-1)^{2n+1}}{(2n+1)^2} = \frac{\pi^2}{16} - \frac{1}{4}\ln^2(\sqrt{2}-1)}$$

## Bilan

- **Exercice 1** : pour étudier $f(P) = (2X-1)P' + (X^2-X-2)P''$, écrire $f(X^k) = k(k+1)X^k - k^2X^{k-1} - 2k(k-1)X^{k-2}$ rend la matrice triangulaire supérieure ; le spectre est $\{k(k+1)\}$, ce qui donne la diagonalisation, $\ker f_n = \operatorname{Vect}(1)$, $\operatorname{rg} f_n = n$, et l'unicité des polynômes propres unitaires $P_k$ (degré $k$). L'intégration par parties (le bord s'annule car $t^2-t-2$ s'annule en $\pm$ bornes) montre que $f$ est symétrique pour $\langle P,Q\rangle = \int_{-1}^2 PQ$, d'où l'orthogonalité des $P_k$, $P_k \in (\mathbb{R}_{k-1}[X])^\perp$, et la projection de $X^2$ sur $\mathbb{R}_1[X]$ : $X + \frac{1}{2}$.
- **Exercice 2** : Poisson ($\mathbb{E}(N)=3000$), binomiale $\mathcal{B}(2500, \frac{1}{3})$ pour le vestiaire, Bayes ($\frac{28}{31}$, puis $\frac{28}{55}$ avec deux témoins contradictoires), chaîne de Markov $V_{n+1} = AV_n$ : $q = \frac{1}{4}$, $q' = \frac{1}{5}$, matrice $A$ stochastique en colonnes, $V_n = A^n V_0$, loi limite $(\frac{4}{13}, \frac{4}{13}, \frac{5}{26}, \frac{5}{26})$, et à 4 h 00 ($n=6$) la salle la plus probable est $S_1$ avec $\frac{623113}{2000000} \approx 0{,}3116$.
- **Problème** : série de Fourier de $x^2$ ($a_n = \frac{4(-1)^n}{n^2}$, convergence normale, $\sum \frac{1}{n^2} = \frac{\pi^2}{6}$ en $x=\pi$) ; $f(t) = \frac{\ln(1-t)}{t}$ est $C^\infty$ sur $]-\infty,1[$ avec $f^{(n)}(0) = -\frac{n!}{n+1}$ ; le dilogarithme $L(x) = \sum \frac{x^k}{k^2}$ sur $]-1,1[$ vérifie la relation fonctionelle de Q31a, d'où $L(\frac{1}{2}) = \frac{\pi^2}{12} - \frac{(\ln 2)^2}{2}$, $\sum \frac{(-1)^n}{n^2} = -\frac{\pi^2}{12}$, et enfin $\sum_{n\geq 0} \frac{(\sqrt{2}-1)^{2n+1}}{(2n+1)^2} = \frac{\pi^2}{16} - \frac{1}{4}\ln^2(\sqrt{2}-1)$.
- **Méthodes à retenir** : intégration par parties avec annulation des bords ; spectre d'une matrice triangulaire ; rang/noyau depuis le spectre ; Bayes avec témoins ; chaîne de Markov finie (matrice stochastique, vecteur stationnaire, limite de $A^n$) ; Dirichlet et évaluation en un point pour les sommes de séries ; série entière et intégration terme à terme ; identité fonctionnelle du dilogarithme prouvée par dérivation puis limite.

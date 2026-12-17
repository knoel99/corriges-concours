# CCINP TPC — Maths 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Mathématiques du concours CCINP, filière TPC, session 2015 (TPCMA02, durée 4 heures, calculatrices autorisées). Le sujet comporte **deux exercices et un problème** — les parties I et II du problème sont indépendantes, la partie III réutilise les résultats de I et II — soit **34 questions** :

- **Exercice 1 (Q1–Q11)** : algèbre linéaire et intégration. On étudie $f(P) = (2X-1)P' + (X^2-X-2)P''$ sur $\mathbb{R}_n[X]$ : linéarité, stabilité, matrice dans la base canonique, spectre, diagonalisation, base de polynômes propres unitaires $(P_k)$. Puis on munit $\mathbb{R}[X]$ du produit scalaire $\langle P,Q\rangle = \int_{-1}^{2} P(t)Q(t)\,dt$ : on montre que $f$ est symétrique, que les $P_k$ sont orthogonaux, et on projette $X^2$ sur $\mathbb{R}_1[X]$. **Notions mobilisées** : degré, endomorphisme, matrice triangulaire, valeurs propres, diagonalisation, produit scalaire usuel sur les fonctions continues, intégration par parties, projection orthogonale.
- **Exercice 2 (Q12–Q22)** : probabilités. Loi de Poisson (paramètre 3000), loi binomiale (2500 participants, 3 vestiaires), formule de Bayes avec deux témoins de fiabilité différente, puis chaîne de Markov à 4 états (deux grandes salles, deux petites) : matrice de transition, $V_n = A^n V_0$, loi stationnaire, probabilité de localisation à 4 h 00. **Notions mobilisées** : lois usuelles discrètes, probabilité conditionnelle et formule de Bayes, chaîne de Markov finie, matrice stochastique, vecteur stationnaire, limite de $A^n$.
- **Problème (Q23–Q33)** : analyse. Série de Fourier de la $2\pi$-périodique $g(x) = x^2$ sur $[-\pi,\pi[$ (coefficients, convergence, valeur de $\sum 1/n^2$) ; étude de régularité de $f(t) = \ln(1-t)/t$ sur $]-\infty,1[$ et de ses dérivées en 0 ; fonction dilogarithme $L(x) = \int_x^0 \frac{\ln(1-t)}{t}dt$, développement en série entière, relation fonctionnelle, et trois sommes de séries numériques. **Notions mobilisées** : séries de Fourier et théorème de Dirichlet, développements limités et séries entières, intégration terme à terme, changement de variable, intégration par parties, intégrales généralisées convergentes.

**Difficulté et gestion du temps** : 4 h pour 34 questions, soit environ 7 minutes par question. Les questions rapides et sûres : Q1–Q5 (linéarité, degrés, spectre), Q12–Q16 (lois usuelles et Bayes), Q16–Q21 (markov, calculs directs), Q24–Q26 (Fourier classique), Q27–Q29 (DL). Le cœur du sujet est le problème, partie III (Q30–Q33) : la relation fonctionnelle se devine par le calcul de $\phi'$, et la dernière somme demande de choisir le bon point $x_0$. **Questions abordables à ne pas laisser passer** : Q4–Q8 (spectre et $P_k$), Q10 (intégration par parties), Q14–Q15 (Bayes), Q20 (matrice $A$), Q26 ($\pi^2/6$), Q29 (série entière de $f$).

**Méthode de travail recommandée** : chercher chaque question seul, lire l'indication en cas de blocage, réessayer, puis seulement lire la solution.

## Exercice 1 — Partie I : étude d'un endomorphisme de R_n[X]

**Rappel de cours** : si $\deg P \leq n$ alors $\deg P' \leq n-1$ et $\deg P'' \leq n-2$ ; la matrice d'un endomorphisme dans la base canonique s'obtient en écrivant l'image de chaque vecteur de base en colonnes ; une matrice triangulaire a pour valeurs propres ses coefficients diagonaux ; un endomorphisme d'un espace de dimension $n+1$ avec $n+1$ valeurs propres distinctes est diagonalisable, et chaque sous-espace propre est alors une droite.

### Q1
> [!INDICATION]
> La dérivation $P \mapsto P'$ et $P \mapsto P''$ sont linéaires ; vérifier la linéarité de $f$ sur la somme et sur le produit par un scalaire.

#### Solution
Soient $P, Q \in \mathbb{R}[X]$ et $\lambda \in \mathbb{R}$. Par linéarité de la dérivation :

$$f(P+Q) = (2X-1)(P'+Q') + (X^2-X-2)(P''+Q'') = f(P) + f(Q)$$

$$f(\lambda P) = (2X-1)\lambda P' + (X^2-X-2)\lambda P'' = \lambda f(P)$$

**$f$ est une application linéaire de $\mathbb{R}[X]$.**

### Q2
> [!INDICATION]
> Majorer le degré de $(2X-1)P'$ et celui de $(X^2-X-2)P''$ quand $\deg P \leq n$.

#### Solution
Soit $P \in \mathbb{R}_n[X]$, $\deg P \leq n$. Alors $\deg P' \leq n-1$, donc $\deg\big((2X-1)P'\big) \leq n$ ; et $\deg P'' \leq n-2$, donc $\deg\big((X^2-X-2)P''\big) \leq n$. Ainsi $f(P) \in \mathbb{R}_n[X]$ :

$$\boxed{f(\mathbb{R}_n[X]) \subset \mathbb{R}_n[X]}$$

La restriction $f_n = f|_{\mathbb{R}_n[X]}$ est donc un **endomorphisme** de $\mathbb{R}_n[X]$.

> [!METHODE]
> Pour montrer qu'un espace de polynômes de degré borné est stable, on majore les degrés terme à terme.

### Q3
> [!INDICATION]
> Calculer $f(X^k)$ en développant $(2X-1)kX^{k-1}$ et $(X^2-X-2)k(k-1)X^{k-2}$ ; la colonne $k$ de la matrice est le vecteur des coefficients de $f(X^k)$.

> [!INDICATION]
> Regrouper les puissances de $X$ : on doit trouver trois termes, en $X^k$, $X^{k-1}$ et $X^{k-2}$.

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

> [!PIEGE]
> Ne pas oublier que $X^2 P''$ fournit aussi un terme en $X^k$ (via $X^2 \cdot k(k-1)X^{k-2}$) : le coefficient diagonal est $2k + k(k-1) = k(k+1)$, pas $2k$.

### Q4
> [!INDICATION]
> Quelles sont les valeurs propres d'une matrice triangulaire ? Montrer que les $k(k+1)$ sont distincts.

#### Solution
$M_n$ étant triangulaire supérieure, ses valeurs propres sont ses coefficients diagonaux :

$$\boxed{\operatorname{Sp}(f_n) = \{k(k+1),\ k \in [\![0,n]\!]\}}$$

Pour $k \geq 1$, $k(k+1) - (k-1)k = 2k > 0$ : les $n+1$ valeurs propres $0, 2, 6, \dots, n(n+1)$ sont **distinctes**. Un endomorphisme d'un espace de dimension $n+1$ possédant $n+1$ valeurs propres distinctes est diagonalisable :

$$\boxed{f_n \text{ est diagonalisable}}$$

### Q5
> [!INDICATION]
> En dimension finie avec $f$ diagonalisable, $\dim\ker f$ est la multiplicité de la valeur propre 0 ; conclure avec le théorème du rang.

#### Solution
Puisque $f_n$ est diagonalisable, la dimension de chaque sous-espace propre égale la multiplicité de la valeur propre. En particulier :

$$\boxed{\dim \ker f_n = \text{multiplicité de } 0 \text{ dans le spectre} = 1}$$

$$\boxed{\operatorname{rg} f_n = (n+1) - \dim \ker f_n = n}$$

Méthode générale : **à partir du spectre, $\dim\ker f_n$ est la multiplicité de la valeur propre $0$, et le rang s'en déduit par le théorème du rang.** Ici $\ker f_n = \operatorname{Vect}(1)$ (polynômes constants).

### Q6
> [!INDICATION]
> $\lambda_k = k(k+1)$ : utiliser la stricte croissance de $k \mapsto k(k+1)$. Pour le degré, identifier le coefficient dominant dans $f(P) = \lambda_k P$.

> [!INDICATION]
> Si $P$ a pour degré $d$ et coefficient dominant $a_d$, quel est le coefficient de $X^d$ dans $f(P)$ ? En déduire $d(d+1) = \lambda_k$, puis conclure par injectivité de $x \mapsto x(x+1)$ sur $\mathbb{N}$.

#### Solution
Les valeurs propres rangées par ordre croissant sont :

$$\boxed{\lambda_k = k(k+1), \quad k \in [\![0,n]\!]}$$

Soit $P \neq 0$ un vecteur propre de $f_n$ pour $\lambda_k$, de degré $d$ et de coefficient dominant $a_d \neq 0$. D'après la formule de Q3, le coefficient de $X^d$ dans $f(P)$ vaut $d(d+1)a_d$. L'égalité $f(P) = \lambda_k P$ donne, en identifiant les coefficients dominants :

$$d(d+1)a_d = \lambda_k a_d$$

Comme $a_d \neq 0$ et que $x \mapsto x(x+1)$ est injective sur $\mathbb{N}$ :

$$\boxed{\deg P = d = k}$$

### Q7
> [!INDICATION]
> Chaque valeur propre est simple : le sous-espace propre est une droite. Quels degrés peuvent avoir ses éléments non nuls (Q6) ? Combien y a-t-il de polynômes unitaires dans une telle droite ?

> [!INDICATION]
> Existence : prendre un vecteur propre non nul et le rendre unitaire. Unicité : la différence de deux unitaires de la même droite serait de degré $< k$.

#### Solution
Chaque valeur propre $\lambda_k$ étant simple et $f_n$ diagonalisable, le sous-espace propre $E_{\lambda_k}$ est une droite. D'après Q6, tout polynôme non nul de $E_{\lambda_k}$ est de degré exactement $k$. Si $P$ et $Q$ sont deux polynômes unitaires de $E_{\lambda_k}$, alors $P - Q \in E_{\lambda_k}$ est de degré $\leq k-1$, donc $P - Q = 0$ : **l'unicité** est acquise. Pour l'**existence**, on prend un vecteur propre non nul $P$ de $E_{\lambda_k}$ et on le divise par son coefficient dominant.

$$\boxed{\text{Il existe une unique famille } (P_k)_{0 \leq k \leq n} \text{ de polynômes unitaires de degré } k, \text{ vecteurs propres de } f.}$$

### Q8
> [!INDICATION]
> Écrire les quatre colonnes $f(1), f(X), f(X^2), f(X^3)$ avec la formule de Q3 pour obtenir $M_3$ ; le spectre se lit sur la diagonale.

> [!INDICATION]
> Pour chaque $k$, résoudre $f(P) = k(k+1)P$ coefficient par coefficient en partant du degré $k$ (méthode descendante), avec $P$ unitaire.

#### Solution
Pour $n = 3$ :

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

> [!METHODE]
> Pour construire un polynôme propre unitaire de degré $k$, on identifie les coefficients de $X^k, X^{k-1}, \dots$ successivement : c'est une récurrence descendante bien posée.

#### Compléments de cours — Partie I de l'exercice 1

**Matrice d'un endomorphisme dans la base canonique.** La colonne $k$ est le vecteur des coordonnées de $f(X^k)$. Ici, le choix de $f$ fait apparaître au plus trois diagonales non nulles : la matrice est triangulaire supérieure, ce qui rend le spectre immédiat.

**Spectre et réduction.** Valeurs propres d'une matrice triangulaire = diagonale. $n+1$ valeurs propres distinctes en dimension $n+1$ $\Rightarrow$ diagonalisable, sous-espaces propres de dimension 1. Le noyau est le sous-espace propre de 0, donc sa dimension est la multiplicité de 0 dans le spectre ; le rang suit par le théorème du rang.

**Degré d'un vecteur propre.** Le coefficient dominant de $f(P)$ ne fait intervenir que le coefficient dominant de $P$ : c'est ce qui « bloque » le degré d'un vecteur propre au rang de sa valeur propre.

## Exercice 1 — Partie II : étude d'un produit scalaire de R_n[X]

**Rappel de cours** : $\phi(P,Q) = \int_a^b P(t)Q(t)dt$ définit un produit scalaire sur les fonctions continues (positivité par continuité, défini-positivité car un polynôme non nul ne s'annule pas sur tout un segment). Intégration par parties : $\int u v' = [uv] - \int u'v$. Un endomorphisme $f$ est symétrique si $\langle f(P),Q\rangle = \langle P,f(Q)\rangle$ ; les vecteurs propres de valeurs propres distinctes sont alors orthogonaux. Projection orthogonale : décomposition unique $X = Y + Z$ avec $Y$ dans le sous-espace et $Z$ dans son orthogonal.

### Q9
> [!INDICATION]
> Bilinéarité et symétrie sont immédiates ; pour le caractère défini positif, se demander quand l'intégrale d'une fonction continue positive est nulle.

#### Solution
$\phi(P,Q) = \int_{-1}^{2} P(t)Q(t)\,dt$.

- **Bilinéarité** : évidente par linéarité de l'intégrale.
- **Symétrie** : $\phi(Q,P) = \phi(P,Q)$.
- **Positivité** : $\phi(P,P) = \int_{-1}^{2} P(t)^2\,dt \geq 0$.
- **Caractère défini positif** : si $\phi(P,P) = 0$, la fonction continue $t \mapsto P(t)^2 \geq 0$ a une intégrale nulle sur $[-1,2]$, donc $P(t) = 0$ pour tout $t \in [-1,2]$ ; le polynôme $P$ a une infinité de racines, donc $P = 0$.

$$\boxed{\phi \text{ est un produit scalaire sur } \mathbb{R}[X]}$$

### Q10
> [!INDICATION]
> a) Remarquer que $2t-1$ est la dérivée de $t^2-t-2$, qui s'annule aux bornes $-1$ et $2$ : une intégration par parties fait apparaître $-\int (t^2-t-2)P'Q'$.

> [!INDICATION]
> b) La formule trouvée est symétrique en $P$ et $Q$. c) Appliquer la symétrie aux vecteurs propres $P_k$, $P_j$ et utiliser $\lambda_k \neq \lambda_j$.

#### Solution
**a)** On remarque que $2t-1 = (t^2-t-2)'$ et que $t^2-t-2 = (t+1)(t-2)$ s'annule en $t=-1$ et $t=2$. Par intégration par parties :

$$\int_{-1}^{2} (2t-1)P'(t)Q(t)\,dt = \Big[(t^2-t-2)P'(t)Q(t)\Big]_{-1}^{2} - \int_{-1}^{2} (t^2-t-2)\big(P''(t)Q(t) + P'(t)Q'(t)\big)\,dt$$

Le terme de bord est nul, donc :

$$\int_{-1}^{2} (2t-1)P'Q\,dt = -\int_{-1}^{2} (t^2-t-2)P''Q\,dt - \int_{-1}^{2} (t^2-t-2)P'Q'\,dt$$

En ajoutant $\int_{-1}^{2}(t^2-t-2)P''Q\,dt$, il vient :

$$\boxed{\langle f(P), Q \rangle = -\int_{-1}^{2} (t^2-t-2)P'(t)Q'(t)\,dt}$$

**b)** La formule obtenue est symétrique en $P$ et $Q$, donc :

$$\boxed{\langle f(P), Q \rangle = \langle P, f(Q) \rangle \quad \forall (P,Q)}$$

**$f$ est un endomorphisme symétrique (autoadjoint) pour $\langle\cdot,\cdot\rangle$.**

**c)** Pour $k \neq j$ : $\lambda_k \langle P_k, P_j\rangle = \langle f(P_k), P_j\rangle = \langle P_k, f(P_j)\rangle = \lambda_j \langle P_k, P_j\rangle$, donc $(\lambda_k - \lambda_j)\langle P_k, P_j\rangle = 0$. Comme $\lambda_k \neq \lambda_j$ :

$$\boxed{\langle P_k, P_j \rangle = 0 \ \text{dès que } k \neq j \ \Rightarrow\ (P_k)_{0 \leq k \leq n} \text{ est orthogonale}}$$

> [!METHODE]
> Retenir le mécanisme : endomorphisme symétrique $\Rightarrow$ vecteurs propres de valeurs propres distinctes orthogonaux. C'est le théorème spectral en action.

### Q11
> [!INDICATION]
> a) Toute base de $\mathbb{R}_{k-1}[X]$ s'obtient avec les $P_j$, $j < k$ (degrés échelonnés) ; conclure par orthogonalité. b) Décomposer $X^2$ grâce à $P_2$ (question I.8) : $X^2 - P_2$ est dans $\mathbb{R}_1[X]$.

#### Solution
**a)** La famille $(P_0, \dots, P_{k-1})$ est une famille de polynômes de degrés échelonnés $0, \dots, k-1$ : c'est une base de $\mathbb{R}_{k-1}[X]$. Tout $Q \in \mathbb{R}_{k-1}[X]$ s'écrit $Q = \sum_{j<k} a_j P_j$, et par orthogonalité $\langle P_k, Q\rangle = 0$ :

$$\boxed{P_k \in (\mathbb{R}_{k-1}[X])^\perp}$$

**b)** D'après Q8, $X^2 = P_2 + \big(X + \frac{1}{2}\big)$ avec $P_2 \in (\mathbb{R}_1[X])^\perp$ et $X + \frac{1}{2} \in \mathbb{R}_1[X]$. Par unicité de la décomposition orthogonale :

$$\boxed{\operatorname{proj}_{\mathbb{R}_1[X]}(X^2) = X + \frac{1}{2}}$$

(On peut aussi projeter directement sur $\operatorname{Vect}(1, X) = \operatorname{Vect}(P_0, P_1)$ : les coefficients sont $\frac{\langle X^2, P_0\rangle}{\langle P_0,P_0\rangle} = 1$ et $\frac{\langle X^2, P_1\rangle}{\langle P_1,P_1\rangle} = 1$.)

> [!PIEGE]
> Ne pas confondre « $P_k$ orthogonale à $\mathbb{R}_{k-1}[X]$ » et « $P_k$ de degré $k$ » : la première est une conséquence de la seconde via la symétrie de $f$, pas l'inverse.

#### Compléments de cours — Partie II de l'exercice 1

**Intégration par parties « à bord nul ».** Quand le poids $t^2-t-2 = (t+1)(t-2)$ s'annule aux deux bornes, l'IPP sur $(t^2-t-2)'P'Q$ élimine le terme de bord et fait apparaître une forme symétrique $-\int (t^2-t-2)P'Q'$. C'est le cœur de l'autoadjonction de $f$.

**Projection orthogonale.** Si $F = E \oplus E^\perp$, tout vecteur se décompose uniquement ; la projection sur $E$ s'obtient en écrivant le vecteur comme somme d'un élément de $E$ et d'un élément de $E^\perp$. Ici $X^2 = \underbrace{(X+\frac{1}{2})}_{\in \mathbb{R}_1[X]} + \underbrace{P_2}_{\in (\mathbb{R}_1[X])^\perp}$.

## Exercice 2 — Partie I : modélisation du nombre de participants

**Rappel de cours** : loi de Poisson $\mathcal{P}(\lambda)$ : $\mathbb{P}(X=k) = e^{-\lambda}\frac{\lambda^k}{k!}$, $\mathbb{E}(X) = \lambda$. Loi binomiale $\mathcal{B}(n,p)$ : nombre de succès parmi $n$ épreuves de Bernoulli indépendantes de probabilité $p$. Formule de Bayes : $\mathbb{P}(A|B) = \frac{\mathbb{P}(B|A)\mathbb{P}(A)}{\mathbb{P}(B)}$.

### Q12
> [!INDICATION]
> Une variable de Poisson prend toutes les valeurs entières positives ; écrire la formule générale puis $\mathbb{E}(N)$.

#### Solution
**1)** $N$ prend ses valeurs dans $\mathbb{N}$ tout entier :

$$\boxed{N(\Omega) = \mathbb{N}}$$

$$\boxed{\mathbb{P}(N = k) = e^{-3000}\,\frac{3000^k}{k!}, \quad k \in \mathbb{N}}$$

**2)** Pour une loi de Poisson de paramètre $\lambda = 3000$ :

$$\boxed{\mathbb{E}(N) = 3000}$$

Pour les organisateurs, $\mathbb{E}(N)$ représente le **nombre moyen (attendu) de participants**, la valeur à retenir pour dimensionner la salle et le vestiaire.

### Q13
> [!INDICATION]
> Chaque participant choisit $V_1$ avec probabilité $\frac{1}{3}$, indépendamment des autres : reconnaître une situation de Bernoulli répétée.

> [!INDICATION]
> b) et c) sont les cas $k=0$ et $k=2500$ de la loi binomiale. d) Nommer la loi de $X$.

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
> [!INDICATION]
> « Léa dit que Séverine est dans la salle » : la fiabilité 70 % signifie $\mathbb{P}(E_1|E) = 0{,}7$ et $\mathbb{P}(E_1|\bar E) = 0{,}3$. Appliquer Bayes.

#### Solution
Par la formule de Bayes, avec $\mathbb{P}(E) = 0{,}8$ :

$$\mathbb{P}(E | E_1) = \frac{\mathbb{P}(E_1|E)\,\mathbb{P}(E)}{\mathbb{P}(E_1|E)\,\mathbb{P}(E) + \mathbb{P}(E_1|\bar{E})\,\mathbb{P}(\bar{E})}$$

$$\mathbb{P}(E | E_1) = \frac{0{,}7 \times 0{,}8}{0{,}7 \times 0{,}8 + 0{,}3 \times 0{,}2} = \frac{0{,}56}{0{,}62}$$

$$\boxed{\mathbb{P}(E | E_1) = \frac{28}{31} \approx 0{,}903}$$

> [!METHODE]
> Bayes « témoin » : la probabilité a posteriori se calcule toujours avec la table $\mathbb{P}(\text{témoignage} | \text{réalité}) \times \mathbb{P}(\text{réalité})$.

### Q15
> [!INDICATION]
> L'événement observé est $E_1 \cap \bar{E}_2$ (Léa dit « dans », Benoît dit « pas dans »). L'indépendance des affirmations s'applique conditionnellement à $E$ et à $\bar E$.

> [!INDICATION]
> Fiabilité de Benoît 90 % : $\mathbb{P}(E_2|E) = 0{,}9$, donc $\mathbb{P}(\bar E_2 | E) = 0{,}1$ ; et $\mathbb{P}(\bar E_2 | \bar E) = 0{,}9$. Poser Bayes avec ces quatre probabilités.

#### Solution
On conditionne par $E$ et $\bar{E}$, en utilisant l'indépendance des affirmations de Léa et Benoît : $\mathbb{P}(E_1 \cap \bar{E}_2 | E) = 0{,}7 \times 0{,}1$ et $\mathbb{P}(E_1 \cap \bar{E}_2 | \bar{E}) = 0{,}3 \times 0{,}9$. D'où :

$$\mathbb{P}(E | E_1 \cap \bar{E}_2) = \frac{0{,}7 \times 0{,}1 \times 0{,}8}{0{,}7 \times 0{,}1 \times 0{,}8 + 0{,}3 \times 0{,}9 \times 0{,}2} = \frac{0{,}056}{0{,}110}$$

$$\boxed{\mathbb{P}(E | E_1 \cap \bar{E}_2) = \frac{28}{55} \approx 0{,}509}$$

Les deux témoignages contradictoires ramènent la probabilité à environ une chance sur deux.

> [!PIEGE]
> « Fiable à 90 % » signifie que Benoît dit la vérité dans 90 % des cas, dans les deux sens : $\mathbb{P}(E_2|E) = 0{,}9$ **et** $\mathbb{P}(\bar E_2 | \bar E) = 0{,}9$.

## Exercice 2 — Partie III : quatre salles, quatre ambiances

**Rappel de cours** : chaîne de Markov finie à états $S_1, \dots, S_4$ : $V_{n+1} = A V_n$ où la colonne $j$ de $A$ est la loi de $Y_{n+1}$ sachant $Y_n = S_j$ (matrice stochastique en colonnes : chaque colonne somme à 1). Alors $V_n = A^n V_0$. Si les valeurs propres de $A$ autres que 1 sont de module $<1$, $A^n$ converge vers la matrice dont toutes les colonnes sont le vecteur stationnaire $\pi$ ($A\pi = \pi$, $\sum \pi_i = 1$).

### Q16
> [!INDICATION]
> Depuis une grande salle, les trois issues possibles ont pour probabilités $q$, $q$ et $2q$ ; la somme des probabilités de toutes les issues vaut 1.

#### Solution
Depuis une grande salle, les probabilités des trois issues possibles ($S_3$, $S_4$, l'autre grande salle) somment à 1 :

$$q + q + 2q = 4q = 1$$

$$\boxed{q = \frac{1}{4}}$$

### Q17
> [!INDICATION]
> Même raisonnement depuis une petite salle : les issues ont pour probabilités $q'$, $2q'$ et $2q'$.

#### Solution
Depuis une petite salle : l'autre petite salle avec probabilité $q'$, chacune des deux grandes avec probabilité $2q'$ :

$$q' + 2q' + 2q' = 5q' = 1$$

$$\boxed{q' = \frac{1}{5}}$$

### Q18
> [!INDICATION]
> $Z$ est dans $S_1$ à l'instant $n+1$ s'il était dans $S_2$ (probabilité $2q$), $S_3$ ou $S_4$ (probabilité $2q'$ depuis une petite salle). Ne pas oublier que depuis $S_1$ lui-même, on ne reste pas.

#### Solution
$Z$ est dans $S_1$ à l'instant $n+1$ s'il était à l'instant $n$ dans $S_2$ (probabilité de passer de $S_2$ à $S_1$ : $2q = \frac{1}{2}$), dans $S_3$ ou dans $S_4$ (probabilité de passer d'une petite salle à $S_1$ : $2q' = \frac{2}{5}$) :

$$\boxed{\mathbb{P}(Y_{n+1} = S_1) = \frac{1}{2}\,\mathbb{P}(Y_n = S_2) + \frac{2}{5}\,\mathbb{P}(Y_n = S_3) + \frac{2}{5}\,\mathbb{P}(Y_n = S_4)}$$

### Q19
> [!INDICATION]
> Même démarche pour $S_2$, $S_3$, $S_4$ : depuis une grande salle on va vers une petite donnée avec probabilité $q$, vers l'autre grande avec $2q$ ; depuis une petite salle on va vers l'autre petite avec $q'$ et vers chaque grande avec $2q'$.

#### Solution
Par le même raisonnement :

$$\mathbb{P}(Y_{n+1} = S_2) = \frac{1}{2}\,\mathbb{P}(Y_n = S_1) + \frac{2}{5}\,\mathbb{P}(Y_n = S_3) + \frac{2}{5}\,\mathbb{P}(Y_n = S_4)$$

$$\mathbb{P}(Y_{n+1} = S_3) = \frac{1}{4}\,\mathbb{P}(Y_n = S_1) + \frac{1}{4}\,\mathbb{P}(Y_n = S_2) + \frac{1}{5}\,\mathbb{P}(Y_n = S_4)$$

$$\mathbb{P}(Y_{n+1} = S_4) = \frac{1}{4}\,\mathbb{P}(Y_n = S_1) + \frac{1}{4}\,\mathbb{P}(Y_n = S_2) + \frac{1}{5}\,\mathbb{P}(Y_n = S_3)$$

### Q20
> [!INDICATION]
> Assembler les quatre relations de Q18–Q19 sous forme matricielle $V_{n+1} = A V_n$ : la colonne $j$ de $A$ contient les probabilités de passer de $S_j$ vers chaque salle.

> [!INDICATION]
> Vérifier que chaque colonne de $A$ somme à 1 (matrice stochastique en colonnes).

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
> [!INDICATION]
> La relation $V_{n+1} = A V_n$ s'itère : exprimer $V_n$ avec $A^n$ et $V_0$.

#### Solution
Par récurrence immédiate, pour tout $n \in \mathbb{N}$ :

$$\boxed{V_n = A^n V_0}$$

### Q22
> [!INDICATION]
> a) Traduire « 50 % dans $S_1$, 50 % dans $S_3$ » en vecteur colonne. b) Dans la formule admise de $A^n$, faire tendre $n \to +\infty$ : seuls les termes constants restent. c) De 22 h à 4 h, compter le nombre de changements d'heure, puis calculer $A^6 V_0$ (par récurrence ou avec la formule admise).

> [!INDICATION]
> c) Pour le calcul de $V_6$, on peut itérer la récurrence $V_{n+1} = AV_n$ en fractions exactes et vérifier à chaque étape que les quatre composantes somment à 1.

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

> [!PIEGE]
> De 22 h 00 à 4 h 00, il se produit 6 changements (23 h, 0 h, 1 h, 2 h, 3 h, 4 h), donc on calcule $V_6$ et non $V_5$.

#### Compléments de cours — Exercice 2

**Lois usuelles discrètes.** Poisson $\mathcal{P}(\lambda)$ : $\mathbb{E} = \lambda$, variance $\lambda$. Binomiale $\mathcal{B}(n,p)$ : somme de $n$ Bernoulli indépendantes. **Bayes** : $\mathbb{P}(A|B) = \frac{\mathbb{P}(B|A)\mathbb{P}(A)}{\sum_i \mathbb{P}(B|A_i)\mathbb{P}(A_i)}$ sur une partition $(A_i)$ de l'univers.

**Chaînes de Markov finies.** $V_{n+1} = A V_n$ avec $A$ stochastique en colonnes (colonnes = lois de transition). $V_n = A^n V_0$. Si 1 est valeur propre simple et les autres de module $< 1$, alors $A^n \to [\pi \cdots \pi]$ où $\pi$ est l'unique vecteur stationnaire ($A\pi = \pi$, $\sum \pi_i = 1$) : c'est la loi limite. Ici, par symétrie des salles, $\pi = (a,a,b,b)$ avec $A\pi = \pi$ et $2a+2b=1$ donnent $a = 4/13$, $b = 5/26$.

## Problème — Partie I : décomposition en série de Fourier

**Rappel de cours** : pour $g$ $2\pi$-périodique continue par morceaux de classe $C^1$ par morceaux, le théorème de Dirichlet affirme que la série de Fourier converge en tout $x$ vers $\frac{g(x^+)+g(x^-)}{2}$. Coefficients : $a_n = \frac{1}{\pi}\int_{-\pi}^{\pi} g(t)\cos(nt)dt$, $b_n = \frac{1}{\pi}\int_{-\pi}^{\pi} g(t)\sin(nt)dt$. Si $g$ est paire, $b_n = 0$. Si de plus $\sum |a_n| < \infty$, la convergence est normale.

### Q23
> [!INDICATION]
> Tracer la parabole $y=x^2$ sur chaque intervalle $[(2k-1)\pi, (2k+1)\pi[$ ; comment se raccordent les arches en les multiples impairs de $\pi$ ?

#### Solution
$g$ est $2\pi$-périodique, définie par $g(x) = x^2$ sur $[-\pi, \pi[$. Sur $[-2\pi, 2\pi]$, le graphe est constitué de trois arches de parabole $y = x^2$ sur $[-2\pi,-\pi[$, $[-\pi,\pi[$ et $[\pi, 2\pi]$, raccordées continûment aux points $-\pi$ et $\pi$ (valeur $\pi^2$) avec un **point anguleux** en chaque multiple impair de $\pi$ (dérivées à gauche et à droite opposées). La fonction prolongée est continue sur $\mathbb{R}$ et continue par morceaux de classe $C^1$.

### Q24
> [!INDICATION]
> $g$ est paire, donc les $b_n$ sont nuls. Pour $a_n$, deux intégrations par parties sur $\int x^2\cos(nx)dx$ ; le bord donne le signe $(-1)^n$.

> [!INDICATION]
> Ne pas oublier que le terme constant de la série est $\frac{a_0}{2}$.

#### Solution
$g$ est paire, donc $b_n = 0$ pour tout $n \geq 1$. Calcul de $a_0$ :

$$a_0 = \frac{1}{\pi}\int_{-\pi}^{\pi} x^2\,dx = \frac{2\pi^2}{3}$$

Pour $n \geq 1$, deux intégrations par parties donnent :

$$a_n = \frac{1}{\pi}\int_{-\pi}^{\pi} x^2 \cos(nx)\,dx = \frac{4(-1)^n}{n^2}$$

D'où la série de Fourier de $g$ :

$$\boxed{g(x) \sim \frac{\pi^2}{3} + \sum_{n=1}^{+\infty} \frac{4(-1)^n}{n^2}\cos(nx)}$$

### Q25
> [!INDICATION]
> $g$ est-elle continue ? continue par morceaux $C^1$ ? Appliquer Dirichlet. Que dire aussi de $\sum |a_n|$ ?

#### Solution
$g$ est $2\pi$-périodique, **continue** sur $\mathbb{R}$ et **continue par morceaux de classe $C^1$** (les seuls points anguleux sont les multiples impairs de $\pi$). Par le théorème de Dirichlet, la série de Fourier de $g$ converge en tout point $x$ vers $\frac{g(x^+) + g(x^-)}{2} = g(x)$. De plus $\sum |a_n| = 4\sum \frac{1}{n^2} < +\infty$ : la convergence est même **normale**.

$$\boxed{\forall x \in \mathbb{R}, \quad \frac{\pi^2}{3} + \sum_{n=1}^{+\infty} \frac{4(-1)^n}{n^2}\cos(nx) = g(x)}$$

### Q26
> [!INDICATION]
> Évaluer l'égalité de Q25 en un point où $\cos(nx)$ vaut $(-1)^n$ et où $g$ est connue : $x = \pi$.

#### Solution
En $x = \pi$, la somme vaut $g(\pi) = \pi^2$ (continuité) et $\cos(n\pi) = (-1)^n$, donc :

$$\pi^2 = \frac{\pi^2}{3} + \sum_{n=1}^{+\infty} \frac{4(-1)^n}{n^2}(-1)^n = \frac{\pi^2}{3} + 4\sum_{n=1}^{+\infty} \frac{1}{n^2}$$

$$\boxed{\sum_{n=1}^{+\infty} \frac{1}{n^2} = \frac{\pi^2}{6}}$$

> [!METHODE]
> « Évaluer la série de Fourier en un point bien choisi » est la méthode standard pour calculer une somme de série : choisir $x$ où cosinus et valeur de $g$ se simplifient.

## Problème — Partie II : étude d'une fonction définie par morceaux

**Rappel de cours** : $\ln(1-t) = -\sum_{k\geq1} \frac{t^k}{k}$ pour $|t|<1$. Théorème de prolongement de la dérivée : si $f$ est continue en $a$, dérivable autour de $a$, et si $f'(x)$ tend vers $L$ en $a$, alors $f$ est dérivable en $a$ avec $f'(a) = L$. Une fonction égale à une série entière sur un intervalle ouvert y est $C^\infty$. Coefficients d'une série entière : $f^{(n)}(0) = n!\,a_n$.

### Q27
> [!INDICATION]
> Hors 0, $f$ est un quotient de fonctions $C^1$. En 0, utiliser le DL de $\ln(1-t)$ à l'ordre 3 pour la continuité, puis calculer $f'(t)$ pour $t \neq 0$ et sa limite en 0 (théorème de prolongement).

#### Solution
Pour $t \neq 0$ sur $]-\infty, 1[$, $f$ est un quotient de fonctions $C^1$, donc $f$ est $C^1$ sur $]-\infty,0[\ \cup\ ]0,1[$. En $t = 0$ : $\lim_{t\to 0} \frac{\ln(1-t)}{t} = -1 = f(0)$, donc $f$ est continue en 0. Pour $t \neq 0$ :

$$f'(t) = \frac{-\frac{t}{1-t} - \ln(1-t)}{t^2}$$

Avec $\ln(1-t) = -t - \frac{t^2}{2} - \frac{t^3}{3} + O(t^4)$ et $\frac{t}{1-t} = t + t^2 + t^3 + O(t^4)$, le numérateur vaut $-\frac{t^2}{2} - \frac{2t^3}{3} + O(t^4)$, d'où :

$$\lim_{t \to 0} f'(t) = -\frac{1}{2}$$

Par le théorème de prolongement de la dérivée, $f$ est dérivable en 0 avec $f'(0) = -\frac{1}{2}$, et $f'$ est continue en 0 :

$$\boxed{f \text{ est de classe } C^1 \text{ sur } ]-\infty, 1[}$$

### Q28
> [!INDICATION]
> Pour $|t| < 1$, diviser le développement de $\ln(1-t)$ par $t$ : $f$ coïncide avec une série entière sur $]-1,1[$. Ailleurs ($t \leq -1$), $f$ est un quotient de fonctions $C^\infty$.

#### Solution
Pour $|t| < 1$, $\ln(1-t) = -\sum_{k=1}^{+\infty} \frac{t^k}{k}$, donc :

$$f(t) = -\sum_{k=1}^{+\infty} \frac{t^{k-1}}{k} = \sum_{n=0}^{+\infty} \frac{-1}{n+1}\,t^n$$

Sur $]-1,1[$, $f$ **coïncide avec une série entière de rayon de convergence 1**, donc $f$ est $C^\infty$ sur $]-1,1[$. Sur $]-\infty, -1]$, $t \neq 0$ et $1-t > 0$ : $f$ est un quotient de fonctions $C^\infty$, donc $C^\infty$. Conclusion :

$$\boxed{f \text{ est de classe } C^\infty \text{ sur } ]-\infty, 1[}$$

### Q29
> [!INDICATION]
> Par unicité des coefficients d'une série entière, $\frac{f^{(n)}(0)}{n!}$ est le coefficient de $t^n$ dans le développement de Q28.

#### Solution
Par unicité des coefficients d'une série entière, pour $n \geq 1$ :

$$\frac{f^{(n)}(0)}{n!} = \frac{-1}{n+1}$$

$$\boxed{f^{(n)}(0) = -\frac{n!}{n+1}, \qquad n \in \mathbb{N}^*}$$

## Problème — Partie III : dilogarithme et sommes de séries

**Rappel de cours** : intégration terme à terme d'une série entière sur son intervalle de convergence ouvert ; changement de variable et intégration par parties dans les intégrales ; intégrale généralisée $\int_0^1 \ln(1-t)dt$ convergente ; continuité d'une intégrale à paramètre quand l'intégrale généralisée converge ; dérivation sous le signe somme pour une série entière. Par continuité (Abel), une série entière $\sum a_k x^k$ qui converge en $x=1$ a pour limite en $1^-$ sa valeur en 1.

### Q30
> [!INDICATION]
> a) $f$ est continue sur $]-\infty,1[$, donc intégrable sur tout segment. b) Découper en 0 (prolongement par continuité) et 1 (équivalent $\ln(1-t)$). c) $L(x) = -\int_0^x f$ ; faire tendre $x \to 1^-$. d) Intégrer terme à terme la série entière de $f$ entre 0 et $x$.

#### Solution
**a)** $f$ étant continue sur $]-\infty,1[$, pour tout $x < 1$ l'intégrale $\int_x^0 f(t)\,dt$ existe :

$$\boxed{L \text{ est définie sur } ]-\infty, 1[}$$

**b)** En $t = 0$, $\frac{\ln(1-t)}{t} \to -1$ ; en $t = 1$, $\frac{\ln(1-t)}{t} \sim \ln(1-t)$, et $\int^{1} \ln(1-t)\,dt$ converge (primitive explicite à limite finie). Donc :

$$\boxed{\int_0^1 \frac{\ln(1-t)}{t}\,dt \text{ converge}}$$

**c)** On a $L(x) = -\int_0^x f(t)\,dt$. Quand $x \to 1^-$, cette intégrale généralisée admet une limite finie d'après **b)**, égale à $L(1) = -\int_0^1 f(t)\,dt$. Ainsi $L$ se prolonge continûment en 1 :

$$\boxed{L \text{ est continue sur } ]-\infty, 1]}$$

**d)** Pour $|x| < 1$, en intégrant terme à terme la série entière de $f$ (Q28) :

$$L(x) = -\int_0^x \left(-\sum_{k=1}^{+\infty} \frac{t^{k-1}}{k}\right) dt = \sum_{k=1}^{+\infty} \frac{x^k}{k^2}$$

$$\boxed{I = \mathopen{]-1,1[}, \qquad L(x) = \sum_{k=1}^{+\infty} \frac{x^k}{k^2}}$$

### Q31
> [!INDICATION]
> a) IPP dans $\int_0^x \frac{\ln(1-t)}{t}dt$ avec $u = \ln(1-t)$, $v = \ln t$ (le bord en 0 est nul car $t\ln t \to 0$), puis le changement de variable $s = 1-t$ dans l'intégrale restante. b) Évaluer en $x = \frac{1}{2}$ et utiliser $L(1) = \sum 1/k^2 = \pi^2/6$. c) Évaluer la série entière de $L$ en $\frac{1}{2}$.

#### Solution
**a)** Pour $x \in \mathopen{]0,1[}$, IPP avec $u = \ln(1-t)$, $dv = \frac{dt}{t}$ ($v = \ln t$) dans $\int_0^x \frac{\ln(1-t)}{t}dt$ :

$$\int_0^x \frac{\ln(1-t)}{t}\,dt = \Big[\ln(1-t)\ln t\Big]_0^x + \int_0^x \frac{\ln t}{1-t}\,dt$$

Le terme de bord en 0 tend vers 0 car $\ln(1-t)\ln t \sim -t\ln t \to 0$. Dans la deuxième intégrale, le changement de variable $s = 1-t$ donne $\int_{1-x}^{1} \frac{\ln(1-s)}{s}\,ds = -L(1) + L(1-x)$. Au total $\int_0^x \frac{\ln(1-t)}{t}dt = \ln(1-x)\ln x + L(1-x) - L(1)$, et comme $L(x) = -\int_0^x \frac{\ln(1-t)}{t}dt$ :

$$\boxed{\forall x \in \mathopen{]0,1[}, \quad L(x) = -\ln(1-x)\ln x + L(1) - L(1-x)}$$

**b)** En $x = \frac{1}{2}$ : $L(\frac{1}{2}) = -(\ln 2)^2 + L(1) - L(\frac{1}{2})$, donc $2L(\frac{1}{2}) = L(1) - (\ln 2)^2$. Or $L(1) = \sum_{k\geq 1} \frac{1}{k^2} = \frac{\pi^2}{6}$ (Q26 et continuité en 1) :

$$\boxed{L\Big(\frac{1}{2}\Big) = \frac{\pi^2}{12} - \frac{(\ln 2)^2}{2}}$$

**c)** Par la série entière de $L$ en $x = \frac{1}{2}$ :

$$\boxed{\sum_{n=1}^{+\infty} \frac{1}{2^n n^2} = \frac{\pi^2}{12} - \frac{(\ln 2)^2}{2}}$$

### Q32
> [!INDICATION]
> a) Dans la série entière de $L$, regrouper les termes pairs de $L(x)$ et $L(-x)$. b) Faire tendre $x \to 1^-$ dans la relation (continuité de $L$ en $\pm 1$), puis lire la série en $-1$.

#### Solution
**a)** Pour $x \in \mathopen{]-1,1[}$, d'après la série entière :

$$L(x) + L(-x) = \sum_{k=1}^{+\infty} \frac{x^k + (-x)^k}{k^2} = 2\sum_{j=1}^{+\infty} \frac{x^{2j}}{(2j)^2} = \frac{1}{2}\sum_{j=1}^{+\infty} \frac{(x^2)^j}{j^2}$$

$$\boxed{\forall x \in \mathopen{]-1,1[}, \quad L(x) + L(-x) = \frac{L(x^2)}{2}}$$

**b)** Par continuité de $L$ en 1 et en $-1$, on fait tendre $x \to 1^-$ : $L(1) + L(-1) = \frac{L(1)}{2}$, donc $L(-1) = -\frac{L(1)}{2} = -\frac{\pi^2}{12}$. Comme $L(-1) = \sum_{n\geq 1} \frac{(-1)^n}{n^2}$ :

$$\boxed{\sum_{n=1}^{+\infty} \frac{(-1)^n}{n^2} = -\frac{\pi^2}{12}}$$

### Q33
> [!INDICATION]
> a) et b) sont immédiats (positivité et comparaison de $1-x$ et $1+x$). c) Dériver $\phi$ en utilisant $L'(x) = -\frac{\ln(1-x)}{x}$ et les dérivées de $\frac{1-x}{1+x}$ et $\frac{x-1}{x+1}$ (opposées) : tout se simplifie. d) Faire tendre $x \to 0^+$ : utiliser la continuité de $L$ en $\pm 1$ et $x\ln x \to 0$. e) Résoudre $x = \frac{1-x}{1+x}$, puis remarquer que $\frac{1+x_0}{1-x_0} = \frac{1}{x_0}$ et développer $L(x_0) - L(-x_0)$ en série.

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

> [!METHODE]
> Pour établir une identité fonctionnelle sur $L$ : dériver la différence $\phi$, montrer qu'elle est nulle, puis fixer la constante par une limite bien choisie (ici $x \to 0^+$, où $L(1)$ et $L(-1)$ interviennent). Pour en déduire une somme : choisir le point fixe $x_0$ de $x \mapsto \frac{1-x}{1+x}$.

#### Compléments de cours — Problème

**Séries de Fourier.** Coefficients, parité, théorème de Dirichlet (convergence vers la demi-somme des limites à gauche et à droite), convergence normale si $\sum |a_n| + |b_n| < \infty$. Évaluation en un point pour calculer une somme de série ($\zeta(2) = \pi^2/6$ en $x = \pi$).

**Séries entières et régularité.** $f(t) = \frac{\ln(1-t)}{t}$ coïncide sur $]-1,1[$ avec $-\sum_{k\geq1} \frac{t^{k-1}}{k}$ : d'où $C^\infty$ et $f^{(n)}(0) = -\frac{n!}{n+1}$. Intégration terme à terme : $L(x) = \sum_{k\geq1} \frac{x^k}{k^2}$ sur $]-1,1[$, prolongement continu en 1 car $\int_0^1 \frac{\ln(1-t)}{t}dt$ converge, et $L(1) = \zeta(2) = \pi^2/6$.

**Dilogarithme.** Identités fonctionnelles obtenues par dérivation puis limite : $L(x) = -\ln(1-x)\ln x + L(1) - L(1-x)$ (relation du « miroir »), $L(x) + L(-x) = \frac{L(x^2)}{2}$ (partie paire), et l'identité à quatre termes de Q33, qui au point fixe $x_0 = \sqrt{2}-1$ donne la somme $\sum_{n\geq0} \frac{(\sqrt{2}-1)^{2n+1}}{(2n+1)^2} = \frac{\pi^2}{16} - \frac{1}{4}\ln^2(\sqrt{2}-1)$.

## Bilan

**Méthodes à retenir** :

- **Algèbre linéaire (Exercice 1, partie I)** : calculer $f(X^k)$ pour lire la matrice ; matrice triangulaire $\Rightarrow$ spectre en diagonale ; valeurs propres distinctes $\Rightarrow$ diagonalisable ; noyau/rang depuis le spectre ; degré d'un vecteur propre par le coefficient dominant ; unicité du polynôme propre unitaire par degré.
- **Produits scalaires et IPP (Exercice 1, partie II)** : le poids $t^2-t-2$ s'annule aux bornes $\Rightarrow$ IPP à bord nul $\Rightarrow$ $f$ symétrique $\Rightarrow$ famille $(P_k)$ orthogonale, $P_k \in (\mathbb{R}_{k-1}[X])^\perp$ ; projection de $X^2$ sur $\mathbb{R}_1[X]$ par décomposition $X^2 = P_2 + (X + \frac{1}{2})$.
- **Probabilités (Exercice 2)** : Poisson, binomiale, Bayes avec un puis deux témoins ; chaîne de Markov $V_{n+1} = A V_n$, matrice stochastique en colonnes, $V_n = A^n V_0$, vecteur stationnaire $\pi = (\frac{4}{13}, \frac{4}{13}, \frac{5}{26}, \frac{5}{26})$, limite de $A^n$, calcul de $V_6$ à 4 h 00 (salle $S_1$, proba $\approx 0{,}3116$).
- **Analyse (Problème)** : série de Fourier de $x^2$, Dirichlet, $\sum \frac{1}{n^2} = \frac{\pi^2}{6}$ ; $f(t) = \frac{\ln(1-t)}{t}$ $C^\infty$ avec $f^{(n)}(0) = -\frac{n!}{n+1}$ ; dilogarithme $L(x) = \sum_{k\geq1} \frac{x^k}{k^2}$ sur $]-1,1[$, $L(1) = \frac{\pi^2}{6}$, relations fonctionnelles et sommes : $L(\frac{1}{2}) = \frac{\pi^2}{12} - \frac{(\ln 2)^2}{2}$, $\sum \frac{(-1)^n}{n^2} = -\frac{\pi^2}{12}$, $\sum_{n\geq0} \frac{(\sqrt{2}-1)^{2n+1}}{(2n+1)^2} = \frac{\pi^2}{16} - \frac{1}{4}\ln^2(\sqrt{2}-1)$.

**Pré-requis à revoir** : degrés et division euclidienne des polynômes, réduction des endomorphismes, intégration par parties et produits scalaires, lois usuelles discrètes et Bayes, chaînes de Markov finies, séries de Fourier et de Taylor, intégration terme à terme, intégrales généralisées.

**Questions classiques transposables à d'autres sujets** : Q3–Q4 (matrice triangulaire et spectre), Q7 (base de polynômes propres), Q10 (autoadjonction par IPP), Q14–Q15 (Bayes), Q20–Q22 (matrice de transition, $A^n$, loi limite), Q24–Q26 (Fourier de $x^2$ et $\zeta(2)$), Q27–Q29 (DL et série entière de $\ln(1-t)/t$), Q31–Q33 (identités fonctionnelles du dilogarithme).

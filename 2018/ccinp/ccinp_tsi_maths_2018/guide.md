# CCINP TSI — Maths 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique de mathématiques de la filière TSI, durée 4 heures, **calculatrices interdites**. Le sujet comporte **deux problèmes indépendants**, soit **42 questions** (Q1 à Q42), que l'on peut traiter dans l'ordre de son choix — prévoir environ **2 heures par problème**, en gardant 10 minutes de relecture.

- **Problème 1 (Q1 à Q24)** — *probabilités discrètes* : on étudie $V_{d2}$, l'ensemble des variables aléatoires réelles discrètes admettant un moment d'ordre 2, et on montre que c'est un **sous-espace vectoriel** (Q8). Partie I (Q1-Q13) : loi de Bernoulli, indépendance, formules de l'espérance, inégalité $|xy| \leq \frac{x^2+y^2}{2}$, artifice de la loi certaine, covariance. Partie II (Q14-Q24) : matrice de covariance $K$ de trois variables — exemple explicite très calculatoire (Q14-Q21) où $K$ s'écrit $\operatorname{diag}(p_1,p_2,p_3) - {}^t p\,p$, puis cas général : $K$ symétrique (Q22) et **positive** (Q23-Q24).
- **Problème 2 (Q25 à Q42)** — *équation différentielle et séries entières* : $(E_\mu)\; 16(x^2-x)y'' + (16x-8)y' - \mu y = 0$ sur $]0,1[$. Partie I ($\mu = 0$) : résolution explicite par le changement $z = y'$ et la primitive $\arcsin(2x-1)$. Partie II ($\mu \neq 0$) : solution développable en série entière, relation de récurrence sur les $a_n$, cas polynomial $\mu = 16p^2$, rayon $R = 1$ sinon. Partie III ($\mu = 1$, $a_0 = 1$) : formule close des coefficients, équivalent de Stirling, convergence absolue aux bornes, existence d'une solution non nulle de $(E_1)$.

Notions du programme mobilisées : probabilités discrètes (loi de Bernoulli, indépendance, espérance $E(g(X)) = \sum g(x_i)P(X=x_i)$, variance, covariance, $\sigma$-additivité) ; inégalité $(a+b)^2 \leq 2(a^2+b^2)$ ; algèbre linéaire (matrices symétriques, théorème spectral, rang et mineurs, trace, valeurs propres, formes quadratiques) ; équations différentielles linéaires (réduction de l'ordre, équation du premier ordre $z' + a(x)z = 0$, primitives usuelles) ; séries entières (classe $C^\infty$, dérivation terme à terme, unicité des coefficients, règle de d'Alembert, séries de Riemann) ; formule de Stirling.

Questions abordables à ne pas laisser passer : Q1, Q2, Q6, Q9, Q10, Q14, Q18, Q22, Q25, Q26, Q27, Q31, Q34. Questions plus techniques : Q5 (double somme), Q7-Q8 (domination), Q19-Q21 (rang, valeurs propres, cas $p = \frac{1}{3}$), Q32-Q33 (coefficients de la série), Q38-Q40 (factorielles et Stirling), Q41 (convergence aux bornes).

## Problème 1 — Variables aléatoires discrètes de carré intégrable

Rappel de cours : si $X$ est une variable aléatoire discrète d'ensemble image $\{x_i\}$, alors $E(g(X)) = \sum_i g(x_i) P(X = x_i)$ dès que la somme a un sens ; en particulier $E(X) = \sum_i x_i p_i$. Deux variables $X$ et $Y$ sont **indépendantes** si et seulement si $P([X=x_i]\cap[Y=y_j]) = P(X=x_i)P(Y=y_j)$ pour tous $i, j$. La **variance** est $\operatorname{Var}(X) = E(X^2) - E(X)^2$ et la **covariance** $\operatorname{cov}(X,Y) = E((X-E(X))(Y-E(Y)))$. Le sujet admet le résultat de domination suivant : si $Z$ est d'espérance finie et $|T(\omega)| \leq Z(\omega)$ pour tout $\omega$, alors $T$ est d'espérance finie et $E(T) \leq E(Z)$.

On note $V_{d2}$ l'ensemble des variables aléatoires réelles discrètes $X$ telles que $E(X^2)$ existe.

### Partie I — Étude de l'ensemble $V_{d2}$

**I.1 — Exemple simple.** Soit $V$ une variable aléatoire sur $\Omega$ suivant la loi de Bernoulli de paramètre $p$.

### Q1

> [!INDICATION]
> Recopier la définition du cours : ensemble image et probabilité de chaque valeur.

#### Solution

La **loi de Bernoulli de paramètre $p$** (avec $p \in [0,1]$) est la loi définie par :

$$V(\Omega) = \{0, 1\}, \qquad P(V = 1) = p, \qquad P(V = 0) = 1 - p.$$

### Q2

> [!INDICATION]
> Une Bernoulli ne prend que les valeurs 0 et 1 : que vaut $V^2$ en fonction de $V$ ?

> [!INDICATION]
> Calculer $E(V^2)$ directement avec la définition de l'espérance d'une variable discrète.

#### Solution

$V$ est à valeurs dans $\{0,1\}$, donc $V^2 = V$ et :

$$E(V^2) = E(V) = 0 \times (1-p) + 1 \times p = p,$$

qui est fini. Ainsi :

$$\boxed{V \in V_{d2}.}$$

> [!METHODE]
> Pour montrer qu'une variable bornée appartient à $V_{d2}$, remarquer que $X^2$ est alors aussi bornée, donc d'espérance finie.

**I.2 — Cadre général.** Soient $X$ et $Y$ deux variables aléatoires de $V_{d2}$, d'ensembles images $X(\Omega) = \{x_i\}_{i \in \mathbb{N}}$ et $Y(\Omega) = \{y_j\}_{j \in \mathbb{N}}$, avec :

$$P([X = x_i] \cap [Y = y_j]) = r_{ij}, \qquad P([X = x_i]) = p_i, \qquad P([Y = y_j]) = q_j.$$

### Q3

> [!INDICATION]
> $r_{ij} = p_i q_j$ se réécrit $P(A \cap B) = P(A)P(B)$ : reconnaître une définition du cours.

#### Solution

Avoir $r_{ij} = p_i q_j$ pour tout $(i,j) \in \mathbb{N}^2$, c'est exactement dire que, pour tous $i$ et $j$ :

$$P([X = x_i] \cap [Y = y_j]) = P([X = x_i])\,P([Y = y_j]),$$

c'est-à-dire que les événements $[X = x_i]$ et $[Y = y_j]$ sont indépendants deux à deux, pour tous $i, j$. C'est la définition de l'indépendance des variables $X$ et $Y$ :

$$\boxed{X \text{ et } Y \text{ doivent être indépendantes.}}$$

### Q4

> [!INDICATION]
> Appliquer la formule $E(g(X)) = \sum_i g(x_i) p_i$ à $g : x \mapsto x^2$.

#### Solution

$X^2$ est une variable aléatoire discrète, et $P(X^2 = x_i^2) = P(X = x_i) = p_i$. La formule de l'espérance d'une fonction d'une variable discrète donne :

$$\boxed{E(X^2) = \sum_{i=0}^{+\infty} p_i x_i^2.}$$

Formulation équivalente pour $Y$ :

$$\boxed{E(Y^2) = \sum_{j=0}^{+\infty} q_j y_j^2.}$$

### Q5

> [!INDICATION]
> Pour $i$ fixé, que vaut la réunion sur $j$ des événements $[X = x_i] \cap [Y = y_j]$ ? Sont-ils deux à deux disjoints ?

> [!INDICATION]
> $\sigma$-additivité pour exprimer $p_i$ avec les $r_{ij}$, puis intervertir les deux sommes : pourquoi a-t-on le droit (signe des termes) ?

#### Solution

Pour $i$ fixé, les événements $[X = x_i] \cap [Y = y_j]$, $j \in \mathbb{N}$, sont deux à deux disjoints et de réunion $[X = x_i]$ : ils forment une partition de $[X = x_i]$. Par $\sigma$-additivité :

$$p_i = P([X = x_i]) = \sum_{j=0}^{+\infty} P([X = x_i] \cap [Y = y_j]) = \sum_{j=0}^{+\infty} r_{ij}.$$

Tous les termes de la double somme étant positifs, on peut sommer dans l'ordre que l'on veut (Tonelli) :

$$E(X^2) = \sum_{i=0}^{+\infty} p_i x_i^2 = \sum_{i=0}^{+\infty} \left(\sum_{j=0}^{+\infty} r_{ij}\right) x_i^2 = \sum_{i=0}^{+\infty}\sum_{j=0}^{+\infty} r_{ij}\, x_i^2.$$

$$\boxed{\forall i \in \mathbb{N},\ p_i = \sum_{j=0}^{+\infty} r_{ij}, \qquad E(X^2) = \sum_{i=0}^{+\infty}\sum_{j=0}^{+\infty} r_{ij}\, x_i^2.}$$

De la même manière :

$$\boxed{E(Y^2) = \sum_{j=0}^{+\infty}\sum_{i=0}^{+\infty} r_{ij}\, y_j^2.}$$

> [!PIEGE]
> L'interversion des sommes se justifie ici parce que tous les termes $r_{ij} x_i^2$ sont **positifs** (Tonelli) : ce n'est pas le théorème de Fubini général, qui exigerait la convergence absolue avec des signes quelconques.

### Q6

> [!INDICATION]
> Partir de $(|x| - |y|)^2 \geq 0$ et développer.

#### Solution

Pour tous réels $x, y$ : $(|x| - |y|)^2 \geq 0$, soit $x^2 + y^2 - 2|xy| \geq 0$, d'où :

$$\boxed{\forall (x,y) \in \mathbb{R}^2, \quad |xy| \leq \frac{x^2 + y^2}{2}.}$$

> [!METHODE]
> C'est l'inégalité « de Young » $ab \leq \frac{a^2+b^2}{2}$, conséquence de $(a-b)^2 \geq 0$ : elle sera le ressort de Q7, Q8 et Q11.

### Q7

> [!INDICATION]
> Appliquer le résultat admis à un couple $(T, Z)$ bien choisi : poser $Z = \frac{X^2+Y^2}{2}$ et utiliser Q6 point par point.

> [!INDICATION]
> Vérifier que ce $Z$ est bien d'espérance finie (utiliser $X, Y \in V_{d2}$ et la linéarité).

#### Solution

Appliquons le résultat admis avec $T = XY$ et $Z = \frac{X^2 + Y^2}{2}$. D'après Q6, pour tout $\omega \in \Omega$ :

$$|X(\omega)Y(\omega)| \leq \frac{X(\omega)^2 + Y(\omega)^2}{2} = Z(\omega).$$

Comme $X, Y \in V_{d2}$, $E(Z) = \frac{1}{2}\left(E(X^2) + E(Y^2)\right)$ existe. Le résultat admis donne alors que $XY$ admet une espérance finie et :

$$\boxed{E(XY) \text{ existe et } E(XY) \leq E(Z) = \frac{1}{2}\left(E(X^2) + E(Y^2)\right).}$$

### Q8

> [!INDICATION]
> Vérifier les trois axiomes d'un sous-espace vectoriel : la variable nulle, la stabilité par somme, la stabilité par multiplication par un scalaire.

> [!INDICATION]
> Pour $X + Y$ : majorer $(X+Y)^2$ point par point par une combinaison de $X^2$ et $Y^2$ (utiliser $(a+b)^2 \leq 2(a^2+b^2)$), puis conclure avec le résultat admis.

#### Solution

Notons $\mathcal{L}$ l'espace vectoriel des variables aléatoires réelles sur $\Omega$. Vérifions les trois propriétés d'un sous-espace vectoriel :

- $0 \in V_{d2}$ car $E(0^2) = 0$ existe ;
- si $X, Y \in V_{d2}$, alors pour tout $\omega$ : $(X+Y)^2(\omega) \leq 2\left(X^2(\omega) + Y^2(\omega)\right)$ (car $(a+b)^2 \leq 2(a^2+b^2)$ pour tous réels $a, b$). En appliquant le résultat admis à $T = (X+Y)^2$ et $Z = 2(X^2+Y^2)$, qui est d'espérance finie puisque $X, Y \in V_{d2}$, on obtient que $(X+Y)^2$ admet une espérance finie, donc $X + Y \in V_{d2}$ ;
- si $\lambda \in \mathbb{R}$ et $X \in V_{d2}$, $E((\lambda X)^2) = \lambda^2 E(X^2)$ existe, donc $\lambda X \in V_{d2}$.

$$\boxed{V_{d2} \text{ est un sous-espace vectoriel de } \mathcal{L}.}$$

> [!PIEGE]
> On a seulement $(X+Y)^2 \leq 2(X^2+Y^2)$, pas d'égalité : c'est l'inégalité qui permet de conclure par domination, pas un calcul exact.

**I.3 — Artifice de calcul : utilisation de la loi certaine.** On considère $Z$ variable aléatoire certaine égale à 1.

### Q9

> [!INDICATION]
> Une variable certaine égale à 1 ne prend qu'une seule valeur : laquelle, et avec quelle probabilité ?

#### Solution

$$\boxed{Z(\Omega) = \{1\}, \qquad P(Z = 1) = 1.}$$

$Z$ suit la **loi certaine** égale à 1 (masse de Dirac en 1).

### Q10

> [!INDICATION]
> Calcul direct de $E(Z^2)$ avec la définition.

#### Solution

$$E(Z^2) = 1^2 \times P(Z = 1) = 1,$$

qui existe, donc :

$$\boxed{Z \in V_{d2}.}$$

### Q11

> [!INDICATION]
> Appliquer Q7 au couple $(X, Z)$ où $Z$ est la variable certaine 1 (Q9-Q10) : majorer $|X \cdot 1|$ avec Q6.

#### Solution

Appliquons Q7 au couple $(X, Z)$, où $Z$ est la variable certaine égale à 1 (qui appartient à $V_{d2}$ d'après Q10). Pour tout $\omega$ :

$$|X(\omega) Z(\omega)| = |X(\omega)| \leq \frac{X(\omega)^2 + Z(\omega)^2}{2} = \frac{X(\omega)^2 + 1}{2}.$$

La variable $\frac{X^2+1}{2}$ est d'espérance finie $\frac{1}{2}\left(E(X^2)+1\right)$ puisque $X \in V_{d2}$ et $Z \in V_{d2}$. Donc $XZ = X$ admet une espérance finie et :

$$\boxed{X \text{ admet une espérance et } E(X) \leq \frac{1}{2}\left(1 + E(X^2)\right).}$$

> [!METHODE]
> L'astuce de la **loi certaine** $Z = 1$ sert à contrôler $E(X)$ par $E(X^2)$ : c'est elle qui fait exister l'espérance (et donc la variance) de toute variable de $V_{d2}$.

### Q12

> [!INDICATION]
> Développer le produit $(X - E(X))(Y - E(Y))$ et appliquer la linéarité de l'espérance.

#### Solution

Par définition, puis linéarité de l'espérance (les variables aléatoires finies admettent toutes les espérances mises en jeu) :

$$\operatorname{cov}(X,Y) = E\big[(X - E(X))(Y - E(Y))\big] = E\big[XY - X E(Y) - Y E(X) + E(X)E(Y)\big]$$

$$= E(XY) - E(Y)E(X) - E(X)E(Y) + E(X)E(Y).$$

$$\boxed{\operatorname{cov}(X,Y) = E(XY) - E(X)E(Y).}$$

### Q13

> [!INDICATION]
> Assembler les résultats précédents : Q11 donne les espérances (donc les variances), Q7 donne l'existence de $E(XY)$.

#### Solution

Soit $(X, Y) \in (V_{d2})^2$. D'après Q11, $X$ et $Y$ admettent une espérance finie, donc admettent une variance :

$$\operatorname{Var}(X) = E(X^2) - E(X)^2, \qquad \operatorname{Var}(Y) = E(Y^2) - E(Y)^2.$$

D'après Q7, $E(XY)$ existe. Par la formule (1) de Q12 :

$$\boxed{\operatorname{cov}(X,Y) = E(XY) - E(X)E(Y) \text{ existe.}}$$

### Partie II — Étude de la matrice de covariance

Rappel de cours : pour $A \in M_n(\mathbb{R})$, $\operatorname{rg}(A)$ est la dimension de l'espace engendré par ses colonnes ; un mineur extrait non nul de taille $r$ assure $\operatorname{rg}(A) \geq r$, et le théorème du rang donne $\dim \ker A = n - \operatorname{rg}(A)$. Une matrice symétrique réelle est diagonalisable (théorème spectral). La trace vaut la somme des valeurs propres comptées avec multiplicité. La forme quadratique associée à $K$ est $X \mapsto {}^t X K X$.

Soient $V_1, V_2, V_3 \in V_{d2}$ et $K = (k_{ij})_{1 \leq i,j \leq 3}$ définie par $k_{ij} = \operatorname{cov}(V_i, V_j)$.

**II.1 — Étude d'un exemple.** On suppose que $V_1, V_2, V_3$ sont à valeurs dans $\{0,1\}$ et que leur loi jointe est donnée par (2), avec $p_1, p_2, p_3 \in \,]0,1[$ et $p_1 + p_2 + p_3 = 1$ :

$$P([V_1 = i] \cap [V_2 = j] \cap [V_3 = k]) = \begin{cases} p_1 & \text{si } j = k = 1,\ i = 0, \\ p_2 & \text{si } i = k = 1,\ j = 0, \\ p_3 & \text{si } i = j = 1,\ k = 0, \\ 0 & \text{sinon.} \end{cases}$$

### Q14

> [!INDICATION]
> Calculer $P(V_1 = 1)$ en sommant la loi jointe (2) sur $j$ et $k$ : quels triplets $(i,j,k)$ ont une probabilité non nulle quand $i = 1$ ?

> [!INDICATION]
> En déduire $P(V_1 = 0)$, reconnaître une loi de Bernoulli, et refaire le raisonnement pour $V_2$ et $V_3$.

#### Solution

En sommant la loi jointe sur $j$ et $k$, seuls deux triplets donnent une probabilité non nulle lorsque $i = 1$ : $(i,j,k) = (1,0,1)$, de probabilité $p_2$, et $(1,1,0)$, de probabilité $p_3$. Donc :

$$P(V_1 = 1) = p_2 + p_3 = 1 - p_1, \qquad P(V_1 = 0) = p_1.$$

Comme $V_1(\Omega) \subseteq \{0,1\}$, $V_1$ suit la loi de Bernoulli de paramètre $1 - p_1$. Par symétrie des rôles de $V_1, V_2, V_3$ :

$$\boxed{V_1 \sim \mathcal{B}(1-p_1), \quad V_2 \sim \mathcal{B}(1-p_2), \quad V_3 \sim \mathcal{B}(1-p_3).}$$

### Q15

> [!INDICATION]
> $S = 2$ correspond à quels triplets $(i,j,k)$ ? Ce sont exactement les trois événements de probabilité non nulle de (2), disjoints.

> [!INDICATION]
> Utiliser $p_1+p_2+p_3 = 1$, puis $\operatorname{Var}(S) = E(S^2) - E(S)^2$.

#### Solution

$S = V_1 + V_2 + V_3$ vaut 2 exactement sur la réunion disjointe des trois événements de probabilité non nulle de (2) :

$$P(S = 2) = P(0,1,1) + P(1,0,1) + P(1,1,0) = p_1 + p_2 + p_3 = 1.$$

Ainsi $S = 2$ presque sûrement, donc $E(S) = 2$ et $E(S^2) = 4$, d'où :

$$\boxed{P(S = 2) = 1, \qquad \operatorname{Var}(S) = E(S^2) - E(S)^2 = 4 - 4 = 0.}$$

> [!PIEGE]
> $S = 2$ **presque sûrement**, pas nécessairement partout : la variance est nulle, ce qui est cohérent avec Q16-Q17 ($\operatorname{Var}(S) = \sum \operatorname{Var}(V_i) + 2\sum \operatorname{cov}(V_i,V_j) = 0$).

### Q16

> [!INDICATION]
> $E(V_1 V_2)$ : sur quel événement de (2) le produit $V_1 V_2$ vaut-il 1 ? Puis appliquer Q12 et $p_1+p_2+p_3=1$.

> [!INDICATION]
> Pour la variance, utiliser $V_1^2 = V_1$ (variable à valeurs dans $\{0,1\}$).

#### Solution

$E(V_1) = 1 - p_1$ et $E(V_2) = 1 - p_2$ (Q14). Le produit $V_1 V_2$ vaut 1 uniquement sur $\{V_1 = 1, V_2 = 1\} = \{V_1 = 1, V_2 = 1, V_3 = 0\}$, événement de probabilité $p_3$, donc $E(V_1 V_2) = p_3$. Par Q12 :

$$\operatorname{cov}(V_1, V_2) = p_3 - (1-p_1)(1-p_2) = p_3 - 1 + p_1 + p_2 - p_1 p_2 = -p_1 p_2,$$

puisque $p_1 + p_2 + p_3 = 1$. Enfin, $V_1^2 = V_1$ :

$$\operatorname{Var}(V_1) = E(V_1^2) - E(V_1)^2 = (1-p_1) - (1-p_1)^2 = p_1(1-p_1).$$

$$\boxed{\operatorname{cov}(V_1, V_2) = -p_1 p_2, \qquad \operatorname{Var}(V_1) = p_1(1-p_1).}$$

### Q17

> [!INDICATION]
> Même calcul pour $\operatorname{cov}(V_1,V_3)$ et $\operatorname{cov}(V_2,V_3)$ : sur quels événements les produits valent-ils 1 ?

> [!INDICATION]
> Assembler la matrice $K$ (symétrique) avec les variances sur la diagonale.

#### Solution

Par le même calcul : $E(V_1 V_3) = p_2$ (sur $\{V_1 = 1, V_3 = 1\} = \{i = 1, k = 1, j = 0\}$) et $E(V_2 V_3) = p_1$, donc :

$$\operatorname{cov}(V_1, V_3) = p_2 - (1-p_1)(1-p_3) = -p_1 p_3, \qquad \operatorname{cov}(V_2, V_3) = p_1 - (1-p_2)(1-p_3) = -p_2 p_3,$$

et $\operatorname{Var}(V_2) = p_2(1-p_2)$, $\operatorname{Var}(V_3) = p_3(1-p_3)$. En assemblant (les covariances sont symétriques) :

$$\boxed{K = \begin{pmatrix} p_1(1-p_1) & -p_1 p_2 & -p_1 p_3 \\ -p_1 p_2 & p_2(1-p_2) & -p_2 p_3 \\ -p_1 p_3 & -p_2 p_3 & p_3(1-p_3) \end{pmatrix}.}$$

> [!METHODE]
> On reconnaît $K = \operatorname{diag}(p_1,p_2,p_3) - {}^t p\, p$ avec $p = (p_1,p_2,p_3)^T$ : c'est la matrice de covariance d'un vecteur « indicatrice d'une catégorie » parmi trois, ce qui explique le noyau (Q18).

### Q18

> [!INDICATION]
> Calculer $K\begin{pmatrix}1\\1\\1\end{pmatrix}$ : la somme des coefficients de chaque ligne fait intervenir $p_1+p_2+p_3$.

#### Solution

La somme des coefficients de la première ligne de $K$ vaut :

$$p_1(1-p_1) - p_1 p_2 - p_1 p_3 = p_1(1 - p_1 - p_2 - p_3) = 0,$$

et de même pour les lignes 2 et 3 puisque $p_1 + p_2 + p_3 = 1$. Donc :

$$K \begin{pmatrix} 1 \\ 1 \\ 1 \end{pmatrix} = \begin{pmatrix} 0 \\ 0 \\ 0 \end{pmatrix}.$$

$$\boxed{\begin{pmatrix} 1 \\ 1 \\ 1 \end{pmatrix} \text{ est un vecteur propre de } K \text{ associé à la valeur propre } 0.}$$

### Q19

> [!INDICATION]
> Extraire un mineur $2 \times 2$ de $K$ et montrer qu'il est non nul (il vaut $p_1p_2p_3$) : le rang est au moins 2.

> [!INDICATION]
> Q18 donne un vecteur non nul dans le noyau, donc le rang est au plus 2 ; conclure avec le théorème du rang.

#### Solution

Le mineur extrait des lignes et colonnes 1 et 2 vaut :

$$\det\begin{pmatrix} p_1(1-p_1) & -p_1 p_2 \\ -p_1 p_2 & p_2(1-p_2) \end{pmatrix} = p_1 p_2 \big[(1-p_1)(1-p_2) - p_1 p_2\big] = p_1 p_2 (1 - p_1 - p_2) = p_1 p_2 p_3 > 0,$$

car $p_i \in \,]0,1[$ et $p_1 + p_2 + p_3 = 1$. Donc $\operatorname{rg}(K) \geq 2$. Par ailleurs Q18 fournit un vecteur non nul dans $\ker K$, donc $\operatorname{rg}(K) \leq 2$. Par le théorème du rang :

$$\boxed{\operatorname{rg}(K) = 2, \qquad \ker(K) = \operatorname{Vect}\left(\begin{pmatrix} 1 \\ 1 \\ 1 \end{pmatrix}\right) \text{ (dimension 1).}}$$

### Q20

> [!INDICATION]
> Avec $p_2 = p_3 = p$ (donc $p_1 = 1-2p$), tester le vecteur $\begin{pmatrix}0\\1\\-1\end{pmatrix}$ : calculer $KX$.

> [!INDICATION]
> Pour la dimension de l'espace propre, étudier le rang de $K - pI_3$ (ses deux dernières lignes sont identiques) ; distinguer le cas où la première ligne est colinéaire aux autres.

#### Solution

Si $p_2 = p_3 = p$, alors $p_1 = 1 - 2p$ avec $p \in \left]0, \frac{1}{2}\right[$, et d'après Q17 :

$$K = \begin{pmatrix} p_1(1-p_1) & -p_1 p & -p_1 p \\ -p_1 p & p(1-p) & -p^2 \\ -p_1 p & -p^2 & p(1-p) \end{pmatrix}.$$

Pour $X = \begin{pmatrix} 0 \\ 1 \\ -1 \end{pmatrix}$ :

$$KX = \begin{pmatrix} -p_1 p + p_1 p \\ p(1-p) + p^2 \\ -p^2 - p(1-p) \end{pmatrix} = \begin{pmatrix} 0 \\ p \\ -p \end{pmatrix} = p X.$$

Donc $p$ est valeur propre de $K$, et $\begin{pmatrix} 0 \\ 1 \\ -1 \end{pmatrix} \in E_p(K)$.

Dimension de $E_p(K)$ : dans $K - pI_3$, les deux dernières lignes sont égales à $\begin{pmatrix} -p_1 p & -p^2 & -p^2 \end{pmatrix}$ (non nulle), et la première ligne est colinéaire à cette dernière si et seulement si $p_1 = p$, c'est-à-dire $p = \frac{1}{3}$. Donc $\operatorname{rg}(K - pI_3) = 2$ si $p \neq \frac{1}{3}$, et $\operatorname{rg}(K - pI_3) = 1$ si $p = \frac{1}{3}$. Par le théorème du rang :

$$\boxed{p \text{ est valeur propre de } K ;\quad \dim E_p(K) = 1 \text{ si } p \in \left]0,\tfrac{1}{2}\right[ \setminus \left\{\tfrac{1}{3}\right\}, \quad \dim E_p(K) = 2 \text{ si } p = \tfrac{1}{3}.}$$

> [!PIEGE]
> Le cas $p = \frac{1}{3}$ (c'est-à-dire $p_1 = p_2 = p_3$) est dégénéré : l'espace propre associé à $p$ est de dimension 2, pas 1. Ne pas oublier de le signaler.

### Q21

> [!INDICATION]
> Calculer $\operatorname{tr}(K)$ en fonction de $p$ ; comme $K$ est symétrique (diagonalisable), la trace est la somme des valeurs propres avec multiplicité.

> [!INDICATION]
> On connaît déjà deux valeurs propres (0 en Q18, $p$ en Q20) : la troisième s'en déduit. Le polynôme caractéristique est $\det(XI_3 - K) = \prod (X - \lambda_i)$.

#### Solution

La trace de $K$ vaut :

$$\operatorname{tr}(K) = p_1(1-p_1) + 2p(1-p) = 2p(1-2p) + 2p(1-p) = 4p - 6p^2.$$

D'après Q18 et Q20, 0 et $p$ sont valeurs propres de $K$. La matrice $K$ étant symétrique, elle est diagonalisable et la trace est la somme des valeurs propres comptées avec leur multiplicité ; la troisième valeur propre (comptée avec multiplicité) est donc :

$$\lambda = \operatorname{tr}(K) - 0 - p = 3p - 6p^2 = 3p(1-2p).$$

(Si $p = \frac{1}{3}$, on retrouve $\lambda = p$, cohérent avec $\dim E_p(K) = 2$ trouvé en Q20.) Les valeurs propres de $K$ sont donc $0$, $p$ et $3p(1-2p)$, et le polynôme caractéristique $\chi_K(X) = \det(XI_3 - K)$ vaut :

$$\boxed{\chi_K(X) = X\,(X - p)\,\big(X - 3p(1-2p)\big).}$$

**II.2 — Retour au cas général.** $V_1, V_2, V_3$ sont maintenant trois variables aléatoires discrètes quelconques de $V_{d2}$.

### Q22

> [!INDICATION]
> La formule de la covariance (1) est symétrique en ses deux arguments : que vaut $k_{ji}$ ?

> [!INDICATION]
> Invoquer le théorème spectral pour les matrices symétriques réelles.

#### Solution

Par la formule (1) de Q12, $\operatorname{cov}(V_i, V_j) = \operatorname{cov}(V_j, V_i)$, donc $k_{ij} = k_{ji}$ :

$$\boxed{K \text{ est une matrice symétrique réelle.}}$$

D'après le théorème spectral, toute matrice symétrique réelle est diagonalisable dans une base orthonormée de vecteurs propres :

$$\boxed{K \text{ est diagonalisable dans } \mathbb{R}.}$$

### Q23

> [!INDICATION]
> $W = x_1V_1 + x_2V_2 + x_3V_3$ appartient à $V_{d2}$ (Q8) : que vaut $\operatorname{Var}(W)$ a minima ?

> [!INDICATION]
> Développer $\operatorname{Var}(W)$ par bilinéarité de la covariance pour faire apparaître les $x_i x_j \operatorname{cov}(V_i,V_j)$.

#### Solution

Soit $W = x_1 V_1 + x_2 V_2 + x_3 V_3$. D'après Q8, $W \in V_{d2}$, donc $\operatorname{Var}(W) = E(W^2) - E(W)^2$ existe et est $\geq 0$. Par bilinéarité de la covariance :

$$\operatorname{Var}(W) = \sum_{i=1}^{3}\sum_{j=1}^{3} x_i x_j \operatorname{cov}(V_i, V_j).$$

$$
\boxed{\forall (x_1,x_2,x_3) \in \mathbb{R}^3, \quad \sum_{1 \leq i,j \leq 3} x_i x_j \operatorname{cov}(V_i, V_j) \geq 0.}
$$

### Q24

> [!INDICATION]
> Reconnaître dans la double somme de Q23 la forme quadratique ${}^t X K X$ avec $X = (x_1,x_2,x_3)^T$.

> [!INDICATION]
> Pour le signe des valeurs propres : évaluer ${}^t X K X$ sur un vecteur propre non nul.

#### Solution

Pour $X = \begin{pmatrix} x_1 \\ x_2 \\ x_3 \end{pmatrix} \in \mathbb{R}^3$ :

$${}^t X K X = \sum_{i=1}^{3}\sum_{j=1}^{3} x_i k_{ij} x_j = \sum_{1 \leq i,j \leq 3} x_i x_j \operatorname{cov}(V_i, V_j) \geq 0$$

d'après Q23. Donc :

$$\boxed{\forall X \in \mathbb{R}^3, \quad {}^t X K X \geq 0.}$$

Si $\lambda$ est une valeur propre de $K$ et $X \neq 0$ un vecteur propre associé, alors ${}^t X K X = \lambda\, {}^t X X = \lambda \|X\|^2 \geq 0$, avec $\|X\|^2 > 0$, donc $\lambda \geq 0$ :

$$\boxed{\text{Les valeurs propres de } K \text{ sont positives ou nulles.}}$$

> [!METHODE]
> Toute matrice de covariance est **positive** : sa forme quadratique est une variance, donc positive. C'est le calcul de Q23-Q24.

## Problème 2 — Résolution de $(E_\mu)$ sur $]0,1[$

Rappel de cours : une équation différentielle linéaire homogène du premier ordre $z' + a(x) z = 0$ sur un intervalle $I$ a pour solutions $z(x) = C e^{-A(x)}$ où $A$ est une primitive de $a$ sur $I$. Si une équation du second ordre ne comporte pas de terme en $y$ (seulement $y'$ et $y''$), le changement $z = y'$ la réduit à l'ordre 1. Pour les séries entières : une série de rayon $R$ est $C^\infty$ sur $]-R,R[$, on dérive terme à terme, et deux séries entières égales sur un intervalle ouvert ont mêmes coefficients (unicité). Règle de d'Alembert : $R = \lim |a_n/a_{n+1}|$ si la limite existe. Séries de Riemann : $\sum n^{-\alpha}$ converge si et seulement si $\alpha > 1$. Formule de Stirling : $n! \sim \sqrt{2\pi n}\,(n/e)^n$.

Étant donné un réel $\mu$, on considère :

$$(E_\mu) : \quad 16(x^2 - x)y'' + (16x - 8)y' - \mu y = 0,$$

dont on cherche les fonctions solutions $y$ sur $]0,1[$.

### Partie I — Cas $\mu = 0$

On résout $(E_0) : 16(x^2-x)y'' + (16x-8)y' = 0$ sur $]0,1[$.

### Q25

> [!INDICATION]
> Domaine de définition de arcsin ; pour $x \in [0,1]$, où tombe $2x-1$ ? Continuité, puis dérivabilité sur $]0,1[$ seulement.

> [!INDICATION]
> Dériver en chaîne et simplifier $1 - (2x-1)^2$.

#### Solution

Pour $x \in [0,1]$, $2x - 1 \in [-1,1]$, donc $f : x \mapsto \arcsin(2x-1)$ est définie sur $[0,1]$. L'arcsinus étant continue sur $[-1,1]$, $f$ est continue sur $[0,1]$. Pour $x \in \,]0,1[\,$, $2x-1 \in \,]-1,1[$ où arcsin est dérivable, donc $f$ est dérivable sur $]0,1[$ et :

$$f'(x) = \frac{2}{\sqrt{1 - (2x-1)^2}} = \frac{2}{\sqrt{4x - 4x^2}} = \frac{1}{\sqrt{x(1-x)}}.$$

$$\boxed{\forall x \in \,]0,1[,\quad f'(x) = \frac{1}{\sqrt{x(1-x)}}.}$$

### Q26

> [!INDICATION]
> Si $y$ est constante, quelles sont $y'$ et $y''$ ?

#### Solution

Si $y$ est constante sur $]0,1[$, alors $y' = y'' = 0$, donc $16(x^2-x)y'' + (16x-8)y' = 0$ :

$$\boxed{\text{Toute fonction constante sur } ]0,1[ \text{ est solution de } (E_0).}$$

### Q27

> [!INDICATION]
> Factoriser le dénominateur : $16(x^2-x) = 16x(x-1)$, puis décomposer $\frac{2x-1}{2x(x-1)}$ en éléments simples.

#### Solution

Pour $x \in \mathbb{R} \setminus \{0,1\}$, en factorisant le dénominateur $16(x^2-x) = 16x(x-1)$ :

$$\frac{16x - 8}{16(x^2 - x)} = \frac{2x-1}{2x(x-1)}.$$

Or, par décomposition en éléments simples :

$$\frac{1}{2x} + \frac{1}{2(x-1)} = \frac{(x-1) + x}{2x(x-1)} = \frac{2x-1}{2x(x-1)}.$$

$$\boxed{\forall x \in \mathbb{R}\setminus\{0,1\}, \quad \frac{16x-8}{16(x^2-x)} = \frac{1}{2x} + \frac{1}{2(x-1)}.}$$

### Q28

> [!INDICATION]
> Le changement $z = y'$ transforme $(E_0)$, qui ne contient pas $y$, en une équation d'ordre 1 en $z$. Diviser par $16(x^2-x)$ (non nul sur $]0,1[$) et utiliser Q27.

#### Solution

Posons $z = y'$. Alors $(E_0)$ s'écrit :

$$16(x^2 - x)z' + (16x - 8)z = 0.$$

Sur $]0,1[$, $x^2 - x \neq 0$, donc en divisant par $16(x^2-x)$ et en utilisant Q27 :

$$z' + \frac{16x-8}{16(x^2-x)}\, z = 0 \iff z' + \left(\frac{1}{2x} + \frac{1}{2(x-1)}\right) z = 0.$$

$$\boxed{(E_0) \iff (E') :\quad z' + \left(\frac{1}{2x} + \frac{1}{2(x-1)}\right) z = 0, \quad \text{avec } z = y'.}$$

> [!METHODE]
> Dès qu'une équation linéaire du second ordre est sans terme en $y$, poser $z = y'$ : on retombe sur une équation du premier ordre, qu'on sait résoudre.

### Q29

> [!INDICATION]
> $(E')$ est linéaire homogène du premier ordre : trouver une primitive du coefficient $a(x) = \frac{1}{2x} + \frac{1}{2(x-1)}$ sur $]0,1[$.

> [!INDICATION]
> Attention au signe de $x-1$ sur $]0,1[$ : $|x-1| = 1-x$. Les solutions sont les $C e^{-A(x)}$.

#### Solution

$(E')$ est une équation différentielle linéaire homogène du premier ordre sur $]0,1[$ :

$$z' = -\left(\frac{1}{2x} + \frac{1}{2(x-1)}\right) z.$$

Une primitive de $x \mapsto \frac{1}{2x} + \frac{1}{2(x-1)}$ sur $]0,1[$ est $\frac{1}{2}\ln x + \frac{1}{2}\ln(1-x) = \frac{1}{2}\ln\big(x(1-x)\big)$ (car $x - 1 < 0$ sur $]0,1[$, donc $|x-1| = 1-x$). Les solutions sont donc :

$$z(x) = C \exp\left(-\frac{1}{2}\ln(x(1-x))\right) = \frac{C}{\sqrt{x(1-x)}}, \quad C \in \mathbb{R}.$$

D'après Q25, on reconnaît $z = C f'$ avec $f : x \mapsto \arcsin(2x-1)$ :

$$\boxed{\text{Les solutions de } (E') \text{ sur } ]0,1[ \text{ sont les } z : x \mapsto \frac{C}{\sqrt{x(1-x)}} = C f'(x),\ C \in \mathbb{R}.}$$

> [!PIEGE]
> Sur $]0,1[$, $\ln|x-1| = \ln(1-x)$ : écrire directement $\ln(x-1)$ serait une faute de domaine.

### Q30

> [!INDICATION]
> $y$ solution de $(E_0)$ si et seulement si $y' = z$ solution de $(E')$ (Q28) : primitiver $y' = C f'$.

#### Solution

$y$ est solution de $(E_0)$ si et seulement si $y' = z$ est solution de $(E')$ (Q28), c'est-à-dire $y' = C f'$ (Q29), soit en primitivant :

$$\boxed{\text{Les solutions de } (E_0) \text{ sur } ]0,1[ \text{ sont les } y : x \mapsto C\arcsin(2x-1) + D, \quad (C, D) \in \mathbb{R}^2.}$$

### Partie II — Solution série entière, cas $\mu \neq 0$

Soit $y$ la somme d'une série entière de terme général $a_n x^n$, de rayon de convergence $R > 0$ :

$$\forall x \in \,]-R, R[,\quad y(x) = \sum_{n=0}^{+\infty} a_n x^n.$$

### Q31

> [!INDICATION]
> Théorème du cours sur les séries entières : classe de régularité sur l'ouvert de convergence, dérivation terme à terme.

#### Solution

Une série entière est de classe $C^\infty$ sur l'intervalle ouvert de convergence, et ses dérivées s'obtiennent par dérivation terme à terme sans changer le rayon de convergence :

$$\boxed{y \text{ est de classe } C^\infty \text{ sur } \,]-R, R[\,.}$$

### Q32

> [!INDICATION]
> Dériver terme à terme $y$, $y'$, $y''$ (exprimer $y'$ et $y''$ comme séries en $x^n$) ; reporter dans $(E_\mu)$ et regrouper par puissances de $x$.

> [!INDICATION]
> Le coefficient de $x^n$ doit se simplifier en $(16n^2-\mu)a_n - 8(n+1)(2n+1)a_{n+1}$. Conclure par unicité des coefficients d'une série entière nulle.

#### Solution

Par dérivation terme à terme sur $]-R,R[$ :

$$y' = \sum_{n=0}^{+\infty} (n+1) a_{n+1} x^n, \qquad y'' = \sum_{n=0}^{+\infty} (n+2)(n+1) a_{n+2} x^n.$$

En reportant dans $16(x^2-x)y'' + (16x-8)y' - \mu y$ et en regroupant par puissances de $x$, le coefficient de $x^n$ vaut :

$$\big[16n(n-1) + 16n - \mu\big] a_n - \big[16n(n+1) + 8(n+1)\big] a_{n+1} = (16n^2 - \mu) a_n - 8(n+1)(2n+1) a_{n+1}.$$

Donc :

$$16(x^2-x)y'' + (16x-8)y' - \mu y = \sum_{n=0}^{+\infty} \Big[(16n^2-\mu) a_n - 8(n+1)(2n+1) a_{n+1}\Big] x^n.$$

Par unicité des coefficients d'une série entière identiquement nulle sur $]-R,R[$, $y$ vérifie $(E_\mu)$ si et seulement si tous ces coefficients sont nuls, c'est-à-dire si et seulement si :

$$\boxed{\sum_{n=0}^{+\infty} (16n^2-\mu) a_n x^n - 8\sum_{n=0}^{+\infty}(n+1)(2n+1)a_{n+1} x^n = 0 \iff \forall n \in \mathbb{N},\ (16n^2-\mu)a_n = 8(n+1)(2n+1)a_{n+1}.}$$

### Q33

> [!INDICATION]
> Itérer la relation de récurrence de Q32 : $a_n$ est un produit de rapports, au-dessus $a_0 \prod (16k^2-\mu)$, au-dessous $8^n n! \prod (2k+1)$.

> [!INDICATION]
> Simplifier le produit des impairs : $1 \cdot 3 \cdots (2n-1) = \frac{(2n)!}{2^n n!}$ ; conclure que le dénominateur vaut $4^n (2n)!$.

#### Solution

Par récurrence immédiate à partir de la relation de récurrence de Q32, pour $n \geq 1$ :

$$a_n = a_0 \prod_{k=0}^{n-1} \frac{16k^2 - \mu}{8(k+1)(2k+1)} = \frac{a_0 \prod_{k=0}^{n-1}(16k^2-\mu)}{8^n\, n!\, \prod_{k=0}^{n-1}(2k+1)}.$$

Or $\prod_{k=0}^{n-1}(2k+1) = 1 \cdot 3 \cdot 5 \cdots (2n-1) = \frac{(2n)!}{2^n n!}$, donc le dénominateur vaut $8^n n! \cdot \frac{(2n)!}{2^n n!} = 4^n (2n)!$ :

$$\boxed{\forall n \in \mathbb{N}^*, \quad a_n = \frac{\prod_{k=0}^{n-1}(16k^2 - \mu)}{4^n (2n)!}\, a_0.}$$

> [!PIEGE]
> Ne pas confondre $\prod_{k=0}^{n-1}(2k+1) = 1\cdot3\cdots(2n-1)$ avec $(2n-1)!$ : il manque les facteurs pairs, d'où le facteur $2^n n!$ dans $\frac{(2n)!}{2^n n!}$.

### Q34

> [!INDICATION]
> Si $a_0 = 0$, que donne la relation de récurrence de Q32, rang par rang ?

#### Solution

Si $a_0 = 0$, la relation de récurrence donne $a_1 = 0$, puis $a_2 = 0$, etc. : tous les coefficients $a_n$ sont nuls. Donc :

$$\boxed{y = 0 \text{ (fonction nulle), de rayon de convergence } R = +\infty.}$$

### Q35

> [!INDICATION]
> Avec $\mu = 16p^2$, le facteur $16k^2 - \mu = 16(k^2-p^2)$ s'annule pour une seule valeur de $k$ : laquelle ?

> [!INDICATION]
> Dans la formule de Q33, le produit au numérateur contient ce facteur nul à partir d'un certain rang : la série est tronquée, c'est un polynôme.

#### Solution

Si $a_0 \neq 0$ et $\mu = 16p^2$ avec $p \in \mathbb{N}$, le facteur $16k^2 - \mu = 16(k^2 - p^2)$ s'annule exactement pour $k = p$. Pour $n \geq p+1$, le produit $\prod_{k=0}^{n-1}(16k^2-\mu)$ contient ce facteur nul, donc $a_n = 0$ pour tout $n \geq p+1$. Pour $0 \leq n \leq p$, tous les facteurs (indices $k \leq p-1$) sont non nuls, donc $a_n \neq 0$ :

$$\boxed{y \text{ est une fonction polynomiale, de degré exactement } p \ (a_p \neq 0 \text{ et } a_n = 0 \text{ pour } n > p).}$$

### Q36

> [!INDICATION]
> Si $\mu \neq 16p^2$ pour tout entier, aucun facteur ne s'annule : tous les $a_n$ sont non nuls (si $a_0 \neq 0$). Appliquer la règle de d'Alembert à $\left|\frac{a_{n+1}}{a_n}\right|$.

#### Solution

Si $a_0 \neq 0$ et $\mu \neq 16p^2$ pour tout entier $p$, alors $16k^2 - \mu \neq 0$ pour tout $k \in \mathbb{N}$, donc $a_n \neq 0$ pour tout $n$. D'après Q33 :

$$\left|\frac{a_{n+1}}{a_n}\right| = \frac{|16n^2 - \mu|}{8(n+1)(2n+1)} \xrightarrow[n \to +\infty]{} \frac{16n^2}{16n^2} = 1.$$

Par la règle de d'Alembert pour les séries entières, le rayon de convergence est :

$$\boxed{R = \lim_{n \to +\infty} \left|\frac{a_n}{a_{n+1}}\right| = 1.}$$

### Partie III — Étude d'une solution particulière ($\mu = 1$, $a_0 = 1$)

On se place dans le cas $a_0 = 1$ et $\mu = 1$. Soit $\varphi$ la fonction définie sur $]-R, R[$ par :

$$\varphi(x) = \sum_{n=0}^{+\infty} a_n x^n,$$

où $(a_n)_{n \in \mathbb{N}}$ est la suite définie à Q33 et $R = 1$ est le rayon obtenu à Q36.

### Q37

> [!INDICATION]
> Avec $\mu = 1$, factoriser $16k^2 - 1$ ; appliquer Q33 avec $a_0 = 1$.

#### Solution

Avec $\mu = 1$ et $a_0 = 1$ : $16k^2 - 1 = (4k-1)(4k+1)$, donc par Q33 :

$$\boxed{\forall n \in \mathbb{N}^*, \quad a_n = \frac{\prod_{k=0}^{n-1}(4k-1)(4k+1)}{4^n (2n)!}.}$$

### Q38

> [!INDICATION]
> Dans $(4n)!$, séparer les facteurs pairs ($2, 4, \ldots, 4n$) des facteurs impairs ($1, 3, \ldots, 4n-1$).

> [!INDICATION]
> Relier le produit des impairs au produit des $(4k-1)(4k+1)$ : compter le signe (le facteur $k=0$ vaut $-1$).

#### Solution

Séparons facteurs pairs et impairs dans $(4n)!$ :

$$(4n)! = \big(2 \cdot 4 \cdots 4n\big) \times \big(1 \cdot 3 \cdots (4n-1)\big) = 2^{2n}(2n)! \times \prod_{j=1}^{2n}(2j-1).$$

Or :

$$\prod_{k=0}^{n-1}(4k-1)(4k+1) = (-1)\cdot 1 \cdot 3 \cdot 5 \cdots (4n-3) = -\prod_{j=1}^{2n-1}(2j-1),$$

d'où $(4n-1)\prod_{k=0}^{n-1}(4k-1)(4k+1) = -\prod_{j=1}^{2n}(2j-1)$. En conclusion :

$$\boxed{\forall n \in \mathbb{N}, \quad (4n)! = -2^{2n}(2n)!\,(4n-1)\prod_{k=0}^{n-1}(4k-1)(4k+1).}$$

> [!METHODE]
> Pour manipuler des factorielles de multiples de 4, séparer systématiquement facteurs pairs et impairs : les pairs donnent $2^{2n}(2n)!$, les impairs se réorganisent par congruence modulo 4.

### Q39

> [!INDICATION]
> Injecter la formule de Q38 dans celle de Q37 pour éliminer le produit.

> [!INDICATION]
> Simplifier les puissances de 2 : $2^{2n} \times 4^n = 2^{4n} = 4^{2n}$.

#### Solution

En combinant Q37 et Q38, pour $n \geq 1$ :

$$a_n = \frac{\prod_{k=0}^{n-1}(4k-1)(4k+1)}{4^n(2n)!} = \frac{-(4n)!}{2^{2n}(2n)!(4n-1) \cdot 4^n (2n)!} = \frac{-(4n)!}{2^{4n} ((2n)!)^2 (4n-1)}.$$

Comme $2^{4n} = 4^{2n}$ :

$$\boxed{\forall n \in \mathbb{N}^*, \quad a_n = -\frac{(4n)!}{4^{2n}\, ((2n)!)^2\, (4n-1)}.}$$

### Q40

> [!INDICATION]
> Appliquer Stirling à $(4n)!$ et à $((2n)!)^2$ (appliquer Stirling à $2n$, puis élever au carré).

> [!INDICATION]
> Simplifier les puissances de 4, de $n$ et de $e^{-n}$ au numérateur et au dénominateur ; il reste un équivalent en $n^{-3/2}$.

#### Solution

Par la formule de Stirling $n! \sim \sqrt{2\pi n}\left(\frac{n}{e}\right)^n$ :

$$(4n)! \sim \sqrt{8\pi n}\left(\frac{4n}{e}\right)^{4n}, \qquad ((2n)!)^2 \sim 4\pi n \left(\frac{2n}{e}\right)^{4n}.$$

Donc, d'après Q39 :

$$a_n \sim -\frac{\sqrt{8\pi n}\, 4^{4n} n^{4n} e^{-4n}}{4^{2n} \cdot 4\pi n \cdot 4^{2n} n^{4n} e^{-4n} \cdot 4n} = -\frac{\sqrt{8\pi n}}{16 \pi n^2} = -\frac{2\sqrt{2\pi n}}{16\pi n^2}.$$

$$\boxed{a_n \sim -\frac{1}{4\sqrt{2\pi}\, n^{3/2}}.}$$

> [!PIEGE]
> Ne pas oublier le facteur $(4n-1) \sim 4n$ au dénominateur, et bien élever au carré tout l'équivalent de $(2n)!$ (y compris $\sqrt{4\pi n}$).

### Q41

> [!INDICATION]
> Le rayon est celui de Q36 appliquée à $\mu = 1$ : pourquoi $\mu = 1$ n'est-il de la forme $16p^2$ pour aucun entier $p$ ?

> [!INDICATION]
> Aux bornes $x = \pm 1$, le terme général vaut $|a_n| \sim \frac{C}{n^{3/2}}$ (Q40) : conclure avec les séries de Riemann.

#### Solution

D'après Q36 appliquée à $\mu = 1$ (qui n'est égal à $16p^2$ pour aucun entier $p$), le rayon de convergence de $\varphi$ est $R = 1$. Aux bornes $x = \pm 1$ :

$$|a_n x^n| = |a_n| \sim \frac{1}{4\sqrt{2\pi}\, n^{3/2}},$$

et la série $\sum \frac{1}{n^{3/2}}$ converge (série de Riemann d'exposant $\frac{3}{2} > 1$). Donc :

$$\boxed{R = 1, \text{ et la série converge absolument en } x = 1 \text{ et } x = -1 \text{ ; l'intervalle de convergence est } [-1, 1].}$$

### Q42

> [!INDICATION]
> $\varphi$ est définie sur $]-1,1[$, donc sur $]0,1[$ ; elle vérifie $(E_1)$ d'après Q32. Reste à justifier qu'elle est non nulle.

#### Solution

$\varphi$ est définie sur $]-1, 1[ \supset \,]0,1[$ et $\varphi(0) = a_0 = 1$, donc $\varphi$ n'est pas la fonction nulle. D'après Q32 (Partie II, avec $\mu = 1$), $\varphi$ vérifie $(E_1)$ sur $]-1, 1[$, donc a fortiori sur $]0,1[$. Ainsi :

$$\boxed{f = \varphi|_{]0,1[} \text{ est une solution non nulle de } (E_1) \text{ sur } ]0,1[.}$$

## Bilan

- **Problème 1** : loi de Bernoulli (Q1-Q2) ; l'indépendance de $X$ et $Y$ se caractérise par $r_{ij} = p_i q_j$ (Q3) ; $E(X^2) = \sum p_i x_i^2$ et la double somme $\sum r_{ij} x_i^2$ s'obtient par $\sigma$-additivité de la partition $[X = x_i] = \bigcup_j ([X=x_i]\cap[Y=y_j])$ puis Tonelli, les termes étant positifs (Q4-Q5). L'inégalité $|xy| \leq \frac{x^2+y^2}{2}$ (Q6), appliquée avec le résultat admis de domination, contrôle $E(XY)$ (Q7), assure la stabilité de $V_{d2}$ par somme via $(a+b)^2 \leq 2(a^2+b^2)$ (Q8) et, avec la loi certaine $Z = 1$, donne l'existence de $E(X)$ et $E(X) \leq \frac{1}{2}(1+E(X^2))$ (Q11) ; la covariance se linéarise en $E(XY) - E(X)E(Y)$ (Q12-Q13). Matrice de covariance : dans l'exemple, $K = \operatorname{diag}(p_1,p_2,p_3) - {}^t p\,p$ (Q17), $(1,1,1)^T$ engendre le noyau (Q18), le rang vaut 2 grâce au mineur $p_1p_2p_3 > 0$ (Q19) ; si $p_2 = p_3 = p$, les valeurs propres sont $0$, $p$ et $3p(1-2p)$ (Q20-Q21), avec le cas dégénéré $p = \frac{1}{3}$ où l'espace propre de $p$ est de dimension 2. Dans le cas général, $K$ est symétrique donc diagonalisable (Q22), et ${}^t X K X = \operatorname{Var}(W) \geq 0$ (Q23-Q24) : ses valeurs propres sont positives ou nulles.
- **Problème 2** : pour $\mu = 0$, le changement $z = y'$ réduit $(E_0)$ à une équation linéaire d'ordre 1 ; la décomposition $\frac{16x-8}{16(x^2-x)} = \frac{1}{2x} + \frac{1}{2(x-1)}$ (Q27) donne $z = \frac{C}{\sqrt{x(1-x)}} = C f'$ avec $f = \arcsin(2x-1)$ (Q25, Q29), d'où les solutions $C\arcsin(2x-1) + D$ (Q30). Pour $\mu \neq 0$, la série entière donne la relation $(16n^2-\mu)a_n = 8(n+1)(2n+1)a_{n+1}$ (Q32) et la formule close $a_n = \frac{\prod_{k=0}^{n-1}(16k^2-\mu)}{4^n(2n)!}a_0$ (Q33) ; $\mu = 16p^2$ donne un polynôme de degré $p$ (Q35), sinon $R = 1$ par d'Alembert (Q36). Pour $\mu = 1$ : $a_n = -\frac{(4n)!}{4^{2n}((2n)!)^2(4n-1)}$ (Q37-Q39), équivalent de Stirling $a_n \sim -\frac{1}{4\sqrt{2\pi}\,n^{3/2}}$ (Q40), convergence absolue en $\pm 1$ (Q41), d'où une solution non nulle de $(E_1)$ sur $]0,1[$ (Q42).

Méthodes à retenir : réduction de l'ordre $z = y'$ pour une équation linéaire du second ordre sans terme en $y$ ; décomposition en éléments simples pour primitiver $\frac{16x-8}{16(x^2-x)}$ ; inégalité $(|x|-|y|)^2 \geq 0$ et $(a+b)^2 \leq 2(a^2+b^2)$ ; Tonelli pour les séries doubles à termes positifs ; un mineur non nul minore le rang, théorème du rang ; trace = somme des valeurs propres ; forme quadratique ${}^t X K X = \operatorname{Var}(W) \geq 0$ pour la positivité d'une matrice de covariance ; unicité des coefficients d'une série entière ; règle de d'Alembert pour le rayon ; séparation facteurs pairs/impairs dans une factorielle ; Stirling pour les équivalents.

Prérequis à revoir si besoin : loi de Bernoulli, indépendance, espérance d'une variable discrète, variance et covariance, $\sigma$-additivité ; matrices symétriques, théorème spectral, rang, mineurs, trace, formes quadratiques ; équations différentielles linéaires (ordre 1, réduction de l'ordre) ; primitives usuelles dont $\ln$ ; séries entières (dérivation terme à terme, unicité des coefficients, d'Alembert) ; séries de Riemann ; formule de Stirling.

Questions classiques transposables à d'autres sujets : montrer qu'un ensemble de variables aléatoires de carré intégrable est un espace vectoriel (Q8) ; positivité d'une matrice de covariance (Q22-Q24) ; résoudre $a(x)y'' + b(x)y' = 0$ par $z = y'$ (Q28-Q30) ; trouver les solutions séries entières d'une équation différentielle linéaire et discuter selon le paramètre (Q32-Q36).

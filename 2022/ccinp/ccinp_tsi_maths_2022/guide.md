# CCINP TSI — Maths 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/7856f523aa031ad971089e6a8a1b1e97ddeb7877#diff-2dddb1701891c6a7a2cb1db6edf69c3ae76dc4fbcbae4753a4ad666819288715) |

## Présentation du sujet

Épreuve spécifique de mathématiques de la filière TSI, durée 4 heures, calculatrices interdites. Le sujet comporte **deux problèmes indépendants**, pour **60 questions** au total (Q1 à Q60). Chaque problème est constitué de parties indépendantes : on peut donc perdre une partie sans compromettre la suite.

- **Problème 1 (Q1 à Q20)** — Algèbre polynomiale. On étudie l'opérateur de différences finies $\Phi : P(X) \mapsto P(X+1) - P(X)$ sur $\mathbb{R}_n[X]$ : linéarité, degré, noyau, image (Partie I), puis la base des polynômes « coefficients binomiaux » $H_i(X) = \frac{X(X-1)\cdots(X-i+1)}{i!}$ et la décomposition de tout polynôme dans cette base (Partie II), qui sert à calculer les sommes $\sum k$, $\sum k^2$, $\sum k^3$ et à écrire une fonction Python.
- **Problème 2 (Q21 à Q60)** — Géométrie dans $\mathbb{R}^3$ puis trajectoires orthogonales. Partie I : calculs dans le plan $(S) : x+y+z=0$ (appartenance, base, produit vectoriel, produit mixte, vecteur normal, projeté orthogonal, distance). Partie II : changement de base orthonormée directe $\tilde B$ rendant l'équation de $(S)$ simplement $z=0$, matrice de la projection orthogonale, diagonalisabilité. Partie III : trajectoires orthogonales des droites $y=\lambda x$ du plan $z=0$ (on trouve des cercles). Partie IV : trajectoires orthogonales des hyperboles équilatères $x^2-y^2+\lambda y=1$ (étude d'une courbe paramétrée, puis équation différentielle et changement de variable $z=y^2$).

Notions du programme mobilisées : formule du binôme de Newton ; endomorphismes en dimension finie (noyau, image, théorème du rang) ; familles libres/échelonnées de polynômes ; produits scalaire, vectoriel, mixte ; changement de base, matrices orthogonales, projection orthogonale, théorème spectral ; équations différentielles du premier ordre (linéaires, à variables séparées implicites) ; étude de courbes paramétrées (domaine, symétries, variations, tangentes, asymptotes).

Questions abordables à ne pas laisser passer : Q1, Q3, Q4, Q5, Q9, Q11, Q16, Q18, Q21, Q22, Q25, Q28, Q31 à Q38, Q42, Q43, Q45, Q52, Q54. Questions plus techniques : Q6-Q8 (degré, noyau, image), Q12-Q15 (relation $\Phi(H_i)=H_{i-1}$ et décomposition), Q17/Q19 (sommes télescopiques), Q26-Q27, Q29-Q30 (produit mixte, projeté, distance), Q39-Q41 (changement de base, projection), Q49-Q53 (étude de la courbe paramétrée), Q55-Q60 (équations différentielles). Gestion du temps : compter environ 2 heures par problème, et traiter les questions dans l'ordre en sautant celles qui bloquent.

## Problème 1 — Application sur $\mathbb{R}_n[X]$ : $\Phi(P)(X) = P(X+1) - P(X)$

Rappel de cours : $\mathbb{R}_n[X]$ est l'espace vectoriel des polynômes à coefficients réels de degré $\leq n$, de dimension $n+1$ ; la formule du binôme de Newton s'applique aussi aux polynômes. Un endomorphisme est une application linéaire d'un espace vectoriel dans lui-même.

### Partie I — Préliminaires

### Q1

> [!INDICATION]
> C'est la formule du binôme de Newton qu'il faut écrire : avec quels exposants et quels coefficients binomiaux ?

> [!INDICATION]
> La démontrer par récurrence sur $k$ en utilisant la relation de Pascal.

#### Solution

Formule du binôme de Newton : pour tous réels $a, b$ et tout entier naturel $k$ :

$$\boxed{(a+b)^k = \sum_{i=0}^{k} \binom{k}{i} a^{k-i}\, b^{i}.}$$

Elle se démontre par récurrence sur $k$ à l'aide de la relation de Pascal $\binom{k+1}{i} = \binom{k}{i-1} + \binom{k}{i}$.

### Q2

> [!INDICATION]
> Dans la formule de Q1, lequel des deux termes $a$ et $b$ faut-il choisir égal à $X$ pour obtenir directement la puissance $X^i$ ?

#### Solution

La démonstration de Q1 par récurrence reste valable pour les polynômes, dont la multiplication est commutative. Avec $a = 1$ et $b = X$, on obtient

$$(X+1)^k = \sum_{i=0}^{k} \binom{k}{i} X^{i}\, 1^{k-i}.$$

Comme $1^{k-i} = 1$ :

$$\boxed{(X+1)^k = \sum_{i=0}^{k} \binom{k}{i} X^{i}.}$$

> [!METHODE]
> Pour développer $P(X+1)$, appliquer le binôme de Newton à chaque puissance de $X+1$.

### Q3

> [!INDICATION]
> Appliquer la définition $\Phi(P)(X) = P(X+1) - P(X)$ à chaque polynôme, en développant $(X+1)^2$ et $(X+1)^3$.

#### Solution

La formule $\Phi(P)(X) = P(X+1) - P(X)$ a un sens pour tout $P \in \mathbb{R}[X]$. On l'utilise aussi lorsque le degré des polynômes de l'exemple dépasse $n$. On obtient

$$\Phi(P_0)(X) = 1 - 1 = 0,$$

$$\Phi(P_1)(X) = (X+1) - X = 1,$$

$$\Phi(P_2)(X) = (X+1)^2 - X^2 = 2X + 1,$$

$$\Phi(P_3)(X) = (X+1)^3 - X^3 = 3X^2 + 3X + 1.$$

### Q4

> [!INDICATION]
> $\Phi^2(P_2) = \Phi(\Phi(P_2))$ : utiliser le résultat de Q3 pour $\Phi(P_2)$, puis appliquer $\Phi$ encore une fois.

#### Solution

D'après Q3, $\Phi(P_2)(X) = 2X+1$, donc :

$$\Phi^2(P_2)(X) = \Phi(2X+1)(X) = \big[2(X+1)+1\big] - (2X+1) = 2,$$

puis :

$$\Phi^3(P_2)(X) = \Phi(2)(X) = 2 - 2 = 0.$$

$$\boxed{\Phi^2(P_2)(X) = 2 \quad\text{et}\quad \Phi^3(P_2)(X) = 0.}$$

> [!PIEGE]
> $\Phi^2$ désigne la composée $\Phi \circ \Phi$, pas le carré au sens usuel ; ici $\Phi^2(P_2) = 2$ (constante), pas $(2X+1)^2$.

### Q5

> [!INDICATION]
> Deux choses à vérifier pour un endomorphisme : la linéarité (deux égalités à écrire) et la stabilité dans $\mathbb{R}_n[X]$.

> [!INDICATION]
> Pour la stabilité : que vaut le degré de $P(X+1)$ si $\deg P \leq n$ ?

#### Solution

**Linéarité** : pour $P, Q \in \mathbb{R}_n[X]$ et $\lambda \in \mathbb{R}$,

$$\Phi(P+Q)(X) = P(X+1)+Q(X+1) - P(X) - Q(X) = \Phi(P)(X) + \Phi(Q)(X),$$

$$\Phi(\lambda P)(X) = \lambda P(X+1) - \lambda P(X) = \lambda \Phi(P)(X).$$

**Stabilité.** D'après Q2, si $P$ est non nul, $P(X+1)$ a le même terme dominant que $P(X)$.

Ainsi, pour tout $P \in \mathbb{R}_n[X]$, y compris le polynôme nul, $P(X+1)$ appartient à $\mathbb{R}_n[X]$. Il en va donc de même de la différence $\Phi(P)$.

$\Phi$ est donc un endomorphisme de $\mathbb{R}_n[X]$.

### Q6

> [!INDICATION]
> Isoler le coefficient dominant $a_k$ de $P$ et utiliser Q2 pour développer $(X+1)^k - X^k$. Quel est son degré, son coefficient dominant ?

> [!INDICATION]
> Montrer que le reste $R(X+1) - R(X)$ est de degré strictement inférieur à $k-1$, puis conclure.

#### Solution

Soit $P$ non constant de degré $k \geq 1$, de coefficient dominant $a_k \neq 0$. Écrivons $P(X) = a_k X^k + R(X)$ avec $\deg R \leq k-1$. Alors :

$$\Phi(P)(X) = a_k\big[(X+1)^k - X^k\big] + \big[R(X+1) - R(X)\big].$$

D'après Q2, $(X+1)^k - X^k = \sum_{i=0}^{k-1} \binom{k}{i} X^i$ est de degré $k-1$, de coefficient dominant $\binom{k}{k-1} = k$.

Le terme $a_k[(X+1)^k - X^k]$ est donc de degré $k-1$ et de coefficient dominant $k a_k \neq 0$ (car $k \geq 1$ et $a_k \neq 0$).

D'après Q2, $R(X+1)$ et $R(X)$ ont le même coefficient de $X^{k-1}$. Leur différence est donc de degré au plus $k-2$ et elle est nulle si $k=1$.

Ainsi :

$$\boxed{\deg \Phi(P) = k-1.}$$

> [!METHODE]
> « Différence finie » : $\Phi$ abaisse le degré de tout polynôme non constant d'exactement 1 (comme la dérivation). C'est la clé de Q6, Q7 et Q8.

### Q7

> [!INDICATION]
> Si $P \in \ker\Phi$, que vaut $\Phi(P)$ ? Utiliser Q6 par l'absurde : que se passe-t-il si $P$ est non constant ?

#### Solution

Soit $P \in \ker \Phi$ : $\Phi(P) = 0$, c'est-à-dire $P(X+1) = P(X)$ pour tout $X$. Si $P$ était non constant, de degré $k \geq 1$, Q6 donnerait $\deg \Phi(P) = k-1 \geq 0$, donc $\Phi(P) \neq 0$, contradiction. Donc $P$ est constant.

Réciproquement, toute constante $c$ vérifie $\Phi(c) = c - c = 0$.

$$\boxed{\ker \Phi = \mathbb{R}_0[X] = \mathrm{Vect}(1).}$$

### Q8

> [!INDICATION]
> Montrer d'abord l'inclusion $\mathrm{Im}\,\Phi \subset \mathbb{R}_{n-1}[X]$ grâce à Q6, puis conclure par le théorème du rang et Q7.

#### Solution

D'après Q6, l'image d'un polynôme non constant de degré $k \leq n$ est de degré $k-1 \leq n-1$, et l'image d'une constante est nulle : dans tous les cas $\Phi(P) \in \mathbb{R}_{n-1}[X]$. Donc $\mathrm{Im}\,\Phi \subset \mathbb{R}_{n-1}[X]$.

Par le théorème du rang :

$$\dim \mathrm{Im}\,\Phi = \dim \mathbb{R}_n[X] - \dim \ker \Phi = (n+1) - 1 = n = \dim \mathbb{R}_{n-1}[X].$$

L'inclusion et l'égalité des dimensions donnent :

$$\boxed{\mathrm{Im}\,\Phi = \mathbb{R}_{n-1}[X].}$$

### Q9

> [!INDICATION]
> Si $\Phi(Q) = P$, écrire $P(i) = Q(i+1) - Q(i)$ et sommer de $i=0$ à $n$ : que reste-t-il ?

#### Solution

Si $\Phi(Q) = P$, alors $Q(X+1) - Q(X) = P(X)$ pour tout $X$. En sommant pour $i = 0, \dots, n$, la somme télescope :

$$\sum_{i=0}^{n} P(i) = \sum_{i=0}^{n} \big[Q(i+1) - Q(i)\big] = Q(n+1) - Q(0).$$

$$\boxed{\sum_{i=0}^{n} P(i) = Q(n+1) - Q(0).}$$

> [!METHODE]
> Somme télescopique : $\Phi(Q) = P$ signifie que $P$ est la « dérivée discrète » de $Q$, et la somme de $P$ sur les entiers redonne $Q$ aux bornes. C'est le calcul de Q17 et Q19.

### Partie II — Une famille de polynômes

Rappel de cours : une famille de polynômes non nuls dont les degrés sont tous distincts est libre (famille échelonnée) ; dans un espace de dimension $n+1$, une famille libre à $n+1$ éléments est une base.

### Q10

> [!INDICATION]
> Quel est le degré de $H_i$ pour $i \geq 1$ ? Le produit de combien de facteurs de degré 1, et quel coefficient dominant après division par $i!$ ?

> [!INDICATION]
> Conclure : degrés distincts $0, 1, \dots, n$, cardinal $n+1$ = dimension de $\mathbb{R}_n[X]$.

#### Solution

Pour $i \geq 1$, $H_i(X) = \frac{1}{i!}\prod_{k=0}^{i-1}(X-k)$ est un produit de $i$ facteurs de degré 1, donc $\deg H_i = i$ (le coefficient dominant est $\frac{1}{i!} \neq 0$). De plus $H_0 = 1$ est de degré 0.

La famille $(H_i)_{0 \leq i \leq n}$ est donc **échelonnée en degrés** : ses degrés $0, 1, \dots, n$ sont tous distincts. Elle est libre, et son cardinal $n+1$ est égal à $\dim \mathbb{R}_n[X] = n+1$ :

$$\boxed{(H_i)_{0 \leq i \leq n} \text{ est une base de } \mathbb{R}_n[X].}$$

### Q11

> [!INDICATION]
> Évaluer le produit définissant $H_i$ en $X = 0$ : quel facteur s'annule ?

#### Solution

Pour $i \in \{1,\dots,n\}$, le produit définissant $H_i$ contient le facteur $X$ (obtenu pour $k=0$) :

$$H_i(0) = \frac{1}{i!} \times 0 \times (-1) \times \cdots \times (-i+1) = 0.$$

$$\boxed{\forall i \in \{1,\dots,n\},\quad H_i(0) = 0.}$$

### Q12

> [!INDICATION]
> Calculer $H_i(X+1)$ : le produit $\prod_{k=0}^{i-1}(X+1-k)$ partage presque tous ses facteurs avec $\prod_{k=0}^{i-1}(X-k)$. Les mettre en facteur.

> [!INDICATION]
> Quels facteurs restent ? Leur différence vaut $i$ ; conclure avec la définition de $H_{i-1}$.

#### Solution

Pour $i \in \{1,\dots,n\}$, on utilise les identités suivantes, où le produit vide vaut $1$ lorsque $i=1$.

$$H_i(X+1) = \frac{1}{i!} \prod_{k=0}^{i-1} (X+1-k) = \frac{1}{i!} (X+1) \prod_{j=0}^{i-2} (X-j),$$

$$H_i(X) = \frac{1}{i!} X \prod_{j=1}^{i-1} (X-j) = \frac{1}{i!} (X-i+1) \prod_{j=0}^{i-2} (X-j).$$

Par différence :

$$\Phi(H_i)(X) = \frac{1}{i!} \big[(X+1) - (X-i+1)\big] \prod_{j=0}^{i-2} (X-j) = \frac{i}{i!} \prod_{j=0}^{i-2} (X-j).$$

$$\boxed{\Phi(H_i)(X) = H_{i-1}(X).}$$

> [!METHODE]
> $H_i(X) = \binom{X}{i}$ (coefficient binomial « polynomial ») vérifie la même relation de récurrence que les coefficients binomiaux : $\Phi$ joue le rôle de la « différence » $\binom{X+1}{i} - \binom{X}{i} = \binom{X}{i-1}$.

### Q13

> [!INDICATION]
> Itérer la relation de Q12 : $\Phi^i(H_i) = \Phi^{i-1}(H_{i-1})$, et faire une récurrence jusqu'au cas $i=1$.

#### Solution

Par récurrence sur $i$, en utilisant Q12 : $\Phi^i(H_i) = \Phi^{i-1}\big(\Phi(H_i)\big) = \Phi^{i-1}(H_{i-1})$, et ainsi de suite jusqu'à $\Phi(H_1) = H_0 = 1$. Pour $i = 1$ : $\Phi(H_1)(X) = \Phi(X) = 1$.

$$\boxed{\forall i \in \{1,\dots,n\},\quad \Phi^i(H_i) = 1.}$$

### Q14

> [!INDICATION]
> $P(0) = a_0$ se lit directement avec Q11. Pour $a_l$ : appliquer $\Phi^l$ à la décomposition de $P$, puis évaluer en 0.

> [!INDICATION]
> Quels termes $\Phi^l(H_k)$ survivent en $0$ ? Penser à Q11, Q12 et Q13 selon que $k < l$, $k = l$ ou $k > l$.

#### Solution

On convient que $\Phi^0$ est l'identité. Soit $P = \sum_{k=0}^{n} a_k H_k$. D'après Q11, $H_k(0) = 0$ pour $k \geq 1$ et $H_0(0) = 1$, donc :

$$P(0) = \sum_{k=0}^{n} a_k H_k(0) = a_0.$$

Soit $l \in \{1,\dots,n\}$. Appliquons $\Phi^l$ des deux côtés de $P = \sum a_k H_k$ (linéarité, Q5) :

$$\Phi^l(P) = \sum_{k=0}^{n} a_k \Phi^l(H_k).$$

- Si $k < l$ : $\Phi^l(H_k) = \Phi^{l-k}\big(\Phi^k(H_k)\big)$. Pour $k \geq 1$, Q13 donne $\Phi^k(H_k) = 1$, donc $\Phi^l(H_k) = \Phi^{l-k}(1) = 0$ car $l-k \geq 1$. Pour $k = 0$ : $\Phi^l(H_0) = \Phi^l(1) = 0$.
- Si $k = l$ : $\Phi^l(H_l) = 1$ (Q13).
- Si $k > l$ : Q12 itérée donne $\Phi^l(H_k) = H_{k-l}$, et $H_{k-l}(0) = 0$ d'après Q11 car $k-l \geq 1$.

En évaluant en 0 :

$$\Phi^l(P)(0) = a_l \times 1 = a_l.$$

$$\boxed{P(0) = a_0 \quad\text{et}\quad \forall l \in \{1,\dots,n\},\; a_l = \Phi^l(P)(0).}$$

> [!PIEGE]
> Ne pas oublier le cas $k > l$ : $\Phi^l(H_k) = H_{k-l}$ ne vaut pas 0, mais elle s'annule en 0 (Q11). C'est l'évaluation en 0 qui tue le terme.

### Q15

> [!INDICATION]
> Q14 donne chaque coefficient $a_k$ de la décomposition de $P$ dans la base $(H_k)$ : réécrire $P$ avec ces coefficients.

#### Solution

D'après Q14, pour tout $k \in \{0,\dots,n\}$ (le cas $k=0$ étant $a_0 = P(0) = \Phi^0(P)(0)$) :

$$a_k = \Phi^k(P)(0).$$

En reportant dans $P = \sum_{k=0}^{n} a_k H_k$ :

$$\boxed{P(X) = \sum_{k=0}^{n} \Phi^k(P)(0)\, H_k(X).}$$

L'écriture est **unique** car $(H_k)_{0 \leq k \leq n}$ est une base de $\mathbb{R}_n[X]$ (Q10).

### Q16

> [!INDICATION]
> Quel est l'unique facteur du produit qui définit $H_1$ ?

#### Solution

$H_1(X) = \frac{X}{1!} = X$, donc :

$$0 \times H_0(X) + 1 \times H_1(X) = X.$$

$$\boxed{X = 0 \times H_0(X) + 1 \times H_1(X).}$$

### Q17

> [!INDICATION]
> On veut $\sum_{k=0}^n k = \sum P(i)$ avec $P = X$. Il faut un $Q$ tel que $\Phi(Q) = X$ : lequel, d'après Q12 et Q16 ?

> [!INDICATION]
> Appliquer la formule de Q9 à ce couple $(P,Q)$, puis calculer $Q(n+1)$ et $Q(0)$.

#### Solution

Pour les sommes des Q17 à Q20, la borne $n$ peut être inférieure au degré de $Q$. En effet, le télescopage de Q9 vaut pour toute borne entière $n \geq 0$, et les calculs des Q11 et Q12 restent valables pour tout entier $i \geq 1$ en définissant $H_i$ par le même produit.

Appliquons Q9 avec $P = X$ et $Q = H_2$ : d'après Q12, $\Phi(H_2) = H_1 = X = P$. Alors :

$$\sum_{k=0}^{n} k = \sum_{i=0}^{n} P(i) = H_2(n+1) - H_2(0).$$

D'après Q11, $H_2(0) = 0$, et $H_2(n+1) = \frac{(n+1)n}{2!}$ :

$$\boxed{\sum_{k=0}^{n} k = \frac{n(n+1)}{2}.}$$

> [!METHODE]
> Pour sommer $\sum k^p$, on écrit $X^p$ dans la base $(H_i)$, on « intègre » chaque $H_i$ en $H_{i+1}$ (car $\Phi(H_{i+1}) = H_i$), et Q9 donne la somme. C'est le pendant discret de la formule $\int_0^x t^p\,dt = \frac{x^{p+1}}{p+1}$ pour tout entier naturel $p$.

### Q18

> [!INDICATION]
> Calculer $H_2(X) = \frac{X(X-1)}{2}$ et développer $H_1(X) + 2H_2(X)$.

#### Solution

$H_1(X) + 2H_2(X) = X + 2 \times \frac{X(X-1)}{2} = X + X(X-1) = X^2$.

$$\boxed{X^2 = 0 \times H_0(X) + 1 \times H_1(X) + 2 \times H_2(X).}$$

### Q19

> [!INDICATION]
> Même démarche que Q17 avec $P = X^2$ : d'après Q18, $P = H_1 + 2H_2$, donc il faut $Q$ tel que $\Phi(Q) = H_1 + 2H_2$. Lequel ?

> [!INDICATION]
> Appliquer Q9, puis développer $H_2(n+1) + 2H_3(n+1)$ et factoriser par $n(n+1)$.

#### Solution

Appliquons Q9 avec $P = X^2 = H_1 + 2H_2$ (Q18) et $Q = H_2 + 2H_3$, qui vérifie bien $\Phi(Q) = \Phi(H_2) + 2\Phi(H_3) = H_1 + 2H_2 = P$ (Q12). Alors :

$$\sum_{k=0}^{n} k^2 = Q(n+1) - Q(0) = H_2(n+1) + 2H_3(n+1),$$

car $Q(0) = H_2(0) + 2H_3(0) = 0$ (Q11). Or :

$$H_2(n+1) = \frac{n(n+1)}{2}, \qquad H_3(n+1) = \frac{(n+1)n(n-1)}{6}.$$

Donc :

$$\sum_{k=0}^{n} k^2 = \frac{n(n+1)}{2} + \frac{2n(n+1)(n-1)}{6} = n(n+1)\left[\frac{1}{2} + \frac{n-1}{3}\right] = \frac{n(n+1)(2n+1)}{6}.$$

$$\boxed{\sum_{k=0}^{n} k^2 = \frac{n(n+1)(2n+1)}{6}.}$$

### Q20

> [!INDICATION]
> Décomposer $X^3$ dans la base $(H_i)$ : écrire $X^3 = aH_1 + bH_2 + cH_3$ et identifier.

> [!INDICATION]
> Conclure comme en Q19, ou écrire directement une fonction Python renvoyant la valeur trouvée (forme fermée ou boucle).

#### Solution

On cherche $\sum_{k=0}^{n} k^3$. La décomposition de $X^3$ dans la base $(H_i)$ est $X^3 = H_1 + 6H_2 + 6H_3$ (vérification : $X + 3X(X-1) + X(X-1)(X-2) = X^3$). Avec $Q = H_2 + 6H_3 + 6H_4$, on a $\Phi(Q) = H_1 + 6H_2 + 6H_3 = X^3$, donc par Q9 :

$$\begin{aligned}
\sum_{k=0}^{n} k^3 &= Q(n+1)-Q(0) \\
&= H_2(n+1) + 6H_3(n+1) + 6H_4(n+1) \\
&= \frac{n(n+1)}{4}\big[2+4(n-1)+(n-1)(n-2)\big] \\
&= \left(\frac{n(n+1)}{2}\right)^2.
\end{aligned}$$

D'où la fonction demandée :

```python
def somme_cubes(n):
    """Renvoie la somme 0^3 + 1^3 + ... + n^3 (n entier naturel)."""
    return (n * (n + 1) // 2) ** 2
```

On peut aussi proposer la version itérative, qui calcule la somme terme à terme :

```python
def somme_cubes(n):
    s = 0
    for k in range(n + 1):
        s = s + k ** 3
    return s
```

> [!PIEGE]
> On entend ici les $n$ premiers entiers strictement positifs, de $1$ à $n$. Comme aux Q17 et Q19, on peut inclure $0$ car $0^3=0$. En Python, `range(n + 1)` contient bien $n$.

## Problème 2 — Trajectoires orthogonales

Rappel admis par l'énoncé : si la famille $(\Gamma_\lambda)$ vérifie $(ED) : f(x,y,y') = 0$, une équation différentielle des trajectoires orthogonales, là où $y' \neq 0$, est $(EDO) : f\left(x, y, -\frac{1}{y'}\right) = 0$. Si les tangentes ont des pentes finies $y'$ et $Y'$ au point d'intersection, leur orthogonalité s'écrit $y' Y' = -1$, d'où $Y' = -1/y'$.

Rappel de cours : dans $\mathbb{R}^3$ muni du produit scalaire usuel, le produit vectoriel $u \wedge v$ est orthogonal à $u$ et $v$, et $\|u \wedge v\|$ est l'aire du parallélogramme porté par $u, v$ ; le produit mixte $(u,v,w) = \det(u,v,w)$ a pour valeur absolue le volume du parallélépipède, et $(u,v,w) = \langle u \wedge v, w \rangle$.

### Partie I — Quelques calculs dans le plan $(S)$

Le plan $(S)$ a pour équation $(E) : x + y + z = 0$. Un point appartient à $(S)$ ssi la somme de ses coordonnées est nulle ; un vecteur normal est donné par les coefficients de l'équation.

### Q21

> [!INDICATION]
> Pour chaque point, calculer la somme de ses trois coordonnées et conclure.

#### Solution

Un point $(x,y,z)$ appartient à $(S)$ ssi $x+y+z = 0$ :

- $O = (0,0,0)$ : $0+0+0 = 0$ ;
- $M = (1,0,-1)$ : $1+0-1 = 0$ ;
- $N = \left(-\frac{1}{2}, 1, -\frac{1}{2}\right)$ : $-\frac{1}{2} + 1 - \frac{1}{2} = 0$.

Donc $O$, $M$, $N \in (S)$.

### Q22

> [!INDICATION]
> $\overrightarrow{OM}$ et $\overrightarrow{ON}$ sont dans $(S)$ (Q21). Montrer qu'ils ne sont pas colinéaires, puis conclure avec la dimension du plan.

#### Solution

D'après Q21, $\overrightarrow{OM} = (1,0,-1)$ et $\overrightarrow{ON} = \left(-\frac{1}{2}, 1, -\frac{1}{2}\right)$ appartiennent à $(S)$. Ils ne sont pas colinéaires : si $\overrightarrow{ON} = \lambda \overrightarrow{OM}$, la deuxième coordonnée donnerait $1 = \lambda \times 0$, impossible. La famille $(\overrightarrow{OM}, \overrightarrow{ON})$ est donc libre. Comme $(S)$ est un plan (dimension 2), c'est une base de $(S)$.

### Q23

> [!INDICATION]
> Écrire les deux triplets de coordonnées sous la ligne $(\vec i,\vec j,\vec k)$. Développer ce déterminant formel suivant la première ligne en respectant les signes.

#### Solution

$$\overrightarrow{OM} \wedge \overrightarrow{ON} = \begin{vmatrix} \vec i & \vec j & \vec k \\ 1 & 0 & -1 \\ -\frac{1}{2} & 1 & -\frac{1}{2} \end{vmatrix}.$$

$$\begin{aligned}
\overrightarrow{OM} \wedge \overrightarrow{ON} &= \vec i\left(0 \times \left(-\tfrac{1}{2}\right) - (-1) \times 1\right) - \vec j\left(1 \times \left(-\tfrac{1}{2}\right) - (-1)\left(-\tfrac{1}{2}\right)\right) + \vec k\left(1 \times 1 - 0\right) \\
&= \vec i - (-1)\vec j + \vec k.
\end{aligned}$$

$$\boxed{\overrightarrow{OM} \wedge \overrightarrow{ON} = (1, 1, 1).}$$

> [!METHODE]
> Le produit vectoriel de deux vecteurs d'un plan est colinéaire au vecteur normal du plan : ici on retrouve $(1,1,1)$, normal à $(S)$ (coefficients de $x+y+z=0$).

### Q24

> [!INDICATION]
> Quelle est l'interprétation géométrique classique de la norme d'un produit vectoriel ?

#### Solution

La norme du produit vectoriel :

$$\|\overrightarrow{OM} \wedge \overrightarrow{ON}\| = \sqrt{1^2 + 1^2 + 1^2} = \sqrt{3}$$

est **l'aire du parallélogramme** construit sur les vecteurs $\overrightarrow{OM}$ et $\overrightarrow{ON}$.

### Q25

> [!INDICATION]
> Calculer $x+y+z$ pour le point $A = (0,1,1)$.

#### Solution

Pour $A = (0,1,1)$ : $0 + 1 + 1 = 2 \neq 0$. Donc $A \notin (S)$.

### Q26

> [!INDICATION]
> Le produit mixte est le déterminant des trois vecteurs colonnes ; le calculer (développer selon une ligne/colonne favorable).

#### Solution

Le produit mixte est le déterminant des trois vecteurs en colonnes :

$$(\overrightarrow{OM}, \overrightarrow{ON}, \overrightarrow{OA}) = \det\begin{pmatrix} 1 & -\frac{1}{2} & 0 \\ 0 & 1 & 1 \\ -1 & -\frac{1}{2} & 1 \end{pmatrix}.$$

En développant selon la première ligne :

$$\begin{aligned}
(\overrightarrow{OM}, \overrightarrow{ON}, \overrightarrow{OA}) &= 1 \times \begin{vmatrix} 1 & 1 \\ -\frac{1}{2} & 1 \end{vmatrix} - \left(-\frac{1}{2}\right) \begin{vmatrix} 0 & 1 \\ -1 & 1 \end{vmatrix} + 0 \\
&= \left(1 + \frac{1}{2}\right) + \frac{1}{2}(0 + 1) = \frac{3}{2} + \frac{1}{2} = 2.
\end{aligned}$$

$$\boxed{(\overrightarrow{OM}, \overrightarrow{ON}, \overrightarrow{OA}) = 2.}$$

### Q27

> [!INDICATION]
> Quelle grandeur géométrique obtient-on en multipliant l'aire trouvée en Q24 par la hauteur issue de $A$ ?

#### Solution

La valeur absolue du produit mixte, $|(\overrightarrow{OM}, \overrightarrow{ON}, \overrightarrow{OA})| = 2$, est **le volume du parallélépipède** construit sur les trois vecteurs. Il s'interprète aussi comme le produit de l'aire de la base (le parallélogramme de $\overrightarrow{OM}, \overrightarrow{ON}$, aire $\sqrt{3}$ d'après Q24) par la hauteur, qui est la distance de $A$ au plan $(S)$ : on retrouve ainsi $d(A, (S)) = \frac{2}{\sqrt{3}}$.

> [!METHODE]
> Le produit mixte sert à calculer une distance à un plan : $d(A,(S)) = \frac{|(\overrightarrow{OM},\overrightarrow{ON},\overrightarrow{OA})|}{\|\overrightarrow{OM}\wedge\overrightarrow{ON}\|}$.

### Q28

> [!INDICATION]
> Quels sont les coefficients de l'équation cartésienne $x+y+z=0$ de $(S)$ ? Et quel vecteur a-t-on déjà trouvé en Q23 ?

#### Solution

Les coefficients de l'équation $x+y+z=0$ donnent un vecteur normal :

$$\boxed{\vec n = (1,1,1) \text{ est normal à } (S).}$$

(C'est d'ailleurs le produit vectoriel calculé en Q23.)

### Q29

> [!INDICATION]
> Le projeté orthogonal $A'$ de $A$ sur $(S)$ est tel que $\overrightarrow{AA'}$ est colinéaire au vecteur normal $\vec n$. Poser $A' = A + t\vec n$ et écrire que $A' \in (S)$.

#### Solution

Le projeté orthogonal $A'$ de $A$ sur $(S)$ est l'unique point de $(S)$ tel que $\overrightarrow{AA'}$ soit colinéaire au vecteur normal $\vec n = (1,1,1)$. On écrit $A' = A + t\vec n = (t, 1+t, 1+t)$ et on impose $A' \in (S)$ :

$$t + (1+t) + (1+t) = 0 \iff 3t + 2 = 0 \iff t = -\frac{2}{3}.$$

$$\boxed{A' = \left(-\frac{2}{3}, \frac{1}{3}, \frac{1}{3}\right).}$$

Vérification : $-\frac{2}{3} + \frac{1}{3} + \frac{1}{3} = 0$, et $\overrightarrow{AA'} = \left(-\frac{2}{3}, -\frac{2}{3}, -\frac{2}{3}\right)$ est bien colinéaire à $(1,1,1)$.

Pour le schéma, on peut se placer dans le plan $(OAA')$. La droite $(AA')$ est perpendiculaire à $(S)$ en $A'$, et $A'$ est le pied de la perpendiculaire issue de $A$.

### Q30

> [!INDICATION]
> La distance de $A$ à $(S)$ est $\|\overrightarrow{AA'}\|$ (Q29), ou bien la formule du cours avec les coefficients de l'équation du plan.

#### Solution

La distance de $A$ à $(S)$ est $\|\overrightarrow{AA'}\|$ :

$$d(A,(S)) = \sqrt{\left(-\frac{2}{3}\right)^2 + \left(-\frac{2}{3}\right)^2 + \left(-\frac{2}{3}\right)^2} = \frac{2}{3}\sqrt{3}.$$

On retrouve la formule du cours :

$$\boxed{d(A,(S)) = \frac{|0+1+1|}{\sqrt{1^2+1^2+1^2}} = \frac{2}{\sqrt{3}} = \frac{2\sqrt{3}}{3}.}$$

### Partie II — Changement de repère

Rappel de cours : la matrice de passage $P_{B,\tilde B}$ de $B$ vers $\tilde B$ a pour colonnes les coordonnées des vecteurs de $\tilde B$ dans $B$ ; si $B$ et $\tilde B$ sont orthonormales, $P_{B,\tilde B}$ est orthogonale et $P_{\tilde B,B} = P_{B,\tilde B}^{-1} = P_{B,\tilde B}^{\mathrm T}$. Lorsque $B$ est orthonormale directe, la base orthonormale $\tilde B$ est directe si et seulement si cette matrice a pour déterminant $+1$.

### Q31

> [!INDICATION]
> Trois vecteurs de $\mathbb{R}^3$ forment une base ssi leur déterminant est non nul : écrire la matrice des coordonnées et calculer son déterminant (factoriser dans chaque colonne).

#### Solution

La matrice dont les colonnes sont les coordonnées de $u_x, u_y, u_z$ dans $B$ est :

$$P_{B,\tilde B} = \begin{pmatrix} \frac{\sqrt{2}}{2} & -\frac{\sqrt{6}}{6} & \frac{\sqrt{3}}{3} \\ 0 & \frac{\sqrt{6}}{3} & \frac{\sqrt{3}}{3} \\ -\frac{\sqrt{2}}{2} & -\frac{\sqrt{6}}{6} & \frac{\sqrt{3}}{3} \end{pmatrix}.$$

En factorisant $\frac{\sqrt{2}}{2}$, $\frac{\sqrt{6}}{6}$ et $\frac{\sqrt{3}}{3}$ dans les trois colonnes :

$$\det P_{B,\tilde B} = \frac{\sqrt{2}}{2} \times \frac{\sqrt{6}}{6} \times \frac{\sqrt{3}}{3} \times \det\begin{pmatrix} 1 & -1 & 1 \\ 0 & 2 & 1 \\ -1 & -1 & 1 \end{pmatrix} = \frac{\sqrt{36}}{36} \times 6 = \frac{6}{36} \times 6 = 1 \neq 0.$$

La famille $\tilde B$ est libre : c'est une base de $\mathbb{R}^3$.

### Q32

> [!INDICATION]
> Calculer les trois normes au carré (elles doivent valoir 1) et les trois produits scalaires deux à deux (ils doivent valoir 0).

#### Solution

Normes :

$$\|u_x\|^2 = \frac{1}{2} + 0 + \frac{1}{2} = 1, \quad \|u_y\|^2 = \frac{6}{36} + \frac{6}{9} + \frac{6}{36} = \frac{1}{6} + \frac{2}{3} + \frac{1}{6} = 1, \quad \|u_z\|^2 = 3 \times \frac{1}{3} = 1.$$

Produits scalaires deux à deux :

$$\langle u_x, u_y \rangle = -\frac{\sqrt{12}}{12} + 0 + \frac{\sqrt{12}}{12} = 0,$$

$$\langle u_x, u_z \rangle = \frac{\sqrt{6}}{6} + 0 - \frac{\sqrt{6}}{6} = 0,$$

$$\langle u_y, u_z \rangle = -\frac{\sqrt{18}}{18} + \frac{2\sqrt{18}}{18} - \frac{\sqrt{18}}{18} = 0.$$

La base $\tilde B$ est orthonormale.

### Q33

> [!INDICATION]
> Une base orthonormale est directe ssi le déterminant de ses vecteurs (dans une base orthonormale directe) vaut $+1$. Utiliser Q31.

#### Solution

D'après Q31, $\det(u_x, u_y, u_z) = \det P_{B,\tilde B} = 1 > 0$ : la base orthonormale $\tilde B$ est **directe**.

### Q34

> [!INDICATION]
> Écrire la matrice de passage de $B$ vers $\tilde B$ : quelles coordonnées en colonnes ?

#### Solution

La matrice de passage de $B$ vers $\tilde B$ a pour colonnes les coordonnées des vecteurs de $\tilde B$ exprimés dans $B$ :

$$\boxed{P_{B,\tilde B} = \begin{pmatrix} \frac{\sqrt{2}}{2} & -\frac{\sqrt{6}}{6} & \frac{\sqrt{3}}{3} \\ 0 & \frac{\sqrt{6}}{3} & \frac{\sqrt{3}}{3} \\ -\frac{\sqrt{2}}{2} & -\frac{\sqrt{6}}{6} & \frac{\sqrt{3}}{3} \end{pmatrix}.}$$

### Q35

> [!INDICATION]
> $P_{\tilde B,B} = P_{B,\tilde B}^{-1}$. Que vaut l'inverse d'une matrice orthogonale ?

#### Solution

Puisque $\tilde B$ est orthonormale (Q32), $P_{B,\tilde B}$ est une matrice orthogonale : $P_{B,\tilde B}^{-1} = P_{B,\tilde B}^{\mathrm T}$. Or $P_{\tilde B, B} = P_{B,\tilde B}^{-1}$, donc :

$$P_{\tilde B, B} = P_{B,\tilde B}^{\mathrm T} = \begin{pmatrix} \frac{\sqrt{2}}{2} & 0 & -\frac{\sqrt{2}}{2} \\ -\frac{\sqrt{6}}{6} & \frac{\sqrt{6}}{3} & -\frac{\sqrt{6}}{6} \\ \frac{\sqrt{3}}{3} & \frac{\sqrt{3}}{3} & \frac{\sqrt{3}}{3} \end{pmatrix},$$

qui est bien la matrice annoncée (ses lignes sont les coordonnées de $u_x, u_y, u_z$ dans $B$).

> [!METHODE]
> La matrice de passage entre deux bases orthonormales est orthogonale. Son inverse est sa transposée.

### Q36

> [!INDICATION]
> Les coordonnées de $\vec n = (1,1,1)$ dans $\tilde B$ s'obtiennent en multipliant la matrice de Q35 par le vecteur colonne $(1,1,1)$. On peut aussi repérer un vecteur de $\tilde B$ colinéaire à $\vec n$.

#### Solution

Les coordonnées de $\vec n = (1,1,1)$ dans $\tilde B$ s'obtiennent par $P_{\tilde B, B} \begin{pmatrix} 1 \\ 1 \\ 1 \end{pmatrix}$ :

$$\begin{aligned}
\text{1re coordonnée} &= \frac{\sqrt{2}}{2} + 0 - \frac{\sqrt{2}}{2} = 0, \\
\text{2e coordonnée} &= -\frac{\sqrt{6}}{6} + \frac{\sqrt{6}}{3} - \frac{\sqrt{6}}{6} = 0, \\
\text{3e coordonnée} &= \frac{\sqrt{3}}{3} + \frac{\sqrt{3}}{3} + \frac{\sqrt{3}}{3} = \sqrt{3}.
\end{aligned}$$

On peut aussi le voir directement : $\vec n = (1,1,1) = \sqrt{3}\, u_z$.

$$\boxed{\text{Les coordonnées de } \vec n \text{ dans } \tilde B \text{ sont } (0, 0, \sqrt{3}).}$$

### Q37

> [!INDICATION]
> Si $M$ a pour coordonnées $(x,y,z)$ dans $(O,\tilde B)$, calculer $\langle \vec n, \overrightarrow{OM}\rangle$ de deux façons : avec les coordonnées dans $B$ (c'est $x_B+y_B+z_B$) et avec $\vec n = \sqrt{3}\, u_z$ (Q36).

#### Solution

Soit $M$ de coordonnées $(x,y,z)$ dans $(O, \tilde B)$ ; ses coordonnées dans $B$ sont $P_{B,\tilde B} \begin{pmatrix} x \\ y \\ z \end{pmatrix}$. La somme des trois coordonnées dans $B$ vaut :

$$x_B + y_B + z_B = \langle \vec n, \overrightarrow{OM} \rangle = \sqrt{3}\, \langle u_z, \overrightarrow{OM} \rangle = \sqrt{3}\, z,$$

puisque $\vec n = \sqrt{3}\, u_z$ (Q36). Ainsi $M \in (S)$ ssi $\sqrt{3}\, z = 0$, c'est-à-dire :

$$\boxed{\text{dans le repère } (O, \tilde B), \text{ l'équation de } (S) \text{ est } z = 0.}$$

### Q38

> [!INDICATION]
> Dans $(O,\tilde B)$, $(S)$ est le plan $z=0$ : la projection orthogonale sur $(S)$ envoie $(x,y,z)$ sur quel triplet ? Écrire sa matrice.

#### Solution

Dans le repère $(O, \tilde B)$, le plan $(S)$ est le plan $z = 0$. La projection orthogonale sur $(S)$ envoie $(x,y,z)$ sur $(x,y,0)$, donc sa matrice dans $\tilde B$ est :

$$\boxed{R = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 0 \end{pmatrix}.}$$

### Q39

> [!INDICATION]
> En partant des coordonnées dans $B$, quelle matrice permet de passer aux coordonnées dans $\tilde B$ avant d'appliquer $R$ ? Comment revenir ensuite dans $B$ ?

#### Solution

La matrice $Q$ de la même projection dans la base $B$ s'obtient par la formule de changement de base (conjugaison) :

$$\boxed{Q = P_{B,\tilde B}\, R\, P_{\tilde B, B}.}$$

Le calcul donne bien la matrice symétrique annoncée :

$$Q = \begin{pmatrix} \frac{2}{3} & -\frac{1}{3} & -\frac{1}{3} \\ -\frac{1}{3} & \frac{2}{3} & -\frac{1}{3} \\ -\frac{1}{3} & -\frac{1}{3} & \frac{2}{3} \end{pmatrix}.$$

### Q40

> [!INDICATION]
> Quelle relation de similitude la Q39 donne-t-elle entre $Q$ et $R$ ?

> [!INDICATION]
> Quelle information la diagonale de $R$ fournit-elle sur le spectre de $Q$ ?

#### Solution

$Q$ est la matrice, dans la base orthonormale $B$, de la projection orthogonale $p$ sur le plan $(S)$ : c'est une matrice symétrique ($Q^{\mathrm T} = Q$, visible sur l'énoncé). D'après le théorème spectral, toute matrice réelle symétrique est diagonalisable : **oui**, $Q$ est diagonalisable.

D'après Q38 et Q39, $Q$ est semblable à $R = \mathrm{diag}(1,1,0)$. On lit donc sans calcul ses deux valeurs propres sur la diagonale de $R$. La projection fixe les vecteurs du plan $(S)$ et annule ceux de la droite normale.

$$\boxed{\mathrm{Sp}(Q) = \{0, 1\}.}$$

> [!PIEGE]
> L'égalité $p^2 = p$ impose à toute valeur propre de $p$ de valoir $0$ ou $1$. Pour vérifier que les deux sont présentes, il suffit ici de lire la diagonale de $R$.

### Q41

> [!INDICATION]
> L'espace propre pour 1 est l'ensemble des vecteurs fixés par la projection : lequel ? Conclure avec Q22.

#### Solution

L'espace propre associé à la valeur 1 est $\ker(p - \mathrm{id})$ : ce sont les vecteurs $v$ tels que $p(v) = v$, c'est-à-dire les vecteurs de $(S)$. Or $(S)$ est engendré par $\overrightarrow{OM}$ et $\overrightarrow{ON}$ (Q22) :

$$\boxed{E_1(Q) = \ker(Q - I_3) = \mathrm{Vect}\left(\overrightarrow{OM}, \overrightarrow{ON}\right).}$$

### Partie III — Trajectoires orthogonales de la famille des droites $(D_\lambda)_{\lambda \in \mathbb{R}}$ du plan $(S) : z = 0$

Rappel de cours. Deux courbes se coupent orthogonalement lorsque leurs tangentes au point d'intersection sont perpendiculaires. Si les deux pentes sont finies, leur produit vaut alors $-1$. Si l'une des tangentes est verticale, l'autre doit être horizontale. Dans toute la suite, le plan $(S)$ est le plan $z = 0$, identifié au plan $(xOy)$.

### Q42

> [!INDICATION]
> Dans le plan $z=0$ identifié à $(xOy)$, $D_\lambda$ passe par $O$ et $M_\lambda = (1,\lambda)$ : quel est son vecteur directeur, son équation ?

#### Solution

Dans le plan $z = 0$ muni du repère $(O, x, y)$, la droite $D_\lambda$ passe par l'origine $O$ et par $M_\lambda = (1, \lambda, 0)$, donc elle a pour vecteur directeur $(1, \lambda)$ et pour équation :

$$\boxed{D_\lambda : y = \lambda x.}$$

Schéma pour $\lambda > 0$. Les pointillés repèrent les coordonnées de $M_\lambda$.

```text
         y
         |           /  Dλ
         |         /
       λ + - - - * Mλ(1, λ)
         |     / :
         |   /   :
         | /     :
---------O-------+-------------> x
       / |       1
     /   |
   /     |
```

Pour $\lambda = 0$, on retrouve l'axe $(Ox)$. La verticale $x=0$ donne une direction limite lorsque $\lambda\to\pm\infty$ et ne fait pas partie de la famille.

### Q43

> [!INDICATION]
> Dériver l'équation $y = \lambda x$ des courbes de la famille, puis éliminer le paramètre $\lambda$ entre les deux équations.

#### Solution

Les droites de la famille ont pour équation $y = \lambda x$. En dérivant, on obtient $y' = \lambda$. On remplace donc $\lambda$ par $y'$ dans l'équation de la droite, ce qui vaut aussi en $x = 0$.

$$\boxed{(ED_1) : y - x\, y' = 0.}$$

> [!METHODE]
> Équation différentielle d'une famille de courbes : dériver l'équation cartésienne (où figure le paramètre) et éliminer le paramètre avec l'équation et sa dérivée.

### Q44

> [!INDICATION]
> Appliquer le résultat admis de l'énoncé : remplacer $y'$ par $-1/y'$ dans $f(x,y,y') = y - xy'$, puis multiplier par $y'$.

#### Solution

On applique le résultat admis avec $f(x,y,y') = y - x y'$ : on remplace $y'$ par $-\frac{1}{y'}$ dans $(ED_1)$ :

$$f\left(x, y, -\frac{1}{y'}\right) = y - x\left(-\frac{1}{y'}\right) = y + \frac{x}{y'} = 0.$$

En multipliant par $y'$ (non nul) :

$$\boxed{(EDO_1) : y'\, y + x = 0.}$$

### Q45

> [!INDICATION]
> $f_\mu$ est définie ssi l'intérieur de la racine est positif : résoudre $\mu - x^2 \geq 0$. Pour la dérivabilité, distinguer l'ouvert où $\mu - x^2 > 0$ des bornes.

#### Solution

Si $\mu = 0$, la fonction est définie seulement en $0$. Son domaine est réduit à $\{0\}$ et son ensemble de dérivabilité est vide.

Supposons désormais $\mu > 0$. La fonction $f_\mu : x \mapsto \sqrt{\mu - x^2}$ est définie ssi $\mu - x^2 \geq 0$, c'est-à-dire $|x| \leq \sqrt{\mu}$ :

$$\boxed{D_{f_\mu} = [-\sqrt{\mu}, \sqrt{\mu}].}$$

Sur l'ouvert $]-\sqrt{\mu}, \sqrt{\mu}[$, on a $\mu - x^2 > 0$ et $f_\mu$ est composée de fonctions $C^1$, donc $f_\mu$ est $C^1$, en particulier dérivable, avec $f_\mu'(x) = \frac{-x}{\sqrt{\mu - x^2}}$. Aux bornes $\pm\sqrt{\mu}$, cette dérivée tend vers $\mp\infty$ (tangentes verticales) : $f_\mu$ n'y est pas dérivable. Donc :

$$\boxed{\text{ensemble de dérivabilité} = \,]-\sqrt{\mu}, \sqrt{\mu}[.}$$

### Q46

> [!INDICATION]
> Calculer $f_\mu'(x)$ sur l'ouvert, l'exprimer en fonction de $f_\mu(x)$, puis vérifier $f_\mu'(x) f_\mu(x) + x = 0$.

#### Solution

Pour $x \in \,]-\sqrt{\mu}, \sqrt{\mu}[$, $f_\mu(x) = \sqrt{\mu - x^2} > 0$ et :

$$f_\mu'(x) = \frac{-x}{\sqrt{\mu - x^2}} = \frac{-x}{f_\mu(x)}.$$

Alors, sur $]-\sqrt{\mu}, 0[ \cup \,]0, \sqrt{\mu}[$ :

$$f_\mu'(x)\, f_\mu(x) + x = \frac{-x}{f_\mu(x)} \times f_\mu(x) + x = -x + x = 0.$$

Donc $f_\mu$ est solution de $(EDO_1)$ sur $]-\sqrt{\mu}, 0[ \cup \,]0, \sqrt{\mu}[$.

> [!PIEGE]
> L'exclusion de $x=0$ vient de la transformation $y' \mapsto -1/y'$ : en $x=0$, $f_\mu'(0) = 0$ et $-1/y'$ n'est pas défini. L'équation différentielle $(EDO_1)$ elle-même est vérifiée en 0, mais pas au sens de la transformation admise.

### Q47

> [!INDICATION]
> Pour une solution quelconque de $(EDO_1)$, quelle est la dérivée de $x^2+y(x)^2$ ?

#### Solution

Si $y = f_\mu(x) = \sqrt{\mu - x^2}$, alors $y^2 = \mu - x^2$, soit $x^2 + y^2 = \mu$. La branche inférieure $y = -\sqrt{\mu - x^2}$ convient aussi : $y' = \frac{x}{\sqrt{\mu - x^2}}$ et $y'y + x = \frac{x}{\sqrt{\mu-x^2}}(-\sqrt{\mu-x^2}) + x = 0$.

Plus généralement, sur tout intervalle de solution de $(EDO_1)$, on a

$$\frac{d}{dx}\bigl(x^2+y(x)^2\bigr) = 2(x+yy') = 0.$$

Ainsi $x^2+y^2$ est constant sur cet intervalle. La constante est strictement positive, car l'intervalle contient au moins un $x$ non nul. Les trajectoires orthogonales vérifient donc

$$\boxed{(EC_1) : x^2 + y^2 = \mu, \quad \mu > 0.}$$

### Q48

> [!INDICATION]
> Reconnaître l'équation cartésienne obtenue en Q47 dans le plan.

#### Solution

$(EC_1)$ est l'équation, dans le plan, d'un **cercle** de centre $O = (0,0)$ et de rayon $\sqrt{\mu}$. En chaque point d'intersection avec $D_\lambda$, le rayon est porté par cette droite. La tangente au cercle est donc perpendiculaire à $D_\lambda$, y compris pour $\lambda=0$ où elle est verticale.

$$\boxed{\text{Ce sont les cercles centrés en } O \text{ de rayon } \sqrt{\mu}.}$$

> [!METHODE]
> Résultat géométrique à retenir : les trajectoires orthogonales d'une famille de droites passant par un point fixe sont les cercles centrés en ce point.

### Partie IV — Trajectoires orthogonales de la famille des hyperboles équilatères $(H_\lambda)_{\lambda \in \mathbb{R}}$ du plan $(S)$

Rappel de cours : pour étudier une courbe paramétrée $(x(t), y(t))$, on détermine le domaine de définition, les symétries et périodicités qui réduisent l'intervalle d'étude, puis on dresse le tableau de variations de $x$ et $y$, on cherche les tangentes horizontales ($y'=0$ et $x'\ne 0$), verticales ($x'=0$ et $y'\ne 0$) et les branches infinies (asymptotes).

### Q49

> [!INDICATION]
> Domaine de définition : où $\cos t$ s'annule-t-il ? Quelles symétries de la courbe réduisent l'étude (comparer $t$ et $-t$, puis $t$ et $t+\pi$) ?

#### Solution

$x(t) = \frac{1}{\cos t}$ et $y(t) = \tan t$ sont définies ssi $\cos t \neq 0$, c'est-à-dire $t \neq \frac{\pi}{2} + k\pi$, $k \in \mathbb{Z}$. L'ensemble d'étude maximal est donc la réunion des intervalles $]-\frac{\pi}{2} + k\pi, \frac{\pi}{2} + k\pi[$.

De plus $x(t+\pi) = -x(t)$ et $y(t+\pi) = y(t)$ : la courbe est invariante par la symétrie $(x,y) \mapsto (-x, y)$, c'est-à-dire la **symétrie d'axe $(Oy)$**. Sur $]-\frac{\pi}{2}, \frac{\pi}{2}[$, on a aussi $x(-t) = x(t)$ et $y(-t) = -y(t)$ : symétrie d'axe $(Ox)$.

On peut donc se restreindre à l'étude sur $]-\frac{\pi}{2}, \frac{\pi}{2}[$, puis compléter par les symétries ; en pratique, l'étude sur $[0, \frac{\pi}{2}[$ (Q50) suffit, les autres branches s'en déduisant par symétrie par rapport à $(Ox)$ puis à $(Oy)$.

### Q50

> [!INDICATION]
> Calculer $x'(t)$ et $y'(t)$ sur $[0,\frac{\pi}{2}[$ : signes ? Dresser le tableau de variations. Tangentes parallèles aux axes : résoudre $y'=0$ et $x'=0$. Branche infinie : limite de $y-x$ en $\frac{\pi}{2}^-$.

#### Solution

Sur $]0, \frac{\pi}{2}[$ :

$$x'(t) = \frac{\sin t}{\cos^2 t} > 0, \qquad y'(t) = \frac{1}{\cos^2 t} = 1 + \tan^2 t > 0.$$

Table de variations :

| $t$ | $0$ | | $\frac{\pi}{2}$ |
|---|---|---|---|
| $x'(t)$ | $0$ | $+$ | |
| $x(t)$ | $1$ | $\nearrow$ | $+\infty$ |
| $y'(t)$ | $1$ | $+$ | |
| $y(t)$ | $0$ | $\nearrow$ | $+\infty$ |

Tangentes parallèles aux axes : le vecteur tangent est $(x'(t), y'(t)) = \frac{1}{\cos^2 t}(\sin t, 1)$. Il n'est jamais horizontal ($y' > 0$) ; il est vertical lorsque $\sin t = 0$, ce qui n'arrive pas sur l'ouvert $]0, \frac{\pi}{2}[$ mais à la borne $t = 0$, où $(x'(0), y'(0)) = (0,1)$ : **au point $(1,0)$, la tangente est verticale (parallèle à $(Oy)$)**.

Branche infinie : lorsque $t \to \frac{\pi}{2}^-$, $x \to +\infty$, $y \to +\infty$ et :

$$y - x = \tan t - \frac{1}{\cos t} = \frac{\sin t - 1}{\cos t} = \frac{-\cos t}{1 + \sin t} \xrightarrow[t \to \frac{\pi}{2}]{} 0.$$

La droite $D : y = x$ est donc **asymptote** à la courbe en $+\infty$.

> [!PIEGE]
> Pour une courbe paramétrée, la tangente est horizontale si $y'(t) = 0$ (et $x'(t) \neq 0$), verticale si $x'(t) = 0$ (et $y'(t) \neq 0$) : ne pas confondre avec le cas des fonctions $y = f(x)$.

### Q51

> [!INDICATION]
> Tracer dans un repère orthonormé les deux droites passant par $O$ de pentes $1$ et $-1$ : quel angle font-elles avec $(Ox)$ ?

#### Solution

Dans un repère orthonormé d'unité 1 cm, $D : y = x$ et $D' : y = -x$ sont les deux droites passant par $O$ et faisant un angle de $45^\circ$ avec l'axe $(Ox)$, symétriques l'une de l'autre par rapport à $(Ox)$.

Pour les tracer, relier $O$ à $(1,1)$ pour $D$ et à $(1,-1)$ pour $D'$, puis prolonger les deux droites de part et d'autre de $O$.

```text
      D'                y                D
      \                 |                 /
        \               |               /
          \             |             /
            \           |           /
              \         |         /
                \     1 +       /
                  \     |     /
                    \   |   /
                      \ | /
----------------+-------O-------+--------------> x
               -1     / | \     1
                    /   |   \
                  /     |     \
                /       |       \
              /         |         \
            /           |           \
          /             |             \
        /               |               \
      /                 |                 \
```

### Q52

> [!INDICATION]
> Deux droites sont orthogonales ssi un produit scalaire de leurs vecteurs directeurs est nul : lesquels choisir ?

#### Solution

$D$ et $D'$ ont pour vecteurs directeurs respectifs $(1,1)$ et $(1,-1)$, et :

$$\langle (1,1), (1,-1) \rangle = 1 \times 1 + 1 \times (-1) = 0.$$

Les deux droites sont donc **orthogonales**.

### Q53

> [!INDICATION]
> Assembler les éléments de Q50 (point de départ, tangente, croissance, asymptote) et les symétries de Q49 pour décrire toute la courbe ; reconnaître aussi l'équation $x^2 - y^2 = 1$.

#### Solution

Sur $[0,\frac{\pi}{2}[$, la courbe part de $(1,0)$ avec une tangente verticale, puis $x$ et $y$ croissent vers $+\infty$ en restant sous l'asymptote $y = x$, car $y-x=-\cos t/(1+\sin t)<0$ (Q50).

Par symétrie par rapport à $(Ox)$, on obtient l'arc inférieur droit, **au-dessus** de $y = -x$. La symétrie par rapport à $(Oy)$ donne la branche de gauche ($x < 0$). Au total,

$$x^2 - y^2 = \frac{1}{\cos^2 t} - \tan^2 t = 1,$$

et $y=\tan t$ parcourt $\mathbb{R}$ sur $]-\pi/2,\pi/2[$. On obtient donc tous les points de la branche $x=\sqrt{1+y^2}$ et, par symétrie, de la branche $x=-\sqrt{1+y^2}$.

La courbe $C$ est **l'hyperbole équilatère d'équation $x^2-y^2=1$**, d'asymptotes $D$ et $D'$ et de sommets $(1,0)$ et $(-1,0)$.

Sur le repère de Q51, placer les sommets, puis les points d'abscisses $\pm\sqrt{2}$ aux ordonnées $\pm 1$ et ceux d'abscisses $\pm\sqrt{5}$ aux ordonnées $\pm 2$. Les étoiles représentent les deux branches de $C$.

```text
      D'                y                D
    * \                 |                 / *
      * \               |               / *
        * \             |             / *
          * \           |           / *
           *  \         |         /  *
             *  \     1 +       /  *
              *   \     |     /   *
               *    \   |   /    *
                *     \ | /     *
----------------*-------O-------*--------------> x
                *     / | \     *
               *    /   |   \    *
              *   /     |     \   *
             *  /       |       \  *
           *  /         |         \  *
          * /           |           \ *
        * /             |             \ *
      * /               |               \ *
    * /                 |                 \ *
```

### Q54

> [!INDICATION]
> Calculer $x^2 - y^2$ le long de $C$ avec l'identité $1 + \tan^2 t = \frac{1}{\cos^2 t}$ ; en déduire la condition sur $\lambda$.

#### Solution

Sur $C$ : $x^2 - y^2 = \frac{1}{\cos^2 t} - \tan^2 t = 1$ pour tout $t$. L'équation $(EC_2) : x^2 - y^2 + \lambda y = 1$ devient $1 + \lambda \tan t = 1$ pour tout $t$, donc :

$$\boxed{\lambda = 0.}$$

### Q55

> [!INDICATION]
> Dériver $(EC_2)$ par rapport à $x$ pour isoler $\lambda y'$. Comment faire apparaître ce produit dans l'équation initiale sans diviser par $y'$ ?

#### Solution

Les courbes $(H_\lambda)$ vérifient $(EC_2) : x^2 - y^2 + \lambda y = 1$. En dérivant par rapport à $x$ (avec $y = y(x)$) :

$$2x - 2y y' + \lambda y' = 0 \iff \lambda y' = 2y y' - 2x.$$

Multiplions $(EC_2)$ par $y'$ et remplaçons $\lambda y'$ par l'expression précédente. Ce calcul reste valable même si $y'=0$. On obtient

$$(x^2 - y^2 - 1)y' + 2y^2 y' - 2xy = 0,$$

soit $(x^2 + y^2 - 1)y' - 2xy = 0$, c'est-à-dire :

$$\boxed{(ED_2) : 2xy + (1 - x^2 - y^2)\, y' = 0.}$$

Pour $\lambda=\pm2$, l'équation $(EC_2)$ se réduit à $x^2=(y-\lambda/2)^2$. Elle décrit alors deux droites sécantes. Le calcul reste valable sur chacune d'elles.

### Q56

> [!INDICATION]
> Même recette qu'en Q44 : remplacer $y'$ par $-1/y'$ dans l'équation $(ED_2)$ trouvée en Q55, puis multiplier par $y'$.

#### Solution

On applique le résultat admis avec $f(x,y,y') = 2xy + (1 - x^2 - y^2)y'$ : on remplace $y'$ par $-\frac{1}{y'}$ :

$$f\left(x, y, -\frac{1}{y'}\right) = 2xy + (1 - x^2 - y^2)\left(-\frac{1}{y'}\right) = 0.$$

En multipliant par $y' \neq 0$ :

$$2xy y' - (1 - x^2 - y^2) = 0,$$

$$\boxed{(EDO_2) : 2xy y' - 1 + x^2 + y^2 = 0, \quad y' \neq 0.}$$

### Q57

> [!INDICATION]
> Poser $z = y^2$ : si $y$ est $C^1$, que vaut $z'$ ? Substituer dans $(EDO_2)$ pour faire apparaître $z$ et $z'$.

#### Solution

Si $y$ est $C^1$, alors $z = y^2$ est $C^1$ et $z' = 2y y'$. En substituant dans $(EDO_2)$ :

$$2xy y' - 1 + x^2 + y^2 = x z' + z - 1 + x^2 = 0,$$

$$\boxed{(E_1) : x z' + z - 1 + x^2 = 0.}$$

> [!METHODE]
> Changement de variable $z = y^2$ : classique pour faire disparaître le terme $2xyy' = x(y^2)'$ et linéariser l'équation en $z$.

### Q58

> [!INDICATION]
> Chercher $z_p$ polynomiale de degré 2 (à cause du $x^2$ au second membre) : poser $z_p = ax^2+bx+c$, identifier les coefficients.

#### Solution

Cherchons une solution polynomiale $z_p(x) = ax^2 + bx + c$ (le degré 2 est imposé par le terme $x^2$ du second membre). Alors $z_p' = 2ax + b$ et :

$$x(2ax+b) + ax^2 + bx + c - 1 + x^2 = (3a+1)x^2 + 2bx + (c-1) = 0 \quad \forall x.$$

Par identification : $3a + 1 = 0$, $2b = 0$, $c - 1 = 0$, soit $a = -\frac{1}{3}$, $b = 0$, $c = 1$ :

$$\boxed{z_p(x) = 1 - \frac{x^2}{3}.}$$

### Q59

> [!INDICATION]
> Reconnaître $(xz)' = xz' + z$ au premier membre. Intégrer avant de diviser par $x$.

> [!INDICATION]
> Si l'intervalle contient $0$, quelle valeur prend le produit $xz(x)$ en ce point ? Qu'en déduire pour la constante d'intégration ?

#### Solution

$(E_1)$ s'écrit $x z' + z = 1 - x^2$. Sur tout intervalle $I$, on reconnaît une dérivée de produit

$$(x z)' = x z' + z = 1 - x^2.$$

En intégrant sur $I$, on obtient

$$xz(x) = x - \frac{x^3}{3} + \mu,\qquad \mu \in \mathbb R.$$

Si $0 \notin I$, on peut diviser par $x$. Les solutions sont

$$\boxed{z(x) = 1 - \frac{x^2}{3} + \frac{\mu}{x}, \quad \mu \in \mathbb{R}, \text{ sur } I.}$$

C'est la somme de la solution particulière $z_p$ (Q58) et de la solution générale de l'équation homogène $x z' + z = 0$, qui est $z_h = \frac{\mu}{x}$.

Si $0 \in I$, l'égalité intégrée évaluée en $0$ impose $\mu = 0$.

Pour $x\ne 0$, il vient $z(x)=1-x^2/3$, et $(E_1)$ donne $z(0)=1$. La solution de Q58 est donc l'unique solution sur un tel intervalle.

> [!PIEGE]
> Sur $\mathbb{R}\setminus\{0\}$, les deux demi-droites peuvent avoir des constantes d'intégration différentes. Pour obtenir une solution sur $\mathbb{R}$, il faut que les deux constantes soient nulles.

### Q60

> [!INDICATION]
> Reprendre l'expression de $xz$ obtenue en Q59. Remplacer $z$ par $y^2$, puis supprimer le dénominateur et regrouper les termes multiples de $x$.

#### Solution

Pour tout arc solution de $(EDO_2)$ avec $y'\ne 0$, on remplace $z$ par $y^2$ dans l'égalité intégrée de Q59, avant toute division par $x$. On obtient

$$xy^2 = x - \frac{x^3}{3} + \mu.$$

En multipliant par $3$, il vient

$$3x y^2 = 3x - x^3 + 3\mu,$$

soit $x^3 + 3x y^2 - 3x - 3\mu = 0$, c'est-à-dire :

$$\boxed{x(x^2 + 3y^2 - 3) - 3\mu = 0.}$$

Il s'agit d'une condition nécessaire. Un arc solution avec $y'\ne 0$ ne peut traverser $x=0$ car Q59 imposerait $y(0)^2=1$ et $2y(0)y'(0)=z'(0)=0$, donc $y'(0)=0$.

## Bilan

- **Problème 1** : $\Phi$ est un endomorphisme de $\mathbb{R}_n[X]$ ; $\deg \Phi(P) = \deg P - 1$ pour $P$ non constant (Q6) ; $\ker \Phi = \mathrm{Vect}(1)$ et $\mathrm{Im}\,\Phi = \mathbb{R}_{n-1}[X]$ (Q7-Q8) ; la formule de télescopage $\sum_{i=0}^n P(i) = Q(n+1) - Q(0)$ dès que $\Phi(Q) = P$ (Q9) ; la base $(H_i)$ des polynômes « coefficients binomiaux » vérifie $\Phi(H_i) = H_{i-1}$ pour $1 \leq i \leq n$ (Q12), d'où la décomposition $P = \sum_k \Phi^k(P)(0) H_k$ (Q15) ; application : $\sum k = \frac{n(n+1)}{2}$, $\sum k^2 = \frac{n(n+1)(2n+1)}{6}$, $\sum k^3 = \left(\frac{n(n+1)}{2}\right)^2$.
- **Problème 2** : dans $\mathbb{R}^3$, le plan $(S) : x+y+z=0$ a pour vecteur normal $(1,1,1)$ ; $\overrightarrow{OM} \wedge \overrightarrow{ON} = (1,1,1)$ et le produit mixte $(\overrightarrow{OM}, \overrightarrow{ON}, \overrightarrow{OA}) = 2$ donne le volume du parallélépipède et la distance $d(A,(S)) = \frac{2}{\sqrt{3}}$ ; la base $\tilde B$ est orthonormale directe, $P_{\tilde B,B} = P_{B,\tilde B}^{\mathrm T}$, et $(S)$ a pour équation $z=0$ dans $(O,\tilde B)$ ; la projection orthogonale sur $(S)$ a pour matrice $Q = P_{B,\tilde B} R P_{\tilde B,B}$, symétrique, diagonalisable, de valeurs propres 0 et 1. Trajectoires orthogonales : lorsque $y' \neq 0$, remplacer $y'$ par $-1/y'$ dans l'équation différentielle de la famille (orthogonalité des tangentes, produit des pentes $=-1$) ; pour les droites $y = \lambda x$ on trouve les cercles $x^2+y^2 = \mu$ ; pour les hyperboles équilatères $x^2 - y^2 + \lambda y = 1$, le changement $z = y^2$ ramène à l'équation linéaire $x z' + z = 1 - x^2$, dont l'intégration donne $xz = x - \frac{x^3}{3} + \mu$. Les trajectoires vérifient $x(x^2 + 3y^2 - 3) = 3\mu$.

Méthodes à retenir : binôme de Newton dans $\mathbb{R}[X]$ (Q2) ; degré de $\Phi(P)$ et conséquences sur noyau/image via le théorème du rang (Q6-Q8) ; somme télescopique (Q9) ; base échelonnée en degrés (Q10) ; relation $\Phi(H_i) = H_{i-1}$ et itération (Q12-Q13) ; décomposition d'un polynôme dans la base $(H_i)$ par évaluation des $\Phi^k(P)(0)$ (Q14-Q15) ; « dériver puis éliminer le paramètre » pour l'EDO d'une famille de courbes (Q43, Q55) ; produit vectoriel, produit mixte et distance à un plan (Q23, Q26, Q29-Q30) ; l'inverse d'une matrice orthogonale est sa transposée, changement de base d'une projection (Q35, Q39) ; lecture des valeurs propres d'une projection dans une base où sa matrice est diagonale (Q40) ; étude d'une courbe paramétrée par symétries puis tableau de variations (Q49-Q50) ; substitution $y' \mapsto -1/y'$ pour les trajectoires orthogonales (Q44, Q56) ; changement de variable $z = y^2$ pour linéariser (Q57) ; résolution de $xz' + z = f(x)$ par le facteur « $x$ » : $(xz)' = f(x)$ (Q59).

Prérequis à revoir si besoin : endomorphismes en dimension finie (théorème du rang, familles échelonnées) ; produits scalaire/vectoriel/mixte et projection orthogonale ; matrices de passage et matrices orthogonales ; équations différentielles linéaires du premier ordre ; étude de courbes paramétrées (symétries, asymptotes).

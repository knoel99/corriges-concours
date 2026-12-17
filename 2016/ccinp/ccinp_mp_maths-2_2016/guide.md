# CCINP MP — Maths 2 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique de Mathématiques 2 du concours CCINP, filière MP, session 2016 (jeudi 5 mai 2016, 8 h – 12 h, calculatrices autorisées). Le sujet comporte deux exercices et un problème, tous indépendants, soit 31 questions :

- **Exercice I — Informatique (Q I.1 à Q I.5)** : deux algorithmes Python de calcul du pgcd (balayage des diviseurs, algorithme d'Euclide impératif puis récursif), comparaison de leurs coûts sur les nombres de Fibonacci consécutifs, pgcd de trois entiers. Thèmes : division euclidienne, invariant de boucle, récursivité, croissance comparée ;
- **Exercice II (Q II.1 à Q II.3)** : spectre, diagonalisabilité et déterminant d'une matrice réelle $A$ vérifiant $A^3 + A^2 + A = 0$. Thèmes : valeurs propres d'un polynôme de matrice, polynôme annulateur scindé à racines simples, déterminant ;
- **Problème III (Q III.1 à Q III.10)** : questions préliminaires sur les polynômes (Gauss, dérivée logarithmique), interpolation de Hermite (existence, unicité, exemple, formule explicite), puis polynômes de Hermite $H_{n+1} = XH_n - H_n'$ : produit scalaire gaussien, base orthogonale, racines réelles distinctes. Thèmes : théorème de Gauss, formule de Taylor, dimension et injectivité, intégration par parties, familles orthogonales, distance à un sous-espace.

**Difficulté et gestion du temps** : 4 h pour 31 questions. L'Exercice I est rapide si le Python est maîtrisé (viser 30–40 min) ; l'Exercice II est un exercice de cours direct (30 min) ; le Problème III est le gros morceau (environ 2 h), à aborder dans l'ordre : III.1–III.3 d'abord, puis III.6–III.9, et finir par III.4–III.5 et III.10. **Questions abordables à ne pas manquer** : I.2, I.4, I.5 (code immédiat), I.3.c (croissance comparée), II.1–II.3, III.1, III.2, III.3.c, III.6, III.7, III.9.c, III.9.d.

**Limite de la source** : l'extraction texte de l'énoncé laisse quelques caractères de contrôle à la place d'exposants (notamment dans la définition de $Q_i$ en III.5) ; la lecture retenue ($Q_i$ carré du polynôme de Lagrange) est imposée par les questions III.5.a à III.5.c et signalée dans la revue. Aucune figure dans le sujet.

## Exercice I — Informatique : deux algorithmes de pgcd

**Rappel de cours.** Division euclidienne : $a = bq + r$ avec $0 \leq r < b$ ; en Python, `q, r = divmod(a, b)` ou `r = a % b`. Invariant de l'algorithme d'Euclide : $\operatorname{pgcd}(a,b) = \operatorname{pgcd}(b, r)$ car les diviseurs communs de $a$ et $b$ sont exactement ceux de $b$ et $r$. Une fonction récursive a besoin d'un cas d'arrêt ; la boucle `for k in range(1, min(a,b) + 1)` parcourt les entiers de $1$ à $\min(a,b)$ inclus. Croissance comparée : pour $\varphi > 1$, $\varphi^n$ l'emporte sur tout polynôme en $n$.

### Q I.1
> [!INDICATION]
> Parcourir tous les entiers de $1$ à $\min(a,b)$ et retenir le dernier qui divise à la fois $a$ et $b$.

> [!INDICATION]
> Pour justifier que le résultat est bien le pgcd : tout diviseur commun est inférieur ou égal à $\min(a,b)$, donc il a été testé.

#### Solution
```python
def gcd(a, b):
    """Données : a et b deux entiers naturels non nuls.
    Résultat : le pgcd de a et b, en parcourant les entiers de 1 à min(a, b)
    et en retenant le dernier qui divise à la fois a et b."""
    pgcd = 1
    for k in range(1, min(a, b) + 1):
        if a % k == 0 and b % k == 0:
            pgcd = k
    return pgcd
```
Tout diviseur commun de $a$ et $b$ divise $\min(a,b)$, donc est de la forme examinée : le dernier entier retenu est bien le plus grand diviseur commun. `gcd(3705, 513)` renvoie $57$ (car $3705 = 57 \times 65$ et $513 = 57 \times 9$).

> [!METHODE]
> Pour un algorithme de « recherche du dernier élément qui convient », initialiser la réponse avec le premier candidat (ici 1, qui divise toujours), puis la mettre à jour à chaque succès : on obtient le maximum cherché sans test de maximalité.

### Q I.2
> [!INDICATION]
> Traduire directement la boucle `while` de `euclide` en récursivité : le cas d'arrêt est $b = 0$, et le cas général remplace $(a, b)$ par $(b, a \bmod b)$.

#### Solution
```python
def euclide_rec(a, b):
    """Données : a et b deux entiers naturels.
    Résultat : le pgcd de a et b, par l'algorithme d'Euclide récursif."""
    if b == 0:
        return a
    return euclide_rec(b, a % b)
```
L'invariant $\operatorname{pgcd}(a,b) = \operatorname{pgcd}(b, a \bmod b)$ assure la correction ; la suite des restes strictement décroît, donc les appels récursifs terminent.

> [!PIEGE]
> Ne pas oublier le cas d'arrêt `b == 0` : sans lui, l'appel récursif boucle indéfiniment (ou dépasse la profondeur de récursion).

### Q I.3.a
> [!INDICATION]
> Dérouler la boucle `while v != 0` de `euclide` sur $(u,v) = (8,5)$ : à chaque tour, écrire la division euclidienne $u = qv + r$.

#### Solution
Les couples $(u,v)$ successifs sont $(8,5)$, $(5,3)$, $(3,2)$, $(2,1)$, $(1,0)$, et les divisions euclidiennes effectuées sont :

$$8 = 1 \times 5 + 3$$
$$5 = 1 \times 3 + 2$$
$$3 = 1 \times 2 + 1$$
$$2 = 2 \times 1 + 0$$

La fonction renvoie alors $u = 1$ :

$$\boxed{\operatorname{pgcd}(F_6, F_5) = \operatorname{pgcd}(8, 5) = 1 \text{, en 4 divisions}}$$

### Q I.3.b
> [!INDICATION]
> La relation de récurrence $F_{n+2} = F_{n+1} + F_n$, jointe à $0 < F_n < F_{n+1}$ pour $n \geq 2$, donne directement le quotient et le reste de la division de $F_{n+2}$ par $F_{n+1}$.

> [!INDICATION]
> Chaque division de l'algorithme d'Euclide fait diminuer l'indice de 1 : compter les divisions de $(F_{n+2}, F_{n+1})$ jusqu'au couple final $(F_3, F_2) = (2,1)$.

#### Solution
Pour $n \geq 2$, la division euclidienne de $F_{n+2}$ par $F_{n+1}$ a pour quotient $1$ et pour reste $F_n$ :

$$F_{n+2} = 1 \times F_{n+1} + F_n$$

Chaque tour de boucle remplace $(F_{k+2}, F_{k+1})$ par $(F_{k+1}, F_k)$ au prix d'une division, jusqu'à $(F_3, F_2) = (2,1)$ qui exige encore une division ($2 = 2 \times 1 + 0$). Au total :

$$\boxed{u_n = n}$$

> [!METHODE]
> Les couples de Fibonacci consécutifs sont le pire cas de l'algorithme d'Euclide (quotient toujours égal à 1) : c'est le point de départ classique pour borner le nombre de divisions.

### Q I.3.c
> [!INDICATION]
> La fonction `gcd` teste tous les entiers de $1$ à $\min(a,b) = F_{n+1}$ : le nombre $v_n$ de tests est de l'ordre de $F_{n+1}$.

> [!INDICATION]
> Utiliser l'équivalent $F_n \sim \varphi^n/\sqrt5$ pour comparer $n$ et $F_{n+1}$ : une exponentielle de base $> 1$ l'emporte sur $n$.

#### Solution
La fonction `gcd` examine tous les entiers $k$ de $1$ à $\min(F_{n+2}, F_{n+1}) = F_{n+1}$ (un test de divisibilité par entier ; si l'on compte séparément les deux restes $a \bmod k$ et $b \bmod k$, on obtient $2F_{n+1}$, et la conclusion est inchangée) :

$$v_n = F_{n+1} \underset{+\infty}{\sim} \frac{\varphi^{n+1}}{\sqrt{5}}$$

où $\varphi = \frac{1+\sqrt5}{2}$. Par conséquent :

$$\frac{u_n}{v_n} = \frac{n}{F_{n+1}} \underset{+\infty}{\sim} \frac{n\sqrt5}{\varphi^{n+1}} \xrightarrow[n \to +\infty]{} 0$$

$$\boxed{u_n = o(v_n)}$$

L'algorithme d'Euclide demande $n$ divisions là où le balayage naïf en demande environ $\varphi^{n+1}/\sqrt5$ : son avantage est exponentiel.

### Q I.4
> [!INDICATION]
> Deux approches : récursivité directe (cas $n = 0$ et $n = 1$, puis somme des deux appels précédents), ou boucle avec deux variables auxiliaires qui « glissent » le long de la suite.

#### Solution
```python
def fibo(n):
    """Donnée : n un entier naturel.
    Résultat : le nombre de Fibonacci F_n."""
    if n == 0:
        return 0
    a, b = 0, 1
    for k in range(2, n + 1):
        a, b = b, a + b
    return b
```
`fibo(6)` renvoie $8$. La version récursive naïve (`fibo(n-1) + fibo(n-2)`) convient aussi mais a un coût exponentiel : préférer la version itérative.

> [!PIEGE]
> L'affectation simultanée `a, b = b, a + b` calcule l'ancien couple : écrire `a = b; b = a + b` à la place produirait une suite fausse.

### Q I.5
> [!INDICATION]
> Le pgcd de trois entiers est le pgcd du pgcd des deux premiers et du troisième : réutiliser `euclide` deux fois.

#### Solution
```python
def gcd_trois(a, b, c):
    """Résultat : le pgcd de trois entiers naturels non nuls."""
    return euclide(euclide(a, b), c)
```
Les diviseurs communs à $a$, $b$, $c$ sont exactement les diviseurs communs à $\operatorname{pgcd}(a,b)$ et à $c$. Ainsi `gcd_trois(18, 30, 12)` renvoie `euclide(euclide(18, 30), 12) = euclide(6, 12) = 6`.

## Exercice II — Une matrice annulée par $X^3 + X^2 + X$

**Rappel de cours.** Si $P \in \mathbb{K}[X]$ et $A \in M_n(\mathbb{K})$, et si $\lambda$ est valeur propre de $A$ de vecteur propre $v$, alors $P(\lambda)$ est valeur propre de $P(A)$ de vecteur propre $v$ (ici $P(A) = 0$, donc $P(\lambda) = 0$). Un endomorphisme est diagonalisable si et seulement s'il admet un polynôme annulateur scindé à racines simples. $\det(A^k) = (\det A)^k$.

### Q II.1
> [!INDICATION]
> Si $\lambda$ est valeur propre de $A$ de vecteur propre $v \neq 0$, appliquer $A^3 + A^2 + A = 0$ à $v$.

> [!INDICATION]
> Résoudre $\lambda^3 + \lambda^2 + \lambda = 0$ : factoriser par $\lambda$, puis reconnaître les racines de $X^2 + X + 1$ (discriminant $-3$, ou $j = e^{2i\pi/3}$).

#### Solution
De $(\lambda^3 + \lambda^2 + \lambda) v = 0$ avec $v \neq 0$ :

$$\lambda^3 + \lambda^2 + \lambda = 0$$
$$\lambda(\lambda^2 + \lambda + 1) = 0$$

Les racines sont $0$ et les deux racines de $X^2 + X + 1$ :

$$j = -\frac{1}{2} + i\frac{\sqrt3}{2}$$
$$\boxed{\operatorname{Sp}(A) \subset \left\{0,\ j,\ \bar j\right\}}$$

### Q II.2
> [!INDICATION]
> Trouver un polynôme annulateur de $A$ qui soit scindé à racines simples (le polynôme de l'énoncé convient, une fois factorisé sur $\mathbb{C}$).

#### Solution
$P(X) = X^3 + X^2 + X = X(X - j)(X - \bar j)$ est scindé à racines simples et annule $A$ ; le critère de diagonalisabilité donne :

$$\boxed{A \text{ est diagonalisable dans } M_n(\mathbb{C})}$$

> [!METHODE]
> Dès qu'un polynôme annulateur est scindé à racines simples, la matrice est diagonalisable et son spectre est inclus dans ses racines : c'est le réflexe « polynôme annulateur → spectre → diagonalisabilité ».

### Q II.3
> [!INDICATION]
> $A$ inversible permet de simplifier : factoriser $A(A^2 + A + I_n) = 0$ et multiplier par $A^{-1}$.

> [!INDICATION]
> En déduire une puissance de $A$ égale à $I_n$ (penser à $A^3 - I_n$), puis passer au déterminant.

#### Solution
De $A(A^2 + A + I_n) = 0$ et $A$ inversible :

$$A^2 + A + I_n = 0$$

Alors $(A - I_n)(A^2 + A + I_n) = 0$, soit :

$$A^3 - I_n = 0$$

Donc $A^3 = I_n$, d'où $(\det A)^3 = \det(A^3) = 1$. Comme $A$ est réelle, $\det A \in \mathbb{R}$, et la seule racine réelle de $X^3 = 1$ est $1$ :

$$\boxed{\det A = 1}$$

> [!PIEGE]
> Ne pas conclure $\det A = \pm 1$ : l'équation $(\det A)^3 = 1$ n'a qu'une racine réelle, qui est $1$. (L'argument « produit des valeurs propres de module 1 » ne donne que $|\det A| = 1$.)

## Problème III — Interpolation de Hermite et polynômes de Hermite

**Rappel de cours.** Théorème de Gauss : si $P$ divise $QR$ et si $P \wedge Q = 1$, alors $P \mid R$. Formule de Taylor polynomiale en $a$ : $P(X) = \sum_k \frac{P^{(k)}(a)}{k!}(X-a)^k$. Dimension de $\mathbb{R}_n[X]$ : $n+1$ ; en dimension finie, une application linéaire injective entre espaces de même dimension est bijective. Intégration par parties : $\int u v' = [uv] - \int u' v$, les termes de bord étant nuls ici car $f(x) = \frac{1}{\sqrt{2\pi}} e^{-x^2/2}$ décroît exponentiellement. Produit scalaire sur $\mathbb{R}[X]$ : $\langle P \mid Q \rangle = \int_{-\infty}^{+\infty} P Q f$.

**Première partie — questions préliminaires.**

### Q III.1.a
> [!INDICATION]
> Par l'absurde : si $P$ et $Q$ ne sont pas premiers entre eux, ils admettent un diviseur commun $D$ non constant.

> [!INDICATION]
> $D \in \mathbb{C}[X]$ de degré $\geq 1$ admet une racine complexe (d'Alembert-Gauss), qui est alors racine commune de $P$ et $Q$ : contradiction.

#### Solution
Si $P$ et $Q$ ne sont pas premiers entre eux, il existe $D \in \mathbb{C}[X]$ de degré $\geq 1$ divisant $P$ et $Q$. Par d'Alembert-Gauss, $D$ admet une racine $\alpha \in \mathbb{C}$, racine commune de $P$ et $Q$ — contradiction avec l'hypothèse. Donc $P \wedge Q = 1$.

### Q III.1.b
> [!INDICATION]
> Écrire $R = P S$ (car $P \mid R$), puis appliquer le théorème de Gauss à $Q \mid P S$ avec $P \wedge Q = 1$.

#### Solution
$R = P S$ et $Q \mid PS$ avec $P \wedge Q = 1$ : par le théorème de Gauss, $Q \mid S$, soit $S = Q T$ et $R = P Q T$. Donc :

$$\boxed{PQ \mid R}$$

### Q III.2
> [!INDICATION]
> Récurrence sur $n$ ; pour l'hérédité, isoler le dernier facteur : $P = P_n R$ avec $R = \prod_{i=1}^{n-1} P_i$, et dériver ce produit.

> [!INDICATION]
> Le point clé est la « dérivée logarithmique » d'un produit : $\frac{(\prod P_i)'}{\prod P_i} = \sum \frac{P_i'}{P_i}$.

#### Solution
Initialisation ($n=1$) : $Q = P_1'/P_1$. Hérédité : $P' = P_n' R + P_n R'$ donne

$$Q = \frac{P'}{P} = \frac{P_n'}{P_n} + \frac{R'}{R}$$

et par hypothèse de récurrence $\frac{R'}{R} = \sum_{i=1}^{n-1} \frac{P_i'}{P_i}$, d'où :

$$\boxed{Q = \frac{P'}{P} = \sum_{i=1}^{n} \frac{P_i'}{P_i}}$$

> [!METHODE]
> La dérivée logarithmique transforme un produit en somme : c'est l'outil standard pour dériver un produit de nombreux facteurs (et pour les polynômes de Lagrange en III.5.a).

**Deuxième partie — interpolation de Hermite.**

### Q III.3.a
> [!INDICATION]
> Écrire la formule de Taylor de $P$ en $a$ ; les deux premiers termes sont nuls par hypothèse.

#### Solution
$P(X) = \sum_{k \geq 0} \frac{P^{(k)}(a)}{k!}(X-a)^k$, et si $P(a) = P'(a) = 0$, il existe $S \in \mathbb{R}[X]$ tel que :

$$P(X) = (X - a)^2 S(X)$$

c'est-à-dire $(X - a)^2 \mid P$.

### Q III.3.b
> [!INDICATION]
> $\phi$ est linéaire ; comparer les dimensions des deux espaces (égales à $2p$), il suffit donc de montrer l'injectivité.

> [!INDICATION]
> Si $P(x_i) = P'(x_i) = 0$ pour tout $i$, alors chaque $(X-x_i)^2$ divise $P$ (III.3.a) ; ces facteurs sont deux à deux premiers entre eux (III.1.a) donc leur produit de degré $2p$ divise $P$ (III.1.b itéré), ce qui force $P = 0$.

#### Solution
$\phi$ est linéaire (évaluation et dérivation). $\dim \mathbb{R}_{2p-1}[X] = 2p = \dim \mathbb{R}^{2p}$. Si $P \in \ker \phi$, alors $(X-x_i)^2 \mid P$ pour tout $i$ ; les $(X-x_i)^2$ étant deux à deux premiers entre eux (les $x_i$ sont distincts, III.1.a), leur produit divise $P$ (III.1.b itéré) :

$$\prod_{i=1}^{p} (X - x_i)^2 \ \Big|\ P$$

Ce produit est de degré $2p > \deg P$, donc $P = 0$ : $\phi$ est injective, donc bijective entre espaces de même dimension finie.

> [!METHODE]
> Pour montrer qu'une application linéaire entre espaces de même dimension finie est bijective, il suffit de montrer qu'elle est injective (ou surjective) : le théorème du rang fait le reste.

### Q III.3.c
> [!INDICATION]
> C'est exactement la bijectivité de $\phi$ appliquée au vecteur des données $(a_1, \dots, a_p, b_1, \dots, b_p)$.

#### Solution
Le vecteur $(a_1, \dots, a_p, b_1, \dots, b_p) \in \mathbb{R}^{2p}$ admet un unique antécédent par $\phi$ : il existe un unique $H \in \mathbb{R}_{2p-1}[X]$ tel que $H(x_i) = a_i$ et $H'(x_i) = b_i$ pour tout $i$.

### Q III.4
> [!INDICATION]
> Poser $H = aX^3 + bX^2 + cX + d$ et écrire les quatre équations linéaires en $a, b, c, d$ (matrice $4 \times 4$, inversion à la calculatrice autorisée par l'énoncé).

> [!INDICATION]
> Combiner les équations pour éliminer : différence et somme des deux équations de $H'$, puis différence des deux équations de $H$.

#### Solution
Les conditions $H(-1) = 1$, $H(1) = 0$, $H'(-1) = -1$, $H'(1) = 2$ donnent :

$$
\begin{pmatrix}
-1 & 1 & -1 & 1 \\
1 & 1 & 1 & 1 \\
3 & -2 & 1 & 0 \\
3 & 2 & 1 & 0
\end{pmatrix}
\begin{pmatrix} a \\ b \\ c \\ d \end{pmatrix}
=
\begin{pmatrix} 1 \\ 0 \\ -1 \\ 2 \end{pmatrix}
$$

La résolution donne $b = \frac34$, $a = \frac12$, $c = -1$, $d = -\frac14$ :

$$\boxed{H(X) = \frac{1}{2}X^3 + \frac{3}{4}X^2 - X - \frac{1}{4}}$$

### Q III.5.a
> [!INDICATION]
> $Q_i$ est le carré du $i$-ème polynôme de Lagrange $L_i$ : commencer par évaluer $L_i$ en $x_k$ (delta de Kronecker).

> [!INDICATION]
> Pour $Q_i'$, appliquer III.2 à $L_i$ (dérivée logarithmique égale à la somme des $\frac{1}{X-x_j}$), puis utiliser $Q_i' = 2 L_i L_i'$.

#### Solution
Avec $L_i(X) = \prod_{\substack{j=1\\ j\neq i}}^{p} \frac{X - x_j}{x_i - x_j}$ et $Q_i = L_i^{\,2}$ : $L_i(x_k) = \delta_{ik}$, donc :

$$Q_i(x_k) = \delta_{ik}$$

III.2 appliqué à $L_i$ donne $\frac{L_i'}{L_i} = \sum_{\substack{j=1\\ j\neq i}}^{p} \frac{1}{X - x_j}$. Comme $Q_i' = 2 L_i L_i'$ :

$$Q_i'(x_k) = 0 \qquad (k \neq i)$$

car $L_i(x_k) = 0$, et en $x_i$ où $L_i(x_i) = 1$ :

$$\boxed{Q_i'(x_i) = 2 \sum_{\substack{j=1\\ j\neq i}}^{p} \frac{1}{x_i - x_j}}$$

> [!PIEGE]
> Le facteur 2 vient du carré : $Q_i = L_i^2$ et non $L_i$. C'est lui qui annule $Q_i'(x_k)$ pour $k \neq i$ (double racine), condition indispensable à la formule de III.5.b.

### Q III.5.b
> [!INDICATION]
> Vérifier les $2p$ conditions d'interpolation : en $x_k$, seul $Q_k$ ne s'annule pas parmi les $Q_i(x_k)$, ce qui donne $P(x_k) = a_k$.

> [!INDICATION]
> Pour la dérivée, dériver le produit $A_i Q_i$ ; en $x_k$, les termes $i \neq k$ meurent deux fois ($Q_i$ et $Q_i'$ nuls d'après III.5.a), et le terme $k$ se simplifie en $b_k$.

#### Solution
Avec $A_i(X) = \bigl(1 - Q_i'(x_i)(X - x_i)\bigr) a_i + (X - x_i) b_i$ et $P = \sum_i A_i Q_i$ (degré $\leq 2p-1$) :

$$P(x_k) = A_k(x_k)$$
$$P(x_k) = a_k$$

Pour la dérivée, $P' = \sum_i (A_i' Q_i + A_i Q_i')$ avec $A_i' = b_i - a_i Q_i'(x_i)$ ; en $x_k$ les termes $i \neq k$ s'annulent (III.5.a), donc :

$$P'(x_k) = A_k'(x_k) Q_k(x_k) + A_k(x_k) Q_k'(x_k)$$
$$P'(x_k) = b_k - a_k Q_k'(x_k) + a_k Q_k'(x_k)$$
$$P'(x_k) = b_k$$

Par unicité (III.3.c), $P$ est le polynôme d'interpolation de Hermite.

### Q III.5.c
> [!INDICATION]
> Appliquer la formule de III.5.b avec $p = 2$, $x_1 = -1$, $x_2 = 1$ : calculer $Q_1$, $Q_2$ et les $Q_i'(x_i)$ grâce à III.5.a.

#### Solution
$L_1 = \frac{1-X}{2}$, $L_2 = \frac{X+1}{2}$, donc $Q_1 = \frac{(1-X)^2}{4}$, $Q_2 = \frac{(X+1)^2}{4}$, et $Q_1'(x_1) = \frac{2}{x_1-x_2} = -1$, $Q_2'(x_2) = \frac{2}{x_2-x_1} = 1$. D'où :

$$P = Q_1 + 2(X-1) Q_2$$
$$P = \frac{(1-X)^2}{4} + \frac{(X-1)(X+1)^2}{2}$$
$$P = \frac{2X^3 + 3X^2 - 4X - 1}{4}$$

$$\boxed{P(X) = \frac{1}{2}X^3 + \frac{3}{4}X^2 - X - \frac{1}{4}}$$

On retrouve bien le polynôme de III.4.

**Troisième partie — polynômes de Hermite.**

**Rappel de cours.** Produit scalaire usuel sur $\mathbb{R}[X]$ pondéré par la gaussienne $f(x) = \frac{1}{\sqrt{2\pi}} e^{-x^2/2}$ : $\langle P \mid Q \rangle = \int_{-\infty}^{+\infty} P(x)Q(x) f(x)\, dx$, avec $\int_{-\infty}^{+\infty} f = 1$. Intégration par parties ; $f' = -x f$. Famille orthogonale, base orthogonale, distance à un sous-espace = norme de la composante orthogonale.

### Q III.6
> [!INDICATION]
> Récurrence sur $n$ : $XH_n$ est unitaire de degré $n+1$, et $H_n'$ est de degré au plus $n-1$, donc la différence reste unitaire de degré $n+1$.

#### Solution
$H_0 = 1$ est unitaire de degré $0$. Si $H_n$ est unitaire de degré $n$, alors $XH_n$ est unitaire de degré $n+1$ et $\deg H_n' \leq n-1$, donc $H_{n+1} = XH_n - H_n'$ est unitaire de degré $n+1$.

### Q III.7
> [!INDICATION]
> Récurrence en dérivant la relation de définition $H_{n+2} = XH_{n+1} - H_{n+1}'$ : le terme $XH_{n+1}'$ fait apparaître $H_n$ via l'hypothèse de récurrence.

#### Solution
Initialisation : $H_1 = X$, donc $H_1' = 1 = 1 \times H_0$. Hérédité : si $H_{n+1}' = (n+1)H_n$, alors $H_{n+1}'' = (n+1)H_n'$ et :

$$H_{n+2}' = H_{n+1} + XH_{n+1}' - H_{n+1}''$$
$$H_{n+2}' = H_{n+1} + (n+1)(XH_n - H_n')$$
$$H_{n+2}' = (n+2)H_{n+1}$$

$$\boxed{H_{n+1}' = (n+1) H_n \quad \text{pour tout } n \in \mathbb{N}}$$

> [!METHODE]
> C'est l'analogue polynomial de la dérivée de $x^n$ : $H_n$ se comporte comme $X^n$ pour la dérivation ($H_n^{(n)} = n!$), ce qui servira en III.9.c.

### Q III.8.a
> [!INDICATION]
> Un polynôme est négligeable devant $e^{x^2/4}$ à l'infini : dominer $|PQ| f$ par $C e^{-x^2/4}$, qui est intégrable sur $\mathbb{R}$.

#### Solution
$|P(x)Q(x)| \leq C e^{x^2/4}$ pour $|x|$ assez grand (croissance comparée), donc $|P(x)Q(x)| f(x) \leq C' e^{-x^2/4}$ au voisinage de $\pm\infty$ ; comme $e^{-x^2/4}$ est intégrable sur $\mathbb{R}$ et $PQf$ est continue, l'intégrale converge.

### Q III.8.b
> [!INDICATION]
> Bilinéarité et symétrie : évidentes. Positivité : évidente. Caractère défini : une intégrale nulle de fonction continue positive implique fonction nulle, et $f > 0$.

#### Solution
$\langle P \mid P \rangle = \int P^2 f \geq 0$. Si $\langle P \mid P \rangle = 0$, alors $P^2 f$, continue positive et d'intégrale nulle, est identiquement nulle ; comme $f > 0$ sur $\mathbb{R}$, $P = 0$. C'est bien un produit scalaire sur $\mathbb{R}[X]$.

### Q III.9.a
> [!INDICATION]
> Montrer d'abord l'étape de récurrence $\langle P \mid H_{n+1} \rangle = \langle P' \mid H_n \rangle$ : intégrer par parties le terme $\langle P \mid H_n' \rangle$ en utilisant $f' = -x f$ (les termes de bord sont nuls).

> [!INDICATION]
> Itérer cette égalité pour faire monter l'ordre de dérivation de $P$ jusqu'à $n$.

#### Solution
Intégration par parties avec $f' = -xf$ (termes de bord nuls car $f$ décroît exponentiellement) :

$$\langle P \mid H_n' \rangle = -\langle P' \mid H_n \rangle + \langle XP \mid H_n \rangle$$

Comme $H_{n+1} = XH_n - H_n'$ :

$$\langle P \mid H_{n+1} \rangle = \langle XP \mid H_n \rangle - \langle P \mid H_n' \rangle = \langle P' \mid H_n \rangle$$

Par récurrence :

$$\boxed{\langle P \mid H_n \rangle = \langle P^{(n)} \mid H_0 \rangle = \int_{-\infty}^{+\infty} P^{(n)}(x) f(x)\, \mathrm{d}x}$$

> [!METHODE]
> L'IPP avec la gaussienne ($f' = -xf$) fait « monter » la dérivée d'un facteur d'un côté et baisser la complexité de $H_n$ de l'autre : c'est le mécanisme central de toute la partie III.9–III.10.

### Q III.9.b
> [!INDICATION]
> Orthogonalité : pour $i < j$, utiliser III.9.a, qui fait dériver $H_i$ $j$ fois — trop pour un polynôme de degré $i$.

> [!INDICATION]
> Liberté par degrés échelonnés (III.6), puis dimension : $n+1$ vecteurs dans $\mathbb{R}_n[X]$ de dimension $n+1$.

#### Solution
Pour $i < j$ : $\langle H_i \mid H_j \rangle = \langle H_i^{(j)} \mid H_0 \rangle = 0$ car $\deg H_i = i < j$. La famille est orthogonale, donc libre (vecteurs non nuls), et de cardinal $n+1 = \dim \mathbb{R}_n[X]$ : c'est une base orthogonale de $\mathbb{R}_n[X]$.

### Q III.9.c
> [!INDICATION]
> Appliquer III.9.a à $P = H_n$ : comme $H_n$ est unitaire de degré $n$, $H_n^{(n)} = n!$, et $\int f = 1$.

#### Solution
$$\|H_n\|^2 = \langle H_n \mid H_n \rangle = \langle H_n^{(n)} \mid H_0 \rangle = n! \int_{-\infty}^{+\infty} f(x)\, \mathrm{d}x$$
$$\|H_n\|^2 = n!$$

$$\boxed{\|H_n\| = \sqrt{n!}}$$

### Q III.9.d
> [!INDICATION]
> Calculer $H_1$, $H_2$, $H_3$ par la relation de définition, puis décomposer $P$ dans cette base en identifiant de tête en tête (degrés décroissants).

> [!INDICATION]
> La distance à $\mathbb{R}_0[X] = \mathrm{Vect}(H_0)$ est la norme de la composante orthogonale à $H_0$ : $d^2 = \sum_{i \geq 1} a_i^2 \|H_i\|^2$ (Pythagore, base orthogonale).

#### Solution
$H_1 = X$, $H_2 = X^2 - 1$, $H_3 = X^3 - 3X$, et :

$$P = 2 H_0 + 4 H_1 + H_2 + H_3$$

$$d^2 = 4^2 \|H_1\|^2 + 1^2 \|H_2\|^2 + 1^2 \|H_3\|^2$$
$$d^2 = 16 \times 1! + 2! + 3! = 24$$

$$\boxed{d = \sqrt{24} = 2\sqrt{6}}$$

> [!PIEGE]
> La meilleure approximation de $P$ dans $\mathbb{R}_0[X]$ est la projection orthogonale $\langle P \mid H_0 \rangle H_0 = 2$ (car $\|H_0\|^2 = 1$), pas « le terme constant de $P$ en base canonique » : ici les deux coïncident (2), mais en général non.

### Q III.10.a
> [!INDICATION]
> Appliquer III.9.a à $P = S$ : si $p < n$, dériver $S$ $n$ fois annule $S$.

#### Solution
Si $p < n$, alors $\deg S = p < n$, donc $S^{(n)} = 0$, et :

$$\langle S \mid H_n \rangle = \langle S^{(n)} \mid H_0 \rangle = 0$$

### Q III.10.b
> [!INDICATION]
> Factoriser $H_n$ sur $\mathbb{R}$ : les racines de multiplicité impaire sont exactement $a_1, \dots, a_p$ ; le reste du produit est composé de puissances paires et de quadratiques irréductibles positifs.

> [!INDICATION]
> En déduire $H_n = S V$ avec $V \geq 0$ pointwise, donc $S H_n = S^2 V \geq 0$.

#### Solution
$H_n = \prod_{i=1}^{p} (X - a_i)^{m_i} \times W(X)$ avec $m_i$ impairs et $W$ produit de puissances paires de facteurs linéaires et de quadratiques irréductibles (strictement positifs). Comme $H_n$ est unitaire, il existe $V \in \mathbb{R}[X]$ tel que $H_n = S V$ avec $V(x) \geq 0$ pour tout $x$ (exposants $m_i - 1$ pairs). Alors :

$$S(x) H_n(x) = S(x)^2 V(x) \geq 0 \quad \text{pour tout } x \in \mathbb{R}$$

### Q III.10.c
> [!INDICATION]
> Par l'absurde : si $p < n$, III.10.a donne $\int S H_n f = 0$, ce qui contredit III.10.b (intégrande continu, positif, non identiquement nul).

> [!INDICATION]
> Conclure $p = n$, et comme $\deg H_n = n$, toutes les racines sont réelles et simples.

#### Solution
Si $p < n$, alors $\langle S \mid H_n \rangle = 0$, soit :

$$\int_{-\infty}^{+\infty} S(x) H_n(x) f(x)\, \mathrm{d}x = 0$$

Or $S H_n f$ est continu, positif (III.10.b, $f > 0$), et non identiquement nul ($S H_n$ est un polynôme non nul) : son intégrale est strictement positive, contradiction. Donc $p = n$, et comme $\deg H_n = n$ :

$$\boxed{H_n \text{ admet } n \text{ racines réelles distinctes}}$$

> [!METHODE]
> Le schéma « polynôme orthogonal → racines réelles simples » repose sur l'absurde + signe : si une racine réelle manque (ou est de multiplicité paire), le produit $S H_n$ garde un signe constant, et le produit scalaire $\langle S \mid H_n \rangle$ devrait être à la fois nul (degré) et strictement positif (signe) — la contradiction force toutes les racines à être réelles simples.

## Bilan

**Méthodes à retenir** :

- **Exercice I** : l'algorithme d'Euclide repose sur l'invariant $\operatorname{pgcd}(a,b) = \operatorname{pgcd}(b, a \bmod b)$ et sa version récursive sur un cas d'arrêt ; le balayage naïf coûte $\min(a,b)$ tests. Sur les Fibonacci consécutifs, $u_n = n$ contre $v_n \sim \varphi^{n+1}/\sqrt5$ : $u_n = o(v_n)$ (croissance comparée exponentielle contre polynomiale). En Python : boucle `for` avec `min`, récursivité avec cas d'arrêt, affectation simultanée `a, b = b, a+b`.
- **Exercice II** : « $P(A) = 0$ et $\lambda \in \operatorname{Sp}(A) \Rightarrow P(\lambda) = 0$ » ; polynôme annulateur scindé à racines simples = diagonalisabilité ; $A$ inversible et $A^3+A^2+A = 0 \Rightarrow A^3 = I_n \Rightarrow \det A = 1$ (attention : $X^3 = 1$ n'a qu'une racine réelle).
- **Problème III** : théorème de Gauss et dérivée logarithmique d'un produit (III.2) ; interpolation de Hermite = bijection $\phi : \mathbb{R}_{2p-1}[X] \to \mathbb{R}^{2p}$ (injectivité par $(X-x_i)^2 \mid P$ et degré), formule explicite avec $Q_i = L_i^2$ ; polynômes de Hermite : $H_{n+1}' = (n+1)H_n$, $\langle P \mid H_n \rangle = \langle P^{(n)} \mid H_0 \rangle$ par IPP avec $f' = -xf$, base orthogonale, $\|H_n\|^2 = n!$, distance à un sous-espace par Pythagore, et $n$ racines réelles distinctes par l'absurde sur le signe de $S H_n$.

**Pré-requis à revoir** : division euclidienne et pgcd, récursivité en Python, croissance comparée ; spectre et polynôme annulateur, diagonalisabilité, déterminant ; théorème de Gauss, formule de Taylor, dimension finie et injectivité ; intégration par parties, produits scalaires sur $\mathbb{R}[X]$, familles orthogonales et projection, distance à un sous-espace.

**Questions classiques transposables à d'autres sujets** : I.2 (Euclide récursif), I.3.b–I.3.c (pire cas de Fibonacci et croissance comparée), II.1–II.2 (polynôme annulateur), III.2 (dérivée logarithmique), III.3.b (interpolation, injectivité par degré), III.5 (formule de Hermite), III.9.a (IPP gaussienne), III.10 (racines réelles d'un polynôme orthogonal).

**Limites** : la source extraite comporte des caractères de contrôle à la place de l'exposant 2 de $Q_i$ (III.5) ; la lecture retenue (carré du polynôme de Lagrange, facteur 2 dans $Q_i'(x_i)$) est forcée par III.5.a–III.5.c et détaillée dans la revue. Aucune figure dans le sujet ; aucune valeur non justifiée n'est inventée.

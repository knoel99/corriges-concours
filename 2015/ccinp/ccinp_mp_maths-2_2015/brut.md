# CCINP MP — Maths 2 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique de Mathématiques 2 du concours CCINP, filière MP, session 2015 (durée 4 h, calculatrices autorisées). Le sujet comporte **deux exercices et un problème, tous indépendants** :

- **Exercice I — Informatique** (Q1 à Q6) : écriture d'un entier en base $b$ par divisions euclidiennes successives (fonction `mystere`), terminaison et nombre d'itérations, somme des chiffres décimaux, version récursive ; Python exigé, rédaction et indentation notées.
- **Exercice II — Projection orthogonale** (Q7 à Q9) : $\mathcal{M}_2(\mathbb{R})$ muni du produit scalaire $(A \mid B) = \mathrm{tr}({}^t\!A B)$, base orthonormée du sous-espace $\mathcal{T}$ des matrices triangulaires supérieures et de son orthogonal, projeté orthogonal et distance d'une matrice à $\mathcal{T}$.
- **Problème III — Surjectivité de l'exponentielle** (Q10 à Q30) : montrer que $\exp : \mathcal{M}_n(\mathbb{C}) \to \mathrm{GL}_n(\mathbb{R})$ est surjective. Partie préliminaire : la norme $\|A\| = n\|A\|_\infty$ est une norme d'algèbre et la série $\sum M^k/k!$ converge ; première partie : $\det(\exp M) = e^{\mathrm{tr} M}$ et obstruction pour une matrice de déterminant strictement négatif ; deuxième partie : pour $A \in \mathrm{GL}_3(\mathbb{R})$, construction d'applications $\omega_{ij}$ d'une classe $F$ interpolant $A^n$, d'un morphisme $\gamma : (\mathbb{R},+) \to (\mathrm{GL}_3(\mathbb{C}), \times)$ tel que $\gamma(1) = A$, d'où racines $p$-ièmes de $A$ et matrice $M$ avec $\exp(M) = A$ ; troisième partie : exemple $3 \times 3$ traité complètement.

**Questions abordables à ne pas manquer** : Q1–Q2, Q5–Q9, Q10–Q14, Q17, Q19, Q21–Q22, Q25, Q27–Q28. Les prolongements aux réels (Q23–Q24) et les calculs explicites (Q29–Q30) demandent plus de soin.

## Exercice I — Informatique

### Q1 — I.1
#### Solution

Divisions euclidiennes successives de 21 par 2 : $21 = 2\times 10 + 1$, $10 = 2\times 5 + 0$, $5 = 2\times 2 + 1$, $2 = 2\times 1 + 0$, $1 = 2\times 0 + 1$. Les restes, lus de bas en haut, sont les bits de 21 :

$$\boxed{21 = (10101)_2}$$

### Q2 — I.2
#### Solution

Déroulé de `mystere(256, 10)` : à chaque itération, `c = n % 10`, `t.append(c)`, puis `n = n // 10` :

| $k$ | 1 | 2 | 3 |
|---|---|---|---|
| $c_k$ | 6 | 5 | 2 |
| $t_k$ | `[6]` | `[6, 5]` | `[6, 5, 2]` |
| $n_k$ | 25 | 2 | 0 |

La boucle s'arrête car $n_3 = 0$, et la fonction renvoie la liste construite :

$$\boxed{\mathrm{mystere}(256, 10) = [6, 5, 2]}$$

### Q3 — I.3.a
#### Solution

Si $n_k > 0$, alors $n_{k+1} = \lfloor n_k / 10 \rfloor \leq n_k / 10 < n_k$. La suite $(n_k)$ est donc strictement décroissante tant qu'elle ne vaut pas 0 ; une suite strictement décroissante d'entiers naturels est minorée par 0 et ne peut décroître indéfiniment : elle atteint nécessairement 0. La boucle `while` termine.

### Q4 — I.3.b
#### Solution

La division euclidienne de $n_k$ par 10 s'écrit $n_k = 10\, n_{k+1} + c_k$ avec $0 \leq c_k \leq 9$, d'où :

$$n_{k+1} \leq \frac{n_k}{10}$$

Par récurrence, pour tout $k \in \llbracket 0, p \rrbracket$ :

$$n_k \leq \frac{n}{10^k}$$

La boucle ayant été exécutée $p$ fois, on a $n_{p-1} \geq 1$ (sinon la $p$-ième itération n'aurait pas eu lieu), donc $1 \leq n / 10^{p-1}$, c'est-à-dire $10^{p-1} \leq n$, et finalement :

$$\boxed{p \leq 1 + \log_{10}(n)}$$

Comme $p$ est entier, $p \leq \lfloor \log_{10} n \rfloor + 1$ : $p$ est au plus le nombre de chiffres de l'écriture décimale de $n$.

*N.B.* : la ligne de l'énoncé « $n_k \leq 10\, n_{k+1}$ » est illisible dans la source textuelle ; c'est la relation $n_k = 10 n_{k+1} + c_k \geq 10 n_{k+1}$, équivalente à $n_{k+1} \leq n_k/10$, qui fournit la majoration de $p$.

### Q5 — I.4
#### Solution

```python
def somme_chiffres(n):
    """Données : n un entier naturel
       Résultat : la somme des chiffres de l'écriture décimale de n"""
    t = mystere(n, 10)   # chiffres de n en base 10, de droite à gauche
    s = 0
    for c in t:
        s = s + c
    return s
```

On obtient bien `somme_chiffres(256) = 6 + 5 + 2 = 13`.

### Q6 — I.5
#### Solution

```python
def somme_rec(n):
    """Données : n un entier naturel
       Résultat : la somme des chiffres de l'écriture décimale de n (récursif)"""
    if n == 0:
        return 0
    return (n % 10) + somme_rec(n // 10)
```

`somme_rec(256) = 6 + somme_rec(25) = 6 + 5 + somme_rec(2) = 6 + 5 + 2 + somme_rec(0) = 13`. La récursion termine car $n \texttt{//} 10 < n$ dès que $n \geq 1$.

## Exercice II — Projection orthogonale

### Q7 — II.1
#### Solution

$${}^t\!A\, A' = \begin{pmatrix} aa' + cc' & ab' + cd' \\ ba' + dc' & bb' + dd' \end{pmatrix}$$

donc, par définition du produit scalaire canonique $(A \mid A') = \mathrm{tr}({}^t\!A\, A')$ :

$$\boxed{(A \mid A') = aa' + bb' + cc' + dd'}$$

### Q8 — II.2
#### Solution

Pour la base canonique $(E_{ij})$ de $\mathcal{M}_2(\mathbb{R})$, on a ${}^t\!E_{ij} E_{kl} = \delta_{ik} E_{jl}$, donc $(E_{ij} \mid E_{kl}) = \delta_{ik}\,\delta_{jl}$ : la base canonique est orthonormée.

Le sous-espace $\mathcal{T}$ des matrices triangulaires supérieures vaut $\mathrm{Vect}(E_{11}, E_{12}, E_{22})$, donc une base orthonormée de $\mathcal{T}$ est $(E_{11}, E_{12}, E_{22})$. Enfin $B \in \mathcal{T}^{\perp}$ équivaut à $(B \mid E_{11}) = (B \mid E_{12}) = (B \mid E_{22}) = 0$, soit $b_{11} = b_{12} = b_{22} = 0$, d'où :

$$\boxed{\mathcal{T}^{\perp} = \mathrm{Vect}(E_{21})}$$

et une base orthonormée de $\mathcal{T}^{\perp}$ est $(E_{21})$.

### Q9 — II.3
#### Solution

On décompose $A = E_{11} + 2E_{12} + 3E_{21} + 4E_{22}$ sur la base canonique orthonormée. Le projeté orthogonal de $A$ sur $\mathcal{T}$ est la composante de $A$ dans $\mathcal{T}$, c'est-à-dire $p_{\mathcal{T}}(A) = E_{11} + 2E_{12} + 4E_{22}$ :

$$\boxed{p_{\mathcal{T}}(A) = \begin{pmatrix} 1 & 2 \\ 0 & 4 \end{pmatrix}}$$

On a $A - p_{\mathcal{T}}(A) = 3E_{21} \in \mathcal{T}^{\perp}$, donc la distance cherchée est $\|A - p_{\mathcal{T}}(A)\| = \|3E_{21}\|$ :

$$\boxed{d(A, \mathcal{T}) = 3}$$

## Problème III — Surjectivité de l'application exponentielle de $\mathcal{M}_n(\mathbb{C})$ vers $\mathrm{GL}_n(\mathbb{R})$

### Partie préliminaire — Norme d'algèbre et série exponentielle

### Q10 — III.1
#### Solution

$\|A\|_\infty = \sup_{1 \leq i,j \leq n} |a_{ij}|$ est une norme sur $\mathcal{M}_n(\mathbb{C})$ ; multiplier par la constante $n > 0$ donne encore une norme, donc $\|A\| = n\|A\|_\infty$ est une norme. Pour $A, B \in \mathcal{M}_n(\mathbb{C})$ et $1 \leq i, j \leq n$ :

$$|(AB)_{ij}| \leq \sum_{k=1}^{n} |a_{ik}|\, |b_{kj}|$$

$$\sum_{k=1}^{n} |a_{ik}|\, |b_{kj}| \leq n\, \|A\|_\infty\, \|B\|_\infty$$

Donc $\|AB\|_\infty \leq n\|A\|_\infty\|B\|_\infty$, et comme $\|AB\| = n\|AB\|_\infty$ et $\|A\|\|B\| = n^2\|A\|_\infty\|B\|_\infty$ :

$$\boxed{\|AB\| \leq \|A\|\, \|B\|}$$

$\|\cdot\|$ est bien une norme d'algèbre.

### Q11 — III.2
#### Solution

$\mathcal{M}_n(\mathbb{C})$ est de dimension finie ($n^2$), donc complet pour toute norme (toutes les normes y sont équivalentes). Si $\sum_k \|A_k\|$ converge, alors pour chaque coefficient $(i, j)$ :

$$\sum_{k} |a^{(k)}_{ij}| \leq \sum_{k} \|A_k\|_\infty$$

et le membre de droite vaut $\frac{1}{n} \sum_k \|A_k\| < +\infty$. Chaque série de coefficients converge donc absolument dans $\mathbb{C}$, donc converge ; la série de matrices converge coefficient par coefficient, donc converge dans $\mathcal{M}_n(\mathbb{C})$.

### Q12 — III.3
#### Solution

La norme étant d'algèbre, on montre par récurrence que $\|M^k\| \leq \|M\|^k$, donc :

$$\sum_{k=0}^{+\infty} \frac{\|M^k\|}{k!} \leq \sum_{k=0}^{+\infty} \frac{\|M\|^k}{k!}$$

$$\sum_{k=0}^{+\infty} \frac{\|M\|^k}{k!} = e^{\|M\|}$$

qui est fini. La série $\sum M^k / k!$ est donc absolument convergente, donc convergente d'après Q11 : on peut définir $\exp(M) = \sum_{k=0}^{+\infty} M^k / k!$.

### Première partie

### Q13 — III.4
#### Solution

Sur $\mathbb{C}$, le polynôme caractéristique de $M$ est scindé, donc $M$ est trigonalisable : il existe $P \in \mathrm{GL}_n(\mathbb{C})$ telle que $T = P^{-1} M P$ soit triangulaire supérieure, de diagonale $\lambda_1, \dots, \lambda_n$ (les valeurs propres de $M$). Alors $M^k = P T^k P^{-1}$ pour tout $k$, donc $\exp(M) = P \exp(T) P^{-1}$ ; d'après le résultat admis, $\exp(T)$ est triangulaire supérieure de diagonale $e^{\lambda_1}, \dots, e^{\lambda_n}$. Ainsi :

$$\det(\exp M) = \prod_{i=1}^{n} e^{\lambda_i}$$

$$\prod_{i=1}^{n} e^{\lambda_i} = e^{\sum_{i=1}^{n} \lambda_i}$$

Or $\sum_{i=1}^n \lambda_i = \mathrm{tr}(T) = \mathrm{tr}(M)$, d'où :

$$\boxed{\det(\exp M) = e^{\mathrm{tr}(M)}}$$

### Q14 — III.5
#### Solution

Développement par rapport à la première colonne :

$$\det A = 3\times(-63 + 55) + (42 - 30)$$

$$\boxed{\det A = -12}$$

qui est strictement négatif.

- Si $B \in \mathcal{M}_3(\mathbb{R})$ vérifiait $B^2 = A$, on aurait $(\det B)^2 = \det A = -12 < 0$, impossible car $\det B \in \mathbb{R}$.
- Si $M \in \mathcal{M}_3(\mathbb{R})$ vérifiait $\exp(M) = A$, alors d'après Q13, $\det A = e^{\mathrm{tr}(M)} > 0$ puisque $\mathrm{tr}(M) \in \mathbb{R}$, ce qui contredit $\det A = -12$.

$$\boxed{\text{Il n'existe ni matrice réelle } B \text{ avec } B^2 = A, \text{ ni matrice réelle } M \text{ avec } \exp(M) = A}$$

### Deuxième partie — La classe $F$ et le morphisme $\gamma$

### Q15 — III.6.a
#### Solution

On remarque que $(-3)^n = 3^n e^{i\pi n}$ et que $n 2^n = n\, 2^n e^{2i\pi n}$ pour $n \in \mathbb{N}$. Posons, pour tout réel $x$ :

$$f(x) = \alpha\, 3^x e^{i\pi x} + \beta\, x\, 2^x e^{2i\pi x}$$

C'est un élément de $F$ (combinaison de $x \mapsto x^0 3^x e^{i\pi x}$ et $x \mapsto x^1 2^x e^{2i\pi x}$, avec $\pi, 2\pi \in \,]0, 2\pi]$). Pour $n \in \mathbb{N}$, comme $e^{i\pi n} = (-1)^n$ et $e^{2i\pi n} = 1$ :

$$\boxed{f(n) = \alpha (-3)^n + \beta\, n\, 2^n}$$

### Q16 — III.6.b
#### Solution

Si $f(x) = \sum \lambda\, x^k \rho^x e^{i\theta x}$ (somme finie), alors :

$$f(x + x_0) = \sum \lambda\, \rho^{x_0} e^{i\theta x_0}\, (x + x_0)^k\, \rho^x e^{i\theta x}$$

Or $(x + x_0)^k$ est un polynôme en $x$ de degré $k \leq 2$, combinaison des $x^j$ pour $j \leq 2$. Donc $x \mapsto f(x + x_0)$ est une combinaison d'applications $x \mapsto x^j \rho^x e^{i\theta x}$ avec $j \in \{0,1,2\}$ : c'est encore un élément de $F$.

### Q17 — III.7.a
#### Solution

En passant au module :

$$\left| n^2 \left(\tfrac{2}{3}\right)^{n} e^{i\theta n} \right| = n^2 \left(\tfrac{2}{3}\right)^{n}$$

et $n^2 (2/3)^n \to 0$ par croissance comparée (une exponentielle de base $< 1$ l'emporte sur tout polynôme), donc la suite $(n^2 (2/3)^n e^{i\theta n})_n$ converge vers 0.

*N.B.* : l'exposant de la source est lisible comme la fraction $\tfrac{2}{3}$ ; c'est la seule lecture qui rende la limite nulle.

### Q18 — III.7.b
#### Solution

Supposons $\alpha n^{k_1} \rho_1^n e^{i\theta_1 n} + \beta n^{k_2} \rho_2^n e^{i\theta_2 n} = 0$ pour tout $n \in \mathbb{N}$, avec $\theta_1 \neq \theta_2$. Quitte à échanger les rôles, on suppose $\rho_1 \leq \rho_2$.

**Cas $\rho_1 < \rho_2$.** On divise par $\rho_2^n$ : le terme $\alpha n^{k_1} (\rho_1/\rho_2)^n e^{i\theta_1 n}$ tend vers 0 (croissance comparée, cf. Q17), donc $\beta n^{k_2} e^{i\theta_2 n} \to 0$ ; comme $|e^{i\theta_2 n}| = 1$, cela force $\beta = 0$. Il reste $\alpha n^{k_1} \rho_1^n e^{i\theta_1 n} = 0$ pour tout $n$, avec $\rho_1^n > 0$, d'où $\alpha = 0$.

**Cas $\rho_1 = \rho_2 = \rho$.** On divise par $\rho^n$ et on prend les modules, ce qui donne pour tout $n$ :

$$|\alpha|\, n^{k_1} = |\beta|\, n^{k_2}$$

Si $k_1 \neq k_2$, par exemple $k_1 < k_2$, alors $|\alpha| = |\beta|\, n^{k_2 - k_1}$ pour tout $n$, ce qui impose $\beta = 0$ (sinon le membre de droite tend vers $+\infty$) puis $\alpha = 0$. Si $k_1 = k_2 = k$, alors $|\alpha| = |\beta|$ et, pour $n \geq 1$, $\alpha e^{i\theta_1 n} + \beta e^{i\theta_2 n} = 0$ ; en écrivant cette égalité en $n = 1$ et $n = 2$ et en éliminant $\beta$, on obtient $\alpha e^{i\theta_1}\left(e^{i\theta_1} - e^{i\theta_2}\right) = 0$. Comme $\theta_1 \neq \theta_2$ avec $\theta_1, \theta_2 \in \,]0, 2\pi]$, on a $e^{i\theta_1} \neq e^{i\theta_2}$, donc $\alpha = 0$ puis $\beta = 0$.

$$\boxed{\alpha = \beta = 0}$$

### Q19 — III.7.c
#### Solution

Si $f, g \in F$ vérifient $f(n) = g(n)$ pour tout $n \in \mathbb{N}$, alors $h = f - g \in F$ vérifie $h(n) = 0$ pour tout $n \in \mathbb{N}$ ; d'après le résultat admis, $h$ est l'application nulle, donc $f = g$.

**Un élément de $F$ est entièrement déterminé par ses valeurs sur $\mathbb{N}$.**

### Q20 — III.8
#### Solution

Par Cayley-Hamilton (ou par la réduction de Jordan de $A$ sur $\mathbb{C}$), chaque coefficient de $A^n$ est combinaison linéaire de suites $n^j \lambda^n$, où $\lambda$ parcourt les valeurs propres de $A$ et où $j$ est strictement inférieur à la taille du bloc de Jordan associé à $\lambda$, donc $0 \leq j \leq 2$ (blocs de taille au plus 3). $A$ étant inversible, $\lambda \neq 0$ ; on écrit $\lambda = \rho e^{i\theta}$ avec $\rho = |\lambda| > 0$ et $\theta \in \,]0, 2\pi]$. Posons $\omega(x) = x^j \rho^x e^{i\theta x} \in F$ ; alors $n^j \lambda^n = n^j \rho^n e^{i\theta n}$ :

$$n^j \lambda^n = \omega(n)$$

Chaque coefficient $(A^n)_{ij}$ s'écrit donc $\omega_{ij}(n)$ avec $\omega_{ij} \in F$ :

$$A^n = \bigl( \omega_{ij}(n) \bigr)_{1 \leq i, j \leq 3}$$

**Discussion selon le nombre de racines de $\chi_A$** :

- **trois racines distinctes** : $A$ est diagonalisable sur $\mathbb{C}$, $A^n = P\, \mathrm{diag}(\lambda_1^n, \lambda_2^n, \lambda_3^n)\, P^{-1}$, seuls des termes en $\lambda_i^n$ interviennent ($j = 0$) ;
- **une racine double et une racine simple** : on divise $X^n$ par $\chi_A$, de reste $a_n X^2 + b_n X + c_n$ (méthode de l'exemple de l'énoncé), et $A^n = a_n A^2 + b_n A + c_n I_3$ ; les termes sont en $\lambda^n$ et $n\lambda^n$ ($j \leq 1$) ;
- **une racine triple** : les termes sont en $\lambda^n$, $n\lambda^n$ et $n^2 \lambda^n$ ($j \leq 2$).

Dans tous les cas $j \leq 2$, donc les 9 applications $\omega_{ij}$ existent dans $F$.

### Q21 — III.9.a
#### Solution

Par construction, $\omega_{ij}(n) = (A^n)_{ij}$ pour tout $n \in \mathbb{N}$, donc $\gamma(0)$ a pour coefficients les $(A^0)_{ij}$ :

$$\gamma(0) = I_3$$

$$\boxed{\gamma(1) = A}$$

### Q22 — III.9.b
#### Solution

Pour $n, m \in \mathbb{N}$, on a $A^{n+m} = A^n A^m$, donc $\gamma(n+m) = \gamma(n)\,\gamma(m)$ :

$$\boxed{\gamma(n + m) = \gamma(n)\, \gamma(m)}$$

### Q23 — III.9.c
#### Solution

Fixons $x \in \mathbb{R}$ et $m \in \mathbb{N}$. Posons $f(u) = \omega_{ij}(u + m)$ et $g(u) = \sum_{k=1}^{3} \omega_{ik}(u)\, \omega_{kj}(m)$. D'après Q16, $f \in F$ ; $g$ est une combinaison linéaire à coefficients constants (les $\omega_{kj}(m)$) d'éléments $\omega_{ik}$ de $F$, donc $g \in F$. Pour $n \in \mathbb{N}$, d'après Q22, $f(n) = \omega_{ij}(n+m)$ n'est autre que $\sum_{k=1}^{3} \omega_{ik}(n)\,\omega_{kj}(m) = g(n)$ :

$$\boxed{f(n) = g(n) \quad \text{pour tout } n \in \mathbb{N}}$$

D'après Q19, $f = g$, ce qui s'écrit coefficient par coefficient $\gamma(x + m) = \gamma(x)\,\gamma(m)$ pour tout $x \in \mathbb{R}$ et $m \in \mathbb{N}$.

### Q24 — III.9.d
#### Solution

Fixons $y \in \mathbb{R}$. Posons $F(x) = \gamma(x + y)$ et $G(x) = \gamma(y)\, \gamma(x)$. Les coefficients de $F$ sont les $\omega_{ij}(x + y)$, éléments de $F$ d'après Q16 ; ceux de $G$ sont les $\sum_k (\gamma(y))_{ik}\,\omega_{kj}(x)$, combinaisons à coefficients constants d'éléments de $F$ : $F$ et $G$ ont leurs coefficients dans $F$. Pour $n \in \mathbb{N}$, d'après Q23 appliqué avec $x = y$ et $m = n$, on a $\gamma(n + y) = \gamma(y + n) = \gamma(y)\,\gamma(n)$, c'est-à-dire :

$$\boxed{F(n) = G(n) \quad \text{pour tout } n \in \mathbb{N}}$$

D'après Q19, $F = G$, c'est-à-dire $\gamma(x + y) = \gamma(y)\, \gamma(x)$ pour tous réels $x, y$. En échangeant les rôles de $x$ et $y$ (et comme $x + y = y + x$) :

$$\boxed{\gamma(x + y) = \gamma(x)\, \gamma(y) \quad \text{pour tous réels } x, y}$$

### Q25 — III.10
#### Solution

D'après Q24, $\gamma(-1)\, \gamma(1) = \gamma(0) = I_3$ et $\gamma(1)\, \gamma(-1) = \gamma(0) = I_3$, donc :

$$\boxed{\gamma(-1) = A^{-1}}$$

Pour $p \in \mathbb{N}^*$, une récurrence immédiate avec Q24 donne $\gamma(1/p)^p = \gamma(p \times \tfrac1p) = \gamma(1) = A$ :

$$\boxed{\gamma\!\left( \tfrac{1}{p} \right)^{p} = A}$$

### Q26 — III.11
#### Solution

Chaque $\omega_{ij}$ est une combinaison finie d'applications $x \mapsto x^k \rho^x e^{i\theta x} = x^k e^{x(\ln \rho + i\theta)}$, qui sont de classe $C^{\infty}$ sur $\mathbb{R}$ : $\gamma$ est dérivable sur $\mathbb{R}$. De la relation $\gamma(t + h) = \gamma(h)\, \gamma(t)$ (Q24), en faisant tendre $h \to 0$ :

$$\gamma'(t) = \gamma'(0)\, \gamma(t)$$

et l'on a $\gamma(0) = I_3$ : $\gamma$ est solution de l'équation différentielle $u'(t) = \gamma'(0)\, u(t)$ avec $u(0) = I_3$. Par unicité de la solution d'un système différentiel linéaire (théorème de Cauchy-Lipschitz), et comme $t \mapsto \exp(t\, \gamma'(0))$ est solution du même problème de Cauchy :

$$\gamma(t) = \exp\!\bigl( t\, \gamma'(0) \bigr)$$

En particulier pour $t = 1$ :

$$\boxed{\exp(\gamma'(0)) = \gamma(1) = A}$$

### Troisième partie — Exemple

### Q27 — III.12
#### Solution

$$XI_3 - A = \begin{pmatrix} X-3 & 0 & -1 \\ -1 & X+1 & 2 \\ 1 & 0 & X-1 \end{pmatrix}$$

En développant par rapport à la deuxième colonne (seul le coefficient $X+1$ y est non nul) :

$$\chi_A(X) = (X+1)\begin{vmatrix} X-3 & -1 \\ 1 & X-1 \end{vmatrix}$$

et le déterminant $2\times 2$ vaut $(X-3)(X-1) + 1 = X^2 - 4X + 4 = (X-2)^2$, d'où :

$$\boxed{\chi_A(X) = (X+1)(X-2)^2}$$

Les valeurs propres sont $-1$ (simple) et $2$ (double). Or :

$$A - 2I_3 = \begin{pmatrix} 1 & 0 & 1 \\ 1 & -3 & -2 \\ -1 & 0 & -1 \end{pmatrix}$$

est de rang 2 (les lignes 1 et 3 sont opposées, les lignes 1 et 2 indépendantes), donc $\dim \ker(A - 2I_3) = 3 - 2 = 1 < 2$ : la valeur propre 2 n'a pas assez de vecteurs propres.

$$\boxed{A \text{ n'est pas diagonalisable}}$$

### Q28 — III.13.a
#### Solution

Méthode du problème : on divise $X^n$ par $\chi_A = (X+1)(X-2)^2$, de reste $a_n X^2 + b_n X + c_n$. En évaluant la relation $X^n = \chi_A Q + a_n X^2 + b_n X + c_n$ en $X = -1$, en $X = 2$, et sa dérivée en $X = 2$ (2 est racine double de $\chi_A$, donc $\chi_A(2) = \chi_A'(2) = 0$) :

- $a_n - b_n + c_n = (-1)^n$
- $4a_n + 2b_n + c_n = 2^n$
- $4a_n + b_n = n 2^{n-1}$

ce qui donne $a_n = \frac{(-1)^n - 2^n + 3n2^{n-1}}{9}$, $b_n = \frac{4\cdot 2^n - 4(-1)^n - 3n2^{n-1}}{9}$, $c_n = \frac{4(-1)^n + 5\cdot 2^n - 6n2^{n-1}}{9}$, et par Cayley-Hamilton :

$$A^n = a_n A^2 + b_n A + c_n I_3$$

Pour passer aux réels, on pose $g(t) = 2^t e^{2i\pi t}$ et, pour $t \in \mathbb{R}$ : $a(t) = \frac{e^{i\pi t} - g(t) + \frac32 t\, g(t)}{9}$, $b(t) = \frac{-4e^{i\pi t} + 4g(t) - \frac32 t\, g(t)}{9}$, $c(t) = \frac{4e^{i\pi t} + 5g(t) - 3t\, g(t)}{9}$, de sorte que $\gamma(t) = a(t) A^2 + b(t) A + c(t) I_3$ vérifie $\gamma(n) = A^n$ pour tout $n \in \mathbb{N}$. D'après Q25, $A^{-1} = \gamma(-1)$. Comme $e^{-i\pi} = -1$ et $g(-1) = 2^{-1} e^{-2i\pi} = \tfrac12$, on trouve $a(-1) = -\tfrac14$, $b(-1) = \tfrac34$, $c(-1) = 0$, donc $\gamma(-1) = \tfrac{3A - A^2}{4}$. Avec $A^2 = \begin{pmatrix} 8 & 0 & 4 \\ 4 & 1 & 1 \\ -4 & 0 & 0 \end{pmatrix}$ :

$$\boxed{A^{-1} = \gamma(-1) = \begin{pmatrix} 1/4 & 0 & -1/4 \\ -1/4 & -1 & -7/4 \\ 1/4 & 0 & 3/4 \end{pmatrix}}$$

### Q29 — III.13.b
#### Solution

D'après Q25, une matrice $B$ telle que $B^2 = A$ est $B = \gamma(\tfrac12)$. On a $e^{i\pi/2} = i$ et $g(\tfrac12) = 2^{1/2} e^{i\pi} = -\sqrt2$, d'où $a(\tfrac12) = \frac{i + \sqrt2/4}{9}$, $b(\tfrac12) = \frac{-4i - 13\sqrt2/4}{9}$, $c(\tfrac12) = \frac{4i - 7\sqrt2/2}{9}$, et $\gamma(\tfrac12) = a(\tfrac12) A^2 + b(\tfrac12) A + c(\tfrac12) I_3$ :

$$\boxed{B = \gamma\!\left( \tfrac12 \right) = \begin{pmatrix} -\frac{5\sqrt2}{4} & 0 & -\frac{\sqrt2}{4} \\ -\frac{\sqrt2}{4} & i & i + \frac{3\sqrt2}{4} \\ \frac{\sqrt2}{4} & 0 & -\frac{3\sqrt2}{4} \end{pmatrix}}$$

et l'on a bien $B^2 = \gamma(\tfrac12)^2 = \gamma(1) = A$ :

$$\boxed{B^2 = A}$$

### Q30 — III.13.c
#### Solution

D'après Q26, une matrice $M$ telle que $\exp(M) = A$ est $M = \gamma'(0)$. Comme $g'(t) = (\ln 2 + 2i\pi) g(t)$ et $\frac{d}{dt}\bigl( t g(t) \bigr) = \bigl(1 + t(\ln 2 + 2i\pi)\bigr) g(t)$, en $t = 0$ (où $g(0) = 1$, $e^0 = 1$) on trouve $a'(0) = \frac{3/2 - \ln 2 - i\pi}{9}$, $b'(0) = \frac{-3/2 + 4\ln 2 + 4i\pi}{9}$, $c'(0) = \frac{-3 + 5\ln 2 + 14i\pi}{9}$, et $M = \gamma'(0) = a'(0) A^2 + b'(0) A + c'(0) I_3$ :

$$\boxed{M = \gamma'(0) = \begin{pmatrix} \frac12 + \ln 2 + 2i\pi & 0 & \frac12 \\ \frac12 & i\pi & \frac12 - \ln 2 - i\pi \\ -\frac12 & 0 & -\frac12 + \ln 2 + 2i\pi \end{pmatrix}}$$

Vérification de cohérence : $\mathrm{tr}(M) = 2\ln 2 + 5i\pi$, donc $e^{\mathrm{tr}(M)} = 4 e^{5i\pi} = -4 = \det A$ (Q13). Et l'on a bien :

$$\boxed{\exp(M) = A}$$

## Bilan

- **Exercice I** : la fonction `mystere(n, b)` renvoie les chiffres de $n$ en base $b$ de droite à gauche ; terminaison par décroissance stricte de $n_k$ ; nombre d'itérations $p \leq \lfloor \log_{10} n \rfloor + 1$ (Q1–Q4) ; somme des chiffres itérative (Q5) ou récursive (Q6).
- **Exercice II** : sur $\mathcal{M}_2(\mathbb{R})$ muni de $(A\mid B) = \mathrm{tr}({}^t\!A B)$, la base canonique est orthonormée ; $\mathcal{T} = \mathrm{Vect}(E_{11}, E_{12}, E_{22})$ et $\mathcal{T}^{\perp} = \mathrm{Vect}(E_{21})$ ; pour $A = \begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}$, $p_{\mathcal{T}}(A) = \begin{pmatrix} 1 & 2 \\ 0 & 4 \end{pmatrix}$ et $d(A, \mathcal{T}) = 3$ (Q7–Q9).
- **Problème III, préliminaire** : $\|A\| = n\|A\|_\infty$ est une norme d'algèbre (Q10) ; en dimension finie toute série absolument convergente converge (Q11) ; $\sum \|M^k\|/k! \leq e^{\|M\|}$ donc $\exp(M)$ est définie (Q12).
- **Première partie** : $\det(\exp M) = e^{\mathrm{tr} M}$ (Q13) ; $\det A = -12 < 0$ interdit racine carrée réelle et logarithme réel (Q14).
- **Deuxième partie** : la classe $F$ est stable par translation (Q16), et ses éléments sont déterminés par leurs valeurs sur $\mathbb{N}$ (Q18–Q19) ; on interpole $A^n$ par 9 éléments $\omega_{ij}$ de $F$ (Q20) ; on en déduit un morphisme $\gamma$ de $(\mathbb{R},+)$ dans $\mathrm{GL}_3(\mathbb{C})$ tel que $\gamma(1) = A$ (Q21–Q24), d'où $\gamma(-1) = A^{-1}$, $\gamma(1/p)^p = A$ (Q25) et $\exp(\gamma'(0)) = A$ (Q26).
- **Troisième partie** : pour $A = \begin{pmatrix} 3 & 0 & 1 \\ 1 & -1 & -2 \\ -1 & 0 & 1 \end{pmatrix}$, $\chi_A = (X+1)(X-2)^2$, $A$ non diagonalisable (Q27) ; la méthode donne $A^{-1} = \begin{pmatrix} 1/4 & 0 & -1/4 \\ -1/4 & -1 & -7/4 \\ 1/4 & 0 & 3/4 \end{pmatrix}$ (Q28), $B = \gamma(\tfrac12)$ avec $B^2 = A$ (Q29), et $M = \gamma'(0)$ avec $\exp(M) = A$ (Q30).
- **Limites de la source** : deux lignes de l'énoncé sont illisibles en extraction texte (inégalité de I.3.b, exposant de III.7.a) ; la lecture retenue est signalée dans la solution et dans la revue. Aucune figure n'était nécessaire.

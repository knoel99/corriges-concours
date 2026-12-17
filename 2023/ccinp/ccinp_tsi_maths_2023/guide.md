# CCINP TSI — Maths 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3d1aaa5f54cee4c9026384e55be8838f109dd06c#diff-7fab64a86ef788c5e4e7b81ae7c7b3cb231009aa5d46f4398aea778bea02ac82) |

## Présentation du sujet

Épreuve spécifique de mathématiques de la filière TSI, durée 4 heures, calculatrices interdites. Le sujet comporte **trois problèmes indépendants**, pour **46 questions** au total.

- **Problème 1 (Q1 à Q15)** — Suites et calcul matriciel. Une récurrence linéaire vectorielle $X_{n+1} = A X_n$ ; on étudie la matrice $A$ (polynôme caractéristique, trigonalisabilité, inversibilité, diagonalisabilité), on la trigonalise dans une base bien choisie $B$, puis on calcule $T^n$ grâce à une décomposition $D + N$ avec $N$ nilpotente, ce qui fournit les expressions explicites de $u_n$, $v_n$, $w_n$.
- **Problème 2 (Q16 à Q30)** — Une fonction définie par une intégrale, $f(x) = \int_0^1 \frac{t^{x-1}}{1+t}\,\mathrm{d}t$ sur $]0;+\infty[$ : convergence, calcul de $f(n)$ pour $n \in \mathbb{N}^*$ (dont une fonction Python), décroissance, encadrement, limites, allure de la courbe, puis un équivalent de $f$ en $+\infty$.
- **Problème 3 (Q31 à Q46)** — Étude d'un couple de variables aléatoires. Rappels de séries entières (géométrique, sa dérivée, $\ln(1-x)$), puis probabilités : loi géométrique de $X$ (rang du premier Pile) et espérance, loi de $N$ (numéro de la boule piochée dans l'urne), indépendance de $X$ et $N$, espérance de $N$.

Notions du programme mobilisées : réduction des matrices (polynôme caractéristique, trigonalisabilité, diagonalisabilité, changement de base, formule du binôme) ; convergence et comparaisons d'intégrales, équivalents, critère de Riemann ; séries entières ; probabilités (loi géométrique, probabilités conditionnelles, formule des probabilités totales, indépendance, espérance).

Questions abordables à ne pas laisser passer : Q2, Q3, Q5, Q9, Q10, Q12, Q16, Q17, Q19, Q20, Q22, Q23, Q26, Q28, Q31, Q32, Q33, Q34, Q36, Q40, Q42. Questions plus techniques : Q1 (développement de déterminant), Q4 (dimension du sous-espace propre), Q11 (binôme matriciel), Q15 (produit de trois matrices), Q21 (signe et somme), Q25/Q30 (encadrements), Q38-Q39 (probabilités totales + série entière), Q44-Q45 (double somme). Gestion du temps : compter environ 1 h 20 par problème.

## Problème 1 — Suites et calcul matriciel

Rappel de cours : pour $A \in \mathcal{M}_n(\mathbb{R})$, $\chi_A(x) = \det(xI_n - A)$ ; $A$ est inversible ssi $0$ n'est pas valeur propre ; $A$ est trigonalisable sur $\mathbb{R}$ ssi $\chi_A$ est scindé sur $\mathbb{R}$ ; $A$ est diagonalisable sur $\mathbb{R}$ si et seulement si $\chi_A$ est scindé sur $\mathbb{R}$ et si, pour chaque valeur propre $\lambda$, $\dim\ker(A - \lambda I_n)$ égale la multiplicité de $\lambda$ dans $\chi_A$.

### Partie I — Éléments propres d'une matrice

### Q1

> [!INDICATION]
> Écrire la matrice $xI_3 - A$ et calculer son déterminant, en développant de préférence selon une ligne ou une colonne contenant des zéros.

> [!INDICATION]
> Le développement fait apparaître un facteur commun ; factoriser pour obtenir le produit de trois polynômes de degré 1.

#### Solution

$$\chi_A(x) = \det(x I_3 - A) = \det\begin{pmatrix} x-2 & 1 & -1 \\ 0 & x-1 & -1 \\ 1 & -1 & x-1 \end{pmatrix}.$$

En développant selon la première colonne (qui contient un zéro) :

$$
\begin{aligned}
\chi_A(x) &= (x-2)\big[(x-1)^2 - 1\big] + \big[(-1) + (x-1)\big] \\
&= (x-2)\,x(x-2) + (x-2) \\
&= (x-2)\big[x(x-2) + 1\big] \\
&= (x-2)(x-1)^2.
\end{aligned}
$$

$$\boxed{\chi_A(x) = (x-2)(x-1)^2.}$$

Les valeurs propres de $A$ sont $2$ (simple) et $1$ (double).

> [!METHODE]
> Avant tout calcul, repérer dans $xI_n - A$ la ligne ou la colonne la plus pauvre en symboles non nuls pour le développement du déterminant.

### Q2

> [!INDICATION]
> Appliquer le critère de trigonalisabilité réelle : que faut-il vérifier sur $\chi_A$ ?

#### Solution

Le polynôme caractéristique $\chi_A = (x-2)(x-1)^2$ est scindé sur $\mathbb{R}$. Une matrice réelle est trigonalisable sur $\mathbb{R}$ si et seulement si son polynôme caractéristique est scindé sur $\mathbb{R}$ : **oui**, $A$ est trigonalisable sur $\mathbb{R}$.

### Q3

> [!INDICATION]
> Une matrice est inversible si et seulement si 0 n'est pas valeur propre. Quelles sont les valeurs propres trouvées en Q1 ?

#### Solution

Les valeurs propres de $A$ sont $1$ et $2$, donc $0$ n'est pas valeur propre de $A$ : **oui**, $A$ est inversible, et $\det A = 2 \times 1 \times 1 = 2$.

### Q4

> [!INDICATION]
> $A$ est diagonalisable ssi la dimension du sous-espace propre associé à la valeur propre double vaut 2. Calculer le rang de $A - I_3$.

> [!INDICATION]
> Pour le rang, chercher une relation linéaire entre les lignes de $A - I_3$.

#### Solution

$A$ est diagonalisable si et seulement si $\dim\ker(A - I_3) = 2$.

$$A - I_3 = \begin{pmatrix} 1 & -1 & 1 \\ 0 & 0 & 1 \\ -1 & 1 & 0 \end{pmatrix}.$$

Ses lignes vérifient $L_3 = -L_1 + L_2$, et $(L_1, L_2)$ est libre, donc $\operatorname{rg}(A - I_3) = 2$ et

$$\dim\ker(A - I_3) = 3 - 2 = 1 \neq 2.$$

**Non**, $A$ n'est pas diagonalisable.

> [!PIEGE]
> « Polynôme caractéristique scindé » donne la trigonalisabilité, pas la diagonalisabilité : il faut en plus que chaque sous-espace propre ait la bonne dimension.

### Partie II — Trigonalisation de A

Rappel de cours : si $B = (b_1, \dots, b_n)$ est une base, la matrice de $f$ dans $B$ a pour colonnes les coordonnées de $f(b_j)$ dans $B$ ; la matrice de passage $P$ de la base canonique à $B$ a pour colonnes les coordonnées des $b_j$ dans la base canonique, et $A = P T P^{-1}$.

### Q5

> [!INDICATION]
> Montrer que la famille est libre : calculer le déterminant de la matrice formée des trois vecteurs colonnes.

#### Solution

$$\det(b_1, b_2, b_3) = \det\begin{pmatrix} 0 & 1 & 0 \\ 1 & 1 & 0 \\ 1 & 0 & 1 \end{pmatrix} = 1 \times \det\begin{pmatrix} 0 & 1 \\ 1 & 1 \end{pmatrix} = -1 \neq 0.$$

La famille $B = (b_1, b_2, b_3)$ est une famille de 3 vecteurs libres de $\mathbb{R}^3$ : c'est une base de $\mathbb{R}^3$.

### Q6

> [!INDICATION]
> Calculer $A b_1$, $A b_2$, $A b_3$ et exprimer chaque résultat comme combinaison linéaire de $b_1, b_2, b_3$ ; les coefficients forment les colonnes de la matrice cherchée.

#### Solution

$$A b_1 = \begin{pmatrix} 0 \\ 2 \\ 2 \end{pmatrix} = 2 b_1,$$

$$A b_2 = \begin{pmatrix} 1 \\ 1 \\ 0 \end{pmatrix} = b_2,$$

$$A b_3 = \begin{pmatrix} 1 \\ 1 \\ 1 \end{pmatrix} = b_2 + b_3.$$

La matrice de $f$ dans la base $B$ est donc

$$T = \begin{pmatrix} 2 & 0 & 0 \\ 0 & 1 & 1 \\ 0 & 0 & 1 \end{pmatrix}.$$

### Q7

> [!INDICATION]
> Écrire $P$ avec les vecteurs de $B$ en colonnes, puis multiplier $P$ par la matrice proposée pour vérifier qu'on obtient $I_3$.

#### Solution

La matrice de passage de la base canonique à $B$ a pour colonnes les coordonnées des vecteurs de $B$ dans la base canonique :

$$P = \begin{pmatrix} 0 & 1 & 0 \\ 1 & 1 & 0 \\ 1 & 0 & 1 \end{pmatrix}.$$

Vérifions le produit :

$$P P^{-1} = \begin{pmatrix} 0 & 1 & 0 \\ 1 & 1 & 0 \\ 1 & 0 & 1 \end{pmatrix} \begin{pmatrix} -1 & 1 & 0 \\ 1 & 0 & 0 \\ 1 & -1 & 1 \end{pmatrix} = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix} = I_3.$$

### Q8

> [!INDICATION]
> C'est la formule de changement de base : exprimer la matrice dans la base canonique à partir de celle dans $B$ et de $P$.

#### Solution

$$\boxed{A = P T P^{-1}.}$$

### Partie III — Calcul des puissances de $T$ et expression de $u_n$, $v_n$, $w_n$

Rappel de cours : si $D$ et $N$ commutent, la formule du binôme $(D+N)^n = \sum_{k=0}^n \binom{n}{k} D^{n-k} N^k$ est valable ; si de plus $N$ est nilpotente d'indice 2 ($N^2 = 0$), les termes d'indice $k \geq 2$ sont nuls.

### Q9

> [!INDICATION]
> $T = D + N$ avec $D$ diagonale et $N$ donnée : lire $D$ sur la diagonale de $T$. Pour la commutation, utiliser le fait que multiplier à droite (resp. à gauche) par une matrice diagonale de coefficients $d_j$ multiplie la colonne $j$ (resp. la ligne $i$) par $d_j$ (resp. $d_i$).

#### Solution

$$D = \begin{pmatrix} 2 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix}.$$

$D$ étant diagonale, de coefficients $d_1 = 2$, $d_2 = 1$, $d_3 = 1$ :

$$(ND)_{ij} = N_{ij} d_j \quad\text{et}\quad (DN)_{ij} = d_i N_{ij}.$$

La seule entrée non nulle de $N$ est $N_{23} = 1$, et $d_2 = d_3 = 1$, donc $ND = DN = N$ : $N$ et $D$ commutent.

### Q10

> [!INDICATION]
> Calculer $N^2$ coefficient par coefficient : quelles sont les seules entrées éventuellement non nulles de $N$ ?

#### Solution

$$(N^2)_{ij} = \sum_{k=1}^{3} N_{ik} N_{kj}.$$

$N_{ik} \neq 0$ seulement pour $i = 2$ et $k = 3$, mais $N_{3j} = 0$ pour tout $j$ : tous les coefficients de $N^2$ sont nuls.

$$\boxed{N^n = 0 \text{ pour tout entier } n \geq 2.}$$

> [!METHODE]
> Une matrice $N$ est nilpotente d'indice 2 si $N \neq 0$ et $N^2 = 0$. C'est le cas lorsque son seul coefficient non nul est un $1$ au-dessus de la diagonale.

### Q11

> [!INDICATION]
> Appliquer la formule du binôme à $(D+N)^n$ (ils commutent, Q9) en remarquant que les puissances $N^k$, $k \geq 2$, sont nulles (Q10).

> [!INDICATION]
> Pour $n \geq 1$, repérer le seul coefficient non nul de $D^{n-1}N$. Vérifier séparément le cas $n=0$.

#### Solution

Pour $n \geq 1$, la commutation de $D$ et $N$ (Q9) permet d'appliquer la formule du binôme. Comme $N^k = 0$ pour $k \geq 2$ (Q10), on obtient

$$T^n = (D + N)^n = D^n + n D^{n-1} N.$$

Or $D^n = \operatorname{diag}(2^n, 1, 1)$ et $D^{n-1} N = N$ (l'entrée $(2,3)$ de $N$ est multipliée par $d_2^{\,n-1} = 1$), d'où

$$\boxed{T^n = \begin{pmatrix} 2^n & 0 & 0 \\ 0 & 1 & n \\ 0 & 0 & 1 \end{pmatrix}.}$$

Pour $n=0$, la matrice obtenue est bien $I_3=T^0$.

### Q12

> [!INDICATION]
> Écrire la définition des trois suites sous forme matricielle : chaque composante de $X_{n+1}$ est une combinaison linéaire de celles de $X_n$. Quelle matrice reconnaît-on ?

#### Solution

$$X_{n+1} = \begin{pmatrix} u_{n+1} \\ v_{n+1} \\ w_{n+1} \end{pmatrix} = \begin{pmatrix} 2u_n - v_n + w_n \\ v_n + w_n \\ -u_n + v_n + w_n \end{pmatrix} = A X_n.$$

$$\boxed{X_{n+1} = A X_n.}$$

### Q13

> [!INDICATION]
> Une récurrence immédiate sur $n$, initialisée avec $X_0$, donne le résultat.

#### Solution

Par récurrence immédiate à partir de Q12 : pour tout $n \in \mathbb{N}$,

$$\boxed{X_n = A^n X_0} \quad \text{avec} \quad X_0 = \begin{pmatrix} 1 \\ 0 \\ 0 \end{pmatrix}.$$

### Q14

> [!INDICATION]
> Démontrer par récurrence sur $n$ la relation devinée grâce à Q8 : initialiser à $n = 0$ et utiliser $A = P T P^{-1}$ dans l'hérédité.

#### Solution

Montrons par récurrence que $A^n = P T^n P^{-1}$ pour tout $n \in \mathbb{N}$.

- **Initialisation** : $A^0 = I_3 = P I_3 P^{-1}$.
- **Hérédité** : si $A^n = P T^n P^{-1}$, alors, d'après Q8,

$$A^{n+1} = A A^n = (P T P^{-1})(P T^n P^{-1}) = P T^{n+1} P^{-1}.$$

$$\boxed{A^n = P T^n P^{-1} \text{ pour tout } n \in \mathbb{N}.}$$

> [!METHODE]
> Les produits $P^{-1}P = I_3$ « s'écrasent » au milieu : c'est le mécanisme qui fait fonctionner la récurrence sur les puissances.

### Q15

> [!INDICATION]
> Combiner Q13, Q14 et Q11 : $X_n = P T^n P^{-1} X_0$. Calculer d'abord $P^{-1}X_0$, puis appliquer $T^n$, puis $P$.

> [!INDICATION]
> Exprimer le vecteur final à l'aide de $b_1, b_2, b_3$ pour lire directement $u_n, v_n, w_n$. Vérifier le résultat sur les premières valeurs.

#### Solution

D'après Q13 et Q14 :

$$X_n = A^n X_0 = P T^n P^{-1} X_0.$$

On calcule successivement :

$$P^{-1} X_0 = \begin{pmatrix} -1 & 1 & 0 \\ 1 & 0 & 0 \\ 1 & -1 & 1 \end{pmatrix} \begin{pmatrix} 1 \\ 0 \\ 0 \end{pmatrix} = \begin{pmatrix} -1 \\ 1 \\ 1 \end{pmatrix},$$

$$T^n \begin{pmatrix} -1 \\ 1 \\ 1 \end{pmatrix} = \begin{pmatrix} 2^n & 0 & 0 \\ 0 & 1 & n \\ 0 & 0 & 1 \end{pmatrix} \begin{pmatrix} -1 \\ 1 \\ 1 \end{pmatrix} = \begin{pmatrix} -2^n \\ 1 + n \\ 1 \end{pmatrix},$$

$$X_n = P \begin{pmatrix} -2^n \\ 1+n \\ 1 \end{pmatrix} = -2^n b_1 + (1+n) b_2 + b_3 = \begin{pmatrix} 1+n \\ n+1-2^n \\ 1-2^n \end{pmatrix}.$$

$$\boxed{u_n = n+1, \qquad v_n = n+1-2^n, \qquad w_n = 1-2^n.}$$

(Vérification : $n = 0$ redonne $(1, 0, 0)$ ; $n = 1$ redonne $(2, 0, -1)$, conforme à la récurrence.)

## Problème 2 — Une fonction définie à partir d'une intégrale

Rappel de cours : critère de Riemann — pour $\alpha \in \mathbb{R}$, $\int_0^1 t^{\alpha}\,\mathrm{d}t$ converge ssi $\alpha > -1$ ; deux fonctions continues et positives sur $]0,1]$ équivalentes en $0^+$ ont des intégrales de même nature. Rappel : $u \sim v$ en $0^+$ signifie $\frac{u}{v} \to 1$.

### Partie I — Définition de la fonction

### Q16

> [!INDICATION]
> Distinguer le cas $\alpha = -1$ (primitive logarithmique) du cas général ; discuter la limite en 0 de la primitive.

#### Solution

Si $\alpha \neq -1$, une primitive de $t \mapsto t^{\alpha}$ est $t \mapsto \frac{t^{\alpha+1}}{\alpha+1}$, qui admet une limite finie en $0$ si et seulement si $\alpha + 1 > 0$. Si $\alpha = -1$, $\int t^{-1}\,\mathrm{d}t = \ln t$ diverge en $0$.

$$\boxed{\int_0^1 t^{\alpha}\,\mathrm{d}t \text{ converge si et seulement si } \alpha > -1, \text{ et vaut alors } \frac{1}{\alpha+1}.}$$

### Q17

> [!INDICATION]
> En $0^+$, vers quoi tend $\frac{1}{1+t}$ ? En déduire un équivalent simple de $\frac{t^{x-1}}{1+t}$.

#### Solution

Quand $t \to 0^+$, $\frac{1}{1+t} \to 1$, donc

$$\boxed{\frac{t^{x-1}}{1+t} \sim t^{x-1} \quad (t \to 0^+).}$$

### Q18

> [!INDICATION]
> La fonction est continue sur $]0,1]$, donc seul le voisinage de 0 pose problème. Comparer à $t^{x-1}$ (Q17) et conclure avec le critère de Riemann (Q16).

#### Solution

La fonction $t \mapsto \frac{t^{x-1}}{1+t}$ est continue sur $]0,1]$ et positive. D'après Q17, elle est équivalente en $0^+$ à $t^{x-1}$ ; d'après le critère de Riemann, $\int_0^1 t^{x-1}\,\mathrm{d}t$ converge si et seulement si $x - 1 > -1$. Par comparaison de fonctions positives :

$$\boxed{\int_0^1 \frac{t^{x-1}}{1+t}\,\mathrm{d}t \text{ converge si et seulement si } x > 0.}$$

### Partie II — Calcul de f(n) pour n ∈ N*

Rappel de cours : factorisation $a^n - b^n = (a-b)\sum_{k=0}^{n-1} a^{n-1-k} b^k$, valable pour tous réels $a, b$ et tout $n \in \mathbb{N}^*$.

### Q19

> [!INDICATION]
> $f(1)$ est une intégrale de $\frac{1}{1+t}$ : primitive usuelle. Pour $f(2)$, utiliser l'indication de l'énoncé pour écrire $\frac{t}{1+t}$ sous forme affine + fraction.

#### Solution

$$f(1) = \int_0^1 \frac{1}{1+t}\,\mathrm{d}t = \Big[\ln(1+t)\Big]_0^1 = \ln 2.$$

Pour $f(2)$, on remarque que $\frac{t}{1+t} = 1 - \frac{1}{1+t}$ :

$$f(2) = \int_0^1 \left(1 - \frac{1}{1+t}\right)\mathrm{d}t = \Big[t - \ln(1+t)\Big]_0^1 = 1 - \ln 2.$$

$$\boxed{f(1) = \ln 2, \qquad f(2) = 1 - \ln 2.}$$

### Q20

> [!INDICATION]
> Réciter la formule de factorisation de $a^n - b^n$ (à connaître), puis l'appliquer avec $a = 1$ et $b = -t$.

#### Solution

$$\boxed{a^n - b^n = (a-b)\sum_{k=0}^{n-1} a^{n-1-k} b^k.}$$

Avec $a = 1$ et $b = -t$ :

$$1 - (-t)^n = (1+t)\sum_{k=0}^{n-1} (-1)^k t^k.$$

### Q21

> [!INDICATION]
> Utiliser l'indication de l'énoncé pour écrire $t^{n-1}$ à l'aide de $(-t)^{n-1}$, puis appliquer l'identité de Q20 à l'exposant $n-1$ pour faire apparaître le facteur $1+t$ devant la somme.

> [!INDICATION]
> Après division par $(1+t)$ et intégration terme à terme entre 0 et 1, utiliser Q19 pour l'intégrale de $\frac{1}{1+t}$ ; faire attention au signe $(-1)^{n-1}$.

#### Solution

Pour $n \geq 2$ et $t \in [0,1]$ : $t^{n-1} = (-1)^{n-1}(-t)^{n-1}$. D'après Q20 appliqué à l'exposant $n-1$ :

$$1 - (-t)^{n-1} = (1+t)\sum_{k=0}^{n-2} (-1)^k t^k,$$

d'où $(-t)^{n-1} = 1 - (1+t)\sum_{k=0}^{n-2}(-1)^k t^k$, puis

$$\frac{t^{n-1}}{1+t} = \frac{(-1)^{n-1}}{1+t} - (-1)^{n-1}\sum_{k=0}^{n-2} (-1)^k t^k.$$

En intégrant entre $0$ et $1$ (Q19 pour le premier terme) :

$$\boxed{f(n) = (-1)^{n-1}\ln 2 + (-1)^n \sum_{k=0}^{n-2} \frac{(-1)^k}{k+1} \quad (n \geq 2).}$$

> [!PIEGE]
> Les signes alternés : $(-1)^{n-1}$ sort du premier terme, et $-(-1)^{n-1} = (-1)^n$ devant la somme. Vérifier la formule sur $n = 2$ (on doit retrouver $1 - \ln 2$).

### Q22

> [!INDICATION]
> Traduire la formule de Q21 en Python : une boucle sur $k = 0, \dots, n-2$ (penser à `range(n - 1)`), `log` pour $\ln$, et les puissances de $(-1)$ avec `(-1)**k`.

#### Solution

```python
from numpy import log

def fEntier(n):
    somme = 0
    for k in range(n - 1):          # k = 0, ..., n-2
        somme = somme + (-1)**k / (k + 1)
    return (-1)**(n - 1) * log(2) + (-1)**n * somme
```

### Partie III — Variations de f

Rappel de cours (Parties III et IV) : $g$ décroissante sur $I$ signifie $x \leq y \Rightarrow g(y) \leq g(x)$ ; pour comparer des intégrales de fonctions positives, comparer les intégrandes ; un encadrement dont les deux bornes ont la même limite/équivalent donne la limite ou l'équivalent de la fonction encadrée.

### Q23

> [!INDICATION]
> Écrire la définition logique de la décroissance avec deux éléments $x \leq y$ de $I$.

#### Solution

$g$ est décroissante sur $I$ si :

$$\forall (x,y) \in I^2, \quad x \leq y \implies g(y) \leq g(x).$$

### Q24

> [!INDICATION]
> Pour $-1 < \alpha \leq \beta$ et $t \in ]0,1]$, comparer $t^{\beta}$ et $t^{\alpha}$ en écrivant $t^{\beta} = t^{\alpha} t^{\beta-\alpha}$. Appliquer ensuite avec $\alpha = x-1$, $\beta = y-1$ pour $0 < x \leq y$, puis intégrer.

#### Solution

Soit $-1 < \alpha \leq \beta$. Pour $t \in ]0,1]$, $t \leq 1$ donc $t^{\beta-\alpha} \leq 1$, c'est-à-dire $t^{\beta} \leq t^{\alpha}$.

Soit $0 < x \leq y$ : avec $\alpha = x-1$ et $\beta = y-1$ (qui vérifient $-1 < \alpha \leq \beta$), pour $t \in ]0,1]$ :

$$\frac{t^{y-1}}{1+t} \leq \frac{t^{x-1}}{1+t}.$$

Par positivité et croissance de l'intégrale, $f(y) \leq f(x)$ : **f est décroissante sur $]0;+\infty[$.**

### Q25

> [!INDICATION]
> Sur $]0,1]$, encadrer $1+t$ entre 1 et 2, donc $\frac{1}{1+t}$ entre $\frac{1}{2}$ et 1 ; multiplier par $t^{x-1} > 0$ puis intégrer en utilisant Q16.

#### Solution

Pour $t \in ]0,1]$ : $1 \leq 1+t \leq 2$, donc $\frac{1}{2} \leq \frac{1}{1+t} \leq 1$, d'où

$$\frac{t^{x-1}}{2} \leq \frac{t^{x-1}}{1+t} \leq t^{x-1}.$$

En intégrant entre $0$ et $1$ (avec $\int_0^1 t^{x-1}\,\mathrm{d}t = \frac{1}{x}$ pour $x > 0$, Q16) :

$$\boxed{\frac{1}{2x} \leq f(x) \leq \frac{1}{x} \quad (x > 0).}$$

### Q26

> [!INDICATION]
> Appliquer le théorème des gendarmes à l'encadrement de Q25 en $+\infty$ ; en $0^+$, utiliser seulement la minoration.

#### Solution

D'après Q25, $\frac{1}{2x} \leq f(x) \leq \frac{1}{x}$ et les deux bornes tendent vers $0$ quand $x \to +\infty$ : par le théorème des gendarmes,

$$\boxed{\lim_{x \to +\infty} f(x) = 0.}$$

En $0^+$, la minoration $\frac{1}{2x} \leq f(x)$ avec $\frac{1}{2x} \to +\infty$ donne

$$\boxed{\lim_{x \to 0^+} f(x) = +\infty.}$$

### Q27

> [!INDICATION]
> Rassembler Q24-Q26 : sens de variation, limites aux bornes, asymptote horizontale en $+\infty$. Placer les deux points demandés avec les valeurs de Q19.

> [!INDICATION]
> Pour préciser l'allure de la courbe, regrouper sous une même intégrale les termes de $f(x-h)+f(x+h)-2f(x)$ pour $0<h<x$. Chercher un carré au numérateur.

#### Solution

D'après Q24-Q26, $f$ est décroissante sur $]0;+\infty[$, tend vers $+\infty$ en $0^+$ et vers $0$ en $+\infty$. Les deux axes sont donc asymptotes à la courbe.

Pour $0<x\leq y$, la différence $t^{x-1}-t^{y-1}$ est positive ou nulle sur $]0,1]$ (Q24). Comme $1+t\geq 1$, on obtient par Q16

$$
\begin{aligned}
0\leq f(x)-f(y) &\leq \int_0^1 (t^{x-1}-t^{y-1})\,\mathrm{d}t \\
&= \frac{1}{x}-\frac{1}{y}.
\end{aligned}
$$

Cet encadrement assure la continuité de $f$ sur $]0;+\infty[$. De plus, pour $0<h<x$,

$$f(x-h)+f(x+h)-2f(x)=\int_0^1 \frac{t^{x-h-1}(1-t^h)^2}{1+t}\,\mathrm{d}t>0.$$

À pas $h$ fixé, la baisse de $f$ est donc moins forte entre $x$ et $x+h$ qu'entre $x-h$ et $x$.

Dans un repère orthonormé, on place $A(1\,;\ln 2)$ et $B(2\,;1-\ln 2)$ (Q19), d'ordonnées respectives proches de $0{,}7$ et $0{,}3$.

```text
    ↑ y
    │       ↑
    │       │
  2 ┤       │
    │       ╲
    │        │
    │        ╲
    │         │
    │         ╲
    │          ╲
    │           ╲
    │            ╲
    │             ╲
  1 ┤              ╲
    │               ╲
    │                ╲_
0,7 ┤··················╲A╲
    │                   · ╲__
    │                   ·    ╲___
    │                   ·        ╲______
0,3 ┤···································╲───B──────___
    │                   ·                   ·         ────────────…
    │                   ·                   ·
  0 └───────────────────┬───────────────────┬───────────────────┬────→ x
                        1                   2                   3
```

### Partie IV — Équivalent de f en +∞

### Q28

> [!INDICATION]
> Regrouper les deux intégrales en une seule et factoriser $t^{x-1}$ au numérateur pour faire apparaître $1+t$, qui se simplifie avec le dénominateur.

#### Solution

$$f(x) + f(x+1) = \int_0^1 \frac{t^{x-1} + t^x}{1+t}\,\mathrm{d}t = \int_0^1 \frac{t^{x-1}(1+t)}{1+t}\,\mathrm{d}t = \int_0^1 t^{x-1}\,\mathrm{d}t.$$

$$\boxed{f(x) + f(x+1) = \frac{1}{x}.}$$

### Q29

> [!INDICATION]
> Pour $x > 1$, on a $x-1 < x < x+1$ ; appliquer la décroissance de $f$ (Q24) à ces trois réels, puis ajouter $f(x)$ aux trois membres de l'encadrement.

#### Solution

Pour $x > 1$, $x - 1 < x < x + 1$ ; comme $f$ est décroissante (Q24), $f(x+1) \leq f(x) \leq f(x-1)$, donc

$$\boxed{f(x+1) + f(x) \leq 2f(x) \leq f(x) + f(x-1).}$$

### Q30

> [!INDICATION]
> Réécrire les deux membres de l'encadrement de Q29 grâce à Q28 (appliquée en $x$ et en $x-1$), puis encadrer $f(x)$ et conclure par équivalence.

#### Solution

D'après Q28 appliqué en $x$ et en $x-1$ : $f(x) + f(x+1) = \frac{1}{x}$ et $f(x-1) + f(x) = \frac{1}{x-1}$. L'encadrement de Q29 donne alors

$$\frac{1}{x} \leq 2f(x) \leq \frac{1}{x-1}, \quad \text{soit} \quad \frac{1}{2x} \leq f(x) \leq \frac{1}{2(x-1)}.$$

Or $2(x-1) \sim 2x$ quand $x \to +\infty$, donc par encadrement :

$$\boxed{f(x) \sim \frac{1}{2x} \quad (x \to +\infty).}$$

> [!METHODE]
> Pour un équivalent en $+\infty$, la combinaison gagnante est ici : relation fonctionnelle exacte (Q28) + monotonie (Q24) pour encadrer, puis théorème des gendarmes.

## Problème 3 — Étude d'un couple de variables aléatoires

Rappel de cours : série géométrique $\sum_{n \geq 0} x^n = \frac{1}{1-x}$ pour $|x| < 1$, de rayon 1 ; sa série dérivée $\sum_{n \geq 1} n x^{n-1} = \frac{1}{(1-x)^2}$ a même rayon ; $\ln(1-x) = -\sum_{n \geq 1} \frac{x^n}{n}$ pour $|x| < 1$.

### Partie I — Quelques résultats préliminaires sur les séries entières

### Q31

> [!INDICATION]
> C'est la série géométrique : donner son rayon (règle de d'Alembert) et sa somme sur l'intervalle ouvert de convergence.

#### Solution

La série $\sum_{n \geq 0} x^n$ a pour rayon de convergence $R = 1$ (règle de d'Alembert avec $\left|\frac{x^{n+1}}{x^n}\right| = |x|$ pour $x \neq 0$), et pour $|x| < 1$ :

$$\boxed{\sum_{n=0}^{+\infty} x^n = \frac{1}{1-x}.}$$

### Q32

> [!INDICATION]
> La série proposée est la série dérivée de la géométrique : même rayon, et la somme est la dérivée de $\frac{1}{1-x}$.

#### Solution

La série dérivée $\sum_{n \geq 1} n x^{n-1}$ a le même rayon de convergence $R = 1$, et pour $|x| < 1$ :

$$\boxed{\sum_{n=1}^{+\infty} n x^{n-1} = \frac{1}{(1-x)^2}.}$$

### Q33

> [!INDICATION]
> Partir de la série géométrique $\frac{1}{1-t} = \sum t^n$, intégrer terme à terme entre 0 et $x$, et reconnaître $-\ln(1-x)$.

#### Solution

Pour $|x| < 1$, tout $t$ entre $0$ et $x$ vérifie $|t| < 1$. On peut donc intégrer terme à terme la série géométrique de Q31 sur ce segment. On obtient

$$-\ln(1-x) = \int_0^x \frac{\mathrm{d}t}{1-t} = \sum_{n=0}^{+\infty} \frac{x^{n+1}}{n+1} = \sum_{n=1}^{+\infty} \frac{x^n}{n}.$$

$$\boxed{\ln(1-x) = -\sum_{n=1}^{+\infty} \frac{x^n}{n}, \quad \text{rayon de convergence } R = 1.}$$

### Partie II — Loi et espérance de X

Rappel de cours : loi géométrique de paramètre $p$ : $\mathbb{P}(X = n) = (1-p)^{n-1}p$ pour $n \in \mathbb{N}^*$, et $\mathbb{E}(X) = \frac{1}{p}$ ; pour une variable aléatoire positive à valeurs entières, $\mathbb{E}(X) = \sum_{n \geq 1} n\,\mathbb{P}(X=n)$ dès que la série converge.

### Q34

> [!INDICATION]
> $[X = n]$ se lit directement sur les lancers : décrire l'événement avec Pile/Face et utiliser l'indépendance des lancers. Vérifier que la somme des probabilités vaut 1.

#### Solution

L'événement $[X = n]$ se réalise si et seulement si les $n-1$ premiers lancers donnent Face et le $n$-ième donne Pile. Par indépendance des lancers,

$$X(\Omega) = \mathbb{N}^* \quad \text{et} \quad \boxed{\mathbb{P}(X = n) = (1-p)^{n-1} p \quad (n \geq 1).}$$

$X$ suit la loi géométrique de paramètre $p$. (Vérification : $\sum_{n \geq 1} (1-p)^{n-1} p = \frac{p}{1-(1-p)} = 1$.)

### Q35

> [!INDICATION]
> La série $\sum n p q^{n-1}$ converge car c'est $p$ fois la série dérivée géométrique (Q32) évaluée en $q = 1-p < 1$. Calculer alors $\mathbb{E}(X)$.

#### Solution

Posons $q = 1-p \in \,]0,1[$. La série $\sum_{n \geq 1} n\, p q^{n-1}$ converge (série dérivée de la série géométrique, Q32), donc $X$ admet une espérance et

$$\mathbb{E}(X) = \sum_{n=1}^{+\infty} n\, p q^{n-1} = p \sum_{n=1}^{+\infty} n q^{n-1} = \frac{p}{(1-q)^2} = \frac{p}{p^2}.$$

$$\boxed{\mathbb{E}(X) = \frac{1}{p}.}$$

### Partie III — Loi de N

Rappel de cours : formule des probabilités totales avec le système complet d'événements $([X=n])_{n \in \mathbb{N}^*}$ : $\mathbb{P}(N=k) = \sum_n \mathbb{P}(X=n)\,\mathbb{P}_{[X=n]}(N=k)$ ; probabilité conditionnelle uniforme sur l'urne.

### Q36

> [!INDICATION]
> Si le premier Pile est au rang $n$, quelles boules contient l'urne, et quels numéros peut-on piocher ?

#### Solution

Si $X = n$, l'urne contient les boules $1, \dots, n$ et $N$ vaut l'une d'elles : $N$ prend ses valeurs dans $\mathbb{N}^*$. Réciproquement tout $k \geq 1$ est atteint (si $X = k$, on peut piocher la boule $k$).

$$\boxed{N(\Omega) = \mathbb{N}^*.}$$

### Q37

> [!INDICATION]
> Sachant $[X=n]$, le tirage est uniforme parmi $n$ boules : distinguer selon que $k$ est un numéro présent dans l'urne ou non.

#### Solution

Sachant $[X = n]$, le tirage dans l'urne est uniforme parmi les $n$ boules :

$$\boxed{\mathbb{P}_{[X=n]}(N = k) = \frac{1}{n} \text{ si } 1 \leq k \leq n, \qquad \mathbb{P}_{[X=n]}(N = k) = 0 \text{ si } k > n.}$$

### Q38

> [!INDICATION]
> Appliquer la formule des probabilités totales avec les $[X=n]$ ; remarquer que seuls les $n \geq k$ contribuent (Q37).

#### Solution

La famille $([X=n])_{n \in \mathbb{N}^*}$ forme un système complet d'événements. Par la formule des probabilités totales, pour $k \in \mathbb{N}^*$ :

$$\mathbb{P}(N = k) = \sum_{n=1}^{+\infty} \mathbb{P}(X = n)\, \mathbb{P}_{[X=n]}(N = k).$$

Les termes d'indices $n < k$ sont nuls (Q37), donc

$$\boxed{\mathbb{P}(N = k) = \sum_{n=k}^{+\infty} \frac{p(1-p)^{n-1}}{n}.}$$

### Q39

> [!INDICATION]
> Poser $q = 1-p$ et faire apparaître $\sum_{n \geq 1} \frac{q^n}{n}$ pour utiliser Q33 ; conclure avec $1-q = p$.

#### Solution

Avec $q = 1-p$ :

$$\mathbb{P}(N = 1) = \sum_{n=1}^{+\infty} \frac{p q^{n-1}}{n} = \frac{p}{q} \sum_{n=1}^{+\infty} \frac{q^n}{n} = \frac{p}{q}\big(-\ln(1-q)\big) \quad \text{(Q33)}.$$

Comme $1 - q = p$ :

$$\boxed{\mathbb{P}(N = 1) = -\frac{p\ln p}{1-p} = \frac{p\ln(1/p)}{1-p}.}$$

### Partie IV — Étude de l'indépendance de X et N

Rappel de cours : deux variables aléatoires discrètes $Y_1$, $Y_2$ sont indépendantes ssi pour tous les couples de valeurs $(a,b)$, $\mathbb{P}([Y_1=a] \cap [Y_2=b]) = \mathbb{P}(Y_1=a)\mathbb{P}(Y_2=b)$.

### Q40

> [!INDICATION]
> Écrire la définition de l'indépendance pour deux variables aléatoires discrètes, avec un couple de valeurs quelconque.

#### Solution

$Y_1$ et $Y_2$ sont indépendantes si et seulement si :

$$\forall (a,b) \in E_1 \times E_2, \quad \mathbb{P}\big([Y_1 = a] \cap [Y_2 = b]\big) = \mathbb{P}(Y_1 = a)\, \mathbb{P}(Y_2 = b).$$

### Q41

> [!INDICATION]
> Dans la série de Q38, tous les termes sont strictement positifs ; minorer la somme par son premier terme.

#### Solution

D'après Q38, tous les termes de la série sont strictement positifs, donc

$$\mathbb{P}(N = 2) = \sum_{n=2}^{+\infty} \frac{p(1-p)^{n-1}}{n} \geq \frac{p(1-p)}{2} > 0.$$

### Q42

> [!INDICATION]
> Décrire l'événement $[X=1] \cap [N=2]$ concrètement : si $X=1$, combien de boules dans l'urne, et laquelle est piochée ?

> [!INDICATION]
> Comparer $\mathbb{P}([X=1] \cap [N=2])$ avec $\mathbb{P}(X=1)\mathbb{P}(N=2)$ (utiliser Q41) et conclure avec la définition de Q40.

#### Solution

Si $X = 1$, l'urne ne contient que la boule numéro $1$, donc $N = 1$ : l'événement $[X=1] \cap [N=2]$ est impossible.

$$\mathbb{P}\big([X=1] \cap [N=2]\big) = 0.$$

Mais $\mathbb{P}(X=1)\,\mathbb{P}(N=2) = p\,\mathbb{P}(N=2) > 0$ (Q41). Les deux probabilités étant différentes, **X et N ne sont pas indépendantes**.

> [!PIEGE]
> L'intuition « le tirage dans l'urne ne dépend pas du rang du premier Pile » est fausse ici : la taille de l'urne dépend de $X$, donc la loi de $N$ dépend de $X$.

### Partie V — Espérance de N

Pour $N$ à valeurs dans $\mathbb{N}^*$, l'existence d'une espérance finie équivaut à la convergence de la série $\sum_{k\geq 1} k\,\mathbb{P}(N=k)$. Sa somme vaut alors $\mathbb{E}(N)$.

### Q43

> [!INDICATION]
> Majorer $\frac{1}{n}$ par 1 dans la série de Q38 (pour $n \geq k$), puis sommer la série géométrique restante.

#### Solution

Pour $k \geq 1$ et $n \geq k$, $\frac{1}{n} \leq 1$, donc $\frac{p(1-p)^{n-1}}{n} \leq p(1-p)^{n-1}$. En sommant sur $n \geq k$ (Q38) :

$$\mathbb{P}(N = k) \leq \sum_{n=k}^{+\infty} p(1-p)^{n-1} = p(1-p)^{k-1} \sum_{j=0}^{+\infty} (1-p)^j = p(1-p)^{k-1} \times \frac{1}{p}.$$

$$\boxed{\mathbb{P}(N = k) \leq (1-p)^{k-1}.}$$

### Q44

> [!INDICATION]
> Pour l'existence de $\mathbb{E}(N)$, majorer $k\,\mathbb{P}(N=k)$ grâce à Q43 et reconnaître une série convergente (série dérivée géométrique, Q32).

> [!INDICATION]
> Remplacer $\mathbb{P}(N=k)$ par la somme de Q38. Pour chaque $k$, introduire le facteur $k$ dans la somme sur $n$.

#### Solution

Comme $N$ est à valeurs dans $\mathbb{N}^*$, il suffit de prouver la convergence de la série de terme général $k\,\mathbb{P}(N=k)$. D'après Q43, pour tout $k\geq 1$,

$$0\leq k\,\mathbb{P}(N=k) \leq k(1-p)^{k-1}.$$

La série majorante converge d'après Q32 car $0<1-p<1$. Par comparaison, $N$ admet une espérance finie. En remplaçant $\mathbb{P}(N=k)$ par son expression de Q38, on obtient

$$\mathbb{E}(N) = \sum_{k=1}^{+\infty} k \sum_{n=k}^{+\infty} \frac{p(1-p)^{n-1}}{n} = \sum_{k=1}^{+\infty} \sum_{n=k}^{+\infty} \frac{k}{n}\, p(1-p)^{n-1}.$$

$$\boxed{\mathbb{E}(N) = \sum_{k=1}^{+\infty} \sum_{n=k}^{+\infty} \frac{k}{n}\, p(1-p)^{n-1}.}$$

### Q45

> [!INDICATION]
> Partir de la somme donnée dans l'énoncé après interversion. Pour $n$ fixé, repérer les facteurs indépendants de $k$ et reconnaître la somme des $n$ premiers entiers positifs.

> [!INDICATION]
> Il reste une combinaison de $\sum n p q^{n-1}$ et de $\sum p q^{n-1}$ (Q32 et Q31).

#### Solution

On utilise l'interversion des sommes admise par l'énoncé, puis l'identité $\sum_{k=1}^n k = \frac{n(n+1)}{2}$.

$$\mathbb{E}(N) = \sum_{n=1}^{+\infty} \sum_{k=1}^{n} \frac{k}{n}\, p(1-p)^{n-1} = \sum_{n=1}^{+\infty} \frac{p(1-p)^{n-1}}{n} \times \frac{n(n+1)}{2}.$$

Donc, avec $q = 1-p$ :

$$\mathbb{E}(N) = \frac{1}{2}\sum_{n=1}^{+\infty} (n+1)\, p q^{n-1} = \frac{1}{2}\left[\sum_{n=1}^{+\infty} n\, p q^{n-1} + \sum_{n=1}^{+\infty} p q^{n-1}\right] = \frac{1}{2}\left(\frac{1}{p} + 1\right).$$

$$\boxed{\mathbb{E}(N) = \frac{1}{2}\left(1 + \frac{1}{p}\right).}$$

### Q46

> [!INDICATION]
> Comparer $\frac{1}{2}(1 + \frac{1}{p})$ et $\frac{1}{p}$ : l'inégalité se ramène à une condition sur $p$ qu'il faut vérifier.

> [!INDICATION]
> Pour le caractère prévisible : que vaut $N$ par rapport à $X$ sur chaque événement $[X=n]$ ? Conclure par croissance de l'espérance.

#### Solution

$$\mathbb{E}(N) \leq \mathbb{E}(X) \iff \frac{1}{2}\left(1 + \frac{1}{p}\right) \leq \frac{1}{p} \iff 1 + \frac{1}{p} \leq \frac{2}{p} \iff p \leq 1,$$

ce qui est vrai puisque $p \in \,]0,1[$. Donc $\mathbb{E}(N) \leq \mathbb{E}(X)$.

C'était prévisible : si $X = n$, la boule piochée porte un numéro $k \in \{1, \dots, n\}$, donc $N \leq X$ presque sûrement, et l'espérance est croissante : $\mathbb{E}(N) \leq \mathbb{E}(X)$.

## Bilan

- **Problème 1** : $\chi_A(x) = (x-2)(x-1)^2$ ; $A$ trigonalisable (polynôme caractéristique scindé), inversible ($\det A = 2$), non diagonalisable ($\dim\ker(A-I_3) = 1 < 2$) ; $T$ représente $f$ dans la base $B$, d'où $A = P T P^{-1}$ avec $T = D + N$, $N^2 = 0$, donc $T^n = \begin{pmatrix} 2^n & 0 & 0 \\ 0 & 1 & n \\ 0 & 0 & 1 \end{pmatrix}$ et $A^n = P T^n P^{-1}$ ; finalement $u_n = n+1$, $v_n = n+1-2^n$, $w_n = 1-2^n$.
- **Problème 2** : $f(x) = \int_0^1 \frac{t^{x-1}}{1+t}\,\mathrm{d}t$ est définie sur $]0;+\infty[$, décroissante, encadrée par $\frac{1}{2x} \leq f(x) \leq \frac{1}{x}$, avec $f(1) = \ln 2$, $f(2) = 1-\ln 2$, $f(n) = (-1)^{n-1}\ln 2 + (-1)^n \sum_{k=0}^{n-2} \frac{(-1)^k}{k+1}$ pour $n \geq 2$, $\lim_{0^+} f = +\infty$, $\lim_{+\infty} f = 0$ et $f(x) \sim \frac{1}{2x}$ en $+\infty$.
- **Problème 3** : $X$ suit la loi géométrique de paramètre $p$ et $\mathbb{E}(X) = \frac{1}{p}$ ; $\mathbb{P}(N=k) = \sum_{n \geq k} \frac{p(1-p)^{n-1}}{n} \leq (1-p)^{k-1}$ ; $\mathbb{P}(N=1) = -\frac{p\ln p}{1-p}$ ; $X$ et $N$ ne sont pas indépendantes ; $\mathbb{E}(N) = \frac{1}{2}\left(1 + \frac{1}{p}\right) \leq \mathbb{E}(X)$, prévisible car $N \leq X$.

Méthodes à retenir : développement de déterminant selon la ligne/colonne la plus pauvre (Q1) ; rang de $A - \lambda I$ pour la diagonalisabilité (Q4) ; changement de base $A = PTP^{-1}$ et récurrence sur les puissances (Q8, Q14) ; décomposition $D + N$ avec $N$ nilpotente et binôme (Q9-Q11) ; critère de Riemann et équivalents en $0^+$ (Q16-Q18) ; factorisation de $a^n - b^n$ (Q20-Q21) ; comparaison d'intégrandes positives pour monotonie et encadrements (Q24-Q25, Q29-Q30) ; séries géométrique, dérivée et logarithme (Q31-Q33, Q39) ; probabilités totales (Q38), comparaison de séries (Q44) et interversion admise en Q45 ; pour l'indépendance, chercher un couple d'événements dont la probabilité conjointe contredit le produit (Q42).

Prérequis à revoir si besoin : réduction des endomorphismes en dimension finie (polynôme caractéristique, sous-espaces propres, trigonalisabilité) ; changement de base et formule du binôme matriciel ; intégrales dépendant d'un paramètre et comparaisons ; séries entières usuelles ; loi géométrique et espérance d'une variable aléatoire discrète.

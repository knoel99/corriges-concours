# CCINP TSI — Maths 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/de98d4527c75cc46c5669965c4a57a0d8840e0b0#diff-f173d6fb7b434ba2110012e7817e445db7b1a8061dd09967b0fe4f0593ed183f) |

## Présentation du sujet

Épreuve spécifique de mathématiques de la filière TSI, durée 4 heures, **calculatrices interdites**. Le sujet comporte **un exercice et deux problèmes indépendants**, soit **44 questions** (Q1 à Q44), d'assez inégale difficulté.

- **Exercice (Q1 à Q9)** — *séries numériques et probabilités* : on démontre la divergence de la série harmonique par la minoration $e^x \geq 1+x$ et un produit télescopique, puis on applique le résultat à une urne où la probabilité de tirer la boule noire au $k$-ième tirage vaut $1/k$. C'est un exercice classique, très guidé, idéal pour prendre des points rapidement.
- **Problème 1 (Q10 à Q27)** — *algèbre linéaire, suites et algorithmique* : matrices tridiagonales $M_n$ à diagonale unité vérifiant $a_k b_k = -1$. Partie I ($n = 3$) : réduction complète (polynôme caractéristique, valeurs propres, vecteurs propres, conjugaison). Partie II ($n = 2$) : diagonalisabilité dans $\mathbb{R}$ et dans $\mathbb{C}$, déterminant. Partie III : suite de Fibonacci, formule de Binet et fonction Python récursive (schéma d'appels, complexité exponentielle, version itérative). Partie IV : déterminant $d_n = \det M_n$ par récurrence, égal à $F_n$. Les quatre parties sont indépendantes.
- **Problème 2 (Q28 à Q44)** — *intégration, produit scalaire, optimisation* : calcul du minimum $m = \inf_{(a,b) \in \mathbb{R}^2} \int_0^1 \frac{(x^2-ax-b)^2}{1+x}\,\mathrm{d}x$. Partie I : les intégrales $I_n = \int_0^1 \frac{x^n}{1+x}\,\mathrm{d}x$ et la relation clé $I_n + I_{n+1} = \frac{1}{n+1}$. Partie II : produit scalaire $\langle P,Q\rangle = \int_0^1 \frac{PQ}{1+x}\,\mathrm{d}x$, projection orthogonale de $X^2$ sur $\mathbb{R}_1[X]$, Pythagore. Partie III : la même minimisation vue comme fonction de deux variables, point critique unique et minimum atteint.

Notions du programme mobilisées : séries numériques (séries de Riemann, critère de convergence), étude des variations de fonctions, probabilités discrètes (loi de Bernoulli, linéarité de l'espérance), réduction des matrices (polynôme caractéristique, diagonalisabilité, trigonalisabilité, conjugaison), suites récurrentes linéaires d'ordre 2, algorithmique (récursivité, complexité), déterminants, intégration, produits scalaires et projection orthogonale, fonctions de deux variables (points critiques et condition nécessaire d'extremum).

Questions abordables à ne pas laisser passer : Q1, Q2, Q3, Q6, Q7, Q8, Q10, Q11, Q18, Q21, Q22, Q25, Q28, Q29, Q30, Q36, Q37, Q41, Q42. Questions plus techniques : Q4-Q5 (produit télescopique), Q12-Q16 (réduction de $M_3$), Q19 (trigonalisabilité), Q23 (Binet), Q24 (complexité), Q26 (développement du déterminant), Q33-Q35 (série alternée, équivalent), Q39-Q40 (projection, Pythagore), Q43-Q44 (unicité du point critique, détermination du minimum). Gestion du temps : compter environ 45 min pour l'exercice, 1 h 30 pour le problème 1, 1 h 30 pour le problème 2, en gardant 15 min de relecture.

## Exercice — Autour de la série harmonique

On note $H_n = \sum_{k=1}^n 1/k$. On cherche d'abord une minoration de $e^{H_n}$ pour étudier la série harmonique. Les mêmes sommes $H_n$ interviennent ensuite dans le calcul d'une espérance.

### Q1

> [!INDICATION]
> À quelle suite associe-t-on la série pour en définir la convergence ?

#### Solution

Soit $(u_n)_{n \geq 0}$ une suite de nombres réels ou complexes. La série $\sum_{n \geq 0} u_n$ **converge** si la suite des sommes partielles $S_n = \sum_{k=0}^{n} u_k$ admet une limite finie lorsque $n \to +\infty$ ; cette limite est la **somme** de la série. Dans le cas contraire, la série diverge.

### Q2

> [!INDICATION]
> Reconnaître une série de Riemann. Quel rôle joue l'exposant de $n$ ?

> [!INDICATION]
> Pour retrouver le critère, comparer la série à l'intégrale de $x^{-\alpha}$ sur $[1,+\infty[$ lorsque $\alpha>0$. Pour $\alpha \leq 0$, examiner le terme général.

#### Solution

La série de Riemann $\sum_{n \geq 1} \frac{1}{n^\alpha}$ converge si et seulement si $\alpha > 1$ :

$$\boxed{\sum_{n \geq 1} \frac{1}{n^\alpha} \text{ converge } \iff \alpha > 1.}$$

### Q3

> [!INDICATION]
> Étudier le signe de la différence entre l'exponentielle et sa tangente en $0$.

> [!INDICATION]
> Étudier la fonction $g : x \mapsto e^x - 1 - x$ : signe de sa dérivée, minimum, valeur en ce minimum.

#### Solution

Soit $g : x \mapsto e^x - 1 - x$ sur $\mathbb{R}$. Alors $g'(x) = e^x - 1$, qui s'annule en $x = 0$ uniquement, est négative sur $]-\infty, 0[$ et positive sur $]0, +\infty[$ : $g$ admet un minimum global en $0$, avec $g(0) = 0$. Donc $g(x) \geq 0$ pour tout réel $x$, soit

$$\boxed{\forall x \in \mathbb{R},\ e^x \geq 1 + x.}$$

> [!METHODE]
> Pour minorer $e^u$ par une expression affine en $u$, on peut appliquer Q3 à $x=u-a$ puis multiplier par $e^a$. On retrouve la tangente à l'exponentielle au point d'abscisse $a$.

### Q4

> [!INDICATION]
> Appliquer Q3 à chaque $x = \frac{1}{k}$, puis passer au produit sur $k = 1, \dots, n$ : l'exponentielle d'une somme devient un produit d'exponentielles.

> [!INDICATION]
> Reconnaître dans $1 + \frac{1}{k}$ le quotient $\frac{k+1}{k}$ et faire télescoper le produit.

#### Solution

Appliquée à $x = \frac{1}{k}$ (Q3), l'inégalité $e^x \geq 1 + x$ donne $e^{1/k} \geq 1 + \frac{1}{k}$ pour tout $k \geq 1$. Les facteurs étant positifs, on peut multiplier ces inégalités pour $k = 1, \dots, n$.

$$e^{H_n} = \prod_{k=1}^{n} e^{1/k} \geq \prod_{k=1}^{n} \left(1 + \frac{1}{k}\right).$$

Or $1 + \frac{1}{k} = \frac{k+1}{k}$, donc le produit télescope :

$$\prod_{k=1}^{n} \frac{k+1}{k} = \frac{2}{1} \cdot \frac{3}{2} \cdots \frac{n+1}{n} = n+1.$$

D'où

$$\boxed{\forall n \geq 1,\ e^{H_n} \geq n+1.}$$

> [!PIEGE]
> En sommant les inégalités, on obtiendrait $\sum_{k=1}^n e^{1/k} \geq n + H_n$. Pour faire apparaître $e^{H_n}$, il faut **multiplier** les exponentielles.

### Q5

> [!INDICATION]
> Minorer $e^{H_n}$ par $n+1$ (Q4) et conclure par comparaison des limites.

> [!INDICATION]
> Pour revenir de $e^{H_n}$ à $H_n$, composer par $\ln$, qui tend vers $+\infty$ en $+\infty$. Conclure sur la série harmonique via Q1.

#### Solution

D'après Q4, $e^{H_n} \geq n+1$, et $n+1 \to +\infty$, donc par minoration :

$$\boxed{\lim_{n \to +\infty} e^{H_n} = +\infty.}$$

Comme $\ln$ tend vers $+\infty$ en $+\infty$ et que $H_n = \ln\left(e^{H_n}\right)$, on en déduit

$$\lim_{n \to +\infty} H_n = +\infty.$$

La suite des sommes partielles de la série harmonique diverge vers $+\infty$ : **la série harmonique $\sum \frac{1}{n}$ diverge** (Q1).

### Q6

> [!INDICATION]
> Relire la définition de $X_k$ : que vaut $X_k$ quand la boule noire est tirée ? Interpréter la somme $Z_n$.

#### Solution

$Z_n = \sum_{k=1}^{n} X_k$ est le **nombre de fois où la boule noire est tirée** au cours des $n$ tirages.

### Q7

> [!INDICATION]
> Au $k$-ième tirage, combien de boules contient l'urne, et combien sont noires ? (Compter les boules blanches ajoutées lors des $k-1$ premiers tirages.)

> [!INDICATION]
> Quelle loi décrit l'indicatrice d'un événement ? Relier son espérance à la probabilité de cet événement.

#### Solution

Avant le $k$-ième tirage, l'urne contient la boule noire initiale et les $k-1$ boules blanches ajoutées lors des tirages précédents, soit $k$ boules au total, dont une seule noire. Le tirage est uniforme parmi ces $k$ boules, donc

$$\mathbb{P}(X_k = 1) = \frac{1}{k}, \qquad \mathbb{P}(X_k = 0) = \frac{k-1}{k}.$$

Ainsi $X_k$ suit une **loi de Bernoulli de paramètre $\frac{1}{k}$** et

$$\boxed{\mathbb{E}(X_k) = \frac{1}{k}.}$$

> [!PIEGE]
> L'urne n'est pas dans la même configuration à chaque tirage : le paramètre dépend de $k$ (c'est $\frac{1}{k}$, pas une constante). Ne pas écrire $X_k \sim \mathcal{B}(1/n)$.

### Q8

> [!INDICATION]
> $Z_n$ est une somme de variables aléatoires : penser à la linéarité de l'espérance, qui ne demande aucune hypothèse d'indépendance.

#### Solution

Par linéarité de l'espérance :

$$\mathbb{E}(Z_n) = \sum_{k=1}^{n} \mathbb{E}(X_k) = \sum_{k=1}^{n} \frac{1}{k} = H_n.$$

$$\boxed{\mathbb{E}(Z_n) = H_n.}$$

> [!METHODE]
> Pour une somme finie de variables admettant une espérance, $\mathbb{E}(\sum X_k) = \sum \mathbb{E}(X_k)$, même sans indépendance. C'est ce qui rend le calcul immédiat ici.

### Q9

> [!INDICATION]
> On veut $\mathbb{E}(Z_n) = H_n \geq 4$. Passer à l'exponentielle et utiliser Q4 : $e^{H_n} \geq n+1$. Il suffit que $n+1$ dépasse $e^4$.

> [!INDICATION]
> Encadrer $e^4$ avec l'indication de l'énoncé ($e^4 \in \,]54, 55[$) pour choisir un entier $n$ explicite.

#### Solution

On cherche $n$ tel que $\mathbb{E}(Z_n) = H_n \geq 4$, c'est-à-dire $e^{H_n} \geq e^4$. D'après Q4, $e^{H_n} \geq n+1$. Comme $e^4 \in \,]54, 55[$, on a $e^4 < 55$, donc pour $n = 54$ :

$$e^{H_{54}} \geq 55 > e^4,$$

d'où $H_{54} > 4$.

$$\boxed{n = 54 \text{ convient : on obtient en moyenne plus de 4 fois la boule noire.}}$$

## Problème 1 — Étude de matrices tridiagonales particulières

Pour $A \in M_n(\mathbb{K})$, avec $\mathbb{K}=\mathbb{R}$ ou $\mathbb{C}$, les racines de $\chi_A(X) = \det(XI_n - A)$ dans $\mathbb{K}$ sont les valeurs propres de $A$ dans ce corps.

- $A$ est trigonalisable dans $\mathbb{K}$ si et seulement si $\chi_A$ est scindé dans $\mathbb{K}$.
- $A$ est diagonalisable dans $\mathbb{K}$ si et seulement si $\chi_A$ est scindé dans $\mathbb{K}$ et si, pour chaque valeur propre, la dimension du sous-espace propre égale sa multiplicité algébrique. En particulier, $n$ racines distinctes dans $\mathbb{K}$ suffisent. La matrice identité illustre le cas d'une valeur propre multiple pour $n \geq 2$.

Enfin $\det A = (-1)^n \chi_A(0) = \prod_{i=1}^n \lambda_i$, où les valeurs propres complexes sont comptées avec multiplicité. Si $A$ est réelle et $AX = zX$, alors $A\overline{X} = \overline{z}\,\overline{X}$.

L'énoncé indique que $k$ va de $1$ à $n$. On retient $1 \leq k \leq n-1$, car chacune des deux diagonales voisines de la diagonale principale comporte $n-1$ coefficients.

Pour $n \geq 2$, on considère $n-1$ couples $(a_k, b_k) \in \mathbb{C}^2$ vérifiant $a_k b_k = -1$ et la matrice

$$M_n = \begin{pmatrix}
1 & b_1 & 0 & \cdots & 0 \\
a_1 & 1 & b_2 & \ddots & \vdots \\
0 & a_2 & 1 & \ddots & 0 \\
\vdots & \ddots & \ddots & \ddots & b_{n-1} \\
0 & \cdots & 0 & a_{n-1} & 1
\end{pmatrix},$$

et on pose $M_1 = (1)$.

### Partie I — Un exemple dans $M_3(\mathbb{C})$

Ici $n = 3$, $a_1 = a_2 = -1$, $b_1 = b_2 = 1$ :

$$M_3 = \begin{pmatrix} 1 & 1 & 0 \\ -1 & 1 & 1 \\ 0 & -1 & 1 \end{pmatrix}.$$

### Q10

> [!INDICATION]
> Vérifier la condition $a_k b_k = -1$ pour $k = 1, 2$, puis comparer $M_3$ à la forme générale (diagonale, sur-diagonale, sous-diagonale).

#### Solution

On a $a_1 b_1 = a_2 b_2 = (-1) \times 1 = -1$, et la matrice $\begin{pmatrix} 1 & 1 & 0 \\ -1 & 1 & 1 \\ 0 & -1 & 1 \end{pmatrix}$ est bien de la forme générale $M_3$ avec diagonale de $1$, sur-diagonale $(b_1, b_2) = (1, 1)$ et sous-diagonale $(a_1, a_2) = (-1, -1)$ : $M_3$ vérifie bien les données de l'énoncé.

### Q11

> [!INDICATION]
> Calculer $M_3 - I_3$ et son rang (colonnes, ou échelonnement). Conclure avec le théorème du rang : $\dim \ker(M_3 - I_3) = 3 - \operatorname{rg}(M_3 - I_3)$.

> [!INDICATION]
> Si ce noyau contient un vecteur $X$ non nul, quelle relation lie $M_3 X$ à $X$ ?

#### Solution

$$M_3 - I_3 = \begin{pmatrix} 0 & 1 & 0 \\ -1 & 0 & 1 \\ 0 & -1 & 0 \end{pmatrix}.$$

Ses colonnes $C_1 = (0, -1, 0)^T$, $C_2 = (1, 0, -1)^T$, $C_3 = (0, 1, 0)^T = -C_1$ vérifient : $C_1$ et $C_2$ sont non colinéaires, donc

$$\operatorname{rg}(M_3 - I_3) = 2.$$

Par le théorème du rang, $\dim \ker(M_3 - I_3) = 3 - 2 = 1 \geq 1$ : la matrice $M_3 - I_3$ n'est pas injective, donc **$1$ est valeur propre de $M_3$**, et c'est un réel.

### Q12

> [!INDICATION]
> Former $XI_3 - M_3$ et calculer son déterminant, par exemple en développant selon la première ligne (deux mineurs $2 \times 2$ simples).

> [!INDICATION]
> Pour savoir si $\chi_{M_3}$ est scindé dans $\mathbb{R}$, examiner le discriminant du second facteur.

#### Solution

$$X I_3 - M_3 = \begin{pmatrix} X-1 & -1 & 0 \\ 1 & X-1 & -1 \\ 0 & 1 & X-1 \end{pmatrix}.$$

En développant par rapport à la première ligne :

$$
\begin{aligned}
\chi_{M_3}(X) &= (X-1)\left[(X-1)^2 + 1\right] + 1 \cdot \left[(X-1) - 0\right] \\
&= (X-1)\left[(X-1)^2 + 2\right] \\
&= (X-1)(X^2 - 2X + 3).
\end{aligned}
$$

Le trinôme $X^2 - 2X + 3$ a pour discriminant $\Delta = 4 - 12 = -8 < 0$ : il n'a pas de racine réelle. Donc

$$\boxed{\chi_{M_3}(X) = (X-1)(X^2 - 2X + 3), \text{ non scindé dans } \mathbb{R}.}$$

### Q13

> [!INDICATION]
> Relier le déterminant au polynôme caractéristique évalué en $0$ : $\det A = (-1)^n \chi_A(0)$.

> [!INDICATION]
> Variante : le déterminant est le produit des valeurs propres (comptées avec multiplicité), que l'on trouvera en Q14.

#### Solution

Pour une matrice $A \in M_n(\mathbb{C})$, $\det A = (-1)^n \chi_A(0)$. Ici :

$$\det M_3 = -\chi_{M_3}(0) = -\left[(-1) \times 3\right] = 3.$$

$$\boxed{\det M_3 = 3.}$$

### Q14

> [!INDICATION]
> Résoudre $(X-1)^2 + 2 = 0$ dans $\mathbb{C}$ : quelles sont les trois racines de $\chi_{M_3}$ ? Sont-elles distinctes ? Combien sont réelles, combien sont conjuguées ?

> [!INDICATION]
> Quelle est la dimension du sous-espace propre associé à une racine simple du polynôme caractéristique ?

#### Solution

Dans $\mathbb{C}$, $\chi_{M_3}(X) = (X-1)\left[(X-1)^2 + 2\right]$ admet trois racines simples :

$$1, \qquad 1 + i\sqrt{2}, \qquad 1 - i\sqrt{2}.$$

Ce sont trois valeurs propres complexes distinctes de $M_3$ : une seule est réelle ($\lambda = 1$), les deux autres sont conjuguées ($\mu = 1 + i\sqrt{2}$ et $\overline{\mu} = 1 - i\sqrt{2}$). Le polynôme caractéristique étant scindé dans $\mathbb{C}$ à racines simples, **$M_3$ est diagonalisable dans $\mathbb{C}$**, et chaque sous-espace propre est de dimension $1$ (racine simple).

> [!PIEGE]
> « Scindé dans $\mathbb{C}$ » ne suffit pas pour la diagonalisabilité dans $\mathbb{R}$ : ici $\chi_{M_3}$ n'est pas scindé dans $\mathbb{R}$, donc $M_3$ n'est pas diagonalisable dans $\mathbb{R}$ (ni trigonalisable dans $\mathbb{R}$).

### Q15

> [!INDICATION]
> Écrire $E_\lambda(M_3)$ comme un noyau et reprendre la matrice calculée en Q11.

#### Solution

$E_\lambda(M_3) = \ker(M_3 - I_3)$. Pour $X = (x_1, x_2, x_3)^T$ :

$$(M_3 - I_3)X = \begin{pmatrix} x_2 \\ -x_1 + x_3 \\ -x_2 \end{pmatrix} = 0 \iff x_2 = 0 \text{ et } x_3 = x_1.$$

Donc $E_1(M_3) = \operatorname{Vect}\left((1, 0, 1)^T\right)$, et une base est

$$\boxed{\left\{ \begin{pmatrix} 1 \\ 0 \\ 1 \end{pmatrix} \right\}.}$$

### Q16

> [!INDICATION]
> Écrire le produit $M_3 X$ et le produit $(1+i\sqrt{2})X$ pour $X = (p, i\sqrt{2}, -p)^T$, puis identifier composante par composante.

> [!INDICATION]
> La première composante donne directement une équation en $p$ ; vérifier ensuite que la valeur trouvée convient pour les deux autres. Le vecteur obtenu engendre $E_\mu$ car $\mu$ est racine simple.

#### Solution

D'une part :

$$M_3 \begin{pmatrix} p \\ i\sqrt{2} \\ -p \end{pmatrix} = \begin{pmatrix} p + i\sqrt{2} \\ -2p + i\sqrt{2} \\ -p - i\sqrt{2} \end{pmatrix},$$

et d'autre part :

$$(1 + i\sqrt{2}) \begin{pmatrix} p \\ i\sqrt{2} \\ -p \end{pmatrix} = \begin{pmatrix} p + i\sqrt{2}\,p \\ i\sqrt{2} - 2 \\ -p - i\sqrt{2}\,p \end{pmatrix}.$$

L'égalité des premières coordonnées donne $i\sqrt{2} = i\sqrt{2}\,p$, soit $p = 1$ ; on vérifie que $p = 1$ satisfait aussi les deux autres ($-2 + i\sqrt{2} = i\sqrt{2} - 2$ et $-1 - i\sqrt{2} = -1 - i\sqrt{2}$). Donc

$$\boxed{p = 1,}$$

et $\begin{pmatrix} 1 \\ i\sqrt{2} \\ -1 \end{pmatrix}$ est vecteur propre de $M_3$ pour $\mu = 1 + i\sqrt{2}$. Comme $\mu$ est racine simple de $\chi_{M_3}$, une base de $E_\mu(M_3)$ est

$$\boxed{\left\{ \begin{pmatrix} 1 \\ i\sqrt{2} \\ -1 \end{pmatrix} \right\}.}$$

### Q17

> [!INDICATION]
> Partir de $NX = zX$ et passer au conjugué membre à membre ; utiliser le fait que les coefficients de $N$ sont réels.

> [!INDICATION]
> Appliquer ce résultat à la matrice réelle $M_3$ et au vecteur obtenu en Q16. Utiliser ensuite la dimension trouvée en Q14.

#### Solution

Soit $N \in M_3(\mathbb{R})$ et soit $X \in M_{3,1}(\mathbb{C})$ un vecteur propre de $N$ associé à $z \in \mathbb{C}$. Alors $X \neq 0$ et $NX = zX$. En passant au conjugué (les coefficients de $N$ sont réels, donc $\overline{N} = N$) :

$$N\overline{X} = \overline{NX} = \overline{zX} = \overline{z}\,\overline{X}.$$

Comme $X \neq 0$, on a $\overline{X} \neq 0$. Ainsi $\overline{X}$ est vecteur propre de $N$ associé à la valeur propre $\overline{z}$.

Pour $N = M_3$ (matrice réelle), $z = \mu = 1 + i\sqrt{2}$ et $X = (1, i\sqrt{2}, -1)^T$ (Q16), on en déduit que le vecteur $\overline{X} = \begin{pmatrix} 1 \\ -i\sqrt{2} \\ -1 \end{pmatrix}$ est vecteur propre de $M_3$ pour $\overline{\mu} = 1 - i\sqrt{2}$. Une base de $E_{\overline{\mu}}(M_3)$ est donc

$$\boxed{\left\{ \begin{pmatrix} 1 \\ -i\sqrt{2} \\ -1 \end{pmatrix} \right\}.}$$

> [!METHODE]
> Pour une matrice réelle, les valeurs propres non réelles vont par paires conjuguées, et les vecteurs propres aussi : conjuguer un vecteur propre pour $\mu$ donne un vecteur propre pour $\overline{\mu}$. Inutile de refaire le calcul.

### Partie II — Cas général dans $M_2(\mathbb{C})$

Ici $n = 2$ :

$$M_2 = \begin{pmatrix} 1 & b_1 \\ a_1 & 1 \end{pmatrix}, \qquad a_1 b_1 = -1.$$

### Q18

> [!INDICATION]
> Calculer $\det(XI_2 - M_2)$ (déterminant $2 \times 2$) et remplacer $a_1 b_1$ par $-1$.

#### Solution

$$\chi_{M_2}(X) = \det \begin{pmatrix} X-1 & -b_1 \\ -a_1 & X-1 \end{pmatrix} = (X-1)^2 - a_1 b_1.$$

Comme $a_1 b_1 = -1$ :

$$\boxed{\chi_{M_2}(X) = (X-1)^2 + 1.}$$

### Q19

> [!INDICATION]
> Avec $a_1, b_1$ réels, quelles sont les racines réelles de $(X-1)^2 + 1$ ? Y en a-t-il ?

> [!INDICATION]
> Rappel : diagonalisable (resp. trigonalisable) dans $\mathbb{R}$ impose que le polynôme caractéristique soit scindé dans $\mathbb{R}$.

#### Solution

Si $a_1, b_1$ sont réels, $\chi_{M_2}(X) = (X-1)^2 + 1 \geq 1 > 0$ pour tout $X \in \mathbb{R}$ : le polynôme caractéristique n'a **aucune racine réelle**, donc $M_2$ n'a pas de valeur propre réelle.

- **Diagonalisable dans $\mathbb{R}$ ?** Non : une matrice réelle diagonalisable dans $\mathbb{R}$ a son polynôme caractéristique scindé dans $\mathbb{R}$.
- **Trigonalisable dans $\mathbb{R}$ ?** Non : en dimension finie, une matrice réelle est trigonalisable dans $\mathbb{R}$ si et seulement si son polynôme caractéristique est scindé dans $\mathbb{R}$, ce qui n'est pas le cas ici.

> [!PIEGE]
> Ne pas confondre « diagonalisable dans $\mathbb{C}$ » (Q20) et « diagonalisable dans $\mathbb{R}$ » : la seconde exige des valeurs propres réelles.

### Q20

> [!INDICATION]
> Factoriser $(X-1)^2 + 1$ dans $\mathbb{C}$ : penser à $i^2 = -1$. Les deux racines sont-elles distinctes ?

> [!INDICATION]
> Quel critère suffisant de diagonalisabilité peut-on appliquer à une matrice d'ordre $2$ à partir du nombre de ses valeurs propres distinctes ?

#### Solution

Dans $\mathbb{C}$, $\chi_{M_2}(X) = (X-1)^2 + 1 = \bigl(X - (1+i)\bigr)\bigl(X - (1-i)\bigr)$ est scindé à deux racines simples $1+i$ et $1-i$. Le polynôme caractéristique de $M_2$ est donc scindé dans $\mathbb{C}$ à racines simples : **oui, $M_2$ est diagonalisable dans $\mathbb{C}$**.

### Q21

> [!INDICATION]
> Déterminant $2 \times 2$ directement, ou produit des valeurs propres (Q20). Dans les deux cas, utiliser $a_1 b_1 = -1$.

#### Solution

$$\det M_2 = 1 \times 1 - b_1 a_1 = 1 - a_1 b_1 = 1 - (-1) = 2.$$

$$\boxed{\det M_2 = 2.}$$

### Partie III — La suite de Fibonacci

$F_0 = F_1 = 1$ et $\forall n \geq 0,\ F_{n+2} = F_{n+1} + F_n$.

Rappel de cours : une suite récurrente linéaire d'ordre 2, $u_{n+2} = a u_{n+1} + b u_n$, a pour équation caractéristique $r^2 = a r + b$ ; si elle a deux racines distinctes $r_1, r_2$, alors $u_n = A r_1^n + B r_2^n$, avec $A, B$ déterminés par $u_0, u_1$.

### Q22

> [!INDICATION]
> Récurrence double (ou récurrence forte) sur $n$ : initialisation aux rangs $0$ et $1$, hérédité en ajoutant deux entiers.

#### Solution

Initialisation : $F_0 = 1 \in \mathbb{N}$ et $F_1 = 1 \in \mathbb{N}$. Hérédité : si $F_n \in \mathbb{N}$ et $F_{n+1} \in \mathbb{N}$, alors $F_{n+2} = F_{n+1} + F_n \in \mathbb{N}$. Par récurrence (double), $\forall n \in \mathbb{N},\ F_n \in \mathbb{N}$.

### Q23

> [!INDICATION]
> Chercher d'abord les suites géométriques qui vérifient la récurrence. Quelle équation doit satisfaire leur raison ?

> [!INDICATION]
> Une fois les racines $\varphi$ et $\psi$ obtenues, déterminer les coefficients de la combinaison linéaire de $\varphi^n$ et $\psi^n$ à l'aide de $F_0$ et $F_1$.

#### Solution

L'équation caractéristique de la récurrence $F_{n+2} = F_{n+1} + F_n$ est $r^2 = r + 1$, soit $r^2 - r - 1 = 0$, de racines

$$\varphi = \frac{1+\sqrt{5}}{2}, \qquad \psi = \frac{1-\sqrt{5}}{2} = -\frac{1}{\varphi}.$$

Il existe donc $A, B \in \mathbb{R}$ tels que $\forall n \geq 0,\ F_n = A\varphi^n + B\psi^n$. Avec $F_0 = F_1 = 1$ :

$$
\begin{cases}
A + B = 1 \\
A\varphi + B\psi = 1
\end{cases}
\implies A = \frac{1-\psi}{\varphi-\psi} = \frac{\varphi}{\sqrt{5}}, \quad B = 1 - A = -\frac{\psi}{\sqrt{5}}.
$$

D'où

$$\boxed{\forall n \in \mathbb{N},\ F_n = \frac{\varphi^{n+1} - \psi^{n+1}}{\sqrt{5}}, \quad \varphi = \frac{1+\sqrt{5}}{2},\ \psi = \frac{1-\sqrt{5}}{2}.}$$

> [!METHODE]
> Dans la formule de Binet, $|\psi| < 1$. On en déduit l'équivalent $F_n \sim \frac{\varphi^{n+1}}{\sqrt{5}}$ quand $n \to +\infty$.

### Q24

> [!INDICATION]
> **a)** Partir de `Fibo(4)` et tracer une branche par appel récursif. Où s'arrête chaque branche ?

> [!INDICATION]
> **b)** Repérer dans l'arbre les appels qui ont le même argument. Que doit refaire la fonction à chaque répétition ?

> [!INDICATION]
> **c)** Quels termes faut-il conserver pour calculer le terme suivant dans une boucle ?

#### Solution

**a)** Schéma des appels récursifs de `Fibo(4)` :

```text
Fibo(4)
|-- Fibo(3)
|   |-- Fibo(2)
|   |   |-- Fibo(1) -> 1
|   |   `-- Fibo(0) -> 1
|   `-- Fibo(1) -> 1
`-- Fibo(2)
    |-- Fibo(1) -> 1
    `-- Fibo(0) -> 1
```

**b)** Dans l'arbre de `Fibo(4)`, `Fibo(2)` est appelé à la fois directement et via `Fibo(3)`. La fonction ne garde pas en mémoire le résultat du premier appel. Pour de grandes valeurs de $n$, elle recalcule ainsi des sous-arbres entiers à de nombreux niveaux, ce qui multiplie les appels.

**c)** La boucle effectue une seule addition par nouveau terme et conserve seulement les deux derniers termes de la suite. Le nombre d'additions est donc linéaire en $n$ et le nombre de variables est constant.

```python
def FiboV2(n):
    ''' n : entier naturel.
    Renvoie la valeur de Fn '''
    if n <= 1:
        return 1
    a, b = 1, 1        # a = F0, b = F1
    for k in range(2, n + 1):
        a, b = b, a + b   # b vaut alors Fk
    return b
```

> [!METHODE]
> Quand plusieurs branches calculent les mêmes valeurs, chercher un ordre qui permette de calculer chacune une seule fois. Ici, la récurrence fait intervenir les indices $n-1$ et $n-2$, ce qui permet de passer d'un couple de termes consécutifs au suivant.

### Partie IV — Calcul du déterminant dans le cas général

On note $d_n = \det M_n$. Rappel de cours : pour calculer un déterminant de matrice tridiagonale, développer par rapport à une ligne (ou colonne) presque nulle — ici la dernière ligne de $M_{n+2}$ ne contient que deux coefficients non nuls.

### Q25

> [!INDICATION]
> $d_1$ est immédiat ; $d_2$ est un déterminant $2 \times 2$ (utiliser $a_1 b_1 = -1$) ; pour $d_3$, développer selon la première ligne.

#### Solution

$$d_1 = \det(1) = 1.$$

$$d_2 = \det \begin{pmatrix} 1 & b_1 \\ a_1 & 1 \end{pmatrix} = 1 - a_1 b_1 = 2.$$

Pour $d_3$, en développant par rapport à la première ligne :

$$
\begin{aligned}
d_3 &= \det \begin{pmatrix} 1 & b_1 & 0 \\ a_1 & 1 & b_2 \\ 0 & a_2 & 1 \end{pmatrix} \\
&= 1 \cdot (1 - a_2 b_2) - b_1 \cdot (a_1 - 0) \\
&= (1 + 1) - a_1 b_1 = 2 + 1 = 3.
\end{aligned}
$$

$$\boxed{d_1 = 1, \quad d_2 = 2, \quad d_3 = 3.}$$

### Q26

> [!INDICATION]
> Développer $d_{n+2} = \det M_{n+2}$ par rapport à la dernière ligne, dont les seuls coefficients non nuls sont $a_{n+1}$ et $1$. Le cofacteur du $1$ est $d_{n+1}$.

> [!INDICATION]
> Développer le mineur associé à $a_{n+1}$ selon sa dernière colonne. Distinguer le signe de ce développement de celui du cofacteur de $a_{n+1}$ dans $M_{n+2}$. Utiliser ensuite $a_{n+1} b_{n+1} = -1$.

#### Solution

Soit $n \geq 1$. La dernière ligne de $M_{n+2}$ est $(0, \dots, 0, a_{n+1}, 1)$. En développant $\det M_{n+2}$ par rapport à cette dernière ligne :

$$d_{n+2} = a_{n+1} \cdot C_{n+2,\,n+1} + 1 \cdot C_{n+2,\,n+2},$$

où $C_{i,j} = (-1)^{i+j} \Delta_{i,j}$ désigne le cofacteur. On a $C_{n+2,\,n+2} = d_{n+1}$ car la sous-matrice obtenue en supprimant la dernière ligne et la dernière colonne est $M_{n+1}$.

Le mineur $\Delta_{n+2,\,n+1}$ est le déterminant de la matrice obtenue en supprimant la dernière ligne et l'avant-dernière colonne de $M_{n+2}$ ; la dernière colonne de cette sous-matrice est $(0, \dots, 0, b_{n+1})^T$, et en développant par rapport à cette colonne, il ne reste que le terme $b_{n+1} d_n$. Ainsi $\Delta_{n+2,\,n+1} = b_{n+1} d_n$, et comme $(-1)^{(n+2)+(n+1)} = -1$ :

$$
\begin{aligned}
d_{n+2} &= d_{n+1} - a_{n+1} \cdot (b_{n+1} d_n) \\
&= d_{n+1} - (a_{n+1} b_{n+1}) d_n \\
&= d_{n+1} + d_n.
\end{aligned}
$$

$$\boxed{\forall n \geq 1,\ d_{n+2} = d_{n+1} + d_n.}$$

> [!METHODE]
> Développer un déterminant de matrice tridiagonale selon la première ou la dernière ligne fait apparaître une récurrence d'ordre 2 sur les déterminants — exactement comme ici, où la condition $a_k b_k = -1$ fait disparaître le signe.

### Q27

> [!INDICATION]
> $(d_n)$ et $(F_n)$ vérifient la même récurrence d'ordre 2 ; comparer aussi les deux premiers termes (Q25 et définition de $F$). Conclure par récurrence.

#### Solution

Les suites $(d_n)_{n \geq 1}$ et $(F_n)_{n \geq 1}$ vérifient la même relation de récurrence $u_{n+2} = u_{n+1} + u_n$ (Q26 et définition de Fibonacci) et ont les mêmes valeurs initiales : $d_1 = 1 = F_1$ et $d_2 = 2 = F_2$. Par récurrence, elles coïncident :

$$\boxed{\forall n \geq 1,\ d_n = F_n.}$$

## Problème 2 — Calcul d'une borne inférieure

Rappel de cours : pour minimiser $\int_0^1 \frac{(x^2 - ax - b)^2}{1+x}\,\mathrm{d}x$ sur $(a,b)$, deux méthodes : (1) reconnaître une norme au carré dans un espace préhilbertien de polynômes, et utiliser la projection orthogonale + Pythagore ; (2) développer, obtenir une fonction polynomiale de $(a,b)$, chercher son unique point critique et utiliser le fait que le minimum est atteint. On étudie d'abord

$$m = \inf_{(a,b) \in \mathbb{R}^2} \int_0^1 \frac{(x^2 - ax - b)^2}{1+x}\,\mathrm{d}x,$$

avec $E = \mathbb{R}[X]$ et $\mathbb{R}_1[X]$ le sous-espace des polynômes de degré $\leq 1$.

### Partie I — Étude d'une suite d'intégrales

$I_n = \int_0^1 \frac{x^n}{1+x}\,\mathrm{d}x$.

Rappel de cours : pour faire apparaître une relation entre $I_n$ et $I_{n+1}$, remarquer que $x^n + x^{n+1} = x^n(1+x)$ fait simplifier le dénominateur.

### Q28

> [!INDICATION]
> Primitive de $\frac{1}{1+x}$ : le logarithme. Ne pas oublier de conclure avec les bornes $0$ et $1$.

#### Solution

$$I_0 = \int_0^1 \frac{1}{1+x}\,\mathrm{d}x = \left[\ln(1+x)\right]_0^1 = \ln 2.$$

$$\boxed{I_0 = \ln 2.}$$

### Q29

> [!INDICATION]
> Écrire $I_n + I_{n+1}$ comme une seule intégrale, factoriser $x^n + x^{n+1} = x^n(1+x)$, simplifier par $1+x$, puis intégrer $x^n$.

#### Solution

Pour tout $n \geq 0$ :

$$I_n + I_{n+1} = \int_0^1 \frac{x^n + x^{n+1}}{1+x}\,\mathrm{d}x = \int_0^1 \frac{x^n(1+x)}{1+x}\,\mathrm{d}x = \int_0^1 x^n\,\mathrm{d}x = \frac{1}{n+1}.$$

$$\boxed{\forall n \geq 0,\ I_n + I_{n+1} = \frac{1}{n+1}.}$$

> [!METHODE]
> La relation $I_n + I_{n+1} = \frac{1}{n+1}$ est la clé de toute la partie : elle exprime $I_{n+1}$ en fonction de $I_n$, permet de tout calculer (Q30), de télescoper (Q33) et d'encadrer (Q35).

### Q30

> [!INDICATION]
> Appliquer Q29 successivement avec $n = 0, 1, 2, 3$, en partant de $I_0 = \ln 2$ : chaque fois, $I_{n+1} = \frac{1}{n+1} - I_n$.

#### Solution

D'après Q29 et Q28 :

- $I_1 = 1 - I_0 = 1 - \ln 2$ ;
- $I_2 = \frac{1}{2} - I_1 = \frac{1}{2} - 1 + \ln 2 = \ln 2 - \frac{1}{2}$ ;
- $I_3 = \frac{1}{3} - I_2 = \frac{1}{3} - \ln 2 + \frac{1}{2} = \frac{5}{6} - \ln 2$ ;
- $I_4 = \frac{1}{4} - I_3 = \frac{1}{4} - \frac{5}{6} + \ln 2 = \ln 2 - \frac{7}{12}$.

On retrouve bien

$$\boxed{I_4 = -\frac{7}{12} + \ln 2.}$$

### Q31

> [!INDICATION]
> Comparer les intégrandes : sur $[0,1]$, que vaut le signe de $x^{n+1} - x^n$ ?

#### Solution

Pour $x \in [0, 1]$ et $n \geq 0$, on a $0 \leq x^{n+1} \leq x^n$, donc $\frac{x^{n+1}}{1+x} \leq \frac{x^n}{1+x}$ et, par positivité de l'intégrale :

$$I_{n+1} \leq I_n.$$

La suite $(I_n)_{n \geq 0}$ est **décroissante**.

### Q32

> [!INDICATION]
> Chercher un minorant de $I_n$ et utiliser Q31. Quelle relation la limite doit-elle vérifier d'après Q29 ?

#### Solution

$(I_n)$ est décroissante (Q31) et minorée par $0$ (intégrande positive), donc elle converge vers un réel $\ell \geq 0$. En passant à la limite dans Q29 ($I_n + I_{n+1} = \frac{1}{n+1} \to 0$) :

$$2\ell = 0, \quad \text{donc} \quad \ell = 0.$$

$$\boxed{(I_n) \text{ converge et } \lim_{n \to +\infty} I_n = 0.}$$

### Q33

> [!INDICATION]
> D'après Q29, $I_n = \frac{1}{n} - I_{n-1}$ : itérer cette relation pour faire apparaître une somme alternée, puis démontrer la formule par récurrence.

> [!INDICATION]
> Multiplier la relation de Q29 par $(-1)^{n+1}$, puis repérer le terme auquel appliquer l'hypothèse de récurrence.

#### Solution

Montrons par récurrence que $\forall n \geq 1$ :

$$(-1)^n I_n = \ln 2 + \sum_{k=1}^{n} \frac{(-1)^k}{k}.$$

- Initialisation ($n = 1$) : $-I_1 = -(1 - \ln 2) = \ln 2 - 1 = \ln 2 + \frac{(-1)^1}{1}$, ce qui est la formule au rang $1$.
- Hérédité : si la formule est vraie au rang $n$, alors d'après Q29, $I_{n+1} = \frac{1}{n+1} - I_n$, donc

$$
\begin{aligned}
(-1)^{n+1} I_{n+1} &= \frac{(-1)^{n+1}}{n+1} + (-1)^n I_n \\
&= \frac{(-1)^{n+1}}{n+1} + \ln 2 + \sum_{k=1}^{n} \frac{(-1)^k}{k} \\
&= \ln 2 + \sum_{k=1}^{n+1} \frac{(-1)^k}{k}.
\end{aligned}
$$

$$\boxed{\forall n \geq 1,\ (-1)^n I_n = \ln 2 + \sum_{k=1}^{n} \frac{(-1)^k}{k}.}$$

### Q34

> [!INDICATION]
> Isoler la somme partielle dans la formule de Q33, puis passer à la limite : que vaut $\lim (-1)^n I_n$ ?

#### Solution

D'après Q33, $\sum_{k=1}^{n} \frac{(-1)^k}{k} = (-1)^n I_n - \ln 2$. Or $I_n \to 0$ (Q32), donc $(-1)^n I_n \to 0$, et la série $\sum_{n \geq 1} \frac{(-1)^n}{n}$ converge, de somme $-\ln 2$ :

$$\boxed{\sum_{n \geq 1} \frac{(-1)^n}{n} = -\ln 2.}$$

> [!METHODE]
> En changeant le signe de la somme, on retrouve $\sum_{n\geq 1} \frac{(-1)^{n+1}}{n} = \ln 2$. Il s'agit de la série entière de $\ln(1+x)$ centrée en $0$ et évaluée en $1$. L'argument de Q33 et Q34 justifie l'égalité au bord de l'intervalle de convergence.

### Q35

> [!INDICATION]
> Encadrer $I_n$ grâce à Q29 et à la décroissance : écrire $I_{n-1} + I_n = \frac{1}{n}$ et $I_n + I_{n+1} = \frac{1}{n+1}$, puis utiliser $I_{n+1} \leq I_n \leq I_{n-1}$.

> [!INDICATION]
> Multiplier l'encadrement par $2n$ pour obtenir deux bornes qui ont la même limite.

#### Solution

D'après Q29 appliquée à $n-1$ (pour $n \geq 1$) : $I_{n-1} + I_n = \frac{1}{n}$. Comme $(I_n)$ est décroissante, $I_n \leq I_{n-1}$, donc

$$\frac{1}{n} = I_{n-1} + I_n \geq 2I_n \implies I_n \leq \frac{1}{2n}.$$

D'autre part, Q29 donne $I_n + I_{n+1} = \frac{1}{n+1}$, et $I_{n+1} \leq I_n$, donc

$$\frac{1}{n+1} = I_n + I_{n+1} \leq 2I_n \implies I_n \geq \frac{1}{2(n+1)}.$$

Ainsi

$$\boxed{\forall n \geq 1,\ \frac{1}{2(n+1)} \leq I_n \leq \frac{1}{2n}.}$$

Par encadrement, $2n I_n \to 1$, donc

$$\boxed{I_n \underset{n \to +\infty}{\sim} \frac{1}{2n}.}$$

### Partie II — Étude d'un produit scalaire

$$\forall (P, Q) \in E^2,\ \langle P, Q \rangle = \int_0^1 \frac{P(x)Q(x)}{1+x}\,\mathrm{d}x.$$

Rappel de cours : pour montrer qu'une forme bilinéaire symétrique est un produit scalaire, vérifier bilinéarité, symétrie, positivité, et le caractère défini (intégrale nulle d'une fonction continue positive sur un segment de longueur non nulle = fonction nulle). La projection orthogonale sur un sous-espace de dimension finie existe et est unique, et $x - p_F(x)$ est orthogonal à $F$. Pythagore : $\|u + v\|^2 = \|u\|^2 + \|v\|^2$ si $u \perp v$.

### Q36

> [!INDICATION]
> Vérifier les axiomes un par un. La linéarité de l'intégrale donne la bilinéarité ; pour le caractère défini, utiliser la continuité de $P^2/(1+x)$.

> [!INDICATION]
> Combien de racines un polynôme non nul peut-il avoir ? Utiliser cette propriété si l'intégrale de $P^2/(1+x)$ est nulle.

#### Solution

Pour tous $P,Q \in E$, la fonction $x \mapsto \frac{P(x)Q(x)}{1+x}$ est continue sur $[0,1]$ car $1+x \geq 1$ sur ce segment. L'intégrale est donc bien définie.

- **Bilinéarité** : linéarité de l'intégrale par rapport à $P$ et à $Q$ (le dénominateur $1+x$ ne dépend pas de $P, Q$).
- **Symétrie** : $P(x)Q(x) = Q(x)P(x)$.
- **Positivité** : $\langle P, P \rangle = \int_0^1 \frac{P(x)^2}{1+x}\,\mathrm{d}x \geq 0$.
- **Caractère défini** : si $\langle P, P \rangle = 0$, la fonction continue et positive $x \mapsto \frac{P(x)^2}{1+x}$ a une intégrale nulle sur $[0,1]$, donc est nulle sur $[0,1]$ ; ainsi $P$ possède une infinité de racines, donc $P = 0$ (polynôme nul).

C'est un **produit scalaire** sur $E = \mathbb{R}[X]$. On note $\|\cdot\|$ la norme associée.

### Q37

> [!INDICATION]
> Calculer $\langle 1, X \rangle$ : c'est une des intégrales $I_n$ de la partie I. Conclure (est-ce nul ?).

#### Solution

$$\langle 1, X \rangle = \int_0^1 \frac{x}{1+x}\,\mathrm{d}x = I_1 = 1 - \ln 2 \neq 0.$$

Les vecteurs $1$ et $X$ **ne sont pas orthogonaux** pour ce produit scalaire.

> [!PIEGE]
> Ce produit scalaire n'est pas le produit scalaire usuel $\int_0^1 P Q$ : le poids $\frac{1}{1+x}$ change les valeurs (ici $I_1 \neq \frac{1}{2}$). Toujours calculer avec le poids.

### Q38

> [!INDICATION]
> Quelle est la dimension de $\mathbb{R}_1[X]$ ? Dans quelle base peut-on écrire le projeté ?

#### Solution

$\mathbb{R}_1[X]$ est un sous-espace vectoriel de dimension finie ($2$) de l'espace préhilbertien $(E, \langle \cdot, \cdot \rangle)$. La projection orthogonale d'un vecteur sur un sous-espace de dimension finie existe et est unique : il existe donc un unique couple $(\alpha, \beta) \in \mathbb{R}^2$ tel que

$$L(X^2) = \alpha X + \beta.$$

### Q39

> [!INDICATION]
> Quelle propriété du vecteur $x-p_F(x)$ caractérise le projeté orthogonal $p_F(x)$ sur $F$ ?

> [!INDICATION]
> Traduire cette propriété sur les deux vecteurs de la base $(1,X)$, puis reconnaître les intégrales de la partie I.

#### Solution

Par définition de la projection orthogonale, $X^2 - L(X^2)$ est orthogonal à tout vecteur de $\mathbb{R}_1[X]$, en particulier à $1$ et à $X$ :

$$\langle X^2 - \alpha X - \beta, 1 \rangle = 0 \quad \text{et} \quad \langle X^2 - \alpha X - \beta, X \rangle = 0.$$

Ce qui donne, en développant :

$$
\begin{cases}
I_2 - \alpha I_1 - \beta I_0 = 0 \\
I_3 - \alpha I_2 - \beta I_1 = 0
\end{cases}
\iff
\begin{cases}
I_1 \alpha + I_0 \beta = I_2 \\
I_2 \alpha + I_1 \beta = I_3.
\end{cases}
$$

$$\boxed{\begin{cases} I_1 \alpha + I_0 \beta = I_2 \\ I_2 \alpha + I_1 \beta = I_3. \end{cases}}$$

> [!METHODE]
> Les équations normales de la projection orthogonale s'obtiennent toujours en écrivant que le résidu est orthogonal à chaque vecteur d'une base de l'espace d'arrivée — ici $(1, X)$.

### Q40

> [!INDICATION]
> Reconnaître dans l'intégrale le carré d'une norme. Que peut-on en déduire pour l'existence de la borne inférieure ?

> [!INDICATION]
> Faire apparaître $L(X^2)$ en l'ajoutant et en le retranchant dans $X^2-aX-b$. Appliquer Pythagore et étudier le cas d'égalité.

#### Solution

Pour tout $(a, b) \in \mathbb{R}^2$, le polynôme $X^2 - aX - b$ appartient à $E$ et

$$f(a, b) = \int_0^1 \frac{(x^2 - ax - b)^2}{1+x}\,\mathrm{d}x = \|X^2 - aX - b\|^2.$$

L'ensemble des réels $f(a,b)$ est non vide et minoré par $0$, donc $m = \inf f$ existe dans $\mathbb{R}$. Décomposons :

$$X^2 - aX - b = \underbrace{X^2 - L(X^2)}_{\perp \mathbb{R}_1[X]} + \underbrace{L(X^2) - aX - b}_{\in \mathbb{R}_1[X]}.$$

Par le théorème de Pythagore :

$$
\begin{aligned}
\|X^2 - aX - b\|^2 &= \|X^2 - L(X^2)\|^2 + \|L(X^2) - aX - b\|^2 \\
&\geq \|X^2 - L(X^2)\|^2 \\
&= \|X^2 - \alpha X - \beta\|^2,
\end{aligned}
$$

avec égalité si et seulement si $L(X^2) = aX + b$, c'est-à-dire $(a, b) = (\alpha, \beta)$ (la famille $(X, 1)$ est libre). Par conséquent :

$$\boxed{m = \|X^2 - \alpha X - \beta\|^2.}$$

> [!METHODE]
> Pour un sous-espace $F$ de dimension finie, le minimum de $\|y-u\|^2$ lorsque $u$ parcourt $F$ vaut $\|y-p_F(y)\|^2$. Il est atteint uniquement pour $u=p_F(y)$, d'après le théorème de Pythagore.

### Partie III — Utilisation d'une fonction de deux variables

$$f(a, b) = \int_0^1 \frac{(x^2 - ax - b)^2}{1+x}\,\mathrm{d}x.$$

Dans cette partie, l'énoncé admet que $f$ atteint son minimum en un unique couple. On cherche ce couple sans utiliser le produit scalaire. Pour une fonction de classe $C^1$ sur un ouvert, tout point où elle atteint un extremum local est un point critique.

### Q41

> [!INDICATION]
> Développer $(x^2 - ax - b)^2$ comme un trinôme au carré (penser $(u+v+w)^2$), puis intégrer terme à terme avec les $I_n$.

#### Solution

En développant le carré :

$$(x^2 - ax - b)^2 = x^4 + a^2 x^2 + b^2 - 2a x^3 - 2b x^2 + 2ab x.$$

Par linéarité de l'intégrale :

$$
\begin{aligned}
f(a, b) &= I_4 + a^2 I_2 + b^2 I_0 - 2a I_3 - 2b I_2 + 2ab I_1 \\
&= a^2 I_2 + b^2 I_0 + 2ab I_1 - 2a I_3 - 2b I_2 + I_4.
\end{aligned}
$$

$$\boxed{f(a, b) = a^2 I_2 + b^2 I_0 + 2ab I_1 - 2a I_3 - 2b I_2 + I_4.}$$

### Q42

> [!INDICATION]
> Regarder l'expression de Q41 : de quelle nature est $f$ en $(a,b)$ ?

#### Solution

D'après Q41, $f$ est un **polynôme en les deux variables $(a, b)$** (les $I_k$ sont des constantes), donc ses dérivées partielles sont elles-mêmes polynomiales et continues. Ainsi $f$ est de classe $C^1$ sur $\mathbb{R}^2$.

### Q43

> [!INDICATION]
> Calculer $\frac{\partial f}{\partial a}$ et $\frac{\partial f}{\partial b}$ (Q41) ; un point critique annule les deux. On obtient un système linéaire en $(a,b)$.

> [!INDICATION]
> Simplifier le déterminant du système à l'aide de Q28 et Q30. L'encadrement de $\ln 2$ fourni par l'énoncé permet-il d'exclure la valeur zéro ?

#### Solution

Les dérivées partielles de $f$ (Q41) sont :

$$
\begin{aligned}
\frac{\partial f}{\partial a}(a, b) &= 2a I_2 + 2b I_1 - 2I_3, \\
\frac{\partial f}{\partial b}(a, b) &= 2b I_0 + 2a I_1 - 2I_2.
\end{aligned}
$$

Ainsi, $(a,b)$ est un point critique si et seulement si les deux dérivées partielles s'y annulent, ce qui équivaut au système

$$
\begin{cases}
I_2 a + I_1 b = I_3 \\
I_1 a + I_0 b = I_2.
\end{cases}
$$

Son déterminant vaut

$$
\begin{aligned}
D &= I_0 I_2 - I_1^2 = \ln 2 \left(\ln 2 - \frac{1}{2}\right) - (1 - \ln 2)^2 \\
&= (\ln 2)^2 - \frac{1}{2}\ln 2 - 1 + 2\ln 2 - (\ln 2)^2 = \frac{3}{2}\ln 2 - 1.
\end{aligned}
$$

Comme $\ln 2 \in [0.68, 0.7]$, on a $D \in [\frac{3}{2} \times 0.68 - 1,\ \frac{3}{2} \times 0.7 - 1] = [0.02, 0.05]$, donc $D > 0$ : le système admet une unique solution. **$f$ admet un unique point critique sur $\mathbb{R}^2$.**

> [!PIEGE]
> L'unicité d'un point critique ne suffit pas à prouver l'existence d'un minimum. Un point critique isolé peut aussi être un maximum ou un point selle. Repérer l'hypothèse donnée au début de la partie III.

### Q44

> [!INDICATION]
> Quelle condition nécessaire vérifie le couple où $f$ atteint son minimum sur l'ouvert $\mathbb{R}^2$ ?

> [!INDICATION]
> Dans le système de Q43, éliminer successivement $b$ puis $a$ par combinaison des deux équations. Remplacer ensuite les intégrales par leurs valeurs.

#### Solution

L'énoncé admet que $f$ atteint son minimum en un couple $(a^*,b^*)$. Comme $f$ est de classe $C^1$ sur l'ouvert $\mathbb{R}^2$ (Q42), ses deux dérivées partielles s'y annulent en ce couple. Il s'agit donc de l'unique point critique trouvé en Q43.

Notons $L_1$ et $L_2$ les deux équations de Q43, dans cet ordre. Les combinaisons $I_0 L_1 - I_1 L_2$ et $I_2 L_2 - I_1 L_1$ donnent respectivement

$$
\begin{aligned}
D a^* &= I_0 I_3 - I_1 I_2, \\
D b^* &= I_2^2 - I_1 I_3.
\end{aligned}
$$

En remplaçant les intégrales par leurs valeurs (Q28 et Q30) et en divisant par $D > 0$, on obtient

$$\boxed{(a^*, b^*) = \left(\frac{\frac{1}{2} - \frac{2}{3}\ln 2}{\frac{3}{2}\ln 2 - 1},\ \frac{\frac{5}{6}\ln 2 - \frac{7}{12}}{\frac{3}{2}\ln 2 - 1}\right).}$$

Pour vérification, avec $\ln 2 \approx 0{,}693147$, on trouve $(a^*, b^*) \approx (0{,}954,\,-0{,}144)$. La borne inférieure vaut $m = f(a^*, b^*)$.

> [!METHODE]
> Quand on sait qu'un minimum est atteint sur un ouvert, l'unicité du point critique d'une fonction de classe $C^1$ permet d'identifier le minimiseur. Ici, $(a^*, b^*)$ coïncide avec $(\alpha, \beta)$ de la partie II, car les systèmes de Q39 et Q43 sont identiques à l'ordre des équations près.

## Bilan

- **Exercice** : la minoration $e^x \geq 1+x$ (étude des variations en Q3) appliquée à $x = 1/k$ et le produit télescopique $\prod_{k=1}^n \frac{k+1}{k} = n+1$ donnent $e^{H_n} \geq n+1$, d'où la divergence de la série harmonique ; dans l'urne, $X_k \sim \mathcal{B}(1/k)$, $\mathbb{E}(Z_n) = H_n$ par linéarité de l'espérance, et $n = 54$ garantit $\mathbb{E}(Z_n) > 4$ via $e^4 < 55$.
- **Problème 1** : pour $M_3$, $\chi_{M_3}(X) = (X-1)(X^2-2X+3)$, valeurs propres $1$, $1 \pm i\sqrt{2}$, $\det M_3 = 3$, diagonalisable dans $\mathbb{C}$ seulement (pas dans $\mathbb{R}$) ; la conjugaison des vecteurs propres vient des coefficients réels. Pour $M_2$, $\chi_{M_2}(X) = (X-1)^2+1$ : ni diagonalisable ni trigonalisable dans $\mathbb{R}$ lorsque ses coefficients sont réels, diagonalisable dans $\mathbb{C}$, $\det M_2 = 2$. Fibonacci : $F_n = \frac{\varphi^{n+1} - \psi^{n+1}}{\sqrt{5}}$ (Binet) ; `Fibo` recalcule des sous-arbres entiers tandis que `FiboV2` effectue un nombre linéaire d'additions. Enfin $d_{n+2} = d_{n+1} + d_n$ (développement selon la dernière ligne) avec $d_1 = 1$, $d_2 = 2$, donc $d_n = F_n$.
- **Problème 2** : on calcule $I_0 = \ln 2$, puis la relation $I_n + I_{n+1} = \frac{1}{n+1}$ donne $I_1 = 1 - \ln 2$, $I_2 = \ln 2 - \frac{1}{2}$, $I_3 = \frac{5}{6} - \ln 2$ et $I_4 = \ln 2 - \frac{7}{12}$. La comparaison des intégrandes établit la décroissance de $(I_n)$. Avec la relation de récurrence, on en déduit la limite nulle et l'équivalent $I_n \sim \frac{1}{2n}$. L'identité de Q33 donne alors $\sum_{n\geq 1} \frac{(-1)^n}{n} = -\ln 2$. Le produit scalaire $\int_0^1 \frac{PQ}{1+x}$ fait de la minimisation une projection orthogonale de $X^2$ sur $\mathbb{R}_1[X]$ : $m = \|X^2 - \alpha X - \beta\|^2$ avec $(\alpha, \beta)$ solution des équations normales. La fonction $f$ admet un unique point critique car $I_0 I_2 - I_1^2 = \frac{3}{2}\ln 2 - 1 > 0$ (encadrement de $\ln 2$). Le minimum étant atteint par hypothèse en partie III, il l'est en ce point $(a^*, b^*) \approx (0{,}954, -0{,}144)$ — le même couple que $(\alpha, \beta)$.

Méthodes à retenir : minoration $e^x \geq 1+x$ et produit télescopique (Q3-Q5) ; loi de Bernoulli dans une urne et linéarité de l'espérance (Q7-Q8) ; réduction d'une matrice $3 \times 3$ et conjugaison des vecteurs propres d'une matrice réelle (Q12-Q17) ; critères de diagonalisabilité/trigonalisabilité selon le corps (Q19-Q20) ; déterminant d'une matrice tridiagonale par développement selon la dernière ligne (Q26) ; équation caractéristique d'une récurrence d'ordre 2 (Q23) ; complexité d'un algorithme récursif naïf vs itératif (Q24) ; relation $I_n + I_{n+1} = \frac{1}{n+1}$ pour calculer, télescoper et encadrer (Q29-Q35) ; équations normales et Pythagore pour une minimisation par projection orthogonale (Q39-Q40) ; identification du minimiseur par l'unique point critique lorsque le minimum est atteint (Q43-Q44).

Prérequis à revoir si besoin : séries de Riemann et définition de la convergence d'une série ; étude des variations d’une fonction ; loi de Bernoulli et linéarité de l'espérance ; polynôme caractéristique, diagonalisabilité et trigonalisabilité ; suites récurrentes linéaires d'ordre 2 ; déterminants (développement, cofacteurs) ; produits scalaires, projection orthogonale, théorème de Pythagore ; fonctions de deux variables (dérivées partielles, point critique, condition nécessaire d'extremum).

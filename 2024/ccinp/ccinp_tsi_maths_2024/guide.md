# CCINP TSI — Maths 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique de mathématiques de la filière TSI, durée 4 heures, **calculatrices interdites**. Le sujet comporte **un exercice et deux problèmes indépendants**, soit **44 questions** (Q1 à Q44), d'assez inégale difficulté.

- **Exercice (Q1 à Q9)** — *séries numériques et probabilités* : on démontre la divergence de la série harmonique par la minoration $e^x \geq 1+x$ et un produit télescopique, puis on applique le résultat à une urne où la probabilité de tirer la boule noire au $k$-ième tirage vaut $1/k$. C'est un exercice classique, très guidé, idéal pour prendre des points rapidement.
- **Problème 1 (Q10 à Q27)** — *algèbre linéaire, suites et algorithmique* : matrices tridiagonales $M_n$ à diagonale unité vérifiant $a_k b_k = -1$. Partie I ($n = 3$) : réduction complète (polynôme caractéristique, valeurs propres, vecteurs propres, conjugaison). Partie II ($n = 2$) : diagonalisabilité dans $\mathbb{R}$ et dans $\mathbb{C}$, déterminant. Partie III : suite de Fibonacci, formule de Binet et fonction Python récursive (schéma d'appels, complexité exponentielle, version itérative). Partie IV : déterminant $d_n = \det M_n$ par récurrence, égal à $F_n$. Les quatre parties sont indépendantes.
- **Problème 2 (Q28 à Q44)** — *intégration, produit scalaire, optimisation* : calcul du minimum $m = \inf_{(a,b) \in \mathbb{R}^2} \int_0^1 \frac{(x^2-ax-b)^2}{1+x}\,\mathrm{d}x$. Partie I : les intégrales $I_n = \int_0^1 \frac{x^n}{1+x}\,\mathrm{d}x$ et la relation clé $I_n + I_{n+1} = \frac{1}{n+1}$. Partie II : produit scalaire $\langle P,Q\rangle = \int_0^1 \frac{PQ}{1+x}\,\mathrm{d}x$, projection orthogonale de $X^2$ sur $\mathbb{R}_1[X]$, Pythagore. Partie III : la même minimisation vue comme fonction de deux variables, point critique unique et minimum atteint.

Notions du programme mobilisées : séries numériques (séries de Riemann, critère de convergence), convexité de l'exponentielle, probabilités discrètes (loi de Bernoulli, linéarité de l'espérance), réduction des matrices (polynôme caractéristique, diagonalisabilité, trigonalisabilité, conjugaison), suites récurrentes linéaires d'ordre 2, algorithmique (récursivité, complexité), déterminants, intégration, produits scalaires et projection orthogonale, fonctions de deux variables (points critiques, coercivité, matrice hessienne/quadratique).

Questions abordables à ne pas laisser passer : Q1, Q2, Q3, Q6, Q7, Q8, Q10, Q11, Q18, Q21, Q22, Q25, Q28, Q29, Q30, Q36, Q37, Q41, Q42. Questions plus techniques : Q4-Q5 (produit télescopique), Q12-Q16 (réduction de $M_3$), Q19 (trigonalisabilité), Q23 (Binet), Q24 (complexité), Q26 (développement du déterminant), Q33-Q35 (série alternée, équivalent), Q39-Q40 (projection, Pythagore), Q43-Q44 (unicité du point critique, coercivité). Gestion du temps : compter environ 45 min pour l'exercice, 1 h 30 pour le problème 1, 1 h 30 pour le problème 2, en gardant 15 min de relecture.

## Exercice — Autour de la série harmonique

Rappel de cours : une série $\sum u_n$ converge si la suite des sommes partielles $S_n = \sum_{k=0}^n u_k$ admet une limite finie ; les séries de Riemann $\sum \frac{1}{n^\alpha}$ convergent si et seulement si $\alpha > 1$. L'exponentielle est convexe, donc au-dessus de chacune de ses tangentes, en particulier $e^x \geq 1+x$ (tangente en $0$).

### Q1

> [!INDICATION]
> Il suffit de recopier la définition du cours : convergence d'une série = convergence de la suite de ses sommes partielles.

#### Solution

Soit $(u_n)_{n \geq 0}$ une suite de nombres réels ou complexes. La série $\sum_{n \geq 0} u_n$ **converge** si la suite des sommes partielles $S_n = \sum_{k=0}^{n} u_k$ admet une limite finie lorsque $n \to +\infty$ ; cette limite est la **somme** de la série. Dans le cas contraire, la série diverge.

### Q2

> [!INDICATION]
> C'est le résultat classique sur les séries de Riemann : distinguer le cas $\alpha \leq 1$ (divergence) du cas $\alpha > 1$ (convergence).

> [!INDICATION]
> Pour $\alpha > 1$, comparer à une intégrale (ou utiliser les sommes de Riemann de $x \mapsto x^{-\alpha}$) ; pour $0 < \alpha \leq 1$, minorer par la série harmonique ; pour $\alpha \leq 0$, le terme général ne tend pas vers $0$.

#### Solution

La série de Riemann $\sum_{n \geq 1} \frac{1}{n^\alpha}$ converge si et seulement si $\alpha > 1$ :

$$\boxed{\sum_{n \geq 1} \frac{1}{n^\alpha} \text{ converge } \iff \alpha > 1.}$$

### Q3

> [!INDICATION]
> Étudier la fonction $g : x \mapsto e^x - 1 - x$ : signe de sa dérivée, minimum, valeur en ce minimum.

> [!INDICATION]
> Variante : la convexité de l'exponentielle place son graphe au-dessus de sa tangente en $0$.

#### Solution

Soit $g : x \mapsto e^x - 1 - x$ sur $\mathbb{R}$. Alors $g'(x) = e^x - 1$, qui s'annule en $x = 0$ uniquement, est négative sur $]-\infty, 0[$ et positive sur $]0, +\infty[$ : $g$ admet un minimum global en $0$, avec $g(0) = 0$. Donc $g(x) \geq 0$ pour tout réel $x$, soit

$$\boxed{\forall x \in \mathbb{R},\ e^x \geq 1 + x.}$$

> [!METHODE]
> Pour minorer $e^u$ par une expression affine en $u$, penser à la tangente de l'exponentielle en un point (ici $0$, tangente $y = 1 + x$).

### Q4

> [!INDICATION]
> Appliquer Q3 à chaque $x = \frac{1}{k}$, puis passer au produit sur $k = 1, \dots, n$ : l'exponentielle d'une somme devient un produit d'exponentielles.

> [!INDICATION]
> Reconnaître dans $1 + \frac{1}{k}$ le quotient $\frac{k+1}{k}$ et faire télescoper le produit.

#### Solution

Appliquée à $x = \frac{1}{k}$ (Q3), l'inégalité $e^x \geq 1 + x$ donne $e^{1/k} \geq 1 + \frac{1}{k}$ pour tout $k \geq 1$. En passant au produit sur $k = 1, \dots, n$ :

$$e^{H_n} = \prod_{k=1}^{n} e^{1/k} \geq \prod_{k=1}^{n} \left(1 + \frac{1}{k}\right).$$

Or $1 + \frac{1}{k} = \frac{k+1}{k}$, donc le produit télescope :

$$\prod_{k=1}^{n} \frac{k+1}{k} = \frac{2}{1} \cdot \frac{3}{2} \cdots \frac{n+1}{n} = n+1.$$

D'où

$$\boxed{\forall n \geq 1,\ e^{H_n} \geq n+1.}$$

> [!PIEGE]
> Ne pas sommer les inégalités $e^{1/k} \geq 1 + \frac{1}{k}$ (on obtiendrait seulement $e^{H_n} \geq n + H_n$) : c'est le **produit** qui télescope, pas la somme.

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
> Reconnaître une loi de Bernoulli ; l'espérance d'une Bernoulli de paramètre $p$ est $p$.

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
> Linéarité de l'espérance : $\mathbb{E}(\sum X_k) = \sum \mathbb{E}(X_k)$ toujours, même sans indépendance. C'est ce qui rend le calcul immédiat ici.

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

Rappel de cours : pour $A \in M_n(\mathbb{C})$, $\chi_A(X) = \det(XI_n - A)$ ; les racines de $\chi_A$ dans $\mathbb{K}$ sont les valeurs propres de $A$ dans $\mathbb{K}$. $A$ est diagonalisable dans $\mathbb{K}$ si et seulement si $\chi_A$ est scindé dans $\mathbb{K}$ à racines simples (ou plus généralement si la dimension de chaque sous-espace propre vaut la multiplicité de la racine). $A$ est trigonalisable dans $\mathbb{K}$ si et seulement si $\chi_A$ est scindé dans $\mathbb{K}$. Enfin $\det A = (-1)^n \chi_A(0) = \prod \lambda_i$. Si $A$ est réelle et $AX = zX$, alors $A\overline{X} = \overline{z}\,\overline{X}$.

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
> Si ce noyau est non trivial, $1$ est valeur propre de $M_3$ — et c'est bien un réel.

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
> Un polynôme caractéristique scindé à racines simples entraîne la diagonalisabilité ; la dimension de chaque sous-espace propre est alors la multiplicité de la racine, ici $1$.

#### Solution

Dans $\mathbb{C}$, $\chi_{M_3}(X) = (X-1)\left[(X-1)^2 + 2\right]$ admet trois racines simples :

$$1, \qquad 1 + i\sqrt{2}, \qquad 1 - i\sqrt{2}.$$

Ce sont trois valeurs propres complexes distinctes de $M_3$ : une seule est réelle ($\lambda = 1$), les deux autres sont conjuguées ($\mu = 1 + i\sqrt{2}$ et $\overline{\mu} = 1 - i\sqrt{2}$). Le polynôme caractéristique étant scindé dans $\mathbb{C}$ à racines simples, **$M_3$ est diagonalisable dans $\mathbb{C}$**, et chaque sous-espace propre est de dimension $1$ (racine simple).

> [!PIEGE]
> « Scindé dans $\mathbb{C}$ » ne suffit pas pour la diagonalisabilité dans $\mathbb{R}$ : ici $\chi_{M_3}$ n'est pas scindé dans $\mathbb{R}$, donc $M_3$ n'est pas diagonalisable dans $\mathbb{R}$ (ni trigonalisable dans $\mathbb{R}$).

### Q15

> [!INDICATION]
> $E_\lambda(M_3) = \ker(M_3 - I_3)$ : résoudre le système linéaire $(M_3 - I_3)X = 0$ (déjà calculé en Q11).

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
> Appliquer ce résultat général à $N = M_3$ (réelle) et au vecteur propre trouvé en Q16 : le conjugué du vecteur propre pour $\mu$ est vecteur propre pour $\overline{\mu}$.

#### Solution

Soit $N \in M_3(\mathbb{R})$ (ou plus généralement $M_n(\mathbb{R})$), $z \in \mathbb{C}$ et $X \in M_{3,1}(\mathbb{C})$ tels que $NX = zX$. En passant au conjugué (les coefficients de $N$ sont réels, donc $\overline{N} = N$) :

$$N\overline{X} = \overline{NX} = \overline{zX} = \overline{z}\,\overline{X}.$$

Donc $\overline{X}$ est vecteur propre de $N$ associé à la valeur propre $\overline{z}$.

Appliqué à $N = M_3$ (matrice réelle), $z = \mu = 1 + i\sqrt{2}$ et $X = (1, i\sqrt{2}, -1)^T$ (Q16), le vecteur $\overline{X} = \begin{pmatrix} 1 \\ -i\sqrt{2} \\ -1 \end{pmatrix}$ est vecteur propre de $M_3$ pour $\overline{\mu} = 1 - i\sqrt{2}$. Une base de $E_{\overline{\mu}}(M_3)$ est donc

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
> Polynôme caractéristique scindé dans $\mathbb{C}$ à racines simples = diagonalisable dans $\mathbb{C}$.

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

Rappel de cours : une suite récurrente linéaire d'ordre 2, $u_{n+2} = a u_{n+1} + b u_n$, a pour équation caractéristique $r^2 = a r + b$ ; si elle a deux racines distinctes $r_1, r_2$, alors $u_n = A r_1^n + B r_2^n$, avec $A, B$ déterminés par $u_0, u_1$. Pour la complexité : un algorithme récursif qui fait deux appels à chaque étape a un nombre d'appels qui satisfait lui-même une récurrence d'ordre 2.

### Q22

> [!INDICATION]
> Récurrence double (ou récurrence forte) sur $n$ : initialisation aux rangs $0$ et $1$, hérédité en ajoutant deux entiers.

#### Solution

Initialisation : $F_0 = 1 \in \mathbb{N}$ et $F_1 = 1 \in \mathbb{N}$. Hérédité : si $F_n \in \mathbb{N}$ et $F_{n+1} \in \mathbb{N}$, alors $F_{n+2} = F_{n+1} + F_n \in \mathbb{N}$. Par récurrence (double), $\forall n \in \mathbb{N},\ F_n \in \mathbb{N}$.

### Q23

> [!INDICATION]
> Écrire l'équation caractéristique $r^2 = r + 1$ et la résoudre : on trouve deux racines distinctes, dont l'une est le nombre d'or.

> [!INDICATION]
> Écrire $F_n = A\varphi^n + B\psi^n$, puis déterminer $A$ et $B$ grâce à $F_0 = F_1 = 1$. Simplifier avec $\varphi - \psi = \sqrt{5}$ et $\varphi + \psi = 1$.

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
> Comme $|\psi| < 1$, on a l'approximation $F_n \approx \frac{\varphi^{n+1}}{\sqrt{5}}$ (formule de Binet), utile pour les équivalents et les complexités.

### Q24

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

> [!INDICATION]
> Pour le schéma : dérouler l'arbre des appels, un niveau par génération, en notant les appels terminaux (`n <= 1`).

**b)** Notons $c(n)$ le nombre total d'appels (nœuds de l'arbre) engendrés par `Fibo(n)`. Alors $c(0) = c(1) = 1$ et, pour $n \geq 2$, chaque appel engendre deux sous-appels :

$$c(n) = c(n-1) + c(n-2) + 1.$$

En posant $d(n) = c(n) + 1$, on obtient $d(n) = d(n-1) + d(n-2)$ avec $d(0) = d(1) = 2$, donc $d(n) = 2F_n$ et $c(n) = 2F_n - 1$. Comme $F_n \sim \frac{\varphi^{n+1}}{\sqrt{5}}$ (Q23, avec $|\psi| < 1$), le nombre d'appels croît **exponentiellement** en $\varphi^n$ : la complexité de `Fibo` est en $O(\varphi^n)$. Les mêmes sous-problèmes (par exemple `Fibo(2)`) sont recalculés de nombreuses fois.

> [!INDICATION]
> Pour la complexité : compter les appels, pas les additions. Le nombre d'appels $c(n)$ vérifie la même récurrence que Fibonacci, à une constante près — d'où l'exponentielle.

**c)** Version itérative, de coût linéaire en $n$ et constant en mémoire :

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

> [!INDICATION]
> Pour `FiboV2` : remplacer la récursion par une boucle qui fait avancer le couple $(F_{k-1}, F_k)$ ; coût $O(n)$ en temps, $O(1)$ en mémoire.

> [!METHODE]
> Dès qu'un algorithme récursif recalcule plusieurs fois les mêmes sous-résultats (ici `Fibo(2)`, `Fibo(1)`…), penser à une version itérative (ou à la mémoïsation) pour passer d'un coût exponentiel à un coût polynomial.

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
> Développer $d_{n+2} = \det M_{n+2}$ par rapport à la dernière ligne, qui ne contient que $a_{n+1}$ et $1$. Le cofacteur du $1$ est $d_{n+1}$.

> [!INDICATION]
> Le mineur associé à $a_{n+1}$ se calcule en développant par rapport à sa dernière colonne (qui ne contient que $b_{n+1}$) : il vaut $b_{n+1} d_n$, au signe près. Utiliser $a_{n+1} b_{n+1} = -1$.

#### Solution

Soit $n \geq 1$. La dernière ligne de $M_{n+2}$ est $(0, \dots, 0, a_{n+1}, 1)$. En développant $\det M_{n+2}$ par rapport à cette dernière ligne :

$$d_{n+2} = a_{n+1} \cdot C_{n+2,\,n+1} + 1 \cdot C_{n+2,\,n+2},$$

où $C_{i,j} = (-1)^{i+j} \Delta_{i,j}$ désigne le cofacteur. On a $C_{n+2,\,n+2} = d_{n+1}$ (mineur = $M_{n+1}$).

Le mineur $\Delta_{n+2,\,n+1}$ est le déterminant de la matrice obtenue en supprimant la dernière ligne et l'avant-dernière colonne de $M_{n+2}$ ; sa dernière colonne est $(0, \dots, 0, b_{n+1})^T$, et en développant par rapport à cette colonne, il ne reste que le terme $b_{n+1} d_n$. Ainsi $\Delta_{n+2,\,n+1} = b_{n+1} d_n$, et comme $(-1)^{(n+2)+(n+1)} = -1$ :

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

Rappel de cours : pour minimiser $\int_0^1 \frac{(x^2 - ax - b)^2}{1+x}\,\mathrm{d}x$ sur $(a,b)$, deux méthodes : (1) reconnaître une norme au carré dans un espace préhilbertien de polynômes, et utiliser la projection orthogonale + Pythagore ; (2) développer, obtenir une fonction polynomiale de $(a,b)$, chercher ses points critiques et discuter (coercivité). On étudie d'abord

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
> $(I_n)$ décroissante et minorée (par $0$, intégrande positive) : elle converge vers un réel $\ell$. Trouver $\ell$ en passant à la limite dans la relation de Q29.

#### Solution

$(I_n)$ est décroissante (Q31) et minorée par $0$ (intégrande positive), donc elle converge vers un réel $\ell \geq 0$. En passant à la limite dans Q29 ($I_n + I_{n+1} = \frac{1}{n+1} \to 0$) :

$$2\ell = 0, \quad \text{donc} \quad \ell = 0.$$

$$\boxed{(I_n) \text{ converge et } \lim_{n \to +\infty} I_n = 0.}$$

### Q33

> [!INDICATION]
> D'après Q29, $I_n = \frac{1}{n} - I_{n-1}$ : itérer cette relation pour faire apparaître une somme alternée, puis démontrer la formule par récurrence.

> [!INDICATION]
> Au rang $n+1$ : utiliser $I_{n+1} = \frac{1}{n+1} - I_n$ et l'hypothèse de récurrence au rang $n$. Le signe $(-1)^{n+1}$ se gère en multipliant par $-1$.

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
> C'est le développement de $\ln(1+x)$ en $x = 1$ (série alternée $\sum \frac{(-1)^{n+1}}{n} = \ln 2$) que l'on retrouve ici sans le savoir : toujours utile de reconnaître.

### Q35

> [!INDICATION]
> Encadrer $I_n$ grâce à Q29 et à la décroissance : écrire $I_{n-1} + I_n = \frac{1}{n}$ et $I_n + I_{n+1} = \frac{1}{n+1}$, puis utiliser $I_{n+1} \leq I_n \leq I_{n-1}$.

> [!INDICATION]
> On obtient $\frac{1}{2(n+1)} \leq I_n \leq \frac{1}{2n}$ ; conclure l'équivalent par encadrement de $2n I_n$.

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

Rappel de cours : pour montrer qu'une forme bilinéaire symétrique est un produit scalaire, vérifier bilinéarité, symétrie, positivité, et le caractère défini (intégrale nulle d'une fonction continue positive sur un segment = fonction nulle). La projection orthogonale sur un sous-espace de dimension finie existe et est unique, et $x - p_F(x)$ est orthogonal à $F$. Pythagore : $\|u + v\|^2 = \|u\|^2 + \|v\|^2$ si $u \perp v$.

### Q36

> [!INDICATION]
> Vérifier les axiomes un par un. La linéarité de l'intégrale donne la bilinéarité ; pour le caractère défini, utiliser la continuité de $P^2/(1+x)$.

> [!INDICATION]
> Si l'intégrale de $P^2/(1+x)$ est nulle, la fonction est nulle sur $[0,1]$ ; conclure que le polynôme $P$ est nul (il s'annule sur un segment).

#### Solution

- **Bilinéarité** : linéarité de l'intégrale par rapport à $P$ et à $Q$ (le dénominateur $1+x$ ne dépend pas de $P, Q$).
- **Symétrie** : $P(x)Q(x) = Q(x)P(x)$.
- **Positivité** : $\langle P, P \rangle = \int_0^1 \frac{P(x)^2}{1+x}\,\mathrm{d}x \geq 0$.
- **Caractère défini** : si $\langle P, P \rangle = 0$, la fonction continue et positive $x \mapsto \frac{P(x)^2}{1+x}$ a une intégrale nulle sur $[0,1]$, donc est nulle sur $[0,1]$ ; ainsi $P$ s'annule sur $[0,1]$, segment infini, donc $P = 0$ (polynôme nul).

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
> $L(X^2)$ est la projection orthogonale de $X^2$ sur $\mathbb{R}_1[X]$, qui est de dimension finie : existence et unicité du projeté. Un élément de $\mathbb{R}_1[X]$ s'écrit $\alpha X + \beta$.

#### Solution

$\mathbb{R}_1[X]$ est un sous-espace vectoriel de dimension finie ($2$) de l'espace préhilbertien $(E, \langle \cdot, \cdot \rangle)$. La projection orthogonale d'un vecteur sur un sous-espace de dimension finie existe et est unique : il existe donc un unique couple $(\alpha, \beta) \in \mathbb{R}^2$ tel que

$$L(X^2) = \alpha X + \beta.$$

### Q39

> [!INDICATION]
> Propriété de la projection : $X^2 - L(X^2)$ est orthogonal à $\mathbb{R}_1[X]$. Écrire cette orthogonalité contre $1$ et contre $X$.

> [!INDICATION]
> Développer $\langle X^2 - \alpha X - \beta, 1 \rangle = 0$ et $\langle X^2 - \alpha X - \beta, X \rangle = 0$ fait apparaître $I_0, I_1, I_2, I_3$ : on obtient un système linéaire en $(\alpha, \beta)$.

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
> Remarquer que $f(a,b) = \|X^2 - aX - b\|^2$. L'infimum existe car $f \geq 0$. Pour la valeur : décomposer $X^2 - aX - b$ suivant la somme orthogonale $E = \mathbb{R}_1[X] \oplus \mathbb{R}_1[X]^\perp$ et appliquer Pythagore.

> [!INDICATION]
> Pythagore donne $f(a,b) = \|X^2 - L(X^2)\|^2 + \|L(X^2) - aX - b\|^2 \geq \|X^2 - \alpha X - \beta\|^2$, avec égalité exactement en $(a,b) = (\alpha,\beta)$.

#### Solution

Pour tout $(a, b) \in \mathbb{R}^2$, le polynôme $X^2 - aX - b$ appartient à $E$ et

$$f(a, b) = \int_0^1 \frac{(x^2 - ax - b)^2}{1+x}\,\mathrm{d}x = \|X^2 - aX - b\|^2.$$

L'ensemble des réels $f(a,b)$ est non vide et minoré par $0$, donc $m = \inf f$ existe dans $\mathbb{R}$. Décomposons :

$$X^2 - aX - b = \underbrace{X^2 - L(X^2)}_{\perp \mathbb{R}_1[X]} + \underbrace{L(X^2) - aX - b}_{\in \mathbb{R}_1[X]}.$$

Par le théorème de Pythagore :

$$\|X^2 - aX - b\|^2 = \|X^2 - L(X^2)\|^2 + \|L(X^2) - aX - b\|^2 \geq \|X^2 - L(X^2)\|^2 = \|X^2 - \alpha X - \beta\|^2,$$

avec égalité si et seulement si $L(X^2) = aX + b$, c'est-à-dire $(a, b) = (\alpha, \beta)$ (la famille $(X, 1)$ est libre). Par conséquent :

$$\boxed{m = \|X^2 - \alpha X - \beta\|^2.}$$

> [!METHODE]
> Minimiser une norme au carré de la forme $\|y - u\|$ sur un sous-espace $F$, c'est exactement projeter $y$ orthogonalement sur $F$ : le minimum est $\|y - p_F(y)\|^2$, atteint en $p_F(y)$. Pythagore est l'outil.

### Partie III — Utilisation d'une fonction de deux variables

$$f(a, b) = \int_0^1 \frac{(x^2 - ax - b)^2}{1+x}\,\mathrm{d}x.$$

Rappel de cours : une fonction $C^1$ de deux variables atteint un minimum global si elle est coercive ($f \to +\infty$ à l'infini), et alors ce minimum est un point critique ($\nabla f = 0$). Pour une fonction quadratique $f(a,b) = Q(a,b) + L(a,b) + c$, la coercivité équivaut à $Q$ définie positive (matrice symétrique de $Q$ à déterminant $> 0$ et coefficient $I_0 > 0$).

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

D'après Q41, $f$ est un **polynôme en les deux variables $(a, b)$** (les $I_k$ sont des constantes), donc $f$ est de classe $C^\infty$ sur $\mathbb{R}^2$, a fortiori de classe $C^1$.

### Q43

> [!INDICATION]
> Calculer $\frac{\partial f}{\partial a}$ et $\frac{\partial f}{\partial b}$ (Q41) ; un point critique annule les deux. On obtient un système linéaire en $(a,b)$.

> [!INDICATION]
> Calculer le déterminant du système avec les valeurs de Q30 : il vaut $\frac{3}{2}\ln 2 - 1$. Encadrer $\ln 2$ avec $[0.68, 0.7]$ pour conclure qu'il est strictement positif, donc le système a une unique solution.

#### Solution

Les dérivées partielles de $f$ (Q41) sont :

$$\frac{\partial f}{\partial a}(a, b) = 2a I_2 + 2b I_1 - 2I_3, \qquad \frac{\partial f}{\partial b}(a, b) = 2b I_0 + 2a I_1 - 2I_2.$$

Un point critique $(a, b)$ vérifie donc le système linéaire :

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
> Ne pas conclure « unique point critique = minimum » sans argument : c'est la coercivité (Q44) qui garantit que ce point critique est bien le minimum global. Un point critique isolé peut être un maximum ou un point col.

### Q44

> [!INDICATION]
> Montrer que $f$ est coercive : sa partie quadratique $Q(a,b) = a^2 I_2 + 2ab I_1 + b^2 I_0$ a pour matrice $\begin{pmatrix} I_2 & I_1 \\ I_1 & I_0 \end{pmatrix}$, de déterminant $D > 0$ (Q43) et de coefficient $I_0 > 0$, donc $Q$ est définie positive.

> [!INDICATION]
> $f$ continue et coercive atteint son minimum, en un point critique ; il n'y en a qu'un (Q43). Le calculer en résolvant le système de Q43 (Cramer), avec les valeurs de Q30.

#### Solution

La partie quadratique de $f$ est $Q(a, b) = a^2 I_2 + 2ab I_1 + b^2 I_0$, de matrice $\begin{pmatrix} I_2 & I_1 \\ I_1 & I_0 \end{pmatrix}$ dans la base canonique. Son déterminant est $D = \frac{3}{2}\ln 2 - 1 > 0$ (Q43) et $I_0 = \ln 2 > 0$, donc $Q$ est **définie positive** : il existe $c > 0$ tel que $Q(a, b) \geq c(a^2 + b^2)$. Par conséquent $f(a, b) \to +\infty$ quand $\|(a,b)\| \to +\infty$ ($f$ est coercive), et comme $f$ est continue, elle atteint son minimum global sur $\mathbb{R}^2$, nécessairement en un point critique. D'après Q43, ce point critique est unique : c'est le minimiseur.

En résolvant le système de Q43 par Cramer :

$$a^* = \frac{I_0 I_3 - I_1 I_2}{D} = \frac{\frac{1}{2} - \frac{2}{3}\ln 2}{\frac{3}{2}\ln 2 - 1}, \qquad b^* = \frac{I_2^2 - I_1 I_3}{D} = \frac{\frac{5}{6}\ln 2 - \frac{7}{12}}{\frac{3}{2}\ln 2 - 1}.$$

Numériquement ($\ln 2 \approx 0.693$) :

$$\boxed{(a^*, b^*) = \left(\frac{\frac{1}{2} - \frac{2}{3}\ln 2}{\frac{3}{2}\ln 2 - 1},\ \frac{\frac{5}{6}\ln 2 - \frac{7}{12}}{\frac{3}{2}\ln 2 - 1}\right) \approx (0.954,\ -0.144).}$$

Le couple cherché est ce couple unique, et la borne inférieure est atteinte en ce couple :

$$\boxed{m = f(a^*, b^*) = \|X^2 - a^* X - b^*\|^2.}$$

> [!METHODE]
> Pour le minimum d'une fonction de deux variables : point(s) critique(s) via $\nabla f = 0$, puis argument global — ici coercivité (partie quadratique définie positive) + unicité du point critique. C'est le couple (a*, b*) qui répond au problème, et il coïncide avec le $(\alpha, \beta)$ de la partie II (mêmes équations).

## Bilan

- **Exercice** : la minoration $e^x \geq 1+x$ (convexité, tangente en $0$) appliquée à $x = 1/k$ et le produit télescopique $\prod \frac{k+1}{k} = n+1$ donnent $e^{H_n} \geq n+1$, d'où la divergence de la série harmonique ; dans l'urne, $X_k \sim \mathcal{B}(1/k)$, $\mathbb{E}(Z_n) = H_n$ par linéarité de l'espérance, et $n = 54$ garantit $\mathbb{E}(Z_n) > 4$ via $e^4 < 55$.
- **Problème 1** : pour $M_3$, $\chi_{M_3}(X) = (X-1)(X^2-2X+3)$, valeurs propres $1$, $1 \pm i\sqrt{2}$, $\det M_3 = 3$, diagonalisable dans $\mathbb{C}$ seulement (pas dans $\mathbb{R}$) ; la conjugaison des vecteurs propres vient des coefficients réels. Pour $M_2$, $\chi_{M_2}(X) = (X-1)^2+1$ : ni diagonalisable ni trigonalisable dans $\mathbb{R}$, diagonalisable dans $\mathbb{C}$, $\det M_2 = 2$. Fibonacci : $F_n = \frac{\varphi^{n+1} - \psi^{n+1}}{\sqrt{5}}$ (Binet) ; `Fibo` a un coût exponentiel ($c(n) = 2F_n - 1$ appels), `FiboV2` itératif est en $O(n)$. Enfin $d_{n+2} = d_{n+1} + d_n$ (développement selon la dernière ligne) avec $d_1 = 1$, $d_2 = 2$, donc $d_n = F_n$.
- **Problème 2** : $I_n + I_{n+1} = \frac{1}{n+1}$ entraîne $I_0 = \ln 2$, $I_1 = 1 - \ln 2$, $I_2 = \ln 2 - \frac{1}{2}$, $I_3 = \frac{5}{6} - \ln 2$, $I_4 = \ln 2 - \frac{7}{12}$, la décroissance, la limite nulle, la somme $\sum \frac{(-1)^n}{n} = -\ln 2$, et l'équivalent $I_n \sim \frac{1}{2n}$. Le produit scalaire $\int_0^1 \frac{PQ}{1+x}$ fait de la minimisation une projection orthogonale de $X^2$ sur $\mathbb{R}_1[X]$ : $m = \|X^2 - \alpha X - \beta\|^2$ avec $(\alpha, \beta)$ solution des équations normales. Par la fonction $f$, le point critique est unique car $I_0 I_2 - I_1^2 = \frac{3}{2}\ln 2 - 1 > 0$ (encadrement de $\ln 2$), et $f$ coercive assure que c'est le minimum global : $(a^*, b^*) \approx (0.954, -0.144)$ — le même couple que $(\alpha, \beta)$.

Méthodes à retenir : minoration $e^x \geq 1+x$ et produit télescopique (Q3-Q5) ; loi de Bernoulli dans une urne et linéarité de l'espérance (Q7-Q8) ; réduction d'une matrice $3 \times 3$ et conjugaison des vecteurs propres d'une matrice réelle (Q12-Q17) ; critères de diagonalisabilité/trigonalisabilité selon le corps (Q19-Q20) ; déterminant d'une matrice tridiagonale par développement selon la dernière ligne (Q26) ; équation caractéristique d'une récurrence d'ordre 2 (Q23) ; complexité d'un algorithme récursif naïf vs itératif (Q24) ; relation $I_n + I_{n+1} = \frac{1}{n+1}$ pour calculer, télescoper et encadrer (Q29-Q35) ; équations normales et Pythagore pour une minimisation par projection orthogonale (Q39-Q40) ; point critique unique + coercivité pour le minimum global d'une fonction de deux variables (Q43-Q44).

Prérequis à revoir si besoin : séries de Riemann et définition de la convergence d'une série ; convexité de l'exponentielle ; loi de Bernoulli et linéarité de l'espérance ; polynôme caractéristique, diagonalisabilité et trigonalisabilité ; suites récurrentes linéaires d'ordre 2 ; déterminants (développement, cofacteurs) ; produits scalaires, projection orthogonale, théorème de Pythagore ; fonctions de deux variables (dérivées partielles, point critique, forme quadratique définie positive).

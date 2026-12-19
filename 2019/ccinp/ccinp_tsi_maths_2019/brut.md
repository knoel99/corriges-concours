# CCINP TSI — Maths 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Opus 5.5 | max · standard | 19/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/577e7641e90fc337ef17f9bd89cc8c5562913c93#diff-cee764eb5c2ab4f293b2a243c320d4a54dbddacbbaa9bab5c4482f6c98d4b29b) |

## Présentation du sujet

Épreuve spécifique de mathématiques de la filière TSI (session 2019), durée 4 heures, calculatrices interdites. Le sujet comporte **trois problèmes indépendants**, pour 38 questions au total.

- **Problème 1** (Q1–Q12) : algèbre linéaire et espaces euclidiens. Une matrice $A \in \mathrm{M}_3(\mathbb{R})$ à montrer orthogonale, dont on détermine l'isométrie associée (rotation d'axe et d'angle), puis l'espace $E$ des matrices symétriques réelles $2\times 2$ muni d'un produit scalaire $\phi$, et un endomorphisme $f$ de $E$ dont la matrice dans une base orthonormée est exactement $A$.
- **Problème 2** (Q13–Q25) : analyse. Les intégrales de Wallis $u_n = \int_{-\pi/2}^{\pi/2} \cos^n(t)\,\mathrm{d}t$ : relation de récurrence, équivalent $u_n \sim \sqrt{2\pi/n}$, divergence de $\sum u_n$, rayon de convergence de la série entière $\sum u_n x^n$, et somme explicite $S(x)$ par le changement de variable $u = \tan(t/2)$.
- **Problème 3** (Q26–Q38) : probabilités et optimisation. Loi de la place de parking trouvée (loi géométrique décalée), espérance et variance, distance moyenne à l'arrivée $D_s$, puis choix optimal du seuil $s$ et simulation Python.

Notions mobilisées : matrices orthogonales et classification des isométries de $\mathbb{R}^3$, produit scalaire et base orthonormée, changement de base, intégration par parties, suites récurrentes et équivalents, séries entières et rayon de convergence, sommation géométrique, changement de variable trigonométrique, loi géométrique, espérance et variance, étude du signe d'une différence finie.

## Problème 1 — Isométrie de $\mathbb{R}^3$, produit scalaire sur les matrices symétriques, endomorphisme de $E$

**Partie I — Isométrie de $\mathbb{R}^3$.**

On pose

$$A = \frac{1}{2}\begin{pmatrix} 1 & -\sqrt{2} & 1 \\ \sqrt{2} & 0 & -\sqrt{2} \\ 1 & \sqrt{2} & 1 \end{pmatrix}.$$

### Q1

#### Solution

Notons $c_1, c_2, c_3$ les colonnes de $A$ :

$$c_1 = \frac{1}{2}\begin{pmatrix} 1 \\ \sqrt{2} \\ 1 \end{pmatrix}, \qquad c_2 = \frac{1}{2}\begin{pmatrix} -\sqrt{2} \\ 0 \\ \sqrt{2} \end{pmatrix}, \qquad c_3 = \frac{1}{2}\begin{pmatrix} 1 \\ -\sqrt{2} \\ 1 \end{pmatrix}.$$

Leurs normes vérifient

$$\|c_1\|^2 = \frac{1}{4}(1 + 2 + 1) = 1, \qquad \|c_2\|^2 = \frac{1}{4}(2 + 0 + 2) = 1, \qquad \|c_3\|^2 = \frac{1}{4}(1 + 2 + 1) = 1,$$

et leurs produits scalaires deux à deux sont nuls :

$$c_1 \cdot c_2 = \frac{1}{4}(-\sqrt{2} + 0 + \sqrt{2}) = 0, \qquad c_1 \cdot c_3 = \frac{1}{4}(1 - 2 + 1) = 0, \qquad c_2 \cdot c_3 = \frac{1}{4}(-\sqrt{2} + 0 + \sqrt{2}) = 0.$$

Les colonnes de $A$ forment donc une base orthonormée de $\mathbb{R}^3$, c'est-à-dire $A^{\mathsf T} A = I_3$.

$$\boxed{A \in \mathrm{O}_3(\mathbb{R}).}$$

### Q2

#### Solution

En développant suivant la première ligne :

$$\det A = \frac{1}{8}\left[ 1\,(0 + 2) + \sqrt{2}\,(\sqrt{2} + \sqrt{2}) + 1\,(2 - 0) \right] = \frac{2 + 4 + 2}{8} = 1.$$

$$\boxed{\det A = 1 \text{ : l'isométrie associée à } A \text{ est directe.}}$$

### Q3

#### Solution

On a

$$A\begin{pmatrix} 1 \\ 0 \\ 1 \end{pmatrix} = \frac{1}{2}\begin{pmatrix} 1 + 1 \\ \sqrt{2} - \sqrt{2} \\ 1 + 1 \end{pmatrix} = \begin{pmatrix} 1 \\ 0 \\ 1 \end{pmatrix},$$

donc $u = (1,0,1)^{\mathsf T} \neq 0$ appartient à $\ker(A - I_3)$, et $\ker(A - I_3) \neq \{0\}$.

Par ailleurs

$$A - I_3 = \frac{1}{2}\begin{pmatrix} -1 & -\sqrt{2} & 1 \\ \sqrt{2} & -2 & -\sqrt{2} \\ 1 & \sqrt{2} & -1 \end{pmatrix},$$

dont la troisième ligne est l'opposée de la première et dont les deux premières lignes sont non colinéaires : $\operatorname{rg}(A - I_3) = 2$, donc $\dim\ker(A - I_3) = 3 - 2 = 1$.

$$\boxed{\ker(A - I_3) = \operatorname{Vect}(u), \quad u = (1,0,1)^{\mathsf T}.}$$

### Q4

#### Solution

On calcule d'abord

$$A j = \frac{1}{2}\begin{pmatrix} -\sqrt{2} \\ 0 \\ \sqrt{2} \end{pmatrix} = \begin{pmatrix} -\frac{1}{\sqrt{2}} \\ 0 \\ \frac{1}{\sqrt{2}} \end{pmatrix}.$$

Alors

$$\det(j, Aj, u) = \det\begin{pmatrix} 0 & -\frac{1}{\sqrt{2}} & 1 \\ 1 & 0 & 0 \\ 0 & \frac{1}{\sqrt{2}} & 1 \end{pmatrix} = -\left( -\frac{1}{\sqrt{2}}\cdot 1 - 1\cdot\frac{1}{\sqrt{2}} \right) = \frac{2}{\sqrt{2}}.$$

$$\boxed{\det(j, Aj, u) = \sqrt{2}.}$$

### Q5

#### Solution

$A \in \mathrm{O}_3(\mathbb{R})$ et $\det A = 1$ : l'isométrie associée est une rotation (isométrie directe de $\mathbb{R}^3$ différente de l'identité, puisque $\ker(A - I_3) \neq \mathbb{R}^3$).

Son axe est $\ker(A - I_3) = \operatorname{Vect}(u)$ avec $u = (1,0,1)^{\mathsf T}$ (Q3). Son angle $\theta$ vérifie

$$\operatorname{tr} A = 1 + 2\cos\theta.$$

Or $\operatorname{tr} A = \frac{1}{2}(1 + 0 + 1) = 1$, donc $\cos\theta = 0$ et $\theta = \pm\frac{\pi}{2}$. Le signe est donné par Q4 : $\det(j, Aj, u) = \sqrt{2} > 0$, donc $(j, Aj, u)$ est directe et $\theta = +\frac{\pi}{2}$.

$$\boxed{\text{L'isométrie associée à } A \text{ est la rotation d'axe dirigé par } u = (1,0,1)^{\mathsf T} \text{ et d'angle } +\frac{\pi}{2}.}$$

**Partie II — Espace vectoriel des matrices symétriques de taille 2.**

### Q6

#### Solution

$E = \{ M \in \mathrm{M}_2(\mathbb{R}) : M^{\mathsf T} = M \}$. La matrice nulle est dans $E$. Si $M, M' \in E$ et $\lambda \in \mathbb{R}$, alors

$$(M + \lambda M')^{\mathsf T} = M^{\mathsf T} + \lambda M'^{\mathsf T} = M + \lambda M',$$

donc $M + \lambda M' \in E$ : $E$ est un sous-espace vectoriel de $\mathrm{M}_2(\mathbb{R})$.

La famille

$$(e_1, e_2, e_3) = \left( \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}, \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}, \begin{pmatrix} 0 & 0 \\ 0 & 1 \end{pmatrix} \right)$$

est libre (si $a e_1 + b e_2 + c e_3 = 0$, alors $a = b = c = 0$) et génératrice de $E$ (car $\begin{pmatrix} a & b \\ b & c \end{pmatrix} = a e_1 + b e_2 + c e_3$) : c'est une base de $E$, donc

$$\boxed{\dim E = 3.}$$

### Q7

#### Solution

Pour $M = \begin{pmatrix} a & b \\ b & c \end{pmatrix}$ et $M' = \begin{pmatrix} a' & b' \\ b' & c' \end{pmatrix}$ dans $E$, $\phi(M,M') = aa' + 2bb' + cc'$.

- **Bilinéarité** : l'expression est linéaire en $(a,b,c)$ et en $(a',b',c')$.
- **Symétrie** : $aa' + 2bb' + cc' = a'a + 2b'b + c'c$.
- **Positivité** : $\phi(M,M) = a^2 + 2b^2 + c^2 \geq 0$.
- **Caractère défini** : si $\phi(M,M) = 0$, alors $a^2 + 2b^2 + c^2 = 0$, donc $a = b = c = 0$ et $M = 0$.

$$\boxed{\phi \text{ est un produit scalaire sur } E.}$$

### Q8

#### Solution

Posons

$$M_1 = \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}, \qquad M_2 = \frac{1}{\sqrt{2}}\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}, \qquad M_3 = \begin{pmatrix} 0 & 0 \\ 0 & 1 \end{pmatrix}.$$

Alors

$$\phi(M_1, M_1) = 1, \qquad \phi(M_2, M_2) = 2\left(\frac{1}{\sqrt{2}}\right)^2 = 1, \qquad \phi(M_3, M_3) = 1,$$

et

$$\phi(M_1, M_2) = 0, \qquad \phi(M_1, M_3) = 0, \qquad \phi(M_2, M_3) = 0.$$

La famille $\mathcal{B} = (M_1, M_2, M_3)$ est donc orthonormée. Comme elle comporte 3 vecteurs et que $\dim E = 3$ (Q6), c'est une base orthonormée de $E$ pour $\phi$.

$$\boxed{\mathcal{B} \text{ est une base orthonormée de } (E, \phi).}$$

**Partie III — Application linéaire sur $E$.**

### Q9

#### Solution

Pour $M = \begin{pmatrix} a & b \\ b & c \end{pmatrix} \in E$,

$$f(M) = \begin{pmatrix} \frac{a+c}{2} - b & \frac{a-c}{2} \\ \frac{a-c}{2} & \frac{a+c}{2} + b \end{pmatrix}.$$

Les deux coefficients hors diagonale sont égaux, donc $f(M)$ est symétrique : $f(M) \in E$. Chaque coefficient de $f(M)$ est une combinaison linéaire de $a, b, c$, donc $f$ est linéaire (et $f(0) = 0$).

$$\boxed{f \text{ est un endomorphisme de } E.}$$

### Q10

#### Solution

On exprime les images des vecteurs de $\mathcal{B}$ dans $\mathcal{B}$ (Q8) :

$$f(M_1) = \begin{pmatrix} \frac{1}{2} & \frac{1}{2} \\ \frac{1}{2} & \frac{1}{2} \end{pmatrix} = \frac{1}{2}M_1 + \frac{1}{\sqrt{2}}M_2 + \frac{1}{2}M_3,$$

$$f(M_2) = \begin{pmatrix} -\frac{1}{\sqrt{2}} & 0 \\ 0 & \frac{1}{\sqrt{2}} \end{pmatrix} = -\frac{1}{\sqrt{2}}M_1 + \frac{1}{\sqrt{2}}M_3,$$

$$f(M_3) = \begin{pmatrix} \frac{1}{2} & -\frac{1}{2} \\ -\frac{1}{2} & \frac{1}{2} \end{pmatrix} = \frac{1}{2}M_1 - \frac{1}{\sqrt{2}}M_2 + \frac{1}{2}M_3.$$

Donc

$$\boxed{\mathrm{Mat}_{\mathcal{B}}(f) = \begin{pmatrix} \frac{1}{2} & -\frac{1}{\sqrt{2}} & \frac{1}{2} \\ \frac{1}{\sqrt{2}} & 0 & -\frac{1}{\sqrt{2}} \\ \frac{1}{2} & \frac{1}{\sqrt{2}} & \frac{1}{2} \end{pmatrix} = \frac{1}{2}\begin{pmatrix} 1 & -\sqrt{2} & 1 \\ \sqrt{2} & 0 & -\sqrt{2} \\ 1 & \sqrt{2} & 1 \end{pmatrix} = A.}$$

### Q11

#### Solution

D'après Q10, $\mathrm{Mat}_{\mathcal{B}}(f) = A$, et d'après la partie I, $A$ est la matrice de la rotation d'axe dirigé par $u = (1,0,1)^{\mathsf T}$ et d'angle $+\frac{\pi}{2}$.

Dans $E$, le vecteur propre associé à la valeur propre 1 est la matrice de coordonnées $u$ dans $\mathcal{B}$, normalisée :

$$U_1 = \frac{1}{\sqrt{2}}(M_1 + M_3) = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}.$$

Prenons $U_2 = M_2$ (coordonnées $j = (0,1,0)^{\mathsf T}$) et $U_3 = f(U_2)$ (coordonnées $Aj$) :

$$U_3 = \frac{1}{\sqrt{2}}\begin{pmatrix} -1 & 0 \\ 0 & 1 \end{pmatrix}.$$

Les vecteurs $\frac{u}{\sqrt{2}} = \frac{1}{\sqrt{2}}(1,0,1)^{\mathsf T}$, $j$ et $Aj = \frac{1}{\sqrt{2}}(-1,0,1)^{\mathsf T}$ sont unitaires et deux à deux orthogonaux, et $\det(j, Aj, u) = \sqrt{2} > 0$ (Q4) : $(u/\sqrt{2}, j, Aj)$ est une base orthonormée directe de $\mathbb{R}^3$. Comme $\mathcal{B}$ est orthonormée pour $\phi$, $\phi$ se calcule sur les coordonnées dans $\mathcal{B}$ comme le produit scalaire canonique de $\mathbb{R}^3$ : la famille $\mathcal{B}' = (U_1, U_2, U_3)$ est une base orthonormée de $(E, \phi)$. Dans cette base :

$$f(U_1) = U_1, \qquad f(U_2) = U_3, \qquad f(U_3) = f^2(U_2) = -U_2,$$

la dernière égalité venant de ce que $A^2 j = -j$ (rotation d'angle $\pi$ dans le plan orthogonal à l'axe, puisque $j \perp u$). Ainsi

$$\boxed{\mathrm{Mat}_{\mathcal{B}'}(f) = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 0 & -1 \\ 0 & 1 & 0 \end{pmatrix} = B, \quad \text{avec } \mathcal{B}' = \left( \frac{1}{\sqrt{2}}\begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}, \frac{1}{\sqrt{2}}\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}, \frac{1}{\sqrt{2}}\begin{pmatrix} -1 & 0 \\ 0 & 1 \end{pmatrix} \right).}$$

### Q12

#### Solution

Soit $M = \begin{pmatrix} a & b \\ b & c \end{pmatrix} \in E$. Alors

$$\operatorname{tr}(f(M)) = \left(\frac{a+c}{2} - b\right) + \left(\frac{a+c}{2} + b\right) = a + c = \operatorname{tr}(M).$$

Pour le déterminant :

$$\det(f(M)) = \left(\frac{a+c}{2} - b\right)\left(\frac{a+c}{2} + b\right) - \left(\frac{a-c}{2}\right)^2 = \frac{(a+c)^2}{4} - b^2 - \frac{(a-c)^2}{4}.$$

Or $(a+c)^2 - (a-c)^2 = 4ac$, donc

$$\det(f(M)) = ac - b^2 = \det(M).$$

$$\boxed{f \text{ conserve la trace et le déterminant.}}$$

## Problème 2 — Intégrales de Wallis et série entière

On étudie $u_n = \int_{-\pi/2}^{\pi/2} \cos^n(t)\,\mathrm{d}t$ pour $n \in \mathbb{N}$.

**Partie I — Étude de la suite $(u_n)_{n\in\mathbb{N}}$.**

### Q13

#### Solution

$$u_0 = \int_{-\pi/2}^{\pi/2} 1\,\mathrm{d}t = \pi, \qquad u_1 = \int_{-\pi/2}^{\pi/2} \cos t\,\mathrm{d}t = \left[\sin t\right]_{-\pi/2}^{\pi/2} = 2,$$

$$u_2 = \int_{-\pi/2}^{\pi/2} \cos^2 t\,\mathrm{d}t = \int_{-\pi/2}^{\pi/2} \frac{1 + \cos(2t)}{2}\,\mathrm{d}t = \left[\frac{t}{2} + \frac{\sin(2t)}{4}\right]_{-\pi/2}^{\pi/2} = \frac{\pi}{2}.$$

$$\boxed{u_0 = \pi, \quad u_1 = 2, \quad u_2 = \frac{\pi}{2}.}$$

### Q14

#### Solution

Pour $t \in [-\frac{\pi}{2}, \frac{\pi}{2}]$, on a $\cos t \in [0,1]$, donc $\cos^n(t) \geq 0$ : par positivité de l'intégrale, $u_n \geq 0$ pour tout $n \in \mathbb{N}$.

De plus $\cos^{n+1}(t) = \cos^n(t)\cos(t) \leq \cos^n(t)$, donc $u_{n+1} \leq u_n$ : la suite $(u_n)_{n\in\mathbb{N}}$ est **décroissante**.

### Q15

#### Solution

Pour $n \geq 1$, intégrons par parties avec $u = \cos^n t$ et $\mathrm{d}v = \cos t\,\mathrm{d}t$ (donc $v = \sin t$) :

$$u_{n+1} = \left[\cos^n(t)\sin(t)\right]_{-\pi/2}^{\pi/2} + n\int_{-\pi/2}^{\pi/2} \cos^{n-1}(t)\sin^2(t)\,\mathrm{d}t.$$

Le crochet est nul car $\cos(\pm\frac{\pi}{2}) = 0$. Avec $\sin^2 t = 1 - \cos^2 t$ :

$$u_{n+1} = n\int_{-\pi/2}^{\pi/2}\cos^{n-1}(t)\,\mathrm{d}t - n\int_{-\pi/2}^{\pi/2}\cos^{n+1}(t)\,\mathrm{d}t = n u_{n-1} - n u_{n+1}.$$

$$\boxed{(n+1)u_{n+1} = n u_{n-1} \quad \text{pour } n \geq 1.}$$

### Q16

#### Solution

Pour $n \in \mathbb{N}$, posons $v_n = (n+1)u_{n+1}u_n$. D'après Q15 appliquée à $n+1$ (pour $n \geq 0$) : $(n+2)u_{n+2} = (n+1)u_n$, donc

$$v_{n+1} = (n+2)u_{n+2}u_{n+1} = (n+1)u_n u_{n+1} = v_n.$$

La suite $(v_n)$ est constante, égale à $v_0 = 1 \cdot u_1 u_0 = 2\pi$.

$$\boxed{v_n = (n+1)u_{n+1}u_n = 2\pi \text{ pour tout } n \in \mathbb{N}.}$$

### Q17

#### Solution

La suite $(u_n)$ est positive et décroissante (Q14) : $0 \leq u_{n+1} \leq u_n$. En multipliant l'inégalité $u_{n+1} \leq u_n$ par $(n+1)u_{n+1} \geq 0$, puis par $(n+1)u_n \geq 0$, et avec $(n+1)u_{n+1}u_n = 2\pi$ (Q16) :

$$(n+1)u_{n+1}^2 \leq (n+1)u_{n+1}u_n = 2\pi \leq (n+1)u_n^2.$$

$$\boxed{(n+1)u_{n+1}^2 \leq 2\pi \leq (n+1)u_n^2 \quad \text{pour tout } n \in \mathbb{N}.}$$

### Q18

#### Solution

D'après Q17 appliquée à $n$ : $2\pi \leq (n+1)u_n^2$, donc $u_n \geq \sqrt{\frac{2\pi}{n+1}}$.

D'après Q17 appliquée à $n-1$, pour $n \geq 1$ : $n u_n^2 \leq 2\pi$, donc $u_n \leq \sqrt{\frac{2\pi}{n}}$.

$$\boxed{\sqrt{\frac{2\pi}{n+1}} \leq u_n \leq \sqrt{\frac{2\pi}{n}} \quad \text{pour tout } n \geq 1.}$$

### Q19

#### Solution

Pour $n \geq 1$, divisons l'encadrement de Q18 par $\sqrt{2\pi/n}$ :

$$\sqrt{\frac{n}{n+1}} \leq \frac{u_n}{\sqrt{2\pi/n}} \leq 1.$$

Comme $\sqrt{n/(n+1)} \to 1$, le théorème d'encadrement donne $\frac{u_n}{\sqrt{2\pi/n}} \to 1$, c'est-à-dire

$$\boxed{u_n \sim \sqrt{\frac{2\pi}{n}} \quad (n \to +\infty).}$$

**Partie II — Série entière.** On pose $S(x) = \sum_{n=0}^{+\infty} u_n x^n$ pour $x \in ]-R, R[$.

### Q20

#### Solution

D'après Q19, $u_n \sim \sqrt{2\pi}\,n^{-1/2}$. Or la série de Riemann $\sum n^{-1/2}$ diverge (exposant $\frac{1}{2} \leq 1$). Par équivalence de séries à termes positifs :

$$\boxed{\sum_{n \geq 1} u_n \text{ diverge.}}$$

### Q21

#### Solution

Les $u_n$ sont strictement positifs ($u_n \geq \sqrt{\frac{2\pi}{n+1}}$, Q17-Q18), et de $u_n \sim \sqrt{2\pi/n}$ (Q19) on déduit $\frac{u_{n+1}}{u_n} \sim \sqrt{\frac{n}{n+1}} \to 1$. Par la règle de d'Alembert, le rayon de convergence est

$$\boxed{R = \frac{1}{\lim \frac{u_{n+1}}{u_n}} = 1.}$$

### Q22

#### Solution

Soit $n \in \mathbb{N}$ et $x \in ]-1,1[$. Pour $t \in [-\frac{\pi}{2}, \frac{\pi}{2}]$, on a $1 - x\cos t \geq 1 - |x| > 0$, et la somme géométrique donne

$$\sum_{k=0}^{n-1} (x\cos t)^k = \frac{1 - x^n\cos^n(t)}{1 - x\cos t}.$$

Par linéarité de l'intégrale (somme finie) :

$$\sum_{k=0}^{n-1} u_k x^k = \sum_{k=0}^{n-1} x^k \int_{-\pi/2}^{\pi/2} \cos^k(t)\,\mathrm{d}t = \int_{-\pi/2}^{\pi/2} \sum_{k=0}^{n-1}(x\cos t)^k\,\mathrm{d}t.$$

$$\sum_{k=0}^{n-1} u_k x^k = \int_{-\pi/2}^{\pi/2} \frac{1 - x^n\cos^n(t)}{1 - x\cos t}\,\mathrm{d}t,$$

puis, en séparant l'intégrale par linéarité (les deux intégrandes sont continues sur le segment) :

$$\boxed{\sum_{k=0}^{n-1} u_k x^k = \int_{-\pi/2}^{\pi/2} \frac{\mathrm{d}t}{1 - x\cos t} - x^n\int_{-\pi/2}^{\pi/2} \frac{\cos^n(t)\,\mathrm{d}t}{1 - x\cos t}.}$$

### Q23

#### Solution

Pour $|x| < 1$ et $t \in [-\frac{\pi}{2}, \frac{\pi}{2}]$ :

$$\left|\int_{-\pi/2}^{\pi/2} \frac{x^n\cos^n(t)}{1 - x\cos t}\,\mathrm{d}t\right| \leq \frac{|x|^n}{1 - |x|}\int_{-\pi/2}^{\pi/2} 1\,\mathrm{d}t = \frac{\pi |x|^n}{1 - |x|} \xrightarrow[n\to+\infty]{} 0.$$

En passant à la limite dans Q22 (le membre de gauche converge car $|x| < R = 1$, Q21) :

$$\boxed{\sum_{k=0}^{+\infty} u_k x^k = \int_{-\pi/2}^{\pi/2} \frac{1}{1 - x\cos t}\,\mathrm{d}t \quad \text{pour tout } |x| < 1.}$$

### Q24

#### Solution

Posons $u = \tan\frac{t}{2}$, soit $t = 2\arctan u$ : la fonction $u \mapsto 2\arctan u$ est de classe $\mathcal{C}^1$ et strictement croissante de $[-1, 1]$ sur $[-\frac{\pi}{2}, \frac{\pi}{2}]$, ce qui légitime le changement de variable. Alors $\cos t = \frac{1-u^2}{1+u^2}$, $\mathrm{d}t = \frac{2\,\mathrm{d}u}{1+u^2}$, et $t \in [-\frac{\pi}{2}, \frac{\pi}{2}]$ correspond à $u \in [-1, 1]$. De plus

$$1 - x\cos t = 1 - x\frac{1-u^2}{1+u^2} = \frac{(1-x) + (1+x)u^2}{1+u^2},$$

d'où

$$\frac{\mathrm{d}t}{1 - x\cos t} = \frac{2\,\mathrm{d}u}{(1-x) + (1+x)u^2}.$$

Ainsi, d'après Q23 :

$$\boxed{S(x) = \int_{-1}^{1} \frac{2\,\mathrm{d}u}{(1-x) + (1+x)u^2} \quad \text{pour } |x| < 1.}$$

### Q25

#### Solution

Pour $|x| < 1$, posons $a = 1 - x > 0$ et $b = 1 + x > 0$. Une primitive de $\frac{2}{a + bu^2}$ est $\frac{2}{\sqrt{ab}}\arctan\left(u\sqrt{\frac{b}{a}}\right)$, donc

$$S(x) = \frac{2}{\sqrt{1-x^2}}\left[ \arctan\left(u\sqrt{\frac{1+x}{1-x}}\right) \right]_{-1}^{1} = \frac{4}{\sqrt{1-x^2}}\arctan\sqrt{\frac{1+x}{1-x}}.$$

Posons $\theta = \arccos x \in ]0,\pi[$. Alors $\frac{1+x}{1-x} = \frac{1+\cos\theta}{1-\cos\theta} = \cot^2\frac{\theta}{2}$, donc $\sqrt{\frac{1+x}{1-x}} = \cot\frac{\theta}{2} = \tan\left(\frac{\pi}{2} - \frac{\theta}{2}\right)$, et comme $\frac{\pi}{2} - \frac{\theta}{2} \in ]0, \frac{\pi}{2}[$ :

$$\arctan\sqrt{\frac{1+x}{1-x}} = \frac{\pi}{2} - \frac{\theta}{2} = \frac{\pi - \arccos x}{2}.$$

Enfin $\sqrt{1-x^2} = \sin\theta$, d'où

$$\boxed{S(x) = \frac{2(\pi - \arccos x)}{\sqrt{1-x^2}} \quad \text{pour } |x| < 1.}$$

(Vérification : $S(0) = 2(\pi - \frac{\pi}{2}) = \pi = u_0$.)

## Problème 3 — Optimisation du choix d'une place de parking

**Partie I — Loi de $X$.**

### Q26

#### Solution

La stratégie trouve toujours une place (la probabilité qu'aucune place ne soit libre à partir de $s$ est nulle), et le numéro cherché est un entier au moins égal à $s$ :

$$\boxed{X(\Omega) = \{ n \in \mathbb{N} : n \geq s \} = [[s, +\infty[[.}$$

### Q27

#### Solution

Pour $n < s$ : $\mathbb{P}(X = n) = 0$. Pour $n \geq s$, il faut que les places $s, s+1, \dots, n-1$ soient occupées et la place $n$ libre, les événements étant indépendants :

$$\boxed{\mathbb{P}(X = n) = (1-p)^{n-s} p \quad \text{pour } n \geq s, \qquad \mathbb{P}(X = n) = 0 \quad \text{pour } n < s.}$$

(Vérification : $\sum_{n \geq s} p(1-p)^{n-s} = p\sum_{k \geq 0}(1-p)^k = 1$.)

### Q28

#### Solution

$Y = X - s + 1$ prend ses valeurs dans $\mathbb{N}^*$ et, pour $k \geq 1$ :

$$\mathbb{P}(Y = k) = \mathbb{P}(X = s + k - 1) = (1-p)^{k-1} p.$$

$$\boxed{Y \text{ suit la loi géométrique de paramètre } p \text{ sur } \mathbb{N}^* : \mathbb{P}(Y = k) = p(1-p)^{k-1}, \ k \geq 1, \quad \mathbb{E}(Y) = \frac{1}{p}, \quad \mathbb{V}(Y) = \frac{1-p}{p^2}.}$$

### Q29

#### Solution

Comme $X = Y + s - 1$, par linéarité de l'espérance et invariance de la variance par translation :

$$\boxed{\mathbb{E}(X) = s - 1 + \frac{1}{p}, \qquad \mathbb{V}(X) = \frac{1-p}{p^2}.}$$

**Partie II — Calcul de la distance moyenne à l'arrivée.** On prend $p = \frac{1}{10}$ et $d \in \mathbb{N}^*$, $s \in \{0, \dots, d\}$.

### Q30

#### Solution

On a $|X - d| = (d - X)\mathbf{1}_{\{X \leq d\}} + (X - d)\mathbf{1}_{\{X > d\}}$. Par le théorème de transfert (la série converge absolument car $|n - d| \leq n + d$ et $X$ admet une espérance, Q29) :

$$D_s = \mathbb{E}(|X-d|) = \sum_{n \geq s} |n-d|\,\mathbb{P}(X = n) = \sum_{n=s}^{d} (d-n)\,\mathbb{P}(X = n) + \sum_{n=d+1}^{+\infty} (n-d)\,\mathbb{P}(X = n).$$

$$\boxed{D_s = S_1 + S_2 \quad \text{avec } S_1 = \sum_{n=s}^{d}(d-n)\mathbb{P}(X=n), \ S_2 = \sum_{n=d+1}^{+\infty}(n-d)\mathbb{P}(X=n).}$$

### Q31

#### Solution

Soit $q = \frac{9}{10}$. Pour $k \geq 0$ :

$$u_{k+1} = \sum_{i=0}^{k+1}(k+1-i)q^i = (k+1) + \sum_{i=1}^{k+1}(k+1-i)q^i.$$

Par le changement d'indice $j = i - 1$ :

$$\sum_{i=1}^{k+1}(k+1-i)q^i = \sum_{j=0}^{k}(k-j)q^{j+1} = q\sum_{j=0}^{k}(k-j)q^j = q\,u_k.$$

$$\boxed{u_{k+1} = \frac{9}{10}u_k + k + 1 \quad \text{pour tout } k \geq 0.}$$

### Q32

#### Solution

**Initialisation** : $u_0 = \sum_{i=0}^{0}(0-i)q^i = 0 = 10\cdot 0 - 90 + 90\,q^0$.

**Hérédité** : si $u_k = 10k - 90 + 90q^k$, alors d'après Q31 :

$$u_{k+1} = q(10k - 90 + 90q^k) + k + 1 = 9k - 81 + 90q^{k+1} + k + 1 = 10(k+1) - 90 + 90q^{k+1}.$$

$$\boxed{u_k = 10k - 90 + 90\left(\frac{9}{10}\right)^k \quad \text{pour tout } k \geq 0.}$$

### Q33

#### Solution

Avec $p = \frac{1}{10}$, $q = \frac{9}{10}$ et $\mathbb{P}(X = n) = p\,q^{n-s}$ pour $n \geq s$, le changement d'indice $i = n - s$ donne

$$S_1 = \sum_{n=s}^{d}(d-n)p\,q^{n-s} = p\sum_{i=0}^{d-s}(d-s-i)q^i = p\,u_{d-s}.$$

D'après Q32 :

$$S_1 = \frac{1}{10}\left[ 10(d-s) - 90 + 90\left(\frac{9}{10}\right)^{d-s} \right].$$

$$\boxed{S_1 = d - s - 9 + 9\left(\frac{9}{10}\right)^{d-s}.}$$

### Q34

#### Solution

Par le théorème de transfert ($X - d$ admet une espérance, Q29) :

$$\mathbb{E}(X - d) = \sum_{n \geq s}(n-d)\mathbb{P}(X = n) = \sum_{n=s}^{d}(n-d)\mathbb{P}(X=n) + \sum_{n=d+1}^{+\infty}(n-d)\mathbb{P}(X=n) = -S_1 + S_2.$$

Donc $S_2 - S_1 = \mathbb{E}(X - d) = \mathbb{E}(X) - d = \left(s - 1 + \frac{1}{p}\right) - d = s - 1 + 10 - d = s + 9 - d$ (Q29 avec $p = \frac{1}{10}$).

Ainsi, d'après Q33 :

$$S_2 = S_1 + s + 9 - d = \left[ d - s - 9 + 9\left(\frac{9}{10}\right)^{d-s} \right] + s + 9 - d = 9\left(\frac{9}{10}\right)^{d-s},$$

puis

$$D_s = S_1 + S_2 = d - s - 9 + 9\left(\frac{9}{10}\right)^{d-s} + 9\left(\frac{9}{10}\right)^{d-s}.$$

$$\boxed{S_2 = 9\left(\frac{9}{10}\right)^{d-s}, \qquad D_s = d - s - 9 + 18\left(\frac{9}{10}\right)^{d-s}.}$$

**Partie III — Optimisation.** On admet que, pour tout $p \in ]0,1[$ :

$$D_s = d - s + 1 - \frac{1}{p} + \frac{2}{p}(1-p)^{d-s+1}.$$

### Q35

#### Solution

$$D_{s+1} - D_s = \left[ d - (s+1) + 1 - \frac{1}{p} + \frac{2}{p}(1-p)^{d-s} \right] - \left[ d - s + 1 - \frac{1}{p} + \frac{2}{p}(1-p)^{d-s+1} \right]$$

$$= -1 + \frac{2}{p}(1-p)^{d-s}\left[ 1 - (1-p) \right] = -1 + \frac{2}{p}(1-p)^{d-s}\cdot p.$$

$$\boxed{D_{s+1} - D_s = 2(1-p)^{d-s} - 1.}$$

### Q36

#### Solution

Puisque $\ln(1-p) < 0$ :

$$D_{s+1} - D_s \geq 0 \iff (1-p)^{d-s} \geq \frac{1}{2} \iff (d-s)\ln(1-p) \geq -\ln 2 \iff s \geq d + \frac{\ln 2}{\ln(1-p)} = \alpha.$$

Ainsi $D_{s+1} < D_s$ pour $s < \alpha$ et $D_{s+1} \geq D_s$ pour $s \geq \alpha$ : la suite $(D_s)$ décroît strictement tant que $s < \alpha$, puis croît. Elle est donc minimale au plus petit entier strictement supérieur à $\alpha$.

$$\boxed{D_s \text{ est minimale pour } s = \text{le plus petit entier strictement supérieur à } \alpha = d + \frac{\ln 2}{\ln(1-p)}.}$$

### Q37

#### Solution

Ici $p = \frac{1}{10}$, donc $\alpha = d + \frac{\ln 2}{\ln(9/10)}$. De l'encadrement $2^{-1/6} < \frac{9}{10} < 2^{-1/7}$, en passant au logarithme :

$$-\frac{\ln 2}{6} < \ln\frac{9}{10} < -\frac{\ln 2}{7},$$

d'où, par division par $\ln\frac{9}{10} < 0$ :

$$-7 < \frac{\ln 2}{\ln(9/10)} < -6, \qquad \text{donc } \alpha \in \left] d - 7, d - 6 \right[.$$

Le plus petit entier strictement supérieur à $\alpha$ est donc $d - 6$.

$$\boxed{\text{Il faut commencer à chercher une place au numéro } d - 6, \text{ soit à une distance } 6 \text{ de l'arrivée.}}$$

### Q38

#### Solution

Le programme complété simule la stratégie : on part de $X = s$ et on avance tant que la place courante est occupée, c'est-à-dire tant que le tirage de Bernoulli renvoie `False` (place non libre) ; on s'arrête à la première place libre et on renvoie la distance à l'objectif.

```python
def Bernoulli(q):
    return (random() < q)

def distance(s, d, p):
    X = s
    while (not Bernoulli(p)):
        X = X + 1
    return (abs(X - d))
```

## Bilan

- **Problème 1** : $A = \frac{1}{2}\begin{pmatrix} 1 & -\sqrt{2} & 1 \\ \sqrt{2} & 0 & -\sqrt{2} \\ 1 & \sqrt{2} & 1 \end{pmatrix}$ est orthogonale (colonnes orthonormées), de déterminant 1 ; c'est la rotation d'axe $\operatorname{Vect}((1,0,1)^{\mathsf T})$ et d'angle $+\frac{\pi}{2}$, le signe de l'angle étant lu sur $\det(j, Aj, u) = \sqrt{2} > 0$. Sur $E$ muni de $\phi(M,M') = aa' + 2bb' + cc'$, la famille $\mathcal{B} = (\begin{pmatrix}1&0\\0&0\end{pmatrix}, \frac{1}{\sqrt{2}}\begin{pmatrix}0&1\\1&0\end{pmatrix}, \begin{pmatrix}0&0\\0&1\end{pmatrix})$ est orthonormée, $\mathrm{Mat}_{\mathcal{B}}(f) = A$, et la base $\mathcal{B}' = (\frac{1}{\sqrt{2}}I_2, \frac{1}{\sqrt{2}}\begin{pmatrix}0&1\\1&0\end{pmatrix}, \frac{1}{\sqrt{2}}\begin{pmatrix}-1&0\\0&1\end{pmatrix})$ donne $\mathrm{Mat}_{\mathcal{B}'}(f) = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 0 & -1 \\ 0 & 1 & 0 \end{pmatrix}$. Enfin $f$ conserve trace ($a+c$) et déterminant ($ac - b^2$).
- **Problème 2** : $u_0 = \pi$, $u_1 = 2$, $u_2 = \frac{\pi}{2}$ ; $(u_n)$ décroissante, $(n+1)u_{n+1} = nu_{n-1}$, $v_n = (n+1)u_{n+1}u_n = 2\pi$, d'où $\sqrt{\frac{2\pi}{n+1}} \leq u_n \leq \sqrt{\frac{2\pi}{n}}$ et $u_n \sim \sqrt{2\pi/n}$. La série $\sum u_n$ diverge, le rayon vaut $R = 1$, et pour $|x| < 1$ : $S(x) = \sum u_n x^n = \int_{-\pi/2}^{\pi/2}\frac{\mathrm{d}t}{1 - x\cos t} = \int_{-1}^{1}\frac{2\,\mathrm{d}u}{(1-x) + (1+x)u^2} = \frac{2(\pi - \arccos x)}{\sqrt{1-x^2}}$.
- **Problème 3** : $\mathbb{P}(X = n) = p(1-p)^{n-s}$ pour $n \geq s$ ; $Y = X - s + 1 \sim \mathcal{G}(p)$ sur $\mathbb{N}^*$, $\mathbb{E}(X) = s - 1 + \frac{1}{p}$, $\mathbb{V}(X) = \frac{1-p}{p^2}$ ; pour $p = \frac{1}{10}$ : $D_s = d - s - 9 + 18(\frac{9}{10})^{d-s}$. En général $D_{s+1} - D_s = 2(1-p)^{d-s} - 1$, et $D_s$ est minimale au plus petit entier $s$ strictement supérieur à $\alpha = d + \frac{\ln 2}{\ln(1-p)}$ ; pour $p = \frac{1}{10}$, comme $\alpha \in ]d-7, d-6[$, ce seuil vaut $s = d - 6$.

Méthodes à retenir : colonnes orthonormées pour $A^{\mathsf T}A = I_3$ et $\operatorname{tr} A = 1 + 2\cos\theta$ pour l'angle d'une rotation ; $\det(j, Aj, u)$ fixe l'orientation ; IPP avec $\cos t\,\mathrm{d}t$ pour les intégrales de Wallis, puis produit $(n+1)u_{n+1}u_n$, invariant tiré de la récurrence ; encadrement par monotonie pour l'équivalent ; somme géométrique finie puis passage à la limite pour sommer la série entière ; $u = \tan(t/2)$ pour $\int \frac{\mathrm{d}t}{1 - x\cos t}$ ; loi géométrique décalée pour le parking, différence finie $D_{s+1} - D_s$ et seuil $\alpha$ pour l'optimisation.

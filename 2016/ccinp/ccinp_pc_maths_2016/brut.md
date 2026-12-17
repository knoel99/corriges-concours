# CCINP PC — Maths 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/16a58f59b4e955f9573ca9b803749a1ca7bed147#diff-37562aafa8885646bc58fe664f66c5ed02c57763ecd4898bb5a95f35b236c7bf) |

## Présentation du sujet

Épreuve de Mathématiques, épreuve spécifique filière PC, concours CCINP, session 2016 (mardi 3 mai 2016, 14 h – 18 h ; calculatrices interdites). Le problème porte sur les **polynômes de Bernstein**

$$p_{k,n}(X) = \binom{n}{k} X^k (1-X)^{n-k}$$

pour $n \in \mathbb{N}$ et $k \in [[0,n]]$. Il comporte cinq parties largement indépendantes et 19 questions :

- **Partie 1 — Géométrie** (Q1–Q3) : une courbe de Bézier quadratique construite sur les $p_{k,2}$, la convexité du triangle $T = \{(x,y) \in [0,1]^2 \mid x+y \geq 1\}$, et la tangente à la courbe en chaque point ;
- **Partie 2 — Algèbre linéaire et probabilités** (Q4–Q9) : deux endomorphismes $\phi_n$ et $B_n$ de $\mathbb{R}_n[X]$, la base des $p_{k,n}$, la loi binomiale $\mathcal{B}(r,t)$ et ses moments, la restriction $\widetilde{B}_n$ à $\mathbb{R}_2[X]$, puis des limites de suites de matrices ;
- **Partie 3 — Analyse et probabilités** (Q10–Q11) : convergence uniforme vers $f$ des polynômes de Bernstein $B_n(f)$, pour $f$ de classe $C^1$ sur $[0,1]$, par une preuve probabiliste (Cauchy–Schwarz) ;
- **Partie 4 — Intégrales** (Q12–Q15) : convergence de $\int_0^1 B_n(f)$ et des sommes $S_n(f) = \frac{1}{n+1}\sum f(k/n)$, puis intégrales impropres à paramètre ;
- **Partie 5 — Séries de fonctions** (Q16–Q19) : étude de la série $\sum_n p_{k,n}(t)$ pour $k$ fixé.

Dépendances annoncées par l'énoncé : les parties 1 et 5 sont indépendantes ; la partie 3 n'utilise la partie 2 que par la question 5 ; la partie 4 n'utilise la partie 3 que par la question 11.d.

**Remarque** : le tracé demandé en 3.d est donné sous forme de croquis en mode texte.

## Partie 1 — Géométrie

### Q1
#### Solution

**1.a)** Par définition, pour $n = 2$ :

$$p_{0,2}(t) = (1-t)^2,$$

$$p_{1,2}(t) = \binom{2}{1} t(1-t),$$

$$p_{1,2}(t) = 2t(1-t),$$

$$p_{2,2}(t) = t^2.$$

**1.b)** On a $A_0 = (0,1)$, $A_1 = (1,1)$, $A_2 = (1,0)$, donc

$$A(t) = (1-t)A_0 + tA_1,$$

$$A(t) = (t,\, 1),$$

$$B(t) = (1-t)A_1 + tA_2,$$

$$B(t) = (1,\, 1-t).$$

Puis $C(t) = (1-t)A(t) + tB(t)$, d'où, en coordonnées :

$$C_x(t) = (1-t)t + t\cdot 1,$$

$$C_x(t) = 2t - t^2,$$

$$C_y(t) = (1-t)\cdot 1 + t(1-t),$$

$$C_y(t) = 1 - t^2.$$

Ainsi $C(t) = (2t - t^2,\, 1 - t^2)$.

**1.c)** Calculons $\sum_{k=0}^{2} p_{k,2}(t) A_k$. En abscisse :

$$0\cdot p_{0,2}(t) + 1\cdot p_{1,2}(t) + 1\cdot p_{2,2}(t) = 2t(1-t) + t^2,$$

$$0\cdot p_{0,2}(t) + 1\cdot p_{1,2}(t) + 1\cdot p_{2,2}(t) = 2t - t^2.$$

En ordonnée :

$$1\cdot p_{0,2}(t) + 1\cdot p_{1,2}(t) + 0\cdot p_{2,2}(t) = (1-t)^2 + 2t(1-t),$$

$$1\cdot p_{0,2}(t) + 1\cdot p_{1,2}(t) + 0\cdot p_{2,2}(t) = 1 - t^2.$$

On retrouve bien les coordonnées de $C(t)$, donc

$$C(t) = \sum_{k=0}^{2} p_{k,2}(t) A_k.$$

### Q2
#### Solution

Soient $M = (x,y)$ et $M' = (x',y')$ deux points de $T$, et $\lambda \in [0,1]$. Alors $\lambda x + (1-\lambda)x' \in [0,1]$ et de même $\lambda y + (1-\lambda)y' \in [0,1]$ (combinaison convexe de réels de $[0,1]$). De plus, comme $x+y \geq 1$ et $x'+y' \geq 1$ :

$$\lambda(x+y) + (1-\lambda)(x'+y') \geq 1.$$

Donc $\lambda M + (1-\lambda)M' \in T$ : **T est convexe**. (Autre rédaction : $T = [0,1]^2 \cap \{x+y \geq 1\}$ est l'intersection de deux parties convexes de $\mathbb{R}^2$.)

### Q3
#### Solution

**3.a)** Pour $t \in [0,1]$ : $x(t) = 2t - t^2 = 1 - (1-t)^2 \in [0,1]$ et $y(t) = 1 - t^2 \in [0,1]$. De plus

$$x(t) + y(t) = 1 + 2t(1-t),$$

$$x(t) + y(t) \geq 1.$$

Donc $C(t) \in T$ pour tout $t \in [0,1]$ : l'arc $C$ est inclus dans $T$.

**3.b)** $C$ est dérivable et

$$C'(t) = (2 - 2t,\, -2t).$$

Comme $C'(t) \neq (0,0)$ sur $[0,1]$, la courbe est régulière et un vecteur directeur de la tangente $D_t$ en $C(t)$ est

$$\vec{v}(t) = (1-t,\, -t).$$

**3.c)** On a $A(t) = (t,1)$ et $B(t) = (1,1-t)$, donc

$$\overrightarrow{A(t)B(t)} = (1-t,\, -t),$$

$$\overrightarrow{A(t)B(t)} = \vec{v}(t).$$

Par ailleurs $C(t) - A(t) = (2t - t^2 - t,\, 1 - t^2 - 1) = (t - t^2,\, -t^2) = t(1-t,\, -t)$, donc

$$C(t) = A(t) + t\,\overrightarrow{A(t)B(t)}.$$

Puisque $t \in [0,1]$, le point $C(t)$ appartient au segment $[A(t), B(t)]$. La droite $D_t$ passe par $C(t)$ avec la direction $(1-t,-t)$, tout comme la droite $(A(t)B(t))$ ; ces deux droites coïncident donc, et

$$[A(t), B(t)] \subset D_t.$$

**3.d)** Description du tracé, dans un repère orthonormé :

- $T$ est le triangle du carré unité de sommets $(0,1)$, $(1,1)$, $(1,0)$, délimité par la diagonale $x + y = 1$ ;
- $C$ est l'arc de parabole d'équation $(x - y + 1)^2 = 4(1-y)$, joignant $A_0 = (0,1)$ (pour $t = 0$) à $A_2 = (1,0)$ (pour $t = 1$) et passant par $C(1/2) = (3/4,\, 3/4)$ ;
- les segments demandés sont les tangentes à $C$ : pour $t = 0$, le segment $[(0,1), (1,1)]$ (bord supérieur du carré) ; pour $t = 1/2$, le segment $[(1/2, 1), (1, 1/2)]$, d'équation $x + y = 3/2$, tangent à $C$ en $(3/4, 3/4)$ ; pour $t = 1$, le segment $[(1,1), (1,0)]$ (bord droit du carré). La tangente en $C(t)$ a pour équation $t x + (1-t) y = 1 - t + t^2$.

```text
  y A0
  1 ooooooooooo-----+---------------+ A1
    | .        oooooo \             |
    |   .            ooo\           |
    |     .              o\         |
    |       .              o*       |
    |         .              o\     |
    |           .              o\   |
    |             .             o \ |
1/2 |               .            o  +
    |                 .           o |
    |                   .          o|
    |                     .        o|
    |                       .      o|
    |                         .     o
    |                           .   o
    |                             . o
  0 +---------------+---------------o--> x
    0              1/2              1 (A2)

o : courbe C, de A0 = (0,1) à A2 = (1,0)       * : C(1/2) = (3/4, 3/4)
. : droite x + y = 1 ; T est le triangle A0 A1 A2, au-dessus de cette droite
\ : segment [A(1/2), B(1/2)], de (1/2, 1) à (1, 1/2)
bord supérieur : segment [A(0), B(0)] = [A0, A1] ; bord droit : segment [A(1), B(1)] = [A1, A2]
```

## Partie 2 — Algèbre linéaire et probabilités

### Q4
#### Solution

**4.a)** La linéarité de $\phi_n$ et de $B_n$ est immédiate. Montrons qu'ils laissent stable $\mathbb{R}_n[X]$. Si $P = \sum_{j=0}^{n} a_j X^j$, alors $nXP = \sum_j a_j n X^{j+1}$ et $X(1-X)P' = \sum_j a_j j X^j(1-X)$, donc

$$\phi_n(P)(X) = \sum_{j=0}^{n} a_j X^j\bigl(j + (n-j)X\bigr).$$

Pour $j \leq n-1$, le terme $X^j(j + (n-j)X)$ est de degré $\leq j+1 \leq n$ ; pour $j = n$, il vaut $nX^n$. Donc $\deg \phi_n(P) \leq n$. Pour $B_n$ : chaque $p_{k,n}$ est de degré $n$, donc $B_n(P) = \sum_{k=0}^n P(k/n) p_{k,n} \in \mathbb{R}_n[X]$. Ainsi $\phi_n$ et $B_n$ sont des endomorphismes de $\mathbb{R}_n[X]$.

**4.b)** On a

$$p'_{k,n}(X) = \binom{n}{k}\Bigl[k X^{k-1}(1-X)^{n-k} - (n-k)X^k(1-X)^{n-k-1}\Bigr],$$

d'où

$$X(1-X)p'_{k,n}(X) = k(1-X)p_{k,n}(X) - (n-k)X p_{k,n}(X).$$

En ajoutant $nXp_{k,n}(X)$ :

$$\phi_n(p_{k,n})(X) = \bigl[nX + k(1-X) - (n-k)X\bigr] p_{k,n}(X).$$

Or $nX - (n-k)X = kX$, donc le crochet vaut $kX + k(1-X) = k$, et

$$\phi_n(p_{k,n}) = k\, p_{k,n}.$$

**4.c)** D'après 4.b, chaque $p_{k,n}$ est vecteur propre de $\phi_n$ pour la valeur propre $k$. Les $n+1$ valeurs propres $0, 1, \dots, n$ étant distinctes, la famille $F = (p_{0,n}, \dots, p_{n,n})$ est libre ; comme $\mathrm{card}\, F = n+1 = \dim \mathbb{R}_n[X]$, **F est une base de $\mathbb{R}_n[X]$**. L'endomorphisme $\phi_n$ d'un espace de dimension $n+1$ admet $n+1$ valeurs propres distinctes, donc **$\phi_n$ est diagonalisable**.

**4.d)** On a $\phi_n(p_{0,n}) = 0 \cdot p_{0,n} = 0$ avec $p_{0,n} = (1-X)^n \neq 0$ : le noyau de $\phi_n$ n'est pas réduit à $\{0\}$, donc $\phi_n$ n'est pas bijectif.

Soit $P \in \mathbb{R}_n[X]$ tel que $B_n(P) = 0$, c'est-à-dire $\sum_{k=0}^{n} P(k/n) p_{k,n} = 0$. $F$ étant une base, on en déduit $P(k/n) = 0$ pour tout $k \in [[0,n]]$. Le polynôme $P$, de degré $\leq n$, admet les $n+1$ racines distinctes $0, 1/n, \dots, 1$ : il est nul. $B_n$ est donc injectif, et comme c'est un endomorphisme d'un espace de dimension finie, **$B_n$ est bijectif**.

### Q5
#### Solution

**5.a)** Exemple : on effectue $r$ épreuves de Bernoulli indépendantes, chacune réussissant avec la probabilité $t \in [0,1]$ (par exemple $r$ lancers d'une pièce amenant « pile » avec probabilité $t$) ; $T_r$ désigne le nombre de succès, et $T_r \sim \mathcal{B}(r,t)$.

**5.b)** $T_r$ suit la loi binomiale $\mathcal{B}(r,t)$, donc

$$T_r(\Omega) = [[0,r]],$$

et, par définition de cette loi, pour tout $k \in [[0,r]]$ :

$$\mathbf{P}(T_r = k) = \binom{r}{k} t^k (1-t)^{r-k},$$

c'est-à-dire $\mathbf{P}(T_r = k) = p_{k,r}(t)$. Par suite $\bar T_r$ prend les valeurs $k/r$, $k \in [[0,r]]$, et $\mathbf{P}(\bar T_r = k/r) = p_{k,r}(t)$.

**5.c)** Pour $T_r \sim \mathcal{B}(r,t)$ :

$$E(T_r) = rt,$$

$$V(T_r) = rt(1-t),$$

$$E(T_r^2) = V(T_r) + E(T_r)^2,$$

$$E(T_r^2) = rt(1-t) + r^2 t^2.$$

Comme $\bar T_r = T_r / r$ :

$$E(\bar T_r) = t,$$

$$V(\bar T_r) = \frac{t(1-t)}{r},$$

$$E(\bar T_r^2) = \frac{t(1-t)}{r} + t^2.$$

On vérifie la forme annoncée :

$$E(\bar T_r^2) = \frac{t}{r} + \frac{r-1}{r}\, t^2.$$

**5.d)** En sommant les probabilités (5.b) :

$$\sum_{k=0}^{r} p_{k,r}(t) = 1.$$

Par la formule de transfert rappelée par l'énoncé (appliquée à $Y = T_r$, avec $h(k) = k/r$ puis $h(k) = (k/r)^2$), 5.b et 5.c, pour tout $t \in [0,1]$ :

$$\sum_{k=0}^{r} \frac{k}{r}\, p_{k,r}(t) = E(\bar T_r),$$

$$\sum_{k=0}^{r} \frac{k}{r}\, p_{k,r}(t) = t,$$

$$\sum_{k=0}^{r} \left(\frac{k}{r}\right)^{2} p_{k,r}(t) = E(\bar T_r^2),$$

$$\sum_{k=0}^{r} \left(\frac{k}{r}\right)^{2} p_{k,r}(t) = \frac{t(1-t)}{r} + t^2,$$

$$\sum_{k=0}^{r} \left(\frac{k}{r}\right)^{2} p_{k,r}(t) = \left(1 - \frac{1}{r}\right) t^2 + \frac{1}{r}\, t.$$

**5.e)** Dans chaque égalité, les deux membres sont des polynômes en $t$ (sommes finies de polynômes). Ils coïncident sur $[0,1]$, qui est infini ; leur différence est un polynôme nul sur une partie infinie de $\mathbb{R}$, donc nul : les trois égalités restent valables pour tout $t \in \mathbb{R}$.

### Q6
#### Solution

Comme $n \geq 2$, $\mathbb{R}_2[X] = \mathrm{Vect}(1, X, X^2)$ est un sous-espace vectoriel de $\mathbb{R}_n[X]$. Montrons la stabilité par $B_n$. Par linéarité de $B_n$, il suffit de traiter la base canonique $(1, X, X^2)$ de $\mathbb{R}_2[X]$. En appliquant les trois égalités de 5.d avec $r = n$, pour tout $t \in [0,1]$ :

$$B_n(1)(t) = \sum_{k=0}^{n} p_{k,n}(t),$$

$$B_n(1)(t) = 1,$$

$$B_n(X)(t) = \sum_{k=0}^{n} \frac{k}{n} p_{k,n}(t),$$

$$B_n(X)(t) = t,$$

$$B_n(X^2)(t) = \sum_{k=0}^{n} \left(\frac{k}{n}\right)^{2} p_{k,n}(t),$$

$$B_n(X^2)(t) = t^2 + \frac{t(1-t)}{n}.$$

(Ces égalités de polynômes, vraies sur $[0,1]$, le sont sur $\mathbb{R}$ d'après 5.e.) Ainsi $B_n(1)$, $B_n(X)$ et $B_n(X^2)$ appartiennent à $\mathbb{R}_2[X]$, d'où $B_n(\mathbb{R}_2[X]) \subset \mathbb{R}_2[X]$ : $\mathbb{R}_2[X]$ est stable par $B_n$, et $\widetilde{B}_n$ est l'endomorphisme induit.

### Q7
#### Solution

Dans la base canonique $(1, X, X^2)$ de $\mathbb{R}_2[X]$, d'après Q6 : $\widetilde{B}_n(1) = 1$ donne la colonne $(1,0,0)$, $\widetilde{B}_n(X) = X$ donne $(0,1,0)$, et $\widetilde{B}_n(X^2) = \frac{1}{n} X + \left(1 - \frac{1}{n}\right) X^2$ donne $(0, \frac{1}{n}, 1 - \frac{1}{n})$. Donc

$$A_n = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & \frac{1}{n} \\ 0 & 0 & 1 - \frac{1}{n} \end{pmatrix}.$$

Par ailleurs

$$\left(1 - \frac{1}{n}\right) I_3 + \frac{1}{n} H = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & \frac{1}{n} \\ 0 & 0 & 1 - \frac{1}{n} \end{pmatrix},$$

puisque $H$ a des 1 aux positions $(1,1)$, $(2,2)$, $(2,3)$. D'où $A_n = \left(1 - \frac{1}{n}\right) I_3 + \frac{1}{n} H$.

### Q8
#### Solution

**8.a)** Calcul direct : $H^2 = H$. La matrice $H$ est donc un projecteur, et tout projecteur est diagonalisable (son polynôme annulateur $X(X-1)$ est scindé à racines simples). **H est diagonalisable.** (Autre rédaction : $H$ est triangulaire de valeurs propres $1$ (double) et $0$ (simple), avec $\dim \ker(H - I_3) = 2$ et $\dim \ker H = 1$, égales aux multiplicités.)

**8.b)** $Q$ est triangulaire supérieure avec des 1 sur toute sa diagonale, donc $\det Q = 1 \neq 0$ : **Q est inversible**.

**8.c)** On veut $H = Q D Q^{-1}$, soit $H Q = Q D$. Or $Q D$ est la matrice $Q$ dont la troisième colonne est remplacée par des 0 :

$$Q D = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 0 \end{pmatrix},$$

et

$$H Q = \begin{pmatrix} 1 & 0 & a \\ 0 & 1 & 1+b \\ 0 & 0 & 0 \end{pmatrix}.$$

L'égalité $H Q = Q D$ impose $a = 0$ et $1 + b = 0$, c'est-à-dire $b = -1$. Ces valeurs conviennent (et $Q$ est inversible d'après 8.b) : **$a = 0$, $b = -1$**.

### Q9
#### Solution

**9.a)** Coefficient par coefficient : les entrées diagonales de $A_n$ valent $1$ ou $1 - 1/n$ et tendent vers $1$ ; l'entrée $(2,3)$ vaut $1/n$ et tend vers $0$. D'après le critère admis (convergence d'une suite de matrices, pour une norme quelconque, équivaut à la convergence coefficient par coefficient) :

$$\lim_{n \to +\infty} A_n = I_3.$$

**9.b)** Pour $M, N \in \mathcal{M}_3(\mathbb{R})$ et $\lambda \in \mathbb{R}$ :

$$\psi(\lambda M + N) = Q(\lambda M + N) Q^{-1},$$

$$\psi(\lambda M + N) = \lambda Q M Q^{-1} + Q N Q^{-1},$$

$$\psi(\lambda M + N) = \lambda\, \psi(M) + \psi(N).$$

L'application $\psi$ est linéaire.

**9.c)** Si $M_n \to M$ coefficient par coefficient, alors pour tout $(i,j)$ :

$$(Q M_n Q^{-1})_{ij} = \sum_{k=1}^{3} \sum_{l=1}^{3} Q_{ik} (Q^{-1})_{lj} (M_n)_{kl}.$$

C'est une somme finie de produits de suites convergentes, donc

$$\lim_{n \to +\infty} (Q M_n Q^{-1})_{ij} = \sum_{k,l} Q_{ik} (Q^{-1})_{lj} M_{kl},$$

$$\lim_{n \to +\infty} (Q M_n Q^{-1})_{ij} = (Q M Q^{-1})_{ij}.$$

Ainsi $Q M_n Q^{-1} \to Q M Q^{-1}$.

**9.d)** Par définition de $A_n$ (Q7) et comme $H = Q D Q^{-1}$ :

$$A_n = \left(1 - \frac{1}{n}\right) I_3 + \frac{1}{n} H,$$

$$A_n = Q\left[\left(1 - \frac{1}{n}\right) I_3 + \frac{1}{n} D\right] Q^{-1}.$$

Or

$$\left(1 - \frac{1}{n}\right) I_3 + \frac{1}{n} D = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 - \frac{1}{n} \end{pmatrix},$$

$$D_n = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 - \frac{1}{n} \end{pmatrix},$$

donc $A_n = Q D_n Q^{-1}$.

**9.e)** ($n \geq 2$ fixé.) Par récurrence immédiate, $A_n^m = Q D_n^m Q^{-1}$ avec $D_n^m = \mathrm{diag}(1, 1, (1 - 1/n)^m)$. Comme $\left|1 - \frac{1}{n}\right| < 1$ pour $n \geq 2$, on a $(1 - 1/n)^m \to 0$ quand $m \to +\infty$, donc $D_n^m \to D$ coefficient par coefficient. D'après 9.c :

$$\lim_{m \to +\infty} A_n^m = Q D Q^{-1},$$

$$\lim_{m \to +\infty} A_n^m = H = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 1 \\ 0 & 0 & 0 \end{pmatrix}.$$

(L'exposant, noté $\ell$ dans l'énoncé, est noté ici $m$.)

**9.f)** On a $A_n^n = Q D_n^n Q^{-1} = Q\, \mathrm{diag}\bigl(1, 1, (1 - 1/n)^n\bigr) Q^{-1}$. Or $(1 - 1/n)^n \to e^{-1}$, donc $D_n^n \to \mathrm{diag}(1, 1, e^{-1})$ coefficient par coefficient. Par 9.c :

$$\lim_{n \to +\infty} A_n^n = Q \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & e^{-1} \end{pmatrix} Q^{-1}.$$

Comme $\mathrm{diag}(1,1,e^{-1}) = e^{-1} I_3 + (1 - e^{-1}) D$, on obtient

$$\lim_{n \to +\infty} A_n^n = e^{-1} I_3 + (1 - e^{-1}) H,$$

$$\lim_{n \to +\infty} A_n^n = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 1 - e^{-1} \\ 0 & 0 & e^{-1} \end{pmatrix}.$$

## Partie 3 — Analyse et probabilités

### Q10
#### Solution

**10.a)** $Y$ admet une variance, donc $Y$ et $Y^2$ sont d'espérance finie. Par l'inégalité de Cauchy–Schwarz, appliquée à $Y$ et à la variable constante égale à 1 :

$$E(Y)^2 = E(Y \cdot 1)^2,$$

$$E(Y \cdot 1)^2 \leq E(Y^2)\, E(1^2),$$

$$E(Y^2)\, E(1^2) = E(Y^2).$$

Ainsi $E(Y)^2 \leq E(Y^2)$ (c'est aussi la positivité de la variance $V(Y) = E(Y^2) - E(Y)^2$). Par croissance de la racine carrée :

$$E(Y) \leq |E(Y)| \leq \sqrt{E(Y^2)}.$$

**10.b)** On applique 10.a à $Y = |Z|$, où $Z = t - \bar T_n$ (variable finie, donc admettant une variance) :

$$E(|Z|) \leq \sqrt{E(Z^2)}.$$

Or $E(Z) = t - E(\bar T_n) = 0$, donc $E(Z^2) = V(\bar T_n) = \frac{t(1-t)}{n}$ d'après 5.c. D'où

$$E\bigl(|t - \bar T_n|\bigr) \leq \sqrt{\frac{t(1-t)}{n}}.$$

### Q11
#### Solution

**11.a)** $f$ est de classe $C^1$ sur $[0,1]$, donc $f'$ est continue sur le segment $[0,1]$, qui est compact : $f'$ est bornée. Posons $M_f = \max_{x \in [0,1]} |f'(x)|$. Par l'inégalité des accroissements finis, pour tous $a, b \in [0,1]$ :

$$|f(a) - f(b)| \leq M_f |a - b|.$$

**11.b)** $\bar T_n$ prend ses valeurs dans $[0,1]$, donc presque sûrement $|f(t) - f(\bar T_n)| \leq M_f |t - \bar T_n|$. En passant à l'espérance et avec 10.b :

$$E\bigl(|f(t) - f(\bar T_n)|\bigr) \leq M_f \, E\bigl(|t - \bar T_n|\bigr),$$

$$E\bigl(|f(t) - f(\bar T_n)|\bigr) \leq M_f \sqrt{\frac{t(1-t)}{n}}.$$

**11.c)** On rappelle que $f(t) - B_n(f)(t) = E\bigl(f(t) - f(\bar T_n)\bigr)$. Donc

$$\bigl|f(t) - B_n(f)(t)\bigr| \leq E\bigl(|f(t) - f(\bar T_n)|\bigr),$$

$$\bigl|f(t) - B_n(f)(t)\bigr| \leq M_f \sqrt{\frac{t(1-t)}{n}}.$$

Or $t(1-t) \leq \frac{1}{4}$ sur $[0,1]$ (maximum atteint en $t = 1/2$), d'où

$$\bigl|f(t) - B_n(f)(t)\bigr| \leq \frac{M_f}{2\sqrt{n}}.$$

**11.d)** La borne obtenue en 11.c est indépendante de $t$ :

$$\sup_{t \in [0,1]} \bigl|f(t) - B_n(f)(t)\bigr| \leq \frac{M_f}{2\sqrt{n}},$$

et $\frac{M_f}{2\sqrt{n}} \to 0$ quand $n \to +\infty$. Donc la suite $(B_n(f))_{n \in \mathbb{N}^*}$ **converge uniformément vers $f$ sur $[0,1]$**.

## Partie 4 — Intégrales

### Q12
#### Solution

Par linéarité et positivité de l'intégrale :

$$\left|\int_0^1 B_n(f)(x)\,dx - \int_0^1 f(x)\,dx\right| \leq \int_0^1 \bigl|B_n(f)(x) - f(x)\bigr|\,dx,$$

$$\int_0^1 \bigl|B_n(f)(x) - f(x)\bigr|\,dx \leq \sup_{x \in [0,1]} \bigl|B_n(f)(x) - f(x)\bigr|.$$

Le membre de droite tend vers 0 d'après 11.d ($f$ est $C^1$), donc

$$\lim_{n \to +\infty} \int_0^1 B_n(f)(x)\,dx = \int_0^1 f(x)\,dx.$$

### Q13
#### Solution

**13.a)** Pour $a \geq 1$ et $b \geq 0$, intégration par parties avec $u = x^a$ et $dv = (1-x)^b dx$ :

$$\int_0^1 x^a (1-x)^b dx = \left[-\frac{x^a (1-x)^{b+1}}{b+1}\right]_0^1 + \frac{a}{b+1} \int_0^1 x^{a-1} (1-x)^{b+1} dx.$$

Le crochet est nul (car $a \geq 1$), d'où

$$\int_0^1 x^a (1-x)^b dx = \frac{a}{b+1} \int_0^1 x^{a-1} (1-x)^{b+1} dx.$$

**13.b)** En itérant 13.a $k$ fois :

$$\int_0^1 x^k (1-x)^{n-k} dx = \frac{k!}{(n-k+1)(n-k+2)\cdots n} \int_0^1 (1-x)^n dx,$$

$$\int_0^1 x^k (1-x)^{n-k} dx = \frac{k!\,(n-k)!}{n!} \cdot \frac{1}{n+1},$$

$$\int_0^1 x^k (1-x)^{n-k} dx = \frac{k!\,(n-k)!}{(n+1)!}.$$

Donc

$$\int_0^1 p_{k,n}(x)\,dx = \binom{n}{k} \frac{k!\,(n-k)!}{(n+1)!},$$

$$\int_0^1 p_{k,n}(x)\,dx = \frac{1}{n+1},$$

valeur indépendante de $k$.

**13.c)** D'après 13.b :

$$S_n(f) = \frac{1}{n+1} \sum_{k=0}^{n} f\Bigl(\frac{k}{n}\Bigr),$$

$$S_n(f) = \sum_{k=0}^{n} f\Bigl(\frac{k}{n}\Bigr) \int_0^1 p_{k,n}(x)\,dx,$$

$$S_n(f) = \int_0^1 B_n(f)(x)\,dx.$$

Par Q12, on conclut :

$$\lim_{n \to +\infty} S_n(f) = \int_0^1 f(x)\,dx.$$

### Q14
#### Solution

Soit $f$ continue sur $[0,1]$. Pour $n \geq 1$, on isole le terme $k = n$ de la somme :

$$S_n(f) = \frac{n}{n+1} \cdot \frac{1}{n} \sum_{k=0}^{n-1} f\Bigl(\frac{k}{n}\Bigr) + \frac{f(1)}{n+1}.$$

Comme $f$ est continue sur le segment $[0,1]$, le théorème sur les sommes de Riemann donne

$$\lim_{n \to +\infty} \frac{1}{n} \sum_{k=0}^{n-1} f\Bigl(\frac{k}{n}\Bigr) = \int_0^1 f(x)\,dx.$$

De plus $\frac{n}{n+1} \to 1$ et $\frac{f(1)}{n+1} \to 0$. Par opérations sur les limites, on a bien $\lim_{n \to +\infty} S_n(f) = \int_0^1 f(x)\,dx$ pour $f$ seulement continue sur $[0,1]$.

### Q15
#### Solution

**15.a)** Soit $x \in [0,1]$. Au voisinage de $u = 0$, l'intégrande est équivalent à $u^a$ avec $a \geq 0$, donc intégrable. Au voisinage de $+\infty$ : si $x > 0$, $(1+xu)^b \sim (xu)^b$ donc l'intégrande est équivalent à $x^b u^{a+b-c}$, avec $a+b-c \leq -2 < -1$, donc intégrable ; si $x = 0$, l'intégrande vaut $\frac{u^a}{(1+u)^c} \sim u^{a-c}$ et $a \leq a+b \leq c-2$, donc $a - c \leq -2 < -1$, intégrable. **L'intégrale est convergente pour tout $x \in [0,1]$.**

**15.b)** Posons $g(x,u) = \frac{u^a (1+xu)^b}{(1+u)^c}$. Pour tout $x \in [0,1]$, $u \mapsto g(x,u)$ est intégrable sur $[0,+\infty[$ (15.a). Pour tout $u \geq 0$, $x \mapsto g(x,u)$ est de classe $C^1$ sur $[0,1]$, et $u \mapsto \frac{\partial g}{\partial x}(x,u)$ est continue sur $[0,+\infty[$, avec

$$\frac{\partial g}{\partial x}(x,u) = b\, \frac{u^{a+1}(1+xu)^{b-1}}{(1+u)^c}.$$

Pour $x \in [0,1]$ et $b \geq 1$ :

$$\left|\frac{\partial g}{\partial x}(x,u)\right| \leq \frac{b\, u^{a+1}}{(1+u)^{c-b+1}}.$$

Cette fonction dominante est intégrable sur $[0,+\infty[$ (au voisinage de 0 : $u^{a+1}$ avec $a+1 \geq 1 > -1$ ; au voisinage de $+\infty$ : $u^{a+1-(c-b+1)} = u^{a+b-c}$ avec $a+b-c \leq -2$). Par le théorème de dérivation sous le signe somme, **F est de classe $C^1$ sur $[0,1]$** et

$$F'(x) = \int_0^{+\infty} b\, \frac{u^{a+1}(1+xu)^{b-1}}{(1+u)^c}\,du.$$

**15.c)** $h(t) = \frac{t}{1-t}$ est de classe $C^1$ sur $[0,1[$ et

$$h'(t) = \frac{1}{(1-t)^2} > 0,$$

donc $h$ est strictement croissante. Comme $h(0) = 0$ et $\lim_{t \to 1^-} h(t) = +\infty$, $h$ réalise une bijection de classe $C^1$ de $[0,1[$ sur $[0,+\infty[$.

**15.d)** On a $F(0) = \int_0^{+\infty} \frac{u^a}{(1+u)^c}\,du$. Par le changement de variable $u = h(t) = \frac{t}{1-t}$ (soit $t = \frac{u}{1+u}$, $du = \frac{dt}{(1-t)^2}$, $1+u = \frac{1}{1-t}$) :

$$F(0) = \int_0^1 t^a (1-t)^{c-a-2}\,dt,$$

$$F(0) = \frac{a!\,(c-a-2)!}{(c-1)!}.$$

De même $F(1) = \int_0^{+\infty} \frac{u^a (1+u)^b}{(1+u)^c}\,du = \int_0^{+\infty} \frac{u^a}{(1+u)^{c-b}}\,du$, et le même changement de variable donne

$$F(1) = \int_0^1 t^a (1-t)^{c-a-b-2}\,dt,$$

$$F(1) = \frac{a!\,(c-a-b-2)!}{(c-b-1)!}.$$

(Le changement de variable est licite d'après 15.c : $h$ est une bijection strictement croissante de classe $C^1$ de $[0,1[$ sur $[0,+\infty[$. Les deux valeurs viennent du calcul de 13.b, $\int_0^1 x^k (1-x)^{n-k}\,dx = \frac{k!\,(n-k)!}{(n+1)!}$, appliqué avec $k = a$ et $n = c-2$, puis $n = c-b-2$ ; on a bien $a \leq c-b-2 \leq c-2$.)

## Partie 5 — Séries de fonctions

### Q16
#### Solution

On a

$$\binom{n}{k} = \frac{n(n-1)\cdots(n-k+1)}{k!},$$

et chacun des $k$ facteurs du numérateur est équivalent à $n$ quand $n \to +\infty$, donc

$$\binom{n}{k} \sim \frac{n^k}{k!}.$$

Pour $t \in \,]0,1[\,$, $f_n(t) = \binom{n}{k} t^k (1-t)^{n-k}$, d'où

$$f_n(t) \sim \frac{n^k}{k!}\, t^k (1-t)^{n-k}.$$

### Q17
#### Solution

Il s'agit de montrer que, pour tout $t \in [0,1]$, la série numérique $\sum f_n(t)$ converge.

- Si $t \in \,]0,1[\,$ : d'après Q16, $f_n(t) \sim \frac{t^k}{k!(1-t)^k}\, n^k (1-t)^n$. La série à termes strictement positifs $\sum n^k (1-t)^n$ converge par la règle de d'Alembert : le quotient de deux termes consécutifs, $\left(\frac{n+1}{n}\right)^k (1-t)$, tend vers $1-t < 1$. Par comparaison de séries à termes positifs (équivalents), la série $\sum f_n(t)$ converge.
- Si $t = 0$ : $f_n(0) = 0$ pour tout $n$ (car $k \geq 1$), donc la série $\sum f_n(0)$ converge.
- Si $t = 1$ : $f_n(1) = \binom{n}{k} 0^{n-k}$ vaut 1 si $n = k$ et 0 si $n > k$ ; la série $\sum f_n(1)$ n'a qu'un terme non nul, donc elle converge.

**La série $\sum f_n$ converge simplement sur $[0,1]$.**

### Q18
#### Solution

D'après les valeurs calculées en Q17, $f_n(0) = 0$ pour tout $n$, et $f_n(1)$ vaut 1 si $n = k$, 0 sinon. Donc

$$S(0) = \sum_{n=0}^{+\infty} f_n(0),$$

$$S(0) = 0,$$

$$S(1) = \sum_{n=0}^{+\infty} f_n(1),$$

$$S(1) = 1.$$

### Q19
#### Solution

**19.a)** Pour $|u| < 1$, série géométrique de raison $u$ :

$$\frac{1}{1-u} = \sum_{m=0}^{+\infty} u^m.$$

**19.b)** La série entière a un rayon de convergence égal à 1 ; on peut donc dériver terme à terme $k$ fois sur $]-1,1[$ (a fortiori sur $[0,1[\,)$ :

$$\frac{d^k}{du^k}\left(\frac{1}{1-u}\right) = \frac{k!}{(1-u)^{k+1}},$$

$$\frac{d^k}{du^k}\left(\sum_{m=0}^{+\infty} u^m\right) = \sum_{m=k}^{+\infty} m(m-1)\cdots(m-k+1)\, u^{m-k}.$$

D'où, pour tout $u \in [0,1[\,$,

$$\sum_{n=k}^{+\infty} n(n-1)\cdots(n-k+1)\, u^{n-k} = \frac{k!}{(1-u)^{k+1}}.$$

**19.c)** Soit $t \in \,]0,1]$ et posons $u = 1-t \in [0,1[\,$. Alors

$$S(t) = \sum_{n=k}^{+\infty} \binom{n}{k} t^k (1-t)^{n-k},$$

$$S(t) = t^k \sum_{m=0}^{+\infty} \binom{m+k}{k} u^m.$$

En divisant l'égalité de 19.b par $k!$ et en réindexant ($n = m+k$) :

$$\sum_{m=0}^{+\infty} \binom{m+k}{k} u^m = \frac{1}{(1-u)^{k+1}}.$$

Donc

$$S(t) = \frac{t^k}{(1-(1-t))^{k+1}},$$

$$S(t) = \frac{t^k}{t^{k+1}},$$

$$S(t) = \frac{1}{t}.$$

**19.d)** **Non**, la série ne converge pas normalement sur $[0,1]$. En effet $f_n$ est positive sur $[0,1]$ et son maximum est atteint en $t = k/n$ (annulation de la dérivée logarithmique), donc

$$\sup_{t \in [0,1]} f_n(t) = \binom{n}{k}\Bigl(\frac{k}{n}\Bigr)^k \Bigl(1-\frac{k}{n}\Bigr)^{n-k},$$

$$\sup_{t \in [0,1]} f_n(t) \sim \frac{k^k e^{-k}}{k!},$$

$$\frac{k^k e^{-k}}{k!} \neq 0$$

($k$ étant fixé, cette constante est strictement positive). Le supremum du terme général ne tend pas vers 0 : il n'y a pas convergence normale. (On peut aussi invoquer la discontinuité de la somme en 0 : $S(0) = 0$ mais $S(t) = 1/t \to +\infty$ quand $t \to 0^+$, alors qu'une convergence normale de fonctions continues aurait une somme continue.)

## Bilan

- **Partie 1 (géométrie)** : la courbe de Bézier quadratique $C(t) = \sum_{k=0}^2 p_{k,2}(t) A_k$ reste dans le triangle $T$ ; le point $C(t)$ appartient au segment $[A(t),B(t)]$, qui est porté par la tangente en $C(t)$ (propriété de convexité des courbes de Bézier).
- **Partie 2 (algèbre et probabilités)** : $\phi_n(p_{k,n}) = k p_{k,n}$ fait de $F$ une base de $\mathbb{R}_n[X]$ ; $\phi_n$ est diagonalisable mais non bijective (0 est valeur propre), $B_n$ est bijective (un polynôme de degré $\leq n$ avec $n+1$ racines est nul). Les moments de $\mathcal{B}(r,t)$ redonnent les trois sommes de Bernstein $\sum p_{k,r} = 1$, $\sum \frac{k}{r} p_{k,r} = t$, $\sum (\frac{k}{r})^2 p_{k,r} = t^2 + \frac{t(1-t)}{r}$, valables sur $\mathbb{R}$ entier. Restriction à $\mathbb{R}_2[X]$ : $A_n = (1-\frac1n)I_3 + \frac1n H$ avec $H$ projecteur, $H = QDQ^{-1}$ ; limites : $A_n \to I_3$, $A_n^m \to H$ ($n$ fixé $\geq 2$, $m \to \infty$), $A_n^n \to e^{-1}I_3 + (1-e^{-1})H$.
- **Partie 3 (analyse)** : preuve probabiliste de la convergence uniforme de $B_n(f)$ vers $f$ pour $f \in C^1$ : Cauchy–Schwarz donne $E|t - \bar T_n| \leq \sqrt{t(1-t)/n}$, les accroissements finis donnent l'erreur $\leq M_f/(2\sqrt n)$.
- **Partie 4 (intégrales)** : $\int_0^1 p_{k,n} = \frac{1}{n+1}$ (intégration par parties itérée / bêta), d'où $S_n(f) = \int_0^1 B_n(f) \to \int_0^1 f$ ; le cas $f$ seulement continue se traite par les sommes de Riemann. Intégrales impropres à paramètre : convergence par équivalents en 0 et $+\infty$, dérivation sous domination, changement de variable $u = t/(1-t)$, valeurs bêta de $F(0)$ et $F(1)$.
- **Partie 5 (séries)** : $\binom{n}{k} \sim n^k/k!$ ; $\sum f_n$ converge simplement sur $[0,1]$ ; $S(t) = 1/t$ sur $]0,1]$, $S(0) = 0$, $S(1) = 1$ ; pas de convergence normale sur $[0,1]$ car $\sup f_n \to k^k e^{-k}/k! \neq 0$ (somme discontinue en 0).

**Pré-requis mobilisés** : convexité, courbes paramétrées et tangentes ; endomorphismes, diagonalisation, changement de base matriciel ; loi binomiale et moments ; limites de suites de matrices ; intégration par parties et intégrale bêta ; inégalité de Cauchy–Schwarz et espérance ; sommes de Riemann ; séries entières et convergence normale ; théorème de dérivation sous l'intégrale.
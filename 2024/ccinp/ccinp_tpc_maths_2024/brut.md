# CCINP TPC — Maths 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/2457cd24287490b58b1e3f08c960c8fdfab5853d#diff-04fda619189db9ad97d646ef4ae55567eaf782d4d966aa29471c9d470a64ca6b) |

## Présentation du sujet

Épreuve spécifique de Mathématiques du concours CCINP, filière TPC, session 2024 (TPC1M, durée 4 h, calculatrices autorisées). Le sujet comporte deux exercices et un problème indépendants, soit 26 questions :

- **Exercice 1 (Q1–Q5)** : modélisation de la couleur quotidienne d'un drapeau de baignade (vert, jaune, rouge) ; récurrence $X_{n+1}=AX_n$, spectre de $A$, changement de base, expressions explicites de $v_n$, $j_n$, $r_n$ et limite quand $n\to+\infty$ ;
- **Exercice 2 (Q6–Q10)** : fonction impaire $2\pi$-périodique égale à $x(\pi-x)$ sur $[0,\pi]$ ; coefficients de Fourier, convergence de la série, calcul de $\sum_{k\ge0}(-1)^k/(2k+1)^3$, puis de $\sum 1/(2n+1)^6$ et de $\sum 1/n^6$ par Parseval ;
- **Problème (Q11–Q26)** : polynômes de Tchebychev — formules de trigonométrie, produit scalaire $\varphi(P,Q)=\int_{-1}^{1} P(t)Q(t)/\sqrt{1-t^2}\,dt$, base orthogonale $(T_n)_{n\in\mathbb N}$, projection orthogonale et minimisation d'une intégrale à paramètres.

## Exercice 1 — Drapeau de baignade

### Q1
#### Solution

a) Dans la définition de $J_n$, on lit « jaune » à la place d’« orange », conformément aux trois couleurs du modèle. Une seule couleur est possible chaque jour, donc $(V_n,J_n,R_n)$ forme un système complet d’événements. Par la formule des probabilités totales,

$$v_{n+1} = P(V_{n+1}\cap V_n)+P(V_{n+1}\cap J_n)+P(V_{n+1}\cap R_n).$$

Chaque terme est le produit de la probabilité de la couleur de départ par la probabilité de transition vers le vert. Si la couleur de départ a une probabilité nulle, comme le jaune et le rouge au jour $0$, l’intersection a une probabilité nulle sans qu’il soit nécessaire de conditionner. On obtient donc

$$v_{n+1} = \frac{1}{2}v_n + \frac{1}{4}j_n + \frac{1}{2}r_n$$

b) De même :

$$j_{n+1} = \frac{1}{4}v_n + \frac{1}{2}j_n$$

$$r_{n+1} = \frac{1}{4}v_n + \frac{1}{4}j_n + \frac{1}{2}r_n$$

(Un drapeau rouge ne peut pas devenir jaune le lendemain : le coefficient de $r_n$ dans $j_{n+1}$ est nul.)

c) Le drapeau est vert le jour numéro 0 :

$$X_0 = \begin{pmatrix} 1 \\ 0 \\ 0 \end{pmatrix}$$

et les relations de a) et b) s'écrivent matriciellement :

$$X_{n+1} = A X_n$$

$$A = \begin{pmatrix} \frac{1}{2} & \frac{1}{4} & \frac{1}{2} \\ \frac{1}{4} & \frac{1}{2} & 0 \\ \frac{1}{4} & \frac{1}{4} & \frac{1}{2} \end{pmatrix}$$

### Q2
#### Solution

a) Polynôme caractéristique :

En ajoutant les deux dernières lignes à la première dans $\lambda I-A$, on obtient une ligne dont les trois coefficients valent $\lambda-1$. On factorise puis on retranche la première colonne aux deux autres.

$$\begin{aligned}
\chi_A(\lambda) &= \det(\lambda I-A) \\
&= (\lambda-1)\begin{vmatrix}
1 & 0 & 0 \\
-\frac14 & \lambda-\frac14 & \frac14 \\
-\frac14 & 0 & \lambda-\frac14
\end{vmatrix} \\
&= (\lambda-1)\left(\lambda-\frac14\right)^2.
\end{aligned}$$

Valeurs propres : $\lambda_1 = 1$ (simple) et $\lambda_2 = \frac{1}{4}$ (double).

b) Sous-espaces propres. Pour $\lambda = 1$, $(A-I)X = 0$ équivaut à $x = 2y$ et $z = \frac{3}{2}y$ :

$$E_1 = \mathrm{vect}\left\{\begin{pmatrix} 4 \\ 2 \\ 3 \end{pmatrix}\right\}$$

Pour $\lambda = \frac{1}{4}$, $(A-\frac{1}{4}I)X = 0$ équivaut à $x + y = 0$ et $z = 0$ :

$$E_{1/4} = \mathrm{vect}\left\{\begin{pmatrix} 1 \\ -1 \\ 0 \end{pmatrix}\right\}$$

c) $\dim E_{1/4} = 1 < 2$ (multiplicité algébrique de $\frac{1}{4}$) : **$A$ n'est pas diagonalisable**.

### Q3
#### Solution

a) Les colonnes de $T$ donnent les images des vecteurs de $B'$ :

$$f(e_1') = e_1'$$

$$f(e_2') = \frac{1}{4}e_2'$$

$$f(e_3') = \frac{3}{4}e_2' + \frac{1}{4}e_3'$$

Les deux premières relations sont acquises car $e_1'\in E_1$ et $e_2'\in E_{1/4}$ (Q2b). La troisième équivaut à $(A-\frac{1}{4}I)e_3' = \frac{3}{4}e_2'$. Avec $e_3' = (a, 0, b)^T$ :

$$(A-\tfrac{1}{4}I)\begin{pmatrix} a \\ 0 \\ b \end{pmatrix} = \begin{pmatrix} \frac{a}{4}+\frac{b}{2} \\ \frac{a}{4} \\ \frac{a}{4}+\frac{b}{4} \end{pmatrix} = \begin{pmatrix} \frac{3}{4} \\ -\frac{3}{4} \\ 0 \end{pmatrix}$$

d'où $a = -3$ et $b = 3$. De plus $\det(e_1', e_2', e_3') = -27 \neq 0$, donc $B'$ est bien une base de $\mathbb R^3$.

$$\boxed{a = -3}$$

$$\boxed{b = 3}$$

b) La matrice de passage de $B$ à $B'$ a pour colonnes les coordonnées de $e_1'$, $e_2'$, $e_3'$ dans $B$ :

$$Q = \begin{pmatrix} 4 & 1 & -3 \\ 2 & -1 & 0 \\ 3 & 0 & 3 \end{pmatrix}$$

Pour calculer l’inverse, on résout $Q(u,v,w)^T=(x,y,z)^T$. La somme des trois lignes donne $9u=x+y+z$. Les deux dernières lignes donnent alors $v=2u-y$ et $w=z/3-u$. Ainsi,

$$Q^{-1} = \frac{1}{9}\begin{pmatrix} 1 & 1 & 1 \\ 2 & -7 & 2 \\ -1 & -1 & 2 \end{pmatrix}$$

c) On écrit $T = D + N$ avec

$$D = \begin{pmatrix} 1 & 0 & 0 \\ 0 & \frac{1}{4} & 0 \\ 0 & 0 & \frac{1}{4} \end{pmatrix}$$

$$N = \begin{pmatrix} 0 & 0 & 0 \\ 0 & 0 & \frac{3}{4} \\ 0 & 0 & 0 \end{pmatrix}$$

Le seul coefficient non nul de $N$ est en position $(2,3)$, et $D_{22}=D_{33}=\frac14$. Ainsi $DN=ND=\frac14 N$ et $N^2=0$. Par le binôme de Newton, pour $n\geq 1$,

$$T^n = D^n + n\,D^{n-1}N$$

$$T^n = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 4^{-n} & 3n\,4^{-n} \\ 0 & 0 & 4^{-n} \end{pmatrix}$$

(La formule vaut encore $I_3$ pour $n = 0$.)

d) $A = QTQ^{-1}$, donc $A^n = QT^nQ^{-1}$ et :

$$X_n = A^n X_0 = Q\,T^n\,Q^{-1}X_0$$

### Q4
#### Solution

$Q^{-1}X_0$ est la première colonne de $Q^{-1}$ :

$$Q^{-1}X_0 = \begin{pmatrix} \frac{1}{9} \\ \frac{2}{9} \\ -\frac{1}{9} \end{pmatrix}$$

puis

$$T^n Q^{-1}X_0 = \begin{pmatrix} \frac{1}{9} \\ \frac{2/9 - n/3}{4^n} \\ -\frac{1}{9\cdot 4^n} \end{pmatrix}$$

enfin $X_n = Q\,(T^nQ^{-1}X_0)$, ce qui donne :

$$\boxed{v_n = \frac{4}{9} + \frac{5-3n}{9\cdot 4^n}}$$

$$\boxed{j_n = \frac{2}{9} + \frac{3n-2}{9\cdot 4^n}}$$

$$\boxed{r_n = \frac{4^n-1}{3\cdot 4^n}}$$

(On vérifie que $v_n + j_n + r_n = 1$ et que $n=0$ redonne $(1,0,0)$.)

### Q5
#### Solution

Par croissance comparée, $\frac{5-3n}{4^n}\to 0$ et $\frac{3n-2}{4^n}\to 0$, donc :

$$\lim_{n\to+\infty} v_n = \frac{4}{9}$$

$$\lim_{n\to+\infty} j_n = \frac{2}{9}$$

$$\lim_{n\to+\infty} r_n = \frac{1}{3}$$

**Au bout d'un grand nombre de jours, le drapeau est le plus probablement vert** ($\frac{4}{9}\approx 0{,}44$, contre $\frac{1}{3}$ pour le rouge et $\frac{2}{9}$ pour le jaune).

## Exercice 2 — Série de Fourier de $x(\pi-x)$

### Q6
#### Solution

a) Sur $[0,\pi]$, $f(x) = x(\pi-x)$ : parabole concave, nulle en $0$ et $\pi$, de sommet $(\frac{\pi}{2}, \frac{\pi^2}{4})$.

Par imparité, sur $[-\pi,0]$ : $f(x) = x(\pi+x)$, avec un minimum en $(-\frac{\pi}{2}, -\frac{\pi^2}{4})$ ; par $2\pi$-périodicité, le motif se répète sur chaque intervalle de longueur $2\pi$.

Sur $[-3\pi, 3\pi]$ : zéros en $k\pi$ ($k=-3,\ldots,3$).
Les maxima valent $\frac{\pi^2}{4}$ en $\frac{\pi}{2}+2k\pi$ et les minima valent $-\frac{\pi^2}{4}$ en $-\frac{\pi}{2}+2k\pi$ pour $k\in\{-1,0,1\}$.

Aux raccords en $0$ et en $\pi$, les dérivées à gauche et à droite coïncident et valent respectivement $\pi$ et $-\pi$.

Par périodicité, $f$ est donc de classe $C^1$ sur $\mathbb R$ et $C^2$ par morceaux.

```text
                                       ↑ f(x)
  π²/4                ╭─●─╮            │  ╭─●─╮               ╭─●─╮
                     ╱     ╲           │ ╱     ╲             ╱     ╲
                    ╱       ╲          │╱       ╲           ╱       ╲
     0   ●─────────●─────────●─────────●─────────●─────────●─────────●──→ x
          ╲       ╱           ╲       ╱│          ╲       ╱
           ╲     ╱             ╲     ╱ │           ╲     ╱
 −π²/4      ╰─●─╯               ╰─●─╯  │            ╰─●─╯
        −3π       −2π       −π         0         π        2π        3π
```

b)

$$\begin{aligned}
\int_0^\pi t^2(\pi-t)^2\,dt &= \int_0^\pi (\pi^2 t^2 - 2\pi t^3 + t^4)\,dt \\
&= \frac{\pi^5}{3} - \frac{\pi^5}{2} + \frac{\pi^5}{5} \\
&= \frac{\pi^5}{30}
\end{aligned}$$

$$\boxed{\alpha = \frac{1}{30}}$$

c) Pour $n\in\mathbb N^*$, on pose $I_n = \int_0^\pi t(\pi-t)\sin(nt)\,dt$. Le produit $t(\pi-t)$ s’annule aux bornes lors de la première intégration par parties, puis $\sin(nt)$ s’y annule lors de la seconde. On obtient successivement

$$I_n = \frac{1}{n}\int_0^\pi (\pi-2t)\cos(nt)\,dt$$

$$\int_0^\pi (\pi-2t)\cos(nt)\,dt = \frac{2}{n}\int_0^\pi\sin(nt)\,dt = \frac{2}{n^2}\bigl(1-\cos(n\pi)\bigr)$$

$$\boxed{I_n = \frac{2\,(1-(-1)^n)}{n^3}}$$

Pour tout entier $n\geq 1$, l’intégrale est donc nulle si $n$ est pair et vaut $\frac{4}{n^3}$ si $n$ est impair.

### Q7
#### Solution

$f$ est impaire, donc $a_n = 0$ pour tout $n \geq 0$. Pour $n \geq 1$, avec Q6c :

$$b_n = \frac{2}{\pi}\int_0^\pi f(t)\sin(nt)\,dt = \frac{4\,(1-(-1)^n)}{\pi n^3}$$

Ainsi $b_n=0$ pour $n$ pair, et $b_{2k+1} = \frac{8}{\pi(2k+1)^3}$ pour $k\geq 0$. La série de Fourier de $f$ s’écrit

$$\boxed{\frac{8}{\pi}\sum_{k=0}^{+\infty} \frac{\sin((2k+1)x)}{(2k+1)^3}}$$

### Q8
#### Solution

La fonction $f$ est $2\pi$-périodique, continue et de classe $C^1$ par morceaux d’après Q6a. Par le théorème de Dirichlet, la série de Fourier converge en tout point $x$ vers $\frac{f(x^+)+f(x^-)}{2}=f(x)$.

De plus, pour tout $x\in\mathbb R$ et tout $n\geq 1$,

$$|b_n\sin(nx)|\leq \frac{8}{\pi n^3}.$$

La série de Riemann d’exposant $3$ converge. La série de Fourier **converge donc absolument en tout point et sa somme est $f$**.

### Q9
#### Solution

En $x = \frac{\pi}{2}$ : $f(\frac{\pi}{2}) = \frac{\pi}{2}\cdot\frac{\pi}{2} = \frac{\pi^2}{4}$ et $\sin\bigl((2k+1)\frac{\pi}{2}\bigr) = (-1)^k$ :

$$\begin{aligned}
\frac{\pi^2}{4} &= \frac{8}{\pi}\sum_{k=0}^{+\infty}\frac{(-1)^k}{(2k+1)^3} \\
&= \frac{8}{\pi}R
\end{aligned}$$

$$\boxed{R = \frac{\pi^3}{32}}$$

### Q10
#### Solution

a) **Théorème de Parseval.** Soit $f$ une fonction réelle, périodique de période $T>0$ et continue par morceaux. On note $a_0$ sa valeur moyenne sur une période et $a_n,b_n$ ses coefficients de Fourier pour $n\geq 1$.

Les séries $\sum_{n\geq 1} a_n^2$ et $\sum_{n\geq 1} b_n^2$ convergent et, pour tout $c\in\mathbb R$,

$$\frac{1}{T}\int_c^{c+T} f(x)^2\,dx = a_0^2 + \frac{1}{2}\sum_{n=1}^{+\infty} (a_n^2 + b_n^2).$$

b) Ici $a_0=0$ et tous les $a_n$ sont nuls par imparité. D’après Q6b,

$$\int_{-\pi}^{\pi} f(x)^2\,dx = 2\int_0^\pi x^2(\pi-x)^2\,dx = \frac{\pi^5}{15}.$$

On applique Parseval sur $[-\pi,\pi]$ et on multiplie l’égalité par $2$. En utilisant Q7, on obtient

$$\begin{aligned}
\frac{\pi^4}{15} &= \sum_{n=1}^{+\infty} b_n^2 \\
&= \frac{64}{\pi^2}\sum_{n=0}^{+\infty}\frac{1}{(2n+1)^6}
\end{aligned}$$

$$\boxed{S = \frac{\pi^6}{960}}$$

**Coquille de l’énoncé.** La valeur $\pi^2/960$ imprimée en Q10b est inférieure à $1$, alors que le premier terme de $S$ vaut déjà $1$ et que les suivants sont strictement positifs. On retient donc $\pi^6/960$ pour la suite.

c) En séparant termes d'indice pair et impair :

$$\begin{aligned}
T &= \sum_{n=1}^{+\infty}\frac{1}{n^6} \\
&= \sum_{k=1}^{+\infty}\frac{1}{(2k)^6} + \sum_{k=0}^{+\infty}\frac{1}{(2k+1)^6} \\
&= \frac{1}{64}T + S
\end{aligned}$$

$$T = \frac{64}{63}S$$

$$\boxed{T = \frac{\pi^6}{945}}$$

## Problème — Partie A : Questions préliminaires

### Q11
#### Solution

a) Tableau de variation de $\arccos$ sur $[-1,1]$ :

$$\begin{array}{c|ccccccccc}
x & -1 && -\frac12 && 0 && \frac12 && 1 \\ \hline
\arccos x & \pi & \searrow & \frac{2\pi}{3} & \searrow & \frac{\pi}{2} & \searrow & \frac{\pi}{3} & \searrow & 0
\end{array}$$

On a aussi $\arccos(\sqrt{2}/2)=\pi/4$ et $\arccos(\sqrt{3}/2)=\pi/6$. Les valeurs opposées des abscisses se traitent par $\arccos(-x)=\pi-\arccos x$.

$\arccos'(x) = -\frac{1}{\sqrt{1-x^2}} < 0$ sur $]-1,1[$ : $\arccos$ est strictement décroissante de $\pi$ à $0$, avec des tangentes verticales aux deux extrémités.

Le graphe de $\cos$ sur $[0,\pi]$ relie $(0,1)$ à $(\pi,-1)$ avec des tangentes horizontales en $0$ et $\pi$.

Celui de $\arccos$ sur $[-1,1]$ est son symétrique par rapport à la droite $y=x$, avec des tangentes verticales en $(-1,\pi)$ et $(1,0)$.

Dans ce repère orthonormal, les petits points tracent le cosinus et les gros points la fonction $\arccos$. Les doubles traits indiquent les tangentes aux extrémités.

```text
    ║             ↑ y
    ║             │
    ║             │
    ●          π  ┤
    ║             │
    ║•            │
     •            │
      •  arccos   │
       •          │
         •        │
          •       │
            •     │
              •   │
                • │
             π/2  ●
                  │ •
                  │   •
                  │     •
         1  ══════●═══··  •
                  │     ···•
                  │         ×··
                  │           •··
                  │            • ··
                  │            •║  ··
                  │             ║    ·· π/2
────┬─────────────┼─────────────●───────●─────────────────────┬─────→ x
   −1          0  │           1 ║         ··                  π
                  │             ║           ··
                  │             ║             ··
                  │                             ··     y = cos x
                  │                               ···
                  │                                  ····
              −1  ┤                                      ··═══●══════
                  │
                  │
```

b) $\cos 2x = 2\cos^2 x - 1$.

c) Par les formules du cours : $\cos(a+b) = \cos a\cos b - \sin a\sin b$ et $\cos(a-b) = \cos a\cos b + \sin a\sin b$ ; en additionnant :

$$\cos a\cos b = \frac{1}{2}\bigl(\cos(a+b) + \cos(a-b)\bigr)$$

d) $\cos 3x = \cos(2x+x) = \cos 2x\cos x - \sin 2x\sin x$, avec $\cos 2x = 2\cos^2 x - 1$ et $\sin 2x = 2\sin x\cos x$ :

$$\begin{aligned}
\cos 3x &= (2\cos^2 x - 1)\cos x - 2\sin^2 x\cos x \\
&= 2\cos^3 x - \cos x - 2(1-\cos^2 x)\cos x \\
&= 4\cos^3 x - 3\cos x
\end{aligned}$$

## Problème — Partie B : Un produit scalaire

### Q12
#### Solution

a) $1-t^2 = (1-t)(1+t)$, avec $1+t \to 2$ et $t^k \to 1$ quand $t\to 1^-$ :

$$\frac{t^k}{\sqrt{1-t^2}} = \frac{t^k}{\sqrt{1-t}\,\sqrt{1+t}} \underset{t\to 1^-}{\sim} \frac{1}{\sqrt{2}\,\sqrt{1-t}}$$

Le changement de variable $u=1-t$ donne $\int_0^1 \frac{dt}{\sqrt{1-t}}=\int_0^1 u^{-1/2}\,du=2$. Par comparaison de fonctions positives au voisinage de $1$, l’intégrale $\int_0^1 \frac{t^k}{\sqrt{1-t^2}}\,dt$ converge.

b) Quand $t\to -1^+$, on a $\frac{|t^k|}{\sqrt{1-t^2}} \sim \frac{1}{\sqrt{2}\,\sqrt{1+t}}$. Avec $u=1+t$, on obtient $\int_{-1}^0\frac{dt}{\sqrt{1+t}}=\int_0^1 u^{-1/2}\,du=2$.

Par comparaison en $-1$ et d’après a) en $1$, l’intégrande étant continue sur $]-1,1[$,

$$\int_{-1}^{1} \frac{t^k}{\sqrt{1-t^2}}\,dt \text{ converge absolument.}$$

### Q13
#### Solution

Par linéarité de l'intégrale, $\varphi$ est bilinéaire ; elle est symétrique car $P(t)Q(t) = Q(t)P(t)$ ; et $\varphi(P,P) = \int_{-1}^{1}\frac{P(t)^2}{\sqrt{1-t^2}}\,dt \geq 0$.

Si $\varphi(P,P) = 0$ : la fonction $t \mapsto \frac{P(t)^2}{\sqrt{1-t^2}}$ est continue et positive sur $]-1,1[$ avec une intégrale nulle, donc elle est nulle sur $]-1,1[$ ; le polynôme $P$ admet une infinité de racines, donc $P = 0$.

**$\varphi$ définit un produit scalaire sur $\mathbb R[X]$**.

## Problème — Partie C : Une famille de fonctions

### Q14
#### Solution

$$f_0(x) = \cos(0) = 1$$

$$f_1(x) = \cos(\arccos x) = x$$

$$f_2(x) = \cos(2\arccos x) = 2x^2 - 1$$

$$f_3(x) = \cos(3\arccos x) = 4x^3 - 3x$$

### Q15
#### Solution

Avec $a = \arccos x$ (donc $\cos a = x$) et Q11c appliquée à $na$ et $a$ :

$$f_{n+1}(x) + f_{n-1}(x) = \cos((n+1)a) + \cos((n-1)a) = 2\cos(na)\cos a$$

$$\boxed{f_{n+1}(x) + f_{n-1}(x) = 2x\,f_n(x)}$$

### Q16
#### Solution

Initialisation : $\deg T_0 = 0$, $\deg T_1 = 1$ avec coefficient dominant $1 = 2^0$.

Hérédité : si $\deg T_{n+1} = n+1$ avec coefficient dominant $2^n$ et $\deg T_n = n$, alors
$2X T_{n+1}$ est de degré $n+2$ et de coefficient dominant $2^{n+1}$, tandis que $\deg T_n = n < n+2$.
Donc $\deg T_{n+2} = n+2$ et son coefficient dominant vaut $2^{n+1}$. Conclusion :

$$\boxed{\begin{aligned}
\deg T_n &= n,\\
\text{coefficient dominant de } T_n &= 2^{n-1}
\end{aligned}\quad (n\geq 1)}$$

### Q17
#### Solution

La famille $(T_0, T_1, \ldots, T_n)$ est constituée de $n+1$ polynômes de degrés échelonnés $0, 1, \ldots, n$ : elle est libre. Comme $\dim \mathbb R_n[X] = n+1$, **c'est une base de $\mathbb R_n[X]$**.

### Q18
#### Solution

On a $T_0(x) = 1 = f_0(x)$ et $T_1(x) = x = f_1(x)$ pour $x\in[-1,1]$. Si $T_k(x) = f_k(x)$ pour tout $k \leq n+1$, alors (Q15) :

$$\begin{aligned}
f_{n+2}(x) &= 2x f_{n+1}(x) - f_n(x) \\
&= 2x\,T_{n+1}(x) - T_n(x) \\
&= T_{n+2}(x)
\end{aligned}$$

Par récurrence double :

$$\begin{aligned}
\forall n\in\mathbb N,\ \forall x\in[-1,1],\quad T_n(x) &= f_n(x) \\
&= \cos(n\arccos x)
\end{aligned}$$

## Problème — Partie D : Une base orthogonale

### Q19
#### Solution

a) Si $p \neq q$, par Q11c :

$$I_{p,q} = \frac{1}{2}\int_0^\pi \bigl(\cos((p+q)\theta) + \cos((p-q)\theta)\bigr)\,d\theta$$

Ici $p+q \geq 1$ et $p-q \in \mathbb Z^*$, et $\int_0^\pi \cos(k\theta)\,d\theta = 0$ pour tout entier $k \neq 0$. Donc :

$$\boxed{I_{p,q} = 0 \quad (p \neq q)}$$

b) Si $p = q = 0$ : $I_{0,0} = \int_0^\pi d\theta = \pi$. Si $p = q \geq 1$, avec $\cos^2(p\theta) = \frac{1+\cos(2p\theta)}{2}$ :

$$\boxed{I_{p,p}=\begin{cases}
\pi & \text{si }p=0,\\
\frac{\pi}{2} & \text{si }p\geq 1.
\end{cases}}$$

### Q20
#### Solution

On pose $t=\cos\theta$. Le cosinus est de classe $C^1$ et strictement décroissant de $]0,\pi[$ sur $]-1,1[$.
Comme $\sin\theta>0$ pour $\theta\in ]0,\pi[$, $\sqrt{1-t^2}=\sin\theta$.

Le signe de $dt=-\sin\theta\,d\theta$ est compensé par l’inversion des bornes. D’après Q18, $T_p(\cos\theta)=\cos(p\theta)$, d’où

$$\begin{aligned}
\langle T_p \mid T_q\rangle
&= \int_{-1}^{1}\frac{T_p(t)T_q(t)}{\sqrt{1-t^2}}\,dt \\
&= \int_0^\pi \cos(p\theta)\cos(q\theta)\,d\theta \\
&= I_{p,q}.
\end{aligned}$$

Par Q17 et Q19, $(T_0,\ldots,T_n)$ est une **base orthogonale** de $\mathbb R_n[X]$, avec $\|T_0\|^2 = \pi$ et $\|T_n\|^2 = \frac{\pi}{2}$ pour $n \geq 1$. **Elle n'est pas orthonormale** (ces normes ne valent pas 1).

### Q21
#### Solution

Soit $P \in \mathbb R_{n-1}[X]$. D'après Q17, $(T_0,\ldots,T_{n-1})$ est une base de $\mathbb R_{n-1}[X]$, donc $P = \sum_{k=0}^{n-1}\lambda_k T_k$, et par orthogonalité (Q20) :

$$\begin{aligned}
\langle T_n \mid P\rangle &= \sum_{k=0}^{n-1}\lambda_k \langle T_n \mid T_k\rangle \\
&= 0
\end{aligned}$$

**$T_n$ est orthogonal à $\mathbb R_{n-1}[X]$** pour tout $n \geq 1$.

### Q22
#### Solution

Dans la base orthogonale de Q20, la formule de décomposition du cours appliquée à $X^n$ donne

$$X^n = \sum_{k=0}^{n} \frac{\langle X^n \mid T_k\rangle}{\|T_k\|^2}\,T_k$$

Pour $n\geq 1$, les termes dominants de $T_n$ et $2^{n-1}X^n$ coïncident d’après Q16. Ainsi $T_n - 2^{n-1}X^n \in \mathbb R_{n-1}[X]$ et Q21 donne

$$\langle T_n - 2^{n-1}X^n \mid T_n\rangle = 0$$

$$\langle X^n \mid T_n\rangle = \frac{\|T_n\|^2}{2^{n-1}} = \frac{\pi/2}{2^{n-1}}$$

$$\boxed{\langle X^n \mid T_n\rangle = \frac{\pi}{2^n}}$$

## Problème — Partie E : Minimiser une intégrale à paramètres

### Q23
#### Solution

Lorsque $(a_0,a_1)$ parcourt $\mathbb R^2$, le polynôme $a_0 + a_1 X$ décrit $\mathbb R_1[X]$. Par définition de la norme,

$$\int_{-1}^{1}\frac{(t^2-(a_0+a_1 t))^2}{\sqrt{1-t^2}}\,dt = \|X^2 - (a_0+a_1 X)\|^2$$

D’après le théorème de projection orthogonale, l’infimum est atteint pour le polynôme $p(X^2)$ de $\mathbb R_1[X]$. Ainsi,

$$\boxed{I = \|X^2 - p(X^2)\|^2}$$

### Q24
#### Solution

D'après Q20, on normalise la base orthogonale $(T_0, T_1) = (1, X)$ de $\mathbb R_1[X]$ : $\|T_0\|^2 = \pi$ et $\|T_1\|^2 = \frac{\pi}{2}$. Une base orthonormale de $\mathbb R_1[X]$ est :

$$e_0 = \frac{1}{\sqrt{\pi}}$$

$$e_1 = \sqrt{\frac{2}{\pi}}\,X$$

### Q25
#### Solution

$$p(X^2) = \langle X^2 \mid e_0\rangle e_0 + \langle X^2 \mid e_1\rangle e_1$$

$$\begin{aligned}
\langle X^2 \mid 1\rangle &= \int_{-1}^{1}\frac{t^2}{\sqrt{1-t^2}}\,dt \\
&= \int_0^\pi \cos^2\theta\,d\theta \\
&= \frac{\pi}{2}
\end{aligned}$$

$$\begin{aligned}
\langle X^2 \mid X\rangle &= \int_{-1}^{1}\frac{t^3}{\sqrt{1-t^2}}\,dt \\
&= 0 \quad \text{(intégrande impaire)}
\end{aligned}$$

$$p(X^2) = \frac{\pi/2}{\pi}\,T_0 + 0\,T_1$$

$$\boxed{p(X^2) = \frac{1}{2}}$$

### Q26
#### Solution

$$I = \|X^2 - \tfrac{1}{2}\|^2 = \int_{-1}^{1}\frac{(t^2-\frac{1}{2})^2}{\sqrt{1-t^2}}\,dt$$

Avec $t = \cos\theta$ : $t^2 - \frac{1}{2} = \frac{\cos 2\theta}{2}$, donc

$$I = \int_0^\pi \frac{\cos^2(2\theta)}{4}\,d\theta = \frac{1}{4}\cdot\frac{\pi}{2}$$

$$\boxed{I = \frac{\pi}{8}}$$

## Bilan

- **Exercice 1** — Les probabilités totales donnent $X_{n+1}=AX_n$. Le spectre est $\{1,\frac14\}$ et $A$ n’est pas diagonalisable.
  Dans la base de Q3, $T=D+N$ avec $N^2=0$ et $DN=ND$, ce qui permet de calculer $T^n$ par le binôme de Newton.
  On obtient $v_n = \frac{4}{9}+\frac{5-3n}{9\cdot4^n}$, $j_n = \frac{2}{9}+\frac{3n-2}{9\cdot4^n}$ et $r_n = \frac{4^n-1}{3\cdot4^n}$. Le vecteur limite $\frac19(4,2,3)^T$ donne le **vert** comme couleur la plus probable à long terme.
- **Exercice 2** : fonction impaire $2\pi$-périodique égale à $x(\pi-x)$ sur $[0,\pi]$ ;
  deux IPP donnent $\int_0^\pi t(\pi-t)\sin(nt)\,dt = \frac{2(1-(-1)^n)}{n^3}$, d'où $b_n = \frac{4(1-(-1)^n)}{\pi n^3}$ et la série $\frac{8}{\pi}\sum\frac{\sin((2k+1)x)}{(2k+1)^3}$, absolument convergente en tout point et de somme $f$ par le théorème de Dirichlet ;
  en $x=\frac{\pi}{2}$ : $\sum\frac{(-1)^k}{(2k+1)^3} = \frac{\pi^3}{32}$ ; Parseval : $\sum\frac{1}{(2n+1)^6} = \frac{\pi^6}{960}$ puis $\sum\frac{1}{n^6} = \frac{\pi^6}{945}$.
- **Problème** : polynômes de Tchebychev $T_n(\cos\theta)=\cos(n\theta)$, relation $T_{n+2}=2XT_{n+1}-T_n$, $\deg T_n = n$, coefficient dominant $2^{n-1}$ pour $n\geq 1$ ;
  le poids $\frac{1}{\sqrt{1-t^2}}$ définit un produit scalaire ;
  le changement de variable $t=\cos\theta$ rend la famille $(T_n)$ orthogonale, avec $\|T_0\|^2=\pi$ et $\|T_n\|^2=\frac{\pi}{2}$ pour $n\geq 1$ ; $\langle X^n\mid T_n\rangle = \frac{\pi}{2^n}$ ;
  projection de $X^2$ sur $\mathbb R_1[X]$ : $p(X^2)=\frac{1}{2}$ ; minimum cherché $I = \frac{\pi}{8}$.

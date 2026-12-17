# CCINP TPC — Maths 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/2457cd24287490b58b1e3f08c960c8fdfab5853d#diff-d812c2c8ef912e0d4cba55e8e347b949bb8446f6c7ea1f0c15d25c5225575268) |

## Présentation du sujet

Épreuve spécifique de Mathématiques du concours CCINP, filière TPC, session 2024 (TPC1M, durée 4 h, calculatrices autorisées). Le sujet comporte **deux exercices et un problème indépendants**, soit **26 questions** :

- **Exercice 1 (Q1–Q5)** : modélisation de la couleur quotidienne d'un drapeau de baignade (vert V, jaune J, rouge R). On établit la récurrence $X_{n+1}=AX_n$, on détermine le spectre de $A$, on cherche la base qui donne la matrice triangulaire $T$ du sujet, on calcule $T^n$ par le binôme de Newton,
  puis les expressions explicites de $v_n$, $j_n$, $r_n$ et leur limite. Notions mobilisées : probabilités totales, valeurs propres, réduction, croissance comparée.
- **Exercice 2 (Q6–Q10)** : fonction impaire $2\pi$-périodique égale à $x(\pi-x)$ sur $[0,\pi]$. On calcule ses coefficients de Fourier (deux intégrations par parties), on discute la convergence (Dirichlet et convergence absolue), puis on évalue la série en $x=\frac{\pi}{2}$ et on applique Parseval pour calculer $\sum 1/(2n+1)^6$ et $\sum 1/n^6$. Notions mobilisées : séries de Fourier, théorèmes de convergence, Parseval.
- **Problème (Q11–Q26)** : les polynômes de Tchebychev. Partie A : trigonométrie (formules de linéarisation). Partie B : le poids $\frac{1}{\sqrt{1-t^2}}$ définit un produit scalaire sur $\mathbb R[X]$. Partie C : $f_n(x)=\cos(n\arccos x)$ et la récurrence $T_{n+2}=2XT_{n+1}-T_n$. Partie D : orthogonalité via le changement de variable $t=\cos\theta$. Partie E : minimisation d'une intégrale à paramètres par projection orthogonale. Notions mobilisées : produit scalaire, changement de variable, bases orthogonales, projection.

**Difficulté et gestion du temps** : 4 h pour 26 questions, soit environ 9 minutes par question en moyenne. Les questions rapides et sûres sont Q1–Q2, Q6b–Q6c, Q9, Q10, Q14–Q15, Q19, Q24–Q26 ; ne pas les manquer. Les questions plus longues sont Q3 (changement de base), Q4 (calcul matriciel) et Q22. Le problème est très guidé : les questions préliminaires servent exactement aux suivantes.

## Exercice 1 — Drapeau de baignade

**Rappel de cours.** Les probabilités totales permettent de calculer la probabilité d’une couleur au jour suivant en distinguant les cas possibles au jour courant. Avec des vecteurs colonnes, la colonne $j$ de la matrice de transition indique les probabilités de chaque couleur d’arrivée à partir de la couleur $j$.

### Q1
> [!INDICATION]
> Distinguer les cas selon la couleur du drapeau au jour $n$, puis appliquer la formule des probabilités totales.

> [!INDICATION]
> Pour chaque couleur d’arrivée, suivre les flèches qui y aboutissent sur le graphe. Vérifier que les probabilités des flèches issues d’une même couleur ont pour somme $1$.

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

> [!METHODE]
> Quand $X_n$ est un vecteur colonne, la colonne $j$ de la matrice de transition rassemble les probabilités de passage depuis l’état $j$. La somme des coefficients de chaque colonne vaut $1$.

### Q2
> [!INDICATION]
> Calculer le polynôme caractéristique $\det(\lambda I - A)$. Pour faire apparaître un facteur commun, utiliser la somme des lignes de $\lambda I-A$.

> [!INDICATION]
> Pour les sous-espaces propres, résoudre $(A-\lambda I)X = 0$ ; vérifier les dimensions pour conclure sur la diagonalisabilité.

#### Solution

a)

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

b) Pour $\lambda = 1$, $(A-I)X = 0$ équivaut à $x = 2y$ et $z = \frac{3}{2}y$ :

$$E_1 = \mathrm{vect}\left\{\begin{pmatrix} 4 \\ 2 \\ 3 \end{pmatrix}\right\}$$

Pour $\lambda = \frac{1}{4}$, $(A-\frac{1}{4}I)X = 0$ équivaut à $x + y = 0$ et $z = 0$ :

$$E_{1/4} = \mathrm{vect}\left\{\begin{pmatrix} 1 \\ -1 \\ 0 \end{pmatrix}\right\}$$

c) $\dim E_{1/4} = 1 < 2$ (multiplicité algébrique de $\frac{1}{4}$) : **$A$ n'est pas diagonalisable**.

> [!PIEGE]
> Ne pas confondre multiplicité algébrique (racine double de $\chi_A$) et dimension du sous-espace propre : c'est leur comparaison qui décide de la diagonalisabilité.

### Q3
> [!INDICATION]
> La colonne $k$ de la matrice de $f$ dans $B'$ est le vecteur des coordonnées de $f(e_k')$ dans $B'$ : lire $T$ colonne par colonne.
> Remarquer que $e_1'$ et $e_2'$ sont des vecteurs propres (Q2).

> [!INDICATION]
> La troisième colonne de $T$ impose $(A-\frac{1}{4}I)e_3' = \frac{3}{4}e_2'$ ; poser $e_3' = (a,0,b)$ et résoudre ce système linéaire, puis vérifier que $B'$ est une base (déterminant non nul).

#### Solution

a) Les colonnes de $T$ donnent :

$$f(e_1') = e_1'$$

$$f(e_2') = \frac{1}{4}e_2'$$

$$f(e_3') = \frac{3}{4}e_2' + \frac{1}{4}e_3'$$

Les deux premières relations sont acquises car $e_1'\in E_1$ et $e_2'\in E_{1/4}$. La troisième équivaut à $(A-\frac{1}{4}I)e_3' = \frac{3}{4}e_2'$. Avec $e_3' = (a, 0, b)^T$ :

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

> [!METHODE]
> Dans le binôme de Newton, la commutation de $D$ et $N$ permet de regrouper les produits. Comme $N^2=0$, tous les termes contenant au moins deux facteurs $N$ s’annulent.
> Il reste $D^n$ et, pour $n\geq 1$, les $n$ termes égaux à $D^{n-1}N$.

### Q4
> [!INDICATION]
> Calculer d'abord $Q^{-1}X_0$ (c'est la première colonne de $Q^{-1}$ car $X_0 = (1,0,0)^T$), puis appliquer $T^n$ (Q3c), puis remultiplier par $Q$.

#### Solution

$$Q^{-1}X_0 = \begin{pmatrix} \frac{1}{9} \\ \frac{2}{9} \\ -\frac{1}{9} \end{pmatrix}$$

$$T^n Q^{-1}X_0 = \begin{pmatrix} \frac{1}{9} \\ \frac{2/9 - n/3}{4^n} \\ -\frac{1}{9\cdot 4^n} \end{pmatrix}$$

enfin $X_n = Q\,(T^nQ^{-1}X_0)$ :

$$\boxed{v_n = \frac{4}{9} + \frac{5-3n}{9\cdot 4^n}}$$

$$\boxed{j_n = \frac{2}{9} + \frac{3n-2}{9\cdot 4^n}}$$

$$\boxed{r_n = \frac{4^n-1}{3\cdot 4^n}}$$

> [!PIEGE]
> Ne pas oublier que $A^n = QT^nQ^{-1}$ et non $Q^{-1}T^nQ$ : l'ordre des facteurs compte. On vérifie que $v_n+j_n+r_n = 1$ et que $n=0$ redonne $(1,0,0)$.

### Q5
> [!INDICATION]
> Passer à la limite dans les formules de Q4 : comparer la croissance de $4^n$ et de $n$ (croissance comparée).

#### Solution

$\frac{5-3n}{4^n}\to 0$ et $\frac{3n-2}{4^n}\to 0$, donc :

$$\lim_{n\to+\infty} v_n = \frac{4}{9}$$

$$\lim_{n\to+\infty} j_n = \frac{2}{9}$$

$$\lim_{n\to+\infty} r_n = \frac{1}{3}$$

**Au bout d'un grand nombre de jours, le drapeau est le plus probablement vert** ($\frac{4}{9}\approx 0{,}44$, contre $\frac{1}{3}$ pour le rouge et $\frac{2}{9}$ pour le jaune).

> [!METHODE]
> Si $X_n$ converge vers un vecteur colonne $L$, le passage à la limite dans $X_{n+1}=AX_n$ donne $AL=L$. Ici $L=\frac19(4,2,3)^T$, ce qui concorde avec le calcul de $E_1$ en Q2.

#### Compléments de cours — Exercice 1 (récurrence matricielle et changement de base)

**Matrice de transition.** Le vecteur $X_n$ contient les probabilités des couleurs au jour $n$. La somme de ses composantes reste égale à $1$ car chaque colonne de $A$ a pour somme $1$.

**Changement de base.** La matrice de passage $Q$ a pour colonnes les vecteurs de la nouvelle base exprimés dans l’ancienne. Ici, la matrice triangulaire $T=Q^{-1}AQ$ donnée en Q3 permet le calcul des puissances même si $A$ n’est pas diagonalisable.

**Comportement asymptotique.** En Q3c, les termes $4^{-n}$ et $3n\,4^{-n}$ tendent vers zéro. Dans $A^n=QT^nQ^{-1}$, il ne reste à la limite que le produit de la première colonne de $Q$ par la première ligne de $Q^{-1}$. Toutes les colonnes de la matrice limite sont donc égales à $\frac19(4,2,3)^T$.

## Exercice 2 — Série de Fourier de $x(\pi-x)$

**Rappel de cours.** Pour une fonction réelle $2\pi$-périodique et continue par morceaux, le coefficient constant est la moyenne $a_0=\frac{1}{2\pi}\int_{-\pi}^{\pi}f(t)\,dt$. Pour $n\geq 1$, les autres coefficients sont

$$\begin{aligned}
a_n &= \frac{1}{\pi}\int_{-\pi}^{\pi}f(t)\cos(nt)\,dt,\\
b_n &= \frac{1}{\pi}\int_{-\pi}^{\pi}f(t)\sin(nt)\,dt.
\end{aligned}$$

Le théorème de Dirichlet permet d’identifier la somme de la série. Celui de Parseval relie la moyenne de $f^2$ aux carrés des coefficients.

### Q6
> [!INDICATION]
> a) Exploiter l'imparité et la $2\pi$-périodicité : il suffit de tracer la parabole sur $[0,\pi]$ et de compléter par symétrie centrale puis par périodicité ; repérer zéros, sommets, tangentes.

> [!INDICATION]
> b) Développer $t^2(\pi-t)^2$ et intégrer terme à terme (puissances de $\pi$).

> [!INDICATION]
> c) Intégrer deux fois par parties en dérivant le polynôme. Examiner aux bornes le facteur polynomial lors de la première intégration et le facteur trigonométrique lors de la seconde.

#### Solution

a) Sur $[0,\pi]$, $f(x) = x(\pi-x)$ : parabole concave, nulle en $0$ et $\pi$, de sommet $(\frac{\pi}{2}, \frac{\pi^2}{4})$.

Par imparité, sur $[-\pi,0]$ : $f(x) = x(\pi+x)$, minimum en $(-\frac{\pi}{2}, -\frac{\pi^2}{4})$ ; par $2\pi$-périodicité, le motif se répète.

Sur $[-3\pi, 3\pi]$ : zéros en $k\pi$.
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

c) Pour $n\in\mathbb N^*$, on pose $I_n = \int_0^\pi t(\pi-t)\sin(nt)\,dt$. Comme $t(\pi-t)$ s’annule aux deux bornes, une première intégration par parties donne

$$I_n = \frac{1}{n}\int_0^\pi (\pi-2t)\cos(nt)\,dt$$

Une seconde intégration par parties, avec $\sin(0)=\sin(n\pi)=0$, donne

$$\int_0^\pi (\pi-2t)\cos(nt)\,dt = \frac{2}{n}\int_0^\pi\sin(nt)\,dt = \frac{2}{n^2}\bigl(1-\cos(n\pi)\bigr)$$

$$\boxed{I_n = \frac{2\,(1-(-1)^n)}{n^3}}$$

Pour tout entier $n\geq 1$, l’intégrale est donc nulle si $n$ est pair et vaut $\frac{4}{n^3}$ si $n$ est impair.

> [!PIEGE]
> Ne pas oublier le facteur $\frac{2}{\pi}$ quand on passe de l'intégrale au coefficient de Fourier $b_n$ (Q7).

### Q7
> [!INDICATION]
> Étudier la parité des intégrandes qui définissent les coefficients de Fourier, puis utiliser Q6c en distinguant les indices pairs et impairs.

#### Solution

Par imparité de $f$, la moyenne $a_0$ est nulle et chaque produit $f(t)\cos(nt)$ est impair, donc $a_n=0$. Le produit $f(t)\sin(nt)$ est pair. Ainsi, pour $n\geq 1$, d’après Q6c,

$$b_n = \frac{2}{\pi}I_n = \frac{4(1-(-1)^n)}{\pi n^3}.$$

Ainsi $b_n=0$ pour $n$ pair, et $b_{2k+1} = \frac{8}{\pi(2k+1)^3}$ pour $k\geq 0$. La série de Fourier de $f$ s’écrit

$$\boxed{\frac{8}{\pi}\sum_{k=0}^{+\infty} \frac{\sin((2k+1)x)}{(2k+1)^3}}$$

### Q8
> [!INDICATION]
> Vérifier les hypothèses du théorème de Dirichlet. Pour la convergence absolue, majorer $|b_n\sin(nx)|$ par le terme général d’une série de Riemann.

#### Solution

La fonction $f$ est $2\pi$-périodique, continue et de classe $C^1$ par morceaux d’après Q6a. Par le théorème de Dirichlet, la série de Fourier converge en tout point $x$ vers $\frac{f(x^+)+f(x^-)}{2}=f(x)$.

De plus, pour tout $x\in\mathbb R$ et tout $n\geq 1$,

$$|b_n\sin(nx)|\leq \frac{8}{\pi n^3}.$$

La série de Riemann d’exposant $3$ converge. La série de Fourier **converge donc absolument en tout point et sa somme est $f$**.

> [!METHODE]
> La comparaison à une série numérique établit la convergence absolue. Pour identifier la somme en chaque point, il faut aussi utiliser la régularité de $f$ dans le théorème de Dirichlet.

### Q9
> [!INDICATION]
> Évaluer en $x=\pi/2$ l’égalité obtenue en Q8. Quelle suite obtient-on en prenant le sinus des multiples impairs de $\pi/2$ ?

#### Solution

Pour $x=\pi/2$, on a $f(\pi/2)=\pi^2/4$ et $\sin(k\pi+\pi/2)=\cos(k\pi)=(-1)^k$. D’après Q8,

$$\begin{aligned}
\frac{\pi^2}{4} &= f\left(\frac{\pi}{2}\right) \\
&= \frac{8}{\pi}\sum_{k=0}^{+\infty}\frac{(-1)^k}{(2k+1)^3} \\
&= \frac{8}{\pi}R
\end{aligned}$$

$$\boxed{R = \frac{\pi^3}{32}}$$

### Q10
> [!INDICATION]
> a) Énoncer Parseval. b) Calculer $\int_{-\pi}^{\pi}f^2$ grâce à Q6b (parité), et $\sum b_n^2$ ; égaliser. c) Séparer indices pairs et impairs dans $T$.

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

c)

$$\begin{aligned}
T &= \sum_{n=1}^{+\infty}\frac{1}{n^6} \\
&= \sum_{k=1}^{+\infty}\frac{1}{(2k)^6} + S \\
&= \frac{1}{64}T + S
\end{aligned}$$

$$T = \frac{64}{63}S$$

$$\boxed{T = \frac{\pi^6}{945}}$$

> [!METHODE]
> Pour un exposant $2m$ avec $m\geq 1$ entier, la somme des termes d’indice pair de $\sum_{n\geq 1}1/n^{2m}$ s’obtient en multipliant la somme totale par $2^{-2m}$. Il suffit donc de diviser la somme des termes d’indice impair par $1-2^{-2m}$ pour retrouver le total.

#### Compléments de cours — Exercice 2 (séries de Fourier)

**Coefficients et parité.** Si $f$ est impaire, $f(t)\cos(nt)$ est impaire : $a_n = 0$ ; et $b_n = \frac{2}{\pi}\int_0^\pi f(t)\sin(nt)\,dt$. Si $f$ est paire, c'est l'inverse.

**Convergence.** Pour une fonction périodique de classe $C^1$ par morceaux, le théorème de Dirichlet donne en tout point la moyenne des limites à gauche et à droite. Aux points de continuité, cette moyenne vaut $f(x)$.

**Parseval et sommes de séries.** L'égalité de Parseval relie l'intégrale de $f^2$ à la somme des carrés des coefficients ; elle sert à calculer $\sum 1/n^{2m}$. Évaluer la série en un point bien choisi (souvent $\frac{\pi}{2}$) sert à calculer des sommes alternées.

## Problème — Partie A : Questions préliminaires

**Rappel de cours.** Les formules d’addition et de duplication du cosinus et du sinus permettent de linéariser les produits trigonométriques. La fonction $\arccos$ est la réciproque de $\cos$ restreint à $[0,\pi]$.

### Q11
> [!INDICATION]
> a) Partir des valeurs remarquables du cosinus sur $[0,\pi]$. Que deviennent les coordonnées des points et les tangentes quand on réfléchit la courbe par rapport à la première bissectrice ?

> [!INDICATION]
> b) Formule de duplication. c) Additionner $\cos(a+b)$ et $\cos(a-b)$. d) Écrire $\cos 3x = \cos(2x+x)$ et tout exprimer en $\cos x$.

#### Solution

a) Tableau de variation de $\arccos$ sur $[-1,1]$ :

$$\begin{array}{c|ccccccccc}
x & -1 && -\frac12 && 0 && \frac12 && 1 \\ \hline
\arccos x & \pi & \searrow & \frac{2\pi}{3} & \searrow & \frac{\pi}{2} & \searrow & \frac{\pi}{3} & \searrow & 0
\end{array}$$

On a aussi $\arccos(\sqrt{2}/2)=\pi/4$ et $\arccos(\sqrt{3}/2)=\pi/6$. Les valeurs opposées des abscisses se traitent par $\arccos(-x)=\pi-\arccos x$.

$\arccos'(x) = -\frac{1}{\sqrt{1-x^2}} < 0$ sur $]-1,1[$ : $\arccos$ est strictement décroissante, avec des tangentes verticales en $-1$ et $1$.

Le graphe de $\cos$ sur $[0,\pi]$ relie $(0,1)$ à $(\pi,-1)$ (tangentes horizontales en $0$ et $\pi$).

Celui de $\arccos$ est son symétrique par rapport à $y=x$, avec tangentes verticales en $(-1,\pi)$ et $(1,0)$.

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

c) $\cos(a+b) = \cos a\cos b - \sin a\sin b$ et $\cos(a-b) = \cos a\cos b + \sin a\sin b$ ; en additionnant :

$$\cos a\cos b = \frac{1}{2}\bigl(\cos(a+b) + \cos(a-b)\bigr)$$

d)

$$\begin{aligned}
\cos 3x &= \cos(2x+x) = \cos 2x\cos x - \sin 2x\sin x \\
&= (2\cos^2 x - 1)\cos x - 2\sin^2 x\cos x \\
&= 2\cos^3 x - \cos x - 2(1-\cos^2 x)\cos x \\
&= 4\cos^3 x - 3\cos x
\end{aligned}$$

## Problème — Partie B : Un produit scalaire

**Rappel de cours.** Une intégrale impropre $\int_a^b g(t)\,dt$ converge si $g$ est continue sur $]a,b[$ et si les équivalents aux bornes sont des fonctions intégrables (Riemann : $t^{-\alpha}$ intégrable au voisinage de 0 si $\alpha < 1$). Critères usuels d'un produit scalaire : bilinéarité, symétrie, positivité, séparation ($\varphi(P,P)=0 \Rightarrow P=0$).

### Q12
> [!INDICATION]
> a) Factoriser $1-t^2 = (1-t)(1+t)$ et chercher un équivalent de $\frac{t^k}{\sqrt{1-t^2}}$ quand $t\to 1^-$ ; conclure par comparaison avec une intégrale de Riemann convergente.

> [!INDICATION]
> b) Même démarche au voisinage de $-1$ (symétrie $t \mapsto -t$), l'intégrande étant continue sur $]-1,1[$.

#### Solution

a) $1+t \to 2$ et $t^k \to 1$ quand $t\to 1^-$ :

$$\frac{t^k}{\sqrt{1-t^2}} = \frac{t^k}{\sqrt{1-t}\,\sqrt{1+t}} \underset{t\to 1^-}{\sim} \frac{1}{\sqrt{2}\,\sqrt{1-t}}$$

Le changement de variable $u=1-t$ donne $\int_0^1 \frac{dt}{\sqrt{1-t}}=\int_0^1 u^{-1/2}\,du=2$. Par comparaison de fonctions positives au voisinage de $1$, l’intégrale $\int_0^1 \frac{t^k}{\sqrt{1-t^2}}\,dt$ converge.

b) Quand $t\to -1^+$, on a $\frac{|t^k|}{\sqrt{1-t^2}} \sim \frac{1}{\sqrt{2}\,\sqrt{1+t}}$. Avec $u=1+t$, on obtient $\int_{-1}^0\frac{dt}{\sqrt{1+t}}=\int_0^1 u^{-1/2}\,du=2$.

Par comparaison en $-1$ et d’après a) en $1$, l’intégrande étant continue sur $]-1,1[$,

$$\int_{-1}^{1} \frac{t^k}{\sqrt{1-t^2}}\,dt \text{ converge absolument.}$$

### Q13
> [!INDICATION]
> Vérifier la bilinéarité, la symétrie et la positivité. Pour la séparation, que peut-on dire d’une fonction continue positive dont l’intégrale est nulle ? Puis utiliser le nombre de racines d’un polynôme non nul.

#### Solution

Linéarité de l'intégrale : $\varphi$ bilinéaire ; symétrie évidente ; positivité : $\varphi(P,P) = \int_{-1}^{1}\frac{P(t)^2}{\sqrt{1-t^2}}\,dt \geq 0$.

Si $\varphi(P,P)=0$, la fonction continue positive $t\mapsto \frac{P(t)^2}{\sqrt{1-t^2}}$ a une intégrale nulle sur $]-1,1[$, donc est nulle sur $]-1,1[$ ; $P$ admet une infinité de racines, donc $P=0$.

**$\varphi$ est un produit scalaire sur $\mathbb R[X]$**.

## Problème — Partie C : Une famille de fonctions

**Rappel de cours.** $\arccos(\cos\theta) = \theta$ pour $\theta\in[0,\pi]$. Une récurrence double $u_{n+2} = 2x u_{n+1} - u_n$ avec deux conditions initiales détermine toute la suite ; deux suites vérifiant la même récurrence et les mêmes conditions initiales sont égales (récurrence double).

### Q14
> [!INDICATION]
> Appliquer Q11b et Q11d avec $\cos(\arccos x) = x$.

#### Solution

Pour $x\in[-1,1]$, on applique les formules de Q11b et Q11d à l’angle $\arccos x$, dont le cosinus vaut $x$. On obtient

$$f_0(x) = 1$$

$$f_1(x) = x$$

$$f_2(x) = 2x^2 - 1$$

$$f_3(x) = 4x^3 - 3x$$

### Q15
> [!INDICATION]
> Choisir deux angles dont la somme et la différence correspondent aux indices $n+1$ et $n-1$ dans Q11c.

#### Solution

Pour $n\geq 1$, posons $a=\arccos x$. Alors $\cos a=x$ et Q11c donne

$$f_{n+1}(x) + f_{n-1}(x) = \cos((n+1)a) + \cos((n-1)a) = 2\cos(na)\cos a$$

$$\boxed{f_{n+1}(x) + f_{n-1}(x) = 2x\,f_n(x)}$$

### Q16
> [!INDICATION]
> Récurrence double sur le degré : $2X T_{n+1}$ est de degré $\deg T_{n+1}+1$ et domine $T_n$ ; le coefficient dominant se lit sur $2X T_{n+1}$.

#### Solution

$\deg T_0 = 0$, $\deg T_1 = 1$ (coefficient dominant $1 = 2^0$).

Si $\deg T_{n+1} = n+1$ (coefficient dominant $2^n$) et $\deg T_n = n$, alors
$2XT_{n+1}$ est de degré $n+2$, de coefficient dominant $2^{n+1}$, et $\deg T_n = n < n+2$.
Donc $\deg T_{n+2} = n+2$ avec coefficient dominant $2^{n+1}$. Conclusion :

$$\boxed{\begin{aligned}
\deg T_n &= n,\\
\text{coefficient dominant de } T_n &= 2^{n-1}
\end{aligned}\quad (n\geq 1)}$$

### Q17
> [!INDICATION]
> Une famille de polynômes non nuls de degrés tous distincts est libre (famille échelonnée en degrés) ; conclure par la dimension de $\mathbb R_n[X]$.

#### Solution

$(T_0,\ldots,T_n)$ est une famille de $n+1$ polynômes de degrés échelonnés $0,\ldots,n$ : elle est libre. Comme $\dim\mathbb R_n[X] = n+1$, **c'est une base de $\mathbb R_n[X]$**.

### Q18
> [!INDICATION]
> $T_n$ et $f_n$ vérifient la même récurrence double (Q15) et ont mêmes valeurs initiales : conclure par récurrence double.

#### Solution

$T_0(x) = 1 = f_0(x)$ et $T_1 = X$ donc $T_1(x) = x = f_1(x)$ sur $[-1,1]$. Si $T_k(x) = f_k(x)$ pour $k \leq n+1$, alors (Q15) :

$$\begin{aligned}
f_{n+2}(x) &= 2x f_{n+1}(x) - f_n(x) \\
&= 2x\,T_{n+1}(x) - T_n(x) \\
&= T_{n+2}(x)
\end{aligned}$$

$$\forall n\in\mathbb N,\ \forall x\in[-1,1],\quad T_n(x) = \cos(n\arccos x)$$

## Problème — Partie D : Une base orthogonale

**Rappel de cours.** Changement de variable dans une intégrale impropre : on découpe aux bornes et on applique le changement de variable strictement monotone $C^1$ sur l'ouvert. Orthogonalité d'une famille : produits scalaires deux à deux nuls. Norme associée : $\|P\| = \sqrt{\langle P\mid P\rangle}$.

### Q19
> [!INDICATION]
> a) Linéariser $\cos(p\theta)\cos(q\theta)$ avec Q11c ; $\int_0^\pi \cos(k\theta)d\theta = 0$ pour tout entier $k \neq 0$. b) Pour $p=q$, utiliser $\cos^2 u = \frac{1+\cos 2u}{2}$ (et le cas $p=0$ à part).

#### Solution

a) Si $p \neq q$ :

$$I_{p,q} = \frac{1}{2}\int_0^\pi \bigl(\cos((p+q)\theta) + \cos((p-q)\theta)\bigr)\,d\theta$$

Comme $p+q\geq 1$ et $p-q\neq 0$, les deux fréquences sont des entiers non nuls. Pour un tel entier $k$, on a $\int_0^\pi\cos(k\theta)\,d\theta=[\sin(k\theta)/k]_0^\pi=0$. Ainsi,

$$\boxed{I_{p,q} = 0 \quad (p \neq q)}$$

b) Pour $p=0$, on a $I_{0,0}=\int_0^\pi 1\,d\theta=\pi$. Pour $p\geq 1$, on linéarise le carré et on applique le calcul de a) avec $k=2p$.

$$I_{p,p}=\frac12\int_0^\pi \bigl(1+\cos(2p\theta)\bigr)\,d\theta.$$

$$\boxed{I_{p,p} = \frac{\pi}{2}}$$

### Q20
> [!INDICATION]
> Changement de variable $t = \cos\theta$ : poser $\theta = \arccos t$, utiliser $\sqrt{1-t^2} = \sin\theta$ sur $[0,\pi]$ et Q18 pour remplacer $T_n(\cos\theta)$ par $\cos(n\theta)$.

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

Par Q17 et Q19, $(T_0,\ldots,T_n)$ est une **base orthogonale** de $\mathbb R_n[X]$, avec $\|T_0\|^2 = \pi$ et $\|T_n\|^2 = \frac{\pi}{2}$ ($n\geq 1$). **Elle n'est pas orthonormale.**

### Q21
> [!INDICATION]
> Tout $P \in \mathbb R_{n-1}[X]$ est combinaison linéaire des $T_0,\ldots,T_{n-1}$ (Q17) ; conclure par orthogonalité (Q20).

#### Solution

Soit $P\in\mathbb R_{n-1}[X]$. D’après Q17, on peut écrire $P=\sum_{k=0}^{n-1}\lambda_k T_k$. Par bilinéarité et par orthogonalité (Q20),

$$\begin{aligned}
\langle T_n \mid P\rangle &= \sum_{k=0}^{n-1}\lambda_k \langle T_n \mid T_k\rangle \\
&= 0
\end{aligned}$$

**$T_n$ est orthogonal à $\mathbb R_{n-1}[X]$** pour $n \geq 1$.

### Q22
> [!INDICATION]
> Résultat du cours : décomposition d'un vecteur dans une base orthogonale. Puis remarquer que $T_n - 2^{n-1}X^n$ est de degré $< n$ (Q16), donc orthogonal à $T_n$ (Q21).

#### Solution

Dans la base orthogonale de Q20, la formule de décomposition du cours appliquée à $X^n$ donne

$$X^n = \sum_{k=0}^{n} \frac{\langle X^n \mid T_k\rangle}{\|T_k\|^2}\,T_k$$

Pour $n\geq 1$, les termes dominants de $T_n$ et $2^{n-1}X^n$ coïncident d’après Q16. Ainsi $T_n - 2^{n-1}X^n \in \mathbb R_{n-1}[X]$ et Q21 donne

$$\langle T_n - 2^{n-1}X^n \mid T_n\rangle = 0$$

$$\langle X^n \mid T_n\rangle = \frac{\|T_n\|^2}{2^{n-1}} = \frac{\pi/2}{2^{n-1}}$$

$$\boxed{\langle X^n \mid T_n\rangle = \frac{\pi}{2^n}}$$

#### Compléments de cours — Problème, parties C et D (Tchebychev et orthogonalité)

**Polynômes de Tchebychev.** La relation $T_{n+2}=2XT_{n+1}-T_n$ donne un polynôme de degré $n$ au rang $n$, de coefficient dominant $2^{n-1}$ pour $n\geq 1$.

Sur $[0,\pi]$, l’identité $T_n(\cos\theta)=\cos(n\theta)$ permet de lire ses racines.

Pour $n\geq 1$, les angles $\theta_k=(2k+1)\pi/(2n)$, avec $0\leq k < n$, annulent $\cos(n\theta)$. Leurs cosinus sont distincts par stricte décroissance du cosinus et donnent donc les $n$ racines de $T_n$.

**Poids de Tchebychev.** Après le changement de variable $t=\cos\theta$ et l’inversion des bornes, le facteur $dt/\sqrt{1-t^2}$ laisse place à $d\theta$.

Les intégrales de Q19 donnent les **carrés des normes**, soit $\pi$ pour $T_0$ et $\pi/2$ pour $T_n$ si $n\geq 1$.

## Problème — Partie E : Minimiser une intégrale à paramètres

**Rappel de cours.** Dans un espace euclidien, la distance d'un vecteur $u$ à un sous-espace $F$ est atteinte en l'unique point $p(u)$, projection orthogonale de $u$ sur $F$, et $\mathrm{dist}(u,F)^2 = \|u - p(u)\|^2$.

Si $(e_0,\ldots,e_m)$ est une base orthonormale de $F$ : $p(u) = \sum \langle u \mid e_k\rangle e_k$.

### Q23
> [!INDICATION]
> Reconnaître dans l’intégrale le carré d’une norme. Quel sous-espace décrit le polynôme affine quand ses deux coefficients varient ?

#### Solution

$$\int_{-1}^{1}\frac{(t^2-(a_0+a_1 t))^2}{\sqrt{1-t^2}}\,dt = \|X^2 - (a_0+a_1 X)\|^2$$

Lorsque $(a_0,a_1)$ parcourt $\mathbb R^2$, le polynôme $a_0+a_1X$ parcourt $\mathbb R_1[X]$. Par le théorème de projection orthogonale, le minimum est atteint pour le polynôme $p(X^2)$. Ainsi,

$$\boxed{I = \|X^2 - p(X^2)\|^2}$$

### Q24
> [!INDICATION]
> Normaliser la base orthogonale $(1, X)$ de $\mathbb R_1[X]$ avec les normes de Q20.

#### Solution

D’après Q20, les polynômes $1$ et $X$ sont orthogonaux et leurs normes valent respectivement $\sqrt{\pi}$ et $\sqrt{\pi/2}$. On divise chacun par sa norme pour obtenir la base orthonormale $(e_0,e_1)$ définie par

$$e_0 = \frac{1}{\sqrt{\pi}}$$

$$e_1 = \sqrt{\frac{2}{\pi}}\,X$$

### Q25
> [!INDICATION]
> $p(X^2) = \langle X^2\mid e_0\rangle e_0 + \langle X^2\mid e_1\rangle e_1$ ; calculer $\langle X^2\mid 1\rangle$ par le changement de variable $t=\cos\theta$, et $\langle X^2\mid X\rangle$ par imparité.

#### Solution

$$\begin{aligned}
\langle X^2 \mid 1\rangle &= \int_{-1}^{1}\frac{t^2}{\sqrt{1-t^2}}\,dt \\
&= \int_0^\pi \cos^2\theta\,d\theta \\
&= \frac{\pi}{2}
\end{aligned}$$

$$\begin{aligned}
\langle X^2 \mid X\rangle &= \int_{-1}^{1}\frac{t^3}{\sqrt{1-t^2}}\,dt \\
&= 0 \quad \text{(intégrande impaire)}
\end{aligned}$$

Dans la base orthonormale de Q24, la formule de projection donne

$$\begin{aligned}
p(X^2) &= \langle X^2\mid e_0\rangle e_0 + \langle X^2\mid e_1\rangle e_1\\
&= \frac{\pi/2}{\pi}\,T_0+0\,T_1.
\end{aligned}$$

$$\boxed{p(X^2) = \frac{1}{2}}$$

### Q26
> [!INDICATION]
> $I = \|X^2-\frac{1}{2}\|^2$ ; repasser à l'intégrale, faire $t=\cos\theta$, et utiliser $t^2-\frac{1}{2} = \frac{\cos 2\theta}{2}$.

#### Solution

D’après Q23 et Q25, on cherche le carré de la norme de $X^2-\frac12$. On reprend le changement de variable de Q20, puis on utilise $\cos^2\theta-\frac12=\frac12\cos(2\theta)$ et la valeur de $I_{2,2}$ en Q19.

$$\begin{aligned}
I &= \int_{-1}^{1}\frac{(t^2-\frac{1}{2})^2}{\sqrt{1-t^2}}\,dt \\
&= \int_0^\pi \frac{\cos^2(2\theta)}{4}\,d\theta \\
&= \frac{1}{4}\cdot\frac{\pi}{2}
\end{aligned}$$

$$\boxed{I = \frac{\pi}{8}}$$

> [!METHODE]
> Minimiser $\|u - v\|$ pour $v$ dans un sous-espace $F$, c'est projeter $u$ orthogonalement sur $F$ : le minimum vaut la distance à $F$. C'est la version géométrique de la méthode des moindres carrés.

#### Compléments de cours — Problème, partie E (projection orthogonale)

**Caractérisation de la projection.** $p(u)$ est l'unique élément de $F$ tel que $u - p(u) \perp F$ ; alors $\|u-v\|^2 = \|u-p(u)\|^2 + \|p(u)-v\|^2 \geq \|u-p(u)\|^2$ pour tout $v\in F$, avec égalité ssi $v = p(u)$.

**Base orthonormale et projection.** Si $(e_k)$ est une base orthonormale de $F$, $p(u) = \sum_k \langle u\mid e_k\rangle e_k$.

Ici, avec $F = \mathbb R_1[X]$, $e_0 = \frac{1}{\sqrt\pi}$, $e_1 = \sqrt{\frac{2}{\pi}}X$, on trouve $p(X^2) = \frac{1}{2}$, et le minimum $I = \|X^2 - \frac{1}{2}\|^2 = \frac{\pi}{8}$.

## Bilan

**Méthodes à retenir** :

- **Probabilités et matrices (Exercice 1)** — Les probabilités totales donnent $X_{n+1}=AX_n$. La décomposition $T=D+N$ de Q3, avec $N^2=0$ et $DN=ND$, permet de calculer $T^n$ par le binôme de Newton. On en déduit $X_n=QT^nQ^{-1}X_0$.
  Sa limite $L=\frac19(4,2,3)^T$ vérifie $AL=L$. Le drapeau vert est le plus probable à long terme.
- **Séries de Fourier (Exercice 2)** : parité → $a_n=0$ ; IPP répétées sur $\int t(\pi-t)\sin(nt)$ → $b_n = \frac{4(1-(-1)^n)}{\pi n^3}$ ; convergence absolue par comparaison, somme $f$ par Dirichlet ;
  évaluation en $x=\frac{\pi}{2}$ → $\sum\frac{(-1)^k}{(2k+1)^3} = \frac{\pi^3}{32}$ ; Parseval → $\sum\frac{1}{(2n+1)^6} = \frac{\pi^6}{960}$ et $\sum\frac{1}{n^6} = \frac{\pi^6}{945}$.
- **Tchebychev et produit scalaire (Problème)** : $T_n(\cos\theta)=\cos(n\theta)$, $T_{n+2}=2XT_{n+1}-T_n$, $\deg T_n=n$, coefficient dominant $2^{n-1}$ pour $n\geq 1$ ;
  poids $\frac{1}{\sqrt{1-t^2}}$ → produit scalaire ; $t=\cos\theta$ → orthogonalité, $\|T_0\|^2=\pi$, $\|T_n\|^2=\frac{\pi}{2}$ pour $n\geq 1$ ; $\langle X^n\mid T_n\rangle = \frac{\pi}{2^n}$ ;
  projection : $p(X^2)=\frac{1}{2}$, minimum $I=\frac{\pi}{8}$.

**Prérequis à revoir** : probabilités totales, réduction des endomorphismes (valeurs propres, changement de base, binôme de Newton matriciel), séries de Fourier (coefficients, Dirichlet, Parseval), intégration par parties et intégrales impropres (comparaison, Riemann), changements de variable, produits scalaires sur les polynômes, bases orthogonales et projection.

**Questions classiques transposables à d'autres sujets** : Q1–Q2 (passage des probabilités à une matrice), Q3c (puissance d’une matrice triangulaire), Q6c (IPP double), Q9 (évaluation d'une série de Fourier en un point), Q10 (Parseval + séparation pairs/impairs), Q15–Q18 (récurrence double et identification), Q20 (changement de variable $t=\cos\theta$), Q22 (projection dans une base orthogonale), Q23–Q26 (moindres carrés continus).

# CCINP PSI — Maths 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique de Mathématiques du concours CCINP, filière PSI, session 2015 (PSIMA02, 4 heures, calculatrices autorisées, 7 pages). Un seul problème en **trois parties indépendantes** (à l'exception de la question I.2, utilisée tout au long du sujet), soit **28 questions**, consacré au système différentiel linéaire

$$
X'(t) = A(t)\,X(t) \qquad (E)
$$

où $I$ est un intervalle de $\mathbb{R}$, $A : I \to \mathcal{M}_n(\mathbb{C})$ continue et $X : I \to \mathbb{C}^n$ de classe $\mathcal{C}^1$.

- **Partie I (Q1–Q7)** : théorème de Cauchy-Lipschitz linéaire (structure de l'espace des solutions), vecteurs propres communs de $A(t)$ et réduction à une équation scalaire, puis deux exemples explicites en dimension 2 ;
- **Partie II (Q8–Q18)** : cas $A$ constante — norme matricielle subordonnée et sous-multiplicativité, développement en série entière des solutions ($X(t) = e^{tA}X(0)$), puis un exemple complètement calculé en dimension 4 (division euclidienne par le polynôme caractéristique, théorème de Cayley-Hamilton) ;
- **Partie III (Q19–Q28)** : intégrale de Gauss $\int_0^{+\infty} e^{-t^2}\,dt = \sqrt{\pi}/2$ obtenue sans coordonnées polaires (constante $F+G$), puis les fonctions $u(t) = \int_0^{+\infty} \frac{e^{-x}}{\sqrt{x}}\cos(tx)\,dx$ et $v(t) = \int_0^{+\infty} \frac{e^{-x}}{\sqrt{x}}\sin(tx)\,dx$, ramenées à un système différentiel $2\times2$ dont on détermine valeurs propres, base de solutions et expressions réelles de $u$ et $v$.

**Limite de la source** : le sujet a été extrait en texte brut. L'exposant ² de l'intégrale définissant $F$ en III.1.2 est illisible dans l'extraction ; il est rétabli dans ce corrigé ($F = I^2$ avec $I(x) = \int_0^x e^{-t^2}\,dt$), seule lecture cohérente avec III.1.3–III.1.5 (voir Q20 et la revue). La matrice de II.3 et toutes les autres données sont lisibles ; aucune figure n'est nécessaire.

## Partie I — Quelques exemples d'étude d'un système différentiel

### Q1 (I.1)
#### Solution
Le théorème de Cauchy-Lipschitz linéaire affirme que, $A$ étant continue sur $I$ :

- pour tout $t_0 \in I$ et tout $X_0 \in \mathbb{C}^n$, il existe une **unique solution de $(E)$ définie sur $I$ tout entier** telle que $X(t_0) = X_0$ ;
- l'application $X \mapsto X(t_0)$ est un **isomorphisme** du $\mathbb{C}$-espace vectoriel des solutions de $(E)$ (dans $\mathcal{C}^1(I,\mathbb{C}^n)$) sur $\mathbb{C}^n$.

En particulier, l'ensemble des solutions de $(E)$ est un **espace vectoriel de dimension $n$**.

### Q2 (I.2)
#### Solution
Soit $X(t) = \alpha(t)V$. Alors $X'(t) = \alpha'(t)V$ et, comme $A(t)V = \lambda(t)V$ :

X est solution de $(E)$ si et seulement si $\alpha'(t)V = \alpha(t)\lambda(t)V$, et comme $V \neq 0$ :

$$
\alpha'(t) = \lambda(t)\,\alpha(t)
$$

L'équation obtenue est l'équation différentielle linéaire du premier ordre

$$
\alpha'(t) - \lambda(t)\,\alpha(t) = 0
$$

dont les solutions sont, $\lambda$ étant continue sur $I$ :

$$
\alpha(t) = c\,\exp\!\left(\int_{t_0}^{t} \lambda(s)\,ds\right), \qquad c \in \mathbb{C}
$$

**Conclusion** : les solutions de $(E)$ de la forme $\alpha V$ sont exactement les $X(t) = c\,e^{\int_{t_0}^t \lambda} V$.

### Q3 (I.3)
#### Solution
$$
A = \begin{pmatrix} a & 1-a \\ b & 1-b \end{pmatrix}
$$

On a $A\binom{1}{1} = \binom{1}{1}$ : $V_1 = \binom{1}{1}$ est vecteur propre pour la valeur propre $1$.

De plus $\det A = a(1-b) - b(1-a) = a-b$ et $\operatorname{tr} A = a+1-b$, donc la seconde valeur propre est $\lambda_2 = \operatorname{tr}A - 1 = a-b$ ; l'hypothèse $a-1-b \neq 0$ signifie $a-b \neq 1$ : **les deux valeurs propres sont distinctes**.

Un vecteur propre pour $a-b$ est $V_2 = \binom{1-a}{-b}$ (non nul, sinon $a = 1$ et $b = 0$, ce qui est exclu) :

$$
A V_2 = (a-b)\,V_2
$$

D'après Q2, les applications $X_1 : t \mapsto e^{t}\binom{1}{1}$ et $X_2 : t \mapsto e^{(a-b)t}\binom{1-a}{-b}$ sont solutions de $(E)$. Elles sont linéairement indépendantes : en $t = 0$, le déterminant de leurs vecteurs initiaux vaut :

$$
\det\begin{pmatrix} 1 & 1-a \\ 1 & -b \end{pmatrix} = a-b-1 \neq 0
$$

L'espace des solutions étant de dimension 2 (Q1), on conclut :

$$
\boxed{\text{Une base de l'espace des solutions est } \left\{ t \mapsto e^{t}\binom{1}{1},\ t \mapsto e^{(a-b)t}\binom{1-a}{-b} \right\}}
$$

### Q4 (I.4.1)
#### Solution
Si $\mu = 1$ :

$$
A(t) = \begin{pmatrix} a(t) & b(t) \\ b(t) & a(t) \end{pmatrix}
$$

On vérifie :

$$
A(t)\binom{1}{1} = (a(t)+b(t))\binom{1}{1}
$$

$$
A(t)\binom{1}{-1} = (a(t)-b(t))\binom{1}{-1}
$$

D'après Q2, en notant $\Lambda_{\pm}(t) = \int_{t_0}^{t} (a(s) \pm b(s))\,ds$ :

$$
\boxed{X_1 : t \mapsto e^{\Lambda_+(t)}\binom{1}{1}, \quad X_2 : t \mapsto e^{\Lambda_-(t)}\binom{1}{-1} \text{ forment une base des solutions}}
$$

(elles sont indépendantes : déterminant en $t_0$ égal à $-2$ ; l'espace des solutions est de dimension 2).

### Q5 (I.4.2)
#### Solution
Posons $V_1 = \binom{1}{1}$ et $V_2 = \binom{\mu}{-1}$ (vecteurs non nuls). Avec $V_1$ :

$$
A(t)V_1 = \binom{a(t)+\mu b(t)}{b(t)+a(t)+(\mu-1)b(t)}
$$

$$
b(t)+a(t)+(\mu-1)b(t) = a(t)+\mu b(t)
$$

donc $A(t)V_1 = \lambda_1(t)V_1$ avec $\lambda_1(t) = a(t)+\mu b(t)$. Avec $V_2$ :

$$
A(t)V_2 = \binom{\mu a(t)-\mu b(t)}{\mu b(t)-a(t)-(\mu-1)b(t)}
$$

$$
\mu b(t)-a(t)-(\mu-1)b(t) = b(t)-a(t)
$$

$$
A(t)V_2 = (a(t)-b(t))\binom{\mu}{-1}
$$

Ainsi $\lambda_1 = a+\mu b$ avec $V_1 = \binom{1}{1}$, et $\lambda_2 = a-b$ avec $V_2 = \binom{\mu}{-1}$.

Les fonctions $\lambda_1, \lambda_2$ sont continues comme combinaisons de $a$ et $b$.

### Q6 (I.4.3)
#### Solution
D'après Q5 :

$$
\lambda_1(t) - \lambda_2(t) = (\mu+1)\,b(t)
$$

Comme $b$ ne s'annule jamais sur $I$ :

$$
\forall t \in I,\ \lambda_1(t) \neq \lambda_2(t) \iff \mu+1 \neq 0
$$

$$
\boxed{\text{Condition nécessaire et suffisante : } \mu \neq -1}
$$

### Q7 (I.4.4)
#### Solution
Si $\mu \neq -1$ :

$$
\det\begin{pmatrix} 1 & \mu \\ 1 & -1 \end{pmatrix} = -1-\mu \neq 0
$$

$V_1$ et $V_2$ forment une base de $\mathbb{C}^2$. D'après Q2, $X_1 : t \mapsto e^{\Lambda_1(t)}V_1$ et $X_2 : t \mapsto e^{\Lambda_2(t)}V_2$, avec

$$
\Lambda_1(t) = \int_{t_0}^{t} \big(a(s)+\mu b(s)\big)\,ds
$$

$$
\Lambda_2(t) = \int_{t_0}^{t} \big(a(s)-b(s)\big)\,ds
$$

sont deux solutions indépendantes de $(E)$. L'espace des solutions étant de dimension 2 (Q1) :

$$
\boxed{\left\{ t \mapsto e^{\Lambda_1(t)}\binom{1}{1},\ t \mapsto e^{\Lambda_2(t)}\binom{\mu}{-1} \right\} \text{ est une base de l'espace des solutions}}
$$

## Partie II — Développement en série entière des solutions pour A constante

### Q8 (II.1.1)
#### Solution
- $N(A) \geq 0$ est clair ; si $N(A) = 0$, alors $AX = 0$ pour tout $X \in \mathbb{C}^n$, donc $A = 0$ en prenant $X = e_k$ (base canonique) ; réciproquement $N(0) = 0$.
- Homogénéité : $N(\lambda A) = |\lambda|\,N(A)$ par homogénéité de la norme vectorielle.
- Inégalité triangulaire : pour tout $X$, $\|(A+B)X\| \leq \|AX\| + \|BX\| \leq (N(A)+N(B))\|X\|$, d'où en passant au sup sur $X \neq 0$ :

$$
N(A+B) \leq N(A) + N(B)
$$

**$N$ est donc bien une norme sur $\mathcal{M}_n(\mathbb{C})$.**

### Q9 (II.1.2)
#### Solution
Pour tout $X \neq 0$ : $\|ABX\| \leq N(A)\,\|BX\| \leq N(A)\,N(B)\,\|X\|$. En passant au sup sur $X \neq 0$ :

$$
\boxed{N(AB) \leq N(A)\,N(B)}
$$

### Q10 (II.2.1)
#### Solution
Montrons par récurrence que $X \in \mathcal{C}^k$ et $X^{(k)} = A^k X$ pour tout $k \geq 0$. Initialisation ($k = 0$) : $X^{(0)} = X = A^0 X$. Hérédité : si $X \in \mathcal{C}^k$ et $X^{(k)} = A^k X$, alors $X^{(k)} = A^k X \in \mathcal{C}^k$ (car $X \in \mathcal{C}^k$ et $A$ est constante), donc $X \in \mathcal{C}^{k+1}$ et $X^{(k+1)} = (A^kX)' = A^kX' = A^k(AX) = A^{k+1}X$.

**Ainsi $X \in \mathcal{C}^{\infty}(I)$ et :**

$$
\boxed{\forall k \in \mathbb{N},\ \forall t \in I,\ X^{(k)}(t) = A^k X(t)}
$$

### Q11 (II.2.2)
#### Solution
$X$ étant $\mathcal{C}^{\infty}$ (Q10), la formule de Taylor avec reste intégral à l'ordre $p$ en 0 s'écrit :

$$
X(t) = \sum_{k=0}^{p} \frac{t^k}{k!} X^{(k)}(0) + \int_0^t \frac{(t-u)^p}{p!}\,X^{(p+1)}(u)\,du
$$

En remplaçant $X^{(k)}(0) = A^k X_0$ et $X^{(p+1)}(u) = A^{p+1}X(u)$ (Q10) :

$$
\boxed{X(t) = \sum_{k=0}^{p} \frac{t^k}{k!} A^k X_0 + \int_0^t \frac{(t-u)^p}{p!} A^{p+1} X(u)\,du}
$$

### Q12 (II.2.3)
#### Solution
Notons $R_p(t)$ le reste intégral. Sur le segment compact entre 0 et $t$, $X$ est continue, donc $M_t = \sup \|X(u)\| < +\infty$. Alors :

$$
\|R_p(t)\| \leq M_t\, N(A)^{p+1}\, \frac{|t|^{p+1}}{(p+1)!}
$$

Or la série $\sum_k \frac{N(A)^k |t|^k}{k!}$ converge (série de $e^{N(A)|t|}$), donc son terme général tend vers 0 : $\|R_p(t)\| \to 0$ quand $p \to +\infty$. Ainsi, pour tout $t$ :

$$
X(t) = \sum_{k=0}^{+\infty} \frac{t^k}{k!} A^k X_0
$$

$$
\boxed{X(t) = e^{tA} X_0 \quad \text{pour tout } t \in \mathbb{R}}
$$

Chaque coordonnée $x_j(t) = \sum_k \frac{t^k}{k!} (A^k X_0)_j$ est majorée en module par $\|X_0\| \sum_k \frac{(N(A)|t|)^k}{k!}$ : c'est une **série entière de rayon de convergence $+\infty$**. Les coordonnées de $X$ sont donc développables en série entière sur $\mathbb{R}$.

### Q13 (II.3.1)
#### Solution
$$
A = \begin{pmatrix} 1 & 0 & -1 & 1 \\ 0 & 1 & 1 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 1 & 0 \end{pmatrix}
$$

$$
X I_4 - A = \begin{pmatrix} X-1 & 0 & 1 & -1 \\ 0 & X-1 & -1 & 0 \\ 0 & 0 & X-1 & 0 \\ 0 & 0 & -1 & X \end{pmatrix}
$$

En développant par rapport à la première colonne, puis à nouveau par rapport à la première colonne du mineur :

$$
P_A(X) = (X-1)\,(X-1)\,\det\begin{pmatrix} X-1 & 0 \\ -1 & X \end{pmatrix}
$$

$$
\boxed{P_A(X) = X\,(X-1)^3}
$$

### Q14 (II.3.2)
#### Solution
Les polynômes $1$, $X$, $X(X-1)$, $X(X-1)^2$ ont pour degrés $0, 1, 2, 3$ : la famille est **échelonnée en degrés**, c'est donc une base de $\mathbb{C}_3[X]$.

Soit $k \geq 1$. La division euclidienne de $X^k$ par $P_A$ s'écrit $X^k = Q\,P_A + R$ avec $\deg R \leq 3$, donc $R = a + bX + cX(X-1) + dX(X-1)^2$. Comme $0$ est racine simple et $1$ racine triple de $P_A$, $R$ coincide avec $X^k$ en 0, et avec $X^k$ et ses dérivées jusqu'à l'ordre 2 en 1 :

- $R(0) = 0^k = 0$ donne $a = 0$ ;
- $R(1) = 1$ donne $b = 1$ ;
- $R'(1) = k$ donne $b + c = k$, soit $c = k-1$ ;
- $R''(1) = k(k-1)$ donne $2c + 2d = k(k-1)$, soit $d = \frac{(k-1)(k-2)}{2}$.

$$
\boxed{R(X) = X + (k-1)\,X(X-1) + \frac{(k-1)(k-2)}{2}\,X(X-1)^2}
$$

### Q15 (II.3.3)
#### Solution
Par le théorème de Cayley-Hamilton, $P_A(A) = A(A-I_4)^3 = 0$. Pour $k \geq 1$, $A^k = Q(A)\,P_A(A) + R(A) = R(A)$, donc d'après Q14 :

$$
\boxed{A^k = A + (k-1)\,A(A-I_4) + \frac{(k-1)(k-2)}{2}\,A(A-I_4)^2 \qquad (k \geq 1)}
$$

### Q16 (II.3.4)
#### Solution
$$
A - I_4 = \begin{pmatrix} 0 & 0 & -1 & 1 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 1 & -1 \end{pmatrix}
$$

$$
A(A-I_4) = \begin{pmatrix} 0 & 0 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 \end{pmatrix}
$$

Notons $B = A(A-I_4)$ : sa seule entrée non nulle est le coefficient $(2,3)$, égal à 1. Alors $A(A-I_4)^2 = B(A-I_4)$ a pour seule ligne éventuellement non nulle sa deuxième ligne, qui est la troisième ligne de $A-I_4$, laquelle est nulle :

$$
\boxed{A(A-I_4)^2 = 0}
$$

### Q17 (II.3.5)
#### Solution
Posons $a_n = \frac{n-1}{n!}$ pour $n \geq 1$. Le rapport $\left|\frac{a_{n+1}}{a_n}\right| = \frac{n}{(n+1)(n-1)}$ tend vers 0 (critère de d'Alembert), donc :

$$
\boxed{R = +\infty}
$$

Pour la somme, pour tout $t \in \mathbb{R}$ :

$$
\sum_{n=1}^{+\infty} \frac{(n-1)\,t^n}{n!} = 
\sum_{n=1}^{+\infty} \frac{n\,t^n}{n!} - \sum_{n=1}^{+\infty} \frac{t^n}{n!}
$$

$$
\sum_{n=1}^{+\infty} \frac{n\,t^n}{n!} = t\sum_{n=1}^{+\infty} \frac{t^{n-1}}{(n-1)!}
$$

$$
t\sum_{n=1}^{+\infty} \frac{t^{n-1}}{(n-1)!} = t\,e^t
$$

$$
\sum_{n=1}^{+\infty} \frac{t^n}{n!} = e^t - 1
$$

$$
\boxed{\sum_{n=1}^{+\infty} \frac{(n-1)\,t^n}{n!} = (t-1)\,e^t + 1}
$$

### Q18 (II.3.6)
#### Solution
D'après Q16, pour $k \geq 1$ : $A^k = A + (k-1)\,B$ avec $B = A(A-I_4)$. D'après Q12, avec $X_0 = (1,0,1,0)^T$ :

$$
X(t) = X_0 + \sum_{k=1}^{+\infty} \frac{t^k}{k!} A^k X_0
$$

$$
X(t) = X_0 + \Big(\sum_{k=1}^{+\infty}\frac{t^k}{k!}\Big) A X_0 + \Big(\sum_{k=1}^{+\infty}\frac{(k-1)t^k}{k!}\Big) B X_0
$$

Avec Q17 : $\sum_{k\geq1} \frac{t^k}{k!} = e^t - 1$ et $\sum_{k\geq1} \frac{(k-1)t^k}{k!} = (t-1)e^t + 1$. De plus $A X_0 = (0,1,1,1)^T$ et $B X_0 = (0,1,0,0)^T$. Donc :

$$
X(t) = \begin{pmatrix}1\\0\\1\\0\end{pmatrix} + (e^t-1)\begin{pmatrix}0\\1\\1\\1\end{pmatrix} + \big((t-1)e^t+1\big)\begin{pmatrix}0\\1\\0\\0\end{pmatrix}
$$

$$
\boxed{X(t) = \begin{pmatrix} 1 \\ t\,e^t \\ e^t \\ e^t - 1 \end{pmatrix}}
$$

Vérification : $X(0) = (1,0,1,0)^T = X_0$ et $X'(t) = (0,(t+1)e^t,e^t,e^t)^T = A X(t)$ ; l'unicité de Cauchy-Lipschitz conclut.

## Partie III — Étude de deux fonctions

### Q19 (III.1.1)
#### Solution
Pour $t \geq 1$, $t^2 \geq t$ donc $0 \leq e^{-t^2} \leq e^{-t}$, et $\int_1^{+\infty} e^{-t}\,dt = e^{-1} < +\infty$. Sur $[0,1]$, $f$ est continue. Par comparaison de fonctions positives :

$$
\boxed{\int_0^{+\infty} e^{-t^2}\,dt \text{ converge}}
$$

### Q20 (III.1.2)
#### Solution
**Lecture de l'énoncé.** Dans le texte extrait, l'exposant de l'intégrale définissant $F$ est illisible ; les questions III.1.3–III.1.5 (annulation de $F'+G'$, $\lim F = \pi/4$, puis $\sqrt{\pi}/2$) imposent $F = I^2$ avec $I(x) = \int_0^x e^{-t^2}\,dt$. C'est cette définition que l'on retient :

$$
F(x) = \Big(\int_0^x e^{-t^2}\,dt\Big)^2
$$

$$
G(x) = \int_0^1 \frac{e^{-x^2(1+t^2)}}{1+t^2}\,dt
$$

$I$ est $\mathcal{C}^{\infty}$ sur $\mathbb{R}$ (théorème fondamental de l'analyse), donc $F \in \mathcal{C}^1(\mathbb{R}_+)$ et :

$$
F'(x) = 2\,e^{-x^2}\int_0^x e^{-t^2}\,dt
$$

L'intégrande $g(x,t) = \frac{e^{-x^2(1+t^2)}}{1+t^2}$ et sa dérivée partielle $\frac{\partial g}{\partial x} = -2x\,e^{-x^2(1+t^2)}$ sont continues sur $\mathbb{R}_+ \times [0,1]$ ; par dérivation sous le signe intégral (convergence dominée sur tout compact), $G \in \mathcal{C}^1(\mathbb{R}_+)$ et :

$$
G'(x) = -2x\int_0^1 e^{-x^2(1+t^2)}\,dt
$$

### Q21 (III.1.3)
#### Solution
Pour $x > 0$, le changement de variable $u = xt$ dans l'intégrale de $G'$ donne :

$$
\int_0^1 e^{-x^2 t^2}\,dt = \frac{1}{x}\int_0^x e^{-u^2}\,du
$$

$$
G'(x) = -2x\,e^{-x^2}\int_0^1 e^{-x^2 t^2}\,dt
$$

$$
G'(x) = -2\,e^{-x^2}\int_0^x e^{-u^2}\,du
$$

Or $F'(x) = 2\,e^{-x^2}\int_0^x e^{-u^2}\,du$ (Q20), donc $F'(x) + G'(x) = 0$ sur $]0,+\infty[$ ; en $x = 0$, $F'(0) = G'(0) = 0$. Ainsi $F+G$ est constante sur $\mathbb{R}_+$ :

$$
F(x) + G(x) = F(0) + G(0)
$$

$$
F(0) + G(0) = \int_0^1 \frac{dt}{1+t^2}
$$

$$
\int_0^1 \frac{dt}{1+t^2} = \arctan(1)
$$

$$
\arctan(1) = \frac{\pi}{4}
$$

$$
\boxed{F(x) + G(x) = \frac{\pi}{4} \quad \forall x \in \mathbb{R}_+}
$$

### Q22 (III.1.4)
#### Solution
Pour tout $x \geq 0$ :

$$
G(x) \leq e^{-x^2}\int_0^1 \frac{dt}{1+t^2}
$$

$$
\int_0^1 \frac{dt}{1+t^2} = \frac{\pi}{4}
$$

$$
G(x) \leq \frac{\pi}{4}\,e^{-x^2}
$$

$$
\boxed{\lim_{x\to+\infty} G(x) = 0}
$$

Comme $F + G = \pi/4$ (Q21) :

$$
\boxed{\lim_{x\to+\infty} F(x) = \frac{\pi}{4}}
$$

### Q23 (III.1.5)
#### Solution
$I(x) = \int_0^x e^{-t^2}\,dt$ est croissante et positive sur $\mathbb{R}_+$, et $F(x) = I(x)^2 \to \pi/4$ (Q22). Donc $I(x)$ admet une limite $L \geq 0$ avec $L^2 = \pi/4$, d'où $L = \sqrt{\pi}/2$ :

$$
\boxed{\int_0^{+\infty} e^{-t^2}\,dt = \frac{\sqrt{\pi}}{2}}
$$

### Q24 (III.2.1)
#### Solution
**Convergence.** $|e^{-x}\cos(tx)/\sqrt{x}| \leq e^{-x}/\sqrt{x}$. Au voisinage de 0, $e^{-x}/\sqrt{x} \sim 1/\sqrt{x}$ est intégrable ; à l'infini, $e^{-x}/\sqrt{x} \leq e^{-x}$. Donc $\int_0^{+\infty} e^{-x}/\sqrt{x}\,dx$ converge, et $u(t)$, $v(t)$ sont bien définies sur $\mathbb{R}$.

**Classe $\mathcal{C}^1$.** Les dérivées formelles des intégrandes sont majorées en module par $\sqrt{x}\,e^{-x}$, intégrable sur $\mathbb{R}_+$ car $\int_0^{+\infty}\sqrt{x}\,e^{-x}\,dx = \Gamma(3/2) < +\infty$. Par convergence dominée, $u, v \in \mathcal{C}^1(\mathbb{R})$ avec :

$$u'(t) = -\int_0^{+\infty} \sqrt{x}\,e^{-x}\sin(tx)\,dx$$

$$
v'(t) = \int_0^{+\infty} \sqrt{x}\,e^{-x}\cos(tx)\,dx
$$

### Q25 (III.2.2)
#### Solution
Posons $w = u + iv = \int_0^{+\infty} x^{-1/2} e^{-(1-it)x}\,dx$ et $\alpha = 1-it$ ($\operatorname{Re}\alpha = 1 > 0$). Alors :

$$
v'(t) - i\,u'(t) = \int_0^{+\infty} x^{1/2} e^{-\alpha x}\,dx
$$

Par intégration par parties (les termes de bord sont nuls en 0 et en $+\infty$ car $x^{1/2}e^{-x} \to 0$) :

$$
\int_0^{+\infty} x^{1/2} e^{-\alpha x}\,dx = \frac{1}{2\alpha}\int_0^{+\infty} x^{-1/2} e^{-\alpha x}\,dx
$$

$$
v'(t) - i\,u'(t) = \frac{w(t)}{2(1-it)}
$$

Donc $2(1-it)(v' - iu') = u + iv$. En développant le membre de gauche :

$$
2(v' - t u') - 2i\,(u' + t v') = u + iv
$$

d'où le système $v' - t u' = u/2$ et $u' + t v' = -v/2$, que l'on résout en $u', v'$ :

$$u'(t) = -\frac{t\,u(t) + v(t)}{2(1+t^2)}$$

$$
v'(t) = \frac{u(t) - t\,v(t)}{2(1+t^2)}
$$

Ainsi $X = \binom{u}{v}$ est solution de $(E_1)$ avec :

$$
\boxed{A(t) = \frac{1}{2(1+t^2)}\begin{pmatrix} -t & -1 \\ 1 & -t \end{pmatrix}}
$$

### Q26 (III.2.3)
#### Solution
$$
A(t) = \frac{1}{2(1+t^2)}\,B(t), \qquad B(t) = \begin{pmatrix} -t & -1 \\ 1 & -t \end{pmatrix}
$$

Le polynôme caractéristique de $B(t)$ est $(X+t)^2 + 1$, de racines $-t \pm i$, donc :

$$
\boxed{\operatorname{Sp} A(t) = \left\{ \frac{-t+i}{2(1+t^2)},\ \frac{-t-i}{2(1+t^2)} \right\}}
$$

Pour $\lambda_1 = \frac{-t+i}{2(1+t^2)}$ :

$$
B(t) - (-t+i)I_2 = \begin{pmatrix} -i & -1 \\ 1 & -i \end{pmatrix}
$$

de noyau $\operatorname{vect}\binom{1}{-i}$ (équation $-ix - y = 0$). De même :

$$
E_{\frac{-t+i}{2(1+t^2)}} = \operatorname{vect}\binom{1}{-i}
$$

$$
E_{\frac{-t-i}{2(1+t^2)}} = \operatorname{vect}\binom{1}{i}
$$

### Q27 (III.2.4)
#### Solution
D'après Q26, $A(t)\binom{1}{-i} = \lambda_1(t)\binom{1}{-i}$ et $A(t)\binom{1}{i} = \lambda_2(t)\binom{1}{i}$, avec $\lambda_1(t) = \frac{-t+i}{2(1+t^2)}$ et $\lambda_2 = \overline{\lambda_1}$. D'après Q2, deux solutions de $(E_1)$ sont $X_1 = e^{\Lambda_1}\binom{1}{-i}$ et $X_2 = e^{\Lambda_2}\binom{1}{i}$, où :

$$
\Lambda_1(t) = \int_0^t \lambda_1(s)\,ds
$$

$$
\Lambda_1(t) = -\frac14\ln(1+t^2) + \frac{i}{2}\arctan t
$$

$$
\Lambda_2(t) = \overline{\Lambda_1(t)}
$$

$$
\Lambda_2(t) = -\frac14\ln(1+t^2) - \frac{i}{2}\arctan t
$$

Les vecteurs $\binom{1}{-i}$ et $\binom{1}{i}$ forment une base de $\mathbb{C}^2$, donc $X_1, X_2$ sont deux solutions indépendantes ; l'espace des solutions de $(E_1)$ étant de dimension 2 (Q1) :

$$
\boxed{\text{Base des solutions sur } \mathbb{C} :\ (1+t^2)^{-1/4} e^{\frac{i}{2}\arctan t}\binom{1}{-i},\ (1+t^2)^{-1/4} e^{-\frac{i}{2}\arctan t}\binom{1}{i}}
$$

**Solution générale** : $X = \alpha X_1 + \beta X_2$ avec $\alpha, \beta \in \mathbb{C}$.

### Q28 (III.2.5)
#### Solution
$u(0) = \int_0^{+\infty} \frac{e^{-x}}{\sqrt{x}}\,dx$. Par le changement de variable $x = s^2$ ($dx = 2s\,ds$) :

$$u(0) = 2\int_0^{+\infty} e^{-s^2}\,ds$$

$$u(0) = 2\cdot\frac{\sqrt{\pi}}{2}$$

$$u(0) = \sqrt{\pi}$$

$$
v(0) = \int_0^{+\infty} \frac{e^{-x}}{\sqrt{x}}\sin(0)\,dx = 0
$$

La solution de $(E_1)$ telle que $X(0) = \binom{\sqrt{\pi}}{0}$ s'écrit $X = \alpha X_1 + \beta X_2$ (Q27) ; en $t = 0$ : $\alpha\binom{1}{-i} + \beta\binom{1}{i} = \binom{\sqrt{\pi}}{0}$, ce qui donne $\alpha + \beta = \sqrt{\pi}$ et $\alpha = \beta$, donc $\alpha = \beta = \sqrt{\pi}/2$. Avec $\theta = \frac12\arctan t$ :

$$
e^{i\theta}\binom{1}{-i} + e^{-i\theta}\binom{1}{i} = \binom{2\cos\theta}{2\sin\theta}
$$

$$
\boxed{u(t) = \sqrt{\pi}\,(1+t^2)^{-1/4}\cos\!\Big(\frac{\arctan t}{2}\Big)}
$$

$$
\boxed{v(t) = \sqrt{\pi}\,(1+t^2)^{-1/4}\sin\!\Big(\frac{\arctan t}{2}\Big)}
$$

## Bilan

- **Partie I (Q1–Q7).** Cauchy-Lipschitz linéaire : l'espace des solutions de $(E)$ est de dimension $n$, et $X \mapsto X(t_0)$ en est un isomorphisme sur $\mathbb{C}^n$ (Q1). Résultat-clé : si $A(t)V = \lambda(t)V$, les solutions de la forme $\alpha V$ sont les $c\,e^{\int\lambda}V$ (Q2), ce qui donne des bases explicites en I.3 (valeurs propres $1$ et $a-b$, hypothèse $a-b \neq 1$) et en I.4 (vecteurs $(1,1)^T$, $(\mu,-1)^T$, condition $\mu \neq -1$ pour $\lambda_1 \neq \lambda_2$) (Q3–Q7).
- **Partie II (Q8–Q18).** Norme subordonnée : axiomes des normes et sous-multiplicativité $N(AB) \leq N(A)N(B)$ (Q8–Q9). Pour $A$ constante : $X \in \mathcal{C}^{\infty}$, $X^{(k)} = A^k X$ (Q10), Taylor avec reste intégral (Q11), majoration du reste par $N(A)^{p+1}|t|^{p+1}/(p+1)! \to 0$, d'où $X(t) = \sum_k \frac{t^k}{k!}A^k X_0 = e^{tA}X_0$, série entière de rayon $+\infty$ (Q12). Exemple $n = 4$ : $P_A = X(X-1)^3$, reste de la division de $X^k$ par $P_A$ dans la base $1, X, X(X-1), X(X-1)^2$, Cayley-Hamilton : $A^k = A + (k-1)A(A-I_4) + \frac{(k-1)(k-2)}{2}A(A-I_4)^2$, puis $A(A-I_4) = E_{2,3}$ et $A(A-I_4)^2 = 0$, d'où $A^k = A + (k-1)E_{2,3}$ et $X(t) = (1, te^t, e^t, e^t-1)^T$ pour $X_0 = (1,0,1,0)^T$ (Q13–Q18).
- **Partie III (Q19–Q28).** Gauss sans coordonnées polaires : avec $F = I^2$ et $G$ de III.1.2, on a $F' + G' = 0$ (changement de variable $u = xt$) et $F + G = F(0) + G(0) = \pi/4$ ; comme $G(x) \leq \frac{\pi}{4}e^{-x^2} \to 0$, on obtient $\lim F = \pi/4$ puis $\int_0^{+\infty} e^{-t^2}dt = \sqrt{\pi}/2$ (Q19–Q23). Les fonctions $u, v$ sont bien définies et $\mathcal{C}^1$ (convergence dominée par $e^{-x}/\sqrt{x}$ puis $\sqrt{x}e^{-x}$) ; une intégration par parties donne $v' - iu' = \frac{w}{2(1-it)}$, d'où $X = (u,v)^T$ résout $(E_1)$ avec la matrice $A(t)$ déterminée en Q25. Valeurs propres $\frac{-t\pm i}{2(1+t^2)}$, sous-espaces propres engendrés par $(1,\mp i)^T$ (Q26) ; base de solutions via Q2 (Q27) ; $u(0) = \sqrt{\pi}$ (changement $x = s^2$ et Q23), $v(0) = 0$, d'où $u(t) = \sqrt{\pi}(1+t^2)^{-1/4}\cos(\frac{\arctan t}{2})$ et $v(t) = \sqrt{\pi}(1+t^2)^{-1/4}\sin(\frac{\arctan t}{2})$ (Q28).
- **Limite de la source** : l'exposant ² de $F$ (III.1.2), illisible dans l'extraction texte, a été restauré — seule lecture cohérente avec III.1.3–III.1.5 ; signalé en Q20 et détaillé dans la revue. Aucune figure n'est requise par le sujet.

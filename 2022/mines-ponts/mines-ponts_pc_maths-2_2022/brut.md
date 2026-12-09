# Mines-Ponts PC — Maths 2 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Deuxième épreuve de mathématiques du concours Mines-Ponts, filière PC, session 2022 (durée 3 heures, calculatrice et tout dispositif électronique interdits). Le problème, intitulé « Le théorème matriciel de Kreiss », établit la **version de Spijker (1991) du théorème matriciel de Kreiss (1962)** : si les puissances d'une matrice $M \in M_n(\mathbb{C})$ sont bornées en norme d'opérateur ($M \in \mathcal{B}_n$), alors $b(M) \le e\,n\,b_0(M)$, avec

$b(M) = \sup_{k\in\mathbb{N}} \lVert M^k\rVert_{op}$

où $b_0(M) = \sup\{\phi_M(z) ; z \in \mathbb{C}\setminus\mathcal{D}\}$ ne fait intervenir que la résolvante $R_z(M) = (zI_n - M)^{-1}$ hors du disque unité $\mathcal{D}$. La constante $e\,n$ est asymptotiquement optimale.

**Découpage** — six parties, 20 questions :

- **Partie 1 (Q1–Q2)** : définition et propriétés de la norme d'opérateur $\lVert M\rVert_{op} = \max_{X\in\Sigma_n}\lVert MX\rVert$, et lien avec les formes bilinéaires $\lvert X^T M Y\rvert$ ;
- **Partie 2 (Q3–Q4)** : l'ensemble $\mathcal{B}_n$ des matrices à puissances bornées ; le spectre est contenu dans $\mathcal{D}$, mais la réciproque est fausse (bloc de Jordan) ;
- **Partie 3 (Q5–Q10)** : la résolvante comme fraction rationnelle (propriété P), le développement en série de Neumann hors de $\mathcal{D}$, et la représentation intégrale (coefficients de Fourier) de $X^T M^k Y$ ;
- **Partie 4 (Q11–Q13)** : variation totale $V(f) = \int_{-\pi}^{\pi}\lvert f'\rvert$ et norme uniforme sur $\mathcal{C}^1([-\pi,\pi])$ ; inégalité de Bernstein $V(f) \le 2\max_y N(y)\,\lVert f\rVert_\infty$ par comptage des préimages ;
- **Partie 5 (Q14–Q17)** : pour une fraction rationnelle $F \in \mathcal{R}_n$ sans pôle sur le cercle unité, l'inégalité de Spijker $V(f) \le 2\pi n\,\lVert f\rVert_\infty$ avec $f(t) = F(e^{it})$ ;
- **Partie 6 (Q18–Q20)** : la preuve proprement dite, par interpolation de la résolvante par une fraction rationnelle $F_r$, intégration par parties et optimisation du paramètre $r$.

D'après l'énoncé, les parties 4 et 5 sont indépendantes des parties 1, 2 et 3 ; dans la partie 3, les questions 7 à 10 sont indépendantes des questions 5 et 6.

**Notions mobilisées** : norme euclidienne et norme d'opérateur, spectre, polynôme caractéristique, résolvante et série de Neumann, séries de Fourier, intégration par parties, variation totale, fractions rationnelles et pôles, inégalité $(1+1/p)^p \le e$.

**Difficulté et gestion du temps** : 3 h pour 20 questions. Les parties 1, 2 et 4 sont rapides (Q1–Q4, Q9, Q11, Q15 sont très guidées). La partie 3 demande du soin dans les justifications de convergence et d'interversion ; la partie 6 est la plus difficile, surtout Q20 où il faut optimiser en $r$. Questions abordables à ne pas laisser passer : Q1–Q4, Q8, Q9, Q11, Q13, Q15, Q17, Q19.

## Partie 1 — Norme d'opérateur sur $M_n(\mathbb{C})$

### Q1
#### Solution
La sphère unité $\Sigma_n$ est une partie fermée bornée de l'espace vectoriel de dimension finie $M_{n,1}(\mathbb{C})$, donc **compacte** ; l'application $X \mapsto \lVert MX\rVert$ est continue, donc elle atteint son maximum sur $\Sigma_n$. Ainsi

$$\lVert M\rVert_{op} = \max_{X\in\Sigma_n} \lVert MX\rVert$$

est bien défini.

Soit $X \in M_{n,1}(\mathbb{C})\setminus\{0\}$. Alors $X/\lVert X\rVert \in \Sigma_n$, donc

$$\begin{aligned}
\frac{\lVert MX\rVert}{\lVert X\rVert} &= \left\lVert M\frac{X}{\lVert X\rVert}\right\rVert\\
&\le \lVert M\rVert_{op}.
\end{aligned}$$

Si $X_0 \in \Sigma_n$ réalise le maximum, on a égalité pour $X = X_0$. D'où

$$\boxed{\lVert M\rVert_{op} = \max_{X\in M_{n,1}(\mathbb{C})\setminus\{0\}} \frac{\lVert MX\rVert}{\lVert X\rVert}}$$

Pour la sous-multiplicativité, soit $X \in \Sigma_n$. Alors $\lVert MX\rVert \le \lVert M\rVert_{op}\lVert X\rVert = \lVert M\rVert_{op}$, puis

$$\begin{aligned}
\lVert M'MX\rVert &\le \lVert M'\rVert_{op}\lVert MX\rVert\\
&\le \lVert M'\rVert_{op}\lVert M\rVert_{op}.
\end{aligned}$$

En passant au maximum sur $X \in \Sigma_n$ :

$$\boxed{\lVert M'M\rVert_{op} \le \lVert M'\rVert_{op}\lVert M\rVert_{op}}$$

### Q2
#### Solution
Par l'inégalité de Cauchy–Schwarz appliquée aux composantes (sans conjugaison : $\lvert V^TU\rvert \le \sum_i \lvert V_i\rvert\lvert U_i\rvert \le \lVert V\rVert\lVert U\rVert$), on a pour tout $V \in \Sigma_n$ :

$$\lvert V^TU\rvert \le \lVert U\rVert.$$

Si $U \neq 0$, le vecteur $V = \overline{U}/\lVert U\rVert$ appartient à $\Sigma_n$ et donne $V^TU = \sum_i \overline{U_i}U_i/\lVert U\rVert = \lVert U\rVert$. Si $U = 0$, le maximum est $0 = \lVert U\rVert$. Donc

$$\boxed{\max_{V\in\Sigma_n} \lvert V^TU\rvert = \lVert U\rVert}$$

Appliquons ce résultat à $U = MY$ : pour $Y$ fixé,

$$\begin{aligned}
\max_{X\in\Sigma_n} \lvert X^TMY\rvert &= \max_{X\in\Sigma_n} \lvert X^T(MY)\rvert\\
&= \lVert MY\rVert.
\end{aligned}$$

Puis en maximisant en $Y \in \Sigma_n$ et en utilisant Q1 :

$$\begin{aligned}
\max_{(X,Y)\in\Sigma_n\times\Sigma_n} \lvert X^TMY\rvert &= \max_{Y\in\Sigma_n}\lVert MY\rVert\\
&= \boxed{\lVert M\rVert_{op}}
\end{aligned}$$

## Partie 2 — L'ensemble $\mathcal{B}_n$

### Q3
#### Solution
Soit $M \in \mathcal{B}_n$ et $X \in M_{n,1}(\mathbb{C})$. Par définition de la norme d'opérateur (Q1),

$$\begin{aligned}
\lVert M^k X\rVert &\le \lVert M^k\rVert_{op}\lVert X\rVert\\
&\le b(M)\,\lVert X\rVert
\end{aligned}$$

pour tout $k \in \mathbb{N}$, puisque $b(M) = \sup_k \lVert M^k\rVert_{op} < +\infty$. La suite $(\lVert M^kX\rVert)_{k\in\mathbb{N}}$ est donc bornée, et la suite $(M^kX)_{k\in\mathbb{N}}$ l'est aussi.

Si $\lambda \in \sigma(M)$ et si $X$ est un vecteur propre associé ($X \neq 0$, $MX = \lambda X$), alors, pour tout $k \in \mathbb{N}$,

$\boxed{M^kX = \lambda^k X}$

D'après ce qui précède, $\lvert\lambda\rvert^k\lVert X\rVert = \lVert M^kX\rVert \le b(M)\lVert X\rVert$ pour tout $k$, donc $\lvert\lambda\rvert^k \le b(M)$ pour tout $k$. Si $\lvert\lambda\rvert > 1$, le membre de gauche tend vers $+\infty$ : contradiction. Donc $\lvert\lambda\rvert \le 1$, ce qui prouve

$$\boxed{\sigma(M) \subset \mathcal{D}}$$

### Q4
#### Solution
Prenons le bloc de Jordan $J = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ et posons, pour $n \ge 2$,

$$M = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix} \oplus 0_{n-2}.$$

$M$ est triangulaire supérieure et $\sigma(M) = \{0,1\} \subset \mathcal{D}$. Par récurrence,

$$M^k = \begin{pmatrix} 1 & k \\ 0 & 1 \end{pmatrix} \oplus 0_{n-2}.$$

En notant $e_2$ le deuxième vecteur de la base canonique, $M^k e_2$ a pour coordonnées $(k,1,0,\dots,0)$, de norme $\sqrt{1+k^2}$, qui tend vers $+\infty$ quand $k \to \infty$, donc

$\lVert M^k\rVert_{op} \ge \lVert M^k e_2\rVert$

La suite $(\lVert M^k\rVert_{op})_{k\in\mathbb{N}}$ n'est pas bornée : **$M \notin \mathcal{B}_n$**, bien que $\sigma(M) \subset \mathcal{D}$.

## Partie 3 — Résolvante d'un élément de $M_n(\mathbb{C})$

### Q5
#### Solution
**Cas diagonal.** Soit $D = \mathrm{diag}(\lambda_1,\dots,\lambda_n)$. Alors $R_z(D) = \mathrm{diag}\bigl(1/(z-\lambda_1),\dots,1/(z-\lambda_n)\bigr)$ et $\chi_D(z) = \prod_{j=1}^n (z-\lambda_j)$. Pour $z \notin \sigma(D)$ :

$$\begin{aligned}
(R_z(D))_{i,i} &= \frac{1}{z-\lambda_i}\\
&= \frac{\prod_{j\neq i}(z-\lambda_j)}{\chi_D(z)},
\end{aligned}$$

et $(R_z(D))_{i,j} = 0$ si $i \neq j$. Le numérateur $\prod_{j\neq i}(z-\lambda_j)$ est dans $\mathbb{C}_{n-1}[X]$ : **les matrices diagonales vérifient P**.

**Cas diagonalisable.** Si $M = PDP^{-1}$ avec $D$ diagonale, alors $R_z(M) = P R_z(D) P^{-1}$ et $\chi_M = \chi_D$. Donc

$$\begin{aligned}
(R_z(M))_{i,j} &= \sum_{k=1}^n P_{i,k}(P^{-1})_{k,j}\frac{1}{z-\lambda_k}\\
&= \frac{1}{\chi_M(z)}\sum_{k=1}^n P_{i,k}(P^{-1})_{k,j}\prod_{l\neq k}(z-\lambda_l).
\end{aligned}$$

Le numérateur est une combinaison de polynômes de degré $\le n-1$, donc est dans $\mathbb{C}_{n-1}[X]$. **Toute matrice diagonalisable vérifie P.**

### Q6
#### Solution
On écrit, pour $z \in \mathbb{C}\setminus\sigma(M)$,

$$X^T R_z(M) Y = \sum_{i=1}^n\sum_{j=1}^n x_i y_j (R_z(M))_{i,j}.$$

D'après P (admise pour toute matrice), $(R_z(M))_{i,j} = P_{M,i,j}(z)/\chi_M(z)$ avec $P_{M,i,j} \in \mathbb{C}_{n-1}[X]$. Donc

$\boxed{X^T R_z(M) Y = \frac{P_{M,X,Y}(z)}{\chi_M(z)}}$

avec $P_{M,X,Y} = \sum_{i,j} x_i y_j P_{M,i,j}$, élément de $\mathbb{C}_{n-1}[X]$.

### Q7
#### Solution
Soit $z \in \mathbb{C}\setminus\mathcal{D}$, c'est-à-dire $\lvert z\rvert > 1$. On a

$$\begin{aligned}
\sum_{j=0}^{+\infty} \left\lVert \frac{M^j}{z^{j+1}}\right\rVert_{op} &\le \sum_{j=0}^{+\infty} \frac{b(M)}{\lvert z\rvert^{j+1}}\\
&= \frac{b(M)}{\lvert z\rvert-1}
\end{aligned}$$

fini car $\lvert z\rvert > 1$.

La série $\sum_j M^j/z^{j+1}$ est donc absolument convergente dans l'espace vectoriel normé de dimension finie $(M_n(\mathbb{C}),\lVert\cdot\rVert_{op})$ ; d'après le fait admis, elle converge. Notons $S$ sa somme.

Pour $m \in \mathbb{N}$, le produit télescopique donne

$$\boxed{(zI_n - M)\sum_{j=0}^{m} \frac{M^j}{z^{j+1}} = I_n - \frac{M^{m+1}}{z^{m+1}}}$$

En effet, $(zI_n-M)M^j = zM^j - M^{j+1}$, d'où $\sum_{j=0}^m (M^j/z^j - M^{j+1}/z^{j+1}) = I_n - M^{m+1}/z^{m+1}$. Or

$$\left\lVert \frac{M^{m+1}}{z^{m+1}}\right\rVert_{op} \le \frac{b(M)}{\lvert z\rvert^{m+1}} \xrightarrow[m\to\infty]{} 0.$$

En passant à la limite dans le produit (continuité de la multiplication matricielle), on obtient $(zI_n - M)S = I_n$. Comme $z \notin \sigma(M)$, la matrice $zI_n - M$ est inversible, donc $S = (zI_n-M)^{-1}$ :

$$\boxed{R_z(M) = \sum_{j=0}^{+\infty} \frac{M^j}{z^{j+1}}}$$

### Q8
#### Solution
D'après Q7 et la sous-multiplicativité (Q1), pour $z \notin \mathcal{D}$ :

$$\begin{aligned}
\lVert R_z(M)\rVert_{op} &\le \sum_{j=0}^{+\infty} \frac{\lVert M^j\rVert_{op}}{\lvert z\rvert^{j+1}}\\
&\le \sum_{j=0}^{+\infty} \frac{b(M)}{\lvert z\rvert^{j+1}}\\
&= \frac{b(M)}{\lvert z\rvert-1}.
\end{aligned}$$

En multipliant par $(\lvert z\rvert - 1) > 0$ et en posant $\phi_M(z) = (\lvert z\rvert-1)\lVert R_z(M)\rVert_{op}$, on obtient l'inégalité (1), valable pour tout $M\in\mathcal{B}_n$ et tout $z\in\mathbb{C}\setminus\mathcal{D}$ :

$\boxed{\phi_M(z) \le b(M)}$

### Q9
#### Solution
Comme $\sum_j \lvert c_j\rvert$ converge et que $\lvert c_j e^{-i(j+1)t}\rvert = \lvert c_j\rvert$, la série définissant $u$ converge **normalement** (donc uniformément) sur $\mathbb{R}$ (critère de Weierstrass). Chaque terme est continu, donc **$u$ est continue** sur $\mathbb{R}$ (et $2\pi$-périodique).

La convergence uniforme autorise l'intégration terme à terme. Pour $k \in \mathbb{N}$ :

$$\frac{1}{2\pi}\int_{-\pi}^{\pi} u(t)e^{i(k+1)t}\,dt = \sum_{j=0}^{+\infty} c_j \frac{1}{2\pi}\int_{-\pi}^{\pi} e^{i(k-j)t}\,dt.$$

Or, pour $j,k \in \mathbb{N}$, $\frac{1}{2\pi}\int_{-\pi}^{\pi} e^{i(k-j)t}\,dt$ vaut $1$ si $j = k$ et $0$ sinon. D'où

$$\boxed{\frac{1}{2\pi}\int_{-\pi}^{\pi} u(t)e^{i(k+1)t}\,dt = c_k}$$

### Q10
#### Solution
Soit $r > 1$. Pour tout $t \in \mathbb{R}$, $\lvert re^{it}\rvert = r > 1$, donc Q7 s'applique en $z = re^{it}$ :

$$R_{re^{it}}(M) = \sum_{j=0}^{+\infty} \frac{M^j}{r^{j+1} e^{i(j+1)t}}.$$

En multipliant à gauche par $X^T$ et à droite par $Y$ :

$X^T R_{re^{it}}(M) Y = \sum_{j=0}^{+\infty} c_j e^{-i(j+1)t}$

avec

$\boxed{c_j = \frac{X^T M^j Y}{r^{j+1}}}$

Vérifions la convergence absolue :

$$\begin{aligned}
\lvert c_j\rvert &\le \frac{\lVert X\rVert\lVert M^j\rVert_{op}\lVert Y\rVert}{r^{j+1}}\\
&\le \frac{b(M)\lVert X\rVert\lVert Y\rVert}{r^{j+1}}
\end{aligned}$$

d'où $\sum_{j\ge0}\lvert c_j\rvert \le \frac{b(M)\lVert X\rVert\lVert Y\rVert}{r-1}$, quantité finie : la série converge absolument.

Posons $u(t) = X^T R_{re^{it}}(M)Y = \textstyle\sum_j c_j e^{-i(j+1)t}$. D'après Q9, pour $k \in \mathbb{N}$, $c_k = \frac{1}{2\pi}\int_{-\pi}^{\pi} u(t)e^{i(k+1)t}\,dt$. Comme $c_k = X^TM^kY/r^{k+1}$, on obtient l'expression intégrale :

$$\boxed{X^T M^k Y = \frac{r^{k+1}}{2\pi}\int_{-\pi}^{\pi} X^T R_{re^{it}}(M)Y\, e^{i(k+1)t}\,dt}$$

## Partie 4 — Variation totale et norme uniforme

### Q11
#### Solution
Considérons, pour $m \in \mathbb{N}^*$, la fonction $f_m : t \mapsto \sin(mt)$, qui est de classe $\mathcal{C}^1$. On a $\lVert f_m\rVert_\infty = 1$ et

$$\begin{aligned}
V(f_m) &= \int_{-\pi}^{\pi} \lvert m\cos(mt)\rvert\,dt\\
&= m\int_{-\pi}^{\pi}\lvert\cos(mt)\rvert\,dt\\
&= 4m,
\end{aligned}$$

car $\int_{-\pi}^{\pi}\lvert\cos(mt)\rvert\,dt = \frac{1}{m}\int_{-m\pi}^{m\pi}\lvert\cos s\rvert\,ds = \frac{1}{m}\times 2m\times 2 = 4$. Ainsi $V(f_m)/\lVert f_m\rVert_\infty = 4m \to +\infty$ : s'il existait $C > 0$ tel que $V(f) \le C\lVert f\rVert_\infty$ pour tout $f$, on aurait $4m \le C$ pour tout $m$, absurde. **Il n'existe pas de tel élément $C$ de $\mathbb{R}_+^*$.**

### Q12
#### Solution
Sur chaque intervalle $[t_j, t_{j+1}]$, la fonction $f'$ est continue et ne s'annule pas sur l'ouvert $]t_j, t_{j+1}[$ (les zéros de $f'$ dans $]-\pi,\pi[$ sont exactement les $t_i$). Par le théorème des valeurs intermédiaires, $f'$ garde un **signe constant** sur $]t_j,t_{j+1}[$, donc $f$ est strictement monotone sur $[t_j,t_{j+1}]$. Alors

$$\begin{aligned}
\int_{t_j}^{t_{j+1}} \lvert f'(s)\rvert\,ds &= \left\lvert \int_{t_j}^{t_{j+1}} f'(s)\,ds \right\rvert\\
&= \lvert f(t_{j+1}) - f(t_j)\rvert.
\end{aligned}$$

Les intervalles $[t_j,t_{j+1}]$, $j = 0,\dots,\ell$, partitionnent $[-\pi,\pi]$, donc en sommant :

$$\boxed{V(f) = \sum_{j=0}^{\ell} \lvert f(t_{j+1}) - f(t_j)\rvert}$$

Soit $\psi_j$ l'indicatrice de l'intervalle d'extrémités $f(t_j)$ et $f(t_{j+1})$ (convention $[f(t_j),f(t_{j+1})[$, les extrémités étant de mesure nulle). Alors

$$\int_{\mathbb{R}} \psi_j(y)\,dy = \lvert f(t_{j+1}) - f(t_j)\rvert,$$

et comme $\lvert f\rvert \le \lVert f\rVert_\infty$, le support de $\psi_j$ est contenu dans $[-\lVert f\rVert_\infty,\lVert f\rVert_\infty]$. Par conséquent :

$$\boxed{V(f) = \int_{-\lVert f\rVert_\infty}^{\lVert f\rVert_\infty} \sum_{j=0}^{\ell} \psi_j(y)\,dy}$$

### Q13
#### Solution
Les intervalles $[t_j, t_{j+1}[$, $j = 0,\dots,\ell$, forment une partition de $[-\pi,\pi[$. Sur chacun, $f$ est strictement monotone (Q12), donc l'équation $f(t) = y$ y admet **au plus une** solution. Ainsi $f^{-1}(\{y\})\cap[-\pi,\pi[$ est fini et

$$\boxed{N(y) \le \ell+1}$$

De plus, $y$ admet un antécédent dans $[t_j,t_{j+1}[$ si et seulement si $y$ appartient à l'intervalle image $f([t_j,t_{j+1}[)$, c'est-à-dire si et seulement si $\psi_j(y) = 1$ (les conventions de bornes semi-ouvertes rendent le décompte exact). D'où

$$\boxed{N(y) = \sum_{j=0}^{\ell} \psi_j(y)}$$

En reportant dans l'expression de Q12 :

$V(f) = \int_{-\lVert f\rVert_\infty}^{\lVert f\rVert_\infty} N(y)\,dy$

Comme $N(y) \le \max_{y'\in\mathbb{R}} N(y')$ pour tout $y$ (ce maximum existe car $N(y) = 0$ hors de l'image de $f$ et $N \le \ell+1$), on obtient l'inégalité (2) :

$$\boxed{V(f) \le 2\max\{N(y) ; y\in\mathbb{R}\}\,\lVert f\rVert_\infty}$$

## Partie 5 — L'inégalité de Spijker

### Q14
#### Solution
Pour $z = e^{it}$ sur le cercle unité, on définit les polynômes « réfléchis-conjugués »

$$\begin{aligned}
P^*(X) &= X^n\overline{P}(1/X)\\
Q^*(X) &= X^n\overline{Q}(1/X),
\end{aligned}$$

où $\overline{P}$ désigne le polynôme dont les coefficients sont les conjugués de ceux de $P$. Ce sont des éléments de $\mathbb{C}_n[X]$, et pour $\lvert z\rvert = 1$ : $P^*(z) = z^n\overline{P(z)}$ et $Q^*(z) = z^n\overline{Q(z)}$, donc $Q(z)Q^*(z) = z^n\lvert Q(z)\rvert^2 \neq 0$ puisque $Q$ ne s'annule pas sur $\mathcal{U}$.

Par la formule d'Euler pour la partie réelle, $\mathrm{Re}(w) = (w+\overline{w})/2$, appliquée à $w = e^{-iu}F(e^{it})$, la condition $f_u(t) = y$ équivaut à

$e^{-iu}\frac{P(z)}{Q(z)} + e^{iu}\frac{\overline{P(z)}}{\overline{Q(z)}} = 2y$

En multipliant par $Q(z)\overline{Q(z)} \neq 0$, puis par $z^n$, cette condition équivaut à $S(e^{it}) = 0$ avec

$\boxed{S(X) = e^{-iu}P(X)Q^*(X) + e^{iu}P^*(X)Q(X) - 2y\,Q(X)Q^*(X)}$

C'est un élément de $\mathbb{C}_{2n}[X]$.

Si $S$ était le polynôme nul, on aurait $S(e^{it}) = 0$ pour tout $t$, donc $f_u(t) = y$ pour tout $t$ (car $Q(e^{it})\neq 0$) : $f_u$ serait constante, contraire à l'hypothèse. Donc $S \not\equiv 0$, et $S$ admet au plus $\deg S \le 2n$ racines. Les $t \in [-\pi,\pi[$ tels que $S(e^{it}) = 0$ sont donc en nombre fini, au plus $2n$ :

$$\boxed{\mathrm{Card}\bigl(f_u^{-1}(\{y\})\cap[-\pi,\pi[\bigr) \le 2n}$$

### Q15
#### Solution
La fonction $\lvert\cos\rvert$ est $\pi$-périodique, donc $2\pi$-périodique ; par le changement de variable $v = u - \omega$, l'intégrale sur l'intervalle translaté $[\omega-\pi,\omega+\pi]$ (de longueur $2\pi$) vaut

$$\begin{aligned}
\int_{-\pi}^{\pi}\lvert\cos(u-\omega)\rvert\,du &= \int_{-\pi}^{\pi}\lvert\cos v\rvert\,dv\\
&= 2\int_{-\pi/2}^{\pi/2}\cos v\,dv\\
&= 4.
\end{aligned}$$

Pour tout $\omega\in\mathbb{R}$ :

$\boxed{\int_{-\pi}^{\pi}\lvert\cos(u-\omega)\rvert\,du = 4}$

Soit $(a,b) \in \mathbb{R}^2$. Si $(a,b) = (0,0)$, les deux membres sont nuls. Sinon, il existe $\omega \in \mathbb{R}$ tel que $\cos\omega = a/\sqrt{a^2+b^2}$ et $\sin\omega = b/\sqrt{a^2+b^2}$, d'où

$$a\cos u + b\sin u = \sqrt{a^2+b^2}\,\cos(u-\omega).$$

D'après le premier résultat :

$$\boxed{\int_{-\pi}^{\pi}\lvert a\cos u + b\sin u\rvert\,du = 4\sqrt{a^2+b^2}}$$

### Q16
#### Solution
On a $f_u(t) = g(t)\cos u + h(t)\sin u$, donc en dérivant par rapport à $t$ :

$$f_u'(t) = g'(t)\cos u + h'(t)\sin u.$$

Pour $t$ fixé, appliquons Q15 avec $a = g'(t)$ et $b = h'(t)$ (intégration en $u$) :

$$\begin{aligned}
\int_{-\pi}^{\pi}\lvert f_u'(t)\rvert\,du &= 4\sqrt{g'(t)^2 + h'(t)^2}\\
&= 4\lvert f'(t)\rvert,
\end{aligned}$$

car $f' = g' + ih'$ donc $\lvert f'\rvert = \sqrt{g'^2+h'^2}$. En intégrant en $t$ :

$\boxed{\int_{-\pi}^{\pi}\int_{-\pi}^{\pi}\lvert f_u'(t)\rvert\,du\,dt = 4V(f)}$

### Q17
#### Solution
Soit $u \in [-\pi,\pi]$. Si $f_u$ n'est pas constante, l'ensemble des zéros de $f_u'$ dans $]-\pi,\pi[$ est fini (fait admis), donc les résultats de Q12–Q13 s'appliquent à $f_u$ (fonction $\mathcal{C}^1$ à valeurs réelles). Notons $N_u(y) = \mathrm{Card}(f_u^{-1}(\{y\})\cap[-\pi,\pi[)$. D'après Q14, $N_u(y) \le 2n$ pour tout $y$, et l'on a $\lVert f_u\rVert_\infty \le \lVert f\rVert_\infty$ car $\lvert f_u(t)\rvert = \lvert\mathrm{Re}(e^{-iu}f(t))\rvert \le \lvert f(t)\rvert$. L'inégalité (2) appliquée à $f_u$ donne alors

$$\begin{aligned}
V(f_u) &\le 2\max_y N_u(y)\,\lVert f_u\rVert_\infty\\
&\le 4n\lVert f\rVert_\infty.
\end{aligned}$$

Si $f_u$ est constante, $V(f_u) = 0$ et la même majoration est vraie. Ainsi, pour tout $u \in [-\pi,\pi]$ :

$$V(f_u) \le 4n\lVert f\rVert_\infty.$$

D'après l'égalité de Fubini admise et Q16 :

$$\begin{aligned}
4V(f) &= \int_{-\pi}^{\pi}\int_{-\pi}^{\pi}\lvert f_u'(t)\rvert\,du\,dt\\
&= \int_{-\pi}^{\pi} V(f_u)\,du\\
&\le 2\pi \times 4n\lVert f\rVert_\infty.
\end{aligned}$$

On en déduit l'inégalité (3) :

$$\boxed{V(f) \le 2\pi n\,\lVert f\rVert_\infty}$$

## Partie 6 — La version de Spijker du théorème matriciel de Kreiss

### Q18
#### Solution
Posons, pour $z \in \mathbb{C}$ tel que $rz \notin \sigma(M)$,

$$F_r(z) = X^T R_{rz}(M) Y.$$

D'après Q6 appliqué en $w = rz$, $F_r(z) = P_{M,X,Y}(rz)/\chi_M(rz)$. Définissons

$$\begin{aligned}
\tilde{Q}(z) &= \frac{\chi_M(rz)}{r^n}\\
\tilde{P}(z) &= \frac{P_{M,X,Y}(rz)}{r^n}.
\end{aligned}$$

$\tilde{Q}$ est unitaire de degré $n$ et $\tilde{P} \in \mathbb{C}_n[X]$, donc $F_r = \tilde{P}/\tilde{Q} \in \mathcal{R}_n$. Les pôles de $F_r$ sont des racines de $\tilde{Q}$, c'est-à-dire des $\lambda/r$ avec $\lambda \in \sigma(M)$ ; comme $M \in \mathcal{B}_n$, Q3 donne $\sigma(M) \subset \mathcal{D}$, donc **tous les pôles de $F_r$ sont dans $\mathcal{D}_{1/r}$** (en particulier aucun sur $\mathcal{U}$).

**Propriété (ii).** C'est exactement Q10 avec $u(t) = X^T R_{re^{it}}(M)Y = F_r(e^{it})$ :

Pour tout $k\in\mathbb{N}$ :

$\boxed{X^T M^k Y = \frac{r^{k+1}}{2\pi}\int_{-\pi}^{\pi} F_r(e^{it})\, e^{i(k+1)t}\,dt}$

**Propriété (i).** Soit $z \in \mathbb{C}\setminus\mathcal{D}_{1/r}$, c'est-à-dire $\lvert z\rvert > 1/r$, de sorte que $\lvert rz\rvert > 1$ et $rz \notin \mathcal{D}$. Par définition de $b_0(M)$,

$$\begin{aligned}
\phi_M(rz) &= (r\lvert z\rvert - 1)\lVert R_{rz}(M)\rVert_{op}\\
&\le b_0(M).
\end{aligned}$$

Comme $X,Y \in \Sigma_n$, Q2 donne $\lvert X^T R_{rz}(M)Y\rvert \le \lVert R_{rz}(M)\rVert_{op}$, donc

Pour tout $z\in\mathbb{C}\setminus\mathcal{D}_{1/r}$ :

$\boxed{\lvert F_r(z)\rvert \le \frac{b_0(M)}{r\lvert z\rvert - 1}}$

### Q19
#### Solution
Posons $f(t) = F_r(e^{it})$ pour $t \in [-\pi,\pi]$. Les pôles de $F_r$ étant dans $\mathcal{D}_{1/r}$ avec $1/r < 1$, $f$ est de classe $\mathcal{C}^1$ et $2\pi$-périodique ; de plus $F_r \in \mathcal{R}_n$, donc l'inégalité (3) de Q17 s'applique à $f$.

Partons de Q18 (ii) et intégrons par parties, avec $v(t) = e^{i(k+1)t}/(i(k+1))$ :

$$\int_{-\pi}^{\pi} f(t)e^{i(k+1)t}\,dt = \Bigl[f(t)v(t)\Bigr]_{-\pi}^{\pi} - \int_{-\pi}^{\pi} f'(t)v(t)\,dt.$$

Le terme de bord est nul car $f(\pi) = f(-\pi)$ et $e^{i(k+1)\pi} = e^{-i(k+1)\pi} = (-1)^{k+1}$. Il reste

$$\begin{aligned}
\left\lvert \int_{-\pi}^{\pi} f(t)e^{i(k+1)t}\,dt\right\rvert &\le \frac{1}{k+1}\int_{-\pi}^{\pi}\lvert f'(t)\rvert\,dt\\
&= \frac{V(f)}{k+1}.
\end{aligned}$$

D'où

$$\lvert X^T M^k Y\rvert \le \frac{r^{k+1}}{2\pi}\times\frac{V(f)}{k+1}.$$

D'après (3) : $V(f) \le 2\pi n\lVert f\rVert_\infty$. D'après Q18 (i) appliquée sur le cercle unité ($\lvert z\rvert = 1 > 1/r$) : $\lVert f\rVert_\infty = \tfrac{\max}{t}\lvert F_r(e^{it})\rvert \le \frac{b_0(M)}{r-1}$. Par conséquent :

Pour tout $k\in\mathbb{N}$ :

$$\begin{aligned}
\lvert X^T M^k Y\rvert &\le \frac{r^{k+1}}{2\pi(k+1)}\times 2\pi n\times\frac{b_0(M)}{r-1}\\
&= \boxed{\frac{r^{k+1}\,n\,b_0(M)}{(k+1)(r-1)}}
\end{aligned}$$

### Q20
#### Solution
D'après Q2, $\lVert M^k\rVert_{op} = \max_{(X,Y)\in\Sigma_n^2}\lvert X^T M^k Y\rvert$. La question 19 donne donc, pour tout $r > 1$ et tout $k \in \mathbb{N}$ :

$$\lVert M^k\rVert_{op} \le \frac{r^{k+1}\,n\,b_0(M)}{(k+1)(r-1)}.$$

Fixons $k$ et posons $m = k+1 \ge 1$. On optimise en $r$ la fonction $g : r \mapsto r^m/(r-1)$ sur $]1,+\infty[$. Sa dérivée est

$$g'(r) = \frac{r^{m-1}\bigl((m-1)r - m\bigr)}{(r-1)^2}.$$

- Si $m = 1$ ($k = 0$), $g$ est décroissante et $\inf_{r>1} g(r) = 1$.
- Si $m \ge 2$, le minimum est atteint en $r_m = \frac{m}{m-1}$ et vaut

$$\begin{aligned}
\frac{r_m^m}{r_m-1} &= \frac{m^m}{(m-1)^{m-1}}\\
&= m\left(1+\frac{1}{m-1}\right)^{m-1}\\
&\le e\,m,
\end{aligned}$$

grâce à l'inégalité classique $(1+1/p)^p \le e$ pour tout $p \ge 1$.

Dans les deux cas, $\inf_{r>1} \frac{r^m}{r-1} \le e\,m$, donc pour tout $k \in \mathbb{N}$ :

$$\begin{aligned}
\lVert M^k\rVert_{op} &\le \frac{n\,b_0(M)}{m}\times e\,m\\
&= e\,n\,b_0(M).
\end{aligned}$$

En passant au supremum sur $k \in \mathbb{N}$ (avec $b(M) = \sup_{k\in\mathbb{N}}\lVert M^k\rVert_{op}$), on obtient l'inégalité (4) :

$\boxed{b(M) \le e\,n\,b_0(M)}$

## Bilan

- **Norme d'opérateur (Q1–Q2)** : compacité de $\Sigma_n$ en dimension finie pour définir $\lVert M\rVert_{op}$ ; formule du max sur les vecteurs non nuls ; sous-multiplicativité. Formule-clé : $\lVert M\rVert_{op} = \max_{\Sigma_n^2}\lvert X^TMY\rvert$ (atteint par le conjugué dans le Cauchy–Schwarz sans conjugaison).
- **Puissances bornées (Q3–Q4)** : $M \in \mathcal{B}_n \Rightarrow \sigma(M) \subset \mathcal{D}$, mais la réciproque est fausse : le bloc de Jordan $\begin{pmatrix}1&1\\0&1\end{pmatrix}$ a un spectre dans $\mathcal{D}$ et des puissances non bornées.
- **Résolvante (Q5–Q10)** : propriété P (entrées de $R_z(M)$ = polynômes de degré $\le n-1$ sur $\chi_M$) ; série de Neumann $R_z(M) = \sum_j M^j/z^{j+1}$ pour $\lvert z\rvert > 1$ quand $M \in \mathcal{B}_n$, d'où $\phi_M(z) \le b(M)$ (Q8) ; formule de Fourier $X^TM^kY = \frac{r^{k+1}}{2\pi}\int_{-\pi}^{\pi} X^TR_{re^{it}}(M)Y\,e^{i(k+1)t}dt$ (Q10).
- **Variation totale (Q11–Q13)** : pas de constante $C$ telle que $V \le C\lVert\cdot\rVert_\infty$ sur $\mathcal{C}^1$ (suite $\sin(mt)$) ; si $f'$ a un nombre fini de zéros, $V(f) = \sum_j \lvert f(t_{j+1})-f(t_j)\rvert$ et $V(f) \le 2\max_y N(y)\,\lVert f\rVert_\infty$ (inégalité de Bernstein par comptage des préimages).
- **Fractions rationnelles (Q14–Q17)** : $f_u(t) = y \iff S(e^{it}) = 0$ avec $\deg S \le 2n$ (polynômes réfléchis-conjugués), donc au plus $2n$ préimages ; $\int_{-\pi}^{\pi}\lvert a\cos u + b\sin u\rvert du = 4\sqrt{a^2+b^2}$ ; inégalité de Spijker $V(f) \le 2\pi n\lVert f\rVert_\infty$.
- **Kreiss–Spijker (Q18–Q20)** : interpolation $F_r(z) = X^TR_{rz}(M)Y \in \mathcal{R}_n$ à pôles dans $\mathcal{D}_{1/r}$ ; intégration par parties périodique + (3) ; optimisation en $r = m/(m-1)$ donnant la constante $e$, d'où $b(M) \le e\,n\,b_0(M)$.

**Pré-requis à revoir** : compacité en dimension finie, normes matricielles et rayon spectral, série de Neumann, séries de Fourier et intégration terme à terme, intégration par parties sur une fonction périodique, inégalité $(1+1/p)^p \le e$.

**Questions classiques transposables** : Q2 (maximum d'une forme bilinéaire), Q7–Q8 (série de Neumann et borne de la résolvante), Q9–Q10 (coefficients de Fourier), Q13 (Bernstein par comptage), Q15 (intégrale de $\lvert a\cos+b\sin\rvert$), Q19 (intégration par parties périodique), Q20 (optimisation d'un paramètre auxiliaire).

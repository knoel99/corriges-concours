# Mines-Ponts MP — Maths 2 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | Claude Sonnet 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a48c6b39c7d5151371da658813b0577bf1bfee55#diff-f20c7aa703a61a9343b556111dd340de63fc376d639f89d298e9347e39e5d2a8) |

## Présentation du sujet

Le problème définit l'image d'une matrice symétrique réelle par une fonction scalaire : on applique la fonction aux valeurs propres dans une base orthonormée de vecteurs propres. Les 22 questions établissent que cette opération est bien définie, étudient sa continuité, puis caractérisent la convexité de sa trace.

On note $e_j$ la $j$-ième colonne de la base canonique. Pour tout $n$-uplet $a$, on pose $D(a)=\operatorname{Diag}(a_1,\ldots,a_n)$.

Lorsque les composantes de $a$ appartiennent à $I$, on note $\varphi(a)$ le tuple obtenu en appliquant $\varphi$ à chaque composante.

## Partie I — Matrices de permutations

### Q1
#### Solution

La $j$-ième colonne de $\omega(\sigma)$ est $e_{\sigma(j)}$. Par conséquent,
$$\begin{aligned}
\omega(\sigma)\omega(\sigma')e_j
&=e_{\sigma(\sigma'(j))}\\
&=\omega(\sigma\circ\sigma')e_j.
\end{aligned}$$
Les deux matrices coïncident sur une base, donc
$$\boxed{\omega(\sigma\circ\sigma')=\omega(\sigma)\omega(\sigma')}$$

### Q2
#### Solution

Les colonnes de $\omega(\sigma)$ sont les vecteurs de la base canonique pris dans un autre ordre, puisque $\sigma$ est bijective. Elles forment une base orthonormée, donc $\omega(\sigma)^\top\omega(\sigma)=I_n$. Ainsi,
$$\boxed{\omega(B_n)\subset O_n(\mathbb R)}$$

### Q3
#### Solution

Posons $d\circ\sigma=(d_{\sigma(j)})_{1\le j\le n}$. Le produit $D(d)\omega(\sigma)$ envoie $e_j$ sur $d_{\sigma(j)}e_{\sigma(j)}$. Le produit $\omega(\sigma)D(d\circ\sigma)$ a la même action sur $e_j$, d'où
$$\boxed{D(d)\omega(\sigma)=\omega(\sigma)D(d\circ\sigma)}$$

### Q4
#### Solution

Écrivons $D=D(d)$ et $D'=D(d')$. Pour $M=\omega(\sigma)$, Q2 et Q3 donnent
$$M^\top D M=D(d\circ\sigma).$$
Ainsi, (ii) implique que $d'$ est un réordonnement de $d$, donc (i).

Réciproquement, supposons (i). Pour chaque valeur diagonale $a$, les ensembles $\{j:d'_j=a\}$ et $\{i:d_i=a\}$ ont même cardinal. Choisissons une bijection du premier sur le second.

La réunion de ces bijections définit une permutation $\sigma$ de tous les indices, vérifiant $d'_j=d_{\sigma(j)}$ pour tout $j$. La formule précédente donne (ii) avec $M=\omega(\sigma)$. **Les deux conditions sont équivalentes.**

## Partie II — Fonctions de matrices symétriques

### Q5
#### Solution

Par le théorème spectral réel, il existe une matrice orthogonale $V$ dont les colonnes sont des vecteurs propres de $S$ et telle que $V^\top S V=D(s)$. Les $s_i$ appartiennent à $I$ par définition de $S_n(I)$.

Avec $\Omega=V^\top$, on obtient
$$\boxed{S=\Omega^\top D(s)\Omega}$$

### Q6
#### Solution

Soient $a_1,\ldots,a_r$ les valeurs **distinctes** parmi les $s_i$. Le polynôme de Lagrange
$$P(T)=\sum_{\ell=1}^r f(a_\ell)
\prod_{\substack{1\le m\le r\\m\ne\ell}}
\frac{T-a_m}{a_\ell-a_m}$$
vérifie $P(a_\ell)=f(a_\ell)$ pour tout $\ell$, le produit vide valant $1$. Ainsi, **$P(s_i)=f(s_i)$ pour tout $i$**.

### Q7
#### Solution

Les deux diagonales étant semblables à $S$, leurs ensembles de valeurs diagonales sont tous deux $\operatorname{Sp}(S)$. Prenons un polynôme $P$ coïncidant avec $f$ sur ce spectre, comme en Q6. La conjugaison commute aux puissances, donc à l'évaluation polynomiale :
$$\begin{aligned}
P(S)&=\Omega^\top P(D(s))\Omega\\
&=\Omega^\top D(f(s))\Omega.
\end{aligned}$$
Le même calcul avec la seconde diagonalisation donne
$$\boxed{(\Omega')^\top D(f(s'))\Omega'=\Omega^\top D(f(s))\Omega}$$
Cette dernière matrice est **symétrique réelle**, car $D(f(s))$ est symétrique réelle.

### Q8
#### Solution

Fixons une diagonalisation de $S$. Pour deux fonctions $\varphi,\psi$ et deux scalaires $a,b$, la linéarité coefficient par coefficient sur la diagonale donne
$$u(a\varphi+b\psi)(S)=a\,u(\varphi)(S)+b\,u(\psi)(S).$$
Ainsi **$u$ est linéaire**, et **$v$ est linéaire** par linéarité de la trace. L'invariance de la trace par similitude donne en outre
$$v(\varphi)(S)=\sum_{i=1}^n\varphi(s_i).$$
La matrice $xI_n$ étant déjà diagonale, on a
$$\boxed{u(\varphi)(xI_n)=\varphi(x)I_n}$$

### Q9
#### Solution

Supposons $u(\varphi)=u(\psi)$. Pour tout $x\in I$, l'évaluation en $xI_n$ donne $\varphi(x)=\psi(x)$ par Q8. Donc **$u$ est injective**.

Pour $n=1$, identifions les matrices à leur unique coefficient. L'application $u$ est alors l'identité sur l'espace des fonctions de $I$ dans $\mathbb R$, donc elle est surjective.

Pour $n\ge2$, notons $H=\operatorname{Diag}(1,0,\ldots,0)$ et considérons l'application constante $S\mapsto H$. Sa valeur en $xI_n$ est non scalaire, ce que Q8 exclut pour les fonctions dans l'image de $u$. **L'application $u$ est surjective si et seulement si $n=1$.**

### Q10
#### Solution

Supposons que $f$ soit la restriction à $I$ d'un polynôme $P$. Ce polynôme coïncide avec $f$ sur le spectre de chaque $S\in S_n(I)$. Le calcul de Q7 donne donc $u(f)(S)=P(S)$ pour tout $S$.

Réciproquement, supposons qu'un même polynôme $P$ convienne pour tout $S$. Pour $x\in I$,
$$\begin{aligned}
f(x)I_n&=u(f)(xI_n)\\
&=P(xI_n)\\
&=P(x)I_n.
\end{aligned}$$
Ainsi **$f=P$ sur $I$ : la réciproque est vraie**.

### Q11
#### Solution

Posons $h_k=\varphi_k-\varphi$. Pour $S=\Omega^\top D(s)\Omega$ fixé, le maximum $m_k(S)=\max_i|h_k(s_i)|$ tend vers zéro par convergence simple sur l'ensemble fini des $s_i$. Pour chaque coefficient,
$$\begin{aligned}
|[u(h_k)(S)]_{ij}|
&\le m_k(S)\sum_{r=1}^n|\Omega_{ri}\Omega_{rj}|\\
&\le m_k(S),
\end{aligned}$$
par Cauchy-Schwarz sur deux colonnes unitaires de $\Omega$. De plus, Q8 donne $|v(h_k)(S)|\le n m_k(S)$. Par linéarité, **les limites simples sont respectivement $u(\varphi)$ et $v(\varphi)$**.

Si la convergence est uniforme sur $I$, le supremum $\sup_{x\in I}|h_k(x)|$ est fini à partir d'un certain rang et tend vers zéro. Il majore $m_k(S)$ pour toute matrice du domaine. **Les deux convergences sont alors uniformes sur $S_n(I)$.**

## Partie III — Norme et convexité

### Q12
#### Solution

Écrivons $S=\Omega^\top D(s)\Omega$. Pour $X\in\Sigma$, la colonne $Y=\Omega X$ est unitaire et
$$X^\top S X=\sum_{i=1}^n s_i y_i^2.$$
Les $y_i^2$ étant positifs ou nuls et de somme $1$, cette quantité appartient à $[\min_i s_i,\max_i s_i]$. Pour $X=\Omega^\top e_j$, elle vaut $s_j$. Les deux bornes sont donc atteintes :
$$\boxed{\min_{X\in\Sigma}X^\top S X=\min\operatorname{Sp}(S)}$$
$$\boxed{\max_{X\in\Sigma}X^\top S X=\max\operatorname{Sp}(S)}$$

### Q13
#### Solution

Pour $S$ symétrique, Q12 et le fait que $I$ soit un intervalle donnent le critère
$$S\in S_n(I)\quad\Longleftrightarrow\quad \forall X\in\Sigma,\ X^\top S X\in I.$$
En effet, dans le sens direct, $I$ contient le segment joignant les valeurs propres extrêmes ; dans le sens réciproque, on peut tester chaque vecteur propre unitaire. Pour $A,B\in S_n(I)$ et $t\in[0,1]$, on a
$$X^\top\big((1-t)A+tB\big)X=(1-t)X^\top AX+tX^\top BX.$$
Pour tout $X\in\Sigma$, le membre de droite est une combinaison convexe de deux éléments de l'intervalle $I$ (critère appliqué à $A$ et à $B$) : il appartient à $I$.

La matrice $(1-t)A+tB$ est symétrique, donc le critère donne $(1-t)A+tB\in S_n(I)$ : **$S_n(I)$ est convexe**.

Par Q12, $X^\top SX$ reste, pour $X\in\Sigma$, compris entre la plus petite et la plus grande valeur propre de $S$, et atteint ces deux valeurs. Le maximum de sa valeur absolue est donc le plus grand des modules de ces deux valeurs propres extrêmes, qui est aussi le plus grand module d'une valeur propre quelconque, c'est-à-dire $\rho(S)$ :
$$\boxed{\rho(S)=\max_{X\in\Sigma}|X^\top S X|}$$
Cette expression est positive ou nulle, absolument homogène et vérifie l'inégalité triangulaire par celle de la valeur absolue, suivie du passage au maximum. Enfin, si $\rho(S)=0$, toutes les valeurs propres de $S$ sont nulles ; le théorème spectral donne $S=0$. Ainsi **$\rho$ est une norme sur $S_n(\mathbb R)$**.

## Partie IV — Continuité des fonctions de matrices symétriques

### Q14
#### Solution

Chaque coefficient de $\chi(S)(T)=\det(TI_n-S)$ est polynomial en les coefficients de $S$, par développement du déterminant. Ces coefficients sont donc des fonctions continues de $S$ pour $\rho$, toutes les normes sur $S_n(\mathbb R)$ étant équivalentes.

Les polynômes obtenus appartiennent à l'espace de dimension finie $\mathbb R_n[T]$ des polynômes de degré au plus $n$. La continuité de leurs coordonnées dans la base des monômes donne **la continuité de $\chi$**, quelle que soit la norme choisie sur $\mathbb R[T]$ et restreinte à cet espace.

### Q15
#### Solution

La suite $(M_k)$, convergente, est bornée pour $\rho$. Or chaque composante de $\Lambda_k$ est de valeur absolue au plus $\rho(M_k)$.

La suite $(\Lambda_k)$ est donc bornée dans $\mathbb R^n$ et admet une sous-suite convergente par le théorème de Bolzano-Weierstrass. Les inégalités entre composantes consécutives passent à la limite : **la valeur d'adhérence obtenue est un $n$-uplet croissant**.

### Q16
#### Solution

Notons $\ell$ la limite de $(\Lambda_{\alpha(k)})$ ; elle est croissante. Par diagonalisation,
$$\chi(M_{\alpha(k)})(T)=\prod_{i=1}^n\big(T-\Lambda_{\alpha(k),i}\big).$$
Les coefficients du produit sont polynomiaux en les composantes du $n$-uplet et convergent donc vers ceux de $\prod_i(T-\ell_i)$. Par Q14, ils convergent aussi vers ceux de $\chi(M)$. Ainsi,
$$\chi(M)(T)=\prod_{i=1}^n(T-\ell_i).$$
Les $\ell_i$ sont donc les valeurs propres de $M$ avec leurs multiplicités. Comme elles sont rangées,
$$\boxed{\ell=\operatorname{Sp}_{\uparrow}(M)}$$

### Q17
#### Solution

Si $\Lambda_k$ ne tendait pas vers $\operatorname{Sp}_{\uparrow}(M)$, une sous-suite resterait à distance au moins $\varepsilon>0$ de ce point. Bornée d'après Q15, elle admettrait une sous-suite convergente, dont la limite serait $\operatorname{Sp}_{\uparrow}(M)$ par Q16 : contradiction.

Ainsi $\Lambda_k\to\operatorname{Sp}_{\uparrow}(M)$ pour toute suite $M_k\to M$. Le critère séquentiel donne **la continuité de $\operatorname{Sp}_{\uparrow}$ sur $S_n(\mathbb R)$**.

### Q18
#### Solution

L'application $V\mapsto V^\top V$ est continue, ses coefficients étant polynomiaux. L'image réciproque du fermé $\{I_n\}$ est donc un fermé : c'est $O_n(\mathbb R)$. Les colonnes d'une matrice orthogonale étant unitaires, chacun de ses coefficients est de valeur absolue au plus $1$. L'ensemble est donc borné. Fermé et borné dans $M_n(\mathbb R)$ de dimension finie, **$O_n(\mathbb R)$ est compact**.

### Q19
#### Solution

Soit $S_k\to S$ dans $S_n(I)$. Notons $\lambda_k$ et $\lambda$ leurs spectres croissants respectifs. Par Q17, $\lambda_k\to\lambda$, donc $\varphi(\lambda_k)\to\varphi(\lambda)$ composante par composante.

Choisissons $\Omega_k\in O_n(\mathbb R)$ telle que $S_k=\Omega_k^\top D(\lambda_k)\Omega_k$. De toute sous-suite de $(S_k)$, on peut extraire, par Q18, des indices $k_j$ tels que $\Omega_{k_j}\to\Omega\in O_n(\mathbb R)$. Par continuité des opérations matricielles,
$$S=\Omega^\top D(\lambda)\Omega.$$
Sur cette même extraction,
$$u(\varphi)(S_{k_j})\longrightarrow\Omega^\top D(\varphi(\lambda))\Omega.$$
Cette limite est $u(\varphi)(S)$ par Q7, quelle que soit la matrice $\Omega$ obtenue. Ainsi, de toute sous-suite de $\big(u(\varphi)(S_k)\big)$ on peut extraire une sous-suite qui converge vers $u(\varphi)(S)$.

Supposons que la suite entière ne converge pas vers $u(\varphi)(S)$. Il existe alors $\varepsilon>0$ et une sous-suite dont tous les termes sont à distance au moins $\varepsilon$ de $u(\varphi)(S)$. Aucune de ses sous-suites ne converge vers $u(\varphi)(S)$, ce qui contredit l'extraction précédente.

Donc $u(\varphi)(S_k)\to u(\varphi)(S)$. La trace étant continue, on en déduit que **$u(\varphi)$ et $v(\varphi)$ sont continues sur $S_n(I)$**.

## Partie V — Convexité des fonctions de matrices symétriques

### Q20
#### Solution

Écrivons $S=R^\top D(s)R$, avec $R$ orthogonale. Tout $U=\Omega^\top S\Omega$ s'écrit $U=Q^\top D(s)Q$ avec $Q=R\Omega$ orthogonale. On a
$$[U]_{kk}=\sum_{i=1}^n q_{ik}^2s_i.$$
La colonne $k$ de $Q$ est unitaire : cette somme est une combinaison convexe des $s_i$. Ainsi **$[U]_{kk}\in I$**. Par convexité de $f$, puis en utilisant que chaque ligne de $Q$ est unitaire,
$$\begin{aligned}
\sum_{k=1}^n f([U]_{kk})
&\le \sum_{i=1}^n f(s_i)\sum_{k=1}^n q_{ik}^2\\
&=\sum_{i=1}^n f(s_i).
\end{aligned}$$
Le membre de droite est $v(f)(S)$. La borne est atteinte pour $\Omega=R^\top$, qui donne $U=D(s)$. Par suite,
$$\boxed{\max_{U\in\mathcal U_S}\sum_{k=1}^n f([U]_{kk})=v(f)(S)}$$

### Q21
#### Solution

Soient $A,B\in S_n(I)$ et $t\in[0,1]$. La matrice $C=(1-t)A+tB$ appartient à $S_n(I)$ par Q13. Choisissons $\Omega$ orthogonale telle que $\Omega^\top C\Omega$ soit diagonale.

Notons $a_k,b_k$ les coefficients diagonaux respectifs de $\Omega^\top A\Omega$ et $\Omega^\top B\Omega$. Ils appartiennent à $I$ par Q20. On obtient
$$\begin{aligned}
v(f)(C)
&=\sum_{k=1}^n f\big((1-t)a_k+tb_k\big)\\
&\le (1-t)\sum_{k=1}^n f(a_k)+t\sum_{k=1}^n f(b_k)\\
&\le (1-t)v(f)(A)+t v(f)(B),
\end{aligned}$$
la dernière inégalité résultant de Q20 appliquée à $A$ et à $B$. **La trace $v(f)$ satisfait l'inégalité de convexité demandée.**

### Q22
#### Solution

Le sens direct de $f$ convexe vers $v(f)$ convexe est Q21. Réciproquement, supposons $v(f)$ convexe.

Fixons $x,y\in I$ et $t\in[0,1]$. Appliquons l'inégalité de convexité à $xI_n$ et $yI_n$. Comme $v(f)(xI_n)=n f(x)$ par Q8, il vient
$$n f\big((1-t)x+ty\big)\le (1-t)n f(x)+tn f(y).$$
La division par $n>0$ donne la convexité de $f$. Ainsi,
$$\boxed{v(f)\text{ est convexe sur }S_n(I)\iff f\text{ est convexe sur }I}$$

## Bilan

L'interpolation sur le spectre rend la définition de $u(f)(S)$ indépendante de la base propre. La continuité de $f$ se transmet à $u(f)$ malgré la non-unicité de cette base. Pour la trace, la formule de maximum de Q20 transmet la convexité de $f$ ; la restriction aux matrices scalaires donne exactement la réciproque.

# Mines-Ponts PSI — Maths 2 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Deuxième épreuve de mathématiques du concours Mines-Ponts, filière PSI, session 2021 : **3 heures, calculatrice et tout dispositif électronique interdits**, énoncé de 6 pages, **23 questions en trois parties**, sur un thème unique — les **noyaux de type positif** (NTP), les opérateurs intégraux qu'ils définissent, et le **théorème de Mercer** illustré sur le noyau $K(x,t)=\min(x,t)$.

**Découpage et notions mobilisées**

- **Partie 1 — Quelques résultats préliminaires (Q1–Q6)** : formes quadratiques et matrices symétriques positives (Q1–Q2), continuité et dérivabilité sous le signe somme (Q3–Q4), Fubini sur un rectangle (Q5), sommes de Riemann doubles (Q6). Outils d'analyse de niveau programme : théorème spectral, continuité uniforme sur un compact, théorème fondamental de l'analyse.
- **Partie 2 — Noyaux de type positif (Q7–Q11)** : définition par les matrices de covariance ; propriété de factorisation (R) dans un espace préhilbertien ; sur un ensemble fini, (R) est toujours réalisée (Q9, par diagonalisation) ; le noyau $\min(x,y)$ est factorisable via le produit scalaire $\int_0^1 f'g'$ sur les fonctions nulles en 0 (Q10–Q11).
- **Partie 3 — Opérateurs à noyau (Q12–Q23)** : unicité du noyau (Q12), continuité et symétrie de $u_K$ (Q13–Q14), positivité du spectre (Q15), puis cas $K(x,t)=\min(x,t)$ : problème aux limites $g''=-f$, $g(0)=g'(1)=0$ (Q16), spectre explicite (Q17), développement spectral $L^2$ puis uniforme (Q18–Q21), formule de Mercer (Q22) et formule de la trace (Q23). Notions : continuité des applications linéaires entre espaces normés, EDO linéaires du second ordre, séries de fonctions et convergence normale, orthogonalité dans un espace préhilbertien.

**Difficulté et gestion du temps** : 3 h pour 23 questions, soit environ 7–8 minutes par question en moyenne. La partie 1 est très guidée et rapide (Q1–Q5 sont des applications directes de cours ; Q6 demande un contrôle d'erreur cellule par cellule). La partie 2 est courte et conceptuelle. C'est la partie 3 qui concentre la difficulté : Q17 (spectre), Q19–Q20 (convergences $L^2$) et Q22 (Mercer) sont les questions-clés à ne pas rater, mais elles se débloquent par les enchaînements Q16 → Q17 → Q18 → Q19 → Q20 → Q21 → Q22. **Questions abordables à ne pas laisser passer** : Q1–Q2, Q7–Q8, Q10, Q12–Q13, Q16, Q23 (la trace se lit directement sur Q22).

**Limite de la source** : extraction texte où quelques délimiteurs (barres de valeur absolue, délimiteurs de sommes) ont été remplacés par des caractères de contrôle ; les formules concernées (condition (L), Q5, Q18, Q23) sont restituées dans leur lecture usuelle, signalée dans la revue. Aucune figure dans l'énoncé.

## Partie 1 — Quelques résultats préliminaires (Q1–Q6)

Cette partie rassemble les outils d'analyse utilisés ensuite : la forme quadratique d'une matrice symétrique, le lien positivité/spectre, le théorème de Fubini sur un rectangle (démontré via la dérivation sous le signe somme) et la convergence des sommes de Riemann doubles. **Rappel de cours** : une matrice symétrique réelle est diagonalisable dans une base orthonormée, à valeurs propres réelles (théorème spectral) ; une fonction continue sur un compact est uniformément continue ; si $\phi$ et $\frac{\partial\phi}{\partial x}$ sont continues sur $[a,b]\times[c,d]$, alors $x\mapsto\int_c^d\phi(x,t)dt$ est $C^1$ de dérivée $\int_c^d\frac{\partial\phi}{\partial x}(x,t)dt$.

### Q1
> [!INDICATION]
> Écrire le produit matriciel $X^TAX$ comme une double somme : développer $(\sum_i x_i)(\sum_j a_{ij}x_j)$.

#### Solution
Soit $X=(x_1,\dots,x_n)^T$. Le coefficient $(AX)_i$ vaut $\sum_{j=1}^n a_{ij}x_j$, donc

$$X^TAX=\sum_{i=1}^n x_i\,(AX)_i=\sum_{i=1}^n x_i\left(\sum_{j=1}^n a_{ij}x_j\right)$$

d'où

$$\boxed{X^TAX=\sum_{i=1}^n\sum_{j=1}^n a_{ij}\,x_ix_j}$$

### Q2
> [!INDICATION]
> Utiliser le théorème spectral (valeurs propres réelles) et appliquer la définition de $S_n^+$ à un vecteur propre.

> [!INDICATION]
> Si $AX=\lambda X$ avec $X\neq 0$, calculer $X^TAX$ de deux façons.

#### Solution
$A\in S_n(\mathbb{R})$ donc ses valeurs propres sont réelles. Soit $\lambda$ valeur propre, $X\neq 0$ vecteur propre : $AX=\lambda X$. Alors

$$X^TAX=X^T(\lambda X)=\lambda\,\|X\|^2$$

Or $A\in S_n^+(\mathbb{R})$ donne $X^TAX\geq 0$ et $X\neq 0$ donne $\|X\|^2>0$, donc

$$\boxed{\lambda\geq 0}$$

> [!METHODE]
> Le réflexe « $A$ positive + vecteur propre » : toujours écrire $X^TAX=\lambda\|X\|^2$. C'est la même idée qui servira en Q7 et Q15.

### Q3
> [!INDICATION]
> $f$ est continue sur un compact, donc uniformément continue. Majorer $|\phi(x,t)-\phi(x,t')|$ par une intégrale, puis utiliser l'uniforme continuité en la seconde variable.

#### Solution
Fixons $x\in[a,b]$. Pour $t,t'\in[c,d]$,

$$|\phi(x,t)-\phi(x,t')|\leq\int_a^x|f(u,t)-f(u,t')|\,du\leq(b-a)\sup_{u\in[a,b]}|f(u,t)-f(u,t')|$$

Soit $\varepsilon>0$ ; par uniforme continuité de $f$ sur $[a,b]\times[c,d]$, il existe $\delta>0$ tel que $|t-t'|<\delta$ entraîne $|f(u,t)-f(u,t')|<\frac{\varepsilon}{b-a}$ pour tout $u$. Alors $|\phi(x,t)-\phi(x,t')|\leq\varepsilon$.

**$t\mapsto\phi(x,t)$ est continue sur $[c,d]$.**

### Q4
> [!INDICATION]
> Montrer que $\phi$ est continue sur le rectangle (compacité + continuité uniforme de $f$) et que $\frac{\partial\phi}{\partial x}(x,t)=f(x,t)$ par le théorème fondamental de l'analyse. Conclure par le théorème de dérivation sous le signe somme.

#### Solution
Si $M=\sup|f|$ sur le rectangle, alors $|\phi(x,t)-\phi(x',t')|\leq M|x-x'|+(b-a)\sup_u|f(u,t)-f(u,t')|$, donc $\phi$ est continue sur $[a,b]\times[c,d]$. De plus $\frac{\partial\phi}{\partial x}(x,t)=f(x,t)$ est continue. Le théorème de dérivation sous le signe somme donne : $\psi$ est $C^1$ sur $[a,b]$ et

$$\psi'(x)=\int_c^d\frac{\partial\phi}{\partial x}(x,t)\,dt$$

$$\boxed{\psi'(x)=\int_c^d f(x,t)\,dt}$$

> [!PIEGE]
> Ne pas oublier de justifier la continuité conjointe de $\phi$ : le théorème de dérivation sous le signe somme exige $\phi$ et $\partial\phi/\partial x$ continues sur le produit, pas seulement la continuité séparée.

### Q5
> [!INDICATION]
> Appliquer le théorème fondamental de l'analyse à $\psi$ entre $a$ et $x$, et remarquer que $\phi(a,t)=0$.

#### Solution
D'après Q4, $\int_a^x\psi'(u)\,du=\psi(x)-\psi(a)$. Or $\psi(a)=\int_c^d\phi(a,t)\,dt=0$ car $\phi(a,t)=\int_a^a f=0$. Donc

$$\int_a^x\left(\int_c^d f(u,t)\,dt\right)du=\psi(x)=\int_c^d\phi(x,t)\,dt=\int_c^d\left(\int_a^x f(u,t)\,du\right)dt$$

pour tout $x\in[a,b]$ :

$$\boxed{\int_a^x\int_c^d f(u,t)\,dt\,du=\int_c^d\int_a^x f(u,t)\,du\,dt}$$

> [!METHODE]
> Fubini sur un rectangle se démontre « à la main » en dérivant sous le signe somme : c'est exactement l'enchaînement Q3 → Q4 → Q5. À retenir comme preuve de référence.

### Q6
> [!INDICATION]
> Sur chaque cellule $[u_k,u_{k+1}]\times[t_\ell,t_{\ell+1}]$, comparer $f(u,t)$ à $f(u_k,t_\ell)$ grâce à la condition (L) : l'écart est au plus $\frac{M((b-a)+(d-c))}{n}$.

> [!INDICATION]
> Majorer l'erreur entre l'intégrale sur la cellule et le terme de Riemann correspondant, puis sommer sur les $n^2$ cellules.

#### Solution
Posons $h=\frac{b-a}{n}$, $h'=\frac{d-c}{n}$. Pour $(u,t)\in R_{k,\ell}=[u_k,u_{k+1}]\times[t_\ell,t_{\ell+1}]$, la condition (L) donne

$$|f(u,t)-f(u_k,t_\ell)|\leq M(|u-u_k|+|t-t_\ell|)\leq\frac{M((b-a)+(d-c))}{n}$$

Donc

$$\left|\iint_{R_{k,\ell}}f(u,t)\,du\,dt-hh' f(u_k,t_\ell)\right|\leq hh'\cdot\frac{M((b-a)+(d-c))}{n}$$

En sommant sur les $n^2$ cellules :

$$\left|S_n(f)-\int_a^b\int_c^d f(u,t)\,du\,dt\right|\leq\frac{(b-a)(d-c)\,M((b-a)+(d-c))}{n}\xrightarrow[n\to+\infty]{}0$$

$$\boxed{\lim_{n\to+\infty}S_n(f)=\int_a^b\int_c^d f(u,t)\,du\,dt}$$

> [!METHODE]
> Pour les sommes de Riemann doubles : découper en cellules, utiliser une hypothèse de régularité (ici la condition (L)) pour contrôler l'oscillation de $f$ sur chaque cellule, sommer les erreurs. L'erreur globale est $O(1/n)$ ici.

## Partie 2 — Noyaux de type positif (Q7–Q11)

Cette partie donne deux caractérisations équivalentes d'un noyau de type positif : la définition par les matrices de covariance, et la propriété de factorisation (R). **Rappel de cours** : une matrice $S\in S_n(\mathbb{R})$ est positive si $X^TSX\geq 0$ pour tout $X\in\mathbb{R}^n$ ; toute matrice de la forme $M^TM$ est dans $S_n^+$ ; le produit scalaire canonique de $\mathbb{R}^n$ fait de $(x,y)\mapsto\langle x|y\rangle$ un NTP.

### Q7
> [!INDICATION]
> La symétrie de $K$ vient de celle du produit scalaire. Pour la positivité des matrices de covariance, calculer $\alpha^T\mathrm{Cov}\,\alpha$ avec Q1 et reconnaître une norme au carré.

#### Solution
$K(x,y)=\langle x|y\rangle_H$ est symétrique. Pour $(x_1,\dots,x_n)\in H^n$ et $\alpha\in\mathbb{R}^n$,

$$\mathrm{Cov}_K(x_1,\dots,x_n)=\begin{pmatrix}\langle x_i|x_j\rangle_H\end{pmatrix}_{i,j}$$

et, d'après Q1,

$$\alpha^T\mathrm{Cov}_K(x_1,\dots,x_n)\alpha=\sum_{i,j}\alpha_i\alpha_j\langle x_i|x_j\rangle_H=\left\|\sum_i\alpha_i x_i\right\|_H^2\geq 0$$

Donc $\mathrm{Cov}_K(x_1,\dots,x_n)\in S_n^+(\mathbb{R})$ : **$K$ est un NTP**.

### Q8
> [!INDICATION]
> Si $K$ se factorise par $\phi$, la matrice de covariance de $K$ en $(x_i)$ est celle du noyau « produit scalaire » évalué aux points $\phi(x_i)$ : conclure par Q7.

#### Solution
Si $K(x,y)=\langle\phi(x)|\phi(y)\rangle_H$, alors $\mathrm{Cov}_K(x_1,\dots,x_n)=(\langle\phi(x_i)|\phi(x_j)\rangle_H)_{i,j}$, matrice de covariance du noyau produit scalaire aux points $\phi(x_i)\in H$, qui est dans $S_n^+(\mathbb{R})$ d'après Q7. Symétrie évidente. Donc **$K$ est un NTP**.

> [!METHODE]
> Chaîne logique à retenir : (R) $\Rightarrow$ NTP (Q8) toujours ; NTP $\Rightarrow$ (R) seulement si $\Omega$ est fini (Q9). En général, NTP $\Rightarrow$ (R) reste vrai mais demande un espace de Hilbert (théorème de Moore–Aronszajn, hors programme).

### Q9
> [!INDICATION]
> Diagonaliser la matrice de covariance $C\in S_n^+$ dans une base orthonormée ; ses valeurs propres sont $\geq 0$ (Q2).

> [!INDICATION]
> Extraire une « racine carrée » de $C$ : si $C=PDP^T$, poser $Q=P\,\mathrm{diag}(\sqrt{\lambda_i})$ pour obtenir $C=QQ^T$, puis lire les coefficients.

#### Solution
$C=\mathrm{Cov}_K(x_1,\dots,x_n)=(K(x_i,x_j))\in S_n^+$. Par le théorème spectral, $C=PDP^T$ avec $P$ orthogonale, $D=\mathrm{diag}(\lambda_1,\dots,\lambda_n)$, $\lambda_i\geq 0$ (Q2). Avec $Q=P\,\mathrm{diag}(\sqrt{\lambda_1},\dots,\sqrt{\lambda_n})$, on a $C=QQ^T$, soit

$$K(x_i,x_j)=\sum_{r=1}^n Q_{ir}Q_{jr}$$

En prenant $H=\mathbb{R}^n$ (produit scalaire canonique) et $\phi(x_i)=(Q_{i1},\dots,Q_{in})^T$ :

$$\boxed{K(x_i,x_j)=\langle\phi(x_i)|\phi(x_j)\rangle}$$

**$K$ vérifie (R).**

> [!PIEGE]
> Ne pas oublier que les valeurs propres de $C$ sont positives (Q2) : c'est ce qui permet de prendre les racines carrées réelles.

### Q10
> [!INDICATION]
> Bilinéarité et symétrie sont évidentes. Pour le caractère défini : si $\int_0^1 (f')^2=0$, que vaut $f'$ sur chaque morceau ? Et que vaut $f$ grâce à la continuité et à $f(0)=0$ ?

#### Solution
$(f,g)\mapsto\int_0^1 f'g'$ est bilinéaire symétrique, et $\langle f|f\rangle_H=\int_0^1(f')^2\geq 0$. Si cette intégrale est nulle, $f'$ (continue par morceaux, à carré intégrable nul) est nulle sur chaque intervalle de continuité, donc $f$ est constante par morceaux ; la continuité de $f$ sur $[0,1]$ fait de $f$ une constante, et $f(0)=0$ donne $f\equiv 0$.

**C'est un produit scalaire sur $H$.**

> [!METHODE]
> Pour montrer qu'une intégrale de fonction positive est nulle $\Rightarrow$ fonction nulle : utiliser la continuité (par morceaux) de la fonction, pas seulement la positivité presque partout.

### Q11
> [!INDICATION]
> Poser $\phi(x)=K_x$ avec $K_x(y)=\min(x,y)$. Vérifier que $K_x\in H$ (continuité, C¹ par morceaux, valeur en 0), puis calculer sa dérivée (indicatrice de $[0,x[$).

> [!INDICATION]
> Calculer $\langle K_x|K_y\rangle_H=\int_0^1 K_x'K_y'$ en supposant $x\leq y$ : le produit des dérivées vaut 1 sur $[0,x[$ et 0 ailleurs.

#### Solution
$K_x:y\mapsto\min(x,y)$ est continue, C¹ par morceaux, et $K_x(0)=0$ : $K_x\in H$. Sa dérivée vaut $K_x'(t)=1$ si $t<x$, $0$ si $t>x$. Pour $x\leq y$ :

$$\langle K_x|K_y\rangle_H=\int_0^1 K_x'(t)K_y'(t)\,dt=\int_0^x 1\,dt=x=\min(x,y)$$

$$\boxed{K(x,y)=\langle K_x|K_y\rangle_H}$$

**$K$ vérifie (R)** avec $H$ et $\phi(x)=K_x$.

> [!METHODE]
> Le noyau $\min(x,y)$ est le noyau reproduisant de l'espace de Sobolev $H^1_0$ : $\min(x,y)=\int_0^1 \mathbf{1}_{[0,x]}\mathbf{1}_{[0,y]}$. C'est le prototype de tous les noyaux de Green d'EDO.

## Partie 3 — Opérateurs à noyau (Q12–Q23)

Dernière partie : on associe à un noyau symétrique continu l'opérateur intégral $u_K$, on montre qu'il est continu, symétrique, positif si $K$ est un NTP, puis on déroule le cas explicite $K(x,t)=\min(x,t)$ jusqu'au théorème de Mercer. **Rappel de cours** : continuité d'une application linéaire entre espaces normés (majoration de la norme) ; symétrie d'un endomorphisme d'un espace préhilbertien et orthogonalité des sous-espaces propres associés à des valeurs propres distinctes ; critère de Weierstrass (convergence normale $\Rightarrow$ uniforme) ; théorème de Pythagore dans un espace préhilbertien.

### Q12
> [!INDICATION]
> Fixer $x$ et poser $g(t)=K(x,t)-K_0(x,t)$, continue. L'hypothèse donne $\int_a^b g f=0$ pour tout $f\in E$. Quel choix de $f$ fait conclure ?

#### Solution
Pour tout $f\in E$, $\int_a^b(K(x,t)-K_0(x,t))f(t)\,dt=0$. Avec $f=g=K(x,\cdot)-K_0(x,\cdot)\in E$ :

$$\int_a^b g(t)^2\,dt=0$$

$g$ continue et $g^2\geq 0$ d'intégrale nulle, donc $g\equiv 0$ : $K(x,t)=K_0(x,t)$ pour tout $t$, et pour tout $x$.

$$\boxed{K=K_0}$$

> [!PIEGE]
> Le choix $f=g$ est le point clé : tester l'orthogonalité contre la fonction elle-même. Ne pas se contenter de « quelques » $f$.

### Q13
> [!INDICATION]
> Linéarité : évidente. Pour la continuité de $u_K(f)$ en $x$ : utiliser la continuité uniforme de $K$ sur le compact $I\times I$. Pour la continuité de l'application $u_K$ : poser $M=\sup|K|$ et appliquer Cauchy–Schwarz dans l'intégrale en $t$, puis intégrer en $x$.

#### Solution
$u_K(f)$ est continue sur $I$ comme intégrale d'une fonction continue en $(x,t)$, donc $u_K$ est un endomorphisme de $E$. Avec $M=\sup_{I\times I}|K|$ et $f\in E$ :

$$|u_K(f)(x)|\leq\int_a^b|K(x,t)||f(t)|\,dt\leq M\sqrt{b-a}\,\|f\|_2$$

puis

$$\|u_K(f)\|_2^2\leq(b-a)\cdot(b-a)M^2\|f\|_2^2$$

$$\boxed{\|u_K(f)\|_2\leq(b-a)M\|f\|_2}$$

**$u_K$ est continu.**

> [!METHODE]
> Majoration standard d'un opérateur intégral : Cauchy–Schwarz en $t$ (fait sortir $\|f\|_2$), puis norme $L^2$ en $x$. La norme d'opérateur est ici $\leq(b-a)\sup|K|$.

### Q14
> [!INDICATION]
> Écrire $\langle u_K(f)|g\rangle$ comme une intégrale double, appliquer Fubini (Q5/Q6), et utiliser la symétrie $K(x,t)=K(t,x)$ pour reconnaître $\langle f|u_K(g)\rangle$.

> [!INDICATION]
> Pour l'orthogonalité : écrire $\lambda\langle f_\lambda|f_\mu\rangle=\langle u_K(f_\lambda)|f_\mu\rangle=\langle f_\lambda|u_K(f_\mu)\rangle=\mu\langle f_\lambda|f_\mu\rangle$.

#### Solution
Par Fubini sur $I\times I$ et symétrie de $K$ :

$$\langle u_K(f)|g\rangle=\int_a^b\int_a^b K(x,t)f(t)g(x)\,dt\,dx=\int_a^b f(t)u_K(g)(t)\,dt=\langle f|u_K(g)\rangle$$

**$u_K$ est symétrique.** Si $u_K(f_\lambda)=\lambda f_\lambda$, $u_K(f_\mu)=\mu f_\mu$ :

$$(\lambda-\mu)\langle f_\lambda|f_\mu\rangle=0$$

donc si $\lambda\neq\mu$ :

$$\boxed{\langle f_\lambda|f_\mu\rangle=0}$$

> [!METHODE]
> Orthogonalité des vecteurs propres d'un endomorphisme symétrique : la « double flèche » $\lambda\langle f_\lambda|f_\mu\rangle=\mu\langle f_\lambda|f_\mu\rangle$ est le réflexe standard.

### Q15
> [!INDICATION]
> Écrire $\langle u_K(f)|f\rangle$ comme intégrale double de $K(x,t)f(x)f(t)$, et utiliser Q6 (admis pour toute fonction continue) : c'est une limite de sommes de Riemann.

> [!INDICATION]
> Chaque somme de Riemann s'écrit $X^T\mathrm{Cov}_K(u_0,\dots,u_{n-1})X$ avec $X=(f(u_k))_k$ : conclure par la définition de NTP, puis passer à la limite. En déduire le signe des valeurs propres.

#### Solution
La fonction $(x,t)\mapsto K(x,t)f(x)f(t)$ est continue sur $I\times I$, donc d'après Q6 :

$$\langle u_K(f)|f\rangle=\lim_{n\to+\infty}\frac{(b-a)^2}{n^2}\sum_{k,\ell}K(u_k,u_\ell)f(u_k)f(u_\ell)$$

Chaque somme vaut $\frac{(b-a)^2}{n^2}X^T\mathrm{Cov}_K(u_0,\dots,u_{n-1})X\geq 0$ car $K$ est un NTP. Donc

$$\boxed{\langle u_K(f)|f\rangle\geq 0}$$

Pour une valeur propre $\lambda$ et un vecteur propre $f\neq 0$ : $\lambda\|f\|_2^2=\langle u_K(f)|f\rangle\geq 0$, d'où

$$\boxed{\lambda\geq 0}$$

> [!METHODE]
> C'est le cœur du sujet : la positivité ponctuelle du noyau (matrices de covariance positives) passe à la limite de Riemann et donne la positivité de l'opérateur. Retenir : NTP $\Rightarrow$ $u_K$ positif.

### Q16
> [!INDICATION]
> Écrire explicitement $g(x)=\int_0^1\min(x,t)f(t)dt=\int_0^x tf(t)dt+x\int_x^1 f(t)dt$, dériver deux fois (théorème fondamental), vérifier les conditions aux limites.

> [!INDICATION]
> Unicité : deux solutions diffèrent d'une solution de l'équation homogène $h''=0$ avec $h(0)=h'(1)=0$ ; conclure.

#### Solution
Pour $g=u_K(f)$ :

$$g(x)=\int_0^x tf(t)\,dt+x\int_x^1 f(t)\,dt$$

$$g'(x)=\int_x^1 f(t)\,dt$$

$$g''(x)=-f(x)$$

et $g(0)=0$, $g'(1)=0$. Donc $g$ convient. Si $h=g_1-g_2$ entre deux solutions, $h''=0$, $h(0)=h'(1)=0$, donc $h(x)=\alpha x+\beta$ avec $\beta=\alpha=0$ : $h\equiv 0$.

$$\boxed{g=u_K(f)\text{ est l'unique solution de }(P)}$$

> [!PIEGE]
> Ne pas oublier l'unicité : un problème aux limites se traite en « existence + unicité », et l'unicité ici est triviale ($h''=0$).

### Q17
> [!INDICATION]
> Si $u_K(g)=\lambda g$, appliquer Q16 avec $f=g$ : dériver deux fois l'égalité $u_K(g)=\lambda g$ pour obtenir une EDO du second ordre sur $g$, avec les conditions aux limites $g(0)=0$, $g'(1)=0$. Justifier $\lambda>0$ (Q15 et injectivité).

> [!INDICATION]
> Résoudre $g''+\omega^2g=0$, $g(0)=0$ : $g=A\sin(\omega x)$ ; la condition $g'(1)=0$ donne $\cos\omega=0$. Normaliser pour obtenir $e_k$.

#### Solution
$u_K(g)=\lambda g$ et (Q16) $(u_K(g))''=-g$, $u_K(g)(0)=0$, $(u_K(g))'(1)=0$, donc

$$\lambda g''=-g$$

avec les conditions aux limites $g(0)=0$ et $g'(1)=0$ :

$\lambda=0$ donnerait $g=0$ ; avec Q15, $\lambda>0$. Posons $\omega^2=1/\lambda$ : $g(x)=A\sin(\omega x)$, et $g'(1)=A\omega\cos\omega=0$ avec $A\neq 0$, donc $\cos\omega=0$ :

pour tout $k\in\mathbb{N}$ :

$$\omega_k=\frac{(2k+1)\pi}{2}$$

$$\boxed{\lambda_k=\frac{4}{(2k+1)^2\pi^2}}$$

suite strictement décroissante. L'espace propre est de dimension 1 (les solutions de l'EDO avec $g(0)=0$ forment une droite). Vecteur propre unitaire :

$$\boxed{e_k(x)=\sqrt2\sin\!\left(\frac{(2k+1)\pi x}{2}\right)}$$

(car $\int_0^1 2\sin^2(\omega_k x)dx=1$ puisque $\sin(2\omega_k)=0$).

> [!METHODE]
> Spectre d'un opérateur intégral à noyau symétrique : transformer l'équation $u_K(g)=\lambda g$ en EDO par dérivation (possible car $u_K(g)$ est C²) — c'est la méthode générale des noyaux de Green.

### Q18
> [!INDICATION]
> Calculer l'intégrale double directement : par symétrie de $K$, intégrer sur le triangle $t\leq x$ et doubler.

> [!INDICATION]
> Exprimer $\sum\lambda_k^2$ à l'aide de la relation admise $\sum\frac{1}{(k+1/2)^4}=\frac{\pi^4}{96}$, en écrivant $\frac{1}{(2k+1)^4}=\frac{1}{16}\frac{1}{(k+1/2)^4}$.

#### Solution
Par symétrie :

$$\int_0^1\int_0^1 K(x,t)^2\,dx\,dt=2\int_0^1\int_0^x t^2\,dt\,dx=2\int_0^1\frac{x^3}{3}\,dx=\frac16$$

D'autre part :

$$\sum_{k\geq0}\lambda_k^2=\frac{16}{\pi^4}\sum_{k\geq0}\frac{1}{(2k+1)^4}=\frac{1}{\pi^4}\sum_{k\geq0}\frac{1}{(k+1/2)^4}=\frac{1}{\pi^4}\cdot\frac{\pi^4}{96}=\frac16$$

$$\boxed{\int_0^1\int_0^1 K(x,t)^2\,dx\,dt=\sum_{k=0}^{+\infty}\lambda_k^2=\frac16}$$

> [!PIEGE]
> Ne pas confondre $\sum\lambda_k^2$ (qui vaut $\frac16$) et $\sum\lambda_k$ (qui vaudra $\frac12$ en Q23) : ici on élève au carré.

### Q19
> [!INDICATION]
> Calculer $\langle K_x|e_k\rangle$ : c'est $u_K(e_k)(x)$, donc $\lambda_k e_k(x)$. En déduire $p_n(K_x)=\sum_{k=0}^n\lambda_k e_k(x)e_k$.

> [!INDICATION]
> Appliquer Pythagore à $K_x=p_n(K_x)+(K_x-p_n(K_x))$, intégrer en $x$, et reconnaître Q18 : il reste la queue $\sum_{k>n}\lambda_k^2$.

#### Solution
On a $\langle K_x|e_k\rangle=u_K(e_k)(x)=\lambda_k e_k(x)$, donc $p_n(K_x)=\sum_{k=0}^n\lambda_k e_k(x)e_k$. Par Pythagore :

$$\|K_x-p_n(K_x)\|_2^2=\|K_x\|_2^2-\sum_{k=0}^n\lambda_k^2 e_k(x)^2$$

En intégrant sur $x$ et avec Q18 :

$$\int_0^1\|K_x-p_n(K_x)\|_2^2\,dx=\sum_{k=n+1}^{+\infty}\lambda_k^2\xrightarrow[n\to+\infty]{}0$$

$$\boxed{\lim_{n\to+\infty}\int_0^1\|K_x-p_n(K_x)\|_2^2\,dx=0}$$

> [!METHODE]
> L'identité $\langle K_x|e_k\rangle=\lambda_k e_k(x)$ est le pivot de toute la fin du sujet (Q19, Q20, Q22) : c'est la « reproduction » du noyau par sa base spectrale.

### Q20
> [!INDICATION]
> Écrire la différence $u_K(f)(x)-\sum_{k=0}^n\lambda_k\langle e_k|f\rangle e_k(x)$ comme un produit scalaire $\langle K_x-p_n(K_x)|f\rangle$ (utiliser Q19 pour $p_n(K_x)$).

> [!INDICATION]
> Appliquer Cauchy–Schwarz, élever au carré, intégrer en $x$, et conclure par Q19.

#### Solution
Comme $p_n(K_x)=\sum_{k=0}^n\lambda_k e_k(x)e_k$ :

$$u_K(f)(x)-\sum_{k=0}^n\lambda_k\langle e_k|f\rangle e_k(x)=\langle K_x-p_n(K_x)|f\rangle$$

Par Cauchy–Schwarz :

$$\left|u_K(f)(x)-\sum_{k=0}^n\lambda_k\langle e_k|f\rangle e_k(x)\right|^2\leq\|K_x-p_n(K_x)\|_2^2\,\|f\|_2^2$$

En intégrant sur $x$ et avec Q19 :

$$\boxed{\lim_{n\to+\infty}\left\|u_K(f)-\sum_{k=0}^n\lambda_k\langle e_k|f\rangle e_k\right\|_2=0}$$

### Q21
> [!INDICATION]
> Majorer uniformément le terme général : $|e_k(x)|\leq\sqrt2$, $|\langle e_k|f\rangle|\leq\|f\|_2$, et $\sum\lambda_k$ converge (équivalent en $k^{-2}$). Conclure par le critère de Weierstrass.

> [!INDICATION]
> La limite uniforme $S$ est continue ; Q20 dit que $S=u_K(f)$ dans $L^2$ ; deux fonctions continues égales en $L^2$ sont égales partout.

#### Solution
$\lambda_k=\frac{4}{(2k+1)^2\pi^2}=O(k^{-2})$, donc $\sum\lambda_k<+\infty$. Or

$$\sup_x|\lambda_k\langle e_k|f\rangle e_k(x)|\leq\sqrt2\,\lambda_k\,\|f\|_2$$

: la série converge normalement, donc uniformément, sur $[0,1]$. Sa somme $S$ est continue et, d'après Q20, égale à $u_K(f)$ dans $L^2$ ; comme $u_K(f)$ est continue, $S=u_K(f)$ partout :

pour tout $x\in[0,1]$ :

$$\boxed{u_K(f)(x)=\sum_{k=0}^{+\infty}\lambda_k\langle e_k|f\rangle e_k(x)}$$

> [!METHODE]
> De la convergence $L^2$ (Q20) à la convergence uniforme (Q21) : on gagne l'uniformité par Weierstrass grâce à la sommabilité des $\lambda_k$ et à la bornitude des $e_k$. C'est ce qui permettra d'intégrer terme à terme en Q22–Q23.

### Q22
> [!INDICATION]
> Poser $K_0(x,y)=\sum\lambda_k e_k(x)e_k(y)$. Montrer que cette série converge normalement sur $[0,1]^2$ ($|e_k(x)e_k(y)|\leq 2$), donc $K_0$ est continue et symétrique.

> [!INDICATION]
> Montrer que $u_{K_0}=u_K$ : intégrer terme à terme (justifié par la convergence uniforme en $t$) et utiliser Q21. Conclure par l'unicité du noyau (Q12).

#### Solution
$|\lambda_k e_k(x)e_k(y)|\leq 2\lambda_k$ et $\sum\lambda_k<+\infty$ : convergence normale de $K_0$ sur $[0,1]^2$, donc $K_0$ continue symétrique. Pour $f\in E$, $x\in[0,1]$ (convergence uniforme en $t$ car $f$ bornée) :

$$u_{K_0}(f)(x)=\int_0^1 K_0(x,t)f(t)\,dt=\sum_{k=0}^{+\infty}\lambda_k e_k(x)\langle e_k|f\rangle=u_K(f)(x)$$

par Q21. Donc $u_{K_0}=u_K$, et Q12 (appliquée à $K$ et $K_0$, continues symétriques) donne $K=K_0$ :

pour tout $(x,y)\in[0,1]^2$ :

$$\boxed{K(x,y)=\sum_{k=0}^{+\infty}\lambda_k e_k(x)e_k(y)}$$

> [!METHODE]
> Formule de Mercer : on ne montre pas directement la convergence ponctuelle de la série, on passe par l'opérateur ($u_{K_0}=u_K$) puis par l'unicité du noyau. C'est la démarche générale.

### Q23
> [!INDICATION]
> Intégrer l'égalité de Q22 sur la diagonale $x=y$ ; la convergence uniforme sur $[0,1]^2$ autorise l'intégration terme à terme, et $\int_0^1 e_k^2=1$.

> [!INDICATION]
> $K(x,x)=x$, donc $\int_0^1 K(x,x)dx=\frac12=\sum\lambda_k$. Réécrire avec $\frac{1}{(2k+1)^2}=\frac14\frac{1}{(k+1/2)^2}$ pour conclure.

#### Solution
En intégrant (1) suivant $x=y$ :

$$\int_0^1 K(x,x)\,dx=\sum_{k=0}^{+\infty}\lambda_k\int_0^1 e_k(x)^2\,dx=\sum_{k=0}^{+\infty}\lambda_k$$

Or $\int_0^1 K(x,x)dx=\int_0^1 x\,dx=\frac12$, donc $\sum_{k}\frac{4}{(2k+1)^2\pi^2}=\frac12$, d'où

$$\boxed{\sum_{k=0}^{+\infty}\frac{1}{(k+1/2)^2}=\frac{\pi^2}{2}}$$

> [!PIEGE]
> Vérification de cohérence : $\sum_{k\geq0}\frac{1}{(2k+1)^2}=\frac{\pi^2}{8}$ (série des impairs de $\zeta(2)$), et $\sum\frac{1}{(k+1/2)^2}=4\times\frac{\pi^2}{8}=\frac{\pi^2}{2}$ — cohérent avec la formule de la trace.

## Bilan

**Méthodes à retenir**

- Forme quadratique $X^TAX=\sum a_{ij}x_ix_j$ (Q1) et réflexe $X^TAX=\lambda\|X\|^2$ pour le spectre d'une matrice positive (Q2) ; le même réflexe sur les sommes de Riemann donne la positivité de $u_K$ (Q15).
- Fubini « à la main » sur un rectangle : continuité de $\phi$, dérivation sous le signe somme, théorème fondamental (Q3–Q5) ; sommes de Riemann doubles contrôlées cellule par cellule (Q6).
- NTP $\Leftrightarrow$ factorisation (R) sur un ensemble fini : diagonalisation de la matrice de covariance + racine carrée $C=QQ^T$ (Q9) ; noyau $\min(x,y)$ et espace $H^1_0$ avec $\int f'g'$ (Q10–Q11).
- Opérateur intégral : unicité du noyau par le test $f=g$ (Q12) ; continuité par Cauchy–Schwarz (Q13) ; symétrie par Fubini + symétrie du noyau (Q14) ; orthogonalité des vecteurs propres (double flèche $\lambda\langle f_\lambda|f_\mu\rangle=\mu\langle f_\lambda|f_\mu\rangle$).
- Cas $K(x,t)=\min(x,t)$ : $u_K(f)$ résout $g''=-f$, $g(0)=g'(1)=0$ (Q16) ; le spectre s'obtient en dérivant l'équation spectrale (Q17) : $\lambda_k=\frac{4}{(2k+1)^2\pi^2}$, $e_k=\sqrt2\sin(\frac{(2k+1)\pi x}{2})$ ; identité pivot $\langle K_x,e_k\rangle=\lambda_k e_k(x)$ (Q19) ; Pythagore + Cauchy–Schwarz pour les convergences $L^2$ (Q19–Q20) ; Weierstrass pour la convergence uniforme (Q21) ; Mercer par unicité du noyau (Q22) ; trace $\int K(x,x)dx=\sum\lambda_k=\frac12$ et $\sum\frac{1}{(k+1/2)^2}=\frac{\pi^2}{2}$ (Q23).

**Pré-requis à revoir** : théorème spectral et formes quadratiques, continuité uniforme et dérivation sous le signe somme, Fubini et sommes de Riemann, espaces préhilbertiens (Pythagore, Cauchy–Schwarz, projections), continuité des applications linéaires entre espaces normés, EDO linéaires du second ordre à coefficients constants, convergence normale des séries de fonctions.

**Questions classiques transposables à d'autres sujets** : Q6 (sommes de Riemann doubles), Q9 (racine carrée d'une matrice positive), Q12 (unicité par test $f=g$), Q15 (positivité par limite de Riemann), Q16–Q17 (noyau de Green d'une EDO et spectre), Q19–Q21 (développement spectral $L^2$ puis uniforme), Q22–Q23 (Mercer et trace).

**Limites** : extraction texte avec quelques délimiteurs remplacés par des caractères de contrôle (condition (L), Q5, Q18, Q23) ; formes restituées dans leur lecture usuelle, détaillées dans la revue. Aucune figure dans l'énoncé ; aucune valeur numérique inventée.

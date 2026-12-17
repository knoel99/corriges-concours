# Mines-Ponts PSI — Maths 2 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/51fa6e8d41c67d0f6c33b1c2183f81118081311f#diff-741e109f7ffa0e5cb4fa44d6b26c46e437617faa0b68cb856bf4a138d8f46f36) |

## Présentation du sujet

Deuxième épreuve de mathématiques du concours Mines-Ponts, filière PSI, session 2021 : **3 heures, calculatrice et tout dispositif électronique interdits**, énoncé de 6 pages, **23 questions en trois parties**, sur un thème unique — les **noyaux de type positif** (NTP), les opérateurs intégraux qu'ils définissent, et le **théorème de Mercer** illustré sur le noyau $K(x,t)=\min(x,t)$.

**Découpage et notions mobilisées**

- **Partie 1 — Quelques résultats préliminaires (Q1–Q6)** : formes quadratiques et matrices symétriques positives (Q1–Q2), continuité et dérivabilité sous le signe somme (Q3–Q4), Fubini sur un rectangle (Q5), sommes de Riemann doubles (Q6). On utilise le théorème spectral, les théorèmes sur les intégrales à paramètre et le théorème fondamental de l'analyse.
- **Partie 2 — Noyaux de type positif (Q7–Q11)** : définition par les matrices de covariance ; propriété de factorisation (R) dans un espace préhilbertien ; sur un ensemble fini, tout NTP vérifie (R) (Q9, par diagonalisation) ; le noyau $\min(x,y)$ est factorisable via le produit scalaire $\int_0^1 f'g'$ sur les fonctions continues, $C^1$ par morceaux et nulles en 0 (Q10–Q11).
- **Partie 3 — Opérateurs à noyau (Q12–Q23)** : unicité du noyau (Q12), continuité et symétrie de $u_K$ (Q13–Q14), positivité des valeurs propres pour un NTP (Q15), puis cas $K(x,t)=\min(x,t)$ : problème aux limites $g''=-f$, $g(0)=g'(1)=0$ (Q16), éléments propres explicites (Q17), développement spectral $L^2$ puis uniforme (Q18–Q21), formule de Mercer (Q22) et formule de la trace (Q23). Notions : continuité des applications linéaires entre espaces normés, EDO linéaires du second ordre, séries de fonctions et convergence normale, orthogonalité dans un espace préhilbertien.

**Difficulté et gestion du temps** : 3 h pour 23 questions, soit environ 7–8 minutes par question en moyenne. La partie 1 est très guidée et rapide (Q1–Q5 sont des applications directes de cours ; Q6 demande un contrôle d'erreur cellule par cellule). La partie 2 est courte et conceptuelle. C'est la partie 3 qui concentre la difficulté : Q17 (éléments propres), Q19–Q20 (convergences $L^2$) et Q22 (Mercer) sont les questions-clés à ne pas rater, mais elles se débloquent par les enchaînements Q16 → Q17 → Q18 → Q19 → Q20 → Q21 → Q22. **Questions abordables à ne pas laisser passer** : Q1–Q2, Q7–Q8, Q10, Q12–Q13, Q16, Q23 (la trace se lit directement sur Q22).

## Partie 1 — Quelques résultats préliminaires (Q1–Q6)

Cette partie rassemble les outils d'analyse utilisés ensuite : la forme quadratique d'une matrice symétrique, le lien positivité/spectre, le théorème de Fubini sur un rectangle (démontré via la dérivation sous le signe somme) et la convergence des sommes de Riemann doubles. **Rappel de cours** : une matrice symétrique réelle est diagonalisable dans une base orthonormée, à valeurs propres réelles (théorème spectral). Pour les intégrales à paramètre, on cherchera une majoration indépendante du paramètre, portant sur la fonction en Q3 et sur sa dérivée partielle en Q4.

### Q1
> [!INDICATION]
> Calculer d'abord $(AX)_i$, puis sommer les produits $x_i(AX)_i$ sur $i$.

#### Solution
Soit $X=(x_1,\dots,x_n)^T$. Le coefficient $(AX)_i$ vaut $\sum_{j=1}^n a_{ij}x_j$, donc

$$
\begin{aligned}
X^TAX &=\sum_{i=1}^n x_i\,(AX)_i\\
&=\sum_{i=1}^n x_i\left(\sum_{j=1}^n a_{ij}x_j\right)
\end{aligned}
$$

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
> Le réflexe « $A$ positive + vecteur propre » : toujours écrire $X^TAX=\lambda\|X\|^2$. C'est la même idée qui servira en Q15 pour passer de la positivité de l'opérateur au signe de ses valeurs propres.

### Q3
> [!INDICATION]
> Fixer $x$ et prendre $t$ comme paramètre. Quelle constante domine $|f(u,t)|$ pour tous les points du rectangle ?

#### Solution
Fixons $x\in[a,b]$. Si $x=a$, la fonction considérée est nulle. Si $x>a$, pour tout $u$, la fonction $t\mapsto f(u,t)$ est continue.

Pour tout $t$, la fonction $u\mapsto f(u,t)$ est continue sur $[a,x]$. Comme $f$ est continue sur le rectangle fermé borné, son module y admet un maximum $M$.

La constante $M$ est intégrable sur $[a,x]$ et indépendante de $t$. Le théorème de continuité des intégrales à paramètre permet de conclure.

**$t\mapsto\phi(x,t)$ est continue sur $[c,d]$.**

### Q4
> [!INDICATION]
> Utiliser Q3 pour la variable d'intégration. Pour dériver par rapport à $x$, appliquer le théorème fondamental de l'analyse puis chercher une domination indépendante de $x$.

#### Solution
Par Q3, $t\mapsto\phi(x,t)$ est continue, donc intégrable sur $[c,d]$ pour tout $x$. À $t$ fixé, $x\mapsto\phi(x,t)$ est de classe $C^1$ par le théorème fondamental de l'analyse.

La dérivée $\frac{\partial\phi}{\partial x}(x,t)=f(x,t)$ est continue en $t$. Sa valeur absolue est majorée, pour tout $x$, par la constante $M$ de Q3, intégrable sur $[c,d]$.

Le théorème de dérivation sous le signe somme donne donc que $\psi$ est de classe $C^1$ sur $[a,b]$ et

$$\psi'(x)=\int_c^d\frac{\partial\phi}{\partial x}(x,t)\,dt$$

$$\boxed{\psi'(x)=\int_c^d f(x,t)\,dt}$$

> [!PIEGE]
> Pour dériver sous le signe somme, vérifier que la majoration de $|\partial\phi/\partial x|$ est intégrable en $t$ et valable pour tout $x$ du segment.

### Q5
> [!INDICATION]
> Appliquer le théorème fondamental de l'analyse à $\psi$ entre $a$ et $x$, et remarquer que $\phi(a,t)=0$.

#### Solution
D'après Q4, $\int_a^x\psi'(u)\,du=\psi(x)-\psi(a)$. Or $\psi(a)=\int_c^d\phi(a,t)\,dt=0$ car $\phi(a,t)=\int_a^a f=0$. Donc

$$
\begin{aligned}
\int_a^x\left(\int_c^d f(u,t)\,dt\right)du &=\psi(x)\\
&=\int_c^d\phi(x,t)\,dt\\
&=\int_c^d\left(\int_a^x f(u,t)\,du\right)dt
\end{aligned}
$$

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

Cette partie montre que (R) suffit pour obtenir un NTP. Elle établit la réciproque lorsque $\Omega$ est fini.

Par définition, une matrice $S\in S_n(\mathbb{R})$ est positive si $X^TSX\geq 0$ pour tout $X\in\mathbb{R}^n$.

Ainsi, pour toute matrice réelle $M$ à $n$ colonnes, $M^TM$ est dans $S_n^+$ car $X^TM^TMX=\|MX\|^2$.

### Q7
> [!INDICATION]
> La symétrie de $K$ vient de celle du produit scalaire. Pour la positivité des matrices de covariance, calculer $\alpha^T\mathrm{Cov}\,\alpha$ avec Q1 et reconnaître une norme au carré.

#### Solution
$K(x,y)=\langle x|y\rangle_H$ est symétrique. Pour $(x_1,\dots,x_n)\in H^n$ et $\alpha\in\mathbb{R}^n$,

$$\mathrm{Cov}_K(x_1,\dots,x_n)=\begin{pmatrix}\langle x_i|x_j\rangle_H\end{pmatrix}_{i,j}$$

et, d'après Q1,

$$
\begin{aligned}
\alpha^T\mathrm{Cov}_K(x_1,\dots,x_n)\alpha &=\sum_{i,j}\alpha_i\alpha_j\langle x_i|x_j\rangle_H\\
&=\left\|\sum_i\alpha_i x_i\right\|_H^2\geq 0
\end{aligned}
$$

Donc $\mathrm{Cov}_K(x_1,\dots,x_n)\in S_n^+(\mathbb{R})$ : **$K$ est un NTP**.

### Q8
> [!INDICATION]
> Si $K$ se factorise par $\phi$, la matrice de covariance de $K$ en $(x_i)$ est celle du noyau « produit scalaire » évalué aux points $\phi(x_i)$ : conclure par Q7.

#### Solution
Si $K(x,y)=\langle\phi(x)|\phi(y)\rangle_H$, alors $\mathrm{Cov}_K(x_1,\dots,x_n)=(\langle\phi(x_i)|\phi(x_j)\rangle_H)_{i,j}$, matrice de covariance du noyau produit scalaire aux points $\phi(x_i)\in H$, qui est dans $S_n^+(\mathbb{R})$ d'après Q7. Symétrie évidente. Donc **$K$ est un NTP**.

> [!METHODE]
> L'implication (R) $\Rightarrow$ NTP vaut pour tout ensemble $\Omega$. En Q9, la finitude de $\Omega$ permet de construire une représentation de tous ses points en diagonalisant une seule matrice.

### Q9
> [!INDICATION]
> Diagonaliser la matrice de covariance $C\in S_n^+$ dans une base orthonormée ; ses valeurs propres sont $\geq 0$ (Q2).

> [!INDICATION]
> Avec $C=PDP^T$, prendre les racines carrées des coefficients diagonaux de $D$ pour écrire $C=QQ^T$. Quels vecteurs peut-on alors lire dans $Q$ ?

#### Solution
$C=\mathrm{Cov}_K(x_1,\dots,x_n)=(K(x_i,x_j))\in S_n^+$. Par le théorème spectral, $C=PDP^T$ avec $P$ orthogonale, $D=\mathrm{diag}(\lambda_1,\dots,\lambda_n)$, $\lambda_i\geq 0$ (Q2).

Avec $Q=P\,\mathrm{diag}(\sqrt{\lambda_1},\dots,\sqrt{\lambda_n})$, on a $C=QQ^T$, soit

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
Le produit $f'g'$ est continu par morceaux sur une subdivision commune, les dérivées ayant des limites finies de chaque côté des raccords. Les valeurs aux points de subdivision n'affectent pas l'intégrale.

L'application $(f,g)\mapsto\int_0^1 f'g'$ est bilinéaire et symétrique, et $\langle f|f\rangle_H=\int_0^1(f')^2\geq 0$.

Si cette intégrale est nulle, la contribution de chaque morceau est nulle car toutes sont positives ou nulles. Sur l'intérieur de chaque morceau, $(f')^2$ est continue et positive, donc y est nulle. Ainsi $f$ est constante sur chaque morceau. Par continuité, ces constantes coïncident et $f(0)=0$ donne $f\equiv 0$.

**C'est un produit scalaire sur $H$.**

> [!METHODE]
> Une fonction positive, continue par morceaux et d'intégrale nulle s'annule en tout point de continuité. Aux raccords, il faut un autre argument. Ici, c'est la continuité de $f$ qui permet de raccorder les constantes.

### Q11
> [!INDICATION]
> Poser $\phi(x)=K_x$ avec $K_x(y)=\min(x,y)$. Vérifier que $K_x\in H$, puis calculer sa dérivée de part et d'autre de $x$.

> [!INDICATION]
> Supposer $x\leq y$. Sur quels intervalles le produit $K_x'K_y'$ vaut-il $1$ ? Les points de raccord ne changent pas l'intégrale.

#### Solution
$K_x:y\mapsto\min(x,y)$ est continue, de classe $C^1$ par morceaux et nulle en $0$, donc $K_x\in H$.

Sa dérivée vaut $1$ sur $]0,x[$ et $0$ sur $]x,1[$. Supposons $x\leq y$, ce qui suffit par symétrie. En intégrant par morceaux, on obtient

$$
\begin{aligned}
\langle K_x|K_y\rangle_H &=\int_0^1 K_x'(t)K_y'(t)\,dt\\
&=\int_0^x 1\,dt\\
&=x\\
&=\min(x,y)
\end{aligned}
$$

$$\boxed{K(x,y)=\langle K_x|K_y\rangle_H}$$

**$K$ vérifie (R)** avec $H$ et $\phi(x)=K_x$.

> [!METHODE]
> Pour toute fonction $f\in H$, on a $\langle K_x|f\rangle_H=\int_0^x f'(t)\,dt=f(x)$. Il suffit d'appliquer le théorème fondamental sur chaque morceau, puis d'utiliser la continuité de $f$ et la condition $f(0)=0$.

## Partie 3 — Opérateurs à noyau (Q12–Q23)

Dernière partie : on associe à un noyau symétrique continu l'opérateur intégral $u_K$, on montre qu'il est continu, symétrique, positif si $K$ est un NTP, puis on déroule le cas explicite $K(x,t)=\min(x,t)$ jusqu'au théorème de Mercer. **Rappel de cours** : continuité d'une application linéaire entre espaces normés (majoration de la norme) ; symétrie d'un endomorphisme d'un espace préhilbertien et orthogonalité des sous-espaces propres associés à des valeurs propres distinctes ; critère de Weierstrass (convergence normale $\Rightarrow$ uniforme) ; théorème de Pythagore dans un espace préhilbertien.

### Q12
> [!INDICATION]
> Fixer $x$ et poser $g(t)=K(x,t)-K'(x,t)$, continue. L'hypothèse donne $\int_a^b g f=0$ pour tout $f\in E$. Quel choix de $f$ fait conclure ?

#### Solution
Fixons $x\in I$. L'égalité $u_K=u_{K'}$ donne $\int_a^b(K(x,t)-K'(x,t))f(t)\,dt=0$ pour tout $f\in E$. En prenant $f=g=K(x,\cdot)-K'(x,\cdot)\in E$, on obtient

$$\int_a^b g(t)^2\,dt=0$$

La fonction $g^2$ est continue, positive et d'intégrale nulle, donc $g\equiv 0$. Ainsi $K(x,t)=K'(x,t)$ pour tout $t$, et ceci pour tout $x$.

$$\boxed{K=K'}$$

> [!PIEGE]
> Le choix $f=g$ est le point clé : tester l'orthogonalité contre la fonction elle-même. Ne pas se contenter de « quelques » $f$.

### Q13
> [!INDICATION]
> Utiliser la linéarité de l'intégrale et appliquer Q3 à l'intégrande en échangeant les rôles des variables. Pour la continuité de $u_K$, poser $M=\sup|K|$, appliquer Cauchy–Schwarz en $t$, puis intégrer le carré de la majoration en $x$.

#### Solution
La linéarité de l'intégrale donne celle de $u_K$. Pour $f\in E$, la fonction $(t,x)\mapsto K(x,t)f(t)$ est continue sur $I\times I$.

La question Q3, avec $b$ comme borne supérieure d'intégration, donne donc la continuité de $u_K(f)$ sur $I$.

Ainsi $u_K$ est un endomorphisme de $E$. Comme $K$ est continue sur le carré fermé borné, $M=\sup_{I\times I}|K|$ est fini. Par Cauchy–Schwarz,

$$|u_K(f)(x)|\leq\int_a^b|K(x,t)||f(t)|\,dt\leq M\sqrt{b-a}\,\|f\|_2$$

puis

$$\|u_K(f)\|_2^2\leq(b-a)\cdot(b-a)M^2\|f\|_2^2$$

$$\boxed{\|u_K(f)\|_2\leq(b-a)M\|f\|_2}$$

En appliquant cette inégalité à $f-g$, on obtient $\|u_K(f)-u_K(g)\|_2\leq(b-a)M\|f-g\|_2$. Ainsi **$u_K$ est continu**.

> [!METHODE]
> Majoration standard d'un opérateur intégral : Cauchy–Schwarz en $t$ (fait sortir $\|f\|_2$), puis norme $L^2$ en $x$.

### Q14
> [!INDICATION]
> Écrire $\langle u_K(f)|g\rangle$ comme une intégrale double, appliquer Fubini (Q5), et utiliser la symétrie $K(x,t)=K(t,x)$ pour reconnaître $\langle f|u_K(g)\rangle$.

> [!INDICATION]
> Appliquer la symétrie de $u_K$ à deux vecteurs propres. Que devient le produit scalaire lorsque leurs valeurs propres sont distinctes ?

#### Solution
La fonction $(x,t)\mapsto K(x,t)f(t)g(x)$ est continue sur $I\times I$. Par Fubini (Q5) et symétrie de $K$,

$$
\begin{aligned}
\langle u_K(f)|g\rangle &=\int_a^b\int_a^b K(x,t)f(t)g(x)\,dt\,dx\\
&=\int_a^b f(t)u_K(g)(t)\,dt\\
&=\langle f|u_K(g)\rangle
\end{aligned}
$$

**$u_K$ est symétrique.** Si $u_K(f_\lambda)=\lambda f_\lambda$ et $u_K(f_\mu)=\mu f_\mu$, on obtient $\lambda\langle f_\lambda|f_\mu\rangle=\mu\langle f_\lambda|f_\mu\rangle$, soit

$$(\lambda-\mu)\langle f_\lambda|f_\mu\rangle=0$$

donc si $\lambda\neq\mu$ :

$$\boxed{\langle f_\lambda|f_\mu\rangle=0}$$

> [!METHODE]
> Pour établir l'orthogonalité, utiliser la symétrie pour faire apparaître le facteur $\lambda-\mu$. Vérifier qu'il est non nul avant de diviser.

### Q15
> [!INDICATION]
> Écrire $\langle u_K(f)|f\rangle$ comme intégrale double de $K(x,t)f(x)f(t)$, et utiliser Q6 (admis pour toute fonction continue) : c'est une limite de sommes de Riemann.

> [!INDICATION]
> Prendre $X=(f(u_0),\ldots,f(u_{n-1}))^T$ et reconnaître la forme quadratique de la matrice de covariance. Conserver le facteur $(b-a)^2/n^2$, aire de chaque cellule, avant de passer à la limite.

#### Solution
La fonction $(x,t)\mapsto K(x,t)f(x)f(t)$ est continue sur $I\times I$, donc l'extension admise après Q6 donne

$$\langle u_K(f)|f\rangle=\lim_{n\to+\infty}\frac{(b-a)^2}{n^2}\sum_{0\leq k,\ell<n}K(u_k,u_\ell)f(u_k)f(u_\ell)$$

Avec $X=(f(u_0),\ldots,f(u_{n-1}))^T$, la somme de Riemann vaut $\frac{(b-a)^2}{n^2}X^T\mathrm{Cov}_K(u_0,\dots,u_{n-1})X$ par Q1. Elle est positive ou nulle car $K$ est un NTP. À la limite,

$$\boxed{\langle u_K(f)|f\rangle\geq 0}$$

Pour une valeur propre $\lambda$ et un vecteur propre $f\neq 0$ : $\lambda\|f\|_2^2=\langle u_K(f)|f\rangle\geq 0$, d'où

$$\boxed{\lambda\geq 0}$$

> [!METHODE]
> C'est la positivité des matrices de covariance qui donne celle de l'opérateur. Un NTP peut prendre des valeurs négatives, comme $K(x,t)=xt$ sur $[-1,1]$ (Q7).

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

Comme $f$ est continue, $g$ est donc de classe $C^2$. De plus, $g(0)=g'(1)=0$, donc $g$ convient.

Si $g_1,g_2$ sont deux solutions, leur différence $h$ vérifie $h''=0$ et $h(0)=h'(1)=0$.

Ainsi $h(x)=\alpha x+\beta$ avec $\beta=\alpha=0$, donc $h\equiv 0$.

$$\boxed{g=u_K(f)\text{ est l'unique solution de }(P)}$$

> [!PIEGE]
> Ne pas oublier l'unicité : un problème aux limites se traite en « existence + unicité », et l'unicité ici est triviale ($h''=0$).

### Q17
> [!INDICATION]
> Partir de $u_K(g)=\lambda g$ avec $g\neq 0$. Utiliser Q16 pour exclure $\lambda=0$, puis Q15 pour déterminer le signe de $\lambda$. Quelle régularité peut-on alors déduire pour $g$ ?

> [!INDICATION]
> Résoudre l'équation différentielle avec les deux conditions aux limites, puis vérifier la réciproque par l'unicité de Q16. Penser à normaliser les fonctions obtenues.

#### Solution
Soit $g\neq 0$ tel que $u_K(g)=\lambda g$. Par Q16, $(u_K(g))''=-g$. Si $\lambda=0$, la fonction $u_K(g)$ serait nulle, donc $g$ aussi.

La question Q15 donne alors $\lambda>0$. Comme $g=u_K(g)/\lambda$, la question Q16 assure que $g$ est de classe $C^2$ et que $g(0)=g'(1)=0$. En dérivant deux fois, on obtient

$$\lambda g''=-g$$

Posons $\omega=1/\sqrt{\lambda}>0$. Les solutions de $g''+\omega^2g=0$ qui s'annulent en $0$ sont les fonctions $g(x)=A\sin(\omega x)$.

Comme $A\neq 0$, la condition $g'(1)=A\omega\cos\omega=0$ impose $\cos\omega=0$. Les candidats sont donc, pour $k\in\mathbb{N}$,

$$\omega_k=\frac{(2k+1)\pi}{2}$$

$$\boxed{\lambda_k=\frac{4}{(2k+1)^2\pi^2}}$$

Réciproquement, pour $k\in\mathbb{N}$, posons $h_k(x)=\sin(\omega_k x)$. Comme $\lambda_k\omega_k^2=1$, la fonction $\lambda_k h_k$ a pour dérivée seconde $-h_k$. Elle vérifie les deux conditions aux limites puisque $h_k(0)=h_k'(1)=0$.

Par unicité dans Q16, $u_K(h_k)=\lambda_k h_k$. Or $h_k$ est non nulle, donc $\lambda_k$ est bien une valeur propre.

La suite $(\lambda_k)$ est strictement décroissante. L'espace propre associé à $\lambda_k$ est la droite engendrée par $h_k$ d'après la résolution de l'équation différentielle. Un vecteur propre unitaire est

$$\boxed{e_k(x)=\sqrt2\sin\!\left(\frac{(2k+1)\pi x}{2}\right)}$$

(car $\int_0^1 2\sin^2(\omega_k x)dx=1$ puisque $\sin(2\omega_k)=0$).

> [!METHODE]
> Ici, c'est Q16 qui permet de dériver deux fois et de retrouver l'équation intégrale par unicité. La symétrie du noyau seule ne garantit pas cette régularité.

### Q18
> [!INDICATION]
> Calculer l'intégrale double directement : par symétrie de $K$, intégrer sur le triangle $t\leq x$ et doubler.

> [!INDICATION]
> Écrire $2k+1=2(k+1/2)$ avant d'élever $\lambda_k$ au carré. Utiliser ensuite la relation admise $\sum_{k=0}^{+\infty}(k+1/2)^{-4}=\pi^4/6$.

#### Solution
Par symétrie :

$$
\begin{aligned}
\int_0^1\int_0^1 K(x,t)^2\,dx\,dt &=2\int_0^1\int_0^x t^2\,dt\,dx\\
&=2\int_0^1\frac{x^3}{3}\,dx\\
&=\frac16
\end{aligned}
$$

D'autre part :

$$
\begin{aligned}
\sum_{k=0}^{+\infty}\lambda_k^2
&=\frac{16}{\pi^4}\sum_{k=0}^{+\infty}\frac{1}{(2k+1)^4}\\
&=\frac{1}{\pi^4}\sum_{k=0}^{+\infty}\frac{1}{(k+1/2)^4}\\
&=\frac{1}{\pi^4}\cdot\frac{\pi^4}{6}\\
&=\frac{1}{6}.
\end{aligned}
$$

$$\boxed{\int_0^1\int_0^1 K(x,t)^2\,dx\,dt=\sum_{k=0}^{+\infty}\lambda_k^2}$$

> [!PIEGE]
> Ne pas confondre $\sum\lambda_k^2$ (qui vaut $\frac16$) et $\sum\lambda_k$ (qui vaudra $\frac12$ en Q23) : ici on élève au carré.

### Q19
> [!INDICATION]
> Exprimer $\langle K_x|e_k\rangle$ à l'aide de $u_K(e_k)$, puis utiliser la formule de projection sur une base orthonormée de $F_n$.

> [!INDICATION]
> Appliquer Pythagore à $K_x=p_n(K_x)+(K_x-p_n(K_x))$, puis intégrer en $x$. Quelle série de Q18 reconnaît-on ?

#### Solution
D'après Q14 et Q17, les $e_k$ sont unitaires et associés à des valeurs propres distinctes, donc $(e_0,\ldots,e_n)$ est une base orthonormée de $F_n$.

On a $\langle K_x|e_k\rangle=u_K(e_k)(x)=\lambda_k e_k(x)$, donc $p_n(K_x)=\sum_{k=0}^n\lambda_k e_k(x)e_k$. Par Pythagore :

$$\|K_x-p_n(K_x)\|_2^2=\|K_x\|_2^2-\sum_{k=0}^n\lambda_k^2 e_k(x)^2$$

En intégrant en $x$, chaque facteur $e_k(x)^2$ a pour intégrale $1$. La question Q18 donne alors

$$\int_0^1\|K_x-p_n(K_x)\|_2^2\,dx=\sum_{k=n+1}^{+\infty}\lambda_k^2\xrightarrow[n\to+\infty]{}0$$

$$\boxed{\lim_{n\to+\infty}\int_0^1\|K_x-p_n(K_x)\|_2^2\,dx=0}$$

> [!METHODE]
> L'identité $\langle K_x|e_k\rangle=\lambda_k e_k(x)$ donne les coefficients de la projection sur $F_n$. À ce stade, on utilise seulement l'orthonormalité de la famille finie.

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

$$\boxed{\lim_{n\to+\infty}\left\|u_K(f)-\sum_{k=0}^n\lambda_k\langle e_k|f\rangle e_k\right\|_2^2=0}$$

### Q21
> [!INDICATION]
> Majorer uniformément le terme général : $|e_k(x)|\leq\sqrt2$, $|\langle e_k|f\rangle|\leq\|f\|_2$, et $\sum\lambda_k$ converge (équivalent en $k^{-2}$). Conclure par le critère de Weierstrass.

> [!INDICATION]
> La limite uniforme $S$ est continue. Comparer les normes $\|\cdot\|_2$ et $\|\cdot\|_\infty$ sur $[0,1]$ pour exploiter Q20.

#### Solution
$\lambda_k=\frac{4}{(2k+1)^2\pi^2}=O(k^{-2})$, donc $\sum\lambda_k<+\infty$. Par Cauchy–Schwarz, $|\langle e_k|f\rangle|\leq\|f\|_2$ car $e_k$ est unitaire. Comme $|e_k(x)|\leq\sqrt{2}$, on obtient

$$\sup_x|\lambda_k\langle e_k|f\rangle e_k(x)|\leq\sqrt2\,\lambda_k\,\|f\|_2$$

La série converge normalement, donc uniformément, sur $[0,1]$.

Sa somme $S$ est donc continue. Pour les sommes partielles $S_n$, la longueur de $[0,1]$ donne

$$\|S_n-S\|_2\leq\|S_n-S\|_\infty\xrightarrow[n\to+\infty]{}0.$$

D'après Q20, $S_n$ converge aussi vers $u_K(f)$ pour la norme $\|\cdot\|_2$. Par unicité de la limite dans $E$, on a $S=u_K(f)$, donc pour tout $x\in[0,1]$

$$\boxed{u_K(f)(x)=\sum_{k=0}^{+\infty}\lambda_k\langle e_k|f\rangle e_k(x)}$$

> [!METHODE]
> De la convergence $L^2$ (Q20) à la convergence uniforme (Q21) : on gagne l'uniformité par Weierstrass grâce à la sommabilité des $\lambda_k$ et à la bornitude des $e_k$. Ces mêmes bornes permettront de contrôler la série du noyau en Q22 et Q23.

### Q22
> [!INDICATION]
> Poser $K'(x,y)=\sum_{k\geq0}\lambda_k e_k(x)e_k(y)$. Utiliser $|e_k(x)e_k(y)|\leq 2$ pour majorer le reste indépendamment de $(x,y)$, puis comparer la somme à une somme partielle continue.

> [!INDICATION]
> Montrer que $u_{K'}=u_K$ : intégrer terme à terme (justifié par la convergence uniforme en $t$) et utiliser Q21. Conclure par l'unicité du noyau (Q12).

#### Solution
Posons $K'(x,y)=\sum_{k=0}^{+\infty}\lambda_k e_k(x)e_k(y)$. Comme $|\lambda_k e_k(x)e_k(y)|\leq 2\lambda_k$ et que $\sum\lambda_k$ converge, la série converge absolument en tout point. Pour sa somme partielle $T_n$ d'indice $n$, on a

$$|K'(x,y)-T_n(x,y)|\leq 2\sum_{k>n}\lambda_k.$$

Cette borne tend vers zéro indépendamment de $(x,y)$. La convergence est donc uniforme sur le carré.

Pour $\varepsilon>0$, fixons $n$ rendant cette borne inférieure à $\varepsilon/3$.

En tout point $P$ du carré, la continuité de $T_n$ donne $|T_n(Q)-T_n(P)|<\varepsilon/3$ pour $Q$ assez proche de $P$.

L'inégalité triangulaire donne alors $|K'(Q)-K'(P)|<\varepsilon$. Ainsi $K'$ est continue. La symétrie de chaque terme donne celle de $K'$.

Pour $f\in E$ et $x\in[0,1]$ fixé, la multiplication par la fonction bornée $f$ conserve la convergence uniforme en $t$. On peut donc intégrer terme à terme, ce qui donne

$$
\begin{aligned}
u_{K'}(f)(x) &=\int_0^1 K'(x,t)f(t)\,dt\\
&=\sum_{k=0}^{+\infty}\lambda_k e_k(x)\langle e_k|f\rangle\\
&=u_K(f)(x)
\end{aligned}
$$

par Q21. Donc $u_{K'}=u_K$. Comme les deux noyaux sont continus et symétriques, Q12 donne $K=K'$. Ainsi pour tout $(x,y)\in[0,1]^2$,

$$\boxed{K(x,y)=\sum_{k=0}^{+\infty}\lambda_k e_k(x)e_k(y)}$$

> [!METHODE]
> La majoration de la série assure sa convergence. Pour identifier sa somme à $K$, on montre que les deux noyaux définissent le même opérateur, puis on applique Q12.

### Q23
> [!INDICATION]
> Intégrer l'égalité de Q22 sur la diagonale $x=y$ ; la convergence uniforme sur $[0,1]^2$ autorise l'intégration terme à terme, et $\int_0^1 e_k^2=1$.

> [!INDICATION]
> Calculer l'intégrale de $K(x,x)$, puis exprimer $\lambda_k$ en fonction de $k+1/2$.

#### Solution
La convergence uniforme sur le carré obtenue en Q22 reste uniforme sur la diagonale. En intégrant (1) terme à terme pour $y=x$ et en utilisant $\|e_k\|_2=1$, on obtient

$$
\begin{aligned}
\int_0^1 K(x,x)\,dx &=\sum_{k=0}^{+\infty}\lambda_k\int_0^1 e_k(x)^2\,dx\\
&=\sum_{k=0}^{+\infty}\lambda_k
\end{aligned}
$$

Or $\int_0^1 K(x,x)dx=\int_0^1 x\,dx=\frac12$, donc $\sum_{k}\frac{4}{(2k+1)^2\pi^2}=\frac12$, d'où

$$\boxed{\sum_{k=0}^{+\infty}\frac{1}{(k+1/2)^2}=\frac{\pi^2}{2}}$$

> [!PIEGE]
> Attention au facteur $4$ lorsqu'on revient aux entiers impairs. Comme $(k+1/2)^{-2}=4(2k+1)^{-2}$, on en déduit $\sum_{k\geq0}(2k+1)^{-2}=\pi^2/8$.

## Bilan

**Méthodes à retenir**

- Forme quadratique $X^TAX=\sum a_{ij}x_ix_j$ (Q1) et réflexe $X^TAX=\lambda\|X\|^2$ pour le spectre d'une matrice positive (Q2). En Q15, on applique Q1 à chaque somme de Riemann, puis le raisonnement de Q2 à un vecteur propre de $u_K$.
- Fubini « à la main » sur un rectangle : continuité de $\phi$, dérivation sous le signe somme, théorème fondamental (Q3–Q5) ; sommes de Riemann doubles contrôlées cellule par cellule (Q6).
- Sur un ensemble fini, la diagonalisation et la factorisation $C=QQ^T$ donnent la réciproque de (R) $\Rightarrow$ NTP (Q9). Pour le noyau $\min(x,y)$, on utilise l'espace $H$ de Q10 et l'application $x\mapsto K_x$ (Q11).
- Opérateur intégral : unicité du noyau par le test $f=g$ (Q12) ; continuité par Cauchy–Schwarz (Q13) ; symétrie par Fubini + symétrie du noyau (Q14) ; orthogonalité des vecteurs propres associés à des valeurs propres distinctes (double flèche $\lambda\langle f_\lambda|f_\mu\rangle=\mu\langle f_\lambda|f_\mu\rangle$).
- Cas $K(x,t)=\min(x,t)$ : $u_K(f)$ résout $g''=-f$, $g(0)=g'(1)=0$ (Q16) ; les éléments propres s'obtiennent par résolution du problème aux limites (Q17) : $\lambda_k=\frac{4}{(2k+1)^2\pi^2}$, $e_k(x)=\sqrt2\sin(\frac{(2k+1)\pi x}{2})$.
  Identité $\langle K_x,e_k\rangle=\lambda_k e_k(x)$ (Q19) ; Pythagore + Cauchy–Schwarz pour le contrôle de l'erreur intégrée (Q19–Q20) ; Weierstrass pour la convergence uniforme (Q21) ; Mercer par unicité du noyau (Q22) ; trace $\int_0^1 K(x,x)\,dx=\sum\lambda_k=\frac12$ et $\sum\frac{1}{(k+1/2)^2}=\frac{\pi^2}{2}$ (Q23).

**Pré-requis à revoir** : théorème spectral et formes quadratiques, continuité et dérivation des intégrales à paramètre, sommes de Riemann, espaces préhilbertiens (Pythagore, Cauchy–Schwarz, projections), continuité des applications linéaires entre espaces normés, EDO linéaires du second ordre à coefficients constants, convergence normale des séries de fonctions.

**Questions classiques transposables à d'autres sujets** : Q6 (sommes de Riemann doubles), Q9 (factorisation d'une matrice symétrique positive), Q12 (unicité par test $f=g$), Q15 (positivité par limite de Riemann), Q16–Q17 (problème aux limites et valeurs propres), Q19–Q21 (développement spectral $L^2$ puis uniforme), Q22–Q23 (Mercer et trace).

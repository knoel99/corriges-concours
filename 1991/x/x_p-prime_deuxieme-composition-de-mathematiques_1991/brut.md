# X P prime — Deuxième composition de mathématiques 1991 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures étudie sur $I=[0,1]$ l'équation différentielle du quatrième ordre

$$\phi^{(4)}+2\lambda\phi''+\phi=\psi.$$

La partie I caractérise les fonctions continues orthogonales à certaines dérivées secondes. La partie II étend ce résultat et fait apparaître des conditions aux bornes. La partie III établit une formulation variationnelle puis calcule le spectre du problème avec annulation de $\phi$ et $\phi''$ aux bornes. La partie IV résout le problème périodique complexe par les coefficients de Fourier. La numérotation du sujet recommence à chaque partie.

On note $(f\mid g)=\int_0^1 f(x)g(x)\,dx$ pour les fonctions réelles, avec la norme associée $\|\cdot\|$. L'opérateur $\mathcal J$ désigne la primitive nulle en $0$. L'espace $C_0^2(I)$ est formé des fonctions $C^2$ qui s'annulent aux bornes et $C_{0,0}^2(I)$ impose aussi celle de la dérivée première.

## Partie I

### Q1
#### Solution

Pour $f(x)=ax+b$ et $u\in C_{0,0}^2(I)$, l'intégration par parties donne

$$(f\mid u'')=[fu'-au]_0^1.$$

Les quatre traces de $u$ et $u'$ s'annulent, d'où **$(f\mid u'')=0$**.

### Q2
#### Solution

Posons $q(x)=f(x)-ax-b$. La seule solution de $u''=q$ avec $u(0)=u'(0)=0$ est $u=\mathcal J^2(q)$. Elle vérifie

$$u'(1)=\int_0^1 q(t)\,dt.$$

$$u(1)=\int_0^1(1-t)q(t)\,dt.$$

La seconde formule s'obtient en intégrant $\mathcal J(q)$ par parties. Ces expressions s'annulent si et seulement si les deux moments $\int_0^1 q(t)\,dt$ et $\int_0^1 tq(t)\,dt$ sont nuls. En posant $m_0=\int_0^1 f(t)\,dt$ et $m_1=\int_0^1 tf(t)\,dt$, on obtient

$$\frac{a}{2}+b=m_0.$$

$$\frac{a}{3}+\frac{b}{2}=m_1.$$

Ce système a pour unique solution

$$\boxed{a=12m_1-6m_0.}$$

$$\boxed{b=4m_0-6m_1.}$$

Le choix $u=\mathcal J^2(f)-ax^3/6-bx^2/2$ fournit la fonction recherchée.

### Q3
#### Solution

Supposons $(f\mid u'')=0$ pour tout $u\in C_{0,0}^2(I)$. Prenons $u$ donné par Q2, avec $u''=f-\ell$ et $\ell(x)=ax+b$. On a $(\ell\mid u'')=0$ d'après Q1, donc

$$\|u''\|^2=(f-\ell\mid u'').$$

Le membre de droite est nul. Par continuité, $u''=0$ sur $I$, donc **$f=\ell$ est affine**. Q1 fournit l'implication réciproque.

## Partie II

### Q1
#### Solution

Posons $G=\mathcal J(g)$, $H=\mathcal J^2(h)$ et $F=f-G+H$. Pour $u\in C_0^2(I)$, les intégrations par parties donnent

$$(g\mid u')=G(1)u'(1)-(G\mid u'').$$

$$(h\mid u)=-H(1)u'(1)+(H\mid u'').$$

On a utilisé $G(0)=H(0)=0$ et $u(0)=u(1)=0$. En reportant dans l'hypothèse, il vient $(F\mid u'')=ku'(1)$ avec

$$\boxed{k=\mathcal J^2(h)(1)-\mathcal J(g)(1).}$$

### Q2
#### Solution

Pour $u\in C_{0,0}^2(I)$, on a $(F\mid u'')=0$. La partie I montre que **$F$ est affine**. Pour tout $u\in C_0^2(I)$, une intégration par parties donne alors

$$(F(1)-k)u'(1)-F(0)u'(0)=0.$$

Le choix $u(x)=x(1-x)^2$ donne $F(0)=0$. Le choix $u(x)=x^2(x-1)$ donne $F(1)=k$. Or $F(0)=f(0)$ et $F(1)-k=f(1)$, d'où

$$\boxed{f(0)=0.}$$

$$\boxed{f(1)=0.}$$

## Partie III

Dans le problème (I), $\psi$ est réelle continue, $\lambda$ est réel et l'on cherche $\phi$ de classe $C^4$ vérifiant (E), avec $\phi$ et $\phi''$ nulles aux deux bornes.

### Q1
#### Solution

Soit $\phi$ une solution de (I). Pour $u\in C_0^2(I)$, les termes de bord disparaissent dans l'intégration par parties double car $u$ et $\phi''$ s'annulent aux bornes. On obtient

$$(\phi^{(4)}\mid u)=(\phi''\mid u'').$$

L'intégration par parties simple donne $(\phi''\mid u)=-(\phi'\mid u')$ puisque $u$ s'annule aux bornes. En intégrant (E) contre $u$, il vient

$$\boxed{(\phi''\mid u'')-2\lambda(\phi'\mid u')+(\phi-\psi\mid u)=0.}$$

C'est (II).

### Q2
#### Solution

Soit $\phi\in C_0^2(I)$ vérifiant (II). Appliquons la partie II avec $f=\phi''$, $g=-2\lambda\phi'$ et $h=\phi-\psi$. Elle donne $\phi''(0)=\phi''(1)=0$ et une fonction affine $\ell$ vérifiant

$$\phi''=\ell-2\lambda\mathcal J(\phi')-\mathcal J^2(\phi-\psi).$$

Le second membre est de classe $C^2$, puisque $\phi'$ est $C^1$ et $\phi-\psi$ est continue. Ainsi $\phi\in C^4(I)$. En dérivant deux fois la relation, on retrouve (E). Les valeurs de $\phi$ aux bornes sont nulles par définition de $C_0^2(I)$. **La fonction $\phi$ vérifie donc (I).**

### Q3
#### Solution

Comme $\phi$ s'annule aux bornes, une intégration par parties donne

$$\|\phi'\|^2=-(\phi''\mid\phi).$$

En développant un carré, on obtient

$$\tfrac12(\|\phi''\|^2+\|\phi\|^2)-\|\phi'\|^2=\tfrac12\|\phi''+\phi\|^2.$$

$$\boxed{\|\phi'\|^2\le\tfrac12(\|\phi''\|^2+\|\phi\|^2).}$$

D'autre part, $\phi(x)=\int_0^x\phi'(t)\,dt$ et l'inégalité de Cauchy–Schwarz donnent

$$|\phi(x)|^2\le x\|\phi'\|^2.$$

En intégrant sur $I$, il vient

$$\boxed{\|\phi\|^2\le\tfrac12\|\phi'\|^2.}$$

Cela implique $\|\phi\|^2\le\|\phi'\|^2$. L'égalité dans la première inégalité équivaut à $\phi''=-\phi$. Elle donne alors $\|\phi'\|^2=\|\phi\|^2$, ce qui impose $\phi=0$ par la majoration précédente. **L'égalité est réalisée exactement par la fonction nulle.**

### Q4
#### Solution

Le sujet définit l'énergie par

$$U(\phi)=\tfrac12\|\phi''\|^2-\lambda\|\phi'\|^2+\tfrac12\|\phi\|^2-(\psi\mid\phi).$$

Pour $\lambda<1$, l'identité de Q3 permet d'écrire

$$U(\phi)=\tfrac12\|\phi''+\phi\|^2+(1-\lambda)\|\phi'\|^2-(\psi\mid\phi).$$

D'après Cauchy–Schwarz et $\|\phi\|\le\|\phi'\|$, le terme linéaire a une valeur absolue au plus égale à $\|\psi\|\|\phi'\|$. Ainsi

$$U(\phi)\ge (1-\lambda)\|\phi'\|^2-\|\psi\|\|\phi'\|.$$

En complétant le carré, on obtient la borne uniforme

$$\boxed{U(\phi)\ge-\frac{\|\psi\|^2}{4(1-\lambda)}.}$$

### Q5
#### Solution

En développant les carrés dans $h_{\phi,u}(t)=U(\phi+tu)$, on trouve

$$\boxed{h_{\phi,u}'(t)=((\phi+tu)''\mid u'')-2\lambda((\phi+tu)'\mid u')+(\phi+tu-\psi\mid u).}$$

$$\boxed{h_{\phi,u}''(t)=\|u''\|^2-2\lambda\|u'\|^2+\|u\|^2.}$$

L'identité de Q3 donne aussi

$$h_{\phi,u}''(t)=\|u''+u\|^2+2(1-\lambda)\|u'\|^2.$$

### Q6
#### Solution

Les conditions (a) et (b) sont équivalentes d'après l'expression de $h'_{\phi_0,u}(0)$ en Q5. Supposons (b) et prenons $\phi\ne\phi_0$. Pour $u=\phi-\phi_0$, on a $\|u'\|>0$, car une fonction constante de $C_0^2(I)$ est nulle. La dérivée seconde de $h_{\phi_0,u}$ est donc une constante strictement positive. Il suit que

$$U(\phi)-U(\phi_0)=\tfrac12 h_{\phi_0,u}''(0).$$

On obtient (c). Enfin, sous (c), la fonction $t\mapsto U(\phi_0+tu)$ atteint son minimum en $0$, donc sa dérivée y est nulle pour tout $u$. Cela donne (b).

**Pour $\lambda<1$, une solution de (I) réalise le minimum strict global de $U$ et il y a au plus une solution.**

### Q7
#### Solution

Lorsque $\psi=0$, testons (II) avec $u=\phi$ pour une solution de (I). L'identité de Q3 donne

$$\|\phi''+\phi\|^2+2(1-\lambda)\|\phi'\|^2=0.$$

Si $\lambda\le1$, les deux termes sont positifs ou nuls. Le premier terme s'annule, donc le cas d'égalité de Q3 impose $\phi=0$. **Une solution non nulle exige $\lambda>1$.**

### Q8
#### Solution

Pour $\lambda>1$, choisissons

$$\alpha=\lambda-\sqrt{\lambda^2-1}.$$

$$\beta=\lambda+\sqrt{\lambda^2-1}.$$

On a $\alpha+\beta=2\lambda$ et $\alpha\beta=1$. Comme $\beta>1$, on en déduit $0<\alpha<1$. Avec $\omega=\phi''+\alpha\phi$, le développement donne

$$\omega''+\beta\omega=\phi^{(4)}+2\lambda\phi''+\phi.$$

C'est l'équivalence voulue. Les conditions de (I) imposent $\omega(0)=\omega(1)=0$. Comme $0<\alpha<1$, l'équation $\phi''+\alpha\phi=0$ avec $\phi(0)=\phi(1)=0$ n'admet que la solution nulle. En effet, la condition en $0$ impose la forme $A\sin(\sqrt{\alpha}\,x)$ et $\sin(\sqrt{\alpha})\ne0$.

Si $\phi$ est non nulle, alors $\omega$ est non nulle. L'équation $\omega''+\beta\omega=0$ et la condition $\omega(0)=0$ imposent $\omega(x)=B\sin(\sqrt{\beta}\,x)$. Le coefficient $B$ est non nul. La condition en $1$ impose $\sqrt{\beta}=n\pi$ pour un entier $n\ge1$. De plus $\omega/(\alpha-\beta)$ est une solution de $y''+\alpha y=\omega$ s'annulant aux bornes. En lui retranchant $\phi$, on obtient une solution du problème homogène pour $\alpha$, donc la différence est nulle. Ainsi $\phi(x)=A\sin(n\pi x)$.

Les valeurs possibles du paramètre, déduites de $\alpha\beta=1$ et $\alpha+\beta=2\lambda$, sont

$$\boxed{\lambda_n=\tfrac12\left(n^2\pi^2+\frac{1}{n^2\pi^2}\right).}$$

Réciproquement, pour chaque $n\ge1$, la fonction $\sin(n\pi x)$ vérifie (I) avec $\psi=0$ et $\lambda=\lambda_n$ par substitution. La suite $(\lambda_n)$ est strictement croissante, car $s\mapsto s+1/s$ croît strictement sur $]1,+\infty[$. Pour chaque $\lambda_n$, l'espace des solutions est donc **$\mathbb R\sin(n\pi\,\cdot)$**. Pour tout autre $\lambda$, il se réduit à $\{0\}$.

## Partie IV

On prend maintenant $\lambda$ complexe et $\psi$ continue à valeurs complexes. Pour $k\ge1$, l'espace $C_{\mathrm{per}}^k$ est formé des fonctions complexes de classe $C^k$ sur $I$ dont les traces aux bornes coïncident pour les dérivées d'ordre $0$ à $k-1$. La solution $\phi$ est cherchée dans $C_{\mathrm{per}}^4$.

### Q1
#### Solution

Posons $a_n=2\pi n$ et $e_n(x)=e^{2\pi i n x}$ pour $n\in\mathbb Z$. Le coefficient $\gamma_n(f)$ vaut $\int_0^1\overline{e_n(x)}f(x)\,dx$. Pour $\phi\in C^4_{\mathrm{per}}$, les traces des dérivées d'ordre $0$ à $3$ coïncident aux deux bornes. Les intégrations par parties donnent, pour $1\le j\le4$,

$$\gamma_n(\phi^{(j)})=(i a_n)^j\gamma_n(\phi).$$

En appliquant cette identité à l'équation, on obtient

$$\boxed{\gamma_n(\psi)=d_n(\lambda)\gamma_n(\phi).}$$

$$d_n(\lambda)=a_n^4-2\lambda a_n^2+1.$$

### Q2
#### Solution

Lorsque $\psi=0$, seuls les coefficients pour lesquels $d_n(\lambda)=0$ peuvent être non nuls. On a $d_0(\lambda)=1$. Pour $n\ne0$, la condition $d_n(\lambda)=0$ équivaut à $\lambda=\Lambda_{|n|}$, où

$$\Lambda_m=\tfrac12\left((2\pi m)^2+(2\pi m)^{-2}\right)$$

pour tout entier $m\ge1$. La suite $(\Lambda_m)$ est strictement croissante par la croissance de $s+1/s$ pour $s>1$. Les seuls indices possibles à $\lambda=\Lambda_m$ sont donc $m$ et $-m$.

Justifions l'unicité d'une fonction continue périodique à partir de ses coefficients. Pour $N\ge1$, le polynôme trigonométrique

$$K_N(t)=\frac1N\left|\sum_{j=0}^{N-1}e_j(t)\right|^2$$

est positif ou nul et son intégrale sur une période vaut $1$ par orthogonalité. La somme géométrique donne $K_N(t)\le1/(N\sin^2(\pi\delta))$ si $0<\delta\le |t|\le1/2$. Pour $f$ continue et $1$-périodique, on en déduit

$$\lim_{N\to\infty}\int_{-1/2}^{1/2} K_N(t)f(x-t)\,dt=f(x).$$

En effet, dans la différence avec $f(x)$, on contrôle la partie $|t|<\delta$ par continuité uniforme et la partie restante par la borne sur $K_N$. Si tous les $\gamma_n(f)$ sont nuls, chaque intégrale est nulle, en développant le polynôme trigonométrique. Il suit que $f=0$.

Hors des valeurs $\Lambda_m$, cette unicité impose **$\phi=0$**. Si $\lambda=\Lambda_m$, la fonction obtenue en retranchant $\gamma_m(\phi)e_m+\gamma_{-m}(\phi)e_{-m}$ de $\phi$ a tous ses coefficients nuls. Les deux exponentielles sont solutions par substitution et satisfont les conditions périodiques. L'espace des solutions est donc **$\operatorname{Vect}_{\mathbb C}(e_m,e_{-m})$**.

### Q3
#### Solution

Si $\lambda=\Lambda_m$, une condition nécessaire est l'annulation de $\gamma_m(\psi)$ et de $\gamma_{-m}(\psi)$ d'après Q1. Supposons cette condition satisfaite à la résonance, ou $\lambda$ hors résonance. Posons

$$\boxed{\phi_*(x)=\sum_{\substack{n\in\mathbb Z\\ d_n(\lambda)\ne0}}\frac{\gamma_n(\psi)}{d_n(\lambda)}e_n(x).}$$

Comme $\psi\in C^1_{\mathrm{per}}$, on a $\psi(0)=\psi(1)$ et, pour $n\ne0$,

$$\gamma_n(\psi')=i a_n\gamma_n(\psi).$$

L'orthonormalité des $e_n$ donne l'inégalité de Bessel $\sum_{n\in\mathbb Z}|\gamma_n(\psi')|^2\le\int_0^1|\psi'(x)|^2\,dx$. Elle résulte de la positivité du carré de la norme de l'écart entre $\psi'$ et sa projection sur les $e_n$ pour $|n|\le N$, puis du passage à la limite. Par Cauchy–Schwarz et la convergence de $\sum_{n\ne0}|a_n|^{-2}$, on a

$$\sum_{n\ne0}|\gamma_n(\psi)|<+\infty.$$

À l'infini, $d_n(\lambda)\sim a_n^4$. Sur les indices où $d_n(\lambda)\ne0$, l'inverse du dénominateur est donc borné. Les rapports $|a_n|^j/|d_n(\lambda)|$ le sont également pour $1\le j\le4$. La série de $\phi_*$ et ses quatre séries dérivées convergent donc normalement sur $I$. Ainsi $\phi_*\in C^4_{\mathrm{per}}$, par dérivation terme à terme et périodicité des exponentielles.

En appliquant le membre de gauche de (E) terme à terme à $\phi_*$, on obtient la série de coefficients $\gamma_n(\psi)$ pour $d_n(\lambda)\ne0$. Aux indices omis, ces coefficients sont nuls par compatibilité. Par intégration terme à terme et orthogonalité, cette somme a les mêmes coefficients que $\psi$. Les deux fonctions sont continues et périodiques, donc égales par Q2.

**Hors résonance, $\phi_*$ est l'unique solution.** À la résonance $\lambda=\Lambda_m$, il n'y a aucune solution si l'un des deux coefficients requis est non nul. S'ils sont tous deux nuls, toutes les solutions sont

$$\boxed{\phi=\phi_*+A e_m+B e_{-m}.}$$

Les paramètres $A$ et $B$ sont complexes arbitraires, par la description du noyau en Q2.

## Bilan

Les parties I et II ramènent une identité intégrale à une fonction affine et isolent les valeurs au bord par des fonctions tests. Dans la partie III, le carré $\|\phi''+\phi\|^2$ donne la borne inférieure de l'énergie et l'unicité pour $\lambda<1$. La factorisation en deux équations du second ordre fournit le spectre avec annulation au bord. En conditions périodiques, le multiplicateur de Fourier donne le noyau, la condition de compatibilité aux fréquences résonantes et la série de résolution.

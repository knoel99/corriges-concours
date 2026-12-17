# CCINP PC — Mathématiques 2018 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

Épreuve de 4 heures, calculatrice interdite. Un problème en six parties sur les polynômes de Legendre : définition $L_n=\frac1{2^nn!}(X^2-1)^{(n)}$, racines, endomorphisme $\varphi(P)=(X^2-1)P''+2XP'$, produit scalaire et distance à $\mathbb R_n[X]$, fonction génératrice $\sum L_n(x)t^n=\frac1{\sqrt{1-2xt+t^2}}$, formule intégrale de Laplace, quadrature de Gauss et erreur d'interpolation d'Hermite. Les 44 questions sont traitées dans l'ordre du sujet.

---

# Partie I — Résultats généraux

$U_n=(X^2-1)^n$, $L_n=\frac{U_n^{(n)}}{2^nn!}$, $a_n$ coefficient dominant de $L_n$.

### Q1

$L_0=1$, $L_1=X$, $L_2=\frac{(X^2-1)''}{8}=\frac{2X^2... }{}$ : $(X^2-1)''=2$... non : $U_2=(X^2-1)^2=X^4-2X^2+1$, $U_2''=12X^2-4$, $L_2=\frac{12X^2-4}{8}=\frac{3X^2-1}{2}$ ✓.

### Q2

$U_n^{(n)}$ a pour terme de plus haut degré la dérivée $n$-ième de $X^{2n}$, soit $\frac{(2n)!}{n!}X^n$. Donc $\deg L_n=n$ et $a_n=\frac{(2n)!}{2^n(n!)^2}$.

### Q3

La famille $(L_0,\dots,L_n)$ est de degrés échelonnés $0,\dots,n$ dans $\mathbb R_n[X]$ de dimension $n+1$ : c'est une base.

### Q4

$U_n$ a pour racines $1$ et $-1$, chacune d'ordre $n$. Par Rolle, $U_n'$ a $1$ et $-1$ d'ordre $n-1$ et au moins une racine $\alpha\in\,]-1,1[$. Comme $\deg U_n'=2n-1=(n-1)+(n-1)+1$, il y a exactement une telle racine : $U_n'=\lambda(X-1)^{n-1}(X+1)^{n-1}(X-\alpha)$.

### Q5

Récurrence de Rolle : si $U_n^{(k)}$ a $1$ et $-1$ d'ordre $n-k$ et $k$ racines simples $\alpha_1,\dots,\alpha_k\in\,]-1,1[$, alors $U_n^{(k+1)}$ a $1$ et $-1$ d'ordre $n-k-1$ et au moins une racine dans chaque intervalle entre deux racines consécutives de $U_n^{(k)}$ (il y en a $k+1$) : d'où $k+1$ racines $\beta_i$ distinctes dans $]-1,1[$. Degré $=2n-k-1=(n-k-1)+(n-k-1)+(k+1)$ : ce sont toutes les racines.

### Q6

$U_n^{(n)}=2^nn!L_n$ a, d'après Q5 avec $k=n$ (si $n\ge1$), $1$ et $-1$ d'ordre $0$ et $n$ racines simples dans $]-1,1[$. Donc **$L_n$ a $n$ racines réelles simples** $x_1<\dots<x_n$ dans $]-1,1[\subset[-1,1]$.

# Partie II — Éléments propres de $\varphi$

### Q7

$\varphi(P)=(X^2-1)P''+2XP'$ est linéaire ; $\deg\varphi(P)\le\deg P$ : c'est un **endomorphisme** de $\mathbb R[X]$.

### Q8

Si $\deg P\le n$, $\deg\varphi(P)\le n$ : $\mathbb R_n[X]$ est stable.

### Q9

$\varphi(X^k)=k(k-1)X^k-k(k-1)X^{k-2}+2kX^k=k(k+1)X^k-k(k-1)X^{k-2}$ : la matrice $M$ est **triangulaire supérieure** et $m_{k,k}=k(k+1)$.

### Q10

Les $n+1$ valeurs propres $k(k+1)$ ($k=0..n$) sont distinctes : $\varphi_n$ est **diagonalisable**.

### Q11

$U_k'=2kX(X^2-1)^{k-1}$, donc $(X^2-1)U_k'-2kXU_k=2kX(X^2-1)^k-2kXU_k=0$.

### Q12

Dériver $k+1$ fois $(X^2-1)U_k'-2kXU_k=0$ par Leibniz : $(X^2-1)U_k^{(k+2)}+2(k+1)XU_k^{(k+1)}+k(k+1)U_k^{(k)}-2kXU_k^{(k+1)}-2k(k+1)U_k^{(k)}=0$, soit $(X^2-1)U_k^{(k+2)}+2XU_k^{(k+1)}-k(k+1)U_k^{(k)}=0$.

### Q13

En divisant Q12 par $2^kk!$ et avec $L_k=U_k^{(k)}/(2^kk!)$ : $\varphi(L_k)=k(k+1)L_k$. **$L_k$ est vecteur propre de $\varphi_n$ pour la valeur propre $k(k+1)$.**

### Q14

$\operatorname{Sp}(\varphi)=\{k(k+1)\mid k\in\mathbb N\}$ et $E_{k(k+1)}=\operatorname{Vect}(L_k)$ (dimension 1 car $\varphi_n$ diagonalisable à VP simples).

# Partie III — Distance à $\mathbb R_n[X]$

$\langle P,Q\rangle=\int_{-1}^1P(t)Q(t)dt$, $\|f\|^2=\int_{-1}^1f^2$.

### Q15

Symétrie, bilinéarité évidentes ; $\|P\|^2\ge0$ et $\|P\|=0\Rightarrow P=0$ (continuité) : **produit scalaire**.

### Q16

$\varphi(P)=((t^2-1)P')'$ (vérification). IPP : $\langle\varphi(P),Q\rangle=[(t^2-1)P'Q]_{-1}^1-\int_{-1}^1(t^2-1)P'Q'dt=-\int_{-1}^1(t^2-1)P'(t)Q'(t)dt$, symétrique en $P,Q$ : $\langle\varphi(P),Q\rangle=\langle P,\varphi(Q)\rangle$.

### Q17

Pour $k\neq j$ : $k(k+1)\langle L_k,L_j\rangle=\langle\varphi(L_k),L_j\rangle=\langle L_k,\varphi(L_j)\rangle=j(j+1)\langle L_k,L_j\rangle$, d'où $\langle L_k,L_j\rangle=0$ : la famille $(L_n)$ est **orthogonale**.

### Q18

Si $P\in\mathbb R_{n-1}[X]$, $P=\sum_{k<n}c_kL_k$ (Q3), donc $\langle P,L_n\rangle=\sum_{k<n}c_k\langle L_k,L_n\rangle=0$ (Q17).

### Q19

$\|L_n\|^2=\frac{2}{2n+1}$, donc $Q_n=\sqrt{\frac{2n+1}{2}}L_n$ : **la famille $(Q_n)$ est orthonormée**.

### Q20

$T_n$ est le **projecteur orthogonal** de $P$ sur $\mathbb R_n[X]$ (existence/unicité par le théorème de projection sur un sev de dimension finie). Pythagore : $d(P,\mathbb R_n[X])^2=\|P\|^2-\|T_n\|^2=\|P\|^2-\sum_{k=0}^n\langle P,Q_k\rangle^2$ (décomposition de $T_n$ dans la base orthonormée $(Q_k)_{k\le n}$).

### Q21

Inégalité de **Bessel** pour la famille orthonormée $(Q_k)$ : $\sum_{k\ge0}\langle P,Q_k\rangle^2\le\|P\|^2<+\infty$, donc la série converge.

# Partie IV — Fonction génératrice

Relation admise : $(n+1)L_{n+1}=(2n+1)XL_n-nL_{n-1}$. $r=1+\sqrt2$ racine positive de $X^2-2X-1$.

### Q22

Récurrence : $L_0=1\le r^0$, $L_1=X$, $|L_1(x)|\le1\le r$. Si $|L_k(x)|\le r^k$ et $|L_{k-1}(x)|\le r^{k-1}$ pour $x\in[-1,1]$ : $(k+1)|L_{k+1}(x)|\le(2k+1)r^k+kr^{k-1}=r^{k-1}((2k+1)r+k)\le r^{k-1}(k+1)r^2=(k+1)r^{k+1}$ car $r^2-2r-1=0$ et $r^2-r=r(r-1)>0$. Donc $|L_n(x)|\le r^n$.

### Q23

$|L_n(x)t^n|\le(rt)^n$ : si $|t|<\frac1r$, convergence normale, donc **$R(x)\ge\frac1r$**.

### Q24

$S_x(t)=\sum L_n(x)t^n$. En dérivant la relation de récurrence et en sommant, on vérifie que $y=S_x$ satisfait $(1-2tx+t^2)y'+(t-x)y=0$ ; or $y(t)=\frac1{\sqrt{1-2xt+t^2}}$ satisfait la même ED et $y(0)=1=S_x(0)$ : par unicité de Cauchy, $S_x=y$ sur $]-\frac1r,\frac1r[$.

### Q25

$\sum\limits_{n\ge0}L_n(x)t^n=\frac1{\sqrt{1-2xt+t^2}}$.

### Q26

Développer $\frac1{\sqrt{1-2xt+t^2}}$ en série entière en $t$ à l'ordre 2 (binôme) : $1+xt+\frac{3x^2-1}{2}t^2+\dots$, d'où $L_0=1$, $L_1=x$, $L_2=\frac{3x^2-1}2$.

# Partie V — Formule intégrale de Laplace

$w_n(\theta)=\frac1{2\pi}\int_{-\pi}^{\pi}(\cos\theta+i\sin\theta\cos u)^ndu$.

### Q27

$|\cos\theta+i\sin\theta\cos u|^2=\cos^2\theta+\sin^2\theta\cos^2u\le1$, donc $|v_n(u)|\le|t|^n$ : **convergence normale** sur $[-\pi,\pi]$ (car $|t|<1$).

### Q28

$\sum w_n(\theta)t^n=\frac1{2\pi}\int_{-\pi}^{\pi}\sum v_n(u)du=\frac1{2\pi}\int_{-\pi}^{\pi}\frac{du}{1-t\cos\theta-it\sin\theta\cos u}$ (série géométrique, interversion par convergence normale).

### Q29

Par $v=\pi-u$, $\cos v=-\cos u$ et le dénominateur $1+a^2\cos^2u$ est invariant : l'intégrale est égale à son opposée, donc nulle.

### Q30

Par $u=\arctan v$ sur $]0,\pi/2[$ puis symétrie : $\int_0^\pi\frac{du}{1+a^2\cos^2u}=\frac{\pi}{\sqrt{1+a^2}}$ (détail : $\cos^2u=\frac1{1+v^2}$, $du=\frac{dv}{1+v^2}$, intégrale $=2\int_0^{+\infty}\frac{dv}{1+v^2+a^2}=\frac{\pi}{\sqrt{1+a^2}}$).

### Q31

La partie imaginaire de $\frac1{1-t\cos\theta-it\sin\theta\cos u}$ s'intègre à 0 (Q29 avec $a^2$ adapté) ; la partie réelle donne, par Q30 : $\int_{-\pi}^{\pi}\frac{du}{1-t\cos\theta-it\sin\theta\cos u}=\frac{2\pi}{\sqrt{1-2t\cos\theta+t^2}}$.

### Q32

De Q28 et Q31 : $\sum w_n(\theta)t^n=\frac1{\sqrt{1-2t\cos\theta+t^2}}=\sum L_n(\cos\theta)t^n$ (Q25), donc par unicité des coefficients : $L_n(\cos\theta)=w_n(\theta)$.

### Q33

Pour $x\in[-1,1]$ (écrire $x=\cos\theta$ si besoin, ou utiliser Q24/Q25 valables pour $x\in[-1,1]$) : $\sum\limits_{n\ge0}L_n(x)t^n=\frac1{\sqrt{1-2xt+t^2}}$ pour $|t|<1$.

### Q34

Les singularités de $t\mapsto\frac1{\sqrt{1-2xt+t^2}}$ sont les racines de $1-2xz+z^2=0$, à savoir $z=x\pm i\sqrt{1-x^2}$, de module $1$. Si $R(x)>1$, pour $|z|<R(x)$ on aurait $(z^2-2xz+1)\sum L_n(x)z^n=1$ (identité analytique), impossible en approchant une racine de module 1... plus précisément l'argument par l'absurde : pour $1<|z|<R(x)$, la série converge et vaut $\frac1{z^2-2xz+1}$, qui est développable... le rayon de la série entière $\sum L_n(x)z^n$ est exactement la distance à la singularité la plus proche, soit $1$. Donc **$R(x)=1$**.

# Partie VI — Quadrature de Gauss et erreur d'Hermite

### Q35

$h$ de classe $C^{2n-1}$ avec $2n$ zéros : par Rolle itéré, $h'$ a $2n-1$ zéros, ..., $h^{(2n-1)}$ a au moins un zéro $c$.

### Q36

Si $\sum\lambda_i\varepsilon_i=0$, évaluer en les polynômes de Lagrange $\ell_j$ de degré $n-1$ ($\ell_j(x_i)=\delta_{ij}$) : $\lambda_j=0$. La famille $(\varepsilon_1,\dots,\varepsilon_n)$ est **libre**.

### Q37

$\dim\mathcal L(\mathbb R_{n-1}[X],\mathbb R)=n$ et $(\varepsilon_i)$ est une base : tout $\psi$ s'écrit de manière unique $\psi=\sum\beta_k\varepsilon_k$.

### Q38

$\psi(P)=\int_{-1}^1P(t)dt$ est linéaire sur $\mathbb R_{n-1}[X]$ : par Q37, il existe un unique $(\alpha_1,\dots,\alpha_n)$ tel que $\int_{-1}^1P=\sum\alpha_kP(x_k)$ pour tout $P\in\mathbb R_{n-1}[X]$.

### Q39

Soit $P\in\mathbb R_{2n-1}[X]$. Division euclidienne par $L_n$ (degré $n$) : $P=QL_n+R$ avec $\deg R\le n-1$. Alors $\int P=\int QL_n+\int R=\langle Q,L_n\rangle+\sum\alpha_kR(x_k)=0+\sum\alpha_kP(x_k)$ (Q18 car $\deg Q\le n-1$, et $L_n(x_k)=0$). ✓

### Q40

L'application $P\mapsto(P(x_i),P'(x_i))_{i=1..n}$ de $\mathbb R_{2n-1}[X]$ (dimension $2n$) dans $\mathbb R^{2n}$ a pour noyau les polynômes divisibles par chaque $(X-x_i)^2$, donc par $A_n^2$ (degré $2n$) : réduit à $\{0\}$. Injectivité + dimensions égales ⇒ bijective : il existe un unique $H_n\in\mathbb R_{2n-1}[X]$ interpolant $f$ et $f'$ aux $x_i$ (Hermite).

### Q41

Soit $x\notin\{x_i\}$. Posons $K=\frac{f(x)-H_n(x)}{A_n(x)^2}$ et $g(t)=f(t)-H_n(t)-K\frac{A_n(t)^2}{(2n)!}$. $g$ s'annule en chaque $x_i$ (double, car $g(x_i)=0$ et $g'(x_i)=0$) et en $x$ : $2n+1$ zéros. Donc $g'$ a $2n$ zéros, et par Q35 appliquée à $g'$ (de classe $C^{2n-1}$), il existe $c$ avec $g^{(2n)}(c)=0$. Or $g^{(2n)}(t)=f^{(2n)}(t)-K$ (car $A_n^2$ est unitaire de degré $2n$, sa dérivée $2n$-ième vaut $(2n)!$). Donc $K=f^{(2n)}(c)$ et $f(x)-H_n(x)=\frac{A_n(x)^2}{(2n)!}f^{(2n)}(c)$.

### Q42

Idem pour tout $y$ (si $y=x_i$, les deux membres sont nuls avec n'importe quel $c$). Donc $\forall y\in[-1,1],\ f(y)-H_n(y)=\frac{A_n(y)^2}{(2n)!}f^{(2n)}(c)$.

### Q43

$M_{2n}(f)=\max_{[-1,1]}|f^{(2n)}|$ existe (continuité sur le compact). Alors :
$$\Bigl|\int_{-1}^1f-\sum\alpha_if(x_i)\Bigr|=\Bigl|\int_{-1}^1(f-H_n)\Bigr|\le\int_{-1}^1|f-H_n|\le\frac{M_{2n}(f)}{(2n)!}\int_{-1}^1A_n(t)^2dt.$$

### Q44

$A_n=L_n/a_n$ et $\|L_n\|^2=\frac2{2n+1}$ (Q19), donc $\int_{-1}^1A_n^2=\frac{2}{(2n+1)a_n^2}$. Avec $a_n=\frac{(2n)!}{2^n(n!)^2}\sim\frac{2^n}{\sqrt{\pi n}}$ (Stirling) : $\int_{-1}^1A_n(t)^2dt\sim\frac{2\pi n}{(2n+1)4^n}\sim\boxed{\frac{\pi}{4^n}}$.

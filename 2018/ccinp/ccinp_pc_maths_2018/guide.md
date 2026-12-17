# CCINP PC — Mathématiques 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Un problème en six parties, 44 questions, consacré aux polynômes de Legendre. **Partie I** : $L_n=\frac1{2^nn!}(X^2-1)^{(n)}$, degré $n$, coefficient dominant $a_n=\frac{(2n)!}{2^n(n!)^2}$, $n$ racines simples dans $[-1,1]$ (Rolle). **Partie II** : $\varphi(P)=(X^2-1)P''+2XP'$ endomorphisme, spectre $\{k(k+1)\}$, $L_k$ vecteur propre. **Partie III** : produit scalaire $\int_{-1}^1PQ$, autoadjonction de $\varphi$, orthogonalité des $L_n$, $Q_n=\sqrt{\frac{2n+1}2}L_n$ orthonormée, projecteur orthogonal et Bessel. **Partie IV** : fonction génératrice $\sum L_n(x)t^n=\frac1{\sqrt{1-2xt+t^2}}$, rayon $\ge1/r$ avec $r=1+\sqrt2$. **Partie V** : formule intégrale de Laplace $L_n(\cos\theta)=\frac1{2\pi}\int_{-\pi}^{\pi}(\cos\theta+i\sin\theta\cos u)^ndu$, rayon exactement 1. **Partie VI** : quadrature de Gauss (poids $\alpha_i$, exacte sur $\mathbb R_{2n-1}[X]$), interpolation d'Hermite $H_n$, erreur $f(x)-H_n(x)=\frac{A_n(x)^2}{(2n)!}f^{(2n)}(c)$, et $\int_{-1}^1A_n^2\sim\pi/4^n$. Questions les plus accessibles : Q1–Q3, Q7–Q10, Q15–Q18, Q22–Q26, Q35–Q38. Durée : 4 h sur l'ensemble du problème.

---

# Partie I — Résultats généraux

### Q1

> [!INDICATION]
> $L_0=1$, $L_1=X$ ; pour $L_2$, dériver deux fois $(X^2-1)^2$.

#### Solution

$L_0=1$, $L_1=X$, $L_2=\frac{3X^2-1}{2}$.

> [!METHODE]
> $U_2=(X^2-1)^2=X^4-2X^2+1$, $U_2''=12X^2-4$, et $L_2=U_2''/8$.

### Q2

> [!INDICATION]
> La dérivée $n$-ième de $X^{2n}$ est $\frac{(2n)!}{n!}X^n$.

#### Solution

$\deg L_n=n$, $a_n=\frac{(2n)!}{2^n(n!)^2}$.

> [!METHODE]
> $a_n=\binom{2n}{n}/2^n$ : c'est aussi le coefficient central du binôme divisé par $2^n$.

### Q3

> [!INDICATION]
> Degrés échelonnés $0,\dots,n$ dans un espace de dimension $n+1$.

#### Solution

$(L_0,\dots,L_n)$ est une base de $\mathbb R_n[X]$.

### Q4

> [!INDICATION]
> $U_n$ a $\pm1$ racines d'ordre $n$ ; Rolle donne une racine $\alpha\in\,]-1,1[$ de $U_n'$ ; compter les degrés.

#### Solution

$U_n'=\lambda(X-1)^{n-1}(X+1)^{n-1}(X-\alpha)$.

### Q5

> [!INDICATION]
> Rolle itéré : entre deux racines consécutives de $U_n^{(k)}$, une racine de $U_n^{(k+1)}$ ; compter.

> [!METHODE]
> C'est le « lemme de Rolle » qui fait apparaître $k+1$ racines simples dans $]-1,1[$.

#### Solution

$U_n^{(k+1)}=\nu(X-1)^{n-k-1}(X+1)^{n-k-1}\prod_{i=1}^{k+1}(X-\beta_i)$.

### Q6

> [!INDICATION]
> Appliquer Q5 jusqu'à $k=n$ : $U_n^{(n)}=2^nn!L_n$ a $n$ racines simples dans $]-1,1[$.

#### Solution

$L_n=a_nA_n$ avec $A_n=\prod(X-x_k)$, $x_k$ racines simples dans $[-1,1]$.

# Partie II — Éléments propres de $\varphi$

### Q7

> [!INDICATION]
> Linéarité évidente ; $\deg\varphi(P)\le\deg P$.

#### Solution

$\varphi$ est un endomorphisme de $\mathbb R[X]$.

### Q8

> [!INDICATION]
> $\deg\varphi(P)\le\deg P\le n$.

#### Solution

$\mathbb R_n[X]$ est stable par $\varphi$.

### Q9

> [!INDICATION]
> $\varphi(X^k)=k(k+1)X^k-k(k-1)X^{k-2}$ : seule la diagonale et la sous-diagonale-2 sont non nulles.

#### Solution

$M$ triangulaire supérieure, $m_{k,k}=k(k+1)$.

> [!PIEGE]
> Ne pas confondre avec $\varphi(P)=(X^2-1)P'+2XP$ (dérivée première) : ici c'est $P''$, d'où le $k(k+1)$.

### Q10

> [!INDICATION]
> $n+1$ valeurs propres distinctes sur la diagonale.

#### Solution

$\varphi_n$ diagonalisable.

### Q11

> [!INDICATION]
> $U_k'=2kX(X^2-1)^{k-1}$.

#### Solution

$(X^2-1)U_k'-2kXU_k=0$.

### Q12

> [!INDICATION]
> Leibniz sur $(X^2-1)U_k'$ et sur $XU_k$, dériver $k+1$ fois.

> [!METHODE]
> $[(X^2-1)U_k']^{(k+1)}=(X^2-1)U_k^{(k+2)}+2(k+1)XU_k^{(k+1)}+k(k+1)U_k^{(k)}$ ; $[2kXU_k]^{(k+1)}=2kXU_k^{(k+1)}+2k(k+1)U_k^{(k)}$.

#### Solution

$(X^2-1)U_k^{(k+2)}+2XU_k^{(k+1)}-k(k+1)U_k^{(k)}=0$.

### Q13

> [!INDICATION]
> Diviser Q12 par $2^kk!$ ; reconnaître $\varphi(L_k)$.

#### Solution

$\varphi(L_k)=k(k+1)L_k$.

### Q14

> [!INDICATION]
> Q9–Q10 donnent le spectre ; Q13 donne les vecteurs propres (dim 1).

#### Solution

$\operatorname{Sp}(\varphi)=\{k(k+1)\}$, $E_{k(k+1)}=\operatorname{Vect}(L_k)$.

> [!METHODE]
> C'est l'équation différentielle de Legendre : $(X^2-1)L_n''+2XL_n'-n(n+1)L_n=0$.

# Partie III — Distance à $\mathbb R_n[X]$

### Q15

> [!INDICATION]
> Mêmes arguments que d'habitude ; positivité par continuité.

#### Solution

C'est un produit scalaire.

### Q16

> [!INDICATION]
> Remarquer $\varphi(P)=((t^2-1)P')'$ ; IPP, les bords sont nuls en $\pm1$.

> [!METHODE]
> $\langle\varphi(P),Q\rangle=-\int_{-1}^1(t^2-1)P'Q'$, expression symétrique en $P,Q$.

#### Solution

$\langle\varphi(P),Q\rangle=\langle P,\varphi(Q)\rangle$ : $\varphi$ est autoadjoint.

> [!METHODE]
> L'astuce est $\varphi(P)=((t^2-1)P')'$ : l'IPP fait disparaître le bord car $t^2-1$ s'annule en $\pm1$.

### Q17

> [!INDICATION]
> $k(k+1)\langle L_k,L_j\rangle=\langle\varphi(L_k),L_j\rangle=\langle L_k,\varphi(L_j)\rangle=j(j+1)\langle L_k,L_j\rangle$.

#### Solution

$(L_n)$ est orthogonale.

### Q18

> [!INDICATION]
> Décomposer $P$ sur la base $(L_0,\dots,L_{n-1})$ et utiliser Q17.

#### Solution

$\langle P,L_n\rangle=0$ pour $P\in\mathbb R_{n-1}[X]$.

### Q19

> [!INDICATION]
> Normaliser $L_n$ avec la norme admise.

#### Solution

$(Q_n)$ est **orthonormée**.

### Q20

> [!INDICATION]
> Théorème de projection sur un sev de dimension finie : $T_n$ = projecteur orthogonal. Pythagore dans la base orthonormée $(Q_k)$.

> [!PIEGE]
> $c_k(P)=\langle P,Q_k\rangle$ (avec $Q_k$ normalisé, pas $L_k$).

#### Solution

$d(P,\mathbb R_n[X])^2=\|P\|^2-\sum_{k=0}^n c_k(P)^2$.

> [!METHODE]
> $T_n=\sum_{k=0}^n c_k(P)Q_k$ (décomposition dans la base orthonormée tronquée), et Pythagore donne le résultat.

### Q21

> [!INDICATION]
> Inégalité de Bessel pour une famille orthonormée.

#### Solution

$\sum c_k(P)^2$ converge et $\le\|P\|^2$.

# Partie IV — Fonction génératrice

### Q22

> [!INDICATION]
> Récurrence double avec la relation admise ; utiliser $r^2=2r+1$.

> [!METHODE]
> Il suffit de vérifier $(2k+1)r+k\le(k+1)r^2$, i.e. $k(r^2-2r-1)+(r^2-r)\ge0$, vrai car $r^2-2r-1=0$ et $r>1$.

#### Solution

$|L_n(x)|\le r^n$ sur $[-1,1]$.

### Q23

> [!INDICATION]
> Weierstrass avec $(rt)^n$, $|t|<1/r$.

#### Solution

$R(x)\ge\frac1r$.

### Q24

> [!INDICATION]
> $S_x$ satisfait l'ED (par la relation de récurrence) et $S_x(0)=1$ ; l'ED a pour solution $y=\frac1{\sqrt{1-2xt+t^2}}$ avec $y(0)=1$ ; unicité de Cauchy.

#### Solution

$S_x$ est solution de $(1-2tx+t^2)y'+(t-x)y=0$.

### Q25

> [!INDICATION]
> Solution explicite de l'ED du premier ordre.

#### Solution

$\sum L_n(x)t^n=\frac1{\sqrt{1-2xt+t^2}}$.

> [!METHODE]
> C'est la « fonction génératrice des Legendre » ; elle encode la relation de récurrence $(n+1)L_{n+1}=(2n+1)XL_n-nL_{n-1}$.

### Q26

> [!INDICATION]
> Développer $\frac1{\sqrt{1-2xt+t^2}}$ à l'ordre 2 en $t$ (formule du binôme).

#### Solution

$1+xt+\frac{3x^2-1}{2}t^2$ redonne $L_0,L_1,L_2$.

# Partie V — Formule intégrale de Laplace

### Q27

> [!INDICATION]
> $|\cos\theta+i\sin\theta\cos u|^2=\cos^2\theta+\sin^2\theta\cos^2u\le1$.

#### Solution

Convergence normale car $\sum|t|^n$ converge.

### Q28

> [!INDICATION]
> Série géométrique $\sum v_n(u)=\frac1{1-t(\dots)}$ ; interversion par convergence normale (Q27).

#### Solution

$\sum w_n(\theta)t^n=\frac1{2\pi}\int_{-\pi}^{\pi}\frac{du}{1-t\cos\theta-it\sin\theta\cos u}$.

### Q29

> [!INDICATION]
> Changement $v=\pi-u$ : $\cos(\pi-v)=-\cos v$, le dénominateur est pair en $\cos u$.

#### Solution

L'intégrale est nulle.

### Q30

> [!INDICATION]
> $u=\arctan v$ sur $]0,\pi/2[$, $\cos^2u=\frac1{1+v^2}$, $du=\frac{dv}{1+v^2}$, puis symétrie sur $[0,\pi]$.

#### Solution

$\int_0^\pi\frac{du}{1+a^2\cos^2u}=\frac{\pi}{\sqrt{1+a^2}}$.

### Q31

> [!INDICATION]
> Partie imaginaire nulle (Q29) ; partie réelle par Q30 avec $a^2=\frac{t^2\sin^2\theta}{(1-t\cos\theta)^2}$ et $1+a^2=\frac{1-2t\cos\theta+t^2}{(1-t\cos\theta)^2}$.

#### Solution

$\int_{-\pi}^{\pi}\frac{du}{1-t\cos\theta-it\sin\theta\cos u}=\frac{2\pi}{\sqrt{1-2t\cos\theta+t^2}}$.

### Q32

> [!INDICATION]
> Q28 + Q31 + Q25 : unicité des coefficients de la série entière en $t$.

#### Solution

$L_n(\cos\theta)=w_n(\theta)$.

### Q33

> [!INDICATION]
> Q25 vaut pour $x\in[-1,1]$ (ou par densité via $x=\cos\theta$).

#### Solution

$\sum L_n(x)t^n=\frac1{\sqrt{1-2xt+t^2}}$ pour $|t|<1$.

### Q34

> [!INDICATION]
> Par l'absurde : si $R(x)>1$, l'identité $(z^2-2xz+1)\sum L_n(x)z^n=1$ vaut pour $|z|<R(x)$ ; mais les racines de $z^2-2xz+1$ sont de module 1, ce qui contredit la convergence au-delà. Les singularités de la fonction génératrice sont à distance 1.

#### Solution

$R(x)=1$.

> [!METHODE]
> Les pôles de $t\mapsto(1-2xt+t^2)^{-1/2}$ sont $x\pm i\sqrt{1-x^2}$, de module $\sqrt{x^2+1-x^2}=1$ : le rayon vaut exactement la distance à la singularité.

# Partie VI — Quadrature de Gauss et erreur d'Hermite

### Q35

> [!INDICATION]
> Rolle itéré $2n-1$ fois.

#### Solution

$h^{(2n-1)}(c)=0$.

### Q36

> [!INDICATION]
> Évaluer $\sum\lambda_i\varepsilon_i=0$ en les polynômes de Lagrange $\ell_j$ de degré $n-1$.

#### Solution

$(\varepsilon_i)$ est libre.

### Q37

> [!INDICATION]
> $\dim\mathcal L(\mathbb R_{n-1}[X],\mathbb R)=n$ = cardinal de la base $(\varepsilon_i)$.

#### Solution

Unique décomposition $\psi=\sum\beta_k\varepsilon_k$.

### Q38

> [!INDICATION]
> Appliquer Q37 à $\psi(P)=\int_{-1}^1P(t)dt$.

#### Solution

Unique $(\alpha_1,\dots,\alpha_n)$ tel que $\int_{-1}^1P=\sum\alpha_kP(x_k)$ sur $\mathbb R_{n-1}[X]$.

### Q39

> [!INDICATION]
> Division euclidienne $P=QL_n+R$, $\deg R\le n-1$ ; $\int QL_n=\langle Q,L_n\rangle=0$ (Q18) ; $\int R=\sum\alpha_kR(x_k)=\sum\alpha_kP(x_k)$.

#### Solution

La formule vaut pour tout $P\in\mathbb R_{2n-1}[X]$ : quadrature de Gauss exacte jusqu'au degré $2n-1$.

### Q40

> [!INDICATION]
> Le noyau de $P\mapsto(P(x_i),P'(x_i))$ est contenu dans les multiples de $A_n^2$ (degré $2n$), donc réduit à $\{0\}$ dans $\mathbb R_{2n-1}[X]$ ; dimensions $2n=2n$ ⇒ bijectif.

> [!PIEGE]
> Un polynôme de degré $\le2n-1$ qui s'annule avec sa dérivée en $n$ points est nul.

#### Solution

Unique $H_n\in\mathbb R_{2n-1}[X]$ d'interpolation d'Hermite.

### Q41

> [!INDICATION]
> $g(t)=f(t)-H_n(t)-K\frac{A_n(t)^2}{(2n)!}$ avec $K=\frac{f(x)-H_n(x)}{A_n(x)^2}$ ; $g$ a $2n+1$ zéros, $g'$ en a $2n$ ; Q35 sur $g'$ donne $g^{(2n)}(c)=0$, et $g^{(2n)}=f^{(2n)}-K$ (car $(A_n^2)^{(2n)}=(2n)!$).

#### Solution

$f(x)-H_n(x)=\frac{A_n(x)^2}{(2n)!}f^{(2n)}(c)$.

### Q42

> [!INDICATION]
> Même raisonnement pour tout $y$ ; le cas $y=x_i$ est trivial.

#### Solution

$f(y)-H_n(y)=\frac{A_n(y)^2}{(2n)!}f^{(2n)}(c)$ pour tout $y$.

### Q43

> [!INDICATION]
> Majorer $|f-H_n|$ par Q42, puis $\int f-\sum\alpha_if(x_i)=\int(f-H_n)$ (Q38 avec $P=H_n$... en fait $\int H_n=\sum\alpha_kH_n(x_k)=\sum\alpha_kf(x_k)$).

#### Solution

$\left|\int_{-1}^1f-\sum\alpha_if(x_i)\right|\le\frac{M_{2n}(f)}{(2n)!}\int_{-1}^1A_n^2$.

### Q44

> [!INDICATION]
> $\int A_n^2=\frac{\|L_n\|^2}{a_n^2}=\frac{2}{(2n+1)a_n^2}$ ; Stirling : $a_n\sim\frac{2^n}{\sqrt{\pi n}}$.

#### Solution

$\int_{-1}^1A_n(t)^2dt\sim\frac{\pi}{4^n}$.

> [!METHODE]
> Stirling : $n!\sim\sqrt{2\pi n}(n/e)^n$, donc $a_n=\frac{(2n)!}{2^n(n!)^2}\sim\frac{2^n}{\sqrt{\pi n}}$, puis $\frac{2}{(2n+1)a_n^2}\sim\frac{2\pi n}{(2n+1)4^n}\sim\frac\pi{4^n}$.

---

## Bilan

- Legendre : $L_n=\frac{(X^2-1)^{(n)}}{2^nn!}$, $a_n=\frac{(2n)!}{2^n(n!)^2}$, $n$ racines simples dans $[-1,1]$ ; $\varphi(L_k)=k(k+1)L_k$ ; $\varphi$ autoadjoint pour $\int_{-1}^1$, $(L_n)$ orthogonale, $\|L_n\|^2=\frac2{2n+1}$.
- Fonction génératrice : $\sum L_n(x)t^n=\frac1{\sqrt{1-2xt+t^2}}$ (rayon 1), formule de Laplace $L_n(\cos\theta)=\frac1{2\pi}\int_{-\pi}^{\pi}(\cos\theta+i\sin\theta\cos u)^ndu$.
- Applications : Bessel ($\sum c_k^2\le\|P\|^2$), quadrature de Gauss exacte sur $\mathbb R_{2n-1}[X]$ avec les racines de $L_n$, interpolation d'Hermite $H_n$, erreur $\frac{A_n(x)^2}{(2n)!}f^{(2n)}(c)$, et $\int_{-1}^1A_n^2\sim\pi/4^n$.
- Formules à retenir : $a_n=\frac{(2n)!}{2^n(n!)^2}$ ; $\varphi(X^k)=k(k+1)X^k-k(k-1)X^{k-2}$ ; $\frac1{\sqrt{1-2xt+t^2}}$ ; $\frac{\pi}{\sqrt{1+a^2}}=\int_0^\pi\frac{du}{1+a^2\cos^2u}$ ; $\int_{-1}^1A_n^2=\frac{2}{(2n+1)a_n^2}\sim\frac\pi{4^n}$.
- Pièges : utiliser $Q_k$ (normalisé) et non $L_k$ dans Bessel (Q20) ; le noyau de l'application d'Hermite est trivial en degré $\le2n-1$ (Q40) ; $(A_n^2)^{(2n)}=(2n)!$ (Q41) ; dans Q39, c'est $\langle Q,L_n\rangle=0$ (Q18) qui fait marcher la division euclidienne.
- Conseils de rédaction du sujet : quand on réutilise une question, citer son numéro ; justifier les interversions (convergence normale) et les bords nuls (IPP).

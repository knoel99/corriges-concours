# CCINP TSI — Mathématiques 2025 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Contribution (copie source) | Claude Opus 4.8 | high · standard | non renseignée | — |
| Révision | mistral-large-4 | effort non renseigné · vitesse non renseignée | non renseignée | — |

Épreuve de 4 heures, calculatrice interdite. Un problème en trois parties indépendantes et un exercice, indépendants entre eux.

---

# PROBLÈME

Dans ce problème, $n$ désigne un entier naturel non nul et $E=\mathbb{R}_{2n}[X]$. Pour $Q=\sum_{k=0}^{2n}a_kX^k$, on définit $s(Q)=\sum_{k=0}^{2n}a_{2n-k}X^k$ (inversion de l'ordre des coefficients).

## Partie I — Étude d'une application linéaire

### Q1

On a $s(1)=X^{2n}$, $s(X^n)=X^n$ et $s(X^{2n})=1$.

$$s(1)=\boxed{X^{2n}}$$
$$s(X^n)=\boxed{X^n}$$
$$s(X^{2n})=\boxed{1}$$

### Q2

Soient $Q=\sum_{k=0}^{2n}a_kX^k\in E$, $R=\sum_{k=0}^{2n}b_kX^k\in E$ et $(\lambda,\mu)\in\mathbb{R}^2$. Alors
$$s(\lambda Q+\mu R)=\sum_{k=0}^{2n}(\lambda a_{2n-k}+\mu b_{2n-k})X^k.$$

D'où $s(\lambda Q+\mu R)=\lambda\,s(Q)+\mu\,s(R)$.
De plus $s(Q)$ est combinaison de monômes $X^k$ avec $k\in\llbracket0,2n\rrbracket$, donc $\deg s(Q)\le2n$ : $s(Q)\in E$.

**$s$ est un endomorphisme de $E$.**

### Q3

a) Pour $n=1$, $E=\mathbb{R}_2[X]$, base canonique $(1,X,X^2)$. Les images $s(1)=X^2$, $s(X)=X$, $s(X^2)=1$ donnent la matrice
$$M=\begin{pmatrix}0&0&1\\0&1&0\\1&0&0\end{pmatrix}.$$
$M$ est symétrique réelle, donc diagonalisable d'après le théorème spectral.

b) Soit $P=a+bX+cX^2$, de sorte que $s(P)=c+bX+aX^2$.

$s(P)=P\iff a=c$, donc $E_1(s)=\mathrm{Vect}(1+X^2,\,X)$ et $\dim E_1=2$.

$s(P)=-P\iff (b=0,\ c=-a)$, donc $E_{-1}(s)=\mathrm{Vect}(1-X^2)$ et $\dim E_{-1}=1$.

Comme $\dim E_1+\dim E_{-1}=3=\dim E$, il n'y a pas d'autre valeur propre : **les seules valeurs propres de $M$ sont $-1$ et $1$**.

c) La famille $\mathcal B=(1+X^2,\ X,\ 1-X^2)$ est une base de $E$ formée de vecteurs propres de $s$, et
$$\mathrm{Mat}_{\mathcal B}(s)=\mathrm{diag}(1,1,-1).$$

### Q4

a) Pour $Q=\sum_{k=0}^{2n}a_kX^k$, posons $b_k=a_{2n-k}$ les coefficients de $s(Q)$. Alors
$$s\bigl(s(Q)\bigr)=\sum_{k=0}^{2n}b_{2n-k}X^k.$$

Or $b_{2n-k}=a_k$, donc $\sum_{k=0}^{2n}b_{2n-k}X^k=Q$, c'est-à-dire $s\bigl(s(Q)\bigr)=Q$.
Donc $s\circ s=\mathrm{id}_E$ : **$s$ est une symétrie**. Son polynôme $X^2-1=(X-1)(X+1)$ est annulateur et scindé à racines simples, donc $s$ est diagonalisable et $\mathrm{Sp}(s)\subset\{-1,1\}$.

b) Pour $A_k=X^{2n-k}+X^k$ si $0\le k\le n$ et $A_k=X^k-X^{2n-k}$ si $n+1\le k\le 2n$ :
- si $0\le k\le n$ : $s(A_k)=A_k$, donc $A_k\in E_1(s)$ ;
- si $n+1\le k\le 2n$ : $s(A_k)=-A_k$, donc $A_k\in E_{-1}(s)$.

c) Les polynômes $A_0,\dots,A_n$ ont des degrés échelonnés $2n,2n-1,\dots,n$ : ils forment une famille libre de $E_1(s)$.

De même, $A_{n+1},\dots,A_{2n}$ ont des degrés échelonnés $n+1,\dots,2n$ : famille libre de $E_{-1}(s)$.

Les sous-espaces propres étant en somme directe, la concaténation $(A_0,\dots,A_{2n})$ est **libre**.

d) Cette famille libre a $2n+1=\dim E$ éléments : c'est une **base de $E$ formée de vecteurs propres**, donc $s$ est diagonalisable, avec
$$\dim E_1(s)=\boxed{n+1}$$
$$\dim E_{-1}(s)=\boxed{n}$$

## Partie II — Recherche des racines d'un vecteur propre de $s$

### Q5

a) $R_3=XR_2-R_1=\boxed{X^3-3X}$ et $R_4=XR_3-R_2=\boxed{X^4-4X^2+2}$.

b) Montrons par récurrence double deux propositions : $\deg R_k=k$, et pour tout $x\in\mathbb{C}^*$, $R_k\!\left(x+\tfrac1x\right)=x^k+\tfrac1{x^k}$.

L'initialisation ($k=1,2$) est immédiate. Si les propositions sont vraies aux rangs $k-1$ et $k$, alors pour $y=x+\tfrac1x$ :
$$R_{k+1}(y)=y\,R_k(y)-R_{k-1}(y)=\Bigl(x+\tfrac1x\Bigr)\!\bigl(x^k+x^{-k}\bigr)-\bigl(x^{k-1}+x^{-(k-1)}\bigr).$$

Le membre de droite se simplifie en $x^{k+1}+x^{-(k+1)}$.
Comme $\deg(XR_k)=k+1>\deg R_{k-1}=k-1$, on a $\deg R_{k+1}=k+1$. La récurrence double est établie.

c) Pour $x\ne0$, $x+\tfrac1x=a\iff x^2-ax+1=0$, de discriminant $\Delta=a^2-4$. Le produit des racines vaut $1\ne0$, donc aucune solution n'est nulle. Selon le signe de $\Delta$ :
- $|a|>2$ : deux solutions réelles distinctes $x=\dfrac{a\pm\sqrt{a^2-4}}{2}$ ;
- $|a|=2$ : une solution double $x=\dfrac a2=\pm1$ ;
- $|a|<2$ : deux solutions complexes conjuguées $x=\dfrac{a\pm i\sqrt{4-a^2}}{2}$.

### Q6

a) L'hypothèse $a_k=a_{2n-k}$ pour $k\in\llbracket0,n\rrbracket$ s'étend à tout $k$ par symétrie.

Donc $s(Q)=Q$ : **$Q$ est vecteur propre de $s$ pour la valeur propre $1$**.

b) $Q(0)=a_0=a_{2n}\ne0$, donc **$0$ n'est pas racine de $Q$**.

c) Pour $x\ne0$ et $y=x+\tfrac1x$, en développant $x^n\widetilde Q(y)$ à l'aide de Q5b et en réindexant grâce à la symétrie des coefficients :
$$x^n\widetilde Q(y)=\sum_{j=0}^{2n}a_jx^j.$$

Donc $x^n\widetilde Q(y)=Q(x)$.

Comme $x^n\ne0$, on a $Q(x)=0\iff\widetilde Q(y)=0$.

La recherche des $2n$ racines de $Q$ se ramène à celle des $n$ racines de $\widetilde Q$ : **on divise par deux le degré**.

d) i) Pour $Q=X^6+X^5-9X^4+2X^3-9X^2+X+1$ ($n=3$) :
$$\widetilde Q=a_3+a_2R_1+a_1R_2+a_0R_3.$$

En développant : $2-9X+(X^2-2)+(X^3-3X)$.

Soit $\widetilde Q=\boxed{X^3+X^2-12X}$.

ii) $\widetilde Q=X(X+4)(X-3)$, racines $y\in\{0,-4,3\}$. Pour chaque $y$, on résout $x^2-yx+1=0$, ce qui donne les six racines de $Q$ :
Les six racines de $Q$ sont :
$$i,\quad -i,\quad -2+\sqrt3,\quad -2-\sqrt3,\quad \frac{3+\sqrt5}{2},\quad \frac{3-\sqrt5}{2}.$$

## Partie III — Étude d'une variable aléatoire

### Q7

a) $\mathrm{Card}(\Omega)=2^3=8$. La coïncidence en $k=1$ est toujours réalisée ; celles en $k=0$ et $k=2$ sont équivalentes à $a_0=a_2$. Donc
$$Z=\begin{cases}3&\text{si }a_0=a_2,\\1&\text{si }a_0\ne a_2,\end{cases}\qquad \boxed{P(Z=1)=P(Z=3)=\tfrac12.}$$

b) $$E(Z)=\boxed{2}$$
$$V(Z)=\boxed{1}$$

### Q8

a) La ligne 5 simule $N=10000$ réalisations indépendantes de $Z$ et stocke les valeurs dans `Obs`.

b) `tabeff(Obs)` renvoie le vecteur des effectifs des valeurs de $Z$ ; `sum(Obs == i)` compte le nombre de fois où $Z$ vaut $i$.

c) Le diagramme en barres représente la **distribution empirique** de $Z$ (fréquences $f_i=\#\{Z=i\}/N$), qui approche sa loi par la loi des grands nombres.

### Q9

a) $Z_n=1$ presque sûrement : **$Z_n$ suit la loi certaine égale à $1$**.

b) Chaque $N_k$ suit la **loi uniforme sur $\llbracket1,p\rrbracket$** :
$$E(N_k)=\frac{p+1}{2}$$
$$V(N_k)=\frac{p^2-1}{12}$$

c) Pour $k\in\llbracket0,n-1\rrbracket$, $N_k$ et $N_{2n-k}$ sont indépendantes (coefficients distincts). Par la formule des probabilités totales avec le système complet $(N_{2n-k}=j)_{1\le j\le p}$ :
Par la formule des probabilités totales appliquée au système complet $(N_{2n-k}=j)_{1\le j\le p}$, et par indépendance, chaque terme du produit vaut $\frac1p$ :
$$\sum_{j=1}^{p}\frac1p\cdot\frac1p=\boxed{\frac1p}.$$

d) $Z_k\hookrightarrow\mathcal B\!\left(\tfrac1p\right)$ et les $Z_0,\dots,Z_{n-1}$ sont indépendantes (les paires $\{k,2n-k\}$ sont deux à deux disjointes), donc
$$Y=\sum_{k=0}^{n-1}Z_k\hookrightarrow\mathcal B\!\left(n,\tfrac1p\right).$$

e) Par symétrie $Z_k=Z_{2n-k}$ et $Z_n=1$, donc $Z=2Y+1$, d'où
$$E(Z)=\frac{2n}{p}+1,$$
$$V(Z)=\frac{4n(p-1)}{p^2}.$$

---

# EXERCICE

Équation $(E):\ xy''+y'+xy=0$ sur $\mathbb{R}$.

### Q10

a) i) En reportant la série $F(x)=\sum_{n\ge0}a_nx^n$ dans $(E)$ et par unicité du DSE :
$$a_1=\boxed{0}$$
$$\forall n\ge2,\ \ a_n=-\dfrac1{n^2}a_{n-2}.$$

ii) Tous les $a_{2p+1}$ sont nuls.

iii) $$\boxed{a_{2p}=(-1)^p\frac{a_0}{4^p(p!)^2}.}$$

b) La série obtenue a un rayon de convergence $+\infty$ (règle de d'Alembert : $|u_{p+1}/u_p|=|x|^2/(2p+2)^2\to0$) et vérifie $(E)$. Les solutions de $(E)$ développables en série entière forment la **droite vectorielle** $\mathrm{Vect}(F)$ où $F(0)=1$.

### Q11

L'intégrale $\displaystyle\int_0^1\frac{\cos(xt)}{\sqrt{1-t^2}}\,\mathrm dt$ est généralisée en $1$ uniquement, et converge absolument car $\left|\frac{\cos(xt)}{\sqrt{1-t^2}}\right|\le\frac{1}{\sqrt{1-t^2}}$ avec $\int_0^1\frac{\mathrm dt}{\sqrt{1-t^2}}=\frac\pi2<+\infty$.

### Q12

Par le changement de variable $t=\sin\theta$ ($\mathcal C^1$, strictement croissante sur $[0,\tfrac\pi2]$, $\cos\theta\ge0$) :
$$G(x)=\int_0^{\pi/2}\cos(x\sin\theta)\,\mathrm d\theta=\int_0^1\frac{\cos(xt)}{\sqrt{1-t^2}}\,\mathrm dt.$$

Donc $G(x)=\boxed{H(x)}$.

### Q13

a) Par récurrence : $\varphi^{(n)}(x)=\omega^n\cos\!\bigl(\omega x+n\tfrac\pi2\bigr)$.

b) Par récurrence sur $n$, pour tout $x\in\mathbb R$ et $\theta\in[0,\tfrac\pi2]$ :
$$\frac{\partial^n g}{\partial x^n}(x,\theta)=(\sin\theta)^n\cos\!\Bigl(x\sin\theta+n\tfrac\pi2\Bigr),$$
continue sur $\mathbb R\times[0,\tfrac\pi2]$.

c) $\left|\frac{\partial^n g}{\partial x^n}(x,\theta)\right|\le1$, et la constante $1$ est intégrable sur $[0,\tfrac\pi2]$.

### Q14

On sait que $|G^{(n)}(x)|\le\int_0^{\pi/2}1\,\mathrm d\theta=\frac\pi2$ (Q13c).

Par la formule de Taylor avec reste intégral à l'ordre $N$ en $0$, le reste est majoré par $\frac\pi2\frac{|x|^{N+1}}{(N+1)!}$, qui tend vers $0$.

**$G$ est développable en série entière sur $\mathbb R$**, de rayon $+\infty$.

### Q15

a) $$\boxed{G(0)=\frac\pi2.}$$

b) En exprimant $G$, $G'$, $G''$ via Q13b et par intégration par parties ($u=\cos\theta$, $\mathrm dv=\cos\theta\cos(x\sin\theta)\,\mathrm d\theta$, $v=\tfrac1x\sin(x\sin\theta)$) :
$$\boxed{G'(x)=-x\bigl(G''(x)+G(x)\bigr).}$$

c) Donc $xG''+G'+xG=0$ : $G$ est solution de $(E)$. Comme $G$ est développable en série entière (Q14) et que ces solutions forment $\mathrm{Vect}(F)$ (Q10b) :
$$\boxed{F(x)=\frac2\pi\,G(x)=\frac2\pi\,H(x).}$$

### Q16

a) Pour tout $x$ et tout $\alpha\in]0,1[$ : $\left|\int_\alpha^1 h(x,t)\,\mathrm dt\right|\le\int_\alpha^1\frac{\mathrm dt}{\sqrt{1-t^2}}=\frac\pi2-\arcsin\alpha\xrightarrow[\alpha\to1^-]{}0$.

b) Sur $[0,\alpha]$, intégration par parties avec $\psi(t)=(1-t^2)^{-1/2}\in\mathcal C^1$ : crochet et intégrale sont en $O(1/x)$, donc $\int_0^\alpha h(x,t)\,\mathrm dt\to0$ quand $x\to+\infty$.

c) En découpant $[0,1]=[0,\alpha]\cup[\alpha,1]$ avec $\alpha$ fixé par a) : pour $x$ assez grand, $|H(x)|<\varepsilon$. Donc
$$\boxed{\lim_{x\to+\infty}F(x)=0.}$$

### Q17

Même méthode avec $H'(x)=-\int_0^1\frac{t\sin(xt)}{\sqrt{1-t^2}}\,\mathrm dt$ : le terme de bord près de $1$ est contrôlé par $\int_\alpha^1\frac{t\,\mathrm dt}{\sqrt{1-t^2}}=\sqrt{1-\alpha^2}\to0$, et sur $[0,\alpha]$ une intégration par parties donne un $O(1/x)$. D'où
$$\boxed{\lim_{x\to+\infty}F'(x)=0.}$$

**FIN**

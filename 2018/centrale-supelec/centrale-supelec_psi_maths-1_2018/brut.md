# Centrale-Supélec PSI — Maths 1 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L’épreuve « Autour des matrices de Toeplitz » dure 4 heures, calculatrices autorisées. Ses 44 questions se répartissent en trois parties indépendantes : exemples de réduction, diagonalisation des matrices circulantes, puis étude des matrices cycliques. Dans la dernière partie, un changement de base permet de rendre constantes, une à une, les diagonales d’une matrice compagnon.

## Partie I — Généralités et quelques exemples

### I.A – Généralités

### Q1
#### Solution

Pour $1-n\le k\le n-1$, soit $D_k$ la matrice dont le coefficient $(i,j)$ vaut $1$ si $j-i=k$, et $0$ sinon. Par définition,
$$T(t_{1-n},\ldots,t_{n-1})=\sum_{k=1-n}^{n-1}t_kD_k.$$
Ainsi, $\operatorname{Toep}_n(\mathbb C)$ est un espace engendré, donc un sous-espace vectoriel de $\mathcal M_n(\mathbb C)$. Les supports des $D_k$ sont non vides et deux à deux disjoints : dans une combinaison linéaire nulle, la lecture d’un coefficient de chaque diagonale donne la nullité du scalaire correspondant. **Les $D_k$ forment donc une base**, et
$$\boxed{\dim\operatorname{Toep}_n(\mathbb C)=2n-1}$$

### Q2
#### Solution

De $AB=BA$, on déduit par récurrence que $A^iB=BA^i$, puis que $A^iB^j=B^jA^i$ pour tous entiers naturels $i,j$. Si $P=\sum_i p_iX^i$ et $Q=\sum_j q_jX^j$, la distributivité donne
$$\begin{aligned}
P(A)Q(B)&=\sum_{i,j}p_iq_j A^iB^j\\
&=\sum_{i,j}p_iq_j B^jA^i\\
&=Q(B)P(A).
\end{aligned}$$

### I.B – Cas de la dimension 2

### Q3
#### Solution

Le déterminant de $XI_2-A$ donne
$$\boxed{\chi_A(X)=(X-a)^2-bc}$$

### Q4
#### Solution

Si $bc\ne0$, les deux racines $a\pm\sqrt{bc}$ sont distinctes, donc $A$ est diagonalisable sur $\mathbb C$. Si $bc=0$, la seule valeur propre est $a$. Une matrice diagonalisable de seule valeur propre $a$ est semblable, donc égale, à $aI_2$. La réciproque est immédiate. Ainsi,
$$\boxed{A\text{ est diagonalisable}\ \Longleftrightarrow\ bc\ne0\ \text{ ou }\ (b,c)=(0,0)}$$

### Réduction d’une matrice sous forme de Toeplitz

### Q5
#### Solution

Le polynôme caractéristique de $M$ est scindé sur $\mathbb C$. S’il a deux racines distinctes $\alpha,\beta$, une base propre donne la matrice $\operatorname{diag}(\alpha,\beta)$.

Sinon, soit $\alpha$ la racine double. Complétons un vecteur propre en une base. La matrice obtenue est triangulaire supérieure, de premier coefficient diagonal $\alpha$. Le second coefficient diagonal est aussi $\alpha$ puisque le polynôme caractéristique est $(X-\alpha)^2$. On obtient bien la **seconde forme demandée** :
$$\begin{pmatrix}\alpha&\gamma\\0&\alpha\end{pmatrix},\qquad \gamma\in\mathbb C.$$

### Q6
#### Solution

La seconde forme de Q5 est déjà de Toeplitz. Dans le cas de deux valeurs propres distinctes, soient $u,v$ des vecteurs propres associés à $\alpha,\beta$. Dans la base $(u+v,u-v)$, la matrice est
$$\frac12\begin{pmatrix}\alpha+\beta&\alpha-\beta\\\alpha-\beta&\alpha+\beta\end{pmatrix}.$$
Ses coefficients diagonaux sont égaux. **Toute matrice complexe d’ordre deux est donc semblable à une matrice de Toeplitz.**

### I.C – Un autre cas particulier : les matrices tridiagonales

### Q7
#### Solution

Avec $x_0=x_{n+1}=0$, la ligne $j$ de l’équation propre s’écrit, pour $1\le j\le n$,
$$cx_{j-1}+(a-\lambda)x_j+bx_{j+1}=0.$$
Comme $b\ne0$, les termes $x_0,x_1$ déterminent une unique suite par la récurrence
$$\boxed{bx_{k+2}+(a-\lambda)x_{k+1}+cx_k=0\qquad(k\ge0)}$$
Les $n$ équations précédentes assurent qu’elle reprend les coordonnées prescrites et vaut bien zéro au rang $n+1$.

### Q8
#### Solution

Le polynôme caractéristique de la récurrence est $bX^2+(a-\lambda)X+c$. Les racines sont non nulles car $c\ne0$. Pour des constantes complexes $\alpha,\beta$, **le terme général** est :
- $x_k=\alpha r_1^k+\beta r_2^k$ si les racines $r_1,r_2$ sont distinctes ;
- $x_k=(\alpha+\beta k)r^k$ si la racine $r$ est double.

### Q9
#### Solution

Dans le cas d’une racine double, $x_0=0$ impose $\alpha=0$. Puis $x_{n+1}=0$ impose $\beta(n+1)r^{n+1}=0$. Comme $r\ne0$, on aurait $\beta=0$, en contradiction avec la non-nullité du vecteur propre. **Les deux racines sont distinctes.**

### Q10
#### Solution

Le terme constant $c$ est non nul, donc aucune racine n’est nulle. Dans le premier cas de Q8, la condition en $0$ donne $x_k=\alpha(r_1^k-r_2^k)$, avec $\alpha\ne0$. La condition en $n+1$ donne alors $r_1^{n+1}=r_2^{n+1}$. Ainsi,
$$\boxed{r_1/r_2\in\mathbb U_{n+1}\setminus\{1\}}$$

### Q11
#### Solution

Les relations de Viète donnent
$$\begin{aligned}
r_1r_2&=c/b,\\
r_1+r_2&=(\lambda-a)/b.
\end{aligned}$$
D’après Q10, il existe $\ell\in\{1,\ldots,n\}$ tel que $r_1/r_2=e^{2\mathrm i\theta}$ avec $\theta=\ell\pi/(n+1)$. Posons $\rho=br_2e^{\mathrm i\theta}$. Alors $\rho^2=b^2r_1r_2=bc$. Les racines s’écrivent $(\rho/b)e^{\mathrm i\theta}$ et $(\rho/b)e^{-\mathrm i\theta}$. Leur somme donne
$$\boxed{\lambda=a+2\rho\cos\!\left(\frac{\ell\pi}{n+1}\right)}$$

### Q12
#### Solution

En substituant ces expressions dans $x_k=\alpha(r_1^k-r_2^k)$ et en utilisant la formule d’Euler, on trouve
$$\boxed{x_k=2\mathrm i\alpha\left(\frac{\rho}{b}\right)^k\sin\!\left(\frac{\ell k\pi}{n+1}\right)\qquad(0\le k\le n+1)}$$

### Q13
#### Solution

Fixons une racine carrée $\rho$ de $bc$. Pour chaque $\ell$ de $1$ à $n$, posons $\theta_\ell=\ell\pi/(n+1)$ et $\lambda_\ell=a+2\rho\cos\theta_\ell$. Les nombres $(\rho/b)e^{\pm\mathrm i\theta_\ell}$ ont pour produit $c/b$ et pour somme $(\lambda_\ell-a)/b$. Ils satisfont donc (I.1) pour $\lambda=\lambda_\ell$. Par différence de leurs puissances, la suite
$$v_k^{(\ell)}=(\rho/b)^k\sin(k\theta_\ell)$$
vérifie la récurrence de Q7. Elle s’annule en $0$ et en $n+1$, mais pas en $1$. Ses termes de rangs $1$ à $n$ constituent donc un vecteur propre.

Les $\theta_\ell$ sont distincts dans $(0,\pi)$, où le cosinus est strictement décroissant. Comme $\rho\ne0$, on a obtenu $n$ valeurs propres distinctes. **La matrice est diagonalisable**, de spectre
$$\boxed{\operatorname{Sp}(A_n)=\left\{a+2\rho\cos\!\left(\frac{\ell\pi}{n+1}\right):1\le\ell\le n\right\}}$$

## Partie II — Matrices circulantes

### Q14
#### Solution

Dans la base canonique indexée cycliquement, $M_ne_j=e_{j-1}$ avec $e_0=e_n$. Par itération, $(M_n^p)_{ij}$ vaut $1$ si $j-i\equiv p\pmod n$, et $0$ sinon. En particulier,
$$\begin{aligned}
M_n^p&=D_p+D_{p-n} &&(1\le p<n),\\
M_n^n&=I_n.
\end{aligned}$$
Ainsi **$M_n$ est inversible, d’inverse $M_n^{n-1}$**, et $X^n-1$ en est un polynôme annulateur.

### Q15
#### Solution

Le polynôme annulateur $X^n-1$ est scindé à racines simples sur $\mathbb C$, donc $M_n$ est diagonalisable. Pour $0\le j<n$, posons $\zeta_j=\omega_n^j$ et
$$v_j=(1,\zeta_j,\ldots,\zeta_j^{n-1})^{\mathsf T}.$$
Le décalage des coordonnées et l’égalité $\zeta_j^n=1$ donnent $M_nv_j=\zeta_jv_j$. Les $n$ valeurs $\zeta_j$ sont distinctes. **Le spectre est $\mathbb U_n$ et $(v_0,\ldots,v_{n-1})$ est une base propre.**

### Q16
#### Solution

Les colonnes de $\Phi_n$ sont, dans l’ordre, les vecteurs de la base de Q15. La matrice $\Phi_n$ est donc inversible et
$$\boxed{\Phi_n^{-1}M_n\Phi_n=\operatorname{diag}(1,\omega_n,\ldots,\omega_n^{n-1})}$$

### Q17
#### Solution

Pour une circulante $A$ de première ligne $(t_0,\ldots,t_{n-1})$, le coefficient $(i,j)$ vaut $t_s$, où $s$ est le reste de $j-i$ modulo $n$. Par Q14, ce coefficient est aussi celui de $\sum_{k=0}^{n-1}t_kM_n^k$. Ainsi $A=P(M_n)$ avec
$$\boxed{P(X)=\sum_{k=0}^{n-1}t_kX^k}$$

### Q18
#### Solution

Écrivons $P=(X^n-1)Q+R$, avec $R=0$ ou $\deg R<n$. Comme $M_n^n=I_n$, on a $P(M_n)=R(M_n)$. Si $R=\sum_{k=0}^{n-1}r_kX^k$, la formule de Q14 montre que **$R(M_n)$ est la circulante de première ligne $(r_0,\ldots,r_{n-1})$**.

### Q19
#### Solution

Par Q17 et Q18, les circulantes forment $\mathbb C[M_n]$, image de l’application linéaire $P\mapsto P(M_n)$. C’est un sous-espace de $\operatorname{Toep}_n(\mathbb C)$. Il est stable par produit puisque $P(M_n)Q(M_n)=(PQ)(M_n)$. Enfin, $M_n$ est une matrice de permutation, donc $M_n^{\mathsf T}=M_n^{-1}=M_n^{n-1}$. Ainsi
$$P(M_n)^{\mathsf T}=P(M_n^{n-1})\in\mathbb C[M_n].$$
**Les trois stabilités sont établies.**

### Q20
#### Solution

Pour $A=P(M_n)$, on a $Av_j=P(\zeta_j)v_j$. La base de Q15 est donc une base propre de $A$, même si certaines des valeurs $P(\zeta_j)$ coïncident. **Toute circulante est diagonalisable sur $\mathbb C$**, avec pour valeurs propres, énumérées avec multiplicité,
$$\boxed{\lambda_j=\sum_{k=0}^{n-1}t_k\omega_n^{jk}\qquad(0\le j<n)}$$

## Partie III — Étude des matrices cycliques

### III.A – Endomorphismes et matrices cycliques

### Q21
#### Solution

Notons $f=f_M$. Si $b_j=f^{j-1}(x_0)$, pour $1\le j\le n$, forment une base, on a $f(b_j)=b_{j+1}$ pour $j<n$. En écrivant $f(b_n)=\sum_{j=1}^n a_{j-1}b_j$, on obtient dans cette base exactement $C(a_0,\ldots,a_{n-1})$.

Réciproquement, si $S^{-1}MS=C$, alors $M^jSe_1=SC^je_1=Se_{j+1}$ pour $0\le j<n$. Les colonnes de $S$ forment une base, donc $Se_1$ est cyclique. **Les deux propositions sont équivalentes.**

### III.A.1) Cas d’un endomorphisme diagonalisable

### Q22
#### Solution

La matrice des itérés dans la base propre a pour coefficient $(i,j)$ le nombre $u_i\lambda_i^{j-1}$. Si un $u_i$ est nul, une ligne est nulle ; si deux valeurs propres coïncident et que les $u_i$ sont non nuls, deux lignes sont proportionnelles.

Réciproquement, supposons les $u_i$ non nuls et les $\lambda_i$ distincts. Une relation entre les itérés s’écrit $P(f_M)u=0$ avec $\deg P<n$ ou $P=0$. Elle impose $u_iP(\lambda_i)=0$ pour tout $i$. Le polynôme $P$ s’annule en $n$ points distincts, donc est nul. La famille de $n$ vecteurs est libre, donc est une base. La condition cherchée est
$$\boxed{\forall i,\ u_i\ne0\quad\text{et}\quad\forall i\ne j,\ \lambda_i\ne\lambda_j}$$

### Q23
#### Solution

D’après Q22, l’existence d’un vecteur cyclique exige $n$ valeurs propres distinctes. Cette condition suffit en prenant $u=\sum_{i=1}^n e_i$. **Un endomorphisme diagonalisable est cyclique si et seulement si son spectre a $n$ éléments.** Alors ses vecteurs cycliques sont ceux qui ont une composante non nulle sur chacune des droites propres, dans leur décomposition en somme directe.

### III.A.2) Éléments propres de la matrice compagnon

### Q24
#### Solution

Notons $C=C(a_0,\ldots,a_{n-1})$. L’équation propre donne $\lambda x_1=a_0x_n$ et, pour $2\le j\le n$,
$$x_{j-1}=\lambda x_j-a_{j-1}x_n.$$
Posons $p_n=1$ et $p_{j-1}=Xp_j-a_{j-1}$ pour $j$ décroissant de $n$ à $2$. Les $n-1$ dernières lignes équivalent à $x_j=p_j(\lambda)x_n$ pour tout $j$. Un vecteur solution non nul a donc $x_n\ne0$. La première ligne équivaut alors à $H(\lambda)=0$, où
$$\boxed{H(X)=Xp_1(X)-a_0=X^n-\sum_{m=0}^{n-1}a_mX^m}$$
Réciproquement, si $H(\lambda)=0$, le choix $x_n=1$ donne une solution non nulle. **Les valeurs propres sont exactement les racines de $H$.**

### Q25
#### Solution

En développant la récurrence de Q24, on obtient, avec la convention de la somme vide,
$$p_j(X)=X^{n-j}-\sum_{m=j}^{n-1}a_mX^{m-j}\qquad(1\le j\le n).$$
Pour toute racine $\lambda$ de $H$, le seul paramètre libre est $x_n$, d’où
$$\boxed{E_\lambda(C)=\mathbb C\,(p_1(\lambda),\ldots,p_n(\lambda))^{\mathsf T}}$$
Le générateur a pour dernière coordonnée $1$ : **la dimension est un**.

### Q26
#### Solution

Par similitude, chaque sous-espace propre d’une matrice cyclique est de dimension un. La somme directe des sous-espaces propres a donc pour dimension le nombre de valeurs propres distinctes. **La matrice est diagonalisable si et seulement si elle a $n$ valeurs propres distinctes**, c’est-à-dire si le polynôme $H$ de sa forme compagnon est à racines simples.

### III.A.3) Commutant d’un endomorphisme cyclique

### Q27
#### Solution

Chaque puissance de $f_M$ commute avec $f_M$, de même que toute combinaison linéaire de ces puissances. Donc **$P(f_M)\in\mathcal C(f_M)$**.

### Q28
#### Solution

Posons $f=f_M$. Il existe d’uniques scalaires $\alpha_j$ tels que
$$g(x_0)=\sum_{j=0}^{n-1}\alpha_j f^j(x_0).$$
Soit $P=\sum_{j=0}^{n-1}\alpha_jX^j$. Comme $g$ et $P(f)$ commutent avec $f$, on a pour $0\le k<n$,
$$\begin{aligned}
g(f^kx_0)&=f^k g(x_0)\\
&=f^kP(f)x_0\\
&=P(f)f^kx_0.
\end{aligned}$$
Les deux endomorphismes coïncident sur la base cyclique. Ainsi,
$$\boxed{g=\sum_{j=0}^{n-1}\alpha_j f^j}$$

### Q29
#### Solution

Les deux inclusions précédentes donnent
$$\boxed{\mathcal C(f_M)=\mathbb C[f_M]=\operatorname{Vect}(\mathrm{Id},f_M,\ldots,f_M^{n-1})}$$
Les $n$ puissances indiquées sont libres : une relation entre elles, appliquée à $x_0$, est une relation entre les vecteurs de la base cyclique. Le commutant est donc de dimension $n$.

### III.A.4) Cas de la matrice $N$

### Q30
#### Solution

La matrice $N$ est triangulaire à diagonale nulle, donc $\chi_N=X^n$. Elle vérifie $Ne_j=e_{j+1}$ pour $j<n$ et $Ne_n=0$. Par conséquent **sa seule valeur propre est $0$, de sous-espace propre $\ker N=\mathbb Ce_n$**. Ce sous-espace étant de dimension $1<n$, $N$ n’est pas diagonalisable.

### Q31
#### Solution

Pour $0\le j<n$, on a $N^je_1=e_{j+1}$. La famille obtenue est la base canonique. **$N$ est cyclique, de vecteur cyclique $e_1$.**

### Q32
#### Solution

Par Q29 et Q31, le commutant de $N$ est engendré par les $N^j$ pour $0\le j<n$. Or $N^j=D_{-j}$ : la puissance décale les vecteurs de la base de $j$ places et les annule lorsqu’ils sortent de la base. Ainsi ses combinaisons linéaires sont **exactement les matrices de Toeplitz triangulaires inférieures**.

### III.B – Quelques résultats de calcul matriciel dans $\mathcal M_n(\mathbb R)$

On travaille désormais sur $\mathbb R$. Une composante diagonale d’ordre extérieur à $[1-n,n-1]$ est prise nulle, conformément à la convention sur $\Delta_k$.

### Q33
#### Solution

Dans $(AB)_{pq}=\sum_h a_{ph}b_{hq}$, un terme non nul impose $h-p=i$ et $q-h=j$. Il impose donc $q-p=i+j$. **Le produit appartient à $\Delta_{i+j}$** ; il est nul si cette diagonale n’existe pas.

### Q34
#### Solution

Décomposons $A$ et $B$ en composantes diagonales. Chaque produit $A^{(r)}B^{(s)}$ qui intervient a ses indices $r\ge i$ et $s\ge j$. Par Q33, il est dans $\Delta_{r+s}$, donc dans $H_{i+j}$. Par sommation,
$$\boxed{AB\in H_{i+j}}$$

### III.B.1) Conjugaison par $I_n+C$

### Q35
#### Solution

Comme $C^n=0$, la somme géométrique finie vérifie
$$\left(I_n+C\right)\sum_{p=0}^{n-1}(-C)^p=I_n-(-C)^n=I_n.$$
Les deux facteurs commutent. Ainsi $I_n+C$ est inversible et
$$\boxed{(I_n+C)^{-1}=\sum_{p=0}^{n-1}(-1)^pC^p}$$

### Q36
#### Solution

Par Q33, $C^p\in\Delta_{p(k+1)}$ pour $p\ge0$, avec $C^0=I_n$. Comme $k+1\ge1$, l’espace d’ordre $n(k+1)$ est nul. Ainsi $C^n=0$, et Q35 donne l’inversibilité de $P$ ainsi que
$$\boxed{P^{-1}\in\bigoplus_{p=0}^{n-1}\Delta_{p(k+1)}}$$
En particulier, $P^{-1}\in H_0$ et $P^{-1}-I_n\in H_{k+1}$.

### Q37
#### Solution

On a l’identité
$$\varphi(M)-M=P^{-1}(MC-CM).$$
Si $M\in\Delta_i$, le facteur $MC-CM$ est dans $\Delta_{i+k+1}$. Comme $P^{-1}\in H_0$, Q34 place le produit dans $H_{i+k+1}\subset H_{k+1}$ pour $i\ge0$. Ainsi **$M'=\varphi(M)-M$ convient**.

### Q38
#### Solution

Posons $D=NC-CN$. Comme $N\in\Delta_{-1}$, on a $D\in\Delta_k$. L’identité de Q37 appliquée à $N$ donne
$$\varphi(N)=N+D+(P^{-1}-I_n)D.$$
Le dernier terme appartient à $H_{2k+1}$ par Q34 et Q36, donc à $H_{k+1}$ car $k\ge0$. C’est **le reste $N'$ demandé**.

### Q39
#### Solution

Comme $T\in H_0$, on a $TC-CT\in H_{k+1}$, donc $\varphi(T)-T=P^{-1}(TC-CT)\in H_{k+1}$. Par Q38, il existe alors $R\in H_{k+1}$ tel que
$$B=A+(NC-CN)+R.$$
Le premier terme est dans $H_{-1}$ et le deuxième dans $\Delta_k$. Ainsi **$B\in H_{-1}$** et, par identification des composantes,
$$\begin{aligned}
B^{(i)}&=A^{(i)} &&(-1\le i\le k-1),\\
B^{(k)}&=A^{(k)}+NC-CN.
\end{aligned}$$

### III.C – L’opérateur de Sylvester

### Q40
#### Solution

L’équation $\mathcal S(X)=0$ signifie $NX=XN$. Par Q32, $X$ est une matrice de Toeplitz triangulaire inférieure. Les coefficients de son développement sur les $N^j$ sont les entrées de sa première colonne, donc réels si $X$ est réelle. Réciproquement, toutes ces matrices commutent avec $N$. Ainsi
$$\boxed{\ker\mathcal S=\operatorname{Vect}_{\mathbb R}(I_n,N,\ldots,N^{n-1})}$$

### Q41
#### Solution

Multiplier à droite ou à gauche par $N\in\Delta_{-1}$ envoie $\Delta_{k+1}$ dans $\Delta_k$ par Q33. Multiplier par $N^{\mathsf T}\in\Delta_1$ envoie de même $\Delta_k$ dans $\Delta_{k+1}$. Par différence,
$$\begin{aligned}
\mathcal S(\Delta_{k+1})&\subset\Delta_k,\\
\mathcal S^*(\Delta_k)&\subset\Delta_{k+1}.
\end{aligned}$$

### Q42
#### Solution

Par cyclicité de la trace,
$$\begin{aligned}
\langle\mathcal S_{k+1}X,Y\rangle
&=\operatorname{tr}\big((X^{\mathsf T}N^{\mathsf T}-N^{\mathsf T}X^{\mathsf T})Y\big)\\
&=\operatorname{tr}\big(X^{\mathsf T}(N^{\mathsf T}Y-YN^{\mathsf T})\big)\\
&=\langle X,\mathcal S^*_kY\rangle .
\end{aligned}$$
Pour $Y\in\Delta_k$, être orthogonal à l’image de $\mathcal S_{k+1}$ équivaut donc à ce que $\mathcal S^*_kY$ soit orthogonal à tout $\Delta_{k+1}$. Or $\mathcal S^*_kY$ appartient à ce dernier espace, donc doit être nul. En prenant le supplémentaire orthogonal dans $\Delta_k$, on obtient
$$\boxed{\Delta_k=\ker(\mathcal S^*_k)\overset{\perp}{\oplus}\operatorname{Im}(\mathcal S_{k+1})}$$

### Q43
#### Solution

Pour $0\le k<n$, le noyau admis pour $\mathcal S^*$ donne $\ker(\mathcal S^*_k)=\mathbb R D_k$. Par Q42, écrivons $A^{(k)}=\tau D_k+Y$ avec $Y\in\operatorname{Im}(\mathcal S_{k+1})$. Choisissons $C\in\Delta_{k+1}$ tel que $NC-CN=-Y$ et posons
$$L=(I_n+C)^{-1}A(I_n+C).$$
Par Q39, **$L^{(k)}=\tau D_k$ et $L^{(i)}=A^{(i)}$ pour $-1\le i<k$**. La matrice $L$ est bien semblable à $A$. Pour $k\ge n$, il n’y a pas de diagonale d’ordre $k$ et $L=A$ convient.

### Q44
#### Solution

Une matrice réelle cyclique est semblable sur $\mathbb R$ à une matrice compagnon par l’argument de Q21. Même si la cyclicité a été donnée sur $\mathbb C$, un vecteur cyclique $u+\mathrm i v$, avec $u,v$ réels, fournit un vecteur cyclique réel : le polynôme
$$h(t)=\det\big(u+tv,M(u+tv),\ldots,M^{n-1}(u+tv)\big)$$
est non nul en $\mathrm i$, donc non nul en au moins un réel.

La matrice compagnon s’écrit $A_0=N+T_0$ avec $T_0$ triangulaire supérieure, puisque seule la dernière colonne est ajoutée à $N$. Appliquons Q43 pour $k=0,1,\ldots,n-1$, chaque fois à la matrice obtenue au pas précédent. Par Q39, la matrice reste dans $H_{-1}$ avec sa sous-diagonale égale à celle de $N$, donc reste de la forme $N+T$. Le pas $k$ rend constante la diagonale d’ordre $k$ sans modifier les précédentes. Au terme du procédé, toutes les diagonales sont constantes, celles d’ordre inférieur à $-1$ étant nulles. Par transitivité de la similitude, **toute matrice cyclique réelle est semblable sur $\mathbb R$ à une matrice de Toeplitz**.

## Bilan

Les tridiagonales étudiées ont un spectre simple décrit par des cosinus ; les circulantes partagent une même base propre donnée par les racines de l’unité. Pour une matrice cyclique, le commutant est l’espace de ses polynômes. Enfin, la décomposition orthogonale de chaque espace diagonal fournit les conjugaisons qui transforment sa forme compagnon en forme de Toeplitz.

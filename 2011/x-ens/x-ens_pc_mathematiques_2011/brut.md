# X–ENS–ESPCI PC — Mathématiques 2011 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · ultrafast | 04/12/2026 | — |

## Première partie — La fonction $\Gamma$

### Question 1a

Pour $s>0$, l’intégrande est équivalent à $x^{s-1}$ en zéro, où cette puissance est intégrable. À l’infini, $x^{s-1}e^{-x/2}$ est bornée, donc $x^{s-1}e^{-x}=O(e^{-x/2})$. La fonction est continue entre ces deux bornes. **L’intégrale $\Gamma(s)$ converge et est strictement positive.**

### Question 1b

On a $\Gamma(1)=1$. Pour $s>0$, une intégration par parties donne $\Gamma(s+1)=s\Gamma(s)$, le terme $x^s e^{-x}$ tendant vers zéro aux deux extrémités. Par récurrence, $\boxed{\Gamma(m)=(m-1)!}$ pour tout entier $m\geq1$.

### Question 1c

Fixons $0<a<b$. Pour $s\in[a,b]$, on majore l’intégrande par $e^{-x}x^{a-1}$ sur $(0,1]$ et par $e^{-x}x^{b-1}$ sur $[1,+\infty)$. Ces deux majorants sont intégrables par 1a. La continuité en $s$ pour tout $x>0$ et le théorème de continuité sous l’intégrale donnent la continuité sur $[a,b]$, donc **sur $(0,+\infty)$**.

### Question 2a

Pour $0\leq x\leq m$, l’inégalité $1-x/m\leq e^{-x/m}$ entre réels positifs ou nuls donne $(1-x/m)^m\leq e^{-x}$. Pour $x$ fixé, dès que $m>x$, $m\log(1-x/m)=-x+O(1/m)$. L’exponentiation donne **la limite $e^{-x}$**.

### Question 2b

Posons $I_m(s)=\int_0^1(1-u)^m u^{s-1}\,du$. Pour $m\geq1$, intégrer $u^{s-1}$ et dériver $(1-u)^m$ donne $I_m(s)=mI_{m-1}(s+1)/s$, les termes de bord étant nuls. Comme $I_0(s+m)=1/(s+m)$, la substitution $x=mu$ fournit, pour $m\ge1$,

$$\int_0^m (1-x/m)^m x^{s-1}\,dx=m^sI_m(s)=\frac{m!\,m^s}{s(s+1)\cdots(s+m)}.$$

### Question 2c

Sur $(0,+\infty)$, prolonger l’intégrande de 2b par zéro au-delà de $m$. Il tend simplement vers $e^{-x}x^{s-1}$ et, par 2a, est dominé par cette même fonction intégrable. La convergence dominée et 2b donnent

$$\boxed{\Gamma(s)=\lim_{m\to\infty}\frac{m!\,m^s}{s(s+1)\cdots(s+m)}.}$$

## Deuxième partie — Matrices positives et produit de Hadamard

### Question 3

La forme quadratique est $q(x,y)=ax^2+2bxy+dy^2$. Si elle est positive, $a=q(1,0)\geq0$ et $d=q(0,1)\geq0$. Si $a>0$, $q(-b/a,1)=d-b^2/a\geq0$. Si $a=0$, $q(x,1)=2bx+d$ ne peut rester positive ou nulle pour tout $x$ que si $b=0$. Dans les deux cas $ad-b^2\geq0$.

Réciproquement, supposons $a,d,ad-b^2\geq0$. Si $a=0$, alors $b=0$ et $q=dy^2\geq0$. Si $a>0$, $q=a(x+by/a)^2+(ad-b^2)y^2/a\geq0$. **Les trois inégalités caractérisent la positivité.**

### Question 4

Le théorème spectral donne une base orthonormée de vecteurs propres $u_k$ et des valeurs propres réelles $\mu_k$. Pour $X=\sum_k t_ku_k$, on a $X^\top AX=\sum_k\mu_k t_k^2$. Cette quantité est positive ou nulle pour tout $X$ si et seulement si **tous les $\mu_k$ sont positifs ou nuls**, en prenant notamment $X=u_k$.

### Question 5

Avec $D=\operatorname{diag}(\lambda_1,\ldots,\lambda_n)$, on a $B=DAD$. Cette matrice est symétrique et $X^\top BX=(DX)^\top A(DX)\geq0$ pour tout $X$. Ainsi **$B$ est positive**.

### Question 6

La symétrie du produit scalaire entraîne celle de $A$. Par bilinéarité,

$$X^\top AX=\sum_{i,j}x_i x_j\langle u_i,u_j\rangle=\left\|\sum_i x_i u_i\right\|^2\geq0.$$

**Toute matrice de Gram est positive.**

### Question 7

Le produit $A*B$ est diagonal, de coefficient $a_{ii}b_{ii}$ en position $i$. Or $a_{ii}=e_i^\top Ae_i\geq0$, où $e_i$ désigne le $i$-ième vecteur canonique. Tous les $b_{ii}$ étant positifs ou nuls, la forme quadratique $\sum_i a_{ii}b_{ii}x_i^2$ est positive ou nulle. **$A*B$ est positive.**

### Question 8a

Avec la base propre orthonormée de 4, $A=\sum_k\mu_k u_k u_k^\top$ puisque les deux membres ont même action sur chaque vecteur de cette base. Comme $\mu_k\geq0$, poser $Y_k=\sqrt{\mu_k}\,u_k$ donne la décomposition demandée,

$$\boxed{A=\sum_k Y_kY_k^\top.}$$

### Question 8b

Décomposons $B=\sum_k Y_kY_k^\top$ selon 8a. Avec $D_k$ la matrice diagonale ayant les coordonnées de $Y_k$ pour diagonale, $A*(Y_kY_k^\top)=D_kAD_k$. Par 5 chaque terme est positif, donc **$A*B=\sum_k D_kAD_k$ est positive**.

## Troisième partie — Matrices infiniment divisibles

### Question 9a

Écrivons $A=\left(\begin{smallmatrix}a&b\\b&d\end{smallmatrix}\right)$. Par 3, $ad\geq b^2$. Pour $r>0$, tous les coefficients étant positifs ou nuls, $(ad)^r\geq (b^2)^r$. Le déterminant de $A^{*r}$ et ses deux termes diagonaux sont donc positifs ou nuls. Par 3, **$A$ est infiniment divisible**.

### Question 9b

Pour $X=(x,y,z)^\top$, la forme de $A^{*r}$ est

$$X^\top A^{*r}X=(x+y)^2+(z+y)^2+(2^r-2)y^2.$$

Si $r\geq1$, elle est positive ou nulle. Si $0<r<1$, prendre $x=z=-1$, $y=1$ donne une valeur strictement négative. Ainsi **$A$ est positive et $A^{*r}$ est positive exactement pour $r\geq1$**.

### Question 10

Si $r>0$, poser $D_r=\operatorname{diag}(\lambda_i^r)$. Alors $B^{*r}=D_r A^{*r}D_r$, positive par 5. Les coefficients de $B$ sont positifs ou nuls et $B$ est symétrique. **$B$ est infiniment divisible.**

### Question 11

Pour des entiers $p,m\geq1$, $A^{*(p/m)}$ est le produit de Hadamard de $p$ copies de $A^{*(1/m)}$, donc est positive par 8b. Fixons $r>0$ et des rationnels positifs $q_k\to r$. Pour tout $a_{ij}>0$, $a_{ij}^{q_k}\to a_{ij}^r$ par continuité, tandis qu’un coefficient nul reste nul. Pour tout $X$, la somme finie $X^\top A^{*q_k}X$ tend ainsi vers $X^\top A^{*r}X$. Sa limite est positive ou nulle. **$A$ est infiniment divisible.**

### Question 12a

Chaque $u_i$ est continue et de carré intégrable, car $\lambda_i>0$. On a $\langle u_i,u_j\rangle=\int_0^\infty e^{-(\lambda_i+\lambda_j)t}\,dt=1/(\lambda_i+\lambda_j)$. **$C$ est leur matrice de Gram**, positive par 6.

### Question 12b

Pour $r,\alpha>0$, le changement de variable $x=\alpha t$ dans l’intégrale de 1a donne $\Gamma(r)=\alpha^r\int_0^\infty e^{-\alpha t}t^{r-1}\,dt$. Ainsi

$$\boxed{\frac1{\alpha^r}=\frac1{\Gamma(r)}\int_0^\infty e^{-\alpha t}t^{r-1}\,dt.}$$

### Question 12c

Le produit est intégrable avec le poids $t^{r-1}$ puisque $2|uv|\leq u^2+v^2$. L’intégrale définit donc une forme bilinéaire symétrique à valeurs réelles, avec $\langle u,u\rangle_r\geq0$. Si $u$ est non nulle en un point de $(0,\infty)$, la continuité donne un petit intervalle autour de ce point sur lequel $u^2t^{r-1}$ est minorée par une constante strictement positive. Une intégrale nulle impose ainsi $u=0$ sur $(0,\infty)$ puis $u(0)=0$ par continuité. **C’est un produit scalaire sur $H_r$.**

### Question 12d

Par 12b avec $\alpha=2\lambda_i$, $u_i\in H_r$. Avec $\alpha=\lambda_i+\lambda_j$, on obtient $c_{ij}^r=\langle u_i,u_j\rangle_r/\Gamma(r)$. Comme $\Gamma(r)>0$, $C^{*r}$ est un multiple positif d’une matrice de Gram. Ceci vaut pour tout $r>0$, donc **$C$ est infiniment divisible**.

### Question 13a

Appliquons 2c aux trois arguments $\lambda_i+\lambda_j+1,\lambda_i+1,\lambda_j+1$. Les limites du dénominateur étant strictement positives, le quotient converge vers $k_{ij}$. Les puissances de $m$ donnent $m^{-1}$, les factorielles donnent $(m!)^{-1}$ et les facteurs des produits vont de $p=1$ à $m+1$. D’où

$$\boxed{k_{ij}=\lim_{m\to\infty}\frac1{m\,m!}\prod_{p=1}^{m+1}\frac{(\lambda_i+p)(\lambda_j+p)}{\lambda_i+\lambda_j+p}.}$$

### Question 13b

Posons $v_i=\lambda_i+p/2>0$. La matrice de coefficients $1/(v_i+v_j)$ est infiniment divisible par 12d. Par 10, en appliquant les facteurs diagonaux $\lambda_i+p$, la matrice $M_p$ de coefficients $(\lambda_i+p)(\lambda_j+p)/(\lambda_i+\lambda_j+p)$ l’est aussi.

Pour chaque $r>0$, la puissance coefficient par coefficient de l’approximation de 13a est le produit de Hadamard des $M_p^{*r}$ multiplié par $(m\,m!)^{-r}$. Elle est positive par 8b. Ses coefficients convergent vers $k_{ij}^r$ par 13a. En passant à la limite sur la forme quadratique de tout vecteur, comme en 11, on obtient **la divisibilité infinie de $K$**.

## Quatrième partie — Matrices conditionnellement positives

### Question 14

Soit $X$ tel que $\sum_i x_i=0$. Avec $c_{ij}=1/(\lambda_i+\lambda_j)$, posons $f(r)=\sum_{i,j}x_ix_j c_{ij}^r$. Par 12d, $f(r)\geq0$ pour $r>0$, tandis que $f(0)=(\sum_i x_i)^2=0$. La dérivée en zéro vaut donc $f'(0)=\lim_{r\downarrow0} f(r)/r\geq0$. Par dérivation de la somme finie, $f'(0)=-\sum_{i,j}x_ix_j\log(\lambda_i+\lambda_j)$. Cela établit **la positivité conditionnelle de $A$**.

### Question 15

Supposons (ii) et fixons $X$ tel que $\sum_i x_i=0$. Alors $X^\top JX=(\sum_i x_i)^2=0$. Pour chaque $\varepsilon>0$, (ii) entraîne $0\leq X^\top BX+\varepsilon\|X\|^2$. En faisant tendre $\varepsilon$ vers zéro, on trouve $X^\top BX\geq0$, soit **(i)**.

### Question 16a

Pour $X$ de somme nulle et $r>0$, $X^\top A^{*r}X\geq0$. Les coefficients sont strictement positifs, donc $\lim_{r\downarrow0}(a_{ij}^r-1)/r=\log a_{ij}$. Comme $X^\top JX=0$, on en déduit

$$\sum_{i,j}x_ix_j\log a_{ij}=\lim_{r\downarrow0}\frac{X^\top(A^{*r}-J)X}{r}\geq0.$$

**Le logarithme pris coefficient par coefficient est conditionnellement positif.**

### Question 16b

Fixons $r>0$ et $\varepsilon>0$. L’équivalence admise en 15 fournit $\lambda>0$ tel que $C=B+\varepsilon I_n+\lambda J$ soit positive. Par 8b, les puissances de Hadamard $C^{*k}$ sont positives pour tout entier $k\geq1$, même si certains coefficients de $C$ sont négatifs. Le terme constant $J$ est positif. Ainsi toutes les sommes $J+\sum_{k=1}^N(r^k/k!)C^{*k}$ sont positives. Elles convergent coefficient par coefficient vers $(e^{rc_{ij}})$. Le passage à la limite dans chaque forme quadratique montre que cette matrice est positive.

La multiplication par le scalaire $e^{-r\lambda}>0$ donne la matrice positive $(e^{r(b_{ij}+\varepsilon\delta_{ij})})$, où $\delta_{ij}$ vaut 1 si $i=j$ et 0 sinon. Quand $\varepsilon\downarrow0$, ses coefficients tendent vers $e^{rb_{ij}}$. On conclut de même que **$(e^{rb_{ij}})$ est positive pour tout $r>0$**.

### Question 17a

Posons $d_{ij}=|z_i-z_j|$. Pour tout vecteur réel $X$ de somme nulle, les termes en $|z_i|^2$ et $|z_j|^2$ s’annulent dans la somme, donc

$$-\sum_{i,j}x_ix_jd_{ij}^2=2\operatorname{Re}\sum_{i,j}x_ix_j z_i\overline{z_j}=2\left|\sum_i x_i z_i\right|^2\geq0.$$

La matrice $(-d_{ij}^2)$ est conditionnellement positive. Par 16b, **$(e^{-d_{ij}^2})$ est infiniment divisible**.

### Question 17b

Pour $t>0$, les coefficients $R_{ij}(t)=1/(t+d_{ij}^2)$ s’écrivent $\int_0^\infty e^{-st}e^{-sd_{ij}^2}\,ds$. Par 17a, pour tout $s>0$ la matrice $(e^{-sd_{ij}^2})$ est positive. Pour tout $X$, on peut intégrer sa forme quadratique pondérée par $e^{-st}$, car la somme est finie et chaque terme est absolument intégrable. On obtient $X^\top R(t)X\geq0$. **$R(t)$ est positive.**

La matrice de coefficients $-d_{ij}^2/(t+d_{ij}^2)$ est $tR(t)-J$. Pour $X$ de somme nulle, sa forme quadratique est $tX^\top R(t)X\geq0$. Chaque intégrale demandée converge absolument, car $t^{-1/2}d_{ij}^2/(t+d_{ij}^2)$ est majoré par $t^{-1/2}$ près de zéro et par $d_{ij}^2t^{-3/2}$ à l’infini. L’intégration de la forme sur les vecteurs de somme nulle contre $t^{-1/2}\,dt$ donne donc **la positivité conditionnelle de la matrice intégrée**.

### Question 17c

Si $d>0$, poser $t=d^2u^2$ donne

$$\int_0^\infty t^{-1/2}\frac{d^2}{t+d^2}\,dt=2d\int_0^\infty\frac{du}{1+u^2}=\pi d.$$

Pour $d=0$, l’intégrale est nulle. Ainsi 17b donne la positivité conditionnelle de $(-\pi d_{ij})$, puis de $(-d_{ij})$ par division par $\pi$. Par 16b, **$(e^{-|z_i-z_j|})$ est infiniment divisible**.

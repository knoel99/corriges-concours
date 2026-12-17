# X M prime — Première composition de mathématiques 1995 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

On cherche une fonction lisse $u$ nulle sur les deux axes et vérifiant

$$D_1D_2u-aD_1u-bD_2u=v.$$

La partie I étudie des normes pondérées sur les dérivées. La partie II s'appuie sur la complétude des espaces obtenus pour résoudre le système sur un carré. La partie III calcule les dérivées à l'origine et une solution explicite pour $a=1$ et $b=0$.

## Partie I

Pour $\alpha=(p,q)\in\mathbb N^2$, on note $|\alpha|=p+q$ et $D^\alpha=D_1^pD_2^q$. La notation $\|u\|_M^L$ désigne celle de l'énoncé.

### Q1

#### Solution

Pour $u\in C^\infty(\Omega)$, on attribue la valeur $+\infty$ au quotient associé à toute dérivée non bornée.

$$N(u)=\sup_{\alpha\in\mathbb N^2}\frac{\|D^\alpha u\|_\infty}{L^{|\alpha|}M_{|\alpha|}}.$$

L'existence d'une constante admissible dans la définition de $E_M^L$ équivaut à $N(u)<+\infty$. Les constantes admissibles sont les majorants positifs des quotients, donc **$\|u\|_M^L=N(u)$** sur $E_M^L$. La linéarité des dérivées et l'inégalité triangulaire pour la norme uniforme donnent $N(u+w)\le N(u)+N(w)$ pour $u,w\in E_M^L$. On a aussi $N(\lambda u)=|\lambda|N(u)$ pour tout $\lambda\in\mathbb C$. Comme $N(0)=0$, l'ensemble est un espace vectoriel complexe. Enfin, le terme d'ordre zéro donne $\|u\|_\infty\le M_0N(u)$, d'où $u=0$ si $N(u)=0$. **L'application $\|\cdot\|_M^L$ est une norme.**

### Q2

#### Solution

Pour tout $n\ge 0$, on a $(L')^nM'_n\le (L'')^nM''_n$. Chaque quotient de Q1 pour $(L'',M'')$ est donc majoré par le quotient correspondant pour $(L',M')$. Il vient

$$\boxed{E_{M'}^{L'}\subseteq E_{M''}^{L''}}.$$

Pour tout $u\in E_{M'}^{L'}$,

$$\boxed{\|u\|_{M''}^{L''}\le \|u\|_{M'}^{L'}}.$$

### Q3

#### Solution

Tout élément d'un $E_M^L$ a toutes ses dérivées bornées sur $\Omega$, y compris la dérivée d'ordre zéro. Réciproquement, si $u\in C^\infty(\Omega)$ possède cette propriété, on choisit

$$M_n=1+L^{-n}\max_{|\alpha|=n}\|D^\alpha u\|_\infty.$$

Chaque maximum porte sur $n+1$ indices et $M_n>0$. Tous les quotients de Q1 sont au plus $1$, donc $u\in E_M^L$. **La réunion est l'ensemble des fonctions lisses dont toutes les dérivées sont bornées sur $\Omega$.**

### Q4

#### Solution

Soit $\beta\in\mathbb N^2$. On pose $M'_n=M_{n+|\beta|}$. La commutation des dérivées partielles donne $D^\alpha D^\beta u=D^{\alpha+\beta}u$. Ainsi, pour $u\in E_M^L$,

$$\frac{\|D^\alpha D^\beta u\|_\infty}{L^{|\alpha|}M'_{|\alpha|}}\le L^{|\beta|}\|u\|_M^L.$$

En prenant le supremum, on obtient **une application linéaire continue de $E_M^L$ dans $E_{M'}^L$**, de norme

$$\boxed{\|D^\beta\|_{E_M^L\to E_{M'}^L}\le L^{|\beta|}}.$$

### Q5

#### Solution

**a)** Sur la bande $|x_1|<r$, on a $|u_h(x_1,x_2)|=e^{hx_1}$. Pour $\alpha=(p,q)$, chaque dérivation multiplie $u_h$ par $h$ ou par $ih$. Par conséquent,

$$\|D^\alpha u_h\|_\infty=h^{p+q}e^{hr}.$$

L'appartenance à $E_M^L$ avec norme au plus $1$ équivaut à la condition suivante pour tout $n\ge 0$.

$$\boxed{M_n\ge e^{hr}\left(\frac hL\right)^n}.$$

**b)** Posons $\rho=\inf_{n\ge 1}M_n^{1/n}$. Si un $h>0$ convient, la condition en $n=0$ donne $M_0\ge e^{hr}>1$ et les conditions en $n\ge 1$ donnent $\rho\ge h/L>0$.

Réciproquement, si $M_0>1$ et $\rho>0$, choisissons $h>0$ assez petit pour que $e^{hr}\le M_0$ et $(h/L)e^{hr}\le\rho$. Alors, pour $n\ge 1$,

$$e^{hr}\left(\frac hL\right)^n\le \left(e^{hr}\frac hL\right)^n.$$

Le membre de droite est au plus $M_n$, et la condition en $n=0$ est vérifiée par choix de $h$. Les deux conditions nécessaires et suffisantes sont les suivantes.

$$\boxed{M_0>1}.$$

$$\boxed{\inf_{n\ge 1}M_n^{1/n}>0}.$$

### Q6

#### Solution

Soit $(u_k)$ une suite de Cauchy dans $E_M^L$. Pour chaque $\alpha$, la suite $(D^\alpha u_k)$ est uniformément de Cauchy sur $\Omega$. Elle converge uniformément vers une fonction continue bornée $g_\alpha$.

Soit $e_i$ le $i$-ième vecteur de la base canonique. Pour $x\in\Omega$ et $t$ assez petit, le segment entre $x$ et $x+te_i$ est dans $\Omega$. Le théorème fondamental de l'analyse appliqué à $D^\alpha u_k$ et le passage à la limite uniforme donnent

$$g_\alpha(x+te_i)-g_\alpha(x)=\int_0^t g_{\alpha+e_i}(x+se_i)\,\mathrm ds.$$

Ainsi $D_i g_\alpha=g_{\alpha+e_i}$. Par récurrence, $u=g_{(0,0)}$ est lisse et $D^\alpha u=g_\alpha$ pour tout $\alpha$.

Pour $\varepsilon>0$, il existe $N$ tel que, pour tous $k,\ell\ge N$ et tout $\alpha$,

$$\|D^\alpha(u_k-u_\ell)\|_\infty\le \varepsilon L^{|\alpha|}M_{|\alpha|}.$$

Pour $k\ge N$, on fait tendre $\ell$ vers l'infini à $\alpha$ fixé. Il vient

$$\|D^\alpha(u_k-u)\|_\infty\le \varepsilon L^{|\alpha|}M_{|\alpha|}.$$

Cette majoration vaut pour tout $\alpha$. Donc $u_k-u\in E_M^L$ avec norme au plus $\varepsilon$, ce qui donne $u\in E_M^L$ et $u_k\to u$ pour la norme. **L'espace $E_M^L$ est complet.**

## Partie II

On travaille sur $\Omega_r=(-r,r)^2$ et l'on pose $M'_n=M_{n+1}$. Dans Q7, on a $|a|+|b|<L\le 1/r$, et $M$ est croissante avec $M_0=M_1$.

### Q7

#### Solution

**a)** Pour $v\in C^\infty(\Omega_r)$, posons

$$\boxed{T(v)(x_1,x_2)=\int_0^{x_1}\int_0^{x_2}v(s,t)\,\mathrm dt\,\mathrm ds}.$$

Cette fonction est lisse par dérivation d'intégrales de fonctions lisses sur des rectangles compacts contenus dans $\Omega_r$. Le théorème fondamental de l'analyse donne $D_1D_2T(v)=v$ et les deux traces sont nulles. Réciproquement, intégrer $D_1D_2u=v$ sur le rectangle orienté d'extrémités $0$ et $(x_1,x_2)$ donne $u=T(v)$, car les termes de bord sur les axes s'annulent.

Soit $v\in E_{M'}^L$ et posons $C=\|v\|_{M'}^L$. Pour $\alpha=(p,q)$ et $n=p+q$, on distingue trois cas.

- Si $p,q\ge 1$, les deux intégrations ont disparu et $D^\alpha T(v)=D^{(p-1,q-1)}v$. Il vient

  $$\|D^\alpha T(v)\|_\infty\le C L^{n-2}M_{n-1}.$$

  La croissance de $M$ permet de majorer $M_{n-1}$ par $M_n$.
- Si un seul des deux indices est nul, il reste une intégration de longueur au plus $r$ d'une dérivée de $v$ d'ordre $n-1$. D'où

  $$\|D^\alpha T(v)\|_\infty\le C r L^{n-1}M_n.$$

  Comme $rL\le 1$, cette borne est au plus $CL^{n-2}M_n$.
- Si $n=0$, on a

  $$\|T(v)\|_\infty\le C r^2 M_1.$$

  Comme $M_1=M_0$ et $rL\le 1$, cette borne est au plus $CL^{-2}M_0$.

Ainsi $T$ induit une application linéaire continue de $E_{M'}^L$ dans $E_M^L$ avec

$$\boxed{\|T\|_{E_{M'}^L\to E_M^L}\le L^{-2}}.$$

**b)** Posons $A(u)=T(aD_1u+bD_2u)$. Par Q4, chacun des $D_i$ est continu de $E_M^L$ dans $E_{M'}^L$ avec norme au plus $L$. Par composition et par l'inégalité triangulaire,

$$\boxed{\|A\|_{E_M^L\to E_M^L}\le \frac{|a|+|b|}{L}}.$$

**c)** Pour $v\in E_{M'}^L$, le système (1) équivaut, par a), à $u=T(v)+A(u)$. Posons $k=(|a|+|b|)/L$, qui est strictement inférieur à $1$. Le terme $A^jT(v)$ a une norme majorée par $k^j\|T(v)\|_M^L$. Les sommes partielles forment donc une suite de Cauchy, qui converge par Q6. Sa limite est

$$\boxed{u=\sum_{j=0}^{\infty}A^jT(v)}.$$

La continuité de $A$ donne $u=T(v)+A(u)$. Si deux solutions existent dans $E_M^L$, leur différence $w$ vérifie $w=A(w)$. On a alors $\|w\|_M^L\le k\|w\|_M^L$, d'où $w=0$. **Il existe une unique solution dans $E_M^L$.**

### Q8

#### Solution

Fixons $L\in ]|a|+|b|,1/r]$. Pour $0<s\le r$, l'unicité des solutions lisses sur $\Omega_s$ se vérifie sur chaque $\Omega_t$ avec $0<t<s$. En effet, pour deux telles solutions, leur différence $w$ est bornée sur $\Omega_t$, puisque $\overline{\Omega_t}$ est un compact de $\Omega_s$. Par Q7 a), on a $w=T(aD_1w+bD_2w)$ sur $\Omega_t$, avec $T$ pris sur ce carré. En intégrant d'abord dans la variable dérivée et en utilisant les traces nulles, il vient

$$T(D_1w)(x_1,x_2)=\int_0^{x_2}w(x_1,y)\,\mathrm dy.$$

$$T(D_2w)(x_1,x_2)=\int_0^{x_1}w(y,x_2)\,\mathrm dy.$$

Ainsi, en prenant la norme uniforme sur $\Omega_t$,

$$\|w\|_\infty\le t(|a|+|b|)\|w\|_\infty.$$

Le coefficient est strictement inférieur à $1$. On obtient $w=0$ sur chaque $\Omega_t$, donc sur $\Omega_s$.

Pour l'existence, soit $v\in C^\infty(\Omega_r)$. Pour $0<s<r$, toutes les dérivées de $v$ sont bornées sur $\overline{\Omega_s}$. Posons

$$M_n=1+\max_{|\alpha|\le\max(n,1)}L^{-|\alpha|}\sup_{\overline{\Omega_s}}|D^\alpha v|.$$

La suite $M$ est positive, croissante, vérifie $M_0=M_1$ et donne $v|_{\Omega_s}\in E_{M'}^L(\Omega_s)$, puisque $M'_n\ge M_n$. De plus, $L\le 1/s$. La Q7 donne une solution lisse sur $\Omega_s$. Par l'unicité déjà démontrée, les solutions sur deux carrés coïncident sur le plus petit. Elles définissent donc **une unique solution lisse sur $\Omega_r$**, réunion de ces carrés.

## Partie III

### Q9

#### Solution

Posons $a_{p,q}=(D_1^pD_2^q u)(0)$ et $b_{p,q}=(D_1^pD_2^q v)(0)$. En dérivant les deux traces sur les axes, on obtient $a_{p,0}=0$ et $a_{0,q}=0$. Pour $p\ge 1$ et $q\ge 0$, on applique $D_1^{p-1}D_2^q$ à l'équation (3) et l'on évalue à l'origine. Il vient

$$a_{p,q+1}-a_{p,q}=b_{p-1,q}.$$

Par sommation, pour $p,q\ge 1$,

$$\boxed{a_{p,q}=\sum_{j=0}^{q-1}b_{p-1,j}}.$$

**Les coefficients d'indice $p=0$ ou $q=0$ sont nuls.**

### Q10

#### Solution

Posons $z=x_1x_2$. Le second membre s'écrit

$$v(x_1,x_2)=\bigl(1+3z+z^2-x_2(1+z)\bigr)e^z.$$

Cherchons $u(x_1,x_2)=F(z)$ avec $F(0)=0$. Alors $D_1u=x_2 F'(z)$ et $D_1D_2u=F'(z)+zF''(z)$. Pour retrouver le terme en $-x_2$, prenons $F'(z)=(1+z)e^z$, d'où $F(z)=ze^z$. Cette fonction vérifie

$$F'(z)+zF''(z)=(1+3z+z^2)e^z.$$

On retrouve exactement le second membre et les deux traces sont nulles. L'unicité de Q8 s'applique pour $r<1$. Plus généralement, sur tout carré centré, la différence $w$ de deux solutions vérifie $D_1(D_2w-w)=0$. La trace sur $x_1=0$ donne alors $D_2w-w=0$. En multipliant par $e^{-x_2}$ et en utilisant la trace sur $x_2=0$, on obtient $w=0$. La solution est

$$\boxed{u(x_1,x_2)=x_1x_2e^{x_1x_2}}.$$

## Bilan

La double primitive transforme le système à traces nulles en une équation de point fixe. Les estimations dans les normes pondérées et la complétude donnent une solution sur chaque carré intérieur, puis l'unicité permet le recollement. Pour le second membre de Q10, le produit $x_1x_2$ ramène le calcul à une fonction d'une variable.

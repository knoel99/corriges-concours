# X-ENS PSI — Maths PSI 1999 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures étudie les intégrales exponentielles à grand paramètre. La partie I calcule l'intégrale gaussienne et ses variantes à paramètre réel ou complexe. La partie II localise les intégrales de Laplace près d'un maximum non dégénéré et développe le cas gaussien. La partie III applique la méthode à la formule de Stirling, puis établit le développement pour une amplitude et une phase générales. Le sujet passe directement de la question 5 à la question 7.

## Partie I

### Q1.a

#### Solution

L'intégrale $I=\int_{\mathbb R}e^{-x^2}\,dx$ converge par comparaison avec $e^{-|x|}$ hors de $[-1,1]$. L'intégrale $J$ est celle de $e^{-x^2-y^2}$ sur le plan. Notons $I_r=\int_{-r}^r e^{-x^2}\,dx$ et $D(a)$ le disque centré en l'origine de rayon $a$. Le carré centré de demi-côté $a/\sqrt{2}$ est inclus dans $D(a)$, lui-même inclus dans le carré de demi-côté $a$. L'intégrande est positive et se factorise sur chaque carré. On obtient

$$I_{a/\sqrt{2}}^2\le \int_{D(a)}e^{-x^2-y^2}\,dx\,dy.$$

$$\int_{D(a)}e^{-x^2-y^2}\,dx\,dy\le I_a^2.$$

Quand $a$ tend vers l'infini, les deux bornes tendent vers $I^2$. Les disques épuisent le plan et l'intégrande est positive. Ainsi $J$ converge et

$$\boxed{J=I^2.}$$

### Q1.b

#### Solution

Sur la couronne de rayons $\varepsilon_0$ et $a$, on retire un rayon et les bords, qui sont d'aire nulle. Le changement en coordonnées polaires donné par le sujet a pour jacobien $r$. Il donne

$$\int_{D(a)\setminus D(\varepsilon_0)}e^{-x^2-y^2}\,dx\,dy=2\pi\int_{\varepsilon_0}^a r e^{-r^2}\,dr.$$

$$2\pi\int_{\varepsilon_0}^a r e^{-r^2}\,dr=\pi\bigl(e^{-\varepsilon_0^2}-e^{-a^2}\bigr).$$

L'intégrale sur le petit disque est majorée par l'aire $4\varepsilon_0^2$ du carré circonscrit. En faisant tendre $\varepsilon_0$ vers zéro, puis $a$ vers l'infini, on obtient

$$\boxed{J=\pi.}$$

Puisque $I>0$, la Q1.a donne

$$\boxed{I=\sqrt{\pi}.}$$

### Q2

#### Solution

Pour $\varepsilon>0$, la substitution $u=\sqrt{\varepsilon}\,x$ ramène la convergence et le calcul à l'intégrale de la Q1.b.

$$\boxed{\int_{\mathbb R}e^{-\varepsilon x^2}\,dx=\sqrt{\frac{\pi}{\varepsilon}}.}$$

### Q3.a

#### Solution

Pour $a\in\mathbb R$, le module de $e^{iax-\varepsilon x^2}$ vaut $e^{-\varepsilon x^2}$. L'intégrale $F_\varepsilon(a)=\int_{\mathbb R}e^{iax-\varepsilon x^2}\,dx$ converge donc absolument. L'inégalité triangulaire et la Q2 donnent

$$\boxed{|F_\varepsilon(a)|\le\sqrt{\frac{\pi}{\varepsilon}}.}$$

### Q3.b

#### Solution

La dérivée de l'intégrande par rapport à $a$ est dominée en module par $|x|e^{-\varepsilon x^2}$, intégrable puisque sa primitive sur $\mathbb R_+$ est $-e^{-\varepsilon x^2}/(2\varepsilon)$ et que le majorant est pair. On peut donc dériver sous l'intégrale.

$$F_\varepsilon'(a)=\int_{\mathbb R}ix e^{iax-\varepsilon x^2}\,dx.$$

Le facteur $ix e^{-\varepsilon x^2}$ est $-i/(2\varepsilon)$ fois la dérivée de la gaussienne. On intègre par parties sur des segments et on passe à la limite. Le terme de bord disparaît, puisque $e^{iax}$ est de module $1$ et que la gaussienne tend vers zéro aux deux infinis. Il reste

$$\boxed{F_\varepsilon'(a)+\frac{a}{2\varepsilon}F_\varepsilon(a)=0.}$$

### Q3.c

#### Solution

L'équation de la Q3.b montre que $a\mapsto e^{a^2/(4\varepsilon)}F_\varepsilon(a)$ est constante. Sa valeur en zéro est donnée par la Q2.

$$\boxed{F_\varepsilon(a)=\sqrt{\frac{\pi}{\varepsilon}}\,e^{-a^2/(4\varepsilon)}.}$$

### Q4

#### Solution

Pour tout $x\in\mathbb R$, on a

$$bx-\frac{\varepsilon}{2}x^2=\frac{b^2}{2\varepsilon}-\frac{\varepsilon}{2}\left(x-\frac{b}{\varepsilon}\right)^2.$$

Il en résulte $bx-\varepsilon x^2/2\le b^2/(2\varepsilon)$. On garde l'autre moitié de la gaussienne pour intégrer le majorant. L'intégrale $G_\varepsilon(b)=\int_{\mathbb R}e^{bx-\varepsilon x^2}\,dx$ converge et vérifie

$$G_\varepsilon(b)\le\sqrt{\frac{2\pi}{\varepsilon}}\,e^{b^2/(2\varepsilon)}.$$

Ce majorant dépend de $b$ et croît sans borne lorsque $|b|$ tend vers l'infini. Pour calculer $G_\varepsilon(b)$, on utilise

$$bx-\varepsilon x^2=\frac{b^2}{4\varepsilon}-\varepsilon\left(x-\frac{b}{2\varepsilon}\right)^2.$$

La translation $y=x-b/(2\varepsilon)$ et la Q2 donnent

$$\boxed{G_\varepsilon(b)=\sqrt{\frac{\pi}{\varepsilon}}\,e^{b^2/(4\varepsilon)}.}$$

**La fonction $G_\varepsilon$ est elle-même non bornée sur $\mathbb R$.**

### Q5

#### Solution

Soit $z=a+ib$, avec $a,b\in\mathbb R$. Le module de $e^{izx-\varepsilon x^2}$ vaut $e^{-bx-\varepsilon x^2}$, intégrable par la Q4 appliquée à $-b$. **L'intégrale $\widehat F_\varepsilon(z)$ existe absolument pour tout $z\in\mathbb C$.** La translation réelle $y=x+b/(2\varepsilon)$ donne

$$\widehat F_\varepsilon(a+ib)=e^{(b^2-2iab)/(4\varepsilon)}F_\varepsilon(a).$$

En utilisant la Q3.c et en développant $z^2$, on obtient

$$\boxed{\widehat F_\varepsilon(z)=\sqrt{\frac{\pi}{\varepsilon}}\,e^{-z^2/(4\varepsilon)}.}$$

## Partie II

### Q7.a

#### Solution

Sur $\mathbb R_+$, la dérivée de $x^N e^{-x^2/2}$ est $x^{N-1}e^{-x^2/2}(N-x^2)$. Le maximum y est atteint en $\sqrt N$. Pour $x<0$, la fonction est soit symétrique de sa restriction à $\mathbb R_+$, soit négative, suivant la parité de $N$. La meilleure constante est donc

$$\boxed{C(N)=\left(\frac{N}{e}\right)^{N/2}.}$$

### Q7.b

#### Solution

Pour $0\le A\le 1$, on majore $A^n$ par $1$ et l'intégrale par celle de la gaussienne sur $\mathbb R_+$. Pour $A\ge 1$, on remplace $A^n$ par $x^n$ sur le domaine d'intégration. Par la Q7.a,

$$A^n\int_A^\infty e^{-x^2}\,dx\le C(n)\int_0^\infty e^{-x^2/2}\,dx.$$

Les deux intégrales majorantes convergent par la Q2. **Le maximum des deux bornes convient pour tout $A\ge 0$.**

### Q7.c

#### Solution

Pour $x\ge A\ge 1$, on a $A^nx^m\le x^{n+m}$. La fonction $x^{n+m}e^{-x^2/2}$ est bornée sur $[1,\infty[$. On peut, même pour des exposants réels positifs, majorer $x^{n+m}$ par $x^N$ avec $N$ entier strictement positif tel que $N\ge n+m$, puis appliquer la Q7.a. Il en résulte

$$\boxed{A^n\int_A^\infty x^m e^{-x^2}\,dx\le C(N)\int_1^\infty e^{-x^2/2}\,dx.}$$

### Q7.d

#### Solution

Fixons $A>0$. Pour $k\ge 1$ et $x\ge A$, on a $kx^2\ge (k-1)A^2+x^2$. En outre, pour tout entier $m$, l'intégrale de $x^m e^{-x^2}$ sur $[A,\infty[$ converge. Sur la partie bornée l'intégrande est continue, et à l'infini le résultat découle de la Q7.c ou de la comparaison avec la gaussienne si $m<0$. Valable pour tout $k>0$ par le même raisonnement à l'échelle $\sqrt{k}\,x$, la convergence permet d'écrire, pour $k\ge1$,

$$k^n\int_A^\infty x^m e^{-kx^2}\,dx\le k^n e^{-(k-1)A^2}\int_A^\infty x^m e^{-x^2}\,dx.$$

**Par positivité, l'intégrale multipliée par $k^n$ tend vers zéro pour tout entier $n$.**

### Q8

#### Solution

Posons $d_-=x_0-a_1$ et $d_+=a_2-x_0$, tous deux strictement positifs. L'écart en valeur absolue avec l'intégrale sur $\mathbb R$, calculée à la Q2, est la somme des deux queues d'intégration. Soit $B_q=\sup_{u\ge 0}u^q e^{-u}$, qui est fini. Pour $x>0$, on a

$$e^{-kx^2}\le B_q k^{-q}x^{-2q}.$$

Pour $q\ge 1$, la puissance $x^{-2q}$ est intégrable sur chacune des queues. On obtient, pour tout $k>0$,

$$\boxed{\left|\int_{a_1}^{a_2}e^{-k(x-x_0)^2}\,dx-\sqrt{\frac{\pi}{k}}\right|\le \frac{B_q(d_-^{1-2q}+d_+^{1-2q})}{(2q-1)k^q}.}$$

### Q9.a

#### Solution

Le maximum est intérieur, donc $\phi'(x_0)=0$. Le développement à l'ordre deux et l'hypothèse (ii) donnent $\phi''(x_0)<0$. Par continuité, il existe $\delta>0$ tel que $[x_0-\delta,x_0+\delta]\subset]a_1,a_2[$ et $\phi''<0$ sur ce segment. Ainsi $\phi$ est strictement croissante à gauche de $x_0$ et strictement décroissante à droite sur ce voisinage.

Sur le compact extérieur à $]x_0-\delta,x_0+\delta[$ dans $[a_1,a_2]$, le maximum $m$ de $\phi$ est strictement inférieur à $\phi(x_0)$ par (i). Choisissons $\alpha_0\in]0,\phi(x_0)-m[$.

Le niveau $\phi(x_0)-\alpha_0$ est atteint une fois sur chaque côté dans le voisinage, par continuité et stricte monotonie. Il n'est pas atteint sur le compact extérieur. **Les deux solutions vérifient $x_-<x_0<x_+$ et $\phi''$ est strictement négative sur $[x_-,x_+]$.**

### Q9.b

#### Solution

La construction de la Q9.a donne $\phi(x)\le\phi(x_0)-\alpha_0$ sur $[a_1,x_-]\cup[x_+,a_2]$. Posons $M_a=\max_{[a_1,a_2]}|a|$. Pour chacun des deux signes, avec les intégrales $I_\pm^M$ de l'énoncé,

$$\left|e^{-k\phi(x_0)}I_\pm^M(k)\right|\le M_a(a_2-a_1)k^M e^{-k\alpha_0}.$$

**Les deux expressions tendent vers zéro quand $k$ tend vers $+\infty$.**

### Q9.c

#### Solution

Sans (i), prendre $\phi(x)=x^2$ sur $[-1,1]$ et $x_0=0$. L'hypothèse (ii) est satisfaite, mais aucun niveau strictement inférieur à $\phi(0)$ n'est atteint. Sans (ii), prendre $\phi(x)=-x^4$ sur le même segment. L'hypothèse (i) est satisfaite, mais tout intervalle entre les deux solutions d'un niveau admissible contient $0$, où $\phi''$ s'annule. **Chacune des deux hypothèses est nécessaire pour la conclusion conjointe.**

### Q9.d

#### Solution

La formule de Taylor avec reste intégral, appliquée à $\phi$ au point $x_0$, donne le facteur recherché puisque $\phi'(x_0)=0$. Posons

$$l(x)=\sqrt{-2\int_0^1(1-t)\phi''(x_0+t(x-x_0))\,dt}.$$

L'intégrande est continue en $(t,x)$ sur le produit compact et $\phi''<0$ sur $[x_-,x_+]$. Ainsi $l$ est strictement positive et continue sur ce segment. Taylor donne

$$\boxed{\phi(x)=\phi(x_0)-\frac{1}{2}(x-x_0)^2l(x)^2.}$$

En évaluant l'intégrale en $x_0$, on trouve

$$\boxed{l(x_0)=\sqrt{-\phi''(x_0)}.}$$

### Q10

#### Solution

Posons $\lambda=-\phi''(x_0)>0$ et $y(x)=(x-x_0)l(x)$. La formule de la Q9.d donne $l\in C^2$ par dérivation sous l'intégrale, car $\phi\in C^4$ et le domaine en $t$ est compact. En dérivant $y(x)^2/2=\phi(x_0)-\phi(x)$, on obtient, pour $x\ne x_0$,

$$y'(x)=-\frac{\phi'(x)}{y(x)}.$$

Les signes de $\phi'$ et de $y$ sont opposés pour $x\ne x_0$. En $x_0$, on a $y'(x_0)=\sqrt{\lambda}$. Le changement est donc un difféomorphisme de classe $C^2$ sur son image $[-A,A]$, où $A=\sqrt{2\alpha_0}$. Les bornes sont opposées parce que $\phi(x_-)=\phi(x_+)$. Notons $\tau$ l'inverse et $h(y)=a(\tau(y))\tau'(y)$. Avec $a$ de classe $C^1$ comme dans la Q9.b, $h$ est $C^1$ et $h(0)=a(x_0)/\sqrt{\lambda}$. On a

$$e^{-k\phi(x_0)}\int_{x_-}^{x_+}a(x)e^{k\phi(x)}\,dx=\int_{-A}^A h(y)e^{-ky^2/2}\,dy.$$

La différence $h(y)-h(0)$ est majorée en module par $\|h'\|_\infty|y|$. L'intégrale de $|y|e^{-ky^2/2}$ sur $\mathbb R$ vaut $2/k$. Pour le terme constant, la Q8 appliquée avec paramètre $k/2$ et $q=1$ permet de remplacer le segment par $\mathbb R$, à une erreur $O(k^{-1})$ près. Les deux morceaux extérieurs sont de même ordre ou plus petits par la Q9.b. Par conséquent

$$e^{-k\phi(x_0)}\int_{a_1}^{a_2}a(x)e^{k\phi(x)}\,dx=\sqrt{\frac{2\pi}{k\lambda}}\,a(x_0)+O(k^{-1}).$$

**Dans la normalisation de l'énoncé, $R(a,\phi,k)$ est bornée pour $k\ge1$.** Les estimations donnent l'ordre annoncé à l'infini et le reste dépend continûment de $k$ sur tout segment de $[1,\infty[$.

### Q11.a

#### Solution

Pour $k>0$, posons $I_p=\int_{\mathbb R}\frac{x^{2p}}{(2p)!}e^{-kx^2/2}\,dx$. Ces moments existent absolument par la Q7.a, après mise à l'échelle. La Q2 donne $I_0=\sqrt{2\pi/k}$. Une intégration par parties utilisant la dérivée de $e^{-kx^2/2}$ donne

$$I_{p+1}=\frac{I_p}{2(p+1)k}.$$

En effet, le facteur $x^{2p+2}$ se décompose en $x^{2p+1}$ et $x$, et le terme de bord tend vers zéro par décroissance gaussienne. On en déduit par récurrence

$$\boxed{I_p=\sqrt{\frac{2\pi}{k}}\,\frac{k^{-p}}{2^p p!}.}$$

### Q11.b

#### Solution

Soit $P(x)=a_0+\sum_{j=1}^n a_j x^j/j!$, avec $a_0$ et les $a_j$ donnés. Tous les termes sont absolument intégrables contre la gaussienne. Les termes impairs ont une intégrale nulle sur $\mathbb R$ et les termes pairs se calculent par la Q11.a.

$$\boxed{\int_{\mathbb R}P(x)e^{-kx^2/2}\,dx=\sqrt{\frac{2\pi}{k}}\sum_{p=0}^{\lfloor n/2\rfloor}\frac{a_{2p}}{2^p p!}\,k^{-p}.}$$

### Q12

#### Solution

Soit $M=\max_{[-A,A]}|f|$, fini par continuité. On majore l'intégrale par celle de $M|x|^n e^{-kx^2/2}$ sur $\mathbb R$. Avec $y=\sqrt k\,x$, cela donne

$$\boxed{\left|\int_{-A}^{A}x^n f(x)e^{-kx^2/2}\,dx\right|\le M k^{-(n+1)/2}\int_{\mathbb R}|y|^n e^{-y^2/2}\,dy.}$$

L'intégrale du membre de droite est finie par la Q7.a et un changement d'échelle.

### Q13

#### Solution

Posons $P_n(x)=\sum_{j=0}^n h^{(j)}(0)x^j/j!$. Pour $n\ge1$, la formule de Taylor avec reste intégral à l'ordre $n-1$ donne une borne $|h(x)-P_n(x)|\le C|x|^n$ sur $[-A,A]$, car $h^{(n)}$ y est bornée. Pour $n=0$, la même borne avec $|x|^0=1$ découle de la continuité. La différence entre les intégrales de $h$ et $P_n$ sur le segment est donc $O(k^{-(n+1)/2})$, uniformément pour $k>0$ par le calcul de la Q12.

Sur $|x|\ge A$, chaque monôme vérifie $|x|^j\le A^{j-n}|x|^n$ pour $0\le j\le n$. Le même calcul borne donc l'écart entre les intégrales de $P_n$ sur $[-A,A]$ et sur $\mathbb R$. La Q11.b calcule cette dernière intégrale. Après multiplication par $\sqrt{k}$, il existe une constante $E^1$ indépendante de $k$ telle que

$$\boxed{|R_n(k,A,h)|\le E^1 k^{-n/2}.}$$

## Partie III

### Q14.a

#### Solution

L'intégrale $J_n=\int_0^\infty x^n e^{-x}\,dx$ converge pour tout entier $n\ge0$. L'intégrande est continue en zéro et dominée à l'infini par une constante fois $e^{-x/2}$. On a $J_0=1$. Pour $n\ge1$, une intégration par parties donne $J_n=nJ_{n-1}$, puisque $x^n e^{-x}$ tend vers zéro aux deux bornes. Ainsi

$$\boxed{\int_0^\infty x^n e^{-x}\,dx=n!.}$$

Pour $n\ge1$, la substitution $x=nt$ établit la convergence de l'intégrale suivante et donne, avec $\phi_0(t)=\ln t-t$,

$$\boxed{n!=n^{n+1}\int_0^\infty e^{n\phi_0(t)}\,dt.}$$

### Q14.b

#### Solution

La dérivée $\phi_0'(t)=1/t-1$ est positive avant $1$ et négative après $1$. Pour la première queue, la croissance de $\phi_0$ donne

$$\boxed{\int_0^{1/2}e^{n\phi_0(t)}\,dt\le \frac12 e^{n\phi_0(1/2)}.}$$

À droite de $3/2$ et pour $n\ge1$, on majore $e^{(n-1)\phi_0(t)}$ par sa valeur en $3/2$. Le facteur restant $e^{\phi_0(t)}=te^{-t}$ a pour intégrale $1$ sur $]0,\infty[$, d'après la Q14.a. Ainsi

$$\boxed{\int_{3/2}^{\infty}e^{n\phi_0(t)}\,dt\le e^{(n-1)\phi_0(3/2)}.}$$

### Q14.c

#### Solution

Sur $[1/2,3/2]$, la phase $\phi_0$ admet son unique maximum en $1$. On a $\phi_0(1)=-1$ et $\phi_0''(1)=-1$. La Q10, avec amplitude constante $1$ et paramètre $n$, donne

$$e^n\int_{1/2}^{3/2}e^{n\phi_0(t)}\,dt=\sqrt{\frac{2\pi}{n}}+O(n^{-1}).$$

Par la Q14.b, il existe $c>0$ tel qu'après multiplication par $e^n$, chacune des deux queues soit $O(e^{-cn})$, car $\phi_0$ est strictement plus petite que $-1$ aux deux bornes. Avec la Q14.a, on conclut

$$\boxed{n!=n^ne^{-n}\left[\sqrt{2\pi n}+O(1)\right].}$$

### Q15

#### Solution

Appliquons Taylor avec reste intégral à $f(x)=x-1-\ln x$ en $1$. On a $f(1)=f'(1)=0$ et $f''(x)=1/x^2$. En tenant compte du signe imposé dans la définition de $\psi$, il vient

$$\boxed{\psi(x)=(x-1)\left(\int_0^1\frac{1-t}{(tx+1-t)^2}\,dt\right)^{1/2}.}$$

Le dénominateur reste strictement positif pour $x$ dans un voisinage de $[1/2,3/2]$ et $t\in[0,1]$. La dérivation sous l'intégrale à tout ordre, puis la positivité de l'intégrale, donnent $\psi\in C^\infty$. La formule donne $\psi'(1)=1/\sqrt2$. Pour $x\ne1$, en dérivant $\psi^2=f$,

$$2\psi(x)\psi'(x)=\frac{x-1}{x}.$$

Comme $\psi(x)$ a le signe de $x-1$, la dérivée est strictement positive partout. **La fonction $\psi$ est un difféomorphisme de classe $C^\infty$ sur son image.** On note $\pi_\psi$ son inverse, désigné par $\pi$ dans l'énoncé.

### Q16

#### Solution

Posons $y=\sqrt2\,\psi(t)$ et notons $\tau(y)=\pi_\psi(y/\sqrt2)$ son inverse. Les bornes transformées $y_-$ et $y_+$ encadrent strictement $0$. Avec $h=\tau'$ et $\phi_0(t)=\phi_0(1)-y^2/2$,

$$\sqrt n\,e^{-n\phi_0(1)}\int_{1/2}^{3/2}e^{n\phi_0(t)}\,dt=\sqrt n\int_{y_-}^{y_+} h(y)e^{-ny^2/2}\,dy.$$

Pour $P=\lfloor N/2\rfloor$, développons $h$ au degré $2P+1$ en zéro. Son reste est borné en module par $C|y|^{2P+2}$ sur $[y_-,y_+]$. Après intégration et multiplication par $\sqrt n$, ce reste est $O(n^{-P-1})$ par le changement d'échelle gaussien. Pour le polynôme, étendre l'intégration à $\mathbb R$ ne coûte qu'une erreur exponentielle, car les deux queues commencent à distance strictement positive de zéro. On le voit en conservant un facteur $e^{-y^2/2}$ pour l'intégrabilité et en majorant l'autre facteur par sa valeur à cette distance. La Q11.b donne alors

$$\boxed{\left|\sqrt n\,e^{-n\phi_0(1)}\int_{1/2}^{3/2}e^{n\phi_0(t)}\,dt-\sqrt{2\pi}\sum_{p=0}^P b_p n^{-p}\right|\le C' n^{-P-1}.}$$

La constante peut être choisie pour tout entier $n\ge1$. Les coefficients de la même suite pour tous les ordres sont

$$b_p=\frac{h^{(2p)}(0)}{2^p p!}.$$

Pour les calculer, on développe $y=\sqrt2\,\psi(1+s)$ en puissances de $s$. On identifie ensuite les coefficients du développement de $s=\tau(y)-1$ par composition. Le coefficient linéaire de $y$ en $s$ vaut $1$, ce qui permet de déterminer les coefficients inverses successivement. À l'ordre trois, le développement du logarithme donne

$$y=s-\frac{s^2}{3}+\frac{7s^3}{36}+O(s^4).$$

Par identification dans la composition,

$$\tau(y)=1+y+\frac{y^2}{3}+\frac{y^3}{36}+O(y^4).$$

Comme $\tau$ est $C^\infty$, ses coefficients de Taylor donnent $h(0)=1$ et $h''(0)=1/6$. On trouve

$$\boxed{b_0=1.}$$

$$\boxed{b_1=\frac1{12}.}$$

### Q17

#### Solution

Par la Q14.a et $\phi_0(1)=-1$, le quotient de $n!$ par $n^n e^{-n}\sqrt{2\pi n}$ est

$$\frac{n!}{n^ne^{-n}\sqrt{2\pi n}}=\frac{\sqrt n\,e^n}{\sqrt{2\pi}}\int_0^\infty e^{n\phi_0(t)}\,dt.$$

Sur $[1/2,3/2]$, on applique la Q16 avec $N=2j+1$. La Q14.b borne les queues normalisées par $C\sqrt n e^{-cn}$ pour un certain $c>0$. Pour chaque $j$, cette expression est $O(n^{-j-1})$. Ainsi, pour une constante $C''$ indépendante de $n$,

$$\boxed{|R_j(n)|\le C''n^{-j-1}.}$$

### Q18

#### Solution

Fixons $j\ge0$. Par la Q14.b les queues en $t$ sont exponentiellement petites après normalisation. Sur $[1/2,3/2]$, on pose $s=n^{-1/2}$ et $T=\sqrt n(t-1)$. Le développement de $\phi_0(1+z)$ commence par

$$\phi_0(1+z)=-1-\frac{z^2}{2}+\frac{z^3}{3}-\frac{z^4}{4}+O(z^5).$$

Pour contrôler le reste uniformément après le changement d'échelle, posons

$$g(z)=\int_0^1\frac{1-r}{(1+rz)^2}\,dr.$$

Taylor donne $\phi_0(1+z)+1=-z^2g(z)$. La fonction $g$ est $C^\infty$ pour $|z|\le1/2$ et y vérifie $g\ge 2/9$. Ainsi, avec $E(v,T)=\exp(-T^2g(vT))$,

$$\sqrt n\,e^n\int_{1/2}^{3/2} e^{n\phi_0(t)}\,dt=\int_{-1/(2s)}^{1/(2s)} E(s,T)\,dT.$$

Pour $|T|\le 1/(2s)$ et $0\le v\le s$, chaque dérivée de $E$ en $v$ est majorée en module par un polynôme en $|T|$ fois $e^{-2T^2/9}$. En effet, la dérivée d'ordre $\ell$ de l'exposant vaut $-T^{\ell+2}g^{(\ell)}(vT)$ et les dérivées de $g$ sont bornées sur $[-1/2,1/2]$. Taylor en $v$ jusqu'au degré $2j+1$ a donc un reste dont l'intégrale est $O(s^{2j+2})$.

Les coefficients sont des polynômes en $T$ multipliés par $e^{-T^2/2}$. Le coefficient du degré $m$ en $v$ a la parité de $m$ en $T$, par l'identité $E(-v,-T)=E(v,T)$. Les degrés impairs s'annulent sur l'intervalle symétrique. Pour les degrés pairs, on peut intégrer sur $\mathbb R$ avec une erreur exponentielle en $n$, par domination des polynômes par une gaussienne plus lente dans les queues. Les puissances restantes sont $s^{2p}=n^{-p}$ pour $0\le p\le j$. Les coefficients coïncident avec ceux de la Q17 par unicité du développement, en multipliant une différence éventuelle par la puissance de $n$ correspondant au premier coefficient distinct et en passant à la limite.

**On retrouve le reste $O(n^{-j-1})$ de la Q17 par développement direct.**

### Q19

#### Solution

Fixons $n\ge1$ et posons $\lambda=-\phi''(x_0)>0$. Dans la coordonnée $y=(x-x_0)l(x)$ de la Q10, la formule intégrale de la Q9.d montre que $l$ est $C^{2n+1}$, car $\phi''$ est de cette classe. Le changement et son inverse $\tau$ sont donc $C^{2n+1}$. L'amplitude transformée $h(y)=a(\tau(y))\tau'(y)$ est $C^{2n}$. On a $h(0)=a(x_0)/\sqrt{\lambda}$, et sur l'image $[-A,A]$ de $[x_-,x_+]$,

$$e^{-k\phi(x_0)}\int_{x_-}^{x_+}a(x)e^{k\phi(x)}\,dx=\int_{-A}^{A} h(y)e^{-ky^2/2}\,dy.$$

Développons $h$ au degré $2n-1$ en zéro. Le reste est $O(|y|^{2n})$ et son intégrale est $O(k^{-n-1/2})$ par changement d'échelle. Le polynôme peut être intégré sur $\mathbb R$ à une erreur exponentielle près. La Q11.b donne alors les puissances de $k^{-1}$ jusqu'à $k^{-(n-1)}$ après extraction du facteur $\sqrt{2\pi/k}$. D'après la Q9.b, les intégrales extérieures normalisées par $e^{-k\phi(x_0)}$ se fondent aussi dans l'erreur.

Les dérivées de $h$ en zéro ne dépendent que des dérivées de $a$ et de $\phi$ en $x_0$. En effet, la formule de la Q9.d détermine celles de $l$ en $x_0$, et les dérivations successives de $y(\tau(v))=v$ déterminent celles de $\tau$ en zéro à partir des dérivées de $y$ en $x_0$. En prenant la normalisation des coefficients demandée, on obtient

$$\boxed{\int_{a_1}^{a_2} a(x)e^{k\phi(x)}\,dx=\sqrt{\frac{2\pi}{k\lambda}}\,e^{k\phi(x_0)}\left[a(x_0)+\sum_{p=1}^{n-1}\frac{b_p(a,\phi,x_0)}{p!\,k^p}+k^{-n}R_n(a,\phi,k)\right].}$$

**Le reste $R_n(a,\phi,k)$ est borné pour $k\ge1$.** Les estimations le bornent à l'infini et sa continuité en $k$ le borne sur tout segment de $[1,\infty[$.

## Bilan

La localisation au voisinage du maximum fournit l'échelle $k^{-1/2}$. Le changement de variable ramène la phase à une gaussienne. Le développement de l'amplitude et l'annulation des moments impairs donnent les corrections en puissances entières de $k^{-1}$. Pour Stirling, le terme principal est $n^n e^{-n}\sqrt{2\pi n}$ et le premier coefficient de correction relative est $1/12$ devant $n^{-1}$.

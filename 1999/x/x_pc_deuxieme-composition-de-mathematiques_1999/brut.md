# X PC — Deuxième composition de mathématiques 1999 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de trois heures étudie la forme linéaire d’intégration sur $[-1,1]$. La première partie construit une formule de quadrature et en majore l’erreur. La deuxième calcule la norme de la forme linéaire sur un espace de polynômes de degré borné. La troisième examine sa continuité et la réalisation de sa norme quand le degré est quelconque.

## Première partie

### Q1

#### Solution

L’espace $E$ est formé des polynômes de degré au plus $n$. Posons $m=\lfloor n/2\rfloor$. Les monômes impairs ont une intégrale nulle sur $[-1,1]$ et le monôme $x^{2j}$ a pour intégrale $2/(2j+1)$. Par linéarité,

$$
\boxed{L(P)=2\sum_{j=0}^{m}\frac{a_{2j}}{2j+1}.}
$$

Comme $L(1)=2$, la forme linéaire est de rang $1$. Le théorème du rang donne

$$
\boxed{\dim\ker L=n.}
$$

Pour $1\le p\le n$, définissons $B_p$ par

$$
B_p(x)=x^p-\frac{1}{2}\int_{-1}^{1}t^p\,\mathrm{d}t.
$$

Chaque $B_p$ appartient au noyau, et les $B_p$ sont libres par comparaison des coefficients de degré positif. **La famille $(B_p)_{1\le p\le n}$ est donc une base de $\ker L$.** Elle est vide lorsque $n=0$.

### Q2

#### Solution

**a)** Pour $0\le i\le n$, le polynôme

$$
\boxed{P_i(x)=\prod_{\substack{0\le j\le n\\ j\ne i}}\frac{x-x_j}{x_i-x_j}}
$$

appartient à $E$ et possède les valeurs demandées aux nœuds. Le produit vide vaut $1$.

**b)** Pour $P\in E$, les deux membres de l’identité suivante ont les mêmes valeurs aux $n+1$ nœuds distincts et sont de degré au plus $n$.

$$
P=\sum_{i=0}^n P(x_i)P_i.
$$

Il suffit donc de prendre

$$
\boxed{\lambda_i=L(P_i).}
$$

Réciproquement, substituer $P_i$ à $P$ dans la représentation de $L$ impose cette valeur pour chaque coefficient, ce qui prouve l’unicité.

### Q3

#### Solution

La symétrie des nœuds donne $P_i(-x_j)=P_i(x_{n-j})$. Aux $n+1$ nœuds, $P_i(-x)$ et $P_{n-i}(x)$ coïncident. Ces polynômes sont de degré au plus $n$, donc ils sont égaux. Le changement de variable $t=-x$ dans l’intégrale donne

$$
\boxed{\lambda_{n-i}=\lambda_i.}
$$

Si $n$ est pair, $x^{n+1}$ est impair. Son intégrale est nulle. Dans la somme pondérée, la permutation $i\mapsto n-i$ change le signe de chaque puissance $x_i^{n+1}$ et conserve le poids associé. La somme est donc nulle. En décomposant chaque polynôme de degré au plus $n+1$ en un élément de $E$ et un multiple de $x^{n+1}$, on obtient

$$
\boxed{\int_{-1}^{1}P(x)\,\mathrm{d}x=\sum_{i=0}^n\lambda_iP(x_i).}
$$

### Q4

#### Solution

**a)** Soit $T_m$ le polynôme de Taylor de $f$ en $0$ à l’ordre $m$. Lorsque $f$ est de classe $\mathcal C^{m+1}$ et que la quadrature est exacte sur les polynômes de degré au plus $m$, on peut remplacer $f$ par $f-T_m$ dans l’erreur. Notons $M_{m+1}$ le supremum de $|f^{(m+1)}|$ sur $[-1,1]$. L’inégalité de Taylor-Lagrange donne, pour $x\in[-1,1]$,

$$
|f(x)-T_m(x)|\le \frac{M_{m+1}|x|^{m+1}}{(m+1)!}.
$$

En majorant l’intégrale du reste et ses valeurs aux nœuds, il vient

$$
\left|\int_{-1}^{1}f(x)\,\mathrm{d}x-\sum_{i=0}^n\lambda_i f(x_i)\right|\le \frac{M_{m+1}}{(m+1)!}\left(\frac{2}{m+2}+\sum_{i=0}^n|\lambda_i||x_i|^{m+1}\right).
$$

En prenant $m=n$ d’après Q2 et en utilisant $|x_i|\le 1$, on obtient les constantes

$$
\boxed{\alpha=\frac{2}{(n+2)!}}
$$

$$
\boxed{\beta=\frac{1}{(n+1)!}.}
$$

**b)** Sous les hypothèses de symétrie et de parité, Q3 permet de prendre $m=n+1$. La majoration de a) devient

$$
\boxed{\left|\int_{-1}^{1}f(x)\,\mathrm{d}x-\sum_{i=0}^n\lambda_i f(x_i)\right|\le M_{n+2}\left(\frac{2}{(n+3)!}+\frac{1}{(n+2)!}\sum_{i=0}^n|\lambda_i|\right).}
$$

### Q5

#### Solution

**a)** Les nœuds, dans l’ordre, sont $(-1,-1/2,0,1/2,1)$. Par symétrie, on peut noter $a$ la valeur commune de $\lambda_0$ et $\lambda_4$. De même, notons $b$ la valeur commune de $\lambda_1$ et $\lambda_3$. Posons enfin $c=\lambda_2$. L’exactitude pour $1$, $x^2$ et $x^4$ fournit, après division par $2$,

$$
a+b+\frac c2=1.
$$

$$
a+\frac b4=\frac13.
$$

$$
a+\frac b{16}=\frac15.
$$

La différence des deux dernières équations donne $3b/16=2/15$. On en déduit

$$
\boxed{(\lambda_0,\lambda_1,\lambda_2,\lambda_3,\lambda_4)=\frac1{45}(7,32,12,32,7).}
$$

**b)** Pour $f(x)=e^{x^2/16}$, écrivons $f^{(r)}=A_r f$. La relation $f'(x)=(x/8)f(x)$ donne la récurrence

$$
A_{r+1}(x)=A_r'(x)+\frac{x}{8}A_r(x).
$$

En partant de $A_0=1$, on obtient

$$
A_6(x)=\frac{15}{8^3}+\frac{45x^2}{8^4}+\frac{15x^4}{8^5}+\frac{x^6}{8^6}.
$$

Le produit $A_6(x)f(x)$ est positif et croissant en $|x|$ sur $[-1,1]$. Ainsi,

$$
M_6=\frac{10681e^{1/16}}{262144}.
$$

Les poids sont positifs et leur somme vaut $2$. La borne de Q4b donne donc déjà une erreur au plus égale à $M_6/315$. En conservant les facteurs $|x_i|^6$ dans l’estimation établie en Q4, on calcule

$$
\sum_{i=0}^4|\lambda_i||x_i|^6=\frac13.
$$

On en déduit la majoration

$$
\boxed{\left|\int_{-1}^{1}e^{(x/4)^2}\,\mathrm{d}x-\sum_{i=0}^4\lambda_i e^{(x_i/4)^2}\right|\le \frac{13M_6}{15120}.}
$$

Ce majorant est inférieur à $3{,}74\times 10^{-5}$, comme on le vérifie avec $e^{1/16}\le 16/15$, conséquence de $e^{-t}\ge 1-t$.

## Deuxième partie

### Q6

#### Solution

**a)** En dimension finie, $L$ est continue et la boule unité fermée de $N$ est compacte. La fonction $|L|$ y atteint donc son maximum $N(L)$ en un polynôme $Q$. Ce maximum est strictement positif car la constante $1/N(1)$ appartient à la boule et son image vaut $2/N(1)$. Ainsi $Q\ne 0$. Si $N(Q)<1$, le polynôme $Q/N(Q)$ est dans la boule et son image en valeur absolue est strictement supérieure à $N(L)$. Par conséquent,

$$
\boxed{N(Q)=1.}
$$

**b)** Si $|L(P)|\le K N(P)$ pour tout $P\in E$, alors $|L(P)|\le K$ sur la boule unité et donc $N(L)\le K$. Si un polynôme $Q$ vérifie $N(Q)=1$ et $|L(Q)|=K$, la définition du supremum donne aussi $N(L)\ge K$. **Dans ce cas, $N(L)=K$.**

### Q7

#### Solution

Le plus grand carré des coefficients est au plus leur somme, et chacun des $n+1$ carrés est majoré par $N_\infty(P)^2$. En prenant les racines carrées,

$$
\boxed{N_\infty(P)\le N_2(P)}
$$

et

$$
\boxed{N_2(P)\le \sqrt{n+1}\,N_\infty(P).}
$$

Les constantes sont optimales, comme le montrent respectivement $P(x)=1$ et $P(x)=\sum_{p=0}^n x^p$.

### Q8

#### Solution

On reprend $m=\lfloor n/2\rfloor$.

**a)** La formule de Q1 donne

$$
|L(P)|\le 2N_\infty(P)\sum_{j=0}^m\frac1{2j+1}.
$$

Le polynôme suivant est de norme $N_\infty$ égale à $1$ et réalise l’égalité.

$$
\boxed{Q_\infty(x)=\sum_{j=0}^m x^{2j}.}
$$

D’après Q6b,

$$
\boxed{N_\infty(L)=2\sum_{j=0}^m\frac1{2j+1}.}
$$

**b)** Posons

$$
S_m=\sum_{j=0}^m\frac1{(2j+1)^2}.
$$

Par Cauchy–Schwarz appliquée aux coefficients pairs,

$$
|L(P)|\le 2\sqrt{S_m}\left(\sum_{j=0}^m a_{2j}^2\right)^{1/2}.
$$

La racine de la somme des seuls carrés pairs est majorée par $N_2(P)$. Le polynôme

$$
\boxed{Q_2(x)=\frac1{\sqrt{S_m}}\sum_{j=0}^m\frac{x^{2j}}{2j+1}}
$$

a pour norme $N_2$ la valeur $1$ et pour image $2\sqrt{S_m}$. Ainsi,

$$
\boxed{N_2(L)=2\sqrt{S_m}.}
$$

## Troisième partie

### Q9

#### Solution

**a)** Dans $F$, l’espace des polynômes de degré quelconque, posons pour $k\in\mathbb N$

$$
\boxed{P_k(x)=\sum_{j=0}^k x^{2j}.}
$$

On a $N_\infty(P_k)=1$ et, en intégrant chaque monôme,

$$
L(P_k)\ge \sum_{j=0}^k \frac1{j+1}.
$$

Cette inégalité résulte de $L(P_k)=2\sum_{j=0}^k 1/(2j+1)$. La série harmonique diverge, donc $L(P_k)$ tend vers $+\infty$.

**b)** Les polynômes $P_k/L(P_k)$ tendent vers $0$ pour $N_\infty$, tandis que leurs images valent constamment $1$. **La forme $L$ est discontinue pour $N_\infty$.**

### Q10

#### Solution

**a)** La série à termes positifs

$$
S=\sum_{j=0}^{\infty}\frac1{(2j+1)^2}
$$

converge par comparaison avec la série de Riemann d’exposant $2$. Pour tout polynôme non nul $P$ de degré $d$, Q8b appliquée avec $n=d$ donne

$$
|L(P)|\le 2\sqrt{S_{\lfloor d/2\rfloor}}\,N_2(P).
$$

On en déduit $|L(P)|\le 2\sqrt{S}\,N_2(P)$ pour tout $P\in F$, y compris le polynôme nul. Les valeurs de $|L|$ sur la boule unité sont donc bornées et leur supremum existe. Cette majoration donne aussi la continuité de $L$ pour $N_2$.

Pour chaque $k$, appliquons Q8b avec $n=2k$. On obtient un polynôme de norme $N_2$ égale à $1$ et d’image $2\sqrt{S_k}$. En faisant tendre $k$ vers l’infini, on obtient

$$
\boxed{|\!|\!|L|\!|\!|=2\sqrt{S}.}
$$

**b)** Tout polynôme $Q$ de norme $N_2$ égale à $1$ a un degré fini $d$. La somme partielle $S_{\lfloor d/2\rfloor}$ est strictement inférieure à $S$, car la série comporte encore des termes strictement positifs. La majoration de a) donne

$$
|L(Q)|<|\!|\!|L|\!|\!|.
$$

**Aucun polynôme de la sphère unité n’atteint le supremum.**

## Bilan

La symétrie des nœuds donne un ordre d’exactitude supplémentaire lorsque $n$ est pair. En degré quelconque, la forme d’intégration est discontinue pour $N_\infty$. Elle est continue pour $N_2$, et sa norme est la limite d’une suite strictement croissante de normes en degré borné.

# X P prime — Première composition de mathématiques 1993 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Ce problème de quatre heures étudie, pour un paramètre complexe $\lambda\ne 0$, l'espace $E_\lambda$ des fonctions $f$ de classe $C^1$ de $\mathbb R$ dans $\mathbb C$ telles que

$$
f(x+1)-f(x-1)=\lambda f'(x).
$$

On note $\Delta f$ le membre de gauche, considéré comme une fonction de $x$. La partie I traite de la régularité des solutions, des polynômes et des solutions périodiques. La partie II introduit un opérateur de moyenne. La partie III étudie ses points fixes bornés et caractérise les solutions de $E_2$ dont une dérivée est bornée. La partie IV construit des solutions exponentielles pour des paramètres réels assez négatifs.

## Partie I

### Q1

#### Solution

**a)** Si $f$ est de classe $C^k$, ses translatées et donc $\Delta f$ le sont aussi. L'identité $f'=\lambda^{-1}\Delta f$ donne alors $f\in C^{k+1}$. Par récurrence à partir de $C^1$, **$f$ est de classe $C^\infty$.**

**b)** Les translations commutent avec la dérivation. En dérivant l'équation et en itérant, on obtient $f^{(n)}=\lambda^{-n}\Delta^n f$. Les deux translations $x\mapsto x+1$ et $x\mapsto x-1$ commutent, donc le binôme donne, pour tout entier $n\ge 0$,

$$
\boxed{f^{(n)}(x)=\frac{1}{\lambda^n}\sum_{j=0}^n(-1)^j\binom{n}{j}f(x+n-2j).}
$$

**c)** Si $M=\|f\|_\infty<+\infty$, la somme des coefficients binomiaux donne

$$
\|f^{(n)}\|_\infty\le M\left(\frac{2}{|\lambda|}\right)^n.
$$

Par Taylor avec reste intégral, pour tout centre $a$ et tout $x$ réels,

$$
\left|f(x)-\sum_{n=0}^N\frac{f^{(n)}(a)}{n!}(x-a)^n\right| \le M\frac{(2|x-a|/|\lambda|)^{N+1}}{(N+1)!}.
$$

Le membre de droite tend vers zéro, d'où le **développement en série entière valable sur tout $\mathbb R$**,

$$
\boxed{f(x)=\sum_{n=0}^\infty\frac{f^{(n)}(a)}{n!}(x-a)^n.}
$$

### Q2

#### Solution

Pour un polynôme $P$, les formules de Taylor en $x$ donnent

$$
\Delta P-\lambda P'=(2-\lambda)P'+2\sum_{j\ge 1}\frac{P^{(2j+1)}}{(2j+1)!}.
$$

Si $\lambda\ne 2$ et $\deg P=d\ge 1$, le terme de degré $d-1$ de $(2-\lambda)P'$ ne peut être compensé par les autres termes. Si $\lambda=2$ et $d\ge 3$, le terme de degré $d-3$ de $P'''/3$ ne peut être compensé par les dérivées d'ordre au moins cinq. Les constantes vérifient toujours l'équation. Lorsque $\lambda=2$, tout polynôme de degré au plus deux la vérifie puisque les dérivées d'ordre au moins trois s'annulent.

**Les solutions polynomiales sont les constantes pour $\lambda\ne 2$ et les polynômes de degré au plus deux pour $\lambda=2$.**

### Q3

#### Solution

Prenons un entier $N>T/|\lambda|$ et les $N$ points $jT/N$ pour $0\le j<N$. Si une solution $T$-périodique $f$ s'annule en ces points, elle s'annule en chaque point de la grille $(T/N)\mathbb Z$. Tout réel est à distance au plus $T/(2N)$ d'un tel zéro, donc

$$
\|f\|_\infty\le\frac{T}{2N}\|f'\|_\infty.
$$

L'équation donne $\|f'\|_\infty\le 2\|f\|_\infty/|\lambda|$. Ainsi $\|f\|_\infty\le (T/(N|\lambda|))\|f\|_\infty$ et $f=0$. L'application d'évaluation aux $N$ points est linéaire et injective de $E_\lambda(T)$ dans $\mathbb C^N$, ce qui prouve que **$E_\lambda(T)$ est de dimension finie.**

Posons $h=f'$ et $\mu=\lambda/2$. Le théorème fondamental de l'analyse donne

$$
\frac12\int_{-1}^1 h(x+t)\,dt=\mu h(x).
$$

Pour $t\in\mathbb R$, posons $I(t)=\int_0^T h(x+t)\overline{h(x)}\,dx$. En conjuguant, puis en changeant $x$ en $x+t$ et en utilisant la périodicité, on obtient $I(-t)=\overline{I(t)}$. Par intégration de l'équation de moyenne contre $\overline h$ et échange des intégrales,

$$
\mu\int_0^T |h(x)|^2\,dx=\frac12\int_{-1}^1 I(t)\,dt.
$$

Le membre de droite est réel. Si $\lambda$ est non réel, il s'ensuit que $h=0$.

Pour le seuil en module, développons le carré, en utilisant l'équation de moyenne et le fait que l'intégrale de $|h(x+t)|^2$ sur une période est indépendante de $t$.

$$
\frac12\int_0^T\int_{-1}^1 |h(x+t)-\mu h(x)|^2\,dt\,dx = (1-|\mu|^2)\int_0^T |h(x)|^2\,dx.
$$

Si $|\mu|>1$, la non-négativité du membre de gauche impose $h=0$. Si $|\mu|=1$, l'intégrande continue et non négative est nulle partout sur le rectangle. À $t=0$, on a $h(x)=\mu h(x)$, puis $h(x+t)=h(x)$ pour $|t|\le 1$, d'abord sur une période pour $x$, puis sur $\mathbb R$. Donc $h$ est constante. Comme $\int_0^T h(x)\,dx=f(T)-f(0)=0$, elle est nulle.

Les fonctions constantes appartiennent à $E_\lambda(T)$. Si $|\lambda|\ge 2$ ou si $\lambda\notin\mathbb R$, on a donc

$$
\boxed{\dim_{\mathbb C}E_\lambda(T)=1.}
$$

Le seuil $2$ est optimal uniformément en $T$. En effet, pour $0<\omega<\pi$, la fonction non constante $x\mapsto e^{i\omega x}$ est de période $2\pi/\omega$ et appartient à $E_{2\sin(\omega)/\omega}$. Ces paramètres tendent vers $2$ quand $\omega\to 0^+$.

## Partie II

Pour $f$ continue, on note

$$
(Jf)(x)=\frac12\int_{-1}^1 f(x+t)\,dt.
$$

### Q4

#### Solution

**a)** En notant $F$ une primitive de $f$, on a

$$
(Jf)(x)=\frac12\bigl(F(x+1)-F(x-1)\bigr).
$$

Si $f$ est de classe $C^k$, $F$ est de classe $C^{k+1}$, donc $Jf$ aussi. Pour voir que ce gain est optimal, prenons $f(x)=(\max(x,0))^{k+1}$, qui est de classe $C^k$. Au voisinage de $x=-1$, $(Jf)'(x)=f(x+1)/2$ car $f(x-1)=0$. La dérivée d'ordre $k$ de $(Jf)'$ y est un multiple non nul de $\max(x+1,0)$, qui n'est pas dérivable en $-1$. Ainsi $Jf\notin C^{k+2}$.

**L'inclusion vaut exactement pour les entiers $0\le k'\le k+1$.**

**b)** Pour $f$ de classe $C^1$, intégrons $f'$ entre $x-1$ et $x+1$.

$$
\boxed{\Delta f=2Jf'.}
$$

On a également $(Jf)'=\Delta f/2$ par la formule de la question a).

### Q5

#### Solution

**a)** Pour toute fonction continue bornée $f$, l'inégalité triangulaire intégrale donne $\|Jf\|_\infty\le \|f\|_\infty$. Si $Jf=\mu f$, alors

$$
(|\mu|-1)\|f\|_\infty\le 0.
$$

Pour $|\mu|>1$, **la seule solution continue bornée est la fonction nulle**, qui vérifie bien l'équation.

**b)** Si $f\in E_{2\mu}$, Q4 donne $Jf'=\mu f'$. Si $f'$ est bornée et $|\mu|>1$, la question a) impose $f'=0$. **Les solutions demandées sont exactement les constantes.**

**c)** Pour $K\in\mathbb R$, posons

$$
m(K)=\int_0^1\cosh(Kt)\,dt.
$$

En appliquant $J$ à la dérivée de $x\mapsto e^{Kx}$, on trouve pour $K\ne 0$ que cette exponentielle appartient à $E_{2\mu}$ si et seulement si $m(K)=\mu$. La fonction $m$ est paire, continue, strictement croissante sur $[0,+\infty[$ et vaut $1$ en zéro. Pour $K>0$, on a

$$
m(K)\ge\frac12\cosh(K/2).
$$

Le membre de droite tend vers $+\infty$ avec $K$. Pour $\mu>1$, il existe donc un unique $K>0$ tel que $m(K)=\mu$. **Les deux exponentielles cherchées sont $x\mapsto e^{Kx}$ et $x\mapsto e^{-Kx}$.**

## Partie III

### Q6

#### Solution

Soit $h$ continue et bornée, avec $Jh=h$. On reprend les fonctions de l'énoncé, définies par

$$
u_0(x)=\frac12\int_{-1}^1 |h(x+t)-h(x)|^2\,dt.
$$

Pour $n\ge 1$, on a $u_n=Ju_{n-1}$. Ces fonctions sont toutes continues.

**a)** En écrivant $h(u)-h(v)$ comme la moyenne de $h(u+t)-h(v+t)$, Cauchy–Schwarz pour la mesure $dt/2$ de masse un donne

$$
\boxed{|h(u)-h(v)|^2\le \frac12\int_{-1}^1|h(u+t)-h(v+t)|^2\,dt.}
$$

**b)** Appliquons a) à $u=x+s$, $v=x$ et intégrons en $s$ sur $[-1,1]$ avec la mesure $ds/2$. Par échange des intégrales de l'intégrande continue,

$$
u_0(x)\le \frac12\int_{-1}^1 u_0(x+t)\,dt.
$$

Le membre de droite est $u_1(x)$, donc **$u_1\ge u_0$.**

**c)** L'opérateur $J$ préserve l'ordre entre fonctions réelles. En appliquant $J$ à $u_n\ge u_{n-1}$, on obtient $u_{n+1}\ge u_n$. **La suite $(u_n)$ est croissante et ses termes sont non négatifs.**

**d)** Le développement du carré donne

$$
u_0=J(|h|^2)-2\operatorname{Re}\bigl(\overline h\,Jh\bigr)+|h|^2.
$$

Comme $Jh=h$, il vient

$$
\boxed{u_0=J(|h|^2)-|h|^2.}
$$

**e)** En appliquant $J^n$ à cette égalité, avec $J^0$ l'identité, on obtient

$$
u_n=J^{n+1}(|h|^2)-J^n(|h|^2).
$$

La somme est télescopique.

$$
\sum_{n=0}^N u_n(x)=J^{N+1}(|h|^2)(x)-|h(x)|^2.
$$

Comme $J$ préserve l'ordre et fixe les constantes, le membre de droite est majoré par $\|h\|_\infty^2-|h(x)|^2$. Les sommes partielles sont croissantes et majorées, donc **$\sum_{n\ge 0}u_n(x)$ converge pour tout $x$.**

**f)** La convergence implique $u_n(x)\to 0$. Or $u_n(x)\ge u_0(x)\ge 0$, donc $u_0(x)=0$ pour tout $x$. La continuité de l'intégrande non négative dans la définition de $u_0$ entraîne $h(x+t)=h(x)$ pour tout $|t|\le 1$. En subdivisant tout segment en intervalles de longueur au plus un, on constate que $h$ est constante. Réciproquement, toute constante est fixée par $J$.

**Les points fixes continus bornés de $J$ sont exactement les constantes.**

### Q7

#### Solution

Soit $f\in E_2$ telle que $g=f^{(p)}$ soit bornée. Par Q1, les dérivées de $f$ appartiennent à $E_2$, donc $\Delta g=2g'$. Comme $g$ est bornée, $g'$ l'est également. Par Q4, $Jg'=g'$. La Q6 impose alors que $g'$ soit constante. Ainsi $g$ est affine et sa bornitude la force à être constante.

Pour $p=0$, cela donne directement que $f$ est constante. Pour $p\ge 1$, l'intégration donne un polynôme de degré au plus $p$. La Q2 borne de plus son degré par deux. Réciproquement, tout polynôme de degré au plus $\min(p,2)$ appartient à $E_2$ et sa dérivée d'ordre $p$ est constante ou nulle.

**Les solutions sont les constantes si $p=0$, les fonctions affines si $p=1$ et les polynômes de degré au plus deux si $p\ge 2$.**

## Partie IV

### Q8

#### Solution

**a)** Posons $z=a+ib$ pour $a,b$ réels. On a $\sinh z=\sinh a\cos b+i\cosh a\sin b$. Pour $z\ne 0$, on multiplie le numérateur et le dénominateur de $g(z)=\sinh z/z$ par $\overline z$.

$$
\boxed{\operatorname{Re}g(z)=\frac{a\sinh a\cos b+b\cosh a\sin b}{a^2+b^2}.}
$$

$$
\boxed{\operatorname{Im}g(z)=\frac{a\cosh a\sin b-b\sinh a\cos b}{a^2+b^2}.}
$$

En $z=0$, les parties réelle et imaginaire valent respectivement $1$ et $0$.

**b)** La fonction $\varphi$ de l'énoncé, donnée par $\tanh(a)/a$ pour $a>0$ et par $1$ en zéro, vérifie sur $[0,+\infty[$

$$
\varphi(a)=\int_0^1\frac{dt}{\cosh^2(at)}.
$$

Pour $t>0$, l'intégrande est strictement décroissante en $a\ge 0$, donc **$\varphi$ est strictement décroissante**. Elle est continue, vaut $1$ en zéro et tend vers $0$ à l'infini par $0<\tanh a\le 1$ pour $a>0$. Elle admet donc une réciproque continue $\psi$ de $]0,1]$ sur $[0,+\infty[$.

**c)** Posons $a=\psi(x)$. Lorsque $x\to 0^+$, on a $a\to +\infty$ et $x=\tanh(a)/a$. En exprimant $\tanh a$ à l'aide des exponentielles, on obtient

$$
\psi(x)-\frac1x=-\frac{2a}{e^{2a}-1}.
$$

Par croissance comparée,

$$
\boxed{\lim_{x\to 0^+}\left(\psi(x)-\frac1x\right)=0.}
$$

**d)** Sur $]\pi,5\pi/4]$, posons $y(b)=\tan b/b$. Comme $0<\tan b\le 1$ sur cet intervalle, $0<y(b)\le 1/\pi<1$. La fonction demandée est donc définie, notamment avec $\alpha=\pi/4$. Notons-la $F$.

$$
F(b)=y(b)\cos b\cosh\bigl(\psi(y(b))\bigr).
$$

Quand $b\to\pi^+$, $y(b)\to 0^+$ et $\cos b\to -1$. D'après c), $\psi(y)=1/y+o(1)$, ce qui donne $\cosh(\psi(y))\sim e^{1/y}/2$. Il en résulte, par $y e^{1/y}\to+\infty$,

$$
\boxed{\lim_{b\to\pi^+}F(b)=-\infty.}
$$

**e)** Pour $b\in]\pi,5\pi/4]$, prenons $a=\psi(y(b))$ et $K=a+ib$. Puisque $\tanh a/a=\tan b/b$, on a

$$
a\cosh a\sin b=b\sinh a\cos b.
$$

D'après a), $g(K)$ est réel. En identifiant les parties imaginaires dans $\sinh K=K g(K)$ et en divisant par $b$, on trouve

$$
g(K)=\frac{\cosh a\sin b}{b}.
$$

Ainsi $g(K)=F(b)$. Prenons $\beta=2F(5\pi/4)$, qui est strictement négatif. La fonction $2F$ est continue sur $]\pi,5\pi/4]$ et tend vers $-\infty$ à gauche. Le théorème des valeurs intermédiaires donne, pour tout $\lambda\le\beta$, un $b$ tel que $2F(b)=\lambda$. Le $K$ associé est non nul et vérifie $2\sinh K=\lambda K$. Pour $f(x)=e^{Kx}$, on a $\Delta f=2\sinh K\,f$ et $f'=Kf$, donc **$x\mapsto e^{Kx}$ appartient à $E_\lambda$.**

## Bilan

Les translations donnent le lissage des solutions et, pour les fonctions bornées, un développement de Taylor convergent sur toute la droite. Le paramètre $2$ est celui où la différence centrée vaut exactement deux fois la dérivée sur les polynômes de degré au plus deux. Pour les solutions périodiques, la moyenne symétrique appliquée à $f'$ donne le seuil $|\lambda|\ge 2$ et exclut toute solution non constante pour $\lambda$ non réel. Les points fixes bornés de cette moyenne sont les constantes, ce qui règle le cas des dérivées bornées dans $E_2$. Enfin, les modes exponentiels sont obtenus en résolvant $2\sinh K=\lambda K$ avec $K\ne 0$.

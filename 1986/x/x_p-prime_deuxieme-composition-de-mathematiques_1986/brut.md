# X P prime — Deuxième composition de mathématiques 1986 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c46679a284c399d55d97608ff4e3376d92b66496#diff-e4a03a45829d190c46938dfa047ed85730b38a2ae6894a6553e0e5a522ba30d0) |

## Présentation du sujet

Cette épreuve de quatre heures établit des inégalités entre les normes uniformes d’une fonction et de ses dérivées. La partie I traite des polynômes trigonométriques, la partie II des polynômes sur $[-1,1]$ et la partie III des fonctions dérivables bornées sur $\mathbb R$.

## Partie I

On note $\mathcal T_n$ l’espace des polynômes trigonométriques d’ordre au plus $n$ et $\|f\|$ la norme uniforme sur $\mathbb R$.

### Q1

#### Solution

Par les formules d’Euler, il existe des coefficients complexes $c_j$ tels que

$$
f(x)=\sum_{j=-n}^{n}c_j e^{ijx}.
$$

Le polynôme $P(z)=\sum_{j=-n}^{n}c_j z^{j+n}$ est de degré au plus $2n$ et vérifie

$$
P(e^{ix})=e^{inx}f(x).
$$

Les $2n+1$ zéros donnés dans $[\alpha,\alpha+2\pi[$ fournissent autant de racines distinctes de $P$, puisque l’exponentielle $x\mapsto e^{ix}$ est injective sur cet intervalle. Ainsi $P=0$ et **$f$ est identiquement nulle**.

### Q2

#### Solution

Pour $s(x)=a\sin(nx+b)$ et $n\geq 1$, l’argument parcourt $\mathbb R$. On a donc $\|s\|=|a|$. En dérivant, $s'(x)=na\cos(nx+b)$, d’où

$$
\boxed{\|s'\|=n\|s\|}.
$$

### Q3

#### Solution

**a)** Supposons $g'(u)=\|g'\|>n\|g\|$ et posons $A=\|g'\|/n$. On reprend la fonction de l’énoncé

$$
h(x)=A\sin\bigl(n(x-u)\bigr)-g(x).
$$

Pour $0\leq j\leq 2n$, posons $t_j=u+\pi/(2n)+j\pi/n$. On a

$$
h(t_j)=(-1)^j A-g(t_j).
$$

Puisque $A>\|g\|$, le signe de $h(t_j)$ est $(-1)^j$. Chaque intervalle $]t_j,t_{j+1}[$ contient donc au moins un zéro de $h$. Comme $h\in\mathcal T_n$ et $h(t_0)>0$, la question I.1 exclut tout autre zéro dans $[t_0,t_0+2\pi[$. Le zéro unique de chaque intervalle sépare ses deux signes opposés. **Il y a exactement $2n$ changements de signe sur l’intervalle demandé.**

**b)** On dérive la définition de $h$ en $u$.

$$
h'(u)=\|g'\|-g'(u).
$$

Ainsi $h'(u)=0$ et, par périodicité, $h'(u+2\pi)=0$. Comme $h$ est $2\pi$-périodique et, d'après a), n'a que $2n$ zéros dans $[t_0,t_0+2\pi[$, chaque classe modulo $2\pi$ de ses zéros a un représentant unique dans $[u,u+2\pi[$ : cet intervalle en contient donc exactement $2n$. Numérotons-les $r_1<\cdots<r_{2n}$ et posons $r_{2n+1}=r_1+2\pi$. Rolle fournit un zéro de $h'$ dans chaque $]r_j,r_{j+1}[$. Ces $2n$ zéros sont distincts modulo $2\pi$, car ils appartiennent à $]r_1,r_1+2\pi[$. Par périodicité, ils donnent $2n$ zéros distincts dans $[u,u+2\pi[$. En ajoutant $u+2\pi$, on obtient **au moins $2n+1$ zéros dans $[u,u+2\pi]$**.

**c)** Comme $g'$ atteint son maximum en $u$, on a $g''(u)=0$. Le sinus intervenant dans $h$ s’annule en $u$, donc

$$
h''(u)=-g''(u).
$$

Ainsi $h''(u)=0$. Entre $2n+1$ zéros ordonnés de $h'$ dans $[u,u+2\pi]$, Rolle donne $2n$ zéros distincts de $h''$ dans $]u,u+2\pi[$. Avec $u$ cela fait $2n+1$ zéros distincts dans $[u,u+2\pi[$. La question I.1 appliquée à $h''\in\mathcal T_n$ donne $h''=0$. Puisque $h'(u)=0$, la fonction $h$ est constante, de valeur $-g(u)$. Par conséquent

$$
\boxed{g(x)=\frac{\|g'\|}{n}\sin\bigl(n(x-u)\bigr)+g(u)}.
$$

**d)** Le sinus prenant les valeurs $1$ et $-1$, la forme obtenue donne

$$
\|g\|=A+|g(u)|.
$$

Cela contredit $A>\|g\|$. **Les hypothèses sur $g$ sont incompatibles.**

### Q4

#### Solution

Pour $f\in\mathcal T_n$, la fonction continue $|f'|$ atteint sa norme sur une période. Si $\|f'\|>n\|f\|$, en choisissant $g=f$ ou $g=-f$ selon le signe de $f'$ au point d’atteinte, on vérifie les hypothèses de I.3. Cette contradiction donne $\|f'\|\leq n\|f\|$. Les dérivées successives restent dans $\mathcal T_n$, d’où par récurrence, pour tout entier $k\geq 0$,

$$
\boxed{\|f^{(k)}\|\leq n^k\|f\|}.
$$

Pour $f(x)=\sin(nx)$, la dérivée d’ordre $k$ est $n^k\sin(nx+k\pi/2)$ et sa norme vaut $n^k$. **L’égalité est atteinte pour tout $k$**, et pour toute fonction si $k=0$.

## Partie II

On note $\mathcal P_n$ l’espace des polynômes de degré au plus $n$. La quantité $N(P)$ est le maximum de $|P|$ sur $[-1,1]$ et $N'(P)$ est le plus grand module de ses coefficients.

### Q1

#### Solution

**a)** Définissons les polynômes $T_0(X)=1$ et $T_1(X)=X$, puis, pour $m\geq 1$,

$$
T_{m+1}(X)=2XT_m(X)-T_{m-1}(X).
$$

La formule d’addition pour le cosinus donne par récurrence $T_m(\cos t)=\cos(mt)$. Chaque $T_m$ est de degré $m$, car le premier terme de la récurrence est de degré $m+1$ et le second de degré $m-1$. En prenant $t=\arccos x$, on obtient $C=T_n$ sur $[-1,1]$. Comme $|C(x)|\leq 1$ et $C(1)=1$,

$$
\boxed{N(C)=1}.
$$

**b)** Pour tout réel $t$, la formule d’addition donne

$$
|\sin((m+1)t)|\leq|\sin(mt)|+|\sin t|.
$$

Par récurrence à partir de $m=0$, on a $|\sin(nt)|\leq n|\sin t|$. Pour $0<t<\pi$, en dérivant $C(\cos t)=\cos(nt)$, on trouve

$$
C'(\cos t)=n\frac{\sin(nt)}{\sin t}.
$$

Ainsi $|C'(x)|\leq n^2$ sur $]-1,1[$, puis sur $[-1,1]$ par continuité. Si $n\geq 1$, le quotient des sinus tend vers $n$ lorsque $t$ tend vers zéro, donc $C'(1)=n^2$. Pour $n=0$, $C$ est constante. Dans tous les cas,

$$
\boxed{N(C')=n^2}.
$$

### Q2

#### Solution

Pour $n\geq 1$, les $n$ racines de $C$ sont, dans l’ordre décroissant,

$$
x_i=\cos\left(\frac{(2i-1)\pi}{2n}\right).
$$

En effet, les $n$ angles correspondants sont les zéros de $t\mapsto\cos(nt)$ sur $]0,\pi[$.

**a)** Les extrémités du segment sont opposées et $x_1=\cos(\pi/(2n))\geq 0$. Pour $x\in[x_n,x_1]$, on en déduit

$$
\sqrt{1-x^2}\geq\sin\left(\frac{\pi}{2n}\right).
$$

En appliquant l’inégalité de II.1 b) à $\pi/(2n)$, on obtient $1\leq n\sin(\pi/(2n))$. Par conséquent **$n\sqrt{1-x^2}\geq 1$ sur $[x_n,x_1]$**.

**b)** Pour $t_i=(2i-1)\pi/(2n)$, on a $|\sin(nt_i)|=1$ et $\sin t_i=\sqrt{1-x_i^2}>0$. La formule de II.1 b) donne

$$
\boxed{|C'(x_i)|=\frac{n}{\sqrt{1-x_i^2}}}.
$$

### Q3

#### Solution

On pose $M(Q)=\sup_{x\in[-1,1]}|Q(x)|\sqrt{1-x^2}$, avec $Q\in\mathcal P_{n-1}$ et $n\geq 1$.

**a)** Pour chaque $i$, le quotient $C(X)/(X-x_i)$ est un polynôme de degré $n-1$ dont la valeur en $x_i$ est $C'(x_i)$. Divisé par $C'(x_i)$, il vaut $1$ en $x_i$ et $0$ aux autres racines de $C$. Il en résulte que, pour $C(x)\ne 0$,

$$
\boxed{Q(x)=\sum_{i=1}^{n}Q(x_i)\frac{C(x)}{(x-x_i)C'(x_i)}}.
$$

En effet, les deux membres, en prolongeant les quotients par leurs valeurs polynomiales, sont de degré au plus $n-1$ et coïncident en $n$ points distincts.

**b)** Pour $x\in[x_n,x_1]$, II.2 a) donne directement

$$
|Q(x)|\leq nM(Q).
$$

Pour $x\in[-1,1]\setminus[x_n,x_1]$, tous les $x-x_i$ ont le même signe. En dérivant la factorisation de $C$, on obtient

$$
C'(x)=\sum_{i=1}^{n}\frac{C(x)}{x-x_i}.
$$

Les termes de cette somme sont de même signe, donc la somme de leurs modules vaut $|C'(x)|$. En outre, II.2 b) et la définition de $M$ donnent

$$
\frac{|Q(x_i)|}{|C'(x_i)|}\leq \frac{M(Q)}{n}.
$$

En appliquant la formule d’interpolation, il vient

$$
|Q(x)|\leq\frac{M(Q)}{n}|C'(x)|.
$$

Comme $N(C')=n^2$, la même borne $nM(Q)$ vaut à l’extérieur du segment. Ainsi

$$
\boxed{N(Q)\leq nM(Q)}.
$$

### Q4

#### Solution

**a)** Supposons $n\geq 1$. Les polynômes $T_0,\ldots,T_n$ de II.1 forment une base de $\mathcal P_n$ par leurs degrés distincts. Comme $T_j(\cos t)=\cos(jt)$, la fonction $F(t)=P(\cos t)$ appartient à $\mathcal T_n$. On a $\|F\|=N(P)$ et $F'(t)=-\sin t\,P'(\cos t)$. La question I.4 donne $|F'(t)|\leq nN(P)$. Pour $x\in]-1,1[$, on prend $t=\arccos x$ pour obtenir

$$
\boxed{|P'(x)|\leq nN(P)(1-x^2)^{-1/2}}.
$$

Pour $n=0$, la dérivée de $P$ est nulle, ce qui donne également cette inégalité.

**b)** Si $n=0$, seul $k=0$ est à considérer et la borne demandée est une égalité. Pour $n\geq 1$, la question a) entraîne $M(P')\leq nN(P)$, le poids étant nul aux extrémités. Comme $P'\in\mathcal P_{n-1}$, II.3 b) donne

$$
N(P')\leq n^2N(P).
$$

Itérons cette borne avec les degrés majorants $n,n-1,\ldots,n-k+1$. Pour $0\leq k\leq n$, y compris $k=0$ avec un produit vide, on obtient

$$
\boxed{N(P^{(k)})\leq\left(\frac{n!}{(n-k)!}\right)^2N(P)}.
$$

**c)** Pour $P(X)=\sum_{j=0}^n a_j X^j$, l’inégalité triangulaire sur $[-1,1]$ donne $N(P)\leq(n+1)N'(P)$. Réciproquement, $a_j=P^{(j)}(0)/j!$, donc la question b) donne

$$
|a_j|\leq\frac{1}{j!}\left(\frac{n!}{(n-j)!}\right)^2 N(P).
$$

Chaque facteur devant $N(P)$ est au plus $(n!)^2$. Les deux quantités sont bien des normes. En particulier, $N(P)=0$ force le polynôme à s’annuler sur tout un intervalle. Pour $P\ne 0$,

$$
\boxed{\frac{1}{n+1}\leq\frac{N'(P)}{N(P)}}
$$

$$
\boxed{\frac{N'(P)}{N(P)}\leq (n!)^2}.
$$

## Partie III

Soit $f$ une fonction $n$ fois dérivable sur $\mathbb R$, avec $n\geq 1$. On pose $A=\|f\|$ et $B=\|f^{(n)}\|$, finis par hypothèse.

### Q1

#### Solution

**a)** Pour $x\in\mathbb R$, posons

$$
P_x(y)=\sum_{j=0}^{n-1}\frac{f^{(j)}(x)}{j!}y^j.
$$

L’inégalité de Taylor-Lagrange entre $x$ et $x+y$ donne

$$
|f(x+y)-P_x(y)|\leq\frac{B}{n!}|y|^n.
$$

Pour $|y|\leq 1$, on en déduit $|P_x(y)|\leq A+B/n!$. Ainsi, uniformément en $x$,

$$
\boxed{N(P_x)\leq A+\frac{B}{n!}}.
$$

**b)** Pour $0<k<n$, on a $P_x^{(k)}(0)=f^{(k)}(x)$. La borne de II.4 b), appliquée à $P_x$ considéré comme élément de $\mathcal P_n$, majore $|f^{(k)}(x)|$ par $\bigl(n!/(n-k)!\bigr)^2 N(P_x)$. Cette borne est uniforme en $x$, d’où

$$
\boxed{\|f^{(k)}\|\leq\left(\frac{n!}{(n-k)!}\right)^2\left(A+\frac{B}{n!}\right)}.
$$

### Q2

#### Solution

Soit $0<k<n$. Pour $\lambda>0$ et $\varphi(x)=f(\lambda x)$, on a $\|\varphi^{(j)}\|=\lambda^j\|f^{(j)}\|$ pour $0\leq j\leq n$. La borne de III.1 b), appliquée à $\varphi$ et divisée par $\lambda^k$, donne

$$
\|f^{(k)}\|\leq\left(\frac{n!}{(n-k)!}\right)^2\left(A\lambda^{-k}+\frac{B}{n!}\lambda^{n-k}\right).
$$

Si $A=0$, alors $f=0$. Si $B=0$, on fait tendre $\lambda$ vers $+\infty$ pour obtenir $\|f^{(k)}\|=0$. Si $A,B>0$, on choisit $\lambda=(n!A/B)^{1/n}$. Les deux termes de la parenthèse valent alors chacun $A^{1-k/n}(B/n!)^{k/n}$. Dans tous les cas,

$$
\boxed{\|f^{(k)}\|\leq 2\frac{(n!)^{2-k/n}}{[(n-k)!]^2}A^{1-k/n}B^{k/n}}.
$$

### Q3

#### Solution

Pour $f\in\mathcal T_{n_0}$ et $n\geq n_0$, on a $f\in\mathcal T_n$. On fixe $k\geq 1$ et on prend $n>k$. En reportant $\|f^{(n)}\|\leq n^n A$ dans III.2, il vient

$$
\|f^{(k)}\|\leq 2\frac{(n!)^{2-k/n}}{[(n-k)!]^2}n^k A.
$$

La borne directe de I.4 à indice $n$ est $n^k A$. Pour $A>0$, le quotient de la nouvelle borne par la borne directe est

$$
R_{n,k}=2\left(\frac{n!}{(n-k)!}\right)^2(n!)^{-k/n}.
$$

La moyenne des $k$ derniers termes de la suite croissante $(\ln j)_{j=1}^n$ est au moins sa moyenne globale. Ainsi $\ln(n!/(n-k)!)\geq (k/n)\ln(n!)$, ce qui donne $R_{n,k}\geq 2$.

On a

$$
\ln R_{n,k}=\ln 2+2\sum_{j=0}^{k-1}\ln(n-j)-\frac{k}{n}\ln(n!).
$$

À $k$ fixé, la somme vaut $k\ln n+O_k(1/n)$. La formule rappelée dans le sujet donne

$$
\frac{\ln(n!)}{n}=\ln n-1+O\left(\frac{\ln n}{n}\right).
$$

Il en résulte que $\ln R_{n,k}=k\ln n+k+\ln 2+O_k(\ln n/n)$, et donc

$$
\boxed{\ln R_{n,k}\underset{n\to\infty}{\sim} k\ln n}.
$$

Si l’on applique directement I.4 à l’ordre initial $n_0$, la borne plus fine est $n_0^k A$. Le quotient devient $R_{n,k}(n/n_0)^k$, dont le logarithme est équivalent à $2k\ln n$ pour $n_0$ et $k$ fixés.

## Bilan

La comparaison avec un sinus de fréquence $n$ fournit la constante optimale $n^k$ pour les polynômes trigonométriques. L’interpolation aux racines de $C$ permet de convertir une borne pondérée de $P'$ en une borne uniforme. Enfin, les polynômes de Taylor et un changement d’échelle bornent les dérivées intermédiaires d’une fonction sur $\mathbb R$ à partir des normes aux ordres $0$ et $n$.

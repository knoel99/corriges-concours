# Mines-Ponts PC — Maths 2 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Le problème étudie les fonctions harmoniques du plan, c'est-à-dire les fonctions de classe $C^2$ dont le laplacien $\Delta f=f_{xx}+f_{yy}$ est nul. Les deux premières parties établissent une formule de Fourier et la propriété de la moyenne sur les cercles. On en déduit la résolution d'un problème de Dirichlet sur un carré, puis un développement en série sur un disque. Le cas du plan entier conduit à une preuve du théorème de d'Alembert-Gauss.

## Partie I — Noyau de Dirichlet

### Q1
#### Solution

Pour $k\in\mathbb Z$ non nul, les valeurs de $e^{ikt}$ en $-\pi$ et en $\pi$ sont égales. Ainsi,
$$\int_{-\pi}^{\pi}e^{ikt}\,dt=\left[\frac{e^{ikt}}{ik}\right]_{-\pi}^{\pi}=0.$$
Pour $k=0$, l'intégrale vaut $2\pi$. En intégrant la somme finie qui définit $D_n$, on obtient donc
$$\boxed{\int_{-\pi}^{\pi}D_n(t)\,dt=2\pi.}$$

### Q2
#### Solution

Si $t\notin 2\pi\mathbb Z$, la raison $e^{it}$ est différente de $1$. La somme géométrique donne
$$D_n(t)=e^{-int}\frac{1-e^{i(2n+1)t}}{1-e^{it}}.$$
En utilisant $1-e^{ia}=-2i e^{ia/2}\sin(a/2)$ au numérateur et au dénominateur, les facteurs exponentiels se simplifient et il reste
$$\boxed{D_n(t)=\frac{\sin\bigl((n+\tfrac12)t\bigr)}{\sin(t/2)}.}$$

### Q3
#### Solution

Pour $\alpha>0$, une intégration par parties donne
$$I_\alpha=\left[-\frac{h(u)\cos(\alpha u)}{\alpha}\right]_{-\pi}^{\pi}
+\frac{1}{\alpha}\int_{-\pi}^{\pi}h'(u)\cos(\alpha u)\,du.$$
Par conséquent,
$$|I_\alpha|\leq \frac{|h(\pi)|+|h(-\pi)|+\int_{-\pi}^{\pi}|h'(u)|\,du}{\alpha}.$$
Le numérateur est fini et indépendant de $\alpha$, donc $\boxed{\lim_{\alpha\to+\infty}I_\alpha=0}$.

### Q4
#### Solution

Dans l'intégrale définissant $c_k(g)e^{ikt}$, le changement de variable $u=t-x$ donne
$$c_k(g)e^{ikt}=\frac{1}{2\pi}\int_{t-\pi}^{t+\pi}g(t-u)e^{iku}\,du.$$
L'intégrande est $2\pi$-périodique en $u$ puisque $g$ est $2\pi$-périodique et $k$ entier. On peut donc remplacer l'intervalle d'intégration par $[-\pi,\pi]$. En sommant de $-n$ à $n$, on obtient
$$\boxed{\sum_{k=-n}^{n}c_k(g)e^{ikt}=\frac{1}{2\pi}\int_{-\pi}^{\pi}g(t-u)D_n(u)\,du.}$$

### Q5
#### Solution

Notons $S_n(t)$ la somme de Q4. En utilisant Q1 pour retrancher $g(t)$, il vient
$$S_n(t)-g(t)=\frac{1}{2\pi}\int_{-\pi}^{\pi}\bigl(g(t-u)-g(t)\bigr)D_n(u)\,du.$$
Posons, sur $[-\pi,\pi]$,
$$h_t(u)=
\begin{cases}
\dfrac{g(t-u)-g(t)}{\sin(u/2)},&u\ne 0,\\
-2g'(t),&u=0.
\end{cases}$$
Ce prolongement est continu : en zéro, le numérateur vaut $-ug'(t)+o(u)$ et $\sin(u/2)\sim u/2$. La formule de Q2 donne alors
$$\boxed{S_n(t)-g(t)=\frac{1}{2\pi}\int_{-\pi}^{\pi}h_t(u)\sin\bigl((n+\tfrac12)u\bigr)\,du.}$$

### Q6
#### Solution

Soit $k\in\mathbb Z\setminus\{0\}$. Les fonctions $g$, $g'$ et $x\mapsto e^{-ikx}$ étant $2\pi$-périodiques, les termes aux bornes sont nuls dans les deux intégrations par parties suivantes :
$$\begin{aligned}
c_k(g)&=\frac{1}{2\pi ik}\int_{-\pi}^{\pi}g'(x)e^{-ikx}\,dx\\
&=\frac{1}{2\pi(ik)^2}\int_{-\pi}^{\pi}g''(x)e^{-ikx}\,dx.
\end{aligned}$$
Il en résulte $|c_k(g)|\leq \|g''\|_\infty/k^2$, la norme étant prise sur $[-\pi,\pi]$. En particulier, **$c_n(g)$ et $c_{-n}(g)$ sont tous deux en $O(n^{-2})$.**

### Q7
#### Solution

Pour $t$ fixé, $h_t$ est de classe $C^1$ par le résultat admis. Les questions 3 et 5, appliquées avec $\alpha=n+\tfrac12$, montrent que $S_n(t)$ tend vers $g(t)$. D'autre part, Q6 assure la convergence absolue des deux séries correspondant aux indices positifs et négatifs. On peut donc passer à la limite dans chacune des deux sommes :
$$\boxed{g(t)=\sum_{n=0}^{\infty}c_n(g)e^{int}+\sum_{n=1}^{\infty}c_{-n}(g)e^{-int}.}$$

## Partie II — Coordonnées polaires

### Q8
#### Solution

Posons $c=\cos t$, $s=\sin t$ et $\Phi(r,t)=(x_0+rc,y_0+rs)$. L'application $\Phi$ est de classe $C^\infty$ et, pour $|r|<\delta$, son image appartient à $B(m_0,\delta)$. Ainsi $g=f\circ\Phi$ est de classe $C^2$ sur $]-\delta,\delta[\times\mathbb R$.

Les dérivées de $f$ ci-dessous sont évaluées en $\Phi(r,t)$. Par la règle de la chaîne et l'égalité des dérivées croisées,
$$\begin{aligned}
g_r&=cf_x+sf_y,\\
g_{rr}&=c^2f_{xx}+2csf_{xy}+s^2f_{yy},\\
g_t&=r(-sf_x+cf_y),\\
g_{tt}&=-rg_r+r^2(s^2f_{xx}-2csf_{xy}+c^2f_{yy}).
\end{aligned}$$
Ainsi $r^2g_{rr}+rg_r+g_{tt}=r^2(\Delta f)(\Phi(r,t))$. Comme $f$ est harmonique,
$$\boxed{r^2g_{rr}+rg_r=-g_{tt}.}$$
Cette identité vaut aussi en $r=0$.

### Q9
#### Solution

L'intégrale définissant $J$ se prolonge aux rayons $r\in]-\delta,\delta[$. Sur tout rectangle $[-\rho,\rho]\times[-\pi,\pi]$ avec $0<\rho<\delta$, les fonctions $g$, $g_r$ et $g_{rr}$ sont continues et bornées. On peut donc dériver deux fois sous l'intégrale : $J$ est de classe $C^2$, en particulier sur $[0,\delta[$.

En intégrant Q8 et en utilisant la périodicité de $g_t$ en $t$, on obtient
$$\begin{aligned}
r^2J''(r)+rJ'(r)&=-[g_t(r,t)]_{t=-\pi}^{t=\pi}\\
&=0.
\end{aligned}$$
On divise par $r$ pour $r>0$, puis on prolonge par continuité en zéro :
$$\boxed{rJ''(r)+J'(r)=0\qquad(0\leq r<\delta).}$$

### Q10
#### Solution

D'après Q9, la dérivée de $r\mapsto rJ'(r)$ est nulle. Cette fonction est donc constante et sa valeur en zéro est nulle. Ainsi $J'(r)=0$ pour $0<r<\delta$. Par continuité en zéro,
$$\boxed{J(r)=J(0)=2\pi f(m_0)\qquad(0\leq r<\delta).}$$

## Partie III — Problème de Dirichlet

### Q11
#### Solution

Supposons que $M=f(m_0)$ soit un maximum global et que $B(m_0,\delta)\subset U$. Pour chaque $r\in]0,\delta[$, Q10 donne
$$\int_{-\pi}^{\pi}\bigl(M-f(x_0+r\cos t,y_0+r\sin t)\bigr)\,dt=0.$$
L'intégrande est réel, continu et positif ou nul. Il est donc identiquement nul. Ainsi $f$ vaut $M$ sur chaque cercle de centre $m_0$ et de rayon $r<\delta$, donc **sur toute la boule $B(m_0,\delta)$**. En cas de minimum, on applique le même raisonnement à $-f$.

### Q12
#### Solution

La fonction $f$ atteint son maximum $M$ sur le compact $K$. Si $M>0$, l'ensemble $E=\{p\in K:f(p)=M\}$ est un compact non vide inclus dans l'intérieur $U$, car $f$ est nulle au bord. Prenons dans $E$ un point d'abscisse minimale. Par Q11, une boule ouverte centrée en ce point et incluse dans $U$ est entièrement contenue dans $E$. Elle contient pourtant des points d'abscisse strictement inférieure : contradiction.

On a donc $f\leq 0$ sur $K$. En appliquant également ce résultat à $-f$, on obtient $f\geq 0$. Ainsi **$f$ est nulle sur $K$.**

### Q13
#### Solution

Cherchons $f_0(x,y)=\sin x\,\psi(y)$ avec $\psi(0)=1$ et $\psi(2\pi)=0$. Son laplacien est $\sin x\,(\psi''(y)-\psi(y))$. Il suffit donc de résoudre $\psi''=\psi$ avec ces valeurs aux bornes. La fonction $y\mapsto\sinh(2\pi-y)$ satisfait l'équation et s'annule en $2\pi$. En la normalisant en zéro, on trouve
$$\boxed{f_0(x,y)=\sin x\,\frac{\sinh(2\pi-y)}{\sinh(2\pi)}.}$$
Cette fonction est continue sur $K$ et harmonique sur son intérieur. Elle vaut $\sin x$ en $y=0$, s'annule en $y=2\pi$ et, par le facteur $\sin x$, s'annule sur les deux côtés verticaux.

Si $f$ est une autre solution, $f-f_0$ est continue sur $K$, harmonique à l'intérieur et nulle sur la frontière. Q12 entraîne $f=f_0$ : **la solution est unique, même sans imposer la forme produit.**

## Partie IV — Développement en série

### Q14
#### Solution

Posons $g(r,t)=f(r\cos t,r\sin t)$. Comme en Q9, on peut dériver deux fois l'intégrale de $g(r,t)e^{-int}$ par rapport à $r$, localement pour $|r|<R$. Ainsi $v_n$ est de classe $C^2$ jusqu'en zéro.

Multiplions Q8, avec $m_0=O$, par $e^{-int}/(2\pi)$ et intégrons en $t$. Deux intégrations par parties, sans terme aux bornes par périodicité de $g$, de $g_t$ et de l'exponentielle, donnent
$$\int_{-\pi}^{\pi}g_{tt}(r,t)e^{-int}\,dt=-n^2\int_{-\pi}^{\pi}g(r,t)e^{-int}\,dt.$$
On obtient bien, sans division par $r$,
$$\boxed{r^2v_n''(r)+rv_n'(r)-n^2v_n(r)=0\qquad(0\leq r<R).}$$

### Q15
#### Solution

Pour une solution $v$ sur $]0,R[$, posons $w(s)=v(e^s)$. La variable $s$ parcourt $]-\infty,\ln R[$ si $R<+\infty$, et $\mathbb R$ sinon. En notant $r=e^s$, on a
$$\begin{aligned}
w'(s)&=rv'(r),\\
w''(s)&=r^2v''(r)+rv'(r).
\end{aligned}$$
L'équation devient $w''-n^2w=0$. Si $n\ne0$, ses racines caractéristiques sont $\pm|n|$. Si $n=0$, $w$ est affine. Le changement de variable étant bijectif, les solutions sont exactement, avec $A,B\in\mathbb C$,
$$v(r)=
\begin{cases}
A r^{|n|}+B r^{-|n|},& n\ne0,\\
A+B\ln r,& n=0.
\end{cases}$$

### Q16
#### Solution

La continuité de $v_n$ en zéro exclut le terme en $r^{-|n|}$ pour $n\ne0$ et le terme en $\ln r$ pour $n=0$. Si $n\ne0$, la valeur en zéro est donc $0$ ; pour $n=0$, l'intégrale donne $v_0(0)=f(0,0)$. Ainsi il existe pour chaque $n\in\mathbb Z$ un coefficient $a_n\in\mathbb C$ tel que
$$\boxed{v_n(r)=a_n r^{|n|}\qquad(0\leq r<R),}$$
avec $r^0=1$ y compris en zéro, et $a_0=f(0,0)$.

### Q17
#### Solution

Pour $r$ fixé, la fonction $t\mapsto f(r\cos t,r\sin t)$ est $2\pi$-périodique et de classe $C^2$. Son coefficient de Fourier d'indice $n$ est $v_n(r)$. En lui appliquant Q7 puis en substituant Q16, on trouve, pour tout $r\in[0,R[$ et tout $t\in\mathbb R$,
$$\boxed{f(r\cos t,r\sin t)=\sum_{n=0}^{\infty}a_n(re^{it})^n+\sum_{n=1}^{\infty}a_{-n}(re^{-it})^n.}$$
Les deux séries convergent absolument pour chaque rayon considéré.

### Q18
#### Solution

Soit $M$ un majorant de $|f|$ sur le plan. La définition intégrale donne $|v_n(r)|\leq M$ pour tout $r\geq0$. Par Q16, pour $n\ne0$ et pour tout $r>0$,
$$|a_n|\leq \frac{M}{r^{|n|}}.$$
En faisant tendre $r$ vers $+\infty$, on obtient $a_n=0$. Seul $a_0$ subsiste dans Q17, donc **$f$ est constante sur $\mathbb R^2$.**

## Partie V — Théorème de D'Alembert-Gauss

### Q19
#### Solution

Notons $z=x+iy$. La fonction $f$ est polynomiale en $x,y$, donc de classe $C^\infty$. La dérivation de chaque monôme donne
$$\begin{aligned}
f_x(x,y)&=P'(z),\\
f_y(x,y)&=iP'(z),\\
f_{xx}(x,y)&=P''(z),\\
f_{yy}(x,y)&=-P''(z).
\end{aligned}$$
Les deux dernières dérivées se compensent : **$f$ est harmonique sur $\mathbb R^2$.**

### Q20
#### Solution

Sur $U$, la fonction $g=1/f$ est de classe $C^2$ puisque $f$ ne s'y annule pas. Pour $j=x$ ou $j=y$,
$$g_{jj}=\frac{2(f_j)^2}{f^3}-\frac{f_{jj}}{f^2}.$$
D'après Q19, $f_y=if_x$, donc $(f_x)^2+(f_y)^2=0$. Comme de plus $\Delta f=0$, la somme des deux dérivées secondes de $g$ est nulle. Ainsi **$1/f$ est harmonique sur $U$.**

### Q21
#### Solution

Écrivons $P(X)=\sum_{k=0}^d b_kX^k$, avec $d\geq1$ et $b_d\ne0$. Posons $S=\sum_{k=0}^{d-1}|b_k|$. Pour $|z|\geq1$, l'inégalité triangulaire donne
$$|P(z)|\geq |z|^{d-1}\bigl(|b_d||z|-S\bigr).$$
Il suffit donc de prendre
$$\boxed{A=\max\left(1,\frac{S+1}{|b_d|}\right).}$$
En effet, pour $|z|\geq A$, chacun des deux facteurs de la minoration est au moins égal à $1$.

### Q22
#### Solution

**Théorème de d'Alembert-Gauss : tout polynôme non constant à coefficients complexes possède une racine complexe.** Il en résulte que tout polynôme de degré $d\geq1$ est scindé sur $\mathbb C$ et possède exactement $d$ racines comptées avec multiplicité.

Supposons $P$ sans racine complexe. Par Q20, $(x,y)\mapsto 1/P(x+iy)$ est harmonique sur le plan entier. Son module est majoré par $1$ pour $|x+iy|\geq A$ d'après Q21. Sur le disque fermé de rayon $A$, cette fonction est continue, donc bornée par compacité. Elle est ainsi bornée sur tout le plan et Q18 la rend constante. Cette constante étant non nulle, $P$ est constant, contradiction.

On a donc une racine $z_1$. La division par $X-z_1$ et une récurrence sur le degré donnent la factorisation complète annoncée.

## Bilan

La moyenne sur un cercle est le coefficient angulaire d'indice zéro ; elle vaut la valeur au centre et assure l'unicité du problème de Dirichlet. Pour les autres indices, l'harmonicité impose une dépendance en $r^{|n|}$. Sur le plan entier, la bornitude élimine toutes ces puissances non constantes, résultat qui, appliqué à l'inverse d'un polynôme supposé sans racine, achève la preuve de d'Alembert-Gauss.

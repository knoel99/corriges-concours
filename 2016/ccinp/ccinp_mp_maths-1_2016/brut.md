# CCINP MP — Mathématiques 1 2016 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

Épreuve de 4 heures, calculatrice interdite. Deux exercices (équation différentielle et série entière ; famille sommable et loi conjointe) et un problème sur la fonction Digamma (fonction Gamma, formules de Gauss et de Weierstrass, série de la digamma, caractérisation, urne de Pólya). Les 26 questions sont traitées dans l'ordre du sujet.

*Remarque sur l'énoncé* : l'extraction du sujet donne $P(X=i,Y=j)=2^{-(i+j+3)}$ en II.2, ce qui ne somme pas à $1$ ; la loi conjointe cohérente (somme $1$, marginales géométriques, indépendance) est $P(X=i,Y=j)=2^{-(i+j+2)}$. On corrige cette coquille d'énoncé, comme invité par le N.B. du sujet.

---

# EXERCICE I — Équation différentielle et série entière

(E) : $x^2y''+(x^2-x)y'+2y=0$ sur $]-r,r[$, $r>0$.

### I.1

Cherchons $y(x)=\sum\limits_{n=0}^{+\infty}a_nx^n$ de rayon $>0$. En injectant :
$$x^2y''=\sum_{n\ge2}n(n-1)a_nx^n,\qquad -xy'=-\sum_{n\ge1}na_nx^n,\qquad x^2y'=\sum_{n\ge2}(n-1)a_{n-1}x^n.$$
Le coefficient de $x^0$ donne $2a_0=0$, donc $a_0=0$ ; celui de $x^1$ donne $(0-1+2)a_1=a_1=0$. Pour $n\ge2$ :
$$(n^2-2n+2)a_n+(n-1)a_{n-1}=0.$$
La récurrence part de $a_1=0$, donc $a_n=0$ pour tout $n$. **Il n'existe pas de solution non nulle développable en série entière** (la seule est la fonction nulle).

---

# EXERCICE II — Famille sommable et loi conjointe

### II.1

La famille $\left(2^{-(i+j)}\right)_{(i,j)\in\mathbb N^2}$ est positive et factorisée :
$$\sum_{(i,j)\in\mathbb N^2}2^{-(i+j)}=\Bigl(\sum_{i=0}^{+\infty}2^{-i}\Bigr)\Bigl(\sum_{j=0}^{+\infty}2^{-j}\Bigr)=2\times2=\boxed{4}.$$

### II.2.a

Avec la loi conjointe corrigée $P(X=i,Y=j)=2^{-(i+j+2)}$ : termes positifs et somme $\sum_{i,j}2^{-(i+j+2)}=2^{-2}\times4=1$. **C'est bien une loi de probabilité** sur $\mathbb N^2$.

### II.2.b

Loi marginale de $X$ : $P(X=i)=\sum\limits_{j=0}^{+\infty}2^{-(i+j+2)}=2^{-i-2}\times2=2^{-(i+1)}$. Par symétrie, $P(Y=j)=2^{-(j+1)}$ : **même loi** (géométrique de paramètre $\frac12$ sur $\mathbb N$).

### II.2.c

$P(X=i)P(Y=j)=2^{-(i+1)}2^{-(j+1)}=2^{-(i+j+2)}=P(X=i,Y=j)$ : **X et Y sont indépendantes.**

---

# PROBLÈME — Fonction Digamma

## Partie préliminaire

### III.1.a

$t\mapsto e^{-t}t^{x-1}$ est continue sur $]0,+\infty[$. En $0$, $e^{-t}t^{x-1}\sim t^{x-1}$ avec $x-1>-1$ : intégrable. En $+\infty$, $e^{-t}t^{x-1}=O(e^{-t/2})$ : intégrable.

### III.1.b

L'intégrande est strictement positive sur $]0,+\infty[$, donc $\Gamma(x)=\int_0^{+\infty}e^{-t}t^{x-1}dt>0$.

### III.1.c

Pour $x\in[a,b]\subset\,]0,+\infty[$, la dérivée partielle $\partial_x(e^{-t}t^{x-1})=e^{-t}t^{x-1}\ln t$ est dominée par $C_{a,b}\,e^{-t/2}$ (car $|t^{x-1}\ln t|\le C e^{-t/2}$... plus précisément $|\ln t|\,t^{b}$ est dominé par $e^{t/2}$ en $+\infty$ et par $t^{a/2}$ en $0$). Par dérivation sous le signe somme, $\Gamma$ est dérivable et :
$$\Gamma'(x)=\int_0^{+\infty}e^{-t}t^{x-1}\ln t\,dt.$$

### III.2.a

$u_n=\displaystyle\int_{n-1}^{n}\frac{dt}{t}-\frac1n=\ln\frac{n}{n-1}-\frac1n$. Avec $\ln(1+u)=u-\frac{u^2}2+O(u^3)$ en $u=\frac1{n-1}$ :
$$u_n=\frac{1}{2(n-1)^2}+O\left(\frac1{n^3}\right),$$
d'où $|u_n|=O(n^{-2})$ : **la série $\sum u_n$ converge absolument** (Riemann).

### III.2.b

$H_n-\ln n=1+\sum\limits_{k=2}^n\left(\frac1k-\ln\frac{k}{k-1}\right)=1-\sum\limits_{k=2}^n u_k$. Comme $\sum u_k$ converge, **$(H_n-\ln n)$ converge** ; sa limite est notée $\gamma$ (constante d'Euler).

## Expression de la fonction Digamma à l'aide d'une série

### III.3.a

$g(x)=\ln(1-x)+x$ vérifie $g(0)=0$ et $g'(x)=1-\frac1{1-x}=-\frac{x}{1-x}$, qui est du signe de $-x$ : $g$ est croissante sur $]-\infty,0]$, décroissante sur $[0,1[$, donc $g(x)\le g(0)=0$ pour $x<1$. D'où $\ln(1-x)\le-x$.

Pour $t\in\,]0,n]$, $f_n(t)=(1-\frac tn)^nt^{x-1}\ge0$ et $\ln(1-\frac tn)\le-\frac tn$ donne $(1-\frac tn)^n\le e^{-t}$, donc $0\le f_n(t)\le e^{-t}t^{x-1}$.

### III.3.b

Pour $t$ fixé, $(1-\frac tn)^n\to e^{-t}$, donc $f_n(t)\to t^{x-1}e^{-t}$ simplement sur $]0,+\infty[$. La domination $0\le f_n\le e^{-t}t^{x-1}$ (III.3.a, III.1.a) permet la **convergence dominée** :
$$\Gamma(x)=\lim_{n\to+\infty}\int_0^n\left(1-\frac tn\right)^nt^{x-1}\,dt.$$

### III.4.a

$I_n(x)=\int_0^1(1-u)^nu^{x-1}du$ existe car $u^{x-1}$ est intégrable en $0$ ($x>0$) et $(1-u)^n$ borné. Par intégration par parties ($v'=u^{x-1}$, $v=\frac{u^x}{x}$) :
$$I_n(x)=\left[(1-u)^n\frac{u^x}{x}\right]_0^1+\frac nx\int_0^1(1-u)^{n-1}u^x\,du=\frac nx\,I_{n-1}(x+1).$$

### III.4.b

Par récurrence avec $I_0(x)=\frac1x$ : $I_n(x)=\dfrac{n!}{x(x+1)\cdots(x+n)}=\dfrac{n!}{\prod\limits_{k=0}^n(x+k)}$.

### III.4.c

Par le changement $u=t/n$ dans $I_n(x)$ : $I_n(x)=n^{-x}\int_0^n(1-\frac tn)^nt^{x-1}dt$. Donc $\int_0^n(1-\frac tn)^nt^{x-1}dt=n^xI_n(x)=\dfrac{n!\,n^x}{\prod\limits_{k=0}^n(x+k)}$, et par III.3.b :
$$\boxed{\Gamma(x)=\lim_{n\to+\infty}\frac{n!\,n^x}{\prod\limits_{k=0}^n(x+k)}}\quad\text{(formule de Gauss)}.$$

### III.5

$x\prod\limits_{k=1}^n\left(1+\frac xk\right)=\frac{\prod\limits_{k=0}^n(x+k)}{n!}$, donc d'après III.4.c :
$$\frac1{\Gamma(x)}=\lim_{n\to+\infty}\frac{x\,e^{-x\ln n}}{x}\prod_{k=1}^n\left(1+\frac xk\right)=x\lim_{n\to+\infty}n^{-x}\prod_{k=1}^n\left(1+\frac xk\right).$$
Or $\ln n=H_n-\gamma+o(1)$ (III.2.b), donc $n^{-x}=e^{-xH_n}e^{\gamma x}(1+o(1))$ et $e^{-xH_n}=\prod\limits_{k=1}^n e^{-x/k}$. D'où :
$$\boxed{\frac1{\Gamma(x)}=x\,e^{\gamma x}\lim_{n\to+\infty}\prod_{k=1}^n\left(1+\frac xk\right)e^{-x/k}}\quad\text{(formule de Weierstrass)}.$$

### III.6.a

Par III.5, $\frac1{\Gamma(x)}=x e^{\gamma x}\prod\limits_{k=1}^{+\infty}\left(1+\frac xk\right)e^{-x/k}$ (produit convergent). En passant au logarithme (valide car le produit est non nul) : la série $\sum\limits_{k\ge1}\left[\ln\left(1+\frac xk\right)-\frac xk\right]$ converge simplement sur $]0,+\infty[$ (terme $\sim-\frac{x^2}{2k^2}$).

### III.6.b

$g(x)=\sum\limits_{k=1}^{+\infty}\left[\ln\left(1+\frac xk\right)-\frac xk\right]$. Les dérivées partielles $\frac1{k+x}-\frac1k$ vérifient $\left|\frac1{k+x}-\frac1k\right|=\frac{x}{k(k+x)}\le\frac{b}{k^2}$ sur tout $[a,b]\subset\,]0,+\infty[$. Par le théorème de dérivation terme à terme, $g$ est $C^1$ et :
$$g'(x)=\sum_{k=1}^{+\infty}\left(\frac1{k+x}-\frac1k\right).$$

### III.6.c

De III.5 : $\ln\Gamma(x)=-\ln x-\gamma x-g(x)$. En dérivant et avec $\psi=\Gamma'/\Gamma=(\ln\Gamma)'$ :
$$\psi(x)=-\frac1x-\gamma-g'(x)=\boxed{-\frac1x-\gamma+\sum_{k=1}^{+\infty}\left(\frac1k-\frac1{k+x}\right)}.$$

### III.7.a

$\psi(1)=-1-\gamma+\sum\limits_{k\ge1}\left(\frac1k-\frac1{k+1}\right)=-1-\gamma+1=-\gamma$. Or $\psi(1)=\frac{\Gamma'(1)}{\Gamma(1)}=\Gamma'(1)=\int_0^{+\infty}e^{-t}\ln t\,dt$ (III.1.c). Donc $\boxed{\int_0^{+\infty}e^{-t}\ln t\,dt=-\gamma}$.

### III.7.b

Par III.6.c, $\psi(x+1)-\psi(x)=\frac1x-\frac1{x+1}+\sum\limits_{k\ge1}\left(\frac1{k+x}-\frac1{k+x+1}\right)=\frac1x$ (série télescopique). Donc $\psi(x+1)=\psi(x)+\frac1x$, et pour $n\ge2$ : $\psi(n)=\psi(1)+\sum\limits_{k=1}^{n-1}\frac1k=\boxed{-\gamma+\sum\limits_{k=1}^{n-1}\frac1k}$.

### III.7.c

$j_k(y)=\frac1{k+y+1}-\frac1{k+y+x}$. Pour $y>0$ : $|j_k(y)|=\frac{|x-1|}{(k+y+1)(k+y+x)}\le\frac{|x-1|}{k(k+1)}$. Comme $\sum\frac1{k(k+1)}$ converge, **convergence normale (donc uniforme) sur $]0,+\infty[$**.

$\psi(x+n)-\psi(1+n)=\sum\limits_{k=0}^{n-1}\frac1{x+k}-\sum\limits_{k=1}^n\frac1k+\psi(x)-\psi(1)$, et quand $n\to+\infty$ la différence des sommes tend vers $\frac1x+\sum\limits_{k\ge1}\left(\frac1{x+k}-\frac1k\right)$. Avec III.6.c et $\psi(1)=-\gamma$, on trouve $\boxed{\lim\limits_{n\to+\infty}(\psi(x+n)-\psi(1+n))=0}$.

### III.8

Soit $f$ vérifiant les trois conditions. Posons $h=f-\psi$. Alors $h(x+1)=h(x)$, $h(1)=f(1)-\psi(1)=0$, et $\lim_n(h(x+n)-h(1+n))=0$. Par périodicité, $h(1+n)=h(1)=0$ et $h(x+n)=h(x)$, donc la troisième condition donne $h(x)=0$. **L'ensemble cherché est le singleton $\{\psi\}$.**

## Autour de la fonction Digamma — Urne de Pólya

### III.9.a

$X$ est uniforme sur $\{1,\dots,n\}$ : $P(X=k)=\frac1n$, et $E(X)=\frac{n+1}{2}$.

### III.9.b

Après un tirage de $j$, l'urne contient $n+j$ boules, dont $j+1$ portent le numéro $j$. Donc $P(Y=k\,|\,X=j)=\frac{j+1}{n+j}$ si $k=j$, et $\frac1{n+j}$ sinon. Ainsi :
$$P(Y=k)=\frac1n\left(\frac{k+1}{n+k}+\sum_{j\neq k}\frac1{n+j}\right)=\frac1n\left(\frac{k}{n+k}+\sum_{j=1}^n\frac1{n+j}\right).$$
Comme $\sum\limits_{j=1}^n\frac1{n+j}=H_{2n}-H_n=\psi(2n+1)-\psi(n+1)$ (III.7.b) :
$$\boxed{P(Y=k)=\frac1n\left(\psi(2n+1)-\psi(n+1)+\frac{k}{n+k}\right)}.$$

### III.9.c

Avec l'indication $\sum\limits_{k=1}^n\frac{k^2}{n+k}=\frac n2+n^2\bigl(\psi(2n+1)-\psi(n+1)\bigr)$ et $\sum k=\frac{n(n+1)}2$ :
$$E(Y)=\sum_{k=1}^nkP(Y=k)=\frac1n\left(\frac n2+n^2S+S\cdot\frac{n(n+1)}2\right)=\frac12+\frac{3n+1}{2}S,$$
où $S=\psi(2n+1)-\psi(n+1)$. Donc $\boxed{E(Y)=\dfrac12+\dfrac{3n+1}{2}\bigl(\psi(2n+1)-\psi(n+1)\bigr)}$.

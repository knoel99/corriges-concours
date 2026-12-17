# X M prime — Deuxième composition de mathématiques 1991 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Ce problème de quatre heures étudie la série entière de terme général $x^n/\sqrt n$ au voisinage de son cercle de convergence. La partie I compare sommes et intégrales de fonctions décroissantes. La partie II en déduit le comportement de la somme en $1$ par valeurs réelles inférieures. La partie III construit une représentation intégrale valable hors du disque et l'étudie sur l'axe réel négatif. La partie IV traite la convergence sur le cercle puis le comportement de la partie réelle au voisinage de $1$.

## Partie I

### Q1

#### Solution

**a)** Pour $h>0$ et $n\geq 1$, la décroissance de $\phi$ donne

$$
h\phi(nh)\leq\int_{(n-1)h}^{nh}\phi(t)\,dt.
$$

Les sommes partielles de la série à termes positifs sont majorées par l'intégrale sur $]0,+\infty[$. **La série converge pour tout $h>0$.**

**b)** Sur l'intervalle suivant, la même décroissance donne

$$
\int_{nh}^{(n+1)h}\phi(t)\,dt\leq h\phi(nh).
$$

En sommant les deux inégalités, on encadre l'écart

$$
\left|\int_0^{+\infty}\phi(t)\,dt-\sum_{n=1}^{+\infty}h\phi(nh)\right|\leq\int_0^h\phi(t)\,dt.
$$

Le dernier terme tend vers zéro par convergence de l'intégrale en $0$. Ainsi

$$
\boxed{\lim_{h\downarrow 0}\sum_{n=1}^{+\infty}h\phi(nh)=\int_0^{+\infty}\phi(t)\,dt}.
$$

### Q2

#### Solution

Pour $m=E(x)$, $s(x)$ est la somme des $\phi(k)$ pour $1\leq k\leq m$, avec la convention de la somme vide. Les défauts $c_k$ et la fonction $\psi$ sont donnés par

$$
c_k=\int_{k-1}^k\phi(t)\,dt-\phi(k).
$$

$$
\psi(x)=s(x)-\int_0^x\phi(t)\,dt+C.
$$

**a)** Le terme $c_1$ est fini par hypothèse. La décroissance montre que chaque $c_k$ est positif ou nul et que, pour $k\geq 2$,

$$
c_k\leq\phi(k-1)-\phi(k).
$$

La somme des majorants de $c_2$ à $c_N$ vaut $\phi(1)-\phi(N)$, donc elle est majorée par $\phi(1)$. **La série des $c_k$ converge et $C$ existe.**

**b)** Pour $x>0$, soit $m=E(x)$. Sur les $m$ premiers intervalles unités, la définition de $c_k$ donne

$$
s(x)-\int_0^m\phi(t)\,dt=-\sum_{k=1}^m c_k.
$$

Cette identité couvre $0<x<1$ par la convention de la somme vide. En isolant $c_{m+1}$ dans la queue de la série, il vient

$$
\psi(x)=\int_x^{m+1}\phi(t)\,dt-\phi(m+1)+\sum_{k=m+2}^{+\infty}c_k.
$$

Par le télescopage de a), la dernière somme est comprise entre $0$ et $\phi(m+1)$. Comme l'intégrale est positive ou nulle, on a $\psi(x)\geq-\phi(m+1)$. On obtient aussi

$$
\psi(x)\leq\int_x^{m+1}\phi(t)\,dt.
$$

Comme $m+1-x\leq1$, la décroissance majore l'intégrale et $\phi(m+1)$ par $\phi(x)$. Comme $\phi$ est strictement positive, le quotient $\theta(x)=\psi(x)/\phi(x)$ est bien défini et vérifie

$$
\boxed{|\theta(x)|\leq1}.
$$

## Partie II

### Q3

#### Solution

Dans cette partie, les sommes partielles des coefficients sont notées $A_N=\sum_{k=1}^N k^{-1/2}$. La série étudiée est

$$
f(x)=\sum_{n=1}^{+\infty}\frac{x^n}{\sqrt n}.
$$

Pour $x\ne0$, le quotient de deux termes consécutifs en module est $|x|\sqrt{n/(n+1)}$. Sa limite vaut $|x|$, donc **le rayon de convergence vaut $1$**.

Pour $0<x<1$, $f(x)$ est minorée par sa somme partielle d'ordre $N$. Lorsque $x\uparrow1$, cette somme tend vers $A_N$. La série des $n^{-1/2}$ diverge par comparaison avec la série harmonique. On peut donc choisir $N$ tel que $A_N$ dépasse toute borne prescrite, puis prendre $x$ assez proche de $1$. Il en résulte

$$
\boxed{\lim_{x\uparrow1}f(x)=+\infty}.
$$

### Q4

#### Solution

Pour $0<x<1$, posons $h=-\ln x$ et appliquons Q1 à $\phi(t)=e^{-t}/\sqrt t$. Cette fonction est positive et décroissante. Le changement de variable $t=u^2$ et la formule de Gauss donnée établissent l'intégrabilité et donnent

$$
\int_0^{+\infty}\phi(t)\,dt=\sqrt\pi.
$$

Puisque $e^{-nh}=x^n$, on a

$$
\sqrt h\,f(x)=\sum_{n=1}^{+\infty}h\phi(nh).
$$

Le membre de droite tend vers $\sqrt\pi$ par Q1b. Comme $-\ln x\sim1-x$ lorsque $x\uparrow1$, on conclut

$$
\boxed{f(x)\sim\frac{\sqrt\pi}{\sqrt{1-x}}}.
$$

### Q5

#### Solution

Sur $[0,1[$, $s$ est nulle. Sur chaque $[n,n+1[$ pour $n\geq1$, elle vaut $A_n$. Pour $h=-\ln x$ avec $0<x<1$, on obtient donc

$$
h\int_0^{N+1}s(y)e^{-hy}\,dy=\sum_{n=1}^N A_n(x^n-x^{n+1}).
$$

Par décalage d'indice et avec $A_0=0$,

$$
\sum_{n=1}^N A_n(x^n-x^{n+1})=\sum_{n=1}^N\frac{x^n}{\sqrt n}-A_Nx^{N+1}.
$$

Comme $0\leq s(y)\leq y$, l'intégrale converge. De plus, $A_N\leq N$, donc $A_Nx^{N+1}$ tend vers zéro. Le passage à la limite donne

$$
\boxed{f(x)=h\int_0^{+\infty}s(y)e^{-hy}\,dy}.
$$

### Q6

#### Solution

**a)** On applique Q2 à $\phi(y)=y^{-1/2}$. Notons $C_0$ la constante $C$ obtenue dans ce cas. L'identité $\int_0^y\phi(t)\,dt=2\sqrt y$ donne

$$
s(y)=2\sqrt y-C_0+\psi(y).
$$

D'après Q2b, $|\psi(y)|\leq y^{-1/2}$ pour $y>0$. Par intégration par parties, le terme en $2\sqrt y$ dans Q5 vérifie

$$
h\int_0^{+\infty}2\sqrt y\,e^{-hy}\,dy=\int_0^{+\infty}y^{-1/2}e^{-hy}\,dy.
$$

Le terme de bord s'annule aux deux extrémités. L'intégrale de droite vaut $\sqrt{\pi/h}$ par le changement de variable $u=\sqrt{hy}$. Le terme constant de $s$ contribue pour $-C_0$ et le reste vérifie

$$
\left|h\int_0^{+\infty}\psi(y)e^{-hy}\,dy\right|\leq\sqrt{\pi h}.
$$

Ainsi $f(x)-\sqrt{\pi/h}$ tend vers $-C_0$. Le développement du logarithme donne $h=(1-x)(1+O(1-x))$. En appliquant le développement de $(1+v)^{-1/2}$ en $v=0$, on obtient

$$
h^{-1/2}-(1-x)^{-1/2}=O(\sqrt{1-x}).
$$

On note $L$ la limite demandée. Par conséquent,

$$
\boxed{\lim_{x\uparrow1}\left(f(x)-\frac{\sqrt\pi}{\sqrt{1-x}}\right)=-C_0}.
$$

**b)** La série définissant $f(-1)$ converge par le critère des séries alternées. Dans sa somme partielle d'ordre $2N$, on rassemble les termes d'indice pair en écrivant

$$
\sum_{n=1}^{2N}\frac{(-1)^n}{\sqrt n}=\sqrt2\,A_N-A_{2N}.
$$

D'après a), en prenant $y=N$ dans l'expression de $s(y)$, on a

$$
A_N=2\sqrt N-C_0+O(N^{-1/2}).
$$

Les termes en $\sqrt N$ se compensent. La limite de la somme partielle paire vaut $(1-\sqrt2)C_0$, donc

$$
\boxed{L=(1+\sqrt2)f(-1)}.
$$

## Partie III

### Q7

#### Solution

Les valeurs prises par $e^{u^2}$ pour $u\geq0$ forment $[1,+\infty[$. Pour $x$ hors de cette demi-droite, l'intégrande est continu sur tout segment de $[0,+\infty[$. Pour $u$ assez grand, $e^{u^2}\geq 2|x|$, d'où

$$
\left|\frac{1}{e^{u^2}-x}\right|\leq2e^{-u^2}.
$$

L'intégrale converge alors absolument. Pour $x=1$, l'intégrande est équivalent à $u^{-2}$ au voisinage de $0$. Pour $x>1$, il y a un pôle en $a=\sqrt{\ln x}$, et au voisinage de $a$,

$$
\frac{1}{e^{u^2}-x}\sim\frac{1}{2ax(u-a)}.
$$

L'intégrale diverge de part et d'autre de ce point par comparaison avec l'intégrale de $1/|u-a|$ en module, le signe étant constant de chaque côté. **Le domaine de convergence est $\mathbb C\setminus[1,+\infty[$.** Sur ce domaine, l'énoncé pose

$$
g(x)=\frac{2x}{\sqrt\pi}\int_0^{+\infty}\frac{du}{e^{u^2}-x}.
$$

### Q8

#### Solution

Pour $|x|<1$, posons $q=xe^{-u^2}$. Alors

$$
\frac{x}{e^{u^2}-x}=\sum_{n=1}^Nq^n+\frac{q^{N+1}}{1-q}.
$$

Le module du reste est majoré par $|x|^{N+1}e^{-(N+1)u^2}/(1-|x|)$. Son intégrale tend vers zéro par la formule de Gauss. Pour chaque $n\geq1$, le changement de variable $v=\sqrt n\,u$ donne

$$
\int_0^{+\infty}q^n\,du=\frac{\sqrt\pi\,x^n}{2\sqrt n}.
$$

En intégrant la somme finie et en passant à la limite, avec le facteur $2/\sqrt\pi$ de la définition de $g$, on obtient **$g(x)=f(x)$ sur le disque ouvert unité.**

### Q9

#### Solution

Pour $x=-e^{t^2}$ avec $t>0$, posons $\phi_t(u)=1/(1+e^{u^2-t^2})$ et $I_t=\int_0^{+\infty}\phi_t(u)\,du$. La définition de $g$ donne

$$
g(-e^{t^2})=-\frac{2}{\sqrt\pi} I_t.
$$

Pour $0\leq u\leq t$, la quantité $1-\phi_t(u)$ est au plus $e^{u^2-t^2}$, donc au plus $e^{-t(t-u)}$. Ainsi

$$
\int_0^t(1-\phi_t(u))\,du\leq\frac1t.
$$

Pour $u\geq t$, $\phi_t(u)$ est au plus $e^{t^2-u^2}$, donc au plus $e^{-2t(u-t)}$. Il vient

$$
\int_t^{+\infty}\phi_t(u)\,du\leq\frac1{2t}.
$$

La différence $I_t-t$ est la seconde intégrale moins la première. Elle tend donc vers zéro. Puisque $t=\sqrt{\ln |x|}$, on obtient

$$
\boxed{\lim_{x\to-\infty}\left(g(x)+\frac2{\sqrt\pi}\sqrt{\ln|x|}\right)=0}.
$$

## Partie IV

### Q10

#### Solution

Pour $0<\theta<2\pi$, la formule de la somme géométrique donne, pour $1\leq m\leq k$,

$$
\left|\sum_{n=m}^k e^{in\theta}\right|\leq\frac2{|1-e^{i\theta}|}.
$$

Posons $B_k=\sum_{n=m}^ke^{in\theta}$. Par sommation par parties,

$$
\sum_{n=m}^N\frac{e^{in\theta}}{\sqrt n}=\frac{B_N}{\sqrt N}+\sum_{k=m}^{N-1}B_k\left(\frac1{\sqrt k}-\frac1{\sqrt{k+1}}\right).
$$

Les poids sont positifs et leur somme, avec le poids $1/\sqrt N$, vaut $1/\sqrt m$. Le bloc est donc majoré en module par $2/(\sqrt m\,|1-e^{i\theta}|)$. Par le critère de Cauchy, la série converge. **Ses parties réelle et imaginaire donnent $C(\theta)$ et $S(\theta)$ pour $0<\theta<2\pi$.**

En $\theta=0$ et $\theta=2\pi$, la série des sinus est identiquement nulle, ce qui donne $S(0)=S(2\pi)=0$. L'écriture $\operatorname{Im} f(e^{i\theta})$ s'applique seulement sur l'intervalle ouvert, puisque la série qui définit $f(1)$ diverge.

### Q11

#### Solution

**a)** Pour $n+1\leq k\leq2n$, l'angle $k\pi/(4n)$ appartient à $[\pi/4,\pi/2]$. Son sinus est au moins $1/\sqrt 2$ et $1/\sqrt k$ est au moins $1/\sqrt{2n}$. En sommant les $n$ termes, on obtient

$$
\sum_{k=n+1}^{2n}\frac{\sin(k\pi/(4n))}{\sqrt k}\geq\frac{\sqrt n}{2}.
$$

**La constante $K=1/2$ convient.**

**b)** Pour $\theta_n=\pi/(4n)$, le bloc d'indices $n+1$ à $2n$ évalué en $\theta_n$ est celui de a). Son module est au moins $\sqrt n/2$. Le critère de Cauchy uniforme échoue. **La série des sinus ne converge pas uniformément sur $[0,2\pi]$.**

### Q12

#### Solution

Fixons $0<\theta<2\pi$ et posons $x=e^{i\theta}$. Le minimum $d_\theta$ de $|1-rx|$ pour $r\in[0,1]$ est strictement positif par continuité, car $rx$ ne vaut jamais $1$. On utilise l'identité géométrique de Q8 avec $q=xe^{-u^2}$. L'intégrale du reste en module vérifie

$$
\int_0^{+\infty}\left|\frac{q^{N+1}}{1-q}\right|du\leq\frac{\sqrt\pi}{2d_\theta\sqrt{N+1}}.
$$

En intégrant chaque puissance comme en Q8 et en utilisant Q10, on obtient **$g(e^{i\theta})=f(e^{i\theta})$.** En multipliant $x/(e^{u^2}-x)$ par le conjugué du dénominateur en haut et en bas, sa partie réelle vaut

$$
W_\theta(u)=\frac{e^{u^2}\cos\theta-1}{e^{2u^2}-2e^{u^2}\cos\theta+1}.
$$

En prenant la partie réelle de l'intégrale, on obtient

$$
\boxed{C(\theta)=\frac{2}{\sqrt\pi}\int_0^{+\infty}W_\theta(u)\,du}.
$$

### Q13

#### Solution

Pour $0<\theta<\pi/2$, posons $c=\cos\theta$, $s=\sin\theta$ et $v=e^{u^2}$. Le dénominateur $D=v^2-2cv+1$ est strictement positif. Le numérateur $cv-1$ s'annule une seule fois pour $u\geq0$, en

$$
\boxed{a=\sqrt{\ln(1/c)}}.
$$

La fonction est négative avant $a$ et positive après $a$. En dérivant par rapport à $u$, on obtient

$$
W_\theta'(u)=\frac{2uv(-cv^2+2v-c)}{D^2}.
$$

Le trinôme en $v$ a pour racines $(1-s)/c$ et $(1+s)/c$. La première vaut $c/(1+s)$ et est strictement inférieure à $1$. La seconde est supérieure à $1/c$. **La dérivée s'annule en $0$ et en $b$**, où

$$
\boxed{b=\sqrt{\ln((1+s)/c)}}.
$$

La dérivée est positive sur $]0,b[$ et négative sur $]b,+\infty[$. À l'origine et à l'infini, on trouve

$$
\boxed{W_\theta(0)=-\frac12}.
$$

$$
\boxed{\lim_{u\to+\infty}W_\theta(u)=0}.
$$

La convergence se fait par valeurs positives, car $W_\theta(u)\sim c/v$ à l'infini. Au sommet, la substitution de $v=(1+s)/c$ donne $W_\theta(b)=(1-s)/(2s)$. L'esquisse, sans échelle, indique le passage par $a$, le maximum en $b$ et l'asymptote horizontale.

~~~text
   Wθ
   ↑                           ● b
   │                        ╱     ╲
   │                      ╱          ╲____
   │                    ╱                  ‾‾‾→ 0⁺
 0 ┼──────────────────● a─────────────────────────→ u
   │              ╱
   │          _╱
−½ ●──────‾
~~~

### Q14

#### Solution

Avec les notations de Q13, on a

$$
W_\theta(u)+\frac12=\frac{v^2-1}{2D}.
$$

Cette quantité est positive ou nulle. Fixons $0<\delta<1$. Comme $a=\sqrt{\ln(1/\cos\theta)}$ tend vers $0$, pour $\theta$ assez petit, $W_\theta$ est positive pour $u\geq\delta$. On en déduit

$$
\int_0^{+\infty}W_\theta(u)\,du\geq-\frac{\delta}{2}+\int_\delta^1 W_\theta(u)\,du.
$$

Sur $[\delta,1]$, $W_\theta(u)$ tend uniformément vers $1/(e^{u^2}-1)$. En effet, le quotient de Q12 est continu en $(u,\theta)$ sur ce segment jusqu'à $\theta=0$, son dénominateur restant minoré par $(e^{\delta^2}-1)^2$. Par conséquent,

$$
\liminf_{\theta\downarrow0}\int_0^{+\infty}W_\theta(u)\,du\geq-\frac{\delta}{2}+\int_\delta^1\frac{du}{e^{u^2}-1}.
$$

Lorsque $\delta\downarrow0$, le membre de droite croît vers $+\infty$ puisque l'intégrande est équivalent à $u^{-2}$ en $0$. D'après Q12,

$$
\boxed{\lim_{\theta\downarrow0}C(\theta)=+\infty}.
$$

## Bilan

La série entière diverge en $1$. On a précisé sa singularité radiale par le terme dominant $\sqrt\pi/\sqrt{1-x}$ et le terme constant $(1+\sqrt2)f(-1)$. La représentation intégrale coïncide avec la série dans le disque et sur le cercle privé de $1$. En chacun de ces points du cercle, la convergence est conditionnelle, et la partie réelle tend vers $+\infty$ lorsque l'angle tend vers $0$ par valeurs positives.

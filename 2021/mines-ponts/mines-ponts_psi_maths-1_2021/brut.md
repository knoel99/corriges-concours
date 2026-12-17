# Mines-Ponts PSI — Maths 1 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/92a57b520bb95b4fe7755a1806cc23187dcee42d#diff-5d84ff6b833fec8dfcc6d1ca3fadc8dd4be291cc174c6d8cf636e952c72ad93b) |

## Présentation du sujet

Le problème « Variables aléatoires entières symétriques à forte dispersion » comporte 22 questions, à traiter en 3 heures sans calculatrice. La condition de dispersion exclut l’existence d’une espérance finie. Deux séries trigonométriques permettent néanmoins de déterminer le comportement en zéro de la fonction caractéristique, puis la limite simple des fonctions caractéristiques des moyennes empiriques $M_n$.

## Questions de cours

### Q1
#### Solution

Notons $D=X(\Omega)$ et $p_x=\mathbb P(X=x)$. La variable $X$ est **d’espérance finie** lorsque la famille $(xp_x)_{x\in D}$ est absolument sommable, c’est-à-dire lorsque
$$\sum_{x\in D}|x|p_x<+\infty.$$
Son espérance est alors $\mathbb E(X)=\sum_{x\in D}xp_x$.

En regroupant les termes positifs ou nuls suivant la valeur de $|x|$, on obtient
$$\sum_{y\in |X|(\Omega)}y\,\mathbb P(|X|=y)=\sum_{x\in D}|x|p_x.$$
Ainsi, **$X$ est d’espérance finie si et seulement si $|X|$ est d’espérance finie**.

### Q2
#### Solution

Si $\mathbb P(|X|\le M)=1$, chaque valeur $x$ telle que $|x|>M$ a une probabilité nulle. Les autres termes vérifient $|x|p_x\le Mp_x$. Comme la somme des $p_x$ vaut $1$, il vient
$$\sum_{x\in D}|x|p_x\le M.$$
**La variable $X$ est donc d’espérance finie.**

## Généralités sur les variables aléatoires

### Q3
#### Solution

Posons $N=|X|$, à valeurs dans $\mathbb N$, et $p_m=\mathbb P(N=m)$. Pour tout entier $K\ge1$, dans la somme des $K$ premières probabilités de queue, la masse $p_m$ est comptée $\min(m,K)$ fois. Comme la somme sur $k$ est finie,
$$
\sum_{k=1}^{K}\mathbb P(N\ge k)=\sum_{m=0}^{\infty}\min(m,K)\,p_m.
$$
La condition $(D_\alpha)$ donne $\mathbb P(N\ge k)\sim\alpha/k$. Comme $\alpha>0$, la somme de gauche tend vers $+\infty$ quand $K\to\infty$. Si la série $\sum_{m\ge0}mp_m$ convergait, sa somme majorerait le membre de droite pour tout $K$, puisque $\min(m,K)\le m$. Elle diverge donc. Enfin, $m^2\ge m$ pour tout entier naturel $m$, donc la série $\sum_{m\ge0}m^2p_m$ diverge aussi.

**Ni $X$ ni $X^2$ ne sont d’espérance finie.**

### Q4
#### Solution

Comme $X$ et $-X$ ont même loi, $f(X)$ et $f(-X)$ ont même loi. Or $f(-X)=-f(X)$ par imparité : **$f(X)$ est symétrique**. Si $f(X)$ est d’espérance finie, l’égalité en loi donne $\mathbb E(f(X))=\mathbb E(-f(X))$. Par linéarité,
$$\boxed{\mathbb E(f(X))=0.}$$

### Q5
#### Solution

Pour tous réels $x,y$, l’indépendance et les symétries marginales donnent
$$
\begin{aligned}
\mathbb P(-X=x,-Y=y)
&=\mathbb P(X=-x)\mathbb P(Y=-y)\\
&=\mathbb P(X=x)\mathbb P(Y=y)\\
&=\mathbb P(X=x,Y=y).
\end{aligned}
$$
Les deux couples discrets ont donc même loi. L’application $(x,y)\mapsto x+y$ montre que $-(X+Y)$ et $X+Y$ ont même loi : **$X+Y$ est symétrique**.

## Deux sommes de séries

### Q6
#### Solution

Pour $0\le u<1$, on a $|uz|\le u<1$ ; pour $u=1$, on a $z\ne1$. Le dénominateur $1-uz$ ne s’annule donc pas sur $[0,1]$. L’intégrande, fonction rationnelle de $u$ sans pôle sur ce segment, y est de classe $C^\infty$. Sa primitive $L$ y est bien définie, de classe $C^\infty$, et $L'(t)=z/(1-tz)$. Par dérivations successives,
$$\boxed{L^{(n)}(t)=(n-1)!\,\frac{z^n}{(1-tz)^n}\qquad(n\ge1).}$$

### Q7
#### Solution

Comme $|z|\le1$ et $z\ne1$, on a $\operatorname{Re}z<1$. Pour $0<t\le1$, le module de $1-tz$ est au moins égal à sa partie réelle $1-t\operatorname{Re}z$, laquelle est strictement supérieure à $1-t$. Ainsi
$$\boxed{1-t<|1-tz|.}$$

### Q8
#### Solution

Posons $\rho(t)=(1-t)/|1-tz|$. On a $\rho(0)=1$ et $0\le\rho(t)<1$ pour $0<t\le1$, d’après Q7. Les fonctions continues $\rho^n$ convergent simplement vers la fonction qui vaut $1$ en $0$ et $0$ ailleurs, continue par morceaux et d’intégrale nulle. Comme $0\le\rho^n\le1$, le théorème de convergence dominée donne
$$\boxed{\lim_{n\to\infty}\int_0^1\left|\frac{1-t}{1-tz}\right|^n\,dt=0.}$$
La continuité et la non-annulation de $t\mapsto 1-tz$ sur le segment donnent $m_z=\min_{[0,1]}|1-tz|>0$. Comme $|z|\le1$,
$$\left|\int_0^1\frac{z^{n+1}(1-t)^n}{(1-tz)^{n+1}}\,dt\right|\le\frac{1}{m_z}\int_0^1\rho(t)^n\,dt.$$
**La seconde intégrale tend donc aussi vers zéro.**

### Q9
#### Solution

Appliquons à $L$ la formule de Taylor en $0$ à l’ordre $n$, avec reste intégral, au point $1$. Comme $L(0)=0$, la formule de Q6 donne
$$L(1)=\sum_{k=1}^{n}\frac{z^k}{k}+\int_0^1\frac{z^{n+1}(1-t)^n}{(1-tz)^{n+1}}\,dt.$$
Le reste tend vers zéro d’après Q8, d’où la convergence de la série et l’égalité
$$\boxed{L(1)=\sum_{k=1}^{\infty}\frac{z^k}{k}.}$$

### Q10
#### Solution

La fonction $\gamma:(t,u)\mapsto |1+ue^{it}|$ est continue sur $\mathbb R^2$ par composition de fonctions continues. Pour $a\in]0,\pi[$, le rectangle $K_a=[-a,a]\times[0,1]$ est borné et il est fermé, car les limites des coordonnées d’une suite convergente de ses points restent dans leurs segments respectifs. Sur $K_a$, l’annulation de $\gamma$ imposerait $u=1$ par passage au module, puis $e^{it}=-1$, impossible car $|t|\le a<\pi$. Le théorème des bornes atteintes donne donc un minimum $m_a$ strictement positif :
$$\boxed{|1+ue^{it}|\ge m_a\qquad((t,u)\in K_a).}$$

### Q11
#### Solution

Posons $h(t,u)=e^{it}/(1+ue^{it})$. Sur chaque $K_a$ de Q10, $h$ et sa dérivée partielle
$$\partial_t h(t,u)=\frac{i e^{it}}{(1+ue^{it})^2}$$
sont continues, de modules majorés respectivement par $m_a^{-1}$ et $m_a^{-2}$. Ces constantes sont intégrables en $u$ sur $[0,1]$. Le théorème de dérivation sous l’intégrale donne $F\in C^1(]-a,a[)$ pour tout $a\in]0,\pi[$. Ainsi **$F$ est de classe $C^1$ sur $]-\pi,\pi[$** et
$$\boxed{F'(t)=\int_0^1\frac{i e^{it}}{(1+ue^{it})^2}\,du.}$$

### Q12
#### Solution

En intégrant par rapport à $u$, on obtient
$$
\begin{aligned}
F'(t)
&=\left[-\frac{i}{1+ue^{it}}\right]_{u=0}^{u=1}\\
&=\frac{i e^{it}}{1+e^{it}}.
\end{aligned}
$$
La factorisation $1+e^{it}=2e^{it/2}\cos(t/2)$ entraîne
$$\boxed{F'(t)=-\frac12\tan(t/2)+\frac i2.}$$
Comme $\cos(t/2)>0$ sur $]-\pi,\pi[$, la partie réelle de cette dérivée est celle de $t\mapsto\ln(\cos(t/2))$. Enfin $F(0)=\int_0^1(1+u)^{-1}\,du=\ln 2$. Il vient
$$\boxed{F(t)=\ln\bigl(2\cos(t/2)\bigr)+\frac{it}{2}\qquad(-\pi<t<\pi).}$$

### Q13
#### Solution

Prenons $z=e^{i\theta}$ et $t=\theta-\pi$. Alors $-\pi<t<\pi$ et $z=-e^{it}$. L’intégrale définissant $L(1)$ vaut donc $-F(t)$. Par Q9 et Q12,
$$\sum_{n=1}^{\infty}\frac{e^{in\theta}}{n}=-\ln\bigl(2\sin(\theta/2)\bigr)+i\,\frac{\pi-\theta}{2}.$$
Les parties réelle et imaginaire donnent respectivement
$$\boxed{\sum_{n=1}^{\infty}\frac{\cos(n\theta)}{n}=-\ln\bigl(2\sin(\theta/2)\bigr),}$$
$$\boxed{\sum_{n=1}^{\infty}\frac{\sin(n\theta)}{n}=\frac{\pi-\theta}{2}.}$$

## Fonction caractéristique d’une variable aléatoire symétrique

### Q14
#### Solution

Pour tout $t$, la variable $\cos(tX)$ est bornée en valeur absolue par $1$, donc d’espérance finie par Q2. Le cosinus étant pair, $\Phi_X(-t)=\Phi_X(t)$. Enfin $|\mathbb E(\cos(tX))|\le\mathbb E(|\cos(tX)|)$, d’où
$$\boxed{|\Phi_X(t)|\le1\qquad(t\in\mathbb R).}$$
**La fonction $\Phi_X$ est bien définie et paire**, avec $\Phi_X(0)=1$.

### Q15
#### Solution

Par le théorème du transfert pour l’espérance,
$$\Phi_X(t)=\sum_{x\in X(\Omega)}\mathbb P(X=x)\cos(tx).$$
Les termes sont continus en $t$, de modules majorés sur $\mathbb R$ par $\mathbb P(X=x)$. Ces majorants ont pour somme $1$, donc la série converge normalement, et par suite uniformément, sur $\mathbb R$. **Sa somme $\Phi_X$ est continue sur $\mathbb R$.**

### Q16
#### Solution

Comme $|X|$ est entière, $\mathbb P(|X|=n)=R_n-R_{n+1}$ pour $n\ge0$. La parité du cosinus et le transfert appliqué à $|X|$ donnent la série absolument convergente
$$\boxed{\Phi_X(t)=\sum_{n=0}^{\infty}(R_n-R_{n+1})\cos(nt).}$$
En décalant l’indice dans une somme finie et en utilisant $R_0=1$, on a
$$
\sum_{n=0}^{N}(R_n-R_{n+1})\cos(nt)
=1+\sum_{n=1}^{N}R_n\bigl[\cos(nt)-\cos((n-1)t)\bigr]-R_{N+1}\cos(Nt).
$$
Le dernier terme tend vers zéro puisque $R_{N+1}\to0$. Ainsi, pour $0<t<2\pi$,
$$\boxed{\Phi_X(t)=1+\sum_{n=1}^{\infty}R_n\bigl[\cos(nt)-\cos((n-1)t)\bigr].}$$

### Q17
#### Solution

Pour $n\ge1$, posons $d_n=R_n-\alpha/n$. Comme $d_n=O(n^{-2})$, la série $H(t)=\sum_{n\ge1}d_ne^{int}$ converge normalement sur $\mathbb R$. Sa somme est continue en zéro. En posant $C=\sum_{n=1}^{\infty}d_n\in\mathbb R$, on obtient
$$\boxed{H(t)\underset{t\to0^+}{\longrightarrow} C.}$$
Pour $t\in]0,2\pi[$, les séries de Q13 et celle qui définit $H$ donnent deux séries convergentes :
$$
\begin{aligned}
A(t):=\sum_{n=1}^{\infty}R_n\cos(nt)
&=-\alpha\ln\bigl(2\sin(t/2)\bigr)+\operatorname{Re}H(t),\\
B(t):=\sum_{n=1}^{\infty}R_n\sin(nt)
&=\alpha\,\frac{\pi-t}{2}+\operatorname{Im}H(t).
\end{aligned}
$$
Comme $2\sin(t/2)\sim t$ en $0^+$, on a $A(t)=-\alpha\ln t+C+o(1)$. Comme $C$ est réel, $\operatorname{Im}H(t)\to0$. En particulier,
$$\boxed{A(t)=O(|\ln t|),}$$
$$\boxed{B(t)=\frac{\pi\alpha}{2}+o(1).}$$

### Q18
#### Solution

La formule d’addition pour $\cos((n-1)t)$ et la convergence des deux séries de Q17 permettent d’écrire Q16 sous la forme
$$\Phi_X(t)=1+(1-\cos t)A(t)-\sin t\,B(t).$$
Le terme $(1-\cos t)A(t)$ est $O(t^2|\ln t|)$, donc $o(t)$ en $0^+$. Comme $\sin t\sim t$, il vient
$$\boxed{\Phi_X(t)=1-\frac{\pi\alpha}{2}\,t+o(t)\qquad(t\to0^+).}$$
Puisque $\Phi_X(0)=1$, la dérivée à droite vaut $-\pi\alpha/2$. Par parité, la dérivée à gauche vaut $+\pi\alpha/2$. Ces deux valeurs sont distinctes car $\alpha>0$ : **$\Phi_X$ n’est pas dérivable en zéro**.

## Convergence simple de la suite des fonctions caractéristiques des variables $M_n$

### Q19
#### Solution

La somme $X+Y$ est symétrique par Q5. Les variables $\sin(tX)$ et $\sin(tY)$ sont bornées et d’espérance nulle par Q4. En développant le cosinus de la somme, puis en factorisant les espérances de produits par indépendance, on obtient
$$
\begin{aligned}
\Phi_{X+Y}(t)
&=\mathbb E(\cos(tX))\,\mathbb E(\cos(tY))
-\mathbb E(\sin(tX))\,\mathbb E(\sin(tY))\\
&=\Phi_X(t)\Phi_Y(t).
\end{aligned}
$$
**L’identité vaut pour tout $t\in\mathbb R$.**

### Q20
#### Solution

Posons $S_n=X_1+\cdots+X_n$. La variable $S_1$ est symétrique. Par l’indépendance admise de $S_n$ et $X_{n+1}$, Q5 assure la symétrie de $S_{n+1}$ si $S_n$ est symétrique. Dans ce cas Q19 multiplie $\Phi_{S_n}$ par $\Phi_{X_{n+1}}=\Phi_{X_1}$. Par récurrence, $S_n$ est symétrique et $\Phi_{S_n}(s)=\Phi_{X_1}(s)^n$.

L’application $x\mapsto x/n$ étant impaire, **$M_n$ est symétrique** par Q4. En évaluant $\Phi_{S_n}$ en $t/n$, on obtient
$$\boxed{\Phi_{M_n}(t)=\bigl(\Phi_{X_1}(t/n)\bigr)^n.}$$

### Q21
#### Solution

Fixons $t\ne0$. Par parité et par Q18,
$$\Phi_{X_1}(t/n)=1-\frac{\pi\alpha |t|}{2n}+o(1/n).$$
Cette quantité est positive à partir d’un certain rang. Le développement de $\ln(1+u)$ en zéro donne
$$n\ln\bigl(\Phi_{X_1}(t/n)\bigr)\longrightarrow-\frac{\pi\alpha |t|}{2}.$$
On conclut par Q20 et par continuité de l’exponentielle. Pour $t=0$, les fonctions valent toutes $1$. Ainsi
$$\boxed{\forall t\in\mathbb R,\qquad \lim_{n\to\infty}\Phi_{M_n}(t)=\exp\left(-\frac{\pi\alpha |t|}{2}\right).}$$

### Q22
#### Solution

Notons $G$ la limite de Q21 et prenons $t_n=2\pi n$. Comme $nM_n=S_n$ est entier, $\cos(t_nM_n)=1$, donc $\Phi_{M_n}(t_n)=1$. Or $G(t_n)=e^{-\pi^2\alpha n}$. Par conséquent,
$$\sup_{t\in\mathbb R}|\Phi_{M_n}(t)-G(t)|\ge 1-e^{-\pi^2\alpha n}.$$
Le minorant tend vers $1$ : **la convergence n’est pas uniforme sur $\mathbb R$**.

## Bilan

La queue en $\alpha/n$ entraîne la divergence de la série qui définit l’espérance de $|X_1|$ et donne à $\Phi_{X_1}$ un terme en $-(\pi\alpha/2)|t|$ à l’origine. C’est ce terme qui subsiste dans la puissance $n$ après le changement d’échelle $t\mapsto t/n$. La convergence obtenue est simple, mais les valeurs prises en $2\pi n$ interdisent l’uniformité sur $\mathbb R$.

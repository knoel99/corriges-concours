# Mines-Ponts PC — Maths 1 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Sonnet 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/63938170cc985217a7596d463538ec9df03cc5b6#diff-bcb9bc24ca4ee9b1828cc954048310e214a2c79b1497825a530a29ce1453c99c) |

## Présentation du sujet

**Variables aléatoires entières symétriques à forte dispersion.** Cette épreuve de trois heures, sans calculatrice, comporte 22 questions. On considère des variables entières $X_k$ indépendantes, symétriques et de même loi. Pour chacune d’elles, notons $R_n=\mathbb P(|X_k|\ge n)$. La condition de dispersion $(\mathcal D_\alpha)$ s’écrit, pour un réel $\alpha>0$,

$$
R_n=\frac{\alpha}{n}+O\left(\frac{1}{n^2}\right).
$$

On note $S_n=X_1+\cdots+X_n$ et $M_n=S_n/n$. Après l’étude de l’espérance et de la symétrie, le calcul de deux séries trigonométriques permet de déterminer le comportement en zéro de la fonction caractéristique de $X_1$, puis la limite simple de celles des moyennes $M_n$.

## Questions de cours

### Q1

#### Solution

Notons $p_X(x)=\mathbb P(X=x)$. Par définition, $X$ est d’espérance finie lorsque la famille $(x\,p_X(x))_{x\in X(\Omega)}$ est sommable, c’est-à-dire lorsque

$$
\sum_{x\in X(\Omega)} |x|\,p_X(x)<+\infty.
$$

Pour $y>0$, les deux valeurs $y$ et $-y$ ont la même valeur absolue. Par additivité, $p_{|X|}(y)=p_X(y)+p_X(-y)$. La masse en zéro est inchangée.

En regroupant les termes positifs ou nuls selon la valeur de $|x|$, on obtient, même en cas de somme infinie,

$$
\sum_{x\in X(\Omega)} |x|\,p_X(x)
=\sum_{y\in |X|(\Omega)} y\,p_{|X|}(y).
$$

Le membre de droite est la somme qui définit l’espérance de la variable positive $|X|$. **Les variables $X$ et $|X|$ sont donc simultanément d’espérance finie.**

### Q2

#### Solution

Si $\mathbb P(|X|\le M)=1$, alors $p_X(x)=0$ dès que $|x|>M$. Ainsi

$$
\begin{aligned}
\sum_{x\in X(\Omega)} |x|\,p_X(x)
&\le M\sum_{x\in X(\Omega)} p_X(x)\\
&=M.
\end{aligned}
$$

Par Q1, **$X$ est d’espérance finie**.

## Généralités sur les variables aléatoires

### Q3

#### Solution

Posons $Y=|X|$. Pour $k\ge 1$, notons $A_k=\{Y\ge k\}$ et $R_k=\mathbb P(A_k)$.

Comme $Y$ est à valeurs dans $\mathbb N$, le nombre de seuils atteints parmi $1,\ldots,N$ donne l’identité

$$
\min(Y,N)=\sum_{k=1}^{N}\mathbf 1_{A_k}.
$$

Par linéarité de l’espérance pour cette somme finie,

$$
\mathbb E\bigl(\min(Y,N)\bigr)=\sum_{k=1}^{N}R_k.
$$

Or $R_k\sim\alpha/k$ avec $\alpha>0$. Ces sommes tendent vers $+\infty$ par comparaison à la série harmonique. Si $Y$ était d’espérance finie, elles seraient majorées par $\mathbb E(Y)$.

Ainsi $Y$ n’est pas d’espérance finie. Comme $X$ est entière, $X^2\ge Y$. Par Q1 et par comparaison, **ni $X$ ni $X^2$ ne sont d’espérance finie**.

### Q4

#### Solution

Les variables $X$ et $-X$ ont même loi. Par transfert de l’égalité en loi, $f(X)$ a même loi que $f(-X)$. L’imparité donne $f(-X)=-f(X)$, donc **$f(X)$ est symétrique**.

Si $f(X)$ est d’espérance finie, l’égalité en loi et la linéarité donnent

$$
\begin{aligned}
\mathbb E(f(X))&=\mathbb E(-f(X))\\
&=-\mathbb E(f(X)).
\end{aligned}
$$

Il vient $\boxed{\mathbb E(f(X))=0}$.

### Q5

#### Solution

Notons $p_{U,V}(x,y)=\mathbb P(U=x,V=y)$. Pour tous réels $x,y$, l’indépendance des deux variables et la symétrie de leurs lois donnent

$$
\begin{aligned}
p_{-X,-Y}(x,y)&=p_X(-x)\,p_Y(-y)\\
&=p_X(x)\,p_Y(y)\\
&=p_{X,Y}(x,y).
\end{aligned}
$$

Les couples ont donc même loi. En appliquant à chacun l’addition $(x,y)\mapsto x+y$, on obtient l’égalité en loi de $-(X+Y)$ et de $X+Y$. **La somme $X+Y$ est symétrique.**

## Deux sommes de séries

On fixe $z\in\mathbb C$ tel que $|z|\le 1$ et $z\ne 1$. On écrit $L_z$ pour la fonction $L$ de l’énoncé.

### Q6

#### Solution

Supposons $uz=1$ avec $u\in[0,1]$. Comme $|z|\le 1$, l’égalité $u|z|=1$ impose $u=1$. Il s’ensuit que $z=1$, ce qui est exclu.

L’intégrande est donc de classe $\mathcal C^\infty$ sur le segment. Sa primitive nulle en zéro

$$
L_z(t)=\int_0^t\frac{z}{1-uz}\,\mathrm du
$$

est **bien définie et de classe $\mathcal C^\infty$ sur $[0,1]$**. On a $L_z'(t)=z/(1-tz)$. La dérivation de $(1-tz)^{-n}$ introduit le facteur $nz$ et abaisse l’exposant d’une unité. Par récurrence, pour tout $n\ge 1$,

$$
\boxed{L_z^{(n)}(t)=\frac{(n-1)!\,z^n}{(1-tz)^n}}.
$$

### Q7

#### Solution

L’inégalité triangulaire donne $|1-tz|\ge 1-t|z|$, donc $|1-tz|\ge 1-t$. De plus, $\operatorname{Re}z<1$, car le seul point du disque unité fermé d’abscisse $1$ est $1$. Pour $t\in]0,1]$,

$$
\begin{aligned}
|1-tz|&\ge 1-t\operatorname{Re}z\\
&>1-t.
\end{aligned}
$$

Ainsi $\boxed{1-t<|1-tz|}$.

### Q8

#### Solution

Posons $q(t)=\left|(1-t)/(1-tz)\right|$ et $I_n=\int_0^1 q(t)^n\,\mathrm dt$. D’après Q7, $q(t)^n$ tend vers zéro sur $]0,1]$. Ces fonctions continues y sont dominées par la constante intégrable $1$. Le théorème de convergence dominée donne

$$
\boxed{\lim_{n\to\infty}I_n=0}.
$$

D’après Q6 et le théorème des bornes atteintes, $t\mapsto |1-tz|$ admet sur $[0,1]$ un minimum $m_z>0$. Notons

$$
J_n=\int_0^1\frac{z^{n+1}(1-t)^n}{(1-tz)^{n+1}}\,\mathrm dt.
$$

L’inégalité triangulaire et la borne $|z|\le 1$ donnent

$$
\begin{aligned}
|J_n|&\le\int_0^1\frac{|z|^{n+1}}{|1-tz|}q(t)^n\,\mathrm dt\\
&\le \frac{I_n}{m_z}.
\end{aligned}
$$

Il en résulte

$$
\boxed{\lim_{n\to\infty}J_n=0}.
$$

### Q9

#### Solution

Appliquons la formule de Taylor avec reste intégral à $L_z$, de classe $\mathcal C^{n+1}$ sur $[0,1]$, à ses parties réelle et imaginaire séparément puisqu’elle est à valeurs complexes. Puisque $L_z(0)=0$, le développement à l’ordre $n$ en zéro évalué en $1$ donne

$$
\begin{aligned}
L_z(1)&=\sum_{k=1}^{n}\frac{L_z^{(k)}(0)}{k!}
+\int_0^1\frac{(1-t)^n}{n!}L_z^{(n+1)}(t)\,\mathrm dt\\
&=\sum_{k=1}^{n}\frac{z^k}{k}+J_n,
\end{aligned}
$$

où l’on a utilisé Q6. Le reste tend vers zéro d’après Q8. La série converge donc et

$$
\boxed{L_z(1)=\sum_{n=1}^{+\infty}\frac{z^n}{n}}.
$$

### Q10

#### Solution

Par continuité de l’exponentielle complexe, des opérations algébriques et du module, **la fonction $\gamma:(t,u)\mapsto |1+ue^{it}|$ est continue sur $\mathbb R^2$**.

Pour $a\in]0,\pi[$, elle atteint donc son minimum $m_a$ sur le fermé borné non vide $[-a,a]\times[0,1]$.

Si elle s’y annulait, on aurait $ue^{it}=-1$. Le module imposerait $u=1$, puis $t$ serait un multiple impair de $\pi$, ce qui est exclu. Donc $m_a>0$ et, sur ce rectangle,

$$
\boxed{|1+ue^{it}|\ge m_a}.
$$

### Q11

#### Solution

Posons $g(t,u)=e^{it}/(1+ue^{it})$. Sur chaque rectangle de Q10, $g$ est continue et sa dérivée partielle en $t$ est continue. Elle vaut

$$
\partial_t g(t,u)=\frac{i e^{it}}{(1+ue^{it})^2}.
$$

Par Q10, on dispose des majorations uniformes

$$
\begin{aligned}
|g(t,u)|&\le 1/m_a,\\
|\partial_t g(t,u)|&\le 1/m_a^2.
\end{aligned}
$$

Ces constantes sont intégrables en $u$ sur $[0,1]$. Sur chaque intervalle $]-a,a[$, le théorème de dérivation sous l’intégrale s’applique donc à la fonction

$$
F(t)=\int_0^1 g(t,u)\,\mathrm du.
$$

Ces intervalles recouvrent $]-\pi,\pi[$, donc **$F$ y est de classe $\mathcal C^1$** et

$$
\boxed{F'(t)=\int_0^1\frac{i e^{it}}{(1+ue^{it})^2}\,\mathrm du}.
$$

### Q12

#### Solution

Pour $|t|<\pi$, la fonction $u\mapsto -i/(1+ue^{it})$ est une primitive en $u$ de l’intégrande de Q11. On en déduit

$$
\begin{aligned}
F'(t)&=\left[\frac{-i}{1+ue^{it}}\right]_0^1\\
&=i-\frac{i}{1+e^{it}}\\
&=\frac{i e^{it}}{1+e^{it}}\\
&=\frac{i e^{it/2}}{2\cos(t/2)}.
\end{aligned}
$$

En développant l’exponentielle, on obtient

$$
\boxed{F'(t)=-\frac12\tan(t/2)+\frac i2}.
$$

Comme $\cos(t/2)>0$, la partie réelle est la dérivée de $\ln(\cos(t/2))$. Par ailleurs,

$$
\begin{aligned}
F(0)&=\int_0^1\frac{\mathrm du}{1+u}\\
&=\ln 2.
\end{aligned}
$$

Ainsi, pour $t\in]-\pi,\pi[$,

$$
\boxed{F(t)=\ln\bigl(2\cos(t/2)\bigr)+\frac{it}{2}}.
$$

### Q13

#### Solution

Soit $\theta\in]0,2\pi[$. Posons $t=\theta-\pi$ et $z=e^{i\theta}$. Comme $z$ est de module un et distinct de $1$, Q9 s’applique.

De plus, $t\in]-\pi,\pi[$ et $z=-e^{it}$. On obtient, en utilisant Q12,

$$
\begin{aligned}
\sum_{n=1}^{+\infty}\frac{e^{in\theta}}{n}
&=L_z(1)\\
&=-\int_0^1\frac{e^{it}}{1+ue^{it}}\,\mathrm du\\
&=-F(t)\\
&=-\ln\bigl(2\cos(t/2)\bigr)-\frac{it}{2}\\
&=-\ln\bigl(2\sin(\theta/2)\bigr)+i\,\frac{\pi-\theta}{2}.
\end{aligned}
$$

La dernière ligne utilise $t/2=\theta/2-\pi/2$, d’où $\cos(t/2)=\sin(\theta/2)$ et $-t/2=(\pi-\theta)/2$. Les parties réelle et imaginaire donnent respectivement

$$
\boxed{\sum_{n=1}^{+\infty}\frac{\cos(n\theta)}{n}=-\ln\bigl(2\sin(\theta/2)\bigr)}
$$

et

$$
\boxed{\sum_{n=1}^{+\infty}\frac{\sin(n\theta)}{n}=\frac{\pi-\theta}{2}}.
$$

## Fonction caractéristique d’une variable aléatoire symétrique

On fixe une variable symétrique $X$ et l’on pose $\Phi_X(t)=\mathbb E(\cos(tX))$.

### Q14

#### Solution

Pour tout $t\in\mathbb R$, on a $|\cos(tX)|\le 1$. D’après Q2, **$\Phi_X$ est bien définie**. Comme $\cos(-tX)=\cos(tX)$, elle est **paire**. Par l’inégalité triangulaire et la croissance de l’espérance,

$$
\begin{aligned}
|\Phi_X(t)|&\le\mathbb E\bigl(|\cos(tX)|\bigr)\\
&\le 1.
\end{aligned}
$$

### Q15

#### Solution

Le théorème du transfert donne

$$
\Phi_X(t)=\sum_{x\in X(\Omega)}p_X(x)\cos(tx).
$$

Chaque terme est continu en $t$ et son module est majoré sur $\mathbb R$ par $p_X(x)$. La somme des majorants vaut $1$.

La série converge donc normalement, puis uniformément sur $\mathbb R$. Par continuité de la limite uniforme, **$\Phi_X$ est continue sur $\mathbb R$**.

### Q16

#### Solution

On suppose désormais $X$ entière et vérifiant $(\mathcal D_\alpha)$. Posons $R_n=\mathbb P(|X|\ge n)$ et fixons $t\in]0,2\pi[$. Comme $p_{|X|}(n)=R_n-R_{n+1}$, la parité du cosinus et le transfert appliqué à $|X|$ donnent

$$
\boxed{\Phi_X(t)=\sum_{n=0}^{+\infty}(R_n-R_{n+1})\cos(nt)}.
$$

Cette série converge absolument, les masses de $|X|$ étant de somme $1$. Posons $c_n=\cos(nt)$ et notons $T_N$ la somme partielle jusqu’à l’indice $N$.

En décalant l’indice de la seconde somme et en utilisant $R_0c_0=1$, on obtient

$$
\begin{aligned}
T_N&=\sum_{n=0}^{N}R_nc_n-\sum_{n=1}^{N+1}R_nc_{n-1}\\
&=1+\sum_{n=1}^{N}R_n(c_n-c_{n-1})-R_{N+1}c_N.
\end{aligned}
$$

Le dernier terme tend vers zéro car $R_{N+1}\to 0$ et $|c_N|\le 1$. Le passage à la limite établit la convergence et l’identité

$$
\boxed{\Phi_X(t)=1+\sum_{n=1}^{+\infty}R_n\bigl[\cos(nt)-\cos((n-1)t)\bigr]}.
$$

En outre, $\sum R_n\cos(nt)$ et $\sum R_n\sin(nt)$ convergent séparément. En effet, les termes provenant de $\alpha/n$ donnent les séries de Q13 à un facteur près et ceux provenant de $R_n-\alpha/n$ sont absolument sommables par $(\mathcal D_\alpha)$.

### Q17

#### Solution

Posons $r_n=R_n-\alpha/n$ pour $n\ge 1$. Comme $r_n=O(1/n^2)$ et $|r_ne^{int}|=|r_n|$, la série

$$
H(t)=\sum_{n=1}^{+\infty}r_ne^{int}
$$

converge normalement sur $\mathbb R$. Sa somme est continue en zéro. En zéro, tous les facteurs exponentiels valent un. La somme $C=\sum_{n=1}^{+\infty}r_n$ étant réelle, il vient

$$
\boxed{H(t)\xrightarrow[t\to0^+]{}C}.
$$

Pour $t\in]0,2\pi[$, posons

$$
\begin{aligned}
A(t)&=\sum_{n=1}^{+\infty}R_n\cos(nt),\\
B(t)&=\sum_{n=1}^{+\infty}R_n\sin(nt).
\end{aligned}
$$

En séparant les contributions de $\alpha/n$ et de $r_n$, on obtient par Q13

$$
\begin{aligned}
A(t)&=-\alpha\ln\bigl(2\sin(t/2)\bigr)+\operatorname{Re}H(t),\\
B(t)&=\alpha\frac{\pi-t}{2}+\operatorname{Im}H(t).
\end{aligned}
$$

Lorsque $t\to 0^+$, on a $2\sin(t/2)\sim t$, donc $\ln(2\sin(t/2))=\ln t+o(1)$. La partie imaginaire de $H(t)$ tend vers zéro. Ainsi $A(t)=-\alpha\ln t+C+o(1)$, d’où

$$
\boxed{A(t)=O(\ln t)}
$$

et

$$
\boxed{B(t)=\frac{\pi\alpha}{2}+o(1)}.
$$

### Q18

#### Solution

La formule d’addition donne

$$
\cos(nt)-\cos((n-1)t)=(1-\cos t)\cos(nt)-\sin t\sin(nt).
$$

En reportant cette identité dans la seconde formule de Q16, on peut séparer les deux séries car elles convergent d’après Q17. Ainsi

$$
\Phi_X(t)=1+(1-\cos t)A(t)-\sin(t)B(t).
$$

À droite de zéro, le premier terme correctif est en $O(t^2|\ln t|)$, donc en $o(t)$. Comme $\sin t\sim t$, il vient

$$
\boxed{\Phi_X(t)=1-\frac{\pi\alpha}{2}\,t+o(t)}.
$$

On a $\Phi_X(0)=1$. La dérivée à droite vaut $-\pi\alpha/2$ et, par parité, la dérivée à gauche vaut $\pi\alpha/2$. Puisque $\alpha>0$, **$\Phi_X$ n’est pas dérivable en zéro**.

## Convergence simple de la suite des fonctions caractéristiques des variables $M_n$

### Q19

#### Solution

D’après Q5, $X+Y$ est symétrique. Pour tout réel $t$, les sinus et cosinus considérés sont bornés. Toute fonction de $X$ est indépendante de toute fonction de $Y$. La formule d’addition et l’indépendance donnent

$$
\begin{aligned}
\Phi_{X+Y}(t)
&=\mathbb E\bigl(\cos(tX)\cos(tY)-\sin(tX)\sin(tY)\bigr)\\
&=\Phi_X(t)\Phi_Y(t)-\mathbb E(\sin(tX))\,\mathbb E(\sin(tY)).
\end{aligned}
$$

Les deux espérances de sinus sont nulles par Q4, puisque $x\mapsto\sin(tx)$ est impaire. Finalement,

$$
\boxed{\Phi_{X+Y}(t)=\Phi_X(t)\Phi_Y(t)}.
$$

### Q20

#### Solution

Montrons par récurrence que $S_n$ est symétrique et que $\Phi_{S_n}(t)=\Phi_{X_1}(t)^n$ pour tout réel $t$. C’est immédiat pour $n=1$.

Supposons la propriété vraie au rang $n$. Alors $S_n$ et $X_{n+1}$ sont symétriques et l’énoncé admet leur indépendance. D’après Q5, $S_{n+1}$ est symétrique. Par Q19 et l’identité des lois des $X_k$,

$$
\begin{aligned}
\Phi_{S_{n+1}}(t)&=\Phi_{S_n}(t)\Phi_{X_{n+1}}(t)\\
&=\Phi_{X_1}(t)^{n+1}.
\end{aligned}
$$

La récurrence est établie. La fonction $x\mapsto x/n$ étant impaire, **$M_n$ est symétrique** par Q4. Comme $\cos(tM_n)=\cos((t/n)S_n)$, on a $\Phi_{M_n}(t)=\Phi_{S_n}(t/n)$, soit

$$
\boxed{\Phi_{M_n}(t)=\bigl(\Phi_{X_1}(t/n)\bigr)^n}.
$$

### Q21

#### Solution

Posons $c=\pi\alpha/2$. Par Q18 et la parité, $\Phi_{X_1}(u)=1-c|u|+o(|u|)$ lorsque $u\to 0$. Pour $t\ne 0$ fixé,

$$
\Phi_{X_1}(t/n)=1-\frac{c|t|}{n}+o\left(\frac1n\right).
$$

Cette quantité tend vers $1$, donc elle est strictement positive pour $n$ assez grand. En posant $v_n=\Phi_{X_1}(t/n)-1$, on a $v_n=O(1/n)$. Le développement de $\ln(1+v_n)$ donne

$$
\begin{aligned}
n\ln\bigl(\Phi_{X_1}(t/n)\bigr)&=nv_n+O(nv_n^2)\\
&=-c|t|+o(1).
\end{aligned}
$$

On conclut par continuité de l’exponentielle et par Q20. En zéro, la fonction $\Phi_{M_n}$ vaut toujours $1$. Ainsi, pour tout réel $t$,

$$
\boxed{\lim_{n\to\infty}\Phi_{M_n}(t)=\exp\left(-\frac{\pi\alpha}{2}|t|\right)}.
$$

### Q22

#### Solution

Soit $G(t)=\exp(-\pi\alpha|t|/2)$. Prenons $t_n=2\pi n$. Comme $S_n$ est entière,

$$
\begin{aligned}
\Phi_{M_n}(t_n)&=\mathbb E\bigl(\cos(2\pi S_n)\bigr)\\
&=1.
\end{aligned}
$$

Or $G(t_n)=\exp(-\pi^2\alpha n)$ tend vers zéro. Par conséquent,

$$
\sup_{t\in\mathbb R}|\Phi_{M_n}(t)-G(t)|\ge 1-e^{-\pi^2\alpha n}.
$$

Le minorant tend vers $1$, donc la borne supérieure ne tend pas vers zéro. **La convergence n’est pas uniforme sur $\mathbb R$.**

## Bilan

La condition $(\mathcal D_\alpha)$ exclut l’existence d’une espérance finie. Les deux séries trigonométriques donnent le développement $\Phi_{X_1}(t)=1-\pi\alpha|t|/2+o(|t|)$ en zéro.

Grâce à l’indépendance, la puissance $n$ qui intervient dans $\Phi_{M_n}$ compense le facteur $1/n$ du premier terme correctif. La limite simple est $t\mapsto e^{-\pi\alpha|t|/2}$. Les valeurs prises en $2\pi n$ excluent la convergence uniforme sur $\mathbb R$.

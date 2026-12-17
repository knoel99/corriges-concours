# HEC Option scientifique — Mathématiques II 2002 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Le problème construit la transformée de Laplace $L$, calcule ses dérivées, puis établit une formule qui permet de retrouver une fonction continue bornée à partir de sa transformée. Cette formule d’injectivité sert, dans la dernière partie, à déterminer les lois du temps d’attente et du temps de présence dans une poste à un seul guichet. Les repères du sujet figurent dans les solutions.

## Partie I — Définition de l’application $L$

### Q1
#### Solution

**I.1.a.** La fonction nulle appartient à $E$. Si $f,g\in E$ et $a,b\in\mathbb R$, la fonction $af+bg$ est continue sur $[0,+\infty[$. Pour tout $x>0$,
$$e^{-xt}|af(t)+bg(t)|\le |a|e^{-xt}|f(t)|+|b|e^{-xt}|g(t)|.$$
Le majorant est intégrable sur $[0,+\infty[$. Ainsi $af+bg\in E$ : **$E$ est un espace vectoriel réel.**

### Q2
#### Solution

**I.1.b.** Si $f$ est continue et si $|f|\le M$ sur $[0,+\infty[$, alors, pour tout $x>0$,
$$\int_0^\infty e^{-xt}|f(t)|\,dt\le \frac{M}{x}.$$
**Toute fonction continue bornée sur $[0,+\infty[$ appartient donc à $E$.**

### Q3
#### Solution

**I.2.a.** Pour $f\in E$, la convergence absolue de l’intégrale définit le réel $L(f)(x)$ pour chaque $x>0$. Par linéarité de l’intégrale convergente,
$$\boxed{L(af+bg)=aL(f)+bL(g).}$$
Ainsi $L$ est linéaire de $E$ dans l’espace des fonctions de $]0,+\infty[$ dans $\mathbb R$.

### Q4
#### Solution

**I.2.b.** Pour $\lambda\ge0$, la fonction $\varepsilon_\lambda:t\mapsto e^{-\lambda t}$ est continue et bornée par $1$ sur $[0,+\infty[$. Elle appartient à $E$. Pour $x>0$, l’intégration de $e^{-(x+\lambda)t}$ donne
$$\boxed{L(\varepsilon_\lambda)(x)=\frac{1}{x+\lambda}.}$$

### Q5
#### Solution

**I.2.c.** Le produit $\varepsilon_\lambda f$ est continu. Son intégrale en valeur absolue avec le poids $e^{-xt}$ est celle de $|f|$ avec le poids $e^{-(x+\lambda)t}$, laquelle converge puisque $x+\lambda>0$. Ainsi $\varepsilon_\lambda f\in E$ et
$$\boxed{L(\varepsilon_\lambda f)(x)=L(f)(x+\lambda).}$$

### Q6
#### Solution

**I.3.** Pour $R>0$, une intégration par parties donne
$$\int_0^R e^{-xt}H'(t)\,dt
=e^{-xR}H(R)-H(0)+x\int_0^R e^{-xt}H(t)\,dt.$$
Comme $H$ est bornée, le premier terme tend vers zéro. L’intégrale du membre de droite converge puisque $H\in E$. Or $H'\ge0$ par croissance de $H$ : la convergence à gauche est donc absolue. La continuité de $H'$ donne $H'\in E$, et
$$\boxed{L(H')(x)=xL(H)(x)-H(0).}$$

## Partie II — Dérivabilité de la fonction $L(f)$

### Q7
#### Solution

**II.1.a — Contrôle de l’exponentielle.** Fixons $x>0$ et prenons $0<|h|<x/2$. Pour $t>0$,
$$e^{-(x+h)t}\le e^{-(x-|h|)t}\le e^{-xt/2}.$$
La formule de Taylor à l’ordre un pour l’exponentielle donne aussi, pour tout réel $v$,
$$0\le e^v-1-v\le \frac{v^2}{2}e^{|v|}.$$
En prenant $v=-ht$ et en multipliant par $e^{-xt}$, il vient
$$\boxed{0\le e^{-(x+h)t}-e^{-xt}+ht e^{-xt}\le \frac{h^2t^2}{2}e^{-xt/2}.}$$

### Q8
#### Solution

**II.1.b — Quotient de différences.** Posons $D_h(t)=(e^{-(x+h)t}-e^{-xt})/h$. La division de la majoration du reste par $|h|$ donne
$$\boxed{\left|D_h(t)+t e^{-xt}\right|\le \frac{|h|}{2}t^2e^{-xt/2}.}$$
De plus, par le théorème des accroissements finis appliqué à $s\mapsto e^{-st}$ entre $x$ et $x+h$, on a $|D_h(t)|\le t e^{-xt/2}$. En particulier, sur tout segment $[0,T]$,
$$\left|\int_0^T \bigl(D_h(t)+te^{-xt}\bigr)f(t)\,dt\right|
\le \frac{|h|}{2}\int_0^T t^2e^{-xt/2}|f(t)|\,dt.$$

### Q9
#### Solution

**II — Passage à la dérivée première.** Pour tout entier $m\ge0$ et tout $a>0$, $t^m e^{-at/2}$ est borné sur $[0,+\infty[$. Il existe donc $C_{m,a}$ tel que
$$t^m e^{-at}|f(t)|\le C_{m,a}e^{-at/2}|f(t)|.$$
Le membre de droite est intégrable : $f_m:t\mapsto t^m f(t)$ appartient à $E$. On peut ainsi faire tendre $T$ vers l’infini dans l’estimation précédente :
$$\left|\frac{L(f)(x+h)-L(f)(x)}{h}+\int_0^\infty te^{-xt}f(t)\,dt\right|
\le \frac{|h|}{2}\int_0^\infty t^2e^{-xt/2}|f(t)|\,dt.$$
Le majorant tend vers zéro. Par conséquent,
$$\boxed{(L(f))'(x)=-\int_0^\infty te^{-xt}f(t)\,dt.}$$

### Q10
#### Solution

**II.d — Dérivées successives.** Comme $f_m\in E$, le résultat précédent donne $(L(f_m))'=-L(f_{m+1})$. En partant de $f_0=f$, une récurrence établit, pour tout entier $k\ge0$,
$$\boxed{(L(f))^{(k)}(x)=(-1)^k\int_0^\infty t^k e^{-xt}f(t)\,dt.}$$
Ainsi **$L(f)$ est de classe $\mathcal C^\infty$ sur $]0,+\infty[$**.

## Partie III — Injectivité de l’application $L:f\mapsto L(f)$

### Q11
#### Solution

**III.1.a.** Les $X_k$ sont indépendantes, de densité $u\mapsto x^{-1}e^{-u/x}$ sur $\mathbb R_+$. Pour $n\ge1$, une densité de $S_n=\sum_{k=1}^n X_k$ est nulle pour $u<0$ et vaut, pour $u>0$,
$$\boxed{q_n(u)=\frac{u^{n-1}}{(n-1)!\,x^n}e^{-u/x}.}$$
En effet, la formule est vraie au rang $1$. Par convolution avec la densité de $X_{n+1}$, on obtient, pour $u>0$,
$$q_{n+1}(u)=\frac{e^{-u/x}}{(n-1)!\,x^{n+1}}\int_0^u v^{n-1}\,dv
=\frac{u^n e^{-u/x}}{n!\,x^{n+1}}.$$
On choisit en zéro la valeur limite à droite.

### Q12
#### Solution

**III.1.b.** Posons $Y_n=S_n/n$. Sa fonction de répartition en $u$ est celle de $S_n$ en $nu$. Une densité est donc $p_n(u)=nq_n(nu)$, nulle sur $]-\infty,0[$ et donnée sur $]0,+\infty[$ par
$$\boxed{p_n(u)=\frac{(n/x)^n}{(n-1)!}u^{n-1}e^{-nu/x}.}$$
On la prolonge à droite en zéro par continuité.

### Q13
#### Solution

**III.2.a.** Chaque $X_k$ a pour espérance $x$ et pour variance $x^2$. Par indépendance, $E(Y_n)=x$ et $\operatorname{Var}(Y_n)=x^2/n$. Pour $a>0$, l’inégalité de Bienaymé-Tchebychev donne
$$P(|Y_n-x|\ge a)\le \frac{x^2}{na^2}.$$
Ainsi $\boxed{\lim_{n\to\infty}P(|Y_n-x|\ge a)=0}$.

### Q14
#### Solution

**III.2.b.** Soit $\varepsilon>0$. Par continuité de $f$ en $x$, il existe $a>0$ tel que $|u-x|<a$ entraîne $|f(u)-f(x)|<\varepsilon$ pour $u\ge0$. Par contraposition, pour tout $n\ge1$,
$$\{|f(Y_n)-f(x)|\ge\varepsilon\}\subset\{|Y_n-x|\ge a\}.$$
**La probabilité de l’événement de gauche est donc majorée par celle de l’événement de droite.**

### Q15
#### Solution

**III.2.c.** Le réel $a$ précédent est indépendant de $n$. L’inclusion et III.2.a donnent
$$\boxed{\lim_{n\to\infty}P(|f(Y_n)-f(x)|\ge\varepsilon)=0.}$$
A fortiori, la limite est nulle avec l’inégalité stricte $>\varepsilon$.

### Q16
#### Solution

**III.3.a.** Posons $Z_n=|f(Y_n)-f(x)|$ et $A_n=\{Z_n<\varepsilon\}$. Sur $A_n$, on a $Z_n\le\varepsilon$ ; sur le complémentaire, on a $Z_n\le2M$ puisque $|f|\le M$. Par conséquent,
$$\boxed{Z_n\le \varepsilon\mathbf 1_{A_n}+2M\mathbf 1_{A_n^c}.}$$

### Q17
#### Solution

**III.3.b.** Par croissance de l’espérance,
$$0\le E(Z_n)\le\varepsilon+2M P(A_n^c).$$
Par III.2.c, la limite supérieure de $E(Z_n)$ est au plus $\varepsilon$, pour tout $\varepsilon>0$. Donc $E(Z_n)\to0$. Puisque $|E(f(Y_n))-f(x)|\le E(Z_n)$, on obtient aussi
$$\boxed{\lim_{n\to\infty}E(f(Y_n))=f(x).}$$

### Q18
#### Solution

**III.4.a.** Comme $f$ est bornée, $|f|p_n$ est intégrable. La formule de transfert fournit d’abord
$$f(x)=\lim_{n\to\infty}\int_0^\infty f(u)p_n(u)\,du.$$
En substituant la densité de III.1.b, l’intégrale est le produit de $(n/x)^n/(n-1)!$ et de $\int_0^\infty u^{n-1}e^{-nu/x}f(u)\,du$. Par la partie II, pour tout $x>0$,
$$\boxed{f(x)=\lim_{n\to\infty}
\frac{(-1)^{n-1}}{(n-1)!}\left(\frac n x\right)^n
(L(f))^{(n-1)}\left(\frac n x\right).}$$

### Q19
#### Solution

**III.4.b.** Si $L(f)=L(g)$ sur $]0,+\infty[$, leurs dérivées de tout ordre y coïncident. La formule précédente donne $f(x)=g(x)$ pour $x>0$. La continuité à droite en zéro donne aussi $f(0)=g(0)$. **L’application $L$ est injective sur les fonctions continues bornées de $[0,+\infty[$.**

### Q20
#### Solution

**III.4.c.** Si les deux transformées coïncident sur $]a,+\infty[$, toutes leurs dérivées y coïncident. Pour $x>0$ fixé, $n/x>a$ à partir d’un certain rang. Les deux suites de III.4.a sont donc égales à partir de ce rang. On obtient $f(x)=g(x)$ puis, par continuité, **$f=g$ sur $[0,+\infty[$**.

## Partie IV — Étude du régime permanent d’une file d’attente

On note $U_n$ l’attente, $S_n$ le service, $W_n=U_n+S_n$ le temps de présence. Leurs fonctions de répartition pour l’attente et la présence sont respectivement $F_n$ et $G_n$. On écrit $z$ pour une durée et $p$ pour l’argument d’une transformée.

### Q21
#### Solution

**IV.1.** Le départ du client $n-1$ a lieu en $T_{n-1}+W_{n-1}$, et l’arrivée du client $n$ en $T_{n-1}+A_n$. Si le départ précède l’arrivée, l’attente est nulle ; sinon, l’attente est la différence de ces instants. Ainsi
$$\boxed{U_n=\max(0,W_{n-1}-A_n).}$$

### Q22
#### Solution

**IV.2.** Le temps $W_{n-1}$ est déterminé par le passé de la file : pour un départ à vide, $W_1=S_1$, puis $W_j=S_j+\max(0,W_{j-1}-A_j)$. Il ne dépend donc que des variables d’indices au plus $n-1$. Ces variables sont, ensemble, indépendantes de $A_n$. Ainsi **$W_{n-1}$ et $A_n$ sont indépendantes**. Le raisonnement reste valable avec un état initial indépendant des arrivées et services futurs.

### Q23
#### Solution

**IV.3.a.** Fixons $z\ge0$, $h>0$. Posons $I_k=[kh,(k+1)h[$, $b_k=P(A_n\in I_k)$ et $B_k=\{U_n\le z,\ A_n\in I_k\}$. Alors $b_k=e^{-\lambda kh}(1-e^{-\lambda h})$. Pour $z\ge0$, la condition $U_n\le z$ équivaut à $W_{n-1}\le z+A_n$. Par encadrement sur $I_k$ et indépendance,
$$b_kG_{n-1}(z+kh)\le P(B_k)\le b_kG_{n-1}(z+(k+1)h).$$
Notons $K(s)=\lambda e^{-\lambda s}G_{n-1}(z+s)$. Sur $I_{k+1}$, le facteur $G_{n-1}(z+s)$ est au moins $G_{n-1}(z+(k+1)h)$. Comme $b_k=e^{\lambda h}b_{k+1}$,
$$\boxed{P(B_k)\le e^{\lambda h}\int_{(k+1)h}^{(k+2)h}K(s)\,ds.}$$

### Q24
#### Solution

**IV.3.b.** Pour $k\ge1$, sur $I_{k-1}$ on a $G_{n-1}(z+s)\le G_{n-1}(z+kh)$. En utilisant $b_k=e^{-\lambda h}b_{k-1}$ et la minoration précédente, on obtient
$$\boxed{P(B_k)\ge e^{-\lambda h}\int_{(k-1)h}^{kh}K(s)\,ds.}$$

### Q25
#### Solution

**IV.3.c.** Les $B_k$ sont disjoints et leur réunion est $\{U_n\le z\}$ à un événement négligeable près. On somme les majorations pour $k\ge0$ et les minorations pour $k\ge1$, en utilisant $P(B_0)\ge0$. Il vient
$$\boxed{e^{-\lambda h}\int_0^\infty K(s)\,ds
\le F_n(z)\le e^{\lambda h}\int_h^\infty K(s)\,ds.}$$

### Q26
#### Solution

**IV.4.** Puisque $0\le K(s)\le\lambda e^{-\lambda s}$, l’intégrale de $K$ sur $[0,h]$ tend vers zéro avec $h$. Les deux bornes précédentes ont donc la même limite lorsque $h\downarrow0$ :
$$\boxed{F_n(z)=\int_0^\infty \lambda e^{-\lambda s}G_{n-1}(z+s)\,ds.}$$
Pour la relation de service, $W_n=U_n+S_n$ avec $S_n$ indépendant de l’attente $U_n$. La convolution fait donc intervenir $F_n(z-s)$ sous l’intégrale de $0$ à $z$ contre $\mu e^{-\mu s}\,ds$. L’indice lu $n-1$ dans la seconde relation de l’extrait est sans effet en régime permanent.

### Q27
#### Solution

**IV.5.a.** Désormais $F_n=F$ et $G_n=G$. Le changement de variable $t=z+s$ dans IV.4 donne
$$F(z)=\lambda e^{\lambda z}\int_z^\infty e^{-\lambda t}G(t)\,dt.$$
Ainsi
$$\boxed{F(z)=\lambda e^{\lambda z}\left(\int_0^\infty e^{-\lambda t}G(t)\,dt-\int_0^z e^{-\lambda t}G(t)\,dt\right).}$$

### Q28
#### Solution

**IV.5.b.** En $z=0$, il vient $F(0)=\lambda L(G)(\lambda)$. Après multiplication de la formule de IV.5.a par $e^{-\lambda z}$, on obtient
$$\boxed{e^{-\lambda z}F(z)=F(0)-\lambda\int_0^z e^{-\lambda t}G(t)\,dt.}$$

### Q29
#### Solution

**IV.6.a.** Posons $H(z)=\int_0^z e^{-\lambda t}G(t)\,dt$. L’intégrande est continu sur $[0,+\infty[$. Ainsi $H$ est de classe $\mathcal C^1$, de dérivée $H'(z)=e^{-\lambda z}G(z)\ge0$. Elle est croissante et bornée par $1/\lambda$ puisque $0\le G\le1$. On a $H(0)=0$ ; les questions I.3 et I.2.c donnent, pour $p>0$,
$$\boxed{pL(H)(p)=L(G)(p+\lambda).}$$

### Q30
#### Solution

**IV.6.b.** Prenons la transformée de l’identité de IV.5.b en un point $s>0$. D’après IV.6.a,
$$L(F)(s+\lambda)=\frac{F(0)}s-\frac{\lambda}{s}L(G)(s+\lambda).$$
En posant $p=s+\lambda$, on obtient, pour $p>\lambda$,
$$\boxed{L(F)(p)=\frac{F(0)}{p-\lambda}-\frac{\lambda}{p-\lambda}L(G)(p).}$$

### Q31
#### Solution

**IV.7.** La relation de service en régime permanent, avec $t=z-s$, s’écrit
$$G(z)=\mu e^{-\mu z}\int_0^z e^{\mu t}F(t)\,dt.$$
Ainsi $G(0)=0$ et, par continuité de $F$ sur la demi-droite, $G$ est de classe $\mathcal C^1$ sur celle-ci. Elle est croissante et bornée comme fonction de répartition. La dérivation donne
$$\boxed{G'(z)=-\mu G(z)+\mu F(z).}$$
Par I.3, $L(G')(p)=pL(G)(p)$. En transformant l’identité différentielle, on obtient, pour $p>0$,
$$\boxed{L(G)(p)=\frac{\mu}{p+\mu}L(F)(p).}$$

### Q32
#### Solution

**IV.8.a.** Pour $p>\lambda$, substituons IV.7 dans IV.6.b et multiplions par $(p-\lambda)(p+\mu)$. Il vient
$$\bigl((p-\lambda)(p+\mu)+\lambda\mu\bigr)L(F)(p)=(p+\mu)F(0).$$
Le facteur de gauche vaut $p(p+\mu-\lambda)$. La décomposition en éléments simples donne
$$\boxed{L(F)(p)=\frac{F(0)}{\mu-\lambda}
\left(\frac{\mu}{p}-\frac{\lambda}{p+\mu-\lambda}\right).}$$

### Q33
#### Solution

**IV.8.b.** Le membre de droite est, par I.2.b, la transformée de la fonction continue bornée $z\mapsto F(0)(\mu-\lambda e^{-(\mu-\lambda)z})/(\mu-\lambda)$, car $\mu>\lambda$. L’égalité des transformées pour $p>\lambda$ suffit par III.4.c. Ainsi, pour tout $z\ge0$,
$$\boxed{F(z)=\frac{F(0)}{\mu-\lambda}\left(\mu-\lambda e^{-(\mu-\lambda)z}\right).}$$

### Q34
#### Solution

**IV.8.c.** L’attente est une variable aléatoire réelle. Les événements $\{U_n\le m\}$ croissent vers $\Omega$ quand l’entier $m$ tend vers l’infini ; ainsi $F$ tend vers $1$ en $+\infty$. La formule précédente impose $F(0)=(\mu-\lambda)/\mu$. Il en résulte
$$\boxed{F(z)=1-\frac{\lambda}{\mu}e^{-(\mu-\lambda)z}\qquad(z\ge0).}$$
Pour $z<0$, $F(z)=0$.

### Q35
#### Solution

**IV.9.a.** En utilisant IV.7 et IV.8, on obtient pour $p>\lambda$
$$L(G)(p)=\frac{\mu-\lambda}{p(p+\mu-\lambda)}
=\frac1p-\frac{1}{p+\mu-\lambda}.$$
Par III.4.c, on a donc $G(z)=1-e^{-(\mu-\lambda)z}$ pour $z\ge0$. Comme $W_n\ge0$,
$$\boxed{W_n\ \text{suit la loi exponentielle de paramètre }\mu-\lambda.}$$

### Q36
#### Solution

**IV.9.b.** Les nouveaux taux sont $2\lambda$ et $2\mu$. Le nouveau temps moyen de présence est
$$\boxed{\frac{1}{2(\mu-\lambda)},}$$
soit **la moitié** de l’ancien. La probabilité d’être servi immédiatement est la masse en zéro de l’attente. Elle est **inchangée**, de valeur
$$\boxed{P(U_n=0)=1-\frac{\lambda}{\mu}.}$$

## Bilan

La concentration de $S_n/n$ fournit une formule d’inversion ponctuelle : connaître $L(f)$ sur une demi-droite suffit pour identifier $f$ continue bornée. En régime permanent, le temps de présence est exponentiel de taux $\mu-\lambda$, tandis que le temps d’attente a une masse $1-\lambda/\mu$ en zéro.

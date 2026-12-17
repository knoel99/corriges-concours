# X P prime — Première composition de mathématiques 1992 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures étudie la solution d'une équation différentielle du premier ordre dont le coefficient de la dérivée s'annule en zéro. Les parties I et II construisent cette solution sous forme intégrale et établissent qu'elle est non rationnelle. La partie III introduit les polynômes qui expriment ses dérivées. La partie IV en déduit une approximation rationnelle uniforme de $f=g/x$. La partie V établit une identité polynomiale qui prouve que les fractions obtenues sont irréductibles.

## Partie I

### Q1

#### Solution

**a)** Pour $x,t\geq0$, le noyau de l'intégrale qui définit $f$ est

$$\varphi(x,t)=\frac{e^{-t}}{1+xt}$$

$$f(x)=\int_0^{+\infty}\varphi(x,t)\,\mathrm dt$$

Pour $n\geq0$, la dérivation successive de $(1+xt)^{-1}$ donne

$$\boxed{\frac{\partial^n\varphi}{\partial x^n}(x,t)=(-1)^n n!\frac{t^ne^{-t}}{(1+xt)^{n+1}}}$$

La valeur absolue est majorée par $n!t^ne^{-t}$, qui est intégrable sur $[0,+\infty[$ par décroissance exponentielle à l'infini. Les intégrales demandées convergent donc absolument. Par intégrations par parties successives, le terme de bord en $+\infty$ étant nul à chaque étape, on obtient les moments

$$\int_0^{+\infty}t^ne^{-t}\,\mathrm dt=n!$$

**b)** Par la formule de dérivation sous l'intégrale admise dans l'énoncé, $f'(x)<0$ car la dérivée de l'intégrande est strictement négative pour $t>0$. Ainsi **$f$ est strictement décroissante** sur $[0,+\infty[$. Les moments d'ordres zéro et un donnent

$$\boxed{f(0)=1}$$

$$\boxed{f'(0)=-1}$$

Pour tout $t>0$, $\varphi(x,t)$ tend vers zéro quand $x$ tend vers $+\infty$. Comme $0\leq\varphi(x,t)\leq e^{-t}$, le théorème de convergence dominée donne

$$\boxed{\lim_{x\to+\infty} f(x)=0}$$

### Q2

#### Solution

**a)** Sur $]0,+\infty[$, on divise $x^2y'+y=x$ par $x^2$ et on multiplie par le facteur intégrant $e^{-1/x}$. On obtient

$$(e^{-1/x}y(x))'=\frac{e^{-1/x}}{x}$$

L'intégrale issue de zéro converge, par le changement de variable $s=1/u$. Les solutions sont donc, pour $C\in\mathbb R$,

$$\boxed{y(x)=e^{1/x}\left(C+\int_0^x \frac{e^{-1/u}}{u}\,\mathrm du\right)}$$

Le changement de variable précédent, suivi de $s=t+1/x$, donne

$$e^{1/x}\int_0^x \frac{e^{-1/u}}{u}\,\mathrm du=e^{1/x}\int_{1/x}^{+\infty}\frac{e^{-s}}{s}\,\mathrm ds$$

$$e^{1/x}\int_{1/x}^{+\infty}\frac{e^{-s}}{s}\,\mathrm ds=\int_0^{+\infty}\frac{e^{-t}}{t+1/x}\,\mathrm dt$$

La dernière intégrale vaut $xf(x)$ et tend vers zéro quand $x\to0^+$ puisque $0<f(x)\leq 1$. Comme $e^{1/x}$ tend vers $+\infty$ au même bord, la condition de limite impose $C=0$. **L'unique solution cherchée est $g(x)=xf(x)$.** Cette formule prolonge $g$ en une fonction de classe $\mathcal C^\infty$ sur $[0,+\infty[$, avec les dérivées à droite en zéro.

**b)** Pour $0\leq t\leq1$, on a $e^{-t}\geq e^{-1}$. L'intégrande étant positif, on en déduit

$$g(x)\geq e^{-1}\int_0^1\frac{\mathrm dt}{t+1/x}$$

$$e^{-1}\int_0^1\frac{\mathrm dt}{t+1/x}=e^{-1}\log(1+x)$$

Par conséquent,

$$\boxed{\lim_{x\to+\infty}g(x)=+\infty}$$

## Partie II

### Q3

#### Solution

Si $g$ coïncidait avec un polynôme $P$, l'équation donnerait l'identité $X^2P'+P=X$. Si $P$ est de degré $d\geq1$, le membre de gauche est de degré $d+1$, car le terme dominant de $X^2P'$ ne peut être compensé par $P$. Si $P$ est constant, le membre de gauche est constant. Dans les deux cas, on contredit le degré du membre de droite. **La fonction $g$ n'est pas polynomiale.**

### Q4

#### Solution

**a)** On substitue $P/Q$ dans l'équation et on multiplie par $Q^2$. L'égalité obtenue sur un intervalle où $Q$ ne s'annule pas donne l'identité polynomiale

$$\boxed{(X^2P'+P-XQ)Q=X^2Q'P}$$

Comme $P$ et $Q$ sont premiers entre eux, le lemme de Gauss donne $Q\mid X^2Q'$. Il existe donc $A\in\mathbb R[X]$ tel que

$$\boxed{X^2Q'=AQ}$$

On substitue dans la première identité et on simplifie par $Q$.

$$\boxed{X^2P'+P-XQ=AP}$$

**b)** Posons $d=\deg Q\geq1$. Le degré de $X^2Q'$ est $d+1$ et son coefficient dominant vaut $d$ fois celui de $Q$. Ainsi $\deg A=1$ et le coefficient de $X$ dans $A$ vaut $d$. Écrivons $Q=X^mR$ avec $R(0)\neq0$. Après simplification par $X^m$, l'identité $X^2Q'=AQ$ donne

$$mXR+X^2R'=AR$$

En évaluant en zéro, on obtient $\boxed{A(0)=0}$. Donc $A=dX$.

**c)** On en déduit

$$XR'=(d-m)R$$

En zéro, comme $R(0)\neq0$, on a $d=m$. Le polynôme $R$ est donc constant. Ainsi $\boxed{Q=qX^d}$, avec $q\neq0$. L'identité $X^2P'+P-XQ=AP$ donne alors $P(0)=0$, ce qui contredit la coprimalité de $P$ et $Q$. Le cas d'un dénominateur constant a été exclu en Q3. **La fonction $g$ n'est pas rationnelle.** L'argument algébrique s'applique dès que $g$ coïncide avec un quotient sur un intervalle ouvert non vide de $]0,+\infty[$.

## Partie III

### Q5

#### Solution

La relation à établir est, sur $]0,+\infty[$,

$$g^{(k+1)}(x)=(-1)^{k+1}\frac{M_k(x)g(x)-xN_k(x)}{x^{2k+2}}$$

L'équation différentielle fournit le rang zéro, avec $M_0=1$ et $N_0=1$. Pour $k\geq 1$, on dérive la relation du rang $k-1$ et on remplace $x^2g'$ par $x-g$. Après réduction au dénominateur $x^{2k+2}$, le coefficient de $g(x)$ et le terme indépendant de $g(x)$ donnent

$$\boxed{M_k=(1+2kX)M_{k-1}-X^2M'_{k-1}}$$

$$\boxed{N_k=M_{k-1}+(2k-1)XN_{k-1}-X^2N'_{k-1}}$$

Ces formules définissent par récurrence deux polynômes au rang $k$ et établissent l'existence. Si deux couples conviennent au même rang, leurs différences vérifient $\Delta M(x)g(x)=x\Delta N(x)$. Si $\Delta M$ est non nul, cette égalité exprime $g$ comme un quotient sur un intervalle où $\Delta M$ ne s'annule pas, ce que Q4 exclut. Ainsi $\Delta M=0$, puis $\Delta N=0$. **Le couple est unique.**

### Q6

#### Solution

Notons $a_{k,j}$ le coefficient de $X^j$ dans $M_k$. La récurrence de Q5 montre que $\deg M_k\leq k$ et, avec des coefficients nuls hors de leur plage,

$$a_{k,j}=a_{k-1,j}+(2k+1-j)a_{k-1,j-1}$$

Pour $0\leq j\leq k$, posons

$$b_{k,j}=\frac{k!(k+1)!}{(k+1-j)!(k-j)!j!}$$

Le rang zéro donne $b_{0,0}=1$. Pour $k\geq1$, les quotients de coefficients, avec la même convention de nullité hors plage, valent

$$\frac{b_{k-1,j}}{b_{k,j}}=\frac{(k+1-j)(k-j)}{k(k+1)}$$

$$\frac{b_{k-1,j-1}}{b_{k,j}}=\frac{j}{k(k+1)}$$

Or $(k+1-j)(k-j)+(2k+1-j)j=k(k+1)$. Ces coefficients vérifient donc la récurrence et la condition initiale, d'où

$$\boxed{M_k(X)=\sum_{j=0}^k\frac{k!(k+1)!}{(k+1-j)!(k-j)!j!}X^j}$$

De plus, le second quotient donne $j b_{k,j}=k(k+1)b_{k-1,j-1}$ pour $1\leq j\leq k$. En dérivant terme à terme, on obtient

$$\boxed{M'_k=k(k+1)M_{k-1}}$$

En particulier, $M_k(0)=1$ et le coefficient dominant de $M_k$ est $(k+1)!$.

### Q7

#### Solution

Le résultat vaut au rang zéro puisque $N_0=1$. Si $N_{k-1}$ est de degré $k-1$ et de coefficient dominant $b$, les termes $(2k-1)XN_{k-1}$ et $-X^2N'_{k-1}$ apportent ensemble $kb$ au coefficient de $X^k$. Le terme $M_{k-1}$ est de degré $k-1$, et aucun terme n'a un degré supérieur à $k$. Comme $kb\neq0$, une récurrence donne

$$\boxed{\deg N_k=k}$$

**Le terme dominant de $N_k$ est $k!X^k$.**

## Partie IV

### Q8

#### Solution

**a)** Pour $k\geq0$ et $x,t\geq0$, l'intégrande est positif et vérifie

$$\frac{t^ke^{-t}}{(1+xt)^{k+2}}\leq t^ke^{-t}$$

Le majorant est intégrable d'après Q1. **L'intégrale suivante converge.**

$$G_k(x)=\int_0^{+\infty}\frac{t^ke^{-t}}{(1+xt)^{k+2}}\,\mathrm dt$$

La même domination donne la continuité de $G_k$ sur $[0,+\infty[$, et $G_k(0)=k!$.

**b)** Le changement de variable $u=t/(1+t)$ fait croître $u$ de zéro à un. Comme $\mathrm du=\mathrm dt/(1+t)^2$, on a

$$\int_0^{+\infty}\frac{t^k}{(1+t)^{k+2}}\,\mathrm dt=\int_0^1 u^k\,\mathrm du$$

$$\boxed{\int_0^{+\infty}\frac{t^k}{(1+t)^{k+2}}\,\mathrm dt=\frac1{k+1}}$$

**c)** Pour $x>0$, le changement de variable $u=xt$ donne

$$x^{k+1}G_k(x)=\int_0^{+\infty}\frac{u^ke^{-u/x}}{(1+u)^{k+2}}\,\mathrm du$$

En majorant $e^{-u/x}$ par $1$, on obtient la borne suivante, valable aussi en $x=0$ où le produit s'annule.

$$\boxed{x^{k+1}G_k(x)\leq\frac1{k+1}}$$

Le produit est positif, donc **la convergence vers zéro est uniforme sur $[0,+\infty[$.**

### Q9

#### Solution

D'après $g=xf$, la formule de Leibniz donne $g^{(k)}(x)=xf^{(k)}(x)+kf^{(k-1)}(x)$ pour $k\geq1$. En utilisant Q1 et la dérivation sous l'intégrale, on obtient

$$g^{(k)}(x)=(-1)^{k-1}k!\int_0^{+\infty}\frac{t^{k-1}e^{-t}\bigl((1+xt)-xt\bigr)}{(1+xt)^{k+1}}\,\mathrm dt$$

$$\boxed{g^{(k)}(x)=(-1)^{k-1}k!G_{k-1}(x)}$$

Pour $x>0$, la relation de Q5, dans laquelle $g(x)=xf(x)$, donne

$$N_k(x)-M_k(x)f(x)=(-1)^k x^{2k+1}g^{(k+1)}(x)$$

La première formule, appliquée au rang $k+1$, fournit alors

$$\boxed{N_k(x)-M_k(x)f(x)=(k+1)!x^{2k+1}G_k(x)}$$

Les deux membres étant continus en zéro, la seconde égalité s'y prolonge. Elle vaut aussi pour $k=0$.

### Q10

#### Solution

Tous les coefficients de $M_k$ sont positifs, donc $M_k(x)>0$ sur $[0,+\infty[$ et $M_k(x)\geq(k+1)!x^k$ pour $x>0$. Par Q9, l'écart est positif et vérifie, pour $x>0$,

$$\frac{N_k(x)}{M_k(x)}-f(x)\leq x^{k+1}G_k(x)$$

En zéro, l'écart est nul par Q9. Avec Q8, on obtient

$$\boxed{\sup_{x\geq0}\left|\frac{N_k(x)}{M_k(x)}-f(x)\right|\leq\frac1{k+1}}$$

**La suite $N_k/M_k$ converge uniformément vers $f$ sur $[0,+\infty[$.**

## Partie V

### Q11

#### Solution

Pour $k\geq1$, on dérive $k+1$ fois l'équation $x^2g'+g=x$. Dans le terme produit, seules les dérivées d'ordre zéro, un et deux de $x^2$ subsistent par la formule de Leibniz. Le membre de droite s'annule, d'où

$$x^2g^{(k+2)}(x)+\bigl(1+2(k+1)x\bigr)g^{(k+1)}(x)+k(k+1)g^{(k)}(x)=0$$

$$\boxed{\alpha_k=k(k+1)}$$

$$\boxed{\beta_k=2(k+1)}$$

### Q12

#### Solution

Pour $k\geq1$, on considère

$$H(x)=\frac{N_{k-1}(x)M_k(x)-M_{k-1}(x)N_k(x)}{x^{2k-1}}$$

D'après Q5 et $g(x)=xf(x)$, pour $j\geq0$ et $x>0$,

$$N_j(x)=M_j(x)f(x)+(-1)^j x^{2j+1}g^{(j+1)}(x)$$

En substituant cette expression pour $j=k-1$ et $j=k$, les termes en $f$ s'éliminent.

$$H(x)=(-1)^{k-1}\bigl(M_k(x)g^{(k)}(x)+x^2M_{k-1}(x)g^{(k+1)}(x)\bigr)$$

Dérivons cette expression, puis éliminons $x^2g^{(k+2)}$ par Q11. À un facteur $(-1)^{k-1}$ près, le coefficient de $g^{(k)}$ est $M'_k-k(k+1)M_{k-1}$, nul d'après Q6. Celui de $g^{(k+1)}$ est $M_k-(1+2kx)M_{k-1}+x^2M'_{k-1}$, nul d'après Q5. Ainsi $H$ est constante sur $]0,+\infty[$.

Lorsque $x\to0^+$, le terme contenant $x^2$ tend vers zéro, car $g^{(k+1)}$ se prolonge continûment en zéro. On a $M_k(0)=1$ et, par Q8 et Q9, $g^{(k)}(0)=(-1)^{k-1}k!(k-1)!$. Il vient

$$\boxed{H(x)=k!(k-1)!}$$

### Q13

#### Solution

Pour $k\geq1$, l'identité de Q12 vaut dans $\mathbb R[X]$, car elle vaut en tout $x>0$.

$$N_{k-1}M_k-M_{k-1}N_k=k!(k-1)!X^{2k-1}$$

Tout diviseur commun de $M_k$ et $N_k$ divise ce monôme. Comme $M_k(0)=1$, le polynôme $X$ ne divise pas $M_k$. Tout diviseur commun est donc constant. Le cas $k=0$ résulte de $M_0=N_0=1$. **Pour tout $k\geq0$, le PGCD unitaire de $M_k$ et $N_k$ vaut $1$.**

## Bilan

La solution normalisée de l'équation est $g=xf$, avec $f$ définie par intégrale. La fonction $g$ n'est pas rationnelle. Les fractions irréductibles $N_k/M_k$ approchent néanmoins $f$ sur tout $[0,+\infty[$, avec un écart uniforme d'au plus $1/(k+1)$.

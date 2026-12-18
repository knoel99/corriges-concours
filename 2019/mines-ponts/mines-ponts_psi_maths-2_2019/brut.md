# Mines-Ponts PSI — Maths 2 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Opus 5.5 | max · standard | 18/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b38e9dfd5d68572cb096e794ff596ce7d4a2e85e#diff-906e08999034d3612503f4cb9ebde2130e9c56ea861b608492cae4cea454040b) |

## Présentation du sujet

Problème de 22 questions à traiter en 3 heures sans calculatrice : **le problème des moments** — une densité de probabilité $f$ sur un intervalle $I$ est-elle déterminée par la suite de ses moments $m_n(f)=\int_I x^n f(x)\,dx$ ?

- **Partie I** : calcul des moments de densités usuelles (exponentielle, gaussienne) et exemple de moment d'ordre 1 non fini ;
- **Partie II** : polynômes de Bernstein et théorème de Stone-Weierstrass sur $[0,1]$ (toute fonction continue y est limite uniforme de polynômes), via les trois premiers moments de la loi binomiale ;
- **Partie III** : réponse **oui** sur $I=[0,1]$ ;
- **Partie IV** : transformée de Fourier de la gaussienne, $\widehat{\varphi}(\xi)=e^{-\xi^2/2}$, obtenue par une équation différentielle ;
- **Partie V** : réponse **non** sur $I=[0,+\infty[$ — une infinité non dénombrable de densités distinctes de mêmes moments (densité log-normale perturbée par $\alpha\sin(2\pi\ln x)$).

Notions mobilisées : intégration et changement de variable, croissance comparée, sommes binomiales, continuité uniforme, convergence uniforme et passage à la limite sous l'intégrale, continuité et dérivation sous le signe somme, intégration par parties, équations différentielles linéaires du premier ordre, partie imaginaire d'un complexe.

## Partie I — Quelques exemples

### Q1
#### Solution

$g$ est continue et positive sur $[0,+\infty[$ et
$$\int_0^{+\infty} e^{-x}\,dx = 1,$$
donc $g$ est une densité sur $[0,+\infty[$.

Pour $n\in\mathbb N$, la fonction $x\mapsto x^n e^{-x}$ est continue sur $[0,+\infty[$ et vérifie $x^n e^{-x}=O(x^{-2})$ en $+\infty$ (l'exponentielle l'emporte sur toute puissance) : $x^n g(x)$ est intégrable sur $[0,+\infty[$. Tous les moments de $g$ sont finis.

Posons $I_n=\int_0^{+\infty} x^n e^{-x}\,dx$ ; on a $I_0=1$. Pour $n\ge 1$, une intégration par parties donne
$$I_n = \left[-x^n e^{-x}\right]_0^{+\infty} + n\int_0^{+\infty} x^{n-1}e^{-x}\,dx,$$
le terme de bord étant nul, donc $I_n=nI_{n-1}$. Par récurrence,
$$\boxed{m_n(g)=I_n=n!}$$

### Q2
#### Solution

Soit $n\in\mathbb N$. La fonction $x\mapsto |x|^n\varphi(x)$ est continue sur $\mathbb R$ ; au voisinage de $\pm\infty$, on a $x^{n+2}e^{-x^2/2}\to 0$, donc $|x|^n\varphi(x)=O(x^{-2})$, ce qui assure l'intégrabilité sur $\mathbb R$. **Tous les moments de $\varphi$ sont finis.**

### Q3
#### Solution

La fonction $x\mapsto x^{2p+1}\varphi(x)$ est impaire et intégrable sur $\mathbb R$ d'après Q2. Son intégrale sur l'intervalle symétrique $\mathbb R$ est nulle :
$$\boxed{m_{2p+1}(\varphi)=0}$$

### Q4
#### Solution

Posons $I_{2p}=m_{2p}(\varphi)=\frac{1}{\sqrt{2\pi}}\int_{\mathbb R}x^{2p}e^{-x^2/2}\,dx$. On a $I_0=\int_{\mathbb R}\varphi=1$. Pour $p\ge 1$, l'intégration par parties avec $u=x^{2p-1}$ et $dv=xe^{-x^2/2}dx$ (soit $v=-e^{-x^2/2}$) donne, les termes de bord étant nuls,
$$I_{2p}=(2p-1)\,I_{2p-2}$$
D'où $I_{2p}=(2p-1)(2p-3)\cdots 3\cdot 1$, soit
$$\boxed{m_{2p}(\varphi)=(2p-1)!!=\frac{(2p)!}{2^p\,p!}}$$

### Q5
#### Solution

Prenons la densité de Cauchy
$$f(x)=\frac{1}{\pi(1+x^2)}$$
sur $\mathbb R$ : elle est continue, positive, et $\int_{\mathbb R}f=\frac{1}{\pi}[\arctan x]_{-\infty}^{+\infty}=1$.

Mais
$$\int_{\mathbb R}|x|f(x)\,dx=\frac{2}{\pi}\int_0^{+\infty}\frac{x}{1+x^2}\,dx=+\infty$$
car $\frac{x}{1+x^2}\sim\frac{1}{x}$ en $+\infty$. **Le moment d'ordre 1 de $f$ n'est pas fini.**

## Partie II — Théorème de Stone-Weierstrass

### Q6
#### Solution

Par la formule du binôme de Newton,
$$\sum_{k=0}^n \binom{n}{k}x^k(1-x)^{n-k}=(x+1-x)^n=1$$

### Q7
#### Solution

Pour $k\ge 1$, $k\binom{n}{k}=n\binom{n-1}{k-1}$. Donc, avec $j=k-1$,
$$\sum_{k=0}^n k\binom{n}{k}x^k(1-x)^{n-k}=nx\sum_{j=0}^{n-1}\binom{n-1}{j}x^j(1-x)^{n-1-j}$$
et par Q6 appliqué à l'exposant $n-1$ (pour $n\ge 1$ ; si $n=0$, les deux membres sont nuls),
$$\sum_{k=0}^n k\binom{n}{k}x^k(1-x)^{n-k}=nx$$

### Q8
#### Solution

Pour $k\ge 2$, $k(k-1)\binom{n}{k}=n(n-1)\binom{n-2}{k-2}$, et $k\binom{n}{k}=n\binom{n-1}{k-1}$, donc
$$k^2\binom{n}{k}=n(n-1)\binom{n-2}{k-2}+n\binom{n-1}{k-1}$$
En sommant et en appliquant Q6 à l'exposant $n-2$ (pour $n\ge 2$ ; si $n\le 1$, les termes en $n(n-1)$ sont nuls) et Q7 :
$$\sum_{k=0}^n k^2\binom{n}{k}x^k(1-x)^{n-k}=n(n-1)x^2+nx$$

### Q9
#### Solution

En développant $(k-nx)^2$ et en utilisant Q6, Q7 et Q8, il vient
$$\sum_{k=0}^n (k-nx)^2\binom{n}{k}x^k(1-x)^{n-k}=nx(1-x)$$
Or $x(1-x)\le \frac14$ sur $[0,1]$ (maximum atteint en $x=\frac12$), donc
$$\sum_{k=0}^n (k-nx)^2\binom{n}{k}x^k(1-x)^{n-k}\le \frac{n}{4}$$
La constante $C=\frac14$ convient.

### Q10
#### Solution

Notons $p_k=\binom{n}{k}x^k(1-x)^{n-k}$. D'après Q6, $f(x)=\sum_{k=0}^n p_k f(x)$, donc
$$B_n(x)-f(x)=\sum_{k=0}^n p_k\left(f\left(\frac{k}{n}\right)-f(x)\right)$$
En coupant la somme sur $X$ et $Y$ : pour $k\in X$, $|k/n-x|<\alpha$ donc $|f(k/n)-f(x)|<\varepsilon$ d'après (2) ; pour $k\in Y$, $|f(k/n)-f(x)|\le 2\|f\|_\infty$. Ainsi
$$|B_n(x)-f(x)|\le \varepsilon\sum_{k\in X}p_k+2\|f\|_\infty\sum_{k\in Y}p_k$$
et comme $\sum_{k\in X}p_k\le 1$,
$$|B_n(x)-f(x)|\le \varepsilon+2\|f\|_\infty\sum_{k\in Y}\binom{n}{k}x^k(1-x)^{n-k}$$

### Q11
#### Solution

Soit $\varepsilon>0$ et soit $\alpha>0$ donné par (2). Pour $k\in Y$, $|k/n-x|\ge\alpha$ équivaut à $(k-nx)^2\ge n^2\alpha^2$, donc
$$\sum_{k\in Y}p_k\le \frac{1}{n^2\alpha^2}\sum_{k\in Y}(k-nx)^2p_k$$
D'après Q9, pour tout $x\in[0,1]$,
$$\sum_{k\in Y}\binom{n}{k}x^k(1-x)^{n-k}\le \frac{1}{4n\alpha^2}$$
En reportant dans Q10 :
$$|B_n(x)-f(x)|\le \varepsilon+\frac{\|f\|_\infty}{2n\alpha^2}$$
Pour $n\ge \frac{\|f\|_\infty}{2\varepsilon\alpha^2}$ (si $\|f\|_\infty>0$ ; si $f\equiv 0$, le résultat est trivial), on obtient
$$\boxed{\|B_n-f\|_\infty\le 2\varepsilon}$$

## Partie III — Le problème des moments sur [0, 1]

### Q12
#### Solution

Soit $P(X)=\sum_{k=0}^d a_k X^k$. Par linéarité de l'intégrale,
$$\int_0^1 (f(x)-g(x))P(x)\,dx=\sum_{k=0}^d a_k\big(m_k(f)-m_k(g)\big)$$
et chaque $m_k(f)-m_k(g)=0$ par hypothèse, donc
$$\int_0^1 (f(x)-g(x))P(x)\,dx=0$$

### Q13
#### Solution

Posons $h=f-g$, continue sur $[0,1]$, et rappelons que $P_n\to h$ uniformément sur $[0,1]$. Alors
$$\left|\int_0^1 h(x)P_n(x)\,dx-\int_0^1 h(x)^2\,dx\right|\le \int_0^1 |h(x)|\,|P_n(x)-h(x)|\,dx\le \|h\|_\infty\,\|P_n-h\|_\infty$$
Le membre de droite tend vers 0 quand $n\to+\infty$, donc
$$\lim_{n\to+\infty}\int_0^1 (f(x)-g(x))P_n(x)\,dx=\int_0^1 (f(x)-g(x))^2\,dx$$

### Q14
#### Solution

D'après Q12, $\int_0^1(f-g)P_n=0$ pour tout $n$ ; en passant à la limite (Q13),
$$\int_0^1 (f(x)-g(x))^2\,dx=0$$
Or $(f-g)^2$ est continue et positive sur $[0,1]$ : d'intégrale nulle, elle est identiquement nulle. **Donc $f=g$ sur $[0,1]$.**

## Partie IV — Transformée de Fourier de la densité gaussienne

### Q15
#### Solution

Pour tout $\xi\in\mathbb R$, $|e^{it\xi}\varphi(t)|=\varphi(t)$ avec $\varphi\in L^1(\mathbb R)$ (masse 1), donc $\widehat{\varphi}(\xi)=\int_{\mathbb R}e^{it\xi}\varphi(t)\,dt$ est bien définie.

Continuité : pour $h\in\mathbb R$,
$$|\widehat{\varphi}(\xi+h)-\widehat{\varphi}(\xi)|\le \int_{\mathbb R}|e^{ith}-1|\,\varphi(t)\,dt$$
Le membre de droite tend vers 0 quand $h\to 0$ par convergence dominée (l'intégrande tend simplement vers 0 et est dominé par $2\varphi$, intégrable et indépendante de $h$). **$\widehat{\varphi}$ est continue sur $\mathbb R$.**

### Q16
#### Solution

Posons $F(t,\xi)=e^{it\xi}\varphi(t)$. Pour tout $\xi$, $t\mapsto F(t,\xi)$ est intégrable sur $\mathbb R$ (Q15) ; pour tout $t$, $\xi\mapsto F(t,\xi)$ est de classe $C^1$, de dérivée $\frac{\partial F}{\partial\xi}(t,\xi)=it\,e^{it\xi}\varphi(t)$, continue en $t$ ; enfin $\left|\frac{\partial F}{\partial\xi}(t,\xi)\right|=|t|\varphi(t)$, majorant indépendant de $\xi$ et intégrable sur $\mathbb R$ d'après Q2. Le théorème de dérivation sous le signe somme donne : $\widehat{\varphi}$ est de classe $C^1$ sur $\mathbb R$ et
$$\widehat{\varphi}\, '(\xi)=\frac{1}{\sqrt{2\pi}}\int_{\mathbb R} it\,e^{it\xi}e^{-t^2/2}\,dt$$
(la continuité de $\widehat{\varphi}\, '$ se prouve comme en Q15, avec la domination $|t|\varphi(t)$).

### Q17
#### Solution

On a $(e^{-t^2/2})'=-te^{-t^2/2}$, donc $it e^{-t^2/2}=-i(e^{-t^2/2})'$. Par intégration par parties sur $[-A,A]$ :
$$\int_{-A}^A e^{it\xi}\,(-i)\,(e^{-t^2/2})'\,dt=\left[-i\,e^{it\xi}e^{-t^2/2}\right]_{-A}^A-\xi\int_{-A}^A e^{it\xi}e^{-t^2/2}\,dt$$
Quand $A\to+\infty$, le terme de bord tend vers 0 (il est majoré en module par $2e^{-A^2/2}$), d'où, avec Q16,
$$\widehat{\varphi}\, '(\xi)=-\xi\,\widehat{\varphi}(\xi)$$
**L'équation différentielle linéaire du premier ordre est**
$$\widehat{\varphi}\, '(\xi)+\xi\,\widehat{\varphi}(\xi)=0$$

### Q18
#### Solution

De Q17,
$$\left(e^{\xi^2/2}\widehat{\varphi}(\xi)\right)'=e^{\xi^2/2}\left(\widehat{\varphi}\, '(\xi)+\xi\,\widehat{\varphi}(\xi)\right)=0$$
donc $\widehat{\varphi}(\xi)=\widehat{\varphi}(0)e^{-\xi^2/2}$. Or $\widehat{\varphi}(0)=\int_{\mathbb R}\varphi=1$, d'où
$$\boxed{\widehat{\varphi}(\xi)=e^{-\xi^2/2}\quad(\xi\in\mathbb R)}$$

## Partie V — Le problème des moments sur [0, +∞[

### Q19
#### Solution

Pour $x>0$, $f(x)>0$ et $f$ est continue sur $]0,+\infty[$. En $0$, avec $u=-\ln x\to+\infty$ quand $x\to 0^+$,
$$f(x)=\frac{1}{\sqrt{2\pi}}e^{u-u^2/2}\longrightarrow 0=f(0)$$
donc $f$ est continue sur $[0,+\infty[$ et positive.

Masse : par le changement de variable $u=\ln x$ ($x=e^u$, $dx=e^u\,du$, où $u\mapsto e^u$ est une bijection de classe $C^1$ strictement croissante de $\mathbb R$ sur $]0,+\infty[$ ; $f$ est donc intégrable sur $]0,+\infty[$ car $u\mapsto f(e^u)e^u=\varphi(u)$ l'est sur $\mathbb R$),
$$\int_0^{+\infty}f(x)\,dx=\int_{\mathbb R}\frac{1}{\sqrt{2\pi}}e^{-u^2/2}\,du=1$$
**$f$ est une densité sur $[0,+\infty[$** (moments finis admis par l'énoncé).

### Q20
#### Solution

L'intégrale $I_n$ existe : $|x^nf(x)\sin(2\pi\ln x)|\le x^nf(x)$, intégrable (moments de $f$ finis). Par le changement de variable $u=\ln x$ (comme en Q19),
$$I_n=\int_{\mathbb R}e^{nu}\sin(2\pi u)\,\varphi(u)\,du$$
Or $e^{nu}\sin(2\pi u)=\operatorname{Im}\!\left(e^{i(2\pi-in)u}\right)$, et $u\mapsto e^{i(2\pi-in)u}e^{-u^2/2}$ est intégrable sur $\mathbb R$ (son module $e^{nu-u^2/2}$ est un $O(u^{-2})$ en $\pm\infty$) ; la partie imaginaire passant sous l'intégrale,
$$I_n=\operatorname{Im}\left(\frac{1}{\sqrt{2\pi}}\int_{\mathbb R}e^{i(2\pi-in)u}e^{-u^2/2}\,du\right)$$
c'est-à-dire, en prolongeant $\widehat{\varphi}$ à $\mathbb C$ (admis après Q18),
$$I_n=\operatorname{Im}\,\widehat{\varphi}(2\pi-in)$$

### Q21
#### Solution

D'après Q18 prolongée à $\mathbb C$,
$$\widehat{\varphi}(2\pi-in)=e^{-(2\pi-in)^2/2}$$
Or
$$(2\pi-in)^2=4\pi^2-n^2-4i\pi n$$
donc
$$e^{-(2\pi-in)^2/2}=e^{(n^2-4\pi^2)/2}\,e^{2i\pi n}$$
Comme $n\in\mathbb N$, $e^{2i\pi n}=1$, si bien que $\widehat{\varphi}(2\pi-in)=e^{(n^2-4\pi^2)/2}\in\mathbb R$ et
$$\boxed{I_n=\operatorname{Im}\,\widehat{\varphi}(2\pi-in)=0}$$

### Q22
#### Solution

Soit $\alpha\in\,]-1,1[$. On pose $g_\alpha(0)=0$ et, pour $x>0$, $g_\alpha(x)=f(x)(1+\alpha\sin(2\pi\ln x))$. Alors :

- $g_\alpha$ est continue sur $[0,+\infty[$ : en $0$, $|g_\alpha(x)|\le(1+|\alpha|)f(x)\to 0$ ;
- $g_\alpha$ est strictement positive sur $]0,+\infty[$ car $1+\alpha\sin(2\pi\ln x)\ge 1-|\alpha|>0$ ;
- $g_\alpha$ est intégrable, majorée par $(1+|\alpha|)f$ ;
- pour tout $n\in\mathbb N$, $0\le x^ng_\alpha(x)\le(1+|\alpha|)x^nf(x)$, intégrable : tous les moments de $g_\alpha$ sont finis.

Masse :
$$\int_0^{+\infty}g_\alpha(x)\,dx=\int_0^{+\infty}f(x)\,dx+\alpha I_0=1+\alpha\cdot 0=1$$
d'après Q21. Moments : pour tout $n\in\mathbb N$,
$$\int_0^{+\infty}x^n g_\alpha(x)\,dx=m_n(f)+\alpha I_n=m_n(f)$$
**$g_\alpha$ est donc une densité sur $[0,+\infty[$, de mêmes moments que $f$.**

Si $\alpha\neq 0$, $g_\alpha\neq f$ : en $x=e^{1/4}$, $\sin(2\pi\ln x)=\sin(\pi/2)=1$ et $f(x)>0$, donc $g_\alpha(x)=(1+\alpha)f(x)\neq f(x)$. L'ensemble $]-1,1[\setminus\{0\}$ est infini non dénombrable :
$$\boxed{\forall\alpha\in\,]-1,1[\setminus\{0\},\quad g_\alpha\text{ est une densité distincte de }f\text{ et }m_n(g_\alpha)=m_n(f)\ \forall n\in\mathbb N}$$

## Bilan

- **Moments usuels** : $m_n(g)=n!$ pour $g(x)=e^{-x}$ sur $[0,+\infty[$ (récurrence $I_n=nI_{n-1}$) ; pour la gaussienne, $m_{2p+1}(\varphi)=0$ (parité) et $m_{2p}(\varphi)=(2p-1)!!=\frac{(2p)!}{2^p p!}$ (IPP) ; une densité peut avoir un moment d'ordre 1 non fini (Cauchy).
- **Stone-Weierstrass via Bernstein** : les sommes $\sum k^j p_k$ sont les moments de la loi binomiale $\mathcal B(n,x)$ ; la variance $nx(1-x)\le n/4$ contrôle la masse de $Y$ et prouve $\|B_n-f\|_\infty\to 0$.
- **Sur $[0,1]$, les moments déterminent la densité** : toute polynomiale est d'intégrale nulle contre $f-g$ ; on approche $f-g$ uniformément par des polynômes ; $\int_0^1(f-g)^2=0$ conclut par continuité et positivité.
- **Transformée de Fourier de la gaussienne** : $\widehat{\varphi}$ bien définie et $C^1$ (domination par $\varphi$ puis $|t|\varphi$), équation différentielle $\widehat{\varphi}\, '=-\xi\widehat{\varphi}$ (IPP), donc $\widehat{\varphi}(\xi)=e^{-\xi^2/2}$, prolongée à $\mathbb C$.
- **Sur $[0,+\infty[$, les moments ne déterminent pas toujours la densité** : la densité log-normale $f$ et ses perturbations $g_\alpha=f(1+\alpha\sin(2\pi\ln x))$, $\alpha\in\,]-1,1[\setminus\{0\}$, forment une infinité non dénombrable de densités distinctes ayant exactement les mêmes moments, car $I_n=\operatorname{Im}\widehat{\varphi}(2\pi-in)=0$ (réalité de $e^{2i\pi n}$).

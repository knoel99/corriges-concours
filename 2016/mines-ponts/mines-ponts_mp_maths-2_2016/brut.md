# Mines-Ponts MP — Maths 2 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/4e69696b7ea3bf5e7fcac5a98064d11b4944b130#diff-1aa40cc6a30957083e7dfb3ea9d8ae2dc1cfad6ae51b5fd7ba7e0edfbf7736ff) |

## Présentation du sujet

Problème d'analyse en quatre parties, consacré au **théorème taubérien de Hardy–Littlewood–Karamata** (Mines-Ponts MP, deuxième épreuve de mathématiques 2016, 4 h, calculatrice et ordinateur interdits).

- **Partie A** — une intégrale à paramètre : $F(x)=\int_0^{+\infty}\frac{e^{-u}}{\sqrt{u}\,(u+x)}\,du$.
  On pose aussi $K=\int_0^{+\infty}\frac{e^{-u}}{\sqrt{u}}\,du$.
  On montre que $F$ est de classe $C^1$ sur $I=]0,+\infty[$, qu'elle satisfait $xF'(x)-(x-\frac12)F(x)=-K$, puis on en déduit la valeur de $K$ (Q6 : $K=\sqrt\pi$).
- **Partie B** — deux séries de fonctions, $f(x)=\sum_{n\ge1}\frac{e^{-nx}}{\sqrt n}$ et $g(x)=\sum_{n\ge0}\sqrt n\,e^{-nx}$ : continuité sur $I$, comparaison série/intégrale, équivalents en $0$ : $f(x)\sim\sqrt{\pi/x}$ et $g(x)\sim\frac{\sqrt\pi}{2x^{3/2}}$.
- **Partie C** — séries de fonctions associées à des parties de $\mathbb N$ : densité $\Phi(A)=\lim_{x\to0^+}x f_A(x)$ ; cas des carrés ($A_1$ : $\Phi(A_1)=0$) et des sommes de deux carrés ($A_2$ : $\Phi(A_2)\le\pi/4$).
- **Partie D** — le théorème taubérien : si $\alpha_n\ge0$ et $x\sum_{n\ge0}\alpha_n e^{-nx}\to\ell$ quand $x\to0^+$, alors $\frac1N\sum_{k=0}^N\alpha_k\to\ell$ ; application au décompte des représentations $n=p^2+q^2$ : $\frac1n\sum_{k=1}^n v(k)\to\frac\pi4$.

Notions mobilisées : intégrales à paramètre (continuité, dérivation sous le signe somme), convergence normale, comparaison série/intégrale, séries doubles à termes positifs (Tonelli), produit de Cauchy, théorème de Weierstrass, formes linéaires continues sur les fonctions continues par morceaux.

## Partie A — Une intégrale à paramètre

### Q1
#### Solution
La fonction $\psi:u\mapsto e^{-u}/\sqrt u$ est positive et continue sur $I$.
Au voisinage de $0$, $\psi(u)\sim u^{-1/2}$ et $\int_0^1 u^{-1/2}\,du$ converge (critère de Riemann, $\frac12<1$).
Au voisinage de $+\infty$, $\psi(u)\le e^{-u}$ pour $u\ge1$ et $\int_1^{+\infty}e^{-u}\,du$ converge. Donc $\psi$ est intégrable sur $I$.

### Q2
#### Solution
Si $x>0$, l'intégrande est positif et majoré sur $I$ par $\psi(u)/x$. Donc $F(x)$ existe d'après la Q1.

Si $x=0$, l'intégrande vaut $e^{-u}/u^{3/2}\sim u^{-3/2}$ en $0$. L'intégrale diverge par le critère de Riemann.

Si $x<0$, l'intégrande change de signe de part et d'autre de $-x$. Au voisinage de ce point,
$$\frac{e^{-u}}{\sqrt u\,(u+x)}\sim\frac{e^x}{\sqrt{-x}}\frac{1}{u+x}$$
et les deux intégrales impropres divergent.

$$\boxed{F\text{ est définie si et seulement si }x\in I=]0,+\infty[}$$

### Q3
#### Solution
L'intégrande et sa dérivée partielle par rapport à $x$ sont continus sur $I\times I$. L'intégrabilité en $u$ pour chaque $x\in I$ résulte de la Q2. Soient $0<a<b$. Pour $x\in[a,b]$, on a
$$\left|\frac{\partial}{\partial x}\frac{e^{-u}}{\sqrt u\,(u+x)}\right|=\frac{e^{-u}}{\sqrt u\,(u+x)^2}\le\frac{e^{-u}}{\sqrt u\,(u+a)^2}$$
et ce majorant est intégrable car il est borné par $\psi(u)/a^2$ (Q1). Par le théorème de dérivation sous le signe somme, $F$ est dérivable sur $[a,b]$ et :
$$F'(x)=-\int_0^{+\infty}\frac{e^{-u}}{\sqrt u\,(u+x)^2}\,du$$
Le même argument (continuité sous le signe somme, même domination) montre que $F'$ est continue. Ceci valant pour tous $0<a<b$, $F$ est de classe $C^1$ sur $I$, avec la formule ci-dessus pour $F'(x)$.

### Q4
#### Solution
Par le changement de variable $u=xt$ ($x>0$) :
$$F(x)=\int_0^{+\infty}\frac{e^{-xt}}{\sqrt{xt}\,x(t+1)}\,x\,dt=\frac{1}{\sqrt x}\int_0^{+\infty}\frac{e^{-xt}}{\sqrt t\,(t+1)}\,dt$$
La domination de la Q3 concernait l'intégrande avant substitution. Pour $x\in[a,b]\subset I$, la nouvelle dérivée partielle est continue et vérifie
$$
\left|\frac{\partial}{\partial x}\frac{e^{-xt}}{\sqrt t\,(t+1)}\right|
=\frac{\sqrt t}{1+t}e^{-xt}\le\frac12 e^{-at},
$$
car $2\sqrt t\le 1+t$. Ce majorant est intégrable sur $I$. On peut donc dériver sous l'intégrale et l'on obtient
$$F'(x)=-\frac{1}{2x^{3/2}}\int_0^{+\infty}\frac{e^{-xt}}{\sqrt t\,(t+1)}\,dt-\frac{1}{\sqrt x}\int_0^{+\infty}\frac{\sqrt t\,e^{-xt}}{t+1}\,dt$$
En combinant avec $(x-\frac12)F(x)=\frac{x-1/2}{\sqrt x}\int_0^{+\infty}\frac{e^{-xt}}{\sqrt t(t+1)}\,dt$, les deux intégrales se regroupent :
$$xF'(x)-\Big(x-\frac12\Big)F(x)=-\sqrt x\int_0^{+\infty}\frac{e^{-xt}}{\sqrt t}\left(\frac{1}{t+1}+\frac{t}{t+1}\right)dt=-\sqrt x\int_0^{+\infty}\frac{e^{-xt}}{\sqrt t}\,dt$$
Enfin, avec $s=xt$ : $\int_0^{+\infty}\frac{e^{-xt}}{\sqrt t}\,dt=\frac{1}{\sqrt x}\int_0^{+\infty}\frac{e^{-s}}{\sqrt s}\,ds=\frac{K}{\sqrt x}$. Donc :

$$\boxed{xF'(x)-\Big(x-\frac12\Big)F(x)=-K\qquad(x\in I)}$$

### Q5
#### Solution
On pose $G(x)=\sqrt x\,e^{-x}F(x)$. D'après Q4 :
$$G'(x)=\frac{e^{-x}}{\sqrt x}\Big(xF'(x)+\Big(\frac12-x\Big)F(x)\Big)=-\frac{K\,e^{-x}}{\sqrt x}$$
La fonction $x\mapsto G(x)+K\int_0^x\frac{e^{-t}}{\sqrt t}\,dt$ est donc de dérivée nulle sur l'intervalle $I$ :

$$\boxed{\exists C\in\mathbb R,\quad\forall x\in I,\quad G(x)=C-K\int_0^x\frac{e^{-t}}{\sqrt t}\,dt}$$

### Q6
#### Solution
Avec le changement de variable de la Q4, l'intégrande de $\sqrt x\,F(x)$ vérifie pour $t>0$
$$0\le \frac{e^{-xt}}{\sqrt t\,(1+t)}\le\frac{1}{\sqrt t\,(1+t)}.$$
Il tend vers ce majorant quand $x\to0^+$. Le majorant est intégrable puisque, par $t=s^2$,
$$
\begin{aligned}
\int_0^{+\infty}\frac{dt}{\sqrt t\,(1+t)}
&=2\int_0^{+\infty}\frac{ds}{1+s^2}\\
&=\pi.
\end{aligned}
$$
Par convergence dominée, $\sqrt x\,F(x)\to\pi$. Comme $e^{-x}\to1$, on a $\lim_{x\to0^+}G(x)=\pi$.

Limite en $+\infty$ : $xF(x)=\int_0^{+\infty}e^{-u}u^{-1/2}\frac{x}{u+x}\,du$ et $\frac{x}{u+x}\le1$ tend vers $1$ quand $x\to+\infty$, donc par convergence dominée :
$$\lim_{x\to+\infty}xF(x)=K$$
Ainsi $G(x)=e^{-x}\frac{xF(x)}{\sqrt x}\to0$ quand $x\to+\infty$.
En passant aux limites dans la formule de Q5 : $C=\pi$ et $0=C-K\int_0^{+\infty}\frac{e^{-t}}{\sqrt t}\,dt=\pi-K^2$. Comme l'intégrande de $K$ est strictement positif sur $I$, on retient la racine positive.

$$\boxed{K=\sqrt\pi}$$

## Partie B — Étude de deux séries de fonctions

### Q7
#### Solution
Soit $a>0$. Pour $x\ge a$ et $n\ge1$, on a
$$
\begin{aligned}
0\le\frac{e^{-nx}}{\sqrt n}&\le e^{-na},\\
0\le\sqrt n\,e^{-nx}&\le\sqrt n\,e^{-na}.
\end{aligned}
$$
Les deux majorants sont sommables par comparaison à des séries géométriques, car $\sqrt n\,e^{-na}=o(e^{-na/2})$. Le terme d'indice $0$ de $g$ est nul.

Les deux séries de fonctions continues convergent donc normalement sur chaque $[a,+\infty[$, en particulier uniformément sur tout segment de $I$. Le théorème de continuité des sommes de séries s'applique donc sur chacun de ces segments.

$$\boxed{f\text{ et }g\text{ sont définies et continues sur }I}$$

### Q8
#### Solution
Pour $x>0$ fixé, $\varphi:u\mapsto e^{-ux}/\sqrt u$ est positive et décroissante sur $I$ (sa dérivée est strictement négative). Pour $n\ge1$ :
$$\int_n^{n+1}\varphi(u)\,du\le\varphi(n)\le\int_{n-1}^{n}\varphi(u)\,du$$
En sommant de $n=1$ à $N$ puis en faisant tendre $N\to+\infty$ (termes positifs) :
$$\int_1^{+\infty}\frac{e^{-ux}}{\sqrt u}\,du\le f(x)\le\int_0^{+\infty}\frac{e^{-ux}}{\sqrt u}\,du$$
Par $t=ux$, $\int_0^{+\infty}\frac{e^{-ux}}{\sqrt u}\,du=\frac1{\sqrt x}\int_0^{+\infty}\frac{e^{-t}}{\sqrt t}\,dt=\frac{K}{\sqrt x}$. De plus $0\le\int_0^1\frac{e^{-ux}}{\sqrt u}\,du\le\int_0^1u^{-1/2}\,du=2$, donc la borne inférieure vaut $\frac{K}{\sqrt x}+O(1)$. Les deux bornes sont équivalentes à $\frac{K}{\sqrt x}$, d'où :

$$\boxed{f(x)\sim\frac{K}{\sqrt x}=\sqrt{\frac{\pi}{x}}\qquad(x\to0)}$$

### Q9
#### Solution
Posons $S_n=\sum_{k=1}^n\frac1{\sqrt k}$ et $a_n=S_n-2\sqrt n$. Alors :
$$a_{n+1}-a_n=\frac1{\sqrt{n+1}}-2(\sqrt{n+1}-\sqrt n)=\frac{\sqrt n-\sqrt{n+1}}{\sqrt{n+1}\,(\sqrt{n+1}+\sqrt n)}<0$$
donc $(a_n)$ est décroissante. Par comparaison à l'intégrale, $S_n\ge\int_1^{n+1}u^{-1/2}\,du=2\sqrt{n+1}-2$, d'où $a_n\ge2(\sqrt{n+1}-\sqrt n)-2\ge-2$ : $(a_n)$ est minorée. Une suite décroissante minorée converge :

$$\boxed{\text{la suite }\Big(\sum_{k=1}^n\frac1{\sqrt k}-2\sqrt n\Big)_{n\ge1}\text{ converge}}$$

### Q10
#### Solution
Fixons $x>0$. Les termes de la famille indexée par $1\le k\le n$ sont positifs. En sommant par paquets selon $k$, on trouve
$$
\begin{aligned}
\sum_{n\ge1}\Big(\sum_{k=1}^n\frac1{\sqrt k}\Big)e^{-nx}
&=\sum_{k\ge1}\frac1{\sqrt k}\sum_{n\ge k}e^{-nx}\\
&=\sum_{k\ge1}\frac1{\sqrt k}\cdot\frac{e^{-kx}}{1-e^{-x}}.
\end{aligned}
$$
Cette dernière somme est finie car $f(x)<+\infty$ (Q7) et $1-e^{-x}>0$. La série définissant $h(x)$ converge donc et

$$\boxed{h(x)=\frac{f(x)}{1-e^{-x}}\qquad(x\in I)}$$

### Q11
#### Solution
D'après Q8 et Q10, avec $1-e^{-x}\sim x$ et $f(x)\sim K/\sqrt x$ :
$$h(x)\sim\frac{K}{x^{3/2}}\qquad(x\to0)$$
D'après Q9, $S_n=2\sqrt n+a_n$ avec $(a_n)$ convergente, donc bornée : $|a_n|\le M$. Alors :
$$h(x)=2\sum_{n\ge1}\sqrt n\,e^{-nx}+\sum_{n\ge1}a_n e^{-nx}=2g(x)+r(x)$$
avec $|r(x)|\le M\sum_{n\ge1}e^{-nx}=\frac{M}{e^x-1}=O(1/x)$. Comme $1/x=o(x^{-3/2})$ au voisinage de $0$, $r(x)=o(h(x))$, donc $h(x)\sim2g(x)$ :

$$\boxed{g(x)\sim\frac{h(x)}{2}\sim\frac{\sqrt\pi}{2\,x^{3/2}}\qquad(x\to0)}$$

## Partie C — Séries de fonctions associées à des ensembles d'entiers

### Q12
#### Solution
Si $A$ est fini, la somme $\sum a_n e^{-nx}$ ne comporte qu'un nombre fini de termes non nuls, pour tout $x\ge0$ (en $x=0$ elle vaut $\mathrm{Card}(A)$) :
$$A\text{ fini }\Longrightarrow I_A=[0,+\infty[$$
Si $A$ est infini, soit $\phi:\mathbb N\to\mathbb N$ l'énumération strictement croissante de ses éléments. Alors $b_n=a_{\phi(n)}=1$ pour tout $n$.
En $x=0$, le terme général $a_n$ ne tend donc pas vers zéro, d'où la divergence. Pour $x>0$, on a $0\le a_n e^{-nx}\le e^{-nx}$ et la série géométrique converge.

$$\boxed{A\text{ infini }\Longrightarrow I_A=I}$$

### Q13
#### Solution
Pour tout $A\subseteq\mathbb N$, on a $\mathrm{Card}(A(n))=\sum_{k=0}^n a_k$. Pour $x>0$, la sommation par paquets des termes positifs donne
$$
\begin{aligned}
\sum_{n\ge0}\mathrm{Card}(A(n))\,e^{-nx}
&=\sum_{n\ge0}\sum_{k=0}^n a_k e^{-nx}\\
&=\sum_{k\ge0}a_k\sum_{n\ge k}e^{-nx}\\
&=\sum_{k\ge0}\frac{a_k e^{-kx}}{1-e^{-x}}.
\end{aligned}
$$
Cette somme est finie par la Q12. La convergence et l'identité suivante sont donc acquises sans supposer $A\in S$.

$$\boxed{\sum_{n\ge0}\mathrm{Card}(A(n))\,e^{-nx}=\frac{f_A(x)}{1-e^{-x}}\qquad(x>0)}$$

### Q14
#### Solution
$A_1=\{k^2:k\ge1\}$, donc $\mathrm{Card}(A_1(n))=\#\{k\ge1:k^2\le n\}=\lfloor\sqrt n\rfloor$. Par Q13 :
$$\frac{f_{A_1}(x)}{1-e^{-x}}=\sum_{n\ge0}\lfloor\sqrt n\rfloor\,e^{-nx}\qquad(x>0)$$
Comme $\lfloor\sqrt n\rfloor\le\sqrt n<\lfloor\sqrt n\rfloor+1$ :
$$
\begin{aligned}
0\le g(x)-\frac{f_{A_1}(x)}{1-e^{-x}}
&=\sum_{n\ge0}\big(\sqrt n-\lfloor\sqrt n\rfloor\big)e^{-nx}\\
&\le\sum_{n\ge0}e^{-nx}\\
&=\frac1{1-e^{-x}}.
\end{aligned}
$$
Donc $\frac{f_{A_1}(x)}{1-e^{-x}}=g(x)+O(1/x)$, et comme $g(x)\sim\frac{\sqrt\pi}{2x^{3/2}}$ (Q11) avec $1/x=o(x^{-3/2})$ :
$$\frac{f_{A_1}(x)}{1-e^{-x}}\sim g(x)\sim\frac{\sqrt\pi}{2x^{3/2}}$$
Puis $1-e^{-x}\sim x$, d'où :
$$f_{A_1}(x)\sim\frac{\sqrt\pi}{2\sqrt x}=\frac12\sqrt{\frac{\pi}{x}}$$
Enfin, $xf_{A_1}(x)\sim\sqrt{\pi x}/2\to0$, donc

$$\boxed{A_1\in S\quad\text{et}\quad\Phi(A_1)=0}$$

### Q15
#### Solution
Posons $c_k=1_{A_1}(k)$. Pour $x>0$, la série $\sum_{k\ge0}c_k e^{-kx}$ est absolument convergente d'après la Q12. Son produit de Cauchy avec elle-même converge donc et a pour somme $(f_{A_1}(x))^2$. Son terme d'indice $n$ est
$$\left(\sum_{k=0}^n c_k c_{n-k}\right)e^{-nx}.$$
Chaque indice $k$ tel que $c_k c_{n-k}=1$ correspond à un unique couple ordonné d'entiers strictement positifs $(p,q)$ tel que $k=p^2$ et $n-k=q^2$, et réciproquement. Le coefficient est donc $v(n)$.

$$\boxed{\sum_{n\ge0}v(n)e^{-nx}=(f_{A_1}(x))^2\qquad(x>0)}$$

Si $n\in A_2$, $v(n)\ge1$ ; donc $f_{A_2}(x)=\sum_{n\in A_2}e^{-nx}\le\sum_{n\ge0}v(n)e^{-nx}=(f_{A_1}(x))^2$. L'énoncé admet $A_2\in S$. Comme $x(f_{A_1}(x))^2\to\pi/4$ d'après la Q14, la majoration passe à la limite après multiplication par $x$.

$$\boxed{\Phi(A_2)\le\frac\pi4}$$

## Partie D — Un théorème taubérien

Hypothèse : $(\alpha_n)_{n\ge0}$ à termes positifs, $\sum\alpha_n e^{-nx}$ converge pour tout $x>0$, et
$$\lim_{x\to0^+}x\sum_{n\ge0}\alpha_n e^{-nx}=\ell\in[0,+\infty[$$
On note $S(x)=\sum_{n\ge0}\alpha_n e^{-nx}$.

### Q16
#### Solution
L'énoncé définit $F$ comme l'espace des fonctions sur $[0,1]$, alors que la variable $x$ de $L(\psi)$ parcourt $I=]0,+\infty[$.
On prend donc pour espace d'arrivée $\mathbb R^I$, l'espace des fonctions réelles sur $I$.

Toute fonction $\psi\in E$ est bornée sur $[0,1]$. Pour $x>0$, on a $e^{-nx}\in[0,1]$ et
$$|\alpha_n e^{-nx}\psi(e^{-nx})|\le\|\psi\|_\infty\alpha_n e^{-nx}.$$
La convergence de $S(x)$ assure donc la convergence absolue de la série définissant $L(\psi)(x)$. La linéarité de la somme donne celle de $L$.
Si $\psi_1\le\psi_2$, la positivité des coefficients $\alpha_n e^{-nx}$ entraîne $L(\psi_1)(x)\le L(\psi_2)(x)$ pour tout $x>0$.

### Q17
#### Solution
La fonction nulle appartient à $E_1$. Pour $\psi_1,\psi_2\in E_1$ et $\lambda\in\mathbb R$, on a
$$xL(\lambda\psi_1+\psi_2)(x)=\lambda\,xL(\psi_1)(x)+xL(\psi_2)(x).$$
Le membre de droite tend vers $\lambda\Delta(\psi_1)+\Delta(\psi_2)$. Ainsi $E_1$ est un sous-espace vectoriel de $E$ et $\Delta$ est linéaire. Pour $\psi\in E_1$, la Q16 donne
$$|x\,L(\psi)(x)|\le x\,\|\psi\|_\infty\sum_n\alpha_n e^{-nx}=x\,\|\psi\|_\infty S(x)\xrightarrow[x\to0^+]{}\ell\,\|\psi\|_\infty$$
Par passage à la limite, $|\Delta(\psi)|\le\ell\|\psi\|_\infty$. Cette majoration prouve que
$$\boxed{\Delta\text{ est une forme linéaire continue sur }(E_1,\|\cdot\|_\infty).}$$

### Q18
#### Solution
$(L(e_p))(x)=\sum_n\alpha_n e^{-nx}(e^{-nx})^p=S((p+1)x)$, donc :
$$x\,(L(e_p))(x)=\frac1{p+1}\,(p+1)x\,S((p+1)x)\xrightarrow[x\to0^+]{}\frac{\ell}{p+1}$$
Ainsi $e_p\in E_1$ et $\Delta(e_p)=\frac{\ell}{p+1}=\ell\int_0^1 t^p\,dt$. Par linéarité, pour tout polynôme $P$ : $\Delta(P)=\ell\int_0^1 P(t)\,dt$.
Soit $\psi\in E_0$. Pour tout polynôme $P$, la Q16 et l'inégalité triangulaire donnent
$$
\begin{aligned}
\Big|xL(\psi)(x)-\ell\int_0^1\psi\Big|
&\le \Big|xL(P)(x)-\ell\int_0^1P\Big|\\
&\quad +(xS(x)+\ell)\|\psi-P\|_\infty.
\end{aligned}
$$
En effet, $x|L(\psi-P)(x)|\le xS(x)\|\psi-P\|_\infty$ et $\big|\int_0^1(\psi-P)\big|\le\|\psi-P\|_\infty$.

Soit $\varepsilon>0$. Par le théorème de Weierstrass, choisissons $P$ tel que $\|\psi-P\|_\infty<\varepsilon/(2(2\ell+1))$.
Pour ce polynôme fixé et $x>0$ assez petit, le premier terme est inférieur à $\varepsilon/2$ et $xS(x)\le\ell+1$. Le second terme est alors inférieur à $\varepsilon/2$. On a donc

$$\boxed{E_0\subseteq E_1\quad\text{et}\quad\forall\psi\in E_0,\ \Delta(\psi)=\ell\int_0^1\psi(t)\,dt}$$

### Q19
#### Solution
Les parties affines de $g_-$ et $g_+$ relient les valeurs $1$ et $0$ sur $[a-\varepsilon,a]$ et $[a,a+\varepsilon]$ respectivement.
Les raccords sont donc continus et $g_-,g_+\in E_0$. Chaque triangle a pour aire $\varepsilon/2$. La Q18 donne
$$
\begin{aligned}
\Delta(g_-)&=\ell\Big(a-\frac{\varepsilon}{2}\Big),\\
\Delta(g_+)&=\ell\Big(a+\frac{\varepsilon}{2}\Big).
\end{aligned}
$$
Comme $g_-\le 1_{[0,a]}\le g_+$, la monotonie de $L$ (Q16) donne pour tout $x>0$
$$xL(g_-)(x)\le xL(1_{[0,a]})(x)\le xL(g_+)(x).$$
Soit $\delta>0$. Choisissons $\varepsilon\in]0,\min(a,1-a)[$ tel que $\ell\varepsilon<\delta$.
Pour $x>0$ assez petit, les deux termes extrêmes sont à moins de $\delta/2$ de leurs limites respectives. Le terme central est donc à moins de $\delta$ de $\ell a$. Ainsi
$$\boxed{1_{[0,a]}\in E_1\quad\text{et}\quad\Delta(1_{[0,a]})=\ell a.}$$

Traitons les valeurs isolées, y compris aux extrémités. Pour $d\in[0,1]$ et $r>0$, la fonction continue $T_r(t)=\max(0,1-|t-d|/r)$ vérifie
$$
\begin{aligned}
0\le 1_{\{d\}}&\le T_r,\\
\int_0^1 T_r(t)\,dt&\le r.
\end{aligned}
$$
Par les Q16 et Q18, $xL(1_{\{d\}})(x)$ est compris entre zéro et $xL(T_r)(x)$, qui tend vers $\ell\int_0^1 T_r(t)\,dt\le\ell r$.
En choisissant $r$ arbitrairement petit puis $x$ assez petit, on obtient $1_{\{d\}}\in E_1$ et $\Delta(1_{\{d\}})=0$.

Soit $\psi\in E$. Notons $d_1,\dots,d_m$ ses points de discontinuité intérieurs et $j_i=\psi(d_i^+)-\psi(d_i^-)$. Pour chacun d'eux,
$$1_{]d_i,1]}=1-1_{[0,d_i]}\in E_1.$$
La fonction $\varphi=\psi-\sum_{i=1}^m j_i 1_{]d_i,1]}$ a des limites à gauche et à droite égales en chaque $d_i$. En y remplaçant ses valeurs par ces limites communes, et ses valeurs en $0$ et $1$ par ses limites unilatérales, on obtient une fonction continue.

Ainsi $\psi$ est somme d'une fonction continue et d'une combinaison linéaire d'indicatrices d'intervalles $]d_i,1]$ et de singletons. Pour chacune de ces fonctions, $\Delta$ vaut $\ell$ fois l'intégrale. Par linéarité, $E_1=E$ et

$$\boxed{\forall\psi\in E,\quad\Delta(\psi)=\ell\int_0^1\psi(t)\,dt}$$

### Q20
#### Solution
Pour $N\ge1$ et $n\ge0$ : $\psi(e^{-n/N})=e^{n/N}$ si $e^{-n/N}\ge\frac1e$, c'est-à-dire $n\le N$.
On a $\psi(e^{-n/N})=0$ si $n>N$. Donc :
$$
\begin{aligned}
(L(\psi))\Big(\frac1N\Big)&=\sum_{n=0}^N\alpha_n e^{-n/N}\,e^{n/N}\\
&=\sum_{n=0}^N\alpha_n.
\end{aligned}
$$
La fonction $\psi$ est continue par morceaux sur $[0,1]$. Par la Q19,
$$\Delta(\psi)=\ell\int_{1/e}^1\frac{dt}{t}=\ell.$$
En prenant $x_N=1/N$ dans la limite définissant $\Delta(\psi)$, on obtient le théorème taubérien.
$$\boxed{\lim_{N\to+\infty}\frac1N\sum_{k=0}^N\alpha_k=\ell}$$

### Q21
#### Solution
Si $A\in S$, posons $\alpha_n=a_n=1_A(n)$. Pour $x>0$, la série $\sum a_n e^{-nx}=f_A(x)$ converge (Q12), et par définition de $S$, $x f_A(x)\to\Phi(A)$. Le théorème taubérien (Q20) donne :
$$\frac{\mathrm{Card}(A(n))}{n}=\frac1n\sum_{k=0}^n a_k\xrightarrow[n\to+\infty]{}\Phi(A)$$

$$\boxed{\lim_{n\to+\infty}\frac{\mathrm{Card}(A(n))}{n}=\Phi(A)}$$

Pour $v(n)$ : d'après Q15, $\sum_n v(n)e^{-nx}=(f_{A_1}(x))^2$, et d'après Q14, $x(f_{A_1}(x))^2\to\frac\pi4$. Comme $v(n)\ge0$ et $v(0)=0$, le théorème taubérien appliqué à $\alpha_n=v(n)$ donne

$$\boxed{\lim_{n\to+\infty}\frac1n\sum_{k=1}^n v(k)=\frac\pi4}$$

(Interprétation : $\sum_{k\le n}v(k)$ compte les couples $(p,q)\in(\mathbb N^*)^2$ tels que $p^2+q^2\le n$, dont le nombre est équivalent à l'aire $\frac{\pi n}{4}$ du quart de disque de rayon $\sqrt n$.)

## Bilan

- **Intégrale à paramètre (A)** : existence par comportement local ; classe $C^1$ par domination locale de la dérivée partielle (théorème de dérivation sous le signe somme) ; astuce du changement de variable $u=xt$ pour faire apparaître une seule échelle et obtenir l'équation $xF'(x)-(x-\frac12)F(x)=-K$.
  La convergence dominée donne $\sqrt x\,F(x)\to\pi$ en $0$ et $xF(x)\to K$ à l'infini, d'où $K=\sqrt\pi$.
- **Séries de fonctions (B)** : convergence normale sur tout $[a,+\infty[$ avec $a>0$ ; comparaison série/intégrale pour une fonction positive décroissante (Q8) ; Tonelli pour les séries doubles positives (Q10) ; suite convergente $S_n-2\sqrt n$ (Q9).
  Les équivalents obtenus sont $f(x)\sim\sqrt{\pi/x}$, $h(x)=\frac{f(x)}{1-e^{-x}}\sim\sqrt\pi x^{-3/2}$, $g(x)\sim\frac{\sqrt\pi}{2x^{3/2}}$.
- **Ensembles d'entiers (C)** : $I_A=[0,+\infty[$ si $A$ fini, $I$ sinon (Q12) ; identité $\sum\mathrm{Card}(A(n))e^{-nx}=\frac{f_A(x)}{1-e^{-x}}$ (Q13).
  On obtient $\Phi(A_1)=0$ et $f_{A_1}(x)\sim\frac12\sqrt{\pi/x}$ (Q14) ; $\sum v(n)e^{-nx}=(f_{A_1}(x))^2$ et $\Phi(A_2)\le\pi/4$ (Q15).
- **Théorème taubérien (D)** — La positivité des $\alpha_n$ rend $L$ monotone (Q16). La majoration de la Q17 et l'approximation uniforme par des polynômes donnent $\Delta(\psi)=\ell\int_0^1\psi$ sur $E_0$ (Q18).
  L'encadrement par $g_-$ et $g_+$, puis le traitement des singletons, étendent la formule à $E$ (Q19).
  La fonction test de la Q20 donne $\frac1N\sum_{k=0}^N\alpha_k\to\ell$. On en déduit $\mathrm{Card}(A(n))/n\to\Phi(A)$ et $\frac1n\sum_{k=1}^n v(k)\to\pi/4$ (Q21).
- **Questions classiques transposables** : comparaison série/intégrale (Q8), sommation par paquets (Q10 et Q13), produit de Cauchy (Q15), encadrement d'une indicatrice par des fonctions continues affines par morceaux (Q19), utilisation d'une suite auxiliaire $x_N=1/N$ pour conclure sur les moyennes de Cesàro (Q20).

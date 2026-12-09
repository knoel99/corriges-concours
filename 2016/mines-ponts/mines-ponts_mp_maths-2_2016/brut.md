# Mines-Ponts MP — Maths 2 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Problème d'analyse en quatre parties, consacré au **théorème taubérien de Hardy–Littlewood–Karamata** (Mines-Ponts MP, deuxième épreuve de mathématiques 2016, 4 h, calculatrice et ordinateur interdits).

- **Partie A** — une intégrale à paramètre : $F(x)=\int_0^{+\infty}\frac{e^{-u}}{\sqrt{u}\,(u+x)}\,du$ et $K=\int_0^{+\infty}\frac{e^{-u}}{\sqrt{u}}\,du$. On montre que $F$ est de classe $C^1$ sur $I=]0,+\infty[$, qu'elle satisfait $xF'(x)-(x-\frac12)F(x)=-K$, puis on en déduit la valeur de $K$ (Q6 : $K=\sqrt\pi$).
- **Partie B** — deux séries de fonctions, $f(x)=\sum_{n\ge1}\frac{e^{-nx}}{\sqrt n}$ et $g(x)=\sum_{n\ge0}\sqrt n\,e^{-nx}$ : continuité sur $I$, comparaison série/intégrale, équivalents en $0$ : $f(x)\sim\sqrt{\pi/x}$ et $g(x)\sim\frac{\sqrt\pi}{2x^{3/2}}$.
- **Partie C** — séries de fonctions associées à des parties de $\mathbb N$ : densité $\Phi(A)=\lim_{x\to0^+}x f_A(x)$ ; cas des carrés ($A_1$ : $\Phi(A_1)=0$) et des sommes de deux carrés ($A_2$ : $\Phi(A_2)\le\pi/4$).
- **Partie D** — le théorème taubérien : si $\alpha_n\ge0$ et $x\sum_{n\ge0}\alpha_n e^{-nx}\to\ell$ quand $x\to0^+$, alors $\frac1N\sum_{k=0}^N\alpha_k\to\ell$ ; application au décompte des représentations $n=p^2+q^2$ : $\frac1n\sum_{k=1}^n v(k)\to\frac\pi4$.

Notions mobilisées : intégrales à paramètre (continuité, dérivation sous le signe somme), convergence normale, comparaison série/intégrale, séries doubles à termes positifs (Tonelli), produit de Cauchy, théorème de Weierstrass, formes linéaires continues sur les fonctions continues par morceaux.

**Lecture de la source** : le sujet provient d'une extraction texte de PDF ; quatre formules ambiguës ont été résolues par cohérence interne de l'énoncé et vérifiées par le calcul (détail dans la revue) : le radical de $F$ ne porte que sur $u$ ; le « $x-12$ » de la Q4 se lit $x-\frac12$ ; l'hypothèse de la partie D et la définition de $\Delta$ comportent un facteur $x$ ; l'équivalent de la Q11 se lit $\frac{\sqrt\pi}{2x^{3/2}}$. Le sujet ne comporte aucune figure.

## Partie A — Une intégrale à paramètre

### Q1
#### Solution
La fonction $\psi:u\mapsto e^{-u}/\sqrt u$ est positive et continue sur $I$. Au voisinage de $0$, $\psi(u)\sim u^{-1/2}$ et $\int_0^1 u^{-1/2}\,du$ converge (critère de Riemann, $\frac12<1$). Au voisinage de $+\infty$, $\psi(u)\le e^{-u}$ pour $u\ge1$ et $\int_1^{+\infty}e^{-u}\,du$ converge. Donc $\psi$ est intégrable sur $I$.

### Q2
#### Solution
L'intégrande est positif ; il faut $u+x\neq0$ pour tout $u>0$. Si $x>0$ : au voisinage de $0$, $\frac{e^{-u}}{\sqrt u(u+x)}\sim\frac{1}{x\sqrt u}$, intégrable ; au voisinage de $+\infty$, $\frac{e^{-u}}{\sqrt u(u+x)}\le\frac{e^{-u}}{x\sqrt u}$, intégrable. Donc $F(x)$ existe. Si $x=0$ : $\frac{e^{-u}}{u}\sim\frac1u$ en $0$, non intégrable. Si $x<0$ : pôle non intégrable en $u=-x$ (\frac1{u+x} n'est pas intégrable au voisinage de $-x$).

$$\boxed{F\text{ est définie si et seulement si }x\in I=]0,+\infty[}$$

### Q3
#### Solution
Soient $0<a<b$. Pour $x\in[a,b]$ :
$$\left|\frac{\partial}{\partial x}\frac{e^{-u}}{\sqrt u\,(u+x)}\right|=\frac{e^{-u}}{\sqrt u\,(u+x)^2}\le\frac{e^{-u}}{\sqrt u\,(u+a)^2}$$
et $u\mapsto\frac{e^{-u}}{\sqrt u(u+a)^2}$ est intégrable sur $I$ (en $0$ : $\sim\frac{1}{a^2\sqrt u}$ ; en $+\infty$ : $\le\frac{e^{-u}}{a^2\sqrt u}$). Par le théorème de dérivation sous le signe somme, $F$ est dérivable sur $[a,b]$ et :
$$F'(x)=-\int_0^{+\infty}\frac{e^{-u}}{\sqrt u\,(u+x)^2}\,du$$
Le même argument (continuité sous le signe somme, même domination) montre que $F'$ est continue. Ceci valant pour tous $0<a<b$, $F$ est de classe $C^1$ sur $I$, avec la formule ci-dessus pour $F'(x)$.

### Q4
#### Solution
Par le changement de variable $u=xt$ ($x>0$) :
$$F(x)=\int_0^{+\infty}\frac{e^{-xt}}{\sqrt{xt}\,x(t+1)}\,x\,dt=\frac{1}{\sqrt x}\int_0^{+\infty}\frac{e^{-xt}}{\sqrt t\,(t+1)}\,dt$$
D'où, en dérivant (Q3) :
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
Limite en $0$ : avec $u=xt$, $\sqrt x\,F(x)=\int_0^{+\infty}\frac{e^{-xt}}{\sqrt t\,(t+1)}\,dt$, et par convergence monotone (quand $x\downarrow0$, $e^{-xt}\uparrow1$) :
$$\lim_{x\to0^+}\sqrt x\,F(x)=\int_0^{+\infty}\frac{dt}{\sqrt t\,(t+1)}=2\int_0^{+\infty}\frac{ds}{1+s^2}=\pi$$
(changement de variable $t=s^2$). Donc $\lim_{x\to0^+}G(x)=\pi$.
Limite en $+\infty$ : $xF(x)=\int_0^{+\infty}e^{-u}u^{-1/2}\frac{x}{u+x}\,du$ et $\frac{x}{u+x}\le1$ tend vers $1$ quand $x\to+\infty$, donc par convergence dominée :
$$\lim_{x\to+\infty}xF(x)=K$$
Ainsi $G(x)=e^{-x}\frac{xF(x)}{\sqrt x}\to0$ quand $x\to+\infty$.
En passant aux limites dans la formule de Q5 : $C=\pi$ et $0=C-K\int_0^{+\infty}\frac{e^{-t}}{\sqrt t}\,dt=\pi-K^2$.

$$\boxed{K=\sqrt\pi}$$

## Partie B — Étude de deux séries de fonctions

### Q7
#### Solution
Soit $a>0$. Pour $x\ge a$ : $0\le\frac{e^{-nx}}{\sqrt n}\le e^{-na}$ et $\sum_{n\ge1}e^{-na}$ converge (série géométrique de raison $e^{-a}<1$) ; de même $0\le\sqrt n\,e^{-nx}\le\sqrt n\,e^{-na}$ et $\sum_{n\ge1}\sqrt n\,e^{-na}$ converge (par exemple $\sqrt n\,e^{-na}\le C_a\,e^{-na/2}$). Les deux séries de fonctions convergent normalement sur $[a,+\infty[$ pour tout $a>0$, donc sur $I$ ; les termes généraux étant continus :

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
Tous les termes de la double série sont positifs. Par le théorème de Tonelli :
$$h(x)=\sum_{n\ge1}\Big(\sum_{k=1}^n\frac1{\sqrt k}\Big)e^{-nx}=\sum_{k\ge1}\frac1{\sqrt k}\sum_{n\ge k}e^{-nx}=\sum_{k\ge1}\frac1{\sqrt k}\cdot\frac{e^{-kx}}{1-e^{-x}}$$
La série converge pour $x>0$ car $f(x)<+\infty$ (Q7) et $1-e^{-x}>0$ :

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
Si $A$ est finie, la somme $\sum a_n e^{-nx}$ ne comporte qu'un nombre fini de termes non nuls, pour tout $x\ge0$ (en $x=0$ elle vaut $\mathrm{Card}(A)$) :
$$A\text{ fini }\Longrightarrow I_A=[0,+\infty[$$
Si $A$ est infini, l'ensemble $\{n\in\mathbb N:a_n=1\}$ est infini ; soit $\phi:\mathbb N\to\mathbb N$ strictement croissante l'énumérant, et $b_n=a_{\phi(n)}$ : on a $b_n=1$ pour tout $n$. En $x=0$, $\sum_n a_n\ge\sum_n b_n=+\infty$ : la série diverge, donc $0\notin I_A$. Pour $x>0$, $0\le a_n e^{-nx}\le e^{-nx}$ et $\sum e^{-nx}$ converge :
$$A\text{ infini }\Longrightarrow I_A=]0,+\infty[=I$$

### Q13
#### Solution
$A(n)=A\cap[0,n]$, donc $\mathrm{Card}(A(n))=\sum_{k\in A,\,k\le n}1$. Pour $x>0$, tous les termes sont positifs (Tonelli) :
$$\sum_{n\ge0}\mathrm{Card}(A(n))\,e^{-nx}=\sum_{n\ge0}\sum_{\substack{k\in A\\ k\le n}}e^{-nx}=\sum_{k\in A}\sum_{n\ge k}e^{-nx}=\sum_{k\in A}\frac{e^{-kx}}{1-e^{-x}}$$
La série converge pour $x>0$ car $f_A(x)<+\infty$ (Q12, $A\in S$) :

$$\boxed{\sum_{n\ge0}\mathrm{Card}(A(n))\,e^{-nx}=\frac{f_A(x)}{1-e^{-x}}\qquad(x>0)}$$

### Q14
#### Solution
$A_1=\{k^2:k\ge1\}$, donc $\mathrm{Card}(A_1(n))=\#\{k\ge1:k^2\le n\}=\lfloor\sqrt n\rfloor$. Par Q13 :
$$\frac{f_{A_1}(x)}{1-e^{-x}}=\sum_{n\ge0}\lfloor\sqrt n\rfloor\,e^{-nx}\qquad(x>0)$$
Comme $\lfloor\sqrt n\rfloor\le\sqrt n<\lfloor\sqrt n\rfloor+1$ :
$$0\le g(x)-\frac{f_{A_1}(x)}{1-e^{-x}}=\sum_{n\ge0}\big(\sqrt n-\lfloor\sqrt n\rfloor\big)e^{-nx}\le\sum_{n\ge0}e^{-nx}=\frac1{1-e^{-x}}$$
Donc $\frac{f_{A_1}(x)}{1-e^{-x}}=g(x)+O(1/x)$, et comme $g(x)\sim\frac{\sqrt\pi}{2x^{3/2}}$ (Q11) avec $1/x=o(x^{-3/2})$ :
$$\frac{f_{A_1}(x)}{1-e^{-x}}\sim g(x)\sim\frac{\sqrt\pi}{2x^{3/2}}$$
Puis $1-e^{-x}\sim x$, d'où :
$$f_{A_1}(x)\sim\frac{\sqrt\pi}{2\sqrt x}=\frac12\sqrt{\frac{\pi}{x}}$$
Enfin :

$$\boxed{A_1\in S\quad\text{et}\quad\Phi(A_1)=\lim_{x\to0^+}x f_{A_1}(x)=\lim_{x\to0^+}\frac{\sqrt{\pi x}}2=0}$$

### Q15
#### Solution
Par définition de $v(n)$ et produit de Cauchy de deux séries à termes positifs convergentes ($x>0$) :
$$\sum_{n\ge0}v(n)e^{-nx}=\sum_{p\ge1}\sum_{q\ge1}e^{-(p^2+q^2)x}=\Big(\sum_{p\ge1}e^{-p^2x}\Big)\Big(\sum_{q\ge1}e^{-q^2x}\Big)$$

$$\boxed{\sum_{n\ge0}v(n)e^{-nx}=(f_{A_1}(x))^2\qquad(x>0)}$$

Si $n\in A_2$, $v(n)\ge1$ ; donc $f_{A_2}(x)=\sum_{n\in A_2}e^{-nx}\le\sum_{n\ge0}v(n)e^{-nx}=(f_{A_1}(x))^2$. En multipliant par $x>0$ et en passant à la limite (Q14 : $x(f_{A_1}(x))^2\to\pi/4$) :

$$\boxed{\Phi(A_2)\le\frac\pi4}$$

## Partie D — Un théorème taubérien

Hypothèse : $(\alpha_n)_{n\ge0}$ à termes positifs, $\sum\alpha_n e^{-nx}$ converge pour tout $x>0$, et
$$\lim_{x\to0^+}x\sum_{n\ge0}\alpha_n e^{-nx}=\ell\in[0,+\infty[$$
On note $S(x)=\sum_{n\ge0}\alpha_n e^{-nx}$.

### Q16
#### Solution
Pour $\psi\in E$ et $x>0$ : $|\alpha_n e^{-nx}\psi(e^{-nx})|\le\|\psi\|_\infty\alpha_n e^{-nx}$, et la série $\sum\alpha_n e^{-nx}$ converge, donc $(L(\psi))(x)$ est bien définie. La linéarité de $L$ vient de la linéarité de la somme. Si $\psi_1\le\psi_2$ point par point, comme $\alpha_n e^{-nx}\ge0$, on a $L(\psi_1)(x)\le L(\psi_2)(x)$ pour tout $x>0$.

### Q17
#### Solution
Si $\psi_1,\psi_2\in E_1$ et $\lambda\in\mathbb R$, alors $xL(\lambda\psi_1+\psi_2)(x)=\lambda\,xL(\psi_1)(x)+xL(\psi_2)(x)$ admet une limite quand $x\to0^+$ : $E_1$ est un sous-espace vectoriel de $E$, et $\Delta$ est linéaire. De plus :
$$|x\,L(\psi)(x)|\le x\,\|\psi\|_\infty\sum_n\alpha_n e^{-nx}=x\,\|\psi\|_\infty S(x)\xrightarrow[x\to0^+]{}\ell\,\|\psi\|_\infty$$
Donc $|\Delta(\psi)|\le\ell\|\psi\|_\infty$ :

$$\boxed{\Delta\text{ est une forme linéaire continue sur }(E_1,\|\cdot\|_\infty),\text{ de norme }\le\ell}$$

### Q18
#### Solution
$(L(e_p))(x)=\sum_n\alpha_n e^{-nx}(e^{-nx})^p=S((p+1)x)$, donc :
$$x\,(L(e_p))(x)=\frac1{p+1}\,(p+1)x\,S((p+1)x)\xrightarrow[x\to0^+]{}\frac{\ell}{p+1}$$
Ainsi $e_p\in E_1$ et $\Delta(e_p)=\frac{\ell}{p+1}=\ell\int_0^1 t^p\,dt$. Par linéarité, pour tout polynôme $P$ : $\Delta(P)=\ell\int_0^1 P(t)\,dt$.
Soit $\psi\in E_0$ et $(P_n)$ une suite de polynômes convergeant uniformément vers $\psi$ sur $[0,1]$ (théorème de Weierstrass). Pour $x>0$ et $n$ fixé :
$$\Big|xL(\psi)(x)-\ell\int_0^1\psi\Big|\le x|L(\psi-P_n)(x)|+\Big|xL(P_n)(x)-\ell\int_0^1P_n\Big|+\ell\|\psi-P_n\|_\infty$$
Le premier terme est majoré, à la limite en $x\to0^+$, par $\ell\|\psi-P_n\|_\infty$ ; le deuxième tend vers $0$ quand $x\to0^+$ (car $P_n\in E_1$) ; le troisième vaut au plus $\ell\|\psi-P_n\|_\infty$. Donc $\limsup_{x\to0^+}|xL(\psi)(x)-\ell\int_0^1\psi|\le2\ell\|\psi-P_n\|_\infty\to0$ quand $n\to+\infty$. Ainsi :

$$\boxed{E_0\subseteq E_1\quad\text{et}\quad\forall\psi\in E_0,\ \Delta(\psi)=\ell\int_0^1\psi(t)\,dt}$$

### Q19
#### Solution
$g^-$ et $g^+$ sont continues et affines par morceaux, donc appartiennent à $E_0$, et l'on vérifie sur chaque morceau que $g^-\le 1_{[0,a]}\le g^+$. Par Q18 :
$$\Delta(g^-)=\ell\int_0^1g^-=\ell\Big(a-\frac\varepsilon2\Big)$$
$$\Delta(g^+)=\ell\int_0^1g^+=\ell\Big(a+\frac\varepsilon2\Big)$$
Par monotonie de $L$ (Q16), pour $x>0$ : $xL(g^-)(x)\le xL(1_{[0,a]})(x)\le xL(g^+)(x)$. En passant à la limite $x\to0^+$ :
$$\ell\Big(a-\frac\varepsilon2\Big)\le\liminf_{x\to0^+}xL(1_{[0,a]})(x)\le\limsup_{x\to0^+}xL(1_{[0,a]})(x)\le\ell\Big(a+\frac\varepsilon2\Big)$$
Ceci valant pour tout $\varepsilon\in]0,\min(a,1-a)[$, on fait tendre $\varepsilon\to0$ :

$$\boxed{1_{[0,a]}\in E_1\quad\text{et}\quad\Delta(1_{[0,a]})=\ell a=\ell\int_0^1 1_{[0,a]}(t)\,dt}$$

Toute fonction $\psi\in E$ (continue par morceaux sur $[0,1]$) n'a qu'un nombre fini de discontinuités $d_1<\dots<d_m$ ; en notant $j_i=\psi(d_i^+)-\psi(d_i^-)$ et $\varphi=\psi-\sum_i j_i 1_{[d_i,1]}$, la fonction $\varphi$ est continue sur $[0,1]$, et $1_{[d_i,1]}=1-1_{[0,d_i]}\in E_1$. Donc $\psi\in E_1$, d'où $E_1=E$, et par linéarité :

$$\boxed{\forall\psi\in E,\quad\Delta(\psi)=\ell\int_0^1\psi(t)\,dt}$$

### Q20
#### Solution
Pour $N\ge1$ et $n\ge0$ : $\psi(e^{-n/N})=e^{n/N}$ si $e^{-n/N}\ge\frac1e$, c'est-à-dire $n\le N$, et $\psi(e^{-n/N})=0$ si $n>N$. Donc :
$$(L(\psi))\Big(\frac1N\Big)=\sum_{n=0}^N\alpha_n e^{-n/N}\,e^{n/N}=\sum_{n=0}^N\alpha_n$$
Comme $\psi\in E$, Q19 donne $\Delta(\psi)=\ell\int_0^1\psi(t)\,dt=\ell\int_{1/e}^1\frac{dt}t=\ell$. La limite $\Delta(\psi)=\lim_{x\to0^+}xL(\psi)(x)$, atteinte en particulier le long de la suite $x_N=\frac1N$ :
$$\lim_{N\to+\infty}\frac1N\sum_{k=0}^N\alpha_k=\lim_{N\to+\infty}\frac1N(L(\psi))\Big(\frac1N\Big)=\Delta(\psi)=\ell$$

$$\boxed{\lim_{N\to+\infty}\frac1N\sum_{k=0}^N\alpha_k=\ell\quad\text{(théorème taubérien)}}$$

### Q21
#### Solution
Si $A\in S$, posons $\alpha_n=a_n=1_A(n)$. Pour $x>0$, la série $\sum a_n e^{-nx}=f_A(x)$ converge (Q12), et par définition de $S$, $x f_A(x)\to\Phi(A)$. Le théorème taubérien (Q20) donne :
$$\frac{\mathrm{Card}(A(n))}{n}=\frac1n\sum_{k=0}^n a_k\xrightarrow[n\to+\infty]{}\Phi(A)$$

$$\boxed{\lim_{n\to+\infty}\frac{\mathrm{Card}(A(n))}{n}=\Phi(A)}$$

Pour $v(n)$ : d'après Q15, $\sum_n v(n)e^{-nx}=(f_{A_1}(x))^2$, et d'après Q14, $x(f_{A_1}(x))^2\to\frac\pi4$. Comme $v(n)\ge0$, le théorème taubérien appliqué à $\alpha_n=v(n)$ donne :

$$\boxed{\lim_{n\to+\infty}\frac1n\sum_{k=1}^n v(k)=\frac\pi4}$$

(Interprétation : $\sum_{k\le n}v(k)$ compte les couples $(p,q)\in\mathbb N^{*2}$ tels que $p^2+q^2\le n$, dont le nombre est équivalent à l'aire $\frac{\pi n}{4}$ du quart de disque de rayon $\sqrt n$.)

## Bilan

- **Intégrale à paramètre (A)** : existence par comportement local ; classe $C^1$ par domination locale de la dérivée partielle (théorème de dérivation sous le signe somme) ; astuce du changement de variable $u=xt$ pour faire apparaître une seule échelle et obtenir l'équation $xF'(x)-(x-\frac12)F(x)=-K$ ; limites par convergence monotone ($\sqrt x F(x)\to\pi$) et dominée ($xF(x)\to K$) ; conclusion $K=\sqrt\pi$.
- **Séries de fonctions (B)** : convergence normale sur tout $[a,+\infty[$ ; comparaison série/intégrale pour une fonction positive décroissante (Q8) ; Tonelli pour les séries doubles positives (Q10) ; somme partielle $S_n-2\sqrt n$ convergente (Q9) ; équivalents $f(x)\sim\sqrt{\pi/x}$, $h(x)=\frac{f(x)}{1-e^{-x}}\sim\sqrt\pi x^{-3/2}$, $g(x)\sim\frac{\sqrt\pi}{2x^{3/2}}$.
- **Ensembles d'entiers (C)** : $I_A=[0,+\infty[$ si $A$ fini, $I$ sinon (Q12) ; identité $\sum\mathrm{Card}(A(n))e^{-nx}=\frac{f_A(x)}{1-e^{-x}}$ (Q13) ; $\Phi(A_1)=0$ et $f_{A_1}(x)\sim\frac12\sqrt{\pi/x}$ (Q14) ; $\sum v(n)e^{-nx}=(f_{A_1}(x))^2$ et $\Phi(A_2)\le\pi/4$ (Q15).
- **Théorème taubérien (D)** : la positivité des $\alpha_n$ rend $L$ monotone ; $\Delta(e_p)=\frac{\ell}{p+1}$ (Q18) ; Weierstrass plus continuité de $\Delta$ donnent $\Delta(\psi)=\ell\int_0^1\psi$ sur $E_0$ ; l'encadrement $g^-\le1_{[0,a]}\le g^+$ étend le résultat aux indicatrices, donc à tout $E$ (Q19) ; la fonction test $\psi=\frac1t$ sur $[1/e,1]$ donne $\frac1N\sum_{k\le N}\alpha_k\to\ell$ (Q20) ; application : $\mathrm{Card}(A(n))/n\to\Phi(A)$ et $\frac1n\sum_{k\le n}v(k)\to\pi/4$ (Q21).
- **Questions classiques transposables** : comparaison série/intégrale (Q8), série double et Tonelli (Q10, Q13, Q15), encadrement d'une indicatrice par des fonctions continues affines par morceaux (Q19), utilisation d'une suite auxiliaire $x_N=1/N$ pour conclure sur les moyennes de Cesàro (Q20).

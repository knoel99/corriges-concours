# X MP — Première composition de mathématiques 1999 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures, sans calculatrice, étudie le noyau de Poisson du demi-plan. Les quatre parties portent sur le noyau, sur le prolongement harmonique d'une fonction continue bornée, sur l'action de ce prolongement sur les exponentielles et les coefficients de Fourier, puis sur sa décroissance lorsque la donnée tend vers zéro à l'infini.

On note $\Pi_+$ le demi-plan $y>0$ et $\overline{\Pi}_+$ le demi-plan $y\ge 0$. La notation $\overline{\Phi}_f$ désigne le prolongement continu à la frontière construit en Q8.

## Première partie

### Q1

#### Solution

Pour $y>0$, le noyau est positif et a pour primitive en $x$ la fonction $x\mapsto \pi^{-1}\arctan(x/y)$. Les limites de l'arctangente aux deux infinis donnent

$$\boxed{\int_{\mathbb R}K(x,y)\,\mathrm dx=1}$$

### Q2

#### Solution

Posons $D=x^2+y^2$. La dérivation donne

$$\boxed{\partial_1K(x,y)=-\frac{2xy}{\pi D^2}}$$

$$\boxed{\partial_2K(x,y)=\frac{x^2-y^2}{\pi D^2}}$$

$$\partial_1^2K(x,y)=\frac{2y(3x^2-y^2)}{\pi D^3}$$

$$\partial_2^2K(x,y)=\frac{2y(y^2-3x^2)}{\pi D^3}$$

Ainsi,

$$\boxed{\partial_1^2K+\partial_2^2K=0}$$

### Q3

#### Solution

On raisonne par récurrence sur $k=m+n$, avec $D=x^2+y^2$. Pour $k=0$, on prend $P_{0,0}=y/\pi$. Supposons qu'une dérivée d'ordre $k$ s'écrive $P/D^{k+1}$ avec $\deg_x P\le 2k$. On a

$$\partial_1\left(\frac{P}{D^{k+1}}\right)=\frac{D\partial_1 P-2(k+1)xP}{D^{k+2}}$$

$$\partial_2\left(\frac{P}{D^{k+1}}\right)=\frac{D\partial_2 P-2(k+1)yP}{D^{k+2}}$$

Le premier est de degré en $x$ au plus $2k+1$ et le second au plus $2k+2$. La fonction $K$ est de classe $\mathcal C^\infty$ sur $\Pi_+$, donc les dérivations commutent. On obtient bien, pour tout $(m,n)\in\mathbb N^2$,

$$\boxed{\partial_1^m\partial_2^nK(x,y)=\frac{P_{m,n}(x,y)}{(x^2+y^2)^{m+n+1}}}$$

$$\boxed{\deg_x P_{m,n}\le 2(m+n)}$$

## Deuxième partie

On pose $M=\|f\|_\infty$.

### Q4

#### Solution

Le changement de variable $u=x-t$ ramène l'intégrale de $K(x-t,y)$ à celle de Q1. Par positivité,

$$\boxed{\int_{\mathbb R}|f(t)K(x-t,y)|\,\mathrm dt\le M}$$

L'intégrale est donc absolument convergente pour tout $(x,y)\in\Pi_+$.

### Q5

#### Solution

**a)** Par Q4, $|\Phi_f(x,y)|\le M$. Le changement de variable $u=x-t$ donne

$$\Phi_f(x,y)=\int_{\mathbb R}f(x-u)K(u,y)\,\mathrm du$$

Pour $0<a<b$ et $y\in[a,b]$, l'intégrande, continu en $(x,y)$ à $u$ fixé, vérifie

$$|f(x-u)K(u,y)|\le\frac{Mb}{\pi(u^2+a^2)}$$

Ce majorant est intégrable. Le théorème de continuité sous l'intégrale donne la continuité sur toute bande de ce type, donc sur $\Pi_+$.

**b)** L'intégrale est linéaire en $f$ et $\|\Phi_f\|_\infty\le\|f\|_\infty$. La fonction constante $1$ a pour image la fonction constante $1$ d'après Q1. **L'application est continue et sa norme vaut $1$.**

### Q6

#### Solution

Fixons un rectangle $|x|\le R$ et $a\le y\le b$, avec $0<a<b$. D'après Q3, pour $k=m+n$, le numérateur de $\partial_1^m\partial_2^n K(x-t,y)$ est $O(|t|^{2k})$ à l'infini, uniformément sur le rectangle. Pour $|t|\ge 2(R+1)$, on a $|x-t|\ge |t|/2$, donc le dénominateur est au moins $(|t|/2)^{2k+2}$. Sur la partie bornée en $t$, la dérivée est bornée par continuité et compacité. Avec $f$ bornée, chaque dérivée de l'intégrande est ainsi dominée par une fonction intégrable de la forme $C/(1+t^2)$, où $C$ dépend du rectangle et de l'ordre.

Par dérivations successives sous l'intégrale sur ces rectangles, **$\Phi_f$ est de classe $\mathcal C^\infty$ sur $\Pi_+$** et

$$\partial_1^m\partial_2^n\Phi_f(x,y)=\int_{\mathbb R}f(t)\partial_1^m\partial_2^nK(x-t,y)\,\mathrm dt$$

La somme des deux dérivées secondes est nulle d'après Q2.

$$\boxed{\partial_1^2\Phi_f+\partial_2^2\Phi_f=0}$$

### Q7

#### Solution

Dans les formules de Q2, les numérateurs $2|uy|$ et $|u^2-y^2|$ sont majorés par $u^2+y^2$. Pour $j\in\{1,2\}$,

$$|\partial_j K(u,y)|\le \frac{K(u,y)}{y}$$

Q6 et Q1 donnent alors $|\partial_j\Phi_f(x,y)|\le M/y$. Le segment entre deux points de hauteur au moins $a$ est contenu dans le même demi-plan. En intégrant la dérivée de $\Phi_f$ le long de ce segment, on obtient

$$\boxed{|\Phi_f(x,y)-\Phi_f(x',y')|\le\frac{M}{a}\bigl(|x-x'|+|y-y'|\bigr)}$$

La fonction est donc uniformément continue sur $y\ge a$.

### Q8

#### Solution

Choisissons $r>0$ tel que $|f(s)-f(x_0)|\le\varepsilon/2$ pour $|s-x_0|\le 2r$. Par le changement de variable de Q5 et la masse unité,

$$\Phi_f(x,y)-f(x_0)=\int_{\mathbb R}\bigl(f(x-u)-f(x_0)\bigr)K(u,y)\,\mathrm du$$

Si $|x-x_0|\le r$, la contribution de $|u|\le r$ est de module au plus $\varepsilon/2$. Sur $|u|>r$, la différence de valeurs de $f$ est au plus $2M$ en module et $K(u,y)\le y/(\pi u^2)$. Il en résulte

$$|\Phi_f(x,y)-f(x_0)|\le\frac{\varepsilon}{2}+\frac{4My}{\pi r}$$

Un choix qui convient, y compris pour $M=0$, est

$$\boxed{\eta=\min\left(r,\frac{\pi r\varepsilon}{8(M+1)}\right)}$$

Cette estimation assure la continuité au bord de $\overline{\Phi}_f$ définie par $\overline{\Phi}_f(x,0)=f(x)$.

### Q9

#### Solution

**a)** L'uniforme continuité de $f$ permet de choisir $r>0$ dans Q8 indépendamment de $x_0$. **Le même $\eta$ convient alors pour tout $x_0\in\mathbb R$.**

**b)** Prenons $\eta$ donné par a) pour la précision $\varepsilon/2$. L'estimation de a) s'étend à $y=0$ par continuité. Posons $d=|x-x'|+|y-y'|$ pour deux points du demi-plan fermé. Si $d\le\eta/2$ et si l'une des hauteurs est au plus $\eta/2$, les deux hauteurs sont au plus $\eta$. L'estimation a), appliquée aux deux points avec la même abscisse de référence $x$, donne

$$|\overline{\Phi}_f(x,y)-\overline{\Phi}_f(x',y')|\le\varepsilon$$

Lorsque les deux hauteurs sont supérieures à $\eta/2$, Q7 borne cette différence par $(2M/\eta)d$. Dans les deux cas, il suffit donc d'imposer $d\le\delta$ avec

$$\delta=\min\left(\frac{\eta}{2},\frac{\varepsilon\eta}{2(M+1)}\right)$$

**Le prolongement $\overline{\Phi}_f$ est uniformément continu sur $\overline{\Pi}_+$.**

## Troisième partie

### Q10

#### Solution

**a)** Le changement de variable $u=x-t$ donne $\Phi_f(x,y)=e^{i\alpha x}g(y)$, avec

$$\boxed{g(y)=\int_{\mathbb R}e^{-i\alpha u}K(u,y)\,\mathrm du}$$

**b)** En calculant le laplacien du produit et en utilisant Q6, on obtient

$$\boxed{g''-\alpha^2g=0}$$

Comme $\alpha>0$, les solutions sont de la forme $A e^{\alpha y}+B e^{-\alpha y}$. Q5 borne $g$ sur $]0,+\infty[$, ce qui impose $A=0$. Q8 en $x_0=0$ donne pour limite de $g$ en $0^+$ la valeur $f(0)$, d'où $B=1$. Ainsi,

$$\boxed{\Phi_f(x,y)=e^{i\alpha x-\alpha y}}$$

### Q11

#### Solution

La fonction $\psi$ est paire par le changement de variable $x\mapsto -x$. Pour $p\ne 0$, la formule de Q10 en $(0,a)$ avec $\alpha=|p|$ donne $\psi(p)$ puisque $K(x,a)=a/(\pi(x^2+a^2))$. En $p=0$, on utilise la masse unité de Q1. Pour tout $p\in\mathbb R$,

$$\boxed{\psi(p)=\frac{\pi}{a}e^{-a|p|}}$$

L'intégrale demandée est absolument convergente. On la scinde en deux demi-droites puis on ramène la partie négative à $p>0$. L'intégration des exponentielles donne

$$\int_{\mathbb R}e^{-ipy}\psi(p)\,\mathrm dp=\frac{\pi}{a}\left(\frac{1}{a+iy}+\frac{1}{a-iy}\right)$$

En réduisant au même dénominateur, on trouve, pour tout $y\in\mathbb R$,

$$\boxed{\int_{\mathbb R}e^{-ipy}\psi(p)\,\mathrm dp=\frac{2\pi}{a^2+y^2}}$$

### Q12

#### Solution

**a)** Dans la représentation de Q5, $f(x+2\pi-t)=f(x-t)$ pour tout $t$. **La fonction $h$ est donc $2\pi$-périodique.**

**b)** Pour $A>0$, posons $h_A(x)=\int_{-A}^A f(x-t)K(t,y_0)\,\mathrm dt$. Avec $M=\|f\|_\infty$, le majorant $K(t,y_0)\le y_0/(\pi t^2)$ pour $|t|>A$ donne

$$\|h-h_A\|_\infty\le\frac{2M y_0}{\pi A}$$

La convergence uniforme permet de passer à la limite dans l'intégrale qui définit le coefficient de Fourier. Pour $n\in\mathbb Z$, on obtient d'abord

$$\widehat h(n)=\lim_{A\to+\infty}\frac{1}{2\pi}\int_0^{2\pi} e^{-inx}\left(\int_{-A}^{A} f(x-t)K(t,y_0)\,\mathrm dt\right)\mathrm dx$$

Sur le rectangle compact $[0,2\pi]\times[-A,A]$, l'intégrande est uniformément continu. Les sommes de Riemann en $t$ convergent uniformément en $x$. En les intégrant terme à terme en $x$, puis en passant à la limite, on peut donc échanger les deux intégrations. Pour $t$ fixé, le changement de variable $s=x-t$ et la périodicité de $s\mapsto e^{-ins}f(s)$ donnent

$$\frac{1}{2\pi}\int_0^{2\pi}e^{-inx}f(x-t)\,\mathrm dx=e^{-int}\widehat f(n)$$

En reportant puis en faisant tendre $A$ vers l'infini, on obtient

$$\widehat h(n)=\widehat f(n)\int_{\mathbb R}e^{-int}K(t,y_0)\,\mathrm dt$$

Par Q11 avec $a=y_0$, l'intégrale vaut $e^{-|n|y_0}$. Finalement,

$$\boxed{\widehat h(n)=e^{-|n|y_0}\widehat f(n)}$$

## Quatrième partie

### Q13

#### Solution

La fonction $f$ est bornée, par convergence vers zéro aux deux infinis et continuité sur les compacts. Pour $\varepsilon>0$, choisissons $R>0$ tel que $|f(x)|\le\varepsilon/2$ pour $|x|\ge R$. Par le théorème de Heine, il existe $\delta\in]0,1]$ tel que deux points de $[-R-1,R+1]$ à distance au plus $\delta$ ont des images à distance au plus $\varepsilon$. Si deux réels sont à distance au plus $\delta$ et l'un appartient à $[-R,R]$, les deux appartiennent à ce compact élargi. Si les deux sont hors de $[-R,R]$, leurs images sont proches de zéro et diffèrent d'au plus $\varepsilon$. Ainsi $f$ est uniformément continue. **D'après Q9b, $\overline{\Phi}_f$ est uniformément continue sur $\overline{\Pi}_+$.**

### Q14

#### Solution

Pour $\varepsilon>0$, choisissons $R>0$ tel que $|f(t)|\le\varepsilon/2$ pour $|t|\ge R$, et posons $B=\int_{-R}^R |f(t)|\,\mathrm dt$. Pour $y>0$, la contribution de $|t|>R$ à $\Phi_f(x,y)$ a un module au plus $\varepsilon/2$ par Q1. Pour $|t|\le R$, on utilise les bornes suivantes, la seconde pour $s\ne 0$.

$$K(s,y)\le\frac{1}{\pi y}$$

$$K(s,y)\le\frac{1}{2\pi|s|}$$

La première vient de $s^2+y^2\ge y^2$ et la seconde de $s^2+y^2\ge 2|s|y$. Pour $y\ge a>0$, la contribution de $|t|\le R$ est donc majorée en module par $B/(\pi a)$. Pour $|x|\ge u>R$, on a $|x-t|\ge u-R$ sur cet intervalle, d'où la borne $B/(2\pi(u-R))$. On peut prendre

$$\boxed{a=1+\frac{2B}{\pi\varepsilon}}$$

$$\boxed{u=R+1+\frac{B}{\pi\varepsilon}}$$

Chacune des deux bornes est alors au plus $\varepsilon/2$ dans le cas correspondant. Au bord $y=0$, la condition se réduit à $|x|\ge u$ et $\overline{\Phi}_f(x,0)=f(x)$ est de module au plus $\varepsilon/2$. **Ces choix conviennent sur tout $\overline{\Pi}_+$.**

### Q15

#### Solution

Si $|x|+y\ge u+a$, alors $|x|\ge u$ ou $y\ge a$. L'estimation de Q14 vaut donc dès que $|x|+y$ est assez grand. Dans $\overline{\Pi}_+$,

$$\boxed{\lim_{|x|+y\to+\infty}\overline{\Phi}_f(x,y)=0}$$

### Q16

#### Solution

L'application de $E_0$ dans $F$ est la restriction de celle de Q5b. Pour tout $x\in\mathbb R$, Q8 permet de passer à la limite en $y\downarrow 0$ dans l'inégalité $|\Phi_f(x,y)|\le\|\Phi_f\|_F$. On obtient $|f(x)|\le\|\Phi_f\|_F$. En prenant le supremum et en utilisant Q5b pour la borne inverse, on trouve

$$\boxed{\|\Phi_f\|_F=\|f\|_\infty}$$

L'espace $E_0$ contient des fonctions non nulles, par exemple $x\mapsto e^{-x^2}$. **La norme de l'application de $E_0$ dans $F$ vaut $1$.**

## Bilan

La convolution par le noyau de Poisson préserve la norme uniforme et donne une fonction harmonique sur le demi-plan ouvert dont la trace est $f$. À hauteur $y_0>0$, elle multiplie chaque coefficient de Fourier d'une donnée $2\pi$-périodique par $e^{-|n|y_0}$. Si la donnée tend vers zéro aux deux infinis, son prolongement tend vers zéro quand $|x|+y$ tend vers l'infini.

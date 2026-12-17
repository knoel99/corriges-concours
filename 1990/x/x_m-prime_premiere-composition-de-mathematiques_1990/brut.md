# X M prime — Première composition de mathématiques 1990 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures étudie d'abord les séries de Dirichlet par transformation d'Abel. Elle construit ensuite, par séparation des variables et développement en série de Fourier, des solutions de l'équation de la chaleur. Le dernier enjeu est la continuité du quotient $F(x,t)/t$ à l'origine.

## Partie I

### Q1

#### Solution

Fixons $z=x+iy$ de partie réelle strictement positive. On intègre la dérivée de $s\mapsto e^{-sz}$ sur $[\alpha,\beta]$.

$$e^{-\alpha z}-e^{-\beta z}=z\int_\alpha^\beta e^{-sz}\,ds$$

Comme $|e^{-sz}|=e^{-sx}$, l'inégalité triangulaire et le calcul de l'intégrale réelle donnent

$$\boxed{\bigl|e^{-\alpha z}-e^{-\beta z}\bigr|\le \frac{|z|}{x}\bigl(e^{-\alpha x}-e^{-\beta x}\bigr)}$$

### Q2

#### Solution

**a.** Posons $D_n=\sum_{k=n}^{\infty}a_k$ et $\delta_m=\sup_{n\ge m}|D_n|$. La convergence de $\sum a_n$ entraîne $\delta_m\to0$.

Pour des poids $w_n$, l'identité $a_n=D_n-D_{n+1}$ donne, si $m\le p$,

$$\sum_{n=m}^p a_n w_n=D_m w_m-D_{p+1}w_p+\sum_{m<n<p+1} D_n(w_n-w_{n-1})$$

On prend ici $w_n=e^{-\lambda_n z}$. Pour $z\in\Omega(\theta)\setminus\{0\}$, on a $|z|/x\le 1/\cos\theta$. La majoration de Q1 se télescope, puisque les $\lambda_n$ sont croissants.

$$\sum_{n=m+1}^p |w_n-w_{n-1}|\le \frac{e^{-\lambda_m x}-e^{-\lambda_p x}}{\cos\theta}$$

Les poids sont de module au plus $1$. À l'origine, ils valent tous $1$, donc la somme des différences est nulle. Pour tout le secteur, on obtient

$$\left|\sum_{n=m}^p a_ne^{-\lambda_n z}\right|\le\left(2+\frac{1}{\cos\theta}\right)\delta_m$$

**Le critère de Cauchy uniforme donne la convergence uniforme dans $\Omega(\theta)$.**

**b.** On note $P$ le demi-plan défini par $\operatorname{Re}(z)>0$. Chaque point de $P$ possède un voisinage inclus dans un secteur $\Omega(\theta)$ avec $\theta<\pi/2$. Les sommes partielles y sont continues.

Leur convergence uniforme donne la continuité de $f$ sur $P$, ainsi que sur chaque secteur, origine comprise. Par évaluation en $0$,

$$\boxed{\lim_{\substack{z\to0\\z\in\Omega(\theta)}} f(z)=\sum_{n=0}^{\infty}a_n}$$

### Q3

#### Solution

**a.** Fixons $\rho>0$ et $x_0>0$. Pour $x\ge x_0$, le poids $w_x(s)=s^\rho e^{-sx}$ est positif pour $s>0$. Il décroît dès que $s\ge\rho/x_0$.

Prenons $m$ tel que $\lambda_m\ge\rho/x_0$. Pour les poids $w_n=w_x(\lambda_n)$, la somme des différences en valeur absolue vaut $w_m-w_p$. L'identité d'Abel de Q2 donne

$$\left|\sum_{n=m}^p a_n\lambda_n^\rho e^{-\lambda_n x}\right|\le 2\delta_m\lambda_m^\rho e^{-\lambda_m x_0}$$

La fonction $s\mapsto s^\rho e^{-sx_0}$ est bornée sur $[0,+\infty[$. Le majorant tend donc vers zéro indépendamment de $p$ et $x$. **La convergence est uniforme sur $[x_0,+\infty[$.**

**b.** Pour chaque entier $k\ge 1$, la série des dérivées d'ordre $k$ converge uniformément sur tout segment de $]0,+\infty[$ par a). La série de départ y converge par Q2. Des applications successives du théorème de dérivation terme à terme donnent $f\in C^\infty(]0,+\infty[)$ et

$$\boxed{f^{(k)}(x)=\sum_{n=0}^\infty a_n(-\lambda_n)^k e^{-\lambda_n x}}$$

**c.** Supposons que $\sum |a_n|$ converge. Soit $M_{\rho,x_0}$ le supremum de $s^\rho e^{-sx_0}$ sur $[0,+\infty[$. Sur $[x_0,+\infty[$,

$$\bigl|a_n\lambda_n^\rho e^{-\lambda_n x}\bigr|\le M_{\rho,x_0}|a_n|$$

Cela donne directement la convergence normale en a). Le même argument à chaque ordre entier, avec la majoration $|a_n|$ à l'ordre zéro, donne la dérivation terme à terme en b).

### Q4

#### Solution

**a.** Fixons $x>0$, $\omega\in\mathbb R$ et $Y>0$. Le segment $\{x+iy:|y|\le Y\}$ appartient à $\Omega(\arctan(Y/x))$. La convergence uniforme sur ce secteur, conservée après multiplication par $e^{i\omega y}$, permet d'intégrer terme à terme. La moyenne étudiée est

$$g_Y(x,\omega)=\frac{1}{2Y}\int_{-Y}^Y f(x+iy)e^{i\omega y}\,dy$$

Pour $\omega=\lambda_n$, le facteur oscillant est constant. Pour $\omega\ne\lambda_n$, l'intégration sur $[-Y,Y]$ fournit un sinus. En posant $\operatorname{sinc}(u)=\sin(u)/u$ pour $u\ne0$ et $\operatorname{sinc}(0)=1$, on obtient

$$\boxed{g_Y(x,\omega)=\sum_{n=0}^\infty v_n(x,\omega,Y)}$$

Dans le cas $\omega=\lambda_n$,

$$v_n(x,\omega,Y)=a_ne^{-\lambda_n x}$$

Dans le cas $\omega\ne\lambda_n$,

$$v_n(x,\omega,Y)=a_ne^{-\lambda_n x}\frac{\sin((\lambda_n-\omega)Y)}{(\lambda_n-\omega)Y}$$

**b.** Pour $\lambda>\omega$, posons $u=(\lambda-\omega)Y$. Le poids de l'énoncé est

$$V(\lambda)=e^{-\lambda x}\operatorname{sinc}((\lambda-\omega)Y)$$

La dérivation du quotient donne

$$V'(\lambda)=e^{-\lambda x}\left[-x\operatorname{sinc}(u)+\frac{\cos u-\operatorname{sinc}(u)}{\lambda-\omega}\right]$$

On a $|\operatorname{sinc}(u)|\le1$ et $|\cos u|\le1$. Pour $\lambda\ge\omega+1$, il vient

$$\boxed{|V'(\lambda)|\le e^{-\lambda x}(x+2)}$$

**c.** Sur $[\lambda,\mu]$ avec $\mu>\lambda\ge\omega+1$, l'intégrale de la majoration précédente donne

$$\boxed{|V(\mu)-V(\lambda)|\le \frac{x+2}{x}\bigl(e^{-\lambda x}-e^{-\mu x}\bigr)}$$

Ainsi $B_1(x)=(x+2)/x$ convient.

**d.** Prenons $m$ assez grand pour que $\lambda_m\ge\omega+1$. On applique de nouveau l'identité d'Abel, cette fois à $w_n=V(\lambda_n)$ pour $n\ge m$.

Les deux termes de bord sont majorés chacun par $\delta_m e^{-\lambda_m x}$. Après application de c), on somme des différences qui se télescopent.

$$\left|\sum_{n=m}^p v_n(x,\omega,Y)\right|\le \delta_m\bigl(2+B_1(x)\bigr)e^{-\lambda_m x}$$

**La série converge uniformément pour $Y>0$**, à $x$ et $\omega$ fixés. On prend donc la limite de chaque terme quand $Y\to+\infty$.

Si $\omega$ n'est aucun des $\lambda_n$, la limite est nulle. Si $\omega=\lambda_j$, un seul terme subsiste.

$$\boxed{\lim_{Y\to+\infty}g_Y(x,\lambda_j)=a_je^{-\lambda_j x}}$$

**e.** Pour un $x>0$ fixé, la connaissance de $f$ détermine toutes les moyennes $g_Y(x,\lambda_j)$. La formule précédente donne

$$\boxed{a_j=e^{\lambda_j x}\lim_{Y\to+\infty}g_Y(x,\lambda_j)}$$

**L'application $(a_n)_{n\ge0}\mapsto f$ est injective.**

## Partie II

On note $L=\pi/2$, $m_n=2n+1$ et $Q=[0,+\infty[^2$. L'équation à satisfaire dans l'intérieur de $Q$ est $\partial_t^2F=\partial_xF$.

Les conditions de bord sont $F(x,0)=0$ et $\partial_tF(x,L)=0$ pour $x>0$.

### Q5

#### Solution

La normalisation impose $F(0,L)\ne0$. Pour une solution séparée, on peut donc choisir les facteurs

$$\varphi(x)=\frac{F(x,L)}{F(0,L)}$$

$$\psi(t)=F(0,t)$$

Alors $\varphi(0)=1$. Par continuité, on peut fixer $x_*>0$ tel que $\varphi(x_*)\ne0$.

L'écriture $\psi(t)=F(x_*,t)/\varphi(x_*)$ fournit la régularité en $t$ sur $]0,+\infty[$. La régularité de $\varphi$ en $x>0$ se lit dans sa définition.

Évaluée à $t=L$, l'équation donne $\varphi'=c\varphi$ avec $c=\psi''(L)/\psi(L)$. Par continuité en zéro, $\varphi(x)=e^{cx}$.

L'équation évaluée en $x_*$ donne alors $\psi''=c\psi$. Le coefficient $c$ est réel. En effet, la croissance demandée rend $\psi$ réelle au voisinage de zéro, et une solution non nulle de cette équation ne peut s'annuler sur tout cet intervalle. On peut y évaluer le rapport $\psi''/\psi$ en un point où $\psi$ est non nulle.

Les conditions de bord donnent $\psi(0)=0$ et $\psi'(L)=0$.

Pour $c=0$, la première impose un multiple de $t$, et la seconde annule ce multiple. Pour $c>0$, la première impose un multiple de $\sinh(\sqrt c\,t)$, que la seconde annule également. Ces deux cas contredisent $\psi(L)\ne0$.

Pour $c=-\kappa^2<0$, la condition en zéro impose $\psi(t)=A\sin(\kappa t)$ avec $A\ne0$.

Celle en $L$ impose $\cos(\kappa L)=0$. Ainsi, $\kappa=m_n$ pour un $n\ge0$.

Puis $|\psi(L)|=1$ impose $|A|=1$ et la croissance à l'origine donne $A=1$. Réciproquement, chaque produit ainsi obtenu satisfait l'équation et toutes les conditions.

$$\boxed{F_n(x,t)=e^{-m_n^2 x}\sin(m_n t)}$$

### Q6

#### Solution

**a.** Posons $J(t)=t h(t)$ sur $[0,L]$. Sur ce premier intervalle, définissons $H=J$. Sur $[L,\pi]$, posons

$$H(t)=J(\pi-t)$$

Prolongeons par imparité sur $[-\pi,\pi]$, puis par $2\pi$-périodicité. Comme $J(0)=0$, les raccords en $0$ et en $\pm\pi$ sont continus. La réflexion assure la continuité en $L$.

La fonction est continue et de classe $C^1$ par morceaux. L'imparité annule tous les coefficients en cosinus, terme constant compris. La symétrie $H(\pi-t)=H(t)$ sur $[0,\pi]$ annule les coefficients des sinus de fréquence paire.

**b.** Pour un entier impair $m_n$, la réflexion conserve $\sin(m_n t)$. L'imparité puis la réflexion dans l'intégrale du coefficient de Fourier donnent

$$\boxed{b_n=\frac{4}{\pi}\int_0^L t h(t)\sin(m_n t)\,dt}$$

Une intégration par parties, avec $J(0)=0$ et $\cos(m_nL)=0$, donne aussi

$$m_n b_n=\frac{4}{\pi}\int_0^L J'(t)\cos(m_n t)\,dt$$

**c.** Les $\sqrt{4/\pi}\cos(m_n t)$ sont orthonormaux sur $[0,L]$ pour le produit scalaire intégral. Cela se vérifie en développant les produits en sommes de cosinus. La norme de chaque projection orthogonale finie de $J'$ est au plus celle de $J'$. En passant à la limite,

$$\sum_{n=0}^{\infty}|m_n b_n|^2\le\frac{4}{\pi}\int_0^L |J'(t)|^2\,dt$$

Cauchy–Schwarz et la convergence de $\sum m_n^{-2}$ donnent $\sum|b_n|<\infty$. Comme $|F_n|\le1$ sur $Q$, la série suivante converge normalement sur $Q$.

$$\boxed{F(x,t)=\sum_{n=0}^\infty b_n e^{-m_n^2 x}\sin(m_n t)}$$

Pour identifier la trace, on établit la convergence de Fourier par un calcul élémentaire. Soit $A$ une fonction $2\pi$-périodique de classe $C^1$ par morceaux. On note $S_N(A)$ sa somme de Fourier jusqu'à la fréquence $N$. La somme trigonométrique finie donne le noyau

$$\mathcal D_N(u)=\frac{\sin((N+\tfrac12)u)}{\sin(u/2)}$$

Ce noyau vaut $1+2\sum_{k=1}^N\cos(ku)$, donc son intégrale sur une période vaut $2\pi$. Posons $M=\tfrac12(A(t^+)+A(t^-))$. En écrivant $S_N(A)$ à partir des intégrales des coefficients, on groupe les contributions de $u$ et de $-u$. On obtient

$$S_N(A)(t)-M=\frac{1}{2\pi}\int_0^\pi\frac{A(t+u)+A(t-u)-2M}{\sin(u/2)}\sin((N+\tfrac12)u)\,du$$

Le quotient dans l'intégrande est borné et continu par morceaux, avec une limite finie en zéro par les dérivées unilatérales. On l'approche en intégrale de la valeur absolue par des fonctions en escalier. Sur chaque intervalle d'un tel escalier, l'intégrale du sinus tend vers zéro. L'erreur d'approximation est majorée uniformément en $N$ par l'erreur en intégrale. Ainsi $S_N(A)(t)\to M$. Appliqué à la fonction continue $H$, ce calcul donne

$$\boxed{F(0,t)=H(t)}$$

En particulier, $F(0,t)=t h(t)$ sur $[0,L]$. Le même calcul de convergence appliqué à tout prolongement admissible de Q6.a montre son unicité. Sa série impose l'imparité et la symétrie par rapport à $L$, donc ses valeurs sur $[0,L]$ déterminent toutes les autres.

**d.** La convergence normale sur $Q$ donne la continuité de $F$. Pour tout $\delta>0$, les facteurs $m_n^j e^{-\delta m_n^2}$ sont bornés, pour $j=1,2$.

Comme $\sum |b_n|$ converge, on peut dériver terme à terme sur la bande $x\ge\delta$. On dérive une fois en $x$ et deux fois en $t$.

Les dérivées sont continues jusque sur $t=0$ du côté droit. Chacun des termes vérifie l'équation et les séries pour $\partial_xF$ et $\partial_t^2F$ coïncident.

Les valeurs de bord viennent de $\sin(0)=0$ et de $\cos(m_nL)=0$. **Toutes les conditions de la partie II sont vérifiées.**

**e.** Pour $t>0$, on pose $G(x,t)=F(x,t)/t$. Pour $x>0$, on définit $G(x,0)=\partial_t F(x,0)$, où la dérivée est prise à droite.

Sur $x>0$ et $t\ge0$, le théorème fondamental de l'analyse donne

$$G(x,t)=\int_0^1\partial_t F(x,ut)\,du$$

La continuité de $\partial_t F$ sur chaque bande $x\ge\delta>0$ donne la continuité de cette expression jusque sur $t=0$. Sur $t>0$, la continuité résulte du quotient.

On a donc $F=tG$ avec $G$ continue sur $Q^*=Q\setminus\{(0,0)\}$. Les deux expressions de $G$ donnent sur $Q^*$

$$G(x,t)=\sum_{n=0}^\infty m_n b_n e^{-m_n^2 x}\operatorname{sinc}(m_n t)$$

À $t=0$ et $x>0$, cette dernière formule vient de la dérivation terme à terme.

### Q7

#### Solution

**a.** Pour $h=1$, on a $J'=1$. La formule de Q6.b donne $b_n=4(-1)^n/(\pi m_n^2)$. Ainsi

$$\boxed{F(x,t)=\frac{4}{\pi}\sum_{n=0}^\infty\frac{(-1)^n}{m_n^2}e^{-m_n^2 x}\sin(m_n t)}$$

**b.** La fonction paire $h_1$ de l'énoncé a une moyenne nulle. Ses coefficients en sinus sont nuls. Pour $k\ge1$, en séparant l'intégrale en $L$, le coefficient de $\cos(kt)$ vaut

$$a_k(h_1)=\frac{4}{\pi k}\sin(kL)$$

Sa série de Fourier est donc

$$\frac{4}{\pi}\sum_{n=0}^\infty\frac{(-1)^n}{m_n}\cos(m_n t)$$

Elle converge vers $h_1(t)$ aux points de continuité et vers zéro aux points de saut, d'après le calcul de Q6.c. En évaluant en zéro, il vient

$$\boxed{\sum_{n=0}^\infty\frac{(-1)^n}{2n+1}=\frac{\pi}{4}}$$

**c.** Pour $s\ge1$, le terme de l'énoncé s'écrit, y compris lorsque $t=0$,

$$U_{x,t}(s)=\frac{e^{-xs^2}\operatorname{sinc}(ts)-1}{s}$$

Pour $t>0$, on dérive le quotient en sinus. Le calcul direct pour $t=0$ donne la même expression.

$$U_{x,t}'(s)=-2x e^{-xs^2}\operatorname{sinc}(ts)+\frac{1+e^{-xs^2}\bigl(\cos(ts)-2\operatorname{sinc}(ts)\bigr)}{s^2}$$

Il en résulte

$$|U_{x,t}'(s)|\le 2x e^{-xs^2}+\frac{4}{s^2}$$

Le majorant est intégrable sur $[1,+\infty[$, son premier terme étant nul si $x=0$. Les intervalles $[4n+1,4n+3]$ sont disjoints et la différence de $U_{x,t}$ aux extrémités est majorée en valeur absolue par l'intégrale de $|U_{x,t}'|$ sur l'intervalle. **La série des différences en valeur absolue converge.**

**d.** Pour $p\ge0$, la même comparaison à partir de $4p+1$ donne

$$\sum_{k=p}^\infty |U_{x,t}(4k+1)-U_{x,t}(4k+3)|\le\int_{4p+1}^\infty\left(2x e^{-xs^2}+\frac{4}{s^2}\right)\,ds$$

Pour $x>0$, le changement de variable $v=s\sqrt{x}$ majore l'intégrale gaussienne par $K\sqrt{x}$, avec

$$K=2\int_0^\infty e^{-v^2}\,dv$$

La constante est indépendante des paramètres. Pour $x=0$, la contribution gaussienne est nulle. On obtient

$$\boxed{\sum_{k=p}^\infty |U_{x,t}(4k+1)-U_{x,t}(4k+3)|\le K\sqrt{x}+\frac{4}{4p+1}}$$

**e.** Notons $G_1$ la fonction $G$ pour $h=1$. En soustrayant la somme trouvée en b) de la série de Q6.e avec les coefficients de a), puis en groupant les indices consécutifs deux à deux, on trouve sur $Q^*$

$$G_1(x,t)-1=\frac{4}{\pi}\sum_{k=0}^\infty\bigl(U_{x,t}(4k+1)-U_{x,t}(4k+3)\bigr)$$

Pour $s$ fixé, $U_{x,t}(s)$ tend vers zéro lorsque $(x,t)\to(0,0)$. Pour un $p$ fixé, les $p$ premiers couples tendent donc à zéro.

Par d), la limite supérieure de la valeur absolue du membre de gauche est au plus $16/(\pi(4p+1))$. En faisant tendre $p$ vers l'infini, on obtient la continuité sur $Q$ avec **$G_1(0,0)=1$**.

### Q8

#### Solution

**a.** Supposons $h$ de classe $C^2$ sur $[0,L]$. On intègre par parties la formule de Q6.b pour $m_n b_n$. Comme $\sin(m_n L)=(-1)^n$ et $\sin(0)=0$, on obtient

$$\boxed{m_n^2 b_n=(-1)^n c+\beta_n}$$

$$c=\frac4\pi J'(L)$$

$$\beta_n=-\frac4\pi\int_0^L J''(t)\sin(m_n t)\,dt$$

Ici $J'(L)=h(L)+Lh'(L)$. Les $\sqrt{4/\pi}\sin(m_n t)$ sont orthonormaux sur $[0,L]$, comme on le vérifie par les formules de produits de sinus. L'inégalité de projection orthogonale finie donne

$$\sum_{n=0}^\infty\beta_n^2\le\frac4\pi\int_0^L |J''(t)|^2\,dt$$

Comme $\sum m_n^{-2}$ converge, Cauchy–Schwarz donne la convergence de $\sum |\beta_n|/m_n$. **La série demandée converge absolument.**

**b.** Sur $Q^*$, la formule de Q6.e et la décomposition de a) donnent

$$G(x,t)=\frac{\pi c}{4}G_1(x,t)+\sum_{n=0}^\infty\frac{\beta_n}{m_n}e^{-m_n^2x}\operatorname{sinc}(m_n t)$$

Le premier terme se prolonge continûment par Q7.e. La série du second converge normalement sur $Q$ par a), donc définit une fonction continue sur $Q$. Sur l'axe $x=0$, on a $G(0,t)=h(t)$ pour $0<t\le L$. La continuité de $h$ en zéro identifie la valeur du prolongement.

$$\boxed{G(0,0)=h(0)}$$

**c.** Par Q6, la trace est $H(t)/t$. Pour $0<t\le L$,

$$\boxed{G(0,t)=h(t)}$$

Pour $L\le t\le\pi$, la réflexion donne

$$\boxed{G(0,t)=\frac{\pi-t}{t}h(\pi-t)}$$

Notons $g$ cette trace. Sa dérivée à gauche en $L$ est $h'(L)$. En dérivant $J(\pi-t)/t$ à droite, on obtient

$$g'(L^+)=-\frac{J'(L)}{L}-\frac{J(L)}{L^2}$$

Comme $J(L)=Lh(L)$, le saut demandé est

$$\boxed{g'(L^+)-g'(L^-)=-\frac{2J'(L)}{L}}$$

Ce saut vaut $-c$.

**d.** Soit $T$ la somme de la série comportant le coefficient $(-1)^n c$. Par Q7.a, $T(t)=\frac{\pi c}{4}G_1(0,t)$. La formule de c), appliquée à $h=1$, donne pour $0<t\le L$

$$\boxed{T(t)=h(L)+Lh'(L)}$$

Pour $L\le t\le\pi$,

$$\boxed{T(t)=\bigl(h(L)+Lh'(L)\bigr)\frac{\pi-t}{t}}$$

La dérivée gauche est nulle en $L$. La dérivée droite vaut $-2J'(L)/L$, soit le même saut $-c$ qu'en c).

On pouvait le prévoir en dérivant le reste. Sur chaque $[\varepsilon,\pi]$ avec $0<\varepsilon<L$, la dérivée du terme d'indice $n$ du reste est

$$\frac{\beta_n\cos(m_n t)}{m_n t}-\frac{\beta_n\sin(m_n t)}{m_n^2t^2}$$

La somme des majorants $|\beta_n|/(\varepsilon m_n)+|\beta_n|/(\varepsilon^2m_n^2)$ converge par a). La série du reste converge elle aussi uniformément sur ce segment par a). Par dérivation terme à terme, le reste est $C^1$ au voisinage de $L$ et sa dérivée a un saut nul.

## Bilan

La transformation d'Abel donne la convergence uniforme dans les secteurs et l'extraction des coefficients par moyenne oscillante. Les conditions de bord sélectionnent les modes impairs. Leur superposition conduit à un quotient prolongeable en $(0,0)$ par la valeur $h(0)$ sous l'hypothèse $h\in C^2$. Sur la trace $x=0$, le saut de dérivée en $\pi/2$ est gouverné par $(t h(t))'$ en ce point.

# Centrale-Supélec PC — Maths 1 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve dure 4 heures, calculatrices autorisées. Les 41 questions étudient l'équation de diffusion $\partial_t f=\partial_x^2 f$. La partie I calcule la transformée de Fourier d'une gaussienne ; la partie II en déduit l'unicité de la solution à donnée initiale gaussienne dans la classe imposée. La partie III détermine la condition de stabilité d'un schéma explicite. La partie IV interprète cette condition à l'aide d'une marche aléatoire.

## Partie I — Préliminaires

**I.A — Quelques propriétés de $g_\sigma$.** On fixe $\sigma>0$ et l'on pose
$$g_\sigma(x)=\frac{1}{\sigma\sqrt{2\pi}}\exp\left(-\frac{x^2}{2\sigma^2}\right).$$

### Q1
#### Solution

La fonction $g_\sigma$ est continue et positive. Pour $|x|\geq 1$, on a $x^2\geq |x|$, donc
$$g_\sigma(x)\leq \frac{1}{\sigma\sqrt{2\pi}}\exp\left(-\frac{|x|}{2\sigma^2}\right).$$
Ce majorant est intégrable sur les deux demi-droites, et $g_\sigma$ est intégrable sur le segment $[-1,1]$. Ainsi **$g_\sigma$ est intégrable sur $\mathbb R$.**

### Q2
#### Solution

Le changement de variable $x=\sigma\sqrt{2}\,u$ donne
$$\int_{\mathbb R}g_\sigma(x)\,\mathrm{d}x=\frac{1}{\sqrt{\pi}}\int_{\mathbb R}e^{-u^2}\,\mathrm{d}u.$$
D'après la valeur admise,
$$\boxed{\int_{\mathbb R}g_\sigma(x)\,\mathrm{d}x=1}$$

### Q3
#### Solution

Par dérivation,
$$\begin{aligned}
g_\sigma'(x)&=-\frac{x}{\sigma^2}g_\sigma(x),\\
g_\sigma''(x)&=\frac{x^2-\sigma^2}{\sigma^4}g_\sigma(x).
\end{aligned}$$
La courbe est une **cloche symétrique par rapport à l'axe des ordonnées**, d'asymptote $y=0$ aux deux infinis. Elle croît strictement jusqu'au maximum $g_\sigma(0)=1/(\sigma\sqrt{2\pi})$, puis décroît strictement. Elle est convexe pour $|x|>\sigma$ et concave pour $|x|<\sigma$. Les deux seuls zéros de $g_\sigma''$ sont donc des changements de signe ; les points d'inflexion sont
$$\boxed{P_\pm=\left(\pm\sigma,\frac{e^{-1/2}}{\sigma\sqrt{2\pi}}\right)}$$

**I.B —** Soit $f:\mathbb R\to\mathbb C$ continue et intégrable. On note $E_\xi(x)=e^{-2i\pi\xi x}$.

### Q4
#### Solution

Pour tout $\xi\in\mathbb R$, le produit $fE_\xi$ est continu et $|f(x)E_\xi(x)|=|f(x)|$. Ainsi **$fE_\xi$ est intégrable sur $\mathbb R$** ; son intégrale définit $\mathcal F(f)(\xi)$.

### Q5
#### Solution

Pour toute suite réelle $\xi_n\to\xi$, les fonctions $fE_{\xi_n}$ convergent simplement vers $fE_\xi$ et sont dominées en module par $|f|$, intégrable. Par convergence dominée, $\mathcal F(f)(\xi_n)\to\mathcal F(f)(\xi)$. Ainsi **$\mathcal F(f)$ est continue sur $\mathbb R$.**

**I.C —** On suppose $f$ de classe $\mathcal C^1$, avec $f$ et $f'$ intégrables sur $\mathbb R$.

### Q6
#### Solution

L'identité $f(x)=f(0)+\int_0^x f'(u)\,\mathrm{d}u$ et l'intégrabilité de $f'$ donnent une limite finie de $f$ à chaque infini. Si l'une de ces limites était $\ell\neq 0$, alors $|f|$ serait minorée par $|\ell|/2$ sur une demi-droite, contrairement à son intégrabilité. Ainsi
$$\boxed{\lim_{x\to\pm\infty}f(x)=0}$$

### Q7
#### Solution

Une intégration par parties sur $[-R,R]$ donne
$$\int_{-R}^R f'(x)E_\xi(x)\,\mathrm{d}x
=[f(x)E_\xi(x)]_{-R}^R+2i\pi\xi\int_{-R}^R f(x)E_\xi(x)\,\mathrm{d}x.$$
Le terme de bord tend vers zéro par Q6, et les deux intégrales convergent absolument lorsque $R\to+\infty$. Donc
$$\boxed{\mathcal F(f')(\xi)=2i\pi\xi\,\mathcal F(f)(\xi)}$$

**I.D — Moments et transformée de Fourier de la gaussienne.**

### Q8
#### Solution

Pour tout $p\in\mathbb N$, la croissance comparée donne $|x|^{2p+2}e^{-x^2}\to 0$ aux deux infinis. Ainsi $x^{2p}e^{-x^2}=o(1/x^2)$ aux deux infinis. La fonction étant continue sur $\mathbb R$, **elle y est intégrable.**

### Q9
#### Solution

Dans $M_{p+1}$, on intègre $xe^{-x^2}$ en $-e^{-x^2}/2$ et on dérive $x^{2p+1}$. Le terme de bord est nul aux deux infinis, d'où
$$\boxed{M_{p+1}=\frac{2p+1}{2}\,M_p}$$
Or $M_0=\sqrt{\pi}$. Le produit des $p$ premiers entiers impairs vaut $(2p)!/(2^p p!)$. En itérant la relation,
$$\boxed{M_p=\frac{\sqrt{\pi}(2p)!}{2^{2p}p!}}$$

### Q10
#### Solution

La série entière du cosinus converge sur $\mathbb R$. En la prenant en $2\pi\xi x$ puis en multipliant par $e^{-x^2}$, on obtient l'égalité demandée avec
$$\boxed{c_p(\xi)=\frac{(-1)^p(2\pi\xi)^{2p}}{(2p)!}}$$

### Q11
#### Solution

La fonction $x\mapsto e^{-x^2}\sin(2\pi\xi x)$ est impaire et intégrable : son intégrale est nulle. Pour la partie réelle, Q9 donne
$$\sum_{p=0}^\infty |c_p(\xi)|M_p
=\sqrt{\pi}\sum_{p=0}^\infty\frac{(\pi^2\xi^2)^p}{p!}<\infty.$$
La série de Q10 peut donc être intégrée terme à terme. La somme des intégrales est $\sqrt{\pi}\sum_{p\geq 0}(-\pi^2\xi^2)^p/p!$, d'où
$$\boxed{\int_{\mathbb R}e^{-x^2}e^{-2i\pi\xi x}\,\mathrm{d}x
=\sqrt{\pi}\,e^{-\pi^2\xi^2}}$$

### Q12
#### Solution

Par le changement $x=\sqrt{2}\,\sigma u$ et Q11,
$$\begin{aligned}
\mathcal F(g_\sigma)(\xi)
&=\frac{1}{\sqrt{\pi}}\int_{\mathbb R}e^{-u^2}e^{-2i\pi(\sqrt{2}\sigma\xi)u}\,\mathrm{d}u\\
&=e^{-2\pi^2\sigma^2\xi^2}.
\end{aligned}$$
Avec $\sigma'=1/(2\pi\sigma)$, l'exposant vaut $-\xi^2/(2\sigma'^2)$. Ainsi
$$\boxed{\mathcal F(g_\sigma)=\sigma'\sqrt{2\pi}\,g_{\sigma'}}$$

## Partie II — Équation de diffusion avec une condition initiale gaussienne

### Q13
#### Solution

Posons $v=\sigma^2+2t$ et $u(t,x)=g_{\sqrt v}(x)$. Comme $v>0$, la fonction $u$ est de classe $\mathcal C^2$. Par dérivation de $(2\pi v)^{-1/2}e^{-x^2/(2v)}$,
$$\begin{aligned}
\partial_t u&=\left(-\frac1v+\frac{x^2}{v^2}\right)u,\\
\partial_x u&=-\frac{x}{v}u,\\
\partial_x^2 u&=\left(-\frac1v+\frac{x^2}{v^2}\right)u.
\end{aligned}$$
Ainsi $\partial_t u=\partial_x^2 u$. Lorsque $t\to0^+$, $v\to\sigma^2$, donc $u(t,x)\to g_\sigma(x)$ pour tout $x$. **Les conditions i et iii sont vérifiées.**

**II.A —** Dans la suite, $f$ vérifie i, ii et iii ; $\widehat f$ désigne sa transformée de Fourier en espace.

### Q14
#### Solution

Fixons $t>0$ et choisissons $T>t$. Pour tout $\xi$, le produit $f(t,\cdot)E_\xi$ est continu, de module $|f(t,\cdot)|$ dominé par $\phi_T$ d'après ii. **Il est donc intégrable.**

### Q15
#### Solution

Si $t_n>0$ tend vers zéro, on peut choisir $T$ supérieur à tous les $t_n$. Par iii, $f(t_n,x)E_\xi(x)\to g_\sigma(x)E_\xi(x)$ pour tout $x$. La domination par $\phi_T$ permet d'intégrer cette limite. Pour toute telle suite, on obtient la même limite, donc
$$\boxed{\lim_{t\to0^+}\widehat f(t,\xi)=\widehat g_\sigma(\xi)}$$

### Q16
#### Solution

À $\xi$ fixé, l'intégrande est de classe $\mathcal C^1$ en $t$. Sur $0<t<T$, le module de sa dérivée est $|\partial_t f(t,x)|$, soit $|\partial_x^2 f(t,x)|$ par i. Il est donc majoré par $\psi_T(x)$, intégrable d'après ii. Comme l'intégrande est intégrable par Q14, le théorème de dérivation sous le signe intégral donne, pour tout $t>0$ en choisissant $T>t$,
$$\boxed{\partial_t\widehat f(t,\xi)=\int_{\mathbb R}\partial_t f(t,x)e^{-2i\pi\xi x}\,\mathrm{d}x}$$

### Q17
#### Solution

À $t$ fixé, $f(t,\cdot)$ et ses dérivées spatiales d'ordres 1 et 2 sont continues et intégrables par ii. Q7 s'applique donc successivement à $\partial_x f(t,\cdot)$ et à $f(t,\cdot)$. En utilisant Q16 et i,
$$\begin{aligned}
\partial_t\widehat f(t,\xi)&=\mathcal F(\partial_x^2 f(t,\cdot))(\xi)\\
&=(2i\pi\xi)^2\widehat f(t,\xi).
\end{aligned}$$
Ainsi
$$\boxed{\partial_t\widehat f(t,\xi)=-4\pi^2\xi^2\widehat f(t,\xi)}$$

**II.B — Résolution en temps.**

### Q18
#### Solution

Par Q17, la dérivée de $t\mapsto e^{4\pi^2\xi^2t}\widehat f(t,\xi)$ est nulle sur $]0,+\infty[$. Sa valeur constante $K(\xi)$ est a priori complexe. Sa partie imaginaire est nulle : lorsque $t\to0^+$, l'exponentielle tend vers 1 et $\widehat f(t,\xi)$ tend, par Q15, vers $\widehat g_\sigma(\xi)$, réel d'après Q12. Ainsi $K(\xi)\in\mathbb R$ et
$$\boxed{\widehat f(t,\xi)=K(\xi)e^{-4\pi^2\xi^2t}}$$

### Q19
#### Solution

En passant à la limite $t\to0^+$ dans Q18 et en appliquant Q15, puis Q12, on obtient
$$\boxed{K(\xi)=\widehat g_\sigma(\xi)=e^{-2\pi^2\sigma^2\xi^2}}$$

**II.C — Identification de la solution.**

### Q20
#### Solution

La forme gaussienne de Q12 s'écrit $K(\xi)=\nu_\sigma e^{-2\pi^2\sigma^2\xi^2}$ avec un préfacteur réel indépendant de $\xi$. En multipliant par le facteur temporel de Q18, il vient
$$\boxed{\widehat f(t,\xi)=\nu_\sigma e^{-2\pi^2(\sigma^2+2t)\xi^2}}$$

### Q21
#### Solution

À la fréquence nulle, le préfacteur est $K(0)$, c'est-à-dire l'intégrale de $g_\sigma$. Par Q2,
$$\boxed{\nu_\sigma=1}$$

### Q22
#### Solution

Fixons $t>0$ et posons $s=\sqrt{\sigma^2+2t}$. Par Q12, $\widehat g_s(\xi)=c_s e^{-2\pi^2s^2\xi^2}$ avec $c_s=\widehat g_s(0)\neq 0$ par Q2. D'après Q20, $f(t,\cdot)$ et $(\nu_\sigma/c_s)g_s$ ont donc même transformée. Ces fonctions sont réelles, continues et intégrables. L'injectivité admise donne
$$\boxed{f(t,\cdot)=\lambda_{t,\sigma}g_{\sqrt{\sigma^2+2t}}}$$
avec $\lambda_{t,\sigma}=\nu_\sigma/c_s$.

### Q23
#### Solution

On a $I(t)=\widehat f(t,0)$. D'après Q17 à $\xi=0$, $I'(t)=0$ sur $]0,+\infty[$. Ainsi **$I$ est constante.**

### Q24
#### Solution

Par Q15 à $\xi=0$ et Q2, la limite de $I(t)$ en $0^+$ est 1. Donc $I(t)=1$ d'après Q23. L'intégration de l'égalité de Q22 donne $I(t)=\lambda_{t,\sigma}$ car $g_{\sqrt{\sigma^2+2t}}$ a pour intégrale 1. Finalement,
$$\boxed{f(t,\cdot)=g_{\sqrt{\sigma^2+2t}}\qquad(t>0)}$$
C'est l'unique solution dans la classe prescrite, l'existence résultant de Q13 et de la domination admise.

## Partie III — Étude numérique

**III.A — Quotients aux différences.**

### Q25
#### Solution

À $x$ fixé, par définition de la dérivée de $f(\cdot,x)$ en $t$,
$$\boxed{\lim_{\theta\to0}\frac{f(t+\theta,x)-f(t,x)}{\theta}=\partial_t f(t,x)}$$

### Q26
#### Solution

À $t$ fixé, la formule de Taylor-Young en $x$ donne
$$f(t,x\pm h)=f(t,x)\pm h\partial_x f(t,x)+\frac{h^2}{2}\partial_x^2 f(t,x)+o(h^2).$$
En additionnant puis en retranchant $2f(t,x)$, les termes d'ordre un s'annulent. Après division par $h^2$,
$$\boxed{\lim_{h\to0}\frac{f(t,x+h)-2f(t,x)+f(t,x-h)}{h^2}=\partial_x^2 f(t,x)}$$

**III.B —** On pose $\delta=1/(q+1)$ et $r=\tau/\delta^2$, avec $q\geq 2$ et $\tau>0$.

### Q27
#### Solution

Pour $1\leq k\leq q$, la relation du schéma se récrit
$$f_{n+1}(k)=(1-2r)f_n(k)+r\big(f_n(k-1)+f_n(k+1)\big).$$
La somme des voisins est $(BF_n)_k$, y compris pour $k=1$ et $k=q$ puisque les valeurs de bord sont nulles. Par définition de $A$,
$$\boxed{F_{n+1}=AF_n}$$

### Q28
#### Solution

$B$ est symétrique réelle, ainsi que $A=(1-2r)I_q+rB$. Par le théorème spectral, **$A$ et $B$ sont diagonalisables sur $\mathbb R$.** En itérant Q27 à partir de $F_0$, on obtient par récurrence
$$\boxed{F_n=A^nF_0}$$

### Q29
#### Solution

Dans une base orthonormée de vecteurs propres $u_j$ de $A$, écrivons $F_0=\sum_j a_j u_j$ et notons $\alpha_j$ les valeurs propres correspondantes. Alors
$$\|F_n\|_2^2=\sum_{j=1}^q |a_j|^2|\alpha_j|^{2n}.$$
Si tous les $|\alpha_j|$ sont au plus 1, cette norme est bornée par $\|F_0\|_2$ après prise de la racine carrée. Si $|\alpha_j|>1$ pour un indice, le choix $F_0=u_j$ donne une norme qui tend vers l'infini. Ainsi
$$\boxed{(F_n)\text{ bornée pour tout }F_0\ \Longleftrightarrow\ \operatorname{Sp}(A)\subset[-1,1]}$$

### Q30
#### Solution

Soit $m$ tel que $|y_m|=\max_j|y_j|>0$. La ligne $m$ de $BY=\lambda Y$ comporte au plus deux termes non nuls dans la somme définissant $(BY)_m$, d'où $|\lambda|\,|y_m|\leq 2|y_m|$. Comme $\lambda$ est réelle, **$\lambda\in[-2,2]$**. Le cosinus prend toutes les valeurs de $[-1,1]$ sur $[0,\pi]$, donc
$$\boxed{\lambda=2\cos\theta\text{ pour un }\theta\in[0,\pi]}$$

### Q31
#### Solution

Avec $y_0=y_{q+1}=0$, la ligne $k$ de $BY=\lambda Y$ donne $y_{k-1}+y_{k+1}=\lambda y_k$, même aux indices extrêmes. Ainsi
$$\boxed{y_{k-1}-\lambda y_k+y_{k+1}=0\qquad(1\leq k\leq q)}$$

### Q32
#### Solution

On a $y_1\neq 0$, sinon la récurrence de Q31 et $y_0=0$ imposeraient $Y=0$. Si $\lambda=\pm2$, cette récurrence donne par induction $y_k=k(\lambda/2)^{k-1}y_1$ pour $k\geq 1$ jusqu'à $q+1$, en contradiction avec $y_{q+1}=0$.

Ainsi $0<\theta<\pi$. Par la formule d'addition du sinus, la suite de terme $y_1\sin(k\theta)/\sin\theta$ satisfait la récurrence et a les bonnes valeurs aux rangs 0 et 1. Elle coïncide donc avec $(y_k)$. Il vient $\sin((q+1)\theta)=0$. Comme $0<\theta<\pi$,
$$\boxed{\lambda=2\cos\left(\frac{j\pi}{q+1}\right)\text{ pour un }j\in\{1,\ldots,q\}}$$

### Q33
#### Solution

Pour $1\leq j\leq q$, posons $\theta_j=j\pi/(q+1)$ et
$$v_j=\begin{pmatrix}\sin\theta_j\\ \vdots\\ \sin(q\theta_j)\end{pmatrix}.$$
Sa première composante est non nulle. Les valeurs prolongées aux rangs 0 et $q+1$ sont nulles. La formule d'addition du sinus donne donc $Bv_j=2\cos(\theta_j)v_j$. Ces $q$ valeurs propres sont distinctes par stricte décroissance du cosinus sur $[0,\pi]$. Ainsi **$(v_1,\ldots,v_q)$ est une base propre** et
$$\boxed{\operatorname{Sp}(B)=\left\{2\cos\left(\frac{j\pi}{q+1}\right):1\leq j\leq q\right\}}$$

### Q34
#### Solution

Sur $v_j$, la valeur propre de $A$ est $\alpha_j=1-2r+2r\cos\theta_j$. Toutes sont inférieures à 1 car $r>0$. La plus petite, atteinte pour $j=q$, vaut
$$\alpha_q=1-2r\left(1+\cos\frac{\pi}{q+1}\right).$$
Si $r\leq 1/2$, elle est au moins égale à $1-4r\geq-1$. Si $r>1/2$, elle tend, à $r$ fixé et lorsque $q\to\infty$, vers $1-4r<-1$ ; elle est donc inférieure à $-1$ pour certains $q$. Par Q29, la condition nécessaire et suffisante de stabilité pour tout $q$ et tout $F_0$ est
$$\boxed{0<r\leq\frac12}$$

## Partie IV — Équation de diffusion et marche aléatoire

**IV.A — Loi de la position.**

### Q35
#### Solution

$Y_n$ est l'indicatrice de $X_n=1$ ; c'est une variable de Bernoulli de paramètre $1/2$. Les $Y_j$ sont indépendantes comme fonctions respectives des $X_j$ indépendantes. Leur somme $Z_n$ est donc binomiale :
$$\boxed{Y_n\sim\mathcal B(1/2),\qquad Z_n\sim\mathcal B(n,1/2)}$$

### Q36
#### Solution

Comme $X_j=2Y_j-1$, on a $S_n=2Z_n-n$. Ainsi $S_n+n$ est pair. **Si $n$ et $k$ sont de parités différentes, $\mathbb P(S_n=k)=0$.**

### Q37
#### Solution

Si $-n\leq k\leq n$ est de même parité que $n$, l'entier $j=(k+n)/2$ appartient à $\{0,\ldots,n\}$. L'événement $S_n=k$ équivaut à $Z_n=j$. Par Q35,
$$\boxed{\mathbb P(S_n=k)=2^{-n}\binom{n}{(k+n)/2}}$$

**IV.B — Variance et diffusion.**

### Q38
#### Solution

Chaque $X_j$ est centrée et vérifie $X_j^2=1$, donc sa variance vaut 1. Par indépendance, la variance de $S_m$ vaut $m$. Avec la convention de somme vide $S_0=0$ lorsque $\lfloor1/\tau\rfloor=0$, on obtient
$$\boxed{\mathbb V\!\left(\delta S_{\lfloor1/\tau\rfloor}\right)=\delta^2\left\lfloor\frac1\tau\right\rfloor}$$

### Q39
#### Solution

On a $1-\tau<\tau\lfloor 1/\tau\rfloor\leq 1$. Pour $\delta\neq 0$, le quotient de la variance de Q38 par $\delta^2/\tau$ tend donc vers 1 :
$$\boxed{\mathbb V\!\left(\delta S_{\lfloor1/\tau\rfloor}\right)\sim\frac{\delta^2}{\tau}\qquad(\tau\to0^+)}$$
Pour $\delta=0$, les deux expressions sont identiquement nulles ; l'écriture multiplicative $(\delta^2/\tau)(1+o(1))$ reste exacte, sans former de quotient.

### Q40
#### Solution

Comme $S_{n+1}=S_n+X_{n+1}$ avec $X_{n+1}$ indépendant de $S_n$, la décomposition suivant le dernier pas donne
$$p_{n+1}(k)=\tfrac12p_n(k-1)+\tfrac12p_n(k+1).$$
En retranchant $p_n(k)$ puis en divisant par $\tau$, on obtient
$$\boxed{\frac{p_{n+1}(k)-p_n(k)}{\tau}
=\frac{\delta^2}{2\tau}\frac{p_n(k+1)-2p_n(k)+p_n(k-1)}{\delta^2}}$$

### Q41
#### Solution

La marche sans attente de Q40 a pour coefficient de diffusion discret $D=\delta^2/(2\tau)$. Elle reproduit le schéma de coefficient $D=1$ lorsque $r=1/2$. Plus généralement, la mise à jour de Q27 est celle d'une marche qui saute d'une maille à gauche ou à droite avec probabilité $r$ dans chaque sens et reste sur place avec probabilité $1-2r$. Ces probabilités existent exactement lorsque **$r\leq 1/2$**, puisque $r>0$. Sur le segment, on retire la particule lorsqu'elle atteint un bord.

La variance voulue en un pas est alors $2r\delta^2=2\tau$. Elle ne peut dépasser $\delta^2$, variance du pas sans attente. Ainsi **la stabilité signifie que la variance requise en un pas est réalisable avec des déplacements d'au plus une maille** :
$$\boxed{2\tau\leq\delta^2}$$

## Bilan

La transformation de Fourier remplace $\partial_x^2$ par la multiplication par $-4\pi^2\xi^2$. La fréquence nulle conserve la masse, tandis que la donnée gaussienne évolue en une gaussienne de variance $\sigma^2+2t$. Sur la grille, la valeur propre la plus négative impose $\tau\leq\delta^2/2$ pour la stabilité sur tous les maillages. Cette même inégalité assure la positivité des probabilités de transition du schéma.

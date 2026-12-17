# Mines-Ponts PC — Maths 1 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/4408bda0c968ec0149adec8548bc8bae26d96aaf#diff-61b0f13776305a30fcce77a15432cb307ffb451cc19298089e603c92a4466d0f) |

## Présentation du sujet

L’épreuve étudie le nombre $p_n$ de partitions de $n$. Sur le disque unité ouvert $D$, la partie A construit une fonction $P$ sous forme de produit. La partie B évalue $\ln P(e^{-t})$ lorsque $t\to0^+$. La partie C identifie les coefficients de $P$ aux $p_n$ ; les parties D et E contrôlent une intégrale qui permet d’en déduire une majoration de $p_n$.

## Partie A — Fonctions $L$ et $P$

### Q1
#### Solution

Pour $z\in D$, on a $|z^n/n|\le |z|^n$. La comparaison à une série géométrique assure la **convergence absolue**. Pour $x\in]-1,1[$, on peut intégrer la série géométrique terme à terme sur le segment d’extrémités $0$ et $x$, où elle converge uniformément. Ainsi
$$\boxed{L(x)=\int_0^x\frac{du}{1-u}=-\ln(1-x).}$$

### Q2
#### Solution

Si $z\ne0$, la série entière en $t$ définissant $\Phi(t)$ converge sur l’intervalle ouvert $]-1/|z|,1/|z|[$, qui contient $[-1,1]$. Par dérivation terme à terme, $\Phi'(t)=z\sum_{n\ge1}(tz)^{n-1}$ sur cet intervalle. Ainsi
$$\boxed{\Phi'(t)=\frac{z}{1-tz}.}$$
Si $z=0$, $\Phi$ est nulle sur $\mathbb R$ et la formule reste valable.

### Q3
#### Solution

Par Q2, la dérivée de $\Psi$ sur $[0,1]$ est
$$\Psi'(t)=e^{L(tz)}\left(-z+(1-tz)\frac{z}{1-tz}\right)=0.$$
Ainsi $\Psi$ est constante, de valeur $\Psi(0)=1$. En prenant $t=1$, on obtient
$$\boxed{\exp(L(z))=\frac1{1-z}.}$$

### Q4
#### Solution

L’inégalité triangulaire et Q1 donnent
$$\boxed{|L(z)|\le L(|z|)=-\ln(1-|z|).}$$
En posant $r=|z|$, on a également
$$\begin{aligned}
|L(z^n)|&\le \sum_{m\ge1}r^{nm}\\
&=\frac{r^n}{1-r^n}\\
&\le\frac{r^n}{1-r}.
\end{aligned}$$
Ce majorant est sommable en $n$ : **la série $\sum_{n\ge1}L(z^n)$ converge absolument**.

### Q5
#### Solution

$P(z)$ est une exponentielle, donc ne s’annule pas. En exponentiant les sommes partielles de Q4, puis en utilisant Q3 et la continuité de l’exponentielle, on obtient
$$\boxed{P(z)=\lim_{N\to\infty}\prod_{n=1}^{N}\frac1{1-z^n}.}$$
Pour $t>0$, chaque $1-e^{-nt}$ est strictement positif. D’après Q1, les $L(e^{-nt})$ sont réels et valent $-\ln(1-e^{-nt})$. Comme $P(e^{-t})$ est l’exponentielle de leur somme,
$$\boxed{\ln P(e^{-t})=-\sum_{n=1}^{\infty}\ln(1-e^{-nt}).}$$

## Partie B — Développement asymptotique en variable réelle

### Q6
#### Solution

Sur chaque $[j,j+1[$, $j\in\mathbb Z$, on a $q(x)=x-j-\tfrac12$. Les limites à gauche et à droite aux entiers existent : **$q$ est continue par morceaux**. L’identité $\lfloor x+1\rfloor=\lfloor x\rfloor+1$ donne sa **$1$-périodicité**.

Pour $x\notin\mathbb Z$, on a $\lfloor-x\rfloor=-1-\lfloor x\rfloor$, donc $q(-x)=-q(x)$. Aux entiers, $q$ vaut $-\tfrac12$. Ainsi **$|q|$ est paire** et $|q|\le\tfrac12$.

### Q7
#### Solution

Pour $t>0$ et $u\ge1$,
$$\left|\frac{q(u)}{e^{tu}-1}\right|\le\frac{e^{-tu}}{2(1-e^{-t})}.$$
L’intégrande est continu par morceaux et le majorant est intégrable sur $[1,+\infty[$. **L’intégrale converge absolument.**

### Q8
#### Solution

Sur $[j,j+1]$, on peut remplacer $q$ dans l’intégrale par $u\mapsto u-j-\tfrac12$. Pour $f$ de classe $C^1$ sur ce segment, une intégration par parties donne
$$\int_j^{j+1}q(u)f'(u)\,du=\frac{f(j)+f(j+1)}2-\int_j^{j+1}f(u)\,du.$$
Avec $f(u)=\ln u$, en sommant de $j=1$ à $n-1$, il vient
$$\begin{aligned}
\int_1^n\frac{q(u)}u\,du
&=\ln(n!)-\frac12\ln n-\int_1^n\ln u\,du\\
&=\ln(n!)+(n-1)-n\ln n-\frac12\ln n.
\end{aligned}$$
Par conséquent,
$$\boxed{\int_1^n\frac{q(u)}u\,du=\ln\!\left(\frac{n!\,e^n}{n^n\sqrt n}\right)-1.}$$

### Q9
#### Solution

Pour $x\ge1$, posons $m=\lfloor x\rfloor$. On a
$$\left|\int_m^x\frac{q(u)}u\,du\right|\le\frac{x-m}{2m}\le\frac1{2m},$$
donc cette intégrale tend vers $0$. Par la formule de Stirling, $n!e^n/(n^n\sqrt n)\to\sqrt{2\pi}$. La limite de Q8 aux bornes entières est aussi la limite aux bornes réelles, d’où la convergence et la valeur
$$\boxed{\int_1^\infty\frac{q(u)}u\,du=\frac{\ln(2\pi)}2-1.}$$

### Q10
#### Solution

Pour $u>0$, Q1 donne $-\ln(1-e^{-u})=\sum_{m\ge1}e^{-mu}/m$. La somme et les termes sont continus sur $]0,+\infty[$. Les termes sont positifs et intégrables, avec
$$\sum_{m\ge1}\int_0^\infty\left|\frac{e^{-mu}}m\right|\,du=\sum_{m\ge1}\frac1{m^2}<\infty.$$
Le théorème d’intégration terme à terme et la somme admise dans l’énoncé donnent
$$\boxed{\int_0^\infty\ln(1-e^{-u})\,du=-\frac{\pi^2}{6}.}$$

### Q11
#### Solution

La fonction $h(x)=(1-e^{-x})/x$, pour $x>0$, s’écrit $h(x)=\int_0^1 e^{-sx}\,ds$. Elle est décroissante et tend vers $1$ en $0$. Pour $0<u\le1$,
$$\ln u+\ln h(t)\le\ln\!\left(\frac{1-e^{-tu}}t\right)\le\ln u,$$
car le terme central vaut $\ln u+\ln h(tu)$. Comme $\int_0^1\ln u\,du=-1$, l’encadrement intégré donne
$$\boxed{\lim_{t\to0^+}\int_0^1\ln\!\left(\frac{1-e^{-tu}}t\right)\,du=-1.}$$

### Q12
#### Solution

Pour $u>0$, notons $w_t(u)=t/(e^{tu}-1)$ si $t>0$, et $w_0(u)=1/u$. À $u$ fixé, $t\mapsto w_t(u)$ est continue sur $\mathbb R_+$ puisque $e^{tu}-1\sim tu$ en $0$. De plus, $0<w_t(u)\le1/u$ par l’inégalité $e^{tu}\ge1+tu$.

Sur $I_k=[k/2,(k+1)/2]$, l’intégrande est continu par morceaux en $u$ pour tout $t$, car $q$ l’est et $w_t$ est continu en $u$. La fonction $u\mapsto 1/(2u)$ domine $|q(u)w_t(u)|$ et est intégrable puisque $k\ge1$. Par continuité sous le signe intégral, **$u_k$ est continue sur $\mathbb R_+$**.

### Q13
#### Solution

Sur l’intérieur de $I_k$, $q$ est positive si $k$ est impair, négative si $k$ est pair. Le poids $w_t$ étant positif,
$$|u_k(t)|=\int_{I_k}w_t(u)|q(u)|\,du.$$
**Le signe imprimé dans l’énoncé est inversé** : en particulier $u_1(t)>0$. La relation exacte est
$$\boxed{u_k(t)=(-1)^{k+1}|u_k(t)|.}$$

La réflexion $u\mapsto k+1-u$ envoie $I_k$ sur $I_{k+1}$ et conserve $|q|$ par parité et périodicité. Pour $u\in I_k$, on a $k+1-u\ge u$. La décroissance de $w_t$ en $u$ donne donc $|u_{k+1}(t)|\le |u_k(t)|$. De plus, sur $I_k$, $w_t(u)\le 2/k$ ; en utilisant $|q|\le1/2$ et la longueur $1/2$ de $I_k$, il vient $|u_k(t)|\le1/(2k)$. Les modules décroissent donc vers $0$. L’estimation du reste alterné donne
$$\boxed{\left|\sum_{k=n}^\infty u_k(t)\right|\le\frac1{2n}.}$$

### Q14
#### Solution

D’après Q7 et Q9, l’intégrale de $q w_t$ sur $[1,+\infty[$ est la somme $\sum_{k=2}^\infty u_k(t)$, y compris pour $t=0$. La borne du reste de Q13, admise aussi en $0$, assure la convergence uniforme de cette série sur $\mathbb R_+$. Sa somme est continue par Q12. Sa valeur en $0$ étant donnée par Q9, on obtient
$$\boxed{\lim_{t\to0^+}\int_1^\infty\frac{tq(u)}{e^{tu}-1}\,du=\frac{\ln(2\pi)}2-1.}$$

### Q15
#### Solution

Posons $f_t(u)=\ln(1-e^{-tu})$ pour $u>0$. Sa dérivée vaut $w_t(u)$. En sommant l’identité d’intégration par parties de Q8 jusqu’à une borne entière $M\ge2$, on trouve
$$\int_1^M q(u)f_t'(u)\,du
=\sum_{j=1}^M f_t(j)-\frac{f_t(1)+f_t(M)}2-\int_1^M f_t(u)\,du.$$
À $t>0$ fixé, $f_t(u)=O(e^{-tu})$ à l’infini. Le passage à la limite est donc licite et la somme des $f_t(j)$ vaut $-\ln P(e^{-t})$ par Q5. Ainsi
$$\boxed{\int_1^\infty\frac{tq(u)}{e^{tu}-1}\,du=-\frac12\ln(1-e^{-t})-\ln P(e^{-t})-\int_1^\infty\ln(1-e^{-tu})\,du.}$$

### Q16
#### Solution

Par Q11, $\int_0^1 f_t(u)\,du=\ln t-1+o(1)$. Avec le changement de variable $v=tu$ et Q10,
$$\begin{aligned}
\int_1^\infty f_t(u)\,du
&=\frac1t\int_0^\infty\ln(1-e^{-v})\,dv-\int_0^1 f_t(u)\,du\\
&=-\frac{\pi^2}{6t}-\ln t+1+o(1).
\end{aligned}$$
Comme $f_t(1)=\ln t+o(1)$, l’identité de Q15 et la limite de Q14 donnent
$$\boxed{\ln P(e^{-t})=\frac{\pi^2}{6t}+\frac{\ln t}{2}-\frac{\ln(2\pi)}2+o(1)\qquad(t\to0^+).}$$

## Partie C — Développement de $P$ en série entière

### Q17
#### Solution

Pour une liste de $\mathcal P_{n,N}$, chaque $ka_k$ est compris entre $0$ et $n$. Ainsi **$\mathcal P_{n,N}\subset\{0,\ldots,n\}^N$** est fini. Il contient $(n,0,\ldots,0)$.

Ajouter une coordonnée nulle définit une injection de $\mathcal P_{n,N}$ dans $\mathcal P_{n,N+1}$, d’où la croissance des cardinaux. Si $N\ge\max(n,1)$, une liste de $\mathcal P_{n,N+1}$ a nécessairement $a_{N+1}=0$ puisque $N+1>n$. L’injection est alors bijective : **la suite est constante à partir du rang $\max(n,1)$**.

### Q18
#### Solution

La série géométrique en $z^N$ donne $1/(1-z^N)=\sum_{j\ge0}z^{Nj}$, soit
$$\boxed{a_{n,N}=\mathbf{1}_{\{N\mid n\}}.}$$
Pour $N=1$, $p_{n,1}=1$ et le développement demandé est la série géométrique. Supposons-le établi au rang $N$. Appliquée en $|z|$, l’hypothèse de récurrence assure la convergence absolue de la série, car les $p_{n,N}$ sont positifs ou nuls. Le produit de Cauchy avec la série géométrique $\sum_{j\ge0}z^{(N+1)j}$ a alors pour coefficient d’indice $n$ la somme
$$\sum_{j=0}^{\lfloor n/(N+1)\rfloor}p_{n-(N+1)j,N}.$$
C’est $p_{n,N+1}$, par dénombrement selon la valeur $j$ de la dernière coordonnée. La récurrence donne
$$\boxed{\prod_{k=1}^N\frac1{1-z^k}=\sum_{n=0}^\infty p_{n,N}z^n\qquad(z\in D).}$$

### Q19
#### Solution

Fixons $\ell\in\mathbb N$ et $0\le x<1$. Pour $N\ge\max(\ell,1)$, les coefficients d’indices $n\le\ell$ sont stabilisés. Par positivité et Q18,
$$\sum_{n=0}^{\ell}p_nx^n\le\prod_{k=1}^N\frac1{1-x^k}.$$
En faisant tendre $N$ vers l’infini, Q5 donne
$$\boxed{\sum_{n=0}^{\ell}p_nx^n\le P(x).}$$
Les sommes partielles croissantes sont ainsi bornées pour tout $x\in[0,1[$, donc le rayon de convergence est au moins $1$. Comme $p_n\ge1$, la série diverge en $1$. Son rayon est donc **exactement $1$**.

### Q20
#### Solution

Pour $r=|z|<1$, on utilise $p_{n,N}\le p_n$ pour tout $n$, avec égalité pour $n\le N$. Ainsi
$$\left|\sum_{n=0}^\infty p_nz^n-\sum_{n=0}^\infty p_{n,N}z^n\right|
\le\sum_{n>N}p_n r^n.$$
Le membre de droite tend vers $0$ par Q19. Le produit fini de Q18 tendant vers $P(z)$ par Q5, il vient
$$\boxed{P(z)=\sum_{n=0}^\infty p_nz^n\qquad(z\in D).}$$

### Q21
#### Solution

Posons $r=e^{-t}$. La série de $P(re^{i\theta})$ converge normalement en $\theta$ car $\sum_{k\ge0}p_k r^k<\infty$. Après multiplication par $e^{-in\theta}$, l’intégration terme à terme sur $[-\pi,\pi]$ ne conserve que le terme $k=n$, l’intégrale de $e^{i(k-n)\theta}$ étant nulle pour $k\ne n$. Ainsi
$$\int_{-\pi}^{\pi}e^{-in\theta}P(re^{i\theta})\,d\theta=2\pi p_n r^n.$$
Puisque $P(r)>0$, on peut écrire
$$\boxed{p_n=\frac{e^{nt}P(e^{-t})}{2\pi}\int_{-\pi}^{\pi}e^{-in\theta}\frac{P(e^{-t}e^{i\theta})}{P(e^{-t})}\,d\theta.}$$

## Partie D — Contrôle de $P$

### Q22
#### Solution

Par Q3 et par développement de $L$,
$$\begin{aligned}
\ln\left|\frac{1-x}{1-xe^{i\theta}}\right|
&=\Re L(xe^{i\theta})-L(x)\\
&=\sum_{m=1}^\infty\frac{x^m}{m}\big(\cos(m\theta)-1\big)\\
&\le -x(1-\cos\theta).
\end{aligned}$$
En effet, tous les termes sont négatifs ou nuls. En exponentiant,
$$\boxed{\left|\frac{1-x}{1-xe^{i\theta}}\right|\le e^{-x(1-\cos\theta)}.}$$
Appliquons cette borne aux facteurs d’indices $k$ du produit de Q5, avec $x^k$ et $k\theta$. Après passage à la limite, le logarithme du module $R(x,\theta)=|P(xe^{i\theta})/P(x)|$ est majoré par $\sum_{k\ge1}x^k(\cos(k\theta)-1)$. La somme des séries géométriques donne
$$\boxed{R(x,\theta)\le\exp\!\left(-\frac1{1-x}+\Re\!\left(\frac1{1-xe^{i\theta}}\right)\right).}$$

### Q23
#### Solution

Posons $a=1-x$ et $b=x(1-\cos\theta)$. On a $|1-xe^{i\theta}|^2=a^2+2b$ et la partie réelle de l’inverse vaut $(a+b)/(a^2+2b)$. Par conséquent,
$$\begin{aligned}
\frac1{1-x}-\Re\!\left(\frac1{1-xe^{i\theta}}\right)
&=\frac{(1+x)b}{a(a^2+2b)}\\
&\ge\frac{b}{a(a^2+2b)},
\end{aligned}$$
ce qui est la première minoration demandée.

Supposons $x\ge\tfrac12$. Si $b\le a^2$, le minorant est au moins $b/(3a^3)$, donc au moins $(1-\cos\theta)/(6a^3)$. Par Q22,
$$\boxed{R(x,\theta)\le\exp\!\left(-\frac{1-\cos\theta}{6(1-x)^3}\right).}$$
Si $b\ge a^2$, on a $a^2+2b\le3b$, d’où dans ce cas
$$\boxed{R(x,\theta)\le\exp\!\left(-\frac1{3(1-x)}\right).}$$

### Q24
#### Solution

Pour $0<y\le\pi/2$, la dérivée de $\sin(y)/y$ a le signe de $y\cos y-\sin y$. Ce numérateur s’annule en $0$ et sa dérivée $-y\sin y$ est négative ou nulle. Le quotient est donc décroissant et vaut $2/\pi$ en $\pi/2$. Ainsi $\sin y\ge 2y/\pi$ sur $[0,\pi/2]$, et pour $|\theta|\le\pi$,
$$1-\cos\theta=2\sin^2(|\theta|/2)\ge\frac{2}{\pi^2}\theta^2.$$
On retient $\alpha=2/\pi^2$. Pour $0<t\le t_0=\ln 2$, on a $x=e^{-t}\ge\tfrac12$. D’après Q11, $h(t)\le1$, donc $1-x\le t$. Dans le premier cas de Q23, avec $\beta=\alpha/6$,
$$\boxed{R(e^{-t},\theta)\le e^{-\beta(t^{-3/2}\theta)^2}.}$$
Dans le second cas, $1/[3(1-x)]\ge1/(3t)$. Comme $|\theta|\le\pi$, cette dernière quantité majore $\gamma(t^{-3/2}|\theta|)^{2/3}$ pour $\gamma=1/(3\pi^{2/3})$. On a alors
$$\boxed{R(e^{-t},\theta)\le e^{-\gamma(t^{-3/2}|\theta|)^{2/3}}.}$$

### Q25
#### Solution

Notons $I(t)$ l’intégrale demandée. Le facteur de phase a pour module $1$. En majorant le module du quotient par la somme des deux bornes de Q24, puis en posant $s=t^{-3/2}\theta$, on obtient
$$|I(t)|\le t^{3/2}\int_{\mathbb R}\left(e^{-\beta s^2}+e^{-\gamma |s|^{2/3}}\right)\,ds.$$
L’intégrale est finie : l’intégrande est continu et est $o(|s|^{-2})$ à l’infini. Ainsi
$$\boxed{\int_{-\pi}^{\pi}e^{-i\pi^2\theta/(6t^2)}\frac{P(e^{-t}e^{i\theta})}{P(e^{-t})}\,d\theta=O(t^{3/2}).}$$

## Partie E — Conclusion

### Q26
#### Solution

Pour $n\ge1$, prenons $t=\pi/\sqrt{6n}$. Alors $t\to0^+$ et $n=\pi^2/(6t^2)$ : Q25 s’applique à l’intégrale de Q21. En exponentiant Q16, on obtient
$$P(e^{-t})\sim \sqrt{\frac{t}{2\pi}}\,e^{\pi^2/(6t)}.$$
Ainsi $p_n=O(t^2 e^{nt+\pi^2/(6t)})$. Or $t^2=\pi^2/(6n)$ et $nt+\pi^2/(6t)=\pi\sqrt{2n/3}$. Finalement,
$$\boxed{p_n=O\!\left(\frac{\exp(\pi\sqrt{2n/3})}{n}\right)\qquad(n\to\infty).}$$

## Bilan

L’extraction du coefficient sur le cercle de rayon $e^{-t}$ associe le facteur $e^{nt}P(e^{-t})$ à une intégrale d’ordre au plus $t^{3/2}$. Le facteur $\sqrt t$ provenant de $P(e^{-t})$ porte la puissance totale à $t^2$, d’où le dénominateur $n$ dans la majoration finale. Celle-ci ne donne pas l’équivalent cité en épilogue.

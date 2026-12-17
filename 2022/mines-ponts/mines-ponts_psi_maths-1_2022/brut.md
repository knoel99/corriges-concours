# Mines-Ponts PSI — Maths 1 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c670e2fcea8fc02f1b63eddc21e61a431c9b34cb#diff-17fe0cab5bb488c535777266b1c16884785cca92e43e0d19a6914a6177b17cf7) |

## Présentation du sujet

Ce problème de trois heures étudie le nombre $p_n$ de partitions de l'entier $n$. Les parties A et B construisent une fonction $P$ sur le disque unité ouvert $D$ et déterminent le comportement de $P(e^{-t})$ lorsque $t$ tend vers $0^+$. La partie C identifie les coefficients de $P$. Les parties D et E utilisent une intégrale sur un cercle pour majorer $p_n$.

## Partie A — Fonctions $L$ et $P$

### Q1
#### Solution

Pour $z\in D$, le module de $z^n/n$ est majoré par $|z|^n$. La série définissant $L(z)$ est donc **absolument convergente**. Pour $x\in]-1,1[$, la série géométrique converge uniformément sur le segment d'extrémités $0$ et $x$. Son intégration terme à terme donne

$$\boxed{L(x)=\int_0^x\frac{du}{1-u}=-\ln(1-x).}$$

### Q2
#### Solution

Si $z\ne0$, la série entière en la variable réelle $t$ définissant $L(tz)$ converge sur $I_z=]-1/|z|,1/|z|[$, intervalle ouvert contenant $[-1,1]$. Par dérivation terme à terme sur cet intervalle,

$$\Phi'(t)=z\sum_{n=1}^{\infty}(tz)^{n-1}.$$

Si $z=0$, la fonction est nulle sur $\mathbb R$. Dans tous les cas, sur $[-1,1]$,

$$\boxed{\Phi'(t)=\frac{z}{1-tz}.}$$

### Q3
#### Solution

Sur $[0,1]$, la dérivée de $\Psi$ vaut $e^{\Phi(t)}[-z+(1-tz)\Phi'(t)]$ et est nulle par Q2. Ainsi $\Psi$ est constante, de valeur $\Psi(0)=1$. En prenant $t=1$, on obtient

$$\boxed{\exp(L(z))=\frac{1}{1-z}.}$$

### Q4
#### Solution

L'inégalité triangulaire et Q1 donnent

$$\boxed{|L(z)|\le L(|z|)=-\ln(1-|z|).}$$

Posons $r=|z|$. En majorant la série de $L(r^n)$ par une série géométrique, on obtient

$$
\begin{aligned}
|L(z^n)|&\le \frac{r^n}{1-r^n}\\
&\le \frac{r^n}{1-r}.
\end{aligned}
$$

Le dernier majorant est sommable en $n\ge1$. Ainsi **$\sum_{n\ge1}L(z^n)$ converge absolument**.

### Q5
#### Solution

L'exponentielle ne s'annulant pas, **$P(z)\ne0$**. Par continuité de l'exponentielle et par Q3 appliquée à $z^n$,

$$\boxed{P(z)=\lim_{N\to\infty}\prod_{n=1}^N\frac{1}{1-z^n}.}$$

Pour $t>0$, l'exposant qui définit $P(e^{-t})$ est réel. Ainsi $P(e^{-t})>0$ et le logarithme réel de $P(e^{-t})$ redonne cet exposant. Par Q1,

$$\boxed{\ln P(e^{-t})=-\sum_{n=1}^{\infty}\ln(1-e^{-nt}).}$$

## Partie B — Développement asymptotique en variable réelle

### Q6
#### Solution

Sur $[j,j+1[$, pour $j\in\mathbb Z$, on a $q(x)=x-j-\tfrac12$. Ainsi $q$ est continue par morceaux. L'identité $\lfloor x+1\rfloor=\lfloor x\rfloor+1$ donne sa $1$-périodicité.

Pour $x\notin\mathbb Z$, on a $\lfloor-x\rfloor=-\lfloor x\rfloor-1$, donc $q(-x)=-q(x)$. Aux entiers, $q$ vaut toujours $-\tfrac12$. Ainsi **$|q|$ est paire**. On a de plus $|q|\le\tfrac12$.

### Q7
#### Solution

Pour $t>0$ et $u\ge1$,

$$\left|\frac{q(u)}{e^{tu}-1}\right|\le \frac{e^{-tu}}{2(1-e^{-t})}.$$

L'intégrande est continu par morceaux et le majorant est intégrable sur $[1,\infty[$. **L'intégrale converge absolument.**

### Q8
#### Solution

Sur $[j,j+1[$, on a $q(u)/u=1-(j+\tfrac12)/u$. En sommant les intégrales pour $1\le j<n$ et en décalant l'indice des logarithmes, on trouve

$$
\begin{aligned}
\int_1^n\frac{q(u)}u\,du
&=n-1-\sum_{j=1}^{n-1}\left(j+\tfrac12\right)\bigl(\ln(j+1)-\ln j\bigr)\\
&=n-1-\left(n-\tfrac12\right)\ln n+\ln((n-1)!)\\
&=\ln(n!)+(n-1)-n\ln n-\tfrac12\ln n.
\end{aligned}
$$

Par conséquent,

$$\boxed{\int_1^n\frac{q(u)}u\,du=\ln\!\left(\frac{n!\,e^n}{n^n\sqrt n}\right)-1.}$$

### Q9
#### Solution

Pour $x\ge1$, posons $m=\lfloor x\rfloor$. On a

$$\left|\int_m^x\frac{q(u)}u\,du\right|\le\frac{1}{2m},$$

car l'intervalle a une longueur inférieure à $1$. Ce majorant tend vers zéro. D'après la formule de Stirling, le quotient dans le logarithme de Q8 tend vers $\sqrt{2\pi}$. En ajoutant à l'intégrale jusqu'à $m$ l'intégrale de $m$ à $x$, on conclut à la convergence et à l'identité

$$\boxed{\int_1^\infty\frac{q(u)}u\,du=\frac{\ln(2\pi)}2-1.}$$

### Q10
#### Solution

Pour $u>0$, la question 1 donne $-\ln(1-e^{-u})=\sum_{j\ge1}e^{-ju}/j$. La somme des intégrales des modules des termes vaut $\sum_{j\ge1}1/j^2$, qui est finie. Le théorème d'intégration terme à terme s'applique sur $]0,\infty[$ et donne

$$\boxed{\int_0^\infty \ln(1-e^{-u})\,du=-\frac{\pi^2}{6}.}$$

### Q11
#### Solution

Posons $h(v)=\int_0^1e^{-sv}\,ds$ pour $v\ge0$. Cette fonction positive est décroissante, continue en zéro, et $h(0)=1$. Pour $v>0$, elle vaut $(1-e^{-v})/v$. Pour $0<u\le1$,

$$\ln\!\left(\frac{1-e^{-tu}}{t}\right)=\ln u+\ln h(tu).$$

Le second terme est compris entre $\ln h(t)$ et $0$ et tend donc uniformément vers zéro. Comme $\int_0^1\ln u\,du=-1$, on obtient

$$\boxed{\lim_{t\to0^+}\int_0^1\ln\!\left(\frac{1-e^{-tu}}{t}\right)\,du=-1.}$$

### Q12
#### Solution

Sur $I_k=[k/2,(k+1)/2]$, posons $w_t(u)=t/(e^{tu}-1)$ pour $t>0$ et $w_0(u)=1/u$. Pour chaque $u\in I_k$, la fonction $t\mapsto w_t(u)$ est continue sur $\mathbb R_+$, par l'équivalent $e^{tu}-1\sim tu$ en zéro. L'inégalité $e^{tu}-1\ge tu$ donne $|q(u)w_t(u)|\le1/(2u)$, majorant intégrable sur $I_k$. Par continuité sous le signe intégral, **$u_k$ est continue sur $\mathbb R_+$**.

### Q13
#### Solution

Sur l'intérieur de $I_k$, le signe de $q$ est positif si $k$ est impair, négatif si $k$ est pair. Le poids $w_t$ étant positif, on a, pour $t>0$,

$$A_k(t):=|u_k(t)|=\int_{I_k} |q(u)|w_t(u)\,du.$$

Le signe indiqué dans l'énoncé est inversé : en particulier $u_1(t)>0$. La relation correcte est

$$\boxed{u_k(t)=(-1)^{k+1}A_k(t).}$$

La réflexion $u\mapsto k+1-u$ envoie $I_k$ sur $I_{k+1}$. Par Q6, elle conserve $|q|$. Comme $k+1-u\ge u$ sur $I_k$ et que $w_t$ décroît, elle donne $A_{k+1}(t)\le A_k(t)$. De plus, sur $I_k$, on a $w_t(u)\le 2/k$. La longueur de $I_k$ vaut $1/2$ et $|q|\le1/2$, donc $A_k(t)\le 1/(2k)$. La majoration du reste d'une série alternée fournit

$$\boxed{\left|\sum_{k=n}^{\infty}u_k(t)\right|\le\frac{1}{2n}.}$$

### Q14
#### Solution

La majoration de Q13, valable aussi en $t=0$, donne la convergence uniforme de $\sum_{k\ge2}u_k$ sur $\mathbb R_+$. Sa somme est donc continue en zéro d'après Q12. Les demi-intervalles à partir de $I_2$ découpent $[1,\infty[$ ; les intégrales correspondantes convergent par Q7 pour $t>0$ et par Q9 pour $t=0$. Il vient

$$\boxed{\lim_{t\to0^+}\int_1^\infty\frac{tq(u)}{e^{tu}-1}\,du=\frac{\ln(2\pi)}2-1.}$$

### Q15
#### Solution

Fixons $t>0$ et posons $f_t(u)=\ln(1-e^{-tu})$. Sa dérivée vaut $t/(e^{tu}-1)$. En intégrant par parties avec le facteur affine $u-j-\tfrac12$ sur $[j,j+1]$, on obtient

$$\int_j^{j+1}q(u)f_t'(u)\,du=\frac{f_t(j+1)+f_t(j)}2-\int_j^{j+1}f_t(u)\,du.$$

Sommons de $j=1$ à $m-1$. Les termes de bord donnent la somme des $f_t(j)$ de $1$ à $m$, avec demi-poids aux deux extrémités. Comme $f_t(u)\sim-e^{-tu}$ à l'infini, on peut passer à la limite. La somme des termes de bord tend vers $\sum_{j\ge1}f_t(j)-f_t(1)/2$. Par Q5,

$$\boxed{\int_1^\infty\frac{tq(u)}{e^{tu}-1}\,du=-\frac12\ln(1-e^{-t})-\ln P(e^{-t})-\int_1^\infty\ln(1-e^{-tu})\,du.}$$

### Q16
#### Solution

Par le changement de variable $v=tu$ et Q10,

$$-\int_1^\infty f_t(u)\,du=\frac{\pi^2}{6t}+\int_0^1 f_t(u)\,du.$$

Par Q11, l'intégrale de droite vaut $\ln t-1+o(1)$. En outre, $f_t(1)=\ln t+o(1)$ puisque $1-e^{-t}\sim t$. En isolant $\ln P(e^{-t})$ dans Q15 et en utilisant Q14, on obtient, pour $t\to0^+$,

$$\boxed{\ln P(e^{-t})=\frac{\pi^2}{6t}+\frac{\ln t}{2}-\frac{\ln(2\pi)}2+o(1).}$$

## Partie C — Développement de $P$ en série entière

### Q17
#### Solution

Si $(a_1,\ldots,a_N)\in\mathcal P_{n,N}$, alors $ka_k\le n$ pour chaque $k$. D'où $\mathcal P_{n,N}\subset\{0,\ldots,n\}^N$, ce qui assure la finitude. La liste $(n,0,\ldots,0)$ assure la non-vacuité.

L'ajout d'une dernière coordonnée nulle est une injection de $\mathcal P_{n,N}$ dans $\mathcal P_{n,N+1}$. Si $N\ge n$, toute liste de l'ensemble d'arrivée a nécessairement sa dernière coordonnée nulle, car $N+1>n$. L'injection est alors bijective. Ainsi **$(p_{n,N})_{N\ge1}$ est croissante et constante à partir de $\max(n,1)$**. En particulier $p_n\ge1$ et $p_0=1$.

### Q18
#### Solution

La série géométrique de raison $z^N$ donne

$$\boxed{a_{n,N}=\mathbf{1}_{N\mid n}.}$$

Pour $N=1$, on a $p_{n,1}=1$, d'où la formule demandée. Supposons-la établie au rang $N-1$, avec $N\ge2$. Par produit de Cauchy avec la série de $1/(1-z^N)$, le coefficient de $z^n$ devient

$$\sum_{j=0}^{\lfloor n/N\rfloor}p_{n-Nj,N-1}=p_{n,N}.$$

L'égalité résulte du classement des listes suivant leur dernière coordonnée $a_N=j$. Le produit de Cauchy est licite par convergence absolue sur $D$, conservée à chaque étape. Ainsi

$$\boxed{\prod_{k=1}^N\frac1{1-z^k}=\sum_{n=0}^{\infty}p_{n,N}z^n\qquad(z\in D).}$$

### Q19
#### Solution

Fixons $\ell\in\mathbb N$ et prenons $N\ge\max(1,\ell)$. Jusqu'à l'indice $\ell$, les coefficients $p_{n,N}$ sont égaux aux $p_n$. Pour $0\le x<1$, la positivité des coefficients et Q18 majorent la somme partielle par le produit des $N$ premiers facteurs. Ceux-ci sont tous supérieurs ou égaux à $1$, donc le produit est majoré par sa limite $P(x)$. Ainsi

$$\boxed{\sum_{n=0}^{\ell}p_nx^n\le P(x).}$$

Les sommes partielles croissantes sont bornées pour tout $x\in[0,1[$, d'où un rayon de convergence au moins égal à $1$. La série diverge en $1$ puisque $p_n\ge1$. **Son rayon est exactement $1$.**

### Q20
#### Solution

Pour $r=|z|<1$, la stabilisation de Q17 donne

$$\left|\sum_{n=0}^{\infty}p_nz^n-\sum_{n=0}^{\infty}p_{n,N}z^n\right|\le\sum_{n>N}p_n r^n.$$

En effet, la différence des coefficients est nulle jusqu'à $N$, et comprise entre $0$ et $p_n$ ensuite. Le majorant tend vers zéro par Q19. La seconde série représente le produit fini de Q18, de limite $P(z)$ par Q5. Donc

$$\boxed{P(z)=\sum_{n=0}^{\infty}p_nz^n\qquad(z\in D).}$$

### Q21
#### Solution

Pour $r=e^{-t}$, la série de $P(re^{i\theta})$ converge normalement en $\theta$, car $\sum_{k\ge0}p_k r^k$ converge. Après multiplication par $e^{-in\theta}$, on peut intégrer terme à terme sur $[-\pi,\pi]$. L'intégrale de $e^{i(k-n)\theta}$ vaut $2\pi$ si $k=n$, zéro sinon. L'intégrale obtenue vaut donc $2\pi p_n r^n$. Comme $P(r)>0$, il vient

$$\boxed{p_n=\frac{e^{nt}P(e^{-t})}{2\pi}\int_{-\pi}^{\pi}e^{-in\theta}\frac{P(e^{-t}e^{i\theta})}{P(e^{-t})}\,d\theta.}$$

## Partie D — Contrôle de $P$

### Q22
#### Solution

D'après Q3, le module du quotient $(1-x)/(1-xe^{i\theta})$ est l'exponentielle de $\Re L(xe^{i\theta})-L(x)$. Or

$$\Re L(xe^{i\theta})-L(x)=-\sum_{k=1}^\infty\frac{x^k}{k}(1-\cos(k\theta)).$$

En ne gardant que le premier terme de cette somme de termes négatifs ou nuls, on obtient

$$\boxed{\left|\frac{1-x}{1-xe^{i\theta}}\right|\le e^{-x(1-\cos\theta)}.}$$

Notons $M_x(\theta)=|P(xe^{i\theta})|/P(x)$. Appliquons l'inégalité précédente à $x^m$ et $m\theta$, multiplions pour $1\le m\le N$, puis passons à la limite par Q5. L'exposant du majorant est $-\sum_{m\ge1}x^m(1-\cos(m\theta))$. Le terme d'indice zéro étant nul, la sommation de deux séries géométriques donne

$$\boxed{M_x(\theta)\le\exp\!\left(-\frac1{1-x}+\Re\!\left(\frac1{1-xe^{i\theta}}\right)\right).}$$

### Q23
#### Solution

Posons $a=1-x$ et $b=x(1-\cos\theta)$. Le carré du module de $1-xe^{i\theta}$ vaut $a^2+2b$. En multipliant par le conjugué,

$$
\begin{aligned}
\Delta:=\frac1{1-x}-\Re\!\left(\frac1{1-xe^{i\theta}}\right)
&=\frac1a-\frac{1-x\cos\theta}{a^2+2b}\\
&=\frac{(1+x)b}{a(a^2+2b)}\\
&\ge\frac{b}{a(a^2+2b)}.
\end{aligned}
$$

C'est la première minoration demandée. Supposons $x\ge1/2$. Si $b\le a^2$, le dénominateur du minorant est au plus $3a^3$, tandis que $b\ge(1-\cos\theta)/2$. Par Q22,

$$\boxed{M_x(\theta)\le\exp\!\left(-\frac{1-\cos\theta}{6(1-x)^3}\right).}$$

Si $b\ge a^2$, alors $b>0$ et $a^2+2b\le3b$, donc $\Delta\ge1/(3a)$. Dans ce cas,

$$\boxed{M_x(\theta)\le\exp\!\left(-\frac1{3(1-x)}\right).}$$

### Q24
#### Solution

La concavité du sinus sur $[0,\pi/2]$ donne $\sin v\ge2v/\pi$ sur cet intervalle. Avec $v=|\theta|/2$, l'identité $1-\cos\theta=2\sin^2 v$ donne

$$\boxed{1-\cos\theta\ge\alpha\theta^2\quad (|\theta|\le\pi),\qquad \alpha=\frac2{\pi^2}.}$$

Prenons $t_0=\ln 2$. Pour $0<t\le t_0$, on a $x=e^{-t}\ge1/2$ et $1-x\le t$. La première borne de Q23, lorsqu'elle s'applique, entraîne

$$M_{e^{-t}}(\theta)\le e^{-\beta(t^{-3/2}\theta)^2},$$

avec $\beta=\alpha/6$. Dans l'autre cas, Q23 donne $M_{e^{-t}}(\theta)\le e^{-1/(3t)}$. En posant $\gamma=1/(3\pi^{2/3})$, on a $\gamma|\theta|^{2/3}\le1/3$, d'où la seconde borne

$$M_{e^{-t}}(\theta)\le e^{-\gamma(t^{-3/2}|\theta|)^{2/3}}.$$

### Q25
#### Solution

Notons $J(t)$ l'intégrale de la question. Le facteur de phase est de module $1$. En majorant $M_{e^{-t}}$ par la somme des deux bornes de Q24 et en posant $v=t^{-3/2}\theta$, on obtient pour $0<t\le t_0$,

$$|J(t)|\le t^{3/2}\int_{\mathbb R}\left(e^{-\beta v^2}+e^{-\gamma|v|^{2/3}}\right)\,dv.$$

Les deux fonctions sont intégrables, car continues et négligeables devant $1/v^2$ à l'infini. Ainsi

$$\boxed{\int_{-\pi}^{\pi}e^{-i\pi^2\theta/(6t^2)}\frac{P(e^{-t}e^{i\theta})}{P(e^{-t})}\,d\theta=O(t^{3/2}).}$$

## Partie E — Conclusion

### Q26
#### Solution

Prenons $t=t_n=\pi/\sqrt{6n}$ pour $n\ge1$. Alors $n=\pi^2/(6t^2)$ et l'intégrale de Q21 est celle de Q25. Par exponentiation de Q16,

$$P(e^{-t})\sim \sqrt{\frac{t}{2\pi}}\exp\!\left(\frac{\pi^2}{6t}\right)\qquad(t\to0^+).$$

Q21 et Q25 donnent donc $p_n=O(t^2\exp(nt+\pi^2/(6t)))$ pour $t=t_n$. Or $t_n^2=\pi^2/(6n)$ et les deux termes de l'exposant valent chacun $\pi\sqrt{n/6}$. Finalement,

$$\boxed{p_n=O\!\left(\frac{\exp(\pi\sqrt{2n/3})}{n}\right)\qquad(n\to\infty).}$$

## Bilan

Le produit $P$ engendre les partitions. Son équivalent sur le rayon réel fournit le facteur exponentiel, tandis que la majoration de l'intégrale angulaire apporte le facteur $t^{3/2}$. Combiné au facteur $\sqrt t$ de $P(e^{-t})$, il donne le dénominateur $n$ de la majoration finale. L'équivalent cité dans l'épilogue n'est pas nécessaire à la démonstration.

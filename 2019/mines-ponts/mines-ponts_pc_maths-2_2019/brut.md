# Mines-Ponts PC — Maths 2 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve, d'une durée de 3 heures, étudie la dérivabilité de la fonction
$$R(x)=\sum_{n=1}^{\infty}\frac{\sin(n^2x)}{n^2}.$$
Après des préliminaires de convergence, la partie II détermine le comportement de $R$ en $0$ à l'aide de sommes de Riemann. La partie III établit la formule sommatoire de Poisson. La partie IV l'applique à une série d'exponentielles complexes pour déterminer la dérivée de $R$ en $\pi$.

## Partie I — Préliminaires

### Q1
#### Solution

Pour tout $n\ge 1$, le module du terme général est majoré sur $\mathbb R$ par $1/n^2$. La série de ces majorants converge. La série définissant $R$ converge donc normalement, et en particulier uniformément, sur $\mathbb R$. Ses termes étant continus, **$R$ est bien définie et continue sur $\mathbb R$.**

### Q2
#### Solution

En $0$, le quotient $\sin(t^2)/t^2$ tend vers $1$ et se prolonge donc par continuité. Pour $t\ge 1$, son module est majoré par $1/t^2$, intégrable sur $[1,+\infty[$. **L'intégrale converge absolument.**

### Q3
#### Solution

Pour tout $x\in\mathbb R$, le module de $f(t)e^{-ixt}$ est $|f(t)|$, intégrable par hypothèse. L'intégrale définissant $\widehat f(x)$ converge donc absolument.

Si $x_k\to x$, les fonctions $t\mapsto f(t)e^{-ix_kt}$ convergent simplement vers $t\mapsto f(t)e^{-ixt}$, avec le même majorant intégrable $|f|$. Par convergence dominée, $\widehat f(x_k)\to\widehat f(x)$. Ainsi **$\widehat f$ est bien définie et continue sur $\mathbb R$.**

## Partie II — Étude de la dérivabilité de $R$ en $0$

### Q4
#### Solution

Fixons $h>0$. La majoration de $f$ donne, pour $n\ge 1$,
$$h|f(nh)|\le \frac{C}{hn^2}.$$
Le terme d'indice nul est fini et la série des majorants converge. **$S(h)$ existe par convergence absolue.**

### Q5
#### Solution

La fonction $\psi_h(t)=f(h\lfloor t/h\rfloor)$ prend la valeur $f(nh)$ sur $[nh,(n+1)h[$. En intégrant son module sur ces intervalles, on obtient $h\sum_{n\ge 0}|f(nh)|$, quantité finie d'après Q4. On peut donc sommer les intégrales de $\psi_h$ sur ces mêmes intervalles :
$$\boxed{\int_0^{+\infty}\psi_h(t)\,dt=S(h)}$$

### Q6
#### Solution

Le réel $h\lfloor t/h\rfloor$ est compris entre $t-h$ et $t$. Si $0<h\le 1$ et $t\ge 1$, il est donc au moins égal à $t-1\ge 0$. En appliquant la majoration de $f$, il vient
$$\boxed{|\psi_h(t)|\le \frac{C}{1+(t-1)^2}}$$

### Q7
#### Solution

Pour tout $t\ge 0$, la différence $t-h\lfloor t/h\rfloor$ appartient à $[0,h[$. Par continuité de $f$, on a donc $\psi_h(t)\to f(t)$ lorsque $h\to 0^+$. Pour $h\le 1$, un majorant de $|\psi_h|$ est donné par $C$ sur $[0,1[$ et par la fonction de Q6 sur $[1,+\infty[$. Ce majorant est intégrable et indépendant de $h$. La convergence dominée et Q5 donnent
$$\boxed{\lim_{h\to 0^+} S(h)=\int_0^{+\infty} f(t)\,dt}$$

### Q8
#### Solution

Posons $g(t)=\sin(t^2)/t^2$ pour $t\ne 0$ et $g(0)=1$. Cette fonction est continue. L'inégalité $|\sin u|\le \min(|u|,1)$ donne $|g(t)|\le 2/(1+t^2)$, de sorte que Q7 s'applique à la somme $S_g$ associée à $g$.

Pour $x>0$, posons $h=\sqrt{x}$. Alors
$$\begin{aligned}
\frac{R(x)}{h}
&=h\sum_{n=1}^{\infty}g(nh)\\
&=S_g(h)-h g(0).
\end{aligned}$$
Par Q7 et la valeur de l'intégrale admise après Q2, le membre de droite tend vers $\sqrt{\pi/2}$. Ainsi
$$\boxed{R(x)\underset{x\to 0^+}{\sim}\sqrt{\frac{\pi}{2}}\,\sqrt{x}}$$
Comme $R(0)=0$, le taux d'accroissement en $0$ tend vers $+\infty$ à droite. **$R$ n'est pas dérivable en $0$.**

## Partie III — Formule sommatoire de Poisson

### Q9
#### Solution

Fixons $M>0$. Pour $|x|\le M$ et $|n|>M/\pi$, l'inégalité triangulaire donne $|x+2\pi n|\ge\pi|n|$. Le module de $f(x+2\pi n)$ est alors majoré par $C_1/(1+\pi^2n^2)$. La série converge donc normalement sur tout segment, ce qui assure l'existence et la continuité de $F$ sur $\mathbb R$.

La convergence absolue autorise le décalage d'indice $m=n+1$ dans la somme définissant $F(x+2\pi)$ ; on retrouve $F(x)$. Ainsi **$F$ appartient à $C_{2\pi}$.**

### Q10
#### Solution

Le module de $\widehat f(n)e^{inx}$ est majoré par $C_2/(1+n^2)$, dont la somme sur $\mathbb Z$ est finie. La série converge normalement sur $\mathbb R$. Chaque terme étant continu et $2\pi$-périodique, **$G$ est bien définie et appartient à $C_{2\pi}$.**

### Q11
#### Solution

Soit $p\in\mathbb Z$. Par convergence uniforme sur $[0,2\pi]$, on peut intégrer terme à terme. Le changement de variable $u=t+2\pi n$ donne
$$\begin{aligned}
2\pi c_p(F)
&=\sum_{n\in\mathbb Z}\int_0^{2\pi} f(t+2\pi n)e^{-ipt}\,dt\\
&=\sum_{n\in\mathbb Z}\int_{2\pi n}^{2\pi(n+1)} f(u)e^{-ipu}\,du\\
&=\widehat f(p).
\end{aligned}$$
En effet, $e^{2\pi inp}=1$ et l'intégrale sur $\mathbb R$ converge absolument. Pour $G$, l'intégration terme à terme donne $c_p(G)=\widehat f(p)$ : la moyenne de $t\mapsto e^{i(n-p)t}$ sur une période vaut $1$ si $n=p$, et $0$ sinon.

Les fonctions $G$ et $2\pi F$ de $C_{2\pi}$ ont donc les mêmes coefficients. Par l'unicité admise,
$$\boxed{G=2\pi F}$$

### Q12
#### Solution

Pour $a>0$, posons $\lambda=a/(2\pi)$ et $g(t)=f(\lambda t)$. Par le changement de variable $u=\lambda t$,
$$\widehat g(x)=\frac{1}{\lambda}\widehat f\!\left(\frac{x}{\lambda}\right).$$
Les deux majorations de la partie III sont conservées, à changement des constantes près, puisque $1+\lambda^2t^2\ge\min(1,\lambda^2)(1+t^2)$, et de même pour $1/\lambda$.

Appliquons Q11 en $0$ à $g$ : la somme des $\widehat g(n)$ vaut $2\pi$ fois la somme des $g(2\pi n)$. En remplaçant $\lambda$ par sa valeur, il vient
$$\boxed{\sum_{n\in\mathbb Z} f(na)=\frac{1}{a}\sum_{n\in\mathbb Z}\widehat f\!\left(\frac{2\pi n}{a}\right)}$$

## Partie IV — Étude de la dérivabilité de $R$ en $\pi$

### Q13
#### Solution

Le développement de l'exponentielle donne, après soustraction de $1$ et division par $t^2$ pour $t\ne 0$,
$$f(t)=\sum_{k=0}^{\infty}\frac{i^{k+1}}{(k+1)!}\,t^{2k}.$$
Cette série entière, de rayon infini, a pour valeur $i$ en $0$. Elle représente donc $f$ sur toute la droite, d'où **$f\in C^\infty(\mathbb R,\mathbb C)$.**

### Q14
#### Solution

Notons $E(t)=e^{it^2}$. Pour $t\ne 0$, les dérivations donnent
$$\begin{aligned}
f'(t)&=\frac{2iE(t)}{t}-\frac{2(E(t)-1)}{t^3},\\
f''(t)&=-4E(t)-\frac{6iE(t)}{t^2}+\frac{6(E(t)-1)}{t^4}.
\end{aligned}$$
Comme $|E(t)|=1$, on en déduit aux deux infinis
$$\boxed{\lim_{t\to\pm\infty}f'(t)=0}$$
et
$$\boxed{f''(t)=-4e^{it^2}+O(t^{-2})}$$

### Q15
#### Solution

Pour $1\le A<B$, écrivons $e^{it^2}=(e^{it^2})'/(2it)$. Une intégration par parties donne
$$\int_A^B e^{it^2}\,dt
=\left[\frac{e^{it^2}}{2it}\right]_A^B+\frac{1}{2i}\int_A^B\frac{e^{it^2}}{t^2}\,dt.$$
Le terme de bord a une limite quand $B\to+\infty$ et la dernière intégrale converge absolument. Par continuité en $0$ et par parité, les intégrales sur les deux demi-droites convergent. **L'intégrale $I$ converge**, mais pas absolument car l'intégrande est de module $1$.

### Q16
#### Solution

La fonction $f$ est intégrable car elle est continue et $O(t^{-2})$ aux deux infinis. Posons $r(t)=f''(t)+4e^{it^2}$. Par Q13 et Q14, $r$ est également continue et intégrable. En complétant le carré et en translatant la variable, on obtient
$$\int_{\mathbb R}e^{i(t^2-xt)}\,dt=e^{-ix^2/4}I.$$
La translation est licite car les intégrales aux deux infinis convergent séparément d'après Q15. L'intégrale $J(x)$ de $f''(t)e^{-ixt}$ sur $\mathbb R$ existe donc et vérifie
$$J(x)=-4e^{-ix^2/4}I+\widehat r(x).$$
Son module est borné par $4|I|+\int_{\mathbb R}|r(t)|\,dt$, indépendamment de $x$.

Sur un segment $[A,B]$, deux intégrations par parties donnent
$$\int_A^B f''(t)e^{-ixt}\,dt
=\left[(f'(t)+ixf(t))e^{-ixt}\right]_A^B-x^2\int_A^B f(t)e^{-ixt}\,dt.$$
Comme $f$ et $f'$ tendent vers $0$ aux deux infinis, le passage à la limite donne $J(x)=-x^2\widehat f(x)$. La bornitude de $J$ entraîne
$$\boxed{\widehat f(x)=O(x^{-2})\qquad (|x|\to\infty)}$$

### Q17
#### Solution

Ici $F(x)=\sum_{n\ge 1}e^{in^2x}/n^2$. Les fonctions $f$ et $\widehat f$ sont continues (Q13 et Q3) et décroissent en module en $O(t^{-2})$ à l'infini (définition de $f$ et Q16). Elles satisfont donc aux majorations globales de la partie III.

Pour $h=\sqrt{x}>0$, la parité de $f$ puis Q12 donnent
$$\begin{aligned}
F(x)-F(0)
&=h^2\sum_{n=1}^{\infty} f(nh)\\
&=\frac{h^2}{2}\left(\sum_{n\in\mathbb Z} f(nh)-f(0)\right)\\
&=\frac h2\widehat f(0)-\frac{i h^2}{2}
+\frac h2\sum_{k\ne 0}\widehat f\!\left(\frac{2\pi k}{h}\right).
\end{aligned}$$
La somme sur les entiers non nuls vérifie
$$\sum_{k\ne 0}\left|\widehat f\!\left(\frac{2\pi k}{h}\right)\right|
\le \frac{C_2 h^2}{4\pi^2}\sum_{k\ne 0}\frac{1}{k^2}.$$
Sa contribution au développement est donc $O(h^3)$.

Enfin, $(tf(t))'=2i e^{it^2}-f(t)$, identité qui se prolonge en $0$ par continuité. Comme $tf(t)\to 0$ aux deux infinis, l'intégration donne $\widehat f(0)=2iI$. Finalement, lorsque $x\to 0^+$,
$$\boxed{F(x)=F(0)+iI\sqrt{x}-\frac{i}{2}x+O(x^{3/2})}$$
Les constantes demandées sont **$a=iI$ et $b=-i/2$.**

### Q18
#### Solution

On a $e^{i\pi n^2}=(-1)^n$. Ainsi $F(\pi+x)$ est la somme des termes d'indice pair de $F(x)$ moins celle des termes d'indice impair. La convergence absolue permet ce regroupement. La sous-série paire vaut
$$\sum_{m=1}^{\infty}\frac{e^{i(2m)^2x}}{(2m)^2}=\frac14F(4x).$$
En prenant deux fois cette sous-série et en retranchant la série totale, on obtient, pour tout $x\in\mathbb R$,
$$\boxed{F(\pi+x)=\frac12F(4x)-F(x)}$$

### Q19
#### Solution

D'après Q18,
$$F(\pi+x)-F(\pi)=\frac12\bigl(F(4x)-F(0)\bigr)-\bigl(F(x)-F(0)\bigr).$$
Lorsque $x\to 0^+$, les termes en $\sqrt{x}$ de Q17 s'annulent car $\sqrt{4x}=2\sqrt{x}$. Il reste $bx+O(x^{3/2})$. En prenant les parties imaginaires et en utilisant $R(\pi)=0$, il vient
$$R(\pi+x)=-\frac{x}{2}+O(x^{3/2}).$$
Par imparité et $2\pi$-périodicité de chaque terme, $R(\pi-x)=-R(\pi+x)$. Les taux d'accroissement en $\pi$ pour les pas $x$ et $-x$ sont donc égaux. Ils ont pour limite commune $-1/2$ : **$R$ est dérivable en $\pi$ et**
$$\boxed{R'(\pi)=-\frac12}$$

## Bilan

En $0$, le terme principal en $\sqrt{x}$ interdit une dérivée finie. En $\pi$, la relation entre $F(4x)$ et $F(x)$ élimine exactement ce terme. Le terme linéaire du développement obtenu par la formule de Poisson donne alors la dérivée.

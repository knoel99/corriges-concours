# Mines-Ponts MP — Maths 2 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/74a402fb70116f2da6d4f314df64b694d935b72d#diff-99f96d1eaff52541e5b58714277bfecb17935c4e63cc40497b08b3da07f2c3d8) |

## Présentation du sujet

Cette épreuve de quatre heures étudie la fonction de Wallis
$$f(x)=\int_0^{\pi/2}(\sin t)^x\,dt.$$
Les cinq parties portent sur le calcul auxiliaire de $\sigma(1)$, les équivalents de $f$ aux bornes de son domaine, son développement en série entière, le calcul de $f''(0)$ et sa caractérisation par une relation fonctionnelle et la convexité de son logarithme.

## Partie I — Calcul de $\sigma(1)$

### Q1
#### Solution

Pour $|x|\leq 1$, le module de $x^k/k^2$ est majoré par $1/k^2$. La série définissant $\sigma$ converge donc normalement sur $[-1,1]$. Sa somme y est continue puisque ses termes le sont. Pour $|x|>1$, le terme général ne tend pas vers zéro.

**Le domaine de $\sigma$ est $[-1,1]$, et $\sigma$ est continue sur tout ce segment.**

### Q2
#### Solution

Soit $P(t)=\alpha t^2+\beta t$. Deux intégrations par parties donnent, puisque $P''$ est constante et que l'intégrale de $\cos(nt)$ sur $[0,\pi]$ est nulle,
$$\int_0^\pi P(t)\cos(nt)\,dt
=\frac{(2\alpha\pi+\beta)(-1)^n-\beta}{n^2}.$$
Il suffit d'annuler le coefficient de $(-1)^n$ et de prendre $-\beta=1$, soit
$$\boxed{(\alpha,\beta)=\left(\frac{1}{2\pi},-1\right)}.$$

D'autre part,
$$2\sin(t/2)\cos(kt)=\sin((k+1/2)t)-\sin((k-1/2)t).$$
En sommant de $1$ à $n$ puis en divisant par $2\sin(t/2)$, non nul sur $]0,\pi]$, on trouve
$$\boxed{\sum_{k=1}^n\cos(kt)=\frac{\sin((n+1/2)t)}{2\sin(t/2)}-\frac12}.$$

### Q3
#### Solution

Pour $x>0$, une intégration par parties donne
$$\left|\int_0^\pi\varphi(t)\sin(xt)\,dt\right|
\leq\frac{|\varphi(0)|+|\varphi(\pi)|+\int_0^\pi|\varphi'(t)|\,dt}{x}.$$
L'intégrale tend donc vers zéro lorsque $x\to+\infty$.

Prenons $P(t)=t^2/(2\pi)-t$. Après simplification par $t$, le dénominateur de $\phi(t)=P(t)/(2\sin(t/2))$ est $\sin(t/2)/(t/2)$.

D'après la série entière du sinus, ce dénominateur se prolonge en une fonction lisse de valeur $1$ en zéro. Le quotient se prolonge donc en une fonction de classe $C^1$ sur $[0,\pi]$. D'après Q2,
$$\sum_{k=1}^n\frac1{k^2}
=\int_0^\pi\phi(t)\sin((n+1/2)t)\,dt-\frac12\int_0^\pi P(t)\,dt.$$
Le premier terme tend vers zéro et l'intégrale de $P$ vaut $-\pi^2/3$. Ainsi
$$\boxed{\sigma(1)=\frac{\pi^2}{6}}.$$

## Partie II — Équivalents

### Q4
#### Solution

Pour tout réel $x$ fixé, l'intégrande est continue et strictement positive sur $]0,\pi/2]$, et $(\sin t)^x\sim t^x$ en $0^+$. Le critère d'intégrabilité des puissances donne donc **$D_f=I=]-1,+\infty[$**.

Pour $x>-1$, on intègre par parties le produit $(\sin t)^{x+1}\sin t$ en prenant $-\cos t$ comme primitive du dernier facteur. Le terme de bord est nul, notamment en $0$ car $x+1>0$. Il vient
$$\begin{aligned}
f(x+2)&=(x+1)\int_0^{\pi/2}(\sin t)^x\cos^2t\,dt\\
&=(x+1)\bigl(f(x)-f(x+2)\bigr).
\end{aligned}$$
Ainsi
$$\boxed{(x+1)f(x)=(x+2)f(x+2)}.$$

### Q5
#### Solution

Sur tout segment $[a,b]\subset I$, pour $j\in\{0,1,2\}$, la dérivée d'ordre $j$ de l'intégrande par rapport à $x$ est majorée en valeur absolue par
$$(\sin t)^a|\ln(\sin t)|^j.$$
Près de zéro, ce majorant est équivalent à $t^a|\ln t|^j$. Pour $0<\eta<a+1$, les croissances comparées donnent
$$t^a|\ln t|^j=O(t^{a-\eta}).$$
Comme $a-\eta>-1$, le majorant est intégrable. La dérivation sous l'intégrale s'applique donc jusqu'à l'ordre deux et donne $f\in C^2(I)$ avec
$$f^{(j)}(x)=\int_0^{\pi/2}(\sin t)^x\bigl(\ln(\sin t)\bigr)^j\,dt.$$
Sur $]0,\pi/2[$, le logarithme est strictement négatif. Ainsi $f'<0$ et $f''>0$ sur $I$ : **$f$ est strictement décroissante et strictement convexe.**

### Q6
#### Solution

Lorsque $x\to-1^+$, le membre $(x+2)f(x+2)$ tend par continuité vers $f(1)=1$. Par Q4,
$$\boxed{f(x)\underset{x\to-1^+}{\sim}\frac1{x+1}}.$$

### Q7
#### Solution

Posons $u_n=f(n)f(n+1)$. La relation de Q4 donne $u_{n+1}=\frac{n+1}{n+2}u_n$. Ainsi $(n+1)u_n$ est constant, de valeur $u_0=\pi/2$. Donc
$$\boxed{f(n)f(n+1)=\frac{\pi}{2(n+1)}}.$$

Par décroissance et positivité de $f$,
$$\frac{n+1}{n+2}=\frac{f(n+2)}{f(n)}\leq\frac{f(n+1)}{f(n)}\leq1.$$
Les deux facteurs du produit sont donc équivalents, d'où $f(n)\sim\sqrt{\pi/(2n)}$. Pour $n=\lfloor x\rfloor$, on a $f(n+1)\leq f(x)\leq f(n)$ et $n\sim x$ en $+\infty$. Par encadrement,
$$\boxed{f(x)\underset{x\to+\infty}{\sim}\sqrt{\frac{\pi}{2x}}}.$$

### Q8
#### Solution

La courbe a une seule branche, positive, strictement décroissante et convexe. Ses asymptotes sont **$x=-1$** à gauche et **$y=0$** en $+\infty$. Elle passe par $A=(0,\pi/2)$, $B=(1,1)$ et $C=(2,\pi/4)$, ce dernier point résultant de Q4. Voici son allure, sans échelle :

```text
              y
              ↑
    :*        │
    : *       │
    :  *      │
    :   *     │
    :    **   │
    :      ***A
    :         │****
    :         │    *****B
    :         │          *********C
    :         │                    *************** ...
────┼─────────┼─────────┼─────────┼────────────────────→ x
   -1         0         1         2
```

L'ordonnée croît comme $1/(x+1)$ au voisinage droit de $-1$ et décroît comme $\sqrt{\pi/(2x)}$ à l'infini.

## Partie III — Développement en série entière

### Q9
#### Solution

On a $\ln(\sin t)=\ln t+O(t^2)$ en $0^+$. Pour chaque entier $n\geq1$, $|\ln t|^n=o(t^{-1/2})$ en zéro, d'où l'intégrabilité absolue de $(\ln(\sin t))^n$.

Le cas $n=0$ donne $D_0=\pi/2$. Par le changement de variable $u=\pi/2-t$,
$$\boxed{D_1=\int_0^{\pi/2}\ln(\cos u)\,du}.$$

### Q10
#### Solution

Par Q5, $f'(0)=D_1$. En ajoutant les deux expressions de $D_1$ de Q9 et en posant $u=2t$, on trouve
$$\begin{aligned}
2D_1&=\int_0^{\pi/2}\ln(\sin(2t))\,dt-\frac{\pi}{2}\ln 2\\
&=\frac12\int_0^\pi\ln(\sin u)\,du-\frac{\pi}{2}\ln 2\\
&=D_1-\frac{\pi}{2}\ln 2,
\end{aligned}$$
la dernière égalité résultant de la symétrie autour de $\pi/2$. Ainsi
$$\boxed{f'(0)=-\frac{\pi}{2}\ln 2}.$$

Pour $f'(1)$, on pose $u=\cos t$ dans l'intégrale de $\sin t\ln(\sin t)$. Il vient
$$f'(1)=\frac12\int_0^1\bigl(\ln(1-u)+\ln(1+u)\bigr)\,du.$$
Les deux intégrales valent respectivement $-1$ et $2\ln 2-1$, par la primitive $v\ln v-v$ de $\ln v$. D'où
$$\boxed{f'(1)=\ln 2-1}.$$

### Q11
#### Solution

Le changement de variable $u=-\ln(\sin t)$ donne $dt=-du/\sqrt{e^{2u}-1}$ et renverse les bornes. Par conséquent
$$\boxed{(-1)^nD_n=\int_0^\infty\frac{u^n}{\sqrt{e^{2u}-1}}\,du}.$$

Pour $u>0$, on a $1\leq(1-e^{-2u})^{-1/2}\leq(1-e^{-2u})^{-1}$. Il s'ensuit que
$$\begin{aligned}
0&\leq\frac{1}{\sqrt{e^{2u}-1}}-e^{-u}\\
&\leq\frac{e^{-u}}{e^{2u}-1}\\
&\leq\frac{e^{-u}}{2u}.
\end{aligned}$$
Or $\int_0^\infty u^m e^{-u}\,du=m!$ pour tout entier $m\geq0$, par intégrations par parties successives. Après multiplication par $u^n$ et intégration, pour $n\geq1$,
$$0\leq(-1)^nD_n-n!\leq\frac{(n-1)!}{2}.$$
En divisant par $n!$, on obtient
$$\boxed{D_n\underset{n\to\infty}{\sim}(-1)^n n!}.$$

### Q12
#### Solution

Fixons $|x|<1$. Les sommes partielles du développement de $\exp(x\ln(\sin t))$ sont majorées en module par $\exp(|x|\,|\ln(\sin t)|)=(\sin t)^{-|x|}$. Cette fonction est intégrable d'après Q4. Par convergence dominée,
$$\boxed{f(x)=\sum_{n=0}^{\infty}\frac{D_n}{n!}x^n}.$$
D'après Q11, $|D_n|/n!\to1$ : **le rayon de convergence est exactement $1$.**

## Partie IV — Convergence de suite de fonctions

### Q13
#### Solution

L'argument du logarithme est lisse et minoré par $\min(a^2,b^2)>0$. Ainsi $\Psi$ est de classe $C^1$ sur $\mathbb R$.

Posons $c=(a+b)/2$. Alors $a=c(1-\rho)$ et $b=c(1+\rho)$. On a
$$a^2\cos^2x+b^2\sin^2x=c^2(1-2\rho\cos(2x)+\rho^2).$$
La dérivée de $\Psi$ vaut donc $4\rho\sin(2x)/(1-2\rho\cos(2x)+\rho^2)$. Comme $|\rho|<1$, la série géométrique de raison $z=\rho e^{2ix}$ donne
$$\begin{aligned}
\sum_{k=1}^{\infty}\rho^k\sin(2kx)
&=\operatorname{Im}\!\left(\frac{z}{1-z}\right)\\
&=\frac{\rho\sin(2x)}{1-2\rho\cos(2x)+\rho^2}.
\end{aligned}$$
Ainsi
$$\boxed{\Psi'(x)=4\sum_{k=1}^{\infty}\rho^k\sin(2kx)}.$$

### Q14
#### Solution

La série de Q13 converge normalement sur $\mathbb R$. On peut l'intégrer terme à terme entre $0$ et $x$, d'où
$$\Psi(x)=2\ln a+2\sum_{k=1}^\infty\frac{\rho^k}{k}(1-\cos(2kx)).$$
Or $\sum_{k\geq1}\rho^k/k=-\ln(1-\rho)$ et $a/(1-\rho)=(a+b)/2$. Par conséquent,
$$\boxed{\Psi(x)=2\ln\!\left(\frac{a+b}{2}\right)-2\sum_{k=1}^{\infty}\frac{\rho^k}{k}\cos(2kx)}.$$

### Q15
#### Solution

Le terme d'indice $k\geq1$ de la série de Q14 est majoré en module par $2|\rho|^k/k$. La série converge donc normalement sur $[0,\pi]$. Ses sommes partielles convergent uniformément vers $\Psi$ et sont uniformément bornées, ce qui donne la convergence uniforme de leurs carrés vers $\Psi^2$.

Pour $k,\ell\geq1$, l'intégrale de $\cos(2kx)$ sur ce segment est nulle et celle de $\cos(2kx)\cos(2\ell x)$ vaut $\frac{\pi}{2}\delta_{k\ell}$ par linéarisation. En intégrant le carré de la somme partielle puis en passant à la limite, il vient
$$\boxed{\int_0^\pi\Psi(x)^2\,dx
=4\pi\left(\ln\frac{a+b}{2}\right)^2+2\pi\sigma(\rho^2)}.$$

### Q16
#### Solution

Pour $0<t<\pi$, l'argument du logarithme tend vers $\sin^2t>0$, donc $\Psi_n(t)\to2\ln(\sin t)$. En revanche, $\Psi_n(\pi)=-2\ln(n+1)\to-\infty$. **Il n'y a pas de convergence simple à valeurs réelles sur $]0,\pi]$ tout entier, mais il y en a une sur $]0,\pi[$.**

Pour $0<t<\pi$, comme $b_n\geq1/2$ et que les deux coefficients $a_n,b_n$ sont au plus $1$,
$$\tfrac14\sin^2t\leq a_n^2\cos^2t+b_n^2\sin^2t\leq1.$$
Il en résulte que $\Psi_n(t)^2\leq4(\ln 2-\ln(\sin t))^2$. Ce majorant est intégrable par Q9 et symétrie. Par convergence dominée,
$$\lim_{n\to\infty}\int_0^\pi\Psi_n(t)^2\,dt
=4\int_0^\pi(\ln(\sin t))^2\,dt=8D_2.$$
Ici $a_n+b_n=1$ et $\rho_n=(n-1)/(n+1)\to1$. Par Q15, la continuité de $\sigma$ et Q3, la même limite vaut $4\pi(\ln 2)^2+\pi^3/3$. Comme $f''(0)=D_2$,
$$\boxed{f''(0)=\frac{\pi}{2}(\ln 2)^2+\frac{\pi^3}{24}}.$$

## Partie V — Convexité logarithmique

### Q17
#### Solution

L'intégrande de $f$ est strictement positive, donc $f>0$ sur $I$.

Fixons $x\in I$. Sur $[\varepsilon,\pi/2]$, appliquons Cauchy-Schwarz aux fonctions $t\mapsto(\sin t)^{x/2}$ et $t\mapsto(\sin t)^{x/2}\ln(\sin t)$.

Les trois intégrales de l'inégalité convergent lorsque $\varepsilon\to0^+$ d'après Q5. Il vient
$$f'(x)^2\leq f(x)f''(x).$$
Ainsi $(\ln f)''=(ff''-(f')^2)/f^2\geq0$. **La fonction $f$ est ln-convexe sur $I$.**

### Q18
#### Solution

La relation de Q4 à l'argument $2x$ donne, après passage au logarithme,
$$\widetilde f(x+1)-\widetilde f(x)=\ln\!\left(\frac{2x+1}{2x+2}\right).$$
En sommant ces accroissements aux arguments $x+k$, pour $0\leq k<p$, on obtient
$$\boxed{\widetilde f(x+p)=\widetilde f(x)+\sum_{k=0}^{p-1}\ln\!\left(\frac{2x+2k+1}{2x+2k+2}\right)}.$$

### Q19
#### Solution

La fonction $\widetilde f$ est convexe sur $\mathbb R_+$ par Q17 et composition avec $x\mapsto2x$.

Pour $0<x\leq p$, la croissance des pentes s'applique d'abord aux points d'abscisses $n-1<n<n+x$, puis aux sécantes issues de $n$ et d'extrémités $n+x$ et $n+p$. On obtient
$$\boxed{\widetilde f(n)-\widetilde f(n-1)
\leq\frac{\widetilde f(n+x)-\widetilde f(n)}{x}
\leq\frac{\widetilde f(n+p)-\widetilde f(n)}{p}}.$$
Le membre de gauche vaut $\ln((2n-1)/(2n))$ et tend vers zéro. Pour $p$ fixé, celui de droite est, par Q18, la moyenne de $p$ logarithmes qui tendent tous vers zéro. Pour tout $x>0$ fixé, on peut choisir un entier $p\geq x$. Par encadrement,
$$\boxed{\lim_{n\to\infty}\bigl(\widetilde f(n+x)-\widetilde f(n)\bigr)=0}.$$

### Q20
#### Solution

La fonction $f$ vérifie les trois propriétés demandées. Soit $g$ une autre solution, et posons $G(x)=\ln g(2x)$ pour $x\geq0$.

La convexité de $G$ et ses accroissements de pas $1$, identiques à ceux de $\widetilde f$, permettent de lui appliquer le raisonnement de Q19. Ainsi $G(n+x)-G(n)\to0$ pour tout $x>0$ fixé.

La différence $H=G-\widetilde f$ vérifie $H(x+1)=H(x)$ sur $\mathbb R_+$. Pour tout entier $n\geq1$,
$$H(x)-H(0)=\bigl(G(n+x)-G(n)\bigr)-\bigl(\widetilde f(n+x)-\widetilde f(n)\bigr).$$
Le passage à la limite donne $H(x)=H(0)$. Or $g(0)=f(0)$, donc $H(0)=0$ et $g=f$ sur $\mathbb R_+$.

Enfin, pour $-1<t<0$, la relation (1) détermine $g(t)$ à partir de $g(t+2)=f(t+2)$, puisque $t+1\neq0$. Ainsi **$f$ est l'unique solution sur $I$.**

### Q21
#### Solution

Pour $T>0$, soit $g$ une solution. La fonction $x\mapsto g(Tx)$ est ln-convexe sur $I$. Elle vérifie (1) en posant $t=Tx$ et en divisant la relation par $T$.

Multipliée par $\pi/(2g(0))$, elle a aussi la normalisation de Q20. On en déduit que toutes les solutions sont de la forme
$$\boxed{g(t)=C f(t/T),\qquad C>0,\quad t>-T}.$$
Réciproquement, ces fonctions vérifient la relation par Q4 ; leur logarithme est convexe par changement d'échelle et ajout de la constante $\ln C$.

### Q22
#### Solution

À $t=-T$, la relation imposerait $0=T h(T)$. Or $T>0$ et une fonction ln-convexe est strictement positive. **Il n'existe donc pas de telle fonction sur $\mathbb R$.**

## Bilan

La fonction de Wallis est déterminée sur $]-1,+\infty[$ par la relation (1), la ln-convexité et sa valeur $\pi/2$ en zéro. Son développement en série entière centré en zéro a pour rayon $1$. Le calcul de son coefficient d'ordre deux fait intervenir la somme $\sigma(1)=\pi^2/6$ obtenue en première partie.

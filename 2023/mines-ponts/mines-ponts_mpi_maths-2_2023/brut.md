# Mines-Ponts MPI — Maths 2 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1755da8ef57ece3f3f120a94e34aa7fe2563c070#diff-5118ae597e88bd1c65cedfdda90f809a3178fb420ce9c4e76414696444def465) |

## Présentation du sujet

Deuxième épreuve de mathématiques du concours Mines-Ponts, filière MPI, session 2023 (durée 4 h, calculatrice interdite), intitulée « Fonction de Wallis ». L'énoncé fixe $I = \ ]-1,+\infty[$ et définit
$$
\begin{aligned}
\sigma(x)&=\sum_{k=1}^{+\infty}\frac{x^{k}}{k^{2}},\\
f(x)&=\int_{0}^{\pi/2}(\sin t)^{x}\,dt.
\end{aligned}
$$

Cinq parties, 22 questions :

- **Partie 1 — Calcul de $\sigma(1)$** (Q1–Q3) : domaine et continuité de $\sigma$, identité de Fourier polynomiale sur $[0,\pi]$, noyau de Dirichlet, lemme de Riemann-Lebesgue, et $\sigma(1)=\pi^{2}/6$ ;
- **Partie 2 — Équivalents** (Q4–Q8) : domaine de $f$, équation fonctionnelle $(x+1)f(x)=(x+2)f(x+2)$, régularité $C^{2}$, décroissance, convexité, équivalents en $-1$ et $+\infty$, graphe ;
- **Partie 3 — Développement en série entière** (Q9–Q12) : intégrales $D_{n}=\int_{0}^{\pi/2}(\ln\sin t)^{n}dt$, calcul de $f'(0)$, $f'(1)$,
  changement de variable $u=-\ln\sin t$, équivalent $D_{n}\sim(-1)^{n}n!$, analyticité de $f$ sur $]-1,1[$ ;
- **Partie 4 — Convergence de suite de fonctions** (Q13–Q16) : fonctions $\Psi(x)=\ln(a^{2}\cos^{2}x+b^{2}\sin^{2}x)$, série de Fourier de $\Psi'$, intégrale de $\Psi^{2}$, suite $\Psi_{n}$ et calcul de $f''(0)$ ;
- **Partie 5 — Convexité logarithmique** (Q17–Q22) : $f$ est ln-convexe, identité de translation pour $\tilde f=\ln\circ f\circ(2\cdot)$, inégalité des trois cordes, unicité de $f$ (Q20), généralisation à un paramètre $T$ (Q21), impossibilité sur $\mathbb R$ entier (Q22).

Notions mobilisées : séries de fonctions et convergence normale, séries entières, théorèmes de dérivation sous le signe somme, intégrales généralisées, intégration par parties, lemme de Riemann-Lebesgue, convexité et inégalité des trois cordes, inégalité de Cauchy-Schwarz.

## Partie 1 — Calcul de σ(1)

### Q1
#### Solution
La série entière $\sigma(x)=\sum x^{k}/k^{2}$ a pour rayon de convergence $R=1$ (règle de d'Alembert : $k^{2}/(k+1)^{2}\to 1$).
En $x=1$, $\sum 1/k^{2}$ converge ; en $x=-1$, $\sum (-1)^{k}/k^{2}$ converge absolument. Donc
$$\boxed{D_{\sigma}=[-1,1]}$$
Pour tout $x\in[-1,1]$, $|x^{k}/k^{2}|\le 1/k^{2}$ et $\sum 1/k^{2}<+\infty$ : la série converge **normalement** sur $[-1,1]$.
Chaque terme $x\mapsto x^{k}/k^{2}$ étant continu, la somme $\sigma$ est continue sur $[-1,1]$.

### Q2
#### Solution
Pour $n\ge 1$, deux intégrations par parties donnent
$$\int_{0}^{\pi}t\cos(nt)\,dt=\frac{(-1)^{n}-1}{n^{2}}$$
et
$$\int_{0}^{\pi}t^{2}\cos(nt)\,dt=\frac{2\pi(-1)^{n}}{n^{2}}.$$
En posant $\alpha=\frac{1}{2\pi}$ et $\beta=-1$, on obtient, pour tout entier $n\ge 1$ (la valeur $n=0$ est exclue puisque $1/n^{2}$ n'est pas défini) :
$$\int_{0}^{\pi}\Big(\frac{t^{2}}{2\pi}-t\Big)\cos(nt)\,dt=\frac{1}{n^{2}}.$$
$$\boxed{(\alpha,\beta)=\left(\frac{1}{2\pi},-1\right)}$$
Pour $t\in\ ]0,\pi]$, la somme géométrique de raison $e^{it}\ne1$ donne
$$
\begin{aligned}
\sum_{k=-n}^{n}e^{ikt}
&=e^{-int}\frac{1-e^{i(2n+1)t}}{1-e^{it}}\\
&=\frac{\sin((n+\tfrac12)t)}{\sin(t/2)},
\end{aligned}
$$
d'où, en passant à la partie réelle et en isolant le terme $k=0$,
$$\boxed{\sum_{k=1}^{n}\cos(kt)=\frac{\sin\big((2n+1)t/2\big)}{2\sin(t/2)}-\frac12}$$

### Q3
#### Solution
Soit $\varphi\in C^{1}([0,\pi])$. Pour $x>0$, une intégration par parties donne
$$\int_{0}^{\pi}\varphi(t)\sin(xt)\,dt=\Big[-\frac{\varphi(t)\cos(xt)}{x}\Big]_{0}^{\pi}+\frac1x\int_{0}^{\pi}\varphi'(t)\cos(xt)\,dt,$$
et donc
$$\left|\int_{0}^{\pi}\varphi(t)\sin(xt)\,dt\right|\le\frac{|\varphi(0)|+|\varphi(\pi)|+\int_{0}^{\pi}|\varphi'(t)|\,dt}{x}\xrightarrow[x\to+\infty]{}0.$$
C'est le lemme de Riemann-Lebesgue pour les fonctions $C^{1}$ :
$$\boxed{\lim_{x\to+\infty}\int_{0}^{\pi}\varphi(t)\sin(xt)\,dt=0}$$

Appliquons-le au calcul de $\sigma(1)$. Pour $N\ge 1$, d'après Q2,
$$
\begin{aligned}
\sum_{n=1}^{N}\frac{1}{n^{2}}
&=\int_{0}^{\pi}\Big(\frac{t^{2}}{2\pi}-t\Big)\sum_{n=1}^{N}\cos(nt)\,dt\\
&=\int_{0}^{\pi}\Big(\frac{t^{2}}{2\pi}-t\Big)\frac{\sin((2N+1)t/2)}{2\sin(t/2)}\,dt\\
&\quad-\frac12\int_{0}^{\pi}\Big(\frac{t^{2}}{2\pi}-t\Big)dt.
\end{aligned}
$$
Pour $t\in\ ]0,\pi]$, posons
$$
\begin{aligned}
\varphi(t)&=\frac{t^{2}/(2\pi)-t}{2\sin(t/2)}\\
&=\frac{t/(2\pi)-1}{2\sin(t/2)/t}.
\end{aligned}
$$
Le dénominateur de la dernière fraction se prolonge en $0$ par la valeur $1$ et est de classe $C^1$ grâce à la série entière
$$\frac{2\sin(t/2)}{t}=\sum_{k=0}^{+\infty}\frac{(-1)^k(t/2)^{2k}}{(2k+1)!}.$$
Il ne s'annule pas sur $[0,\pi]$. Ainsi, en posant $\varphi(0)=-1$, on obtient une fonction de classe $C^1$ sur ce segment.
Avec $x=(2N+1)/2\to+\infty$, le lemme précédent montre que la première intégrale tend vers zéro. La seconde vaut
$$
\begin{aligned}
-\frac12\left[\frac{t^{3}}{6\pi}-\frac{t^{2}}{2}\right]_{0}^{\pi}&=-\frac12\left(\frac{\pi^{2}}{6}-\frac{\pi^{2}}{2}\right)\\
&=\frac{\pi^{2}}{6}.
\end{aligned}
$$
En passant à la limite $N\to+\infty$ :
$$\boxed{\sigma(1)=\frac{\pi^2}{6}}$$

## Partie 2 — Équivalents

### Q4
#### Solution
Pour $x>-1$, au voisinage de $t=0$, $(\sin t)^{x}\sim t^{x}$ et $\int_{0}t^{x}dt$ converge si et seulement si $x>-1$ ; le reste de $[0,\pi/2]$ ne pose pas de problème.
Pour $x\le -1$, comme $\sin t\le t$ et $u\mapsto u^{x}$ est décroissante, $(\sin t)^{x}\ge t^{x}$ au voisinage de $0$, et $\int_{0}t^{x}dt=+\infty$. Donc
$$\boxed{D_{f}=I=\ ]-1,+\infty[}$$
Équation fonctionnelle : pour $x\in I$,
$$
\begin{aligned}
f(x+2)&=\int_{0}^{\pi/2}\sin^{x}t\,(1-\cos^{2}t)\,dt\\
&=f(x)-\int_{0}^{\pi/2}\sin^{x}t\cos^{2}t\,dt.
\end{aligned}
$$
Dans la dernière intégrale, intégration par parties avec $u=\cos t$ et $dv=\sin^{x}t\cos t\,dt$ (soit $v=\sin^{x+1}t/(x+1)$) :
$$
\begin{aligned}
\int_{0}^{\pi/2}\sin^{x}t\cos^{2}t\,dt&=\Big[\frac{\sin^{x+1}t\cos t}{x+1}\Big]_{0}^{\pi/2}+\frac{1}{x+1}\int_{0}^{\pi/2}\sin^{x+2}t\,dt\\
&=\frac{f(x+2)}{x+1}.
\end{aligned}
$$
Ainsi $f(x+2)=f(x)-\dfrac{f(x+2)}{x+1}$, ce qui donne
$$\boxed{(x+1)f(x)=(x+2)f(x+2)\qquad\text{pour tout }x\in I}\tag{1}$$

### Q5
#### Solution
Pour $k\in\mathbb N$, $\dfrac{\partial^{k}}{\partial x^{k}}(\sin t)^{x}=(\ln\sin t)^{k}(\sin t)^{x}$. Sur tout segment $[a,b]\subset I$ (avec $a>-1$), pour $t\in\ ]0,\pi/2]$,
$$|\ln(\sin t)|^{k}(\sin t)^{x}\le C_{k}(\sin t)^{(a-1)/2},$$
car $|\ln u|^{k}u^{(a+1)/2}$ est borné sur $\ ]0,1]$ et $(\sin t)^{x-(a+1)/2}\le(\sin t)^{(a-1)/2}$ puisque $\sin t\le 1$ ; or $(\sin t)^{(a-1)/2}$ est intégrable car $(a-1)/2>-1$.
Le théorème de dérivation sous le signe somme donne alors $f\in C^{\infty}(I)$ et
$$f^{(k)}(x)=\int_{0}^{\pi/2}(\ln\sin t)^{k}(\sin t)^{x}\,dt.$$
En particulier $f'(x)=\int_{0}^{\pi/2}\ln(\sin t)(\sin t)^{x}dt<0$ (intégrande $<0$ sur $\ ]0,\pi/2[$), donc $f$ est strictement décroissante ; et $f''(x)=\int_{0}^{\pi/2}(\ln\sin t)^{2}(\sin t)^{x}dt>0$, donc $f$ est strictement convexe.
**Conclusion : $f$ est de classe $C^{2}$, décroissante et convexe sur $I$.**

### Q6
#### Solution
Écrivons
$$
\begin{aligned}
f(x)&=\int_{0}^{\pi/2}t^{x}\,dt+\int_{0}^{\pi/2}\big[(\sin t)^{x}-t^{x}\big]dt\\
&=\frac{(\pi/2)^{x+1}}{x+1}+\int_{0}^{\pi/2}\big[(\sin t)^{x}-t^{x}\big]dt.
\end{aligned}
$$
Pour $-1<x\le0$ et $0<t\le\pi/2$, on a
$$(\sin t)^x-t^x=t^x\left[\left(\frac{\sin t}{t}\right)^x-1\right].$$
Par concavité du sinus, $\sin t/t\in[2/\pi,1]$. Sur ce segment, $|xu^{x-1}|\le(\pi/2)^2$ uniformément en $x$. L'inégalité des accroissements finis et la majoration $0\le1-\sin t/t\le t^2/6$ issue de la formule de Taylor à l'ordre deux donnent
$$|(\sin t)^x-t^x|\le C t^{x+2}\le C\frac{\pi}{2}\,t,$$
car $t^{x+1}\le\max(1,t)$. Par convergence dominée, le reste tend donc, quand $x\to-1^+$, vers la constante finie
$$\int_0^{\pi/2}\left(\frac{1}{\sin t}-\frac{1}{t}\right)dt.$$
Comme $(\pi/2)^{x+1}\to1$, on obtient
$$\boxed{f(x)\sim\frac{1}{x+1}\qquad(x\to-1^{+})}$$

### Q7
#### Solution
Pour $n\ge 0$, la même intégration par parties qu'en Q4 (avec $x=n$) donne la relation de récurrence de Wallis
$$f(n+2)=\frac{n+1}{n+2}f(n).$$
Posons $u_{n}=f(n)f(n+1)$. Alors $u_{n+1}=\frac{n+1}{n+2}u_{n}$ et $u_{0}=f(0)f(1)=\frac{\pi}{2}\times 1=\frac{\pi}{2}$, d'où par télescopage
$$
\begin{aligned}
u_{n}&=u_{0}\prod_{k=0}^{n-1}\frac{k+1}{k+2}\\
&=\frac{\pi}{2}\cdot\frac{1}{n+1},
\end{aligned}
$$
soit
$$\boxed{f(n)f(n+1)=\frac{\pi}{2(n+1)}\qquad(n\in\mathbb N)}$$
Montrons $f(n)\sim\sqrt{\pi/(2n)}$.
$f$ est décroissante, donc $f(n)\ge f(n+1)$ ; pour $n\ge1$, (1) en $x=n-1$ donne $nf(n-1)=(n+1)f(n+1)$, donc $f(n)\le f(n-1)=\frac{n+1}{n}f(n+1)$. Ainsi
$$1\le\frac{f(n)}{f(n+1)}\le\frac{n+1}{n}\xrightarrow[n\to\infty]{}1,$$
et par conséquent
$$f(n)^{2}=f(n)f(n+1)\cdot\frac{f(n)}{f(n+1)}\sim\frac{\pi}{2n},$$
soit $f(n)\sim\sqrt{\pi/(2n)}$. Pour $x\to+\infty$ réel, avec $n=\lfloor x\rfloor$, la décroissance donne $f(n+1)\le f(x)\le f(n)$, et les deux bornes sont $\sim\sqrt{\pi/(2n)}\sim\sqrt{\pi/(2x)}$ :
$$\boxed{f(x)\sim\sqrt{\frac{\pi}{2x}}\qquad(x\to+\infty)}$$

### Q8
#### Solution
Allure générale de $f$ sur $I=\ ]-1,+\infty[$ :

- **asymptote verticale** $x=-1$ : $f(x)\sim\frac{1}{x+1}\to+\infty$ quand $x\to-1^{+}$, et $f'(x)\sim-\frac{1}{(x+1)^{2}}\to-\infty$ ;
- $f$ est **strictement décroissante** et **strictement convexe** ($f''>0$) ;
- points remarquables : $f(0)=\pi/2$, $f(1)=1$, $f(2)=\pi/4$ ;
- **asymptote horizontale** $y=0$ en $+\infty$ : $f(x)\sim\sqrt{\pi/(2x)}\to 0$, avec $f'(x)\to 0^{-}$.

En dérivant (1) et en utilisant la continuité de $f$ et $f'$ en $1$, on obtient
$$(x+1)^2 f'(x)=-f(x+2)+(x+1)(x+2)f'(x+2)\xrightarrow[x\to-1^+]{}-1.$$
En $+\infty$, $f'$ est croissante et négative. Sa limite est nulle, car une limite strictement négative entraînerait $f(x)\to-\infty$ par le théorème des accroissements finis.

```text
     ┊     ↑ f(x)
     ┊ ↑   │
   3 ┊ ·   ┤
     ┊  ·  │
     ┊  ·  │
     ┊  ·  │
     ┊   · │
   2 ┊   · ┤
     ┊    ·│
 π/2 ┊     ●
     ┊     │·
     ┊     │ ╲··
   1 ┊     ┤    ·●··
 π/4 ┊     ┤        ···●····
     ┊     │                ··················
     ┊     │                                  ···············…
     ┊     │
─────┼─────┼─────┬─────┬─────┬─────┬─────┬─────┬─────┬─────┬──→ x
    −1     0     1     2     3     4     5     6     7     8
```

## Partie 3 — Développement en série entière

### Q9
#### Solution
Au voisinage de $t=0$, $|\ln\sin t|^{n}\sim|\ln t|^{n}=o(t^{-1/2})$, donc l'intégrande est intégrable en $0$ ; sur $[\varepsilon,\pi/2]$ il est continu. Ainsi, pour tout $n\in\mathbb N$,
$$\boxed{D_{n}=\int_{0}^{\pi/2}(\ln\sin t)^{n}\,dt \text{ converge}}$$
($D_{0}=\pi/2$). Par le changement de variable $u=\pi/2-t$,
$$\boxed{D_{1}=\int_{0}^{\pi/2}\ln(\sin t)\,dt=\int_{0}^{\pi/2}\ln(\cos u)\,du}$$

### Q10
#### Solution
D'après Q5, $f'(x)=\int_{0}^{\pi/2}\ln(\sin t)(\sin t)^{x}dt$, donc $f'(0)=D_{1}$. D'après Q9,
$$
\begin{aligned}
2D_{1}&=\int_{0}^{\pi/2}\ln(\sin t\cos t)\,dt\\
&=\int_{0}^{\pi/2}\ln\frac{\sin 2t}{2}\,dt.
\end{aligned}
$$
Le changement $u=2t$ et la symétrie $u\mapsto\pi-u$ donnent $\int_{0}^{\pi}\ln\sin u\,du=2D_{1}$, d'où
$$2D_{1}=D_{1}-\frac{\pi}{2}\ln 2.$$
$$\boxed{f'(0)=D_{1}=-\frac{\pi}{2}\ln 2}$$
Pour $f'(1)$, le changement $u=\cos t$ ($\sin t\,dt=-du$) donne
$$
\begin{aligned}
f'(1)&=\int_{0}^{\pi/2}\sin t\,\ln(\sin t)\,dt\\
&=\int_{0}^{1}\ln\sqrt{1-u^{2}}\,du\\
&=\frac12\int_{0}^{1}\big[\ln(1-u)+\ln(1+u)\big]du.
\end{aligned}
$$
Or $\int_{0}^{1}\ln(1-u)du=-1$ et $\int_{0}^{1}\ln(1+u)du=2\ln 2-1$, donc
$$\boxed{f'(1)=\ln 2-1}$$

### Q11
#### Solution
Posons $u=-\ln(\sin t)$ sur $]0,\pi/2[$. Alors $\sin t=e^{-u}$ et $dt=-\dfrac{du}{\sqrt{e^{2u}-1}}$.
Quand $t$ croît de $0$ à $\pi/2$, $u$ décroît de $+\infty$ à $0$.
Pour $n\ge1$,
$$
\begin{aligned}
D_{n}&=\int_{0}^{\pi/2}(\ln\sin t)^{n}\,dt\\
&=(-1)^{n}\int_{0}^{+\infty}\frac{u^{n}}{\sqrt{e^{2u}-1}}\,du,
\end{aligned}
$$
$$\boxed{(-1)^{n}D_{n}=I_{n}:=\int_{0}^{+\infty}\frac{u^{n}}{\sqrt{e^{2u}-1}}\,du}$$
Pour comparer $I_n$ à une factorielle, posons $J_n=\int_0^{+\infty}u^ne^{-u}\,du$. Ces intégrales convergent par croissance comparée. Une intégration par parties donne $J_n=nJ_{n-1}$ pour $n\ge1$, et $J_0=1$, donc $J_n=n!$.

Pour $u>0$, les inégalités $2u\le e^{2u}-1\le e^{2u}$ donnent
$$u^ne^{-u}\le\frac{u^n}{\sqrt{e^{2u}-1}}\le\frac{u^{n-1/2}}{\sqrt2}.$$
Les contributions de $]0,\sqrt n]$ à $I_n$ et à $J_n$ sont donc majorées par
$$\frac{(\sqrt n)^{n+1/2}}{\sqrt2\,(n+1/2)}=o(n!),$$
car, par la formule de Stirling, le quotient de ce majorant par $n!$ est en $O\big((e/\sqrt n)^n\big)$.

Pour $u\ge\sqrt n$, le rapport des intégrandes vérifie
$$1\le(1-e^{-2u})^{-1/2}\le(1-e^{-2\sqrt n})^{-1/2}\longrightarrow1.$$
L'intégrale sur $[\sqrt n,+\infty[$ qui complète $J_n$ est équivalente à $n!$. Par encadrement, celle qui complète $I_n$ lui est équivalente. Ainsi
$$\boxed{D_{n}\sim(-1)^{n}\,n!\qquad(n\to+\infty)}$$

### Q12
#### Solution
Pour $|x|<1$ et $0<t\le\pi/2$, la série de l'exponentielle donne
$$(\sin t)^x=\sum_{n=0}^{+\infty}\frac{x^n(\ln\sin t)^n}{n!}.$$
Ses termes sont intégrables par Q9. Comme $\ln\sin t\le0$, on a
$$
\begin{aligned}
\sum_{n=0}^{+\infty}\int_0^{\pi/2}\frac{|x|^n|\ln\sin t|^n}{n!}\,dt
&=\sum_{n=0}^{+\infty}\frac{|D_n|}{n!}|x|^n\\
&<+\infty,
\end{aligned}
$$
par comparaison à une série géométrique, puisque $|D_n|/n!\to1$ d'après Q11. La somme est continue sur $]0,\pi/2]$. Le théorème d'intégration terme à terme donne donc
$$\boxed{f(x)=\sum_{n=0}^{+\infty}\frac{D_{n}}{n!}\,x^{n}}$$
$f$ est développable en série entière sur $]-1,1[$, de rayon exactement $1$ (car $f(x)\to+\infty$ quand $x\to-1^{+}$).

## Partie 4 — Convergence de suite de fonctions

### Q13
#### Solution
Comme $a^{2}\cos^{2}x+b^{2}\sin^{2}x\ge\min(a^{2},b^{2})>0$, $\Psi$ est de classe $C^{\infty}$ sur $\mathbb R$. Posons $q=(a^2-b^2)/(a^2+b^2)$. La dérivée de $\Psi$ vaut
$$
\begin{aligned}
\Psi'(x)&=\frac{(b^2-a^2)\sin 2x}{a^2\cos^2x+b^2\sin^2x}\\
&=\frac{-2q\sin 2x}{1+q\cos 2x}.
\end{aligned}
$$
Avec $\rho=\dfrac{b-a}{b+a}$ (donc $|\rho|<1$), on vérifie l'identité $\dfrac{-2\rho}{1+\rho^{2}}=q$. La série géométrique complexe donne, pour $|\rho|<1$,
$$
\begin{aligned}
4\sum_{k=1}^{+\infty}\rho^{k}\sin(2kx)&=\frac{4\rho\sin 2x}{1-2\rho\cos 2x+\rho^{2}}\\
&=\frac{-2q\sin 2x}{1+q\cos 2x}\\
&=\Psi'(x),
\end{aligned}
$$
la série convergeant normalement sur $\mathbb R$ puisque $\sum|\rho|^{k}<+\infty$. Donc
$$\boxed{\Psi'(x)=4\sum_{k=1}^{+\infty}\rho^{k}\sin(2kx)}$$

### Q14
#### Solution
En intégrant terme à terme de $0$ à $x$ (convergence normale) :
$$
\begin{aligned}
\Psi(x)&=\Psi(0)+4\sum_{k=1}^{+\infty}\rho^{k}\int_{0}^{x}\sin(2kt)\,dt\\
&=2\ln a+2\sum_{k=1}^{+\infty}\frac{\rho^{k}}{k}(1-\cos 2kx).
\end{aligned}
$$
Comme $\sum_{k\ge1}\rho^{k}/k=-\ln(1-\rho)$ et $1-\rho=\dfrac{2a}{a+b}$,
$$\boxed{\Psi(x)=2\ln\frac{a+b}{2}-2\sum_{k=1}^{+\infty}\frac{\rho^{k}\cos(2kx)}{k}}$$

### Q15
#### Solution
Soit $S_N$ la somme de Q14 arrêtée à l'indice $N$, terme constant compris.
Comme $\sum_{k\ge1}|\rho|^k/k$ converge, $S_N$ converge uniformément vers $\Psi$ sur $[0,\pi]$.
Les $S_N$ sont donc uniformément bornées, et $S_N^2-\Psi^2=(S_N-\Psi)(S_N+\Psi)$ tend uniformément vers zéro.

Pour $k,j\ge1$, on a $\int_0^\pi\cos(2kx)\,dx=0$. En écrivant $2\cos A\cos B=\cos(A-B)+\cos(A+B)$, on obtient
$$\int_0^\pi\cos(2kx)\cos(2jx)\,dx=\frac{\pi}{2}\delta_{k,j}.$$
En développant le carré de la somme finie, il vient
$$\int_0^\pi S_N(x)^2\,dx=4\pi\ln^2\frac{a+b}{2}+2\pi\sum_{k=1}^N\frac{\rho^{2k}}{k^2}.$$
Par convergence uniforme des carrés, on peut passer à la limite dans l'intégrale. On obtient
$$\boxed{\int_{0}^{\pi}\Psi(x)^{2}\,dx=4\pi\ln^{2}\frac{a+b}{2}+2\pi\,\sigma(\rho^{2})}$$

### Q16
#### Solution
Ici $a_{n}=\frac{1}{n+1}$, $b_{n}=\frac{n}{n+1}$, donc $\rho_{n}=\frac{b_{n}-a_{n}}{b_{n}+a_{n}}=\frac{n-1}{n+1}\to 1$ et $\frac{a_{n}+b_{n}}{2}=\frac12$. Pour $t\in\ ]0,\pi[$, $a_{n}^{2}\cos^{2}t+b_{n}^{2}\sin^{2}t\to\sin^{2}t>0$, donc
$$\Psi_{n}(t)\xrightarrow[n\to\infty]{}2\ln\sin t\qquad(t\in\ ]0,\pi[)$$
En revanche,
$$\Psi_n(\pi)=2\ln a_n=-2\ln(n+1)\longrightarrow-\infty.$$
**L'énoncé est donc faux en $\pi$.** La suite ne converge pas simplement à valeurs réelles sur $]0,\pi]$. Pour la suite, on retient la convergence simple sur $]0,\pi[$ vers $t\mapsto 2\ln(\sin t)$, ce qui suffit pour les intégrales impropres.

Or $f''(0)=\int_{0}^{\pi/2}(\ln\sin t)^{2}dt=D_{2}$ (Q5). Montrons que $\int_{0}^{\pi}\Psi_{n}^{2}dx\to\int_{0}^{\pi}4\ln^{2}\sin t\,dt=8D_{2}$ : pour $0<\delta<\pi/2$, sur $[\delta,\pi-\delta]$, $\Psi_{n}(t)=2\ln\sin t+\ln(b_{n}^{2}+a_{n}^{2}\cot^{2}t)$ converge uniformément vers $2\ln\sin t$.

Au voisinage de $0$ (et de $\pi$ par symétrie $\Psi_{n}(\pi-t)=\Psi_{n}(t)$), pour $t\in\ ]0,\delta]$, comme $b_n\ge1/2$ et $\sin t\ge 2t/\pi$, on a
$$\frac{t^2}{\pi^2}\le a_n^2\cos^2t+b_n^2\sin^2t\le1.$$
Donc $|\Psi_{n}(t)|\le 2\ln(\pi/t)$ et $\int_{0}^{\delta}\Psi_{n}^{2}\le\int_{0}^{\delta}4\ln^{2}(\pi/t)\,dt\to 0$ quand $\delta\to0$, uniformément en $n$. D'où la limite annoncée.

D'autre part, Q15 appliqué à $(a_{n},b_{n})$ donne
$$
\begin{aligned}
\int_0^\pi\Psi_n(x)^2\,dx
&=4\pi(\ln 2)^2+2\pi\sigma(\rho_n^2)\\
&\xrightarrow[n\to+\infty]{}4\pi(\ln 2)^2+2\pi\sigma(1)\\
&=4\pi(\ln 2)^2+\frac{\pi^3}{3},
\end{aligned}
$$
car $\sigma$ est continue en $1$ (Q1), $\rho_{n}\to 1$ et $\sigma(1)=\pi^2/6$ (Q3). En égalant avec $8D_{2}$ :
$$\boxed{f''(0)=D_{2}=\frac{\pi^{3}}{24}+\frac{\pi}{2}(\ln 2)^{2}}$$

## Partie 5 — Convexité logarithmique

### Q17
#### Solution
Pour $x\in I$, l'intégrande $(\sin t)^x$ est strictement positif sur $]0,\pi/2]$, donc $f(x)>0$. Posons
$$
\begin{aligned}
u(t)&=(\sin t)^{x/2},\\
v(t)&=u(t)\ln(\sin t).
\end{aligned}
$$
D'après Q5, sur $]0,\pi/2]$, on a
$$
\begin{aligned}
\int_0^{\pi/2}u^2\,dt&=f(x),\\
\int_0^{\pi/2}uv\,dt&=f'(x),\\
\int_0^{\pi/2}v^2\,dt&=f''(x).
\end{aligned}
$$
En appliquant Cauchy-Schwarz sur $[\varepsilon,\pi/2]$ puis en faisant tendre $\varepsilon$ vers $0$, on obtient
$$f'(x)^{2}\le f(x)f''(x).$$
Ainsi
$$(\ln f)''(x)=\frac{f(x)f''(x)-f'(x)^{2}}{f(x)^{2}}\ge 0,$$
et $\ln\circ f$ est convexe sur $I$ : **$f$ est ln-convexe sur $I$**.

### Q18
#### Solution
D'après (1) appliqué en $t=2x+2k$ (pour $x\ge 0$, $k\in\mathbb N$) :
$$\frac{f(2x+2k+2)}{f(2x+2k)}=\frac{2x+2k+1}{2x+2k+2}.$$
Pour $p\in\mathbb N^*$, le produit télescopique pour $k=0,\dots,p-1$ donne
$$\frac{f(2x+2p)}{f(2x)}=\prod_{k=0}^{p-1}\frac{2x+2k+1}{2x+2k+2}.$$
En passant au logarithme (et comme $f>0$, $\tilde f=\ln f(2\cdot)$ est bien définie sur $\mathbb R_{+}$) :
$$\boxed{\tilde f(x+p)=\tilde f(x)+\sum_{k=0}^{p-1}\ln\frac{2x+2k+1}{2x+2k+2}}$$

### Q19
#### Solution
$\tilde f=\ln\circ f\circ(x\mapsto 2x)$ est convexe sur $\mathbb R_{+}$ (Q17). Pour une fonction convexe $g$ et $u<v<w$, l'inégalité des trois cordes donne $\frac{g(v)-g(u)}{v-u}\le\frac{g(w)-g(v)}{w-v}$ et $\frac{g(v)-g(u)}{v-u}\le\frac{g(w)-g(u)}{w-u}$.
Appliquons ces inégalités aux triplets $(n-1,n,n+x)$ et, si $x<p$, $(n,n+x,n+p)$. Pour $x=p$, l'inégalité de droite est une égalité. Dans tous les cas,
$$\boxed{\tilde f(n)-\tilde f(n-1)\le\frac{\tilde f(n+x)-\tilde f(n)}{x}\le\frac{\tilde f(n+p)-\tilde f(n)}{p}}$$
Pour la limite : d'après Q18, $\tilde f(n)-\tilde f(n-1)=\ln\frac{2n-1}{2n}\to 0$ et, à $p$ fixé, $\tilde f(n+p)-\tilde f(n)=\sum_{k=0}^{p-1}\ln\frac{2n+2k+1}{2n+2k+2}\to 0$ quand $n\to+\infty$. Par encadrement,
$$\boxed{\tilde f(n+x)-\tilde f(n)\xrightarrow[n\to+\infty]{}0}$$

### Q20
#### Solution
Soit $g:I\to\mathbb R$ ln-convexe, vérifiant (1) et $g(0)=\pi/2$.
Alors $g>0$ ; posons $\tilde g(x)=\ln g(2x)$ sur $\mathbb R_{+}$ : $\tilde g$ est convexe.
L'identité de Q18 vaut pour $\tilde g$ (elle ne repose que sur (1)), et $\tilde g(0)=\ln(\pi/2)=\tilde f(0)$, donc
$$\tilde g(n)=\tilde f(n)\qquad\text{pour tout }n\in\mathbb N.$$
Les inégalités de Q19 valent pour $\tilde g$, et l'encadrement (dont les termes extrêmes tendent vers $0$ d'après l'identité de translation) montre que $\tilde g(n+x)-\tilde g(n)\to 0$ pour $x>0$ fixé.
Posons $\varphi=\tilde g-\tilde f$ sur $\mathbb R_{+}$ : l'identité de translation commune donne $\varphi(x+p)=\varphi(x)$ ($\varphi$ est 1-périodique), et
$$
\begin{aligned}
\varphi(x)&=\varphi(n+x)\\
&=\big[\tilde g(n+x)-\tilde g(n)\big]-\big[\tilde f(n+x)-\tilde f(n)\big]\\
&\xrightarrow[n\to+\infty]{}0.
\end{aligned}
$$
Donc $\varphi\equiv 0$, c'est-à-dire $\tilde g=\tilde f$ sur $\mathbb R_{+}$, soit $g=f$ sur $[0,+\infty[$.
Pour $t\in\ ]-1,0[$, (1) donne $g(t)=\frac{t+2}{t+1}g(t+2)=\frac{t+2}{t+1}f(t+2)=f(t)$.
Ainsi $g=f$ sur $I$. Comme $f$ elle-même satisfait les trois conditions (Q4, Q17, $f(0)=\pi/2$) :
**$f$ est la seule application de $I$ dans $\mathbb R$, ln-convexe, vérifiant $(1)$ et telle que $f(0)=\frac{\pi}{2}$.**

### Q21
#### Solution
Soit $T>0$ et soit $g$ une solution ln-convexe sur $]-T,+\infty[$. Comme $g(0)>0$, on peut poser
$$H(s)=\frac{\pi}{2g(0)}\,g(Ts)\qquad(s\in I).$$
Alors $H(0)=\pi/2$ et $\ln H$ est convexe sur $I$, car c'est la somme de $s\mapsto\ln g(Ts)$ et d'une constante.
En prenant $t=Ts$ dans l'équation de $g$ et en divisant par $T$, on obtient après normalisation
$$(s+1)H(s)=(s+2)H(s+2)\qquad(s\in I).$$
Par Q20, $H=f$ sur tout $I$. En revenant à $t=Ts$, on trouve donc
$$\boxed{g(t)=c\,f\!\left(\frac{t}{T}\right)}$$
avec $c=g(0)/f(0)=2g(0)/\pi>0$.
Réciproquement, pour $c>0$, le logarithme de $t\mapsto c\,f(t/T)$ est convexe sur $]-T,+\infty[$ par Q17.
L'équation (1) appliquée en $t/T$, puis multipliée par $cT$, donne l'équation demandée.
**Les solutions sont exactement les $g(t)=c\,f(t/T)$ avec $c>0$.**

### Q22
#### Solution
**Non.** Si $h:\mathbb R\to\mathbb R$ était ln-convexe et vérifiait $(t+T)h(t)=(t+2T)h(t+2T)$ pour tout $t\in\mathbb R$, alors en $t=-T$ :
$$0\cdot h(-T)=T\,h(T)\implies h(T)=0.$$
Or une application ln-convexe est à valeurs dans $\mathbb R_{+}^{*}$ : contradiction.
$$\boxed{\text{Il n'existe pas d'application }h:\mathbb R\to\mathbb R\text{ ln-convexe vérifiant l'équation.}}$$

## Bilan

- **Résultats centraux** : $\sigma(1)=\pi^{2}/6$ ;
  $f:I\to\mathbb R_{+}^{*}$, de classe $C^{\infty}$, strictement décroissante et strictement convexe, vérifie $(x+1)f(x)=(x+2)f(x+2)$ ;
  $f(x)\sim\frac{1}{x+1}$ en $-1^{+}$, $f(x)\sim\sqrt{\pi/(2x)}$ en $+\infty$, $f(n)f(n+1)=\frac{\pi}{2(n+1)}$ ;
  $f(x)=\sum\frac{D_{n}}{n!}x^{n}$ sur $]-1,1[$ avec $D_{n}\sim(-1)^{n}n!$ ;
  $f'(0)=-\frac{\pi}{2}\ln2$, $f'(1)=\ln2-1$, $f''(0)=\frac{\pi^{3}}{24}+\frac{\pi}{2}(\ln2)^{2}$ ;
  $f$ est l'unique fonction ln-convexe sur $I$ vérifiant (1) et normalisée par $f(0)=\pi/2$ ;
  sur $\ ]-T,+\infty[$, les solutions sont les $c\,f(t/T)$, $c>0$ ;
  aucune solution sur $\mathbb R$ entier.
- **Méthodes à retenir** : convergence normale pour la continuité de $\sigma$ et domination locale pour la dérivation sous l'intégrale ;
  intégration par parties répétée (relations de Wallis, équation fonctionnelle) ;
  noyau de Dirichlet + lemme de Riemann-Lebesgue pour $\sigma(1)$ ;
  changement de variable $u=-\ln\sin t$ et comparaison à l'intégrale de $u^{n}e^{-u}$ pour $D_{n}\sim(-1)^{n}n!$ ;
  série de Fourier de $\Psi'$ via la série géométrique complexe ;
  inégalité de Cauchy-Schwarz pour la ln-convexité ;
  inégalité des trois cordes et télescopage pour l'unicité (Q20) ;
  passage à la limite sous l'intégrale contrôlé par des bornes explicites pour $f''(0)$.
- **Pré-requis à revoir** : séries entières et convergence normale, théorème de dérivation sous le signe somme, intégrales généralisées (comparaison), convexité (caractérisation $C^{2}$, inégalité des trois cordes), Cauchy-Schwarz intégral.
- **Questions classiques transposables** : Q1 (continuité d'une série de fonctions), Q3 (Riemann-Lebesgue $C^{1}$ et calcul de $\zeta(2)$), Q4 (équation fonctionnelle par IPP), Q7 (Wallis et équivalent par encadrement), Q11 (changement de variable et équivalent factoriel), Q13–Q14 (série de Fourier d'une dérivée logarithmique), Q16 (limite de suite de fonctions et valeur de $f''(0)$), Q17 (Cauchy-Schwarz et ln-convexité), Q20 (unicité par périodicité de la différence).

# Mines-Ponts MPI — Maths 2 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Deuxième épreuve de mathématiques du concours Mines-Ponts, filière MPI, session 2023 (durée 4 h, calculatrice interdite), intitulée « Fonction de Wallis ». L'énoncé fixe $I = \ ]-1,+\infty[\$ et définit
$$\sigma(x)=\sum_{k=1}^{+\infty}\frac{x^{k}}{k^{2}}, \qquad f(x)=\int_{0}^{\pi/2}(\sin t)^{x}\,dt.$$

Cinq parties, 22 questions :

- **Partie 1 — Calcul de $\sigma(1)$** (Q1–Q3) : domaine et continuité de $\sigma$, identité de Fourier polynomiale sur $[0,\pi]$, noyau de Dirichlet, lemme de Riemann-Lebesgue, et $\sigma(1)=\pi^{2}/6$ ;
- **Partie 2 — Équivalents** (Q4–Q8) : domaine de $f$, équation fonctionnelle $(x+1)f(x)=(x+2)f(x+2)$, régularité $C^{2}$, décroissance, convexité, équivalents en $-1$ et $+\infty$, graphe ;
- **Partie 3 — Développement en série entière** (Q9–Q12) : intégrales $D_{n}=\int_{0}^{\pi/2}(\ln\sin t)^{n}dt$, calcul de $f'(0)$, $f'(1)$, changement de variable $u=-\ln\sin t$, équivalent $D_{n}\sim(-1)^{n}n!$, analyticité de $f$ sur $]-1,1[$ ;
- **Partie 4 — Convergence de suite de fonctions** (Q13–Q16) : fonctions $\Psi(x)=\ln(a^{2}\cos^{2}x+b^{2}\sin^{2}x)$, série de Fourier de $\Psi'$, intégrale de $\Psi^{2}$, suite $\Psi_{n}$ et calcul de $f''(0)$ ;
- **Partie 5 — Convexité logarithmique** (Q17–Q22) : $f$ est ln-convexe, identité de translation pour $\tilde f=\ln\circ f\circ(2\cdot)$, inégalité des trois cordes, unicité de $f$ (Q20), généralisation à un paramètre $T$ (Q21), impossibilité sur $\mathbb R$ entier (Q22).

Notions mobilisées : séries de fonctions et convergence normale, séries entières, théorèmes de dérivation sous le signe somme, intégrales généralisées, intégration par parties, lemme de Riemann-Lebesgue, convexité et inégalité des trois cordes, inégalité de Cauchy-Schwarz.

## Partie 1 — Calcul de σ(1)

### Q1
#### Solution
La série entière $\sigma(x)=\sum x^{k}/k^{2}$ a pour rayon de convergence $R=1$ (règle de d'Alembert : $k^{2}/(k+1)^{2}\to 1$). En $x=1$, $\sum 1/k^{2}$ converge ; en $x=-1$, $\sum (-1)^{k}/k^{2}$ converge absolument. Donc
$$\boxed{D_{\sigma}=[-1,1]}$$
Pour tout $x\in[-1,1]$, $|x^{k}/k^{2}|\le 1/k^{2}$ et $\sum 1/k^{2}<+\infty$ : la série converge **normalement** sur $[-1,1]$. Chaque terme $x\mapsto x^{k}/k^{2}$ étant continu, la somme $\sigma$ est continue sur $[-1,1]$.

### Q2
#### Solution
Pour $n\ge 1$, deux intégrations par parties donnent
$$\int_{0}^{\pi}t\cos(nt)\,dt=\frac{(-1)^{n}-1}{n^{2}}$$
et
$$\int_{0}^{\pi}t^{2}\cos(nt)\,dt=\frac{2\pi(-1)^{n}}{n^{2}}.$$
En posant $\alpha=\frac{1}{2\pi}$ et $\beta=-1$, on obtient, pour tout entier $n\ge 1$ (la valeur $n=0$ est exclue puisque $1/n^{2}$ n'est pas défini) :
$$\int_{0}^{\pi}\Big(\frac{t^{2}}{2\pi}-t\Big)\cos(nt)\,dt=\frac{1}{n^{2}}.$$
$$\boxed{\alpha=\frac{1}{2\pi},\qquad \beta=-1}$$
Pour la somme des cosinus, le noyau de Dirichlet s'écrit, pour $t\in\ ]0,\pi]$,
$$\sum_{k=-n}^{n}e^{ikt}=\frac{\sin\big((n+\tfrac12)t\big)}{\sin(t/2)},$$
d'où, en passant à la partie réelle et en isolant le terme $k=0$,
$$\boxed{\sum_{k=1}^{n}\cos(kt)=\frac{\sin\big((2n+1)t/2\big)}{2\sin(t/2)}-\frac12 \qquad (t\in\ ]0,\pi])}$$

### Q3
#### Solution
Soit $\varphi\in C^{1}([0,\pi])$. Une intégration par parties donne
$$\int_{0}^{\pi}\varphi(t)\sin(xt)\,dt=\Big[-\frac{\varphi(t)\cos(xt)}{x}\Big]_{0}^{\pi}+\frac1x\int_{0}^{\pi}\varphi'(t)\cos(xt)\,dt,$$
et donc
$$\left|\int_{0}^{\pi}\varphi(t)\sin(xt)\,dt\right|\le\frac{|\varphi(0)|+|\varphi(\pi)|+\int_{0}^{\pi}|\varphi'(t)|\,dt}{x}\xrightarrow[x\to+\infty]{}0.$$
C'est le lemme de Riemann-Lebesgue pour les fonctions $C^{1}$ :
$$\boxed{\lim_{x\to+\infty}\int_{0}^{\pi}\varphi(t)\sin(xt)\,dt=0}$$

Appliquons-le au calcul de $\sigma(1)$. Pour $N\ge 1$, d'après Q2,
$$\sum_{n=1}^{N}\frac{1}{n^{2}}=\int_{0}^{\pi}\Big(\frac{t^{2}}{2\pi}-t\Big)\sum_{n=1}^{N}\cos(nt)\,dt.$$
Avec la formule de Q2,
$$\sum_{n=1}^{N}\frac{1}{n^{2}}=\int_{0}^{\pi}\Big(\frac{t^{2}}{2\pi}-t\Big)\frac{\sin((2N+1)t/2)}{2\sin(t/2)}\,dt-\frac12\int_{0}^{\pi}\Big(\frac{t^{2}}{2\pi}-t\Big)dt.$$
Posons $\varphi(t)=\dfrac{t^{2}/(2\pi)-t}{2\sin(t/2)}$ pour $t\in\ ]0,\pi]$, prolongée par $\varphi(0)=-1$ ; le prolongement est $C^{1}$ sur $[0,\pi]$ (quotient de fonctions analytiques dont le dénominateur a un zéro simple en $0$). Le lemme de Riemann-Lebesgue appliqué avec $x=(2N+1)/2\to+\infty$ annule la première intégrale. La seconde vaut
$$-\frac12\left[\frac{t^{3}}{6\pi}-\frac{t^{2}}{2}\right]_{0}^{\pi}=-\frac12\left(\frac{\pi^{2}}{6}-\frac{\pi^{2}}{2}\right)=\frac{\pi^{2}}{6}.$$
En passant à la limite $N\to+\infty$ :
$$\boxed{\sigma(1)=\sum_{k=1}^{+\infty}\frac{1}{k^{2}}=\frac{\pi^{2}}{6}}$$

## Partie 2 — Équivalents

### Q4
#### Solution
Pour $x>-1$, au voisinage de $t=0$, $(\sin t)^{x}\sim t^{x}$ et $\int_{0}t^{x}dt$ converge si et seulement si $x>-1$ ; le reste de $[0,\pi/2]$ ne pose pas de problème. Pour $x\le -1$, comme $\sin t\le t$ et $u\mapsto u^{x}$ est décroissante, $(\sin t)^{x}\ge t^{x}$ au voisinage de $0$, et $\int_{0}t^{x}dt=+\infty$. Donc
$$\boxed{D_{f}=I=\ ]-1,+\infty[}$$
Équation fonctionnelle : pour $x\in I$,
$$f(x+2)=\int_{0}^{\pi/2}\sin^{x}t\,(1-\cos^{2}t)\,dt=f(x)-\int_{0}^{\pi/2}\sin^{x}t\cos^{2}t\,dt.$$
Dans la dernière intégrale, intégration par parties avec $u=\cos t$ et $dv=\sin^{x}t\cos t\,dt$ (soit $v=\sin^{x+1}t/(x+1)$) :
$$\int_{0}^{\pi/2}\sin^{x}t\cos^{2}t\,dt=\Big[\frac{\sin^{x+1}t\cos t}{x+1}\Big]_{0}^{\pi/2}+\frac{1}{x+1}\int_{0}^{\pi/2}\sin^{x+2}t\,dt=\frac{f(x+2)}{x+1}.$$
Ainsi $f(x+2)=f(x)-\dfrac{f(x+2)}{x+1}$, ce qui donne
$$\boxed{(x+1)f(x)=(x+2)f(x+2)\qquad\text{pour tout }x\in I}\tag{1}$$

### Q5
#### Solution
Pour $k\in\mathbb N$, $\dfrac{\partial^{k}}{\partial x^{k}}(\sin t)^{x}=(\ln\sin t)^{k}(\sin t)^{x}$. Sur tout segment $[a,b]\subset I$ (avec $a>-1$), pour $t\in\ ]0,\pi/2]$,
$$|\ln(\sin t)|^{k}(\sin t)^{x}\le C_{k}(\sin t)^{(a-1)/2},$$
car $|\ln u|^{k}u^{(a+1)/2}$ est borné sur $\ ]0,1]$ et $(\sin t)^{x-(a+1)/2}\le(\sin t)^{(a-1)/2}$ puisque $\sin t\le 1$ ; or $(\sin t)^{(a-1)/2}$ est intégrable car $(a-1)/2>-1$. Le théorème de dérivation sous le signe somme donne alors $f\in C^{\infty}(I)$ et
$$f^{(k)}(x)=\int_{0}^{\pi/2}(\ln\sin t)^{k}(\sin t)^{x}\,dt.$$
En particulier $f'(x)=\int_{0}^{\pi/2}\ln(\sin t)(\sin t)^{x}dt<0$ (intégrande $<0$ sur $\ ]0,\pi/2[$), donc $f$ est strictement décroissante ; et $f''(x)=\int_{0}^{\pi/2}(\ln\sin t)^{2}(\sin t)^{x}dt>0$, donc $f$ est strictement convexe. **Conclusion : $f$ est de classe $C^{2}$, décroissante et convexe sur $I$.**

### Q6
#### Solution
Écrivons
$$f(x)=\int_{0}^{\pi/2}t^{x}\,dt+\int_{0}^{\pi/2}\big[(\sin t)^{x}-t^{x}\big]dt=\frac{(\pi/2)^{x+1}}{x+1}+\int_{0}^{\pi/2}\big[(\sin t)^{x}-t^{x}\big]dt.$$
Pour $x\in\ ]-1,0]$ et $t\in\ ]0,\pi/2]$, $(\sin t)^{x}-t^{x}=t^{x}\big[((\sin t)/t)^{x}-1\big]$. La fonction $u\mapsto u^{x}$ est lipschitzienne sur $[2/\pi,1]$, uniformément en $x\in\ ]-1,0]$, et $|\sin t/t-1|=O(t^{2})$, donc $|(\sin t)^{x}-t^{x}|\le C t^{x+2}\le Ct$, intégrable, avec convergence dominée quand $x\to-1^{+}$ vers $t^{-1}[(\sin t)/t-1]$. L'intégrale restante tend donc vers la constante finie $\int_{0}^{\pi/2}\frac{\sin t-t}{t^{2}}dt$. Comme $(\pi/2)^{x+1}\to 1$ quand $x\to-1^{+}$,
$$\boxed{f(x)\sim\frac{1}{x+1}\qquad(x\to-1^{+})}$$

### Q7
#### Solution
Pour $n\ge 0$, la même intégration par parties qu'en Q4 (avec $x=n$) donne la relation de récurrence de Wallis
$$f(n+2)=\frac{n+1}{n+2}f(n).$$
Posons $u_{n}=f(n)f(n+1)$. Alors $u_{n+1}=\frac{n+1}{n+2}u_{n}$ et $u_{0}=f(0)f(1)=\frac{\pi}{2}\times 1=\frac{\pi}{2}$, d'où par télescopage
$$u_{n}=u_{0}\prod_{k=0}^{n-1}\frac{k+1}{k+2}=\frac{\pi}{2}\cdot\frac{1}{n+1},$$
soit
$$\boxed{f(n)f(n+1)=\frac{\pi}{2(n+1)}\qquad(n\in\mathbb N)}$$
Montrons $f(n)\sim\sqrt{\pi/(2n)}$. $f$ est décroissante, donc $f(n)\ge f(n+1)$ ; et (1) en $x=n-1$ donne $nf(n-1)=(n+1)f(n+1)$, donc $f(n)\le f(n-1)=\frac{n+1}{n}f(n+1)$. Ainsi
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

```text
 f(x)
  +∞ ┤\
     │ \   ← asymptote verticale x = −1
 π/2 ┤  ● (0, π/2)
     │   \
  1  ┤    ● (1, 1)
     │     \___● (2, π/4)
     │         ‾‾‾‾‾‾‾‾‾‾‾………  ← asymptote horizontale y = 0
     └────┬──────────────────────────→ x
         −1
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
$$2D_{1}=\int_{0}^{\pi/2}\ln(\sin t\cos t)\,dt=\int_{0}^{\pi/2}\ln\frac{\sin 2t}{2}\,dt.$$
Le changement $u=2t$ et la symétrie $u\mapsto\pi-u$ donnent $\int_{0}^{\pi}\ln\sin u\,du=2D_{1}$, d'où
$$2D_{1}=D_{1}-\frac{\pi}{2}\ln 2.$$
$$\boxed{f'(0)=D_{1}=-\frac{\pi}{2}\ln 2}$$
Pour $f'(1)$, le changement $u=\cos t$ ($\sin t\,dt=-du$) donne
$$f'(1)=\int_{0}^{\pi/2}\sin t\,\ln(\sin t)\,dt=\int_{0}^{1}\ln\sqrt{1-u^{2}}\,du=\frac12\int_{0}^{1}\big[\ln(1-u)+\ln(1+u)\big]du.$$
Or $\int_{0}^{1}\ln(1-u)du=-1$ et $\int_{0}^{1}\ln(1+u)du=2\ln 2-1$, donc
$$\boxed{f'(1)=\ln 2-1}$$

### Q11
#### Solution
Posons $u=-\ln(\sin t)$, c'est-à-dire $\sin t=e^{-u}$ ; alors $dt=-\dfrac{du}{\sqrt{e^{2u}-1}}$ et, quand $t$ décrit $[0,\pi/2]$, $u$ décrit $[+\infty,0]$. Pour $n\ge 1$,
$$D_{n}=\int_{0}^{\pi/2}(\ln\sin t)^{n}\,dt=(-1)^{n}\int_{0}^{+\infty}\frac{u^{n}}{\sqrt{e^{2u}-1}}\,du,$$
$$\boxed{(-1)^{n}D_{n}=I_{n}:=\int_{0}^{+\infty}\frac{u^{n}}{\sqrt{e^{2u}-1}}\,du}\qquad(n\in\mathbb N^{*})$$
Écrivons $I_{n}=\int_{0}^{+\infty}u^{n}e^{-u}(1-e^{-2u})^{-1/2}du$. Sur $[0,\sqrt n]$, l'intégrande est $\le u^{n}/\sqrt{2u}$, donc cette partie vaut au plus $\frac{1}{\sqrt2}\int_{0}^{\sqrt n}u^{n-1/2}du=\frac{(\sqrt n)^{n+1/2}}{\sqrt2\,(n+1/2)}=o(n!)$. Sur $[\sqrt n,+\infty)$, $(1-e^{-2u})^{-1/2}=1+o(1)$ uniformément, donc cette partie vaut $(1+o(1))\int_{\sqrt n}^{+\infty}u^{n}e^{-u}du=(1+o(1))\big(n!-o(n!)\big)=(1+o(1))n!$. Finalement
$$\boxed{D_{n}\sim(-1)^{n}\,n!\qquad(n\to+\infty)}$$

### Q12
#### Solution
Pour $t\in\ ]0,\pi/2]$, $(\sin t)^{x}=e^{x\ln\sin t}=\sum_{n\ge 0}\frac{x^{n}(\ln\sin t)^{n}}{n!}$. Par le théorème de Tonelli,
$$\sum_{n\ge0}\int_{0}^{\pi/2}\frac{|x|^{n}|\ln\sin t|^{n}}{n!}\,dt=\sum_{n\ge0}\frac{|x|^{n}I_{n}}{n!}<+\infty\quad\text{pour }|x|<1,$$
car $I_{n}/n!\to 1$ d'après Q11. On peut donc intervertir somme et intégrale :
$$\boxed{f(x)=\sum_{n=0}^{+\infty}\frac{D_{n}}{n!}\,x^{n}\qquad\text{pour tout }x\in\ ]-1,1[}$$
$f$ est développable en série entière sur $]-1,1[$, de rayon exactement $1$ (car $f(x)\to+\infty$ quand $x\to-1^{+}$).

## Partie 4 — Convergence de suite de fonctions

### Q13
#### Solution
Comme $a^{2}\cos^{2}x+b^{2}\sin^{2}x\ge\min(a^{2},b^{2})>0$, $\Psi$ est de classe $C^{\infty}$ sur $\mathbb R$. Sa dérivée vaut
$$\Psi'(x)=\frac{(b^{2}-a^{2})\sin 2x}{a^{2}\cos^{2}x+b^{2}\sin^{2}x}=\frac{-2q\sin 2x}{1+q\cos 2x},\qquad q=\frac{a^{2}-b^{2}}{a^{2}+b^{2}}.$$
Avec $\rho=\dfrac{b-a}{b+a}$ (donc $|\rho|<1$), on vérifie l'identité $\dfrac{-2\rho}{1+\rho^{2}}=q$. La série géométrique complexe donne, pour $|\rho|<1$,
$$4\sum_{k=1}^{+\infty}\rho^{k}\sin(2kx)=\frac{4\rho\sin 2x}{1-2\rho\cos 2x+\rho^{2}}=\frac{-2q\sin 2x}{1+q\cos 2x}=\Psi'(x),$$
la série convergeant normalement sur $\mathbb R$ puisque $\sum|\rho|^{k}<+\infty$. Donc
$$\boxed{\Psi'(x)=4\sum_{k=1}^{+\infty}\rho^{k}\sin(2kx)\qquad(x\in\mathbb R)}$$

### Q14
#### Solution
En intégrant terme à terme de $0$ à $x$ (convergence normale) :
$$\Psi(x)=\Psi(0)+4\sum_{k=1}^{+\infty}\rho^{k}\int_{0}^{x}\sin(2kt)\,dt=2\ln a+2\sum_{k=1}^{+\infty}\frac{\rho^{k}}{k}(1-\cos 2kx).$$
Comme $\sum_{k\ge1}\rho^{k}/k=-\ln(1-\rho)$ et $1-\rho=\dfrac{2a}{a+b}$,
$$\boxed{\Psi(x)=2\ln\frac{a+b}{2}-2\sum_{k=1}^{+\infty}\frac{\rho^{k}\cos(2kx)}{k}\qquad(x\in\mathbb R)}$$

### Q15
#### Solution
Élevons au carré la formule de Q14 et intégrons sur $[0,\pi]$, en utilisant $\int_{0}^{\pi}\cos(2kx)\,dx=0$ et $\int_{0}^{\pi}\cos(2kx)\cos(2jx)\,dx=\frac{\pi}{2}\delta_{k,j}$ pour $k,j\ge1$ :
$$\int_{0}^{\pi}\Psi(x)^{2}\,dx=\pi\Big(2\ln\frac{a+b}{2}\Big)^{2}+4\sum_{k,j\ge1}\frac{\rho^{k+j}}{kj}\cdot\frac{\pi}{2}\delta_{k,j}.$$
$$\boxed{\int_{0}^{\pi}\Psi(x)^{2}\,dx=4\pi\ln^{2}\frac{a+b}{2}+2\pi\,\sigma(\rho^{2})}$$

### Q16
#### Solution
Ici $a_{n}=\frac{1}{n+1}$, $b_{n}=\frac{n}{n+1}$, donc $\rho_{n}=\frac{b_{n}-a_{n}}{b_{n}+a_{n}}=\frac{n-1}{n+1}\to 1$ et $\frac{a_{n}+b_{n}}{2}=\frac12$. Pour $t\in\ ]0,\pi[$, $a_{n}^{2}\cos^{2}t+b_{n}^{2}\sin^{2}t\to\sin^{2}t>0$, donc
$$\Psi_{n}(t)\xrightarrow[n\to\infty]{}2\ln\sin t\qquad(t\in\ ]0,\pi[)$$
(et en $t=\pi$, $\Psi_{n}(\pi)=2\ln a_{n}\to-\infty=2\ln\sin\pi$). La suite $(\Psi_{n})$ converge donc simplement sur $\ ]0,\pi]$ vers $t\mapsto 2\ln\sin t$.

Or $f''(0)=\int_{0}^{\pi/2}(\ln\sin t)^{2}dt=D_{2}$ (Q5). Montrons que $\int_{0}^{\pi}\Psi_{n}^{2}dx\to\int_{0}^{\pi}4\ln^{2}\sin t\,dt=8D_{2}$ : sur $[\delta,\pi-\delta]$, $\Psi_{n}(t)=2\ln\sin t+\ln(b_{n}^{2}+a_{n}^{2}\cot^{2}t)$ converge uniformément vers $2\ln\sin t$ ; au voisinage de $0$ (et de $\pi$ par symétrie $\Psi_{n}(\pi-t)=\Psi_{n}(t)$), pour $t\in\ ]0,\delta]$, $\frac{t^{2}}{\pi^{2}}\le b_{n}^{2}\sin^{2}t\le a_{n}^{2}\cos^{2}t+b_{n}^{2}\sin^{2}t\le 1$, donc $|\Psi_{n}(t)|\le 2\ln(\pi/t)$ et $\int_{0}^{\delta}\Psi_{n}^{2}\le\int_{0}^{\delta}4\ln^{2}(\pi/t)\,dt\to 0$ quand $\delta\to0$, uniformément en $n$. D'où la limite annoncée.

D'autre part, Q15 appliqué à $(a_{n},b_{n})$ donne
$$\int_{0}^{\pi}\Psi_{n}(x)^{2}\,dx=4\pi\ln^{2}\frac12+2\pi\sigma(\rho_{n}^{2})\xrightarrow[n\to\infty]{}4\pi(\ln 2)^{2}+2\pi\sigma(1)=4\pi(\ln 2)^{2}+\frac{\pi^{3}}{3},$$
car $\sigma$ est continue en $1$ (Q1) et $\rho_{n}\to 1$. En égalant avec $8D_{2}$ :
$$\boxed{f''(0)=D_{2}=\frac{\pi^{3}}{24}+\frac{\pi}{2}(\ln 2)^{2}}$$

## Partie 5 — Convexité logarithmique

### Q17
#### Solution
Pour $x\in I$, l'intégrande $(\sin t)^{x}$ est $>0$ sur $\ ]0,\pi/2]$, donc $f(x)>0$ : $f$ est à valeurs dans $\mathbb R_{+}^{*}$. D'après Q5, $f$ est $C^{2}$ et, avec la mesure positive $d\mu=(\sin t)^{x}dt$ sur $\ ]0,\pi/2]$, $f(x)=\int 1\,d\mu$, $f'(x)=\int L\,d\mu$, $f''(x)=\int L^{2}\,d\mu$ où $L(t)=\ln\sin t$. L'inégalité de Cauchy-Schwarz $(\int L\,d\mu)^{2}\le(\int 1\,d\mu)(\int L^{2}\,d\mu)$ donne
$$f'(x)^{2}\le f(x)f''(x).$$
Ainsi
$$(\ln f)''(x)=\frac{f(x)f''(x)-f'(x)^{2}}{f(x)^{2}}\ge 0,$$
et $\ln\circ f$ est convexe sur $I$ : **$f$ est ln-convexe sur $I$**.

### Q18
#### Solution
D'après (1) appliqué en $t=2x+2k$ (pour $x\ge 0$, $k\in\mathbb N$) :
$$\frac{f(2x+2k+2)}{f(2x+2k)}=\frac{2x+2k+1}{2x+2k+2}.$$
Le produit télescopique pour $k=0,\dots,p-1$ donne
$$\frac{f(2x+2p)}{f(2x)}=\prod_{k=0}^{p-1}\frac{2x+2k+1}{2x+2k+2}.$$
En passant au logarithme (et comme $f>0$, $\tilde f=\ln f(2\cdot)$ est bien défini sur $\mathbb R_{+}$) :
$$\boxed{\tilde f(x+p)=\tilde f(x)+\sum_{k=0}^{p-1}\ln\frac{2x+2k+1}{2x+2k+2}\qquad(p\in\mathbb N,\ x\in\mathbb R_{+})}$$

### Q19
#### Solution
$\tilde f=\ln\circ f\circ(x\mapsto 2x)$ est convexe sur $\mathbb R_{+}$ (Q17). Pour une fonction convexe $g$ et $u<v<w$, l'inégalité des trois cordes donne $\frac{g(v)-g(u)}{v-u}\le\frac{g(w)-g(v)}{w-v}$ et $\frac{g(v)-g(u)}{v-u}\le\frac{g(w)-g(u)}{w-u}$. Avec $u=n-1$, $v=n$, $w=n+x$ puis $u=n$, $v=n+x$, $w=n+p$ (licite car $x\le p$) :
$$\boxed{\tilde f(n)-\tilde f(n-1)\le\frac{\tilde f(n+x)-\tilde f(n)}{x}\le\frac{\tilde f(n+p)-\tilde f(n)}{p}}$$
Pour la limite : d'après Q18, $\tilde f(n)-\tilde f(n-1)=\ln\frac{2n-1}{2n}\to 0$ et, à $p$ fixé, $\tilde f(n+p)-\tilde f(n)=\sum_{k=0}^{p-1}\ln\frac{2n+2k+1}{2n+2k+2}\to 0$ quand $n\to+\infty$. Par encadrement,
$$\boxed{\tilde f(n+x)-\tilde f(n)\xrightarrow[n\to+\infty]{}0}$$

### Q20
#### Solution
Soit $g:I\to\mathbb R$ ln-convexe, vérifiant (1) et $g(0)=\pi/2$. Alors $g>0$ ; posons $\tilde g(x)=\ln g(2x)$ sur $\mathbb R_{+}$ : $\tilde g$ est convexe. L'identité de Q18 vaut pour $\tilde g$ (elle ne repose que sur (1)), et $\tilde g(0)=\ln(\pi/2)=\tilde f(0)$, donc
$$\tilde g(n)=\tilde f(n)\qquad\text{pour tout }n\in\mathbb N.$$
Les inégalités de Q19 valent pour $\tilde g$, et l'encadrement (dont les termes extrêmes tendent vers $0$ d'après l'identité de translation) montre que $\tilde g(n+x)-\tilde g(n)\to 0$ pour $x>0$ fixé. Posons $\varphi=\tilde g-\tilde f$ sur $\mathbb R_{+}$ : l'identité de translation commune donne $\varphi(x+p)=\varphi(x)$ ($\varphi$ est 1-périodique), et
$$\varphi(x)=\varphi(n+x)=\big[\tilde g(n+x)-\tilde g(n)\big]-\big[\tilde f(n+x)-\tilde f(n)\big]+\big[\tilde g(n)-\tilde f(n)\big]\xrightarrow[n\to\infty]{}0.$$
Donc $\varphi\equiv 0$, c'est-à-dire $\tilde g=\tilde f$ sur $\mathbb R_{+}$, soit $g=f$ sur $[0,+\infty[$. Pour $t\in\ ]-1,0[$, (1) donne $g(t)=\frac{t+2}{t+1}g(t+2)=\frac{t+2}{t+1}f(t+2)=f(t)$. Ainsi $g=f$ sur $I$. Comme $f$ elle-même satisfait les trois conditions (Q4, Q17, $f(0)=\pi/2$) :
$$\boxed{f\text{ est la seule application de }I\text{ dans }\mathbb R\text{, ln-convexe, vérifiant }(1)\text{ et telle que }f(0)=\frac{\pi}{2}}$$

### Q21
#### Solution
Soit $T>0$ et $g:\ ]-T,+\infty[\to\mathbb R$ ln-convexe vérifiant $(t+T)g(t)=(t+2T)g(t+2T)$. Par $t=Ts$ et $G(s)=\ln g(Ts)$ sur $\mathbb R_{+}$, $G$ est convexe et
$$G(s+2)-G(s)=\ln\frac{s+1}{s+2}=\ln f(s+2)-\ln f(s).$$
Le même raisonnement qu'en Q20 (inégalité des trois cordes avec $n-2<n<n+x\le n+2p$, termes extrêmes $\ln\frac{n-1}{n}\to0$ et $\frac{G(n+2p)-G(n)}{2p}\to0$, périodicité de $G-\ln f$) montre que $G-\ln f$ est constante, égale à $G(0)-\ln f(0)=\ln\frac{g(0)}{f(0)}$. Donc $g(Ts)=\frac{g(0)}{f(0)}f(s)$, c'est-à-dire
$$\boxed{g(t)=c\,f\!\left(\frac{t}{T}\right),\qquad c=\frac{g(0)}{f(0)}=\frac{2g(0)}{\pi}\in\mathbb R_{+}^{*}}$$
Réciproquement, pour tout $c>0$, $t\mapsto c\,f(t/T)$ est à valeurs dans $\mathbb R_{+}^{*}$, ln-convexe sur $\ ]-T,+\infty[$ (composée de $\ln f$, convexe, avec l'affine $t\mapsto t/T$), et vérifie l'équation grâce à (1). **Les solutions sont exactement les $g(t)=c\,f(t/T)$ avec $c>0$.**

### Q22
#### Solution
**Non.** Si $h:\mathbb R\to\mathbb R$ était ln-convexe et vérifiait $(t+T)h(t)=(t+2T)h(t+2T)$ pour tout $t\in\mathbb R$, alors en $t=-T$ :
$$0\cdot h(-T)=T\,h(T)\implies h(T)=0.$$
Or une application ln-convexe est à valeurs dans $\mathbb R_{+}^{*}$ : contradiction.
$$\boxed{\text{Il n'existe pas d'application }h:\mathbb R\to\mathbb R\text{ ln-convexe vérifiant l'équation.}}$$

## Bilan

- **Résultats centraux** : $\sigma(1)=\pi^{2}/6$ ; $f:I\to\mathbb R_{+}^{*}$, de classe $C^{\infty}$, strictement décroissante et strictement convexe, vérifie $(x+1)f(x)=(x+2)f(x+2)$ ; $f(x)\sim\frac{1}{x+1}$ en $-1^{+}$, $f(x)\sim\sqrt{\pi/(2x)}$ en $+\infty$, $f(n)f(n+1)=\frac{\pi}{2(n+1)}$ ; $f(x)=\sum\frac{D_{n}}{n!}x^{n}$ sur $]-1,1[$ avec $D_{n}\sim(-1)^{n}n!$ ; $f'(0)=-\frac{\pi}{2}\ln2$, $f'(1)=\ln2-1$, $f''(0)=\frac{\pi^{3}}{24}+\frac{\pi}{2}(\ln2)^{2}$ ; $f$ est l'unique fonction ln-convexe sur $I$ vérifiant (1) et normalisée par $f(0)=\pi/2$ ; sur $\ ]-T,+\infty[$, les solutions sont les $c\,f(t/T)$, $c>0$ ; aucune solution sur $\mathbb R$ entier.
- **Méthodes à retenir** : convergence normale pour la continuité de $\sigma$ et la dérivabilité sous l'intégrale ; intégration par parties répétée (relations de Wallis, équation fonctionnelle) ; noyau de Dirichlet + lemme de Riemann-Lebesgue pour $\sigma(1)$ ; changement de variable $u=-\ln\sin t$ et concentration de $u^{n}e^{-u}$ en $u=n$ pour $D_{n}\sim(-1)^{n}n!$ ; série de Fourier de $\Psi'$ via la série géométrique complexe ; inégalité de Cauchy-Schwarz pour la ln-convexité ; inégalité des trois cordes et télescopage pour l'unicité (Q20) ; passage à la limite sous l'intégrale contrôlé par des bornes explicites pour $f''(0)$.
- **Pré-requis à revoir** : séries entières et convergence normale, théorème de dérivation sous le signe somme, intégrales généralisées (comparaison), lemme de Riemann-Lebesgue, convexité (caractérisation $C^{2}$, inégalité des trois cordes), Cauchy-Schwarz intégral.
- **Questions classiques transposables** : Q1 (continuité d'une série de fonctions), Q3 (Riemann-Lebesgue $C^{1}$ et calcul de $\zeta(2)$), Q4 (équation fonctionnelle par IBP), Q7 (Wallis et équivalent par encadrement), Q11 (changement de variable et équivalent factoriel), Q13–Q14 (série de Fourier d'une dérivée logarithmique), Q16 (limite de suite de fonctions et valeur de $f''(0)$), Q17 (Cauchy-Schwarz et ln-convexité), Q20 (unicité par périodicité de la différence).

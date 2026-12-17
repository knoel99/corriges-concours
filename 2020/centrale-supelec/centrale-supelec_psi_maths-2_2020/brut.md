# Centrale-Supélec PSI — Maths 2 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve dure 4 heures, calculatrice autorisée. Les 39 questions portent sur les deux branches réciproques réelles de $f:t\mapsto te^t$. La partie I construit ces branches. Les trois parties suivantes les utilisent indépendamment : seuils en probabilités, développement en série entière de la branche $W$, puis approximation uniforme de $W$ par itération. On note $c=-e^{-1}$.

## Partie I — Fonctions de Lambert

### Q1
#### Solution

La fonction $f$ est continue sur $\mathbb R$ et sa dérivée est $f'(t)=(1+t)e^t$. Elle est donc strictement croissante sur $[-1,+\infty[$, car sa dérivée est strictement positive à l'intérieur de cet intervalle. De plus, $f(-1)=c$ et $f(t)\to+\infty$ quand $t\to+\infty$. Le théorème de la bijection donne **une bijection de $[-1,+\infty[$ sur $[c,+\infty[$**.

### Q2
#### Solution

La réciproque d'une fonction continue strictement monotone sur un intervalle est continue sur l'intervalle image. Ainsi **$W$ est continue sur $[c,+\infty[$**. Sur $]-1,+\infty[$, la fonction $f$ est de classe $\mathcal C^\infty$ et sa dérivée ne s'annule pas. Le théorème de dérivation des fonctions réciproques donne donc **$W$ de classe $\mathcal C^\infty$ sur $]c,+\infty[$**, avec

$$W'(x)=\frac{e^{-W(x)}}{1+W(x)}.$$

### Q3
#### Solution

Puisque $f(0)=0$, son inverse prend en $0$ la valeur $0$. Comme $f'(0)=1$, la formule de Q2 donne

$$\boxed{W(0)=0,\qquad W'(0)=1}$$

### Q4
#### Solution

Le développement à l'ordre un en $0$ donne $W(x)=x+o(x)$. À l'infini, $t=W(x)$ tend vers $+\infty$. Pour $x>0$, l'identité $x=te^t$ donne $\ln x=t+\ln t$. Or $\ln t=o(t)$. Ainsi,

$$\boxed{W(x)\sim x\quad(x\to0)}$$

$$\boxed{W(x)\sim\ln x\quad(x\to+\infty)}$$

### Q5
#### Solution

La courbe de $f$ vient de l'asymptote $y=0$ par dessous à gauche, descend jusqu'à $A=(-1,c)$, puis monte en passant par $O=(0,0)$ et $(1,e)$. La courbe de $W$ est la symétrique, par rapport à $y=x$, de la **seule branche issue de $A$ vers la droite**. Elle part de $B=(c,-1)$, passe par $O$ puis par $(e,1)$.

Croquis qualitatif dans un même repère : `f` désigne la courbe de $f$, `w` celle de $W$.

```text
                              y
                              ↑       f
                              │      f
                              │     f                          w
                              │    f                 w
                              │   f         w
                              │  f   w
                              │ fw
──────────────────────────────O─────────────────────────────────→ x
…ffff                     ff w│
     ffff              fff  w │
         ffff       fff    w  │
             fffAfff       w  │
                          w   │
                          w   │
                          B   │
```

En $O$, les deux dérivées valent $1$ : **la tangente commune est $y=x$**. La tangente horizontale à la courbe de $f$ en $A$, où $f'(-1)=0$, donne par symétrie **la demi-tangente verticale $x=-e^{-1}$** à la courbe de $W$ en $B$.

### Q6
#### Solution

Sur $]0,1]$, l'intégrande est continue, positive et équivalente en $0$ à $x^{\alpha+1}$. Le critère de Riemann en $0$ est $\alpha+1>-1$. Ainsi,

$$\boxed{x^\alpha W(x)\text{ est intégrable sur } ]0,1]\ \Longleftrightarrow\ \alpha>-2}$$

### Q7
#### Solution

À l'infini, l'intégrande positive est équivalente à $x^\alpha\ln x$. Par le changement de variable $t=\ln x$, l'intégrale de comparaison sur $[1,+\infty[$ devient celle de $t e^{(\alpha+1)t}$ sur $[0,+\infty[$. Elle converge exactement lorsque $\alpha+1<0$. Ainsi,

$$\boxed{x^\alpha W(x)\text{ est intégrable sur }[1,+\infty[\ \Longleftrightarrow\ \alpha<-1}$$

### Q8
#### Solution

Sur $]-\infty,-1[$, on a $f'<0$. De plus, $f(t)\to0$ par valeurs négatives quand $t\to-\infty$, et $f(-1)=c$. Par continuité et stricte décroissance, **$f$ réalise une bijection de $]-\infty,-1]$ sur $[c,0[$**.

### Q9
#### Solution

Par Q1 et Q8, les solutions de $f(x)=m$ sont les suivantes.

| Niveau | Nombre | Solutions |
|---|---:|---|
| $m<c$ | 0 | Aucune |
| $m=c$ | 1 | $-1$, valeur commune de $V(c)$ et $W(c)$ |
| $c<m<0$ | 2 | $V(m)<-1$ et $W(m)>-1$ |
| $m=0$ | 1 | $W(0)=0$ |
| $m>0$ | 1 | $W(m)$ |

La valeur $0$ n'est pas atteinte sur la branche décroissante.

### Q10
#### Solution

On retient les abscisses pour lesquelles la courbe de Q5 est sur ou sous l'horizontale $y=m$. Entre les deux intersections à un niveau strictement compris entre $c$ et $0$, la courbe est sous l'horizontale. Dès que $m\ge0$, toute la branche décroissante convient.

| Niveau | Projection graphique de la partie retenue | Ensemble solution |
|---|---|---|
| $m<c$ | Aucun point | $\varnothing$ |
| $m=c$ | `●` au minimum | $\{-1\}$ |
| $c<m<0$ | `●━━━━●` entre les intersections | $[V(m),W(m)]$ |
| $m=0$ | `←━━━━●` jusqu'à l'origine | $]-\infty,0]$ |
| $m>0$ | `←━━━━●` jusqu'à l'intersection de droite | $]-\infty,W(m)]$ |

### Q11
#### Solution

Posons $t=-ax$. En multipliant $e^{ax}=-bx$ par $e^{-ax}$, puis en utilisant $b\ne0$, on obtient l'équivalence

$$e^{ax}+bx=0\ \Longleftrightarrow\ te^t=\frac ab.$$

Comme $a\ne0$, le changement d'inconnue est bijectif. En posant $m=a/b$, non nul, Q9 donne :

| Condition | Nombre | Solutions en $x$ |
|---|---:|---|
| $m<c$ | 0 | Aucune |
| $m=c$ | 1 | $1/a$ |
| $c<m<0$ | 2 | $-V(m)/a$ et $-W(m)/a$ |
| $m>0$ | 1 | $-W(m)/a$ |

## Partie II — Probabilités

### II.A — Première situation

### Q12
#### Solution

Pour une journée comptant $n$ billets, le nombre de gains suit, par indépendance des tirages, la loi binomiale de paramètres $n$ et $p$. Par les probabilités totales, pour tout $k\in\mathbb N$,

$$\begin{aligned}
\mathbb P(X=k)
&=\sum_{n=k}^{\infty}e^{-\lambda}\frac{\lambda^n}{n!}\binom nk p^k(1-p)^{n-k}\\
&=e^{-\lambda}\frac{(\lambda p)^k}{k!}
  \sum_{j=0}^{\infty}\frac{(\lambda(1-p))^j}{j!}\\
&=e^{-\lambda p}\frac{(\lambda p)^k}{k!}.
\end{aligned}$$

Ainsi **$X$ suit la loi de Poisson de paramètre $\lambda p$**. Son espérance et sa variance valent toutes deux $\lambda p$.

### Q13
#### Solution

Puisque $X\ge0$, l'inégalité de Markov au seuil $2$ donne

$$\mathbb P(X\ge2)\le\frac{\mathbb E(X)}{2}=\frac{\lambda p}{2}.$$

**La condition $p\le 2(1-\alpha)/\lambda$ suffit** donc pour avoir $\mathbb P(X\ge2)\le1-\alpha$.

### Q14
#### Solution

Par complémentation, (II.1) signifie que $\mathbb P(X\le1)\ge\alpha$. Or la loi de Q12 donne

$$\mathbb P(X\le1)=(1+\lambda p)e^{-\lambda p}.$$

Pour $x=-(1+\lambda p)$, cette expression vaut $-e\,xe^x$. La division par $-e$ renverse l'inégalité, d'où

$$\boxed{\text{(II.1)}\ \Longleftrightarrow\ xe^x\le-\alpha e^{-1}}$$

### Q15
#### Solution

Posons $m=-\alpha e^{-1}\in]c,0[$. Comme $x=-1-\lambda p<-1<W(m)$, la condition de Q10 se réduit à $V(m)\le x$. Notons $T=-1-V(m)$, strictement positif puisque $V(m)<-1$. La condition exacte est $p\le T/\lambda$.

- Si $\lambda>T$, **le plus grand $p$ est $T/\lambda$**, qui appartient à $]0,1[$.
- Si $0<\lambda\le T$, **tous les $p\in]0,1[$ conviennent et il n'y a pas de plus grand élément** : la borne supérieure $1$ est exclue.

### II.B — Deuxième situation

### Q16
#### Solution

Le nombre d'inversions est la somme de $r$ indicatrices indépendantes de paramètre $1-p$. Ainsi **$X$ suit la loi binomiale $\mathcal B(r,1-p)$** :

$$\mathbb P(X=k)=\binom rk(1-p)^k p^{r-k}\qquad(0\le k\le r).$$

L'espérance est $r(1-p)$ et la variance est $rp(1-p)$.

### Q17
#### Solution

L'inégalité de Markov s'applique à $X\ge0$ et donne $\mathbb P(X\ge2)\le r(1-p)/2$. Ainsi **$r\le 2(1-\alpha)/(1-p)$ entraîne (II.2)**.

### Q18
#### Solution

La probabilité d'au plus une erreur est

$$\mathbb P(X\le1)=p^r\left(1+\frac{r(1-p)}p\right).$$

Le nombre $a=p\ln(p)/(p-1)$ est positif et $(1-p)/p=-\ln(p)/a$. Avec $x=r\ln(p)-a$, la parenthèse vaut $-x/a$ et $p^r=e^{x+a}$. Ainsi $\mathbb P(X\le1)=-(e^a/a)xe^x$. Comme (II.2) équivaut à $\mathbb P(X\le1)\ge\alpha$, on obtient

$$\boxed{\text{(II.2)}\ \Longleftrightarrow\ xe^x\le-\alpha a e^{-a}}$$

### Q19
#### Solution

Posons $m=-\alpha a e^{-a}$. Comme $0<a e^{-a}\le e^{-1}$ et $0<\alpha<1$, on a $c<m<0$. De plus, $f(-a)=-a e^{-a}<m$, donc $V(m)<-a<W(m)$ par Q10 et Q9.

Pour $r\ge0$, $x=r\ln p-a\le-a$ ; la borne supérieure $W(m)$ est donc toujours respectée. Il reste la condition $V(m)\le r\ln p-a$. Comme $\ln p<0$, le membre de droite tend vers $-\infty$ : seuls un nombre fini d'entiers conviennent. L'entier $1$ convient puisqu'un bloc d'un bit ne peut subir deux erreurs. **Un plus grand entier admissible existe pour tous les $p,\alpha\in]0,1[$.**

### Q20
#### Solution

La condition de Q19 s'écrit $r\le(a+V(m))/\ln p$, le sens changeant à la division par $\ln p<0$. La borne est incluse. Ainsi,

$$\boxed{r_{\max}=\left\lfloor\frac{a+V(-\alpha a e^{-a})}{\ln p}\right\rfloor}$$

## Partie III — Développement en série entière

### III.A — Le théorème binomial d'Abel

### Q21
#### Solution

Pour $0\le k\le n$, le polynôme $A_k$ est de degré $k$ et de coefficient dominant $1/k!$. Les degrés distincts assurent la liberté de la famille. Son cardinal étant la dimension $n+1$ de $\mathbb C_n[X]$, **c'est une base de $\mathbb C_n[X]$**.

### Q22
#### Solution

Pour $k=1$, on a $A_1'=1=A_0(X-a)$. Pour $k\ge2$, la dérivation du produit donne

$$\begin{aligned}
k!A_k'(X)
&=(X-ka)^{k-2}\big((X-ka)+(k-1)X\big)\\
&=k(X-a)(X-ka)^{k-2}.
\end{aligned}$$

En divisant par $k!$, on reconnaît

$$\boxed{A_k'(X)=A_{k-1}(X-a)}$$

### Q23
#### Solution

Par itération de Q22, pour $0\le j\le k$, on obtient $A_k^{(j)}(X)=A_{k-j}(X-ja)$. En $ja$, la valeur est donc $A_{k-j}(0)$, nulle pour $k-j>0$ et égale à $1$ pour $k=j$. Pour $j>k$, la dérivée est nulle par le degré. Ainsi,

$$A_k^{(j)}(ja)=\begin{cases}
0 & \text{si } j<k,\\
1 & \text{si } j=k,\\
0 & \text{si } j>k.
\end{cases}$$

### Q24
#### Solution

En dérivant $j$ fois la décomposition de $P$ et en évaluant en $ja$, il ne reste que le terme d'indice $j$, par Q23. Ainsi,

$$\boxed{\alpha_j=P^{(j)}(ja)}$$

### Q25
#### Solution

Appliquons Q24 à $P(X)=(X+y)^n$. Son coefficient d'indice $k$ dans la base vaut

$$P^{(k)}(ka)=\frac{n!}{(n-k)!}(y+ka)^{n-k}.$$

Le terme constant de la décomposition est $y^n A_0$. En évaluant la décomposition en $x$ et en incorporant le $1/k!$ de $A_k$, on obtient

$$\boxed{(x+y)^n=y^n+\sum_{k=1}^n\binom nk x(x-ka)^{k-1}(y+ka)^{n-k}}$$

### Q26
#### Solution

Dérivons l'identité de Q25 en $x$ et évaluons en $0$. La dérivée de $x(x-ka)^{k-1}$ en $0$ vaut $(-ka)^{k-1}$. Pour $n\ge1$, il vient

$$\boxed{ny^{n-1}=\sum_{k=1}^n\binom nk(-ka)^{k-1}(y+ka)^{n-k}}$$

Les puissances d'exposant nul sont les monômes constants $1$. Pour $n=0$, la dérivation donne simplement $0=0$.

### III.B — Développement en série entière de la fonction $W$

### Q27
#### Solution

Pour $a_n=(-n)^{n-1}/n!$, le quotient des valeurs absolues est

$$\left|\frac{a_{n+1}}{a_n}\right|=\left(1+\frac1n\right)^{n-1}\underset{n\to\infty}{\longrightarrow}e.$$

Le critère du quotient donne **$R=e^{-1}$**.

### Q28
#### Solution

La somme d'une série entière est de classe $\mathcal C^\infty$ sur l'intervalle ouvert de convergence. Son coefficient d'indice $n$ est $S^{(n)}(0)/n!$. D'où

$$\boxed{S(0)=0,\qquad S^{(n)}(0)=(-n)^{n-1}\quad(n\ge1)}$$

### Q29
#### Solution

Par la formule de Stirling,

$$|a_n|R^n=\frac{n^{n-1}e^{-n}}{n!}\sim\frac{1}{\sqrt{2\pi}\,n^{3/2}}.$$

La série de ces majorants converge et $|a_nx^n|\le |a_n|R^n$ pour $|x|\le R$. La série converge donc normalement sur $[-R,R]$. Ses termes étant continus, **$S$ est définie et continue sur $[-R,R]$**.

### Q30
#### Solution

Sur $]-R,R[$, dérivation terme à terme et produit de Cauchy sont licites. Pour $n\ge1$, le coefficient $c_n$ de $x^n$ dans $xSS'$ vérifie

$$\begin{aligned}
c_n&=\sum_{k=1}^{n-1}a_k(n-k)a_{n-k},\\
n!c_n&=-\sum_{k=1}^{n-1}\binom nk(-k)^{k-1}(k-n)^{n-k}.
\end{aligned}$$

Appliquons Q26 avec $a=1$ et $y=-n$. La somme poussée jusqu'à $k=n$, sans son signe moins, vaut $n(-n)^{n-1}$. Son dernier terme vaut $(-n)^{n-1}$. Ainsi $c_n=-(n-1)a_n$, y compris pour $n=1$ où la somme est vide.

Le coefficient de $x^n$ dans $xS'+xSS'$ vaut donc $na_n+c_n=a_n$, et le terme constant est nul de part et d'autre. Par conséquent,

$$\boxed{x(1+S(x))S'(x)=S(x)\qquad(|x|<R)}$$

### Q31
#### Solution

Par dérivation, $h'=(1+S)e^S S'$. En multipliant Q30 par $e^S$, on obtient $xh'=Se^S$. Ainsi **$xh'-h=0$ sur $]-R,R[$**.

### Q32
#### Solution

Sur chacun des intervalles $]0,R[$ et $]-R,0[$, l'équation équivaut à $(y/x)'=0$. Les solutions sont donc **$y(x)=C_+x$ à droite et $y(x)=C_-x$ à gauche**, avec une constante réelle arbitraire sur chaque intervalle.

Sur $]-R,R[$, l'équation en $0$ impose $y(0)=0$. Les taux d'accroissement en $0$ valent alors $C_+$ à droite et $C_-$ à gauche ; la dérivabilité impose leur égalité. Réciproquement, toute fonction $x\mapsto Cx$ convient. Les solutions globales sont donc

$$\boxed{y(x)=Cx,\qquad C\in\mathbb R}$$

### Q33
#### Solution

D'après Q31 et Q32, $h(x)=h'(0)x$. Or $S(0)=0$ et $S'(0)=1$, donc $h'(0)=1$. Ainsi $f(S(x))=x$.

La fonction $S$ est continue et $S(0)>-1$. Si elle prenait une valeur inférieure ou égale à $-1$ sur $]-R,R[$, elle atteindrait $-1$ en un point $u$ de cet intervalle. On aurait alors $u=f(-1)=-R$, contradiction. Ainsi $S(x)>-1$ et l'unicité de l'antécédent sur cette branche donne

$$\boxed{S(x)=W(x)\qquad(-R<x<R)}$$

### Q34
#### Solution

**Oui.** Les deux fonctions sont continues sur $[-R,R]$ par Q2 et Q29. L'égalité s'étend donc aux bornes, en particulier $S(-R)=-1$. Finalement,

$$\boxed{W(x)=\sum_{n=1}^{\infty}\frac{(-n)^{n-1}}{n!}x^n\qquad(|x|\le e^{-1})}$$

## Partie IV — Approximation de $W$

### Q35
#### Solution

Pour $t=W(x)$, la relation $te^t=x$ donne $xe^{-t}=t$. Par substitution dans $\phi_x(t)=x\exp(-xe^{-t})$, il vient $\phi_x(t)=xe^{-t}$, donc

$$\boxed{\phi_x(W(x))=W(x)\qquad(x\ge0)}$$

### Q36
#### Solution

La fonction $\phi_x$ est de classe $\mathcal C^\infty$, donc $\mathcal C^2$, par composition. Posons $u=xe^{-t}\ge0$. Par dérivation, $\phi_x'(t)=xu e^{-u}$. Or $u\mapsto u e^{-u}$ atteint son maximum sur $\mathbb R_+$ en $1$, car sa dérivée vaut $(1-u)e^{-u}$. D'où

$$\boxed{0\le\phi_x'(t)\le x/e\qquad(t\in\mathbb R)}$$

### Q37
#### Solution

En appliquant l'inégalité des accroissements finis entre $w_n(x)$ et le point fixe $W(x)$, on obtient

$$|w_{n+1}(x)-W(x)|\le\frac xe\,|w_n(x)-W(x)|.$$

Comme $w_0(x)=1$, la récurrence donne, pour $n\in\mathbb N$ et $0\le x\le e$,

$$\boxed{|w_n(x)-W(x)|\le (x/e)^n|1-W(x)|}$$

Le facteur de puissance vaut $1$ au rang $0$.

### Q38
#### Solution

Par croissance de $W$, puisque $W(0)=0$ et $W(e)=1$, on a $0\le W\le1$ sur $[0,e]$. Pour $0<a<e$, Q37 donne

$$\sup_{0\le x\le a}|w_n(x)-W(x)|\le (a/e)^n.$$

Ce majorant tend vers $0$ : **la convergence est uniforme sur $[0,a]$**.

### Q39
#### Solution

Pour $0\le x\le e$, l'identité $W(x)=xe^{-W(x)}$ et la borne $W(x)\le1$ donnent $W(x)\ge x/e$. En posant $u=x/e$, Q37 majore donc l'erreur par $u^n(1-u)$. Pour $0\le u\le1$,

$$\begin{aligned}
(n+1)u^n(1-u)&\le(1-u)\sum_{k=0}^n u^k\\
&=1-u^{n+1}\\
&\le1.
\end{aligned}$$

Par conséquent,

$$\boxed{\sup_{0\le x\le e}|w_n(x)-W(x)|\le\frac1{n+1}}$$

**La convergence est uniforme sur $[0,e]$.**

## Bilan

Le minimum $-e^{-1}$ de $t e^t$ sépare les deux branches et détermine les cas d'inversion. Les deux seuils probabilistes exacts font intervenir la branche $V$. Pour la branche $W$, la base polynomiale d'Abel conduit à la série entière de rayon $e^{-1}$, convergente aux deux bornes. L'itération de la dernière partie fournit, sur un autre intervalle, une approximation uniforme jusqu'à $x=e$ inclus.

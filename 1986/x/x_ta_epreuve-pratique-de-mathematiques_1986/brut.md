# X TA — Épreuve pratique de mathématiques 1986 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/011072148a8fd5af680a59ec098021844db422aa#diff-0836c994b5f8f67c692a5991fdecb27b2dcb4df3cbfcfe500786b8f1b888a37e) |

## Présentation du sujet

Cette épreuve de deux heures étudie la fonction $f$ définie par $f(x)=1/x-1/\sin x$ pour $x\notin\pi\mathbb Z$, et prolongée par $f(0)=0$. Les cinq questions portent sur son développement limité, deux intégrales, le tracé de l'arc central et celui de l'arc suivant.

### Q1

#### Solution

**a)** Le développement du sinus donne

$$\frac{\sin x}{x}=1-\frac{x^2}{6}+\frac{x^4}{120}+O(x^6).$$

On inverse au voisinage de zéro, puis on soustrait les inverses dans la définition de $f$.

$$\frac{x}{\sin x}=1+\frac{x^2}{6}+\frac{7x^4}{360}+O(x^6).$$

Comme $f(x)=\frac1x\left(1-\frac{x}{\sin x}\right)$, la division par $x$ fait passer le reste de $O(x^6)$ à $O(x^5)$ :

$$f(x)=-\frac{x}{6}-\frac{7x^3}{360}+O(x^5).$$

Le reste est $o(x^4)$. Les coefficients cherchés sont

$$\boxed{A=0}$$

$$\boxed{B=-\frac16}$$

$$\boxed{C=0}$$

$$\boxed{D=-\frac7{360}}$$

**b)** Posons $t=\pi/2$. Les intégrales demandées sont

$$I=\int_0^t f(x)\,dx.$$

$$J=\int_0^t P(x)\,dx.$$

Sur $]0,t]$, une primitive de $f$ est

$$F(x)=\ln\!\left(\frac{x}{\tan(x/2)}\right).$$

En effet, la dérivée de $\ln\tan(x/2)$ vaut $1/\sin x$. Comme $\tan(x/2)\sim x/2$, la limite de $F$ en zéro vaut $\ln 2$. Par continuité de $f$ en zéro et en utilisant $\tan(t/2)=1$, on obtient

$$I=\ln\!\left(\frac{\pi}{4}\right).$$

En intégrant le polynôme $P$ terme à terme, on trouve

$$J=-\frac{\pi^2}{48}-\frac{7\pi^4}{23040}.$$

Les modules valent environ $0{,}2415644753$ et $0{,}2352115343$, respectivement. Leurs valeurs approchées par défaut à $10^{-4}$ sont

$$\boxed{|I|_{\text{défaut}}=0{,}2415}$$

$$\boxed{|J|_{\text{défaut}}=0{,}2352}$$

### Q2

#### Solution

Pour $x\notin\pi\mathbb Z$, on obtient

$$\boxed{f'(x)=\frac{\cos x}{\sin^2 x}-\frac1{x^2}}$$

Lorsque $\cos x>0$, le numérateur sur le dénominateur commun $x^2\sin^2 x$ est une différence de carrés. Avec les fonctions de l'énoncé,

$$\phi(x)=x-\frac{\sin x}{\sqrt{\cos x}},$$

$$\psi(x)=x+\frac{\sin x}{\sqrt{\cos x}},$$

Comme $\sin^2 x=\cos x\left(\frac{\sin x}{\sqrt{\cos x}}\right)^2$, le numérateur $x^2\cos x-\sin^2 x$ vaut $\cos x\left(x^2-\left(\frac{\sin x}{\sqrt{\cos x}}\right)^2\right)=\cos x\,\phi(x)\psi(x)$, d'où

$$f'(x)=\frac{\cos x}{x^2\sin^2 x}\,\phi(x)\psi(x).$$

Le facteur devant $\phi(x)\psi(x)$ est strictement positif. Pour $\cos x\leq 0$, la formule de $f'$ donne directement $f'(x)<0$.

Sur $]-\pi/2,\pi/2[$, posons $r=\sqrt{\cos x}$. La dérivée de $\sin x/\sqrt{\cos x}$ vaut $(1+r^4)/(2r^3)$. Ainsi

$$\phi'(x)=\frac{(r-1)(1+r+r^2-r^3)}{2r^3}.$$

Pour $0<r<1$, le second facteur du numérateur est strictement positif, puisque $r^2-r^3\geq 0$. Avec $\phi(0)=0$, il vient $\phi(x)<0$ sur $]0,\pi/2[$, tandis que $\psi(x)>0$ sur ce même intervalle. La fonction $f$ est impaire, donc $f'$ est paire là où elle existe. Le développement de Q1 donne $f'(0)=-1/6$. Ainsi **$f$ est strictement décroissante sur $]-\pi,\pi[$**.

La tangente en l'origine a pour équation

$$y=-\frac{x}{6}.$$

Les deux asymptotes verticales de l'arc sont $x=-\pi$ et $x=\pi$. La limite à droite de $-\pi$ vaut $+\infty$, et celle à gauche de $\pi$ vaut $-\infty$. La Q3 établit la convexité stricte à gauche de l'origine et la concavité stricte à droite.

| $x$ | $0$ | $\pi/6$ | $\pi/3$ | $\pi/2$ | $2\pi/3$ | $5\pi/6$ | $11\pi/12$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $f(x)$ approché | $0$ | $-0{,}090$ | $-0{,}200$ | $-0{,}363$ | $-0{,}677$ | $-1{,}618$ | $-3{,}516$ |

Placer les points à raison de deux centimètres par unité sur chaque axe et compléter par symétrie centrale. Les pointillés verticaux repèrent $-\pi$ et $\pi$ dans le schéma.

```text
  4  ┆●             │              ┆
     ┆●             │              ┆
     ┆●             │              ┆
     ┆●●            │              ┆
     ┆ ●            │              ┆
     ┆ ●●           │              ┆
     ┆  ●           │              ┆
     ┆  ●●●         │              ┆
     ┆    ●●●●●●    │              ┆
  0  ┆─────────●●●●●●●●●●●─────────┆
     ┆              │    ●●●●●●    ┆
     ┆              │         ●●●  ┆
     ┆              │           ●  ┆
     ┆              │           ●● ┆
     ┆              │            ● ┆
     ┆              │            ●●┆
     ┆              │             ●┆
     ┆              │             ●┆
 -4  ┆              │             ●┆
```

### Q3

#### Solution

**a)** Sur $]0,\pi[$, la dérivée seconde vaut

$$\boxed{f''(x)=\frac{2}{x^3}-\frac{1+\cos^2 x}{\sin^3 x}}$$

Posons

$$u(x)=\sin x\left(\frac{1+\cos^2 x}{2}\right)^{-1/3}.$$

On a $u(x)>0$ sur cet intervalle et

$$f''(x)=2\left(\frac1{x^3}-\frac1{u(x)^3}\right).$$

Comme $t\mapsto t^{-3}$ décroît strictement sur $]0,+\infty[$, le signe de $f''(x)$ est celui de $s(x)=u(x)-x$.

**b)** Pour $\pi/2\leq x<\pi$, les inégalités $\sin x\leq 1$ et $(1+\cos^2 x)/2\geq 1/2$ donnent

$$s(x)\leq \sqrt[3]{2}-\frac{\pi}{2}.$$

Comme $\sqrt[3]{2}<3/2$ et $3/2<\pi/2$, **$s(x)<0$ sur $[\pi/2,\pi[$**.

**c)** Posons $m=\cos x$ et $a=(1+m^2)/2$. Par dérivation de $s$ sur $[0,\pi/2]$,

$$s'(x)=\frac{m(5+m^2)}{6a^{4/3}}-1.$$

Le premier terme est positif ou nul. En comparant son cube à $1$ et en multipliant par le dénominateur positif, on obtient le signe de $s'(x)$ par celui de

$$Q(m)=2m^3(5+m^2)^3-27(1+m^2)^4.$$

Le développement donne

$$
\begin{aligned}
Q(m)={}&2m^9-27m^8+30m^7-108m^6+150m^5\\
       &-162m^4+250m^3-108m^2-27.
\end{aligned}
$$

Les coefficients sont entiers et premiers entre eux dans leur ensemble, puisque les coefficients extrêmes $2$ et $-27$ sont premiers entre eux. En évaluant le polynôme et ses dérivées, on obtient

$$Q(1)=0.$$

$$Q'(1)=0.$$

$$Q''(1)=-1008.$$

La racine $1$ a donc une multiplicité exactement égale à deux. La division par $(m-1)^2$ selon les puissances décroissantes donne

$$
\begin{aligned}
R(m)={}&2m^7-23m^6-18m^5-121m^4\\
       &-74m^3-189m^2-54m-27.
\end{aligned}
$$

Pour $m\in[0,1]$, les deux premiers termes groupés valent $m^6(2m-23)$ et sont de somme négative ou nulle. Les termes restants sont tous négatifs ou nuls, avec le terme constant strictement négatif. Par conséquent, **$R(m)<0$ sur $[0,1]$**.

Comme $Q(m)=(m-1)^2 R(m)$, on a $s'(x)<0$ pour $0<x\leq\pi/2$. La fonction $s$ est strictement décroissante sur $[0,\pi/2]$. Puisque $s(0)=0$, elle est négative dès que $x>0$ sur cet intervalle. D'après a) et b), on a sur $]0,\pi[$

$$\boxed{f''(x)<0}$$

Par imparité de $f$, sa dérivée seconde est impaire hors de l'origine, ce qui donne $f''(x)>0$ sur $]-\pi,0[$.

### Q4

#### Solution

**a)** Sur $]\pi,3\pi/2]$, on a $\cos x\leq 0$, donc $f'(x)<0$. Sur $]3\pi/2,2\pi[$, le cosinus est positif et le sinus est négatif. Ainsi $\phi(x)>0$ et $f'(x)$ a le signe de $\psi(x)$. Avec $r=\sqrt{\cos x}$, on trouve

$$\psi'(x)=1+\frac{1+r^4}{2r^3}.$$

Cette dérivée est strictement positive. De plus, $\psi(x)$ tend vers $-\infty$ à droite de $3\pi/2$ et vers $2\pi$ à gauche de $2\pi$. La continuité et la stricte croissance de $\psi$ assurent un unique zéro $x_0$. La fonction $f$ décroît avant $x_0$ et croît ensuite. **Son minimum sur $]\pi,2\pi[$ est unique et atteint en $x_0$.**

**b)** Pour le calcul, on utilise l'équation équivalente à $f'(x_0)=0$ sur cet intervalle.

$$x_0^2\cos x_0=\sin^2 x_0.$$

On effectue une dichotomie sur la fonction $h(x)=x^2\cos x-\sin^2 x$, de même signe que $f'$ sur $]\pi,2\pi[$. On part de $[3\pi/2,5\pi/3]$, où $h$ est négative à gauche et positive à droite. En radians, pour $a=4{,}7565172$ et $b=4{,}7565173$, on trouve $h(a)\simeq-9{,}98\times10^{-7}$ et $h(b)\simeq1{,}31\times10^{-6}$. L'abscisse est donc comprise entre $a$ et $b$. En évaluant $f$ au milieu de l'encadrement, on obtient les approximations

$$\boxed{x_0\simeq 4{,}756517}$$

$$\boxed{f(x_0)\simeq 1{,}211212}$$

**c)** La formule de Q3a vaut aussi sur $]\pi,2\pi[$. Comme $x>0$ et $\sin x<0$, le terme $2/x^3$ et le terme $-(1+\cos^2 x)/\sin^3 x$ sont tous deux strictement positifs. On en déduit sur $]\pi,2\pi[$

$$\boxed{f''(x)>0}$$

### Q5

#### Solution

Sur $]\pi,2\pi[$, la courbe est au-dessus de l'axe des abscisses, puisque $1/x>0$ et $-1/\sin x>0$. De part et d'autre de son minimum, elle se rapproche des asymptotes verticales $x=\pi$ et $x=2\pi$. En effet, le sinus tend vers zéro par valeurs négatives aux deux extrémités de l'intervalle, donc $f$ tend vers $+\infty$ à chacune d'elles.

L'arc est **strictement convexe, décroissant jusqu'au minimum puis croissant**, avec une tangente horizontale au point $(x_0,f(x_0))$. Les points suivants permettent le tracé à deux centimètres par unité sur les deux axes.

| $x$ | $7\pi/6$ | $5\pi/4$ | $3\pi/2$ | $x_0$ | $5\pi/3$ | $7\pi/4$ | $11\pi/6$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $f(x)$ approché | $2{,}273$ | $1{,}669$ | $1{,}212$ | $1{,}211$ | $1{,}346$ | $1{,}596$ | $2{,}174$ |

Les pointillés verticaux repèrent $\pi$ et $2\pi$ dans le schéma.

```text
  4  ┆ ●                     ● ┆
     ┆ ●●                    ● ┆
     ┆  ●                   ●● ┆
     ┆  ●                   ●  ┆
     ┆  ●                   ●  ┆
     ┆  ●●                  ●  ┆
     ┆   ●                 ●●  ┆
     ┆   ●●                ●   ┆
     ┆    ●●              ●●   ┆
     ┆     ●●            ●●    ┆
     ┆      ●●●        ●●●     ┆
     ┆        ●●●●●●●●●●       ┆
     ┆                         ┆
     ┆                         ┆
     ┆                         ┆
     ┆                         ┆
  0  ┆─────────────────────────┆
```

## Bilan

Le prolongement en zéro a pour tangente $y=-x/6$ et la branche centrale est strictement décroissante. La courbure change de signe à l'origine. La branche suivante est strictement convexe et son unique minimum est atteint à l'abscisse $x_0\simeq4{,}756517$.

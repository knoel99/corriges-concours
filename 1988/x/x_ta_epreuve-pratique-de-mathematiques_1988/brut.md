# X TA — Épreuve pratique de mathématiques 1988 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/982509b22cd1466ec9d4f5c9ac9a9cedb38de315#diff-31a2ac9a54cd75776e442552c6f6c6025b15552672a1901faaeca0a570798785) |

## Présentation du sujet

**Matériel de calcul** · calculatrice et tables ; encadrements arrondis vers l'extérieur.

Cette épreuve de deux heures étudie, pour $x>0$ et $p$ entier strictement positif, les fonctions

$$
f_p(x)=\int_1^x\frac{e^t}{t^p}\,\mathrm dt
$$

$$
g(x)=e^{-x}f_1(x).
$$

La première partie établit des estimations de $f_p$. La seconde étudie les variations de $g$ et calcule $g$ et $g'$ par des approximations dont l'erreur est contrôlée.

## Partie I — Étude des fonctions $f_p$

### Q1

#### Solution

**I.1** — Le théorème fondamental de l'analyse donne

$$
f_1'(x)=\frac{e^x}{x}.
$$

Cette dérivée est strictement positive sur $]0,+\infty[$. **La fonction $f_1$ est strictement croissante et s'annule en $1$.** Ses limites sont $-\infty$ en $0^+$ (Q2) et $+\infty$ en $+\infty$ (Q10).

### Q2

#### Solution

**I.2 a)** — Pour $0<x<1$, on a $e^t\ge 1$ sur $[x,1]$. En changeant le sens de l'intégrale, il vient

$$
f_1(x)\le \ln x.
$$

Ainsi, **$f_1(x)$ tend vers $-\infty$ quand $x$ tend vers $0^+$.**

### Q3

#### Solution

**I.2 b)** — La fonction $t\mapsto (e^t-1)/t$ se prolonge continûment en $0$ avec la valeur $1$. L'intégrale suivante existe donc.

$$
C=\int_0^1\frac{e^t-1}{t}\,\mathrm dt.
$$

Pour $0<x<1$, en séparant le terme $1/t$, on obtient

$$
f_1(x)=\ln x-C+\int_0^x\frac{e^t-1}{t}\,\mathrm dt.
$$

La dernière intégrale tend vers zéro par continuité de l'intégrande prolongé. En particulier,

$$
\boxed{f_1(x)\sim \ln x}.
$$

### Q4

#### Solution

**I.3 a)** — On intègre par parties avec la primitive $e^t$ de l'exponentielle et la dérivée $-1/t^2$ de $1/t$. Pour tout $x>0$, on trouve

$$
\boxed{f_1(x)=\frac{e^x}{x}-e+f_2(x)}.
$$

### Q5

#### Solution

**I.3 b)** — Pour $x\ge 2$, sur $[1,x/2]$ on majore $e^t$ par $e^{x/2}$, ce qui donne

$$
\int_1^{x/2}\frac{e^t}{t}\,\mathrm dt\le e^{x/2}\ln(x/2).
$$

Sur $[x/2,x]$, on majore $1/t$ par $2/x$ et l'intégrale de l'exponentielle par $e^x$. En additionnant, puis en utilisant $\ln(x/2)\le\ln x$, on obtient

$$
\boxed{f_1(x)\le e^{x/2}\ln x+\frac{2e^x}{x}}.
$$

### Q6

#### Solution

**I.3 c)** — Pour $x\ge1$, $f_2(x)$ est positive ou nulle, donc (1) donne

$$
f_1(x)\ge \frac{e^x}{x}-e.
$$

D'autre part, le rapport du premier terme de (2) à $e^x/x$ est $x\ln x\,e^{-x/2}$, qui tend vers zéro. On en déduit, pour $x$ assez grand,

$$
\boxed{f_1(x)\in\left[\frac{e^x}{2x}\,;\,\frac{3e^x}{x}\right]}.
$$

On peut donc prendre **$A=1/2$ et $B=3$.**

### Q7

#### Solution

**I.4 a)** — La même intégration par parties utilise cette fois la dérivée de $t^{-n}$, qui vaut $-nt^{-n-1}$. Pour $x>0$ et même dès $n=1$, elle donne

$$
\boxed{f_n(x)=\frac{e^x}{x^n}-e+n f_{n+1}(x)}.
$$

### Q8

#### Solution

**I.4 b)** — Pour $x\ge2$, on utilise $t^{-n}\le t^{-1}$ sur $[1,x/2]$ et $t^{-n}\le(2/x)^n$ sur $[x/2,x]$. La même décomposition qu'en Q5 donne

$$
\boxed{f_n(x)\le e^{x/2}\ln x+\frac{2^ne^x}{x^n}}.
$$

### Q9

#### Solution

**I.4 c)** — Pour $x\ge1$, la relation de Q7 et $f_{n+1}(x)\ge0$ donnent

$$
f_n(x)\ge\frac{e^x}{x^n}-e.
$$

Pour $n$ fixé, $x^n\ln x\,e^{-x/2}$ tend vers zéro. Par Q8, on a donc pour $x$ assez grand

$$
\boxed{f_n(x)\in\left[\frac{e^x}{2x^n}\,;\,(2^n+1)\frac{e^x}{x^n}\right]}.
$$

On peut prendre **$A_n=1/2$ et $B_n=2^n+1$.**

### Q10

#### Solution

**I.5 a)** — D'après Q9, $f_2(x)$ est majorée par une constante fois $e^x/x^2$ à l'infini. Dans (1), $f_2(x)$ et la constante $-e$ sont donc négligeables devant $e^x/x$. Il en résulte

$$
\boxed{f_1(x)\sim\frac{e^x}{x}}.
$$

### Q11

#### Solution

**I.5 b)** — Pour $n$ fixé, la majoration de Q9 à l'indice $n+1$ montre que $n f_{n+1}(x)$ est négligeable devant $e^x/x^n$. La constante $-e$ l'est également. La relation de Q7 donne ainsi

$$
\boxed{f_n(x)\sim\frac{e^x}{x^n}}.
$$

## Partie II — Étude de la fonction $g$

### Q12

#### Solution

**II.1 a)** — On dérive le produit $e^{-x}f_1(x)$, puis on utilise (1).

$$
g'(x)=\frac1x-g(x).
$$

$$
\boxed{g'(x)=e^{-x}\bigl(e-f_2(x)\bigr)}.
$$

Comme $f_2(1)=0$, **$g'(1)=1$.**

### Q13

#### Solution

**II.1 b)** — On a $f_2'(x)=e^x/x^2>0$. De plus, $f_2(1)=0$ et $f_2(x)$ tend vers $+\infty$ par Q11. Par continuité et stricte croissance, **il existe un unique $\alpha>1$ tel que $f_2(\alpha)=e$.**

### Q14

#### Solution

**II.1 c)** — Le signe de $g'$ est celui de $e-f_2$. **La fonction $g$ est strictement croissante sur $]0,\alpha]$ et strictement décroissante sur $[\alpha,+\infty[$.** Puisque $g'(\alpha)=0$, la première identité de Q12 fournit la valeur du maximum.

$$
\boxed{g(\alpha)=\frac1\alpha}.
$$

### Q15

#### Solution

**II.1 d)** — Au voisinage de $0^+$, le facteur $e^{-x}$ tend vers $1$, donc Q3 donne

$$
\boxed{g(x)\sim\ln x}.
$$

Au voisinage de $+\infty$, on multiplie l'équivalent de Q10 par $e^{-x}$.

$$
\boxed{g(x)\sim\frac1x}.
$$

### Q16

#### Solution

**II.2 a)** — Pour $n\ge0$, on pose $S_n(t)=\sum_{k=0}^n t^k/k!$. La formule de Taylor-Lagrange donne, pour $0<t\le1$ et un certain $\xi\in]0,t[$,

$$
R_n(t)=e^\xi\frac{t^{n+1}}{(n+1)!}.
$$

Comme $e^\xi$ est positif et majoré par $e$, on a sur $[0,1]$, y compris en $0$ où le reste est nul,

$$
\boxed{R_n(t)\in\left[0\,;\,e\frac{t^{n+1}}{(n+1)!}\right]}.
$$

### Q17

#### Solution

**II.2 b)** — Pour $0<x\le1$, on définit les deux expressions

$$
T_n(x)=\ln x+\sum_{k=1}^n\frac{x^k-1}{k\,k!}
$$

$$
B_n(x)=\frac{e(1-x^{n+1})}{(n+1)(n+1)!}.
$$

$T_n(x)$ est l'intégrale de $S_n(t)/t$ entre $1$ et $x$. L'écart $T_n(x)-f_1(x)$ est l'intégrale de $R_n(t)/t$ entre $x$ et $1$, donc il est compris entre $0$ et $B_n(x)$ par Q16.

$$
\boxed{f_1(x)\in[T_n(x)-B_n(x)\,;\,T_n(x)]}.
$$

### Q18

#### Solution

**II.2 c)** — Pour certifier les arrondis des calculs qui suivent, on encadre l'exponentielle pour $0\le y\le3$ par

$$
e^y\in\left[S_{24}(y)\,;\,S_{24}(y)+\frac{y^{25}}{25!\,(1-y/26)}\right].
$$

La borne supérieure s'obtient en majorant la queue, à partir du terme d'indice $25$, par une série géométrique de raison $y/26$. On en déduit $e^{-y}$ par inversion. Pour $1/2\le x\le3$, on pose $z=(x-1)/(x+1)$. L'intégration de la somme géométrique de raison $u^2$ entre $0$ et $z$ donne

$$
\left|\ln x-2\sum_{j=0}^{23}\frac{z^{2j+1}}{2j+1}\right|
\le \frac{2|z|^{49}}{49(1-z^2)}.
$$

On évalue l'encadrement de Q17 à $x=1/2$ au rang $n=8$, puis on multiplie par $e^{-1/2}$. Avec $g'(1/2)=2-g(1/2)$, on obtient les intervalles suivants.

$$
g(1/2)\in[-0{,}8739491\,;\,-0{,}8739485].
$$

$$
g'(1/2)\in[2{,}8739485\,;\,2{,}8739491].
$$

**À $10^{-3}$ près, $g(1/2)\simeq-0{,}874$ et $g'(1/2)\simeq2{,}874$.**

### Q19

#### Solution

**II.3 a)** — La formule de Taylor-Lagrange utilisée en Q16 s'applique à nouveau sur $[1,3]$. Le point intermédiaire $\xi$ appartient à $[0,3]$, d'où

$$
\boxed{R_n(t)\in
\left[\frac{t^{n+1}}{(n+1)!}\,;\,e^3\frac{t^{n+1}}{(n+1)!}\right]}.
$$

### Q20

#### Solution

**II.3 b)** — Après division par $t^2$ et intégration sur $[1,x]$, pour $1\le x\le3$ et $n\ge0$,

$$
\boxed{f_2(x)\in[F_n(x)+H_n(x)\,;\,F_n(x)+e^3H_n(x)]},
$$

où $F_n(x)$ est l'intégrale de $S_n(t)/t^2$ sur $[1,x]$ et $H_n(x)$ celle de $t^{n-1}/(n+1)!$ sur le même intervalle. Pour $n\ge1$, on a

$$
F_n(x)=1-\frac1x+\ln x+\sum_{k=2}^n\frac{x^{k-1}-1}{(k-1)k!}
$$

$$
H_n(x)=\frac{x^n-1}{n(n+1)!}.
$$

Pour $n=0$, on a $F_0(x)=1-1/x$ et $H_0(x)=\ln x$.

### Q21

#### Solution

**II.3 c)** — Par (1) et Q12, on calcule

$$
g(x)=\frac1x+e^{-x}\bigl(f_2(x)-e\bigr)
$$

$$
g'(x)=e^{-x}\bigl(e-f_2(x)\bigr).
$$

Au rang $16$, Q20 et les bornes de Q18 donnent les intervalles, arrondis vers l'extérieur, suivants.

| Quantité | Borne inférieure | Borne supérieure | Valeur à $10^{-3}$ près |
|---|---:|---:|---:|
| $f_2(2)$ | 2,08287031 | 2,08287033 | **2,083** |
| $g(2)$ | 0,41400640 | 0,41400641 | **0,414** |
| $g'(2)$ | 0,08599359 | 0,08599360 | **0,086** |

En particulier, $f_2(2)<e$, donc **$\alpha>2$.**

### Q22

#### Solution

**II.3 d)** — Le même encadrement au rang $16$ donne

| $x$ | Borne inférieure de $f_2(x)$ | Borne supérieure de $f_2(x)$ |
|---|---:|---:|
| 2,2 | 2,45349984 | 2,45349985 |
| 2,4 | 2,83084412 | 2,83084414 |
| 2,340904 | 2,71828155 | 2,71828156 |
| 2,340905 | 2,71828345 | 2,71828346 |

Les deux premières lignes et la croissance de $f_2$ donnent **$2{,}2<\alpha<2{,}4$.** Les deux suivantes resserrent l'encadrement puisque $2{,}71828182<e<2{,}71828183$.

$$
\alpha\in]2{,}340904\,;\,2{,}340905[.
$$

En inversant les deux bornes de $\alpha$, on obtient

$$
g(\alpha)\in[0{,}42718521\,;\,0{,}42718540].
$$

Ainsi, **$g(\alpha)\simeq0{,}427185$ à $4\cdot10^{-7}$ près.**

### Q23

#### Solution

**II.4** — La courbe monte de $-\infty$ au maximum $M(\alpha,1/\alpha)$, puis descend vers $0$ par valeurs positives. Elle coupe l'axe des abscisses en $(1,0)$ avec une tangente de pente $1$. Les droites $x=0$ et $y=0$ sont respectivement les asymptotes en $0^+$ et en $+\infty$.

En dérivant la première relation de Q12 puis en utilisant Q7 à l'indice $2$, on trouve

$$
g''(x)=2e^{-x}\bigl(f_3(x)-e\bigr).
$$

La fonction $f_3$ croît de $0$ en $1$ à $+\infty$. Comme $g''(\alpha)=-1/\alpha^2$, l'unique point d'inflexion se situe après le maximum. Voici le croquis, à main levée.

```text
    g(x)
     ↑                            M
     │                        ╭───●────╮
     │                    ╭───╯        ╰───╮
     │                  ╭─╯                ╰────────────→ 0⁺
  0  ┼───────────────●──╯──────────────────────────────────→ x
     │             ╭─╯
     │           ╭─╯ 1
     │         ╭─╯
     │      ╭──╯
     │   ╭──╯
     │  ↙ −∞
```

### Q24

#### Solution

**II.5 a)** — On multiplie la relation de Q7 à l'indice $p$ par $(p-1)!\,e^{-x}$ et on somme de $p=1$ à $p=n$. Les termes en $f_p$ se télescopent et la formule (3) s'obtient avec

$$
\boxed{a_p=(p-1)!}
$$

$$
\boxed{b_n=-e\sum_{p=1}^n(p-1)!}.
$$

Ces formules valent pour $p\ge1$ ; on prend $a_0=b_0=0$, valeurs sans emploi puisque les sommes commencent à $p=1$.

Explicitement, pour $x>0$,

$$
g(x)=\sum_{p=1}^n\frac{(p-1)!}{x^p}
-e^{1-x}\sum_{p=1}^n(p-1)!
+n!e^{-x}f_{n+1}(x).
$$

À $n$ fixé, Q11 donne un reste d'ordre $x^{-n-1}$ lorsque $x$ tend vers $+\infty$.

### Q25

#### Solution

**II.5 b)** — On fixe $x>1$. Sur $[1,x]$, on a $e^t\ge e$ et $t^{-n-1}\ge x^{-n-1}$. Pour $r_n=n!e^{-x}f_{n+1}(x)$, il vient

$$
r_n\ge (x-1)e^{1-x}\frac{n!}{x^{n+1}}.
$$

Le quotient de deux termes consécutifs du minorant est $(n+1)/x$, donc il est supérieur à $2$ à partir d'un certain rang. **Par conséquent, $r_n$ tend vers $+\infty$.**

### Q26

#### Solution

**II.5 c)** — Pour $n\ge1$, la relation de Q7 donne

$$
\frac{r_n}{r_{n-1}}-1=\frac{e-e^x/x^n}{f_n(x)}.
$$

Comme $f_n(x)>0$ et $\ln x>0$, cette quantité a le signe de $n-\lambda_x$, avec

$$
\lambda_x=\frac{x-1}{\ln x}.
$$

L'inégalité $\ln x<x-1$ assure que $\lambda_x>1$. Si $\lambda_x$ est non entier, la suite décroît jusqu'au rang $\lfloor\lambda_x\rfloor$ et croît ensuite. Si $\lambda_x=m$ est entier, les rangs $m-1$ et $m$ donnent la même valeur minimale. **Dans les deux cas, on peut prendre $n_x=\lfloor\lambda_x\rfloor$.**

### Q27

#### Solution

**II.5 d)** — Les bornes de Q18 appliquées à $e$ donnent $30^8<e^{29}<30^9$, donc $8<\lambda_{30}<9$. **Le minimum est atteint au seul rang $8$.**

Pour majorer $r_8$, on étudie $h(t)=e^t/t^9$. Sur $]0,+\infty[$,

$$
h''(t)=h(t)\left[\left(1-\frac9t\right)^2+\frac9{t^2}\right].
$$

La dérivée seconde est positive. Sur $[1,9]$ et $[9,30]$, la courbe est donc sous les cordes joignant les extrémités. L'intégrale de chaque corde est la longueur de son intervalle multipliée par la moyenne de ses valeurs aux extrémités. Il en résulte

$$
r_8\le8!e^{-30}\left[4\bigl(h(1)+h(9)\bigr)+\frac{21}{2}\bigl(h(9)+h(30)\bigr)\right].
$$

En remplaçant les valeurs de $h$, le majorant s'écrit

$$
U=8!\left[4e^{-29}+\frac{29e^{-21}}{2\cdot9^9}+\frac{21}{2\cdot30^9}\right].
$$

L'encadrement de Q18 pour $e$, élevé aux puissances voulues puis inversé, donne $6{,}253430013\cdot10^{-8}\le U\le 6{,}253430014\cdot10^{-8}$. **Une valeur approchée par excès de $r_8$ est $6{,}254\cdot10^{-8}$.**

### Q28

#### Solution

**II.5 e)** — On pose

$$
P_8=\sum_{p=1}^8\frac{(p-1)!}{30^p}-5914e^{-29}.
$$

La partie connue de (3) vérifie $0{,}03452711728854\le P_8\le0{,}03452711728855$, par les bornes utilisées en Q27. Avec $M=6{,}254\cdot10^{-8}$, la formule (3) et Q27 donnent

$$
g(30)\in[P_8\,;\,P_8+M].
$$

$$
g'(30)\in[1/30-P_8-M\,;\,1/30-P_8].
$$

On prend les milieux de ces intervalles et on les arrondit.

$$
\boxed{g(30)\simeq0{,}034527149}.
$$

$$
\boxed{g'(30)\simeq-0{,}001193815}.
$$

L'écart au milieu est au plus $M/2$. L'arrondi à neuf décimales ajoute au plus $5\cdot10^{-10}$. **Chaque erreur absolue est inférieure à $3{,}2\cdot10^{-8}$.**

## Bilan

L'intégration par parties fournit la récurrence des $f_p$, fixe le signe de $g'$ au moyen de $f_2$ et donne le développement de $g$ à l'infini. Les restes de Taylor contrôlent les calculs sur les premiers intervalles. En $30$, la troncature au rang $8$ minimise le reste positif, ensuite majoré par convexité.

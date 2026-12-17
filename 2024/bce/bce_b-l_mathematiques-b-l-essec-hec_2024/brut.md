# BCE B/L — Mathématiques B/L (ESSEC-HEC) 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/76e0ac237953e899b3845f542af2fab9033a31fa#diff-d6b768820e7bb46f24e8788d820713bfa9330972338f7866f1da0ff1ef0ae320) |

## Présentation du sujet

Épreuve de Mathématiques B/L (ESSEC-HEC) du concours BCE, filière littéraire B/L (programme ENS B/L), session 2024. Les quatre exercices portent sur les variables aléatoires à densité, la somme d’une série d’intégrales, l’ordre stochastique et les matrices antidiagonales.

## Exercice 1 — Partie A

### Q1

#### Solution

Posons $c=\ln 5>0$. La densité $f(x)=a e^{-c|x|}$ est paire. Sa normalisation donne

$$
\begin{aligned}
1&=2a\int_0^{+\infty} e^{-cx}\,dx\\
 &=\frac{2a}{c}.
\end{aligned}
$$

Ainsi

$$
\boxed{a=\frac{\ln 5}{2}}.
$$

### Q2

#### Solution

Pour $x\le 0$, on intègre $\frac c2 e^{ct}$ sur $]-\infty,x]$. Pour $x>0$, on passe au complémentaire et on intègre $\frac c2 e^{-ct}$ sur $[x,+\infty[$. On obtient

$$
\boxed{F_X(x)=
\begin{cases}
\dfrac{5^x}{2} & \text{si } x\le 0,\\[4pt]
1-\dfrac{5^{-x}}{2} & \text{si } x>0.
\end{cases}}
$$

### Q3

#### Solution

Pour $T>0$, la parité et deux intégrations par parties donnent

$$
\begin{aligned}
\int_{-T}^T x^2 f(x)\,dx
&=c\int_0^T x^2 e^{-cx}\,dx\\
&=\left[-\left(x^2+\frac{2x}{c}+\frac{2}{c^2}\right)e^{-cx}\right]_0^T.
\end{aligned}
$$

Le terme en $T$ tend vers zéro par croissances comparées. L’intégrande étant positif ou nul, l’intégrale converge absolument. Par la formule du moment d’ordre deux, $X^2$ admet une espérance et

$$
\boxed{\mathbb{E}(X^2)=\frac{2}{(\ln 5)^2}}.
$$

## Exercice 1 — Partie B

### Q1

#### Solution

La condition de normalisation s’écrit

$$
\begin{aligned}
1&=\lambda\left[-\frac{1}{2+t}\right]_0^1\\
 &=\frac{\lambda}{6}.
\end{aligned}
$$

On en déduit $\boxed{\lambda=6}$.

### Q2

#### Solution

Sur $]0,1]$, l’intégrale de $g$ entre $0$ et $x$ vaut $3-6/(2+x)$. Comme $g$ s’annule ailleurs,

$$
\boxed{F_Z(x)=
\begin{cases}
0 & \text{si } x\le 0,\\
\dfrac{3x}{2+x} & \text{si } 0<x\le 1,\\
1 & \text{si } x>1.
\end{cases}}
$$

### Q3

#### Solution

La fonction $\varphi(z)=z+1/z$ est continue sur $]0,1]$. Sa dérivée $1-1/z^2$ est strictement négative sur $]0,1[$.

La fonction $\varphi$ décroît donc strictement de $+\infty$ à $\varphi(1)=2$. Comme $Z$ prend toutes les valeurs de $]0,1]$ et seulement celles-ci, on a

$$
\boxed{Y(\Omega)=[2,+\infty[}.
$$

### Q4

#### Solution

Pour $y\ge 2$, l’unique solution de $z^2-yz+1=0$ dans $]0,1]$ est

$$
r(y)=\frac{y-\sqrt{y^2-4}}{2},
$$

car les deux racines sont positives et de produit $1$. Par décroissance de $\varphi$, l’événement $\{Y\le y\}$ est $\{Z\ge r(y)\}$. Comme $Z$ est à densité, sa probabilité vaut $1-F_Z(r(y))$. D’après les questions 2 et 3,

$$
\boxed{F_Y(y)=
\begin{cases}
0 & \text{si } y<2,\\
\dfrac{2(1-r(y))}{2+r(y)} & \text{si } y\ge 2.
\end{cases}}
$$

### Q5

#### Solution

Comme $r(2)=1$, la fonction $F_Y$ est continue en $2$.

Pour $y>2$, on a $r'(y)=-r(y)/\sqrt{y^2-4}$. En dérivant $1-F_Z(r(y))$, on obtient $-g(r(y))r'(y)$. Posons

$$
\boxed{f_Y(y)=
\begin{cases}
\dfrac{6r(y)}{(2+r(y))^2\sqrt{y^2-4}} & \text{si } y>2,\\[4pt]
0 & \text{si } y\le 2.
\end{cases}}
$$

Pour $2<b<y$, on a $\int_b^y f_Y(t)\,dt=F_Y(y)-F_Y(b)$. En faisant tendre $b$ vers $2$ par valeurs supérieures, on obtient $\int_2^y f_Y(t)\,dt=F_Y(y)$.

Comme $F_Y$ tend vers $1$ en $+\infty$, **$Y$ admet $f_Y$ pour densité**.

## Exercice 2 — Partie A

### Q1 (a)

#### Solution

Les formules d’addition du cosinus et du sinus, appliquées à $x+x$, donnent

$$
\boxed{\begin{aligned}
\cos(2x)&=\cos^2 x-\sin^2 x,\\
\sin(2x)&=2\sin x\cos x.
\end{aligned}}
$$

### Q1 (b)

#### Solution

On utilise 1 (a), puis une intégration par parties pour obtenir

$$
\begin{aligned}
u_1&=\frac12\int_0^{\pi/2}x\sin(2x)\,dx\\
&=\left[-\frac{x\cos(2x)}4+\frac{\sin(2x)}8\right]_0^{\pi/2}.
\end{aligned}
$$

Comme $\cos\pi=-1$ et $\sin\pi=0$, on obtient

$$
\boxed{u_1=\frac{\pi}{8}}.
$$

### Q2 (a)

#### Solution

Pour $t\ne0$, on simplifie $(2t-t^2)/t$. La valeur imposée $f_2(0)=2$ vérifie la même formule. Dans un repère orthonormé, le graphe est **la droite passant par $(0,2)$ et $(2,0)$**.

$$
\boxed{y=2-t}
$$

```text
                 y
\              ↑
   \           │
     ●       3 ┼
        \      │
          \    │
             \ │
             2 ●
               │  \
               │    \
               │       \
             1 ┼         ●
               │            \
               │              \
               │                 \
─────┼─────────┼─────────┼─────────●─────────┼──────→ t
    -1        0│         1         2  \      3
               │                        \
               │                           \
            -1 ┼                             ●
               │                                \
               │                                  \
```

### Q2 (b)

#### Solution

Après développement et simplification pour $t\ne0$, on trouve $t^2-3t+3$, qui vaut bien $3$ en zéro. Ainsi

$$
\boxed{y=\left(t-\frac32\right)^2+\frac34}.
$$

Dans le même repère orthonormé, c’est **la parabole de sommet $(3/2,3/4)$ et d’axe $t=3/2$**, ouverte vers le haut. Elle passe par $(0,3)$ et $(3,3)$, ainsi que par les points $(1,1)$ et $(2,1)$.

```text
                 y
           \   ↑                                 /
           \   │                                 /
            \  ┼ 4                              /
             \ │                               /
             \ │                               /
              \│                              /
               ● 3                           ●
               │\                           /
               │ \                         /
               │  \                       /
             2 ┼   \                     /
               │    \                   /
               │     \                 /
               │       \             /
             1 ┼         ●         ●
               │          -───●───-
               │
               │
─────┼─────────┼─────────┼─────────┼─────────┼──────→ t
    -1        0│         1         2         3
               │
```

### Q2 (c)

#### Solution

Si $t\ne0$, la somme géométrique de raison $1-t$ donne

$$
f_n(t)=\sum_{j=0}^{n-1}(1-t)^j.
$$

Pour $t=0$, les $n$ termes valent tous $1$, donc la formule reste vraie. Ainsi **$f_n$ est un polynôme, continu sur $\mathbb{R}$**.

### Q2 (d)

#### Solution

Le polynôme $f_n$ est dérivable en zéro. Chaque terme d’indice $j\ge1$ de 2 (c) y a pour dérivée $-j$. En sommant pour $1\le j\le n-1$, on trouve

$$
\boxed{f'_n(0)=-\frac{n(n-1)}2}.
$$

Pour $n=1$, la somme vide vaut bien zéro.

### Q2 (e)

#### Solution

Dans $1-(1-t)^n$, le terme constant du binôme se simplifie. Après division par $t\ne0$, on obtient

$$
\boxed{f_n(t)=\sum_{k=1}^n(-1)^{k+1}\binom nk t^{k-1}}.
$$

En zéro, le polynôme de droite vaut $\binom n1=n$ grâce à son terme constant. L’identité vaut donc sur $\mathbb{R}$.

### Q3 (a)

#### Solution

On a $f_1=1$. Les polynômes de 2 (a) et 2 (b) donnent les deux autres intégrales. On trouve

$$
\begin{aligned}
I_1&=\int_0^1 1\,dt\\
&=\boxed{1},\\
I_2&=\left[2t-\frac{t^2}{2}\right]_0^1\\
&=\boxed{\frac32},\\
I_3&=\left[\frac{t^3}{3}-\frac{3t^2}{2}+3t\right]_0^1\\
&=\boxed{\frac{11}{6}}.
\end{aligned}
$$

### Q3 (b)

#### Solution

La somme de 2 (e) est finie et $\int_0^1 t^{k-1}\,dt=1/k$ pour $k\ge1$. Par linéarité et puisque $(-1)^{k+1}=(-1)^{k-1}$,

$$
\boxed{I_n=\sum_{k=1}^n\binom nk\frac{(-1)^{k-1}}{k}}.
$$

### Q3 (c)

#### Solution

Pour tout entier $k\ge1$,

$$
\begin{aligned}
\int_0^1(1-t)^{k-1}\,dt
&=\left[-\frac{(1-t)^k}{k}\right]_0^1\\
&=\boxed{\frac1k}.
\end{aligned}
$$

### Q3 (d)

#### Solution

On intègre la somme de 2 (c) en posant $k=j+1$. Par 3 (c),

$$
\begin{aligned}
I_n&=\sum_{k=1}^n\int_0^1(1-t)^{k-1}\,dt\\
&=\boxed{\displaystyle\sum_{k=1}^n\frac1k}.
\end{aligned}
$$

### Q3 (e)

#### Solution

D’après 3 (d), les $I_n$ sont les sommes partielles de la série harmonique, divergente à termes positifs. Par conséquent,

$$
\boxed{\lim_{n\to+\infty}I_n=+\infty}.
$$

### Q4 (a)

#### Solution

Pour tout entier $p\ge1$, une intégration par parties donne

$$
\begin{aligned}
\int_0^{\pi/2}x\sin(2px)\,dx
&=\left[-\frac{x\cos(2px)}{2p}+\frac{\sin(2px)}{4p^2}\right]_0^{\pi/2}\\
&=-\frac{\pi\cos(p\pi)}{4p}\\
&=\boxed{\frac{\pi(-1)^{p+1}}{4p}}.
\end{aligned}
$$

### Q4 (b)

#### Solution

Le binôme de Newton et la formule d’Euler donnent

$$
\begin{aligned}
\sum_{p=0}^n\binom np e^{2ipx}
&=(1+e^{2ix})^n\\
&=\bigl(e^{ix}(e^{-ix}+e^{ix})\bigr)^n\\
&=2^n e^{inx}(\cos x)^n.
\end{aligned}
$$

En prenant les parties imaginaires, il vient

$$
\boxed{\sum_{p=0}^n\binom np \sin(2px)=2^n\sin(nx)(\cos x)^n}.
$$

### Q4 (c)

#### Solution

Le terme d’indice $p=0$ est nul. En multipliant l’identité de 4 (b) par $x$ puis en intégrant la somme finie sur $[0,\pi/2]$, on obtient par 4 (a)

$$
\begin{aligned}
2^n u_n&=\sum_{p=1}^n\binom np\int_0^{\pi/2}x\sin(2px)\,dx\\
&=\frac{\pi}{4}\sum_{p=1}^n\binom np\frac{(-1)^{p+1}}p\\
&=\frac{\pi}{4}I_n
\end{aligned}
$$

d’après 3 (b). Ainsi

$$
\boxed{u_n=\frac{\pi}{2^{n+2}}I_n}.
$$

## Exercice 2 — Partie B

### Q5 (a)

#### Solution

Fixons $x\in[0,1[$. Pour $t\ne1$,

$$
\begin{aligned}
\varphi_x(t)&=1+\frac{x-1}{1-t},\\
\varphi'_x(t)&=\frac{x-1}{(1-t)^2}<0.
\end{aligned}
$$

Le quotient ajouté à $1$ tend vers zéro aux deux infinis. Son numérateur est négatif et son dénominateur change de signe en $1$. D’où le tableau de variations

$$
\begin{array}{c|ccc||ccc}
t&-\infty&&1^-&1^+&&+\infty\\ \hline
\varphi'_x(t)&&-&&&-&\\ \hline
\varphi_x(t)&1&\searrow&-\infty&+\infty&\searrow&1
\end{array}
$$

### Q5 (b)

#### Solution

Sur $[0,x]\subset[0,1[$, la fonction $\varphi_x$ décroît de $\varphi_x(0)=x$ à $\varphi_x(x)=0$. Ainsi, y compris pour $x=0$,

$$
\boxed{0\le\varphi_x(t)\le x}.
$$

### Q5 (c)

#### Solution

En divisant l’expression de 5 (a) par $1-t$, on obtient

$$
\frac{\varphi_x(t)}{1-t}=\frac{x-1}{(1-t)^2}+\frac{1}{1-t}.
$$

Le réel cherché est donc $\boxed{a=1}$.

### Q6 (a)

#### Solution

Sur $[0,1[$, on a $h'(x)=1/(1-x)>0$. Comme $h(0)=0$ et que $\ln(1-x)$ tend vers $-\infty$ en $1$ à gauche, on obtient

$$
\begin{array}{c|ccc}
x&0&&1^-\\ \hline
h'(x)&&+&\\ \hline
h(x)&0&\nearrow&+\infty
\end{array}
$$

### Q6 (b)

#### Solution

Pour $x\in[0,1[$, posons

$$
R_k(x)=\int_0^x\frac{\varphi_x(t)^k}{1-t}\,dt
$$

pour $k\ge1$, et $R_0(x)=\int_0^x dt/(1-t)=h(x)$. Les fonctions intégrées sont continues sur $[0,x]$. D’après 5 (a) et 5 (c),

$$
\frac{\varphi_x(t)}{1-t}=\varphi'_x(t)+\frac1{1-t}.
$$

Pour $k\ge1$, il en résulte

$$
\begin{aligned}
R_{k-1}(x)-R_k(x)
&=-\int_0^x\varphi_x(t)^{k-1}\varphi'_x(t)\,dt\\
&=-\left[\frac{\varphi_x(t)^k}{k}\right]_0^x\\
&=\frac{x^k}{k}.
\end{aligned}
$$

La somme de ces différences pour $k$ de $1$ à $n$ vaut $R_0(x)-R_n(x)$. Ainsi

$$
\boxed{h(x)=\sum_{k=1}^n\frac{x^k}{k}+R_n(x)}.
$$

### Q6 (c)

#### Solution

Sur $[0,x]$, on a $0\le\varphi_x(t)^n\le x^n$ et $1-t>0$. En intégrant après division par $1-t$, on trouve

$$
0\le R_n(x)\le x^n\int_0^x\frac{dt}{1-t}.
$$

Par conséquent,

$$
\boxed{0\le R_n(x)\le -x^n\ln(1-x)}.
$$

### Q6 (d)

#### Solution

Pour $0\le x<1$, la suite $(x^n)$ tend vers zéro et $h(x)$ est fini. Par 6 (c), $R_n(x)$ tend vers zéro. Les sommes partielles de 6 (b) convergent donc et

$$
\boxed{\sum_{k=1}^{+\infty}\frac{x^k}{k}=-\ln(1-x)}.
$$

### Q7 (a)

#### Solution

Notons $S_n(x)=\sum_{k=1}^n I_kx^k$ et posons $I_0=0$. D’après 3 (d), $I_k-I_{k-1}=1/k$ pour $k\ge1$. En décalant l’indice dans $xS_n(x)$, on obtient

$$
\begin{aligned}
(1-x)S_n(x)
&=\sum_{k=1}^n(I_k-I_{k-1})x^k-I_nx^{n+1}\\
&=\sum_{k=1}^n\frac{x^k}{k}-I_nx^{n+1}.
\end{aligned}
$$

La question 6 (b) donne alors

$$
\boxed{(1-x)S_n(x)=h(x)-R_n(x)-I_nx^{n+1}}.
$$

### Q7 (b)

#### Solution

Chaque terme de la somme de 3 (d) est au plus égal à $1$. Donc $I_n\le n$. Pour $0\le x<1$, on a

$$
0\le I_nx^{n+1}\le nx^{n+1}.
$$

Le majorant tend vers zéro par croissances comparées si $0<x<1$, et il est nul si $x=0$. Par 6 (d), $R_n(x)$ tend aussi vers zéro. En divisant 7 (a) par $1-x>0$, on obtient la convergence et

$$
\boxed{\sum_{k=1}^{+\infty}I_kx^k=\frac{-\ln(1-x)}{1-x}}.
$$

### Q7 (c)

#### Solution

D’après 4 (c), $u_k=(\pi/4)I_k(1/2)^k$. La série cherchée converge donc par 7 (b) appliquée à $x=1/2$. Sa somme vaut

$$
\begin{aligned}
\sum_{k=1}^{+\infty}u_k
&=\frac{\pi}{4}\frac{-\ln(1-1/2)}{1-1/2}\\
&=\boxed{\frac{\pi}{2}\ln 2}.
\end{aligned}
$$

## Exercice 3 — Partie I

Pour toute variable $U$ à valeurs dans $\mathbb{N}$, notons $p_U(k)=\mathbb{P}(U=k)$ la probabilité de chaque valeur entière. Pour tout réel $t$, posons $T_U(t)=\mathbb{P}(U\ge t)$.

### Q1

#### Solution

La suite $(h(n))_{n\ge 0}$ est croissante et majorée. Par le théorème de la limite monotone, **elle admet une limite finie** $\ell$.

### Q2

#### Solution

Soit $M$ un majorant de $h$. Pour $U=X$ ou $U=Y$, on a

$$
0\le h(k)p_U(k)\le Mp_U(k).
$$

La série majorante a pour somme $M$. Par transfert, **les deux espérances existent** et

$$
\mathbb{E}(h(U))=\sum_{k=0}^{+\infty}h(k)p_U(k).
$$

### Q3

#### Solution

Posons $d_n=h(n)-h(n-1)$ pour $n\ge 1$. Par télescopage,

$$
\sum_{n=1}^N d_n=h(N)-h(0).
$$

La Q1 donne donc **la convergence de la série**, de somme $\ell-h(0)$.

### Q4

#### Solution

La croissance de $h$ donne $d_n\ge 0$. Comme $T_X(n)$ est une probabilité,

$$
0\le d_nT_X(n)\le d_n.
$$

Par comparaison avec la série de la Q3, **la série demandée converge**.

### Q5

#### Solution

Puisque $X$ est à valeurs dans $\mathbb{N}$,

$$
T_X(N+1)=1-\sum_{k=0}^N p_X(k).
$$

La somme partielle tend vers $1$, donc

$$
\boxed{\lim_{N\to+\infty}\mathbb{P}(X\ge N+1)=0.}
$$

### Q6

#### Solution

On a $\mathbb{P}(X=k)=T_X(k)-T_X(k+1)$ et $T_X(0)=1$. En réindexant la seconde somme, on obtient

$$
\begin{aligned}
\sum_{k=0}^N h(k)\mathbb{P}(X=k)
&=\sum_{k=0}^N h(k)T_X(k)-\sum_{k=1}^{N+1}h(k-1)T_X(k)\\
&=h(0)+\sum_{k=1}^N d_k T_X(k)-h(N)T_X(N+1).
\end{aligned}
$$

Le dernier produit tend vers zéro par la Q5 et la borne sur $h$. Les Q2 et Q4 permettent de passer à la limite, d’où

$$
\boxed{\begin{aligned}
\mathbb{E}(h(X))&=h(0)+\sum_{n=1}^{+\infty}d_n T_X(n)\\
&=h(0)+\sum_{n=1}^{+\infty}(h(n)-h(n-1))\mathbb{P}(X\ge n).
\end{aligned}}
$$

### Q7

#### Solution

La formule de la Q6 vaut aussi pour $Y$. Si $X\le_{\mathrm{st}}Y$, alors $T_X(n)\le T_Y(n)$ pour tout $n$. Comme les $d_n$ sont positifs ou nuls, la comparaison terme à terme donne

$$
\boxed{\mathbb{E}(h(X))\le\mathbb{E}(h(Y)).}
$$

## Exercice 3 — Partie II

### Q1

#### Solution

La fonction $h_n$ vaut $0$ avant le seuil et $1$ à partir de celui-ci. Elle est donc **croissante et bornée** entre $0$ et $1$, y compris pour $n=0$ où elle est constante.

### Q2

#### Solution

Pour $U=X$ ou $U=Y$, $h_n(U)$ est l’indicatrice de l’événement $\{U\ge n\}$. Son espérance vaut $T_U(n)$. Appliquée à $h_n$, l’hypothèse donne

$$
\boxed{\forall n\in\mathbb{N},\quad T_X(n)\le T_Y(n).}
$$

### Q3

#### Solution

Pour $t\le 0$, les deux probabilités valent $1$.

Pour $t>0$, soit $n$ le plus petit entier supérieur ou égal à $t$. Les variables étant entières, $T_X(t)=T_X(n)$ et $T_Y(t)=T_Y(n)$. La Q2 donne ainsi l’inégalité à tout seuil réel, soit **$X\le_{\mathrm{st}}Y$**.

### Q4

#### Solution

D’après I.7 et II.3, pour deux variables $X$ et $Y$ à valeurs dans $\mathbb{N}$, **$X\le_{\mathrm{st}}Y$ si et seulement si**, pour toute fonction croissante et bornée $h$ à valeurs dans $\mathbb{R}_+$ définie sur les entiers naturels,

$$
\mathbb{E}(h(X))\le\mathbb{E}(h(Y)).
$$

## Exercice 3 — Partie III

### Q1

#### Solution

L’événement $\{X\le Y\}$ est la réunion disjointe des $\{X=k\}\cap\{Y\ge k\}$ pour $k\in\mathbb{N}$. Par indépendance de $X$ et $Y$,

$$
\boxed{\begin{aligned}
\mathbb{P}(X\le Y)
&=\sum_{k=0}^{+\infty}p_X(k)T_Y(k)\\
&=\sum_{k=0}^{+\infty}\mathbb{P}(X=k)\mathbb{P}(Y\ge k).
\end{aligned}}
$$

### Q2

#### Solution

Comme $Z$ a même loi que $X$, on a $T_Z(k)=T_X(k)$. Or $X\le_{\mathrm{st}}Y$ implique $T_X(k)\le T_Y(k)$. Les coefficients de la somme de la Q1 étant positifs ou nuls,

$$
\boxed{\begin{aligned}
\mathbb{P}(X\le Y)
&\ge\sum_{k=0}^{+\infty}p_X(k)T_Z(k)\\
&=\sum_{k=0}^{+\infty}\mathbb{P}(X=k)\mathbb{P}(Z\ge k).
\end{aligned}}
$$

### Q3

#### Solution

On applique la décomposition de la Q1 à $X$ et $Z$, qui sont indépendantes. On obtient

$$
\boxed{\begin{aligned}
\mathbb{P}(Z\ge X)
&=\sum_{k=0}^{+\infty}\mathbb{P}(\{X=k\}\cap\{Z\ge k\})\\
&=\sum_{k=0}^{+\infty}\mathbb{P}(X=k)\mathbb{P}(Z\ge k).
\end{aligned}}
$$

### Q4

#### Solution

Il existe $k$ tel que $\mathbb{P}(X=k)>0$ puisque la somme de ces masses vaut $1$. Par indépendance et identité des lois,

$$
\boxed{\mathbb{P}(Z=X)\ge p_X(k)^2>0.}
$$

### Q5

#### Solution

Pour tous $i,j$, la probabilité de $\{X=i,Z=j\}$ vaut $\mathbb{P}(X=i)\mathbb{P}(X=j)$, expression symétrique en $i,j$. Ainsi $\mathbb{P}(Z\ge X)=\mathbb{P}(X\ge Z)$. La réunion de ces deux événements est certaine et leur intersection est $\{Z=X\}$. Par la Q4,

$$
\boxed{\begin{aligned}
\mathbb{P}(Z\ge X)&=\frac{1+\mathbb{P}(Z=X)}{2}\\
&>\frac12.
\end{aligned}}
$$

### Q6

#### Solution

Les Q2 et Q3 donnent $\mathbb{P}(X\le Y)\ge\mathbb{P}(Z\ge X)$. Par la Q5,

$$
\boxed{\mathbb{P}(X\le Y)>\frac12.}
$$

## Exercice 4

### Q1

#### Solution

Posons $\sigma(j)=n+1-j$. On note $E_{i,j}$ la matrice dont le seul coefficient non nul vaut $1$ en position $(i,j)$. Par définition,

$$
A(\lambda)=\sum_{j=1}^n\lambda_j E_{\sigma(j),j}.
$$

Comme les $\lambda_j$ sont arbitraires, $\mathcal E_n$ est l’espace engendré par ces matrices, donc un **sous-espace vectoriel** de $\mathcal M_n(\mathbb R)$. La décomposition est unique par lecture de chaque case $(\sigma(j),j)$. Une base est donc

$$
\boxed{\big(E_{\sigma(j),j}\big)_{1\le j\le n}}.
$$

### Q2 (a)

#### Solution

La matrice $A(1,1)$ échange les deux coordonnées. Les vecteurs $(1,1)$ et $(1,-1)$ sont donc propres pour les valeurs $1$ et $-1$ respectivement. Ils forment une base de $\mathbb R^2$, car ils ne sont pas colinéaires. Ainsi,

$$
\boxed{\operatorname{Sp}_{\mathbb R} A(1,1)=\{-1,1\}}.
$$

### Q2 (b)

#### Solution

La matrice $A(1,-1)$ envoie $(x,y)$ sur $(-y,x)$. Son carré vaut donc $-I_2$.

Pour un vecteur propre non nul $v$ de valeur propre réelle $r$, on aurait $r^2v=-v$, ce qui imposerait $r^2=-1$. Ainsi,

$$
\boxed{\operatorname{Sp}_{\mathbb R} A(1,-1)=\varnothing}.
$$

### Q2 (c)

#### Solution

**Non.** La matrice $A(0,1)$ appartient à $\mathcal E_2$ et annule le vecteur $(1,0)$. Elle n’est donc pas inversible.

### Q2 (d)

#### Solution

**Non.** D’après la question 2 (b), $A(1,-1)$ ne possède aucun vecteur propre réel. Il est donc impossible de former une base de $\mathbb R^2$ constituée de ses vecteurs propres.

### Q2 (e)

#### Solution

Posons $B=A(\lambda_1,\lambda_2)$ et $p=\lambda_1\lambda_2$. On a

$$
\begin{aligned}
B&=\begin{pmatrix}0&\lambda_2\\ \lambda_1&0\end{pmatrix},\\
B^2&=pI_2.
\end{aligned}
$$

Toute valeur propre réelle $r$ vérifie donc $r^2=p$. Si $p>0$, pour chaque racine $r$ le vecteur $(\lambda_2,r)$ est non nul et

$$
\begin{aligned}
B\begin{pmatrix}\lambda_2\\r\end{pmatrix}
&=\begin{pmatrix}r\lambda_2\\p\end{pmatrix}\\
&=r\begin{pmatrix}\lambda_2\\r\end{pmatrix}.
\end{aligned}
$$

Si $p=0$, au moins une colonne est nulle, donc $0$ est valeur propre. Si $p<0$, l’équation n’a aucune solution réelle. On obtient

$$
\boxed{\operatorname{Sp}_{\mathbb R} B=
\begin{cases}
\{-\sqrt p,\sqrt p\}&\text{si }p>0,\\
\{0\}&\text{si }p=0,\\
\varnothing&\text{si }p<0.
\end{cases}}
$$

Le nombre de valeurs propres réelles distinctes est donc respectivement **2, 1 ou 0**.

### Q2 (f)

#### Solution

D’après la question 2 (e), $0$ est l’unique valeur propre de $A(0,\lambda)$. Si cette matrice est diagonalisable, elle est semblable à la matrice nulle, donc elle est nulle. Réciproquement, la matrice nulle est diagonale. La condition cherchée est

$$
\boxed{\lambda=0}.
$$

### Q2 (g)

#### Solution

La loi géométrique de paramètre $p$ est portée par $\mathbb N^*$. Ainsi $XY>0$ presque sûrement. D’après la question 2 (e), $A(Y,X)$ possède alors deux valeurs propres réelles distinctes et est donc diagonalisable en dimension deux. Ainsi,

$$
\boxed{\mathbb P(A\text{ est diagonalisable sur }\mathbb R)=1}.
$$

### Q2 (h)

#### Solution

Si $X$ et $Y$ sont strictement positifs, la question 2 (e) donne deux valeurs propres distinctes. Si les deux sont nuls, la matrice est nulle. Si un seul est nul, la matrice est non nulle et a pour unique valeur propre $0$. Le raisonnement de la question 2 (f) exclut alors la diagonalisabilité.

Les deux cas favorables sont disjoints. Chaque variable vaut $0$ avec probabilité $e^{-\alpha}$. Par indépendance,

$$
\boxed{\mathbb P(A\text{ est diagonalisable sur }\mathbb R)
=(1-e^{-\alpha})^2+e^{-2\alpha}}.
$$

### Q3 (a)

#### Solution

Notons $J=A(1,1,1)$. Cette matrice envoie $(x,y,z)$ sur $(z,y,x)$, d’où $J^2=I_3$. **Elle est inversible** et

$$
\boxed{J^{-1}=J}.
$$

### Q3 (b)

#### Solution

Avec $e_1,e_2,e_3$ les colonnes de $I_3$, on a

$$
\begin{aligned}
J(e_1+e_3)&=e_1+e_3,\\
J(e_1-e_3)&=-(e_1-e_3).
\end{aligned}
$$

Ces deux vecteurs étant non nuls, **$1$ et $-1$ sont valeurs propres de $J$**.

### Q3 (c)

#### Solution

Pour tout vecteur propre $v$ associé à $r$, la question 3 (a) donne $r^2v=v$. Ainsi $r^2=1$, et la question 3 (b) prouve que les deux possibilités sont réalisées. Donc

$$
\boxed{\operatorname{Sp}_{\mathbb R}J=\{-1,1\}}.
$$

### Q3 (d)

#### Solution

On a $Je_2=e_2$. Les deux vecteurs de la question 3 (b) sont orthogonaux à $e_2$ et leur produit scalaire mutuel vaut $1-1=0$. Ils sont tous deux de norme $\sqrt 2$. Après normalisation, on obtient

$$
\boxed{\left(
\frac{e_1+e_3}{\sqrt 2},\ e_2,\ \frac{e_1-e_3}{\sqrt 2}
\right)}.
$$

Cette famille orthonormée de trois colonnes propres est une base de $\mathcal M_{3,1}(\mathbb R)$, de dimension trois.

### Q3 (e)

#### Solution

La question 3 (d) donne une base de vecteurs propres de $J$. Ainsi **$A(1,1,1)$ est diagonalisable sur $\mathbb R$**.

En revanche, $C=A(1,0,0)$ envoie $e_1$ sur $e_3$ et annule $e_2$ et $e_3$.

Donc $C^2=0$ et toute valeur propre de $C$ est nulle. Comme $C$ n’est pas nulle, **$A(1,0,0)$ n’est pas diagonalisable**, par le même argument qu’en 2 (f).

### Q4 (a)

#### Solution

Revenons au cas général. La colonne $j$ de $A(\lambda)$ est $\lambda_j e_{\sigma(j)}$, où $\sigma(j)=n+1-j$. Comme $\sigma(\sigma(j))=j$, on obtient

$$
\begin{aligned}
A(\lambda)A(\mu)e_j
&=\mu_j A(\lambda)e_{\sigma(j)}\\
&=\mu_j\lambda_{\sigma(j)}e_j.
\end{aligned}
$$

Ainsi,

$$
\boxed{A(\lambda)A(\mu)
=\operatorname{diag}(\lambda_n\mu_1,\lambda_{n-1}\mu_2,\ldots,\lambda_1\mu_n)}.
$$

### Q4 (b)

#### Solution

Si $\lambda_j=0$, la colonne $j$ est nulle et la matrice n’est pas inversible. Si tous les $\lambda_j$ sont non nuls, posons $\mu_j=1/\lambda_{\sigma(j)}$. Par la question 4 (a), les produits dans les deux ordres valent $I_n$. Par conséquent,

$$
\boxed{A(\lambda)\text{ est inversible}
\iff \forall j\in\{1,\ldots,n\},\ \lambda_j\ne 0}.
$$

Dans ce cas,

$$
\boxed{A(\lambda)^{-1}=A\left(\frac1{\lambda_n},\ldots,\frac1{\lambda_1}\right)}.
$$

### Q5 (a)

#### Solution

Comme espace engendré, $F_k$ est un sous-espace vectoriel de $\mathbb R^n$. La lecture des colonnes donne

$$
\begin{aligned}
f_\lambda(e_k)&=\lambda_k e_{\sigma(k)},\\
f_\lambda(e_{\sigma(k)})&=\lambda_{\sigma(k)}e_k.
\end{aligned}
$$

Les images des générateurs appartiennent à $F_k$. Par linéarité, **$F_k$ est stable par $f_\lambda$**. Deux vecteurs distincts de la base canonique sont libres et $k=\sigma(k)$ équivaut à $2k=n+1$. D’où

$$
\boxed{\dim F_k=
\begin{cases}
1&\text{si }2k=n+1,\\
2&\text{sinon}.
\end{cases}}
$$

### Q5 (b)

#### Solution

Posons $m=\lfloor n/2\rfloor$. Prenons successivement les couples $(e_k,e_{n+1-k})$ pour $k$ allant de $1$ à $m$.

Si $n$ est impair, ajoutons $e_{m+1}$ à la fin. On obtient **une base de $\mathbb R^n$** car chaque vecteur canonique apparaît exactement une fois.

D’après la question 5 (a), la matrice sur chaque paire ordonnée est

$$
\begin{aligned}
B_k&=\begin{pmatrix}0&\lambda_{n+1-k}\\\lambda_k&0\end{pmatrix}\\
&=A(\lambda_k,\lambda_{n+1-k}).
\end{aligned}
$$

Pour $n=2m+1$, on a aussi $f_\lambda(e_{m+1})=\lambda_{m+1}e_{m+1}$. Par stabilité, la matrice dans la base construite est donc diagonale par blocs et vaut

$$
\boxed{
\begin{cases}
\operatorname{diag}(B_1,\ldots,B_m)&\text{si }n=2m,\\
\operatorname{diag}(B_1,\ldots,B_m,\lambda_{m+1})&\text{si }n=2m+1.
\end{cases}}
$$

### Q5 (c)

#### Solution

Ici $\lambda_j=j$. Pour $1\le k\le m$, le produit $k(n+1-k)$ est strictement positif. D’après la question 2 (e), chaque bloc $B_k$ a deux valeurs propres réelles distinctes et admet donc une base de vecteurs propres dans $F_k$.

Pour $n=2m+1$, le vecteur central $e_{m+1}$ est propre pour la valeur $m+1$.

Remplacer chaque paire de la base de la question 5 (b) par une base propre du même plan fournit une base propre de $\mathbb R^n$. Ainsi **$A(1,2,\ldots,n)$ est diagonalisable sur $\mathbb R$**. En posant

$$
S=\big\{\pm\sqrt{k(n+1-k)}\mid k\in\{1,\ldots,m\}\big\},
$$

on obtient l’ensemble des valeurs propres

$$
\boxed{\operatorname{Sp}_{\mathbb R} A(1,2,\ldots,n)=
\begin{cases}
S&\text{si }n=2m,\\
S\cup\{m+1\}&\text{si }n=2m+1.
\end{cases}}
$$

## Bilan

Dans l’exercice 1, la variable $Y$ admet une densité qui tend vers l’infini à droite de $2$. La somme de la série de l’exercice 2 vaut $\frac{\pi}{2}\ln 2$.

Dans l’exercice 3, pour des variables indépendantes à valeurs dans $\mathbb N$, l’ordre $X\le_{\mathrm{st}}Y$ entraîne $\mathbb P(X\le Y)>1/2$. Dans l’exercice 4, la décomposition en blocs donne une base propre réelle de $A(1,2,\ldots,n)$ pour tout $n\ge2$.

# BCE ECS — Mathématiques S (ESSEC-HEC) 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Opus 5.5 | max · standard | 18/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/84311d169c02504c70a21299a8396c07c953d8b4#diff-81d5560e653aa99cb2dbe57ff1113d317f2a965491920054db646ac28c2b5915) |

## Présentation du sujet

Épreuve de mathématiques de l'option scientifique (conception HEC Paris – ESSEC BS), sujet daté du
mardi 28 avril 2020, 4 heures, sans calculatrice ni document. Un problème de dix-huit questions en
quatre parties largement indépendantes, autour d'équations qui décrivent des processus d'imitation :
résolution de l'équation différentielle scalaire $f'=rf^2(1-f)$ (partie I), étude d'une fonction $K$
de deux variables (partie II), divergence de Kullback entre deux probabilités sur $\mathbb{N}$
(partie III), comportement en $+\infty$ des solutions d'un système différentiel de $\mathbb{R}^n$
(partie IV).

## Partie I — Résolution d'une équation différentielle scalaire

### Question 1

**a)** Quand $t\to0^+$, $\frac{t}{1-t}\to0$ et $-\frac1t\to-\infty$, donc $e^{-1/t}\to0$. Par
produit, $u(t)\to0$ : **la limite à droite de $u$ en $0$ est nulle.**

Quand $t\to0^-$, posons $s=-\frac1t$, qui tend vers $+\infty$. Alors $t\,e^{-1/t}=-\frac{e^s}{s}$
tend vers $-\infty$ par croissances comparées, et $\frac{1}{1-t}\to1$. Donc

$$
\boxed{\lim_{t\to0^-}u(t)=-\infty}
$$

**b)** $u$ est dérivable sur $\mathbb{R}\setminus\{0,1\}$ comme produit de fonctions dérivables, avec
$\left(\frac{t}{1-t}\right)'=\frac{1}{(1-t)^2}$ et $\left(e^{-1/t}\right)'=\frac{1}{t^2}\,e^{-1/t}$.
Ainsi

$$
\begin{aligned}
u'(t)&=\left(\frac{1}{(1-t)^2}+\frac{t}{1-t}\cdot\frac{1}{t^2}\right)e^{-1/t}\\
&=\frac{t+(1-t)}{t(1-t)^2}\,e^{-1/t}\\
&=\frac{1}{t(1-t)^2}\,e^{-1/t}
\end{aligned}
$$

Le polynôme cherché est

$$
\boxed{P(t)=t(1-t)^2}
$$

soit $P(t)=t^3-2t^2+t$.

**c)** Pour $t\notin\{0,1\}$, $(1-t)^2>0$ et $e^{-1/t}>0$ : $u'(t)$ est du signe de $t$.

Limites. En $-\infty$ et en $+\infty$, $\frac{t}{1-t}\to-1$ et $e^{-1/t}\to1$, donc $u(t)\to-1$. En
$1^-$, $\frac{t}{1-t}\to+\infty$ et $e^{-1/t}\to e^{-1}>0$, donc $u(t)\to+\infty$ ; en $1^+$,
$\frac{t}{1-t}\to-\infty$, donc $u(t)\to-\infty$. Les limites en $0$ sont celles de a).

| | $]-\infty,0[$ | $]0,1[$ | $]1,+\infty[$ |
|---|---|---|---|
| signe de $u'$ | $-$ | $+$ | $+$ |
| variations | strictement décroissante, de $-1$ à $-\infty$ | strictement croissante, de $0$ à $+\infty$ | strictement croissante, de $-\infty$ à $-1$ |

**Allure de la courbe.** Elle a trois branches.

- Sur $]-\infty,0[$, la courbe part de l'asymptote horizontale $y=-1$ en $-\infty$, en restant
  au-dessous (puisque $u$ décroît à partir de $-1$), et descend vers $-\infty$ le long de l'asymptote
  verticale $t=0$.
- Sur $]0,1[$, $u>0$. La courbe part de l'origine (point limite) avec une tangente horizontale, car
  $u'(t)=\frac{1}{(1-t)^2}\cdot\frac{e^{-1/t}}{t}\to0$ quand $t\to0^+$ (croissances comparées). Elle
  reste très plate près de $0$, passe par le point $\left(\frac12,e^{-2}\right)$, avec
  $e^{-2}\approx0{,}14$, puis monte vers $+\infty$ le long de l'asymptote verticale $t=1$.
- Sur $]1,+\infty[$, la courbe remonte de $-\infty$ (asymptote $t=1$) vers l'asymptote horizontale
  $y=-1$, en restant au-dessous.

### Question 2

**a)** Sur $]0,1[$, $\varphi=u$ est continue et strictement croissante (question 1c). En $0$,
$\lim_{t\to0^+}\varphi(t)=0=\varphi(0)$ (question 1a) : $\varphi$ est continue sur $[0,1[$. De plus
$\varphi(t)=\frac{t}{1-t}\,e^{-1/t}>0=\varphi(0)$ pour $t\in]0,1[$, donc $\varphi$ est strictement
croissante sur $[0,1[$. Enfin $\varphi(t)\to+\infty$ quand $t\to1^-$. D'après le théorème de la
bijection, **$\varphi$ est une bijection de $[0,1[$ sur $[0,+\infty[=\mathbb{R}_+$**, et
$\varphi^{-1}$ est continue et strictement croissante sur $\mathbb{R}_+$.

**b)** Sur $]0,1[$, $\varphi$ coïncide avec $u$, de classe $C^1$. En $0$, pour $t\in]0,1[$ :

$$
\frac{\varphi(t)-\varphi(0)}{t-0}=\frac{e^{-1/t}}{1-t}
$$

qui tend vers $0$ quand $t\to0^+$ : $\varphi$ est dérivable (à droite) en $0$ et $\varphi'(0)=0$.
Enfin, en posant $s=\frac1t$, qui tend vers $+\infty$ quand $t\to0^+$ :

$$
\varphi'(t)=\frac{1}{(1-t)^2}\,s\,e^{-s}
$$

qui tend vers $0=\varphi'(0)$ par croissances comparées. **$\varphi$ est de classe $C^1$ sur
$[0,1[$**, avec $\varphi'(0)=0$.

**c)** Sur $]0,+\infty[$, $\varphi^{-1}$ est la réciproque de la bijection $u$ de $]0,1[$ sur
$]0,+\infty[$, de classe $C^1$ et dont la dérivée $u'$ ne s'annule pas : $\varphi^{-1}$ est de classe
$C^1$ sur $]0,+\infty[$, avec

$$
(\varphi^{-1})'(y)=\frac{1}{u'\big(\varphi^{-1}(y)\big)}
$$

En $0$ : pour $y>0$, posons $t=\varphi^{-1}(y)\in]0,1[$ ; par continuité de $\varphi^{-1}$, $t\to0^+$
quand $y\to0^+$. Alors

$$
\begin{aligned}
\frac{\varphi^{-1}(y)-\varphi^{-1}(0)}{y-0}&=\frac{t}{\varphi(t)}\\
&=(1-t)\,e^{1/t}
\end{aligned}
$$

qui tend vers $+\infty$. **$\varphi^{-1}$ n'est pas dérivable en $0$ (tangente verticale à
l'origine) : elle n'est pas de classe $C^1$ sur $\mathbb{R}_+$**, seulement sur $\mathbb{R}_+^*$.

**d)** La courbe de $\varphi^{-1}$ est la symétrique de celle de $\varphi$ par rapport à la droite
d'équation $y=x$ : il suffit de tracer les points $\big(\varphi(t),t\big)$ pour $t$ décrivant une
subdivision de $[0\,;\,0{,}95]$.

```scilab
function y = phi(t)
    if t == 0 then
        y = 0;
    else
        y = t / (1 - t) * exp(-1 / t);
    end
endfunction

t = linspace(0, 0.95, 500);
y = zeros(1, 500);
for k = 1:500
    y(k) = phi(t(k));
end
plot2d(y, t)   // points (phi(t), t) : courbe de la réciproque de phi
```

### Question 3

**a)** Soit $f$ de classe $C^1$ sur $\mathbb{R}$ à valeurs dans $]0,1[$. Sur $]0,1[$, $\varphi=u$ est
de classe $C^1$ et à valeurs dans $]0,+\infty[$, où $\ln$ est de classe $C^1$. Par composition,
**$\ln\circ\varphi\circ f=\ln\circ u\circ f$ est de classe $C^1$ sur $\mathbb{R}$**. Pour
$x\in]0,1[$ :

$$
\begin{aligned}
\frac{u'(x)}{u(x)}&=\frac{e^{-1/x}}{x(1-x)^2}\cdot\frac{1-x}{x\,e^{-1/x}}\\
&=\frac{1}{x^2(1-x)}
\end{aligned}
$$

donc, par dérivation d'une composée :

$$
\boxed{(\ln\circ\varphi\circ f)'(t)=\frac{f'(t)}{f(t)^2\big(1-f(t)\big)}}
$$

**b)** *Unicité.* Soit $f$ dérivable sur $\mathbb{R}$, à valeurs dans $]0,1[$, vérifiant (1) et
$f(0)=a$. Comme $f$ est continue, $f'=rf^2(1-f)$ est continue : $f$ est de classe $C^1$. D'après a)
et (1), $(\ln\circ\varphi\circ f)'(t)=r$ pour tout réel $t$. La fonction
$t\mapsto\ln\varphi\big(f(t)\big)-rt$ a une dérivée nulle sur l'intervalle $\mathbb{R}$ : elle est
constante, égale à sa valeur en $0$. Ainsi

$$
\ln\varphi\big(f(t)\big)=\ln\varphi(a)+rt
$$

soit $\varphi\big(f(t)\big)=\varphi(a)\,e^{rt}$. Comme $\varphi$ est une bijection de $[0,1[$ sur
$\mathbb{R}_+$ et que $\varphi(a)e^{rt}\in\mathbb{R}_+$, il vient
$f(t)=\varphi^{-1}\big(\varphi(a)e^{rt}\big)=f_a(t)$.

*Existence.* Comme $\varphi(a)>0$, on a $\varphi(a)e^{rt}>0$, donc
$f_a(t)\in\varphi^{-1}\big(]0,+\infty[\big)=]0,1[$. De plus $f_a(0)=a$, et $f_a$ est de classe $C^1$
sur $\mathbb{R}$ comme composée, puisque $\varphi^{-1}$ est de classe $C^1$ sur $]0,+\infty[$
(question 2c). Enfin $\ln\varphi\big(f_a(t)\big)=\ln\varphi(a)+rt$ ; en dérivant à l'aide de a) :

$$
\frac{f_a'(t)}{f_a(t)^2\big(1-f_a(t)\big)}=r
$$

donc $f_a$ vérifie (1). **L'unique fonction dérivable sur $\mathbb{R}$, à valeurs dans $]0,1[$,
vérifiant (1) et $f(0)=a$, est $f_a$.**

### Question 4

**a)** Pour tout réel $t$, $f_a(t)\in]0,1[$ et $r>0$, donc $f_a'(t)=r\,f_a(t)^2\big(1-f_a(t)\big)>0$ :
**$f_a$ est strictement croissante.**

Quand $t\to-\infty$, $\varphi(a)e^{rt}\to0$ car $r>0$ ; par continuité de $\varphi^{-1}$ en $0$,
$f_a(t)\to\varphi^{-1}(0)=0$.

Quand $t\to+\infty$, $\varphi(a)e^{rt}\to+\infty$. Or $\varphi^{-1}$, croissante et majorée par $1$,
admet en $+\infty$ une limite $L\leqslant1$, et $\varphi^{-1}(y)\leqslant L$ pour tout $y\geqslant0$.
Si l'on avait $L<1$, on aurait $y=\varphi\big(\varphi^{-1}(y)\big)\leqslant\varphi(L)$ pour tout
$y\geqslant0$, ce qui est absurde. Donc $L=1$, et

$$
\boxed{\begin{aligned}
\lim_{t\to-\infty}f_a(t)&=0\\
\lim_{t\to+\infty}f_a(t)&=1
\end{aligned}}
$$

**b)** $f_a'=r\big(f_a^2-f_a^3\big)$ est dérivable, comme composée de $f_a$ (de classe $C^1$) par une
fonction polynomiale, et

$$
\boxed{f_a''=r\,f_a\,(2-3f_a)\,f_a'}
$$

Comme $r>0$, $f_a>0$ et $f_a'>0$, $f_a''(t)$ est du signe de $2-3f_a(t)$. D'après a), $f_a$ est
continue, strictement croissante, de limites $0$ et $1$ : c'est une bijection de $\mathbb{R}$ sur
$]0,1[$. Il existe donc un unique réel $t_a$ tel que $f_a(t_a)=\frac23$, et l'on a $f_a''>0$ sur
$]-\infty,t_a[$ et $f_a''<0$ sur $]t_a,+\infty[$. La dérivée seconde s'annule en changeant de signe
en $t_a$, et seulement là : **la courbe de $f_a$ admet un unique point d'inflexion,
$M_a=\left(t_a,\frac23\right)$.**

**c)** Comme $\varphi\left(\frac23\right)=\frac{2/3}{1/3}\,e^{-3/2}=2e^{-3/2}$, l'égalité
$f_a(t_a)=\frac23$ équivaut à $\varphi(a)e^{rt_a}=2e^{-3/2}$, soit

$$
t_a=\frac1r\ln\left(\frac{2e^{-3/2}}{\varphi(a)}\right)
$$

Quand $a$ décrit $]0,1[$, $\varphi(a)$ décrit $]0,+\infty[$ (question 2a), et
$s\mapsto\frac1r\ln\frac{2e^{-3/2}}{s}$ est une bijection de $]0,+\infty[$ sur $\mathbb{R}$ : $t_a$
décrit $\mathbb{R}$. **L'ensemble des points d'inflexion est la droite d'équation $y=\frac23$ tout
entière.**

En $M_a$, la pente de la tangente vaut

$$
\begin{aligned}
f_a'(t_a)&=r\left(\frac23\right)^2\left(1-\frac23\right)\\
&=\frac{4r}{27}
\end{aligned}
$$

Elle ne dépend pas de $a$ : **les tangentes aux points d'inflexion sont toutes parallèles, de pente
$\frac{4r}{27}$**, qui est la plus grande valeur de $f_a'$ (car $f_a''$ passe en $t_a$ du positif au
négatif). C'est cohérent avec la relation $f_a(t)=f_{2/3}(t-t_a)$ : les courbes se déduisent les unes
des autres par des translations parallèles à l'axe des abscisses.

## Partie II — Étude d'une fonction de deux variables

### Question 5

**a)** Sur l'ouvert $]0,1[\times]0,1[$, les fonctions polynomiales $(x,y)\mapsto x$, $y$, $1-x$ et
$1-y$ sont de classe $C^2$ et à valeurs dans $]0,+\infty[$, où $\ln$ est de classe $C^2$ : leurs
composées par $\ln$ sont de classe $C^2$. Comme

$$
K(x,y)=x\ln x-x\ln y+(1-x)\ln(1-x)-(1-x)\ln(1-y)
$$

$K$ est une somme de produits de fonctions de classe $C^2$ : **$K$ est de classe $C^2$ sur
$]0,1[\times]0,1[$.**

**b)** On dérive par rapport à $y$ :

$$
\begin{aligned}
\partial_2(K)(x,y)&=-\frac{x}{y}+\frac{1-x}{1-y}\\
&=\frac{-x(1-y)+y(1-x)}{y(1-y)}
\end{aligned}
$$

$$
\boxed{\partial_2(K)(x,y)=\frac{y-x}{y(1-y)}}
$$

**c)** Comme $y(1-y)>0$, $\partial_2(K)(x,y)$ est du signe de $y-x$. À $x$ fixé, la fonction
$y\mapsto K(x,y)$ est donc strictement décroissante sur $]0,x]$ et strictement croissante sur
$[x,1[$ : son minimum est atteint en $y=x$ et vaut $K(x,x)=x\ln1+(1-x)\ln1=0$. Ainsi
$K(x,y)\geqslant0$ pour tout $(x,y)$, avec égalité si et seulement si $y=x$. **$K$ admet un minimum
global, égal à $0$, atteint exactement aux points $(x,x)$.**

**d)** Pour $x=\frac12$ et $y\in]0,1[$ :

$$
K\left(\frac12,y\right)=-\frac12\ln\big(4y(1-y)\big)
$$

qui tend vers $+\infty$ quand $y\to0^+$. **$K$ n'est pas majorée.**

### Question 6

**a)** En dérivant par rapport à $x$ :

$$
\partial_1(K)(x,y)=\ln\frac{x}{y}-\ln\frac{1-x}{1-y}
$$

car les termes $+1$ et $-1$ issus de $x\ln x$ et de $(1-x)\ln(1-x)$ se compensent. On dérive encore
$\partial_1(K)$ par rapport à $x$, puis $\partial_2(K)=-\frac{x}{y}+\frac{1-x}{1-y}$ par rapport à
$x$ et à $y$ ; d'après le théorème de Schwarz, $\partial_{2,1}(K)=\partial_{1,2}(K)$.

$$
\begin{aligned}
\partial_{1,1}(K)(x,y)&=\frac1x+\frac{1}{1-x}\\
&=\frac{1}{x(1-x)}\\
\partial_{1,2}(K)(x,y)&=-\frac1y-\frac{1}{1-y}\\
&=-\frac{1}{y(1-y)}\\
\partial_{2,2}(K)(x,y)&=\frac{x}{y^2}+\frac{1-x}{(1-y)^2}
\end{aligned}
$$

**b)** La forme quadratique associée à la hessienne est

$$
q_{(x,y)}(h_1,h_2)=\partial_{1,1}(K)(x,y)\,h_1^2+2\,\partial_{1,2}(K)(x,y)\,h_1h_2+\partial_{2,2}(K)(x,y)\,h_2^2
$$

donc $q_{(x,y)}(1,0)=\partial_{1,1}(K)(x,y)=\frac{1}{x(1-x)}$. Or
$x(1-x)=\frac14-\left(x-\frac12\right)^2$, donc $0<x(1-x)\leqslant\frac14$, et

$$
\boxed{q_{(x,y)}(1,0)\geqslant4}
$$

### Question 7

**a)** On a $z+tw=\big(y+t(x-y),\,y\big)$, et pour $t\in[0,1]$, le réel $y+t(x-y)=(1-t)y+tx$ est
compris entre $x$ et $y$, donc dans $]0,1[$. Notons $k:s\mapsto K(s,y)$, de classe $C^2$ sur $]0,1[$,
avec $k'(s)=\partial_1(K)(s,y)$ et $k''(s)=\partial_{1,1}(K)(s,y)$. La fonction
$g:t\mapsto K(z+tw)=k\big(y+t(x-y)\big)$ est de classe $C^2$ sur $[0,1]$ et

$$
\begin{aligned}
g'(t)&=(x-y)\,\partial_1(K)(z+tw)\\
g''(t)&=(x-y)^2\,\partial_{1,1}(K)(z+tw)
\end{aligned}
$$

Comme la seconde coordonnée de $w$ est nulle, $q_{z+tw}(w)=(x-y)^2\,\partial_{1,1}(K)(z+tw)=g''(t)$.
La formule de Taylor avec reste intégral à l'ordre $1$, appliquée à $g$ entre $0$ et $1$, donne

$$
g(1)=g(0)+g'(0)+\int_0^1(1-t)\,g''(t)\,dt
$$

Or $g(1)=K(x,y)$, $g(0)=K(y,y)=0$ et $g'(0)=(x-y)\,\partial_1(K)(y,y)=0$, car
$\partial_1(K)(y,y)=\ln1-\ln1=0$ (question 6a). Donc

$$
\boxed{K(x,y)=\int_0^1(1-t)\,q_{z+tw}(w)\,dt}
$$

**b)** Comme $w=(x-y)\cdot(1,0)$, l'homogénéité de la forme quadratique et la question 6b donnent,
pour $t\in[0,1]$ :

$$
\begin{aligned}
q_{z+tw}(w)&=(x-y)^2\,q_{z+tw}(1,0)\\
&\geqslant4(x-y)^2
\end{aligned}
$$

Comme $1-t\geqslant0$ sur $[0,1]$, la croissance de l'intégrale (bornes dans l'ordre croissant)
donne

$$
\begin{aligned}
K(x,y)&\geqslant4(x-y)^2\int_0^1(1-t)\,dt\\
&=2(x-y)^2
\end{aligned}
$$

ce qui est l'inégalité (6).

### Question 8

**a)** On calcule $K$ sur une grille de $]0,1[^2$ qui évite les bords, puis on trace la surface.

```scilab
function z = K(x, y)
    z = x * log(x / y) + (1 - x) * log((1 - x) / (1 - y));
endfunction

x = linspace(0.01, 0.99, 50);   // K n'est définie que sur ]0,1[ x ]0,1[
y = linspace(0.01, 0.99, 50);
Z = zeros(50, 50);
for i = 1:50
    for j = 1:50
        Z(i, j) = K(x(i), y(j));
    end
end
plot3d(x, y, Z)   // surface d'équation z = K(x, y)
```

**b)** Pour $(x,y)\in]0,1[\times]0,1[$, le point $(1-x,1-y)$ est encore dans $]0,1[\times]0,1[$, et

$$
\begin{aligned}
K(1-x,1-y)&=(1-x)\ln\frac{1-x}{1-y}+x\ln\frac{x}{y}\\
&=K(x,y)
\end{aligned}
$$

La symétrie centrale $\sigma:(x,y)\mapsto(1-x,1-y)$, de centre $\left(\frac12,\frac12\right)$, laisse
donc $K$ invariante : si $K(x,y)=c$, alors $K\big(\sigma(x,y)\big)=c$. Chaque ligne de niveau
$\{K=c\}$ est ainsi globalement invariante par $\sigma$ : **le point $\left(\frac12,\frac12\right)$
est centre de symétrie de chaque ligne de niveau.** Pour $c>0$, la ligne de niveau évite la
diagonale, où $K$ est nulle, et $\sigma$ échange sa partie située au-dessus de la diagonale ($y>x$)
et sa partie située au-dessous ($y<x$).

## Partie III — Divergence de Kullback

Pour $x\in X(\mathbb{N})$, l'événement $[X=x]$ est une partie non vide de $\mathbb{N}$ ; il contient
un singleton, donc $Q^*([X=x])>0$ et $Q([X=x])>0$ : chaque terme de (7) est défini. Lorsque
$X(\mathbb{N})$, qui est au plus dénombrable, est infini, la somme (7) a un sens si la série
correspondante est absolument convergente.

### Question 9

**a)** Pour tout $k\in\mathbb{N}$, $Q^*([X=k])=e^{-\lambda^*}\frac{(\lambda^*)^k}{k!}>0$, donc
$[X=k]\neq\emptyset$. Par ailleurs $Q^*([X\in\mathbb{N}])=1$, donc $Q^*([X\notin\mathbb{N}])=0$ ;
comme toute partie non vide de $\mathbb{N}$ est de probabilité strictement positive,
$[X\notin\mathbb{N}]=\emptyset$. Ainsi $X(\mathbb{N})=\mathbb{N}$. Notons $p_k=Q^*([X=k])$ ; pour
$k\in\mathbb{N}$ :

$$
\begin{aligned}
\ln\frac{Q^*([X=k])}{Q([X=k])}&=\ln\left(\frac{e^{-\lambda^*}(\lambda^*)^k}{e^{-\lambda}\lambda^k}\right)\\
&=\lambda-\lambda^*+k\ln\frac{\lambda^*}{\lambda}
\end{aligned}
$$

Le terme général de (7) vaut donc $(\lambda-\lambda^*)\,p_k+\ln\frac{\lambda^*}{\lambda}\,k\,p_k$. Les
séries $\sum p_k$ et $\sum k\,p_k$, à termes positifs, convergent, de sommes $1$ et $\lambda^*$
(espérance de la loi de Poisson de paramètre $\lambda^*$). La série (7) est donc absolument
convergente : **$d(X)$ existe**, et

$$
\begin{aligned}
d(X)&=(\lambda-\lambda^*)+\lambda^*\ln\frac{\lambda^*}{\lambda}\\
&=-\lambda^*\ln\left(\frac{\lambda}{\lambda^*}\right)+\lambda-\lambda^*
\end{aligned}
$$

**b)** Posons $h=\frac{\lambda}{\lambda^*}$, réel strictement positif différent de $1$. Alors

$$
d(X)=\lambda^*\big(h-1-\ln h\big)
$$

La fonction $\theta:s\mapsto s-1-\ln s$ a pour dérivée $1-\frac1s$ sur $]0,+\infty[$ : elle est
strictement décroissante sur $]0,1]$ et strictement croissante sur $[1,+\infty[$, de minimum
$\theta(1)=0$. Comme $h\neq1$, $\theta(h)>0$ : **$d(X)>0$.**

Quand $\lambda\to\lambda^*$, on a $h\to1$ et, comme $\lambda-\lambda^*=\lambda^*(h-1)$ :

$$
\begin{aligned}
\frac{d(X)}{\lambda-\lambda^*}&=\frac{h-1-\ln h}{h-1}\\
&=1-\frac{\ln h}{h-1}
\end{aligned}
$$

Or $\frac{\ln h}{h-1}\to1$ quand $h\to1$ (taux d'accroissement de $\ln$ en $1$). **Donc
$d(X)=o(\lambda-\lambda^*)$ quand $\lambda\to\lambda^*$.** Plus précisément, le développement
$\ln(1+\varepsilon)=\varepsilon-\frac{\varepsilon^2}{2}+o(\varepsilon^2)$ donne
$d(X)\sim\frac{(\lambda-\lambda^*)^2}{2\lambda^*}$.

### Question 10

**a)** Les valeurs $u\in U(\Omega)$, en nombre au plus dénombrable, sont strictement positives, et
$E(U)=\sum_{u\in U(\Omega)}u\,P(U=u)$ est une somme de termes positifs. Comme
$\sum_{u\in U(\Omega)}P(U=u)=1$, il existe $u_0\in U(\Omega)$ tel que $P(U=u_0)>0$, et
$E(U)\geqslant u_0\,P(U=u_0)>0$. **$E(U)$ est strictement positive.**

**b)** $\psi$ est convexe et de classe $C^1$ sur $]0,+\infty[$ : sa courbe est au-dessus de chacune
de ses tangentes. Au point d'abscisse $E(U)>0$, cela s'écrit

$$
\boxed{\forall x>0,\quad\psi(x)-\psi\big(E(U)\big)\geqslant\psi'\big(E(U)\big)\big(x-E(U)\big)}
$$

**c)** En appliquant b) à $x=U(\omega)>0$ pour tout $\omega\in\Omega$ :

$$
\psi(U)-\psi\big(E(U)\big)\geqslant\psi'\big(E(U)\big)\big(U-E(U)\big)
$$

Les deux membres admettent une espérance, car $\psi(U)$ et $U$ en admettent une. Par croissance et
linéarité de l'espérance :

$$
\begin{aligned}
E\big(\psi(U)\big)-\psi\big(E(U)\big)&\geqslant\psi'\big(E(U)\big)\big(E(U)-E(U)\big)\\
&=0
\end{aligned}
$$

ce qui est (8).

**d)** Supposons que $d(X)$ existe et munissons $(\mathbb{N},\mathcal{P}(\mathbb{N}))$ de la
probabilité $Q^*$. Pour $x\in X(\mathbb{N})$, posons $\rho(x)=\frac{Q([X=x])}{Q^*([X=x])}>0$, et
$U=\rho(X)$ : $U$ est une variable aléatoire discrète strictement positive. D'après le théorème de
transfert, $U$ admet une espérance, car la série à termes positifs
$\sum_x\rho(x)\,Q^*([X=x])=\sum_xQ([X=x])$ converge, et $E(U)=1$ puisque les événements $[X=x]$,
$x\in X(\mathbb{N})$, forment une partition de $\mathbb{N}$.

La fonction $\psi=-\ln$ est de classe $C^1$ sur $]0,+\infty[$, et convexe puisque $\ln$ est concave.
Comme $\psi\big(\rho(x)\big)=\ln\frac{Q^*([X=x])}{Q([X=x])}$, le théorème de transfert montre que
$\psi(U)$ admet une espérance (la série (7) converge absolument) et que $E\big(\psi(U)\big)=d(X)$.
L'inégalité (8) donne alors $-\ln1\leqslant d(X)$ : **lorsqu'il existe, $d(X)\geqslant0$.**

### Question 11

Pour $x\in X(\mathbb{N})$ et $y\in Y(\mathbb{N})$, notons $p_x=Q^*([X=x])$, $q_x=Q([X=x])$,
$\alpha_y=Q^*([Y=y])$ et $\beta_y=Q([Y=y])$. Toutes les sommes sont finies.

**a)** Soit $y\in Y(\mathbb{N})$. L'événement $[Y=y]$ est la réunion disjointe des $[X=x]$ pour
$x\in g^{-1}(\{y\})$ ; il est non vide, donc $\alpha_y>0$ et $\beta_y>0$. Pour $x\in g^{-1}(\{y\})$,
on a $[X=x]\subset[Y=y]$, d'où

$$
\begin{aligned}
Q^*_{[Y=y]}([X=x])&=\frac{p_x}{\alpha_y}\\
Q_{[Y=y]}([X=x])&=\frac{q_x}{\beta_y}
\end{aligned}
$$

et donc

$$
\ln\frac{p_x}{q_x}=\ln\frac{\alpha_y}{\beta_y}+\ln\frac{Q^*_{[Y=y]}([X=x])}{Q_{[Y=y]}([X=x])}
$$

Les ensembles $g^{-1}(\{y\})$, $y\in Y(\mathbb{N})$, forment une partition de $X(\mathbb{N})$ ; on
regroupe les termes de la somme (7) :

$$
d(X)=\sum_{y\in Y(\mathbb{N})}\ \sum_{x\in g^{-1}(\{y\})}p_x\left(\ln\frac{\alpha_y}{\beta_y}+\ln\frac{Q^*_{[Y=y]}([X=x])}{Q_{[Y=y]}([X=x])}\right)
$$

Par additivité, $\sum_{x\in g^{-1}(\{y\})}p_x=\alpha_y$ : la contribution du premier logarithme est
$\sum_y\alpha_y\ln\frac{\alpha_y}{\beta_y}=d(Y)$. Dans la seconde, on écrit
$p_x=\alpha_y\,Q^*_{[Y=y]}([X=x])$. Ainsi

$$
d(X)=d(Y)+\sum_{y\in Y(\mathbb{N})}\left(Q^*([Y=y])\sum_{x\in g^{-1}(\{y\})}Q^*_{[Y=y]}([X=x])\ln\frac{Q^*_{[Y=y]}([X=x])}{Q_{[Y=y]}([X=x])}\right)
$$

**b)** Fixons $y\in Y(\mathbb{N})$ et notons, pour $x\in g^{-1}(\{y\})$,
$a_x=Q^*_{[Y=y]}([X=x])$ et $b_x=Q_{[Y=y]}([X=x])$. Ce sont des réels strictement positifs et, les
sommes portant sur $x\in g^{-1}(\{y\})$, $\sum_xa_x=\sum_xb_x=1$. Avec l'inégalité
$\ln s\leqslant s-1$ pour $s>0$ (question 9b) :

$$
\begin{aligned}
-\sum_xa_x\ln\frac{a_x}{b_x}&=\sum_xa_x\ln\frac{b_x}{a_x}\\
&\leqslant\sum_xa_x\left(\frac{b_x}{a_x}-1\right)\\
&=\sum_xb_x-\sum_xa_x\\
&=0
\end{aligned}
$$

Chaque somme intérieure de a) est donc positive ou nulle, et $Q^*([Y=y])>0$ : la somme sur $y$ est
positive ou nulle. **Ainsi $d(X)\geqslant d(Y)$.**

### Question 12

On reprend les notations $p_x=Q^*([X=x])>0$ et $q_x=Q([X=x])>0$, avec $\sum_xp_x=\sum_xq_x=1$, et
l'on note $\sigma=Q^*([X\in B])$ et $\tau=Q([X\in B])$.

**a)** *Minoration.* $B$ n'est pas vide : sinon $q_x>p_x$ pour tout $x\in X(\mathbb{N})$ et, en
sommant, $1>1$. Pour $x_0\in B$, on a donc $\sigma\geqslant p_{x_0}>0$ et $\tau\geqslant q_{x_0}>0$.

*Majoration, et une erreur d'énoncé.* Si $B=X(\mathbb{N})$, alors $q_x\leqslant p_x$ pour tout $x$
et, les deux sommes valant $1$, $q_x=p_x$ pour tout $x$ : $X$ a la même loi pour $Q^*$ et pour $Q$.
L'hypothèse $Q\neq Q^*$ n'exclut pas ce cas (par exemple si $X$ est constante) ; on a alors
$\sigma=\tau=1$, et **l'affirmation de l'énoncé est fausse dans ce cas.** Mais alors $d(X)=0$ et
$\sum_x|q_x-p_x|=0$ : l'inégalité (9) visée en c) est vraie ($0\geqslant0$). On suppose désormais
que les lois de $X$ pour $Q^*$ et pour $Q$ diffèrent. Alors $B\neq X(\mathbb{N})$, l'événement
$[X\notin B]$ est non vide, donc de probabilité strictement positive pour $Q^*$ et pour $Q$ : comme
$\sigma=1-Q^*([X\notin B])$ et $\tau=1-Q([X\notin B])$, **$\sigma$ et $\tau$ appartiennent à
$]0,1[$.**

*Égalité.* Sur $B$, $|q_x-p_x|=p_x-q_x$ ; hors de $B$, $|q_x-p_x|=q_x-p_x$. Donc

$$
\begin{aligned}
\sum_{x\in X(\mathbb{N})}|q_x-p_x|&=\sum_{x\in B}(p_x-q_x)+\sum_{x\notin B}(q_x-p_x)\\
&=(\sigma-\tau)+\big((1-\tau)-(1-\sigma)\big)\\
&=2(\sigma-\tau)
\end{aligned}
$$

et, en élevant au carré :

$$
\boxed{\left(\sum_{x\in X(\mathbb{N})}\big|Q([X=x])-Q^*([X=x])\big|\right)^2=4\big(Q([X\in B])-Q^*([X\in B])\big)^2}
$$

**b)** $Y$ ne prend que les valeurs $1$ et $0$, et les prend toutes deux, car $B$ et
$X(\mathbb{N})\setminus B$ sont non vides ; de plus $[Y=1]=[X\in B]$ et $[Y=0]=[X\notin B]$. Comme
$\sigma$ et $\tau$ sont dans $]0,1[$ (question a) :

$$
\begin{aligned}
d(Y)&=\sigma\ln\frac{\sigma}{\tau}+(1-\sigma)\ln\frac{1-\sigma}{1-\tau}\\
&=K(\sigma,\tau)
\end{aligned}
$$

soit $d(Y)=K\big(Q^*([X\in B]),Q([X\in B])\big)$.

**c)** On a $Y=g(X)$, où $g(x)=1$ si $x\in B$ et $g(x)=0$ sinon. La question 11b, puis b),
l'inégalité (6) et a) donnent

$$
\begin{aligned}
d(X)&\geqslant d(Y)\\
&=K(\sigma,\tau)\\
&\geqslant2(\sigma-\tau)^2\\
&=\frac12\left(\sum_{x\in X(\mathbb{N})}|Q([X=x])-Q^*([X=x])|\right)^2
\end{aligned}
$$

ce qui est (9). Dans le cas écarté en a), (9) s'écrit $0\geqslant0$.

## Partie IV — Trajectoires d'une équation différentielle vectorielle

On identifie un vecteur de $\mathbb{R}^n$ et la colonne de ses coordonnées dans la base canonique :
$\langle a,b\rangle={}^t\!a\,b$ et $\|a\|^2=\langle a,a\rangle$. On note $r_{i,j}$ les coefficients
de $R$.

### Question 13

**a)** $V$ est dérivable de dérivée $v$, donc $t\mapsto y(t)e^{-V(t)}$ est dérivable et

$$
\begin{aligned}
\big(y\,e^{-V}\big)'(t)&=y'(t)\,e^{-V(t)}-v(t)\,y(t)\,e^{-V(t)}\\
&=0
\end{aligned}
$$

**b)** La fonction $y\,e^{-V}$ est donc constante sur l'intervalle $\mathbb{R}$ : pour tout réel $t$,

$$
y(t)=y(0)\,e^{V(t)-V(0)}
$$

Si $y(0)=0$, **$y$ est la fonction nulle.** Si $y(0)\neq0$, comme $e^{V(t)-V(0)}>0$, **$y$ ne
s'annule pas et garde le signe de $y(0)$ sur $\mathbb{R}$.**

### Question 14

**a)** Notons $S(t)=\sum_{i=1}^nf_i(t)$ et $y=1-S$, dérivable sur $\mathbb{R}$. Par bilinéarité du
produit scalaire, et comme $\sum_{i=1}^nf_i(t)\,e_i=f(t)$ :

$$
\begin{aligned}
y'(t)&=-\sum_{i=1}^nf_i(t)\,\big\langle e_i-f(t),Rf(t)\big\rangle\\
&=-\big\langle f(t)-S(t)f(t),Rf(t)\big\rangle\\
&=-\big\langle f(t),Rf(t)\big\rangle\,y(t)
\end{aligned}
$$

La fonction $v:t\mapsto-\langle f(t),Rf(t)\rangle=-\sum_{i,j}r_{i,j}f_i(t)f_j(t)$ est continue, car
les $f_i$ sont dérivables donc continues ; elle admet une primitive $V$ sur $\mathbb{R}$, et $y'=vy$
avec $y(0)=1-\sum_{i=1}^nf_i(0)=0$. D'après 13b, $y$ est nulle :

$$
\boxed{\forall t\in\mathbb{R},\quad\sum_{i=1}^nf_i(t)=1}
$$

**b)** Soit $i\in[\![1,n]\!]$. On a $f_i'=v_i\,f_i$ avec $v_i:t\mapsto\langle e_i-f(t),Rf(t)\rangle$,
continue pour la même raison. Comme $f_i(0)>0$, la question 13b donne : **$f_i(t)>0$ pour tout réel
$t$.**

Par conséquent $f(t)\in T^*$ pour tout $t$ et, comme $n\geqslant2$,
$f_i(t)=1-\sum_{j\neq i}f_j(t)<1$ : $f(t)\in]0,1[^n$. De même $T^*\subset]0,1[^n$, de sorte que $H$
est définie sur $T^*$.

### Question 15

**a)** Fixons $t\in\mathbb{R}$. Si $f(t)=x^*$, les deux membres sont nuls, car
$H(x^*)=\sum_ix_i^*\ln1=0$. Supposons $f(t)\neq x^*$ et construisons une situation où s'applique la
question 12. Soit $X:\mathbb{N}\to\mathbb{R}$ définie par $X(k)=\min(k+1,n)$ : $X(\mathbb{N})=[\![1,n]\!]$
est fini, $[X=i]=\{i-1\}$ pour $1\leqslant i\leqslant n-1$, et
$[X=n]=\{k\in\mathbb{N},\ k\geqslant n-1\}$. On définit une probabilité $Q^*$ sur
$(\mathbb{N},\mathcal{P}(\mathbb{N}))$ par

$$
Q^*(\{k\})=\begin{cases}x_{k+1}^* & \text{si } 0\leqslant k\leqslant n-2\\ x_n^*\,2^{-(k-n+2)} & \text{si } k\geqslant n-1\end{cases}
$$

et $Q$ de la même façon en remplaçant chaque $x_i^*$ par $f_i(t)$. Ces poids sont strictement
positifs ($x^*\in T^*$ et question 14b) et de somme $1$, car
$\sum_{k\geqslant n-1}2^{-(k-n+2)}=\sum_{j\geqslant1}2^{-j}=1$ et $x^*$, $f(t)$ sont dans $T$
(question 14a). Pour tout $i\in[\![1,n]\!]$, $Q^*([X=i])=x_i^*$ et $Q([X=i])=f_i(t)$ ; comme
$f(t)\neq x^*$, on a $Q\neq Q^*$, et les lois de $X$ pour $Q^*$ et pour $Q$ diffèrent. Les hypothèses
de la partie III et des questions 11 et 12 sont donc remplies, et

$$
\begin{aligned}
d(X)&=\sum_{i=1}^nx_i^*\ln\frac{x_i^*}{f_i(t)}\\
&=H\big(f(t)\big)
\end{aligned}
$$

L'inégalité (9) donne alors

$$
\boxed{H\big(f(t)\big)\geqslant\frac12\left(\sum_{i=1}^n|f_i(t)-x_i^*|\right)^2}
$$

**b)** Les $f_i$ sont dérivables et $f_i'=\langle e_i-f,Rf\rangle f_i$ est continue (polynomiale en
$f_1,\dots,f_n$) : les $f_i$ sont de classe $C^1$, et strictement positives (question 14b). Donc
$H\circ f=\sum_{i=1}^nx_i^*\big(\ln x_i^*-\ln f_i\big)$ est de classe $C^1$ sur $\mathbb{R}$, et

$$
\begin{aligned}
(H\circ f)'(t)&=-\sum_{i=1}^nx_i^*\,\frac{f_i'(t)}{f_i(t)}\\
&=-\sum_{i=1}^nx_i^*\,\big\langle e_i-f(t),Rf(t)\big\rangle\\
&=-\Big\langle\sum_{i=1}^nx_i^*e_i-\Big(\sum_{i=1}^nx_i^*\Big)f(t),Rf(t)\Big\rangle
\end{aligned}
$$

Comme $\sum_ix_i^*e_i=x^*$ et $\sum_ix_i^*=1$ :

$$
\boxed{(H\circ f)'(t)=-\big\langle x^*-f(t),Rf(t)\big\rangle}
$$

**c)** Pour tout réel $t$, $f(t)\in T$ (question 14). Si $f(t)\neq x^*$, (12) donne
$\langle x^*-f(t),Rf(t)\rangle>0$ ; si $f(t)=x^*$, ce produit scalaire est nul. Donc
$(H\circ f)'\leqslant0$ : $H\circ f$ est décroissante sur $\mathbb{R}$. Elle est minorée par $0$
(question a). D'après le théorème de la limite monotone, **$H\circ f$ admet en $+\infty$ une limite
finie $\ell$**, et $\ell\geqslant0$.

### Question 16

Soit $x\in T^*$ ; d'après la question 14, $x\in]0,1[^n$ et $H(x)$ est défini. Pour $s>0$,
$\ln s\leqslant s-1$ (question 9b). Avec $s=\frac{x_i^*}{x_i}$, en multipliant par $x_i^*>0$ et en
sommant :

$$
\begin{aligned}
H(x)&=\sum_{i=1}^nx_i^*\ln\frac{x_i^*}{x_i}\\
&\leqslant\sum_{i=1}^nx_i^*\left(\frac{x_i^*}{x_i}-1\right)\\
&=\sum_{i=1}^n\frac{x_i^*}{x_i}\,(x_i^*-x_i)
\end{aligned}
$$

Soit $m=\min\{x_1,\dots,x_n\}>0$. L'inégalité de Cauchy-Schwarz dans $\mathbb{R}^n$ donne

$$
\sum_{i=1}^n\frac{x_i^*}{x_i}\,(x_i^*-x_i)\leqslant\left(\sum_{i=1}^n\frac{(x_i^*)^2}{x_i^2}\right)^{1/2}\left(\sum_{i=1}^n(x_i-x_i^*)^2\right)^{1/2}
$$

Comme $x_i\geqslant m$ et $0<x_i^*\leqslant1$, donc $(x_i^*)^2\leqslant x_i^*$ :

$$
\begin{aligned}
\sum_{i=1}^n\frac{(x_i^*)^2}{x_i^2}&\leqslant\frac{1}{m^2}\sum_{i=1}^nx_i^*\\
&=\frac{1}{m^2}
\end{aligned}
$$

d'où

$$
\boxed{H(x)\leqslant\sum_{i=1}^n\frac{x_i^*}{x_i}\,(x_i^*-x_i)\leqslant\frac{1}{\min\{x_1,\dots,x_n\}}\left(\sum_{i=1}^n(x_i-x_i^*)^2\right)^{1/2}}
$$

### Question 17

**a)** Soit $t\geqslant0$. D'après (14), $\min_if_i(t)\geqslant c$ ; la question 16 appliquée à
$f(t)\in T^*$ donne

$$
H\big(f(t)\big)\leqslant\frac1c\left(\sum_{i=1}^n\big(f_i(t)-x_i^*\big)^2\right)^{1/2}
$$

Comme $H\circ f$ est décroissante de limite $\ell$ en $+\infty$, $H\big(f(t)\big)\geqslant\ell\geqslant0$.
Ainsi $0\leqslant c\,\ell\leqslant\left(\sum_i\big(f_i(t)-x_i^*\big)^2\right)^{1/2}$ et, la fonction
carré étant croissante sur $\mathbb{R}_+$ :

$$
\boxed{\sum_{i=1}^n\big(f_i(t)-x_i^*\big)^2\geqslant c^2\ell^2}
$$

**b)** Soit $p>0$ et $T_p=\{x\in T,\ \langle x-x^*,x-x^*\rangle\geqslant p\}$. Si $T_p$ est vide,
tout $q>0$ convient. Sinon, $T_p$ est une partie fermée de $\mathbb{R}^n$ (définie par des
inégalités larges et une égalité entre fonctions continues), bornée (incluse dans $[0,1]^n$) et non
vide. La fonction $\Phi:x\mapsto\langle x^*-x,Rx\rangle$ est continue (polynomiale) : elle admet un
minimum sur $T_p$, atteint en un point $x_0\in T_p$. Comme $x_0\in T$ et $x_0\neq x^*$ (car
$\|x_0-x^*\|^2\geqslant p>0$), (12) donne $q=\Phi(x_0)>0$, et $\Phi(x)\geqslant q$ pour tout
$x\in T_p$ : **ce réel $q$ convient.**

**c)** Raisonnons par l'absurde et supposons $\ell>0$. D'après a), pour tout $t\geqslant0$,
$\langle f(t)-x^*,f(t)-x^*\rangle\geqslant p$ avec $p=c^2\ell^2>0$. Comme $f(t)\in T$, b) fournit
$q>0$ tel que $\langle x^*-f(t),Rf(t)\rangle\geqslant q$ pour tout $t\geqslant0$, c'est-à-dire
$(H\circ f)'(t)\leqslant-q$ (question 15b). En intégrant sur $[0,t]$ :

$$
H\big(f(t)\big)\leqslant H\big(f(0)\big)-q\,t
$$

Le membre de droite tend vers $-\infty$ quand $t\to+\infty$, ce qui contredit $H\circ f\geqslant0$.
**Donc $\ell=0$.**

D'après 15a, pour tout $i\in[\![1,n]\!]$ et tout réel $t$ :

$$
\begin{aligned}
|f_i(t)-x_i^*|&\leqslant\sum_{j=1}^n|f_j(t)-x_j^*|\\
&\leqslant\sqrt{2H\big(f(t)\big)}
\end{aligned}
$$

et le membre de droite tend vers $\sqrt{2\ell}=0$. Par encadrement :

$$
\boxed{\forall i\in[\![1,n]\!],\quad\lim_{t\to+\infty}f_i(t)=x_i^*}
$$

### Question 18

**a)** $x^*=\frac1n(1,\dots,1)$ a des coordonnées strictement positives de somme $1$ : $x^*\in T^*$,
et sa colonne est $\frac1n\,U$.

- Pour tout $y\in\mathbb{R}^n$, le réel ${}^t\!y\,A\,y$ est égal à sa transposée
  ${}^t\!y\,{}^t\!A\,y=-{}^t\!y\,A\,y$ : donc $\langle y,Ay\rangle=0$.
- ${}^t\!U\,A={}^t\big({}^t\!A\,U\big)=-{}^t(AU)=0$, donc $\langle x^*,Ax\rangle=\frac1n\,{}^t\!U\,A\,x=0$
  pour tout $x\in\mathbb{R}^n$.

Soit $x\in T$. D'après ce qui précède, $\langle x^*-x,Ax\rangle=0$, donc
$\langle x^*-x,Rx\rangle=\lambda\,\langle x^*-x,x\rangle$. Comme $\sum_ix_i=1$, on a
$\langle x^*,x\rangle=\frac1n$, et de même $\|x^*\|^2=\frac1n$. Ainsi

$$
\begin{aligned}
\|x-x^*\|^2&=\|x\|^2-2\langle x,x^*\rangle+\|x^*\|^2\\
&=\|x\|^2-\frac1n\\
&=-\langle x^*-x,x\rangle
\end{aligned}
$$

d'où

$$
\langle x^*-x,Rx\rangle=-\lambda\,\|x-x^*\|^2
$$

Pour $x\in T\setminus\{x^*\}$, $\|x-x^*\|^2>0$ et $-\lambda>0$ : **$x^*$ vérifie (12).**

**b)** La fonction $\Pi=f_1f_2\cdots f_n$ est dérivable et strictement positive (question 14b), donc
$\ln\Pi=\sum_{i=1}^n\ln f_i$ est dérivable et, comme $\sum_{i=1}^ne_i=n\,x^*$ :

$$
\begin{aligned}
(\ln\Pi)'(t)&=\sum_{i=1}^n\frac{f_i'(t)}{f_i(t)}\\
&=\Big\langle\sum_{i=1}^ne_i-n\,f(t),Rf(t)\Big\rangle\\
&=n\,\big\langle x^*-f(t),Rf(t)\big\rangle
\end{aligned}
$$

D'après a), appliquée à $f(t)\in T$, $(\ln\Pi)'(t)=-n\lambda\,\|f(t)-x^*\|^2\geqslant0$. Donc $\ln\Pi$
est croissante, et **$\Pi=\exp(\ln\Pi)$ est croissante sur $\mathbb{R}$.**

**c)** Soit $t\geqslant0$ et $i\in[\![1,n]\!]$. Comme $0<f_j(t)\leqslant1$ pour tout $j$ (question 14)
et que $\Pi$ est croissante :

$$
\begin{aligned}
f_i(t)&\geqslant f_i(t)\prod_{j\neq i}f_j(t)\\
&=\Pi(t)\\
&\geqslant\Pi(0)
\end{aligned}
$$

L'hypothèse (14) est donc satisfaite avec $c=\Pi(0)=\prod_{i=1}^nf_i(0)>0$. Comme $x^*$ vérifie (12)
(question a), la question 17c s'applique :

$$
\boxed{\forall i\in[\![1,n]\!],\quad\lim_{t\to+\infty}f_i(t)=\frac1n}
$$

## Bilan

- **Partie I** : $u'(t)=\frac{e^{-1/t}}{t(1-t)^2}$ ; $\varphi$ est une bijection de classe $C^1$ de
  $[0,1[$ sur $\mathbb{R}_+$, mais $\varphi^{-1}$ n'est pas dérivable en $0$ ; les solutions de (1) à
  valeurs dans $]0,1[$ sont les fonctions $f_a$ ; pour $r>0$, leurs points d'inflexion décrivent la
  droite $y=\frac23$, avec des tangentes parallèles de pente $\frac{4r}{27}$.
- **Partie II** : $K\geqslant0$, nulle exactement sur la diagonale, non majorée ;
  $K(x,y)\geqslant2(x-y)^2$ ; lignes de niveau symétriques par rapport à $\left(\frac12,\frac12\right)$.
- **Partie III** : $d(X)\geqslant0$ (inégalité de Jensen), $d(X)\geqslant d(g(X))$, puis l'inégalité
  (9) ; en 12a, l'énoncé omet le cas où $X$ a la même loi pour $Q^*$ et $Q$, où (9) est triviale.
- **Partie IV** : $\sum_if_i=1$ et $f_i>0$ ; $H\circ f$ décroît vers une limite $\ell$, nulle sous
  l'hypothèse (14), d'où $f(t)\to x^*$ ; pour $R=\lambda I+A$, chaque $f_i(t)$ tend vers $\frac1n$.

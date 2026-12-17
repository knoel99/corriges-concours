# HEC Option générale — Mathématiques I 1991 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Pour $a>-1$, on étudie la fonction
$$f_a(x)=\int_x^{+\infty}t^a e^{-t^2/2}\,dt.$$
La partie I détermine ses variations, sa courbure et un équivalent en $+\infty$. La partie II utilise une relation de récurrence et un développement en série pour approcher $\varphi(a)=f_a(0)$ avec une erreur contrôlée.

## Préliminaire

### Q1
#### Solution

Pour tout réel $b$, les croissances comparées donnent $t^{b+2}e^{-t^2/2}\to0$ en $+\infty$. Ainsi, pour $t$ assez grand,
$$0<t^b e^{-t^2/2}\le \frac{1}{t^2}.$$
L'intégrande étant continu sur tout segment de $]0,+\infty[$, **l'intégrale de $x$ à $+\infty$ converge pour tout $x>0$**, en particulier pour $b=a$.

En $0^+$, on a $t^a e^{-t^2/2}\sim t^a$. Or $\int_0^1 t^a\,dt$ converge si et seulement si $a>-1$. **L'intégrale définissant $f_a(0)$ converge donc pour tout $a>-1$.**

## Partie I — Étude de la fonction $f_a$

**1. Cas particulier $a=0$**

### Q2
#### Solution

**I.1(a).** Pour $x<0$, la fonction $t\mapsto e^{-t^2/2}$ est continue sur $[x,0]$. On peut donc poser
$$f_0(x)=\int_x^0 e^{-t^2/2}\,dt+f_0(0).$$
Ainsi **$f_0$ est définie sur $\mathbb{R}$**.

### Q3
#### Solution

**I.1(b).** Si $Z$ suit la loi normale centrée réduite, sa densité donne
$$\boxed{\frac{f_0(x)}{\sqrt{2\pi}}=\mathbb{P}(Z\ge x)}.$$
Par symétrie, $\mathbb{P}(Z\ge0)=1/2$. La probabilité de la demi-droite $[x,+\infty[$ tend vers $0$ lorsque $x\to+\infty$ et vers $1$ lorsque $x\to-\infty$. Par conséquent,
$$
\begin{aligned}
f_0(0)&=\sqrt{\pi/2},\\
\lim_{x\to+\infty}f_0(x)&=0,\\
\lim_{x\to-\infty}f_0(x)&=\sqrt{2\pi}.
\end{aligned}
$$

**2. Propriétés générales de $f_a$**

### Q4
#### Solution

**I.2(a).** Pour $x>0$,
$$f_a(x)=f_a(1)-\int_1^x t^a e^{-t^2/2}\,dt.$$
L'intégrande est de classe $C^\infty$ sur $]0,+\infty[$ ; le théorème fondamental de l'analyse donne la même régularité pour $f_a$, avec
$$\boxed{f'_a(x)=-x^a e^{-x^2/2}}$$
et, par dérivation du produit,
$$\boxed{f''_a(x)=x^{a-1}(x^2-a)e^{-x^2/2}}.$$

### Q5
#### Solution

**I.2(b).** Pour tout $x>0$, $f'_a(x)<0$. Ainsi **$f_a$ est strictement décroissante** sur $]0,+\infty[$.

### Q6
#### Solution

**I.2(c).** L'intégrale définissant $f_a(0)$ converge ; son reste au-delà de $x$ tend donc vers zéro :
$$\boxed{\lim_{x\to+\infty}f_a(x)=0}.$$

**3. Étude du cas $a>0$**

### Q7
#### Solution

**I.3(a).** L'intégrande se prolonge continûment en $0$ par la valeur $0$. Dans l'écriture
$$f_a(x)=f_a(0)-\int_0^x t^a e^{-t^2/2}\,dt,$$
le théorème fondamental de l'analyse s'applique donc aussi à droite en $0$. Ainsi **$f_a$ est de classe $C^1$ sur $[0,+\infty[$** et
$$\boxed{f'_a(0)=0}.$$

### Q8
#### Solution

**I.3(b).** Le signe de $f''_a(x)$ est celui de $x^2-a$. Ainsi $f'_a$ décroît strictement sur $[0,\sqrt a]$, puis croît strictement sur $[\sqrt a,+\infty[$. Elle part de $0$, atteint son minimum
$$\boxed{f'_a(\sqrt a)=-a^{a/2}e^{-a/2}},$$
puis tend vers $0$ par valeurs négatives.

### Q9
#### Solution

**I.3(c).** La courbe part de $(0,f_a(0))$ avec une **demi-tangente horizontale**. Elle est positive et strictement décroissante, d'abord concave, puis convexe, avec un **point d'inflexion** en $(\sqrt a,f_a(\sqrt a))$. La droite $y=0$ est son asymptote en $+\infty$, approchée par au-dessus.

**4. Étude du cas $-1<a<0$**

### Q10
#### Solution

**I.4(a).** Pour tout $x>0$, par encadrement de l'exponentielle sur $[0,x]$,
$$e^{-x^2/2}\frac{x^{a+1}}{a+1}\le f_a(0)-f_a(x)\le\frac{x^{a+1}}{a+1}.$$
Comme $a+1>0$, **$f_a$ est continue en $0$**, donc sur $[0,+\infty[$. De plus,
$$\frac{f_a(x)-f_a(0)}{x}\sim-\frac{x^a}{a+1}\qquad(x\to0^+).$$
Ce quotient tend vers $-\infty$ : **$f_a$ n'est pas dérivable en $0$**.

### Q11
#### Solution

**I.4(b).** Pour $x>0$, on a $x^2-a>0$, donc $f''_a(x)>0$. La fonction est strictement convexe sur $]0,+\infty[$ et **sa convexité s'étend à $[0,+\infty[$** par continuité en $0$.

### Q12
#### Solution

**I.4(c).** La courbe part de $(0,f_a(0))$ avec une **demi-tangente verticale** d'équation $x=0$. Elle descend en restant convexe et strictement au-dessus de l'axe des abscisses. Sa pente augmente de $-\infty$ à $0$ et la droite $y=0$ est asymptote en $+\infty$.

**5. Étude de $f_a$ au voisinage de $+\infty$ pour $a>-1$**

### Q13
#### Solution

**I.5(a).** Sur $[x,R]$, avec $0<x<R$, on intègre $t e^{-t^2/2}$ et on dérive $t^{a-1}$ :
$$\int_x^R t^a e^{-t^2/2}\,dt
=\left[-t^{a-1}e^{-t^2/2}\right]_x^R+(a-1)\int_x^R t^{a-2}e^{-t^2/2}\,dt.$$
Le terme de bord en $R$ tend vers $0$. Le préliminaire appliqué à $b=a-2$ assure la convergence de la dernière intégrale puisque $x>0$. Il vient
$$\boxed{f_a(x)=x^{a-1}e^{-x^2/2}+(a-1)\int_x^{+\infty}t^{a-2}e^{-t^2/2}\,dt}.$$

### Q14
#### Solution

**I.5(b).** Posons $L_a(x)=x^{a-1}e^{-x^2/2}$. L'intégrale du terme correctif est strictement positive. Ainsi **$f_a(x)-L_a(x)$ est négatif si $a<1$, nul si $a=1$, positif si $a>1$**.

### Q15
#### Solution

**I.5(c).** Pour $t\ge x>0$, on a $t^{-2}\le x^{-2}$. D'après I.5(a),
$$
\begin{aligned}
|f_a(x)-L_a(x)|
&=|a-1|\int_x^{+\infty}t^a e^{-t^2/2}\frac{dt}{t^2}\\
&\le \frac{|a-1|}{x^2}f_a(x).
\end{aligned}
$$
Cette majoration vaut pour **tout $a>-1$**.

### Q16
#### Solution

**I.5(d).** En divisant par $f_a(x)>0$, on obtient
$$\left|1-\frac{L_a(x)}{f_a(x)}\right|\le\frac{|a-1|}{x^2}.$$
Le membre de droite tend vers $0$, donc
$$\boxed{f_a(x)\sim x^{a-1}e^{-x^2/2}\quad(x\to+\infty)}.$$

**Application.** La fonction $f_a$ est bornée près de $0$ par $f_a(0)$. À l'infini, son équivalent positif est intégrable par le préliminaire. Ainsi $\int_0^{+\infty}f_a(x)\,dx$ converge. Pour $0<\varepsilon<R$, une intégration par parties donne
$$\int_\varepsilon^R f_a(x)\,dx
=\left[xf_a(x)\right]_\varepsilon^R+\int_\varepsilon^R x^{a+1}e^{-x^2/2}\,dx.$$
On a $\varepsilon f_a(\varepsilon)\to0$ en $0$ et $Rf_a(R)\sim R^a e^{-R^2/2}\to0$ à l'infini. D'où
$$\boxed{\int_0^{+\infty}f_a(x)\,dx=f_{a+1}(0)}.$$

### Q17
#### Solution

**I.5(e).** Si $-1<a\le1$, alors $f_a(x)\le L_a(x)$ et $1-a<2$. En I.5(c), on peut donc majorer $f_a(x)$ par $L_a(x)$ dans le membre de droite :
$$\boxed{\left|f_a(x)-x^{a-1}e^{-x^2/2}\right|\le 2x^{a-3}e^{-x^2/2}}\tag{1}$$
pour tout $x>0$.

## Partie II — Calcul approché de $\varphi(a)$

**1. Relation fonctionnelle vérifiée par $\varphi$**

### Q18
#### Solution

**II.1(a).** En appliquant I.5(a) avec l'exposant $a+2$, on trouve
$$f_{a+2}(x)=x^{a+1}e^{-x^2/2}+(a+1)f_a(x).$$
Comme $a+1>0$, le premier terme tend vers $0$ lorsque $x\to0^+$. La convergence des intégrales à l'origine donne
$$\boxed{\varphi(a+2)=(a+1)\varphi(a)}.\tag{2}$$

### Q19
#### Solution

**II.1(b).** En itérant (2), pour tout $n\in\mathbb{N}$,
$$\boxed{\varphi(a+2n)=\varphi(a)\prod_{j=0}^{n-1}(a+2j+1)},$$
le produit vide valant $1$. Par I.1(b), $\varphi(0)=\sqrt{\pi/2}$. Par la primitive $-e^{-t^2/2}$ de $t e^{-t^2/2}$, on a $\varphi(1)=1$. Le produit des $m$ premiers entiers impairs vaut $(2m)!/(2^m m!)$ ; celui des $m$ premiers entiers pairs vaut $2^m m!$. Ainsi, pour $m\ge0$,
$$\boxed{\varphi(2m)=\frac{(2m)!}{2^m m!}\sqrt{\frac{\pi}{2}}},$$
$$\boxed{\varphi(2m+1)=2^m m!}.$$

**2. Développement en série de $g_a(x)$**

### Q20
#### Solution

**II.2(a).** Posons $z=t^2/2$. La formule de Taylor avec reste intégral s'écrit
$$e^{-z}=\sum_{k=0}^n\frac{(-1)^kz^k}{k!}
+\frac{(-1)^{n+1}}{n!}\int_0^z(z-u)^n e^{-u}\,du.$$
Pour $t>0$, l'intégrale est strictement positive. Après multiplication par $t^a$, la différence $t^a e^{-t^2/2}-S_n(t)$ est donc **négative pour $n$ pair, positive pour $n$ impair**. En particulier, pour tous $p,q\in\mathbb N$,
$$\boxed{S_{2p+1}(t)\le t^a e^{-t^2/2}\le S_{2q}(t)}.$$

### Q21
#### Solution

**II.2(b).** Pour $n\ge1$ pair, l'intégrande est compris entre $S_{n-1}(t)$ et $S_n(t)$, dans cet ordre ; pour $n$ impair, les bornes sont inversées. Dans les deux cas, la distance à $S_n(t)$ est au plus $|S_n(t)-S_{n-1}(t)|$. Ainsi
$$\boxed{|t^a e^{-t^2/2}-S_n(t)|\le\frac{t^{2n+a}}{2^n n!}}.$$

### Q22
#### Solution

**II.2(c).** Notons $s_n(x)$ l'intégrale de $S_n$ entre $0$ et $x$ :
$$s_n(x)=\sum_{k=0}^n\frac{(-1)^k x^{2k+a+1}}{2^k k!(2k+a+1)}.$$
Toutes les puissances intégrées ont un exposant supérieur à $-1$. L'intégration de la majoration précédente donne
$$\boxed{|g_a(x)-s_n(x)|\le\frac{x^{2n+a+1}}{2^n n!(2n+a+1)}}.\tag{3}$$
Le cas $n=0$ est également valable car $|t^a e^{-t^2/2}-t^a|\le t^a$. À $x$ fixé, le majorant tend vers $0$ : il contient le facteur $(x^2/2)^n/n!$, de limite nulle. Ainsi
$$\boxed{g_a(x)=\sum_{k=0}^{+\infty}\frac{(-1)^k x^{2k+a+1}}{2^k k!(2k+a+1)}}.\tag{4}$$

**3. Méthode d'approximation de $\varphi(a)$ pour $-1<a\le1$**

### Q23
#### Solution

**II.3(a).** Les exposants étant négatifs dans $p^{a-3}$, $p=0$ est exclu. Pour $p\ge1$, le maximum en $a$ est atteint en $a=1$ et vaut
$$H(p)=\frac{2}{p^2}e^{-p^2/2}.$$
Cette quantité est strictement décroissante en $p$. Comme $e<3$ et $8\cdot3^8<10^5$, on a $H(4)=1/(8e^8)>10^{-5}$. D'autre part, la série de l'exponentielle donne $e^2>7$, donc $e^{25/2}>7^6>10^5$. Il s'ensuit que $H(5)<10^{-5}$. Le plus petit entier convenable est
$$\boxed{p=5}.$$

### Q24
#### Solution

**II.3(b).** En prenant $x=5$ dans (1), le majorant est $2\cdot5^{a-3}e^{-25/2}\le H(5)$. Ainsi, pour tout $a\in]-1,1]$,
$$\boxed{|f_a(5)-5^{a-1}e^{-25/2}|\le10^{-5}}.$$

### Q25
#### Solution

**II.3(c).** On a $u_0=1/(a+1)$. Le quotient de deux termes successifs donne
$$\boxed{u_{k+1}=\frac{25(2k+a+1)}{2(k+1)(2k+a+3)}u_k}.$$
Un algorithme calculant $u_n$ est donc :

```python
def terme_u(n, a):
    u = 1 / (a + 1)
    for k in range(n):
        u *= 25 * (2*k + a + 1) / (2 * (k + 1) * (2*k + a + 3))
    return u
```

### Q26
#### Solution

**II.3(d).** Pour $n\ge1$, la borne (3) en $x=5$ est majorée, indépendamment de $a$, par
$$\frac{25}{2n}\frac{(25/2)^n}{n!},$$
car $5^{a+1}\le25$ et $2n+a+1\ge2n$. Prenons $n=50$. Le terme de degré $50$ dans la série de $e^{50}$ donne $50^{50}/50!<e^{50}$. Ainsi
$$\frac{(25/2)^{50}}{50!}<\left(\frac{e}{4}\right)^{50}.$$
Or $e<3$ et $(3/4)^5<1/4$, donc $(e/4)^{50}<4^{-10}<10^{-5}$. Le facteur $25/(2n)$ est ici inférieur à $1$. Ainsi
$$\boxed{n=50\ \text{convient pour tout }a\in]-1,1]}.$$

### Q27
#### Solution

**II.3(e).** Oui. Avec $n=50$, posons
$$A(a)=s_{50}(5)+5^{a-1}e^{-25/2}.$$
Comme $\varphi(a)=g_a(5)+f_a(5)$, l'inégalité triangulaire et les questions II.3(b) et (d) donnent
$$\boxed{|\varphi(a)-A(a)|\le2\cdot10^{-5}}.$$
Même $s_{50}(5)$ seul convient : par I.5(b), $0<f_a(5)\le5^{a-1}e^{-25/2}\le e^{-25/2}<10^{-5}$. Ces bornes portent sur l'erreur d'approximation, hors arrondis de calcul.

## Bilan

L'intégration par parties fournit aussi bien l'équivalent $f_a(x)\sim x^{a-1}e^{-x^2/2}$ que la relation $\varphi(a+2)=(a+1)\varphi(a)$. Sur $]-1,1]$, le choix $x=5$ et la troncature au rang $50$ donnent une approximation de $\varphi(a)$ à $2\cdot10^{-5}$ près, uniformément en $a$.

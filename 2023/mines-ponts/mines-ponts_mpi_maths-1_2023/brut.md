# Mines-Ponts MPI — Maths 1 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/17e5f8ad3de492021da7ca37fb1b760a0576960a#diff-7eedd75002e32a287938e71ac426de14fa0ff81c426325f713dc1dafdcc965f3) |

## Présentation du sujet

L’épreuve, d’une durée de 3 heures sans calculatrice, établit un critère de stabilité exponentielle de l’équilibre $0$ du système $y'=\varphi(y)$. La partie A introduit la norme d’opérateur. La partie B relie la décroissance de l’exponentielle d’un endomorphisme au signe des parties réelles de ses valeurs propres. La partie C construit, à partir du système linéarisé, une forme quadratique qui décroît le long des solutions du système non linéaire issues d’un voisinage suffisamment petit de $0$.

## Partie A — Étude d’une norme sur $\mathcal L(E)$

### Q1
#### Solution

Supposons $E\ne\{0\}$. Sa sphère unité $S_E$ est non vide et compacte, car $E$ est de dimension finie. L’application $x\mapsto\|u(x)\|$ est continue sur $S_E$ et y atteint donc un maximum fini.

Pour $x\ne0$, le rapport $\|u(x)\|/\|x\|$ vaut $\|u(x/\|x\|)\|$. De plus, lorsque $x$ parcourt $E\setminus\{0\}$, le vecteur $x/\|x\|$ parcourt $S_E$. Ainsi,

$$\boxed{\sup_{x\in E\setminus\{0\}}\frac{\|u(x)\|}{\|x\|}=\max_{z\in S_E}\|u(z)\|}$$

Si $E=\{0\}$, les deux ensembles de valeurs sont vides et n’ont pas de supremum dans $\mathbb R$. Dans ce cas, on attribue par convention la norme $0$ à l’unique endomorphisme de $E$.

### Q2
#### Solution

Si $E=\{0\}$, la convention de Q1 définit une norme sur $\mathcal L(E)=\{0\}$.

Supposons désormais $E\ne\{0\}$ et notons $N(u)$ la quantité de Q1. Elle est positive ou nulle et vérifie, pour tout $x\in E$,

$$\|u(x)\|\le N(u)\|x\|.$$

Par conséquent, $N(u)=0$ entraîne $u=0$, et réciproquement $N(0)=0$. Pour tout scalaire $c$, l’homogénéité de la norme vectorielle donne $N(cu)=|c|N(u)$. Enfin, pour tout vecteur unitaire $x$,

$$\|(u+v)(x)\|\le\|u(x)\|+\|v(x)\|.$$

Le passage au supremum donne $N(u+v)\le N(u)+N(v)$. Ainsi, **$N$ est une norme sur $\mathcal L(E)$**.

### Q3
#### Solution

Appliquons l’inégalité de Q2 à $u$ au point $v(x)$, puis à $v$ au point $x$. Il vient $\|u(v(x))\|\le N(u)N(v)\|x\|$, d’où

$$\boxed{N(uv)\le N(u)N(v)}$$

Une récurrence donne alors

$$\boxed{N(u^k)\le N(u)^k\qquad(k\ge1)}$$

Pour $k=0$, si $E\ne\{0\}$, l’identité conserve la norme de chaque vecteur unitaire, donc $N(u^0)=1$. La majoration reste valable avec la convention $s^0=1$ pour $s\ge0$. Sur l’espace nul, toutes les puissances ont pour norme $0$.

## Partie B — Étude de la stabilité en 0 du système linéaire

### Q4
#### Solution

Le polynôme caractéristique de $a$ est de degré $n\ge1$ et scindé sur $\mathbb C$. Il s’écrit

$$\chi_a(X)=\prod_{i=1}^r(X-\lambda_i)^{m_i},$$

où les $\lambda_i$ sont distincts et les $m_i$ sont leurs multiplicités algébriques, strictement positives. Les facteurs de ce produit sont deux à deux premiers entre eux. Par Cayley-Hamilton, $\chi_a(a)=0$. Le lemme de décomposition des noyaux donne donc, en posant $E_i=\ker\big((a-\lambda_i I)^{m_i}\big)$,

$$\boxed{\mathbb C^n=\bigoplus_{i=1}^r E_i}$$

### Q5
#### Solution

L’application linéaire $p_i:\mathbb C^n\to E_i$ est continue. Ainsi $C_i=\max_{\|x\|=1}\|p_i(x)\|$ existe. Il vaut au moins $1$, car $E_i$ contient un vecteur propre unitaire associé à $\lambda_i$, que $p_i$ laisse inchangé.

L’injection $q_i$ conserve la norme. Pour $u\in\mathcal L(E_i)$ et $x$ unitaire de $\mathbb C^n$, il vient

$$\begin{aligned}
\|q_iup_i(x)\|&=\|u(p_i(x))\|\\
&\le \|u\|_i\,\|p_i(x)\|\\
&\le C_i\|u\|_i.
\end{aligned}$$

En prenant le maximum sur la sphère unité de $\mathbb C^n$, on obtient

$$\boxed{\|q_iup_i\|_c\le C_i\|u\|_i}$$

### Q6
#### Solution

L’endomorphisme $D_i=(a-\lambda_i I)^{m_i}$ commute avec $a$, car c’est un polynôme en $a$. Si $x\in E_i$, alors $D_i(ax)=a(D_ix)=0$. Ainsi **$E_i$ est stable par $a$**. En particulier, $a_i=p_i a q_i$ est la restriction de $a$ à $E_i$, à valeurs dans $E_i$, et $aq_i=q_i a_i$.

### Q7
#### Solution

Pour $y\in E_j$, les composantes de $q_j(y)$ sont toutes nulles sauf éventuellement la $j$-ième, qui est $y$. Par suite,

$$p_iq_j=
\begin{cases}
I_{E_j} & \text{si }i=j,\\
0_{E_j\to E_i} & \text{si }i\ne j.
\end{cases}$$

Pour $x\in\mathbb C^n$, la somme des $q_i p_i(x)$ reconstitue $x$. Ainsi,

$$\boxed{\sum_{i=1}^r q_i p_i=I_{\mathbb C^n}}$$

### Q8
#### Solution

Composons l’identité de Q7 à gauche par $a$. Comme $a q_i=q_i a_i$ d’après Q6, on obtient

$$\boxed{a=\sum_{i=1}^r q_i a_i p_i}$$

### Q9
#### Solution

Pour tout $k\ge0$, on a

$$a^k=\sum_{i=1}^r q_i a_i^k p_i.$$

En effet, Q7 donne le cas $k=0$ et Q8 le cas $k=1$. Pour passer de $k\ge1$ à $k+1$, on compose à gauche par $a$ et on utilise $a q_i=q_i a_i$.

Les séries exponentielles convergent absolument en norme d’opérateur d’après Q3. On multiplie l’identité précédente par $t^k/k!$ et on somme sur $k$. La somme sur $i$ est finie et l’application $u\mapsto q_iup_i$ est continue par Q5. Il vient

$$\boxed{e^{ta}=\sum_{i=1}^r q_i e^{ta_i}p_i\qquad(t\in\mathbb R)}$$

### Q10
#### Solution

Posons $N_i=a_i-\lambda_i I_{E_i}$. Par restriction à $E_i$ de la relation qui définit ce noyau, $N_i^{m_i}=0$. Les endomorphismes $N_i$ et $\lambda_i I_{E_i}$ commutent, donc

$$e^{ta_i}=e^{t\lambda_i}\sum_{k=0}^{m_i-1}\frac{t^k}{k!}N_i^k.$$

L’inégalité triangulaire et Q3 donnent alors

$$\boxed{\|e^{ta_i}\|_i\le |e^{t\lambda_i}|\sum_{k=0}^{m_i-1}\frac{|t|^k}{k!}\|a_i-\lambda_i I_{E_i}\|_i^k}$$

Le terme de rang $0$ dans la somme vaut $1$.

### Q11
#### Solution

Introduisons les polynômes à coefficients réels positifs ou nuls

$$P_i(X)=C_i\sum_{k=0}^{m_i-1}\frac{\|N_i\|_i^k}{k!}X^k.$$

D’après Q9, Q5 et Q10,

$$\|e^{ta}\|_c\le\sum_{i=1}^r P_i(|t|)e^{t\operatorname{Re}\lambda_i}.$$

Prenons $P=\sum_{j=1}^r P_j$. Pour $s\ge0$, chaque $P_i(s)$ est majoré par $P(s)$. Ainsi,

$$\boxed{\|e^{ta}\|_c\le P(|t|)\sum_{i=1}^r e^{t\operatorname{Re}\lambda_i}\qquad(t\in\mathbb R)}$$

### Q12
#### Solution

Puisque $A$ est réelle, la restriction de $v_A^k$ à $\mathbb R^n$ est $u_A^k$ pour tout $k\ge0$. La série exponentielle donne la même propriété pour $e^{tv_A}$ et $e^{tu_A}$ lorsque $t$ est réel. La norme vectorielle complexe coïncide avec la norme réelle sur $\mathbb R^n$. Le maximum sur les vecteurs unitaires réels est donc majoré par celui sur les vecteurs unitaires complexes :

$$\boxed{\|e^{tu_A}\|_r\le\|e^{tv_A}\|_c}$$

La constante $C=1$ convient pour tout $A$ et tout $t$.

### Q13
#### Solution

On a $g_{x_0}(t)=e^{tu}x_0$, car le second membre vérifie l’équation linéaire et la condition initiale. Notons $s$ le maximum des parties réelles des valeurs propres complexes de $A$.

Si $s<0$, Q11 appliquée à $v_A$ et Q12 donnent, pour $t\ge0$,

$$\|e^{tu}\|_r\le rP(t)e^{st}.$$

Le majorant tend vers $0$ par croissance comparée. Il en résulte que $g_{x_0}(t)$ tend vers $0$ pour tout $x_0\in\mathbb R^n$.

Réciproquement, supposons que toutes les solutions réelles tendent vers $0$. Pour $z=x+iy$ avec $x,y\in\mathbb R^n$, on a

$$e^{tv_A}z=e^{tu}x+i e^{tu}y.$$

Le membre de droite tend donc vers $0$. Prenons pour $z$ un vecteur propre non nul de $v_A$ associé à $\lambda$. Alors $\|e^{tv_A}z\|=e^{t\operatorname{Re}\lambda}\|z\|$, ce qui impose $\operatorname{Re}\lambda<0$. On a prouvé

$$\boxed{\left(\forall x_0\in\mathbb R^n,\ \lim_{t\to+\infty}\|g_{x_0}(t)\|=0\right)\ \Longleftrightarrow\ \operatorname{Sp}(A)\subset\mathbb R_-^*+i\mathbb R}$$

### Q14
#### Solution

Posons $\rho=-s>0$ et $\alpha_{\mathrm L}=\rho/2$. La fonction $t\mapsto rP(t)e^{-(\rho-\alpha_{\mathrm L})t}$ est continue sur $\mathbb R_+$ et tend vers $0$ à l’infini. Elle est donc majorée par une constante $C_2>0$. En utilisant la majoration de Q13, on obtient

$$\boxed{\|e^{tu}\|_r\le C_2e^{-\alpha_{\mathrm L}t}\qquad(t\ge0)}$$

Par application à $x_0$, il vient

$$\boxed{\|g_{x_0}(t)\|\le C_2e^{-\alpha_{\mathrm L}t}\|x_0\|\qquad(t\ge0)}$$

## Partie C — Démonstration du théorème de Liapounov

Désormais $a=d\varphi(0)$ est réel et vérifie l’hypothèse spectrale de Q14. On utilise l’existence sur $\mathbb R_+$ de la solution $f_{x_0}$, admise dans l’énoncé.

### Q15
#### Solution

Par Cauchy-Schwarz et Q14, pour $t\ge0$,

$$|\langle e^{ta}x,e^{ta}y\rangle|\le C_2^2e^{-2\alpha_{\mathrm L}t}\|x\|\|y\|.$$

L’intégrande est continu et ce majorant est intégrable. L’intégrale définissant $b(x,y)$ converge absolument ; elle vérifie

$$|b(x,y)|\le\frac{C_2^2}{2\alpha_{\mathrm L}}\|x\|\|y\|.$$

L’intégration conserve la bilinéarité et la symétrie. De plus, $b(x,x)$ est l’intégrale de la fonction positive ou nulle $t\mapsto\|e^{ta}x\|^2$. Si $x\ne0$, cette fonction continue vaut $\|x\|^2>0$ en $0$, donc son intégrale est strictement positive. Ainsi **$b$ est un produit scalaire sur $\mathbb R^n$**.

### Q16
#### Solution

Par bilinéarité et symétrie, $q(x+h)=q(x)+2b(x,h)+q(h)$. Par Q15, $q(h)=O(\|h\|^2)$, donc $dq(x)[h]=2b(x,h)$.

La fonction $H(t)=\|e^{ta}x\|^2$ vérifie

$$H'(t)=2\langle e^{ta}x,e^{ta}a(x)\rangle,$$

car $a$ commute avec $e^{ta}$. En intégrant entre $0$ et $T$ puis en faisant tendre $T$ vers l’infini, on trouve $2b(x,a(x))=-\|x\|^2$ : en effet $H(T)$ tend vers $0$ par Q14. Par conséquent,

$$\boxed{dq(x)[a(x)]=-\|x\|^2}$$

### Q17
#### Solution

Écrivons $f=f_{x_0}$ et $R(x)=\varphi(x)-a(x)$, de sorte que $\varepsilon(f)(t)=R(f(t))$. La règle de la chaîne donne $(q\circ f)'(t)=2b(f(t),f'(t))$. Or $f'(t)=a(f(t))+\varepsilon(f)(t)$. Par bilinéarité puis par Q16,

$$\boxed{(q\circ f)'(t)=-\|f(t)\|^2+2b\big(f(t),\varepsilon(f)(t)\big)}$$

### Q18
#### Solution

Soient $m$ et $M$ le minimum et le maximum de $q$ sur la sphère unité euclidienne. Par compacité, continuité et définie-positivité, $0<m\le M$. Par homogénéité,

$$m\|x\|^2\le q(x)\le M\|x\|^2.$$

Cauchy-Schwarz pour $b$ donne alors $|b(x,y)|\le M\|x\|\|y\|$. Comme $\varphi(0)=0$ et $a=d\varphi(0)$, on a $R(x)=o(\|x\|)$ en $0$. Choisissons $\delta>0$ tel que $\|R(x)\|\le\|x\|/(4M)$ dès que $\|x\|\le\delta$.

Posons $\alpha=m\delta^2$ et $\beta=1/(2M)$. Si $q(x)\le\alpha$, alors $\|x\|\le\delta$, d’où

$$\begin{aligned}
-\|x\|^2+2b(x,R(x))&\le-\tfrac12\|x\|^2\\
&\le-\beta q(x).
\end{aligned}$$

Avec $x=f_{x_0}(t)$, on obtient **l’implication demandée**, avec $\alpha,\beta>0$ indépendants de $t$ et de $x_0$.

### Q19
#### Solution

Posons $w=q\circ f_{x_0}$ et supposons $w(0)<\alpha$. Si $w$ atteint ou dépasse $\alpha$, il existe par continuité un premier instant $T>0$ où $w(T)=\alpha$. Sur $[0,T]$, on a $w\le\alpha$, donc $w'\le-\beta w$ par Q17 et Q18. La fonction $t\mapsto e^{\beta t}w(t)$ y est décroissante. Il s’ensuit que $w(T)\le e^{-\beta T}w(0)<\alpha$, contradiction.

Ainsi $w(t)<\alpha$ pour tout $t\ge0$. Le même calcul s’applique désormais sur tout segment de $\mathbb R_+$ et donne

$$\boxed{q(f_{x_0}(t))\le e^{-\beta t}q(x_0)\qquad(t\ge0)}$$

### Q20
#### Solution

Prenons $\widetilde\alpha=\sqrt{\alpha/M}$. Si $\|x_0\|<\widetilde\alpha$, alors $q(x_0)\le M\|x_0\|^2<\alpha$. Par Q18 et Q19,

$$\begin{aligned}
m\|f_{x_0}(t)\|^2&\le q(f_{x_0}(t))\\
&\le e^{-\beta t}q(x_0)\\
&\le M e^{-\beta t}\|x_0\|^2.
\end{aligned}$$

En prenant la racine carrée et en posant $C=\sqrt{M/m}$, on obtient

$$\boxed{\|f_{x_0}(t)\|\le C e^{-(\beta/2)t}\|x_0\|\qquad(t\ge0,\ \|x_0\|<\widetilde\alpha)}$$

## Bilan

Pour le système linéaire, la convergence de toutes les trajectoires vers $0$ équivaut à la stricte négativité des parties réelles du spectre. Pour le système non linéaire, cette condition sur $d\varphi(0)$ suffit : la dissipation de $q$ domine le reste de linéarisation dans un voisinage de $0$. L’estimation obtenue est locale en la donnée initiale et uniforme pour tous les temps positifs.

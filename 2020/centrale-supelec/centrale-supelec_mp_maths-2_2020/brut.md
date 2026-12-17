# Centrale-Supélec MP — Maths 2 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Le problème, prévu pour 4 heures avec calculatrice autorisée, porte sur la représentation de l’évaluation $f\mapsto f(x)$ par un produit scalaire. La partie I établit un critère de vecteur propre pour un endomorphisme symétrique. La partie II l’applique à un opérateur intégral et donne son développement en série de sinus. La partie III compare plusieurs espaces de fonctions ; la partie IV relie la continuité des fonctions à celle du noyau et construit un noyau sur l’image d’un opérateur.

## Partie I — Préliminaires

### Q1
#### Solution

Soit $z\in F^\perp$. Pour tout $v\in F$, on a $u(v)\in F$ par stabilité, d’où
$$
\langle u(z),v\rangle=\langle z,u(v)\rangle=0.
$$
Ainsi $u(z)\in F^\perp$ : **$F^\perp$ est stable par $u$.**

### Q2
#### Solution

Posons $A=\langle u(x_0),x_0\rangle$, $B=\langle u(x_0),y\rangle$ et $C=\langle u(y),y\rangle$. Par linéarité de $u$, bilinéarité du produit scalaire et symétrie de $u$,
$$
\varphi(t)=A\cos^2t+2B\sin t\cos t+C\sin^2t.
$$
Cette expression montre que **$\varphi$ est de classe $\mathcal C^1$**, et même $\mathcal C^\infty$, sur $\mathbb R$.

### Q3
#### Solution

Comme $(x_0,y)$ est orthonormale, $\|\gamma(t)\|^2=\cos^2t+\sin^2t$, donc **$\|\gamma(t)\|=1$**. Or $\gamma(t)\in F$ et $\gamma(0)=x_0$. Par l’hypothèse de maximalité, $\varphi(t)\le\varphi(0)$ pour tout réel $t$. La fonction dérivable $\varphi$ a un maximum en $0$, donc **$\varphi'(0)=0$**.

### Q4
#### Solution

La dérivation en $0$ de l’expression de Q2 donne $\varphi'(0)=2\langle u(x_0),y\rangle$. Par Q3,
$$
\boxed{\langle u(x_0),y\rangle=0.}
$$

### Q5
#### Solution

Posons $\lambda=\langle u(x_0),x_0\rangle$ et $z=u(x_0)-\lambda x_0$. La stabilité de $F$ assure que $z\in F$, et le caractère unitaire de $x_0$ donne $z\perp x_0$. Si $z\ne0$, Q4 appliquée à $y=z/\|z\|$ donne $\langle u(x_0),z\rangle=0$. Or ce produit vaut $\|z\|^2$, contradiction. Ainsi
$$
\boxed{u(x_0)=\lambda x_0.}
$$
Puisque $x_0$ est unitaire, c’est un vecteur propre.

## Partie II — Étude d’un opérateur

On travaille dans $E=\mathcal C([0,1],\mathbb R)$ avec la norme $\|f\|=(\int_0^1 f^2)^{1/2}$.

### Q6
#### Solution

Dans le repère d’abscisse $t$ et d’ordonnée $k_s(t)$, le graphe est **la ligne brisée $ABC$** de sommets
$$
A=(0,0),\qquad B=(s,s(1-s)),\qquad C=(1,0).
$$
Le segment $AB$ a pour pente $1-s$ et le segment $BC$ pour pente $-s$. Schéma sans échelle :

```text
k_s(t)
  ^
  |      B
  |    /   \
  |  /       \
  A------------C----> t
```

### Q7
#### Solution

Dans les deux cas $t<s$ et $t\ge s$, la définition s’écrit
$$
\boxed{K(s,t)=\min(s,t)-st.}
$$
Le minimum de deux fonctions continues est continu ; **$K$ est donc continue sur $[0,1]^2$.**

### Q8
#### Solution

Pour $f\in E$, la fonction $(s,t)\mapsto K(s,t)f(t)$ est continue sur le carré compact ; son intégrale en $t$ est donc continue en $s$. Ainsi $Tf\in E$, et $T$ est linéaire par linéarité de l’intégrale.

D’après Q6 et la définition aux extrémités, $0\le k_s(t)\le s(1-s)\le1/4$. Par Cauchy-Schwarz, $|(Tf)(s)|\le\|k_s\|\|f\|$, avec $\|k_s\|\le1/4$. En intégrant le carré de cette majoration en $s$, on obtient
$$
\boxed{\|Tf\|\le\tfrac14\|f\|.}
$$
**$T$ est un endomorphisme continu de $E$.**

### Q9
#### Solution

En coupant l’intégrale en $s$, on trouve
$$
\begin{aligned}
(Tp_k)(s)
&=(1-s)\int_0^s t^{k+1}\,dt+s\int_s^1(1-t)t^k\,dt\\
&=(1-s)\frac{s^{k+2}}{k+2}
+s\left(\frac{1-s^{k+1}}{k+1}-\frac{1-s^{k+2}}{k+2}\right).
\end{aligned}
$$
Après réduction,
$$
\boxed{(Tp_k)(s)=\frac{s-s^{k+2}}{(k+1)(k+2)}.}
$$
C’est un polynôme. Par linéarité et puisque les $p_k$ engendrent $F$, **$F$ est stable par $T$.**

### Q10
#### Solution

La dérivée seconde de l’expression de Q9 est $-s^k$. Par linéarité de $T$ et de la dérivation,
$$
\boxed{(Tp)''=-p\quad\text{pour tout }p\in F.}
$$

### Q11
#### Solution

Les sections $k_0$ et $k_1$ sont identiquement nulles. Ainsi, pour tout $f\in E$,
$$
\boxed{(Tf)(0)=(Tf)(1)=0.}
$$

### Q12
#### Solution

Posons $A(s)=\int_0^s t f(t)\,dt$ et $B(s)=\int_s^1(1-t)f(t)\,dt$. Ces fonctions sont $\mathcal C^1$, de dérivées respectives $s f(s)$ et $-(1-s)f(s)$. En dérivant $(Tf)(s)=(1-s)A(s)+sB(s)$, les termes en $f(s)$ se compensent :
$$
(Tf)'(s)=-A(s)+B(s).
$$
Le membre de droite est $\mathcal C^1$. Sa dérivée vaut $-s f(s)-(1-s)f(s)$. Ainsi
$$
\boxed{Tf\in\mathcal C^2([0,1],\mathbb R),\qquad (Tf)''=-f.}
$$

### Q13
#### Solution

Si $Tf=0$, alors $(Tf)''=0$ et Q12 donne $f=0$. **$T$ est injectif.**

### Q14
#### Solution

D’après Q11 et Q12, tout élément de l’image est $\mathcal C^2$ et nul en $0$ et $1$. Réciproquement, soit $h$ vérifiant ces conditions. Pour $f=-h''\in E$, la fonction $Tf-h$ a une dérivée seconde nulle et s’annule aux deux extrémités. Elle est affine, donc identiquement nulle. Par conséquent,
$$
\boxed{\operatorname{Im}T=\{h\in\mathcal C^2([0,1],\mathbb R):h(0)=h(1)=0\}.}
$$

### Q15
#### Solution

L’égalité $Tf=\lambda f$ avec $\lambda\ne0$ donne $f=\lambda^{-1}Tf$. Ainsi $f$ est $\mathcal C^2$ et nulle en $0$ et $1$. En dérivant deux fois et en appliquant Q12, on obtient
$$
\boxed{\lambda f''=-f.}
$$

### Q16
#### Solution

L’injectivité exclut la valeur propre $0$. Pour tout couple propre $(\lambda,f)$, on multiplie l’équation de Q15 par $f$ et on intègre par parties. Les termes de bord sont nuls, donc
$$
\lambda\int_0^1 (f')^2=\int_0^1 f^2>0.
$$
Il en résulte que $\lambda>0$. Posons $\omega=1/\sqrt{\lambda}$. L’équation $f''+\omega^2 f=0$ et la condition $f(0)=0$ donnent $f(x)=b\sin(\omega x)$, avec $b\ne0$. La condition $f(1)=0$ impose $\omega=k\pi$ pour un entier $k\ge1$.

Réciproquement, pour $h_k(x)=\sin(k\pi x)$ et $\lambda_k=1/(k\pi)^2$, la fonction $Th_k-\lambda_k h_k$ a une dérivée seconde nulle et s’annule en $0$ et $1$. Elle est donc nulle. Les valeurs propres et leurs espaces propres sont exactement
$$
\boxed{\lambda_k=\frac{1}{k^2\pi^2},\qquad \ker(T-\lambda_k\mathrm{Id}_E)=\mathbb R h_k\quad(k\ge1).}
$$
Chaque espace propre est **de dimension $1$**.

### Q17
#### Solution

Soient $v=Tf$ et $w=Tg$. Ces fonctions sont $\mathcal C^2$, nulles aux deux extrémités, et vérifient $v''=-f$ et $w''=-g$. Deux intégrations par parties donnent
$$
\begin{aligned}
\langle Tf,g\rangle
&=-\int_0^1 v w''\\
&=\int_0^1 v'w'\\
&=-\int_0^1 v''w\\
&=\langle f,Tg\rangle.
\end{aligned}
$$
**$T$ est symétrique.**

### Q18
#### Solution

$G$ est stable par $T$ car il est engendré par des vecteurs propres. Par Q1 et Q17, $H=G^\perp$ est stable. Si $H\ne\{0\}$, le maximum admis dans l’énoncé et Q5, appliquée à $F=H$, fournissent un vecteur propre unitaire de $T$ dans $H$. Or tous les vecteurs propres appartiennent à $G$ d’après Q16. Ce vecteur appartiendrait donc à $G\cap G^\perp=\{0\}$, contradiction. Ainsi **$H=\{0\}$.**

### Q19
#### Solution

Pour $j\ne k$, la symétrie de $T$ donne $(\lambda_j-\lambda_k)\langle g_j,g_k\rangle=0$. Les valeurs propres étant distinctes, $g_j\perp g_k$. De plus,
$$
\|g_k\|^2=\int_0^1\bigl(1-\cos(2k\pi x)\bigr)\,dx=1.
$$
**La famille $(g_k)_{k\ge1}$ est orthonormale.**

### Q20
#### Solution

Par Cauchy-Schwarz, $|\langle f,g_k\rangle|\le\|f\|$. Comme $|g_k(x)|\le\sqrt2$, le terme d’indice $k$ définissant $\Phi$ est majoré en valeur absolue, uniformément en $x$, par $\sqrt2\|f\|/(k^2\pi^2)$. Ce majorant est sommable. La série converge donc normalement sur $[0,1]$ et ses termes sont continus. Ainsi **$\Phi$ est continue**.

### Q21
#### Solution

Par linéarité et par Q16,
$$
Tf_N=\sum_{k=1}^N\frac{\langle f,g_k\rangle}{k^2\pi^2}\,g_k.
$$
Ces sommes partielles convergent uniformément vers $\Phi$ d’après Q20. Comme $\|h\|\le\|h\|_\infty$ sur $[0,1]$, **$\|Tf_N-\Phi\|\to0$.**

### Q22
#### Solution

$f_N$ est le projeté orthogonal de $f$ sur $\operatorname{Vect}(g_1,\ldots,g_N)$. La totalité admise de la famille assure, par la propriété de meilleure approximation, que $\|f_N-f\|\to0$. La continuité de $T$ donne alors $Tf_N\to Tf$ en norme. Par Q21 et unicité de la limite dans $E$,
$$
\boxed{Tf=\Phi.}
$$

## Partie III — Exemples d’espaces à noyau reproduisant

### III.A – Un exemple

### Q23
#### Solution

Les dérivées sont continues par morceaux ; leurs valeurs aux points de subdivision n’affectent pas l’intégrale. En prenant une subdivision commune, on obtient une forme bilinéaire symétrique, positive puisque $(f\mid f)=\int_0^1 (f')^2$. Si cette intégrale est nulle, la continuité de $f'$ sur chaque intervalle ouvert de la subdivision y impose $f'=0$. La fonction $f$ est constante sur chaque morceau, puis constante sur tout le segment par continuité. Comme $f(0)=0$, elle est nulle. **La forme est donc un produit scalaire sur $E_1$.**

### Q24
#### Solution

Le théorème fondamental de l’analyse donne $f(x)=\int_0^x f'(t)\,dt$. L’inégalité de Cauchy-Schwarz appliquée à $1$ et $f'$ sur $[0,x]$ donne
$$
\boxed{|f(x)|\le\sqrt{x\int_0^x(f'(t))^2\,dt}.}
$$

### Q25
#### Solution

Pour $0<s<1$, intégrons $k_s'f'$ par parties sur $[0,s]$ et $[s,1]$. Les termes en $s$ se compensent par continuité de $k_s$ et de $f'$, et les termes en $0$ et $1$ sont nuls puisque $k_s$ y est nulle. Ainsi
$$
U(f)(s)=-\int_0^1 k_s(t)f''(t)\,dt.
$$
L’égalité vaut aussi aux extrémités car $k_0=k_1=0$. On a donc **$U(f)=-T(f'')$**. Par Q11 et Q12, cette fonction a pour dérivée seconde $f''$ et est nulle aux extrémités, tout comme $f$. Leur différence est affine et nulle en deux points distincts, donc **$U(f)=f$.**

### Q26
#### Solution

Pour $f\in E_1$, on peut intégrer $f'$ sur chaque morceau et sommer les accroissements, puisque $f$ est continue. Les deux pentes de $k_s$ donnent alors
$$
\begin{aligned}
U(f)(s)
&=(1-s)\int_0^s f'(t)\,dt-s\int_s^1 f'(t)\,dt\\
&=(1-s)(f(s)-f(0))-s(f(1)-f(s))\\
&=f(s).
\end{aligned}
$$
Cela vaut aussi pour $s=0$ et $s=1$. Ainsi **$U=\mathrm{Id}_{E_1}$.**

### Q27
#### Solution

Chaque $k_s$ appartient à $E_1$ : elle est continue, affine par morceaux et nulle aux extrémités. Q26 donne $(k_s\mid f)=f(s)$. Ainsi $|f(s)|\le N(k_s)N(f)$, ce qui prouve la continuité de l’évaluation. Les trois propriétés requises sont vérifiées ; **le noyau reproduisant de $E_1$ est**
$$
\boxed{K(s,t)=\min(s,t)-st.}
$$

### III.B – Un contre-exemple

### Q28
#### Solution

Pour $n\ge1$, soit $f_n(t)=t^n$. On a $\|f_n\|^2=1/(2n+1)\to0$, alors que $f_n(1)=1$. L’évaluation en $1$ n’est donc pas continue pour la norme considérée. **$E$ n’est pas un espace à noyau reproduisant sur $[0,1]$.**

### III.C – Fonctions développables en série entière

### Q29
#### Solution

La suite $(a_n)$ est bornée puisque $\sum a_n^2$ converge. Pour $|t|<1$, la série $\sum |a_n t^n|$ est majorée par la série géométrique $\sup_n|a_n|\sum |t|^n$, convergente. **Le rayon de convergence est donc supérieur ou égal à $1$.**

### Q30
#### Solution

Les suites de carré sommable forment un espace vectoriel réel, et les opérations sur les séries entières correspondent aux opérations sur leurs coefficients. Ainsi $E_2$ est un espace vectoriel de fonctions. Les coefficients sont uniques, car $a_n=f^{(n)}(0)/n!$. Par Cauchy-Schwarz, $\sum a_nb_n$ converge absolument, ce qui assure que la forme proposée est bien définie. Elle est bilinéaire, symétrique et positive. Si $\langle f,f\rangle=0$, tous les coefficients de $f$ sont nuls et donc $f=0$. **$E_2$ est un espace préhilbertien réel.**

### Q31
#### Solution

En testant la relation sur $t\mapsto t^n$, on voit que le coefficient d’ordre $n$ de $g_x$ doit être $x^n$. Comme $|x|<1$, la suite $(x^n)_{n\ge0}$ est de carré sommable. On obtient
$$
\boxed{g_x(t)=\sum_{n=0}^{\infty}x^nt^n=\frac1{1-xt}.}
$$
Pour toute $f\in E_2$ de coefficients $a_n$, on a bien $\langle g_x,f\rangle=\sum_{n\ge0}x^na_n=f(x)$.

### Q32
#### Solution

La norme de $g_x$ vérifie $\|g_x\|^2=\sum_{n\ge0}x^{2n}=1/(1-x^2)$. Par Q31 et Cauchy-Schwarz, l’évaluation en $x$ est donc continue. **$E_2$ est à noyau reproduisant sur $]-1,1[$, de noyau**
$$
\boxed{K_2(x,t)=\frac1{1-xt}.}
$$

### III.D – Autre exemple parmi les fonctions de classe $\mathcal C^1$ par morceaux

### Q33
#### Solution

À $x\in[0,a]$ fixé, $h_x(t)=\min(x,t)$ est continue, affine par morceaux et nulle en $0$, donc appartient à $E_3$. Sa dérivée vaut $1$ pour $t<x$ et $0$ pour $t>x$. Ainsi, pour toute $f\in E_3$,
$$
(h_x\mid f)=\int_0^x f'(t)\,dt=f(x).
$$
Cauchy-Schwarz assure la continuité de l’évaluation puisque $(h_x\mid h_x)=x$. **Le noyau reproduisant est $(x,t)\mapsto\min(x,t)$.**

### Q34
#### Solution

Comme $\varphi'<0$ sur le segment, le poids $1/(-\varphi')$ y est continu et strictement positif. Posons
$$
\boxed{(f\mid g)_4=\int_0^a\frac{f'(t)g'(t)}{-\varphi'(t)}\,dt.}
$$
Cette forme est bilinéaire symétrique positive. Si $(f\mid f)_4=0$, alors $f'=0$ sur chaque morceau ; $f$ est constante par continuité, puis nulle puisque $f(a)=0$.

Par décroissance de $\varphi$, la section $h_x(t)=\min(\varphi(x),\varphi(t))$ est constante égale à $\varphi(x)$ sur $[0,x]$ et coïncide avec $\varphi(t)$ sur $[x,a]$. Elle appartient à $E_4$ et
$$
(h_x\mid f)_4=-\int_x^a f'(t)\,dt=f(x).
$$
Cette représentation assure aussi la continuité de l’évaluation par Cauchy-Schwarz. **Le produit scalaire proposé convient.**

## Partie IV — Quelques résultats sur les espaces à noyau reproduisant

### IV.A – Continuité

### Q35
#### Solution

Par reproduction et Cauchy-Schwarz, $|f(x)|\le\|k_x\|\|f\|$. Si $k_x\ne0$, l’égalité est atteinte avec le vecteur unitaire $f=k_x/\|k_x\|$. Si $k_x=0$, l’évaluation est nulle, donc de norme nulle (avec la convention usuelle pour l’espace nul). Ainsi
$$
\boxed{N(V_x)=\sqrt{\langle k_x,k_x\rangle}.}
$$

### Q36
#### Solution

Par reproduction et symétrie du produit scalaire, $\langle k_x,k_y\rangle=K(x,y)=K(y,x)$. Par conséquent,
$$
\|k_x-k_y\|^2=K(x,x)+K(y,y)-2K(x,y).
$$
La continuité de $K$ entraîne que ce membre de droite tend vers $0$ lorsque $y\to x$. Or
$$
|f(x)-f(y)|\le\|k_x-k_y\|\|f\|.
$$
Ainsi **toute fonction de $E$ est continue sur $I$.**

### IV.B – Construction d’un espace à noyau reproduisant

### Q37
#### Solution

$T$ est linéaire et à valeurs dans $E$ par continuité de l’intégrande sur le carré compact. Notons $M=\ker T$. Puisque $M$ est de dimension finie, le projeté orthogonal $P_M h$ existe pour tout $h\in E$, et $h-P_M h\in M^\perp$. Or $T(h-P_M h)=Th$. La restriction de $T$ à $M^\perp$ est donc surjective sur $\operatorname{Im}T$. Son noyau est $M\cap M^\perp=\{0\}$, d’où **l’isomorphisme de $M^\perp$ sur $\operatorname{Im}T$.**

### Q38
#### Solution

La forme $\varphi$ est un produit scalaire sur $\operatorname{Im}T$, car elle est obtenue à partir de celui de $E$ par la bijection linéaire $S$. Posons $a_x(t)=A(x,t)$. Pour $h\in\ker T$, on a $\langle a_x,h\rangle=(Th)(x)=0$, donc $a_x\in(\ker T)^\perp$. Par définition de $K$, la section $k_x=K(x,\cdot)$ est $Ta_x$. Elle appartient à l’image et $Sk_x=a_x$. Pour $f\in\operatorname{Im}T$, il vient
$$
\begin{aligned}
\varphi(k_x,f)
&=\langle a_x,Sf\rangle\\
&=(T(Sf))(x)\\
&=f(x).
\end{aligned}
$$
Cauchy-Schwarz donne $|f(x)|\le\|a_x\|\sqrt{\varphi(f,f)}$. Les évaluations sont donc continues sur cet espace de fonctions. **Son noyau reproduisant est**
$$
\boxed{K(x,y)=\int_0^1 A(x,t)A(y,t)\,dt.}
$$

## Bilan

L’opérateur de la partie II associe à $f$ l’unique solution de $-v''=f$ nulle aux deux extrémités. Son noyau intégral devient un noyau reproduisant lorsqu’on munit $E_1$ du produit scalaire des dérivées. Plus généralement, la section $k_x$ représente l’évaluation en $x$ et sa norme donne la constante optimale dans la majoration de $|f(x)|$.

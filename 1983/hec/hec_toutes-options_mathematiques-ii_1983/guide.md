# HEC Toutes options — Mathématiques II 1983 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | xhigh · ultrafast | 04/12/2026 | — |

## Présentation du sujet

Les trois fonctions ont le même dénominateur $q(x)^n$, où $q(x)=1+x+x^2$, mais leurs numérateurs sont de degrés différents. La première partie étudie les trois courbes pour $n=1$. Les suivantes comparent leurs intégrales sur $[0,1]$ à des modèles faciles à intégrer, puis en calculent les valeurs exactes sur $[0,1]$ et sur $[0,+\infty[$. Les identités $q'=2x+1$ et $(q')^2=4q-3$ permettent de passer d’une intégrale à l’autre.

## Première partie

Le carré complété $q(x)=(x+1/2)^2+3/4$ assure la positivité du dénominateur sur toute la droite.

### Question 1

> [!INDICATION]
> Pour chaque dérivée, factoriser le numérateur. Vérifier les limites avant de dessiner dans un repère orthonormal.

#### Solution

Avec $q=1+x+x^2$, on a $f_1=1/q$, $g_1=x/q$, $h_1=x^2/q$, d’où

$$
f'_1=-\frac{2x+1}{q^2},\qquad g'_1=\frac{1-x^2}{q^2},\qquad h'_1=\frac{x(x+2)}{q^2}.
$$

Le dénominateur est positif. Le tableau donne, pour chaque fonction, les abscisses et les valeurs dans leur ordre de parcours.

| Fonction | Abscisses successives | Variations et valeurs |
|---|---|---|
| $f_1$ | $-\infty,\ -1/2,\ +\infty$ | $0\nearrow4/3\searrow0$ |
| $g_1$ | $-\infty,\ -1,\ 1,\ +\infty$ | $0\searrow-1\nearrow1/3\searrow0$ |
| $h_1$ | $-\infty,\ -2,\ 0,\ +\infty$ | $1\nearrow4/3\searrow0\nearrow1$ |

![Les trois fonctions rationnelles dans un même repère orthonormal.](figures/variations-1983.svg)

### Question 2

> [!INDICATION]
> Ramener les signes aux numérateurs des dérivées secondes.

> [!INDICATION]
> Pour un polynôme cubique, étudier ses deux extremums avant d’approcher chaque racine.

#### Solution

La dérivation donne

$$
f''_1=\frac{6x(x+1)}{q^3},\qquad
g''_1=\frac{2(x^3-3x-1)}{q^3},\qquad
h''_1=-\frac{2(x^3+3x^2-1)}{q^3}.
$$

Le premier numérateur s’annule en $-1$ et $0$ en changeant de signe. Pour $p(x)=x^3-3x-1$, la dérivée $3(x^2-1)$ a pour zéros $-1,1$. On a $p(-1)=1$ et $p(1)=-3$. Compte tenu des limites en $\pm\infty$, il existe trois racines simples, une sur chacun des trois intervalles de monotonie. Enfin $x^3+3x^2-1=-p(-1-x)$, donc trois nouvelles racines simples. **Il y a respectivement deux, trois et trois points d’inflexion.**

En approchant les racines de $p$ par dichotomie, on trouve $-1{,}53209$, $-0{,}34730$ et $1{,}87939$. Les ordonnées et les pentes s’obtiennent en évaluant la fonction et sa dérivée avant arrondi.

| Courbe | Abscisse | Ordonnée | Pente |
|---|---:|---:|---:|
| $f_1$ | $-1$ | $1$ | $1$ |
| $f_1$ | $0$ | $1$ | $-1$ |
| $g_1$ | $-1{,}53$ | $-0{,}84$ | $-0{,}41$ |
| $g_1$ | $-0{,}35$ | $-0{,}45$ | $1{,}47$ |
| $g_1$ | $1{,}88$ | $0{,}29$ | $-0{,}06$ |
| $h_1$ | $-2{,}88$ | $1{,}29$ | $0{,}06$ |
| $h_1$ | $-0{,}65$ | $0{,}55$ | $-1{,}47$ |
| $h_1$ | $0{,}53$ | $0{,}16$ | $0{,}41$ |

## Deuxième partie

Les trois intégrales $I_n,J_n,K_n$ sont prises de 0 à 1, avec numérateur $1,t,t^2$. Leur étude asymptotique repose sur le même encadrement du dénominateur.

### Question 1

> [!INDICATION]
> Multiplier chaque inégalité par des quantités positives. Chercher un produit remarquable pour la borne inférieure.

#### Solution

Pour $0\le x\le1$, $(1-x)q(x)=1-x^3\le1$ et $q(x)\ge1+x>0$. Ainsi

$$
\boxed{1-x\le\frac1{q(x)}\le\frac1{1+x}.}
$$

### Question 2

> [!INDICATION]
> Élever les bornes positives à la puissance n, puis intégrer.

> [!INDICATION]
> Multiplier le nouvel encadrement par n pour rechercher une limite finie.

#### Solution

Pour $n\ge2$,

$$
\frac1{n+1}=\int_0^1(1-t)^n\,dt\le I_n\le \int_0^1(1+t)^{-n}\,dt
=\frac{1-2^{1-n}}{n-1}\le\frac1{n-1}.
$$

Les deux bornes extrêmes multipliées par $n$ tendent vers 1. **$I_n\sim1/n$.**

### Question 3

> [!INDICATION]
> Utiliser les variables 1 moins t et 1 plus t dans les deux intégrales modèles.

#### Solution

Pour $n\ge3$, le changement $u=1-t$ donne $\int_0^1t(1-t)^n\,dt=1/(n+1)-1/(n+2)=1/((n+1)(n+2))$. Posons $H_j=\int_1^2 u^{-j}\,du=(1-2^{1-j})/(j-1)$ pour $j>1$. Avec $u=1+t$,

$$
\int_0^1\frac{t\,dt}{(1+t)^n}=H_{n-1}-H_n
=\frac{1-2^{2-n}}{n-2}-\frac{1-2^{1-n}}{n-1}.
$$

Cette expression est $1/((n-2)(n-1))+O(2^{-n})$, donc est équivalente à $1/n^2$, comme la première intégrale. Par II.1, ces deux intégrales encadrent $J_n$. **$J_n\sim1/n^2$.**

### Question 4

> [!INDICATION]
> Reprendre les deux substitutions avec le carré du numérateur. Grouper les fractions avant de prendre un équivalent.

#### Solution

Pour $n\ge4$, après $u=1-t$,

$$
\int_0^1 t^2(1-t)^n\,dt=\frac1{n+1}-\frac2{n+2}+\frac1{n+3}
=\frac{2}{(n+1)(n+2)(n+3)}.
$$

Après $u=1+t$, l’autre intégrale vaut

$$
\int_0^1\frac{t^2\,dt}{(1+t)^n}
=H_{n-2}-2H_{n-1}+H_n
=\frac{1-2^{3-n}}{n-3}-2\frac{1-2^{2-n}}{n-2}+\frac{1-2^{1-n}}{n-1}.
$$

En réunissant les termes sans puissance de 2, on trouve $2/((n-3)(n-2)(n-1))+O(2^{-n})$. Les deux intégrales sont équivalentes à $2/n^3$ et encadrent $K_n$. **$K_n\sim2/n^3$.**

> [!PIEGE]
> Chacune des trois fractions de l’intégrale supérieure est d’ordre $1/n$. Prendre leur équivalent séparément effacerait le premier terme qui subsiste dans la somme.

## Troisième partie

On conserve les intégrales sur $[0,1]$. Le terme de bord dans la relation de récurrence provient des valeurs $q(0)$ et $q(1)$.

### Question 1

> [!INDICATION]
> Compléter le carré au dénominateur et ramener la primitive à une arctangente.

#### Solution

On obtient

$$
I_1=\left[\frac2{\sqrt3}\arctan\frac{2t+1}{\sqrt3}\right]_0^1
=\frac2{\sqrt3}\left(\frac\pi3-\frac\pi6\right)
=\boxed{\frac{\pi\sqrt3}{9}}.
$$

### Question 2

> [!INDICATION]
> Différencier le produit du numérateur 2t+1 et de la puissance inverse de q.

> [!INDICATION]
> Remplacer le carré de 2t+1 par une expression affine de q.

#### Solution

Puisque $(2t+1)^2=4q(t)-3$, on a

$$
\left(\frac{2t+1}{q(t)^n}\right)'=(2-4n)q(t)^{-n}+3nq(t)^{-n-1}.
$$

Après intégration sur $[0,1]$, le membre de gauche vaut $3^{1-n}-1$. Ainsi

$$
\boxed{I_{n+1}=\frac{2(2n-1)}{3n}I_n+\frac1n(3^{-n}-1/3).}
$$

En posant $L=\pi\sqrt3$, les trois substitutions successives donnent

| Intégrale | Valeur exacte | Au millième |
|---|---|---:|
| $I_2$ | $2L/27$ | $0{,}403$ |
| $I_3$ | $-1/9+2L/27$ | $0{,}292$ |
| $I_4$ | $-2/9+20L/243$ | $0{,}226$ |

### Question 3

> [!INDICATION]
> Écrire 2t comme la dérivée de q moins une constante, puis exprimer le carré en fonction de q et de t.

> [!INDICATION]
> Le cas n égal à un donne un logarithme.

#### Solution

L’identité $2t=q'(t)-1$ donne $2J_n+I_n=\int_0^1 q'(t)q(t)^{-n}\,dt=B_n$, où $B_1=\ln3$ et $B_n=(1-3^{1-n})/(n-1)$ pour $n\ge2$. L’identité $t^2=q(t)-t-1$ donne alors, avec $I_0=1$,

$$
\boxed{J_n=\frac{B_n-I_n}{2},\qquad K_n=I_{n-1}-\frac{B_n+I_n}{2}.}
$$

En conservant $L=\pi\sqrt3$, les valeurs sont

| $n$ | $J_n$ | Au millième | $K_n$ | Au millième |
|---:|---|---:|---|---:|
| $1$ | $\ln(3)/2-L/18$ | $0{,}247$ | $1-\ln(3)/2-L/18$ | $0{,}148$ |
| $2$ | $1/3-L/27$ | $0{,}132$ | $-1/3+2L/27$ | $0{,}070$ |
| $3$ | $5/18-L/27$ | $0{,}076$ | $-1/6+L/27$ | $0{,}035$ |

## Quatrième partie

La borne supérieure devient infinie. La convergence doit être établie avant d’appliquer les identités de la partie III.

### Question 1

> [!INDICATION]
> Comparer chaque intégrande à une puissance de t en l’infini.

#### Solution

En 0, toutes les fonctions sont continues. En $+\infty$ elles sont respectivement équivalentes à $t^{-2n}$, $t^{1-2n}$ et $t^{2-2n}$. L’intégrale de $t^p$ converge à l’infini lorsque $p<-1$. Pour $n$ entier positif, **$I'_n$ converge pour $n\ge1$, et $J'_n,K'_n$ pour $n\ge2$**. Les deux autres intégrales du rang 1 divergent vers $+\infty$.

### Question 2

> [!INDICATION]
> Recalculer les termes aux bornes dans les formules de la partie III.

> [!INDICATION]
> Pour le second et le troisième numérateur, employer les identités de III.3 uniquement dans les cas convergents.

#### Solution

Avec $L=\pi\sqrt3$, l’arctangente de III.1 tend vers $\pi/2$ en $+\infty$, d’où $I'_1=2L/9$. Pour $n\ge1$, $(2t+1)/q(t)^n\to0$, donc l’intégration de l’identité de III.2 donne $I'_{n+1}=2(2n-1)I'_n/(3n)-1/(3n)$. Pour $n\ge2$, $\int_0^{+\infty}q'(t)q(t)^{-n}\,dt=1/(n-1)$. Ainsi $J'_n=(1/(n-1)-I'_n)/2$ et $K'_n=I'_{n-1}-I'_n-J'_n$. Les résultats sont

| $n$ | $I'_n$ | $J'_n$ | $K'_n$ |
|---:|---|---|---|
| $1$ | $2L/9$ | diverge | diverge |
| $2$ | $-1/3+4L/27$ | $2/3-2L/27$ | $-1/3+4L/27$ |
| $3$ | $-1/2+4L/27$ | $1/2-2L/27$ | $-1/3+2L/27$ |

## Bilan

Les trois intégrales sont concentrées près de zéro quand $n$ augmente. Chaque facteur supplémentaire de $t$ y change l’ordre de grandeur, comme le prouvent les encadrements obtenus. Le calcul exact repose sur une autre observation, la relation entre $q$ et le carré de sa dérivée. En changeant la borne d’intégration, cette relation reste valable, mais le terme de bord et les cas de convergence doivent être recalculés.

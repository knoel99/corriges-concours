# HEC Option générale — Mathématiques I 1981 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · ultrafast | 04/12/2026 | — |

## Présentation du sujet

L'épreuve part d'une probabilité conditionnelle pour obtenir une équation différentielle. Sa séparation conduit à une intégrale impropre dont le comportement aux deux bornes détermine celui d'une fonction de répartition. La dernière partie, indépendante, étudie une intégrale comme fonction de l'exposant. Les notations du sujet imposent $\alpha>0$ et $f(t)>0$. Pour préparer les passages à la limite, repérer à chaque fois quelle borne est singulière et quel paramètre varie.

## Partie I

La continuité de la répartition permet de traiter sans différence les événements obtenus en incluant ou en excluant une borne.

### Question 1

> [!INDICATION]
> Écrire la probabilité conditionnelle au moyen de deux valeurs de $F$.

> [!INDICATION]
> Justifier la disparition de la probabilité au point $t$.

#### Solution

La continuité de $F$ donne $P(X=t)=0$. Pour $h>0$, l'intersection des deux événements a donc pour probabilité $F(t+h)-F(t)$. La probabilité du conditionnement vaut $1-F(t)>0$ puisque le conditionnement est défini. En divisant le quotient par $h$ et en passant à la limite, on obtient $F'(t)/(1-F(t))=f(t)F(t)^\alpha$, soit

$$\boxed{F'(t)=f(t)F(t)^\alpha(1-F(t)),\quad t>0.}$$

### Question 2

> [!INDICATION]
> Étudier la limite de la dérivée à droite, puis revenir à un taux d'accroissement.

#### Solution

Comme $F(0)=0$, la continuité de $f,F$ et $\alpha>0$ donnent $F'(t)\to0$ lorsque $t\downarrow0$. Pour $h>0$, le théorème des accroissements finis sur $[0,h]$ fournit $c_h\in]0,h[$ tel que $(F(h)-F(0))/h=F'(c_h)$. Par passage à la limite, **$F'_d(0)=0$**.

## Partie II

La solution considérée prend ses valeurs dans $[0,1[$ et ne s'annule qu'en 0. Une intégrale de $f$ détermine implicitement $F$.

### Question 1

> [!INDICATION]
> Examiner le signe de chacun des trois facteurs de $F'$ pour $x>0$.

#### Solution

Pour $x>0$, $f(x)>0$ et $0<F(x)<1$, donc $F'(x)>0$. La stricte croissance sur $]0,+\infty[$ s'étend à 0, puisque $F(0)=0<F(x)$. Bornée par 1, **$F$ possède une limite $L\in]0,1]$**, strictement positive puisque $L\geq F(1)>0$.

### Question 2.a

> [!INDICATION]
> Dériver une intégrale à borne inférieure variable.

> [!INDICATION]
> Remplacer $F'$ en utilisant I.1.

#### Solution

Fixons $x>0$. Pour $0<y\leq x$, les intégrandes sont continues sur les segments d'intégration. Le théorème fondamental et la règle de dérivation composée donnent, à gauche pour $y=x$,

$$H'(y)=-\frac{F'(y)}{F(y)^\alpha(1-F(y))}+f(y)=0.$$

**$H$ est constante, égale à $H(x)=0$.**

### Question 2.b

> [!INDICATION]
> Faire tendre $y$ vers zéro dans l'égalité donnée par 2.a.

> [!INDICATION]
> Près de zéro, à quelle puissance de $t$ l'intégrande est-elle équivalente ?

#### Solution

Lorsque $y\downarrow0$, $F(y)\downarrow0$ et $\int_y^x f\to\int_0^x f$ par continuité. Il vient

$$\boxed{\int_0^{F(x)}\frac{dt}{t^\alpha(1-t)}=\int_0^x f(t)\,dt.}$$

L'intégrale de gauche converge donc. Son intégrande est équivalente à $t^{-\alpha}$ en 0, qui est intégrable exactement pour $\alpha<1$. Ainsi **$0<\alpha<1$**.

### Question 2.c

> [!INDICATION]
> Examiner l'autre borne de l'intégrale séparée.

#### Solution

Si $F(x)\to1$, l'intégrale de gauche croît vers $+\infty$ puisque son intégrande est équivalente à $1/(1-t)$ en 1. Par l'identité précédente, **$\int_0^{+\infty} f(t)\,dt$ diverge vers $+\infty$**.

### Question 3.a

> [!INDICATION]
> Chercher une substitution qui efface le dénominateur de l'exposant.

#### Solution

Écrivons $\alpha=p/q$ avec $0<p<q$ entiers. Poser $t=u^q$ transforme l'intégrale en

$$\boxed{q\int_0^{F(x)^{1/q}}\frac{u^{q-p-1}}{1-u^q}\,du,}$$

dont l'intégrande est une fraction rationnelle.

### Question 3.b

> [!INDICATION]
> Avec $t=u^2$, décomposer en fractions simples, puis résoudre l'équation obtenue.

#### Solution

Notons $A(x)=\int_0^x f(t)\,dt$. Pour $\alpha=1/2$, on a $A(x)=\int_0^{\sqrt{F(x)}}2\,du/(1-u^2)=\ln((1+\sqrt F)/(1-\sqrt F))$, où $F=F(x)$. En isolant $\sqrt F$, on trouve

$$\boxed{F(x)=\left(\frac{e^{A(x)}-1}{e^{A(x)}+1}\right)^2=\tanh^2(A(x)/2).}$$

Dans la transcription, le nom de la fonction précédant l'exposant 2 est absent. Le calcul détermine cette fonction. Pour $f(x)=1/(x+1)$, $A(x)=\ln(x+1)$ et **$F(x)=x^2/(x+2)^2$**.

### Question 4.a

> [!INDICATION]
> Soustraire le terme dominant sous l'intégrale avant de développer.

> [!INDICATION]
> Borner le reste de la somme géométrique sur $[0,x]$.

#### Solution

Pour $0<x<1$,

$$G(x)-\frac{x^{1-\alpha}}{1-\alpha}=\int_0^x\frac{t^{1-\alpha}}{1-t}\,dt.$$

En écrivant $1/(1-t)=\sum_{j=0}^n t^j+t^{n+1}/(1-t)$, le reste intégré est $O(x^{n+3-\alpha})$ en 0, car $1/(1-t)$ est borné pour $0\leq t\leq x\leq1/2$. Après multiplication par $x^{\alpha-2}$,

$$\boxed{x^{\alpha-2}G(x)-\frac1{x(1-\alpha)}=\sum_{j=0}^n\frac{x^j}{j+2-\alpha}+O(x^{n+1}).}$$

### Question 4.b

> [!INDICATION]
> Réunir l'équivalent de $G$ et celui de l'intégrale d'une fonction continue au voisinage de zéro.

#### Solution

On a $G(y)\sim y^{1-\alpha}/(1-\alpha)$ et $A(x)\sim xf(0)$ car $f(0)\ne0$. Comme $F(x)\to0$ et $G(F(x))=A(x)$,

$$\boxed{F(x)\sim \big((1-\alpha)f(0)x\big)^{1/(1-\alpha)}\quad (x\downarrow0).}$$

### Question 5

> [!INDICATION]
> Retrancher la primitive de $1/(1-t)$ et étudier le signe de l'intégrande résiduelle.

> [!INDICATION]
> Entre 0 et 1, comparer $t^\alpha$ à $t$.

#### Solution

En posant $B(x)=-\ln(1-x)$, on trouve $G(x)-B(x)=\int_0^x t^{-\alpha}(1-t^\alpha)/(1-t)\,dt$. Pour $0<t<1$, $t<t^\alpha<1$, donc l'intégrande est positive et inférieure à $t^{-\alpha}$. Ainsi, pour $0\leq x<1$,

$$B(x)\leq G(x)< B(x)+\frac1{1-\alpha},$$

car $\int_0^x t^{-\alpha}\,dt=x^{1-\alpha}/(1-\alpha)<1/(1-\alpha)$. Avec $x$ remplacé par $F(x)$, $G(F(x))=A(x)$. En isolant $F(x)$ après exponentiation, on obtient

$$\boxed{1-e^{1/(1-\alpha)-A(x)}<F(x)\leq 1-e^{-A(x)}.}$$

### Question 6

> [!INDICATION]
> Utiliser la minoration de 5 à l'infini.

> [!INDICATION]
> Vérifier ensuite les propriétés d'une répartition sur toute la droite.

#### Solution

Si $A(x)\to+\infty$, la borne inférieure tend vers 1 et $F(x)\to1$. Prolongée par zéro sur les négatifs, $F$ est croissante, continue, et a les limites 0 et 1 aux deux infinis. C'est donc **une fonction de répartition**. Concrètement, si $U$ suit une loi uniforme sur $]0,1[$, la variable $F^{-1}(U)$, définie grâce à la stricte croissance et aux limites de $F$, a cette répartition.

## Partie III

Le paramètre $z$ figure à l'exposant, tandis que $x_0$ reste fixé dans $]0,1[$. La singularité à l'origine détermine le domaine de $g$.

### Question 1

> [!INDICATION]
> Comparer à une intégrale de puissance.

> [!INDICATION]
> Pour un exposant entier, soustraire l'intégrande d'exposant zéro et utiliser la somme géométrique.

#### Solution

En 0, $t^z/(1-t)\sim t^z$, donc $g$ existe exactement pour **$z>-1$**. On a $g(0)=-\ln(1-x_0)$ et $g(1)=-\ln(1-x_0)-x_0$. Pour $n\geq1$, $(1-t^n)/(1-t)=\sum_{k=0}^{n-1}t^k$, donc

$$\boxed{g(n)=-\ln(1-x_0)-\sum_{k=1}^n x_0^k/k.}$$

La somme vide redonne le cas $n=0$.

### Question 2.a

> [!INDICATION]
> Pour un $t$ fixé entre 0 et $x_0$, dans quel sens varie $t^z$ ?

#### Solution

Pour $z_1<z_2$, $t^{z_1}>t^{z_2}$ sur $]0,x_0]$, car $t<1$. Le poids est positif et les intégrales convergent, donc **$g(z_1)>g(z_2)$**.

### Question 2.b

> [!INDICATION]
> Encadrer le facteur $1/(1-t)$ par deux constantes avant d'intégrer.

#### Solution

Entre 0 et $x_0$, le facteur appartient à $[1,1/(1-x_0)]$. Ainsi

$$\boxed{\frac{x_0^{z+1}}{z+1}\leq g(z)\leq\frac{x_0^{z+1}}{(z+1)(1-x_0)}.}$$

Quand $z\downarrow-1$, la borne inférieure tend vers $+\infty$. Quand $z\to+\infty$, la borne supérieure tend vers 0. Ce sont donc les deux limites de $g$.

### Question 2.c

> [!INDICATION]
> Utiliser la valeur de $g(n)$ trouvée à la question 1, puis faire tendre l'entier $n$ vers l'infini.

#### Solution

Comme $g(n)\to0$, les sommes partielles de III.1 convergent et

$$\boxed{\sum_{k=1}^{\infty}\frac{x_0^k}{k}=-\ln(1-x_0).}$$

### Question 3

> [!INDICATION]
> Contrôler le logarithme près de zéro par une faible puissance négative.

#### Solution

Pour $j=1,2$ et $0<\varepsilon<z+1$, $t^\varepsilon|\ln t|^j$ reste borné près de 0. L'intégrande en valeur absolue est donc majorée, près de 0, par une constante fois $t^{z-\varepsilon}$, dont l'exposant est supérieur à $-1$. Loin de 0, elle est continue. **Les deux intégrales convergent absolument.**

### Question 4.a

> [!INDICATION]
> Appliquer Taylor avec reste à l'exponentielle en $h\ln t$.

> [!INDICATION]
> Conserver ensuite le poids de l'intégrale dans chacun des termes.

#### Solution

La formule de Taylor à l'ordre 1 appliquée à $s\mapsto e^s$ en $s=h\ln t$ donne, pour $0<t\leq x_0$, un $\theta(t)\in]0,1[$ tel que $t^h-1-h\ln t=h^2(\ln t)^2t^{\theta(t)h}/2$. On peut choisir $\theta(t)=\ln(2(e^s-1-s)/s^2)/s$ pour $s=h\ln t\ne0$, ce qui rend le choix continu. Après multiplication par $t^z/(h(1-t))$ et intégration, on trouve

$$\frac{g(z+h)-g(z)}h-\int_0^{x_0}\frac{t^z\ln t}{1-t}\,dt=\frac h2\int_0^{x_0}\frac{(\ln t)^2t^{z+\theta(t)h}}{1-t}\,dt.$$

La transcription omet le facteur $1/(1-t)$ dans le dernier membre. Il provient du poids définissant $g$. Les intégrales convergent puisque $z+\theta(t)h$ est compris entre $z$ et $z+h$, tous deux supérieurs à $a>-1$.

### Question 4.b

> [!INDICATION]
> Utiliser un exposant fixe inférieur à $z$ et $z+h$ pour majorer le reste uniformément.

#### Solution

Sur $]0,x_0]$, $t^{z+\theta(t)h}\leq t^a$. L'intégrale du reste en valeur absolue, sans le facteur $h/2$, est donc bornée par $\int_0^{x_0}(\ln t)^2t^a/(1-t)\,dt$, finie par III.3. Le reste tend vers zéro avec $h$. On en déduit

$$\boxed{g'(z)=\int_0^{x_0}\frac{t^z\ln t}{1-t}\,dt.}$$

> [!METHODE]
> Fixer $a$ avant de choisir $h$ donne une majoration valable à droite et à gauche de $z$.

### Question 4.c

> [!INDICATION]
> Pour quels $z$ peut-on trouver $a$ entre $-1$ et $z$ ?

#### Solution

Pour chaque $z>-1$, on choisit $-1<a<z$. Le raisonnement vaut pour tout $h$ assez petit avec $z+h>a$. Ainsi **$g$ est dérivable sur tout $]-1,+\infty[$**.

### Question 5

> [!INDICATION]
> Placer les deux asymptotes, l'ordonnée à l'origine, puis déterminer comment la pente varie.

#### Solution

La courbe est positive, décroissante, d'asymptote verticale $z=-1$ et d'asymptote horizontale $y=0$ à droite. Elle passe par $(0,-\ln(1-x_0))$. Dans l'expression de $g'$, $t^z$ diminue quand $z$ augmente tandis que $\ln t<0$. Donc $g'$ est strictement croissante et la courbe est **strictement convexe**. Voici un tracé en repère orthonormé pour $x_0=1/2$.

![Graphe de g pour x₀ = 1/2, asymptote verticale en −1 et horizontale en 0](figures/graphe-integrale.svg)

## Bilan

Séparer les variables a permis de caractériser la solution positive à l'aide de $G$. La singularité en 0 fixe les exposants possibles et fournit un équivalent de $F$ au départ. En fin d'épreuve, le même examen de l'intégrabilité permet de dériver sous le signe intégral, à condition de choisir une majoration uniforme pour les exposants voisins.

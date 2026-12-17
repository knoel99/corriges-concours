# X-ENS PC — Mathématiques 2012 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

La composition de mathématiques X-ENS PC 2012 dure quatre heures, calculatrices interdites. Elle étudie l'existence et le comportement asymptotique des solutions de systèmes différentiels autonomes.

Le préliminaire construit la norme d'opérateur (Q1–Q2). La première partie résout une équation logistique (Q3–Q4). La deuxième construit le flot linéaire, établit la variation des constantes et relie le spectre à la décroissance des solutions (Q5–Q11). La troisième étudie des trajectoires dans le plan et démontre la stabilité exponentielle locale d'un équilibre à partir de sa linéarisation (Q12–Q14).

## Préliminaire

### Q1

#### Solution

Pour chaque $A$, l'application $x\mapsto\|Ax\|$ est continue sur la boule unité, qui est fermée et bornée en dimension finie. Par le théorème des bornes atteintes, le supremum qui définit $|||A|||$ est donc fini et atteint. L'homogénéité de la norme euclidienne donne $|||cA|||=|c|\,|||A|||$ pour tout réel $c$.

Pour $\|x\|\le 1$, l'inégalité triangulaire donne $\|(A+B)x\|\le\|Ax\|+\|Bx\|\le |||A|||+|||B|||$. En prenant le supremum, on obtient l'inégalité triangulaire pour $|||\cdot|||$.

Si $|||A|||=0$, alors $Ae_j=0$ pour chaque vecteur $e_j$ de la base canonique. Ainsi $A=0$. Réciproquement, $|||0|||=0$. **L'application $|||\cdot|||$ est une norme.**

### Q2

#### Solution

Pour $x\ne 0$, on applique la définition au vecteur $x/\|x\|$. On obtient, avec aussi le cas $x=0$,

$$
\|Ax\|\le |||A|||\,\|x\|.
$$

Il en résulte que $\|ABx\|\le |||A|||\,\|Bx\|\le |||A|||\,|||B|||\,\|x\|$. En prenant le supremum sur la boule unité, on obtient

$$
\boxed{|||AB|||\le |||A|||\,|||B|||}.
$$

## Première partie : un exemple en dimension 1

### Q3

#### Solution

Le champ $u\mapsto au(1-u/b)$ est polynomial, donc de classe $\mathcal C^1$ sur $\mathbb R$. Le théorème 1 appliqué à la donnée $(0,y_0)$ donne **une unique solution maximale** sur un intervalle ouvert $I$ contenant $0$.

### Q4

#### Solution

**a)** Les fonctions constantes de valeurs $0$ et $b$ sont des solutions globales. Si la trajectoire atteignait l'une de ces valeurs à un instant $t_*\in I$, l'unicité de la solution maximale pour la donnée en $t_*$ s'appliquerait. La trajectoire serait constante, alors que $y_0$ est strictement entre les deux équilibres.

Par continuité sur l'intervalle $I$, **$y(t)\in ]0,b[$ pour tout $t\in I$.**

**b)** Sur $]0,b[$, posons $F(v)=\int_{y_0}^{v}\frac{\mathrm du}{u(1-u/b)}$. Par la règle de dérivation d'une composée et l'équation différentielle, $(F\circ y)'=a$. Comme $F(y(0))=0$, on obtient

$$
\boxed{\int_{y_0}^{y(t)}\frac{\mathrm du}{u(1-u/b)}=at}.
$$

**c)** L'intégrande vaut $1/u+1/(b-u)$. La primitive $\log\bigl(u/(b-u)\bigr)$ donne

$$
\log\frac{y(t)}{b-y(t)}-\log\frac{y_0}{b-y_0}=at.
$$

En isolant $y(t)$, on trouve sur $I$

$$
\boxed{y(t)=\frac{b}{1+\dfrac{b-y_0}{y_0}e^{-at}}}.
$$

Le dénominateur est strictement positif sur $\mathbb R$. Le membre de droite y définit une fonction $\widehat y$ à valeurs dans $]0,b[$ qui satisfait $F(\widehat y(t))=at$.

En dérivant cette identité, on retrouve l'équation différentielle. Cette solution prolonge $y$, donc **$I=\mathbb R$** par maximalité.

**d)** Le coefficient $(b-y_0)/y_0$ est positif et $a>0$. Dans la formule précédente, $e^{-at}$ tend vers $0$ à droite et vers $+\infty$ à gauche. Ainsi

$$
\boxed{\lim_{t\to+\infty}y(t)=b}.
$$

$$
\boxed{\lim_{t\to-\infty}y(t)=0}.
$$

## Deuxième partie : le cas linéaire

### Q5

#### Solution

Le théorème 1 donne des solutions maximales globales. Toute combinaison linéaire de deux solutions est une solution globale avec la combinaison correspondante pour donnée initiale. Par unicité, $Y_0\mapsto\varphi_A(t;Y_0)$ est donc linéaire.

Si une solution vaut zéro à un instant $t$, l'unicité pour la donnée $(t,0)$ l'identifie à la solution nulle. On en déduit $Y_0=0$ et l'application est injective et, en dimension finie, bijective. Notons $e_A(t)$ sa matrice dans la base canonique. On obtient alors

$$
\boxed{\varphi_A(t;Y_0)=e_A(t)Y_0},
$$

avec $e_A(t)\in GL_n(\mathbb R)$ pour tout $t$.

### Q6

#### Solution

**a)** Chaque colonne de $e_A(t)$ est la valeur en $t$ de la solution issue du vecteur correspondant de la base canonique. Ces colonnes sont de classe $\mathcal C^1$ et vérifient l'équation différentielle. Donc $e_A$ est de classe $\mathcal C^1$ et

$$
\boxed{e_A'(t)=Ae_A(t)}.
$$

**b)** La condition initiale donne $e_A(0)=I_n$. Fixons un temps $s$ et un vecteur $x$. Les trajectoires $t\mapsto e_A(t+s)x$ et $t\mapsto e_A(t)e_A(s)x$ résolvent la même équation. Elles ont la même valeur $e_A(s)x$ à l'instant zéro. L'unicité donne

$$
\boxed{e_A(t+s)=e_A(t)e_A(s)}.
$$

L'échange de $t$ et $s$ donne également $e_A(t+s)=e_A(s)e_A(t)$.

**c)** Avec $s=-t$, le produit vaut $I_n$. Par conséquent,

$$
\boxed{e_A(-t)=e_A(t)^{-1}}.
$$

### Q7

#### Solution

**a)** Posons $B=P^{-1}AP$. La fonction $t\mapsto P^{-1}e_A(t)Px$ vérifie $X'=BX$ et a pour donnée initiale $x$. L'unicité donne

$$
\boxed{e_B(t)=P^{-1}e_A(t)P}.
$$

**b)** Pour $A=\operatorname{diag}(\lambda_1,\ldots,\lambda_n)$, chaque coordonnée vérifie $Y_i'=\lambda_i Y_i$. On a donc $Y_i(t)=e^{\lambda_i t}Y_i(0)$, d'où

$$
\boxed{e_A(t)=\operatorname{diag}(e^{t\lambda_1},\ldots,e^{t\lambda_n})}.
$$

**c)** Le polynôme caractéristique $X^2-5X+6$ a pour racines $2$ et $3$. Des vecteurs propres associés, dans cet ordre, ont pour coordonnées $(1,1)$ et $(2,1)$.

En les prenant pour colonnes de $P$, on a $P^{-1}AP=\operatorname{diag}(2,3)$ avec

$$
P=\begin{pmatrix}1&2\\1&1\end{pmatrix}.
$$

$$
P^{-1}=\begin{pmatrix}-1&2\\1&-1\end{pmatrix}.
$$

Le produit $P\operatorname{diag}(e^{2t},e^{3t})P^{-1}$ donne

$$
\boxed{e_A(t)=\begin{pmatrix}
2e^{3t}-e^{2t}&2e^{2t}-2e^{3t}\\
e^{3t}-e^{2t}&2e^{2t}-e^{3t}
\end{pmatrix}}.
$$

### Q8

#### Solution

**a)** Posons $H(t)=\alpha+\beta\int_0^t\phi(s)\,\mathrm ds$ et $F(t)=e^{-\beta t}H(t)$. La fonction $F$ est de classe $\mathcal C^1$ et

$$
F'(t)=\beta e^{-\beta t}\bigl(\phi(t)-H(t)\bigr).
$$

Par hypothèse $\phi(t)\le H(t)$, donc $F'(t)\le 0$. Il suit que $F(t)\le F(0)=\alpha$, puis

$$
\boxed{\phi(t)\le\alpha e^{\beta t}}.
$$

**b)** Si $A=0$, alors $e_0(t)=I_n$ et la borne est immédiate. Supposons $A\ne 0$, fixons $x\ne 0$ et posons $Y(t)=e_A(t)x$.

Pour $t\ge 0$, intégrons $Y'=AY$ et utilisons la majoration vectorielle de Q2. On obtient

$$
\|Y(t)\|\le\|x\|+|||A|||\int_0^t\|Y(s)\|\,\mathrm ds.
$$

Q8a donne $\|Y(t)\|\le\|x\|e^{|||A|||t}$, également vrai pour $x=0$. Pour les temps négatifs, la trajectoire $u\mapsto e_A(-u)x$ résout $Y'=-AY$ et vaut $x$ à l'instant zéro.

Ainsi $e_A(-u)=e_{-A}(u)$ et $|||-A|||=|||A|||$. En prenant le supremum sur la boule unité, on obtient dans les deux sens du temps

$$
\boxed{|||e_A(t)|||\le e^{|||A|||\,|t|}}.
$$

### Q9

#### Solution

**a)** L'intégrande $s\mapsto e_A(-s)g(s)$ est continu sur $\mathbb R$. L'intégrale orientée existe pour tout $t$ et dépend de $t$ de façon $\mathcal C^1$. Posons

$$
Z(t)=e_A(t)\left(Z_0+\int_0^t e_A(-s)g(s)\,\mathrm ds\right).
$$

On a $Z(0)=Z_0$. En dérivant le produit, Q6 donne

$$
Z'(t)=AZ(t)+e_A(t)e_A(-t)g(t).
$$

D'où $Z'=AZ+g$, comme voulu.

**b)** Soit $\widetilde Z$ une autre solution sur $I$. La différence $D=\widetilde Z-Z$ vérifie $D'=AD$ et $D(0)=0$.

En dérivant en $s=0$ l'identité $e_A(t)e_A(s)=e_A(s)e_A(t)$, on obtient $e_A(t)A=Ae_A(t)$. Ainsi

$$
\frac{\mathrm d}{\mathrm dt}\bigl(e_A(-t)D(t)\bigr)
=-Ae_A(-t)D(t)+e_A(-t)AD(t).
$$

Ce membre est nul par commutation. Le produit est constant sur $I$ et vaut $0$ en $0$. L'inversibilité de $e_A(-t)$ donne **$\widetilde Z=Z$ sur $I$.**

### Q10

#### Solution

**a)** Posons $w(t)=e^{at}y(t)$, $h(t)=e^{at}g(t)$ et $\mu=-\lambda-a>0$. On a $w'=-\mu w+h$ et $h(t)\to 0$ à $+\infty$.

Pour $\varepsilon>0$, choisissons $M$ au-delà duquel $|h(s)|\le\varepsilon$.

En intégrant $(e^{\mu s}w(s))'=e^{\mu s}h(s)$ de $M$ à $t\ge M$, on obtient

$$
w(t)=e^{-\mu(t-M)}w(M)+\int_M^t e^{-\mu(t-s)}h(s)\,\mathrm ds.
$$

L'intégrale du noyau positif vaut $(1-e^{-\mu(t-M)})/\mu$, donc

$$
|w(t)|\le e^{-\mu(t-M)}|w(M)|+\frac{\varepsilon}{\mu}.
$$

La limite supérieure de $|w(t)|$ à l'infini est donc au plus $\varepsilon/\mu$, pour tout $\varepsilon>0$. On en déduit $w(t)\to 0$, soit **$y(t)=o_{+\infty}(e^{-at})$.**

**b)** La dernière coordonnée vérifie $Y_n'=\lambda_nY_n$ et $Y_n(t)=e^{\lambda_n t}Y_n(0)$. Elle est donc $o_{+\infty}(e^{-at})$ puisque $\lambda_n<-a$.

Supposons la propriété acquise pour toutes les coordonnées d'indice strictement supérieur à $i$. Le terme $g_i(t)=\sum_{j=i+1}^n A_{ij}Y_j(t)$ est de classe $\mathcal C^1$ et est lui aussi $o_{+\infty}(e^{-at})$. Comme

$$
Y_i'=\lambda_iY_i+g_i,
$$

Q10a donne la propriété pour $Y_i$. La récurrence descendante et l'inégalité $\|Y(t)\|\le\sum_{i=1}^n|Y_i(t)|$ donnent **$\|Y(t)\|=o_{+\infty}(e^{-at})$.**

**c)** Le polynôme caractéristique de $A$ est scindé sur $\mathbb R$, donc $A$ est trigonalisable sur ce corps. Il existe ainsi une matrice inversible $P$ telle que $T=P^{-1}AP$ soit triangulaire supérieure.

Choisissons $0<a<-\max_i\lambda_i$, où les $\lambda_i$ sont les coefficients diagonaux de $T$.

Par Q10b, chacune des colonnes $e_T(t)e_j$ est de norme $o_{+\infty}(e^{-at})$. Pour $\|x\|\le 1$, chaque coordonnée est de valeur absolue au plus $1$. En exprimant $e_T(t)x$ comme combinaison linéaire des colonnes de $e_T(t)$, on obtient

$$
\|e_T(t)x\|\le \sum_j\|e_T(t)e_j\|.
$$

Cette borne indépendante de $x$ donne $|||e_T(t)|||=o_{+\infty}(e^{-at})$. Puis $e_A(t)=Pe_T(t)P^{-1}$ par Q7a, de sorte que Q2 donne

$$
\boxed{|||e_A(t)|||=o_{+\infty}(e^{-at})}.
$$

### Q11

#### Solution

**a)** Toute valeur propre complexe $\lambda$ vérifie $\lambda^2=-1$, car $A^2=-I_n$. Le polynôme caractéristique est réel, donc ses racines non réelles viennent par paires conjuguées de même multiplicité.

**Les valeurs propres sont $i$ et $-i$. Chacune a pour multiplicité algébrique $n/2$, et $n$ est pair.**

**b)** L'orthogonalité donne $A^{\mathsf T}=A^{-1}$. Puis $A^2=-I_n$ donne $A^{-1}=-A$. Pour $Y(t)=e_A(t)x$, on a donc $\langle Y(t),AY(t)\rangle=0$. Il vient

$$
\frac{\mathrm d}{\mathrm dt}\|Y(t)\|^2=2\langle Y(t),AY(t)\rangle.
$$

La dérivée est nulle et $\|e_A(t)x\|=\|x\|$ pour tout $x$. En prenant le supremum sur la boule unité, on obtient

$$
\boxed{|||e_A(t)|||=1}.
$$

## Troisième partie : linéarisation

### Q12

#### Solution

**a)** Par continuité de $f$ et puisque $Y'=f(Y)$, on a

$$
\lim_{t\to+\infty}\langle Y'(t),f(\ell)\rangle=\|f(\ell)\|^2.
$$

Sous l'hypothèse $f(\ell)\ne 0$, cette limite est positive. Il existe donc $M>0$ tel que pour tout $t\ge M$,

$$
\langle Y'(t),f(\ell)\rangle\ge\frac12\|f(\ell)\|^2.
$$

**b)** En intégrant de $M$ à $t$, on obtient

$$
\langle Y(t),f(\ell)\rangle\ge\langle Y(M),f(\ell)\rangle+\frac{t-M}{2}\|f(\ell)\|^2.
$$

**c)** Le membre de droite tend vers $+\infty$, tandis que celui de gauche tend vers $\langle\ell,f(\ell)\rangle$. Cette contradiction impose **$f(\ell)=0$.**

### Q13

#### Solution

**a)** Posons

$$
J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
$$

Pour $\alpha=0$, le système est linéaire et le théorème 1 donne $I=\mathbb R$. La matrice $R(t)=\cos(t)I_2+\sin(t)J$ vérifie $R'(t)=JR(t)$ car $J^2=-I_2$. Comme $R(0)=I_2$, l'unicité donne

$$
\boxed{Y(t)=
\begin{pmatrix}\cos t&\sin t\\-\sin t&\cos t\end{pmatrix}Y_0}.
$$

Si $Y_0\ne 0$, la trajectoire est **le cercle de centre $0$ et de rayon $\|Y_0\|$, parcouru dans le sens horaire**. Si $Y_0=0$, elle se réduit à l'origine.

**b)** Pour tout $\alpha$, écrivons $Y'=JY+\alpha\|Y\|^2Y$. Le produit scalaire de $2Y$ avec cette expression de $Y'$ donne la dérivée de $r(t)=\|Y(t)\|^2$. Comme $J$ est antisymétrique,

$$
r'(t)=2\alpha r(t)^2.
$$

Si $Y_0=0$, la solution est nulle. Sinon, $Y$ ne peut atteindre l'origine sur $I$, par unicité au temps d'un éventuel contact avec l'équilibre.

On peut donc dériver $1/r$ sur $I$. Sa dérivée vaut $-2\alpha$, d'où

$$
\frac{1}{r(t)}=\frac{1}{\|Y_0\|^2}-2\alpha t.
$$

Pour $\alpha<0$, la solution est définie sur $[0,+\infty[$ par l'hypothèse admise. Le membre de droite tend vers $+\infty$, donc $r(t)\to 0$ et **$Y(t)\to 0$**.

**c)** Avec $\alpha>0$ et $Y_0\ne 0$, reprenons la formule pour le réciproque de $r$. Son membre de droite vaut $2\alpha(T-t)$, où $T=1/(2\alpha\|Y_0\|^2)$. Si $[0,T[\subset I$, on a

$$
\|Y(t)\|=\frac{1}{\sqrt{2\alpha(T-t)}}.
$$

Ainsi **$\|Y(t)\|\to +\infty$ lorsque $t\to T^-$**. Pour tout $t\in I$, $1/r(t)$ est strictement positif, ce qui entraîne **$I\subset ]-\infty,T[$**.

### Q14

#### Solution

**a)** L'hypothèse sur le reste et la continuité de $f$ donnent $f(0)=0$. On a donc $\|f(x)-f(0)-Ax\|=o(\|x\|)$. C'est la caractérisation du différentiel en $0$, dont **la matrice jacobienne est $A$**.

**b)** Par Q10c et par continuité sur les segments, il existe $a>0$ et $K\ge 1$ tels que pour tout $u\ge 0$,

$$
|||e_A(u)|||\le Ke^{-au}.
$$

Écrivons $R(x)=f(x)-Ax$. Sur $I$, la dérivée de $e_A(-s)Y(s)$ vaut $e_A(-s)R(Y(s))$ par la commutation établie en Q9b. En intégrant puis en utilisant Q6b, on obtient pour $t\in I$

$$
Y(t)=e_A(t)Y_0+\int_0^t e_A(t-s)R(Y(s))\,\mathrm ds.
$$

Pour $t>0$ et sous la condition demandée $\|R(Y(s))\|\le\varepsilon\|Y(s)\|$ sur $[0,t]$, il vient

$$
\boxed{\|Y(t)\|\le Ke^{-at}\left(\|Y_0\|+\int_0^t e^{as}\varepsilon\|Y(s)\|\,\mathrm ds\right)}.
$$

Le calcul s'applique à tout $t>0$ appartenant à $I$.

**c)** Prenons $\varepsilon=a/(2K)$ et $b=a/2$. Il existe $\rho>0$ tel que $\|R(x)\|\le\varepsilon\|x\|$ pour $\|x\|\le\rho$.

Posons $\delta=\rho/(2K)$ et supposons $\|Y_0\|\le\delta$.

Considérons un segment $[0,t]\subset I$ sur lequel $\|Y(s)\|\le\rho$. Pour $u\in[0,t]$, posons $v(u)=e^{au}\|Y(u)\|$. L'estimation de Q14b devient

$$
v(u)\le K\|Y_0\|+K\varepsilon\int_0^u v(s)\,\mathrm ds.
$$

En appliquant l'argument de Q8a sur $[0,t]$, on obtient

$$
\|Y(t)\|\le K\|Y_0\|e^{-bt}.
$$

Si la trajectoire atteignait la sphère de rayon $\rho$, la continuité fournirait un premier temps de contact. L'estimation à cet instant donnerait $\|Y(t)\|\le K\delta=\rho/2$, contradiction. La trajectoire vérifie donc l'estimation sur $I\cap[0,+\infty[$.

Si $T_+=\sup I$ était fini, la trajectoire resterait dans la boule fermée de rayon $\rho$ jusqu'à cet instant. Le théorème des bornes atteintes donne une borne $M$ de $x\mapsto\|f(x)\|$ sur cette boule. Ainsi $\|Y'(t)\|\le M$.

Chaque coordonnée de $Y(t)$, augmentée de $Mt$, est donc croissante et bornée sur $[0,T_+[$. La trajectoire admet ainsi une limite $L$ en $T_+$.

Le théorème 1 fournit une solution issue de $L$ au temps $T_+$, que l'on raccorde à la trajectoire à droite de cet instant. À gauche, $Y'$ tend vers $f(L)$. Le théorème des accroissements finis appliqué aux coordonnées de la trajectoire prolongée par continuité donne la dérivée à gauche au raccord.

Cette dérivée et celle de la nouvelle solution valent toutes deux $f(L)$. Le prolongement est donc de classe $\mathcal C^1$ et contredit la maximalité. Ainsi $[0,+\infty[\subset I$ et, avec $C=K\delta>0$,

$$
\boxed{\|Y(t)\|\le Ce^{-bt}}
$$

pour tout $t\ge 0$ et toute donnée initiale de norme au plus $\delta$.

**d)** Posons $u=y-1$ et $v=z-1$. Le champ du système translaté est

$$
F(u,v)=\begin{pmatrix}-u(1+u)(1+v)\\u-v\end{pmatrix}.
$$

Sa jacobienne en l'origine est

$$
A=\begin{pmatrix}-1&0\\1&-1\end{pmatrix}.
$$

Les deux valeurs propres de $A$ sont égales à $-1$. Le reste $(-u^2-uv-u^2v,0)$ est d'ordre au moins deux en $(u,v)$.

La condition de l'énoncé est exactement $\|(u(0),v(0))\|\le\delta$. L'estimation de Q14c, obtenue par premier contact, s'applique à la solution translatée définie sur $[0,+\infty[$. Pour $\delta>0$ assez petit, elle tend vers l'origine. **On obtient $(y(t),z(t))\to (1,1)$ à $+\infty$.**

## Bilan

L'équation logistique décrit, pour $0<y_0<b$, une transition du niveau $0$ au niveau $b$. Dans le cas linéaire, un spectre réel strictement négatif entraîne une décroissance exponentielle en norme d'opérateur. Le flot engendré par une matrice orthogonale de carré $-I_n$ conserve la norme. Dans le plan, le contrôle du reste de la linéarisation par Grönwall et l'argument de premier contact établissent la convergence exponentielle locale, dont la convergence vers $(1,1)$ est une application.

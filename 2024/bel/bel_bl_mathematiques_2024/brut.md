# BEL BL — Mathématiques 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1f3baf216ea44fcb115691f93d6a47264fb49264#diff-0fa90b998d2c939a21246e729b126e2e86d1bcb868de82efda8f91267fdffb4d) |

## Présentation du sujet

La composition de quatre heures est commune aux ENS Ulm, Lyon et Paris-Saclay, à l’ENSAE et à l’ENSAI. La calculatrice est interdite. Les 24 questions sont réparties en trois problèmes indépendants. Le problème A étudie des lancers de dés et la construction de lois discrètes à partir de densités. Le problème B porte sur une suite définie par récurrence et des équations à paramètre. Le problème C étudie des transformations de l’espace qui conservent le produit scalaire.

## Problème A

### Dé rouge

### Q1

#### Solution

**(1a)** Les six faces sont équiprobables. On note $p_j=\mathbb P(R_0=j)$ pour tout entier $j$. La loi de $R_0$ est donnée par le tableau suivant.

$$
\begin{array}{c|ccccc}
j & 1 & 2 & 3 & 4 & 5\\ \hline
p_j & \frac16 & \frac16 & \frac16 & \frac16 & \frac13
\end{array}
$$

Les probabilités sont nulles pour les autres valeurs.

**(1b)** En moyennant les valeurs inscrites sur les six faces, on trouve

$$\mathbb E[R_0]=\frac{1+2+3+4+5+5}{6}$$

$$\boxed{\mathbb E[R_0]=\frac{10}{3}}$$

### Q2

#### Solution

**(2a)** Comme $\mathbb P(X=1)=p_5$, **$X$ suit la loi de Bernoulli de paramètre $1/3$**. Elle vaut donc $0$ avec probabilité $2/3$.

**(2b)** Les formules de la loi de Bernoulli donnent

$$\boxed{\mathbb E[X]=\frac13}$$

$$\boxed{\operatorname{Var}(X)=\frac29}$$

### Q3

#### Solution

**(3a)** Pour que $\{Y=k\}$ se réalise, le lancer de rang $k$ doit donner 5 après $k-1$ lancers de résultat différent de 5, en commençant au rang 1. Par indépendance, pour tout entier $k\ge 1$,

$$\boxed{\mathbb P(Y=k)=\left(\frac23\right)^{k-1}\frac13}$$

Ces probabilités somment à $1$. **$Y$ suit la loi géométrique de paramètre $1/3$ sur les entiers strictement positifs.**

**(3b)** L’espérance d’une loi géométrique de paramètre $p$ sur ce support vaut $1/p$. Donc

$$\boxed{\mathbb E[Y]=3}$$

**(3c)** Sa variance vaut $(1-p)/p^2$. Donc

$$\boxed{\operatorname{Var}(Y)=6}$$

### Q4

#### Solution

**(4a)** On décompose suivant la valeur commune aux deux lancers. Les cinq cas sont disjoints et les lancers sont indépendants, donc, pour tout $i\ge 1$,

$$\mathbb P(S_i)=\sum_{j=1}^{5}p_j^2$$

$$\mathbb P(S_i)=4\left(\frac16\right)^2+\left(\frac13\right)^2$$

$$\boxed{\mathbb P(S_i)=\frac29}$$

**(4b)** Dans $S_1\cap S_2$, les trois lancers $R_0$, $R_1$ et $R_2$ ont la même valeur. Ainsi

$$\mathbb P(S_1\cap S_2)=4\left(\frac16\right)^3+\left(\frac13\right)^3$$

$$\mathbb P(S_1\cap S_2)=\frac1{18}$$

Le produit $\mathbb P(S_1)\mathbb P(S_2)$ vaut $4/81$, une valeur différente. **La famille des $S_i$ est donc dépendante.**

**(4c)** L’intersection de $\{R_1=5\}$ avec $S_2$ impose un 5 à chacun des lancers 1 et 2. Par indépendance, sa probabilité vaut $1/9$. En divisant par $\mathbb P(S_2)$, on obtient

$$\boxed{\mathbb P(R_1=5\mid S_2)=\frac12}$$

### Q5

#### Solution

**(5a)** **$Z$ est l’indice du premier événement $S_i$ réalisé.** L’événement $\{Z=k\}$ se produit si $S_k$ se réalise et si tous les événements $S_i$ d’indice strictement inférieur à $k$ échouent.

Les événements de rang impair $S_1,S_3,S_5,\ldots$ dépendent de couples de lancers disjoints et sont indépendants. La probabilité qu’aucun des $m$ premiers ne se réalise est $(7/9)^m$, qui tend vers zéro. Ainsi $Z$ est fini presque sûrement.

**(5b)** D’après Q4, la probabilité de $\{Z=1\}$ vaut $2/9$. Celle de $\{Z=2\}$ s’obtient en retranchant de $\mathbb P(S_2)$ la probabilité de $S_1\cap S_2$.

$$\mathbb P(Z=2)=\frac29-\frac1{18}$$

$$\mathbb P(Z=2)=\frac16$$

Une loi géométrique de paramètre $2/9$ donnerait à $2$ la probabilité $14/81$, différente de $1/6$. **$Z$ ne suit donc pas de loi géométrique.**

### Dé blanc

### Q6

#### Solution

Pour chaque valeur possible $j$ de $R_0$, la probabilité de l’obtenir avec les deux dés est $p_j/6$, par indépendance. On somme ces probabilités et l’on utilise le fait que les masses du dé rouge totalisent $1$.

$$\boxed{\mathbb P(B=R_0)=\frac16}$$

### Dé vert

### Q7

#### Solution

Les seuls numéros communs aux deux dés sont 1, 3 et 5. Le dé vert leur attribue les probabilités respectives $1/3$, $1/6$ et $1/2$. Par indépendance de $V$ et de $R_0$,

$$\mathbb P(V=R_0)=\frac13\cdot\frac16+\frac16\cdot\frac16+\frac12\cdot\frac13$$

$$\boxed{\mathbb P(V=R_0)=\frac14}$$

### Q8

#### Solution

**(8a)** En $1$, le minimum est atteint par la branche linéaire. En $2$, les deux termes valent $1$. En $2+\ln 2$, le terme linéaire dépasse $1$ et le terme exponentiel vaut $1/2$. On a donc

$$\boxed{f(1)=\frac12}$$

$$\boxed{f(2)=1}$$

$$\boxed{f(2+\ln 2)=\frac12}$$

**(8b)** La fonction $x\mapsto x/2$ est strictement croissante et la fonction $x\mapsto e^{2-x}$ est strictement décroissante. Elles coïncident en $2$. **Le point d’égalité est unique et son abscisse vaut $2$.**

**(8c)** On trace de l’origine à $(2,1)$ le segment d’équation $y=x/2$. À partir du point de raccord, on trace la branche d’équation $y=e^{2-x}$.

La seconde branche décroît vers l’axe des abscisses. Sa pente $-e^{2-x}$ croît de $-1$ vers $0$. Les points d’ordonnée $1/2$ ont pour abscisses $1$ et $2+\ln 2$.

```text
 f(x)
    ^
  1 +                   *
    |                 /  \
    |               /     \
    |             /         \
    |           /            \
1/2 +         *                *
    |       /                    \
    |     /                         \_
    |   /                               \___
    | /                                        \_____...
  0 *---------+---------+------+--------------------------> x
    0         1         2    2+ln 2
```

### Q9

#### Solution

**(9a)** On prolonge la densité par zéro sur les réels négatifs et on utilise les deux branches de Q8.

$$\int_0^2\frac{t}{2}\,\mathrm dt=1$$

$$\int_2^{+\infty}e^{2-t}\,\mathrm dt=1$$

Comme l’intégrale de la densité $\lambda f$ vaut $1$, on a

$$\boxed{\lambda=\frac12}$$

**(9b)** La deuxième intégrale de (9a), multipliée par $\lambda$, donne

$$\boxed{\mathbb P(N>2)=\frac12}$$

**(9c)** Pour $x\ge 0$, l’événement $\{N>x+2\}$ est inclus dans $\{N>2\}$, et

$$\mathbb P(N>x+2)=\frac12\int_{x+2}^{+\infty}e^{2-t}\,\mathrm dt$$

$$\mathbb P(N>x+2)=\frac12e^{-x}$$

Après division par $\mathbb P(N>2)$, on obtient

$$\boxed{\mathbb P(N>x+2\mid N>2)=e^{-x}}$$

**(9d)** Sur la première branche, l’intégrale de $t f(t)$ vaut

$$\int_0^2\frac{t^2}{2}\,\mathrm dt=\frac43$$

Sur la seconde, une primitive de $t e^{2-t}$ est $-(t+1)e^{2-t}$. Elle tend vers zéro à l’infini et vaut $-3$ en 2. Ainsi

$$\int_2^{+\infty}t e^{2-t}\,\mathrm dt=3$$

L’espérance existe et vaut

$$\mathbb E[N]=\frac12\left(\frac43+3\right)$$

$$\boxed{\mathbb E[N]=\frac{13}{6}}$$

### Q10

#### Solution

**(10a)** Il faut $\mathbb P(N\ge b)=\mathbb P(V=5)$. Cette dernière probabilité vaut $1/2$. D’après (9b), $\mathbb P(N\ge 2)$ vaut $1/2$, puisque $N$ est à densité.

La densité étant strictement positive sur $]0,+\infty[$, la probabilité $\mathbb P(N\ge b)$ décroît strictement en $b>0$. Ainsi

$$\boxed{b=2}$$

**(10b)** Comme $a<b$, la densité vaut $t/4$ sur $[0,a]$. On cherche $a$ tel que $\mathbb P(N<a)=1/3$, la masse du numéro 1 pour le dé vert. Or

$$\mathbb P(N<a)=\int_0^a\frac{t}{4}\,\mathrm dt$$

$$\mathbb P(N<a)=\frac{a^2}{8}$$

L’unique solution positive est

$$\boxed{a=\sqrt{\frac83}}$$

Elle est bien inférieure à $2$. La probabilité restante, attribuée à $D=3$, vaut $1/6$, comme pour $V$.

### Q11

#### Solution

On pose $g(t)=1/6$ sur $[1,5[$ et $g(t)=1/3$ sur $[5,6[$. On pose $g(t)=0$ ailleurs. La fonction est positive ou nulle et son intégrale vaut

$$\int_{\mathbb R}g(t)\,\mathrm dt=4\cdot\frac16+\frac13$$

Cette intégrale vaut $1$. Pour tout entier $j$, l’événement $\{[G]=j\}$ correspond à l’intervalle $[j,j+1[$. La masse de cet intervalle vaut $1/6$ pour les entiers de 1 à 4, $1/3$ pour l’entier 5 et zéro ailleurs.

**Cette densité donne à $[G]$ la loi de $R_0$.**

## Problème B

### Q12

#### Solution

**(12a)** Lorsque $x$ tend vers $+\infty$, le terme $2e^{-1/x}$ tend vers $2$. Ainsi

$$\boxed{\lim_{x\to+\infty}g(x)=+\infty}$$

**(12b)** Lorsque $x$ tend vers $0$ à droite, $-1/x$ tend vers $-\infty$. Les deux termes de $g(x)$ tendent donc vers $0$.

$$\boxed{\lim_{x\to 0^+}g(x)=0}$$

**(12c)** Pour tout $x>0$, on a $2e^{-1/x}>0$, d’où $g(x)<x$. **Le graphe de $g$ est strictement sous la droite $y=x$ sur son domaine.**

### Q13

#### Solution

**(13a)** En $0^+$, le logarithme tend vers $-\infty$ et le terme linéaire tend vers zéro. En $+\infty$, le quotient $\ln(t)/t$ tend vers zéro, donc $h(t)/t$ tend vers $-1$. Ainsi

$$\boxed{\lim_{t\to0^+}h(t)=-\infty}$$

$$\boxed{\lim_{t\to+\infty}h(t)=-\infty}$$

**(13b)** Le logarithme et la fonction identité sont dérivables sur $]0,+\infty[$. Leur différence $h$ l’est donc aussi, avec

$$\boxed{h'(t)=\frac{1-t}{t}}$$

**(13c)** Le dénominateur étant positif, le signe de $h'(t)$ est celui de $1-t$. On obtient le tableau suivant.

$$
\begin{array}{c|ccccc}
t & 0^+ & ]0,1[ & 1 & ]1,+\infty[ & +\infty\\ \hline
h'(t) & & + & 0 & - & \\ \hline
h(t) & -\infty & \nearrow & -1 & \searrow & -\infty
\end{array}
$$

**(13d)** Le maximum de $h$ vaut $-1$. En particulier $h(2)<-1$, d’où $\ln 2<1$. Pour tout $t>0$,

$$\ln(2t)-t=h(t)+\ln 2$$

Le membre de droite est majoré par $-1+\ln 2$, qui est strictement négatif. Ainsi

$$\boxed{\ln(2t)<t}$$

**(13e)** En appliquant (13d) à $t=1/x$ et en prenant l’exponentielle, on obtient $2/x<e^{1/x}$. On multiplie ensuite par le facteur positif $xe^{-1/x}$ pour obtenir $2e^{-1/x}<x$. Donc, pour tout $x>0$,

$$\boxed{g(x)>0}$$

### Q14

#### Solution

**(14a)** L’initialisation est donnée par $u_0>0$. Si $u_n$ est défini et strictement positif, alors $u_{n+1}=g(u_n)$ est défini et strictement positif par (13e). **Tous les termes sont donc bien définis et strictement positifs.**

**(14b)** Par (12c), $u_{n+1}<u_n$ pour tout $n$. La suite est décroissante et minorée par $0$. **Elle converge vers un réel $\ell\ge 0$.**

**(14c)** Si $\ell>0$, la continuité de $g$ en $\ell$ permet de passer à la limite dans la récurrence et donne $g(\ell)=\ell$. Cela contredit (12c). Par conséquent

$$\boxed{\lim_{n\to+\infty}u_n=0}$$

### Q15

#### Solution

**(15a)** La fonction $s\mapsto (1-s)^{-\alpha}$ vaut $1$ en $0$ et y est dérivable, de dérivée $\alpha$ en ce point. Son développement limité est

$$\boxed{(1-s)^{-\alpha}=1+\alpha s+o(s)}$$

**(15b)** Posons $s_k=2u_k^{-1}e^{-1/u_k}$. Comme $1/u_k$ tend vers $+\infty$ par Q14, les croissances comparées donnent

$$\boxed{\lim_{k\to+\infty}s_k=0}$$

**(15c)** La récurrence se récrit $u_{k+1}=u_k(1-s_k)$. Le facteur $1-s_k$ est strictement positif par (14a). En appliquant (15a) à $s_k$, on obtient

$$u_{k+1}^{-\alpha}-u_k^{-\alpha}=u_k^{-\alpha}\bigl((1-s_k)^{-\alpha}-1\bigr)$$

$$u_{k+1}^{-\alpha}-u_k^{-\alpha}=2\bigl(\alpha+o(1)\bigr)u_k^{-(\alpha+1)}e^{-1/u_k}$$

Le dernier produit tend vers $0$ par croissances comparées entre les puissances de $1/u_k$ et l’exponentielle.

$$\boxed{\lim_{k\to+\infty}\bigl(u_{k+1}^{-\alpha}-u_k^{-\alpha}\bigr)=0}$$

**(15d)** Soit $\varepsilon>0$. Par (15c), il existe un entier $p$ tel que $\lvert u_{k+1}^{-\alpha}-u_k^{-\alpha}\rvert\le\varepsilon$ pour tout $k\ge p$. Pour $n\ge p$, le télescopage et l’inégalité triangulaire donnent

$$\bigl|u_n^{-\alpha}-u_p^{-\alpha}\bigr|\le\sum_{k=p}^{n-1}\bigl|u_{k+1}^{-\alpha}-u_k^{-\alpha}\bigr|$$

$$\bigl|u_n^{-\alpha}-u_p^{-\alpha}\bigr|\le\varepsilon(n-p)$$

On choisit un entier $q$ au moins égal à $p$ et à $1$, assez grand pour que

$$\bigl|u_p^{-\alpha}-u_0^{-\alpha}\bigr|\le\varepsilon q$$

Pour $n\ge q$, l’écart entre les termes de rangs $0$ et $p$ est donc majoré par $\varepsilon n$. En l’ajoutant à la borne précédente, on trouve

$$\boxed{\bigl|u_n^{-\alpha}-u_0^{-\alpha}\bigr|\le 2\varepsilon n}$$

**(15e)** En divisant par $n$ dans (15d), on voit que $(u_n^{-\alpha}-u_0^{-\alpha})/n$ tend vers $0$ puisque $\varepsilon$ est arbitraire. Le quotient $u_0^{-\alpha}/n$ tend lui aussi vers $0$. Ainsi

$$\boxed{\lim_{n\to+\infty}\frac{u_n^{-\alpha}}{n}=0}$$

**(15f)** La conclusion de (15e) vaut pour tout exposant strictement positif. En l’appliquant avec $1/\alpha$ à la place de $\alpha$, on obtient que $u_n^{-1/\alpha}/n$ tend vers $0$ par valeurs strictement positives. Pour $n\ge 1$, on a

$$n^\alpha u_n=\left(\frac{u_n^{-1/\alpha}}{n}\right)^{-\alpha}$$

$$\boxed{\lim_{n\to+\infty}n^\alpha u_n=+\infty}$$

### Q16

#### Solution

**(16a)** La dérivée de $x\mapsto -1/x$ sur $]0,+\infty[$ vaut $1/x^2$. On en déduit

$$\boxed{\frac{\partial F}{\partial x}(x,y)=1-\frac{y}{x^2}e^{-1/x}}$$

$$\boxed{\frac{\partial F}{\partial y}(x,y)=-e^{-1/x}}$$

**(16b)** À $x>0$ fixé, $F(x,y)$ décroît strictement avec $y$. Pour tout point du domaine, de petites variations positives et négatives de $y$ restent dans le domaine et donnent des valeurs de part et d’autre de $F(x,y)$. **$F$ n’a aucun extremum local sur son domaine.**

### Q17

#### Solution

**(17a)** Fixons $y>0$. Le changement de variable $t=1/x$ est bijectif sur $]0,+\infty[$. L’équation $F(x,y)=0$ devient $1/t=ye^{-t}$, soit $te^{-t}=1/y$. Les deux membres étant positifs, la prise du logarithme donne l’équation équivalente

$$\boxed{h(t)=-\ln y}$$

On a donc $r=-\ln y$.

**(17b)** D’après (13c), $h$ est continue, strictement croissante avant $1$ et strictement décroissante après $1$. Elle atteint son maximum $-1$ en $1$ et tend vers $-\infty$ aux deux extrémités. Le théorème des valeurs intermédiaires et la stricte monotonie donnent le décompte suivant.

$$
\begin{array}{c|l}
\text{Niveau }r & \text{Solutions de }h(t)=r\\ \hline
r<-1 & \textbf{Deux}\text{, une de chaque côté de }1\\
r=-1 & \textbf{Une}\text{, }t=1\\
r>-1 & \textbf{Aucune}
\end{array}
$$

**(17c)** Par (17a), le nombre de solutions est le même pour $F(x,y)=0$ et pour $h(t)=-\ln y$. Il y a **deux solutions si $y>e$**, **une solution $x=1$ si $y=e$** et **aucune si $0<y<e$**.

## Problème C

### Cas particulier

### Q18

#### Solution

**(18a)** Les trois coordonnées de $\rho(x,y,z)$ sont des formes linéaires en $(x,y,z)$, donc $\rho$ est linéaire. En lisant les coefficients des trois coordonnées, on obtient la matrice dans la base canonique.

$$\boxed{A=\begin{pmatrix}0&-1&0\\0&0&1\\-1&0&0\end{pmatrix}}$$

**(18b)** Les colonnes de $A$ sont unitaires et orthogonales deux à deux, d’où

$$\boxed{A^{\mathsf T}A=I_3}$$

Cela implique que le noyau de $A$ est nul. **$A$ est inversible, d’inverse $A^{\mathsf T}$.**

### Q19

#### Solution

**(19a)** Résoudre $\rho(x,y,z)=(x,y,z)$ revient à imposer $y=-x$ et $z=-x$. Le vecteur non nul suivant convient.

$$\boxed{v_1=(1,-1,-1)}$$

**Ainsi, $1$ est une valeur propre de $\rho$.**

**(19b)** Les trois contributions au produit scalaire sont $2$, $-1$ et $-1$. Ainsi

$$\boxed{\langle v_1,v_2\rangle=0}$$

**(19c)** Si $v_3=(a,b,c)$, les deux conditions d’orthogonalité donnent $a-b-c=0$ et $2a+b+c=0$. Leur somme donne $a=0$, puis $c=-b$. La condition de norme impose $2b^2=6$. On peut prendre

$$\boxed{v_3=(0,\sqrt 3,-\sqrt 3)}$$

**(19d)** Les trois vecteurs sont non nuls et orthogonaux deux à deux. Un produit scalaire avec chacun des vecteurs montre que toute combinaison linéaire nulle a ses trois coefficients nuls. Comme l’espace est de dimension $3$, **la famille $(v_1,v_2,v_3)$ est une base de $\mathbb R^3$.**

**(19e)** On calcule

$$\rho(v_2)=(-1,1,-2)$$

$$\rho(v_3)=(-\sqrt 3,-\sqrt 3,0)$$

La première coordonnée donne $2\alpha=-1$ et $2\gamma=-\sqrt 3$. La deuxième donne $\alpha+\sqrt 3\,\beta=1$ et $\gamma+\sqrt 3\,\delta=-\sqrt 3$. On en déduit

$$\boxed{(\alpha,\beta)=\left(-\frac12,\frac{\sqrt 3}{2}\right)}$$

$$\boxed{(\gamma,\delta)=\left(-\frac{\sqrt 3}{2},-\frac12\right)}$$

Les troisièmes coordonnées des deux combinaisons valent alors $-2$ et $0$, comme celles des images calculées.

**(19f)** La première colonne représente $\rho(v_1)=v_1$. Les deux autres sont données par (19e). Ainsi

$$\boxed{B=\begin{pmatrix}
1&0&0\\
0&-\frac12&-\frac{\sqrt 3}{2}\\
0&\frac{\sqrt 3}{2}&-\frac12
\end{pmatrix}}$$

**(19g)** Dans la forme demandée, le coefficient de la deuxième ligne et de la troisième colonne est $\sin\theta$. Le cosinus doit valoir $-1/2$ et le sinus $-\sqrt 3/2$. On peut choisir

$$\boxed{\theta=-\frac{2\pi}{3}}$$

### Cas général

### Q20

#### Solution

**(20a)** Comme $-1$ n’est pas valeur propre de $C$, le noyau de $C+I_3$ est nul. Cette matrice est inversible, donc **sa transposée $C^{\mathsf T}+I_3$ est inversible**.

**(20b)** En développant le produit et en utilisant $C^{\mathsf T}C=I_3$, on trouve

$$\boxed{(C^{\mathsf T}+I_3)(C-I_3)=C-C^{\mathsf T}}$$

**(20c)** Posons $K=C-C^{\mathsf T}$. On a $K^{\mathsf T}=-K$. Les coefficients diagonaux sont donc nuls et les coefficients symétriques par rapport à la diagonale sont opposés. En notant $a,b,c$ les coefficients au-dessus de la diagonale, on a

$$\boxed{K=\begin{pmatrix}0&a&b\\-a&0&c\\-b&-c&0\end{pmatrix}}$$

**(20d)** Si $a,b,c$ sont tous nuls, $K$ est la matrice nulle. Sinon, la colonne $W$ suivante est non nulle.

$$W=\begin{pmatrix}c\\-b\\a\end{pmatrix}$$

$$KW=\begin{pmatrix}-ab+ba\\-ac+ca\\-bc+cb\end{pmatrix}$$

Les trois coordonnées du produit sont nulles. **Dans les deux cas, le noyau de $K$ contient un vecteur non nul.**

**(20e)** Choisissons $W\ne 0$ dans le noyau de $K$. D’après (20a) et (20b), on peut multiplier à gauche par l’inverse de $C^{\mathsf T}+I_3$, ce qui donne $(C-I_3)W=0$. Donc **$1$ est valeur propre de $C$**.

### Q21

#### Solution

Si $-1$ n’appartient pas à $S(C)$, Q20 assure que $1$ appartient à $S(C)$.

Si $-1$ appartient à $S(C)$, un vecteur propre associé vérifie $CW=-W$. Il vérifie donc $(-C)W=W$, et $1$ appartient à $S(-C)$. Dans les deux cas,

$$\boxed{1\in S(C)\cup S(-C)}$$

### Q22

#### Solution

**(22a)** Posons $P=VV^{\mathsf T}/\lVert V\rVert^2$. C’est une matrice symétrique. L’égalité $V^{\mathsf T} V=\lVert V\rVert^2$ donne

$$PV=V$$

$$P^2=P$$

On a $H_V=2P-I_3$. Par symétrie de $P$, puis en appliquant à $V$,

$$\boxed{(H_V)^{\mathsf T}=H_V}$$

$$\boxed{H_V V=V}$$

Enfin, $(H_V)^{\mathsf T}H_V$ est le carré de $H_V$. On développe

$$H_V^2=4P^2-4P+I_3$$

L’idempotence de $P$ donne

$$\boxed{(H_V)^{\mathsf T}H_V=I_3}$$

**(22b)** On a montré en (22a) que $H_V^2=I_3$. En appliquant $H_V$ à $H_VX=Y$, on obtient $X=H_VY$. En l’appliquant à $H_VY=X$, on obtient $Y=H_VX$. **Les deux égalités sont donc équivalentes.**

### Q23

#### Solution

**(23a)** Posons $Z=X+Y$, qui est non nul. Comme $X$ et $Y$ sont unitaires, et comme $X^{\mathsf T}Y=Y^{\mathsf T}X$,

$$Z^{\mathsf T}X=1+X^{\mathsf T}Y$$

$$\lVert Z\rVert^2=2+2X^{\mathsf T}Y$$

Ainsi $2Z^{\mathsf T}X/\lVert Z\rVert^2$ vaut $1$. En appliquant la définition de $H_Z$, on obtient

$$H_ZX=Z-X$$

$$\boxed{H_{X+Y}X=Y}$$

**(23b)** Posons $H=H_{V+e_1}$. Par (22a), $H$ est symétrique et $H^2=I_3$. Les colonnes de $R$ sont orthonormées par l’identité $\cos^2\tau+\sin^2\tau=1$. Donc

$$M^{\mathsf T}M=HR^{\mathsf T}H^2RH$$

$$M^{\mathsf T}M=HR^{\mathsf T}RH$$

$$\boxed{M^{\mathsf T}M=I_3}$$

En appliquant (23a) à $V$ et $e_1$, on a $HV=e_1$. Par (22b), $He_1=V$. Comme $Re_1=e_1$,

$$MV=HRe_1$$

$$\boxed{MV=V}$$

**Le vecteur unitaire $V$ est propre pour la valeur propre $1$.**

### Q24

#### Solution

**(24a)** Puisque $\varphi(u)=u$ et que $\varphi$ conserve le produit scalaire, on a

$$\langle \varphi(x),u\rangle=\langle \varphi(x),\varphi(u)\rangle$$

$$\langle \varphi(x),u\rangle=\langle x,u\rangle$$

Ainsi, **si $\langle x,u\rangle=0$, alors $\langle \varphi(x),u\rangle=0$**.

**(24b)** Puisque $E_1$ est de dimension 1 et contient le vecteur unitaire $u$, il est engendré par $u$.

Soit $x\in E_1^\perp$. D’après (24a), $\varphi(x)$ est orthogonal à $u$ puisque $x$ l’est. Il est donc orthogonal à $E_1$. Par conséquent

$$\boxed{\varphi(E_1^\perp)\subset E_1^\perp}$$

**(24c)** Puisque $\varphi(u)=u$, la première colonne de $N$ donne les coordonnées de $u$ dans la base $\mathcal B$.

Par (24b), $\varphi(v)$ et $\varphi(w)$ appartiennent à $E_1^\perp$. Leur coordonnée suivant $u$ est donc nulle. On obtient

$$\boxed{N=\begin{pmatrix}1&0&0\\0&n_{22}&n_{23}\\0&n_{32}&n_{33}\end{pmatrix}}$$

**(24d)** Les deux colonnes du bloc inférieur droit sont les coordonnées de $\varphi(v)$ et de $\varphi(w)$ dans la base orthonormée $(v,w)$ de $E_1^\perp$. Ces images sont unitaires et orthogonales puisque $\varphi$ conserve le produit scalaire. Le produit demandé vaut donc

$$\boxed{\begin{pmatrix}n_{22}&n_{23}\\n_{32}&n_{33}\end{pmatrix}^{\mathsf T}\begin{pmatrix}n_{22}&n_{23}\\n_{32}&n_{33}\end{pmatrix}=I_2}$$

## Bilan

Le dé rouge donne un temps géométrique pour la première apparition de $5$. Les probabilités aux deux premiers rangs écartent la loi géométrique pour le temps de la première répétition. Les seuils $\sqrt{8/3}$ et $2$ transforment la variable à densité $N$ en une variable de même loi que le dé vert.

La suite du problème B décroît vers $0$ et $n^\alpha u_n$ tend vers $+\infty$ pour tout $\alpha>0$. Le nombre de solutions de $F(x,y)=0$ change au seuil $y=e$.

Dans le problème C, toute matrice orthogonale considérée possède au moins une des valeurs propres $1$ et $-1$. Lorsqu’une isométrie fixe une droite, le plan orthogonal est stable et le bloc qui y représente la restriction est orthogonal.

# X P prime — Première composition de mathématiques 1990 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L'épreuve dure quatre heures. On étudie les solutions maximales de l'équation $E_k$ dans le demi-plan $P=\{(x,y)\mid y>0\}$, pour $k\geqslant -1$.

$$
y''=y^k
$$

On note $S_k$ l'ensemble des solutions qui vérifient $f'(0)=0$, et $\Gamma_k$ l'ensemble de leurs graphes. Pour chaque solution, on pose $m=f(0)>0$.

La partie I traite les cas $k=0$, $k=1$ et $k=-1$. La partie II détermine les intervalles maximaux et les branches infinies pour $k>-1$. La partie III compte les courbes intégrales passant par un point du quart de plan $Q=\{(x,y)\mid x\geqslant 0,\ y>0\}$.

## Partie I

### Q1

#### Solution

**a.** Pour $k=0$, on intègre deux fois $f''=1$. Les conditions initiales en zéro fixent les constantes.

$$
\boxed{f(x)=m+\frac{x^2}{2}}
$$

Cette fonction reste positive sur $\mathbb R$, qui est donc son intervalle maximal. Les courbes de $\Gamma_0$ sont **les paraboles d'axe vertical et de sommet $(0,m)$**, pour $m>0$.

**b.** Le passage par $(x_1,y_1)$ impose $m=y_1-x_1^2/2$. Il passe **une courbe** si $y_1>x_1^2/2$ et **aucune** si $y_1\le x_1^2/2$.

### Q2

#### Solution

**a.** Pour $k=1$, l'équation s'écrit $f''=f$. Une base de solutions est formée par $\cosh x$ et $\sinh x$. Les conditions initiales donnent

$$
\boxed{f(x)=m\cosh x}
$$

pour $m>0$. La fonction reste positive sur son intervalle maximal $\mathbb R$. Les courbes de $\Gamma_1$ sont les **dilatées verticales de la chaînette** $y=\cosh x$, avec un minimum en $(0,m)$.

**b.** Comme $\cosh x_1>0$, pour tout $(x_1,y_1)\in P$ il passe **exactement une courbe**, obtenue avec $m=y_1/\cosh x_1$.

### Q3

#### Solution

**a.** La construction de la question 4 a) donne **une unique solution maximale $f_0$** issue de $f_0(0)=1$ et $f_0'(0)=0$.

Soit $I_0$ son intervalle maximal. Pour $m>0$, posons $f_m(x)=m f_0(x/m)$ sur $mI_0$. On a $f_m'(x)=f_0'(x/m)$, d'où

$$
f_m''(x)=\frac{1}{m}f_0''(x/m)
$$

$$
f_m''(x)=\frac{1}{f_m(x)}
$$

Les conditions initiales sont $f_m(0)=m$ et $f_m'(0)=0$. Un prolongement de $f_m$ donnerait par changement d'échelle inverse un prolongement de $f_0$. Par unicité, toute solution de hauteur initiale $m$ est donc $f_m$.

**Son graphe est l'image de celui de $f_0$ par l'homothétie de centre $O$ et de rapport $m$.**

**b.** Sur son intervalle $I$, $f''=1/f>0$, donc la concavité est tournée vers le haut. Comme $f'$ est strictement croissante et s'annule en 0, **$f$ décroît strictement à gauche de 0 et croît strictement à droite**. De plus, $x\mapsto f(-x)$ est une solution maximale avec les mêmes données initiales.

L'unicité donne la symétrie de $I$ et la parité de $f$.

### Q4

#### Solution

**a.** La dérivée de $\frac12(f')^2-\ln f$ est nulle. Sa valeur à l'origine vaut $-\ln m$. Comme $f'(x)\ge 0$ pour $x\ge 0$, avec $Y=f(x)/m$, on obtient

$$
\boxed{f'(x)=\sqrt{2\ln Y}}
$$

Pour déterminer le domaine et établir l'existence annoncée en Q3 a), posons $v=f'$. L'intégrale première donne $f=m e^{v^2/2}$. La dérivée de $m\int_0^{v(x)}e^{u^2/2}\,\mathrm du$ vaut $f(x)f''(x)=1$, d'où

$$
x=m\int_0^{v(x)}e^{u^2/2}\,\mathrm du
$$

La fonction $v\mapsto m\int_0^v e^{u^2/2}\,\mathrm du$ est impaire et sa dérivée est partout au moins $m$. Elle est donc bijective de $\mathbb R$ sur $\mathbb R$ et son inverse $v_m$ est dérivable.

La fonction $f_m(x)=m e^{v_m(x)^2/2}$ vérifie, par dérivation de la relation inverse, $v_m'=1/f_m$ et $f_m'=v_m$. Elle satisfait ainsi $f_m''=1/f_m$, $f_m(0)=m$ et $f_m'(0)=0$. Toute solution de ces données coïncide avec elle sur son domaine.

Par maximalité, et puisque $v_m$ parcourt $\mathbb R$, on obtient

$$
\boxed{I=\mathbb R}
$$

$$
\boxed{f(\mathbb R)=[m,+\infty[}
$$

**b.** Posons, pour $Y\ge 1$,

$$
G(Y)=\int_1^Y\frac{\mathrm dt}{\sqrt{2\ln t}}
$$

L'intégrale converge au voisinage de 1 puisque $\ln t\sim t-1$ lorsque $t\to 1^+$. Pour $x>0$, la dérivée de $mG(f(x)/m)$ vaut 1 d'après Q4 a). Par continuité en 0, on a $x=mG(Y)$. En divisant par $y=mY$, il vient

$$
\boxed{\frac{x}{y}=F(Y)}
$$

où

$$
F(Y)=\frac{G(Y)}{Y}
$$

**c.** Pour $A>1$ et $Y\ge A$, la décroissance de l'intégrande donne la majoration suivante de $F(Y)$.

$$
F(Y)\le \frac{G(A)}{Y}+\frac{1}{\sqrt{2\ln A}}
$$

On choisit $A$ assez grand pour rendre le second terme arbitrairement petit, puis on fait tendre $Y$ vers l'infini. Ainsi $F(Y)\to 0$. Par conséquent $f(x)/x\to+\infty$ quand $x\to+\infty$.

Comme $f$ est paire et diverge aux deux extrémités de $\mathbb R$, le graphe possède **deux branches paraboliques de direction $(Oy)$**.

**d.** Pour $Y>1$, posons $H(Y)=YG'(Y)-G(Y)$. On a

$$
F'(Y)=\frac{H(Y)}{Y^2}
$$

$$
H'(Y)=-\frac{1}{(2\ln Y)^{3/2}}
$$

Ainsi $H$ est strictement décroissante. Lorsque $Y\to 1^+$, $YG'(Y)\to+\infty$ et $G(Y)\to 0$. La fonction $F$ est positive pour $Y>1$ et tend vers zéro à l'infini.

Le théorème des accroissements finis donne donc un point où $F'<0$. Ainsi **$H$ et $F'$ s'annulent en un unique $Y_0>1$**. En ce point, $G(Y_0)=Y_0G'(Y_0)$, d'où

$$
F(Y_0)=\frac{1}{\sqrt{2\ln Y_0}}
$$

$$
\boxed{f'(x)=\frac{y}{x}}
$$

La dernière égalité vaut au point tel que $y=mY_0$. À droite de l'axe, l'égalité $f'(x)=y/x$ équivaut à $F(Y)=G'(Y)$, donc à $H(Y)=0$.

**e.** Fixons un point $(x_1,y_1)\in Q$. Chaque antécédent du rapport $r=x_1/y_1$ par $F$ définit une unique courbe, de hauteur initiale $m=y_1/Y$. La fonction $F$ croît de 0 à $F(Y_0)$, puis décroît strictement vers 0. Le nombre de courbes s'en déduit.

- **Une courbe** si $r=0$ ou si $r=F(Y_0)$.
- **Deux courbes** si $0<r<F(Y_0)$.
- **Aucune courbe** si $r>F(Y_0)$.

Au point où $y=mY_0$, la tangente a pour pente $f'(x)=y/x$, donc elle passe par $O$. Sa pente ne dépend pas de $m$. La demi-droite $D$ dans $Q$ est ainsi d'équation

$$
\boxed{y=\sqrt{2\ln Y_0}\,x}
$$

### Q5

#### Solution

**a.** On dérive $\varphi(Y)=Y/\sqrt{2\ln Y}$ pour $Y>1$.

$$
\varphi'(Y)=\frac{2\ln Y-1}{(2\ln Y)^{3/2}}
$$

La dérivée est négative avant $Y_1=\sqrt e$ et positive après. **Le minimum est $\sqrt e$, atteint pour $Y_1=\sqrt e$.**

**b.** Le changement de variable $t=e^{u^2/2}$ transforme l'intégrale jusqu'à $Y_1$ en

$$
G(Y_1)=\int_0^1 e^{u^2/2}\,\mathrm du
$$

Pour $0\le u<1$, $e^{u^2/2}<\sqrt e$. Ainsi $G(Y_1)<\sqrt e$. Comme $H=\varphi-G$, il en résulte $H(Y_1)>0$.

La stricte décroissance de $H$ donne $Y_0>Y_1$. Par conséquent **la pente de $D$, $\sqrt{2\ln Y_0}$, est strictement supérieure à 1**.

## Partie II

Dans les parties II et III, on suppose $k>-1$ et on pose $\alpha=(k+1)/2$.

### Q6

#### Solution

**a.** Soit $m>0$. Comme $f''=f^k>0$ pour toute solution positive, la pente, nulle en zéro, devient strictement positive à droite. En intégrant l'équation multipliée par $2f'$, on trouve

$$
f'(x)^2=\frac{f(x)^{2\alpha}-m^{2\alpha}}{\alpha}.
$$

La séparation des variables impose, pour $x\geq 0$, $x=A_m(f(x))$, où

$$
A_m(u)=\sqrt{\alpha}\int_m^u\frac{\mathrm dt}{\sqrt{t^{2\alpha}-m^{2\alpha}}}.
$$

L'intégrale converge en $m$ puisque $t^{2\alpha}-m^{2\alpha}\sim 2\alpha m^{2\alpha-1}(t-m)$. La fonction $A_m$ est continue et strictement croissante de $[m,+\infty[$ sur $[0,B_m[$. La borne $B_m$ est la limite à l'infini.

Sa réciproque $h_m$ vérifie, pour $x>0$,

$$
h_m'(x)=\sqrt{\frac{h_m(x)^{2\alpha}-m^{2\alpha}}{\alpha}}.
$$

En dérivant, $h_m''(x)=h_m(x)^{2\alpha-1}$. Comme $h_m'(x)\to 0$ et $h_m''(x)\to m^{2\alpha-1}$ au voisinage de zéro à droite, le théorème des accroissements finis donne les deux dérivées au bord. Le prolongement pair de $h_m$ est donc de classe $\mathcal C^2$.

Ce prolongement résout l'équation et il est maximal puisque $h_m(x)\to+\infty$ en $B_m$. L'identité $x=A_m(f(x))$ impose cette solution pour $x\geq 0$ et s'applique aussi à $x\mapsto f(-x)$.

**Il existe exactement une solution maximale $f_m$ pour chaque $m>0$.**

**b.** La fonction définie par $g(x)=f_m(-x)$ est solution sur $J=-I$. Elle est maximale, car tout prolongement se réfléchirait en un prolongement de $f_m$. Elle vérifie $g(0)=m$ et $g'(0)=0$.

Par **unicité, $g=f_m$ et $I=-I$**.

**c.** La dérivée seconde est strictement positive et la dérivée s'annule en 0. La fonction est **strictement convexe**, strictement décroissante à gauche de 0 et strictement croissante à droite de 0.

### Q7

#### Solution

**a.** Pour $x\geq 0$, en posant $y=f_m(x)$, la question 6 donne

$$
\boxed{y'=\frac{\sqrt{y^{2\alpha}-m^{2\alpha}}}{\sqrt{\alpha}}}
$$

et

$$
\boxed{x=\sqrt{\alpha}\int_m^y\frac{\mathrm dt}{\sqrt{t^{2\alpha}-m^{2\alpha}}}}.
$$

Le changement de variable $t=ms$ donne

$$
B_m=m^{1-\alpha}\sqrt{\alpha}\int_1^{+\infty}\frac{\mathrm ds}{\sqrt{s^{2\alpha}-1}}.
$$

L'intégrande est équivalent à $s^{-\alpha}$ à l'infini. L'intervalle $I=]-B_m,B_m[$ est **borné exactement lorsque $\alpha>1$**.

Dans ce cas, $f_m$ tend vers l'infini aux deux extrémités de $I$. **Les droites $x=-B_m$ et $x=B_m$ sont des asymptotes verticales.**

**b.** Si $\alpha\leq 1$, alors $I=\mathbb R$. Comme $f_m(x)\to+\infty$ à droite, la formule de la dérivée donne $f_m'(x)\to+\infty$. Sur $[x/2,x]$, pour $x>0$, le théorème des accroissements finis et la croissance de la pente donnent

$$
\frac{f_m(x)}{x}\ \geq\ \frac12 f_m'(x/2).
$$

Les deux limites demandées valent donc **$+\infty$**. Par parité, les branches infinies sont **deux branches paraboliques de direction verticale**.

## Partie III

### Q8

#### Solution

Posons $Y=y/m$. En faisant $t=ms$ dans l'intégrale de Q7 a), on obtient

$$
x=m^{1-\alpha}\sqrt{\alpha}\int_1^Y\frac{\mathrm ds}{\sqrt{s^{2\alpha}-1}}.
$$

La multiplication par $y^{\alpha-1}$ donne **la relation cherchée**

$$
\boxed{xy^{\alpha-1}=F(Y)}
$$

avec

$$
F(Y)=\sqrt{\alpha}\,Y^{\alpha-1}\int_1^Y\frac{\mathrm dt}{\sqrt{t^{2\alpha}-1}}.
$$

Elle est valable aussi en $Y=1$, où $F(1)=0$. Pour $(x_1,y_1)\in Q$, les courbes cherchées sont en bijection avec les solutions $Y\geq 1$ de

$$
F(Y)=x_1y_1^{\alpha-1}.
$$

En effet, chaque $Y$ fournit une hauteur $m=y_1/Y$. La formule de Q7 a) donne l'unique abscisse positive ou nulle où la courbe correspondante atteint $y_1$.

### Q9

#### Solution

**a.** On se place dans le cas $k\geq 0$. Pour $m_1<m_2$, supposons qu'il existe une abscisse positive commune aux domaines où $f_1\geq f_2$. La borne inférieure $\xi$ de ces abscisses appartient à l'intersection des domaines, est strictement positive et vérifie $f_1(\xi)=f_2(\xi)$ par continuité.

Sur $[0,\xi]$, la croissance au sens large de $u\mapsto u^k$ donne $f_1''\leq f_2''$. Comme $f_1'(0)=f_2'(0)=0$, on en déduit $f_1'\leq f_2'$ puis

$$
f_2(x)-f_1(x)\geq m_2-m_1.
$$

L'inégalité contredit l'égalité en $\xi$. Ainsi, **$f_1<f_2$ sur l'intersection de leurs domaines à droite de 0**, et aussi à 0.

**b.** Fixons $y>0$. Pour $0<m_1<m_2\leq y$, notons $x_i$ l'abscisse où $f_i$ atteint cette ordonnée. Si $x_1\geq B_{m_2}$, alors $x_2<x_1$.

Si $x_1<B_{m_2}$, la question 9 a) donne $f_2(x_1)>y$. Par croissance de la seconde fonction, on obtient à nouveau $x_2<x_1$. Or, par Q8, $F(y/m_i)=y^{\alpha-1}x_i$.

Comme $y/m_1>y/m_2$, **$F$ est strictement croissante sur $[1,+\infty[$**.

**c.** Si $\alpha>1$, pour $Y\geq 2$, l'intégrale est minorée par sa valeur strictement positive en 2. Le facteur $Y^{\alpha-1}$ tend vers l'infini. Si $\alpha=1$, l'intégrande dépasse $1/t$, ce qui donne aussi $F(Y)\to+\infty$. Par continuité et stricte croissance,

$$
\boxed{F([1,+\infty[)=[0,+\infty[}.
$$

Il passe donc **exactement une courbe de $\Gamma_k$ par chaque point de $Q$**.

### Q10

#### Solution

**a.** Dans cette question, $0<\alpha<1$. Pour $s>1$, appliquons le théorème des accroissements finis à $v\mapsto v^{-1/2}$ sur $[s-1,s]$. Il donne un réel $c\in]s-1,s[$ tel que

$$
\frac1{\sqrt{s-1}}-\frac1{\sqrt s}=\frac1{2c^{3/2}}.
$$

On en déduit

$$
\boxed{\frac1{\sqrt{s-1}}-\frac1{\sqrt s}\leq \frac1{2(s-1)^{3/2}}}.
$$

**b.** Posons $R_\alpha(t)=(t^{2\alpha}-1)^{-1/2}-t^{-\alpha}$ pour $t>1$. La différence est positive. Par Q10 a), $t^\alpha R_\alpha(t)\to 0$ quand $t\to+\infty$. Fixons $\varepsilon>0$.

On peut choisir $A>1$ tel que $R_\alpha(t)\leq\varepsilon t^{-\alpha}$ pour $t\geq A$. L'intégrale de $R_\alpha$ sur $[1,A]$ est finie. Pour $Y\geq A$,

$$
Y^{\alpha-1}\int_A^Y R_\alpha(t)\,\mathrm dt\leq \frac{\varepsilon}{1-\alpha}.
$$

La contribution de $[1,A]$ tend vers 0 après multiplication par $Y^{\alpha-1}$. Comme $\varepsilon$ est arbitraire, tout le terme correctif tend vers 0. La contribution de $t^{-\alpha}$ vérifie

$$
Y^{\alpha-1}\int_1^Yt^{-\alpha}\,\mathrm dt=\frac{1-Y^{\alpha-1}}{1-\alpha}.
$$

On obtient la limite $L_\alpha$ suivante.

$$
\boxed{\lim_{Y\to+\infty}F(Y)=\frac{\sqrt{\alpha}}{1-\alpha}}.
$$

**c.** Pour $\frac12\leq\alpha<1$, la stricte croissance de Q9 b) donne pour image $[0,L_\alpha[$. Pour $x>0$, la séparatrice est le graphe

$$
y=\left(\frac{x}{L_\alpha}\right)^{1/(1-\alpha)}.
$$

Il passe **une courbe** par $(x_1,y_1)$ si $x_1<L_\alpha y_1^{1-\alpha}$, c'est-à-dire au-dessus de la séparatrice, axe des ordonnées compris. Il passe **zéro courbe** sur la séparatrice et en dessous. Cette courbe est croissante et convexe, et son prolongement part de l'origine avec une tangente horizontale.

```text
y
↑
│   une courbe                     ╱
│                                ╱    séparatrice
│                            __╱
│                    _______╱         zéro courbe
│   ________________╱
O──────────────────────────────────→ x
```

### Q11

#### Solution

**a.** Dans cette question, $0<\alpha<1/2$. Pour $Y>1$, posons $A(Y)=\displaystyle\int_1^Y (t^{2\alpha}-1)^{-1/2}\,dt$ et $p(Y)=(Y^{2\alpha}-1)^{-1/2}$. La dérivée de $F$ vérifie

$$
Y^{2-\alpha}F'(Y)=\sqrt{\alpha}\,H(Y)
$$

où $H(Y)=Yp(Y)-(1-\alpha)A(Y)$. En dérivant et en utilisant $A'=p$, on obtient

$$
H'(Y)=-\frac{\alpha}{(Y^{2\alpha}-1)^{3/2}}.
$$

Ainsi, $H$ est strictement décroissante. Au voisinage de 1 à droite, $A(Y)$ tend vers zéro et $p(Y)$ tend vers l'infini. **La dérivée $F'$ s'annule au plus une fois.**

**b.** Pour $s>1$, posons $\Delta(s)=(s-1)^{-1/2}-s^{-1/2}$. Comme $u\mapsto u^{-3/2}$ est décroissante sur $[s-1,s]$, on a

$$
\Delta(s)=\frac12\int_{s-1}^{s}u^{-3/2}\,du
$$

puis

$$
\boxed{\Delta(s)\ge \frac{1}{2s^{3/2}}}.
$$

La majoration de Q10 a), appliquée avec $s=Y^{2\alpha}$, donne $-H'(Y)\ge 2\alpha\Delta(Y^{2\alpha})$. La minoration ci-dessus fournit donc

$$
-H'(Y)\ge \alpha Y^{-3\alpha}.
$$

Pour $\alpha\le 1/3$, l'intégrale de $Y^{-3\alpha}$ sur $[2,+\infty[$ diverge. En intégrant l'inégalité à partir de 2, on trouve $H(Y)\to-\infty$. Ainsi,

$$
\boxed{\lim_{Y\to+\infty}Y^{2-\alpha}F'(Y)=-\infty}.
$$

**c.** Pour $0<\alpha\le 1/3$, les limites de $H$ et sa stricte décroissance assurent l'existence d'un unique zéro $Y_0>1$. La fonction $F$ croît strictement jusqu'à $Y_0$, puis décroît strictement.

Pour le maximum $M=F(Y_0)$, la relation $H(Y_0)=0$ donne

$$
\boxed{M=\frac{\sqrt{\alpha}\,Y_0^\alpha}{(1-\alpha)\sqrt{Y_0^{2\alpha}-1}}}.
$$

**d.** La limite de $F$ à l'infini est $L_\alpha=\sqrt{\alpha}/(1-\alpha)$ d'après Q10 b). La stricte décroissance sur $[Y_0,+\infty[$ donne $M>L_\alpha$. Posons $r=x_1y_1^{\alpha-1}$.

Chaque racine $Y\ge 1$ de $F(Y)=r$ donne la hauteur initiale $m=y_1/Y$. Sur $[1,Y_0]$, les valeurs de $F$ vont de 0 à $M$.

Sur $]Y_0,+\infty[$, elles parcourent $]L_\alpha,M[$.

- **Une courbe** si $0\le r\le L_\alpha$ ou si $r=M$.
- **Deux courbes** si $L_\alpha<r<M$.
- **Aucune courbe** si $r>M$.

Les frontières sont $C_{L_\alpha}$ et $C_M$. La courbe $C_c$ est d'équation $x=c\,y^{1-\alpha}$.

À $y>0$ fixé, $C_{L_\alpha}$ est à gauche de $C_M$. Les deux graphes $y=(x/c)^{1/(1-\alpha)}$ sont croissants et strictement convexes. Ils se prolongent à l'origine avec une tangente horizontale.

```text
y
↑
│  1 courbe        C_L     2 courbes          C_M     0 courbe
│                 ╱                         ╱
│               ╱                       ╱
│             ╱                     ╱
│          ╱                   ╱
│      ╱             ╱
O──────────────────────────────────────────────────────→ x
```

En un point $(x,y)$ de $C_M$, l'unique courbe intégrale qui le traverse est celle de départ $m=y/Y_0$. Sa pente, calculée en Q7 a), est

$$
f_m'(x)=\frac{y^\alpha}{\sqrt{\alpha}}\sqrt{1-Y_0^{-2\alpha}}.
$$

La pente de $C_M$ vaut $y^\alpha/((1-\alpha)M)$, ce qui donne la même expression par Q11 c). **La courbe $C_M$ est tangente en chacun de ses points à la courbe intégrale qui y passe.**

### Q12

#### Solution

**a.** Pour $1/3<\alpha\le 1/2$, posons $d_\alpha(t)=\Delta(t^{2\alpha})$. Au voisinage de 1 à droite,

$$
d_\alpha(t)\sim \frac{1}{\sqrt{2\alpha(t-1)}}.
$$

Au voisinage de $+\infty$, la majoration de Q10 a) donne $d_\alpha(t)=O(t^{-3\alpha})$. Ces deux estimations prouvent la convergence de l'intégrale dans

$$
\psi(\alpha)=\int_1^{+\infty}d_\alpha(t)\,dt+\frac{1}{\alpha-1}.
$$

La fonction $\Delta$ est strictement décroissante, comme le montre son écriture intégrale en Q11 b). Pour tout $t>1$, $t^{2\alpha}$ croît strictement en $\alpha$, si bien que l'intégrale décroît strictement. Le terme $1/(\alpha-1)$ est lui aussi strictement décroissant.

Pour $\alpha=1/2$ et $R>1$,

$$
\int_1^R d_{1/2}(t)\,dt=2\bigl(\sqrt{R-1}-\sqrt R+1\bigr).
$$

Cette expression tend vers 2. On en déduit

$$
\boxed{\psi(1/2)=0}.
$$

Par stricte décroissance, **$\psi(\alpha)>0$ pour $1/3<\alpha<1/2$.**

**b.** L'écriture $p(t)=t^{-\alpha}+d_\alpha(t)$ et la définition de $\psi$ donnent

$$
A(Y)=\frac{Y^{1-\alpha}}{1-\alpha}+\psi(\alpha)-\int_Y^{+\infty}d_\alpha(t)\,dt.
$$

En reportant dans $H$, les termes en $Y^{1-\alpha}$ s'annulent. Il reste

$$
H(Y)=Yd_\alpha(Y)-(1-\alpha)\psi(\alpha)+(1-\alpha)\int_Y^{+\infty}d_\alpha(t)\,dt.
$$

Le premier terme tend vers zéro puisque $3\alpha>1$, et la queue d'intégrale tend vers zéro par convergence. Par conséquent,

$$
\lim_{Y\to+\infty}H(Y)=-(1-\alpha)\psi(\alpha).
$$

Cette limite est strictement négative. D'après Q11 a), $H$ est strictement décroissante et tend vers l'infini en 1 à droite. **La dérivée $F'$ s'annule donc exactement une fois.**

**c.** **Oui, tous les résultats de Q11 d) s'étendent à $1/3<\alpha<1/2$.** La fonction $F$ croît de 0 à $M$ puis décroît vers $L_\alpha$. L'identité $H(Y_0)=0$ redonne la formule du maximum. Le dénombrement est donc identique, avec les seuils correspondant à cette valeur de $\alpha$.

Le calcul des pentes s'applique de la même manière à $C_M$.

## Bilan

La primitive de $y^k$ donne une première intégrale qui ramène la recherche des solutions à l'inversion d'une fonction croissante. Pour $k>-1$, l'intervalle maximal est borné exactement lorsque $k>1$. Le nombre de courbes d'une famille passant par un point s'obtient en comptant les antécédents d'un niveau de $F$. Quand $-1<k<0$, le niveau maximal décrit une enveloppe et le niveau limite sépare la région à deux courbes de la région à une courbe.

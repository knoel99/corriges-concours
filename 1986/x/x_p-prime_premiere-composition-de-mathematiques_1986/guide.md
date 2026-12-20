# X P prime — Première composition de mathématiques 1986 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1bddb5bb5c6dd3557b8edae9ef884402e4bb2633#diff-9ad449c8f420f9d65c936eaed2a9e0a8ad951310e8df64cac941ccf43cdf5b2a) |

## Présentation du sujet

Cette épreuve de quatre heures étudie, pour $x>0$ et $y>0$, l'équation différentielle

$$xy''+2y'+\frac{x}{y}=0.$$

Elle comprend deux parties indépendantes. La première suit les solutions à partir de leurs données de Cauchy et compare les courbes qui passent par un même point. Elle fait travailler les variations, l'intégration d'une équation différentielle et les limites aux bords d'un intervalle maximal. La deuxième donne une méthode de calcul d'une solution régulière en $0$ pour toute valeur $\eta>0$ prescrite en $1$. Elle mobilise le calcul intégral, l'ordre ponctuel sur des fonctions, la norme uniforme et les équations linéaires.

Les questions I.1 et II.1–2 donnent les calculs d'appui. I.3 et II.4 demandent davantage de temps. En I.3, traitez séparément le domaine de la solution et la limite de sa pente. En II.4, conservez les deux relations entre $g$ et $G$ de la question précédente. Elles contiennent encore une information après le calcul de la différence.

## Partie I

**Rappels de cours.** Multiplier une dérivée par un facteur strictement positif conserve son signe. Si le produit est strictement décroissant, il a au plus un zéro et passe alors du positif au négatif. Pour comparer deux solutions, on peut parfois exprimer la différence de leurs seconds membres comme un coefficient multiplié par leur différence. On obtient ici une équation linéaire à laquelle s'applique l'unicité du problème de Cauchy.

### Q1

> [!INDICATION]
> Multipliez $E$ par la puissance de $x$ qui permet de reconnaître une dérivée de produit dans les deux premiers termes.

> [!INDICATION]
> La pente de la solution a le signe du produit obtenu. Dans quel sens ce produit peut-il traverser zéro ?

#### Solution

**a.** Pour toute solution positive $y$, posons $P_y(x)=x^2y'(x)$. En multipliant l'équation par $x$, on obtient la dérivée suivante, strictement négative sur l'intervalle de définition.

$$P_y'(x)=-\frac{x^2}{y(x)}.$$

**b.** Un point critique $x_*$ de $\varphi$ est un zéro de $P_\varphi$. La stricte décroissance du produit impose une pente positive à gauche de ce point et négative à droite. Un tel point est un maximum strict.

**La fonction $\varphi$ ne présente aucun minimum sur $I$.**

**c.** Si $P_\varphi$ ne s'annule pas, son signe est constant et $\varphi$ est strictement monotone sur $I$. S'il s'annule en $x_*$, **$\varphi$ est strictement décroissante sur $[x_*,b[$**.

> [!METHODE]
> Pour lire les extrema après multiplication par un facteur positif, étudiez d'abord le signe du produit, puis revenez à celui de la dérivée. Le produit $P_\varphi$ peut avoir une variation simple même lorsque $\varphi'$ est difficile à étudier directement.

### Q2

> [!INDICATION]
> Pour l'unicité, essayez d'écrire une équation linéaire sur la différence de deux solutions positives. Le produit $xy$ simplifie le terme de dérivée première.

> [!INDICATION]
> Dans le raisonnement proposé, quel est le signe de $\varphi_2-\varphi_1$ avant le premier nouveau point d'intersection ? Intégrez la dérivée de $x^2(\varphi_2'-\varphi_1')$ sur cet intervalle.

#### Solution

**a.** Avec $v=xy$, l'équation $E$ devient

$$v''=-\frac{x^2}{v}.$$

Pour $v_i=x\varphi_i$, la différence $z=v_2-v_1$ satisfait une équation linéaire à coefficient continu sur l'intervalle commun.

$$z''=\frac{x^2}{v_1v_2}z.$$

Si $\varphi_1$ et $\varphi_2$ avaient même pente en $x_0$, on aurait $z(x_0)=0$ et $z'(x_0)=0$. Par unicité du problème de Cauchy linéaire, $z$ serait identiquement nulle sur l'intervalle commun, où les solutions sont supposées distinctes. Ainsi

$$\boxed{\varphi_1'(x_0)\ne\varphi_2'(x_0).}$$

Pour les questions suivantes, justifions l'existence locale à partir de données $v(x_0)=A>0$ et $v'(x_0)=B$ en un point $x_0>0$. Sur $J=[x_0-h,x_0+h]\subset]0,+\infty[$, posons $v_0(x)=A+B(x-x_0)$ et définissons

$$\Phi(v)(x)=v_0(x)-\int_{x_0}^x (x-t)\frac{t^2}{v(t)}\,dt.$$

Pour $h$ assez petit, $v_0\ge 3A/4$ sur $J$. Posons $M=\max_{t\in J}t^2$. Dès que $v\ge A/2$, la correction intégrale est majorée en valeur absolue par $Mh^2/A$.

On choisit $h$ pour que cette borne soit au plus $A/4$. Si $v,w\ge A/2$, on a de plus

$$\|\Phi(v)-\Phi(w)\|_\infty\le\frac{2Mh^2}{A^2}\|v-w\|_\infty.$$

En choisissant $h$ tel que le coefficient soit strictement inférieur à $1$, l'itération de $\Phi$ à partir de $v_0$ reste minorée par $A/2$ et ses écarts successifs sont majorés par les termes d'une suite géométrique sommable.

Elle converge uniformément vers une fonction continue $v\ge A/2$ qui vérifie $v=\Phi(v)$. En dérivant deux fois, on retrouve l'équation et les données prescrites. Cela donne une solution positive locale $y=v/x$. L'unicité permet de recoller les solutions de mêmes données sur l'union de leurs intervalles, ce qui donne la solution maximale.

À une borne finie $a>0$, supposons que $y$ et $y'$ aient des limites finies et que la première soit positive. Les limites de $v$ et $v'$ sont alors finies, avec $v(a+)>0$.

L'équation de $v''$ se prolonge par continuité en $a$. La solution locale de données $v(a+),v'(a+)$ coïncide avec $v$ à droite de $a$ par unicité de l'équation linéaire des différences et fournit un prolongement positif.

**b.** Supposons $\varphi_1'(x_0)<\varphi_2'(x_0)$. La différence $w=\varphi_2-\varphi_1$ est strictement positive juste à droite de $x_0$. Sous l'hypothèse $H$, son premier zéro à droite existe par continuité. Notons-le $x_1$.

La fonction $w$ est positive sur $]x_0,x_1[$. Posons $D=x^2w'$. La Q1 donne, sur $[x_0,x_1]$,

$$D(x)=x_0^2\bigl(\varphi_2'(x_0)-\varphi_1'(x_0)\bigr)+\int_{x_0}^x t^2\frac{\varphi_2(t)-\varphi_1(t)}{\varphi_1(t)\varphi_2(t)}\,dt.$$

L'intégrale est positive ou nulle. On obtient $\varphi_2'(x)>\varphi_1'(x)$ sur $[x_0,x_1]$, puis $\varphi_2(x)>\varphi_1(x)$ pour $x_0<x\le x_1$. **L'hypothèse $H$ est donc impossible.**

Les deux courbes n'ont donc aucun autre point commun à droite de $x_0$. À gauche, $w'(x_0)>0$ donne $w<0$ près de $x_0$. Si $w$ s'annulait encore à gauche de $x_0$, l'ensemble de ses zéros, fermé et éloigné de $x_0$, aurait un plus grand élément $x_2$. Sur $]x_2,x_0[$, $w$ serait négative, donc $D'=x^2w/(\varphi_1\varphi_2)<0$ et $D(x)>D(x_0)>0$ : $w'=D/x^2>0$, et $w$ croîtrait sur $[x_2,x_0]$. Alors $w(x)>w(x_2)=0$ sur $]x_2,x_0[$, ce qui contredit $w<0$ sur cet intervalle. Ainsi $w$ ne s'annule pas à gauche de $x_0$ : elle y est négative, et $D'<0$, $D(x)>D(x_0)>0$ sur tout l'intervalle commun.

> [!METHODE]
> Le premier contact transforme une information locale sur les pentes en un ordre global. Jusqu'à ce contact, les courbes sont ordonnées. Ce signe détermine celui de l'intégrande, qui renforce la comparaison des pentes.

Pour le côté gauche, gardez le point de rencontre $x_0$ comme référence : $w'(x_0)>0$ donne $w(x)<0$ près de $x_0$, et le raisonnement précédent montre que $w$ reste négative sur tout l'intervalle commun à gauche de $x_0$. La formule intégrée devient alors

$$D(x)=D(x_0)-\int_x^{x_0}\frac{t^2w(t)}{\varphi_1(t)\varphi_2(t)}\,dt.$$

L'intégrande est négative. Le signe moins devant l'intégrale explique pourquoi $D$ est plus grand à gauche qu'au point de rencontre, alors que $w$ y est négative.

Dans la preuve de l'existence locale, le choix d'un intervalle court sert deux fois. Il garde les itérées à distance de $v=0$, puis rend les écarts sommables. Pour estimer la différence des intégrales, utilisez $|1/v-1/w|\le 4|v-w|/A^2$ lorsque $v,w\ge A/2$. La borne reste valable à gauche du point initial, en prenant la valeur absolue de l'intégrale orientée.

### Q3

> [!INDICATION]
> Pour la branche régulière, remontez à $\psi'$ en intégrant l'identité de I.1 depuis zéro. Examinez la contribution de la borne avant de diviser par $x^2$.

> [!INDICATION]
> Pour chaque branche, utilisez I.2 à gauche de $c$. Étudiez ensuite $D_i=x^2(\psi_i'-\psi')$ en remontant de $c$ vers sa borne gauche.

> [!INDICATION]
> À une borne strictement positive, recherchez les limites permettant un prolongement. Si une branche tend vers zéro et que sa pente reste bornée, comparez sa hauteur à la distance à la borne.

#### Solution

**a.** La régularité de $\psi$ en $0$ donne $\lim_{x\downarrow0}P_\psi(x)=0$. Comme $\psi(0)>0$, on peut intégrer dès $0$.

$$P_\psi(x)=-\int_0^x\frac{t^2}{\psi(t)}\,dt.$$

Sur $[0,c]$, la fonction $1/\psi$ est bornée, d'où $P_\psi(x)=O(x^3)$ et $\psi'(x)=O(x)$ au voisinage de $0$. L'intégrale est strictement positive avant le signe moins pour $x>0$. Par conséquent

$$\boxed{\psi'(0)=0.}$$

$$\boxed{\psi'(c)<0.}$$

**b.** Par la Q2, $\psi_1(x)>\psi(x)$ pour $a_1<x<c$. La dérivée de $D_1=P_{\psi_1}-P_\psi$ est alors strictement positive sur cet intervalle.

$$D_1'(x)=x^2\left(\frac{1}{\psi(x)}-\frac{1}{\psi_1(x)}\right).$$

On a donc $D_1(x)\le D_1(c)<0$. Puisque $\psi$ est décroissante, $\psi_1(x)\ge\psi(c)>0$ à gauche de $c$.

Si $a_1>0$, la dérivée $P_{\psi_1}'$ reste bornée près de la borne, donc $P_{\psi_1}$ admet une limite finie. Il en va de même pour $\psi_1'$, puis pour $\psi_1$. Cette dernière limite est positive, si bien que le prolongement de la Q2.a contredirait la maximalité. On en déduit

$$\boxed{a_1=0.}$$

La dérivée $D_1'(x)$ est comprise entre $0$ et $x^2/\psi(c)$. Elle est intégrable près de zéro, si bien que $D_1$ y a une limite finie $L_1$, strictement négative.

$$L_1\le D_1(c).$$

Comme $P_\psi$ tend vers zéro, $\psi_1'(x)\sim L_1/x^2$ en $0$. En intégrant entre $x$ et un point fixe, on trouve $\psi_1(x)\sim -L_1/x$.

$$\boxed{\lim_{x\downarrow0}\psi_1'(x)=-\infty.}$$

$$\boxed{\lim_{x\downarrow0}\psi_1(x)=+\infty.}$$

**c.** Par la Q2, $\psi_2(x)<\psi(x)$ pour $a_2<x<c$. La différence $D_2=P_{\psi_2}-P_\psi$ a donc une dérivée strictement négative sur $]a_2,c[$. En posant $\delta=c^2\bigl(\psi_2'(c)-\psi'(c)\bigr)>0$, on obtient

$$\boxed{D_2(x)\ge\delta.}$$

La formule du a. et la décroissance de $\psi$ donnent, sur $]a_2,c]$,

$$x^2\psi_2'(x)\ge \delta-\frac{x^3}{3\psi(c)}.$$

Si $a_2=0$, il en résulte $\psi_2'(x)\ge\delta/(2x^2)$ pour $x$ assez petit. En intégrant de $x$ à un point fixe suffisamment petit, on obtiendrait $\psi_2(x)\to-\infty$, ce qui contredit sa positivité. Ainsi

$$\boxed{a_2>0.}$$

Comme $P_{\psi_2}$ est strictement décroissante, $\psi_2$ est monotone près de $a_2$. Elle est bornée entre $0$ et $\psi$ et admet donc une limite finie. Si cette limite était positive, on prolongerait $\psi_2$ comme au b. Par conséquent

$$\boxed{\lim_{x\downarrow a_2}\psi_2(x)=0.}$$

La décroissance de $P_{\psi_2}$ lui donne une limite en $a_2$, finie ou égale à $+\infty$.

Si cette limite était finie, $\psi_2'$ serait bornée. Il existerait alors $M>0$ tel que $\psi_2(x)\le M(x-a_2)$ près de la borne. Or, pour un point fixe $r\in]a_2,c]$,

$$P_{\psi_2}(x)=P_{\psi_2}(r)+\int_x^r\frac{t^2}{\psi_2(t)}\,dt.$$

Au voisinage de $a_2$, l'intégrande est au moins $a_2^2/[M(t-a_2)]$. L'intégrale diverge quand $x\downarrow a_2$, ce qui contredit la limite finie. Comme $a_2>0$,

$$\boxed{\lim_{x\downarrow a_2}\psi_2'(x)=+\infty.}$$

> [!PIEGE]
> La positivité du numérateur de $x^2\psi_2'$ près de zéro fournit une minoration de $\psi_2'$ si l'on suppose $a_2=0$. Pour la convertir en une contradiction, intégrez depuis $x$ vers un point fixe. C'est la valeur de la fonction à gauche qui est alors forcée à devenir négative.

Le raisonnement de prolongement repose sur deux conditions qui se vérifient séparément. À une borne $a>0$, le facteur $1/x^2$ est borné, et une limite positive de la solution garde $1/y$ borné. On peut donc contrôler successivement $P_y$, $y'$ et $y$.

À la borne $a_2$, la seconde condition échoue. Si la pente était bornée malgré tout, l'annulation de $\psi_2$ donnerait une majoration linéaire et l'intégrale de $t^2/\psi_2(t)$ serait au moins logarithmique.

Pour justifier l'équivalent au b., fixez $\varepsilon>0$ inférieur à $-L_1$. Pour $t$ assez petit, $t^2\psi'_1(t)$ est compris entre $L_1-\varepsilon$ et $L_1+\varepsilon$.

Intégrez de $x$ à un petit point fixe, puis multipliez par $x$. Les limites inférieure et supérieure de $x\psi_1(x)$ sont alors comprises entre $-L_1-\varepsilon$ et $-L_1+\varepsilon$.

### Q4

> [!INDICATION]
> Prenez la pente en $1$ comme paramètre et comparez-la à celle de la branche régulière. Utilisez la borne gauche trouvée en I.3 pour déterminer quelles courbes doivent figurer sur le dessin.

#### Solution

Pour chaque pente $s$ en $1$, la Q2.a donne une unique solution positive maximale passant par $(1,\psi(1))$. La Q3 avec $c=1$ classe leurs restrictions à gauche.

| Pente en $1$ | Comportement à gauche |
|---|---|
| $s=\psi'(1)$ | Courbe de $\psi$, décroissante, de limite $\psi(0)>0$ et de tangente horizontale en $0$. |
| $s<\psi'(1)$ | Courbe strictement décroissante au-dessus de $\psi$ sur $]0,1[$, avec asymptote verticale $x=0$. |
| $s>\psi'(1)$ | La solution s'arrête en $a_2>0$, où sa limite est nulle. |

**Les pentes admissibles sur tout $]0,1]$ sont exactement celles qui vérifient $s\le\psi'(1)$.** Parmi les branches singulières, plus la pente finale est petite, plus la courbe est haute à gauche, d'après la Q2.

Le schéma représente la courbe régulière $r$ et deux branches singulières $1$ et $2$, avec une pente finale plus petite pour la branche $2$. Le point commun est $(1,\psi(1))$.

~~~text
 y
 ↑  1  2
 │  1   2
 │   1    2
 │    1      2
 │      1        2
 rrrrr    1          2
 │    rrrrrr 1          2
 │          rrrrr 11       2
 │               rrrrr 111  22
 │                    rrrrr11122
 │                         rrrrr●
 └──────────────────────────────┴──→ x
 0                              1
~~~

> [!METHODE]
> Marquez le point commun et les tangentes finales. Placez d'abord la branche régulière en inscrivant sa tangente horizontale au bord gauche, puis dessinez les branches singulières de la plus haute à la plus basse. Pour vérifier leur ordre, comparez leurs pentes en $1$ et remontez vers la gauche.

Les étiquettes $1$ et $2$ du dessin désignent deux branches de pente finale strictement inférieure à celle de $r$. Elles représentent deux choix dans une famille paramétrée par la pente. L'asymptote commune exprime une divergence de la hauteur, et les pentes en $1$ déterminent de quel côté de la courbe régulière se trouvent les branches.

### Q5

> [!INDICATION]
> Quel changement d'échelle envoie $(1,\varphi(1))$ sur $(\lambda,\lambda\varphi(1))$ tout en conservant la pente ? Vérifiez ensuite l'équation par la règle de dérivation des fonctions composées.

#### Solution

L'homothétie de rapport $\lambda$ centrée à l'origine envoie le graphe de $\varphi$ sur celui de

$$\boxed{\varphi_\lambda(x)=\lambda\varphi(x/\lambda).}$$

Cette fonction est définie sur $]\lambda a,\lambda b[$. En posant $t=x/\lambda$, on obtient $\varphi_\lambda'(x)=\varphi'(t)$ et $\varphi_\lambda''(x)=\varphi''(t)/\lambda$. Le membre gauche de l'équation pour $\varphi_\lambda$ en $x$ vaut donc

$$t\varphi''(t)+2\varphi'(t)+\frac{t}{\varphi(t)}=0.$$

Les données demandées sont

$$\boxed{\varphi_\lambda(\lambda)=\lambda\varphi(1).}$$

$$\boxed{\varphi_\lambda'(\lambda)=\varphi'(1).}$$

Tout prolongement positif de $\varphi_\lambda$ fournirait, par l'homothétie inverse, un prolongement positif de $\varphi$. La solution obtenue est donc maximale.

> [!METHODE]
> Lorsqu'une transformation conserve une équation différentielle, vérifiez-la sur les trois termes de l'équation puis contrôlez les données au point transformé. L'inversibilité de la transformation transmet la maximalité des intervalles.

## Partie II

**Rappels de cours.** Une convergence uniforme de fonctions continues conserve la continuité. Une fonction linéaire bornée en norme uniforme respecte ensuite le passage à la limite uniforme. Quand les dérivées sont d'abord obtenues sur $]0,1]$, le théorème des accroissements finis permet de justifier leur prolongement à droite en $0$ à partir des limites et de la continuité déjà établies.

### Q1

> [!INDICATION]
> Les deux sommes de dérivées à intégrer se reconnaissent dans les membres gauches des deux premières expressions demandées. Intégrez entre $x$ et $1$.

> [!INDICATION]
> Exprimez $\psi'(1)$ à l'aide de la première intégrale en $0$, puis éliminez $\psi'(x)$. Au bord $x=0$, utilisez directement les identités intégrées.

#### Solution

**a.** Supposons qu'une solution $\psi$, de classe $C^2$ jusqu'en zéro, vérifie $\psi(1)=\eta>0$. On a, sur $]0,1]$, la dérivée strictement négative

$$(x^2\psi')'=-\frac{x^2}{\psi}.$$

Comme $x^2\psi'(x)$ tend vers zéro en $0$, la fonction $\psi$ est strictement décroissante sur $]0,1]$. Par continuité, $\psi(x)\ge\eta$ sur $[0,1]$.

Par ailleurs, $(x\psi'+\psi)'=-x/\psi$ pour $x>0$. En intégrant les deux identités de $x$ à $1$, puis en évaluant la première en zéro, on obtient

$$\boxed{x^2\psi'(x)-\psi'(1)=\int_x^1\frac{t^2}{\psi(t)}\,dt.}$$

$$\boxed{x\psi'(x)+\psi(x)-\psi'(1)-\eta=\int_x^1\frac{t}{\psi(t)}\,dt.}$$

$$\boxed{\psi'(1)=-\int_0^1\frac{t^2}{\psi(t)}\,dt.}$$

Les intégrandes sont continues jusqu'en $0$, ce qui justifie les formules sur $[0,1]$.

**b.** En substituant la troisième identité dans la première, on obtient, pour $x>0$,

$$\psi'(x)=-\frac{1}{x^2}\int_0^x\frac{t^2}{\psi(t)}\,dt.$$

La seconde identité donne alors

$$\psi(x)-\eta=\left(\frac1x-1\right)\int_0^x\frac{t^2}{\psi(t)}\,dt+\int_x^1\frac{t-t^2}{\psi(t)}\,dt.$$

En $0$, les deuxième et troisième identités du a. donnent

$$\psi(0)-\eta=\int_0^1\frac{t-t^2}{\psi(t)}\,dt.$$

Ces deux valeurs correspondent à la définition de $T$.

$$\boxed{\psi=\eta+T(1/\psi).}$$

> [!METHODE]
> Le premier membre contenant $x^2\psi'$ vient de la forme utilisée en partie I. Le second vient de $(x\psi)'=x\psi'+\psi$. En intégrant les deux, on sépare les effets des deux conditions au bord, la régularité en $0$ et la valeur prescrite en $1$.

Le facteur singulier $1/x$ dans la définition de $T$ provient de l'élimination de la dérivée à partir de la première identité. Comme $1/\psi$ est borné, il multiplie une intégrale qui est $O(x^3)$. Le terme correspondant vaut donc $O(x^2)$, ce qui explique l'expression distincte de $T$ en zéro.

### Q2

> [!INDICATION]
> Introduisez une notation pour $\int_0^x t^2f(t)\,dt$. Au premier calcul de dérivée, regardez quels termes issus des bornes variables se compensent.

> [!INDICATION]
> Dans le quotient par $x^3$, posez $t=xs$. Reliez la limite de ce quotient au taux d'accroissement de $(Tf)'$ en zéro.

> [!INDICATION]
> Pour obtenir à la fois le signe et la norme, réintégrez la première dérivée en partant de la valeur en $1$. Testez ensuite le cas où $f$ est constante.

#### Solution

**a.** Soit $f$ continue sur $[0,1]$. Notons $A_f(x)=\int_0^x t^2 f(t)\,dt$. Pour $x>0$, la dérivation de la formule qui définit $T$ donne

$$\boxed{(Tf)'(x)=-\frac{A_f(x)}{x^2}.}$$

$$\boxed{(Tf)''(x)=\frac{2A_f(x)}{x^3}-f(x).}$$

Comme $A_f(x)=O(x^3)$ près de zéro, le premier terme de la formule de $Tf(x)$ tend vers zéro et $Tf$ est continue en $0$. Le changement de variable $t=xs$ donne

$$\frac{A_f(x)}{x^3}=\int_0^1 s^2 f(xs)\,ds.$$

Ce quotient tend vers $f(0)/3$, car $f(xs)$ tend uniformément vers $f(0)$ pour $s\in[0,1]$. Ainsi $(Tf)'(x)$ tend vers zéro au bord gauche.

Le théorème des accroissements finis entre $0$ et $x$ donne la dérivée à droite en zéro. Puis le quotient $\bigl((Tf)'(x)-(Tf)'(0)\bigr)/x$ donne la dérivée seconde à droite. On obtient

$$\boxed{(Tf)'(0)=0.}$$

$$\boxed{(Tf)''(0)=-\frac{f(0)}3.}$$

La formule de $(Tf)''(x)$ a bien cette limite en zéro. **Ainsi $Tf$ est de classe $C^2$ sur $[0,1]$.**

**b.** Directement par la définition, $(Tf)(1)=0$. En intégrant la formule de $(Tf)'$, avec $A_f(s)/s^2$ prolongé par zéro en $s=0$, on a

$$Tf(x)=\int_x^1\frac{A_f(s)}{s^2}\,ds.$$

Si $f\ge0$, alors $A_f\ge0$. Si de plus $f\not\equiv0$, sa continuité assure sa stricte positivité sur un intervalle inclus dans $]0,1[$.

Dès lors $A_f(s)>0$ dans un voisinage de $1$. Il s'ensuit que $Tf(x)>0$ pour chaque $x<1$.

**L'unique exception est $f\equiv0$, pour laquelle $Tf\equiv0$.**

**c.** Les formules intégrales donnent la linéarité de $T$ de $\mathcal E=C([0,1],\mathbb R)$ dans $\mathcal F=C^2([0,1],\mathbb R)$. Comme $|A_f(s)|\le \|f\|_\infty s^3/3$, la représentation précédente donne

$$|Tf(x)|\le \frac{1-x^2}{6}\|f\|_\infty.$$

$$\boxed{\|Tf\|_\infty\le\frac16\|f\|_\infty.}$$

La constante est atteinte pour $f\equiv1$, puisque $T(1)(0)=1/6$.

> [!METHODE]
> Avec une intégrale à borne variable, faites apparaître le terme issu de chaque borne avant de simplifier. Ici, la dérivation de la définition donne deux contributions opposées, issues de $A_f'(x)$ et de la borne inférieure de la seconde intégrale.

L'intégrale de $s/3$ entre $x$ et $1$ donne la valeur exacte de $T(1)(x)$.

$$T(1)(x)=\frac{1-x^2}{6}.$$

Cette valeur fournit la majoration générale par comparaison à la constante $\|f\|_\infty$. Elle est maximale en zéro, ce qui explique la constante de la borne uniforme.

### Q3

> [!INDICATION]
> Considérez l'application $h\mapsto\eta+T(1/h)$ sur les fonctions minorées par $\eta$. Que fait-elle à une comparaison $h\le k$ ? Examinez sa composée avec elle-même.

> [!INDICATION]
> Initialisez séparément la comparaison de deux termes pairs et l'encadrement entre un terme pair et le terme impair suivant. Pour le passage à la limite, estimez la différence des inverses en norme uniforme.

#### Solution

**a.** Pour toute fonction continue $h\ge\eta$ sur $[0,1]$, posons $F(h)=\eta+T(1/h)$. La récurrence est

$$g_{n+1}=F(g_n).$$

La fonction $g_0\equiv\eta$ appartient à $\mathcal F$. Si $g_n\in\mathcal F$ et $g_n\ge\eta$, alors $1/g_n$ est continue et positive.

Par la Q2, $F(g_n)\in\mathcal F$, $F(g_n)\ge\eta$ et $F(g_n)(1)=\eta$.

**Toutes les $g_n$ sont de classe $C^2$, minorées par $\eta$ et de valeur $\eta$ en $1$.**

**b.** Si $\eta\le h\le k$ sur $[0,1]$, alors $1/k\le1/h$. Par linéarité et positivité de $T$, $F(k)\le F(h)$. L'application composée $F^2$ préserve donc l'ordre.

On a $g_0\le g_2$ par la minoration. En appliquant $F$ à $g_0\le g_1$, on obtient $g_2\le g_1$.

Ces deux comparaisons et l'application de $F$ à la première donnent les inégalités ci-dessous au rang initial. Il suffit ensuite d'appliquer la puissance $p$ de $F^2$.

$$\boxed{g_{2p}\le g_{2p+2}.}$$

$$\boxed{g_{2p}\le g_{2p+1}.}$$

$$\boxed{g_{2p+3}\le g_{2p+1}.}$$

Les inégalités sont strictes sur $[0,1[$. En effet, $F(h)>F(k)$ sur $[0,1[$ dès que $h\le k$ et $h\not\equiv k$, d'après la Q2.b.

L'initialisation stricte résulte de $g_0<g_2$ et $g_0<g_1$, par positivité stricte de l'image des inverses.

**c.** Pour tout $x$, la suite des termes pairs est croissante et majorée par $g_1(x)$. Celle des termes impairs est décroissante et minorée par $\eta$.

Elles convergent donc simplement vers deux fonctions $g$ et $G$, toutes deux à valeurs dans $[\eta,g_1(x)]$ au point $x$. En passant à la limite dans $g_{2p}\le g_{2p+1}$, on trouve

$$g(x)\le G(x).$$

**d.** Les deux convergences sont uniformes d'après l'énoncé, donc $g$ et $G$ sont continues. Pour $h,k\ge\eta$, l'inégalité $\|1/h-1/k\|_\infty\le\eta^{-2}\|h-k\|_\infty$ et la Q2.c donnent

$$\|F(h)-F(k)\|_\infty\le\frac{1}{6\eta^2}\|h-k\|_\infty.$$

On passe alors à la limite dans $g_{2p+2}=F(g_{2p+1})$ et dans $g_{2p+1}=F(g_{2p})$, ce qui donne

$$\boxed{g=\eta+T(1/G).}$$

$$\boxed{G=\eta+T(1/g).}$$

Puisque $1/g$ et $1/G$ sont continues, **$g$ et $G$ appartiennent à $\mathcal F$**.

> [!PIEGE]
> Le coefficient de l'estimation en II.3.d dépend de $\eta$. Le passage à la limite utilise une estimation de continuité. Un argument de contraction avec ce coefficient exigerait en plus $\eta>1/\sqrt{6}$, alors que l'énoncé laisse $\eta$ arbitrairement petit.

On peut aussi retrouver les convergences uniformes admises par l'énoncé. Pour $n\ge1$, la formule de II.2.a et $g_{n-1}\ge\eta$ donnent

$$|g_n'(x)|\le\frac{x}{3\eta}.$$

Toutes les $g_n$, y compris $g_0$, sont donc lipschitziennes de constante au plus $1/(3\eta)$. Leurs deux limites simples héritent de cette borne, en passant à la limite dans les inégalités entre deux valeurs. Sur un maillage fini de $[0,1]$, les erreurs aux nœuds tendent vers zéro. En dehors des nœuds, l'erreur supplémentaire est au plus deux fois la constante de Lipschitz multipliée par le pas du maillage. En choisissant d'abord un pas assez petit, puis assez d'itérations pour les nœuds, on obtient l'uniformité sur tout l'intervalle.

### Q4

> [!INDICATION]
> Calculez la dérivée seconde de $x\,Tf(x)$ à l'aide de II.2. Exploitez ensuite les deux relations croisées obtenues en II.3.

> [!INDICATION]
> Cherchez, parmi $xg$ et $xG$, une fonction qui satisfait la même équation linéaire que $u$. Comparez leurs valeurs aux deux extrémités.

#### Solution

**a.** On a $u(x)=x(G(x)-g(x))$. Comme $G(1)$ et $g(1)$ valent $\eta$, le produit et sa dérivée donnent

$$\boxed{u(0)=0.}$$

$$\boxed{u(1)=0.}$$

$$\boxed{u'(0)=G(0)-g(0).}$$

**b.** D'après la Q2.a, pour toute $f\in\mathcal E$ et $x>0$,

$$\bigl(x\,Tf(x)\bigr)''=-x f(x).$$

L'identité est aussi valable en $0$ par continuité. En l'appliquant aux deux relations de la Q3.d, on obtient $(xG)''=-x/g$ et $(xg)''=-x/G$. Par différence, sur tout $[0,1]$,

$$\boxed{u''(x)=-\frac{u(x)}{g(x)G(x)}.}$$

**c.** Prenons $v(x)=xg(x)$. L'identité $(xg)''=-x/G$ montre que $v$ satisfait la même équation linéaire que $u$.

$$v''(x)=-\frac{v(x)}{g(x)G(x)}.$$

Le wronskien $W=u'v-uv'$ a pour dérivée $u''v-uv''=0$. Puisque $u(0)$ et $v(0)$ sont nuls, $W$ est identiquement nul.

Pour $x>0$, on a $v(x)\ge x\eta>0$. Comme la dérivée du quotient $u/v$ est $W/v^2$, ce quotient est constant. Il vaut zéro en $1$, d'où

$$\boxed{u\equiv0.}$$

Ainsi $g=G$ sur $]0,1]$, puis en $0$ par continuité. Leur limite commune $\psi$ est positive et de classe $C^2$ sur l'intervalle fermé.

Les propriétés de $T$ donnent $\psi(1)=\eta$ et $\psi'(0)=0$. De plus, l'identité $(x\psi)''=-x/\psi$ donne l'équation $E$ sur $]0,1]$ et se prolonge en zéro.

Les deux sous-suites convergent uniformément vers $\psi$. Il en va donc de même pour la suite entière.

$$\boxed{\psi=\lim_{n\to\infty}g_n.}$$

> [!PIEGE]
> La relation $u''=-u/(gG)$ impose à $u$ une concavité lorsqu'elle est positive. Une fonction concave nulle aux deux extrémités peut rester positive entre elles. L'information supplémentaire décisive est l'existence de $v=xg$, qui satisfait la même équation et reste strictement positive sur $]0,1]$.

Pour le calcul, les résultats de II.3 donnent un critère d'arrêt mesurable à chaque étape.

$$\|g_{2p}-\psi\|_\infty\le\|g_{2p+1}-g_{2p}\|_\infty.$$

La même borne vaut pour l'erreur de $g_{2p+1}$. La preuve fournit aussi l'unicité parmi les solutions positives régulières de valeur $\eta$ en $1$. Si $\widetilde\psi$ en est une, II.1 donne $\widetilde\psi\ge g_0$ et $F(\widetilde\psi)=\widetilde\psi$.

Le renversement de l'ordre applique successivement les bornes $g_0\le\widetilde\psi\le g_1$, puis $g_{2p}\le\widetilde\psi\le g_{2p+1}$ à chaque rang. Les deux suites ayant la même limite, $\widetilde\psi=\psi$.

## Bilan

- **Comparer des branches.** Après avoir trouvé une dérivée de produit, écrivez la même identité pour deux solutions et soustrayez. Un premier contact donne le signe de la différence sur un intervalle entier. Il devient alors possible de comparer les pentes, même loin du point où les données sont connues.
- **Étudier une borne maximale.** Pour une borne positive, vérifiez si les données de Cauchy ont des limites finies et si la hauteur reste positive. À la borne singulière $0$, étudiez d'abord $x^2y'$ et retrouvez ensuite la pente et la hauteur par division et intégration.
- **Exploiter une itération qui renverse l'ordre.** L'application composée deux fois conserve l'ordre. Les sous-suites paires et impaires encadrent ainsi la solution et donnent un contrôle uniforme de l'écart après la preuve de leur coïncidence.
- **Utiliser deux solutions de la même équation linéaire.** Leur wronskien est constant quand le terme en dérivée première est absent. Une borne le fixe. L'autre borne donne la valeur du quotient sur l'intervalle où le dénominateur est positif.

# X P prime — Première composition de mathématiques 1990 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures étudie une famille d'équations différentielles autonomes. On travaille dans le demi-plan $P=\{(x,y)\mid y>0\}$, pour un exposant réel $k\geqslant -1$.

$$
(E_k)\qquad y''=y^k
$$

L'ensemble $S_k$ regroupe les solutions maximales telles que $f'(0)=0$. On note $\Gamma_k$ l'ensemble de leurs graphes. La hauteur initiale $m=f(0)>0$ distingue les courbes de la famille. Le nombre de courbes qui traversent un point donné peut varier avec la position du point. Par symétrie autour de l'axe des ordonnées, il suffit de faire l'étude dans $Q=\{(x,y)\mid x\geqslant 0,\ y>0\}$ quand le sujet le demande.

- **Partie I, Q1 à Q5.** Deux résolutions explicites donnent des premiers exemples. Dans le cas $k=-1$, l'équation admet un changement d'échelle qui réduit à une seule courbe l'étude de toute la famille. Les questions de comptage se ramènent alors aux variations d'une fonction définie par une intégrale.
- **Partie II, Q6 et Q7.** Pour $k>-1$, une première intégration relie la pente à l'ordonnée. On en déduit l'intervalle maximal, puis le comportement de la courbe à ses extrémités.
- **Partie III, Q8 à Q12.** À point fixé, on fait cette fois varier la hauteur initiale. Après normalisation, un décompte d'antécédents donne les régions où passent zéro, une ou deux courbes. La difficulté porte sur le signe d'une dérivée et sur l'approche de la limite à l'infini.

Les Q1, Q2 et Q6 b)–c) donnent des points d'appui rapides. Soignez la formule intégrale de Q7 a), réutilisée dans tout le décompte. À partir de Q10, gardez du temps pour traiter séparément le seuil de convergence à l'infini et l'égalité sur les courbes frontières.

## Partie I

Les cas $k=0$ et $k=1$ permettent de déterminer les solutions par intégration directe. Pour $k=-1$, on cherche d'abord une relation entre $f$ et $f'$, puis on étudie une intégrale dont les variations commandent le nombre de courbes.

**Rappel de cours.** Une fonction dérivable de dérivée strictement positive est strictement croissante. Elle définit une bijection sur son image, dont l'inverse est dérivable avec une dérivée égale à l'inverse de la dérivée correspondante. On s'en sert ici pour construire les solutions en paramétrant leur graphe par la pente.

### Q1

> [!INDICATION]
> Intégrer deux fois en appliquant l'une après l'autre les conditions en 0. Pour compter les courbes qui passent par un point, isoler la hauteur du sommet et vérifier qu'elle est admissible.

#### Solution

**a.** Pour $k=0$, on intègre deux fois $f''=1$. Les conditions initiales en zéro fixent les constantes.

$$
\boxed{f(x)=m+\frac{x^2}{2}}
$$

Cette fonction reste positive sur $\mathbb R$, qui est donc son intervalle maximal. Les courbes de $\Gamma_0$ sont **les paraboles d'axe vertical et de sommet $(0,m)$**, pour $m>0$.

**b.** Le passage par $(x_1,y_1)$ impose $m=y_1-x_1^2/2$. Il passe **une courbe** si $y_1>x_1^2/2$ et **aucune** si $y_1\le x_1^2/2$.

> [!PIEGE]
> La parabole de sommet $O$ sépare les régions, mais son sommet a une ordonnée nulle. L'égalité se range avec les points qui ne sont traversés par aucune solution admissible.

### Q2

> [!INDICATION]
> Partir de l'équation caractéristique. Choisir une base de solutions qui sépare la valeur de la fonction et celle de sa dérivée en 0.

#### Solution

**a.** Pour $k=1$, l'équation s'écrit $f''=f$. Une base de solutions est formée par $\cosh x$ et $\sinh x$. Les conditions initiales donnent

$$
\boxed{f(x)=m\cosh x}
$$

pour $m>0$. La fonction reste positive sur son intervalle maximal $\mathbb R$. Les courbes de $\Gamma_1$ sont les **dilatées verticales de la chaînette** $y=\cosh x$, avec un minimum en $(0,m)$.

**b.** Comme $\cosh x_1>0$, pour tout $(x_1,y_1)\in P$ il passe **exactement une courbe**, obtenue avec $m=y_1/\cosh x_1$.

> [!METHODE]
> Lorsque les racines de l'équation caractéristique sont $\pm1$, les solutions de base $\cosh$ et $\sinh$ ont chacune une seule donnée initiale non nulle à l'origine. Les coefficients se lisent directement.

### Q3

> [!INDICATION]
> On peut s'appuyer sur la construction de la question 4 a) pour l'existence et l'unicité. Pour changer la hauteur initiale, dilater les deux coordonnées et vérifier l'effet sur la dérivée seconde.

> [!INDICATION]
> Lire le sens de variation de $f'$ sur le signe de $f''$. Comparer ensuite la dérivée à sa valeur en zéro.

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

> [!METHODE]
> Pour établir la parité sur tout l'intervalle maximal, comparer la solution et son reflet avec leurs domaines respectifs. Le reflet est maximal, car tout prolongement du reflet se réfléchirait en un prolongement de la solution originale.

### Q4

> [!INDICATION]
> Multiplier l'équation par $f'$ pour faire apparaître deux dérivées. Fixer la constante grâce aux données en 0, puis intégrer la relation obtenue sur la branche croissante.

> [!INDICATION]
> Pour étudier la limite de $F$, séparer une portion d'intégrale sur un intervalle fixe et une portion où l'intégrande est uniformément petit. Pour les variations, examiner le signe du numérateur de la dérivée en exploitant l'annulation de deux termes quand on le dérive.

> [!INDICATION]
> Pour un point donné, fixer $x_1/y_1$ et compter les antécédents par $F$. Pour la tangence, comparer la pente du rayon issu de $O$ à celle du graphe.

#### Solution

**Rappel de cours.** Considérons une équation de la forme $f''=g(f)$. Si $V$ est une primitive de $g$, alors $\frac12(f')^2-V(f)$ est constante le long d'une solution. Le signe de $f'$ doit ensuite être établi pour choisir la racine carrée dans l'expression de $f'$.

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

La nouvelle variable parcourt maintenant tout $\mathbb R$ dans les deux sens. Cette inversion construit la solution directement au voisinage de $x=0$. L'intégrale de la question suivante, dont l'intégrande diverge en 1, sert à exprimer la géométrie des courbes.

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

À gauche, $f(x)/x\to-\infty$. Dans les deux cas, le quotient $x/f(x)$ tend vers zéro alors que $|x|$ tend vers l'infini, ce qui caractérise ici des branches infinies de direction verticale.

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

Le signe de $F'$ est celui de $H$. Il est positif avant $Y_0$ et négatif après, donc $F(Y_0)$ est bien le maximum recherché pour le dénombrement.

**e.** Fixons un point $(x_1,y_1)\in Q$. Chaque antécédent du rapport $r=x_1/y_1$ par $F$ définit une unique courbe, de hauteur initiale $m=y_1/Y$. La fonction $F$ croît de 0 à $F(Y_0)$, puis décroît strictement vers 0. Le nombre de courbes s'en déduit.

- **Une courbe** si $r=0$ ou si $r=F(Y_0)$.
- **Deux courbes** si $0<r<F(Y_0)$.
- **Aucune courbe** si $r>F(Y_0)$.

Au point où $y=mY_0$, la tangente a pour pente $f'(x)=y/x$, donc elle passe par $O$. Sa pente ne dépend pas de $m$. La demi-droite $D$ dans $Q$ est ainsi d'équation

$$
\boxed{y=\sqrt{2\ln Y_0}\,x}
$$

Pour $x_1>0$, ces trois effectifs se lisent aussi de bas en haut à abscisse fixée. Sous $D$ il n'y a aucune courbe, sur $D$ il passe une seule courbe et au-dessus il en passe deux. Sur l'axe vertical, seule la condition initiale $m=y_1$ convient. La limite nulle de $F$ pour $Y\to+\infty$ ne donne aucun autre antécédent de 0.

> [!METHODE]
> Le rapport $x/y$ reste constant sous les homothéties de centre $O$. En l'exprimant avec $Y=y/m$, on ramène la recherche d'une courbe passant par un point à une équation scalaire indépendante de la taille de la courbe.

### Q5

> [!INDICATION]
> Dériver $\varphi$ pour localiser son minimum. Ensuite, dans l'intégrale jusqu'au point de minimum, calculer $\mathrm dt$ avec le changement de variable indiqué et comparer l'intégrande à sa valeur en bout d'intervalle.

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

En effet, pour $u>0$, $\sqrt{2\ln t}=u$ et $\mathrm dt=u e^{u^2/2}\,\mathrm du$. Le facteur $u$ se simplifie et l'intégrande obtenue se prolonge continûment en 0.

Pour $0\le u<1$, $e^{u^2/2}<\sqrt e$. Ainsi $G(Y_1)<\sqrt e$. Comme $H=\varphi-G$, il en résulte $H(Y_1)>0$.

La stricte décroissance de $H$ donne $Y_0>Y_1$. Par conséquent **la pente de $D$, $\sqrt{2\ln Y_0}$, est strictement supérieure à 1**.

## Partie II

Dans les parties II et III, on suppose $k>-1$ et on pose $\alpha=(k+1)/2$.

On garde la condition initiale $f'(0)=0$ et on fait varier $m=f(0)>0$. L'intégration de l'équation fournit la pente en fonction de l'ordonnée, puis l'abscisse à laquelle l'ordonnée est atteinte.

**Rappel de cours.** Une fonction de dérivée seconde strictement positive est strictement convexe et sa dérivée est strictement croissante. Pour trouver une quantité constante le long d'une solution, reconnaître dans $f''f'$ la dérivée de $\tfrac12(f')^2$. Si une branche est décrite par une fonction strictement croissante, le théorème de la bijection permet de la construire en inversant la relation entre abscisse et ordonnée.

### Q6

> [!INDICATION]
> **a.** Multiplier l'équation par la dérivée et intégrer avec les conditions en zéro. La pente donne ensuite une relation entre l'abscisse et l'ordonnée, à inverser.
>
> **b.** Réfléchir le graphe par rapport à l'axe des ordonnées et vérifier les deux conditions initiales de la fonction obtenue.
>
> **c.** Partir du signe du second membre pour déterminer celui de la dérivée de chaque côté de zéro.

> [!INDICATION]
> Pour établir l'existence à partir de l'intégrale, prendre sa réciproque sur la branche de droite puis examiner les dérivées au raccordement en zéro.

#### Solution

**a.** Soit $m>0$. Sur toute solution positive, $f''=f^k>0$. La dérivée est strictement croissante et, comme $f'(0)=0$, elle est strictement positive pour $x>0$. La dérivée de $(f')^2$ vaut $2f'f''$.

Comme $k=2\alpha-1$, ce produit est aussi la dérivée de $f^{2\alpha}/\alpha$. En évaluant la constante au point initial, on obtient

$$
f'(x)^2=\frac{f(x)^{2\alpha}-m^{2\alpha}}{\alpha}.
$$

On prend la racine positive à droite de zéro. Cela impose la relation

$$
x=A_m(f(x))
$$

où

$$
A_m(u)=\sqrt{\alpha}\int_m^u\frac{\mathrm dt}{\sqrt{t^{2\alpha}-m^{2\alpha}}}.
$$

Pour justifier la séparation des variables, on peut d'abord intégrer entre deux abscisses strictement positives, puis faire tendre la première vers 0. En effet, au voisinage de $m$,

$$
t^{2\alpha}-m^{2\alpha}\sim 2\alpha m^{2\alpha-1}(t-m).
$$

L'intégrande se comporte donc comme une constante fois $(t-m)^{-1/2}$, qui est intégrable en $m$. Ainsi $A_m$ est continue sur $[m,+\infty[$ et strictement croissante. Elle part de zéro et a pour limite $B_m\in]0,+\infty]$.

Elle admet donc une réciproque $h_m$ sur $[0,B_m[$.

Pour $x>0$, la formule de dérivation d'une réciproque donne

$$
h_m'(x)=\sqrt{\frac{h_m(x)^{2\alpha}-m^{2\alpha}}{\alpha}}.
$$

En dérivant l'identité portant sur le carré, puis en simplifiant par la dérivée strictement positive, on trouve

$$
h_m''(x)=h_m(x)^{2\alpha-1}.
$$

Au voisinage de 0 à droite, $h_m(x)\to m$, $h_m'(x)\to 0$ et $h_m''(x)\to m^{2\alpha-1}$. Par le théorème des accroissements finis, la dérivée à droite de $h_m$ en zéro vaut zéro et celle de $h_m'$ vaut $m^{2\alpha-1}$.

Le prolongement pair est donc de classe $\mathcal C^2$ en zéro, satisfait les conditions initiales et résout aussi l'équation au raccord. Il est maximal sur $]-B_m,B_m[$ puisque sa valeur tend vers l'infini à toute extrémité finie.

Réciproquement, l'identité $x=A_m(f(x))$ impose $f=h_m$ du côté positif. Elle s'applique aussi à la solution réfléchie $x\mapsto f(-x)$, ce qui impose le côté négatif. **Il existe exactement une solution maximale $f_m$ pour chaque $m>0$.**

**b.** Le passage à $g(x)=f_m(-x)$ est compatible avec l'équation car la dérivée seconde satisfait

$$
g''(x)=f_m''(-x).
$$

Ainsi $g''=g^k$ sur $J=-I$. Toute extension de $g$ se réfléchirait en une extension de $f_m$, donc $g$ est maximale. La fonction réfléchie a les mêmes données initiales.

Par unicité, **$g=f_m$ et $I=-I$**. En particulier, $f_m$ est paire.

**c.** Le signe strict de $f_m''$ rend $f_m$ **strictement convexe**. Comme $f_m'$ croît strictement et s'annule en zéro, elle est négative pour $x<0$ et positive pour $x>0$. La fonction **décroît strictement sur la demi-branche gauche et croît strictement sur la demi-branche droite**. Son minimum est $m$.

> [!PIEGE]
> La première intégrale donne le carré de la pente. Le signe de la racine se décide par la convexité et dépend de la demi-branche.

### Q7

> [!INDICATION]
> **a.** Reprendre l'intégrale inverse et rendre l'ordonnée d'intégration sans dimension en la divisant par $m$. À l'infini, comparer l'intégrande à une puissance.
>
> **b.** Lire la limite de la pente sur la première intégrale. Pour la corde issue de l'origine, utiliser la croissance de la pente sur une fraction de l'intervalle.

#### Solution

**a.** Pour $x>0$, la pente est positive. La relation de Q6 a) donne, avec $y=f_m(x)$,

$$
\boxed{y'=\frac{\sqrt{y^{2\alpha}-m^{2\alpha}}}{\sqrt{\alpha}}}.
$$

On dispose aussi de la relation inverse

$$
\boxed{x=\sqrt{\alpha}\int_m^y\frac{\mathrm dt}{\sqrt{t^{2\alpha}-m^{2\alpha}}}}.
$$

Les deux formules valent encore en $x=0$. Avec $t=ms$, l'intervalle maximal $]-B_m,B_m[$ a pour demi-longueur

$$
B_m=m^{1-\alpha}\sqrt{\alpha}\int_1^{+\infty}\frac{\mathrm ds}{\sqrt{s^{2\alpha}-1}}.
$$

Le facteur $m^{1-\alpha}$ provient de $\mathrm dt=m\,\mathrm ds$ et de la mise en facteur de $m^\alpha$ au dénominateur. La singularité en 1 est intégrable, car $s^{2\alpha}-1\sim2\alpha(s-1)$. Pour tester l'autre extrémité, on utilise l'équivalent suivant quand $s\to+\infty$.

$$
\frac1{\sqrt{s^{2\alpha}-1}}\sim s^{-\alpha}.
$$

L'intégrale de Riemann correspondante converge **exactement si $\alpha>1$**. Dans ce cas, la construction par réciproque fait correspondre les grandes ordonnées à des abscisses tendant vers $B_m$. Par parité, les ordonnées tendent aussi vers l'infini à gauche, en $-B_m$.

**Les asymptotes verticales sont les droites $x=B_m$ et $x=-B_m$.** Pour $0<\alpha\leq1$, l'intervalle de définition est $\mathbb R$.

**b.** Supposons $B_m=+\infty$. La réciproque d'une fonction croissante de limite infinie tend elle aussi vers l'infini en $+\infty$. Comme $\alpha>0$, la formule de Q7 a) entraîne

$$
\lim_{x\to+\infty} f_m'(x)=+\infty.
$$

Pour faire passer cette information de la tangente à la corde, on applique le théorème des accroissements finis sur $[x/2,x]$. La pente moyenne y est au moins la pente au bord gauche. Comme $f_m(x/2)>0$,

$$
\frac{f_m(x)}{x}\geq\frac{f_m(x)-f_m(x/2)}{x}
$$

et

$$
\frac{f_m(x)-f_m(x/2)}{x}\geq\frac12 f_m'(x/2).
$$

Il en résulte

$$
\boxed{\lim_{x\to+\infty}\frac{f_m(x)}{x}=+\infty}.
$$

Les quotients $x/f_m(x)$ tendent vers zéro à droite et à gauche. Avec $|x|\to+\infty$ de chaque côté, le graphe présente **deux branches paraboliques de direction verticale**.

> [!METHODE]
> Lire séparément le domaine et la direction de la branche. Une abscisse qui tend vers une valeur finie donne une asymptote verticale si l'ordonnée diverge. Ici il faut aussi étudier le cas où l'abscisse diverge.

## Partie III

Pour compter les courbes passant par un point de $Q$, on fixe ses coordonnées et on transforme la recherche du paramètre initial $m$ en une recherche d'antécédents par une fonction d'une seule variable.

**Rappel de cours.** Une fonction continue strictement croissante prend une seule fois chaque valeur comprise dans son image. Sur un intervalle semi-ouvert, la limite à l'extrémité ouverte est à distinguer des valeurs prises à distance finie.

### Q8

> [!INDICATION]
> Diviser la variable d'intégration par $m$. Après ce changement de variable, éliminer la puissance de $m$ en combinant l'abscisse et l'ordonnée.

#### Solution

Dans l'intégrale de Q7 a), on pose $t=ms$ et $Y=y/m$. On a

$$
x=m^{1-\alpha}\sqrt{\alpha}\int_1^Y\frac{\mathrm ds}{\sqrt{s^{2\alpha}-1}}.
$$

Comme le produit $y^{\alpha-1}m^{1-\alpha}$ est $Y^{\alpha-1}$, la multiplication par $y^{\alpha-1}$ donne

$$
\boxed{xy^{\alpha-1}=F(Y)}
$$

où

$$
F(Y)=\sqrt{\alpha}\,Y^{\alpha-1}\int_1^Y\frac{\mathrm dt}{\sqrt{t^{2\alpha}-1}}.
$$

Le calcul inclut le point de départ $Y=1$, pour lequel $x=0$. La singularité intégrable à la borne basse garantit la continuité de $F$ en 1.

Pour un point fixé $(x_1,y_1)$, posons $r=x_1y_1^{\alpha-1}$. Les courbes qui passent par ce point donnent chacune un $Y=y_1/m$ dans $[1,+\infty[$ vérifiant $F(Y)=r$.

Inversement, pour tout antécédent $Y$, la valeur $m=y_1/Y$ est positive et vérifie $m\leq y_1$. La question 7 a) indique que le point d'ordonnée $y_1$ est atteint sur la demi-branche de droite et que son abscisse est $x_1$. **Le comptage des courbes est ainsi exactement celui des antécédents de $r$.**

### Q9

> [!INDICATION]
> **a.** Écarter une première rencontre en intégrant deux fois la comparaison des dérivées secondes.
>
> **b.** Comparer les abscisses auxquelles deux demi-branches atteignent une même ordonnée. Tenir compte des bords éventuels des domaines.
>
> **c.** Séparer la situation où $Y^{\alpha-1}$ diverge et celle où ce facteur est constant.

#### Solution

**a.** Soient $m_1<m_2$ et les solutions correspondantes $f_1,f_2$. Les solutions sont ordonnées près de zéro par continuité. S'il existe une abscisse commune où $f_1\geq f_2$, soit $\xi$ la borne inférieure de ces abscisses. Elle est positive et reste dans le domaine commun puisqu'elle est inférieure ou égale à l'une des abscisses considérées.

La continuité donne $f_1(\xi)=f_2(\xi)$ et $f_1\leq f_2$ sur $[0,\xi]$.

Pour $k\geq0$, la fonction $u\mapsto u^k$ est croissante au sens large sur $]0,+\infty[$. Sur $[0,\xi]$,

$$
f_1''(x)\leq f_2''(x).
$$

Les deux pentes initiales sont nulles. Une première intégration donne

$$
f_1'(x)\leq f_2'(x).
$$

Une seconde donne

$$
f_2(x)-f_1(x)\geq m_2-m_1.
$$

L'écart reste strictement positif en $\xi$, ce qui est contradictoire. **Les graphes restent strictement ordonnés sur leur domaine commun à droite.**

**b.** Fixons une ordonnée $y>0$ et deux valeurs $0<m_1<m_2\leq y$. Notons $x_i$ l'abscisse où $f_i$ atteint $y$ à droite.

Chaque $x_i$ existe par Q7 a), y compris $x_2=0$ si $m_2=y$.

Si $x_1$ est dans le domaine de la seconde solution, la comparaison donne $f_2(x_1)>y$. Sa stricte croissance donne $x_2<x_1$. Si $x_1$ est à la droite du domaine de $f_2$ ou à son extrémité, alors $x_2<B_{m_2}\leq x_1$. Dans les deux cas,

$$
F(y/m_2)<F(y/m_1).
$$

Pour une ordonnée fixée, la transformation $m\mapsto y/m$ renverse l'ordre et parcourt tout $[1,+\infty[$. **La fonction $F$ est strictement croissante sur $[1,+\infty[$.**

**c.** Pour $\alpha>1$, l'intégrale de 1 à $Y$ est minorée, dès $Y\geq2$, par l'intégrale strictement positive de 1 à 2. Le facteur $Y^{\alpha-1}$ suffit à entraîner la divergence de $F(Y)$ vers l'infini. Pour $\alpha=1$, le facteur vaut 1, mais

$$
\frac1{\sqrt{t^2-1}}>\frac1t.
$$

L'intégrale diverge alors par comparaison avec le logarithme. Comme $F(1)=0$ et que $F$ est continue strictement croissante,

$$
\boxed{F([1,+\infty[)=[0,+\infty[}.
$$

Chaque point de $Q$ fournit un niveau $r\geq0$ et l'atteint pour un unique $Y$. **Il passe une et une seule courbe par tout point de $Q$.**

> [!METHODE]
> La comparaison des graphes se traduit en une comparaison des abscisses à ordonnée fixée. Cette comparaison permet de prouver la monotonie de $F$ sans dériver son expression intégrale.

### Q10

> [!INDICATION]
> **a.** Appliquer le théorème des accroissements finis à une puissance sur un intervalle de longueur un.
>
> **b.** Isoler le terme principal $t^{-\alpha}$. Pour contrôler le reste, séparer un intervalle borné et une queue où la comparaison donnée en a. est uniforme.
>
> **c.** Une fois l'image déterminée, ramener la frontière à un graphe $y=y(x)$ pour lire le nombre de courbes de part et d'autre.

#### Solution

**a.** Dans cette question, $0<\alpha<1$. Pour $s>1$, la fonction $v\mapsto v^{-1/2}$ est dérivable sur $[s-1,s]$. Le théorème des accroissements finis donne $c\in]s-1,s[$ tel que

$$
\frac1{\sqrt{s-1}}-\frac1{\sqrt s}=\frac1{2c^{3/2}}.
$$

Le membre de droite est positif. La décroissance de $v\mapsto v^{-3/2}$ donne finalement

$$
\boxed{\frac1{\sqrt{s-1}}-\frac1{\sqrt s}\leq \frac1{2(s-1)^{3/2}}}.
$$

**b.** Notons $R_\alpha(t)=(t^{2\alpha}-1)^{-1/2}-t^{-\alpha}$. La question 10 a) avec $s=t^{2\alpha}$ montre que

$$
t^\alpha R_\alpha(t)\leq\frac{t^\alpha}{2(t^{2\alpha}-1)^{3/2}}.
$$

L'expression majorée est positive et le majorant est équivalent à $\tfrac12 t^{-2\alpha}$ en $+\infty$, donc $t^\alpha R_\alpha(t)\to0$. Ce résultat concerne l'extrémité infinie. À l'autre borne, $R_\alpha$ est intégrable par la comparaison de Q7 a) avec $(t-1)^{-1/2}$.

Fixons $\varepsilon>0$. On peut choisir $A>1$ tel que $0\leq R_\alpha(t)\leq\varepsilon t^{-\alpha}$ pour $t\geq A$. Le terme $Y^{\alpha-1}\int_1^A R_\alpha(t)\,\mathrm dt$ tend vers zéro puisque l'intégrale est constante et $\alpha<1$. Pour le second terme,

$$
Y^{\alpha-1}\int_A^Y R_\alpha(t)\,\mathrm dt\leq\varepsilon Y^{\alpha-1}\int_A^Y t^{-\alpha}\,\mathrm dt.
$$

En intégrant la puissance, on obtient un majorant $\varepsilon/(1-\alpha)$. Comme $\varepsilon$ est arbitraire, la contribution du reste tend vers zéro. Il suffit donc de calculer

$$
Y^{\alpha-1}\int_1^Y t^{-\alpha}\,\mathrm dt=\frac{1-Y^{\alpha-1}}{1-\alpha}.
$$

En tenant compte du facteur $\sqrt{\alpha}$ dans $F$, on obtient la limite $L_\alpha$ suivante.

$$
\boxed{\lim_{Y\to+\infty}F(Y)=\frac{\sqrt{\alpha}}{1-\alpha}}.
$$

**c.** Lorsque $\frac12\leq\alpha<1$, la stricte croissance et la continuité donnent l'image $[0,L_\alpha[$. Le niveau $L_\alpha$ est exclu car, si la fonction l'atteignait, elle le dépasserait ensuite. Le point $(x_1,y_1)$ définit le niveau $r=x_1y_1^{\alpha-1}$.

Ce niveau est atteint une fois si $r<L_\alpha$, et zéro fois si $r\geq L_\alpha$.

Pour $x>0$, la frontière entre ces deux régions a pour équation

$$
y=\left(\frac{x}{L_\alpha}\right)^{1/(1-\alpha)}.
$$

Pour une abscisse fixée, augmenter $y$ diminue le niveau, puisque $\alpha-1<0$. **Il passe une courbe au-dessus de la frontière et zéro sur celle-ci ou en dessous.** Sur l'axe $x=0$, où le niveau vaut zéro, l'unique courbe est celle de paramètre $m=y_1$. Pour tracer la frontière, l'exposant $1/(1-\alpha)>1$ donne un graphe croissant et convexe dont le prolongement a une tangente horizontale à l'origine, laquelle est hors de $Q$.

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

> [!PIEGE]
> Le reste $R_\alpha$ est négligeable devant $t^{-\alpha}$ à l'infini. Pour certaines valeurs de $\alpha$, son intégrale diverge tout de même. C'est sa contribution multipliée par $Y^{\alpha-1}$ qui tend vers zéro ici.

### Q11

> [!INDICATION]
> Dans la dérivée de $F$, isole le facteur puissance de $Y$. Dérive ensuite l'expression qui reste en utilisant le théorème fondamental de l'analyse.

> [!INDICATION]
> Écris la différence de Q11 b) comme l'intégrale d'une dérivée sur un intervalle de longueur 1. Rapproche l'estimation obtenue de celle de Q10 a) pour minorer l'opposé de la dérivée trouvée en Q11 a).

> [!INDICATION]
> Trace le graphe de $F$ et coupe-le par une horizontale de hauteur $x_1y_1^{\alpha-1}$. Pour la tangence, examine le point où cette horizontale touche le graphe de $F$.

#### Solution

**a.** Dans toute la question, $0<\alpha<1/2$. Pour $Y>1$, posons

$$
p(Y)=\frac{1}{\sqrt{Y^{2\alpha}-1}}
$$

et

$$
A(Y)=\int_1^Y p(t)\,dt.
$$

Comme $p$ est continue au voisinage de chaque $Y>1$ et intégrable en 1, on a $A'(Y)=p(Y)$. La dérivée du produit $F(Y)=\sqrt{\alpha}\,Y^{\alpha-1}A(Y)$ se met sous la forme

$$
F'(Y)=\sqrt{\alpha}\,Y^{\alpha-2}H(Y)
$$

avec

$$
H(Y)=Yp(Y)-(1-\alpha)A(Y).
$$

Le facteur extrait est strictement positif. En dérivant $H$, le terme issu de $A$ se combine avec le premier terme de la dérivée du produit $Yp(Y)$. On obtient

$$
H'(Y)=\alpha p(Y)+Yp'(Y).
$$

Or

$$
Yp'(Y)=-\frac{\alpha Y^{2\alpha}}{(Y^{2\alpha}-1)^{3/2}}.
$$

La mise au même dénominateur simplifie le numérateur et livre

$$
\boxed{H'(Y)=-\frac{\alpha}{(Y^{2\alpha}-1)^{3/2}}}.
$$

En particulier, $H$ est strictement décroissante sur $]1,+\infty[$. Comme $p(Y)$ diverge en 1 à droite et que $A(Y)$ tend vers zéro, $H(Y)$ tend vers l'infini en 1 à droite. **La dérivée $F'$ s'annule au plus une fois et elle est positive près de 1.**

**b.** Pour $s>1$, la dérivée de $u\mapsto u^{-1/2}$ donne

$$
\Delta(s)=\frac1{\sqrt{s-1}}-\frac1{\sqrt{s}}.
$$

Cette différence s'écrit

$$
\Delta(s)=\frac12\int_{s-1}^s u^{-3/2}\,du.
$$

L'intégrande décroît, donc sa valeur au bord droit minore chacune de ses valeurs. La longueur de l'intervalle d'intégration est 1, d'où

$$
\boxed{\Delta(s)\ge\frac{1}{2s^{3/2}}}.
$$

Pour relier cette estimation à $H$, reprenons Q10 a). Avec $s=Y^{2\alpha}$, cette question donne

$$
2\Delta(Y^{2\alpha})\le (Y^{2\alpha}-1)^{-3/2}.
$$

En combinant cette majoration avec la formule de $H'$ et la minoration précédente, on obtient

$$
-H'(Y)\ge 2\alpha\Delta(Y^{2\alpha})
$$

puis

$$
-H'(Y)\ge \alpha Y^{-3\alpha}.
$$

Pour $Y>2$, on en déduit par intégration

$$
H(Y)\le H(2)-\alpha\int_2^Y t^{-3\alpha}\,dt.
$$

**Rappel de cours.** L'intégrale $\int_2^{+\infty}t^{-p}\,dt$ diverge lorsque $p\le 1$. Pour $p=1$, une primitive est $\ln t$, donc la divergence a lieu au seuil lui-même. On applique le critère avec $p=3\alpha$.

Pour $\alpha\le 1/3$, $H(Y)$ tend ainsi vers $-\infty$ et

$$
\boxed{\lim_{Y\to+\infty}Y^{2-\alpha}F'(Y)=-\infty}.
$$

**c.** Pour $0<\alpha\le 1/3$, les limites aux deux extrémités de l'intervalle sont de signes opposés. Comme $H$ est continue et strictement décroissante, elle s'annule en un unique $Y_0>1$. Le signe de $F'$ est celui de $H$.

Ainsi $F$ croît strictement sur $[1,Y_0]$ puis décroît strictement.

Pour calculer le maximum $M=F(Y_0)$, on élimine l'intégrale à l'aide de la condition d'annulation de la dérivée, qui est

$$
(1-\alpha)A(Y_0)=Y_0 p(Y_0).
$$

Cette identité reportée dans $F(Y_0)$ donne

$$
\boxed{M=\frac{\sqrt{\alpha}\,Y_0^\alpha}{(1-\alpha)\sqrt{Y_0^{2\alpha}-1}}}.
$$

**d.** Fixons $(x_1,y_1)\in Q$ et posons $r=x_1y_1^{\alpha-1}$. À chaque solution $Y\ge 1$ de $F(Y)=r$ correspond une unique valeur initiale $m=y_1/Y$. Réciproquement, toute courbe passant par $(x_1,y_1)$ fournit ainsi une racine. Cette correspondance repose sur Q7 a) et Q8.

La branche croissante de $F$ prend toutes les valeurs de 0 à $M$, extrémités comprises. D'après Q10 b), la limite de la branche décroissante est $L_\alpha=\sqrt{\alpha}/(1-\alpha)$. Puisque la décroissance est stricte, les valeurs de $F$ sur $]Y_0,+\infty[$ constituent exactement l'intervalle $]L_\alpha,M[$. Cela donne le dénombrement complet.

- Si $0\le r\le L_\alpha$, **une courbe** correspond à l'antécédent sur la branche croissante.
- Si $L_\alpha<r<M$, **deux courbes** correspondent aux deux antécédents, un sur chaque branche.
- Si $r=M$, **une courbe** correspond à l'unique antécédent $Y_0$.
- Si $r>M$, il n'y a **aucune courbe**.

Les frontières sont les courbes $C_{L_\alpha}$ et $C_M$, où $C_c$ est définie par

$$
x=c\,y^{1-\alpha}.
$$

À ordonnée fixée, $r$ croît avec l'abscisse. On trouve donc de gauche à droite la région à une courbe, la bande à deux courbes, puis la région à zéro courbe. Par chaque point d'une frontière passe une unique courbe intégrale. Les graphes $y=(x/c)^{1/(1-\alpha)}$ sont croissants et strictement convexes car l'exposant est supérieur à 1. Ils se prolongent à l'origine avec une tangente horizontale.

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

Soit $(x,y)$ un point de $C_M$. La courbe intégrale qui le traverse a pour valeur initiale $m=y/Y_0$. D'après Q7 a), sa pente vaut

$$
f_m'(x)=\frac{y^\alpha}{\sqrt{\alpha}}\sqrt{1-Y_0^{-2\alpha}}.
$$

L'équation de $C_M$ donne sa pente en ce point

$$
\frac{dy}{dx}=\frac{y^\alpha}{(1-\alpha)M}.
$$

En substituant l'expression de $M$, on retrouve la pente de la courbe intégrale. **La courbe $C_M$ est donc tangente en chacun de ses points à la courbe intégrale qui y passe.**

> [!METHODE]
> Pour établir la tangence, on peut aussi fixer la valeur initiale $m$ et dériver l'expression de l'abscisse $x=y^{1-\alpha}F(y/m)$ par rapport à $y$. Au point où $y/m=Y_0$, le terme contenant $F'(Y_0)$ s'annule. La dérivée restante coïncide avec celle de $x=M y^{1-\alpha}$.

> [!PIEGE]
> Le niveau $L_\alpha$ est une limite de la branche décroissante. Il est atteint sur la branche croissante. Au niveau $M$, les deux branches se rejoignent au même $Y_0$, qui donne une seule courbe intégrale.

### Q12

> [!INDICATION]
> Réutilise l'encadrement de la différence de deux inverses de racines. Pour la décroissance de $\psi$, compare les intégrandes à deux valeurs fixées de $\alpha$.

> [!INDICATION]
> Décompose $A(Y)$ en une primitive explicite de $t^{-\alpha}$ et l'intégrale du reste. Fais apparaître $\psi(\alpha)$ et une queue d'intégrale avant de revenir à $H(Y)$.

#### Solution

**a.** Pour $t>1$ et $1/3<\alpha\le 1/2$, écrivons l'intégrande sous la forme

$$
d_\alpha(t)=\Delta(t^{2\alpha}).
$$

L'équivalent $t^{2\alpha}-1\sim 2\alpha(t-1)$ au voisinage de 1 à droite donne

$$
d_\alpha(t)\sim \frac1{\sqrt{2\alpha(t-1)}}.
$$

Cette singularité est intégrable en 1, puisque l'exposant $1/2$ est strictement inférieur à 1. À l'infini, comme $t^{2\alpha}-1\sim t^{2\alpha}$, la majoration de Q10 a) donne

$$
d_\alpha(t)=O(t^{-3\alpha}).
$$

L'intégrale est donc également convergente à l'infini puisque $3\alpha>1$. La fonction

$$
\psi(\alpha)=\int_1^{+\infty}d_\alpha(t)\,dt+\frac1{\alpha-1}
$$

est bien définie jusqu'en $1/2$. Pour $s>1$, l'écriture de $\Delta(s)$ en Q11 b) intègre une fonction strictement décroissante sur $[s-1,s]$. Quand $s$ augmente, l'intervalle se décale vers la droite et l'intégrale diminue strictement.

Pour $t>1$ fixé, $t^{2\alpha}$ augmente strictement avec $\alpha$. Il en résulte la décroissance stricte de $d_\alpha(t)$ par rapport au paramètre.

Pour deux paramètres $\alpha_1<\alpha_2$, l'intégrale de la différence $d_{\alpha_1}-d_{\alpha_2}$ est strictement positive, puisque cet intégrande est positif partout et continu sur $[2,3]$. Les intégrales décroissent donc strictement. Le terme $1/(\alpha-1)$ a une dérivée strictement négative, si bien que $\psi$ décroît strictement sur $]1/3,1/2]$.

Pour $\alpha=1/2$, les deux termes de $d_\alpha$ admettent des primitives explicites. On intègre les deux termes jusqu'à la même borne finie $R$, ce qui donne

$$
\int_1^R d_{1/2}(t)\,dt=2\bigl(\sqrt{R-1}-\sqrt R+1\bigr).
$$

Par multiplication par l'expression conjuguée, $\sqrt{R-1}-\sqrt R$ tend vers zéro. L'intégrale vaut donc 2, qui se compense avec $1/(1/2-1)$. Ainsi,

$$
\boxed{\psi(1/2)=0}.
$$

Par stricte décroissance de $\psi$, **on a $\psi(\alpha)>0$ sur $]1/3,1/2[$.**

**b.** Reprenons $H(Y)=Yp(Y)-(1-\alpha)A(Y)$. Comme $p(Y)=Y^{-\alpha}+d_\alpha(Y)$, le terme principal de $Yp(Y)$ est $Y^{1-\alpha}$. Pour voir sa compensation dans $H$, écrivons d'abord

$$
A(Y)=\frac{Y^{1-\alpha}-1}{1-\alpha}+\int_1^Y d_\alpha(t)\,dt.
$$

Le terme constant $-1/(1-\alpha)$ s'incorpore dans $\psi(\alpha)$ si l'on ajoute et retranche la queue d'intégrale. On obtient

$$
A(Y)=\frac{Y^{1-\alpha}}{1-\alpha}+\psi(\alpha)-\int_Y^{+\infty}d_\alpha(t)\,dt.
$$

Les deux termes contenant $Y^{1-\alpha}$ se compensent exactement dans $H$. On trouve

$$
H(Y)=Yd_\alpha(Y)-(1-\alpha)\psi(\alpha)+(1-\alpha)\int_Y^{+\infty}d_\alpha(t)\,dt.
$$

La queue d'intégrale tend vers zéro. La majoration à l'infini de Q12 a) donne $Yd_\alpha(Y)=O(Y^{1-3\alpha})$, qui tend aussi vers zéro puisque $\alpha>1/3$. Il vient

$$
\boxed{\lim_{Y\to+\infty}H(Y)=-(1-\alpha)\psi(\alpha)}.
$$

Cette limite est strictement négative. L'argument de Q11 a) donne la stricte décroissance de $H$ et sa limite $+\infty$ en 1 à droite. **Il existe donc exactement un zéro de $H$ et de $F'$ sur $]1,+\infty[$.**

**c.** **Les résultats de Q11 d) s'étendent à tout $\alpha$ de $]1/3,1/2[$.** Les propriétés nécessaires sont la croissance stricte de $F$ avant son maximum $M$ et la décroissance stricte après, avec la même limite $L_\alpha$ donnée par Q10 b). Q12 b) fournit précisément ces variations via le signe de $H$.

Le décompte de Q11 d) donne les mêmes quatre cas, aux nouveaux seuils $L_\alpha$ et $M$. Les frontières $C_{L_\alpha}$ et $C_M$ gardent la même disposition. L'identité $H(Y_0)=0$ redonne la formule du maximum et justifie de la même façon la tangence en tout point de $C_M$.

> [!METHODE]
> Quand deux termes principaux s'annulent, un équivalent du terme dominant ne permet plus de conclure. Ici, soustraire $t^{-\alpha}$ avant d'intégrer isole le terme constant dont le signe commande la limite de $H$.

> [!PIEGE]
> Pour calculer l'intégrale en $\alpha=1/2$, garde la même borne $R$ dans les deux primitives. Les intégrales séparées jusqu'à $+\infty$ divergent.

## Bilan

- **Passer de l'équation à la trajectoire.** Pour une équation autonome du second ordre, multiplier par la vitesse fait apparaître la dérivée de son carré. Sur la branche croissante, on choisit la racine positive et on intègre l'inverse de la vitesse. La convergence au voisinage de la valeur initiale permet le raccord en 0. La convergence à l'infini décide si la hauteur devient infinie en un temps fini.
- **Distinguer le comportement d'une courbe de celui de la famille.** Pour étudier une branche infinie, fixez $m$ et faites varier $x$. Pour compter les courbes passant par $(x_1,y_1)$, fixez le point et faites varier $m$ entre 0 et $y_1$. Le changement $Y=y_1/m$ devient alors une bijection entre les hauteurs initiales admissibles et les paramètres du décompte.
- **Compter en incluant les bonnes bornes.** Tracez d'abord les variations de la fonction de niveau. Une limite à l'infini peut être exclue de l'image d'une branche. Il faut encore vérifier si elle est atteinte sur l'autre branche et traiter l'axe des ordonnées.
- **Vérifier une enveloppe par les pentes.** Déterminez le membre de la famille qui passe au point de contact, puis comparez sa dérivée et celle de la séparatrice. Ici, l'annulation de $F'$ fournit précisément l'identité nécessaire.
- **À revoir.** Théorème de la bijection, dérivée d'une réciproque, intégrales impropres comparées à des puissances et accroissements finis. En Q11 et Q12, la puissance $t^{-3\alpha}$ de l'intégrande compensé explique pourquoi le seuil $\alpha=1/3$ change la preuve sans changer le décompte.

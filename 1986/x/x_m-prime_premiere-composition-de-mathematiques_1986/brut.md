# X M prime — Première composition de mathématiques 1986 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/9c35a3edc9495a331683f590ebd5d22902debbae#diff-6322b333d9eca0113183841bf7bc8a65458fd62d372c36bfe2b4c630189d7800) |

## Présentation du sujet

Cette épreuve de quatre heures étudie les solutions réelles maximales de l'équation

$$xy''+2y'+\frac{x}{y}=0.$$

La partie I établit les symétries de l'équation. La partie II compare les solutions positives sur $x>0$ et décrit leurs extrémités. La partie III construit, par itérations intégrales, une solution régulière en $0$ de valeur prescrite en $1$. Sa dernière question relie cette construction à l'étude des graphes.

## Partie I

### Q1

#### Solution

Soit $\varphi$ définie sur un intervalle $I\subset\,]0,+\infty[$. Posons $h(x)=\varphi(-x)$ sur $-I$. Pour $x\in-I$, on a

$$xh''(x)+2h'(x)+\frac{x}{h(x)}=-\left((-x)\varphi''(-x)+2\varphi'(-x)+\frac{-x}{\varphi(-x)}\right).$$

Le second membre est nul. La transformation étant involutive, **la réflexion par rapport à l'axe des ordonnées donne toutes les solutions du demi-plan $x<0$ à partir de celles du demi-plan $x>0$**. Elle préserve la maximalité dans ces demi-plans.

### Q2

#### Solution

Soit $I$ l'intervalle de $\varphi$, contenant $1$. Pour $\lambda\ne0$, posons sur $\lambda I$

$$\boxed{\varphi_\lambda(x)=\lambda\varphi(x/\lambda).}$$

On a $\varphi_\lambda'(x)=\varphi'(x/\lambda)$ et $\varphi_\lambda''(x)=\lambda^{-1}\varphi''(x/\lambda)$. L'équation pour $\varphi_\lambda$ en $x$ se ramène à l'équation initiale en $x/\lambda$.

En particulier, $\varphi_\lambda(\lambda)=\lambda\varphi(1)$ et $\varphi'_\lambda(\lambda)=\varphi'(1)$. L'homothétie inverse, de rapport $1/\lambda$, transformerait tout prolongement de $\varphi_\lambda$ en un prolongement de $\varphi$. Ainsi $\varphi_\lambda$ est maximale.

Pour l'unicité, si $y$ et $z$ sont deux solutions ayant ces données, la fonction $v=x(y-z)$ vérifie

$$v''=\frac{v}{yz}.$$

En effet, $(xy)''=-x/y$ et $(xz)''=-x/z$. Le coefficient est continu sur l'intervalle commun, même si celui-ci contient $0$, puisque les deux solutions ne s'annulent pas. Comme $v(\lambda)=v'(\lambda)=0$, l'unicité pour l'équation linéaire impose $v=0$, puis $y=z$ par continuité. Si les deux solutions sont maximales, leur accord sur l'intersection permet de les recoller et leurs domaines coïncident.

### Q3

#### Solution

Le changement de signe de $y$ change le signe de chacun des termes de l'équation. Partant du graphe de $\varphi$ dans le premier quadrant, on obtient donc les graphes suivants.

| Quadrant voulu | Fonction | Intervalle |
| --- | --- | --- |
| $x<0$, $y>0$ | $\varphi(-x)$ | $-I$ |
| $x<0$, $y<0$ | $-\varphi(-x)$ | $-I$ |
| $x>0$, $y<0$ | $-\varphi(x)$ | $I$ |

**Ces transformations sont réversibles** et conservent la maximalité dans les quadrants correspondants.

## Partie II

On note $S$ l'ensemble des solutions maximales dans le quadrant $x>0$, $y>0$.

### Q1

#### Solution

**a.** Pour $\varphi\in S$ sur $I=]a,b[$, posons $P_\varphi(x)=x^2\varphi'(x)$. En multipliant l'équation par $x$, on obtient

$$\boxed{P_\varphi'(x)=-\frac{x^2}{\varphi(x)}.}$$

Cette dérivée est strictement négative.

**b.** Le signe de $\varphi'$ est celui de $P_\varphi$. Si $\varphi'$ s'annule, la stricte décroissance de $P_\varphi$ impose une dérivée positive à gauche et négative à droite de ce point. L'unique point critique éventuel est un maximum strict. **Il n'y a pas de minimum sur $I$.**

**c.** Si $P_\varphi$ garde un signe, $\varphi$ est strictement monotone sur $I$. Si $a'\in I$ est un zéro de $P_\varphi$, **la solution est strictement décroissante sur $[a',b[$**.

### Q2

#### Solution

**a.** Si les deux pentes étaient égales en $x_0$, la fonction $v=x(\varphi_2-\varphi_1)$ aurait des données initiales nulles en $x_0$. Comme elle vérifie $v''=v/(\varphi_1\varphi_2)$, l'unicité linéaire imposerait l'égalité sur le domaine commun. Le recollement et la maximalité dans le quadrant imposeraient alors l'égalité des deux solutions. **Leurs pentes en $x_0$ sont distinctes.**

Pour les prolongements utilisés dans cette partie, l'existence locale au point régulier $x_*\ne0$ s'obtient directement. Avec $w=xy$, l'équation devient $w''=-x^2/w$. Fixons $A=w(x_*)\ne0$ et $B=w'(x_*)$. Sur $[x_*-h,x_*+h]$, on itère

$$\mathcal P(w)(x)=A+B(x-x_*)-\int_{x_*}^x (x-t)\frac{t^2}{w(t)}\,dt.$$

Soit $M$ une borne de $t^2$ pour $|t-x_*|\le1$. Prenons $0<h\le1$ et travaillons dans la boule $\|w-A\|_\infty\le|A|/2$.

L'écart de $\mathcal P(w)$ à la fonction constante $A$ est majoré par $h|B|+Mh^2/|A|$. La différence des réciproques donne

$$\|\mathcal P(w)-\mathcal P(z)\|_\infty\le\frac{2Mh^2}{A^2}\|w-z\|_\infty.$$

On choisit $h$ assez petit pour que l'intervalle évite l'origine, que le premier majorant soit au plus $|A|/2$ et que le facteur du second soit au plus $1/2$. À partir de la fonction constante $A$, les écarts entre itérées successives sont alors majorés par une suite géométrique. Leur série converge uniformément et la limite vérifie $w=\mathcal P(w)$. En dérivant deux fois, on obtient la solution cherchée, puis $y=w/x$. L'unicité permet de réunir les prolongements compatibles en une solution maximale.

En particulier, à un bord fini non nul, des limites finies de $y$ et de $y'$ permettent un prolongement dès que la limite de $y$ est non nulle. L'équation donne alors aussi la limite de $y''$, ce qui assure le recollement de classe $C^2$.

**b.** Posons $\delta=\varphi_2-\varphi_1$ et $D=x^2\delta'$. Supposons $\delta'(x_0)>0$ et faisons l'hypothèse $H_1$. Alors $\delta>0$ juste à droite de $x_0$.

La borne inférieure $x_1$ des nouveaux points d'intersection est strictement à droite de $x_0$. Par continuité, $\delta(x_1)=0$ et $\delta>0$ sur $]x_0,x_1[$. Pour $x\in[x_0,x_1]$,

$$D(x)=x_0^2\bigl(\varphi_2'(x_0)-\varphi_1'(x_0)\bigr)+\int_{x_0}^x t^2\left(\frac{1}{\varphi_1(t)}-\frac{1}{\varphi_2(t)}\right)dt.$$

L'intégrale est positive ou nulle, donc $D(x)\ge D(x_0)>0$. Ainsi $\varphi_2'(x)>\varphi_1'(x)$ sur $[x_0,x_1]$. En intégrant, on obtient $\varphi_2(x)>\varphi_1(x)$ sur $]x_0,x_1]$, ce qui contredit $\delta(x_1)=0$.

**L'hypothèse $H_1$ est impossible.** Les mêmes inégalités strictes valent à droite de $x_0$ sur tout l'intervalle commun.

### Q3

#### Solution

**a.** Sous l'hypothèse $H_2$, la décroissance de $P_\varphi$ donne, pour $x>\gamma$,

$$x^2\varphi'(x)<\gamma^2\varphi'(\gamma).$$

En $x=\gamma$, les deux membres sont égaux.

Posons $C=\max(P_\varphi(\gamma),0)$. En intégrant $\varphi'(x)\le C/x^2$, on obtient sur $[\gamma,+\infty[$

$$\varphi(x)\le\varphi(\gamma)+\frac{C}{\gamma}.$$

**b.** Notons $M=\varphi(\gamma)+C/\gamma$. Puisque $P_\varphi'(x)\le -x^2/M$, on a

$$P_\varphi(x)\le P_\varphi(\gamma)-\frac{x^3-\gamma^3}{3M}.$$

Cette majoration donne $\lim_{x\to+\infty}P_\varphi(x)=-\infty$. Divisée par $x^2$, elle donne aussi **$\lim_{x\to+\infty}\varphi'(x)=-\infty$**.

**c.** Pour $x$ assez grand, $\varphi'(x)\le-1$. En intégrant à partir d'un tel point, on obtient une valeur négative de $\varphi$ pour $x$ assez grand. **L'hypothèse $H_2$ est impossible.**

### Q4

#### Solution

**a.** D'après Q3, $b$ est fini. Fixons $x_0\in]a,b[$. Pour $x\ge x_0$, la pente est majorée par $\max(P_\varphi(x_0),0)/x_0^2$.

La fonction $\varphi$ est donc bornée près de $b$ et, par monotonie finale, a une limite finie $L\ge0$. Si $L>0$, $P_\varphi'$ est bornée près de $b$.

Il en résulte une limite finie pour $P_\varphi$, donc pour $\varphi'$ puisque $b>0$. Le prolongement au point régulier $(b,L)$ contredit la maximalité. Ainsi

$$\boxed{\lim_{x\to b^-}\varphi(x)=0.}$$

**b.** Si $\varphi'$ tendait vers une limite finie, elle serait bornée en valeur absolue par $C>0$ sur un intervalle $[x_0,b[$. En intégrant jusqu'à $b$, on aurait

$$\varphi(x)\le C(b-x).$$

Il s'ensuivrait, sur ce même intervalle,

$$P_\varphi(x)\le P_\varphi(x_0)-\frac{x_0^2}{C}\log\!\left(\frac{b-x_0}{b-x}\right).$$

Le second membre tend vers $-\infty$, alors que $P_\varphi$ aurait une limite finie sous l'hypothèse : celle-ci est donc fausse. Comme $P_\varphi$ décroît et n'a pas de limite finie en $b$, elle tend vers $-\infty$. Comme $b>0$,

$$\boxed{\lim_{x\to b^-}\varphi'(x)=-\infty.}$$

### Q5

#### Solution

**a.** La limite de $\psi$ en $0$ est positive. La régularité en $0$ permet de passer à la limite dans l'équation, d'où $\psi'(0)=0$. En intégrant l'identité de Q1 à partir de $0$, on obtient

$$x^2\psi'(x)=-\int_0^x \frac{t^2}{\psi(t)}\,dt.$$

En particulier, **$\psi'(c)<0$**.

**b.** Sur $]a_1,c]$, notons $D_1=x^2(\psi_1'-\psi')$. On a $D_1(c)<0$, donc $\psi_1>\psi$ juste à gauche de $c$. Tant que cette comparaison est vraie, $D_1'=x^2(1/\psi-1/\psi_1)>0$.

Ainsi, en remontant vers la gauche, $D_1(x)\le D_1(c)<0$ et l'écart $\psi_1-\psi$ augmente. Il ne peut donc s'annuler avant $a_1$. Les deux inégalités persistent sur $]a_1,c[$.

Notons $m>0$ le minimum de $\psi$ sur $[0,c]$. La comparaison donne $\psi_1\ge m$ à gauche de $c$.

L'identité $P_{\psi_1}'=-x^2/\psi_1$ donne une dérivée bornée pour $P_{\psi_1}$. Si $a_1>0$, on en déduit des limites finies pour la pente et la valeur de $\psi_1$ en ce bord. La limite de $\psi_1$ étant positive, un prolongement serait possible. **On a $a_1=0$.**

Près de l'origine, $D_1'$ est positive et majorée par $x^2/m$. Ainsi $D_1$ a une limite finie $L_1\le D_1(c)<0$. Comme $x^2\psi'(x)\to0$, on en déduit

$$\lim_{x\to0^+}x^2\psi_1'(x)=L_1.$$

Ainsi $\psi_1'(x)\to-\infty$. L'intégration de $(\psi_1-\psi)'(x)\le D_1(c)/x^2$ entre $x$ et $c$ donne

$$x\psi_1(x)\ge x\psi(x)-D_1(c)\left(1-\frac{x}{c}\right).$$

Comme $\psi(x)\ge m$, le membre de droite est minoré sur $]0,c]$ par $\min(cm,-D_1(c))>0$. **On a $\psi_1(x)\to+\infty$ lorsque $x\to0^+$.**

**c.** Pour $w=x\psi_1$, l'équation donne

$$w''(x)=-\frac{x}{\psi_1(x)}.$$

Le signe est donc négatif : $w''<0$ sur $]0,b_1[$, $w$ est concave, et $w(x)\le w(c)+w'(c)(x-c)$ sur $]0,b_1[$. Cette tangente est bornée supérieurement puisque $b_1$ est fini. Sur $]0,c]$, le majorant $x/m$ de $|w''(x)|$ est intégrable.

La dérivée $w'$ a donc une limite finie en $0$. Comme $P_{\psi_1}=xw'-w$, on trouve

$$\boxed{\lim_{x\to0^+}x\psi_1(x)=-L_1.}$$

Cette limite est strictement positive.

**d.** Posons $D_2=x^2(\psi_2'-\psi')$. Comme $D_2(c)>0$, on a $\psi_2<\psi$ juste à gauche de $c$. Tant que $\psi_2<\psi$, on a $D_2'<0$.

Donc $D_2(x)\ge D_2(c)>0$ et, à mesure que $x$ diminue, $\psi_2-\psi$ décroît. Les inégalités persistent sur $]a_2,c[$.

En particulier, sur $]a_2,c[$,

$$x^2\psi_2'(x)\ge x^2\psi'(x)+D_2(c).$$

Comme $x^2\psi'(x)\to0$, l'hypothèse $a_2=0$ donnerait $x^2\psi_2'(x)\ge D_2(c)/2$ près de l'origine. En intégrant vers la gauche, on obtiendrait $\psi_2(x)\to-\infty$, ce qui contredit la positivité. Ainsi **$a_2>0$**.

La fonction $\psi_2$ est bornée par $\psi$ à gauche de $c$. La stricte décroissance de $P_{\psi_2}$ impose une monotonie près du bord gauche. La solution admet donc en $a_2$ une limite finie $L\ge0$.

Si $L>0$, $P_{\psi_2}'$ est bornée près de ce bord. Les données se prolongent alors au point régulier $(a_2,L)$. La maximalité impose donc $L=0$.

Si $P_{\psi_2}$ avait une limite finie en $a_2$, la pente serait bornée par une constante $C>0$ en valeur absolue. En intégrant jusqu'au bord, on aurait $\psi_2(x)\le C(x-a_2)$.

Pour $x_0$ dans ce voisinage et $x\in]a_2,x_0[$, l'intégration de $P_{\psi_2}'$ donnerait

$$P_{\psi_2}(x)\ge P_{\psi_2}(x_0)+\frac{a_2^2}{C}\log\!\left(\frac{x_0-a_2}{x-a_2}\right).$$

La limite de $P_{\psi_2}$ en $a_2$ par la droite est donc $+\infty$. Finalement,

$$\boxed{\lim_{x\to a_2^+}\psi_2(x)=0.}$$

$$\boxed{\lim_{x\to a_2^+}\psi_2'(x)=+\infty.}$$

### Q6

#### Solution

Au point $P=(1,\psi(1))$, chaque pente réelle donne une solution maximale du quadrant, par existence et unicité au point régulier. La pente $\psi'(1)$ donne $\psi$. Une pente inférieure donne une $\psi_1$ de Q5b–c, une pente supérieure une $\psi_2$ de Q5d.

À gauche de $P$, $\psi_1>\psi$ et $\psi_2<\psi$ sur les domaines communs. À droite, $\psi_1<\psi$ et $\psi_2>\psi$. Dans chacun des deux couples ordonnés à droite, l'écart est strictement croissant par Q2b. Dès un point fixé après $1$, l'écart est donc minoré par une constante positive.

Comme chaque courbe tend vers $0$ à son bord droit, **$b_1<d<b_2$**. En effet, à partir d'un point fixé après $1$, l'écart $\psi-\psi_1$ (resp. $\psi_2-\psi$) est croissant et minoré par $\kappa>0$ ; si $b_1\ge d$, on aurait $0<\psi_1\le\psi-\kappa$ près de $d$, alors que $\psi\to0$ en $d$ ; si $b_2\le d$, on aurait $\psi_2>\kappa$ près de $b_2$, alors que $\psi_2\to0$ en $b_2$.

La courbe $\psi_1$ est strictement décroissante. À gauche, $\psi_1'<\psi'<0$, et à droite $P_{\psi_1}$ reste négative. La courbe $\psi$ part de $(0,\psi(0))$ avec une tangente horizontale, puis décroît.

Comme $P_{\psi_2}$ décroît de $+\infty$ vers $-\infty$, la pente s'annule une seule fois. La courbe $\psi_2$ croît puis décroît de part et d'autre de cet unique maximum. Son maximum se situe avant, en, ou après l'abscisse $1$ selon que $\psi_2'(1)$ est négative, nulle ou positive.

Croquis sans échelle pour une pente $\psi_2'(1)>0$. Les repères 1, r et 2 désignent respectivement $\psi_1$, $\psi$ et $\psi_2$.

```text
y
↑  1
│   1
│rrr  1
│   rrrr 1                               222222
│       rrrr 1                     222222      22222
│           rrrrr 1           22222                 22
│                rrrrrr1 Prrrr                        2
│                  22222  111 rrrrrr                   2
│               222          1111   rrrrrr              2
│             22                 11       rrrr           2
└────────────┴───────────┴─────────┴──────────┴───────────┴→ x
0           a₂          1         b₁         d           b₂
```

À droite, les trois tangentes limites sont verticales, avec une pente tendant vers $-\infty$. À gauche, $\psi_1$ a l'asymptote $x=0$, avec $\psi_1(x)\sim -L_1/x$.

La courbe $\psi_2$ arrive en $(a_2,0)$ avec une pente tendant vers $+\infty$. Les points de l'axe des abscisses sont des points limites, car l'équation impose $y\ne0$.

## Partie III

Dans cette partie, $\eta>0$ désigne la valeur prescrite en $1$.

### Q1

#### Solution

**a.** Soit $\psi$ une solution positive de classe $C^2$ sur l'intervalle fermé. À l'origine, l'équation donne $\psi'(0)=0$. Les fonctions à intégrer sont $(x^2\psi')'=-x^2/\psi$ et $(x\psi)''=-x/\psi$.

En intégrant de $x$ à $1$, on trouve

$$\boxed{x^2\psi'(x)-\psi'(1)=\int_x^1\frac{t^2}{\psi(t)}\,dt.}$$

$$\boxed{x\psi'(x)+\psi(x)-\psi'(1)-\eta=\int_x^1\frac{t}{\psi(t)}\,dt.}$$

En prenant $x=0$ dans la première égalité,

$$\boxed{\psi'(1)=-\int_0^1\frac{t^2}{\psi(t)}\,dt.}$$

**b.** Pour $x>0$, la première égalité donne $x\psi'(x)=-x^{-1}\int_0^x t^2/\psi(t)\,dt$. On reporte cette expression et celle de $\psi'(1)$ dans la deuxième égalité. En scindant l'intégrale sur $[0,1]$ en $x$, on obtient

$$\psi(x)-\eta=\left(\frac{1}{x}-1\right)\int_0^x\frac{t^2}{\psi(t)}\,dt+\int_x^1\frac{t-t^2}{\psi(t)}\,dt.$$

Pour $x=0$, la deuxième égalité de a et la valeur de $\psi'(1)$ donnent

$$\psi(0)-\eta=\int_0^1\frac{t-t^2}{\psi(t)}\,dt.$$

**On a donc $\psi=\eta+T(1/\psi)$ sur $[0,1]$.**

### Q2

#### Solution

**a.** Soit $f\in\mathcal E=C^0([0,1],\mathbb R)$. Dans l'expression de $T(f)(x)$ pour $x>0$, les termes en $f(x)$ issus de la dérivation des deux intégrales se compensent. Il reste

$$(T(f))'(x)=-\frac{1}{x^2}\int_0^x t^2f(t)\,dt.$$

$$(T(f))''(x)=\frac{2}{x^3}\int_0^x t^2f(t)\,dt-f(x).$$

La première intégrale dans la définition de $T(f)$ est $O(x^3)$ près de l'origine. Il en résulte la continuité de $T(f)$ en $0$. En posant

$$A_f(x)=\int_0^1 s^2 f(xs)\,ds,$$

on a $(T(f))'(x)=-xA_f(x)$ pour $x>0$ et $A_f(x)\to f(0)/3$. Le théorème des accroissements finis au voisinage de $0$ donne $(T(f))'(0)=0$.

Le quotient $(T(f))'(x)/x$ tend vers $-f(0)/3$, qui vaut donc $(T(f))''(0)$. La formule de la dérivée seconde donne la même limite. En $1$, les formules se prolongent par dérivation à gauche. Ainsi **$T(f)\in\mathcal F=C^2([0,1],\mathbb R)$**.

**b.** Pour $0<x<1$, le coefficient $1/x-1$ est positif. Les poids $t^2$ et $t-t^2$ sont strictement positifs à l'intérieur de leurs intervalles d'intégration respectifs. Toute fonction $f\ge0$ continue et non identiquement nulle est positive sur un intervalle de longueur non nulle dans $]0,1[$.

Il en résulte $T(f)(x)>0$ pour $0<x<1$. Le poids $t-t^2$ donne la même conclusion en $0$. **Seul $f=0$ fait exception.**

**Pour tout $f$, $T(f)(1)=0$.**

**c.** La linéarité de $T$ découle de celle des intégrales. Pour la fonction constante $\mathbf 1$, on a $(T(\mathbf 1))'(x)=-x/3$ et $T(\mathbf 1)(1)=0$, donc

$$T(\mathbf 1)(x)=\frac{1-x^2}{6}.$$

La positivité et la linéarité donnent $|T(f)(x)|\le\|f\|_\infty T(\mathbf 1)(x)$. Ainsi

$$\boxed{\|T(f)\|_\infty\le\frac16\|f\|_\infty.}$$

### Q3

#### Solution

**a.** Posons $K(h)=\eta+T(1/h)$ pour toute fonction continue strictement positive $h$. L'itération est $g_{n+1}=K(g_n)$, à partir de $g_0=\eta$. Par Q2, $K(h)\in\mathcal F$ et $K(h)\ge\eta$.

Par récurrence, **$g_n\in\mathcal F$ et $g_n\ge\eta$ pour tout $n$**. De plus, $g_n(1)=\eta$.

**b.** L'ordre des fonctions positives est renversé par le passage à l'inverse et préservé par $T$. Donc $K$ renverse l'ordre et $K^2$ le préserve. Comme $g_0\le g_2$, l'itération de $K^2$ donne $g_{2p}\le g_{2p+2}$ à chaque rang.

L'application de $K$ donne ensuite $g_{2p+1}\ge g_{2p+3}$. Enfin, $g_0\le g_1$ fournit, par $p$ applications de $K^2$,

$$\boxed{g_{2p}\le g_{2p+1}.}$$

**c.** En chaque point, les deux sous-suites sont monotones et restent entre $\eta$ et $g_1$. Elles convergent donc simplement vers des fonctions $g$ et $G$, respectivement.

Les inégalités $g\ge\eta$, $G\ge g$ et $G\le g_1$ se déduisent de l'encadrement.

### Q4

#### Solution

**a.** Pour $n\ge1$ et $x>0$, la formule de Q2a donne

$$|g_n'(x)|=\frac{1}{x^2}\int_0^x\frac{t^2}{g_{n-1}(t)}\,dt.$$

L'intégrale est majorée par $x^3/(3\eta)$. Comme $g_n'(0)=0$ et $g_0$ est constante, on obtient

$$\boxed{\|g_n'\|_\infty\le\frac{1}{3\eta}.}$$

**b.** Posons $M=1/(3\eta)$. Pour $\varepsilon>0$, choisissons $N$ tel que $M/N\le\varepsilon$. Divisons l'intervalle en $N$ sous-intervalles égaux. Par continuité, l'image de chaque intervalle par $g_n$ est un intervalle.

Le théorème des accroissements finis majore sa longueur par $M/N$ pour tout $n$.

**c.** L'inégalité $|g_n(x)-g_n(y)|\le M|x-y|$ se transmet aux limites simples $g$ et $G$. Fixons $\varepsilon>0$ et choisissons $N$ tel que $M/N<\varepsilon/3$.

Sur les $N+1$ points de la partition, la convergence est uniforme pour chacune des deux sous-suites car ces points sont en nombre fini. Pour $p$ assez grand, l'écart à la limite y est inférieur à $\varepsilon/3$. Pour un point quelconque $x$ de $[0,1]$, on choisit une extrémité de son intervalle à distance au plus $1/N$.

Le passage de cette extrémité à $x$ ajoute au plus $2M/N$ à l'écart. **Les deux convergences sont uniformes.**

**d.** Pour $h,k\ge\eta$, on a

$$\left\|\frac{1}{h}-\frac{1}{k}\right\|_\infty\le\frac{1}{\eta^2}\|h-k\|_\infty.$$

Le passage à la limite dans la récurrence est donc justifié par Q2c. Les itérées paires de rang au moins $2$ viennent des impaires, et les impaires viennent des paires. Ainsi

$$\boxed{g=\eta+T(1/G).}$$

$$\boxed{G=\eta+T(1/g).}$$

Les limites sont continues et minorées par $\eta$. Ainsi $1/g$ et $1/G$ sont continues. **Les deux identités montrent que $g,G\in\mathcal F$.**

### Q5

#### Solution

**a.** Posons $u(x)=x(G(x)-g(x))$. On a $u(0)=0$ et $u(1)=0$, puisque $g(1)=G(1)=\eta$. La dérivée à droite en $0$ vaut (elle sera nulle, car $u\equiv0$ en III.5c)

$$\boxed{u'(0)=G(0)-g(0).}$$

**b.** Les formules de Q2a donnent $(xT(f)(x))''=-xf(x)$. L'identité se prolonge en $0$ par continuité. En appliquant cette relation à Q4d, on obtient $(xG)''=-x/g$ et $(xg)''=-x/G$. Leur différence donne

$$\boxed{u''=-\frac{u}{gG}.}$$

**c.** La fonction $v=xg$ vérifie elle aussi $v''=-v/(gG)$. La dérivée de $u'v-uv'$ est nulle. Comme $u(0)=v(0)=0$, ce wronskien est nul sur $[0,1]$.

Le dénominateur $v$ est strictement positif sur $]0,1]$. Comme $(u/v)'=0$, le quotient est constant sur cet intervalle. On a $u(1)=0$ et $v(1)=\eta>0$. Ainsi **$u$ est nulle sur tout l'intervalle**.

Ainsi $g=G$. Leur valeur commune $\psi$ appartient à $\mathcal F$. Elle vérifie $\psi\ge\eta$ et satisfait l'équation intégrale $\psi=\eta+T(1/\psi)$.

Elle a pour valeur $\eta$ en $1$. L'identité $(x\psi)''=-x/\psi$ donne l'équation $E$, y compris en $0$ par continuité. **La solution cherchée est la limite uniforme de toute la suite $(g_n)$.**

Cette solution est unique parmi les solutions positives de classe $C^2$ sur $[0,1]$ de même valeur au bord droit. En effet, toute telle solution $h$ est un point fixe de $K$ par Q1.

Comme $h\ge g_0$, l'ordre renversé par $K$ donne $g_0\le h\le g_1$. Par récurrence, on obtient $g_{2p}\le h\le g_{2p+1}$. Le passage à la limite donne $h=\psi$.

### Q6

#### Solution

Prolongeons à droite la solution $\psi$ de Q5 jusqu'à son bord maximal $b$, à partir de ses données régulières en $1$. La partie II donne $1<b<+\infty$, $\psi(b^-)=0$ et $\psi'(b^-)=-\infty$.

L'identité intégrée de II.5a montre que $\psi'<0$ sur $]0,b[$. Comme $\psi'(0)=0$, le prolongement pair $\Psi$ est de classe $C^2$ sur son intervalle. Il résout $E$ par la réflexion de la partie I.

Ses limites nulles en $\pm b$ empêchent tout prolongement comme solution.

Avec $A=\Psi(0)>0$, posons $B=b/A$. Le profil normalisé est

$$Y(x)=\frac{1}{A}\Psi(Ax).$$

Il est maximal sur $]-B,B[$, passe par $(0,1)$ et est pair. Pour préciser sa courbure à droite, l'intégrale de II.5a et la décroissance donnent, pour $x>0$,

$$\int_0^x\frac{t^2}{Y(t)}\,dt\le\frac{x^3}{3Y(x)}.$$

L'équation donne alors $Y''(x)\le-1/(3Y(x))<0$. Par parité, la branche gauche est également strictement concave. En $0$, la formule de Q2a donne $Y''(0)=-1/3$ après normalisation.

```text
                   ↑ y
             ╭─────●─────╮  (0,1)
          ╭──╯     │     ╰──╮
        ╭─╯        │        ╰─╮
        │          │          │
────────○──────────┼──────────○────→ x
       −B          0          B
```

Le sommet a une tangente horizontale. Les points limites $(-B,0)$ et $(B,0)$ sont exclus du graphe. Les tangentes limites y sont verticales, avec des pentes tendant respectivement vers $+\infty$ et $-\infty$.

Pour tout $a\in\mathbb R\setminus\{0\}$, l'homothétie de rapport $a$ de I.2 donne la solution maximale de valeur $a$ à l'origine.

$$\boxed{Y_a(x)=aY(x/a).}$$

Son domaine est $]-|a|B,|a|B[$. Pour vérifier l'exhaustivité, considérons une autre solution $z$ avec $z(0)=a$. Alors $v=x(z-Y_a)$ vérifie $v''=v/(zY_a)$ avec $v(0)=v'(0)=0$. L'unicité linéaire donne l'égalité sur l'intervalle commun, puis la maximalité impose le même domaine.

**Toutes les solutions maximales définies en $0$ s'obtiennent ainsi.**

## Bilan

La décroissance de $x^2y'$ commande les comparaisons et les limites des branches positives. Dans la construction intégrale, la positivité de $T$ encadre les itérées paires et impaires. Leur convergence uniforme conduit à deux identités croisées, puis le wronskien de deux solutions d'une même équation linéaire identifie leurs limites. Le profil régulier en $0$ et ses homothéties signées décrivent toutes les solutions maximales qui passent par l'axe des ordonnées.

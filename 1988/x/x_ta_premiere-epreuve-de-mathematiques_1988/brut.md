# X TA — Première épreuve de mathématiques 1988 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/93729269aef6f6e96a6c70344a9d808ca617be3f#diff-a07e4734e61a48e396d00e1b3204625b627591cb6b75b58ca68bc4a64763aa92) |

## Présentation du sujet

Cette épreuve de quatre heures étudie l’opérateur d’Euler sur le quadrant ouvert $D=(0,+\infty)^2$.

$$Tf=x\,\partial_x f+y\,\partial_y f$$

Les quatre parties déterminent les espaces propres de $T$, résolvent des équations du premier ordre avec second membre, étudient les noyaux des puissances de $T$, puis traitent des équations du second ordre. Dans tout le corrigé, on note $r=\sqrt{x^2+y^2}$, $t=y/x$ et $s=\ln r$. Les fonctions arbitraires d’une variable positive appartiennent à $\mathcal A=C^\infty((0,+\infty),\mathbb C)$.

## Partie I

### Q1

#### Solution

**a)** La règle du produit appliquée aux deux dérivées partielles donne

$$\boxed{T(fg)=g\,Tf+f\,Tg}$$

**b)** Pour $f(x,y)=\widetilde f(r,t)$, la règle de la chaîne donne

$$Tf=(Tr)\,\partial_1\widetilde f(r,t)+(Tt)\,\partial_2\widetilde f(r,t)$$

Pour toute fonction lisse $h$, on a

$$Th(x,y)=\left.\frac{\mathrm d}{\mathrm d\lambda}h(\lambda x,\lambda y)\right|_{\lambda=1}$$

Pour $\lambda>0$, le changement $(x,y)\mapsto(\lambda x,\lambda y)$ multiplie $r$ par $\lambda$ et laisse $t$ fixe. On obtient

$$\boxed{Tf=r\,\partial_1\widetilde f(r,t)}$$

**c)** Pour $f$ à valeurs réelles, la règle de la chaîne donne

$$\boxed{T(\varphi\circ f)=(\varphi'\circ f)\,Tf}$$

Cette formule vaut aussi pour $\varphi\in\mathcal A$ dès que $f$ est strictement positive.

### Q2

#### Solution

**a)** En dérivant le quotient $t=y/x$ sur $D$, on trouve

$$Tt=-\frac{xy}{x^2}+\frac{y}{x}$$

$$\boxed{Tt=0}$$

**b)** D’après I.1.c,

$$T(\varphi\circ t)=(\varphi'\circ t)\,Tt$$

Ainsi **$\varphi\circ t\in N_0$** pour toute $\varphi\in\mathcal A$.

**c)** Si $Tf=0$, I.1.b entraîne $\partial_1\widetilde f(r,t)=0$ puisque $r>0$. Pour chaque $t>0$, le rayon $r$ parcourt tout $(0,+\infty)$, sur lequel $\widetilde f(\,\cdot\,,t)$ est donc constante. La fonction $\varphi(t)=\widetilde f(1,t)$ est lisse. La réciproque est le résultat de b).

$$\boxed{N_0=\{\varphi\circ t\mid \varphi\in\mathcal A\}}$$

### Q3

#### Solution

**a)** Les dérivées partielles de $r$ sont $x/r$ et $y/r$. Par conséquent,

$$Tr=\frac{x^2+y^2}{r}$$

$$\boxed{Tr=r}$$

**b)** La formule de I.1.c donne

$$\boxed{T(\varphi\circ r)=r\,(\varphi'\circ r)}$$

Appliquée à la fonction $\rho\mapsto\rho^k$ sur $(0,+\infty)$, elle donne pour tout $k\in\mathbb Z$

$$\boxed{T(r^k)=k r^k}$$

**c)** Par la règle du produit et le cas $k=-1$,

$$T(r^{-1}f)=r^{-1}(Tf-f)$$

Comme $r^{-1}$ ne s’annule pas, **$f\in N_1$ équivaut à $r^{-1}f\in N_0$**. D’où

$$\boxed{N_1=\{r\,\varphi(t)\mid \varphi\in\mathcal A\}}$$

### Q4

#### Solution

**a)** Pour $k\in\mathbb Z$, le produit avec $r^{-k}$ donne

$$T(r^{-k}f)=r^{-k}(Tf-kf)$$

Ainsi $f\in N_k$ équivaut à $r^{-k}f\in N_0$, d’où

$$\boxed{N_k=\{r^k\varphi(t)\mid \varphi\in\mathcal A\}}$$

**b)** Pour $\alpha\in\mathbb C$, la dérivée de $\rho\mapsto e^{\alpha\ln\rho}$ sur $(0,+\infty)$ vaut $\alpha\rho^{\alpha-1}$. On en déduit

$$\boxed{T(r^\alpha)=\alpha r^\alpha}$$

En particulier, $T(r^{-\alpha}f)=r^{-\alpha}(Tf-\alpha f)$. Comme $r^{-\alpha}$ est partout non nul, la caractérisation de $N_0$ donne

$$\boxed{N_\alpha=\{r^\alpha\varphi(t)\mid \varphi\in\mathcal A\}}$$

## Partie II

### Q1

#### Solution

On écrit $L_\alpha=T-\alpha I$. Par linéarité, une fois connue une solution particulière, toutes les solutions s’obtiennent en lui ajoutant un élément de $N_\alpha$.

**a)** Si $\alpha\ne\beta$, on a $L_\alpha g=(\beta-\alpha)g$. On peut donc prendre $f_0=g/(\beta-\alpha)$, d’où

$$\boxed{f=r^\alpha A(t)+\frac{g}{\beta-\alpha}}$$

**b)** Si $\alpha=\beta$, le produit donne

$$L_\alpha\bigl(g\varphi(r)\bigr)=g\,r\varphi'(r)$$

On choisit $\varphi(\rho)=\ln\rho$, qui vérifie $\rho\varphi'(\rho)=1$. On obtient

$$\boxed{f=r^\alpha A(t)+g\ln r}$$

Dans les deux cas, $A\in\mathcal A$ est arbitraire.

### Q2

#### Solution

**Première équation.** L’équation $(T-I)f=g_1$ a pour second membre

$$g_1=\frac{x^2+y^2-xy}{x^2+y^2+xy}$$

En divisant le numérateur et le dénominateur par $x^2$, on obtient

$$g_1=\frac{1+t^2-t}{1+t^2+t}$$

Comme $g_1\in N_0$ d’après I.2, le cas $\alpha=1$ et $\beta=0$ de II.1.a donne

$$\boxed{f=r A(t)-\frac{1+t^2-t}{1+t^2+t}}$$

**Seconde équation.** L’équation $(T-2I)f=g_2$ a pour second membre

$$g_2=\frac{(x^2+y^2)(x-y)}{x+y}$$

En isolant le facteur $r^2$, on obtient

$$g_2=r^2\,\frac{1-t}{1+t}$$

Il appartient à $N_2$ d’après I.4. Le cas $\alpha=\beta=2$ de II.1.b donne

$$\boxed{f=r^2\left(B(t)+\frac{1-t}{1+t}\ln r\right)}$$

Les fonctions $A$ et $B$ de ces deux solutions générales sont arbitraires dans $\mathcal A$.

### Q3

#### Solution

**a)** Puisque $Tg=\beta g$, la règle du produit donne

$$L_\alpha\bigl(g\varphi(r)\bigr)=g\bigl(r\varphi'(r)+(\beta-\alpha)\varphi(r)\bigr)$$

Il suffit donc d’imposer l’équation scalaire

$$\rho\varphi'(\rho)+(\beta-\alpha)\varphi(\rho)=\varphi_0(\rho)$$

En multipliant cette équation scalaire par $\rho^{\beta-\alpha-1}$, on obtient

$$\frac{\mathrm d}{\mathrm d\rho}\bigl(\rho^{\beta-\alpha}\varphi(\rho)\bigr)=\rho^{\beta-\alpha-1}\varphi_0(\rho)$$

Une intégration de $1$ à $r$ avec $\varphi(1)=0$ fournit une solution particulière. L’intégrande est lisse sur l’intervalle positif. En ajoutant $N_\alpha$, on obtient

$$\boxed{f=r^\alpha A(t)+g\,r^{\alpha-\beta}\int_1^r u^{\beta-\alpha-1}\varphi_0(u)\,\mathrm du}$$

**b)** Pour $\beta=\alpha$ et $\varphi_0(\rho)=\ln\rho$, l’intégrale vaut $\frac12(\ln r)^2$. Par conséquent,

$$\boxed{f=r^\alpha A(t)+\frac{g}{2}(\ln r)^2}$$

Dans les deux formules, $A\in\mathcal A$ est arbitraire.

## Partie III

### Q1

#### Solution

On a $Ts=1$ par I.3.b. La condition $T^2f=0$ signifie que $Tf$ appartient à $N_0$, donc s’écrit $B(t)$. Or $T(sB(t))=B(t)$. La différence $f-sB(t)$ appartient ainsi à $N_0$. Réciproquement, chaque fonction de la forme suivante vérifie $T^2 f=0$.

$$\boxed{f=A(t)+sB(t)}$$

Ici et dans la question suivante, $A,B\in\mathcal A$ sont arbitraires.

### Q2

#### Solution

Posons $u=Tf$. Puisque $g\in N_0$, on a $T(sg)=g$. Ainsi $Tu=g$ équivaut à

$$u=sg+B(t)$$

Les fonctions $s^2g/2$ et $sB(t)$ ont pour images respectives $sg$ et $B(t)$ par $T$. On ajoute le noyau de $T$ pour obtenir exactement

$$\boxed{f=\frac{s^2}{2}g+sB(t)+A(t)}$$

### Q3

#### Solution

Pour $n\ge 1$, montrons par récurrence que

$$\boxed{\ker T^n=\left\{\sum_{j=0}^{n-1}\frac{s^j}{j!}A_j(t)\,\middle|\,A_0,\ldots,A_{n-1}\in\mathcal A\right\}}$$

Le cas $n=1$ est la description de $N_0$. Supposons la formule vraie au rang $n$. Si $T^{n+1}f=0$, alors $Tf\in\ker T^n$, donc

$$Tf=\sum_{j=0}^{n-1}\frac{s^j}{j!}A_{j+1}(t)$$

Comme $Ts=1$ et $T(A_{j+1}(t))=0$, un antécédent est

$$F=\sum_{j=0}^{n-1}\frac{s^{j+1}}{(j+1)!}A_{j+1}(t)$$

On obtient $f=F+A_0(t)$, puisque $T(f-F)=0$. Réciproquement, chaque application de $T$ dérive les puissances de $s$ et laisse leurs coefficients en $t$ constants. Ainsi $T^{n+1}$ annule cette somme, ce qui achève la récurrence.

Pour chaque $j$ entre $0$ et $n-1$, la restriction de $T^j f$ à $r=1$, avec $t$ libre, donne $A_j(t)$, où $T^0=I$. Les **$n$ fonctions sont libres et déterminées de façon unique** par $f$.

## Partie IV

### Q1

#### Solution

L’équation $L_\alpha L_\beta f=0$ équivaut à $L_\beta f=u$ pour un certain $u\in N_\alpha$. Écrivons $u=r^\alpha C(t)$ d’après I.4.b.

Si $\alpha\ne\beta$, on résout par II.1.a et on absorbe le coefficient $(\alpha-\beta)^{-1}$ dans la fonction arbitraire $C$.

$$\boxed{f=r^\alpha A(t)+r^\beta B(t)}$$

Si $\alpha=\beta$, on résout par II.1.b et on obtient

$$\boxed{f=r^\alpha\bigl(A(t)+sB(t)\bigr)}$$

Les fonctions $A,B\in\mathcal A$ sont arbitraires. Les formules de II.1 valent aussi lorsque $u=0$, et le raisonnement couvre $\alpha=\beta=0$, auquel cas on retrouve III.1.

### Q2

#### Solution

On ajoute aux solutions homogènes de IV.1 une solution particulière $f_0=gH(s)$. Pour $a\in\mathbb C$, la règle du produit et $Tg=\gamma g$ donnent

$$L_a\bigl(gH(s)\bigr)=g\bigl(H'(s)+(\gamma-a)H(s)\bigr)$$

En appliquant successivement $L_\beta$ puis $L_\alpha$, on en déduit

$$L_\alpha L_\beta\bigl(gH(s)\bigr)=g\bigl(H''(s)+(2\gamma-\alpha-\beta)H'(s)+(\gamma-\alpha)(\gamma-\beta)H(s)\bigr)$$

Il suffit de rendre la parenthèse égale à $1$. On choisit pour $H$ un polynôme en $s$ dont le degré est la multiplicité de $\gamma$ comme racine de $(X-\alpha)(X-\beta)$, soit $0$, $1$ ou $2$.

| Condition | Solution particulière $f_0$ |
| --- | --- |
| $\gamma$ distinct de $\alpha$ et de $\beta$ | $\displaystyle\frac{g}{(\gamma-\alpha)(\gamma-\beta)}$ |
| $\gamma=\alpha\ne\beta$ | $\displaystyle\frac{gs}{\gamma-\beta}$ |
| $\gamma=\beta\ne\alpha$ | $\displaystyle\frac{gs}{\gamma-\alpha}$ |
| $\gamma=\alpha=\beta$ | $\displaystyle\frac{g s^2}{2}$ |

Pour chaque ligne, la solution générale est

$$\boxed{f=f_0+f_{\mathrm h}}$$

Ici $f_{\mathrm h}$ est exactement la famille de IV.1 correspondant à $\alpha,\beta$, y compris lorsque ces deux nombres sont nuls. La construction reste valable aux zéros de $g$ et pour $g=0$.

### Q3

#### Solution

En appliquant la règle du produit à $T(Tf)$, on obtient

$$T^2f=Tf+x^2\partial_{xx}f+y^2\partial_{yy}f+2xy\partial_{xy}f$$

Les deux dérivées croisées coïncident car $f$ est lisse. L’équation donnée équivaut donc à

$$\bigl(T^2-T-kI\bigr)f=0$$

Posons $\Delta=1+4k$. Si $\Delta\ne 0$, choisissons $\delta\in\mathbb C$ tel que $\delta^2=\Delta$. Les racines distinctes de $X^2-X-k$ sont $\lambda_+=(1+\delta)/2$ et $\lambda_-=(1-\delta)/2$. En factorisant par ces racines et en appliquant IV.1, on obtient

$$\boxed{f=r^{\lambda_+}A(t)+r^{\lambda_-}B(t)}$$

Si $\Delta=0$, soit $k=-1/4$, le polynôme a pour racine double $1/2$. IV.1 donne

$$\boxed{f=r^{1/2}\bigl(A(t)+sB(t)\bigr)}$$

Dans les deux cas, $A,B\in\mathcal A$ sont arbitraires.

## Bilan

Dans les variables $s=\ln r$ et $t=y/x$, l’opérateur $T$ agit comme la dérivation par rapport à $s$. Les puissances de $r$ donnent les solutions homogènes du premier ordre. Les puissances de $\ln r$ apparaissent lorsqu’on intègre plusieurs fois ou qu’une racine du polynôme de l’opérateur se répète.

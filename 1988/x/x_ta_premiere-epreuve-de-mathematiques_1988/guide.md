# X TA — Première épreuve de mathématiques 1988 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/93729269aef6f6e96a6c70344a9d808ca617be3f#diff-241c998fc6d9f3130efbfa272ce1b54dfb3427a33efd2cd79ec3666141b8f1f6) |

## Présentation du sujet

Cette épreuve de quatre heures étudie l’opérateur d’Euler sur le quadrant ouvert $D=(0,+\infty)^2$.

$$Tf=x\,\partial_x f+y\,\partial_y f$$

Les quatre parties suivent une même idée. La partie I établit les règles de calcul et détermine les espaces propres $N_\alpha$. La partie II résout l’équation du premier ordre avec second membre, avec un logarithme dans le cas de résonance. La partie III explique l’apparition des polynômes en $\ln r$ pour les puissances de $T$. La partie IV résout des équations du second ordre en factorisant un polynôme en $T$.

Dans tout le corrigé, on note $r=\sqrt{x^2+y^2}$, $t=y/x$ et $s=\ln r$. Les fonctions arbitraires d’une variable positive appartiennent à $\mathcal A=C^\infty((0,+\infty),\mathbb C)$.

Les calculs du début de la partie I et les deux applications de II.2 sont de bons points d’entrée. Les étapes les plus délicates sont la preuve que les familles trouvées sont complètes, le facteur intégrant en II.3 et la discussion des racines en IV.2. Sur les quatre heures, il est utile de terminer les identités de la partie I dès le premier passage. Elles permettent ensuite de revenir rapidement sur les cas de résonance et sur le développement de $T^2$.

## Partie I

**Rappel de cours.** La dérivée d’une composée se calcule le long de chacune de ses variables intermédiaires. Pour reconnaître une dérivée dans une direction donnée, on peut évaluer la fonction sur une courbe passant par le point et dériver par rapport au paramètre de la courbe. Ici, les dilatations de rapport positif préservent le quadrant.

### Q1

> [!INDICATION]
> Appliquer séparément les règles de dérivation du produit et d’une composée aux termes de $T$.

> [!INDICATION]
> Pour b), faire varier $(x,y)$ le long de la courbe $\lambda\mapsto(\lambda x,\lambda y)$. Examiner l’évolution de chacune des deux coordonnées $r$ et $t$.

#### Solution

**a)** La règle du produit appliquée aux deux dérivées partielles donne

$$\boxed{T(fg)=g\,Tf+f\,Tg}$$

**b)** Pour $f(x,y)=\widetilde f(r,t)$, la règle de la chaîne donne

$$Tf=(Tr)\,\partial_1\widetilde f(r,t)+(Tt)\,\partial_2\widetilde f(r,t)$$

Pour toute fonction lisse $h$, on a

$$Th(x,y)=\left.\frac{\mathrm d}{\mathrm d\lambda}h(\lambda x,\lambda y)\right|_{\lambda=1}$$

Pour $\lambda>0$, le changement $(x,y)\mapsto(\lambda x,\lambda y)$ multiplie $r$ par $\lambda$ et laisse $t$ fixe. On obtient

$$\boxed{Tf=r\,\partial_1\widetilde f(r,t)}$$

Le choix de $t$ permet de suivre une direction sans la paramétrer par un angle. Pour voir que $r$ et $t$ sont des coordonnées indépendantes, on peut inverser le changement explicitement. Pour tout couple $(\rho,\tau)$ de nombres strictement positifs, l’unique point de coordonnées $(r,t)=(\rho,\tau)$ est donné par

$$x=\frac{\rho}{\sqrt{1+\tau^2}}$$

$$y=\frac{\tau\rho}{\sqrt{1+\tau^2}}$$

En posant $U(s,t)=\widetilde f(e^s,t)$ et en dérivant le premier argument, on retrouve sous une forme qui servira dans la suite

$$(Tf)(x,y)=(\partial_s U)(\ln r,t)$$

**c)** Pour $f$ à valeurs réelles, la règle de la chaîne donne

$$\boxed{T(\varphi\circ f)=(\varphi'\circ f)\,Tf}$$

Cette formule vaut aussi pour $\varphi\in\mathcal A$ dès que $f$ est strictement positive.

### Q2

> [!INDICATION]
> Calculer les dérivées partielles du quotient $y/x$, puis utiliser la règle de la chaîne pour traiter les fonctions de ce quotient.

> [!INDICATION]
> Pour la réciproque de c), fixer $t$ et utiliser l’expression de $Tf$ dans les nouvelles coordonnées. Choisir une valeur de $r$ commune à toutes les directions pour définir la fonction d’une variable.

#### Solution

**a)** En dérivant le quotient $t=y/x$ sur $D$, on trouve

$$Tt=-\frac{xy}{x^2}+\frac{y}{x}$$

$$\boxed{Tt=0}$$

**b)** D’après I.1.c,

$$T(\varphi\circ t)=(\varphi'\circ t)\,Tt$$

Ainsi **$\varphi\circ t\in N_0$** pour toute $\varphi\in\mathcal A$.

**c)** Si $Tf=0$, I.1.b entraîne $\partial_1\widetilde f(r,t)=0$ puisque $r>0$. Pour chaque $t>0$, le rayon $r$ parcourt tout $(0,+\infty)$, sur lequel $\widetilde f(\,\cdot\,,t)$ est donc constante. La fonction $\varphi(t)=\widetilde f(1,t)$ est lisse. La réciproque est le résultat de b).

$$\boxed{N_0=\{\varphi\circ t\mid \varphi\in\mathcal A\}}$$

> [!METHODE]
> Une dérivée nulle sur un intervalle donne une constante sur cet intervalle. Ici on applique cette propriété rayon par rayon. La valeur de la constante peut varier avec $t$. En choisissant $r=1$ pour tous les rayons, on lit cette valeur sur une même section lisse de $D$.

### Q3

> [!INDICATION]
> Dériver $r$ en utilisant la racine carrée, puis appliquer la règle de la chaîne aux fonctions de $r$.

> [!INDICATION]
> Pour c), appliquer la règle du produit à $r^{-1}f$. Identifier la combinaison de $Tf$ et $f$ que ce calcul fait apparaître.

#### Solution

**a)** Les dérivées partielles de $r$ sont $x/r$ et $y/r$. Par conséquent,

$$Tr=\frac{x^2+y^2}{r}$$

$$\boxed{Tr=r}$$

**b)** La formule de I.1.c donne

$$\boxed{T(\varphi\circ r)=r\,(\varphi'\circ r)}$$

Appliquée à la fonction $\rho\mapsto\rho^k$ sur $(0,+\infty)$, elle donne pour tout $k\in\mathbb Z$

$$\boxed{T(r^k)=k r^k}$$

La restriction au quadrant ouvert assure $r>0$. Les puissances d’exposant entier négatif sont donc définies sur tout $D$ et l’on peut multiplier une égalité par $r^{-1}$ sans perdre de points du domaine.

**c)** Par la règle du produit et le cas $k=-1$,

$$T(r^{-1}f)=r^{-1}(Tf-f)$$

Comme $r^{-1}$ ne s’annule pas, **$f\in N_1$ équivaut à $r^{-1}f\in N_0$**. D’où

$$\boxed{N_1=\{r\,\varphi(t)\mid \varphi\in\mathcal A\}}$$

> [!METHODE]
> Chercher un facteur qui ramène une équation homogène à une dérivée nulle. Pour comprendre ce facteur ici, on peut penser à une fonction qui varie proportionnellement à la distance à l’origine le long de chaque demi-droite. Le quotient par $r$ conserve alors la valeur lue sur le cercle unité.

### Q4

> [!INDICATION]
> Reprendre l’idée de multiplier par une puissance de $r$ en choisissant l’exposant pour faire apparaître $Tf-kf$.

> [!INDICATION]
> Lorsqu’un exposant est complexe, partir de $e^{\alpha\ln\rho}$ pour dériver. Examiner ensuite le produit par la puissance d’exposant opposé.

#### Solution

**a)** Pour $k\in\mathbb Z$, le produit avec $r^{-k}$ donne

$$T(r^{-k}f)=r^{-k}(Tf-kf)$$

Ainsi $f\in N_k$ équivaut à $r^{-k}f\in N_0$, d’où

$$\boxed{N_k=\{r^k\varphi(t)\mid \varphi\in\mathcal A\}}$$

**b)** Pour $\alpha\in\mathbb C$, la dérivée de $\rho\mapsto e^{\alpha\ln\rho}$ sur $(0,+\infty)$ vaut $\alpha\rho^{\alpha-1}$. On en déduit

$$\boxed{T(r^\alpha)=\alpha r^\alpha}$$

En particulier, $T(r^{-\alpha}f)=r^{-\alpha}(Tf-\alpha f)$. Comme $r^{-\alpha}$ est partout non nul, la caractérisation de $N_0$ donne

$$\boxed{N_\alpha=\{r^\alpha\varphi(t)\mid \varphi\in\mathcal A\}}$$

Pour vérifier directement le sens réciproque, appliquer le produit à $r^\alpha\varphi(t)$. Le terme où $T$ agit sur $\varphi(t)$ s’annule et l’autre terme multiplie la fonction par $\alpha$. La valeur prise sur $r=1$ détermine $\varphi$ puisque $1^\alpha=1$.

> [!PIEGE]
> Dans $e^{\alpha\ln r}$, le logarithme est celui du réel positif $r$. Cette convention définit une fonction lisse même lorsque $\alpha$ est complexe.

## Partie II

**Rappel de cours.** Pour un opérateur linéaire $L$, si $Lf_0=g$, alors l’ensemble des solutions est $f_0+\ker L$. En effet, la différence de deux solutions est dans le noyau, et l’ajout d’un élément du noyau préserve l’équation. Pour construire $f_0$, il est utile de regarder comment $L$ agit sur le second membre.

### Q1

> [!INDICATION]
> Pour a), calculer l’image d’un multiple constant de $g$ par $T-\alpha I$ en exploitant l’appartenance à $N_\beta$.

> [!INDICATION]
> Pour b), garder le même facteur $g$ et remplacer son coefficient constant par une fonction de $r$. Quelle primitive intervient quand seuls les termes dérivés subsistent ?

#### Solution

On écrit $L_\alpha=T-\alpha I$. Par linéarité, une fois connue une solution particulière, toutes les solutions s’obtiennent en lui ajoutant un élément de $N_\alpha$.

**a)** Si $\alpha\ne\beta$, on a $L_\alpha g=(\beta-\alpha)g$. On peut donc prendre $f_0=g/(\beta-\alpha)$, d’où

$$\boxed{f=r^\alpha A(t)+\frac{g}{\beta-\alpha}}$$

**b)** Si $\alpha=\beta$, le produit donne

$$L_\alpha\bigl(g\varphi(r)\bigr)=g\,r\varphi'(r)$$

La contribution où $T$ dérive $g$ est compensée par le terme $-\alpha g\varphi(r)$. On peut alors imposer $r\varphi'(r)=1$ sur tout l’intervalle positif. L’identité s’applique également sur les rayons où $g$ s’annule.

On choisit $\varphi(\rho)=\ln\rho$, qui vérifie $\rho\varphi'(\rho)=1$. On obtient

$$\boxed{f=r^\alpha A(t)+g\ln r}$$

Dans les deux cas, $A\in\mathcal A$ est arbitraire.

> [!METHODE]
> La résonance correspond ici au cas où $g$ est dans le noyau de $L_\alpha$. La multiplication par $s=\ln r$ fait apparaître $g$ à la dérivation, car $Ts=1$. Ce mécanisme sera réutilisé pour les facteurs répétés.

### Q2

> [!INDICATION]
> Récrire les seconds membres à l’aide de $r$ et de $t$. Dans le premier quotient, diviser le numérateur et le dénominateur par $x^2$. Dans le second, isoler le facteur $x^2+y^2$.

> [!INDICATION]
> Identifier l’espace propre auquel chaque second membre appartient, puis le comparer à celui associé à l’opérateur de gauche.

#### Solution

**Première équation.** L’équation $(T-I)f=g_1$ a pour second membre

$$g_1=\frac{x^2+y^2-xy}{x^2+y^2+xy}$$

En divisant le numérateur et le dénominateur par $x^2$, on obtient

$$g_1=\frac{1+t^2-t}{1+t^2+t}$$

Le quotient ainsi obtenu est lisse pour $t>0$, car son dénominateur est strictement positif. Il dépend seulement de $t$, donc $g_1\in N_0$ d’après I.2.

Le cas $\alpha=1$ et $\beta=0$ de II.1.a donne

$$\boxed{f=r A(t)-\frac{1+t^2-t}{1+t^2+t}}$$

**Seconde équation.** L’équation $(T-2I)f=g_2$ a pour second membre

$$g_2=\frac{(x^2+y^2)(x-y)}{x+y}$$

En isolant le facteur $r^2$, on obtient

$$g_2=r^2\,\frac{1-t}{1+t}$$

Le quotient $(1-t)/(1+t)$ est lisse pour $t>0$. La puissance $r^2$ donne au second membre le même exposant que celui de l’équation homogène. On peut vérifier le signe et le coefficient de la solution particulière en calculant

$$(T-2I)(g_2\ln r)=g_2$$

Pour le calcul, $Tg_2=2g_2$ et $T(\ln r)=1$ donnent $T(g_2\ln r)=2g_2\ln r+g_2$.

Il appartient à $N_2$ d’après I.4. Le cas $\alpha=\beta=2$ de II.1.b donne

$$\boxed{f=r^2\left(B(t)+\frac{1-t}{1+t}\ln r\right)}$$

Les fonctions $A$ et $B$ de ces deux solutions générales sont arbitraires dans $\mathcal A$.

### Q3

> [!INDICATION]
> Appliquer $T-\alpha I$ au produit $g\varphi(r)$. Imposer une équation à $\varphi$ pour obtenir le second membre voulu sur tout $D$.

> [!INDICATION]
> Après division de l’équation scalaire par la variable positive, chercher une puissance de cette variable qui transforme le membre de gauche en dérivée d’un produit. Pour b), déterminer une primitive à partir de la dérivée de $\ln r$.

#### Solution

**a)** Puisque $Tg=\beta g$, la règle du produit donne

$$L_\alpha\bigl(g\varphi(r)\bigr)=g\bigl(r\varphi'(r)+(\beta-\alpha)\varphi(r)\bigr)$$

Il suffit donc d’imposer l’équation scalaire

$$\rho\varphi'(\rho)+(\beta-\alpha)\varphi(\rho)=\varphi_0(\rho)$$

Dans une équation normalisée $\varphi'+a\varphi=b$, un facteur intégrant $\mu$ vérifie $\mu'=a\mu$. Ici, le coefficient de $\varphi$ après division par $\rho$ est $(\beta-\alpha)/\rho$. On peut donc prendre $\mu(\rho)=\rho^{\beta-\alpha}$ en utilisant le logarithme réel de $\rho$.

En multipliant l’équation scalaire initiale par $\rho^{\beta-\alpha-1}$, on obtient

$$\frac{\mathrm d}{\mathrm d\rho}\bigl(\rho^{\beta-\alpha}\varphi(\rho)\bigr)=\rho^{\beta-\alpha-1}\varphi_0(\rho)$$

Une intégration de $1$ à $r$ avec $\varphi(1)=0$ fournit une solution particulière. L’intégrande est lisse sur l’intervalle positif. En ajoutant $N_\alpha$, on obtient

$$\boxed{f=r^\alpha A(t)+g\,r^{\alpha-\beta}\int_1^r u^{\beta-\alpha-1}\varphi_0(u)\,\mathrm du}$$

Le choix de $1$ comme borne fixe donne une solution particulière qui s’annule à $r=1$. On peut prendre n’importe quelle borne fixe strictement positive. La différence entre les deux particulières est alors proportionnelle à $g\,r^{\alpha-\beta}$, qui appartient à $N_\alpha$.

**b)** Pour $\beta=\alpha$ et $\varphi_0(\rho)=\ln\rho$, l’intégrale vaut $\frac12(\ln r)^2$. Par conséquent,

$$\boxed{f=r^\alpha A(t)+\frac{g}{2}(\ln r)^2}$$

Dans les deux formules, $A\in\mathcal A$ est arbitraire.

## Partie III

**Rappel de cours.** Une dérivée se prend à variable $t$ fixée. En coordonnées $(s,t)$, intégrer par rapport à $s$ ajoute une constante sur chaque rayon. Cette constante dépend librement de $t$. C’est le même principe que pour une primitive avec paramètre, à ceci près qu’ici la dépendance en $t$ fait partie de l’inconnue.

### Q1

> [!INDICATION]
> Commencer par caractériser $Tf$. Pour en trouver un antécédent, chercher un facteur radial dont la dérivée par $T$ vaut $1$.

#### Solution

On a $Ts=1$ par I.3.b. La condition $T^2f=0$ signifie que $Tf$ appartient à $N_0$, donc s’écrit $B(t)$. Or $T(sB(t))=B(t)$. La différence $f-sB(t)$ appartient ainsi à $N_0$. Réciproquement, chaque fonction de la forme suivante vérifie $T^2 f=0$.

$$\boxed{f=A(t)+sB(t)}$$

Les deux fonctions se lisent sur la section $r=1$. La valeur de $f$ y donne $A(t)$, et celle de $Tf$ donne $B(t)$. En coordonnées $(s,t)$, ce sont la valeur et la pente pour $s=0$.

Ici et dans la question suivante, $A,B\in\mathcal A$ sont arbitraires.

### Q2

> [!INDICATION]
> Suivre le changement d’inconnue proposé dans le sujet. Résoudre $Tu=g$ avant de résoudre $Tf=u$.

> [!INDICATION]
> À chaque résolution du premier ordre, ajouter la solution homogène correspondante et la conserver à l’étape suivante.

#### Solution

Posons $u=Tf$. Puisque $g\in N_0$, on a $T(sg)=g$. Ainsi $Tu=g$ équivaut à

$$u=sg+B(t)$$

Les fonctions $s^2g/2$ et $sB(t)$ ont pour images respectives $sg$ et $B(t)$ par $T$. On ajoute le noyau de $T$ pour obtenir exactement

$$\boxed{f=\frac{s^2}{2}g+sB(t)+A(t)}$$

> [!PIEGE]
> Deux intégrations font apparaître deux fonctions arbitraires. Le premier noyau ajouté, $B(t)$, doit être intégré à la seconde étape, ce qui produit le terme $sB(t)$. Le second noyau donne le terme $A(t)$.

### Q3

> [!INDICATION]
> Écrire l’hypothèse de récurrence pour $Tf$ lorsque $T^{n+1}f=0$. Intégrer ensuite chaque terme dans la variable $s$.

> [!INDICATION]
> Pour vérifier l’indépendance des fonctions arbitraires, examiner les restrictions à $r=1$ des dérivées successives.

#### Solution

Pour $n\ge 1$, montrons par récurrence que

$$\boxed{\ker T^n=\left\{\sum_{j=0}^{n-1}\frac{s^j}{j!}A_j(t)\,\middle|\,A_0,\ldots,A_{n-1}\in\mathcal A\right\}}$$

Le cas $n=1$ est la description de $N_0$. Supposons la formule vraie au rang $n$. Si $T^{n+1}f=0$, alors $Tf\in\ker T^n$, donc

$$Tf=\sum_{j=0}^{n-1}\frac{s^j}{j!}A_{j+1}(t)$$

Comme $Ts=1$ et $T(A_{j+1}(t))=0$, un antécédent est

$$F=\sum_{j=0}^{n-1}\frac{s^{j+1}}{(j+1)!}A_{j+1}(t)$$

La factorielle normalise chaque monôme pour qu’une dérivation par rapport à $s$ fasse descendre son indice d’une unité. Les fonctions en $t$ sont annulées par cette dérivation, puisqu’elles appartiennent à $N_0$.

On obtient $f=F+A_0(t)$, puisque $T(f-F)=0$. Réciproquement, chaque application de $T$ dérive les puissances de $s$ et laisse leurs coefficients en $t$ constants. Ainsi $T^{n+1}$ annule cette somme, ce qui achève la récurrence.

Pour chaque $j$ entre $0$ et $n-1$, la restriction de $T^j f$ à $r=1$, avec $t$ libre, donne $A_j(t)$, où $T^0=I$. Les **$n$ fonctions sont libres et déterminées de façon unique** par $f$.

En coordonnées $(s,t)$, cette normalisation correspond aux coefficients d’un polynôme écrits à partir des dérivées en $s=0$. Après $j$ dérivations, les termes de degré inférieur à $j$ ont disparu, et ceux de degré supérieur s’annulent à $s=0$. Seul le terme de degré $j$ contribue à la valeur lue.

## Partie IV

**Rappel de cours.** Comme les polynômes de $T$ commutent entre eux, on peut résoudre une équation factorisée en deux étapes du premier ordre. Les exposants proviennent des racines du polynôme. Le cas d’une racine répétée se traite en appliquant deux fois le même opérateur décalé.

### Q1

> [!INDICATION]
> Appeler $u$ le résultat de l’application du facteur de droite à $f$. Identifier l’espace propre auquel $u$ appartient.

> [!INDICATION]
> Résoudre ensuite l’équation de premier ordre portant sur $f$ en comparant les deux paramètres.

#### Solution

L’équation $L_\alpha L_\beta f=0$ équivaut à $L_\beta f=u$ pour un certain $u\in N_\alpha$. Écrivons $u=r^\alpha C(t)$ d’après I.4.b.

Si $\alpha\ne\beta$, on résout par II.1.a et on absorbe le coefficient $(\alpha-\beta)^{-1}$ dans la fonction arbitraire $C$.

$$\boxed{f=r^\alpha A(t)+r^\beta B(t)}$$

Si $\alpha=\beta$, on résout par II.1.b et on obtient

$$\boxed{f=r^\alpha\bigl(A(t)+sB(t)\bigr)}$$

Lorsque les exposants coïncident, on peut aussi poser $f=r^\alpha h$. La règle du produit donne

$$L_\alpha(r^\alpha h)=r^\alpha Th$$

En appliquant deux fois cette identité, l’équation se ramène à $T^2h=0$. La partie III explique dès lors la présence d’un polynôme de degré au plus un en $s$.

Les fonctions $A,B\in\mathcal A$ sont arbitraires. Les formules de II.1 valent aussi lorsque $u=0$, et le raisonnement couvre $\alpha=\beta=0$, auquel cas on retrouve III.1.

### Q2

> [!INDICATION]
> Chercher une solution particulière sous la forme $gH(s)$. Suivre dans l’expression obtenue le terme en $H$, puis celui en $H'$ quand le premier disparaît.

> [!INDICATION]
> Choisir le polynôme de plus petit degré permettant de produire le second membre. Distinguer les cas selon le nombre de facteurs $\gamma-\alpha$ et $\gamma-\beta$ qui sont nuls.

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

Lorsque les deux écarts entre $\gamma$ et les racines sont non nuls, un $H$ constant suffit. Dans le cas d’une seule résonance, le coefficient de $H$ s’annule. Il reste dans le terme en $H'$ l’écart entre $\gamma$ et l’autre racine, ce qui fixe le coefficient du polynôme linéaire. En résonance double, seul $H''$ intervient. Le facteur $1/2$ vient des deux dérivations du terme quadratique.

Pour chaque ligne, la solution générale est

$$\boxed{f=f_0+f_{\mathrm h}}$$

Ici $f_{\mathrm h}$ est exactement la famille de IV.1 correspondant à $\alpha,\beta$, y compris lorsque ces deux nombres sont nuls. La construction reste valable aux zéros de $g$ et pour $g=0$.

### Q3

> [!INDICATION]
> Développer $T(Tf)$ en dérivant aussi les coefficients $x$ et $y$. Repérer les termes présents dans l’équation du sujet.

> [!INDICATION]
> Factoriser le polynôme du second degré obtenu. Vérifier pour quelle valeur de $k$ les deux racines se confondent.

#### Solution

En appliquant la règle du produit à $T(Tf)$, on obtient

$$T^2f=Tf+x^2\partial_{xx}f+y^2\partial_{yy}f+2xy\partial_{xy}f$$

Dans le développement, $x\partial_x$ dérive le coefficient $x$ et $y\partial_y$ dérive le coefficient $y$. Ces deux contributions sont $x\partial_x f$ et $y\partial_y f$. Chacun des deux termes croisés provient, lui, de la dérivation de $f$ avec le coefficient de l’autre terme de $T$.

Les deux dérivées croisées coïncident car $f$ est lisse. L’équation donnée équivaut donc à

$$\bigl(T^2-T-kI\bigr)f=0$$

Posons $\Delta=1+4k$. Si $\Delta\ne 0$, choisissons $\delta\in\mathbb C$ tel que $\delta^2=\Delta$. Les racines distinctes de $X^2-X-k$ sont $\lambda_+=(1+\delta)/2$ et $\lambda_-=(1-\delta)/2$. En factorisant par ces racines et en appliquant IV.1, on obtient

$$\boxed{f=r^{\lambda_+}A(t)+r^{\lambda_-}B(t)}$$

Si $\Delta=0$, soit $k=-1/4$, le polynôme a pour racine double $1/2$. IV.1 donne

$$\boxed{f=r^{1/2}\bigl(A(t)+sB(t)\bigr)}$$

> [!METHODE]
> Après passage à $s$, le polynôme en $T$ devient un polynôme en la dérivation à coefficients constants. Une racine simple produit un facteur exponentiel en $s$. Une racine double produit le même facteur exponentiel multiplié par une fonction affine en $s$. Dans ce changement de variable, le signe choisi pour $\delta$ dans le cas distinct ne fait qu’échanger les deux racines et les deux fonctions arbitraires.

Dans les deux cas, $A,B\in\mathcal A$ sont arbitraires.

## Bilan

La méthode se retient en trois étapes.

- Utiliser l’invariance de $t=y/x$ le long des demi-droites et passer de $r$ à $s=\ln r$. L’opérateur devient la dérivation en $s$ et chaque constante d’intégration est une fonction lisse de $t$.
- Pour un premier ordre avec second membre, ajouter la solution homogène à une particulière. En II.3, le facteur intégrant transforme une combinaison de $\varphi$ et de $\varphi'$ en dérivée d’un produit. Le même procédé s’applique à toute équation linéaire du premier ordre sur un intervalle où son coefficient dominant ne s’annule pas.
- Pour un polynôme en $T$, factoriser puis relever la multiplicité des racines. Dans IV.2, chaque facteur résonant oblige à augmenter le degré du polynôme en $s$ utilisé pour la particulière. Dans IV.3, commencer par développer $T^2$ pour retrouver le terme du premier ordre issu de la dérivation des coefficients.

Pour retravailler les étapes les plus transférables, refaire I.2.c en justifiant la liberté de $t$, II.3.a en retrouvant le facteur intégrant et IV.2 en vérifiant les quatre particulières par substitution. Revoir au besoin la dérivation de fonctions composées, la primitive avec paramètre et la factorisation d’un polynôme complexe de degré deux.

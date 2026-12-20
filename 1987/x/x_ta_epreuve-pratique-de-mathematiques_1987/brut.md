# X TA — Épreuve pratique de mathématiques 1987 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/46332d5f37a200ea5ec55827ac93262ebd37d65a#diff-cd37368ffc10da55e64f3b9c1d12fdcf6c8fb440fdb2700d21fde0221d71e0fd) |

## Présentation du sujet

Cette épreuve de deux heures étudie la fonction $f(x)=\arcsin(x)/x^2$. Les sept questions vont de l'étude des variations et de la convexité au tracé, à l'approximation du minimum de la branche positive par deux méthodes itératives et au calcul d'une intégrale. Le sujet autorise les tables et instruments de calcul et demande de justifier les précisions obtenues. Les angles sont exprimés en radians. Les valeurs numériques sont obtenues par calcul décimal local à partir des séries explicitées.

### Q1

#### Solution

Le domaine de définition est $[-1,0[\,\cup\,]0,1]$. Sur $]-1,0[\,\cup\,]0,1[$, le produit de $x^{-2}$ par $\arcsin x$ est dérivable et

$$\boxed{f'(x)=\frac{1}{x^2\sqrt{1-x^2}}-\frac{2\arcsin x}{x^3}}$$

La dérivée tend vers $+\infty$ en $1^-$ et en $-1^+$, car le premier terme diverge et le second reste borné. Le théorème des accroissements finis donne la même limite pour les pentes des sécantes menées aux extrémités. **Le domaine de dérivabilité est donc $]-1,0[\,\cup\,]0,1[$.**

### Q2

#### Solution

**a)** Sur $]0,1[$, la formule de Q1 donne

$$g(x)=\frac{x}{\sqrt{1-x^2}}-2\arcsin x$$

Cette expression vaut $0$ en $0$ et prolonge $g$ continûment. Pour $0<x<1$,

$$g'(x)=\frac{2x^2-1}{(1-x^2)^{3/2}}$$

En dérivant, $x(1-x^2)^{-1/2}$ a pour dérivée $(1-x^2)^{-3/2}$ et $-2\arcsin x$ a pour dérivée $-2(1-x^2)^{-1/2}$ ; au dénominateur commun $(1-x^2)^{3/2}$, le numérateur vaut $1-2(1-x^2)=2x^2-1$.

En posant $c=\sqrt{2}/2$, on obtient que $g$ décroît strictement sur $[0,c]$ et croît strictement sur $[c,1[$. Son minimum vaut $1-\pi/2$ et sa limite en $1^-$ vaut $+\infty$.

**b)** Comme $g(0)=0$, la stricte décroissance donne $g(x)<0$ sur $]0,c]$. La continuité et la stricte croissance de $g$ sur $[c,1[$ donnent exactement un zéro sur cet intervalle. Sur $]0,1[$, $x^3$ étant strictement positif, c'est aussi l'unique zéro de $f'$.

$$\boxed{\alpha\in\left]\frac{\sqrt{2}}{2},1\right[}$$

**c)** Sur $]0,1[$, $f'$ est négative avant $\alpha$ et positive après. La fonction $f$ est impaire, sa dérivée est paire et $f(x)\sim 1/x$ en $0$. On en déduit le tableau suivant.

| Intervalle parcouru de gauche à droite | Variation de $f$ |
| --- | --- |
| $[-1,-\alpha]$ | $-\pi/2$ ↗ $-f(\alpha)$ |
| $[-\alpha,0[$ | $-f(\alpha)$ ↘ $-\infty$ |
| $]0,\alpha]$ | $+\infty$ ↘ $f(\alpha)$ |
| $[\alpha,1]$ | $f(\alpha)$ ↗ $\pi/2$ |

### Q3

#### Solution

**a)** Les deux facteurs de $f$ sont de classe $\mathcal C^2$ sur $]0,1[$. En dérivant Q1, on obtient

$$\boxed{f''(x)=\frac{1}{x(1-x^2)^{3/2}}-\frac{4}{x^3\sqrt{1-x^2}}+\frac{6\arcsin x}{x^4}}$$

**b)** Sur $]0,1[$,

$$h(x)=\frac{x^3}{(1-x^2)^{3/2}}-\frac{4x}{\sqrt{1-x^2}}+6\arcsin x$$

Cette expression est continue en $0$ et y vaut $0$. En dérivant, le premier terme donne $3x^2(1-x^2)^{-5/2}$, le deuxième $-4(1-x^2)^{-3/2}$ et le troisième $6(1-x^2)^{-1/2}$ ; au dénominateur commun $(1-x^2)^{5/2}$, le numérateur vaut $3x^2-4(1-x^2)+6(1-x^2)^2=6x^4-5x^2+2$, d'où :

$$h'(x)=\frac{6x^4-5x^2+2}{(1-x^2)^{5/2}}$$

Le trinôme $6X^2-5X+2$ est strictement positif, puisque son coefficient dominant est positif et son discriminant vaut $-23$. En $1^-$, le terme de dénominateur $(1-x^2)^{3/2}$ domine, donc $h$ tend vers $+\infty$. **La fonction $h$ croît strictement de $0$ à $+\infty$.** Ainsi $f''>0$ sur $]0,1[$. Par imparité de $f''$, $f$ est strictement convexe à droite de $0$ et strictement concave à gauche.

### Q4

#### Solution

**a)** Pour $0<y<\pi/2$, la substitution $x=\sin y$ donne

$$g(\sin y)=\tan y-2y$$

La bijection de $]0,\pi/2[$ sur $]0,1[$ et Q2 montrent que **$\beta=\arcsin\alpha$ est l'unique solution de $\tan y=2y$ sur $]0,\pi/2[$.** En posant $\varphi(t)=t-\arctan(2t)$, on trouve $-0{,}011<\varphi(1{,}15)<-0{,}010$ et $0{,}023<\varphi(1{,}2)<0{,}025$, par le calcul décrit en c).

$$\beta\in\left]1{,}15\,;1{,}2\right[$$

**La valeur $1{,}2$ approche donc $\beta$ à $10^{-1}$ près.**

**b)** Soit $S(u)=\tfrac12\tan u$. Au point fixe, la dérivée vaut

$$S'(\beta)=\frac{1+4\beta^2}{2}$$

Elle est supérieure à $1$. Le point fixe est répulsif et la simple proximité de $u_0$ avec $\beta$ ne suffit pas à faire converger l'itération vers $\beta$. En particulier, si $0<u_0<\beta$, alors $0<S(u)<u$ sur $]0,\beta[$ d'après le signe de $g(\sin u)$. La suite décroît alors vers $0$, seul point fixe possible entre $0$ et $u_0$. Si $\beta<u_0<\pi/2$, alors $S(u)>u$ sur $]\beta,\pi/2[$ : la suite croît et s'éloigne de $\beta$. Elle ne peut converger ni vers un point fixe supérieur à $\beta$ (il n'y en a pas dans $]\beta,\pi/2[$), ni vers $\pi/2$, où $S$ tend vers $+\infty$ : elle quitte donc $]\beta,\pi/2[$, et la méthode ne donne pas $\beta$.

**c)** Posons $T(t)=\arctan(2t)$. Comme $T$ est croissante, $T(\beta)=\beta$ et $T(2)<\pi/2<2$, l'intervalle $[\beta,2]$ est stable et contient $v_0$. Pour $t\in[1{,}15\,;2]$,

$$T'(t)=\frac{2}{1+4t^2}$$

Cette dérivée est positive et majorée par $1/3$. Les accroissements finis, appliqués à $v_n$ et $\beta$, donnent par récurrence

$$\boxed{|v_n-\beta|\le \left(\frac13\right)^n |v_0-\beta|}$$

La suite converge donc vers $\beta$ et **$k=1/3$** convient. Puisque $|v_0-\beta|<0{,}85$, **$N=17$** convient, car

$$\frac{0{,}85}{3^{17}}<6{,}59\times10^{-9}$$

Pour les calculs de a) et c), on utilise

$$T(t)=\frac{\pi}{2}-\arctan\left(\frac{1}{2t}\right)$$

La somme des 24 premiers termes de la série alternée de $\arctan z$ a un reste majoré par $2^{-49}/49$ pour $0\le z\le 1/2$. Avec $\pi$ à $10^{-16}$ près et un arrondi à $10^{-12}$ à chaque itération, l'erreur locale est inférieure à $10^{-12}$. La contraction la propage en une erreur totale inférieure à $1{,}5\times10^{-12}$. On obtient notamment les valeurs suivantes, arrondies à douze décimales.

| $n$ | Valeur calculée de $v_n$ |
| ---: | ---: |
| 1 | $1{,}325817663668$ |
| 2 | $1{,}210163276316$ |
| 16 | $1{,}165561188557$ |
| 17 | $1{,}165561186248$ |

Ainsi **$b=1{,}165561186248$** approche $\beta$ avec une erreur absolue inférieure à $6{,}6\times10^{-9}$.

**d)** On utilise $A(y)=\sin y$ et $M(y)=y/\sin^2 y$, de sorte que $\alpha=A(\beta)$ et $f(\alpha)=M(\beta)$. Sur $[1{,}15\,;1{,}2]$, on a $\sin y>0{,}90$ et $0<\cos y<0{,}41$. L'erreur sur $A(b)$ est donc inférieure à $0{,}41\lvert b-\beta\rvert$. Pour le minimum, $M'(\beta)=0$ par $\tan\beta=2\beta$ et

$$M''(y)=-\frac{4\cos y}{\sin^3 y}+\frac{2y}{\sin^2 y}+\frac{6y\cos^2 y}{\sin^4 y}$$

Les bornes précédentes donnent $|M''|<20$. Taylor donne alors $|M(b)-M(\beta)|<10|b-\beta|^2$. L'évaluation de $\sin b$ par les douze premiers termes de sa série alternée (reste inférieur à $10^{-20}$) donne $A(b)\simeq0{,}919009721971$ et $M(b)\simeq1{,}3800501396893$, à moins de $10^{-12}$ et $10^{-13}$ respectivement avant l'arrondi final. En comptant ce dernier,

$$\boxed{\alpha\simeq0{,}919009722}$$

$$\boxed{f(\alpha)\simeq1{,}380050139689}$$

Les erreurs absolues sont inférieures respectivement à **$3{,}3\times10^{-9}$** et **$6\times10^{-13}$**.

### Q5

#### Solution

Prendre **10 cm pour une unité sur chaque axe**. La branche positive part vers $+\infty$ le long de l'asymptote $x=0$. Elle descend, en restant strictement convexe, jusqu'au minimum $M$ d'abscisse $0{,}91901$ et d'ordonnée $1{,}38005$, où la tangente est horizontale. Elle remonte ensuite vers le point inclus $A$ de coordonnées $(1\,;\pi/2)$, où la tangente est verticale. Les ordonnées suivantes sont arrondies à quatre décimales.

| $x$ | $0{,}30$ | $0{,}40$ | $0{,}50$ | $0{,}60$ | $0{,}75$ | $0{,}85$ | $0{,}90$ | $0{,}95$ | $0{,}98$ | $0{,}99$ | $1$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $f(x)$ | $3{,}3855$ | $2{,}5720$ | $2{,}0944$ | $1{,}7875$ | $1{,}5077$ | $1{,}4062$ | $1{,}3824$ | $1{,}3886$ | $1{,}4270$ | $1{,}4583$ | $1{,}5708$ |

Vue d'ensemble. Le trait vertical figure l'axe des ordonnées et l'asymptote. Les marques `a` et `m` sont les symétriques de `A` et `M`. Les flèches indiquent les branches qui se prolongent hors du cadre.

```text
 3,25                               │        ↑
                                    │         ·
                                    │          ·
                                    │           ·
                                    │             ·
    2                               │              ·
                                    │                 ·
                                    │                    ·  ·  M  A
                                    │
                                    │
                                    │
                                    │
                                    │
    0 ──────────────────────────────┼──────────────────────────────
                                    │
                                    │
                                    │
                                    │
                                    │
      a  m  ·  ·                    │
               ·  ·                 │
   -2             ·  ·              │
                     ·  ·           │
                        ·           │
                        ·           │
                        ·  ·        │
-3,25                      ↓        │
      -1                            0                             1
```

Croquis au voisinage du minimum. Les colonnes vont de $0{,}700$ à $1{,}000$ par pas de $0{,}025$ et les rangées ont le même pas en ordonnée.

```text
1,600 │
1,575 │·                                   A
1,550 │·  ·                                ·
1,525 │   ·  ·                             ·
1,500 │      ·  ·                          ·
1,475 │         ·                          ·
1,450 │         ·  ·                    ·  ·
1,425 │            ·  ·  ·              ·
1,400 │                  ·  ·        ·  ·
1,375 │                     ·  ·  M  ·
1,350 │
      └─────────────────────────────────────
       0,700                            1,000
```

La symétrie centrale de centre $O$ donne toute la branche négative, y compris son maximum et sa tangente verticale en $x=-1$.

### Q6

#### Solution

**a)** Pour $t\ge0$, on dérive $\varphi(t)=t-\arctan(2t)$.

$$\varphi'(t)=\frac{4t^2-1}{1+4t^2}$$

$$\varphi''(t)=\frac{16t}{(1+4t^2)^2}$$

La courbe part de $(0\,;0)$ avec une pente de $-1$. Elle décroît jusqu'au minimum d'abscisse $1/2$ et d'ordonnée $1/2-\pi/4$, puis croît vers $+\infty$ en recoupant l'axe horizontal en $\beta$. Elle est strictement convexe sur $[0,+\infty[$. Pour $t>0$,

$$\varphi(t)-\left(t-\frac{\pi}{2}\right)=\arctan\left(\frac{1}{2t}\right)$$

La droite d'équation $y=t-\pi/2$ est donc une asymptote oblique, approchée par au-dessus.

**b)** Comme $\varphi'(t)\ge3/5$ pour $t\ge1$, la fonction de Newton est bien définie sur $[1,+\infty[$.

$$\psi(t)=t-\frac{\varphi(t)}{\varphi'(t)}$$

Pour $t\ge\beta$, la convexité permet d'évaluer la tangente en $t$ à l'abscisse $\beta$.

$$0\ge \varphi(t)+\varphi'(t)(\beta-t)$$

En divisant l'inégalité réarrangée par $\varphi'(t)>0$, on obtient **$\psi(t)\ge\beta$**. L'inégalité est stricte si $t>\beta$ et $\psi(\beta)=\beta$.

**c)** Pour $t>\beta$, on a $\varphi(t)>0$, donc $\psi(t)<t$. Partant de $w_0=1{,}2>\beta$, on obtient

$$w_{n+1}\in\left]\beta,w_n\right[$$

La suite a une limite $\ell\ge\beta$. Par continuité, $\psi(\ell)=\ell$, d'où $\varphi(\ell)=0$. **La suite décroît vers $\beta$.**

**d)** Sur $[1{,}15\,;1{,}2]$, les expressions de a) donnent $\varphi'\ge0{,}6$ et $\varphi''<0{,}77$. Avec $|\varphi|<0{,}025$ d'après a) et Q4a, elles donnent aussi $|\psi'|<1/4$.

$$\psi'(t)=\frac{\varphi(t)\varphi''(t)}{\varphi'(t)^2}$$

En évaluant l'arctangente comme en Q4c et en arrondissant chaque résultat à $10^{-12}$, l'erreur locale est inférieure à $10^{-12}$. Les valeurs suivantes de $w_n$ ont donc une erreur inférieure à $2\times10^{-12}$. Le test est évalué par la même série, avec $|\varphi'|\le1$ pour tenir compte de l'erreur sur l'argument.

| $n$ | Valeur calculée de $w_n$ | Encadrement de $\varphi(w_n-10^{-8})$ |
| ---: | ---: | --- |
| 1 | $1{,}165923361337$ | entre $2{,}49\times10^{-4}$ et $2{,}50\times10^{-4}$ |
| 2 | $1{,}165561228047$ | entre $2{,}26\times10^{-8}$ et $2{,}27\times10^{-8}$ |
| 3 | $1{,}165561185207$ | entre $-6{,}90\times10^{-9}$ et $-6{,}88\times10^{-9}$ |

Tous les $w_n-10^{-8}$ sont dans l'intervalle où $\varphi$ est croissante. Le test, positif au rang 2, est négatif à partir de **$n=3$** par décroissance de $w_n$. Il donne $w_3-10^{-8}<\beta<w_3$. Comme $1{,}16556118520$ appartient aussi à cet intervalle d'après l'encadrement de $w_3$, **$1{,}16556118520$ approche $\beta$ à $10^{-8}$ près.**

### Q7

#### Solution

**a)** Dans $I=\int_\alpha^1 f(t)\,dt$, le changement de variable $t=\sin y$ donne

$$I=\int_{\beta}^{\pi/2} y\frac{\cos y}{\sin^2 y}\,dy$$

On intègre par parties en utilisant la primitive $-1/\sin y$ du facteur qui multiplie $y$.

$$I=\left[-\frac{y}{\sin y}\right]_{\beta}^{\pi/2}+\int_{\beta}^{\pi/2}\frac{dy}{\sin y}$$

Comme $\ln\tan(y/2)$ est une primitive de $1/\sin y$, on obtient

$$\boxed{I=\frac{\beta}{\sin\beta}-\frac{\pi}{2}-\ln\tan\left(\frac{\beta}{2}\right)}$$

**b)** Soit $J(y)=y/\sin y-\pi/2-\ln\tan(y/2)$. Sur $[1{,}15\,;1{,}2]$,

$$J'(y)=-\frac{y\cos y}{\sin^2 y}$$

On en déduit $|J'(y)|<1$. En remplaçant $\beta$ par l'approximation de Q6d, l'erreur introduite est donc inférieure à $10^{-8}$. On calcule le logarithme sous la forme $\ln q$ avec $q=(1+\cos y)/\sin y$ : comme $\tan(y/2)=\sin y/(1+\cos y)=1/q$, on a $-\ln\tan(y/2)=\ln q$. Sur $[1{,}15\,;1{,}2]$, $1{,}46<q<1{,}55$ ; si $r=(q-1)/(q+1)$, alors $|r|<0{,}22<1/4$. Les onze premiers termes de $2\sum_{j\ge0}r^{2j+1}/(2j+1)$ donnent $\ln q$ avec un reste inférieur à $2\times10^{-15}$. Les séries alternées du sinus et du cosinus à douze termes donnent chacune un reste inférieur à $10^{-20}$ sur l'intervalle considéré. On obtient $J(1{,}16556118520)\simeq0{,}114287529659$. Après arrondi,

$$\boxed{I\simeq0{,}11428753}$$

L'erreur absolue est inférieure à $1{,}1\times10^{-8}$, donc la précision de $10^{-7}$ est atteinte.

## Bilan

Le minimum de la branche positive se situe en $\alpha\simeq0{,}919009722$. L'itération contractante fournit la précision $10^{-8}$ sur l'angle $\beta$ au plus tard au rang 17 avec la borne choisie. Le test de signe la certifie au rang 3 pour Newton. L'intégrale, ramenée à une expression en $\beta$ par changement de variable et intégration par parties, vaut environ $0{,}11428753$.

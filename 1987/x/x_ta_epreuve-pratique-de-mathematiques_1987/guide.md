# X TA — Épreuve pratique de mathématiques 1987 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/46332d5f37a200ea5ec55827ac93262ebd37d65a#diff-ac5ac7ecfe05d430508bcf8c6d8ec41d9f785e64f4ccbf9eacf9f342315aae6d) |

## Présentation du sujet

L'épreuve dure deux heures. Les tables et instruments de calcul sont autorisés. Les valeurs numériques sont obtenues par calcul décimal local à partir des séries explicitées. Les angles sont exprimés en radians. Chaque précision est justifiée par un encadrement ou par une majoration d'erreur.

Les sept questions portent sur la fonction $f(x)=\arcsin(x)/x^2$. Q1 à Q3 établissent ses variations et sa convexité. Q4 ramène son minimum à la résolution d'une équation trigonométrique et compare deux écritures du point fixe. Q5 utilise les résultats qualitatifs et numériques pour tracer la courbe. Q6 résout la même équation par Newton, puis Q7 transforme une intégrale de $f$ en une expression qui ne dépend que du zéro déjà approché.

Les dérivations de Q1 à Q3, le tracé de Q5 et le changement de variable de Q7a sont accessibles avec les résultats symboliques. Pour garder du temps aux justifications numériques, on peut préparer les tableaux de Q4 et Q6 avec quelques chiffres de garde et écrire les bornes d'erreur avant d'arrondir les valeurs finales.

### Q1

> [!INDICATION]
> Utiliser la dérivée de l'arcsinus et la règle du produit. Aux bornes du domaine, s'intéresser aux pentes des sécantes qui aboutissent à ces bornes.

#### Solution

Le domaine de définition est $[-1,0[\,\cup\,]0,1]$. Sur $]-1,0[\,\cup\,]0,1[$, le produit de $x^{-2}$ par $\arcsin x$ est dérivable et

$$\boxed{f'(x)=\frac{1}{x^2\sqrt{1-x^2}}-\frac{2\arcsin x}{x^3}}$$

**Rappel de cours.** Sur $]-1,1[$, l'arcsinus est la réciproque du sinus restreint à $[-\pi/2,\pi/2]$. Sa dérivée s'obtient en inversant le cosinus au point correspondant. Le cosinus y est positif et vaut $\sqrt{1-x^2}$. Le second terme de $f'$ vient de la dérivation de $x^{-2}$.

La dérivée tend vers $+\infty$ en $1^-$ et en $-1^+$, car le premier terme diverge et le second reste borné. Le théorème des accroissements finis donne la même limite pour les pentes des sécantes menées aux extrémités. **Le domaine de dérivabilité est donc $]-1,0[\,\cup\,]0,1[$.**

> [!METHODE]
> Quand une fonction est continue jusqu'à une extrémité, le théorème des accroissements finis relie la pente d'une sécante issue de l'extrémité à la dérivée en un point intérieur. Ici, lorsque la sécante se resserre, le point intérieur se rapproche de l'extrémité et la pente tend vers l'infini. Cela justifie les tangentes verticales, qui serviront au tracé.

### Q2

> [!INDICATION]
> Réécrire $g$ à partir de Q1 et réduire la dérivée au même dénominateur. Chercher ensuite les changements de signe de son numérateur.

> [!INDICATION]
> Une fois les variations de $g$ connues, partir de $g(0)$ et examiner ce qui se passe en $1^-$. Pour compléter la branche négative de $f$, examiner la parité de $f$ et de $f'$.

#### Solution

**a)** Sur $]0,1[$, la formule de Q1 donne

$$g(x)=\frac{x}{\sqrt{1-x^2}}-2\arcsin x$$

Cette expression vaut $0$ en $0$ et prolonge $g$ continûment. Pour $0<x<1$,

$$g'(x)=\frac{2x^2-1}{(1-x^2)^{3/2}}$$

En effet, la dérivée de $x(1-x^2)^{-1/2}$ vaut $(1-x^2)^{-3/2}$ après simplification, tandis que la dérivée de $-2\arcsin x$ vaut $-2(1-x^2)^{-1/2}$. Le dénominateur commun est positif.

En posant $c=\sqrt{2}/2$, on obtient que $g$ décroît strictement sur $[0,c]$ et croît strictement sur $[c,1[$. Son minimum vaut $1-\pi/2$ et sa limite en $1^-$ vaut $+\infty$.

**b)** Comme $g(0)=0$, la stricte décroissance donne $g(x)<0$ sur $]0,c]$. La continuité et la stricte croissance de $g$ sur $[c,1[$ donnent exactement un zéro sur cet intervalle. Sur $]0,1[$, $x^3$ étant strictement positif, c'est aussi l'unique zéro de $f'$.

$$\boxed{\alpha\in\left]\frac{\sqrt{2}}{2},1\right[}$$

**Rappel de cours.** Le théorème des valeurs intermédiaires fournit l'existence à partir de deux valeurs de signes opposés. Ici on prend $c$, où $g$ est négative, puis un point assez proche de $1$ où $g$ est positive. La stricte monotonie sur cet intervalle fournit l'unicité, tandis que le signe sur $]0,c]$ écarte les autres zéros positifs.

**c)** Sur $]0,1[$, $f'$ est négative avant $\alpha$ et positive après. La fonction $f$ est impaire, sa dérivée est paire et $f(x)\sim 1/x$ en $0$. On en déduit le tableau suivant.

| Intervalle parcouru de gauche à droite | Variation de $f$ |
| --- | --- |
| $[-1,-\alpha]$ | $-\pi/2$ ↗ $-f(\alpha)$ |
| $[-\alpha,0[$ | $-f(\alpha)$ ↘ $-\infty$ |
| $]0,\alpha]$ | $+\infty$ ↘ $f(\alpha)$ |
| $[\alpha,1]$ | $f(\alpha)$ ↗ $\pi/2$ |

Pour les limites à l'origine, on utilise la dérivabilité de l'arcsinus en $0$, où sa dérivée vaut $1$. Ainsi $\arcsin x/x$ tend vers $1$. Ce quotient, multiplié par $1/x$, donne les limites opposées des deux branches.

### Q3

> [!INDICATION]
> Après avoir dérivé $f'$, multiplier par $x^4$ avant d'étudier le signe.

> [!INDICATION]
> Dans le numérateur de $h'$, regrouper les puissances de $x$ en un trinôme en $x^2$.

#### Solution

**a)** Les deux facteurs de $f$ sont de classe $\mathcal C^2$ sur $]0,1[$. En dérivant Q1, on obtient

$$\boxed{f''(x)=\frac{1}{x(1-x^2)^{3/2}}-\frac{4}{x^3\sqrt{1-x^2}}+\frac{6\arcsin x}{x^4}}$$

**b)** Sur $]0,1[$,

$$h(x)=\frac{x^3}{(1-x^2)^{3/2}}-\frac{4x}{\sqrt{1-x^2}}+6\arcsin x$$

Cette expression est continue en $0$ et y vaut $0$. En dérivant et en réduisant au même dénominateur, on trouve

$$h'(x)=\frac{6x^4-5x^2+2}{(1-x^2)^{5/2}}$$

Le premier terme de $h$ donne $3x^2/(1-x^2)^{5/2}$ après dérivation. Les deux autres donnent respectivement $-4/(1-x^2)^{3/2}$ et $6/(1-x^2)^{1/2}$. On peut aussi lire le signe directement en écrivant

$$6x^4-5x^2+2=6\left(x^2-\frac{5}{12}\right)^2+\frac{23}{24}$$

Le trinôme $6X^2-5X+2$ est strictement positif, puisque son coefficient dominant est positif et son discriminant vaut $-23$. En $1^-$, le terme de dénominateur $(1-x^2)^{3/2}$ domine, donc $h$ tend vers $+\infty$. **La fonction $h$ croît strictement de $0$ à $+\infty$.** Ainsi $f''>0$ sur $]0,1[$. Par imparité de $f''$, $f$ est strictement convexe à droite de $0$ et strictement concave à gauche.

> [!METHODE]
> Une dérivée seconde positive implique que la pente des tangentes croît. Ici, le signe de $f''$ se lit d'abord sur $h$, puisque le facteur $x^4$ est positif. Sur la branche gauche, l'imparité de $f''$ se déduit en dérivant la relation de parité de $f'$.

### Q4

> [!INDICATION]
> Dans l'équation $g(x)=0$, poser $x=\sin y$. Pour l'encadrement grossier, comparer $y$ et $\arctan(2y)$ à deux abscisses commodes.

> [!INDICATION]
> Pour les deux itérations, étudier la dérivée de l'application au point fixe et chercher un intervalle stable qui contienne le terme initial de la méthode convergente. Appliquer ensuite les accroissements finis à la distance au point fixe.

> [!INDICATION]
> Pour propager l'erreur sur l'angle, exprimer séparément l'abscisse et la hauteur du minimum en fonction de cet angle. Utiliser la condition d'extremum pour la hauteur.

#### Solution

**a)** Pour $0<y<\pi/2$, la substitution $x=\sin y$ donne

$$g(\sin y)=\tan y-2y$$

Dans ce calcul, $\arcsin(\sin y)=y$ sur l'intervalle choisi. La racine $\sqrt{1-\sin^2 y}$ y vaut $\cos y$ parce que le cosinus est positif. L'équation en tangente et celle qui utilise l'arctangente sont équivalentes sur cet intervalle.

La bijection de $]0,\pi/2[$ sur $]0,1[$ et Q2 montrent que **$\beta=\arcsin\alpha$ est l'unique solution de $\tan y=2y$ sur $]0,\pi/2[$.** En posant $\varphi(t)=t-\arctan(2t)$, on trouve $-0{,}011<\varphi(1{,}15)<-0{,}010$ et $0{,}023<\varphi(1{,}2)<0{,}025$, par le calcul décrit en c).

$$\beta\in\left]1{,}15\,;1{,}2\right[$$

**La valeur $1{,}2$ approche donc $\beta$ à $10^{-1}$ près.**

**b)** Soit $S(u)=\tfrac12\tan u$. Au point fixe, la dérivée vaut

$$S'(\beta)=\frac{1+4\beta^2}{2}$$

Elle est supérieure à $1$. Le point fixe est répulsif et la simple proximité de $u_0$ avec $\beta$ ne suffit pas à faire converger l'itération vers $\beta$. En particulier, si $0<u_0<\beta$, alors $0<S(u)<u$ sur $]0,\beta[$ d'après le signe de $g(\sin u)$. La suite décroît alors vers $0$, seul point fixe possible entre $0$ et $u_0$.

Si $\beta<u_0<\pi/2$, alors $S(u)>u$ tant que $u$ reste dans $]\beta,\pi/2[$. Les itérés doivent quitter cet intervalle en un nombre fini d'étapes. En effet, s'ils y restaient, ils tendraient vers une limite intérieure supérieure à $\beta$, qui serait un autre point fixe, ou vers $\pi/2$, où $S$ tend vers l'infini. Seul le départ exact $u_0=\beta$ donne d'emblée la suite constante souhaitée.

> [!METHODE]
> Une équation peut admettre plusieurs écritures de point fixe. La pente en valeur absolue donne une première indication sur leur comportement local. Ici, les deux applications ont des pentes réciproques en $\beta$, parce que la seconde écriture $t\mapsto\arctan(2t)$ est la réciproque de $S$ : $S(\arctan(2t))=t$.

**c)** Posons $T(t)=\arctan(2t)$. Comme $T$ est croissante, $T(\beta)=\beta$ et $T(2)<\pi/2<2$, l'intervalle $[\beta,2]$ est stable et contient $v_0$. Pour $t\in[1{,}15\,;2]$,

$$T'(t)=\frac{2}{1+4t^2}$$

Cette dérivée est positive et majorée par $1/3$. Les accroissements finis, appliqués à $v_n$ et $\beta$, donnent par récurrence

$$\boxed{|v_n-\beta|\le \left(\frac13\right)^n |v_0-\beta|}$$

**Rappel de cours.** L'intervalle stable garantit que les deux arguments restent dans la zone où la dérivée est contrôlée. À chaque étape, les accroissements finis donnent $|v_{n+1}-\beta|\le k|v_n-\beta|$. Le facteur $k$ se multiplie à chaque étape. La borne obtenue est valable pour tous les indices et fournit un nombre d'itérations garanti.

La suite converge donc vers $\beta$ et **$k=1/3$** convient. Puisque $|v_0-\beta|<0{,}85$, **$N=17$** convient, car

$$\frac{0{,}85}{3^{17}}<6{,}59\times10^{-9}$$

Pour les calculs de a) et c), on utilise

$$T(t)=\frac{\pi}{2}-\arctan\left(\frac{1}{2t}\right)$$

La somme des 24 premiers termes de la série alternée de $\arctan z$ a un reste majoré par $2^{-49}/49$ pour $0\le z\le 1/2$. Avec $\pi$ à $10^{-16}$ près et un arrondi à $10^{-12}$ à chaque itération, l'erreur locale est inférieure à $10^{-12}$. La contraction la propage en une erreur totale inférieure à $1{,}5\times10^{-12}$.

La somme utilisée est

$$\arctan z=\sum_{j=0}^{23}\frac{(-1)^j z^{2j+1}}{2j+1}+R_{24}(z)$$

Le premier terme omis majore $|R_{24}|$ en valeur absolue. La borne sur $\pi$ peut s'obtenir par la même série avec l'identité de Machin ci-dessous, issue des formules d'addition de la tangente.

$$\frac{\pi}{4}=4\arctan\left(\frac15\right)-\arctan\left(\frac1{239}\right)$$

Si $\widetilde v_n$ désigne l'itéré calculé, la distance $E_n=|\widetilde v_n-v_n|$ vérifie

$$E_{n+1}\le \frac{E_n}{3}+10^{-12}$$

Avec $E_0=0$, la somme géométrique borne l'erreur totale. L'erreur sur le nombre affiché pour $\beta$ tient ainsi compte à la fois des arrondis et de la distance entre l'itéré exact $v_{17}$ et le point fixe. On obtient notamment les valeurs suivantes, arrondies à douze décimales.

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

> [!METHODE]
> La hauteur du minimum est particulièrement peu sensible à une petite erreur sur l'angle. La dérivée de $M$ s'annule à l'angle exact, donc l'erreur avant l'arrondi est quadratique. En revanche, le sinus a une dérivée non nulle au même angle, et on lui applique la majoration linéaire des accroissements finis.

Pour retrouver l'annulation directement, on peut dériver sous la forme

$$M'(y)=\frac{\sin y-2y\cos y}{\sin^3 y}$$

L'erreur quadratique est inférieure à $4{,}4\times10^{-16}$ avec la borne obtenue en c). Les derniers chiffres affichés pour la hauteur dépendent donc surtout de l'évaluation numérique et de son arrondi.

### Q5

> [!INDICATION]
> Placer l'asymptote et les points à tangente remarquable. Les signes de $f'$ et $f''$ donnent le sens de parcours et la courbure entre les points.

> [!INDICATION]
> Resserrer les abscisses des points de tracé près de $1$. Une seule branche suffit pour construire l'autre à l'échelle demandée.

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

Avec l'unité graphique demandée, le minimum se place à environ $9{,}19$ cm à droite de l'origine, à une hauteur de $13{,}80$ cm. L'extrémité droite est à $10$ cm de l'axe vertical et à une hauteur proche de $15{,}71$ cm. Entre ces deux repères, laisser la pente monter de $0$ à $+\infty$. Prolonger aussi la partie décroissante vers le haut en la rapprochant de l'axe vertical, conformément à $f(x)\sim 1/x$ pour $x>0$ près de $0$.

> [!PIEGE]
> Une tangente verticale en un point d'ordonnée finie et une asymptote verticale jouent des rôles différents sur ce tracé. En $x=1$, la courbe atteint le point $A$ avec une pente infinie. En $x=0$, la branche s'échappe vers l'infini.

### Q6

> [!INDICATION]
> Étudier le signe de $\varphi'$ et comparer $\varphi(t)$ à la droite obtenue en remplaçant $\arctan(2t)$ par sa limite.

> [!INDICATION]
> Interpréter $\psi(t)$ comme l'abscisse où une tangente coupe l'axe horizontal. Comparer la hauteur de cette tangente à celle de la courbe à l'abscisse $\beta$.

> [!INDICATION]
> Avant de lancer les itérations, interpréter le signe de $\varphi(w_n-10^{-8})$ sur la portion croissante de la courbe.

#### Solution

**a)** Pour $t\ge0$, on dérive $\varphi(t)=t-\arctan(2t)$.

$$\varphi'(t)=\frac{4t^2-1}{1+4t^2}$$

$$\varphi''(t)=\frac{16t}{(1+4t^2)^2}$$

La courbe part de $(0\,;0)$ avec une pente de $-1$. Elle décroît jusqu'au minimum d'abscisse $1/2$ et d'ordonnée $1/2-\pi/4$, puis croît vers $+\infty$ en recoupant l'axe horizontal en $\beta$. Elle est strictement convexe sur $[0,+\infty[$. Pour $t>0$,

$$\varphi(t)-\left(t-\frac{\pi}{2}\right)=\arctan\left(\frac{1}{2t}\right)$$

La droite d'équation $y=t-\pi/2$ est donc une asymptote oblique, approchée par au-dessus.

Pour tracer l'allure, placer d'abord l'origine, le minimum sous l'axe horizontal et le zéro positif en $\beta$. Tracer ensuite la droite oblique en pointillé. Sur toute la courbe, la pente augmente. Elle est négative avant le minimum, nulle au minimum, puis tend vers $1$ sur la branche qui se rapproche de la droite.

**b)** Comme $\varphi'(t)\ge3/5$ pour $t\ge1$, la fonction de Newton est bien définie sur $[1,+\infty[$.

$$\psi(t)=t-\frac{\varphi(t)}{\varphi'(t)}$$

**Rappel de cours.** Pour résoudre $\varphi(t)=0$, Newton remplace localement la courbe par sa tangente. À partir de $t$, chercher le zéro de l'application affine $x\mapsto\varphi(t)+\varphi'(t)(x-t)$ conduit exactement à $\psi(t)$.

Pour $t\ge\beta$, la convexité permet d'évaluer la tangente en $t$ à l'abscisse $\beta$.

$$0\ge \varphi(t)+\varphi'(t)(\beta-t)$$

En divisant l'inégalité réarrangée par $\varphi'(t)>0$, on obtient **$\psi(t)\ge\beta$**. L'inégalité est stricte si $t>\beta$ et $\psi(\beta)=\beta$.

Géométriquement, à l'abscisse $\beta$, la tangente en $t$ est de hauteur négative ou nulle. Comme elle a une pente positive, elle coupe l'axe horizontal à droite du zéro ou sur ce zéro. Lorsque $t>\beta$, elle part d'un point de la courbe qui est au-dessus de l'axe. Sa propre intersection avec l'axe se situe donc aussi à gauche de $t$.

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

> [!PIEGE]
> La petitesse de $w_{n+1}-w_n$ n'est qu'un indice de stabilisation : elle ne prouve pas que $w_n$ est proche de $\beta$. Ici, la preuve de la précision utilise un intervalle contenant le zéro. On connaît le côté où se trouve $w_n$ grâce à b) et c), puis le signe au point décalé donne l'autre côté de l'intervalle. C'est cette information qui permet de choisir un nombre à afficher.

### Q7

> [!INDICATION]
> Le changement de variable $t=\sin y$ élimine l'arcsinus. Chercher ensuite une primitive du facteur qui multiplie $y$.

> [!INDICATION]
> Pour juger la précision de l'intégrale, dériver l'expression trouvée en considérant son angle comme une variable.

#### Solution

**a)** Dans $I=\int_\alpha^1 f(t)\,dt$, le changement de variable $t=\sin y$ donne

$$I=\int_{\beta}^{\pi/2} y\frac{\cos y}{\sin^2 y}\,dy$$

On intègre par parties en utilisant la primitive $-1/\sin y$ du facteur qui multiplie $y$.

$$I=\left[-\frac{y}{\sin y}\right]_{\beta}^{\pi/2}+\int_{\beta}^{\pi/2}\frac{dy}{\sin y}$$

Comme $\ln\tan(y/2)$ est une primitive de $1/\sin y$, on obtient

$$\boxed{I=\frac{\beta}{\sin\beta}-\frac{\pi}{2}-\ln\tan\left(\frac{\beta}{2}\right)}$$

**Rappel de cours.** La dérivée de $\ln\tan(y/2)$ vaut $1/(2\sin(y/2)\cos(y/2))$, qui vaut $1/\sin y$. À la borne supérieure, $\tan(\pi/4)=1$, donc le logarithme s'annule. Le changement de variable est valable jusqu'à la borne supérieure car $\sin$ est croissante sur $[\beta,\pi/2]$ et l'intégrande en $y$ y est continue.

**b)** Soit $J(y)=y/\sin y-\pi/2-\ln\tan(y/2)$. Sur $[1{,}15\,;1{,}2]$,

$$J'(y)=-\frac{y\cos y}{\sin^2 y}$$

On en déduit $|J'(y)|<1$. En remplaçant $\beta$ par l'approximation de Q6d, l'erreur introduite est donc inférieure à $10^{-8}$. On calcule le logarithme sous la forme $\ln q$ avec $q=(1+\cos y)/\sin y$ : comme $\tan(y/2)=1/q$, on a $-\ln\tan(y/2)=\ln q$. Si $r=(q-1)/(q+1)$, alors $|r|<1/4$. Les onze premiers termes de $2\sum_{j\ge0}r^{2j+1}/(2j+1)$ donnent $\ln q$ avec un reste inférieur à $2\times10^{-15}$. Les séries alternées du sinus et du cosinus à douze termes donnent chacune un reste inférieur à $10^{-20}$ sur l'intervalle considéré. On obtient $J(1{,}16556118520)\simeq0{,}114287529659$.

La série du logarithme se déduit en intégrant celle de $1/(1-r^2)$ entre $0$ et $r$. Une fois le facteur $2$ réintroduit, le premier terme omis majoré par la somme géométrique donne

$$|R| \le \frac{2|r|^{23}}{23(1-r^2)}$$

Ici, $1<q<1{,}57$ grâce aux bornes sur le sinus et le cosinus utilisées en Q4d. Cela suffit pour vérifier $|r|<1/4$. Après arrondi,

$$\boxed{I\simeq0{,}11428753}$$

L'erreur absolue est inférieure à $1{,}1\times10^{-8}$, donc la précision de $10^{-7}$ est atteinte.

## Bilan

- **Étude de courbe.** Multiplier une dérivée par un facteur positif peut rendre son signe lisible. Le signe de $f'$ règle le sens de parcours, celui de $f''$ règle la courbure. Aux extrémités, une pente de sécante donne le sens de la tangente.
- **Approximation d'un zéro.** Pour une itération de point fixe, associer un intervalle stable à une borne de la dérivée qui soit strictement inférieure à $1$. Pour Newton, exploiter la convexité et la monotonie pour encadrer le zéro, puis vérifier le signe à une distance fixée de l'itéré.
- **Précision d'un résultat dérivé.** Distinguer l'erreur sur le paramètre, l'erreur d'évaluation et celle de l'arrondi final. Quand la fonction évaluée a une dérivée nulle au paramètre exact, la formule de Taylor permet d'affiner la première de ces contributions.

Les prérequis à revoir sont les dérivées des fonctions réciproques, les théorèmes des valeurs intermédiaires et des accroissements finis, la convexité et l'intégration par parties. Les questions Q4c, Q6b–d et Q7b donnent trois exercices de contrôle de précision réutilisables pour d'autres équations.

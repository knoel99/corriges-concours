# X P prime — Première composition de mathématiques 1995 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L'épreuve étudie l'équation de Riccati $(E_1)$, donnée par $y'=x^2+y^2$, puis l'équation linéaire $(E_2)$, donnée par $y''+x^2y=0$. La partie I détermine le comportement des solutions maximales et deux propriétés géométriques de leurs graphes. La partie II construit les solutions linéaires par séries entières. La partie III relie les deux équations et étudie les zéros des solutions linéaires.

## Partie I

Pour toute donnée $(u,v)$, on dispose d'une solution locale de $(E_1)$ issue de cette donnée. En effet, sur $J=[u-h,u+h]$, prenons $h>0$ assez petit pour que $h\le 1$, $hM\le 1$ et $hL<1$, avec

$$M=(|u|+1)^2+(|v|+1)^2$$

$$L=2(|v|+1).$$

Partant de $y_0$ constante égale à $v$, on pose

$$y_{m+1}(x)=v+\int_u^x \bigl(s^2+y_m(s)^2\bigr)\,\mathrm ds.$$

Par récurrence, $\|y_m-v\|_\infty\le 1$ sur $J$, car l'intégrande est alors majoré par $M$. La factorisation de $y_m^2-y_{m-1}^2$ donne, pour $m\ge 1$,

$$\|y_{m+1}-y_m\|_\infty\le hL\,\|y_m-y_{m-1}\|_\infty.$$

La série des différences successives converge uniformément par comparaison géométrique. La limite continue vérifie l'équation intégrale par passage à la limite uniforme et donne une solution par dérivation.

Deux solutions $\varphi,\psi$ satisfont sur leur intervalle commun

$$(\varphi-\psi)'=(\varphi+\psi)(\varphi-\psi).$$

Par intégration de cette équation linéaire, leur différence est sa valeur en un point multipliée par une exponentielle strictement positive. Elles coïncident donc sur l'intersection si elles ont la même donnée initiale. En réunissant les intervalles de définition des solutions issues d'une donnée fixée, on obtient **l'unique solution maximale** issue de cette donnée.

### Q1

#### Solution

**a) Croissance.** Pour $p<q$ dans $I$, l'équation donne

$$\varphi(q)-\varphi(p)\ge\int_p^q x^2\,\mathrm dx.$$

L'intégrale est strictement positive. Ainsi **$\varphi$ est strictement croissante**.

**b) Borne à droite.** Si $\varphi(x_0)>0$, elle reste positive à droite de $x_0$ dans $I$. On y a

$$\frac{\varphi'(x)}{\varphi(x)^2}\ge 1.$$

En intégrant la majoration $(1/\varphi)'\le -1$ entre $x_0$ et $x$, on obtient

$$\frac{1}{\varphi(x)}\le\frac{1}{\varphi(x_0)}-(x-x_0).$$

Le membre de gauche est strictement positif. En particulier,

$$\boxed{\sup I\le x_0+\frac1{\varphi(x_0)}.}$$

**c) Borne à gauche.** Si $\varphi(x_1)<0$, elle reste négative à gauche de $x_1$ dans $I$. L'inégalité $(1/\varphi)'\le -1$, intégrée cette fois de $x$ à $x_1$, donne

$$\frac{1}{\varphi(x_1)}+(x_1-x)\le\frac{1}{\varphi(x)}.$$

Le membre de droite est strictement négatif. Par conséquent,

$$\boxed{\inf I\ge x_1+\frac1{\varphi(x_1)}.}$$

**d) Bornitude.** Si $I$ était non majoré, l'intégration de $\varphi'\ge x^2$ depuis un point fixé donnerait $\varphi(x)\to+\infty$ à droite, ce qui contredit b). Si $I$ était non minoré, l'intégration jusqu'à un point fixé donnerait $\varphi(x)\to-\infty$ à gauche, ce qui contredit c). **L'intervalle $I$ est borné.**

**e) Image.** Écrivons $I=(a,b)$. Par monotonie, $\varphi$ possède une limite dans $\overline{\mathbb R}$ en chacune des bornes. Si, en l'une d'elles $c$, la limite valait un réel $\ell$, alors $\varphi'(x)$ tendrait vers $c^2+\ell^2$. En posant $\varphi(c)=\ell$, le théorème des accroissements finis donne cette même valeur pour la dérivée du côté de $I$. On peut raccorder au-delà de $c$ la solution locale issue de $(c,\ell)$. Le raccord est de classe $\mathcal C^1$ et satisfait $(E_1)$, en contradiction avec la maximalité. Par croissance, les limites en $a$ et en $b$ valent donc respectivement $-\infty$ et $+\infty$. Par continuité,

$$\boxed{\varphi(I)=\mathbb R.}$$

**f) Solution impaire.** Une solution maximale impaire passe par $(0,0)$. Si $\varphi$ est la solution maximale issue de ce point, $x\mapsto-\varphi(-x)$ est aussi une solution maximale issue de ce point, sur l'intervalle réfléchi. L'unicité impose l'égalité des intervalles et des solutions. **Il existe exactement une solution maximale impaire.**

### Q2

#### Solution

Pour $i\in\{1,2\}$, notons $\varphi_i$ la solution issue de $(\alpha,\beta_i)$ et $(a_i,b_i)$ son intervalle maximal. Si $\beta_1=\beta_2$, tout coïncide par unicité. Supposons $\beta_1<\beta_2$. L'équation linéaire satisfaite par la différence donne $\varphi_1<\varphi_2$ sur l'intersection.

Si $a_1<a_2$, lorsque $x\to a_2^+$, $\varphi_2(x)$ tend vers $-\infty$ tandis que $\varphi_1(x)$ a une limite finie. Cela contredit l'ordre des solutions. Si $b_1<b_2$, lorsque $x\to b_1^-$, $\varphi_1(x)$ tend vers $+\infty$ tandis que $\varphi_2(x)$ a une limite finie, ce qui contredit aussi cet ordre.

Pour exclure une borne commune $c$, posons $w_i=1/\varphi_i$ près de $c$ du côté intérieur. Les deux inverses tendent vers zéro et satisfont

$$w_i'=-1-x^2w_i^2.$$

Leur différence $d=w_2-w_1$ vérifie

$$d'=-x^2(w_1+w_2)d.$$

Le coefficient se prolonge continûment à $c$. La solution $d$, non nulle à tout point intérieur de ce voisinage, a donc une limite non nulle en $c$, car elle est donnée par une exponentielle d'intégrale multipliée par sa valeur initiale. Cela contredit $w_i(x)\to 0$.

**Pour $\beta_1<\beta_2$, les deux bornes de $I(\beta_2)$ sont strictement inférieures aux bornes correspondantes de $I(\beta_1)$.**

### Q3

#### Solution

En dérivant $(E_1)$, à tout point $(u,v)$ d'une solution,

$$\varphi''(u)=2\bigl(u+v(u^2+v^2)\bigr).$$

Comme une solution passe par toute donnée $(u,v)$, voici une équation de $H$.

$$\boxed{u+v(u^2+v^2)=0.}$$

Sur $H$, si $v=0$, on a $u=0$. Sinon, $r=-u/v=u^2+v^2>0$, d'où $v^2=r/(1+r^2)$. Posons $s$ de même signe que $v$ et tel que $s^2=r$. La paramétrisation suivante décrit tout $H$, l'origine correspondant à $s=0$.

$$u(s)=-\frac{s^3}{\sqrt{1+s^4}}$$

$$v(s)=\frac{s}{\sqrt{1+s^4}}.$$

Les deux dérivées sont

$$u'(s)=-\frac{s^2(3+s^4)}{(1+s^4)^{3/2}}$$

$$v'(s)=\frac{1-s^4}{(1+s^4)^{3/2}}.$$

Le paramétrage est régulier. Ainsi $u$ est strictement décroissante de $+\infty$ à $-\infty$, et $v(s)$ tend vers $0$ aux deux infinis. **L'axe $v=0$ est asymptote.** La courbe l'aborde par au-dessus à gauche et par en dessous à droite. **La tangente est verticale en $O=(0,0)$ seulement.** Elle est horizontale au maximum $A=(-1/\sqrt2,1/\sqrt2)$ et au minimum $B=(1/\sqrt2,-1/\sqrt2)$ seulement. Les signes des dérivées donnent le tracé schématique suivant.

~~~text
                             ↑ v
                    A        │
               ╭────●╮       │
     ···───────╯     ╰──╮     │
                        ╰──╮ │
                           ╰╮│
─────────────────────────────O──────────────────────────────→ u
                             │╰╮
                             │ ╰──╮
                             │    ╰──╮     ╭────────···
                             │       ╰●────╯
                             │        B
~~~

### Q4

#### Solution

Orientons le graphe dans le sens des $x$ croissants. L'angle de sa tangente est $\theta=\arctan\varphi_t'$. Si $s$ désigne l'abscisse curviligne, alors $\mathrm ds/\mathrm dx=\sqrt{1+\varphi_t'^2}$. La courbure signée est donc

$$\frac{\mathrm d\theta}{\mathrm ds}=\frac{\varphi_t''}{(1+\varphi_t'^2)^{3/2}}.$$

Comme $\varphi_t(t)=0$, les deux dérivées en $t$ sont

$$\varphi_t'(t)=t^2$$

$$\varphi_t''(t)=2t.$$

On en déduit la courbure signée $\kappa_{\mathrm s}$ et la courbure géométrique $\kappa$.

$$\boxed{\kappa_{\mathrm s}(t)=\frac{2t}{(1+t^4)^{3/2}}}$$

$$\boxed{\kappa(t)=\frac{2|t|}{(1+t^4)^{3/2}}}$$

Pour $t\ne 0$, le centre s'obtient depuis $(t,0)$ par un déplacement de $1/\kappa_{\mathrm s}(t)$ le long de la normale unitaire orientée $(-t^2,1)/\sqrt{1+t^4}$. Ses coordonnées sont donc

$$\boxed{C_t=\left(\frac{t(1-t^4)}2,\frac{1+t^4}{2t}\right).}$$

**Pour $t=0$, la courbure est nulle et il n'y a pas de centre de courbure fini.**

## Partie II

### Q5

#### Solution

Une solution de $(E_2)$ est déterminée par sa valeur et sa dérivée en un point quelconque $c$ de son intervalle. Pour le voir, prenons la différence $g$ de deux solutions de mêmes données. L'énergie $E=g^2+(g')^2$ est nulle en $c$ et vérifie

$$E'=2(1-x^2)gg'.$$

Sur tout segment contenant $c$ dans l'intervalle, prenons $K=\max |1-x^2|$ sur le segment. Comme $2|gg'|\le E$, on a $|E'|\le KE$. Alors $e^{-K(x-c)}E(x)$ décroît à droite de $c$ et $e^{K(x-c)}E(x)$ croît à gauche de $c$. Leur positivité et leur valeur nulle en $c$ imposent $E=0$ sur le segment, donc $g=0$ partout.

L'application linéaire $f\mapsto(f(0),f'(0))$ de $S$ dans $\mathbb R^2$ est donc injective. La construction directe de Q6a donne deux solutions globales dont les données en $0$ sont $(1,0)$ et $(0,1)$. L'application est ainsi surjective et

$$\boxed{\dim S=2.}$$

Il en résulte que l'application $f\mapsto(f(c),f'(c))$, injective elle aussi, est bijective pour tout $c\in\mathbb R$.

### Q6

#### Solution

**a) Coefficients et convergence.** Pour une série entière $\sum_{n\ge0} c_nx^n$ de rayon positif, la dérivation terme à terme et l'identification des coefficients dans $(E_2)$ donnent $c_2=c_3=0$ et, pour $n\ge0$,

$$c_{n+4}=-\frac{c_n}{(n+4)(n+3)}.$$

Les coefficients libres sont $c_0$ et $c_1$. Pour $\ell\in\{0,1\}$ et $k\ge0$, on obtient

$$c_{4k+\ell}=\frac{(-1)^k c_\ell}{\prod_{j=1}^k\bigl[(4j+\ell)(4j+\ell-1)\bigr]}.$$

Le produit vide vaut $1$. Les coefficients d'indices $4k+2$ et $4k+3$ sont nuls. Pour $x\ne0$, dans chaque sous-série avec $c_\ell\ne0$, le rapport des valeurs absolues de deux termes consécutifs est

$$\frac{|x|^4}{(4k+\ell+4)(4k+\ell+3)}\xrightarrow[k\to\infty]{}0.$$

Toutes les séries ainsi obtenues ont donc **un rayon de convergence infini**. Réciproquement, elles satisfont $(E_2)$ par dérivation terme à terme et vérification des coefficients.

**b) Solutions normalisées.** Les couples de données $(1,0)$ et $(0,1)$ fournissent respectivement

$$\boxed{f_1(x)=\sum_{k=0}^{\infty}\frac{(-1)^k x^{4k}}{\prod_{j=1}^k\bigl[(4j)(4j-1)\bigr]}}$$

$$\boxed{f_2(x)=\sum_{k=0}^{\infty}\frac{(-1)^k x^{4k+1}}{\prod_{j=1}^k\bigl[(4j+1)(4j)\bigr]}.}$$

**c) Position par rapport à la tangente.** Par unicité,

$$\boxed{f=af_1+bf_2.}$$

Au voisinage de $0$, l'écart à la tangente d'équation $y=a+bx$ est

$$f(x)-(a+bx)=-\frac{a}{12}x^4-\frac{b}{20}x^5+O(x^8).$$

- Si $a>0$, le graphe est au-dessous de la tangente des deux côtés de $0$.
- Si $a<0$, il est au-dessus des deux côtés.
- Si $a=0$ et $b>0$, il est au-dessus à gauche et au-dessous à droite.
- Si $a=0$ et $b<0$, il est au-dessous à gauche et au-dessus à droite.
- Si $a=b=0$, le graphe coïncide avec sa tangente.

### Q7

#### Solution

Pour $|x|\le 2$, posons $u=x^4\in[0,16]$. Les quatre premiers termes de $f_1(x)$ ont pour somme

$$P(u)=1-\frac{u}{12}+\frac{u^2}{672}-\frac{u^3}{88704}.$$

Si $u>0$, le rapport des valeurs absolues du terme d'indice $k+1$ et du terme d'indice $k$ est, pour $k\ge1$,

$$\frac{u}{(4k+4)(4k+3)}\le\frac{16}{56}.$$

Cette borne est inférieure à $1$. Le reste après $P(u)$ commence par un terme positif d'indice $4$ et est positif ou nul par le critère des séries alternées. Pour $u=0$, ce reste est nul. Sur $[0,16]$,

$$P'(u)=-\frac1{12}+\frac{2u}{672}-\frac{3u^2}{88704}$$

$$P'(u)\le-\frac1{12}+\frac{32}{672}$$

$$P'(u)\le-\frac1{28}.$$

Le minimum de $P$ sur cet intervalle est donc $P(16)=1/693$. Ainsi, pour tout $x$ de $[-2,2]$,

$$\boxed{f_1(x)\ge\frac1{693}.}$$

**La fonction $f_1$ est strictement positive sur $[-2,2]$.**

## Partie III

### Q8

#### Solution

Pour $f=e^{-\Phi}$, avec $\Phi'=\varphi$, la dérivation donne

$$f'=-\varphi f$$

$$f''=(\varphi^2-\varphi')f.$$

Comme $f$ est strictement positive, l'équation $f''+x^2f=0$ équivaut à

$$\boxed{\varphi'=x^2+\varphi^2.}$$

**La condition nécessaire et suffisante est que $\varphi$ soit solution de $(E_1)$ sur $I$.**

### Q9

#### Solution

**a) Limites.** Écrivons $I=(a,b)$, borné d'après Q1d. La fonction $f$ vérifie $(E_2)$ sur $I$. Prescrivons ses données en un point de $I$ à une solution globale $F\in S$, ce qui est possible d'après Q5. Par unicité, $F=f$ sur $I$.

Si $F(c)\ne0$ en une borne $c$ de $I$, le quotient $-F'/F$ est défini près de $c$ et y satisfait $(E_1)$, car

$$\left(-\frac{F'}F\right)'=x^2+\left(-\frac{F'}F\right)^2.$$

Sur $I$, le quotient vaut $\varphi$ d'après Q8. Il prolongerait donc $\varphi$ au-delà de $c$. La maximalité impose que $F$ s'annule aux deux bornes. Par continuité,

$$\boxed{\lim_{x\to a^+}f(x)=0}$$

$$\boxed{\lim_{x\to b^-}f(x)=0.}$$

**b) Solution impaire.** L'intervalle est symétrique, donc de la forme $I=(-\rho,\rho)$ avec $\rho>0$. Comme $\varphi(0)=0$, la solution globale $F$ de a) vérifie $F'(0)=0$ et $F(0)>0$. Par unicité,

$$F=F(0)f_1.$$

Puisque $F>0$ sur $I$ et que $F(\rho)=0$, **$\rho$ est le premier zéro strictement positif de $f_1$ et $\rho>2$**, d'après Q7.

L'équation $(E_1)$ montre successivement que $\varphi$ est de classe $\mathcal C^\infty$. Pour $d_n=\varphi^{(n)}(0)$, la formule de Leibniz donne

$$d_{n+1}=2\mathbf 1_{\{n=2\}}+\sum_{j=0}^n\binom{n}{j}d_jd_{n-j}.$$

Comme $d_0=0$, on montre par récurrence que $d_n$ est nul sauf éventuellement aux indices congrus à $3$ modulo $4$. En effet, si un produit de la somme est non nul, l'hypothèse de récurrence impose que $j$ et $n-j$ soient tous deux congrus à $3$, donc $n$ à $2$. Le terme provenant de $x^2$ vérifie la même restriction. Ainsi, pour $n\not\equiv3\pmod 4$,

$$\boxed{\varphi^{(n)}(0)=0.}$$

### Q10

#### Solution

**a) Zéros isolés.** Si $f(x_0)=0$, alors $f'(x_0)\ne0$, car les deux données nulles détermineraient la solution nulle. Comme

$$\lim_{x\to x_0}\frac{f(x)}{x-x_0}=f'(x_0),$$

**$x_0$ est un zéro simple et isolé.**

**b) Zéros des deux côtés.** Si l'ensemble des zéros était majoré, $f$ serait sans zéro sur une demi-droite ouverte à droite. La fonction $-f'/f$ y résoudrait $(E_1)$ par le calcul de Q9a. Sa solution maximale serait donc définie sur un intervalle non majoré, en contradiction avec Q1d. Si l'ensemble était minoré, le même raisonnement sur une demi-droite à gauche donnerait un intervalle maximal non minoré. **L'ensemble des zéros n'est borné d'aucun côté.**

**c) Variations.** Soient $a<b$ deux zéros consécutifs. La fonction $f$ est de signe constant sur $(a,b)$. Prenons $g=f$ si ce signe est positif et $g=-f$ sinon. Pour $a<p<q<b$,

$$g'(q)-g'(p)=-\int_p^q x^2g(x)\,\mathrm dx.$$

L'intégrale est strictement positive, car $g$ est positive et $x^2$ est strictement positif hors de l'origine. Ainsi $g'$ décroît strictement et s'annule en un unique point de $(a,b)$ par le théorème de Rolle. **Si $f$ est positive, elle croît strictement puis décroît strictement, avec un maximum unique. Si elle est négative, elle décroît strictement puis croît strictement, avec un minimum unique.**

## Bilan

Toute solution maximale de $(E_1)$ croît d'une limite $-\infty$ à une limite $+\infty$ sur un intervalle borné. Pour $(E_2)$, les données en un point déterminent une solution globale et les deux solutions normalisées s'obtiennent par séries entières. La relation $\varphi=-F'/F$ identifie les bornes maximales aux zéros qui encadrent un intervalle où $F$ garde son signe. Entre deux zéros consécutifs, une solution linéaire non nulle présente un unique extremum.

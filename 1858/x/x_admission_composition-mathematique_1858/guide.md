# École polytechnique — Composition mathématique 1858 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · ultrafast | 04/12/2026 | — |

## Présentation du sujet

Une seule équation décrit toute une famille de surfaces dans l’espace. Le paramètre intervient à la fois dans la partie quadratique et dans le second membre. Pour classer la surface, il faut donc surveiller deux sortes de changements, la disparition d’un carré et le changement de signe du niveau étudié. La symétrie entre $y$ et $z$ permet la réduction sans calculer d’abord trois valeurs propres.

## Composition mathématique

> [!INDICATION]
> Comparer l’effet de l’échange de $y$ et $z$ sur les termes de l’équation. Quels axes du plan $(y,z)$ sont conservés par cet échange ?

> [!INDICATION]
> Une fois les variables $y+z$ et $y-z$ introduites, compléter le carré qui contient $x$. Factoriser séparément le second membre.

#### Solution

Dans la base orthonormée obtenue en posant $u=(y+z)/\sqrt2$ et $v=(y-z)/\sqrt2$, on a $y^2+z^2=u^2+v^2$, $2yz=u^2-v^2$ et $xy+xz=\sqrt2\,xu$. Le premier membre devient $x^2-2\sqrt2\,xu+2m^2u^2+2(m^2+1)v^2$. Compléter le carré en $x$ donne, avec $X=x-\sqrt2 u$,

$$X^2+2(m^2+1)v^2+2(m^2-1)u^2=(2m-1)(m-1).$$

On peut retrouver $x$ à partir de $X,u$, puis $y,z$ à partir de $u,v$. Le changement de coordonnées préserve donc le type affine de la quadrique.

**Si $|m|>1$**, les trois carrés ont un coefficient strictement positif. Le second membre est positif tant pour $m<-1$ que pour $m>1$. Après normalisation, on obtient un ellipsoïde centré à l’origine.

**Si $|m|=1$**, le carré de $u$ disparaît. Pour $m=-1$, l’équation $X^2+4v^2=6$ décrit une ellipse dans les coordonnées transverses. La coordonnée $u$ restant libre, la surface est un cylindre elliptique. Pour $m=1$, l’équation devient $X^2+4v^2=0$, qui impose $X=v=0$. En revenant aux coordonnées de départ, cela signifie $y=z$ et $x=y+z$. On obtient la droite de direction $(2,1,1)$, qui est aussi celle des génératrices du cylindre précédent.

**Si $-1<m<1$**, la partie quadratique a deux carrés positifs et un carré négatif. Des changements d’échelle ramènent l’équation à $U^2+V^2-W^2=d$, où $d=(2m-1)(m-1)$. À hauteur $W$, la section est un cercle de rayon $\sqrt{d+W^2}$ lorsque le radicand est positif, et un point lorsqu’il s’annule.

![Figure 1 — Coupes par un plan contenant l’axe W dans les coordonnées normalisées. Les deux branches latérales de la première coupe appartiennent à une seule nappe.](figures/coupes-des-quadriques.svg)

Si $m<1/2$, le second membre $d$ est positif. Toutes les hauteurs sont atteintes, et les cercles forment une seule nappe reliée par un cercle de rayon minimal en $W=0$. Si $m=1/2$, les rayons valent $|W|$ et l’on obtient un cône elliptique de sommet l’origine. Si $1/2<m<1$, le niveau $d$ est négatif. Aucune section n’existe pour $|W|<\sqrt{-d}$. Les deux régions séparées donnent les deux nappes de l’hyperboloïde.

| Valeur de $m$ | Nature de la surface |
|---|---|
| $(-\infty,-1)$ ou $(1,+\infty)$ | Ellipsoïde |
| $-1$ | Cylindre elliptique |
| $(-1,1/2)$ | Hyperboloïde à une nappe |
| $1/2$ | Cône elliptique |
| $(1/2,1)$ | Hyperboloïde à deux nappes |
| $1$ | Droite |

Pour distinguer les surfaces de révolution dans les coordonnées euclidiennes d’origine, revenons aux axes orthonormés $x,u,v$. Le bloc de la forme sur les axes $x,u$ a diagonale $(1,2m^2)$ et coefficients croisés $-\sqrt2$. Ses valeurs propres sont distinctes puisque son discriminant vaut $(1-2m^2)^2+8$. La troisième valeur propre vaut $\mu=2(m^2+1)$. Elle est racine du polynôme du bloc exactement si $(1-\mu)(2m^2-\mu)-2=4m^2=0$. Pour $m=0$ la forme se lit $2(x^2+y^2+z^2)-(x+y+z)^2$. Elle vaut deux fois la norme au carré sur le plan $x+y+z=0$, et l’opposé de la norme au carré sur l’axe orthogonal. L’hyperboloïde à une nappe est alors de révolution autour de la droite $x=y=z$.

> [!PIEGE]
> Compléter un carré revient ici à effectuer un changement de coordonnées qui modifie les angles. Il suffit pour reconnaître une nappe, un cône ou un cylindre. Pour conclure à une symétrie de révolution dans l’espace initial, il faut revenir à une base orthonormée.

## Bilan

Les trois valeurs $-1$, $1/2$ et $1$ jouent des rôles différents. À $-1$, une direction devient libre. À $1/2$, une forme non dégénérée est prise au niveau zéro. À $1$, une direction libre et un niveau zéro coïncident et il ne reste qu’une droite. Cette distinction permet de retrouver la classification à partir de l’équation réduite.

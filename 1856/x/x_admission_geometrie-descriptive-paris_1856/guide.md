# École polytechnique — Géométrie descriptive, Paris 1856 · Corrigé guidé

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · ultrafast | 04/12/2026 | — |

> Corrigé rédigé par IA. Proposition de solution non officielle.

## Présentation du sujet

On part d'un cylindre circulaire vertical. Son intersection avec un plan oblique fournit la base d'un autre cylindre, dont les génératrices sont normales à cette base. L'épure doit déterminer la cote d'un point, puis représenter un plan tangent. La donnée la plus efficace est l'éloignement de la projection horizontale du point. Il se conserve le long de chaque génératrice du second cylindre.

## Projection verticale du point

> [!INDICATION]
> Observer le plan de coupe de profil, dans la vue verticale. Une génératrice normale à ce plan y apparaît en vraie direction.

> [!INDICATION]
> Sur le plan horizontal, chercher les points de la directrice qui ont le même éloignement que le point donné. Remonter chacun sur le plan de coupe.

#### Solution

On note $x$ l'abscisse sur la ligne de terre, $y$ l'éloignement en avant, $z$ la cote. Les longueurs sont en centimètres. Placer en plan le centre de la première base en $(0,3)$ et tracer le cercle de rayon $1$. En élévation, placer sur l'axe du premier cylindre le point de cote $4$. Le plan s'y voit de chant, sous la forme d'une droite faisant $45^\circ$ avec la ligne de terre. Sa trace horizontale étant à gauche, cette droite monte vers la droite. Elle a pour équation $z=x+4$. Les normales y apparaissent donc sous la forme de droites qui descendent vers la droite avec une pente de $-1$.

La projection horizontale $M$ du point donné est sur la parallèle à la ligne de terre d'éloignement $2,5$ et sur le cercle de rayon $1,5$ autour du centre $(0,3)$. Ils se coupent à droite et à gauche, aux abscisses $x_0=\pm\sqrt{1,5^2-0,5^2}=\pm\sqrt2$. Sur une feuille où la position de $M$ est déjà marquée, garder sa seule abscisse.

La section oblique du premier cylindre se projette en plan sur le cercle de rayon $1$. Une génératrice normale au plan $z=x+4$ se déplace parallèlement à $(-1,0,1)$, donc à éloignement constant. Intersectons le cercle de rayon $1$ avec la parallèle d'éloignement $2,5$. Les pieds possibles sur la section ont ainsi les abscisses $u=\pm\sqrt{1-0,5^2}=\pm\sqrt3/2$. Leurs élévations sont $P'=(u,4+u)$. Par chaque $P'$, tracer la génératrice normale à la droite représentant le plan de coupe. Elle vérifie $x+z=4+2u$. La projectrice verticale issue du point donné coupe chacune des deux génératrices, ce qui donne **deux élévations pour une même projection horizontale**.

![Épure des deux vues. Les couleurs associent chaque pied de la directrice à sa génératrice.](figures/epure.svg)

Pour le point de droite, les cotes sont $4-\sqrt2-\sqrt3\simeq0,854$ et $4-\sqrt2+\sqrt3\simeq4,318$ cm. À gauche, elles deviennent $4+\sqrt2-\sqrt3\simeq3,682$ et $4+\sqrt2+\sqrt3\simeq7,146$ cm.

> [!PIEGE]
> Le petit cercle de rayon $1$ sert à trouver les pieds des génératrices. Le cercle de rayon $1,5$ sert seulement à placer le point donné en plan. Aucun des deux ne représente une section circulaire du second cylindre par le plan horizontal.

## Plan tangent par chacun des points obtenus

> [!INDICATION]
> Un plan est déterminé par deux droites sécantes. L'une est toute trouvée au pied $P$ d'une génératrice. Pour l'autre, suivre la directrice elliptique au voisinage de $P$.

#### Solution

Le cylindre est obtenu en translatant l'ellipse selon une direction fixe. En chaque point de la génératrice de pied $P$, le plan tangent contient la génératrice et une parallèle à la tangente à l'ellipse en $P$. Il suffit donc de construire le plan de ces deux droites à leur point commun $P$.

En vue horizontale, joindre le centre $(0,3)$ au pied $(u,2,5)$, puis mener à ce rayon la perpendiculaire en ce pied. C'est la projection de la tangente cherchée, puisque l'ellipse se projette sur le cercle. Pour retrouver la droite de l'espace, prendre deux points de cette tangente horizontale et, pour chacun, élever sa projectrice jusqu'à la droite $z=x+4$. On possède désormais deux droites de l'espace et leurs projections. Leurs intersections avec le plan horizontal déterminent la trace horizontale du plan tangent. Leurs intersections avec le plan vertical, si elles existent, en déterminent la trace verticale. Ici la génératrice, à éloignement constant $2,5$, est parallèle au plan vertical. Pour la trace verticale, passer par la trace verticale de la tangente à l'ellipse et tracer une parallèle à la génératrice.

Le calcul permet de contrôler le tracé. En plan, la tangente au cercle au point $(u,2,5)$ vérifie $u(x-u)-\tfrac12(y-2,5)=0$. Dans le plan oblique $z=x+4$, cela se récrit $y-2,5=u(x+z-4-2u)$. Cette dernière équation est encore vraie après toute translation selon la génératrice, puisque $x+z$ ne change pas. Elle représente donc bien le plan tangent.

En posant successivement $z=0$ et $y=0$, on obtient les traces
$$y=2,5+u(x-4-2u),\qquad z=4+2u-x-\frac{2,5}{u}.$$
Leur rencontre sur la ligne de terre se fait à l'abscisse $4+2u-2,5/u$. Le signe de $u$ sélectionne l'un ou l'autre plan. Changer d'abscisse $x_0$ sans changer de pied déplace le point de contact sur la même génératrice et conserve le plan tangent.

> [!METHODE]
> Sur un cylindre, construire le plan tangent au pied de la génératrice est souvent plus simple que de le construire en un point quelconque de cette même droite.

## Bilan

Le petit cercle donne accès à l'ellipse par projection sans avoir à la dessiner en vraie grandeur. La multiplicité des solutions se lit avant le calcul des cotes, dès que la droite d'éloignement donné coupe deux fois le cercle. Les deux traces d'un même plan doivent rencontrer la ligne de terre au même point, ce qui fournit un contrôle graphique immédiat.

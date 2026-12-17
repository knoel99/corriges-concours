# École polytechnique — Géométrie descriptive, Paris 1856 · Corrigé brut

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · ultrafast | 04/12/2026 | — |

> Corrigé rédigé par IA. Proposition de solution non officielle.

## Projection verticale du point

Prenons le centimètre comme unité. La ligne de terre est l'axe des $x$, orienté vers la droite. L'éloignement $y$ croît en avant du plan vertical et la cote $z$ vers le haut. Le centre de la base est $(0,3,0)$. Le premier cylindre a pour équation $x^2+(y-3)^2=1$. Le plan de coupe est $z=x+4$, car sa trace horizontale est à gauche de l'axe. Une génératrice du second cylindre a pour direction $(-1,0,1)$, normale à ce plan.

Si le pied d'une telle génératrice sur la section elliptique est $P=(u,y,4+u)$, alors $u^2+(y-3)^2=1$. Tout point $M=(x,y,z)$ de la génératrice vérifie $x+z=4+2u$. Dans le plan horizontal, le point cherché a pour éloignement $y_0=2,5$ et se trouve à $1,5$ du centre de la base. Il s'ensuit
$$x_0^2+(-0,5)^2=1,5^2,\qquad x_0=\pm\sqrt2.$$
La droite de niveau $y=2,5$ coupe le cercle de base en deux points d'abscisses $u_+=\sqrt3/2$ et $u_-=-\sqrt3/2$. À chacun correspond un point $P$ de l'ellipse. En élévation, mener par chacun des deux $P'=(u,4+u)$ la perpendiculaire à la trace $z=x+4$. Les intersections avec la projectrice $x=x_0$ sont les projections verticales demandées.

$$\boxed{M'_\pm=(x_0,\ 4-x_0\pm\sqrt3).}$$

Les seules distances imprimées autorisent deux positions en plan. Pour celle de droite les cotes, par ordre croissant, sont $0,854$ et $4,318$ cm. Pour celle de gauche elles sont $3,682$ et $7,146$ cm. Une projection horizontale effectivement marquée sur l'épure fixe $x_0$, mais laisse deux cotes.

![Épure des projectrices et des génératrices en élévation et en plan.](figures/epure.svg)

## Plan tangent par chacun des points obtenus

Au pied $P$, la tangente à l'ellipse se projette horizontalement suivant la tangente au cercle de base. La construire par une perpendiculaire au rayon joignant $(0,3)$ à $(u,2,5)$. Pour obtenir son élévation, relever deux de ses points dans le plan $z=x+4$. Cette tangente à l'ellipse et la génératrice passant par $P$ déterminent le plan tangent au cylindre le long de la génératrice entière, donc en $M$.

Pour écrire les traces, la tangente en plan satisfait $u(x-u)-\tfrac12(y-2,5)=0$. Dans le plan de section on a $z=x+4$. En se déplaçant parallèlement à la génératrice, $x+z$ reste constant. Le plan cherché a donc pour équation et traces
$$\boxed{y-2,5=u(x+z-4-2u),\qquad u=\pm\frac{\sqrt3}{2}.}$$
Dans le plan horizontal, tracer la droite $y=2,5+u(x-4-2u)$. Dans le plan vertical, tracer la droite $z=4+2u-x-2,5/u$. Elles passent sur la ligne de terre par le même point d'abscisse $4+2u-2,5/u$. **Les deux choix de $x_0$ conduisent aux mêmes deux plans tangents**, chacun attaché à l'une des deux génératrices.

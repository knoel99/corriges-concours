# École polytechnique — Composition mathématique 1865 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · ultrafast | 04/12/2026 | — |

## Composition de mathématiques

### Régions du plan

Plaçons le sommet à l’origine et prenons l’axe de la parabole pour axe horizontal, orienté vers son foyer. L’unité de longueur est la distance du sommet au foyer, donc $F=(1,0)$ et la parabole $y^2=4x$ se paramètre par $P(t)=(t^2,2t)$. Pour un centre $H=(h,k)$, le rayon est $HF$. L’égalité $HP(t)^2=HF^2$ équivaut à

$$Q(t)=t^4+(4-2h)t^2-4kt+2h-1=0.$$

Les valeurs réelles de $t$ donnent exactement les intersections réelles. Un changement de leur nombre exige une racine réelle multiple. En effet, une racine réelle simple persiste et reste simple sous une petite variation du centre. Les racines ne peuvent surgir de l’infini à un centre fini, puisque le coefficient dominant vaut constamment 1.

Si $\tau$ est une telle racine, $Q'(\tau)=0$ donne $k=\tau^3+(2-h)\tau$. En reportant dans $Q(\tau)=0$, on obtient $2h(1+\tau^2)=(1+\tau^2)(1+3\tau^2)$. La frontière réelle a donc la paramétrisation

$$\boxed{h=\frac{1+3\tau^2}{2},\qquad k=\frac{3\tau-\tau^3}{2}\quad(\tau\in\mathbb R).}$$

Elle est donnée par $27k^2=(2h-1)(5-h)^2$ avec $h\ge1/2$. Posons $B(h)=|5-h|\sqrt{(2h-1)/27}$ sur cet intervalle. Pour un centre hors de cette courbe, on trouve les régions suivantes.

| Position de $H$ | Intersections avec la parabole |
|---|---|
| $1/2<h<5$ et $\vert k\vert <B(h)$, intérieur de la boucle | Aucune réelle, quatre non réelles comptées avec multiplicité. |
| $h>5$ et $\vert k\vert <B(h)$, entre les deux branches infinies | Quatre réelles distinctes. |
| Tous les autres centres hors frontière | Deux réelles distinctes et deux non réelles. |

Pour justifier ce classement, fixons $h$. Au centre de chaque tranche, $k=0$ et l’équation en $w=t^2$ est $w^2+(4-2h)w+2h-1=0$. Son discriminant vaut $4(h-1)(h-5)$. Si $h<1/2$, les deux racines ont des signes opposés. Pour $1/2<h\le1$, aucune n’est positive, car leur somme est négative et leur produit positif. Pour $1<h<5$, elles ne sont pas réelles. Pour $h>5$, elles sont toutes deux strictement positives. Cela donne respectivement deux, zéro et quatre valeurs réelles de $t$ hors frontière.

À $h$ fixé et $|k|$ suffisamment grand, la dérivée $Q'(t)/4=t^3+(2-h)t-k$ n’a qu’une racine réelle, car les éventuels extrema du terme $t^3+(2-h)t$ ont des valeurs finies. Le quartique a alors un unique minimum. Ce minimum est strictement négatif, car $Q(\operatorname{sgn} k)=4-4|k|<0$. Il a donc exactement deux racines réelles. En faisant varier $k$ jusqu’à la frontière, on garde ce nombre. Ce raisonnement traite aussi $h=1/2$ ou $h=5$ avec $k\ne0$. Le point $H=F$, situé dans la boucle, donne un rayon nul et se retire si le mot circonférence impose un rayon strictement positif. Dans ce cas limite $Q(t)=(t^2+1)^2$.

![Figure 1 — Plan des centres, dans l’unité sommet–foyer. Les nombres indiquent le nombre d’intersections réelles hors de la frontière.](figures/regions-des-centres.svg)

### Frontière et cas de tangence

Pour le centre associé à $\tau$, la factorisation exacte est

$$Q(t)=(t-\tau)^2(t^2+2\tau t+3).$$

Le second facteur vaut $3(1+\tau^2)>0$ en $t=\tau$. Le contact en $P(\tau)$ est donc double, jamais triple. On peut aussi vérifier que le rayon y est perpendiculaire au vecteur tangent $P'(\tau)=(2\tau,2)$, puisque $Q'(\tau)=2(P(\tau)-H)\cdot P'(\tau)=0$.

- **Sur la boucle, $|\tau|<\sqrt3$**, le second facteur n’a pas de racine réelle. La circonférence touche la parabole en un seul point.
- **Au nœud, $|\tau|=\sqrt3$**, le centre est $(5,0)$ et $Q(t)=(t^2-3)^2$. La circonférence est tangente aux deux points $(3,\pm2\sqrt3)$.
- **Sur les branches ouvertes, $|\tau|>\sqrt3$**, il y a deux autres racines réelles simples $-\tau\pm\sqrt{\tau^2-3}$. On obtient un point de tangence et deux intersections transversales.

La frontière est une cubique symétrique par rapport à l’axe horizontal. Le point le plus à gauche est $(1/2,0)$, milieu du sommet et du foyer. Il possède une tangente verticale puisque $(h',k')=(3\tau,3(1-\tau^2)/2)$ vaut $(0,3/2)$ en zéro. Les tangentes horizontales sont aux centres $(2,1)$ et $(2,-1)$, qui donnent le sommet et le creux de la boucle. Au nœud $(5,0)$, les deux tangentes ont pour pentes $-1/\sqrt3$ et $1/\sqrt3$. Leur angle aigu est de $60^\circ$.

Enfin, lorsque $h\to+\infty$, $|k|\sim\sqrt{2/27}\,h^{3/2}$. Les deux branches non bornées n’ont donc pas d’asymptote rectiligne. La paramétrisation est régulière pour tout $\tau$, et $h'k''-k'h''=-9(1+\tau^2)/2$ ne s’annule jamais. Aucune branche régulière ne présente de point d’inflexion.

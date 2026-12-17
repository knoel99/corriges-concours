# École polytechnique — Composition mathématique 1859 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · ultrafast | 04/12/2026 | — |

## Présentation du sujet

La composition demande la mesure angulaire du petit arc découpé par une corde. Le renseignement disponible porte sur les aires des deux segments circulaires. Il faut donc effectuer deux opérations distinctes, traduire la proportion entre les aires, puis retrouver un angle à partir d’une aire. La dernière difficulté vient de la précision imposée, le dixième de seconde d’arc.

## Composition mathématique

> [!INDICATION]
> Prendre l’aire du disque entier comme unité. Si le grand segment a pour aire $u$, quelle est l’aire restante ? Écrire ensuite la proportion dont $u$ est le terme moyen.

> [!INDICATION]
> Tracer les deux rayons qui rejoignent les extrémités de la corde. Le petit secteur circulaire se décompose en un triangle isocèle et le segment dont on connaît l’aire.

![Figure 1 — La corde AB délimite le petit segment coloré. Les deux rayons et la corde bordent le triangle à soustraire de ce secteur.](figures/secteur-et-corde.svg)

#### Solution

Notons $S=\pi R^2$ l’aire du disque et $uS$ celle du grand segment. L’aire restante vaut $(1-u)S$. Dire que l’aire du grand segment est moyenne proportionnelle entre les deux autres aires signifie que son carré est leur produit. Après simplification par $S^2$, on obtient

$$u^2=1-u,\qquad u=\frac{\sqrt5-1}{2},\qquad 1-u=\frac{3-\sqrt5}{2}.$$

La racine négative de l’équation du second degré est exclue. Le petit segment représente un peu plus de $38\,\%$ du disque.

Soit $\theta$ l’angle au centre correspondant au petit arc, en radians. Le secteur de cet angle a pour aire $R^2\theta/2$. L’aire du triangle formé par les deux rayons est $R^2\sin\theta/2$. Ainsi

$$\frac{\theta-\sin\theta}{2\pi}=\frac{3-\sqrt5}{2}.$$

Le membre de gauche part de zéro et atteint $1/2$ en $\pi$. Sa dérivée est strictement positive sur $(0,\pi)$, si bien que l’aire détermine un unique angle.

Pour calculer cet angle, poser $F(q)=q-\sin q-\pi(3-\sqrt5)$. Partir de $[0,\pi]$, tester $F$ au milieu et garder à chaque fois la moitié qui contient le changement de signe. La dichotomie donne $\theta\simeq 2{,}7664077794$ radians. En multipliant par $648000/\pi$, on obtient environ $570612{,}5646$ secondes d’arc. On retire $158\times3600$ puis $30\times60$ pour isoler les secondes.

Pour certifier le dernier chiffre, reprendre les deux angles $158^\circ\,30'\,12{,}56''$ et $158^\circ\,30'\,12{,}57''$ en radians. Le calcul de $F$ donne respectivement $-4{,}32\times10^{-8}$ et $+5{,}04\times10^{-8}$ à trois chiffres significatifs. Le zéro se trouve entre ces deux angles, qui s’arrondissent tous deux à

$$\boxed{158^\circ\,30'\,12{,}6''.}$$

> [!PIEGE]
> Le rapport $\theta/(2\pi)$ donne la fraction du disque occupée par le secteur. Il inclut le triangle $OAB$. L’oublier diminuerait l’angle trouvé.

## Bilan

Le rayon disparaît quand on divise l’aire du segment par celle du disque. C’est pourquoi deux disques de rayons différents donnent le même angle. Une fois la monotonie établie, deux essais de signes contraires suffisent à certifier un arrondi, dès lors que les bornes s’arrondissent au même chiffre.

# École polytechnique — Composition de mathématiques (La Flèche) 1845 · Corrigé guidé

*Corrigé rédigé par IA, non officiel.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · ultrafast | 04/12/2026 | — |
| Contribution (validation) (tour 1) | GPT-6.2 Astra | high · ultrafast | 04/12/2026 | — |
| Révision (tour 1) | GPT-6.2 Astra | ultra · ultrafast | 04/12/2026 | — |

## Présentation du sujet

À La Flèche, la première demande est de déterminer le lieu du point de contact entre une famille d'ellipses et des tangentes de direction prescrite. La seconde porte sur l'équilibre d'un solide libre. Dans les deux questions, choisir des axes adaptés simplifie l'écriture des conditions.

## Tangentes parallèles à une droite donnée

> [!INDICATION]
> Placer les foyers sur l'axe horizontal. Dans toute la famille, l'écart entre les carrés des deux demi-axes reste fixe.

> [!INDICATION]
> Projeter le point de contact dans la direction normale à la tangente, puis dans la direction de la tangente elle-même.

#### Solution

Plaçons $F=(-c,0)$ et $F'=(c,0)$, avec $c>0$. Une ellipse de la famille a pour équation $x^2/a^2+y^2/b^2=1$, où $a^2=b^2+c^2$ et $b>0$. Soit $(u,v)$ une normale unitaire à la droite donnée. Au point de contact, $(x/a^2,y/b^2)$ est parallèle à cette normale. En substituant dans l'équation de l'ellipse, on trouve exactement deux points opposés,
$$x=\pm\frac{a^2u}{H},\qquad y=\pm\frac{b^2v}{H},\qquad
H=\sqrt{a^2u^2+b^2v^2}=\sqrt{b^2+c^2u^2}.$$
Dans les coordonnées orthonormées $U=ux+vy$, $V=-vx+uy$, les coordonnées de ces points sont
$$U=\pm H,\qquad V=\mp\frac{c^2uv}{H}.$$
**Le lieu est donc la partie de l'hyperbole équilatère**
$$\boxed{UV=-c^2uv,\qquad |U|>c|u|.}$$
Pour la réciproque, tout $U$ satisfaisant l'inégalité détermine $b=\sqrt{U^2-c^2u^2}>0$, puis $a=\sqrt{b^2+c^2}$. Le point de coordonnées $(U,-c^2uv/U)$ est alors le contact de l'ellipse correspondante. Lorsque $uv\ne0$, les deux arcs du lieu ont pour seule asymptote $V=0$, atteinte en limite quand $|U|\to\infty$. L'autre asymptote $U=0$ appartient à l'hyperbole complète. Les arcs retenus s'arrêtent aux deux foyers, exclus, lorsque $b\to0$.

Si la normale est horizontale, le contact se fait aux grands sommets $(\pm a,0)$ et le lieu est $y=0$, $|x|>c$. Si elle est verticale, il se fait aux petits sommets $(0,\pm b)$ et le lieu est l'axe vertical privé de l'origine. Si les deux foyers coïncident, la famille est celle des cercles de centre commun et le lieu est la droite de leur centre dirigée par la normale, privée du centre.

> [!METHODE]
> La relation entre $U$ et $V$ est nécessaire. Reconstruire une ellipse à partir d'une valeur de $U$ détermine quelles portions de la courbe sont véritablement parcourues.

## Six équations d'équilibre d'un corps solide libre

> [!INDICATION]
> Quelles actions extérieures peuvent déplacer le solide en bloc ou le faire tourner ?

> [!INDICATION]
> Écrire les composantes d'un moment autour d'un point fixe arbitraire et vérifier l'effet d'un changement d'origine.

#### Solution

Dans un référentiel galiléen, un solide libre initialement au repos demeure en équilibre si la résultante des forces extérieures et leur moment total sont nuls pendant l'équilibre. Inclure les couples extérieurs dans le moment total. Pour une force $\mathbf F_i=(X_i,Y_i,Z_i)$ appliquée à $A_i=(x_i,y_i,z_i)$ dans un trièdre orthonormé direct d'origine $O$, les trois équations de translation sont
$$\boxed{\sum_iX_i=0,\qquad \sum_iY_i=0,\qquad \sum_iZ_i=0.}$$
Le moment d'une force est $\overrightarrow{OA_i}\mathbin{\times}\mathbf F_i$. Si $\mathbf C=(C_x,C_y,C_z)$ est la somme des couples appliqués, les trois équations de rotation sont
$$\boxed{\begin{gathered}
\sum_i(y_iZ_i-z_iY_i)+C_x=0,\\
\sum_i(z_iX_i-x_iZ_i)+C_y=0,\\
\sum_i(x_iY_i-y_iX_i)+C_z=0.
\end{gathered}}$$
La première condition empêche l'accélération du centre de masse. La seconde annule l'action de rotation. Leur nécessité et leur suffisance en statique se lisent aussi dans le travail virtuel. Une translation élémentaire arbitraire agit par le produit scalaire de la résultante avec le déplacement, une rotation élémentaire arbitraire par celui du moment avec l'angle vectoriel. Ce travail est nul pour tout déplacement rigide si, et seulement si, les six composantes sont nulles. Changer d'origine de $O$ en $O'$ retranche au moment $\overrightarrow{OO'}\times\sum_i\mathbf F_i$, qui s'annule à l'équilibre.

> [!PIEGE]
> Deux forces égales et opposées peuvent former un couple. Annuler les trois composantes de la résultante ne suffit alors pas à assurer l'équilibre.

## Bilan

Dans la recherche du lieu, la normale fixe ramène le contact à une relation entre deux projections et le paramètre $b$ vérifie la réciproque. Dans le bilan mécanique, les trois projections de la résultante et les trois projections du moment répondent aux translations et rotations possibles du solide libre.

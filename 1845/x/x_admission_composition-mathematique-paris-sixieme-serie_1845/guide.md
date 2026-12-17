# École polytechnique — Composition de mathématiques (Paris, 6e série) 1845 · Corrigé guidé

*Corrigé rédigé par IA, non officiel.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · ultrafast | 04/12/2026 | — |
| Contribution (validation) (tour 1) | GPT-6.2 Astra | high · ultrafast | 04/12/2026 | — |

## Présentation du sujet

Le point de départ de la tangente appartient déjà à un côté de l'angle. Cette position donne une tangente évidente et permet de construire la seconde par symétrie. La question numérique demande de relier une approximation de π à une borne explicite de son erreur.

## Lieu des contacts des tangentes aux cercles inscrits

> [!INDICATION]
> Une des tangentes issues de $B$ est le côté de l'angle lui-même. Quel axe échange les deux contacts du même cercle ?

> [!INDICATION]
> Prendre pour paramètre l'abscisse du pied du centre du cercle sur ce côté. La bissectrice de l'angle est le lieu de tous les centres.

#### Solution

Plaçons $OX$ sur l'axe horizontal, orientons $Oy$ du côté intérieur de l'angle et notons $B=(b,0)$, $b>0$. Si $2\alpha$ est l'ouverture de l'angle, $0<2\alpha<\pi$, posons $k=\tan\alpha>0$. Pour chaque $s>0$, le cercle inscrit aux deux côtés a pour centre $I=(s,ks)$, pour rayon $ks$ et pour contact avec le côté $OX$ le point $D=(s,0)$. Lorsque $s$ parcourt les réels positifs, cette première famille de contacts décrit toute la demi-droite $OX$ à l'exception de $O$.

Les deux triangles rectangles $BDI$ et $BMI$, où $M$ est le second contact, ont l'hypoténuse $BI$ et le rayon en commun. Les points $D$ et $M$ sont donc symétriques par rapport à la droite $BI$. Avec $h=s-b$ et $j=ks$, la réflexion du vecteur $(h,0)=\overrightarrow{BD}$ par rapport à $(h,j)=\overrightarrow{BI}$ donne le second contact
$$\boxed{M(s)=\left(b+h\frac{h^2-j^2}{h^2+j^2},\ \frac{2h^2j}{h^2+j^2}\right),\qquad h=s-b,\quad j=ks,\quad s>0.}$$
Pour tracer le lieu, choisir $D$ sur $OX$, mener sa perpendiculaire jusqu'à la bissectrice de l'angle pour obtenir $I$, puis construire le symétrique de $D$ autour de $BI$. Le paramétrage décrit exactement ces contacts, car chaque cercle inscrit possède un unique pied $D$ et, pour $s\ne b$, exactement deux tangentes issues de $B$. À $s=b$, $B$ est sur le cercle et les contacts se confondent en $B$.

La courbe du second contact est au-dessus de $OX$ sauf au passage en $B$. Elle tend vers $O$ lorsque $s\to0$, sans atteindre ce point pour un cercle de rayon positif. Lorsque $s\to\infty$, la direction de $BI$ tend vers celle de la bissectrice et celle du rayon $BM$ vers le second côté de l'angle. **Si la tangente demandée est la tangente distincte du côté, seul le lieu paramétré est à retenir, avec le cas de coïncidence en $B$ signalé.** Si le point choisi est le sommet $B=O$, les deux tangentes sont les deux côtés eux-mêmes et leurs contacts décrivent les deux demi-droites privées du sommet.

> [!METHODE]
> La réflexion donne un lieu sans équation implicite superflue. Sa réciproque découle du paramètre $s$, qui reconstruit le cercle inscrit.

## Moyens de déterminer la valeur numérique de π

> [!INDICATION]
> Encadrer la circonférence entre deux périmètres calculables. Pour un calcul plus rapide, chercher une série alternée dont l'argument soit petit.

#### Solution

Pour le cercle de rayon $1$, notons $a_n$ le demi-périmètre du polygone régulier inscrit et $b_n$ celui du polygone circonscrit. On a $a_n<\pi<b_n$. On peut commencer au carré, $a_4=2\sqrt2$ et $b_4=4$. Les relations de demi-angle, ou les triangles rectangles obtenus en bissectant l'angle au centre, donnent
$$b_{2n}=\frac{2a_nb_n}{a_n+b_n},\qquad a_{2n}=\sqrt{a_nb_{2n}}.$$
L'encadrement s'affine à chaque doublement. En effet, $a_n=n\sin(\pi/n)$ et $b_n=n\tan(\pi/n)$ tendent vers $\pi$. L'écart $b_n-a_n$ est une borne d'erreur fournie directement par le calcul à partir du carré.

Un procédé plus rapide part de $\arctan x=x-x^3/3+x^5/5-\cdots$ pour $0<x\leq1$. On l'obtient en intégrant la série géométrique de $1/(1+t^2)$ avec son reste. L'erreur après $N$ termes est au plus $x^{2N+1}/(2N+1)$. À $x=1$ on obtient $\pi/4$, avec convergence lente. Pour accélérer, poser $u=\arctan(1/5)$ et $v=\arctan(1/239)$. La formule de duplication donne $\tan(2u)=5/12$ puis $\tan(4u)=120/119$. Par la formule de soustraction, $\tan(4u-v)=1$. Comme $0<4u-v<\pi/2$, **$\pi=16\arctan(1/5)-4\arctan(1/239)$**.

Par exemple, huit termes pour $1/5$ et trois pour $1/239$ donnent une erreur inférieure à $16/(17\cdot5^{17})+4/(7\cdot239^7)<1,3\times10^{-12}$. On en tire **$\pi\simeq3,14159265359$**. Un résultat numérique s'accompagne ainsi d'un contrôle de précision, que l'on choisisse les polygones ou les séries.

> [!PIEGE]
> L'identité entre deux tangentes trigonométriques ne fixe un angle qu'à un multiple de π près. Localiser l'angle avant de conclure à l'identité de Machin.

## Bilan

Le lieu géométrique se construit avec des réflexions successives, en gardant la première tangente évidente. Pour π, les polygones donnent un encadrement élémentaire et la série des arctangentes fournit rapidement des décimales garanties.

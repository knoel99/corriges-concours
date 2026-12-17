# École polytechnique — Questions écrites à Paris 1842 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · ultrafast | 04/12/2026 | — |

## Présentation du sujet

Les deux questions écrites de Paris, imprimées à la page 385 de la revue de 1842, demandent de déterminer un lieu géométrique. Dans le triangle, les deux points mobiles sont reliés par une proportion sur les côtés. Dans l’ellipse, la donnée porte sur la longueur d’une corde et sur le diamètre qui lui est parallèle. Dans les deux cas, la réciproque précise quels points de la courbe obtenue correspondent à une construction effective.

## Questions par écrit

La première question se prête aux coordonnées affines. Dans la seconde, la distance entre deux intersections se lit sur les racines d’une équation du second degré.

### Question 1

> [!INDICATION]
> Choisir des coordonnées affines dans lesquelles les trois sommets se distinguent par une coordonnée nulle sur le côté opposé.

> [!INDICATION]
> Écrire la condition d’alignement de $M$ avec $P,a$, puis avec $Q,b$. Le même dénominateur apparaîtra dans les deux rapports imposés par l’énoncé.

#### Solution

Prenons les coordonnées barycentriques $(x,y,z)$ de $M$ par rapport à $(A,B,C)$, normalisées par $x+y+z=1$. Cela signifie simplement $M=xA+yB+zC$ en coordonnées affines. Écrivons $P=(1-s,s,0)$ et $Q=(1-t,t,0)$. Plaçons-nous d’abord dans le cas usuel de deux points distincts à l’intérieur de la base.

Sur $CA$, écrivons $a=(u,0,1-u)$, et sur $CB$, $b=(0,v,1-v)$. Alors $Ca/Aa=u/(1-u)$ et $Cb/Bb=v/(1-v)$, pour $0\leq u,v<1$. Si $z\ne0$, l’alignement de $P,M,a$ et celui de $Q,M,b$ donnent respectivement

$$\frac{Ca}{Aa}=\frac{x-(1-s)y/s}{z},\qquad \frac{Cb}{Bb}=\frac{y-tx/(1-t)}{z}.$$

En effet, une combinaison affine de $P$ et $a$ vérifie $x-(1-s)y/s=z\,u/(1-u)$, et le second calcul s’obtient sur $Qb$. La relation imposée devient donc

$$\boxed{\left(p-\frac{qt}{1-t}\right)x+\left(q-\frac{p(1-s)}s\right)y-z=0.}$$

C’est une équation de **droite** dans le plan barycentrique lorsque les données admettent un lieu non vide. Réciproquement, pour un point de cette droite hors de la base, les deux expressions précédentes donnent les rapports $r_a,r_b$. S’ils sont positifs ou nuls, prendre $u=r_a/(1+r_a)$, $v=r_b/(1+r_b)$ reconstruit les deux points sur les côtés. Ainsi la restriction aux côtés comme segments retient la portion de droite où ces rapports sont admissibles. Une paire de droites parallèles n’a pas de point de rencontre fini.

Si $P=B$ ou $Q=A$, les mêmes formules restent valables pour $s=1$ ou $t=0$ respectivement. Si $P=A$ ou $Q=B$, l’une des droites tracées est le côté fixe $CA$ ou $CB$, et le lieu éventuel est déjà porté par ce côté. Si $P=Q$, deux droites distinctes issues de ce point se coupent en ce point. Ces configurations particulières peuvent réduire le lieu annoncé.

> [!METHODE]
> En coordonnées barycentriques, le rapport de division d’un côté est le quotient des deux coordonnées non nulles. Pour le retrouver depuis un point de la droite $Pa$, retrancher un multiple de la coordonnée de $P$ qui élimine sa contribution.

### Question 2

> [!INDICATION]
> Paramétrer la sécante par la distance algébrique depuis $O$. Les deux intersections avec l’ellipse sont les racines d’un trinôme.

> [!INDICATION]
> Refaire le calcul pour la droite parallèle passant par le centre. Passer de la direction unitaire au vecteur $\overrightarrow{OM}$ à la fin.

#### Solution

Prenons pour origine le centre de l’ellipse et ses axes principaux pour axes orthonormés. Pour des demi-axes $a_0,b_0>0$, posons $H(X)=X_1^2/a_0^2+X_2^2/b_0^2$ et $B(X,Y)=X_1Y_1/a_0^2+X_2Y_2/b_0^2$. L’ellipse a pour équation $H(X)=1$. Notons $o$ le vecteur du point fixe et $u$ un vecteur directeur unitaire de la sécante. Les abscisses des intersections vérifient

$$H(u)\lambda^2+2B(o,u)\lambda+H(o)-1=0.$$

Posons $\Delta(u)=B(o,u)^2+(1-H(o))H(u)$. Pour une sécante véritable $\Delta(u)>0$. La différence des racines donne $mm'=2\sqrt{\Delta(u)}/H(u)$, tandis que le diamètre parallèle, obtenu en prenant $o=0$, a pour longueur $aa'=2/\sqrt{H(u)}$. Ainsi $OM=(aa')^2/mm'=2/\sqrt{\Delta(u)}$. Pour $X=\overrightarrow{OM}=\pm OM\,u$, l’homogénéité de degré deux donne l’équation du lieu,

$$\boxed{B(o,X)^2+\bigl(1-H(o)\bigr)H(X)=4.}$$

Réciproquement, tout $X$ satisfaisant cette équation est non nul. Avec $u=X/\|X\|$, on a $\Delta(u)=4/\|X\|^2>0$. Cette direction donne bien une sécante et la longueur prescrite est $\|X\|$.

Pour identifier la conique, divisons les deux coordonnées par les demi-axes puis tournons ces coordonnées initialement réduites de façon que le vecteur réduit de $o$ s’écrive $(h,0)$, avec $h^2=H(o)$. Si $(U,V)$ désigne le vecteur $X$ dans ces coordonnées, l’équation est $U^2+(1-h^2)V^2=4$. **Le lieu est une ellipse si $O$ est intérieur, une hyperbole s’il est extérieur, et deux droites parallèles si $O$ appartient à l’ellipse.** Dans le cas central $h=0$, le lieu dans les coordonnées d’origine est l’ellipse de départ dilatée d’un facteur deux autour du centre.

> [!PIEGE]
> Le diamètre est la corde passant par le centre, parallèle à la sécante choisie. Lorsque $O$ est extérieur à l’ellipse, certaines directions ne donnent aucune corde réelle. La condition $\Delta(u)>0$ les élimine automatiquement.

## Bilan

Pour éliminer des points auxiliaires, écrire les rapports directement en fonction du point cherché. Pour éliminer une direction variable, exprimer les longueurs des deux cordes dans la même paramétrisation. Le contrôle réciproque distingue la courbe algébrique complète de la partie réellement accessible.

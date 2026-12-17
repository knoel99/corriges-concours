# École polytechnique — Composition de mathématiques (Paris, 4e série) 1845 · Corrigé guidé

*Corrigé rédigé par IA, non officiel.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · ultrafast | 04/12/2026 | — |
| Contribution (validation) (tour 1) | GPT-6.2 Astra | high · ultrafast | 04/12/2026 | — |

## Présentation du sujet

La quatrième série parisienne réunit un problème de partage de la sphère et une identité sur deux cordes d'une ellipse. Le mot « sphère » peut désigner la surface ou, dans un usage ancien, le solide. Les deux interprétations ont des réponses différentes. Pour l'ellipse, travailler avec un foyer à la fois donne une même relation pour les deux cordes.

## Partage de la sphère

> [!INDICATION]
> La direction du plan peut être choisie librement. Quelle seule distance détermine alors les deux portions ?

> [!INDICATION]
> Exprimer d'abord la part la plus petite comme une fraction du total, puis choisir la formule de l'aire ou du volume selon ce que l'on partage.

#### Solution

Soit $R$ le rayon et $d$ la distance du centre au plan, avec $0\leq d<R$. La petite calotte a pour hauteur $h=R-d$. Si l'on partage la **surface sphérique**, l'aire de cette calotte vaut $2\pi Rh$. En effet, dans une bande de colatitude $\theta$, l'aire élémentaire $2\pi R\sin\theta\,R\,\mathrm d\theta$ égale $2\pi R$ fois l'épaisseur axiale de la bande. La petite aire doit être le tiers de $4\pi R^2$. D'où $h=2R/3$, et **tout plan situé à $R/3$ du centre convient**. Sur un rayon arbitraire, porter cette longueur puis mener le plan perpendiculaire au rayon.

Si l'on partage le **volume de la boule**, la section à la cote $z$ a pour aire $\pi(R^2-z^2)$. Le petit volume doit donc vérifier
$$\pi\int_d^R(R^2-z^2)\,\mathrm dz=\frac{4\pi R^3}{9}.$$
En posant $u=d/R$, il vient $3u-u^3=2/3$. Le membre de gauche croît strictement de $0$ à $2$ sur $[0,1]$. Écrire $u=2\sin\theta$ avec $0\leq\theta\leq\pi/6$ donne $3u-u^3=2\sin(3\theta)$. Ainsi
$$\boxed{d=2R\sin\left(\tfrac13\arcsin\tfrac13\right)\simeq0,226074\,R.}$$
Dans cette seconde lecture, placer le plan à cette distance du centre. Le plan coupe bien deux volumes dans le rapport de un à deux, alors que le plan à $R/3$ partage les aires dans ce rapport.

> [!PIEGE]
> La petite portion est le tiers du total. Le facteur deux compare la grande portion à la petite et ne compare aucune des deux au total.

## Rapport des segments de deux cordes focales

> [!INDICATION]
> Sur une corde passant par un foyer, les deux extrémités ont des directions polaires opposées.

> [!INDICATION]
> Examiner la somme des inverses des deux longueurs issues d'un même foyer, puis utiliser la propriété de définition de l'ellipse au point commun $M$.

#### Solution

Soient $a$ et $b$ les demi-axes de l'ellipse, $e$ son excentricité et $p=b^2/a=a(1-e^2)$ son paramètre focal. Prenons d'abord $F$ comme origine. Orientons l'axe polaire de sorte que le rayon d'angle $\theta$ soit $p/(1+e\cos\theta)$. Le rayon opposé a pour longueur $p/(1-e\cos\theta)$. Comme $M,F,P$ sont alignés et $F$ est intérieur à l'ellipse,
$$\frac{1}{FM}+\frac{1}{FP}=\frac2p,\qquad \frac{MF}{FP}=\frac{2MF}{p}-1.$$
La même identité pour le foyer $F'$ et la corde $MF'Q$ donne $MF'/F'Q=2MF'/p-1$. Enfin, la définition bifocale de l'ellipse donne $MF+MF'=2a$. Par addition,
$$\boxed{\frac{MF}{FP}+\frac{MF'}{F'Q}=\frac{4a}{p}-2=\frac{2(1+e^2)}{1-e^2}.}$$
Cette valeur ne dépend pas de $M$. Dans le cas circulaire, les deux foyers coïncident et chaque rapport vaut $1$, ce qui redonne $2$.

> [!METHODE]
> Sur une corde focale, la substitution $\theta\mapsto\theta+\pi$ change le signe du terme en cosinus. Additionner les inverses élimine ce terme.

## Bilan

La distance d'un plan au centre et le paramètre focal d'une ellipse sont les deux longueurs qui organisent ces problèmes. Le contrôle par la monotonie sélectionne la bonne racine du partage en volume. Le contrôle par le cercle vérifie la constante du second calcul.

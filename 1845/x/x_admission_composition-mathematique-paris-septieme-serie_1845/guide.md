# École polytechnique — Composition de mathématiques (Paris, 7e série) 1845 · Corrigé guidé

*Corrigé rédigé par IA, non officiel.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · ultrafast | 04/12/2026 | — |
| Contribution (validation) (tour 1) | GPT-6.2 Astra | high · ultrafast | 04/12/2026 | — |
| Révision (tour 1) | GPT-6.2 Astra | ultra · ultrafast | 04/12/2026 | — |

## Présentation du sujet

La septième série compare des perpendiculaires abaissées sur une droite fixe et des rayons issus du foyer d'une parabole. La position de la droite rend importante la convention de signe pour les perpendiculaires. La seconde demande porte sur le rôle de l'homogénéité dans les formules géométriques et physiques.

## Perpendiculaires à une droite fixe et corde focale

> [!INDICATION]
> Décrire les deux extrémités de la corde au moyen de rayons issus du foyer et de directions opposées.

> [!INDICATION]
> Une distance algébrique à une droite est une fonction affine du point. Séparer sa valeur au foyer de la contribution du déplacement sur chaque rayon.

#### Solution

Notons $F$ le foyer et $p>0$ le paramètre de la parabole, orientée de façon que son équation focale soit $r=p/(1+\cos\theta)$. Pour une corde focale dont les deux extrémités sont finies, les rayons $FM=r$ et $FM'=r'$ ont des directions opposées, donc
$$\frac1r+\frac1{r'}=\frac{1+\cos\theta}{p}+\frac{1-\cos\theta}{p}=\frac2p.$$
Choisissons une normale unitaire $\mathbf n$ à la droite fixe et notons $d(X)$ la distance algébrique à cette droite, mesurée dans la direction de $\mathbf n$. Si $\mathbf u$ est le vecteur unitaire de $FM$, alors
$$d(M)=d(F)+r\,\mathbf n\cdot\mathbf u,\qquad
d(M')=d(F)-r'\,\mathbf n\cdot\mathbf u.$$
En divisant et en additionnant,
$$\boxed{\frac{d(M)}{MF}+\frac{d(M')}{M'F}=\frac{2d(F)}p.}$$
C'est la constante demandée lorsque les perpendiculaires sont comptées algébriquement. Pour des longueurs ordinaires $MP$ et $M'P'$, la somme vaut $2|d(F)|/p$ si les deux extrémités sont du même côté de la droite. Leur segment contenant $F$, la valeur absolue a alors le même signe de référence aux deux extrémités.

Pour une droite quelconque et des distances toutes positives, l'assertion imprimée a besoin de cette précision. Par exemple, prendre une droite passant par $F$ avec une normale parallèle à l'axe de la parabole. Alors $MP/MF+M'P'/M'F=2|\cos\theta|$, qui vaut $0$ pour une corde perpendiculaire à l'axe et $1$ pour $\theta=\pi/3$. Ces deux cordes existent et ont leurs deux extrémités finies. **L'invariance générale porte sur les distances orientées.**

> [!PIEGE]
> Additionner systématiquement deux distances positives détruit l'annulation des deux projections quand la droite sépare les extrémités. La situation se voit immédiatement sur une droite passant par le foyer.

## Homogénéité en géométrie, en physique et en mécanique

> [!INDICATION]
> Changer l'unité d'une seule grandeur fondamentale. Quelles puissances de cette unité doivent recevoir les deux membres d'une égalité ?

#### Solution

On appelle homogène une relation dont les termes que l'on additionne ont même dimension et dont les deux membres ont même dimension. Si l'unité de longueur est changée, les nombres qui mesurent deux longueurs sont multipliés par un même facteur, ceux qui mesurent les aires par son carré et ceux qui mesurent les volumes par son cube. Une loi géométrique doit rester vraie sous ce changement. Ainsi, dans la relation $c^2=a^2+b^2$ pour un triangle rectangle, les trois termes sont des aires au sens dimensionnel. Dans l'égalité $S=\tfrac12 ab\sin\gamma$, le sinus et le coefficient sont sans dimension. Pour des figures semblables dilatées dans le rapport $\lambda$, les longueurs, aires et volumes sont dans les rapports $\lambda,\lambda^2,\lambda^3$.

En physique, on choisit des grandeurs fondamentales indépendantes. En mécanique, longueur $L$, masse $M$ et temps $T$ suffisent aux dimensions usuelles. Une vitesse a pour dimension $LT^{-1}$, une accélération $LT^{-2}$, une force $MLT^{-2}$ et un travail $ML^2T^{-2}$. La relation $x=x_0+v_0t+\tfrac12at^2$ additionne trois longueurs. Le travail $W=\mathbf F\cdot\mathbf d=Fd\cos\theta$ d’une force constante pendant un déplacement $\mathbf d$ a bien ces dimensions. Son signe dépend de l’angle $\theta$ entre les deux vecteurs. Dans une expression telle que $\sin(\omega t)$, $\omega t$ est sans dimension. Pour prendre le logarithme d'une longueur, on doit d'abord former un rapport à une longueur de référence.

L'homogénéité peut déterminer des exposants. Si, pour de petites oscillations et une amplitude fixée, la période d'un pendule simple dépend seulement de sa longueur $\ell$ et de l'accélération $g$ sous la forme $C\ell^\alpha g^\beta$, l'égalité des dimensions impose $\alpha+\beta=0$ et $-2\beta=1$. Il vient $T=C\sqrt{\ell/g}$. Elle ne détermine ni la constante sans dimension $C$ ni l'influence d'une autre grandeur sans dimension telle que l'amplitude. **L'homogénéité est un contrôle nécessaire, et non une démonstration de la loi physique.**

> [!METHODE]
> Pour tester une formule comportant une somme, examiner chaque terme de la somme avant de comparer les membres. Pour une loi de puissance, égaler séparément les exposants de chaque grandeur fondamentale.

## Bilan

Dans l'identité focale, la constante est le rapport de deux longueurs et la somme est donc sans dimension, comme elle doit l'être. Cette vérification ne détecterait cependant pas l'erreur de signe sur les perpendiculaires, d'où l'intérêt du contre-exemple géométrique.

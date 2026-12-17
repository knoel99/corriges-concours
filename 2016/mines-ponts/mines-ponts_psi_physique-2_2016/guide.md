# Mines-Ponts PSI — Physique 2 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

**Que mesure réellement un magnétomètre ?** Les quatre parties répondent à cette question en reliant un champ à une grandeur accessible : une masse, une période, une tension ou une résistance. Deux instruments sont appliqués au même champ, celui de la Terre à Paris. Leur comparaison demande de distinguer la norme du champ de sa projection sur l'axe sensible de l'instrument.

| Partie | Questions | Outils principaux |
|---|---|---|
| I — Balance de Cotton | Q1–Q4 | Moment d'une force, force de Laplace, compensation |
| II — Boussole | Q5–Q10 | Couple dipolaire, oscillateur harmonique, champ de Helmholtz, coordonnées sphériques |
| III — Sonde de Hall | Q11–Q22 | Vitesse de dérive, force de Lorentz, ALI en régime linéaire, symétries du champ propre |
| IV — Magnétorésistance | Q23–Q25 | Équation de Laplace, modèle de Drude, flux du courant |

**Gestion des 4 h.** Une répartition possible est de consacrer 30 min à la balance, 55 min à la boussole, 85 min à la sonde, 50 min à la couronne et 20 min aux vérifications. Les calculs de seuil (Q4), d'étalonnage (Q8) et de gain (Q18) sont accessibles même si une justification précédente a posé difficulté. Les points qui méritent un dessin au brouillon sont les angles en Q9, les trois directions du problème de Hall en Q12 et les connexions électriques en Q20. La calculatrice est autorisée ; conserver quelques chiffres de garde pour passer de l'étalonnage à la mesure terrestre.

## Partie I — La balance de Cotton

Le pivot permet d'éliminer une action inconnue : on ne cherche pas la réaction de l'axe, mais les moments susceptibles de faire basculer les fléaux. L'intérêt de la compensation est de comparer deux états dans **la même position**.

### Q1
> [!INDICATION]
> Isoler toutes les parties mobiles à vide. Sur quel axe projeter le théorème du moment cinétique pour ne pas avoir à connaître l'action du pivot ?

> [!INDICATION]
> Distinguer la position du centre de masse de la position de la droite d'action de son poids.

#### Solution

Prenons dans le plan du dessin un axe horizontal orienté vers la droite, d'origine $O$, et la normale sortante pour compter les moments. Le pivot parfait ne peut pas exercer de moment suivant l'axe de rotation. Il reste donc le moment du poids de l'ensemble mobile. Si sa masse est $m_b$ et l'abscisse de son centre de masse $x_G$, l'équilibre exige

$$-m_b g x_G=0.$$

On en déduit $x_G=0$. Autrement dit, **la verticale du centre de masse rencontre l'axe de rotation**. Dans le modèle plan, $G$ est sur la verticale de $O$.

Peut-on en déduire $G=O$ ? Non : plaçons par exemple $G$ un peu en dessous de $O$ sur cette verticale. Le moment est toujours nul, et l'équilibre est même stable. L'horizontalité de $C$, $O$ et $D$ ne fixe pas la hauteur de $G$. **La conclusion demandée vaut si l'on suppose en plus $G$ sur la ligne $CD$**, ou un équilibrage indifférent dans toute orientation. Cette réserve n'empêche pas de traiter Q3.

> [!METHODE]
> Un moment nul renseigne sur un bras de levier. Pour localiser un point sur sa droite d'action, il faut une autre information géométrique.

### Q2
> [!INDICATION]
> En un point de l'arc, construire le trièdre formé par le rayon, la tangente et la normale au plan du circuit. Y placer la force de Laplace.

#### Solution

Au point $P$, l'élément orienté $\mathrm d\vec\ell$ est tangent à l'arc ; le champ $\vec B$ est normal au dessin. Leur produit vectoriel est dans le plan et perpendiculaire à la tangente. La force

$$\mathrm d\vec F=i\,\mathrm d\vec\ell\times\vec B$$

est donc parallèle ou antiparallèle à $\overrightarrow{OP}$, puisque l'arc est centré en $O$. Il en résulte

$$\mathrm d\vec{\mathcal M}_O=\overrightarrow{OP}\times\mathrm d\vec F=\vec 0.$$

**Chaque arc a un moment nul à lui seul.** Le raisonnement reste valable si une partie seulement de l'arc est dans le champ : il n'y a aucune force sur le reste de l'arc.

> [!PIEGE]
> Il ne s'agit pas d'une compensation entre les forces portées par les deux arcs. On n'a besoin ni de comparer leurs rayons ni de connaître les longueurs immergées.

### Q3
> [!INDICATION]
> Chercher où s'applique la résultante d'une force uniformément répartie sur un segment rectiligne.

> [!INDICATION]
> Comparer le bilan des moments à celui de l'équilibrage à vide : quels termes sont inchangés ?

#### Solution

L'intégration de la loi de Laplace sur le segment actif donne

$$\vec F_L=i\,\overrightarrow{A_3A_4}\times\vec B.$$

Le segment est perpendiculaire au champ : la force a pour norme $i\ell B$. Son sens est vers le bas, conformément à l'abaissement observé du fléau gauche. Les forces élémentaires étant parallèles et de même intensité par unité de longueur, le moment de la distribution autour du milieu $C$ est nul. La résultante agit donc en $C$.

Choisissons pour normale positive $\hat n$ celle qui correspond à l'abaissement du fléau gauche. La distance de $O$ à la droite d'action de la résultante est $d_1$, puisque $OC$ est horizontal à l'équilibre. En tenant compte de Q2, le moment magnétique total au sens mécanique, c'est-à-dire le **moment des forces de Laplace**, est

$$\boxed{\vec{\mathcal M}_O(\text{Laplace})=i\ell B d_1\,\hat n}$$

À droite, la charge ajoutée exerce en $D$ une force vers le bas ; elle tend à faire tourner la balance en sens inverse. Le poids des parties mobiles préexistantes a le même moment que lors du réglage à vide, donc un moment axial nul. La condition d'équilibre devient $i\ell B d_1-mgd_2=0$. Ainsi

$$\boxed{B=\frac{mg}{i\ell}\frac{d_2}{d_1}}$$

> [!METHODE]
> Dans une mesure par compensation, revenir à la position de départ élimine les actions dont le moment dépend de la position, mais qui n'ont pas changé entre les deux expériences.

### Q4
> [!INDICATION]
> Remplacer dans la loi de mesure la masse ajoutée par la masse minimale décelable. Faire la conversion en kilogrammes avant le calcul.

#### Solution

La sensibilité en masse vaut $0{,}05\,\mathrm g$, soit $5\times10^{-5}\,\mathrm{kg}$. Les bras étant égaux, leur rapport disparaît :

$$B_{\min}=\frac{5\times10^{-5}\times10}{10\times0{,}05}\,\mathrm T.$$

On obtient **$B_{\min}=1\,\mathrm{mT}$**. Pour apprécier ce seuil, un champ terrestre de $50\,\mathrm{\mu T}$, pris comme ordre de grandeur, donnerait une masse vingt fois trop petite pour être détectée. Un champ de $0{,}1\,\mathrm T$ dans un entrefer donnerait au contraire un signal cent fois supérieur au seuil. La balance est donc un instrument pour des champs nettement plus élevés que le champ terrestre dans ces conditions de courant et de géométrie.

## Partie II — Utilisation d’une boussole

La boussole libre donne une direction ; la boussole **en oscillation** donne aussi une information sur l'intensité. La période dépend cependant de l'aiguille : il faut commencer par déterminer sa constante propre dans un champ connu.

### II.A — Étude générale

### Q5
> [!INDICATION]
> Orienter l'angle du champ vers le moment de l'aiguille. Vérifier le signe du couple en imaginant un petit écart positif à l'alignement.

> [!INDICATION]
> Déterminer les équilibres avant de linéariser l'équation. N'utiliser l'approximation des petits angles qu'autour de l'équilibre stable.

#### Solution

Le module du couple dipolaire vaut $M_m B|\sin\alpha|$. Pour $\alpha$ positif et petit, le couple ramène l'aiguille vers le champ : il est négatif suivant la normale $\hat n$ qui oriente l'angle. Plus généralement,

$$\vec\Gamma=\vec M_m\times\vec B=-M_m B\sin\alpha\,\hat n.$$

Le poids de l'aiguille passe par $G$, sur l'axe, et le pivot est sans frottement. La projection du théorème du moment cinétique suivant cet axe fournit

$$J\ddot\alpha+M_mB\sin\alpha=0.$$

Une aiguille au repos est en équilibre lorsque $\sin\alpha=0$. Elle est rappelée si on l'écarte légèrement de la position alignée dans le sens du champ ; elle s'éloigne au contraire de la position opposée. Ainsi **$\alpha=2k\pi$ est stable et $\alpha=(2k+1)\pi$ est instable**.

Autour de $\alpha=0$, avec l'angle en radians, $\sin\alpha\simeq\alpha$. On reconnaît l'oscillateur harmonique dont la pulsation vérifie $\omega_0^2=\kappa B$, où $\kappa=M_m/J$. La vitesse initiale nulle supprime le terme en sinus. En prenant l'extrémité positive de l'oscillation pour position initiale,

$$\boxed{\alpha(t)=\alpha_0\cos\!\left(\sqrt{\kappa B}\,t\right)}$$

La période à utiliser pour l'étalonnage est donc

$$\boxed{T=\frac{2\pi}{\sqrt{\kappa B}}}$$

Le choix de l'autre extrémité à l'instant initial change seulement le signe de $\alpha(t)$.

### Q6
> [!INDICATION]
> Utiliser un champ magnétostatique connu, par exemple celui d'un fil rectiligne infini, pour identifier l'unité du produit $\mu_0 I$.

#### Solution

Le théorème d'Ampère donne $B_{\mathrm{fil}}=\mu_0 I/(2\pi r)$ à la distance $r$ d'un fil long. Ainsi $\mu_0 I$ s'exprime en $\mathrm{T\,m}$. Pour obtenir un champ, il faut diviser ce produit par une longueur, qui est ici le rayon $R$. Cela est aussi conforme à la linéarité du champ dans l'intensité.

Parmi les quatre expressions, seule la première convient :

$$\boxed{B_0=\frac{\mu_0 I}{2R}}$$

$B_0$ est le champ au centre d'une spire isolée. Il ne faut pas encore le confondre avec le champ au milieu des deux bobines.

> [!PIEGE]
> L'analyse dimensionnelle ne démontre pas le facteur numérique $1/2$. Elle suffit ici parce que les quatre propositions n'ont pas la même dimension.

### Q7
> [!INDICATION]
> Calculer séparément le champ au centre. Pour étudier la variation relative, diviser ensuite le champ axial par cette valeur centrale.

> [!INDICATION]
> Additionner les deux développements avant d'appliquer le critère de 2 %. Repérer la première puissance qui subsiste dans l'écart.

#### Solution

Au centre, chacun des crochets de la loi de champ vaut $(1+1/4)^{-3/2}$. Le champ central $B_c$ est donc

$$B_c=2NB_0\left(\frac45\right)^{3/2}.$$

Avec l'expression de Q6, cela donne

$$\boxed{B_c=\left(\frac45\right)^{3/2}\frac{\mu_0 NI}{R}\simeq1{,}20\,\mathrm{mT}}$$

Posons $X=x/R$. Les puissances impaires s'éliminent dans la somme : le champ ne distingue pas $x$ et $-x$. Le développement fourni montre en outre l'absence de terme en $X^2$, propriété importante de l'écartement de Helmholtz. La variation relative s'écrit

$$\frac{B_c-B(x)}{B_c}=\frac{144}{125}X^4+o(X^4).$$

À cette approximation, on impose que le terme d'ordre quatre soit inférieur à $0{,}02$. La demi-largeur estimée est

$$x_{\mathrm{DL}}=R\left(\frac{125}{144}\,0{,}02\right)^{1/4}\simeq0{,}363 R.$$

**Pour $R=15\,\mathrm{cm}$, on trouve environ $-5{,}4\,\mathrm{cm}<x<5{,}4\,\mathrm{cm}$.** Il s'agit d'une estimation par développement limité. Si l'on cherche la frontière à la calculatrice dans l'expression initiale, on résout $B(x)/B_c=0{,}98$ du côté positif et on trouve $x\simeq5{,}67\,\mathrm{cm}$ ; l'autre frontière est symétrique.

> [!METHODE]
> La symétrie des deux bobines explique l'absence de pente au centre. C'est l'absence de courbure, et donc une erreur commençant seulement à l'ordre quatre, qui rend ce montage particulièrement utile pour un étalonnage.

### Q8
> [!INDICATION]
> Utiliser la loi de la période avec le champ dans lequel oscille effectivement l'aiguille. Contrôler l'unité directement avec le rapport moment magnétique sur moment d'inertie.

#### Solution

La boussole se trouve dans la zone centrale, où le champ d'étalonnage est $B_c$, et non le champ $B_0$ d'une spire. On inverse la relation de Q5 :

$$\kappa=\frac{1}{B_c}\left(\frac{2\pi}{T}\right)^2.$$

Avec $T=0{,}30\,\mathrm s$, le calcul donne environ $3{,}66\times10^5$ en unités SI, soit

$$\boxed{\kappa\simeq3{,}7\times10^5\,\mathrm{T^{-1}\,s^{-2}}}$$

On retrouve bien l'unité de $M_m/J$, soit $\mathrm{A\,m^2}/(\mathrm{kg\,m^2})=\mathrm{A\,kg^{-1}}$. Une vérification physique du sens de la formule est qu'à aiguille fixée, un champ plus fort produit un rappel plus intense et une période plus courte.

### II.B — Applications au champ magnétique terrestre

### Q9
> [!INDICATION]
> Faire deux constructions : au centre de la Terre pour l'angle polaire, et au point de mesure pour l'inclinaison. Où se trouve l'origine de chacun des angles ?

> [!INDICATION]
> Dans le repère local, identifier la composante tangentielle et la composante verticale descendante. Leur rapport élimine le moment dipolaire inconnu.

#### Solution

Dans le méridien magnétique, représenter l'axe du moment terrestre **vers le sud magnétique**. Le schéma de droite ci-dessous est un agrandissement tourné de façon que l'horizontale locale soit celle de la ligne imprimée.

```text
Angle au centre                      Inclinaison au point M (Paris)
             M                       u_r, verticale vers le haut
            /                                 ↑
           / rayon OM                         |
          O  ) θ                              M ─────────→ u_θ, nord magnétique
          ↓ +u_z, M_T                          \ i
          sud magnétique                        ↘ B
```

La direction $\hat u_\theta$, vers les $\theta$ croissants, est celle du nord magnétique local. Le champ y a une composante horizontale positive. À Paris, il est incliné vers le sol : sa composante radiale est négative. Si l'on pose $K=\mu_0 M_T/(4\pi R_T^3)$, la loi du dipôle donne

$$\begin{aligned}
B_r&=2K\cos\theta,\\
B_\theta&=K\sin\theta.
\end{aligned}$$

L'inclinaison $i$ étant comptée positivement vers le bas, on obtient $\tan i=-2\cot\theta$. Pour choisir la branche, introduisons la latitude magnétique $\lambda_m=\theta-90^\circ$, positive dans l'hémisphère nord. Alors $\tan i=2\tan\lambda_m$, d'où

$$\boxed{\theta=90^\circ+\arctan\!\left(\frac{\tan64^\circ}{2}\right)\simeq135{,}7^\circ}$$

La latitude magnétique est donc d'environ $45{,}7^\circ$, alors que la latitude géographique est $48^\circ52'$. **Les axes de rotation et du dipôle ne sont pas confondus.** Une mesure de latitude magnétique en une seule ville ne suffit pas à déterminer l'orientation complète de l'axe dipolaire.

> [!PIEGE]
> Ici $\theta=0$ au **sud** magnétique. Et l'écart entre les deux latitudes calculées à Paris n'est pas, en général, l'angle entre les deux axes terrestres.

### Q10
> [!INDICATION]
> Avec le pivot vertical, décomposer le champ en deux vecteurs. Pour chacun, examiner la projection du couple sur l'axe libre.

> [!INDICATION]
> Utiliser l'inclinaison pour passer à la norme totale. Pour le moment terrestre, on peut aussi exploiter directement la composante tangentielle du dipôle.

#### Solution

Quand l'aiguille tourne horizontalement, son moment magnétique est horizontal. Son produit vectoriel avec la composante verticale du champ est lui aussi horizontal : ce couple n'agit pas suivant l'axe de rotation. La période terrestre mesure donc la **composante horizontale** $B_H$. En notant $T_P$ la période à Paris,

$$B_H=\frac{4\pi^2}{\kappa T_P^2}.$$

Pour ne pas réintroduire l'arrondi sur $\kappa$, on peut comparer directement la période $T_P=2{,}31\,\mathrm s$ à celle $T_c=0{,}30\,\mathrm s$ de l'étalonnage :

$$B_H=B_c\left(\frac{T_c}{T_P}\right)^2\simeq20{,}2\,\mathrm{\mu T}.$$

La deuxième mesure, aiguille alignée sur le champ dans le méridien, donne $B_H=B\cos i$. On obtient

$$\boxed{B\simeq46\,\mathrm{\mu T}}$$

La composante $B_\theta$ de la formule dipolaire est précisément $B_H$. En négligeant l'altitude et en prenant $R_T=6{,}4\times10^6\,\mathrm m$,

$$\boxed{M_T=\frac{4\pi R_T^3}{\mu_0}\frac{B_H}{\sin\theta}\simeq7{,}6\times10^{22}\,\mathrm{A\,m^2}}$$

> [!METHODE]
> Une mesure de période autour d'un axe fixe renseigne sur le couple **projeté sur cet axe**. Elle ne mesure le champ total que si toute la composante utile du champ est dans le plan de rotation.

## Partie III — Utilisation d’une sonde à effet Hall

La plaquette transforme une déviation des porteurs en différence de potentiel. Il faut ensuite mesurer cette tension **entre deux contacts**, sans fixer artificiellement leur potentiel ni en extraire de courant. Ces deux exigences conduisent à deux fonctions électroniques distinctes.

### Q11
> [!INDICATION]
> Identifier la surface que traverse le courant, et non la plus grande face de la plaquette. Distinguer le sens du courant conventionnel de celui du déplacement des électrons.

#### Solution

Le courant circule de la face 1 vers la face 3, sur la longueur $b$. La section perpendiculaire à $\hat u_x$ a pour largeur $a$ et pour épaisseur $c$. La densité de courant uniforme vaut donc

$$j=\frac{I_0}{ac}\simeq1{,}67\times10^4\,\mathrm{A\,m^{-2}}.$$

La densité de charge mobile est $nq=-ne$, si bien que le courant et la vitesse moyenne vérifient $\vec j=-ne\vec v$. On trouve

$$\boxed{\vec v=-\frac{I_0}{neac}\,\hat u_x}$$

Avec $n=3{,}30\times10^{18}\,\mathrm{m^{-3}}$ et $I_0=10\,\mathrm{mA}$, cela donne **$v\simeq3{,}16\times10^4\,\mathrm{m\,s^{-1}}$**. Il s'agit de la vitesse moyenne de transport de charge, et non de la vitesse d'agitation des électrons.

### Q12
> [!INDICATION]
> Appliquer la force de Lorentz avec le signe de la charge. Pour contrôler le double signe, on peut aussi exprimer $q\vec v$ en fonction de la densité de courant.

#### Solution

Notons $v$ la norme positive trouvée en Q11. Avant que la séparation des charges ne la compense, la force magnétique est

$$\vec F_m=q\,\vec v\times\vec B=evB\,\hat u_z.$$

En effet, la vitesse est suivant $-\hat u_x$ et le champ suivant $+\hat u_y$ ; le signe de la charge renverse le produit vectoriel ainsi obtenu. Les électrons sont donc déviés vers le côté des $z$ croissants. Comme ils ne peuvent pas quitter la plaquette, ils y créent un excès de charge négative. Sur le côté opposé, le déficit d'électrons laisse une charge positive.

Avec **$+\hat u_z$ dirigé de 2 vers 4**, les signes sont donc **négatif sur 4, positif sur 2**.

> [!METHODE]
> Utiliser $\vec F_m=(\vec j\times\vec B)/n$ permet ici de trouver le sens de la force sans ambiguïté. Il faut ensuite se rappeler que les particules qui s'accumulent portent une charge négative.

### Q13
> [!INDICATION]
> Une fois le régime permanent atteint, que vaut la composante transverse de l'accélération ? Écrire la compensation des forces dans cette direction seulement.

> [!INDICATION]
> Passer du champ électrique à la tension en intégrant entre les deux contacts dans l'ordre imposé par la définition de $u_h$.

#### Solution

Le champ créé par les charges de surface va de la face positive vers la face négative, donc vers $+\hat u_z$. Il exerce sur les électrons une force vers $-\hat u_z$. Aucun courant ne traversant les contacts de mesure idéaux, la vitesse stationnaire reste longitudinale ; la projection transverse du bilan des forces est

$$0=-eE_h+evB.$$

Ainsi $E_h=vB=I_0 B/(neac)$. Ce champ n'est pas le champ longitudinal responsable du courant. Pour des prises opposées à la même abscisse $x$, le déplacement de 2 vers 4 est de longueur $a$ suivant $\hat u_z$, et seul le champ transverse intervient :

$$V_4-V_2=-\int_2^4\vec E_h\cdot\mathrm d\vec\ell=-aE_h.$$

On obtient la loi de conversion

$$\boxed{u_h=\gamma B,\qquad \gamma=-\frac{I_0}{nec}\simeq-94{,}7\,\mathrm{V\,T^{-1}}}$$

Le signe se contrôle sans calcul : pour $B$ suivant $+\hat u_y$, la face 4 est négative et son potentiel est inférieur à celui de la face 2. Pour une orientation quelconque du champ, c'est sa composante algébrique $B_y$ qui intervient dans cette mesure transverse.

> [!METHODE]
> La largeur $a$ diminue la vitesse des porteurs à courant fixé, mais augmente la distance d'intégration du champ électrique dans le même rapport. C'est donc l'épaisseur $c$, et non $a$, qui reste dans la sensibilité en tension.

### Q14
> [!INDICATION]
> Repérer les deux nœuds entre lesquels le régulateur maintient une tension fixe. Puis faire le bilan des courants au point $A$, en respectant le sens donné pour $I_c$.

#### Solution

La broche $c$ étant au potentiel de $A$, la résistance placée entre $s$ et $A$ a en permanence $u=5\,\mathrm V$ à ses bornes. Elle apporte au point $A$ un courant $u/R$. Ce courant se sépare : $I_c$ entre dans le régulateur par $c$ et $I_0$ part dans la plaquette. Par conséquent,

$$\frac{u}{R}=I_0+I_c.$$

La valeur à choisir est

$$\boxed{R=\frac{5}{10^{-2}+10^{-8}}\,\Omega\simeq500\,\Omega}$$

Le courant de la broche commune ne change pas la valeur arrondie. Les $9\,\mathrm V$ alimentent le régulateur ; ils ne constituent pas la tension aux bornes de $R$. En pratique, l'indépendance du courant vis-à-vis de la charge suppose que la tension d'alimentation permette encore au régulateur de maintenir ses $5\,\mathrm V$.

### Q15
> [!INDICATION]
> Suivre physiquement le fil de masse : à quelle borne du circuit de courant est-il déjà relié ? Où faudrait-il le brancher pour que l'entrée simple mesure la tension de Hall ?

#### Solution

Un amplificateur non inverseur mesure $u_e=V_{e+}-V_M$. Pour obtenir $u_e=V_4-V_2$ en reliant l'entrée positive à 4, il faudrait faire de la face 2 la masse de l'amplificateur. Mais si la masse est commune avec la figure 5, le retour longitudinal de la plaquette est déjà au potentiel $V_M$.

Relier aussi la face 2 à $M$ n'est donc pas un simple choix du zéro dans un calcul : **c'est ajouter un conducteur entre une prise latérale et un contact d'alimentation de la plaquette**. Cette liaison impose leur équipotentialité, crée en général un courant parasite et modifie la mesure. L'objection porte sur le montage à référence commune ; une mesure réellement flottante n'imposerait pas ce court-circuit.

### Q16
> [!INDICATION]
> Commencer par l'entrée non inverseuse du montage différentiel. Y a-t-il un diviseur de tension chargé ou non chargé ?

> [!INDICATION]
> À l'autre entrée, appliquer la loi des nœuds en gardant $V_2$ et $V_4$ comme potentiels distincts, mesurés par rapport à $M$.

#### Solution

Notons $P$ et $N$ les nœuds des entrées non inverseuse et inverseuse. Dans le modèle idéal, leurs courants d'entrée sont nuls ; grâce à la rétroaction négative en fonctionnement linéaire, $V_N=V_P$. La branche venant de 4 donne donc

$$V_P=\frac{R_2}{R_1+R_2}V_4.$$

La branche venant de 2 et la contre-réaction vérifient

$$\frac{V_2-V_N}{R_1}+\frac{u_s-V_N}{R_2}=0.$$

Isolant la sortie puis remplaçant $V_N$ par $V_P$, on trouve

$$\begin{aligned}
u_s&=\left(1+\frac{R_2}{R_1}\right)V_P-\frac{R_2}{R_1}V_2,\\
u_s&=\frac{R_2}{R_1}(V_4-V_2).
\end{aligned}$$

**Le gain pour la tension de Hall est $R_2/R_1$ ; il est supérieur à l'unité si $R_2>R_1$.** Une même tension ajoutée à $V_2$ et à $V_4$ n'apparaît pas en sortie : le problème de référence de Q15 est résolu sans relier directement une face de Hall à la masse.

> [!PIEGE]
> L'égalité des potentiels des deux entrées de l'ALI ne signifie pas que les faces 2 et 4 sont au même potentiel : il y a des résistances entre ces faces et les entrées.

### Q17
> [!INDICATION]
> Tracer le trajet d'un courant fourni par la face 4. Il ne peut pas entrer dans la broche positive de l'ALI, mais cette broche n'est pas le seul élément connecté au nœud $P$.

#### Solution

De la face 4, le courant traverse d'abord $R_1$ jusqu'à $P$, puis $R_2$ de $P$ à $M$. Ces deux résistances sont en série pour ce courant, car il n'y a pas de dérivation de courant dans la broche de l'ALI. Il vient

$$i_4=\frac{V_4}{R_1+R_2}.$$

La résistance vue entre la face 4 et la masse est donc

$$\boxed{R_{\mathrm{entrée},4}=R_1+R_2}$$

Cette valeur finie signifie que **le circuit de mesure charge la sonde**. La tension de Hall de Q13 a été calculée sans débit de courant par les prises transverses. Si la résistance d'entrée n'est pas grande devant la résistance interne de la source de signal, la tension appliquée à l'amplificateur n'est plus sa tension à vide.

### Q18
> [!INDICATION]
> Revenir à la figure 6 : cette fois, où aboutit le fil qui apporte le signal ? Pour le gain, examiner le diviseur entre la sortie et la masse.

#### Solution

Le signal est connecté directement à la broche non inverseuse de l'ALI idéal. Le courant qu'il fournit est nul : **la résistance d'entrée du montage est infinie**, indépendamment du choix du réseau de contre-réaction.

À la borne inverseuse, $R'$ est entre la sortie et la borne, tandis que $R$ est entre la borne et la masse. Leur point milieu a pour potentiel

$$V_-=\frac{R}{R+R'}u_s.$$

Comme $V_-=V_+=u_e$ en fonctionnement linéaire, on obtient

$$\boxed{A=\frac{u_s}{u_e}=1+\frac{R'}{R}}$$

Contrairement au circuit de Q17, c'est la sortie de l'ALI qui alimente le réseau de résistances, et non le signal d'entrée.

### Q19
> [!INDICATION]
> La fonction cherchée avant de soustraire les potentiels n'est pas nécessairement de les amplifier. Quel gain permettrait de conserver la loi obtenue en Q16 ?

#### Solution

Il faut présenter aux deux réseaux de l'amplificateur différentiel des copies de $V_4$ et $V_2$, sans que les courants de ces réseaux viennent des contacts de Hall. Le gain du montage de Q18 doit pour cela être voisin de 1, soit $R'/R\ll1$.

Dans la réalisation limite, on remplace $R'$ par un fil et on ne monte pas la branche $R$ vers la masse. L'entrée inverseuse est directement reliée à la sortie, d'où $u_s=u_e$. C'est le **montage suiveur de tension**. Son intérêt tient à sa résistance d'entrée infinie dans le modèle idéal : il délivre à l'étage suivant le courant nécessaire tout en recopiant le potentiel du contact.

> [!METHODE]
> La soustraction résout le problème de référence ; les suiveurs résolvent le problème de courant prélevé. Aucune de ces deux fonctions ne remplace l'autre.

### Q20
> [!INDICATION]
> Construire le circuit par fonctions : polarisation de la plaquette, lecture indépendante de chacun des deux potentiels, puis soustraction.

> [!INDICATION]
> Déduire l'orientation de la plaquette de la composante du champ qui intervient dans la tension entre 2 et 4. Vérifier ensuite le nombre de résistances et d'ALI.

#### Solution

On utilise la source de Q14 entre les faces longitudinales. Sur chaque face de Hall, on connecte uniquement une entrée de suiveur. Ce sont les sorties des suiveurs qui attaquent les résistances du montage différentiel. Voici le schéma par nœuds, avec $M$ pour masse commune :

```text
Source de courant
  +9 V ─ e du régulateur            s du régulateur ─ R ─ A
  0 V  ─ M                          c du régulateur ───── A

Élément sensible
                B_H horizontal, suivant −y (normale à la grande face)
                                   ↓
  A ─ face 1 ──[ plaquette : courant suivant +x ]── face 3 ─ M

Adaptation des deux prises de Hall
  face 4 ─ entrée + de U4     sortie S4 ─ entrée − de U4
  face 2 ─ entrée + de U2     sortie S2 ─ entrée − de U2

Soustraction
  S4 ─ R1 ─ P ─ R2 ─ M        P : entrée + de UD
  S2 ─ R1 ─ N ─ R2 ─ S        N : entrée − de UD ; S : sortie de UD
  lecture : u_s entre S et M
```

**Orientation.** Plaçons par exemple $Ox$ vertical ; la composante verticale du champ terrestre est alors parallèle à la vitesse des porteurs et ne les dévie pas. Plaçons $Oy$ horizontal dans le méridien magnétique : la norme de la projection mesurée est $B_H$. En choisissant $+\hat u_y$ opposé à $\vec B_H$, on obtient un affichage positif dans la convention $V_4-V_2$ de Q13. L'orientation inverse ne change que le signe de la sortie.

**Vérification.** Les sorties des suiveurs valent respectivement $V_4$ et $V_2$, de sorte que la loi de Q16 s'applique toujours. On compte un régulateur, **trois ALI** ($U_4$, $U_2$, $U_D$) et **cinq résistances** : une fixe le courant et quatre fixent le gain différentiel. Ni la face 4 ni la face 2 n'est reliée par un fil à la masse.

### Q21
> [!INDICATION]
> Remonter la chaîne en sens inverse : de la tension en sortie à la tension aux contacts, puis de cette tension au champ.

#### Solution

Le rapport $R_2/R_1$ vaut $1000/100=10$ et les suiveurs ont un gain unité. On divise donc par 10 la tension lue, ce qui donne $u_h=2{,}00\,\mathrm{mV}$. La norme du champ projeté sur la normale de la plaquette est

$$\boxed{B_H=\frac{|u_h|}{|\gamma|}=\frac{2{,}00\times10^{-3}}{94{,}7}\,\mathrm T\simeq21{,}1\,\mathrm{\mu T}}$$

Avec le choix de Q20, la composante algébrique $B_y$ est négative. Le module trouvé est proche des $20{,}2\,\mathrm{\mu T}$ de Q10. C'est bien à cette valeur horizontale, et non aux $46\,\mathrm{\mu T}$ du champ total, qu'il faut comparer le résultat.

### Q22
> [!INDICATION]
> Exploiter d'abord les translations de la plaque infinie. Chercher ensuite un plan de symétrie des courants passant par le point où l'on calcule le champ.

> [!INDICATION]
> Utiliser l'équation locale de Maxwell-Ampère. La symétrie par rapport au plan médian fixe la constante d'intégration.

#### Solution

Le courant uniforme a pour direction $\hat u_x$ et la distribution ne change pas lorsqu'on la translate selon $x$ ou $z$. Le champ propre, noté $\vec B'$, ne peut dépendre que de $y$.

Considérons le plan $z=\mathrm{constante}$ passant par le point étudié. La réflexion dans ce plan conserve la distribution des courants. Un champ magnétique étant un vecteur axial, il est **normal** à un tel plan en chacun de ses points. On peut donc écrire $\vec B'=B'_z(y)\hat u_z$. La réflexion dans le plan $y=0$, autre symétrie des courants, change le signe de cette composante entre les deux points symétriques. En particulier $B'_z(0)=0$.

À l'intérieur, la composante suivant $\hat u_x$ de $\operatorname{rot}\vec B'=\mu_0\vec j$ donne

$$\frac{\mathrm d B'_z}{\mathrm dy}=\mu_0\frac{I_0}{ac}.$$

Les autres composantes du rotationnel sont nulles. L'intégration, avec la condition au milieu, donne

$$\boxed{\vec B'(y)=\mu_0\frac{I_0}{ac}\,y\,\hat u_z\qquad\text{pour }|y|\le c/2}$$

La norme croît du centre aux surfaces. À l'extérieur, le courant volumique est nul et le champ du modèle infini reste constant de chaque côté, à la valeur de surface correspondante. Le maximum est

$$\boxed{B'_{\max}=\frac{\mu_0 I_0}{2a}\simeq2{,}1\,\mathrm{\mu T}}$$

Ce maximum n'est inférieur que d'un facteur dix au champ horizontal à mesurer. L'argument décisif est directionnel : le champ propre est suivant $\hat u_z$, et non $\hat u_y$. Pour des porteurs se déplaçant suivant $Ox$, il donne une force suivant $Oy$, sans composante suivant $Oz$. **Il ne crée donc pas de tension parasite entre 2 et 4 dans le modèle adopté.**

> [!PIEGE]
> Comparer les normes ne suffit pas pour conclure sur l'erreur d'un capteur de composante. Il faut projeter le champ perturbateur sur l'axe sensible.

## Partie IV — Utilisation d’une magnétorésistance

On impose maintenant une tension entre deux cylindres coaxiaux. Le champ magnétique axial peut dévier le courant vers la direction azimutale : pour calculer la résistance mesurée, il faudra distinguer le courant qui circule autour de l'axe de celui qui passe d'une électrode à l'autre.

### Q23
> [!INDICATION]
> Quel problème aux limites vérifie le potentiel dans un conducteur homogène en régime stationnaire ? Distinguer neutralité en volume et nullité de la charge totale.

> [!INDICATION]
> Examiner les transformations qui laissent inchangées les deux électrodes. Après réduction à une variable, intégrer d'abord l'équation pour $rV'(r)$.

#### Solution

En l'absence de champ magnétique, la loi d'Ohm locale dans le matériau homogène est $\vec j=\sigma\vec E$, avec une conductivité constante. La stationnarité impose $\operatorname{div}\vec j=0$ ; avec $\vec E=-\operatorname{grad}V$, il en résulte $\Delta V=0$. On retrouve cette équation en prenant le volume localement neutre dans l'équation de Poisson. **La seule neutralité globale, au sens d'une intégrale de charge nulle, ne démontrerait pas que la densité est nulle partout.**

Les conditions aux limites sont deux potentiels constants sur les surfaces cylindriques. Sans effets de bord, ces conditions, le milieu et l'équation sont invariants par rotation autour de $Oz$ et par translation suivant $Oz$. Transformer la solution par l'un de ces mouvements redonne une solution du même problème. Par unicité de la solution physique bornée, c'est la même fonction. Elle ne dépend donc ni de l'azimut ni de la hauteur.

L'équation radiale s'intègre sous la forme $rV'(r)=K$, puis $V(r)-V_1=K\ln(r/r_1)$. La condition en $r_2$ fixe $K$, et l'on trouve

$$\boxed{V(r)=V_1+(V_2-V_1)\frac{\ln(r/r_1)}{\ln(r_2/r_1)}}$$

La dérivation donne

$$\boxed{\vec E(r)=\frac{V_1-V_2}{r\ln(r_2/r_1)}\,\hat u_r}$$

L'intensité est la valeur absolue du coefficient de $\hat u_r$. Si le cylindre intérieur est au potentiel le plus élevé, le champ pointe bien vers l'extérieur.

> [!METHODE]
> Une solution construite en supposant une symétrie est *une* solution. L'unicité du problème aux limites permet d'affirmer qu'il n'y en a pas une autre qui briserait cette symétrie.

### Q24
> [!INDICATION]
> Écrire le bilan stationnaire de Drude avant toute projection. Dans la partie magnétique de la force, bien conserver le signe de la charge électronique.

> [!INDICATION]
> Éliminer la composante azimutale de la vitesse entre les deux équations du plan. Le rapport $eB/\lambda$ est sans dimension.

#### Solution

Dans la loi de transport locale de Drude, la vitesse de dérive stationnaire est fixée par la compensation de la force électromagnétique et du frottement :

$$\vec 0=-e(\vec E+\vec v\times\vec B)-\lambda\vec v.$$

Notons $E_r$ la composante algébrique du champ électrique obtenue en Q23. Dans la base cylindrique directe, $\hat u_r\times\hat u_z=-\hat u_\theta$. La force magnétique couple alors les deux composantes du mouvement dans le plan de la couronne :

$$\begin{aligned}
\lambda v_r&=-eE_r-eBv_\theta,\\
\lambda v_\theta&=eBv_r,\\
\lambda v_z&=0.
\end{aligned}$$

Avec $\beta=eB/\lambda$, la deuxième équation devient $v_\theta=\beta v_r$. En la reportant dans la première, on obtient $\lambda(1+\beta^2)v_r=-eE_r$. Les coordonnées de la vitesse sont donc données par

$$\boxed{\vec v=-\frac{eE_r}{\lambda(1+\beta^2)}\left(\hat u_r+\beta\hat u_\theta\right)}$$

Pour passer au courant, on multiplie par $-ne$. En posant $\sigma_0=ne^2/\lambda$, conductivité en l'absence de champ magnétique, on trouve

$$\boxed{\vec j=\frac{\sigma_0 E_r}{1+\beta^2}\left(\hat u_r+\beta\hat u_\theta\right)}$$

La composante axiale est nulle. Pour $B=0$, on retrouve bien $\vec j=\sigma_0\vec E$. Sous champ, le courant n'est plus radial : la géométrie fermée de la couronne autorise une composante azimutale.

### Q25
> [!INDICATION]
> Choisir un cylindre coaxial entre les électrodes. Quelle composante de $\vec j$ le traverse effectivement ?

> [!INDICATION]
> Factoriser dans la résistance ce qui subsiste à champ nul, puis seulement effectuer l'application numérique en unités SI.

#### Solution

Sur le cylindre de rayon $r$ et de hauteur $h$, la normale sortante est $\hat u_r$. La composante azimutale du courant, quoique non nulle, ne traverse pas cette surface. Le flux est

$$I=\int\vec j\cdot\mathrm d\vec S=2\pi rh\,j_r.$$

En remplaçant $j_r$ par sa valeur de Q24, puis $E_r$ par celle de Q23, on trouve

$$I=\frac{2\pi hne^2}{\lambda(1+\beta^2)}\frac{V_1-V_2}{\ln(r_2/r_1)}.$$

L'absence de $r$ est un contrôle de conservation : le courant ne peut pas se perdre entre les deux électrodes. La résistance mesurée vaut donc

$$\boxed{R=\frac{\lambda\ln(r_2/r_1)}{2\pi hne^2}\left[1+\left(\frac{eB}{\lambda}\right)^2\right]}$$

Pour $B=0$, en utilisant $r_2/r_1=3$ et $h=10^{-3}\,\mathrm m$, on obtient

$$R_0=\frac{\lambda\ln 3}{2\pi hne^2}\simeq112\,\Omega.$$

La comparaison à champ nul se simplifie avant tout calcul numérique :

$$\boxed{\varepsilon=\frac{R-R_0}{R_0}=\left(\frac{eB}{\lambda}\right)^2}$$

À $1{,}0\,\mathrm{mT}$, le rapport $eB/\lambda$ vaut environ $8{,}9\times10^{-6}$, d'où **$\varepsilon\simeq7{,}9\times10^{-11}$**. Il faudrait détecter une variation d'environ $9\,\mathrm{n\Omega}$ sur une résistance dépassant $100\,\Omega$. Avec le matériau et la gamme de champs proposés, cette mesure est très peu sensible. En outre, deux champs opposés donnent la même variation, à la différence de la tension de Hall qui change de signe.

> [!PIEGE]
> Soustraire deux valeurs de $R$ et $R_0$ déjà arrondies donnerait ici zéro. Calculer directement la variation relative à partir de l'expression littérale.

## Bilan

| Instrument | Ce que donne la lecture | Contrôle décisif |
|---|---|---|
| Balance | $B$ à partir de la masse d'équilibrage | Revenir aux mêmes bras de levier ; comparer le signal au seuil en masse. |
| Boussole | Le champ dans le plan de rotation à partir de $1/T^2$ | Étalonner l'aiguille et projeter le couple suivant le pivot. |
| Sonde de Hall | La composante signée normale à la plaquette | Conserver le signe des porteurs et lire la tension en différentiel, sans charger la sonde. |
| Couronne | Le carré du champ axial à partir de la variation relative de résistance | Intégrer le flux radial et vérifier que la variation est détectable. |

Deux résultats fournissent une vérification croisée : la période de la boussole et la tension de Hall conduisent toutes deux à **environ $20\,\mathrm{\mu T}$ pour le champ horizontal**. Les méthodes à retenir sont transposables : projeter une action sur le degré de liberté réellement observé, distinguer une tension à vide d'une tension en charge, et comparer une variation au seuil de l'instrument plutôt qu'à la seule valeur nominale mesurée.

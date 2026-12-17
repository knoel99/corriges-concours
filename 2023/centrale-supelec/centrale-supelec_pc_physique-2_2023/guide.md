# Centrale-Supélec PC — Physique 2 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/e36738c0b7d08947eda545d36e03c7964a7d61be#diff-fd7b1edad611065047eb42bb7425455c33e2dd8db88ee05c51d8947a6c68f30e) |

## Présentation du sujet

**Que faut-il mesurer pour réaliser un kilogramme ou un kelvin sans les définir à partir d'un objet particulier ?** Les deux parties répondent à cette question par des chemins indépendants.

- **Partie I, Q1 à Q20.** Dans une balance de Kibble, le même champ magnétique sert à produire une force et une tension. Il faut tenir les signes dans les deux expériences, proposer une mesure interférométrique de vitesse, puis comprendre pourquoi une bobine qui se dilate ne change pas nécessairement de force au premier ordre.
- **Partie II, Q21 à Q43.** La thermodynamique relie la vitesse du son à la température. L'acoustique explique comment obtenir cette vitesse à partir des résonances d'une sphère. Les deux conditions décisives sont l'absence de source au centre et l'imperméabilité de la paroi.

**Organisation possible des 4 heures, calculatrice autorisée :** 1 h 45 pour la balance, 2 h pour la thermométrie, 15 min pour vérifier signes, unités et applications numériques. Les Q1–Q5, Q20–Q23 et Q40–Q43 sont accessibles sans avoir terminé les calculs les plus longs. Les passages qui méritent du temps de recherche sont la carte de champ (Q14–Q16) et la sélection des modes acoustiques (Q35–Q39).

## Partie I — Redéfinition du kilogramme

La pesée mobilise d'abord la statique du fléau, puis l'induction. Avant tout calcul, choisir un sens positif du courant et le conserver quand on passe de la force à la f.é.m.

### I.A – Prototype international du kilogramme

### Q1
> [!INDICATION]
> Convertir le microgramme en kilogramme avant de former le rapport. Quelles opérations peuvent ajouter ou retirer de la matière à la surface d'un métal ?

#### Solution

Le préfixe micro porte sur le **gramme** : $1\ \mathrm{\mu g}=10^{-9}\ \mathrm{kg}$. L'écart relatif en valeur absolue vaut donc

$$\boxed{\frac{|\Delta m|}{m}=\frac{35\times10^{-9}\ \mathrm{kg}}{1\ \mathrm{kg}}=3{,}5\times10^{-8}}$$

À cette échelle, des couches adsorbées d'eau ou de contaminants comptent dans la masse pesée. Un nettoyage peut enlever des dépôts ; les manipulations peuvent aussi produire une perte de matière. Ces phénomènes n'affectent pas nécessairement de la même façon le prototype et chaque copie.

> [!PIEGE]
> Un écart entre deux masses n'est pas la mesure de la dérive absolue de l'une d'elles. On ne peut même pas attribuer à partir de cet écart seul le sens d'une évolution du prototype.

### Q2
> [!INDICATION]
> Se placer successivement dans la situation du laboratoire qui conserve le prototype et de celui qui en est éloigné.

#### Solution

Le premier doit protéger un objet unique du vol, des accidents, de l'usure et de la contamination. Si l'objet évolue, sa comparaison avec lui-même ne révèle rien. Le second ne peut pas reproduire la définition localement à partir d'une expérience : il passe par une chaîne de comparaisons dont chaque maillon apporte une incertitude. **Fragilité de la référence et difficulté de diffusion de l'unité** sont donc deux inconvénients distincts.

### I.B – Principe de la balance de Kibble

**I.B.1) Phase statique**

### Q3
> [!INDICATION]
> Décider d'abord dans quel sens doit agir la force sur la bobine en examinant les moments par rapport au pivot.

> [!INDICATION]
> Regarder la spire de dessus et appliquer le produit vectoriel de Laplace en un point où le champ est dirigé vers la droite du dessin.

#### Solution

Dans ce premier montage, la masse et la bobine sont sur des bras opposés. Pour produire des moments opposés, il faut ici deux forces de **même sens vertical**. La force sur la bobine doit donc être descendante.

```text
           bobine ───────── pivot ───────── masse
              ↓ F                             ↓ mg

 Spire vue de dessus (l'axe +z entre dans la feuille) :

                        ↑ I
            axe O       • ──→ B
                     bord droit
                        ⊗ dF
```

Au point indiqué, un courant vers le haut du dessin croisé avec un champ vers la droite donne une force entrant dans la feuille. **Le courant circule en sens antihoraire vu de dessus.** Choisissons ce sens positif pour $I$. Avec une base cylindrique directe et $\vec u_z$ vers le bas, le fil est alors parcouru suivant $-\vec u_\theta$. La loi de Laplace donne

$$\mathrm d\vec F=I\,\mathrm d\vec l\times\vec B=IB\,\mathrm dl\,\vec u_z$$

Le vecteur obtenu est le même en direction et en sens sur toute la circonférence ; l'intégrale multiplie simplement $IB$ par la longueur active totale :

$$\boxed{\vec F=BlI\,\vec u_z}$$

### Q4
> [!INDICATION]
> Retrancher la condition d'équilibre à vide de la condition d'équilibre en charge. Quels moments subsistent ?

#### Solution

Soit $b$ le bras de levier de chaque force verticale supplémentaire. Cette longueur est la même des deux côtés par symétrie par rapport au plan $(yCz)$ de la figure 1. Le plan $(xCz)$ cité dans l'énoncé est une coquille. Le moment du poids ajouté a pour module $bmg$ et celui de la force de Laplace $bBlI$. Leurs signes sont contraires d'après Q3. Le retour à l'équilibre horizontal donne $bmg=bBlI$, donc

$$\boxed{m=\frac{BlI}{g}}$$

Il s'agit d'un bilan de **moments**, pas de l'annulation de la somme des deux forces : il y a aussi les réactions de la suspension.

### Q5
> [!INDICATION]
> Le diamètre fourni est un diamètre moyen de spire. En déduire d'abord la longueur totale dans le champ.

#### Solution

Une spire de diamètre $d$ a pour périmètre $\pi d$, donc $l=N\pi d$. Avec $N=600$ et $d=0{,}260\ \mathrm m$, cela donne environ $4{,}90\times10^2\ \mathrm m$ de fil actif.

La force magnétique avec $|I|=10^{-2}\ \mathrm A$ est voisine de $4{,}9\ \mathrm N$. La masse correspondante est

$$\boxed{m=\frac{BN\pi d\,|I|}{g}\simeq0{,}50\ \mathrm{kg}}$$

### Q6
> [!INDICATION]
> Prendre comme origine des charges l'état équilibré avec la tare seule. Faire deux inventaires : « côté bobine » et « côté tare ».

> [!INDICATION]
> Entre la première et la deuxième lecture de courant, quelle charge a effectivement changé du côté de la tare ?

#### Solution

La tare $M$ équilibre déjà le dispositif sans courant. Il suffit d'inventorier les **forces ajoutées** à partir de cet état. Elles sont comptées vers le bas et les bras sont ici supposés égaux.

| État | Côté bobine | Côté tare |
|---|---|---|
| Après l'ajout de $m'$ | $BlI_1$ | $m'g$ |
| Après l'ajout de $m$ | $BlI_2+mg$ | $m'g$ |

Chaque ligne donne une égalité. Ainsi $BlI_1=m'g$ tandis que $BlI_2=m'g-mg$. La différence fournit

$$\boxed{mg=Bl(I_1-I_2)}$$

La tare et la masse auxiliaire disparaissent du résultat, de même qu'un biais de force qui serait resté constant entre les deux équilibres. Autre intérêt : même avec deux bras légèrement inégaux, la **variation** du moment magnétique et le moment du poids de $m$ ont le même bras, puisque $m$ est désormais du côté de la bobine. Enfin, $m'$ permet d'éviter que tout l'effort magnétique soit fourni à une seule des deux pesées.

> [!METHODE]
> Une mesure différentielle élimine ce qui est identique dans les deux lectures. Elle n'élimine pas pour autant une variation du champ ou de la géométrie entre ces lectures.

### Q7
> [!INDICATION]
> Reporter la valeur particulière de la charge auxiliaire dans chacune des lignes de la table précédente.

#### Solution

La première pesée exige une force descendante $mg/2$. À la seconde, la masse $m$ pèse déjà du côté de la bobine : il faut une force **montante** de même module. Par conséquent,

$$\boxed{\begin{aligned}
I_1&=\frac{mg}{2Bl}\\
I_2&=-I_1
\end{aligned}}$$

La valeur absolue du courant vaut la moitié de celle du montage de Q4. De plus, la puissance dissipée par effet Joule, proportionnelle à $I^2$ à résistance donnée, est la même lors des deux lectures. Cela réduit le risque d'un écart de température qui modifierait la géométrie.

**I.B.2) Phase dynamique**

### Q8
> [!INDICATION]
> Identifier le facteur commun entre le coefficient force/courant et le coefficient tension/vitesse. Les mesures sont-elles simultanées ?

#### Solution

Associons fictivement au courant de pesée $I$ la vitesse $\vec v$ de la phase dynamique. D'après Q3, la puissance mécanique de la force de Laplace vaut

$$\mathcal P_{\mathrm L}=\vec F\cdot\vec v=BlIv$$

La f.é.m. orientée vaut $E=-Blv$. Le produit $EI$ vaut donc $-\mathcal P_{\mathrm L}$, ce qui traduit la conservation de la puissance dans le couplage électromécanique idéal. En statique, $BlI=mg$ dans le montage initial. Il en résulte

$$\boxed{EI+mgv=0}$$

Les deux termes ont la dimension d'une puissance : volt fois ampère d'un côté, force fois vitesse de l'autre. D'où **balance du watt**. Il n'y a pas conversion simultanée des deux puissances ainsi calculées : pendant la pesée, la bobine est immobile ; pendant la mesure de tension à vide, elle se déplace sans fournir le courant de pesée.

### Q9
> [!INDICATION]
> Dans un interféromètre à deux bras, où placer le miroir dont le mouvement doit être mesuré et où fixer la référence ?

> [!INDICATION]
> Suivre un rayon jusqu'au miroir mobile puis jusqu'à son retour à la séparatrice. Relier ensuite un cycle d'intensité à une variation de différence de marche.

#### Solution

1. Éclairer un **Michelson** avec le laser monochromatique. Fixer le miroir de référence au bâti et le miroir mobile à la suspension qui se déplace avec la bobine. Orienter le bras mobile parallèlement à la vitesse, en incidence normale sur son miroir.
2. Incliner légèrement le miroir de référence pour former un coin d'air. À la sortie de la séparatrice, dans la zone de recouvrement des faisceaux de retour, utiliser une lentille pour former sur le CCD une image du plan des franges près des miroirs.
3. Acquérir l'intensité sur un pixel fixe pendant la partie du mouvement à vitesse constante. Choisir une cadence supérieure à $2f_d$ et un temps de pose court devant $1/f_d$.
4. Compter $N_f$ **cycles complets** d'intensité pendant $\Delta t$. Leur fréquence est $f_d=N_f/\Delta t$.

Dans le vide, ou avec un indice pris égal à 1, le déplacement $v\Delta t$ du miroir change la différence de marche de $2v\Delta t$ à cause de l'aller-retour. Deux maxima consécutifs sont séparés par une variation de différence de marche égale à $\lambda$. Il en résulte

$$v=\frac{\lambda N_f}{2\Delta t}$$

Avec $\lambda=1064\ \mathrm{nm}$ et $f_d=3{,}76\ \mathrm{kHz}$,

$$\boxed{v=\frac{\lambda f_d}{2}=2{,}00\ \mathrm{mm\,s^{-1}}}$$

> [!PIEGE]
> Le facteur 2 vient du trajet optique, pas du comptage d'une frange claire et d'une frange sombre. Un passage clair à sombre n'est qu'un demi-cycle. En mesure de précision dans l'air, il faudrait aussi tenir compte de son indice.

### Q10
> [!INDICATION]
> Réutiliser la longueur totale de Q5. Distinguer l'amplitude mesurée et le signe de la f.é.m. orientée.

#### Solution

Pour le mouvement vers $+z$, $v>0$. Avec la convention d'orientation imposée, $E=-Blv$. La vitesse de Q9 est de l'ordre de $2\times10^{-3}\ \mathrm{m\,s^{-1}}$ ; la longueur de fil proche de $500\ \mathrm m$ explique que l'on atteigne néanmoins une tension de l'ordre du volt :

$$\boxed{E=-BN\pi d\,v\simeq-0{,}98\ \mathrm V}$$

**I.B.3) Effet d'une dilatation**

### Q11
> [!INDICATION]
> Quelle différence thermique peut-il y avoir entre une bobine parcourue par un courant et la même bobine en circuit ouvert ?

#### Solution

En phase statique, le fil résistif dissipe de la chaleur par effet Joule. Sa température peut s'élever, ce qui allonge le fil. Si la spire reste circulaire et peut se dilater, l'augmentation de sa circonférence implique celle de son rayon. Une variation de température du support ou de l'environnement peut également être transmise à la spire.

### Q12
> [!INDICATION]
> Calculer la force élémentaire avec les deux composantes du champ, puis intégrer avant de dériver.

> [!INDICATION]
> Lorsqu'on parcourt tout le cercle, lequel des vecteurs unitaires figurant dans la force élémentaire change de direction ?

#### Solution

Avec l'orientation positive fixée en Q3, $\mathrm d\vec l=-\vec u_\theta\,\mathrm dl$ et $\mathrm dl=R\,|\mathrm d\theta|$. Le produit vectoriel donne

$$\mathrm d\vec F=I\left(B_r\vec u_z-B_z\vec u_r\right)\mathrm dl$$

Les scalaires $B_r$ et $B_z$ sont constants sur **une** spire par symétrie de révolution. À deux points diamétralement opposés, les forces radiales sont opposées, tandis que les forces verticales s'ajoutent. On trouve $F_z(R,z)=2\pi I R B_r(R,z)$. Le courant et la cote sont maintenus pendant la variation de rayon :

$$\boxed{\partial_R F_z=2\pi I\,\partial_R(RB_r)}$$

> [!PIEGE]
> L'uniformité de $B_r$ le long d'une circonférence n'implique pas que $B_r$ soit le même sur une circonférence de rayon différent. Dériver uniquement le facteur de longueur $R$ ferait perdre l'effet étudié.

### Q13
> [!INDICATION]
> Chercher l'équation de Maxwell qui relie les variations spatiales des composantes du champ magnétique lui-même.

> [!INDICATION]
> Utiliser l'expression cylindrique de la divergence : le facteur $R$ de Q12 y figure déjà.

#### Solution

Le champ magnétique est à flux conservatif : son flux sortant à travers toute surface fermée est nul. La forme locale est $\operatorname{div}\vec B=0$. Dans la géométrie du sujet, il reste deux termes :

$$\frac{1}{R}\partial_R(RB_r)+\partial_z B_z=0$$

Le premier terme fournit exactement la dérivée recherchée en Q12. Par substitution,

$$\boxed{\partial_R F_z=-2\pi I R\,\partial_z B_z}$$

Pour faire apparaître une sensibilité **relative**, on multiplie par $R$ et on divise par $F_z=2\pi I R B_r$, supposé non nul :

$$\boxed{\frac{R}{F_z}\partial_R F_z=-\frac{R}{B_r}\partial_z B_z}$$

Lorsque $z$ et $I$ sont fixés, ce coefficient convertit la petite variation relative de rayon $\mathrm dR/R$ en variation relative de force $\mathrm dF_z/F_z$.

### Q14
> [!INDICATION]
> Imaginer d'abord deux spires coaxiales parcourues dans le même sens : quelle composante du champ se renforcerait au milieu ? Modifier le montage pour annuler cette composante.

> [!INDICATION]
> Utiliser la règle de la main droite sur chaque spire pour que les lignes arrivent vers le centre le long de l'axe.

#### Solution

Placer deux spires coaxiales de même rayon dans les plans $z=-a$ et $z=+a$. Les faire parcourir par des courants de même module, de sens opposés : c'est un montage **anti-Helmholtz**. Pour un champ radial **sortant**, les moments magnétiques pointent l'un vers l'autre. La spire supérieure a donc son moment vers $+z$ (le bas du dessin), l'inférieure vers $-z$.

```text
 Coupe xOz      champ autour         axe       champ autour
 z vers le bas  du brin gauche                  du brin droit

                 ↗──→──↘              │          ↙──←──↖
 spire z = −a    ↑  ⊗  ↓              ↓          ↓  ⊙  ↑
                 ↖──←──↙              │          ↘──→──↗

 plan z =  0  ←────────────────────── O ───────────────────→ x

                 ↙──←──↖              │          ↗──→──↘
 spire z = +a    ↓  ⊙  ↑              ↑          ↑  ⊗  ↓
                 ↘──→──↗              │          ↖──←──↙
                                      z ↓
```

Les symboles ⊙ et ⊗ figurent le fil en coupe, avec courant respectivement vers le lecteur et vers la feuille. Le plan médian et les plans méridiens sont des plans d'antisymétrie de la distribution de courants. Le champ magnétique est tangent à ces plans. Dans le plan médian, les composantes axiales se compensent et les contributions radiales s'ajoutent vers l'extérieur. Inverser **les deux** courants donnerait un champ radial entrant.

Dans la même coupe, les lignes proches du plan médian s'en approchent d'abord et s'en écartent ensuite pour revenir vers chaque spire. Voici l'allure à droite de l'axe. À gauche, la figure se déduit par symétrie.

```text
                       ←──────────────────╮
                                           ↑
 proche de l'axe   ↘───────→──────────────↗   loin de l'axe
 plan z = 0     O ───────────────────────────────→ x
                    ↗───────→──────────────↘
                                           ↓
                       ←──────────────────╯
```

### Q15
> [!INDICATION]
> Ne pas confondre la valeur d'une composante dans le plan médian avec sa dérivée normale à ce plan.

> [!INDICATION]
> Près de l'axe, comparer l'effet d'un petit déplacement vers la spire du bas sur chacun des deux champs axiaux. Au loin, observer comment les lignes de retour s'inclinent lorsqu'on s'écarte du plan médian.

#### Solution

Le champ dans le plan a pour caractéristiques : direction **radiale**, sens **sortant**, intensité $B_r(r,0)$ commune à tous les points d'un même cercle. Au centre il est nul : aucune direction radiale n'est privilégiée et les champs axiaux des deux spires s'annulent. Au loin son intensité tend aussi vers zéro.

- **Au centre.** Si l'on descend légèrement depuis $O$, la spire du bas, dont le champ axial est dirigé vers le haut, devient prépondérante. Celle du haut est plus éloignée et son champ vers le bas diminue. Ainsi $B_z$ décroît avec $z$ sur l'axe au voisinage du milieu. Par continuité, $\partial_zB_z(r,0)<0$ pour les petits $r$.
- **À grande distance.** Les lignes de retour s'écartent du plan médian. Juste au-dessus, le champ a une composante verticale vers le haut, donc $B_z<0$. Juste au-dessous, $B_z>0$. Comme $B_z(r,0)=0$, l'inclinaison des lignes au premier ordre en $z$ donne un gradient axial positif.

**Le gradient axial est négatif près du centre et positif à grande distance**, bien que $B_z(r,0)$ soit partout nul.

### Q16
> [!INDICATION]
> La grandeur à tracer est une force, pas l'intensité du champ. Que vaut-elle aux deux extrémités de l'intervalle des rayons ?

> [!INDICATION]
> Utiliser Q13 pour relier le changement de signe trouvé en Q15 à la pente de la courbe de force.

#### Solution

Pour $I$ fixé, la norme de la force est

$$F(R,0)=2\pi |I|R B_r(R,0)$$

Au centre, le produit $R B_r$ s'annule. Près de l'axe, sa dérivée vaut $-R\partial_z B_z$, positive et proportionnelle à $R$ au premier ordre. **La courbe démarre en $R^2$.** À grande distance, le gradient de Q15 est positif, donc $F$ décroît.

Pour comprendre son affaiblissement, considérer un tube de champ mince centré sur le plan médian. Le flux qui traverse une coupe cylindrique de rayon $R$ est proportionnel à $R B_r$ multiplié par l'épaisseur du tube. Le flux se conserve tandis que les lignes de retour s'écartent de plus en plus du plan en s'éloignant de l'axe. Le produit $R B_r$ devient donc très faible.

```text
 F
 ↑               maximum
 │               .──.
 │             .'    `─.
 │           .'         `──..
 │      _..─'                `────...
 └────────────────┬────────────────────→ R
                 Ropt
```

Sur un intervalle qui commence dans la zone de croissance et se termine dans la zone de décroissance, $F$ est continue et atteint son maximum à l'intérieur, pour un rayon $R_{\mathrm{opt}}>0$. Sa tangente y est horizontale. Pour une petite variation de rayon, le terme linéaire du développement de $F$ est donc nul. Le dessin est qualitatif : ni la position chiffrée ni l'unicité du maximum ne sont nécessaires.

### Q17
> [!INDICATION]
> Quel point de fonctionnement choisir si la grandeur réglée n'est pas parfaitement stable mais que ses fluctuations sont petites ?

#### Solution

Il faut dimensionner la spire mobile pour que son rayon nominal soit $R_{\mathrm{opt}}$, avec son plan en $z=0$. Au voisinage de ce réglage,

$$F(R_{\mathrm{opt}}+\mathrm dR,0)-F(R_{\mathrm{opt}},0)=\tfrac12\,\partial_R^2F(R_{\mathrm{opt}},0)(\mathrm dR)^2+o((\mathrm dR)^2)$$

Le défaut dû à la dilatation n'intervient plus au premier ordre. Le critère porte sur le produit **longueur active fois champ radial**, pas sur le seul maximum de $B_r$. On peut par exemple chercher expérimentalement le maximum du produit $R B_r(R,0)$ pour choisir le rayon.

### I.C – Mise en pratique de la nouvelle définition du kilogramme

### Q18
> [!INDICATION]
> Identifier sur quel dipôle on mesure $U'$ pendant la pesée et ce que mesure le voltmètre aux bornes de la bobine en mouvement.

> [!INDICATION]
> Partir de l'égalité des puissances en valeur absolue et n'introduire la formule quantique de résistance qu'à la dernière étape.

#### Solution

La tension $U'$ mesurée aux bornes de la résistance $R'$ fournit le courant de pesée par la loi d'Ohm. La tension dynamique $U$ est mesurée à vide et son module vaut celui de la f.é.m. Il vient, d'après Q8,

$$mgv=|U|\frac{|U'|}{R'}$$

Or $1/R'=\zeta e^2/h$. La relation cherchée, en termes de **tensions exprimées en volts**, est donc

$$\boxed{mh=\frac{\zeta e^2|UU'|}{gv}}$$

Pour le montage à deux pesées, on utilise dans cette formule la différence des lectures statiques aux bornes de $R'$. Les modules permettent de ne pas dépendre du branchement des voltmètres. L'intérêt de la double expérience est visible dans le résultat : ni $B$ ni la longueur du bobinage ne sont à mesurer séparément.

### Q19
> [!INDICATION]
> Dresser la liste des facteurs mesurés dans Q18 en excluant les constantes de définition du nouveau SI. Préciser la règle de combinaison choisie.

#### Solution

Une fois $h$ et $e$ fixés, $m$ est proportionnelle à $\zeta|UU'|/(gv)$. Dans le montage initial, $U'$ est une lecture unique. En notant $u_r(X)=u(X)/|X|$, la propagation au premier ordre pour des mesurages indépendants s'écrit

$$u_r(m)^2=u_r(\zeta)^2+u_r(U)^2+u_r(U')^2+u_r(g)^2+u_r(v)^2$$

Les signes des exposants de $g$ et de $v$ ne changent pas le signe de leurs contributions à la **variance**. Les trois premières incertitudes relatives sont de $10^{-9}$ et les deux dernières de $10^{-8}$. D'où

$$\boxed{u_r(m)\simeq1{,}4\times10^{-8}}$$

Si les précisions désignent plutôt des erreurs relatives maximales, la borne prudente au premier ordre est $3\times10^{-9}+2\times10^{-8}=2{,}3\times10^{-8}$. L'énoncé ne précise pas les corrélations. La conclusion commune est une précision théorique de **l'ordre de $10^{-8}$**, limitée surtout par la mécanique et la cinématique.

Pour le montage différentiel de Q18, l'incertitude sur la différence des tensions est à calculer à partir de celle des deux lectures.

### Q20
> [!INDICATION]
> Décomposer le joule-seconde en unités de base. Quelles unités figurant dans ce produit ont déjà leur définition propre ?

#### Solution

Une énergie a pour unité $\mathrm{kg\,m^2\,s^{-2}}$, donc une action, telle que $h$, a pour unité $\mathrm{kg\,m^2\,s^{-1}}$. La seconde est déduite de la fréquence du césium ; une fois la seconde définie, $c$ fixe le mètre. Il reste une seule échelle libre dans l'unité d'action : celle de masse.

Si $H$ est le **nombre exact** assigné à $h$ dans le SI, on peut lire la définition dans l'autre sens :

$$1\ \mathrm{kg}=\frac{h}{H}\,\frac{1\ \mathrm s}{(1\ \mathrm m)^2}$$

**La valeur fixée de $h$ définit le kilogramme ; la balance en fournit une réalisation expérimentale.** La valeur arrondie du formulaire sert au calcul, non à la définition exacte.

## Partie II — Redéfinition du kelvin

La première étape consiste à trouver comment la température du gaz intervient dans la célérité. La seconde est un problème d'ondes stationnaires : une fois connue la forme spatiale autorisée dans la sphère, la fréquence sert de mesure de la célérité.

### II.A – Rapide historique

### Q21
> [!INDICATION]
> Séparer la définition de l'unité d'intervalle et le choix du zéro de l'échelle Celsius.

#### Solution

Avant la réforme, la référence était le point triple de l'eau de composition isotopique spécifiée, à l'équilibre des phases solide, liquide et vapeur. Sa température thermodynamique était **par définition** $273{,}16\ \mathrm K$ ; le kelvin en était la fraction $1/273{,}16$.

Une différence de température de $1\,^\circ\mathrm C$ a la même amplitude qu'une différence de $1\ \mathrm K$. Pour les températures elles-mêmes, il faut tenir compte du décalage d'origine :

$$\frac{t}{^\circ\mathrm C}=\frac{T}{\mathrm K}-273{,}15$$

Donc **$0\,^\circ\mathrm C$ correspond à $273{,}15\ \mathrm K$** et le point triple correspondait exactement à $0{,}01\,^\circ\mathrm C$.

### Q22
> [!INDICATION]
> Une définition exacte n'élimine pas les difficultés de réalisation. Examiner successivement le contenu de la cellule, son équilibre et la lecture du thermomètre.

#### Solution

L'eau réelle peut contenir des impuretés, des gaz dissous, ou ne pas avoir la composition isotopique de référence. Dans la cellule, l'équilibre à trois phases peut être imparfait ; la pression hydrostatique dépend de la profondeur et les échanges de chaleur peuvent créer des gradients. Enfin la sonde a une profondeur d'immersion, un couplage thermique et une incertitude de lecture ; une sonde résistive peut même se chauffer légèrement pendant la mesure.

> [!PIEGE]
> Dans l'ancien SI, la température assignée au point triple de référence n'avait pas d'incertitude. C'est la température effectivement obtenue à l'emplacement de la sonde qui pouvait en différer.

### II.B – Méthode de la thermométrie acoustique à gaz

### Q23
> [!INDICATION]
> Écrire la loi des gaz parfaits une fois avec la quantité de matière et une fois avec le nombre de particules.

#### Solution

Pour $n$ moles, on écrit $pV=nRT$. Pour $N$ particules, on écrit $pV=Nk_BT$. Comme $N=nN_A$, l'identification donne

$$\boxed{R=N_A k_B}$$

Avec les données arrondies, $R\simeq8{,}31\ \mathrm{J\,mol^{-1}\,K^{-1}}$. Le facteur $N_A$ convertit ici une constante **par particule** en une constante **par mole**.

### Q24
> [!INDICATION]
> À quelle échelle comparer une fluctuation de vitesse lorsque la vitesse de repos est nulle ? Que fait-on des produits de perturbations ?

#### Solution

On développe autour d'un état homogène immobile en écrivant $p=p_0+p_1$, $\mu=\mu_0+\mu_1$ et $v=v_1$. La surpression est petite devant $p_0$, la variation de masse volumique petite devant $\mu_0$, la vitesse particulaire petite devant la célérité du son.

L'approximation acoustique retient **seulement le premier ordre** en ces perturbations : par exemple $\mu_0v_1$ est conservé, $\mu_1v_1$ ne l'est pas.

Pour relier pression et densité, on ajoute le modèle localement **isentropique** : à l'échelle d'une période, les échanges thermiques et les dissipations dans le gaz sont négligés. Cela ne signifie pas que sa température instantanée ne fluctue pas.

### Q25
> [!INDICATION]
> Écrire l'accélération d'une particule fluide avant de supprimer des termes. Quel est l'ordre du terme de convection dans un fluide initialement au repos ?

#### Solution

Sans pesanteur ni viscosité, l'accélération est due aux forces de pression :

$$\mu\left(\partial_t\vec v+(\vec v\cdot\nabla)\vec v\right)=-\nabla p$$

En une dimension le terme convectif est $v_1\partial_x v_1$, produit de deux facteurs du premier ordre. Dans le terme instationnaire, seule $\mu_0\partial_t v_1$ est du premier ordre. Enfin, $\partial_x p_0=0$ par uniformité de l'état de repos. L'équation linéarisée est

$$\boxed{\mu_0\partial_t v_1=-\partial_xp_1}$$

### Q26
> [!INDICATION]
> Dans le flux de masse, développer le produit densité fois vitesse avant d'en prendre la divergence.

#### Solution

Le taux de variation de masse dans un volume fixe est l'opposé du débit massique net sortant. Sous forme locale,

$$\partial_t\mu+\operatorname{div}(\mu\vec v)=0$$

Le repos est stationnaire, donc $\partial_t\mu=\partial_t\mu_1$. En géométrie unidimensionnelle, on développe le flux suivant $x$ sous la forme $\mu_0v_1+\mu_1v_1$ ; seul le premier terme subsiste après linéarisation. Comme $\mu_0$ est uniforme,

$$\boxed{\partial_t\mu_1=-\mu_0\partial_x v_1}$$

Le signe se vérifie physiquement : un flux dont la valeur augmente avec $x$ vide un petit intervalle de sa masse.

### Q27
> [!INDICATION]
> Partir de la définition avec le volume d'une masse donnée. Comment sont reliées la variation relative de volume et celle de masse volumique ?

#### Solution

Pour une masse de fluide donnée, $\mu V$ est constant, donc $\mathrm d\mu/\mu=-\mathrm dV/V$. À entropie constante, la définition de la compressibilité donne alors

$$\chi_S=-\frac{1}{V}\left(\frac{\partial V}{\partial p}\right)_S=\frac{1}{\mu}\left(\frac{\partial\mu}{\partial p}\right)_S$$

Autour du repos, on utilise la dérivée évaluée en $(\mu_0,p_0)$. Une fluctuation isentropique de pression $p_1$ produit donc

$$\boxed{\mu_1=\mu_0\chi_S p_1}$$

Le signe positif est attendu : une surpression correspond à une compression, donc à une densité plus élevée.

### Q28
> [!INDICATION]
> Dans les deux équations dynamiques, faire apparaître la même dérivée croisée de la vitesse pour pouvoir l'éliminer.

#### Solution

La dérivée temporelle de la continuité fait apparaître $\partial_t^2\mu_1$. Avec la dérivée spatiale de l'équation d'Euler, on obtient successivement

$$\begin{aligned}
\partial_t^2\mu_1&=-\mu_0\partial_x\partial_t v_1\\
&=\partial_x^2p_1 .
\end{aligned}$$

La fermeture isentropique permet de remplacer $\mu_1$ par $\mu_0\chi_S p_1$. Les coefficients du repos sont constants. On reconnaît alors l'équation des ondes :

$$\boxed{\partial_t^2p_1-c_s^2\partial_x^2p_1=0}$$

$$\boxed{c_s^2=\frac{1}{\mu_0\chi_S}}$$

> [!METHODE]
> Pour dériver une célérité, identifier d'une part l'inertie (ici $\mu_0$ dans Euler), d'autre part la raideur (ici $1/\chi_S$). À inertie donnée, un milieu moins compressible transmet plus vite la perturbation.

### Q29
> [!INDICATION]
> La loi des gaz parfaits donne le rapport $p_0/\mu_0$, mais pas à elle seule la dérivée isentropique. Quelle loi décrit la transformation rapide d'une masse de gaz parfait ?

#### Solution

À $\gamma$ constant, la loi de Laplace s'écrit $pV^\gamma=\mathrm{cste}$ pour une masse donnée en évolution isentropique. La différentiation logarithmique donne $\mathrm dp/p=-\gamma\,\mathrm dV/V$. Ainsi $\chi_S=1/(\gamma p_0)$ à l'état de repos. La loi des gaz parfaits fournit par ailleurs $p_0=\mu_0 RT/M$, d'où

$$\boxed{c_s=\sqrt{\frac{\gamma RT}{M}}}$$

Pour une estimation de l'air sec à $300\ \mathrm K$, on prend le modèle usuel d'environ quatre cinquièmes de diazote pour un cinquième de dioxygène en quantité de matière. On doit employer les masses molaires des **molécules**, soit environ $28$ et $32\ \mathrm{g\,mol^{-1}}$. La moyenne vaut environ $29\ \mathrm{g\,mol^{-1}}$. On utilise $\gamma\simeq1{,}4$, valeur usuelle de l'air à cette température, que l'énoncé ne fournit pas. On obtient alors

$$\boxed{c_s\simeq3{,}5\times10^2\ \mathrm{m\,s^{-1}}}$$

> [!PIEGE]
> Maintenir $T$ constante pendant la différentiation conduirait à la compressibilité isotherme. La température $T$ dans la formule finale est celle de l'état de repos, pas une contrainte isotherme sur l'onde.

### Q30
> [!INDICATION]
> Revoir à la fois le choix de $\gamma$ et celui de $M$ en passant de l'air à l'hélium.

#### Solution

L'hélium est un gaz monoatomique ; dans le modèle parfait, ses capacités molaires vérifient $C_{V,m}=3R/2$ et $C_{p,m}=5R/2$. Leur quotient vaut $5/3$. Il faut utiliser $M_{\mathrm{He}}=4{,}0\times10^{-3}\ \mathrm{kg\,mol^{-1}}$ et la température du **point triple**, $273{,}16\ \mathrm K$. Ainsi,

$$\boxed{c_s=\sqrt{\frac{5RT}{3M_{\mathrm{He}}}}\simeq9{,}7\times10^2\ \mathrm{m\,s^{-1}}}$$

Cette valeur bien plus grande que celle de l'air est cohérente : à température donnée, la célérité varie comme l'inverse de la racine de la masse molaire, à $\gamma$ fixé.

### Q31
> [!INDICATION]
> Faire apparaître une masse par particule au lieu d'une masse par mole. Quelle grandeur thermique était disponible comme référence dans l'ancien SI ?

#### Solution

En remplaçant $R$ par $N_Ak_B$ dans Q29, la loi de célérité devient $c_s^2=\gamma k_BT/m_{\mathrm{at}}$, où $m_{\mathrm{at}}=M/N_A$ est la masse d'un atome pour le gaz rare. Elle s'inverse en

$$\boxed{k_B=\frac{m_{\mathrm{at}}c_s^2}{\gamma T}}$$

Avec une masse atomique connue, $\gamma=5/3$ et une cellule réalisant la température du point triple, la mesure de la célérité donne $k_B$. Le modèle théorique est celui d'un gaz parfait : pour l'appliquer en métrologie, il faut corriger les effets du gaz réel, par exemple en extrapolant les résultats obtenus à plusieurs pressions vers la pression nulle.

> [!METHODE]
> Lire une même équation dans les deux sens : autrefois $T$ était fixée au point triple et l'on mesurait $k_B$ ; aujourd'hui $k_B$ est fixée et cette méthode permet de mesurer $T$.

### Q32
> [!INDICATION]
> Reprendre le couplage Euler–continuité en trois dimensions. Quelle opération scalaire obtient-on en prenant la divergence du gradient de pression ?

#### Solution

Euler fait intervenir $-\nabla p_1$ et la continuité fait intervenir $\operatorname{div}\vec v_1$. Leur combinaison fait donc apparaître $\operatorname{div}(\nabla p_1)=\Delta p_1$. Dans le gaz homogène, la propagation est gouvernée par

$$\boxed{\Delta p_1-\frac{1}{c_s^2}\partial_t^2p_1=0}$$

En général $p_1$ dépend de $r,\theta,\phi,t$ et **tout le laplacien** sphérique doit être conservé. Avoir une cavité sphérique n'interdit pas des modes qui varient avec les angles ; l'énoncé choisit ensuite d'étudier seulement les modes radiaux.

### Q33
> [!INDICATION]
> Dans la formule du laplacien sphérique fournie, supprimer les termes angulaires, puis chercher quelle fonction du rayon et du temps satisfait l'équation unidimensionnelle.

#### Solution

Quand $p_1$ est indépendant des angles, le laplacien vaut $r^{-1}\partial_r^2(rp_1)$. On multiplie l'équation par $r$ ; comme $r$ ne dépend pas de $t$, on obtient pour $u=rp_1$, hors de l'origine,

$$\partial_t^2u-c_s^2\partial_r^2u=0$$

La solution de d'Alembert est

$$\boxed{rp_1=F(t-r/c_s)+G(t+r/c_s)}$$

Pour suivre un motif du premier terme, on maintient $t-r/c_s$ constant : $r$ augmente à la vitesse $c_s$. Il s'agit d'une onde sphérique divergente. Pour le second, $r$ diminue à cette vitesse : l'onde est convergente. La pression n'est pas $u$ : on divise par $r$ pour la retrouver. Cette division rend indispensable l'étude de l'origine.

### Q34
> [!INDICATION]
> Les fonctions temporelles arbitraires de Q33 peuvent être analysées fréquence par fréquence. Qu'est-ce qui autorise ensuite à additionner les réponses ?

#### Solution

La linéarité assure la superposition ; les coefficients constants dans le temps permettent de traiter chaque fréquence séparément. En prenant une composante de Fourier à la pulsation $\omega>0$, la dépendance $e^{i\omega(t-r/c_s)}$ de l'onde divergente fait apparaître $k=\omega/c_s$. Le signe de $kr$ est inversé pour l'onde convergente. La pression harmonique complexe est donc

$$\boxed{\underline p_1(r,t)=\frac{e^{i\omega t}}{r}\left(Ae^{-ikr}+Be^{ikr}\right)}$$

Les constantes complexes permettent des amplitudes et des phases initiales quelconques. On prend la partie réelle pour la pression mesurable. Les conditions aux limites sélectionneront les pulsations propres : elles ne sont pas encore imposées ici.

### Q35
> [!INDICATION]
> Choisir l'équation du premier ordre qui relie directement la vitesse au gradient de la pression connue.

> [!INDICATION]
> En dérivant par rapport au rayon, compter deux contributions pour chaque onde, pas seulement celle qui provient de sa phase.

#### Solution

Le gradient est radial. Avec la convention temporelle $e^{i\omega t}$, l'équation d'Euler se réduit à

$$i\omega\mu_0\,\underline v_r=-\partial_r\underline p_1$$

Pour la composante divergente, la dérivée de $e^{-ikr}/r$ vaut $-(1+ikr)e^{-ikr}/r^2$. Pour la convergente, il suffit de changer $k$ en $-k$. En tenant compte du signe moins dans Euler, on obtient

$$\boxed{\underline{\vec v}_1=\frac{e^{i\omega t}}{i\omega\mu_0r^2}\left[(1+ikr)Ae^{-ikr}+(1-ikr)Be^{ikr}\right]\vec u_r}$$

> [!PIEGE]
> Utiliser directement la relation vitesse–pression d'une onde plane supprimerait le terme issu de la dérivée de $1/r$. Or c'est précisément ce terme qui importe pour le débit au voisinage du centre.

### Q36
> [!INDICATION]
> Former le débit, et non la vitesse en un point. Que signifierait un débit sortant fini non nul à travers une sphère de rayon arbitrairement petit ?

#### Solution

Par symétrie, la vitesse normale est la même sur toute sphère centrée en $O$. Le débit volumique sortant est donc $4\pi r^2\underline v_r$. Le facteur d'aire compense le dénominateur $r^2$ dans Q35 et il reste, à la limite,

$$\lim_{r\to0}\underline Q_v(r,t)=\frac{4\pi e^{i\omega t}}{i\omega\mu_0}(A+B)$$

Il n'y a ni source ni puits ponctuel en $O$. La conservation de la masse dans une boule de rayon $r$ donne

$$\mu_0\underline Q_v(r,t)=-\int_{|\vec x|<r}\partial_t\underline\mu_1(\vec x,t)\,\mathrm dV$$

D'après Q27 et Q34, $\partial_t\underline\mu_1(\vec x,t)$ est au plus d'ordre $1/|\vec x|$ près de l'origine, quels que soient $A$ et $B$. Le facteur radial de l'élément de volume sphérique, proportionnel à $|\vec x|^2$, rend ce terme intégrable. L'intégrale est au plus d'ordre $r^2$. Le débit a donc une **limite nulle**, ce qui exige

$$\boxed{A+B=0}$$

La combinaison radiale devient alors $A(e^{-ikr}-e^{ikr})=-2iA\sin(kr)$. La pression est proportionnelle à $\sin(kr)/r$, dont la limite vaut $k$. Le champ de pression est bien régulier, contrairement à chacune des deux ondes prise séparément.

### Q37
> [!INDICATION]
> La paroi est rigide : quelle grandeur cinématique y est imposée ? Utiliser Euler pour traduire la condition en termes de pression.

#### Solution

Au centre, Q36 a imposé la forme régulière $\underline p_1=C e^{i\omega t}\sin(kr)/r$. Sur la paroi immobile le gaz ne peut avoir de vitesse normale. Pour un mode radial, cela s'écrit $\underline v_r(r_s,t)=0$, soit $\partial_r\underline p_1(r_s,t)=0$ d'après Euler. Or

$$\frac{\mathrm d}{\mathrm dr}\left(\frac{\sin kr}{r}\right)=\frac{kr\cos kr-\sin kr}{r^2}$$

En posant $x=kr_s$, la condition de paroi devient $x\cos x-\sin x=0$. Un zéro de $\cos x$ ne peut pas convenir ; on peut donc diviser par le cosinus et conclure :

$$\boxed{\tan x=x}$$

On retient les solutions $x>0$, avec $x=2\pi f r_s/c_s$.

> [!PIEGE]
> Une paroi rigide n'impose pas un nœud de pression. Annuler la pression au lieu de sa dérivée donnerait d'autres fréquences. Quant à $x=0$, il ne s'agit pas d'une oscillation acoustique.

### Q38
> [!INDICATION]
> Transformer les bornes proposées pour $f$ en bornes pour $x$. Sur chaque branche, étudier une différence de fonctions plutôt que d'essayer de résoudre l'équation explicitement.

> [!INDICATION]
> À haut rang, la tangente doit prendre une valeur de plus en plus grande. De quel côté de la branche cela se produit-il ?

#### Solution

Posons $H(x)=\tan x-x$. Pour $n\ge1$, sur la demi-branche qui commence en $n\pi$, on a :

- $H(n\pi)=-n\pi<0$ ;
- $H(x)\to+\infty$ lorsque $x$ tend vers $(n+1/2)\pi$ par valeurs inférieures ;
- $H'(x)=\tan^2x>0$ à l'intérieur.

Il y a donc exactement une solution $x_n$ dans l'intervalle ouvert. Il n'y en a pas dans la demi-branche suivante où $\tan x<0$, ni entre $0$ et $\pi/2$ où $H$ croît à partir de zéro. La conversion $f=c_s x/(2\pi r_s)$ fournit une résonance dans chaque intervalle demandé, plus précisément

$$\boxed{\frac{2n c_s}{4r_s}<f_n<\frac{(2n+1)c_s}{4r_s}}$$

À grand rang, écrivons $x_n=(n+1/2)\pi-\varepsilon_n$. La relation exacte donne $\cot\varepsilon_n=x_n$. Puisque $x_n$ tend vers l'infini, $\varepsilon_n$ tend vers zéro et est équivalent à $1/x_n$. Retenir l'asymptote de la branche donne ainsi l'approximation

$$\boxed{f_n\simeq\frac{(2n+1)c_s}{4r_s}\quad(n\gg1)}$$

La fréquence réelle est légèrement **inférieure** à cette estimation.

### Q39
> [!INDICATION]
> La légende de la figure 4 donne un volume et non un diamètre. Calculer le rayon de la sphère équivalente.

> [!INDICATION]
> Pour le premier mode, la calculatrice permet d'améliorer sensiblement l'estimation de grand rang : chercher la première racine non nulle dans l'intervalle déterminé en Q38.

#### Solution

On travaille dans la famille de modes **sans dépendance angulaire**, avec l'hélium à la température de Q30. Le volume $D\simeq3{,}1\times10^{-3}\ \mathrm{m^3}$ conduit au rayon

$$r_s=\left(\frac{3D}{4\pi}\right)^{1/3}\simeq0{,}0905\ \mathrm m$$

Sur $]\pi,3\pi/2[$, on peut résoudre $x\cos x-\sin x=0$ sans manipuler de fonction présentant un pôle à la borne droite. Une dichotomie ou la résolution numérique à la calculatrice donne $x_1\simeq4{,}493$. Avec la célérité trouvée pour l'hélium,

$$\boxed{f_1=\frac{c_s x_1}{2\pi r_s}\simeq7{,}7\ \mathrm{kHz}}$$

Si l'on prenait immédiatement $x_1\simeq3\pi/2$, on trouverait environ $8{,}1\ \mathrm{kHz}$ : c'est une borne haute et un ordre de grandeur correct, mais $n=1$ n'est pas un grand rang. Un autre gaz ou une autre température changerait $c_s$, donc la fréquence.

### II.C – Mise en pratique de la nouvelle définition du kelvin

### Q40
> [!INDICATION]
> Remonter la chaîne de mesure : pic de résonance, célérité, puis constante de Boltzmann. À chaque étape, quelle grandeur ou quelle correction faut-il connaître ?

#### Solution

L'équation idéale est $c_s=2\pi r_s f_n/x_n$. Elle nécessite une **longueur** et une **fréquence**, puis Q31 exige la masse des particules et la température du gaz. On peut ainsi localiser les incertitudes :

- Le rayon acoustique effectif dépend de la mesure du volume, des écarts à la sphère, de la dilatation thermique et des déformations de la paroi sous pression.
- La fréquence du mode est estimée à partir d'un pic de largeur finie. Le couplage aux capteurs et les couches limites thermiques ou visqueuses peuvent déplacer la fréquence par rapport au modèle idéal.
- La température doit être connue et suffisamment uniforme dans tout le gaz.
- La pureté chimique et la composition isotopique interviennent dans la masse molaire.
- Les interactions dans le gaz réel modifient la célérité à pression finie ; l'extrapolation à pression nulle est elle-même incertaine.

Il s'agit d'exemples de contributions physiques, pas de valeurs lues sur la photographie de l'appareil.

### Q41
> [!INDICATION]
> Comparer le budget total d'incertitude avant et après la suppression idéale d'une seule contribution. Cette suppression est déjà plus favorable qu'une amélioration réaliste de ce poste.

#### Solution

Lorsque plusieurs contributions sont indépendantes, ce sont leurs variances que l'on additionne. Pour cinq contributions d'incertitude-type relative voisine de $u$, le total est donc voisin de $\sqrt5\,u$. Supposons qu'un progrès expérimental permette de rendre une contribution entièrement négligeable. Le nouveau total est encore voisin de $\sqrt4\,u$. Le rapport nouveau/ancien vaut

$$\sqrt{\frac45}\simeq0{,}89$$

Le gain sur l'incertitude n'est que d'environ **11 %**, même dans ce scénario favorable. Le raisonnement ne postule pas de limite fondamentale à la thermométrie acoustique : il montre qu'une amélioration sensible exige désormais des progrès sur **plusieurs postes de précision comparable**, plutôt que la correction d'un seul défaut dominant.

### Q42
> [!INDICATION]
> Quelle est l'unité du produit de la constante de Boltzmann par une température thermodynamique ? Cette unité peut-elle être réalisée sans thermomètre ?

#### Solution

La constante de Boltzmann s'exprime en $\mathrm{J\,K^{-1}}$. Le joule est une unité mécanique, $\mathrm{kg\,m^2\,s^{-2}}$, déjà définie sans utiliser la température. Fixer le nombre exprimant $k_B$ en joules par kelvin revient donc à fixer l'énergie $k_B\Delta T$ associée à un intervalle de température d'un kelvin.

**Le kelvin est défini par cette conversion énergie–température** ; sa définition ne demande plus de donner une valeur exacte à la température d'une transition de phase de l'eau. Une cellule à point triple peut néanmoins rester une très bonne référence expérimentale.

### Q43
> [!INDICATION]
> Pour chaque nouvelle constante de définition, retrouver l'unité concernée, puis revenir à l'ancienne définition de cette unité. Pour l'ampère, penser à la force entre deux fils.

#### Solution

Il faut chercher **ce qui perd son statut de valeur exacte dans le SI**, non ce qu'il est devenu impossible de mesurer. Les nouvelles définitions ont précisément été choisies pour ne pas changer l'échelle des unités de façon décelable lors de la transition.

| Nouvelle référence fixée | Unité | Référence ou grandeur ancienne, maintenant mesurable |
|---|---|---|
| Constante de Planck $h$ | Kilogramme | La **masse du prototype international** était exactement $1\ \mathrm{kg}$. On peut maintenant la mesurer avec une balance raccordée à $h$. |
| Charge élémentaire $e$ | Ampère | La définition par la force entre deux courants parallèles fixait **$\mu_0$** exactement à $4\pi\times10^{-7}\ \mathrm{H\,m^{-1}}$. Elle est maintenant déterminée expérimentalement ; il en est de même de $\varepsilon_0$ puisque $c$ reste exacte. |
| Constante de Boltzmann $k_B$ | Kelvin | La **température du point triple de l'eau** de composition de référence était exactement $273{,}16\ \mathrm K$. On peut désormais la mesurer par thermométrie primaire. |
| Constante d'Avogadro $N_A$ | Mole | La **masse molaire du carbone 12** était exactement $12\ \mathrm{g\,mol^{-1}}$. La mole fixant désormais un nombre d'entités, la masse en kilogrammes d'une mole d'atomes de carbone 12 est à déterminer. |

> [!PIEGE]
> La relation $M(^{12}\mathrm C)=12M_u$ reste exacte. C'est la valeur **en unités SI** de $M_u$, autrefois exactement $1\ \mathrm{g\,mol^{-1}}$, qui ne l'est plus. De même, ce n'est pas « le kilogramme qui dérive » : c'est la masse d'un prototype que l'on peut désormais comparer à une définition indépendante.

## Bilan

- **Comparer deux expériences pour éliminer une grandeur inaccessible.** Dans la balance, la pesée fournit $Bl$ comme rapport force/courant ; le mouvement le fournit comme rapport tension/vitesse. Il faut conserver le même facteur géométrique et magnétique, d'où l'étude de la dilatation.
- **Distinguer valeur et sensibilité.** Pour rendre une mesure robuste à un défaut de rayon, il faut annuler la dérivée de $R B_r$, pas celle de $B_r$ seul. La divergence nulle du champ traduit cette condition en un gradient axial mesurable.
- **Construire un mode propre dans le bon ordre.** Établir l'équation locale, choisir la symétrie, imposer la régularité au centre, puis la condition sur la paroi. Dans la sphère c'est $rp_1$, non $p_1$, qui obéit à l'équation de d'Alembert unidimensionnelle.
- **Séparer définition et réalisation.** Une valeur fixée de $h$ ou de $k_B$ ne rend aucune pesée ni aucune thermométrie exacte. Elle détermine de quel côté de la relation physique se trouve désormais l'incertitude expérimentale.

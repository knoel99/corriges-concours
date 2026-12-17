# Centrale-Supélec MPI — Physique-chimie 2 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/77232e1086b1b4914d9d958c810cdff21b060e16#diff-657d541d680d7426976b36ec4600bc1caf52944d236a81e82dffe7756196cc0a) |

## Présentation du sujet

Un téléphone présente deux réseaux de pixels qui ne remplissent pas le même rôle : le **capteur** échantillonne une image optique, tandis que l'**écran** affiche une image pour l'œil. L'épreuve commence par ces deux systèmes, puis demande comment alimenter le téléphone et comment contrôler la température à laquelle on l'essaie.

| Partie | Questions | Démarche principale |
|---|---|---|
| I. Module photographique | Q1–Q10 | Comparer trois longueurs dans le plan image : pas du capteur, diamètre de diffraction, aberration géométrique. |
| II. Pixels de l'écran | Q11–Q26 | Relier le pas réel du réseau à une distance directement mesurable dans une figure d'interférence. |
| III. Batterie lithium-ion | Q27–Q32 | Passer du transfert d'un électron à la capacité puis à l'énergie de la batterie. |
| IV. Congélateur | Q33–Q45 | Faire un bilan de puissance, puis calculer un champ stationnaire par relaxation numérique. |

**Organisation possible des 4 heures** : 50 minutes pour I, 90 minutes pour II, 30 minutes pour III, 55 minutes pour IV et 15 minutes de vérifications. La difficulté principale est le calcul des différences de marche en réflexion. Les bilans de batterie et les questions sur la discrétisation sont abordables sans avoir terminé l'optique.

## Partie I — Étude du module photographique d'un smartphone

**I.A — Étude du capteur de l'appareil photographique**

On commence avec un objectif supposé parfait, sauf pour la diffraction. Toutes les dimensions à comparer doivent être ramenées sur le **capteur** ; une ouverture angulaire du faisceau ne peut pas être comparée directement au côté d'un pixel.

### Q1
> [!INDICATION]
> Quel est le rapport des côtés du rectangle si ses éléments sont carrés ? Chercher ensuite le triangle rectangle dont on connaît l'hypoténuse.

#### Solution

La diagonale physique indiquée vaut $d=25{,}4/3$ millimètres. On peut faire le même calcul en comptant les pas élémentaires : les deux côtés contiennent respectivement 4000 et 3000 pas, et la diagonale en représente $\sqrt{4000^2+3000^2}=5000$. Si $b$ est le côté d'un pixel,

$$b=\frac{d}{5000}\simeq1{,}69\,\mu\mathrm m.$$

En multipliant ce pas par les nombres de colonnes et de lignes, on obtient **$L=6{,}77\,\mathrm{mm}$** et **$\ell=5{,}08\,\mathrm{mm}$**. La taille demandée est une longueur, pas l'aire du pixel.

### Q2
> [!INDICATION]
> Choisir une lumière représentative de la vision diurne. Construire d'abord un angle de diffraction pour une ouverture circulaire, puis une longueur dans le plan focal.

#### Solution

Une source ponctuelle à l'infini éclaire la pupille par une onde plane. Pour une longueur d'onde $\lambda=550\,\mathrm{nm}$, dans une zone où l'œil est très sensible, le premier anneau noir entoure le centre sous le rayon angulaire $\theta_{\mathrm A}\simeq1{,}22\lambda/D$. La lentille associe à cet angle le rayon $r_{\mathrm A}\simeq f'\theta_{\mathrm A}$. En faisant intervenir le nombre d'ouverture, on obtient

$$r_{\mathrm A}=1{,}22\lambda N.$$

Numériquement, $r_{\mathrm A}\simeq1{,}48\,\mu\mathrm m$. La tache centrale s'étend de part et d'autre du centre : **son diamètre vaut environ $3{,}0\,\mu\mathrm m$**. Il varierait proportionnellement à $\lambda$ si l'on choisissait une autre couleur.

> [!PIEGE]
> $1{,}22\lambda/D$ est un rayon angulaire jusqu'au premier zéro, et non le diamètre de la tache sur le capteur. Le diamètre de pupille à utiliser est celui défini par $N$, pas nécessairement le diamètre mécanique de la lentille.

### Q3
> [!INDICATION]
> À cadrage égal, comparer la longueur représentée par un pixel de sortie à la largeur de l'image d'un point. Comparer aussi les nombres de pixels à enregistrer.

#### Solution

Supposons conservé le même champ horizontal dans les deux modes vidéo. La largeur physique $L$ est décrite par 3840 échantillons en 4K et par 1920 en full HD. Les pas correspondants sur le capteur sont proches de $1{,}76\,\mu\mathrm m$ et $3{,}53\,\mu\mathrm m$. Une tache centrale d'environ $3\,\mu\mathrm m$ s'étale sur plusieurs sites du capteur natif ; son diamètre est déjà comparable au pas ramené sur le capteur en full HD.

Le passage de la 4K au full HD divise par deux le nombre d'échantillons dans **chaque** direction, donc par quatre le nombre de valeurs de pixels avant compression. **Limiter par défaut le débit, le stockage et les traitements, avec une perte de détails moins importante que le rapport des nombres de pixels, est un choix plausible.** La comparaison avec le diamètre d'Airy n'est toutefois pas la preuve que l'échantillonnage plus fin n'apporte rien.

**I.B — Étude des aberrations géométriques dues à la lentille de l'appareil photographique**

**I.B.1 — Condition de traversée de la lentille**

Nous changeons de modèle : on suit maintenant des rayons, indépendamment de la diffraction. La forme hémisphérique est particulièrement simple parce que toute normale à la surface courbe passe par $C$.

### Q4
> [!INDICATION]
> Traiter séparément les deux dioptres. Au second, former un triangle rectangle avec le rayon de la sphère et la hauteur du rayon lumineux.

> [!INDICATION]
> Pour le passage du verre à l'air, se demander à quelle condition la loi de réfraction admet encore un angle émergent.

#### Solution

À la face d'entrée, l'incidence est normale : le rayon se poursuit horizontalement dans le verre. Appelons $I$ son point d'incidence sur la surface courbe. L'angle $i$ est l'angle du rayon intérieur avec la normale $CI$. Pour placer $t$, partir du prolongement de $CI$ dans l'air et aller jusqu'au rayon émergent, qui s'incline vers l'axe.

```text
                                  ↗ normale CI
                              ╱
rayon incident ───→│────────● I
                   │   i  ╱  ╲  t
                   │   ╱       ↘ rayon émergent
───────────────────● C─────────● S─────→ x
```

Comme $CI=R$, la hauteur de $I$ est $r=R\sin i$. Snell-Descartes impose $\sin t=n\sin i$ ; la valeur maximale possible de ce sinus est un. On en tire **$r_0=R/n\simeq2{,}63\,\mathrm{mm}$**. À l'égalité, on obtient l'émergence rasante, à comprendre comme une limite. Pour une émergence non rasante de tous les rayons, il faut $r_m<r_0$.

Le diamètre maximal correspondant est d'environ $5{,}26\,\mathrm{mm}$. Le choix **$\Phi=5{,}0\,\mathrm{mm}$** est juste en dessous : aucun rayon du faisceau axial admis par la lentille n'est en réflexion totale.

**I.B.2 — Étude des rayons proches de l'axe optique**

### Q5
> [!INDICATION]
> Décomposer la distance cherchée en l'abscisse de $I$ et le trajet horizontal supplémentaire entre $I$ et le point de hauteur nulle.

#### Solution

Plaçons l'origine en $C$ et orientons $x$ vers la droite. Le vecteur $\overrightarrow{CI}$ fait l'angle $i$ avec l'axe. On en déduit $x_I=R\cos i$ et $y_I=R\sin i$.

La normale monte de l'angle $i$ par rapport à l'axe, tandis que le rayon émergent est incliné de $t$ vers le bas par rapport à cette normale. Sa pente par rapport à l'horizontale est donc $-\tan(t-i)$.

Après un déplacement horizontal $x_{A'}-x_I$, la hauteur doit passer de $y_I$ à zéro. Il vient

$$0=y_I-(x_{A'}-x_I)\tan(t-i),$$

d'où

$$\boxed{\overline{CA'}=R\cos i+\frac{R\sin i}{\tan(t-i)}.}$$

> [!METHODE]
> L'équation d'une droite issue du point d'émergence sert deux fois : pour chercher une abscisse à hauteur nulle ici, puis une hauteur à abscisse fixée en Q8.

### Q6
> [!INDICATION]
> Le quotient de Q5 est une forme indéterminée sur l'axe. Remplacer les fonctions trigonométriques et la loi de Snell-Descartes par leurs équivalents aux petits angles.

#### Solution

Lorsque $r/R\to0$, les angles $i$ et $t$ tendent tous les deux vers zéro. De $\sin t=n\sin i$ on déduit $t=ni+o(i)$.

Le numérateur du quotient dans Q5 est donc équivalent à $Ri$, et son dénominateur à $(n-1)i$. Le terme $R\cos i$ tend, lui, vers $R$.

$$\boxed{\overline{CF'}=\frac{nR}{n-1}\simeq11{,}7\,\mathrm{mm}.}$$

Le rayon paraxial coupe ainsi l'axe à environ $7{,}7\,\mathrm{mm}$ **après** le sommet $S$. La distance mesurée depuis $C$ dans ce modèle ne doit pas être remplacée par la focale effective annoncée pour l'objectif du téléphone.

### Q7
> [!INDICATION]
> Distinguer une intersection commune à tous les rayons d'une intersection commune uniquement dans une approximation.

#### Solution

Le calcul de Q6 élimine la dépendance en $r$ seulement à la limite paraxiale. Dans les **conditions de Gauss**, les rayons admis restent près de l'axe et font de petits angles avec lui ; leurs intersections sont alors confondues à la précision du modèle. Il s'agit d'un **stigmatisme approché**, et $F'$, image du point à l'infini dans la direction de l'axe, est le **foyer principal image**. La demi-boule n'est pas rigoureusement stigmatique à pleine ouverture.

**I.B.3 — Étude de l'aberration sphérique de la lentille**

### Q8
> [!INDICATION]
> Le plan du capteur est fixé par les rayons paraxiaux. Le rayon extrême rencontre d'abord l'axe en $A'$, mais il ne s'y arrête pas.

> [!INDICATION]
> Utiliser l'angle de réfraction limite pour écrire la pente de la droite émergente, puis évaluer sa hauteur dans le plan du capteur.

#### Solution

Pour $r=r_0$, on suit le rayon limite pour lequel $\sin i=1/n$ et $t=\pi/2$. Le rayon supérieur sort selon la tangente descendante :

```text
rayon ────────→ ● I                       │ capteur
                  ╲                       │
                    ╲                     │
C ─────────────────S──●───────────────────● F′ ──→ x
                      A′ ╲                ↕ TSA
                             ╲            │
                                 ╲        │
                                     ╲    │
                                         ╲● B
```

L'impact $B$ est en dessous de $F'$. La pente est $-\cot i$, avec $\cot i=\sqrt{n^2-1}\simeq1{,}145$.

À partir de $I$, situé à environ $3{,}01\,\mathrm{mm}$ de $C$ en abscisse et $2{,}63\,\mathrm{mm}$ en hauteur, on avance jusqu'à $x_F=nR/(n-1)$. On obtient

$$y_B=r_0-(x_F-R\cos i)\sqrt{n^2-1}\simeq-7{,}3\,\mathrm{mm}.$$

**La TSA est la distance positive $F'B\simeq7{,}3\,\mathrm{mm}$.** Elle dépasse le pas de pixel d'un facteur supérieur à 4000, et le diamètre de diffraction d'un facteur voisin de 2500. Cette conclusion ne dépend pas d'un choix précis de longueur d'onde visible.

On peut vérifier le diagnostic pour l'ouverture réelle, légèrement plus petite. Au bord de la lentille, $r=\Phi/2$, $\sin i=0{,}625$ et $\sin t=0{,}950$.

En remplaçant $\cot i$ par $\tan(t-i)$ dans le calcul de l'impact, on trouve encore environ **$3{,}1\,\mathrm{mm}$ d'écart**. La forme de la lentille est donc à corriger.

> [!PIEGE]
> $A'F'$ est une aberration **longitudinale**, mesurée sur l'axe. Ce n'est pas la TSA, mesurée **dans le plan du capteur**.

**I.B.4 — Détermination du profil d'une lentille asphérique**

### Q9
> [!INDICATION]
> Partir d'un plan où les phases sont déjà égales. Pour chaque rayon, additionner les longueurs géométriques pondérées par les indices.

#### Solution

Sur la face plane, une onde plane en incidence normale a la même phase en tout point. Il suffit donc d'égaliser les chemins optiques depuis cette face jusqu'à $F'$. À la hauteur $r$, le trajet dans le verre est horizontal, de longueur $e(r)$. Sa contribution est $ne(r)$.

À la sortie, $I$ a pour coordonnées $(e(r),r)$ et $F'$ pour coordonnées $(x_F,0)$. Le segment dans l'air a pour longueur $\sqrt{(x_F-e(r))^2+r^2}$.

La référence la plus simple est le rayon axial : ses contributions sont $nR$ dans le verre et $x_F-R$ dans l'air. Comme $x_F-R=R/(n-1)$, l'équation du profil est

$$\boxed{ne(r)+\sqrt{r^2+\left(\frac{nR}{n-1}-e(r)\right)^2}=nR+\frac{R}{n-1}.}$$

### Q10
> [!INDICATION]
> Plutôt que de développer autour d'une épaisseur non nulle, introduire la diminution d'épaisseur par rapport au centre.

> [!INDICATION]
> Isoler la racine carrée, élever au carré et identifier le premier terme qui dépend de la hauteur.

#### Solution

Écrivons $e(r)=R-s$, de sorte que $s$ est petit près du sommet. Notons $d=x_F-R$, distance du sommet au foyer. L'équation devient

$$\sqrt{r^2+(d+s)^2}=d+ns.$$

Le carré donne, après élimination du terme constant et utilisation de $d(n-1)=R$,

$$r^2=2Rs+(n^2-1)s^2.$$

Sur la branche physique qui part de $s=0$, le terme linéaire en $s$ domine le terme quadratique. Ainsi $s$ est d'ordre $r^2/R$ ; le terme $s^2$ n'affecte pas le coefficient de $r^2$. On obtient

$$\frac{e(r)}{R}=1-\frac{r^2}{2R^2}+O\!\left((r/R)^4\right).$$

Or la section de la demi-boule est un cercle. Son épaisseur à la hauteur $r$, divisée par $R$, vaut $\sqrt{1-(r/R)^2}$, de développement identique jusqu'au terme quadratique. **Même sommet et même courbure près de l'axe, mais des profils différents plus loin** : on conserve la focalisation paraxiale tout en corrigeant les rayons marginaux.

## Partie II — Étude des pixels de l'écran d'un smartphone

**II.A — Estimation de la taille d'un pixel**

Il s'agit à présent des pixels d'**affichage**. La première mesure est directe sur une photographie agrandie ; la seconde, en Q26, sera indirecte et utilisera une interférence.

### Q11
> [!INDICATION]
> Le pouvoir séparateur de l'œil est donné en radians. Sous quel angle voit-on la séparation des centres de deux pixels voisins ?

#### Solution

Pour deux pixels proches de la ligne de visée à distance $d_{\mathrm{obs}}$, la séparation angulaire vaut, aux petits angles, $\theta\simeq a/d_{\mathrm{obs}}$. L'œil résout deux éléments si leur séparation angulaire est suffisamment grande ; pour ne plus les distinguer, on demande $\theta\lesssim\alpha$. La taille limite est donc

$$a_{\max}\simeq d_{\mathrm{obs}}\alpha.$$

Avec $d_{\mathrm{obs}}=30\,\mathrm{cm}$ et $\alpha=3{,}0\times10^{-4}\,\mathrm{rad}$, on trouve **$a_{\max}=9{,}0\times10^{-5}\,\mathrm m$, soit $90\,\mu\mathrm m$**. C'est un critère lié à la distance d'observation, non une propriété absolue de l'écran.

### Q12
> [!INDICATION]
> Repérer deux éléments de même couleur et de même position dans le motif périodique. Utiliser le plus grand nombre possible de périodes plutôt qu'un seul pixel.

> [!INDICATION]
> Distinguer l'incertitude de lecture sur la photographie et le facteur qui ramène la longueur mesurée à celle de l'objet.

#### Solution

Sur une reproduction à l'échelle prévue, relever deux abscisses $x_1$ et $x_2$ de motifs homologues sur une même ligne. Si $m$ est le nombre d'intervalles entre ces motifs et $L=|x_2-x_1|$, le pas apparent est $L/m$. Le grossissement linéaire étant de 10, on trouve

$$\boxed{a_{12}=\frac{L}{10m}.}$$

Pour un comptage sans ambiguïté et un grossissement pris pour exact, l'incertitude-type est $u(a_{12})=u(L)/(10m)$.

Sur papier, pour une règle de graduation $g$ et un arrondi uniforme à la graduation la plus proche, l'incertitude-type sur chaque lecture vaut $g/\sqrt{12}$. Celle de la différence de deux lectures indépendantes vaut $g/\sqrt6$. Lorsque la localisation du motif domine, des pointages répétés permettent d'estimer la dispersion de $L$.

Dans la partie claire de l'icône de batterie, on repère horizontalement 28 motifs homologues, soit 27 intervalles. Leurs centres extrêmes sont aux abscisses 378 et 525 dans le fichier image. La figure du PDF fait $100{,}0\,\mathrm{mm}$ de large pour 591 pixels d'image. Les 147 pixels d'image qui séparent les deux motifs correspondent donc à $L\simeq24{,}87\,\mathrm{mm}$ sur la page.

On estime l'erreur de chaque pointage à $\pm2$ pixels d'image, soit environ $\pm0{,}34\,\mathrm{mm}$ sur la page. Avec deux erreurs uniformes indépendantes, $u(L)\simeq0{,}28\,\mathrm{mm}$. Après division par $10m$, on trouve **$a_{12}=(92{,}1\pm1{,}0)\,\mu\mathrm m$**, avec une incertitude-type à deux chiffres significatifs. Le pas mesuré dépasse légèrement la limite de $90\,\mu\mathrm m$ estimée en Q11.

> [!PIEGE]
> Une bande rouge, verte ou bleue n'est pas nécessairement un pixel entier. De plus, le facteur 10 annoncé pour la figure ne s'applique pas à une impression ou à un affichage redimensionné arbitrairement.

**II.B — Dispositif expérimental de mesure d'un pixel**

**II.B.1 — Premier montage**

L'expérience utilise la même lentille à l'aller et au retour. Au retour, elle convertit une **direction d'observation** en une **position sur l'écran**. Cette correspondance rend mesurable la différence de marche entre pixels.

### Q13
> [!INDICATION]
> Reconnaître la conjugaison entre un point focal et un point à l'infini. Inverser le sens de parcours pour raisonner sur les rayons qui arrivent en $M$.

#### Solution

Pour obtenir un faisceau parallèle à l'axe, la source ponctuelle doit être au foyer objet dans le sens de l'aller. On place donc le trou à **une distance $f'_2$ de $\mathcal L_2$**. Avec $S=O$, sur la figure B, on part de $S$, on rejoint les points de la lentille situés en face des deux miroirs, puis on trace les deux rayons horizontaux jusqu'à $P_1$ et $P_2$.

```text
 P₂ ●←──────────────●           │
                    │  ↖        │
                    │     ╲     │
                    │        ╲  │
                 O₂ ●───────────● S = O
                    │        ╱  │
                    │     ╱     │
                    │  ↙        │
 P₁ ●←──────────────●           │
                    ℒ₂          écran
```

Au retour, les petits miroirs diffractent : parmi les rayons renvoyés, on cherche ceux qui contribuent à $M$. Le plan du trou est cette fois le plan focal **image**. En faisant partir fictivement la lumière de $M$ en sens inverse, on obtiendrait un faisceau parallèle incliné ; le rayon passant par $O_2$ en fixe la direction puisqu'il n'est pas dévié. Il faut donc tracer **par les deux miroirs des parallèles à $O_2M$**, puis, après la lentille, faire converger ces deux rayons en $M$.

### Q14
> [!INDICATION]
> Ne pas sommer toutes les longueurs géométriques à travers la lentille. Chercher deux surfaces d'onde, l'une pour l'aller et l'autre en partant fictivement de $M$.

> [!INDICATION]
> Pour déterminer ce qui reste, projeter la séparation des miroirs sur la direction commune des rayons de retour.

#### Solution

Fixons le signe : $\delta$ est le chemin via le miroir inférieur $P_1$ **moins** le chemin via $P_2$. À l'aller, le faisceau est normal au plan des miroirs, donc les deux trajets jusqu'aux miroirs ont même chemin optique. Pour le retour, menons par $P_2$ un plan perpendiculaire aux deux rayons sélectionnés. Il coupe en $H$ la droite du rayon issu de $P_1$.

Dans la propagation inverse depuis $M$, les rayons sont parallèles après la lentille. Par le théorème de Malus, le plan $P_2H$ perpendiculaire à ces rayons est un plan d'onde. Les chemins optiques $MP_2$ et $MH$ sont égaux, et ils le restent en sens inverse.

Pour $y>0$, le rayon inférieur parcourt donc **le segment supplémentaire $P_1H$ dans l'air**. Pour $y<0$, la même construction donne une projection algébrique négative.

Notons $\mathbf u_M$ le vecteur unitaire de la direction $O_2M$. Sa composante selon $y$ est $y/O_2M\simeq y/f'_2$. On obtient

$$\boxed{\delta(M)=\overrightarrow{P_1P_2}\cdot\mathbf u_M\simeq \frac{ay}{f'_2}.}$$

Le résultat ne dépend pas de $z$ au premier ordre, car la séparation des deux miroirs est entièrement selon $y$.

### Q15
> [!INDICATION]
> Une frange brillante correspond à un retard d'un nombre entier de longueurs d'onde. Rechercher les lieux où ce nombre reste constant.

#### Solution

L'ordre d'interférence est le rapport du chemin supplémentaire à la longueur d'onde :

$$p(M)=\frac{ay}{\lambda f'_2}.$$

Pour une frange brillante, $p=k$ entier ; cette condition fixe $y$ mais laisse libre $z$. On observe donc des franges droites parallèles à $Oz$. La frange centrale est brillante, puisque les deux ondes y arrivent en phase.

Par définition, l'interfrange est la distance entre deux maxima successifs, mesurée **perpendiculairement** aux franges. Lorsque $k$ augmente d'une unité, cette distance est

$$\boxed{i=\frac{\lambda f'_2}{a}.}$$

Une séparation $a$ plus faible entre les miroirs se traduit par des franges plus espacées sur l'écran.

### Q16
> [!INDICATION]
> Superposer les amplitudes de deux ondes cohérentes de même intensité, en utilisant le déphasage déduit de l'ordre.

#### Solution

Le déphasage est $\varphi=2\pi p$. La formule des interférences de deux ondes cohérentes donne un terme constant $I_0+I_0$ et un terme croisé $2I_0\cos\varphi$. En négligeant la variation de l'enveloppe d'un miroir dans la petite zone étudiée,

$$\boxed{I(y)=4I_0\cos^2(\pi y/i).}$$

Voici un tracé sur deux périodes :

```text
I/I0
4 │ ●               ●               ●
  │  ╲             ╱ ╲             ╱
  │   ╲           ╱   ╲           ╱
2 │     ●       ●       ●       ●
  │       ╲   ╱           ╲   ╱
0 └─────────●───────────────●────────── y/i
   −1     −1/2      0      1/2      1
```

Les maxima $4I_0$ sont aux ordonnées $ki$, les minima nuls aux ordonnées $(k+1/2)i$ et la moyenne est $2I_0$. Le minimum nul suppose l'égalité des intensités des deux contributions.

### Q17
> [!INDICATION]
> Une source hors axe dans le plan focal éclaire les miroirs sous incidence oblique. Comparer le chemin supplémentaire **à l'aller**, puis ajouter celui déjà calculé au retour.

> [!INDICATION]
> Fixer sur le dessin le sens de propagation de chaque faisceau ; les rayons de l'aller se dirigent de l'écran vers la gauche.

#### Solution

Schéma des directions de référence, tracées par le centre optique, pour des ordonnées positives :

```text
             S(yS) •                      • M(y)
                  ↙                       ↗
                O2                      O2
               ↙                       ↗
       direction à l'aller       direction au retour
```

Prenons $+x$ des miroirs vers l'écran. À l'aller, le rayon central suit la direction $S O_2$. La composante selon $y$ de sa direction unitaire est $-y_S/f'_2$ au premier ordre.

Le chemin via $P_1$ moins celui via $P_2$ **à l'aller** est la projection de $\overrightarrow{P_2P_1}$ sur cette direction, soit $+ay_S/f'_2$.

Au retour, la direction est $O_2M$ et le chemin supplémentaire via $P_1$ est toujours $ay/f'_2$.

$$\boxed{\delta(M)=\frac{a(y+y_S)}{f'_2}\quad\text{au premier ordre}.}$$

La frange d'ordre zéro est maintenant en $y=-y_S$, et les autres maxima aux ordonnées $ki-y_S$. La figure se translate en sens inverse du déplacement transversal de la source selon $y$, sans modification de l'interfrange. Les coordonnées $z_S$ et $z$ ne contribuent pas à la différence de marche pour cette paire de pixels.

> [!METHODE]
> Un contrôle de signe consiste à chercher le point où le retard d'aller est compensé au retour. Avec un miroir plan normal à l'axe et une lentille en double passage, la position symétrique de la source par rapport à l'axe est une position privilégiée.

### Q18
> [!INDICATION]
> Chaque ordonnée de source décale la figure sans changer sa période. Quelle extension faut-il pour additionner uniformément toutes les positions d'une frange sur une période ?

#### Solution

À $M$ fixé, l'ordre dépend linéairement de $y_S$. Entre les deux bords d'une fente de largeur $c$, la variation vaut

$$\Delta p=\frac{ac}{\lambda f'_2}.$$

Pour une fente uniforme, quand $\Delta p=1$, la moitié gauche de la fente peut être appariée à la moitié droite : deux sources séparées de $c/2$ produisent en $M$ des termes d'interférence en opposition. Leurs intensités, et non leurs amplitudes, s'ajoutent ; la partie modulée disparaît. C'est le premier brouillage complet :

$$\boxed{c_{\max}=\frac{\lambda f'_2}{a}\simeq 0{,}670\,\mathrm{mm}.}$$

Le calcul utilise bien **$f'_2=0{,}455\,\mathrm m$**, comme précisé dans cette question. On peut allonger la fente selon $z$ pour gagner en lumière, mais on ne peut pas l'élargir librement selon $y$. Une largeur nettement inférieure à $0{,}67\,\mathrm{mm}$ est préférable pour bien voir les franges.

**II.B.2 — Modélisation numérique de l'expérience du premier montage**

### Q19
> [!INDICATION]
> Distinguer deux niveaux de superposition : les deux miroirs pour une même source, puis les différents éléments de la fente éclairée par la lampe.

#### Solution

La fonction `intensite` a déjà pris en compte l'interférence des deux ondes provenant d'une même source. Les sources élémentaires distinctes étant incohérentes, il reste à faire une **somme d'intensités**. Le maillage suivant inclut les deux bords ; dans le cas dégénéré d'une seule source, on la place au centre.

```python
import numpy as np

def Itot(y: float, c: float, K: int) -> float:
    if K < 1:
        raise ValueError("Il faut au moins une source")
    if K == 1:
        return float(intensite(y, 0.0))
    total = 0.0
    for yS in np.linspace(-c / 2, c / 2, K):
        total += intensite(y, yS)
    return float(total)
```

Chaque appel correspond à une source de la même intensité individuelle que les autres. On ne divise donc pas par `K` pour reproduire la normalisation de la figure 6a. Une telle division changerait l'échelle verticale de l'intensité totale, pas son contraste.

### Q20
> [!INDICATION]
> Le contraste doit être nul pour une intensité constante non nulle et maximal si les franges sombres sont parfaitement noires.

#### Solution

En notant $I_+$ et $I_-$ les extrêmes du signal, le contraste de Michelson est

$$C=\frac{I_+-I_-}{I_++I_-}.$$

Pour un signal d'intensités positives ou nulles et non identiquement nul, on obtient un nombre compris entre zéro et un. Sur un vecteur non vide ou une liste :

```python
def contraste(I: np.ndarray) -> float:
    Imax = float(np.max(I))
    Imin = float(np.min(I))
    if Imax + Imin == 0:
        raise ValueError("Contraste non défini pour un signal nul")
    return (Imax - Imin) / (Imax + Imin)
```

Il faut échantillonner une région contenant au moins un maximum et un minimum, avec un pas assez fin. Sinon on sous-estime l'étendue réelle de la modulation.

### Q21
> [!INDICATION]
> Distinguer la période des oscillations, leur niveau moyen et leur amplitude. Seule l'une de ces trois caractéristiques doit tendre vers zéro au premier brouillage.

> [!INDICATION]
> Pour interpréter les lobes de contraste, moyenner le terme en cosinus d'une source ponctuelle sur la largeur de la fente.

#### Solution

Pour chaque source, l'intensité contient un terme constant $2I_0$ et un terme modulé $2I_0\cos[2\pi(y+y_S)/i]$. La moyenne du sinus de $2\pi y_S/i$ est nulle par symétrie ; il reste, sur la modulation de la source centrée, le facteur

$$V(c)=\frac{1}{c}\int_{-c/2}^{c/2}\cos(2\pi y_S/i)\,\mathrm dy_S
=\frac{\sin(\pi c/i)}{\pi c/i}.$$

Pour $K=500$, l'approximation par une répartition continue donne donc

$$\frac{I_{\mathrm{tot}}(y)}{4I_0}\simeq\frac K2\,[1+V(c)\cos(2\pi y/i)].$$

**Figure 6a.** Toutes les courbes ont le même niveau moyen, 250 en unités du graphique. À $0{,}1c_{\max}$, les franges gardent presque tout leur contraste ; à $0{,}5c_{\max}$, leurs maxima sont abaissés et leurs minima relevés. À $c_{\max}$, la figure est pratiquement uniforme, mais reste lumineuse. À $5{,}5c_{\max}$, on attend une petite oscillation, avec les maxima déplacés d'un demi-interfrange car $V(c)<0$. La période de toute modulation visible reste $i$.

**Figure 6b.** Le contraste $|V(c)|$ part de 1, présente son premier zéro pour $c/i=1$, puis de petits lobes séparés par d'autres zéros.

Dans le modèle continu, le contraste vaut environ $0{,}98$ à $0{,}1c_{\max}$ et $0{,}64$ à $0{,}5c_{\max}$.

Il s'annule à $c_{\max}$ puis vaut environ $0{,}058$ à $5{,}5c_{\max}$. Une discrétisation à nombre fini de sources peut laisser un faible résidu aux zéros. **Le calcul de Q18 prédit correctement le premier brouillage**, sans signifier que le contraste reste strictement nul pour toute largeur supérieure.

**II.B.3 — Montage avec laser**

### Q22
> [!INDICATION]
> Identifier les deux faisceaux parallèles et le point focal commun entre eux. Tracer un rayon marginal de part et d'autre de ce point.

#### Solution

$\mathcal L_1$ focalise le faisceau laser parallèle au centre du trou. Comme ce point est aussi au foyer objet de $\mathcal L_2$ pour la propagation vers le téléphone, le faisceau redevient parallèle après $\mathcal L_2$. Pour un rayon marginal, le rapport du rayon du premier faisceau à $f'_1$ vaut la tangente du demi-angle du cône au trou. Cette tangente vaut aussi le rapport du rayon du second faisceau à $f'_2$.

$$\boxed{\frac{D_{\mathrm{laser}}}{d_{\mathrm{laser}}}=\frac{f'_2}{f'_1}\simeq4{,}33.}$$

Il s'agit d'un élargissement du faisceau : il devient possible d'éclairer simultanément davantage de pixels avec une même onde cohérente.

### Q23
> [!INDICATION]
> Décomposer le déplacement de $P_1$ à chaque autre miroir suivant les deux côtés du carré. Une translation du miroir suivant $z$ joue le même rôle qu'une translation suivant $y$, à un changement de coordonnée près.

#### Solution

La méthode de Q14 donne directement une différence de marche comme une projection. Notons $\mathcal L_j$ le chemin via $P_j$. Dans la convention $\delta_{j/1}=\mathcal L_1-\mathcal L_j$, pour une séparation de composantes $(b_y,b_z)$, on trouve au premier ordre

$$\delta_{j/1}=\frac{b_y y+b_z z}{f'_2}.$$

Sur la figure 8, $+y$ va de $P_1$ à $P_2$. L'axe $+z$ va de $P_4$ à $P_1$.

Les déplacements vers $P_2$, $P_3$ et $P_4$ ont alors pour composantes $(a,0)$, $(a,-a)$ et $(0,-a)$. On lit

$$\begin{aligned}
\delta_{2/1}&=ay/f'_2,\\
\delta_{3/1}&=a(y-z)/f'_2,\\
\delta_{4/1}&=-az/f'_2.
\end{aligned}$$

Avec un axe $z$ orienté de $P_1$ à $P_4$, les deux dernières expressions deviennent $a(y+z)/f'_2$ et $az/f'_2$. Inverser plutôt l'ordre de soustraction des chemins changerait les trois signes ensemble.

Deux conditions indépendantes suffisent : les retards sur les deux côtés doivent être des multiples de $\lambda$. Le retard sur la diagonale, somme des deux autres, satisfait alors automatiquement cette propriété. En laissant les entiers prendre les deux signes, on obtient les mêmes coordonnées dans toutes ces conventions :

$$\boxed{(y_k,z_m)=\left(k\frac{\lambda f'_2}{a},\,m\frac{\lambda f'_2}{a}\right),\qquad (k,m)\in\mathbb Z^2.}$$

### Q24
> [!INDICATION]
> Une fois le déphasage connu pour chaque déplacement élémentaire, que devient-il pour une combinaison entière de tels déplacements ? Additionner ensuite les bonnes grandeurs physiques.

#### Solution

Pour une onde laser incidente normale, les pixels reçoivent la même phase. Au retour, la différence de phase entre deux pixels quelconques est une combinaison entière des déphasages associés aux deux pas du réseau. En un point $(y_k,z_m)$, les deux déphasages élémentaires sont des multiples de $2\pi$ : toutes les ondes arrivent en phase.

Notons $A$ l'amplitude complexe associée à un seul miroir, au même point et à un facteur de phase commun près. L'amplitude résultante a alors pour module $N|A|$. C'est le maximum possible pour une somme de $N$ amplitudes de module $|A|$. L'éclairement étant proportionnel au carré du module,

$$\boxed{I_{\max}=N^2I_0.}$$

Ici $N$ désigne bien le nombre **total** de pixels éclairés, et non le nombre de pixels sur un côté. Le calcul suppose des miroirs équivalents et porte sur la zone où l'on compare leurs contributions à un même $I_0$.

### Q25
> [!INDICATION]
> Développer le carré du module de la somme et moyenner sur une période spatiale dans chacune des deux directions.

#### Solution

Le développement de l'intensité fournit $N$ contributions individuelles $I_0$ et des termes croisés. Pour deux pixels distincts, leurs coordonnées diffèrent d'au moins un pas dans l'une des deux directions. Le terme croisé associé oscille donc sur un nombre entier de périodes quand $y$ ou $z$ parcourt une maille d'interférence de côté $i$. Sa moyenne spatiale est nulle.

Il reste $\langle I\rangle=NI_0$. En utilisant le maximum trouvé précédemment,

$$\boxed{\frac{I_{\max}}{\langle I\rangle}=N.}$$

Le maximum croît plus vite que la moyenne : l'éclairement est concentré autour des positions de mise en phase. Plus le réseau est grand, plus une petite variation d'angle peut déphaser sensiblement ses pixels les plus éloignés. On s'attend donc à **des taches principales brillantes et fines, espacées de $i$ dans les deux directions**.

> [!PIEGE]
> La moyenne spatiale des termes croisés est nulle, mais les ondes ne sont pas incohérentes : au sommet d'un pic, ces mêmes termes croisés sont responsables du maximum en $N^2$.

**II.B.4 — Détermination de la taille d'un pixel**

### Q26
> [!INDICATION]
> La taille physique de la photographie est sans importance si elle contient un étalon de longueur. Mesurer plusieurs intervalles entre taches, le long d'un côté et non d'une diagonale du réseau.

> [!INDICATION]
> Séparer l'étalonnage de l'image, la propagation des incertitudes et le test de compatibilité entre les mesures directe et indirecte.

#### Solution

Le diamètre réel du trou vaut $d_0=4{,}0\,\mathrm{mm}$. Sur l'image, mesurons son diamètre $h$ et une distance $L$ entre centres de taches, correspondant à $m$ interfranges. On peut employer des millimètres sur le papier ou des pixels sur le fichier, pourvu que $L$ et $h$ soient relevés à la **même échelle**. L'interfrange réel vaut

$$i=d_0\frac{L}{mh}.$$

Comme le pas de la figure est inversement proportionnel au pas de l'objet, le résultat à comparer à Q12 est

$$a_{26}=\frac{\lambda_v f'_2}{i}.$$

Le produit $\lambda_v f'_2$ vaut $2{,}421\times10^{-7}\,\mathrm{m^2}$.

En pratique, **$a_{26}$ en micromètres s'obtient en divisant 242,1 par la valeur de $i$ en millimètres**.

Dans la colonne de taches proche du centre de la figure 10, deux centres aux ordonnées voisines de 41 et 331 pixels d'image sont séparés de neuf interfranges. On relève donc $L\simeq290$ pixels d'image. En mesurant le trou dans la même direction, on trouve $h\simeq41$ pixels d'image. Cela donne $i\simeq3{,}14\,\mathrm{mm}$, puis $a_{26}\simeq77{,}0\,\mu\mathrm m$.

Pour les incertitudes, $m$ est un entier compté. En supposant les mesures de longueurs et les paramètres optiques indépendants, le budget complet est

$$\left(\frac{u(a_{26})}{a_{26}}\right)^2=
\left(\frac{10}{532}\right)^2+
\left(\frac{0{,}30}{45{,}50}\right)^2+
\left(\frac{u(L)}{L}\right)^2+
\left(\frac{u(h)}{h}\right)^2+
\left(\frac{u(d_0)}{d_0}\right)^2.$$

On prend le diamètre réel comme étalon sans incertitude attribuée. Comme en Q12, on estime une demi-largeur d'erreur de 2 pixels d'image sur chaque centre de tache. Les bords du trou sont moins nets, d'où une demi-largeur de 3 pixels d'image pour chaque bord. Avec des erreurs uniformes indépendantes, les incertitudes sur les différences de lectures sont $u(L)\simeq1{,}6$ pixel d'image et $u(h)\simeq2{,}4$ pixels d'image. Le pointage du trou fournit la plus grande contribution au budget. Le résultat est **$a_{26}=(77{,}0\pm4{,}9)\,\mu\mathrm m$**.

Enfin, pour des mesures indépendantes, l'incertitude-type de leur différence est la somme quadratique des deux incertitudes-types. On obtient donc

$$E_n=\frac{|a_{26}-a_{12}|}{\sqrt{u(a_{26})^2+u(a_{12})^2}}\simeq3{,}0.$$

Cet écart dépasse le seuil usuel de 2. **Les deux mesures sont incompatibles avec les incertitudes retenues.** Les $400\,\mu\mathrm m$ de la Q18 sont un paramètre de cette application, pas une mesure à substituer ici.

## Partie III — Étude de la batterie lithium-ion

La chaîne de calcul est courte : établir d'abord combien d'électrons sont transférés par unité de matière active, convertir ensuite la capacité en charge, puis la charge en énergie à l'aide de la tension.

### Q27
> [!INDICATION]
> Partir de l'électrode qui fournit les électrons lors de la décharge. Vérifier la conservation du carbone et de la charge avant de nommer l'électrode.

#### Solution

Lorsqu'un site de graphite lithié se vide, le graphite reste solide ; le lithium passe dans l'électrolyte sous forme d'ion et un électron reste disponible pour le circuit extérieur :

$$\mathrm{LiC_6(s)}\longrightarrow 6\,\mathrm{C(s)}+\mathrm{Li^+}+\mathrm{e^-}.$$

Produire des électrons est une oxydation. Le graphite lithié est donc **l'anode de la pile en décharge, pôle négatif**.

À l'autre électrode, il faut à la fois un ion lithium en provenance de l'électrolyte et un électron en provenance du circuit extérieur :

$$\mathrm{CoO_2(s)}+\mathrm{Li^+}+\mathrm{e^-}\longrightarrow\mathrm{LiCoO_2(s)}.$$

Consommer un électron est une réduction. C'est **la cathode en décharge, pôle positif**. La charge de l'ion est compensée dans le bilan ; on ne dépose pas de lithium métallique à la cathode.

### Q28
> [!INDICATION]
> Ajouter les demi-équations et supprimer les espèces échangées. Pour les flèches du schéma, distinguer le circuit métallique et l'électrolyte.

#### Solution

L'ion lithium et l'électron disparaissent du bilan global. En **décharge**, la réaction est

$$\mathrm{LiC_6(s)}+\mathrm{CoO_2(s)}\longrightarrow 6\,\mathrm{C(s)}+\mathrm{LiCoO_2(s)}.$$

La **charge** forcée par un générateur extérieur inverse le transfert du lithium :

$$6\,\mathrm{C(s)}+\mathrm{LiCoO_2(s)}\longrightarrow\mathrm{LiC_6(s)}+\mathrm{CoO_2(s)}.$$

Les flèches à reporter sur la figure C en décharge sont les suivantes.

```text
                      e⁻ →
             ┌───────────────● Cathode (+), oxyde de cobalt
      e⁻ ↑   │                              ↑ Li⁺
 courant ↓   │                           électrolyte
             └───────────────● Anode (−), graphite
                      ← e⁻
```

> [!METHODE]
> « Anode » désigne le siège de l'oxydation et « cathode » celui de la réduction. Ces définitions sont plus sûres que la mémorisation d'un signe, car le sens des réactions s'inverse quand on passe de la décharge à la charge.

### Q29
> [!INDICATION]
> La capacité du tableau n'est pas exprimée en coulombs. Une fois convertie, la rapporter à la charge transportée par une mole d'électrons.

#### Solution

On dispose de $1440\,\mathrm{mA\,h}$, soit $1{,}440\,\mathrm{A\,h}$. En utilisant $1\,\mathrm{A\,h}=3600\,\mathrm C$, on trouve $Q=5184\,\mathrm C$. Cela représente une quantité de matière d'électrons $n_e=Q/F\simeq5{,}37\times10^{-2}\,\mathrm{mol}$.

La demi-équation de Q27 libère **un** électron par unité $\mathrm{LiC_6}$. Au minimum, toute la matière présente est utilisée : il faut donc $n_e$ moles de graphite lithié. Sa masse molaire, $M_{\mathrm{Li}}+6M_{\mathrm C}$, vaut $78{,}9\,\mathrm{g\,mol^{-1}}$. Le produit donne

$$\boxed{m_{\min}\simeq4{,}24\,\mathrm g.}$$

Une fraction de matière active non utilisée augmenterait la masse requise, pas la quantité de charge effectivement délivrée.

### Q30
> [!INDICATION]
> Utiliser des ampères-heures si le résultat intermédiaire est voulu en watts-heures. Identifier ensuite la masse à laquelle l'énoncé rapporte l'énergie.

#### Solution

Sous l'approximation d'une tension constante égale à $3{,}8\,\mathrm V$, l'énergie fournie est la tension multipliée par la charge. Avec $Q=1{,}440\,\mathrm{A\,h}$, on obtient environ $5{,}47\,\mathrm{W\,h}$. On divise cette énergie par la masse de la **batterie entière**, $0{,}025\,\mathrm{kg}$ :

$$w_m\simeq\frac{3{,}8\times1{,}440}{0{,}025}\,\mathrm{W\,h\,kg^{-1}}.$$

Le résultat est **environ $219\,\mathrm{W\,h\,kg^{-1}}$**, en accord avec $218\,\mathrm{W\,h\,kg^{-1}}$ compte tenu des arrondis et de l'approximation de tension constante. Ni la masse de $\mathrm{LiC_6}$ de Q29, ni les $150\,\mathrm g$ de l'appareil complet ne conviennent pour ce quotient.

### Q31
> [!INDICATION]
> Écrire la réduction de l'eau en milieu où apparaissent des ions hydroxyde. Équilibrer les électrons avec l'oxydation du métal.

#### Solution

Le lithium solide fournit un électron en devenant $\mathrm{Li^+}$. La réduction de l'eau s'écrit

$$2\,\mathrm{H_2O(l)}+2\,\mathrm{e^-}\longrightarrow\mathrm{H_2(g)}+2\,\mathrm{HO^-(aq)}.$$

Il faut donc deux atomes de lithium par molécule de gaz formée :

$$\boxed{2\,\mathrm{Li(s)}+2\,\mathrm{H_2O(l)}\longrightarrow 2\,\mathrm{Li^+(aq)}+2\,\mathrm{HO^-(aq)}+\mathrm{H_2(g)}.}$$

Le gaz est **le dihydrogène**. Le sens écrit est cohérent avec les potentiels standard : le couple de l'eau a un potentiel de réduction plus élevé que celui de $\mathrm{Li^+/Li}$.

### Q32
> [!INDICATION]
> Pour le froid, rapprocher les deux tableaux au lieu d'interpréter seulement la capacité. Pour le chaud, distinguer une mesure de capacité instantanée d'un risque de sécurité.

#### Solution

À $-20\,^\circ\mathrm C$, il ne reste qu'environ $45\,\%$ de la capacité de référence à $25\,^\circ\mathrm C$. À $-40\,^\circ\mathrm C$, la fraction disponible est $168/1440\simeq0{,}12$. Pour un courant moyen identique, les 8 heures de référence deviendraient **moins d'une heure à $-40\,^\circ\mathrm C$**.

Le froid ralentit les processus de transport et les réactions. L'électrolyte est encore liquide à $-30\,^\circ\mathrm C$. Il devient en partie solide à $-35\,^\circ\mathrm C$ et à $-40\,^\circ\mathrm C$, puis solide à $-42{,}5\,^\circ\mathrm C$. La circulation des ions nécessaire au fonctionnement est alors fortement entravée.

À $40\,^\circ\mathrm C$, la capacité mesurée ($1430\,\mathrm{mA\,h}$) est proche de celle à $25\,^\circ\mathrm C$. Cela ne permet pas d'extrapoler à une batterie fortement surchauffée. À **très haute température**, les dégradations peuvent conduire à un emballement thermique et à un incendie. Les produits gazeux comprennent notamment des gaz corrosifs ou toxiques (HF, HCl, CO, $\mathrm{SO_2}$). Le dihydrogène ajoute un **risque d'inflammation ou d'explosion**. La limite d'usage du constructeur n'est pas un seuil précis d'inflammation.

## Partie IV — Étude d'un congélateur

**IV.A — Congélateur à compresseur**

La machine reçoit de l'énergie électrique pour prélever de la chaleur à une source froide et la rejeter dans une salle plus chaude. Il faut distinguer la borne de Carnot, la performance réelle imposée dans la suite et la vitesse des échanges avec l'objet à refroidir.

### Q33
> [!INDICATION]
> Définir l'effet utile du point de vue de l'utilisateur du congélateur. Écrire ensuite un bilan d'énergie et un bilan d'entropie du fluide sur un cycle.

#### Solution

L'utilisateur souhaite **retirer** de la chaleur de l'enceinte froide. Avec des échanges comptés positivement lorsqu'ils sont reçus par le fluide cyclé, la chaleur $Q_f$ fournie par la source froide est positive, le travail $W$ fourni par le moteur est positif et la chaleur $Q_c$ échangée avec le laboratoire est négative. Le coefficient d'efficacité frigorifique est $e=Q_f/W$.

Sur un cycle, le fluide retrouve son énergie interne initiale :

$$W=-(Q_c+Q_f).$$

Son entropie retrouve aussi sa valeur initiale. Pour une machine réversible entre deux thermostats, il n'y a pas de création d'entropie, si bien que

$$Q_c=-Q_f\frac{T_c}{T_f}.$$

On en déduit $W=Q_f(T_c/T_f-1)$, puis

$$\boxed{e_{\mathrm C}=\frac{T_f}{T_c-T_f}.}$$

> [!PIEGE]
> Le numérateur est la température de la source **froide** pour le congélateur. Une pompe à chaleur valoriserait au contraire l'énergie livrée à la source chaude.

### Q34
> [!INDICATION]
> Les températures d'une relation de Carnot sont des températures absolues. Vérifier séparément le numérateur et la différence de températures.

#### Solution

La source froide est à $255{,}15\,\mathrm K$ et la source chaude à $292{,}15\,\mathrm K$. L'écart vaut $37\,\mathrm K$. On trouve

$$\boxed{e_{\mathrm C}=\frac{255{,}15}{37}\simeq6{,}9.}$$

Cette efficacité sans dimension peut dépasser un : l'effet utile est une quantité de chaleur **déplacée**, et non la seule conversion du travail en chaleur.

### Q35
> [!INDICATION]
> Comparer l'énergie thermique à retirer de la charge à la puissance frigorifique disponible, et non directement à la puissance électrique inscrite sur le moteur.

#### Solution

La capacité thermique globale du téléphone est $m c_m(\mathrm{tel})=360\,\mathrm{J\,K^{-1}}$. Pour abaisser sa température de $37\,\mathrm K$, on doit en extraire environ $13{,}3\,\mathrm{kJ}$. Dans la suite du sujet, c'est l'efficacité **réelle** $e=3{,}2$ qui intervient. La machine peut donc extraire une puissance $P_f=eP=800\,\mathrm W$.

Si cette puissance constante est entièrement consacrée au téléphone, le bilan $P_f\tau=m c_m(\mathrm{tel})(T_c-T_f)$ donne

$$\boxed{\tau\simeq16{,}7\,\mathrm s,\quad\text{soit environ }17\,\mathrm s.}$$

La puissance du congélateur n'apparaît donc pas limitante pour une charge de cette masse. En revanche, dans l'enceinte déjà à $-18\,^\circ\mathrm C$, le téléphone ne cède pas nécessairement $800\,\mathrm W$ à l'air. Le flux diminue à mesure que sa température se rapproche de la consigne. **Ce calcul est une borne inférieure de temps, pas une prédiction de la durée de mise en équilibre à cœur.**

### Q36
> [!INDICATION]
> Faire l'inventaire des étapes entre l'état liquide initial et la glace finale. À laquelle d'entre elles la température reste-t-elle constante alors que de l'énergie est extraite ?

#### Solution

Partons d'un kilogramme d'eau. Le refroidissement liquide de $19\,^\circ\mathrm C$ à $0\,^\circ\mathrm C$ libère $19c_{\mathrm{liq}}\simeq79{,}4\,\mathrm{kJ\,kg^{-1}}$. La solidification libère ensuite $333\,\mathrm{kJ\,kg^{-1}}$.

Enfin, refroidir la glace de $18\,\mathrm K$ retire encore $18c_{\mathrm{glace}}\simeq37{,}1\,\mathrm{kJ\,kg^{-1}}$. Le total est d'environ $449{,}5\,\mathrm{kJ\,kg^{-1}}$, dont la plus grande partie correspond au changement d'état.

L'énergie frigorifique disponible en une heure est le produit $800\,\mathrm W\times3600\,\mathrm s$, soit $2{,}88\,\mathrm{MJ}$. Le bilan conduit à

$$\boxed{m_{\max}=\frac{eP\Delta t}{19c_{\mathrm{liq}}+l+18c_{\mathrm{glace}}}\simeq6{,}4\,\mathrm{kg}.}$$

C'est une capacité théorique considérable devant la masse d'une fine couche de givre. En pratique, le givre provient de l'humidité apportée dans l'enceinte ; cette eau n'est pas nécessairement initialement liquide, et les parois ainsi que les autres charges utilisent aussi une partie de la puissance frigorifique.

### Q37
> [!INDICATION]
> Identifier le milieu traversé : le problème modélise la paroi par un isolant solide, et non par une couche de fluide en mouvement.

#### Solution

Le transfert à considérer est **la conduction à travers la paroi solide**. Le flux spontané de chaleur est dirigé du côté chaud, le laboratoire, vers le côté froid, l'intérieur du congélateur. C'est une perte *frigorifique* pour l'appareil, mais physiquement un **gain de chaleur** pour l'enceinte. Des échanges de convection avec l'air peuvent exister aux faces ; ils ne constituent pas le mode de transfert à l'intérieur de l'isolant.

### Q38
> [!INDICATION]
> Effectuer un bilan d'énergie sur une tranche de paroi sans source interne. À quoi sert alors la loi de Fourier ?

#### Solution

Choisissons une paroi plane à section constante, avec $x=0$ côté froid et $x=D$ côté laboratoire. En régime stationnaire, une tranche ne stocke pas d'énergie : le flux thermique entrant par une face est égal au flux sortant par l'autre. Le flux surfacique $j_x$ est ainsi indépendant de $x$.

Avec une conductivité uniforme, la loi $j_x=-\lambda\,\mathrm dT/\mathrm dx$ implique que la pente de $T$ est constante. Le profil affine passant par $T(0)=T_f$ et $T(D)=T_c$ est

$$\boxed{T(x)=T_f+(T_c-T_f)\frac{x}{D}.}$$

La pente est positive dans notre repère, et $j_x=-\lambda(T_c-T_f)/D$ est négatif : on retrouve le sens de transfert prévu en Q37. La masse volumique ne figure pas dans ce bilan stationnaire sans stockage.

### Q39
> [!INDICATION]
> Passer du flux par unité de surface à une puissance totale. Traduire le budget de pertes par une inégalité avant de chercher l'épaisseur limite.

#### Solution

Si $S$ est la surface totale des parois ramenées au modèle plan, la puissance thermique qui entre dans l'enceinte a pour valeur absolue

$$P_{\mathrm{fuite}}=\frac{\lambda S(T_c-T_f)}{D}.$$

L'énoncé chiffre le budget de pertes en fraction de la **puissance du compresseur** : la référence est $P=250\,\mathrm W$ et non $eP$. On demande donc $P_{\mathrm{fuite}}\leq0{,}20P$, soit au plus $50\,\mathrm W$. La fuite diminue lorsque $D$ augmente ; l'égalité correspond bien à une épaisseur **minimale** :

$$D_{\min}=\frac{\lambda S(T_c-T_f)}{0{,}20P}.$$

Pour $\lambda=0{,}03\,\mathrm{W\,m^{-1}\,K^{-1}}$, cela donne **$D_{\min}\simeq2{,}22\,\mathrm{cm}\times(S/1\,\mathrm{m^2})$**. Pour donner un ordre de grandeur, supposons l'enceinte cubique, de côté $0{,}60\,\mathrm m$. Ses six faces ont une surface totale d'environ $2{,}16\,\mathrm{m^2}$ et l'épaisseur minimale vaut **environ $4{,}8\,\mathrm{cm}$**. Il faut donc quelques centimètres d'isolant pour une enceinte de cette taille.

**IV.B — Résolution approchée de l'équation de la diffusion thermique dans le congélateur**

**IV.B.1 — Modèle à une dimension**

En régime permanent, la paroi sans source vérifie l'équation de Laplace. On passe ici d'une dérivée seconde en un point à une relation entre températures voisines sur un maillage.

### Q40
> [!INDICATION]
> Faire le dessin pour trois points, extrémités comprises, avant de généraliser.

#### Solution

Les points sont numérotés à partir de zéro. En allant de $x_0$ à $x_{N-1}$, on effectue $N-1$ pas et on parcourt $D$. Il vient

$$\boxed{\Delta x=\frac{D}{N-1}.}$$

Comme $x_0=0$, le point d'indice $i$ a pour abscisse **$x_i=i\Delta x$**. La substitution $i=N-1$ redonne bien l'extrémité droite de l'intervalle.

### Q41
> [!INDICATION]
> Utiliser la même formule de Taylor au même point $x$, une fois avec un incrément positif et une fois avec son opposé.

#### Solution

En posant $h=\Delta x$ et en évaluant toutes les dérivées au point $x$, on a pour une température suffisamment régulière

$$T(x+h)=T(x)+hT'(x)+\frac{h^2}{2}T''(x)+\frac{h^3}{6}T'''(x)+o(h^3).$$

Pour le voisin de gauche,

$$T(x-h)=T(x)-hT'(x)+\frac{h^2}{2}T''(x)-\frac{h^3}{6}T'''(x)+o(h^3).$$

Les termes d'ordre impair changent de signe, pas les termes d'ordre pair. Cette symétrie permet de sélectionner la dérivée seconde à la question suivante sans connaître numériquement la dérivée première.

### Q42
> [!INDICATION]
> Choisir l'opération sur les deux développements qui conserve la dérivée paire. Suivre l'ordre du reste après division.

#### Solution

En additionnant les deux formules, on élimine $T'$ et $T'''$. Il reste

$$T(x+h)+T(x-h)-2T(x)=h^2T''(x)+o(h^3).$$

Après division par $h^2$, on obtient la différence finie centrée :

$$\boxed{T''(x)=\frac{T(x+h)-2T(x)+T(x-h)}{h^2}+o(h).}$$

C'est la précision demandée avec les développements de Q41. Si $T$ admet un développement jusqu'à l'ordre quatre, le premier terme supplémentaire dans le numérateur est d'ordre $h^4$ : l'erreur de la formule centrée est alors $O(h^2)$.

### Q43
> [!INDICATION]
> Remplacer la dérivée seconde de l'équation stationnaire par sa version discrète. Examiner quels points ont réellement deux voisins.

#### Solution

Au point $i$, l'équation de Laplace discrète impose la nullité du numérateur de la différence centrée. On a donc $T_{i-1}-2T_i+T_{i+1}=0$, c'est-à-dire

$$\boxed{T_i=\frac{T_{i-1}+T_{i+1}}2.}$$

Le point intérieur a pour température la moyenne de ses deux voisins. En une dimension à conductivité constante, cette relation exprime aussi l'égalité des accroissements de température sur deux pas successifs : le profil discret est affine comme le profil exact. Seuls les indices de **1 à $N-2$** sont mis à jour. Aux deux extrémités, c'est la température imposée qui doit être conservée.

**IV.B.2 — Modèle à deux dimensions $x$ et $y$**

### Q44
> [!INDICATION]
> Lire la condition de poursuite comme une proposition logique. Quelles sont toutes les façons dont la boucle peut s'arrêter ?

#### Solution

Dans la figure D, `res` est la plus grande valeur absolue de l'écart entre la grille courante et la précédente. Le seuil indiqué ligne 25 est **$r_{\max}=10^{-3}\,^\circ\mathrm C$** pour cet incrément, soit aussi $10^{-3}\,\mathrm K$ d'écart.

La condition de poursuite est la conjonction de deux tests : la variation est trop grande **et** le compteur est inférieur à 20. Il suffit donc que l'un des tests devienne faux pour que le programme s'arrête. Pour la grille et l'initialisation de la figure D, on trouve encore `res` voisin de $0{,}34\,^\circ\mathrm C$ au vingtième tour. La condition sur le compteur arrête donc le calcul de la figure 13b alors que le critère de convergence est encore loin d'être satisfait.

Le problème n'est pas que `old` contiendrait les nouvelles valeurs : le programme effectue déjà une copie. Il n'est pas non plus nécessaire d'enlever la valeur absolue. Une variation négative de grande amplitude doit être détectée au même titre qu'une variation positive.

### Q45
> [!INDICATION]
> Séparer le motif d'arrêt « tolérance atteinte » d'un éventuel motif de sécurité « calcul trop long ». Les températures imposées doivent être rétablies avant d'évaluer la variation.

#### Solution

La méthode de relaxation décrite est celle de Jacobi : pour calculer une nouvelle grille, tous les voisins doivent provenir de l'ancienne. Les fonctions `iterate` et `cond_lim` peuvent être conservées. Puisque la convergence est admise ici, on peut laisser le résidu seul commander la poursuite :

```python
rmax = 1e-3
T = np.zeros((N, N))
cond_lim(T)
compteur = 0
res = float("inf")

while res > rmax:
    old = T.copy()
    iterate(T, old)
    cond_lim(T)
    res = float(np.max(np.abs(T - old)))
    compteur += 1
```

`cond_lim` remet à la consigne le carré intérieur froid et le bord extérieur chaud. La comparaison porte ainsi sur deux champs qui respectent les mêmes conditions imposées. **En sortie, on a effectivement `res <= rmax`.** Une autre correction consiste à conserver un plafond d'itérations mais à tester le résidu final et à refuser de déclarer le calcul convergé si le plafond a été atteint trop tôt.

> [!PIEGE]
> La tolérance porte sur la **variation entre itérés**. Même respectée, elle ne prouve pas que l'écart en chaque point à la solution continue soit inférieur à $10^{-3}\,^\circ\mathrm C$ : l'erreur d'itération et l'erreur de discrétisation sont deux questions distinctes.

## Bilan

- **Imagerie** : comparer des longueurs prises dans un même plan. Un point objet peut donner une tache étendue par diffraction même pour un objectif idéal ; une aberration géométrique se diagnostique en suivant la hauteur d'impact des rayons.
- **Interférences** : fixer le signe des chemins et projeter la séparation des émetteurs sur les directions de propagation. Pour des miroirs cohérents, additionner les amplitudes ; pour des points sources mutuellement incohérents, additionner les intensités.
- **Métrologie** : mesurer plusieurs pas entre motifs homologues, étalonner dans la même image, puis propager les incertitudes. Un accord entre méthodes se juge sur la différence rapportée à son incertitude, non sur la seule ressemblance des valeurs.
- **Batterie et thermique** : suivre les unités tout au long des bilans. Les ampères-heures mesurent une charge ; les watts-heures, une énergie ; les watts, une puissance. Une puissance frigorifique disponible ne fixe pas à elle seule le temps réel d'échange avec un objet.
- **Calcul numérique** : contrôler le maillage, les conditions imposées et le test d'arrêt. Une courbe tracée sans message d'erreur informatique n'est pas pour autant une solution convergée.

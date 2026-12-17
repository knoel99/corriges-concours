# Centrale-Supélec TSI — Physique-chimie 2 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Comment chauffer un centre aquatique, limiter ses pertes, régler sa température et traiter son eau ? Les cinq parties se cherchent indépendamment.

| Partie | Questions | Travail principal |
|---|---|---|
| I — Utiliser une source d’énergie gratuite | Q1–Q18 | Distinguer cycle de Carnot, cycle du R134a et écoulement d’eau ; dimensionner un échangeur. |
| II — Éviter les pertes | Q19–Q21 | Passer des puissances instantanées à un bilan annuel à partir de documents. |
| III — Réguler la température de l’air | Q22–Q32 | Transformer une résistance en tension, puis une bande de température en deux seuils électriques. |
| IV — Des toboggans sous contrôle | Q33–Q35 | Relier géométrie, vitesse et durée sur une hélice. |
| V — Une eau traitée par électrolyse | Q36–Q52 | Compter les ions d’une maille, lire des équilibres dans un plan potentiel–pH et appliquer la loi de Faraday. |

En 4 h, une répartition possible est de consacrer 70 min à I, 25 min à II, 50 min à III, 20 min à IV, 60 min à V et 15 min aux vérifications. Q4 demande une démonstration, Q21 un choix de modèle, Q24 un raisonnement par états : il faut leur réserver plus de temps qu’à une application directe. En cas de blocage, Q14, Q19–Q20, Q34, Q36–Q37 et Q50 sont de bons points de reprise.

Pour travailler avec cette extraction, garder les différences d’enthalpie sous forme littérale : les graduations du diagramme du R134a ont disparu. Une partie des traits du diagramme du chlore manque aussi. Une prévision calculée ne sera pas présentée comme une mesure graphique.

## Partie I — Utiliser une source d’énergie gratuite

Trois systèmes interviennent. Le **frigorigène** décrit un cycle ; **l’eau du circuit 1** fait la navette entre l’évaporateur et le collecteur ; les **eaux usées** constituent le milieu dont on récupère la chaleur. Les débits des deux premiers fluides n’ont aucune raison d’être égaux.

**I.A — Étude d’une pompe à chaleur idéale**

### Q1
> [!INDICATION]
> Prendre le fluide pour système. Du point de vue de l’exploitant qui veut chauffer, quel transfert est utile et lequel faut-il payer ?

#### Solution

Au passage dans l’évaporateur, la source froide fournit de la chaleur au fluide : $Q_f>0$. Au passage dans le condenseur, la chaleur quitte le fluide vers l’eau à chauffer : $Q_c<0$. Enfin le compresseur fournit au fluide du travail : $W>0$.

Le numérateur du COP est une énergie utile **positive**, comptée du point de vue de l’installation. Ce n’est donc pas $Q_c$, mais $-Q_c$ :

$$\boxed{\eta=\frac{-Q_c}{W}}$$

> [!PIEGE]
> Le numérateur serait $Q_f$ si l’effet utile recherché était la réfrigération. C’est la même machine, mais pas la même définition de la performance.

### Q2
> [!INDICATION]
> Écrire un bilan d’énergie et un bilan d’entropie sur un tour complet. Quelle hypothèse transforme l’inégalité de Clausius en égalité ?

#### Solution

Sur un cycle, les variations d’énergie interne et d’entropie du fluide sont nulles. Le premier principe fournit $W=-Q_c-Q_f$. Pour le cycle réversible entre les deux thermostats, il n’y a pas de création d’entropie :

$$\frac{Q_c}{T_c}+\frac{Q_f}{T_f}=0.$$

Par conséquent, $Q_f=(-Q_c)T_f/T_c$. Après substitution dans le bilan d’énergie :

$$W=(-Q_c)\left(1-\frac{T_f}{T_c}\right).$$

Le COP recherché est donc

$$\boxed{\eta_{\mathrm{Carnot}}=\frac{T_c}{T_c-T_f}}$$

Ce résultat est une borne supérieure. Par exemple, à $T_c$ fixée, il est d’autant plus difficile de récupérer la chaleur que la source froide est froide : le COP maximal diminue lorsque l’écart se creuse.

### Q3
> [!INDICATION]
> Distinguer une température absolue d’une différence de températures avant d’introduire les valeurs numériques.

#### Solution

Les deux températures absolues sont $286{,}15\ \mathrm K$ et $317{,}15\ \mathrm K$. La différence vaut $31\ \mathrm K$, ce qui donne

$$\eta_{\mathrm{Carnot}}=\frac{317{,}15}{31}\simeq\boxed{10{,}2}.$$

Un travail de $1\ \mathrm J$ permettrait ainsi de livrer environ $10{,}2\ \mathrm J$ à la source chaude. Le premier principe est respecté : la différence, soit environ $9{,}2\ \mathrm J$, provient des eaux usées. Il s’agit d’un **transport** de chaleur avec apport de travail, et non de production de chaleur à partir du seul travail.

**I.B — Étude de la pompe à chaleur du centre aquatique**

### Q4
> [!INDICATION]
> Le premier principe pour un système fermé suit une masse de matière. Construire cette masse à partir du volume fixe de la machine et de deux petites lames de fluide.

> [!INDICATION]
> Évaluer séparément le travail que le fluide amont effectue à l’entrée et celui que le fluide suivi doit fournir pour sortir.

#### Solution

On note $\Omega$ le volume fixe de la machine. Il n’a pas de frontière matérielle aux sections $e$ et $s$ : du fluide y entre et en sort. On choisit maintenant les mêmes particules aux deux instants, comme indiqué par les crochets :

```text
                       entrée e                 sortie s
écoulement →              |                         |
volume de contrôle        |----------- Ω -----------|
à t             [ lame e  |----------- Ω -----------]
à t+dt                    [----------- Ω -----------| lame s ]
```

À chaque section, on repère la pression $p$, la masse volumique $\rho$, la vitesse $v$, l’altitude $z$ et l’énergie interne massique $u$. En régime permanent, le débit massique $D_m=\rho v S$ est le même aux deux sections, sans imposer l’égalité des débits volumiques. Les deux lames ont la masse $\mathrm dm=D_m\,\mathrm dt$.

L’énergie du fluide contenu dans $\Omega$ a la même valeur aux deux instants. Pour calculer la variation d’énergie du système **fermé**, il reste donc seulement à soustraire l’énergie de la lame $e$ à celle de la lame $s$. Avec $\epsilon=u+v^2/2+gz$ :

$$\mathrm dE_{\mathrm{fermé}}=(\epsilon_s-\epsilon_e)\,\mathrm dm.$$

À l’entrée, le déplacement de la frontière dans le sens de la force pressante fournit le travail $+p_e S_e v_e\,\mathrm dt=+p_e\nu_e\,\mathrm dm$, où $\nu=1/\rho$. À la sortie, la force extérieure est opposée au déplacement : son travail est $-p_s\nu_s\,\mathrm dm$. Notons $q$ la chaleur reçue et $w_u$ le travail reçu autre que ces deux travaux, par unité de masse. Le premier principe s’écrit

$$\epsilon_s-\epsilon_e=q+w_u+p_e\nu_e-p_s\nu_s.$$

Regrouper $u$ et $p\nu$ du même côté fait apparaître l’enthalpie $h=u+p\nu$ :

$$\boxed{h_s-h_e+\frac{v_s^2-v_e^2}{2}+g(z_s-z_e)=q+w_u}$$

> [!METHODE]
> Le terme $p\nu$ a une origine mécanique : faire entrer et sortir du fluide coûte du travail de pression. Une fois le bilan écrit en enthalpie, ne pas ajouter une seconde fois ces travaux.

### Q5
> [!INDICATION]
> Associer chaque portion du cycle à une machine. Pour décider de la quantité conservée, distinguer échangeur sans travail, compresseur idéal et vanne sans pièce mobile.

#### Solution

Dans le diagramme des frigoristes, l’abscisse est l’enthalpie massique, et chaque pression d’échange correspond à une isobare. On néglige ici les variations d’énergies cinétique et potentielle.

| Parcours | Composant | Transformation et justification |
|---|---|---|
| $1\to2$ | Compresseur | Le fluide reçoit du travail. On modélise la compression par une adiabatique réversible : $s_2=s_1$ mais $h_2>h_1$. |
| $2\to5$ | Condenseur | À haute pression constante, la vapeur surchauffée est ramenée à saturation en 3. Elle se liquéfie de 3 à 4, puis le liquide est sous-refroidi de 4 à 5. Le fluide cède de la chaleur. |
| $5\to6$ | Détendeur | Pas de chaleur ni de travail utile. Q4 impose $h_5=h_6$, malgré la baisse de pression et la vaporisation d’une partie du liquide. |
| $6\to1$ | Évaporateur | À basse pression constante, le liquide encore présent se vaporise jusqu’en 7. De 7 à 1, la vapeur est surchauffée. Le fluide reçoit de la chaleur. |

> [!PIEGE]
> Adiabatique ne veut pas dire isentropique. La compression **modélisée réversible** est isentropique. Le laminage dans un détendeur est isenthalpique et irréversible : le qualificatif « réversible » appliqué au cycle ne peut pas être pris à la lettre pour cet organe.

### Q6
> [!INDICATION]
> Dans quel état physique doit se trouver le fluide à l’aspiration du compresseur, même en présence d’une petite fluctuation de fonctionnement ?

#### Solution

En 7, on vient d’achever la vaporisation. S’arrêter exactement sur la courbe de vapeur saturée ne laisserait aucune marge. Le **léger réchauffement isobare de 7 à 1** place l’aspiration dans le domaine de la vapeur surchauffée. On évite l’arrivée de liquide et les sollicitations mécaniques qu’entraînerait sa présence dans le compresseur.

### Q7
> [!INDICATION]
> Suivre l’effet d’une diminution de l’enthalpie avant le détendeur jusque dans l’évaporateur.

#### Solution

En 4, le fluide est liquide saturé. Le **sous-refroidissement** jusqu’en 5 garantit la présence de liquide en amont du détendeur. Plus $h_5$ est faible, plus $h_6$ est faible, puisque la détente conserve $h$. À basse pression donnée, cela signifie que le mélange sortant contient une plus petite fraction de vapeur. Davantage de liquide reste à vaporiser en recevant de la chaleur de la source froide. À $h_1$ fixé, le gain thermique par kilogramme, $h_1-h_6$, est donc plus élevé.

### Q8
> [!INDICATION]
> Les $60\ \mathrm{kW}$ se rapportent à l’échange avec la source froide. Isoler l’organe dans lequel cet échange a lieu, et non le cycle entier.

#### Solution

Le fluide reçoit dans l’évaporateur une chaleur massique $q_f=h_1-h_6$. En une seconde, la masse qui y circule est donnée par le débit $D_m$. Ainsi

$$\dot Q_f=D_m(h_1-h_6).$$

Il faut relever $h_1$ et $h_6$ sur l’axe des enthalpies ; on peut remplacer $h_6$ par $h_5$ :

$$\boxed{D_m=\frac{60}{h_1-h_5}\ \mathrm{kg\,s^{-1}} \quad\text{pour les valeurs de }h\text{ en }\mathrm{kJ\,kg^{-1}}}$$

Le quotient d’un nombre de $\mathrm{kJ\,s^{-1}}$ par un nombre de $\mathrm{kJ\,kg^{-1}}$ donne directement des $\mathrm{kg\,s^{-1}}$. La page extraite ne contient pas l’échelle nécessaire pour aller plus loin.

### Q9
> [!INDICATION]
> Écrire la chaleur utile et le travail consommé pour **une même masse** de frigorigène. Lesquelles des trois enthalpies sont aux bornes du condenseur ?

#### Solution

Le débit transportant la chaleur est le même que celui comprimé. Par kilogramme, le fluide **cède** $h_2-h_5$ au condenseur et **reçoit** $h_2-h_1$ dans le compresseur adiabatique idéal. Les deux nombres sont positifs :

$$\boxed{\eta_{\mathrm{th}}=\frac{h_2-h_5}{h_2-h_1}}$$

Un contrôle est de récrire le numérateur comme somme de $h_2-h_1$ et de $h_1-h_6$, puisque $h_6=h_5$. Le résultat est alors $1+$ le rapport de l’effet froid au travail. On ne peut pas chiffrer ce rapport sans les abscisses de la page 3.

> [!PIEGE]
> Le COP de Q3 n’est pas une valeur de remplacement pour la lecture manquante. Il ne décrit pas le cycle avec laminage et surchauffe.

### Q10
> [!INDICATION]
> Faire un bilan de puissance sur la PAC entière. Si le prélèvement froid est connu et la puissance d’entrée mesurée, a-t-on encore besoin des enthalpies ?

#### Solution

Sur un cycle, le fluide ne stocke pas d’énergie. Dans le bilan à deux sources, la puissance de chauffage est la somme de la puissance reçue au compresseur et de la puissance prélevée à froid. À $\dot Q_f=60\ \mathrm{kW}$ maintenus, cela donne $79\ \mathrm{kW}$ livrés pour $19\ \mathrm{kW}$ fournis :

$$\boxed{\eta_{\mathrm{réel}}=\frac{60+19}{19}\simeq4{,}16}$$

Il faut ainsi fournir près d’un kilowatt de travail pour quatre kilowatts de chauffage, et non pour dix comme dans la limite de Carnot de Q3. La compression isentropique de Q9 sert de référence idéale : si le travail nécessaire augmente à prélèvement donné, le COP diminue. Sans valeurs d’enthalpie, on ne mesure pas l’écart avec cette seconde référence. Le bilan suppose aussi qu’on n’attribue pas à la source chaude des pertes qui partiraient vers un troisième milieu.

**I.C — Dimensionnement simplifié de l’échangeur du collecteur**

**I.C.1 — Détermination de $T(x)$ dans un module**

### Q11
> [!INDICATION]
> Isoler une tranche de longueur $\mathrm dx$ sur le trajet effectif de l’eau. Comparer le flux d’enthalpie sortant au flux entrant.

#### Solution

Entre $x$ et $x+\mathrm dx$, la température du fluide varie de $\mathrm dT$. Pour de l’eau de capacité thermique massique constante, la puissance de réchauffement est $D_{m0}c_e\,\mathrm dT$. Il n’y a ni stockage en régime permanent ni travail utile dans cette tranche. La puissance thermique reçue vaut $p_{\mathrm{th}}(x)\,\mathrm dx$. Il vient

$$\boxed{\frac{\mathrm dT}{\mathrm dx}=\frac{\alpha}{D_{m0}c_e}(T_e-T)}$$

Le signe fournit un contrôle immédiat : tant que l’eau du circuit est plus froide que les eaux usées, elle se réchauffe dans le sens de l’écoulement.

### Q12
> [!INDICATION]
> Chercher d’abord la température qui rend le second membre nul. Résoudre ensuite l’équation pour l’écart à cette température.

#### Solution

$T_e$ est constant. L’écart $\Theta=T-T_e$ vérifie $\mathrm d\Theta/\mathrm dx=-\alpha\Theta/(D_{m0}c_e)$. Sa valeur initiale est $T_i-T_e$. L’intégration donne

$$T(x)=T_e+(T_i-T_e)\exp\!\left(-\frac{\alpha x}{D_{m0}c_e}\right).$$

Par identification avec la forme proposée, on obtient **$A=T_i-T_e$** et

$$\boxed{l_c=\frac{D_{m0}c_e}{\alpha}}.$$

Le numérateur a l’unité $\mathrm{W\,K^{-1}}$ et le dénominateur l’unité $\mathrm{W\,m^{-1}\,K^{-1}}$ : $l_c$ est bien une longueur.

### Q13
> [!INDICATION]
> Comparer l’écart initial à l’écart subsistant après un trajet égal à la longueur caractéristique.

#### Solution

À $x=l_c$,

$$\frac{T_e-T(l_c)}{T_e-T_i}=\exp(-1)\simeq0{,}37.$$

Le fluide a donc effectué environ $63\,\%$ de la montée possible en température. **$l_c$ est une longueur caractéristique d’approche de l’équilibre**, pas une longueur au bout de laquelle $T_e$ serait atteinte exactement. À débit plus grand, il faut davantage de longueur pour obtenir la même réduction relative de l’écart.

**I.C.2 — Détermination de la longueur totale $L$ de l’échangeur**

### Q14
> [!INDICATION]
> Faire le bilan de l’évaporateur englobant les deux fluides. Utiliser les températures d’entrée et de sortie de cet appareil, pas celles du collecteur.

#### Solution

L’enceinte isolée peut transmettre de la chaleur **entre** les deux fluides sans en échanger avec l’air extérieur. La puissance gagnée par le R134a a pour valeur la puissance perdue par l’eau qui passe de $15{,}0$ à $13{,}0\,^\circ\mathrm C$ :

$$\dot Q_f=D_{m1}c_e(T_{E1}-T_{S1}).$$

On déduit

$$\boxed{D_{m1}=\frac{\dot Q_f}{c_e(T_{E1}-T_{S1})}\simeq7{,}18\ \mathrm{kg\,s^{-1}}}$$

> [!PIEGE]
> Le réchauffement de $3{,}0\ \mathrm K$ a lieu dans le collecteur ; la chute de $2{,}0\ \mathrm K$ a lieu dans l’évaporateur. Les pertes dans les canalisations empêchent de confondre ces écarts.

### Q15
> [!INDICATION]
> La position des modules dans la rue ne dit pas si le débit se partage. Regarder leur raccordement hydraulique.

#### Solution

Les modules sont posés les uns à la suite des autres mais raccordés **en parallèle**. Par conservation de la masse, la somme des débits de branche est le débit du circuit. Pour des modules identiques également alimentés, $N_mD_{m0}=D_{m1}$, d’où

$$\boxed{D_{m0}=\frac{D_{m1}}{45}\simeq0{,}159\ \mathrm{kg\,s^{-1}}}$$

C’est ce débit, et non les $7{,}18\ \mathrm{kg\,s^{-1}}$, qui intervient dans la longueur caractéristique d’un module.

### Q16
> [!INDICATION]
> Distinguer la distance parcourue par une particule dans un module de la longueur de collecteur occupée par ce module.

> [!INDICATION]
> Appliquer la condition de sortie à l’exponentielle avant de sommer les longueurs posées.

#### Solution

Pour un module de longueur posée $L_0$, la distance développée est $4L_0$ : deux allers et deux retours. À la sortie, Q12 impose

$$T_e-T_f=(T_e-T_i)\exp(-4L_0/l_c).$$

Le logarithme du rapport « écart initial sur écart final » est positif dans ce problème. Il donne $4L_0/l_c$. La longueur d’installation pour les $N_m$ modules est alors

$$\boxed{L=\frac{N_m l_c}{4}\ln\!\left(\frac{T_e-T_i}{T_e-T_f}\right)}$$

> [!METHODE]
> Pour une loi exponentielle d’approche d’une limite, prendre le rapport des **écarts à la limite**, et non le rapport des températures elles-mêmes.

### Q17
> [!INDICATION]
> Calculer d’abord la longueur caractéristique par branche. Vérifier ensuite que le rapport dans le logarithme est supérieur à un.

#### Solution

Avec $\alpha=143\ \mathrm{W\,m^{-1}\,K^{-1}}$, on trouve $l_c=D_{m0}c_e/\alpha\simeq4{,}66\ \mathrm m$. L’écart entre les eaux usées et l’eau du circuit passe de $16-12{,}5=3{,}5\ \mathrm K$ à $16-15{,}5=0{,}5\ \mathrm K$. Il est divisé par sept.

La distance parcourue par le fluide est donc $l_c\ln 7\simeq9{,}07\ \mathrm m$ par module. Il faut la diviser par quatre pour obtenir la longueur posée, environ $2{,}27\ \mathrm m$, puis multiplier par 45 :

$$\boxed{L\simeq1{,}02\times10^2\ \mathrm m}$$

L’emprise est de l’ordre de cent mètres. Il s’agit d’un dimensionnement continu. Si chaque branche identique devait impérativement être constituée de tronçons entiers de $1\ \mathrm m$ et atteindre **au moins** le réchauffement visé à débit inchangé, on arrondirait sa longueur par excès, non à l’entier le plus proche.

### Q18
> [!INDICATION]
> La formule thermique ne contient pas la pression nécessaire pour faire circuler l’eau. Comment changeraient le débit par branche et la distance parcourue dans une branche ?

#### Solution

Le produit $N_m l_c$ ne dépend pas du nombre de branches quand $D_{m1}$ est fixé, car $l_c$ est proportionnel à $D_{m1}/N_m$. C’est pourquoi le **calcul thermique** donne la même longueur posée totale pour un seul module.

Le **calcul hydraulique**, lui, changerait. Un module unique devrait transporter tout le débit dans un passage au lieu d’une fraction de ce débit. À section identique la vitesse serait bien plus élevée, et la distance parcourue à cette vitesse plus longue. Il faudrait vaincre de fortes pertes de charge. Le raccordement en parallèle limite donc la hauteur manométrique nécessaire et le coût de pompage.

## Partie II — Éviter les pertes

La difficulté de cette partie n’est pas d’additionner deux résistances ; elle est de savoir **quand** les additionner. À découvert, plusieurs mécanismes contribuent simultanément aux pertes. Sous couverture, le flux qui traverse l’isolant doit ensuite passer de sa surface à l’air.

### Q19
> [!INDICATION]
> Relier le flux thermique à travers une plaque d’épaisseur constante à la différence de température entre ses deux faces.

#### Solution

En régime permanent unidimensionnel, la loi de Fourier intégrée sur l’épaisseur donne $P=\lambda S(T_{\mathrm{chaud}}-T_{\mathrm{froid}})/e$. La définition de la résistance est $P=\Delta T/R_{\mathrm{th}}$. Par identification,

$$\boxed{R_{\mathrm{couv}}=\frac{e}{\lambda S}}.$$

Pour $50\ \mathrm m$ par $20\ \mathrm m$, $S=1\,000\ \mathrm{m^2}$. L’épaisseur est $0{,}015\ \mathrm m$, d’où $R_{\mathrm{couv}}\simeq5{,}56\times10^{-4}\ \mathrm{K\,W^{-1}}$. Cette petite valeur est celle de **toute la couverture**, de très grande surface.

### Q20
> [!INDICATION]
> Intégrer la loi de Newton sur la surface et comparer le résultat à la définition d’une résistance thermique.

#### Solution

En supposant uniformes le coefficient $h$ et les températures, l’intégration de $\mathrm dP=h(T_{\mathrm{surface}}-T_a)\,\mathrm dS$ donne

$$P=hS(T_{\mathrm{surface}}-T_a).$$

Ainsi

$$\boxed{R_{\mathrm{conv}}=\frac{1}{hS}=2{,}0\times10^{-5}\ \mathrm{K\,W^{-1}}}$$

La présence de $\mathrm dS$ dans la loi locale montre que le $50$ du document est un coefficient **surfacique** en $\mathrm{W\,m^{-2}\,K^{-1}}$, malgré l’unité abrégée dans le texte. La résistance convective est ici environ 28 fois plus petite que celle de la couverture.

### Q21
> [!INDICATION]
> Construire deux lignes de bilan, « ouvert » et « fermé ». Sur laquelle la couverture change-t-elle quelque chose ?

> [!INDICATION]
> À découvert, partir de la convection pour remonter aux pertes totales. Sous couverture, éliminer la température de sa face extérieure en utilisant les résistances de Q19 et Q20.

#### Solution

**1. Construire le calendrier.** On néglige le chauffage pendant les deux semaines de vidange. Sur les 50 semaines restantes, l’ouverture représente $5\times14+2\times10=90$ heures par semaine. Les $78$ autres heures sont des heures de fermeture avec bassin en eau. Il en résulte $4\,500\ \mathrm h$ d’ouverture et $3\,900\ \mathrm h$ de fermeture.

**2. Déterminer les puissances.** À découvert, la convection représente les $30\,\%$ restants après l’évaporation ($40\,\%$) et le rayonnement ($30\,\%$). La convection seule donnerait $760\ \mathrm{kW}$ pour l’écart moyen $27-11{,}8=15{,}2\ \mathrm K$. La puissance totale nue est donc

$$P_{\mathrm{nu}}=\frac{hS(27-11{,}8)}{0{,}30}\simeq2{,}53\ \mathrm{MW}.$$

On suppose que la couverture supprime pratiquement l’évaporation, le rayonnement étant donné négligeable. On conserve le même coefficient de convection sur la face externe. Le flux conduit de l’eau vers cette face est aussi le flux convecté de cette face à l’air. La somme des chutes de température conduit à

$$P_{\mathrm{couvert}}=\frac{27-11{,}8}{R_{\mathrm{couv}}+R_{\mathrm{conv}}}\simeq26{,}4\ \mathrm{kW}.$$

**3. Pondérer par les durées.** Faute de températures moyennes distinctes d’ouverture et de fermeture, on utilise ici la moyenne annuelle pour chacune.

| Énergie perdue | Ouvert, $4\,500\ \mathrm h$ | Fermé, $3\,900\ \mathrm h$ | Total |
|---|---:|---:|---:|
| Sans dispositif | $11{,}40\ \mathrm{GWh}$ | $9{,}88\ \mathrm{GWh}$ | $21{,}28\ \mathrm{GWh}$ |
| Avec dispositif | $11{,}40\ \mathrm{GWh}$ | $0{,}103\ \mathrm{GWh}$ | $11{,}50\ \mathrm{GWh}$ |

L’économie est d’environ **$9{,}78\ \mathrm{GWh}$ par an, soit $46\,\%$**. Le gain est presque égal à la fraction de temps pendant laquelle le bassin est couvert : sur cette plage, la puissance a été divisée par près de cent.

**4. Interpréter plutôt que surajuster.** Le gain de surface estimé dépasse les 15 à 40 % annoncés. On ne mesure pas ici une économie sur le compteur de gaz : parois, renouvellement d’eau, rendement de chauffage et autres usages peuvent intervenir. De plus, la température de $7{,}4\,^\circ\mathrm C$ est une moyenne de **minimales**. Si, à titre de test, on la substituait à la température de fermeture, le gain sur ces seules heures passerait à environ $12{,}6\ \mathrm{GWh}$. Ce n’est pas une seconde mesure ; une prévision plus précise demanderait la météo sur les heures réellement couvertes.

> [!PIEGE]
> Ajouter les résistances de conduction et de convection **sous couverture** ne signifie pas qu’il faut ajouter une « résistance d’évaporation » en série à découvert. À découvert, le document donne des fractions de **puissance**.

## Partie III — Réguler la température de l’air

Le bloc 1 fabrique une tension croissante avec la température ; le bloc 2 doit fournir une commande positive quand il fait trop froid. La distinction entre **centre** et **largeur** du cycle d’hystérésis permet de dimensionner les composants sans résoudre simultanément toutes les équations.

**III.A — Étude du capteur de température**

### Q22
> [!INDICATION]
> Identifier la résistance entre le point de mesure et la masse. Le bloc qui suit charge-t-il le pont diviseur ?

#### Solution

Le courant qui traverse $R(T)$ puis $R_0$ vaut $V_0/(R(T)+R_0)$, puisque l’entrée idéale ne consomme aucun courant. La tension de sortie du premier bloc est prise aux bornes de la résistance **fixe**. Il vient

$$\boxed{v_1(T)=\frac{V_0R_0}{R(T)+R_0}}.$$

Vérification de sens : lorsque la température augmente, la résistance de la CTN diminue, le courant augmente et la tension sur $R_0$ augmente. Ce sens de variation sera déterminant pour commander le chauffage.

### Q23
> [!INDICATION]
> Le modèle affine porte sur la tension et non sur la résistance. Transformer d’abord toute la table du constructeur.

> [!INDICATION]
> Pour valider l’ajustement, examiner aussi une erreur exprimée en volts : un coefficient de corrélation seul ne donne pas l’échelle des écarts.

#### Solution

Pour chaque température, on évalue $3\,300/(330+R(T))$ en volts :

| $T$ en °C | $-5$ | $0$ | $5$ | $10$ | $15$ | $20$ | $25$ | $30$ | $35$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $v_1$ en V | $2{,}242$ | $2{,}652$ | $3{,}095$ | $3{,}559$ | $4{,}039$ | $4{,}522$ | $5{,}000$ | $5{,}465$ | $5{,}910$ |

On minimise la somme des carrés des écarts à $a+bT$ sur les neuf points. La pente est le quotient de $\sum (T_i-\bar T)(v_{1i}-\bar v_1)$ par $\sum (T_i-\bar T)^2$ ; l’ordonnée à l’origine est $\bar v_1-b\bar T$. Ici $\bar T=15\,^\circ\mathrm C$ et $\bar v_1\simeq4{,}0537\ \mathrm V$. L’ajustement donne

$$\boxed{v_1(T)\simeq 2{,}6594+0{,}09295\,T \quad (v_1\text{ en V, }T\text{ en }^\circ\mathrm C)}$$

Le coefficient de détermination est $R^2\simeq0{,}9996$. Les tensions s’alignent donc très bien à l’échelle des quelques volts parcourus ; le plus grand résidu absolu vaut environ $47\ \mathrm{mV}$ sur le tableau complet. **Modèle affine validé comme approximation**, à distinguer d’un étalonnage exact au dixième de degré.

**III.B — Étude du bloc 2**

### Q24
> [!INDICATION]
> Identifier sur quelle entrée revient la sortie. Une petite augmentation de sortie est-elle corrigée ou renforcée ?

> [!INDICATION]
> Supposer successivement chacune des deux saturations et tester le signe de $v_+-v_-$. Indiquer le sens de parcours du tracé.

#### Solution

Pour $E=0$, $R_1$ relie l’entrée non inverseuse à la masse et $R_2$ la relie à la sortie. Aucun courant n’entre dans l’ALI. En posant $\beta=R_1/(R_1+R_2)$, on a donc $v_+=\beta v_s$ et $v_-=v_e$.

Si $v_s$ augmente à $v_e$ fixé, $v_+$ augmente ; cette variation sollicite une augmentation supplémentaire de $v_s$. Cette réaction positive rend instable l’éventuel équilibre linéaire d’un amplificateur de très grand gain. On cherche les **états saturés cohérents**, et non une solution obtenue en imposant $v_+=v_-$ partout.

| Sortie supposée | Condition de cohérence | Perte de cet état |
|---|---|---|
| $+V_{\mathrm{sat}}$ | $\beta V_{\mathrm{sat}}-v_e>0$ | En montée, au franchissement de $V_H=+\beta V_{\mathrm{sat}}$. |
| $-V_{\mathrm{sat}}$ | $-\beta V_{\mathrm{sat}}-v_e<0$ | En descente, au franchissement de $V_L=-\beta V_{\mathrm{sat}}$. |

```text
v_s
+Vsat  ──────────┬─────→──────┐   parcours haut en montée
                 ↑            ↓
−Vsat            └─────←──────┴────────
                 V_L          V_H       v_e →
```

À gauche des deux seuils, seule la sortie haute est stable ; à droite, seule la sortie basse l’est. Au milieu, les deux états sont possibles : le sens de parcours ou l’état antérieur fait partie de la réponse.

### Q25
> [!INDICATION]
> Deux mots sont à justifier : le sens du basculement en montée et la dépendance à l’histoire de l’entrée.

#### Solution

Le montage est un **comparateur inverseur à hystérésis**, ou déclencheur de Schmitt inverseur. « Inverseur » car une entrée qui croît suffisamment fait descendre la sortie ; « à hystérésis » car le retour ne se fait pas au seuil de l’aller. Cette seconde propriété empêche des basculements répétés lorsqu’un faible bruit fait osciller la température autour d’un seul seuil.

### Q26
> [!INDICATION]
> Refaire la loi des nœuds pour $E$ constant. Déterminer ce qui change dans les deux conditions de cohérence de Q24.

#### Solution

Au nœud non inverseur, le courant venant de $E$ et celui venant de la sortie ont une somme nulle :

$$\frac{E-v_+}{R_1}+\frac{v_s-v_+}{R_2}=0.$$

On obtient $v_+=(1-\beta)E+\beta v_s$. Pour $m=(1-\beta)E$, l’écart d’entrée de l’ALI vaut $m+\beta v_s-v_e$. Partant de la sortie haute, il change de signe lorsque $v_e$ **monte** jusqu’à $m+\beta V_{\mathrm{sat}}$. Partant de la sortie basse, le changement se produit lorsque $v_e$ **descend** jusqu’à $m-\beta V_{\mathrm{sat}}$.

Le tracé est donc celui-ci, avec des flèches verticales aux nouvelles abscisses :

```text
+Vsat  ──────────┬──────→──────┐
                 ↑             ↓
−Vsat            └──────←──────┴────────
              m−βVsat       m+βVsat      v_e →
```

L’apport de $E$ **déplace le cycle sur l’axe des entrées**. Il ne modifie ni les saturations ni la largeur du cycle.

### Q27
> [!INDICATION]
> Former la moyenne et la différence des abscisses de basculement. La première sert à régler une consigne, la seconde une bande.

#### Solution

Les seuils, réexprimés avec les résistances, sont

$$\begin{aligned}
V_L&=\frac{R_2E-R_1V_{\mathrm{sat}}}{R_1+R_2},\\
V_H&=\frac{R_2E+R_1V_{\mathrm{sat}}}{R_1+R_2}.
\end{aligned}$$

La moyenne des deux élimine le terme de saturation ; la différence élimine le terme en $E$. On trouve donc

$$\begin{aligned}
m&=\frac{R_2}{R_1+R_2}E,\\
V_H-V_L&=\frac{2R_1}{R_1+R_2}V_{\mathrm{sat}}.
\end{aligned}$$

Les niveaux de sortie restent **$+15\ \mathrm V$ et $-15\ \mathrm V$**. La demi-largeur sur l’axe d’entrée est $\beta V_{\mathrm{sat}}$, à ne pas confondre avec l’amplitude de sortie.

**III.C — Étude du dispositif complet**

### Q28
> [!INDICATION]
> Les résistances du comparateur restent fixes lorsqu’on déplace la consigne. Que devient une même largeur en volts si la sensibilité du capteur change ?

#### Solution

Le bloc 2 fabrique deux seuils distants d’une valeur fixe, centrés sur une tension proportionnelle à $E(T_c)$, donc affine en $T_c$. Pour que ces seuils représentent les températures $T_c-\Delta T$ et $T_c+\Delta T$ pour **toutes** les consignes, il faut une conversion compatible. Avec la loi affine du bloc 1,

$$v_1(T_c\pm\Delta T)=(a+bT_c)\pm b\Delta T.$$

La partie centrale varie avec la consigne et la demi-largeur est indépendante de celle-ci. Si la sensibilité variait nettement avec la température, le même intervalle de tensions correspondrait en général à des écarts thermiques différents ; il faudrait corriger le capteur ou déplacer les seuils autrement.

### Q29
> [!INDICATION]
> Identifier les demi-largeurs du cycle calculées d’une part dans le bloc 1, d’autre part dans le bloc 2.

#### Solution

$v_1$ croît avec $T$. Lorsque la température monte, l’arrêt doit avoir lieu au seuil haut ; lorsqu’elle baisse, la remise en marche intervient au seuil bas. L’écart entre ces tensions est $2b\Delta T$. Or Q27 donne l’écart $2\beta V_{\mathrm{sat}}$. On impose donc

$$\frac{R_1}{R_1+R_2}=\frac{b\Delta T}{V_{\mathrm{sat}}}.$$

En isolant la résistance inconnue :

$$\boxed{R_2=R_1\left(\frac{V_{\mathrm{sat}}}{b\Delta T}-1\right)}$$

> [!PIEGE]
> $\Delta T$ est l’écart d’un seuil à la consigne, pas l’écart entre les deux seuils. La bande thermique complète vaut $0{,}4\,^\circ\mathrm C$.

### Q30
> [!INDICATION]
> Après les largeurs, identifier les centres. Comparer les termes indépendants de la consigne.

#### Solution

Le capteur associe à $T_c$ la tension $a+bT_c$, moyenne des deux tensions de basculement recherchées. Le comparateur place son centre à $(1-\beta)E(T_c)$. On doit donc avoir, identiquement en $T_c$,

$$(1-\beta)(\alpha_0+\alpha T_c)=a+bT_c.$$

Les termes constants donnent $(1-\beta)\alpha_0=a$. En remplaçant $\beta$ par $b\Delta T/V_{\mathrm{sat}}$ :

$$\boxed{\alpha_0=\frac{aV_{\mathrm{sat}}}{V_{\mathrm{sat}}-b\Delta T}}$$

Cette grandeur est une tension ; aucune conversion de $T_c$ en kelvins n’est à effectuer dans la loi d’étalonnage.

### Q31
> [!INDICATION]
> Utiliser la même identité que pour l’ordonnée à l’origine, mais comparer cette fois les variations pour un degré de consigne supplémentaire.

#### Solution

Le centre se déplace de $(1-\beta)\alpha$ volts par degré de consigne, alors que le capteur varie de $b$ volts par degré. L’égalité des pentes impose

$$\boxed{\alpha=\frac{b}{1-\beta}=\frac{bV_{\mathrm{sat}}}{V_{\mathrm{sat}}-b\Delta T}}$$

Le centre subit une légère atténuation par le pont : il est donc normal que la pente de la tension de commande $E$ doive être un peu **supérieure** à celle du capteur.

### Q32
> [!INDICATION]
> Comparer la demi-largeur électrique recherchée à la tension de saturation. Cette comparaison permet de contrôler l’ordre de grandeur du rapport des résistances.

#### Solution

Avec l’ajustement des neuf points, $b\Delta T\simeq18{,}59\ \mathrm{mV}$ alors que $V_{\mathrm{sat}}=15\ \mathrm V$. La fraction de sortie à réinjecter est donc seulement $\beta\simeq1{,}24\times10^{-3}$. Les trois formules précédentes conduisent à

$$\begin{aligned}
R_2&\simeq80{,}6\ \mathrm{k\Omega}\quad (R_1=100\ \Omega),\\
\alpha_0&\simeq2{,}663\ \mathrm V,\\
\alpha&\simeq0{,}0931\ \mathrm{V\,^\circ C^{-1}}.
\end{aligned}$$

Les résistances nécessaires ont un rapport élevé mais accessible. La consigne électrique va d’environ $3{,}13$ à $5{,}45\ \mathrm V$ entre $5$ et $30\,^\circ\mathrm C$, très près de la tension prédite par la droite du capteur. Un point de vigilance est la précision : à $10\,^\circ\mathrm C$, par exemple, l’écart entre le point du tableau et cette droite est d’environ $30\ \mathrm{mV}$, supérieur à $b\Delta T$. **La largeur nominale du cycle est dimensionnée ; l’exactitude absolue de ses températures de basculement demanderait un étalonnage plus fin.**

## Partie IV — Des toboggans sous contrôle

Le gain d’énergie cinétique dépend seulement de la dénivellation. La durée de descente, elle, dépend de la longueur de la trajectoire. C’est pourquoi les deux calculs n’utilisent pas les mêmes données.

### Q33
> [!INDICATION]
> Compter l’angle total en radians et fixer le signe avec le sens de l’axe indiqué dans la question numérotée.

#### Solution

On prend pour $z$ la profondeur comptée depuis le départ : $z$ augmente vers le bas. La relation $z=\alpha\theta$ doit donner $h$ à la dernière position, après $n$ tours, soit $\theta=2\pi n$. Il vient

$$\boxed{\alpha=\frac{h}{2\pi n}\simeq0{,}277\ \mathrm{m\,rad^{-1}}}.$$

Le signe est positif pour la verticale descendante. Dans le passage dupliqué qui parle d’une verticale ascendante, c’est la **variation d’altitude** qui vaudrait $-\alpha\theta$ avec cette même valeur positive de $\alpha$.

### Q34
> [!INDICATION]
> Examiner le travail de la force de contact. Est-il nécessaire de connaître la vitesse angulaire pour appliquer le théorème de l’énergie cinétique ?

#### Solution

La réaction du toboggan, sans frottement, est normale à la trajectoire. Elle en change la direction mais ne travaille pas. Le poids fournit le travail $mgh$ pendant la descente. Comme le baigneur part du repos,

$$\frac12 mv_f^2=mgh.$$

Ainsi

$$\boxed{v_f=\sqrt{2gh}\simeq8{,}9\ \mathrm{m\,s^{-1}}}$$

Ni le rayon ni le nombre de tours n’interviennent : un autre profil sans frottement et de même dénivellation donnerait la même vitesse finale.

### Q35
> [!INDICATION]
> Dérouler le cylindre portant l’hélice. Sur le dessin développé, quelle est la longueur du trajet et son inclinaison ?

> [!INDICATION]
> Projeter le poids sur la tangente, ou déterminer comment le carré de la vitesse varie avec l’abscisse curviligne.

#### Solution

L’hélice déroulée est le segment d’un triangle rectangle de côtés $2\pi nR$ et $h$. Sa longueur est donc

$$\ell=\sqrt{(2\pi nR)^2+h^2}\simeq29{,}2\ \mathrm m.$$

Sa tangente a une inclinaison constante d’angle $\gamma$ tel que $\sin\gamma=h/\ell$. La composante tangentielle de l’accélération vaut donc $g\sin\gamma=gh/\ell$, constante. La **norme de la vitesse** croît linéairement avec le temps, de zéro à $v_f$ ; sa moyenne est $v_f/2$. La descente dure environ $2\ell/v_f=6{,}6\ \mathrm s$. La période de passage au vert doit inclure la marge supplémentaire :

$$\boxed{t_f=\frac{2\sqrt{(2\pi nR)^2+h^2}}{\sqrt{2gh}}+t_m\simeq11{,}6\ \mathrm s}$$

> [!PIEGE]
> Diviser la longueur par la vitesse **finale** sous-estimerait de moitié la durée du trajet. Ce n’est pas non plus une chute verticale libre : la réaction intervient dans la direction du mouvement, même si elle ne travaille pas.

## Partie V — Une eau traitée par électrolyse

Les comptages changent de nature au fil de cette partie : nombre de motifs par maille, nombre d’atomes de chlore par espèce en solution, puis nombre d’électrons par molécule formée. Expliciter à chaque fois ce que l’on compte évite les facteurs deux incorrects.

**V.A — Étude du réseau cristallin NaCl**

### Q36
> [!INDICATION]
> Sur une arête, partir d’un chlorure de sommet. Quel ion rencontre-t-on avant d’atteindre le sommet suivant ?

#### Solution

Le réseau cubique à faces centrées des chlorures comporte des sites octaédriques au milieu des arêtes et au centre du cube. Tous sont occupés par les ions sodium. Sur une arête, les centres se succèdent donc dans l’ordre chlorure–sodium–chlorure, avec une distance $a/2$ entre voisins de signes opposés. Le paramètre de maille $a$ est le côté de ce cube conventionnel. Avec le contact des ions voisins,

$$\boxed{a=2(R_-+R_+)=556\ \mathrm{pm}}.$$

> [!PIEGE]
> La formule de contact sur une diagonale de face pour des boules identiques en empilement compact n’est pas la condition utilisée dans ce cristal à deux espèces.

### Q37
> [!INDICATION]
> Compter indépendamment les ions du réseau des chlorures et ceux des sites octaédriques. Un ion au milieu d’une arête appartient à plusieurs mailles.

#### Solution

Les huit sommets contribuent pour un chlorure au total, et les six centres de face pour trois autres : quatre chlorures par maille. Pour le sodium, l’ion au centre appartient entièrement à la maille, et les douze milieux d’arêtes contribuent chacun pour un quart : quatre sodiums également. Il y a donc **quatre motifs NaCl** et non huit motifs.

La masse d’une mole de motifs est $58{,}5\ \mathrm{g}$. Pour passer à la masse d’une maille, on multiplie la masse molaire par quatre et on divise par $N_A$. Avec $a=5{,}56\times10^{-10}\ \mathrm m$ :

$$\boxed{\rho=\frac{4(M_{\mathrm{Na}}+M_{\mathrm{Cl}})}{N_Aa^3}\simeq2{,}26\times10^3\ \mathrm{kg\,m^{-3}}}$$

Soit environ $2{,}26\ \mathrm{g\,cm^{-3}}$, ordre de grandeur plausible pour le cristal. Il ne s’agit pas de la masse volumique apparente d’un récipient rempli de grains de sel, qui inclurait des espaces vides.

**V.B — Exploitation du diagramme $E$–pH du chlore**

**V.B.1 — Diagramme du chlore**

### Q38
> [!INDICATION]
> Classer les espèces d’abord par nombre d’oxydation, puis séparer celles qui ont le même nombre d’oxydation par un argument acido-basique.

#### Solution

Un faible potentiel favorise les formes réduites ; un potentiel élevé favorise les formes oxydées. L’état le plus réduit du chlore présent ici est $-\mathrm I$, celui du chlorure : c’est le grand domaine inférieur $A$. L’état intermédiaire est $0$, celui du dichlore moléculaire, dont le domaine $B$ se situe du côté acide.

Les deux autres formes ont le même nombre d’oxydation $+\mathrm I$ : perdre un proton ne change pas le degré d’oxydation. L’acide hypochloreux est la forme protonée, favorisée à plus bas pH ; l’ion hypochlorite est favorisé à plus haut pH. On a ainsi **$A=\mathrm{Cl^-}$, $B=\mathrm{Cl_2(aq)}$, $C=\mathrm{HClO}$, $D=\mathrm{ClO^-}$**.

### Q39
> [!INDICATION]
> La frontière entre les deux formes au même nombre d’oxydation met-elle en jeu un électron ? Utiliser la définition de la constante d’acidité.

#### Solution

La frontière entre $C$ et $D$ n’est pas une frontière redox. La constante est $K_a=a_{\mathrm{H^+}}a_{\mathrm{ClO^-}}/a_{\mathrm{HClO}}$. Dans l’approximation des solutions idéales utilisée pour le tracé, l’égalité des concentrations des deux formes impose donc $K_a=a_{\mathrm{H^+}}$. En prenant le logarithme décimal opposé :

$$\boxed{pK_a=\mathrm{pH}\text{ de la verticale }C/D}$$

Sur un diagramme complet, on projette cette **frontière** sur l’axe horizontal. La lettre $C$ ou la lettre $D$ est placée à l’intérieur de son domaine et ne fournit pas le $pK_a$. L’extrait conserve les graduations mais pas la verticale permettant la lecture numérique.

### Q40
> [!INDICATION]
> Écrire la loi de Nernst du couple moléculaire/ionique. La convention porte sur la concentration en **élément** chlore : comment exprimer la contribution du dichlore ?

> [!INDICATION]
> Pour exploiter les deux cotes isolées, chercher comment rejoindre le segment horizontal en partant de la frontière supérieure du domaine du dichlore.

#### Solution

Toutes les espèces chlorées sont aqueuses, y compris $\mathrm{Cl_2}$. Pour sa réduction en deux chlorures, la loi de Nernst s’écrit, avec $k=RT\ln(10)/F$,

$$E=E^\circ_{B/A}+\frac{k}{2}\log_{10}\!\left(\frac{a_{\mathrm{Cl_2}}}{a_{\mathrm{Cl^-}}^2}\right).$$

Sur la frontière, les deux contributions en atomes de chlore sont égales : $2[\mathrm{Cl_2}]=[\mathrm{Cl^-}]$. Leur somme vaut $c$. On a donc $[\mathrm{Cl^-}]=0{,}050\ \mathrm{mol\,L^{-1}}$ mais $[\mathrm{Cl_2}]=0{,}025\ \mathrm{mol\,L^{-1}}$. En divisant chaque concentration par la concentration standard, le quotient d’activités dans le logarithme vaut $10$. D’où la règle de lecture :

$$\boxed{E^\circ_{B/A}=E_{\mathrm{horizontal}\ B/A}-k/2}$$

**Reconstruction numérique.** Les traits eux-mêmes manquent. En identifiant les deux cotes isolées à $E_{C/B}(0)=1{,}56\ \mathrm V$ et au pH triple $2{,}17$, on peut néanmoins calculer l’ordonnée horizontale. La demi-réaction auxiliaire est

$$2\mathrm{HClO}+2\mathrm{H^+}+2e^-\rightleftharpoons\mathrm{Cl_2}+2\mathrm{H_2O}.$$

Sur $C/B$, les activités des espèces chlorées sont fixées ; le rapport de deux protons pour deux électrons donne une pente $-k$. À $25\,^\circ\mathrm C$, $k\simeq0{,}0592\ \mathrm V$. En allant de pH $0$ à pH $2{,}17$, on perd donc environ $0{,}128\ \mathrm V$. Le point triple est à environ $1{,}43\ \mathrm V$, et c’est aussi l’ordonnée de $B/A$. On conclut, sous cette attribution des cotes, à **$E^\circ_{B/A}\simeq1{,}40\ \mathrm V$**.

> [!PIEGE]
> Un segment horizontal signifie que le potentiel est indépendant du pH. Cela ne signifie pas qu’il s’agit du potentiel **standard** : le quotient d’activités n’est pas nécessairement égal à un.

### Q41
> [!INDICATION]
> Partir de la forme oxydée. Équilibrer l’oxygène par l’eau, l’hydrogène par les protons, puis la charge par les électrons.

#### Solution

L’atome de chlore de $\mathrm{HClO}$ se retrouve dans $\mathrm{Cl^-}$. Pour conserver l’oxygène, il faut une molécule d’eau du côté réduit ; il faut alors un proton supplémentaire à gauche. Le chlore passe de $+\mathrm I$ à $-\mathrm I$ en gagnant deux électrons :

$$\boxed{\mathrm{HClO}+\mathrm{H^+}+2e^-\rightleftharpoons\mathrm{Cl^-}+\mathrm{H_2O}}$$

La charge totale est $-1$ des deux côtés.

### Q42
> [!INDICATION]
> Dans la loi de Nernst, repérer le nombre de protons rapporté au nombre d’électrons. Pour vérifier une pente sur la figure, choisir deux points d’une seule et même frontière.

#### Solution

Pour Q41, l’eau liquide a une activité unité. La loi de Nernst donne

$$E_{C/A}=E^\circ_{C/A}+\frac{k}{2}\log_{10}\!\frac{a_{\mathrm{HClO}}}{a_{\mathrm{Cl^-}}}-\frac{k}{2}\,\mathrm{pH}.$$

Sur la frontière, chaque forme porte un seul chlore et les concentrations sont égales ; le logarithme du rapport des activités vaut zéro. On obtient donc

$$\boxed{\frac{\Delta E_{C/A}}{\Delta\mathrm{pH}}=-\frac{k}{2}\simeq-29{,}6\ \mathrm{mV}\text{ par unité de pH}}.$$

**Vérification à faire sur le graphique :** relever deux points suffisamment espacés sur $C/A$, dans la portion où $B$ et $D$ n’interviennent pas. Pour quatre unités de pH en plus, l’ordonnée doit baisser d’environ $0{,}118\ \mathrm V$. C’est une prédiction contrôlable ; les traits de l’extraction ne permettent pas de la transformer en mesure indépendante.

### Q43
> [!INDICATION]
> À quel pH la droite prolongée aurait-elle pour ordonnée le potentiel standard ? Utiliser un point appartenant à plusieurs frontières.

#### Solution

Sur $C/A$, l’équation se réduit à $E=E^\circ_{C/A}-(k/2)\,\mathrm{pH}$. L’ordonnée à pH nul de son **prolongement** est donc le potentiel standard. Inutile que le couple soit effectivement à la frontière des domaines stables à pH nul.

Au point triple $A,B,C$, cette droite passe par le potentiel de $B/A$. On remonte de la valeur d’environ $1{,}43\ \mathrm V$ d’un terme positif $(k/2)\times2{,}17$, soit environ $0{,}064\ \mathrm V$. Avec la même identification des repères qu’en Q40 :

$$\boxed{E^\circ_{C/A}\simeq1{,}50\ \mathrm V}$$

**V.B.2 — Diagramme de l’eau**

### Q44
> [!INDICATION]
> Écrire la réduction du dioxygène en milieu acide. Conserver d’abord le terme de pression dans la relation de Nernst.

#### Solution

La demi-équation de réduction est

$$\mathrm{O_2(g)}+4\mathrm{H^+}+4e^-\rightleftharpoons2\mathrm{H_2O}.$$

Le potentiel contient un terme $(k/4)\log_{10}(p_{\mathrm{O_2}}/p^\circ)$ et un terme $k\log_{10}(a_{\mathrm{H^+}})$. Le premier s’annule car la pression de tracé est $1\ \mathrm{bar}$ ; le second vaut $-k\,\mathrm{pH}$. On trouve en volts, à $25\,^\circ\mathrm C$,

$$\boxed{E_{\mathrm{O_2/H_2O}}=1{,}23-0{,}0592\,\mathrm{pH}}.$$

C’est la limite supérieure de stabilité thermodynamique de l’eau liquide.

### Q45
> [!INDICATION]
> Écrire la réduction produisant le dihydrogène dans la convention acide associée au potentiel standard fourni.

#### Solution

On utilise $2\mathrm{H^+}+2e^-\rightleftharpoons\mathrm{H_2(g)}$. Le terme de pression est cette fois $-(k/2)\log_{10}(p_{\mathrm{H_2}}/p^\circ)$ ; il s’annule aussi à la pression de tracé. Le potentiel standard est nul. Il reste, en volts,

$$\boxed{E_{\mathrm{H_2O/H_2}}=-0{,}0592\,\mathrm{pH}}.$$

La pente est la même qu’à Q44 : les deux réductions consomment un proton par électron. La droite obtenue est la limite inférieure de stabilité de l’eau.

### Q46
> [!INDICATION]
> Placer deux points pour chacune des droites de l’eau. Comparer les domaines sur une verticale de pH fixé, puis distinguer possibilité thermodynamique et observation expérimentale.

#### Solution

Voici des points de construction pour le tracé superposé :

| pH | $0$ | $7$ | $14$ |
|---|---:|---:|---:|
| Limite haute de l’eau, en V | $1{,}23$ | $0{,}82$ | $0{,}40$ |
| Limite basse de l’eau, en V | $0$ | $-0{,}41$ | $-0{,}83$ |

Tracer les deux parallèles par ces points, en prolongeant le graphique du chlore vers les potentiels négatifs. De bas en haut, marquer $\mathrm{H_2}$, puis $\mathrm{H_2O}$ entre les droites, puis $\mathrm{O_2}$. Pour situer l’ensemble par rapport au chlore, la limite supérieure du domaine $A$ est d’abord l’horizontale $A/B$, puis la droite $A/C$ de pente $-k/2$, puis $A/D$ de pente $-k$ (réduction de $\mathrm{ClO^-}$ avec deux protons et deux électrons). Cette limite se situe au-dessus de la droite $\mathrm{O_2/H_2O}$.

Il y a donc un domaine commun de stabilité pour **eau liquide et chlorure**, mais pas pour l’eau liquide et les oxydants chlorés aux conventions de tracé. Ces oxydants sont susceptibles d’oxyder l’eau en dioxygène. En sens électrolytique, l’oxydation de l’eau est thermodynamiquement accessible avant celle du chlorure. L’observation de dichlore à l’anode n’est pas une contradiction : les vitesses et notamment la surtension de dégagement de dioxygène sur l’électrode interviennent.

> [!METHODE]
> Un diagramme potentiel–pH permet de raisonner sur les équilibres et le sens thermodynamiquement favorable d’une réaction. Il ne donne ni la durée de conservation d’une solution ni le courant obtenu sur une électrode réelle.

**V.C — Étude de la cellule d’électrolyse**

### Q47
> [!INDICATION]
> Utiliser les deux produits observés. À quelle électrode les électrons sont-ils cédés par une espèce dissoute ?

#### Solution

À l’anode a lieu une oxydation. Le chlorure cède des électrons et conduit au dichlore **aqueux** observé :

$$\boxed{2\mathrm{Cl^-}\longrightarrow\mathrm{Cl_2(aq)}+2e^-}$$

À la cathode a lieu une réduction. Dans l’eau salée, on rend compte du dégagement de dihydrogène en écrivant

$$\boxed{2\mathrm{H_2O}+2e^-\longrightarrow\mathrm{H_2(g)}+2\mathrm{OH^-}}.$$

Les ions sodium ne participent pas à ces demi-équations. Chacune fait intervenir deux électrons, ce qui facilitera le comptage faradique.

### Q48
> [!INDICATION]
> Partir de deux atomes de chlore initialement au même nombre d’oxydation. Compléter le bilan aqueux en vérifiant à la fois les oxygènes et les charges.

#### Solution

Le dichlore réagit avec l’eau selon $\mathrm{Cl_2}+\mathrm{H_2O}\rightleftharpoons\mathrm{HClO}+\mathrm{H^+}+\mathrm{Cl^-}$. L’acide hypochloreux formé participe ensuite à l’équilibre $\mathrm{HClO}\rightleftharpoons\mathrm{H^+}+\mathrm{ClO^-}$. En additionnant les deux écritures, on élimine l’intermédiaire et on fait apparaître les deux produits demandés :

$$\boxed{\mathrm{Cl_2(aq)}+\mathrm{H_2O}\rightleftharpoons\mathrm{Cl^-}+\mathrm{ClO^-}+2\mathrm{H^+}}.$$

En ajoutant deux hydroxydes des deux côtés puis en simplifiant l’eau, on obtient l’écriture équivalente $\mathrm{Cl_2}+2\mathrm{OH^-}\rightleftharpoons\mathrm{Cl^-}+\mathrm{ClO^-}+\mathrm{H_2O}$. Ce bilan n’impose pas que toute la forme oxydée soit déprotonée au pH du bassin : la répartition $\mathrm{HClO/ClO^-}$ dépend du pH.

### Q49
> [!INDICATION]
> Comparer le nombre d’oxydation du chlore dans le réactif à celui qu’il possède dans chacun des deux produits.

#### Solution

Initialement, les atomes de chlore du dichlore sont au nombre d’oxydation $0$. Un atome finit au nombre $-\mathrm I$ dans le chlorure ; l’autre au nombre $+\mathrm I$ dans l’hypochlorite. **Une même espèce subit à la fois oxydation et réduction : c’est une dismutation.** Elle a lieu en solution et se distingue des échanges d’électrons aux électrodes de Q47.

### Q50
> [!INDICATION]
> Il est donné une masse de sel par volume, non une quantité de matière par volume. Choisir des unités de volume cohérentes.

#### Solution

La piscine contient $150\,000\ \mathrm L$. Pour chacun de ces litres, la teneur imposée est $5\ \mathrm g$ de sel. La masse initiale à apporter à l’eau supposée non salée est

$$\boxed{m_s=c_sV_0=750\ \mathrm{kg}}.$$

On retrouve directement le résultat avec $5\ \mathrm{kg\,m^{-3}}$ et $150\ \mathrm{m^3}$. La masse molaire de NaCl n’intervient pas : il ne s’agit pas encore d’un bilan d’électrolyse.

### Q51
> [!INDICATION]
> Convertir la production horaire en quantité de matière par seconde. Puis utiliser le coefficient des électrons dans la demi-équation anodique.

#### Solution

La masse molaire d’une molécule de dichlore correspond à deux atomes : $M_{\mathrm{Cl_2}}=71{,}0\ \mathrm{g\,mol^{-1}}$. La production maximale représente le débit molaire

$$\dot n_{\mathrm{Cl_2}}=\frac{26}{71{,}0\times3\,600}\simeq1{,}02\times10^{-4}\ \mathrm{mol\,s^{-1}}.$$

Chaque mole de $\mathrm{Cl_2}$ produite est associée au passage de deux moles d’électrons. Une mole d’électrons transporte en valeur absolue la charge $F$. Pour un fonctionnement sans courant parasite, on trouve

$$\boxed{i=2F\dot n_{\mathrm{Cl_2}}\simeq19{,}6\ \mathrm A}.$$

> [!PIEGE]
> Avec une production en moles **par heure**, le produit par $2F$ serait une charge par heure, pas une intensité en ampères.

### Q52
> [!INDICATION]
> Utiliser la puissance électrique reçue aux bornes de la cellule. Pour commenter, distinguer intensité élevée et puissance élevée.

#### Solution

La tension et le courant donnés positifs correspondent ici à un récepteur alimenté par le générateur. Au régime maximal idéal calculé :

$$\boxed{P=Ui\simeq7{,}5\times19{,}6\ \mathrm W\simeq147\ \mathrm W}.$$

Une heure à ce régime représente environ $0{,}15\ \mathrm{kWh}$ pour la cellule. Malgré une intensité voisine de $20\ \mathrm A$, la puissance reste modeste parce que la tension est de quelques volts. Ce résultat n’est pas la consommation électrique totale du système de piscine : les auxiliaires et leur durée de fonctionnement n’ont pas été évalués.

## Bilan

- **Thermodynamique :** commencer par la frontière du système. Sur un cycle fermé, l’énergie stockée retrouve sa valeur initiale ; dans un organe en régime permanent, le transport de matière fait intervenir l’enthalpie.
- **Échange thermique :** dans le collecteur, suivre la décroissance de $T_e-T$ sur la longueur *développée*. Pour le bassin, déterminer d’abord la puissance de chaque configuration, puis la multiplier par sa propre durée.
- **Électronique :** en réaction positive, tester chacune des saturations. Pour régler un cycle d’hystérésis, sa demi-largeur donne le rapport des résistances et son centre donne la loi de consigne.
- **Mécanique :** la conservation de l’énergie donne la vitesse finale sans connaître le détail du trajet. Pour en déduire un temps, il faut en plus connaître la longueur et la loi d’évolution de la vitesse.
- **Chimie :** sur une frontière, traduire la convention de concentration *avant* d’appliquer Nernst. Pour une électrolyse, la chaîne fiable est masse produite, quantité de matière, quantité d’électrons, charge, puis courant.

# Centrale-Supélec MP — Physique-chimie 1 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L’épreuve de 4 h, calculatrice autorisée, pose une question à trois échelles : **combien d’énergie le combustible peut-il libérer, comment la chaleur quitte-t-elle le crayon, et quelle part en retrouve-t-on sous forme de travail ?**

- **Partie I, Q1 à Q12.** La loi de décroissance s’applique séparément à deux populations. La cristallographie permet ensuite de passer d’une maille à une masse de combustible. Les difficultés sont surtout les changements de dénominateur : proportion dans l’uranium, masse de dioxyde, énergie électrique après conversion.
- **Partie II, Q13 à Q24.** Le raisonnement essentiel est un bilan de puissance sur un cylindre *intérieur* au combustible. Il donne le flux indépendamment de la conductivité. On peut alors changer de loi de conduction ou de condition au bord sans refaire le bilan.
- **Partie III, Q25 à Q36.** Il faut suivre deux grandeurs sur le schéma : le débit et l’enthalpie massique. Un calcul par kilogramme entrant dans le générateur de vapeur évite de confondre les puissances d’un circuit et celles du réacteur entier.

Une répartition possible est de consacrer 60 min à la première partie, 75 min à la deuxième, 90 min à la dernière et 15 min aux vérifications. Q1–Q5, Q8–Q9, Q16–Q17 et Q30–Q31 se traitent sans longue application numérique. Pour les questions ouvertes, annoncer l’hypothèse qui rend l’estimation possible est aussi important que donner un nombre.

**Périmètre des valeurs numériques.** Le document réponse n’est pas joint au texte disponible. Les valeurs thermodynamiques de contrôle ci-dessous sont des propriétés usuelles de l’eau, non des lectures attribuées au diagramme absent. Pour l’état F, on suit en premier le texte ($281\,^\circ\mathrm C$) et on indique l’effet du choix de la figure 7 ($250\,^\circ\mathrm C$).

## Partie I — L’uranium, source d’énergie

On suit d’abord des **nombres de noyaux**, puis des masses et des puissances. Le passage des uns aux autres se fait à l’aide de la masse molaire et de l’énergie par événement.

**I.A — L’uranium naturel**

**I.A.1) Évolution de la population d’uranium au cours du temps**

### Q1
> [!INDICATION]
> Former la probabilité de disparition d’un noyau pendant un intervalle très court. Quelle est la dimension du produit ainsi formé ?

#### Solution

La grandeur $\lambda$ est une probabilité **par unité de temps** : c’est $\lambda\,\mathrm dt$, et non $\lambda$, qui est sans dimension. Ainsi **$[\lambda]=\mathrm T^{-1}$**, avec $\lambda$ en $\mathrm{s^{-1}}$ dans le SI. On pourrait tout aussi bien travailler en années, à condition de conserver la même unité de temps dans la suite.

### Q2
> [!INDICATION]
> Faire un bilan « présents à la fin = présents au début − disparus ». À quelle population faut-il appliquer la probabilité élémentaire ?

#### Solution

On considère un intervalle suffisamment court pour écrire la probabilité de disparition d’un noyau sous la forme $\lambda\,\mathrm dt+o(\mathrm dt)$. Aux $N(t)$ noyaux du début de l’intervalle correspondent donc, en moyenne, $\lambda N(t)\,\mathrm dt$ disparitions au premier ordre. Aucun noyau de cette population n’est créé dans le modèle étudié :

$$N(t+\mathrm dt)-N(t)=-\lambda N(t)\,\mathrm dt+o(\mathrm dt).$$

On divise par $\mathrm dt$ et on passe à la limite :

$$\boxed{\frac{\mathrm dN}{\mathrm dt}=-\lambda N(t).}$$

Cette équation concerne rigoureusement l’effectif moyen. Pour un échantillon macroscopique, les fluctuations relatives de l’effectif sont négligeables.

### Q3
> [!INDICATION]
> Résoudre l’équation de Q2 puis traduire la définition de la demi-vie par un rapport d’effectifs.

#### Solution

L’intégration de l’équation du premier ordre donne $N(t)=N(0)\exp(-\lambda t)$. À l’instant $T_{1/2}$, le rapport à l’effectif initial vaut $1/2$. Par passage au logarithme,

$$\boxed{T_{1/2}=\frac{\ln 2}{\lambda}.}$$

Le temps caractéristique $1/\lambda$ n’est donc pas la demi-vie : au bout de $1/\lambda$, c’est une fraction $e^{-1}$ qui subsiste.

### Q4
> [!INDICATION]
> Convertir d’abord les deux périodes dans l’unité utilisée pour le thorium. Pour commenter, comparer les constantes à nombre de noyaux fixé.

#### Solution

Avec $365{,}25$ jours par année, les périodes valent environ $1{,}41\times10^{17}\ \mathrm s$ pour le 238 et $2{,}22\times10^{16}\ \mathrm s$ pour le 235. La relation de Q3 donne :

| Noyau | Constante radioactive ($\mathrm{s^{-1}}$) | Rapport à celle du thorium cité |
|---|---:|---:|
| Uranium 238 | $4{,}92\times10^{-18}$ | 3,1 |
| Uranium 235 | $3{,}12\times10^{-17}$ | 19,5 |

**Le 235 disparaît plus vite que le 238, et tous deux plus vite que le thorium considéré.** Une constante de l’ordre de $10^{-17}\ \mathrm{s^{-1}}$ ne signifie pas qu’un échantillon est inactif : le nombre de noyaux d’un échantillon macroscopique peut être très grand.

### Q5
> [!INDICATION]
> Les deux populations décroissent. Étudier leur quotient pour savoir laquelle perd du terrain relativement à l’autre.

#### Solution

En divisant les deux lois exponentielles, on obtient

$$\frac{N_{235}(t)}{N_{238}(t)}=\frac{N_{235}(0)}{N_{238}(0)}e^{-(\lambda_{235}-\lambda_{238})t}.$$

L’exponentielle décroît car la différence des constantes est positive. La fraction $f$ de 235 parmi tous les noyaux d’uranium vaut $r/(1+r)$, où $r=N_{235}/N_{238}$. C’est une fonction croissante de $r$ : **$f$ décroît elle aussi**.

> [!PIEGE]
> La fraction $f$ ne suit pas, à elle seule, la loi exponentielle de l’uranium 235 : son dénominateur évolue également.

### Q6
> [!INDICATION]
> Prendre aujourd’hui comme origine et remonter le temps. Convertir les pourcentages en rapports 235/238 avant d’utiliser Q5.

> [!INDICATION]
> La date où le seuil a été franchi et la durée pendant laquelle il a été dépassé sont deux réponses différentes.

#### Solution

Aujourd’hui, le rapport 235/238 est $r_0=0{,}0072/0{,}9928$. Au seuil, il vaut $r_*=0{,}03/0{,}97$. Si l’on remonte de $\tau$ années, on augmente le rapport d’un facteur $\exp[(\lambda_{235}-\lambda_{238})\tau]$. On obtient donc

$$\tau_*=\frac{\ln(r_*/r_0)}{\lambda_{235}-\lambda_{238}}.$$

Le facteur de population vaut environ 4,26 ; la différence des constantes vaut environ $0{,}830$ par milliard d’années. Le seuil a donc été franchi **il y a environ 1,75 milliard d’années**, dans le sens des proportions décroissantes.

Entre la formation de la Terre et ce franchissement, l’uranium naturel contenait au moins 3 % de 235. La durée vaut $t_{\rm Terre}-\tau_*$, soit **environ 2,8 milliards d’années** en prenant pour âge terrestre la valeur usuelle de $4{,}54$ milliards d’années. L’argument ne dit rien de la concentration totale d’uranium dans un gisement donné : satisfaire le critère isotopique ne suffit pas à garantir qu’un réacteur naturel y a fonctionné.

**I.A.2) Radioactivité naturelle au XXIe siècle**

### Q7
> [!INDICATION]
> Passer de la masse totale au nombre de noyaux de chaque isotope, puis au nombre de désintégrations par seconde.

> [!INDICATION]
> Vérifier si la valeur en watts par tonne et un calcul avec deux constantes radioactives portent sur les mêmes émetteurs.

#### Solution

Pour $m=24\ \mathrm{kg}$, on a un peu plus de 100 moles de noyaux d’uranium. Pour chaque isotope,

$$A_i=\lambda_i f_i\frac{mN_A}{\overline M_{\mathrm U}}.$$

Avec la masse molaire moyenne voisine de $238\ \mathrm{g\,mol^{-1}}$, cette expression donne $A_{238}\simeq2{,}96\times10^8\ \mathrm{s^{-1}}$ et $A_{235}\simeq1{,}36\times10^7\ \mathrm{s^{-1}}$. La puissance directe est la somme des produits $A_i E_{\alpha,i}$. Les énergies alpha individuelles ne figurent pas dans l’extrait ; leur échelle physique usuelle pour l’uranium est de 4 à 5 MeV. Cela représente environ $7\times10^{-13}\ \mathrm J$ par désintégration, d’où **une puissance directe d’environ $2\times10^{-4}\ \mathrm W$**.

Autre évaluation, cette fois avec le coefficient du document :

$$P_{\rm doc}=0{,}082\ \mathrm{W\,t^{-1}}\times0{,}024\ \mathrm t\simeq1{,}97\ \mathrm{mW}.$$

L’écart, environ un facteur dix, a une raison physique : le document cumule les dégagements de chaleur **de l’uranium et de ses descendants**. Les dimensions de la parcelle ne sont pas à réutiliser : elles ont déjà servi à spécifier la masse d’uranium considérée.

> [!METHODE]
> Activité en $\mathrm{s^{-1}}$ multipliée par énergie en joules : on obtient une puissance en watts. Multiplier un nombre total de noyaux par la même énergie donnerait au contraire une réserve d’énergie.

**I.B — Le combustible nucléaire**

**I.B.1) Cristal de dioxyde d’uranium**

### Q8
> [!INDICATION]
> Partir du réseau cubique à faces centrées, puis découper sa maille en huit petits cubes. Examiner l’environnement du centre de l’un d’eux.

#### Solution

On inscrit $\mathrm{U}^{4+}$ aux huit sommets et aux six centres des faces. On inscrit $\mathrm{O}^{2-}$ à l’intérieur de la maille, aux huit points dont chaque coordonnée réduite est choisie parmi $1/4$ et $3/4$.

Par exemple, l’oxygène en $(1/4,1/4,1/4)$ a pour proches voisins l’uranium à l’origine et les trois uranium au centre des faces adjacentes à cette origine. Ces quatre ions dessinent un tétraèdre. Les oxygènes remplissent donc **les huit sites tétraédriques**, et non le site central de la grande maille.

### Q9
> [!INDICATION]
> Un ion dessiné sur la frontière de la maille n’appartient généralement pas en entier à cette maille.

#### Solution

Un sommet est partagé par huit mailles et un centre de face par deux. La population effective du réseau uranium est donc de $8\times(1/8)+6\times(1/2)=4$ ions. Les huit oxygènes de Q8 sont strictement intérieurs ; chacun compte pour un.

La proportion est **4 uranium pour 8 oxygènes**, soit quatre unités de formule $\mathrm{UO_2}$. Le contrôle des charges donne $4\times(+4)+8\times(-2)=0$ en unités de charge élémentaire.

### Q10
> [!INDICATION]
> Deux informations peuvent fixer une échelle de longueur : la masse volumique par la masse d’une maille, ou la distance entre plus proches voisins par les rayons ioniques.

> [!INDICATION]
> Le premier voisin du sommet n’est pas un autre uranium situé sur la diagonale de face.

#### Solution

La masse d’une maille est $4M_{\mathrm{UO_2}}/N_A$ ; son volume est $a^3$. Si la masse volumique du cristal est fournie, on utilise directement

$$a^3=\frac{4M_{\mathrm{UO_2}}}{N_A\rho_f}.$$

Une seconde voie est utilisable ici : le déplacement du sommet vers l’oxygène du petit cube a trois composantes égales à $a/4$. Sa norme est $a\sqrt3/4$. En assimilant cette distance de premier voisinage à la somme des rayons, on trouve

$$\boxed{a\simeq\frac{4(97+140)}{\sqrt3}\ \mathrm{pm}\simeq5{,}47\times10^{-10}\ \mathrm m.}$$

La maille, d’arête voisine de $0{,}55\ \mathrm{nm}$, a bien une dimension atomique. La distance U–O vaut $237\ \mathrm{pm}$ dans cette estimation. Les oxygènes voisins sont espacés de $274\ \mathrm{pm}$ environ, à comparer à un diamètre ionique de $280\ \mathrm{pm}$. L’accord est à quelques pour cent : il ne faut pas exiger que tous les ions soient des boules dures exactement tangentes. En réinjectant $a$ dans le bilan de masse, on obtient l’échelle de masse volumique utile pour la suite : **environ $1{,}09\times10^4\ \mathrm{kg\,m^{-3}}$**.

**I.B.2) Combustible utilisé dans les centrales**

### Q11
> [!INDICATION]
> Compter d’abord les unités de formule dans une pastille. Combien contiennent un noyau 235 ? La question demande-t-elle un débit d’énergie ?

#### Solution

Une mole de dioxyde contient une mole d’uranium, mais elle pèse environ $270\ \mathrm g$ et non $235\ \mathrm g$. Dans $7{,}5\ \mathrm g$ d’oxyde, le nombre de noyaux 235 est donc

$$N_{235}=\frac{7{,}5}{270}\times0{,}05\times N_A\simeq8{,}4\times10^{20}.$$

On traite les pourcentages comme des fractions de noyaux ; la distinction avec une fraction massique *dans l’uranium* est négligeable pour cet ordre de grandeur. En revanche, confondre masse d’uranium et masse d’oxyde serait une erreur de méthode.

Si chaque noyau subit une désintégration alpha, il faut multiplier cet effectif par l’énergie d’un événement, de quelques MeV comme en Q7 :

$$\boxed{E_0\sim6\times10^8\ \mathrm J,\quad\text{soit un ordre de grandeur de }10^9\ \mathrm J.}$$

Ce résultat cumulé ne fait pas intervenir la demi-vie. Celle-ci détermine la durée sur laquelle l’énergie est délivrée, non le nombre final de premières désintégrations.

### Q12
> [!INDICATION]
> Remonter de la demande électrique à l’énergie thermique à produire. Traiter séparément le pouvoir calorifique du charbon et l’énergie par fission.

> [!INDICATION]
> Pour le REP, compter les fissions par kilogramme de **dioxyde enrichi**, et soustraire l’énergie emportée par les neutrinos.

#### Solution

Un kilowattheure vaut $3{,}6\times10^6\ \mathrm J$. Le foyer demande donc $7{,}2\times10^{10}\ \mathrm J$ électriques. Si $\eta$ est le rendement de conversion, la source doit délivrer $E_{\rm el}/\eta$ en chaleur.

Pour un charbon de pouvoir calorifique $q_{\rm ch}$,

$$m_{\rm ch}=\frac{E_{\rm el}}{\eta_{\rm ch}q_{\rm ch}}.$$

L’extrait ne fixe ni la qualité du charbon ni le rendement de sa centrale. Un pouvoir calorifique usuel de 20 à $30\ \mathrm{MJ\,kg^{-1}}$ et un rendement d’ordre $1/3$ donnent **7 à 11 tonnes**, soit un ordre de grandeur d’une dizaine de tonnes.

Pour le nucléaire, les $193{,}2\ \mathrm{MeV}$ récupérables par fission représentent $3{,}10\times10^{-11}\ \mathrm J$. Un kilogramme d’oxyde contient $f N_A/M_{\mathrm{UO_2}}$ noyaux fissiles, avec $f=0{,}05$ et la masse molaire en $\mathrm{kg\,mol^{-1}}$. L’énergie thermique idéale correspondante est

$$q_{\rm ox}=\frac{fN_AE_f}{M_{\mathrm{UO_2}}}\simeq3{,}5\times10^{12}\ \mathrm{J\,kg^{-1}}.$$

La demande du foyer requiert donc environ $0{,}021/\eta_{\rm REP}$ kilogramme d’oxyde. Avec un rendement de l’ordre du tiers, cela fait **environ 60 g d’oxyde**, ou huit pastilles à l’ordre de grandeur près. La quantité de 235 effectivement fissionnée n’est que de quelques grammes.

> [!PIEGE]
> Les quelque 200 MeV sont une énergie **thermique par fission**, non une énergie électrique. D’autre part, la comparaison ne suppose pas que tout l’uranium 238 de la pastille fournisse la même énergie : dans ce bilan, seul le 235 est compté comme fissionné.

## Partie II — Le cœur du réacteur

On distinguera le rayon du **combustible**, qui détermine le volume producteur, et le rayon extérieur de la **gaine**, qui détermine la surface d’échange. Ils se confondent dans le premier modèle, pas nécessairement dans le second.

**II.A — Quelques analyses préliminaires**

### Q13
> [!INDICATION]
> Séparer une question de fabrication mécanique et une question d’évacuation thermique. Pour la seconde, raisonner à volume de combustible fixé.

#### Solution

Le dioxyde est une céramique. Compacter et cuire une petite pièce puis empiler les pièces est plus facile que réaliser un cylindre mince et intact de plusieurs mètres. Une longue pièce monolithique serait fragile à la manipulation et supporterait mal des déformations thermiques inégales. Les pastilles courtes peuvent s’accommoder de petits déplacements relatifs dans la gaine.

Pour l’échange thermique, un cylindre de longueur $L$ possède une surface latérale $2\pi RL$ pour un volume $\pi R^2L$. Le rapport vaut $2/R$. À quantité de combustible égale, **diminuer le rayon et multiplier les crayons offre davantage de paroi à l’eau** ; la distance de conduction depuis le centre est aussi réduite. Ces deux effets abaissent la température nécessaire pour évacuer une puissance donnée.

### Q14
> [!INDICATION]
> Compter les places libres, puis penser aux éléments du cœur qui doivent pouvoir pénétrer dans un assemblage sans être du combustible.

#### Solution

La grille offre 289 emplacements. Après mise en place des 265 crayons combustibles, **24 positions** restent disponibles. Elles servent notamment aux tubes guides dans lesquels peuvent pénétrer les barres de commande : en absorbant des neutrons, celles-ci permettent le réglage ou l’arrêt de la réaction. L’instrumentation du cœur est un autre usage possible de passages réservés. Le seul nombre 24 ne permet pas de reconstituer un plan détaillé d’instrumentation.

### Q15
> [!INDICATION]
> Pour compter la surface mouillée, calculer le nombre de crayons, pas seulement le nombre d’assemblages.

> [!INDICATION]
> Si le diamètre et la longueur ne sont pas lisibles, chercher quel produit de ces deux dimensions imposerait la surface annoncée. On peut en contrôler la plausibilité avec la masse des pastilles.

#### Solution

Le nombre de crayons est $N_c=241\times265=63\,865$. Les longs cylindres échangent principalement par leur surface latérale. Ainsi,

$$S\simeq N_c\pi D_e L.$$

La surface annoncée exige environ $0{,}125\ \mathrm{m^2}$ par crayon, soit un produit **$D_eL\simeq0{,}040\ \mathrm{m^2}$**. Une longueur de quelques mètres pour un diamètre de l’ordre du centimètre satisfait cette condition.

Peut-on retrouver indépendamment l’échelle centimétrique ? Avec la densité estimée en Q10, le volume d’une pastille est voisin de $0{,}69\ \mathrm{cm^3}$. En prenant une pastille cylindrique de hauteur comparable à son diamètre, hypothèse d’ordre de grandeur et non cote de la figure 1, on déduit un diamètre voisin de $1\ \mathrm{cm}$. Par ailleurs, un crayon contient en moyenne environ 300 pastilles d’après la masse d’un assemblage. La longueur attendue est donc bien métrique.

Enfin, le volume de tout le combustible avoisine $13\ \mathrm{m^3}$. La surface latérale de cylindres de diamètre $d$ occupant ce volume est $4V_f/d$, soit déjà plusieurs milliers de mètres carrés pour le combustible seul. **L’ordre de grandeur de $8\,000\ \mathrm{m^2}$ pour les gaines est cohérent.** On ne peut pas prétendre vérifier le dernier chiffre sans la longueur mouillée et le diamètre extérieur réels.

**II.B — Approche théorique**

**II.B.1) Modélisation**

### Q16
> [!INDICATION]
> Les invariances à invoquer sont celles du problème entier : géométrie, production de chaleur **et** conditions aux limites.

#### Solution

On se place loin des deux extrémités du crayon et on néglige, dans une première approximation, l’échauffement axial de l’eau. Ni une rotation autour de l’axe, ni une translation le long de celui-ci ne changent alors le problème. La température ne dépend pas de $\theta$ ni de $z$ ; la stationnarité supprime la dépendance en temps.

Dans un matériau isotrope, la loi de Fourier s’écrit donc

$$\boxed{\vec j(r)=-kT'(r)\,\vec e_r.}$$

L’énergie étant produite à l’intérieur et extraite par la paroi, le flux est sortant. Sur l’axe, la symétrie impose un courant nul. Un cylindre fini refroidi différemment à ses deux bouts n’aurait pas exactement cette propriété de dépendance radiale seule.

### Q17
> [!INDICATION]
> Examiner d’abord le sens du transfert de chaleur. Pour départager les profils restants, imaginer une coupe complète qui passe par l’axe, d’un bord à l’autre.

#### Solution

Une température qui croît du centre vers le bord ferait diffuser la chaleur vers le centre : on rejette les profils 1 et 3. Restent un profil linéaire décroissant et un profil quadratique décroissant. Prolongé par symétrie sur le diamètre entier, le premier présente une pointe au centre. Il y aurait un gradient non nul jusque sur l’axe, sans direction physique unique pour le flux.

Le profil avec un maximum lisse et une tangente horizontale au centre est **le profil 4** :

$$T(r)=T(R)+K(R^2-r^2).$$

Aucune résolution de l’équation de la chaleur n’était nécessaire pour cette sélection.

### Q18
> [!INDICATION]
> Isoler un cylindre coaxial de rayon variable $r$. Quelle puissance traverse sa surface latérale en régime stationnaire ?

> [!INDICATION]
> Évaluer ensuite ce même flux avec le profil de température et la loi de Fourier.

#### Solution

À l’intérieur du cylindre de longueur $\ell$, les sources produisent $p_v\pi r^2\ell$. L’énergie interne n’y varie pas. Le flux est entièrement radial, donc la seule surface traversée est la face latérale d’aire $2\pi r\ell$. On en déduit

$$j_r(r)=\frac{p_vr}{2}.$$

D’autre part, le profil retenu donne $T'(r)=-2Kr$. La loi de Fourier impose $j_r(r)=2kKr$. L’identification pour tout $r>0$ fournit

$$\boxed{K=\frac{p_v}{4k}.}$$

Ici $p_v=P_{\rm th}/V_f$. Une puissance par volume divisée par une conductivité donne bien des $\mathrm{K\,m^{-2}}$, unité nécessaire pour que $Kr^2$ soit un écart de température.

> [!METHODE]
> Déterminer le flux par conservation avant d’utiliser la loi constitutive. Si la loi de Fourier change avec la température, l’expression du flux obtenue par conservation reste disponible.

### Q19
> [!INDICATION]
> Chercher la puissance qui chauffe le combustible et le volume dans lequel elle est produite. Ni la puissance électrique ni le volume de toute la cuve ne conviennent directement.

#### Solution

Un assemblage contient $600\ \mathrm{kg}$ d’oxyde. La masse totale est donc de $144\,600\ \mathrm{kg}$. Avec la masse volumique cristalline estimée en Q10 et en négligeant la porosité, le volume vaut

$$V_f=\frac{241\times600}{\rho_f}\simeq13{,}2\ \mathrm{m^3}.$$

La puissance recherchée est la puissance thermique nominale déposée dans le combustible, assimilée à celle qui alimente le circuit primaire. Si l’on part des $1{,}6\ \mathrm{GW}$ **électriques**, il faut diviser cette puissance par le rendement électrique global. Cela conduit à

$$p_v\simeq\frac{P_{\rm el}}{\eta_{\rm el}V_f}\simeq\frac{1{,}2\times10^8}{\eta_{\rm el}}\ \mathrm{W\,m^{-3}}.$$

Avec l’échelle d’un tiers pour le rendement, on obtient **quelques $10^8\ \mathrm{W\,m^{-3}}$**, environ $3{,}6\times10^8\ \mathrm{W\,m^{-3}}$. Le résultat littéral permet de substituer la puissance thermique de la fiche nominale si on en dispose.

### Q20
> [!INDICATION]
> L’unité recherchée est le watt par mètre. Existe-t-il deux façons d’obtenir cette grandeur, l’une locale et l’autre à l’échelle du cœur ?

#### Solution

La puissance d’une tranche de crayon de longueur $\mathrm dz$ est $p_v\pi R^2\,\mathrm dz$ ; la puissance **par unité de longueur** vaut donc

$$\boxed{p_\ell=p_v\pi R^2.}$$

À l’échelle du cœur, sa moyenne s’obtient en divisant la puissance thermique par la longueur cumulée des crayons, $N_cL$. Q15 donne accès à cette longueur par la surface d’échange :

$$\overline p_\ell=\frac{\pi D_e P_{\rm th}}{S}.$$

Avec un diamètre de l’ordre du centimètre et un flux surfacique moyen d’environ $6\times10^5\ \mathrm{W\,m^{-2}}$, on trouve **de l’ordre de $2\times10^4\ \mathrm{W\,m^{-1}}$**. C’est une échelle de quelques centaines de watts par centimètre ; la fiche absente serait nécessaire pour une comparaison plus fine.

Deux sens du mot « maximale » sont pertinents. D’une part, la production réelle n’est pas uniforme : le flux de neutrons varie selon la position, donc le point le plus chargé dépasse la moyenne. D’autre part, on impose une limite locale admissible : accroître $p_\ell$ impose d’évacuer plus de chaleur par la même paroi et accroît la température à cœur. Les marges vis-à-vis de l’endommagement du combustible, de la gaine ou d’une dégradation de l’échange avec l’eau limitent l’exploitation.

### Q21
> [!INDICATION]
> Évaluer le profil de Q17 sur l’axe avant de remplacer $K$. Chercher à faire apparaître la puissance linéique : on peut alors se passer d’une valeur séparée du rayon.

#### Solution

Au centre, l’écart au bord est $KR^2$. Avec le bord supposé à la température de l’eau, Q18 et Q20 donnent

$$\boxed{T(0)-T_{\rm eau}=\frac{p_\ell}{4\pi k}.}$$

Le quotient a bien la dimension d’une température. Avec l’ordre de grandeur obtenu pour $p_\ell$, le numérateur après division par $4\pi$ est d’environ $1{,}5\times10^3\ \mathrm{W\,m^{-1}}$ : il reste à diviser ce nombre par la valeur de $k$ en $\mathrm{W\,m^{-1}\,K^{-1}}$ pour obtenir la surtempérature en kelvins.

Pour l’échelle d’une conductivité de quelques $\mathrm{W\,m^{-1}\,K^{-1}}$, on attend **plusieurs centaines de kelvins d’écart**. L’eau primaire doit elle-même fournir de la chaleur à un GV produisant de la vapeur à 70 bar. Avec une eau à quelques centaines de degrés Celsius, une température absolue centrale de l’ordre de **$10^3\ \mathrm K$** est donc plausible. Ce n’est pas un calcul nominal précis : la valeur de $k$ choisie comme constante et celle de $T_{\rm eau}$ dans la fiche ne sont pas fournies ici.

**II.B.2) Amélioration du modèle**

### Q22
> [!INDICATION]
> Distinguer trois températures : surface du combustible, face extérieure de la gaine, eau en masse.

#### Solution

La puissance produite n’est pas évacuée par un contact avec un thermostat idéal. Il faut traverser un éventuel jeu entre la pastille et la gaine, la gaine elle-même, puis la couche de fluide où s’établit le gradient thermique près de la paroi. **Un saut entre la température superficielle du combustible et celle de l’eau en masse est donc nécessaire** pour transmettre la chaleur.

Il n’y a pas contradiction avec une éventuelle continuité de température exactement à l’interface métal-eau : la température locale du fluide à la paroi n’est pas celle du fluide en masse indiquée dans une fiche de fonctionnement. Enfin, l’eau circule et s’échauffe ; une unique température d’eau pour tout le crayon est déjà une moyenne.

### Q23
> [!INDICATION]
> Remplacer la température imposée au bord par une loi donnant le flux échangé avec l’eau. Que connaît-on déjà, indépendamment de cette loi, sur le flux à évacuer ?

> [!INDICATION]
> Pour introduire une gaine, raisonner par mètre de crayon : la même puissance linéique traverse successivement chaque couche sans source.

#### Solution

Notons $T_b$ la température de l’eau en masse dans la section considérée. Dans le modèle minimal, la condition de Newton est $j_r(R)=h[T(R)-T_b]$. On sait par conservation que la surface de longueur unité doit évacuer $p_\ell$ ; sa surface vaut $2\pi R$ par unité de longueur. On obtient donc

$$T(R)-T_b=\frac{p_\ell}{2\pi R h}.$$

On ajoute l’écart centre-bord de Q21 :

$$\boxed{T(0)=T_b+\frac{p_\ell}{2\pi R h}+\frac{p_\ell}{4\pi k}.}$$

Ce modèle corrige déjà le sens de l’erreur : **assimiler directement la paroi à l’eau en masse conduisait à une sous-estimation**. On peut chiffrer l’effet de film sans inventer une épaisseur de gaine : le flux moyen de Q20 est de l’ordre de $6\times10^5\ \mathrm{W\,m^{-2}}$. Une hypothèse de convection forcée de l’eau avec $h$ d’ordre $10^4$ à $10^5\ \mathrm{W\,m^{-2}\,K^{-1}}$ conduit à une correction d’environ 6 à 60 K. Ce choix de $h$ illustre le modèle ; ce n’est pas une mesure sur ce réacteur.

Pour distinguer le combustible de rayon $R$, le jeu jusqu’au rayon $R_i$ et la gaine de rayon extérieur $R_o$, on intègre la loi de Fourier dans chaque couche **sans source**. Dans une telle couche, $2\pi rj_r=p_\ell$ ; l’intégration de $1/r$ donne un logarithme. Avec les conductivités $k_j$ du jeu et $k_g$ de la gaine,

$$T(0)-T_b=p_\ell\left[\frac{1}{4\pi k}+\frac{\ln(R_i/R)}{2\pi k_j}+\frac{\ln(R_o/R_i)}{2\pi k_g}+\frac{1}{2\pi R_o h}\right].$$

> [!METHODE]
> Chaque terme entre crochets est ici une résistance rapportée à une puissance **linéique**, en $\mathrm{K\,m\,W^{-1}}$. Dans le combustible, la production est répartie : sa contribution n’est pas la résistance logarithmique d’une gaine vide de sources.

### Q24
> [!INDICATION]
> Se demander laquelle des deux étapes de Q18 doit changer : le bilan de puissance ou le lien entre flux et gradient.

> [!INDICATION]
> Pour comparer deux températures centrales, préciser à quelle valeur constante on compare la conductivité variable.

#### Solution

À production inchangée, le flux en chaque rayon reste $p_vr/2$. En revanche, la pente locale est maintenant donnée par

$$-\frac{\mathrm dT}{\mathrm dr}=\frac{p_vr}{2k(T)}.$$

Ainsi, là où le matériau conduit moins bien, il faut une pente de température plus forte pour transmettre le même flux. La température ne suit plus nécessairement une parabole. En séparant les variables et en intégrant depuis le bord, on trouve

$$\int_{T(R)}^{T(r)}k(u)\,\mathrm du=\frac{p_v}{4}(R^2-r^2).$$

Cette écriture permet une comparaison sans connaître une formule analytique pour la courbe. Au centre, le membre de droite est fixé. Si la conductivité est en moyenne inférieure à la constante utilisée auparavant, il faut élargir l’intervalle d’intégration, donc **élever la température centrale**, à même température de surface. C’est en particulier la conclusion dans une plage où $k$ décroît vers les températures élevées, si l’on avait pris pour constante la valeur à la périphérie froide.

Si l’on avait au contraire choisi une conductivité constante plus faible que la moyenne réelle, le sens de la correction s’inverserait. L’extrait laisse voir les axes mais pas le tracé exploitable de la figure 6 ; il ne donne pas non plus la valeur constante de référence. Il ne faut pas extrapoler une décroissance à toute l’échelle du graphique ni attribuer à la courbe des coordonnées absentes.

## Partie III — Du réacteur aux turbines

Un même kilogramme ne traverse pas nécessairement les deux turbines : une partie du débit cède sa chaleur au surchauffeur, une autre sort du séparateur sous forme liquide. Une bonne organisation consiste à inscrire sur chaque branche le produit **débit × enthalpie massique**.

**III.A — Approche générale**

### Q25
> [!INDICATION]
> Suivre sur une courte durée le système fermé formé par le fluide du dispositif et les tranches de fluide qui entrent ou sortent. Isoler le travail des forces de pression.

#### Solution

Le débit massique étant le même aux deux extrémités, la masse entrée pendant $\mathrm dt$ et la masse sortie sont toutes deux $\mathrm dm=R\,\mathrm dt$. En régime permanent, la partie commune au système initial et final n’apporte pas de variation d’énergie. Restent les différences entre les énergies des tranches sortante et entrante.

À l’entrée, les forces de pression font un travail positif $p_ev_e\,\mathrm dm$ pour pousser la tranche. À la sortie, le travail sur le fluide suivi vaut $-p_sv_s\,\mathrm dm$. Le premier principe s’écrit, avec $c$ la vitesse,

$$R\,\Delta\!\left(u+\frac{c^2}{2}+gz\right)=P_u+P_{\rm th}+R(p_ev_e-p_sv_s).$$

On regroupe les termes de pression à gauche en introduisant $h=u+pv$. Dans l’approximation où les variations d’énergies cinétique et potentielle sont négligeables devant la variation d’enthalpie,

$$\boxed{R(h_s-h_e)=P_u+P_{\rm th}.}$$

> [!PIEGE]
> $P_u$ est le travail **reçu** par le fluide hors travail des forces de pression. Dans une turbine adiabatique fournissant du travail à l’arbre, $P_u$ est négatif ; la puissance produite par la turbine est $-P_u$.

**III.B — Analyse du cycle**

### Q26
> [!INDICATION]
> Placer en premier les deux extrémités de chaque palier de saturation. Sur un même palier, le titre donne une fraction de la largeur horizontale.

> [!INDICATION]
> Pour un état non saturé, suivre l’isobare jusqu’à la température indiquée, et non une courbe de titre.

#### Solution

Dans le diagramme $(T,s)$, l’ordonnée est la température et l’abscisse l’entropie massique. Sous la cloche, un palier à pression fixée est horizontal. La branche gauche correspond au liquide saturant et la droite à la vapeur saturante. Voici une construction des neuf points sans support graphique :

1. **À 70 bar**, tracer le palier vers $286\,^\circ\mathrm C$ : **I à gauche, A à droite**. Sur l’isobare liquide comprimé à la température bien plus basse de $76\,^\circ\mathrm C$, placer **D** à gauche de la cloche.
2. **À 11 bar**, tracer le palier vers $184\,^\circ\mathrm C$ : **C à gauche, E à droite**. Placer **B** à 90 % du parcours de C à E, donc assez près de E. Continuer l’isobare depuis E dans la vapeur surchauffée jusqu’à **F**, à $281\,^\circ\mathrm C$ selon le texte. La figure 7 placerait F sur cette même isobare, mais à $250\,^\circ\mathrm C$.
3. **À 0,05 bar**, le palier est vers $33\,^\circ\mathrm C$. Son extrémité gauche est **H**. Entre H et l’extrémité vapeur de ce palier, placer **G** à 88 % du parcours.

La règle de placement de B et G n’est pas une interpolation en pression : elle résulte de l’additivité de l’entropie, $s=(1-x)s_\ell+xs_v$, les deux phases étant à la même température et à la même pression.

**III.B.1) Enthalpies massiques**

### Q27
> [!INDICATION]
> Une isobare et une isotherme fixent F dans le domaine surchauffé. Identifier la famille de courbes qu’il faut lire une fois ce point placé.

#### Solution

Il faut repérer l’intersection de l’isobare 11 bar et de l’isotherme choisie pour F, puis lire, ou interpoler, les **isenthalpes** passant au voisinage de ce point. L’état n’est pas saturé : l’enthalpie de la vapeur saturante à 11 bar serait celle de E, pas celle de F.

La lecture elle-même n’est pas possible dans l’extrait, mais une évaluation par tables usuelles d’eau-vapeur donne :

| Température adoptée en F | Enthalpie de contrôle |
|---|---:|
| $281\,^\circ\mathrm C$, texte | $\simeq3\,010\ \mathrm{kJ\,kg^{-1}}$ |
| $250\,^\circ\mathrm C$, figure 7 | $\simeq2\,940\ \mathrm{kJ\,kg^{-1}}$ |

Le sens de la différence est vérifiable sans table : sur la même isobare, une surchauffe plus poussée nécessite un apport d’enthalpie plus important. On conserve les deux conventions séparément jusqu’au calcul des rendements.

### Q28
> [!INDICATION]
> Écrire l’enthalpie totale comme somme des enthalpies des masses liquide et vapeur, puis diviser par la masse totale.

#### Solution

Si $x=m_v/(m_v+m_\ell)$, la fraction liquide est $1-x$. Les deux phases ont leurs enthalpies de saturation **à la pression du mélange**. L’enthalpie massique est donc

$$h=(1-x)h_\ell+xh_v.$$

Voici les propriétés arrondies de l’eau utilisées pour les contrôles numériques :

| Pression | Température de saturation | $h_\ell$ ($\mathrm{kJ\,kg^{-1}}$) | $h_v$ ($\mathrm{kJ\,kg^{-1}}$) |
|---|---:|---:|---:|
| 70 bar | $286\,^\circ\mathrm C$ | 1 267 | 2 773 |
| 11 bar | $184\,^\circ\mathrm C$ | 781 | 2 781 |
| 0,05 bar | $32{,}9\,^\circ\mathrm C$ | 138 | 2 561 |

Pour B, on ajoute à $h_C$ une fraction 0,90 de la chaleur latente à 11 bar :

$$\boxed{h_B\simeq781+0{,}90(2781-781)=2\,581\ \mathrm{kJ\,kg^{-1}}.}$$

Pour G, on procède de même au palier de H :

$$\boxed{h_G\simeq138+0{,}88(2561-138)\simeq2\,270\ \mathrm{kJ\,kg^{-1}}.}$$

Dans les deux cas le résultat doit se trouver entre les deux valeurs de saturation et plus près de la valeur vapeur.

### Q29
> [!INDICATION]
> D est liquide mais n’est pas le liquide saturant à 70 bar. Chercher un état liquide de référence et estimer d’abord l’effet de la température.

#### Solution

Le liquide est peu compressible ; son enthalpie varie surtout avec la température dans les conditions présentes. Partons de H, liquide à environ $32{,}9\,^\circ\mathrm C$. Avec la capacité thermique massique usuelle $c_\ell\simeq4{,}18\ \mathrm{kJ\,kg^{-1}\,K^{-1}}$, on a

$$h_D\simeq h_H+c_\ell(76-32{,}9)\simeq318\ \mathrm{kJ\,kg^{-1}}.$$

Quelle est l’erreur possible sur l’échelle de pression ? Dans le modèle du liquide incompressible, un terme $v_\ell\Delta p$ s’ajoute. Avec environ $10^{-3}\ \mathrm{m^3\,kg^{-1}}$ et près de $7\times10^6\ \mathrm{Pa}$, il vaut de l’ordre de $7\ \mathrm{kJ\,kg^{-1}}$. Pour les bilans de cycle où interviennent des écarts de plusieurs milliers de $\mathrm{kJ\,kg^{-1}}$, on peut retenir **$h_D\simeq320\ \mathrm{kJ\,kg^{-1}}$**.

> [!PIEGE]
> Prendre $h_D=h_I$ sous prétexte que D et I sont à 70 bar reviendrait à ignorer plus de $200\,^\circ\mathrm C$ d’écart de température entre deux liquides.

**III.B.2) Calcul des différents débits**

### Q30
> [!INDICATION]
> Distinguer la bifurcation, qui divise une vapeur homogène, et le séparateur, qui sélectionne les phases d’un mélange.

#### Solution

Au sortir du GV, le débit est $R_0$. Les deux branches de vapeur saturante portent $R_1$ vers la HP et $R_3$ vers le surchauffeur. Il n’y a pas d’accumulation :

$$R_0=R_1+R_3.$$

Le débit qui pénètre dans le séparateur est $R_1$, et non $R_0$. Le séparateur ne vaporise ni ne liquéfie d’eau : il met dans deux conduites distinctes les phases déjà présentes en B. Par définition du titre en débit,

$$R_2=x_B R_1,$$

$$R_4=(1-x_B)R_1.$$

On vérifie ensuite que $R_2+R_3+R_4=R_0$ : c’est bien tout le débit initial qui revient au récupérateur.

### Q31
> [!INDICATION]
> Entourer d’une même frontière les deux voies du surchauffeur. Le transfert thermique interne apparaît-il dans le bilan global ?

#### Solution

Le surchauffeur ne reçoit pas de travail mécanique. Sa paroi extérieure étant calorifugée, son bilan global ne comporte pas non plus de puissance thermique extérieure. Le flux d’enthalpie du courant $R_2$ augmente entre E et F, tandis que celui du courant $R_3$ diminue entre A et I. Ainsi,

$$R_2(h_F-h_E)+R_3(h_I-h_A)=0.$$

On en déduit

$$\boxed{\frac{R_3}{R_2}=\frac{h_F-h_E}{h_A-h_I}.}$$

Le numérateur et le dénominateur sont positifs. Le second, chaleur latente de liquéfaction à 70 bar en valeur absolue, est beaucoup plus grand que la seule surchauffe du courant froid : il suffit donc d’un débit $R_3$ inférieur à $R_2$.

### Q32
> [!INDICATION]
> Commencer par résoudre pour un kilogramme sortant du GV : les fractions de débit ne nécessitent pas de connaître la puissance de la tranche.

> [!INDICATION]
> Pour mettre ensuite les débits à l’échelle, utiliser soit la chaleur fournie à un GV, soit, avec des hypothèses explicites, le travail des turbines d’un circuit.

#### Solution

Posons $\beta=(h_F-h_E)/(h_A-h_I)$. En remplaçant $R_3$ par $\beta R_2$ puis $R_2$ par $x_B R_1$ dans le bilan de bifurcation, on trouve

$$R_0=(1+\beta x_B)R_1.$$

Tout le système se ramène ainsi à une division. En notant $a_i=R_i/R_0$, on déduit $a_1$ de cette équation, $a_2$ et $a_4$ des titres et $a_3$ par différence :

| Convention | $\beta$ | $a_1$ (HP) | $a_2$ (BP) | $a_3$ (vapeur prélevée) | $a_4$ (liquide séparé) |
|---|---:|---:|---:|---:|---:|
| $281\,^\circ\mathrm C$ | 0,152 | 0,880 | 0,792 | 0,120 | 0,088 |
| $250\,^\circ\mathrm C$ | 0,106 | 0,913 | 0,822 | 0,087 | 0,091 |

La surchauffe la plus forte exige bien la plus grande fraction de vapeur prélevée.

Si la puissance d’un GV est connue, le bilan $P_{\rm GV}=R_0(h_A-h_D)$ fournit l’échelle absolue. La donnée de débit ou de puissance thermique du document réponse manque. On peut néanmoins exploiter l’information électrique du texte pour une **estimation**, en négligeant la puissance des auxiliaires, le travail de pompage et les pertes d’alternateur. Pour chaque kilogramme passé en A, seule la fraction $a_1$ travaille dans la HP et seule la fraction $a_2$ travaille dans la BP. En supposant les turbines adiabatiques,

$$w_t=a_1(h_A-h_B)+a_2(h_F-h_G).$$

Avec le texte, la HP contribue pour environ $169\ \mathrm{kJ\,kg^{-1}}$ et la BP pour environ $586\ \mathrm{kJ\,kg^{-1}}$, soit $755\ \mathrm{kJ\,kg^{-1}}$ en tout. Avec la figure, on trouve $726\ \mathrm{kJ\,kg^{-1}}$. Les quatre circuits identiques se partageant $1\,600\ \mathrm{MW}$, on emploie $400\ \mathrm{MW}$ par circuit et on divise par $w_t$.

| Débits estimés par circuit ($\mathrm{kg\,s^{-1}}$) | $R_0$ | $R_1$ | $R_2$ | $R_3$ | $R_4$ |
|---|---:|---:|---:|---:|---:|
| Texte | 530 | 466 | 420 | 64 | 47 |
| Figure 7 | 551 | 503 | 453 | 48 | 50 |

Les petits écarts dans les sommes sont des arrondis. Les **fractions** sont indépendantes de cette estimation de la puissance ; les **débits absolus** ne le sont pas.

**III.B.3) Au niveau des turbines**

### Q33
> [!INDICATION]
> Examiner séparément les mots « adiabatique » et « réversible ». Comment reconnaît-on une détente à la fois adiabatique et réversible sur le diagramme entropique ?

#### Solution

Le temps de séjour bref et la compacité limitent les échanges de chaleur avec l’extérieur par rapport à la puissance mécanique en jeu. On peut donc modéliser la turbine comme adiabatique. Le second principe, appliqué en régime permanent à une entrée et une sortie, se réduit alors à

$$R(s_s-s_e)=\dot S_{\rm créée}.$$

Une turbine adiabatique **réversible** aurait même entropie massique en entrée et en sortie : ses deux points seraient l’un au-dessus de l’autre dans le diagramme $(T,s)$. Ce n’est le cas d’aucune des deux turbines. Par exemple, en utilisant les entropies usuelles de saturation et la règle des titres, on passe d’environ $5{,}81$ en A à $6{,}11$ en B, en $\mathrm{kJ\,kg^{-1}\,K^{-1}}$. De même, $s_G\simeq7{,}44$ dépasse $s_F\simeq7{,}00$ (ou $6{,}88$ à $250\,^\circ\mathrm C$).

**Les deux détentes produisent de l’entropie.** L’écoulement rapide présente notamment frottement et dissipation turbulente ; la formation de gouttelettes et les écarts à l’équilibre dans l’écoulement diphasé peuvent également contribuer.

> [!PIEGE]
> « Très rapide » ne constitue pas, à lui seul, une preuve quantitative de l’irréversibilité. La vitesse motive une approximation sur les échanges de chaleur ; ce sont le bilan entropique et les mécanismes de dissipation qui renseignent sur la réversibilité.

**III.B.4) Au niveau du condenseur**

### Q34
> [!INDICATION]
> Identifier le débit de la branche qui arrive réellement en G. Égaler la chaleur qu’elle cède à celle que reçoit le circuit tertiaire.

> [!INDICATION]
> La limite porte sur un échauffement **maximal** : dans quel sens cela borne-t-il le débit ?

#### Solution

Seul le débit $R_2$ traverse la BP puis le condenseur. La chaleur à extraire par seconde vaut $R_2(h_G-h_H)$. L’eau du circuit tertiaire, supposée liquide, reçoit par seconde $R_{\rm ter}c_\ell\Delta T$. En négligeant les pertes extérieures,

$$R_{\rm ter}c_\ell\Delta T=R_2(h_G-h_H).$$

Un débit plus élevé donne un échauffement plus faible. La limite est donc

$$\boxed{R_{\rm ter,min}=\frac{R_2(h_G-h_H)}{c_\ell\Delta T_{\max}}.}$$

Chaque kilogramme venant de G cède environ $2\,132\ \mathrm{kJ}$, tandis qu’un kilogramme d’eau de refroidissement ne peut emporter qu’environ $4{,}18\times5=20{,}9\ \mathrm{kJ}$. Il faut donc **environ 102 kg de refroidissement par kilogramme traversant la BP**. Avec les estimations de Q32, cela conduit à environ $4{,}3\times10^4\ \mathrm{kg\,s^{-1}}$ par circuit pour le texte, ou $4{,}6\times10^4$ pour la figure. Pour de l’eau liquide, le premier nombre représente environ $43\ \mathrm{m^3\,s^{-1}}$ ; à quatre circuits en refroidissement direct, l’échelle dépasserait $150\ \mathrm{m^3\,s^{-1}}$.

Ce débit explique l’enjeu du choix de la source froide. Un rejet trop chaud perturbe le milieu aquatique, notamment la disponibilité en oxygène dissous. Il existe aussi une contrainte de fonctionnement : à l’endroit où l’eau secondaire se condense, l’eau tertiaire doit rester plus froide pour recevoir la chaleur.

**III.C — Rendement du cycle**

**III.C.1) Rendement effectif**

### Q35
> [!INDICATION]
> Entourer l’ensemble du circuit secondaire. Quels transferts traversent encore cette frontière ? La chaleur de surchauffe doit-elle figurer parmi les achats de chaleur du cycle ?

> [!INDICATION]
> Faire un contrôle par les puissances des turbines. Distinguer le travail brut à l’arbre du travail net après pompage.

#### Solution

La grandeur utile est la puissance mécanique nette produite ; la grandeur payée est la puissance thermique reçue du primaire au GV. Le surchauffeur est **interne** au circuit. On définit donc

$$\eta_{\rm net}=\frac{P_{\rm HP}+P_{\rm BP}-P_{\rm pompe}}{R_0(h_A-h_D)},$$

avec des puissances mécaniques positives en valeur absolue. En supposant le cycle stationnaire et sans autres échanges thermiques extérieurs qu’au GV et au condenseur, la puissance nette est aussi la chaleur reçue moins la chaleur rejetée. Ceci évite d’avoir à détailler la compression :

$$\eta_{\rm net}=1-a_2\frac{h_G-h_H}{h_A-h_D}.$$

La chaleur reçue est d’environ $2\,453\ \mathrm{kJ}$ par kilogramme entrant au GV. La chaleur rejetée, ramenée à **ce même kilogramme**, vaut environ $0{,}792\times2\,132\ \mathrm{kJ}$ avec la convention du texte. On obtient **$\eta_{\rm net}\simeq0{,}31$**. Le débit relatif $a_2$ étant plus grand avec la figure, on trouve **environ 0,29** dans cette convention.

En contrôle, le travail brut des turbines de Q32 conduit aux rapports $755/2453\simeq0{,}31$ et $726/2453\simeq0{,}30$. L’accord utile porte sur l’échelle, pas sur le dernier point de rendement. En particulier, on ne peut pas déduire une puissance de pompage fiable par soustraction de ces estimations : avec F à $281\,^\circ\mathrm C$, l’enthalpie moyenne des retours liquides est même légèrement supérieure à l’estimation de $h_D$. Une compression supposée strictement adiabatique et consommatrice de travail ne reproduit pas exactement tous ces états.

Le passage d’un circuit aux quatre multiplie le travail **et** la chaleur par quatre. Pour un rendement électrique, on utiliserait la puissance électrique totale divisée par $4R_0(h_A-h_D)$. Enfin, un moteur réversible entre les températures extrêmes du cycle aurait pour rendement maximal

$$\eta_{\rm Carnot}=1-\frac{306}{559}\simeq0{,}45.$$

**Un rendement réel de l’ordre du tiers** est inférieur à cette limite : l’apport de chaleur n’est pas tout entier réalisé à la température maximale et les transformations, en particulier les détentes, sont irréversibles.

**III.C.2) Intérêt du surchauffeur**

### Q36
> [!INDICATION]
> Redessiner mentalement le circuit : que deviennent le prélèvement de vapeur, l’entrée de BP et les trois arrivées de liquide au récupérateur ?

> [!INDICATION]
> La pression de sortie d’une turbine ne fixe pas à elle seule son enthalpie. Utiliser le fonctionnement connu de la BP pour proposer une règle de détente comparable dans le cycle modifié.

#### Solution

**Choix de modèle.** On supprime le prélèvement $R_3$, mais pas le séparateur. On conserve les pressions et l’état B en sortie HP. Par kilogramme passé au GV, un kilogramme travaille maintenant en HP ; $x_B=0{,}90$ kilogramme de vapeur sort ensuite du séparateur en E et entre directement en BP. Il faut réestimer **la sortie de BP et l’entrée du GV**.

**1. Nouvelle sortie de BP.** Comparons une turbine réelle à une turbine adiabatique réversible travaillant depuis la même entrée jusqu’à la même pression de sortie. Dans la turbine réversible, l’entropie reste égale à celle de l’entrée. À la pression finale de $0{,}05\ \mathrm{bar}$, les états de référence considérés sont diphasés. Sur ce palier, la relation $h_v-h_\ell=T_H(s_v-s_\ell)$ et la règle des titres donnent l’enthalpie de référence

$$h_*(s)=h_H+T_H(s-s_H).$$

On caractérise la BP par la fraction $\epsilon$ de la chute d’enthalpie réversible qui est effectivement convertie en travail :

$$\epsilon=\frac{h_F-h_G}{h_F-h_*(s_F)}.$$

Avec $T_H\simeq306\ \mathrm K$, $s_H\simeq0{,}476$ et $s_F\simeq7{,}00$ en $\mathrm{kJ\,kg^{-1}\,K^{-1}}$, on trouve $h_*(s_F)\simeq2\,134\ \mathrm{kJ\,kg^{-1}}$, d’où $\epsilon\simeq0{,}85$. On fait l’hypothèse que **cette fraction reste la même** quand la vapeur entre en E. Avec $s_E\simeq6{,}55\ \mathrm{kJ\,kg^{-1}\,K^{-1}}$, l’enthalpie de référence est alors d’environ $1\,997\ \mathrm{kJ\,kg^{-1}}$. L’état réel estimé vérifie

$$h_{G'}=h_E-\epsilon[h_E-h_*(s_E)]\simeq2\,120\ \mathrm{kJ\,kg^{-1}}.$$

Son titre est d’environ **0,82**, au lieu de 0,88 avec surchauffe : la fraction liquide en sortie augmente.

**2. Nouveau retour vers le GV.** Les arrivées sont maintenant le liquide de séparation en C, de fraction $1-x_B$, et le liquide du condenseur en H, de fraction $x_B$. Il n’y a plus de condensat chaud issu de I. L’enthalpie moyenne avant prise en compte du travail de pompage est donc

$$h_{\rm mélange}=(1-x_B)h_C+x_B h_H\simeq202\ \mathrm{kJ\,kg^{-1}}.$$

Pour refouler des liquides vers 70 bar, la dépense massique est de l’ordre de $v_\ell\Delta p$, soit environ $7\ \mathrm{kJ\,kg^{-1}}$. Avec un ensemble mélange-pompage calorifugé, on retient **$h_{D'}\simeq209\ \mathrm{kJ\,kg^{-1}}$**.

**3. Nouveau rendement.** La chaleur reçue au GV par kilogramme est $h_A-h_{D'}$ et la chaleur rejetée est $x_B(h_{G'}-h_H)$. Ainsi,

$$\boxed{\eta'=1-\frac{x_B(h_{G'}-h_H)}{h_A-h_{D'}}\simeq0{,}30.}$$

Si l’on calibre la même méthode avec F à $250\,^\circ\mathrm C$, on trouve $\epsilon\simeq0{,}80$, puis un titre d’environ 0,83 et un rendement d’environ 0,29. **Le rendement reste de l’ordre du tiers.** Le petit écart avec Q35 dépend du modèle de détente et de récupération ; un avantage plus net du surchauffeur est la limitation de l’humidité dans la turbine BP, donc de l’exposition des aubages aux gouttelettes.

> [!PIEGE]
> Substituer seulement $h_E$ à $h_F$ dans le travail de turbine, en gardant D et G inchangés, ne modélise pas toute la suppression du surchauffeur. Le débit HP change, l’état final de détente n’est plus donné, et un courant chaud disparaît du mélange de retour.

## Bilan

- **Pour comparer deux populations qui décroissent**, suivre leur quotient. Pour passer à une puissance, utiliser l’activité de chaque espèce et préciser quels descendants sont inclus.
- **Pour une source thermique répartie**, commencer par la conservation : elle fixe la puissance qui doit traverser chaque surface. Utiliser ensuite Fourier pour la température dans le solide et une loi d’échange pour le raccord au fluide.
- **Pour un cycle à plusieurs branches**, choisir un débit de référence et ramener toutes les chaleurs et tous les travaux au même kilogramme. Un échangeur interne redistribue l’énergie mais n’augmente pas la chaleur reçue de l’extérieur.
- **Pour modifier un modèle**, distinguer ce que l’on conserve de ce qu’il faut recalculer. Ici, conserver les pressions des turbines ne conserve ni le titre en sortie BP ni l’enthalpie du mélange réinjecté. C’est cette distinction qui donne un sens physique à la comparaison des rendements.

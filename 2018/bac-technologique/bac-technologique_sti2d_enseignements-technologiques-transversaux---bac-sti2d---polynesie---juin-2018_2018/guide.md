# Bac technologique STI2D — Enseignements technologiques transversaux - Bac STI2D - Polynésie - Juin 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commits/master/2018/bac-technologique/bac-technologique_sti2d_enseignements-technologiques-transversaux---bac-sti2d---polynesie---juin-2018_2018/guide.md) |

## Présentation du sujet

L’épreuve de quatre heures, coefficient 8, porte sur le Solar Impulse 2 et le hangar gonflable qui l’abrite à certaines étapes. La calculatrice est autorisée. Les deux parties sont indépendantes.

- **Partie 1, trois heures.** Un tableau de conformité introduit le bilan d’énergie sur 24 h, l’adaptation de la vitesse de l’hélice, le fonctionnement du panneau photovoltaïque et l’allègement du fuselage.
- **Partie 2, une heure.** Les dimensions du hangar permettent de calculer sa masse et l’effort dû au vent. Un triangle des forces donne l’effort dans les câbles, puis la contrainte de traction permet de vérifier leur dimensionnement.

Les calculs d’énergie des Q1.5 à Q1.7, le câblage du DR2 et les masses des Q2.1 et Q2.2 sont accessibles à partir de données explicites. Prévoir du temps pour lire les deux caractéristiques, reporter les scores sur le DR1 et faire la construction de statique à l’échelle sur le DR4.

## Partie 1 — Comment rendre un avion autonome en énergie sur une distance illimitée par bonnes conditions météorologiques ?

L’étude confronte les performances annoncées à des exigences chiffrées. Pour le bilan de vol, une puissance moyenne multipliée par sa durée donne une énergie. Le kilowattheure mesure l’énergie fournie par une puissance d’un kilowatt pendant une heure.

### Q1.1

> [!INDICATION]
> Reprendre les critères des lignes à compléter et chercher dans le DT1 les exigences correspondantes.

> [!INDICATION]
> Suivre les liens de précision vers les cases qui donnent un seuil de masse et les conditions d’autonomie.

#### Solution

| Ligne du DR1 | Exigence à reporter |
| --- | --- |
| 1, empreinte CO₂ en utilisation | **Aucune émission de CO₂ pendant le fonctionnement**, soit 0 kg de CO₂ par kilomètre. |
| 4, autonomie énergétique en vol | **Autonomie énergétique indéfinie** en bonnes conditions climatiques. |
| 5, limitation de la masse | **Masse totale inférieure à 2 500 kg.** |

L’autonomie énergétique caractérise ici la capacité à poursuivre le vol grâce aux ressources énergétiques disponibles en vol, sous la condition météorologique indiquée par le DT1.

### Q1.2

> [!INDICATION]
> Lire le DT2 par lignes de critères. Attribuer à chaque avion le score de chaque ligne avant de faire le total.

> [!INDICATION]
> Pour l’autonomie énergétique, examiner à quel moment les batteries peuvent être rechargées. Pour les émissions, relever les valeurs de l’indicateur CO₂ du DT2.

#### Solution

| Critère du DR1 | Diamond DA42 – VI | X-57 de la Nasa | Ehang 184 | Solar Impulse 2 |
| --- | ---: | ---: | ---: | ---: |
| Empreinte CO₂ nulle en utilisation | -1 | -1 | -1 | +1 |
| Distance de 9 000 km sans atterrissage | -1 | -1 | -1 | +1 |
| Absence de consommation d’énergie fossile en vol | -1 | +1 | +1 | +1 |
| Autonomie énergétique en vol | -1 | -1 | -1 | +1 |
| Masse totale inférieure à 2 500 kg | +1 | +1 | +1 | +1 |
| **Total** | **-3** | **-1** | **-1** | **+5** |

Les valeurs de 0,33, 0,12 et 0,05 kg de CO₂ par kilomètre attribuées respectivement au Diamond, au X-57 et à l’Ehang valent chacune −1. Les trois engins à propulsion électrique obtiennent +1 pour le critère de consommation de carburant fossile pendant le vol. Dans le DT2, la recharge seulement avant le vol borne l’autonomie du X-57 et de l’Ehang. Le Solar Impulse 2 peut recharger en vol à partir du Soleil, ce qui couvre l’exigence de distance en conditions favorables. Les quatre masses sont inférieures à 2 500 kg.

> [!METHODE]
> Évaluer chaque critère séparément. Une propulsion électrique peut remplir le critère de consommation de carburant en vol alors que l’empreinte CO₂ donnée dans le tableau demeure positive.

### Q1.3

> [!INDICATION]
> Chercher la colonne qui compte autant de +1 qu’il y a de critères.

#### Solution

Il y a cinq critères, donc un total de +5 exige cinq réponses favorables. **Seul le Solar Impulse 2 obtient +5**. Il satisfait l’ensemble du cahier des charges évalué par le DR1 sous les conditions météorologiques indiquées.

### Q1.4

> [!INDICATION]
> Relier les phases de montée et de descente du DT3 aux sources d’énergie disponibles à ces moments.

> [!INDICATION]
> Identifier la forme d’énergie qui augmente avec l’altitude et repérer le régime des moteurs pendant la descente.

#### Solution

De jour, les cellules photovoltaïques alimentent les moteurs. Une partie de l’énergie permet de faire monter l’avion de 5 000 m à 10 000 m et une autre permet de recharger ses batteries. L’énergie potentielle de pesanteur, mesurée par rapport à un même niveau de référence, augmente lors de la montée.

$$
E_{\mathrm p}=mgh
$$

Au début de la nuit, le Solar Impulse 2 plane jusqu’à 5 000 m. Sa perte d’altitude fournit une part de l’énergie mécanique nécessaire à cette phase. Les moteurs tournent au ralenti. **Le vol plané diminue donc la consommation électrique au début de la nuit**, avant que les batteries alimentent le vol en palier à 5 000 m.

### Q1.5

> [!INDICATION]
> Pour les cellules, passer de la puissance reçue par unité de surface à la puissance reçue sur toute la surface, puis appliquer le rendement.

> [!INDICATION]
> Pour les batteries, lire l’unité de la densité énergétique dans le DT3. Elle indique la grandeur à multiplier par la masse.

#### Solution

Le rendement s’applique à la puissance solaire captée. En prenant $p_{\mathrm{s}}$ en kilowatts par mètre carré et $S_{\mathrm{cel}}$ en mètres carrés, la puissance électrique moyenne est

$$
\overline P_{\mathrm{el}}=p_{\mathrm{s}}S_{\mathrm{cel}}\eta_{\mathrm{cel}}
$$

Pour 0,520 kW/m², 269,5 m² et un rendement de 22,7 %, on obtient environ 31,81 kW. Sur les 12 h de jour,

$$
E_{\mathrm{cel}}=\overline P_{\mathrm{el}}\Delta t_{\mathrm j}
$$

$$
\boxed{E_{\mathrm{cel}}\simeq 381{,}7\ \mathrm{kWh}}
$$

L’énergie stockable est proportionnelle à la masse de batteries.

$$
C_{\mathrm{bat}}=m_{\mathrm{bat}}e_{\mathrm{bat}}
$$

En utilisant les 633 kg et les 260 Wh/kg du DT3, le calcul donne 164 580 Wh.

$$
\boxed{C_{\mathrm{bat}}\simeq 164{,}6\ \mathrm{kWh}}
$$

> [!PIEGE]
> Avec des heures, garder les puissances en kilowatts pour obtenir des kilowattheures. Pour la batterie, les 260 Wh/kg sont déjà une énergie par unité de masse. Le produit par la masse suffit.

### Q1.6

> [!INDICATION]
> Calculer l’énergie à partir de la puissance moyenne de vol diurne du DT3 et de la durée du jour.

> [!INDICATION]
> Faire un bilan avec deux besoins simultanés, le vol et une recharge complète de la capacité calculée en Q1.5.

#### Solution

Le DT3 donne une puissance moyenne de 12,88 kW pendant 12 h.

$$
E_{\mathrm{c-j}}=\overline P_{\mathrm j}\Delta t_{\mathrm j}
$$

$$
\boxed{E_{\mathrm{c-j}}=154{,}56\ \mathrm{kWh}}
$$

Pour recharger complètement des batteries supposées initialement vides, il faut ajouter leur capacité au besoin du vol.

$$
E_{\mathrm{besoin,j}}=E_{\mathrm{c-j}}+C_{\mathrm{bat}}
$$

$$
E_{\mathrm{besoin,j}}\simeq 319{,}1\ \mathrm{kWh}
$$

La production d’environ 381,7 kWh laisse une marge d’environ **62,6 kWh** dans ce bilan. **Le vol de jour et la recharge complète sont couverts selon les données du DT3.**

> [!METHODE]
> Les durées de jour et de nuit peuvent être identiques et les puissances moyennes différentes. Associer chaque puissance à l’intervalle sur lequel elle est définie.

### Q1.7

> [!INDICATION]
> Utiliser la puissance moyenne de nuit sur tout l’intervalle correspondant. Comparer le résultat à l’énergie disponible dans des batteries chargées.

#### Solution

La puissance moyenne nocturne de 9,2 kW tient compte des phases de vol plané et de vol en palier. Elle s’applique sur 12 h.

$$
E_{\mathrm{c-n}}=\overline P_{\mathrm n}\Delta t_{\mathrm n}
$$

$$
\boxed{E_{\mathrm{c-n}}=110{,}4\ \mathrm{kWh}}
$$

Les batteries disposent d’environ 164,6 kWh au début de la nuit. La différence donne l’énergie encore stockée à la fin des 12 h.

$$
E_{\mathrm{restante}}=C_{\mathrm{bat}}-E_{\mathrm{c-n}}
$$

$$
E_{\mathrm{restante}}\simeq 54{,}2\ \mathrm{kWh}
$$

**La réserve des batteries suffit pour la nuit étudiée.**

### Q1.8

> [!INDICATION]
> Pour expliquer la répétition du cycle, suivre l’état des batteries au coucher puis au lever du Soleil et réutiliser les deux bilans précédents.

#### Solution

Au coucher du Soleil, les cellules ont fourni l’énergie consommée le jour et rechargé les batteries. Celles-ci peuvent alors alimenter les moteurs jusqu’au retour de la production solaire, avec une réserve positive. Le jour suivant, une production identique couvre à nouveau le vol diurne et la recharge. **Le Solar Impulse 2 peut donc enchaîner les cycles de 24 h en autonomie énergétique**, sous l’ensoleillement et pour les phases de vol retenus dans le DT3.

> [!METHODE]
> Vérifier la production sur l’ensemble du cycle et la capacité du stockage pendant la période sans apport solaire. Un bilan total favorable doit s’accompagner d’une réserve suffisante à l’échelle de cette période.

### Q1.9

> [!INDICATION]
> Repérer sur le DT5 l’abscisse et l’ordonnée du point le plus haut de la courbe.

> [!INDICATION]
> Isoler la fréquence de l’hélice dans la relation définissant $\gamma$, puis utiliser la vitesse et le diamètre du DT1.

#### Solution

Sur le DT5, l’ordonnée représente le rendement. Le sommet correspond à une abscisse proche de 0,050 et à un rendement d’environ 0,80.

$$
N_{\mathrm{h,opt}}=\frac{V_{\mathrm a}}{d\,\gamma_{\mathrm{opt}}}
$$

Le DT1 fixe $V_{\mathrm a}=70\ \mathrm{km\,h^{-1}}$ et $d=3{,}50\ \mathrm m$. On divise 70 par le produit de 3,50 et de 0,050.

$$
\boxed{N_{\mathrm{h,opt}}\simeq 400\ \mathrm{tr\,min^{-1}}}
$$

$$
\boxed{\eta_{\mathrm{h,max}}\simeq 80\ \%}
$$

> [!PIEGE]
> Le graphique est construit pour la valeur numérique de $\gamma$ avec les unités précisées dans l’énoncé. Garder la vitesse en km/h et le diamètre en mètres pour lire la fréquence en tr/min.

### Q1.10

> [!INDICATION]
> Identifier l’arbre rapide et l’arbre lent. Calculer le rapport d’entrée à sortie qu’il faudrait pour atteindre les deux régimes voulus.

> [!INDICATION]
> Chercher le rapport de catalogue le plus proche. Vérifier la vitesse de sortie obtenue et les vitesses maximales autorisées.

#### Solution

Le moteur entraîne l’arbre d’entrée et l’hélice tourne sur l’arbre de sortie. Les vitesses cibles sont 4 000 tr/min et environ 400 tr/min.

$$
r_{\mathrm{id}}=\frac{N_{\mathrm{m,opt}}}{N_{\mathrm{h,opt}}}
$$

$$
r_{\mathrm{id}}\simeq 10
$$

Le DT6 propose un rapport de 9:1 avec le **DHE008-9**. Voici les vitesses de sortie à 4 000 tr/min pour les trois rapports qui encadrent le choix.

| Rapport d’entrée à sortie | Vitesse de sortie |
| --- | ---: |
| 6:1 | 667 tr/min environ |
| **9:1** | **444 tr/min environ** |
| 15:1 | 267 tr/min environ |

Les rapports inférieurs à 6 donnent une vitesse de sortie encore plus élevée et les rapports supérieurs à 15 une vitesse encore plus faible. Le rapport 9:1 donne la vitesse la plus proche de 400 tr/min. Il accepte jusqu’à 5 000 tr/min à l’entrée et 555,5 tr/min à la sortie. **Le DHE008-9 est le meilleur choix du catalogue.** Pour obtenir 400 tr/min en sortie avec ce réducteur, il faudrait faire tourner le moteur à 3 600 tr/min.

### Q1.11

> [!INDICATION]
> Suivre l’énergie du contrôleur jusqu’à la traction. Comment la puissance de sortie d’un étage intervient-elle dans le rendement de l’étage suivant ?

> [!INDICATION]
> Utiliser le rendement du réducteur choisi au DT6 et le rendement de l’hélice trouvé à la Q1.9. Relever au DT1 la valeur à atteindre.

#### Solution

Chaque rendement est le rapport entre la puissance utile en sortie et la puissance reçue en entrée. La sortie d’un étage est l’entrée de l’étage qui le suit. En multipliant les rendements, les puissances intermédiaires se simplifient et il reste le rapport entre la puissance mécanique de traction et la puissance électrique d’entrée.

$$
\eta_{\mathrm{glob}}=\eta_{\mathrm{contrôleur}}\eta_{\mathrm{moteur}}\eta_{\mathrm{réducteur}}\eta_{\mathrm{hélice}}
$$

Avec 0,99 pour le contrôleur, 0,91 pour le moteur, 0,92 pour le réducteur et 0,80 pour l’hélice à son optimum,

$$
\boxed{\eta_{\mathrm{glob,opt}}\simeq 0{,}663}
$$

**Le rendement de référence est d’environ 66 % et dépasse la valeur de 65 % du DT1.**

### Q1.12

> [!INDICATION]
> Conclure d’après le calcul au point optimal. Pour le montage de catalogue, retrouver l’abscisse sur le DT5 à partir de la vitesse de l’hélice obtenue à la Q1.10.

#### Solution

**À l’optimum de l’hélice, la chaîne satisfait le critère de rendement du DT1**, avec environ 66 %. Le DHE008-9 fait tourner l’hélice à environ 444 tr/min pour un moteur à 4 000 tr/min. À la vitesse de vol retenue, cela correspond à une abscisse d’environ 0,045 sur le DT5. La lecture donne un rendement d’hélice proche de 0,78, soit environ 0,646 pour la chaîne.

On peut quantifier la précision requise en calculant le rendement minimal de l’hélice qui permettrait d’atteindre 0,65 à ce régime.

$$
\eta_{\mathrm{h,min}}=\frac{\eta_{\mathrm{exigée}}}{\eta_{\mathrm{contrôleur}}\eta_{\mathrm{moteur}}\eta_{\mathrm{réducteur}}}
$$

$$
\eta_{\mathrm{h,min}}\simeq 0{,}784
$$

**Le montage du catalogue reste légèrement sous le seuil selon cette lecture** : avec 0,78, la chaîne vaut environ 64,6 %, alors qu'il faudrait au moins 0,784 pour atteindre le seuil. La comparaison stricte à 65 % dépend de la lecture de la courbe au régime réellement obtenu.

### Q1.13

> [!INDICATION]
> Reconstituer l’assemblage du plus petit élément au plus grand dans le DR2. Déterminer le type de connexion à chaque étage.

> [!INDICATION]
> En série, les dipôles sont traversés par le même courant. En parallèle, les branches ont la même tension à leurs bornes.

#### Solution

Une cellule a une tension à vide de 0,6 V et un courant de court-circuit de 7,64 A. Les tensions à vide s’additionnent dans un module et dans un string, car les cellules puis les modules sont en série. Pour le panneau, les deux strings identiques sont en parallèle. Leur tension à vide est commune et leurs courants de court-circuit s’additionnent.

| Étage du DR2 | Tension à vide | Courant de court-circuit |
| --- | --- | --- |
| Module, 36 cellules | $V_{\mathrm{MOC}}=36V_{\mathrm{OC}}$ soit **21,6 V** | $I_{\mathrm{MCC}}=I_{\mathrm{CC}}$ soit **7,64 A** |
| String, 29 modules | $V_{\mathrm{SOC}}=29V_{\mathrm{MOC}}$ soit **626,4 V** | $I_{\mathrm{SCC}}=I_{\mathrm{MCC}}$ soit **7,64 A** |
| Panneau, deux strings | $V_{\mathrm{POC}}=V_{\mathrm{SOC}}$ soit **626,4 V** | $I_{\mathrm{PCC}}=2I_{\mathrm{SCC}}$ soit **15,28 A** |

> [!METHODE]
> Les données à vide et en court-circuit décrivent deux points extrêmes de la caractéristique. À vide, le courant est nul. En court-circuit, la tension est nulle. Pour calculer une puissance fournie, lire ensemble la tension et le courant au même point de la courbe.

### Q1.14

> [!INDICATION]
> En branchement direct, le panneau et le pack ont la même tension à leurs bornes. Utiliser la valeur de référence du pack dans l’énoncé.

> [!INDICATION]
> Sur le DR3, chercher l’ordonnée de la caractéristique à cette abscisse, puis calculer le produit des deux grandeurs.

#### Solution

Tracer sur le DR3 une verticale à **304,5 V**. À l’intersection avec la caractéristique, tracer une horizontale jusqu’à l’axe des ordonnées. On lit **environ 15 A**. Cette valeur est le courant de charge dans le modèle de branchement direct avec la tension du pack fixée à celle retenue par l’énoncé.

$$
P_{\mathrm{direct}}=U_{\mathrm{bat}}I_{\mathrm{direct}}
$$

$$
\boxed{P_{\mathrm{direct}}\simeq 4{,}57\ \mathrm{kW}}
$$

### Q1.15

> [!INDICATION]
> Comparer la puissance obtenue en branchement direct à la puissance maximale signalée sur le DR3.

#### Solution

Le panneau fournit environ 4,57 kW au point de fonctionnement fixé par le pack. Le DR3 indique qu’il peut fournir 6,96 kW pour un autre couple tension-courant. La proportion de puissance disponible exploitée en branchement direct vaut

$$
f=\frac{P_{\mathrm{direct}}}{P_{\mathrm{MPP}}}
$$

$$
f\simeq 0{,}66
$$

**Environ un tiers de la puissance électrique que pourrait délivrer le panneau reste inexploité.** La recharge doit se faire pendant les heures d’ensoleillement, en parallèle de l’alimentation des moteurs. Cet écart réduit la marge du bilan d’énergie diurne.

### Q1.16

> [!INDICATION]
> Le point de puissance maximale est marqué sur le DR3. Projeter ce point sur les axes et vérifier que le produit des lectures correspond à la puissance indiquée.

#### Solution

La projection sur l’axe des tensions donne **environ 500 V**. La projection sur l’axe des courants donne une valeur légèrement inférieure à 14 A. La puissance annoncée de 6 960 W permet de vérifier l’ordonnée.

$$
I_{\mathrm{MPP}}=\frac{P_{\mathrm{MPP}}}{V_{\mathrm{MPP}}}
$$

$$
\boxed{I_{\mathrm{MPP}}\simeq 13{,}9\ \mathrm A}
$$

**Le MPPT place donc le panneau autour de 500 V et 13,9 A** dans les conditions du DR3.

### Q1.17

> [!INDICATION]
> Identifier le rôle du MPPT côté panneau, puis le rôle de la conversion côté batterie.

#### Solution

Le MPPT règle le point de fonctionnement côté panneau pour maximiser le produit tension-courant. Le convertisseur adapte ensuite la tension côté pack. Pour la caractéristique du DR3, le panneau peut alors délivrer **6,96 kW**, contre environ **4,57 kW** quand il est relié directement au pack. **Le MPPT augmente la puissance prélevée au panneau et facilite le rechargement des batteries.** Il suit aussi le déplacement du point optimal quand les conditions d’éclairement changent.

> [!METHODE]
> Avec un convertisseur, lire une tension et un courant pour chaque côté du dispositif. La puissance en sortie est égale à la puissance d’entrée multipliée par le rendement du convertisseur.

### Q1.18

> [!INDICATION]
> Trouver dans le DT1 comment la flèche admissible dépend de la longueur. Prendre la longueur de la partie du fuselage derrière le cockpit.

#### Solution

Le déplacement maximal de l’empennage est limité à un deux-centième de la longueur de la partie étudiée. Avec $L_{\mathrm f}=13{,}3\ \mathrm m$,

$$
\delta_{\mathrm{lim}}=\frac{L_{\mathrm f}}{200}
$$

$$
\delta_{\mathrm{lim}}=0{,}0665\ \mathrm m
$$

**La limite vaut 66,5 mm, soit 0,067 m après arrondi au millimètre.**

### Q1.19

> [!INDICATION]
> Sur le DT8, lire dans quel sens les droites correspondent à un indice plus élevé. Examiner la position des matériaux portant une étiquette.

#### Solution

Pour un indice fixé, le module de Young est proportionnel à la masse volumique.

$$
E=I\rho
$$

Sur le diagramme du DT8, les droites d’indice constant sont parallèles. Une droite située plus haut correspond à un $E$ plus grand pour une même masse volumique. Parmi les matériaux identifiés, **les composites renforcés de fibres de carbone (CFRP)** se placent le plus haut suivant cet indice. Un tel composite est donc retenu pour combiner rigidité et faible masse.

### Q1.20

> [!INDICATION]
> Comparer d’abord les deux déplacements entre eux et à la limite de Q1.18. Départager ensuite les deux structures par leur masse.

#### Solution

| Simulation du DT7 | Déplacement maximal | Masse |
| --- | ---: | ---: |
| Fuselage tubulaire en carbone HR | 0,062 m | 246,3 kg |
| Fuselage en treillis en carbone HR | 0,062 m | 101,6 kg |

Les deux flèches valent 62 mm, sous la limite de 66,5 mm. Le gain de masse se calcule en retranchant les deux masses.

$$
\Delta m=m_{\mathrm{tube}}-m_{\mathrm{treillis}}
$$

$$
\boxed{\Delta m=144{,}7\ \mathrm{kg}}
$$

Cela représente environ 59 % de la masse de la structure tubulaire. Les deux simulations portent sur le même matériau. **Le treillis est la solution la plus légère à performance égale sur le critère de déplacement.**

### Q1.21

> [!INDICATION]
> Relier le gain de masse à l’objectif énergétique de l’avion. Préciser quelle performance mécanique est conservée dans la comparaison.

#### Solution

Les deux géométries donnent la même flèche au bout du fuselage dans la simulation du DT7. Le treillis atteint ce résultat en mobilisant moins de matière. **Le treillis allège donc l’avion tout en respectant l’exigence de déplacement de l’empennage** pour le chargement étudié. La réduction de masse diminue notamment l’énergie nécessaire pour monter en altitude.

## Partie 2 — Comment abriter le Solar Impulse 2 entre les étapes ?

La surface d’enveloppe intervient dans la masse du module et sa projection dans l’effort du vent. Pour l’étude à la limite du basculement, le DR4 ramène le problème à l’équilibre plan d’un module.

### Q2.1

> [!INDICATION]
> Dérouler mentalement la face extérieure courbe du demi-cylindre. Une dimension est la longueur de l’arc extérieur, l’autre celle du module.

> [!INDICATION]
> Appliquer la masse par mètre carré du DT9, puis ajouter ce que le module emporte pour se gonfler. Passer de la masse au poids.

#### Solution

Le diamètre extérieur de 22 000 mm donne un rayon de 11 m. Le demi-périmètre du cercle vaut $\pi R_{\mathrm{ext}}$. La longueur axiale du module est de 8,5 m.

$$
S_{\mathrm{ext}}=\pi R_{\mathrm{ext}}L
$$

$$
\boxed{S_{\mathrm{ext}}\simeq 293{,}7\ \mathrm{m^2}}
$$

L’enveloppe a une masse de 0,9 kg par mètre carré extérieur pour l’épaisseur donnée. On ajoute les 52 kg de soufflerie.

$$
m_{1/2}=\mu S_{\mathrm{ext}}+m_{\mathrm{soufflerie}}
$$

$$
\boxed{m_{1/2}\simeq 316{,}4\ \mathrm{kg}}
$$

Pour le poids, l’approximation $g\simeq 10\ \mathrm{N\,kg^{-1}}$ donne la valeur attendue dans l’énoncé.

$$
P_{1/2}=m_{1/2}g
$$

$$
\boxed{P_{1/2}\simeq 3{,}16\ \mathrm{kN}}
$$

> [!PIEGE]
> La masse surfacique donnée pour 2 m d’épaisseur tient déjà compte de l’enveloppe associée à chaque mètre carré extérieur. Elle s’applique directement à la surface développée.

### Q2.2

> [!INDICATION]
> Compter les modules de chaque type sur la vue éclatée. Utiliser les masses unitaires et comparer à la limite dans une unité commune.

#### Solution

La composition est de six demi-cylindres, deux quarts de sphère et un module central. Les masses des quarts de sphère, 394 kg chacun, et du module central, 655 kg, incluent leur soufflerie.

$$
m_{\mathrm{hangar}}=6m_{1/2}+2m_{1/4}+m_{\mathrm{central}}
$$

$$
m_{\mathrm{hangar}}\simeq 3\,341\ \mathrm{kg}
$$

La limite est de 3 500 kg. Le hangar présente donc une marge d’environ 159 kg. **La masse d’environ 3,34 t est conforme** dans le calcul demandé, qui néglige celle des câbles.

### Q2.3

> [!INDICATION]
> Convertir la vitesse en mètres par seconde avant de l’élever au carré. Observer la surface projetée repérée par la lettre S dans le DT10.

> [!INDICATION]
> Relever la hauteur et la largeur de la projection grâce au DT9. Lire la masse volumique de l’air à la température demandée.

#### Solution

Un kilomètre contient 1 000 m et une heure contient 3 600 s. La conversion des valeurs numériques donne

$$
V_{\mathrm{m/s}}=\frac{V_{\mathrm{km/h}}}{3{,}6}
$$

$$
\boxed{V\simeq 27{,}8\ \mathrm{m\,s^{-1}}}
$$

Le vent est orienté selon $x$ sur le DT10. Dans le plan vertical $(y,z)$, la projection est un rectangle de hauteur égale au rayon extérieur et de largeur égale à la longueur du demi-cylindre.

$$
S=R_{\mathrm{ext}}L
$$

$$
\boxed{S=93{,}5\ \mathrm{m^2}}
$$

Le graphique du DT10 donne environ 1,25 kg/m³ à 10 °C. Avec $C_x=1$, on applique

$$
F_{Vx}=\frac12\rho S C_x V^2
$$

$$
\boxed{F_{Vx}\simeq 45{,}1\ \mathrm{kN}}
$$

> [!METHODE]
> La force est proportionnelle au carré de la vitesse, à géométrie et masse volumique fixées. Conserver la valeur de vitesse issue de la conversion jusqu’à la fin du calcul.

### Q2.4

> [!INDICATION]
> Isoler le module à la limite du basculement. Utiliser les hypothèses pour dresser la liste des actions extérieures.

> [!INDICATION]
> Trouver le point commun aux deux droites d’action connues. Quel doit être le moment de la réaction en B autour de ce point ?

> [!INDICATION]
> Une fois la direction de la réaction établie, construire le triangle des forces à partir du vecteur donné. Les deux autres côtés sont parallèles aux directions trouvées.

#### Solution

L’énoncé regroupe le poids et le vent en une résultante $\vec R_G$ de 45,2 kN appliquée en G. Il reste la force $\vec F_C$ des câbles et la réaction $\vec F_B$ en B. La réaction en A est nulle. À l’équilibre,

$$
\vec R_G+\vec F_C+\vec F_B=\vec 0
$$

Prolonger les supports de $\vec R_G$ et de $\vec F_C$ sur le DR4 et nommer $J$ leur intersection. Leurs moments par rapport à $J$ sont nuls. Pour que la somme des moments soit nulle, la droite d’action de la réaction en B doit passer par $J$. On trace ainsi **$(BJ)$**.

Pour déterminer les intensités, construire un triangle indépendant du dessin du module à l’échelle **1 cm pour 10 kN**.

1. Tracer $\overrightarrow{MN}$ de longueur 4,52 cm, parallèle et de même sens que la résultante en G.
2. Par $N$, tracer la parallèle à la droite d’action des câbles. Par $M$, tracer la parallèle à $(BJ)$. Les droites se rencontrent en $K$.
3. Lire la force des câbles sur $\overrightarrow{NK}$ et la réaction d’appui sur $\overrightarrow{KM}$. Dans la vue du DR4, le premier vecteur est dirigé vers le bas et la gauche, vers l’ancrage, et le second vers le haut et la gauche.

| Case du DR4 | Longueur dans le triangle | Résultat |
| --- | ---: | --- |
| $F_B$ | 4,33 cm environ | **43,3 kN environ** |
| $F_C$ | 1,01 cm environ | **10,1 kN environ** |
| État des câbles | — | **Tendus**, puisque les câbles tirent le module vers le point d’ancrage. |

> [!METHODE]
> Le dessin du module sert à la construction des directions. Le triangle à l’échelle sert à mesurer les intensités. Le sens de chaque force se lit en parcourant le triangle fermé, de $M$ à $N$, puis à $K$ et de retour à $M$.

### Q2.5

> [!INDICATION]
> L’effort donné concerne trois câbles. Ramener d’abord cette valeur à un seul câble et relever sa section d’acier dans le tableau constructeur.

> [!INDICATION]
> Calculer la contrainte, puis chercher le rapport qui indique combien de fois la limite élastique dépasse cette contrainte.

#### Solution

Avec une répartition uniforme, chaque câble reprend le tiers des 10,1 kN.

$$
F_{\mathrm{câble}}=\frac{F_C}{3}
$$

$$
F_{\mathrm{câble}}\simeq 3{,}37\ \mathrm{kN}
$$

La documentation donne pour l’EIE180 de diamètre 4 mm une section d’acier de 7,60 mm² et une limite élastique de 1 560 MPa. Pour la contrainte, le newton par millimètre carré correspond au mégapascal.

$$
\sigma=\frac{F_{\mathrm{câble}}}{A_{\mathrm{acier}}}
$$

$$
\boxed{\sigma\simeq 443\ \mathrm{MPa}}
$$

$$
s=\frac{R_{\mathrm e}}{\sigma}
$$

$$
\boxed{s\simeq 3{,}52}
$$

**Le câble convient dans les hypothèses de l’exercice.** La contrainte de traction est inférieure à la limite élastique et le rapport entre les deux vaut environ 3,5.

> [!PIEGE]
> La section d’acier totalise les sections des fils qui reprennent la traction. Le diamètre nominal indique l’encombrement total du câble, qui comporte aussi des vides entre les fils.

### Q2.6

> [!INDICATION]
> Appuyer les deux volets de la conclusion sur une donnée chiffrée, l’une de la Q2.2 et l’autre de la Q2.5.

#### Solution

**Le hangar est compatible avec l’exigence de transport**. Il pèse environ 3,34 t pour une limite de 3,5 t et se décompose en modules. **Le dispositif anti-soulèvement des demi-cylindres est compatible avec le vent latéral de 100 km/h modélisé**. À cette vitesse, les câbles étudiés restent dans le domaine élastique, avec un coefficient de sécurité d’environ 3,5. Le calcul porte sur l’équilibre à la limite du basculement et sur la traction dans ces câbles.

## Bilan

- **Énergie et propulsion.** Distinguer énergie produite sur un cycle, puissance instantanée et capacité de stockage. Pour des étages en série, multiplier les rendements et examiner les régimes obtenus avec les composants réellement disponibles.
- **Photovoltaïque et structure.** Lire la tension et le courant au même point de la caractéristique. Pour choisir une structure, vérifier le déplacement admissible, puis comparer les masses des variantes admissibles.
- **Dimensionnement sous charge.** Selon la formule, utiliser la surface développée ou la surface projetée. En statique plane, commencer par les droites d’action, puis mesurer dans le triangle des forces. Pour la contrainte, ramener l’effort à la pièce qui le supporte et utiliser sa section résistante.

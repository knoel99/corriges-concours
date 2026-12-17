# Bac technologique STI2D — 1 - Rénovation énergétique d’un habitat - AC 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/31ecad4c6f952fbc63866e6e019b0e6a8b27d155#diff-60afc72ee8807b79432853e21f802c519bdc71a3c3e3ae127bd974256d5aa911) |

## Présentation du sujet

Cet oral de contrôle d’ingénierie, innovation et développement durable, spécialité architecture et construction, porte sur la rénovation d’une maison à Ingersheim destinée à deux familles. Le propriétaire fait réaliser des travaux d’isolation, puis étudie le choix d’une ventilation mécanique contrôlée (VMC). L’épreuve prévoit une heure de préparation avec calculatrice et 20 minutes d’interrogation, dont 10 minutes pour exposer les conclusions.

Les enseignements communs mobilisent la lecture d’un diagnostic de performance énergétique, l’adressage IPv4 et la statique d’une fixation murale. L’enseignement spécifique conduit de la lecture des flux d’air à une comparaison du simple flux et du double flux. Les calculs sont courts et demandent surtout de repérer les unités, le bon écart de température et les valeurs imposées pour la suite.

En préparation, les Q1 à Q3 et la Q8 s’obtiennent directement à partir des données du dossier. Pour l’exposé, notez le bilan énergétique avant et après travaux, le principe de l’échangeur et le résultat économique. En Q4, gardez une trace des deux unités indiquées sur le triangle pour pouvoir expliquer l’écart.

## Partie relative aux enseignements communs

Pour comparer les pertes d’habitations de surfaces différentes, l’étiquette du DTR2 utilise un indicateur par mètre carré et par an. Le réseau se lit à partir de la plage DHCP et du masque. La fixation se raisonne en isolant la VMC et en cherchant l’équilibre de ses forces.

### Q1

> [!INDICATION]
> Relever toutes les valeurs du diagramme du DTR1 et vérifier à quelle surface elles se rapportent.

> [!INDICATION]
> Examiner l’unité du DTR2. Quelle opération permet de retrouver l’unité utilisée pour attribuer une étiquette ?

#### Solution

Les cinq valeurs du DTR1 sont déjà évaluées pour l’ensemble de la maison.

| Poste de déperdition | Énergie annuelle (kWh/an) |
|---|---:|
| Ponts thermiques baies/parois | 1 404 |
| Baies | 28 091 |
| Parois verticales | 68 822 |
| Toiture | 23 877 |
| Planchers bas | 18 260 |

La déperdition totale est la somme sur tous ces postes.

$$
D_{\mathrm{avant}} = \sum_i D_i
$$

$$
\boxed{D_{\mathrm{avant}} = 140\,454\ \mathrm{kWh\cdot an^{-1}}}
$$

On ramène ce bilan annuel à la surface $S$ de 274,5 m². Le quotient a alors la même unité que les seuils du DTR2.

$$
d_{\mathrm{avant}} = \frac{D_{\mathrm{avant}}}{S}
$$

$$
d_{\mathrm{avant}} \simeq 511{,}7\ \mathrm{kWh\cdot m^{-2}\cdot an^{-1}}
$$

Le seuil de la classe G du DTR2 est dépassé puisque la valeur est supérieure à 450 kWh/m²/an. L’habitation a donc une **étiquette G avant travaux**.

> [!METHODE]
> L’unité indique la conversion à faire. Diviser une énergie annuelle en kWh/an par une aire en m² donne des kWh/m²/an.

### Q2

> [!INDICATION]
> Reprendre la conversion surfacique de la Q1 avec le nouveau total. Lire ensuite le seuil du DTR2 et la condition de mise en location donnée par l’énoncé.

#### Solution

On divise les 34 006 kWh/an de déperditions après travaux par la surface de 274,5 m².

$$
d_{\text{après}} = \frac{D_{\text{après}}}{S}
$$

$$
d_{\text{après}} \simeq 123{,}9\ \mathrm{kWh\cdot m^{-2}\cdot an^{-1}}
$$

La plage de 91 à 150 kWh/m²/an correspond à l’**étiquette C** dans le DTR2. La règle citée entre les Q1 et Q2 vise la classe G à partir de 2025. **Selon ce critère du sujet, le logement pourra être mis en location après 2025.**

### Q3

> [!INDICATION]
> Compter les adresses attribuables en incluant l’adresse de départ, puis écarter les adresses déjà indiquées sur le schéma.

> [!INDICATION]
> Appliquer le masque 255.255.255.0 à une des adresses du réseau local. Repérer l’octet qui varie entre les postes.

#### Solution

Le serveur DHCP de la box attribue 100 adresses à partir de 192.168.1.10. Comme le premier terme compte, le dernier octet de la dernière adresse est donné par

$$
10+(100-1) = 109
$$

Le DTR3 montre des postes utilisant les derniers octets 10, 15, 16, 22, 25, 30, 48 et 60. L’adresse **192.168.1.70** est dans la plage et libre au vu du schéma. C’est une attribution possible par le serveur DHCP pour le module Aldes Connect.

Le masque 255.255.255.0 conserve les trois premiers octets pour identifier le réseau. En mettant le dernier octet à zéro, on obtient **192.168.1.0, adresse du réseau**. Mettre le dernier octet à 255 donne l’**adresse de diffusion**, 192.168.1.255. L’adresse 192.168.1.70 est une adresse d’hôte.

> [!METHODE]
> La partie hôte peut servir à numéroter les appareils. Ses deux valeurs extrêmes identifient ici le réseau et la diffusion. La plage DHCP est la partie de ces adresses que la box peut attribuer automatiquement.

### Q4

> [!INDICATION]
> Associer le côté oblique du triangle à l’effort en B. Utiliser la longueur cotée et l’échelle imprimée.

> [!INDICATION]
> Comparer ensuite cette lecture au poids indiqué. Quelle force fixe la composante verticale de l’effort en B ?

#### Solution

Le DTR4 situe l’effort en A sur une droite horizontale. Le côté oblique du DTR5 représente l’effort en B et porte la cote de **10,6 cm**. Avec l’inscription « 1 cm = 12 N », la force lue serait

$$
F_{B,\mathrm{lu}} = (10{,}6 \times 12)\ \mathrm{N}
$$

$$
F_{B,\mathrm{lu}} = 127{,}2\ \mathrm{N}
$$

Pour fermer le triangle, l’effort en B doit fournir une composante verticale égale en norme au poids, indiqué à **120 daN**, soit **1 200 N**. Sa norme doit donc être au moins de 1 200 N. La lecture à 127,2 N est incompatible avec cet équilibre.

Le côté vertical représente les 120 daN du poids sur environ 10 cm. On retrouve ainsi une échelle de **12 daN par centimètre**. En notant $\ell_B$ la longueur du côté oblique et $\ell_P$ celle du côté vertical, la lecture par proportion sur le triangle donne

$$
F_B = \frac{\ell_B}{\ell_P}\,P
$$

$$
F_B \simeq \left(\frac{10{,}6}{10{,}0}\times 120\right)\ \mathrm{daN}
$$

$$
\boxed{F_B \simeq 127\ \mathrm{daN}}
$$

La valeur avant arrondi est de 127,2 daN avec cette échelle, en accord avec la borne de 130 daN utilisée en Q5.

> [!METHODE]
> Un triangle des forces se lit par proportion. Lorsqu’une échelle semble incohérente, la longueur d’un côté dont la force est connue permet de la contrôler.

### Q5

> [!INDICATION]
> Comparer chaque droite d’action du DTR4 à l’axe horizontal d’une cheville dans le mur vertical. Identifier les composantes axiale et transversale.

> [!INDICATION]
> Partir de la charge maximale imposée par l’énoncé. Lire la ligne du matériau support et chercher le premier modèle qui supporte cette charge.

#### Solution

L’axe des chevilles est perpendiculaire au mur. L’effort en A est porté par cet axe. En B, la droite oblique implique une composante perpendiculaire au mur et une composante parallèle au mur. Pour distinguer traction et appui, il faut déterminer le sens de la composante axiale.

Le sens des forces se précise à partir de l’équilibre. Le mur est à gauche et l’effort du mur sur la VMC en B est dirigé vers le haut et vers la droite. Sa composante horizontale est équilibrée par l’effort du mur en A, dirigé vers la gauche. Par action réciproque, la VMC tire l’ancrage A hors du mur (**traction axiale en A**) et exerce en B un effort dirigé vers le béton et vers le bas. Cela donne, **en B, une composante axiale d’appui et une composante de cisaillement**. Dans le cas de la « traction oblique » du DTR6, la composante axiale tirerait la cheville hors du mur.

La charge de référence est 130 daN. Pour le béton de classe au moins C20/25, la **DUOPOWER 10 × 50** est le premier modèle du tableau dont la charge recommandée atteint ce niveau.

| Modèle | Charge recommandée dans le béton | Choix pour 130 daN |
|---|---:|---|
| DUOPOWER 8 × 40 | 110 daN | Capacité insuffisante |
| DUOPOWER 10 × 50 | 215 daN | Premier modèle adapté |

Pour le modèle 10 × 50, le tableau indique une vis de diamètre 8 mm et une distance au bord d’au moins 65 mm.

> [!METHODE]
> Pour lire un tableau d’ancrages, sélectionner d’abord le matériau support, puis comparer la charge de dimensionnement aux valeurs de la ligne. Vérifier ensuite les conditions de pose associées à la colonne retenue.

## Partie relative à l'enseignement spécifique

Les DTR8 et DTR9 représentent les trajectoires de l’air et les températures aux bornes des systèmes. Le DTR10 calcule une puissance thermique à partir d’un débit et d’un écart de température. Les DTR11 et DTR12 donnent des puissances électriques, qui se convertissent en énergies sur une année pour chiffrer les coûts.

### Q6

> [!INDICATION]
> Suivre la flèche du flux sur lequel le ventilateur agit dans le DTR8. Identifier ensuite les températures de l’air qui arrive et de l’air qui sort des locaux.

#### Solution

La VMC simple flux aspire l’air vicié et le rejette à l’extérieur. L’air neuf entre par les entrées d’air sous l’effet de l’extraction. Le fonctionnement décrit par la **proposition 1** est donc celui du DTR8.

L’air neuf entre à −7 °C et doit être réchauffé à 18 °C. L’écart pris en compte dans le formulaire est

$$
\Delta\theta_{\mathrm{SF}} = \theta_{\mathrm{chaud}}-\theta_{\mathrm{froid}}
$$

$$
\Delta\theta_{\mathrm{SF}} = 25\ ^\circ\mathrm{C}
$$

Avec $C$ de 0,34 Wh/(m³·°C) et $q_v$ de 250 m³/h, on applique le DTR10.

$$
P_{\mathrm{SF}} = C\,q_v\,\Delta\theta_{\mathrm{SF}}
$$

$$
P_{\mathrm{SF}} = (0{,}34 \times 250 \times 25)\ \mathrm{W}
$$

$$
\boxed{P_{\mathrm{SF}} = 2\,125\ \mathrm{W}}
$$

Pour la suite, le sujet fixe la valeur de comparaison à 2 100 W.

> [!METHODE]
> Le débit en mètres cubes par heure est compatible directement avec $C$ exprimé en Wh/(m³·°C). Les heures et les mètres cubes se simplifient, ce qui donne des watts après multiplication par l’écart.

### Q7

> [!INDICATION]
> Repérer sur le DTR9 les entrées et sorties de l’échangeur. Suivre le parcours de l’air neuf jusqu’à l’insufflation.

> [!INDICATION]
> Calculer le réchauffement que le chauffage doit encore fournir dans les locaux. Pour exprimer la réduction en pourcentage, rapporter l’écart des puissances à la valeur de référence en simple flux.

#### Solution

L’échangeur transfère de la chaleur de l’air extrait à l’air neuf. Le relevé du DTR9 donne les valeurs suivantes.

| Repère | Position | Température |
|---|---|---:|
| $\theta_1$ | Air neuf à la prise d’air extérieur | −7 °C |
| $\theta_2$ | Air extrait des locaux avant l’échangeur | 18 °C |
| $\theta_3$ | Air neuf insufflé après l’échangeur | 10,5 °C |

Le rejet vers l’extérieur est à 0,5 °C. L’air neuf gagne 17,5 °C à travers l’échangeur. Il reste à le réchauffer de 10,5 °C jusqu’à la température intérieure de 18 °C.

$$
\Delta\theta_{\mathrm{DF}} = \theta_2-\theta_3
$$

$$
\Delta\theta_{\mathrm{DF}} = 7{,}5\ ^\circ\mathrm{C}
$$

Avec le même débit qu’en simple flux, le DTR10 confirme la puissance donnée par l’énoncé.

$$
P_{\mathrm{DF}} = (0{,}34 \times 250 \times 7{,}5)\ \mathrm{W}
$$

$$
P_{\mathrm{DF}} = 637{,}5\ \mathrm{W}
$$

En prenant les 2 100 W imposés pour le simple flux, le gain de puissance thermique vaut 1 462,5 W. La réduction relative est

$$
r = \frac{P_{\mathrm{SF}}-P_{\mathrm{DF}}}{P_{\mathrm{SF}}}
$$

$$
\boxed{r \simeq 69{,}6\ \%}
$$

Les pertes par renouvellement d’air sont **environ 3,3 fois plus faibles** en double flux.

> [!PIEGE]
> Pour chiffrer le travail restant au chauffage, prendre comme point de départ la température à l’insufflation. La température de prise d’air sert à chiffrer le réchauffement effectué par l’échangeur.

### Q8

> [!INDICATION]
> Dans le DTR12, relever la puissance électrique consommée. Déterminer le nombre d’heures de fonctionnement sur un an et choisir des unités qui donnent des kWh.

#### Solution

À puissance constante, l’énergie électrique est le produit de la puissance par la durée.

$$
E_{\mathrm{annuelle}} = P_{\text{élec, DF}}\,t
$$

Le double flux consomme 69,1 W, soit 0,0691 kW. Avec une marche continue sur 365 jours, le nombre d’heures vaut

$$
t = (365 \times 24)\ \mathrm{h}
$$

$$
t = 8\,760\ \mathrm{h}
$$

$$
E_{\mathrm{annuelle}} = (0{,}0691 \times 8\,760)\ \mathrm{kWh}
$$

$$
\boxed{E_{\mathrm{annuelle}} \simeq 605{,}3\ \mathrm{kWh}}
$$

La puissance de 10,9 W du simple flux dans le DTR11 donne, avec la même durée, environ 95,5 kWh. Cela concorde avec la consommation de référence de l’énoncé.

$$
\Delta E_{\text{élec}} = E_{\mathrm{annuelle}}-E_{\mathrm{annuelle,SF}}
$$

$$
\boxed{\Delta E_{\text{élec}} \simeq 509{,}8\ \mathrm{kWh}}
$$

> [!PIEGE]
> La déperdition calculée en Q7 caractérise la chaleur emportée par l’air. En Q8, le calcul concerne l’électricité achetée pour faire fonctionner la VMC. Utiliser la colonne de puissance électrique du constructeur.

### Q9

> [!INDICATION]
> Chiffrer la baisse de la facture de gaz et la hausse de la facture électrique, chacune avec son tarif.

> [!INDICATION]
> Chercher le nombre d’années de gain net annuel nécessaire pour couvrir le surcoût d’installation.

#### Solution

On reprend les valeurs annuelles de l’énoncé pour le gaz économisé et l’électricité supplémentaire. On multiplie chaque variation d’énergie par le prix du kWh correspondant.

$$
G_{\mathrm{gaz}} = (1\,720 \times 0{,}1043)\ \mathrm{EUR\cdot an^{-1}}
$$

$$
G_{\mathrm{gaz}} \simeq 179{,}40\ \mathrm{EUR\cdot an^{-1}}
$$

$$
C_{\text{élec}} = (510 \times 0{,}2276)\ \mathrm{EUR\cdot an^{-1}}
$$

$$
C_{\text{élec}} \simeq 116{,}08\ \mathrm{EUR\cdot an^{-1}}
$$

Le gain annuel net est l’économie de gaz diminuée du surcoût électrique.

$$
G_{\mathrm{net}} = G_{\mathrm{gaz}}-C_{\text{élec}}
$$

$$
\boxed{G_{\mathrm{net}} = 63{,}32\ \mathrm{EUR\cdot an^{-1}}}
$$

On raisonne à gain annuel constant. Le quotient du surcoût initial en euros par le gain en euros par an donne bien un nombre d’années.

$$
T_{\mathrm{retour}} = \frac{\Delta C_{\mathrm{installation}}}{G_{\mathrm{net}}}
$$

$$
T_{\mathrm{retour}} = \frac{7\,000}{63{,}32}\ \mathrm{ans}
$$

$$
\boxed{T_{\mathrm{retour}} \simeq 110{,}55\ \mathrm{ans}}
$$

Le coût d’installation supplémentaire est donc récupéré après environ **111 ans** à ce rythme.

### Q10

> [!INDICATION]
> Mettre en regard les résultats sur le confort, l’énergie de chauffage et le coût global. Vérifier à quel débit correspondent l’étude thermique et le domaine d’emploi indiqué dans le DTR12.

#### Solution

Le double flux utilise un échangeur pour préchauffer l’air insufflé. Dans le cas du DTR9, l’air neuf arrive à 10,5 °C dans les locaux, ce qui réduit le réchauffement à fournir et améliore le confort près des entrées d’air. À débit identique, la puissance perdue par renouvellement d’air diminue de près de 70 %. L’énoncé chiffre la baisse annuelle du besoin de chauffage au gaz à 1 720 kWh.

La mise en œuvre demande un circuit d’extraction et un circuit d’insufflation. La VMC consomme 510 kWh électriques supplémentaires par an et l’installation coûte 7 000 € de plus. L’économie annuelle nette de 63,32 € donne un retour simple d’environ 111 ans. **Avec les coûts retenus dans le sujet, le simple flux est le choix économique.** Le double flux reste intéressant pour la récupération de chaleur et le confort d’insufflation.

Le calcul DTR9 porte sur 250 m³/h. Le domaine d’emploi donné par le DTR12 pour l’InspirAIR Top 300 va jusqu’à 210 m³/h. **Le dimensionnement de la référence à 250 m³/h doit donc être vérifié** pour valider l’installation au débit étudié.

## Bilan

- Pour une lecture d’étiquette énergétique (Q1–Q2), sommer les déperditions annuelles et les rapporter à la surface avant de lire la classe.
- Pour un adressage DHCP (Q3), appliquer le masque pour trouver le réseau, puis vérifier que l’adresse proposée est libre dans la plage d’attribution.
- Pour une fixation (Q4–Q5), associer les côtés du triangle aux forces, vérifier la cohérence des unités et dimensionner à partir de la charge maximale et du matériau.
- Pour une comparaison de systèmes énergétiques (Q6–Q10), relever les températures aux bons points, distinguer les puissances thermique et électrique, puis établir le coût annuel net avec les tarifs de chaque énergie.

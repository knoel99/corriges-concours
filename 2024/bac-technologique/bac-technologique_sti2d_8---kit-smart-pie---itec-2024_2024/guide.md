# Bac technologique STI2D — 8 - Kit Smart Pie - ITEC 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/5d8077a496926007879842a8164e8014a86a6d7a#diff-902496534866c5b7b946fae5906eec5ecc5d04acb6982d52a8b33ef3e0f073c8) |

## Présentation du sujet

Cet oral de contrôle de STI2D (2024-13-ITEC) évalue la conversion d’un vélo existant avec le kit Smart Pie pour un aller-retour domicile-travail de 24 km. Les questions communes portent sur la chaîne de puissance, les rendements et l’autonomie. En ITEC, on relie la vitesse du vélo à celle du moteur, on sélectionne les matériaux du moyeu et de la couronne, puis on examine la conversion suivant les critères de la fiche ADEME.

L’épreuve prévoit une heure de préparation et vingt minutes d’interrogation, dont dix minutes d’exposé. Les calculs sont courts. Les difficultés tiennent surtout à la localisation de la puissance utile dans la chaîne et à la lecture des figures. On peut consacrer environ 25 minutes à chacune des deux parties et garder dix minutes pour organiser l’exposé.

## Partie relative aux enseignements communs

Suivre d’abord le trajet de l’énergie dans le DTR2, du stockage à la roue avant. Un rendement est le quotient de la puissance utile par la puissance absorbée. Pour remonter de la roue jusqu’au moteur, on divise la puissance utile par le rendement de chaque étage traversé.

### Q1

> [!INDICATION]
> Pour chaque numéro du DTR2, relever le verbe d’action dans le bloc situé juste au-dessus. Chercher dans le DTR1 quel composant accomplit cette action.

#### Solution

Les repères 1 à 3 se trouvent sur la branche électrique de la roue avant. L’exigence d’autonomie du DTR1 désigne le composant qui assure le stockage. L’exigence de motorisation décrit les composants qui convertissent l’énergie électrique puis adaptent la rotation.

| Repère | Fonction | Constituant |
| --- | --- | --- |
| 1 | Alimenter la chaîne à partir d’une réserve d’énergie électrique | **Batterie d’accumulateurs au lithium** |
| 2 | Produire une rotation à partir de l’énergie électrique | **Moteur électrique sans balais (brushless)** |
| 3 | Adapter la vitesse et le couple pour la roue avant | **Réducteur à train épicycloïdal** |

La carte de pilotage module l’énergie reçue par le moteur. L’énergie musculaire est transmise à la roue arrière par la chaîne.

### Q2

> [!INDICATION]
> Marquer l’emplacement des 200 W et celui de la puissance électrique demandée sur la chaîne. Identifier les blocs situés entre ces deux points.

> [!INDICATION]
> Calculer la puissance sur l’arbre moteur à partir du rendement du réducteur, puis remonter à l’entrée du moteur.

#### Solution

Le réducteur transmet 92 % de la puissance qu’il reçoit sur l’arbre moteur. On divise les 200 W utiles à la roue par ce rendement pour remonter à $P_{\mathrm{arbre}}$.

$$P_{\mathrm{arbre}} = \frac{P_{\mathrm{roue}}}{\eta_{\mathrm{red}}}$$

$$P_{\mathrm{arbre}} \approx 217\,\mathrm{W}$$

On divise encore par 0,80 pour passer de l’arbre moteur à l’entrée électrique.

$$P_{\text{élec}} = \frac{P_{\mathrm{arbre}}}{\eta_{\mathrm{mot}}}$$

$$P_{\text{élec}} = \frac{P_{\mathrm{roue}}}{\eta_{\mathrm{mot}}\eta_{\mathrm{red}}}$$

$$P_{\text{élec}} = \frac{200}{0{,}80\times 0{,}92}\,\mathrm{W}$$

$$\boxed{P_{\text{élec}} \approx 272\,\mathrm{W}}$$

> [!METHODE]
> Le produit des rendements donne le rendement global entre les deux points étudiés. Ici, 73,6 % de la puissance électrique reçue par le moteur est disponible sous forme mécanique à la roue.

### Q3

> [!INDICATION]
> Relever la tension et la capacité dans l’exigence d’autonomie. Dans le DTR3, sélectionner les critères qui comptent pour transporter et recharger régulièrement la batterie.

#### Solution

Le produit de la tension nominale de 24 V par la capacité de 10 A·h donne directement l’énergie en wattheures.

$$E_{\mathrm{bat}} = U_{\mathrm{bat}}C_{\mathrm{bat}}$$

$$E_{\mathrm{bat}} = 24\times 10\,\mathrm{W\cdot h}$$

$$\boxed{E_{\mathrm{bat}} = 240\,\mathrm{W\cdot h}}$$

**La batterie au lithium est la plus légère et la plus compacte du comparatif**, ce qui facilite son intégration. La recharge plus rapide et les quelque 1 200 cycles de charge-décharge, contre 400 pour le plomb et 500 pour le nickel, conviennent à un usage fréquent. Le DTR3 signale aussi un prix d’achat supérieur et un risque de combustion.

### Q4

> [!INDICATION]
> Réunir l’énergie de Q3, la puissance de Q2 et la vitesse de déplacement du DTR1. Repérer dans la formule à quelle grandeur s’applique le facteur de pertes.

> [!INDICATION]
> Décomposer le calcul en une durée d’assistance, puis une distance. Comparer celle-ci à l’exigence d’aller-retour.

#### Solution

Le modèle multiplie la puissance électrique par le facteur de pertes de 1,2. En divisant l’énergie en wattheures par cette puissance en watts, on obtient le temps d’assistance $t_a$ en heures.

$$t_a = \frac{E_{\mathrm{bat}}}{P_{\text{élec}}F_p}$$

$$t_a \approx \frac{240}{271{,}7\times 1{,}2}\,\mathrm{h}$$

$$t_a \approx 0{,}736\,\mathrm{h}$$

On prend les $20\,\mathrm{km\cdot h^{-1}}$ du DTR1 comme vitesse moyenne. Le produit par le temps d’assistance donne le résultat en kilomètres.

$$A_a = Vt_a$$

$$\boxed{A_a \approx 14{,}7\,\mathrm{km}}$$

**Le trajet aller-retour de 24 km dépasse l’autonomie calculée.** Cette conclusion vaut pour la puissance de 200 W délivrée à la roue et la vitesse moyenne retenues dans le calcul. En circulation, la puissance moyenne dépend notamment du profil du trajet et de la contribution du cycliste.

## Partie relative à l'enseignement spécifique

La cinématique relie la vitesse du vélo à celle du moteur par le roulement de la roue puis par le réducteur. Pour les matériaux, le diagramme guide le choix du moyeu et la simulation vérifie la tenue de la couronne.

### Q5

> [!INDICATION]
> Imaginer un repère sur le pneu qui revient au contact du sol après un tour. Quelle longueur s’est déroulée sur le sol entre ces deux contacts ?

#### Solution

En roulement sans glissement, un tour fait avancer le vélo d’une longueur égale à la circonférence de la roue. On utilise le rayon apparent donné par le sujet et on le convertit en mètres.

$$R = 0{,}339\,\mathrm{m}$$

$$d = 2\pi R$$

$$d = 2\pi \times 0{,}339\,\mathrm{m}$$

$$\boxed{d \approx 2{,}13\,\mathrm{m}}$$

### Q6

> [!INDICATION]
> Convertir les kilomètres en mètres et l’heure en secondes, puis relier la vitesse linéaire à la vitesse angulaire par le rayon.

#### Solution

Un kilomètre correspond à 1 000 m et une heure à 3 600 s. On applique ces deux conversions à la vitesse du vélo.

$$v = \frac{20\times 1\,000}{3\,600}\,\mathrm{m\cdot s^{-1}}$$

$$\boxed{v \approx 5{,}56\,\mathrm{m\cdot s^{-1}}}$$

En roulement sans glissement, le déplacement linéaire est égal au rayon multiplié par l’angle balayé en radians. Le même lien s’applique aux vitesses.

$$v = R\omega_3$$

$$\omega_3 = \frac{v}{R}$$

$$\boxed{\omega_3 \approx 16{,}4\,\mathrm{rad\cdot s^{-1}}}$$

L’unité demandée indique qu’il s’agit d’une vitesse angulaire. Si on compte des tours par seconde, la fréquence de rotation est donnée par $f=v/d$, avec la distance par tour de Q5. Le passage des tours aux radians multiplie cette fréquence par $2\pi$.

### Q7

> [!INDICATION]
> Identifier sur la figure 5 le repère de l’entrée et celui de la sortie. Relever les dentures associées et les reporter dans la relation de Willis fournie.

> [!INDICATION]
> La vitesse connue est celle de la roue. Isoler la vitesse de l’arbre moteur, puis interpréter séparément le signe et la valeur absolue.

#### Solution

La figure 5 du DTR4 donne 21 dents pour l’arbre moteur 1 et 93 dents pour la roue 3. On forme le rapport de la vitesse de sortie à celle d’entrée à l’aide de la relation de Willis fournie.

$$r = \frac{\omega_3}{\omega_1}$$

$$r = -\frac{Z_1}{Z_3}$$

$$r = -\frac{21}{93}$$

$$\boxed{r \approx -0{,}226}$$

La valeur absolue du rapport est inférieure à 1. La roue tourne donc environ 4,43 fois moins vite que l’arbre moteur. Avec la vitesse de Q6 avant arrondi, on obtient

$$|\omega_1| = \frac{|\omega_3|}{|r|}$$

$$\boxed{|\omega_1| \approx 72{,}6\,\mathrm{rad\cdot s^{-1}}}$$

Le rapport négatif indique des sens opposés sur l’axe orienté de la même façon pour les deux solides. Si le sens de rotation de la roue est choisi positif, la vitesse algébrique du moteur vaut environ $-72{,}6\,\mathrm{rad\cdot s^{-1}}$. En tours par minute, sa vitesse en valeur absolue est d’environ 693 tr/min.

### Q8

> [!INDICATION]
> Lire les deux axes de la figure 6. Suivre la droite oblique et examiner où les domaines des familles se situent par rapport à elle.

#### Solution

L’ordonnée donne la masse volumique. En descendant sur le graphique, on trouve des matériaux plus légers à volume fixé. L’abscisse donne la limite élastique. À masse volumique donnée, se déplacer vers la droite correspond à une contrainte plus élevée avant déformation permanente.

L’énoncé situe le domaine favorable à droite de la ligne d’équiperformance. Le domaine des **alliages d’aluminium** franchit cette ligne du côté des limites élastiques élevées, à une masse volumique de l’ordre de $2\,700\,\mathrm{kg\cdot m^{-3}}$. Les alliages de magnésium représentés ont une masse volumique inférieure et leur domaine reste à gauche de la ligne. Le filtre de recyclabilité et de coulabilité a déjà été appliqué aux familles représentées, ce qui permet de retenir un alliage d’aluminium pour un moyeu réalisé en fonderie.

> [!METHODE]
> La figure 6 porte en abscisse la limite élastique, qui fixe le seuil de plastification. Pour justifier le choix, citer la propriété lue sur cet axe. Le module de Young évoqué dans l’énoncé et la géométrie de la pièce serviraient à une vérification distincte de la rigidité.

### Q9

> [!INDICATION]
> Choisir dans l’énoncé la catégorie d’usage du vélo. Dans la colonne de droite du DTR6, chercher pour chaque matériau la valeur correspondant à la zone la plus défavorable.

> [!INDICATION]
> Lire le bas des échelles en tenant compte des exposants, puis comparer les valeurs au coefficient de la catégorie retenue.

#### Solution

Le vélo est un matériel routier. Le coefficient de sécurité minimal exigé pour la couronne vaut donc 3. Dans le DTR6, la colonne de gauche renseigne sur la contrainte équivalente de von Mises. La colonne de droite donne le coefficient de sécurité local, que l’on évalue en rapportant la limite élastique $R_e$ à cette contrainte.

$$s = \frac{R_e}{\sigma_{\mathrm{VM}}}$$

Le point qui présente la plus forte contrainte a le plus faible coefficient pour un matériau donné. On lit donc la borne basse de chaque échelle de droite.

| Matériau simulé | Coefficient de sécurité minimal | Interprétation |
| --- | ---: | --- |
| Alliage d’aluminium EN AW-2024 | 0,4352 | La limite élastique est dépassée dans la zone la plus chargée. |
| Acier AISI 1020 (C20) | 2,055 | Le coefficient reste inférieur au seuil routier de 3. |
| Acier AISI 4340 (41 Cr Ni Mo 7-3-2) | 4,074 | Le coefficient dépasse le seuil requis. |

Pour l’AISI 4340, le rapport entre la limite élastique de 710 MPa et la contrainte maximale de 174,3 MPa confirme un coefficient minimal voisin de 4,07. **On retient l’acier AISI 4340 pour la couronne.**

> [!METHODE]
> Le seuil doit être satisfait au point le plus sollicité. Les couleurs sont graduées sur une échelle propre à chaque simulation. La comparaison se fait avec la valeur numérique minimale et le seuil d’usage.

### Q10

> [!INDICATION]
> Pour la batterie, le réducteur, le moyeu et la couronne, reprendre une propriété vérifiée et la relier à un besoin du vélo.

> [!INDICATION]
> Relever dans le DTR7 un critère environnemental, un critère social et un critère économique. Pour chacun, expliciter l’effet que pourrait avoir la conversion du vélo.

#### Solution

Le constructeur réduit la masse et l’encombrement ajoutés au vélo tout en adaptant le couple et la vitesse aux besoins de la roue.

- **Batterie au lithium**. Le format léger et compact facilite l’intégration. La recharge plus rapide et les quelque 1 200 cycles du DTR3 répondent à un usage fréquent. La capacité de 10 A·h sous 24 V fournit 240 W·h. L’estimation à 200 W à la roue donne 14,7 km, donc l’aller-retour de 24 km reste à valider pour les conditions d’assistance réelles.
- **Réducteur épicycloïdal**. Les axes d’entrée et de sortie sont coaxiaux, ce qui permet d’intégrer le réducteur au moyeu de la roue avant avec peu d’encombrement. En abaissant la vitesse de rotation, il augmente le couple disponible à la roue, utile notamment en côte. Le rendement de 92 % limite les pertes à cet étage.
- **Moyeu et couronne**. L’alliage d’aluminium permet d’alléger le moyeu et convient au procédé de fonderie selon le DTR5. La couronne dentée subit un chargement qui impose de vérifier la sécurité au point le plus sollicité. L’acier AISI 4340 satisfait cette exigence dans la simulation du DTR6.

La fiche ADEME du DTR7 permet d’examiner la conversion selon trois axes.

| Axe | Critère du DTR7 | Application au kit |
| --- | --- | --- |
| Environnemental | Matières premières, déchets, pollution de l’air | Réemployer le vélo existant peut éviter l’achat d’un vélo complet et retarder la mise au rebut du vélo d’origine. Si des trajets en voiture sont remplacés, les émissions liées aux déplacements peuvent diminuer. La fabrication, la recharge et la fin de vie de la batterie entrent aussi dans le bilan. |
| Social | Mobilité et qualité de vie | L’assistance réduit l’effort nécessaire et rend le trajet domicile-travail à vélo accessible à davantage d’usagers, notamment sur les portions en pente. |
| Économique | Accès moins onéreux au service | La conversion permet de conserver le vélo déjà acquis. Le coût d’accès à l’assistance peut ainsi être inférieur à l’achat d’un vélo électrique complet. Une comparaison chiffrée demanderait les coûts d’achat, de montage et d’entretien. |

## Bilan

- Pour vérifier une autonomie, localiser d’abord la puissance utile, remonter la chaîne par les rendements, puis passer de l’énergie au temps et du temps à la distance.
- Pour relier vitesse du véhicule et vitesse du moteur, poser l’hypothèse de roulement sans glissement, convertir les unités et définir la sortie et l’entrée du rapport avant de l’appliquer.
- Pour justifier un choix de matériau, lire la grandeur effectivement représentée et identifier le critère propre à chaque pièce. Une sélection sur diagramme et une vérification du minimum d’un coefficient répondent à deux besoins différents.

À l’oral, annoncer la distance exigée en présentant le besoin. Appuyer ensuite le diagnostic d’autonomie et la sélection de la couronne sur des comparaisons chiffrées, puis préciser les hypothèses qui bornent ces conclusions.

# Bac technologique STI2D — 2023-ITEC - Bac à traille sur le Rhin 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/4c9815e6d26dda865e454fb05b11e24cd75a44e0#diff-0d827ccd2f1d44f2cfe30d76b75cb4767f876f93389f83ac72141ae0b3fb9946) |

## Présentation du sujet

L'oral de contrôle 2023-28-ITEC étudie le bac qui franchit le Rhin entre Seltz et Plittersdorf. Les Q1 à Q6 portent sur l'intérêt de la liaison, sa propulsion et le bilan électrique. Les Q7 à Q10 relèvent de l'enseignement spécifique d'innovation technologique et éco-conception. Elles mobilisent un abaque de traînée, un calcul de résistance à la traction et une conclusion sur l'autonomie.

La préparation dure une heure. L'exposé occupe les dix premières minutes de l'interrogation de vingt minutes. Préparez une explication courte de la propulsion, puis deux enchaînements de calcul pour l'exposé. Le premier va de l'énergie stockée à l'autonomie, le second de la traînée au choix du câble. Les lectures directes des Q3 et Q5 se préparent rapidement. En Q7, prenez le temps de vérifier l'axe gradué à utiliser.

## Partie relative aux enseignements communs

Le courant met le bac en mouvement. Les appareils de bord, dont le chauffage, ont par ailleurs besoin d'électricité. Le dossier permet d'examiner les deux usages de l'énergie.

**Rappel de cours.** L'énergie transférée à puissance constante est le produit de la puissance par la durée. Une puissance en watts multipliée par une durée en heures donne une énergie en wattheures. La capacité d'une batterie en ampères-heures mesure une quantité de charge. Le produit par la tension nominale donne une estimation de l'énergie nominale.

### Q1

> [!INDICATION]
> Relevez les deux comparaisons de distance de la figure 5 et les usages possibles de la liaison. Cherchez un effet concret sur les usagers, un effet sur les parcours motorisés et un effet sur l'activité locale.

#### Solution

Le service relie la rive française et la rive allemande en trois minutes de traversée. Le dossier annonce une capacité allant jusqu'à 70 personnes, 25 vélos et 6 véhicules légers.

Avec le bac, le trajet de Seltz à Plittersdorf passe de 16 km à 4,1 km, soit **11,9 km de moins**. De Seltz à Rastatt, il passe de 18 km à 9,3 km, soit **8,7 km de moins**.

- **Intérêt social.** Le franchissement facilite les déplacements transfrontaliers du quotidien et l'accès aux loisirs. L'embarquement des vélos permet aussi de poursuivre le trajet à bicyclette sur l'autre rive.
- **Intérêt environnemental.** Les distances réduites limitent les kilomètres routiers pour les véhicules embarqués. Elles peuvent diminuer la consommation de carburant et les émissions associées à ces déplacements.
- **Intérêt économique.** La liaison facilite l'accès à la zone d'emploi et de commerce de Rastatt et aux activités touristiques des deux rives. Les distances économisées peuvent réduire le coût du trajet.

> [!METHODE]
> Pour une question sur les trois dimensions du développement durable, appuyez chaque argument sur un fait du dossier. Le type d'usagers, un écart de distance et une activité locale fournissent ici trois points d'appui.

### Q2

> [!INDICATION]
> Repérez ce qui exerce l'effort sur la coque. Expliquez ensuite le rôle de l'orientation du bac et celui du câble.

#### Solution

**L'énergie cinétique de l'eau en mouvement est la source d'énergie de la propulsion.** La coque est orientée avec un angle d'incidence par rapport au courant. La pression de l'eau sur la coque et les safrans crée une force dont une composante latérale entraîne le bac vers l'autre rive. Le câble de retenue empêche la dérive vers l'aval. À son extrémité, le système de poulies se déplace le long de la traille pendant la traversée.

La traversée utilise ainsi une énergie disponible sur place. Elle économise le carburant consommé par une propulsion Diesel et évite les émissions directes de gaz d'échappement de cette motorisation. Les roues à aubes et les panneaux photovoltaïques servent à produire de l'électricité pour les équipements.

> [!METHODE]
> Sur le schéma d'application des forces du DTR4, repérez la traînée dans le sens du courant et la portance latérale perpendiculaire au courant. La seconde composante explique le déplacement d'une rive à l'autre.

### Q3

> [!INDICATION]
> Cherchez le cartouche « batterie service » sur la figure 6. Identifiez la tension et la capacité qui figurent dans ce même cartouche.

> [!INDICATION]
> Utilisez les unités pour retrouver l'opération qui permet de passer d'une tension en volts et d'une capacité en ampères-heures à une énergie en wattheures.

#### Solution

Le synoptique du DTR1 donne **une tension nominale de 24 V** et une capacité de **600 A·h** pour la batterie de service. Le bloc de 160 A·h correspond à la batterie électronique.

Pour l'énergie nominale, on multiplie la tension $U$ par la capacité $Q$. Comme le volt multiplié par l'ampère donne le watt, le résultat s'exprime en wattheures.

$$
W_{\mathrm{nom}} = UQ
$$

$$
W_{\mathrm{nom}} = 24\times 600\,\mathrm{W}\cdot\mathrm{h}
$$

$$
\boxed{W_{\mathrm{nom}} = 14\,400\,\mathrm{W}\cdot\mathrm{h}}
$$

La valeur nominale obtenue est de 14,4 kW·h. La Q4 impose ensuite 12 kW·h comme donnée de calcul.

### Q4

> [!INDICATION]
> Reprenez l'énergie fixée au début de la Q4. Isolez la durée dans la relation entre énergie et puissance et vérifiez le résultat par les unités.

#### Solution

Dans le scénario de nuit en hiver, la batterie seule fournit 12 kW·h et les appareils consomment une puissance supposée constante de 2,36 kW.

$$
t_{\mathrm{aut}} = \frac{W_{\mathrm{BS}}}{P_{\mathrm{cons}}}
$$

$$
t_{\mathrm{aut}} = \frac{12}{2{,}36}\,\mathrm{h}
$$

$$
t_{\mathrm{aut}} \approx 5{,}08\,\mathrm{h}
$$

La partie décimale de la durée représente environ cinq minutes. **L'autonomie de la batterie seule est d'environ 5 h 05 min.**

> [!PIEGE]
> Pour convertir une durée décimale, multipliez sa partie fractionnaire par 60. Une fraction de $0{,}08\,\mathrm{h}$ représente environ cinq minutes.

### Q5

> [!INDICATION]
> Dans le tableau 1, partez de la colonne correspondant à la vitesse du courant. Cherchez en bas la ligne relative à l'ensemble des roues.

#### Solution

Dans le DTR2, à la colonne $1{,}85\,\mathrm{m}\cdot\mathrm{s}^{-1}$ de la ligne « Vitesse courant », la ligne « Puissance » donne 253 W pour une roue. La dernière ligne « Puissance sur 2 roues » donne le total demandé.

$$
\boxed{P_{\text{deux roues}} = 506\,\mathrm{W}}
$$

La Q6 fixe une puissance de 500 W pour son bilan journalier.

### Q6

> [!INDICATION]
> Comptez les traversées simples réalisées sur la journée et additionnez les durées pendant lesquelles les roues tournent.

> [!INDICATION]
> Convertissez la durée en heures et la puissance en kilowatts avant de calculer l'énergie produite. Comparez ensuite cette énergie à la référence utilisée en Q4.

#### Solution

Les roues tournent pendant les traversées. À raison de deux trajets de trois minutes, 50 allers-retours totalisent 300 minutes de production.

$$
\boxed{t_{\mathrm{prod}} = 5\,\mathrm{h}}
$$

Avec les 500 W donnés, soit 0,500 kW, le calcul de l'énergie fournie s'écrit

$$
W_{\mathrm{RA}} = P_{\mathrm{RA}}t_{\mathrm{prod}}
$$

$$
W_{\mathrm{RA}} = 0{,}500\times 5\,\mathrm{kW}\cdot\mathrm{h}
$$

$$
\boxed{W_{\mathrm{RA}} = 2{,}5\,\mathrm{kW}\cdot\mathrm{h}}
$$

Ces 2,5 kW·h représentent environ 21 % des 12 kW·h pris pour référence en Q4. **La production des roues réduit l'énergie que la batterie doit fournir aux appareils pendant les traversées.** Au régime de 2,36 kW, la production journalière représente environ 1 h 04 min de consommation. Cette durée est un équivalent énergétique calculé pour les 100 traversées prévues.

> [!PIEGE]
> Les 500 W concernent les deux roues ensemble. Additionnez les durées de traversée, puisque les roues s'arrêtent à quai.

## Partie relative à l'enseignement spécifique

On estime l'effort du courant, on le compare à la référence du dossier et on vérifie la section nécessaire du câble. La dernière question revient au bilan électrique.

**Rappel de cours.** À surface et coefficient de traînée fixés, l'effort de traînée varie comme le carré de la vitesse. Pour un câble en traction, la contrainte est l'effort divisé par la section. La section minimale s'obtient lorsque la contrainte atteint la valeur admissible.

### Q7

> [!INDICATION]
> Sur l'abaque du DTR3, repérez le point à $25^\circ$ placé sur la courbe épaisse. Identifiez l'axe du coefficient demandé avant de projeter ce point.

#### Solution

On projette le point $25^\circ$ de la courbe épaisse sur l'axe du bas, gradué en $C_t$. Le zéro est à droite. L'axe vertical porte le coefficient $C_p$.

$$
\boxed{C_t \approx 0{,}40}
$$

Le coefficient est sans unité et la précision est celle de la lecture de l'abaque.

### Q8

> [!INDICATION]
> Introduisez le coefficient relevé en Q7 dans la formule du DTR4. Vérifiez quelles grandeurs sont déjà exprimées en unités du Système international.

> [!INDICATION]
> Dans le DTR5, recherchez la colonne par la ligne des vitesses en mètres par seconde, puis lisez l'effort total. Prenez cette valeur comme référence pour exprimer l'écart relatif.

#### Solution

Le DTR4 donne la relation suivante.

$$
F_t = \frac{1}{2}\rho S C_t V^2
$$

On utilise la masse volumique de l'eau de $1\,000\,\mathrm{kg}\cdot\mathrm{m}^{-3}$, la surface frontale de $2{,}59\,\mathrm{m}^2$ et la vitesse du courant de $2{,}6\,\mathrm{m}\cdot\mathrm{s}^{-1}$. Le produit de la masse volumique, de la surface et du carré de la vitesse s'exprime en newtons.

$$
F_t \approx \frac{1}{2}\times 1\,000\times 2{,}59\times 0{,}40\times (2{,}6)^2\,\mathrm{N}
$$

$$
\boxed{F_t \approx 3\,500\,\mathrm{N}}
$$

Dans le tableau 2 du DTR5, la colonne de $2{,}6\,\mathrm{m}\cdot\mathrm{s}^{-1}$ donne **$Ra_{\mathrm{TOTAL}} = 3\,814\,\mathrm{N}$** sur la ligne de résistance totale. La traînée calculée est inférieure d'environ 310 N. Rapporté à la valeur du tableau, l'écart s'écrit

$$
\varepsilon = \frac{\lvert Ra_{\mathrm{TOTAL}} - F_t\rvert}{Ra_{\mathrm{TOTAL}}}
$$

$$
\varepsilon \approx 8{,}2\,\%
$$

Les deux évaluations donnent une force de quelques kilonewtons. Pour le dimensionnement du câble, la Q9 utilise la valeur imposée de 3 900 N.

### Q9

> [!INDICATION]
> Identifiez l'action qui tend le câble. À partir de la limite élastique et du coefficient de sécurité, calculez la contrainte maximale de calcul.

> [!INDICATION]
> Écrivez une inégalité sur la section à partir de la contrainte admissible. Exprimez ensuite la section en fonction du diamètre et vérifiez le diamètre disponible immédiatement au-dessus du minimum calculé.

#### Solution

Le courant tend à entraîner le bac vers l'aval. Le câble de retenue reprend cet effort en **traction**. La résistance pratique est la limite élastique divisée par le coefficient de sécurité. On utilise la limite élastique de 180 MPa et le coefficient 5 donnés dans la question.

$$
R_{pe} = \frac{R_e}{s}
$$

$$
\boxed{R_{pe} = 36\,\mathrm{MPa}}
$$

Si $S_c$ désigne la section du câble, sa contrainte vaut $F/S_c$. La condition de résistance est

$$
\frac{F}{S_c} \le R_{pe}
$$

L'effort est en newtons et un mégapascal vaut un newton par millimètre carré. La division par $R_{pe}$ donne donc une section en millimètres carrés.

$$
S_{\min} = \frac{F}{R_{pe}}
$$

$$
S_{\min} = \frac{3\,900}{36}\,\mathrm{mm}^{2}
$$

$$
\boxed{S_{\min} \approx 108{,}3\,\mathrm{mm}^{2}}
$$

Pour relier cette section au diamètre, le modèle de l'épreuve assimile la section à un disque.

$$
S_c = \frac{\pi d^2}{4}
$$

$$
d_{\min} = \sqrt{\frac{4S_{\min}}{\pi}}
$$

$$
\boxed{d_{\min} \approx 11{,}74\,\mathrm{mm}}
$$

Le tableau 3 du DTR6 propose notamment les diamètres 11 mm et 12 mm. Le 11 mm donnerait environ 41,0 MPa, au-dessus de la résistance pratique. Le 12 mm donne environ 34,5 MPa, au-dessous de 36 MPa. **Le premier diamètre admissible est 12 mm, correspondant à la référence PGE180.**

> [!METHODE]
> Un dimensionnement donne ici une borne inférieure. Choisissez le plus petit diamètre normalisé ou disponible au moins égal à la valeur calculée, puis recalculez la contrainte avec cette dimension.

### Q10

> [!INDICATION]
> Revenez aux besoins du bac. Quel apport assure le déplacement et quels dispositifs alimentent les appareils ? Comparez la puissance fournie et la puissance demandée dans le cas de nuit en hiver.

#### Solution

**Le courant assure la propulsion pendant la traversée.** Les panneaux photovoltaïques et les roues à aubes participent à l'alimentation électrique selon l'ensoleillement et la durée de fonctionnement des roues. Les batteries fournissent le complément.

Dans le cas défavorable de nuit en hiver, le chauffage contribue fortement à la consommation de 2,36 kW. Sans apport solaire, les roues fournissent 0,500 kW en traversée dans les conditions de la Q6. La batterie fournit la différence entre la puissance demandée et la puissance produite à bord.

$$
P_{\mathrm{batt}} = P_{\mathrm{cons}} - P_{\mathrm{RA}}
$$

$$
P_{\mathrm{batt}} = 1{,}86\,\mathrm{kW}
$$

L'apport des roues ralentit donc la décharge pendant la traversée. À quai, la production des roues s'arrête et le DTR1 prévoit une recharge par câble ou induction. **L'autonomie électrique dépend de la consommation, de la durée des traversées et de l'ensoleillement. Un complément de charge à quai peut être nécessaire en hiver.**

## Bilan

- Pour un bilan électrique, exprimez l'énergie et la puissance avec des préfixes compatibles. Calculez l'autonomie sur la puissance consommée de référence et l'énergie des roues sur leur durée effective de production.
- Pour une lecture d'abaque ou de tableau, identifiez la grandeur recherchée, son axe ou sa ligne et l'unité d'entrée. En Q8, le calcul et le tableau donnent des valeurs proches qui peuvent être comparées avant d'utiliser l'effort imposé pour Q9.
- Pour dimensionner un câble en traction, calculez la contrainte admissible, puis une section et un diamètre minimaux. La vérification au diamètre du catalogue confirme le choix de 12 mm.

# Bac technologique STI2D — Bac STI2D 2024 ITEC - Nouvelle-Calédonie - Radiateur Q-RAD 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6af3824d685031b69678007019e6e27e14a8b943#diff-3fb72ab77a004acb0f92807ecc8f863571963599c94f59a955a0d02484b28ce3) |

## Présentation du sujet

L’épreuve dure 4 heures. La partie commune (12 points, 2 h 30 conseillées) étudie le radiateur numérique Q.RAD, qui récupère la chaleur issue de calculs informatiques. La partie spécifique ITEC (8 points, 1 h 30 conseillée) porte sur un drone de surveillance d’intérieur. Les deux parties sont indépendantes et se rendent sur des copies séparées avec les documents réponses.

## Partie commune — Le radiateur numérique Q.RAD, une solution de chauffage innovante

## Partie 1 — Quelle est l’innovation apportée par le système Q.RAD ?

### Q1.1
#### Solution

- **Pilier environnemental** — La chaleur dégagée par les processeurs sert au chauffage du logement. Pour les calculs déportés, ce réemploi réduit à la fois les besoins de refroidissement en centre de données et les besoins d’un chauffage séparé.
- **Pilier économique** — Carnot Computing vend du temps de calcul. Le DT1.1 indique un tarif de 0,25 € par heure, inférieur à celui des centres de données dans le cadre de l’étude. Les occupants bénéficient du remboursement de la consommation électrique du Q.RAD.
- **Pilier social** — Les occupants disposent d’une chaleur douce et silencieuse et peuvent régler le chauffage au moyen d’un écran tactile ou de l’application.

### Q1.2
#### Solution

Dans le DR1.1, la ligne « Puissance » compare la puissance de chauffe disponible. Le bilan énergétique porte sur la fourniture conjointe du chauffage et du calcul.

| Critère du DR1.1 | Radiateur numérique | Radiateur basse consommation |
| --- | --- | --- |
| Puissance maximale de chauffe | − (500 W) | + (1 500 W) |
| Chaleur douce | = | = |
| Pilotage à distance | = (application dédiée) | = (option fréquente, DT1.2) |
| Surface de chauffage moyenne | + (20,5 m², milieu de la plage 14 à 27 m²) | − (17 m², milieu de la plage 15 à 19 m²) |
| Économies d’énergie pour le chauffage et le calcul | + (chaleur de calcul réemployée) | − (chauffage séparé du calcul) |
| Prix d’achat | − (4 000 €) | + (400 à 2 000 €) |

**Pour l’occupant, le Q.RAD offre une plage de surface annoncée plus étendue et une consommation électrique remboursée.** La comparaison des kWh consommés dans une même pièce demanderait des durées de marche ou des relevés dans les mêmes conditions.

### Q1.3
#### Solution

Dans le DR1.2, **Convertir** est assuré par **les processeurs des cartes mères**, qui dégagent de la chaleur en exécutant les calculs. **Transmettre** est assuré par **le dissipateur thermique**, qui évacue cette chaleur vers la pièce.

### Q1.4
#### Solution

| Flèche du DR1.2 | Nature du flux de puissance |
| --- | --- |
| Réseau électrique → Alimenter | Électrique |
| Alimenter → Distribuer | Électrique |
| Distribuer → Convertir | Électrique |
| Convertir → Transmettre | Thermique |

La puissance transmise par le dissipateur au local est également **thermique**.

### Q1.5
#### Solution

Le Q.RAD utilise les processeurs à la fois comme unités de calcul et comme sources de chaleur. Le calcul vendu aux clients finance le chauffage dont bénéficie l’occupant. Cette association de deux usages dans un seul système constitue **une innovation de rupture pour le produit de chauffage**.

## Partie 2 — Quelle est l’optimisation technico-économique de la solution Q.RAD ?

### Q2.1
#### Solution

Le bloc « Conduction 1 » du Mur 2 (DT1.5) utilise les paramètres suivants.

| Champ du modèle | Paramètre du Mur 2 |
| --- | --- |
| Surface | `long_mur*haut_mur` |
| Épaisseur | `larg_beton` |
| Conductivité thermique | `coef_cond_beton` |

### Q2.2
#### Solution

La surface est le produit de la largeur de la fenêtre, 1,70 m, par sa hauteur, 1,10 m.

$$S = L_\mathrm{f}\,h_\mathrm{f}$$

$$\boxed{S = 1{,}87\ \mathrm{m^2}}$$

L’épaisseur à renseigner pour cette conduction à travers une vitre vaut **0,04 m**. Le champ de conductivité du DR1.3 porte déjà `coef_cond`.

### Q2.3
#### Solution

Dans le DT1.7, **la température intérieure reste proche de la consigne tracée**, voisine de 19 °C. Elle lui est légèrement inférieure une grande partie de la journée et la dépasse un peu au milieu de l’après-midi. Elle varie entre 18 et 19,5 °C environ. Les 19,5 °C souhaités par l’occupant ne sont donc pas maintenus toute la journée.

La température extérieure varie davantage. Elle descend vers 3 à 4 °C au petit matin et avoisine 19,5 °C au maximum, moment où les courbes intérieure et extérieure se rejoignent presque.

Pour la conduction dans une vitre, la puissance thermique transférée en valeur absolue, à écart de température $|\Delta\theta|$ fixé entre ses faces, s’écrit avec la conductivité $\lambda$, la surface $S$ et l’épaisseur $e$.

$$|\Phi| = \frac{\lambda S}{e}\,|\Delta\theta|$$

| Paramètre du DR1.3 | Sens | Justification |
| --- | --- | --- |
| Conductivité thermique | **−** | Une conductivité plus faible réduit le transfert de chaleur. |
| Épaisseur | **+** | Une vitre plus épaisse augmente la résistance à la conduction. |
| Surface | **−** | Une surface vitrée plus petite réduit le flux thermique associé. |

### Q2.4
#### Solution

Après lecture de $\theta_a$ et de $\theta_c$, le DR1.4 calcule leur écart.

$$\varepsilon = \theta_c-\theta_a$$

| Test effectué si les précédents ont donné « non » | Affectation à la fréquence d’utilisation |
| --- | --- |
| $\varepsilon > 2\,^\circ\mathrm{C}$ | $F_u = 1\,F_\mathrm{max}$ |
| $\varepsilon > 1\,^\circ\mathrm{C}$ | $F_u = 0{,}80\,F_\mathrm{max}$ |
| $\varepsilon > 0{,}5\,^\circ\mathrm{C}$ | $F_u = 0{,}60\,F_\mathrm{max}$ |
| Dernière branche « non » | $F_u = 0{,}40\,F_\mathrm{max}$ |

La dernière branche du DR1.4 couvre tout écart inférieur ou égal à 0,5 °C, y compris une température ambiante supérieure à la consigne. Elle fixe ainsi le traitement des faibles écarts positifs, que la dernière ligne du tableau de l’énoncé laisse indéterminé.

### Q2.5
#### Solution

On lit les deux températures aux heures du DR1.5. La différence « désirée moins ambiante » fixe la fréquence par la règle de Q2.4. Les valeurs ambiantes lues sur la courbe sont approchées.

| Heure | Température désirée (°C) | Température ambiante (°C) | Écart (°C) | Fréquence |
| --- | ---: | ---: | ---: | ---: |
| 6 h 15 | 16,5 | 16,3 | 0,2 | 40 % |
| 6 h 45 | 19,5 | 16,3 | 3,2 | 100 % |
| 7 h 15 | 19,5 | 17,2 | 2,3 | 100 % |
| 7 h 45 | 19,5 | 18,6 | 0,9 | 60 % |
| 8 h | 19,5 | 19,0 | 0,5 | 40 % |
| 8 h 30 | 19,5 | 19,5 | 0,0 | 40 % |
| 9 h | 16,5 | 19,7 | −3,2 | 40 % |
| 9 h 30 | 16,5 | 19,3 | −2,8 | 40 % |
| 10 h 30 | 16,5 | 17,5 | −1,0 | 40 % |

Entre les deux changements de consigne, les températures ambiantes de bascule sont 17,5 °C, 18,5 °C et 19,0 °C. Le chronogramme se trace en paliers horizontaux séparés par des sauts verticaux.

| Intervalle sur le DR1.5 | Palier |
| --- | ---: |
| De 6 h à 6 h 45 | 40 % |
| De 6 h 45 à environ 7 h 20 | 100 % |
| D’environ 7 h 20 à environ 7 h 43 | 80 % |
| D’environ 7 h 43 à environ 8 h | 60 % |
| D’environ 8 h à 11 h, dernière consigne prolongée | 40 % |

**La fréquence la plus utilisée est 40 % de la fréquence maximale.** La baisse de consigne à 9 h maintient le radiateur sur ce palier.

### Q2.6
#### Solution

À puissance moyenne $P$ pendant la durée $t$, l’énergie d’un radiateur s’obtient par la relation suivante.

$$E = Pt$$

Avec 0,425 kW pendant 5 000 h, on obtient la consommation suivante.

$$\boxed{E = 2\,125\ \mathrm{kWh}}$$

En utilisant les 10 kWh consommés par jour indiqués dans la question, le nombre de jours $N$ vaut le quotient de cette énergie par la consommation journalière $E_\mathrm{jour}$.

$$N = \frac{E}{E_\mathrm{jour}}$$

$$\boxed{N = 212{,}5\ \text{jours}}$$

Il faut donc **environ 213 jours** pour un radiateur.

### Q2.7
#### Solution

Seul le dernier octet identifie la machine, soit $2^8$ combinaisons. L’adresse **192.168.23.0** désigne le réseau et **192.168.23.255** est réservée à la diffusion. Le nombre maximal de machines adressables se calcule ainsi.

$$N_\mathrm{max} = 2^8-2$$

Il y a **254 adresses utilisables** de .1 à .254. Les **240 radiateurs sont adressables**.

Dans le DT1.8, l’adresse source est codée par `C0 A8 00 16`. Chaque octet comporte deux chiffres en base 16.

| Octet hexadécimal | Calcul en base 10 | Octet décimal |
| --- | --- | ---: |
| `C0` | $12\times16$ | 192 |
| `A8` | $10\times16+8$ | 168 |
| `00` | $0$ | 0 |
| `16` | $1\times16+6$ | 22 |

L’adresse source de la trame est **192.168.0.22**. La trame d’exemple et le réseau d’installation ont des troisièmes octets différents.

### Q2.8
#### Solution

Le champ de comptage énergétique sur quatre octets, après l’en-tête `07 04`, vaut **`00 00 07 62`** en hexadécimal. Le nombre d’impulsions $n$ se calcule en base 16.

$$n = 7\times16^2 + 6\times16 + 2$$

$$n = 1\,890$$

Avec $k$ le facteur de comptage de 300 impulsions par kWh, on calcule la consommation du nouveau relevé journalier.

$$E_\mathrm{nouvelle} = \frac{n}{k}$$

$$\boxed{E_\mathrm{nouvelle} = 6{,}3\ \mathrm{kWh}\ \text{par jour}}$$

Le gain relatif se calcule par rapport aux 10 kWh par jour de départ.

$$g = \frac{E_\mathrm{initiale}-E_\mathrm{nouvelle}}{E_\mathrm{initiale}}$$

$$\boxed{g = 37\,\%}$$

### Q2.9
#### Solution

Sur le DT1.9, les deux critères se traduisent par une sélection **à gauche de 10 €/kg** et **au niveau ou au-dessus de 100 W·m⁻¹·°C⁻¹**. Les trois familles attendues, identifiables par recoupement des étiquettes du DT1.9 avec le tableau DT1.10, sont **les alliages d’aluminium, de magnésium et de cuivre**. Les limites graphiques des domaines, notamment près de 10 €/kg, restent illisibles sur le document disponible.

### Q2.10
#### Solution

Pour le volume imposé $V$ de 2,5 dm³, la masse $m$ dépend de la masse volumique $\rho$. L’empreinte $I_c$ se calcule ensuite avec le facteur d’émission massique $f_c$ du DT1.10.

$$m = \rho V$$

$$I_c = m f_c$$

| Alliage | Masse volumique (kg/dm³) | Facteur (kg CO₂/kg) | Masse (kg) | Empreinte (kg CO₂) |
| --- | ---: | ---: | ---: | ---: |
| Aluminium | 2,7 | 12,5 | 6,75 | 84,4 |
| Magnésium | 1,8 | 23,5 | 4,50 | 105,8 |
| Cuivre | 8,9 | 5,3 | 22,25 | 117,9 |

**L’alliage d’aluminium minimise l’empreinte carbone du dissipateur**, sur la base du volume donné et de l’indicateur du DT1.10.

### Q2.11
#### Solution

Dans un **logement neuf bien isolé**, la demande de chauffage est plus faible. Les 500 W du Q.RAD ont davantage de chances de couvrir le besoin de la pièce, et la dépense électrique de chauffage baisse. La régulation sollicite toutefois moins souvent les fréquences élevées, ce qui réduit le débit de calcul disponible pour l’exploitant.

Dans un **logement ancien plus déperditif**, la chaleur récupérée rend davantage de service et les processeurs peuvent fonctionner plus souvent à fréquence élevée. Il faut comparer les déperditions de la pièce à la puissance du Q.RAD pour déterminer si un appoint ou une isolation complémentaire est nécessaire.

Le Q.RAD peut aussi équiper **des bureaux, des établissements scolaires ou des bibliothèques** disposant d’une connexion réseau et d’un besoin de chauffage.

## Partie spécifique — Innovation technologique et éco-conception du drone de surveillance d’intérieur

## Partie A — Comment se comporte le drone en vol stationnaire ?

### QA.1
#### Solution

La **caméra embarquée** filme en vol et la transmission **Wi-Fi** permet de communiquer les vidéos. Les rondes paramétrables et le déclenchement automatique en cas d’intrusion répondent au besoin de surveiller plusieurs pièces. Le DTS2.1 indique une vidéo en 720p à 60 images par seconde.

La **cage de protection** limite le risque de contact avec les hélices. Le lidar contribue à la détection des obstacles et le DTS2.2 prévoit un déplacement à faible vitesse. La connexion protégée par mot de passe est une exigence de sécurisation de l’accès aux images.

### QA.2
#### Solution

Sur le DRS2.1, les stators sont solidaires de la base $D$. Chacun des ensembles hélice-rotor est en **liaison pivot avec la base**, suivant un axe vertical passant par le centre de son moteur et parallèle à $Oy$.

Sur chacun des quatre cylindres déjà dessinés, tracer l’axe du rotor et marquer les deux arrêts axiaux par un trait transversal de chaque côté du cylindre, comme sur le symbole de pivot du DTS2.3. Indiquer le sens de rotation par une flèche courbe en prenant pour référence la flèche du DRS2.1.

| Ensemble | Emplacement en projection sur le plan horizontal | Sens de rotation indiqué |
| --- | --- | --- |
| H1 | Côté $x$ négatif, $z$ positif | Positif |
| H2 | Côté $x$ négatif, $z$ négatif | Négatif |
| H3 | Côté $x$ positif, $z$ négatif | Positif |
| H4 | Côté $x$ positif, $z$ positif | Négatif |

La masse indiquée par le DTS2.1 pour le drone est de 550 g, soit 0,550 kg. On calcule son poids avec $g$ de 9,81 m·s⁻².

$$P = mg$$

$$\boxed{P \simeq 5{,}40\ \mathrm{N}}$$

Le DRS2.1 ne repère pas le centre de gravité $G$. Avec les cotes du DTS2.4, on le place dans le plan $(Oxy)$, à 9 mm vers les $x$ négatifs et à 18 mm vers le bas à partir de $O$.

Sur le schéma, tracer **depuis le centre de gravité $G$** une flèche verticale dirigée vers le bas, dans le sens opposé à $\vec{y}$.

$$\vec{P} = -mg\,\vec{y}$$

### QA.3
#### Solution

La surface $S$ d’une pale est de 259,94 mm² sur le DTS2.4, soit $2{,}5994\times10^{-4}\ \mathrm{m^2}$. La poussée $F_p$ d’une pale se calcule avec la masse volumique de l’air $\rho$ de 1,225 kg·m⁻³, le coefficient $C_p$ de 0,8 et la vitesse $V$ de 80 m·s⁻¹.

$$F_p = \frac{1}{2}\rho C_p S V^2$$

$$F_p \simeq 0{,}815\ \mathrm{N}$$

Les deux pales contribuent à la poussée d’une hélice.

$$F_\mathrm{h} = 2F_p$$

$$\boxed{F_\mathrm{h} \simeq 1{,}63\ \mathrm{N}}$$

### QA.4
#### Solution

Les quatre hélices fournissent ensemble une poussée verticale ascendante de norme $F_\mathrm{tot}$.

$$F_\mathrm{tot} = 4F_\mathrm{h}$$

$$\boxed{F_\mathrm{tot} \simeq 6{,}52\ \mathrm{N}}$$

Le poids vaut environ 5,40 N. La résultante verticale est dirigée vers le haut et sa norme est d’environ 1,13 N. **Le drone accélère vers le haut, donc s’élève s’il part du repos.**

### QA.5
#### Solution

Les relations données, avec des coefficients arrondis au dixième, fixent les poussées totales aux points $A$ et $B$. Chaque poussée de paire est partagée également entre ses deux hélices dans le modèle symétrique suivant $z$.

| Point et ensembles | Poussée totale de la paire | Poussée par hélice |
| --- | --- | --- |
| $A$ (H1 et H2) | $0{,}6\,mg$, soit 3,24 N | **1,62 N** pour H1 et pour H2 |
| $B$ (H3 et H4) | $0{,}4\,mg$, soit 2,16 N | **1,08 N** pour H3 et pour H4 |

Le déplacement de $G$ vers $A$ raccourcit le bras de levier de la poussée en $A$ par rapport à $G$. **La poussée en $A$ doit donc être plus forte** pour équilibrer les moments.

## Partie B — Mise en mouvement du drone

### QB.1
#### Solution

Le drone part du repos avec une accélération de 0,1 m·s⁻² pendant 2 s. En notant $\Delta t_1$ la durée de la première phase, on obtient les résultats suivants.

$$v_1 = a_1\Delta t_1$$

$$\boxed{v_1 = 0{,}20\ \mathrm{m\,s^{-1}}}$$

$$d_1 = \frac{1}{2}a_1(\Delta t_1)^2$$

$$\boxed{d_1 = 0{,}20\ \mathrm{m}}$$

Sur la phase suivante, 1 m en 5 s donne le même résultat pour la vitesse.

$$v_2 = \frac{d_2}{\Delta t_2}$$

$$\boxed{v_2 = 0{,}20\ \mathrm{m\,s^{-1}}}$$

À vitesse constante, **l’accélération est nulle**.

### QB.2
#### Solution

Les durées successives de 2 s, 5 s et 0,5 s placent les transitions à **2 s**, **7 s** et **7,5 s**. La variation de vitesse sur la dernière phase, avec l’axe vertical orienté vers le haut, est la suivante.

$$\Delta v = a_3\Delta t_3$$

Avec une accélération de −0,40 m·s⁻² pendant 0,5 s, la variation vaut −0,20 m·s⁻¹ et ramène la vitesse à zéro.

| Intervalle sur le DRS2.2 | Tracé de la vitesse (m·s⁻¹) | Palier d’accélération (m·s⁻²) |
| --- | --- | ---: |
| 0 à 2 s | Segment de 0 à 0,20 | +0,10 |
| 2 à 7 s | Palier à 0,20 | 0 |
| 7 à 7,5 s | Segment de 0,20 à 0 | −0,40 |
| Après 7,5 s, à altitude stable | Palier à 0 | 0 |

### QB.3
#### Solution

| Fonction du DRS2.3 | Composant | Rendement | Flux en sortie |
| --- | --- | ---: | --- |
| Alimenter | Batterie LiPo | 0,85 | Puissance électrique |
| Distribuer | Variateur de la carte mère | 0,90 | Puissance électrique commandée |
| Convertir | Moteurs | 0,80 | Puissance mécanique de rotation |
| Transmettre | Hélices | 0,75 | Puissance mécanique communiquée à l’air pour créer la poussée |

À l’entrée de la batterie, l’énergie est **chimique**. Les rendements des quatre fonctions successives se multiplient.

$$\eta_\mathrm{global} = \eta_\mathrm{bat}\eta_\mathrm{var}\eta_\mathrm{mot}\eta_\mathrm{h}$$

$$\boxed{\eta_\mathrm{global} = 45{,}9\,\%}$$

**Moins de la moitié de la puissance d’entrée est utile à la propulsion** dans le modèle. Les quatre couples moteur-hélice fonctionnent en parallèle avec les mêmes rendements.

## Partie C — Optimisation du choix des matériaux

### QC.1
#### Solution

En haut des échelles du DTS2.5, on lit une contrainte maximale de von Mises de $1{,}032\times10^7\ \mathrm{Pa}$ et un déplacement maximal résultant de $5{,}187\times10^{-1}\ \mathrm{mm}$.

$$\boxed{\sigma_\mathrm{max} = 10{,}32\ \mathrm{MPa}}$$

$$\boxed{u_\mathrm{max} = 0{,}5187\ \mathrm{mm}}$$

La cote entre la grille et la fixation des hélices sur la coupe A-A du DTS2.3 est de 5 mm. Le déplacement maximal laisse une marge d’environ 4,48 mm par rapport à cette cote. **Dans le cas de charge simulé, le déplacement reste compatible avec le jeu disponible.**

### QC.2
#### Solution

Le coefficient de sécurité $s$ vaut 3. La limite élastique $R_e$ du matériau doit donc être au moins égale à la contrainte maximale multipliée par ce coefficient.

$$R_e \ge s\,\sigma_\mathrm{max}$$

$$\boxed{R_e \ge 30{,}96\ \mathrm{MPa}}$$

Le volume de 132 185 mm³ vaut $1{,}32185\times10^{-4}\ \mathrm{m^3}$. Avec une masse admissible $m_\mathrm{max}$ de 0,14 kg, on obtient la borne suivante.

$$\rho_\mathrm{max} = \frac{m_\mathrm{max}}{V}$$

$$\boxed{\rho_\mathrm{max} \simeq 1{,}06\times10^3\ \mathrm{kg\,m^{-3}}}$$

Dans le DTS2.6, la zone admissible se situe à droite d’environ 31 MPa et en dessous d’environ 1 059 kg·m⁻³. **Un polymère** dont la nuance satisfait les deux seuils convient à la réalisation de la structure légère et de ses ailettes.

## Bilan

La valorisation de la chaleur de calcul permet au Q.RAD de remplir deux fonctions. Dans le cas étudié, le changement de fenêtre correspond à 6,3 kWh par jour, soit 37 % de moins que la référence. À volume égal, l’alliage d’aluminium minimise l’empreinte carbone du dissipateur parmi les trois familles étudiées.

Pour le drone, le poids est d’environ 5,40 N et la poussée totale atteint 6,52 N à la vitesse de pale étudiée. Le rendement modélisé de la chaîne de puissance est de 45,9 %. La grille conserve un jeu dans le cas simulé et le choix de sa matière combine une limite élastique minimale et une masse volumique maximale.

# Bac technologique STI2D — Bac STI2D 2026 - AC - Centre Hospitalier Sens - Métropole Réunion Mayotte 2026 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/922a1974bdb70b94029a6f913d1a97701bf6c886#diff-6d932d7014c8c50c20d24b3221c9d4eacfb02b09ad82756ac69e0b85c4d86cd6) |

## Présentation du sujet

L’épreuve d’ingénierie, innovation et développement durable dure 3 h 30. Elle porte sur l’hélistation aménagée en toiture de l’extension du centre hospitalier de Sens. La partie commune (14 points, 2 h 30 indicatives) étudie le bruit, le balisage, l’identification de l’hélicoptère et le système de serrage Hélilock. La partie spécifique Architecture et construction (6 points, 1 h indicative) vérifie le dimensionnement d’une poutre de la plateforme et celui du circuit de dégivrage. Les lectures de figures se réfèrent au PDF de l’épreuve.

## Partie 1 — Quelle trajectoire doit suivre l’hélicoptère pour limiter les nuisances sonores causées aux riverains ?

### Q1.1

#### Solution

- **Environnemental** — Le tri des déchets de chantier facilite leur valorisation.
- **Social** — L’accessibilité pour les usagers facilite l’accès aux soins.
- **Économique** — Des matériaux durables limitent les besoins de remplacement et les coûts associés.

### Q1.2

#### Solution

Le besoin est de **permettre le transfert rapide et sûr des patients en urgence vitale en accueillant les hélicoptères de secours**.

Dans le DR1, placer le **n° 2 « Accueillir les patients »** dans l’ovale supérieur gauche relié au patient, le **n° 1 « Assurer le service médical d’urgence »** dans l’ovale central et le **n° 3 « Assurer la sécurité »** dans l’ovale inférieur relié au personnel, à l’équipage et au bâtiment.

### Q1.3

#### Solution

La nuisance principale est **le bruit des rotors et des moteurs** au survol, à l’approche, à l’atterrissage et au décollage.

### Q1.4

#### Solution

| Trajectoire | Niveau sonore du DT1 | Effet du survol |
|---|---:|---|
| A | 81 dB | L’approche est dégagée mais le survol touche l’école et la maison de retraite, soit environ 330 personnes sensibles. |
| B | 79 dB | Le trajet est direct mais survole une zone résidentielle dense, soit environ 500 habitations, avec des nuisances possibles en soirée et la nuit. |
| C | 75 dB | Le trajet est un peu plus long et passe relativement près de l’école, mais survole surtout la zone commerciale et évite le survol direct des zones sensibles. |

**La trajectoire C est à retenir.** Son niveau sonore est le plus faible des trois et elle expose moins les habitations et les établissements sensibles. Elle est aussi alignée avec le vent dominant selon le DT1.

### Q1.5

#### Solution

À **65 dB**, le DT2 situe l’exposition dans la zone **« fatigue »**, sous la zone de haut risque indiquée à partir de 85 dB. Selon la durée et la répétition des survols, ce bruit peut gêner les activités, perturber le repos ou le sommeil et contribuer à la fatigue des riverains.

## Partie 2 — Comment la sécurité des usagers de la plateforme de l’héliport est assurée tout en réduisant son impact énergétique ?

### Q2.1

#### Solution

- **Projecteurs à LED** — Éclairer l’aire de prise de contact et d’envol pour que le pilote puisse apprécier l’état de la surface et repérer les obstacles ou les dépôts, en limitant l’éblouissement.
- **Balises périphériques** — Délimiter l’aire d’atterrissage et de décollage au moyen de feux verts fixes omnidirectionnels.

### Q2.2

#### Solution

Pour le rayon $r$ de $9{,}8\,\mathrm{m}$, le périmètre circulaire s’obtient par

$$
P = 2\pi r
$$

$$
P \approx 61{,}6\,\mathrm{m}
$$

Avec $N$ balises sur une boucle, il y a $N$ intervalles. On divise le périmètre par l’espacement maximal de $3\,\mathrm{m}$.

$$
\frac{P}{3\,\mathrm{m}} \approx 20{,}53
$$

L’arrondi à l’entier supérieur satisfait aussi le minimum absolu de 10 balises du DT3.

$$
\boxed{N_{\min} = 21}
$$

### Q2.3

#### Solution

En répartissant régulièrement les 26 balises en périphérie, leur espacement est

$$
d = \frac{P}{26}
$$

$$
d \approx 2{,}37\,\mathrm{m}
$$

L’espacement est inférieur à $3\,\mathrm{m}$ et les 6 projecteurs atteignent le minimum demandé. **L’installation possède les effectifs requis par le DT3, avec un espacement conforme si les balises sont régulièrement réparties.**

### Q2.4

#### Solution

La puissance totale absorbée à plein régime vaut

$$
P_{\mathrm{tot}} = 26P_{\mathrm{balise}} + 6P_{\mathrm{projecteur}}
$$

Chaque balise absorbe $10\,\mathrm{W}$ et chaque projecteur $45\,\mathrm{W}$. La puissance totale vaut donc $530\,\mathrm{W}$, soit $0{,}530\,\mathrm{kW}$.

Sur 365 nuits de 8 h, soit $2\,920\,\mathrm{h}$, l’énergie est le produit de la puissance par la durée de fonctionnement.

$$
E_{\mathrm{classique}} = P_{\mathrm{tot}}\,t_{\mathrm{classique}}
$$

$$
\boxed{E_{\mathrm{classique}} = 1\,547{,}6\,\mathrm{kWh}}
$$

### Q2.5

#### Solution

La puissance moyenne en service vaut $0{,}25P_{\mathrm{tot}}$, soit $0{,}1325\,\mathrm{kW}$. La durée annuelle est de $1\,095\,\mathrm{h}$ à raison de 3 h par nuit.

$$
E_{\text{piloté}} = 0{,}25P_{\mathrm{tot}}\,t_{\text{piloté}}
$$

$$
\boxed{E_{\text{piloté}} \approx 145{,}1\,\mathrm{kWh}}
$$

### Q2.6

#### Solution

L’énergie annuelle économisée est

$$
\Delta E = E_{\mathrm{classique}}-E_{\text{piloté}}
$$

$$
\Delta E \approx 1\,402{,}5\,\mathrm{kWh}
$$

Le gain annuel s’obtient en multipliant cette économie par le tarif $c$ de 0,20 € par kilowattheure.

$$
\text{Gain annuel} = c\,\Delta E
$$

**L’économie est de 280,50 € par an.**

### Q2.7

#### Solution

Les balises matérialisent le contour de l’aire et les projecteurs rendent visibles la surface et les obstacles. Le pilotage à distance rend l’éclairage disponible au moment des opérations et réduit à la fois la durée d’allumage et la puissance moyenne appelée. **La consommation annuelle baisse d’environ 91 % dans le scénario étudié.**

## Partie 3 — Comment identifier l’hélicoptère pour lui permettre d’accéder à l’hélistation en toute sécurité ?

### Q3.1

#### Solution

D’après le DT6, les oscillations les plus serrées ($29\,\mathrm{kHz}$) codent 0 et les plus espacées ($9\,\mathrm{kHz}$) codent 1. En lisant le DR2 de gauche à droite, on inscrit les bits suivants.

| Trame | Start | Données dans l’ordre de transmission, de $b_0$ à $b_7$ | Stop |
|---|---:|---|---:|
| Premier octet | 0 | **0 0 0 1 0 0 1 0** | 1 |
| Deuxième octet | 0 | **1 0 0 0 0 0 1 0** | 1 |

### Q3.2

#### Solution

Après retrait des bits de départ et d’arrêt, on écrit chaque octet du bit de poids fort $b_7$ au bit de poids faible $b_0$. Le DR3 reçoit **01001000** dans l’octet 1 et **01000001** dans l’octet 2.

### Q3.3

#### Solution

En regroupant les bits par quatre, **0100 1000** donne **48** en hexadécimal et **0100 0001** donne **41**. D’après le DT7, les codes hexadécimaux 48 et 41 représentent respectivement **H** et **A**. Le DR4 reçoit les chiffres **4 8 4 1** et l’immatriculation **F-HAGE**.

### Q3.4

#### Solution

Le préfixe F désigne la France et la série F-H du DT5 correspond aux aéronefs civils certifiés. **F-HAGE satisfait au critère de certification.** Le DT5 réserve toutefois l’héliport aux hélicoptères de la Sécurité civile ou de la Gendarmerie. L’immatriculation seule ne permet pas de vérifier cette appartenance, donc **l’autorisation d’atterrir reste à confirmer**.

## Partie 4 — La batterie du système Hélilock est-elle suffisamment dimensionnée ?

### Q4.1

#### Solution

Dans le sens du flux d’énergie, compléter les trois cases du DR5 par **Alimenter / Stocker**, **Distribuer**, puis **Convertir**. La fonction **Transmettre** est déjà indiquée en aval.

### Q4.2

#### Solution

| Fonction | Solution technique |
|---|---|
| Alimenter / Stocker | Batterie de 24 V |
| Distribuer | Carte de commande |
| Convertir | Moteur électrique |
| Transmettre | Système à vis trapézoïdale et écrou qui déplace les mors |

### Q4.3

#### Solution

| Flux dans le DR5 | Forme de l’énergie |
|---|---|
| Batterie vers carte de commande | **Électrique** |
| Carte de commande vers moteur, puissance $P_1$ | Électrique |
| Moteur vers vis–écrou, puissance $P_2$ | **Mécanique de rotation** |
| Vis–écrou vers mors, puissance $P_3$ | Mécanique de translation |

Les deux lignes en gras complètent les cases de Q4.3.

### Q4.4

#### Solution

On isole $\omega_2$ dans la relation du système vis–écrou.

$$
\omega_2 = \frac{2\pi v}{p}
$$

Pour $v=0{,}01\,\mathrm{m}\,\mathrm{s}^{-1}$ et $p=0{,}004\,\mathrm{m}$, on trouve

$$
\boxed{\omega_2 \approx 15{,}7\,\mathrm{rad}\,\mathrm{s}^{-1}}
$$

### Q4.5

#### Solution

La puissance mécanique fournie par le moteur est

$$
P_2 = C_2\omega_2
$$

Avec un couple de $7{,}3\,\mathrm{N}\,\mathrm{m}$ et la vitesse de Q4.4, on obtient

$$
\boxed{P_2 \approx 114{,}7\,\mathrm{W}}
$$

### Q4.6

#### Solution

Le rendement de la transmission est le rapport entre la puissance mécanique à sa sortie et celle à son entrée.

$$
\eta_3 = \frac{P_3}{P_2}
$$

En divisant $40\,\mathrm{W}$ par $114{,}7\,\mathrm{W}$, on obtient

$$
\boxed{\eta_3 \approx 0{,}35}
$$

### Q4.7

#### Solution

Les trois étages du DR5 sont en série. Leurs rendements se multiplient.

$$
\eta = \eta_1\eta_2\eta_3
$$

$$
\eta = 0{,}95\times 0{,}90\times 0{,}35
$$

**Le rendement global vaut environ 0,30, soit 30 %.**

### Q4.8

#### Solution

Pour le bilan qui utilise le rendement prescrit, les $60\,\mathrm{Wh}$ par cycle sont pris du côté utile.

$$
E_{\mathrm{20\,cycles}} = 20E_{\mathrm{cycle}}
$$

$$
E_{\mathrm{20\,cycles}} = 1\,200\,\mathrm{Wh}
$$

L’énergie à fournir à l’entrée de la chaîne est

$$
E_{\mathrm{bat}} = \frac{E_{\mathrm{20\,cycles}}}{\eta}
$$

$$
\boxed{E_{\mathrm{bat}} = 4\,000\,\mathrm{Wh}}
$$

### Q4.9

#### Solution

Avec $960\,\mathrm{Wh}$ par batterie, on divise l’énergie à fournir par la capacité d’une batterie et on arrondit à l’entier supérieur.

$$
N_{\min} = \left\lceil\frac{E_{\mathrm{bat}}}{960\,\mathrm{Wh}}\right\rceil
$$

$$
N_{\min} = 5
$$

Quatre batteries ne fourniraient que $3\,840\,\mathrm{Wh}$. Les six batteries installées totalisent $5\,760\,\mathrm{Wh}$. **Avec les 60 Wh comptés en sortie, cinq batteries suffisent, donc les six batteries permettent les 20 cycles demandés.**

Si les $60\,\mathrm{Wh}$ « consommés » par cycle désignent déjà l’énergie prélevée sur les batteries, les 20 cycles demandent $1\,200\,\mathrm{Wh}$ à la source. Dans cette lecture, $1\,200/960=1{,}25$ et le minimum est de deux batteries.

## Partie A — La structure métallique proposée est-elle correctement dimensionnée pour assurer la stabilité et la sécurité de l’hélistation ?

### QA.1

#### Solution

La charge permanente surfacique $g$ du platelage vaut $0{,}4\,\mathrm{kN}\,\mathrm{m}^{-2}$. Elle s’applique à la surface d’influence $S$ de $57\,\mathrm{m}^2$.

$$
G = gS
$$

$$
\boxed{G = 22{,}8\,\mathrm{kN}}
$$

### QA.2

#### Solution

La charge d’exploitation surfacique $q$ de $0{,}7\,\mathrm{kN}\,\mathrm{m}^{-2}$ s’applique à la même surface.

$$
Q = qS
$$

$$
\boxed{Q = 39{,}9\,\mathrm{kN}}
$$

### QA.3

#### Solution

Aux états limites de service, on additionne les charges permanentes, d’exploitation et de neige.

$$
P_{\mathrm{ELS}} = G+Q+S_{\mathrm{n}}
$$

$$
\boxed{P_{\mathrm{ELS}} = 119{,}7\,\mathrm{kN}}
$$

Pour une répartition uniforme sur la longueur totale $L_{\mathrm{B40}}$ de $18{,}80\,\mathrm{m}$, on obtient

$$
p_{\mathrm{ELS}} = \frac{P_{\mathrm{ELS}}}{L_{\mathrm{B40}}}
$$

$$
\boxed{p_{\mathrm{ELS}} \approx 6{,}37\,\mathrm{kN}\,\mathrm{m}^{-1}}
$$

### QA.4

#### Solution

**La poutre est hyperstatique.** D’après le DTS2, elle est continue, encastrée à gauche et portée par cinq appuis supplémentaires. L’encastrement suffit à immobiliser le solide dans le plan. Les autres appuis introduisent donc des réactions redondantes que les seules équations d’équilibre ne permettent pas de déterminer.

### QA.5

#### Solution

Dans le DTS3, la flèche de plus grande amplitude se trouve vers l’abscisse $9{,}043\,\mathrm{m}$, entre les appuis 3 et 4.

$$
\boxed{f_{\max} = 1{,}76\times10^{-3}\,\mathrm{m}}
$$

Sur le diagramme de flèche, l’écart entre les abscisses des appuis vaut $(12{,}6-5{,}44)\,\mathrm{m}$, soit $7{,}16\,\mathrm{m}$ avant arrondi. L’abscisse de l’appui 4 n’y est donnée qu’au dixième de mètre. On retient donc

$$
\boxed{L \approx 7{,}2\,\mathrm{m}}
$$

### QA.6

#### Solution

Pour le calcul, les cotes du DTS2 donnent $L=(12{,}63-5{,}44)\,\mathrm{m}$, soit $7{,}19\,\mathrm{m}$. L’exigence 6.3 du DTS4 limite la flèche de cette travée à

$$
f_{\mathrm{lim}} = \frac{L}{350}
$$

$$
f_{\mathrm{lim}} \approx 2{,}05\times10^{-2}\,\mathrm{m}
$$

La flèche de la simulation est de $1{,}76\,\mathrm{mm}$ pour une limite d’environ $20{,}5\,\mathrm{mm}$. **L’exigence sur la flèche est respectée.**

### QA.7

#### Solution

Le maximum en travée indiqué sur le diagramme de moment du DTS3 vaut

$$
M_{\max} = 4{,}265\times10^4\,\mathrm{N}\,\mathrm{m}
$$

Le sujet donne la relation de calcul de la contrainte.

$$
\sigma_{\max} = \frac{M_{\max}}{W_{\mathrm{pl},x}}
$$

Avec $W_{\mathrm{pl},x}=2{,}19\times10^{-3}\,\mathrm{m}^3$, on obtient

$$
\boxed{\sigma_{\max} \approx 19{,}5\,\mathrm{MPa}}
$$

### QA.8

#### Solution

Le coefficient de sécurité se calcule en divisant la limite d’élasticité de l’acier S275 par la contrainte calculée.

$$
s = \frac{R_{\mathrm{e}}}{\sigma_{\max}}
$$

$$
\boxed{s \approx 14{,}1}
$$

La contrainte en travée est inférieure à la limite d’élasticité de $275\,\mathrm{MPa}$ et la flèche satisfait le DTS4. **La poutre B40 est correctement dimensionnée au regard des vérifications demandées pour le cas de charge étudié.**

## Partie B — En quoi la mise en place d’un système de dégivrage de la piste permet la sécurité des usagers ?

### QB.1

#### Solution

On peut **intégrer des câbles chauffants électriques** au platelage pour le chauffer par effet Joule. Une régulation tenant compte de la température et de l’humidité commande la mise en chauffe lorsqu’il y a un risque de givrage.

### QB.2

#### Solution

L’exigence 6.4 du DTS4 indique une puissance surfacique $p_s$ de **$300\,\mathrm{W}\,\mathrm{m}^{-2}$** pour maintenir la surface à $3\,^\circ\mathrm{C}$. On multiplie cette valeur par l’aire $S$ de la plateforme.

$$
P = p_sS
$$

$$
P = 94\,500\,\mathrm{W}
$$

La puissance totale nécessaire est de **$94{,}5\,\mathrm{kW}$**.

### QB.3

#### Solution

Le régime d’eau à $60/40\,^\circ\mathrm{C}$ donne un écart $\Delta T$ de $20\,\mathrm{K}$. On isole le débit massique dans l’expression de la puissance thermique.

$$
q_m = \frac{P}{C_p\Delta T}
$$

Avec la puissance de $95\,000\,\mathrm{W}$ imposée pour la suite et $C_p=4\,185\,\mathrm{J}\,\mathrm{kg}^{-1}\,\mathrm{K}^{-1}$, on obtient

$$
\boxed{q_m \approx 1{,}135\,\mathrm{kg}\,\mathrm{s}^{-1}}
$$

### QB.4

#### Solution

On divise le débit massique par la masse volumique de l’eau.

$$
q_v = \frac{q_m}{\rho}
$$

Le débit vaut environ $1{,}135\times10^{-3}\,\mathrm{m}^3\,\mathrm{s}^{-1}$. On le multiplie par $3\,600$ pour exprimer le volume écoulé en une heure.

$$
\boxed{q_v \approx 4{,}09\,\mathrm{m}^3\,\mathrm{h}^{-1}}
$$

### QB.5

#### Solution

Le DTS4 (exigence 6.4.1) fixe la **hauteur manométrique totale à $2\,\mathrm{m}$**. Sur le DRS1, tracer la verticale à l’abscisse $4{,}09\,\mathrm{m}^3\,\mathrm{h}^{-1}$ et l’horizontale à l’ordonnée $2\,\mathrm{m}$, puis marquer leur intersection. Le point est dans la zone grise de fonctionnement. **La pompe MAGNA3 32-40, modèle D, peut donc fournir le débit demandé pour la hauteur requise.**

### QB.6

#### Solution

**Poser une isolation thermique continue sous le platelage chauffé**, avec un isolant adapté à une sous-face exposée à l’humidité. Cette isolation augmente la résistance thermique vers l’air sous la plateforme et réduit les pertes par le dessous.

### QB.7

#### Solution

Le maintien du platelage à $3\,^\circ\mathrm{C}$ limite la formation de givre et de verglas. **L’adhérence est préservée** pour l’hélicoptère au contact de la plateforme, ainsi que pour les équipes et les brancards lors des transferts de patients.

## Bilan

La trajectoire C minimise le niveau sonore du DT1 et évite le survol des secteurs les plus sensibles. Le balisage piloté économise environ 1 403 kWh par an. Le décodage FSK et ASCII donne F-HAGE. Les six batteries couvrent le besoin de 20 cycles étudié. La poutre B40 satisfait les contrôles de flèche et de contrainte en travée. Le dégivrage requiert 94,5 kW et la pompe proposée couvre le point de fonctionnement demandé.

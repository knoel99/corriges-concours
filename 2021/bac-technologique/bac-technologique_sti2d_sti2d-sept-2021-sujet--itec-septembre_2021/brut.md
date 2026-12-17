# Bac technologique STI2D — Innovation technologique et éco-conception (ITEC), septembre 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/e76d112f016a5f551632c50aedc727ebc3738993#diff-8242daf60fb725d720e2337151ae60f62475fa745812e6ef826da824435067f3) |

## Présentation du sujet

L’épreuve de quatre heures étudie une chaudière à granulés de bois. La partie commune, sur 12 points, compare les émissions des modes de chauffage, dimensionne un stockage saisonnier et règle la combustion. La partie spécifique ITEC, sur 8 points, porte sur le silo, l’écluse anti-retour et le convoyeur. Le candidat traite soit A, soit B, puis C et D dans les deux cas. Les deux choix sont corrigés ici.

## Partie commune · Partie 1 — Le chauffage au bois permet-il de réduire les émissions de gaz à effet de serre ?

### Q1.1

#### Solution

Le DT1 donne pour le **fioul** le facteur d’émission le plus élevé, soit **466 kg éq. CO₂ par MWh utile**.

### Q1.2

#### Solution

L’**électricité** est la source d’énergie la plus utilisée pour le chauffage des foyers français, avec **35,1 %** d’après le DT1.

### Q1.3

#### Solution

La contribution $c_i$ de chaque énergie est le produit de sa part $p_i$, exprimée en fraction, par son facteur d’émission $e_i$.

$$c_i=p_i e_i$$

| Énergie | Gaz | Électricité | Fioul | Bois (moyenne) |
| --- | ---: | ---: | ---: | ---: |
| Part des foyers | 28,6 % | 35,1 % | 15,4 % | 17,3 % |
| Facteur en kg éq. CO₂ par MWh utile | 222 | 180 | 466 | 37 |
| Contribution en kg éq. CO₂ par MWh utile selon la pondération demandée | 63,5 | 63,2 | 71,8 | 6,4 |

Le **fioul** a la plus forte contribution des quatre énergies comparées, avec **71,8 kg éq. CO₂ par MWh utile** selon cette pondération.

### Q1.4

#### Solution

Il faut remplacer le fioul par un **chauffage au bois**. Pour la même chaleur utile, le facteur moyen du bois vaut 37 kg éq. CO₂ par MWh, contre 466 pour le fioul d’après le DT1.

## Partie commune · Partie 2 — Quel est l’impact du chauffage au bois sur les émissions de particules fines ?

### Q2.1

#### Solution

Le diamètre des PM10 est inférieur à $10\,\mathrm{\mu m}$. Leur petite taille leur permet de pénétrer dans les voies respiratoires. Certaines contiennent des métaux lourds et des hydrocarbures cancérigènes. L’exposition augmente notamment les risques de cancer du poumon, d’accident cardiaque et d’accident vasculaire cérébral.

### Q2.2

#### Solution

En Île-de-France en 2010, le résidentiel représente 29 % des émissions totales de PM10 et le bois cause 80 % des émissions résidentielles.

$$p_{\mathrm{bois}}=p_{\text{résidentiel}}\,p_{\mathrm{bois}\mid\text{résidentiel}}$$

$$p_{\mathrm{bois}}=0{,}29\times0{,}80$$

$$\boxed{p_{\mathrm{bois}}=23{,}2\,\%}$$

La combustion de bois par les ménages représente **23,2 % du total**, une part légèrement inférieure aux **25 % du trafic routier**.

### Q2.3

#### Solution

Les foyers ouverts causent la moitié des émissions dues au chauffage au bois.

$$p_{\mathrm{ouvert}}=p_{\mathrm{bois}}\times0{,}50$$

$$\boxed{p_{\mathrm{ouvert}}=11{,}6\,\%}$$

### Q2.4

#### Solution

À chauffage comparable, les inserts à granulés émettent un huitième des particules des foyers ouverts. En prenant le total initial comme base, les nouveaux inserts émettraient donc **1,45 %** de cette base au lieu de **11,6 %**.

$$p_{\mathrm{inserts/base}}=\frac{p_{\mathrm{ouvert}}}{8}$$

$$p_{\mathrm{inserts/base}}=\frac{11{,}6\,\%}{8}$$

$$\boxed{\frac{T-T_{\mathrm{nouveau}}}{T}=10{,}15\,\%}$$

Ici, $T$ désigne le total initial. À autres émissions constantes, on passe de 100 à 89,85 sur cette base. Le total baisse donc d’environ **10,2 %**. Dans le nouveau total, les inserts de remplacement représentent environ **1,6 %** (1,45 rapporté à 89,85). L’ensemble du chauffage au bois représente alors environ **14,5 %** (13,05 rapporté à 89,85).

## Partie commune · Partie 3 — Comment évaluer la consommation annuelle en granulés ?

### Q3.1

#### Solution

D’après le DT2, le PCI vaut **9,97 kWh par litre** de fioul domestique et **4 600 kWh par tonne** de granulés de bois, soit **4,6 kWh par kilogramme**.

### Q3.2

#### Solution

L’ancienne chaudière fournit à l’habitation la fraction $\eta_{\mathrm{f}}$ de l’énergie libérée par le volume annuel $V_{\mathrm{f}}$ de fioul.

$$E_T=\eta_{\mathrm{f}}V_{\mathrm{f}}\,\mathrm{PCI}_{\mathrm{f}}$$

$$E_T=0{,}75\times1\,380\times9{,}97\ \mathrm{kWh}$$

$$\boxed{E_T\simeq1{,}03\times10^4\ \mathrm{kWh}}$$

### Q3.3

#### Solution

Le DT3 indique un rendement à charge partielle de **91 %**. Pour restituer la même énergie thermique, la masse de granulés doit vérifier $E_T=\eta_{\mathrm{g}}m_{\mathrm{g}}\,\mathrm{PCI}_{\mathrm{g}}$.

$$m_{\mathrm{g}}=\frac{E_T}{\eta_{\mathrm{g}}\,\mathrm{PCI}_{\mathrm{g}}}$$

$$m_{\mathrm{g}}=\frac{10\,318{,}95}{0{,}91\times4{,}6}\ \mathrm{kg}$$

$$\boxed{m_{\mathrm{g}}\simeq2{,}47\times10^3\ \mathrm{kg}}$$

### Q3.4

#### Solution

La masse volumique donnée par le DT4 vaut $600\,\mathrm{kg\,m^{-3}}$.

$$V_{\mathrm{g}}=\frac{m_{\mathrm{g}}}{\rho_{\mathrm{g}}}$$

$$V_{\mathrm{g}}\simeq\frac{2\,465}{600}\ \mathrm{m^3}$$

$$\boxed{V_{\mathrm{g}}\simeq4{,}11\ \mathrm{m^3}}$$

Le silo ECO200P du DT5 peut atteindre $4{,}6\,\mathrm{m^3}$, soit $2{,}76\,\mathrm{t}$ à cette masse volumique. **Le silo convient dans une configuration offrant au moins $4{,}11\,\mathrm{m^3}$.**

### Q3.5

#### Solution

À la dernière graduation du DT6, correspondant à 2019, on lit environ **1,66 million de tonnes produites** et **1,80 million de tonnes consommées**. L’écart est de l’ordre de **0,14 million de tonnes**. Les importations dépassent les exportations. Ce solde positif permet de compléter la production nationale.

### Q3.6

#### Solution

On rapporte la production française $M_{\mathrm{prod}}$ au besoin annuel $m_{\mathrm{foyer}}$ d’un foyer.

$$N=\frac{M_{\mathrm{prod}}}{m_{\mathrm{foyer}}}$$

$$N\simeq\frac{1{,}66\times10^6}{2{,}5}$$

$$\boxed{N\simeq6{,}6\times10^5\ \text{foyers}}$$

### Q3.7

#### Solution

- **Environnement.** Les granulés valorisent des résidus de bois et réduisent le recours au fioul. Le facteur d’émission moyen de la filière bois est plus faible que celui du fioul dans le DT1. Remplacer des foyers ouverts par des appareils à granulés réduit aussi les émissions de PM10.
- **Économie.** La fabrication et la distribution de granulés valorisent les résidus de l’industrie du bois et soutiennent une filière française. Les importations complètent la production lorsque la demande intérieure la dépasse.
- **Social.** La réduction des PM10 diminue l’exposition des habitants. L’approvisionnement automatisé et le silo dimensionné pour une saison limitent les opérations de manutention.

## Partie commune · Partie 4 — Comment optimiser le fonctionnement de la chaudière ?

### Q4.1

#### Solution

| Couleur | Traits à repasser sur le DR1 |
| --- | --- |
| **Bleu** | Consigne de température vers le tableau de commande, mesure de la sonde extérieure vers la carte gestion chauffage, mesure de la sonde d’eau de départ vers cette même carte. Suivre aussi la transmission des données de température sur l’eBUS reliant le tableau et les cartes. |
| **Vert** | Arrivée des granulés dans le stockage journalier, puis granulés bois → vis de dosage → vis anti-retour de flammes → chambre de combustion. |
| **Rouge** | Liaison « Chaleur » de la chambre de combustion vers l’échangeur. L’eau chauffée à la sortie de l’échangeur emporte cette énergie vers le circuit de chauffage. |

### Q4.2

#### Solution

Après 5 h, la consigne intérieure est de $20\,^\circ\mathrm{C}$. Sur le DT7, on prend l’ordonnée de la courbe correspondant à cette consigne pour $\theta_{\mathrm{ext}}=7\,^\circ\mathrm{C}$. La lecture est comprise entre 42 et $43\,^\circ\mathrm{C}$.

$$\boxed{\theta_{\mathrm{edc}}=43\,^\circ\mathrm{C}}$$

### Q4.3

#### Solution

Pour les 90 L d’eau contenus dans la chaudière (DT3), on a une masse de 90 kg. L’écart entre départ et retour vaut $20\,^\circ\mathrm{C}$.

$$Q_E=\rho_{\mathrm{eau}}V_{\mathrm{eau}}C(\theta_{\mathrm{edc}}-\theta_{\mathrm{retour}})$$

$$Q_E=90\times4\,185\times(43-23)\ \mathrm{J}$$

$$\boxed{Q_E\simeq7{,}53\times10^6\ \mathrm{J}}$$

### Q4.4

#### Solution

La montée en température doit durer 10 minutes, soit 600 s.

$$P_c=\frac{Q_E}{\Delta t}$$

$$P_c=\frac{7\,533\,000}{600}\ \mathrm{W}$$

$$\boxed{P_c\simeq12\,600\ \mathrm{W}}$$

### Q4.5

#### Solution

Un kilogramme vaut $10^3\,\mathrm{g}$ et un mètre cube vaut $10^9\,\mathrm{mm^3}$. Avec le DT4, on obtient la masse volumique en unités cohérentes avec le volume utile d’un tour.

$$\boxed{\rho_{\mathrm{g}}=6{,}00\times10^{-4}\ \mathrm{g\,mm^{-3}}}$$

$$m_{\mathrm{tour}}=\rho_{\mathrm{g}}V_{\mathrm{tour}}$$

$$m_{\mathrm{tour}}=(6{,}00\times10^{-4})\times125\,000\ \mathrm{g}$$

$$\boxed{m_{\mathrm{tour}}=75\ \mathrm{g}}$$

### Q4.6

#### Solution

Le DT8 donne la vitesse de sortie du motoréducteur, soit $3\,\mathrm{tr\,min^{-1}}$. Un cycle d’alimentation dure un tiers de minute.

$$n_{\mathrm{tour}}=N_{\mathrm{vis}}\Delta t_{\mathrm{cycle}}$$

$$n_{\mathrm{tour}}=3\times\frac{20}{60}\ \mathrm{tr}$$

$$\boxed{n_{\mathrm{tour}}=1\ \mathrm{tr}}$$

### Q4.7

#### Solution

Pour un débit massique moyen $\dot m$ durant $\Delta t=600\,\mathrm{s}$, la masse demandée vaut

$$m=\dot m\Delta t$$

$$m=0{,}7\times600\ \mathrm{g}$$

$$\boxed{m=420\ \mathrm{g}}$$

Un cycle où la vis tourne pendant 20 s apporte au maximum 75 g.

$$n_{\mathrm{cycles}}=\frac{m}{m_{\mathrm{cycle}}}$$

$$n_{\mathrm{cycles}}=\frac{420}{75}$$

Il faut l’équivalent de **5,6 cycles pleins**, soit **6 cycles** en arrondissant par excès. À pleine capacité, six cycles de 20 s délivrent 450 g. Après cinq cycles pleins, il manque 45 g pour atteindre les 420 g demandés. À débit constant, il faudrait pouvoir limiter la sixième alimentation à $20\times45/75=12\,\mathrm{s}$.

### Q4.8

#### Solution

À $\lambda_{\text{réf}}=1{,}3$, le DT9 donne un rapport de masses $A/G$ d’environ **7,7**. On prend $m_{\mathrm{g}}=0{,}075\,\mathrm{kg}$ par cycle.

$$m_{\mathrm{air}}=\frac{A}{G}\,m_{\mathrm{g}}$$

$$m_{\mathrm{air}}\simeq7{,}7\times0{,}075\ \mathrm{kg}$$

$$\boxed{m_{\mathrm{air}}\simeq0{,}58\ \mathrm{kg}}$$

$$V_{\mathrm{air}}=\frac{m_{\mathrm{air}}}{\rho_{\mathrm{air}}}$$

$$V_{\mathrm{air}}\simeq\frac{0{,}5775}{1{,}204}\ \mathrm{m^3}$$

$$\boxed{V_{\mathrm{air}}\simeq0{,}48\ \mathrm{m^3}}$$

### Q4.9

#### Solution

Le volume précédent est renouvelé en 20 s, soit $20/3\,600$ heure.

$$q_{\mathrm{air}}=\frac{V_{\mathrm{air}}}{\Delta t_{\mathrm{cycle}}}$$

$$q_{\mathrm{air}}\simeq\frac{0{,}4797}{20/3\,600}\ \mathrm{m^3\,h^{-1}}$$

$$\boxed{q_{\mathrm{air}}\simeq86\ \mathrm{m^3\,h^{-1}}}$$

Le débit maximal annoncé par le DT3 est de $290\,\mathrm{m^3\,h^{-1}}$. **Le moto-ventilateur peut fournir le débit demandé.**

### Q4.10

#### Solution

La bande grisée du DT9 délimite la zone idéale.

$$\boxed{\lambda_{\mathrm{mini}}=1{,}3}$$

$$\boxed{\lambda_{\mathrm{maxi}}=1{,}5}$$

### Q4.11

#### Solution

Dans le DR2, initialiser $C_v$ à 512 et attendre 10 s. Tant que la chaudière est en marche, lire $\lambda$ puis compléter les deux losanges ainsi.

| Losange | Test | Branche vers la droite si vrai | Branche vers le bas si faux |
| --- | --- | --- | --- |
| Premier | $\lambda>\lambda_{\mathrm{maxi}}$ | $C_v\gets C_v-10$ | Passer au second test |
| Second | $\lambda<\lambda_{\mathrm{mini}}$ | $C_v\gets C_v+10$ | Conserver $C_v$ |

Au-dessus du maximum, réduire la vitesse du ventilateur diminue l’entrée d’air. Au-dessous du minimum, accroître sa vitesse augmente l’entrée d’air. Les deux seuils appartiennent à la zone où la consigne reste constante. Attendre **10 s** après chaque passage avant de revenir au début de la boucle.

## Partie spécifique · Partie A (choix 1) — Comment adapter le stockage des granulés ?

### QA.1

#### Solution

Le besoin annuel de $5\,000\,\mathrm{L}$ correspond à $5{,}0\,\mathrm{m^3}$. Le silo **5.5** du DTS2 (référence 100996V) peut contenir $5{,}5\,\mathrm{m^3}$. Son encombrement au sol est le plus faible des modèles de capacité suffisante et correspond au cadre de 2,20 m de côté décrit dans l’énoncé.

Il faut une zone de **2,20 m sur 2,20 m** au sol, soit **4,84 m²**, et de **2,50 m** de hauteur pour le silo complet. Si la hauteur est la contrainte principale, le silo 5.6 du DTS2 n’exige que **2,15 m** de hauteur avec une emprise de **2,23 m sur 2,23 m**.

### QA.2

#### Solution

La poche suspendue transmet le poids des granulés le long des quatre barres du cadre supérieur. Le modèle répartit uniformément ce poids sur le périmètre. Pour des côtés de longueur $a$ et avec $g=9{,}81\,\mathrm{N\,kg^{-1}}$, la charge linéique verticale est

$$q=\frac{Mg}{4a}$$

$$q=\frac{3\,000\times9{,}81}{4\times2{,}20}\ \mathrm{N\,m^{-1}}$$

$$\boxed{q\simeq3{,}34\times10^3\ \mathrm{N\,m^{-1}}}$$

### QA.3

#### Solution

Dans l’hypothèse d’une répartition égale du poids sur les quatre pieds, l’effort axial transmis à chaque pied a pour valeur

$$F_{\mathrm{pied}}=\frac{Mg}{4}$$

$$F_{\mathrm{pied}}=\frac{3\,000\times9{,}81}{4}\ \mathrm{N}$$

$$\boxed{F_{\mathrm{pied}}\simeq7{,}36\ \mathrm{kN}}$$

Le cadre exerce cet effort vers le bas à la tête du pied et le sol exerce la réaction opposée à sa base. **Chaque pied est comprimé** dans le modèle axial.

### QA.4

#### Solution

Pour le profilé carré creux de côté extérieur $b$ et d’épaisseur $e$, l’aire résistante est

$$S=b^2-(b-2e)^2$$

$$S=(80^2-72^2)\ \mathrm{mm^2}$$

$$S=1\,216\ \mathrm{mm^2}$$

Dans le modèle de compression axiale, en comptant la traction positivement, la contrainte normale est

$$\sigma=-\frac{F_{\mathrm{pied}}}{S}$$

$$\sigma\simeq-\frac{7\,357{,}5}{1\,216}\ \mathrm{N\,mm^{-2}}$$

$$\boxed{\sigma\simeq-6{,}05\ \mathrm{MPa}}$$

### QA.5

#### Solution

Sous la charge répartie, les barres horizontales du cadre fléchissent et leurs extrémités tendent à tourner. La liaison rigide entre la barre et le pied impose une rotation commune au nœud et peut transmettre un moment. Ce moment **fait fléchir le pied en plus de le comprimer**, comme le montre le DTS4.

### QA.6

#### Solution

Dans le modèle 1, une poussée horizontale en tête peut déporter le cadre, fléchir latéralement les pieds et déformer les faces rectangulaires de la structure. Dans le **modèle 2**, les diagonales **contreventent** les faces en les triangulant. Elles transmettent les efforts latéraux aux appuis par traction ou compression et limitent le déplacement du cadre.

### QA.7

#### Solution

La simulation du DTS5 donne une contrainte équivalente maximale de von Mises d’environ $103{,}1\,\mathrm{MPa}$. La limite élastique du S235 est de $235\,\mathrm{MPa}$.

$$\boxed{\sigma_{\mathrm{eq,max}}<R_e}$$

Le rapport $R_e/\sigma_{\mathrm{eq,max}}$ vaut environ **2,28**. La structure du modèle 2 reste dans le domaine élastique sous la charge simulée.

### QA.8

#### Solution

Le **modèle 2** accroît la rigidité latérale grâce au contreventement. Sous le poids maximal des granulés, le déplacement maximal passe d’environ 3,80 mm (DTS4) à 1,76 mm (DTS5), et le critère élastique est respecté. **Le modèle 2 est retenu pour le silo.**

## Partie spécifique · Partie B (choix 2) — Comment optimiser l’alimentation en granulés ?

### QB.1

#### Solution

La vis de dosage (3) est à pas à droite. La roue (23), solidaire de cette vis, doit la faire tourner dans le sens qui amène les granulés de leur zone de chute sous le stockage journalier jusqu’à l’entrée du sas. La flèche du DTS6 est vue du côté opposé aux roues. Sur le DRS1, vu du côté de la chaîne, tracer une flèche **antihoraire** sur (23).

### QB.2

#### Solution

Au contact de la roue (23) côté droit, l’orientation antihoraire impose la montée du brin oblique venant du pignon moteur (20). La chaîne contourne ensuite (23), descend au contact du flanc droit de (22), contourne (21) et revient vers (20) par le brin inférieur, de gauche à droite sur le DRS1.

| Organe | Sens de rotation vu côté chaîne sur le DRS1 |
| --- | --- |
| Pignon moteur (20) | **Antihoraire** |
| Roue de la vis de sécurité (21) | **Antihoraire** |
| Roue du sas (22) | **Horaire** |

### QB.3

#### Solution

Le mécanisme est proche de la chambre de combustion. Les trois types de courroies étudiés sont prévus pour des températures moyennes. Le DTS7 indique que la **chaîne** convient à des **températures de fonctionnement élevées** et transmet des couples importants. L’engrènement des maillons sur les pignons maintient le rapport de transmission entre les trois organes.

### QB.4

#### Solution

À chaque tour du pignon moteur, 13 dents entraînent la chaîne. Pour une roue menée $i$ à $Z_i$ dents, la vitesse en valeur absolue est

$$N_i=N_{20}\frac{Z_{20}}{Z_i}$$

$$\boxed{N_3=1{,}5\times\frac{13}{28}\ \mathrm{tr\,min^{-1}}}$$

$$\boxed{N_{13}=1{,}5\times\frac{13}{28}\ \mathrm{tr\,min^{-1}}}$$

$$\boxed{N_4=1{,}5\times\frac{13}{20}\ \mathrm{tr\,min^{-1}}}$$

La vis de dosage et le sas tournent à environ **0,696 tr/min** chacun. La vis de sécurité tourne à **0,975 tr/min**.

### QB.5

#### Solution

Le débit volumique maximal $q_{v,i}$ est le produit du volume par tour $V_i$ fourni par le DTS6 et de la vitesse de rotation.

$$q_{v,i}=V_iN_i$$

| Organe | Volume par tour en mm³ | Débit maximal en mm³/min |
| --- | ---: | ---: |
| Vis de dosage (3) | 125 000 | **87 100** |
| Sas rotatif (13) | 150 000 | **104 000** |
| Vis de sécurité (4) | 250 000 | **244 000** |

Les capacités augmentent vers la chambre de combustion. Le sas peut reprendre le débit fourni par la vis de dosage et la vis de sécurité peut reprendre celui du sas. **Cette progression limite l’accumulation de granulés et le risque de bourrage.**

### QB.6

#### Solution

Les **huit logements cloisonnés** du sas se remplissent côté vis de dosage puis se vident côté vis de sécurité. Un logement ouvert du côté de la vis de sécurité est isolé de l’arrivée des granulés par les cloisons et le carter. **Le sas interrompt le passage continu** qu’une flamme pourrait emprunter vers le stockage journalier.

### QB.7

#### Solution

Le DTS8 situe les **aciers inoxydables** vers $800\,^\circ\mathrm{C}$ en température maximale d’utilisation, au-dessus des $600\,^\circ\mathrm{C}$ demandés. L’aptitude au soudage est élevée, autour de 5 sur l’échelle du diagramme. **Un acier inoxydable adapté à cette température permet de souder l’hélice sur l’axe** et convient à la zone chaude de la vis de sécurité.

### QB.8

#### Solution

Le motoréducteur et la **transmission par chaîne** entraînent les trois organes aux rapports voulus dans une zone chaude. Les capacités croissantes dans le sens du transport limitent les bourrages. Le sas **isole l’amont** d’un retour de flamme et l’acier inoxydable retenu répond aux contraintes de température et de soudage. Les choix satisfont donc les contraintes étudiées pour l’alimentation.

## Partie spécifique · Partie C — Comment assurer l’alimentation en granulés de façon autonome ?

### QC.1

#### Solution

| Cote sur le DRS2 | Valeur à reporter |
| --- | ---: |
| Horizontale, entre la verticale passant par A et l’axe du silo passant par D | **$d=4\,000\,\mathrm{mm}$** |
| Verticale côté silo, entre le sol et l’axe du tube en D | **$h=300\,\mathrm{mm}$** |
| Verticale côté chaudière, entre le sol et le point A | **$H=2\,200\,\mathrm{mm}$** |

### QC.2

#### Solution

Pour les granulés étudiés, la masse volumique de calcul est de $600\,\mathrm{kg\,m^{-3}}$ (DT4, valeur également obtenue avec 3 000 kg pour 5 000 L). La densité est le rapport de cette masse volumique à celle de l’eau.

$$d_{\mathrm{g}}=\frac{\rho_{\mathrm{g}}}{\rho_{\mathrm{eau}}}$$

$$\boxed{d_{\mathrm{g}}=0{,}60}$$

Cette densité est inférieure au maximum de **0,70** (DTS9). Le MA40 convient donc aux granulés à cette masse volumique. Le DTS1 indique un minimum de $600\,\mathrm{kg\,m^{-3}}$ pour la catégorie A1. Pour un autre lot, le critère du convoyeur reste une masse volumique apparente de **$700\,\mathrm{kg\,m^{-3}}$ au plus**.

### QC.3

#### Solution

Sur le DRS2, tracer l’horizontale passant par D vers la chaudière et, par A, une droite inclinée de **$45^\circ$** sur l’horizontale, montant de D vers A. Au changement de pente, remplacer le coin par un **arc de cercle de rayon 800 mm tangent aux deux droites**. On trouve son centre en croisant les deux parallèles décalées de 800 mm du côté intérieur de la courbe. Les pieds des perpendiculaires aux deux droites donnent les points de tangence. Suivre successivement le segment horizontal, l’arc et le segment incliné jusqu’à A. Coter le rayon sur l’arc et l’angle entre l’horizontale et la droite inclinée.

### QC.4

#### Solution

On additionne les deux longueurs rectilignes et la longueur d’arc. Pour le tracé de QC.3, l’arc avance horizontalement de $R\sin\alpha$ et monte de $R(1-\cos\alpha)$. En mètres, le dénivelé total vaut $H-h=1{,}90\,\mathrm{m}$.

$$L_{\text{incliné}}=\frac{H-h-R(1-\cos\alpha)}{\sin\alpha}$$

$$L_{\text{incliné}}\simeq2{,}36\ \mathrm{m}$$

$$L_{\mathrm{horizontal}}=d-R\sin\alpha-L_{\text{incliné}}\cos\alpha$$

$$L_{\mathrm{horizontal}}\simeq1{,}77\ \mathrm{m}$$

$$L_{\mathrm{arc}}=R\,\alpha_{\mathrm{rad}}$$

Pour un angle de $45^\circ$, soit $\pi/4$ en radians, l’arc mesure environ $0{,}63\,\mathrm{m}$.

$$L_{\mathrm{tube}}=L_{\mathrm{horizontal}}+L_{\mathrm{arc}}+L_{\text{incliné}}$$

$$\boxed{L_{\mathrm{tube}}\simeq4{,}75\ \mathrm{m}}$$

## Partie spécifique · Partie D — Synthèse

### QD.1

#### Solution

- **Avec le choix A.** Le silo de 5,5 m³ couvre le besoin saisonnier de 5,0 m³. Le cadre contreventé, moins déformable, reste sous la limite élastique de l’acier à la charge étudiée.
- **Avec le choix B.** La chaîne entraîne les deux vis et le sas aux vitesses prévues. Les débits disponibles augmentent en aval et le sas interrompt le passage vers le stockage journalier en cas de retour de flamme. La vis de sécurité est réalisable en acier inoxydable adapté à la température.
- **Dans les deux cas.** Le convoyeur **MA40** accepte la densité étudiée. Le tracé respecte le rayon de 800 mm et l’inclinaison de 45° prévus dans le DTS9, qui donne **120 kg/h** à cette inclinaison. Un flexible d’environ **4,75 m** relie le silo à la chaudière et permet d’automatiser l’approvisionnement.

## Bilan

Dans les données du sujet, les granulés réduisent les émissions de gaz à effet de serre par rapport au fioul et le remplacement des foyers ouverts réduit les émissions de PM10. Le dimensionnement du stockage repose sur l’énergie utile annuelle. La régulation ajuste l’air d’après la sonde lambda, tandis que les solutions ITEC assurent le stockage ou le transfert des granulés, avec un convoyeur adapté à la géométrie de l’installation.

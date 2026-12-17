# Bac technologique STI2D — Ingénierie, innovation et développement durable, Énergies et environnement · Septembre 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/078a247148100a1edc181b3d0c281cf50e85d8ca#diff-cb1c60b555543686e37d2d82e9ea0e05ce3e37c876ea945428433821bb2c9c55) |

## Présentation du sujet

L’épreuve d’ingénierie, innovation et développement durable, enseignement spécifique Énergies et environnement, dure 4 heures. La partie commune (12 points, 2 h 30 indicatives) étudie les émissions des chauffages domestiques, le stockage des granulés et la régulation de leur combustion. La partie spécifique (8 points, 1 h 30 indicative) traite de la motorisation, du bilan énergétique et de l’alimentation de secours. Le candidat remet une copie par partie et les documents réponses. En partie spécifique, A et B sont obligatoires et le candidat choisit C ou D. Les deux choix sont corrigés ici.

## Partie commune — Chaudière à granulés

## Partie 1 — Le chauffage au bois permet-il de réduire les émissions de gaz à effet de serre ?

### Q1.1

#### Solution

Selon le DT1, **le fioul** présente le facteur d’émission le plus élevé, à **466 kg éq. CO₂ par MWh utile**.

### Q1.2

#### Solution

**L’électricité** est l’énergie la plus utilisée pour le chauffage des foyers français, avec **35,1 %** dans le DT1.

### Q1.3

#### Solution

Pour chaque énergie, la contribution demandée est le produit de la part d’utilisation (en fraction) par le facteur d’émission par MWh utile.

| Énergie | Calcul | Contribution (kg éq. CO₂/MWh utile) |
| --- | --- | ---: |
| Gaz | $0{,}286 \times 222$ | 63,5 |
| Électricité | $0{,}351 \times 180$ | 63,2 |
| Fioul | $0{,}154 \times 466$ | **71,8** |
| Bois (en moyenne) | $0{,}173 \times 37$ | 6,4 |

**Le fioul apporte la contribution la plus élevée parmi les quatre énergies comparées.**

### Q1.4

#### Solution

**Il faut remplacer le fioul par du bois**, par exemple des granulés. Pour une même chaleur utile, le facteur moyen de la filière bois du DT1 est de 37 kg éq. CO₂/MWh, contre 466 pour le fioul.

## Partie 2 — Quel est l’impact du chauffage au bois sur les émissions de particules fines ?

### Q2.1

#### Solution

Le diamètre des PM10 est inférieur à 10 µm selon le DT1. Leur petite taille leur permet de pénétrer dans l’appareil respiratoire. Elles peuvent transporter des métaux lourds et des hydrocarbures cancérigènes. L’exposition à ces particules augmente notamment **les risques d’accidents cardiaques et vasculaires cérébraux et de certains cancers, dont celui du poumon**.

### Q2.2

#### Solution

Le résidentiel représente 29 % des PM10 d’Île-de-France en 2010. Le bois représente 80 % des émissions de ce secteur.

$$p_{\mathrm{bois}} = p_{\text{résidentiel}} \times p_{\mathrm{bois}\mid\text{résidentiel}}$$

$$\boxed{0{,}29 \times 0{,}80 = 23{,}2\,\%}$$

**Le chauffage domestique au bois représente 23,2 % des émissions totales**, contre **25 %** pour le trafic routier, soit 1,8 point de moins.

### Q2.3

#### Solution

Les foyers ouverts émettent la moitié des particules dues au chauffage domestique au bois.

$$p_{\mathrm{ouvert}} = p_{\mathrm{bois}} \times p_{\mathrm{ouvert}\mid\mathrm{bois}}$$

$$\boxed{0{,}232 \times 0{,}50 = 11{,}6\,\%}$$

### Q2.4

#### Solution

À service de chauffage égal, le remplacement des foyers ouverts par des foyers fermés à granulés divise les émissions de ces appareils par huit. On prend les émissions totales initiales comme base 100.

$$p_{\text{remplacés}} = \frac{p_{\mathrm{ouvert}}}{8}$$

$$p_{\text{remplacés}} = 1{,}45\,\%\ \text{du total initial}$$

$$\Delta p = p_{\mathrm{ouvert}} - p_{\text{remplacés}}$$

$$\boxed{\Delta p = 10{,}15\,\%\ \text{du total initial}}$$

Les autres émissions restant identiques, le total passe de 100 à 89,85. Les nouveaux appareils représentent alors $1{,}45/89{,}85$, soit **environ 1,6 % du nouveau total**. Le chauffage domestique au bois dans son ensemble représente $(11{,}6+1{,}45)/89{,}85$, soit **environ 14,5 % du nouveau total**. Le remplacement réduit fortement la pollution particulaire due aux foyers ouverts.

## Partie 3 — Comment évaluer la consommation annuelle en granulés ?

### Q3.1

#### Solution

Selon le DT2, le PCI du **fioul est de 9,97 kWh par litre** et celui des **granulés de 4 600 kWh par tonne**, soit 4,60 kWh par kilogramme.

### Q3.2

#### Solution

L’énergie thermique produite est l’énergie du fioul consommé multipliée par le rendement de l’ancienne chaudière.

$$E_T = V_{\mathrm{fioul}} \times PCI_{\mathrm{fioul}} \times \eta_{\mathrm{fioul}}$$

$$\boxed{1\,380 \times 9{,}97 \times 0{,}75\,\mathrm{kWh} \simeq 10\,319\,\mathrm{kWh}}$$

### Q3.3

#### Solution

Le DT3 donne un rendement à charge partielle de **91 %**. Pour produire la même énergie utile, la masse de granulés nécessaire est donnée par

$$m_{\text{granulés}} = \frac{E_T}{\eta_{\text{granulés}} \times PCI_{\text{granulés}}}$$

$$\boxed{\frac{10\,319}{0{,}91 \times 4{,}60}\,\mathrm{kg} \simeq 2\,465\,\mathrm{kg}}$$

### Q3.4

#### Solution

La masse volumique donnée au DT4 est de $600\ \mathrm{kg\,m^{-3}}$.

$$V_{\text{granulés}} = \frac{m_{\text{granulés}}}{\rho_{\text{granulés}}}$$

$$\boxed{\frac{2\,465}{600}\,\mathrm{m^3} \simeq 4{,}11\,\mathrm{m^3}}$$

Le DT5 indique un volume utile réglable de 3,2 à 4,6 m³ pour le silo ECO200P. **Le silo convient avec un réglage donnant au moins 4,11 m³.** À sa capacité maximale, il peut contenir $2\,760\ \mathrm{kg}$ avec la masse volumique du DT4.

### Q3.5

#### Solution

À l’abscisse 2019 du DT6, on lit une **production d’environ 1,67 million de tonnes** et une **consommation d’environ 1,80 million de tonnes**. Les importations dépassent les exportations. Ce solde positif permet de couvrir l’écart d’environ 0,13 million de tonnes.

### Q3.6

#### Solution

On divise le tonnage produit en France par la consommation moyenne annuelle d’un foyer.

$$N_{\mathrm{foyers}} = \frac{m_{\mathrm{production}}}{m_{\mathrm{par\,foyer}}}$$

$$\boxed{\frac{1{,}67 \times 10^6}{2{,}5} \simeq 6{,}7 \times 10^5}$$

**La production française de 2019 aurait pu chauffer environ 670 000 foyers** sur une année.

### Q3.7

#### Solution

- **Économie.** Les granulés valorisent des résidus de l’industrie du bois. La production française peut couvrir les besoins d’un grand nombre de foyers. Le rendement à charge partielle élevé limite la quantité de combustible nécessaire pour un besoin de chaleur donné.
- **Social.** La fabrication et la distribution des granulés soutiennent l’activité de la filière bois. Un foyer fermé à granulés réduit l’exposition aux particules par rapport à une cheminée ouverte. Le stockage saisonnier et l’alimentation automatisée facilitent l’usage.
- **Environnement.** Dans le DT1, la filière bois émet moins de gaz à effet de serre par MWh utile que le fioul. Remplacer les foyers ouverts par des appareils à granulés réduit aussi les PM10. La gestion de la ressource forestière et les émissions liées à la fabrication et au transport entrent dans le bilan.

## Partie 4 — Comment optimiser le fonctionnement de la chaudière ?

### Q4.1

#### Solution

| Couleur | Traits à repasser sur le DR1 |
| --- | --- |
| **Bleu** | Consigne de température jusqu’au tableau de commande, puis bus eBUS reliant ce tableau aux cartes. Mesure de température extérieure jusqu’à la carte de gestion du chauffage et sortie de la sonde de température d’eau de départ jusqu’à cette même carte. |
| **Vert** | Entrée des granulés dans le stockage journalier, puis liaisons du stockage à la vis de dosage, de la vis de dosage à la vis anti-retour de flammes et de celle-ci à la chambre de combustion. |
| **Rouge** | Liaison « Chaleur » de la chambre de combustion vers l’échangeur de chaleur. |

### Q4.2

#### Solution

Après 5 h, la consigne intérieure est de 20 °C. Sur le DT7, à 7 °C de température extérieure, la courbe de consigne 20 °C donne environ 42,4 °C au départ. À l’entier supérieur,

$$\boxed{\theta_{\mathrm{edc}} = 43\,^\circ\mathrm{C}}$$

### Q4.3

#### Solution

La contenance en eau de la chaudière est de 90 L d’après le DT3. Comme l’eau a une masse volumique de $1\,000\ \mathrm{kg\,m^{-3}}$, la masse d’eau chauffée est de 90 kg. L’élévation de température entre le retour à 23 °C et le départ à 43 °C est de 20 °C.

$$Q_E = m_{\mathrm{eau}}\, C\,(\theta_{\mathrm{edc}}-\theta_{\mathrm{retour}})$$

$$\boxed{90 \times 4\,185 \times 20\,\mathrm{J} = 7{,}533 \times 10^6\,\mathrm{J}}$$

### Q4.4

#### Solution

La montée en température doit s’effectuer en 600 s.

$$P_c = \frac{Q_E}{\Delta t}$$

$$\boxed{\frac{7{,}533 \times 10^6}{600}\,\mathrm{W} = 12\,555\,\mathrm{W}}$$

### Q4.5

#### Solution

Un kilogramme vaut $10^3$ g et un mètre cube vaut $10^9\ \mathrm{mm^3}$. On obtient

$$\boxed{600 \times 10^{-6}\,\mathrm{g\,mm^{-3}} = 6{,}0 \times 10^{-4}\,\mathrm{g\,mm^{-3}}}$$

La masse maximale par tour correspond au remplissage du volume utile indiqué par le DT4.

$$m_{\mathrm{tour,max}} = \rho_{\text{granulés}} V_{\mathrm{tour}}$$

$$\boxed{6{,}0 \times 10^{-4} \times 125\,000\,\mathrm{g} = 75\,\mathrm{g}}$$

### Q4.6

#### Solution

Le DT8 indique 3 tr/min en sortie du motoréducteur. Pour un cycle de 20 s,

$$n_{\mathrm{tours}} = N_{\mathrm{vis}}\,t_{\mathrm{cycle}}$$

$$\boxed{3 \times \frac{20}{60} = 1\ \text{tour}}$$

### Q4.7

#### Solution

$$m_{\mathrm{totale}} = \dot m_{\text{granulés}}\,\Delta t$$

$$\boxed{0{,}7 \times 600\,\mathrm{g} = 420\,\mathrm{g}}$$

Avec 75 g au maximum par cycle d’un tour,

$$n_{\text{équivalent}} = \frac{m_{\mathrm{totale}}}{m_{\mathrm{tour,max}}}$$

$$\frac{420}{75} = 5{,}6$$

Il faut **six déclenchements** pour atteindre la masse demandée. Cinq cycles au débit maximal apportent 375 g. Il reste 45 g à doser au sixième, ou bien six cycles complets apportent 450 g si la commande impose des cycles entiers.

### Q4.8

#### Solution

Pour $\lambda_{\text{réf}}=1{,}3$, le DT9 donne un rapport massique **$A/G \simeq 7{,}7$**. La dose de granulés vaut 0,075 kg par cycle.

$$m_{\mathrm{air}} = \frac{A}{G}\,m_{\text{granulés}}$$

$$\boxed{7{,}7 \times 0{,}075\,\mathrm{kg} \simeq 0{,}58\,\mathrm{kg}}$$

$$V_{\mathrm{air}} = \frac{m_{\mathrm{air}}}{\rho_{\mathrm{air}}}$$

$$\boxed{\frac{7{,}7 \times 0{,}075}{1{,}204}\,\mathrm{m^3} \simeq 0{,}48\,\mathrm{m^3}}$$

### Q4.9

#### Solution

Chaque cycle dure 20 s. Le débit horaire correspondant est

$$q_{V,\mathrm{air}} = \frac{V_{\mathrm{air}}}{t_{\mathrm{cycle}}}$$

$$\boxed{0{,}480 \times \frac{3\,600}{20}\,\mathrm{m^3\,h^{-1}} \simeq 86\,\mathrm{m^3\,h^{-1}}}$$

Le débit maximal est de $290\ \mathrm{m^3\,h^{-1}}$ d’après le DT3. **Le débit demandé est inférieur au débit maximal du moto-ventilateur.**

### Q4.10

#### Solution

La bande grisée du DT9 s’étend entre les deux limites suivantes.

$$\boxed{\lambda_{\mathrm{mini}} = 1{,}2}$$

$$\boxed{\lambda_{\mathrm{maxi}} = 1{,}4}$$

### Q4.11

#### Solution

Une augmentation de la vitesse du moto-ventilateur augmente le débit d’air frais et la valeur de $\lambda$. Dans le DR2, les deux losanges sont des tests « Si ». La sortie de droite correspond à « Oui » et la sortie du bas à « Non ».

| Losange du DR2 | Condition | Branche vraie | Branche fausse |
| --- | --- | --- | --- |
| Premier | **$\lambda > 1{,}4$** | Diminuer $C_v$ de 10 | Passer au second test |
| Second | **$\lambda < 1{,}2$** | Augmenter $C_v$ de 10 | Conserver $C_v$ |

Après l’initialisation à 512 et la première pause de 10 s, lire $\lambda$ tant que la chaudière est en marche. Au terme de chaque passage, attendre 10 s avant la mesure suivante. Aux bornes de la zone idéale, la consigne reste constante.

## Partie spécifique — Énergies et environnement

## Partie A — Quelle est la consommation énergétique de la chaîne de puissance liée à la vis de dosage ?

### QA.1

#### Solution

Sur le DRS1, repasser en bleu **l’entrée 230 V AC jusqu’au contacteur de la vis de dosage**, puis la liaison électrique **du contacteur au motoréducteur** et la liaison d’énergie mécanique de rotation **du motoréducteur à la vis sans fin**. Le branchement commun à l’entrée est suivi jusqu’à la branche de la vis de dosage.

### QA.2

#### Solution

Dans le DTS3, l’arbre moteur tourne à 2 914 tr/min et la vis à 2,914 tr/min. Les puissances mécaniques à l’entrée et à la sortie du réducteur sont respectivement 30,51 W et 6,102 W. D’après le DTS10,

$$r = \frac{N_{\mathrm{sortie}}}{N_{\text{entrée}}}$$

$$\boxed{\frac{2{,}914}{2\,914} = \frac{1}{1\,000}}$$

$$\eta_{\text{réducteur}} = \frac{P_{\text{méc,sortie}}}{P_{\text{méc,entrée}}}$$

$$\boxed{\frac{6{,}102}{30{,}51} = 20\,\%}$$

### QA.3

#### Solution

Le DTS1 donne le rapport $1/1\,000$ et un rendement de 25 %. **Le rapport de réduction est conforme. Le rendement du modèle est inférieur de 5 points au rendement constructeur.** La modélisation du réducteur est donc validée pour la vitesse de rotation et sous-estime le rendement de conversion.

### QA.4

#### Solution

Les afficheurs du DTS3 donnent **un couple moteur de 0,10 N·m** et **une intensité consommée de 238,6 mA**, soit **0,2386 A**.

### QA.5

#### Solution

À l’abscisse $N_{\mathrm{mot}} = 2\,900\ \mathrm{tr\,min^{-1}}$ sur les deux courbes du DTS2, la projection sur les axes verticaux donne **$C_{\mathrm{const}}\simeq 0{,}10\ \mathrm{N\,m}$** et **$I_{\mathrm{const}}\simeq 0{,}22\ \mathrm{A}$**.

### QA.6

#### Solution

La simulation donne 0,10 N·m et environ 0,239 A à 2 914 tr/min. À 2 900 tr/min, le couple constructeur est du même ordre et l’intensité lue est d’environ 0,22 A. **Le modèle du moteur est cohérent au voisinage de ce point de fonctionnement**, compte tenu de la précision des courbes et du léger écart de vitesse. La comparaison du réducteur conserve l’écart de rendement relevé en QA.3.

### QA.7

#### Solution

Sur la courbe « Nombre de tours de la vis de dosage » du DTS3, le curseur proche d’un tour (1,001 tour) donne $t=20{,}664\ \mathrm{s}$. **La durée d’un cycle simulé est d’environ 20,7 s.**

### QA.8

#### Solution

Le modèle du DTS3 affiche **une puissance électrique de 41,16 W**. La courbe d’énergie donne **839,3 J** à 20,664 s, au terme du cycle. Cette lecture correspond à une puissance moyenne sur le cycle d’environ $40{,}6\ \mathrm{W}$, proche de la valeur affichée. Pour convertir la valeur numérique de l’énergie des joules en wattheures, on divise par 3 600.

$$W_{\text{élec,Wh}} = \frac{W_{\text{élec,J}}}{3\,600}$$

$$\boxed{\frac{839{,}3}{3\,600}\,\mathrm{Wh} \simeq 0{,}233\,\mathrm{Wh}}$$

## Partie B — Est-ce intéressant d’un point de vue de l’efficacité énergétique de remplacer la chaudière au fioul domestique par la chaudière à granulés « Euroclima » ?

### QB.1

#### Solution

Pour chaque chaîne, $W_{\mathrm{jour},i}=P_i t_i$ avec $P_i$ en watts et $t_i$ en heures. Le DRS2 se complète ainsi.

| Chaîne | Puissance (W) | Durée journalière (h) | Énergie (Wh) |
| --- | ---: | ---: | ---: |
| Turbine d’aspiration des granulés | 1 200 | 0,05 | 60 |
| Vis de dosage | 40 | 0,10 | 4 |
| Vis de sécurité | 40 | 0,10 | 4 |
| Vis de décendrage | 40 | 0,05 | 2 |
| Ventilateur d’extraction des fumées | 32 | 24 | 768 |
| Platine de régulation électronique | 11 | 24 | 264 |
| **Total** | | | **1 102** |

### QB.2

#### Solution

La saison de chauffe dure 182 jours selon l’énoncé.

$$W_{\text{année}} = 182\,W_{\mathrm{jour}}$$

$$\boxed{1\,102 \times 182\,\mathrm{Wh} = 200{,}564\,\mathrm{kWh}}$$

Les deux chaînes les plus consommatrices sont **le ventilateur d’extraction des fumées** et **la platine de régulation électronique**.

### QB.3

#### Solution

On fait la moyenne des températures mensuelles de l’air de novembre à avril.

$$\overline{\theta}_{\mathrm{air}} = \frac{\theta_{\mathrm{nov}}+\theta_{\text{déc}}+\theta_{\mathrm{jan}}+\theta_{\text{fév}}+\theta_{\mathrm{mars}}+\theta_{\mathrm{avr}}}{6}$$

$$\boxed{\frac{6{,}6+4{,}0+2{,}6+4{,}1+6{,}7+9{,}5}{6}\,^\circ\mathrm{C} \simeq 5{,}58\,^\circ\mathrm{C}}$$

Cette valeur correspond à la température extérieure paramétrée dans le DTS4. La consigne normale de 19 °C correspond à la température de confort recommandée et la période simulée va bien du 1er novembre au 30 avril. **Le scénario est cohérent avec les données retenues.**

### QB.4

#### Solution

L’« énergie consommée » du DTS4 est l’énergie finale de combustion. L’« énergie fournie » est la chaleur utile. La perte de combustion s’obtient par différence.

$$W_{\mathrm{perte,comb}} = W_{\mathrm{comb}} - W_{\mathrm{therm,utile}}$$

$$(4\,704-4\,147)\,\mathrm{kWh/an} = 557\,\mathrm{kWh/an}$$

| Grandeur du DRS3 | Énergie (kWh/an) |
| --- | ---: |
| Énergie finale par la combustion des granulés | **4 704** |
| Énergie thermique utile pour chauffer la maison | **4 147** |
| Énergie de combustion perdue | **557** |

### QB.5

#### Solution

Sur le DRS4, renseigner les quatre flèches suivantes.

| Sens | Flèche | Énergie (kWh/an) |
| --- | --- | ---: |
| Entrée | Énergie finale de combustion | **4 704** |
| Entrée | Énergie électrique | **200,564** (environ 200) |
| Sortie | Énergie thermique utile | **4 147** |
| Sortie | Énergie de combustion perdue | **557** |

Les deux branches déjà chiffrées, 108 kWh/an de pertes électriques et mécaniques et 92 kWh/an d’énergie électrique utile, totalisent 200 kWh/an à la précision du diagramme.

### QB.6

#### Solution

L’énergie totale reçue par la chaudière est la somme de l’énergie finale de combustion et de l’énergie électrique annuelle.

$$\eta_{\text{énergétique}} = \frac{W_{\mathrm{therm,utile}}}{W_{\mathrm{comb}}+W_{\text{année}}}$$

$$\boxed{\frac{4\,147}{4\,704+200{,}564} \simeq 84{,}6\,\%}$$

### QB.7

#### Solution

**Le remplacement est intéressant du point de vue de l’efficacité énergétique.** Dans le scénario étudié, la chaudière à granulés atteint environ 84,6 %, contre 70 % pour la chaudière au fioul selon cette partie. À chaleur utile égale, la chaudière à granulés consomme donc moins d’énergie totale.

## Partie C — Comment choisir le modulateur DC/DC du chargeur de l’alimentation de secours ? (choix 1)

### QC.1

#### Solution

Sur le DRS5, en position « EDF », repasser en bleu le trajet **réseau 230 V AC → chargeur → commutateur → batterie**. Après le chargeur, suivre les deux traits **13,8 V DC** jusqu’à l’entrée de recharge de la batterie.

### QC.2

#### Solution

Le maximum de la sinusoïde $V_{P2}$ sur le DTS6 est d’environ **17 V**. Sa valeur efficace est donnée par

$$V_{P2,\mathrm{eff}} = \frac{V_{P2,\mathrm{max}}}{\sqrt{2}}$$

$$\boxed{\frac{17}{\sqrt{2}}\,\mathrm{V} \simeq 12\,\mathrm{V}}$$

### QC.3

#### Solution

La courbe du DTS7 se stabilise vers **$V_{P3}\simeq 17\ \mathrm{V}$ en continu**. Cette tension est voisine de **$V_{P2,\mathrm{max}}$**. Le condensateur de filtrage se charge près de la tension de crête puis maintient la tension entre les crêtes.

### QC.4

#### Solution

Sur le DRS6, de gauche à droite, compléter ainsi.

| Liaison | Caractéristique |
| --- | --- |
| Réseau → modulateur AC/AC | **230 V AC** |
| Modulateur AC/AC → modulateur AC/DC | **12 V AC** |
| Modulateur AC/DC → modulateur DC/DC | **17 V DC** |

### QC.5

#### Solution

Le DTS9 donne **une capacité de 110 Ah** et **une tension nominale de 12 V**. Avec l’hypothèse d’un courant de recharge constant pendant 10 h,

$$I_{\mathrm{bat}} = \frac{Q_{\mathrm{bat}}}{t_{\mathrm{recharge}}}$$

$$\boxed{\frac{110}{10}\,\mathrm{A} = 11\,\mathrm{A}}$$

### QC.6

#### Solution

Le modulateur reçoit environ 17 V DC et doit fournir les 13,8 V DC du DRS6 sous 11 A.

$$P_{\mathrm{sortie}} = U_{\mathrm{sortie}} I_{\mathrm{bat}}$$

$$13{,}8 \times 11\,\mathrm{W} = 151{,}8\,\mathrm{W}$$

**Le modulateur n° 1 (Yosoo 200 W) convient selon le DTS8.** Il accepte 17 V en entrée, permet de régler la sortie à 13,8 V et admet jusqu’à 15 A et 200 W. Le modulateur n° 2 admet les tensions demandées, mais ne fournit que 1,5 A en régime permanent et 3 A au maximum. Ces deux valeurs sont inférieures aux 11 A nécessaires.

## Partie D — Comment assurer une autonomie d’utilisation de la chaudière sur deux jours en cas de coupure de courant ? (choix 2)

### QD.1

#### Solution

Sur le DRS5, en position « secours », repasser en bleu le trajet **batterie → commutateur → modulateur DC/AC (onduleur) → chaudière**. Suivre les deux liaisons 12 V DC jusqu’à l’onduleur, puis la liaison 230 V AC en sortie.

### QD.2

#### Solution

Dans ce scénario, l’approvisionnement manuel en granulés ramène la consommation électrique à 1 000 Wh pour 24 h.

$$W_{2\,\mathrm{jours}} = 2\,W_{24\,\mathrm{h}}$$

$$\boxed{W_{2\,\mathrm{jours}} = 2\,000\,\mathrm{Wh}}$$

### QD.3

#### Solution

L’onduleur restitue à la chaudière 95 % de l’énergie reçue de la batterie.

$$W_{\mathrm{conso}} = \frac{W_{2\,\mathrm{jours}}}{\eta_{\mathrm{onduleur}}}$$

$$\boxed{\frac{2\,000}{0{,}95}\,\mathrm{Wh} \simeq 2\,105\,\mathrm{Wh}}$$

### QD.4

#### Solution

La tension nominale de la batterie est de **12 V** et la capacité est de **110 Ah** (DTS9). L’énergie nominale stockée vaut

$$W_{\mathrm{bat}} = U_{\mathrm{bat}} Q_{\mathrm{bat}}$$

$$\boxed{12 \times 110\,\mathrm{Wh} = 1\,320\,\mathrm{Wh}}$$

### QD.5

#### Solution

La batterie ne peut délivrer que 1 100 Wh en respectant la limite de profondeur de décharge. Il en faut environ 2 105 Wh côté batterie. **La batterie initiale est insuffisante pour deux jours.** Elle ne livre que $0{,}95 \times 1\,100\ \mathrm{Wh}$ à la chaudière, soit 1 045 Wh et environ 25,1 h d’autonomie.

### QD.6

#### Solution

L’énergie disponible pour la chaudière avec la batterie en option est

$$W_{\mathrm{utile,option}} = \eta_{\mathrm{onduleur}} W_{\mathrm{disp,option}}$$

$$0{,}95 \times 2\,208\,\mathrm{Wh} = 2\,097{,}6\,\mathrm{Wh}$$

Avec une consommation de 1 000 Wh par jour,

$$T = \frac{W_{\mathrm{utile,option}}}{W_{24\,\mathrm{h}}}\times 24\,\mathrm{h}$$

$$\boxed{T \simeq 50{,}34\,\mathrm{h}}$$

**La batterie en option à 320 € satisfait l’exigence de 48 h**, avec une marge d’environ 2 h 20.

## Bilan

Le chauffage à granulés réduit les émissions de gaz à effet de serre par MWh utile par rapport au fioul dans le DT1. Le remplacement de tous les foyers ouverts étudiés par des appareils à granulés réduirait les émissions totales de PM10 du cas francilien d’environ 10 %. Une saison requiert environ 2,47 t de granulés et 4,11 m³ de stockage. Au point étudié, la chaudière doit fournir environ 12,6 kW et le débit d’air de 86 m³/h reste dans la capacité du ventilateur.

Le bilan de la partie spécifique donne 200,6 kWh/an d’électricité et une efficacité énergétique d’environ 84,6 % sur le scénario simulé. Le chargeur peut utiliser le modulateur n° 1 selon les caractéristiques fournies. Seule la batterie en option atteint les deux jours d’autonomie demandés.

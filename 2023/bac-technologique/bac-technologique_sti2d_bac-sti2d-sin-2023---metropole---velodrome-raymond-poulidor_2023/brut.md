# Bac technologique STI2D — Bac STI2D SIN 2023 - Métropole - Vélodrome Raymond Poulidor 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/13586d0a2aa46e291072c6419fd92b1dfde0daeb#diff-821ca1028f3fa24cfaf988bcfedb38c7d0650786ac0f989b19ba1f6baba3c768) |

## Présentation du sujet

Cette épreuve de quatre heures comporte deux volets indépendants. La partie commune (12 points, 2 h 30 indicatives) étudie la piste, le dôme et la maîtrise de la condensation. La partie spécifique SIN (8 points, 1 h 30 indicative) traite de l’acquisition et du traitement des mesures, de la détection d’intrusion et du stockage vidéo.

## Partie commune — Vélodrome Raymond Poulidor

## Partie 1 — Le type de piste et les dimensions du vélodrome sont-ils justifiés ?

### Q1.1

#### Solution

| DR1 | Prix | Mise en œuvre | Vestiaires et stockage | Insertion dans le paysage | Bilan carbone | Total pondéré |
|---|---:|---:|---:|---:|---:|---:|
| Coefficient | 5 | 2 | 3 | 4 | 3 | 17 |
| Béton sur remblai | +1 | 0 | 0 | +1 | +1 | **12** |
| Béton sur ossature | 0 | +1 | +1 | 0 | 0 | **5** |

L’ossature libère de l’espace pour les locaux et le remblai exige un compactage soigné. Le remblai coûte moins cher, s’intègre mieux au paysage et demande moins de béton. **Le remblai est retenu avec 12 points contre 5 d’après la pondération du DR1.**

### Q1.2

#### Solution

| Pilier du développement durable | Critère du DR1 |
|---|---|
| Économique | Prix |
| Écologique | Bilan carbone |
| Sociétal | Insertion dans le paysage, qui contribue à la qualité du cadre de vie des riverains |

### Q1.3

#### Solution

Un demi-tour mesure $L_g/2$, soit 125 m.

$$n_{\mathrm{demi\text{-}tours}}=\frac{1\,000}{250/2}$$

$$\boxed{n_{\mathrm{demi\text{-}tours}}=8}$$

Le résultat est entier. **La piste de 250 m satisfait l’exigence de la FFC.**

### Q1.4

#### Solution

L’échelle du DR2 donne une longueur de flèche de $85/20$ cm. Au point représentant le cycliste, tracer **une flèche de 4,25 cm vers le haut de la feuille**. Elle est tangente à la trajectoire, perpendiculaire au rayon horizontal qui relie $O$ au cycliste et orientée dans le sens indiqué.

### Q1.5

#### Solution

La largeur de 7 m est mesurée le long de la piste inclinée. La hauteur de 4,5 m est le côté opposé à l’angle d’inclinaison.

$$\alpha_p=\arcsin\!\left(\frac{4{,}5}{7}\right)$$

$$\boxed{\alpha_p\approx 40{,}0^\circ}$$

Cette valeur appartient à l’intervalle de 39,39° à 40,39° indiqué dans le DT2. **L’inclinaison est conforme.**

### Q1.6

#### Solution

**La piste en béton sur remblai est pertinente.** Le béton convient à une piste exposée aux intempéries et le remblai arrive en tête du comparatif. Les 250 m permettent de parcourir 1 km en huit demi-tours. Avec 7 m de largeur et 4,5 m de hauteur de remblai, le relèvement d’environ 40° respecte les limites du DT2.

## Partie 2 — La pression intérieure est-elle suffisante pour soulever le dôme ?

### Q2.1

#### Solution

Avec la masse surfacique $\sigma$ et la surface de toile $S_{\text{dôme}}$ du DT2, le poids vaut

$$P_{\text{dôme}}=\sigma S_{\text{dôme}}g$$

$$P_{\text{dôme}}=2{,}17\times 11\,158\times 9{,}81\ \mathrm{N}$$

$$\boxed{P_{\text{dôme}}\approx 2{,}38\times 10^5\ \mathrm{N}}$$

### Q2.2

#### Solution

La résultante verticale est dirigée vers le haut. Elle se calcule avec la surface projetée horizontalement, soit $7\,200\ \mathrm{m^2}$ d’après le DT3.

$$F_{\mathrm{pression}}=p_{\mathrm{rel}}S_{\mathrm{proj}}$$

$$F_{\mathrm{pression}}=300\times 7\,200\ \mathrm{N}$$

$$\boxed{F_{\mathrm{pression}}=2{,}16\times10^6\ \mathrm{N}}$$

La résultante vaut environ 9,1 fois le poids du dôme. **Les ventilateurs peuvent soulever le dôme en l’absence de perturbations extérieures.**

### Q2.3

#### Solution

Le DT4 indique notamment **le vent**, qui exerce des efforts sur la toile, et **la neige**, dont l’accumulation ajoute une charge.

## Partie 3 — Comment sélectionner les générateurs d’air chaud ?

### Q3.1

#### Solution

$$V=\sqrt{\frac{2p_{\mathrm{rel}}}{\rho_{\mathrm{air}}}}$$

$$V=\sqrt{\frac{2\times 300}{1{,}25}}\ \mathrm{m\,s^{-1}}$$

$$\boxed{V\approx 21{,}9\ \mathrm{m\,s^{-1}}}$$

### Q3.2

#### Solution

$$Q_{\mathrm{fuites}}=VS$$

$$Q_{\mathrm{fuites}}\approx 21{,}91\times 0{,}315\ \mathrm{m^3\,s^{-1}}$$

$$\boxed{Q_{\mathrm{fuites}}\approx 6{,}90\ \mathrm{m^3\,s^{-1}}}$$

On multiplie le débit par 3 600 secondes par heure en conservant les décimales du calcul.

$$Q_{\mathrm{fuites}}\approx 6{,}9013\times 3\,600\ \mathrm{m^3\,h^{-1}}$$

$$\boxed{Q_{\mathrm{fuites}}\approx 24\,845\ \mathrm{m^3\,h^{-1}}}$$

### Q3.3

#### Solution

Le débit de gonflage et le débit de fuite s’additionnent. Avec trois générateurs identiques, le débit minimal par appareil vaut

$$Q_{\mathrm{appareil}}=\frac{Q_{\mathrm{gonflage}}+Q_{\mathrm{fuites}}}{3}$$

$$Q_{\mathrm{appareil}}\approx \frac{60\,000+24\,845}{3}\ \mathrm{m^3\,h^{-1}}$$

$$Q_{\mathrm{appareil}}\approx 28\,282\ \mathrm{m^3\,h^{-1}}$$

À 300 Pa, le PKE320K débite 21 800 m³/h et le PKE420K débite 30 000 m³/h. **Il faut choisir trois PKE420K (P00)**, premiers modèles du DT5 à atteindre le débit requis. Ils fournissent ensemble 90 000 m³/h.

### Q3.4

#### Solution

| Étape du DR3 | Niveau de pression dans le sas | Symbole à reporter |
|---|---|---|
| 2 — Fermeture après l’entrée dans le sas | Pression extérieure, l’air emprisonné vient de l’extérieur | Une croix |
| 3 — Ouverture vers le vélodrome | Pression intérieure du dôme après équilibrage | Trois croix |
| 4 — Fermeture après l’entrée dans le vélodrome | Pression intérieure du dôme, conservée dans le sas fermé | Trois croix |

### Q3.5

#### Solution

L’ouverture décalée des portes évite que le dôme communique directement avec l’extérieur lors des passages. **Les sas limitent ainsi le débit à compenser et la puissance nécessaire aux générateurs**, tout en aidant à maintenir la surpression du dôme.

## Partie 4 — Comment évaluer le risque de condensation sur la piste ?

### Q4.1

#### Solution

Pour les deux cases manquantes du DR4, la loi de la Pt100 donne

$$\theta_{\mathrm{sol}}=\frac{R-100}{0{,}385}$$

$$\theta_{\mathrm{sol},1}=\frac{102{,}7-100}{0{,}385}\,^\circ\mathrm{C}$$

$$\theta_{\mathrm{sol},2}=\frac{103{,}1-100}{0{,}385}\,^\circ\mathrm{C}$$

| Zone | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| Température du sol (°C) | **7,01** | **8,05** | 7,01 | 6,75 | 7,01 | 6,75 |

### Q4.2

#### Solution

Dans le DT7, les couples du DT6 (20,2 °C et 43 % pour la zone 1, 21 °C et 42 % pour la zone 2) donnent respectivement **7,2 °C** et **7,6 °C**. Il y a condensation lorsque la température du sol d’une zone est inférieure à son point de rosée.

| Zone | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| Point de rosée (°C) | **7,2** | **7,6** | 7,4 | 7,0 | 7,4 | 7,2 |
| Condensation | **OUI** | **NON** | **OUI** | **OUI** | **OUI** | **OUI** |

### Q4.3

#### Solution

La température du sol et le point de rosée varient selon l’emplacement. Une mesure en zone 2 donnerait une absence de condensation alors que les cinq autres zones sont concernées. **Plusieurs zones de mesure sont nécessaires pour repérer les condensations locales.**

## Partie 5 — Comment éliminer le risque de condensation sur la piste ?

### Q5.1

#### Solution

Sur le DR5, repasser les liaisons suivantes, dans le sens des flèches.

| Couleur proposée | Liaisons à repasser |
|---|---|
| Bleu, air humide | Air extérieur → Filtre → Roue déshydratante. Branche de régénération Air extérieur → Réchauffeur → Roue déshydratante → Ventilateur 1 → Vers Extérieur. |
| Rouge, air sec | Roue déshydratante → Ventilateur 2 → Dôme. |

Le réchauffeur chauffe l’air de régénération, qui emporte l’humidité de la roue au rejet extérieur.

### Q5.2

#### Solution

D’après le DR6, la roue est désactivée si le minimum des températures du sol est strictement supérieur au minimum des points de rosée augmenté de 5 °C. Elle s’active dans les autres cas.

| Cas | Minimum sol (°C) | Minimum de condensation + 5 °C | Activation |
|---|---:|---:|---|
| 1 | 14 | 20 °C | **OUI** |
| 2 | 14 | 13 °C | **NON** |
| 3 | 10 | 13 °C | **OUI** |

### Q5.3

#### Solution

Le renouvellement complet de l’air prend environ quatre heures. **La marge de 5 °C fait démarrer la déshumidification en avance lorsque l’écart se réduit**, afin de laisser le temps à l’air de s’assécher avant que le seuil de condensation soit atteint.

## Partie spécifique — Systèmes d’information et numérique

## Partie A — Comment mesurer la température de surface de la piste du vélodrome ?

### QA.1

#### Solution

Le DTS1 donne deux sondes de température et un hygromètre par zone. Pour six zones, cela fait **12 capteurs de température et 6 hygromètres, soit 18 capteurs** à l’intérieur.

### QA.2

#### Solution

**La Pt100 SS3 de classe A à quatre fils** peut être fixée à la surface de la piste par collage ou vis d’appui. La classe A offre une meilleure précision que la classe B et le montage quatre fils compense la résistance des connexions. Le modèle SS6 de classe A est prévu pour une fixation sur tuyau.

### QA.3

#### Solution

En appliquant l’expression de la classe A telle qu’elle figure dans le DTS2, la demi-largeur de la tolérance en degrés Celsius vaut

$$\delta_A=0{,}15+0{,}002\theta$$

| Température (°C) | −5 | 0 | 23 |
|---|---:|---:|---:|
| Tolérance du DTS2 (°C) | **±0,140** | **±0,150** | **±0,196** |

La formule usuelle de classe A utilise $|\theta|$ et donne ±0,160 °C à −5 °C. À 23 °C, les deux expressions donnent ±0,196 °C. **Le capteur seul respecte l’exigence de ±0,3 °C à 23 °C.**

## Partie B — Comment transmettre et acquérir l’information température avec un automate situé à plus de 200 mètres ?

### QB.1

#### Solution

| Repère du DRS2 | Organe | Fonction |
|---|---|---|
| A | Sonde de température | **ACQUÉRIR** |
| B | Transmetteur 4–20 mA | **ADAPTER** |
| C | Convertisseur analogique-numérique | **ADAPTER** |
| D | Programme automate | **TRAITER** |
| E | Émission d’un message d’alerte | **COMMUNIQUER** |

### QB.2

#### Solution

| Repère du DRS2 | Réponse |
|---|---|
| F | **RÉSISTANCE** |
| G | **ANALOGIQUE** |
| H | **COURANT** |
| I | **ANALOGIQUE** |

La Pt100 fournit une résistance variable. Le transmetteur délivre un courant dans la plage 4–20 mA.

### QB.3

#### Solution

Le CAN à 12 bits code 4 mA par 0 et 20 mA par $2^{12}-1$, soit 4 095. Pour un courant $I$ exprimé en mA, le code est la partie entière de la valeur interpolée sur cette plage.

$$N=\operatorname{ENT}\!\left[\frac{2^{12}-1}{20-4}(I-4)\right]$$

$$\boxed{N=\operatorname{ENT}\!\left[255{,}9375\,I-1023{,}75\right]}$$

### QB.4

#### Solution

Le DTS3 donne un minimum de **−5 °C** en janvier et décembre, et un maximum de **35 °C** en août. Ce sont $\theta_{\min}$ et $\theta_{\max}$ à reporter.

### QB.5

#### Solution

Les bornes les plus défavorables correspondent à l’intervalle le plus large autorisé par le DRS1.

$$\boxed{\mathrm{valeur1}=\theta_{\min}-5\,^\circ\mathrm{C}}$$

$$\boxed{\mathrm{valeur2}=\theta_{\max}+5\,^\circ\mathrm{C}}$$

On règle donc le transmetteur de **−10 °C à 40 °C**. Les relations du DRS1, avec $\theta$ en °C et $I$ en mA, donnent

$$I=\frac{16\theta+360}{50}$$

$$N=\operatorname{ENT}\!\left[\frac{4095}{16}(I-4)\right]$$

| Température (°C) | Courant (mA) | Code $N$ |
|---|---:|---:|
| −10 | **4,0** | **0** |
| 10 | **10,4** | **1 638** |
| 40 | **20,0** | **4 095** |

### QB.6

#### Solution

La variation d’un code vaut $\Delta N=1$.

$$\Delta\theta=\frac{\Delta N}{81{,}9}$$

$$\boxed{\Delta\theta\approx 0{,}0122\ ^\circ\mathrm{C}}$$

### QB.7

#### Solution

En majorant l’erreur du CAN par un pas de conversion, la somme des erreurs maximales en valeur absolue à 23 °C vaut

$$\delta_{\mathrm{tot}}=\delta_A+\Delta\theta$$

$$\delta_{\mathrm{tot}}\approx (0{,}196+0{,}0122)\ ^\circ\mathrm{C}$$

$$\boxed{\delta_{\mathrm{tot}}\approx 0{,}208\ ^\circ\mathrm{C}}$$

Cette borne est inférieure à 0,3 °C. **Les erreurs étudiées sont compatibles avec le cahier des charges à 23 °C.**

### QB.8

#### Solution

Les six zones demandent trois entrées 4–20 mA chacune, soit **18 entrées**. L’automate en fournit 12. Les six entrées restantes nécessitent **deux modules TXM1** de quatre entrées chacun, avec deux entrées d’extension disponibles.

## Partie C — Comment contrôler le système de déshumidification en fonction des données techniques températures sol, air et l’humidité de chaque zone (1 à 6) ?

### QC.1

#### Solution

Le DTS5 place les sondes d’hygrométrie des zones 1 à 6 sur les broches 13 à 18. Dans la boucle du DRS3, compléter la ligne ainsi.

```text
humidite[i] = hum_vers_N * lectureEntreeAnalogique(broche_automate[i + 12])
```

### QC.2

#### Solution

Le minimum est initialisé avec l’élément d’indice 1. Dans la boucle de 2 à 6 du DRS4, les deux lignes à compléter sont

```text
Si temp_condensation[i] < temp_mini_condensation
Alors temp_mini_condensation = temp_condensation[i]
Fin de Si
```

### QC.3

#### Solution

D’après le DTS5, 0 arrête la roue et 1 la met en marche. Le DRS4 devient

```text
Si temp_mini_sol > temp_mini_condensation + 5
Alors D0 = 0
Sinon D0 = 1
Fin de Si
```

**À l’égalité, la commande active la déshumidification.**

### QC.4

#### Solution

Les mesures de température de l’air et d’humidité relative donnent le point de rosée de chaque zone. La comparaison avec la température locale de la piste identifie les zones à risque. La roue dessiccante abaisse l’humidité de l’air soufflé et la marge de 5 °C permet d’en anticiper l’activation.

Le DRS4 compare deux minima qui peuvent provenir de zones différentes. Par exemple, avec des points de rosée de 8 °C et 15 °C dans deux zones à 14 °C au sol, et des valeurs au moins égales aux minima dans les autres zones, la commande reste à l’arrêt lorsque le minimum sol est 14 °C et que le minimum de condensation est 8 °C. La seconde zone condense. **Pour couvrir le risque dans chaque zone, on compare localement les deux températures, puis on déclenche si au moins une zone atteint sa marge de 5 °C.**

## Partie D — Comment sécuriser le site ?

### QD.1

#### Solution

Le DTS6 cite **la détection de chocs sur la clôture**, **les caméras IP** et **les détecteurs volumétriques aux portails**.

### QD.2

#### Solution

Le seuil de **trois chocs sur sept secondes** écarte un choc accidentel isolé, tel qu’un ballon contre la clôture. Des chocs répétés dans cette durée sont traités comme un indice d’intrusion et provoquent l’émission d’une alerte.

### QD.3

#### Solution

**Un détecteur volumétrique surveille chacun des deux portails.** Après fermeture, ils détectent des mouvements dans les zones d’accès et complètent la détection de chocs sur la clôture.

### QD.4

#### Solution

Après l’acquisition sur 7 000 ms, inscrire **nb_choc >= 3** dans le losange vide. La branche **VRAI** mène à **Détection d’intrusion** et la branche **FAUX** à **Pas de détection d’intrusion**.

### QD.5

#### Solution

**La protection combine la détection sur la clôture et aux portails avec la vérification par caméra.** Le comptage limite les alertes dues à des chocs isolés, le réseau 4G transmet l’information d’intrusion et les vidéos permettent de lever le doute ou de vérifier un événement a posteriori.

## Partie E — Comment visualiser le site et stocker des images vidéo ?

### QE.1

#### Solution

**L’encodage H-264 donne la durée de stockage la plus longue.** À 1 TB, en 1 280 × 1 024 pixels et à 30 images/s, le DTS7 indique 14 jours par caméra en H-264 et 8 jours en MPEG-4.

### QE.2

#### Solution

À la résolution et à la cadence imposées, 1 TB stocke 14 jours pour une caméra en H-264. Les huit caméras pendant trois jours représentent 24 journées-caméra.

$$C_{\min}=\frac{8\times 3}{14}\ \mathrm{TB}$$

$$C_{\min}\approx 1{,}71\ \mathrm{TB}$$

**Il faut choisir un disque de 2 TB**, qui conserve $28/8$ jours, soit **3,5 jours**, avec les huit caméras. Le choix de trois jours permet de revoir un événement récent avec une capacité de 2 TB.

## Bilan

Le type de piste et les dimensions satisfont les critères étudiés. La résultante des forces de pression permet le soulèvement du dôme et trois générateurs PKE420K couvrent le débit de gonflage majoré des fuites. L’instrumentation des six zones permet de suivre le risque de condensation, à partir du point de rosée et de la température de piste. Le traitement reproduit la logique du sujet, dont la portée dépend de l’écart entre les points de rosée locaux. Le suivi vidéo des huit caméras sur trois jours est possible en H-264 avec un disque de 2 TB.

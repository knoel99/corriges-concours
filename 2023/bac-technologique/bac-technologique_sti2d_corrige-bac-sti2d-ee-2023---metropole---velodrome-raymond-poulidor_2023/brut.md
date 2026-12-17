# Bac technologique STI2D — Corrigé — Bac STI2D EE 2023 - Métropole - Vélodrome Raymond Poulidor 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/dc07650c4f064348dc7d62de0d1fb954de75e2f3#diff-fca58a2e2176411f2f5b31308481025874ccdad3433aa2d0482a6c07b510ca47) |

## Présentation du sujet

Le vélodrome Raymond Poulidor, à Bonnac-la-Côte près de Limoges, possède une piste en béton de 250 m. La couverture gonflable permet de l’utiliser toute l’année, à condition de maintenir la toile en place et la piste sèche.

L’épreuve de 4 h comprend **deux parties indépendantes et 48 questions**. La partie commune (2 h 30, 12 points) porte sur la piste, la pression sous le dôme, les débits d’air et la condensation. La partie spécifique Énergie et environnement (1 h 30, 8 points) étudie la soufflerie et son alimentation de secours, l’accès aux tribunes et l’éclairage.

## Partie commune

La piste a d’abord été construite en plein air. La mise en place d’une double toile tendue par surpression a ensuite modifié les conditions d’utilisation de la piste.

## Partie 1 — Le type de piste et les dimensions du vélodrome sont-ils justifiés ?

### Q1.1

#### Solution

Le DT1 permet d’attribuer 1 à la solution la plus favorable pour chaque critère et 0 à l’autre. Le DR1 se complète ainsi.

| Critère | Coefficient | Béton sur remblai | Béton sur ossature |
|---|---:|---:|---:|
| Prix | 5 | 1 | 0 |
| Mise en œuvre | 2 | 0 | 1 |
| Réalisation de vestiaires ou de locaux de stockage | 3 | 0 | 1 |
| Insertion dans le paysage | 4 | 1 | 0 |
| Bilan carbone | 3 | 1 | 0 |
| **Total pondéré** | **17** | **12** | **5** |

$$
\begin{aligned}
N_{\mathrm{remblai}} &= 1\times 5+0\times 2+0\times 3+1\times 4+1\times 3 \\
N_{\mathrm{remblai}} &= 12 \\
N_{\mathrm{ossature}} &= 0\times 5+1\times 2+1\times 3+0\times 4+0\times 3 \\
N_{\mathrm{ossature}} &= 5
\end{aligned}
$$

Le remblai demande un compactage soigné et l’ossature dégage de l’espace sous la piste. Le remblai coûte toutefois moins cher, s’intègre mieux au paysage et nécessite moins de béton, ce qui réduit les émissions liées au matériau. **Avec 12 points contre 5, le béton sur remblai est retenu.**

### Q1.2

#### Solution

- Le pilier **économique** est représenté par le prix de réalisation.
- Le pilier **écologique** est représenté par le bilan carbone.
- Le pilier **sociétal** est représenté par l’insertion dans le paysage, qui influe sur le cadre de vie des riverains.

### Q1.3

#### Solution

Pour une piste de longueur $L$, un demi-tour mesure $L/2$. Le nombre de demi-tours nécessaires pour parcourir la distance $d$ vaut

$$
\begin{aligned}
n &= \frac{d}{L/2} \\
n &= \frac{1\,000}{250/2} \\
n &= 8
\end{aligned}
$$

**Un kilomètre correspond à huit demi-tours, soit quatre tours complets.** Le nombre de demi-tours est entier, comme l’exige la Fédération française de cyclisme.

### Q1.4

#### Solution

Soit $M$ le point du DR2 qui représente le cycliste. À la vitesse maximale de 85 km/h et à l’échelle $k$ de 20 km/h par centimètre, la flèche a pour longueur

$$
\begin{aligned}
\ell &= \frac{V}{k} \\
\ell &= \frac{85}{20}\,\mathrm{cm} \\
\ell &= 4{,}25\,\mathrm{cm}
\end{aligned}
$$

Le vecteur $\vec V_{\mathrm{cycliste/piste}}$ a **pour origine $M$, pour direction la tangente au cercle en $M$ et pour sens le haut de la feuille**. La flèche de **4,25 cm** est perpendiculaire au rayon $OM$, horizontal sur le DR2.

Schéma de report sur le DR2

```text
        ^  V (4,25 cm)
        |
O ------M
```

### Q1.5

#### Solution

La largeur $l$ de 7 m est mesurée sur la pente. La hauteur $h$ de 4,5 m est le côté opposé à l’angle d’inclinaison.

$$
\begin{aligned}
\sin\alpha_p &= \frac{h}{l} \\
\alpha_p &= \arcsin\left(\frac{4{,}5}{7}\right) \\
\alpha_p &\approx 40{,}0^\circ
\end{aligned}
$$

**L’inclinaison est conforme** à l’intervalle de 39,39° à 40,39° du DT2.

### Q1.6

#### Solution

**La piste en béton sur remblai est adaptée au site.** Son prix, son insertion paysagère et son bilan carbone lui donnent l’avantage. La longueur de 250 m permet de courir le kilomètre en quatre tours et le dénivelé de 4,5 m sur les 7 m de piste donne un virage relevé conforme.

## Partie 2 — La pression intérieure est-elle suffisante pour soulever le dôme ?

### Q2.1

#### Solution

Le DT2 donne une masse surfacique $\sigma$ de 2,17 kg/m² et une surface réelle $S$ de 11 158 m² pour la toile.

$$
\begin{aligned}
m &= \sigma S \\
m &= 2{,}17\times 11\,158\,\mathrm{kg} \\
m &= 24\,212{,}86\,\mathrm{kg}
\end{aligned}
$$

Le poids est vertical et dirigé vers le bas. Sa valeur est

$$
\begin{aligned}
P &= mg \\
P &= 24\,212{,}86\times 9{,}81\,\mathrm{N} \\
P &\approx 237\,528\,\mathrm{N}
\end{aligned}
$$

**Le dôme pèse environ 238 kN.**

### Q2.2

#### Solution

La surpression $\Delta p$ exerce une résultante verticale vers le haut. Le DT3 donne la surface projetée horizontalement, soit 7 200 m².

$$
\begin{aligned}
F &= \Delta p\,S_{\mathrm{proj}} \\
F &= 300\times 7\,200\,\mathrm{N} \\
F &= 2\,160\,000\,\mathrm{N}
\end{aligned}
$$

La résultante des deux forces est dirigée vers le haut puisque

$$
F-P\approx 1{,}92\times 10^6\,\mathrm N
$$

**À 300 Pa, la poussée vaut environ 9,1 fois le poids. Les ventilateurs peuvent soulever la toile en l’absence de perturbations extérieures.**

### Q2.3

#### Solution

Le DT4 fait apparaître **le vent**, qui exerce une poussée sur la toile, et **la neige**, dont l’accumulation ajoute une charge sur le dôme.

## Partie 3 — Comment sélectionner les générateurs d’air chaud ?

### Q3.1

#### Solution

Pour une surpression de 300 Pa et une masse volumique de l’air de 1,25 kg/m³, la vitesse aux fuites vaut

$$
\begin{aligned}
V &= \sqrt{\frac{2\Delta p}{\rho_{\mathrm{air}}}} \\
V &= \sqrt{\frac{2\times 300}{1{,}25}}\,\mathrm{m\,s^{-1}}
\end{aligned}
$$

$$
\boxed{V\approx 21{,}91\,\mathrm{m\,s^{-1}}}
$$

### Q3.2

#### Solution

Avec la vitesse arrondie de Q3.1 et la section équivalente $S_f$ de 0,315 m², on obtient

$$
\begin{aligned}
Q_f &= V S_f \\
Q_f &\approx 21{,}91\times 0{,}315\,\mathrm{m^3\,s^{-1}} \\
Q_f &\approx 6{,}90165\,\mathrm{m^3\,s^{-1}}
\end{aligned}
$$

Une heure compte 3 600 secondes. Le débit horaire vaut donc

$$
Q_f\approx 6{,}90165\times 3\,600\,\mathrm{m^3\,h^{-1}}
$$

**Les fuites représentent environ 6,90 m³/s, soit 24 846 m³/h.**

### Q3.3

#### Solution

Les trois générateurs se partagent le débit de gonflage et celui qui compense les fuites.

$$
\begin{aligned}
Q_{\mathrm{unitaire}} &= \frac{Q_{\mathrm{gonflage}}+Q_f}{3} \\
Q_{\mathrm{unitaire}} &\approx \frac{60\,000+24\,846}{3}\,\mathrm{m^3\,h^{-1}} \\
Q_{\mathrm{unitaire}} &\approx 28\,282\,\mathrm{m^3\,h^{-1}}
\end{aligned}
$$

À 300 Pa, le PKE320K ne fournit que 21 800 m³/h. Le premier modèle du DT5 qui convient débite 30 000 m³/h. **Il faut trois PKE420K.** Leur capacité totale de 90 000 m³/h couvre le besoin de 84 846 m³/h.

### Q3.4

#### Solution

Sur le DR3, un signe $+$ représente la pression extérieure et trois signes $+++$ représentent la pression intérieure du dôme.

| Étape | État du sas | Pression à inscrire |
|---|---|---|
| 2 | La porte extérieure vient de se refermer. Le sas conserve la pression atmosphérique. | **+** |
| 3 | La porte intérieure est ouverte. Le sas s’équilibre avec le vélodrome. | **+++** |
| 4 | La porte intérieure vient de se refermer. La surpression est conservée dans le sas. | **+++** |

### Q3.5

#### Solution

L’ouverture décalée des portes empêche une communication directe entre le dôme et l’extérieur. Seul le volume du sas doit être remis en pression à chaque entrée. **Les sas limitent les pertes d’air et donc le débit que les générateurs doivent fournir** pour éviter l’affaissement de la toile. Cette réduction peut permettre de choisir des générateurs de débit nominal plus faible.

## Partie 4 — Comment évaluer le risque de condensation sur la piste ?

### Q4.1

#### Solution

Pour la sonde Pt100, avec $R$ en ohms et $\theta$ en degrés Celsius, on utilise la relation

$$
\theta=\frac{R-100}{0{,}385}
$$

Les deux cases manquantes du DR4 se calculent à partir de 102,7 Ω et 103,1 Ω.

$$
\begin{aligned}
\theta_1 &= \frac{102{,}7-100}{0{,}385}\,^\circ\mathrm C \\
\theta_1 &\approx 7{,}01\,^\circ\mathrm C \\
\theta_2 &= \frac{103{,}1-100}{0{,}385}\,^\circ\mathrm C \\
\theta_2 &\approx 8{,}05\,^\circ\mathrm C
\end{aligned}
$$

| Zone | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| Résistance (Ω) | 102,7 | 103,1 | 102,7 | 102,6 | 102,7 | 102,6 |
| Température du sol (°C) | **7,01** | **8,05** | 7,01 | 6,75 | 7,01 | 6,75 |

### Q4.2

#### Solution

On croise dans le DT7 la température de l’air et l’humidité relative du DT6. En zone 1, à 20,2 °C et 43 % d’humidité, le point de rosée vaut **7,2 °C**. En zone 2, à 21 °C et 42 %, il vaut **7,6 °C**. Les quatre autres valeurs sont données sur le DR4.

La condensation se produit lorsque la température de la piste est inférieure au point de rosée local.

| Zone | Air (°C) | Humidité relative | Sol (°C) | Point de rosée (°C) | Condensation |
|---|---:|---:|---:|---:|---|
| 1 | 20,2 | 43 % | 7,01 | 7,2 | **Oui** |
| 2 | 21,0 | 42 % | 8,05 | 7,6 | **Non** |
| 3 | 20,8 | 42 % | 7,01 | 7,4 | **Oui** |
| 4 | 20,3 | 42 % | 6,75 | 7,0 | **Oui** |
| 5 | 21,6 | 40 % | 7,01 | 7,4 | **Oui** |
| 6 | 21,0 | 41 % | 6,75 | 7,2 | **Oui** |

### Q4.3

#### Solution

La température du sol, celle de l’air et son humidité varient selon l’emplacement. À température d’air identique, le sol est à 8,05 °C en zone 2 et à 6,75 °C en zone 6. **Une mesure limitée à la zone 2 ne détecterait pas la condensation présente dans les cinq autres zones.** Il faut donc surveiller plusieurs points de la piste.

## Partie 5 — Comment éliminer le risque de condensation sur la piste ?

### Q5.1

#### Solution

La roue hygroscopique retient l’eau de l’air destiné au dôme. Un second courant d’air, réchauffé, emporte cette eau vers l’extérieur et régénère la roue. Le DR5 se complète avec la légende **bleu pour l’air humide, vert pour l’air sec**.

| Couleur | Trajet à repasser dans le sens de l’air |
|---|---|
| Bleu | Entrée d’air extérieur → filtre → entrée supérieure gauche de la roue |
| Vert | Sortie supérieure droite de la roue → ventilateur 2 → dôme |
| Bleu | Dérivation supérieure de l’entrée d’air extérieur → réchauffeur → entrée inférieure droite de la roue |
| Bleu | Sortie inférieure gauche de la roue → ventilateur 1 → rejet extérieur |

### Q5.2

#### Solution

Le DR6 désactive la roue si le test suivant est vrai.

$$
T_{\mathrm{sol,min}}>T_{\mathrm{cond,min}}+5\,^\circ\mathrm C
$$

Dans tous les autres cas, la roue est activée.

| Cas | Minimum du sol (°C) | Minimum de condensation (°C) | Seuil majoré (°C) | Test | Activation |
|---|---:|---:|---:|---|---|
| 1 | 14 | 15 | 20 | Faux | **Oui** |
| 2 | 14 | 8 | 13 | Vrai | **Non** |
| 3 | 10 | 8 | 13 | Faux | **Oui** |

### Q5.3

#### Solution

Il faut environ 4 h pour renouveler l’air du vélodrome. **La marge de 5 °C relève le seuil de déclenchement de la roue pour laisser à l’air sec le temps de se diffuser.** Le DR6 commande la roue à partir de deux minima qui peuvent provenir de zones différentes. Le risque de condensation s’évalue dans chaque zone, comme en Q4.2.

## Partie spécifique — Énergie et environnement

Les trois souffleries sont alimentées par le réseau ou, en cas de coupure, par un groupe électrogène. Le maintien de la pression exige une injection continue d’air neuf, même lorsque le chauffage est arrêté.

## Partie A — Comment maintenir gonflé le dôme du vélodrome tous les jours de l’année ?

### QA.1

#### Solution

D’après le DTS1, le ventilateur centrifuge présente deux avantages pour une installation qui fonctionne en permanence près des usagers. **L’investissement est modéré et le fonctionnement relativement silencieux.**

### QA.2

#### Solution

Les six cadres vides du DRS1 se remplissent en suivant la puissance depuis le disjoncteur jusqu’à l’air soufflé.

| Liaison | Nature de l’énergie |
|---|---|
| Disjoncteur-sectionneur → contacteur | **Électrique** |
| Contacteur → variateur de fréquence | **Électrique** |
| Variateur → moteur asynchrone (repère 1) | **Électrique** |
| Moteur → poulies et courroie (repère 2) | **Mécanique** |
| Poulies et courroie → ventilateur centrifuge | **Mécanique** |
| Ventilateur → échangeur de chaleur (repère 3) | **Fluidique** |

Le brûleur apporte à l’échangeur de l’énergie thermique. L’air quitte l’échangeur avec de l’énergie fluidique et thermique.

### QA.3

#### Solution

Pour un générateur à débit maximal, le DTS2 indique 30 000 m³/h et un gain de pression de 300 Pa. Le débit exprimé en mètres cubes par seconde vaut

$$
\begin{aligned}
q_v &= \frac{30\,000}{3\,600}\,\mathrm{m^3\,s^{-1}} \\
q_v &\approx 8{,}33\,\mathrm{m^3\,s^{-1}}
\end{aligned}
$$

En négligeant les pertes de charge, la puissance du flux d’air est

$$
\begin{aligned}
P_v &= q_v\,\Delta P_t \\
P_v &= \frac{30\,000}{3\,600}\times 300\,\mathrm W
\end{aligned}
$$

$$
\boxed{P_v=2\,500\,\mathrm W}
$$

### QA.4

#### Solution

Le DTS2 donne une puissance électrique absorbée de 12,41 kW et une puissance utile du moteur de 11 kW. Dans le tableau du DRS1, les puissances sont demandées en watts.

| Repère | Puissance | Valeur |
|---|---|---:|
| 1 | Électrique à l’entrée du moteur | **12 410 W** |
| 2 | Mécanique sur l’arbre du moteur | **11 000 W** |
| 3 | Fluidique communiquée à l’air | 2 500 W |

### QA.5

#### Solution

La transmission par poulies et courroie reçoit la puissance mécanique $P_2$. Son rendement vaut 0,93.

$$
\begin{aligned}
P_{\mathrm{transmise}} &= \eta_{\mathrm{transmission}}P_2 \\
P_{\mathrm{transmise}} &= 0{,}93\times 11\,000\,\mathrm W
\end{aligned}
$$

$$
\boxed{P_{\mathrm{transmise}}=10\,230\,\mathrm W}
$$

### QA.6

#### Solution

Le ventilateur reçoit la puissance mécanique transmise par la courroie et fournit la puissance fluidique $P_v$.

$$
\begin{aligned}
\eta_{\mathrm{ventilateur}} &= \frac{P_v}{P_{\mathrm{transmise}}} \\
\eta_{\mathrm{ventilateur}} &= \frac{2\,500}{10\,230}
\end{aligned}
$$

$$
\boxed{\eta_{\mathrm{ventilateur}}\approx 24{,}4\,\%}
$$

### QA.7

#### Solution

Pour la référence **699.B13214**, le DTS3 indique trois calibres de pleine échelle, 100, 300 et 500 Pa. Le préréglage médian B et la plage de 0 à 100 % donnent **une mesure de 0 à 300 Pa** de surpression par rapport à l’extérieur. La consigne de 300 Pa correspond à la fin d’échelle de ce calibre. Pour mesurer au-delà de 300 Pa et jusqu’à 500 Pa, il faut sélectionner le calibre supérieur. Le dernier chiffre 4 désigne **un signal analogique en courant de 4 à 20 mA**, ici linéaire.

### QA.8

#### Solution

La soufflerie fonctionne pendant 365 jours de 24 h, soit 8 760 h. Le DTS4 donne une énergie annuelle de 51 542 kWh.

$$
\begin{aligned}
P_{\mathrm{moy}} &= \frac{E_{\mathrm{an}}}{t_{\mathrm{an}}} \\
P_{\mathrm{moy}} &= \frac{51\,542}{8\,760}\,\mathrm{kW}
\end{aligned}
$$

$$
\boxed{P_{\mathrm{moy}}\approx 5{,}88\,\mathrm{kW}}
$$

### QA.9

#### Solution

Au tarif $c$ de 0,173 € par kWh, le coût journalier moyen s’obtient avec l’énergie consommée en une année.

$$
\begin{aligned}
E_{\mathrm{jour}} &= \frac{E_{\mathrm{an}}}{365} \\
E_{\mathrm{jour}} &\approx 141{,}21\,\mathrm{kWh} \\
C_{\mathrm{jour}} &= c\,E_{\mathrm{jour}} \\
C_{\mathrm{jour}} &= 0{,}173\times\frac{51\,542}{365}\,\mathrm{EUR}
\end{aligned}
$$

**La mise sous pression coûte en moyenne 24,43 € par jour.**

### QA.10

#### Solution

Le DTS5 indique une puissance apparente nominale de 100 kVA. En régime sinusoïdal, la puissance active correspondante est

$$
\begin{aligned}
P_n &= S_n\cos\varphi \\
P_n &= 100\times 0{,}85\,\mathrm{kW}
\end{aligned}
$$

$$
\boxed{P_n=85\,\mathrm{kW}}
$$

### QA.11

#### Solution

Portes fermées, les 24 000 m³/h d’air neuf nécessitent 5 100 W. Le taux de charge s’obtient en rapportant cette puissance à la puissance active nominale.

$$
\begin{aligned}
\tau &= \frac{P_{\text{demandée}}}{P_n} \\
\tau &= \frac{5\,100}{85\,000}
\end{aligned}
$$

$$
\boxed{\tau=6\,\%}
$$

### QA.12

#### Solution

À 6 % de charge, la courbe du DTS5 donne une consommation horaire $q_c$ d’environ 7,5 L/h. Avec le réservoir plein de 1 100 L, l’autonomie vaut

$$
\begin{aligned}
t &= \frac{V_{\text{réservoir}}}{q_c} \\
t &\approx \frac{1\,100}{7{,}5}\,\mathrm h \\
t &\approx 146{,}7\,\mathrm h
\end{aligned}
$$

**L’autonomie est d’environ 6,1 jours, supérieure aux cinq jours exigés** (120 h), tant que les portes restent fermées et que la charge reste celle de QA.11.

## Partie B — Comment permettre aux personnes à mobilité réduite d’accéder aux tribunes ?

### QB.1

#### Solution

Le trajet entre le parking et les tribunes ne comporte que deux niveaux séparés de 3 m. **L’ascenseur hydraulique convient à cette faible élévation et à l’espace restreint.** Sa vitesse modérée, son fonctionnement silencieux et la douceur de ses déplacements sont adaptés à l’accueil des personnes à mobilité réduite.

### QB.2

#### Solution

Le DTS7 indique une course totale de 3 240 mm pour le vérin télescopique, soit 3,24 m. L’excédent de course par rapport au dénivelé $H$ est

$$
\begin{aligned}
\Delta L &= L_{\mathrm{course}}-H \\
\Delta L &= (3{,}24-3{,}00)\,\mathrm m \\
\Delta L &= 0{,}24\,\mathrm m
\end{aligned}
$$

**La course suffit pour atteindre les tribunes, avec 24 cm de marge.**

### QB.3

#### Solution

Sur le DRS2, l’élément à entourer en rouge est **la pompe hydraulique de 12 L/min**. C’est le cercle contenant un triangle plein dirigé vers la droite, sous le moteur électrique. La pompe aspire l’huile du réservoir et la refoule vers le circuit.

### QB.4

#### Solution

Le limiteur de pression placé en dérivation au refoulement de la pompe est taré à **50 bar**, soit **5 MPa**. À cette pression, il permet le retour de l’huile au réservoir et limite ainsi la pression du circuit.

### QB.5

#### Solution

Sur le DRS2, le tracé bleu de montée suit le trajet **réservoir → pompe → clapet anti-retour du bloc → passage libre du limiteur de débit → clapet parachute → chambre du vérin**.

Dans le limiteur, l’huile passe par le clapet de la branche supérieure. Le distributeur 2/2 est fermé. Le remplissage de la chambre fait sortir la tige et monter la cabine.

### QB.6

#### Solution

Sur le DRS3, le tracé bleu de descente suit le trajet **chambre du vérin → clapet parachute → étranglement réglable du limiteur de débit → distributeur 2/2 ouvert → réservoir**.

Le clapet de la branche supérieure du limiteur se ferme dans ce sens. Le clapet anti-retour du bloc empêche le reflux vers la pompe. Sous le poids de la cabine, la tige rentre.

### QB.7

#### Solution

Il faut entourer en rouge **le limiteur de débit unidirectionnel**, placé à gauche du clapet parachute sur le DRS3. Son étranglement réglable fixe le débit de retour et donc la vitesse de descente.

### QB.8

#### Solution

Le vérin est à simple effet avec rappel par gravité. Le distributeur 2/2 comporte une commande manuelle de secours qui permet le retour de l’huile au réservoir sans alimenter la bobine. **Le poids de la cabine assure la descente jusqu’au parking, à vitesse limitée, sans faire tourner la pompe.**

## Partie C — Comment diminuer la consommation électrique de l’éclairage ?

### QC.1

#### Solution

Les fiches DTS9 et DTS10 donnent le flux lumineux des modules LED pour les deux types d’appareils. **L’éclairage direct et l’éclairage indirect utilisent des diodes électroluminescentes (LED).**

### QC.2

#### Solution

Pour un luminaire indirect du DTS10, l’efficacité lumineuse est le rapport du flux lumineux $\Phi$ à la puissance électrique consommée $P$.

$$
\begin{aligned}
e &= \frac{\Phi}{P} \\
e &= \frac{57\,600}{402}\,\mathrm{lm\,W^{-1}} \\
e &\approx 143{,}3\,\mathrm{lm\,W^{-1}}
\end{aligned}
$$

Cette valeur se situe entre 135 et 160 lm/W. **Le luminaire est de classe D**, correspondant à l’ancienne classe A++ selon le DTS11. Il produit un flux élevé par watt consommé, sans atteindre le seuil de la classe C.

### QC.3

#### Solution

On note $n_i$ et $n_d$ les nombres de luminaires indirects et directs allumés dans chaque scénario du DTS12. Les puissances et les flux des appareils s’ajoutent séparément.

$$
\begin{aligned}
P_{\mathrm{tot}} &= n_i P_i+n_d P_d \\
\Phi_{\mathrm{tot}} &= n_i\Phi_i+n_d\Phi_d
\end{aligned}
$$

| Mode | Luminaires allumés | Puissance (W) | Flux lumineux (lm) |
|---|---|---:|---:|
| 300 lx | 68 indirects, aucun direct | $68\times 402$ | $68\times 57\,600$ |
| **Total à 300 lx** | **68** | **27 336** | **3 916 800** |
| 1 000 lx | 144 indirects | $144\times 402$ | $144\times 57\,600$ |
| 1 000 lx | 56 directs | $56\times 197$ | $56\times 21\,900$ |
| **Total à 1 000 lx** | **200** | **68 920** | **9 520 800** |

En mode 1 000 lx, les deux contributions se répartissent ainsi.

$$
\begin{aligned}
P_{1000} &= (57\,888+11\,032)\,\mathrm W \\
\Phi_{1000} &= (8\,294\,400+1\,226\,400)\,\mathrm{lm}
\end{aligned}
$$

### QC.4

#### Solution

La puissance de référence est celle du mode 1 000 lx. La fraction économisée vaut

$$
\begin{aligned}
r &= \frac{P_{1000}-P_{300}}{P_{1000}} \\
r &= \frac{68\,920-27\,336}{68\,920} \\
r &\approx 0{,}6034
\end{aligned}
$$

**Le passage à 300 lx économise 41 584 W, soit 60,3 % de la puissance initiale.**

### QC.5

#### Solution

Le DTS13 indique un éclairement moyen de **994 lx**, soit 6 lx de moins que les 1 000 lx exigés. L’éclairement varie de 705 à 1 330 lx. L’uniformité vaut

$$
\begin{aligned}
U_0 &= \frac{E_{\min}}{E_{\mathrm{moy}}} \\
U_0 &= \frac{705}{994} \\
U_0 &\approx 0{,}71
\end{aligned}
$$

Le seuil d’uniformité de 0,70 est respecté. **L’éclairement moyen reste insuffisant pour valider la catégorie 2 sur cette simulation.**

### QC.6

#### Solution

La double membrane transmet une fraction $t$ de 3 % de l’éclairement extérieur. La borne basse d’une journée ensoleillée est de 35 000 lx.

$$
\begin{aligned}
E_{\mathrm{int,min}} &= t\,E_{\mathrm{ext,min}} \\
E_{\mathrm{int,min}} &= 0{,}03\times 35\,000\,\mathrm{lx}
\end{aligned}
$$

$$
\boxed{E_{\mathrm{int,min}}=1\,050\,\mathrm{lx}}
$$

### QC.7

#### Solution

On suppose que les 1 958 h ensoleillées coïncident avec des heures d’utilisation, et que l’énergie et la facture sont proportionnelles au temps d’éclairage. La fraction d’heures économisées est

$$
\begin{aligned}
f &= \frac{t_{\mathrm{soleil}}}{t_{\mathrm{utilisation}}} \\
f &= \frac{1\,958}{3\,000} \\
f &\approx 65{,}27\,\%
\end{aligned}
$$

En conservant le rapport exact, les économies annuelles sont

$$
\begin{aligned}
\Delta E &= f E_{\mathrm{an}} \\
\Delta E &= \frac{1\,958}{3\,000}\times 89\,542\,\mathrm{kWh} \\
\Delta C &= f C_{\mathrm{an}} \\
\Delta C &= \frac{1\,958}{3\,000}\times 14\,865\,\mathrm{EUR}
\end{aligned}
$$

**L’économie estimée atteint 58 441 kWh et 9 702 € par an.** Avec une part arrondie d’emblée à 65 %, on obtient environ 58 202 kWh et 9 662 €.

### QC.8

#### Solution

Les LED indirectes produisent 143,3 lm/W, mais une partie de leur flux se perd à la réflexion sur la toile. La forme du dôme limite les positions possibles des luminaires. Le plein éclairage artificiel reste légèrement insuffisant pour la compétition, alors que la lumière du jour peut suffire à elle seule pendant les heures ensoleillées.

**Des capteurs d’éclairement répartis sur la piste permettraient de choisir le palier le plus économique compatible avec l’activité.** Parmi les modes 0, 300, 700 et 1 000 lx, la commande retiendrait celui qui, avec la lumière du jour, permet d’atteindre les critères de l’activité. Pour l’entraînement sans spectateurs, les lampes resteraient éteintes dès que l’apport naturel atteint à lui seul 300 lx. En compétition, il faut vérifier que l’éclairement total obtenu atteint une moyenne d’au moins 1 000 lx et une uniformité d’au moins 0,70.

Pour les compétitions sans apport solaire, il faudrait aussi ajuster la répartition des faisceaux et vérifier à nouveau les deux critères de la catégorie 2.

## Bilan

La piste sur remblai respecte les contraintes de longueur et d’inclinaison. Les trois PKE420K assurent le gonflage étudié, les sas limitent les pertes et la marge de commande de la roue déshydratante sert à anticiper le risque de rosée. Portes fermées, le groupe de secours tient plus de cinq jours. Le vérin permet l’accès aux tribunes et le retour par gravité. Pour l’éclairage, l’économie réalisable dépend des heures de pratique en plein jour et de l’éclairement effectivement mesuré sur la piste.

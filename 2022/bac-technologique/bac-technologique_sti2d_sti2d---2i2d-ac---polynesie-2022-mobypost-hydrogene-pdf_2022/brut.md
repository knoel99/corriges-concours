# Bac technologique STI2D — 2I2D AC, Polynésie 2022 — MobyPost et l’hydrogène · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3724d01834814c1157ca434f2b8637369f0fabee#diff-2b18ceb037faaa3a3550e17851837be446d5a397f5ab01319c300fa9900ec5f9) |

## Présentation du sujet

L’épreuve de 4 h associe une partie commune sur la filière hydrogène (12 points, 2 h 30 indicatives) et une partie Architecture et Construction sur le centre de dialyse de Kamsar (8 points, 1 h 30 indicative). Dans la partie commune, les parties 1, 2 et 4 sont obligatoires. Les parties 3 et 5 correspondent aux deux choix proposés. Les deux choix sont corrigés ci-dessous.

## Partie commune — L’hydrogène, vecteur énergétique d’avenir ?

**Partie 1 — Pourquoi utiliser la technologie à hydrogène dans une démarche de développement durable ?**

### Q1.1

#### Solution

Le DT1.1 indique une **réduction mondiale de 60 % des émissions de CO₂ à l’horizon 2050**. La Poste peut réduire ses émissions en remplaçant des véhicules thermiques par des véhicules électriques à pile à combustible. En fonctionnement, la pile produit de l’électricité à partir d’hydrogène et de dioxygène et rejette de l’eau. La production locale d’hydrogène par électrolyse alimentée par des panneaux photovoltaïques limite également les émissions liées à sa fabrication.

### Q1.2

#### Solution

Le DT1.2 prévoit **165 millions de tonnes d’hydrogène pur par an pour la mobilité en 2050**. En additionnant les six applications, la demande totale $D_{\text{tot}}$ vaut, en millions de tonnes par an,

$$
D_{\text{tot}} = 75 + 68 + 165 + 83 + 120 + 68
$$

soit 579 millions de tonnes par an. La part de la mobilité est le rapport de la demande de ce secteur à la demande totale.

$$
p_{\text{mobilité}} = \frac{165}{579}
$$

$$
\boxed{p_{\text{mobilité}} \simeq 28{,}5\,\%}
$$

### Q1.3

#### Solution

Le DT1.3 présente les **énergies fossiles** (gaz naturel, charbon, pétrole), **l’énergie nucléaire** et les **énergies renouvelables** (hydraulique, éolien, solaire, géothermie et biomasse). Le schéma indique également des voies de production biologique.

L’utilisation d’une ressource fossile peut entraîner des **émissions de CO₂ lors de la fabrication de l’hydrogène**, par exemple lors du vaporeformage du gaz naturel. Le bilan carbone dépend ainsi de la filière de production.

**Partie 2 — Quels sont les éléments à prendre en compte pour satisfaire le déploiement de la technologie hydrogène de l’entreprise La Poste ?**

### Q2.1

#### Solution

D’après le DT1.4, MAHYTEC propose le **stockage d’hydrogène gazeux comprimé à haute pression** en réservoir composite et le **stockage à basse pression sous forme d’hydrures métalliques**, dit stockage solide.

### Q2.2

#### Solution

Le diagramme DT1.5 donne les caractéristiques suivantes.

| Technologie | Nombre de réservoirs | Volume unitaire | Volume total | Pression par réservoir |
| --- | ---: | ---: | ---: | ---: |
| Hydrogène gazeux comprimé | 1 | 850 L | **850 L** | **28 bar** |
| Hydrures métalliques | 2 | 5 L | **10 L** | **3 bar** |

### Q2.3

#### Solution

La station produit l’hydrogène avec un **électrolyseur d’eau à membrane échangeuse de protons (PEM), HyProvide P1**. Il utilise de l’électricité pour décomposer l’eau en dihydrogène et dioxygène.

**Partie 3 (choix 1) — Quel est le rendement de la chaîne d’hydrogène « Power-to-H2-to-Power » ?**

### Q3.1

#### Solution

Le DT1.6 indique un débit massique $\dot m_{\mathrm{H_2}}$ de **0,08988 kg d’hydrogène par heure** et une puissance électrique $P$ de **5,5 kW**. Pour une durée $t$ d’une heure, l’énergie consommée vaut

$$
E_{\text{1 h}} = Pt
$$

$$
\boxed{E_{\text{1 h}} = 5{,}5\,\mathrm{kWh}}
$$

La masse produite sur cette durée est de 0,08988 kg. En divisant l’énergie consommée par la masse produite, on obtient

$$
E_{\text{électrolyseur}} = \frac{P}{\dot m_{\mathrm{H_2}}}
$$

$$
\boxed{E_{\text{électrolyseur}} \simeq 61{,}2\,\mathrm{kWh/kg_{H_2}}}
$$

### Q3.2

#### Solution

Sur le DR1.1, inscrire **61,2 kWh** dans le cadre « Électricité initiale » et **0,7 kWh** sur la branche « Détente ». Le diagramme est établi pour **1 kg d’hydrogène**.

### Q3.3

#### Solution

Le DT1.7 donne la consommation massique $C_{\mathrm{PAC}}$ de l’AIRCELL 1000 ACS.

$$
\boxed{C_{\mathrm{PAC}} = 65\,\mathrm{g_{H_2}/kWh}}
$$

$$
C_{\mathrm{PAC}} = 0{,}065\,\mathrm{kg_{H_2}/kWh}
$$

L’énergie électrique produite par kilogramme est l’inverse de cette consommation spécifique.

$$
E_{\mathrm{PAC}} = \frac{1}{C_{\mathrm{PAC}}}
$$

$$
\boxed{E_{\mathrm{PAC}} \simeq 15{,}4\,\mathrm{kWh/kg_{H_2}}}
$$

Reporter **15,4 kWh** dans le cadre « Électricité PàC » du DR1.1.

### Q3.4

#### Solution

À 100 % de la puissance nominale, le DT1.8 donne un rendement $\eta_{\mathrm{PAC}}$ d’environ **52 %**. Le diagramme donne une énergie entrante de 29,6 kWh pour 1 kg d’hydrogène.

$$
E_{\text{pertes}} = (1-\eta_{\mathrm{PAC}})E_{\text{entrante}}
$$

$$
E_{\text{pertes}} = 0{,}48 \times 29{,}6\,\mathrm{kWh}
$$

$$
\boxed{E_{\text{pertes}} \simeq 14{,}2\,\mathrm{kWh}}
$$

Inscrire **14,2 kWh** sur la branche « Pertes PàC ».

### Q3.5

#### Solution

L’énergie électrique finale tient compte des rendements du convertisseur DC/DC et de l’ensemble onduleur-transformateur.

$$
E_{\text{finale}} = E_{\mathrm{PAC}}\,\eta_{\mathrm{DC/DC}}\,\eta_{\mathrm{DC/AC}}
$$

$$
E_{\text{finale}} \simeq 15{,}38 \times 0{,}98 \times 0{,}95\,\mathrm{kWh/kg_{H_2}}
$$

On obtient environ 14,3 kWh par kilogramme d’hydrogène. Le rendement de la chaîne est donc

$$
\eta = \frac{E_{\text{finale}}}{E_{\text{électrolyseur}}}
$$

$$
\eta \simeq \frac{14{,}3}{61{,}2}
$$

$$
\boxed{\eta \simeq 23{,}4\,\%}
$$

Ce résultat concorde avec le DR1.1. Les deux pertes principales sont celles de **l’électrolyseur (30,9 kWh)** et de **la pile à combustible (14,2 kWh)** pour 1 kg d’hydrogène. La chaîne restitue ainsi moins du quart de l’énergie électrique initiale.

**Partie 4 — Quelle est l’autonomie d’un véhicule à hydrogène MobyPost et quels sont ses avantages ?**

### Q4.1

#### Solution

Les deux véhicules ont les mêmes paramètres pour le calcul WLTP. Le DT1.10 donne, avec les unités du DT1.11,

$$
E_u = 19{,}2\,SC_x + 0{,}82\,C_rm + 0{,}011\,m
$$

$$
E_u = (19{,}2 \times 0{,}65 + 0{,}82 \times 0{,}012 \times 685 + 0{,}011 \times 685)\,\mathrm{MJ}
$$

On obtient 26,7554 MJ, soit environ **26,8 MJ pour 100 km**. Comme 1 kWh vaut 3,6 MJ, on divise la valeur non arrondie par 3,6.

$$
\boxed{E_u \simeq 7{,}43\,\mathrm{kWh}\ \text{pour }100\,\mathrm{km}}
$$

### Q4.2

#### Solution

Le DT1.12 donne 65 kg de batteries, 5,2 kg pour la pile, 5,1 kg pour son système de refroidissement et 1,8 kg pour le convertisseur DC/DC. Les équipements DC/AC sont identiques sur les deux véhicules. Le DR1.2 fixe à 130 kg le total des masses à comparer.

$$
m_{\text{réservoirs}} = m_{\text{total}} - m_{\text{batteries}} - m_{\text{pile et refroidissement}} - m_{\mathrm{DC/DC}}
$$

$$
m_{\text{réservoirs}} = (130-65-10{,}3-1{,}8)\,\mathrm{kg}
$$

$$
\boxed{m_{\text{réservoirs}} = 52{,}9\,\mathrm{kg}}
$$

| Équipement du DR1.2 | Véhicule à batteries | Véhicule à pile à combustible |
| --- | ---: | ---: |
| Batteries | 130 kg | 65 kg |
| Réservoirs à hydrures | Non équipé | **52,9 kg** |
| Pile et système de refroidissement | Non équipé | 10,3 kg |
| Convertisseurs DC/AC | Équipements identiques | Équipements identiques |
| Convertisseur DC/DC | Non équipé | 1,8 kg |
| Total des masses comparées | 130 kg | 130 kg |

### Q4.3

#### Solution

La masse des réservoirs vides étant négligée, on assimile les 52,9 kg à la masse d’hydrure. Avec la capacité massique de stockage $c_{\text{stock}}$, la masse de dihydrogène vaut

$$
m_{\mathrm{H_2}} = c_{\text{stock}}\,m_{\text{hydrures}}
$$

$$
m_{\mathrm{H_2}} = 9 \times 52{,}9\,\mathrm{g}
$$

$$
\boxed{m_{\mathrm{H_2}} = 476{,}1\,\mathrm{g}}
$$

La masse utilisable est de 0,4761 kg. Si $e_{\mathrm{H_2}}$ désigne le pouvoir énergétique massique du dihydrogène, alors

$$
E_{\text{stockée}} = m_{\mathrm{H_2}}\,e_{\mathrm{H_2}}
$$

$$
E_{\text{stockée}} = 0{,}4761\times 33\,\mathrm{kWh}
$$

$$
\boxed{E_{\text{stockée}} \simeq 15{,}7\,\mathrm{kWh}}
$$

$$
E_{\text{roues}} = \eta E_{\text{stockée}}
$$

$$
E_{\text{roues}} \simeq 0{,}32\times 15{,}7\,\mathrm{kWh}
$$

$$
\boxed{E_{\text{roues}} \simeq 5{,}0\,\mathrm{kWh}}
$$

### Q4.4

#### Solution

Avec les valeurs imposées, les deux sources embarquées fournissent ensemble **9,6 kWh utiles**. Pour une consommation utile de 7,5 kWh sur la distance de référence $d_{\text{réf}}$ de 100 km, l’autonomie vaut

$$
d = d_{\text{réf}}\frac{E_{\text{pile}} + E_{\text{batteries}}}{E_{100}}
$$

$$
d = 100\frac{5+4{,}6}{7{,}5}\,\mathrm{km}
$$

$$
\boxed{d = 128\,\mathrm{km}}
$$

Cette valeur est celle du modèle comparatif WLTP de la partie 4.

### Q4.5

#### Solution

L’hydrogène peut **prolonger l’autonomie**. Dans le modèle à masse totale comparable, sa réserve apporte 5 kWh utiles en plus de la réserve de la batterie embarquée. Le DT1.13 souligne aussi le **remplissage rapide**, le faible effet des conditions climatiques sur l’usage et l’adaptation à une large gamme de puissances. La propulsion électrique fournit un couple rapidement, fonctionne avec un bon rendement à bord et est silencieuse. Les émissions directes de CO₂ à l’usage sont nulles et l’hydrogène peut être produit localement, comme sur les plateformes de La Poste. Le bilan énergétique complet dépend du mode de production et des conversions.

**Partie 5 (choix 2) — Quelles perspectives énergétiques apporte l’utilisation de cette station à hydrogène sur un site isolé ?**

### Q5.1

#### Solution

De juin à septembre, les irradiations journalières moyennes du DT1.14 sont respectivement 5,62, 5,37, 4,91 et 4,03 kWh/m². La valeur minimale est celle de **septembre, 4,03 kWh/m² par jour**.

Avec la surface totale $S$ des panneaux et leur rendement $\eta_{\mathrm{PV}}$, l’énergie électrique journalière en sortie des panneaux vaut

$$
E_{\mathrm{PV}} = I_{\min} S \eta_{\mathrm{PV}}
$$

$$
E_{\mathrm{PV}} = 4{,}03\times 9{,}8\times 0{,}204\,\mathrm{kWh}
$$

$$
\boxed{E_{\mathrm{PV}} \simeq 8{,}06\,\mathrm{kWh}}
$$

À la sortie du local technique, il reste

$$
E_{\text{usages}} = \eta_{\text{local}}E_{\mathrm{PV}}
$$

$$
E_{\text{usages}} \simeq 0{,}70\times 8{,}06\,\mathrm{kWh}
$$

$$
\boxed{E_{\text{usages}} \simeq 5{,}64\,\mathrm{kWh}}
$$

### Q5.2

#### Solution

Avec **5,64 kWh produits pour 5,5 kWh consommés**, les besoins sont couverts pour la journée moyenne du mois le moins irradié de la période d’ouverture. La marge est de seulement 0,14 kWh par jour. Pendant plusieurs journées de faible ensoleillement, l’énergie photovoltaïque peut être insuffisante. Une **plus grande capacité de stockage** permet de reporter des excédents de production vers ces journées.

### Q5.3

#### Solution

Le DT1.15 indique deux réservoirs de 2,3 kg, soit **4,6 kg d’hydrogène**, et une consommation de **65 g d’hydrogène par kWh** pour la pile. L’énergie électrique produite à la sortie de la pile est

$$
E_{\text{pile}} = \frac{m_{\mathrm{H_2}}}{C_{\mathrm{PAC}}}
$$

$$
E_{\text{pile}} = \frac{4\,600}{65}\,\mathrm{kWh}
$$

$$
\boxed{E_{\text{pile}} \simeq 70{,}8\,\mathrm{kWh}}
$$

### Q5.4

#### Solution

Le rendement de 72 % s’applique de la sortie de la pile jusqu’aux usages. Avec les réservoirs pleins et pour une autonomie assurée par le stock seul,

$$
E_{\text{disponible}} = \eta_{\text{global}} E_{\text{pile}}
$$

$$
E_{\text{disponible}} \simeq 0{,}72\times 70{,}8\,\mathrm{kWh}
$$

$$
\boxed{E_{\text{disponible}} \simeq 51{,}0\,\mathrm{kWh}}
$$

En appelant $E_j$ le besoin journalier, l’autonomie du stock vaut

$$
N = \frac{E_{\text{disponible}}}{E_j}
$$

$$
N \simeq \frac{51{,}0}{5{,}5}
$$

$$
\boxed{N \simeq 9{,}3\,\text{jours}}
$$

**Cette autonomie est inférieure à l’objectif de 11 à 12 jours.**

### Q5.5

#### Solution

Une solution consiste à **augmenter la masse d’hydrogène stockée**. Pour $N$ jours, en conservant la consommation spécifique de la pile et le rendement de la chaîne aval, la masse requise vaut

$$
m_{\mathrm{H_2,req}} = \frac{N E_j C_{\mathrm{PAC}}}{\eta_{\text{global}}}
$$

Il faut environ **5,46 kg pour 11 jours** et **5,96 kg pour 12 jours**, soit une capacité totale d’environ **6,0 kg** pour couvrir 12 jours. Il faut pouvoir remplir cette réserve pendant la fermeture du refuge.

## Partie spécifique — Architecture et Construction — Centre de dialyse de Guinée

**Partie A — Validation du choix de l’ombrière et de ses caractéristiques**

### QA.1

#### Solution

Sur le DR2.1, compléter les cadres comme suit.

| Cadre | Élément à inscrire |
| --- | --- |
| En haut à droite, flèche vers la couverture quadrillée | **Panneaux photovoltaïques** |
| En dessous, flèche vers le poteau en rive | **Ombrière** |
| À gauche, flèche vers le conteneur abrité | **Salle de dialyse** |
| Premier cadre près du module de droite, flèche vers les cylindres | **Réservoirs d’hydrogène** |
| Dernier cadre, flèche vers le module sous les réservoirs | **Production d’énergie** |

### QA.2

#### Solution

La carte du DT2.1 associe Kamsar au code **Am**, soit un **climat tropical de mousson**. Selon ce document, le climat tropical (A) se caractérise par des températures mensuelles moyennes supérieures à 18 °C, l’absence de saison hivernale et des précipitations annuelles supérieures à l’évaporation annuelle. Pour le régime de mousson (m), les précipitations annuelles dépassent 1 500 mm et le mois le plus sec reçoit moins de 60 mm. Le DT2.2 confirme ces deux seuils avec 2 049 mm par an et des mois secs à 0 mm.

### QA.3

#### Solution

On peut **installer une ombrière au-dessus des conteneurs** pour intercepter le rayonnement direct sur la toiture et **poser des brise-soleil extérieurs sur les façades exposées** pour protéger les parois et les ouvertures.

### QA.4

#### Solution

Le DT2.2 donne des températures mensuelles moyennes de **25,3 à 27,4 °C** et des moyennes des maximales de **27,3 à 31,7 °C**. La chaleur persiste pendant la saison sèche et la saison des pluies. **L’ombrière doit donc protéger le bâtiment toute l’année** pour limiter les apports solaires et les besoins de climatisation.

### QA.5

#### Solution

Sur le DT2.3, on repère les intersections de chaque trajectoire avec l’horizontale d’élévation nulle. Les heures sont estimées à partir des repères horaires voisins. L’élévation se lit au point de 13 h et celle de juin est confirmée par la coupe du DR2.2.

| Ligne du DR2.2 | 21 juin | 21 décembre |
| --- | --- | --- |
| Lever du Soleil | **Vers 6 h 40** | **Vers 7 h 15** |
| Coucher du Soleil | **Vers 19 h 20** | **Vers 18 h 40** |
| Élévation à 13 h | **77°, Soleil au nord** | **55°, Soleil au sud** |

### QA.6

#### Solution

Sur le DR2.2, placer l’origine du tracé au bord sud de l’ombrière, du côté bas à 3 m du sol. Tracer le rayon à **55° par rapport à l’horizontale**, du bord de toiture vers le sol en direction du nord. La limite d’ombre est l’intersection de ce rayon avec le sol.

Le schéma place le bord de toiture en B, le pied de sa verticale en V et la limite d’ombre sur le sol en T.

```text
Nord (salle)                         Sud
                         B *
                          /|
                        /  | 3 m
                      /    |
Sol -----------------T-----V--------------
```

Mesurer la distance horizontale de ce point au pied de la verticale du bord sud. Environ **2,1 cm à l’échelle 1/100** correspondent à un **surplomb minimal d’environ 2,1 m au sud**, pour le cas étudié à 13 h.

### QA.7

#### Solution

Dans le triangle rectangle de la coupe, la hauteur $h$ de 3 m est le côté opposé à l’angle $\alpha$ et le surplomb $L_s$ est le côté adjacent.

$$
\tan\alpha = \frac{h}{L_s}
$$

$$
L_s = \frac{h}{\tan\alpha}
$$

$$
L_s = \frac{3}{\tan(55^\circ)}\,\mathrm{m}
$$

$$
\boxed{L_s \simeq 2{,}10\,\mathrm{m}}
$$

### QA.8

#### Solution

| Date de la simulation à 13 h | Numéro sur le DR2.3 | Sens de projection de l’ombre |
| --- | ---: | --- |
| 21 mars et 21 septembre | **2** | Léger décalage vers le nord, Soleil à 80° au sud |
| 21 juin | **3** | Décalage vers le sud, Soleil à 77° au nord |
| 21 décembre | **1** | Décalage vers le nord plus marqué, Soleil à 55° au sud |

La salle doit être en retrait sous l’ombrière. Côté sud, le cas dimensionnant est le 21 décembre, avec un débord minimal de **2,10 m**. Pour le côté nord, le cas de juin à 13 h se calcule avec la hauteur de 4,76 m de la rive haute.

$$
L_{\text{nord}} = \frac{4{,}76}{\tan(77^\circ)}\,\mathrm{m}
$$

$$
\boxed{L_{\text{nord}} \simeq 1{,}10\,\mathrm{m}}
$$

Sur la coupe du DR2.2 au 1/100, on mesure environ 2,4 cm au sud et 1,5 cm au nord. Les débords correspondants de **2,4 m au sud et 1,5 m au nord** dépassent les deux minima. La position représentée protège donc les deux façades à 13 h aux quatre dates étudiées, comme le montrent les simulations.

La protection des façades est et ouest se vérifie avec les rayons plus bas du matin et de l’après-midi.

**Partie B — Détermination de la descente de charges de l’ombrière dans le but de dimensionner les fondations**

### QB.1

#### Solution

Le DT2.4 indique une masse de 18,6 kg pour un panneau de 1,685 m sur 1,000 m.

$$
\mu_{\mathrm{PV}} = \frac{m_{\mathrm{PV}}}{S_{\mathrm{PV}}}
$$

$$
\mu_{\mathrm{PV}} = \frac{18{,}6}{1{,}685\times 1{,}000}\,\mathrm{kg/m^2}
$$

$$
\boxed{\mu_{\mathrm{PV}} \simeq 11{,}04\,\mathrm{kg/m^2}}
$$

Le poids surfacique vaut $g\mu_{\mathrm{PV}}$ en N/m². Avec $g$ donné à 10 m/s², on obtient

$$
\boxed{q_{\mathrm{PV}} \simeq 0{,}1104\,\mathrm{kN/m^2}}
$$

Le poids surfacique des rails est **0,12 kN/m²**, lu sur le DT2.4.

### QB.2

#### Solution

On multiplie les masses surfaciques et linéiques par $g$ pour obtenir des poids en N/m² et N/m, puis on divise par 1 000 pour les exprimer en kN/m² et kN/m. Les profilés sont identifiés sur le DT2.7, leurs masses sur le DT2.6 et celle du bac acier sur le DT2.5.

| Élément | Masse surfacique ou linéique | Poids à reporter sur le DR2.4 |
| --- | ---: | ---: |
| Bac acier de 1 mm | 8,95 kg/m² | **0,0895 kN/m²** |
| Poteaux et traverses IPE 240 | 31,3 kg/m | **0,313 kN/m** |
| Pannes IPE 160 | 16,1 kg/m | **0,161 kN/m** |

### QB.3

#### Solution

Sur le DR2.4, les deux surfaces s’arrêtent transversalement à mi-distance entre les deux files de poteaux, soit à 5,00 m de la file P1–P5. Longitudinalement, la surface de P1 s’étend de la rive à mi-distance entre P1 et P2. Celle de P3 s’étend du milieu de P2–P3 au milieu de P3–P4. L’entraxe longitudinal lu sur le DT2.7 est de 8,25 m.

```text
P1              P2              P3              P4              P5
+-------+-------o-------+-------o-------+-------o---------------o
|  P1   |               |      P3       |
+-------+---------------+---------------+------------------------ Axe médian
```

| Rectangle à tracer | Longueur | Largeur |
| --- | ---: | ---: |
| Autour de P1, de la rive au milieu de P1–P2 | 4,125 m | 5,00 m |
| De part et d’autre de P3, entre les deux milieux | 8,25 m | 5,00 m |

$$
S_{\mathrm{P1}} = 4{,}125\times 5{,}00\,\mathrm{m^2}
$$

$$
\boxed{S_{\mathrm{P1}} \simeq 20{,}6\,\mathrm{m^2}}
$$

$$
S_{\mathrm{P3}} = 8{,}25\times 5{,}00\,\mathrm{m^2}
$$

$$
\boxed{S_{\mathrm{P3}} \simeq 41{,}3\,\mathrm{m^2}}
$$

Les poteaux intermédiaires **P2, P3, P4, P7, P8 et P9** reprennent les plus fortes charges de toiture. Leur surface d’influence est environ deux fois celle des poteaux d’extrémité.

### QB.4

#### Solution

La demi-largeur reprise par P3 comporte quatre lignes de pannes IPE 160. Pour chacune, la longueur prise en compte est de 8,25 m, somme des deux demi-travées adjacentes.

$$
\ell_{\text{pannes}} = 4 \times 8{,}25\,\mathrm{m}
$$

$$
\boxed{\ell_{\text{pannes}} = 33\,\mathrm{m}}
$$

La traverse IPE 240 est inclinée. Sa moitié reprise par P3 a une projection horizontale de 5,00 m et un dénivelé de 0,88 m, obtenu à partir des hauteurs 4,760 m et 3,000 m. D’après le théorème de Pythagore,

$$
\ell_{\text{traverse}} = \sqrt{5{,}00^2 + 0{,}88^2}\,\mathrm{m}
$$

$$
\ell_{\text{traverse}} \simeq 5{,}077\,\mathrm{m}
$$

Le DR2.4 retient **5,07 m** pour la demi-traverse. P3 est dans la file haute, d’où **4,76 m** pour la longueur de poteau à prendre en compte.

### QB.5

#### Solution

Pour une charge surfacique $q_i$, la contribution au pied de P3 est $G_i=q_i S_{\mathrm{P3}}$. Pour un élément de poids linéique $p_i$ et de longueur portée $\ell_i$, elle est $G_i=p_i\ell_i$. On utilise la surface imposée de 41 m² et les données retenues pour le DR2.4.

| Élément | Poids surfacique (kN/m²) | Surface (m²) | Poids linéique (kN/m) | Longueur (m) | Charge (kN) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Panneaux photovoltaïques | 0,1104 | 41 | — | — | 4,53 |
| Rails | 0,12 | 41 | — | — | 4,92 |
| Bac acier | 0,0895 | 41 | — | — | 3,67 |
| Pannes IPE 160 | — | — | 0,16 | 33 | 5,28 |
| Traverse IPE 240 | — | — | 0,31 | 5,07 | 1,57 |
| Poteau IPE 240 | — | — | 0,31 | 4,76 | 1,48 |

La somme des contributions avant arrondi des lignes donne les charges permanentes.

$$
\boxed{G \simeq 21{,}44\,\mathrm{kN}}
$$

$$
Q = 1{,}5\times 41\,\mathrm{kN}
$$

$$
\boxed{Q = 61{,}5\,\mathrm{kN}}
$$

### QB.6

#### Solution

La charge à l’état limite ultime est

$$
F = 1{,}35\,G + 1{,}50\,Q
$$

$$
F = (1{,}35\times 21{,}44 + 1{,}50\times 61{,}5)\,\mathrm{kN}
$$

$$
\boxed{F \simeq 121{,}2\,\mathrm{kN}}
$$

Avec la pression admissible $\sigma_{\mathrm{adm}}$ de 0,1 N/mm² et la force convertie en newtons, la section minimale est

$$
S_{\min} = \frac{F}{\sigma_{\mathrm{adm}}}
$$

$$
S_{\min} \simeq \frac{121\,200}{0{,}1}\,\mathrm{mm^2}
$$

$$
\boxed{S_{\min} \simeq 1{,}212\times 10^6\,\mathrm{mm^2}}
$$

### QB.7

#### Solution

La section vaut environ 1,212 m² et la hauteur du plot est de 0,850 m. Avec un volume $V_1$ égal au produit de la section par la hauteur, on obtient

$$
V_1 \simeq 1{,}212\times 0{,}850\,\mathrm{m^3}
$$

$$
\boxed{V_1 \simeq 1{,}03\,\mathrm{m^3}}
$$

Le plan comporte dix poteaux. Avec dix fondations identiques, il faut

$$
V_{\text{total}} = 10V_1
$$

$$
\boxed{V_{\text{total}} \simeq 10{,}3\,\mathrm{m^3}}
$$

### QB.8

#### Solution

On peut **dimensionner les semelles selon la charge de chaque poteau**. Les poteaux d’extrémité, qui reprennent moins de charge, peuvent avoir des semelles plus petites. On peut aussi **alléger la couverture ou optimiser les profilés de la structure** après vérification de leur résistance et de leur rigidité. La baisse des charges permanentes réduit l’effort transmis au sol et donc la section de fondation nécessaire.

## Bilan

Pour 1 kg d’hydrogène, la chaîne électricité-hydrogène-électricité restitue environ 14,3 kWh sur 61,2 kWh engagés. Le véhicule hybride du modèle WLTP atteint 128 km et le stock d’hydrogène du refuge couvre environ 9,3 jours. À Kamsar, le cas étudié le plus exigeant pour le débord sud donne 2,10 m. La charge de calcul du poteau P3 atteint environ 121,2 kN, d’où une section minimale de semelle voisine de 1,21 m².

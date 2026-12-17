# Bac technologique STI2D — bac STI2D 2I2D AC 2025 Nouvelle-Calédonie - Centre Aquatique Balsan’éo 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/997dd4a774555fbe22f03b3bd337e0a456bd702b#diff-7840b1cda0c719b8a373d683e20a8e8f63809605450a5787a2594639f19eab32) |

## Présentation du sujet

L’épreuve de 2I2D dure quatre heures. La partie commune sur 12 points étudie les performances environnementales du centre aquatique Balsan’éo à Châteauroux. La partie spécifique Architecture et construction sur 8 points porte sur l’acoustique d’une salle polyvalente et le dimensionnement d’une semelle sous le bassin extérieur. Les deux parties se traitent sur des copies séparées.

## Partie commune — 12 points

## Partie 1 — Pourquoi le centre aquatique est labellisé bâtiment Haute Qualité Environnementale (HQE) ?

### Q1.1

#### Solution

- **Pilier environnemental**. La démarche réduit la consommation d’énergie et d’eau, maîtrise les rejets d’eaux pluviales et prend en compte l’insertion du bâtiment dans le site et la biodiversité.
- **Pilier économique**. Les économies d’énergie et d’eau réduisent les coûts d’exploitation. La maintenance aide à conserver les performances du bâtiment au cours de sa vie.
- **Pilier social**. La maîtrise de la température, de l’humidité et du bruit améliore le confort des usagers. Le traitement de l’air et de l’eau contribue à leur santé.

### Q1.2

#### Solution

Le graphique du DT1 indique le niveau le plus élevé atteint pour chaque cible.

- **Performant, 4 cibles**. 7 (maintenance et pérennité des performances environnementales), 9 (confort acoustique), 12 (qualité sanitaire des espaces) et 13 (qualité sanitaire de l’air).
- **Très performant, 4 cibles**. 4 (gestion de l’énergie), 5 (gestion de l’eau), 8 (confort hygrothermique) et 14 (qualité sanitaire de l’eau).

La proportion des cibles qui atteignent au moins le niveau performant vaut $\frac{8}{14}$, soit **57,1 %**. Le DT2, exigence 1.1, demande au moins 50 %, soit au moins 7 cibles. **L’exigence est satisfaite avec 8 cibles sur 14.**

## Partie 2 — Comment répondre à la performance de l’objectif HQE sur la gestion de l’énergie ?

### Q2.1

#### Solution

Pour chaque paroi du DR1, le coefficient de transfert et la déperdition par kelvin se calculent à partir de la résistance thermique $R_t$ et de la surface $S$.

$$U=\frac{1}{R_t}$$

$$D=US$$

On conserve les coefficients déjà inscrits pour les lignes 10 et B. Le tableau 1 complété est le suivant.

| Repère et paroi | $U$ (W·m⁻²·K⁻¹) | $D$ (W·K⁻¹) |
| --- | ---: | ---: |
| 1 — Façades RDC et R+1 | 0,13 | 210,6 |
| 2 — Façades cintrées | 0,23 | 96,6 |
| 10 — Menuiseries verticales, hall bassins | 1,52 | **925,68** |
| 11 — Menuiseries verticales, hall balnéo | **1,41** | 214,3 |
| 12 — Menuiseries verticales, hall d’accueil | 1,69 | 300,8 |
| 14 — Menuiseries extérieures horizontales | 1,61 | 310,7 |
| A — Toiture, hall bassins et balnéo | **0,16** | 496,8 |
| B — Autres toitures | 0,14 | **256,06** |
| C — Plancher sur RDC | 0,28 | 1 225 |
| D — Plancher sur extérieur | 0,14 | 57,7 |

Les deux coefficients manquants résultent des inverses de 0,71 et 6,25. Les deux déperditions manquantes résultent des produits $1{,}52\times609$ et $0{,}14\times1\,829$. La somme des déperditions du tableau 1 vaut **4 094,24 W·K⁻¹**, soit environ **4 094 W·K⁻¹**.

### Q2.2

#### Solution

La déperdition d’une famille est la somme de celles de ses éléments. Pour les toitures, on additionne A et B. Pour les planchers, on additionne C et D. La part d’une famille s’obtient par le rapport suivant.

$$p_{\mathrm{famille}}=\frac{D_{\mathrm{famille}}}{D_{\mathrm{tot,par}}}$$

| Famille | Déperdition (W·K⁻¹) | Part (%) |
| --- | ---: | ---: |
| Façades | 307,2 | 7,50 |
| Menuiseries | 1 751,55 | 42,78 |
| Toitures | **752,86** | **18,39** |
| Planchers | **1 282,70** | **31,33** |

Le sous-total des menuiseries imprimé dans le tableau 2 dépasse de 0,07 W·K⁻¹ la somme des lignes correspondantes du tableau 1. Les parts affichées à deux décimales sont identiques avec les deux totaux.

**Les menuiseries et les planchers sont les deux familles les plus déperditives.** Les coefficients thermiques des menuiseries vitrées, compris entre 1,41 et 1,69 W·m⁻²·K⁻¹, sont les plus élevés du tableau. La déperdition des planchers est principalement due au plancher sur RDC, dont la surface atteint 4 375 m².

### Q2.3

#### Solution

La VMC représente 33 % du total. Les parois en représentent donc 67 %.

$$D_{\mathrm{tot,fin}}=\frac{D_{\mathrm{tot,par}}}{1-0{,}33}$$

$$D_{\mathrm{tot,fin}}\simeq6\,111\ \mathrm{W\,K^{-1}}$$

Cette valeur correspond à **environ 6,11 kW·K⁻¹**. La valeur fixée pour la suite est 6 110 W·K⁻¹.

### Q2.4

#### Solution

Le DT5 donne une température extérieure moyenne de 4,1 °C en janvier. L’écart avec les 28 °C de la halle vaut donc 23,9 K.

$$P_{\mathrm{tp}}=D_{\mathrm{tot,fin}}\Delta T$$

Le produit de 6 110 W·K⁻¹ par 23,9 K donne 146 029 W, soit **146 kW à l’arrondi demandé**.

### Q2.5

#### Solution

On utilise les irradiations de janvier en zone H2 (DT5). Pour chaque orientation, l’apport vaut le produit de l’irradiation $I_s$ par la surface vitrée $S$.

$$A_{\mathrm{sth}}=I_sS$$

| Orientation | $I_s$ (W·m⁻²) | $S$ (m²) | $A_{\mathrm{sth}}$ (W) |
| --- | ---: | ---: | ---: |
| Verticale sud | 84,5 | 292 | 24 674 |
| Verticale est | 37 | 208 | 7 696 |
| Verticale nord | 21,8 | 274 | 5 973,2 |
| Verticale ouest | 37,8 | 263 | **9 941,4** |
| Horizontale | 57,7 | 193 | **11 136,1** |
| **Total** |  |  | **59 420,7** |

### Q2.6

#### Solution

$$p_{\mathrm{solaire}}=\frac{A_{\mathrm{sth,tot}}}{P_{\mathrm{tp}}}$$

Le rapport de 59 420,7 W à 146 029 W donne **40,7 %**. Le DT2, exigence 1.2, fixe un minimum d’un tiers, soit environ 33,3 %. **Les apports solaires sont suffisants au regard de cette exigence.**

## Partie 3 — Comment répondre à la performance de l’objectif HQE sur la gestion de l’eau ?

### Q3.1

#### Solution

$$V_a=C_rV_p$$

Pour la crue centennale, on multiplie 369 m³ par 0,82.

$$\boxed{V_a=302{,}58\ \mathrm{m^3}}$$

### Q3.2

#### Solution

À débit constant, la durée de vidange est le rapport du volume à évacuer au débit de fuite.

$$t_v=\frac{V_a}{D_f}$$

Avec $V_a=302\,580\ \mathrm{L}$ et $D_f=4\ \mathrm{L\,s^{-1}}$, on obtient 75 645 s. La division par 3 600 donne **environ 21,0 h**.

### Q3.3

#### Solution

La capacité utile $V_{\mathrm{b1}}$ est la somme des volumes des trois bassins du DT7. Pour chacun, on multiplie sa longueur, sa largeur et sa hauteur utile.

| Bassin du DT7 | Longueur (m) | Largeur (m) | Hauteur utile (m) | Volume (m³) |
| --- | ---: | ---: | ---: | ---: |
| Haut du plan | 76 | 3 | 0,75 | 171 |
| Milieu du plan | 100 | 1 | 0,72 | 72 |
| Bas du plan | 76 | 3 | 0,69 | 157,32 |
| **Total** |  |  |  | **400,32** |

La capacité de 400,32 m³ dépasse les 302,58 m³ à stocker. La vidange du volume de la crue centennale prend environ 21,0 h, en deçà des 24 h fixées par le DT2, exigence 1.3. **Le stockage et l’évacuation sont conformes pour la crue étudiée.** À pleine capacité, le temps de vidange au même débit serait de 27,8 h, au-delà du délai fixé.

## Partie 4 — Comment répondre à la performance de l’objectif HQE sur les conforts hygrothermique et acoustique du centre aquatique ?

### Q4.1

#### Solution

Le point à 26 °C en température résultante sèche et 70 % d’humidité relative se situe dans **la zone de confort commune aux baigneurs secs et mouillés**, d’après le DT8. Cette ambiance évite aux baigneurs mouillés l’inconfort d’un air trop sec. Une humidité maîtrisée limite les risques de dégradation de l’enveloppe, et une consigne modérément humide réduit les besoins de déshumidification par rapport à une consigne plus sèche.

### Q4.2

#### Solution

Chaque débit manquant sur le DR3 est la somme des débits des branches reliées au même conduit.

| Case du schéma | Sens de circulation | Débits des branches (m³·h⁻¹) | Débit à reporter (m³·h⁻¹) |
| --- | --- | --- | ---: |
| Haute, côté intérieur | Air vicié des locaux vers l’échangeur | 14 000, 30 000 et 36 000 | **80 000** |
| Basse, côté intérieur | Air neuf de l’échangeur vers la halle | 32 000 et 48 000 | **80 000** |

### Q4.3

#### Solution

Le DT2, exigence 1.6.2, demande un débit compris entre 20 000 et 25 000 L·s⁻¹. Les 80 000 m³·h⁻¹ de chaque courant correspondent à 80 000 000 L·h⁻¹. On divise ce débit par 3 600 pour l’exprimer en litres par seconde.

$$Q_{\mathrm{CTA}}\simeq22\,222\ \mathrm{L\,s^{-1}}$$

**Les débits d’insufflation et d’extraction sont conformes.**

### Q4.4

#### Solution

Avec une répartition uniforme entre les huit gaines, le débit d’une gaine est un huitième du débit total.

$$Q_{\mathrm{gaine}}=10\,000\ \mathrm{m^3\,h^{-1}}$$

Ce débit vaut environ 2,78 m³·s⁻¹. Le diamètre de 800 mm vaut 0,800 m.

$$S=\frac{\pi d^2}{4}$$

La section vaut environ 0,503 m². La relation débit-vitesse donne alors

$$V=\frac{Q_{\mathrm{gaine}}}{S}$$

$$\boxed{V\simeq5{,}53\ \mathrm{m\,s^{-1}}}$$

Ce résultat est inférieur aux 6 m·s⁻¹ fixés par le DT2, exigence 1.6.1. **La vitesse d’air est conforme.**

## Partie 5 — Comment répondre à la performance de l’objectif HQE sur la qualité sanitaire de l’eau ?

### Q5.1

#### Solution

Pour chaque poste, on divise la consommation annuelle, convertie en litres, par les 245 000 baigneurs. Le renouvellement et les douches consomment respectivement 8 082 m³ et 4 893 m³ par an.

| Poste | Ratio (L par baigneur) |
| --- | ---: |
| Nettoyage, lavabos et sanitaires | 12 |
| Évaporation | 13,15 |
| Vidange | 13 |
| Renouvellement des bassins | **32,99** |
| Douches | **19,97** |
| Arrosage | Négligeable |
| **Total** | **91,11** |

**Entourer C** sur le DR4, puisque le ratio est compris entre 80 et 100 L par baigneur. La consommation est inférieure à 100 L par baigneur. **L’exigence 1.5.3 du DT2 est respectée.**

### Q5.2

#### Solution

Entre 7 h et 19 h, la piscine est ouverte 12 h. À 526 m³·h⁻¹, le volume renouvelé vaut 6 312 m³, soit 6 312 000 L. La masse de chlore utilisée est de 1 500 000 mg.

$$Q_c=\frac{m_{\mathrm{chlore}}}{V_{\text{renouvelé}}}$$

$$\boxed{Q_c\simeq0{,}238\ \mathrm{mg\,L^{-1}}}$$

Pour la comparaison demandée, on assimile la teneur en chlore à la dose moyenne apportée par litre d’eau renouvelée. Cette valeur dépasse 0,2 mg·L⁻¹. **L’exigence 1.5.2 du DT2 est respectée dans ce modèle.**

## Partie spécifique — Architecture et construction (8 points)

## Partie A — Le confort acoustique de la salle polyvalente est-il conforme au cahier des charges ?

### QA.1

#### Solution

Avec le modèle parallélépipédique du DTS1, le plancher et le plafond mesurent chacun $20{,}65\times11{,}98$, soit 247,387 m². La baie vitrée mesure $12{,}00\times2{,}50$, soit 30,00 m².

$$V_1=L\ell h_1$$

Avec $h_1=3{,}20\ \mathrm{m}$, on trouve **$V_1\simeq791{,}64\ \mathrm{m^3}$**.

On prend le coefficient du verre ordinaire à 500 Hz dans le DTS2 et les coefficients déjà indiqués pour les autres surfaces dans le DRS1.

| Surface (DRS1) | $\alpha_i$ à 500 Hz | $A_i$ (m²) | $\alpha_iA_i$ (m²) |
| --- | ---: | ---: | ---: |
| Verre | 0,18 | 30,00 | 5,400 |
| Mur en plâtre peint | 0,02 | 178,8 | 3,576 |
| Plancher bois | 0,07 | 247,387 | 17,317 |
| Plafond béton | 0,02 | 247,387 | 4,948 |
| **Total** |  |  | **31,241** |

La formule de Sabine donne

$$T_{r,1}=\frac{0{,}161\,V_1}{\sum_i\alpha_iA_i}$$

$$\boxed{T_{r,1}\simeq4{,}08\ \mathrm{s}}$$

### QA.2

#### Solution

La surface au sol est conservée et la hauteur passe à 2,80 m.

$$V_2=L\ell h_2$$

On trouve **$V_2\simeq692{,}68\ \mathrm{m^3}$**.

Le rideau lourd en velours a pour coefficient 0,50 à 500 Hz (DTS2). Le plissage double sa longueur développée selon le DTS3. La surface de tissu est donc de 60 m² pour la baie de 30 m². Sur le DRS2, le rideau devant la baie remplace la ligne du vitrage nu.

| Surface (DRS2) | $\alpha_i$ à 500 Hz | $A_i$ (m²) | $\alpha_iA_i$ (m²) |
| --- | ---: | ---: | ---: |
| Rideau devant le vitrage | 0,50 | 60,00 | 30,000 |
| Mur en plâtre peint | 0,02 | 67,1 | 1,342 |
| Mur revêtu de panneaux en pin maritime | 0,60 | 85,7 | 51,420 |
| Plancher bois | 0,07 | 247,387 | 17,317 |
| Faux plafond acoustique | 0,30 | 247,387 | 74,216 |
| **Total** |  |  | **174,295** |

$$T_{r,2}=\frac{0{,}161\,V_2}{\sum_i\alpha_iA_i}$$

$$\boxed{T_{r,2}\simeq0{,}64\ \mathrm{s}}$$

Le résultat est inférieur à 1 s. **Le temps de réverbération après traitement respecte le DTS3.**

### QA.3

#### Solution

Pour 1 m² de paroi et 0,32 m d’épaisseur, le volume de béton armé vaut 0,32 m³.

$$m=\rho Se$$

Avec une masse volumique de 2 500 kg·m⁻³, la masse de cette portion est **800 kg**, soit une masse surfacique de **800 kg·m⁻²**.

### QA.4

#### Solution

De 100 à 800 kg·m⁻², la masse surfacique est doublée trois fois. La loi de masse du DTS2 ajoute 6 dB à chaque doublement. À partir de 45 dB pour 100 kg·m⁻², l’indice de la paroi simple vaut donc

$$\boxed{R_w=63\ \mathrm{dB}}$$

**La paroi respecte le minimum de 60 dB pour $R_w$ fixé par le DTS3.** L’objectif de 55 dB pour $D_{nT}$ concerne l’isolement entre locaux. Sa vérification demanderait des données sur l’ensemble de la transmission entre les locaux.

## Partie B — Comment valider le dimensionnement des semelles de fondation ?

### QB.1

#### Solution

Le DTS4 donne une longueur $L$ de 50 m, une largeur $\ell$ de 12,5 m et une profondeur moyenne $h$ de 1,80 m. On assimile le bassin à un parallélépipède et la cuve inox à une tôle mince couvrant le fond et les quatre parois, avec $e_{\mathrm{inox}}=0{,}01\ \mathrm{m}$. La dalle sous le bassin a une épaisseur $e_{\mathrm{dalle}}$ de 0,35 m.

$$V_{\mathrm{eau}}=L\ell h$$

$$V_{\mathrm{inox}}\simeq e_{\mathrm{inox}}\bigl[L\ell+2(L+\ell)h\bigr]$$

$$V_{\mathrm{dalle}}=L\ell e_{\mathrm{dalle}}$$

La masse de chaque élément est le produit de son volume par sa masse volumique.

| Élément (DRS3) | Masse volumique (kg·m⁻³) | Volume (m³) | Masse (kg) |
| --- | ---: | ---: | ---: |
| Eau | 1 000 | 1 125 | 1 125 000 |
| Acier inoxydable | 7 800 | 8,50 | 66 300 |
| Béton armé de la dalle | 2 500 | 218,75 | 546 875 |
| **Total** |  |  | **1 738 175** |

### QB.2

#### Solution

La charge permanente est le poids des trois éléments de QB.1. On utilise $g=10\ \mathrm{m\,s^{-2}}$ et on convertit les newtons en kilonewtons.

$$G=m_{\mathrm{tot}}g$$

$$\boxed{G=17\,381{,}75\ \mathrm{kN}}$$

La charge surfacique s’obtient en divisant cette valeur par la surface en plan du bassin, soit 625 m².

$$G_k=\frac{G}{L\ell}$$

$$\boxed{G_k\simeq27{,}81\ \mathrm{kN\,m^{-2}}}$$

Si on modélise l’inox par la seule tôle de fond, sa masse vaut 48 750 kg et on obtient 27,53 kN·m⁻². Le DRS4 fournit **27,5 kN·m⁻²** pour le calcul de la charge sur un voile.

### QB.3

#### Solution

Chaque usager de 70 kg pèse 700 N, soit 0,70 kN. La fréquentation maximale correspond à 1,5 usager par mètre carré. La charge d’exploitation par unité de surface est le produit de ces deux valeurs.

$$\boxed{Q_k=1{,}05\ \mathrm{kN\,m^{-2}}}$$

### QB.4

#### Solution

Un voile intérieur reprend une bande de dalle comprise entre les milieux des deux travées voisines. Le DTS4 donne 4,80 m entre faces de voiles et 0,20 m d’épaisseur de voile. La largeur de la bande reprise est donc de 5,00 m d’axe à axe.

$$S_{\mathrm{reprise}}=L_{\mathrm{voile}}(4{,}80\ \mathrm{m}+0{,}20\ \mathrm{m})$$

Pour un voile de 12,5 m de longueur, on reporte **62,5 m²** sur le DRS4.

### QB.5

#### Solution

On multiplie les charges surfaciques par 62,5 m², puis on ajoute le poids propre du voile aux charges permanentes.

| Origine de la charge (DRS4) | $G_k$ (kN·m⁻²) | $G$ (kN) | $Q_k$ (kN·m⁻²) | $Q$ (kN) |
| --- | ---: | ---: | ---: | ---: |
| Usagers |  |  | 1,05 | 65,625 |
| Eau, acier et dalle en béton armé | 27,5 | 1 718,75 |  |  |
| Voile |  | 115 |  |  |
| **Sommes pour le calcul ELU** |  | **1 833,75** |  | **65,625** |

$$P_{\mathrm{ELU}}=1{,}35G+1{,}5Q$$

$$\boxed{P_{\mathrm{ELU}}=2\,574\ \mathrm{kN}}$$

Cette charge est proche des 2 580 kN fixés par le sujet pour la suite.

### QB.6

#### Solution

On utilise les 2 580 kN prescrits. La résistance maximale du sol se convertit ainsi.

$$3\ \mathrm{daN\,cm^{-2}}=300\ \mathrm{kN\,m^{-2}}$$

La pression moyenne sous la semelle est la charge divisée par sa surface d’appui $L_{\mathrm{voile}}l_{\mathrm{sem}}$. La largeur minimale correspond à la pression maximale admissible.

$$l_{\mathrm{sem,min}}=\frac{P_{\mathrm{ELU}}}{\sigma_{\max}L_{\mathrm{voile}}}$$

Avec une longueur de 12,5 m, on obtient 0,688 m.

$$\boxed{l_{\mathrm{sem,min}}=68{,}8\ \mathrm{cm}}$$

### QB.7

#### Solution

Les 70 cm proposés dépassent la largeur minimale calculée. La surface d’appui vaut 8,75 m² pour une longueur de 12,5 m.

$$\sigma=\frac{P_{\mathrm{ELU}}}{S_{\mathrm{sem}}}$$

$$\sigma\simeq295\ \mathrm{kN\,m^{-2}}$$

La pression reste inférieure à 300 kN·m⁻². **La largeur de 70 cm satisfait le critère de résistance du sol dans le modèle de l’épreuve.**

## Bilan

Les seuils du DT2 sont satisfaits pour les cibles HQE, les apports solaires en janvier, la rétention de la crue centennale, les débits d’air et la vitesse en gaine, l’eau consommée par baigneur et le dosage de chlore calculé. Les menuiseries et les planchers concentrent les principales déperditions des parois. Après traitement, la salle présente un temps de réverbération d’environ 0,64 s. La paroi en béton atteint l’indice $R_w$ demandé et la semelle de 70 cm répond au critère de pression moyenne sur le sol.

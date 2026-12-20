# BTS STI — sous e52 recherche de solutions constructives sujet 1 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/566098147b9997d43bf02ab04399e0479e390d58#diff-800ed5d3bc8ee7640c20a3b390918cac1ae5f0310b7ac06c424b06bc7dbfd927) |

## Présentation du sujet

Le sujet AFE5RSC du BTS Aménagement finition porte sur des logements sociaux à ossature bois en Seine-et-Marne. La première partie examine le permis de construire pour l’ensemble du bâtiment. Les quatre suivantes concernent le logement accessible LOGT 1 et portent sur les montants de façade, la diffusion de vapeur, l’acoustique de la chambre et ses dégagements. Les 14 questions se traitent en 4 h selon les durées conseillées.

## Partie 1 — Aide à la rédaction du permis de construire

### Q1
#### Solution

Le DT1.1 inclut les murs et cloisons dans les surfaces de plancher. On écarte la terrasse, les vides et les espaces non chauffés. Sur le DT6, le pignon gauche est oblique. Pour une profondeur $D$ de 7,06 m, on prend la moyenne des deux longueurs de façade.

$$L_m=\frac{L_{\mathrm{avant}}+L_{\text{arrière}}}{2}$$

$$L_m=\frac{16{,}23+16{,}13}{2}$$

$$L_m=16{,}18\ \mathrm{m}$$

Au rez-de-chaussée, je considère la cage de l’escalier d’accès à la terrasse du LOGT 2 comme non chauffée. Je retranche son carré intérieur en conservant les murs.

$$S_0=D L_m-S_{\mathrm{cage}}$$

$$S_0=7{,}06\times16{,}18-2{,}20^2$$

$$S_0=109{,}3908\ \mathrm{m^2}$$

À l’étage, l’aile gauche mesure 7,04 m côté entrées et 6,94 m à l’arrière, soit 6,99 m en moyenne. L’aile droite mesure 4,65 m. La bande centrale de 4,54 m est déjà exclue avec sa terrasse et son escalier. Seule reste à déduire la trémie intérieure du duplex.

$$S_1=D(L_{\mathrm{gauche,moy}}+L_{\mathrm{droite}})-S_{\text{trémie}}$$

$$S_1=7{,}06\times(6{,}99+4{,}65)-0{,}80\times3{,}50$$

$$S_1=79{,}3784\ \mathrm{m^2}$$

$$\mathrm{SHON}_{\mathrm{RT}}=S_0+S_1$$

$$\boxed{\mathrm{SHON}_{\mathrm{RT}}\simeq188{,}77\ \mathrm{m^2}}$$

Si la cage du rez-de-chaussée est incluse dans le volume chauffé, il faut réintégrer 4,84 m², soit **193,61 m²**. Le DT6 ne précise pas son chauffage.

### Q2
#### Solution

La carte du DT1.2 place le département 77 en **H1a**. Pour l’habitation CE1 à 45 m, la base est de 60 points, la modulation géographique de 1,2 et celle d’altitude de 0.

Le DT1.2 f demande la surface **moyenne par logement**. Je retiens les deux logements de l’énoncé et la colonne « maisons individuelles », malgré les trois repères du DT6.

$$S_m=\frac{\mathrm{SHON}_{\mathrm{RT}}}{N_{\mathrm{logements}}}$$

$$S_m=\frac{188{,}7692}{2}$$

$$S_m=94{,}3846\ \mathrm{m^2}$$

Cette surface est comprise entre 70 et 120 m². Avec $S_m$ exprimée en m²,

$$M_{b,\mathrm{surf}}=0{,}6-\frac{S_m}{200}$$

$$M_{b,\mathrm{surf}}=0{,}128077$$

$$B_{\mathrm{bio,max}}=B_{\mathrm{bio,max,moyen}}\left(M_{b,\text{géo}}+M_{b,\mathrm{alt}}+M_{b,\mathrm{surf}}\right)$$

$$B_{\mathrm{bio,max}}=60(1{,}2+0+0{,}128077)$$

$$\boxed{B_{\mathrm{bio,max}}\simeq79{,}68\ \text{points}}$$

Avec les trois logements dessinés, la moyenne descend à 62,92 m². La modulation de 0,25 donnerait **87 points** dans la même catégorie. Traiter l’ensemble comme un seul logement donnerait au contraire une modulation de $0{,}467-188{,}7692/300$, soit un plafond de **62,27 points**. Cette dernière lecture écarte la moyenne par logement demandée au DT1.2 f.

### Q3
#### Solution

Le calcul figure au **DT1.3**. En CE1, le facteur de type vaut 1. Le DT fixe la modulation de surface à 1 et celle d’altitude à 0. La bonification de 0,3 suppose que le bois assure aussi la production d’eau chaude sanitaire (ECS). Seul le chauffage au bois est certain.

La formule imprimée donne, en $\mathrm{kWh_{EP}/(m^2\cdot an)}$,

$$C_{\mathrm{ep,max}}=50\,M_{c,\mathrm{type}}\left(M_{c,\mathrm{alt}}+M_{c,\mathrm{surf}}+M_{c,\mathrm{GES}}\right)$$

$$C_{\mathrm{ep,max}}=50(1+M_{c,\mathrm{GES}})$$

Le DT1.3 i donne aussi une modulation géographique de 1,2 pour H1a, absente de cette somme. Si on la rétablit, on obtient $50(2{,}2+M_{c,\mathrm{GES}})$.

| Lecture du DT1.3 | Sans bonification retenue | Bois pour chauffage et ECS |
|---|---:|---:|
| Formule imprimée | **50** | **65** |
| Avec le terme géographique en plus | **110** | **125** |

En appliquant strictement la formule imprimée, **le plafond atteint au plus 65** dans ces deux hypothèses.

### Q4
#### Solution

Le besoin bioclimatique de **70 points** est inférieur à 79,68 points, avec une marge de 9,68 points pour les deux logements retenus. La consommation de **120 kWhEP/(m²·an)** dépasse même le plafond de 65 de la formule imprimée, de 55 kWhEP/(m²·an). **La construction échoue donc au contrôle de consommation selon cette formule.**

Si l’on rétablit le terme géographique, 120 dépasse 110 et reste inférieur à 125. **Les deux critères étudiés sont satisfaits dans cette lecture seulement si la bonification bois est acquise. Le dossier ne précise que le chauffage au bois : la conformité n’est donc pas établie.** La production d’ECS et la formule doivent être confirmées avant de valider le dossier.

## Partie 2 — Recherche de l’entraxe des montants d’ossature

### Q5
#### Solution

**Coupe verticale cotée suivant le DT2.1**, hors échelle. Les flèches dans la lame extérieure indiquent la circulation d’air.

```text
                 Coupe verticale entre deux montants
         pare-pluie                        pare-vapeur
                  ↓                        ↓
Ext. │  1  │  2   ║  3  │        4         ║  5  │  6   │ Int.
     │  ╱  │  ↑   ║ /// │  ~~~~~~~~~~~~~   ║     │      │
     │  ╱  │  ↑   ║ /// │  ~~~~~~~~~~~~~   ║     │      │
     │  ╱  │  ↑   ║ /// │  ~~~~~~~~~~~~~   ║     │      │
 mm  │ 4,5 │  44  ║ 12  │       160        ║ 25  │ 12,6 │
```

| Repère de l’extérieur vers l’intérieur | Composition | Épaisseur |
|---|---|---:|
| 1 | Ardoises de façade | 4,5 mm |
| 2 | Liteaux et tasseaux verticaux, lame d’air ventilée | 44 mm |
| Entre 2 et 3 | Pare-pluie continu, $S_d$ de 0,02 m | Film |
| 3 | Voile travaillant OSB 3 | 12 mm |
| 4 | Métisse entre montants en bois massif C24 de section 50 × 160 mm | 160 mm |
| Entre 4 et 5 | Pare-vapeur continu, $S_d$ de 20 m | Film |
| 5 | Tasseaux et lame d’air non ventilée | 25 mm |
| 6 | Plaque de plâtre BA13 | 12,6 mm |

Le bois et l’isolant occupent la même épaisseur. Hors films, l’épaisseur totale vaut

$$e_{\mathrm{tot}}=e_1+e_2+e_3+e_4+e_5+e_6$$

$$e_{\mathrm{tot}}=4{,}5+44+12+160+25+12{,}6$$

$$\boxed{e_{\mathrm{tot}}=258{,}1\ \mathrm{mm}}$$

### Q6
#### Solution

En partie courante, le flux traverse le Métisse. La lame ventilée est assimilée à l’extérieur. On écarte sa résistance et celle des ardoises. On reprend les deux résistances superficielles et la résistance de la lame non ventilée du DT3, avec l’épaisseur exacte du BA13 du DT2.1. Pour chaque couche homogène, $R=e/\lambda$.

| Couche ou échange | Épaisseur (m) | $\lambda$ en W/(m·K) | $R$ en m²·K/W |
|---|---:|---:|---:|
| Échange intérieur | — | — | 0,1300 |
| BA13 | 0,0126 | 0,25 | 0,0504 |
| Air non ventilé | 0,025 | — | 0,1800 |
| Pare-vapeur | — | — | 0 |
| Métisse | 0,160 | 0,039 | 4,1026 |
| OSB 3 | 0,012 | 0,13 | 0,0923 |
| Pare-pluie | — | — | 0 |
| Échange côté lame ventilée | — | — | 0,1300 |

$$R_{\mathrm{tot}}=R_{si}+R_{\mathrm{BA13}}+R_{\mathrm{air}}+R_{\text{Métisse}}+R_{\mathrm{OSB}}+R_{se}$$

$$R_{\mathrm{tot}}\simeq4{,}6853\ \mathrm{m^2\cdot K/W}$$

$$U_c=\frac{1}{R_{\mathrm{tot}}}$$

$$\boxed{U_c\simeq0{,}2134\ \mathrm{W/(m^2\cdot K)}}$$

### Q7
#### Solution

Soit $\psi$ le coefficient linéique d’un montant de 50 × 160 mm, en W/(m·K). Une bande répétitive de hauteur $H$ et d’entraxe $a$ contient une longueur $H$ de montant pour une aire $aH$.

$$\Delta u=\frac{\psi H}{aH}$$

$$\Delta u=\frac{\psi}{a}$$

Avec les entraxes en mètres, les suppléments en W/(m²·K) sont

$$\boxed{\Delta u_{400}=2{,}50\,\psi}$$

$$\boxed{\Delta u_{600}=\frac{5}{3}\,\psi}$$

Les longueurs de montant par mètre carré sont respectivement **2,50 m et 1,67 m**. La valeur de $\psi$ à relever au fascicule 4 des règles Th-U, page 74, § 3.9.3.2.1, ne figure pas dans le dossier fourni. Les deux suppléments restent donc exprimés en fonction de ce coefficient.

### Q8
#### Solution

$$U_p=U_c+\Delta u$$

En W/(m²·K), avec la même valeur de $\psi$ aux deux entraxes,

$$U_{p,400}\simeq0{,}2134+2{,}50\,\psi$$

$$U_{p,600}\simeq0{,}2134+\frac{5}{3}\,\psi$$

Le bois remplace localement l’isolant et augmente la transmission. Avec $\psi>0$, le second coefficient est le plus faible. **Je choisis l’entraxe de 600 mm**, admis par le système. Il réduit d’un tiers le supplément dû aux montants.

$$\frac{\Delta u_{600}}{\Delta u_{400}}=\frac{400}{600}$$

$$\boxed{\frac{\Delta u_{600}}{\Delta u_{400}}=\frac{2}{3}}$$

## Partie 3 — Choix du matériau et position du système de limitation de migration de la vapeur d’eau

## 3.1 — Étude de la paroi avec OSB du côté froid

### Q9
#### Solution

**DR1 — Températures et pressions saturantes.** Les colonnes épaisseur, conductivité et résistance sont celles du tableau de Q6. Entre 19 °C à l’intérieur et −7 °C à l’extérieur, le flux surfacique est dirigé vers l’extérieur.

$$\varphi=\frac{T_i-T_e}{R_{\mathrm{tot}}}$$

$$\varphi=\frac{19-(-7)}{4{,}68527}\ \mathrm{W/m^2}$$

$$\boxed{\varphi\simeq5{,}55\ \mathrm{W/m^2}}$$

À chaque interface $k$, la résistance cumulée part de l’air intérieur.

$$T_k=T_i-\varphi R_{\mathrm{cumul},k}$$

Le DT2.4 donne les pressions à la température arrondie au dixième de degré.

| Point | Position, de l’intérieur vers l’extérieur | $T$ (°C) | $p_{\mathrm{sat}}$ (Pa) |
|---|---|---:|---:|
| I | Air intérieur | 19,0 | 2 188,18 |
| H | Après $R_{si}$ | 18,3 | 2 094,78 |
| G | Après le BA13 | 18,0 | 2 055,83 |
| F | Après la lame d’air, face chaude du pare-vapeur | 17,0 | 1 930,57 |
| E | Face froide du pare-vapeur | 17,0 | 1 930,57 |
| D | Entre Métisse et OSB | −5,8 | 399,71 |
| C | Entre OSB et pare-pluie | −6,3 | 384,86 |
| B | Après le pare-pluie | −6,3 | 384,86 |
| A | Air extérieur, après $R_{se}$ | −7,0 | 364,90 |

**Épaisseurs d’air équivalentes.** Les deux films ont les $S_d$ fixés par le DT2.1. Pour les autres couches, $S_d=\mu e$. Le DT2.3 donne 2,2 pour le Métisse. Les autres facteurs se déduisent, à l’arrondi près, des chutes de pression du DT3 au flux $g_3$ de 0,080 g/(m²·h). Le DR1 donne $\pi_0=6{,}75\times10^{-4}\ \mathrm{g/(m\cdot h\cdot Pa)}$.

$$S_{d,k}=\frac{\pi_0\,\Delta p_k}{g_3}$$

Le BA13 de 13 mm du DT3 et l’air présentent des chutes de 15,39 et 2,96 Pa. Elles donnent environ 0,130 et 0,025 m, donc des facteurs de 10 et 1. Pour l’ensemble OSB et isolant, on exploite la chute globale afin de s’affranchir de l’ordre des deux couches.

$$S_{d,\mathrm{OSB+isolant}}\simeq\frac{6{,}75\times10^{-4}(406{,}95-294{,}29)}{0{,}080}\ \mathrm m$$

$$S_{d,\mathrm{OSB+isolant}}\simeq0{,}951\ \mathrm m$$

Après déduction des 0,352 m du Métisse, il reste environ 0,60 m pour l’OSB de 12 mm, soit un facteur voisin de 50. On reprend 12,6 mm pour le BA13 du projet.

| Élément traversé | $\mu$ | $S_d$ de l’élément (m) | $S_d$ cumulé (m) |
|---|---:|---:|---:|
| Échange intérieur | — | 0 | 0 |
| BA13 | 10 | 0,126 | 0,126 |
| Air non ventilé | 1 | 0,025 | 0,151 |
| Pare-vapeur | — | 20,000 | 20,151 |
| Métisse | 2,2 | 0,352 | 20,503 |
| OSB | 50 | 0,600 | 21,103 |
| Pare-pluie | — | 0,020 | **21,123** |
| Échange extérieur | — | 0 | 21,123 |

**Flux et pressions partielles.** Avec l’humidité relative en fraction, $p=\mathrm{HR}\,p_{\mathrm{sat}}$.

$$p_i=0{,}60\times2\,188{,}18\ \mathrm{Pa}$$

$$p_i=1\,312{,}908\ \mathrm{Pa}$$

$$p_e=0{,}80\times364{,}90\ \mathrm{Pa}$$

$$p_e=291{,}92\ \mathrm{Pa}$$

$$g=\pi_0\frac{p_i-p_e}{\sum S_d}$$

$$g=6{,}75\times10^{-4}\frac{1\,020{,}988}{21{,}123}\ \mathrm{g/(m^2\cdot h)}$$

$$\boxed{g\simeq0{,}03263\ \mathrm{g/(m^2\cdot h)}}$$

$$p_k=p_i-\frac{g}{\pi_0}S_{d,\mathrm{cumul},k}$$

$$\mathrm{HR}_k\ (\%)=100\frac{p_k}{p_{\mathrm{sat},k}}$$

| Point | $p$ (Pa) | HR (%) |
|---|---:|---:|
| I | 1 312,91 | 60,00 |
| H | 1 312,91 | 62,68 |
| G | 1 306,82 | 63,57 |
| F | 1 305,61 | 67,63 |
| E | 338,90 | 17,55 |
| D | 321,89 | 80,53 |
| C | 292,89 | 76,10 |
| B | 291,92 | 75,85 |
| A | 291,92 | 80,00 |

### Q10
#### Solution

**DR2 — Diagramme des pressions.** Les points A à I du DR1 se lisent de gauche à droite, de l’extérieur vers l’intérieur. **S** désigne la pression saturante et **p** la pression partielle. Les abscisses séparent les interfaces sans représenter les épaisseurs à l’échelle. Les ordonnées sont en **Pa**. Les graduations « MPa » imprimées sur le DR2 sont une coquille : le DR1 et le tableau DT2.4 sont en Pa.

```text
  Pa
2200 │                                                       ╱─S
2100 │                                               S────S──
2000 │                                           ╱───
1900 │                                S─────────S
1800 │                              ╱─
1700 │                             ╱
1600 │                            ╱
1500 │                           ╱
1400 │                          ╱
1300 │                         ╱                p────p────p────p
1200 │                        ╱                ╱
1100 │                       ╱                ╱
1000 │                      ╱                ╱
 900 │                    ╱─                ╱
 800 │                   ╱                 ╱
 700 │                  ╱                 ╱
 600 │                 ╱                 ╱
 500 │                ╱                 ╱
 400 │S────S────S────S                 ╱
 300 │p────p────p────p────────────────p
     └──────────────────────────────────────────────────────────
      A    B    C    D                E         F    G    H    I
```

Au contact Métisse–OSB, la pression partielle est de 321,89 Pa pour une saturation à 399,71 Pa. Dans tout l’isolant, la pression reste au plus égale à 338,90 Pa alors que la pression saturante reste au moins égale à 399,71 Pa. Les deux tracés restent séparés dans toutes les couches.

**Aucune condensation interstitielle n’est prévue dans les conditions étudiées.**

## 3.2 — Comparaison des deux solutions

### Q11
#### Solution

| Position du voile | Membrane côté chaud | Prix de la membrane | Condensation |
|---|---|---:|---|
| OSB côté froid | Pare-vapeur | 3,40 €/m² | Aucune d’après DR1 et DR2 |
| OSB côté chaud | Frein-vapeur | 2,40 €/m² | Aucune d’après DT3 |

Dans le DT3, même au point de plus forte humidité relative indiquée (91,39 %), la pression de 365,30 Pa reste inférieure à 399,71 Pa. Les chutes dans l’OSB et le Métisse semblent permutées dans ce tableau.

$$\Delta T_{\mathrm{OSB}}=\varphi_3 R_{\mathrm{OSB}}$$

$$\Delta T_{\mathrm{OSB}}\simeq5{,}55\times0{,}09231\ \mathrm K$$

Le voile fait perdre 0,51 K sur les 17 °C à la sortie du frein-vapeur. Les 0,60 m d’air équivalent de l’OSB correspondent à la chute de 71,01 Pa du DT3. En partant de 406,95 Pa, on trouve à l’interface chaude OSB–Métisse environ **16,5 °C et 336 Pa**, sous la saturation à 1 870,49 Pa. À la sortie de l’isolant, il reste 294,29 Pa, sous les 384,86 Pa de saturation.

$$\Delta C=C_{\mathrm{pare}}-C_{\mathrm{frein}}$$

$$\Delta C=(3{,}40-2{,}40)\ \mathrm{EUR/m^2}$$

$$\boxed{\Delta C=1{,}00\ \mathrm{EUR/m^2}}$$

**Je retiens l’OSB et le frein-vapeur côté chaud.** À coût identique des éléments communs, cette disposition est la moins chère et satisfait le contrôle de condensation.

## Partie 4 — Choix d’un revêtement de plafond pour la pièce

### Q12
#### Solution

**DR3 — Chambre de 12,2 m² sous 2,70 m** (DT4.3). Le sol, la porte, la fenêtre, le placard et les cinq murs restent identiques.

$$V=S_{\mathrm{sol}}h$$

$$V=12{,}2\times2{,}70\ \mathrm{m^3}$$

$$V=32{,}94\ \mathrm{m^3}$$

À chaque fréquence $f$, on remplace la contribution du plafond BA13 dans le total du DR3. Les deux variantes couvrent chacune 12,2 m².

$$A_f=A_{\mathrm{total,BA13},f}+S_{\mathrm{plafond}}\left(\alpha_{\mathrm{nouveau},f}-\alpha_{\mathrm{BA13},f}\right)$$

$$T_{r,f}=\frac{0{,}16V}{A_f}$$

Le numérateur vaut 5,2704 pour des aires en m² et des temps en secondes. Les coefficients des dalles sont ceux du DT4.2.

À 500 Hz, le remplacement du BA13 par les dalles donne

$$A_{500}=\big[2{,}510+12{,}2(0{,}42-0{,}03)\big]\ \mathrm{m^2}$$

$$T_{r,500}=\frac{5{,}2704}{7{,}268}\ \mathrm s$$

| Plafond et grandeur | 500 Hz | 1 000 Hz | 2 000 Hz |
|---|---:|---:|---:|
| Aire équivalente hors plafond (m²) | 2,144 | 2,347 | 2,511 |
| Tissu tendu, $\alpha$ | 0,11 | 0,18 | 0,30 |
| Tissu, aire du plafond pondérée (m²) | 1,342 | 2,196 | 3,660 |
| Tissu, aire totale équivalente (m²) | 3,486 | 4,543 | 6,171 |
| **Tissu, temps (s)** | **1,512** | **1,160** | **0,854** |
| Dalles de 30 mm, $\alpha$ | 0,42 | 0,70 | 0,80 |
| Dalles, aire du plafond pondérée (m²) | 5,124 | 8,540 | 9,760 |
| Dalles, aire totale équivalente (m²) | 7,268 | 10,887 | 12,271 |
| **Dalles, temps (s)** | **0,725** | **0,484** | **0,430** |

$$\overline T_r=\frac{T_{r,500}+T_{r,1000}+T_{r,2000}}{3}$$

$$\boxed{\overline T_{\mathrm{tissu}}\simeq1{,}18\ \mathrm{s}}$$

$$\boxed{\overline T_{\mathrm{dalles}}\simeq0{,}55\ \mathrm{s}}$$

Pour la salle de restauration retenue par hypothèse, le DT4.1 impose une moyenne strictement comprise entre 0,40 et 0,80 s. **Seules les dalles acoustiques de 30 mm conviennent.** Le tissu tendu et le BA13 initial (1,88 s) laissent une réverbération excessive.

## Partie 5 — Accès aux personnes à mobilité réduite

### Q13
#### Solution

**DR4 — Tableau T2.** Le lit est vu depuis le pied, face à la fenêtre. On applique l’exemple 1 du DT5 au lit de 1,40 × 1,90 m. Avec les cotes du DT6 et du détail DT4.3, les deux distances à calculer sont

$$d_{\mathrm{gauche}}=L_{\mathrm{chambre}}-L_{\mathrm{lit}}-d_{\mathrm{droite}}$$

$$d_{\mathrm{gauche}}=(3{,}14-1{,}40-0{,}90)\ \mathrm m$$

$$d_{\mathrm{pied}}=P_{\mathrm{chambre}}-\ell_{\mathrm{lit}}$$

$$d_{\mathrm{pied}}=(3{,}43-1{,}90)\ \mathrm m$$

| Critère du DR4 | Minimum retenu | Projet LOGT 1 | Conforme |
|---|---:|---:|---|
| Espace à gauche du lit, côté couloir | 0,90 m | 0,84 m | **Non** |
| Espace à droite du lit, côté escalier | 0,90 m | 0,90 m | **Oui** |
| Espace en bout de lit | 1,20 m | 1,53 m | **Oui** |
| Ouverture de la porte de la chambre | 0,80 m de largeur nominale | 0,93 m | **Oui** sur la largeur nominale |
| Largeur du couloir | 0,90 m | 1,31 m | **Oui** |

Les seuils de la porte intérieure et de la circulation sont les valeurs usuelles de cours, non détaillées dans l’extrait DT5. Le passage utile de 0,77 m minimum reste à contrôler porte ouverte à 90° sur le bloc-porte choisi. Le plan montre l’aire de rotation de diamètre 1,50 m au pied du lit. Les données sur les fenêtres (éléments de manœuvre à mi-hauteur, allège de 0,90 m) n’ont pas de ligne dans le DR4 : elles ne sont pas contrôlées ici.

**Il manque 6 cm côté couloir.** L’exemple 2 du DT5 requiert 1,20 m de chaque côté et ne convient pas davantage.

### Q14
#### Solution

$$L_{\text{nécessaire}}=L_{\mathrm{lit}}+2d_{\text{latéral,min}}$$

$$L_{\text{nécessaire}}=(0{,}90+1{,}40+0{,}90)\ \mathrm m$$

$$L_{\text{nécessaire}}=3{,}20\ \mathrm{m}$$

Un déplacement du lit seul réduirait le passage de droite, déjà au minimum. Le gain nécessaire sur la largeur de la pièce est

$$\delta_{\min}=L_{\text{nécessaire}}-L_{\mathrm{chambre}}$$

$$\delta_{\min}=(3{,}20-3{,}14)\ \mathrm m$$

**Décaler la cloison de 6 cm au minimum vers le couloir**, en conservant son épaisseur de 7 cm et la position du lit. La largeur de la chambre atteint 3,20 m et celle du couloir reste de 1,25 m. Les passages latéraux mesurent alors 0,90 m chacun.

Le déplacement doit préserver les largeurs finies, sans saillie du radiateur dans le passage, le débattement de la porte et le cercle de rotation au pied du lit.

## Bilan

La consommation annoncée dépasse le plafond calculé avec la formule imprimée du DT1.3. La prise en compte du coefficient géographique et du mode de production de l’eau chaude peut changer ce verdict. Pour le LOGT 1, les choix retenus sont **600 mm d’entraxe**, **OSB et frein-vapeur côté chaud**, **dalles acoustiques de 30 mm** et **élargissement de la chambre d’au moins 6 cm**.

# Bac technologique STI2D — Corrigé — bac STI2D 2I2D AC 2025 Nouvelle-Calédonie - Centre Aquatique Balsan’éo 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/d8dd4aeb7587a94532a557bbcdba2b930de99822#diff-53e6d71edd8c86101d0fba88e879cc62ed615e6cf3c5276459629294fed8acb8) |

## Présentation du sujet

L’épreuve de 2I2D porte sur le centre aquatique Balsan’éo de Châteauroux Métropole. Elle dure **4 h**. Les deux parties sont indépendantes et se traitent sur des copies séparées, accompagnées des documents réponses.

La partie commune (2 h 30) examine la démarche HQE, le chauffage de la halle, les eaux pluviales, la ventilation et l’eau des piscines. La partie spécifique (1 h 30) étudie l’acoustique de la salle polyvalente et les fondations du bassin extérieur.

## Partie commune (12 points)

## Partie 1 — Pourquoi le centre aquatique est labellisé bâtiment Haute Qualité Environnementale (HQE) ?

### Q1.1
#### Solution

La démarche HQE fixe des objectifs pour le bâtiment et mesure les résultats obtenus. Elle répond aux **trois piliers du développement durable**.

- **Environnemental.** La maîtrise des impacts sur tout le cycle de vie de l’ouvrage passe notamment par la réduction des consommations d’eau et d’énergie et la préservation de la biodiversité du site.
- **Sociétal.** Le bâtiment doit répondre aux usages des baigneurs et du personnel. La qualité sanitaire de l’air et de l’eau, le confort thermique et la maîtrise du bruit y contribuent.
- **Économique.** Les quatorze cibles orientent les choix de construction et de maintenance. Les économies de chauffage et d’eau réduisent les dépenses d’exploitation à prendre en compte avec l’investissement initial.

### Q1.2
#### Solution

| Niveau atteint | Cibles du DT1 |
|---|---|
| Performant | 7. Maintenance et pérennité des performances environnementales, 9. Confort acoustique, 12. Qualité sanitaire des espaces, 13. Qualité sanitaire de l’air |
| Très performant | 4. Gestion de l’énergie, 5. Gestion de l’eau, 8. Confort hygrothermique, 14. Qualité sanitaire de l’eau |

Chaque cible est comptée une seule fois, à son niveau le plus élevé.

$$p=\frac{4+4}{14}\times100$$

**Huit cibles sur quatorze, soit 57,1 %, atteignent au moins le niveau « performant ».** L’exigence 1.1 du DT2 fixe le minimum à 50 %. Elle est satisfaite.

## Partie 2 — Comment répondre à la performance de l’objectif HQE sur la gestion de l’énergie ?

### Q2.1
#### Solution

Pour une paroi de résistance thermique surfacique $R_t$ et d’aire $S$, on utilise les relations suivantes.

$$U=\frac{1}{R_t}$$

$$D=US$$

Au repère 10, le produit $1{,}52\times609$ donne 925,68 W/K. Aux repères 11 et A, les inverses de 0,71 et de 6,25 donnent respectivement 1,41 et 0,16 W/(m²·K) à deux décimales. Pour B, en conservant la précision de l’inverse, $1\,829/7{,}14$ donne 256,16 W/K au centième.

| Repère du DR1 | $S$ (m²) | $R_t$ (m²·K/W) | $U$ (W/(m²·K)) | $D$ (W/K) |
|---|---:|---:|---:|---:|
| 1. Façades RDC et R+1 | 1 620 | 7,69 | 0,13 | 210,6 |
| 2. Façades cintrées | 420 | 4,34 | 0,23 | 96,6 |
| 10. Vitrage du hall des bassins | 609 | 0,66 | 1,52 | **925,7** |
| 11. Vitrage du hall balnéo | 152 | 0,71 | **1,41** | 214,3 |
| 12. Mur-rideau de l’accueil | 178 | 0,59 | 1,69 | 300,8 |
| 14. Menuiseries horizontales | 193 | 0,62 | 1,61 | 310,7 |
| A. Toiture des bassins et de la balnéo | 3 105 | 6,25 | **0,16** | 496,8 |
| B. Autres toitures | 1 829 | 7,14 | 0,14 | **256,2** |
| C. Plancher sur RDC | 4 375 | 3,57 | 0,28 | 1 225,0 |
| D. Plancher sur extérieur | 412 | 7,14 | 0,14 | 57,7 |

La somme des déperditions du tableau 1 donne, pour l’ensemble de l’enveloppe,

$$\boxed{D_{\mathrm{totpar}}=4\,094{,}4\ \mathrm{W/K}}$$

### Q2.2
#### Solution

On additionne les produits $US$ par famille de parois. La part en pourcentage d’une famille $j$ vaut

$$p_j=100\,\frac{D_j}{D_{\mathrm{totpar}}}$$

| Famille du DR1 | Repères | Déperdition (W/K) | Part du total |
|---|---|---:|---:|
| Façades | 1 et 2 | 307,2 | 7,50 % |
| Menuiseries | 10, 11, 12 et 14 | 1 751,55 | **42,78 %** |
| Toiture | A et B | 753,0 | 18,39 % |
| Planchers | C et D | 1 282,7 | **31,33 %** |

Pour la toiture, on reporte la somme des déperditions de Q2.1, soit $496{,}8+256{,}2$. Avec le coefficient $U_B$ arrondi à 0,14 W/(m²·K), le DR1 corrigé obtient 752,9 W/K. La part arrondie à 18,39 % est la même.

**Les menuiseries et les planchers représentent ensemble 74,11 % des pertes par les parois.** Les menuiseries cumulent 1 132 m² et des coefficients élevés, de 1,41 à 1,69 W/(m²·K). Pour les planchers, le seul repère C couvre 4 375 m² et contribue pour 1 225 W/K.

### Q2.3
#### Solution

La ventilation représente 33 % du total final. Les parois en représentent donc 67 %.

$$D_{\mathrm{totpar}}=(1-0{,}33)D_{\mathrm{totfin}}$$

$$D_{\mathrm{totfin}}=\frac{4\,094{,}4}{0{,}67}\ \mathrm{W/K}$$

$$\boxed{D_{\mathrm{totfin}}\simeq 6\,111\ \mathrm{W/K}}$$

### Q2.4
#### Solution

Le DT5 donne une température extérieure moyenne de 4,1 °C en janvier. Pour une consigne de 28 °C, l’écart $T_{\mathrm{int}}-T_{\mathrm{ext}}$ vaut 23,9 K. Avec les 6 110 W/K imposés pour la suite,

$$P_{\mathrm{tp}}=D_{\mathrm{totfin}}\Delta T$$

$$P_{\mathrm{tp}}=6\,110\times23{,}9\ \mathrm W$$

La puissance perdue vaut 146 029 W, soit **146 kW** à l’unité près.

### Q2.5
#### Solution

Pour chaque orientation, on multiplie le flux solaire surfacique de janvier par la surface vitrée correspondante.

$$A_{\mathrm{sth}}=I_s S_{\text{vitrée}}$$

| Orientation | Calcul avec le DT5 | Apport (W) |
|---|---:|---:|
| Verticale sud | $84{,}5\times292$ | 24 674 |
| Verticale est | $37\times208$ | 7 696 |
| Verticale nord | $21{,}8\times274$ | 5 973,2 |
| Verticale ouest | $37{,}8\times263$ | **9 941,4** |
| Horizontale | $57{,}7\times193$ | **11 136,1** |
| **Total** | | **59 420,7** |

En janvier, le DT5 donne 37,8 W/m² à l’ouest en zone H2. Le DR2 corrigé utilise 37 W/m², valeur de la ligne est, et obtient 9 731 W à l’ouest et 59 210,3 W au total.

### Q2.6
#### Solution

La part solaire en pourcentage vaut

$$p_{\mathrm{sol}}=100\,\frac{A_{\mathrm{sth,tot}}}{P_{\mathrm{tp}}}$$

Avec les 59 420,7 W calculés à partir du DT5 et les 146 029 W de Q2.4, on obtient **40,7 %**. Cette valeur dépasse le tiers demandé. **L’exigence 1.2 est satisfaite en janvier.** Le total du DR2 corrigé donne 40,5 %, ce qui mène à la même conclusion.

## Partie 3 — Comment répondre à la performance de l’objectif HQE sur la gestion de l’eau ?

### Q3.1
#### Solution

Le coefficient de ruissellement est la fraction du volume précipité qui rejoint les bassins de la zone 1.

$$V_a=C_r V_p$$

$$V_a=0{,}82\times369\ \mathrm{m^3}$$

$$\boxed{V_a=302{,}58\ \mathrm{m^3}}$$

### Q3.2
#### Solution

Le débit de fuite de 4 L/s correspond à 14,4 m³/h. Pour évacuer le volume reçu à débit constant,

$$t_v=\frac{V_a}{D_f}$$

$$t_v=\frac{302{,}58}{14{,}4}\ \mathrm h$$

La vidange dure **21,0125 h, soit 21 h et 45 s**.

### Q3.3
#### Solution

On additionne les volumes utiles des trois bassins enterrés.

$$V_{b1}=\sum_i L_i\,l_i\,h_i$$

| Bassin du DT7 | Produit des dimensions en mètres | Volume utile (m³) |
|---|---:|---:|
| Haut du plan | $76\times3\times0{,}75$ | 171,00 |
| Milieu du plan | $100\times1\times0{,}72$ | 72,00 |
| Bas du plan | $76\times3\times0{,}69$ | 157,32 |
| **Zone 1** | | **400,32** |

La capacité dépasse de 97,74 m³ les 302,58 m³ à recueillir. Ce volume de ruissellement peut être évacué en moins de 24 h. **Les deux conditions de l’exigence 1.3 sont vérifiées.**

## Partie 4 — Comment répondre à la performance de l’objectif HQE sur les conforts hygrothermique et acoustique du centre aquatique ?

### Q4.1
#### Solution

Sur le DT8, la verticale à 26 °C de température résultante sèche coupe l’horizontale à 70 % d’humidité relative dans la **zone de confort commune aux baigneurs secs et mouillés**. Le réglage convient donc à la fois aux personnes qui sortent de l’eau et à celles qui sont déjà sèches.

### Q4.2
#### Solution

Pour chaque circuit de la centrale de traitement de l’air (CTA), le débit du conduit principal est la somme des débits de ses branches.

| Case du DR3 côté intérieur | Débits des branches (m³/h) | Débit à inscrire (m³/h) |
|---|---:|---:|
| En haut, reprise vers l’échangeur | $14\,000+30\,000+36\,000$ | **80 000** |
| En bas, insufflation vers les locaux | $32\,000+48\,000$ | **80 000** |

**Les deux flux sont équilibrés.**

### Q4.3
#### Solution

La conversion de m³/h en L/s s’effectue en multipliant par 1 000 puis en divisant par 3 600.

$$Q_{\mathrm{CTA}}=\frac{80\,000\times1\,000}{3\,600}\ \mathrm{L/s}$$

Le débit est d’environ **22 222 L/s** dans chaque sens. Il appartient à l’intervalle de 20 000 à 25 000 L/s fixé par l’exigence 1.6.2. **Le renouvellement d’air est conforme.**

### Q4.4
#### Solution

Les huit gaines identiques se partagent le débit d’un circuit. Le débit par gaine $Q_g=Q_{\mathrm{CTA}}/8$ vaut **10 000 m³/h**, soit environ 2,78 m³/s.

La section d’une gaine de diamètre intérieur 0,800 m vaut $S_g=\pi d^2/4$, soit environ 0,503 m². La vitesse moyenne se déduit de $Q_g=S_g V$.

$$V=\frac{4Q_g}{\pi d^2}$$

$$V=\frac{4\times(10\,000/3\,600)}{\pi\times0{,}800^2}\ \mathrm{m/s}$$

$$\boxed{V\simeq 5{,}53\ \mathrm{m/s}}$$

La vitesse reste inférieure à 6 m/s. **Le critère acoustique de l’exigence 1.6.1 est respecté.**

## Partie 5 — Comment répondre à la performance de l’objectif HQE sur la qualité sanitaire de l’eau ?

### Q5.1
#### Solution

Pour une fréquentation annuelle $N$ de 245 000 baigneurs et un volume annuel $V_i$ en m³, le ratio en litres par baigneur vaut

$$r_i=\frac{1\,000 V_i}{N}$$

Le renouvellement donne $8\,082\,000/245\,000$, soit environ 32,99 L par baigneur. Les douches donnent $4\,893\,000/245\,000$, soit environ 19,97 L par baigneur. On reporte les valeurs arrondies à l’unité pour ces deux postes.

| Poste | Volume annuel du DT9 (m³) | Ratio du DR4 (L/baigneur) |
|---|---:|---:|
| Nettoyage, lavabos et sanitaires | 2 936 | 12 |
| Évaporation | 3 221 | 13,15 |
| Vidange | 3 190 | 13 |
| Renouvellement des bassins | 8 082 | **33** |
| Douches | 4 893 | **20** |
| Arrosage | 1 | Négligeable |
| **Total** | **22 323** | **91,15** |

La somme des ratios du tableau est de **91,15 L par baigneur**. Il faut entourer la **lettre C** sur le DR4, qui correspond à la tranche de 80 à 100 L par baigneur. La consommation reste inférieure à 100 L par baigneur, conformément à l’exigence 1.5.3.

### Q5.2
#### Solution

De 7 h à 19 h, la piscine est ouverte 12 h. Au débit de 526 m³/h, le volume d’eau traité est de 6 312 m³. La consommation journalière de 1,5 kg de chlore représente $1{,}5\times10^6$ mg.

Le rapport de la masse journalière au volume traité pendant l’ouverture vaut, avec le débit $q$ exprimé en L/h,

$$Q_c=\frac{m_{\mathrm{chlore}}}{q\,\Delta t}$$

$$Q_c=\frac{1{,}5\times10^6}{526\times1\,000\times12}\ \mathrm{mg/L}$$

$$\boxed{Q_c\simeq 0{,}24\ \mathrm{mg/L}}$$

Cette valeur moyenne dépasse 0,2 mg/L. **L’exigence 1.5.2 est satisfaite dans le modèle du sujet.**

## Partie spécifique — Architecture et construction (8 points)

## Partie A — Le confort acoustique de la salle polyvalente est-il conforme au cahier des charges ?

### QA.1
#### Solution

On assimile la salle à un parallélépipède. Le plan simplifié du DTS1 donne 20,65 m de longueur, 11,98 m de largeur et 3,20 m de hauteur sous plafond.

$$V_1=L\,l\,h_1$$

$$V_1=20{,}65\times11{,}98\times3{,}20\ \mathrm{m^3}$$

Le volume initial est de **791,6 m³**. Le sol et le plafond ont chacun une aire de 247,4 m². La baie de 12 m sur 2,50 m occupe 30 m². Le plâtre couvre le reste des murs, soit $2(L+l)h_1-30$ en m².

L’aire d’absorption équivalente s’obtient en pondérant chaque surface par son coefficient à 500 Hz.

$$A_{\mathrm{eq}}=\sum_i\alpha_i A_i$$

| Surface du DRS1 | $\alpha_i$ à 500 Hz | $A_i$ (m²) | $\alpha_i A_i$ (m²) |
|---|---:|---:|---:|
| Verre | 0,18 | 30,0 | 5,4 |
| Plâtre peint | 0,02 | 178,8 | 3,6 |
| Plancher bois | 0,07 | 247,4 | 17,3 |
| Plafond béton | 0,02 | 247,4 | 4,9 |
| **Total** | | | **31,2** |

D’après la formule de Sabine,

$$T_{r,1}=0{,}161\,\frac{V_1}{A_{\mathrm{eq},1}}$$

$$T_{r,1}\simeq 0{,}161\,\frac{791{,}6}{31{,}2}\ \mathrm s$$

$$\boxed{T_{r,1}\simeq 4{,}08\ \mathrm s}$$

### QA.2
#### Solution

Le faux plafond ramène la hauteur à 2,80 m. L’épaisseur des panneaux est négligée, donc la surface au sol reste inchangée.

$$V_2=L\,l\,h_2$$

$$V_2=20{,}65\times11{,}98\times2{,}80\ \mathrm{m^3}$$

On obtient **692,7 m³** au dixième. Le rideau masque les 30 m² de la baie. Le DTS3 demande de compter environ deux longueurs de tissu à cause des plis. Sur 2,50 m de hauteur, la surface développée du rideau vaut donc environ $2\times12\times2{,}50=60\ \mathrm{m^2}$. Le DRS2 donne les surfaces de plâtre et de pin après doublage.

| Surface du DRS2 | $\alpha_i$ à 500 Hz | $A_i$ (m²) | $\alpha_i A_i$ (m²) |
|---|---:|---:|---:|
| Rideaux devant la baie | 0,50 | 60,0 | 30,0 |
| Plâtre peint | 0,02 | 67,1 | 1,3 |
| Panneaux en pin maritime | 0,60 | 85,7 | 51,4 |
| Plancher bois | 0,07 | 247,4 | 17,3 |
| Faux plafond acoustique | 0,30 | 247,4 | 74,2 |
| **Total calculé avant arrondi des contributions** | | | **174,3** |

$$T_{r,2}=0{,}161\,\frac{V_2}{A_{\mathrm{eq},2}}$$

$$T_{r,2}\simeq 0{,}161\,\frac{692{,}7}{174{,}3}\ \mathrm s$$

**Le temps final de 0,64 s à 500 Hz respecte le maximum de 1 s fixé par le DTS3.** Le DRS2 corrigé utilise la surface projetée de la baie, soit 30 m². Avec cette convention, l’aire d’absorption équivalente est d’environ 159,3 m² et le temps final vaut 0,70 s.

### QA.3
#### Solution

Pour 1 m² de paroi de 0,32 m d’épaisseur, le volume de béton $V=Se$ vaut 0,32 m³. La masse est proportionnelle à ce volume.

$$m=\rho V$$

$$m=2\,500\times0{,}32\ \mathrm{kg}$$

**La paroi de 1 m² a une masse de 800 kg**, soit une masse surfacique de 800 kg/m².

### QA.4
#### Solution

Le passage de 100 à 800 kg/m² correspond à trois doublements. Le DTS2 prévoit une augmentation de 6 dB par doublement, à partir de 45 dB.

$$R_w=R_{w,\text{réf}}+3\times6\ \mathrm{dB}$$

$$\boxed{R_w=63\ \mathrm{dB}}$$

**La paroi satisfait au minimum de 60 dB imposé par le DTS3 pour l’affaiblissement.** L’objectif de 55 dB concerne l’isolement $D_{nT}$ entre locaux, qui dépend aussi des transmissions par les autres parois. Le calcul de $R_w$ seul ne le mesure pas.

## Partie B — Comment valider le bon dimensionnement des semelles de fondation ?

### QB.1
#### Solution

L’emprise du bassin extérieur est le produit de sa longueur par sa largeur, soit $50\times12{,}5$ ou **625 m²**. Le DRS3 corrigé modélise l’acier par la tôle du fond horizontal, de même emprise que la dalle. Pour chaque élément d’épaisseur ou de profondeur moyenne $e_i$,

$$V_i=S e_i$$

$$m_i=\rho_i V_i$$

| Élément du DRS3 | $\rho$ (kg/m³) | Hauteur ou épaisseur (m) | $V$ (m³) | $m$ (kg) |
|---|---:|---:|---:|---:|
| Eau | 1 000 | 1,80 | 1 125 | 1 125 000 |
| Fond en acier inoxydable | 7 800 | 0,010 | 6,25 | 48 750 |
| Dalle en béton armé | 2 500 | 0,35 | 218,75 | 546 875 |
| **Total** | | | | **1 720 625** |

### QB.2
#### Solution

Avec $g=10\ \mathrm{m/s^2}$, la charge permanente est le poids total de l’eau, de l’acier et de la dalle.

$$G=m_{\mathrm{tot}}g$$

$$G=17\,206\,250\ \mathrm N$$

$$\boxed{G=17\,206{,}25\ \mathrm{kN}}$$

Cette charge se répartit sur les 625 m² du bassin.

$$G_k=\frac{G}{S}$$

$$\boxed{G_k=27{,}53\ \mathrm{kN/m^2}}$$

### QB.3
#### Solution

À l’affluence maximale retenue, trois personnes de 70 kg occupent 2 m². La charge d’exploitation surfacique est leur poids rapporté à cette aire.

$$Q_k=\frac{n m_{\mathrm{pers}} g}{S_{\text{occupée}}}$$

$$Q_k=\frac{3\times70\times10}{2}\ \mathrm{N/m^2}$$

$$\boxed{Q_k=1{,}05\ \mathrm{kN/m^2}}$$

### QB.4
#### Solution

Un voile intérieur reprend une demi-travée libre de chaque côté et sa propre épaisseur. D’après la coupe du DTS4, la bande de dalle correspondante a pour largeur

$$b=\left(\frac{4{,}80}{2}+0{,}20+\frac{4{,}80}{2}\right)\mathrm m$$

Cette largeur de 5 m s’étend sur les 12,50 m de longueur du voile. La surface reprise vaut $S_v=bL_v$, soit **62,5 m²**.

### QB.5
#### Solution

Le DRS4 fixe la charge permanente surfacique à 27,5 kN/m². On multiplie les deux charges surfaciques par $S_v$ et on ajoute le poids propre du voile aux charges permanentes.

| Élément du DRS4 | $G_k$ (kN/m²) | $G$ (kN) | $Q_k$ (kN/m²) | $Q$ (kN) |
|---|---:|---:|---:|---:|
| Usagers | — | — | 1,05 | 65,6 |
| Eau, acier et dalle | 27,5 | 1 718,8 | — | — |
| Voile | — | 115 | — | — |

Avant arrondi, la charge permanente totale $G_k S_v+G_{\mathrm{voile}}$ vaut 1 833,75 kN et la charge d’exploitation $Q_k S_v$ vaut 65,625 kN. La combinaison aux états limites ultimes est

$$P_{\mathrm{ELU}}=1{,}35 G+1{,}50 Q$$

$$P_{\mathrm{ELU}}=(1{,}35\times1\,833{,}75+1{,}50\times65{,}625)\ \mathrm{kN}$$

$$\boxed{P_{\mathrm{ELU}}=2\,574\ \mathrm{kN}}$$

### QB.6
#### Solution

On retient pour la suite la charge imposée de 2 580 kN, soit 2 580 000 N. La résistance admissible de 3 daN/cm² équivaut à 30 N/cm². Avec une pression uniforme, la surface d’appui minimale vérifie

$$S_{\min}=\frac{P_{\mathrm{ELU}}}{\sigma_{\max}}$$

$$S_{\min}=\frac{2\,580\,000}{30}\ \mathrm{cm^2}$$

La semelle doit donc offrir au moins 86 000 cm² sur la longueur de 1 250 cm du voile.

$$l_{\min}=\frac{S_{\min}}{L_v}$$

$$\boxed{l_{\min}=68{,}8\ \mathrm{cm}}$$

### QB.7
#### Solution

La largeur proposée de 70 cm dépasse de 1,2 cm le minimum calculé. La pression correspondante vaut

$$\sigma=\frac{P_{\mathrm{ELU}}}{L_v l_{\mathrm{sem}}}$$

$$\sigma=\frac{2\,580\,000}{1\,250\times70}\ \mathrm{N/cm^2}$$

On obtient environ 29,49 N/cm², en dessous des 30 N/cm² admissibles. **La largeur de 70 cm convient pour le critère de portance étudié.**

## Bilan

Huit cibles HQE atteignent au moins le niveau « performant » pour sept requises. Les apports solaires de janvier couvrent plus du tiers des pertes thermiques. La zone 1 peut stocker puis évacuer le ruissellement de la crue étudiée en moins d’une journée. Les débits d’air, la vitesse dans les gaines et les deux indicateurs relatifs à l’eau respectent les exigences vérifiées.

Dans la salle polyvalente, les traitements ramènent la réverbération de **4,08 s à 0,64 s** avec la surface développée du rideau et la paroi atteint **63 dB** d’affaiblissement estimé. Pour le bassin extérieur, les **70 cm** prévus pour la semelle dépassent les **68,8 cm** nécessaires dans le modèle de calcul.

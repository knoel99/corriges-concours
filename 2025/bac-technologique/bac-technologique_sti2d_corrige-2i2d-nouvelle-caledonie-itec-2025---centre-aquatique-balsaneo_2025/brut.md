# Bac technologique STI2D — Corrigé — 2I2D Nouvelle-Calédonie ITEC 2025 - Centre Aquatique Balsan’éo 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f8b65bebbc9aacb03c38c6bb03d63c3c291c9642#diff-e56e1af99a606b0c387cba6cd9df0a6553737115a108ac5a372fd8ac236dc17a) |

## Présentation du sujet

Le centre aquatique Balsan’éo de Châteauroux Métropole doit concilier économies de ressources, confort des baigneurs et accès au bassin de compétition. Les 27 questions se répartissent en deux volets indépendants. La partie commune étudie la démarche HQE, les pertes thermiques, la gestion des eaux et le traitement de l’air. La partie spécifique ITEC porte sur le siège hydraulique de mise à l’eau, son ancrage et son piston.

L’épreuve dure 4 h. Les deux parties sont à traiter sur des copies séparées, avec les documents réponses.

## Partie commune (12 points, 2 h 30)

## Partie 1 — Pourquoi le centre aquatique est labellisé bâtiment Haute Qualité Environnementale (HQE) ?

### Q1.1
#### Solution

La démarche HQE fixe des objectifs et mesure les résultats sur l’ensemble du cycle de vie du bâtiment. Elle associe les trois piliers du développement durable.

- **Environnemental** — La maîtrise des consommations d’eau et d’énergie et la rétention des eaux pluviales réduisent les impacts du centre sur son milieu.
- **Sociétal** — La qualité sanitaire de l’eau et de l’air, le confort thermique et la limitation du bruit répondent aux besoins des usagers.
- **Économique** — Les quatorze cibles guident les choix de construction et de maintenance. Les économies de chauffage et d’eau contribuent à maîtriser les dépenses d’exploitation.

### Q1.2
#### Solution

Le profil du DT1 donne les niveaux suivants.

| Niveau atteint | Cibles | Nombre |
|---|---|---:|
| Performant | 7. Maintenance et pérennité des performances environnementales, 9. Confort acoustique, 12. Qualité sanitaire des espaces, 13. Qualité sanitaire de l’air | 4 |
| Très performant | 4. Gestion de l’énergie, 5. Gestion de l’eau, 8. Confort hygrothermique, 14. Qualité sanitaire de l’eau | 4 |

$$f=\frac{4+4}{14}$$

$$\boxed{f\simeq 57{,}1\,\%}$$

**L’exigence 1.1 du DT2 est satisfaite.** Huit cibles atteignent au moins le niveau « Performant » pour un minimum de sept, soit la moitié des quatorze cibles.

## Partie 2 — Comment répondre à la performance de l’objectif HQE sur la gestion de l’énergie ?

### Q2.1
#### Solution

Pour une paroi de résistance thermique surfacique $R_t$ et de surface $S$, le coefficient de transmission vaut $U=1/R_t$. La déperdition par kelvin vaut $D=US$.

**DR1, tableau 1.** Les quatre cases à compléter figurent en gras.

| Repère | Paroi | $S$ (m²) | $R_t$ (m²·K/W) | $U$ (W/(m²·K)) | $D$ (W/K) |
|---|---|---:|---:|---:|---:|
| 1 | Façades RDC et R+1 | 1 620 | 7,69 | 0,13 | 210,6 |
| 2 | Façades cintrées | 420 | 4,34 | 0,23 | 96,6 |
| 10 | Vitrage du hall des bassins | 609 | 0,66 | 1,52 | **925,7** |
| 11 | Vitrage du hall balnéo | 152 | 0,71 | **1,41** | 214,3 |
| 12 | Mur rideau du hall d’accueil | 178 | 0,59 | 1,69 | 300,8 |
| 14 | Menuiseries horizontales | 193 | 0,62 | 1,61 | 310,7 |
| A | Toiture des bassins et de la balnéo | 3 105 | 6,25 | **0,16** | 496,8 |
| B | Autres toitures | 1 829 | 7,14 | 0,14 | **256,2** |
| C | Plancher sur RDC | 4 375 | 3,57 | 0,28 | 1 225,0 |
| D | Plancher sur extérieur | 412 | 7,14 | 0,14 | 57,7 |

Les deux coefficients manquants se déduisent de $1/0{,}71$ et $1/6{,}25$. Pour la ligne 10, le produit $1{,}52\times609$ donne $925{,}68\ \mathrm{W/K}$. Pour la ligne B, le quotient $1\,829/7{,}14$ donne $256{,}16\ \mathrm{W/K}$ avant arrondi au dixième.

La somme des dix valeurs affichées donne la déperdition totale des parois.

$$D_{\mathrm{totpar}}=\sum_i D_i$$

$$\boxed{D_{\mathrm{totpar}}=4\,094{,}4\ \mathrm{W/K}}$$

### Q2.2
#### Solution

La part d’une famille de parois dans les pertes par transmission s’écrit

$$f_{\mathrm{famille}}=\frac{D_{\mathrm{famille}}}{D_{\mathrm{totpar}}}.$$

**DR1, tableau 2.** À partir des lignes complétées en Q2.1, les toitures totalisent $496{,}8+256{,}2$ et les planchers $1\,225+57{,}7$, en W/K. Pour les façades et les menuiseries, on conserve les valeurs données dans le tableau 2.

| Famille | Repères | Déperdition (W/K) | Part (%) |
|---|---|---:|---:|
| Façades | 1 et 2 | 307,2 | 7,50 |
| Menuiseries | 10, 11, 12 et 14 | 1 751,55 | 42,78 |
| Toitures | A et B | 753,0 | 18,39 |
| Planchers | C et D | 1 282,7 | 31,33 |

Le corrigé fourni indique 752,9 W/K pour les toitures. On retrouve ce résultat avec le coefficient $U_B$ arrondi à 0,14 W/(m²·K). La part des toitures reste de 18,39 %.

**Les menuiseries et les planchers concentrent 74,11 % des pertes par les parois.** Les menuiseries cumulent 1 132 m² de surface et des coefficients de transmission élevés, de 1,41 à 1,69 W/(m²·K). Pour les planchers, la seule surface de 4 375 m² du repère C entraîne une perte de 1 225 W/K.

### Q2.3
#### Solution

La ventilation mécanique contrôlée (VMC) représente 33 % des déperditions **finales**. Les parois représentent donc les 67 % restants.

$$D_{\mathrm{totfin}}=D_{\mathrm{totpar}}+0{,}33\,D_{\mathrm{totfin}}$$

$$D_{\mathrm{totfin}}=\frac{D_{\mathrm{totpar}}}{1-0{,}33}$$

$$\boxed{D_{\mathrm{totfin}}\simeq 6\,111\ \mathrm{W/K}}$$

### Q2.4
#### Solution

En janvier, le DT5 donne une température extérieure moyenne de 4,1 °C. La halle est maintenue à 28 °C. Avec les 6 110 W/K imposés pour la suite, on obtient

$$P_{\mathrm{tp}}=D_{\mathrm{totfin}}(T_{\mathrm{int}}-T_{\mathrm{ext}})$$

$$P_{\mathrm{tp}}=6\,110\times(28-4{,}1)$$

$$P_{\mathrm{tp}}=146\,029\ \mathrm{W}$$

**La perte thermique est bien d’environ 146 kW.**

### Q2.5
#### Solution

Pour chaque orientation, l’apport est le produit de la puissance solaire reçue par mètre carré et de la surface vitrée.

$$A_{\mathrm{sth}}=I_s S_{\text{vitrée}}$$

**DR2, tableau 3.** Châteauroux se situe en zone H2. On utilise les valeurs de janvier du DT5.

| Orientation | Produit en W | Apport (W) |
|---|---:|---:|
| Verticale sud | $84{,}5\times292$ | 24 674 |
| Verticale est | $37\times208$ | 7 696 |
| Verticale nord | $21{,}8\times274$ | 5 973,2 |
| Verticale ouest | $37{,}8\times263$ | 9 941,4 |
| Horizontale | $57{,}7\times193$ | 11 136,1 |
| **Total** | | **59 420,7** |

Le DR2 corrigé utilise 37 W/m² à l’ouest. Cette valeur est celle de l’est dans le DT5. Elle donne 9 731 W pour l’ouest et 59 210,3 W au total.

### Q2.6
#### Solution

La fraction de la puissance perdue que couvrent les apports solaires vaut

$$f_{\mathrm{sol}}=\frac{A_{\mathrm{sth,tot}}}{P_{\mathrm{tp}}}.$$

Avec le total obtenu à partir du DT5, le calcul donne

$$f_{\mathrm{sol}}=\frac{59\,420{,}7}{146\,029}$$

$$\boxed{f_{\mathrm{sol}}\simeq 40{,}7\,\%}$$

Ce taux dépasse le tiers demandé. **L’exigence 1.2 du DT2 est satisfaite en janvier.** Le total indiqué dans le DR2 corrigé donne 40,5 %, ce qui conduit à la même conclusion.

## Partie 3 — Comment répondre à la performance de l’objectif HQE sur la gestion de l’eau ?

### Q3.1
#### Solution

Le coefficient de ruissellement est le rapport du volume à recueillir au volume précipité. Pour la crue centennale, on obtient

$$V_a=C_r V_p$$

$$V_a=0{,}82\times369$$

$$\boxed{V_a=302{,}58\ \mathrm{m^3}}$$

### Q3.2
#### Solution

Le volume à évacuer est de 302 580 L. Au débit de fuite constant de 4 L/s, le quotient $t_v=V_a/D_f$ donne une durée de 75 645 s. En heures, on obtient

$$t_v=\frac{302\,580}{3\,600\times4}\ \mathrm{h}$$

$$\boxed{t_v=21{,}0125\ \mathrm{h}}$$

Il faut donc **21 h et 45 s**.

### Q3.3
#### Solution

Le volume utile de la zone 1 est la somme des volumes des trois bassins rectangulaires du DT7.

$$V_{b1}=\sum_i L_i\,l_i\,h_i$$

$$V_{b1}=76\times3\times0{,}75+100\times1\times0{,}72+76\times3\times0{,}69$$

$$\boxed{V_{b1}=400{,}32\ \mathrm{m^3}}$$

Les 302,58 m³ à stocker laissent une réserve de **97,74 m³**. Leur évacuation demande moins de 24 h. **Les deux conditions de l’exigence 1.3 sont remplies.**

## Partie 4 — Comment répondre à la performance de l’objectif HQE sur les conforts hygrothermique et acoustique du centre aquatique ?

### Q4.1
#### Solution

Sur le diagramme du DT8, la verticale de température résultante sèche 26 °C coupe l’horizontale d’humidité relative 70 % dans la **zone de confort commune aux baigneurs secs et mouillés**. Ce réglage de la centrale de traitement de l’air (CTA) convient donc aussi bien à la personne qui attend sur la plage qu’à celle qui sort de l’eau.

### Q4.2
#### Solution

Au niveau de l’échangeur, le débit de chaque circuit est la somme des débits de ses branches. Les deux cases du DR3 se complètent ainsi.

| Conduite côté intérieur | Somme des débits (m³/h) | Débit (m³/h) |
|---|---:|---:|
| En haut, reprise vers l’échangeur | $14\,000+30\,000+36\,000$ | **80 000** |
| En bas, insufflation vers les halles | $32\,000+48\,000$ | **80 000** |

**Les débits d’air neuf et d’air extrait s’équilibrent.**

### Q4.3
#### Solution

Un mètre cube contient 1 000 L et une heure dure 3 600 s. Le débit de renouvellement est donc

$$Q_{\mathrm{air}}=\frac{80\,000\times1\,000}{3\,600}\ \mathrm{L/s}$$

$$\boxed{Q_{\mathrm{air}}\simeq 22\,222\ \mathrm{L/s}}$$

Cette valeur se situe entre 20 000 et 25 000 L/s. **La CTA respecte l’exigence 1.6.2.**

### Q4.4
#### Solution

Le débit se répartit également entre huit gaines. Chacune transporte $Q_g=Q_{\mathrm{air}}/8$, soit **10 000 m³/h** ou environ **2,78 m³/s**.

Pour une gaine circulaire de diamètre intérieur $d=0{,}800\ \mathrm{m}$, la section vaut $S=\pi d^2/4$. La relation $Q_g=SV$ donne

$$V=\frac{4Q_g}{\pi d^2}$$

$$V=\frac{4\times(10\,000/3\,600)}{\pi\times0{,}800^2}\ \mathrm{m/s}$$

$$\boxed{V\simeq 5{,}53\ \mathrm{m/s}}$$

La vitesse reste inférieure à 6 m/s. **Le critère de limitation du bruit fixé par l’exigence 1.6.1 est respecté.**

## Partie 5 — Comment répondre à la performance de l’objectif HQE sur la qualité sanitaire de l’eau ?

### Q5.1
#### Solution

Pour un volume annuel $V_i$ en m³ et une fréquentation annuelle $N$ de 245 000 baigneurs, le nombre de litres par baigneur vaut

$$r_i=\frac{1\,000\,V_i}{N}.$$

Les 8 082 m³ de renouvellement donnent environ 32,99 L par baigneur et les 4 893 m³ des douches environ 19,97 L. On complète le tableau 4 en arrondissant ces deux postes au litre.

| Poste du DR4 | Volume annuel du DT9 (m³) | Litres par baigneur |
|---|---:|---:|
| Nettoyage, lavabos et sanitaires | 2 936 | 12 |
| Évaporation | 3 221 | 13,15 |
| Vidange | 3 190 | 13 |
| Renouvellement des bassins | 8 082 | **33** |
| Douches | 4 893 | **20** |
| Arrosage | 1 | Négligeable |
| **Total** | **22 323** | **91,15** |

Avec les arrondis du DR4, le total se situe dans la tranche de 80 à 100 L par baigneur. **La lettre à entourer est C.** La consommation est strictement inférieure à 100 L par baigneur, conformément à l’exigence 1.5.3.

### Q5.2
#### Solution

De 7 h à 19 h, le volume traité au débit $Q$ pendant la durée $t$ vaut $V=Qt$, soit 6 312 m³ ou 6 312 000 L. La masse journalière de 1,5 kg correspond à 1 500 000 mg.

$$Q_c=\frac{m_{\mathrm{chlore}}}{V}$$

$$Q_c=\frac{1\,500\,000}{526\times12\times1\,000}\ \mathrm{mg/L}$$

$$\boxed{Q_c\simeq 0{,}238\ \mathrm{mg/L}}$$

La consommation par litre traité, soit environ **0,24 mg/L**, dépasse 0,2 mg/L. **L’exigence 1.5.2 du DT2 est vérifiée dans le modèle de l’épreuve.**

## Partie spécifique — Innovation technologique et éco-conception (8 points, 1 h 30)

## Partie A — Comment valider le système de mise à l’eau ?

### QA.1
#### Solution

Le **siège ascenseur hydraulique** convient au bassin enterré. La personne à mobilité réduite (PMR) actionne seule une vanne pour descendre et remonter. La pression du réseau d’eau permet le levage sans batterie. On peut déplacer le siège d’un bassin à l’autre. Seuls les socles restent scellés. Il accepte 120 kg et pivote de 180°.

L’élévateur à vérin motorisé, le siège à treuil manuel et le fauteuil mécanique à 5 159 € exigent l’aide d’un tiers. Parmi les modèles à manœuvre autonome, le siège retenu coûte **5 399 € TTC** selon le DTS1. Le fauteuil électrique mobile coûte 9 935 € et la plateforme hydraulique déplaçable 15 149 €. Le siège satisfait donc les critères d’autonomie, d’énergie, de mobilité et de coût. Le prix de 5 339 € indiqué dans le corrigé fourni conduit au même choix.

### QA.2
#### Solution

Le DRS1 décrit le mouvement de la tige par rapport au flasque supérieur du corps du vérin. L’axe $z$ est vertical.

| Zone d’étude | Liaison | Mouvement autorisé |
|---|---|---|
| Dans l’eau, exigence 1.5.2 | **Glissière** de direction $\vec z$ | Translation verticale seule |
| Hors de l’eau, exigence 1.5.1 | **Hélicoïdale** d’axe $(O,\vec z)$ | Translation verticale et rotation autour du même axe, liées entre elles |

Sur les symboles de principe ci-dessous, le trait vertical représente la tige et le trait latéral relie le guide au corps du vérin.

```text
   Glissière              Hélicoïdale
       ↑ z                     ↑ z
       │                       │
     ┌─┴──┐                  ╭─┴─╮
    ╱    ╱│                  ╰───╯
   ┌────┐ │                  │  ╱│
───┤    │ │               ───┤ ╱ │
   │    │╱                   │╱  │
   └───┬┘                    ╰─┬─╯
       │                       │
```

### QA.3
#### Solution

La rainure du flasque fixe reçoit le rail solidaire de la tige. Lorsque la tige descend sous l’effet du poids, la portion basse en hélice impose une **rotation de 180°**. Le siège passe de la plage à l’aplomb du bassin. La partie rectiligne du rail s’engage ensuite dans la rainure et empêche toute nouvelle rotation.

Une fois au-dessus de l’eau, la personne descend verticalement jusqu’à immersion complète du siège. **Le transfert vers la zone de nage satisfait l’exigence 1.5 du DTS1.**

### QA.4
#### Solution

Le vérin soulève la masse mobile du piston et du siège, soit 35 kg, et une personne de 120 kg au maximum.

$$m_{\mathrm{tm}}=m_{\mathrm{mobile}}+m_{\mathrm{personne}}$$

$$\boxed{m_{\mathrm{tm}}=155\ \mathrm{kg}}$$

Avec $g=10\ \mathrm{m/s^2}$, le poids maximal vaut

$$P_{\mathrm{tm}}=m_{\mathrm{tm}}g$$

$$\boxed{P_{\mathrm{tm}}=1\,550\ \mathrm{N}}$$

### QA.5
#### Solution

À l’équilibre hors de l’eau, la force de pression $pS$ compense le poids total. Le piston de diamètre $d$ a pour section $S=\pi d^2/4$. La pression minimale théorique vaut

$$p_{\min}=\frac{4P_{\mathrm{tm}}}{\pi d^2}.$$

Le poids vaut 155 daN et le diamètre 10 cm. Un décanewton par centimètre carré correspond à un bar.

$$p_{\min}=\frac{4\times155}{\pi\times10^2}\ \mathrm{bar}$$

$$\boxed{p_{\min}\simeq 1{,}974\ \mathrm{bar}}$$

La pression du réseau, comprise entre 2 et 3 bars, dépasse ce seuil. **Le levage d’une personne de 120 kg est possible dans le modèle sans pertes**, avec une marge d’environ 0,026 bar à 2 bars.

## Partie B — Comment valider l’ancrage La Maison de la Piscine (LMP) ?

### QB.1
#### Solution

La roulette ne touche pas la paroi en C. Dans le modèle du DRS2, le système $S$ est en équilibre sous trois forces coplanaires non parallèles. Leurs droites d’action se coupent en I, intersection de la verticale de G et de la droite donnée en B. L’action en $A$ est donc portée par $(AI)$.

$$\vec P+\vec A_{0\to S}+\vec B_{0\to S}=\vec 0$$

À partir du point de départ du dynamique, on trace le poids vers le bas. Par son extrémité, on mène la parallèle à $(AI)$ et par son origine la parallèle à $(BI)$. Leur intersection ferme le triangle des forces. L’échelle de 500 N pour 20 mm donne 25 N par millimètre.

| Action sur $S$ | Point | Droite | Sens | Longueur | Intensité (N) |
|---|---|---|---|---:|---:|
| $\vec P$ | G | $(GI)$ | Verticalement vers le bas | 62 mm | $62\times25=1\,550$ |
| $\vec B_{0\to S}$ | B | $(BI)$ | Vers le haut et la droite (sens B vers I) | 106 mm | $106\times25=2\,650$ |
| $\vec A_{0\to S}$ | A | $(AI)$ | Vers le bas et la gauche (sens I vers A) | 45 mm | $45\times25=1\,125$ |

Les réactions ont donc pour intensités **environ 1 125 N en A et 2 650 N en B**.

### QB.2
#### Solution

La projection orthogonale du vecteur $\vec A_{0\to S}$ sur la verticale du DRS2 mesure 43 mm vers le bas. Avec l’axe $z$ orienté vers le haut, la composante vaut

$$A_z=-43\times\frac{500}{20}\ \mathrm{N}$$

$$\boxed{A_z\simeq -1\,075\ \mathrm{N}}$$

Par action réciproque, l’effort d’arrachement exercé sur l’ancrage est de **1,075 kN vers le haut**. Le détail de fixation du plan DTS4 indique une **tige M10**.

### QB.3
#### Solution

Pour la fixation inox M10, la colonne « Traction, service » du DTS3 indique $N_{\mathrm{rec}}=9{,}6\ \mathrm{kN}$. Le coefficient de sécurité en traction vaut

$$C_s=\frac{N_{\mathrm{rec}}}{\lvert A_z\rvert}$$

$$C_s=\frac{9{,}6}{1{,}075}$$

$$\boxed{C_s\simeq 8{,}93}$$

La résistance en service est 8,93 fois la traction appliquée. **L’ancrage est validé en traction pour le cas étudié.**

## Partie C — Comment valider le choix du matériau du châssis du siège de mise à l’eau ?

### QC.1
#### Solution

On retient un **acier inoxydable 316L poli miroir**. Les 2 % de molybdène de la nuance 316 améliorent la résistance à la corrosion en milieu agressif. La faible teneur en carbone de la variante L convient à la réalisation du tube soudé. Le DTS5 recommande la finition polie miroir pour les abords de piscine.

### QC.2
#### Solution

Le DTS5 indique une limite d’élasticité de $1{,}700\times10^8\ \mathrm{Pa}$, soit **170 MPa**. Au raccordement supérieur des tubes, la contrainte maximale de von Mises calculée vaut $1{,}515\times10^8\ \mathrm{Pa}$, soit **151,5 MPa**.

$$\Delta\sigma=R_e-\sigma_{\mathrm{max}}$$

$$\boxed{\Delta\sigma=18{,}5\ \mathrm{MPa}}$$

La contrainte maximale reste inférieure à la limite d’élasticité. **Le piston en 316L reste dans le domaine élastique sous le chargement simulé.**

## Bilan

En janvier, les apports solaires couvrent plus du tiers des pertes thermiques. La zone 1 peut retenir puis évacuer la crue étudiée en moins d’une journée. Le réglage de la CTA convient aux deux catégories de baigneurs et les indicateurs d’eau respectent les seuils du DT2.

Le siège assure le transfert autonome de la plage au bassin. Pour la charge maximale étudiée, la pression théorique nécessaire est inférieure à 2 bars, la traction reste admissible pour la fixation M10 et la contrainte du piston reste inférieure à 170 MPa.

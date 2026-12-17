# Bac technologique STI2D — 2I2D Nouvelle-Calédonie ITEC 2025 - Centre Aquatique Balsan’éo · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/ff7120438d61519776b6d2d59f50c3f69f4cbcac#diff-838c7334e7771ba01187483a5baca570d9457ed6290ec12789cc7b4d3258fd9f) |

## Présentation du sujet

L’épreuve de 2I2D dure quatre heures. La partie commune, sur 12 points, étudie les performances environnementales du centre aquatique Balsan’éo à Châteauroux. La partie spécifique ITEC, sur 8 points, valide un siège de mise à l’eau pour personnes à mobilité réduite. Les deux parties sont indépendantes et se traitent sur des copies séparées.

## Partie commune (12 points)

La démarche Haute Qualité Environnementale (HQE) est étudiée à travers les besoins de chauffage, la gestion de l’eau, le confort des usagers et le traitement de l’eau des bassins.

## Partie 1 — Pourquoi le centre aquatique est labellisé bâtiment Haute Qualité Environnementale (HQE) ?

### Q1.1

#### Solution

- **Pilier environnemental.** La démarche vise à maîtriser les impacts sur tout le cycle de vie du bâtiment. À Balsan’éo, la rétention des eaux pluviales et la préservation de la biodiversité participent à cet objectif.
- **Pilier social.** Le bâtiment doit offrir aux usagers un cadre sain et confortable. La maîtrise de l’humidité, du bruit et de la qualité sanitaire de l’eau répond à ce besoin.
- **Pilier économique.** La diminution des besoins en eau et en énergie réduit les coûts d’exploitation. L’isolation et les apports solaires contribuent à limiter les dépenses de chauffage.

### Q1.2

#### Solution

| Niveau atteint dans le DT1 | Cibles | Nombre |
|---|---|---:|
| Performant | 7 — Maintenance et pérennité des performances environnementales, 9 — Confort acoustique, 12 — Qualité sanitaire des espaces, 13 — Qualité sanitaire de l’air | 4 |
| Très performant | 4 — Gestion de l’énergie, 5 — Gestion de l’eau, 8 — Confort hygrothermique, 14 — Qualité sanitaire de l’eau | 4 |

L’exigence 1.1 du DT2 demande qu’au moins la moitié des quatorze cibles atteignent l’un de ces deux niveaux.

$$
\frac{4+4}{14}\approx57{,}1\,\%
$$

**Huit cibles sont au niveau performant ou très performant, pour un minimum de sept. L’exigence est satisfaite.**

## Partie 2 — Comment répondre à la performance de l’objectif HQE sur la gestion de l’énergie ?

### Q2.1

#### Solution

Pour chaque paroi de surface $S$ et de résistance thermique surfacique $R_t$, on applique les relations suivantes.

$$
U=\frac{1}{R_t}
$$

$$
D=US
$$

Pour la menuiserie 11 et la toiture A, les coefficients manquants valent respectivement $1/0{,}71$ et $1/6{,}25$. On conserve les coefficients au centième comme dans le DR1. Le tableau donne les produits avant l’arrondi d’affichage des déperditions.

| Paroi | $S$ (m²) | $R_t$ (m²·K·W⁻¹) | $U$ (W·m⁻²·K⁻¹) | $D$ (W·K⁻¹) |
|---|---:|---:|---:|---:|
| 1 — Façades RDC et R+1 | 1 620 | 7,69 | 0,13 | 210,60 |
| 2 — Façades cintrées | 420 | 4,34 | 0,23 | 96,60 |
| 10 — Menuiseries de la halle bassins | 609 | 0,66 | 1,52 | **925,68** |
| 11 — Menuiseries de la halle balnéo | 152 | 0,71 | **1,41** | 214,32 |
| 12 — Menuiseries de l’accueil | 178 | 0,59 | 1,69 | 300,82 |
| 14 — Menuiseries horizontales | 193 | 0,62 | 1,61 | 310,73 |
| A — Toiture halle bassins et balnéo | 3 105 | 6,25 | **0,16** | 496,80 |
| B — Autres toitures | 1 829 | 7,14 | 0,14 | **256,06** |
| C — Plancher sur RDC | 4 375 | 3,57 | 0,28 | 1 225,00 |
| D — Plancher sur extérieur | 412 | 7,14 | 0,14 | 57,68 |

La somme des déperditions donne le coefficient de déperdition de l’ensemble des parois.

$$
D_{\mathrm{totpar}}=\sum_i D_i
$$

$$
\boxed{D_{\mathrm{totpar}}\approx4\,094{,}3\ \mathrm{W\cdot K^{-1}}}
$$

### Q2.2

#### Solution

La déperdition d’une famille $D_{\mathrm{famille}}$ est la somme des déperditions de ses parois. Sa part rapportée à l’ensemble des parois est donnée par le rapport suivant.

$$
p_{\mathrm{famille}}=\frac{D_{\mathrm{famille}}}{D_{\mathrm{totpar}}}\times100
$$

| Famille | Déperdition (W·K⁻¹) | Part (%) |
|---|---:|---:|
| Façades | 307,20 | 7,50 |
| Menuiseries | 1 751,55 | 42,78 |
| Toitures | **752,86** | **18,39** |
| Planchers | **1 282,68** | **31,33** |

**Les menuiseries et les planchers sont les deux familles les plus déperditives**, avec environ 74 % des pertes par les parois à elles deux. Les menuiseries ont les coefficients $U$ les plus élevés. La grande surface du plancher sur RDC, 4 375 m², explique l’essentiel des pertes de la famille des planchers.

### Q2.3

#### Solution

La VMC représente 33 % des déperditions finales.

$$
D_{\mathrm{vmc}}=0{,}33D_{\mathrm{totfin}}
$$

Le bilan $D_{\mathrm{totfin}}=D_{\mathrm{totpar}}+D_{\mathrm{vmc}}$ donne alors la relation suivante.

$$
0{,}67D_{\mathrm{totfin}}=D_{\mathrm{totpar}}
$$

$$
D_{\mathrm{totfin}}=\frac{D_{\mathrm{totpar}}}{0{,}67}
$$

$$
\boxed{D_{\mathrm{totfin}}\approx6\,111\ \mathrm{W\cdot K^{-1}}}
$$

### Q2.4

#### Solution

Le DT5 donne une température extérieure moyenne de $4{,}1\,^\circ\mathrm C$ en janvier. La halle est maintenue à $28\,^\circ\mathrm C$.

$$
\Delta T=T_{\mathrm{int}}-T_{\mathrm{ext}}
$$

$$
\Delta T=23{,}9\ \mathrm K
$$

Avec la valeur de $D_{\mathrm{totfin}}$ fixée pour la suite de l’étude, la puissance perdue est donnée par le produit suivant.

$$
P_{\mathrm{tp}}=D_{\mathrm{totfin}}\,\Delta T
$$

$$
P_{\mathrm{tp}}=6\,110\times23{,}9\ \mathrm W
$$

$$
\boxed{P_{\mathrm{tp}}\approx146\ \mathrm{kW}}
$$

### Q2.5

#### Solution

Châteauroux se trouve en zone H2 sur le DT5. Pour chaque orientation, on prend l’irradiation $I_s$ de janvier et la surface vitrée $S$.

$$
A_{\mathrm{sth}}=I_sS
$$

| Orientation | $I_s$ (W·m⁻²) | $S$ (m²) | $A_{\mathrm{sth}}$ (W) |
|---|---:|---:|---:|
| Verticale sud | 84,5 | 292 | 24 674 |
| Verticale est | 37 | 208 | 7 696 |
| Verticale nord | 21,8 | 274 | 5 973,2 |
| Verticale ouest | 37,8 | 263 | **9 941,4** |
| Horizontale | 57,7 | 193 | **11 136,1** |

$$
A_{\mathrm{sthtot}}=\sum_i A_{\mathrm{sth},i}
$$

$$
\boxed{A_{\mathrm{sthtot}}=59\,420{,}7\ \mathrm W}
$$

### Q2.6

#### Solution

$$
p_{\mathrm{solaire}}=\frac{A_{\mathrm{sthtot}}}{P_{\mathrm{tp}}}
$$

$$
p_{\mathrm{solaire}}=\frac{59\,420{,}7}{146\,029}
$$

$$
\boxed{p_{\mathrm{solaire}}\approx40{,}7\,\%}
$$

Le DT2 demande que les apports solaires couvrent au moins un tiers de la puissance de chauffage nécessaire. **La proportion obtenue dépasse les 33,3 % exigés.**

## Partie 3 — Comment répondre à la performance de l’objectif HQE sur la gestion de l’eau ?

### Q3.1

#### Solution

Le volume à absorber dans les bassins de la zone 1 est la fraction du volume précipité donnée par le coefficient de ruissellement.

$$
V_a=C_rV_p
$$

$$
V_a=0{,}82\times369\ \mathrm{m^3}
$$

$$
\boxed{V_a=302{,}58\ \mathrm{m^3}}
$$

### Q3.2

#### Solution

Le débit de fuite de $4\ \mathrm{L\cdot s^{-1}}$ correspond à $14{,}4\ \mathrm{m^3\cdot h^{-1}}$. À ce débit, le temps nécessaire pour évacuer le volume de la crue est donné par le quotient suivant.

$$
t_v=\frac{V_a}{D_f}
$$

$$
t_v=\frac{302{,}58}{14{,}4}\ \mathrm h
$$

$$
\boxed{t_v\approx21{,}0\ \mathrm h}
$$

### Q3.3

#### Solution

On additionne les volumes utiles des trois bassins du DT7, assimilés à des parallélépipèdes rectangles.

$$
V_{\mathrm{b1}}=\sum_{i=1}^3 L_i\,l_i\,h_i
$$

$$
V_{\mathrm{b1}}=(76\times3\times0{,}75+100\times1\times0{,}72+76\times3\times0{,}69)\ \mathrm{m^3}
$$

$$
\boxed{V_{\mathrm{b1}}=400{,}32\ \mathrm{m^3}}
$$

La capacité utile de 400,32 m³ dépasse les 302,58 m³ à stocker. Le volume de la crue centennale s’évacue en environ 21 h, durée inférieure aux 24 h du DT2. **La zone 1 satisfait les deux critères pour la crue étudiée.**

## Partie 4 — Comment répondre à la performance de l’objectif HQE sur les conforts hygrothermique et acoustique du centre aquatique ?

### Q4.1

#### Solution

Le point du DT8 de température résultante sèche $26\,^\circ\mathrm C$ et d’humidité relative $70\,\%$ appartient à la **zone de confort commune aux baigneurs secs et mouillés**. À cette température, une humidité suffisante limite l’évaporation de l’eau sur la peau et donc le refroidissement ressenti à la sortie du bassin. Le réglage convient aussi aux personnes sèches.

### Q4.2

#### Solution

Les débits des branches s’additionnent sur chaque circuit du DR3. Le cadre du haut correspond à l’air repris dans les locaux, qui se dirige vers l’échangeur.

$$
Q_{\mathrm{reprise}}=(30\,000+36\,000+14\,000)\ \mathrm{m^3\cdot h^{-1}}
$$

$$
\boxed{Q_{\mathrm{reprise}}=80\,000\ \mathrm{m^3\cdot h^{-1}}}
$$

Le cadre du bas correspond à l’air insufflé, qui sort de l’échangeur vers les locaux.

$$
Q_{\mathrm{insufflation}}=(32\,000+48\,000)\ \mathrm{m^3\cdot h^{-1}}
$$

$$
\boxed{Q_{\mathrm{insufflation}}=80\,000\ \mathrm{m^3\cdot h^{-1}}}
$$

### Q4.3

#### Solution

Pour chacun des deux circuits, on multiplie le débit horaire en mètres cubes par 1 000 pour obtenir des litres, puis on divise par 3 600 pour obtenir le débit par seconde.

$$
Q=\frac{80\,000\times1\,000}{3\,600}\ \mathrm{L\cdot s^{-1}}
$$

$$
\boxed{Q\approx22\,222\ \mathrm{L\cdot s^{-1}}}
$$

**Le débit est conforme**, car il est compris entre 20 000 et 25 000 L·s⁻¹, comme le demande le DT2.

### Q4.4

#### Solution

Pour huit gaines identiques et une répartition uniforme, le débit d’une gaine est le huitième du débit total d’un circuit.

$$
Q_{\mathrm{gaine}}=\frac{Q}{8}
$$

$$
Q_{\mathrm{gaine}}=10\,000\ \mathrm{m^3\cdot h^{-1}}
$$

$$
Q_{\mathrm{gaine}}\approx2{,}78\ \mathrm{m^3\cdot s^{-1}}
$$

Avec un diamètre de $0{,}800\ \mathrm m$, la section est donnée par l’aire du disque.

$$
S=\frac{\pi d^2}{4}
$$

$$
S\approx0{,}503\ \mathrm{m^2}
$$

$$
V=\frac{Q_{\mathrm{gaine}}}{S}
$$

$$
\boxed{V\approx5{,}53\ \mathrm{m\cdot s^{-1}}}
$$

**La vitesse est conforme**, car elle est inférieure à la limite de 6 m·s⁻¹ du DT2.

## Partie 5 — Comment répondre à la performance de l’objectif HQE sur la qualité sanitaire de l’eau ?

### Q5.1

#### Solution

Pour un poste de consommation annuelle $V_{\mathrm{poste}}$ exprimée en mètres cubes et une fréquentation annuelle $N$, le ratio en litres par baigneur vaut

$$
r_{\mathrm{poste}}=\frac{1\,000V_{\mathrm{poste}}}{N}
$$

| Poste | Consommation annuelle (m³) | Ratio (L par baigneur) |
|---|---:|---:|
| Nettoyage, lavabos et sanitaires | 2 936 | 12 |
| Évaporation | 3 221 | 13,15 |
| Vidange | 3 190 | 13 |
| Renouvellement des bassins | 8 082 | **32,99** |
| Douches | 4 893 | **19,97** |
| Arrosage | 1 | Négligeable |
| Total | 22 323 | **91,11** |

Le total correspond à la **classe C** du DR4, qui couvre 80 à 100 L par baigneur. Cette valeur est inférieure à 100 L par baigneur. **L’exigence du DT2 est satisfaite.**

### Q5.2

#### Solution

L’ouverture de 7 h à 19 h représente 12 h. Le volume renouvelé pendant ce temps, au débit $Q_{\mathrm{eau}}$ indiqué, est calculé par le produit suivant.

$$
V_{\mathrm{eau}}=Q_{\mathrm{eau}}\,\Delta t
$$

$$
V_{\mathrm{eau}}=6\,312\ \mathrm{m^3}
$$

La concentration correspond à la masse de chlore gazeux en milligrammes rapportée au volume d’eau en litres.

$$
Q_c=\frac{m_{\mathrm{chlore}}}{V_{\mathrm{eau}}}
$$

$$
Q_c=\frac{1{,}5\times10^{6}}{6{,}312\times10^{6}}\ \mathrm{mg\cdot L^{-1}}
$$

$$
\boxed{Q_c\approx0{,}238\ \mathrm{mg\cdot L^{-1}}}
$$

**La concentration est conforme**, car elle est supérieure à $0{,}2\ \mathrm{mg\cdot L^{-1}}$, comme l’exige le DT2.

## Partie spécifique (8 points) — Innovation technologique et éco-conception

L’étude porte sur le choix du siège de mise à l’eau, le dimensionnement de son ancrage et le matériau de son piston.

## Partie A — Comment valider le système de mise à l’eau ?

### QA.1

#### Solution

**Le siège ascenseur hydraulique répond aux exigences du DTS1.** L’usager manœuvre seul la vanne et le réseau d’eau fournit l’énergie de levage. Le siège est déplaçable d’un socle scellé à un autre et convient à un bassin enterré. Il soulève jusqu’à 120 kg, pivote de 180° puis descend verticalement dans l’eau. Son prix est de 5 399 € TTC.

L’élévateur à vérin motorisé est livré avec un chargeur. Le fauteuil mobile électrique coûte 9 935 € TTC. L’élévateur motorisé, le siège à treuil et le fauteuil mécanique demandent une assistance. La plateforme hydraulique permet la manœuvre autonome pour un coût de 15 149 € TTC.

### QA.2

#### Solution

| Exigence | Liaison entre la tige et le corps du vérin | Mouvement autorisé |
|---|---|---|
| 1.5.1 — Déplacement hors de l’eau | **Hélicoïdale d’axe vertical $(O,\vec z)$** | Rotation autour de l’axe et translation suivant l’axe, couplées |
| 1.5.2 — Déplacement dans l’eau | **Glissière de direction verticale $\vec z$** | Translation suivant cette direction |

Symboles plans à porter sur le DRS1, avec la direction de l’axe dessinée horizontalement pour les deux symboles.

```text
  1.5.1 Hélicoïdale                     1.5.2 Glissière
             Corps                                 Corps
               │                                     │
          ┌────┴────┐                           ┌────┴────┐
     ─────┤/\/\/\/\/├─────┐  z →           ─────┤         ├─────┐  z →
          └─────────┘     │                     └─────────┘     │
                        Tige                                  Tige
```

### QA.3

#### Solution

Le rail solidaire de la tige suit la rainure du flasque fixe. Lorsque la portion hélicoïdale franchit le flasque, la translation entraîne la rotation de 180° qui amène le siège de la plage au-dessus de l’eau. Lorsque la portion rectiligne s’engage, la rainure bloque la rotation et le siège descend suivant la verticale. **Le siège passe du bord du bassin à l’immersion totale, conformément à l’exigence 1.5.**

### QA.4

#### Solution

Seuls les 35 kg de l’ensemble mobile s’ajoutent à la masse maximale de la personne.

$$
m_{\mathrm{tm}}=m_{\mathrm{mobile}}+m_{\mathrm{personne,max}}
$$

$$
\boxed{m_{\mathrm{tm}}=155\ \mathrm{kg}}
$$

$$
P_{\mathrm{tm}}=m_{\mathrm{tm}}g
$$

$$
\boxed{P_{\mathrm{tm}}=1\,550\ \mathrm N}
$$

### QA.5

#### Solution

À l’équilibre, l’eau exerce sur le piston de section $S$ une action verticale qui compense le poids.

$$
pS=P_{\mathrm{tm}}
$$

$$
S=\frac{\pi d^2}{4}
$$

$$
p=\frac{4P_{\mathrm{tm}}}{\pi d^2}
$$

Avec $P_{\mathrm{tm}}$ exprimé en décanewtons et $d$ en centimètres, le résultat en $\mathrm{daN\cdot cm^{-2}}$ se lit directement en bars.

$$
p=\frac{4\times155}{\pi\times10^2}\ \mathrm{bar}
$$

$$
\boxed{p\approx1{,}97\ \mathrm{bar}}
$$

La pression du réseau, comprise entre 2 et 3 bars, dépasse la pression d’équilibre. **Le système est apte à lever une personne de 120 kg dans le modèle de l’énoncé.**

## Partie B — Comment valider l’ancrage La Maison de la Piscine (LMP) ?

### QB.1

#### Solution

Le poids $\vec P$ agit suivant la verticale passant par $G$. La droite d’action donnée en $B$ coupe cette verticale en $I$. Les trois forces équilibrant le système, la droite d’action en $A$ passe également par $I$.

Dans le polygone des forces du DRS2, on trace d’abord le poids, vertical vers le bas. À l’échelle de 20 mm pour 500 N, sa longueur est calculée par le rapport suivant.

$$
\ell_P=\frac{1\,550}{500}\times20\ \mathrm{mm}
$$

$$
\ell_P=62\ \mathrm{mm}
$$

Par l’extrémité de $\vec P$, on mène la parallèle à $(AI)$. La parallèle à $(BI)$ menée par l’origine de $\vec P$ coupe cette droite et ferme le triangle. Les longueurs lues pour les actions en $A$ et $B$ sont d’environ 45 mm et 106 mm.

$$
\left\|\vec A_{0\to S}\right\|\approx\frac{45}{20}\times500\ \mathrm N
$$

$$
\left\|\vec B_{0\to S}\right\|\approx\frac{106}{20}\times500\ \mathrm N
$$

| Action | Point d’application | Direction | Sens | Intensité |
|---|---|---|---|---:|
| $\vec P$ | $G$ | Verticale $(GI)$ | Vers le bas | 1 550 N |
| $\vec B_{0\to S}$ | $B$ | Droite $(BI)$ | Vers le haut et la droite | Environ 2 650 N |
| $\vec A_{0\to S}$ | $A$ | Droite $(AI)$ | Vers le bas et la gauche | Environ 1 130 N |

Dans la configuration étudiée, la roulette en $C$ est hors contact et son action est nulle.

### QB.2

#### Solution

On projette orthogonalement sur un axe vertical les deux extrémités du vecteur $\vec A_{0\to S}$ du polygone des forces. L’écart entre les projections est d’environ 43 mm. Le vecteur descend, donc la composante est négative dans le repère d’axe $z$ orienté vers le haut.

$$
A_z\approx-\frac{43}{20}\times500\ \mathrm N
$$

$$
\boxed{A_z\approx-1{,}08\ \mathrm{kN}}
$$

Par action réciproque, le système $S$ exerce sur la tige d’ancrage une force dont la composante verticale est dirigée vers le haut. La traction vaut donc environ **1,08 kN**. Le détail de la fixation sur cheville chimique du DTS4 indique une **tige M10**.

### QB.3

#### Solution

Dans le DTS3, à la ligne M10 et à la colonne traction en service, on lit $N_{\mathrm{rec}}=9{,}6\ \mathrm{kN}$. Le coefficient de sécurité en traction se calcule en rapportant cette résistance à la traction appliquée.

$$
C_s=\frac{N_{\mathrm{rec}}}{|A_z|}
$$

$$
C_s\approx\frac{9{,}6}{1{,}08}
$$

$$
\boxed{C_s\approx8{,}9}
$$

**L’ancrage est validé pour la traction en service étudiée.**

## Partie C — Comment valider le choix du matériau du châssis du siège de mise à l’eau ?

### QC.1

#### Solution

**On choisit un acier inoxydable 316L poli miroir.** Le molybdène du 316 améliore la résistance à la corrosion dans le milieu humide et chloré de la piscine. La faible teneur en carbone de la version L favorise la tenue à la corrosion au voisinage des soudures du tube. La finition polie miroir est adaptée aux abords de piscine et facilite le nettoyage.

### QC.2

#### Solution

La légende de la simulation du DTS5 donne une limite d’élasticité de $1{,}700\times10^8\ \mathrm{Pa}$ et une contrainte maximale de von Mises de $1{,}515\times10^8\ \mathrm{Pa}$. Avec $1\ \mathrm{MPa}=10^6\ \mathrm{Pa}$, on obtient les valeurs suivantes.

$$
\boxed{R_e=170\ \mathrm{MPa}}
$$

$$
\boxed{\sigma_{\max}=151{,}5\ \mathrm{MPa}}
$$

**Le piston reste dans le domaine élastique sous la sollicitation simulée**, puisque la contrainte maximale est inférieure à la limite d’élasticité.

## Bilan

Pour janvier, les apports solaires couvrent environ 40,7 % des pertes de la halle. La zone 1 stocke et évacue le volume ruisselé lors de la crue centennale dans le délai demandé. Les critères étudiés de la ventilation et du traitement de l’eau sont satisfaits. Pour le siège de mise à l’eau, la pression du réseau permet le levage dans le modèle retenu, l’ancrage M10 résiste à la traction étudiée et le piston en inox 316L reste dans le domaine élastique.

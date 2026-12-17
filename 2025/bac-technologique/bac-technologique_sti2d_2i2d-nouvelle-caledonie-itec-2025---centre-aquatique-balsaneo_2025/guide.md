# Bac technologique STI2D — 2I2D Nouvelle-Calédonie ITEC 2025 - Centre Aquatique Balsan’éo · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/ff7120438d61519776b6d2d59f50c3f69f4cbcac#diff-94086c337007d7f3b64bbbec11c0159c1e523a82616dc710b3816a260028660d) |

## Présentation du sujet

L’épreuve de 2I2D dure quatre heures et comprend 27 questions. Les deux parties sont indépendantes et se traitent sur des copies séparées. Le sujet indique 2 h 30 pour le tronc commun (12 points) et 1 h 30 pour la partie ITEC (8 points). Les documents réponses sont à rendre avec la copie. La calculatrice en mode examen ou de type collège est autorisée.

- **Partie commune, Q1.1 à Q5.2.** L’étude du centre aquatique Balsan’éo, à Châteauroux, met en jeu des bilans thermiques et des calculs de débit. Le diagramme des exigences DT2 fixe les seuils qui permettent de conclure sur l’énergie, le stockage des eaux pluviales, la ventilation et la qualité sanitaire.
- **Partie spécifique, QA.1 à QC.2.** On étudie un siège destiné aux personnes à mobilité réduite. La lecture d’un cahier des charges précède la modélisation des liaisons. Viennent ensuite le calcul de pression, la statique graphique de l’ancrage et la lecture d’un résultat de simulation.

Les calculs directs de Q3.1, Q3.2, Q5.1 et QA.4 sont abordables dès que les unités sont posées. Garder du temps pour renseigner le DR3 et pour construire le triangle des forces du DRS2. Pour travailler une question, commencer par chercher avec ses documents techniques, puis n’ouvrir l’indication qu’en cas de blocage.

## Partie commune (12 points)

La démarche Haute Qualité Environnementale (HQE) fournit des objectifs et des indicateurs à l’échelle du bâtiment. Pour chaque étude, associer le résultat à l’exigence correspondante du DT2. Les valeurs lues sur les figures du PDF apparaissent dans les tableaux et les calculs ci-dessous.

## Partie 1 — Pourquoi le centre aquatique est labellisé bâtiment Haute Qualité Environnementale (HQE) ?

Une cible HQE désigne un objectif à rechercher dans la conception ou l’exploitation d’un bâtiment. Le DT1 indique le niveau atteint pour chaque cible et le DT2 fixe la proportion minimale attendue.

### Q1.1

> [!INDICATION]
> Pour chaque pilier, chercher dans la mise en situation une conséquence pour le milieu, les usagers ou les dépenses sur la durée de vie du bâtiment.

#### Solution

- **Pilier environnemental.** La démarche vise à maîtriser les impacts sur tout le cycle de vie du bâtiment. À Balsan’éo, la rétention des eaux pluviales et la préservation de la biodiversité participent à cet objectif.
- **Pilier social.** Le bâtiment doit offrir aux usagers un cadre sain et confortable. La maîtrise de l’humidité, du bruit et de la qualité sanitaire de l’eau répond à ce besoin.
- **Pilier économique.** La diminution des besoins en eau et en énergie réduit les coûts d’exploitation. L’isolation et les apports solaires contribuent à limiter les dépenses de chauffage.

Le dispositif décrit par le DT1 associe un système de management environnemental, des cibles et des indicateurs. Il permet au maître d’ouvrage de fixer les objectifs et de suivre leurs effets au fil de l’opération.

### Q1.2

> [!INDICATION]
> Dans le diagramme du DT1, repérer la dernière colonne atteinte par chaque barre.

> [!INDICATION]
> Additionner les effectifs des deux niveaux retenus et les comparer à la fraction des quatorze cibles fixée par l’exigence 1.1.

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

> [!METHODE]
> Une barre qui traverse plusieurs colonnes donne le niveau atteint à son extrémité. Chaque cible entre une seule fois dans le décompte demandé.

## Partie 2 — Comment répondre à la performance de l’objectif HQE sur la gestion de l’énergie ?

Une résistance thermique surfacique $R_t$ élevée freine le transfert thermique. Le coefficient $U$ décrit le transfert par mètre carré et par kelvin d’écart de température. En multipliant par la surface, on obtient le coefficient $D$ de la paroi entière, puis le passage des $\mathrm{W\cdot K^{-1}}$ aux watts se fait avec l’écart de température.

### Q2.1

> [!INDICATION]
> Pour chaque case vide, repérer laquelle des deux relations relie directement les colonnes connues à la grandeur cherchée. Vérifier l’unité avant de calculer.

> [!INDICATION]
> Se caler sur la précision des coefficients $U$ fournis pour calculer la déperdition de chaque ligne.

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

Pour contrôler les unités, multiplier des $\mathrm{W\cdot m^{-2}\cdot K^{-1}}$ par des $\mathrm{m^2}$ conduit à des $\mathrm{W\cdot K^{-1}}$. Les 925,68 obtenus pour la ligne 10 représentent donc la perte de puissance en watts à travers toute cette menuiserie lorsque l’écart de température vaut un kelvin.

### Q2.2

> [!INDICATION]
> Repérer les lignes du tableau 1 appartenant à chaque famille du tableau 2. Comparer leur somme à la déperdition des parois, puis expliquer le classement obtenu en examinant les facteurs de chaque produit.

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

Dans le détail du regroupement, la toiture additionne A et B. Les planchers additionnent C et D.

$$
D_{\mathrm{toitures}}=(496{,}80+256{,}06)\ \mathrm{W\cdot K^{-1}}
$$

$$
D_{\mathrm{planchers}}=(1\,225+57{,}68)\ \mathrm{W\cdot K^{-1}}
$$

### Q2.3

> [!INDICATION]
> Identifier à quelle grandeur le pourcentage annoncé se rapporte.

> [!INDICATION]
> Exprimer $D_{\mathrm{vmc}}$ en fonction de $D_{\mathrm{totfin}}$ et regrouper les termes qui contiennent la grandeur cherchée.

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

> [!METHODE]
> Pour vérifier le calcul, soustraire la déperdition des parois au total reconstitué. Rapporter la différence à ce total doit redonner le taux de déperdition attribué à la ventilation.

### Q2.4

> [!INDICATION]
> Dans le DT5, repérer la ligne de température demandée. Calculer l’écart avec la consigne intérieure avant d’appliquer le coefficient global fixé pour la suite.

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

Une variation de 1 °C a la même valeur numérique qu’une variation de 1 K. Le produit du coefficient de déperdition, en watts par kelvin, et de cette différence de température donne une puissance en watts.

### Q2.5

> [!INDICATION]
> Repérer la zone climatique de l’Indre sur la carte du DT5. Choisir la colonne de janvier dans le groupe correspondant à cette zone.

> [!INDICATION]
> Pour une orientation donnée, croiser le tableau d’irradiation avec la colonne des surfaces qui laisse entrer le rayonnement.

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

Par exemple, la valeur à inscrire pour la verticale ouest vient du produit suivant.

$$
A_{\mathrm{sth,ouest}}=37{,}8\times263\ \mathrm W
$$

> [!METHODE]
> Les puissances par mètre carré du DT5 sont indexées par mois et orientation. Repérer les intitulés des lignes avant de les associer au tableau des surfaces, dont les orientations sont rangées dans un ordre différent.

### Q2.6

> [!INDICATION]
> Mettre les deux puissances dans la même unité. Choisir comme référence la puissance dont l’apport solaire doit couvrir une fraction.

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

Avec la puissance perdue de janvier, le tiers demandé correspond à environ 48,7 kW. Les apports par les vitrages dépassent ce seuil d’environ 10,7 kW dans le modèle étudié.

## Partie 3 — Comment répondre à la performance de l’objectif HQE sur la gestion de l’eau ?

Le coefficient de ruissellement est une fraction du volume précipité. Avec un débit supposé constant, multiplier le débit par la durée donne un volume. Ces deux relations permettent de vérifier séparément la capacité de stockage et le délai de vidange.

### Q3.1

> [!INDICATION]
> Isoler le volume à stocker dans la relation donnée et exprimer le coefficient de ruissellement sous forme décimale.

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

Dans le modèle du sujet, le coefficient de 0,82 signifie que 82 m³ sur 100 m³ de précipitations deviennent du ruissellement à collecter. Le produit conserve donc l’unité du volume précipité.

### Q3.2

> [!INDICATION]
> Exprimer le débit dans une unité qui associe les mètres cubes et les heures, puis retrouver la durée à partir du volume calculé à la question précédente.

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

La conversion du débit multiplie par le nombre de secondes dans une heure et divise par le nombre de litres dans un mètre cube.

$$
D_f=\frac{4\times3\,600}{1\,000}\ \mathrm{m^3\cdot h^{-1}}
$$

### Q3.3

> [!INDICATION]
> Sur le DT7, repérer quelle dimension verticale sert au calcul du volume de chaque bassin.

> [!INDICATION]
> Dans le DT2, relever le critère de stockage et le critère de délai. Utiliser le volume et le temps associés au même épisode pluvieux.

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

Les volumes utiles, pris dans l’ordre du DT7 du haut vers le bas, sont 171 m³, 72 m³ et 157,32 m³. Le volume ruisselé laisse une réserve de capacité de 97,74 m³.

> [!PIEGE]
> La profondeur d’enfouissement situe l’ouvrage sous le terrain. Les trois hauteurs utiles portées sur le plan déterminent le volume d’eau stockable.

## Partie 4 — Comment répondre à la performance de l’objectif HQE sur les conforts hygrothermique et acoustique du centre aquatique ?

Dans un réseau, les débits des branches se somment à un nœud. Pour relier cette somme à une vitesse dans une gaine, il faut connaître la section de passage et le débit qui traverse cette seule section.

### Q4.1

> [!INDICATION]
> Sur l’abaque du DT8, faire se couper la verticale de la température et l’horizontale de l’humidité. Identifier le public désigné dans la zone contenant le point.

#### Solution

Le point du DT8 de température résultante sèche $26\,^\circ\mathrm C$ et d’humidité relative $70\,\%$ appartient à la **zone de confort commune aux baigneurs secs et mouillés**. À cette température, une humidité suffisante limite l’évaporation de l’eau sur la peau et donc le refroidissement ressenti à la sortie du bassin. Le réglage convient aussi aux personnes sèches.

Le DT8 précise que les maîtres-nageurs préfèrent en général une ambiance plus sèche. Le réglage dans la zone commune tient compte de cette préférence dans une halle où circulent aussi des baigneurs qui viennent de sortir de l’eau.

### Q4.2

> [!INDICATION]
> Suivre les flèches du DR3 à partir de chacun des deux emplacements vides. En allant vers les locaux, distinguer les branches d’insufflation des branches de reprise.

> [!INDICATION]
> Pour chaque emplacement, additionner seulement les débits des branches qui lui sont reliées.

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

> [!METHODE]
> Le tracé croisé dans l’échangeur représente deux circuits distincts. Pour un bilan de débit, suivre la continuité de chaque conduite et déterminer le sens du débit avec les flèches.

### Q4.3

> [!INDICATION]
> Lire dans le DT2 l’unité de la plage autorisée et convertir dans cette unité le débit circulant sur l’un des circuits.

#### Solution

Pour chacun des deux circuits, on multiplie le débit horaire en mètres cubes par 1 000 pour obtenir des litres, puis on divise par 3 600 pour obtenir le débit par seconde.

$$
Q=\frac{80\,000\times1\,000}{3\,600}\ \mathrm{L\cdot s^{-1}}
$$

$$
\boxed{Q\approx22\,222\ \mathrm{L\cdot s^{-1}}}
$$

**Le débit est conforme**, car il est compris entre 20 000 et 25 000 L·s⁻¹, comme le demande le DT2.

Le mot « taux » du DT2 désigne ici un débit volumique, exprimé en litres par seconde. À l’échelle de l’installation, les volumes évacués et apportés sur la même durée s’équilibrent.

### Q4.4

> [!INDICATION]
> Répartir le débit total de chaque circuit entre les gaines. Convertir le débit par gaine dans l’unité utilisée par la relation de l’énoncé.

> [!INDICATION]
> Exprimer la section circulaire à partir du diamètre en mètres, puis isoler la vitesse.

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

Le rayon vaut 0,400 m. Pour un débit donné, une augmentation du diamètre accroît la section au carré et fait diminuer la vitesse moyenne de l’air. C’est cette vitesse moyenne que vise le critère acoustique.

## Partie 5 — Comment répondre à la performance de l’objectif HQE sur la qualité sanitaire de l’eau ?

Un indicateur par baigneur rapporte une consommation à la fréquentation mesurée sur la même période. Une concentration massique rapporte une masse de produit au volume d’eau traité.

### Q5.1

> [!INDICATION]
> Mettre les volumes annuels du DT9 en litres et rapporter chaque volume à la fréquentation annuelle.

> [!INDICATION]
> Faire la somme des consommations rapportées à un baigneur et lire la tranche correspondante sur le DR4.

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

> [!METHODE]
> Pour calculer le total, partir de la somme des volumes annuels et diviser une seule fois par la fréquentation. Les arrondis des ratios de chaque poste servent à compléter le tableau.

### Q5.2

> [!INDICATION]
> Calculer le volume qui circule pendant la plage d’ouverture à partir du débit horaire.

> [!INDICATION]
> Pour appliquer le seuil du DT2, exprimer la masse consommée en milligrammes et le volume traité en litres.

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

Le débit massique moyen de chlore pendant l’ouverture est de 125 g·h⁻¹. Rapporter ce débit massique à 526 m³·h⁻¹ donne le même dosage en grammes par mètre cube. Cette unité a la même valeur numérique que le milligramme par litre.

## Partie spécifique (8 points) — Innovation technologique et éco-conception

L’étude sépare les phases du mouvement et la situation de levage à charge maximale. Le DTS1 fixe les fonctions à satisfaire. Le DRS2 sert à déterminer les actions d’ancrage dans une position précise et le DTS5 évalue les contraintes dans le piston.

## Partie A — Comment valider le système de mise à l’eau ?

Une liaison mécanique est caractérisée par les mouvements relatifs qu’elle autorise. Le levage s’étudie ensuite avec une autre relation de cours, l’action d’une pression sur la surface d’un piston.

### QA.1

> [!INDICATION]
> Appliquer les exigences d’autonomie, d’énergie et de déplacement aux caractéristiques des six modèles. Comparer le prix des modèles encore envisageables.

#### Solution

**Le siège ascenseur hydraulique répond aux exigences du DTS1.** L’usager manœuvre seul la vanne et le réseau d’eau fournit l’énergie de levage. Le siège est déplaçable d’un socle scellé à un autre et convient à un bassin enterré. Il soulève jusqu’à 120 kg, pivote de 180° puis descend verticalement dans l’eau. Son prix est de 5 399 € TTC.

L’élévateur à vérin motorisé est livré avec un chargeur. Le fauteuil mobile électrique coûte 9 935 € TTC. L’élévateur motorisé, le siège à treuil et le fauteuil mécanique demandent une assistance. La plateforme hydraulique permet la manœuvre autonome pour un coût de 15 149 € TTC.

Le fauteuil mécanique à 5 159 € TTC est le moins cher des six, et sa manœuvre requiert une assistance. Le prix du siège hydraulique s’apprécie donc parmi les solutions qui laissent une manœuvre autonome à l’usager. Un socle scellé sert de point de pose à chaque bassin qui doit recevoir le siège.

### QA.2

> [!INDICATION]
> Prendre l’axe du vérin comme référence et recenser, pour chaque phase, les mouvements possibles de la tige par rapport au flasque.

> [!INDICATION]
> Se demander si l’usager peut modifier l’angle du siège à hauteur fixée. La nature de la liaison dépend du lien entre ces deux mouvements.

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

> [!METHODE]
> Une liaison hélicoïdale possède une seule mobilité indépendante. Une translation donnée impose une rotation. Dans la glissière, une seule mobilité indépendante subsiste aussi, sous la forme d’une translation pure.

### QA.3

> [!INDICATION]
> Observer ce qui arrive à la tige quand les deux formes successives du rail traversent la rainure fixe. Relier la succession de mouvements au trajet de la plage vers le bassin.

#### Solution

Le rail solidaire de la tige suit la rainure du flasque fixe. Lorsque la portion hélicoïdale franchit le flasque, la translation entraîne la rotation de 180° qui amène le siège de la plage au-dessus de l’eau. Lorsque la portion rectiligne s’engage, la rainure bloque la rotation et le siège descend suivant la verticale. **Le siège passe du bord du bassin à l’immersion totale, conformément à l’exigence 1.5.**

La pesanteur fournit l’action motrice à la descente. À la remontée, l’eau sous pression pousse le piston et le guidage impose le trajet inverse.

### QA.4

> [!INDICATION]
> Dans l’inventaire des masses, déterminer quelles pièces montent avec la personne. Appliquer ensuite la relation entre la masse totale et le poids.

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

La donnée de 55 kg en tête du dossier correspond à la masse totale de l’appareil, pièces fixes comprises. Les 35 kg de la question caractérisent les pièces effectivement déplacées par le piston. Le produit d’une masse en kilogrammes par une accélération en mètres par seconde carrée donne un poids en newtons.

### QA.5

> [!INDICATION]
> Écrire l’équilibre vertical du système. L’action de l’eau est déterminée par la section sur laquelle la pression s’exerce.

> [!INDICATION]
> Pour obtenir directement des bars avec la conversion fournie, choisir une unité de force et une unité d’aire compatibles.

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

La section utile du piston est d’environ $78{,}5\ \mathrm{cm^2}$. À la pression minimale du réseau, le produit pression-surface donne une force d’environ 157 daN, à comparer aux 155 daN à équilibrer. Le résultat à la borne basse suffit à conclure sur tout l’intervalle dans le modèle idéal du sujet.

## Partie B — Comment valider l’ancrage La Maison de la Piscine (LMP) ?

Un solide en équilibre sous trois forces coplanaires de directions non parallèles présente des droites d’action concourantes. Le concours des droites fixe les directions et la fermeture du triangle des forces donne les intensités.

### QB.1

> [!INDICATION]
> Repérer la droite d’action du poids et celle de l’effort en B sur le dessin. Le théorème des trois forces permet alors de tracer la droite d’action manquante.

> [!INDICATION]
> Tracer le poids à l’échelle et fermer le triangle avec deux côtés parallèles aux droites d’action obtenues sur le dessin.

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

Le triangle ferme parce que les trois vecteurs s’additionnent à zéro. Les deux efforts d’appui ont ainsi des composantes horizontales de sens opposés.

$$
\vec P+\vec B_{0\to S}+\vec A_{0\to S}=\vec 0
$$

### QB.2

> [!INDICATION]
> Dans le triangle des forces, projeter les extrémités de la flèche associée à l’action en A sur une droite parallèle à l’axe vertical du repère.

> [!INDICATION]
> Convertir la longueur projetée avec l’échelle. Chercher le repère de filetage dans le détail de fixation du plan d’ensemble.

#### Solution

On projette orthogonalement sur un axe vertical les deux extrémités du vecteur $\vec A_{0\to S}$ du polygone des forces. L’écart entre les projections est d’environ 43 mm. Le vecteur descend, donc la composante est négative dans le repère d’axe $z$ orienté vers le haut.

$$
A_z\approx-\frac{43}{20}\times500\ \mathrm N
$$

$$
\boxed{A_z\approx-1{,}08\ \mathrm{kN}}
$$

Par action réciproque, le système $S$ exerce sur la tige d’ancrage une force dont la composante verticale est dirigée vers le haut. La traction vaut donc environ **1,08 kN**. Le détail de la fixation sur cheville chimique du DTS4 indique une **tige M10**.

Sur une impression redimensionnée, la flèche du poids permet de rétablir l’échelle. On peut rapporter la longueur mesurée pour la projection à celle de la flèche du poids sur la même feuille. En multipliant ce rapport par 1 550 N, on retrouve la valeur absolue de la composante verticale.

### QB.3

> [!INDICATION]
> Choisir la case du catalogue correspondant à la taille relevée et au chargement en service. Comparer cette résistance à la composante qui tire sur l’ancrage.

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

> [!PIEGE]
> Le catalogue distingue la traction et le cisaillement, et chacune de ces sollicitations a une résistance ultime et une résistance en service. La question demande le rapport entre la résistance en traction en service et l’effort axial calculé.

## Partie C — Comment valider le choix du matériau du châssis du siège de mise à l’eau ?

Deux critères interviennent dans le choix d’un matériau. La corrosion dépend du milieu et de l’état de surface. La tenue mécanique se vérifie en comparant la contrainte calculée sous charge à une limite propre au matériau.

### QC.1

> [!INDICATION]
> Associer chacune des trois désignations du DTS5 à une contrainte du piston. Considérer le milieu, le procédé d’assemblage du tube et la finition de surface.

#### Solution

**On choisit un acier inoxydable 316L poli miroir.** Le molybdène du 316 améliore la résistance à la corrosion dans le milieu humide et chloré de la piscine. La faible teneur en carbone de la version L favorise la tenue à la corrosion au voisinage des soudures du tube. La finition polie miroir est adaptée aux abords de piscine et facilite le nettoyage.

Le bassin se trouve dans un local couvert. Pour ce piston, l’exposition répétée à l’eau chlorée est le critère déterminant pour choisir la nuance d’inox. La soudure et l’état de surface sont ensuite à examiner au titre de la fabrication et de l’entretien.

### QC.2

> [!INDICATION]
> Repérer, près de l’échelle de couleurs, la valeur de limite du matériau et celle qui borne les contraintes simulées. Exprimer les deux dans la même unité.

#### Solution

La légende de la simulation du DTS5 donne une limite d’élasticité de $1{,}700\times10^8\ \mathrm{Pa}$ et une contrainte maximale de von Mises de $1{,}515\times10^8\ \mathrm{Pa}$. Avec $1\ \mathrm{MPa}=10^6\ \mathrm{Pa}$, on obtient les valeurs suivantes.

$$
\boxed{R_e=170\ \mathrm{MPa}}
$$

$$
\boxed{\sigma_{\max}=151{,}5\ \mathrm{MPa}}
$$

**Le piston reste dans le domaine élastique sous la sollicitation simulée**, puisque la contrainte maximale est inférieure à la limite d’élasticité.

L’extrémité supérieure de l’échelle donne la plus grande contrainte équivalente du calcul, dans la zone indiquée par la flèche sur le piston. La limite d’élasticité est indiquée à part dans la légende. Une fois les valeurs converties, l’écart entre elles vaut 18,5 MPa pour le chargement simulé.

## Bilan

- **Architecture et énergie.** Passer de la résistance surfacique au coefficient de paroi, puis à la puissance à travers l’ensemble des parois et la ventilation. Identifier l’orientation, le mois et la zone de la donnée solaire avant de calculer une part de la puissance perdue.
- **Eau et air.** Fixer le volume et la période qui servent de référence. Convertir les débits avant de diviser un volume par un débit ou un débit par une section. Dans un réseau à deux circuits, suivre les flèches et faire un bilan sur chacun.
- **Mécanique.** Relier la forme d’un organe de guidage aux mobilités, dresser le bilan des forces, puis passer de la construction du polygone à la composante demandée. Ici, l’ancrage se vérifie en traction de service suivant son axe.
- **Éco-conception.** Associer le choix de la nuance et de la finition au milieu et aux procédés de fabrication. Comparer la contrainte simulée à la limite d’élasticité pour la configuration et le chargement indiqués.

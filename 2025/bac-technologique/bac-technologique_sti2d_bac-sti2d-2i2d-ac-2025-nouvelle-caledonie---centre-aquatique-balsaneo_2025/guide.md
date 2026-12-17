# Bac technologique STI2D — bac STI2D 2I2D AC 2025 Nouvelle-Calédonie - Centre Aquatique Balsan’éo 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/997dd4a774555fbe22f03b3bd337e0a456bd702b#diff-e6a4bb51ce74b2930379e1e6e1174f50e3f9bb9c0bb92182fb63f3d8060507b9) |

## Présentation du sujet

Le centre aquatique Balsan’éo, inauguré à Châteauroux, sert de support à l’épreuve de 2I2D. L’étude demande de lire un dossier technique, de transformer ses données en grandeurs calculables et de comparer chaque résultat au critère de conformité qui lui correspond.

- **Partie commune, 12 points et 2 h 30 indicatives.** Les cinq études portent sur le profil HQE, les pertes de chaleur et les apports solaires, le stockage des eaux pluviales, le traitement de l’air et la qualité de l’eau. Elles mobilisent les pourcentages, les bilans simples et les conversions de débits.
- **Partie spécifique Architecture et construction, 8 points et 1 h 30 indicative.** La partie A traite de l’absorption du son et de l’isolement acoustique. La partie B suit les charges depuis le bassin extérieur jusqu’au terrain sous sa semelle.

Le dossier technique (DT ou DTS) donne les caractéristiques et les seuils. Les documents réponses (DR ou DRS) cadrent les calculs et comportent des cases déjà renseignées. Pour les questions de lecture graphique, remontez au repère du document et à l’unité de la grandeur. Les deux parties de l’épreuve sont indépendantes et se rédigent sur des copies séparées. En cas de blocage, avancez jusqu’à la valeur prévue par le sujet pour reprendre le calcul, notamment en Q2.4 et en QB.6.

## Partie commune — 12 points

## Partie 1 — Pourquoi le centre aquatique est labellisé bâtiment Haute Qualité Environnementale (HQE) ?

Le développement durable articule trois piliers. Dans un projet de bâtiment, un même choix peut agir sur plusieurs d’entre eux. Par exemple, économiser de l’eau réduit à la fois les prélèvements et les coûts d’exploitation. Le profil HQE évalue des cibles distinctes pour donner autant de critères observables.

### Q1.1

> [!INDICATION]
> Reliez les actions du projet à leurs effets sur les personnes, les ressources et les coûts.

> [!INDICATION]
> Pour chaque pilier, choisissez au moins un effet concret à l’échelle du centre aquatique ou de son site.

#### Solution

- **Pilier environnemental**. La démarche réduit la consommation d’énergie et d’eau, maîtrise les rejets d’eaux pluviales et prend en compte l’insertion du bâtiment dans le site et la biodiversité.
- **Pilier économique**. Les économies d’énergie et d’eau réduisent les coûts d’exploitation. La maintenance aide à conserver les performances du bâtiment au cours de sa vie.
- **Pilier social**. La maîtrise de la température, de l’humidité et du bruit améliore le confort des usagers. Le traitement de l’air et de l’eau contribue à leur santé.

### Q1.2

> [!INDICATION]
> Lisez la fin de chaque barre du DT1 pour attribuer un niveau à la cible correspondante.

> [!INDICATION]
> Comptez les cibles satisfaisant le critère du DT2 et rapportez ce nombre à l’ensemble des cibles.

#### Solution

Le graphique du DT1 indique le niveau le plus élevé atteint pour chaque cible.

- **Performant, 4 cibles**. 7 (maintenance et pérennité des performances environnementales), 9 (confort acoustique), 12 (qualité sanitaire des espaces) et 13 (qualité sanitaire de l’air).
- **Très performant, 4 cibles**. 4 (gestion de l’énergie), 5 (gestion de l’eau), 8 (confort hygrothermique) et 14 (qualité sanitaire de l’eau).

La proportion des cibles qui atteignent au moins le niveau performant vaut $\frac{8}{14}$, soit **57,1 %**. Le DT2, exigence 1.1, demande au moins 50 %, soit au moins 7 cibles. **L’exigence est satisfaite avec 8 cibles sur 14.**

> [!PIEGE]
> Les barres qui atteignent le niveau « Très performant » passent aussi par la colonne « Performant ». Chaque cible compte une seule fois dans la proportion demandée au DT2.

## Partie 2 — Comment répondre à la performance de l’objectif HQE sur la gestion de l’énergie ?

**Rappel de cours.** Le coefficient $U$ mesure le flux thermique par unité de surface et par kelvin d’écart. La grandeur $D$ intègre la surface entière de la paroi. On combine les $D$ par addition, puis on les transforme en puissance en tenant compte de l’écart de température. Les apports solaires sont une puissance reçue, calculée à partir d’un flux par unité de surface.

### Q2.1

> [!INDICATION]
> Pour chaque case vide du DR1, repérez si le tableau demande un coefficient par mètre carré ou une déperdition pour la paroi entière.

> [!INDICATION]
> Employez l’inverse de la résistance pour les $U$ manquants. Pour les $D$ manquants, utilisez la surface et le coefficient déjà affichés.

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

> [!METHODE]
> Pour vérifier une ligne, suivez les unités. Le produit d’un coefficient en W·m⁻²·K⁻¹ par une aire en m² donne bien des W·K⁻¹. Le tableau comporte déjà des arrondis, d’où le choix de conserver les coefficients imprimés pour calculer les cases de déperdition.

### Q2.2

> [!INDICATION]
> Regroupez les lignes du premier tableau par famille avant de calculer les pourcentages.

> [!INDICATION]
> Pour expliquer le classement, examinez les deux facteurs du produit $US$ pour les premières familles.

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

> [!METHODE]
> Une grande surface peut compenser un coefficient thermique assez faible. Le plancher sur RDC illustre ce point. Pour contrôler les parts d’un tableau, vérifiez aussi qu’elles reconstituent 100 % aux arrondis près.

### Q2.3

> [!INDICATION]
> Identifiez ce que représente le dénominateur du pourcentage de 33 %.

> [!INDICATION]
> Exprimez la part complémentaire, celle des parois, en fonction du total recherché.

#### Solution

La VMC représente 33 % du total. Les parois en représentent donc 67 %.

$$D_{\mathrm{tot,fin}}=\frac{D_{\mathrm{tot,par}}}{1-0{,}33}$$

$$D_{\mathrm{tot,fin}}\simeq6\,111\ \mathrm{W\,K^{-1}}$$

Cette valeur correspond à **environ 6,11 kW·K⁻¹**. La valeur fixée pour la suite est 6 110 W·K⁻¹.

> [!PIEGE]
> Une majoration de 33 % de la valeur des parois définirait la part de la VMC par rapport aux seules parois. Ici la part de 33 % est relative à l’ensemble parois et ventilation.

### Q2.4

> [!INDICATION]
> Dans la colonne de janvier du DT5, choisissez la ligne qui correspond à la température extérieure demandée. Exploitez ensuite la déperdition finale imposée pour la suite.

#### Solution

Le DT5 donne une température extérieure moyenne de 4,1 °C en janvier. L’écart avec les 28 °C de la halle vaut donc 23,9 K.

$$P_{\mathrm{tp}}=D_{\mathrm{tot,fin}}\Delta T$$

Le produit de 6 110 W·K⁻¹ par 23,9 K donne 146 029 W, soit **146 kW à l’arrondi demandé**.

> [!METHODE]
> Un écart d’un degré Celsius correspond à un écart d’un kelvin. On peut soustraire les températures exprimées en °C puis exprimer directement leur différence en K.

### Q2.5

> [!INDICATION]
> Repérez le département de l’Indre sur la carte du DT5 et lisez la colonne du mois étudié pour la zone correspondante.

> [!INDICATION]
> Dans le tableau des surfaces, utilisez la colonne qui correspond au passage des apports solaires. Traitez chaque orientation séparément avant de sommer.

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

> [!METHODE]
> Les trois premières puissances déjà inscrites permettent de contrôler la zone climatique choisie. Par exemple, l’irradiation sud de 84,5 W·m⁻² appliquée à 292 m² donne bien les 24 674 W du DR2.

### Q2.6

> [!INDICATION]
> Mettez les deux puissances dans la même unité et repérez dans le DT2 quelle fraction minimale des pertes doit être couverte.

#### Solution

$$p_{\mathrm{solaire}}=\frac{A_{\mathrm{sth,tot}}}{P_{\mathrm{tp}}}$$

Le rapport de 59 420,7 W à 146 029 W donne **40,7 %**. Le DT2, exigence 1.2, fixe un minimum d’un tiers, soit environ 33,3 %. **Les apports solaires sont suffisants au regard de cette exigence.**

## Partie 3 — Comment répondre à la performance de l’objectif HQE sur la gestion de l’eau ?

**Rappel de cours.** Un débit volumique mesure un volume par unité de temps. Sous l’hypothèse d’un débit constant, le produit du débit par le temps fournit le volume évacué. Dans cette étude, la conformité comporte deux comparaisons, une sur le volume stockable et une sur le temps de vidange.

### Q3.1

> [!INDICATION]
> Isolez le volume à collecter dans la définition du coefficient de ruissellement. Écrivez le pourcentage sous forme décimale.

#### Solution

$$V_a=C_rV_p$$

Pour la crue centennale, on multiplie 369 m³ par 0,82.

$$\boxed{V_a=302{,}58\ \mathrm{m^3}}$$

> [!METHODE]
> Le coefficient de ruissellement sert ici à passer du volume précipité sur le bassin versant au volume qui rejoint les ouvrages de rétention. La grandeur $V_a$ désigne donc le volume d’eau que les ouvrages doivent recevoir.

### Q3.2

> [!INDICATION]
> Choisissez une unité de volume compatible avec le débit donné. Le quotient fournit alors une durée dont il reste à convertir l’unité.

#### Solution

À débit constant, la durée de vidange est le rapport du volume à évacuer au débit de fuite.

$$t_v=\frac{V_a}{D_f}$$

Avec $V_a=302\,580\ \mathrm{L}$ et $D_f=4\ \mathrm{L\,s^{-1}}$, on obtient 75 645 s. La division par 3 600 donne **environ 21,0 h**.

### Q3.3

> [!INDICATION]
> Relevez dans le DT7 les trois dimensions utiles de chaque bassin et calculez la capacité totale.

> [!INDICATION]
> Comparez séparément la capacité au volume de la crue et le temps de vidange à l’exigence du DT2.

#### Solution

La capacité utile $V_{\mathrm{b1}}$ est la somme des volumes des trois bassins du DT7. Pour chacun, on multiplie sa longueur, sa largeur et sa hauteur utile.

| Bassin du DT7 | Longueur (m) | Largeur (m) | Hauteur utile (m) | Volume (m³) |
| --- | ---: | ---: | ---: | ---: |
| Haut du plan | 76 | 3 | 0,75 | 171 |
| Milieu du plan | 100 | 1 | 0,72 | 72 |
| Bas du plan | 76 | 3 | 0,69 | 157,32 |
| **Total** |  |  |  | **400,32** |

La capacité de 400,32 m³ dépasse les 302,58 m³ à stocker. La vidange du volume de la crue centennale prend environ 21,0 h, en deçà des 24 h fixées par le DT2, exigence 1.3. **Le stockage et l’évacuation sont conformes pour la crue étudiée.** À pleine capacité, le temps de vidange au même débit serait de 27,8 h, au-delà du délai fixé.

> [!PIEGE]
> La profondeur d’enfouissement situe le bassin sous le terrain. Pour calculer son volume utile, prenez la hauteur intérieure indiquée pour chacun dans le DT7. Le débit de 4 L·s⁻¹ permet d’évacuer 345,6 m³ en une journée, ce qui permet également de vérifier la conclusion.

## Partie 4 — Comment répondre à la performance de l’objectif HQE sur les conforts hygrothermique et acoustique du centre aquatique ?

La CTA double flux fait circuler de l’air neuf vers les locaux et de l’air vicié vers l’extérieur. L’échangeur récupère de la chaleur entre les deux courants. On repère les sens de circulation sur le schéma avant d’appliquer la conservation du débit à chaque embranchement. Pour une gaine, le débit volumique est le produit de la section de passage par la vitesse moyenne.

### Q4.1

> [!INDICATION]
> Placez le point d’étude sur le graphique du DT8 à partir des axes. Regardez si la zone dans laquelle il tombe correspond à un ou à plusieurs types d’usagers.

#### Solution

Le point à 26 °C en température résultante sèche et 70 % d’humidité relative se situe dans **la zone de confort commune aux baigneurs secs et mouillés**, d’après le DT8. Cette ambiance évite aux baigneurs mouillés l’inconfort d’un air trop sec. Une humidité maîtrisée limite les risques de dégradation de l’enveloppe, et une consigne modérément humide réduit les besoins de déshumidification par rapport à une consigne plus sèche.

> [!METHODE]
> Sur le graphique, prenez la température résultante sèche en abscisse et l’humidité relative en ordonnée. Le point de la partie 4 décrit l’air vicié étudié avec la CTA. La consigne de 28 °C utilisée en partie 2 intervenait dans un calcul de déperditions.

### Q4.2

> [!INDICATION]
> Suivez les flèches de chaque circuit en partant d’une case vide. Regroupez les branches qui aboutissent au même conduit.

> [!INDICATION]
> Écrivez un bilan de débit à la dérivation de l’insufflation et un autre à la collecte de l’air extrait.

#### Solution

Chaque débit manquant sur le DR3 est la somme des débits des branches reliées au même conduit.

| Case du schéma | Sens de circulation | Débits des branches (m³·h⁻¹) | Débit à reporter (m³·h⁻¹) |
| --- | --- | --- | ---: |
| Haute, côté intérieur | Air vicié des locaux vers l’échangeur | 14 000, 30 000 et 36 000 | **80 000** |
| Basse, côté intérieur | Air neuf de l’échangeur vers la halle | 32 000 et 48 000 | **80 000** |

> [!PIEGE]
> Les traits se croisent dans le symbole de l’échangeur. Suivez le parcours de l’air neuf de l’extérieur jusqu’aux bouches d’insufflation et celui de l’air vicié des locaux jusqu’au rejet. Les deux circuits restent séparés.

### Q4.3

> [!INDICATION]
> Lisez l’unité du débit dans le DT2 et comparez-la à celle du DR3. Il faut à la fois changer l’unité de volume et l’unité de temps.

#### Solution

Le DT2, exigence 1.6.2, demande un débit compris entre 20 000 et 25 000 L·s⁻¹. Les 80 000 m³·h⁻¹ de chaque courant correspondent à 80 000 000 L·h⁻¹. On divise ce débit par 3 600 pour l’exprimer en litres par seconde.

$$Q_{\mathrm{CTA}}\simeq22\,222\ \mathrm{L\,s^{-1}}$$

**Les débits d’insufflation et d’extraction sont conformes.**

> [!METHODE]
> Pour passer des m³·h⁻¹ aux L·s⁻¹, il suffit de diviser par 3,6. Le diagramme exprime le renouvellement par le débit d’un courant. Les deux débits égaux représentent deux sens de circulation.

### Q4.4

> [!INDICATION]
> Prenez le débit du conduit commun renseigné en Q4.2, puis ramenez-le à une gaine et à une seconde.

> [!INDICATION]
> Pour trouver la section, calculez l’aire du disque intérieur à partir du diamètre donné. Isolez ensuite la vitesse dans la relation débit-section.

#### Solution

Avec une répartition uniforme entre les huit gaines, le débit d’une gaine est un huitième du débit total.

$$Q_{\mathrm{gaine}}=10\,000\ \mathrm{m^3\,h^{-1}}$$

Ce débit vaut environ 2,78 m³·s⁻¹. Le diamètre de 800 mm vaut 0,800 m.

$$S=\frac{\pi d^2}{4}$$

La section vaut environ 0,503 m². La relation débit-vitesse donne alors

$$V=\frac{Q_{\mathrm{gaine}}}{S}$$

$$\boxed{V\simeq5{,}53\ \mathrm{m\,s^{-1}}}$$

Ce résultat est inférieur aux 6 m·s⁻¹ fixés par le DT2, exigence 1.6.1. **La vitesse d’air est conforme.**

> [!PIEGE]
> La section circulaire se calcule à partir du rayon, donc à partir de la moitié du diamètre. Employer le diamètre à la place du rayon quadruplerait l’aire et ferait sous-estimer la vitesse.

## Partie 5 — Comment répondre à la performance de l’objectif HQE sur la qualité sanitaire de l’eau ?

Les deux questions calculent des ratios. Pour la consommation d’eau, la référence est la fréquentation sur la même année. Pour le chlore, la référence est le volume qui circule pendant la période correspondant à la masse consommée. Les unités demandées dictent les conversions à faire avant de diviser.

### Q5.1

> [!INDICATION]
> Dans le DT9, utilisez les consommations annuelles par poste pour compléter les deux cellules vides du tableau.

> [!INDICATION]
> Lisez la classe sur l’étiquette avec le total du DR4, puis faites la comparaison avec le seuil qui figure dans le DT2.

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

> [!METHODE]
> Les cinq postes retenus totalisent 22 322 m³, soit 22 322 000 L. En divisant ce volume en litres par 245 000, on retrouve 91,11 L par baigneur. Cette vérification permet de limiter l’effet des arrondis effectués poste par poste.

### Q5.2

> [!INDICATION]
> Calculez le volume d’eau qui correspond à une journée d’ouverture en combinant la durée et le débit horaire.

> [!INDICATION]
> Exprimez la masse en milligrammes et le volume en litres avant d’appliquer la définition d’une quantité par litre.

#### Solution

Entre 7 h et 19 h, la piscine est ouverte 12 h. À 526 m³·h⁻¹, le volume renouvelé vaut 6 312 m³, soit 6 312 000 L. La masse de chlore utilisée est de 1 500 000 mg.

$$Q_c=\frac{m_{\mathrm{chlore}}}{V_{\text{renouvelé}}}$$

$$\boxed{Q_c\simeq0{,}238\ \mathrm{mg\,L^{-1}}}$$

Pour la comparaison demandée, on assimile la teneur en chlore à la dose moyenne apportée par litre d’eau renouvelée. Cette valeur dépasse 0,2 mg·L⁻¹. **L’exigence 1.5.2 du DT2 est respectée dans ce modèle.**

> [!METHODE]
> Un kilogramme correspond à un million de milligrammes et un mètre cube à mille litres. Le calcul donne la masse de chlore gazeux utilisée par litre d’eau renouvelée. Ces seules données ne permettent pas de connaître la teneur résiduelle dans le bassin.

## Partie spécifique — Architecture et construction (8 points)

## Partie A — Le confort acoustique de la salle polyvalente est-il conforme au cahier des charges ?

**Rappel de cours.** La réverbération décrit la persistance du son dans une salle après l’arrêt de la source. Dans la formule de Sabine, chaque paroi contribue au dénominateur par sa surface multipliée par son coefficient d’absorption à la fréquence étudiée. L’isolement au bruit aérien concerne la transmission du son d’un espace à un autre. Le DTS2 donne une loi de masse pour estimer l’affaiblissement dû à la paroi séparative.

### QA.1

> [!INDICATION]
> Utilisez les cotes de la vue simplifiée du DTS1. Calculez d’abord l’aire commune au sol et au plafond, puis l’aire du vitrage.

> [!INDICATION]
> Prenez la colonne 500 Hz du DTS2 pour la valeur manquante du coefficient. Faites la somme des produits des deux colonnes du DRS1 avant d’appliquer la formule.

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

> [!METHODE]
> Dans le modèle de Sabine, $A_i$ est la surface géométrique. Le produit $\alpha_i A_i$ est la surface équivalente d’absorption. On retrouve les 178,8 m² de plâtre en multipliant le périmètre de la salle par 3,20 m puis en ôtant les 30 m² de vitrage.

### QA.2

> [!INDICATION]
> Repérez les dimensions qui changent quand on descend le plafond et les surfaces qui conservent la même aire.

> [!INDICATION]
> Dans le DTS3, relevez la façon de compter le tissu du rideau plissé. Utilisez ensuite les surfaces et les coefficients du DRS2 pour refaire le calcul de Sabine.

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

> [!METHODE]
> Le traitement augmente fortement la surface équivalente d’absorption. Le faux plafond y apporte environ 74,2 m² équivalents. Le dénominateur de la formule de Sabine augmente et le volume au numérateur diminue un peu. Ces deux effets raccourcissent le temps de réverbération.

### QA.3

> [!INDICATION]
> Pour une portion de paroi d’un mètre carré, trouvez d’abord le volume de béton en exprimant l’épaisseur en mètres.

#### Solution

Pour 1 m² de paroi et 0,32 m d’épaisseur, le volume de béton armé vaut 0,32 m³.

$$m=\rho Se$$

Avec une masse volumique de 2 500 kg·m⁻³, la masse de cette portion est **800 kg**, soit une masse surfacique de **800 kg·m⁻²**.

### QA.4

> [!INDICATION]
> Partez de la masse surfacique de référence du DTS2 et comptez les doublements nécessaires pour atteindre la valeur calculée.

> [!INDICATION]
> Dans le DTS3, le seuil à retenir est celui associé à l’indice de la paroi simple.

#### Solution

De 100 à 800 kg·m⁻², la masse surfacique est doublée trois fois. La loi de masse du DTS2 ajoute 6 dB à chaque doublement. À partir de 45 dB pour 100 kg·m⁻², l’indice de la paroi simple vaut donc

$$\boxed{R_w=63\ \mathrm{dB}}$$

**La paroi respecte le minimum de 60 dB pour $R_w$ fixé par le DTS3.** L’objectif de 55 dB pour $D_{nT}$ concerne l’isolement entre locaux. Sa vérification demanderait des données sur l’ensemble de la transmission entre les locaux.

> [!PIEGE]
> Dans le modèle du DTS2, on additionne une augmentation en décibels à chaque doublement. Le rapport des masses sert à compter les doublements. L’affaiblissement de la cloison intervient dans l’isolement entre locaux avec les transmissions par les autres éléments de construction.

## Partie B — Comment valider le dimensionnement des semelles de fondation ?

On distingue le volume de chaque matériau, la masse qui en résulte et le poids transmis à la structure. Les charges permanentes proviennent des éléments en place. La présence des usagers crée une charge d’exploitation. **Rappel de cours.** Une charge surfacique multipliée par la surface reprise par un appui donne une force. La pression moyenne sur le sol est la force transmise divisée par l’aire de contact de la semelle.

### QB.1

> [!INDICATION]
> Distinguez la cuve d’eau, l’enveloppe d’inox et la dalle. Dessinez les surfaces qui appartiennent à l’enveloppe d’un bassin ouvert.

> [!INDICATION]
> Pour un matériau de faible épaisseur, utilisez le produit de la surface couverte par l’épaisseur. Pensez à convertir le centimètre en mètre.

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

> [!METHODE]
> La surface en plan sert au volume de la dalle. Pour la cuve mince du calcul principal, elle intervient une fois pour le fond et les faces verticales sont ajoutées. La profondeur moyenne fournie conduit à une estimation, car les détails de forme et d’assemblage restent hors du modèle.

### QB.2

> [!INDICATION]
> Transformez la masse totale en poids avec la valeur de $g$ imposée. Localisez sur le plan l’aire sur laquelle ce poids est réparti.

#### Solution

La charge permanente est le poids des trois éléments de QB.1. On utilise $g=10\ \mathrm{m\,s^{-2}}$ et on convertit les newtons en kilonewtons.

$$G=m_{\mathrm{tot}}g$$

$$\boxed{G=17\,381{,}75\ \mathrm{kN}}$$

La charge surfacique s’obtient en divisant cette valeur par la surface en plan du bassin, soit 625 m².

$$G_k=\frac{G}{L\ell}$$

$$\boxed{G_k\simeq27{,}81\ \mathrm{kN\,m^{-2}}}$$

Si on modélise l’inox par la seule tôle de fond, sa masse vaut 48 750 kg et on obtient 27,53 kN·m⁻². Le DRS4 fournit **27,5 kN·m⁻²** pour le calcul de la charge sur un voile.

> [!PIEGE]
> La lettre $G$ désigne ici la charge permanente pour l’ensemble du bassin et de la dalle. Dans le DRS4, elle désigne la charge reprise par un voile et sa semelle. La surface reprise en QB.4 permet ce passage à une charge locale.

### QB.3

> [!INDICATION]
> Raisonnez d’abord sur les deux mètres carrés de l’énoncé. Convertissez le poids des occupants en kilonewtons, puis ramenez-le à un mètre carré.

#### Solution

Chaque usager de 70 kg pèse 700 N, soit 0,70 kN. La fréquentation maximale correspond à 1,5 usager par mètre carré. La charge d’exploitation par unité de surface est le produit de ces deux valeurs.

$$\boxed{Q_k=1{,}05\ \mathrm{kN\,m^{-2}}}$$

### QB.4

> [!INDICATION]
> Sur la coupe du DTS4, repérez la différence entre la distance entre faces de deux voiles et la distance entre leurs axes.

> [!INDICATION]
> Pour un voile intérieur, retenez la moitié de la portée de chaque côté de son axe. Multipliez la largeur obtenue par la longueur du voile.

#### Solution

Un voile intérieur reprend une bande de dalle comprise entre les milieux des deux travées voisines. Le DTS4 donne 4,80 m entre faces de voiles et 0,20 m d’épaisseur de voile. La largeur de la bande reprise est donc de 5,00 m d’axe à axe.

$$S_{\mathrm{reprise}}=L_{\mathrm{voile}}(4{,}80\ \mathrm{m}+0{,}20\ \mathrm{m})$$

Pour un voile de 12,5 m de longueur, on reporte **62,5 m²** sur le DRS4.

> [!METHODE]
> Sur la coupe, la largeur reprise comprend les deux demi-intervalles libres de 2,40 m et les 0,20 m d’épaisseur du voile. C’est cette largeur en plan qui recueille les charges de la dalle. La largeur de la semelle cherchée ensuite est une grandeur différente.

### QB.5

> [!INDICATION]
> Convertissez chaque charge donnée par mètre carré en charge appliquée au voile. Pour le poids propre, l’unité de la valeur déjà inscrite indique comment l’utiliser.

> [!INDICATION]
> Regroupez les charges par nature, puis appliquez les coefficients de la combinaison ELU inscrite sur le DRS4.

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

> [!PIEGE]
> Le poids du voile est déjà exprimé en kilonewtons. Il s’ajoute au poids transféré par la dalle après multiplication de $G_k$ par la surface reprise. Gardez les valeurs intermédiaires non arrondies avant de combiner les charges.

### QB.6

> [!INDICATION]
> Exprimez la résistance du sol dans une unité compatible avec les kilonewtons et les mètres de la semelle.

> [!INDICATION]
> Utilisez la relation entre pression, force et aire. À la largeur minimale, la pression atteint la limite admissible.

#### Solution

On utilise les 2 580 kN prescrits. La résistance maximale du sol se convertit ainsi.

$$3\ \mathrm{daN\,cm^{-2}}=300\ \mathrm{kN\,m^{-2}}$$

La pression moyenne sous la semelle est la charge divisée par sa surface d’appui $L_{\mathrm{voile}}l_{\mathrm{sem}}$. La largeur minimale correspond à la pression maximale admissible.

$$l_{\mathrm{sem,min}}=\frac{P_{\mathrm{ELU}}}{\sigma_{\max}L_{\mathrm{voile}}}$$

Avec une longueur de 12,5 m, on obtient 0,688 m.

$$\boxed{l_{\mathrm{sem,min}}=68{,}8\ \mathrm{cm}}$$

> [!METHODE]
> La conversion du décanewton en kilonewton introduit un facteur 0,01 au numérateur. La conversion du centimètre carré en mètre carré introduit un facteur 0,0001 au dénominateur. Le rapport de ces facteurs donne le multiplicateur 100 pour la pression.

### QB.7

> [!INDICATION]
> Comparez les deux largeurs dans la même unité. Vous pouvez aussi recalculer la pression moyenne pour la largeur proposée et la confronter au seuil.

#### Solution

Les 70 cm proposés dépassent la largeur minimale calculée. La surface d’appui vaut 8,75 m² pour une longueur de 12,5 m.

$$\sigma=\frac{P_{\mathrm{ELU}}}{S_{\mathrm{sem}}}$$

$$\sigma\simeq295\ \mathrm{kN\,m^{-2}}$$

La pression reste inférieure à 300 kN·m⁻². **La largeur de 70 cm satisfait le critère de résistance du sol dans le modèle de l’épreuve.**

> [!METHODE]
> Pour une charge et une longueur fixées, agrandir la largeur augmente l’aire d’appui et réduit la pression. Les deux vérifications, par la largeur ou par la pression, conduisent donc à la même décision.

## Bilan

Les vérifications de la partie commune se ramènent à trois opérations réutilisables sur d’autres sujets.

- **Identifier la grandeur de référence d’un pourcentage** (Q1.2, Q2.3 et Q2.6). Pour la VMC, le pourcentage est défini par rapport au total recherché. Pour les apports solaires, la référence est la puissance thermique perdue. Écrivez le quotient avant de remplacer par les nombres.
- **Suivre les grandeurs et leurs unités** (Q3.2, Q4.3, Q4.4 et Q5.2). La division d’un volume par un débit donne une durée. La division d’un débit par une aire donne une vitesse. Pour un dosage en mg·L⁻¹, choisissez ces deux unités avant de calculer. En Q3.3, précisez toujours pour quel volume évacué vous concluez.
- **Relier le résultat au document qui fixe le seuil** (Q2.6, Q4.4 et Q5.1). Écrivez la valeur calculée, la valeur limite ou l’intervalle, puis la conclusion de conformité. Ainsi, la classe C du DR4 et le seuil du DT2 se vérifient séparément avec le même ratio.

En Architecture et construction, révisez la distinction entre les deux problèmes acoustiques de la partie A. La formule de Sabine combine volume, surfaces et coefficients à 500 Hz. La loi de masse utilise la masse surfacique de la cloison. Pour la partie B, refaites le parcours de la charge en changeant de grandeur à chaque étape, depuis le volume des matériaux jusqu’à la pression de la semelle sur le sol. La surface reprise par le voile sert à calculer la charge. La surface d’appui de la semelle sert ensuite à calculer la pression.

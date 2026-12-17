# Bac technologique STI2D — Corrigé — 2I2D Nouvelle-Calédonie EE 2025 - Centre Aquatique Balsan’éo 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3e70ad684672b541f3fc9064ce1ecd81b48c22b3#diff-1aabef0916587a31b3e31cdbedd341c192bad35881458c371b4139aff3f2acbe) |

## Présentation du sujet

Le centre aquatique Balsan’éo, à Châteauroux, doit offrir de bonnes conditions de baignade tout en limitant ses consommations d’eau et d’énergie. Les **34 questions** suivent deux démarches d’ingénierie. Pour une exigence de haute qualité environnementale (HQE), il faut calculer un indicateur puis le comparer au seuil du dossier. Pour un dimensionnement, il faut aussi expliquer en quoi la solution installée convient à l’usage prévu.

| Partie | Repères | Travail à mener | Durée indicative |
|---|---|---|---|
| Commune, 12 points | 1 à 5 | Lire un profil HQE, dresser un bilan thermique, vérifier la rétention des pluies, le confort et les consommations d’eau | 2 h 30 |
| Énergies et environnement, 8 points | A à C | Dimensionner l’éclairage, évaluer les économies d’électricité et vérifier la couverture des besoins par géothermie | 1 h 30 |

Les deux parties sont indépendantes et se traitent sur des copies séparées. La calculatrice est autorisée dans les conditions de l’épreuve. Rendre tous les documents réponses, du DR1 au DR4 et du DRS1 au DRS3.

**Organisation des quatre heures.** Les lectures directes de Q1.2, Q4.1, QA.1 et QA.5 permettent d’avancer rapidement. Prévoir davantage de temps pour les tableaux du DR1 et du DRS2. La difficulté principale consiste à garder la bonne unité et le bon périmètre de calcul. En cas de blocage en Q2.3, reprendre avec la valeur imposée en Q2.4. Réserver quelques minutes dans chaque partie pour vérifier les totaux et les conclusions.

## Partie commune (12 points)

## Partie 1 — Pourquoi le centre aquatique est labellisé bâtiment Haute Qualité Environnementale (HQE) ?

Le DT1 explique la démarche et décrit le projet. Le DT2 fixe les seuils à vérifier. **Rappel de cours.** Une cible désigne un domaine d’action, par exemple l’énergie. Un indicateur mesure un résultat. Une exigence précise quelle valeur de cet indicateur est attendue.

### Q1.1

> [!INDICATION]
> Relever dans le DT1 ce que la démarche cherche à préserver, à qui le bâtiment doit rendre service et comment les choix du maître d’ouvrage sont encadrés.

> [!INDICATION]
> Pour chaque pilier, relier une décision concrète de la collectivité à son effet sur les usagers, les ressources ou les dépenses.

#### Solution

La démarche HQE relie les choix de conception et d’exploitation aux **trois piliers du développement durable**.

- **Environnemental.** Elle évalue les impacts sur tout le cycle de vie de l’ouvrage. À Balsan’éo, la maîtrise des consommations d’eau et d’énergie et la préservation de la biodiversité limitent ces impacts.
- **Sociétal.** L’ouvrage doit répondre aux usages et offrir un cadre sain et confortable. La qualité de l’eau et de l’air ainsi que le confort thermique et acoustique bénéficient aux baigneurs comme au personnel.
- **Économique.** Les quatorze cibles du DT1 orientent les choix techniques et les dépenses. En réduisant les consommations et en prévoyant la maintenance, la collectivité maîtrise ses coûts d’exploitation dans la durée.

> [!METHODE]
> Un même choix peut servir plusieurs objectifs. Par exemple, mieux maîtriser le chauffage économise des ressources et réduit les dépenses. Pour distinguer les piliers, préciser l’effet que l’on veut mettre en avant.

### Q1.2

> [!INDICATION]
> Sur le profil coloré du DT1, lire le niveau indiqué à l’extrémité droite de chaque barre.

> [!INDICATION]
> Regrouper les cibles par niveau maximal atteint. Repérer dans le DT1 le nombre total de cibles, puis chercher le seuil à respecter dans le DT2.

#### Solution

Le profil du DT1 donne les niveaux suivants.

| Niveau atteint | Cibles du centre aquatique | Nombre |
|---|---|---:|
| Performant | 7 — Maintenance et pérennité des performances environnementales, 9 — Confort acoustique, 12 — Qualité sanitaire des espaces, 13 — Qualité sanitaire de l’air | 4 |
| Très performant | 4 — Gestion de l’énergie, 5 — Gestion de l’eau, 8 — Confort hygrothermique, 14 — Qualité sanitaire de l’eau | 4 |

La part des cibles atteignant au moins le niveau « performant » vaut

$$p=\frac{n_{\mathrm{P}}+n_{\mathrm{TP}}}{n_{\mathrm{total}}}$$

$$p=\frac{4+4}{14}$$

**Huit cibles sur quatorze, soit 57,1 %, satisfont le critère.** L’exigence 1.1 du DT2 fixe un minimum de 50 %, soit sept cibles. Elle est respectée.

> [!PIEGE]
> Une barre qui traverse la colonne « Performant » et se termine en « Très performant » représente une seule cible. Le dénominateur inclut également les cibles restées au niveau « Base ».

## Partie 2 — Comment répondre à la performance de l’objectif HQE sur la gestion de l’énergie ?

On passe des caractéristiques d’un mètre carré de paroi aux pertes de toute la halle, puis on évalue la contribution du soleil en janvier.

**Rappel de cours.** Une résistance thermique surfacique élevée limite le flux traversant la paroi. Le coefficient $U$ s’exprime en W/(m²·K). Multiplié par une surface, il donne une déperdition en W/K. Il reste à multiplier par un écart de température pour obtenir une puissance en watts.

### Q2.1

> [!INDICATION]
> Distinguer les cases où il manque un coefficient par unité de surface de celles où il manque la perte de toute la paroi.

> [!INDICATION]
> Pour vérifier la méthode, refaire d’abord la ligne 1 déjà remplie. Conserver les coefficients fournis à la précision du tableau.

#### Solution

Pour une paroi, le coefficient de transfert thermique est l’inverse de la résistance surfacique. Le produit de ce coefficient par la surface donne la déperdition par kelvin.

$$U=\frac{1}{R_t}$$

$$D=US$$

Pour la menuiserie 11, l’inverse de 0,71 donne 1,41 au centième. Pour la toiture A, l’inverse de 6,25 donne 0,16. En utilisant les coefficients à deux décimales du DR1, on obtient le tableau 1 suivant.

| Repère et paroi | $S$ (m²) | $R_t$ (m²·K/W) | $U$ (W/(m²·K)) | $D$ (W/K) |
|---|---:|---:|---:|---:|
| 1 — Façades RDC et R+1 | 1 620 | 7,69 | 0,13 | 210,6 |
| 2 — Façades cintrées | 420 | 4,34 | 0,23 | 96,6 |
| 10 — Menuiseries, hall bassins | 609 | 0,66 | 1,52 | **925,7** |
| 11 — Menuiseries, hall balnéo | 152 | 0,71 | **1,41** | 214,3 |
| 12 — Menuiseries, accueil | 178 | 0,59 | 1,69 | 300,8 |
| 14 — Menuiseries horizontales | 193 | 0,62 | 1,61 | 310,7 |
| A — Toiture bassins et balnéo | 3 105 | 6,25 | **0,16** | 496,8 |
| B — Autres toitures | 1 829 | 7,14 | 0,14 | **256,1** |
| C — Plancher sur RDC | 4 375 | 3,57 | 0,28 | 1 225,0 |
| D — Plancher sur extérieur | 412 | 7,14 | 0,14 | 57,7 |

Les deux produits à compléter sont $1{,}52\times609$ et $0{,}14\times1\,829$, soit respectivement 925,68 et 256,06 W/K. La somme des produits avant arrondi donne

$$D_{\mathrm{totpar}}=\sum_i U_i S_i$$

$$\boxed{D_{\mathrm{totpar}}\approx4\,094{,}3\ \mathrm{W/K}}$$

Les questions 2.2 et 2.3 utilisent la somme avant arrondi de **4 094,29 W/K**. Dans le DR1 corrigé, le calcul de la toiture B avec $1/7{,}14$ donne **256,2 W/K** et la somme des lignes arrondies donne **4 094,4 W/K**.

**Vérification sur la ligne 1.** L’inverse de 7,69 est voisin de 0,13. Multiplié par 1 620 m², ce coefficient redonne 210,6 W/K. La ligne 10 couvre une surface nettement plus petite, mais chaque mètre carré laisse passer environ douze fois plus de chaleur pour le même écart de température.

### Q2.2

> [!INDICATION]
> Regrouper les lignes à l’aide de la colonne « Compositions ». Pour chaque groupe, quel total représente 100 % à ce stade ?

> [!INDICATION]
> Examiner séparément les deux facteurs du produit qui donne la déperdition. Une grande perte peut avoir deux causes différentes.

#### Solution

Pour chaque famille de parois, on additionne ses déperditions puis on calcule sa part dans le total des parois.

$$p_i=\frac{D_i}{D_{\mathrm{totpar}}}$$

Le tableau 2 du DR1 se complète avec les produits calculés à partir des $U$ affichés et le total de 4 094,29 W/K.

| Famille | Repères | Déperdition (W/K) | Part (%) |
|---|---|---:|---:|
| Façades | 1 et 2 | 307,2 | 7,50 |
| Menuiseries | 10, 11, 12 et 14 | 1 751,55 | 42,78 |
| Toiture | A et B | **752,9** | **18,39** |
| Planchers | C et D | **1 282,7** | **31,33** |

**Les menuiseries et les planchers représentent ensemble 74,11 % des pertes par les parois.** Les menuiseries couvrent 1 132 m² avec des coefficients de 1,41 à 1,69 W/(m²·K). Les planchers couvrent 4 787 m², dont 4 375 m² pour le seul plancher C qui perd 1 225 W/K. Leur grande surface explique leur deuxième place.

**Détail des deux lignes à compléter.** Les deux toitures donnent $496{,}8+256{,}06$, soit 752,86 W/K. Pour les planchers, $1\,225+57{,}68$ donne 1 282,68 W/K. Diviser chacun de ces résultats par le total des parois et multiplier par 100. La somme des quatre parts arrondies vaut bien 100 %.

### Q2.3

> [!INDICATION]
> Dessiner une barre représentant toutes les pertes. Y placer la part de la ventilation et repérer le segment dont on connaît la valeur en W/K.

> [!INDICATION]
> Exprimer les pertes des parois comme une fraction du total inconnu, puis isoler ce total.

#### Solution

La ventilation mécanique contrôlée (VMC) représente 33 % des pertes **finales**. Les parois en représentent donc 67 %.

$$D_{\mathrm{totfin}}=D_{\mathrm{totpar}}+0{,}33D_{\mathrm{totfin}}$$

$$D_{\mathrm{totfin}}=\frac{D_{\mathrm{totpar}}}{1-0{,}33}$$

$$D_{\mathrm{totfin}}=\frac{4\,094{,}29}{0{,}67}\ \mathrm{W/K}$$

$$\boxed{D_{\mathrm{totfin}}\approx6\,111\ \mathrm{W/K}}$$

> [!PIEGE]
> Ajouter 33 % aux pertes des parois utiliserait une base de calcul trop petite. Pour contrôler le résultat, retrancher les pertes des parois du total retrouvé. La différence, environ 2 017 W/K, doit bien représenter 33 % de ce total.

### Q2.4

> [!INDICATION]
> Croiser la colonne de janvier avec la ligne correspondant à la température demandée. Calculer ensuite l’écart qui fait circuler la chaleur de l’intérieur vers l’extérieur.

#### Solution

En janvier, la température extérieure moyenne est de 4,1 °C à Châteauroux (DT5). La halle est à 28 °C, soit un écart de 23,9 K. L’énoncé impose pour la suite 6 110 W/K.

$$P_{\mathrm{tp}}=D_{\mathrm{totfin}}(T_{\mathrm{int}}-T_{\mathrm{ext}})$$

$$P_{\mathrm{tp}}=6\,110\times(28-4{,}1)\ \mathrm W$$

$$\boxed{P_{\mathrm{tp}}=146\,029\ \mathrm W}$$

La puissance thermique perdue est bien d’environ **146 kW**.

> [!METHODE]
> La différence entre deux températures a la même valeur numérique en kelvins et en degrés Celsius. Ici, les W/K multipliés par des K donnent des W. Diviser par mille pour comparer avec la puissance annoncée en kW.

### Q2.5

> [!INDICATION]
> Repérer le département de l’Indre sur la carte du DT5. Dans la zone correspondante, suivre la colonne de janvier en contrôlant l’orientation à chaque ligne.

> [!INDICATION]
> Le DR2 et le tableau d’irradiation ne rangent pas les orientations dans le même ordre. Associer chaque valeur à sa surface vitrée par son nom.

#### Solution

Pour chaque orientation, on multiplie la valeur de janvier en zone H2 (Indre, DT5) par la surface vitrée correspondante.

$$A_{\mathrm{sth}}=I_s S_{\text{vitrée}}$$

| Orientation du DR2 | $I_s$ (W/m²) × surface vitrée (m²) | Apport (W) |
|---|---:|---:|
| Verticale sud | 84,5 × 292 | 24 674 |
| Verticale est | 37 × 208 | 7 696 |
| Verticale nord | 21,8 × 274 | 5 973,2 |
| Verticale ouest | **37,8 × 263** | **9 941,4** |
| Horizontale | **57,7 × 193** | **11 136,1** |
| **Total selon le DT5** | | **59 420,7** |

Le DR2 du corrigé fourni emploie à l’ouest 37 W/m², valeur de l’est. Le produit $37\times263$ donne alors **9 731 W** et le total correspondant est **59 210,3 W**.

**Contrôle de lecture.** Refaire une ligne déjà renseignée, par exemple celle du sud. Le produit $84{,}5\times292$ redonne 24 674 W. Pour l’ouest, la surface utile est la différence entre les 1 222 m² de façade et les 959 m² opaques. Pour la toiture, le même raisonnement donne $3\,105-2\,912$ m² de vitrage.

### Q2.6

> [!INDICATION]
> Repérer la grandeur qui constitue la référence dans « par rapport à ». Exprimer les deux puissances dans la même unité avant d’effectuer le quotient.

#### Solution

La part solaire de la puissance perdue en janvier est

$$p_{\mathrm{sol}}=\frac{A_{\mathrm{sthtot}}}{P_{\mathrm{tp}}}$$

$$p_{\mathrm{sol}}=\frac{59\,420{,}7}{146\,029}$$

$$\boxed{p_{\mathrm{sol}}\approx40{,}7\,\%}$$

Avec les 59 210,3 W du DR2 corrigé, la part vaut **40,5 %**. Les deux résultats dépassent le tiers de la puissance de chauffage demandé par le DT2. **L’exigence 1.2 est satisfaite.**

> [!METHODE]
> On peut contrôler la conclusion sans pourcentage. Le tiers de 146 029 W vaut environ 48,68 kW. Même la plus petite des deux estimations solaires dépasse ce seuil de plus de 10 kW.

## Partie 3 — Comment répondre à la performance de l’objectif HQE sur la gestion de l’eau ?

Les trois bassins enterrés de la zone 1 recueillent les eaux de ruissellement. Deux contrôles sont nécessaires. Le volume utile indique si l’eau peut être stockée. Le débit de fuite indique combien de temps elle y restera.

**Rappel de cours.** À débit volumique constant, le volume évacué est proportionnel à la durée. Pour obtenir des heures, on peut exprimer le débit en mètres cubes par heure et le volume en mètres cubes.

### Q3.1

> [!INDICATION]
> Partir de la définition du coefficient de ruissellement. Le volume capté doit-il être supérieur ou inférieur au volume tombé sur la zone ?

#### Solution

Le coefficient de ruissellement $C_r$ est la fraction du volume précipité $V_p$ que doivent recueillir les bassins de la zone 1. Pour la crue centennale,

$$V_a=C_rV_p$$

$$V_a=0{,}82\times369\ \mathrm{m^3}$$

$$\boxed{V_a=302{,}58\ \mathrm{m^3}}$$

> [!PIEGE]
> Le complément du coefficient de ruissellement représente la part de la pluie qui ne rejoint pas les bassins. Appliquer cette fraction au volume précipité donnerait le volume écarté du calcul de rétention.

### Q3.2

> [!INDICATION]
> Choisir des unités compatibles pour le volume et le débit. Si l’on utilise des litres et des litres par seconde, dans quelle unité obtient-on d’abord la durée ?

#### Solution

Le débit de fuite de 4 L/s correspond à 14,4 m³/h. À débit constant, la vidange du volume reçu dure

$$t_v=\frac{V_a}{D_f}$$

$$t_v=\frac{302{,}58}{14{,}4}\ \mathrm h$$

$$\boxed{t_v=21{,}0125\ \mathrm h}$$

Il faut donc **environ 21 h** pour évacuer l’eau de la crue.

**Autre calcul en litres.** Les 302,58 m³ représentent 302 580 L. À 4 L/s, l’écoulement dure 75 645 s. Après 21 h, il s’est écoulé 75 600 s. Il reste donc 45 s, ce qui confirme l’arrondi.

### Q3.3

> [!INDICATION]
> Identifier sur le plan les trois zones grisées. Relever pour chacune la hauteur d’eau utilisable.

> [!INDICATION]
> Le DT2 impose deux comparaisons. Retrouver en Q3.1 et Q3.2 les grandeurs à comparer à la capacité disponible et au délai imposé.

#### Solution

Les trois bassins du DT7 sont assimilés à des parallélépipèdes rectangles. On additionne leurs volumes utiles.

$$V_{b1}=\sum_i L_i\,\ell_i\,h_i$$

| Bassin du DT7 | Longueur × largeur × hauteur utile (m) | Volume (m³) |
|---|---|---:|
| Haut du plan | 76 × 3 × 0,75 | 171,00 |
| Milieu du plan | 100 × 1 × 0,72 | 72,00 |
| Bas du plan | 76 × 3 × 0,69 | 157,32 |
| **Zone 1** | | **400,32** |

La capacité de **400,32 m³** dépasse les 302,58 m³ à absorber de **97,74 m³**. Le volume reçu s’évacue en moins de 24 h. **Le stockage et l’évacuation de la crue étudiée respectent l’exigence 1.3 du DT2.**

> [!PIEGE]
> La profondeur d’enfouissement sous les voiries ne donne pas la hauteur utile de chaque bassin. De même, le temps de Q3.2 porte sur les 302,58 m³ apportés par la crue. Une zone intégralement remplie à sa capacité de 400,32 m³ demanderait 27,8 h au même débit.

## Partie 4 — Comment répondre à la performance de l’objectif HQE sur les conforts hygrothermique et acoustique du centre aquatique ?

La centrale doit renouveler suffisamment d’air et limiter la vitesse dans les gaines pour réduire le bruit. **Rappel de cours.** En régime permanent, à masse volumique sensiblement constante, la somme des débits volumiques entrants à un raccordement est égale à celle des débits sortants. La vitesse moyenne dépend ensuite de la section traversée.

### Q4.1

> [!INDICATION]
> Sur le graphique du DT8, tracer une verticale à la température de réglage et une horizontale à l’humidité donnée. Lire la légende de la région où elles se coupent.

#### Solution

Sur le diagramme du DT8, le point d’abscisse 26 °C et d’ordonnée 70 % d’humidité relative se trouve dans la **zone de confort commune aux baigneurs secs et mouillés**. Le réglage de la centrale de traitement d’air (CTA) évite notamment un air trop sec pour les baigneurs sortant de l’eau, tout en restant confortable pour les personnes sèches.

**Interprétation.** À température donnée, un air plus sec favorise l’évaporation de l’eau sur la peau. Cette évaporation refroidit le baigneur mouillé. La température seule ne suffit donc pas à décrire son confort.

### Q4.2

> [!INDICATION]
> Partir des flèches situées à droite de l’échangeur. Repérer les branches qui se réunissent et celles qui se séparent.

> [!INDICATION]
> Suivre chaque conduite à travers le croisement de l’échangeur. Faire un bilan distinct pour chaque sens de circulation.

#### Solution

À chaque raccordement du DR3, le débit de la conduite principale est la somme des débits de ses branches.

| Case du DR3, côté intérieur | Somme des débits (m³/h) | Débit à inscrire (m³/h) |
|---|---|---:|
| En haut, reprise vers l’échangeur | 14 000 + 30 000 + 36 000 | **80 000** |
| En bas, soufflage vers les locaux | 32 000 + 48 000 | **80 000** |

**Le débit d’air neuf compense le débit d’air vicié rejeté.** Les deux flux se croisent dans l’échangeur.

> [!METHODE]
> Pour lire ce schéma, suivre par exemple l’air neuf depuis la gauche. Après l’échangeur, il emprunte la conduite inférieure et se répartit vers le RDC bas et le R+2. L’autre conduite collecte l’air repris au R+2 et au RDC haut.

### Q4.3

> [!INDICATION]
> Le DT2 impose une fourchette en litres par seconde. Convertir séparément le numérateur et le dénominateur du débit d’un seul circuit.

#### Solution

Un mètre cube contient 1 000 litres et une heure dure 3 600 secondes. Le débit de renouvellement vaut donc

$$Q_{\mathrm{L/s}}=Q_{\mathrm{m^3/h}}\frac{1\,000}{3\,600}$$

$$Q_{\mathrm{L/s}}=\frac{80\,000\times1\,000}{3\,600}$$

On obtient **environ 22 222 L/s** dans chaque sens. Ce débit est compris entre 20 000 et 25 000 L/s. **L’exigence 1.6.2 du DT2 est respectée.**

> [!PIEGE]
> Un litre entrant remplace un litre extrait. Additionner le débit de reprise au débit de soufflage compterait deux fois le renouvellement. En sens inverse, les bornes du DT2 valent 72 000 et 90 000 m³/h, ce qui permet un contrôle sans décimales.

### Q4.4

> [!INDICATION]
> Répartir le débit total entre les gaines avant de calculer la vitesse. Quelle est la section offerte au passage de l’air dans une seule gaine ?

> [!INDICATION]
> Exprimer le diamètre en mètres. Dans la formule de l’aire, distinguer le rayon du diamètre et convertir le temps en secondes.

#### Solution

Le débit d’un même sens de circulation se répartit également entre huit gaines.

$$Q_g=\frac{Q_{\mathrm{total}}}{8}$$

$$Q_g=\frac{80\,000}{8}\ \mathrm{m^3/h}$$

Une gaine transporte **10 000 m³/h**, soit environ **2,78 m³/s**. Avec un diamètre intérieur de 0,800 m, la section d’une gaine vaut

$$S_g=\frac{\pi d^2}{4}$$

$$S_g\approx0{,}503\ \mathrm{m^2}$$

La relation débit-vitesse donne alors

$$V=\frac{Q_g}{S_g}$$

$$V=\frac{4\times10\,000}{3\,600\times\pi\times0{,}800^2}\ \mathrm{m/s}$$

$$\boxed{V\approx5{,}53\ \mathrm{m/s}}$$

La vitesse reste inférieure à 6 m/s. **Le critère de vitesse de l’exigence acoustique 1.6.1 est respecté.**

**Vérification avec la section totale.** Les huit gaines offrent ensemble environ 4,02 m² de passage. Le débit de l’ensemble vaut environ 22,22 m³/s. Le quotient de ces deux grandeurs redonne la vitesse trouvée pour une gaine.

> [!PIEGE]
> On utilise le débit d’une gaine avec sa section, ou le débit total avec la section totale. Diviser deux fois par le nombre de gaines conduirait à sous-estimer la vitesse d’un facteur huit.

## Partie 5 — Comment répondre à la performance de l’objectif HQE sur la qualité sanitaire de l’eau ?

Les deux indicateurs de cette partie utilisent des litres. Le premier rapporte un volume annuel à la fréquentation. Le second rapporte une masse journalière au volume d’eau renouvelé pendant cette journée. Identifier les unités du résultat permet de placer chaque donnée au bon endroit dans la fraction.

### Q5.1

> [!INDICATION]
> Identifier dans le DT9 les volumes associés aux deux postes à compléter. Quelle conversion faut-il faire avant de diviser par la fréquentation ?

> [!INDICATION]
> Comparer la somme aux bandes de l’étiquette du DR4, puis vérifier séparément le seuil du DT2.

#### Solution

Pour un volume annuel $V_i$ en m³ et une fréquentation $N_b$ de 245 000 baigneurs, le ratio en litres par baigneur est

$$r_i=\frac{1\,000V_i}{N_b}$$

Le renouvellement représente $8\,082\,000/245\,000$, soit 32,99 L par baigneur, et les douches $4\,893\,000/245\,000$, soit 19,97 L par baigneur. Avec les arrondis du tableau 4 du DR4, on obtient les valeurs suivantes.

| Poste | Volume annuel du DT9 (m³) | Ratio du DR4 (L/baigneur) |
|---|---:|---:|
| Nettoyage, lavabos et sanitaires | 2 936 | 12 |
| Évaporation | 3 221 | 13,15 |
| Vidange | 3 190 | 13 |
| Renouvellement des bassins | 8 082 | **33** |
| Douches | 4 893 | **20** |
| Arrosage | 1 | Négligeable |
| **Total** | **22 323** | **91,15** |

Le calcul direct sur les volumes avant arrondi donne 91,11 L par baigneur. Dans les deux cas, il faut **entourer la lettre C** du DR4 (80 à 100 L par baigneur). La consommation est strictement inférieure à 100 L par baigneur. **L’exigence 1.5.3 est respectée.**

**Contrôle des arrondis.** Pour la vidange, $3\,190\,000/245\,000$ donne environ 13,02 L par baigneur, affichés 13 sur le DR4. À l’inverse, le ratio des douches est arrondi vers le haut. L’arrosage vaut environ 0,004 L par baigneur. Ces écarts expliquent qu’une somme de valeurs affichées diffère légèrement du ratio calculé en une seule opération.

### Q5.2

> [!INDICATION]
> La consommation de chlore et le débit de renouvellement n’ont pas la même base de temps. Quel volume d’eau passe dans le circuit pendant l’ouverture ?

> [!INDICATION]
> Pour obtenir des milligrammes par litre, convertir la masse et le volume avant d’effectuer la division.

#### Solution

De 7 h à 19 h, le renouvellement fonctionne pendant 12 h. Le volume traité est le produit du débit horaire par cette durée.

$$V_{\mathrm{jour}}=q_v\,\Delta t$$

$$V_{\mathrm{jour}}=526\times12\ \mathrm{m^3}$$

La consommation journalière de 1,5 kg correspond à 1 500 000 mg pour 6 312 000 L renouvelés. La masse de chlore utilisée par litre vaut

$$Q_c=\frac{m_{\mathrm{jour}}}{V_{\mathrm{jour}}}$$

$$Q_c=\frac{1\,500\,000}{6\,312\,000}\ \mathrm{mg/L}$$

$$\boxed{Q_c\approx0{,}24\ \mathrm{mg/L}}$$

Cette valeur dépasse 0,2 mg/L. **L’exigence 1.5.2 du DT2 est satisfaite dans le modèle du sujet.**

> [!METHODE]
> Repartir des préfixes. Un kilogramme contient mille grammes et un gramme mille milligrammes. Un mètre cube contient mille litres. Le calcul fournit une masse utilisée par litre renouvelé sur la journée. Il ne mesure pas la teneur résiduelle en un point du bassin.

## Partie spécifique — Énergies et environnement (8 points)

## Partie A — Comment valider le nombre de luminaires dans la salle polyvalente ?

Pour la salle polyvalente, le DRS1 conduit de la géométrie au nombre d’appareils. Le diagramme du DTS4 permet une vérification indépendante.

**Rappel de cours.** Le flux lumineux d’une source se mesure en lumens (lm). L’éclairement exprime le flux reçu par unité de surface, en lux (lx). Un lux correspond à un lumen par mètre carré. Une même installation éclaire différemment le plan de travail selon sa hauteur et la réflexion des parois.

### QA.1

> [!INDICATION]
> Sur le plan, lire les cotes intérieures du rectangle. Dans le DTS1, choisir la ligne de l’activité et la colonne exprimée en lux.

#### Solution

Les dimensions sont indiquées sur le plan et dans la présentation de la salle. La ligne « Salle polyvalente » du DTS1 donne l’éclairement à reporter sur le DRS1.

| Grandeur | Valeur |
|---|---:|
| Longueur $L$ | **22,5 m** |
| Largeur $\ell$ | **11 m** |
| Hauteur totale $h_t$ | **2,2 m** |
| Hauteur du plan utile $h_u$ | 0,8 m |
| Éclairement minimal recommandé $E$ | **500 lx** |

> [!PIEGE]
> Les trois colonnes du DTS1 caractérisent respectivement l’éclairement, l’éblouissement et le rendu des couleurs. Seule la première fournit la grandeur qui sera multipliée par la surface en QA.4.

### QA.2

> [!INDICATION]
> Repérer sur la coupe du DTS3 les trois distances verticales. Que devient la suspension lorsque le luminaire est encastré ?

> [!INDICATION]
> Remplacer la hauteur dans l’expression de l’indice. Vérifier que le numérateur et le dénominateur ont la même unité.

#### Solution

Les luminaires sont encastrés dans le plafond. La hauteur de suspension $h'$ est donc nulle. La distance entre les luminaires et le plan utile est

$$h=h_t-(h_u+h')$$

$$h=(2{,}2-0{,}8)\ \mathrm m$$

$$\boxed{h=1{,}4\ \mathrm m}$$

L’indice du local se calcule avec la formule du DTS3.

$$K=\frac{L\ell}{(L+\ell)h}$$

$$K=\frac{22{,}5\times11}{(22{,}5+11)\times1{,}4}$$

$$\boxed{K\approx5{,}28}$$

**Contrôle dimensionnel.** Le numérateur est la surface de la salle, soit 247,5 m². Le dénominateur est le produit de 33,5 m par 1,4 m, soit 46,9 m². L’indice du local est donc sans unité.

### QA.3

> [!INDICATION]
> Relever l’aspect des surfaces dans la présentation de la salle, puis lire la colonne correspondante du premier tableau du DTS3.

> [!INDICATION]
> Conserver l’ordre plafond, murs, plan utile pour choisir une colonne du second tableau. Repérer la ligne d’indice disponible la plus proche.

#### Solution

Le plafond, les murs et le plan utile sont clairs. La colonne « Clair » du DTS3 donne respectivement **7, 5 et 2**, soit des facteurs de réflexion de **70 %, 50 % et 20 %**.

L’indice calculé dépasse légèrement la dernière valeur du tableau. À la ligne $K=5{,}00$ et dans la colonne **752** du luminaire RC530B, on lit

$$\boxed{U=1{,}12}$$

> [!METHODE]
> Dans la table d’utilance, les trois chiffres superposés forment le code de la colonne. L’indice de la pièce sert seulement à choisir la ligne. La table s’arrête à 5,00 et ne permet pas de lire une valeur plus précise pour 5,28.

### QA.4

> [!INDICATION]
> Écrire d’abord le flux nécessaire sur le plan utile. Utiliser ensuite le facteur de maintenance et l’utilance dans le sens prévu par la formule du sujet.

#### Solution

La surface à éclairer vaut $S=L\ell$. Le produit $22{,}5\times11$ donne **247,5 m²**. Avec le facteur de maintenance $D=1$ du DRS1, le flux total à produire est

$$F=\frac{ESD}{U}$$

$$F=\frac{500\times247{,}5\times1}{1{,}12}\ \mathrm{lm}$$

$$\boxed{F\approx110\,491\ \mathrm{lm}}$$

**Contrôle d’unité.** Avant prise en compte des facteurs, le produit de 500 lx par 247,5 m² vaut 123 750 lm. Les deux coefficients sont sans unité. Le flux à produire s’exprime donc lui aussi en lumens.

### QA.5

> [!INDICATION]
> Repérer la ligne dont l’unité est le lumen. La fiche donne plusieurs grandeurs lumineuses pour le même appareil.

#### Solution

La rubrique « Performances initiales » du DTS4 indique pour un luminaire encastré RC530B LED34S/930 un flux lumineux de

$$\boxed{F_L=3\,400\ \mathrm{lm}}$$

**Vérification par l’efficacité lumineuse.** La fiche donne 136 lm/W pour une puissance absorbée de 25 W. Leur produit redonne le flux d’un appareil.

### QA.6

> [!INDICATION]
> Combien de fois le flux d’un appareil est-il contenu dans le flux à produire ? Tester ensuite les deux entiers voisins.

#### Solution

Le nombre théorique de luminaires est le rapport du flux total requis au flux d’un appareil.

$$N=\frac{F}{F_L}$$

$$N\approx\frac{110\,491}{3\,400}$$

Le quotient vaut environ 32,497. On l’arrondit à l’entier supérieur. Il faut donc **au minimum 33 luminaires** pour fournir le flux demandé.

**Vérification du minimum.** Avec 32 appareils, le flux disponible vaut 108 800 lm. Avec 33, il vaut 112 200 lm. Seul le second dépasse les 110 491 lm nécessaires. Arrondir le quotient à l’entier le plus proche aurait conduit ici à un appareil de moins.

### QA.7

> [!INDICATION]
> Sur le diagramme, monter depuis la surface de référence jusqu’à la droite qui correspond à l’usage de la salle. Reporter l’intersection sur l’axe vertical.

> [!INDICATION]
> Comparer le résultat obtenu par proportionnalité au minimum de la première méthode et au nombre d’appareils du plan.

#### Solution

À l’abscisse 40 m², la droite de 500 lx du diagramme d’estimation du DTS4 donne **environ 6 luminaires**. Par proportionnalité à la surface,

$$N_{\mathrm{graph}}=N_{\mathrm{lu}}\frac{S}{S_{\mathrm{lue}}}$$

$$N_{\mathrm{graph}}\approx6\times\frac{247{,}5}{40}$$

L’estimation donne **environ 37 luminaires**. Les **36 appareils installés** en quatre rangées de neuf dépassent le minimum de 33 obtenu par le calcul et sont proches de l’estimation graphique. **Les deux méthodes confirment la cohérence du choix.**

> [!METHODE]
> L’abaque fournit une lecture approchée, ensuite extrapolée au-delà de la plage tracée. Il serait excessif d’interpréter les décimales du produit comme un minimum exact. Avec la première méthode, les 36 luminaires installés donnent un éclairement estimé à $36\times3\,400\times1{,}12/247{,}5$, soit environ 554 lx.

## Partie B — Comment optimiser la consommation électrique de l’éclairage de la piscine ?

On établit d’abord la consommation de référence de chaque zone. On étudie ensuite deux leviers d’économie, la durée d’allumage de la halle et le nombre d’appareils en service au-dessus du bassin sportif.

**Rappel de cours.** À puissance constante, l’énergie est le produit de la puissance par le temps de fonctionnement. Des kilowatts multipliés par des heures donnent des kilowattheures. Lorsque les zones ont des horaires différents, calculer l’énergie de chacune avant de faire la somme.

### QB.1

> [!INDICATION]
> Calculer les heures d’ouverture jour par jour. Séparer ensuite les locaux qui suivent ces horaires de ceux qui ont une durée propre dans le DTS5.

> [!INDICATION]
> Pour chaque ligne, calculer d’abord la puissance de tous les appareils de la zone. Convertir en kilowatts avant de multiplier par la durée.

#### Solution

D’après les horaires du DTS5, la durée hebdomadaire d’ouverture est

$$t_{\mathrm{ouv}}=(10+11+10+13+10+9+9)\ \mathrm h$$

$$\boxed{t_{\mathrm{ouv}}=72\ \mathrm h}$$

Pour $n$ luminaires de puissance unitaire $P_u$ en watts, utilisés pendant $t$ heures par semaine, on calcule la puissance installée en W puis l’énergie hebdomadaire en kWh.

$$P=nP_u$$

$$E_{\mathrm{hebdo}}=\frac{Pt}{1\,000}$$

| Zone du DRS2 | Nombre × puissance unitaire (W) | Puissance (W) | Durée (h) | Énergie (kWh/semaine) |
|---|---:|---:|---:|---:|
| Accueil | 19 × 31 | 589 | 72 | 42,408 |
| Halle des bassins | 100 × 410 | 41 000 | 72 | 2 952 |
| Cafétéria | 13 × 17 | 221 | 72 | 15,912 |
| Sanitaires, douches et vestiaires | 120 × 22 | 2 640 | 72 | 190,08 |
| Vestiaires et douches des scolaires | 60 × 22 | 1 320 | 10 | 13,2 |
| Zones techniques | 200 × 48 | 9 600 | 42 | 403,2 |
| Bureaux | 25 × 23 | 575 | 35 | 20,125 |
| Salle polyvalente | 36 × 25 | 900 | 4 | 3,6 |
| Salle de musculation | 16 × 22 | 352 | 14 | 4,928 |
| **Total** | | **57 197** | | **3 645,453** |

Au centième, les cases à compléter pour l’accueil, la cafétéria et la musculation valent respectivement **42,41 kWh**, **15,91 kWh** et **4,93 kWh**. La consommation théorique totale est de **3 645,45 kWh par semaine**.

**Exemple de calcul sur la salle de musculation.** Les 16 luminaires de 22 W totalisent 352 W, soit 0,352 kW. En 14 h, l’énergie consommée est $0{,}352\times14$ kWh, soit 4,928 kWh.

> [!PIEGE]
> Appliquer les heures d’ouverture à la puissance totale supposerait que tous les appareils fonctionnent pendant toute cette durée. La salle polyvalente, par exemple, n’est éclairée que 4 h dans la semaine type.

### QB.2

> [!INDICATION]
> Repérer le nombre de semaines d’utilisation indiqué dans la question. Appliquer ce facteur à chaque énergie hebdomadaire, puis additionner les lignes.

#### Solution

Pour 48 semaines d’utilisation, l’énergie annuelle d’une zone est

$$E_{\mathrm{an}}=48E_{\mathrm{hebdo}}$$

La halle consomme ainsi $48\times2\,952$, soit 141 696 kWh par an. En conservant les valeurs annuelles préremplies du DRS2, on obtient le bilan suivant.

| Zone | Énergie annuelle (kWh) |
|---|---:|
| Accueil | 2 035,7 |
| Halle des bassins | **141 696** |
| Cafétéria | 763,7 |
| Sanitaires, douches et vestiaires | **9 123,8** |
| Vestiaires et douches des scolaires | 633,6 |
| Zones techniques | **19 353,6** |
| Bureaux | 965,8 |
| Salle polyvalente | **172,8** |
| Salle de musculation | 236,6 |
| **Total du DRS2** | **174 981,6** |

La multiplication de la somme hebdomadaire non arrondie par 48 donne 174 981,744 kWh. Dans les deux cas, l’éclairage représente **environ 175 MWh par an**.

**Ordre de grandeur.** La halle représente à elle seule environ 81 % de la consommation théorique de l’éclairage. Ce résultat explique pourquoi la question suivante porte sur ses horaires d’allumage. Il se retrouve en divisant la consommation annuelle de la halle par la dernière case du DRS2.

### QB.3

> [!INDICATION]
> Choisir dans le DTS6 la simulation correspondant à la météo et au mois demandés. Repérer les deux intervalles dans lesquels l’éclairement naturel franchit le seuil.

> [!INDICATION]
> Pour assurer l’éclairement sur un créneau entier, le compter si une de ses extrémités est sous le seuil. Refaire le bilan sur la plage étendue chaque jour de la semaine.

#### Solution

Par temps clair en mars, le DTS6 donne 486 lx à 8 h, puis 1 738 lx à 9 h. L’éclairement naturel est encore de 712 lx à 18 h et tombe à 0 lx à 19 h. Pour estimer la durée d’allumage sur la plage de 7 h à 20 h, on compte les créneaux horaires entiers qui peuvent passer sous 500 lx, **de 7 h à 9 h et de 18 h à 20 h**, soit 4 h par jour.

Pour sept jours de ce type, la puissance de 41 kW de la halle conduit à la consommation suivante.

$$E_{\text{gérée}}=P_{\mathrm{halle}}\,t_{\mathrm{jour}}\,n_{\mathrm{jours}}$$

$$E_{\text{gérée}}=41\times4\times7\ \mathrm{kWh}$$

La consommation estimée est de **1 148 kWh par semaine**, contre 2 952 kWh pour les 72 h de la semaine théorique du DRS2. L’écart relatif à cette référence vaut

$$g=\frac{E_{\text{théorique}}-E_{\text{gérée}}}{E_{\text{théorique}}}$$

$$g=\frac{2\,952-1\,148}{2\,952}$$

La consommation estimée est **inférieure de 1 804 kWh, soit 61,1 %**, à la référence du DRS2. Sur la même plage étendue de 7 h à 20 h pendant sept jours, un éclairage permanent consommerait $41\times13\times7$, soit 3 731 kWh. Sur cette base commune, commander l’éclairage selon l’apport naturel économise **environ 69,2 %**.

**Ce que permet la simulation.** Le DTS6 n’indique pas l’instant précis des franchissements du seuil. Les quatre heures correspondent à une commande par créneaux entiers. Une commande réglée à la minute nécessiterait des données plus fines.

### QB.4

> [!INDICATION]
> Dans le DTS2, relever les minima pour chaque classe. Vérifier pour chaque configuration du DTS7 que l’éclairement moyen et l’uniformité conviennent simultanément.

> [!INDICATION]
> Distinguer les luminaires du bassin sportif de ceux de la halle entière. Repérer sur le synoptique ce que permet la commande séparée.

#### Solution

Le DTS2 fixe des minima d’éclairement moyen et d’uniformité, celle-ci étant définie par $u=E_{\min}/E_{\mathrm{moy}}$. On compare les valeurs du DTS7 à ces deux minima.

| Appareils allumés | $E_{\mathrm{moy}}$ | $u$ | Classe atteinte sur ces critères | Activités |
|---|---:|---:|---|---|
| 48 | 532 lx | 0,85 | **I** (500 lx et 0,70) | Compétition nationale ou internationale, entraînement de très haut niveau |
| 24 | 327 lx | 0,64 | **II** (300 lx et 0,60) | Compétition régionale ou locale, entraînement de haut niveau |

Avec 24 luminaires, les minima de la classe III (200 lx et 0,50) sont aussi dépassés pour une activité de loisir comme l’aquagym. Le DTS2 demande en outre un indice de rendu des couleurs d’au moins 80 en classe I et 60 en classes II et III. Le DTS7 ne le précise pas pour le bassin sportif.

Les deux circuits de 24 appareils se commandent séparément, par horloge ou manuellement. **Un seul circuit atteint les seuils d’éclairement et d’uniformité des classes II et III** et divise par deux la puissance d’éclairage du bassin à luminaires identiques. Les deux circuits permettent d’atteindre les seuils d’éclairement et d’uniformité de la classe I.

**Rappel de cours.** L’éclairement moyen renseigne sur le niveau global et l’uniformité sur les zones les moins éclairées. Un rapport proche de 1 traduit une faible différence entre le minimum et la moyenne. Ici, le mode à 24 appareils échoue aux deux critères de la classe I. Le rendu des couleurs indiqué dans le DTS4 concerne la salle polyvalente.

## Partie C — Comment vérifier le dimensionnement énergétique du système de la géothermie ?

Le système géothermique comprend un circuit de prélèvement dans la nappe et un circuit de chauffage. La pompe à chaleur transfère une partie de l’énergie de la nappe à l’eau du circuit de chauffage. Une chaudière à gaz assure l’appoint.

**Rappel de cours.** Le rendement de la pompe de relevage compare sa puissance hydraulique à sa puissance électrique. Le coefficient de performance de l’installation rapporte la chaleur livrée à l’électricité consommée. Il peut dépasser 1 grâce à la chaleur prélevée dans la nappe.

### QC.1

> [!INDICATION]
> Sur le DTS9, suivre l’eau qui reçoit la chaleur du condenseur. Identifier le débit de cette boucle et le sens de variation de sa température.

> [!INDICATION]
> Regarder l’unité de la chaleur massique du DTS8 avant de changer l’unité du débit.

#### Solution

Au condenseur de la pompe à chaleur géothermique, l’eau revient à 37 °C et repart à 45 °C. Elle gagne 8 K pour un débit de 90 m³/h (DTS9). La chaleur massique de l’eau étant donnée en Wh/(kg·K), le débit horaire du condenseur convient directement dans la formule du DTS8.

$$P_{\mathrm{th}}=\rho\,q_{VC}\,C_{\mathrm{eau}}\,\Delta\theta_{\mathrm{cond}}$$

$$P_{\mathrm{th}}=1\,000\times90\times1{,}16\times(45-37)\ \mathrm W$$

$$\boxed{P_{\mathrm{th}}=835{,}2\ \mathrm{kW}}$$

**Vérification par les unités.** La masse d’eau chauffée en une heure est de 90 000 kg. Chaque kilogramme reçoit $1{,}16\times8$ Wh, soit 9,28 Wh. L’eau reçoit donc 835 200 Wh en une heure, ce qui correspond à une puissance de 835 200 W.

### QC.2

> [!INDICATION]
> Localiser le forage sur le schéma. Lire cette fois le débit prélevé dans la nappe et l’unité attendue par la formule hydraulique.

> [!INDICATION]
> Dans la définition du rendement, placer la puissance utile au numérateur. Laquelle des deux puissances doit être la plus grande ?

#### Solution

La pompe de relevage prélève 114 m³/h dans la nappe, soit $114/3\,600$ m³/s. En prenant pour hauteur manométrique les 80 m du forage, la puissance hydraulique utile est

$$P_{\mathrm{hyd}}=\rho gHQ$$

$$P_{\mathrm{hyd}}=1\,000\times9{,}81\times80\times\frac{114}{3\,600}\ \mathrm W$$

$$\boxed{P_{\mathrm{hyd}}=24{,}852\ \mathrm{kW}}$$

Le rendement vaut $\eta=P_{\mathrm{hyd}}/P_a$. La puissance électrique absorbée par la pompe est donc

$$P_a=\frac{P_{\mathrm{hyd}}}{\eta}$$

$$P_a=\frac{24{,}852}{0{,}85}\ \mathrm{kW}$$

$$\boxed{P_a\approx29{,}24\ \mathrm{kW}}$$

> [!PIEGE]
> La formule hydraulique utilise les secondes. Conserver le débit en mètres cubes par heure multiplierait la puissance par 3 600. Le contrôle du rendement est indépendant de cette conversion. La pompe absorbe environ 29,24 kW et en transmet 24,85 à l’eau, soit près de 4,39 kW de pertes.

### QC.3

> [!INDICATION]
> Délimiter le système étudié par le DTS8. Au dénominateur, quelles machines consomment de l’électricité pour produire la chaleur mesurée au condenseur ?

> [!INDICATION]
> Vérifier que toutes les puissances sont exprimées en kilowatts avant de calculer le rapport.

#### Solution

Le compresseur absorbe 178 kW. En assimilant la puissance des auxiliaires à celle de la pompe de relevage, on obtient le coefficient de performance instantané de la pompe à chaleur (PAC).

$$\mathrm{COP}_{\mathrm{inst}}=\frac{P_{\mathrm{th}}}{P_{\mathrm{acomp}}+P_{\mathrm{aux}}}$$

$$\mathrm{COP}_{\mathrm{inst}}\approx\frac{835{,}2}{178+29{,}24}$$

$$\boxed{\mathrm{COP}_{\mathrm{inst}}\approx4{,}03}$$

La ligne des bassins du DRS3 donne 2 848 MWh thermiques pour 712 MWh électriques. Ce rapport confirme l’emploi d’**un COP de 4** pour le bilan énergétique.

> [!METHODE]
> La pompe de relevage figure au bilan par la puissance électrique qu’elle consomme. Ajouter encore sa puissance hydraulique compterait deux fois une partie de l’énergie. Un COP voisin de 4 signifie qu’à ce régime 1 kWh d’électricité permet de livrer environ 4 kWh de chaleur.

### QC.4

> [!INDICATION]
> Utiliser la ligne déjà renseignée pour retrouver la valeur du COP adoptée dans le DRS3. Appliquer la même convention aux deux autres usages.

#### Solution

Pour chaque usage du DRS3, on multiplie l’énergie électrique consommée par la PAC par le COP arrondi à 4.

$$E_{\mathrm{PAC,th}}=\mathrm{COP}\times E_{\text{PAC,élec}}$$

| Utilisation | Électricité consommée (MWh) | Chaleur fournie par la PAC (MWh) |
|---|---:|---:|
| Chauffage de l’eau des bassins | 712 | 2 848 |
| Chauffage de l’air | 227,3 | **909,2** |
| Eau chaude sanitaire (ECS) | 29,3 | **117,2** |
| **Total** | **968,6** | **3 874,4** |

**Hypothèse du bilan.** On applique aux énergies de l’année un coefficient constant déduit d’un point de fonctionnement. On peut contrôler le calcul en multipliant directement les 968,6 MWh électriques par ce coefficient. Il faudrait connaître les différents régimes de fonctionnement pour déterminer une performance saisonnière mesurée.

### QC.5

> [!INDICATION]
> Pour chaque usage, représenter la chaleur totale par une bande de 100 %. Attribuer une partie de la bande à la chaudière et le reste à la PAC.

> [!INDICATION]
> Exprimer le rapport entre les deux parts. Vérifier si ce rapport est le même pour l’air et pour l’eau chaude sanitaire.

#### Solution

Pour une part $f$ de la chaleur totale fournie par la chaudière, la PAC fournit la fraction $1-f$. Les énergies à inscrire au DRS3 vérifient

$$E_{\text{chaudière}}=\frac{f}{1-f}E_{\mathrm{PAC,th}}$$

$$E_{\mathrm{total}}=E_{\mathrm{PAC,th}}+E_{\text{chaudière}}$$

Pour l’air, la part de la chaudière est de 10 % du total, soit un neuvième de l’apport de la PAC. On obtient $909{,}2/9$, soit environ 101,0 MWh. Pour l’ECS, les deux sources fournissent chacune 50 %. La ligne des bassins utilise les 316 MWh déjà indiqués.

| Usage | Chaleur de la PAC (MWh) | Chaleur de la chaudière (MWh) | Total thermique (MWh) |
|---|---:|---:|---:|
| Eau des bassins | 2 848 | 316 | **3 164** |
| Air | 909,2 | **101,0** | **1 010,2** |
| ECS | 117,2 | **117,2** | **234,4** |
| **Total** | **3 874,4** | **534,2** | **4 408,6** |

> [!PIEGE]
> Prendre 10 % de 909,2 MWh donnerait 90,92 MWh. Or la PAC fournit déjà 90 % de la chaleur nécessaire au chauffage de l’air. Les 10 % de la chaudière se calculent sur le besoin total. On le vérifie en calculant 10 % de 1 010,2 MWh.

### QC.6

> [!INDICATION]
> Additionner les énergies thermiques par colonne sur les trois usages. Repérer celle qui mesure tout le service rendu et celle qui mesure la contribution recherchée.

> [!INDICATION]
> Le chauffage des bassins et l’eau chaude sanitaire ont-ils le même poids dans le bilan annuel ?

#### Solution

La couverture des besoins se calcule sur les trois usages du DRS3, en rapportant la chaleur fournie par la PAC à celle livrée par les deux systèmes.

$$p_{\mathrm{PAC}}=\frac{\sum E_{\mathrm{PAC,th}}}{\sum E_{\mathrm{total}}}$$

$$p_{\mathrm{PAC}}=\frac{2\,848+909{,}2+117{,}2}{3\,164+1\,010{,}2+234{,}4}$$

$$\boxed{p_{\mathrm{PAC}}\approx87{,}9\,\%}$$

**La PAC assure environ 88 % du chauffage et de la production d’ECS.** Le minimum de 80 % est dépassé d’environ 7,9 points. La chaudière à gaz fournit les 12,1 % restants.

> [!METHODE]
> Une moyenne simple des trois pourcentages donnerait le même poids à l’ECS et au chauffage des bassins. Or ce dernier demande plus de treize fois la chaleur nécessaire à l’ECS. Le rapport des sommes tient compte de cet écart et explique pourquoi le résultat global est proche de 90 %.

## Bilan

**Pour vérifier une exigence**, identifier la grandeur demandée, convertir l’unité puis écrire la comparaison. À Balsan’éo, le débit de 22 222 L/s doit appartenir à un intervalle, tandis que la vitesse de 5,53 m/s doit rester sous un plafond. Citer uniquement les deux résultats ne permettrait pas de conclure.

**Pour retrouver un total à partir d’une part**, déterminer ce que représentent 100 %. Les parois comptent pour 67 % des pertes finales de la halle. La PAC fournit 90 % de la chaleur nécessaire au chauffage et 50 % de celle destinée à l’ECS. Ces trois situations utilisent le même raisonnement de proportionnalité.

**Pour dimensionner et contrôler**, distinguer la valeur calculée de l’estimation graphique. Le calcul impose 33 luminaires au minimum, l’abaque en suggère environ 37 et le plan en comporte 36. Pour un volume de rétention, vérifier séparément la capacité disponible et le temps nécessaire pour vider le volume effectivement reçu.

**Pour dresser un bilan énergétique**, préciser la durée et les équipements étudiés. L’écart de 61 % compare la consommation du scénario de mars à la référence du DRS2. Les 88 % décrivent la part annuelle de chaleur fournie par la PAC pour trois usages réunis. On retrouve cette part en additionnant les énergies utiles avant de calculer le pourcentage.

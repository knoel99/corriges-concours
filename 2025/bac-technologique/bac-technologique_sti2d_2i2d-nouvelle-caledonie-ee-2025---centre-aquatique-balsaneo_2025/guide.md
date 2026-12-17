# Bac technologique STI2D — 2I2D Nouvelle-Calédonie EE 2025 - Centre Aquatique Balsan’éo 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/4af48bf0198f3a98df657c2c0b40293c8b339c14#diff-2026875d4c9352f11dcf52c6d689b34be5526e2060fc79c38a27a6e7c1b98fea) |

## Présentation du sujet

L’épreuve de 4 heures étudie le centre aquatique Balsan’éo de Châteauroux, dans l’Indre. La partie commune vaut 12 points (2 h 30 indicatives) et la partie spécifique Énergies et environnement 8 points (1 h 30 indicative). Elles se traitent dans l’ordre choisi, sur des copies séparées. Tous les documents réponses sont à rendre.

- Dans la partie commune, on met en relation des choix de conception et des exigences de haute qualité environnementale (HQE). On vérifie successivement le profil des cibles, les déperditions et apports solaires de la halle, la rétention de pluie, les débits de la centrale de traitement de l’air et la consommation d’eau.
- Dans la partie spécifique, on dimensionne les luminaires par un bilan de flux et par un abaque. On étudie ensuite les économies liées à la commande de l’éclairage et la part des besoins thermiques couverte par la géothermie.

Le devoir alterne des applications directes et des comparaisons à des seuils. Les bilans courts de volume, de débit et de puissance donnent des résultats réutilisables dans la question suivante. Le diagramme DT2 peut rester ouvert pendant la partie commune. Pour chaque conformité, relever l’exigence, faire le calcul dans l’unité du seuil et écrire la conclusion avec le sens de l’inégalité. Les valeurs de la partie spécifique se répartissent entre le plan de la salle, les abaques et les fiches techniques.

## Partie commune · 12 points

## Partie 1 — Pourquoi le centre aquatique est labellisé bâtiment Haute Qualité Environnementale (HQE) ?

Le DT1 donne les objectifs de la démarche HQE et le niveau atteint par chaque cible. Le DT2 traduit certains objectifs en exigences que l’on peut vérifier sur le projet.

### Q1.1

> [!INDICATION]
> Associer à chaque pilier un effet différent des choix de conception ou d’exploitation du centre aquatique.

#### Solution

Le DT1 décrit une démarche qui fixe des objectifs, décline les choix de conception en cibles et en mesure les résultats. Elle répond aux trois piliers du développement durable.

- **Environnemental** — La maîtrise des consommations d’eau et d’énergie et la collecte des eaux pluviales limitent les impacts du bâtiment sur son cycle de vie.
- **Social** — Le confort hygrothermique et acoustique et la qualité sanitaire de l’air et de l’eau améliorent les conditions d’accueil des usagers et de travail du personnel.
- **Économique** — La baisse des consommations d’eau et d’énergie et la pérennité des équipements réduisent les charges d’exploitation et d’entretien.

> [!METHODE]
> Pour expliquer un objectif environnemental, nommer une action et son effet. Une même action, comme réduire la consommation d’eau, peut avoir un effet sur le prélèvement de la ressource et sur les charges d’exploitation.

### Q1.2

> [!INDICATION]
> Dans le profil du DT1, regarder où s’arrête la barre de chaque cible.

> [!INDICATION]
> Dans le DT2, relever l’exigence associée au nombre de cibles performantes ou très performantes. La convertir en un nombre minimal de cibles avec le total du DT1.

#### Solution

Le DT1 donne le profil suivant.

| Niveau atteint | Cibles | Nombre |
|---|---|---:|
| Performant | 7 — Maintenance et pérennité des performances environnementales. 9 — Confort acoustique. 12 — Qualité sanitaire des espaces. 13 — Qualité sanitaire de l’air. | 4 |
| Très performant | 4 — Gestion de l’énergie. 5 — Gestion de l’eau. 8 — Confort hygrothermique. 14 — Qualité sanitaire de l’eau. | 4 |

$$
\frac{4+4}{14} \approx 57{,}1\,\%
$$

Huit cibles atteignent l’un de ces deux niveaux, alors que l’exigence 1.1 du DT2 en impose au moins sept sur quatorze (50 %). **L’exigence est satisfaite.**

> [!PIEGE]
> Attribuer à chaque cible le niveau où sa barre se termine. Pour le seuil de l’exigence, compter chaque cible une seule fois, même si sa barre traverse les niveaux précédents.

## Partie 2 — Comment répondre à la performance de l’objectif HQE sur la gestion de l’énergie ?

Une résistance thermique surfacique mesure l’opposition d’une paroi au transfert de chaleur. Son inverse $U$ donne le flux thermique pour 1 m² et 1 K d’écart. En multipliant par la surface, on obtient la déperdition de la paroi par kelvin. La puissance perdue en situation réelle s’obtient ensuite en appliquant l’écart de température à l’ensemble des déperditions.

### Q2.1

> [!INDICATION]
> Dans le tableau 1, choisir la formule en fonction de la case vide. Un coefficient surfacique s’obtient par inversion et une déperdition par multiplication.

> [!INDICATION]
> Pour la somme, sélectionner les valeurs en W·K⁻¹. Les surfaces ont déjà été prises en compte dans ces valeurs.

#### Solution

Pour chaque paroi, le coefficient surfacique vaut $U=1/R_t$ et la déperdition par kelvin vaut $D=US$. Les coefficients $U$ sont arrondis au centième, comme dans le DR1.

On obtient $U_{11}\approx 1{,}41\ \mathrm{W\cdot m^{-2}\cdot K^{-1}}$ en prenant l’inverse de $0{,}71$. Pour la toiture A, l’inverse de $6{,}25$ donne $U_A=0{,}16\ \mathrm{W\cdot m^{-2}\cdot K^{-1}}$.

| Repère du DR1 | $S$ (m²) | $R_t$ (m²·K·W⁻¹) | $U$ (W·m⁻²·K⁻¹) | $D$ (W·K⁻¹) |
|---|---:|---:|---:|---:|
| 1 | 1 620 | 7,69 | 0,13 | 210,6 |
| 2 | 420 | 4,34 | 0,23 | 96,6 |
| 10 | 609 | 0,66 | 1,52 | **925,68** |
| 11 | 152 | 0,71 | **1,41** | 214,3 |
| 12 | 178 | 0,59 | 1,69 | 300,8 |
| 14 | 193 | 0,62 | 1,61 | 310,7 |
| A | 3 105 | 6,25 | **0,16** | 496,8 |
| B | 1 829 | 7,14 | 0,14 | **256,06** |
| C | 4 375 | 3,57 | 0,28 | 1 225 |
| D | 412 | 7,14 | 0,14 | 57,7 |
| **Total** | | | | **4 094,24** |

Le total est la somme des déperditions de la dernière colonne. En recalculant tous les produits $US$ avec les coefficients du tableau et en gardant deux décimales, on trouve $4\,094{,}29\ \mathrm{W\cdot K^{-1}}$. La déperdition des parois est d’environ **4 094 W·K⁻¹** avec les deux conventions.

À la ligne 10, les unités du produit de $1{,}52\ \mathrm{W\cdot m^{-2}\cdot K^{-1}}$ par $609\ \mathrm{m^2}$ se simplifient en W·K⁻¹.

> [!METHODE]
> Quand le tableau contient des valeurs déjà arrondies, conserver une précision cohérente avec ses colonnes. Garder davantage de décimales pour la somme peut expliquer un écart de quelques centièmes entre deux présentations du total.

### Q2.2

> [!INDICATION]
> Repérer dans la description des parois les lignes qui appartiennent à chaque groupe du tableau 2.

> [!INDICATION]
> Diviser la déperdition de chaque groupe par la somme des déperditions des seules parois.

#### Solution

Les toitures regroupent les lignes A et B. Les planchers regroupent les lignes C et D. Avec les produits $US$ au centième, la part de chaque élément vaut $100D_{\text{élément}}/D_{\text{totpar}}$.

| Parois | Déperdition (W·K⁻¹) | Part (%) |
|---|---:|---:|
| Façades | 307,2 | 7,50 |
| Menuiseries | 1 751,55 | 42,78 |
| Toitures | **752,86** | **18,39** |
| Planchers | **1 282,68** | **31,33** |

Les deux postes les plus déperditifs sont **les menuiseries et les planchers**, qui représentent ensemble 74,11 % du total. Les menuiseries ont les coefficients $U$ les plus élevés. Le plancher sur rez-de-chaussée a une surface de 4 375 m², ce qui explique sa forte contribution malgré un coefficient $U$ de seulement $0{,}28\ \mathrm{W\cdot m^{-2}\cdot K^{-1}}$.

> [!METHODE]
> Pour expliquer un classement, examiner les deux facteurs du produit $US$. Une grande surface peut rendre importante la contribution d’une paroi dont le coefficient de transfert est faible.

### Q2.3

> [!INDICATION]
> Préciser à quel total s’applique le pourcentage de ventilation.

> [!INDICATION]
> Substituer l’expression de la ventilation dans le bilan, puis isoler le terme connu qui représente les parois.

#### Solution

La ventilation représente $0{,}33D_{\text{totfin}}$. La part due aux parois est donc $0{,}67D_{\text{totfin}}$.

$$
D_{\text{totfin}}=\frac{D_{\text{totpar}}}{1-0{,}33}
$$

$$
\boxed{D_{\text{totfin}}\approx 6{,}11\times10^3\ \mathrm{W\cdot K^{-1}}}
$$

> [!PIEGE]
> Le calcul inverse part d’un pourcentage appliqué à la valeur finale. Multiplier la valeur des parois par 1,33 reviendrait à appliquer les 33 % à une autre base.

### Q2.4

> [!INDICATION]
> Repérer la ligne « température moyenne » et la colonne « janvier » du DT5, puis former l’écart avec la consigne de la halle.

#### Solution

La température extérieure moyenne en janvier est de 4,1 °C (DT5). Avec une consigne de 28 °C, l’écart vaut $\Delta T=23{,}9\ \mathrm{K}$. On utilise la valeur imposée de $6\,110\ \mathrm{W\cdot K^{-1}}$.

$$
P_{\text{tp}}=D_{\text{totfin}}\Delta T
$$

$$
P_{\text{tp}}=6\,110\times23{,}9\ \mathrm{W}
$$

$$
\boxed{P_{\text{tp}}\approx146\ \mathrm{kW}}
$$

> [!METHODE]
> Un écart d’un degré Celsius vaut un kelvin. On peut donc soustraire les deux températures données en degrés Celsius et utiliser l’écart obtenu dans un produit avec des W·K⁻¹.

### Q2.5

> [!INDICATION]
> Repérer le département de Châteauroux sur la carte du DT5 et lire, dans sa zone, les valeurs de la colonne de janvier.

> [!INDICATION]
> Pour chaque orientation, associer la valeur du tableau d’irradiation à la bonne surface de vitrage.

#### Solution

Châteauroux, dans l’Indre, est en zone H2 sur le DT5. Pour chaque orientation, on applique $A_{\text{sth}}=I_s S$ à la surface vitrée et à l’irradiation de janvier.

| Orientation | $S$ (m²) | $I_s$ (W·m⁻²) | Calcul | $A_{\text{sth}}$ (W) |
|---|---:|---:|---|---:|
| Verticale sud | 292 | 84,5 | $292\times84{,}5$ | 24 674 |
| Verticale est | 208 | 37 | $208\times37$ | 7 696 |
| Verticale nord | 274 | 21,8 | $274\times21{,}8$ | 5 973,2 |
| Verticale ouest | 263 | 37,8 | $263\times37{,}8$ | **9 941,4** |
| Horizontale | 193 | 57,7 | $193\times57{,}7$ | **11 136,1** |
| **Total** | | | | **59 420,7** |

> [!PIEGE]
> Le DT5 donne une surface brute, une surface opaque et une surface vitrée. Le modèle des apports solaires demandé ici emploie la surface vitrée.

### Q2.6

> [!INDICATION]
> Exprimer les deux puissances dans la même unité. Comparer leur quotient au minimum indiqué par l’exigence 1.2.

#### Solution

En prenant $A_{\text{sthtot}}$ et $P_{\text{tp}}$ dans la même unité, on obtient la part solaire $\tau_{\text{s}}$.

$$
\tau_{\text{s}}=\frac{A_{\text{sthtot}}}{P_{\text{tp}}}
$$

$$
\boxed{\tau_{\text{s}}\approx 40{,}7\,\%}
$$

L’exigence 1.2 du DT2 demande au moins un tiers de la puissance de chauffage, soit environ 33,3 %. **Les apports solaires de janvier sont suffisants au regard de ce critère.**

> [!METHODE]
> Le bilan de janvier utilise deux puissances moyennes. Leur rapport est sans unité. Une conversion en énergie n’est utile que si on cherche une quantité échangée pendant une durée donnée.

## Partie 3 — Comment répondre à la performance de l’objectif HQE sur la gestion de l’eau ?

La pluie tombée sur la zone n’alimente les bassins qu’à hauteur de la part ruisselée. Une fois ce volume calculé, la capacité de stockage et le temps d’évacuation se vérifient séparément.

### Q3.1

> [!INDICATION]
> Isoler le volume recueilli dans la formule du coefficient de ruissellement. Utiliser le coefficient sous forme décimale.

#### Solution

$$
V_a=C_r V_p
$$

$$
V_a=0{,}82\times369\ \mathrm{m^3}
$$

$$
\boxed{V_a=302{,}58\ \mathrm{m^3}}
$$

### Q3.2

> [!INDICATION]
> Exprimer le débit dans une unité compatible avec les mètres cubes du volume et les heures demandées pour la durée.

#### Solution

Le débit de fuite de 4 L·s⁻¹ vaut $14{,}4\ \mathrm{m^3\cdot h^{-1}}$. À débit constant, le temps de vidange est le quotient du volume à évacuer par ce débit.

$$
t_v=\frac{V_a}{D_f}
$$

$$
\boxed{t_v\approx21{,}0\ \mathrm{h}}
$$

Pour la conversion, 4 L·s⁻¹ correspondent à $0{,}004\ \mathrm{m^3\cdot s^{-1}}$. On multiplie ensuite par 3 600 secondes par heure.

> [!PIEGE]
> Si l’on conserve le débit en m³·s⁻¹, le premier résultat est en secondes. Convertir ensuite la durée pour la comparer au délai de l’exigence.

### Q3.3

> [!INDICATION]
> Sur le DT7, relever les trois dimensions utiles de chacun des bassins grisés et additionner leurs capacités.

> [!INDICATION]
> Comparer d’une part les volumes et d’autre part la durée de Q3.2 au délai du DT2.

#### Solution

On additionne les volumes utiles des trois bassins du DT7. Chaque volume se calcule en multipliant la longueur, la largeur et la hauteur utile.

$$
V_{\text{b1}}=(76\times3\times0{,}75+100\times1\times0{,}72+76\times3\times0{,}69)\ \mathrm{m^3}
$$

$$
\boxed{V_{\text{b1}}=400{,}32\ \mathrm{m^3}}
$$

La capacité dépasse les 302,58 m³ à stocker et la vidange de ce volume prend environ 21 h, soit moins de 24 h. **Les deux critères de l’exigence 1.3 du DT2 sont satisfaits.**

Les capacités des trois ouvrages, dans l’ordre de haut en bas du DT7, sont 171 m³, 72 m³ et 157,32 m³. Ensemble, ils offrent 97,74 m³ de marge par rapport au volume de la crue étudiée. Le temps comparé au seuil du DT2 est celui de la vidange de ce volume de crue.

## Partie 4 — Comment répondre à la performance de l’objectif HQE sur les conforts hygrothermique et acoustique du centre aquatique ?

La centrale de traitement de l’air (CTA) renouvelle l’air par deux réseaux et l’échangeur transfère de la chaleur entre les flux. Dans chaque réseau, la conservation du débit à une bifurcation permet de retrouver le débit du tronc. La section disponible détermine ensuite la vitesse de l’air.

### Q4.1

> [!INDICATION]
> Placer le couple température–humidité sur le diagramme du DT8 et lire le nom de la zone qui le contient.

#### Solution

Le point de coordonnées 26 °C et 70 % d’humidité relative appartient, sur le DT8, à la **zone de confort commune aux baigneurs secs et mouillés**. Le réglage permet aussi de limiter l’évaporation et le refroidissement des baigneurs mouillés par rapport à un air plus sec.

L’humidité relative est portée en ordonnée et la température résultante sèche en abscisse. Le DT8 précise aussi qu’un air plus sec limite les problèmes d’humidité de l’enveloppe du bâtiment.

### Q4.2

> [!INDICATION]
> Suivre les flèches à partir des locaux pour l’extraction, puis à partir de l’échangeur pour l’insufflation.

> [!INDICATION]
> Pour chaque tronc, relever uniquement les valeurs sur les branches qui lui sont raccordées.

#### Solution

Au DR3, les trois flèches du réseau du haut sont dirigées vers l’échangeur. Les deux branches du bas distribuent l’air neuf vers l’intérieur. Le débit du tronc est la somme des débits de ses branches.

| Case à compléter dans le DR3 | Flux | Calcul (m³·h⁻¹) | Débit (m³·h⁻¹) |
|---|---|---|---:|
| Haute | Air vicié extrait | $30\,000+36\,000+14\,000$ | **80 000** |
| Basse | Air neuf insufflé | $32\,000+48\,000$ | **80 000** |

> [!METHODE]
> Faire un bilan par réseau. Le débit total extrait et le débit total insufflé décrivent la même circulation de renouvellement du point de vue des locaux lorsque la CTA est équilibrée.

### Q4.3

> [!INDICATION]
> Lire l’unité du débit minimal et maximal au DT2 avant de comparer les valeurs de Q4.2 avec ces deux bornes.

#### Solution

Pour chacun des deux flux, on convertit les mètres cubes en litres et les heures en secondes.

$$
Q=\frac{80\,000\times1\,000}{3\,600}\ \mathrm{L\cdot s^{-1}}
$$

On obtient environ **22 222 L·s⁻¹** dans chaque sens. Cette valeur appartient à l’intervalle de 20 000 à 25 000 L·s⁻¹ de l’exigence 1.6.2 du DT2. **Les débits sont conformes.**

Une autre méthode consiste à convertir les bornes. L’intervalle 20 000–25 000 L·s⁻¹ devient 72 000–90 000 m³·h⁻¹ en multipliant chaque borne par $3\,600/1\,000$. Le débit du DR3 est bien compris entre ces bornes.

### Q4.4

> [!INDICATION]
> Calculer le débit en m³·s⁻¹ dans une seule gaine, puis l’aire de sa section circulaire.

> [!INDICATION]
> Dans $Q=SV$, isoler la vitesse et comparer sa valeur au maximum du DT2.

#### Solution

Le débit total se répartit entre huit gaines. Le débit dans une gaine vaut donc **10 000 m³·h⁻¹**, soit environ $2{,}78\ \mathrm{m^3\cdot s^{-1}}$. Avec un diamètre $d$ de 0,80 m, la section $S$ vaut environ $0{,}503\ \mathrm{m^2}$.

$$
S=\frac{\pi d^2}{4}
$$

$$
V=\frac{Q_{\text{gaine}}}{S}
$$

$$
\boxed{V\approx5{,}53\ \mathrm{m\cdot s^{-1}}}
$$

La vitesse est inférieure à 6 m·s⁻¹. **L’exigence 1.6.1 du DT2 est satisfaite.**

> [!PIEGE]
> Les 800 mm désignent le diamètre de la gaine. En utilisant la formule de l’aire avec le rayon, prendre la moitié de cette valeur et convertir en mètres avant d’élever au carré.

## Partie 5 — Comment répondre à la performance de l’objectif HQE sur la qualité sanitaire de l’eau ?

Un ratio de consommation rapporte un volume à une fréquentation. Une concentration massique rapporte une masse de soluté à un volume. Faire la différence entre ces deux rapports facilite le choix des unités.

### Q5.1

> [!INDICATION]
> Ramener les volumes du DT9 et la fréquentation à la même période, puis calculer un ratio en litres par personne.

> [!INDICATION]
> Additionner les ratios avant de lire l’intervalle de classement sur l’étiquette du DR4. Vérifier aussi le seuil indiqué au DT2.

#### Solution

Pour chaque poste, on divise le volume annuel en litres par les 245 000 baigneurs. Pour un volume $V_{\text{annuel}}$ exprimé en mètres cubes, le ratio en litres par baigneur est $r=1\,000V_{\text{annuel}}/245\,000$.

| Poste | Volume annuel (m³) | Ratio (L par baigneur) |
|---|---:|---:|
| Nettoyage, lavabos et sanitaires | 2 936 | 12 |
| Évaporation | 3 221 | 13,15 |
| Vidange | 3 190 | 13 |
| Renouvellement des bassins | 8 082 | **32,99** |
| Douches | 4 893 | **19,97** |
| Arrosage | 1 | Négligeable |
| **Total** | | **91,11** |

Le total se situe entre 80 et 100 L par baigneur. On entoure donc la **lettre C** sur l’étiquette du DR4. Le total est inférieur à 100 L par baigneur. **L’exigence 1.5.3 du DT2 est satisfaite.**

Le ratio total peut aussi être obtenu directement en divisant les 22 322 000 L consommés dans l’année hors arrosage par la fréquentation annuelle.

### Q5.2

> [!INDICATION]
> Calculer d’abord le volume renouvelé pendant la plage d’ouverture. Choisir ensuite des unités qui donnent directement des milligrammes par litre.

#### Solution

Le débit est de 526 000 L·h⁻¹ sur 12 h d’ouverture. La masse journalière de 1,5 kg vaut $1{,}5\times10^6\ \mathrm{mg}$.

$$
Q_c=\frac{m_{\text{chlore}}}{q_{\text{eau}}\,\Delta t}
$$

$$
Q_c=\frac{1{,}5\times10^6}{526\,000\times12}\ \mathrm{mg\cdot L^{-1}}
$$

$$
\boxed{Q_c\approx0{,}238\ \mathrm{mg\cdot L^{-1}}}
$$

Cette teneur dépasse le seuil de 0,2 mg·L⁻¹. **L’exigence 1.5.2 du DT2 est satisfaite.**

Sur 12 h, le volume renouvelé atteint 6 312 m³, soit 6 312 000 L. La concentration estimée est la masse de chlore consommée ramenée à ce volume sur la durée d’ouverture.

## Partie spécifique · Énergies et environnement · 8 points

## Partie A — Comment valider le nombre de luminaires dans la salle polyvalente ?

Un lux correspond à un lumen reçu par mètre carré. L’éclairement demandé sur le plan utile dépend de la géométrie et de la lumière réfléchie par le local. La première méthode prend ces effets en compte avec l’utilance. La seconde exploite l’abaque du luminaire pour un ensemble de conditions donné.

### QA.1

> [!INDICATION]
> Pour les dimensions, utiliser les cotes du plan de la salle. Pour l’éclairement, choisir la ligne du DTS1 qui correspond à l’usage de la salle.

#### Solution

Le plan de la salle (p. 22) donne **$L=22{,}5\ \mathrm{m}$** et **$\ell=11\ \mathrm{m}$**. La hauteur totale est **$h_t=2{,}2\ \mathrm{m}$**. Le DTS1 fixe l’éclairement minimal d’une salle polyvalente à **$E=500\ \mathrm{lx}$**.

### QA.2

> [!INDICATION]
> Dans le schéma du DTS3, distinguer la hauteur du plan utile de la hauteur de suspension. Le type de montage de la salle permet de fixer cette dernière.

> [!INDICATION]
> Introduire la distance sous luminaire dans le dénominateur du calcul de l’indice du local.

#### Solution

Le luminaire est encastré, donc $h'=0$. La hauteur du plan utile donnée au DRS1 est de 0,8 m.

$$
h=h_t-(h_u+h')
$$

$$
\boxed{h=1{,}4\ \mathrm{m}}
$$

$$
K=\frac{L\ell}{(L+\ell)h}
$$

$$
K=\frac{22{,}5\times11}{(22{,}5+11)\times1{,}4}
$$

$$
\boxed{K\approx 5{,}28}
$$

> [!METHODE]
> L’indice $K$ est sans unité. Le numérateur et le dénominateur s’expriment tous les deux en mètres carrés.

### QA.3

> [!INDICATION]
> Lire les trois codes dans la colonne correspondant à l’aspect des surfaces, puis retrouver leur combinaison dans le tableau propre au luminaire.

> [!INDICATION]
> Vérifier si l’indice géométrique calculé est compris dans la plage des indices tabulés.

#### Solution

Pour des surfaces claires, le DTS3 donne les codes de réflexion **7 pour le plafond, 5 pour les murs et 2 pour le plan utile**, soit 70 %, 50 % et 20 %. À la colonne 7–5–2 du tableau du RC530B, on retient la dernière ligne disponible, $K=5$, pour l’indice calculé de 5,28.

$$
\boxed{U=1{,}12}
$$

La même combinaison 7–5–2 est indiquée sur l’abaque du DTS4.

> [!METHODE]
> Pour relever un coefficient dans un tableau à double entrée, transcrire la ligne et la colonne à côté de la valeur. Ici, cela justifie le choix fait pour un indice légèrement supérieur à la dernière ligne.

### QA.4

> [!INDICATION]
> Calculer l’aire du plan utile et reprendre les coefficients du DRS1 avant d’appliquer le bilan de flux.

#### Solution

La surface de la salle vaut $S=L\ell$, soit $247{,}5\ \mathrm{m^2}$. Le facteur de maintenance $D$ vaut 1.

$$
F=\frac{ESD}{U}
$$

$$
F=\frac{500\times247{,}5\times1}{1{,}12}\ \mathrm{lm}
$$

$$
\boxed{F\approx1{,}105\times10^5\ \mathrm{lm}}
$$

Le produit $ES$ vaut 123 750 lm sur le plan utile avant application de l’utilance et du facteur de maintenance du modèle.

### QA.5

> [!INDICATION]
> Dans le DTS4, repérer la caractéristique exprimée en lumens pour un appareil complet.

#### Solution

Le DTS4 donne pour le RC530B LED34S/930 un flux lumineux initial de **3 400 lm par luminaire**.

Les deux autres caractéristiques de la fiche permettent de retrouver ce chiffre. Le produit de l’efficacité lumineuse de $136\ \mathrm{lm\cdot W^{-1}}$ par la puissance de 25 W donne bien $3\,400\ \mathrm{lm}$.

### QA.6

> [!INDICATION]
> Rapporter le flux total au flux fourni par un seul luminaire, puis choisir un entier qui satisfait le besoin minimal.

#### Solution

$$
N=\frac{F}{F_L}
$$

$$
N\approx32{,}50
$$

Pour atteindre le flux calculé, il faut arrondir à l’entier supérieur. **La méthode du flux donne 33 luminaires au minimum.**

On peut contrôler l’arrondi avec le flux total en service. Trente-deux appareils fournissent 108 800 lm, en dessous du flux requis, et 33 en fournissent 112 200.

### QA.7

> [!INDICATION]
> Sur le DTS4, monter verticalement depuis 40 m² jusqu’à la droite de l’éclairement recommandé puis lire l’ordonnée.

> [!INDICATION]
> Utiliser le rapport des surfaces pour extrapoler le relevé, puis confronter cette estimation et la valeur de Q A.6 à l’effectif installé.

#### Solution

Sur le diagramme du DTS4, à l’intersection de la verticale de 40 m² et de la droite de 500 lx, on lit **environ 6 luminaires**. L’estimation linéaire demandée donne pour la salle entière

$$
N_{\text{estimé}}\approx6\times\frac{247{,}5}{40}
$$

On obtient **environ 37 luminaires**. Les **36 appareils installés** dépassent les 33 de la première méthode et sont à environ une unité de l’estimation graphique. Ils sont donc cohérents avec les deux méthodes de dimensionnement.

L’abaque couvre les surfaces jusqu’à 100 m². Le résultat à 247,5 m² dépend donc de l’hypothèse de proportionnalité et de la précision de lecture. Un autre contrôle consiste à reprendre la première méthode avec les 36 luminaires. L’éclairement estimé sur le plan utile vaut alors environ 554 lx pour un objectif de 500 lx.

> [!METHODE]
> Distinguer l’ordre de grandeur lu sur une courbe et le nombre minimal entier issu d’un calcul de dimensionnement. Un écart d’environ un luminaire a ici le même ordre de grandeur que la précision de lecture extrapolée.

## Partie B — Comment optimiser la consommation électrique de l’éclairage de la piscine ?

La puissance électrique indique la cadence de consommation. L’énergie dépensée pour un fonctionnement à puissance constante s’obtient en multipliant cette puissance par la durée. Les horaires de présence, l’éclairement naturel et l’activité pratiquée permettent de choisir combien de temps et à quelle puissance éclairer.

### QB.1

> [!INDICATION]
> Pour les zones éclairées aux heures d’ouverture, calculer d’abord la durée de chaque journée du DTS5 et en faire la somme.

> [!INDICATION]
> Multiplier le nombre d’appareils par la puissance unitaire. Convertir ensuite le résultat en kilowatts avant de calculer l’énergie.

#### Solution

La somme des durées d’ouverture du DTS5 vaut 72 h par semaine. Pour $n$ luminaires de puissance unitaire $P_u$, on utilise $P_{\text{tot}}=nP_u$. L’énergie hebdomadaire vaut $E_{\text{hebdo}}=P_{\text{tot}}\Delta t$ si la puissance est exprimée en kilowatts et le temps en heures.

| Zone | Durée (h) | Puissance totale (W) | Énergie hebdomadaire (kWh) |
|---|---:|---:|---:|
| Accueil | 72 | 589 | 42,408 |
| Halle des bassins | 72 | 41 000 | 2 952 |
| Cafétéria | 72 | 221 | 15,912 |
| Sanitaires, douches et vestiaires | 72 | 2 640 | 190,08 |
| Vestiaires et douches des scolaires | 10 | 1 320 | 13,2 |
| Zones techniques | 42 | 9 600 | 403,2 |
| Bureaux | 35 | 575 | 20,125 |
| Salle polyvalente | 4 | 900 | 3,6 |
| Salle de musculation | 14 | 352 | 4,928 |
| **Total** | | **57 197** | **3 645,453** |

Par exemple, les sanitaires, douches et vestiaires totalisent 120 appareils de 22 W, soit 2,64 kW. Avec 72 h d’ouverture, le produit $2{,}64\times72$ donne 190,08 kWh. Dans les zones techniques, la puissance de 9,60 kW s’applique aux 42 h propres à ce poste.

### QB.2

> [!INDICATION]
> Appliquer le même facteur à toutes les consommations hebdomadaires. Garder les décimales jusqu’au total.

#### Solution

On applique $E_{\text{an}}=48E_{\text{hebdo}}$. Les résultats ci-dessous sont calculés à partir des valeurs hebdomadaires gardées sans arrondi intermédiaire.

| Zone | Énergie annuelle (kWh) |
|---|---:|
| Accueil | 2 035,584 |
| Halle des bassins | **141 696** |
| Cafétéria | 763,776 |
| Sanitaires, douches et vestiaires | **9 123,84** |
| Vestiaires et douches des scolaires | 633,6 |
| Zones techniques | **19 353,6** |
| Bureaux | 966 |
| Salle polyvalente | **172,8** |
| Salle de musculation | 236,544 |
| **Total** | **174 981,744** |

Les valeurs déjà imprimées dans le DRS2 pour l’accueil, la cafétéria, les bureaux et la salle de musculation diffèrent d’au plus 0,2 kWh des produits ci-dessus. En conservant ces cases préremplies, le total est de 174 981,64 kWh. Les deux calculs donnent **environ 175 MWh par an**.

> [!METHODE]
> On peut contrôler la somme annuelle en appliquant le facteur 48 au total hebdomadaire. Les faibles écarts avec les cases déjà remplies sont du même ordre que ceux qu’introduit un arrondi de l’énergie hebdomadaire.

### QB.3

> [!INDICATION]
> Identifier les moments où l’éclairement naturel ne suffit plus à atteindre le seuil. Fixer une convention de lecture entre les horaires échantillonnés.

> [!INDICATION]
> Pour une commande tout ou rien, multiplier la durée totale d’allumage estimée par la puissance électrique de la halle.

#### Solution

Le DTS6 donne un éclairement naturel inférieur à 500 lx à 7 h, 8 h et 19 h, ainsi qu’à la fin de la plage à 20 h. En prenant la valeur de début d’heure pour décider de l’allumage à pleine puissance, les créneaux allumés sont 7 h–9 h et 19 h–20 h. Cela représente **3 h par jour**, soit 21 h sur sept jours.

$$
E_{\text{hebdo, estimée}}=41\times21\ \mathrm{kWh}
$$

$$
\boxed{E_{\text{hebdo, estimée}}=861\ \mathrm{kWh}}
$$

C’est environ 71 % de moins que les 2 952 kWh théoriques du DRS2 pour la halle. Sur la même plage de 7 h à 20 h, l’éclairage continu consommerait 3 731 kWh par semaine. **La commande selon l’éclairement naturel réduit la durée d’allumage et la consommation.**

Cette commande horaire ne garantit toutefois pas les 500 lx entre 18 h (712 lx) et 19 h (0 lx). Avec une interpolation linéaire entre les points du DTS6, le seuil est franchi à la hausse vers 8 h 01 et à la baisse vers 18 h 18. Une commande qui réagit dès le franchissement du seuil rallume donc les luminaires environ 42 minutes avant 19 h.

Aux deux heures complètes d’allumage (7 h–8 h et 19 h–20 h) s’ajoutent deux fractions d’heure. Le matin, l’éclairement passe de 486 à 1 738 lx en une heure. Il ne manque que 14 lx à 8 h, soit $14/1\,252$ de la hausse horaire. Le soir, il faut éclairer pendant que la lumière naturelle décroît de 500 à 0 lx, soit pendant $500/712$ d’heure.

$$
t_{\text{jour}}=\left(2+\frac{500-486}{1\,738-486}+\frac{500}{712}\right)\ \mathrm{h}
$$

La durée d’allumage est alors d’environ 2,71 h par jour. Sur sept jours à 41 kW, le calcul avec la durée non arrondie donne **environ 779 kWh par semaine**. Les deux résultats sont des estimations fondées sur les points simulés du DTS6.

> [!METHODE]
> Les valeurs du tableau servent à repérer des intervalles d’allumage. Ici, 20 h est la borne de fin de la plage étudiée.

### QB.4

> [!INDICATION]
> Pour chaque mode, comparer à la fois l’éclairement moyen et le rapport entre l’éclairement minimal et la moyenne aux seuils du DTS2.

> [!INDICATION]
> Repérer le nombre de circuits que la commande doit activer pour chaque type d’activité.

#### Solution

On compare l’éclairement moyen et l’uniformité du DTS7 aux minima du DTS2.

| Configuration | Éclairement moyen | Uniformité $E_{\min}/E_{\text{moy}}$ | Classe atteinte sur ces deux critères et usages |
|---|---:|---:|---|
| 48 luminaires | 532 lx | 0,85 | **I** (500 lx et 0,70). Compétitions internationales. |
| 24 luminaires | 327 lx | 0,64 | **II** (300 lx et 0,60). Compétitions régionales. Ce mode convient aussi à l’aquagym, qui relève de la pratique de loisir (classe III, 200 lx et 0,50). |

Le DTS7 renseigne l’éclairement et son uniformité. Pour valider entièrement les classes, il faut aussi vérifier l’indice de rendu des couleurs des luminaires du bassin, d’au moins 80 en classe I et 60 en classe II ou III. Deux circuits indépendants de 24 luminaires permettent de **limiter la puissance appelée lors des activités qui demandent moins d’éclairement**.

Le synoptique de la page 25 montre une horloge programmable ou une commande manuelle propre à chaque circuit. Il permet d’allumer un circuit pendant les séances d’aquagym, puis de commander les deux pour les compétitions internationales.

## Partie C — Comment vérifier le dimensionnement énergétique du système de la géothermie ?

La PAC géothermique prélève de la chaleur dans la nappe et la restitue au circuit de chauffage au niveau du condenseur, grâce au compresseur et aux auxiliaires. Le coefficient de performance (COP) rapporte la puissance thermique produite à la puissance électrique consommée. Le bilan annuel compare ensuite les énergies thermiques fournies par la PAC et par la chaudière d’appoint.

### QC.1

> [!INDICATION]
> Suivre le circuit d’eau du condenseur sur le DTS9. Relever son débit et les deux températures nécessaires au calcul de la puissance.

#### Solution

Au condenseur, le débit est de 90 m³·h⁻¹ et l’écart entre départ et retour vaut 8 K (45 °C et 37 °C). Avec $C_{\text{eau}}$ en Wh·kg⁻¹·K⁻¹, le produit donne des watts.

$$
P_{\text{th}}=\rho q_{\text{VC}} C_{\text{eau}}\Delta\theta_{\text{cond}}
$$

$$
P_{\text{th}}=1\,000\times90\times1{,}16\times8\ \mathrm{W}
$$

$$
\boxed{P_{\text{th}}=835{,}2\ \mathrm{kW}}
$$

> [!PIEGE]
> Le $C_{\text{eau}}$ fourni est exprimé en Wh·kg⁻¹·K⁻¹. Avec cette unité, le formulaire du condenseur utilise un débit en m³·h⁻¹. Le formulaire de puissance hydraulique de la question suivante utilise un débit en m³·s⁻¹.

### QC.2

> [!INDICATION]
> Pour la pompe de relevage, utiliser le débit d’eau puisé dans la nappe. Exprimer ce débit dans l’unité du formulaire hydraulique.

> [!INDICATION]
> Écrire le rendement comme le rapport de la puissance utile à la puissance électrique absorbée.

#### Solution

On assimile dans le calcul la hauteur manométrique $H$ aux 80 m du forage indiqués au DTS9. Le débit de relevage vaut $114/3\,600\ \mathrm{m^3\cdot s^{-1}}$.

$$
P_{\text{hyd}}=\rho g H Q
$$

$$
P_{\text{hyd}}=1\,000\times9{,}81\times80\times\frac{114}{3\,600}\ \mathrm{W}
$$

$$
\boxed{P_{\text{hyd}}\approx24{,}85\ \mathrm{kW}}
$$

Le rendement est le rapport de la puissance hydraulique à la puissance absorbée.

$$
P_a=\frac{P_{\text{hyd}}}{0{,}85}
$$

$$
\boxed{P_a\approx29{,}24\ \mathrm{kW}}
$$

La hauteur de 80 m est la seule donnée de hauteur du schéma. Son emploi comme hauteur manométrique constitue l’hypothèse de dimensionnement du sujet. En exploitation, la hauteur manométrique résulte de la différence de charge que la pompe doit vaincre, y compris les pertes de charge.

### QC.3

> [!INDICATION]
> Additionner les puissances électriques nécessaires à l’installation, puis comparer à la puissance thermique délivrée au condenseur.

#### Solution

La puissance des auxiliaires est assimilée à la puissance électrique absorbée par la pompe de relevage, conformément à l’énoncé.

$$
\mathrm{COP}_{\text{inst}}=\frac{P_{\text{th}}}{P_{a,\text{comp}}+P_{\text{aux}}}
$$

$$
\mathrm{COP}_{\text{inst}}\approx\frac{835{,}2}{178+29{,}24}
$$

$$
\boxed{\mathrm{COP}_{\text{inst}}\approx4{,}03}
$$

> [!METHODE]
> Un COP d’environ 4 correspond à environ 4 kWh de chaleur utile par kWh électrique au point de fonctionnement considéré. L’énergie puisée dans la nappe explique ce rapport. La puissance de 178 kW est déjà la puissance électrique du compresseur qui figure au dénominateur.

### QC.4

> [!INDICATION]
> Retrouver le coefficient de conversion utilisé par le DRS3 en divisant les deux énergies de sa ligne préremplie. Appliquer ensuite le même coefficient aux autres usages.

#### Solution

Le DRS3 utilise un COP de 4 pour le bilan annuel, ce que montre la ligne déjà renseignée pour les bassins, avec 2 848 MWh thermiques pour 712 MWh électriques. Pour chaque usage, on applique $E_{\text{PAC}}=4E_{\text{élec}}$.

| Usage | Énergie électrique (MWh) | Énergie thermique de la PAC (MWh) |
|---|---:|---:|
| Chauffage de l’eau des bassins | 712 | 2 848 |
| Chauffage de l’air | 227,3 | **909,2** |
| Production d’eau chaude sanitaire (ECS) | 29,3 | **117,2** |
| **Total** | | **3 874,4** |

Ce calcul applique un même COP d’estimation aux trois usages. En exploitation, le COP saisonnier se déduit des énergies produite et consommée sur la saison.

### QC.5

> [!INDICATION]
> Pour chaque usage, déterminer la fraction du total que représente la PAC à partir de la fraction attribuée au gaz.

> [!INDICATION]
> Chercher d’abord le total fourni ou exprimer directement la quantité fournie par la chaudière à partir de la quantité connue.

#### Solution

Pour une part $\alpha$ de gaz dans l’énergie thermique totale d’un usage, la PAC en fournit la fraction $1-\alpha$. Le gaz apporte donc $\alpha E_{\text{PAC}}/(1-\alpha)$. Pour le chauffage, $\alpha=0{,}10$ et le gaz apporte environ un neuvième de l’énergie de la PAC. Pour l’ECS, les deux équipements fournissent la même énergie.

| Usage | Gaz (MWh) | PAC et gaz (MWh) |
|---|---:|---:|
| Chauffage de l’eau des bassins | 316 (valeur préremplie) | **3 164** |
| Chauffage de l’air | **≈ 101** | **≈ 1 010,2** |
| Production d’ECS | **117,2** | **234,4** |
| **Total** | **≈ 534,2** | **≈ 4 408,6** |

Pour le chauffage de l’air, la relation donne

$$
E_{\text{gaz, air}}=\frac{0{,}10}{0{,}90}\times909{,}2\ \mathrm{MWh}
$$

La valeur de 101,02 MWh explique l’arrondi à 101 MWh. Pour l’eau des bassins, le même calcul donne environ 316,44 MWh, ce qui concorde avec la case préremplie à 316 MWh.

> [!PIEGE]
> Les pourcentages attribués au gaz ont pour base l’énergie totale fournie par les deux sources. L’énergie fournie par la PAC est seulement la part complémentaire de ce total.

### QC.6

> [!INDICATION]
> Calculer la part globale avec les sommes des énergies thermiques. Chaque usage doit peser dans la proportion de son besoin.

#### Solution

On rapporte l’énergie thermique totale de la PAC à l’énergie totale fournie par les deux systèmes pour l’ensemble des usages du DRS3.

$$
\tau_{\text{PAC}}=\frac{\sum E_{\text{PAC}}}{\sum E_{\text{tot}}}
$$

$$
\tau_{\text{PAC}}\approx\frac{3\,874{,}4}{4\,408{,}6}
$$

$$
\boxed{\tau_{\text{PAC}}\approx87{,}9\,\%}
$$

La part est aussi supérieure à 80 % si on prend pour référence les 4 389 MWh de besoins utiles estimés au début de la partie. **L’objectif de couverture globale minimale de 80 % des besoins est atteint.**

L’essentiel de la chaleur est destiné aux bassins et à l’air, usages pour lesquels la PAC couvre environ 90 % de l’énergie. L’ECS pèse moins dans le bilan, même si la part de la PAC y est de 50 %. Avec le total des besoins préliminaires comme dénominateur, la couverture est d’environ 88,3 %, ce qui confirme la conclusion.

> [!METHODE]
> Pour calculer une couverture globale sur plusieurs postes, diviser le total de l’énergie fournie par le total de référence. Une moyenne simple des pourcentages donnerait autant de poids à chaque poste, indépendamment de sa consommation.

## Bilan

La partie commune valide les critères étudiés en rapportant chaque résultat à son exigence. Un apport solaire d’environ 59,4 kW couvre 40,7 % de la puissance perdue en janvier. La pluie centennale considérée représente 302,58 m³ à stocker et environ 21 h de vidange. La CTA renouvelle l’air à environ 22 222 L·s⁻¹ et la vitesse dans une gaine est d’environ 5,53 m·s⁻¹. Le total d’eau par baigneur relève de la classe C.

Les méthodes transposables à d’autres bâtiments suivent le même raisonnement.

- **Chaleur et air** — Passer d’une propriété surfacique à une valeur globale en multipliant par la surface, puis distinguer une déperdition par kelvin d’une puissance. Pour les gaines, partir d’un bilan de débits puis appliquer $Q=SV$ à la section qui correspond au débit choisi.
- **Stockage et ressources** — Convertir le volume et le débit dans des unités compatibles pour calculer une durée. Vérifier séparément la capacité et le délai d’évacuation. Pour un ratio en litres par baigneur, rapporter les valeurs à la même période.
- **Éclairage** — Différencier le flux lumineux d’un luminaire, l’éclairement reçu sur le plan utile et l’énergie électrique consommée. Contrôler la cohérence du nombre installé avec le calcul par le flux et la lecture graphique. Pour adapter la commande à une activité, examiner aussi l’uniformité.
- **Géothermie** — Calculer le COP avec les puissances au point de fonctionnement, puis estimer les énergies annuelles. Pondérer les contributions selon les quantités de chaleur effectivement fournies. Ici, la couverture globale est proche de 88 % pour l’ensemble des trois usages.

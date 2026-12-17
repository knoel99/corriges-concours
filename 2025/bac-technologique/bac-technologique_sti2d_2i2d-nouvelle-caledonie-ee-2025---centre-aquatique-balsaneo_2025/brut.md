# Bac technologique STI2D — 2I2D Nouvelle-Calédonie EE 2025 - Centre Aquatique Balsan’éo 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/4af48bf0198f3a98df657c2c0b40293c8b339c14#diff-de05bf88d85ded6b99db60592d2db32a6b2d999a36df3c3c0a863aedad7746bc) |

## Présentation du sujet

L’épreuve dure 4 heures. La partie commune (12 points, 2 h 30 indicatives) examine les exigences de haute qualité environnementale (HQE) du centre aquatique de Châteauroux. La partie spécifique Énergies et environnement (8 points, 1 h 30 indicative) porte sur le dimensionnement de l’éclairage, sa consommation électrique et le chauffage par géothermie. Les deux parties sont indépendantes et sont traitées sur des copies séparées.

## Partie commune · 12 points

## Partie 1 — Pourquoi le centre aquatique est labellisé bâtiment Haute Qualité Environnementale (HQE) ?

### Q1.1

#### Solution

Le DT1 décrit une démarche qui fixe des objectifs, décline les choix de conception en cibles et en mesure les résultats. Elle répond aux trois piliers du développement durable.

- **Environnemental** — La maîtrise des consommations d’eau et d’énergie et la collecte des eaux pluviales limitent les impacts du bâtiment sur son cycle de vie.
- **Social** — Le confort hygrothermique et acoustique et la qualité sanitaire de l’air et de l’eau améliorent les conditions d’accueil des usagers et de travail du personnel.
- **Économique** — La baisse des consommations d’eau et d’énergie et la pérennité des équipements réduisent les charges d’exploitation et d’entretien.

### Q1.2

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

## Partie 2 — Comment répondre à la performance de l’objectif HQE sur la gestion de l’énergie ?

### Q2.1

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

### Q2.2

#### Solution

Les toitures regroupent les lignes A et B. Les planchers regroupent les lignes C et D. Avec les produits $US$ au centième, la part de chaque élément vaut $100D_{\text{élément}}/D_{\text{totpar}}$.

| Parois | Déperdition (W·K⁻¹) | Part (%) |
|---|---:|---:|
| Façades | 307,2 | 7,50 |
| Menuiseries | 1 751,55 | 42,78 |
| Toitures | **752,86** | **18,39** |
| Planchers | **1 282,68** | **31,33** |

Les deux postes les plus déperditifs sont **les menuiseries et les planchers**, qui représentent ensemble 74,11 % du total. Les menuiseries ont les coefficients $U$ les plus élevés. Le plancher sur rez-de-chaussée a une surface de 4 375 m², ce qui explique sa forte contribution malgré un coefficient $U$ de seulement $0{,}28\ \mathrm{W\cdot m^{-2}\cdot K^{-1}}$.

### Q2.3

#### Solution

La ventilation représente $0{,}33D_{\text{totfin}}$. La part due aux parois est donc $0{,}67D_{\text{totfin}}$.

$$
D_{\text{totfin}}=\frac{D_{\text{totpar}}}{1-0{,}33}
$$

$$
\boxed{D_{\text{totfin}}\approx 6{,}11\times10^3\ \mathrm{W\cdot K^{-1}}}
$$

### Q2.4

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

### Q2.5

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

### Q2.6

#### Solution

En prenant $A_{\text{sthtot}}$ et $P_{\text{tp}}$ dans la même unité, on obtient la part solaire $\tau_{\text{s}}$.

$$
\tau_{\text{s}}=\frac{A_{\text{sthtot}}}{P_{\text{tp}}}
$$

$$
\boxed{\tau_{\text{s}}\approx 40{,}7\,\%}
$$

L’exigence 1.2 du DT2 demande au moins un tiers de la puissance de chauffage, soit environ 33,3 %. **Les apports solaires de janvier sont suffisants au regard de ce critère.**

## Partie 3 — Comment répondre à la performance de l’objectif HQE sur la gestion de l’eau ?

### Q3.1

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

#### Solution

Le débit de fuite de 4 L·s⁻¹ vaut $14{,}4\ \mathrm{m^3\cdot h^{-1}}$. À débit constant, le temps de vidange est le quotient du volume à évacuer par ce débit.

$$
t_v=\frac{V_a}{D_f}
$$

$$
\boxed{t_v\approx21{,}0\ \mathrm{h}}
$$

### Q3.3

#### Solution

On additionne les volumes utiles des trois bassins du DT7. Chaque volume se calcule en multipliant la longueur, la largeur et la hauteur utile.

$$
V_{\text{b1}}=(76\times3\times0{,}75+100\times1\times0{,}72+76\times3\times0{,}69)\ \mathrm{m^3}
$$

$$
\boxed{V_{\text{b1}}=400{,}32\ \mathrm{m^3}}
$$

La capacité dépasse les 302,58 m³ à stocker et la vidange de ce volume prend environ 21 h, soit moins de 24 h. **Les deux critères de l’exigence 1.3 du DT2 sont satisfaits.**

## Partie 4 — Comment répondre à la performance de l’objectif HQE sur les conforts hygrothermique et acoustique du centre aquatique ?

### Q4.1

#### Solution

Le point de coordonnées 26 °C et 70 % d’humidité relative appartient, sur le DT8, à la **zone de confort commune aux baigneurs secs et mouillés**. Le réglage permet aussi de limiter l’évaporation et le refroidissement des baigneurs mouillés par rapport à un air plus sec.

### Q4.2

#### Solution

Au DR3, les trois flèches du réseau du haut sont dirigées vers l’échangeur. Les deux branches du bas distribuent l’air neuf vers l’intérieur. Le débit du tronc est la somme des débits de ses branches.

| Case à compléter dans le DR3 | Flux | Calcul (m³·h⁻¹) | Débit (m³·h⁻¹) |
|---|---|---|---:|
| Haute | Air vicié extrait | $30\,000+36\,000+14\,000$ | **80 000** |
| Basse | Air neuf insufflé | $32\,000+48\,000$ | **80 000** |

### Q4.3

#### Solution

Pour chacun des deux flux, on convertit les mètres cubes en litres et les heures en secondes.

$$
Q=\frac{80\,000\times1\,000}{3\,600}\ \mathrm{L\cdot s^{-1}}
$$

On obtient environ **22 222 L·s⁻¹** dans chaque sens. Cette valeur appartient à l’intervalle de 20 000 à 25 000 L·s⁻¹ de l’exigence 1.6.2 du DT2. **Les débits sont conformes.**

### Q4.4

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

## Partie 5 — Comment répondre à la performance de l’objectif HQE sur la qualité sanitaire de l’eau ?

### Q5.1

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

### Q5.2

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

## Partie spécifique · Énergies et environnement · 8 points

## Partie A — Comment valider le nombre de luminaires dans la salle polyvalente ?

### QA.1

#### Solution

Le plan de la salle (p. 22) donne **$L=22{,}5\ \mathrm{m}$** et **$\ell=11\ \mathrm{m}$**. La hauteur totale est **$h_t=2{,}2\ \mathrm{m}$**. Le DTS1 fixe l’éclairement minimal d’une salle polyvalente à **$E=500\ \mathrm{lx}$**.

### QA.2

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

### QA.3

#### Solution

Pour des surfaces claires, le DTS3 donne les codes de réflexion **7 pour le plafond, 5 pour les murs et 2 pour le plan utile**, soit 70 %, 50 % et 20 %. À la colonne 7–5–2 du tableau du RC530B, on retient la dernière ligne disponible, $K=5$, pour l’indice calculé de 5,28.

$$
\boxed{U=1{,}12}
$$

### QA.4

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

### QA.5

#### Solution

Le DTS4 donne pour le RC530B LED34S/930 un flux lumineux initial de **3 400 lm par luminaire**.

### QA.6

#### Solution

$$
N=\frac{F}{F_L}
$$

$$
N\approx32{,}50
$$

Pour atteindre le flux calculé, il faut arrondir à l’entier supérieur. **La méthode du flux donne 33 luminaires au minimum.**

### QA.7

#### Solution

Sur le diagramme du DTS4, à l’intersection de la verticale de 40 m² et de la droite de 500 lx, on lit **environ 6 luminaires**. L’estimation linéaire demandée donne pour la salle entière

$$
N_{\text{estimé}}\approx6\times\frac{247{,}5}{40}
$$

On obtient **environ 37 luminaires**. Les **36 appareils installés** dépassent les 33 de la première méthode et sont à environ une unité de l’estimation graphique. Ils sont donc cohérents avec les deux méthodes de dimensionnement.

## Partie B — Comment optimiser la consommation électrique de l’éclairage de la piscine ?

### QB.1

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

### QB.2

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

### QB.3

#### Solution

Le DTS6 donne un éclairement naturel inférieur à 500 lx à 7 h, 8 h et 19 h, ainsi qu’à la fin de la plage à 20 h. En prenant la valeur de début d’heure pour décider de l’allumage à pleine puissance, les créneaux allumés sont 7 h–9 h et 19 h–20 h. Cela représente **3 h par jour**, soit 21 h sur sept jours.

$$
E_{\text{hebdo, estimée}}=41\times21\ \mathrm{kWh}
$$

$$
\boxed{E_{\text{hebdo, estimée}}=861\ \mathrm{kWh}}
$$

C’est environ 71 % de moins que les 2 952 kWh théoriques du DRS2 pour la halle. Sur la même plage de 7 h à 20 h, l’éclairage continu consommerait 3 731 kWh par semaine. **La commande selon l’éclairement naturel réduit la durée d’allumage et la consommation.**

Cette commande horaire ne garantit toutefois pas les 500 lx entre 18 h (712 lx) et 19 h (0 lx). Avec une interpolation linéaire entre les points du DTS6, le seuil est franchi à la hausse vers 8 h 01 et à la baisse vers 18 h 18. Pour une commande qui réagit dès le franchissement du seuil, on additionne deux heures complètes (7 h–8 h et 19 h–20 h) et deux fractions d’heure.

$$
t_{\text{jour}}=\left(2+\frac{500-486}{1\,738-486}+\frac{500}{712}\right)\ \mathrm{h}
$$

La durée d’allumage est alors d’environ 2,71 h par jour. Sur sept jours à 41 kW, le calcul avec la durée non arrondie donne **environ 779 kWh par semaine**.

### QB.4

#### Solution

On compare l’éclairement moyen et l’uniformité du DTS7 aux minima du DTS2.

| Configuration | Éclairement moyen | Uniformité $E_{\min}/E_{\text{moy}}$ | Classe atteinte sur ces deux critères et usages |
|---|---:|---:|---|
| 48 luminaires | 532 lx | 0,85 | **I** (500 lx et 0,70). Compétitions internationales. |
| 24 luminaires | 327 lx | 0,64 | **II** (300 lx et 0,60). Compétitions régionales. Ce mode convient aussi à l’aquagym, qui relève de la pratique de loisir (classe III, 200 lx et 0,50). |

Le DTS7 renseigne l’éclairement et son uniformité. Pour valider entièrement les classes, il faut aussi vérifier l’indice de rendu des couleurs des luminaires du bassin, d’au moins 80 en classe I et 60 en classe II ou III. Deux circuits indépendants de 24 luminaires permettent de **limiter la puissance appelée lors des activités qui demandent moins d’éclairement**.

## Partie C — Comment vérifier le dimensionnement énergétique du système de la géothermie ?

### QC.1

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

### QC.2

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

### QC.3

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

### QC.4

#### Solution

Le DRS3 utilise un COP de 4 pour le bilan annuel, ce que montre la ligne déjà renseignée pour les bassins, avec 2 848 MWh thermiques pour 712 MWh électriques. Pour chaque usage, on applique $E_{\text{PAC}}=4E_{\text{élec}}$.

| Usage | Énergie électrique (MWh) | Énergie thermique de la PAC (MWh) |
|---|---:|---:|
| Chauffage de l’eau des bassins | 712 | 2 848 |
| Chauffage de l’air | 227,3 | **909,2** |
| Production d’eau chaude sanitaire (ECS) | 29,3 | **117,2** |
| **Total** | | **3 874,4** |

### QC.5

#### Solution

Pour une part $\alpha$ de gaz dans l’énergie thermique totale d’un usage, la PAC en fournit la fraction $1-\alpha$. Le gaz apporte donc $\alpha E_{\text{PAC}}/(1-\alpha)$. Pour le chauffage, $\alpha=0{,}10$ et le gaz apporte environ un neuvième de l’énergie de la PAC. Pour l’ECS, les deux équipements fournissent la même énergie.

| Usage | Gaz (MWh) | PAC et gaz (MWh) |
|---|---:|---:|
| Chauffage de l’eau des bassins | 316 (valeur préremplie) | **3 164** |
| Chauffage de l’air | **≈ 101** | **≈ 1 010,2** |
| Production d’ECS | **117,2** | **234,4** |
| **Total** | **≈ 534,2** | **≈ 4 408,6** |

### QC.6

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

## Bilan

Pour les critères examinés, le centre aquatique respecte les objectifs du sujet sur le profil HQE, les apports solaires, la rétention des eaux pluviales, les débits et vitesses d’air et l’usage de l’eau. Les 36 luminaires de la salle polyvalente sont cohérents avec les deux estimations. La commande de l’éclairage exploite les apports de lumière naturelle, et la PAC fournit environ 88 % de la chaleur des trois usages considérés.

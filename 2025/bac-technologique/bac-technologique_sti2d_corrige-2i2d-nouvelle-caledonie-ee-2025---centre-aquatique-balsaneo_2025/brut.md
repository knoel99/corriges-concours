# Bac technologique STI2D — Corrigé — 2I2D Nouvelle-Calédonie EE 2025 - Centre Aquatique Balsan’éo 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3e70ad684672b541f3fc9064ce1ecd81b48c22b3#diff-804e232cbe2202a642cd0eedb580882ceb01840f0a48db45946e02b84d66d3a0) |

## Présentation du sujet

L’étude du centre aquatique Balsan’éo, à Châteauroux, comporte **34 questions** en deux parties indépendantes. La partie commune (12 points, 2 h 30) vérifie des exigences de haute qualité environnementale (HQE) relatives au bâtiment, à l’eau et au confort. La partie spécifique Énergies et environnement (8 points, 1 h 30) porte sur l’éclairage et le chauffage par géothermie.

## Partie commune (12 points)

## Partie 1 — Pourquoi le centre aquatique est labellisé bâtiment Haute Qualité Environnementale (HQE) ?

### Q1.1

#### Solution

La démarche HQE relie les choix de conception et d’exploitation aux **trois piliers du développement durable**.

- **Environnemental.** Elle évalue les impacts sur tout le cycle de vie de l’ouvrage. À Balsan’éo, la maîtrise des consommations d’eau et d’énergie et la préservation de la biodiversité limitent ces impacts.
- **Sociétal.** L’ouvrage doit répondre aux usages et offrir un cadre sain et confortable. La qualité de l’eau et de l’air ainsi que le confort thermique et acoustique bénéficient aux baigneurs comme au personnel.
- **Économique.** Les quatorze cibles du DT1 orientent les choix techniques et les dépenses. En réduisant les consommations et en prévoyant la maintenance, la collectivité maîtrise ses coûts d’exploitation dans la durée.

### Q1.2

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

## Partie 2 — Comment répondre à la performance de l’objectif HQE sur la gestion de l’énergie ?

### Q2.1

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

### Q2.2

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

### Q2.3

#### Solution

La ventilation mécanique contrôlée (VMC) représente 33 % des pertes **finales**. Les parois en représentent donc 67 %.

$$D_{\mathrm{totfin}}=D_{\mathrm{totpar}}+0{,}33D_{\mathrm{totfin}}$$

$$D_{\mathrm{totfin}}=\frac{D_{\mathrm{totpar}}}{1-0{,}33}$$

$$D_{\mathrm{totfin}}=\frac{4\,094{,}29}{0{,}67}\ \mathrm{W/K}$$

$$\boxed{D_{\mathrm{totfin}}\approx6\,111\ \mathrm{W/K}}$$

### Q2.4

#### Solution

En janvier, la température extérieure moyenne est de 4,1 °C à Châteauroux (DT5). La halle est à 28 °C, soit un écart de 23,9 K. L’énoncé impose pour la suite 6 110 W/K.

$$P_{\mathrm{tp}}=D_{\mathrm{totfin}}(T_{\mathrm{int}}-T_{\mathrm{ext}})$$

$$P_{\mathrm{tp}}=6\,110\times(28-4{,}1)\ \mathrm W$$

$$\boxed{P_{\mathrm{tp}}=146\,029\ \mathrm W}$$

La puissance thermique perdue est bien d’environ **146 kW**.

### Q2.5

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

### Q2.6

#### Solution

La part solaire de la puissance perdue en janvier est

$$p_{\mathrm{sol}}=\frac{A_{\mathrm{sthtot}}}{P_{\mathrm{tp}}}$$

$$p_{\mathrm{sol}}=\frac{59\,420{,}7}{146\,029}$$

$$\boxed{p_{\mathrm{sol}}\approx40{,}7\,\%}$$

Avec les 59 210,3 W du DR2 corrigé, la part vaut **40,5 %**. Les deux résultats dépassent le tiers de la puissance de chauffage demandé par le DT2. **L’exigence 1.2 est satisfaite.**

## Partie 3 — Comment répondre à la performance de l’objectif HQE sur la gestion de l’eau ?

### Q3.1

#### Solution

Le coefficient de ruissellement $C_r$ est la fraction du volume précipité $V_p$ que doivent recueillir les bassins de la zone 1. Pour la crue centennale,

$$V_a=C_rV_p$$

$$V_a=0{,}82\times369\ \mathrm{m^3}$$

$$\boxed{V_a=302{,}58\ \mathrm{m^3}}$$

### Q3.2

#### Solution

Le débit de fuite de 4 L/s correspond à 14,4 m³/h. À débit constant, la vidange du volume reçu dure

$$t_v=\frac{V_a}{D_f}$$

$$t_v=\frac{302{,}58}{14{,}4}\ \mathrm h$$

$$\boxed{t_v=21{,}0125\ \mathrm h}$$

Il faut donc **environ 21 h** pour évacuer l’eau de la crue.

### Q3.3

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

## Partie 4 — Comment répondre à la performance de l’objectif HQE sur les conforts hygrothermique et acoustique du centre aquatique ?

### Q4.1

#### Solution

Sur le diagramme du DT8, le point d’abscisse 26 °C et d’ordonnée 70 % d’humidité relative se trouve dans la **zone de confort commune aux baigneurs secs et mouillés**. Le réglage de la centrale de traitement d’air (CTA) évite notamment un air trop sec pour les baigneurs sortant de l’eau, tout en restant confortable pour les personnes sèches.

### Q4.2

#### Solution

À chaque raccordement du DR3, le débit de la conduite principale est la somme des débits de ses branches.

| Case du DR3, côté intérieur | Somme des débits (m³/h) | Débit à inscrire (m³/h) |
|---|---|---:|
| En haut, reprise vers l’échangeur | 14 000 + 30 000 + 36 000 | **80 000** |
| En bas, soufflage vers les locaux | 32 000 + 48 000 | **80 000** |

**Le débit d’air neuf compense le débit d’air vicié rejeté.** Les deux flux se croisent dans l’échangeur.

### Q4.3

#### Solution

Un mètre cube contient 1 000 litres et une heure dure 3 600 secondes. Le débit de renouvellement vaut donc

$$Q_{\mathrm{L/s}}=Q_{\mathrm{m^3/h}}\frac{1\,000}{3\,600}$$

$$Q_{\mathrm{L/s}}=\frac{80\,000\times1\,000}{3\,600}$$

On obtient **environ 22 222 L/s** dans chaque sens. Ce débit est compris entre 20 000 et 25 000 L/s. **L’exigence 1.6.2 du DT2 est respectée.**

### Q4.4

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

## Partie 5 — Comment répondre à la performance de l’objectif HQE sur la qualité sanitaire de l’eau ?

### Q5.1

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

### Q5.2

#### Solution

De 7 h à 19 h, le renouvellement fonctionne pendant 12 h. Le volume traité est le produit du débit horaire par cette durée.

$$V_{\mathrm{jour}}=q_v\,\Delta t$$

$$V_{\mathrm{jour}}=526\times12\ \mathrm{m^3}$$

La consommation journalière de 1,5 kg correspond à 1 500 000 mg pour 6 312 000 L renouvelés. La masse de chlore utilisée par litre vaut

$$Q_c=\frac{m_{\mathrm{jour}}}{V_{\mathrm{jour}}}$$

$$Q_c=\frac{1\,500\,000}{6\,312\,000}\ \mathrm{mg/L}$$

$$\boxed{Q_c\approx0{,}24\ \mathrm{mg/L}}$$

Cette valeur dépasse 0,2 mg/L. **L’exigence 1.5.2 du DT2 est satisfaite dans le modèle du sujet.**

## Partie spécifique — Énergies et environnement (8 points)

## Partie A — Comment valider le nombre de luminaires dans la salle polyvalente ?

### QA.1

#### Solution

Les dimensions sont indiquées sur le plan et dans la présentation de la salle. La ligne « Salle polyvalente » du DTS1 donne l’éclairement à reporter sur le DRS1.

| Grandeur | Valeur |
|---|---:|
| Longueur $L$ | **22,5 m** |
| Largeur $\ell$ | **11 m** |
| Hauteur totale $h_t$ | **2,2 m** |
| Hauteur du plan utile $h_u$ | 0,8 m |
| Éclairement minimal recommandé $E$ | **500 lx** |

### QA.2

#### Solution

Les luminaires sont encastrés dans le plafond. La hauteur de suspension $h'$ est donc nulle. La distance entre les luminaires et le plan utile est

$$h=h_t-(h_u+h')$$

$$h=(2{,}2-0{,}8)\ \mathrm m$$

$$\boxed{h=1{,}4\ \mathrm m}$$

L’indice du local se calcule avec la formule du DTS3.

$$K=\frac{L\ell}{(L+\ell)h}$$

$$K=\frac{22{,}5\times11}{(22{,}5+11)\times1{,}4}$$

$$\boxed{K\approx5{,}28}$$

### QA.3

#### Solution

Le plafond, les murs et le plan utile sont clairs. La colonne « Clair » du DTS3 donne respectivement **7, 5 et 2**, soit des facteurs de réflexion de **70 %, 50 % et 20 %**.

L’indice calculé dépasse légèrement la dernière valeur du tableau. À la ligne $K=5{,}00$ et dans la colonne **752** du luminaire RC530B, on lit

$$\boxed{U=1{,}12}$$

### QA.4

#### Solution

La surface à éclairer vaut $S=L\ell$. Le produit $22{,}5\times11$ donne **247,5 m²**. Avec le facteur de maintenance $D=1$ du DRS1, le flux total à produire est

$$F=\frac{ESD}{U}$$

$$F=\frac{500\times247{,}5\times1}{1{,}12}\ \mathrm{lm}$$

$$\boxed{F\approx110\,491\ \mathrm{lm}}$$

### QA.5

#### Solution

La rubrique « Performances initiales » du DTS4 indique pour un luminaire encastré RC530B LED34S/930 un flux lumineux de

$$\boxed{F_L=3\,400\ \mathrm{lm}}$$

### QA.6

#### Solution

Le nombre théorique de luminaires est le rapport du flux total requis au flux d’un appareil.

$$N=\frac{F}{F_L}$$

$$N\approx\frac{110\,491}{3\,400}$$

Le quotient vaut environ 32,497. On l’arrondit à l’entier supérieur. Il faut donc **au minimum 33 luminaires** pour fournir le flux demandé.

### QA.7

#### Solution

À l’abscisse 40 m², la droite de 500 lx du diagramme d’estimation du DTS4 donne **environ 6 luminaires**. Par proportionnalité à la surface,

$$N_{\mathrm{graph}}=N_{\mathrm{lu}}\frac{S}{S_{\mathrm{lue}}}$$

$$N_{\mathrm{graph}}\approx6\times\frac{247{,}5}{40}$$

L’estimation donne **environ 37 luminaires**. Les **36 appareils installés** en quatre rangées de neuf dépassent le minimum de 33 obtenu par le calcul et sont proches de l’estimation graphique. **Les deux méthodes confirment la cohérence du choix.**

## Partie B — Comment optimiser la consommation électrique de l’éclairage de la piscine ?

### QB.1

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

### QB.2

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

### QB.3

#### Solution

Par temps clair en mars, le DTS6 donne 486 lx à 8 h, puis 1 738 lx à 9 h. L’éclairement naturel est encore de 712 lx à 18 h et tombe à 0 lx à 19 h. Pour estimer la durée d’allumage sur la plage de 7 h à 20 h, on compte les créneaux horaires entiers qui peuvent passer sous 500 lx, **de 7 h à 9 h et de 18 h à 20 h**, soit 4 h par jour.

Pour sept jours de ce type, la puissance de 41 kW de la halle conduit à la consommation suivante.

$$E_{\text{gérée}}=P_{\mathrm{halle}}\,t_{\mathrm{jour}}\,n_{\mathrm{jours}}$$

$$E_{\text{gérée}}=41\times4\times7\ \mathrm{kWh}$$

La consommation estimée est de **1 148 kWh par semaine**, contre 2 952 kWh pour les 72 h de la semaine théorique du DRS2. L’écart relatif à cette référence vaut

$$g=\frac{E_{\text{théorique}}-E_{\text{gérée}}}{E_{\text{théorique}}}$$

$$g=\frac{2\,952-1\,148}{2\,952}$$

La consommation estimée est **inférieure de 1 804 kWh, soit 61,1 %**, à la référence du DRS2. Sur la même plage étendue de 7 h à 20 h pendant sept jours, un éclairage permanent consommerait $41\times13\times7$, soit 3 731 kWh. Sur cette base commune, commander l’éclairage selon l’apport naturel économise **environ 69,2 %**.

### QB.4

#### Solution

Le DTS2 fixe des minima d’éclairement moyen et d’uniformité, celle-ci étant définie par $u=E_{\min}/E_{\mathrm{moy}}$. On compare les valeurs du DTS7 à ces deux minima.

| Appareils allumés | $E_{\mathrm{moy}}$ | $u$ | Classe atteinte sur ces critères | Activités |
|---|---:|---:|---|---|
| 48 | 532 lx | 0,85 | **I** (500 lx et 0,70) | Compétition nationale ou internationale, entraînement de très haut niveau |
| 24 | 327 lx | 0,64 | **II** (300 lx et 0,60) | Compétition régionale ou locale, entraînement de haut niveau |

Avec 24 luminaires, les minima de la classe III (200 lx et 0,50) sont aussi dépassés pour une activité de loisir comme l’aquagym. Le DTS2 demande en outre un indice de rendu des couleurs d’au moins 80 en classe I et 60 en classes II et III. Le DTS7 ne le précise pas pour le bassin sportif.

Les deux circuits de 24 appareils se commandent séparément, par horloge ou manuellement. **Un seul circuit atteint les seuils d’éclairement et d’uniformité des classes II et III** et divise par deux la puissance d’éclairage du bassin à luminaires identiques. Les deux circuits permettent d’atteindre les seuils d’éclairement et d’uniformité de la classe I.

## Partie C — Comment vérifier le dimensionnement énergétique du système de la géothermie ?

### QC.1

#### Solution

Au condenseur de la pompe à chaleur géothermique, l’eau revient à 37 °C et repart à 45 °C. Elle gagne 8 K pour un débit de 90 m³/h (DTS9). La chaleur massique de l’eau étant donnée en Wh/(kg·K), le débit horaire du condenseur convient directement dans la formule du DTS8.

$$P_{\mathrm{th}}=\rho\,q_{VC}\,C_{\mathrm{eau}}\,\Delta\theta_{\mathrm{cond}}$$

$$P_{\mathrm{th}}=1\,000\times90\times1{,}16\times(45-37)\ \mathrm W$$

$$\boxed{P_{\mathrm{th}}=835{,}2\ \mathrm{kW}}$$

### QC.2

#### Solution

La pompe de relevage prélève 114 m³/h dans la nappe, soit $114/3\,600$ m³/s. En prenant pour hauteur manométrique les 80 m du forage, la puissance hydraulique utile est

$$P_{\mathrm{hyd}}=\rho gHQ$$

$$P_{\mathrm{hyd}}=1\,000\times9{,}81\times80\times\frac{114}{3\,600}\ \mathrm W$$

$$\boxed{P_{\mathrm{hyd}}=24{,}852\ \mathrm{kW}}$$

Le rendement vaut $\eta=P_{\mathrm{hyd}}/P_a$. La puissance électrique absorbée par la pompe est donc

$$P_a=\frac{P_{\mathrm{hyd}}}{\eta}$$

$$P_a=\frac{24{,}852}{0{,}85}\ \mathrm{kW}$$

$$\boxed{P_a\approx29{,}24\ \mathrm{kW}}$$

### QC.3

#### Solution

Le compresseur absorbe 178 kW. En assimilant la puissance des auxiliaires à celle de la pompe de relevage, on obtient le coefficient de performance instantané de la pompe à chaleur (PAC).

$$\mathrm{COP}_{\mathrm{inst}}=\frac{P_{\mathrm{th}}}{P_{\mathrm{acomp}}+P_{\mathrm{aux}}}$$

$$\mathrm{COP}_{\mathrm{inst}}\approx\frac{835{,}2}{178+29{,}24}$$

$$\boxed{\mathrm{COP}_{\mathrm{inst}}\approx4{,}03}$$

La ligne des bassins du DRS3 donne 2 848 MWh thermiques pour 712 MWh électriques. Ce rapport confirme l’emploi d’**un COP de 4** pour le bilan énergétique.

### QC.4

#### Solution

Pour chaque usage du DRS3, on multiplie l’énergie électrique consommée par la PAC par le COP arrondi à 4.

$$E_{\mathrm{PAC,th}}=\mathrm{COP}\times E_{\text{PAC,élec}}$$

| Utilisation | Électricité consommée (MWh) | Chaleur fournie par la PAC (MWh) |
|---|---:|---:|
| Chauffage de l’eau des bassins | 712 | 2 848 |
| Chauffage de l’air | 227,3 | **909,2** |
| Eau chaude sanitaire (ECS) | 29,3 | **117,2** |
| **Total** | **968,6** | **3 874,4** |

### QC.5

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

### QC.6

#### Solution

La couverture des besoins se calcule sur les trois usages du DRS3, en rapportant la chaleur fournie par la PAC à celle livrée par les deux systèmes.

$$p_{\mathrm{PAC}}=\frac{\sum E_{\mathrm{PAC,th}}}{\sum E_{\mathrm{total}}}$$

$$p_{\mathrm{PAC}}=\frac{2\,848+909{,}2+117{,}2}{3\,164+1\,010{,}2+234{,}4}$$

$$\boxed{p_{\mathrm{PAC}}\approx87{,}9\,\%}$$

**La PAC assure environ 88 % du chauffage et de la production d’ECS.** Le minimum de 80 % est dépassé d’environ 7,9 points. La chaudière à gaz fournit les 12,1 % restants.

## Bilan

**Huit des quatorze cibles HQE** atteignent au moins le niveau performant. En janvier, les apports solaires couvrent un peu plus de 40 % des pertes. La zone 1 peut stocker la crue étudiée et l’évacuer en 21 h environ. Les débits d’air, la vitesse en gaine et les deux indicateurs relatifs à l’eau respectent les seuils étudiés.

**Les 36 luminaires de la salle polyvalente sont cohérents avec les deux estimations.** Dans la halle, la consommation estimée avec la commande d’éclairage est inférieure de 61 % à la référence du DRS2. Pour les trois usages thermiques réunis, **la PAC couvre environ 88 % des besoins**.

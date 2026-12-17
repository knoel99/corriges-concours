# Mines-Ponts PSI — Chimie 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/20b127595cbfcf8f2b605d388aa583ca8343a316#diff-1d93ede41ee497b300f977404cf2aaa0439f2aee0855c674d2d99bc3adfe3d2f) |

## Présentation du sujet

Épreuve de chimie du concours Mines-Ponts, filière PSI, session 2016 (durée 1 h 30, ordinateur et calculatrice interdits, énoncé de 8 pages). Le problème, en quatre parties, porte sur le **béton** et le **béton armé** :

- **Partie A — Prise d'un béton** (Q1–Q2) : stœchiométrie de la réaction simplifiée de « prise » du ciment modélisé par Ca₃SiO₅, puis bilan thermique en calorimètre adiabatique pour estimer l'enthalpie standard de réaction ;
- **Partie B — Basicité d'un béton** (Q3–Q6) : titrage de la solution interstitielle (ions Ca²⁺ et HO⁻) par l'acide chlorhydrique, suivi conductimétrique ; pH de la solution, allure des courbes σ(v) et pH(v) ;
- **Partie C — Carbonatation d'un béton** (Q7–Q14) : configuration électronique du calcium, diagramme de prédominance des espèces du carbone en solution, justification thermodynamique de la carbonatation, évolution du produit de solubilité de la calcite, structure de Lewis de l'ion carbonate, volumes formulaires de la calcite et de la portlandite ;
- **Partie D — Corrosion d'un béton armé** (Q15–Q22) : degrés d'oxydation du fer, lecture du diagramme potentiel-pH, passivation, courbes densité de courant–potentiel, loi de Tafel, vitesse de réduction d'épaisseur de l'armature.

Notions mobilisées : stœchiométrie et thermochimie, acido-basicité et produits de solubilité, conductimétrie, configurations électroniques, structures de Lewis/VSEPR, cristallographie (maille, volume formulaire), oxydoréduction, diagrammes potentiel-pH, cinétique électrochimique (courbes j–E, Tafel). 22 questions en 1 h 30, soit environ 4 minutes par question : de nombreuses questions de cours rapportent directement des points (Q1, Q3, Q4, Q7, Q8, Q11, Q12, Q15, Q18).

## Partie A — Prise d'un béton

### Q1
#### Solution
Masse molaire du ciment modélisé :

$$M(\mathrm{Ca_3SiO_5}) = 3\times 40 + 28 + 5\times 16 = 228\ \mathrm{g\cdot mol^{-1}}$$

$$n_1 = \frac{228}{228} = 1{,}00\ \mathrm{mol}$$

$$n(\mathrm{H_2O}) = \frac{90}{18} = 5{,}00\ \mathrm{mol}$$

La stœchiométrie de (1) exige 6 mol d'eau pour 2 mol de ciment, soit 3 mol d'eau par mole de Ca₃SiO₅ : 1,00 mol de ciment exigerait 3,00 mol d'eau, on en dispose de 5,00.

$$\boxed{\text{Le réactif limitant est } \mathrm{Ca_3SiO_5(s)} \text{ ; l'eau est en excès}}$$

Avancement maximal : $\xi_{max} = n_1/2 = 0{,}500$ mol. État final :

| Espèce | Ca₃SiO₅(s) | H₂O(l) | Ca₃Si₂O₇·3H₂O(s) | Ca(OH)₂(s) |
|---|---|---|---|---|
| $n_f$ (mol) | 0 | 2,00 | 0,500 | 1,50 |

### Q2
#### Solution
Le calorimètre est adiabatique et la transformation a lieu à pression constante : l'enthalpie du contenu est conservée, $\Delta H = 0$. Par le cycle de Hess (réaction à la température initiale $\theta_0$, puis chauffage des espèces présentes en fin d'évolution jusqu'à $\theta_0 + \Delta\theta$) :

$$\xi\,\Delta_r H^\circ + \left(\sum n_f\,C_{p,m}\right)\Delta\theta = 0$$

$$\sum n_f\,C_{p,m} = 1{,}50\times 80 + 0{,}500\times 340 + 2{,}00\times 75 = 440\ \mathrm{J\cdot K^{-1}}$$

$$\Delta_r H^\circ = -\frac{440\times 15{,}0}{0{,}500} = -1{,}32\cdot 10^{4}\ \mathrm{J\cdot mol^{-1}}$$

$$\boxed{\Delta_r H^\circ(1) \approx -13\ \mathrm{kJ\cdot mol^{-1}}}$$

La « prise » est exothermique (soit environ −6,6 kJ par mole de Ca₃SiO₅ consommée).

## Partie B — Basicité d'un béton

### Q3
#### Solution
Réaction de titrage (acide fort H₃O⁺ sur base forte HO⁻) :

$$\mathrm{HO^-(aq) + H_3O^+(aq) = 2\,H_2O(l)}$$

Sa constante d'équilibre est l'inverse du produit ionique de l'eau à 298 K :

$$K^\circ = \frac{1}{K_e} = \frac{1}{10^{-14}}$$

$$\boxed{K^\circ = 10^{14}\ \text{à } 298\ \mathrm{K}}$$

### Q4
#### Solution
La courbe conductimétrique présente une rupture de pente à l'équivalence, lue en $V_e = 1{,}0$ mL. À l'équivalence, les ions HO⁻ initialement présents ont été exactement consommés par les ions H₃O⁺ versés :

$$[\mathrm{HO^-}]_0\,V_0 = c\,V_e$$

$$[\mathrm{HO^-}]_0 = \frac{c\,V_e}{V_0} = \frac{0{,}50\times 1{,}0}{100{,}0} = 5{,}0\cdot 10^{-3}\ \mathrm{mol\cdot L^{-1}}$$

$$\mathrm{pH} = 14 + \log[\mathrm{HO^-}]_0 = 14 + \log 5 - 3 \approx 14 - 2{,}3$$

$$\boxed{\mathrm{pH} \approx 11{,}7}$$

Sans calculatrice, $\log 5 = \ln 5/\ln 10 \approx 1{,}6/2{,}3 \approx 0{,}7$ (courbe de $\ln x$ fournie). L'électroneutralité donne $[\mathrm{Ca^{2+}}]_0 = 2{,}5\cdot 10^{-3}$ mol·L⁻¹, d'où $[\mathrm{Ca^{2+}}]_0\,[\mathrm{HO^-}]_0^2 \approx 6\cdot 10^{-8} < K_s(\mathrm{Ca(OH)_2}) = 5\cdot 10^{-6}$ : la solution n'est pas saturée et ne contient que des ions, comme le suppose l'énoncé. (Une solution saturée, avec $K_s = 4s^3$, aurait un pH voisin de 12,3 et un volume équivalent d'environ 4,3 mL, ce que la courbe exclut.)

### Q5
#### Solution
La conductivité s'écrit $\sigma = \sum_i \lambda_i\,c_i$ (loi de Kohlrausch, $\lambda_i \approx \Lambda_i^\circ$ en solution diluée). Avant l'équivalence, chaque H₃O⁺ apporté consomme un HO⁻ et ajoute un Cl⁻ : l'ion HO⁻ ($\Lambda^\circ = 19{,}8$ mS·m²·mol⁻¹) est remplacé par Cl⁻ ($\Lambda^\circ = 7{,}6$), donc $\sigma$ diminue (branche de pente négative). Après l'équivalence, H₃O⁺ ($\Lambda^\circ = 35{,}0$, le plus mobile) et Cl⁻ s'accumulent sans réagir : $\sigma$ croît fortement (branche de pente positive, plus raide). La courbe $\sigma(v)$ est donc constituée de deux droites se coupant en un minimum atteint au volume équivalent $V_e$. Le titrant est concentré : le volume versé (2 mL au plus) est négligeable devant $V_0 = 100$ mL, la dilution est négligeable et les deux branches sont bien des segments de droite. Les ions Ca²⁺, spectateurs, gardent une concentration constante : ils ne modifient pas les pentes et, avec les ions Cl⁻, ils expliquent que $\sigma$ ne s'annule pas à l'équivalence. Sur la courbe, $\sigma$ décroît de 0,125 à 0,06 S·m⁻¹ jusqu'à $V_e = 1{,}0$ mL, puis croît avec une pente environ trois fois plus forte en valeur absolue.

### Q6
#### Solution
Suivi pH-métrique d'un titrage base forte–acide fort : le pH vaut ≈ 11,7 au départ (Q4), décroît lentement, puis chute brutalement (saut de pH) au voisinage de l'équivalence, en $V_e = 1{,}0$ mL. À l'équivalence, la solution ne contient plus que CaCl₂ (ions Ca²⁺ et Cl⁻, indifférents) :

$$\boxed{\mathrm{pH}_{eq} = 7{,}00}$$

Au-delà, l'acide fort est en excès : en $v = 2{,}0$ mL, $[\mathrm{H_3O^+}] \approx c\,(v - V_e)/V_0 = 5{,}0\cdot 10^{-3}$ mol·L⁻¹, soit $\mathrm{pH} \approx 2{,}3$. Allure : courbe décroissante, de 11,7 à 2,3 environ entre 0 et 2 mL, presque verticale en $V_e$ et symétrique par rapport au point équivalent ($V_e$ ; 7,0).

## Partie C — Carbonatation d'un béton

### Q7
#### Solution
Règles générales de remplissage de l'état fondamental : (1) les orbitales atomiques se remplissent par énergie croissante (règle de Klechkowski : 1s, 2s, 2p, 3s, 3p, 4s, 3d, …) ; (2) principe d'exclusion de Pauli : au plus deux électrons par orbitale, de spins opposés ; (3) règle de Hund : dans des orbitales dégénérées, les électrons occupent le maximum d'orbitales avec des spins parallèles.

Calcium ($Z = 20$) :

$$\boxed{1s^2\,2s^2\,2p^6\,3s^2\,3p^6\,4s^2}$$

Les deux électrons 4s sont les moins liés ; en les cédant, Ca forme Ca²⁺ de configuration $[\mathrm{Ar}]$ (1s²2s²2p⁶3s²3p⁶), configuration de gaz noble très stable. Perdre un troisième électron (couche 3p) coûterait beaucoup plus cher ($EI_3 \gg EI_1 + EI_2$) : **Ca²⁺ est donc l'ion privilégié**.

### Q8
#### Solution
Pour chaque couple acide/base, la frontière du diagramme de prédominance est la droite verticale $\mathrm{pH} = \mathrm{p}K_a$ (à $\mathrm{pH} = \mathrm{p}K_a$, les deux formes ont même concentration). D'où :

- $\mathrm{pH} < 6{,}4$ : H₂CO₃(aq) (CO₂, H₂O) prédomine ;
- $6{,}4 < \mathrm{pH} < 10{,}4$ : HCO₃⁻ prédomine ;
- $\mathrm{pH} > 10{,}4$ : CO₃²⁻ prédomine.

Dans le béton, la solution interstitielle a $\mathrm{pH} \approx 11{,}7$ (Q4), supérieur à $\mathrm{p}K_{a2} = 10{,}4$ : le dioxyde de carbone dissous en surface se trouve bien sous la forme d'ions carbonate CO₃²⁻.

### Q9
#### Solution
En milieu basique, la carbonatation correspond à la précipitation de la calcite à partir des ions présents :

$$\mathrm{Ca^{2+}(aq) + CO_3^{2-}(aq) = CaCO_3(s)}$$

$$\Delta_r H^\circ = -1207 - (-543) - (-677) = +13\ \mathrm{kJ\cdot mol^{-1}}$$

$$\Delta_r S^\circ = 93 - (-53) - (-57) = +203\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}$$

$$\Delta_r G^\circ = \Delta_r H^\circ - T\Delta_r S^\circ = 13\,000 - 298\times 203 \approx -47{,}5\ \mathrm{kJ\cdot mol^{-1}} < 0$$

$$K^\circ = \exp\!\left(-\frac{\Delta_r G^\circ}{RT}\right) = \exp\!\left(\frac{47\,500}{8{,}3\times 298}\right) = e^{19{,}2} \approx 2\cdot 10^{8}$$

Cette valeur recoupe $1/K_s(\mathrm{CaCO_3}) \approx 3\cdot 10^{8}$ : la précipitation de la calcite est quasi totale. La carbonatation du béton est le remplacement des ions hydroxyde de Ca(OH)₂(s) par les ions carbonate :

$$\mathrm{Ca(OH)_2(s) + CO_3^{2-}(aq) = CaCO_3(s) + 2\,HO^-(aq)}$$

$$K^\circ_{carb} = \frac{K_s(\mathrm{Ca(OH)_2})}{K_s(\mathrm{CaCO_3})} = \frac{5\cdot 10^{-6}}{3\cdot 10^{-9}} \approx 1{,}7\cdot 10^{3}$$

$$\boxed{K^\circ_{carb} \approx 1{,}7\cdot 10^{3} \gg 1 \text{ : la carbonatation est thermodynamiquement favorisée}}$$

### Q10
#### Solution
Hypothèse simple (approximation d'Ellingham) : $\Delta_r H^\circ$ et $\Delta_r S^\circ$ de dissolution de la calcite sont indépendants de la température. Elle se justifie parce que l'intervalle de température utile est étroit (eau liquide) et qu'aucune espèce n'y change d'état. Dissolution :

$$\mathrm{CaCO_3(s) = Ca^{2+}(aq) + CO_3^{2-}(aq)}$$

$$\Delta_r H^\circ_{diss} = -543 - 677 + 1207 = -13\ \mathrm{kJ\cdot mol^{-1}}$$

Par la loi de Van't Hoff, $\mathrm{d}\ln K_s/\mathrm{d}T = \Delta_r H^\circ/(RT^2)$, d'où en intégrant :

$$\ln\frac{K_s(T)}{K_s(T_0)} = -\frac{\Delta_r H^\circ_{diss}}{R}\left(\frac{1}{T} - \frac{1}{T_0}\right)$$

Comme $\Delta_r H^\circ_{diss} < 0$, $K_s$ diminue lorsque $T$ augmente :

$$\boxed{\text{La calcite est plus soluble à froid}}$$

### Q11
#### Solution
Exemple : le **test à l'eau de chaux**, qui caractérise le dioxyde de carbone. L'eau de chaux est une solution limpide d'hydroxyde de calcium ; quand on y fait barboter un gaz contenant du CO₂, elle se trouble par formation d'un **précipité blanc de CaCO₃**, bien moins soluble que Ca(OH)₂ :

$$\mathrm{Ca^{2+}(aq) + 2\,HO^-(aq) + CO_2(g) = CaCO_3(s) + H_2O(l)}$$

Autres exemples : la mise en évidence des ions Ca²⁺ par ajout d'ions carbonate (précipité blanc), ou l'adoucissement des eaux dures par précipitation de CaCO₃.

### Q12
#### Solution
L'ion carbonate CO₃²⁻ possède 4 + 3×6 + 2 = 24 électrons de valence. Le carbone central est lié aux trois oxygènes ; il existe **trois formes de résonance équivalentes**, chacune avec une liaison C=O et deux liaisons C–O⁻ (charges formelles : C = 0, O doublement lié = 0, chaque O simplement lié = −1). Par résonance, les trois liaisons C–O sont identiques (longueur intermédiaire).

VSEPR : entité AX₃, géométrie **trigonale plane**, angles d'environ 120°.

Moment dipolaire : les trois moments de liaison, égaux et orientés à 120° dans le plan, se compensent par symétrie :

$$\boxed{\mu = 0 \text{ : l'ion carbonate n'a pas de moment dipolaire permanent}}$$

### Q13
#### Solution
Le volume formulaire est le volume occupé par une unité de formule :

$$V_{\text{formulaire}} = \frac{M}{\rho\,N_A} = \frac{0{,}100}{2{,}7\cdot 10^{3}\times 6{,}0\cdot 10^{23}}$$

$$\boxed{V_{\text{formulaire}}(\text{calcite}) \approx 6{,}2\cdot 10^{-29}\ \mathrm{m^{3}} \;(\approx 0{,}062\ \mathrm{nm^{3}})}$$

### Q14
#### Solution
Dans chaque feuillet, les atomes de Ca dessinent un maillage hexagonal de paramètre $a = 0{,}36$ nm. La maille primitive est un losange de côté $a$ et d'angle 60°, d'aire $\frac{\sqrt{3}}{2}a^2$, et elle contient un atome de Ca. Avec la distance inter-feuillets $d = 0{,}49$ nm :

$$V_{\text{par Ca}} = \frac{\sqrt{3}}{2}\,a^2\,d = 0{,}866\times (0{,}36\cdot 10^{-9})^2\times 0{,}49\cdot 10^{-9}$$

$$\boxed{V_{\text{formulaire}}(\text{portlandite}) \approx 5{,}5\cdot 10^{-29}\ \mathrm{m^{3}}}$$

La transformation en calcite, $\mathrm{Ca(OH)_2(s) + CO_2 \to CaCO_3(s) + H_2O}$, conserve un atome de Ca par unité de formule : le volume par Ca passe de $5{,}5\cdot 10^{-29}$ à $6{,}2\cdot 10^{-29}$ m³, soit une **augmentation d'environ 12 %**. Cette expansion volumique du solide engendre des contraintes internes, puis une fissuration : c'est la fragilisation du béton carbonaté.

## Partie D — Corrosion d'un béton armé

### Q15
#### Solution
Avec O à −II et H à +I dans ces composés : Fe(s) : 0 ; FeOOH(s) : +III ; Fe₃O₄(s) : +8/3 en moyenne, oxyde mixte FeO·Fe₂O₃ contenant un Fe(II) et deux Fe(III).

### Q16
#### Solution
Le degré d'oxydation du fer augmente avec le potentiel (de bas en haut du diagramme). À degré d'oxydation égal ou voisin, l'espèce la plus basique (oxyde, oxyhydroxyde) occupe les pH les plus élevés.

| Domaine | Position | Espèce | d.o. du fer |
|---|---|---|---|
| A | bas du diagramme | Fe(s) | 0 |
| B | à gauche, potentiels intermédiaires | Fe²⁺(aq) | +II |
| C | bande à droite, entre A et E | Fe₃O₄(s) | +8/3 |
| D | en haut à gauche (pH très acides) | Fe³⁺(aq) | +III |
| E | en haut à droite | FeOOH(s) | +III |

Les frontières confirment cette attribution. A/B et B/D sont horizontales : les couples Fe²⁺/Fe et Fe³⁺/Fe²⁺ n'échangent pas de H⁺. D/E est verticale : $\mathrm{Fe^{3+} + 2\,H_2O = FeOOH(s) + 3\,H^+}$ se fait sans échange d'électron (même degré +III), Fe³⁺ étant du côté acide. Les autres frontières ont une pente de $-0{,}06\,(m/n)$ V par unité de pH (m H⁺ pour n e⁻) : −0,18 pour B/E ($\mathrm{FeOOH + 3\,H^+ + e^- = Fe^{2+} + 2\,H_2O}$), −0,24 pour B/C ($\mathrm{Fe_3O_4 + 8\,H^+ + 2\,e^- = 3\,Fe^{2+} + 4\,H_2O}$), −0,06 pour C/E et A/C, parallèles aux droites de l'eau. Vocabulaire : A est le domaine d'immunité, B et D les domaines de corrosion, C et E les domaines de passivation.

### Q17
#### Solution
En milieu fortement basique et en l'absence de dioxygène dissous, le fer métallique réagit avec l'eau en donnant la magnétite et du dihydrogène :

$$\boxed{3\,\mathrm{Fe(s)} + 4\,\mathrm{H_2O(l)} = \mathrm{Fe_3O_4(s)} + 4\,\mathrm{H_2(g)}}$$

(Demi-équations en milieu basique : $3\,\mathrm{Fe} + 8\,\mathrm{HO^-} = \mathrm{Fe_3O_4} + 4\,\mathrm{H_2O} + 8\,e^-$ et $8\,\mathrm{H_2O} + 8\,e^- = 4\,\mathrm{H_2} + 8\,\mathrm{HO^-}$.)

### Q18
#### Solution
Dans un béton armé sain (non carbonaté), la solution interstitielle est fortement basique ($\mathrm{pH} \approx 11{,}7$ en surface d'après Q4). À ces pH, l'oxydation du fer ne donne pas d'ions dissous mais des solides : Fe₃O₄(s) (domaine C, réaction de Q17), voire FeOOH(s) (domaine E) en présence de dioxygène. Ces oxydes forment sur l'armature un film mince, adhérent et protecteur qui isole le métal du milieu aqueux : la corrosion devient très lente. **Phénomène : la passivation de l'acier par le béton basique.**

### Q19
#### Solution
Deux courbes sur la figure. Celle du haut, la **branche anodique** ($j > 0$), croissante avec $E$, correspond à l'oxydation du fer :

$$\mathrm{Fe = Fe^{2+} + 2\,e^-}$$

Celle du bas, la **branche cathodique** ($j < 0$), part de $j = 0$ vers $E = -0{,}1$ V et plonge quand $E$ diminue ; elle correspond à la réduction de l'eau :

$$\mathrm{2\,H_2O + 2\,e^- = H_2 + 2\,HO^-}$$

L'armature n'est reliée à aucun circuit extérieur : le courant total est nul. Le potentiel de corrosion $E_{cor}$ est donc le potentiel pour lequel les deux densités de courant sont opposées :

$$j_a(E_{cor}) = -j_c(E_{cor}) = j_{cor}$$

Les deux branches ne se coupent pas (l'une est au-dessus de l'axe des potentiels, l'autre au-dessous). Sur la figure reproduite, on trace la verticale d'abscisse $E_{cor}$ pour laquelle les segments compris entre l'axe et chacune des branches ont la même longueur ; cette longueur commune est $j_{cor}$. $E_{cor}$ est inférieur à −0,1 V, potentiel où la branche cathodique rejoint l'axe.

### Q20
#### Solution
Construction : porter $\log|j|$ en fonction de $E$. Les trois premiers points (−0,7 ; −5,7), (−0,6 ; −5,5), (−0,5 ; −5,3) sont alignés sur la droite de Tafel anodique, de pente $+2$ V⁻¹ :

$$\log|j| = 2E - 4{,}3$$

Les trois derniers (−0,2 ; −5,7), (−0,1 ; −6,1), (0,0 ; −6,5) sont alignés sur la droite de Tafel cathodique, de pente $-4$ V⁻¹ :

$$\log|j| = -4E - 6{,}5$$

Le point de corrosion est l'intersection des deux droites : $2E - 4{,}3 = -4E - 6{,}5$, soit $E = -0{,}37$ V, puis $\log|j| = -5{,}03$.

$$\boxed{E_{cor} \approx -0{,}37\ \mathrm{V}}$$

$$\boxed{j_{cor} \approx 9\cdot 10^{-6}\ \mathrm{A\cdot m^{-2}} \approx 1\cdot 10^{-5}\ \mathrm{A\cdot m^{-2}}}$$

### Q21
#### Solution
La corrosion du fer s'écrit $\mathrm{Fe \to Fe^{2+} + 2\,e^-}$ : une densité de courant $j_{cor}$ correspond à un flux molaire de fer dissous $j_{cor}/(2F)$ (mol·m⁻²·s⁻¹). La perte de masse surfacique vaut $M\,j_{cor}/(2F)$ et la perte de volume surfacique (donc d'épaisseur) s'en déduit par la masse volumique :

$$-\frac{de}{dt} = \frac{M\,j_{cor}}{2F\rho}$$

$$\boxed{\frac{de}{dt} = -\frac{M\,j_{cor}}{2F\rho}}$$

### Q22
#### Solution
Conversion de la densité de courant : $j_{cor} = 1{,}0\ \mathrm{\mu A\cdot cm^{-2}} = 1{,}0\cdot 10^{-2}\ \mathrm{A\cdot m^{-2}}$ (1 µA = 10⁻⁶ A et 1 cm² = 10⁻⁴ m²). Avec $M = 55\cdot 10^{-3}$ kg·mol⁻¹, $\rho = 8000$ kg·m⁻³ et $F = 96\,500$ C·mol⁻¹ :

$$\frac{de}{dt} = -\frac{55\cdot 10^{-3}\times 1{,}0\cdot 10^{-2}}{2\times 96\,500\times 8000} \approx -3{,}6\cdot 10^{-13}\ \mathrm{m\cdot s^{-1}}$$

Une année compte $365\times 24\times 3600 \approx 3{,}15\cdot 10^{7}$ s, d'où $3{,}6\cdot 10^{-13}\times 3{,}15\cdot 10^{7} \approx 1{,}1\cdot 10^{-5}$ m perdus par an :

$$\boxed{\frac{de}{dt} \approx -11\ \mathrm{\mu m\cdot an^{-1}}}$$

L'armature perd environ 11 µm d'épaisseur par an, soit de l'ordre du millimètre par siècle.

## Bilan

- **Partie A (prise)** : tableau d'avancement et réactif limitant (Ca₃SiO₅ limitant, ξ = 0,500 mol) ; en calorimètre adiabatique à pression constante, $\Delta H = 0$ et le cycle de Hess donne $\Delta_r H^\circ(1) \approx -13$ kJ·mol⁻¹ (prise exothermique).
- **Partie B (basicité)** : titrage HO⁻/H₃O⁺, $K^\circ = 10^{14}$ ; pH de la solution par le volume équivalent lu sur la courbe ($V_e = 1{,}0$ mL) : $[\mathrm{HO^-}]_0 = cV_e/V_0 = 5{,}0\cdot 10^{-3}$ mol·L⁻¹, pH ≈ 11,7 ; courbe σ(v) en V (HO⁻ remplacé par Cl⁻ avant $V_e$, accumulation de H₃O⁺ après) ; pH-métrie : saut de pH à $V_e$, pH_eq = 7,00.
- **Partie C (carbonatation)** : configuration de Ca (…4s²) et stabilité de Ca²⁺ ([Ar]) ; diagramme de prédominance du carbone (pKa 6,4 et 10,4, CO₃²⁻ au-delà de 10,4) ; $\mathrm{Ca^{2+} + CO_3^{2-} = CaCO_3}$, $\Delta_r G^\circ \approx -47{,}5$ kJ·mol⁻¹, $K^\circ \approx 2\cdot 10^{8}$ ; carbonatation $\mathrm{Ca(OH)_2 + CO_3^{2-} = CaCO_3 + 2\,HO^-}$ de constante $K_s(\mathrm{Ca(OH)_2})/K_s(\mathrm{CaCO_3}) \approx 1{,}7\cdot 10^{3}$ ; Van't Hoff avec dissolution exothermique → calcite plus soluble à froid ; Lewis de CO₃²⁻ (3 formes de résonance, trigonale plane, μ = 0) ; volumes formulaires : calcite 6,2·10⁻²⁹ m³, portlandite 5,5·10⁻²⁹ m³ → +12 % à la carbonatation (fragilisation).
- **Partie D (corrosion)** : d.o. du fer (0, +III, +8/3) ; diagramme E–pH (A = Fe, B = Fe²⁺, C = Fe₃O₄, D = Fe³⁺, E = FeOOH) ; réaction $3\,\mathrm{Fe} + 4\,\mathrm{H_2O} = \mathrm{Fe_3O_4} + 4\,\mathrm{H_2}$ en milieu basique sans O₂ ; passivation du béton sain (pH ≈ 11,7) ; courbes j–E et point de corrosion ($j_a = -j_c$ ; intersection des droites de Tafel en log|j| = f(E)) : $E_{cor} \approx -0{,}37$ V, $j_{cor} \approx 10^{-5}$ A·m⁻² ; vitesse de perte d'épaisseur $de/dt = -M j_{cor}/(2F\rho) \approx -11$ µm/an pour $j_{cor} = 1{,}0$ µA·cm⁻² $= 10^{-2}$ A·m⁻².

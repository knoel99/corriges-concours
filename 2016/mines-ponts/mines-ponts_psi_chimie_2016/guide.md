# Mines-Ponts PSI — Chimie 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/20b127595cbfcf8f2b605d388aa583ca8343a316#diff-3b9f944a346be2aae1c747b5c5340311f3afcb2c76a4b74bd185b4e253c656e5) |

## Présentation du sujet

Épreuve de chimie du concours Mines-Ponts, filière PSI, session 2016 : 1 h 30, calculatrice et ordinateur interdits, énoncé de 8 pages avec données en fin de sujet. Le problème est consacré au **béton** et au **béton armé**, en quatre parties :

- **Partie A — Prise d'un béton** (Q1–Q2) : le ciment est modélisé par Ca₃SiO₅(s) ; on détermine le réactif limitant de la réaction de « prise », puis l'enthalpie standard de réaction par un bilan en calorimètre adiabatique ;
- **Partie B — Basicité d'un béton** (Q3–Q6) : la solution interstitielle (ions Ca²⁺ et HO⁻) est titrée par l'acide chlorhydrique ; on écrit la réaction de titrage, on calcule le pH de la solution et on justifie l'allure des suivis conductimétrique et pH-métrique ;
- **Partie C — Carbonatation d'un béton** (Q7–Q14) : configuration électronique du calcium, diagramme de prédominance des espèces du carbone, justification thermodynamique de la carbonatation, solubilité de la calcite en fonction de la température, structure de Lewis de CO₃²⁻, volumes formulaires de la calcite et de la portlandite ;
- **Partie D — Corrosion d'un béton armé** (Q15–Q22) : degrés d'oxydation et diagramme potentiel-pH du fer, passivation de l'acier sain, courbes densité de courant–potentiel et loi de Tafel, vitesse de réduction d'épaisseur de l'armature.

**Notions du programme mobilisées** : stœchiométrie (tableau d'avancement, réactif limitant), thermochimie (enthalpie de réaction, calorimètre adiabatique), acido-basicité (pKa, diagramme de prédominance, produit ionique de l'eau), précipitation (produit de solubilité, loi de Van't Hoff), conductimétrie (loi de Kohlrausch), configurations électroniques (Klechkowski, Pauli, Hund), structures de Lewis et VSEPR, cristallographie (maille, volume formulaire), oxydoréduction (degrés d'oxydation, demi-équations), diagrammes potentiel-pH, cinétique électrochimique (courbes j–E, potentiel de corrosion, Tafel, loi de Faraday).

**Difficulté et gestion du temps** : 22 questions en 1 h 30, soit environ 4 minutes par question — il faut avancer sans s'arrêter. Beaucoup de questions de cours ou de calcul direct rapportent vite des points et ne doivent pas être laissées : Q1, Q3, Q4, Q7, Q9, Q11, Q12, Q13, Q15, Q17, Q18, Q21. Trois questions reposent sur la lecture d'une figure : le volume équivalent sur la courbe σ(v) (Q4), les domaines A à E du diagramme potentiel-pH (Q16) et les deux branches des courbes j–E (Q19). **Questions abordables à ne pas manquer** : Q1–Q4 (stœchiométrie, thermochimie, titrage), Q7–Q8 (cours), Q12–Q14 (Lewis, volumes), Q15, Q17–Q18 (cours), Q20–Q22 (Tafel et application numérique).

## Partie A — Prise d'un béton

Cette partie enchaîne un bilan de matière (Q1) et un bilan thermique en système adiabatique (Q2). **Rappel de cours** : dans un tableau d'avancement, le réactif limitant est celui pour lequel $n_i/\nu_i$ est minimal ; en calorimètre adiabatique à pression constante, $\Delta H = 0$ pour le contenu, et l'on écrit un cycle de Hess (réaction à $T_0$, puis chauffage des espèces finales).

### Q1
> [!INDICATION]
> Calculer les quantités de matière initiales à partir des masses et des masses molaires (Ca : 40, Si : 28, O : 16, H : 1 g·mol⁻¹).

> [!INDICATION]
> Comparer $n(\mathrm{H_2O})/6$ à $n(\mathrm{Ca_3SiO_5})/2$ : le réactif limitant est celui qui donne le plus petit avancement ; dresser le tableau d'avancement de la réaction (1).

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

> [!METHODE]
> Réactif limitant = plus petit $n_i/\nu_i$ ; l'état final s'obtient par $n_f = n_i - \nu_i\,\xi_{max}$ (les réactifs disparaissent au plus pour le limitant).

### Q2
> [!INDICATION]
> Calorimètre adiabatique, transformation à pression constante : quelle grandeur est conservée pour le contenu du calorimètre ?

> [!INDICATION]
> Cycle de Hess : réaction à la température initiale $\theta_0$, puis chauffage des espèces présentes en fin d'évolution de $\Delta\theta = 15{,}0$ K. Négliger la capacité thermique du calorimètre.

#### Solution
À pression constante et en adiabatique, $\Delta H = 0$ pour le contenu. Par le cycle de Hess :

$$\xi\,\Delta_r H^\circ + \left(\sum n_f\,C_{p,m}\right)\Delta\theta = 0$$

$$\sum n_f\,C_{p,m} = 1{,}50\times 80 + 0{,}500\times 340 + 2{,}00\times 75 = 440\ \mathrm{J\cdot K^{-1}}$$

$$\Delta_r H^\circ = -\frac{440\times 15{,}0}{0{,}500} = -1{,}32\cdot 10^{4}\ \mathrm{J\cdot mol^{-1}}$$

$$\boxed{\Delta_r H^\circ(1) \approx -13\ \mathrm{kJ\cdot mol^{-1}}}$$

La « prise » est exothermique (environ −6,6 kJ par mole de Ca₃SiO₅ consommée).

> [!PIEGE]
> Ne pas oublier l'eau restante (2,00 mol) dans le terme de chauffage : elle est présente en fin d'évolution et monte en température elle aussi.

#### Compléments de cours — Partie A (stœchiométrie et thermochimie)

**Tableau d'avancement.** Pour $a\,\mathrm{A} + b\,\mathrm{B} = c\,\mathrm{C}$, on pose $\xi$ tel que $n_{\mathrm{A}} = n_{\mathrm{A},0} - a\xi$, etc. Le réactif limitant est celui dont $n_{i,0}/\nu_i$ est le plus petit ; $\xi_{max}$ en découle. Ici $n_{\mathrm{Ca_3SiO_5}}/2 = 0{,}500 < n_{\mathrm{H_2O}}/6 = 0{,}833$.

**Premier principe en calorimètre adiabatique.** À pression constante, $Q = \Delta H$ ; en adiabatique $Q = 0$ donc $\Delta H = 0$ pour le contenu (la capacité thermique du calorimètre est négligée). Le cycle de Hess utilisé en Q2 (réaction à $T_0$ puis chauffage des produits) est la méthode standard d'estimation d'une enthalpie de réaction par calorimétrie.

## Partie B — Basicité d'un béton

Cette partie étudie le titrage de la solution interstitielle basique par l'acide chlorhydrique, suivi par conductimétrie. **Rappel de cours** : réaction acide fort/base forte, produit ionique de l'eau $K_e = 10^{-14}$ à 298 K ; loi de Kohlrausch $\sigma = \sum_i \lambda_i c_i$ avec les conductivités ioniques molaires limites $\Lambda^\circ$ fournies ; relation à l'équivalence $[\mathrm{HO^-}]_0 V_0 = c\,V_e$, le volume équivalent se lisant à la rupture de pente de la courbe ; allure d'un titrage pH-métrique acide fort/base forte (saut de pH à l'équivalence, pH_eq = 7,00).

### Q3
> [!INDICATION]
> Quels sont les deux ions réactifs du titrage (base de la solution titrée, acide du titrant) ? Écrire leur réaction.

> [!INDICATION]
> La constante d'équilibre de $\mathrm{HO^- + H_3O^+ = 2\,H_2O}$ s'exprime à l'aide du produit ionique de l'eau.

#### Solution
Réaction de titrage :

$$\mathrm{HO^-(aq) + H_3O^+(aq) = 2\,H_2O(l)}$$

$$K^\circ = \frac{1}{K_e} = \frac{1}{10^{-14}}$$

$$\boxed{K^\circ = 10^{14}\ \text{à } 298\ \mathrm{K}}$$

> [!METHODE]
> Toute réaction acide fort + base forte a pour constante $1/K_e = 10^{14}$ : réaction quasi totale, d'où le saut de pH à l'équivalence (Q6).

### Q4
> [!INDICATION]
> Le pH de la solution se déduit du titrage : lire le volume équivalent $V_e$ sur la courbe conductimétrique (rupture de pente).

> [!INDICATION]
> À l'équivalence, $[\mathrm{HO^-}]_0 V_0 = c\,V_e$ : en déduire $[\mathrm{HO^-}]_0$, puis $\mathrm{pH} = 14 + \log[\mathrm{HO^-}]_0$ à 298 K ($\log 5 \approx 0{,}7$).

#### Solution
La courbe conductimétrique présente une rupture de pente à l'équivalence, lue en $V_e = 1{,}0$ mL. À l'équivalence, les ions HO⁻ initialement présents ont été exactement consommés par les ions H₃O⁺ versés :

$$[\mathrm{HO^-}]_0\,V_0 = c\,V_e$$

$$[\mathrm{HO^-}]_0 = \frac{c\,V_e}{V_0} = \frac{0{,}50\times 1{,}0}{100{,}0} = 5{,}0\cdot 10^{-3}\ \mathrm{mol\cdot L^{-1}}$$

$$\mathrm{pH} = 14 + \log[\mathrm{HO^-}]_0 = 14 + \log 5 - 3 \approx 14 - 2{,}3$$

$$\boxed{\mathrm{pH} \approx 11{,}7}$$

Sans calculatrice, $\log 5 = \ln 5/\ln 10 \approx 1{,}6/2{,}3 \approx 0{,}7$ (courbe de $\ln x$ fournie). L'électroneutralité donne $[\mathrm{Ca^{2+}}]_0 = 2{,}5\cdot 10^{-3}$ mol·L⁻¹, d'où $[\mathrm{Ca^{2+}}]_0\,[\mathrm{HO^-}]_0^2 \approx 6\cdot 10^{-8} < K_s(\mathrm{Ca(OH)_2}) = 5\cdot 10^{-6}$ : la solution n'est pas saturée et ne contient que des ions, comme le suppose l'énoncé.

> [!PIEGE]
> Ne pas supposer la solution saturée pour calculer le pH avec $K_s = 4s^3$ : on trouverait pH ≈ 12,3 et un volume équivalent d'environ 4,3 mL, ce que la courbe exclut. C'est le volume équivalent mesuré qui donne la concentration.

### Q5
> [!INDICATION]
> Avant l'équivalence, quel ion disparaît et quel ion apparaît à chaque ajout de H₃O⁺/Cl⁻ ? Comparer leurs $\Lambda^\circ$ (HO⁻ : 19,8 ; Cl⁻ : 7,6 mS·m²·mol⁻¹).

> [!INDICATION]
> Après l'équivalence, quels ions s'accumulent sans réagir ? ($\Lambda^\circ(\mathrm{H_3O^+}) = 35{,}0$, la plus grande). Où se situe le minimum de σ ?

#### Solution
La conductivité s'écrit $\sigma = \sum_i \lambda_i\,c_i$ (loi de Kohlrausch). Avant l'équivalence, chaque H₃O⁺ apporté consomme un HO⁻ et ajoute un Cl⁻ : HO⁻ ($\Lambda^\circ = 19{,}8$) est remplacé par Cl⁻ ($\Lambda^\circ = 7{,}6$), donc $\sigma$ diminue (branche de pente négative). Après l'équivalence, H₃O⁺ ($\Lambda^\circ = 35{,}0$, ion le plus mobile) et Cl⁻ s'accumulent : $\sigma$ croît fortement (branche de pente positive, plus raide). La courbe $\sigma(v)$ est formée de deux droites se coupant en un minimum atteint au volume équivalent $V_e$. Le titrant est concentré : le volume versé (2 mL au plus) est négligeable devant $V_0 = 100$ mL, la dilution est négligeable et les deux branches sont bien des segments de droite. Les ions Ca²⁺, spectateurs, gardent une concentration constante : ils ne modifient pas les pentes et, avec les ions Cl⁻, ils expliquent que $\sigma$ ne s'annule pas à l'équivalence. Sur la courbe, $\sigma$ décroît de 0,125 à 0,06 S·m⁻¹ jusqu'à $V_e = 1{,}0$ mL, puis croît avec une pente environ trois fois plus forte en valeur absolue.

> [!METHODE]
> En conductimétrie, comparer les $\Lambda^\circ$ des ions consommés et apportés : la pente change de signe quand l'ion remplacé est plus conducteur que l'ion apporté (ou l'inverse).

### Q6
> [!INDICATION]
> Allure d'un titrage base forte–acide fort suivi au pH-mètre : pH initial (Q4), évolution lente, saut de pH à l'équivalence, pH après l'équivalence (acide fort en excès).

> [!INDICATION]
> À l'équivalence d'un titrage acide fort/base forte, la solution ne contient qu'un sel neutre (CaCl₂) : quel est le pH ?

#### Solution
Le pH vaut ≈ 11,7 au départ (Q4), décroît lentement, puis chute brutalement (saut de pH) au voisinage de l'équivalence, en $V_e = 1{,}0$ mL. À l'équivalence, la solution ne contient plus que des ions indifférents (Ca²⁺, Cl⁻) :

$$\boxed{\mathrm{pH}_{eq} = 7{,}00}$$

Au-delà, l'acide fort est en excès : en $v = 2{,}0$ mL, $[\mathrm{H_3O^+}] \approx c\,(v - V_e)/V_0 = 5{,}0\cdot 10^{-3}$ mol·L⁻¹, soit $\mathrm{pH} \approx 2{,}3$. Allure : courbe décroissante, de 11,7 à 2,3 environ entre 0 et 2 mL, presque verticale en $V_e$ et symétrique par rapport au point équivalent ($V_e$ ; 7,0).

#### Compléments de cours — Partie B (titrage, conductimétrie, solubilité)

**Produit ionique de l'eau et titrage acide fort/base forte.** $K_e = [\mathrm{H_3O^+}][\mathrm{HO^-}] = 10^{-14}$ à 298 K ; la réaction $\mathrm{HO^- + H_3O^+ = 2\,H_2O}$ a $K^\circ = 10^{14}$ (totale). À l'équivalence, il ne reste que le sel neutre, d'où pH_eq = 7,00.

**Conductimétrie.** $\sigma = \sum_i \lambda_i\,c_i \approx \sum_i \Lambda_i^\circ\,c_i$ en solution diluée (loi de Kohlrausch). Ordres de grandeur donnés : $\Lambda^\circ(\mathrm{H^+}) = 35{,}0 > \Lambda^\circ(\mathrm{HO^-}) = 19{,}8 > \Lambda^\circ(\mathrm{Cl^-}) = 7{,}6$ mS·m²·mol⁻¹. Dans un titrage, la branche descendante correspond au remplacement d'un ion par un moins conducteur ; la branche montante à l'accumulation d'ions mobiles (H₃O⁺ est le plus mobile).

**Solubilité et produit de solubilité.** Pour Ca(OH)₂(s) = Ca²⁺ + 2 HO⁻ : $K_s = [\mathrm{Ca^{2+}}][\mathrm{HO^-}]^2 = 4s^3$. Une solution saturée de portlandite aurait donc $[\mathrm{HO^-}] = 2(K_s/4)^{1/3} \approx 2{,}2\cdot 10^{-2}$ mol·L⁻¹, soit pH ≈ 12,3. La solution titrée ici est moins concentrée ($[\mathrm{HO^-}]_0 = 5{,}0\cdot 10^{-3}$ mol·L⁻¹, pH ≈ 11,7) : elle n'est pas saturée, mais reste nettement basique.

## Partie C — Carbonatation d'un béton

Cette partie passe du microscopique (configuration électronique, Q7) au macroscopique (thermodynamique de la précipitation, Q9–Q10) puis au solide cristallin (Lewis, Q12 ; volumes formulaires, Q13–Q14). **Rappel de cours** : règles de Klechkowski, Pauli et Hund ; diagramme de prédominance acide/base (frontière à pH = pKa) ; $\Delta_r G^\circ = \Delta_r H^\circ - T\Delta_r S^\circ$ et $K^\circ = \exp(-\Delta_r G^\circ/RT)$ ; loi de Van't Hoff ; règles de Lewis et VSEPR ; volume formulaire $V = M/(\rho N_A)$ ; maille primitive d'un réseau hexagonal.

### Q7
> [!INDICATION]
> Quelles sont les trois règles de remplissage de l'état fondamental (ordre énergétique, Pauli, Hund) ? Appliquer avec Z(Ca) = 20.

> [!INDICATION]
> Quels électrons sont les moins liés ? Quelle configuration adopte Ca²⁺ ? Que coûterait la perte d'un troisième électron ?

#### Solution
Règles : (1) remplissage par énergie croissante des OA (Klechkowski : 1s, 2s, 2p, 3s, 3p, 4s, 3d, …) ; (2) Pauli : au plus 2 électrons par OA, de spins opposés ; (3) Hund : spin total maximal dans les OA dégénérées.

Calcium ($Z = 20$) :

$$\boxed{1s^2\,2s^2\,2p^6\,3s^2\,3p^6\,4s^2}$$

Les deux électrons 4s sont les moins liés ; en les cédant, Ca forme Ca²⁺ de configuration $[\mathrm{Ar}]$, gaz noble très stable. Perdre un troisième électron (couche 3p) coûterait $EI_3 \gg EI_1 + EI_2$ : **Ca²⁺ est l'ion privilégié**.

### Q8
> [!INDICATION]
> Pour un couple acide/base, où se situe la frontière du diagramme de prédominance ? Tracer les trois domaines avec pKa1 = 6,4 et pKa2 = 10,4.

> [!INDICATION]
> Le pH de la solution interstitielle du béton (Q4) vaut ≈ 11,7 : de quel côté de pKa2 se situe-t-on ? Quelle espèce du carbone prédomine ?

#### Solution
À $\mathrm{pH} = \mathrm{p}K_a$, les formes acide et basique ont même concentration. D'où :

- $\mathrm{pH} < 6{,}4$ : H₂CO₃(aq) (CO₂, H₂O) prédomine ;
- $6{,}4 < \mathrm{pH} < 10{,}4$ : HCO₃⁻ prédomine ;
- $\mathrm{pH} > 10{,}4$ : CO₃²⁻ prédomine.

Dans le béton, $\mathrm{pH} \approx 11{,}7 > \mathrm{p}K_{a2} = 10{,}4$ : le CO₂ dissous en surface se trouve bien sous forme d'ions carbonate CO₃²⁻.

### Q9
> [!INDICATION]
> Écrire la réaction de précipitation de la calcite à partir des ions présents en milieu basique, puis calculer $\Delta_r H^\circ$ et $\Delta_r S^\circ$ avec les données (Ca²⁺, CO₃²⁻, CaCO₃).

> [!INDICATION]
> $\Delta_r G^\circ = \Delta_r H^\circ - T\Delta_r S^\circ$ à 298 K : quel signe ? $K^\circ = \exp(-\Delta_r G^\circ/RT)$ : conclure. Écrire ensuite le remplacement des ions HO⁻ de Ca(OH)₂(s) par CO₃²⁻ et exprimer sa constante avec les deux $K_s$.

#### Solution
$$\mathrm{Ca^{2+}(aq) + CO_3^{2-}(aq) = CaCO_3(s)}$$

$$\Delta_r H^\circ = -1207 - (-543) - (-677) = +13\ \mathrm{kJ\cdot mol^{-1}}$$

$$\Delta_r S^\circ = 93 - (-53) - (-57) = +203\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}$$

$$\Delta_r G^\circ = 13\,000 - 298\times 203 \approx -47{,}5\ \mathrm{kJ\cdot mol^{-1}} < 0$$

$$K^\circ = \exp\!\left(\frac{47\,500}{8{,}3\times 298}\right) = e^{19{,}2} \approx 2\cdot 10^{8}$$

Cette valeur recoupe $1/K_s(\mathrm{CaCO_3}) \approx 3\cdot 10^{8}$ : la précipitation de la calcite est quasi totale. La carbonatation du béton est le remplacement des ions hydroxyde de Ca(OH)₂(s) par les ions carbonate :

$$\mathrm{Ca(OH)_2(s) + CO_3^{2-}(aq) = CaCO_3(s) + 2\,HO^-(aq)}$$

$$K^\circ_{carb} = \frac{K_s(\mathrm{Ca(OH)_2})}{K_s(\mathrm{CaCO_3})} = \frac{5\cdot 10^{-6}}{3\cdot 10^{-9}} \approx 1{,}7\cdot 10^{3}$$

$$\boxed{K^\circ_{carb} \approx 1{,}7\cdot 10^{3} \gg 1 \text{ : la carbonatation est thermodynamiquement favorisée}}$$

> [!METHODE]
> « Thermodynamiquement favorisée » = $\Delta_r G^\circ < 0$ (ou $K^\circ \gg 1$) pour l'équation-bilan écrite avec les espèces effectivement présentes (ici Ca(OH)₂(s) et CO₃²⁻ en milieu basique).

### Q10
> [!INDICATION]
> Hypothèse simple : $\Delta_r H^\circ$ et $\Delta_r S^\circ$ de dissolution indépendants de T sur un intervalle de température étroit (approximation d'Ellingham). Loi de Van't Hoff : $\mathrm{d}\ln K_s/\mathrm{d}T = \Delta_r H^\circ/(RT^2)$.

> [!INDICATION]
> Calculer $\Delta_r H^\circ$ de la dissolution CaCO₃(s) = Ca²⁺ + CO₃²⁻ avec les données : quel signe ? Conséquence sur le sens de variation de Ks avec T ?

#### Solution
Hypothèse (approximation d'Ellingham) : $\Delta_r H^\circ$ et $\Delta_r S^\circ$ de dissolution sont indépendants de la température. Elle se justifie parce que l'intervalle de température utile est étroit (eau liquide) et qu'aucune espèce n'y change d'état. Dissolution :

$$\mathrm{CaCO_3(s) = Ca^{2+}(aq) + CO_3^{2-}(aq)}$$

$$\Delta_r H^\circ_{diss} = -543 - 677 + 1207 = -13\ \mathrm{kJ\cdot mol^{-1}}$$

Van't Hoff, intégrée entre $T_0$ et $T$ :

$$\ln\frac{K_s(T)}{K_s(T_0)} = -\frac{\Delta_r H^\circ_{diss}}{R}\left(\frac{1}{T} - \frac{1}{T_0}\right)$$

Comme $\Delta_r H^\circ_{diss} < 0$, $K_s$ diminue quand $T$ augmente :

$$\boxed{\text{La calcite est plus soluble à froid}}$$

> [!PIEGE]
> C'est la dissolution (endothermique ou exothermique selon les données) qui fixe le sens : ici les données donnent une dissolution exothermique, donc un refroidissement favorise la dissolution (Le Chatelier).

### Q11
> [!INDICATION]
> On cherche une situation usuelle où la faible solubilité de CaCO₃ (par rapport à Ca(OH)₂) est mise à profit : penser à un test classique de caractérisation d'un gaz par une solution d'hydroxyde de calcium.

#### Solution
Exemple : le **test à l'eau de chaux**, qui caractérise le dioxyde de carbone. L'eau de chaux est une solution limpide d'hydroxyde de calcium ; quand on y fait barboter un gaz contenant du CO₂, elle se trouble par formation d'un **précipité blanc de CaCO₃**, bien moins soluble que Ca(OH)₂ :

$$\mathrm{Ca^{2+}(aq) + 2\,HO^-(aq) + CO_2(g) = CaCO_3(s) + H_2O(l)}$$

Autres exemples : la mise en évidence des ions Ca²⁺ par ajout d'ions carbonate (précipité blanc), ou l'adoucissement des eaux dures par précipitation de CaCO₃.

### Q12
> [!INDICATION]
> Dénombrer les électrons de valence de CO₃²⁻ (C : 4, O : 6 chacun, + 2 de la charge), les répartir autour de C, écrire les formes de résonance et les charges formelles.

> [!INDICATION]
> Géométrie VSEPR de l'entité AX₃ ? Les trois moments de liaison, égaux et à 120°, se compensent-ils ?

#### Solution
24 électrons de valence. Trois formes de résonance équivalentes : une liaison C=O et deux liaisons C–O⁻ (charges formelles : C = 0, O doublement lié = 0, chaque O simplement lié = −1) ; par résonance, les trois liaisons C–O sont identiques. VSEPR AX₃ : géométrie **trigonale plane**, angles ≈ 120°. Les trois moments de liaison, égaux et orientés à 120° dans le plan, se compensent par symétrie :

$$\boxed{\mu = 0 \text{ : pas de moment dipolaire permanent}}$$

### Q13
> [!INDICATION]
> Le volume formulaire est le volume occupé par une unité de formule : $V = M/(\rho\,N_A)$. Attention aux unités (M en kg/mol).

#### Solution
$$V_{\text{formulaire}} = \frac{M}{\rho\,N_A} = \frac{0{,}100}{2{,}7\cdot 10^{3}\times 6{,}0\cdot 10^{23}}$$

$$\boxed{V_{\text{formulaire}}(\text{calcite}) \approx 6{,}2\cdot 10^{-29}\ \mathrm{m^{3}} \;(\approx 0{,}062\ \mathrm{nm^{3}})}$$

### Q14
> [!INDICATION]
> Dans un maillage hexagonal de paramètre $a$, la maille primitive est un losange de côté $a$ et d'angle 60° (aire $\frac{\sqrt{3}}{2}a^2$) contenant un atome de Ca ; le volume par Ca vaut cette aire fois la distance inter-feuillets $d$.

> [!INDICATION]
> Comparer ce volume au volume formulaire de la calcite (Q13) : la transformation Ca(OH)₂ → CaCO₃ (un Ca par unité de formule dans les deux cas) augmente-t-elle ou diminue-t-elle le volume ?

#### Solution
Avec $a = 0{,}36$ nm et $d = 0{,}49$ nm :

$$V_{\text{par Ca}} = \frac{\sqrt{3}}{2}\,a^2\,d = 0{,}866\times (0{,}36\cdot 10^{-9})^2\times 0{,}49\cdot 10^{-9}$$

$$\boxed{V_{\text{formulaire}}(\text{portlandite}) \approx 5{,}5\cdot 10^{-29}\ \mathrm{m^{3}}}$$

La transformation $\mathrm{Ca(OH)_2(s) + CO_2 \to CaCO_3(s) + H_2O}$ conserve un Ca par unité de formule : le volume par Ca passe de $5{,}5\cdot 10^{-29}$ à $6{,}2\cdot 10^{-29}$ m³, soit **+12 % environ**. Cette expansion du solide crée des contraintes internes puis une fissuration : fragilisation du béton carbonaté.

> [!METHODE]
> Volume formulaire d'un cristal = volume de la maille / nombre d'unités de formule par maille ; pour un sous-réseau hexagonal simple, une maille primitive = un losange de côté a, d'aire (√3/2)a².

#### Compléments de cours — Partie C (structure électronique, acido-basicité, thermochimie, cristallographie)

**Configuration électronique.** Klechkowski (ordre de remplissage 1s 2s 2p 3s 3p 4s 3d …), Pauli (2 e⁻ max par OA), Hund (spin max). Ca : …3p⁶4s² ; Ca²⁺ : [Ar], d'où sa stabilité (gaz noble).

**Diagramme de prédominance.** Frontière verticale à pH = pKa ; l'acide prédomine à pH < pKa. Ici pKa1 = 6,4 (CO₂,H₂O/HCO₃⁻) et pKa2 = 10,4 (HCO₃⁻/CO₃²⁻) : au-delà de pH 10,4, CO₃²⁻ prédomine — c'est le cas de la solution interstitielle du béton (pH ≈ 11,7).

**Thermodynamique chimique.** $\Delta_r G^\circ = \Delta_r H^\circ - T\Delta_r S^\circ$ ; $K^\circ = \exp(-\Delta_r G^\circ/RT)$ ; loi de Van't Hoff $\mathrm{d}\ln K/\mathrm{d}T = \Delta_r H^\circ/(RT^2)$ (intégrée en supposant $\Delta_r H^\circ$ constant). Application : précipitation de CaCO₃ très favorisée ($\Delta_r G^\circ \approx -47{,}5$ kJ/mol) ; dissolution de CaCO₃ exothermique d'après les données, donc Ks décroissant avec T (calcite plus soluble à froid).

**Lewis et VSEPR.** CO₃²⁻ : 24 e⁻, trois formes de résonance équivalentes, géométrie trigonale plane (AX₃), liaisons C–O équivalentes ; moments de liaison à 120° qui se compensent : molécule (ion) apolaire.

**Cristallographie.** Volume formulaire $V = M/(\rho N_A)$ (calcite : 6,2·10⁻²⁹ m³). Portlandite : feuillets hexagonaux de Ca (a = 0,36 nm), empilés à d = 0,49 nm ; une maille primitive contient un Ca, d'où $V = (\sqrt{3}/2)a^2 d \approx 5{,}5\cdot 10^{-29}$ m³. La carbonatation augmente le volume par Ca d'environ 12 %.

## Partie D — Corrosion d'un béton armé

Cette partie utilise le diagramme potentiel-pH du fer (Q15–Q18) puis les courbes densité de courant–potentiel pour la cinétique de corrosion (Q19–Q22). **Rappel de cours** : degré d'oxydation (O à −II, H à +I) ; construction d'un diagramme E–pH (frontières horizontales sans H⁺, pentes −0,06 m/n V/pH sinon ; domaines d'immunité, de corrosion, de passivation) ; courbes j–E (branches anodique et cathodique, point de corrosion où $j_a = -j_c$) ; loi de Tafel en log j = f(E) ; loi de Faraday ($q = nF$) pour relier courant et quantité de métal dissous.

### Q15
> [!INDICATION]
> Règles usuelles : O à −II et H à +I dans ces composés ; le d.o. de Fe dans Fe₃O₄ est un d.o. moyen (oxyde mixte).

#### Solution
Fe(s) : 0 ; FeOOH(s) : +III ; Fe₃O₄(s) : +8/3 en moyenne (oxyde mixte FeO·Fe₂O₃ : un Fe(II) et deux Fe(III)).

### Q16
> [!INDICATION]
> Sur un diagramme E–pH, les frontières horizontales correspondent aux couples sans H⁺ (Fe²⁺/Fe, Fe³⁺/Fe²⁺) ; les autres ont une pente −0,06 m/n V/pH. Les oxydes sont stables en milieu basique, les ions dissous en milieu acide.

> [!INDICATION]
> Classer les cinq espèces par degré d'oxydation croissant (de bas en haut), puis, à degré égal ou voisin, placer l'espèce la plus basique aux pH les plus élevés. Une frontière verticale sépare deux espèces de même degré d'oxydation.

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
> [!INDICATION]
> En milieu fortement basique et sans O₂ dissous, le domaine voisin du fer métallique est celui de Fe₃O₄ : équilibrer Fe + H₂O → Fe₃O₄ + H₂.

#### Solution
$$\boxed{3\,\mathrm{Fe(s)} + 4\,\mathrm{H_2O(l)} = \mathrm{Fe_3O_4(s)} + 4\,\mathrm{H_2(g)}}$$

Demi-équations en milieu basique : $3\,\mathrm{Fe} + 8\,\mathrm{HO^-} = \mathrm{Fe_3O_4} + 4\,\mathrm{H_2O} + 8\,e^-$ (oxydation) et $8\,\mathrm{H_2O} + 8\,e^- = 4\,\mathrm{H_2} + 8\,\mathrm{HO^-}$ (réduction) ; la somme redonne l'équation-bilan ci-dessus.

### Q18
> [!INDICATION]
> Dans un béton sain, le pH interstitiel vaut ≈ 11,7 (Q4) : dans quel domaine du diagramme E–pH le fer se trouve-t-il alors ?

> [!INDICATION]
> Nommer le phénomène : un film d'oxyde/hydroxyde mince, adhérent et protecteur recouvre le métal.

#### Solution
À pH ≈ 11,7, l'oxydation du fer ne donne pas d'ions dissous mais des solides : Fe₃O₄(s) (domaine C, réaction de Q17), voire FeOOH(s) (domaine E) en présence de dioxygène. Ces oxydes forment sur l'armature un film mince, adhérent et protecteur qui isole le métal du milieu aqueux : la corrosion devient très lente. **Phénomène : la passivation de l'acier par le béton basique.** C'est la carbonatation (baisse du pH) qui fait perdre cette protection et peut initier la corrosion.

### Q19
> [!INDICATION]
> Deux phénomènes sur l'armature : oxydation de Fe en Fe²⁺ (branche anodique, j > 0) et réduction de l'eau en H₂ (branche cathodique, j < 0). Écrire les deux demi-équations.

> [!INDICATION]
> Le courant total dans l'armature est nul : E_cor est le potentiel pour lequel les deux densités de courant sont opposées. Les deux branches, de part et d'autre de l'axe, ne se coupent pas.

#### Solution
Branche du haut, anodique ($j > 0$, croissante avec $E$), oxydation du fer :

$$\mathrm{Fe = Fe^{2+} + 2\,e^-}$$

Branche du bas, cathodique ($j < 0$, qui part de $j = 0$ vers $E = -0{,}1$ V et plonge quand $E$ diminue), réduction de l'eau :

$$\mathrm{2\,H_2O + 2\,e^- = H_2 + 2\,HO^-}$$

L'armature n'est reliée à aucun circuit extérieur : le courant total est nul. Le potentiel de corrosion $E_{cor}$ est donc le potentiel pour lequel les deux densités de courant sont opposées :

$$j_a(E_{cor}) = -j_c(E_{cor}) = j_{cor}$$

Les deux branches ne se coupent pas (l'une est au-dessus de l'axe des potentiels, l'autre au-dessous). Sur la figure reproduite, on trace la verticale d'abscisse $E_{cor}$ pour laquelle les segments compris entre l'axe et chacune des branches ont la même longueur ; cette longueur commune est $j_{cor}$. $E_{cor}$ est inférieur à −0,1 V, potentiel où la branche cathodique rejoint l'axe.

### Q20
> [!INDICATION]
> Porter $\log|j|$ en fonction de $E$ : les points se répartissent sur deux droites de Tafel (régime anodique, régime cathodique).

> [!INDICATION]
> Prolonger les deux droites ; leur intersection donne E_cor (abscisse) et log j_cor (ordonnée).

#### Solution
Les trois premiers points (−0,7 ; −5,7), (−0,6 ; −5,5), (−0,5 ; −5,3) sont alignés sur la droite anodique de pente $+2$ V⁻¹ :

$$\log|j| = 2E - 4{,}3$$

Les trois derniers (−0,2 ; −5,7), (−0,1 ; −6,1), (0,0 ; −6,5) sont alignés sur la droite cathodique de pente $-4$ V⁻¹ :

$$\log|j| = -4E - 6{,}5$$

Intersection : $2E - 4{,}3 = -4E - 6{,}5$, soit $E = -0{,}37$ V, puis $\log|j| = -5{,}03$.

$$\boxed{E_{cor} \approx -0{,}37\ \mathrm{V}}$$

$$\boxed{j_{cor} \approx 9\cdot 10^{-6}\ \mathrm{A\cdot m^{-2}} \approx 1\cdot 10^{-5}\ \mathrm{A\cdot m^{-2}}}$$

> [!METHODE]
> En approximation de Tafel, $\log|j| = f(E)$ est linéaire par morceaux ; le point de corrosion est l'intersection des droites anodique et cathodique (méthode graphique standard).

### Q21
> [!INDICATION]
> Fe → Fe²⁺ + 2e⁻ : relier la densité de courant j_cor au flux molaire de Fe dissous (loi de Faraday, 2 électrons par atome).

> [!INDICATION]
> Flux molaire → perte de masse surfacique (× M) → perte de volume surfacique (÷ ρ) = −de/dt.

#### Solution
Flux molaire de Fe dissous : $j_{cor}/(2F)$ (mol·m⁻²·s⁻¹). Perte de masse surfacique : $M\,j_{cor}/(2F)$ ; perte d'épaisseur :

$$-\frac{de}{dt} = \frac{M\,j_{cor}}{2F\rho}$$

$$\boxed{\frac{de}{dt} = -\frac{M\,j_{cor}}{2F\rho}}$$

### Q22
> [!INDICATION]
> Convertir d'abord la densité de courant : 1,0 µA/cm² = 1,0·10⁻² A·m⁻². Puis appliquer la formule de Q21 avec M = 0,055 kg/mol, ρ = 8000 kg/m³, F = 96 500 C/mol.

> [!INDICATION]
> Convertir le résultat en m/an (1 an ≈ 3,15·10⁷ s), puis en µm/an.

#### Solution
Conversion de la densité de courant : $j_{cor} = 1{,}0\ \mathrm{\mu A\cdot cm^{-2}} = 1{,}0\cdot 10^{-2}\ \mathrm{A\cdot m^{-2}}$ (1 µA = 10⁻⁶ A et 1 cm² = 10⁻⁴ m²). Avec $M = 55\cdot 10^{-3}$ kg·mol⁻¹, $\rho = 8000$ kg·m⁻³ et $F = 96\,500$ C·mol⁻¹ :

$$\frac{de}{dt} = -\frac{55\cdot 10^{-3}\times 1{,}0\cdot 10^{-2}}{2\times 96\,500\times 8000} \approx -3{,}6\cdot 10^{-13}\ \mathrm{m\cdot s^{-1}}$$

Une année compte $365\times 24\times 3600 \approx 3{,}15\cdot 10^{7}$ s, d'où $3{,}6\cdot 10^{-13}\times 3{,}15\cdot 10^{7} \approx 1{,}1\cdot 10^{-5}$ m perdus par an :

$$\boxed{\frac{de}{dt} \approx -11\ \mathrm{\mu m\cdot an^{-1}}}$$

L'armature perd environ 11 µm d'épaisseur par an, soit de l'ordre du millimètre par siècle.

> [!PIEGE]
> Ne pas oublier le nombre d'électrons (2) dans la loi de Faraday, ni les conversions d'unités (µA/cm² → A/m², g/mol → kg/mol, m/s → m/an).

#### Compléments de cours — Partie D (oxydoréduction, diagramme E–pH, cinétique électrochimique)

**Degrés d'oxydation.** O à −II, H à +I ; d.o. moyen dans Fe₃O₄ : +8/3 (oxyde mixte FeO·Fe₂O₃).

**Diagramme potentiel-pH.** Construction : frontière entre deux espèces = courbe $E = E^\circ + \frac{0{,}06}{n}\log(\dots)$ ; horizontale si aucun H⁺ n'intervient (Fe²⁺/Fe, Fe³⁺/Fe²⁺), de pente $-0{,}06\,m/n$ V/pH sinon. Trois types de domaines : immunité (métal stable), corrosion (ions dissous Fe²⁺/Fe³⁺), passivation (oxydes solides Fe₃O₄, FeOOH protecteurs). À pH ≈ 11,7 (béton sain), le fer est passivé.

**Courbes j–E et corrosion.** En milieu aqueux, l'armature est le siège de deux demi-réactions couplées : oxydation de Fe (branche anodique) et réduction de l'eau ou du dioxygène (branche cathodique). Le point de fonctionnement (E_cor, j_cor) est celui où les deux densités de courant sont opposées, $j_a = -j_c$ (potentiel mixte). En approximation de Tafel, $\log|j|$ est linéaire en $E$ de part et d'autre : tracer les droites et lire leur intersection (Q20 : E_cor ≈ −0,37 V, j_cor ≈ 10⁻⁵ A·m⁻²).

**Loi de Faraday et perte d'épaisseur.** Pour Fe → Fe²⁺ + 2e⁻, $j = 2F\times$ (flux molaire de Fe dissous), d'où $-de/dt = M j/(2F\rho)$. Application (Q22) : pour $j_{cor} = 1{,}0$ µA·cm⁻² $= 10^{-2}$ A·m⁻², environ 11 µm/an, soit de l'ordre du millimètre par siècle : une corrosion lente mais significative à l'échelle de la durée de vie d'un ouvrage.

## Bilan

**Méthodes à retenir** :

- Stœchiométrie : réactif limitant = plus petit $n_i/\nu_i$ ; état final par $n_f = n_i - \nu_i\xi$ (Q1). En calorimètre adiabatique à P constante, $\Delta H = 0$ et le cycle de Hess donne $\Delta_r H^\circ$ (Q2 : ≈ −13 kJ/mol).
- Titrage acide fort/base forte : $K^\circ = 10^{14}$, pH_eq = 7,00 (Q3, Q6) ; conductimétrie : comparer les $\Lambda^\circ$ des ions consommés/apportés pour prévoir le sens de variation de σ (Q5) ; pH de la solution titrée par la relation à l'équivalence $[\mathrm{HO^-}]_0 = cV_e/V_0$, avec $V_e$ lu sur la courbe (Q4 : pH ≈ 11,7).
- Acido-basicité : frontière à pH = pKa, espèce prédominante selon le pH (Q8) ; précipitation : $\Delta_r G^\circ = \Delta_r H^\circ - T\Delta_r S^\circ < 0$ et $K^\circ = e^{-\Delta_r G^\circ/RT} \gg 1$ (Q9) ; Van't Hoff pour Ks(T) (Q10 : calcite plus soluble à froid).
- Structure : configurations électroniques (Klechkowski/Pauli/Hund, Q7), Lewis + VSEPR (CO₃²⁻ trigonal plan, apolaire, Q12), volume formulaire $M/(\rho N_A)$ et maille hexagonale (Q13–Q14 : +12 % de volume à la carbonatation).
- Oxydoréduction et corrosion : d.o. (Q15), diagramme E–pH (Q16–Q18 : immunité/corrosion/passivation, passivation du béton sain), courbes j–E et Tafel en log j = f(E) (Q19–Q20 : E_cor ≈ −0,37 V, j_cor ≈ 10⁻⁵ A·m⁻²), loi de Faraday pour la perte d'épaisseur $de/dt = -M j/(2F\rho)$ (Q21–Q22 : ≈ −11 µm/an pour 1,0 µA·cm⁻²).

**Pré-requis à revoir** : tableaux d'avancement et premier principe, acido-basicité (pKa, Ks, Ke), thermochimie ($\Delta_r G^\circ$, Van't Hoff), configurations électroniques, Lewis/VSEPR, cristallographie (maille, volume formulaire), oxydoréduction, diagrammes E–pH, courbes courant-potentiel.

**Questions classiques transposables à d'autres sujets** : Q1–Q2 (bilan de matière + calorimétrie), Q4 (pH déduit d'un volume équivalent), Q5–Q6 (allure de titrage suivi par conductimétrie/pH-métrie), Q8–Q9 (diagramme de prédominance + constante d'équilibre), Q10 (Van't Hoff), Q12 (Lewis/VSEPR et polarité), Q13–Q14 (volume formulaire, expansion volumique à la carbonatation), Q16–Q18 (lecture de diagramme E–pH, passivation), Q20 (Tafel graphique), Q21–Q22 (loi de Faraday appliquée à la corrosion).
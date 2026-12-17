# Mines-Ponts PC — Chimie 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Chimie du concours Mines-Ponts, filière PC, session 2016 (4 h, 21 pages, calculette et ordinateur interdits). Le sujet comporte **deux parties indépendantes** et **63 questions** :

- **Partie I — L'urée** (Q1–Q32) : A) structure de Lewis, mésomérie, solubilité, enthalpie de formation par les liaisons (Q1–Q4) ; B) thermodynamique de la formation industrielle 2 NH₃(g) + CO₂(g) ⇌ urée(s) + H₂O(l) : Δ_rH°, Δ_rS°, Δ_rG°, K°, température d'inversion, effets de T et P, calcul de pression pour un rendement de 90 % (Q5–Q10) ; C) décomposition aqueuse acide de l'urée : mécanismes (cyanate vs carbamate), AEQS, loi de vitesse, protocole de burette pH-stat (Q11–Q21) ; D) électrolyse en milieu basique, électrocatalyse au nickel, coût du kg de H₂ (Q22–Q25) ; E) reformage vapeur de l'urée, lecture de documents de procédé (Q26–Q32) ;
- **Partie II — Synthèse du (±)-2-thiocyanatoneopupukeanane** (Q33–Q63) : stéréochimie (Q33–Q36), Diels-Alder et contrôle orbitalaire par les OM frontières avec tableaux de coefficients (Q37–Q41), RMN (Q42), solvants aprotiques polaires et énolates (Q43–Q50), puis suite de la synthèse : allylation, contrôle cinétique/thermodynamique, addition de Grignard, réarrangement semipinacolique, Wacker-Tsuji, aldolisation, réduction, mésylation, substitution par SCN⁻ (Q51–Q63).

**Notions du programme mobilisées** : thermochimie (Hess, liaisons, enthalpie libre, équilibre chimique, van 't Hoff, Le Chatelier), cinétique chimique (mécanismes, AEQS, loi de vitesse), acido-basicité (pK_a, pH-stat), oxydoréduction et électrochimie (piles/électrolyse, courbes intensité-potentiel, électrocatalyse), chimie organique (stéréochimie CIP, mésomérie, Diels-Alder, OM de Hückel, RMN, énolates, organomagnésiens, réarrangements, catalyse acide, substitution nucléophile).

**Difficulté et gestion du temps** : 4 h pour 63 questions (~4 min/question en moyenne) ; la partie I est très calculatoire et balisée (Q3, Q5–Q7, Q10, Q16–Q18, Q22, Q25 rapportent vite), la partie II est plus conceptuelle mais longue (mécanismes). Questions abordables à ne pas manquer : Q1–Q2, Q5–Q7, Q12, Q19–Q20, Q22, Q33–Q34, Q37–Q38, Q42–Q45.

**Limite de la source** : extraction texte sans OCR ; structures 3D, figures de l'article Dupont et documents 1–3 en images. Pour ces questions, la méthode est donnée et la réponse déductible du texte, avec la limite signalée (voir la revue).

## Partie I — L'urée

**Rappel de cours — thermochimie.** Loi de Hess : $\Delta_r H^\circ = \sum \nu_i \Delta_f H^\circ(\text{produits}) - \sum \nu_i \Delta_f H^\circ(\text{réactifs})$. Par les liaisons : $\Delta_r H^\circ = \sum D(\text{liaisons rompues}) - \sum D(\text{liaisons formées})$, en passant par les atomes gazeux (sublimation/dissociation). Équilibre : $\Delta_r G^\circ = \Delta_r H^\circ - T\Delta_r S^\circ$, $K^\circ = \exp(-\Delta_r G^\circ/RT)$, van 't Hoff $\frac{d\ln K^\circ}{dT} = \frac{\Delta_r H^\circ}{RT^2}$, critère d'évolution $Q_r$ vs $K^\circ$ (à l'équilibre $Q_r = K^\circ$). Activités des solides/liquides purs : 1.

### A — Structure

### Q1
> [!INDICATION]
> Compter les électrons de valence de $\mathrm{CH_4N_2O}$ et répartir les liaisons ; placer les doublets non liants sur O et N.

> [!INDICATION]
> Pour les formes mésomères : faire partir un doublet de N vers le C=O (charge + sur N, charge − sur O) ; il y a deux N, donc deux formes zwitterioniques.

#### Solution
Formule de Lewis de l'urée $\mathrm{OC(NH_2)_2}$ : C doublement lié à O (deux doublets non liants sur O), simplement lié aux deux N (un doublet non liant et deux liaisons N–H par N). Formes mésomères :

$$\mathrm{H_2N-C(=O)-NH_2 \leftrightarrow H_2N-C(-O^-)=NH_2^+ \leftrightarrow H_2N^+-C(-O^-)=NH_2}$$

Les liaisons C–N ont un **caractère partiel de double liaison** (planéité du groupement amide).

> [!METHODE]
> Une mésomérie N→C=O existe dès qu'un hétéroatome à doublet (N, O) est voisin d'un carbonyle : c'est le cas de tous les amides.

### Q2
> [!INDICATION]
> Quels groupes de l'urée peuvent créer des liaisons hydrogène avec l'eau, et dans quel sens (donneur/accepteur) ?

> [!INDICATION]
> Compter les H liés à un hétéroatome (donneurs) et les doublets de l'oxygène (accepteur) : combien de liaisons H par molécule d'urée au maximum ?

#### Solution
L'urée possède **4 H donneurs** (deux NH₂) et **un O accepteur** (C=O) : elle forme avec l'eau un réseau dense de liaisons H, d'où une solubilité élevée (119 g/100 g d'eau à 25 °C, ≈ 20 mol/L).

### Q3
> [!INDICATION]
> Construire un cycle de Hess : éléments standards → atomes gazeux → urée gazeuse → urée solide. Quelles données utiliser à chaque étape (sublimation du carbone, dissociation des diatomiques, enthalpies de liaisons, enthalpie de sublimation de l'urée) ?

> [!INDICATION]
> Attention : 1 mol d'urée $\mathrm{CH_4N_2O}$ contient 4 N–H, 2 C–N, 1 C=O ; les réactifs élémentaires sont 1 C(s), 2 H₂, 1 N₂, ½ O₂.

#### Solution

$$\Delta H_1 = 720 + 2\times 431 + 946 + \tfrac{1}{2}\times 494 = 2775\ \mathrm{kJ\cdot mol^{-1}}$$

$$\Delta H_2 = 4\times 389 + 2\times 293 + 735 = 2877\ \mathrm{kJ\cdot mol^{-1}}$$

$$\Delta_f H^\circ(\text{urée(g)}) = 2775 - 2877 = -102\ \mathrm{kJ\cdot mol^{-1}}$$

$$\boxed{\Delta_f H^\circ(\text{urée(s)}) = -102 - 110 = -212\ \mathrm{kJ\cdot mol^{-1}}}$$

### Q4
> [!INDICATION]
> Comparer la valeur expérimentale (−333,2 kJ/mol) à la valeur calculée : que vaut l'écart, et quelle interaction non prise en compte par les liaisons simples l'explique ?

#### Solution
$$-333{,}2 - (-212) = -121\ \mathrm{kJ\cdot mol^{-1}}$$

L'urée est plus stable d'environ 120 kJ/mol que l'additivité des liaisons simples : **stabilisation par mésomérie** (C–N partiellement doubles, Q1) et liaisons H à l'état solide.

> [!PIEGE]
> Ne pas oublier l'enthalpie de sublimation de l'urée (110 kJ/mol) : les enthalpies de liaisons donnent la forme gazeuse.

### B — Réaction de formation de l'urée

**Rappel de cours.** $\Delta_r G^\circ = \Delta_r H^\circ - T\Delta_r S^\circ$ ; $\Delta_r G^\circ = -RT\ln K^\circ$ ; $T_i = \Delta_r H^\circ/\Delta_r S^\circ$ ; pour $aA(g) + bB(g) \rightleftharpoons$ produits condensés, $Q_r = (p^\circ)^{a+b}/(p_A^a p_B^b)$.

### Q5
> [!INDICATION]
> Appliquer la loi de Hess à la réaction de formation avec les $\Delta_f H^\circ$ du tableau (ne pas oublier que l'urée et l'eau sont condensées, NH₃ et CO₂ gazeux).

#### Solution
$$\boxed{\Delta_r H^\circ = -333{,}2 - 285{,}8 + 2\times 46{,}1 + 393{,}5 = -133{,}3\ \mathrm{kJ\cdot mol^{-1}}}$$

Réaction **exothermique**.

### Q6
> [!INDICATION]
> $\Delta_r S^\circ$ se calcule avec les entropies standards molaires du tableau ; compter les moles de gaz de part et d'autre.

> [!INDICATION]
> 3 mol de réactifs gazeux donnent des produits condensés : le signe de ΔrS° et son ordre de grandeur se lisent directement.

#### Solution
$$\boxed{\Delta_r S^\circ = 104{,}6 + 69{,}9 - 2\times 192{,}3 - 213{,}6 = -423{,}7\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}}$$

Très négatif : 3 mol de gaz → 0 mol de gaz (produits condensés).

### Q7
> [!INDICATION]
> $\Delta_r G^\circ(298) = \Delta_r H^\circ - 298\,\Delta_r S^\circ$, puis $K^\circ = \exp(-\Delta_r G^\circ/RT)$. Pour 50 °C (323 K) : recalculer $\Delta_r G^\circ$ (grandeurs supposées constantes) puis K°. Pour $T_i$ : écrire $\Delta_r G^\circ(T_i) = 0$.

> [!INDICATION]
> R = 8,3 J·K⁻¹·mol⁻¹ (donnée de l'énoncé) ; K°(323 K) se retrouve aussi par van 't Hoff entre 298 K et 323 K.

#### Solution
$$\Delta_r G^\circ(298\ \mathrm{K}) = -133\,300 + 298\times 423{,}7 = -7{,}0\ \mathrm{kJ\cdot mol^{-1}}$$

$$\boxed{K^\circ(298\ \mathrm{K}) = \exp(7037/(8{,}3\times 298)) \approx 17 > 1}$$

$\Delta_r G^\circ < 0$ à 298 K : réaction favorisée dans le sens direct.

$$\Delta_r G^\circ(323\ \mathrm{K}) = -133\,300 + 323\times 423{,}7 = +3{,}6\ \mathrm{kJ\cdot mol^{-1}}$$

$$\boxed{K^\circ(323\ \mathrm{K}) \approx 0{,}27 < 1}$$

$$\boxed{T_i = \frac{-133\,300}{-423{,}7} \approx 315\ \mathrm{K}\ (42\ ^\circ\mathrm{C})}$$

> [!METHODE]
> Température d'inversion : $T_i = \Delta_r H^\circ/\Delta_r S^\circ$ (avec $\Delta_r G^\circ = \Delta_r H^\circ - T\Delta_r S^\circ = 0$) ; en dessous, $K^\circ > 1$ si $\Delta_r H^\circ < 0$ et $\Delta_r S^\circ < 0$... ici les deux sont négatifs, donc $K^\circ > 1$ seulement en dessous de $T_i$.

### Q8
> [!INDICATION]
> Signe de $\Delta_r H^\circ$ et loi de van 't Hoff $\frac{d\ln K^\circ}{dT} = \frac{\Delta_r H^\circ}{RT^2}$ ; relier au principe de Le Chatelier.

> [!INDICATION]
> Une réaction exothermique « résiste » à une élévation de température : dans quel sens l'équilibre est-il déplacé ?

#### Solution
$\Delta_r H^\circ < 0$ donc $\frac{d\ln K^\circ}{dT} < 0$ : **K° diminue quand T augmente** ; au-delà de $T_i$, $K^\circ < 1$. Une augmentation de T déplace l'équilibre en sens **rétrograde** (vers NH₃ + CO₂), comme le prévoit Le Chatelier pour une réaction exothermique.

### Q9
> [!INDICATION]
> Écrire $Q_r$ avec les pressions partielles $p_i = x_i P_{tot}$ ; à avancement fixé, quelle est la puissance de $P_{tot}$ dans $Q_r$ ? Conclure par comparaison avec $K^\circ$.

#### Solution
$$Q_r = (p^\circ)^3\,\frac{(n_{gaz})^3}{n_{\mathrm{NH_3}}^2\, n_{\mathrm{CO_2}}\, P_{tot}^3} \propto P_{tot}^{-3}$$

Augmenter $P_{tot}$ diminue $Q_r$ : si $Q_r < K^\circ$, évolution en sens direct → la pression favorise la **formation d'urée** (3 mol gaz → 0).

### Q10
> [!INDICATION]
> Bilan de matière à $\xi_e$ : $n_{\mathrm{NH_3}} = 5-2\xi_e$, $n_{\mathrm{CO_2}} = 2-\xi_e$, $n_{gaz} = 7-3\xi_e$. Rendement 90 % sur le réactif limitant CO₂ → $\xi_e = 1{,}8$ mol. Résoudre $K^\circ(323) = Q_r$ en $P_{tot}$, puis relier pression initiale et pression d'équilibre à V et T constants ($P \propto n_{gaz}$).

> [!INDICATION]
> Vérifier d'abord quel réactif est limitant (5 mol NH₃ pour 2 mol CO₂, coefficients 2:1) ; à V et T constants, $P_{initiale}/P_{tot} = n_{gaz,init}/n_{gaz,eq}$.

#### Solution
$$K^\circ = (p^\circ)^3\,\frac{(7-3\xi_e)^3}{(5-2\xi_e)^2\,(2-\xi_e)\,P_{tot}^3}$$

Avec $\xi_e = 1{,}8$ et $K^\circ \approx 0{,}27$ :

$$0{,}27 = \frac{1{,}6^3}{1{,}4^2\times 0{,}2\times (P_{tot}/\mathrm{bar})^3} \Rightarrow \boxed{P_{tot} \approx 3{,}4\ \mathrm{bar}}$$

$$\boxed{P_{initiale} = 3{,}4\times\frac{7}{1{,}6} \approx 15\ \mathrm{bar}}$$

> [!PIEGE]
> Ne pas confondre pression à l'équilibre (3,4 bar, celle qui intervient dans $Q_r$) et pression initiale (≈ 15 bar, 7 mol de gaz dans le même volume) : à V et T constants, $P \propto n_{gaz}$.

> [!PIEGE]
> L'urée et l'eau produites sont condensées : elles n'apparaissent pas dans $Q_r$ (activité 1) et ne comptent plus dans les moles de gaz.

### C — Décomposition de l'urée dans l'eau

**Rappel de cours — cinétique.** Mécanisme élémentaire (1) $\mathrm{U \rightleftharpoons NCO^- + NH_4^+}$ ($k_1$, $k_{-1}$), (2) $\mathrm{NCO^- + 2H^+ + H_2O \rightarrow NH_4^+ + CO_2}$ ($k_2$). AEQS sur l'intermédiaire : $\frac{d[\mathrm{NCO^-}]}{dt} \approx 0$. Acido-basicité : $\frac{[\mathrm{A^-}]}{[\mathrm{AH}]} = 10^{pH - pK_a}$.

### Q11
> [!INDICATION]
> Quels produits de la décomposition de l'urée sont gazeux à température ambiante ?

#### Solution
**NH₃(g)** et **CO₂(g)** pourraient s'échapper si le système n'était pas fermé.

### Q12
> [!INDICATION]
> L'ion cyanate $\mathrm{NCO^-}$ est linéaire ; répartir les électrons de valence (5 + 4 + 6 + 1) en respectant la règle de l'octet, puis écrire les formes de résonance. Où porte la charge négative dans la forme la plus stable ?

> [!INDICATION]
> Dans la forme la plus stable, la charge négative est portée par l'atome le plus électronégatif (règle générale des mésomères).

#### Solution
$$\mathrm{[:N{\equiv}C-O:]^- \leftrightarrow [:N=C=O:]^-}$$

Forme majoritaire $\mathrm{N{\equiv}C-O^-}$ : charge − sur O (plus électronégatif).

### Q13
> [!INDICATION]
> En milieu acide, le carbonyle de l'urée est protoné ; quelle liaison se rompt ensuite pour libérer NH₃ et former HNCO, puis NCO⁻ ?

> [!INDICATION]
> Un bon groupe partant (NH₃) quitte le carbone électrophile (C=O protoné) ; le fragment restant HNCO est stabilisé par résonance (Q12).

#### Solution
1) protonation de O du C=O par H⁺ ; 2) hétérolyse C–N, départ de NH₃ (→ NH₄⁺), formation de HNCO ; 3) déprotonation de HNCO en NCO⁻. Bilan : $\mathrm{OC(NH_2)_2 \rightleftharpoons NCO^- + NH_4^+}$, facilité par la résonance de NCO⁻.

### Q14
> [!INDICATION]
> Hypothèse carbamate : l'eau attaque le carbonyle de l'urée ; quelle liaison se rompt ensuite ? Quels produits (carbamate + ammonium), et comment le carbamate redonne-t-il CO₂ en milieu acide ?

#### Solution
Attaque nucléophile de H₂O sur C=O, rupture C–N (départ de NH₃ → NH₄⁺), formation d'acide carbamique déprotoné en $\mathrm{H_2NCOO^-}$ :

$$\mathrm{OC(NH_2)_2 + H_2O \rightleftharpoons H_2NCOO^- + NH_4^+}$$

puis $\mathrm{H_2NCOO^- + 2\,H^+ \rightarrow NH_4^+ + CO_2}$.

### Q15
> [!INDICATION]
> Les deux intermédiaires précipitent avec Ag⁺ : il faut donc identifier le précipité (AgNCO vs carbonate d'argent), ou piéger sélectivement l'un des deux (lequel réagit avec un alcool ?).

#### Solution
Protocole : ajouter AgNO₃ en cours de réaction et identifier le précipité par IR (bande $\nu(\mathrm{C{\equiv}N})$ ≈ 2170 cm⁻¹ pour AgNCO) ou dosage de N ; ou bien ajouter du méthanol, qui piège NCO⁻ en méthylcarbamate $\mathrm{H_2NCOOCH_3}$ (identifiable en RMN) sans réagir avec le carbamate.

### Q16
> [!INDICATION]
> Écrire la vitesse des deux étapes élémentaires ; appliquer l'AEQS au cyanate pour exprimer [NCO⁻] en fonction de u, n, h ; la vitesse de formation de CO₂ est celle de l'étape 2.

> [!INDICATION]
> Mettre le résultat sous la forme $v = k_1 u/(1 + (k_{-1}/k_2)(n/h))$.

> [!INDICATION]
> Interprétation : à $n/h$ fixé, $v$ est proportionnelle à $u$ (ordre 1 en urée) ; NH₄⁺ inhibe la réaction (dénominateur).

#### Solution
AEQS : $k_1 u = k_{-1} n\,[\mathrm{NCO^-}] + k_2 h\,[\mathrm{NCO^-}]$, donc $[\mathrm{NCO^-}] = \frac{k_1 u}{k_{-1} n + k_2 h}$ et :

$$\boxed{v = \frac{dc}{dt} = \frac{k_1 k_2\, u\, h}{k_{-1} n + k_2 h} = \frac{k_1 u}{1 + \frac{k_{-1}}{k_2}\frac{n}{h}}}$$

> [!METHODE]
> AEQS : pour un intermédiaire réactionnel très réactif, poser $d[\text{intermédiaire}]/dt \approx 0$, exprimer sa concentration en fonction des réactifs, et reporter dans la vitesse de l'étape suivante. Ici, à $n/h$ grand, $v \approx k_1 u$ (étape 1 limitante) ; à $n/h$ petit, $v \approx (k_1 k_2/k_{-1})\,u h/n$.

### Q17
> [!INDICATION]
> Rôle de chaque élément du protocole : burette automatique (pH), NH₄Cl en grand excès, faible quantité d'urée et mesure en début de réaction (faible avancement), volume quasi constant.

#### Solution
$h$ constante (burette pH-stat) ; $n$ constante (NH₄Cl 0,5–1 mol/L >> urée ≈ 0,01 mol/L après mélange) ; $u$ quasi constante (faible avancement, $\Delta u = c \ll u$) ; volume quasi constant.

### Q18
> [!INDICATION]
> À u, n, h constantes, intégrer $dc/dt$ avec $c(0) = 0$ : que vaut la pente de c(t) ?

> [!INDICATION]
> C'est une cinétique d'ordre 1 en urée à u, n, h fixées : la concentration en CO₂ croît linéairement.

#### Solution
$$\boxed{c(t) = \frac{k_1 k_2\, u\, h}{k_{-1} n + k_2 h}\, t}$$

$c$ linéaire en $t$.

### Q19
> [!INDICATION]
> Comparer le pH de l'expérience (3,6–5,2) à $pK_{a1}(\mathrm{CO_2,H_2O/HCO_3^-}) = 6{,}4$ et à $pK_a(\mathrm{NH_4^+/NH_3}) = 9{,}2$ ; utiliser $\frac{[\mathrm{A^-}]}{[\mathrm{AH}]} = 10^{pH-pK_a}$.

#### Solution
$\frac{[\mathrm{HCO_3^-}]}{[\mathrm{CO_2}]} = 10^{pH-6{,}4} \leq 10^{-1{,}2} \approx 0{,}06$ : CO₂ dissous surtout sous forme **CO₂(aq)**. $\frac{[\mathrm{NH_3}]}{[\mathrm{NH_4^+}]} = 10^{pH-9{,}2} \leq 10^{-4}$ : **NH₃ négligeable** devant NH₄⁺.

### Q20
> [!INDICATION]
> Écrire la réaction nette en milieu acide (NH₃ protonée, CO₂ non dissocié) : combien de H⁺ consommés par CO₂ formé ? La burette compense exactement cette consommation.

> [!INDICATION]
> Utiliser les résultats de Q19 : à pH 3,6–5,2, tout l'azote ammoniacal est sous forme NH₄⁺ et le carbone inorganique dissous est CO₂(aq).

#### Solution
$$\mathrm{U + 2\,H^+ + H_2O \rightarrow 2\,NH_4^+ + CO_2}$$

$$\boxed{h_{aj} = 2\,c}$$

### Q21
> [!INDICATION]
> Inverser l'expression de v (Q16) pour faire apparaître $u/v$ en fonction de $n/h$ ; quelle droite tracer, et que donnent son ordonnée à l'origine et sa pente ?

#### Solution
$$\frac{u}{v} = \frac{1}{k_1} + \frac{k_{-1}}{k_1 k_2}\,\frac{n}{h}$$

Le graphe $u/v = f(n/h)$ est une droite : ordonnée à l'origine $1/k_1$ → **$k_1$** ; pente $(k_{-1}/k_2)/k_1$ → **$k_{-1}/k_2$**.

### D — Conversion électrolytique de l'urée en dihydrogène

**Rappel de cours — électrochimie.** En milieu basique, l'oxydation de l'urée (N à l'état −III dans NH₂, 0 dans N₂ : 6 e⁻) donne N₂ et CO₃²⁻ ; la réduction de l'eau donne H₂. Tension de cellule = $E_{cathode} - E_{anode}$ ; énergie $W = nFU$ ; 1 kWh = 3,6 MJ.

### Q22
> [!INDICATION]
> Équilibrer la demi-réaction anodique en milieu basique (OH⁻ à gauche, H₂O à droite) ; à la cathode, c'est l'eau qui est réduite. Combiner (×3) pour annuler les électrons. Quel avantage énergétique par rapport à l'électrolyse de l'eau (comparer les tensions de décomposition) ?

> [!INDICATION]
> Degrés d'oxydation : dans l'urée, N est à −III (comme dans NH₃) et passe à 0 dans N₂ ; C reste à +IV (carbonate). Compter les électrons : 6 par urée, 2 par H₂.

#### Solution
Anode ($E^\circ = -0{,}46$ V/ENH) :

$$\mathrm{CO(NH_2)_2 + 8\,OH^- \rightarrow N_2 + CO_3^{2-} + 6\,H_2O + 6\,e^-}$$

Cathode ($E^\circ = -0{,}83$ V/ENH) :

$$\mathrm{2\,H_2O + 2\,e^- \rightarrow H_2 + 2\,OH^-}$$

$$\boxed{\mathrm{CO(NH_2)_2 + 2\,OH^- \rightarrow N_2 + CO_3^{2-} + 3\,H_2}}$$

Tension théorique : $0{,}37$ V contre $1{,}23$ V pour l'eau : **économie d'énergie × ~3**.

> [!METHODE]
> Pour écrire une demi-équation en milieu basique : équilibrer O avec OH⁻, H avec H₂O, puis les charges avec e⁻. À la cathode en milieu basique, c'est toujours l'eau (et non H⁺) qui est réduite en H₂.

### Q23
> [!INDICATION]
> Où trouve-t-on le couple Ni(OH)₂/NiOOH en électrochimie appliquée ?

#### Solution
Accumulateurs alcalins **Ni-Cd** et **Ni-MH** (électrode positive : $\mathrm{Ni(OH)_2 + OH^- \rightleftharpoons NiOOH + H_2O + e^-}$).

### Q24
> [!INDICATION]
> NiOOH oxyde l'urée et se réduit en Ni(OH)₂ (demi-réaction : NiOOH + H₂O + e⁻ → Ni(OH)₂ + OH⁻, ×6) ; sommer avec l'oxydation anodique de l'urée. La régénération de NiOOH se fait électrochimiquement à l'anode.

#### Solution
$$\boxed{\mathrm{CO(NH_2)_2 + 6\,NiOOH + 2\,OH^- \rightarrow N_2 + CO_3^{2-} + 6\,Ni(OH)_2}}$$

$$\boxed{\mathrm{6\,Ni(OH)_2 + 6\,OH^- \rightarrow 6\,NiOOH + 6\,H_2O + 6\,e^-}}$$

### Q25
> [!INDICATION]
> Compter les électrons par mol de H₂ (2 F), calculer l'énergie par mol de H₂ à 1,5 V, convertir en kWh, appliquer le prix au kWh, puis passer au kg (500 mol).

> [!INDICATION]
> 1 kWh = 3,6 MJ ; 1 kg de H₂ = 500 mol (M = 2 g/mol). Le rendement de 100 % est supposée : aucun surcoût de rendement.

#### Solution
$$W = 2FU = 2\times 96\,500\times 1{,}5 = 0{,}0804\ \mathrm{kWh\cdot mol^{-1}}$$

$$\boxed{\text{prix} = 500\times 0{,}0804\times 0{,}10 \approx 4{,}0\ \text{€\cdot kg}^{-1}\ \text{de H}_2}$$

### E — Production de dihydrogène par reformage de l'urée en phase vapeur

**Rappel de cours — procédés.** Reformage vapeur, gaz à l'eau (WGS) $\mathrm{CO + H_2O \rightleftharpoons CO_2 + H_2}$, réaction de Boudouard, piégeage de CO₂ par CaO, Le Chatelier et effet de la pression (nombre de moles de gaz). ΔH ratio = coût enthalpique par mol H₂ / 285,8 kJ.

### Q26
> [!INDICATION]
> Le procédé vise à transformer l'urée et l'eau en H₂ (plus N₂ et CO₂) ; écrire le bilan atomique (C, N, H, O) avec S:C = 1. Vérifier que le ΔH ratio < 1 avec les ΔfH° de l'énoncé.

> [!INDICATION]
> S:C = rapport molaire H₂O/urée ; à S:C = 1, équilibrer C, N, O puis placer les H restants en H₂. ΔH ratio = ΔrH°/(3 × 285,8 kJ/mol).

#### Solution
$$\boxed{\mathrm{CO(NH_2)_2(g) + H_2O(g) \rightarrow N_2 + CO_2 + 3\,H_2}}$$

$\Delta_r H^\circ = +225{,}5$ kJ pour 3 H₂ → ≈ 75 kJ/mol H₂ → ΔH ratio ≈ 0,26 < 1 (viable).

### Q27
> [!INDICATION]
> Quelles réactions secondaires consomment H₂, produisent du carbone (coke) ou laissent de l'ammoniac ? (Boudouard, méthanation, décomposition incomplète.)

#### Solution
À éviter : formation de **C(s)** (Boudouard $2\,\mathrm{CO \rightarrow C + CO_2}$, $\mathrm{CO + H_2 \rightarrow C + H_2O}$) qui désactive le catalyseur ; **méthanation** $\mathrm{CO + 3H_2 \rightarrow CH_4 + H_2O}$ qui consomme H₂ ; **NH₃ non décomposé** (perte de H₂ potentiel).

### Q28
> [!INDICATION]
> S:C = rapport molaire eau/urée. Rôle de l'excès d'eau sur le WGS et sur le coke ; mais coût de la vaporisation de l'excès d'eau sur le bilan enthalpique.

#### Solution
S:C ↑ → rendement en H₂ ↑ (WGS déplacé, C gazéifié) mais ΔH ratio ↑ (vaporisation de l'excès d'eau) : **compromis**.

### Q29
> [!INDICATION]
> Lire sur les figures 6(a) et 6(b) (images) les courbes à T fixée : rendement H₂ et ΔH ratio en fonction de S:C. Quelles tendances Q28 prédit-il ?

#### Solution
Allure expliquée (figures non lisibles dans la source texte) : rendement H₂ croissant avec S:C puis plateau ; ΔH ratio croissant avec S:C. Valeurs à lire sur les figures originales.

### Q30
> [!INDICATION]
> Sur la figure 1, lire le rendement en H₂ en fonction de T. Quelles réactions endothermiques sont déplacées quand T augmente (van 't Hoff) ?

#### Solution
Allure expliquée : à basse T, hydrolyse dominante (NH₃ + CO₂), peu de H₂ ; quand T augmente, décomposition de NH₃, WGS et reformage (endothermiques) sont favorisés → rendement H₂ croissant, puis plateau à haute T. (Figure image, valeurs non lisibles.)

### Q31
> [!INDICATION]
> Que fait CaO(s) avec CO₂ ? Quel effet sur les équilibres par Le Chatelier ? Et sur le bilan thermique (carbonatation exothermique) ?

#### Solution
$\mathrm{CaO + CO_2 \rightarrow CaCO_3}$ : piégeage du CO₂ → déplacements des équilibres vers H₂ (rendement ↑, sélectivité ↑), avec un apport thermique (exothermique).

### Q32
> [!INDICATION]
> Choisir T, S:C, P, CaO, catalyseur en hiérarchisant : rendement H₂, ΔH ratio < 1, pas de C(s), coûts (eau, CaO).

#### Solution
T élevée (équilibres endothermiques, sans domaine du coke) ; S:C > 1 modéré (compromis rendement/coût) ; CaO ajouté (piégeage CO₂) ; P modérée (2 mol → 4 mol de gaz) ; catalyseur Ni. Justifications par Q26–Q31.

## Partie II — Synthèse du (±)-2-thiocyanatoneopupukeanane

**Rappel de cours — stéréochimie.** Isomères de constitution vs stéréoisomères ; carbone asymétrique (4 substituants différents) ; règles CIP (priorité au Z le plus grand, puis comparaison atome par atome) ; descripteurs R/S ; pouvoir rotatoire et énantiomères (+) / (−) ; mélange racémique optiquement inactif.

### Q33
> [!INDICATION]
> Comparer les formules/squelettes des deux molécules : même formule brute et même enchaînement du squelette, ou non ?

> [!INDICATION]
> Même molécule de base, substituant –SCN placé sur deux carbones différents : penser à la nomenclature (numéros 2 et 4).

#### Solution
Même squelette neopupukeanane (motif isotwistane), groupe –SCN en C2 vs C4 : **isomères de position** (de constitution).

### Q34
> [!INDICATION]
> Que signifie le préfixe « (−) » devant le nom d'une molécule chirale ?

#### Solution
La molécule est **lévogyre** : pouvoir rotatoire négatif ($[\alpha]_D < 0$), elle dévie le plan de polarisation vers la gauche. C'est l'énantiomère (−).

### Q35
> [!INDICATION]
> Un carbone est asymétrique s'il porte 4 substituants différents. Pour C2 : quels sont ses 4 substituants ? Pour les autres carbones du squelette : comparer les deux chemins de parcours du cycle.

#### Solution
**C2** est asymétrique (H, –SCN, chemins via C1 et C3 différents). Les autres carbones asymétriques sont les atomes du squelette dont les deux chemins de cycle diffèrent (lecture sur la structure 3D — signalée dans la revue).

### Q36
> [!INDICATION]
> Règles CIP en C2 : 1 = atome lié de Z le plus grand (lequel ?), 4 = H ; pour départager C1 et C3, comparer les atomes voisins (C,C,C vs C,H,H).

> [!INDICATION]
> Placer H en arrière et lire le sens 1 → 2 → 3 sur la figure 3D de l'énoncé.

#### Solution
Priorités : **1 = SCN** (S, Z = 16), **2 = C1** (lié à C,C,C), **3 = C3** (CH₂), **4 = H**. Sur la représentation de l'énoncé (H en arrière), 1 → 2 → 3 est dans le sens direct :

$$\boxed{\text{C2 est } S}$$

(la lettre dépend de l'orientation de la figure 3D — méthode CIP indépendante ; limite signalée dans la revue).

**Rappel de cours — Diels-Alder et orbitales frontières.** Cycloaddition [4+2] concertée, diène s-cis, addition syn, approche endo favorisée par interaction orbitale secondaire ; contrôle orbitalaire : interaction HO(diénophile pauvre)–BV... plus précisément interaction dominante entre la HO du diène riche et la BV du diénophile pauvre ; la régiosélectivité suit l'appariement des plus grands coefficients (somme des produits de coefficients maximale).

### Q37
> [!INDICATION]
> A′ est un diène, B (CH₂=C(Cl)–C≡N) un diénophile : quelle réaction de cycloaddition les relie ?

> [!INDICATION]
> Le diénophile est l'alcène appauvri de B (double liaison C=C portant Cl et CN, deux effets −I).

#### Solution
**Cycloaddition [4+2] de Diels-Alder** entre le diène A′ et le diénophile B.

### Q38
> [!INDICATION]
> Comparer la conjugaison des doubles liaisons dans A (1,4-diène) et A′ (1,3-diène) ; quel rôle joue le méthoxy sur la réactivité du diène ?

#### Solution
A′ est **conjugué** (stabilisation par résonance) et enrichi par OMe (diene riche, réactif) : l'équilibre A ⇌ A′ est déplacé vers A′, d'où l'isomérisation « facile ».

### Q39
> [!INDICATION]
> Décompter les électrons π de A″ (4 C du diène + paire de O + 2 méthyles-hétéroatomes) et de B (C=C + paire de Cl + C et N de C≡N) ; en déduire le nombre d'OM, la HO et la BV de chacun (tableaux 1 et 2).

> [!INDICATION]
> L'interaction dominante est HO(A′)–BV(B). Quels atomes portent les plus grands coefficients de HO(A′) (ψ₄) et de BV(B) (ψ₄) ? Sommer les produits de coefficients des deux appariements possibles des extrémités : lequel est maximal → C ?

#### Solution
A″ : 8 e⁻ π, 7 atomes → HO = ψ₄ ($\alpha + 0{,}36\beta$), BV = ψ₅. B : 6 e⁻ π, 5 atomes → HO = ψ₃, BV = ψ₄ ($\alpha - 0{,}51\beta$). Appariements : $(4_A\!\times\!1_B)+(1_A\!\times\!2_B) = -0{,}50$ vs $(1_A\!\times\!1_B)+(4_A\!\times\!2_B) = +0{,}49$ → l'appariement d'amplitude maximale donne **C** (> 99,9 %), l'autre donne C′. (Numérotation du document 1, image non OCRisée.)

> [!METHODE]
> Régiosélectivité d'une Diels-Alder sous contrôle orbitalaire : apparier les extrémités de HO et BV qui portent les plus grands coefficients (maximiser $\sum c_i c_j$) ; l'interaction HO(diène riche)–BV(diénophile pauvre) domine quand le diène est donneur et le diénophile accepteur.

### Q40
> [!INDICATION]
> La réaction est concertée et syn : combien d'orientations (endo/exo) ? Les réactifs étant achiraux, chaque adduit est-il chiral isolé ou racémique ?

> [!INDICATION]
> Compter : 2 orientations relatives (endo, exo) × 2 énantiomères (attaque des deux faces d'un réactif achiral) = 4 stéréoisomères.

#### Solution
Jonction cis ; approches **endo** et **exo**, chacune formée sous forme de **couple d'énantiomères** → **4 stéréoisomères** pour C (2 couples racémiques endo/exo).

### Q41
> [!INDICATION]
> Un mélange racémique est-il optiquement actif ?

#### Solution
**Non** : réactifs achiraux → énantiomères formés en quantités égales → mélange racémique, $[\alpha] = 0$.

### Q42
> [!INDICATION]
> Utiliser la table de déplacements chimiques : singulets 3H à ~1,3 et ~3,5 ppm (CH₃ sans voisin, OCH₃), 6H en multiplet (CH₂), deux doublets 1H à ~6 ppm avec J = 8,6 Hz (H vinyliques couplés entre eux, cis).

> [!INDICATION]
> Un singulet = aucun H voisin (règle n+1) ; OCH₃ ~3,5 ppm, CH₃ alkyle ~1 ppm, H vinyliques 5–7 ppm ; J = 8,6 Hz est typique d'un couplage cis sur une double liaison de cycle.

#### Solution
| δ (ppm) | Attribution |
|---|---|
| 1,27 (3H, s) | CH₃ sur C sans H voisin |
| 1,35–2,20 (6H, m) | 3 CH₂ du squelette bicyclique |
| 3,45 (3H, s) | OCH₃ |
| 6,05 et 6,22 (1H chacun, d, J = 8,6 Hz) | les deux H vinyliques de la C=C (bicyclo[2.2.2]oct-5-én-2-one) |

**Rappel de cours — solvants, énolates, contrôle cinétique/thermodynamique.** Solvants aprotiques polaires (THF, HMPT) : solvatent les cations, « dénudent » les anions. LDA : base forte encombrée, déprotonation cinétique des cétones. pK_a et stabilité des énolates (nombre de carbonyles stabilisateurs). Contrôle cinétique (produit formé le plus vite, souvent via l'état de transition le plus bas) vs thermodynamique (produit le plus stable, via équilibration réversible, ex. par relais de protons).

### Q43
> [!INDICATION]
> Ces solvants sont aprotiques ; ont-ils un moment dipolaire élevé ? Dans quelle catégorie se classent-ils et pourquoi sont-ils utiles avec les organolithiens ?

> [!INDICATION]
> Un solvant aprotique polaire solvate les cations (Li⁺) sans donner de proton : que devient alors l'anion (paire d'ions séparée) ?

#### Solution
**Solvants aprotiques polaires** (dipolaires) : ils solvatent Li⁺ et séparent les paires d'ions, rendant l'énolate très réactif.

### Q44
> [!INDICATION]
> Regarder le point de fusion du HMPT dans le tableau (7,20 °C) : que se passe-t-il à −78 °C ? Pourquoi le mélange THF/HMPT convient-il ?

#### Solution
HMPT est **solide** en dessous de +7,2 °C, donc inutilisable seul à −78 °C ; le mélange THF/HMPT reste liquide à basse température.

### Q45
> [!INDICATION]
> Structure de HMPT = (Me₂N)₃P=O : quelle liaison est très polarisée ? Les moments des liaisons P–N s'annulent-ils ?

#### Solution
La liaison **P=O est très polarisée** (P⁺–O⁻, renforcée par les doublets des trois N) et les moments ne se compensent pas → moment dipolaire très élevé (5,54 D).

### Q46
> [!INDICATION]
> LDA déprotonne D en α du carbonyle → énolate ; avec quoi réagit l'énolate (3-iodopropène, SN2) ? Pourquoi obtient-on aussi le produit bis-allylé E′ ?

> [!INDICATION]
> L'énolate est nucléophile au carbone α ; l'iodure d'allyle est un bon électrophile (I bon groupe partant). Avec un équivalent de chaque réactif, une partie de l'énolate réagit deux fois.

#### Solution
Énolate de lithium + iodure d'allyle (SN2) → C-allylation en α : **E** (74 %) mono-allylée ; double alkylation → **E′** (11 %).

### Q47
> [!INDICATION]
> L'énolate est plan : de quel côté l'iodure d'allyle attaque-t-il majoritairement (face la moins encombrée, d'après les modèles moléculaires) → E ou F ?

#### Solution
Attaque par la **face la moins encombrée** → **E majoritaire** ; F vient de la face encombrée.

### Q48
> [!INDICATION]
> Comparer les pK_a de E (20) et du malonate (13) : le malonate peut-il déprotoner E de façon réversible (relais de protons) ? Le mélange final reflète-t-il les vitesses ou les stabilités ?

> [!INDICATION]
> Keq de l'échange de proton vaut $10^{pK_a(E)-pK_a(malonate)}$ ; si la déprotonation est réversible à −95 °C, le produit majoritaire est le plus stable (contrôle thermodynamique).

#### Solution
Keq = $10^{20-13} = 10^7$ pour énolate(E) + malonate → E + énolate(malonate) : déprotonation **réversible** à −95 °C → **contrôle thermodynamique**, le mélange 79 % F / 21 % E reflète la stabilité relative des épimères.

### Q49
> [!INDICATION]
> Quels groupes stabilisent l'énolate du malonate de diéthyle ? Combien en stabilisent l'énolate d'une cétone simple ?

#### Solution
L'énolate du malonate est stabilisé par **deux esters** (résonance sur deux C=O + 2 × −I), celui de E par un seul C=O → écart de 7 unités de pK_a (≈ 40 kJ/mol).

### Q50
> [!INDICATION]
> Pourquoi F est-il l'épimère le plus stable (position du groupe allyle, encombrement) ? Quel rôle joue le tampon malonate ?

#### Solution
F = épimère le moins encombré (allyl en position exposée) ; le relais de protons malonate/malonate-énolate permet l'équilibration E ⇌ F → 79 % de F.

### Q51
> [!INDICATION]
> Réaction d'un organomagnésien sur une cétone : attaque de CH₃⁻ sur C=O, puis hydrolyse → quelle fonction, et stéréo séléctivité d'attaque ?

> [!INDICATION]
> Le magnésien apporte un carbanion CH₃⁻ ; après hydrolyse, l'oxygène du carbonyle devient OH : fonction alcool, tertiaire ici.

#### Solution
**G = alcool tertiaire** (CH₃ ajouté sur le C=O de F), attaque par la face la moins encombrée (produit majoritaire).

**Rappel de cours — mécanismes de la suite de synthèse.** Réarrangement pinacolique (protonation OH, −H₂O, carbocation, migration 1,2, déprotonation) ; oxydation de Wacker-Tsuji (cycle Pd(II)/Cu(II)/O₂ : coordination, oxypalladation, β-élimination, réoxydation) ; aldolisation intramoléculaire et déshydratation acide (Dean-Stark) ; réaction de Wittig (ylure + C=O → C=C) ; réduction par LiAlH₄ (H⁻ sur C=O) ; mésylation (MsCl/pyridine) ; substitution nucléophile de SCN⁻ (ambident S/N).

### Q52
> [!INDICATION]
> Document 2 (mécanisme pinacolique) en modèle : protonation de l'OH de G, départ d'eau → carbocation ; quelle liaison migre en 1,2 (réarrangement du squelette bicyclique en tricyclique isotwistane) ? Déprotonation finale → H.

#### Solution
Protonation de OH, −H₂O → carbocation en C2 ; **migration 1,2 d'une liaison C–C du pont** → squelette tricyclique isotwistane ; déprotonation → **H** (semipinacol).

### Q53
> [!INDICATION]
> Dans le cycle (document 3), quelle espèce de palladium attaque l'alcène et est régénérée en fin de cycle ? (PdCl₂ est converti en PdCl₄²⁻.)

> [!INDICATION]
> Un catalyseur n'apparaît ni consommé ni dans le bilan : repérer dans le cycle l'espèce qui revient identique en fin de cycle (ici Pd(II), la forme Pd(0) étant réoxydée par Cu(II)).

#### Solution
Le catalyseur est **Pd(II) = PdCl₄²⁻** : il attaque l'alcène (complexe π), est réduit en Pd(0) en fin de cycle, puis réoxydé par Cu(II) (régénéré par O₂) ; il n'apparaît pas dans le bilan.

### Q54
> [!INDICATION]
> Identifier le type de chaque étape du cycle Wacker : coordination de l'alcène (substitution de ligand), attaque de l'eau (addition), β-élimination d'hydrure, réoxydation de Pd(0) par Cu(II) (redox).

#### Solution
1→2 : coordination (substitution de ligand) ; 2→3 : oxypalladation (addition nucléophile de l'eau) ; 5→6 : **β-élimination d'hydrure** ; 6→7 : **réoxydation de Pd(0) en Pd(II)** par CuCl₂. (Numérotation du document 3, image.)

### Q55
> [!INDICATION]
> Sommer les étapes du cycle : alcène + eau + Pd(II) → cétone + Pd(0) + 2 H⁺ ; ajouter les réoxydations (CuCl₂ puis O₂ + H⁺) pour éliminer Pd et Cu du bilan.

> [!INDICATION]
> Rôles : Pd(II) oxyde l'alcène, Cu(II) réoxyde Pd(0), O₂ réoxyde Cu(I) : aucun n'apparaît dans le bilan global, ce sont des catalyseurs (médiateurs redox).

#### Solution
$$\boxed{\mathrm{R-CH{=}CH_2 + \tfrac{1}{2}\,O_2 \rightarrow R-CO-CH_3}}$$

### Q56
> [!INDICATION]
> KOH forme l'énolate de la cétone méthylée de I (CH₃ voisin de C=O) ; sur quel autre carbonyle de la molécule attaque-t-il (cyclisation intramoléculaire) → β-hydroxycétone J ?

#### Solution
**Aldolisation intramoléculaire** : énolate de la méthylcétone attaque l'autre C=O de I → β-hydroxycétone cyclique **J**.

### Q57
> [!INDICATION]
> APTS + Dean-Stark = déshydratation acide de J (élimination d'eau, équilibres déplacés par élimination de l'eau) : quelle fonction obtient-on (énone, puis diénone) → structure de K ?

#### Solution
Déshydratation de J → **diénone tricyclique K** (deux C=C conjuguées avec C=O sur le squelette isotwistane).

### Q58
> [!INDICATION]
> Mécanisme de la déshydratation acide de J (protonation de OH, départ d'eau, carbocation allylique, déprotonation → C=C conjuguée). Pourquoi le Dean-Stark (élimination continue de l'eau) augmente-t-il le rendement ?

#### Solution
Protonation de OH, −H₂O, déprotonation → C=C conjuguée au C=O (puis diénone K). Le Dean-Stark élimine l'eau → déplace l'équilibre (Le Chatelier) → déshydratation complète (68 %).

### Q59
> [!INDICATION]
> Pour méthyléner un seul des deux C=O de L : réaction de Wittig (Ph₃P=CH₂) sur le carbonyle le moins encombré. Pourquoi la sélectivité est-elle stérique ?

#### Solution
Wittig (ou Nysted) sur le C=O **le moins encombré** de L → alcène = **M** ; l'autre carbonyle, très encombré par le squelette tricyclique, ne réagit pas avec le réactif volumineux → M majoritaire (chimiosélectivité stérique). (Structures L, M : images, revue.)

### Q60
> [!INDICATION]
> LiAlH₄ réduit le C=O restant de M en alcool : par quelle face H⁻ attaque-t-il majoritairement (la moins encombrée) ? Les deux produits N et N′ sont donc... ?

> [!INDICATION]
> LiAlH₄ est un donneur d'hydrure H⁻ ; l'attaque a lieu sur la face la moins encombrée du carbonyle (réduction stéréosélective) : les deux produits diffèrent par la configuration au carbone OH.

#### Solution
Réduction du C=O de M → alcools **N** (85 %, attaque face peu encombrée) et **N′** (5 %, autre face) : deux **épimères** au carbone OH.

### Q61
> [!INDICATION]
> Pour inverser la stéréochimie en C9 : oxyder N en cétone (PCC/Swern), puis réduire stéréosélectivement (NaBH₄/CeCl₃ ou L-Selectride) → O.

#### Solution
Conditions proposées : oxydation (Swern ou PCC) de N en cétone, puis réduction stéréosélective (NaBH₄, Luche) donnant l'épimère **O** en C9.

### Q62
> [!INDICATION]
> MsCl/pyridine transforme OH en OMs (bon groupe partant) : écrire P (mésylate de O) et P′ (mésylate de O′) ; à quoi sert cette activation ?

#### Solution
**P = O–SO₂CH₃** (C₁₆H₂₈O₃S), **P′ = mésylate de O′**. Intérêt : activer l'alcool en excellent groupe partant pour la substitution par SCN⁻.

### Q63
> [!INDICATION]
> SCN⁻ est ambident (attaque par S ou par N). Le fait que O et O′ (épimères) donnent le même mélange 20/80 indique quel intermédiaire commun ? Quels produits donnent les attaques par S et par N ?

> [!INDICATION]
> Deux épimères donnant le même mélange de produits : la stéréochimie de départ est perdue → intermédiaire plan (carbocation). L'attaque par S donne –SCN, par N donne –NCS.

#### Solution
Ionisation de P → **carbocation plan** en C2 (stéréochimie de départ perdue, d'où le même mélange depuis O et O′) ; attaque de SCN⁻ par **S → Q** (–SCN, thiocyanato) et par **N → R** (–NCS, isothiocyanato), rapport 1:4.

#### Compléments de cours — Partie I (thermochimie, cinétique, électrochimie)

**Enthalpies de formation par les liaisons (Q3).** On écrit un cycle : éléments dans leur état standard → atomes isolés gazeux (sublimation du carbone, dissociation des molécules diatomiques H₂, N₂, O₂) → molécule gazeuse (formation des liaisons) → espèce condensée (sublimation/vaporisation). $\Delta_f H^\circ(\text{espèce}) = \sum D(\text{rompues}) - \sum D(\text{formées}) - \Delta_{sub}H^\circ$ pour un solide. L'écart avec la valeur expérimentale (Q4, ≈ 120 kJ/mol) mesure la **stabilisation par mésomérie** et les interactions à l'état condensé, non prises en compte par les liaisons simples.

**Équilibre chimique (Q5–Q10).** $\Delta_r G^\circ = \Delta_r H^\circ - T\Delta_r S^\circ$ et $\Delta_r G^\circ = -RT\ln K^\circ$. La température d'inversion $T_i = \Delta_r H^\circ/\Delta_r S^\circ$ est celle où $K^\circ = 1$. Van 't Hoff : $\frac{d\ln K^\circ}{dT} = \frac{\Delta_r H^\circ}{RT^2}$ — si $\Delta_r H^\circ < 0$ (exothermique), $K^\circ$ diminue quand $T$ augmente (Le Chatelier). Pour la pression : dans $Q_r$, seules les espèces gazeuses figurent, avec $p_i = x_i P_{tot}$ ; ici $Q_r \propto P_{tot}^{-3}$, donc augmenter $P_{tot}$ fait évoluer le système vers les produits (3 mol de gaz consommées). Le rendement se définit par $\xi/\xi_{max}$ avec le réactif limitant ; à V et T constants, $P \propto n_{gaz}$, ce qui relie pression initiale et pression d'équilibre (Q10 : 3,4 bar à l'équilibre, ≈ 15 bar initiale).

**Cinétique formelle et AEQS (Q11–Q21).** Pour un mécanisme (1) $\mathrm{U \rightleftharpoons NCO^- + NH_4^+}$ ($k_1$, $k_{-1}$) puis (2) $\mathrm{NCO^- + 2H^+ + H_2O \rightarrow NH_4^+ + CO_2}$ ($k_2$), l'AEQS sur l'intermédiaire ($d[\mathrm{NCO^-}]/dt \approx 0$) donne $[\mathrm{NCO^-}] = k_1 u/(k_{-1} n + k_2 h)$ et $v = k_1 u/(1 + (k_{-1}/k_2)(n/h))$. La méthode de la burette pH-stat maintient $h$ constante ; l'excès de NH₄Cl maintient $n$ constante ; la mesure en début de réaction maintient $u$ quasi constante. La réaction nette en milieu acide consomme 2 H⁺ par CO₂ formé (NH₃ totalement protonée, CO₂ non dissocié), d'où $h_{aj} = 2c$ : le suivi du volume d'acide ajouté donne $c(t)$, donc $v$. Le graphe $u/v = f(n/h)$ est une droite d'ordonnée $1/k_1$ et de pente $(k_{-1}/k_2)/k_1$.

**Formes majoritaires en solution aqueuse (Q19).** Pour un couple acide/base de $pK_a$, $\frac{[\mathrm{A^-}]}{[\mathrm{AH}]} = 10^{pH - pK_a}$ : à pH 3,6–5,2, $\mathrm{CO_2(aq)}$ domine ($pK_{a1} = 6{,}4$) et $\mathrm{NH_3}$ est négligeable devant $\mathrm{NH_4^+}$ ($pK_a = 9{,}2$).

**Électrolyse en milieu basique (Q22–Q25).** À l'anode, l'urée est oxydée (N : −III → 0, soit 6 e⁻ par urée) en N₂, le carbone restant au degré +IV (carbonate en milieu fortement basique) ; à la cathode, l'eau est réduite en H₂. La tension de décomposition théorique $E_{cathode} - E_{anode} = 0{,}37$ V est très inférieure à celle de l'électrolyse de l'eau (1,23 V) : l'urée est un meilleur réducteur anodique que l'eau. L'électrocatalyseur NiOOH oxyde l'urée chimiquement et est régénéré électrochimiquement. Énergie par mol de H₂ : $W = 2FU$ (2 électrons par H₂), d'où le coût ≈ 4 €/kg à 1,5 V et 0,10 €/kWh.

#### Compléments de cours — Partie II (stéréochimie et synthèse organique)

**Stéréochimie (Q33–Q36).** Isomères de constitution (même formule brute, enchaînements différents — ici position du –SCN) vs stéréoisomères. Carbone asymétrique : 4 substituants différents. Règles CIP : on classe les substituants par Z décroissant de l'atome directement lié ; en cas d'égalité, on compare atome par atome le long des chaînes (C,C,C bat C,H,H) ; H est toujours dernier. Descripteur R/S lu avec H en arrière (sens horaire = R). Le préfixe (−) désigne l'énantiomère lévogyre ; un mélange racémique (±) est optiquement inactif.

**Diels-Alder et orbitales frontières (Q37–Q41).** Cycloaddition [4+2] concertée entre un diène (s-cis) et un diénophile ; addition syn (stéréospécifique), approche endo favorisée (interaction orbitale secondaire avec les groupes électroattracteurs du diénophile). Sous contrôle orbitalaire (cinétique), la réaction est gouvernée par l'interaction HO–BV de plus faible énergie : diène riche (HO haute, ex. diène méthoxylé) + diénophile pauvre (BV basse, ex. α-halogéno-acrylonitrile). La régiosélectivité se prévoit en appariant les extrémités qui portent les plus grands coefficients des OM : on maximise la somme des produits $c_i(\mathrm{HO})\,c_j(\mathrm{BV})$. Les réactifs achiraux donnent des adduits racémiques (4 stéréoisomères = 2 orientations endo/exo × 2 énantiomères).

**RMN ¹H (Q42).** Déplacement chimique selon l'environnement (table fournie) ; intégration = nombre de H équivalents ; multiplicité = couplage avec les H voisins (n+1) ; un CH₃ ou un OCH₃ sans voisin donnent un singulet ; deux H vinyliques cis couplés donnent deux doublets de même J.

**Solvants et énolates (Q43–Q50).** Les solvants aprotiques polaires (THF, HMPT) solvatent les cations alcalins et séparent les paires d'ions : l'anion est « nu », très basique/nucléophile. HMPT (fond à +7,2 °C) doit être mélangé au THF pour rester liquide à −78 °C ; son moment dipolaire élevé (5,54 D) vient de la liaison P=O très polarisée. LDA déprotonne cinétiquement une cétone en α. La stabilité d'un énolate dépend du nombre de carbonyles stabilisateurs (résonance + effet −I) : malonate de diéthyle (2 esters, pK_a ≈ 13) bien plus acide qu'une cétone (1 carbonyle, pK_a ≈ 20). Un acide faible (malonate) peut servir de **relais de protons** et rendre la déprotonation réversible : le système évolue alors vers le produit **thermodynamique** (contrôle thermodynamique), comme l'épimère le plus stable F (79 %).

**Mécanismes de la suite (Q51–Q63).** Organomagnésien sur cétone → alcool tertiaire (addition de R⁻ sur C=O). Réarrangement (semi)pinacolique en milieu acide : protonation de OH, départ d'eau → carbocation, migration 1,2 d'une liaison C–C (ici : réarrangement du squelette bicyclo[2.2.2]octane en squelette tricyclique isotwistane), déprotonation. Wacker-Tsuji : cycle catalytique Pd(II) (PdCl₄²⁻) / Cu(II) / O₂ transformant une oléfine terminale en méthylcétone (bilan : alcène + ½O₂ → cétone). Aldolisation intramoléculaire (énolate → attaque d'un autre C=O de la même molécule) puis déshydratation acide (APTS) ; le Dean-Stark élimine l'eau et déplace l'équilibre. Wittig : ylure Ph₃P=CH₂ + C=O → C=C (sélectif du carbonyle le moins encombré). LiAlH₄ réduit les cétones en alcools (attaque de H⁻ par la face la moins encombrée → stéréoisomères N/N′). MsCl/pyridine : activation d'un alcool en mésylate (bon groupe partant). SCN⁻ est ambident : attaque par S (thiocyanate –SCN) ou par N (isothiocyanate –NCS) ; un carbocation plan intermédiaire explique que deux épimères de départ donnent le même mélange de produits.

## Bilan

**Méthodes à retenir**

- Thermochimie (Q3–Q10) : cycle de Hess avec enthalpies de liaisons + sublimation ; $\Delta_r G^\circ = \Delta_r H^\circ - T\Delta_r S^\circ$, $K^\circ = e^{-\Delta_r G^\circ/RT}$, $T_i = \Delta_r H^\circ/\Delta_r S^\circ$ ; van 't Hoff et Le Chatelier pour les effets de T et P ; $Q_r$ avec activités des condensés = 1.
- Cinétique (Q11–Q21) : AEQS sur l'intermédiaire → $v = k_1 u/(1 + (k_{-1}/k_2)(n/h))$ ; burette pH-stat ($h_{aj} = 2c$) ; graphe $u/v = f(n/h)$ pour $k_1$ et $k_{-1}/k_2$.
- Électrochimie (Q22–Q25) : demi-équations en milieu basique, tension de cellule 0,37 V, électrocatalyse NiOOH/Ni(OH)₂, 2 F par mol H₂ → ≈ 4 €/kg.
- Procédé (Q26–Q32) : reformage vapeur, WGS, Boudouard, rôle de S:C et de CaO, ΔH ratio.
- Chimie organique (Q33–Q63) : CIP et descripteurs ; Diels-Alder + OM frontières (appariement des plus grands coefficients) ; racémique ; RMN ; solvants aprotiques polaires ; énolates et contrôles cinétique/thermodynamique (pK_a, relais de protons) ; Grignard ; semipinacol ; Wacker-Tsuji ; aldolisation + Dean-Stark ; Wittig ; LiAlH₄ ; mésylation + SCN⁻ ambident via carbocation.

**Pré-requis à revoir** : loi de Hess et enthalpies de liaisons ; équilibre chimique (van 't Hoff, Le Chatelier, quotient de réaction) ; AEQS et mécanismes réactionnels ; acido-basicité (pK_a, formes majoritaires) ; électrochimie (Nernst, électrodes, électrocatalyse) ; stéréochimie (CIP, isomérie) ; orbitales frontières de Hückel ; réactivité des énolates, organomagnésiens, substitutions nucléophiles.

**Questions classiques transposables** : Q3 (enthalpie de formation par liaisons), Q7 (K° et T_i), Q10 (pression et rendement), Q16–Q18 (AEQS + loi de vitesse), Q20 (bilan de H⁺), Q22 (bilan d'électrolyse), Q25 (coût énergétique), Q39 (régiosélectivité FMO), Q48 (contrôle thermodynamique), Q55 (bilan catalytique Wacker), Q63 (nucléophile ambident, carbocation).

**Limites** : questions appuyées sur des images non OCRisées (structures 3D, figures Dupont, documents 1–3, modèles moléculaires) traitées par la méthode et les réponses déductibles du texte ; détails dans la revue.
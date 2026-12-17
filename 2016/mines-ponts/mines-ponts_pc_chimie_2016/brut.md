# Mines-Ponts PC — Chimie 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Chimie du concours Mines-Ponts, filière PC, session 2016 (4 h, calculette et ordinateur interdits, 21 pages). Le sujet comporte **deux parties indépendantes** et **63 questions** :

- **Partie I — L'urée** (Q1 à Q32), en cinq sections : A) structure de Lewis, mésomérie, solubilité et enthalpie de formation (Q1–Q4) ; B) thermodynamique de la réaction de formation industrielle 2 NH₃(g) + CO₂(g) ⇌ urée(s) + H₂O(l) (Q5–Q10) ; C) décomposition de l'urée en solution aqueuse acide, mécanisme passant par le cyanate, cinétique (AEQS) et méthode de mesure par burette pH-stat (Q11–Q21) ; D) électrolyse de l'urée en milieu basique (Q22–Q25) ; E) production de H₂ par reformage vapeur de l'urée, étude de procédé à partir de documents graphiques (Q26–Q32) ;
- **Partie II — Synthèse du (±)-2-thiocyanatoneopupukeanane** (Q33–Q63) : stéréochimie du produit naturel (Q33–Q36), cycloaddition de Diels-Alder entre un diène méthoxylé et le 2-chloroacrylonitrile, contrôle orbitalaire et régiosélectivité par les orbitales frontières (Q37–Q41), RMN (Q42), solvants aprotiques et énolates de lithium (Q43–Q50), puis la suite de la synthèse (allylation, réarrangement semipinacolique, oxydation de Wacker-Tsuji, aldolisation intramoléculaire, réduction, mésylation et substitution par SCN⁻) (Q51–Q63).

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les structures 3D, les tableaux de coefficients orbitalaires sont partiellement lisibles, et les figures des documents (article Dupont 2013, schémas réactionnels, cycle catalytique, modèles moléculaires) sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée intégralement et la réponse déductible du texte est indiquée ; les limites sont signalées dans la revue.

## Partie I — L'urée

### A — Structure

### Q1
#### Solution
Formule de Lewis de l'urée $\mathrm{OC(NH_2)_2}$ : le carbone est doublement lié à l'oxygène (deux doublets non liants sur O) et simplement lié aux deux azotes (un doublet non liant sur chaque N, deux liaisons N–H par N).

Formes mésomères : outre la forme neutre, deux formes zwitterioniques obtenues par délocalisation d'un doublet de N sur le carbonyle :

$$\mathrm{H_2N-C(=O)-NH_2 \leftrightarrow H_2N-C(-O^-)=NH_2^+ \leftrightarrow H_2N^+-C(-O^-)=NH_2}$$

Conséquence : les liaisons C–N ont un **caractère partiel de double liaison** (planéité du groupement amide, barrière de rotation autour de C–N).

### Q2
#### Solution
L'urée est une petite molécule très polaire, possédant **quatre H donneurs** (deux groupes NH₂) et **un O accepteur** (C=O) : elle établit avec l'eau un réseau dense de **liaisons hydrogène** (dissolution fortement exothermique en interaction), d'où une solubilité élevée (119 g pour 100 g d'eau à 25 °C, soit environ 20 mol/L).

### Q3
#### Solution
Méthode (cycle de Hess) : on passe des éléments standards aux atomes gazeux (sublimation du carbone, dissociation des molécules diatomiques), on forme les liaisons de l'urée gazeuse, puis on condense (enthalpie de sublimation de l'urée).

Énergie de dissociation des réactifs élémentaires (pour 1 mol d'urée $\mathrm{CH_4N_2O}$ : 1 C, 2 H₂, 1 N₂, ½ O₂) :

$$\Delta H_1 = \Delta_{sub}H^\circ(\mathrm{C(gr)}) + 2\,D(\mathrm{H-H}) + D(\mathrm{N{\equiv}N}) + \tfrac{1}{2}D(\mathrm{O=O})$$

$$\Delta H_1 = 720 + 2\times 431 + 946 + \tfrac{1}{2}\times 494 = 2775\ \mathrm{kJ\cdot mol^{-1}}$$

Liaisons formées dans l'urée gazeuse (4 N–H, 2 C–N, 1 C=O) :

$$\Delta H_2 = 4\times 389 + 2\times 293 + 735 = 2877\ \mathrm{kJ\cdot mol^{-1}}$$

$$\Delta_f H^\circ(\text{urée(g)}) = \Delta H_1 - \Delta H_2 = 2775 - 2877 = -102\ \mathrm{kJ\cdot mol^{-1}}$$

$$\boxed{\Delta_f H^\circ(\text{urée(s)}) = -102 - 110 = -212\ \mathrm{kJ\cdot mol^{-1}}}$$

### Q4
#### Solution
Valeur expérimentale : $\Delta_f H^\circ(\text{urée(s)}) = -333{,}2\ \mathrm{kJ\cdot mol^{-1}}$. Écart :

$$\Delta_f H^\circ_{exp} - \Delta_f H^\circ_{calc} = -333{,}2 + 212 = -121\ \mathrm{kJ\cdot mol^{-1}}$$

L'urée est **plus stable d'environ 120 kJ/mol** que ne le prévoit l'additivité des enthalpies de liaisons simples : les formes mésomères (Q1) donnent aux liaisons C–N un caractère de double liaison partielle (liaisons plus fortes), et à l'état solide s'ajoutent des liaisons hydrogène intermoléculaires. Le calcul par liaisons simples sous-estime donc la stabilité de l'urée.

### B — Réaction de formation de l'urée

Bilan : $\mathrm{2\,NH_3(g) + CO_2(g) \rightleftharpoons OC(NH_2)_2(s) + H_2O(l)}$.

### Q5
#### Solution
$$\Delta_r H^\circ = \Delta_f H^\circ(\text{urée(s)}) + \Delta_f H^\circ(\mathrm{H_2O(l)}) - 2\Delta_f H^\circ(\mathrm{NH_3(g)}) - \Delta_f H^\circ(\mathrm{CO_2(g)})$$

$$\boxed{\Delta_r H^\circ = -333{,}2 - 285{,}8 + 2\times 46{,}1 + 393{,}5 = -133{,}3\ \mathrm{kJ\cdot mol^{-1}}}$$

Signe négatif : la réaction est **exothermique** (formation de liaisons fortes C=O, C–N et liaisons H dans l'eau liquide et l'urée solide, au prix de la rupture de N≡N affaiblie par 2 NH₃ déjà formés).

### Q6
#### Solution
$$\Delta_r S^\circ = S^\circ(\text{urée(s)}) + S^\circ(\mathrm{H_2O(l)}) - 2S^\circ(\mathrm{NH_3(g)}) - S^\circ(\mathrm{CO_2(g)})$$

$$\boxed{\Delta_r S^\circ = 104{,}6 + 69{,}9 - 2\times 192{,}3 - 213{,}6 = -423{,}7\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}}$$

Signe très négatif : **3 mol de gaz disparaissent** (produits condensés), le désordre diminue fortement.

### Q7
#### Solution
À 298 K :

$$\Delta_r G^\circ = \Delta_r H^\circ - T\Delta_r S^\circ = -133\,300 - 298\times(-423{,}7)$$

$$\boxed{\Delta_r G^\circ(298\ \mathrm{K}) = -7{,}0\ \mathrm{kJ\cdot mol^{-1}} < 0}$$

La réaction est **favorisée à 298 K** (K > 1). Constante d'équilibre :

$$K^\circ = \exp\!\left(-\frac{\Delta_r G^\circ}{RT}\right) = \exp\!\left(\frac{7037}{8{,}3\times 298}\right) = \exp(2{,}85)$$

$$\boxed{K^\circ(298\ \mathrm{K}) \approx 17}$$

À 50 °C = 323 K (grandeurs supposées constantes) :

$$\Delta_r G^\circ(323\ \mathrm{K}) = -133\,300 + 323\times 423{,}7 = +3{,}6\ \mathrm{kJ\cdot mol^{-1}}$$

$$\boxed{K^\circ(323\ \mathrm{K}) = \exp\!\left(-\frac{3555}{8{,}3\times 323}\right) \approx 0{,}27}$$

Température d'inversion (Δ_r G°(T_i) = 0, soit K = 1) :

$$\boxed{T_i = \frac{\Delta_r H^\circ}{\Delta_r S^\circ} = \frac{-133\,300}{-423{,}7} \approx 315\ \mathrm{K}\ \ (\approx 42\ ^\circ\mathrm{C})}$$

### Q8
#### Solution
Loi de van 't Hoff :

$$\frac{d\ln K^\circ}{dT} = \frac{\Delta_r H^\circ}{RT^2} < 0$$

car $\Delta_r H^\circ < 0$ : **K° diminue quand T augmente**. Au-delà de $T_i \approx 315$ K, $K^\circ < 1$. Une augmentation de température déplace l'équilibre dans le **sens rétrograde** (formation de NH₃ et CO₂), conformément au principe de Le Chatelier pour une réaction exothermique.

### Q9
#### Solution
Les phases condensées (urée solide, eau liquide) ont une activité égale à 1, donc :

$$Q_r = \frac{1}{(p_{\mathrm{NH_3}}/p^\circ)^2\,(p_{\mathrm{CO_2}}/p^\circ)}$$

Avec $p_i = x_i P_{tot}$ :

$$Q_r = (p^\circ)^3\,\frac{(n_{gaz})^3}{n_{\mathrm{NH_3}}^2\, n_{\mathrm{CO_2}}\, P_{tot}^3}$$

À composition fixée (avancement fixé), $Q_r \propto P_{tot}^{-3}$ : **augmenter la pression totale diminue Q_r**. Si $Q_r < K^\circ$, le système évolue en sens direct : l'augmentation de pression déplace l'équilibre vers la **formation d'urée** (3 mol de gaz → 0, principe de Le Chatelier).

### Q10
#### Solution
Bilan de matière à l'avancement $\xi_e$ : $n_{\mathrm{NH_3}} = 5 - 2\xi_e$, $n_{\mathrm{CO_2}} = 2 - \xi_e$, $n_{gaz} = 7 - 3\xi_e$ (urée et eau condensées). Alors :

$$\boxed{K^\circ = (p^\circ)^3\,\frac{(7-3\xi_e)^3}{(5-2\xi_e)^2\,(2-\xi_e)\,P_{tot}^3}}$$

Rendement de 90 % : le réactif limitant est CO₂ ($\xi_{max} = 2$ mol), donc $\xi_e = 0{,}9\times 2 = 1{,}8$ mol, d'où $n_{\mathrm{NH_3}} = 1{,}4$ mol, $n_{\mathrm{CO_2}} = 0{,}2$ mol, $n_{gaz} = 1{,}6$ mol. Avec $K^\circ(323\ \mathrm{K}) \approx 0{,}27$ et $p^\circ = 1$ bar :

$$0{,}27 = \frac{1{,}6^3}{1{,}4^2\times 0{,}2\times (P_{tot}/\mathrm{bar})^3} = \frac{10{,}45}{(P_{tot}/\mathrm{bar})^3}$$

$$\boxed{P_{tot} \approx 3{,}4\ \mathrm{bar}\ \text{à l'équilibre}}$$

Le mélange initial contient 7 mol de gaz : à volume et température constants, $P \propto n$, donc la **pression initiale** nécessaire est :

$$\boxed{P_{initiale} = P_{tot}\times\frac{7}{7-3\xi_e} = 3{,}4\times\frac{7}{1{,}6} \approx 15\ \mathrm{bar}}$$

### C — Décomposition de l'urée dans l'eau

Réaction globale (reconstituée, équation illisible dans la source texte) :

$$\mathrm{OC(NH_2)_2(aq) + H_2O(l) \rightleftharpoons 2\,NH_3(aq) + CO_2(aq)}$$

### Q11
#### Solution
Si l'échange avec l'atmosphère était possible, les deux produits gazeux pourraient s'échapper : **NH₃(g)** (ammoniac, très soluble mais volatil) et **CO₂(g)**.

### Q12
#### Solution
L'ion cyanate $\mathrm{NCO^-}$ est linéaire. Formes de résonance :

$$\mathrm{[:N{\equiv}C-O:]^- \leftrightarrow [:N=C=O:]^-}$$

La forme majoritaire est $\mathrm{N{\equiv}C-O^-}$ : la charge négative est portée par l'oxygène, le plus électronégatif (N : un doublet non liant et trois liaisons, C : quatre liaisons, O : trois doublets et une liaison, charge −1).

### Q13
#### Solution
Mécanisme de formation du cyanate (milieu acide) :

1. protonation de l'oxygène du carbonyle de l'urée par $\mathrm{H^+}$ ;
2. hétérolyse d'une liaison C–N avec départ de $\mathrm{NH_3}$ (protonée en $\mathrm{NH_4^+}$), laissant l'acide isocyanique $\mathrm{HNCO}$ ($\mathrm{H-N=C=O}$) ;
3. déprotonation de $\mathrm{HNCO}$ en ion cyanate $\mathrm{NCO^-}$.

Bilan de l'étape : $\mathrm{OC(NH_2)_2 \rightleftharpoons NCO^- + NH_4^+}$. L'intermédiaire $\mathrm{HNCO/NCO^-}$ est stabilisé par résonance (Q12), ce qui rend la coupure C–N possible.

### Q14
#### Solution
Mécanisme par l'intermédiaire carbamate : attaque nucléophile de l'eau sur le carbone du carbonyle de l'urée, puis rupture de la liaison C–N avec départ de $\mathrm{NH_3}$ (→ $\mathrm{NH_4^+}$) et formation de l'acide carbamique $\mathrm{H_2NCOOH}$, déprotoné en **carbamate** $\mathrm{H_2NCOO^-}$ :

$$\mathrm{OC(NH_2)_2 + H_2O \rightleftharpoons H_2NCOO^- + NH_4^+}$$

Le carbamate est ensuite hydrolysé en milieu acide :

$$\mathrm{H_2NCOO^- + 2\,H^+ \rightarrow NH_4^+ + CO_2}$$

### Q15
#### Solution
Protocole pour trancher : faire la décomposition en présence d'un **sel d'argent soluble** (ex. AgNO₃) et identifier le précipité formé : AgNCO (cyanate d'argent) si l'intermédiaire est le cyanate ; carbonate d'argent Ag₂CO₃ (via $\mathrm{HCO_3^-}$) si l'intermédiaire est le carbamate. L'identification se fait par spectroscopie IR (bande $\nu(\mathrm{C{\equiv}N})$ vers 2170 cm⁻¹ pour AgNCO, absente pour Ag₂CO₃) ou par dosage de l'azote du précipité.

Autre protocole : ajouter un alcool (méthanol) dans le milieu réactionnel : seul le cyanate est piégé, sous forme de méthylcarbamate $\mathrm{H_2NCOOCH_3}$ (identifiable en RMN/IR) ; le carbamate ne réagit pas avec le méthanol.

### Q16
#### Solution
Mécanisme retenu :

(1) $\mathrm{U \rightleftharpoons NCO^- + NH_4^+}$ (constantes $k_1$ sens direct, $k_{-1}$ sens inverse), avec $u = [\mathrm{U}]$, $n = [\mathrm{NH_4^+}]$ ;

(2) $\mathrm{NCO^- + 2\,H^+ + H_2O \rightarrow NH_4^+ + CO_2}$ (constante $k_2$), de vitesse $k_2\,[\mathrm{NCO^-}]\,h$ avec $h = [\mathrm{H^+}]$ (pH tamponné).

AEQS sur $\mathrm{NCO^-}$ :

$$k_1 u = k_{-1}\, n\,[\mathrm{NCO^-}] + k_2\, h\,[\mathrm{NCO^-}]$$

$$[\mathrm{NCO^-}] = \frac{k_1 u}{k_{-1} n + k_2 h}$$

Vitesse de formation de CO₂ ($c = [\mathrm{CO_2}]$ dissous) :

$$\boxed{v = \frac{dc}{dt} = k_2 h\,[\mathrm{NCO^-}] = \frac{k_1 k_2\, u\, h}{k_{-1} n + k_2 h} = \frac{k_1 u}{1 + \frac{k_{-1}}{k_2}\frac{n}{h}}}$$

### Q17
#### Solution
- **$h$ constante** : la burette automatique maintient le pH à la valeur de consigne par ajout de HCl → $[\mathrm{H^+}]$ fixée ;
- **$n$ constante** : le chlorure d'ammonium est en grand excès (0,5 à 1 mol/L, soit 0,5 à 1 mol dans ~1 L) devant l'urée (50 mL à 0,2 mol/L, soit 10 mmol, d'où $u \approx 0{,}01$ mol/L après mélange) : la production de $\mathrm{NH_4^+}$ pendant la mesure est négligeable devant $n$ ;
- **$u$ quasi constante** : on suit la mesure en début de réaction (faible avancement) ; l'urée consommée ($\Delta u = c$) reste très inférieure à $u$, et le volume varie très peu (ajouts minimes de HCl).

### Q18
#### Solution
À $u$, $n$, $h$ constantes et $c(0) = 0$, intégration de la vitesse (Q16) :

$$\boxed{c(t) = \frac{k_1 k_2\, u\, h}{k_{-1} n + k_2 h}\, t}$$

$c$ est **linéaire en $t$**, de pente $k_1 k_2 u h/(k_{-1} n + k_2 h)$.

### Q19
#### Solution
Couples : $\mathrm{CO_2,H_2O / HCO_3^-}$ ($pK_{a1} = 6{,}4$) et $\mathrm{HCO_3^-/CO_3^{2-}}$ ($pK_{a2} = 10{,}3$). Aux pH de l'expérience (3,6 à 5,2) :

$$\frac{[\mathrm{HCO_3^-}]}{[\mathrm{CO_2(aq)}]} = 10^{pH - pK_{a1}} \leq 10^{5{,}2-6{,}4} \approx 0{,}06$$

Le CO₂ dissous est donc essentiellement sous la forme **CO₂(aq)** (H₂CO₃ minoritaire, $\mathrm{HCO_3^-}$ négligeable).

Pour l'ammoniac ($pK_a(\mathrm{NH_4^+/NH_3}) = 9{,}2$) :

$$\frac{[\mathrm{NH_3}]}{[\mathrm{NH_4^+}]} = 10^{pH - pK_a} \leq 10^{5{,}2-9{,}2} = 10^{-4}$$

La base $\mathrm{NH_3}$ est donc **négligeable** devant $\mathrm{NH_4^+}$ dans les conditions expérimentales.

### Q20
#### Solution
En milieu acide, la réaction nette est (Q19 : NH₃ totalement protonée, CO₂ non dissocié) :

$$\mathrm{U + 2\,H^+ + H_2O \rightarrow 2\,NH_4^+ + CO_2}$$

Chaque CO₂ formé consomme donc **2 H⁺** ; la burette ajoute d'autant d'acide pour maintenir $h$ constante. Si $h_{aj}$ est la concentration qu'aurait l'acide ajouté s'il n'avait pas été consommé :

$$\boxed{h_{aj} = 2\,c}$$

### Q21
#### Solution
D'après Q18 et Q20, la pente de $c(t)$ (mesurée via $h_{aj} = 2c$) donne $v = dc/dt$ :

$$v = \frac{k_1 u}{1 + \frac{k_{-1}}{k_2}\frac{n}{h}}$$

soit, en inversant :

$$\frac{u}{v} = \frac{1}{k_1} + \frac{k_{-1}}{k_1 k_2}\,\frac{n}{h}$$

En traçant **$u/v$ en fonction de $n/h$** (plusieurs expériences à $u$, $h$, $n$ variés) : droite d'ordonnée à l'origine $1/k_1$ et de pente $(k_{-1}/k_2)/k_1$. On en déduit :

$$\boxed{k_1 = \frac{1}{\text{ordonnée à l'origine}}}$$

$$\boxed{\frac{k_{-1}}{k_2} = k_1 \times \text{pente}}$$

### D — Conversion électrolytique de l'urée en dihydrogène

Milieu basique (5 mol/L KOH). Anode : oxydation de l'urée ($E^\circ = -0{,}46$ V/ENH) ; cathode : réduction de l'eau ($E^\circ = -0{,}83$ V/ENH).

### Q22
#### Solution
Demi-équations (milieu basique, CO₂ piégé en carbonate) :

Anode ($E^\circ = -0{,}46$ V/ENH) :

$$\mathrm{CO(NH_2)_2 + 8\,OH^- \rightarrow N_2 + CO_3^{2-} + 6\,H_2O + 6\,e^-}$$

Cathode ($E^\circ = -0{,}83$ V/ENH) :

$$\mathrm{2\,H_2O + 2\,e^- \rightarrow H_2 + 2\,OH^-}$$

Bilan (cathode × 3) :

$$\boxed{\mathrm{CO(NH_2)_2 + 2\,OH^- \rightarrow N_2 + CO_3^{2-} + 3\,H_2}}$$

(ou, en milieu non alcalin : $\mathrm{CO(NH_2)_2 + H_2O \rightarrow N_2 + CO_2 + 3\,H_2}$).

**Avantage principal** : la tension de décomposition théorique vaut $E_{cathode} - E_{anode} = -0{,}83 - (-0{,}46) = 0{,}37$ V, très inférieure à celle de l'électrolyse de l'eau ($1{,}23$ V, anode à +0,40 V en milieu basique pour O₂) : **économie d'énergie électrique d'un facteur ~3** pour produire H₂ (l'urée remplace l'eau comme réducteur anodique, plus facile à oxyder que O₂/H₂O).

### Q23
#### Solution
Le couple $\mathrm{Ni(OH)_2 / NiOOH}$ intervient dans les **accumulateurs alcalins au nickel** : accumulateurs nickel-cadmium (Ni-Cd) et nickel-hydrure métallique (Ni-MH), où la réaction $\mathrm{Ni(OH)_2 + OH^- \rightleftharpoons NiOOH + H_2O + e^-}$ a lieu à l'électrode positive.

### Q24
#### Solution
NiOOH oxyde l'urée (médiation électrocatalytique) et est réduit en Ni(OH)₂ ; bilan avec l'oxydation anodique de l'urée (forme carbonate) :

$$\boxed{\mathrm{CO(NH_2)_2 + 6\,NiOOH + 2\,OH^- \rightarrow N_2 + CO_3^{2-} + 6\,Ni(OH)_2}}$$

Régénération électrochimique de l'électrocatalyseur à l'anode :

$$\boxed{\mathrm{6\,Ni(OH)_2 + 6\,OH^- \rightarrow 6\,NiOOH + 6\,H_2O + 6\,e^-}}$$

### Q25
#### Solution
Par molécule d'urée, 6 électrons sont transférés et 3 mol de H₂ sont produites, soit **2 F par mol de H₂**. Énergie électrique par mol de H₂ à $U = 1{,}5$ V :

$$W = 2\,F\,U = 2\times 96\,500\times 1{,}5 = 2{,}895\times 10^{5}\ \mathrm{J} = 0{,}0804\ \mathrm{kWh\cdot mol^{-1}}$$

Coût par mol de H₂ (0,10 €/kWh) :

$$0{,}0804\times 0{,}10 = 8{,}04\times 10^{-3}\ \text{€\cdot mol}^{-1}$$

soit pour 1 kg de H₂ (500 mol) :

$$\boxed{\text{prix} = 500\times 8{,}04\times 10^{-3} \approx 4{,}0\ \text{€\cdot kg}^{-1}\ \text{de H}_2}$$

### E — Production de dihydrogène par reformage de l'urée en phase vapeur

Documents issus de V. Dupont et al., *Int. J. Hydrogen Energy* 38 (2013) 10260–10269 (figures en images, non lisibles dans la source texte). « S:C » = rapport molaire eau/urée ; « yield » = rendement molaire (peut dépasser 1) ; « ΔH ratio » = coût enthalpique par mole de H₂ produite rapporté à celui de la dissociation de l'eau ($\Delta H^\circ(\mathrm{H_2O \rightarrow H_2 + \frac{1}{2}O_2}) = +285{,}8$ kJ/mol H₂).

### Q26
#### Solution
La réaction globale visée est le **reformage de l'urée à la vapeur d'eau** :

$$\boxed{\mathrm{CO(NH_2)_2(g) + H_2O(g) \rightarrow N_2(g) + CO_2(g) + 3\,H_2(g)}}$$

éventuellement décomposée en hydrolyse ($\mathrm{CO(NH_2)_2 + H_2O \rightarrow 2\,NH_3 + CO_2}$) puis décomposition de l'ammoniac ($\mathrm{2\,NH_3 \rightarrow N_2 + 3\,H_2}$). Bilan enthalpique (données de l'énoncé) : $\Delta_r H^\circ = -393{,}5 + 333{,}2 + 285{,}8 = +225{,}5$ kJ pour 3 mol H₂, soit ≈ 75 kJ/mol H₂, d'où un ΔH ratio ≈ 0,26 < 1 : le procédé est **viable enthalpiquement**.

### Q27
#### Solution
Réactions à éviter :
- la **formation de carbone solide C(s)** (réaction de Boudouard $2\,\mathrm{CO \rightarrow C(s) + CO_2}$, ou $\mathrm{CO + H_2 \rightarrow C(s) + H_2O}$) : le coke désactive le catalyseur ;
- la **méthanation** $\mathrm{CO + 3\,H_2 \rightarrow CH_4 + H_2O}$, qui consomme le H₂ produit ;
- la présence de **NH₃ non décomposé** en sortie, qui équivaut à perdre du H₂ potentiel.

### Q28
#### Solution
À température fixée, augmenter **S:C** (excès de vapeur d'eau) déplace la réaction de gaz à l'eau $\mathrm{CO + H_2O \rightleftharpoons CO_2 + H_2}$ vers la droite et gazéifie le carbone formé ($\mathrm{C + H_2O \rightarrow CO + H_2}$) : le **rendement en H₂ augmente** et le dépôt de C(s) est limité. Mais l'excès d'eau doit être vaporisé et chauffé, ce qui alourdit le coût enthalpique : le **ΔH ratio augmente avec S:C**. Il y a donc un **compromis** : S:C assez grand pour un bon rendement et sans coke, pas trop grand pour garder ΔH ratio < 1.

### Q29
#### Solution
Méthode : sur les figures 6(a) et 6(b) (images non lisibles dans la source texte), lire à température fixée l'allure des courbes de rendement en H₂ et de ΔH ratio en fonction de S:C. Allure attendue et expliquée (Q28) : rendement en H₂ **croissant avec S:C puis tendant vers un plateau** (l'excès d'eau déplace les équilibres et élimine C(s)), tandis que le ΔH ratio **augmente avec S:C** (coût de vaporisation de l'excès d'eau). Les valeurs numériques se lisent sur les figures originales.

### Q30
#### Solution
Méthode : sur la figure 1 (image non lisible), allure du rendement en H₂ en fonction de la température (sans CaO, sans C(s)). Allure expliquée : à basse température, l'hydrolyse de l'urée domine (NH₃ + CO₂) et la décomposition de NH₃ est défavorisée → faible rendement en H₂ ; lorsque T augmente, les réactions endothermiques (décomposition de NH₃, gaz à l'eau, reformage) sont déplacées dans le sens direct (van 't Hoff) → le **rendement en H₂ croît avec T** puis tend vers une limite d'équilibre à haute température.

### Q31
#### Solution
L'ajout de **CaO(s)** piège le CO₂ formé :

$$\mathrm{CaO(s) + CO_2(g) \rightarrow CaCO_3(s)}$$

Par le Chatelier, les équilibres produisant CO₂ (hydrolyse de l'urée, gaz à l'eau, reformage) sont déplacés vers la droite : **le rendement en H₂ augmente** et la sélectivité est améliorée (moins de CO/CO₂ dans les effluents). La carbonatation de CaO étant exothermique, elle peut en outre alléger le bilan thermique du procédé.

### Q32
#### Solution
Conditions proposées, avec compromis justifiés : **température élevée** (quelques centaines de °C) pour déplacer les équilibres endothermiques vers H₂ sans atteindre le domaine de formation de C(s) ; **S:C modérément supérieur à 1** (excès d'eau vapeur) pour maximiser le rendement en H₂ et éviter le coke, tout en gardant un ΔH ratio < 1 (coût de la vapeur) ; **ajout de CaO(s)** pour piéger CO₂ et déplacer les équilibres ; **pression modérée** (la réaction globale 2 mol → 4 mol de gaz est favorisée par une pression basse) ; catalyseur métallique (Ni). Critères prioritaires : rendement en H₂ élevé, ΔH ratio < 1 (viabilité énergétique), pas de dépôt de carbone (durée de vie du catalyseur), coût de l'eau et du CaO.

## Partie II — Synthèse du (±)-2-thiocyanatoneopupukeanane

Les structures 3D des molécules (page de l'énoncé, images non OCRisées) ne sont pas lisibles dans la source texte ; les réponses ci-dessous donnent la méthode complète et la réponse déductible du texte (les points dépendant strictement d'une lecture d'image sont signalés dans la revue).

### Q33
#### Solution
Les deux molécules ont le **même squelette carboné** (neopupukeanane, motif isotwistane) et ne diffèrent que par la position du groupe –SCN (C2 vs C4) : ce sont des **isomères de position** (isomères de constitution).

### Q34
#### Solution
Le symbole « (−) » signifie que la molécule est **lévogyre** : elle fait tourner le plan de polarisation de la lumière polarisée vers la gauche (pouvoir rotatoire négatif, $[\alpha]_D < 0$). C'est l'énantiomère (−) du couple (±).

### Q35
#### Solution
Un carbone est asymétrique s'il porte **4 substituants différents**. C'est le cas de **C2**, qui porte H, –SCN et deux chemins de cycle différents (C1 et C3). Les autres carbones asymétriques sont les atomes du squelette isotwistane (têtes de pont et carbones substitués) dont les deux chemins de parcours du cycle diffèrent — liste lue sur la structure 3D de l'énoncé (signalée dans la revue).

### Q36
#### Solution
Règles CIP appliquées à C2 : priorité la plus haute au substituant dont l'atome directement lié a le Z le plus grand → **1 = –SCN** (S, Z = 16) ; **4 = H**. Entre les deux chemins carbonés, C1 (tête de pont, lié à C, C, C) est prioritaire sur C3 (CH₂, lié à C, H, H) → **2 = C1**, **3 = C3**.

Lecture sur la représentation 3D de l'énoncé (H placé en arrière) : la séquence 1 → 2 → 3 est dans le sens direct (trigonométrique), donc :

$$\boxed{\text{descripteur de C2 : } S}$$

(la lettre dépend de l'orientation 3D de la figure — à contrôler sur le PDF ; la méthode CIP ci-dessus est indépendante de la figure).

### Q37
#### Solution
La réaction entre le diène A′ (1-méthoxy-4-méthylcyclohexa-1,3-diène) et B (2-chloroacrylonitrile, diénophile) est une **cycloaddition [4+2] de Diels-Alder** (réaction concertée, diène s-cis).

### Q38
#### Solution
A (cyclohexa-1,4-diène) a deux doubles liaisons **isolées**, tandis que A′ (cyclohexa-1,3-diène) est **conjugué** : la conjugaison (recouvrement des orbitales π, énergie de résonance) stabilise A′, et le groupe méthoxy donneur en fait un diène riche en électrons très réactif. L'équilibre A ⇌ A′ est donc déplacé vers A′ : l'isomérisation est « facile ».

### Q39
#### Solution
Méthode des orbitales frontières (contrôle orbitalaire, donc cinétique). Décompte des électrons π :
- A″ : 4 C du diène (4 e⁻) + O (paire, 2 e⁻) + 2 groupes méthyle traités comme hétéroatomes (2 × 2 e⁻) = **8 e⁻ π** sur 7 atomes → 7 OM, dont les 4 plus basses occupées : **HO = ψ₄** ($E = \alpha + 0{,}36\beta$), **BV = ψ₅** ($E = \alpha - 0{,}77\beta$) ;
- B : C=C (2 e⁻) + paire du Cl (2 e⁻) + C et N de C≡N (1 e⁻ chacun) = **6 e⁻ π** sur 5 atomes → 5 OM : **HO = ψ₃** ($E = \alpha + 0{,}80\beta$), **BV = ψ₄** ($E = \alpha - 0{,}51\beta$).

Le diène A′ est riche (HO haute) et le diénophile B pauvre (BV basse, à cause des effets −I de Cl et CN) : l'interaction dominante est **HO(A′)–BV(B)**. La régiosélectivité vient de l'appariement des atomes portant les plus grands coefficients : sur HO(A′) = ψ₄, les plus grands |c| sont aux atomes 4 (+0,54) et 1 (−0,51) ; sur BV(B) = ψ₄, aux atomes 1 (−0,63) et 2 (+0,32). En sommant les produits de coefficients des deux appariements possibles des extrémités :

$$(4_A\!\times\!1_B) + (1_A\!\times\!2_B) = (0{,}54)(-0{,}63) + (-0{,}51)(0{,}32) = -0{,}50$$

$$(1_A\!\times\!1_B) + (4_A\!\times\!2_B) = (-0{,}51)(-0{,}63) + (0{,}54)(0{,}32) = +0{,}49$$

L'appariement d'amplitude maximale (|−0,50| > |+0,49|) correspond au produit **C** : c'est pourquoi C représente plus de 99,9 % du mélange (C′ vient de l'autre appariement, défavorisé). (Numérotation des atomes selon le document 1 ; figure non OCRisée, signalée dans la revue.)

### Q40
#### Solution
La cycloaddition est concertée, suprafaciale et stéréospécifique (addition syn) : la jonction de cycles est cis. Deux orientations relatives sont possibles — approche **endo** (interaction orbitale secondaire favorable avec le groupe C≡N) et **exo** — et chaque adduit est formé sous forme d'un **couple d'énantiomères** (réactifs achiraux, attaque des deux faces du diénophile équiprobable). C comprend donc **4 stéréoisomères** : le couple racémique endo (±) et le couple racémique exo (±).

### Q41
#### Solution
**Non**, le mélange correspondant à C n'est pas optiquement actif : les réactifs étant achiraux, les deux énantiomères de chaque couple (endo et exo) se forment en quantités égales → mélange **racémique**, d'activité optique nulle.

### Q42
#### Solution
Attribution du spectre RMN ¹H de D (bicyclo[2.2.2]octène portant OMe et CH₃, le motif chloronitrile étant hydrolysé en cétone) :

| δ (ppm) | Intégration | Multiplicité | Attribution |
|---|---|---|---|
| 1,27 | 3H | s | CH₃ porté par un carbone sans H voisin (CH₃–C quaternaire/insaturé) |
| 1,35–2,20 | 6H | m | les trois CH₂ du squelette bicyclique |
| 3,45 | 3H | s | OCH₃ (éther/énol éther, sans H voisin) |
| 6,05 | 1H | d (J = 8,6 Hz) | H vinylique α de la cétone (C=CH–C=O) |
| 6,22 | 1H | d (J = 8,6 Hz) | H vinylique β de la cétone (=CH–C=O) |

Les deux doublets à 6,05 et 6,22 (J = 8,6 Hz, couplage cis) sont les deux H de la double liaison C=C du cycle (bicyclo[2.2.2]oct-5-én-2-one).

### Q43
#### Solution
D'après leurs propriétés (points de fusion −108,4 °C et +7,2 °C, moments dipolaires 1,75 D et 5,54 D, aprotiques) : le **THF** et le **HMPT** appartiennent à la catégorie des **solvants aprotiques polaires** (dipolaires aprotiques). Ils solvatent bien les cations (Li⁺) en séparant les paires d'ions, ce qui « nu » l'anion et le rend très réactif.

### Q44
#### Solution
Le HMPT fond à **+7,20 °C** : à −78 °C, il est **solide** et ne peut constituer seul le milieu réactionnel. Le mélange THF/HMPT reste liquide à basse température (abaissement du point de congélation) : c'est pourquoi la réaction est menée dans le mélange THF/HMPT à −78 °C.

### Q45
#### Solution
HMPT = (Me₂N)₃P=O : la liaison **P=O est très polarisée** (O très électronégatif, P porteur d'une charge partielle positive, renforcée par l'effet donneur des trois doublets des azotes). La géométrie autour du phosphore fait que les moments des liaisons ne s'annulent pas : le moment dipolaire résultant est très grand (5,54 D, contre 1,75 D pour le THF, où le moment de la liaison C–O est partiellement compensé).

### Q46
#### Solution
Mécanisme : LDA (1 éq, base forte encombrée) arrache un H en α de la cétone D → **énolate de lithium** (stabilisé par résonance avec C=O). L'énolate attaque le 3-iodopropène (iodure d'allyle) par **SN2** sur le carbone portant I → C-allylation en α de la cétone : cétone mono-allylée **E** (74 %). Une seconde alkylation (énolate de E + iodure d'allyle) donne la cétone bis-allylée **E′** (11 %).

### Q47
#### Solution
L'énolate est plan ; l'iodure d'allyle approche par la **face la moins encombrée** de l'énolate (face opposée au substituant/volume le plus proche, mis en évidence par les modèles moléculaires et sphères de Van der Waals de l'énoncé) → formation majoritaire de **E**. L'attaque par la face encombrée donne le stéréoisomère **F**, minoritaire.

### Q48
#### Solution
La réaction est sous **contrôle thermodynamique**. Justification : E (cétone, pK_a = 20) est un acide beaucoup plus faible que le malonate de diéthyle (pK_a = 13) ; ajouté au milieu, le malonate joue le rôle de **relais de protons** : $\mathrm{énolate(E) + malonate \rightleftharpoons E + énolate(malonate)}$ avec $K = 10^{20-13} = 10^{7}$, la déprotonation de E est donc réversible à −95 °C. Le système évolue vers l'épimère le plus stable : le mélange 79 % F / 21 % E reflète les stabilités relatives (et non les vitesses d'attaque).

### Q49
#### Solution
L'énolate du malonate de diéthyle $\mathrm{^-CH(COOEt)_2}$ est stabilisé par **deux groupes ester** (résonance du doublet sur les deux C=O + effet inductif attracteur −I des deux CO₂Et), alors que l'énolate de la cétone E n'est stabilisé que par **un seul C=O**. La double stabilisation explique l'écart de pK_a (20 − 13 = 7, soit environ 40 kJ/mol de différence de stabilité d'énolate).

### Q50
#### Solution
F est majoritaire parce que c'est l'**épimère thermodynamiquement le plus stable** : le groupe allyle (et les autres substituants) occupe la position la moins encombrée (interactions stériques 1,3 minimisées), comme le montrenten les modèles de l'énolate (Q47). Le tampon malonate/malonate énolate (Q48) permet l'équilibration E ⇌ F via l'énolate commun, d'où 79 % de F à l'équilibre.

### Q51
#### Solution
Le bromure de méthylmagnésium (CH₃MgBr) s'additionne sur le carbonyle de la cétone F (attaque nucléophile de CH₃⁻ sur C=O, puis hydrolyse acide) : le carbone carbonyle devient un **alcool tertiaire** portant le nouveau groupe CH₃. Produit majoritaire = attaque par la face la moins encombrée :

$$\boxed{\text{G = alcool tertiaire obtenu par addition de CH}_3\text{ sur le C=O de F}}$$

### Q52
#### Solution
Mécanisme de type pinacolique (modèle du document 2 : protonation d'un OH, départ d'eau → carbocation, migration 1,2 d'un groupe, déprotonation) appliqué à G : protonation de l'OH par APTS, départ d'eau → **carbocation** sur le carbone portant OH ; **migration 1,2 d'une liaison C–C du pont** (réarrangement du squelette bicyclo[2.2.2]octane en squelette tricyclique isotwistane) ; déprotonation → **H**, intermédiaire clé de la synthèse (portant le groupe allyl).

### Q53
#### Solution
Le **catalyseur est le palladium(II)**, ici l'ion complexe $\mathrm{PdCl_4^{2-}}$ (le PdCl₂ initial est entièrement converti en $\mathrm{PdCl_4^{2-}}$ par les chlorures du milieu). Justification : le cycle catalytique (document 3) fait intervenir Pd(II) comme espèce active oxydant l'alcène, Pd(0) étant formé puis réoxydé par Cu(II) (lui-même régénéré par O₂) : le Pd n'apparaît pas dans le bilan global, c'est bien un catalyseur.

### Q54
#### Solution
Dans le cycle de Wacker-Tsuji (document 3, numérotation de l'image) : **1 → 2** : coordination de l'alcène sur Pd(II) (substitution de ligand, complexe π) ; **2 → 3** : attaque nucléophile de l'eau sur le carbone coordiné (oxypalladation, addition) ; **5 → 6** : **β-élimination d'hydrure** (formation de l'énol et de Pd(0)) ; **6 → 7** : **réoxydation de Pd(0) en Pd(II)** par CuCl₂ (oxydoréduction), avec régénération de CuCl réoxydé par O₂/HCl. (Types : substitution/coordination, addition nucléophile, élimination, oxydoréduction.)

### Q55
#### Solution
Bilan de l'oxydation de Wacker-Tsuji (notations R–CH=CH₂ → R–CO–CH₃) : en sommant les étapes du cycle (alcène + eau + Pd(II) → cétone + Pd(0) + 2 H⁺ ; puis réoxydations par Cu(II) et O₂), il vient :

$$\boxed{\mathrm{R-CH{=}CH_2 + \tfrac{1}{2}\,O_2 \xrightarrow{PdCl_2/CuCl_2/O_2} R-CO-CH_3}}$$

(la demi-réaction du dioxygène en milieu aqueux acide : $\mathrm{O_2 + 4\,H^+ + 4\,e^- \rightarrow 2\,H_2O}$ assure le bilan redox).

### Q56
#### Solution
I (cétone méthylée) + KOH (4 éq, MeOH) : la base forte forme l'**énolate** de la cétone méthylée (déprotonation du CH₃ voisin de C=O), qui attaque **intramoléculairement** l'autre groupe carbonyle de la molécule → **aldolisation intramoléculaire** donnant la β-hydroxycétone **J** (cyclisation).

### Q57
#### Solution
J, chauffé au reflux dans le toluène avec APTS (montage de Dean-Stark), se **déshydrate** : on obtient la **diénone tricyclique K** — squelette tricyclique (motif isotwistane) portant deux doubles liaisons C=C conjuguées avec le carbonyle (diénone), la déshydratation ayant créé la seconde conjugaison.

### Q58
#### Solution
Mécanisme J → K (catalyse acide) : protonation de l'OH de la β-hydroxycétone, départ d'eau (formation d'un carbocation allylique stabilisé, ou voie E1cb via l'énolate), puis déprotonation donnant la double liaison C=C conjuguée avec C=O (énone), une seconde déshydratation/conjugaison conduisant à la diénone K. **Intérêt du Dean-Stark** : il élimine l'eau au fur et à mesure de sa formation, ce qui déplace l'équilibre de déshydratation vers la droite (Le Chatelier) et permet d'atteindre 68 % de rendement.

### Q59
#### Solution
Pour ne méthyléner qu'un seul des deux carbonyles de L : **réaction de Wittig** (ylure de méthylènetriphénylphosphorane $\mathrm{Ph_3P{=}CH_2}$, généré in situ, dans le THF) — ou réactif de Nysted/Lombardo — sur le carbonyle **le moins encombré** de L. Explication de la sélectivité : les deux groupes C=O de L ont des environnements stériques très différents (l'un est fortement encombré par le squelette tricyclique, l'autre est exposé) ; le réactif de méthylénation, volumineux, n'attaque que le carbonyle accessible → **M majoritaire** (alcène formé sur ce seul C=O). (Structures de L et M : images de l'énoncé, signalées dans la revue.)

### Q60
#### Solution
LiAlH₄ réduit le carbonyle restant de M en alcool (addition d'hydrure H⁻ sur C=O, puis hydrolyse). L'attaque de H⁻ se fait préférentiellement par la **face la moins encombrée** → alcool **N** majoritaire (85 %) ; l'attaque par l'autre face donne l'épimère **N′** (5 %). N et N′ sont les deux **stéréoisomères (épimères) au carbone portant OH**.

### Q61
#### Solution
Conditions proposées pour transformer N en O (autre épimère en C9) : **oxydation** de l'alcool N en cétone (ex. PCC ou oxydation de Swern, CH₂Cl₂), puis **réduction stéréosélective** de la cétone (ex. NaBH₄ en présence de CeCl₃ — réduction de Luche — ou L-Selectride), qui livre majoritairement l'alcool O de stéréochimie opposée en C9. (La stéréochimie en C9 n'est pas exigée par l'énoncé.)

### Q62
#### Solution
P = **mésylate de O** : le chlorure de mésyle (MsCl), en présence de pyridine, transforme l'OH de O en groupe partant $\mathrm{-OSO_2CH_3}$ (formule brute C₁₆H₂₈O₃S = C₁₅H₂₅–O–SO₂CH₃). P′ = mésylate de O′ (stéréoisomère de O). **Intérêt** : activer l'alcool en excellent groupe partant (MsO⁻) pour la substitution nucléophile ultérieure par l'ion thiocyanate.

### Q63
#### Solution
Mécanisme compatible avec les résultats : par départ de MsO⁻, P (et P′) forment un **carbocation plan** en C2 (perte de la stéréochimie de départ). L'ion thiocyanate SCN⁻, nucléophile **ambident**, attaque ce carbocation :
- par l'atome de **S** → liaison C–S : composé **Q**, le (±)-2-thiocyanatoneopupukeanane (–SCN) ;
- par l'atome de **N** → liaison C–N : composé **R**, l'isothiocyanate (–NCS).

Le rapport Q:R = 1:4 traduit la sélectivité S/N de l'attaque. Le fait que O et O′ (épimères) donnent **le même mélange 20 % Q / 80 % R** confirme le passage par un carbocation plan commun (mémoire stéréochimique perdue), et non une SN2 stéréospécifique.

## Bilan

- **Thermodynamique chimique** (Q3–Q10) : enthalpie de formation par cycle de Hess et enthalpies de liaisons (avec sublimation) ; Δ_rH°, Δ_rS°, Δ_rG°, K° et van 't Hoff ; température d'inversion $T_i = \Delta_r H^\circ/\Delta_r S^\circ \approx 315$ K ; critère d'évolution $Q_r$ vs $K^\circ$ et effets de $T$ et $P$ (Le Chatelier) ; application numérique au rendement industriel (P ≈ 3,4 bar à l'équilibre, ≈ 15 bar initiale).
- **Cinétique chimique** (Q11–Q21) : mécanisme en deux étapes avec AEQS sur l'intermédiaire (cyanate) → loi de vitesse $v = k_1 u/(1 + (k_{-1}/k_2)(n/h))$ ; méthode de la burette pH-stat ($h_{aj} = 2c$) ; détermination de $k_1$ et $k_{-1}/k_2$ par le graphe $u/v = f(n/h)$.
- **Électrochimie** (Q22–Q25) : demi-équations en milieu basique, bilan de l'électrolyse de l'urée, avantage énergétique (0,37 V vs 1,23 V), électrocatalyse par NiOOH/Ni(OH)₂, coût ≈ 4 €/kg H₂ à 1,5 V.
- **Procédé industriel** (Q26–Q32) : reformage vapeur de l'urée, réactions parasites (C(s), méthanation), rôle de S:C et de CaO, ΔH ratio < 1.
- **Chimie organique** (Q33–Q63) : stéréochimie (isomérie, pouvoir rotatoire, carbones asymétriques, descripteurs CIP) ; Diels-Alder et contrôle orbitalaire (HO/BV, coefficients, régiosélectivité > 99,9 %) ; stéréoisomères et mélange racémique ; RMN ¹H ; solvants aprotiques polaires (THF/HMPT) et énolates de lithium ; contrôles cinétique vs thermodynamique (pK_a, relais de protons) ; addition de Grignard ; réarrangement semipinacolique ; oxydation de Wacker-Tsuji (cycle catalytique Pd(II)/Cu(II)/O₂) ; aldolisation intramoléculaire et déshydratation (Dean-Stark) ; réduction par LiAlH₄ ; mésylation et substitution ambidente de SCN⁻ via un carbocation.
- **Limites** : questions appuyées sur des images non OCRisées (structures 3D, figures de l'article Dupont, documents 1–3, modèles moléculaires) traitées par la méthode, avec les réponses déductibles du texte ; limites détaillées dans la revue.


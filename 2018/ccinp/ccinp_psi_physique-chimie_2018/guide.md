# CCINP PSI — Physique-chimie 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique filière PSI de Physique-chimie du concours CCINP, session 2018 (PSIPC03, mercredi 2 mai, 8 h – 12 h, calculatrices autorisées). Le sujet « Motorisation et ressource énergétique » comporte **trois parties indépendantes** et **32 questions**, de poids approximatifs 45 %, 10 %, 45 %.

**Découpage et notions mobilisées** :

- **Partie I — Véhicule automobile thermique (Q1–Q15, ≈ 45 %)** : thermochimie (loi de Hess, enthalpies standard de formation), thermodynamique des gaz parfaits (cycle de Beau de Rochas, adiabatiques réversibles de Laplace, premier principe, rendement, comparaison à Carnot), mécanique des fluides (nombre de Reynolds, puissance hydraulique) ;
- **Partie II — Traction ferroviaire (Q16–Q17, ≈ 10 %)** : ondes mécaniques transversales sur un câble tendu (célérité $c = \sqrt{T/\mu}$), dilatation thermique ;
- **Partie III — Véhicule électrique et pile à hydrogène (Q18–Q32, ≈ 45 %)** : électrochimie (pile à combustible H₂/O₂, potentiels standard, loi de Faraday, stockage gazeux), équilibre chimique (variance, van 't Hoff, Le Chatelier, catalyse), électronique linéaire (ALI idéal, comparateur à hystérésis, intégrateur, MLI).

**Difficulté et gestion du temps** : 4 h pour 32 questions, soit environ 7 minutes par question en moyenne. Les parties I et III sont les plus lourdes. Questions rapides à ne pas manquer : Q2–Q4 (calculs directs), Q7–Q8, Q10–Q12, Q14–Q15, Q16, Q20–Q21, Q26, Q30–Q32. Les questions de « schéma » (Q6, Q18, Q25, Q27–Q29) se préparent au brouillon en décrivant les éléments un par un.

**Limite de la source** : les figures 1 à 8 de l'énoncé sont des images sans texte extrait. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte ; les tracés demandés sont décrits en texte. La figure 5 (log K°(T)) est lue approximativement.

## Partie I — Véhicule automobile thermique

Cette partie enchaîne une étude thermochimique des carburants (Q1–Q4) et une étude thermodynamique complète du cycle idéalisé du moteur EB2 (Q5–Q13), puis l'hydraulique de l'alimentation en carburant (Q14–Q15). **Rappels de cours** : loi de Hess $\Delta_r H^\circ = \sum \nu_i \Delta_f H_i^\circ$ ; loi de Laplace $PV^\gamma = \mathrm{cste}$ pour une adiabatique réversible d'un gaz parfait, avec $\gamma = C_{pm}/C_{vm}$ et $C_{pm} - C_{vm} = R$ ; premier principe sur un cycle $\Delta U = 0$ donc $W = Q$ ; rendement $r = |W_{utile}|/Q_{reçue\ de\ la\ source\ chaude}$ ; nombre de Reynolds $Re = \rho u d/\eta$ (laminaire si $Re \lesssim 2\,300$, profil parabolique ; turbulent sinon, profil aplati).

**Étude comparative des différents carburants**

### Q1
> [!INDICATION]
> Combustion complète : seuls produits autorisés, CO₂ et H₂O(g) ; équilibrer les atomes C, H puis O.

> [!INDICATION]
> Pour une mole d'hydrocarbure CₓH_y, le dioxygène nécessaire vaut $(x + y/4)$ moles.

#### Solution
Méthane :

$$\mathrm{CH_4(g) + 2\,O_2(g) \longrightarrow CO_2(g) + 2\,H_2O(g)}$$

Propane :

$$\mathrm{C_3H_8(g) + 5\,O_2(g) \longrightarrow 3\,CO_2(g) + 4\,H_2O(g)}$$

Butane :

$$\mathrm{C_4H_{10}(g) + \frac{13}{2}\,O_2(g) \longrightarrow 4\,CO_2(g) + 5\,H_2O(g)}$$

Octane (SP98) :

$$\mathrm{C_8H_{18}(g) + \frac{25}{2}\,O_2(g) \longrightarrow 8\,CO_2(g) + 9\,H_2O(g)}$$

> [!METHODE]
> Pour équilibrer une combustion : C → CO₂, H → H₂O, puis compléter en O₂ ; les coefficients peuvent être fractionnaires (on peut aussi tout doubler).

### Q2
> [!INDICATION]
> Loi de Hess : enthalpie de réaction = somme des enthalpies standard de formation des produits moins celles des réactifs, pondérées par les coefficients stœchiométriques.

> [!INDICATION]
> $\Delta_f H^\circ$ d'un corps pur simple (O₂) est nul.

#### Solution
$$\Delta_r H_1^\circ = \Delta_f H^\circ(\mathrm{CO_2}) + 2\Delta_f H^\circ(\mathrm{H_2O(g)}) - \Delta_f H^\circ(\mathrm{CH_4}) - 2\Delta_f H^\circ(\mathrm{O_2})$$

$$\boxed{\Delta_r H_1^\circ = -393{,}5 + 2\times(-241{,}8) - (-74{,}8) - 0 = -802{,}3\ \mathrm{kJ\cdot mol^{-1}}}$$

Le signe est négatif : la combustion du méthane est **exothermique** (elle libère de la chaleur au milieu extérieur).

### Q3
> [!INDICATION]
> Une mole de GPL = 0,5 mol de propane + 0,5 mol de butane : compter le nombre total de moles de CO₂ formées par mole de GPL.

> [!INDICATION]
> « Énergie libérée par mole de CO₂ formée » = valeur absolue de l'enthalpie de combustion divisée par le nombre de moles de CO₂ produites.

#### Solution
Méthane : $\nu_{CO_2} = 1$ :

$$\boxed{\frac{802{,}3}{1} = 802{,}3\ \mathrm{kJ\ per\ mol\ de\ CO_2}}$$

GPL : $\nu_{CO_2} = 0{,}5\times 3 + 0{,}5\times 4 = 3{,}5$ :

$$\boxed{\frac{2\,351}{3{,}5} \approx 672\ \mathrm{kJ\ per\ mol\ de\ CO_2}}$$

Essence SP98 : $\nu_{CO_2} = 8$ :

$$\boxed{\frac{5\,068}{8} \approx 634\ \mathrm{kJ\ per\ mol\ de\ CO_2}}$$

| Combustible | Énergie libérée par mol de CO₂ formée |
|---|---|
| GNV (CH₄) | ≈ 802 kJ |
| GPL | ≈ 672 kJ |
| SP98 | ≈ 634 kJ |

> [!PIEGE]
> Ne pas confondre « énergie par mole de combustible » et « énergie par mole de CO₂ » : c'est la seconde qui décide des émissions de CO₂ à énergie utile égale.

### Q4
> [!INDICATION]
> Un bonus écologique vise à favoriser le carburant qui, à énergie utile égale, rejette le moins de CO₂ : comparer les trois valeurs de Q3.

#### Solution
**Oui.** À énergie utile égale, le GPL émet moins de CO₂ que l'essence (≈ 672 kJ libérés par mole de CO₂ contre ≈ 634 kJ, soit environ 6 % d'émission en moins). Le bonus écologique accordé au GPL contribue donc à limiter les émissions de CO₂. (Le GNV serait encore plus favorable : ≈ 802 kJ/mol de CO₂.)

**Étude thermodynamique du moteur PSA EB2**

### Q5
> [!INDICATION]
> La cylindrée (1 199 cm³) est le volume balayé par l'ensemble des 3 cylindres pendant un cycle : écrire $3(V_{PMB} - V_{PMH}) = 1\,199$.

> [!INDICATION]
> Le rapport volumétrique $\delta = V_{PMB}/V_{PMH} = 11$ donne une seconde équation ; résoudre le système.

#### Solution
$$V_2 - V_1 = \frac{1\,199}{3} = 399{,}7\ \mathrm{cm^3}, \qquad V_2 = 11\,V_1$$

$$V_1 = \frac{399{,}7}{10} \approx 40\ \mathrm{cm^3}$$

$$\boxed{V_1 \approx 40\ \mathrm{cm^3}\ (\mathrm{PMH}), \qquad V_2 \approx 440\ \mathrm{cm^3}\ (\mathrm{PMB})}$$

(cohérent avec le tableau 1 du sujet : A à 40 cm³, B à 440 cm³).

### Q6
> [!INDICATION]
> Placer les cinq points du tableau 1 dans le plan (P, V) : A(40 ; 1), B(440 ; 1), C(40 ; P_C), D(40 ; P_D), E(440 ; 4).

> [!INDICATION]
> Allure des transformations : AB et BA isobares (horizontales) ; CD et EB isochores (verticales) ; BC et DE adiabatiques réversibles (courbes $PV^\gamma = \mathrm{cste}$, plus raides que les isothermes).

> [!INDICATION]
> Cycle réel : quelles causes d'irréversibilité existe-t-il dans un vrai moteur (combustion, frottements, échanges thermiques, soupapes) ?

#### Solution
```text
P (bar)
  ^
  |   C(28,7)------D(115)      CD : isochore (V = 40 cm³)
  |   | \            | \
  |   |  \ BC        |  \ DE    BC et DE : adiabatiques réversibles (P V^γ = cste)
  |   |   \          |   \
  |   A(1)----------+----E(4)
  |   |____________|____|____B(1)
  +---+------------+----+--------> V (cm³)
     40                        440

  AB et BA : isobare P = 1 bar (segment horizontal parcouru dans les deux sens)
  EB : isochore V = 440 cm³ (segment vertical de E(4 bar) à B(1 bar))
```

Cycle parcouru A → B → C → D → E → B → A. Cycle réel (moins de 50 mots) : la combustion n'est pas instantanée à volume constant (elle s'étale sur le début de la détente), les transformations sont irréversibles (frottements, pertes thermiques aux parois), et les soupapes s'ouvrent avec avance : le diagramme réel est arrondi, d'aire inférieure.

> [!METHODE]
> Dans un diagramme de Watt, l'aire du cycle = travail net fourni par le fluide ; les segments verticaux (isochores) et horizontaux (isobares) encadrent les courbes de Laplace.

### Q7
> [!INDICATION]
> BC adiabatique réversible : loi de Laplace $P V^\gamma = \mathrm{cste}$ entre B et C ; pour la température, loi des gaz parfaits (ou $T V^{\gamma-1} = \mathrm{cste}$).

> [!INDICATION]
> DE est aussi une adiabatique réversible, et $P_E = 4$ bar est donné : en déduire $P_D$.

#### Solution
$$P_C = P_B\left(\frac{V_B}{V_C}\right)^\gamma = 1\times 11^{1{,}4}\ \mathrm{bar}$$

$$\boxed{P_C \approx 28{,}7\ \mathrm{bar}}$$

$$T_C = T_B\left(\frac{V_B}{V_C}\right)^{\gamma-1} = 300\times 11^{0{,}4}\ \mathrm{K}$$

$$\boxed{T_C \approx 783\ \mathrm{K}}$$

$$P_D = P_E\left(\frac{V_E}{V_D}\right)^\gamma = 4\times 11^{1{,}4}\ \mathrm{bar}$$

$$\boxed{P_D \approx 115\ \mathrm{bar}}$$

> [!PIEGE]
> $11^{1{,}4} = e^{1{,}4\ln 11} \approx 28{,}7$ : ne pas confondre avec $11\times 1{,}4$. Les exposants non entiers se calculent par le logarithme.

### Q8
> [!INDICATION]
> Adiabatique réversible : Q = 0, donc le premier principe donne W = ΔU ; on peut aussi utiliser la formule directe du travail des adiabatiques réversibles.

#### Solution
$$W_{BC} = \frac{P_C V_C - P_B V_B}{\gamma - 1}$$

$$W_{BC} = \frac{(28{,}7\times10^5)(40\times10^{-6}) - (10^5)(440\times10^{-6})}{0{,}4}\ \mathrm{J}$$

$$\boxed{W_{BC} \approx +177\ \mathrm{J}}$$

> [!PIEGE]
> Convention « travail reçu par le gaz » : une compression a un travail reçu positif. Ici $P_C V_C > P_B V_B$, le résultat est bien positif.

### Q9
> [!INDICATION]
> CD est isochore : W = 0 et Q = ΔU = n C_vm ΔT ; C_vm s'obtient par C_vm = R/(γ−1).

> [!INDICATION]
> La quantité de gaz n est celle enfermée à partir de B (soupapes fermées) : n = P_B V_B/(R T_B).

#### Solution
$$n = \frac{P_B V_B}{R T_B} = \frac{(10^5)(440\times10^{-6})}{8{,}314\times 300} = 1{,}76\times10^{-2}\ \mathrm{mol}$$

$$C_{vm} = \frac{R}{\gamma-1} = 20{,}8\ \mathrm{J\cdot mol^{-1}\cdot K^{-1}}$$

$$Q_{CD} = n\,C_{vm}\,(T_D - T_C)$$

$$\boxed{Q_{CD} \approx 1{,}76\times10^{-2}\times 20{,}8\times(2\,820-783) \approx +747\ \mathrm{J}}$$

Le gaz **reçoit** 747 J lors de l'explosion CD.

### Q10
> [!INDICATION]
> Sur un cycle, ΔU = 0 : le travail net algébrique égale la somme des transferts thermiques. Attention aux signes (Q_EB est cédée).

> [!INDICATION]
> Rendement = travail utile fourni / chaleur reçue de la source chaude (ici seule Q_CD est reçue).

#### Solution
$$W_{net} = Q_{CD} + Q_{EB} = 747 - 328 = -419\ \mathrm{J}$$

(vérification : $W_{net} = W_{BC} + W_{DE} = 177 - 596 = -419$ J, les isobares AB/BA se compensant et les isochores ayant un travail nul).

$$\boxed{R_{dt} = \frac{|W_{net}|}{Q_{CD}} = \frac{419}{747} \approx 0{,}56\ \text{(56 \%\ )}}$$

### Q11
> [!INDICATION]
> Rendement de Carnot entre deux sources à T_fr et T_ch : r = 1 − T_fr/T_ch.

> [!INDICATION]
> Comparer au rendement trouvé en Q10 et conclure avec le second principe.

#### Solution
$$\boxed{R_{Carnot} = 1 - \frac{T_{fr}}{T_{ch}} = 1 - \frac{300}{2\,820} \approx 0{,}89\ \text{(89 \%\ )}}$$

**Conclusion** : $R_{dt} \approx 56\ \% < R_{Carnot} \approx 89\ \%$. Le cycle de Beau de Rochas reste inférieur au cycle de Carnot entre les mêmes températures extrêmes, conforme au second principe (Carnot = rendement maximal entre deux sources données).

### Q12
> [!INDICATION]
> Un cycle = 2 tours de vilebrequin : fréquence des cycles = N/(2×60). Puissance = (travail fourni par cycle) × (fréquence des cycles) × (nombre de cylindres).

> [!INDICATION]
> Convertir les watts en chevaux (1 ch = 735,4 W) et comparer aux 82 ch annoncés.

#### Solution
$$P = 3\times|W_{net}|\times\frac{N}{120} = 3\times 419\times\frac{5\,750}{120}\ \mathrm{W}$$

$$\boxed{P \approx 6{,}02\times10^{4}\ \mathrm{W} = 60{,}2\ \mathrm{kW} \approx 81{,}9\ \mathrm{ch} \approx 82\ \mathrm{ch}}$$

**Oui**, le cycle est compatible avec la puissance maximale annoncée.

### Q13
> [!INDICATION]
> Par cycle et par cylindre, la chaleur Q_CD provient de la combustion de n moles d'octane : n = Q_CD/|∆rH₃°|. En déduire la masse puis le volume (masse volumique ρ).

> [!INDICATION]
> Débit volumique = 3 cylindres × 30 cycles/s (3 600 tr/min = 2 tours par cycle) × volume par cycle ; consommation en L/100 km à 130 km/h. Pour le CO₂ : 8 mol CO₂ par mol d'octane, puis g/km.

#### Solution
$$n_{oct} = \frac{747}{5\,068\times10^6} = 1{,}47\times10^{-4}\ \mathrm{mol}$$ par cycle et par cylindre.

$$V_{oct} = \frac{n_{oct} M}{\rho} = \frac{1{,}47\times10^{-4}\times 114}{0{,}720} \approx 2{,}33\times10^{-2}\ \mathrm{cm^3}$$

$$Q_v = 3\times 30\times 2{,}33\times10^{-2} \approx 2{,}10\ \mathrm{cm^3/s} = 7{,}56\ \mathrm{L/h}$$

$$\boxed{\text{consommation} = \frac{7{,}56\times 100}{130} \approx 5{,}8\ \mathrm{L/100\,km}}$$

CO₂ : $8\times 1{,}47\times10^{-4}\times 44 = 5{,}19\times10^{-2}$ g par cycle et par cylindre, soit un débit de $90\times 5{,}19\times10^{-2} \approx 4{,}67\ \mathrm{g/s}$ ; à 130 km/h = 36,1 m/s :

$$\boxed{\text{rejet} \approx \frac{4{,}67}{36{,}1}\times 1000 \approx 129\ \mathrm{g/km}}$$

**Commentaire** : ordre de grandeur cohérent avec les données constructeur (4,3 L/100 km, 99 g/km en cycle mixte ; 5,7 L/100 km à l'essai) ; valeurs supérieures car le modèle suppose le cycle à pleine puissance à 3 600 tr/min, plus exigeant que le cycle mixte.

> [!PIEGE]
> Deux tours de vilebrequin par cycle : à 3 600 tr/min, chaque cylindre ne fait que 30 cycles par seconde (et non 60).

**Approvisionnement en carburant**

### Q14
> [!INDICATION]
> Nombre de Reynolds Re = ρ u d/η, avec u = Q_v/S et S = πd²/4 ; comparer à la valeur critique ≈ 2 300.

> [!INDICATION]
> Quel est le profil de vitesse en laminaire (Poiseuille) ? Et en turbulent ?

#### Solution
$$u = \frac{Q_v}{S} = \frac{2{,}78\times10^{-5}}{2{,}83\times10^{-5}} \approx 0{,}98\ \mathrm{m/s}$$

$$\boxed{Re = \frac{\rho\,u\,d}{\eta} = \frac{720\times 0{,}98\times 6\times10^{-3}}{0{,}65\times10^{-3}} \approx 6{,}5\times10^{3}}$$

$Re > 2\,300$ : l'écoulement est **turbulent** (non laminaire). Le profil n'est **ni uniforme ni parabolique** : profil aplati au centre avec un fort gradient pariétal.

### Q15
> [!INDICATION]
> Modéliser la pompe : elle fait circuler le débit Q_v en élevant sa pression de P_atm (réservoir, retour du surplus) à P_atm + ∆P. Puissance hydraulique d'une pompe : P = Q_v × ∆P.

#### Solution
$$\boxed{P_{pompe} = Q_v\,\Delta P = \frac{100\times10^{-3}}{3600}\times 3\times10^{5} \approx 8{,}3\ \mathrm{W}}$$

Puissance hydraulique minimale (rendement 1) ; la puissance électrique consommée est supérieure à cause du rendement de la pompe.

> [!METHODE]
> Puissance des forces de pression à travers une section : $\mathcal{P} = Q_v\,\Delta P$ — toujours faire le bilan des pressions entre l'amont (réservoir, P_atm) et l'aval (injecteurs, P_atm + ∆P).

#### Compléments de cours — Partie I (thermochimie, cycle moteur, fluides)

**Thermochimie.** Loi de Hess : $\Delta_r H^\circ = \sum_i \nu_i\,\Delta_f H^\circ(\text{constituant } i)$ (produits comptés positivement, réactifs négativement) ; $\Delta_f H^\circ = 0$ pour tout corps pur simple. Une combustion est exothermique ($\Delta_r H^\circ < 0$). Pour comparer des carburants « à émissions de CO₂ égales », rapporter l'enthalpie de combustion au nombre de moles de CO₂ formées (Q3–Q4).

**Gaz parfait et transformations.** Loi de Laplace (adiabatique réversible) : $PV^\gamma = \mathrm{cste}$ et $TV^{\gamma-1} = \mathrm{cste}$ ; $C_{pm} - C_{vm} = R$ et $\gamma = C_{pm}/C_{vm}$ donnent $C_{vm} = R/(\gamma-1)$. Travail d'une adiabatique réversible : $W = \frac{P_f V_f - P_i V_i}{\gamma-1} = \Delta U$. Premier principe sur un cycle : $\Delta U = 0$, donc $W_{net} = Q_{net}$ ; rendement $r = \frac{|W_{net}|}{Q_{reçue\ (source\ chaude)}}$. Cycle de Carnot : $r_{Carnot} = 1 - T_{fr}/T_{ch}$, rendement maximal entre deux sources.

**Écoulement dans une conduite.** Nombre de Reynolds $Re = \rho u d/\eta$ avec $u = Q_v/S$ vitesse débitante. $Re \lesssim 2\,300$ : laminaire, profil parabolique (Poiseuille) ; $Re$ grand : turbulent, profil aplati. Puissance hydraulique d'une pompe : $\mathcal{P} = Q_v\,\Delta P$.

## Partie II — Traction ferroviaire

Cette partie (2 questions) applique la mécanique des ondes sur un câble tendu à la caténaire d'un TGV. **Rappel de cours** : sur une corde (ou un câble) tendue, de tension T et de masse linéique μ, une onde transversale progressive se propage à la célérité $c = \sqrt{T/\mu}$ (démonstration de cours admise ici) ; dilatation linéique : $\frac{\Delta L}{L} = \alpha\,\Delta T$.

### Q16
> [!INDICATION]
> Phénomène : le pantographe excite des ondes transversales sur la caténaire ; quelle condition la célérité des ondes c = √(T/μ) doit-elle remplir devant la vitesse v du train pour que le contact ne se rompe pas ?

> [!INDICATION]
> Condition v < c, soit T > μ v² ; calculer μ = ρ S (cuivre, section 150 mm²) et convertir 500 km/h en m/s.

#### Solution
Description (moins de 50 mots, mots-clés en gras) : le pantographe excite sur la caténaire des **ondes mécaniques transversales**, de célérité $c = \sqrt{T/\mu}$ (T = **tension**, μ = **masse linéique**) ; si la vitesse $v$ du train atteint $c$, les ondes s'accumulent devant l'archet (**choc**) et le contact se rompt : il faut $v < c$, soit $T > \mu v^2$.

$$\mu = \rho_{Cu}\,S = 9\,000\times 150\times10^{-6} = 1{,}35\ \mathrm{kg/m}, \qquad v = \frac{500}{3{,}6} = 138{,}9\ \mathrm{m/s}$$

$$T_{min} = \mu\,v^2 = 1{,}35\times 138{,}9^2$$

$$\boxed{T_{min} \approx 2{,}6\times10^{4}\ \mathrm{N}}$$

> [!METHODE]
> Retenir le « mur d'ondes » d'une caténaire : la vitesse du train doit rester inférieure à la célérité des ondes sur le câble, d'où une tension minimale $T > \mu v^2$ (et en pratique une marge de sécurité).

### Q17
> [!INDICATION]
> En canicule, le cuivre de la caténaire se dilate : ∆L/L = α ∆T. La caténaire étant fixée à ses extrémités, que devient sa tension T ?

> [!INDICATION]
> Si T diminue, que devient c = √(T/μ), et donc la vitesse maximale admissible du train ?

#### Solution
Réponse (moins de 30 mots, mots-clés en gras) : en canicule, le cuivre se **dilate** ($\Delta L = \alpha L \Delta T$) : la **tension** T de la caténaire diminue, donc la **célérité** $c = \sqrt{T/\mu}$ diminue ; il faut réduire $v$ pour conserver $v < c$.

## Partie III — Véhicule électrique et pile à hydrogène

Cette partie comporte trois blocs : l'électrochimie de la pile H₂/O₂ et son dimensionnement (Q18–Q21), la chimie industrielle du vaporeformage (Q22–Q23), et l'électronique de l'alimentation (Q24–Q32). **Rappels de cours** : f.é.m. d'une pile $E = E_{cathode} - E_{anode}$ (potentiels standard donnés) ; loi de Faraday : $Q = nF$ avec $n$ = nombre de moles d'électrons échangés ; variance d'un système siège de réactions $v = N - r + 2 - \varphi$ ; van 't Hoff $\frac{d\ln K^\circ}{dT} = \frac{\Delta_r H^\circ}{RT^2}$ ; Le Chatelier (pression : sens de diminution du nombre de moles gazeuses) ; ALI idéal ($V_+ = V_-$, $i_\pm = 0$).

**Conception d'une pile à hydrogène au laboratoire**

### Q18
> [!INDICATION]
> Dans l'écriture conventionnelle, l'électrode de gauche est l'anode (oxydation) et celle de droite la cathode (réduction) ; le pont salin relie les deux compartiments.

> [!INDICATION]
> Polarités : à l'anode a lieu l'oxydation (libération d'électrons) → borne − ; à la cathode, la réduction (consommation d'électrons) → borne +.

#### Solution
```text
     les e⁻ circulent de (−) vers (+) dans le circuit extérieur
        ┌────────────────────────────────────┐
        ↓                                     │
     ┌─────────┐      pont salin             ┌─────────┐
     │  Pt     │      (2 H⁺ ; SO₄²⁻)         │   Pt    │
 H₂ ─┤ anode   │ ←──────── H⁺ ─────────────→ │ cathode ├─ O₂
(g)  │  (−)    │                            │   (+)   │ (g)
     └─────────┘                            └─────────┘
      compartiment                        compartiment
      anodique, H⁺(aq)                     cathodique, H₂O(l)
```

Anode (−) à gauche (H₂), cathode (+) à droite (O₂), pont salin à l'acide sulfurique entre les deux compartiments.

### Q19
> [!INDICATION]
> Anode : oxyder H₂ en H⁺ en milieu acide, en conservant H et la charge (ajouter des e⁻ à droite).

> [!INDICATION]
> Cathode : réduire O₂ en H₂O en milieu acide (O₂ + H⁺ + e⁻ → H₂O). Bilan : combiner les deux demi-équations pour éliminer les électrons.

#### Solution
Anode (−) :

$$\mathrm{H_2(g) \longrightarrow 2\,H^+(aq) + 2\,e^-}$$

Cathode (+) :

$$\mathrm{O_2(g) + 4\,H^+(aq) + 4\,e^- \longrightarrow 2\,H_2O(l)}$$

Bilan :

$$\boxed{\mathrm{2\,H_2(g) + O_2(g) \longrightarrow 2\,H_2O(l)}}$$

> [!PIEGE]
> L'électron n'apparaît jamais dans l'équation bilan ; multiplier la demi-équation anodique par 2 pour égaliser les 4 e⁻ de la cathode.

**Utilisation par un véhicule électrique**

### Q20
> [!INDICATION]
> Chutes de tension négligées : f.é.m. d'une pile élémentaire = différence des potentiels standard des deux couples (E°(O₂/H₂O) − E°(H⁺/H₂)).

> [!INDICATION]
> Nombre de piles en série N = U_utile/f.é.m. ; courant max I = P_max/U. Chaque H₂ échange 2 e⁻ : débit molaire = I/(2F).

#### Solution
$$E_{pile} = 1{,}23 - 0 = 1{,}23\ \mathrm{V}$$

$$\boxed{N = \frac{150}{1{,}23} \approx 122\ \text{piles en série}}$$

$$I_{max} = \frac{60\,000}{150} = 400\ \mathrm{A}$$

$$\boxed{D_{H_2,\ max} = \frac{I_{max}}{2F} = \frac{400}{2\times 96\,485} \approx 2{,}1\times10^{-3}\ \mathrm{mol/s}}$$

### Q21
> [!INDICATION]
> Énergie demandée = P × durée (convertir les kWh en joules). Énergie électrique fournie par mole de H₂ à 1,23 V : 2F × 1,23 (2 e⁻ par H₂).

> [!INDICATION]
> Réservoir à 350 bars et ≈ 300 K : H₂ gaz parfait, V = nRT/P.

#### Solution
$$E = 30\ \mathrm{kW}\times 6\ \mathrm{h} = 180\ \mathrm{kWh} = 6{,}48\times10^{8}\ \mathrm{J}$$

$$n_{H_2} = \frac{6{,}48\times10^{8}}{2\times 96\,485\times 1{,}23} \approx 2{,}73\times10^{3}\ \mathrm{mol}$$

$$V = \frac{n_{H_2}RT}{P} = \frac{2{,}73\times10^{3}\times 8{,}314\times 300}{350\times10^{5}}\ \mathrm{m^3}$$

$$\boxed{V \approx 0{,}19\ \mathrm{m^3} \approx 195\ \mathrm{L}}$$

**Commentaire** : environ 5,5 kg de H₂ dans ≈ 200 L à 350 bars (détente à 1 bar en entrée de pile) — un réservoir encombrant ; le stockage de l'hydrogène reste pénalisant en volume.

**Production industrielle du dihydrogène**

### Q22
> [!INDICATION]
> Compter les espèces présentes (CH₄, H₂O, CO, H₂), le nombre de réactions indépendantes (1) et le nombre de phases (1 seule, gaz) ; variance v = N − r + 2 − φ.

> [!INDICATION]
> Quels paramètres intensifs peut-on alors fixer librement (T, P, composition initiale) ?

#### Solution
$$\boxed{v = 4 - 1 + 2 - 1 = 4}$$

(Si le mélange initial est imposé stœchiométrique, $n_{CH_4}^0 = n_{H_2O}^0$, une contrainte supplémentaire donne $v = 3$.)

On peut jouer sur **T, P et la composition initiale** (proportions CH₄/H₂O, par exemple un excès de vapeur d'eau pour déplacer l'équilibre).

### Q23
> [!INDICATION]
> Figure 5 : log K°(a) croît avec T. Par van 't Hoff, quel est le signe de ∆rH° de la réaction (a) ?

> [!INDICATION]
> Effet d'une augmentation de T (van 't Hoff) puis de P : compter ∆ν_gaz = Σν_gaz produits − Σν_gaz réactifs et appliquer Le Chatelier.

> [!INDICATION]
> Rôle du nickel : un catalyseur agit sur la cinétique — modifie-t-il K° ?

#### Solution
La figure 5 montre $\log K^\circ$ croissant avec T : $\frac{d\ln K^\circ}{dT} = \frac{\Delta_r H^\circ}{RT^2} > 0$, donc la réaction (a) est **endothermique**.

- **T ↑** : $K^\circ$ augmente, équilibre déplacé vers la droite (CO + 3 H₂) — favorable. À 1 273 K, $\log K^\circ \approx 6$ soit $K^\circ \approx 10^6 \gg 1$.
- **P ↑** : $\Delta\nu_{gaz} = 4 - 2 = +2 > 0$ ; Le Chatelier : équilibre déplacé vers la gauche (moins de moles gazeuses) — défavorable au rendement.
- **1 000 °C, 25 bars** : la haute température assure un $K^\circ$ très grand et une cinétique rapide (Ni actif à haute température) ; 25 bars est un compromis (pression défavorable au rendement mais favorable à la cinétique et au débit, et technologiquement raisonnable).
- **Nickel** : catalyseur = accélère la réaction sans modifier $K^\circ$. **Il n'améliore pas le rendement thermodynamique.**

> [!PIEGE]
> « Le catalyseur améliore le rendement » est faux en thermodynamique : il ne change que la vitesse d'atteinte de l'équilibre.

**Conversion de puissance et alimentation d'un véhicule électrique**

### Q24
> [!INDICATION]
> Comparer la fréquence de découpage (10 kHz) à la fréquence de variation de v_cons(t) : que vaut v_réd(t) sur quelques périodes de découpage ?

#### Solution
$f_{déc} = 10$ kHz est très supérieure à la fréquence de variation de $v_{cons}(t)$ : sur quelques périodes de découpage, $v_{réd}(t) = K\,v_{cons}(t)$ est **quasi constante** (niveau quasiment horizontal). C'est pourquoi elle n'apparaît pas comme une courbe évolutive sur le chronogramme, qui ne montre que la porteuse triangulaire $\Delta(t)$.

### Q25
> [!INDICATION]
> Loi de commande : v_déc = +E si v_réd > ∆(t), −E sinon ; ∆(t) triangulaire balaie uniformément [−1 V, +1 V]. Quelle fraction du temps v_réd = 0,5 V est-il supérieur à ∆ ?

#### Solution
Rapport cyclique $\alpha = (1 + 0{,}5)/2 = 0{,}75$ :

```text
vdéc(t)
 +E ────┐     ┌─────────┐     ┌────
        │     │         │     │
  0 ────┼─────┘         └─────┘──────
        │
 −E ────┘
        └───┬─────┬─────┬─────┬──→ t
           0   0,75Tdéc  Tdéc  2Tdéc
        (haut 75 % de la période, bas 25 % ; moyenne = 0,5 E par période)
```

### Q26
> [!INDICATION]
> Valeur moyenne du créneau ±E sur une période de découpage, en fonction de v_réd : utiliser la fraction du temps où ∆(t) < v_réd.

> [!INDICATION]
> Écrire la condition ⟨v_déc⟩ = v_cons(t₀) et isoler K.

#### Solution
$$\langle v_{déc}\rangle = E\,\frac{1+v_{réd}}{2} - E\,\frac{1-v_{réd}}{2} = E\,v_{réd} = E\,K\,v_{cons}(t_0)$$

$$\boxed{K = \frac{1}{E}}$$

> [!METHODE]
> En MLI (modulation de largeur d'impulsion), la valeur moyenne du signal découpé reproduit la consigne : c'est le principe de l'onduleur. Le coefficient K = 1/E ramène l'échelle [−1 V, +1 V] de la porteuse à l'échelle de la tension de la source E.

### Q27
> [!INDICATION]
> Repérer la réaction positive (retour de la sortie vers l'entrée +) : c'est elle qui crée l'hystérésis. Quels composants la réalisent (R₁, R₂ autour de ALI 1) ?

> [!INDICATION]
> Entrée et sortie de l'étage : entrée = borne + (via R₁, depuis V_s2), sortie = V_s1 ; la borne − est à la masse.

#### Solution
Étage comparateur à hystérésis = **ALI 1 + R₁ + R₂** (R₂ reboucle la sortie $V_{s1}$ sur la borne **+**, R₁ amène $V_{s2}$ sur cette même borne) ; borne **−** à la masse ; sortie = $V_{s1} = \pm V_{sat}$.

```text
        R1                R2
  Vs2 ──/\/\──┬──────────/\/\──┬──→ + ALI1 ── Vs1 (= ±Vsat)
              └─────────────────┘   (réaction positive)
  masse ────────────────────────→ − ALI1
```

### Q28
> [!INDICATION]
> Basculement quand V₊ = V₋ = 0 : exprimer V₊ (diviseur de tension R₁, R₂ entre V_s2 et V_s1) et en déduire les deux seuils en fonction de V_sat, R₁, R₂.

> [!INDICATION]
> Sens de parcours : la sortie ne bascule que quand l'entrée franchit le seuil fixé par l'état courant de la sortie — tracer le cycle (deux paliers ±V_sat, deux sauts verticaux).

#### Solution
$$V_+ = \frac{V_{s2}/R_1 + V_{s1}/R_2}{1/R_1 + 1/R_2}$$

Basculement pour $V_+ = 0$, soit $V_{s2} = -V_{s1} R_1/R_2$ :

$$\boxed{V_H = +V_{sat}\frac{R_1}{R_2}, \qquad V_B = -V_{sat}\frac{R_1}{R_2}}$$

```text
Vs1
 +Vsat ─────────┐          ┌─────────
                │          │
  0 ────────────┼──────────┼────────→ Vs2
                │          │
 −Vsat ─────────┘          └─────────
           V_B = −Vsat R1/R2   V_H = +Vsat R1/R2
```

Parcours **horaire** : tant que $V_{s2} < V_H$, sortie à $-V_{sat}$ ; au-delà de $V_H$, bascule à $+V_{sat}$ ; tant que $V_{s2} > V_B$, sortie à $+V_{sat}$ ; sous $V_B$, bascule à $-V_{sat}$. La réaction positive mémorise l'état courant, d'où l'hystérésis.

### Q29
> [!INDICATION]
> L'autre étage (ALI 2) reçoit V_s1 par une résistance et comporte un condensateur en retour : c'est l'intégrateur. Quels composants (R₃, C) et quelles bornes ?

#### Solution
Étage intégrateur = **ALI 2 + R₃ + C** : entrée par R₃ sur la borne **−** (depuis $V_{s1}$), condensateur C entre sortie $V_{s2}$ et borne **−**, borne **+** à la masse ; sortie = $V_{s2}$.

```text
              R3                C
  Vs1 ──/\/\──┬──────┬────────┤├────────┬──→ − ALI2 ── Vs2
              │      │                   │
              └──────┴───────────────────┘
  masse ───────────────────────────────→ + ALI2
```

### Q30
> [!INDICATION]
> ALI idéal en régime linéaire : V₋ = V₊ = 0 et i₋ = 0. Loi des nœuds au nœud − avec le courant dans R₃ et celui dans C.

#### Solution
$$\frac{V_{s1}}{R_3} + C\frac{d(0 - V_{s2})}{dt} = 0$$

$$\boxed{\frac{dV_{s2}}{dt} = -\frac{V_{s1}}{R_3 C}}$$

Intégrateur inverseur : $V_{s2}(t) = -\frac{1}{R_3 C}\int V_{s1}\,dt$. Avec $V_{s1} = \pm V_{sat}$ constant par morceaux, $V_{s2}$ est une rampe (triangle).

### Q31
> [!INDICATION]
> Deux conditions indépendantes : (1) amplitude du triangle = seuils de basculement ±V_sat R₁/R₂ = ±1 V ; (2) fréquence : la rampe de pente V_sat/(R₃C) doit varier de 2 V en une demi-période T/2.

#### Solution
Amplitude ±1 V :

$$\boxed{\frac{R_1}{R_2} = \frac{1}{V_{sat}} = \frac{1}{15}}$$

Fréquence 10 kHz ($T = 100\ \mu$s, $T/2 = 50\ \mu$s) :

$$\frac{V_{sat}}{R_3 C}\times\frac{T}{2} = 2\ \mathrm{V}$$

$$\boxed{R_3 C = \frac{V_{sat}}{4 f_{déc}} = 3{,}75\times10^{-4}\ \mathrm{s}}$$

### Q32
> [!INDICATION]
> Un ALI réel a 5 broches : 2 entrées, 1 sortie... et 2 alimentations. Quelles sont-elles ici (V_sat = ±15 V) ?

#### Solution
Les deux connexions non représentées sont les **bornes d'alimentation** de l'ALI : $+V_{CC} = +15$ V et $-V_{CC} = -15$ V (ici $\pm V_{sat}$).

#### Compléments de cours — Partie III (pile, équilibre chimique, électronique)

**Pile à combustible H₂/O₂.** Anode (−) : $\mathrm{H_2 \to 2H^+ + 2e^-}$ ; cathode (+) : $\mathrm{O_2 + 4H^+ + 4e^- \to 2H_2O}$ ; f.é.m. (chutes négligées) $E = E^\circ_{cathode} - E^\circ_{anode} = 1{,}23$ V. Loi de Faraday : charge échangée $Q = nF$ ; 2 e⁻ par H₂ donc débit molaire $\dot n_{H_2} = I/(2F)$ ; énergie électrique par mole de H₂ à la tension U : $2F\,U$. Stockage gazeux (gaz parfait) : $V = nRT/P$.

**Équilibre chimique.** Variance $v = N - r + 2 - \varphi$ (N espèces, r réactions indépendantes, φ phases). Van 't Hoff : $\frac{d\ln K^\circ}{dT} = \frac{\Delta_r H^\circ}{RT^2}$ (T ↑ déplace l'équilibre dans le sens endothermique). Le Chatelier : une augmentation de pression déplace l'équilibre dans le sens d'une diminution du nombre de moles gazeuses ($\Delta\nu_{gaz} > 0$ → sens rétrograde). Un catalyseur accélère la réaction dans les deux sens sans changer $K^\circ$.

**Électronique linéaire (ALI idéal).** Hypothèses : $V_+ = V_-$ (si contre-réaction négative), $i_+ = i_- = 0$, saturation à $\pm V_{sat}$. Comparateur à hystérésis (trigger de Schmitt) : réaction positive (R₂ vers +), seuils $\pm V_{sat} R_1/R_2$, cycle parcouru en sens horaire. Intégrateur : entrée par R sur −, C en retour, $\dot V_s = -V_e/(RC)$. Générateur de triangle = comparateur à hystérésis bouclé sur l'intégrateur : le créneau $\pm V_{sat}$ est intégré en rampe, qui fait à son tour basculer le comparateur. MLI : le rapport cyclique d'un créneau ±E comparé à une porteuse uniforme sur [−1 V, +1 V] vaut $(1+v_{réd})/2$, d'où $\langle v_{déc}\rangle = E\,v_{réd}$ et $K = 1/E$.

## Bilan

**Méthodes à retenir** :

- Thermochimie : loi de Hess ; comparer des carburants « à CO₂ émis égal » en rapportant l'enthalpie de combustion au nombre de moles de CO₂ formées (Q2–Q4).
- Cycle moteur : loi de Laplace pour les adiabatiques, premier principe sur le cycle ($W = Q$), rendement = $|W|/Q_{source\ chaude}$, comparaison à Carnot ; un cycle = 2 tours de vilebrequin (Q5–Q12).
- Fluides : $Re = \rho u d/\eta$, profil laminaire parabolique vs turbulent aplati ; pompe : $\mathcal{P} = Q_v \Delta P$ (Q14–Q15).
- Ondes sur un câble : célérité $c = \sqrt{T/\mu}$, condition de captage $v < c$ (Q16–Q17).
- Pile H₂/O₂ : $E = 1{,}23$ V, $\dot n_{H_2} = I/(2F)$, stockage $V = nRT/P$ (Q18–Q21).
- Équilibre : variance $v = N - r + 2 - \varphi$, van 't Hoff (T), Le Chatelier (P, $\Delta\nu_{gaz}$), catalyseur sans effet sur $K^\circ$ (Q22–Q23).
- Électronique : MLI ($K = 1/E$), comparateur à hystérésis (seuils $\pm V_{sat} R_1/R_2$), intégrateur ($\dot V_s = -V_e/RC$), conditions $R_1/R_2 = 1/15$ et $R_3 C = 3{,}75\times10^{-4}$ s (Q24–Q32).

**Pré-requis à revoir** : enthalpies standard de formation et loi de Hess ; gaz parfait (Laplace, Mayer) et premier principe ; Reynolds et pertes de charge ; ondes sur une corde tendue et dilatation thermique ; potentiels standard et loi de Faraday ; variance, van 't Hoff, Le Chatelier ; ALI idéal, comparateur à hystérésis, intégrateur, MLI.

**Questions classiques transposables** : Q3–Q4 (émissions de CO₂ par énergie utile), Q7–Q10 (cycle de Beau de Rochas complet), Q11 (comparaison à Carnot), Q12 (puissance d'un moteur 4 temps), Q14–Q15 (Reynolds, puissance de pompe), Q16 (caténaire = corde tendue), Q20–Q21 (dimensionnement pile et réservoir), Q22–Q23 (variance et déplacements d'équilibre), Q26–Q31 (MLI et oscillateur à relaxation à ALI).

**Limites** : les figures 1 à 8 de l'énoncé sont des images non OCRisées ; les questions qui s'y appuient (Q6, Q18, Q23, Q25, Q27–Q29) ont été traitées par la méthode et les réponses déductibles du texte, les tracés étant décrits en texte ; la figure 5 a été lue approximativement (log K° ≈ 6 à 1 273 K). La revue détaille ces limites et les incohérences mineures du tableau 1.

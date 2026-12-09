# CCINP PSI — Physique-chimie 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique filière PSI de Physique-chimie du concours CCINP, session 2018 (PSIPC03, mercredi 2 mai, 8 h – 12 h, calculatrices autorisées). Le sujet, intitulé « Motorisation et ressource énergétique », comporte **trois parties indépendantes** et **32 questions** (poids approximatifs : 45 %, 10 %, 45 %) :

- **Partie I — Véhicule automobile thermique** (Q1–Q15) : thermochimie des combustions (méthane, GPL, essence SP98), étude du cycle idéalisé de Beau de Rochas du moteur PSA EB2 (diagramme de Watt, travail, chaleur, rendement, puissance, consommation à 130 km/h), puis écoulement du carburant dans les durites (nombre de Reynolds, puissance de la pompe) ;
- **Partie II — Traction ferroviaire** (Q16–Q17) : ondes mécaniques sur la caténaire, condition de captage du courant (célérité des ondes contre vitesse du train), effet d'une forte chaleur ;
- **Partie III — Véhicule électrique et pile à hydrogène** (Q18–Q32) : pile H₂/O₂ (schéma, demi-équations, nombre d'éléments en série, débit de H₂, dimensionnement du réservoir sous 350 bars), vaporeformage du méthane (variance, déplacements d'équilibre, rôle du catalyseur), puis électronique de l'alimentation d'une phase de machine synchrone : onduleur à MLI (Q24–Q26) et générateur de tension triangulaire à ALI (comparateur à hystérésis et intégrateur, Q27–Q32).

**Limite de la source** : l'extraction textuelle ne contient pas le tracé des figures 1 à 8 (images sans texte). Lorsqu'une question s'appuie sur une figure, la méthode est donnée et la réponse déductible du texte est indiquée ; les schémas demandés (Q6, Q18, Q25, Q27–Q29) sont décrits en texte. La figure 5 (log K° en fonction de T) est lue approximativement.

## Partie I — Véhicule automobile thermique

**Étude comparative des différents carburants**

### Q1
#### Solution
Combustion complète d'une mole de chaque hydrocarbure par le dioxygène, produits : vapeur d'eau et dioxyde de carbone.

Méthane :

$$\mathrm{CH_4(g) + 2\,O_2(g) \longrightarrow CO_2(g) + 2\,H_2O(g)}$$

Propane :

$$\mathrm{C_3H_8(g) + 5\,O_2(g) \longrightarrow 3\,CO_2(g) + 4\,H_2O(g)}$$

Butane :

$$\mathrm{C_4H_{10}(g) + \frac{13}{2}\,O_2(g) \longrightarrow 4\,CO_2(g) + 5\,H_2O(g)}$$

Octane (essence SP98) :

$$\mathrm{C_8H_{18}(g) + \frac{25}{2}\,O_2(g) \longrightarrow 8\,CO_2(g) + 9\,H_2O(g)}$$

### Q2
#### Solution
Loi de Hess à 298 K ($\Delta_f H^\circ(\mathrm{O_2}) = 0$, corps pur simple) :

$$\Delta_r H_1^\circ = \Delta_f H^\circ(\mathrm{CO_2}) + 2\Delta_f H^\circ(\mathrm{H_2O(g)}) - \Delta_f H^\circ(\mathrm{CH_4})$$

$$\boxed{\Delta_r H_1^\circ = -393{,}5 + 2\times(-241{,}8) - (-74{,}8) = -802{,}3\ \mathrm{kJ\cdot mol^{-1}}}$$

Le signe est **négatif** : la combustion du méthane est **exothermique** (elle libère de la chaleur).

### Q3
#### Solution
Énergie libérée par mole de CO₂ formée = $|\Delta_r H^\circ|$ divisé par le nombre de moles de CO₂ produites.

Méthane : 1 mol de CO₂ par mole de CH₄ :

$$\boxed{\frac{802{,}3}{1} = 802{,}3\ \mathrm{kJ\ per\ mol\ de\ CO_2}}$$

GPL : une mole de GPL = 0,5 mol de propane + 0,5 mol de butane, donc $\nu_{\mathrm{CO_2}} = 0{,}5\times 3 + 0{,}5\times 4 = 3{,}5$ :

$$\boxed{\frac{2\,351}{3{,}5} \approx 672\ \mathrm{kJ\ per\ mol\ de\ CO_2}}$$

Essence SP98 : 8 mol de CO₂ par mole d'octane :

$$\boxed{\frac{5\,068}{8} \approx 634\ \mathrm{kJ\ per\ mol\ de\ CO_2}}$$

| Combustible | Énergie libérée par mol de CO₂ formée |
|---|---|
| GNV (CH₄) | ≈ 802 kJ |
| GPL | ≈ 672 kJ |
| SP98 | ≈ 634 kJ |

### Q4
#### Solution
**Oui.** À énergie utile égale, le GPL émet moins de CO₂ que l'essence, car il libère davantage d'énergie par mole de CO₂ formée (≈ 672 kJ contre ≈ 634 kJ, soit environ 6 % de CO₂ en moins). Le bonus écologique accordé au GPL contribue donc bien à limiter les émissions de CO₂ (le GNV serait encore plus favorable, ≈ 802 kJ/mol de CO₂).

**Étude thermodynamique du moteur PSA EB2**

### Q5
#### Solution
La cylindrée est le volume balayé par l'ensemble des 3 cylindres lors d'un cycle : $3(V_2 - V_1) = 1\,199\ \mathrm{cm^3}$, donc $V_2 - V_1 = 399{,}7\ \mathrm{cm^3}$. Avec le rapport volumétrique $\delta = V_2/V_1 = 11$ (V₁ au point mort haut, V₂ au point mort bas) :

$$V_1 = \frac{399{,}7}{10} \approx 40\ \mathrm{cm^3}$$

$$\boxed{V_1 \approx 40\ \mathrm{cm^3}\ (\mathrm{PMH}), \qquad V_2 = 11\,V_1 \approx 440\ \mathrm{cm^3}\ (\mathrm{PMB})}$$

(cohérent avec le tableau 1 : A à 40 cm³, B à 440 cm³).

### Q6
#### Solution
Diagramme de Watt (P en ordonnée, V d'un cylindre en abscisse), cycle parcouru A → B → C → D → E → B → A :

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

Cycle réel (moins de 50 mots) : dans le cycle réel, la combustion n'est pas instantanée à volume constant (elle s'étale sur le début de la détente), les transformations sont irréversibles (frottements, pertes thermiques aux parois), et les soupapes s'ouvrent avec avance : le diagramme réel est arrondi, d'aire inférieure.

### Q7
#### Solution
BC est une adiabatique réversible : loi de Laplace $P V^\gamma = \mathrm{cste}$ et loi des gaz parfaits.

$$P_C = P_B\left(\frac{V_B}{V_C}\right)^\gamma = 1\times 11^{1{,}4}\ \mathrm{bar}$$

$$\boxed{P_C \approx 28{,}7\ \mathrm{bar}}$$

$$T_C = T_B\left(\frac{V_B}{V_C}\right)^{\gamma-1} = 300\times 11^{0{,}4}\ \mathrm{K}$$

$$\boxed{T_C \approx 783\ \mathrm{K}}$$

DE est une adiabatique réversible avec $P_E = 4$ bar donné :

$$P_D = P_E\left(\frac{V_E}{V_D}\right)^\gamma = 4\times 11^{1{,}4}\ \mathrm{bar}$$

$$\boxed{P_D \approx 115\ \mathrm{bar}}$$

### Q8
#### Solution
BC adiabatique réversible : $Q = 0$, donc $W_{BC} = \Delta U$, ou directement :

$$W_{BC} = \frac{P_C V_C - P_B V_B}{\gamma - 1}$$

$$W_{BC} = \frac{(28{,}7\times10^5)(40\times10^{-6}) - (10^5)(440\times10^{-6})}{0{,}4}\ \mathrm{J}$$

$$\boxed{W_{BC} \approx +177\ \mathrm{J}}$$

(travail **reçu** par le gaz, positif en compression).

### Q9
#### Solution
CD est isochore : $W = 0$ et $Q_{CD} = \Delta U = n C_{vm}(T_D - T_C)$. La quantité de gaz est celle admise à B (soupapes fermées) :

$$n = \frac{P_B V_B}{R T_B} = \frac{(10^5)(440\times10^{-6})}{8{,}314\times 300} = 1{,}76\times10^{-2}\ \mathrm{mol}$$

$$C_{vm} = \frac{R}{\gamma - 1} = \frac{8{,}314}{0{,}4} = 20{,}8\ \mathrm{J\cdot mol^{-1}\cdot K^{-1}}$$

$$Q_{CD} = n\,C_{vm}\,(T_D - T_C)$$

$$\boxed{Q_{CD} \approx 1{,}76\times10^{-2}\times 20{,}8\times(2\,820 - 783) \approx +747\ \mathrm{J}}$$

(transfert thermique **reçu** par le gaz lors de l'explosion).

### Q10
#### Solution
Sur le cycle, $\Delta U = 0$ donc $W_{net} = Q_{net} = Q_{CD} + Q_{EB}$ (les travaux des isobares AB et BA se compensent, les isochores CD et EB ont un travail nul). Avec $Q_{EB} = -328$ J (chaleur cédée) :

$$W_{net} = 747 - 328 = -419\ \mathrm{J}$$

Le gaz fournit 419 J par cycle et par cylindre. Seule $Q_{CD}$ est une chaleur reçue :

$$\boxed{R_{dt} = \frac{|W_{net}|}{Q_{CD}} = \frac{419}{747} \approx 0{,}56}$$

(56 % ; on vérifie $W_{net} = W_{BC} + W_{DE} = 177 - 596 = -419$ J).

### Q11
#### Solution
Rendement d'un cycle de Carnot entre les températures extrêmes $T_{fr}$ et $T_{ch}$ :

$$\boxed{R_{Carnot} = 1 - \frac{T_{fr}}{T_{ch}} = 1 - \frac{300}{2\,820} \approx 0{,}89}$$

**Conclusion** : $R_{dt} \approx 0{,}56 < R_{Carnot} \approx 0{,}89$. Le cycle de Beau de Rochas est inférieur au cycle de Carnot entre les mêmes températures extrêmes, ce qui est conforme au second principe : Carnot réalise le rendement maximal entre deux sources données.

### Q12
#### Solution
Un cycle thermodynamique correspond à deux tours de vilebrequin : à 5 750 tr/min, la fréquence des cycles est $5\,750/(2\times 60) = 47{,}9$ Hz. Avec 3 cylindres et 419 J fournis par cycle et par cylindre :

$$P = 3\times|W_{net}|\times\frac{N}{120} = 3\times 419\times\frac{5\,750}{120}\ \mathrm{W}$$

$$\boxed{P \approx 6{,}02\times10^{4}\ \mathrm{W} = 60{,}2\ \mathrm{kW} \approx \frac{60\,230}{735{,}4} \approx 82\ \mathrm{ch}}$$

**Oui**, le cycle est compatible avec la puissance maximale annoncée de 82 ch à 5 750 tr/min.

### Q13
#### Solution
Par cycle et par cylindre, la chaleur $Q_{CD} = 747$ J provient de la combustion de $n_{oct}$ moles d'octane, avec $|\Delta_r H_3^\circ| = 5\,068\times10^6\ \mathrm{J\cdot mol^{-1}}$ :

$$n_{oct} = \frac{747}{5\,068\times10^6} = 1{,}47\times10^{-4}\ \mathrm{mol}$$

Masse ($M = 114\ \mathrm{g\cdot mol^{-1}}$) puis volume ($\rho = 720\ \mathrm{kg\cdot m^{-3}} = 0{,}720\ \mathrm{g\cdot cm^{-3}}$) :

$$V_{oct} = \frac{n_{oct}\,M}{\rho} = \frac{1{,}47\times10^{-4}\times 114}{0{,}720} \approx 2{,}33\times10^{-2}\ \mathrm{cm^3}$$

À 3 600 tr/min, chaque cylindre effectue 30 cycles par seconde ; débit volumique des 3 cylindres :

$$Q_v = 3\times 30\times 2{,}33\times10^{-2} \approx 2{,}10\ \mathrm{cm^3/s} = 7{,}56\ \mathrm{L/h}$$

À 130 km/h :

$$\boxed{\text{consommation} = \frac{7{,}56\times 100}{130} \approx 5{,}8\ \mathrm{L/100\,km}}$$

Rejet de CO₂ : 8 mol de CO₂ par mole d'octane, soit $8\times 1{,}47\times10^{-4}\times 44 = 5{,}19\times10^{-2}$ g de CO₂ par cycle et par cylindre ; débit massique $90\times 5{,}19\times10^{-2} \approx 4{,}67\ \mathrm{g/s}$. À 130 km/h = 36,1 m/s :

$$\boxed{\text{rejet de CO}_2 = \frac{4{,}67}{36{,}1}\times 1000 \approx 129\ \mathrm{g/km}}$$

**Commentaire** : ordre de grandeur cohérent avec les données constructeur (4,3 L/100 km et 99 g/km en cycle mixte, 5,7 L/100 km à l'essai) ; les valeurs trouvées sont supérieures, ce qui est logique : le modèle suppose le cycle à pleine puissance à 3 600 tr/min, alors qu'un usage autoroutier stabilisé à 130 km/h correspond à un point de fonctionnement différent, et le cycle mixte constructeur inclut des phases peu chargées.

**Approvisionnement en carburant**

### Q14
#### Solution
Vitesse débitante dans une durite de diamètre $d = 6$ mm, de section $S = \pi d^2/4 = 2{,}83\times10^{-5}\ \mathrm{m^2}$, pour $Q_v = 100\ \mathrm{L/h} = 2{,}78\times10^{-5}\ \mathrm{m^3/s}$ :

$$u = \frac{Q_v}{S} = \frac{2{,}78\times10^{-5}}{2{,}83\times10^{-5}} \approx 0{,}98\ \mathrm{m/s}$$

Nombre de Reynolds ($\rho = 720\ \mathrm{kg\cdot m^{-3}}$, $\eta = 0{,}65\times10^{-3}\ \mathrm{Pa\cdot s}$) :

$$\boxed{Re = \frac{\rho\, u\, d}{\eta} = \frac{720\times 0{,}98\times 6\times10^{-3}}{0{,}65\times10^{-3}} \approx 6{,}5\times10^{3}}$$

$Re \gg 2\,300$ : l'écoulement est **turbulent** (non laminaire). Le profil de vitesse n'est **ni uniforme ni parabolique** : c'est un profil aplati au centre, avec un fort gradient de vitesse au voisinage des parois (couche limite).

### Q15
#### Solution
Modèle : la pompe fait circuler en boucle le débit $Q_v$ (le surplus non injecté retourne au réservoir à $P_{atm}$) en élevant sa pression de $P_{atm}$ à $P_{atm} + \Delta P$. La puissance hydraulique (utile) fournie au fluide est :

$$\boxed{P_{pompe} = Q_v\,\Delta P = \frac{100\times10^{-3}}{3600}\times 3\times10^{5} \approx 8{,}3\ \mathrm{W}}$$

C'est une puissance hydraulique minimale (pompe de rendement 1) ; la puissance électrique consommée par la pompe est supérieure (rendement < 1).

## Partie II — Traction ferroviaire

### Q16
#### Solution
Phénomène (moins de 50 mots, mots-clés en gras à défaut de soulignement) : le pantographe excite sur la caténaire des **ondes mécaniques transversales**, de célérité $c = \sqrt{T/\mu}$ (T = **tension**, μ = **masse linéique**). Si la vitesse $v$ du train atteint $c$, les ondes s'accumulent devant l'archet (**choc**), le contact se rompt : il faut $v < c$, soit $T > \mu v^2$.

Application numérique : $\mu = \rho_{Cu}\,S = 9\,000\times 150\times10^{-6} = 1{,}35\ \mathrm{kg/m}$ et $v = 500/3{,}6 = 138{,}9\ \mathrm{m/s}$ :

$$T_{min} = \mu\, v^2 = 1{,}35\times 138{,}9^{2}$$

$$\boxed{T_{min} \approx 2{,}6\times10^{4}\ \mathrm{N}}$$

### Q17
#### Solution
(Moins de 30 mots, mots-clés en gras) : en canicule, le cuivre se **dilate** ($\Delta L = \alpha L\Delta T$) : la **tension** T de la caténaire diminue, donc la **célérité** $c = \sqrt{T/\mu}$ des ondes diminue ; il faut réduire $v$ pour conserver $v < c$.

## Partie III — Véhicule électrique et pile à hydrogène

**Conception d'une pile à hydrogène au laboratoire**

### Q18
#### Solution
Schéma (d'après l'écriture conventionnelle Pt / H₂(g) / H⁺(aq) // O₂(g) / H₂O / Pt) :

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

- **Anode (−)** à gauche : électrode où a lieu l'oxydation de H₂ ;
- **Cathode (+)** à droite : électrode où a lieu la réduction de O₂ ;
- le pont salin (acide sulfurique) assure la jonction ionique et la conduction des H⁺.

### Q19
#### Solution
Demi-équation à l'anode (−), oxydation de H₂ :

$$\mathrm{H_2(g) \longrightarrow 2\,H^+(aq) + 2\,e^-}$$

Demi-équation à la cathode (+), réduction de O₂ en milieu acide :

$$\mathrm{O_2(g) + 4\,H^+(aq) + 4\,e^- \longrightarrow 2\,H_2O(l)}$$

Équation bilan (combinaison ×2 de la demi-équation anodique + 1 cathodique) :

$$\boxed{\mathrm{2\,H_2(g) + O_2(g) \longrightarrow 2\,H_2O(l)}}$$

**Utilisation par un véhicule électrique**

### Q20
#### Solution
En négligeant les chutes de tension (anodique, cathodique, ohmique), la f.é.m. d'une pile élémentaire vaut la différence des potentiels standard (valeurs admises à 348 K) :

$$E_{pile} = E^\circ(\mathrm{O_2/H_2O}) - E^\circ(\mathrm{H^+/H_2}) = 1{,}23 - 0 = 1{,}23\ \mathrm{V}$$

Nombre de piles en série pour délivrer 150 V :

$$\boxed{N = \frac{150}{1{,}23} \approx 122\ \text{piles en série}}$$

Courant maximal : $I_{max} = P_{max}/U = 60\,000/150 = 400$ A. Chaque molécule de H₂ échange 2 électrons, donc :

$$\boxed{D_{H_2,\ max} = \frac{I_{max}}{2F} = \frac{400}{2\times 96\,485} \approx 2{,}1\times10^{-3}\ \mathrm{mol/s}}$$

### Q21
#### Solution
Énergie demandée : $E = 30\ \mathrm{kW}\times 6\ \mathrm{h} = 180\ \mathrm{kWh} = 6{,}48\times10^{8}\ \mathrm{J}$. À 1,23 V par pile élémentaire, l'énergie électrique fournie par mole de H₂ (2 électrons) vaut $2F\times 1{,}23$ :

$$n_{H_2} = \frac{6{,}48\times10^{8}}{2\times 96\,485\times 1{,}23} \approx 2{,}73\times10^{3}\ \mathrm{mol}$$

Stockage dans le réservoir à 350 bars et ≈ 300 K (H₂ assimilé à un gaz parfait) :

$$V = \frac{n_{H_2}\,R\,T}{P} = \frac{2{,}73\times10^{3}\times 8{,}314\times 300}{350\times10^{5}}\ \mathrm{m^3}$$

$$\boxed{V \approx 0{,}19\ \mathrm{m^3} \approx 195\ \mathrm{L}}$$

**Commentaire** : il faut stocker environ 5,5 kg de H₂ dans un réservoir d'environ 200 L à 350 bars (détendu à 1 bar en entrée de pile) — un volume comparable à un réservoir d'essence pour une masse de carburant bien moindre : le stockage volumique de l'hydrogène reste pénalisant.

**Production industrielle du dihydrogène**

### Q22
#### Solution
Le système est le siège de la réaction (a) entre 4 espèces gazeuses : CH₄, H₂O, CO, H₂. Une seule réaction indépendante, une seule phase (gaz) :

$$\boxed{v = 4 - 1 + 2 - 1 = 4}$$

(Si l'on impose de plus que le mélange initial soit stœchiométrique, $n_{CH_4}^0 = n_{H_2O}^0$, une contrainte supplémentaire abaisse la variance à 3.)

On peut jouer sur **la température T, la pression P et la composition initiale** du mélange (proportions CH₄/H₂O, par exemple un excès de vapeur d'eau).

### Q23
#### Solution
La figure 5 montre $\log K^\circ(a)$ croissant avec T : par van 't Hoff, $\frac{d\ln K^\circ}{dT} = \frac{\Delta_r H^\circ}{RT^2} > 0$, la réaction (a) est **endothermique**.

- **Augmentation de T** : $K^\circ$ augmente, l'équilibre se déplace vers la droite (formation de CO et H₂) — favorable au rendement. À 1 000 °C (1 273 K), $\log K^\circ \approx 6$ soit $K^\circ \approx 10^{6} \gg 1$ : réaction quasi totale.
- **Augmentation de P** : $\Delta\nu_{gaz} = (1+3)-(1+1) = +2 > 0$, donc d'après Le Chatelier l'équilibre se déplace vers la gauche (vers les réactifs) — défavorable au rendement.
- **Justification des conditions opératoires (1 000 °C, 25 bars)** : la haute température assure un $K^\circ$ très grand et une cinétique rapide (le nickel catalyse la réaction à haute température) ; 25 bars est un compromis : la pression pénalise le rendement thermodynamique mais augmente les pressions partielles des réactifs (donc la vitesse de réaction) et le débit traité, tout en restant technologiquement raisonnable.
- **Le nickel** est un catalyseur : il abaisse l'énergie d'activation et accélère la réaction, mais ne modifie pas $K^\circ$. **Il n'améliore donc pas le rendement thermodynamique**, seulement la vitesse d'atteinte de l'équilibre.

**Conversion de puissance et alimentation d'un véhicule électrique**

### Q24
#### Solution
La fréquence de découpage $f_{déc} = 10$ kHz est très supérieure à la fréquence de variation de $v_{cons}(t)$ (qui évolue lentement, à une fréquence bien inférieure à $1/T_{déc}$). Sur quelques périodes de découpage, $v_{réd}(t) = K\,v_{cons}(t)$ est donc **quasi constante** (niveau quasiment horizontal) : c'est pourquoi elle n'apparaît pas comme une courbe évolutive sur le chronogramme, qui ne représente que la porteuse triangulaire $\Delta(t)$.

### Q25
#### Solution
Loi de commande : $v_{déc} = +E$ quand $v_{réd} > \Delta(t)$, et $v_{déc} = -E$ quand $v_{réd} < \Delta(t)$. Pour $v_{réd} \approx 0{,}5$ V, $\Delta(t)$ triangulaire balaie uniformément $[-1\ \mathrm{V}, +1\ \mathrm{V}]$ : le rapport cyclique vaut $\alpha = (1 + 0{,}5)/2 = 0{,}75$. Allure sur quelques périodes ($T_{déc} = 100\ \mu$s) :

```text
vdéc(t)
 +E ────┐     ┌─────────┐     ┌────
        │     │         │     │
  0 ────┼─────┘         └─────┘──────
        │
 −E ────┘
        └───┬─────┬─────┬─────┬──→ t
           0   0,75Tdéc  Tdéc  2Tdéc
        (niveau haut pendant 75 % de la période, bas pendant 25 % ;
         valeur moyenne = 0,5 E sur chaque période de découpage)
```

### Q26
#### Solution
Sur une période de découpage, $\Delta(t)$ est à valeurs uniformément réparties sur $[-1\ \mathrm{V}, +1\ \mathrm{V}]$, donc la fraction du temps où $v_{réd} > \Delta$ vaut $(1+v_{réd})/2$. La valeur moyenne de $v_{déc}$ (créneau ±E) est :

$$\langle v_{déc}\rangle = E\,\frac{1+v_{réd}}{2} - E\,\frac{1-v_{réd}}{2} = E\,v_{réd} = E\,K\,v_{cons}(t_0)$$

La condition $\langle v_{déc}\rangle_{[t_0;\,t_0+T_{déc}]} = v_{cons}(t_0)$ donne :

$$\boxed{K = \frac{1}{E}}$$

### Q27
#### Solution
L'étage comparateur à hystérésis est constitué de **ALI 1, de R₁ et de R₂** : la sortie $V_{s1}$ est rebouclée par R₂ sur la borne **non inverseuse (+)**, l'entrée (venue de $V_{s2}$) arrive par R₁ sur cette même borne **+** ; la borne **inverseuse (−)** est à la masse.

- **Entrée** de l'étage : le potentiel $V_+$ (jonction R₁–R₂) ;
- **Sortie** de l'étage : $V_{s1} = \pm V_{sat}$.

```text
        R1                R2
  Vs2 ──/\/\──┬──────────/\/\──┬──→ + ALI1 ── Vs1 (= ±Vsat)
              └─────────────────┘   (réaction positive)
  masse ────────────────────────→ − ALI1
```

### Q28
#### Solution
En régime linéaire idéal, $V_+ = \dfrac{V_{s2}/R_1 + V_{s1}/R_2}{1/R_1 + 1/R_2}$ et $V_- = 0$ : le basculement a lieu quand $V_+ = 0$, soit $V_{s2} = -V_{s1}\,R_1/R_2$. Les **tensions de basculement** sont :

$$\boxed{V_H = +V_{sat}\,\frac{R_1}{R_2}, \qquad V_B = -V_{sat}\,\frac{R_1}{R_2}}$$

Cycle $V_{s1} = f(V_{s2})$ (hystérésis, parcouru dans le **sens horaire**) :

```text
Vs1
 +Vsat ─────────┐          ┌─────────
                │          │
  0 ────────────┼──────────┼────────→ Vs2
                │          │
 −Vsat ─────────┘          └─────────
           V_B = −Vsat R1/R2   V_H = +Vsat R1/R2
```

- tant que $V_{s2} < V_H$, la sortie reste à $-V_{sat}$ ; quand $V_{s2}$ dépasse $V_H$, $V_{s1}$ bascule à $+V_{sat}$ ;
- tant que $V_{s2} > V_B$, la sortie reste à $+V_{sat}$ ; quand $V_{s2}$ passe sous $V_B$, $V_{s1}$ bascule à $-V_{sat}$.

**Justification du sens de parcours** : la réaction positive par R₂ « mémorise » l'état de la sortie ; le basculement n'a lieu que lorsque l'entrée franchit le seuil imposé par l'état courant, ce qui donne le cycle parcouru en sens horaire.

### Q29
#### Solution
L'étage intégrateur est constitué de **ALI 2, de R₃ et de C** : l'entrée (venue de $V_{s1}$) arrive par R₃ sur la borne **inverseuse (−)** ; le condensateur C est placé entre la sortie $V_{s2}$ et cette borne **−** (rétroaction) ; la borne **non inverseuse (+)** est à la masse.

- **Entrée** de l'étage : la borne − (via R₃) ;
- **Sortie** de l'étage : $V_{s2}$.

```text
              R3                C
  Vs1 ──/\/\──┬──────┬────────┤├────────┬──→ − ALI2 ── Vs2
              │      │                   │
              └──────┴───────────────────┘   (C entre sortie et −)
  masse ───────────────────────────────→ + ALI2
```

### Q30
#### Solution
ALI idéal : $V_- = V_+ = 0$ (masse virtuelle) et aucun courant ne rentre dans l'ALI. Loi des nœuds au nœud − :

$$\frac{V_{s1}}{R_3} + C\,\frac{d(0 - V_{s2})}{dt} = 0$$

$$\boxed{\frac{dV_{s2}}{dt} = -\frac{V_{s1}}{R_3\,C}}$$

L'étage est un **intégrateur inverseur** : $V_{s2}(t) = -\dfrac{1}{R_3 C}\displaystyle\int V_{s1}(t)\,dt$.

### Q31
#### Solution
$V_{s1} = \pm V_{sat}$ est un créneau symétrique (rapport cyclique 50 %) ; $V_{s2}$ est le triangle de sortie, de seuils de basculement $\pm V_{sat} R_1/R_2$.

**Amplitude crête à crête de 2 V (−1 V à +1 V)** : il faut $V_{sat}\,R_1/R_2 = 1$ V :

$$\boxed{\frac{R_1}{R_2} = \frac{1}{V_{sat}} = \frac{1}{15}}$$

**Fréquence 10 kHz** : pendant une demi-période $T/2 = 50\ \mu$s, la pente de la rampe vaut $V_{sat}/(R_3 C)$ et le triangle varie de 2 V :

$$\frac{V_{sat}}{R_3 C}\times\frac{T}{2} = 2\ \mathrm{V}$$

$$\boxed{R_3\,C = \frac{V_{sat}}{4\,f_{déc}} = \frac{15}{4\times 10^{4}} = 3{,}75\times10^{-4}\ \mathrm{s}}$$

### Q32
#### Solution
Les cinq connexions d'un ALI sont : les deux **entrées** (− et +), la **sortie**, et les deux **bornes d'alimentation** ($V_{CC+}$ et $V_{CC-}$). Les deux connexions non représentées sur le schéma sont donc les **alimentations de l'ALI**, ici $+V_{sat} = +15$ V et $-V_{sat} = -15$ V.

## Bilan

- **Partie I (thermique)** : thermochimie (loi de Hess, énergie par mole de CO₂ : CH₄ 802, GPL 672, SP98 634 kJ/mol) ; cycle de Beau de Rochas (loi de Laplace, $P_C \approx 28{,}7$ bar, $T_C \approx 783$ K, $P_D \approx 115$ bar, $W_{BC} \approx 177$ J, $Q_{CD} \approx 747$ J, rendement ≈ 56 % < 89 % de Carnot) ; puissance 3 × 419 J × 47,9 Hz ≈ 82 ch ; consommation à 130 km/h ≈ 5,8 L/100 km et ≈ 129 g CO₂/km ; écoulement turbulent (Re ≈ 6 500), pompe ≈ 8,3 W.
- **Partie II (caténaire)** : ondes sur un câble tendu, célérité $c = \sqrt{T/\mu}$ ; condition de captage $v < c$ d'où $T_{min} = \mu v^2 \approx 2{,}6\times10^4$ N à 500 km/h ; en canicule la dilatation du cuivre diminue T donc c, d'où la réduction de vitesse.
- **Partie III (pile H₂ et électronique)** : pile H₂/O₂ ($E = 1{,}23$ V, 122 éléments en série, $D_{H_2} = I/2F \approx 2{,}1\times10^{-3}$ mol/s, réservoir ≈ 195 L à 350 bar pour 6 h à 30 kW) ; vaporeformage endothermique (v = 4, T↑ et excès d'eau favorables, P↑ défavorable, Ni = catalyseur sans effet sur K°) ; onduleur MLI ($K = 1/E$) ; générateur triangulaire : comparateur à hystérésis (seuils $\pm V_{sat} R_1/R_2$) + intégrateur ($\dot V_{s2} = -V_{s1}/R_3 C$), contraintes $R_1/R_2 = 1/15$ et $R_3 C = 3{,}75\times10^{-4}$ s.
- **Limites** : figures 1 à 8 non OCRisées → schémas décrits en texte (méthode et réponse déductibles du texte) ; figure 5 lue approximativement ; incohérences mineures du tableau 1 du sujet (voir la revue).

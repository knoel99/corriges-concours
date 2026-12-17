# CCINP PSI — Physique-chimie 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1255144ec8a950f19db7a0226af67e9a846b8903#diff-f55411d149a808884a881cabf6dae3800ff612fd73f5e3ec42aa89285e6c911f) |

## Présentation du sujet

Épreuve spécifique filière PSI de Physique-chimie du concours CCINP, session 2018 (PSIPC03, mercredi 2 mai, 8 h – 12 h, calculatrices autorisées). Le sujet, intitulé « Motorisation et ressource énergétique », comporte **trois parties indépendantes** et **32 questions** (poids approximatifs : 45 %, 10 %, 45 %) :

- **Partie I — Véhicule automobile thermique** (Q1–Q15) : thermochimie des combustions (méthane, GPL, essence SP98), étude du cycle idéalisé de Beau de Rochas du moteur PSA EB2 (diagramme de Watt, travail, chaleur, rendement, puissance, consommation à 130 km/h), puis écoulement du carburant dans les durites (nombre de Reynolds, puissance de la pompe) ;
- **Partie II — Traction ferroviaire** (Q16–Q17) : ondes mécaniques sur la caténaire, condition de captage du courant (célérité des ondes contre vitesse du train), effet d'une forte chaleur ;
- **Partie III — Véhicule électrique et pile à hydrogène** (Q18–Q32) : pile H₂/O₂ (schéma, demi-équations, nombre d'éléments en série, débit de H₂, dimensionnement du réservoir sous 350 bars), vaporeformage du méthane (variance, déplacements d'équilibre, rôle du catalyseur), puis électronique de l'alimentation d'une phase de machine synchrone : onduleur à MLI (Q24–Q26) et générateur de tension triangulaire à ALI (comparateur à hystérésis et intégrateur, Q27–Q32).

**Schémas** : les tracés demandés (Q6, Q18, Q25, Q27–Q29) sont décrits en texte. La figure 5 (log K° en fonction de T) est lue approximativement.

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

$$\mathrm{C_8H_{18}(l) + \frac{25}{2}\,O_2(g) \longrightarrow 8\,CO_2(g) + 9\,H_2O(g)}$$

### Q2
#### Solution
Loi de Hess à 298 K ($\Delta_f H^\circ(\mathrm{O_2}) = 0$, état standard de référence de l'oxygène) :

$$\Delta_r H_1^\circ = \Delta_f H^\circ(\mathrm{CO_2}) + 2\Delta_f H^\circ(\mathrm{H_2O(g)}) - \Delta_f H^\circ(\mathrm{CH_4})$$

$$\boxed{\Delta_r H_1^\circ = -393{,}5 + 2\times(-241{,}8) - (-74{,}8) = -802{,}3\ \mathrm{kJ\cdot mol^{-1}}}$$

Le signe est **négatif** : la combustion du méthane est **exothermique** (elle libère de la chaleur).

### Q3
#### Solution
Énergie libérée par mole de CO₂ formée = $|\Delta_r H^\circ|$ divisé par le nombre de moles de CO₂ produites.

Méthane : 1 mol de CO₂ par mole de CH₄ :

$$\boxed{\frac{802{,}3}{1} = 802{,}3\ \mathrm{kJ\ par\ mole\ de\ CO_2}}$$

GPL : une mole de GPL = 0,5 mol de propane + 0,5 mol de butane, donc $\nu_{\mathrm{CO_2}} = 0{,}5\times 3 + 0{,}5\times 4 = 3{,}5$ :

$$\boxed{\frac{2\,351}{3{,}5} \approx 672\ \mathrm{kJ\ par\ mole\ de\ CO_2}}$$

Essence SP98 : 8 mol de CO₂ par mole d'octane :

$$\boxed{\frac{5\,068}{8} \approx 634\ \mathrm{kJ\ par\ mole\ de\ CO_2}}$$

$$
\begin{array}{lc}
\text{Combustible} & \text{Énergie par mole de }\mathrm{CO_2}\\
\hline
\text{GNV }(\mathrm{CH_4}) & \approx 802\ \mathrm{kJ}\\
\text{GPL} & \approx 672\ \mathrm{kJ}\\
\text{SP98} & \approx 634\ \mathrm{kJ}
\end{array}
$$

### Q4
#### Solution
**Oui, si le GPL remplace l'essence à rendement moteur égal.** Pour une même énergie utile, la diminution relative des émissions de CO₂ vaut alors $1-633{,}5/671{,}7\simeq 5{,}7\,\%$. Le bonus peut donc limiter les rejets de CO₂. Le GNV serait encore plus favorable (≈ 802 kJ/mol de CO₂).

**Étude thermodynamique du moteur PSA EB2**

### Q5
#### Solution
La légende du document p. 11 intervertit les indices. On suit la Q5 et les données p. 12, avec $V_1$ au point mort haut et $V_2$ au point mort bas.

La cylindrée est le volume balayé par l'ensemble des 3 cylindres lors d'un cycle : $3(V_2 - V_1) = 1\,199\ \mathrm{cm^3}$, donc $V_2 - V_1 \approx 399{,}7\ \mathrm{cm^3}$. Avec le rapport volumétrique $\delta = V_2/V_1 = 11$ :

$$V_1 = \frac{399{,}7}{10} \approx 40\ \mathrm{cm^3}$$

$$\boxed{V_1 \approx 40\ \mathrm{cm^3}\ (\mathrm{PMH}), \qquad V_2 = 11\,V_1 \approx 440\ \mathrm{cm^3}\ (\mathrm{PMB})}$$

(cohérent avec le tableau 1 : A à 40 cm³, B à 440 cm³).

### Q6
#### Solution
Diagramme de Watt (P en ordonnée, V d'un cylindre en abscisse), cycle parcouru A → B → C → D → E → B → A :

```text
P (bar)
  ^
  |   D (103 bar)
  |   |\
  |   | \
  |   |  \            DE : détente adiabatique réversible
  |   |   '.
  |   C     '-.
  |    \       '-._
  |     \          '--.._
  |      '.              '--..__ E (4 bar)
  |        '-._                  |   EB : refroidissement isochore
  |            '----------..____ |
  |   A__________________________B (1 bar)
  +---+--------------------------+----> V (cm³)
     40                        440

  AB puis BA : même segment horizontal P = 1 bar (admission, puis échappement en sens inverse)
  BC : compression adiabatique réversible, de B vers C (P V^γ = cste)
  CD : segment vertical V = 40 cm³, de C (28,7 bar) vers D (103 bar)
  DE : détente adiabatique réversible, de D vers E (P V^γ = cste)
  EB : segment vertical V = 440 cm³, de E (4 bar) vers B (1 bar)
  Cycle moteur B → C → D → E → B parcouru dans le sens horaire
```

Cycle réel (moins de 50 mots) : dans le cycle réel, la combustion n'est pas instantanée à volume constant (elle s'étale sur le début de la détente), les transformations sont irréversibles (frottements, pertes thermiques aux parois), et les soupapes s'ouvrent avec avance : le diagramme réel est arrondi, d'aire inférieure.

### Q7
#### Solution
BC est une adiabatique réversible : loi de Laplace $P V^\gamma = \mathrm{cste}$ et loi des gaz parfaits.

$$P_C = P_B\left(\frac{V_B}{V_C}\right)^\gamma = 1\times 11^{1{,}4}\ \mathrm{bar}$$

$$\boxed{P_C \approx 28{,}7\ \mathrm{bar}}$$

$$T_C = T_B\left(\frac{V_B}{V_C}\right)^{\gamma-1} = 300\times 11^{0{,}4}\ \mathrm{K}$$

$$\boxed{T_C \approx 783\ \mathrm{K}}$$

CD est isochore, à quantité de gaz constante : l'équation d'état donne $P/T = \mathrm{cste}$, avec $T_D = 2\,820$ K donné :

$$P_D = P_C\,\frac{T_D}{T_C} = P_B\,\delta\,\frac{T_D}{T_B}$$

$$\boxed{P_D = 103{,}4\ \mathrm{bar} \approx 103\ \mathrm{bar}}$$

Remarque : la loi de Laplace sur DE, à partir de $P_E = 4$ bar, donnerait $4\times 11^{1{,}4} \approx 115$ bar. Les valeurs du tableau 1 au point E ne sont pas exactement sur l'adiabatique $\gamma = 1{,}4$ issue de D. On retient 103 bar, seule valeur compatible avec l'équation d'état en D et avec $T_D$, qui sert dans toute la suite.

### Q8
#### Solution
BC adiabatique réversible : $Q = 0$, donc $W_{BC} = \Delta U$, ou directement :

$$W_{BC} = \frac{P_C V_C - P_B V_B}{\gamma - 1}$$

$$W_{BC} = \frac{(28{,}7\times10^5)(40\times10^{-6}) - (10^5)(440\times10^{-6})}{0{,}4}\ \mathrm{J}$$

$$\boxed{W_{BC} \approx +177\ \mathrm{J}}$$

(travail **reçu** par le gaz, positif en compression).

### Q9
#### Solution
CD est isochore : $W = 0$ et $Q_{CD} = \Delta U = n C_{vm}(T_D - T_C)$. La quantité de gaz est celle enfermée en B (soupapes fermées) :

$$n = \frac{P_B V_B}{R T_B} \approx 1{,}764\times10^{-2}\ \mathrm{mol}$$

$$C_{vm} = \frac{R}{\gamma - 1} \approx 20{,}79\ \mathrm{J\cdot mol^{-1}\cdot K^{-1}}$$

$$Q_{CD} = n\,C_{vm}\,(T_D - T_C)$$

$$\boxed{Q_{CD} \approx 1{,}764\times10^{-2}\times 20{,}79\times(2\,820 - 783) \approx +747\ \mathrm{J}}$$

(transfert thermique **reçu** par le gaz lors de l'explosion).

### Q10
#### Solution
Sur le cycle, $\Delta U = 0$ donc le travail reçu vaut $W_{net} = -(Q_{CD} + Q_{EB})$ (les travaux des isobares AB et BA se compensent, les isochores CD et EB ont un travail nul). Avec $Q_{EB} = -328$ J (chaleur cédée) :

$$W_{net} = -(747 - 328) = -419\ \mathrm{J}$$

Le gaz fournit 419 J par cycle et par cylindre. Seule $Q_{CD}$ est une chaleur reçue :

$$\boxed{R_{dt} = \frac{|W_{net}|}{Q_{CD}} = \frac{419}{747} \approx 0{,}56}$$

(56 % ; on vérifie $W_{net} = W_{BC} + W_{DE} = 177 - 596 = -419$ J).

### Q11
#### Solution
Cycle de Carnot : cycle ditherme réversible, formé de deux isothermes (à $T_{ch}$ et $T_{fr}$) et de deux adiabatiques réversibles. Sur un cycle, le gaz reçoit $Q_{ch} > 0$ de la source chaude, $Q_{fr} < 0$ de la source froide et le travail $W < 0$.

Premier principe sur le cycle ($\Delta U = 0$) :

$$W + Q_{ch} + Q_{fr} = 0$$

Second principe sur le cycle ($\Delta S = 0$, sans entropie créée puisque le cycle est réversible) :

$$\frac{Q_{ch}}{T_{ch}} + \frac{Q_{fr}}{T_{fr}} = 0$$

Le rendement est le rapport $-W/Q_{ch} = 1 + Q_{fr}/Q_{ch}$, d'où :

$$\boxed{R_{Carnot} = 1 - \frac{T_{fr}}{T_{ch}} = 1 - \frac{300}{2\,820} \approx 0{,}89}$$

**Conclusion** : $R_{dt} \approx 0{,}56 < R_{Carnot} \approx 0{,}89$. Le cycle de Beau de Rochas est inférieur au cycle de Carnot entre les mêmes températures extrêmes, ce qui est conforme au second principe (théorème de Carnot : rendement maximal entre deux sources données). Avec ces deux sources, les échanges sur les isochores CD et EB se font avec une différence de température et créent de l'entropie.

### Q12
#### Solution
Un cycle thermodynamique correspond à deux tours de vilebrequin : à 5 750 tr/min, la fréquence des cycles est $5\,750/(2\times 60) \approx 47{,}9$ Hz. Avec 3 cylindres et 419 J fournis par cycle et par cylindre :

$$P = 3\times|W_{net}|\times\frac{N}{120} = 3\times 419\times\frac{5\,750}{120}\ \mathrm{W}$$

$$\boxed{P \approx 6{,}02\times10^{4}\ \mathrm{W} = 60{,}2\ \mathrm{kW} \approx 82\ \mathrm{ch}}$$

**Oui**, le cycle est compatible avec la puissance maximale annoncée de 82 ch à 5 750 tr/min.

### Q13
#### Solution
On assimile la chaleur reçue par cycle et par cylindre à toute l'énergie de combustion de $n_{oct}$ moles d'octane, estimée à partir de l'enthalpie standard fournie. On utilise $Q_{CD}\simeq 747\ \mathrm{J}$ et $|\Delta_r H_3^\circ| = 5{,}068\times10^6\ \mathrm{J\cdot mol^{-1}}$ :

$$n_{oct} = \frac{747}{5{,}068\times10^6} \approx 1{,}474\times10^{-4}\ \mathrm{mol}$$

Masse ($M = 114\ \mathrm{g\cdot mol^{-1}}$) puis volume ($\rho = 720\ \mathrm{kg\cdot m^{-3}} = 0{,}720\ \mathrm{g\cdot cm^{-3}}$) :

$$V_{oct} = \frac{n_{oct}\,M}{\rho} = \frac{1{,}474\times10^{-4}\times 114}{0{,}720} \approx 2{,}33\times10^{-2}\ \mathrm{cm^3}$$

À 3 600 tr/min, chaque cylindre effectue 30 cycles par seconde ; débit volumique des 3 cylindres :

$$Q_v = 3\times 30\times 2{,}33\times10^{-2} \approx 2{,}10\ \mathrm{cm^3/s} = 7{,}56\ \mathrm{L/h}$$

À 130 km/h :

$$\boxed{\text{consommation} = \frac{7{,}56\times 100}{130} \approx 5{,}8\ \mathrm{L/100\,km}}$$

Chaque mole d'octane produit huit moles de CO₂. Par cycle et par cylindre, la masse rejetée vaut $8\,n_{oct}M_{\mathrm{CO_2}}\approx 5{,}19\times10^{-2}\ \mathrm{g}$. Pour 90 cycles par seconde au total, le débit massique vaut $4{,}67\ \mathrm{g/s}$. La vitesse de 130 km/h correspond à 36,1 m/s.

$$\boxed{\text{rejet de CO}_2 = \frac{4{,}67}{36{,}1}\times 1000 \approx 129\ \mathrm{g/km}}$$

**Commentaire.** L'estimation de 5,8 L/100 km est proche des 5,7 L/100 km de l'essai. Les deux résultats dépassent les valeurs mixtes du constructeur (4,3 L/100 km et 99 g/km). Les conditions diffèrent. Le calcul conserve à 3 600 tr/min la même énergie par cycle qu'à pleine puissance à 5 750 tr/min, alors que la charge du moteur varie en usage mixte.

**Approvisionnement en carburant**

### Q14
#### Solution
Vitesse débitante dans une durite de diamètre $d = 6$ mm, de section $S = \pi d^2/4 = 2{,}83\times10^{-5}\ \mathrm{m^2}$, pour $Q_v = 100\ \mathrm{L/h} = 2{,}78\times10^{-5}\ \mathrm{m^3/s}$ :

$$u = \frac{Q_v}{S} = \frac{2{,}78\times10^{-5}}{2{,}83\times10^{-5}} \approx 0{,}98\ \mathrm{m/s}$$

Nombre de Reynolds ($\rho = 720\ \mathrm{kg\cdot m^{-3}}$, $\eta = 0{,}65\times10^{-3}\ \mathrm{Pa\cdot s}$) :

$$\boxed{Re = \frac{\rho\, u\, d}{\eta} = \frac{720\times 0{,}98\times 6\times10^{-3}}{0{,}65\times10^{-3}} \approx 6{,}5\times10^{3}}$$

À $Re \approx 6\,500$, on dépasse la zone de transition usuelle en conduite (environ 2 300 à 4 000). L'écoulement est **turbulent**. Le profil moyen est aplati, **approximativement uniforme** au cœur de la durite. La vitesse décroît rapidement près de la paroi et s'y annule par adhérence. Le profil parabolique correspond au régime laminaire établi.

### Q15
#### Solution
Modèle : la pompe fait circuler en boucle le débit $Q_v$ (le surplus non injecté retourne au réservoir à $P_{atm}$) en élevant sa pression de $P_{atm}$ à $P_{atm} + \Delta P$. La puissance hydraulique (utile) fournie au fluide est :

$$\boxed{P_{pompe} \simeq Q_v\,\Delta P = \frac{100\times10^{-3}}{3600}\times 3\times10^{5} \approx 8{,}3\ \mathrm{W}}$$

On applique le bilan d'énergie mécanique entre la surface libre du réservoir (pression atmosphérique, vitesse négligeable) et la sortie de la pompe. On suppose l'écoulement permanent et incompressible et on néglige les pertes de charge à l'aspiration.

$$\mathcal{P}_{\mathrm{hyd}}=Q_v\left(\Delta P+\frac{\rho u^2}{2}+\rho g\,\Delta z\right)$$

Avec la vitesse de Q14, le terme cinétique vaut environ $350\ \mathrm{Pa}$. Pour un dénivelé de l'ordre du mètre, le terme de pesanteur est de l'ordre de $7\times10^3\ \mathrm{Pa}$. Les deux sont petits devant $\Delta P=3\times10^5\ \mathrm{Pa}$.

La puissance hydraulique utile de 8,3 W donne une borne inférieure de la puissance électrique absorbée, le rendement de la pompe étant inférieur à 1.

## Partie II — Traction ferroviaire

### Q16
#### Solution
Le pantographe crée des $\underline{\text{ondes transversales}}$ sur la caténaire. Si le train atteint leur $\underline{\text{célérité}}$, les perturbations s'accumulent au niveau de l'archet et peuvent provoquer une $\underline{\text{rupture de contact}}$.

Pour un câble de tension $T$ et de masse linéique $\mu$, la célérité vaut $c=\sqrt{T/\mu}$. La condition $v<c$ impose donc $T>\mu v^2$.

Application numérique : $\mu = \rho_{Cu}\,S = 9\,000\times 150\times10^{-6} = 1{,}35\ \mathrm{kg/m}$ et $v = 500/3{,}6 = 138{,}9\ \mathrm{m/s}$ :

$$T_{min} = \mu\, v^2 = 1{,}35\times 138{,}9^{2}$$

$$\boxed{T_{min} \approx 2{,}6\times10^{4}\ \mathrm{N}}$$

### Q17
#### Solution
Sans compensation, la $\underline{\text{dilatation}}$ du cuivre réduit la $\underline{\text{tension}}$ du câble. La $\underline{\text{célérité}}$ des ondes diminue, obligeant le train à ralentir pour maintenir le contact.

## Partie III — Véhicule électrique et pile à hydrogène

**Conception d'une pile à hydrogène au laboratoire**

### Q18
#### Solution
Schéma (d'après l'écriture conventionnelle Pt / H₂(g) / H⁺(aq) // O₂(g) / H₂O / Pt) :

```text
                    e⁻ ─────→
          ┌────────[récepteur]──────────┐
          │                             │
     ┌────┴─────┐                  ┌────┴─────┐
     │ Pt  (−)  │    pont salin    │ Pt  (+)  │
 H₂ →│  anode   │───── H⁺  ───────→│ cathode  │← O₂
     │  H⁺(aq)  │←──── SO₄²⁻ ──────│ H⁺, H₂O  │
     └──────────┘                  └──────────┘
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
En négligeant les chutes de tension (anodique, cathodique, ohmique), la tension d'une pile élémentaire est sa f.é.m., donnée par la formule de Nernst appliquée au bilan $\mathrm{2\,H_2 + O_2 \to 2\,H_2O}$ (4 électrons échangés, les ions $\mathrm{H^+}$ se simplifient). La température de fonctionnement vaut $343\ \mathrm{K}$ (70 °C). On suppose les potentiels standard inchangés à cette température, comme à 348 K dans les données.

Les protons sont supposés de même activité des deux côtés et l'eau liquide d'activité unité. Avec $P_{\mathrm{H_2}}=P^\circ=1\ \mathrm{bar}$ et $P_{\mathrm{O_2}}=0{,}20\ \mathrm{bar}$ (air à 1 bar, 20 % de dioxygène), on obtient

$$E_{pile} = E^\circ(\mathrm{O_2/H_2O}) - E^\circ(\mathrm{H^+/H_2}) + \frac{RT}{4F}\ln\frac{P_{\mathrm{O_2}}}{P^\circ}$$

$$E_{pile} = 1{,}23 + \frac{8{,}314\times 343}{4\times 96\,485}\ln(0{,}20) \approx 1{,}2181\ \mathrm{V}$$

Les tensions s'ajoutent en série. Le rapport $150/1{,}2181\simeq 123{,}14$ correspond à environ 123 éléments. Avec 123 éléments, on obtient 149,83 V. Pour atteindre **au moins** 150 V, on arrondit à l'entier supérieur.

$$\boxed{N_{\min}=\left\lceil\frac{150\ \mathrm{V}}{E_{pile}}\right\rceil=124}$$

À la tension nominale de 150 V, le courant maximal serait de 400 A. Avec 124 éléments idéaux, $U=N E_{pile}\simeq151{,}05\ \mathrm{V}$, donc $I_{\max}=P_{\max}/U\simeq397\ \mathrm{A}$.

Le même courant traverse chaque élément. Comme une molécule de dihydrogène libère deux électrons, **chaque élément** consomme $I_{\max}/(2F)\simeq 2{,}06\times10^{-3}\ \mathrm{mol/s}$. Il faut additionner les débits des $N$ éléments.

$$D_{\mathrm{H_2},\max}=N\,\frac{I_{\max}}{2F}=\frac{P_{\max}}{2F E_{pile}}$$

$$\boxed{D_{\mathrm{H_2},\max}\approx 0{,}255\ \mathrm{mol/s}}$$

Cela représente environ 0,51 g de dihydrogène par seconde.

### Q21
#### Solution
La Q20 donne une énergie électrique $2F E_{pile}$ par mole de dihydrogène consommée. Pour une puissance moyenne de 30 kW pendant 6 h, il faut fournir

$$E=180\ \mathrm{kWh}=6{,}48\times10^8\ \mathrm{J}$$

$$n_{\mathrm{H_2}}=\frac{E}{2F E_{pile}}\approx 2{,}757\times10^3\ \mathrm{mol}$$

À 300 K, le modèle du gaz parfait donne un volume d'environ 196 L à 350 bar si l'on néglige le gaz résiduel. Pour que le détendeur puisse encore délivrer 1 bar, il faut laisser dans le réservoir le gaz correspondant à cette pression. À température constante, la quantité utilisable vaut $(P_i-P_f)V/(RT)$.

$$\boxed{V=\frac{n_{\mathrm{H_2}}RT}{(350-1)\times10^5\ \mathrm{Pa}}\approx 0{,}197\ \mathrm{m^3}\approx 197\ \mathrm{L}}$$

**Commentaire** : il faut stocker environ 5,5 kg de H₂ dans un réservoir d'environ 200 L à 350 bars (détendu à 1 bar en entrée de pile) — soit environ cinq fois le volume du réservoir d'essence (40 L), pour une masse de carburant bien moindre : le stockage volumique de l'hydrogène reste pénalisant. À 350 bars, le modèle du gaz parfait n'est qu'approché. Les données ne permettent pas de chiffrer l'écart au volume réel.

**Production industrielle du dihydrogène**

### Q22
#### Solution
L'état du mélange gazeux est décrit par six variables intensives, $T$, $P$ et les quatre fractions molaires. Sans contrainte sur l'alimentation, deux relations les lient, la normalisation $\sum_i x_i=1$ et la condition d'équilibre $Q_r=K^\circ(T)$. Il resterait donc quatre degrés de liberté.

Or seuls le méthane et l'eau entrent dans le réacteur. Pour un avancement $\xi$, on forme $\xi$ mole de CO et $3\xi$ moles de dihydrogène. Cela impose une troisième relation indépendante.

$$x_{\mathrm{H_2}}=3x_{\mathrm{CO}}$$

$$\boxed{v=6-3=3}$$

(Si de plus le mélange initial est stœchiométrique, $n_{CH_4}^0 = n_{H_2O}^0$, alors $x_{\mathrm{CH_4}} = x_{\mathrm{H_2O}}$ et la variance tombe à 2.)

On peut régler **la température, la pression et le rapport initial vapeur d'eau/méthane**. Un excès de vapeur favorise la conversion du méthane, réactif coûteux. En effet, pour des gaz parfaits,

$$Q_r=\frac{x_{\mathrm{CO}}\,x_{\mathrm{H_2}}^3}{x_{\mathrm{CH_4}}\,x_{\mathrm{H_2O}}}\left(\frac{P}{P^\circ}\right)^2.$$

À température et pression fixées, l'ajout de vapeur augmente sa fraction molaire et dilue les autres gaz. Le numérateur décroît plus vite que le facteur $x_{\mathrm{CH_4}}$ du dénominateur. Le quotient devient inférieur à $K^\circ$ et la réaction avance.

### Q23
#### Solution
La figure 5 montre $\log K^\circ(a)$ croissant avec T : par van 't Hoff, $\frac{d\ln K^\circ}{dT} = \frac{\Delta_r H^\circ}{RT^2} > 0$, la réaction (a) est **endothermique**.

- **Augmentation de la température à pression constante.** La constante $K^\circ$ augmente. À composition inchangée, $Q_r$ reste constant et devient inférieur à $K^\circ$. La formation de CO et de H₂ est favorisée. À 1 000 °C (1 273 K), la figure 5 donne $\log_{10} K^\circ \approx 4{,}4$, soit $K^\circ$ de l'ordre de $2{,}5\times 10^4$.
- **Compression isotherme.** La variation du nombre de moles gazeuses vaut $\Delta\nu_{\mathrm{gaz}}=4-2=+2$. D'après la Q22, à composition inchangée, $Q_r$ augmente comme $P^2$. Il dépasse alors $K^\circ$ et l'équilibre se déplace vers les réactifs.
- **Choix de 1 000 °C et 25 bar.** La température élevée favorise la conversion et accélère la réaction. La pression choisie est un compromis. Elle pénalise la conversion à l'équilibre, mais permet de traiter un débit molaire plus élevé pour un même débit volumique et une même température, puisque $\dot n=P Q_v/(RT)$.
- **Le nickel** est un catalyseur : il abaisse l'énergie d'activation et accélère la réaction, mais ne modifie pas $K^\circ$. **Il n'améliore donc pas le rendement thermodynamique**, seulement la vitesse d'atteinte de l'équilibre.

**Conversion de puissance et alimentation d'un véhicule électrique**

### Q24
#### Solution
La fréquence de découpage $f_{\text{déc}}=10\ \mathrm{kHz}$ est très supérieure à la fréquence de variation de $v_{cons}(t)$. Sur les quelques périodes de découpage de la figure 7, $v_{\text{réd}}(t)=K\,v_{cons}(t)$ est donc **quasi constante**. C'est la droite horizontale qui coupe la porteuse triangulaire $\Delta(t)$.

### Q25
#### Solution
La flèche de la figure 6 donne la tension de la borne gauche de la phase par rapport à la borne droite. Quand $T_1$ et $T_4$ sont fermés, $v_{\text{déc}}=+E$. Avec $T_2$ et $T_3$ fermés, $v_{\text{déc}}=-E$.

Pour $v_{\text{réd}}\simeq 0{,}5\ \mathrm{V}$, le triangle est sous la consigne réduite pendant la fraction $\alpha=(1+0{,}5)/2=0{,}75$ de chaque période. Comme sur la figure 7, on prend l'origine au minimum du triangle. La période vaut $T=T_{\text{déc}}=100\ \mu\mathrm{s}$. Sur la première période, le niveau bas s'étend de $3T/8$ à $5T/8$.

```text
vdéc(t)
 +E   ──────┐   ┌───────────┐   ┌───────────┐   ┌──────
            │   │           │   │           │   │
 −E         └───┘           └───┘           └───┘
      ┬───────────────┬───────────────┬───────────────┬──→ t
      0               T               2T              3T
```

Sur chaque période, la tension vaut $+E$ pendant 75 µs et $-E$ pendant 25 µs. Sa moyenne vaut $0{,}5\,E$.

### Q26
#### Solution
On note $A=1\ \mathrm{V}$ l'amplitude de la porteuse. Sur une période de découpage à partir de $t_0$, on assimile $v_{\text{réd}}$ à sa valeur en $t_0$. Tant que $|v_{\text{réd}}|\leq A$, la fraction du temps pendant laquelle $\Delta(t)<v_{\text{réd}}$ est, par linéarité des rampes,

$$\alpha=\frac{A+v_{\text{réd}}}{2A}.$$

La tension vaut $+E$ pendant cette fraction de période et $-E$ le reste du temps. Sa valeur moyenne s'écrit

$$\begin{aligned}
\langle v_{\text{déc}}\rangle &= E\alpha-E(1-\alpha)\\
&= E\,\frac{v_{\text{réd}}}{A}\\
&= \frac{EK}{A}\,v_{cons}(t_0).
\end{aligned}$$

Pour reproduire la consigne sur toute la plage de modulation, on impose $EK/A=1$.

$$\boxed{K = \frac{A}{E} = \frac{1\ \mathrm{V}}{E}}$$

Ce coefficient est sans dimension et appartient à $]0,1[$ si $E>A$. Le domaine de validité est $|v_{cons}(t_0)|\leq E$. Au-delà, la sortie reste bloquée à l'un des deux niveaux.

**Génération du signal $\Delta(t)$**

### Q27
#### Solution
L'étage comparateur à hystérésis est constitué de **ALI 1, de R₁ et de R₂** : la sortie $V_{s1}$ est rebouclée par R₂ sur la borne **non inverseuse (+)**, l'entrée (venue de $V_{s2}$) arrive par R₁ sur cette même borne **+** ; la borne **inverseuse (−)** est à la masse.

- **Entrée** de l'étage : la tension $V_{s2}$, appliquée à l'extrémité libre de R₁ ; elle fixe, avec $V_{s1}$, le potentiel $V_+$ (jonction R₁–R₂) ;
- **Sortie** de l'étage : $V_{s1} = \pm V_{sat}$.

```text
             ┌──────────[ R2 ]─────────┐
             │        ┌─────────┐      │
Vs2 ──[ R1 ]─●────────┤ +       │      │
                      │  ALI 1  ├──────●── Vs1
0 V ──────────────────┤ −       │
                      └─────────┘
```

### Q28
#### Solution
La rétroaction positive entraîne un fonctionnement en saturation. On note $V_{sat}=15\ \mathrm{V}$ la valeur positive de la tension de saturation. La sortie vaut $+V_{sat}$ pour $V_+>V_-$ et $-V_{sat}$ pour $V_+<V_-$. La borne inverseuse est à la masse.

Aucun courant n'entre dans l'ALI. La loi des nœuds donne

$$V_+ = \frac{V_{s2}/R_1 + V_{s1}/R_2}{1/R_1 + 1/R_2}$$

Lors du basculement, $V_+=V_-=0$, donc $V_{s2}=-V_{s1}R_1/R_2$. Les deux valeurs possibles de la sortie avant le saut donnent les seuils suivants.

$$\boxed{\begin{aligned}
V_H &= +V_{sat}\,\frac{R_1}{R_2}\\
V_B &= -V_{sat}\,\frac{R_1}{R_2}
\end{aligned}}$$

Cycle de $V_{s1}$ en fonction de $V_{s2}$ (hystérésis, parcouru dans le **sens trigonométrique**, c'est-à-dire anti-horaire) :

```text
                       ↑ Vs1
 +Vsat       ┌────←────┼────←────┬────────
             ↓         │         ↑
   0   ──────┼─────────┼─────────┼──────→ Vs2
             ↓         │         ↑
 −Vsat ──────┴────→────┼────→────┘
            V_B        0        V_H
```

- En partant de $V_{s1}=-V_{sat}$, l'entrée croissante doit franchir $V_H$ pour que $V_+$ devienne positif. La sortie bascule alors vers le haut.
- En partant de $V_{s1}=+V_{sat}$, l'entrée décroissante doit passer sous $V_B$ pour que $V_+$ devienne négatif. La sortie bascule alors vers le bas.

**Justification du sens de parcours** : la réaction positive par R₂ « mémorise » l'état de la sortie ; le basculement n'a lieu que lorsque l'entrée franchit le seuil imposé par l'état courant, la montée vers $+V_{sat}$ se fait à droite (en $V_H$, quand $V_{s2}$ croît) et le retour vers $-V_{sat}$ à gauche (en $V_B$, quand $V_{s2}$ décroît). Le cycle est donc parcouru dans le sens trigonométrique : c'est un comparateur à hystérésis non inverseur.

### Q29
#### Solution
L'étage intégrateur est constitué de **ALI 2, de R₃ et de C** : l'entrée (venue de $V_{s1}$) arrive par R₃ sur la borne **inverseuse (−)** ; le condensateur C est placé entre la sortie $V_{s2}$ et cette borne **−** (rétroaction) ; la borne **non inverseuse (+)** est à la masse.

- **Entrée** de l'étage : la tension $V_{s1}$, appliquée à l'extrémité libre de R₃, qui rejoint la borne − (via R₃) ;
- **Sortie** de l'étage : $V_{s2}$.

```text
                          C
             ┌───────────┤├────────────┐
             │        ┌─────────┐      │
Vs1 ──[ R3 ]─●────────┤ −       │      │
                      │  ALI 2  ├──────●── Vs2
0 V ──────────────────┤ +       │
                      └─────────┘
```

### Q30
#### Solution
L'ALI 2 fonctionne en régime linéaire grâce à la contre-réaction par le condensateur, tant que la sortie reste entre les tensions de saturation. On a alors $V_- = V_+ = 0$ (masse virtuelle). Aucun courant n'entre dans l'ALI. En orientant les deux courants vers le nœud inverseur, on obtient

$$\frac{V_{s1} - 0}{R_3} + C\,\frac{d(V_{s2} - 0)}{dt} = 0$$

$$\boxed{\frac{dV_{s2}}{dt} = -\frac{V_{s1}}{R_3\,C}}$$

L'étage est un **intégrateur inverseur**. En tenant compte de la tension initiale, on a

$$V_{s2}(t)=V_{s2}(t_0)-\frac{1}{R_3 C}\int_{t_0}^{t} V_{s1}(\tau)\,\mathrm{d}\tau$$

### Q31
#### Solution
$V_{s1} = \pm V_{sat}$ est un créneau symétrique (rapport cyclique 50 %) ; $V_{s2}$ est le triangle de sortie, de seuils de basculement $\pm V_{sat} R_1/R_2$.

**Amplitude crête à crête de 2 V (−1 V à +1 V)** : il faut $V_{sat}\,R_1/R_2 = 1$ V :

$$\boxed{\frac{R_1}{R_2} = \frac{1\ \mathrm{V}}{V_{sat}} = \frac{1}{15}}$$

**Fréquence 10 kHz** : pendant une demi-période $T/2 = 50\ \mu$s, la valeur absolue de la pente de la rampe vaut $V_{sat}/(R_3 C)$ et le triangle varie de 2 V :

$$\frac{V_{sat}}{R_3 C}\times\frac{T}{2} = 2\,V_{sat}\,\frac{R_1}{R_2}$$

$$\boxed{R_3 C = \frac{R_2}{4 R_1 f_{\text{déc}}} = 3{,}75\times10^{-4}\ \mathrm{s}}$$

### Q32
#### Solution
Les cinq connexions d'un ALI sont : les deux **entrées** (− et +), la **sortie**, et les deux **bornes d'alimentation** ($V_{CC+}$ et $V_{CC-}$). Les deux connexions restantes sont les **bornes d'alimentation** positive et négative de chaque ALI. La valeur de 15 V donnée par l'énoncé fixe la saturation de la sortie. Elle ne suffit pas à déterminer les tensions d'alimentation d'un ALI réel.

## Bilan

- **Partie I (thermique)** : thermochimie (loi de Hess, énergie par mole de CO₂ : CH₄ 802, GPL 672, SP98 634 kJ/mol) ; cycle de Beau de Rochas (loi de Laplace, $P_C \approx 28{,}7$ bar, $T_C \approx 783$ K, $P_D \approx 103$ bar, $W_{BC} \approx 177$ J, $Q_{CD} \approx 747$ J, rendement ≈ 56 % < 89 % de Carnot) ; puissance 3 × 419 J × 47,9 Hz ≈ 82 ch ; consommation à 130 km/h ≈ 5,8 L/100 km et ≈ 129 g CO₂/km ; écoulement turbulent (Re ≈ 6 500), pompe ≈ 8,3 W.
- **Partie II (caténaire)** : ondes sur un câble tendu, célérité $c = \sqrt{T/\mu}$ ; condition de captage $v < c$ d'où $T_{min} = \mu v^2 \approx 2{,}6\times10^4$ N à 500 km/h ; en canicule une dilatation non compensée du cuivre diminue T donc c, d'où la réduction de vitesse.
- **Partie III (pile H₂ et électronique)** : pile H₂/O₂ ($E_{pile}\approx 1{,}218\ \mathrm{V}$, 124 éléments pour atteindre 150 V, $D_{\mathrm{H_2}}=P/(2F E_{pile})\approx 0{,}255\ \mathrm{mol/s}$, réservoir ≈ 197 L à 350 bar pour 6 h à 30 kW). Vaporeformage endothermique (v = 3, T↑ et excès d'eau favorables, P↑ défavorable, Ni = catalyseur sans effet sur K°).
- **Onduleur MLI** ($K=1\ \mathrm{V}/E$) et générateur triangulaire combinant un comparateur à hystérésis (seuils $\pm V_{sat} R_1/R_2$) et un intégrateur ($\dot V_{s2} = -V_{s1}/(R_3 C)$). Le montage exige $R_1/R_2 = 1/15$ et $R_3 C = 3{,}75\times10^{-4}$ s.
- **Limites** : la lecture de la figure 5 est approximative. Le document p. 11 intervertit les volumes (Q5) et les données du tableau 1 sont incompatibles avec la détente adiabatique réversible DE (Q7).

# CCINP PSI — Physique-chimie 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1255144ec8a950f19db7a0226af67e9a846b8903#diff-b174ca22db759698a630174b33961f3b5a3f1c90702a91afe3e74764d95a2776) |

## Présentation du sujet

Épreuve spécifique filière PSI de Physique-chimie du concours CCINP, session 2018 (PSIPC03, mercredi 2 mai, 8 h – 12 h, calculatrices autorisées). Le sujet « Motorisation et ressource énergétique » comporte **trois parties indépendantes** et **32 questions**, de poids approximatifs 45 %, 10 %, 45 %.

**Découpage et notions mobilisées** :

- **Partie I — Véhicule automobile thermique (Q1–Q15, ≈ 45 %)** : thermochimie (loi de Hess, enthalpies standard de formation), thermodynamique des gaz parfaits (cycle de Beau de Rochas, adiabatiques réversibles de Laplace, premier principe, rendement, comparaison à Carnot), mécanique des fluides (nombre de Reynolds, puissance hydraulique) ;
- **Partie II — Traction ferroviaire (Q16–Q17, ≈ 10 %)** : ondes mécaniques transversales sur un câble tendu (célérité $c = \sqrt{T/\mu}$), dilatation thermique ;
- **Partie III — Véhicule électrique et pile à hydrogène (Q18–Q32, ≈ 45 %)** : électrochimie (pile à combustible H₂/O₂, potentiels standard, loi de Nernst, loi de Faraday, stockage gazeux), équilibre chimique (variance, van 't Hoff, Le Chatelier, catalyse), électronique (ALI idéal, comparateur à hystérésis, intégrateur, MLI).

**Difficulté et gestion du temps** : 4 h pour 32 questions, soit environ 7 minutes par question en moyenne. Les parties I et III sont les plus lourdes. Questions rapides à ne pas manquer : Q2–Q4 (calculs directs), Q7–Q8, Q10–Q12, Q14–Q15, Q16, Q20–Q21, Q26, Q30–Q32. Les questions de « schéma » (Q6, Q18, Q25, Q27–Q29) se préparent au brouillon en décrivant les éléments un par un.

Les schémas sont reproduits en blocs de texte. La lecture graphique de la figure 5 reste approximative.

## Partie I — Véhicule automobile thermique

Cette partie enchaîne une étude thermochimique des carburants (Q1–Q4) et une étude thermodynamique complète du cycle idéalisé du moteur EB2 (Q5–Q13), puis l'hydraulique de l'alimentation en carburant (Q14–Q15).

**Rappels de cours**

- Loi de Hess $\Delta_r H^\circ = \sum \nu_i \Delta_f H_i^\circ$.
- Loi de Laplace $PV^\gamma = \mathrm{cste}$ pour une adiabatique réversible d'un gaz parfait, avec $\gamma = C_{pm}/C_{vm}$ et $C_{pm} - C_{vm} = R$.
- Avec les échanges comptés positivement quand le gaz les reçoit, $\Delta U = W+Q$. Sur un cycle, $W=-Q$. Le rendement du moteur vaut $r=|W_{\mathrm{net}}|/Q_{\mathrm{ch}}$.
- Nombre de Reynolds $Re = \rho u d/\eta$ (laminaire si $Re \lesssim 2\,300$, profil parabolique ; turbulent au-delà de la zone de transition, profil aplati).

**Étude comparative des différents carburants**

### Q1
> [!INDICATION]
> Combustion complète : seuls produits autorisés, CO₂ et H₂O(g) ; équilibrer les atomes C, H puis O.

> [!INDICATION]
> Pour une mole de $\mathrm{C}_x\mathrm{H}_y$, compter les atomes d'oxygène dans $x$ moles de dioxyde de carbone et $y/2$ moles d'eau.

#### Solution
Méthane :

$$\mathrm{CH_4(g) + 2\,O_2(g) \longrightarrow CO_2(g) + 2\,H_2O(g)}$$

Propane :

$$\mathrm{C_3H_8(g) + 5\,O_2(g) \longrightarrow 3\,CO_2(g) + 4\,H_2O(g)}$$

Butane :

$$\mathrm{C_4H_{10}(g) + \frac{13}{2}\,O_2(g) \longrightarrow 4\,CO_2(g) + 5\,H_2O(g)}$$

Octane (SP98) :

$$\mathrm{C_8H_{18}(l) + \frac{25}{2}\,O_2(g) \longrightarrow 8\,CO_2(g) + 9\,H_2O(g)}$$

> [!METHODE]
> Équilibrer successivement le carbone, l'hydrogène puis l'oxygène. Pour conserver une mole d'hydrocarbure, garder au besoin une fraction devant le dioxygène.

### Q2
> [!INDICATION]
> Loi de Hess : enthalpie de réaction = somme des enthalpies standard de formation des produits moins celles des réactifs, pondérées par les coefficients stœchiométriques.

> [!INDICATION]
> Le dioxygène gazeux est l'état standard de référence de l'oxygène. Que vaut son enthalpie standard de formation ?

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

$$\boxed{\frac{802{,}3}{1} = 802{,}3\ \mathrm{kJ\ par\ mole\ de\ CO_2}}$$

GPL : $\nu_{CO_2} = 0{,}5\times 3 + 0{,}5\times 4 = 3{,}5$ :

$$\boxed{\frac{2\,351}{3{,}5} \approx 672\ \mathrm{kJ\ par\ mole\ de\ CO_2}}$$

Essence SP98 : $\nu_{CO_2} = 8$ :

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

> [!PIEGE]
> Ne pas confondre « énergie par mole de combustible » et « énergie par mole de CO₂ » : c'est la seconde qui décide des émissions de CO₂ à énergie libérée égale.

### Q4
> [!INDICATION]
> Un bonus écologique vise à favoriser le carburant qui, à énergie libérée égale, rejette le moins de CO₂ : comparer les trois valeurs de Q3.

#### Solution
**Oui, si le GPL remplace l'essence à rendement moteur égal.** Pour une même énergie utile, la diminution relative des émissions de CO₂ vaut alors $1-633{,}5/671{,}7\simeq 5{,}7\,\%$. Le bonus peut donc limiter les rejets de CO₂. Le GNV serait encore plus favorable (≈ 802 kJ/mol de CO₂).

#### Étude thermodynamique du moteur PSA EB2

### Q5
> [!INDICATION]
> La cylindrée (1 199 cm³) est le volume balayé par l'ensemble des 3 cylindres pendant un cycle : écrire $3(V_{PMB} - V_{PMH}) = 1\,199\ \mathrm{cm^3}$.

> [!INDICATION]
> Le rapport volumétrique $\delta = V_{PMB}/V_{PMH} = 11$ donne une seconde équation ; résoudre le système.

#### Solution
La légende du document p. 11 intervertit les indices. On suit la Q5 et les données p. 12, avec $V_1$ au point mort haut et $V_2$ au point mort bas.

$$V_2-V_1 = \frac{1\,199}{3}\ \mathrm{cm^3}\approx 399{,}7\ \mathrm{cm^3}$$

$$V_2 = 11\,V_1$$

$$V_1 = \frac{399{,}7}{10} \approx 40\ \mathrm{cm^3}$$

$$\boxed{V_1 \approx 40\ \mathrm{cm^3}\ (\mathrm{PMH}), \qquad V_2 \approx 440\ \mathrm{cm^3}\ (\mathrm{PMB})}$$

(cohérent avec le tableau 1 du sujet : A à 40 cm³, B à 440 cm³).

### Q6
> [!INDICATION]
> Placer les cinq points du tableau 1 dans le plan $(V,P)$. Quels points ont le même volume que A ? Que B ?

> [!INDICATION]
> Distinguer les isobares, les isochores et les adiabatiques réversibles à l'aide du document p. 11. Dans quel sens les parcourt-on ?

> [!INDICATION]
> Cycle réel : quelles causes d'irréversibilité existe-t-il dans un vrai moteur (combustion, frottements, échanges thermiques, soupapes) ?

#### Solution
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

Cycle parcouru A → B → C → D → E → B → A. Cycle réel (moins de 50 mots) : la combustion n'est pas instantanée à volume constant (elle s'étale sur le début de la détente), les transformations sont irréversibles (frottements, pertes thermiques aux parois), et les soupapes s'ouvrent avec avance : le diagramme réel est arrondi, d'aire inférieure.

> [!METHODE]
> Dans un diagramme de Watt, l'aire du cycle = travail net fourni par le fluide ; les segments verticaux (isochores) et horizontaux (isobares) encadrent les courbes de Laplace.

### Q7
> [!INDICATION]
> BC adiabatique réversible : loi de Laplace $P V^\gamma = \mathrm{cste}$ entre B et C ; pour la température, loi des gaz parfaits (ou $T V^{\gamma-1} = \mathrm{cste}$).

> [!INDICATION]
> Sur CD, quelle relation lie $P$ et $T$ à volume et quantité de matière constants ? Vérifier ensuite la compatibilité des données en E avec la loi de Laplace sur DE.

#### Solution
$$P_C = P_B\left(\frac{V_B}{V_C}\right)^\gamma = 1\times 11^{1{,}4}\ \mathrm{bar}$$

$$\boxed{P_C \approx 28{,}7\ \mathrm{bar}}$$

$$T_C = T_B\left(\frac{V_B}{V_C}\right)^{\gamma-1} = 300\times 11^{0{,}4}\ \mathrm{K}$$

$$\boxed{T_C \approx 783\ \mathrm{K}}$$

Sur l'isochore CD, le gaz parfait enfermé dans le cylindre vérifie $P/T=\mathrm{cste}$. On utilise les valeurs non arrondies de $P_C$ et $T_C$.

$$P_D = P_C\,\frac{T_D}{T_C} = P_B\,\delta\,\frac{T_D}{T_B}$$

$$\boxed{P_D = 103{,}4\ \mathrm{bar} \approx 103\ \mathrm{bar}}$$

En remontant DE depuis $P_E=4\ \mathrm{bar}$, la loi de Laplace donnerait $P_D=4\times 11^{1{,}4}\ \mathrm{bar}\approx 115\ \mathrm{bar}$. Le tableau 1 est incohérent sur cette détente. On retient la valeur issue de CD, compatible avec la température $T_D$ imposée et la quantité de gaz fixée en B.

> [!PIEGE]
> $11^{1{,}4} = e^{1{,}4\ln 11} \approx 28{,}7$ : ne pas confondre avec $11\times 1{,}4$. Les exposants non entiers se calculent par le logarithme.

### Q8
> [!INDICATION]
> Quel terme du premier principe s'annule sur BC ? Relier la variation d'énergie interne à celle du produit $PV$ à l'aide de la relation de Mayer.

#### Solution
La compression est adiabatique, donc $W_{BC}=\Delta U=n C_{vm}(T_C-T_B)$. Avec $C_{vm}=R/(\gamma-1)$ et $PV=nRT$, on obtient

$$W_{BC} = \frac{P_C V_C - P_B V_B}{\gamma - 1}$$

$$W_{BC} = \frac{(28{,}7\times10^5)(40\times10^{-6}) - (10^5)(440\times10^{-6})}{0{,}4}\ \mathrm{J}$$

$$\boxed{W_{BC} \approx +177\ \mathrm{J}}$$

> [!PIEGE]
> Convention « travail reçu par le gaz » : une compression a un travail reçu positif. Ici $P_C V_C > P_B V_B$, le résultat est bien positif.

### Q9
> [!INDICATION]
> Sur l'isochore CD, quel est le travail des forces de pression ? Relier $Q_{CD}$ à la variation d'énergie interne.

> [!INDICATION]
> Utiliser l'état B pour déterminer la quantité de gaz enfermée et la relation de Mayer pour calculer $C_{vm}$.

#### Solution
À volume constant, le travail est nul. Toute la chaleur reçue contribue à augmenter l'énergie interne du gaz.

$$n = \frac{P_B V_B}{R T_B} \approx 1{,}764\times10^{-2}\ \mathrm{mol}$$

$$C_{vm} = \frac{R}{\gamma - 1} \approx 20{,}79\ \mathrm{J\cdot mol^{-1}\cdot K^{-1}}$$

$$Q_{CD} = n\,C_{vm}\,(T_D - T_C)$$

$$\boxed{Q_{CD} \approx 1{,}764\times10^{-2}\times 20{,}79\times(2\,820 - 783) \approx +747\ \mathrm{J}}$$

Le gaz **reçoit** 747 J lors de l'explosion CD.

### Q10
> [!INDICATION]
> Sur le cycle fermé BCDEB, $\Delta U=0$. Appliquer le premier principe en comptant les échanges reçus positivement. Quel signe donner à $Q_{EB}$ ?

> [!INDICATION]
> Rapporter le travail fourni à la chaleur reçue pendant CD.

#### Solution
Le gaz cède de la chaleur sur EB, donc $Q_{EB}=-328\ \mathrm{J}$. Le premier principe donne pour le travail reçu sur le cycle

$$W_{net} = -(Q_{CD} + Q_{EB})$$

$$W_{net} = -(747 - 328)\ \mathrm{J} = -419\ \mathrm{J}$$

(vérification : $W_{net} = W_{BC} + W_{DE} = 177 - 596 = -419$ J, les isobares AB/BA se compensant et les isochores ayant un travail nul).

$$\boxed{R_{dt} = \frac{|W_{net}|}{Q_{CD}} = \frac{419}{747} \approx 0{,}56\ \text{(soit 56 \%)}}$$

### Q11
> [!INDICATION]
> Écrire les bilans d'énergie et d'entropie du fluide sur un cycle réversible entre deux sources à températures constantes.

> [!INDICATION]
> Éliminer le transfert thermique avec la source froide, puis comparer le rendement obtenu à celui de Q10.

#### Solution
Le moteur reçoit $Q_{ch}>0$ et cède une chaleur correspondant à $Q_{fr}<0$. L'énergie interne du fluide retrouve sa valeur initiale.

$$W+Q_{ch}+Q_{fr}=0$$

Il en va de même de son entropie. Les deux adiabatiques du cycle de Carnot sont réversibles et les échanges de chaleur ont lieu sur les isothermes, sans création d'entropie.

$$\frac{Q_{ch}}{T_{ch}}+\frac{Q_{fr}}{T_{fr}}=0$$

Ainsi $Q_{fr}/Q_{ch}=-T_{fr}/T_{ch}$. En remplaçant dans $-W/Q_{ch}=1+Q_{fr}/Q_{ch}$, on obtient

$$\boxed{R_{Carnot} = 1 - \frac{T_{fr}}{T_{ch}} = 1 - \frac{300}{2\,820} \approx 0{,}89}$$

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
> Relier $Q_{CD}$ à la quantité d'octane brûlée. Dans quelle unité faut-il exprimer l'enthalpie molaire si la chaleur est en joules ?

> [!INDICATION]
> Utiliser les deux tours par cycle pour calculer le nombre de combustions par seconde dans les trois cylindres. En déduire le volume consommé et la masse de CO₂ émise par unité de distance.

#### Solution
On suppose que toute l'énergie de combustion, estimée à partir de l'enthalpie standard, est transférée au gaz. Comme $|\Delta_r H_3^\circ|=5\,068\ \mathrm{kJ/mol}=5{,}068\times10^6\ \mathrm{J/mol}$, la quantité d'octane par cycle et par cylindre vaut

$$n_{oct} = \frac{747}{5{,}068\times10^6} \approx 1{,}474\times10^{-4}\ \mathrm{mol}$$

Avec $M=114\ \mathrm{g/mol}$ et $\rho=0{,}720\ \mathrm{g/cm^3}$, on en déduit

$$V_{oct} = \frac{n_{oct} M}{\rho} = \frac{1{,}474\times10^{-4}\times 114}{0{,}720} \approx 2{,}33\times10^{-2}\ \mathrm{cm^3}$$

À 3 600 tr/min, chaque cylindre effectue $3\,600/(2\times 60)=30$ cycles par seconde.

$$Q_v = 3\times 30\times 2{,}33\times10^{-2} \approx 2{,}10\ \mathrm{cm^3/s} = 7{,}56\ \mathrm{L/h}$$

$$\boxed{\text{consommation} = \frac{7{,}56\times 100}{130} \approx 5{,}8\ \mathrm{L/100\,km}}$$

Chaque mole d'octane produit huit moles de CO₂. Par cycle et par cylindre, la masse rejetée vaut $8\,n_{oct}M_{\mathrm{CO_2}}\approx 5{,}19\times10^{-2}\ \mathrm{g}$. Pour 90 cycles par seconde au total, le débit massique vaut $4{,}67\ \mathrm{g/s}$. La vitesse de 130 km/h correspond à 36,1 m/s.

$$\boxed{\text{rejet} \approx \frac{4{,}67}{36{,}1}\times 1000 \approx 129\ \mathrm{g/km}}$$

**Commentaire.** L'estimation de 5,8 L/100 km est proche des 5,7 L/100 km de l'essai. Les deux résultats dépassent les valeurs mixtes du constructeur (4,3 L/100 km et 99 g/km). Les conditions diffèrent. Le calcul conserve à 3 600 tr/min la même énergie par cycle qu'à pleine puissance à 5 750 tr/min, alors que la charge du moteur varie en usage mixte.

> [!PIEGE]
> Deux tours de vilebrequin par cycle : à 3 600 tr/min, chaque cylindre ne fait que 30 cycles par seconde (et non 60).

**Approvisionnement en carburant**

### Q14
> [!INDICATION]
> Calculer la vitesse débitante $u=Q_v/S$ avec $S=\pi d^2/4$, puis situer le nombre de Reynolds $Re=\rho u d/\eta$ par rapport à la zone de transition.

> [!INDICATION]
> Quel est le profil de vitesse en laminaire (Poiseuille) ? Et en turbulent ?

#### Solution
Pour une durite de diamètre 6 mm, $S=\pi d^2/4\approx 2{,}83\times10^{-5}\ \mathrm{m^2}$. Le débit de 100 L/h vaut environ $2{,}78\times10^{-5}\ \mathrm{m^3/s}$.

$$u = \frac{Q_v}{S} = \frac{2{,}78\times10^{-5}}{2{,}83\times10^{-5}} \approx 0{,}98\ \mathrm{m/s}$$

$$\boxed{Re = \frac{\rho\,u\,d}{\eta} = \frac{720\times 0{,}98\times 6\times10^{-3}}{0{,}65\times10^{-3}} \approx 6{,}5\times10^{3}}$$

À $Re \approx 6\,500$, on dépasse la zone de transition usuelle en conduite (environ 2 300 à 4 000). L'écoulement est **turbulent**. Le profil moyen est aplati, **approximativement uniforme** au cœur de la durite. La vitesse décroît rapidement près de la paroi et s'y annule par adhérence. Le profil parabolique correspond au régime laminaire établi.

### Q15
> [!INDICATION]
> Faire un bilan d'énergie mécanique entre le réservoir et la sortie de la pompe. Comparer les termes de vitesse et d'altitude à la hausse de pression.

#### Solution
On applique le bilan d'énergie mécanique entre la surface libre du réservoir (pression atmosphérique, vitesse négligeable) et la sortie de la pompe. On suppose l'écoulement permanent et incompressible et on néglige les pertes de charge à l'aspiration.

$$\mathcal{P}_{\mathrm{hyd}}=Q_v\left(\Delta P+\frac{\rho u^2}{2}+\rho g\,\Delta z\right)$$

Avec la vitesse de Q14, le terme cinétique vaut environ $350\ \mathrm{Pa}$. Pour un dénivelé de l'ordre du mètre, le terme de pesanteur est de l'ordre de $7\times10^3\ \mathrm{Pa}$. Les deux sont petits devant $\Delta P=3\times10^5\ \mathrm{Pa}$.

$$\boxed{P_{pompe} \simeq Q_v\,\Delta P = \frac{100\times10^{-3}}{3600}\times 3\times10^{5} \approx 8{,}3\ \mathrm{W}}$$

C'est la puissance hydraulique utile. Elle donne une borne inférieure de la puissance électrique absorbée, le rendement de la pompe étant inférieur à 1.

> [!METHODE]
> Le débit à retenir est le débit total qui traverse la pompe, y compris la fraction qui revient au réservoir. Le débit de carburant brûlé calculé en Q13 ne suffit donc pas.

#### Compléments de cours — Partie I (thermochimie, cycle moteur, fluides)

**Thermochimie.** Loi de Hess : $\Delta_r H^\circ = \sum_i \nu_i\,\Delta_f H^\circ(\text{constituant } i)$ (produits comptés positivement, réactifs négativement) ; $\Delta_f H^\circ = 0$ pour un élément dans son état standard de référence. Une combustion est exothermique ($\Delta_r H^\circ < 0$). Pour comparer des carburants « à émissions de CO₂ égales », rapporter l'enthalpie de combustion au nombre de moles de CO₂ formées (Q3–Q4).

**Gaz parfait et transformations.** Loi de Laplace (adiabatique réversible) : $PV^\gamma = \mathrm{cste}$ et $TV^{\gamma-1} = \mathrm{cste}$.

$C_{pm} - C_{vm} = R$ et $\gamma = C_{pm}/C_{vm}$ donnent $C_{vm} = R/(\gamma-1)$. Travail d'une adiabatique réversible : $W = \frac{P_f V_f - P_i V_i}{\gamma-1} = \Delta U$.

Sur un cycle, $\Delta U = 0$ donne $W_{net} = -Q_{net}$. Le rendement vaut $r = |W_{net}|/Q_{ch}$. Cycle de Carnot : $r_{Carnot} = 1 - T_{fr}/T_{ch}$, rendement maximal entre deux sources.

**Écoulement dans une conduite.** Nombre de Reynolds $Re = \rho u d/\eta$ avec $u = Q_v/S$ vitesse débitante. $Re \lesssim 2\,300$ : laminaire, profil parabolique (Poiseuille) ; $Re$ grand : turbulent, profil aplati. Pour une pompe, $\mathcal{P}_{\mathrm{hyd}}\simeq Q_v\Delta P$ si les variations d'énergie cinétique et potentielle sont négligeables.

## Partie II — Traction ferroviaire

Cette partie (2 questions) applique la mécanique des ondes sur un câble tendu à la caténaire d'un TGV. **Rappel de cours** : sur une corde (ou un câble) tendue, de tension T et de masse linéique μ, une onde transversale progressive se propage à la célérité $c = \sqrt{T/\mu}$ (démonstration de cours admise ici) ; dilatation linéique : $\frac{\Delta L}{L} = \alpha\,\Delta T$.

### Q16
> [!INDICATION]
> Phénomène : le pantographe excite des ondes transversales sur la caténaire ; quelle condition la célérité des ondes c = √(T/μ) doit-elle remplir devant la vitesse v du train pour que le contact ne se rompe pas ?

> [!INDICATION]
> Calculer la masse linéique du câble à partir de la masse volumique du cuivre et de la section. Convertir la vitesse du train en unités SI.

#### Solution
Le pantographe crée des $\underline{\text{ondes transversales}}$ sur la caténaire. Si le train atteint leur $\underline{\text{célérité}}$, les perturbations s'accumulent au niveau de l'archet et peuvent provoquer une $\underline{\text{rupture de contact}}$.

Pour un câble de tension $T$ et de masse linéique $\mu$, la célérité vaut $c=\sqrt{T/\mu}$. La condition $v<c$ impose donc $T>\mu v^2$.

$$\mu = \rho_{\mathrm{Cu}}\,S = 1{,}35\ \mathrm{kg/m}$$

$$v = \frac{500}{3{,}6}\ \mathrm{m/s}\approx 138{,}9\ \mathrm{m/s}$$

$$T_{min} = \mu\,v^2 = 1{,}35\times 138{,}9^2$$

$$\boxed{T_{min} \approx 2{,}6\times10^{4}\ \mathrm{N}}$$

> [!METHODE]
> Retenir le « mur d'ondes » d'une caténaire : la vitesse du train doit rester inférieure à la célérité des ondes sur le câble, d'où une tension minimale $T > \mu v^2$ (et en pratique une marge de sécurité).

### Q17
> [!INDICATION]
> En canicule, le cuivre de la caténaire se dilate : ∆L/L = α ∆T. Si cet allongement n'est plus compensé, que devient la tension du fil ?

> [!INDICATION]
> Si T diminue, que devient c = √(T/μ), et donc la vitesse maximale admissible du train ?

#### Solution
Sans compensation, la $\underline{\text{dilatation}}$ du cuivre réduit la $\underline{\text{tension}}$ du câble. La $\underline{\text{célérité}}$ des ondes diminue, obligeant le train à ralentir pour maintenir le contact.

## Partie III — Véhicule électrique et pile à hydrogène

Cette partie comporte trois blocs : l'électrochimie de la pile H₂/O₂ et son dimensionnement (Q18–Q21), la chimie industrielle du vaporeformage (Q22–Q23), et l'électronique de l'alimentation (Q24–Q32).

**Rappels de cours**

- La f.é.m. d'une pile vaut $E=E_{\mathrm{cathode}}-E_{\mathrm{anode}}$. La loi de Faraday donne $Q=nF$, où $n$ est la quantité d'électrons échangés en moles.
- Pour calculer la variance, dénombrer les variables intensives et les relations indépendantes qui les lient. La relation de van 't Hoff s'écrit $\frac{d\ln K^\circ}{dT} = \frac{\Delta_r H^\circ}{RT^2}$. Pour étudier l'effet d'une compression isotherme, comparer le quotient réactionnel à la constante d'équilibre.
- Les courants d'entrée d'un ALI idéal sont nuls. L'égalité $V_+=V_-$ s'applique en régime linéaire.

**Conception d'une pile à hydrogène au laboratoire**

### Q18
> [!INDICATION]
> Repérer l'électrode qui reçoit le combustible et celle qui reçoit le comburant. Laquelle libère des électrons ?

> [!INDICATION]
> Suivre les électrons dans le circuit extérieur pour déduire les polarités, puis indiquer le sens de migration des ions dans le pont salin.

#### Solution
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

Le dihydrogène s'oxyde à l'anode (−). Les électrons traversent le récepteur jusqu'à la cathode (+), où le dioxygène est réduit. Dans le pont salin à l'acide sulfurique, les protons migrent vers la cathode et les ions sulfate vers l'anode.

### Q19
> [!INDICATION]
> Anode : oxyder H₂ en H⁺ en milieu acide, en conservant H et la charge (ajouter des e⁻ à droite).

> [!INDICATION]
> À la cathode, équilibrer la réduction de O₂ en H₂O en ajoutant des protons et des électrons. Combiner ensuite les deux demi-équations pour éliminer les électrons.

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
> Quelle est la pression **partielle** de dioxygène dans l'air ? Appliquer la loi de Nernst aux deux couples de Q19 à la température de fonctionnement.

> [!INDICATION]
> Dans un montage en série, quelle grandeur est commune aux éléments et quelles grandeurs s'additionnent ? Distinguer la consommation d'un élément de celle de l'ensemble.

#### Solution
La température de fonctionnement de 70 °C correspond à $343\ \mathrm{K}$. Les données mentionnent 348 K. On suppose les potentiels standard inchangés à 343 K comme à 348 K.

La pression partielle de dioxygène dans l'air vaut $P_{\mathrm{O_2}}=0{,}20\ \mathrm{bar}$ et $P_{\mathrm{H_2}}=P^\circ=1\ \mathrm{bar}$. À activité des protons identique dans les deux compartiments, les termes en $\mathrm{H^+}$ s'annulent dans la différence des potentiels de Nernst. L'eau liquide a une activité prise égale à 1. Pour le bilan de Q19, quatre électrons sont échangés par molécule de dioxygène.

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
> [!INDICATION]
> Convertir l'énergie demandée en joules. À l'aide du débit total de Q20, exprimer l'énergie fournie par mole de dihydrogène.

> [!INDICATION]
> Appliquer la loi des gaz parfaits au réservoir en début et en fin de parcours. Quelle pression doit subsister pour alimenter le détendeur ?

#### Solution
La Q20 donne une énergie électrique $2F E_{pile}$ par mole de dihydrogène consommée. Pour une puissance moyenne de 30 kW pendant 6 h, il faut fournir

$$E=180\ \mathrm{kWh}=6{,}48\times10^8\ \mathrm{J}$$

$$n_{\mathrm{H_2}}=\frac{E}{2F E_{pile}}\approx 2{,}757\times10^3\ \mathrm{mol}$$

À 300 K, le modèle du gaz parfait donne un volume d'environ 196 L à 350 bar si l'on néglige le gaz résiduel. Pour que le détendeur puisse encore délivrer 1 bar, il faut laisser dans le réservoir le gaz correspondant à cette pression. À température constante, la quantité utilisable vaut $(P_i-P_f)V/(RT)$.

$$\boxed{V=\frac{n_{\mathrm{H_2}}RT}{(350-1)\times10^5\ \mathrm{Pa}}\approx 0{,}197\ \mathrm{m^3}\approx 197\ \mathrm{L}}$$

**Commentaire** : environ 5,5 kg de H₂ dans ≈ 200 L à 350 bars (détente à 1 bar en entrée de pile) — un réservoir encombrant ; le stockage de l'hydrogène reste pénalisant en volume. À une telle pression, l'hypothèse du gaz parfait donne seulement un ordre de grandeur.

#### Production industrielle du dihydrogène

### Q22
> [!INDICATION]
> Recenser les variables intensives du mélange gazeux. Quelles relations résultent de la définition des fractions molaires et de l'équilibre chimique ?

> [!INDICATION]
> Exprimer les quantités de CO et de dihydrogène en fonction de l'avancement. Tenir compte de leur absence à l'entrée du réacteur.

#### Solution
L'état du mélange gazeux est décrit par six variables intensives, $T$, $P$ et les quatre fractions molaires. Sans contrainte sur l'alimentation, deux relations les lient, la normalisation $\sum_i x_i=1$ et la condition d'équilibre $Q_r=K^\circ(T)$. Il resterait donc quatre degrés de liberté.

Or seuls le méthane et l'eau entrent dans le réacteur. Pour un avancement $\xi$, on forme $\xi$ mole de CO et $3\xi$ moles de dihydrogène. Cela impose une troisième relation indépendante.

$$x_{\mathrm{H_2}}=3x_{\mathrm{CO}}$$

$$\boxed{v=6-3=3}$$

Si l'on imposait en plus un mélange initial stœchiométrique, on aurait aussi $x_{\mathrm{CH_4}}=x_{\mathrm{H_2O}}$ et il resterait deux degrés de liberté.

On peut régler **la température, la pression et le rapport initial vapeur d'eau/méthane**. Un excès de vapeur favorise la conversion du méthane, réactif coûteux. En effet, pour des gaz parfaits,

$$Q_r=\frac{x_{\mathrm{CO}}\,x_{\mathrm{H_2}}^3}{x_{\mathrm{CH_4}}\,x_{\mathrm{H_2O}}}\left(\frac{P}{P^\circ}\right)^2.$$

À température et pression fixées, l'ajout de vapeur augmente sa fraction molaire et dilue les autres gaz. Le numérateur décroît plus vite que le facteur $x_{\mathrm{CH_4}}$ du dénominateur. Le quotient devient inférieur à $K^\circ$ et la réaction avance.

### Q23
> [!INDICATION]
> Figure 5 : log K°(a) croît avec T. Par van 't Hoff, quel est le signe de ∆rH° de la réaction (a) ?

> [!INDICATION]
> À température fixée, comment évolue le quotient réactionnel de Q22 quand on comprime le mélange avant qu'il ne réagisse ?

> [!INDICATION]
> Rôle du nickel : un catalyseur agit sur la cinétique — modifie-t-il K° ?

#### Solution
La figure 5 montre $\log K^\circ$ croissant avec T : $\frac{d\ln K^\circ}{dT} = \frac{\Delta_r H^\circ}{RT^2} > 0$, donc la réaction (a) est **endothermique**.

- **Augmentation de la température à pression constante.** La constante $K^\circ$ augmente. À composition inchangée, $Q_r$ reste constant et devient inférieur à $K^\circ$. La formation de CO et de H₂ est favorisée. À 1 000 °C (1 273 K), la figure 5 donne $\log_{10} K^\circ \approx 4{,}4$, soit $K^\circ$ de l'ordre de $2{,}5\times 10^4$.
- **Compression isotherme.** La variation du nombre de moles gazeuses vaut $\Delta\nu_{\mathrm{gaz}}=4-2=+2$. D'après la Q22, à composition inchangée, $Q_r$ augmente comme $P^2$. Il dépasse alors $K^\circ$ et l'équilibre se déplace vers les réactifs.
- **Choix de 1 000 °C et 25 bar.** La température élevée favorise la conversion et accélère la réaction. La pression choisie est un compromis. Elle pénalise la conversion à l'équilibre, mais permet de traiter un débit molaire plus élevé pour un même débit volumique et une même température, puisque $\dot n=P Q_v/(RT)$.
- **Nickel** : catalyseur = accélère la réaction sans modifier $K^\circ$. **Il n'améliore pas le rendement thermodynamique.**

> [!PIEGE]
> « Le catalyseur améliore le rendement » est faux en thermodynamique : il ne change que la vitesse d'atteinte de l'équilibre.

**Conversion de puissance et alimentation d'un véhicule électrique**

### Q24
> [!INDICATION]
> Comparer la fréquence de découpage (10 kHz) à la fréquence de variation de $v_{cons}(t)$. Que devient $v_{\text{réd}}(t)$ à l'échelle de quelques périodes de découpage ?

#### Solution
La fréquence de découpage $f_{\text{déc}}=10\ \mathrm{kHz}$ est très supérieure à la fréquence de variation de $v_{cons}(t)$. Sur les quelques périodes de découpage de la figure 7, $v_{\text{réd}}(t)=K\,v_{cons}(t)$ est donc **quasi constante**. C'est la droite horizontale qui coupe la porteuse triangulaire $\Delta(t)$.

### Q25
> [!INDICATION]
> Suivre les connexions de la figure 6 pour chaque paire d'interrupteurs fermés. À quels instants le triangle franchit-il le niveau de 0,5 V ?

#### Solution
La flèche de la figure 6 donne la tension de la borne gauche de la phase par rapport à la borne droite. Quand $T_1$ et $T_4$ sont fermés, $v_{\text{déc}}=+E$. Avec $T_2$ et $T_3$ fermés, $v_{\text{déc}}=-E$.

Pour $v_{\text{réd}}\simeq 0{,}5\ \mathrm{V}$, le triangle est sous la consigne réduite pendant la fraction $\alpha=(1+0{,}5)/2=0{,}75$ de chaque période. Comme sur la figure 7, on prend l'origine au minimum du triangle. La période vaut $T=T_{\text{déc}}=100\ \mu\mathrm{s}$. Sur la première période, le niveau bas s'étend de $3T/8$ à $5T/8$.

Sur la rampe montante, le signal parcourt 1,5 V sur une excursion totale de 2 V avant de rencontrer la consigne, soit les trois quarts d'une demi-période. Le second franchissement se déduit par symétrie autour du maximum.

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
> [!INDICATION]
> Exprimer en fonction de $v_{\text{réd}}$ la fraction de période pendant laquelle $\Delta(t)<v_{\text{réd}}$. Conserver l'amplitude du triangle dans le calcul.

> [!INDICATION]
> Écrire la condition $\langle v_{\text{déc}}\rangle = v_{cons}(t_0)$ et isoler $K$.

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

> [!METHODE]
> Le rapport cyclique varie linéairement avec la consigne réduite. Vérifier les trois cas repères. Pour une consigne nulle, les deux niveaux durent aussi longtemps. Pour une consigne égale à $+E$ ou à $-E$, un seul niveau subsiste.

**Génération du signal $\Delta(t)$**

### Q27
> [!INDICATION]
> Repérer le retour de la sortie vers l'entrée non inverseuse qui produit l'hystérésis.

> [!INDICATION]
> Ouvrir la boucle entre les deux étages. Quelle tension arrive sur la résistance d'entrée du comparateur ? À quelle borne de l'ALI relier la masse ?

#### Solution
L'étage comparateur associe **l'ALI 1, R₁ et R₂**. Son entrée est $V_{s2}$, appliquée par R₁ à la borne **+**. R₂ relie à cette borne la sortie $V_{s1}=\pm V_{sat}$ et assure la réaction positive. La borne **−** est à la masse.

```text
             ┌──────────[ R2 ]─────────┐
             │        ┌─────────┐      │
Vs2 ──[ R1 ]─●────────┤ +       │      │
                      │  ALI 1  ├──────●── Vs1
0 V ──────────────────┤ −       │
                      └─────────┘
```

### Q28
> [!INDICATION]
> Au basculement, $V_+=V_-=0$. Exprimer $V_+$ à l'aide du diviseur de tension entre $V_{s2}$ et $V_{s1}$. En déduire le seuil pour chacun des deux états de sortie.

> [!INDICATION]
> Partir de la saturation négative, augmenter lentement l'entrée, puis la diminuer après le saut de la sortie. Où placer chaque flèche sur le cycle ?

#### Solution
La rétroaction positive entraîne un fonctionnement en saturation. On note $V_{sat}=15\ \mathrm{V}$ la valeur positive de la tension de saturation. La sortie vaut $+V_{sat}$ pour $V_+>V_-$ et $-V_{sat}$ pour $V_+<V_-$. La borne inverseuse est à la masse.

Aucun courant n'entre dans l'ALI. La loi des nœuds donne

$$V_+ = \frac{V_{s2}/R_1 + V_{s1}/R_2}{1/R_1 + 1/R_2}$$

Basculement pour $V_+ = 0$, soit $V_{s2} = -V_{s1} R_1/R_2$ :

$$\boxed{\begin{aligned}
V_H &= +V_{sat}\,\frac{R_1}{R_2}\\
V_B &= -V_{sat}\,\frac{R_1}{R_2}
\end{aligned}}$$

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

La montée s'effectue à droite et la descente à gauche. Le parcours est donc **trigonométrique** (antihoraire). Entre les deux seuils, l'état de la sortie dépend du dernier seuil franchi.

### Q29
> [!INDICATION]
> Repérer le condensateur de la figure 8. Sur quelle borne de l'ALI 2 doit-il ramener la sortie pour assurer une contre-réaction ?

#### Solution
Étage intégrateur = **ALI 2 + R₃ + C** : entrée par R₃ sur la borne **−** (depuis $V_{s1}$), condensateur C entre sortie $V_{s2}$ et borne **−**, borne **+** à la masse ; sortie = $V_{s2}$.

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
> [!INDICATION]
> Utiliser la masse virtuelle de l'intégrateur en régime linéaire. Orienter les courants de R₃ et de C vers le même nœud avant de les additionner.

#### Solution
En régime linéaire, la contre-réaction impose $V_-=V_+=0$ pour l'ALI idéal. Le courant d'entrée est nul. Les courants arrivant au nœud inverseur par R₃ et par C se compensent.

$$\frac{V_{s1} - 0}{R_3} + C\,\frac{d(V_{s2} - 0)}{dt} = 0$$

$$\boxed{\frac{dV_{s2}}{dt} = -\frac{V_{s1}}{R_3 C}}$$

En intégrant à partir de $t_0$, on retrouve un intégrateur inverseur.

$$V_{s2}(t)=V_{s2}(t_0)-\frac{1}{R_3 C}\int_{t_0}^{t} V_{s1}(\tau)\,\mathrm{d}\tau$$

Avec $V_{s1}=\pm V_{sat}$ constant par morceaux, $V_{s2}$ décroît linéairement lorsque la sortie du comparateur est positive et croît lorsqu'elle est négative.

### Q31
> [!INDICATION]
> Identifier les extrema du triangle aux seuils de Q28. Utiliser ensuite la pente calculée en Q30 pour déterminer le temps de parcours entre ces deux seuils.

#### Solution
Le triangle $V_{s2}=\Delta(t)$ inverse sa pente à chaque basculement du comparateur. D'après Q28, son amplitude est $V_{sat}R_1/R_2$. Les extrema demandés, $-1\ \mathrm{V}$ et $+1\ \mathrm{V}$, restent dans le domaine linéaire de l'intégrateur. Ils imposent

$$\boxed{\frac{R_1}{R_2} = \frac{1\ \mathrm{V}}{V_{sat}} = \frac{1}{15}}$$

D'après Q30, la pente a pour valeur absolue $V_{sat}/(R_3 C)$ sur les deux rampes. Les durées de montée et de descente sont donc égales. À 10 kHz, le triangle doit parcourir 2 V en $T/2=50\ \mu\mathrm{s}$.

$$\frac{V_{sat}}{R_3 C}\times\frac{T}{2} = 2\ \mathrm{V}$$

En remplaçant $2\ \mathrm{V}$ par $2V_{sat}R_1/R_2$ et $T$ par $1/f_{\text{déc}}$, on trouve

$$\boxed{R_3 C = \frac{R_2}{4 R_1 f_{\text{déc}}} = 3{,}75\times10^{-4}\ \mathrm{s}}$$

### Q32
> [!INDICATION]
> Les deux entrées et la sortie décrivent les signaux de l'ALI. Par où reçoit-il l'énergie nécessaire à son fonctionnement ?

#### Solution
Les deux connexions restantes sont les **bornes d'alimentation** positive et négative de chaque ALI. La valeur de 15 V donnée par l'énoncé fixe la saturation de la sortie. Elle ne suffit pas à déterminer les tensions d'alimentation d'un ALI réel.

#### Compléments de cours — Partie III (pile, équilibre chimique, électronique)

**Pile à combustible H₂/O₂.** Anode (−) : $\mathrm{H_2 \to 2H^+ + 2e^-}$. Cathode (+) : $\mathrm{O_2 + 4H^+ + 4e^- \to 2H_2O}$. La f.é.m. standard de 1,23 V devient environ 1,218 V avec le dioxygène de l'air dans les conditions de Q20.

La loi de Faraday donne $Q=nF$ pour $n$ moles d'électrons. Chaque élément consomme $I/(2F)$ moles de dihydrogène par seconde. Pour $N$ éléments en série, le débit total est $NI/(2F)$ et l'énergie électrique par mole vaut $2F E_{pile}$.

Pour le stockage isotherme d'un gaz parfait, la quantité disponible entre deux pressions vaut $(P_i-P_f)V/(RT)$.

**Équilibre chimique.** La variance est le nombre de variables intensives indépendantes après prise en compte des relations d'équilibre, de la normalisation des fractions molaires et des contraintes de préparation. Van 't Hoff : $\frac{d\ln K^\circ}{dT} = \frac{\Delta_r H^\circ}{RT^2}$ (T ↑ déplace l'équilibre dans le sens endothermique). Le Chatelier : une compression isotherme déplace l'équilibre dans le sens d'une diminution du nombre de moles gazeuses ($\Delta\nu_{gaz} > 0$ → sens rétrograde). Un catalyseur accélère la réaction dans les deux sens sans changer $K^\circ$.

**Électronique.** Les courants d'entrée de l'ALI idéal sont nuls. Les tensions d'entrée sont égales en régime linéaire. Dans le comparateur à hystérésis de Q27, la réaction positive par R₂ conduit à une sortie saturée à $\pm V_{sat}$. Les seuils sont $\pm V_{sat} R_1/R_2$ et le cycle est parcouru dans le sens trigonométrique.

Dans l'intégrateur inverseur, l'entrée arrive par R sur la borne − et le condensateur assure la contre-réaction. La loi $\dot V_s = -V_e/(RC)$ transforme chaque palier du créneau en rampe. Lorsque la rampe atteint un seuil du comparateur, celui-ci bascule et la pente s'inverse.

En MLI, on compare la consigne réduite au triangle d'amplitude $A=1\ \mathrm{V}$. Dans la plage de modulation, le rapport cyclique vaut $\alpha=(1+v_{\text{réd}}/A)/2$, d'où $\langle v_{\text{déc}}\rangle=E\,v_{\text{réd}}/A$ et $K=A/E$.

## Bilan

**Méthodes à retenir** :

- Thermochimie : loi de Hess ; comparer des carburants « à CO₂ émis égal » en rapportant l'enthalpie de combustion au nombre de moles de CO₂ formées (Q2–Q4).
- Cycle moteur : loi de Laplace pour les adiabatiques, premier principe sur le cycle ($W = -Q$), rendement = $|W|/Q_{source\ chaude}$, comparaison à Carnot ; un cycle = 2 tours de vilebrequin (Q5–Q12).
- Fluides : $Re = \rho u d/\eta$, profil parabolique en régime laminaire établi et aplati en régime turbulent ; pompe : $\mathcal{P} \simeq Q_v \Delta P$ (Q14–Q15).
- Ondes sur un câble : célérité $c = \sqrt{T/\mu}$, condition de captage $v < c$ (Q16–Q17).
- Pile H₂/O₂ en série avec $N$ éléments, $E_{pile}\approx 1{,}218\ \mathrm{V}$, $\dot n_{\mathrm{H_2}}=NI/(2F)$ et stockage isotherme selon $V=n_{\mathrm{utile}}RT/(P_i-P_f)$ (Q18–Q21).
- Équilibre : décompte des degrés de liberté ($v=3$ ici), van 't Hoff (T), Le Chatelier (P, $\Delta\nu_{gaz}$), catalyseur sans effet sur $K^\circ$ (Q22–Q23).
- Électronique : MLI ($K = 1\ \mathrm{V}/E$), comparateur à hystérésis (seuils $\pm V_{sat} R_1/R_2$), intégrateur ($\dot V_s = -V_e/(RC)$), conditions $R_1/R_2 = 1/15$ et $R_3 C = 3{,}75\times10^{-4}$ s (Q24–Q32).

**Pré-requis à revoir** : enthalpies standard de formation et loi de Hess ; gaz parfait (Laplace, Mayer) et premier principe ; Reynolds et pertes de charge ; ondes sur une corde tendue et dilatation thermique ; potentiels standard, lois de Nernst et de Faraday ; variance, van 't Hoff, Le Chatelier ; ALI idéal, comparateur à hystérésis, intégrateur, MLI.

**Questions classiques transposables** : Q3–Q4 (émissions de CO₂ par unité d'énergie libérée), Q7–Q10 (cycle de Beau de Rochas complet), Q11 (comparaison à Carnot), Q12 (puissance d'un moteur 4 temps), Q14–Q15 (Reynolds, puissance de pompe), Q16 (caténaire = corde tendue), Q20–Q21 (dimensionnement pile et réservoir), Q22–Q23 (variance et déplacements d'équilibre), Q26–Q31 (MLI et oscillateur à relaxation à ALI).

**Limites des données**. La légende du document p. 11 inverse les indices des volumes (Q5). Le tableau 1 ne respecte pas exactement la loi de Laplace sur DE (Q7). La lecture de la figure 5 en Q23 est approximative.

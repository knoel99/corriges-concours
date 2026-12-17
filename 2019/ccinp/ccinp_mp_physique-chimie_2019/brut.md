# CCINP MP — Physique-chimie 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique Physique-Chimie, filière MP, session 2019 (mardi 30 avril, 8 h – 12 h, calculatrices autorisées). Le sujet, en quatre parties totalement indépendantes, a pour thème « le mouton » et comporte 40 questions :

- **Partie I — La température du mouton** (Q1–Q19) : conduction thermique dans la toison (loi de Fourier, équation de la diffusion, résistance thermique, plaque chaude gardée), modèle thermique de la brebis (diffusion, conducto-convection, rayonnement, évaporation d'eau), thermorégulation (équation différentielle du premier ordre, situations de stress thermique), consommation de dioxygène, regroupement des brebis ;
- **Partie II — La vie du mouton** (Q20–Q24) : modèle mécanique couplé tympan/oreille interne (ouïe, résonance) et optique de l'œil réduit (accommodation) ;
- **Partie III — Lait de brebis** (Q25–Q29) : méthode de Bertrand (dosage redox du lactose), constantes d'équilibre, lien masse de cuivre/volume de permanganate, acidité en degrés Dornic ;
- **Partie IV — Hygiène et entretien des bergeries** (Q30–Q40) : structure électronique et diagramme E–pH du chlore, eau de Javel, cinétique de décomposition de H₂O₂ (ordre 1, énergie d'activation), calcination de CaCO₃ et four à chaux (thermochimie, équilibre, puissance thermique), eau de chaux.

Données fournies en tête de sujet : potentiels standard (Cu²⁺/Cu₂O, Fe³⁺/Fe²⁺, O₂/H₂O, MnO₄⁻/Mn²⁺, glucides), masses molaires, R = 8,31 J·K⁻¹·mol⁻¹, e, N_A, RT ln 10 / F = 0,06 V à 298 K, K_E = 10⁻¹⁴.

**Limite de la source** : le sujet a été extrait en texte sans OCR des figures ; les schémas (figures 1 à 10, photo page 11) sont des images. Pour les questions qui s'y appuient (Q11, Q17, Q19, Q23, Q31), la méthode est donnée et la réponse déductible du texte est indiquée, avec la limite signalée.

## Partie I — La température du mouton

**I.1 — Propriétés de la toison de laine**

### Q1
#### Solution
Loi de Fourier : $\vec{j_Q} = -\lambda\,\overrightarrow{\mathrm{grad}}\,T$. Par dimensions, $[j_Q] = \mathrm{W\cdot m^{-2}}$ et $[\mathrm{grad}\,T] = \mathrm{K\cdot m^{-1}}$, donc :

$$\boxed{[\lambda] = \mathrm{W\cdot m^{-1}\cdot K^{-1}}}$$

### Q2
#### Solution
Le problème étant unidimensionnel selon $z$, le vecteur densité de courant thermique est porté par $\vec{e_z}$ (perpendiculaire aux grandes faces du parallélépipède) :

$$\vec{j_Q} = j_Q(z,t)\,\vec{e_z}$$

Il ne dépend que des deux variables $z$ et $t$.

### Q3
#### Solution
Bilan d'énergie sur la tranche comprise entre $z$ et $z+dz$ (section $S = LH$, masse $\mu S\,dz$, sans source interne) :

$$\mu c S\,dz\,\frac{\partial T}{\partial t} = S\,j_Q(z,t) - S\,j_Q(z+dz,t) = -S\,\frac{\partial j_Q}{\partial z}\,dz$$

avec $j_Q = -\lambda\,\partial T/\partial z$, d'où l'équation de la diffusion thermique :

$$\boxed{\frac{\partial T}{\partial t} = \frac{\lambda}{\mu c}\,\frac{\partial^2 T}{\partial z^2}}$$

### Q4
#### Solution
En régime stationnaire, $\partial T/\partial t = 0$, donc $\partial^2 T/\partial z^2 = 0$ : le profil $T(z)$ est affine. Alors $j_Q = -\lambda\,dT/dz$ est une constante : **le vecteur $\vec{j_Q}$ ne dépend plus de $z$** (conservation du flux thermique en l'absence de source).

### Q5
#### Solution
En régime stationnaire avec $T(0) = T_{entrée}$ et $T(e) = T_{sortie}$, le profil est affine :

$$T(z) = T_{entrée} + (T_{sortie} - T_{entrée})\,\frac{z}{e}$$

La puissance thermique traversant le matériau (surface totale $S = LH$) vaut $\phi = |j_Q|\,S$ :

$$\boxed{\phi = \frac{\lambda\,L\,H}{e}\,\bigl(T_{entrée} - T_{sortie}\bigr)}$$

(positive si $T_{entrée} > T_{sortie}$).

### Q6
#### Solution
La résistance thermique est le rapport de la différence de température au flux qui la traverse :

$$\boxed{R_{th} = \frac{T_{entrée} - T_{sortie}}{\phi} = \frac{e}{\lambda\,L\,H}\quad(\mathrm{K/W})}$$

- **Résistances en série** : même flux $\phi$ les traverse, les différences de température s'ajoutent → $R_{eq} = \sum_i R_i$ ;
- **résistances en parallèle** : même différence de température à leurs bornes, les flux s'ajoutent → $\dfrac{1}{R_{eq}} = \sum_i \dfrac{1}{R_i}$.

### Q7
#### Solution
En régime permanent, le flux $\phi$ engendré dans la plaque chaude traverse chacun des deux échantillons identiques (épaisseur $e$, surface $S$), de la plaque chaude ($T_c$) à la plaque froide ($T_f$). D'après Q5 appliquée à un échantillon :

$$\boxed{\lambda_{laine} = \frac{\phi\,e}{S\,(T_c - T_f)}}$$

**I.2 — Équilibre thermique d'une brebis (situation de confort)**

### Q8
#### Solution
En négligeant les effets de bords, la chaleur ne s'échappe que par le dos et l'avant de la brebis, soit deux faces de surface $LH$ chacune (figure 4) ; l'épaisseur de laine est $e$ :

$$\boxed{R_{diff} = \frac{e}{\lambda_{laine}\cdot 2\,L\,H}}$$

Avec $L = 1$ m, $H = 0{,}30$ m ($2LH = 0{,}60$ m²) et $\lambda_{laine} = 0{,}040$ W·m⁻¹·K⁻¹ ($\lambda\cdot 2LH = 0{,}024$ W/K) :

$$R_{diff}(e_M = 10\ \mathrm{cm}) = \frac{0{,}10}{0{,}024} \approx 4{,}2\ \mathrm{K/W}$$

$$R_{diff}(e_m = 0{,}5\ \mathrm{cm}) = \frac{0{,}005}{0{,}024} \approx 0{,}21\ \mathrm{K/W}$$

### Q9
#### Solution
Le flux conducto-convectif sortant par la surface extérieure $A = 2LH$ vaut $\Phi = h\,A\,(T_{ext} - T_{air})$ (loi de Newton). On en déduit :

$$\boxed{R_{cc} = \frac{1}{h\cdot 2\,L\,H} = \frac{1}{4{,}0\times 0{,}60} \approx 0{,}42\ \mathrm{K/W}}$$

### Q10
#### Solution
De même, avec $P_r = K\,A\,(T_{ext} - T_{air})$ et $A = 2LH$ :

$$\boxed{R_r = \frac{1}{K\cdot 2\,L\,H} = \frac{1}{5{,}0\times 0{,}60} \approx 0{,}33\ \mathrm{K/W}}$$

### Q11
#### Solution
Les trois résistances sont entre la température interne $T_{int} = \theta_{eq} = 39$ °C et l'air $T_{air}$ : $R_{diff}$ en série avec le paraleloïde de $R_{cc}$ et $R_r$ (même $T_{ext} - T_{air}$ pour ces deux dernières) :

```
Tint ──[ Rdiff ]──●──[ Rcc ]── Tair
                  │
                 [ Rr ]
                  │
                 Tair
```

La résistance du parallèle vaut $R_{cc}\,\|\,R_r = \dfrac{1}{(h+K)\,2LH} = \dfrac{1}{9{,}0\times 0{,}60} = 0{,}185$ K/W.

- Brebis **non tondue** ($e_M$) : $R_1 = 4{,}17 + 0{,}185$ :

$$\boxed{R_1 \approx 4{,}35\ \mathrm{K/W}}$$

- Brebis **tondue** ($e_m$) : $R_2 = 0{,}208 + 0{,}185$ :

$$\boxed{R_2 \approx 0{,}39\ \mathrm{K/W}}$$

**I.3 — Déséquilibre thermique d'une brebis**

### Q12
#### Solution
Bilan en régime permanent pour la brebis non tondue à $T_{int} = \theta_{eq}$ et $T_{air} = T_0 = 5$ °C : le métabolisme compense les pertes thermiques par les résistances et la perte par évaporation respiratoire :

$$p_{m0} = \frac{\theta_{eq} - T_0}{R_1} + \dot{m}\,\Delta H^\circ_{vap}$$

avec $\dot{m} = 5{,}8\times10^{-9}$ kg/s et $\Delta H^\circ_{vap} = 2{,}5\times10^{6}$ J/kg. Numériquement : $\dfrac{39-5}{4{,}352} = 7{,}81$ W et $\dot{m}\,\Delta H^\circ_{vap} = 1{,}45\times10^{-2}$ W, d'où :

$$\boxed{p_{m0} \approx 7{,}8\ \mathrm{W}}$$

### Q13
#### Solution
Juste après la tonte, à $T_{air} = T_0 = 5$ °C $\le 5{,}1$ °C : pas de sudation cutanée supplémentaire (seule l'évaporation respiratoire $\dot{m}$ compte) :

$$p_m = \frac{\theta_{eq} - T_0}{R_2} + \dot{m}\,\Delta H^\circ_{vap} = \frac{34}{0{,}3935} + 0{,}0145 \approx 86{,}4\ \mathrm{W}$$

$$\boxed{p_m \approx 86\ \mathrm{W}}$$

La brebis tondue doit multiplier par environ 11 sa production de chaleur pour tenir 39 °C à 5 °C.

### Q14
#### Solution
**a)** Premier principe appliqué à la brebis assimilée à une masse d'eau de capacité $C = \mu c L H^2$ (la capacité de la toison est négligée) :

$$C\,\frac{dT}{dt} = p_m - \frac{T - T_{air}}{R_1} - \dot{m}\,\Delta H^\circ_{vap}$$

À l'équilibre de confort ($T = \theta_{eq}$, $T_{air} = T_0$, $p_m = p_{m0}$) : $p_{m0} = \dfrac{\theta_{eq}-T_0}{R_1} + \dot{m}\Delta H^\circ_{vap}$. En soustrayant et en posant $\tau_1 = \mu c L H^2 R_1$ :

$$\boxed{\tau_1 = \mu\,c\,L\,H^2\,R_1}$$

$$\boxed{T_1 - T_{air} = (\theta_{eq} - T_0) + R_1\,(p_m - p_{m0})}$$

ce qui donne bien $\dfrac{dT}{dt} + \dfrac{1}{\tau_1}(T - T_{air}) = \dfrac{1}{\tau_1}(T_1 - T_{air})$.

**b)** Avec $T(0) = \theta_{eq}$, la solution de cette équation linéaire du premier ordre est :

$$\boxed{T(t) = T_1 + (\theta_{eq} - T_1)\,e^{-t/\tau_1}}$$

**c)** $C = 1000 \times 4200 \times 1 \times 0{,}30^2 = 3{,}78\times10^{5}$ J/K, donc :

$$\boxed{\tau_1 = C\,R_1 = 3{,}78\times10^{5}\times 4{,}352 \approx 1{,}6\times10^{6}\ \mathrm{s}\ \approx 19\ \mathrm{jours}}$$

Pour $p_m = p_{m0}$ et $T_{air} = 17$ °C : $T_1 - T_{air} = \theta_{eq} - T_0 = 34$ °C, soit :

$$\boxed{T_1 = 51\ \mathrm{°C}}$$

La brebis non tondue à 17 °C dériverait lentement vers 51 °C, hors de la zone d'adaptation (danger au-delà de 40 °C d'après le document).

### Q15
#### Solution
La brebis reste à $\theta_{eq} = 39$ °C (régime permanent) : $p_m = \dfrac{\theta_{eq} - T_{air}}{R_1} + \dot{m}\Delta H^\circ_{vap} = p_{m0} + \dfrac{T_0 - T_{air}}{R_1}$.

- À $T_{air} = -8$ °C : $p_m = 7{,}83 + \dfrac{13}{4{,}352} \approx 10{,}8$ W ;
- à $T_{air} = +15$ °C : $p_m = 7{,}83 - \dfrac{10}{4{,}352} \approx 5{,}5$ W.

$$\boxed{5{,}5\ \mathrm{W} \lesssim p_m \lesssim 10{,}8\ \mathrm{W}}$$

### Q16
#### Solution
Brebis tondue, $T_{air} > T_0$ : sudation totale $3\dot{m}$ (respiratoire $\dot{m}$ + cutanée $2\dot{m}$ au-dessus de 5,1 °C). Le bilan donne :

$$C\,\frac{dT}{dt} = p_m - \frac{T - T_{air}}{R_2} - 3\dot{m}\,\Delta H^\circ_{vap}$$

d'où, avec $\tau_2 = \mu c L H^2 R_2$ :

$$\boxed{\tau_2 = \mu\,c\,L\,H^2\,R_2}\qquad \boxed{T_2 - T_{air} = R_2\,\bigl(p_m - 3\dot{m}\,\Delta H^\circ_{vap}\bigr)}$$

et $\dfrac{dT}{dt} + \dfrac{1}{\tau_2}(T - T_{air}) = \dfrac{1}{\tau_2}(T_2 - T_{air})$.

$$\boxed{\frac{\tau_2}{\tau_1} = \frac{R_2}{R_1} \approx \frac{0{,}3935}{4{,}352} \approx 0{,}090}$$

**Commentaire** : la brebis tondue a une constante de temps environ 11 fois plus petite — elle se refroidit (ou chauffe) beaucoup plus vite que la brebis non tondue.

Adaptation à la chaleur : rester à $\theta_{eq} = 39$ °C exige $p_m = \dfrac{39 - T_{air}}{R_2} + 3\dot{m}\Delta H^\circ_{vap}$. Avec la plage de puissances de Q15, la plus petite valeur est $p_m \approx 5{,}5$ W ; comme $3\dot{m}\Delta H^\circ_{vap} = 4{,}4\times10^{-2}$ W :

$$\frac{39 - T_{air}}{0{,}3935} + 0{,}044 = 5{,}5 \ \Rightarrow\ 39 - T_{air} \approx 2{,}2\ \mathrm{K}$$

$$\boxed{T_{air,\max} \approx 37\ \mathrm{°C}}$$

### Q17
#### Solution
**Schéma électrique équivalent** : un nœud à la température $T$, relié à la source de tension $T_{air}$ par la résistance $R_1$ (situation 1) ou $R_2$ (situation 2), relié à la masse par la capacité $C_{th} = \mu c L H^2$, et alimenté par le générateur de courant $p_m - \dot{m}\Delta H^\circ_{vap}$ (situation 1) ou $p_m - 3\dot{m}\Delta H^\circ_{vap}$ (situation 2) :

```
         R1 (ou R2)
  ●─────/\/\/────●──── source de tension Tair
  T              │
                ─┴─  C_th = µ c L H²
                ─┬─
  ↑ générateur de courant : pm − ṁ·ΔHvap  (situation 1)
```

avec $T_1 = T_{air} + R_1(p_m - \dot{m}\Delta H^\circ_{vap})$, $\tau_1 = R_1 C_{th}$ ; $T_2 = T_{air} + R_2(p_m - 3\dot{m}\Delta H^\circ_{vap})$, $\tau_2 = R_2 C_{th}$. Valeurs : $C_{th} = 3{,}78\times10^{5}$ J/K, $\tau_1 \approx 1{,}6\times10^{6}$ s, $\tau_2 \approx 1{,}5\times10^{5}$ s.

**Allures de $T(t)$** (exponentielles de constante de temps $\tau$) :

- Situation (1), $p_m = p_{m0}$, $T_{air} = 17$ °C : $T_1 = 51$ °C, donc $T(t) = 51 - 12\,e^{-t/\tau_1}$ — courbe **croissante** de 39 °C vers 51 °C, très lente ($\tau_1 \approx 19$ jours) ;
- Situation (2), $T_{air} = 25$ °C, $T_2 - T_{air} = 2{,}6$ °C, donc $T_2 = 27{,}6$ °C : $T(t) = 27{,}6 + 11{,}4\,e^{-t/\tau_2}$ — courbe **décroissante** de 39 °C vers 27,6 °C, avec $\tau_2 \approx 1{,}7$ jour.

### Q18
#### Solution
Bilan pour une mole de glucose :

$$\boxed{\mathrm{C_6H_{12}O_6 + 6\,O_2 \rightarrow 6\,CO_2 + 6\,H_2O}}$$

avec $\Delta_r H^\circ = -2800$ kJ/mol, soit $2800/6 \approx 466{,}7$ kJ par mole de O₂. Un litre de O₂ à 5 °C (278 K) sous 1 bar contient $n = \dfrac{PV}{RT} = \dfrac{10^{5}\times10^{-3}}{8{,}31\times278} \approx 0{,}0433$ mol, d'où :

$$\boxed{E_{/L} \approx 466{,}7\times10^{3}\times 0{,}0433 \approx 20\ \mathrm{kJ\ par\ litre\ d'O_2}}$$

En situation de confort (Q12, $p_{m0} \approx 7{,}8$ W), l'énergie à fournir par minute est $7{,}83\times 60 \approx 470$ J, donc :

$$\boxed{V_{O_2} \approx \frac{470}{20{,}2\times10^{3}} \approx 0{,}023\ \mathrm{L/min} \approx 23\ \mathrm{mL/min}\ \mathrm{d'O_2}}$$

**I.4 — Réponse d'un groupe de brebis**

### Q19
#### Solution
Surface d'une brebis isolée (parallélépipède $L\times H\times H$, $X = L/H = 3{,}3$) : $S = 4LH + 2H^2 = 2H^2(2X+1)$, soit pour 6 brebis isolées $S_0 = 12H^2(2X+1) = 91{,}2\,H^2$. Chaque contact entre deux brebis masque deux faces. En notant les cas usuels (figure 5, image non OCRisée : décompte à confirmer) — cas 1 : file de 6 (contacts selon $H^2$) ; cas 1′ : côte à côte (contacts selon $LH$) ; cas 2 : 2 rangées de 3 ; cas 2′ : 3 rangées de 2 :

| Cas | surfaces masquées | $S$ (en $H^2$) | diminution relative |
|---|---|---|---|
| 1 | $5\times 2H^2$ | $81{,}2$ | $\approx 11\,\%$ |
| 1′ | $5\times 2LH = 10X H^2$ | $58{,}2$ | $\approx 36\,\%$ |
| 2 | $2(4H^2 + 3LH)$ | $63{,}4$ | $\approx 30\,\%$ |
| 2′ | $2(3H^2 + 4LH)$ | $58{,}8$ | $\approx 36\,\%$ |

**La plus faible conductance thermique est obtenue dans le cas 1′** (les six brebis alignées côte à côte, grandes faces $L\times H$ en contact) : c'est la configuration à adopter. À $T_{int}$ fixée, les pertes thermiques sont proportionnelles à la surface exposée, donc le métabolisme nécessaire diminue en moyenne d'environ **36 %** par rapport aux brebis isolées. Dans les cas 2 et 2′, les brebis du milieu sont plus abritées que celles des bords : **oui, certaines ont intérêt à changer de place de temps en temps** pour répartir la dépense ; en cas 1′, toutes les places sont équivalentes.

## Partie II — La vie du mouton

**II.1 — Ouïe**

### Q20
#### Solution
PFD sur le tympan (masse $m$, surface $s$, déplacement $x$) puis sur la membrane de l'oreille interne (masse $m'$, surface $s'$, déplacement $x'$), avec la surpression $p = \dfrac{\gamma P_0}{V_0}(s\,x - s'\,x')$ :

$$m\,\ddot{x} + \alpha\,\dot{x} + k\,x + s\,p = N(t)$$

$$m'\,\ddot{x}' + \alpha'\,\dot{x}' + k'\,x' - s'\,p = 0$$

soit, en remplaçant $p$, les deux équations « croisées » :

$$m\,\ddot{x} + \alpha\,\dot{x} + \left(k + \frac{\gamma P_0 s^2}{V_0}\right)x - \frac{\gamma P_0 s s'}{V_0}\,x' = N(t)$$

$$m'\,\ddot{x}' + \alpha'\,\dot{x}' + \left(k' + \frac{\gamma P_0 s'^2}{V_0}\right)x' - \frac{\gamma P_0 s s'}{V_0}\,x = 0$$

### Q21
#### Solution
En régime harmonique ($\, \propto e^{-i\omega t}$, frottements négligés), la seconde équation de Q20 donne directement :

$$\boxed{q = \frac{X'_0}{X_0} = \frac{\Omega_c^2}{\omega_0'^2 + \Omega_0'^2 - \omega^2}}$$

avec $\Omega_c^2 = \dfrac{\gamma P_0 s s'}{m' V_0}$, $\Omega_0'^2 = \dfrac{\gamma P_0 s'^2}{m' V_0}$, $\omega_0'^2 = \dfrac{k'}{m'}$. Sans frottement, **résonance** à la pulsation :

$$\boxed{\omega_r = \sqrt{\omega_0'^2 + \Omega_0'^2}}$$

où $|q|$ diverge. **Rôle du frottement** : il limite l'amplitude du pic de résonance (amplitude finie) et décale légèrement la pulsation de résonance. Allure de $|q|(\omega)$ : partie de $q(0) = \Omega_c^2/(\omega_0'^2+\Omega_0'^2)$, croissance, pic aigu à $\omega_r$ (hauteur finie avec frottement), puis décroissance en $\sim\Omega_c^2/\omega^2$ vers 0 aux hautes fréquences.

### Q22
#### Solution
$\omega_0'^2 = \dfrac{k'}{m'} = \dfrac{3500}{15\times10^{-6}} = 2{,}33\times10^{8}\ \mathrm{s^{-2}}$. Avec $f_r = 4{,}5$ kHz : $\omega_r = 2\pi f_r = 2{,}83\times10^{4}$ rad/s, $\omega_r^2 = 8{,}0\times10^{8}$ s⁻², donc $\Omega_0'^2 = \omega_r^2 - \omega_0'^2 = 5{,}66\times10^{8}$ s⁻². Avec $s' = 0{,}06$ cm² $= 6\times10^{-6}$ m², $P_0 = 10^{5}$ Pa, $\gamma = 1{,}4$ :

$$V_0 = \frac{\gamma P_0 s'^2}{m'\,\Omega_0'^2} = \frac{1{,}4\times10^{5}\times(6\times10^{-6})^2}{15\times10^{-6}\times5{,}66\times10^{8}} \approx 5{,}9\times10^{-10}\ \mathrm{m^3}$$

$$\boxed{V_0 \approx 0{,}6\ \mathrm{mm^3}}$$

Les ultrasons sont les sons de fréquence supérieure à 20 kHz, limite supérieure de l'audition humaine : le mouton perçoit des fréquences au-delà de 20 kHz, inaudibles pour l'homme — son spectre audible est élargi vers les aigus.

**II.2 — Vue**

### Q23
#### Solution
Les yeux placés sur les côtés de la tête (figure page 11, image non OCRisée) donnent deux champs monoculaires très larges, qui se recouvrent peu à l'avant : champ total d'environ 300–350°, incluant la vision arrière pendant le broutage (schéma : deux grands secteurs latéraux + un cône binoculaire étroit de 25–50° à l'avant). Conséquence pour le berger : il se place **derrière le troupeau**, dans le champ de vision arrière des brebis, pour les pousser vers l'avant ; il les conduit des zones d'ombre, qu'elles fuient, vers les zones éclairées.

### Q24
#### Solution
Œil réduit, conjugaison $\dfrac{1}{OA'} - \dfrac{1}{OA} = \dfrac{1}{f}$ avec $OA' = d$ (image sur la rétine), soit $\dfrac{1}{f} = \dfrac{1}{d} + \dfrac{1}{|OA|}$.

- Mouton **sans accommodation** (réglé sur son punctum remotum $PR = 2$ m) : $\dfrac{1}{f_1} = \dfrac{1}{0{,}025} + \dfrac{1}{2} = 40{,}5$ m⁻¹, donc $f_1 \approx 24{,}7$ mm et $V_1 = 40{,}5\ \delta$ ;
- **accommodation maximale** (punctum proximum $PP = 5$ cm) : $\dfrac{1}{f_2} = 40 + 20 = 60$ m⁻¹, donc $f_2 \approx 16{,}7$ mm et $V_2 = 60\ \delta$.

$$\boxed{\text{Pouvoir d'accommodation du mouton} = V_2 - V_1 \approx 19{,}5\ \delta}$$

- Homme ($d = 15$ mm, $PR = \infty$, $PP = 15$ cm) : $V_{repos} = 66{,}7\ \delta$, $V_{max} = 66{,}7 + 6{,}7 = 73{,}3\ \delta$, soit un pouvoir d'accommodation d'environ $6{,}7\ \delta$. Le mouton accommode environ 3 fois plus que l'homme (punctum proximum très proche, 5 cm), mais sa vision de loin est limitée à 2 m.

## Partie III — La composition et les qualités du lait de brebis

### Q25
#### Solution
**Étape 2** (oxydation de Cu₂O par Fe³⁺ en milieu acide) :

$$\mathrm{Cu_2O + 2\,Fe^{3+} + 2\,H^+ \rightarrow 2\,Cu^{2+} + 2\,Fe^{2+} + H_2O}$$

**Étape 3** (dosage des Fe²⁺ par MnO₄⁻) :

$$\mathrm{MnO_4^- + 5\,Fe^{2+} + 8\,H^+ \rightarrow Mn^{2+} + 5\,Fe^{3+} + 4\,H_2O}$$

Constante d'équilibre de l'étape 3 écrite pour une mole de MnO₄⁻ (5 électrons échangés, $RT\ln10/F = 0{,}06$ V) :

$$\log K_3 = \frac{5\,(E^\circ_{\mathrm{MnO_4^-/Mn^{2+}}} - E^\circ_{\mathrm{Fe^{3+}/Fe^{2+}}})}{0{,}06} = \frac{5\times(1{,}51 - 0{,}77)}{0{,}06} = 61{,}7$$

$$\boxed{K_3 \approx 10^{61{,}7} \approx 5\times10^{61}}$$

### Q26
#### Solution
- **Liquide bleu surnageant** : il atteste que les ions Cu²⁺ sont en excès, donc que l'oxydation du lactose (et des autres glucides) est complète — le réactif limitant est bien le sucre ; sans excès de Cu²⁺, le précipité serait sous-dosé.
- **Permanganate préparé à la dernière minute** : en solution aqueuse, MnO₄⁻ se décompose lentement (oxydation de traces organiques, action de la lumière) ; sa concentration doit être fraîchement connue pour un dosage exact.
- **Isoler Cu₂O sans l'obtenir sec** : à l'air, l'oxyde cuivreux Cu(I) se ré-oxyde partiellement en Cu(II) ; on le lave à l'eau bouillante et on l'oxyde immédiatement, quantitativement, par Fe³⁺ en milieu acide.
- **Teinte rose** : à l'équivalence, tout MnO₄⁻ est consommé ; la goutte suivante, en excès, colore la solution en rose (MnO₄⁻ violet) — c'est le virage propre du réactif titrant qui repère la fin de réaction.

### Q27
#### Solution
Étape 2 : $n(\mathrm{Fe^{2+}}) = 2\,n(\mathrm{Cu_2O}) = n(\mathrm{Cu})$ (2 atomes de cuivre par Cu₂O, 2 Fe²⁺ formés). Étape 3 : $n(\mathrm{MnO_4^-}) = \dfrac{n(\mathrm{Fe^{2+}})}{5} = \dfrac{n(\mathrm{Cu})}{5}$. À l'équivalence du dosage : $C\,V = \dfrac{n(\mathrm{Cu})}{5}$, donc :

$$V = \frac{m_{Cu}}{5\,M_{Cu}\,C} = \frac{m_{Cu}}{5\times63{,}5\times0{,}02} = \frac{m_{Cu}}{6{,}35}$$

Un lait à 48 g/L de lactose : la prise d'essai contient 5 mL de lactosérum, soit $48\times0{,}005 = 240$ mg de lactose ; la table de Bertrand donne alors 67 mg de cuivre dans Cu₂O, d'où :

$$\boxed{V \approx \frac{0{,}067}{6{,}35}\ \mathrm{L} \approx 10{,}6\ \mathrm{mL}}$$

### Q28
#### Solution
AH + HO⁻ → A⁻ + H₂O ; à l'équivalence, $n(\mathrm{AH}) = C\,V = 0{,}111\times2{,}1\times10^{-3} = 2{,}33\times10^{-4}$ mol dans 10 mL de lait, soit $[\mathrm{AH}] = 0{,}0233$ mol/L, c'est-à-dire $0{,}0233\times90 = 2{,}10$ g/L d'acide lactique. Comme 1 °Dornic = 0,1 g/L :

$$\boxed{\text{Acidité} \approx 21\ \mathrm{°Dornic}}$$

21 > 18 : **le lait n'est pas frais**. On appelle cette soude « soude Dornic » parce qu'à la concentration 1/9 mol/L, 1 mL versé neutralise $0{,}111\times10^{-3}\times90 = 0{,}010$ g d'acide lactique dans une prise de 10 mL, soit 0,1 g/L = 1 °D : le volume versé en mL donne directement le nombre de degrés Dornic.

### Q29
#### Solution
À 21 °D, le lait contient 2,1 g/L d'acide lactique AH. D'après $\mathrm{C_{12}H_{22}O_{11} + H_2O \rightarrow 4\,C_3H_6O_3}$ : 342 g de lactose produisent $4\times90 = 360$ g de AH, donc la masse de lactose hydrolysée (dénaturée) par litre est :

$$\boxed{m_{lactose} = 2{,}1\times\frac{342}{360} \approx 2{,}0\ \mathrm{g/L}}$$

Si on laisse à l'air libre le lait dosé en Q28 (48 g/L de lactose) jusqu'à hydrolyse totale du lactose, la teneur maximale en acide lactique vaut $48\times\dfrac{360}{342} \approx 50{,}5$ g/L, soit :

$$\boxed{D_{max} \approx \frac{50{,}5}{0{,}1} \approx 505\ \mathrm{°Dornic}}$$

## Partie IV — Bien-être animal. Hygiène et entretien des bergeries

**IV.1 — Fabrication de l'eau de Javel**

### Q30
#### Solution
- Cl ($Z = 17$) : $1s^2\,2s^2\,2p^6\,3s^2\,3p^5$ ;
- Cl⁻ : $1s^2\,2s^2\,2p^6\,3s^2\,3p^6$ (configuration de Ar) ;
- degrés d'oxydation du chlore : Cl₂ : 0 ; Cl⁻ : −I ; ClO⁻ : +I ; HClO : +I.

### Q31
#### Solution
Lecture du diagramme E–pH (figure 10, image ; seuls les niveaux 1,42 V et 1,56 V sont lisibles dans l'extraction texte) : **A = Cl₂(aq)**, **B = HClO**, **C = ClO⁻**, **D = Cl⁻**. La frontière verticale entre B et C est à pH = pKa, d'où :

$$\boxed{K_a(\mathrm{HClO/ClO^-}) = 10^{-pK_a} \approx 10^{-7{,}5} \approx 3\times10^{-8}}$$

Potentiels standard lus sur le diagramme (ordonnée à pH = 0 pour HClO/Cl₂ ; droite horizontale Cl₂/Cl⁻) :

$$\boxed{E^\circ(\mathrm{HClO/Cl_2}) = 1{,}56\ \mathrm{V}}$$

$$\boxed{E^\circ(\mathrm{Cl_2/Cl^-}) = 1{,}42\ \mathrm{V}}$$

### Q32
#### Solution
Dismutation du dichlore en solution aqueuse : $\mathrm{Cl_2 + H_2O \rightleftharpoons HClO + H^+ + Cl^-}$ (2 électrons échangés pour une mole de Cl₂). Sa constante d'équilibre se lit sur les potentiels standard :

$$\log K = \frac{2\,(E^\circ_{\mathrm{Cl_2/Cl^-}} - E^\circ_{\mathrm{HClO/Cl_2}})}{0{,}06} = \frac{2\times(1{,}42-1{,}56)}{0{,}06} = -4{,}7$$

$$\boxed{K \approx 2\times10^{-5}}$$

La dismutation est donc peu avancée en milieu acide. En présence de soude, les ions H⁺ (et HClO) sont consommés, ce qui déplace quantitativement l'équilibre ; réaction bilan de fabrication de l'eau de Javel (mélange équimolaire NaCl + NaClO) :

$$\boxed{\mathrm{Cl_2 + 2\,NaOH \rightarrow NaCl + NaClO + H_2O}}$$

**IV.2 — Action oxydante de l'eau oxygénée**

### Q33
#### Solution
Dosage de H₂O₂ par MnO₄⁻ en milieu acide (pH tamponné à 0) : $\mathrm{2\,MnO_4^- + 5\,H_2O_2 + 6\,H^+ \rightarrow 2\,Mn^{2+} + 5\,O_2 + 8\,H_2O}$. À l'équivalence sur le prélèvement de volume $V$ : $5\,C_1\,V_1 = 2\,[\mathrm{H_2O_2}]\,V$, donc :

$$[\mathrm{H_2O_2}] = \frac{5\,C_1}{2V}\,V_1$$

**$[\mathrm{H_2O_2}]$ est proportionnelle à $V_1$.** Hypothèse d'ordre 1 : $\dfrac{d[\mathrm{H_2O_2}]}{dt} = -k[\mathrm{H_2O_2}]$, d'où $\ln V_1 = \ln V_1(0) - kt$. Les valeurs de $\ln V_1$ (2,510 ; 2,128 ; 1,808 ; 1,411 ; 1,065 ; 0,693) sont alignées en fonction de $t$ (pente ≈ −2,0×10⁻³ s⁻¹, quasi constante sur chaque intervalle de 180 s) : **la réaction est bien d'ordre 1**.

### Q34
#### Solution
Par régression linéaire de $\ln V_1$ en fonction de $t$ sur les six points, la pente vaut $-k$ :

$$\boxed{k(298\ \mathrm{K}) \approx 2{,}0\times10^{-3}\ \mathrm{s^{-1}}}$$

$$\boxed{t_{1/2} = \frac{\ln 2}{k} \approx \frac{0{,}693}{2{,}0\times10^{-3}} \approx 345\ \mathrm{s} \approx 5{,}7\ \mathrm{min}}$$

### Q35
#### Solution
Loi d'Arrhenius : $\ln\dfrac{k_2}{k_1} = \dfrac{E_a}{R}\left(\dfrac{1}{T_1} - \dfrac{1}{T_2}\right)$ avec $k_2/k_1 = 5$, $T_1 = 298$ K, $T_2 = 348$ K :

$$E_a = \frac{R\ln 5}{\dfrac{1}{298} - \dfrac{1}{348}} = \frac{8{,}31\times1{,}609}{4{,}82\times10^{-4}} \approx 2{,}8\times10^{4}\ \mathrm{J\cdot mol^{-1}}$$

$$\boxed{E_a \approx 28\ \mathrm{kJ\cdot mol^{-1}}}\ \text{(énergie d'activation de la décomposition)}$$

**IV.3 — Chaulage des murs**

### Q36
#### Solution
Réaction de calcination (décomposition thermique du carbonate de calcium) :

$$\boxed{\mathrm{CaCO_3\,(s) \rightarrow CaO\,(s) + CO_2\,(g)}}$$

### Q37
#### Solution
$$\Delta_r H^\circ = \Delta_f H^\circ(\mathrm{CaO}) + \Delta_f H^\circ(\mathrm{CO_2}) - \Delta_f H^\circ(\mathrm{CaCO_3}) = -600 - 350 + 1100$$

$$\boxed{\Delta_r H^\circ = +150\ \mathrm{kJ\cdot mol^{-1}}}$$

$$\Delta_r S^\circ = 105 + 270 - 225$$

$$\boxed{\Delta_r S^\circ = +150\ \mathrm{J\cdot mol^{-1}\cdot K^{-1}}}$$

Signes : réaction **endothermique** (il faut apporter de la chaleur) et **d'entropie standard positive** (apparition d'un gaz). Dans un réacteur adiabatique alimenté à 300 K, le système ne peut pas être auto-entretenu : la réaction, endothermique, refroidirait le milieu — un apport de chaleur externe est nécessaire (ici la combustion du bois).

### Q38
#### Solution
En supposant $\Delta_r H^\circ$ et $\Delta_r S^\circ$ indépendants de $T$ :

$$\boxed{\Delta_r G^\circ(T) = \Delta_r H^\circ - T\,\Delta_r S^\circ = 150\,000 - 150\,T\ \mathrm{(J\cdot mol^{-1})}}$$

À l'équilibre, $\Delta_r G^\circ(T) + RT\ln\dfrac{p_{CO_2}}{p^\circ} = 0$, donc :

$$\boxed{p_{CO_2,\,eq}(T) = p^\circ\,\exp\!\left(-\frac{\Delta_r G^\circ(T)}{RT}\right)}$$

À 1000 K : $\Delta_r G^\circ = 150\,000 - 150\times1000 = 0$, d'où :

$$\boxed{p_{CO_2,\,eq}(1000\ \mathrm{K}) = 1\ \mathrm{bar}}$$

En dessous de 1000 K, $p_{CO_2,eq} < 1$ bar (la décomposition est défavorisée sous 1 bar de CO₂) ; au-dessus, elle est favorisée. Au four (1173 K), $\Delta_r G^\circ = -26{,}0$ kJ/mol, soit $p_{CO_2,eq} \approx e^{2{,}66} \approx 14$ bar : la calcination y est spontanée. Maintenir $p_{CO_2}$ inférieure à $p_{CO_2,eq}$ déplace l'équilibre vers la formation de chaux : **favorable**. Ajouter un constituant inerte à pression totale constante abaisse $p_{CO_2}$ : **également favorable**.

### Q39
#### Solution
$M(\mathrm{CaCO_3}) = 100$ g/mol ; le débit $\dot{m} = 2$ kg/s correspond à $20$ mol/s. La puissance thermique nécessaire à 1173 K comprend le chauffage des roches de 300 K à 1173 K et la réaction (totale) :

$$P = \dot{m}\,C\,(1173 - 300) + \frac{\dot{m}}{M}\,\Delta_r H^\circ$$

$$P = 2\times900\times873 + 20\times150\times10^{3} = 1{,}57\times10^{6} + 3{,}0\times10^{6}\ \mathrm{W}$$

$$\boxed{P \approx 4{,}6\times10^{6}\ \mathrm{W} \approx 4{,}6\ \mathrm{MW}}$$

### Q40
#### Solution
Dans les fosses d'extinction, la chaux vive réagit avec l'eau :

$$\boxed{\mathrm{CaO\,(s) + H_2O \rightarrow Ca(OH)_2\,(s)}}$$

L'eau de chaux est la solution saturée de Ca(OH)₂ : $\mathrm{Ca(OH)_2\,(s) \rightleftharpoons Ca^{2+} + 2\,OH^-}$, de produit de solubilité $K_s = [\mathrm{Ca^{2+}}][\mathrm{OH^-}]^2 = 5{,}0\times10^{-6}$. À pH = 12,3 : $[\mathrm{OH^-}] = 10^{-(14-12{,}3)} = 10^{-1{,}7} = 2{,}0\times10^{-2}$ mol/L, puis :

$$[\mathrm{Ca^{2+}}] = \frac{K_s}{[\mathrm{OH^-}]^2} = \frac{5{,}0\times10^{-6}}{(2{,}0\times10^{-2})^2} \approx 1{,}3\times10^{-2}\ \mathrm{mol/L}$$

**Composition de l'eau de chaux** : $[\mathrm{OH^-}] \approx 2{,}0\times10^{-2}$ mol/L et $[\mathrm{Ca^{2+}}] \approx 1{,}3\times10^{-2}$ mol/L (soit environ 0,9 g/L de Ca(OH)₂ dissous).

## Bilan

- **Thermique** : loi de Fourier et équation de la diffusion $\partial T/\partial t = (\lambda/\mu c)\,\partial^2T/\partial z^2$ ; résistance thermique $R_{th} = e/(\lambda S)$, associations série/parallèle ; modèle de la brebis $R_{diff}$ en série avec $(R_{cc}\,\|\,R_r)$ ; premier principe sur la masse d'eau équivalente → équation du premier ordre, $\tau = C_{th}R$, solution exponentielle ; perte par évaporation $\dot{m}\,\Delta H^\circ_{vap}$ ; regroupement = réduction de surface d'échange (Q19).
- **Mécanique et ondes** : PFD couplés tympan/oreille interne, surpression adiabatique $p = (\gamma P_0/V_0)(sx - s'x')$, passage en complexe, rapport $q = \Omega_c^2/(\omega_0'^2+\Omega_0'^2-\omega^2)$, résonance à $\omega_r = \sqrt{\omega_0'^2+\Omega_0'^2}$, rôle amortisseur du frottement (Q20–Q22).
- **Optique géométrique** : œil réduit, conjugaison $\dfrac{1}{OA'}-\dfrac{1}{OA} = \dfrac{1}{f}$, vergence $V = 1/f$, pouvoir d'accommodation $= \Delta V$ (Q23–Q24).
- **Chimie analytique** : méthode de Bertrand ($n(\mathrm{Fe^{2+}}) = n(\mathrm{Cu})$, $n(\mathrm{MnO_4^-}) = n(\mathrm{Fe^{2+}})/5$), formule de Nernst avec 0,06 V, $\log K = n\,\Delta E^\circ/0{,}06$, degré Dornic et soude Dornic (1 mL = 1 °D pour 10 mL de lait) (Q25–Q29).
- **Cinétique chimique** : ordre 1 (linéarité de $\ln V_1$ en $t$), $t_{1/2} = \ln 2/k$, loi d'Arrhenius pour $E_a$ (Q33–Q35).
- **Thermochimie industrielle** : $\Delta_r H^\circ$, $\Delta_r S^\circ$, $\Delta_r G^\circ(T) = \Delta_r H^\circ - T\Delta_r S^\circ$, $p_{CO_2,eq} = p^\circ e^{-\Delta_r G^\circ/RT}$, bilan de puissance d'un four continu (Q36–Q40).
- **Limites** : figures non OCRisées (figures 1 à 10, photo page 11, cas de la figure 5) → méthodes données et réponses déductibles du texte ; lectures du diagramme E–pH (1,42 V, 1,56 V, pKa ≈ 7,5) et décompte des contacts de la figure 5 à confirmer sur le sujet original.

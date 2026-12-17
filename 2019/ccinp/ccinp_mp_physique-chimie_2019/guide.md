# CCINP MP — Physique-chimie 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique Physique-Chimie, filière MP, session 2019 (mardi 30 avril, 8 h – 12 h, 4 h, calculatrices autorisées). Le sujet a pour thème « le mouton » et comporte **quatre parties totalement indépendantes et 40 questions** :

- **Partie I — La température du mouton (Q1–Q19)** : conduction thermique dans la toison (loi de Fourier, équation de la diffusion, résistance thermique, méthode de la plaque chaude gardée), modèle thermique de la brebis (diffusion à travers la laine, conducto-convection et rayonnement à la surface, évaporation d'eau), thermorégulation (équation différentielle du premier ordre, constantes de temps, situations de stress), bilan respiratoire (glucose/O₂), et effet du regroupement des brebis sur les pertes thermiques ;
- **Partie II — La vie du mouton (Q20–Q24)** : acoustique — modèle couplé tympan/oreille interne (équations croisées, résonance, rôle du frottement) ; optique — œil réduit et accommodation (conjugaison, vergence, punctum proximum/remotum) ;
- **Partie III — Lait de brebis (Q25–Q29)** : chimie analytique redox — méthode de Bertrand (Fehling, sulfate ferrique, permanganate), constante d'équilibre, lien cuivre/permanganate, acidité Dornic et hydrolyse du lactose en acide lactique ;
- **Partie IV — Hygiène des bergeries (Q30–Q40)** : chimie minérale — structure électronique du chlore, diagramme E–pH, dismutation et eau de Javel ; cinétique — décomposition de H₂O₂ (ordre 1, constante de vitesse, énergie d'activation) ; thermochimie industrielle — calcination de CaCO₃, four à chaux, pression d'équilibre de CO₂, puissance thermique, eau de chaux.

**Notions du programme mobilisées** : diffusion thermique, résistances thermiques, premier principe en système ouvert/fermé ; oscillateur mécanique couplé, régime sinusoïdal forcé, résonance ; optique géométrique (lentille mince, œil réduit) ; oxydoréduction (Nernst, constantes d'équilibre, diagramme E–pH, dosages) ; cinétique formelle (ordre 1, loi d'Arrhenius) ; thermochimie (enthalpie, entropie, enthalpie libre, équilibre gaz/solide, loi de Van't Hoff).

**Difficulté et gestion du temps** : 4 h pour 40 questions (~6 min/question en moyenne) ; beaucoup de questions sont des applications numériques directes (Q1, Q5–Q13, Q18, Q22, Q24, Q27–Q29, Q33–Q35, Q37–Q40) qui rapportent vite. **Questions abordables à ne pas manquer** : Q1–Q7 (conduction, formules courtes), Q12–Q13 (bilan de puissance), Q25 (Nernst 0,06 V), Q28 (degré Dornic), Q33–Q35 (cinétique, tableau fourni), Q37–Q38 (∆rG° = ∆rH° − T∆rS°). Les questions Q14–Q17 (équation différentielle) et Q20–Q21 (couplage) demandent plus de soin mais sont guidées par l'énoncé.

**Limite de la source** : extraction texte sans OCR ; les figures (1 à 10, photo page 11, cas de regroupement figure 5) sont des images. Pour les questions qui s'y appuient (Q11, Q17, Q19, Q23, Q31), la méthode est donnée et la réponse déductible du texte, avec la limite signalée.

## Partie I — La température du mouton

Cette partie construit un modèle thermique de la brebis : conduction dans la toison (Q1–Q7), puis modèle global à trois résistances (Q8–Q11), bilans de puissance en régime permanent (Q12–Q13), puis dynamique thermique hors zone de confort (Q14–Q17), consommation d'oxygène (Q18) et effet du regroupement (Q19). **Rappels de cours** : loi de Fourier $\vec{j_Q} = -\lambda\,\overrightarrow{\mathrm{grad}}\,T$ ; bilan d'énergie sur un volume élémentaire → équation de la diffusion $\partial T/\partial t = D\,\partial^2 T/\partial z^2$ avec $D = \lambda/(\mu c)$ ; résistance thermique $R_{th} = \Delta T/\phi$, associations série ($R = \sum R_i$) et parallèle ($1/R = \sum 1/R_i$) ; loi de Newton de la conducto-convection $\vec{j_Q} = -h(T_{ext}-T_{air})\vec{n}$ ; premier principe pour un système de capacité thermique $C$ échangeant à travers une résistance $R$ : $C\,dT/dt = P - (T - T_{ext})/R$, constante de temps $\tau = RC$.

**I.1 — Propriétés de la toison de laine**

### Q1
> [!INDICATION]
> Écrire les dimensions des deux membres de la loi de Fourier et isoler $[\lambda]$.

#### Solution
$\vec{j_Q} = -\lambda\,\overrightarrow{\mathrm{grad}}\,T$ ; $[j_Q] = \mathrm{W\cdot m^{-2}}$ (flux surfacique) et $[\mathrm{grad}\,T] = \mathrm{K\cdot m^{-1}}$, donc :

$$\boxed{[\lambda] = \mathrm{W\cdot m^{-1}\cdot K^{-1}}}$$

### Q2
> [!INDICATION]
> Le problème est unidimensionnel selon z : quelle est la direction du gradient, donc de jQ ? Quelles sont les variables du problème ?

#### Solution
$\overrightarrow{\mathrm{grad}}\,T$ est colinéaire à $\vec{e_z}$ (perpendiculaire aux grandes faces) :

$$\vec{j_Q} = j_Q(z,t)\,\vec{e_z}$$

Le vecteur densité de courant thermique ne dépend que de $z$ et de $t$.

### Q3
> [!INDICATION]
> Bilan d'énergie sur la tranche [z, z+dz] : écrire la variation d'énergie interne égale à la différence des flux entrants/sortants, puis utiliser la loi de Fourier.

> [!INDICATION]
> On reconnaît l'équation de la diffusion thermique ; identifier la diffusivité D = λ/(µc).

#### Solution
La tranche de section $S = LH$ et d'épaisseur $dz$ a pour masse $\mu S\,dz$ et pour énergie interne $U = \mu c S\,dz\,T$ (pas de source interne) :

$$\mu c S\,dz\,\frac{\partial T}{\partial t} = S\,j_Q(z,t) - S\,j_Q(z+dz,t) = -S\,\frac{\partial j_Q}{\partial z}\,dz$$

avec $j_Q = -\lambda\,\partial T/\partial z$ :

$$\boxed{\frac{\partial T}{\partial t} = \frac{\lambda}{\mu c}\,\frac{\partial^2 T}{\partial z^2}}$$

> [!METHODE]
> Bilan sur un volume élémentaire en conduction unidimensionnelle : variation d'énergie interne = flux entrant − flux sortant ; avec la loi de Fourier, on retombe toujours sur l'équation de la diffusion.

### Q4
> [!INDICATION]
> En régime stationnaire, que vaut ∂T/∂t ? En déduire le profil T(z) et le comportement de jQ.

#### Solution
En régime stationnaire, $\partial T/\partial t = 0$ donc $\partial^2 T/\partial z^2 = 0$ : le profil $T(z)$ est **affine** en $z$. Alors :

$$j_Q = -\lambda\,\frac{dT}{dz} = \mathrm{constante}$$

**Le vecteur $\vec{j_Q}$ ne dépend pas de $z$** : en l'absence de source, le flux thermique se conserve.

### Q5
> [!INDICATION]
> Profil affine entre les deux thermostats ; exprimer jQ puis la puissance ϕ = |jQ| × surface totale LH.

#### Solution
$T(0) = T_{entrée}$, $T(e) = T_{sortie}$, profil affine :

$$T(z) = T_{entrée} + (T_{sortie} - T_{entrée})\,\frac{z}{e}$$

La puissance thermique traversant le matériau (surface $S = LH$) :

$$\boxed{\phi = \frac{\lambda\,L\,H}{e}\,\bigl(T_{entrée} - T_{sortie}\bigr)}$$

### Q6
> [!INDICATION]
> Définir la résistance thermique comme le rapport ΔT/ϕ ; quelles lois d'association obtient-on par analogie électrique (même flux / même ddp) ?

#### Solution
$$\boxed{R_{th} = \frac{T_{entrée} - T_{sortie}}{\phi} = \frac{e}{\lambda\,L\,H}\quad(\mathrm{K/W})}$$

- **Série** : même flux, ddp additives → $R_{eq} = \sum_i R_i$ ;
- **parallèle** : même ddp, flux additifs → $\dfrac{1}{R_{eq}} = \sum_i \dfrac{1}{R_i}$.

> [!PIEGE]
> Ne pas oublier la surface totale dans Rth : c'est e/(λ·S), pas e/λ. L'unité K/W se contrôle aux dimensions.

### Q7
> [!INDICATION]
> En régime permanent, le flux ϕ de la plaque chaude traverse chaque échantillon identique (e, S) entre Tc et Tf : appliquer la formule de Q5 à un échantillon.

#### Solution
Chaque échantillon de laine est parcouru par le flux $\phi$ entre $T_c$ et $T_f$ :

$$\boxed{\lambda_{laine} = \frac{\phi\,e}{S\,(T_c - T_f)}}$$

**I.2 — Équilibre thermique d'une brebis (situation de confort)**

### Q8
> [!INDICATION]
> Négliger les effets de bords : seules les faces « dos » et « avant » (de surface L×H chacune, figure 4) conduisent la chaleur à travers l'épaisseur e de laine.

> [!INDICATION]
> Résistance d'une couche d'épaisseur e, de conductivité λ, de surface totale 2LH.

#### Solution
$$\boxed{R_{diff} = \frac{e}{\lambda_{laine}\cdot 2\,L\,H}}$$

Avec $2LH = 2\times1\times0{,}30 = 0{,}60$ m² et $\lambda\cdot2LH = 0{,}040\times0{,}60 = 0{,}024$ W/K :

$$R_{diff}(e_M = 10\ \mathrm{cm}) \approx \frac{0{,}10}{0{,}024} \approx 4{,}2\ \mathrm{K/W}$$

$$R_{diff}(e_m = 0{,}5\ \mathrm{cm}) \approx \frac{0{,}005}{0{,}024} \approx 0{,}21\ \mathrm{K/W}$$

La toison non tondue isole environ 20 fois plus que la toison tondue.

### Q9
> [!INDICATION]
> Loi de Newton : flux sortant Φ = h·A·(Text − Tair) avec A = 2LH ; identifier la résistance 1/(hA).

#### Solution
$$\boxed{R_{cc} = \frac{1}{h\cdot 2\,L\,H} = \frac{1}{4{,}0\times0{,}60} \approx 0{,}42\ \mathrm{K/W}}$$

### Q10
> [!INDICATION]
> Même démarche avec Pr = K·A·(Text − Tair), A = 2LH.

#### Solution
$$\boxed{R_r = \frac{1}{K\cdot 2\,L\,H} = \frac{1}{5{,}0\times0{,}60} \approx 0{,}33\ \mathrm{K/W}}$$

### Q11
> [!INDICATION]
> Schéma : de Tint à Tair, Rdiff est en série avec l'association de Rcc et Rr, qui ont la même tension (Text − Tair) à leurs bornes → parallèle.

> [!INDICATION]
> Calculer d'abord le parallèle 1/((h+K)·2LH), puis ajouter Rdiff pour eM et pour em.

#### Solution
```
Tint ──[ Rdiff ]──●──[ Rcc ]── Tair
                  │
                 [ Rr ]
                  │
                 Tair
```

$R_{cc}\,\|\,R_r = \dfrac{1}{(h+K)\,2LH} = \dfrac{1}{9{,}0\times0{,}60} = 0{,}185$ K/W.

- Non tondue : $R_1 = 4{,}17 + 0{,}185$ :

$$\boxed{R_1 \approx 4{,}35\ \mathrm{K/W}}$$

- Tondue : $R_2 = 0{,}208 + 0{,}185$ :

$$\boxed{R_2 \approx 0{,}39\ \mathrm{K/W}}$$

> [!PIEGE]
> Rcc et Rr ne sont pas en série avec Rdiff séparément : elles partagent la même surface extérieure, donc la même différence de température Text − Tair → parallèle, puis série avec Rdiff.

### Q12
> [!INDICATION]
> En régime permanent à Tint = θeq, écrire le bilan de puissance : métabolisme = pertes par les résistances + perte par évaporation respiratoire ṁ·ΔHvap.

> [!INDICATION]
> Convertir ṁ = 5,8×10⁻⁶ g/s en kg/s ; ΔHvap = 2500 kJ/kg = 2,5×10⁶ J/kg.

#### Solution
$$p_{m0} = \frac{\theta_{eq} - T_0}{R_1} + \dot{m}\,\Delta H^\circ_{vap}$$

Numériquement : $\dfrac{39-5}{4{,}352} = 7{,}81$ W et $\dot{m}\Delta H^\circ_{vap} = 5{,}8\times10^{-9}\times2{,}5\times10^{6} = 1{,}45\times10^{-2}$ W :

$$\boxed{p_{m0} \approx 7{,}8\ \mathrm{W}}$$

> [!METHODE]
> Bilan de puissance en régime permanent : toute la puissance produite (métabolisme) est évacuée (pertes thermiques + évaporation). L'évaporation respiratoire est ici négligeable devant les pertes thermiques (~0,2 %).

### Q13
> [!INDICATION]
> Même bilan avec R2 ; attention à la sudation cutanée : elle n'intervient que si Tair > 5,1 °C — ici Tair = 5 °C, donc seule l'évaporation respiratoire ṁ.

#### Solution
$$p_m = \frac{39-5}{R_2} + \dot{m}\,\Delta H^\circ_{vap} = \frac{34}{0{,}3935} + 0{,}0145 \approx 86{,}4\ \mathrm{W}$$

$$\boxed{p_m \approx 86\ \mathrm{W}}$$

La brebis tondue doit multiplier par ~11 sa production de chaleur à 5 °C — d'où la nécessité de protéger du froid les animaux tondus (document).

> [!PIEGE]
> Le seuil de 5,1 °C pour la sudation cutanée (2ṁ) est à comparer à Tair = 5 °C : pas de sudation supplémentaire ici. Le relire dans l'énoncé évite d'ajouter 2ṁ·ΔHvap à tort.

### Q14
> [!INDICATION]
> a) Appliquer le premier principe à la brebis (capacité C = µcLH², toison négligée) : C·dT/dt = pm − (T−Tair)/R1 − ṁ∆Hvap. Soustraire l'équation d'équilibre de confort (Q12) pour faire apparaître pm − pm0.

> [!INDICATION]
> b) Équation linéaire du premier ordre : solution = valeur asymptotique + exponentielle ; utiliser T(0) = θeq.

> [!INDICATION]
> c) C = 1000×4200×1×0,3² = 3,78×10⁵ J/K ; τ1 = C·R1. Pour pm = pm0 : T1 − Tair = θeq − T0.

#### Solution
**a)** $C\,\dfrac{dT}{dt} = p_m - \dfrac{T - T_{air}}{R_1} - \dot{m}\,\Delta H^\circ_{vap}$ avec $C = \mu c L H^2$. En soustrayant $p_{m0} = \dfrac{\theta_{eq}-T_0}{R_1} + \dot{m}\Delta H^\circ_{vap}$ :

$$\boxed{\tau_1 = \mu\,c\,L\,H^2\,R_1}$$

$$\boxed{T_1 - T_{air} = (\theta_{eq} - T_0) + R_1\,(p_m - p_{m0})}$$

et l'équation prend la forme annoncée $\dfrac{dT}{dt} + \dfrac{1}{\tau_1}(T - T_{air}) = \dfrac{1}{\tau_1}(T_1 - T_{air})$.

**b)** Avec $T(0) = \theta_{eq}$ :

$$\boxed{T(t) = T_1 + (\theta_{eq} - T_1)\,e^{-t/\tau_1}}$$

**c)** $\tau_1 = 3{,}78\times10^{5}\times4{,}352 \approx 1{,}6\times10^{6}$ s :

$$\boxed{\tau_1 \approx 1{,}6\times10^{6}\ \mathrm{s}\ \approx 19\ \mathrm{jours}}$$

Pour $p_m = p_{m0}$ et $T_{air} = 17$ °C : $T_1 = 17 + 34$ :

$$\boxed{T_1 = 51\ \mathrm{°C}}$$

La brebis dériverait vers 51 °C (zone de danger au-delà de 40 °C) avec une constante de temps de ~19 jours : évolution très lente.

### Q15
> [!INDICATION]
> Régime permanent à θeq = 39 °C : pm = (θeq − Tair)/R1 + ṁ∆Hvap. Exprimer pm − pm0 = (T0 − Tair)/R1 et évaluer aux deux bornes −8 °C et +15 °C.

#### Solution
$$p_m = p_{m0} + \frac{T_0 - T_{air}}{R_1}$$

- $T_{air} = -8$ °C : $p_m \approx 7{,}83 + \dfrac{13}{4{,}352} \approx 10{,}8$ W ;
- $T_{air} = +15$ °C : $p_m \approx 7{,}83 - \dfrac{10}{4{,}352} \approx 5{,}5$ W.

$$\boxed{5{,}5\ \mathrm{W} \lesssim p_m \lesssim 10{,}8\ \mathrm{W}}$$

La brebis module son métabolisme d'environ ±3 W autour de pm0 pour rester à 39 °C entre −8 °C et +15 °C.

### Q16
> [!INDICATION]
> Même bilan avec R2 et une évaporation totale 3ṁ (respiratoire + cutanée 2ṁ, car Tair > 5,1 °C). Poser τ2 = µcLH²R2.

> [!INDICATION]
> τ2/τ1 = R2/R1 (la capacité thermique est la même). Pour la température max : rester à θeq = 39 °C avec la puissance minimale de Q15.

#### Solution
$C\,\dfrac{dT}{dt} = p_m - \dfrac{T-T_{air}}{R_2} - 3\dot{m}\Delta H^\circ_{vap}$, d'où :

$$\boxed{\tau_2 = \mu\,c\,L\,H^2\,R_2}\qquad \boxed{T_2 - T_{air} = R_2\,(p_m - 3\dot{m}\,\Delta H^\circ_{vap})}$$

$$\boxed{\frac{\tau_2}{\tau_1} = \frac{R_2}{R_1} \approx \frac{0{,}3935}{4{,}352} \approx 0{,}090}$$

**Commentaire** : constante de temps ~11 fois plus petite pour la brebis tondue — elle répond beaucoup plus vite aux variations de température extérieure.

Adaptation à la chaleur : $p_m = \dfrac{39 - T_{air}}{R_2} + 3\dot{m}\Delta H^\circ_{vap}$. Avec $p_m = 5{,}5$ W (borne basse de Q15) et $3\dot{m}\Delta H^\circ_{vap} = 0{,}044$ W :

$$\frac{39 - T_{air}}{0{,}3935} = 5{,}5 - 0{,}044 \Rightarrow 39 - T_{air} \approx 2{,}2\ \mathrm{K}$$

$$\boxed{T_{air,\max} \approx 37\ \mathrm{°C}}$$

### Q17
> [!INDICATION]
> Analogie électrique : nœud à la température T, résistance R vers la source Tair, capacité Cth = µcLH² vers la masse, générateur de courant pm − pertes par évaporation. τ = RC, T∞ = Tair + R×(courant injecté).

> [!INDICATION]
> Tracer des exponentielles : situation (1) T1 = 51 °C (montée de 39 vers 51, τ1) ; situation (2) T2 = 25 + 2,6 = 27,6 °C (descente de 39 vers 27,6, τ2).

#### Solution
```
         R1 (ou R2)
  ●─────/\/\/────●──── source de tension Tair
  T              │
                ─┴─  C_th = µ c L H²
                ─┬─
  ↑ générateur de courant : pm − ṁ·ΔHvap  (situation 1)
```

avec $T_1 = T_{air} + R_1(p_m - \dot{m}\Delta H^\circ_{vap})$, $\tau_1 = R_1C_{th}$ ; $T_2 = T_{air} + R_2(p_m - 3\dot{m}\Delta H^\circ_{vap})$, $\tau_2 = R_2C_{th}$. Valeurs : $C_{th} = 3{,}78\times10^{5}$ J/K, $\tau_1 \approx 1{,}6\times10^{6}$ s, $\tau_2 \approx 1{,}5\times10^{5}$ s.

- Situation (1), $p_m = p_{m0}$, $T_{air} = 17$ °C : $T(t) = 51 - 12\,e^{-t/\tau_1}$ — exponentielle **croissante** de 39 °C vers 51 °C (très lente, $\tau_1 \approx 19$ j) ;
- Situation (2), $T_{air} = 25$ °C, $T_2 - T_{air} = 2{,}6$ °C : $T_2 = 27{,}6$ °C, $T(t) = 27{,}6 + 11{,}4\,e^{-t/\tau_2}$ — exponentielle **décroissante** de 39 °C vers 27,6 °C ($\tau_2 \approx 1{,}7$ j).

### Q18
> [!INDICATION]
> Équilibrer la combustion du glucose. Énergie par mole de O2 = |∆rH°|/6. Un litre de O2 à 5 °C, 1 bar : n = PV/RT.

> [!INDICATION]
> Énergie par minute en situation de confort = pm0 × 60 (Q12) ; en déduire le volume de O2 par minute.

#### Solution
$$\boxed{\mathrm{C_6H_{12}O_6 + 6\,O_2 \rightarrow 6\,CO_2 + 6\,H_2O}}$$

$\Delta_r H^\circ = -2800$ kJ/mol de glucose, soit $466{,}7$ kJ/mol de O₂. À 5 °C (278 K), 1 bar : $n = \dfrac{10^{5}\times10^{-3}}{8{,}31\times278} \approx 0{,}0433$ mol/L :

$$\boxed{E_{/L} \approx 466{,}7\times10^{3}\times0{,}0433 \approx 20\ \mathrm{kJ/L\ d'O_2}}$$

Avec $p_{m0} \approx 7{,}8$ W : 470 J/min à fournir, donc :

$$\boxed{V_{O_2} \approx \frac{470}{20{,}2\times10^{3}} \approx 23\ \mathrm{mL/min}}$$

### Q19
> [!INDICATION]
> Surface d'une brebis isolée : 4LH + 2H² = 2H²(2X+1) avec X = L/H = 3,3. Chaque contact masque deux faces ; compter les contacts dans chaque cas (figure 5).

> [!INDICATION]
> La conductance thermique globale est proportionnelle à la surface exposée ; la diminution relative de surface = diminution relative du métabolisme nécessaire. Quelles positions sont les plus abritées ?

#### Solution
Six brebis isolées : $S_0 = 6\times2H^2(2X+1) = 91{,}2\,H^2$. (Figure 5 en image : décompte sur les arrangements usuels, à confirmer sur le sujet original.)

| Cas | surfaces masquées | $S$ (en $H^2$) | diminution |
|---|---|---|---|
| 1 (file, contacts $H^2$) | $10H^2$ | $81{,}2$ | ≈ 11 % |
| 1′ (côte à côte, contacts $LH$) | $10X H^2 = 33H^2$ | $58{,}2$ | ≈ 36 % |
| 2 (2 rangées de 3) | $2(4H^2+3LH) = 27{,}8H^2$ | $63{,}4$ | ≈ 30 % |
| 2′ (3 rangées de 2) | $2(3H^2+4LH) = 32{,}4H^2$ | $58{,}8$ | ≈ 36 % |

**Plus faible conductance : cas 1′** — les six brebis alignées côte à côte (grandes faces $L\times H$ en contact) : c'est la configuration optimale. Le métabolisme nécessaire au maintien de $T_{int}$ diminue alors d'environ **36 %** en moyenne par rapport aux brebis isolées. Dans les cas 2 et 2′, les brebis du centre sont plus abritées que celles des bords : **oui, il y a intérêt à permuter les places de temps en temps** ; en cas 1′, toutes les places sont équivalentes.

> [!METHODE]
> « Se serrer les uns contre les autres » = masquer des surfaces d'échange : la perte thermique à Tint fixée est proportionnelle à la surface en contact avec l'air, donc le gain relatif de métabolisme égale la diminution relative de surface.

#### Compléments de cours — Partie I (thermique du vivant)

**Conduction thermique.** Loi de Fourier $\vec{j_Q} = -\lambda\overrightarrow{\mathrm{grad}}\,T$ ; équation de la diffusion $\partial T/\partial t = D\,\partial^2T/\partial z^2$ avec $D = \lambda/(\mu c)$ (Q3). En régime permanent unidimensionnel, le profil est affine et le flux se conserve (Q4–Q5). Résistance thermique $R_{th} = e/(\lambda S)$ en K/W (Q6) ; associations comme en électricité.

**Conducto-convection et rayonnement linéarisé.** Loi de Newton : flux surfacique $h(T_{ext}-T_{air})$ ; rayonnement : $K(T_{ext}-T_{air})$ (Q9–Q10). Les deux phénomènes donnent des résistances de surface $1/(hA)$ et $1/(KA)$, en parallèle entre la surface extérieure et l'air (Q11).

**Premier principe et constante de temps.** Pour une masse de capacité $C$ échangeant par une résistance $R$ et recevant une puissance $P$ : $C\,dT/dt = P - (T-T_{ext})/R$ ; solution exponentielle de constante de temps $\tau = RC$ et de valeur asymptotique $T_{ext} + RP$ (Q14, Q16–Q17). Ici $C = \mu c L H^2 = 3{,}78\times10^5$ J/K, d'où $\tau_1 \approx 19$ jours (brebis non tondue) et $\tau_2 \approx 1{,}7$ jour (brebis tondue).

**Pertes par évaporation.** Puissance $\dot{m}\,\Delta H^\circ_{vap}$ (Q12–Q13, Q16) ; la sudation cutanée (2ṁ) n'intervient qu'au-delà de 5,1 °C pour la brebis tondue.

## Partie II — La vie du mouton

Cette partie couple mécanique et acoustique (tympan et oreille interne, Q20–Q22) puis passe à l'optique de l'œil réduit (Q23–Q24). **Rappels de cours** : PFD sur chaque membrane avec force de surpression $p = (\gamma P_0/V_0)(sx - s'x')$ (transformation adiabatique de l'air de la cavité, gaz parfait) ; en régime harmonique $e^{-i\omega t}$, dériver = multiplier par $-i\omega$ ; résonance d'un oscillateur forcé : amplitude maximale à la pulsation propre, limitée par le frottement ; optique de Gauss : $\dfrac{1}{OA'} - \dfrac{1}{OA} = \dfrac{1}{f}$, vergence $V = 1/f$ en dioptries, pouvoir d'accommodation $= V_{max} - V_{repos}$.

**II.1 — Ouïe**

### Q20
> [!INDICATION]
> Faire le bilan des forces sur chaque membrane (frottement, rappel, surpression, excitation N(t) pour le tympan) et appliquer le PFD selon ex.

> [!INDICATION]
> Remplacer p par (γP0/V0)(sx − s'x') ; faire apparaître les termes de couplage en ss'.

#### Solution
PFD sur le tympan et sur la membrane interne, avec $p = \dfrac{\gamma P_0}{V_0}(s\,x - s'\,x')$ :

$$m\,\ddot{x} + \alpha\,\dot{x} + k\,x + s\,p = N(t)$$

$$m'\,\ddot{x}' + \alpha'\,\dot{x}' + k'\,x' - s'\,p = 0$$

soit les équations croisées :

$$m\,\ddot{x} + \alpha\,\dot{x} + \left(k + \frac{\gamma P_0 s^2}{V_0}\right)x - \frac{\gamma P_0 s s'}{V_0}\,x' = N(t)$$

$$m'\,\ddot{x}' + \alpha'\,\dot{x}' + \left(k' + \frac{\gamma P_0 s'^2}{V_0}\right)x' - \frac{\gamma P_0 s s'}{V_0}\,x = 0$$

### Q21
> [!INDICATION]
> Passer en complexes (N = N0 e^{−iωt}, x = X0 e^{−iωt}, x' = X'0 e^{−iωt}), négliger les frottements, et isoler X'0/X0 à partir de la seconde équation de Q20.

> [!INDICATION]
> Le dénominateur s'annule à une pulsation : c'est la résonance. Quel rôle joue le frottement sur le pic ?

#### Solution
La seconde équation donne, avec $\Omega_c^2 = \dfrac{\gamma P_0 s s'}{m'V_0}$, $\Omega_0'^2 = \dfrac{\gamma P_0 s'^2}{m'V_0}$, $\omega_0'^2 = \dfrac{k'}{m'}$ :

$$\boxed{q = \frac{X'_0}{X_0} = \frac{\Omega_c^2}{\omega_0'^2 + \Omega_0'^2 - \omega^2}}$$

**Résonance** sans frottement à :

$$\boxed{\omega_r = \sqrt{\omega_0'^2 + \Omega_0'^2}}$$

où $|q|$ diverge. Le **frottement limite l'amplitude du pic** de résonance (amplitude finie) et décale légèrement la pulsation de résonance. Allure de $|q|(\omega)$ : départ à $q(0) = \Omega_c^2/(\omega_0'^2+\Omega_0'^2)$, croissance, pic aigu à $\omega_r$, puis décroissance en $\sim\Omega_c^2/\omega^2$ vers 0.

> [!METHODE]
> Oscillateurs couplés : écrire les équations, passer en complexe, éliminer la variable intermédiaire → fonction de transfert ; la résonance est l'annulation du dénominateur, le frottement en borne l'amplitude.

### Q22
> [!INDICATION]
> ω'0² = k'/m'. La résonance mesurée fr = 4,5 kHz donne ωr ; en déduire Ω'0² = ωr² − ω'0², puis V0 = γP0 s'²/(m'Ω'0²).

> [!INDICATION]
> Ultrasons = fréquences > 20 kHz (limite de l'audition humaine).

#### Solution
$\omega_0'^2 = \dfrac{3500}{15\times10^{-6}} = 2{,}33\times10^{8}$ s⁻² ; $\omega_r = 2\pi\times4500 = 2{,}83\times10^{4}$ rad/s, d'où $\Omega_0'^2 = \omega_r^2 - \omega_0'^2 = 5{,}66\times10^{8}$ s⁻². Avec $s' = 6\times10^{-6}$ m², $P_0 = 10^5$ Pa, $\gamma = 1{,}4$ :

$$V_0 = \frac{1{,}4\times10^{5}\times(6\times10^{-6})^2}{15\times10^{-6}\times5{,}66\times10^{8}} \approx 5{,}9\times10^{-10}\ \mathrm{m^3}$$

$$\boxed{V_0 \approx 0{,}6\ \mathrm{mm^3}}$$

Le mouton entend des ultrasons (fr > 20 kHz) inaudibles pour l'homme : son spectre audible s'étend au-delà de la limite supérieure de l'audition humaine (~20 kHz).

**II.2 — Vue**

### Q23
> [!INDICATION]
> Croquis : yeux latéraux → deux champs monoculaires larges qui se recouvrent peu à l'avant (champ total 300–350°, vision arrière incluse). Conséquence : le berger se place derrière le troupeau et profite de la peur des ombres / attirance pour la lumière.

#### Solution
Les yeux placés sur les côtés de la tête donnent deux champs monoculaires très larges, peu recouvrants à l'avant (cône binoculaire de 25–50° seulement) : champ total ≈ 300–350°, incluant l'arrière — le mouton voit derrière lui en broutant (tête baissée). Le berger conduit donc le troupeau en se plaçant **derrière** les brebis (dans leur champ de vision arrière) pour les pousser vers l'avant, et les fait passer des zones d'ombre (qu'elles fuient) vers les zones éclairées. (La photo page 11 est une image non OCRisée ; l'interprétation repose sur les propriétés énoncées dans le texte.)

### Q24
> [!INDICATION]
> Conjugaison avec OA' = d et OA = −|OA| : 1/f = 1/d + 1/|OA|. Sans accommodation, l'œil est réglé sur le PR ; avec accommodation max, sur le PP.

> [!INDICATION]
> Pouvoir d'accommodation = différence des vergences V = 1/f. Comparer avec l'œil humain (d = 15 mm, PR = ∞, PP = 15 cm).

#### Solution
- Mouton sans accommodation (PR = 2 m) : $\dfrac{1}{f_1} = \dfrac{1}{0{,}025} + \dfrac{1}{2} = 40{,}5$ m⁻¹ → $f_1 \approx 24{,}7$ mm, $V_1 = 40{,}5\ \delta$ ;
- accommodation max (PP = 5 cm) : $\dfrac{1}{f_2} = 40 + 20 = 60$ m⁻¹ → $f_2 \approx 16{,}7$ mm, $V_2 = 60\ \delta$ ;

$$\boxed{A_{mouton} = V_2 - V_1 \approx 19{,}5\ \delta}$$

Homme : $V_{repos} = \dfrac{1}{0{,}015} = 66{,}7\ \delta$, $V_{max} = 66{,}7 + \dfrac{1}{0{,}15} = 73{,}3\ \delta$ → $A_{homme} \approx 6{,}7\ \delta$. Le mouton accommode ~3 fois plus (PP = 5 cm très proche) mais voit mal au-delà de 2 m.

> [!PIEGE]
> Dans la formule de conjugaison donnée (mesures algébriques), l'objet réel a OA < 0 : 1/f = 1/OA' − 1/OA = 1/d + 1/|OA|. Oublier le signe de OA fait perdre le terme 1/|OA|.

#### Compléments de cours — Partie II (acoustique et optique de l'œil)

**Oreille modèle à deux membranes.** La surpression dans la cavité d'air (transformation adiabatique, γ = 1,4, gaz parfait) vaut $p = (\gamma P_0/V_0)(sx - s'x')$ : elle couple les deux déplacements (Q20). En harmonique, le rapport des amplitudes est une fonction de transfert du type $q = \Omega_c^2/(\omega_0'^2+\Omega_0'^2-\omega^2)$ (Q21) ; la résonance a lieu à $\omega_r = \sqrt{\omega_0'^2+\Omega_0'^2}$ et le frottement en limite l'amplitude. Le volume de cavité se déduit de la fréquence de résonance mesurée (Q22) : $V_0 = \gamma P_0 s'^2/(m'(\omega_r^2-\omega_0'^2)) \approx 0{,}6$ mm³.

**Œil réduit.** Lentille mince (cristallin) + écran fixe (rétine) à la distance $d$ : $\dfrac{1}{OA'} - \dfrac{1}{OA} = \dfrac{1}{f}$ avec $OA' = d$. L'accommodation fait varier la distance focale entre $f_{repos}$ (réglage sur le PR) et $f_{max}$ (réglage sur le PP) ; le pouvoir d'accommodation est la différence des vergences $V = 1/f$ (Q24) : ≈ 19,5 δ pour le mouton (d = 25 mm, PP = 5 cm, PR = 2 m) contre ≈ 6,7 δ pour l'homme (d = 15 mm, PP = 15 cm, PR = ∞).

## Partie III — La composition et les qualités du lait de brebis

Cette partie est de la chimie analytique redox appliquée au dosage du lactose (méthode de Bertrand, Q25–Q27) puis à l'acidité du lait (degrés Dornic, Q28–Q29). **Rappels de cours** : demi-équations redox en milieu acide (MnO₄⁻/Mn²⁺ : 5 e⁻, 8 H⁺ ; Fe³⁺/Fe²⁺ : 1 e⁻) ; à l'équivalence d'un dosage, $n_{ox}/\nu_{ox} = n_{red}/\nu_{red}$ ; constante d'équilibre d'une réaction redox : $\log K = n\,\Delta E^\circ/0{,}06$ à 298 K avec $n$ = nombre d'électrons échangés pour l'équation écrite ; acide lactique AH (pKa = 3,9) formé par hydrolyse du lactose : 1 lactose → 4 AH ; 1 °Dornic = 0,1 g/L d'acide lactique.

### Q25
> [!INDICATION]
> Étape 2 : Cu2O est oxydé par Fe3+ en Cu2+ (et Fe3+ réduit en Fe2+) en milieu acide — équilibrer en milieu acide. Étape 3 : MnO4− oxyde Fe2+ en Fe3+.

> [!INDICATION]
> Constante de l'étape 3 pour 1 mole de MnO4− : 5 électrons échangés ; log K = 5(E°(MnO4−/Mn2+) − E°(Fe3+/Fe2+))/0,06.

#### Solution
**Étape 2** :

$$\mathrm{Cu_2O + 2\,Fe^{3+} + 2\,H^+ \rightarrow 2\,Cu^{2+} + 2\,Fe^{2+} + H_2O}$$

**Étape 3** :

$$\mathrm{MnO_4^- + 5\,Fe^{2+} + 8\,H^+ \rightarrow Mn^{2+} + 5\,Fe^{3+} + 4\,H_2O}$$

$$\log K_3 = \frac{5\times(1{,}51 - 0{,}77)}{0{,}06} = 61{,}7$$

$$\boxed{K_3 \approx 5\times10^{61}}$$

La réaction est quasi-totale : le virage rose du permanganate est net.

### Q26
> [!INDICATION]
> Chaque « pourquoi » renvoie à une exigence du protocole : excès de réactif, stabilité du titrant, oxydation parasite de Cu(I), virage de fin de dosage.

#### Solution
- **Liquide bleu surnageant** : il garantit que Cu²⁺ est en excès (le lactose est le réactif limitant) et que l'oxydation est complète ;
- **permanganate à la dernière minute** : MnO₄⁻ en solution aqueuse se décompose lentement (lumière, traces organiques) — sa concentration doit être fraîche ;
- **isoler Cu₂O sans le sécher** : à l'air, Cu(I) se ré-oxyde en Cu(II), ce qui fausserait le dosage ; on l'oxyde immédiatement par Fe³⁺ en milieu acide ;
- **teinte rose** : à l'équivalence, la goutte de MnO₄⁻ en excès colore la solution (violet rosé) — virage propre du titrant.

### Q27
> [!INDICATION]
> Chaînage des quantités : étape 2 donne n(Fe2+) = n(Cu) ; étape 3 donne n(MnO4−) = n(Fe2+)/5. À l'équivalence : C·V = n(Cu)/5.

> [!INDICATION]
> Lait à 48 g/L : 5 mL de lactosérum → 240 mg de lactose → table de Bertrand : 67 mg de Cu.

#### Solution
$$V = \frac{m_{Cu}}{5\,M_{Cu}\,C} = \frac{m_{Cu}}{6{,}35}$$

Avec $m_{Cu} = 0{,}067$ g (240 mg de lactose dans la prise d'essai de 5 mL à 48 g/L) :

$$\boxed{V \approx \frac{0{,}067}{6{,}35}\ \mathrm{L} \approx 10{,}6\ \mathrm{mL}}$$

> [!METHODE]
> Dosage en retour (back-titration) : on fait réagir un excès de Cu²⁺, on oxyde le Cu₂O formé par Fe³⁺, et on dose les Fe²⁺ formés — le chaînage n(Fe²⁺) = n(Cu) puis n(MnO₄⁻) = n(Fe²⁺)/5 relie directement la masse de cuivre au volume de titrant.

### Q28
> [!INDICATION]
> AH + HO⁻ → A⁻ + H₂O ; à l'équivalence n(AH) = C·V dans les 10 mL dosés. Convertir en g/L (M = 90 g/mol) puis en °Dornic (1 °D = 0,1 g/L).

> [!INDICATION]
> Pourquoi « soude Dornic » ? Vérifier que 1 mL de cette soude à 1/9 mol/L correspond à 0,1 g/L d'acide lactique dans 10 mL de lait, soit 1 °D.

#### Solution
$n(\mathrm{AH}) = 0{,}111\times2{,}1\times10^{-3} = 2{,}33\times10^{-4}$ mol dans 10 mL → $[\mathrm{AH}] = 0{,}0233$ mol/L → 2,10 g/L :

$$\boxed{\text{Acidité} \approx 21\ \mathrm{°Dornic}}$$

21 > 18 : **le lait n'est pas frais**. La soude à 1/9 mol/L est dite « Dornic » car 1 mL neutralise 0,010 g d'acide lactique dans 10 mL de lait, soit 0,1 g/L = 1 °D : le volume en mL = le degré Dornic.

### Q29
> [!INDICATION]
> 21 °D = 2,1 g/L de AH. Bilan lactose + H2O → 4 AH : 342 g lactose → 360 g AH. Masse de lactose hydrolysée = 2,1×342/360.

> [!INDICATION]
> Si le lait de Q28 (48 g/L de lactose) hydrolyse tout son lactose à l'air libre : AH max = 48×360/342 g/L, puis diviser par 0,1 pour les °D.

#### Solution
$$m_{lactose} = 2{,}1\times\frac{342}{360} \approx 2{,}0\ \mathrm{g/L}$$

$$\boxed{D_{max} = \frac{48\times360/342}{0{,}1} \approx 505\ \mathrm{°Dornic}}$$

#### Compléments de cours — Partie III (dosages redox et acidité du lait)

**Méthode de Bertrand.** Le lactose (RCHO) réduit Cu²⁺ (liqueur de Fehling, milieu basique) en Cu₂O rouge brique ; après élimination de Cu²⁺ excédentaire, Cu₂O est oxydé par Fe³⁺ (milieu acide) en Cu²⁺ avec formation de Fe²⁺ ; les Fe²⁺ sont dosés par MnO₄⁻ (Q25). Chaînage : $n(\mathrm{Fe^{2+}}) = n(\mathrm{Cu})$ et $n(\mathrm{MnO_4^-}) = n(\mathrm{Fe^{2+}})/5 = n(\mathrm{Cu})/5$, d'où $V = m_{Cu}/(5 M_{Cu} C)$ (Q27). Comme l'étape 1 n'est pas stœchiométrique, on passe par les **tables de Bertrand** (masse de lactose ↔ masse de cuivre), construites expérimentalement pour le protocole.

**Nernst et constantes d'équilibre redox.** À 298 K, $E = E^\circ + \dfrac{0{,}06}{n}\log\dfrac{[\mathrm{ox}]}{[\mathrm{red}]}$ ; à l'équilibre d'une réaction redox écrite avec $n$ électrons : $\log K = n\,\Delta E^\circ/0{,}06$ (Q25 : K₃ ≈ 5×10⁶¹).

**Degré Dornic.** 1 °D = 0,1 g/L d'acide lactique AH (pKa = 3,9). Hydrolyse du lactose : $\mathrm{C_{12}H_{22}O_{11} + H_2O \rightarrow 4\,C_3H_6O_3}$ (342 g → 4×90 g). La soude « Dornic » (1/9 mol/L) est ajustée pour que 1 mL = 1 °D sur une prise de 10 mL (Q28) ; un lait frais a D ≤ 18 °D.

## Partie IV — Bien-être animal. Hygiène et entretien des bergeries

Cette partie enchaîne chimie minérale du chlore (Q30–Q32), cinétique de décomposition de H₂O₂ (Q33–Q35) et thermochimie du four à chaux (Q36–Q40). **Rappels de cours** : structure électronique, degrés d'oxydation ; diagramme E–pH (frontières verticales = pKa, horizontales = E° indépendant du pH, obliques = couple avec H⁺) ; dismutation et constante d'équilibre redox ; cinétique formelle (ordre 1 : ln[A] linéaire en t, t½ = ln2/k ; Arrhenius : ln k = ln A − Ea/RT) ; thermochimie : ∆rG°(T) = ∆rH° − T∆rS°, condition d'équilibre ∆rG = ∆rG° + RT ln Q = 0, loi de Van't Hoff.

**IV.1 — Fabrication de l'eau de Javel**

### Q30
> [!INDICATION]
> Z = 17 : remplir les niveaux jusqu'à 3p. L'ion chlorure a gagné un électron. Degré d'oxydation = charge formelle par atome dans l'espèce.

#### Solution
- Cl : $1s^2\,2s^2\,2p^6\,3s^2\,3p^5$ ;
- Cl⁻ : $1s^2\,2s^2\,2p^6\,3s^2\,3p^6$ ;
- d.o. : Cl₂ = 0 ; Cl⁻ = −I ; ClO⁻ = +I ; HClO = +I.

### Q31
> [!INDICATION]
> Sur le diagramme E–pH à C = 0,1 mol/L : ordonner les espèces par d.o. décroissant du chlore (Cl2 en haut à gauche, puis HClO, ClO−, Cl− en bas à droite). La frontière verticale HClO/ClO− donne le pKa ; les valeurs 1,56 V (à pH = 0) et 1,42 V (droite horizontale) sont les E° demandés.

#### Solution
**A = Cl₂(aq)**, **B = HClO**, **C = ClO⁻**, **D = Cl⁻** (figure 10 en image ; les niveaux 1,42 V et 1,56 V sont les seuls lisibles dans l'extraction texte). Frontière verticale à pH = pKa :

$$\boxed{K_a(\mathrm{HClO/ClO^-}) \approx 10^{-7{,}5} \approx 3\times10^{-8}}$$

$$\boxed{E^\circ(\mathrm{HClO/Cl_2}) = 1{,}56\ \mathrm{V}}\qquad \boxed{E^\circ(\mathrm{Cl_2/Cl^-}) = 1{,}42\ \mathrm{V}}$$

### Q32
> [!INDICATION]
> Dismutation : Cl2 réagit avec l'eau (même espèce oxydée et réduite). Constante pour 1 mole de Cl2 : 2 électrons échangés, log K = 2(E°(Cl2/Cl−) − E°(HClO/Cl2))/0,06.

> [!INDICATION]
> Action de la soude : OH− consomme H+ et HClO, déplaçant l'équilibre — écrire la réaction bilan avec NaOH.

#### Solution
$$\mathrm{Cl_2 + H_2O \rightleftharpoons HClO + H^+ + Cl^-}$$

$$\log K = \frac{2\times(1{,}42-1{,}56)}{0{,}06} = -4{,}7$$

$$\boxed{K \approx 2\times10^{-5}}$$

En milieu basique la dismutation devient totale ; réaction bilan de l'eau de Javel (mélange équimolaire NaCl + NaClO) :

$$\boxed{\mathrm{Cl_2 + 2\,NaOH \rightarrow NaCl + NaClO + H_2O}}$$

**IV.2 — Action oxydante de l'eau oxygénée**

### Q33
> [!INDICATION]
> Écrire la réaction de dosage de H2O2 par MnO4− en milieu acide (pH 0) : 2 MnO4− + 5 H2O2 + 6 H+ → … ; à l'équivalence sur le prélèvement V : 5·C1·V1 = 2·[H2O2]·V.

> [!INDICATION]
> Ordre 1 : ln[H2O2] = ln C0 − kt, donc ln V1 linéaire en t. Vérifier l'alignement sur le tableau.

#### Solution
$5\,C_1 V_1 = 2\,[\mathrm{H_2O_2}]\,V$ à l'équivalence, donc :

$$[\mathrm{H_2O_2}] = \frac{5\,C_1}{2V}\,V_1$$

**$[\mathrm{H_2O_2}]$ est proportionnelle à $V_1$.** Hypothèse d'ordre 1 : $\ln V_1 = \ln V_1(0) - kt$. Les $\ln V_1$ (2,510 ; 2,128 ; 1,808 ; 1,411 ; 1,065 ; 0,693) sont alignés en $t$ (pente ≈ −2,0×10⁻³ s⁻¹ constante par intervalles de 180 s) : **ordre 1 confirmé**.

### Q34
> [!INDICATION]
> Pente de la droite ln V1 = f(t) : −k. Temps de demi-réaction d'ordre 1 : t½ = ln2/k.

#### Solution
$$\boxed{k(298\ \mathrm{K}) \approx 2{,}0\times10^{-3}\ \mathrm{s^{-1}}}$$

$$\boxed{t_{1/2} = \frac{\ln2}{k} \approx 345\ \mathrm{s} \approx 5{,}7\ \mathrm{min}}$$

### Q35
> [!INDICATION]
> Loi d'Arrhenius : ln(k2/k1) = (Ea/R)(1/T1 − 1/T2) avec k2/k1 = 5, T1 = 298 K, T2 = 348 K. En déduire Ea.

#### Solution
$$E_a = \frac{R\ln5}{\dfrac{1}{298}-\dfrac{1}{348}} = \frac{8{,}31\times1{,}609}{4{,}82\times10^{-4}} \approx 2{,}8\times10^{4}\ \mathrm{J\cdot mol^{-1}}$$

$$\boxed{E_a \approx 28\ \mathrm{kJ\cdot mol^{-1}}}$$

**IV.3 — Chaulage des murs**

### Q36
> [!INDICATION]
> Calcination = décomposition thermique du carbonate de calcium en chaux vive et CO2.

#### Solution
$$\boxed{\mathrm{CaCO_3\,(s) \rightarrow CaO\,(s) + CO_2\,(g)}}$$

### Q37
> [!INDICATION]
> ∆rH° et ∆rS° = sommes des ∆f sur produits − réactifs (tableau). Commenter les signes. Un réacteur adiabatique peut-il entretenir une réaction endothermique ?

#### Solution
$$\boxed{\Delta_r H^\circ = -600 - 350 + 1100 = +150\ \mathrm{kJ\cdot mol^{-1}}}$$

$$\boxed{\Delta_r S^\circ = 105 + 270 - 225 = +150\ \mathrm{J\cdot mol^{-1}\cdot K^{-1}}}$$

Réaction **endothermique** et **d'entropie positive** (création d'un gaz). Dans un réacteur adiabatique avec entrée à 300 K, elle ne peut pas être auto-entretenue : elle refroidirait le milieu — il faut un apport de chaleur externe (combustion du bois).

### Q38
> [!INDICATION]
> ∆rG°(T) = ∆rH° − T∆rS° (indépendance supposée). Équilibre : ∆rG° + RT ln(pCO2/p°) = 0 → pCO2,eq(T). Valeur à 1000 K.

> [!INDICATION]
> Déplacements d'équilibre (Le Chatelier) : maintenir pCO2 < pCO2,eq favorise la chaux ; ajouter un gaz inerte à Ptot constante abaisse pCO2 → même effet.

#### Solution
$$\boxed{\Delta_r G^\circ(T) = 150\,000 - 150\,T\ \mathrm{(J\cdot mol^{-1})}}$$

$$\boxed{p_{CO_2,\,eq}(T) = p^\circ\,\exp\!\left(-\frac{\Delta_r G^\circ(T)}{RT}\right)}$$

À 1000 K, $\Delta_r G^\circ = 0$ :

$$\boxed{p_{CO_2,\,eq}(1000\ \mathrm{K}) = 1\ \mathrm{bar}}$$

En dessous de 1000 K, $p_{CO_2,eq} < 1$ bar (décomposition défavorisée) ; au-dessus (1173 K du four : $p_{CO_2,eq} \approx 14$ bar), elle est spontanée. Maintenir $p_{CO_2}$ inférieure à la valeur d'équilibre favorise la fabrication de chaux ; ajouter un gaz inerte à pression totale constante (qui abaisse $p_{CO_2}$) est également favorable.

### Q39
> [!INDICATION]
> Puissance = chauffage des roches (ṁ·C·∆T de 300 à 1173 K) + réaction (ṁ/M × ∆rH°), M(CaCO3) = 100 g/mol, ṁ = 2 kg/s = 20 mol/s.

#### Solution
$$P = 2\times900\times(1173-300) + 20\times150\times10^{3}\ \mathrm{W}$$

$$P = 1{,}57\times10^{6} + 3{,}0\times10^{6}\ \mathrm{W}$$

$$\boxed{P \approx 4{,}6\ \mathrm{MW}}$$

### Q40
> [!INDICATION]
> Extinction de la chaux vive : CaO + H2O → Ca(OH)2. Eau de chaux = solution saturée : Ks = [Ca2+][OH−]². pH = 12,3 → [OH−] = 10^−1,7, puis [Ca2+] = Ks/[OH−]².

#### Solution
$$\boxed{\mathrm{CaO\,(s) + H_2O \rightarrow Ca(OH)_2\,(s)}}$$

Avec $K_s = 5{,}0\times10^{-6}$ et pH = 12,3 : $[\mathrm{OH^-}] = 10^{-1{,}7} = 2{,}0\times10^{-2}$ mol/L ;

$$[\mathrm{Ca^{2+}}] = \frac{5{,}0\times10^{-6}}{(2{,}0\times10^{-2})^2} \approx 1{,}3\times10^{-2}\ \mathrm{mol/L}$$

**Composition** : $[\mathrm{OH^-}] \approx 2{,}0\times10^{-2}$ mol/L, $[\mathrm{Ca^{2+}}] \approx 1{,}3\times10^{-2}$ mol/L (~0,9 g/L de Ca(OH)₂ dissous).

#### Compléments de cours — Partie IV (chlore, cinétique, four à chaux)

**Diagramme E–pH du chlore.** À concentration C = 0,1 mol/L, les domaines de prédominance sont Cl₂(aq), HClO, ClO⁻, Cl⁻ (Q31). Frontière verticale HClO/ClO⁻ à pH = pKa ≈ 7,5 ; E°(HClO/Cl₂) = 1,56 V ; E°(Cl₂/Cl⁻) = 1,42 V (lus sur la figure 10). Dismutation de Cl₂ : $\mathrm{Cl_2 + H_2O \rightleftharpoons HClO + H^+ + Cl^-}$, $K \approx 2\times10^{-5}$ en milieu acide (Q32) ; en milieu basique (soude), $\mathrm{Cl_2 + 2\,OH^- \rightarrow Cl^- + ClO^- + H_2O}$ est totale → eau de Javel (NaCl + NaClO).

**Cinétique de décomposition de H₂O₂.** $\mathrm{H_2O_2 \rightarrow H_2O + \tfrac12 O_2}$. Dosage de H₂O₂ restante par MnO₄⁻ à pH 0 : $\mathrm{2\,MnO_4^- + 5\,H_2O_2 + 6\,H^+ \rightarrow 2\,Mn^{2+} + 5\,O_2 + 8\,H_2O}$ ; sur un prélèvement V, $5C_1V_1 = 2[\mathrm{H_2O_2}]V$ donc $[\mathrm{H_2O_2}] \propto V_1$ (Q33). Ordre 1 (ln V₁ linéaire en t) : $k \approx 2{,}0\times10^{-3}$ s⁻¹ à 298 K, $t_{1/2} = \ln2/k \approx 345$ s (Q34). Arrhenius : $\ln(k_2/k_1) = \dfrac{E_a}{R}\left(\dfrac{1}{T_1}-\dfrac{1}{T_2}\right)$ ; avec k(348)/k(298) = 5, $E_a \approx 28$ kJ/mol (Q35).

**Four à chaux.** Calcination $\mathrm{CaCO_3 \rightarrow CaO + CO_2}$ : $\Delta_r H^\circ = +150$ kJ/mol, $\Delta_r S^\circ = +150$ J/(mol·K) (Q37). $\Delta_r G^\circ(T) = \Delta_r H^\circ - T\Delta_r S^\circ$ ; équilibre avec le gaz : $p_{CO_2,eq} = p^\circ e^{-\Delta_r G^\circ/RT}$, qui vaut 1 bar à 1000 K et ≈ 14 bar à 1173 K (Q38). Puissance du four pour 2 kg/s de roches portées de 300 K à 1173 K avec réaction totale : $P = \dot m C\Delta T + (\dot m/M)\Delta_r H^\circ \approx 4{,}6$ MW (Q39). Extinction : $\mathrm{CaO + H_2O \rightarrow Ca(OH)_2}$ ; eau de chaux saturée, $K_s = [\mathrm{Ca^{2+}}][\mathrm{OH^-}]^2 = 5{,}0\times10^{-6}$, pH 12,3 → $[\mathrm{OH^-}] = 2{,}0\times10^{-2}$ mol/L, $[\mathrm{Ca^{2+}}] \approx 1{,}3\times10^{-2}$ mol/L (Q40).

## Bilan

**Méthodes à retenir** :

- **Thermique** : loi de Fourier → équation de la diffusion ; résistance thermique $R = e/(\lambda S)$ et associations série/parallèle (Q1–Q11) ; premier principe sur la brebis → équation du 1er ordre, $\tau = C_{th}R$, solution exponentielle, bilan de puissance en régime permanent avec perte par évaporation $\dot m\Delta H^\circ_{vap}$ (Q12–Q18) ; regroupement = réduction de surface d'échange, donc de métabolisme (Q19).
- **Acoustique/mécanique** : PFD sur deux membranes couplées par la surpression adiabatique de la cavité ; régime harmonique → rapport $q = \Omega_c^2/(\omega_0'^2+\Omega_0'^2-\omega^2)$, résonance à $\omega_r$, frottement limitant le pic (Q20–Q22).
- **Optique** : œil réduit, $\dfrac{1}{OA'}-\dfrac{1}{OA} = \dfrac{1}{f}$ (mesures algébriques), vergence, pouvoir d'accommodation $=\Delta V$ (Q23–Q24).
- **Chimie analytique** : dosage en retour de Bertrand ($n(\mathrm{Fe^{2+}})=n(\mathrm{Cu})$, $n(\mathrm{MnO_4^-})=n(\mathrm{Cu})/5$), $\log K = n\Delta E^\circ/0{,}06$, degré Dornic et soude Dornic (Q25–Q29).
- **Cinétique** : ordre 1 (ln V₁ linéaire en t), $t_{1/2}=\ln2/k$, Arrhenius pour $E_a$ (Q33–Q35).
- **Thermochimie** : $\Delta_r G^\circ(T) = \Delta_r H^\circ - T\Delta_r S^\circ$, $p_{CO_2,eq} = p^\circ e^{-\Delta_r G^\circ/RT}$ (1 bar à 1000 K), bilan de puissance d'un four, produit de solubilité (Q36–Q40).

**Pré-requis à revoir** : équation de la diffusion et résistances thermiques, oscillations forcées et résonance, conjugaison de l'œil réduit, oxydoréduction (Nernst, E–pH, dosages), cinétique formelle et Arrhenius, thermochimie des réactions gaz/solide.

**Questions classiques transposables** : Q3 (équation de la diffusion), Q6 (résistances thermiques), Q11 (schéma équivalent), Q14/Q16 (constante de temps thermique), Q21 (résonance couplée), Q24 (accommodation), Q25 (Nernst 0,06 V), Q27 (dosage en retour), Q33–Q35 (ordre 1, Arrhenius), Q38 (pression d'équilibre), Q39 (bilan de puissance).

**Limites** : questions appuyées sur des images non OCRisées (figures 1 à 10, photo page 11, cas de la figure 5) traitées par la méthode et les valeurs déductibles du texte ; lectures du diagramme E–pH (1,42 V, 1,56 V, pKa ≈ 7,5) et décompte des contacts de la figure 5 à confirmer sur le sujet original — voir la revue.

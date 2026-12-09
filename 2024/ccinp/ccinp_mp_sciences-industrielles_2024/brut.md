# CCINP MP — Sciences industrielles 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Sciences industrielles du concours CCINP, filière MP, session 2024 (épreuve MP7SI, mutualisée avec E3A-Polytech, durée 4 h). Le sujet (13 pages + annexes, document réponse de 8 pages) porte sur le **robot Skypod** de la société Exotec, système automatisé de préparation de commandes en entrepôt : un robot à déplacement au sol (deux roues motrices) se soulève verticalement le long de racks (pignons sur chaînes) pour saisir et déposer des bacs.

Le sujet comporte **cinq parties indépendantes et 43 questions** :

- **Partie I — Déroulement d'une préparation de commande (Q1)** : lecture du diagramme d'état (DR1) et tracé du chronogramme des ordres moteurs pour un scénario de prise de bac (étagère 1) ;
- **Partie II — Trajectoire au sol (Q2–Q8)** : cinématique du châssis à deux roues motrices (roulement sans glissement, différentiel), virage en trapèze de vitesse angulaire ;
- **Partie III — Sollicitation en mouvement vertical (Q9–Q16)** : énergie cinétique, inertie équivalente, théorème de l'énergie cinétique, couple moteur, puissance maximale (chaîne poulie-courroie + pignon-chaîne) ;
- **Partie IV — Asservissement de l'assiette (Q17–Q33)** : machine à courant continu (schéma-blocs, fonction de transfert), asservissement d'inclinaison à deux moteurs différentiels, diagrammes de Bode, correcteurs PI puis avance de phase ;
- **Partie V — Choix d'itinéraire (Q34–Q43, informatique commune)** : graphes en liste d'adjacence, stratégie gloutonne « position la plus proche », parcours en largeur avec obstacles dynamiques, reconstruction de trajet, complexité.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures et documents réponse graphiques (chronogramme, profils, courbes de Bode, réponses indicentielles, schémas-blocs à compléter, grilles) sont des images. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée, avec la limite signalée (voir la revue).

## Partie I — Déroulement d'une préparation de commande

### Q1
#### Solution
Scénario : prise d'un bac à l'étagère 1 (etag = 1, distance inter-étagères 40 cm). Seuils du diagramme d'état : alt_courante = etag·40 − 15 = 25 cm, etag·40 − 5 = 35 cm, etag·40 + 5 = 45 cm, puis 15 cm et 0. Durées : rentrée/sortie des bras et de la fourche = 2Δt ; consignes verticales GV = 5/Δt cm·s⁻¹ (soit 5 cm par pas de temps) et PV = GV/2 (2,5 cm par pas).

Chronogramme (M_RoueG = M_RoueD, M_BrasG = M_BrasD, M_PignonG = M_PignonD) :

| Intervalle | Durée | M_Roue | M_Bras | M_Pignon | M_Fourche | alt_courante | Événements capteurs |
|---|---|---|---|---|---|---|---|
| t0 → t1 | 1Δt | 0 | 0 | 0 | 0 | 0 | réception de pos_finale et etag à t0 |
| t1 → t3 | 2Δt | +Vmax | 0 | 0 | 0 | 0 | départ à t1, arrivée à pos_finale à t3 |
| t3 → t5 | 2Δt | 0 | +1 | 0 | 0 | 0 | Bras_rentré 1→0, Bras_sorti 0→1 à t5 |
| t5 → t10 | 5Δt | 0 | 0 | +GV | 0 | 0 → 25 cm | montée rapide |
| t10 → t14 | 4Δt | 0 | 0 | +PV | 0 | 25 → 35 cm | montée lente (prise) |
| t14 → t16 | 2Δt | 0 | 0 | 0 | +1 | 35 cm | Fourche_sortie 0→1 à t16 |
| t16 → t20 | 4Δt | 0 | 0 | +PV | 0 | 35 → 45 cm | montée lente de saisie (bac soulevé) |
| t20 → t22 | 2Δt | 0 | 0 | 0 | −1 | 45 cm | Fourche_rentrée 1→0 à t22 |
| t22 → t28 | 6Δt | 0 | 0 | −GV | 0 | 45 → 15 cm | descente rapide |
| t28 → t34 | 6Δt | 0 | 0 | −PV | 0 | 15 → 0 | descente lente, alt = 0 à t34 |
| t34 → t36 | 2Δt | −Vmax | 0 | 0 | 0 | 0 | retour à la position de départ, puis M_Roue = 0 |

Durées justifiées par distance/vitesse : montée rapide 25 cm à 5 cm/Δt = 5Δt ; phases lentes 10 cm à 2,5 cm/Δt = 4Δt ; descente rapide 30 cm à 5 cm/Δt = 6Δt ; descente lente 15 cm à 2,5 cm/Δt = 6Δt. Le tracé exact sur la grille du DR (image) se fait en plaçant les transitions aux instants calculés.

## Partie II — Trajectoire du robot en phase de déplacement au sol

Rappels de paramétrage : R0 galiléen (y0 verticale ascendante) ; R1 lié au châssis 1, rotation θ10 autour de y0, V(O1 ∈ 1/0) = V(t) x1 ; roues 2 (gauche, centre A) et 3 (droite, centre B) en pivot d'axe (A, z1) et (B, z1), rayon R = 150 mm, AO1 = O1B = L/2. Roulement sans glissement en I et J.

### Q2
#### Solution
Champ des vitesses : V(I ∈ 1/0) = V(O1 ∈ 1/0) + Ω(1/0) ∧ O1I avec O1I = −(L/2) z1 − R y1 et Ω(1/0) = ω10 y1, d'où :

$$
\vec{V}(I \in 1/0) = \left(V(t) - \frac{L}{2}\,\omega_{10}(t)\right)\vec{x_1}
$$

et, la roue 2 tournant autour de (A, z1) : V(I ∈ 2/1) = ω21 z1 ∧ (−R y1) = R ω21 x1.

Le roulement sans glissement en I, V(I ∈ 2/0) = 0 = V(I ∈ 1/0) + V(I ∈ 2/1), donne :

$$
\boxed{V(t) = \frac{L}{2}\,\omega_{10}(t) - R\,\omega_{21}(t)}
$$

### Q3
#### Solution
Même raisonnement en J, avec O1J = +(L/2) z1 − R y1 : V(J ∈ 1/0) = (V + (L/2) ω10) x1 et V(J ∈ 3/1) = R ω31 x1. Le roulement sans glissement en J donne :

$$
\boxed{V(t) = -\frac{L}{2}\,\omega_{10}(t) - R\,\omega_{31}(t)}
$$

### Q4
#### Solution
En soustrayant les deux relations (Q2 − Q3) : L ω10 = R(ω21 − ω31), donc :

$$
\boxed{\omega_{10}(t) = \frac{R}{L}\big(\omega_{21}(t) - \omega_{31}(t)\big)}
$$

et en reportant dans Q2 :

$$
\boxed{V(t) = -\frac{R}{2}\big(\omega_{21}(t) + \omega_{31}(t)\big)}
$$

### Q5
#### Solution
Trajectoire rectiligne ⇔ ω10 = 0 ⇔ (Q4) ω21 = ω31 =: ωmoy. Alors V = −R ωmoy, soit :

$$
\omega_{moy} = -\frac{V}{R}
$$

$$
\boxed{\omega_{moy} = -\frac{2}{0{,}150} \approx -13{,}3\ \text{rad}\cdot\text{s}^{-1}}
$$

(les roues tournent en sens négatif pour une avance V > 0, avec les conventions de paramétrage).

### Q6
#### Solution
Virage avec la loi ω21(t) = −ω31(t) : d'après Q4,

$$
\boxed{\omega_{10}(t) = \frac{2R}{L}\,\omega_{21}(t)}
$$

### Q7
#### Solution
Le virage de 90° vers la gauche correspond à l'aire sous ω10(t) : ∫ω10 dt = π/2. Avec le profil en trapèze de la figure 11 (phases 1 et 3 symétriques, de norme d'accélération γ10, t1 = 0) :

$$
t_2 - t_1 = \frac{\omega_{10max}}{\gamma_{10}}, \qquad t_4 - t_3 = \frac{\omega_{10max}}{\gamma_{10}}
$$

$$
\frac{\pi}{2} = \omega_{10max}\,(t_3 - t_2) + \frac{\omega_{10max}^2}{\gamma_{10}}
$$

d'où, avec t1 = 0 :

$$
\boxed{t_2 = \frac{\omega_{10max}}{\gamma_{10}}}
$$

$$
\boxed{t_3 = \frac{\pi}{2\,\omega_{10max}}}
$$

$$
\boxed{t_4 = \frac{\pi}{2\,\omega_{10max}} + \frac{\omega_{10max}}{\gamma_{10}}}
$$

### Q8
#### Solution
L'aire sous ω10(t) étant fixée (π/2), plus ω10max est grand, plus les phases transitoires (accélération/décélération) sont courtes : la trajectoire se rapproche du **quart de cercle** de rayon V/ω10max, de plus en plus serré. À l'inverse, un ω10max faible étale le virage en une grande boucle (les figures 13 et 14 montrent ce resserrement de la trajectoire quand ω10max passe de 0,5 à 3 rad/s ; la « trajectoire circulaire » est la limite ω10max → ∞). Le choix de ω10max est donc un compromis rayon de virage / temps de virage (lié à γ10).

## Partie III — Sollicitation du robot en mouvement vertical

### Q9
#### Solution
L'ensemble S translate à la vitesse va(t) y0 ; seuls les moteurs (inertie Jm, vitesse ±ωm1), les arbres de transmission (Jr, vitesse ±ω51) et les pignons (Jp, vitesse ±ω51, solidaires des arbres) tournent autour d'axes parallèles à z0. Par le théorème de König :

$$
E_c(S/R_0) = \frac{1}{2}\,m_S\,v_a^2 + \frac{1}{2}(2J_m)\,\omega_{m1}^2 + \frac{1}{2}(2J_r + 2J_p)\,\omega_{51}^2
$$

$$
\boxed{E_c(S/R_0) = \frac{1}{2}\,m_S\,v_a^2(t) + J_m\,\omega_{m1}^2(t) + (J_r + J_p)\,\omega_{51}^2(t)}
$$

### Q10
#### Solution
Roulement sans glissement du pignon sur la chaîne fixe : la vitesse de la chaîne (nulle) égale celle du point de contact, d'où va = Rp ω51. La courroie sans glissement entre poulies motrice (Rm) et réceptrice (Rr) donne Rm ωm1 = Rr ω51. Ainsi :

$$
\boxed{v_a(t) = R_p\,\frac{R_m}{R_r}\,\omega_{m1}(t)}
$$

### Q11
#### Solution
On écrit Ec = (1/2) Jeq ωm1². Avec va = k ωm1, k = Rp Rm/Rr, et ω51 = (Rm/Rr) ωm1 :

$$
\frac{1}{2}J_{eq}\,\omega_{m1}^2 = \frac{1}{2}m_S k^2 \omega_{m1}^2 + J_m\omega_{m1}^2 + (J_r+J_p)\frac{R_m^2}{R_r^2}\,\omega_{m1}^2
$$

$$
\boxed{J_{eq} = J_m + \left(m_S R_p^2 + J_r + J_p\right)\frac{R_m^2}{R_r^2}}
$$

### Q12
#### Solution
Bilan des puissances pour S :

- poids : P = (−mS g y0)·(va y0) = −mS g va = −mS g Rp (Rm/Rr) ωm1 ;
- actions des chaînes sur les pignons : nulles, car roulement sans glissement sur une chaîne fixe (le point de contact est immobile dans R0) ;
- puissances intérieures : couples moteurs 2 Cm ωm1 (les deux moteurs, de vitesses opposées, entraînent chacun un pignon) et frottements −2 Cf ω51 = −2 Cf (Rm/Rr) ωm1 ; les autres liaisons sont parfaites.

$$
\boxed{\mathcal{P} = \mathcal{P}_{ext} + \mathcal{P}_{int} = \omega_{m1}(t)\left[2C_m(t) - m_S g R_p\frac{R_m}{R_r} - 2C_f\frac{R_m}{R_r}\right]}
$$

### Q13
#### Solution
TEC : dEc/dt = P, avec Ec = (1/2) Jeq ωm1², donc dEc/dt = Jeq ωm1 ωm1'. En identifiant avec Q12 et en divisant par 2ωm1 :

$$
\boxed{C_m(t) = \frac{1}{2}\left(J_{eq}\,\frac{d\omega_{m1}}{dt} + m_S g R_p\frac{R_m}{R_r}\right) + C_f\frac{R_m}{R_r}}
$$

C'est bien une fonction de ωm1(t) (et de sa dérivée) et de constantes du système.

### Q14
#### Solution
Avec Rm = Rr = 30 mm : ωm1(t) = va(t)/Rp, soit ωm1max = vmax/Rp = 2/0,038 ≈ 52,6 rad·s⁻¹. Le tracé sur le DR est l'image du profil de vitesse de la figure 21 (cycle montée 0 → t3, descente t3 → tf, symétrique : accélération 2 s, palier 6 s, décélération 2 s) :

- 0 → t1 : rampe de 0 à +52,6 rad/s ;
- t1 → t2 : palier à +52,6 rad/s ;
- t2 → t3 : rampe jusqu'à 0 ;
- t3 → t4 : rampe de 0 à −52,6 rad/s ; t4 → t5 : palier à −52,6 rad/s ; t5 → tf : rampe jusqu'à 0.

### Q15
#### Solution
Cf est de signe opposé à ωm1 (et à ω51), de valeur |Cf| = 1 N·m : Cf = −1 N·m pendant toute la montée (ωm1 > 0, phases 0 → t3), Cf = +1 N·m pendant la descente (ωm1 < 0, phases t3 → tf), et Cf = 0 à l'arrêt (ωm1 = 0).

### Q16
#### Solution
D'après Q13, Cm est maximal en valeur absolue à la fin de la première phase d'accélération (t = t1), où ωm1 = ωm1max et ωm1' = (vmax/t1)/Rp = (2/2)/0,038 ≈ 26,3 rad·s⁻². Avec Jeq = 1,14·10⁻¹ kg·m², mS = 78 kg, Rp = 38 mm, Cf = 1 N·m, Rm/Rr = 1 :

$$
C_m(t_1) = \frac{1}{2}\left(0{,}114 \times 26{,}3 + 78 \times 9{,}81 \times 0{,}038\right) + 1 \approx 17{,}0\ \text{N}\cdot\text{m}
$$

$$
\omega_{m1max} = \frac{2}{0{,}038} \approx 52{,}6\ \text{rad}\cdot\text{s}^{-1}
$$

$$
\boxed{\mathcal{P}_{max} = C_m(t_1)\,\omega_{m1max} \approx 17{,}0 \times 52{,}6 \approx 9{,}0\times 10^2\ \text{W}}
$$

par moteur, soit environ 1,8 kW pour les deux moteurs. **Conclusion** : 1,8 kW < 2 000 W (exigence 1.3.3, annexe 1) : le moteur envisagé convient, avec une marge faible (≈ 10 %).

## Partie IV — Asservissement de l'assiette du robot

**IV.1 — Modélisation de la motorisation.** Machine à courant continu : um = e + Rm im + Lm dim/dt ; e = Ke ωm1 ; Cm = Kc im ; Jeq dωm1/dt = Cm − Cr − Cf.

### Q17
#### Solution
Schéma-blocs du moteur (DR4) : Um → sommateur (−E) → 1/(Rm + Lm p) → Im → ×Kc → Cm → sommateur (−Cr − Cf) → 1/(Jeq p) → Ωm1, avec retour Ωm1 → ×Ke → E. Ce qui donne la fonction de transfert sans perturbation :

$$
H_m(p) = \frac{\Omega_{m1}(p)}{U_m(p)} = \frac{1/K_e}{1 + \frac{R J_{eq}}{K_e K_c}\,p + \frac{L J_{eq}}{K_e K_c}\,p^2}
$$

### Q18
#### Solution
Équilibre statique de S (poids −mS g y0 appliqué en GS, glisseurs verticaux Yg y0 en Cg et Yd y0 en Cd). À l'équilibre : résultante Yg + Yd = mS g, et moments en S suivant z0 (α petit, xr ≈ x0, Cg en x = Rp − L/2, Cd en x = Rp + L/2, GS en x = xGS) :

$$
-m_S g\,x_{GS} + \left(R_p - \frac{L}{2}\right)Y_g + \left(R_p + \frac{L}{2}\right)Y_d = 0
$$

ce qui donne, avec Yg + Yd = mS g :

$$
\boxed{Y_g = m_S g\left(\frac{1}{2} - \frac{x_{GS} - R_p}{L}\right)}
$$

$$
\boxed{Y_d = m_S g\left(\frac{1}{2} + \frac{x_{GS} - R_p}{L}\right)}
$$

### Q19
#### Solution
Le couple résistant sur l'arbre moteur vaut le couple de la chaîne sur le pignon (bras de levier Rp), transmis tel quel (Rm = Rr, transmission parfaite, « comme si le moteur était directement en prise sur l'arbre du pignon ») :

$$
\boxed{C_r = R_p\,Y_g = R_p\,m_S g\left(\frac{1}{2} - \frac{x_{GS} - R_p}{L}\right)}
$$

$$
\boxed{C_{rd} = R_p\,Y_d = R_p\,m_S g\left(\frac{1}{2} + \frac{x_{GS} - R_p}{L}\right)}
$$

### Q20
#### Solution
La f.c.e.m. est proportionnelle à la vitesse de rotation :

$$
\boxed{E(p) = K_e\,\Omega_{m1}(p)}
$$

Dans le schéma modifié (figure 24), la perturbation ramenée au comparateur est M(p) = (Cr + p·Cf(p))/p ; ce signal est soustrait à Um(p) (une tension), donc **M(p) est homogène à une tension : unité V·s dans le domaine de Laplace** (V en temporel).

### Q21
#### Solution
À petits angles, la différence d'altitude des deux pignons (distants de L suivant xr) vaut hd − hg = L α, soit α = (hd − hg)/L. Le comparateur reconstitue donc l'inclinaison mesurée avec **+ sur hd et − sur hg**, puis forme l'écart εc = ε − α = ε − (hd − hg)/L (rétroaction négative : si α dépasse la consigne, εc diminue et la commande corrige).

### Q22
#### Solution
Chaque altitude vaut hd = (Rp/p) Ωm1d (roulement du pignon sur la chaîne fixe), et les vitesses moteurs valent Ωm1d = Hm(p)(Uv + Kadapt εc − Pd) et Ωm1g = Hm(p)(Uv − Kadapt εc − Pg) (commande différentielle ± Kadapt εc autour de la consigne commune Uv) :

$$
H_d(p) = \frac{R_p}{p}\,H_m(p)\big(U_v(p) + K_{adapt}\,\varepsilon_c(p) - P_d(p)\big)
$$

$$
H_g(p) = \frac{R_p}{p}\,H_m(p)\big(U_v(p) - K_{adapt}\,\varepsilon_c(p) - P_g(p)\big)
$$

### Q23
#### Solution
α = (hd − hg)/L = (Rp/(L p))·Hm·[2 Kadapt εc − Pd + Pg]. Avec Pd = −Pg (charge centrée) : α = (Rp/(L p))·Hm·[2 Kadapt εc + 2 Pg]. En l'absence de perturbation, le schéma se réduit à la figure 31 avec :

$$
\boxed{H_{eq}(p) = \frac{2 K_{adapt} R_p}{L\,p}\,H_m(p)}
$$

### Q24
#### Solution
FTBO : HBO(p) = Heq(p)·Corr(p). Avec Corr(p) = 1 et Hm(p) = (1/Ke)/(1 + τ1 p)(1 + τ2 p) (τ2 > τ1) :

$$
H_{eq}(p) = \frac{K_{eq}}{p(1+\tau_1 p)(1+\tau_2 p)}
$$

avec $K_{eq} = \dfrac{2 K_{adapt} R_p}{L K_e}$ :

$$
H_{BO}(p) = \frac{K_{eq}}{p(1+\tau_1 p)(1+\tau_2 p) + K_{eq}}
$$

**Ordre 3, classe 1** (un seul intégrateur 1/p au dénominateur) : erreur statique de position nulle (et rejet des perturbations en régime permanent, l'intégrateur étant en amont de la perturbation).

### Q25
#### Solution
Vérification sur le DR5 (réponse fréquentielle en BO et réponse indicielle en BF, Corr = 1), exigences 1.3.1 de l'annexe 1 : marge de phase > 75° (lue à la pulsation de coupure à 0 dB ω0dB), marge de gain > 10 dB (lue à la pulsation où la phase vaut −180°), bande passante à 0 dB > 20 rad/s, temps de réponse à 5 % < 0,1 s et dépassement < 10 % (lus sur la réponse indicielle), erreur statique nulle (vérifiée : classe 1, la réponse indicielle rejoint la consigne). Les tracés sur le DR permettent de conclure exigence par exigence ; les marges de phase et la bande passante sont insuffisantes avec Corr = 1, ce qui motive les correcteurs des questions suivantes.

### Q26
#### Solution
Diagrammes de Bode asymptotiques de Heq(p) = Keq/(p(1+τ1 p)(1+τ2 p)), τ2 > τ1 donc 1/τ2 < 1/τ1 :

- gain : 20 log Keq à basse fréquence, pente **−20 dB/déc** (intégrateur), puis **−40 dB/déc** à partir de ω = 1/τ2, puis **−60 dB/déc** à partir de ω = 1/τ1 ;
- phase : **−90°** à basse fréquence, **−180°** à partir de 1/τ2, **−270°** à partir de 1/τ1.

### Q27
#### Solution
1 + (RJeq/(KeKc)) p + (LJeq/(KeKc)) p² = (1+τ1 p)(1+τ2 p) = 1 + (τ1+τ2) p + τ1τ2 p². Avec R = 3 Ω, L = 1 mH, Jeq = 1,14·10⁻¹ kg·m², Ke = Kc = 5 :

$$
\tau_1 + \tau_2 = \frac{R J_{eq}}{K_e K_c} = \frac{3 \times 0{,}114}{25} = 1{,}368\times 10^{-2}\ \text{s}
$$

$$
\tau_1\tau_2 = \frac{L J_{eq}}{K_e K_c} = \frac{10^{-3} \times 0{,}114}{25} = 4{,}56\times 10^{-6}\ \text{s}^2
$$

$$
\boxed{\tau_1 \approx 3{,}4\times 10^{-4}\ \text{s}, \qquad \tau_2 \approx 1{,}33\times 10^{-2}\ \text{s}}
$$

### Q28
#### Solution
Le PI Corr(p) = Kp(1 + Ti p)/(Ti p) conserve un intégrateur : la classe 1 (erreur statique nulle, rejet des perturbations) est préservée. Son zéro 1/Ti apporte une **avance de phase** au voisinage de la pulsation de coupure, ce qui augmente la marge de phase sans toucher le gain statique ; c'est le correcteur naturel quand la marge de phase est insuffisante mais la précision déjà assurée.

### Q29
#### Solution
On choisit Ti = τ2 pour compenser le pôle dominant (le plus lent) de Heq : le terme (1 + τ2 p) se simplifie dans la FTBO :

$$
H_{BO}(p) = \frac{K_{eq} K_p}{p(1+\tau_1 p)}
$$

forme canonique d'un système de classe 1, d'ordre 2 en boucle ouverte.

### Q30
#### Solution
Après compensation du pôle dominant, la marge de phase reste insuffisante au niveau de ω0dB (exigence 75°) : on ajoute un correcteur à **avance de phase** (1 + aTav p)/(1 + Tav p), a > 1, qui apporte un gain de phase ϕmax > 0 autour de ωmax = 1/(Tav√a) sans modifier le gain en basse fréquence (donc sans dégrader l'erreur statique nulle ni le rejet des perturbations).

### Q31
#### Solution
L'avance de phase apporte ϕmax à la pulsation ωmax = 1/(Tav√a) ; on place ωmax = ω0dB visée = 20 rad/s. La phase nécessaire ϕmax est lue sur le diagramme de Bode avec PI (figure 25) : ϕmax = 75° − (180° + φBO,PI(20 rad/s)). Avec sin(ϕmax) = (a−1)/(a+1) (annexe 2) :

$$
\boxed{a = \frac{1 + \sin\phi_{max}}{1 - \sin\phi_{max}}}
$$

(valeur numérique de ϕmax lue graphiquement sur la figure 25, image non OCRisée).

### Q32
#### Solution
D'après l'annexe 2, ωmax = 1/(Tav√a), donc avec ωmax = 20 rad/s :

$$
\boxed{T_{av} = \frac{1}{20\,\sqrt{a}}}
$$

### Q33
#### Solution
Dernier réglage : Kp. On exploite la simulation de la figure 25 (réponses indicielle pour différentes valeurs de Kp) : on retient la **plus grande valeur de Kp** telle que le dépassement maximal reste ≤ 10 % et le temps de réponse à 5 % ≤ 0,1 s (exigences 1.3.1.4 et 1.3.1.2). Les exigences observables sont alors respectées : erreur statique nulle (classe 1), bande passante à 0 dB > 20 rad/s (fixée par le réglage de a à ω0dB = 20 rad/s), marges de phase/gain conformes. (Valeur de Kp lue sur la figure 25, image non OCRisée.)

## Partie V — Choix d'itinéraire d'un robot (informatique commune)

Graphe non orienté, arêtes toutes de longueur 1, sommets = positions (ligne, colonne) sur un quadrillage, liste d'adjacence `graph : dict[tuple[int,int], list[tuple[int,int]]]`. Pas de temps = 1 entre deux positions voisines. `position_skypod(tk)` renvoie le dictionnaire des positions indisponibles à l'instant tk (clés = positions, valeurs = nom du robot).

### Q34
#### Solution
`sqrt` appartient au module `math` : il faut `from math import sqrt` (ou `import math` puis `math.sqrt`). La distance euclidienne entre (i1, j1) et (i2, j2) est √((i1−i2)² + (j1−j2)²) :

```python
from math import sqrt

def distance_som(som1: tuple[int, int], som2: tuple[int, int]) -> float:
    """Renvoie la distance euclidienne entre les deux positions som1 et som2."""
    return sqrt((som1[0] - som2[0])**2 + (som1[1] - som2[1])**2)
```

### Q35
#### Solution
```python
def voisin_dispo(graph: dict[tuple[int, int], list[tuple[int, int]]],
                  sommet: tuple[int, int],
                  pos_indispo: set[tuple[int, int]]) -> list[tuple[int, int]]:
    """graph : graphe sous forme de liste d'adjacence ; sommet : position courante du robot
    au temps t ; pos_indispo : ensemble des positions indisponibles au temps t.
    Renvoie les positions voisines accessibles au temps t."""
    return [v for v in graph[sommet] if v not in pos_indispo]
```

### Q36
#### Solution
```python
def voisin_suivant(ens_voisin: list[tuple[int, int]], Sarr: tuple[int, int]) -> tuple[int, int]:
    """Renvoie la position la plus proche de la position Sarr, au sens de la distance
    euclidienne, parmi les positions contenues dans la liste ens_voisin."""
    som_suivant = ens_voisin[0]
    for s in ens_voisin:
        if distance_som(s, Sarr) < distance_som(som_suivant, Sarr):
            som_suivant = s
    return som_suivant
```

(à égalité de distance, la première position de la liste est conservée, le test étant strict.)

### Q37
#### Solution
Complétion de la fonction `a_star` (stratégie gloutonne, t0 = 0) : à chaque pas, on choisit parmi les voisins de la position courante, non encore atteints et non indisponibles à t+1, celui qui est le plus proche de l'arrivée :

```python
def a_star(graph, pos_indispo, t0, Sdep, Sarr):
    """Renvoie le chemin (liste de positions) de Sdep à Sarr obtenu en choisissant
    à chaque instant la position suivante la plus proche de Sarr."""
    chemin = [Sdep]
    pos_courante = Sdep
    t = t0
    while pos_courante != Sarr:
        voisins = voisin_dispo(graph, pos_courante, pos_indispo(t + 1))
        voisins = [v for v in voisins if v not in chemin]  # non encore atteintes
        pos_courante = voisin_suivant(voisins, Sarr)
        chemin.append(pos_courante)
        t += 1
    return chemin
```

(Le cadre de code du DR6 est une image ; la logique ci-dessus suit la spécification textuelle.)

### Q38
#### Solution
Notons n l'ordre du graphe et m le degré maximal. La boucle principale s'exécute au plus n fois (chaque position est visitée au plus une fois). À chaque itération : `voisin_dispo` parcourt les au plus m voisins de la position courante avec un test d'appartenance ; le test « non encore atteinte » se fait dans une **liste** (taille ≤ n), donc en O(n) d'après le tableau des complexités (test dans une liste : linéaire) ; `voisin_suivant` parcourt les ≤ m voisins avec `distance_som` (sqrt : complexité constante) → O(m). Bilan par itération : O(m·n) ; au total, dans le pire cas :

$$
\boxed{\text{complexité en temps} = O(n^2\,m)}
$$

(Elle serait en O(n·m) si le test d'appartenance se faisait sur un ensemble.)

### Q39
#### Solution
Graphe de la figure 26 (3×3, tableau 7), départ (0,0), arrivée (2,2), aucune position indisponible. Exécution pas à pas :

- t = 0, pos = (0,0) : voisins (0,1) et (1,0), distances à (2,2) toutes deux √5 → on retient (0,1) (premier, test strict) ;
- t = 1, pos = (0,1) : voisins non atteints (0,2) et (1,1), distances 2 et √2 → (1,1) ;
- t = 2, pos = (1,1) : voisins non atteints (1,0), (1,2), (2,1), distances √5, 1, 1 → (1,2) ;
- t = 3, pos = (1,2) : voisins non atteints (0,2) et (2,2), distances 2 et 0 → (2,2) = arrivée.

$$
\boxed{\text{chemin} = [(0,0),\ (0,1),\ (1,1),\ (1,2),\ (2,2)]}
$$

**Constat** : le chemin comporte 4 déplacements, ce qui est le minimum possible (distance de Manhattan entre (0,0) et (2,2)). **Conclusion** : la stratégie gloutonne fournit ici un chemin optimal, mais elle ne le garantit pas en général (aucun retour arrière, choix irréversible basé sur la seule distance euclidienne à l'arrivée) ; elle est simple et rapide, adaptée à un environnement avec obstacles dynamiques.

### Q40
#### Solution
Signature et spécification complétées sur le DR7 :

```python
def temps_accès_position(G: dict[tuple[int, int], list[tuple[int, int]]],
                         tmax: int,
                         Sdep: tuple[int, int]) -> dict[tuple[int, int], float]:
    """G : graphe sous forme de liste d'adjacence (arêtes de longueur 1) ;
    tmax : horizon temporel ; Sdep : position de départ.
    Renvoie le dictionnaire associant à chaque position son temps d'accès minimum
    depuis Sdep (float('inf') si la position n'est pas atteignable avant tmax)."""
```

### Q41
#### Solution
Temps d'accès minimum depuis Sdep = (0,0), avec (1,2) indisponible à t = 2 et t = 3 (autre robot) :

| position | (0,0) | (0,1) | (0,2) | (0,3) | (1,0) | (1,1) | (1,2) | (1,3) | (2,0) | (2,1) | (2,2) | (2,3) | (3,0) | (3,1) | (3,2) | (3,3) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t accès | 0 | 1 | 2 | 3 | 1 | 2 | **4** | 4 | 2 | 3 | **4** | 5 | 3 | 4 | 5 | 6 |

Seule la position (1,2) est retardée (4 au lieu de 3) par le blocage à t = 2 et t = 3. **La position d'arrivée Sarr = (2,2) est atteinte au temps t = 4.**

### Q42
#### Solution
C'est une version modifiée du **parcours en largeur (BFS)** : à l'instant t, tous les sommets atteints à la distance t sont traités (la variable nbre_sommet fige le nombre de sommets du niveau t), et leurs voisins non atteints et non bloqués à t+1 sont ajoutés pour le niveau t+1. Les modifications tiennent aux obstacles dynamiques (test `position_skypod(t+1)`) et à la ré-insertion d'un sommet ayant encore des voisins inatteignables.

### Q43
#### Solution
Principe (sans code) : calculer `temps = temps_accès_position(G, tmax, (0,0))` ; si `temps[(3,3)] = t*` est fini, reconstruire le trajet **à l'envers** : partir de (3,3) à l'instant t*, puis remonter à chaque instant t vers une position voisine q de la position courante telle que `temps[q] = t − 1` (et q non bloquée à l'instant t), jusqu'à atteindre (0,0) à t = 0 ; inverser la liste obtenue. Comme toutes les arêtes sont de longueur 1, les temps d'accès sont les profondeurs d'un arbre de parcours en largeur : ce trajet par descente des temps d'accès est de durée minimale (principe de l'arbre des plus courts chemins, analogue à Dijkstra avec des poids unitaires).

## Bilan

- **Partie I (séquentiel)** : lire un diagramme d'état ; chronogramme construit par durée = distance/vitesse (GV = 5 cm/Δt, PV = 2,5 cm/Δt, bras/fourche 2Δt), seuils etag·40 − 15 / − 5 / + 5 (Q1).
- **Partie II (cinématique au sol)** : roulement sans glissement en chaque contact → V = (L/2)ω10 ∓ Rω2/3, d'où ω10 = (R/L)(ω21 − ω31) et V = −(R/2)(ω21 + ω31) ; rectiligne : ωmoy = −V/R ≈ −13,3 rad/s ; virage : ω10 = (2R/L)ω21 ; profil en trapèze : t2 = ω10max/γ10, t3 = π/(2ω10max), t4 = t3 + ω10max/γ10 (Q2–Q8).
- **Partie III (montée verticale)** : Ec = ½ mS va² + Jm ωm1² + (Jr+Jp) ω51² ; va = Rp(Rm/Rr)ωm1 ; Jeq = Jm + (mS Rp² + Jr + Jp)(Rm/Rr)² ; TEC (les chaînes fixes ont une puissance nulle) → Cm = ½(Jeq ωm1' + mS g Rp Rm/Rr) + Cf Rm/Rr ; Pmax ≈ 0,9 kW par moteur à t = t1, < 2 000 W : moteur validé (Q9–Q16).
- **Partie IV (asservissement d'assiette)** : statique → Yg, Yd = mS g(½ ∓ (xGS−Rp)/L), Cr = Rp Yg ; moteur CC : Hm = (1/Ke)/(1 + (RJeq/KeKc)p + (LJeq/KeKc)p²) ; asservissement différentiel → Heq = 2 Kadapt Rp Hm/(L p) = Keq/(p(1+τ1p)(1+τ2p)), FTBF classe 1 ordre 3 (erreur statique nulle) ; τ1 ≈ 3,4·10⁻⁴ s, τ2 ≈ 1,33·10⁻² s ; correcteur PI (Ti = τ2) puis avance de phase (a = (1+sinϕmax)/(1−sinϕmax), ωmax = 1/(Tav√a) = 20 rad/s) ; Kp réglé sur simulation (Q17–Q33).
- **Partie V (informatique)** : graphes en liste d'adjacence de tuples ; distance euclidienne (`math.sqrt`) ; stratégie gloutonne (voisin le plus proche de l'arrivée) : chemin (0,0)→(0,1)→(1,1)→(1,2)→(2,2), optimal ici mais sans garantie ; complexité O(n²m) ; `temps_accès_position` = parcours en largeur modifié (obstacles dynamiques) ; (2,2) atteint en t = 4 depuis (0,0) avec (1,2) bloquée à t = 2, 3 ; reconstruction du trajet par descente des temps d'accès (Q34–Q43).
- **Limites** : questions appuyées sur des figures/DR images non OCRisés (chronogramme DR1, profil figure 21, courbes DR5 pages 5–6/8, figure 25, figures 13/14, schémas-blocs figures 24/28/29, annexe 1, DR6) → méthodes données, valeurs déduites du texte ou lectures graphiques signalées ; voir la revue.

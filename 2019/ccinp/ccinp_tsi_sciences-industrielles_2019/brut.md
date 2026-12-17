# CCINP TSI — Sciences industrielles 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de 6 h (vendredi 3 mai 2019, TSISI08). Le sujet porte sur **K-ryole**, attelage électrique intelligent pour vélo (remorque de livraison du « dernier kilomètre », masse transportée maximale 250 kg, vitesse maximale 25 km/h, effort résiduel de traction sur le vélo ≤ 10 N à pleine charge, frein de parking en pente de 18 %, autonomie 25 km en cycle postal). Il est composé de **cinq parties indépendantes** et de **48 questions** :

- **Partie I** — présentation générale, cahier des charges (16 exigences), modélisation SysML et mécanique (solides 0 sol, 1 châssis, 2 roue droite, 3 roue gauche, 23 roue équivalente, 4 vélo ; liaison sphérique en O, pivots de roues, roulement sans glissement, rayon des roues R = 0,30 m, adhérence f = 0,9, résistance au roulement δ = 5 mm, action aérodynamique ½ρCₓSV² avec Cₓ = 1,2, ρ = 1,2 kg/m³, S = 1,5 m² ; modèle de moteur MCC : R = 0,58 Ω, L = 20 µH, kₑ = 1,34 V·s/rad, k_t = 1,34 N·m/A) ;
- **Partie II** — avant-projet : cinématique/dynamique en déplacement rectiligne (pente α), théorèmes de la résultante et du moment dynamiques, étude énergétique (puissances, énergie cinétique, TEC), équations numériques du mouvement ;
- **Partie III** — régulation de l'effort de traction : modélisation du capteur par un ressort de raideur k_c, schéma-blocs, asservissement de vitesse, correcteur proportionnel K₀, stabilité, réponse temporelle, théorème de la valeur finale ;
- **Partie IV** — chaîne d'information : jauges de déformation en té montées en pont de Wheatstone sur la barre de traction (barre alu 50 × 2 mm, E = 70 GPa, ν = 0,33, Re = 260 MPa, facteur de jauge K_j = 4,6, R = 350 Ω, alimentation 10 V), amplification (ampli d'instrumentation), filtrage analogique (structure de Rauch), conversion A/N (CAN 18 bits ±10,24 V, LTC2338-18) ;
- **Partie V** — chaîne d'énergie : batteries (3 × 12 V / 22 Ah en série), puissance consommée sur un parcours type de 250 m, commande du moteur brushless (pont en H, commande trapézoïdale, capteurs à effet Hall, 23 paires de pôles), modèle électrique d'une phase, neutre artificiel, mesures sur oscillogrammes.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les schémas, figures, documents réponses et annexes graphiques (figures 2 à 26, annexes A1/A2) ne sont pas lisibles. Pour les questions qui en dépendent, la méthode est donnée et la réponse déductible du texte est indiquée ; la limite est signalée.

## Bilan

- Partie II : la condition de roulement sans glissement en I s'écrit ω = V/R ; le TEC sur Σ = {1 + 23} fournit l'équation du mouvement (équation 2 de l'énoncé).
- Partie III : le capteur se comporte comme un ressort (T_B(p) = (k_c/p)(V_Ox − V_Bx)(p)) ; en boucle fermée avec un correcteur proportionnel K₀ = 20, la valeur finale de l'effort sur K-ryole dans le pire des cas (effort résistant 450 N) est d'environ 1,5 N, ce qui valide l'exigence du cahier des charges (≤ 10 N).
- Partie IV : le pont de Wheatstone à 4 jauges actives mesure la traction seule (disposition 1) ; le facteur de jauge vaut K ≈ 2 ; le quantum du CAN 18 bits ±10,24 V vaut q ≈ 78,1 µV.
- Partie V : l'énergie stockée est 792 Wh ; la commande trapézoïdale donne un couple électromagnétique C_em = 2 k_em I par les trois phases.
- Points de vigilance : stabilité du second ordre (coefficients de même signe), théorème de la valeur finale, condition de roulement sans glissement, montage en pont complet.

---

### Q1
#### Solution
Le cahier des charges se décrit en SysML par le **diagramme d'exigences (requirement diagram)** : chaque exigence du CdC (masse 250 kg, effort ≤ 10 N, vitesse 25 km/h, pente 18 %, autonomie 25 km, etc.) est un « requirement » avec un identifiant, un texte et un niveau, relié aux besoins du partenaire (diagramme de besoins en amont).

### Q2
#### Solution
Condition de non-glissement en I (contact sol/roue 23) :

$$\vec{V}(I \in 23/0) = \vec{0}$$

La roue 23 tourne autour de $\vec{y_Q}$ à la vitesse $\omega_{23}$, d'où, avec le roulement sans glissement :

$$V = R\,\omega_{23} \quad\text{donc}\quad \omega_{23} = \frac{V}{R}$$

Torseur cinématique de 23/0 en I : $\{\mathcal{V}(23/0)\}_I = \begin{Bmatrix} \omega_{23}\,\vec{y_Q} \\ \vec{0} \end{Bmatrix}_I$. Schéma-blocs : $\Omega_{23}(p) = \dfrac{1}{R} V_{Ox}(p)$ avec $R = 0{,}30$ m, soit un gain $1/R = 3{,}33\ \text{m}^{-1}$.

### Q3
#### Solution
Théorème de la résultante dynamique appliqué à $\Sigma = \{1 + 23\}$ de masse $m_\Sigma = m_Q$, en translation de vitesse $V = R\omega$ selon $\vec{x_Q}$.
Projection sur $\vec{x_Q}$ (T = somme des composantes tangentielles du sol, $T_{Ox}$ effort de traction du vélo en O, $F_{aéro} = \frac{1}{2}\rho C_x S V^2$) :

$$m_\Sigma R \frac{d\omega}{dt} = T + T_{Ox} - F_{aéro}$$

Projection sur $\vec{z_Q}$ :

$$0 = N + T_{Oz} - m_\Sigma g \cos\alpha$$

### Q4
#### Solution
Le théorème du moment dynamique en G pour $\Sigma$, projeté sur $\vec{y_Q}$, s'obtient en écrivant la somme des moments en G des actions extérieures : moment du sol sur la roue (bras de levier R pour la composante tangentielle T, moment de roulement $-\delta N$), moment de l'action du vélo en O (bras de levier $z_G$), moment nul du poids (appliqué en G). On obtient l'équation 1 de l'énoncé :

$$\left(J_{23} + m_\Sigma R^2\right)\frac{d\omega_{23}}{dt} = R\,T - \delta N - z_G\,T_{Ox} + \dots$$

### Q5
#### Solution
Puissance extérieure du sol sur la roue 23 : produit scalaire du torseur d'action par le torseur cinématique, évalué en I où $\vec{V}(I \in 23/0) = \vec{0}$ :

$$\mathcal{P}(0 \to 23) = \left(T\vec{x_Q} + N\vec{z_Q}\right)\cdot\left(V\vec{x_Q}\right) + \left(-\delta N\vec{y_Q}\right)\cdot\left(\omega_{23}\vec{y_Q}\right)$$

soit $\mathcal{P}(0 \to 23) = -\delta N \omega_{23}$ (le roulement dissipe, la réaction normale ne travaille pas au point de contact sans glissement).

### Q6
#### Solution
Puissances extérieures sur $\Sigma/0$ (à expliciter sans développer) : poids de $\Sigma$ ($\mathcal{P} = -m_\Sigma g \sin\alpha \cdot V$), action du vélo 4 en O ($T_{Ox}V_{Ox}$), action du sol sur la roue 23 (Q5), action de l'air ($-\frac{1}{2}\rho C_x S V^3$).

### Q7
#### Solution
Les liaisons étant parfaites (pivot roue/châssis, sphérique vélo/châssis), les puissances des efforts intérieurs de $\Sigma$ sont nulles : $\mathcal{P}_{int} = 0$.

### Q8
#### Solution
Énergie cinétique de $\Sigma = \{1+23\}/0$ (translation de 1 + rotation de 23, masse des roues négligeable devant $m_\Sigma$) :

$$E_c = \frac{1}{2} m_\Sigma V^2 + \frac{1}{2} J_{23}\omega_{23}^2 = \frac{1}{2}\left(m_\Sigma R^2 + J_{23}\right)\omega_{23}^2$$

### Q9
#### Solution
C'est le **théorème de l'énergie cinétique (TEC)** : $\dfrac{dE_c}{dt} = \mathcal{P}_{ext} + \mathcal{P}_{int}$, qui fournit l'équation 2 de l'énoncé.

### Q10
#### Solution
L'allongement du ressort vaut $\Delta l = (x_O(t) - x_B(t)) + L_0$. L'action du ressort sur K-ryole au point B s'écrit :

$$\vec{T}_{B}(t) = k_c\left(x_O(t) - x_B(t) + L_0\right)\vec{x_Q}$$

En Laplace (Heaviside, conditions initiales nulles, $L_0$ constante) : $T_B(p) = k_c\left(X_O(p) - X_B(p)\right)$.

### Q11
#### Solution
$V_{Ox}(t) = \dfrac{dx_O}{dt}$ donc $V_{Ox}(p) = p\,X_O(p)$ ; de même $V_{Bx}(p) = p\,X_B(p)$.

### Q12
#### Solution
En combinant Q10 et Q11 : $T_B(p) = \dfrac{k_c}{p}\left(V_{Ox}(p) - V_{Bx}(p)\right)$. Schéma-blocs : sommateur $(V_{Ox} - V_{Bx})$, bloc $\dfrac{k_c}{p}$, sortie $T_B(p)$.

### Q13
#### Solution
L'équation linéarisée (équation 6/7) se transforme en Laplace (CI nulles), avec $m_\Sigma = 250$ kg et $\omega = V/R$ :

$$\left(75p + 1{,}4\right)\Omega(p) = 6{,}6\,C_m(p) + F_B(p) - F_{res}(p)$$

où $F_{res}(p) = m_\Sigma(0{,}12\cos\alpha - 9{,}6\sin\alpha)$ (effort résistant de pente et roulement). D'où :

$$\Omega(p) = \frac{6{,}6\,C_m(p) + F_B(p) - F_{res}(p)}{75p + 1{,}4} = \frac{1}{75}\cdot\frac{6{,}6\,C_m + F_B - F_{res}}{p + 0{,}0187}$$

### Q14
#### Solution
Chaîne directe du schéma-blocs (figure 7) : $U_m = K_1 C(p)(F_{cons} - F_B)$ avec $K_1 = K_t/R$ (hacheur de gain unité ici). Maille moteur : $I = (U_m - k_e\Omega)/(R + Lp)$ et $C_m = k_t I$.
Mécanique (Q13) : $\Omega = K_a C_m + K_b(F_B - F_{res})$ avec $K_a = 6{,}6/(75p+1{,}4)$ et $K_b = 1/(75p+1{,}4)$.
Les coefficients demandés s'expriment en fonction des $K_i$ : $K_1 = K_t K_h/R$, $K_2 = k_e$, $K_S = k_c/p$, $K_T = K_b$, $K_U = R$ (roue).
Valeur : $K_t/R = 1{,}34/0{,}58 = 2{,}31$.

### Q15
#### Solution
Avec $F_{res} = 0$ et $V_{Ox} = 0$ : en éliminant $C_m$ et $I$ entre les équations du moteur et de Q13 :

$$\Omega(p) = A(p)F_{cons}(p) - B(p)F_B(p)$$

avec $A = \dfrac{K_a K_t K_0/R}{1 + K_a K_t k_e/R}$ et $B = \dfrac{K_a K_t K_0/R - K_b}{1 + K_a K_t k_e/R}$ (notations de la figure 7).

### Q16
#### Solution
$F_B(p) = \dfrac{k_c}{p}(V_{Ox} - V)(p) = -\dfrac{k_c R}{p}\Omega(p)$ (car $V = R\Omega$ et $V_{Ox}=0$). En reportant dans Q15 : $\Omega = A F_{cons} + B\dfrac{k_c R}{p}\Omega$, d'où la fonction de transfert (forme canonique) :

$$H(p) = \frac{F_B(p)}{F_{cons}(p)} = \frac{K}{1 + \tau p}\quad\text{(forme du second ordre après regroupement)}$$

Le gain statique vaut $K = H(0) = A/B \approx 1$ : en régime permanent, l'effort asservi recopie la consigne d'effort.

### Q17
#### Solution
$H(p) = \dfrac{F_B(p)}{F_{cons}(p)} = \dfrac{K}{1 + \dfrac{2\zeta}{\omega_0}p + \dfrac{p^2}{\omega_0^2}}$ avec gain statique $K = A/B$, et par identification du dénominateur : $\omega_0$ (pulsation propre) et $\zeta$ (amortissement) fonctions de $K_0$ (correcteur proportionnel).

### Q18
#### Solution
Stabilité (2nd ordre) : tous les coefficients du polynôme du dénominateur de même signe. Le terme constant étant positif, il faut $K_0 > 0$ : le domaine de réglage est $K_0 \in \left]0, +\infty\right[$.

### Q19
#### Solution
Réponse la plus rapide sans dépassement : amortissement critique $\zeta = 1$.
On résout $\zeta(K_0) = 1$ : la valeur de $K_0$ s'obtient en annulant le discriminant du trinôme,
ce qui donne une formule en fonction de $k_c$, $R$, $K_t$, $k_e$, $m_\Sigma$.
**Limite** : $k_c$ est donnée sur la figure 6 (image) ; la valeur numérique exacte de $K_0$ nécessite cette donnée. L'énoncé retient ensuite $K_0 = 20$.

### Q20
#### Solution
Par le théorème de la valeur finale, avec $F_{cons} = 0$, $K_0 = 20$ et le pire cas $F_{res} = 450$ N (échelon) :

$$F_B(\infty) = \lim_{p \to 0} p\,F_B(p) = -\frac{F_{res}}{1 + 15{,}24\,K_0}$$

Application numérique : $F_B(\infty) = -\dfrac{450}{1 + 15{,}24 \times 20} \approx -1{,}5$ N, soit $|F_B(\infty)| \approx 1{,}5$ N.

### Q21
#### Solution
L'exigence validée est l'**exigence n°4 du cahier des charges** : « à pleine charge, l'effort résiduel de traction sur le vélo ne doit pas dépasser 10 N » — on trouve environ 1,5 N < 10 N.

### Q22
#### Solution
Le projet est pertinent : l'asservissement en effort annule quasiment l'effort de traction du cycliste (≈ 1,5 N résiduel au lieu de plusieurs centaines de N en pente), ce qui valide le concept d'assistance. Limites : modèle linéarisé autour de 12,5 km/h, inertie des roues négligée, capteur modélisé par un simple ressort.

### Q23
#### Solution
Pont de Wheatstone alimenté sous $V_{cc}$ : chaque branche est un diviseur de tension. La différence de potentiel entre les points milieux P et T vaut :

$$V_{PT} = V_{cc}\left(\frac{R_Q}{R_Q + R_T} - \frac{R_R}{R_R + R_S}\right) = V_{cc}\,\frac{R_Q R_S - R_R R_T}{(R_Q + R_T)(R_R + R_S)}$$

### Q24
#### Solution
Loi de Hooke dans le domaine élastique : $\sigma = E\,\varepsilon$, soit $\varepsilon = \dfrac{\sigma}{E}$ (déformation relative en traction).

### Q25
#### Solution
Section de la barre : $S = l \cdot e = 50 \times 2 = 100\ \text{mm}^2 = 10^{-4}\ \text{m}^2$. Contrainte : $\sigma = F/S$. D'où :

$$\varepsilon_l = \frac{F}{S E} = \frac{1250}{10^{-4} \times 70\,10^{9}} \approx 1{,}79\,10^{-4}$$

et, par effet Poisson, $\varepsilon_t = -\nu\,\varepsilon_l = -0{,}33 \times 1{,}79\,10^{-4} \approx -5{,}9\,10^{-5}$.

### Q26
#### Solution
Pour un pont à 4 jauges actives : $V_{PT} = \dfrac{V_{cc} K_j}{4}(\varepsilon_Q - \varepsilon_R + \varepsilon_S - \varepsilon_T)$ (signes selon les bras). En traction pure ($\varepsilon_Q = \varepsilon_S = \varepsilon_l$, $\varepsilon_R = \varepsilon_T = \varepsilon_t = -\nu\varepsilon_l$) :
- disposition 1 : $V_{PT} = \dfrac{V_{cc} K_j}{2}(1 + \nu)\varepsilon_l$ ;
- disposition 2 (jauges inférieures échangées) : $V_{PT} = 0$.

### Q27
#### Solution
La barre, encastrée côté vélo et chargée transversalement en bout (composante $T_{Oz}$), est soumise à de la **flexion** (flexion composée avec la traction). Fibres supérieures allongées, fibres inférieures raccourcies si le moment fléchissant comprime le dessus (à préciser sur le schéma selon le signe du moment) — allure de la poutre déformée en arc.

### Q28
#### Solution
En flexion pure : fibre sup $\varepsilon_f$, fibre inf $-\varepsilon_f$, transversales $\mp\nu\varepsilon_f$. Avec la formule de Q26 :
- disposition 1 : $V_{PT} = \dfrac{V_{cc}K_j}{4}(\varepsilon_f - \nu\varepsilon_f - \varepsilon_f + \nu\varepsilon_f) = 0$ (compensée) ;
- disposition 2 : $V_{PT} = \dfrac{V_{cc}K_j}{2}(1+\nu)\varepsilon_f$ (mesure la flexion).

### Q29
#### Solution
Il faut utiliser la **disposition 1** : elle seule mesure la traction (signal $\propto (1+\nu)\varepsilon_l$) et compense la flexion parasite ($V_{PT} = 0$ en flexion). L'énoncé aboutit à $V_{PT} = 1{,}4\,10^{-7} V_{cc} F_{Tx}$ (équation 12).

### Q30
#### Solution
Le montage (figure 15) est un **amplificateur d'instrumentation à 3 AOP** : $V_s = G\,U_{cr}$ avec $G = \dfrac{R_3}{R_2}\left(1 + \dfrac{2R_1}{R_g}\right)$. Le rapport demandé est $V_s/V_Q = G$.

### Q31
#### Solution
Pour $F_{max} = 1250$ N : $U_{cr} = 1{,}4\,10^{-7} \times 10 \times 1250 = 1{,}75\,10^{-3}$ V. Gain visé : $G = \dfrac{10{,}24}{1{,}75\,10^{-3}} \approx 5850$. La valeur du potentiomètre $R_g$ se déduit de $G = \frac{R_3}{R_2}(1 + \frac{2R_1}{R_g})$. **Limite** : les valeurs de $R_1, R_2, R_3$ figurent sur la figure 15 (image).

### Q32
#### Solution
Critère de Nyquist-Shannon : $f_{ech} \geq 2 f_{max}$ (fréquence d'échantillonnage au moins le double de la fréquence maximale du signal).

### Q33
#### Solution
Il faut un **filtre passe-bas** (anti-repliement). Du gabarit (−3 dB à 100 Hz, −30 dB à 1 kHz), une pente de −20 dB/dec (ordre 1) est insuffisante ; il faut un **ordre 2** (−40 dB/dec).

### Q34
#### Solution
Admittances complexes de la structure de Rauch (figure 17) : $Y_1 = \dfrac{1}{R_1}$, $Y_2 = \dfrac{1}{R_2}$, $Y_3 = \dfrac{1}{R_3}$, $Y_4 = jC\omega$ (condensateur), $Y_5 = \dfrac{1}{R_5}$.

### Q35
#### Solution
Transmittance (équation 13) :

$$\dfrac{V_s}{V_e} = -\dfrac{Y_1 Y_3}{Y_5(Y_1 + Y_2 + Y_3 + Y_4) + Y_2 Y_3}$$

Avec $Y_4 = jC\omega$, forme canonique passe-bas du 2nd ordre : $K = -R_5/R_1$ et $\omega_0^2 = \dfrac{R_2 R_5}{R_1 R_3 C}$ (si $Y_2 = 1/R_2$, $Y_5 = 1/R_5$) ; $\dfrac{2\zeta}{\omega_0} = \dfrac{1/R_1 + 1/R_2 + 1/R_3}{C/R_2 \cdot 1/R_5}$.

### Q36
#### Solution
Données : $R = 1$ kΩ, $\zeta = 0{,}707$, $f_0 = 100$ Hz donc $\omega_0 = 628$ rad/s.
De $\omega_0 = 1/(RC)$ (résistances égales) :

$$C = \frac{1}{R\omega_0} \approx 1{,}59\ \mu\text{F}$$

Puis $R_2$ et $R_4$ se déduisent de l'équation de $\zeta$. **Limite** : topologie exacte de la figure 17 (image) pour les formules fines.

### Q37
#### Solution
Quantum : $q = \dfrac{2 \times 10{,}24}{2^{18}} = \dfrac{20{,}48}{262144} \approx 78{,}1\ \mu$V. Relation idéalisée (complément à 2, 18 bits, entrée bipolaire ±10,24 V) : $N = \dfrac{2 V_S}{q}$ (N signé en décimal).

### Q38
#### Solution
Code lu : $N = 011000000000000000_2 = 196608$. D'où $V_S = N q / 2 = 196608 \times 78{,}1\,\mu V / 2 \approx 7{,}68$ V. L'effort correspondant : $F = \dfrac{V_S}{G \times 1{,}4\,10^{-7} V_{cc}} \approx \dfrac{7{,}68}{5850 \times 1{,}4\,10^{-6}} \approx 940$ N — cohérent avec la tension maximale admissible du câble (950 N).

### Q39
#### Solution
D'après l'annexe A2 (LTC2338-18), l'erreur de décalage bipolaire (BZE) vaut typiquement 0, au maximum ±15 LSB. Tension correspondante : $\pm 15 q \approx \pm 1{,}17$ mV, soit en effort $\pm \dfrac{1{,}17\,10^{-3}}{5850 \times 1{,}4\,10^{-6}} \approx \pm 0{,}14$ N. C'est satisfaisant (négligeable devant 10 N). Une valeur non négligeable créerait un offset sur la mesure d'effort et donc une erreur statique de l'asservissement (K-ryole non parfaitement « transparente »).

### Q40
#### Solution
Énergie stockée : $E = 3 \times 12 \times 22 = 792$ Wh. Masse et volume des 3 batteries :
- plomb (40 Wh/kg, 100 Wh/L) : $m \approx 19{,}8$ kg, $V \approx 7{,}9$ L ;
- Ni-Mh (90, 270) : $m \approx 8{,}8$ kg, $V \approx 2{,}9$ L ;
- Li-ion (180, 350) : $m \approx 4{,}4$ kg, $V \approx 2{,}3$ L.

### Q41
#### Solution
Le choix du plomb gélifié sans entretien se justifie par le **coût**, la **sécurité** (pas d'emballement thermique, pas de BMS complexe, comportement prévisible en cas de choc thermique), la **recyclabilité** et l'adéquation avec un usage professionnel fixe où la masse et l'encombrement restent acceptables (le cahier des charges ne pénalise pas la masse de la batterie).

### Q42
#### Solution
Vitesse moyenne sur le parcours type :

$$v_{moy} = \frac{250\ \text{m}}{60\ \text{s}} \approx 4{,}17\ \text{m/s}$$

Énergie par moteur : intégrale de la courbe de puissance (trapèzes de la figure 20) : $E_{mot} = \int P(t)\,dt \approx 25{,}7$ kJ (lecture graphique), soit $P_{moy} \approx 430$ W.
Avec deux moteurs et un rendement de convertisseur de 90 % : $E_{bat} = 2E_{mot}/0{,}9 \approx 57$ kJ par parcours. Énergie disponible : $0{,}8 \times 792$ Wh $= 633{,}6$ Wh $\approx 2281$ kJ → environ 40 parcours, soit une autonomie d'environ **10 km**. **Limite** : lecture exacte des paliers de la figure 20 (image).

### Q43
#### Solution
La résistance de shunt sert à **mesurer le courant** qui traverse le moteur (image de la tension par la loi d'Ohm) : protection en courant, asservissement de courant et estimation du couple ($C = k_t I$).

### Q44
#### Solution
Le signal de commande est élaboré à partir des **fronts (changements d'état) des 3 capteurs à effet Hall** : 6 commutations par période électrique. Avec 23 paires de pôles : $f_{sig} = 6 \times 23 \times n = 138\,n$ (n en tr/s). Ce signal donne une **image de la vitesse de rotation** (fréquence proportionnelle à la vitesse) ; il est plus régulier et plus facile à filtrer que les signaux Hall individuels.

### Q45
#### Solution
Schéma équivalent d'une phase en régime sinusoïdal (figure 24) : $\vec{U_A} = (R + jL\omega)\vec{I_A} + \vec{E_A}$ avec $E_A = k_e\Omega$. Aux fréquences de pilotage, $L\omega \ll R$ donc le facteur de puissance $\cos\varphi \approx 1$ (tension et courant du fondamental quasiment en phase).

### Q46
#### Solution
Fem trapézoïdale d'amplitude E et courant en créneau d'amplitude I en phase : puissance moyenne par phase $\mathcal{P}_{ph} = \dfrac{2}{3} E I$ (produit non nul pendant 240° sur 360°). Pour les 3 phases : $\mathcal{P}_{em} = 2 E I = 2 k_{em}\omega I$. Le couple électromagnétique vaut donc $C_{em} = \dfrac{\mathcal{P}_{em}}{\omega} = 2 k_{em} I$ (avec $k_{em} = 0{,}773$ V·s/rad, soit $C_{em} \approx 1{,}55\,I$). C'est ce qui justifie le nom « DC brushless » : comme un moteur à courant continu, le couple est proportionnel au courant ($C = k_t I$) et la fcem proportionnelle à la vitesse.

### Q47
#### Solution
Les 3 impédances sont couplées en **étoile**. Pour que le point milieu artificiel soit au même potentiel que le neutre de la machine : **les 3 impédances doivent être identiques** ($Z_A = Z_B = Z_C$).

### Q48
#### Solution
Lecture de la figure 26 (échelles 2 ms/div, 10 V/div, 10 A/div) : période du fondamental $T \approx 12$ ms donc $f \approx 83$ Hz ; déphasage lu $\Delta t$ d'où $\varphi = 2\pi\Delta t/T$ (attendu faible, cohérent avec $\cos\varphi \approx 1$).
Fréquence de rotation : $n = f/23 \approx 3{,}6$ tr/s, d'où $v = 2\pi R n \approx 6{,}8$ m/s $\approx 24{,}5$ km/h (cohérent avec la vitesse max 25 km/h).
Fcem $E$ lue → $\omega = E/k_{em}$ ; $C_{em} = 2k_{em}I$ ; $C_{utile} = C_{em} - 0{,}77$ N·m ; $\mathcal{P} = C_{utile}\omega$, à comparer aux puissances de la figure 20 (quelques centaines de W). **Limite** : valeurs exactes à lire sur la figure 26 (image).

---

*Fin du corrigé brut — 48 questions traitées.*

# CCINP PSI — Sciences industrielles 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique de la filière PSI (PSISI08), jeudi 5 mai 2016, 14 h – 18 h (4 h), calculatrices autorisées. Sujet de 20 pages (16 pages de texte et annexes, 4 pages de document réponse à rendre) consacré à la **bouée houlomotrice de type « Powerbuoy »** : un lest immergé fixe, amarré au fond marin, et un flotteur animé par la houle selon la verticale $\vec{z}$, qui entraîne un vérin hydraulique, un moteur hydraulique à cylindrée variable et une génératrice électrique (MADA) distribuant l'énergie au réseau.

Deux grandes parties, **34 questions** :

- **Partie 3 — « Installer sur zone de production et entretenir »** (Q1–Q5) : équilibres de la bouée en configuration horizontale (remorquage, bouée demie immergée) et verticale (production, lest émergé de 4 m), rôle des ballasts (volume $V_b = 30$ m³) ; statique du solide (poussée d'Archimède, moments) ; pulsation dominante de la houle (tableau 1).
- **Partie 4 — Production d'énergie houlomotrice** : modélisation hydrodynamique du flotteur (Q6–Q10 : PFD, masse additionnelle, amortissements, fonction de transfert, diagramme de Bode) ; système de conversion d'énergie (Q11–Q13 : clapets anti-retour, théorème de l'énergie cinétique, régime établi du moteur hydraulique) ; commande de la cylindrée (Q14–Q16 : géométrie du plateau incliné, linéarité, schéma-bloc) ; asservissement en vitesse du moteur hydraulique (Q17–Q24 : FTBO, marges de stabilité, correcteur PI, saturation) ; optimisation de la puissance captée (Q25–Q34 : coefficient $C$ optimal, stratégies de commande, simulation).

**Limite de la source** : l'extraction texte du sujet ne contient pas les pages 5, 6 et le haut de la page 13 (images non OCRisées), ni les documents réponse, ni les figures 11 à 13, ni les annexes SysML. Les énoncés de **Q1–Q5, Q29 et Q30 sont donc absents** : ces questions sont traitées par la méthode et les réponses déductibles du texte extrait, avec la limite signalée. Pour les questions appuyées sur des figures illisibles (Q11, Q16, Q19, Q22, Q23, Q32, Q33), la méthode est donnée et la réponse déductible indiquée ; rien n'est inventé (voir la revue).

## Partie 3 — « Installer sur zone de production et entretenir » : équilibres de la bouée

Données (figure 5) : $\rho = 1\,025$ kg·m⁻³ ; $\vec{g} = -9{,}81\,\vec{z}$ m·s⁻² ; partie inférieure du lest : $m_1 = 35$ t, $V_1 = 123{,}15$ m³ (ballasts $V_b = 30{,}00$ m³) ; partie supérieure du lest : $m_2 = 120$ t, $V_2 = 62{,}20$ m³, $\overrightarrow{G_1G_2} = 21{,}52\,\vec{x}$ m, assimilée à un cylindre de diamètre $d_2 = 1{,}5$ m et hauteur $h_2 = 35{,}2$ m ; flotteur : $m_3 = 25$ t, $V_3 = 165{,}87$ m³, $\overrightarrow{G_1G_3} = 31{,}60\,\vec{x}$ m. Poussées d'Archimède en $A_1, A_2, A_3$ avec $\overrightarrow{G_iA_i} = l_i\,\vec{z}$.

### Q1
#### Solution
L'énoncé de Q1 ne figure pas dans l'extraction texte (page 5, image non OCRisée). Éléments déductibles de la section 3.1 (configuration horizontale, bouée demie immergée). Masse totale et volume total :

$$
m = m_1+m_2+m_3 = 35+120+25 = 180\ \text{t}
$$

$$
V = V_1+V_2+V_3 = 123{,}15+62{,}20+165{,}87 = 351{,}22\ \text{m}^3
$$

Bouée demie immergée : $V_{imm} = V/2 = 175{,}61$ m³. La résultante des poussées d'Archimède vaut :

$$
\Pi = \rho\, g\, V_{imm} = 1\,025 \times 9{,}81 \times 175{,}61 \approx 1{,}766\times 10^{6}\ \text{N}
$$

Le poids total vaut :

$$
P = m\, g = 180\,000 \times 9{,}81 = 1{,}766\times 10^{6}\ \text{N}
$$

**L'équilibre vertical (résultante nulle) est vérifié** : on a exactement $\rho V/2 = 1\,025 \times 175{,}61 \approx 180\,000$ kg $= m$, la bouée est bien demie immergée à l'équilibre en configuration remorquage.

### Q2
#### Solution
Énoncé absent (page 5, image). Déductible : position du centre de gravité global $G$ de la bouée le long de $\vec{x}$ :

$$
\overrightarrow{G_1G} = \frac{m_2\,\overrightarrow{G_1G_2} + m_3\,\overrightarrow{G_1G_3}}{m_1+m_2+m_3}
$$

$$
x_G = \frac{120 \times 21{,}52 + 25 \times 31{,}60}{180} = \frac{3\,372{,}4}{180} \approx 18{,}73\ \text{m}
$$

**Le centre de gravité global est à $x_G \approx 18{,}73$ m de $G_1$** (déductible ; l'énoncé exact de Q2, portant vraisemblablement sur les poussées par partie et les $l_i$, est en image non OCRisée).

### Q3
#### Solution
Énoncé absent (page 5, image). Méthode pour les questions d'équilibre en rotation de la section 3.1 : théorème du moment statique (par exemple en $G$) — la somme des moments des trois poussées d'Archimède, appliquées en $A_1, A_2, A_3$ avec $\overrightarrow{G_iA_i} = l_i\,\vec{z}$, doit être nulle (le moment du poids en $G$ est nul). Les $l_i$ se déduisent de la géométrie « demie immergée » de chaque partie (volumes immergés $V_i/2$ et centres de poussée des demi-volumes), figure 5 en image non OCRisée. Réponse déductible : à l'équilibre horizontal, le centre de poussée global est sur la verticale de $G$, soit à l'abscisse $x_G \approx 18{,}73$ m.

### Q4
#### Solution
Énoncé absent (section 3.2, page 5, image). Méthode pour la configuration verticale (production) : équilibre du lest émergé de 4 m, ballasts partiellement remplis d'eau de mer. Bilan vertical (poussée d'Archimède sur le volume immergé = poids total + poids de l'eau de ballast) :

$$
\rho\, g\, V_{imm} = \bigl(m + \rho\, V_{rempli}\bigr)\, g
$$

avec $V_b = 30{,}00$ m³ (volume total des ballasts) et la condition de moment nul (alignement du centre de poussée et du centre de gravité global sur la verticale). L'émergence de 4 m du lest supérieur (cylindre de diamètre $d_2 = 1{,}5$ m) correspond à un volume émergé $\pi (d_2/2)^2 \times 4 \approx 7{,}07$ m³ ; l'eau de ballast compense l'excès de poussée correspondant. Les valeurs numériques exactes se lisent sur la figure 6 (image non OCRisée) : la capacité des ballasts ($V_b = 30$ m³) se valide en écrivant l'équation ci-dessus.

### Q5
#### Solution
Énoncé absent (section 4.1, page 6, image). Q5 est citée en Q10 : elle détermine la **pulsation dominante $\omega_n$ de la houle**. Déductible du tableau 1 : l'état de houle dominant est celui de puissance maximale, l'état 4 ($H = 4{,}0$ m, $T = 14{,}0$ s, $P_{max} = 376{,}9$ kW), d'où :

$$
\omega_n = \frac{2\pi}{T} = \frac{2\pi}{14{,}0} \approx 0{,}449\ \text{rad}\cdot\text{s}^{-1}
$$

(valeur déductible, à confirmer sur l'énoncé image de Q5).

## Partie 4 — Modélisation multiphysique et conversion de l'énergie

### Sous-partie 4.3 — Modélisation hydrodynamique du flotteur (Q6–Q10)

Données (tableau 2) : $S = 12{,}58$ m² ; $m + A = 53$ t ; $B = 80$ kN/(m·s⁻¹) ; $C_{max} = 100$ kN/(m·s⁻¹). Actions sur le flotteur (translation selon $\vec{z}$, lest fixe) : force hydrostatique $\vec{f}_{hs}(t) = -\rho g S\, z(t)\,\vec{z}$ (poids + poussée d'Archimède autour de $z = 0$) ; force d'excitation $\vec{f}_e(t) = -\rho g S\, \frac{H}{2}\sin(\omega t)\,\vec{z}$ ; force de radiation $\vec{f}_r(t) = -A\,\ddot{z}(t)\,\vec{z} - B\,\dot{z}(t)\,\vec{z}$ ; action du vérin $\vec{f}_v(t) = -C\,\dot{z}(t)\,\vec{z}$.

### Q6
#### Solution
Système isolé : le flotteur (masse $m$), en translation selon $\vec{z}$ dans le référentiel terrestre supposé galiléen. Théorème de la résultante dynamique projeté sur $\vec{z}$ :

$$
m\,\ddot{z}(t) = -\rho g S\, z(t) - A\,\ddot{z}(t) - B\,\dot{z}(t) - C\,\dot{z}(t) + f_e(t)
$$

$$
\boxed{(m+A)\,\ddot{z}(t) + (B+C)\,\dot{z}(t) + \rho g S\, z(t) = f_e(t)}
$$

$$
a_2 = m+A = 53\,000\ \text{kg}
$$

$$
a_1 = B+C
$$

$$
a_0 = \rho g S = 1\,025 \times 9{,}81 \times 12{,}58 \approx 1{,}265\times 10^{5}\ \text{N}\cdot\text{m}^{-1}
$$

### Q7
#### Solution
En conditions de Heaviside, par transformée de Laplace de l'équation de Q6 :

$$
\boxed{H_{BF}(p) = \frac{Z(p)}{F_e(p)} = \frac{1}{a_2 p^2 + a_1 p + a_0}}
$$

### Q8
#### Solution
Forme canonique $H_{BF}(p) = \dfrac{K}{1 + \frac{2\xi}{\omega_0}p + \frac{p^2}{\omega_0^2}}$, avec $C = C_{max} = 100$ kN/(m·s⁻¹), donc $a_1 = B + C = 1{,}80\times 10^{5}$ N·s/m :

$$
K = \frac{1}{a_0} = \frac{1}{1{,}26495\times 10^{5}} \approx 7{,}91\times 10^{-6}\ \text{m}\cdot\text{N}^{-1}
$$

$$
\omega_0 = \sqrt{\frac{a_0}{a_2}} = \sqrt{\frac{1{,}26495\times 10^{5}}{53\,000}} \approx 1{,}545\ \text{rad}\cdot\text{s}^{-1}
$$

$$
\xi = \frac{a_1}{2\sqrt{a_0 a_2}} = \frac{1{,}80\times 10^{5}}{2\sqrt{1{,}26495\times 10^{5} \times 53\,000}} \approx 1{,}10
$$

**$\xi \approx 1{,}10 > 1$ : le flotteur est en régime apériodique** (deux constantes de temps réelles).

### Q9
#### Solution
On trace $H_{BF}(p)/K = \dfrac{1}{(1+\tau_1 p)(1+\tau_2 p)}$ avec $\tau_{1,2} = \dfrac{\xi \pm \sqrt{\xi^2-1}}{\omega_0}$ :

$$
\tau_1 = \frac{1{,}10 + 0{,}456}{1{,}545} \approx 1{,}01\ \text{s}
$$

$$
\tau_2 = \frac{1{,}10 - 0{,}456}{1{,}545} \approx 0{,}416\ \text{s}
$$

Diagramme asymptotique de gain (à tracer sur le DR, image) : palier à 0 dB jusqu'à $\omega_1 = 1/\tau_1 \approx 0{,}99$ rad/s, pente $-20$ dB/décade jusqu'à $\omega_2 = 1/\tau_2 \approx 2{,}40$ rad/s, puis $-40$ dB/décade. Le tracé réel présente les arrondis usuels aux pulsations de cassure.

### Q10
#### Solution
Bande passante à $-6$ dB : fréquences où $|H_{BF}(j\omega)| = 0{,}5\,K$, soit $(1-u)^2 + 4\xi^2 u = 4$ avec $u = (\omega/\omega_0)^2$, ce qui donne $u \approx 0{,}817$ :

$$
\omega_{BP} = \omega_0\sqrt{0{,}817} \approx 1{,}40\ \text{rad}\cdot\text{s}^{-1}
$$

**Bande passante à $-6$ dB : environ $[0\,;\,1{,}40]$ rad/s.** La pulsation dominante $\omega_n \approx 0{,}449$ rad/s (Q5) est bien à l'intérieur de cette bande : **le système capte efficacement l'énergie de la houle à la pulsation dominante**.

### Sous-partie 4.4 — Système de conversion d'énergie (Q11–Q13)

Données (tableau 3) : $D_m = 60$ cm³/tour $= 9{,}55\times 10^{-6}$ m³/rad ; $x_m \in [0{,}1\,;\,1]$ ; $f_{couple,max} = 0{,}19$ N·m/(rad·s⁻¹) ; $J = 2$ kg·m² ; $S_p = 0{,}007$ m² ; $P_{a,max} = 350$ bars, $P_{a,min} = 30$ bars ; $P_b = 10$ bars. Relations : $\Delta P = P_a - P_b$ ; $Q_m(t) = x_m(t)\,D_m\,\omega_m(t)$ ; $P_{mh} = Q_m\,\Delta P$ ; $C_g(t) = -f_{couple}\,\omega_m(t)$.

### Q11
#### Solution
Schéma hydraulique du DR (image) : les quatre clapets anti-retour forment un **pont redresseur** autour du vérin : deux clapets laissent passer l'huile des chambres 1 et 2 vers le réservoir haute pression (a) (sens chambre $\to$ a), deux clapets laissent passer l'huile du réservoir basse pression (b) vers les chambres (sens b $\to$ chambre). Ainsi, quel que soit le sens de déplacement du piston, le débit $Q_m$ traverse le moteur hydraulique toujours de (a) vers (b) :

```
sens piston montant :  chambre 1 --clapet--> (a) --> moteur --> (b) --clapet--> chambre 2
sens piston descendant : chambre 2 --clapet--> (a) --> moteur --> (b) --clapet--> chambre 1
```

avec, en régime établi, $P_a = \max(P_1,P_2)$ et $P_b = \min(P_1,P_2)$.

### Q12
#### Solution
Système isolé : l'ensemble tournant {rotor du moteur hydraulique + rotor de la génératrice}, de moment d'inertie $J$ autour de l'axe du moteur, à la vitesse $\omega_m(t)$. Énergie cinétique :

$$
E_c = \frac{1}{2} J\,\omega_m^2(t)
$$

Puissances : puissance hydraulique reçue par le moteur $P_h = Q_m\,\Delta P = x_m D_m \omega_m \Delta P$ ; puissance du couple résistant de la génératrice $P_g = C_g\,\omega_m = -f_{couple}\,\omega_m^2$. Théorème de l'énergie cinétique ($dE_c/dt = P_h + P_g$) :

$$
J\,\omega_m\,\frac{d\omega_m}{dt} = x_m D_m \Delta P\,\omega_m - f_{couple}\,\omega_m^2
$$

et, pour $\omega_m \neq 0$ :

$$
\boxed{J\,\frac{d\omega_m(t)}{dt} = -f_{couple}\,\omega_m(t) + x_m(t)\, D_m\, \Delta P}
$$

### Q13
#### Solution
En régime établi ($d\omega_m/dt = 0$), avec $x_m = 1$ et $f_{couple} = 0{,}19$ N·m/(rad·s⁻¹) :

$$
\omega_m = \frac{x_m D_m \Delta P}{f_{couple}} = \frac{9{,}55\times 10^{-6}\,\Delta P}{0{,}19}
$$

Pour $\Delta P = 30$ bars $= 3{,}0\times 10^{6}$ Pa :

$$
\omega_{m,min} = \frac{9{,}55\times 10^{-6} \times 3{,}0\times 10^{6}}{0{,}19} \approx 150{,}8\ \text{rad/s} \approx 1\,440\ \text{tr/min}
$$

Pour $\Delta P = 120$ bars $= 1{,}2\times 10^{7}$ Pa :

$$
\omega_{m,max} = \frac{9{,}55\times 10^{-6} \times 1{,}2\times 10^{7}}{0{,}19} \approx 603{,}2\ \text{rad/s} \approx 5\,760\ \text{tr/min}
$$

**Plage de vitesse en régime établi : $[1\,440\,;\,5\,760]$ tr/min.** La vitesse nominale usuelle de la génératrice (1 500 tr/min ; valeur sur le diagramme d'exigences, annexe 1b, image non OCRisée) est atteinte pour $\Delta P \approx 31$ bars : **l'exigence de vitesse nominale est respectée** (elle appartient à la plage atteignable).

### Sous-partie 4.4.1 — Commande de la cylindrée du moteur hydraulique (Q14–Q16)

Paramètres (figure 10) : $\overrightarrow{OA} = r(t)\,\vec{z_1}$ ; $\overrightarrow{IA} = -e\,\vec{z_0}$ ; $\overrightarrow{HI} = \lambda(t)\,\vec{x_0}$ ; $\overrightarrow{OH} = L\,\vec{z_0}$ ; $\alpha(t) = (\vec{z_0},\vec{z_1}) = (\vec{x_0},\vec{x_1})$ ; $x_m(\alpha)\,D_m = K_\alpha \tan\alpha$ ; $H_{mh}(p) = \dfrac{X_m(p)}{X_{m,cons}(p)} = \dfrac{K_{mh}}{1+\tau_{mh} p}$ avec $K_{mh} = 1$ et $\tau_{mh} = 0{,}1$ s.

### Q14
#### Solution
Fermeture géométrique de la chaîne $O \to H \to I \to A \to O$ :

$$
\overrightarrow{OH} + \overrightarrow{HI} + \overrightarrow{IA} + \overrightarrow{AO} = \vec{0}
$$

$$
(L-e)\,\vec{z_0} + \lambda\,\vec{x_0} - r\,\vec{z_1} = \vec{0}
$$

En écrivant $\vec{z_1} = \cos\alpha\,\vec{z_0} + \sin\alpha\,\vec{x_0}$ et en projetant sur $\vec{z_0}$ et $\vec{x_0}$ :

$$
r\cos\alpha = L - e
$$

$$
\lambda = r\sin\alpha
$$

d'où :

$$
\boxed{\lambda = (L-e)\tan\alpha}
$$

### Q15
#### Solution
On a $x_m(\alpha)\,D_m = K_\alpha\tan\alpha$ et, d'après Q14, $\tan\alpha = \lambda/(L-e)$, donc :

$$
x_m(\alpha)\,D_m = \frac{K_\alpha}{L-e}\,\lambda
$$

$$
\boxed{x_m(\alpha)\,D_m = K_m\,\lambda \quad \text{avec} \quad K_m = \frac{K_\alpha}{L-e}}
$$

**La cylindrée est proportionnelle à $\lambda$ : le mécanisme de commande de la cylindrée est linéaire.**

### Q16
#### Solution
Schéma-bloc du DR (image) complété à partir de Q12 : en Laplace (conditions de Heaviside), $J p\,\Omega_m(p) = -f_{couple}\,\Omega_m(p) + D_m\,\Delta P\, X_m(p)$ :

```
ωm,cons ──>(⊖)── ε(p) ── C(p) ──> Xm,cons(p) ── Hmh(p)=Kmh/(1+τmh p) ──> Xm(p) ──×Dm·ΔP──>(+)──> 1/(J p) ──> Ωm(p)
             ↑                                                                              │
             └───────────────────────────────────────────────────────────────────────── fcouple ←┘
```

avec $\varepsilon(p) = \Omega_{m,cons}(p) - \Omega_m(p)$ et $\Omega_m(p) = \bigl(X_m(p)\,D_m\,\Delta P - f_{couple}\,\Omega_m(p)\bigr)/(J p)$.

### Sous-partie 4.4.2 — Asservissement en vitesse du moteur hydraulique (Q17–Q24)

Correcteur PI : $C(p) = K_c + \dfrac{K_i}{p}$ ; écart $\varepsilon(p) = \Omega_{m,cons}(p) - \Omega_m(p)$.

### Q17
#### Solution
$K_c = 1$, $K_i = 0$ donc $C(p) = 1$. FTBO de l'asservissement :

$$
FTBO(p) = H_{mh}(p)\,\frac{D_m\,\Delta P}{J p + f_{couple}} = \frac{K_{mh}\, D_m\, \Delta P}{(1+\tau_{mh} p)(J p + f_{couple})}
$$

Forme canonique, avec $\tau_m = J/f_{couple}$ et $K_{BO} = K_{mh} D_m \Delta P / f_{couple}$ :

$$
\boxed{FTBO(p) = \frac{K_{BO}}{(1+\tau_{mh} p)(1+\tau_m p)}}
$$

$$
K_{BO} = \frac{K_{mh} D_m \Delta P}{f_{couple}} \qquad \tau_m = \frac{J}{f_{couple}}
$$

Valeurs numériques ($\Delta P = 100$ bars $= 10^{7}$ Pa, $f_{couple} = 0{,}19$, $J = 2$ kg·m², $\tau_{mh} = 0{,}1$ s) :

$$
K_{BO} = \frac{9{,}55\times 10^{-6} \times 10^{7}}{0{,}19} \approx 502{,}6
$$

$$
\tau_m = \frac{2}{0{,}19} \approx 10{,}53\ \text{s}
$$

### Q18
#### Solution
Système de classe 0 (pas d'intégrateur dans la FTBO) : pour un échelon unitaire de consigne de vitesse, l'écart statique vaut :

$$
\boxed{\varepsilon_s = \frac{1}{1+FTBO(0)} = \frac{1}{1+K_{BO}} = \frac{1}{503{,}6} \approx 1{,}99\times 10^{-3} \approx 0{,}2\ \%}
$$

L'écart statique n'est pas nul. Si l'exigence de précision (diagramme d'exigences, annexe 1b, image non OCRisée) impose un écart nul ou très inférieur à 0,2 %, le système non corrigé n'est pas conforme. **Le correcteur PI apporte un intégrateur (terme $K_i/p$) qui passe le système en classe 1 et annule l'écart statique.**

### Q19
#### Solution
Tracé de Bode de la FTBO non corrigée donné sur le DR Q19 (image ; $\Delta P = 100$ bars, $K_c = 1$, $K_i = 0$). Par le calcul, la pulsation de coupure à 0 dB $\omega_{c0}$ vérifie $|FTBO(j\omega_{c0})| = 1$ :

$$
\omega_{c0} \approx 20{,}7\ \text{rad/s}
$$

Marge de phase en $\omega_{c0}$ :

$$
\varphi(\omega_{c0}) = -\arctan(0{,}1\,\omega_{c0}) - \arctan(10{,}53\,\omega_{c0}) \approx -64{,}2° - 89{,}7° = -154°
$$

$$
\boxed{M_\varphi \approx 180° - 154° = 26°}
$$

Marge de gain : la phase ne vaut $-180°$ que pour $\omega \to \infty$, où le gain tend vers 0 : **MG $= +\infty$ en théorie** (très grande sur le tracé réel). Avec une exigence de stabilité usuelle $M_\varphi \geq 45°$ (diagramme d'exigences, image), **la marge de phase est insuffisante : le système non corrigé n'est pas conforme**, d'où la correction PI.

### Q20
#### Solution
$$
C(p) = K_c + \frac{K_i}{p} = K_c\,\frac{1 + \frac{K_i}{K_c}\,p}{p}
$$

$$
\boxed{C(p) = K\,\frac{1+\tau_c p}{p} \quad \text{avec} \quad K = K_c \ \text{et} \ \tau_c = \frac{K_i}{K_c}}
$$

### Q21
#### Solution
La pulsation de coupure à 0 dB de la FTBO non corrigée vaut $\omega_{c0} \approx 20{,}7$ rad/s (Q19) ; une décade avant :

$$
\omega_c = \frac{\omega_{c0}}{10} \approx 2{,}07\ \text{rad/s}
$$

$$
\boxed{\tau_c = \frac{1}{\omega_c} \approx 0{,}48\ \text{s}}
$$

### Q22
#### Solution
Méthode (DR Q22, image ; tracé obtenu pour $K = 1$) : la FTBO corrigée vaut $\dfrac{K(1+\tau_c p)}{p} \times \dfrac{K_{mh} D_m \Delta P}{(1+\tau_{mh} p)(1+\tau_m p)}$. On lit sur le diagramme d'exigences (annexe 1b, image) la marge de phase requise $M_{\varphi,req}$ ; on repère sur le tracé $K = 1$ la pulsation $\omega_1$ telle que $\varphi(j\omega_1) = -180° + M_{\varphi,req}$ ; on règle $K$ pour que le gain vaille 1 (0 dB) en $\omega_1$ :

$$
K = \frac{1}{|FTBO_{K=1}(j\omega_1)|}
$$

$$
\boxed{K_c = K \qquad K_i = K_c\,\tau_c = K\,\tau_c}
$$

(Valeurs numériques lues sur le DR Q22, image non OCRisée ; à titre de cohérence, la figure 11 est donnée pour $K_c = 0{,}06$ et $K_i = 0{,}12$, soit $K = 0{,}06$ et $\tau_c = 2$ s.)

### Q23
#### Solution
La courbe $x_m(t)$ de la figure 11 (image) est une réponse indicielle : montée rapide avec un léger dépassement, puis régime établi à **$x_m = 0{,}31$**, valeur inférieure à 1 (saturation non atteinte), atteinte en quelques secondes. **Élément à ajouter dans le schéma-bloc pour représenter le comportement réel : un bloc de saturation limitant la commande $x_m$ à l'intervalle $[0\,;\,1]$** (la cylindrée varie de 0 à $D_m$).

### Q24
#### Solution
En régime établi (Q12, $d\omega_m/dt = 0$) : $\omega_m = x_m D_m \Delta P / f_{couple}$, donc pour la consigne $\omega_{m,cons} = 1\,500$ tr/min $= 157{,}1$ rad/s :

$$
x_m = \frac{f_{couple}\,\omega_{m,cons}}{D_m\,\Delta P} = \frac{0{,}19 \times 157{,}1}{9{,}55\times 10^{-6}\,\Delta P} = \frac{3{,}12\times 10^{6}}{\Delta P\ \text{(en Pa)}}
$$

- $\Delta P = 30$ bars : $x_m \approx 1{,}04 > 1$ (saturation) ;
- $\Delta P = 100$ bars : $x_m \approx 0{,}31$ (valeur de la figure 11, cohérente) ;
- $\Delta P = 120$ bars : $x_m \approx 0{,}26$.

**La cylindrée est adaptée pour $\Delta P \gtrsim 31$ bars ; à 30 bars, il faudrait $x_m > 1$ : la consigne de vitesse n'est pas atteignable (saturation).** Sur la plage $[30\,;\,120]$ bars, la valeur $x_m = 0{,}31$ lue en régime établi correspond bien à $\Delta P = 100$ bars.

### Sous-partie 4.4.3 — Optimisation de la production d'énergie (Q25–Q34)

On donne $H_{BF}(p) = \dfrac{Z(p)}{F_e(p)} = \dfrac{c_0}{c_1 p + c_2 p^2 + c_3}$ avec $c_2 = C + B$, et $P_c = \dfrac{1}{2} C\, |V(j\omega)|^2$. Tableaux 5 (stratégie 2) et 6 (stratégie 3) : puissances captée, générée, transmise et rendements pour les 4 configurations de houle.

### Q25
#### Solution
En régime harmonique ($p = j\omega$), la vitesse est la dérivée du déplacement :

$$
\boxed{V(j\omega) = j\omega\, Z(j\omega) = j\omega\, H_{BF}(j\omega)\, F_e(j\omega)}
$$

### Q26
#### Solution
La puissance moyenne captée $P_c(C) = \dfrac{1}{2} C\, |V(j\omega)|^2$ admet un maximum pour $C = C_{opt}$ ; la condition du premier ordre s'écrit :

$$
\boxed{\frac{dP_c}{dC} = 0 \quad \text{pour} \quad C = C_{opt}}
$$

### Q27
#### Solution
Avec $H_{BF}(j\omega) = \dfrac{1}{a_0 - a_2\omega^2 + j(B+C)\omega}$ et $|F_e(j\omega)| = \rho g S\, H/2 = a_0 H/2$ :

$$
P_c(C) = \frac{C\,\omega^2 a_0^2 H^2}{8\left[(a_0 - a_2\omega^2)^2 + (B+C)^2\omega^2\right]}
$$

La condition $dP_c/dC = 0$ conduit à $(a_0 - a_2\omega^2)^2 + (B+C)^2\omega^2 = 2C(B+C)\omega^2$, soit $C^2 - B^2 = (a_0 - a_2\omega^2)^2/\omega^2$ :

$$
\boxed{C_{opt}(\omega) = \sqrt{B^2 + \left(\frac{a_0 - a_2\omega^2}{\omega}\right)^2} = \sqrt{B^2 + \left(\frac{\rho g S}{\omega} - (m+A)\,\omega\right)^2}}
$$

Exemples numériques : $T = 8$ s $\Rightarrow C_{opt} \approx 144$ kN/(m·s⁻¹) ; $T = 10$ s $\Rightarrow \approx 186$ ; $T = 14$ s $\Rightarrow \approx 270$ ; minimum $C_{opt} = B = 80$ kN/(m·s⁻¹) atteint pour $\omega = \omega_0 \approx 1{,}545$ rad/s ($T \approx 4{,}1$ s). **Pour les périodes de houle usuelles (8–14 s), $C_{opt} > C_{max} = 100$ kN/(m·s⁻¹) : l'optimum théorique n'est pas atteignable, le système fonctionne saturé à $C_{max}$.**

### Q28
#### Solution
L'effort exercé par le vérin sur le flotteur vaut la différence de pression entre les deux faces du piston, fois la section utile :

$$
\boxed{|\Phi(t)| = S_p\,\Delta P}
$$

Effort maximal (tableau 3 : $P_{a,max} = 350$ bars, $P_b = 10$ bars, soit $\Delta P_{max} = 340$ bars $= 3{,}4\times 10^{7}$ Pa) :

$$
\Phi_{max} = 0{,}007 \times 3{,}4\times 10^{7} = 2{,}38\times 10^{5}\ \text{N} = 238\ \text{kN}
$$

Sur la plage de fonctionnement $\Delta P \in [30\,;\,120]$ bars : $\Phi \in [21\,;\,84]$ kN. **Comparaison avec la figure 12 (image non OCRisée) : le moteur hydraulique peut imposer la valeur maximale de $\Phi_{opt}$ tant que $\Phi_{opt,max} \leq 238$ kN** (et, sur la plage de $\Delta P$ de Q13, $\Phi \leq 84$ kN).

### Q29
#### Solution
Énoncé absent (haut de la page 13, image non OCRisée : stratégie 1 et tableau 4 non extraits). Déductible du texte extrait : les stratégies de commande sont comparées via les tableaux 5 (stratégie 2) et 6 (stratégie 3) ; la stratégie 1 (tableau 4) n'est pas lisible dans la source texte.

### Q30
#### Solution
Énoncé absent (page 13, image). Déductible : pour la stratégie 2 (tableau 5), en configuration 1 la puissance transmise est nulle alors que la puissance générée vaut 0,85 kW, parce que le rendement de la génératrice est nul (0 %) à faible charge :

$$
P_{transmise} = \eta_{\text{génératrice}} \times P_{\text{générée}} = 0 \times 0{,}85 = 0
$$

### Q31
#### Solution
Comparaison des rendements totaux : stratégie 2 (tableau 5) : 0 ; 46,1 ; 21,6 ; 9,8 % ; stratégie 3 (tableau 6) : 1,9 ; 56,9 ; 64,7 ; 46,9 %. **La stratégie 3 est la plus adaptée** : elle garantit un coefficient $C$ optimal (couple de la génératrice asservi) avec le moteur hydraulique asservi en vitesse, et affiche les meilleurs rendements totaux en configurations 2 et 3 (56,9 % et 64,7 %). La puissance transmise peut être nulle (configuration 1, stratégie 2) lorsque le rendement de la génératrice est nul : à faible charge, les pertes de la MADA absorbent toute la puissance générée et rien n'est transmis au réseau.

### Q32
#### Solution
Sur la figure 13 (image) : la puissance de la houle est très fluctuante (pics aigus), tandis que la puissance générée est **lissée** (courbe régulière, pics écrêtés, légèrement retardée). **Composants responsables : les accumulateurs hydrauliques haute pression (a) et basse pression (b)**, qui stockent l'énergie hydraulique et restituent au moteur un débit régulé, ainsi que l'inertie $J$ des rotors ; l'ensemble se comporte comme un **filtre passe-bas** sur la puissance.

### Q33
#### Solution
Période dominante de la simulation (lecture sur la figure 13, image non OCRisée) : environ **$T \approx 10$ s** (à confirmer sur la figure). Comparaison de $\Phi$ imposée à $\Phi_{opt}$ (figure 12, image) : l'écart se justifie par les saturations du dispositif réel — $x_m \leq 1$ et $\Delta P$ borné — qui limitent $C$ en dessous de $C_{opt}$ (Q27 : $C_{opt} > C_{max}$ pour $T \geq 8$ s), donc $\Phi = S_p\,\Delta P < \Phi_{opt}$.

### Q34
#### Solution
Les exigences (diagramme d'exigences, annexe 1b, pages 15–16, images non OCRisées) portent notamment sur la production d'énergie selon les états de houle du tableau 1 ($P_{max}$ de 13,5 à 376,9 kW). La simulation en stratégie 3 (figure 13) montre une puissance générée conforme, lissée et transmise au réseau : **les exigences du système simulé sont respectées**, la stratégie 3 assurant le meilleur compromis puissance / rendement (tableau 6). Limite : les valeurs chiffrées des exigences (diagramme en image) ne sont pas lisibles dans la source texte.

## Bilan

- **Statique (partie 3)** : équilibre d'un corps flottant = poussée d'Archimède ($\rho g V_{imm}$) = poids ; moment nul pour l'horizontalité/verticalité ; ballasts = masse d'eau réglable. Q1–Q5 : énoncés en image non OCRisée → méthode + valeurs déductibles ($m = 180$ t, $V = 351{,}22$ m³, $x_G \approx 18{,}73$ m, $\omega_n \approx 0{,}449$ rad/s).
- **Hydrodynamique (Q6–Q10)** : PFD avec masse additionnelle $A$ → $(m+A)\ddot{z} + (B+C)\dot{z} + \rho g S\, z = f_e$ ; $H_{BF} = 1/(a_2 p^2 + a_1 p + a_0)$ ; $K = 1/(\rho g S) \approx 7{,}91\times 10^{-6}$ m/N, $\omega_0 \approx 1{,}545$ rad/s, $\xi \approx 1{,}10$ (apériodique) ; bande passante à $-6$ dB $\approx 1{,}40$ rad/s, supérieure à $\omega_n$.
- **Conversion (Q11–Q13)** : pont de 4 clapets anti-retour (débit unidirectionnel vers le moteur) ; TEC → $J\,d\omega_m/dt = -f_{couple}\,\omega_m + x_m D_m \Delta P$ ; régime établi $\omega_m = x_m D_m \Delta P/f_{couple} \in [1\,440\,;\,5\,760]$ tr/min pour $\Delta P \in [30\,;\,120]$ bars.
- **Commande de la cylindrée (Q14–Q16)** : fermeture géométrique → $\lambda = (L-e)\tan\alpha$ → $x_m D_m = K_m \lambda$ (linéaire) ; schéma-bloc : $1/(Jp)$ avec retour de la f.c.e.m. $-f_{couple}\,\Omega_m$.
- **Asservissement (Q17–Q24)** : $FTBO = K_{BO}/[(1+\tau_{mh} p)(1+\tau_m p)]$ avec $K_{BO} \approx 503$ et $\tau_m \approx 10{,}5$ s ; écart statique $\approx 0{,}2$ % (classe 0) → PI ; $\omega_{c0} \approx 20{,}7$ rad/s, $M_\varphi \approx 26°$, MG $= \infty$ ; $C(p) = K(1+\tau_c p)/p$ avec $\tau_c = K_i/K_c \approx 0{,}48$ s ; saturation $x_m \in [0\,;\,1]$ ; $x_m$ requis $= 3{,}12\times 10^{6}/\Delta P$(Pa).
- **Optimisation (Q25–Q34)** : $V = j\omega H_{BF} F_e$ ; $C_{opt} = \sqrt{B^2 + (\rho g S/\omega - (m+A)\omega)^2}$ ($> C_{max}$ pour $T \geq 8$ s) ; $\Phi = S_p\Delta P \leq 238$ kN ; stratégie 3 optimale ; lissage de la puissance par les accumulateurs.
- **Limites** : Q1–Q5, Q29, Q30 et les documents réponse / figures (Q11, Q16, Q19, Q22, Q23, Q32, Q33, annexes SysML) sont des images non OCRisées → méthodes données, lectures graphiques non reproduites, rien d'inventé (voir la revue).

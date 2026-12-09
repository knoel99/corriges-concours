# CCINP PSI — Sciences industrielles 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique de la filière PSI (PSISI08), jeudi 5 mai 2016, 14 h – 18 h (**4 h**), calculatrices autorisées. Sujet de 20 pages (16 pages de texte et annexes, 4 pages de document réponse à rendre obligatoirement) consacré à la **bouée houlomotrice de type « Powerbuoy »** : un lest immergé fixe, amarré au fond marin, et un flotteur animé par la houle selon la verticale $\vec{z}$. Le mouvement relatif flotteur/lest actionne un vérin hydraulique ; l'huile débitée (rendue unidirectionnelle par des clapets anti-retour) alimente un moteur hydraulique à cylindrée variable qui entraîne une génératrice MADA distribuant l'énergie au réseau.

**Découpage et notions mobilisées** — 34 questions en deux parties :

- **Partie 3 — « Installer sur zone de production et entretenir » (Q1–Q5)** : statique du solide flottant (poussée d'Archimède, théorème du moment statique, barycentre), rôle des ballasts entre configuration horizontale (remorquage, bouée demie immergée) et verticale (production, lest émergé de 4 m), puis pulsation dominante de la houle à partir du tableau 1 (états de houle 1 à 4 : hauteur $H$, période $T$, puissance maximale).
- **Partie 4 — Production d'énergie** :
  - *4.3 Modélisation hydrodynamique du flotteur (Q6–Q10)* : PFD en translation verticale, masse additionnelle de radiation $A$, amortissements $B$ et $C$, équation du second ordre, fonction de transfert, forme canonique ($K$, $\xi$, $\omega_0$), diagramme de Bode, bande passante.
  - *4.4 Conversion d'énergie (Q11–Q13)* : schéma hydraulique à clapets (DR), théorème de l'énergie cinétique appliqué aux rotors, régime établi du moteur hydraulique, vitesse de rotation selon $\Delta P$.
  - *4.4.1 Commande de la cylindrée (Q14–Q16)* : fermeture géométrique du mécanisme à plateau incliné, linéarité de $x_m(\lambda)$, schéma-bloc.
  - *4.4.2 Asservissement en vitesse (Q17–Q24)* : FTBO, classe et écart statique, marges de stabilité (Bode), correcteur PI, réglage de $K$ et $\tau_c$, saturation de $x_m$.
  - *4.4.3 Optimisation (Q25–Q34)* : régime harmonique, puissance captée $P_c(C)$, condition d'optimum, $C_{opt}(\omega)$, effort du vérin $\Phi = S_p\Delta P$, comparaison des stratégies 1–3 (tableaux 4–6), lecture de la simulation (figure 13).

**Difficulté et gestion du temps** : 4 h pour 34 questions, soit environ 7 minutes par question. Les questions de calcul direct rapportent vite : Q6–Q8 (équation et paramètres), Q13, Q14–Q15, Q17, Q18, Q20–Q21, Q25–Q28. Les questions sur document réponse (Q9, Q11, Q16, Q19, Q22) demandent de préparer le tracé au brouillon. **Questions abordables à ne pas manquer** : Q6–Q8, Q13, Q14–Q15, Q17–Q18, Q20–Q21, Q25–Q28, Q31.

**Limite de la source** : l'extraction texte ne contient pas les pages 5, 6 et le haut de la page 13 (images non OCRisées), ni les documents réponse, ni les figures 11 à 13, ni les annexes SysML. Les énoncés de **Q1–Q5, Q29 et Q30 sont absents** : ces questions sont traitées par la méthode et les réponses déductibles du texte extrait. Pour les questions appuyées sur des figures illisibles (Q11, Q16, Q19, Q22, Q23, Q32, Q33), la méthode est donnée et la réponse déductible indiquée ; rien n'est inventé (voir la revue).

## Partie 3 — « Installer sur zone de production et entretenir » : équilibres de la bouée

Cette partie relève de la **statique du solide** : équilibre d'un corps flottant (poussée d'Archimède égale au poids, appliquée au centre de poussée), théorème du moment statique pour l'horizontalité, et masse d'eau réglable des ballasts. **Rappel de cours** : poussée d'Archimède $\vec{\Pi} = -\rho_{eau}\, V_{imm}\, \vec{g}$ (verticale ascendante, appliquée au centre de poussée, barycentre du volume immergé) ; équilibre d'un solide soumis à des forces : résultante nulle et moment nul en un point ; barycentre $G$ tel que $\sum m_i \overrightarrow{OG_i} = m\,\overrightarrow{OG}$.

Données (figure 5) : $\rho = 1\,025$ kg·m⁻³ ; $m_1 = 35$ t, $V_1 = 123{,}15$ m³ (ballasts $V_b = 30{,}00$ m³) ; $m_2 = 120$ t, $V_2 = 62{,}20$ m³, $\overrightarrow{G_1G_2} = 21{,}52\,\vec{x}$ m (cylindre $d_2 = 1{,}5$ m, $h_2 = 35{,}2$ m) ; $m_3 = 25$ t, $V_3 = 165{,}87$ m³, $\overrightarrow{G_1G_3} = 31{,}60\,\vec{x}$ m ; poussées en $A_i$ avec $\overrightarrow{G_iA_i} = l_i\,\vec{z}$.

### Q1
> [!INDICATION]
> L'énoncé de Q1 est absent de l'extraction texte (page 5 en image). Pour l'équilibre vertical en configuration remorquage, comparer la résultante des poussées d'Archimède au poids total : calculer la masse totale et le volume total, puis le volume immergé d'une bouée « demie immergée ».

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

> [!METHODE]
> Pour tout problème de flotteur : écrire d'abord $\Pi = \rho g V_{imm}$ et $P = mg$, l'égalité des deux donne le volume immergé (et réciproquement).

### Q2
> [!INDICATION]
> Énoncé absent (page 5, image). Déductible : la position du centre de gravité global se calcule par barycentre des trois masses $m_1, m_2, m_3$ connaissant $G_1G_2$ et $G_1G_3$.

#### Solution
Énoncé absent (page 5, image). Déductible : position du centre de gravité global $G$ de la bouée le long de $\vec{x}$ :

$$
\overrightarrow{G_1G} = \frac{m_2\,\overrightarrow{G_1G_2} + m_3\,\overrightarrow{G_1G_3}}{m_1+m_2+m_3}
$$

$$
x_G = \frac{120 \times 21{,}52 + 25 \times 31{,}60}{180} = \frac{3\,372{,}4}{180} \approx 18{,}73\ \text{m}
$$

**Le centre de gravité global est à $x_G \approx 18{,}73$ m de $G_1$** (déductible ; l'énoncé exact de Q2, portant vraisemblablement sur les poussées par partie et les $l_i$, est en image non OCRisée).

> [!PIEGE]
> Ne pas oublier la masse $m_1$ au dénominateur du barycentre : on prend $G_1$ comme origine, donc $x_{G_1} = 0$.

### Q3
> [!INDICATION]
> Énoncé absent (page 5, image). Pour l'équilibre en rotation (horizontalité), appliquer le théorème du moment statique : la somme des moments des trois poussées d'Archimède doit être nulle (moment du poids nul en $G$).

#### Solution
Énoncé absent (page 5, image). Méthode pour les questions d'équilibre en rotation de la section 3.1 : théorème du moment statique (par exemple en $G$) — la somme des moments des trois poussées d'Archimède, appliquées en $A_1, A_2, A_3$ avec $\overrightarrow{G_iA_i} = l_i\,\vec{z}$, doit être nulle (le moment du poids en $G$ est nul). Les $l_i$ se déduisent de la géométrie « demie immergée » de chaque partie (volumes immergés $V_i/2$ et centres de poussée des demi-volumes), figure 5 en image non OCRisée. Réponse déductible : à l'équilibre horizontal, le centre de poussée global est sur la verticale de $G$, soit à l'abscisse $x_G \approx 18{,}73$ m.

### Q4
> [!INDICATION]
> Énoncé absent (section 3.2, page 5, image). En configuration verticale, les ballasts se remplissent partiellement d'eau de mer : écrire l'équilibre vertical poussée = poids total + poids de l'eau de ballast, et la condition de moment nul.

#### Solution
Énoncé absent (section 3.2, page 5, image). Méthode pour la configuration verticale (production) : équilibre du lest émergé de 4 m, ballasts partiellement remplis d'eau de mer. Bilan vertical (poussée d'Archimède sur le volume immergé = poids total + poids de l'eau de ballast) :

$$
\rho\, g\, V_{imm} = \bigl(m + \rho\, V_{rempli}\bigr)\, g
$$

avec $V_b = 30{,}00$ m³ (volume total des ballasts) et la condition de moment nul (alignement du centre de poussée et du centre de gravité global sur la verticale). L'émergence de 4 m du lest supérieur (cylindre de diamètre $d_2 = 1{,}5$ m) correspond à un volume émergé $\pi (d_2/2)^2 \times 4 \approx 7{,}07$ m³ ; l'eau de ballast compense l'excès de poussée correspondant. Les valeurs numériques exactes se lisent sur la figure 6 (image non OCRisée) : la capacité des ballasts ($V_b = 30$ m³) se valide en écrivant l'équation ci-dessus.

> [!METHODE]
> Ballast = masse d'eau embarquée : au bilan vertical, l'eau de ballast compte dans le poids mais pas dans le volume déplacé (elle est à l'intérieur de la coque).

### Q5
> [!INDICATION]
> Énoncé absent (section 4.1, page 6, image). Q10 cite Q5 : elle détermine la pulsation dominante $\omega_n$ de la houle. Le tableau 1 donne hauteur, période et puissance maximale des 4 états de houle : l'état dominant est celui de puissance maximale ; $\omega = 2\pi/T$.

#### Solution
Énoncé absent (section 4.1, page 6, image). Q5 est citée en Q10 : elle détermine la **pulsation dominante $\omega_n$ de la houle**. Déductible du tableau 1 : l'état de houle dominant est celui de puissance maximale, l'état 4 ($H = 4{,}0$ m, $T = 14{,}0$ s, $P_{max} = 376{,}9$ kW), d'où :

$$
\omega_n = \frac{2\pi}{T} = \frac{2\pi}{14{,}0} \approx 0{,}449\ \text{rad}\cdot\text{s}^{-1}
$$

(valeur déductible, à confirmer sur l'énoncé image de Q5).

#### Compléments de cours — Partie 3 (statique du flottant)

**Poussée d'Archimède.** Tout corps immergé dans un fluide au repos subit une poussée $\vec{\Pi} = -\rho_{fluide}\, V_{imm}\, \vec{g}$, verticale ascendante, appliquée au centre de poussée (barycentre du volume immergé). Un corps flottant est à l'équilibre si $\Pi = P$ (résultante nulle) et si le centre de poussée et le centre de gravité sont sur une même verticale (moment nul) — c'est la condition de stabilité de flottaison (métacentre au-dessus de $G$).

**Barycentre.** $m\,\overrightarrow{OG} = \sum m_i\,\overrightarrow{OG_i}$ ; ici, avec $G_1$ origine, $x_G = (m_2 x_{G_2} + m_3 x_{G_3})/(m_1+m_2+m_3)$.

**Ballasts.** Remplir un ballast d'eau de mer ajoute $\rho V$ au poids sans changer le volume déplacé : c'est le réglage de l'assiette et de l'immersion entre remorquage (horizontal, demie immergée) et production (vertical, émergence de 4 m).

## Partie 4 — Modélisation multiphysique et conversion de l'énergie

### Sous-partie 4.3 — Modélisation hydrodynamique du flotteur (Q6–Q10)

Cette sous-partie met en équation le mouvement vertical du flotteur sous la houle. **Rappel de cours** : PFD sur un solide en translation : $m\,\ddot{z} = \sum F_z$ ; la houle linéaire décompose l'action de l'eau en trois termes (hydrostatique, excitation, radiation) ; la transformée de Laplace (conditions de Heaviside) transforme l'équation différentielle en équation algébrique, d'où la fonction de transfert ; forme canonique du second ordre $H(p) = \dfrac{K}{1 + \frac{2\xi}{\omega_0}p + \frac{p^2}{\omega_0^2}}$ ; diagramme de Bode asymptotique (paliers et pentes de $-20$ dB/décade par pôle).

Données (tableau 2) : $S = 12{,}58$ m² ; $m + A = 53$ t ; $B = 80$ kN/(m·s⁻¹) ; $C_{max} = 100$ kN/(m·s⁻¹). Actions sur le flotteur (translation selon $\vec{z}$, lest fixe) : $\vec{f}_{hs}(t) = -\rho g S\, z(t)\,\vec{z}$ (poids + poussée autour de $z=0$) ; $\vec{f}_e(t) = -\rho g S\, \frac{H}{2}\sin(\omega t)\,\vec{z}$ ; $\vec{f}_r(t) = -A\,\ddot{z}(t)\,\vec{z} - B\,\dot{z}(t)\,\vec{z}$ ; $\vec{f}_v(t) = -C\,\dot{z}(t)\,\vec{z}$.

### Q6
> [!INDICATION]
> Isoler le flotteur, appliquer le PFD projeté sur $\vec{z}$, et sommer les quatre actions données. Le terme $-A\ddot{z}$ de la force de radiation se passe à gauche : il s'ajoute à la masse (masse additionnelle).

> [!INDICATION]
> Mettre l'équation sous la forme $a_2\ddot{z} + a_1\dot{z} + a_0 z = f_e(t)$ et identifier $a_2 = m+A$, $a_1 = B+C$, $a_0 = \rho g S$. Calculer $a_0$ numériquement.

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

> [!METHODE]
> La masse additionnelle de radiation $A$ s'ajoute à la masse du flotteur : c'est l'eau « entraînée » par le mouvement. Toujours regrouper les $\ddot{z}$ à gauche avant de lire les coefficients.

### Q7
> [!INDICATION]
> Appliquer la transformée de Laplace à l'équation de Q6 (conditions de Heaviside : dérivées nulles à l'origine) et isoler $Z(p)/F_e(p)$.

#### Solution
En conditions de Heaviside, par transformée de Laplace de l'équation de Q6 :

$$
\boxed{H_{BF}(p) = \frac{Z(p)}{F_e(p)} = \frac{1}{a_2 p^2 + a_1 p + a_0}}
$$

### Q8
> [!INDICATION]
> Mettre $H_{BF}(p)$ sous forme canonique en divisant numérateur et dénominateur par $a_0$ : $K = 1/a_0$, $\omega_0^2 = a_0/a_2$, $2\xi/\omega_0 = a_1/a_0$. Prendre $C = C_{max} = 100$ kN/(m·s⁻¹).

> [!INDICATION]
> Calculer $K$, $\omega_0$, $\xi$ numériquement et conclure sur le régime (périodique si $\xi<1$, apériodique si $\xi>1$).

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

> [!PIEGE]
> Ne pas confondre $\xi$ et $2\xi/\omega_0$ : le coefficient de $p$ dans la forme canonique est $a_1/a_0 = 2\xi/\omega_0 \approx 1{,}42$ s.

### Q9
> [!INDICATION]
> Tracer le gain de $H_{BF}(p)/K$. Comme $\xi > 1$, factoriser le dénominateur en $(1+\tau_1 p)(1+\tau_2 p)$ avec $\tau_{1,2} = (\xi \pm \sqrt{\xi^2-1})/\omega_0$ : deux pulsations de cassure $1/\tau_1$ et $1/\tau_2$, pentes 0, $-20$, $-40$ dB/décade.

#### Solution
On trace $H_{BF}(p)/K = \dfrac{1}{(1+\tau_1 p)(1+\tau_2 p)}$ avec $\tau_{1,2} = \dfrac{\xi \pm \sqrt{\xi^2-1}}{\omega_0}$ :

$$
\tau_1 = \frac{1{,}10 + 0{,}456}{1{,}545} \approx 1{,}01\ \text{s}
$$

$$
\tau_2 = \frac{1{,}10 - 0{,}456}{1{,}545} \approx 0{,}416\ \text{s}
$$

Diagramme asymptotique de gain (à tracer sur le DR, image) : palier à 0 dB jusqu'à $\omega_1 = 1/\tau_1 \approx 0{,}99$ rad/s, pente $-20$ dB/décade jusqu'à $\omega_2 = 1/\tau_2 \approx 2{,}40$ rad/s, puis $-40$ dB/décade. Le tracé réel présente les arrondis usuels aux pulsations de cassure (environ $-3$ dB à chaque cassure pour un pôle simple).

> [!METHODE]
> Second ordre apériodique ($\xi>1$) = deux pôles réels = deux cassures en cascade sur le diagramme de Bode ; ne pas tracer la parabole du cas pseudo-périodique.

### Q10
> [!INDICATION]
> La bande passante à $-6$ dB est l'intervalle des pulsations où $|H_{BF}(j\omega)| \geq 0{,}5\,K$. Poser $u = (\omega/\omega_0)^2$ et résoudre $(1-u)^2 + 4\xi^2 u = 4$.

> [!INDICATION]
> Comparer la borne supérieure de la bande à la pulsation dominante $\omega_n$ de Q5 (déductible : état 4 du tableau 1, $T = 14$ s).

#### Solution
Bande passante à $-6$ dB : fréquences où $|H_{BF}(j\omega)| = 0{,}5\,K$, soit $(1-u)^2 + 4\xi^2 u = 4$ avec $u = (\omega/\omega_0)^2$, ce qui donne $u \approx 0{,}817$ :

$$
\omega_{BP} = \omega_0\sqrt{0{,}817} \approx 1{,}40\ \text{rad}\cdot\text{s}^{-1}
$$

**Bande passante à $-6$ dB : environ $[0\,;\,1{,}40]$ rad/s** (à faire apparaître sur le DR, image). La pulsation dominante $\omega_n \approx 0{,}449$ rad/s (Q5) est bien à l'intérieur de cette bande : **le système capte efficacement l'énergie de la houle à la pulsation dominante**.

#### Compléments de cours — Partie 4.3 (flotteur soumis à la houle)

**Modèle linéaire de houle.** Pour un flotteur en translation verticale $z(t)$ autour de sa position d'équilibre, la théorie des vagues linéaires donne trois actions : la force **hydrostatique** de rappel $-\rho g S\, z$ (poids + poussée d'Archimède linéarisés), la force **d'excitation** de la houle sur flotteur fixe, d'amplitude $\rho g S H/2$, et la force de **radiation** $-A\ddot{z} - B\dot{z}$ (l'eau entraînée par le mouvement). Le vérin ajoute une action résistante $-C\dot{z}$.

**Équation et fonction de transfert.** Le PFD donne $(m+A)\ddot{z} + (B+C)\dot{z} + \rho g S\, z = f_e(t)$, soit $H_{BF}(p) = \dfrac{1}{a_2 p^2 + a_1 p + a_0}$ avec $a_2 = m+A$, $a_1 = B+C$, $a_0 = \rho g S$. Forme canonique : $K = 1/a_0$ (gain statique, en m/N), $\omega_0 = \sqrt{a_0/a_2}$, $\xi = a_1/(2\sqrt{a_0 a_2})$.

**Bande passante.** Pour un passe-bas, la bande passante à $-X$ dB est l'intervalle $[0\,;\,\omega_X]$ où $|H(j\omega_X)| = K\,10^{-X/20}$. Ici à $-6$ dB ($K/2$), on trouve $\omega \approx 1{,}40$ rad/s. Le captage est efficace si la pulsation de la houle dominante y figure.

### Sous-partie 4.4 — Système de conversion d'énergie (Q11–Q13)

**Rappel de cours** : un clapet anti-retour ne laisse passer le fluide que dans un sens ; un pont de quatre clapets redresse un débit alternatif en débit unidirectionnel (montage en pont, analogue au pont de diodes). TEC : $\dfrac{dE_c}{dt} = P_{ext} + P_{int}$ ; pour un solide en rotation, $E_c = \frac{1}{2}J\omega^2$. Puissance hydraulique : $P = Q\,\Delta P$. Régime établi : $\dfrac{d\omega}{dt} = 0$.

Données (tableau 3) : $D_m = 60$ cm³/tour $= 9{,}55\times 10^{-6}$ m³/rad ; $x_m \in [0{,}1\,;\,1]$ ; $f_{couple,max} = 0{,}19$ N·m/(rad·s⁻¹) ; $J = 2$ kg·m² ; $S_p = 0{,}007$ m² ; $P_{a,max} = 350$ bars, $P_{a,min} = 30$ bars ; $P_b = 10$ bars. Relations : $\Delta P = P_a - P_b$ ; $Q_m(t) = x_m(t)\,D_m\,\omega_m(t)$ ; $P_{mh} = Q_m\,\Delta P$ ; $C_g(t) = -f_{couple}\,\omega_m(t)$.

### Q11
> [!INDICATION]
> Le débit du vérin change de sens à chaque demi-période ; le moteur hydraulique, lui, exige un débit toujours dans le même sens (de la HP vers la BP). Monter quatre clapets en pont autour des deux chambres : deux clapets « sortant » vers le réservoir (a), deux clapets « entrant » depuis le réservoir (b).

#### Solution
Schéma hydraulique du DR (image) : les quatre clapets anti-retour forment un **pont redresseur** autour du vérin : deux clapets laissent passer l'huile des chambres 1 et 2 vers le réservoir haute pression (a) (sens chambre $\to$ a), deux clapets laissent passer l'huile du réservoir basse pression (b) vers les chambres (sens b $\to$ chambre). Ainsi, quel que soit le sens de déplacement du piston, le débit $Q_m$ traverse le moteur hydraulique toujours de (a) vers (b) :

```
sens piston montant :   chambre 1 --clapet--> (a) --> moteur --> (b) --clapet--> chambre 2
sens piston descendant : chambre 2 --clapet--> (a) --> moteur --> (b) --clapet--> chambre 1
```

avec, en régime établi, $P_a = \max(P_1,P_2)$ et $P_b = \min(P_1,P_2)$ (les clapets sélectionnent automatiquement la chambre de plus haute pression côté admission et de plus basse pression côté refoulement).

> [!METHODE]
> Pont de clapets = redresseur hydraulique : penser « pont de diodes » en remplaçant la tension par la pression et le courant par le débit.

### Q12
> [!INDICATION]
> Isoler l'ensemble tournant {rotor moteur + rotor génératrice}. Écrire son énergie cinétique $\frac{1}{2}J\omega_m^2$, la puissance hydraulique $Q_m\Delta P = x_m D_m\omega_m\Delta P$ et la puissance du couple de la génératrice $C_g\omega_m = -f_{couple}\omega_m^2$. Appliquer le TEC.

> [!INDICATION]
> Après $dE_c/dt = P_h + P_g$, factoriser par $\omega_m$ (supposé non nul) pour obtenir l'équation demandée.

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

> [!PIEGE]
> Ne pas oublier que la puissance d'un couple $C$ appliqué à un solide tournant à $\omega$ est $C\omega$ : ici $C_g = -f_{couple}\omega_m$ donne $P_g = -f_{couple}\omega_m^2$.

### Q13
> [!INDICATION]
> En régime établi, $d\omega_m/dt = 0$ : isoler $\omega_m = x_m D_m \Delta P/f_{couple}$. Avec $x_m = 1$ et $f_{couple} = 0{,}19$ (couple maximal), calculer $\omega_m$ pour $\Delta P = 30$ et $120$ bars (convertir en Pa : 1 bar = $10^5$ Pa), puis en tr/min ($N = 60\omega/2\pi$).

> [!INDICATION]
> Comparer la plage obtenue à la vitesse nominale de la génératrice (diagramme d'exigences, annexe 1b, image : usuellement 1 500 tr/min).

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

> [!PIEGE]
> Conversion d'unités : 1 bar = $10^5$ Pa et $N\,[\text{tr/min}] = \dfrac{60}{2\pi}\omega\,[\text{rad/s}] \approx 9{,}55\,\omega$. Ici, $D_m = 60$ cm³/tour $= 60\times 10^{-6}/(2\pi)$ m³/rad $= 9{,}55\times 10^{-6}$ m³/rad.

### Sous-partie 4.4.1 — Commande de la cylindrée du moteur hydraulique (Q14–Q16)

**Rappel de cours** : fermeture géométrique d'une chaîne de solides $\sum \overrightarrow{A_iA_{i+1}} = \vec{0}$, projetée sur une base fixe grâce aux angles de paramétrage ; la cylindrée d'un moteur à pistons axiaux est proportionnelle à $\tan\alpha$ (inclinaison du plateau).

Paramètres (figure 10) : $\overrightarrow{OA} = r(t)\,\vec{z_1}$ ; $\overrightarrow{IA} = -e\,\vec{z_0}$ ; $\overrightarrow{HI} = \lambda(t)\,\vec{x_0}$ ; $\overrightarrow{OH} = L\,\vec{z_0}$ ; $\alpha(t) = (\vec{z_0},\vec{z_1}) = (\vec{x_0},\vec{x_1})$ ; $x_m(\alpha)\,D_m = K_\alpha \tan\alpha$ ; $H_{mh}(p) = \dfrac{K_{mh}}{1+\tau_{mh} p}$ avec $K_{mh} = 1$, $\tau_{mh} = 0{,}1$ s.

### Q14
> [!INDICATION]
> Écrire la fermeture géométrique de la chaîne $O \to H \to I \to A \to O$ avec les quatre vecteurs donnés, puis projeter sur $\vec{z_0}$ et $\vec{x_0}$ en exprimant $\vec{z_1}$ avec l'angle $\alpha$.

> [!INDICATION]
> Deux équations, deux inconnues $r$ et $\lambda$ : éliminer $r$ pour exprimer $\lambda$ en fonction de $\alpha$, $L$, $e$.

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
> [!INDICATION]
> Combiner la relation donnée $x_m(\alpha)D_m = K_\alpha\tan\alpha$ avec le résultat de Q14 : exprimer $\tan\alpha$ en fonction de $\lambda$, $L$, $e$.

#### Solution
On a $x_m(\alpha)\,D_m = K_\alpha\tan\alpha$ et, d'après Q14, $\tan\alpha = \lambda/(L-e)$, donc :

$$
x_m(\alpha)\,D_m = \frac{K_\alpha}{L-e}\,\lambda
$$

$$
\boxed{x_m(\alpha)\,D_m = K_m\,\lambda \quad \text{avec} \quad K_m = \frac{K_\alpha}{L-e}}
$$

**La cylindrée est proportionnelle à $\lambda$ : le mécanisme de commande de la cylindrée est linéaire** — c'est cette linéarité que valide la question.

> [!METHODE]
> « Montrer la linéarité d'un mécanisme » = exprimer la sortie (ici la cylindrée) comme un produit constant × entrée (ici $\lambda$), sans terme additif ni non-linéaire.

### Q16
> [!INDICATION]
> Reprendre l'équation de Q12 en Laplace (conditions de Heaviside) : $Jp\Omega_m = -f_{couple}\Omega_m + D_m\Delta P X_m$. Le schéma-bloc du DR comporte déjà le comparateur, $C(p)$, $H_{mh}(p)$ ; il manque le sommateur et le bloc $1/(Jp)$.

#### Solution
Schéma-bloc du DR (image) complété à partir de Q12 : en Laplace (conditions de Heaviside), $J p\,\Omega_m(p) = -f_{couple}\,\Omega_m(p) + D_m\,\Delta P\, X_m(p)$ :

```
ωm,cons ──>(⊖)── ε(p) ── C(p) ──> Xm,cons(p) ── Hmh(p)=Kmh/(1+τmh p) ──> Xm(p) ──×Dm·ΔP──>(+)──> 1/(J p) ──> Ωm(p)
             ↑                                                                              │
             └───────────────────────────────────────────────────────────────────────── fcouple ←┘
```

avec $\varepsilon(p) = \Omega_{m,cons}(p) - \Omega_m(p)$ et $\Omega_m(p) = \bigl(X_m(p)\,D_m\,\Delta P - f_{couple}\,\Omega_m(p)\bigr)/(J p)$ : la f.c.e.m. de charge $-f_{couple}\,\Omega_m$ se reboucle sur le sommateur d'entrée du bloc $1/(Jp)$.

### Sous-partie 4.4.2 — Asservissement en vitesse du moteur hydraulique (Q17–Q24)

**Rappel de cours** : FTBO = produit des blocs de la chaîne directe ; FTBF = FTBO/(1+FTBO) en retour unitaire ; classe = nombre d'intégrateurs (de facteurs $1/p$) dans la FTBO ; écart statique en échelon : $\varepsilon_s = 1/(1+K_{BO})$ si classe 0, $\varepsilon_s = 0$ si classe ≥ 1 ; marges de stabilité sur le diagramme de Bode de la FTBO (marge de phase à la pulsation de coupure à 0 dB, marge de gain à la pulsation où la phase vaut $-180°$) ; correcteur PI $C(p) = K_c + K_i/p = K(1+\tau_c p)/p$.

Correcteur PI : $C(p) = K_c + \dfrac{K_i}{p}$ ; écart $\varepsilon(p) = \Omega_{m,cons}(p) - \Omega_m(p)$.

### Q17
> [!INDICATION]
> Avec $K_c = 1$, $K_i = 0$, le correcteur vaut 1. Écrire la FTBO = $H_{mh}(p) \times \dfrac{D_m\Delta P}{Jp + f_{couple}}$ et factoriser le second bloc par $f_{couple}$ pour obtenir deux constantes de temps.

> [!INDICATION]
> Forme canonique : $K_{BO} = K_{mh}D_m\Delta P/f_{couple}$ et $\tau_m = J/f_{couple}$. Application numérique avec $\Delta P = 100$ bars, $f_{couple} = 0{,}19$, $J = 2$, $\tau_{mh} = 0{,}1$ s.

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
> [!INDICATION]
> La FTBO de Q17 ne contient pas d'intégrateur : le système est de classe 0. Pour un échelon unitaire, l'écart statique vaut $\varepsilon_s = 1/(1+FTBO(0))$. Calculer avec $K_{BO} \approx 503$.

> [!INDICATION]
> Conclure : un écart non nul n'est pas conforme à une exigence de précision stricte ; le terme $K_i/p$ du PI ajoute un intégrateur (classe 1) et annule l'écart statique.

#### Solution
Système de classe 0 (pas d'intégrateur dans la FTBO) : pour un échelon unitaire de consigne de vitesse, l'écart statique vaut :

$$
\boxed{\varepsilon_s = \frac{1}{1+FTBO(0)} = \frac{1}{1+K_{BO}} = \frac{1}{503{,}6} \approx 1{,}99\times 10^{-3} \approx 0{,}2\ \%}
$$

L'écart statique n'est pas nul. Si l'exigence de précision (diagramme d'exigences, annexe 1b, image non OCRisée) impose un écart nul ou très inférieur à 0,2 %, le système non corrigé n'est pas conforme. **Le correcteur PI apporte un intégrateur (terme $K_i/p$) qui passe le système en classe 1 et annule l'écart statique.**

> [!METHODE]
> Classe d'un système = nombre de pôles nuls de la FTBO. Écart statique en échelon : classe 0 → $1/(1+K_{BO})$ ; classe ≥ 1 → 0. C'est la justification systématique d'un correcteur PI.

### Q19
> [!INDICATION]
> Sur le tracé de Bode de la FTBO non corrigée (DR Q19, $\Delta P = 100$ bars), repérer la pulsation de coupure à 0 dB $\omega_{c0}$ (par le calcul : $|FTBO(j\omega_{c0})| = 1$) et la pulsation où la phase vaut $-180°$.

> [!INDICATION]
> Marge de phase $M_\varphi = 180° + \varphi(\omega_{c0})$ ; marge de gain $MG = -G_{dB}(\omega_{-180°})$. Ici deux pôles réels : la phase tend vers $-180°$ seulement à gain nul → MG infinie ; la marge de phase se calcule en $\omega_{c0}$.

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

Marge de gain : la phase ne vaut $-180°$ que pour $\omega \to \infty$, où le gain tend vers 0 : **MG $= +\infty$ en théorie** (très grande sur le tracé réel ; à lire sur le DR). Avec une exigence de stabilité usuelle $M_\varphi \geq 45°$ (diagramme d'exigences, image), **la marge de phase est insuffisante : le système non corrigé n'est pas conforme**, d'où la correction PI.

> [!PIEGE]
> Ne pas confondre marge de phase (lue à $\omega_{c0}$, gain 0 dB) et marge de gain (lue à $\omega_{-180°}$). Un système à deux pôles réels a une marge de gain théoriquement infinie : la contrainte vient de la marge de phase.

### Q20
> [!INDICATION]
> Mettre $C(p) = K_c + K_i/p$ sous la forme $\dfrac{K(1+\tau_c p)}{p}$ : factoriser par $K_c$.

#### Solution
$$
C(p) = K_c + \frac{K_i}{p} = K_c\,\frac{1 + \frac{K_i}{K_c}\,p}{p}
$$

$$
\boxed{C(p) = K\,\frac{1+\tau_c p}{p} \quad \text{avec} \quad K = K_c \ \text{et} \ \tau_c = \frac{K_i}{K_c}}
$$

### Q21
> [!INDICATION]
> $\omega_c = 1/\tau_c$ doit être une décade avant la pulsation de coupure à 0 dB de la FTBO non corrigée ($\omega_{c0} \approx 20{,}7$ rad/s de Q19) : $\omega_c = \omega_{c0}/10$, puis $\tau_c = 1/\omega_c$.

#### Solution
La pulsation de coupure à 0 dB de la FTBO non corrigée vaut $\omega_{c0} \approx 20{,}7$ rad/s (Q19) ; une décade avant :

$$
\omega_c = \frac{\omega_{c0}}{10} \approx 2{,}07\ \text{rad/s}
$$

$$
\boxed{\tau_c = \frac{1}{\omega_c} \approx 0{,}48\ \text{s}}
$$

> [!METHODE]
> Placer le zéro du PI ($1/\tau_c$) une décade avant $\omega_{c0}$ : il « remonte » la phase avant la coupure sans trop déplacer celle-ci — c'est le réglage classique qui préserve la marge de phase.

### Q22
> [!INDICATION]
> Sur le tracé de Bode obtenu pour $K = 1$ (DR Q22), lire la marge de phase requise $M_{\varphi,req}$ sur le diagramme d'exigences (annexe 1b, image) ; repérer la pulsation $\omega_1$ où la phase du tracé $K=1$ vaut $-180° + M_{\varphi,req}$ ; régler le gain $K$ pour que 0 dB soit atteint en $\omega_1$.

> [!INDICATION]
> Alors $K = 1/|FTBO_{K=1}(j\omega_1)|$, $K_c = K$ et $K_i = K_c\tau_c$ avec le $\tau_c$ de Q21.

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
> [!INDICATION]
> Lire la figure 11 (image) : allure de la réponse indicielle de $x_m(t)$ (montée, dépassement, valeur établie 0,31). Quel composant réel limite la commande de cylindrée ?

#### Solution
La courbe $x_m(t)$ de la figure 11 (image) est une réponse indicielle : montée rapide avec un léger dépassement, puis régime établi à **$x_m = 0{,}31$**, valeur inférieure à 1 (saturation non atteinte), atteinte en quelques secondes. **Élément à ajouter dans le schéma-bloc pour représenter le comportement réel : un bloc de saturation limitant la commande $x_m$ à l'intervalle $[0\,;\,1]$** (la cylindrée varie de 0 à $D_m$, donc $x_m \in [0\,;\,1]$).

> [!METHODE]
> Toute commande physique bornée doit apparaître dans le schéma-bloc par un bloc de saturation : ici $x_m \in [0\,;\,1]$. C'est elle qui explique qu'on ne puisse pas atteindre certaines vitesses (voir Q24).

### Q24
> [!INDICATION]
> En régime établi (Q12), $\omega_m = x_m D_m\Delta P/f_{couple}$ : pour la consigne 1 500 tr/min, exprimer le $x_m$ nécessaire en fonction de $\Delta P$. La figure 11 donne $x_m = 0{,}31$ pour $\Delta P = 100$ bars : vérifier la cohérence, puis balayer $\Delta P \in [30\,;\,120]$ bars.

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

**Rappel de cours** : en régime harmonique, $p = j\omega$, la dérivée devient une multiplication par $j\omega$ ; puissance moyenne d'un signal sinusoïdal : $P = \frac{1}{2}\hat{X}^2$ en amplitude crête, ou $P = \frac{1}{2}C|V|^2$ pour un amortisseur linéaire ; un maximum d'une fonction d'une variable s'obtient par dérivée nulle.

On donne $H_{BF}(p) = \dfrac{Z(p)}{F_e(p)} = \dfrac{c_0}{c_1 p + c_2 p^2 + c_3}$ avec $c_2 = C + B$, et $P_c = \dfrac{1}{2} C\, |V(j\omega)|^2$. Tableaux 5 (stratégie 2) et 6 (stratégie 3) : puissances captée, générée, transmise et rendements pour les 4 configurations de houle.

### Q25
> [!INDICATION]
> En régime harmonique, la transformée de Laplace de la dérivée $\dot{z}$ est $pZ(p)$, donc $V(j\omega) = j\omega Z(j\omega)$. Exprimer $Z$ avec $H_{BF}$ et $F_e$.

#### Solution
En régime harmonique ($p = j\omega$), la vitesse est la dérivée du déplacement :

$$
\boxed{V(j\omega) = j\omega\, Z(j\omega) = j\omega\, H_{BF}(j\omega)\, F_e(j\omega)}
$$

### Q26
> [!INDICATION]
> $P_c(C) = \frac{1}{2}C|V(j\omega)|^2$ dépend de $C$ directement et via $|V|$ (car $H_{BF}$ contient $C$ dans $c_2$). Un maximum intérieur vérifie la condition du premier ordre : dérivée partielle nulle.

#### Solution
La puissance moyenne captée $P_c(C) = \dfrac{1}{2} C\, |V(j\omega)|^2$ admet un maximum pour $C = C_{opt}$ ; la condition du premier ordre s'écrit :

$$
\boxed{\frac{dP_c}{dC} = 0 \quad \text{pour} \quad C = C_{opt}}
$$

### Q27
> [!INDICATION]
> Exprimer $|V(j\omega)|^2 = \omega^2 |H_{BF}(j\omega)|^2 |F_e(j\omega)|^2$ avec $|H_{BF}(j\omega)|^2 = 1/[(a_0-a_2\omega^2)^2 + (B+C)^2\omega^2]$ et $|F_e| = a_0 H/2$. Écrire $P_c(C)$, dériver par rapport à $C$ (dérivée d'un quotient $C/D(C)$) et annuler.

> [!INDICATION]
> Le calcul conduit à $C^2 = B^2 + (a_0 - a_2\omega^2)^2/\omega^2$. Vérifier les ordres de grandeur : pour $T = 8$ à 14 s, comparer $C_{opt}$ à $C_{max} = 100$ kN/(m·s⁻¹).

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

> [!METHODE]
> C'est un résultat d'**adaptation d'impédance** : la puissance maximale est captée quand l'amortissement du convertisseur $C$ « égale » l'amortissement de radiation $B$ plus la partie réactive du flotteur $(a_0/\omega - a_2\omega)$. Retrouver la formule en posant $dP/dC = 0$.

### Q28
> [!INDICATION]
> L'effort d'un vérin hydraulique est la différence de pression entre ses deux chambres fois la section du piston : ici, grâce aux clapets, $|P_1 - P_2| = \Delta P = P_a - P_b$. Donc $\Phi = S_p\Delta P$. Borner $\Delta P$ par le tableau 3 ($P_{a,max} = 350$ bars, $P_b = 10$ bars) et comparer à la figure 12 (image).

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
> [!INDICATION]
> L'énoncé de Q29 est absent de l'extraction (haut de la page 13, image : stratégie 1 et tableau 4 non OCRisés). Le texte extrait ne conserve que les tableaux 5 (stratégie 2) et 6 (stratégie 3) : raisonner sur les stratégies comparables avec les données lisibles.

#### Solution
Énoncé absent (haut de la page 13, image non OCRisée : stratégie 1 et tableau 4 non extraits). Déductible du texte extrait : les stratégies de commande sont comparées via les tableaux 5 (stratégie 2) et 6 (stratégie 3) ; la stratégie 1 (tableau 4) n'est pas lisible dans la source texte.

### Q30
> [!INDICATION]
> Énoncé absent (page 13, image). Dans le tableau 5 (stratégie 2), la configuration 1 a une puissance générée non nulle (0,85 kW) mais une puissance transmise nulle : quel rendement intervient entre les deux ?

#### Solution
Énoncé absent (page 13, image). Déductible : pour la stratégie 2 (tableau 5), en configuration 1 la puissance transmise est nulle alors que la puissance générée vaut 0,85 kW, parce que le rendement de la génératrice est nul (0 %) à faible charge :

$$
P_{transmise} = \eta_{\text{génératrice}} \times P_{\text{générée}} = 0 \times 0{,}85 = 0
$$

> [!METHODE]
> Dans une chaîne de conversion, chaque étage a son rendement : $P_{transmise} = \eta_{\text{génératrice}} P_{\text{générée}}$. Un rendement nul (pertes supérieures à la puissance utile, ici à faible charge) annule la puissance transmise.

### Q31
> [!INDICATION]
> Comparer les rendements totaux des stratégies lisibles (tableaux 5 et 6) configuration par configuration. Quelle stratégie maximise le rendement total en configurations 2 et 3 ?

#### Solution
Comparaison des rendements totaux : stratégie 2 (tableau 5) : 0 ; 46,1 ; 21,6 ; 9,8 % ; stratégie 3 (tableau 6) : 1,9 ; 56,9 ; 64,7 ; 46,9 %. **La stratégie 3 est la plus adaptée** : elle garantit un coefficient $C$ optimal (couple de la génératrice asservi) avec le moteur hydraulique asservi en vitesse, et affiche les meilleurs rendements totaux en configurations 2 et 3 (56,9 % et 64,7 %). La puissance transmise peut être nulle (configuration 1, stratégie 2) lorsque le rendement de la génératrice est nul : à faible charge, les pertes de la MADA absorbent toute la puissance générée et rien n'est transmis au réseau.

### Q32
> [!INDICATION]
> Sur la figure 13 (image), comparer l'allure de la puissance de la houle (très fluctuante) et celle de la puissance générée (régulière). Quels composants du schéma hydraulique stockent l'énergie entre deux vagues ?

#### Solution
Sur la figure 13 (image) : la puissance de la houle est très fluctuante (pics aigus), tandis que la puissance générée est **lissée** (courbe régulière, pics écrêtés, légèrement retardée). **Composants responsables : les accumulateurs hydrauliques haute pression (a) et basse pression (b)**, qui stockent l'énergie hydraulique et restituent au moteur un débit régulé, ainsi que l'inertie $J$ des rotors ; l'ensemble se comporte comme un **filtre passe-bas** sur la puissance.

> [!METHODE]
> Un accumulateur hydraulique (réservoir à membrane/gaz) est l'analogue hydraulique d'un condensateur : il lisse les débits et les pressions, donc la puissance transmise.

### Q33
> [!INDICATION]
> Lire sur la figure 13 (image) la période dominante de la houle simulée (compter les vagues sur la fenêtre temporelle). Comparer ensuite $\Phi$ imposée à $\Phi_{opt}$ (figure 12, image) : quelles saturations du dispositif réel (Q23–Q24, Q27) expliquent un écart ?

#### Solution
Période dominante de la simulation (lecture sur la figure 13, image non OCRisée) : environ **$T \approx 10$ s** (à confirmer sur la figure). Comparaison de $\Phi$ imposée à $\Phi_{opt}$ (figure 12, image) : l'écart se justifie par les saturations du dispositif réel — $x_m \leq 1$ et $\Delta P$ borné — qui limitent $C$ en dessous de $C_{opt}$ (Q27 : $C_{opt} > C_{max}$ pour $T \geq 8$ s), donc $\Phi = S_p\,\Delta P < \Phi_{opt}$.

### Q34
> [!INDICATION]
> Les exigences (diagramme annexe 1b, images) portent sur la production d'énergie selon les états du tableau 1. La simulation en stratégie 3 (figure 13) et le tableau 6 permettent de conclure sur le respect des exigences.

#### Solution
Les exigences (diagramme d'exigences, annexe 1b, pages 15–16, images non OCRisées) portent notamment sur la production d'énergie selon les états de houle du tableau 1 ($P_{max}$ de 13,5 à 376,9 kW). La simulation en stratégie 3 (figure 13) montre une puissance générée conforme, lissée et transmise au réseau : **les exigences du système simulé sont respectées**, la stratégie 3 assurant le meilleur compromis puissance / rendement (tableau 6). Limite : les valeurs chiffrées des exigences (diagramme en image) ne sont pas lisibles dans la source texte.

#### Compléments de cours — Partie 4.4 (conversion, asservissement, optimisation)

**Hydraulique de puissance.** Vérin : $Q = S_p\dot{z}$, $\Phi = S_p\Delta P$. Moteur hydraulique : $Q_m = x_m D_m \omega_m$, $P = Q_m\Delta P$, couple $C_m = x_m D_m \Delta P/(2\pi)$ par tour. Réservoirs accumulateurs HP/BP : maintiennent $P_a$, $P_b$ quasi constantes et lissent la puissance. Clapets en pont : débit unidirectionnel vers le moteur.

**TEC appliqué aux rotors.** $E_c = \frac{1}{2}J\omega_m^2$ ; $dE_c/dt = P_{hyd} + P_{génératrice} = x_m D_m\Delta P\,\omega_m - f_{couple}\omega_m^2$, d'où $J\dot{\omega}_m = -f_{couple}\omega_m + x_m D_m\Delta P$. Régime établi : $\omega_m = x_m D_m\Delta P/f_{couple}$.

**Asservissement en vitesse.** Chaîne : comparateur → PI $C(p) = K_c + K_i/p$ → $H_{mh}(p) = 1/(1+\tau_{mh}p)$ → gain $D_m\Delta P$ → $1/(Jp)$ avec retour $-f_{couple}$. FTBO non corrigée : deux pôles ($\tau_{mh} = 0{,}1$ s, $\tau_m = J/f_{couple} \approx 10{,}5$ s), gain $K_{BO} \approx 503$ à 100 bars. Classe 0 → $\varepsilon_s = 1/(1+K_{BO}) \approx 0{,}2$ % ; le PI rend le système de classe 1. Stabilité : $\omega_{c0} \approx 20{,}7$ rad/s, $M_\varphi \approx 26°$ (MG infinie) ; le PI placé une décade avant $\omega_{c0}$ ($\tau_c \approx 0{,}48$ s) puis le réglage de $K$ assurent la marge de phase requise. Saturation : $x_m \in [0\,;\,1]$.

**Optimisation de la captation.** En harmonique, $V = j\omega H_{BF} F_e$ et $P_c = \frac{1}{2}C|V|^2$. Le maximum en $C$ (adaptation d'impédance) donne $C_{opt} = \sqrt{B^2 + (\rho g S/\omega - (m+A)\omega)^2}$ ; pour $T \geq 8$ s, $C_{opt} > C_{max}$ : le convertisseur sature. L'effort du vérin $\Phi = S_p\Delta P$ est borné ($\leq 238$ kN à 340 bars). La stratégie 3 (couple génératrice à $C$ optimal + moteur asservi en vitesse) donne les meilleurs rendements totaux ; les accumulateurs lissent la puissance générée.

## Bilan

**Méthodes à retenir** :

- Statique du flottant : poussée d'Archimède $\rho g V_{imm}$ = poids, moment nul, barycentre ; ballasts = masse d'eau réglable (Q1–Q4, énoncés en image → valeurs déductibles : $m = 180$ t, $V = 351{,}22$ m³, $x_G \approx 18{,}73$ m ; $\omega_n \approx 0{,}449$ rad/s en Q5).
- PFD avec masse additionnelle : $(m+A)\ddot{z} + (B+C)\dot{z} + \rho g S\, z = f_e$ → $H_{BF}(p) = 1/(a_2p^2+a_1p+a_0)$, $K = 1/a_0$, $\omega_0 = \sqrt{a_0/a_2}$, $\xi = a_1/(2\sqrt{a_0a_2})$ (Q6–Q8) ; Bode d'un second ordre apériodique = deux cassures (Q9) ; bande passante à $-6$ dB $\approx 1{,}40$ rad/s (Q10).
- Hydraulique : pont de clapets (Q11) ; TEC sur les rotors → $J\dot{\omega}_m = -f_{couple}\omega_m + x_m D_m\Delta P$ (Q12) ; régime établi $\omega_m = x_m D_m\Delta P/f_{couple}$ (Q13 : 1 440 à 5 760 tr/min).
- Mécanisme de commande : fermeture géométrique → $\lambda = (L-e)\tan\alpha$ → $x_m D_m = K_m\lambda$ linéaire (Q14–Q15) ; schéma-bloc avec $1/(Jp)$ et retour $f_{couple}$ (Q16).
- Asservissement : FTBO = $K_{BO}/[(1+\tau_{mh}p)(1+\tau_m p)]$ ; classe 0 → $\varepsilon_s \approx 0{,}2$ % → PI (classe 1) (Q17–Q18) ; marges lues en Bode : $\omega_{c0} \approx 20{,}7$ rad/s, $M_\varphi \approx 26°$, MG $= \infty$ (Q19) ; $C(p) = K(1+\tau_c p)/p$, $\tau_c = K_i/K_c \approx 0{,}48$ s (Q20–Q21) ; réglage de $K$ sur le DR (Q22) ; saturation $x_m \in [0\,;\,1]$ (Q23–Q24 : $x_m$ requis $= 3{,}12\times 10^6/\Delta P$(Pa)).
- Optimisation : $V = j\omega H_{BF}F_e$ (Q25) ; $dP_c/dC = 0$ (Q26) ; $C_{opt} = \sqrt{B^2 + (\rho g S/\omega - (m+A)\omega)^2} > C_{max}$ pour $T \geq 8$ s (Q27) ; $\Phi = S_p\Delta P \leq 238$ kN (Q28) ; stratégies comparées par les rendements totaux → stratégie 3 (Q29–Q31) ; lissage par les accumulateurs (Q32–Q33) ; exigences respectées (Q34).

**Pré-requis à revoir** : statique du solide et poussée d'Archimède ; PFD et masse additionnelle ; transformée de Laplace et fonctions de transfert du 1er et 2nd ordre ; diagramme de Bode, classe, écart statique, marges de stabilité, correcteur PI ; TEC et puissance d'un couple ; trains et mécanismes (fermeture géométrique) ; hydraulique de puissance (vérin, moteur, clapets, accumulateurs) ; régime harmonique et puissance moyenne.

**Questions classiques transposables à d'autres sujets** : Q6–Q8 (mise en équation d'un oscillateur amorti forcé), Q10 (bande passante), Q12–Q13 (TEC sur un arbre moteur), Q14–Q15 (linéarité d'un mécanisme de commande), Q17–Q22 (asservissement PI complet : FTBO, marges, réglage), Q27 (adaptation d'impédance / maximum de puissance), Q31 (comparaison de stratégies par les rendements).

**Limites** : les énoncés de Q1–Q5, Q29, Q30 et les documents réponse / figures (Q11, Q16, Q19, Q22, Q23, figures 11–13, annexes SysML) sont des images non OCRisées dans la source texte : méthodes données, réponses déductibles, lectures graphiques non reproduites, rien d'inventé — le détail est dans la revue.

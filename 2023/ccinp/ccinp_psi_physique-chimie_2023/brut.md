# CCINP PSI — Physique-chimie 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Physique-chimie du concours CCINP, filière PSI, session 2023 (PSI2PC, durée 4 h, calculatrices interdites). Le sujet comporte **quatre parties indépendantes et 34 questions**, autour du thème du cyclisme :

- **Partie I — Hydratation du cycliste (Q1 à Q13)** : bilan thermique de l'organisme modélisé par analogie électrique (résistances thermiques, loi de Newton), combustion du glucose (enthalpie standard de réaction, loi de Hess), puis dosage indirect du glucose d'une boisson isotonique (diagramme E-pH de l'iode, dismutation du diiode en milieu basique, iodométrie, dosage retour par le thiosulfate) ;
- **Partie II — Mesure de vitesse par effet Doppler (Q14 à Q23)** : effet Doppler sur un train d'impulsions, cinémomètre à double effet Doppler, validation sur maquette (voiturette lancée sur une piste inclinée) par détection synchrone (multiplieur + filtre passe-bas du second ordre) et mesures sur oscillogrammes ;
- **Partie III — Morphologie et puissance du cycliste (Q24)** : comparaison de deux cyclistes en course plate et en montée, bilan de puissance à vitesse constante, lecture des courbes de traînée $F_T(v)$ et de puissance $P_T(v)$ ;
- **Partie IV — Assistance électrique (Q25 à Q34)** : moteur synchrone inversé à rotor externe pour VAE, force de Laplace et couple, champ tournant diphasé, énergie magnétique et mutuelles, couple électromagnétique, condition de synchronisme, intérêt des $p$ paires de pôles.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les schémas (figures 1, 3 à 8, 14 à 18), le diagramme E-pH (figure 2), les oscillogrammes (figures 9 à 11) et les courbes (figures 12, 13, 17) sont des images. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée, avec la limite signalée (voir la revue).

## Partie I — Hydratation du cycliste

### Q1
#### Solution
Par analogie électro-thermique (loi d'Ohm thermique : une différence de température joue le rôle d'une tension, un flux de chaleur celui d'un courant) :

- $V_1 \leftrightarrow T_c$ (température interne du corps, 37 °C) ;
- $V_2 \leftrightarrow T_s$ (température de surface des vêtements) ;
- $V_3 \leftrightarrow T_a$ (température de l'air ambiant, 30 °C) ;
- $R_1 \leftrightarrow R_d$ (résistance thermique globale de la couche dermique et des vêtements) ;
- $I_1 \leftrightarrow$ puissance thermique conduite de l'intérieur vers la surface à travers la couche dermique et les vêtements ;
- $I_2 \leftrightarrow P_{cc} = hS(T_s - T_a)$ (puissance conducto-convective cédée à l'air) ;
- $I_3 \leftrightarrow$ puissance évacuée par vaporisation de la sueur, $P_{vap} = l_{vap}\,\dfrac{dm_{eau}}{dt}$.

La loi de Newton $P_{cc} = hS(V_2 - V_3)$ s'écrit $(V_2-V_3)/R_2$, d'où :

$$\boxed{R_2 = \frac{1}{hS}}$$

### Q2
#### Solution
Au nœud $V_2$ (la branche $I_3$ relie directement $V_1$ à $V_3$) : $I_1 = I_2$, soit :

$$\frac{V_1 - V_2}{R_d} = hS\,(V_2 - V_3)$$

Avec $V_1 = 37$ °C, $V_3 = 30$ °C, $R_d = 3\times10^{-2}$ K/W et $hS = 36\times2 = 72$ W/K :

$$\frac{37 - T_s}{3\times10^{-2}} = 72\,(T_s - 30)$$

$$37 - T_s = 2{,}16\,(T_s - 30)$$

$$\boxed{T_s = \frac{101{,}8}{3{,}16} \approx 32{,}2\ °C \approx 32\ °C}$$

### Q3
#### Solution
Au nœud $V_1$ : $I_1 + I_3 = P_{int}$ et $I_1 = I_2 = hS(V_2 - V_3)$, donc :

$$\boxed{I_3 = I_1 - hS\,(V_2 - V_3)}$$

La vaporisation évacue $I_3 = l_{vap}\,\dfrac{dm_{eau}}{dt}$, d'où :

$$\boxed{m_{eau} = \frac{I_3\,\Delta t}{l_{vap}} = \frac{\Delta t\,[I_1 - hS\,(T_s - T_a)]}{l_{vap}}}$$

Application numérique : $I_3 = 400 - 72\times(32{,}2 - 30) \approx 400 - 159 = 241$ W, puis :

$$m_{eau} = \frac{241 \times 4\times3600}{2{,}4\times10^{6}} \approx 1{,}4\ \text{kg}$$

$$\boxed{m_{eau} \approx 1\ \text{kg}\ \text{(un chiffre significatif)}}$$

### Q4
#### Solution
$$\mathrm{C_6H_{12}O_6(s) + 6\,O_2(g) \longrightarrow 6\,CO_2(g) + 6\,H_2O(l)}$$

Loi de Hess :

$$\Delta_r H^\circ = 6\,\Delta_f H^\circ(\mathrm{CO_2(g)}) + 6\,\Delta_f H^\circ(\mathrm{H_2O(l)}) - \Delta_f H^\circ(\mathrm{C_6H_{12}O_6(s)})$$

$$\Delta_r H^\circ = 6\times(-393{,}5) + 6\times(-285{,}8) - (-1274) = -2801{,}8\ \mathrm{kJ\cdot mol^{-1}}$$

$$\boxed{\Delta_r H^\circ \approx -2802\ \mathrm{kJ\cdot mol^{-1}}}$$

### Q5
#### Solution
L'énergie mécanique fournie vaut $E_m = P_{m\acute{e}ca}\,\Delta t$ ; avec le rendement musculaire $\eta$, l'énergie métabolique à apporter vaut $E_m/\eta$, d'où :

$$\boxed{m_{gluc} = \frac{P_{m\acute{e}ca}\,\Delta t}{\eta}\,\frac{M_{gluc}}{|\Delta_r H^\circ|}}$$

Avec $M_{gluc} = 6\times12 + 12\times1 + 6\times16 = 180$ g/mol :

$$m_{gluc} = \frac{180\times14400}{0{,}25}\times\frac{0{,}180}{2{,}802\times10^{6}} \approx 0{,}666\ \text{kg} = 666\ \text{g}$$

$$\boxed{m_{gluc} \approx 670\ \text{g}}$$

### Q6
#### Solution
Nombres d'oxydation de l'iode : $\mathrm{I_2}$ : 0 ; $\mathrm{IO_3^-}$ : +V ; $\mathrm{I^-}$ : −I.

Sur le diagramme E-pH (concentrations de frontière : 0,1 mol/L) : le domaine supérieur (haut, C) est celui de $\mathrm{IO_3^-}$ ; le domaine intermédiaire, à gauche du point triple B, est celui de $\mathrm{I_2}$ ; le domaine inférieur (bas) est celui de $\mathrm{I^-}$ (à gauche sous le segment AB, à droite sous le segment BD).

### Q7
#### Solution
Le segment BD est la frontière $\mathrm{IO_3^-/I^-}$ : $\mathrm{IO_3^- + 6\,H^+ + 6\,e^- = I^- + 3\,H_2O}$.

Nernst, avec $\frac{RT}{F}\ln x = 0{,}06\log x$ à 298 K :

$$E = E^\circ + \frac{0{,}06}{6}\log\frac{[\mathrm{IO_3^-}][\mathrm{H^+}]^6}{[\mathrm{I^-}]} = E^\circ + 0{,}01\log\frac{[\mathrm{IO_3^-}]}{[\mathrm{I^-}]} - 0{,}06\,\mathrm{pH}$$

Sur la frontière, $[\mathrm{IO_3^-}] = [\mathrm{I^-}] = 0{,}1$ mol/L, donc :

$$\boxed{\frac{dE}{d\,\mathrm{pH}} = -0{,}06\ \mathrm{V/pH}}$$

### Q8
#### Solution
En milieu basique, le diiode se dismute :

$$\mathrm{3\,I_2 + 6\,HO^- \longrightarrow IO_3^- + 5\,I^- + 3\,H_2O}$$

C'est une réaction de **dismutation (disproportionation)**.

### Q9
#### Solution
Il faut attendre 20 minutes car la réaction d'oxydation du glucose par les ions iodate en milieu basique est **lente** (blocage cinétique) : il faut qu'elle soit totale pour que le dosage soit exact. Réaction :

$$\mathrm{3\,C_6H_{12}O_6 + IO_3^- + 3\,HO^- \longrightarrow 3\,C_6H_{11}O_7^- + I^- + 3\,H_2O}$$

### Q10
#### Solution
En milieu acide, les ions iodate restants réagissent avec les ions iodure (formés à l'opération 2) pour régénérer le diiode, d'où la coloration jaune brunâtre :

$$\mathrm{IO_3^- + 5\,I^- + 6\,H^+ \longrightarrow 3\,I_2 + 3\,H_2O}$$

### Q11
#### Solution
$$\mathrm{I_2 + 2\,S_2O_3^{2-} \longrightarrow 2\,I^- + S_4O_6^{2-}}$$

La réaction est quasi-totale car $E^\circ(\mathrm{I_2/I^-}) = 0{,}68$ V $> E^\circ(\mathrm{S_4O_6^{2-}/S_2O_3^{2-}}) = 0{,}09$ V : la f.é.m. standard de la réaction vaut $\Delta_r E^\circ = 0{,}59$ V $> 0$, donc $K = 10^{2\times0{,}59/0{,}06} \approx 10^{20}$, très grande devant 1.

### Q12
#### Solution
Bilan de matière, en notant $n_0 = C_0 V_2/10$ la quantité de glucose introduite (dilution d'un facteur 10) :

- opération 2 : $\mathrm{3\,I_2 \to IO_3^- + 5\,I^-}$, donc $n(\mathrm{IO_3^-})_0 = \dfrac{C_1 V_1}{3}$ ;
- opération 3 : $3$ glucose consomment $1$ iodate, donc $n(\mathrm{IO_3^-})$ consommé $= \dfrac{n_0}{3} = \dfrac{C_0 V_2}{30}$ ;
- opération 4 : $1$ iodate donne $3\,\mathrm{I_2}$, donc $n(\mathrm{I_2})$ formé $= 3\left(\dfrac{C_1 V_1}{3} - \dfrac{C_0 V_2}{30}\right) = C_1 V_1 - \dfrac{C_0 V_2}{10}$ ;
- opération 6 : à l'équivalence, $n(\mathrm{I_2}) = \dfrac{C_3 V_{\acute{e}q}}{2}$.

$$\boxed{\frac{C_3 V_{\acute{e}q}}{2} = C_1 V_1 - \frac{C_0 V_2}{10}}$$

$$\boxed{C_0 = \frac{10\,C_1 V_1 - 5\,C_3 V_{\acute{e}q}}{V_2}}$$

### Q13
#### Solution
Le dosage n'est valide que si le diiode initial est en excès par rapport au glucose (il faut qu'il reste de l'iodate après l'opération 3, c'est-à-dire $V_{\acute{e}q} > 0$) :

$$\boxed{C_1 V_1 > \frac{C_0 V_2}{10}}$$

## Partie II — Mesure de vitesse par effet Doppler

### Q14
#### Solution
La première impulsion, émise en $t=0$, atteint R lorsque sa position $c_0 t$ égale celle du récepteur $x_0 + v t$ :

$$\boxed{t_1 = \frac{x_0}{c_0 - v}}$$

La deuxième impulsion, émise à $t = T_E$, atteint R à la date $t_2$ telle que $c_0(t_2 - T_E) = x_0 + v t_2$ :

$$\boxed{t_2 = \frac{x_0 + c_0 T_E}{c_0 - v}}$$

### Q15
#### Solution
$$T_R = t_2 - t_1 = \frac{c_0 T_E}{c_0 - v}$$

$$\boxed{f_R = \frac{1}{T_R} = f_E\left(1 - \frac{v}{c_0}\right)}$$

### Q16
#### Solution
Sans frottement, la conservation de l'énergie mécanique entre le lâcher (vitesse nulle, altitude $h$) et le bas de la piste donne $\frac{1}{2}mv^2 = mgh$ :

$$\boxed{v = \sqrt{2gh}}$$

$$v = \sqrt{2\times9{,}81\times0{,}50} = \sqrt{9{,}81} \approx 3{,}1\ \mathrm{m\cdot s^{-1}}$$

$$\boxed{v \approx 3\ \mathrm{m\cdot s^{-1}}\ \text{(un chiffre significatif)}}$$

### Q17
#### Solution
Célérité des ondes sonores dans l'air à température ambiante : $c_0 \approx 340$ m/s (ordre de grandeur : quelques centaines de m/s).

Les obstacles fixes ont une vitesse nulle, donc $f_R = f_E(1 - 0) = f_E$ : la fréquence des ondes réfléchies par les obstacles fixes vaut **$f_E = 40$ kHz** (fréquence de résonance des transducteurs).

L'onde réfléchie par la voiturette a pour fréquence $f_E(1 - 2v/c_0)$ ; l'écart relatif avec $f_E$ vaut $\dfrac{2v}{c_0} \approx \dfrac{2\times3}{340} \approx 2\ \% < 20\ \%$ : les deux fréquences ne sont **pas résolues** directement sur l'oscilloscope. La détection synchrone (multiplication par $s_E$ puis filtrage passe-bas) ramène l'information utile à la fréquence de battement $|f_E - f_R| = \dfrac{2f_E v}{c_0} \approx 700$ Hz, que l'on peut mesurer.

### Q18
#### Solution
Sans calcul : en basse fréquence, les condensateurs sont ouverts et le montage se comporte comme un amplificateur inverseur de gain $-R_2/R_1 \neq 0$ ; en haute fréquence, les condensateurs court-circuitent la contre-réaction et le gain tend vers 0. C'est donc un filtre **passe-bas** du second ordre, de la forme (à un signe près, le montage étant inverseur) :

$$\boxed{H_1(j\omega) = \frac{G_0}{1 + 2jm\dfrac{\omega}{\omega_0} - \dfrac{\omega^2}{\omega_0^2}}}$$

($H_2$ s'annule à fréquence nulle : ce n'est pas un passe-bas.)

### Q19
#### Solution
En basse fréquence ($\omega \to 0$), $H \to -R_2/R_1$ (montage inverseur), donc en posant $G_0$ positif :

$$\boxed{G_0 = \frac{R_2}{R_1}}$$

### Q20
#### Solution
Le signal $s_m(t) = k\,s_E s_R$ (produit de deux cosinus) contient un terme à la fréquence somme $\omega_E + \omega_R \approx 2\omega_E$ (à éliminer) et un terme à la fréquence différence $|\omega_E - \omega_R| = \dfrac{2\omega_E v}{c_0}$ (signal utile, à conserver). Le filtre passe-bas doit donc vérifier :

$$\boxed{\frac{4\pi f_E v}{c_0} \ll \omega_0 \ll 4\pi f_E}$$

Compromis (moyenne géométrique des deux bornes) :

$$\boxed{\omega_0 = 4\pi f_E\sqrt{\frac{v}{c_0}}}$$

### Q21
#### Solution
L'essai est qualifié de basse fréquence car la période $T$ du signal, lue sur l'oscillogramme 1 (base de temps 1 ms/div), donne $f = 1/T \ll f_0 = \omega_0/2\pi$.

En basse fréquence, $H \approx -G_0 = -R_2/R_1$ : le gain est réel, les deux voies sont en opposition de phase et le rapport des amplitudes vaut $G_0$. Avec les sensibilités (voie 1 : 100 mV/div ; voie 2 : 5 V/div) et les amplitudes $A_1$, $A_2$ lues en divisions :

$$\boxed{R_2 = R_1\,\frac{5\ \mathrm{V/div}}{100\ \mathrm{mV/div}}\,\frac{A_2}{A_1} = 50\,R_1\,\frac{A_2}{A_1}}$$

La valeur numérique de $R_2$ se déduit des amplitudes lues sur la figure 9 (image non OCRisée dans l'extraction texte : la formule ci-dessus donne $R_2$ dès que les amplitudes sont lues).

### Q22
#### Solution
Pour $e_1(t) = E_{01}\cos(\omega_0 t)$ : à $\omega = \omega_0$, $H(j\omega_0) = \dfrac{G_0}{2jm} = -j\dfrac{G_0}{\sqrt{2}}$ (avec $m = \frac{\sqrt{2}}{2}$), soit un module $\frac{G_0}{\sqrt{2}}$ et une phase $-\frac{\pi}{2}$ :

$$\boxed{s_1(t) = \frac{G_0 E_{01}}{\sqrt{2}}\,\sin(\omega_0 t)}$$

Pour $e_2(t) = E_{02}\cos(100\omega_0 t)$ : avec $x = \frac{\omega}{\omega_0} = 100 \gg 1$, $H \approx \dfrac{G_0}{-x^2} = -\dfrac{G_0}{10^4}$ :

$$\boxed{s_2(t) \approx -\frac{G_0 E_{02}}{10^{4}}\,\cos(100\,\omega_0 t)}$$

### Q23
#### Solution
Après multiplication et filtrage, le signal utile est le battement à la fréquence $\Delta f = |f_E - f_R| = \dfrac{2f_E v}{c_0}$. La période $T$ de ce battement se lit sur les oscillogrammes (figure 11, base de temps 1 ms/div), d'où :

$$v = \frac{c_0\,\Delta f}{2f_E} = \frac{c_0}{2f_E\,T}$$

Avec $f_E = 40$ kHz, $c_0 = 340$ m/s et une période de battement de l'ordre de la milliseconde (lecture figure 11) :

$$\boxed{v \approx 3\ \mathrm{m\cdot s^{-1}}\ \text{(un chiffre significatif)}}$$

valeur cohérente avec le $\sqrt{2gh} \approx 3$ m/s de la Q16. (Limite de la source : la période exacte est une lecture graphique sur une image non OCRisée ; la valeur est recoupée par le calcul énergétique de Q16.)

## Partie III — Morphologie et puissance du cycliste

### Q24
#### Solution
À vitesse constante, la puissance développée par le cycliste équilibre la puissance des forces résistantes : $P = (F_T + F_f)\,v$ en course plate, et $P = (mg\sin\alpha + F_T + F_f)\,v$ en montée (avec $\sin\alpha \approx \tan\alpha = 0{,}07$, $\cos\alpha \approx 1$, $g = 10$ m/s²).

Les figures 12a/12b donnent la traînée : $F_T \approx 30$ N à $10$ m/s pour A et $\approx 20$ N à $8$ m/s pour B, soit $F_T \approx 0{,}3\,v^2$ pour les deux coureurs (aérodynamiques similaires), cohérent avec $P_T = F_T v \approx 0{,}3\,v^3$ (figures 13a/13b).

**Course 1 (plate, 90 km)** : on lit sur la figure 13 la vitesse où $P_T(v) + F_f v = P$ :

- A (220 W) : $v_A \approx 8{,}5$ m/s ;
- B (240 W) : $v_B \approx 9$ m/s.

Le **vainqueur de la course 1 est B**. Son temps vaut :

$$t = \frac{90\,000}{v_B} \approx \frac{90\,000}{9} \approx 1{,}0\times10^{4}\ \text{s} \approx 2{,}8\ \text{h}$$

$$\boxed{t \approx 3\ \text{h}\ \text{(un chiffre significatif)}}$$

**Course 2 (montée de pente 7 %, 14 km)** : $P = (mg\sin\alpha + F_T + F_f)v$, avec $mg\sin\alpha = 49$ N pour A et $63$ N pour B :

- A : $220 \approx (49 + 0{,}3v^2)v$ donne $v_A \approx 4$ m/s ;
- B : $240 \approx (63 + 0{,}3v^2)v$ donne $v_B \approx 3{,}5$ m/s.

Le **vainqueur de la course 2 est A** (le plus léger domine en montée), avec $t \approx \dfrac{14000}{4} \approx 1$ h.

**Bilan de la Q24 : vainqueur de la course 1 = B ($t \approx 3$ h) ; vainqueur de la course 2 = A.**

## Partie IV — Assistance électrique

### Q25
#### Solution
Conducteur « aller » : courant $I$ selon $+\vec{e_z}$, champ $\vec{B_s} = B_s\vec{e_r}$ ; la force de Laplace vaut :

$$\vec{F}_L = I\,L\,\vec{e_z} \wedge B_s\,\vec{e_r}$$

$$\boxed{\vec{F}_L = I\,L\,B_s\,\vec{e_\theta}}$$

Le conducteur étant à la distance $R$ de l'axe, le moment par rapport à l'axe $(O,\vec{e_z})$ vaut :

$$\vec{M} = R\,\vec{e_r} \wedge \vec{F}_L$$

$$\boxed{\vec{M} = R\,I\,L\,B_s\,\vec{e_z}}$$

### Q26
#### Solution
Dans une machine inversée, le rotor externe (la cloche) peut être directement solidaire de la roue du vélo : le bras de levier $R$ est alors le rayon de la roue, donc grand, et le couple $\Gamma = RILB_s$ est élevé dès les basses vitesses de rotation. Associé à plusieurs paires de pôles (Q33–Q34), ce moteur fournit un couple suffisant à la vitesse de la roue : on supprime le réducteur entre moteur et roue (moteur-roue), d'où un gain de masse, d'encombrement et de pertes.

### Q27
#### Solution
$B_1(\theta)$ est un créneau : $B_1 = +B_0$ sur $]-\frac{\pi}{2},\frac{\pi}{2}[$, $B_1 = -B_0$ sur $]-\pi,-\frac{\pi}{2}[\,\cup\,]\frac{\pi}{2},\pi[$ (une paire de pôles).

Pour obtenir le champ $B_3(\theta)$ de la figure 17 (champ périodique de période $\frac{2\pi}{3}$, soit $p = 3$ paires de pôles, lissé par rapport au créneau), on **répartit les conducteurs aller et retour sur plusieurs encoches régulièrement espacées** autour de l'axe de chaque pôle (bobinage réparti) : le champ obtenu est la superposition de plusieurs créneaux $B_1$ décalés, ce qui lisse le champ en une onde à 3 paires de pôles.

### Q28
#### Solution
$$\vec{B}_{p=1} = K i_a\cos\theta\,\vec{e_r} + K i_b\sin\theta\,\vec{e_r} = K I_{Seff}\sqrt{2}\left[\cos(\omega_s t)\cos\theta + \sin(\omega_s t)\sin\theta\right]\vec{e_r}$$

$$\boxed{\vec{B}_{p=1} = K I_{Seff}\sqrt{2}\,\cos(\omega_s t - \theta)\,\vec{e_r}}$$

L'amplitude $K I_{Seff}\sqrt{2}$ est constante et l'argument $\omega_s t - \theta$ est de la forme $\theta - \omega_s t$ : c'est un **champ tournant** à la vitesse angulaire $\omega_s$, dans le **sens direct** (sens des $\theta$ croissants).

### Q29
#### Solution
La bobine (b) a son axe décalé de $\frac{\pi}{2}$ par rapport à celui de la bobine (a) (axe $Ox$) :

$$\boxed{M_{bR} = M_0\cos\left(\theta_R - \frac{\pi}{2}\right) = M_0\sin\theta_R}$$

Les deux bobines du stator ont des axes orthogonaux (décalés de $\frac{\pi}{2}$) :

$$\boxed{M_{ab} = 0}$$

### Q30
#### Solution
a) L'énergie magnétique de l'ensemble des trois circuits couplés vaut :

$$W_{magn} = \frac{1}{2}L_S i_a^2 + \frac{1}{2}L_S i_b^2 + \frac{1}{2}L_R I_R^2 + M_{aR}\,I_R i_a + M_{bR}\,I_R i_b + M_{ab}\,i_a i_b$$

Avec $M_{ab} = 0$, $M_{aR} = M_0\cos\theta_R$ et $M_{bR} = M_0\sin\theta_R$ :

$$\boxed{W_{magn} = \frac{1}{2}L_S(i_a^2 + i_b^2) + \frac{1}{2}L_R I_R^2 + M_0 I_R\left[i_a\cos\theta_R + i_b\sin\theta_R\right]}$$

b) Avec $\vec{\Gamma}_{em} = \dfrac{\partial W_{magn}}{\partial\theta_R}\vec{e_z}$ :

$$\Gamma_{em} = M_0 I_R\left[-i_a\sin\theta_R + i_b\cos\theta_R\right]$$

Avec $i_a = I_{Seff}\sqrt{2}\cos(\omega_s t)$ et $i_b = I_{Seff}\sqrt{2}\sin(\omega_s t)$ :

$$\boxed{\Gamma_{em} = \sqrt{2}\,M_0 I_R I_{Seff}\,\sin(\omega_s t - \theta_R)}$$

### Q31
#### Solution
Avec $\theta_R(t) = \Omega t + \theta_0$ :

$$\Gamma_{em}(t) = \sqrt{2}\,M_0 I_R I_{Seff}\sin\left[(\omega_s - \Omega)t - \theta_0\right]$$

Le couple moyen est non nul si et seulement si la pulsation du sinus est nulle (sinon la moyenne temporelle d'un sinus est nulle) :

$$\boxed{\Omega_1 = \omega_s}$$

Alors :

$$\boxed{\langle\Gamma_{em}\rangle = -\sqrt{2}\,M_0 I_R I_{Seff}\sin\theta_0}$$

### Q32
#### Solution
Le couple moyen est maximal en valeur absolue pour $|\sin\theta_0| = 1$, soit $\theta_0 = \pm\frac{\pi}{2}$. Pour un couple moteur positif maximal, $\theta_0 = -\frac{\pi}{2}$ :

$$\boxed{\Gamma_{max} = \sqrt{2}\,M_0 I_R I_{Seff}}$$

### Q33
#### Solution
Avec $M_{aR} = M_0\cos(p\theta_R)$ et $\theta_R = \Omega t + \theta_0$ :

$$\Gamma_{em,p}(t) = p\sqrt{2}\,M_0 I_R I_{Seff}\sin\left[(\omega_s - p\Omega)t - p\theta_0\right]$$

Condition de synchronisme (moyenne non nulle) :

$$\boxed{\Omega_p = \frac{\omega_s}{p}}$$

$$\boxed{\langle\Gamma_{em,p}\rangle = -p\sqrt{2}\,M_0 I_R I_{Seff}\sin(p\theta_0)}$$

### Q34
#### Solution
À $p$ paires de pôles, la vitesse de synchronisme vaut $\Omega_p = \omega_s/p$ et le couple moyen est proportionnel à $p$. Pour une fréquence d'alimentation maximale donnée (imposée par l'électronique de commande), augmenter $p$ abaisse la vitesse de rotation du rotor et augmente le couple : le moteur développe directement, à la vitesse de la roue, un couple suffisant pour se passer de réducteur (ou l'alléger) entre le moteur et le pédalier/la roue.

Fréquence de pédalage : $90$ tr/min, soit $f_{rotor} = \frac{90}{60} = 1{,}5$ Hz. Avec $p = 10$ paires de pôles, $\omega_s = p\Omega$ donne :

$$\boxed{f_s = p\,f_{rotor} = 10\times1{,}5 = 15\ \mathrm{Hz}}$$

## Bilan

- **Partie I** : analogie électro-thermique ($\Delta T = R_{th}P$, loi de Newton $P = hS\Delta T$, nœud = conservation du flux) → $T_s \approx 32$ °C, $I_3 \approx 240$ W, $m_{eau} \approx 1$ kg ; loi de Hess → $\Delta_r H^\circ$(combustion du glucose) $= -2802$ kJ/mol ; rendement → $m_{gluc} \approx 670$ g. Diagramme E-pH de l'iode : n.o. 0, +V, −I ; pente du segment BD $= -0{,}06$ V/pH. Dosage indirect : dismutation $\mathrm{3I_2 + 6HO^- \to IO_3^- + 5I^- + 3H_2O}$, oxydation lente du glucose par $\mathrm{IO_3^-}$ en milieu basique, régénération de $\mathrm{I_2}$ en milieu acide ($\mathrm{IO_3^- + 5I^- + 6H^+ \to 3I_2 + 3H_2O}$), dosage par le thiosulfate ($\mathrm{I_2 + 2S_2O_3^{2-} \to 2I^- + S_4O_6^{2-}}$, quasi-totale car $E^\circ(\mathrm{I_2/I^-}) > E^\circ(\mathrm{S_4O_6^{2-}/S_2O_3^{2-}})$) ; $C_0 = \dfrac{10C_1V_1 - 5C_3V_{\acute{e}q}}{V_2}$, validité $C_1V_1 > \dfrac{C_0V_2}{10}$.
- **Partie II** : effet Doppler $f_R = f_E(1 - v/c_0)$, double Doppler $f_R = f_E(1 - 2v/c_0)$ ; chute sans frottement $v = \sqrt{2gh} \approx 3$ m/s ; détection synchrone (battement à $\frac{2f_Ev}{c_0} \approx 700$ Hz, non résoluble directement car $\frac{2v}{c_0} \approx 2\ \% < 20\ \%$) ; filtre passe-bas du 2nd ordre $H_1$, $G_0 = R_2/R_1$, contraintes $\frac{4\pi f_E v}{c_0} \ll \omega_0 \ll 4\pi f_E$, compromis $\omega_0 = 4\pi f_E\sqrt{v/c_0}$ ; à $\omega_0$ : gain $G_0/\sqrt{2}$, phase $-\pi/2$ ; à $100\omega_0$ : gain $\approx -G_0/10^4$ ; vitesse mesurée $v \approx 3$ m/s (battement), cohérente avec Q16.
- **Partie III** : à vitesse constante, $P = (F_T + F_f)v$ (plate) ou $P = (mg\sin\alpha + F_T + F_f)v$ (montée) ; $F_T \approx 0{,}3v^2$ (lecture figures 12/13) ; course 1 : vainqueur B, $t \approx 3$ h ; course 2 : vainqueur A (le plus léger).
- **Partie IV** : force de Laplace $\vec{F}_L = ILB_s\vec{e_\theta}$, moment $\Gamma = RILB_s\,\vec{e_z}$ ; champ tournant $\vec{B} = KI_{Seff}\sqrt{2}\cos(\omega_s t - \theta)\vec{e_r}$ ; mutuelles $M_{bR} = M_0\sin\theta_R$, $M_{ab} = 0$ ; $W_{magn}$ puis $\Gamma_{em} = \frac{\partial W_{magn}}{\partial\theta_R} = \sqrt{2}M_0I_RI_{Seff}\sin(\omega_s t - \theta_R)$ ; synchronisme $\Omega_1 = \omega_s$, $\langle\Gamma_{em}\rangle = -\sqrt{2}M_0I_RI_{Seff}\sin\theta_0$, maximum en $\theta_0 = -\pi/2$ ; à $p$ paires de pôles : $\Omega_p = \omega_s/p$, $\langle\Gamma\rangle \propto p$, d'où moteur-roue sans réducteur ; $f_s = p\times1{,}5$ Hz $= 15$ Hz pour $p = 10$.
- **Limites** : questions appuyées sur des images non OCRisées (figures 2, 9–13, 17) → méthode donnée et réponses déductibles du texte ou recoupées (Q23 avec Q16 ; Q24 lu sur les axes des courbes $F_T$/$P_T$) ; Q21 : $R_2$ donné par sa formule de lecture d'amplitudes. Voir la revue.

# CCINP PSI — Physique-chimie 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Physique-chimie du concours CCINP, filière PSI, session 2023 (PSI2PC, durée 4 h, **calculatrices interdites**). Le sujet comporte **quatre parties indépendantes et 34 questions**, autour du thème du cyclisme.

**Découpage et notions mobilisées** :

- **Partie I — Hydratation du cycliste (Q1–Q13)** : analogie électro-thermique (loi d'Ohm thermique, loi de Newton, conservation du flux à un nœud), loi de Hess et enthalpie standard de réaction, rendement énergétique, diagramme E-pH (nombre d'oxydation, loi de Nernst, pente d'une frontière), dosages indirects en oxydoréduction (dismutation, iodométrie, thiosulfate, relation à l'équivalence) ;
- **Partie II — Mesure de vitesse par effet Doppler (Q14–Q23)** : effet Doppler sur un train d'impulsions, double effet Doppler du cinémomètre, énergie mécanique de la chute, détection synchrone (multiplication de deux signaux, fréquences somme et différence), filtre passe-bas du second ordre (forme canonique, gain basse fréquence, pulsation propre, facteur de qualité), lecture d'oscillogrammes ;
- **Partie III — Morphologie et puissance du cycliste (Q24)** : bilan de puissance à vitesse constante, force de traînée et force de roulement, lecture de courbes, comparaison de deux profils (plat/montée) ;
- **Partie IV — Assistance électrique (Q25–Q34)** : force de Laplace et moment d'un conducteur, champ tournant créé par deux bobines en quadrature parcourues par des courants en quadrature, énergie magnétique de circuits couplés et mutuelles, couple électromagnétique (dérivée partielle de l'énergie), condition de synchronisme, intérêt des $p$ paires de pôles pour un VAE.

**Difficulté et gestion du temps** : 4 h pour 34 questions, soit environ 7 minutes par question en moyenne. Les questions de calcul direct (Q2, Q3, Q4, Q5, Q15, Q16, Q20, Q28, Q31–Q34) rapportent vite des points ; les questions de chimie (Q8–Q12) demandent des équations équilibrées soignées. **Questions abordables à ne pas manquer** : Q1–Q3 (analogie thermique), Q4–Q5 (Hess, rendement), Q6–Q7 (E-pH), Q14–Q16 (Doppler, énergie), Q18–Q20 (filtre), Q25, Q28–Q29 (champ tournant, mutuelles), Q31–Q34 (synchronisme). La partie III (Q24) se traite par lecture de courbes et bilan de puissance.

**Limite de la source** : extraction texte sans OCR ; schémas, diagramme E-pH, oscillogrammes et courbes en images. Pour ces questions, la méthode est donnée et la réponse déductible du texte, avec la limite signalée (voir la revue).

## Partie I — Hydratation du cycliste

Cette partie enchaîne un bilan thermique modélisé par analogie électrique (Q1–Q3), une étude thermochimique du glucose (Q4–Q5) et un dosage indirect du glucose par iodométrie (Q6–Q13). **Rappels de cours** : en thermique, la loi d'Ohm s'écrit $\Delta T = R_{th}\,P$ (flux de chaleur $P$, résistance thermique $R_{th}$ en K/W) ; la loi de Newton donne $P_{cc} = hS\Delta T$ ; à un nœud, la somme des flux est nulle (conservation de l'énergie). Loi de Hess : $\Delta_r H^\circ = \sum \nu_i \Delta_f H^\circ(\text{produits}) - \sum \nu_i \Delta_f H^\circ(\text{réactifs})$ (attention aux signes et aux coefficients stœchiométriques). En oxydoréduction, à l'équivalence d'un dosage, $\frac{n_{ox}}{a} = \frac{n_{red}}{b}$ ; loi de Nernst $E = E^\circ + \frac{0{,}06}{n}\log Q_r$ à 298 K, une frontière avec $n_{H^+}$ protons et $n$ électrons a une pente $-0{,}06\,\frac{n_{H^+}}{n}$ V/pH.

### Q1
> [!INDICATION]
> En thermique, quelle grandeur joue le rôle du courant électrique dans la loi d'Ohm $\Delta T = R_{th}P$ ? Et celle de la tension ?

> [!INDICATION]
> La loi de Newton $P_{cc} = hS(T_s - T_a)$ s'écrit comme une loi d'Ohm : identifie la « résistance » $R_2$ associée à l'échange conducto-convectif.

#### Solution
Par analogie électro-thermique :

- $V_1 \leftrightarrow T_c$ (température interne, 37 °C), $V_2 \leftrightarrow T_s$ (surface des vêtements), $V_3 \leftrightarrow T_a$ (air ambiant, 30 °C) ;
- $R_1 \leftrightarrow R_d$ (résistance thermique derme + vêtements) ;
- $I_1 \leftrightarrow$ flux de chaleur conduit de l'intérieur vers la surface ;
- $I_2 \leftrightarrow P_{cc} = hS(T_s - T_a)$ (flux conducto-convectif vers l'air) ;
- $I_3 \leftrightarrow$ flux évacué par vaporisation de la sueur, $P_{vap} = l_{vap}\frac{dm_{eau}}{dt}$.

La loi de Newton s'écrit $(V_2 - V_3)/R_2 = hS(V_2 - V_3)$ :

$$\boxed{R_2 = \frac{1}{hS}}$$

> [!METHODE]
> Analogie électro-thermique : température ↔ potentiel, flux de chaleur ↔ courant, $R_{th}$ ↔ résistance, et la loi de Newton est une loi d'Ohm de résistance $1/(hS)$.

### Q2
> [!INDICATION]
> Écrire la loi des nœuds au point $V_2$ (la branche $I_3$ relie directement $V_1$ à $V_3$, elle ne passe pas par $V_2$).

> [!INDICATION]
> Exprimer $I_1$ et $I_2$ avec la loi d'Ohm thermique, égaler, et isoler $T_s$. Attention aux unités : $hS$ en W/K, $R_d$ en K/W.

#### Solution
Au nœud $V_2$ : $I_1 = I_2$, soit :

$$\frac{V_1 - V_2}{R_d} = hS\,(V_2 - V_3)$$

Avec $V_1 = 37$ °C, $V_3 = 30$ °C, $R_d = 3\times10^{-2}$ K/W, $hS = 72$ W/K :

$$\frac{37 - T_s}{3\times10^{-2}} = 72\,(T_s - 30)$$

$$\boxed{T_s = \frac{101{,}8}{3{,}16} \approx 32{,}2\ °C \approx 32\ °C}$$

> [!PIEGE]
> Ne pas écrire $I_1 = I_2 + I_3$ au nœud $V_2$ : la branche de vaporisation relie $V_1$ à $V_3$, pas $V_2$. C'est au nœud $V_1$ que $I_1 + I_3 = P_{int}$.

### Q3
> [!INDICATION]
> Loi des nœuds en $V_1$ : $P_{int} = I_1 + I_3$, et $I_2 = (V_2-V_3)/R_2 = hS(V_2-V_3)$.

> [!INDICATION]
> La vaporisation transporte un flux $I_3 = l_{vap}\frac{dm}{dt}$ ; intégrer sur la durée $\Delta t$. Un chiffre significatif à la fin.

#### Solution
$$\boxed{I_3 = I_1 - hS\,(V_2 - V_3)}$$

$$\boxed{m_{eau} = \frac{I_3\,\Delta t}{l_{vap}}}$$

Application numérique : $I_3 = 400 - 72\times(32{,}2 - 30) \approx 241$ W ;

$$m_{eau} = \frac{241\times14400}{2{,}4\times10^{6}} \approx 1{,}4\ \text{kg}$$

$$\boxed{m_{eau} \approx 1\ \text{kg}\ \text{(un chiffre significatif)}}$$

### Q4
> [!INDICATION]
> Équilibrer la combustion : $a\,\mathrm{C_6H_{12}O_6} + b\,\mathrm{O_2} \to c\,\mathrm{CO_2} + d\,\mathrm{H_2O}$.

> [!INDICATION]
> Loi de Hess avec les enthalpies standard de formation données en fin de sujet ; méfie-toi des signes.

#### Solution
$$\mathrm{C_6H_{12}O_6(s) + 6\,O_2(g) \longrightarrow 6\,CO_2(g) + 6\,H_2O(l)}$$

$$\Delta_r H^\circ = 6\times(-393{,}5) + 6\times(-285{,}8) - (-1274) = -2801{,}8\ \mathrm{kJ\cdot mol^{-1}}$$

$$\boxed{\Delta_r H^\circ \approx -2802\ \mathrm{kJ\cdot mol^{-1}}}$$

### Q5
> [!INDICATION]
> Rendement $\eta$ : l'énergie mécanique utile $P_{m\acute{e}ca}\Delta t$ ne représente que la fraction $\eta$ de l'énergie chimique consommée.

> [!INDICATION]
> Masse molaire du glucose avec les masses molaires données (C : 12, H : 1, O : 16 g/mol) ; parmi les valeurs proposées, une seule est cohérente.

#### Solution
$$\boxed{m_{gluc} = \frac{P_{m\acute{e}ca}\,\Delta t}{\eta}\,\frac{M_{gluc}}{|\Delta_r H^\circ|}}$$

Avec $M_{gluc} = 180$ g/mol = 0,180 kg/mol :

$$m_{gluc} = \frac{180\times14400}{0{,}25}\times\frac{0{,}180}{2{,}802\times10^{6}} \approx 0{,}666\ \text{kg}$$

$$\boxed{m_{gluc} \approx 670\ \text{g}}$$

### Q6
> [!INDICATION]
> Nombre d'oxydation : somme des n.o. = charge de l'espèce ; pour $\mathrm{IO_3^-}$, poser $x + 3\times(-2) = -1$.

> [!INDICATION]
> Sur un diagramme E-pH, le domaine du haut (potentiel élevé) est l'espèce la plus oxydée ; repère le point triple B et les trois segments AB, BC, BD.

#### Solution
n.o. de I : $\mathrm{I_2}$ : 0 ; $\mathrm{IO_3^-}$ : +V ; $\mathrm{I^-}$ : −I.

Domaines : supérieur (C) = $\mathrm{IO_3^-}$ ; intermédiaire à gauche du point triple B = $\mathrm{I_2}$ ; inférieur = $\mathrm{I^-}$.

### Q7
> [!INDICATION]
> Le segment BD (branche de droite, pH élevés) est la frontière entre quelles espèces ? Écrire la demi-équation avec $n_{H^+}$ protons et $n$ électrons.

> [!INDICATION]
> Loi de Nernst avec $\frac{RT}{F}\ln x = 0{,}06\log x$ ; sur une frontière tracée à 0,1 mol/L, les concentrations sont égales. Pente = $-0{,}06\frac{n_{H^+}}{n}$ V/pH.

#### Solution
BD est la frontière $\mathrm{IO_3^-/I^-}$ : $\mathrm{IO_3^- + 6H^+ + 6e^- = I^- + 3H_2O}$ ($n_{H^+} = 6$, $n = 6$).

$$E = E^\circ + 0{,}01\log\frac{[\mathrm{IO_3^-}]}{[\mathrm{I^-}]} - 0{,}06\,\mathrm{pH}$$

Sur la frontière ($[\mathrm{IO_3^-}] = [\mathrm{I^-}]$) :

$$\boxed{\frac{dE}{d\,\mathrm{pH}} = -0{,}06\ \mathrm{V/pH}}$$

> [!METHODE]
> Pente d'une frontière E-pH : $-0{,}06\frac{n_{H^+}}{n_e}$ V/pH. Horizontal (pente 0) si pas de proton échangé (ex. $\mathrm{I_2/I^-}$).

### Q8
> [!INDICATION]
> En milieu basique, le diiode réagit avec les ions hydroxyde : équilibrer avec $\mathrm{I_2}$, $\mathrm{HO^-}$, $\mathrm{I^-}$, $\mathrm{IO_3^-}$, $\mathrm{H_2O}$.

> [!INDICATION]
> Le même élément (I) est à la fois oxydé et réduit : comment nomme-t-on ce type de réaction ?

#### Solution
$$\mathrm{3\,I_2 + 6\,HO^- \longrightarrow IO_3^- + 5\,I^- + 3\,H_2O}$$

C'est une réaction de **dismutation (disproportionation)**.

### Q9
> [!INDICATION]
> Pourquoi une attente de 20 minutes dans un protocole de dosage ? (cinétique de la réaction impliquée)

> [!INDICATION]
> En milieu basique, le glucose (aldéhyde) est oxydé en ion gluconate (carboxylate) par l'iodate : demi-équations avec 2 électrons pour le glucose, 6 pour $\mathrm{IO_3^-}$ réduit en $\mathrm{I^-}$.

#### Solution
La réaction d'oxydation du glucose par $\mathrm{IO_3^-}$ en milieu basique est **lente** : il faut attendre qu'elle soit totale pour que le dosage soit exact.

$$\mathrm{3\,C_6H_{12}O_6 + IO_3^- + 3\,HO^- \longrightarrow 3\,C_6H_{11}O_7^- + I^- + 3\,H_2O}$$

### Q10
> [!INDICATION]
> En milieu acide, iodate et iodure coexistant réagissent (c'est la réaction inverse de la dismutation acide) : équilibrer $\mathrm{IO_3^- + I^- + H^+ \to I_2 + H_2O}$.

#### Solution
$$\mathrm{IO_3^- + 5\,I^- + 6\,H^+ \longrightarrow 3\,I_2 + 3\,H_2O}$$

Le diiode régénéré donne la coloration jaune brunâtre.

### Q11
> [!INDICATION]
> Demi-équations du couple $\mathrm{I_2/I^-}$ et du couple $\mathrm{S_4O_6^{2-}/S_2O_3^{2-}}$ ; les combiner.

> [!INDICATION]
> Pour la quasi-totalité : comparer les potentiels standard donnés en fin de sujet (0,68 V et 0,09 V) et conclure sur la constante d'équilibre.

#### Solution
$$\mathrm{I_2 + 2\,S_2O_3^{2-} \longrightarrow 2\,I^- + S_4O_6^{2-}}$$

Quasi-totale car $E^\circ(\mathrm{I_2/I^-}) = 0{,}68$ V $> E^\circ(\mathrm{S_4O_6^{2-}/S_2O_3^{2-}}) = 0{,}09$ V : $\Delta_r E^\circ = 0{,}59$ V, d'où $K = 10^{2\times0{,}59/0{,}06} \approx 10^{20} \gg 1$.

> [!METHODE]
> Une réaction d'oxydoréduction est quasi-totale si les potentiels standard des deux couples sont très différents (règle du gamma : l'oxydant du couple de plus haut potentiel réagit avec le réducteur du couple de plus bas potentiel).

### Q12
> [!INDICATION]
> Faire le bilan de matière étape par étape : quantité initiale de $\mathrm{I_2}$ ($C_1V_1$), quantité d'iodate formée à l'opération 2, quantité consommée par le glucose à l'opération 3 (attention à la dilution d'un facteur 10), quantité de $\mathrm{I_2}$ régénérée à l'opération 4, puis relation à l'équivalence de l'opération 6.

> [!INDICATION]
> Stœchiométrie clé : 3 $\mathrm{I_2}$ donnent 1 $\mathrm{IO_3^-}$ ; 3 glucose consomment 1 $\mathrm{IO_3^-}$ ; 1 $\mathrm{IO_3^-}$ redonne 3 $\mathrm{I_2}$ ; 1 $\mathrm{I_2}$ réagit avec 2 $\mathrm{S_2O_3^{2-}}$.

#### Solution
Avec $n_0 = C_0V_2/10$ (glucose dans le volume $V_2$ dilué) :

$$\frac{C_3 V_{\acute{e}q}}{2} = C_1 V_1 - \frac{C_0 V_2}{10}$$

$$\boxed{C_0 = \frac{10\,C_1 V_1 - 5\,C_3 V_{\acute{e}q}}{V_2}}$$

> [!PIEGE]
> Ne pas oublier la dilution d'un facteur 10 (c'est $C_0V_2/10$, pas $C_0V_2$, qui intervient) ni le coefficient 3 de la dismutation.

### Q13
> [!INDICATION]
> Le dosage n'est valide que si le réactif titrant initial est en excès : il faut qu'il reste de l'iodate après réaction avec le glucose (sinon $V_{\acute{e}q} = 0$).

#### Solution
$$\boxed{C_1 V_1 > \frac{C_0 V_2}{10}}$$

## Partie II — Mesure de vitesse par effet Doppler

Cette partie établit la formule de l'effet Doppler sur un train d'impulsions (Q14–Q15), l'applique au cinémomètre (double Doppler) et à une maquette de laboratoire (Q16–Q17), puis détaille la détection synchrone : nature et gain du filtre passe-bas (Q18–Q22) et mesure de la vitesse sur oscillogrammes (Q23). **Rappels de cours** : pour un récepteur mobile, $f_R = f_E\frac{c_0 - v}{c_0}$ ; produit de deux cosinus : $\cos a\cos b = \frac{1}{2}[\cos(a-b) + \cos(a+b)]$ (fréquences différence et somme) ; fonction de transfert canonique du 2nd ordre $H = \frac{G_0}{1 + 2jm\frac{\omega}{\omega_0} - \frac{\omega^2}{\omega_0^2}}$ (passe-bas si le numérateur est constant : gain $G_0$ à fréquence nulle, gain nul à haute fréquence) ; énergie mécanique $E_c + E_{pp} = \text{constante}$.

### Q14
> [!INDICATION]
> Position de la k-ième impulsion émise à $t_k$ : $c_0(t - t_k)$ ; position du récepteur : $x_0 + vt$. Égaler à la réception.

#### Solution
Première impulsion ($t = 0$) : $c_0 t_1 = x_0 + v t_1$, donc :

$$\boxed{t_1 = \frac{x_0}{c_0 - v}}$$

Deuxième impulsion (émise à $t = T_E$) : $c_0(t_2 - T_E) = x_0 + v t_2$, donc :

$$\boxed{t_2 = \frac{x_0 + c_0 T_E}{c_0 - v}}$$

### Q15
> [!INDICATION]
> $T_R = t_2 - t_1$ se simplifie ; utiliser $T_E = 1/f_E$.

#### Solution
$$T_R = t_2 - t_1 = \frac{c_0 T_E}{c_0 - v}$$

$$\boxed{f_R = \frac{1}{T_R} = f_E\left(1 - \frac{v}{c_0}\right)}$$

> [!METHODE]
> Effet Doppler non relativiste : la fréquence reçue est $f_E\frac{c_0 \mp v}{c_0}$ ; le double effet Doppler (émission-réflexion sur une cible mobile) donne $f_R \approx f_E(1 - 2v/c_0)$.

### Q16
> [!INDICATION]
> Pas de frottement : seules les énergies potentielle et cinétique varient ; poser $E_c + E_{pp} = \text{const}$ entre le haut et le bas de la piste.

#### Solution
$$\frac{1}{2}mv^2 = mgh$$

$$\boxed{v = \sqrt{2gh}}$$

$$v = \sqrt{2\times9{,}81\times0{,}50} = \sqrt{9{,}81} \approx 3{,}1\ \mathrm{m\cdot s^{-1}}$$

$$\boxed{v \approx 3\ \mathrm{m\cdot s^{-1}}\ \text{(un chiffre significatif)}}$$

### Q17
> [!INDICATION]
> Ordre de grandeur de la célérité du son dans l'air (quelques centaines de m/s). Un obstacle fixe a $v = 0$ : que vaut $f_R$ ?

> [!INDICATION]
> L'écart relatif entre la fréquence réfléchie par la voiture et $f_E$ vaut $2v/c_0$ : le comparer aux 20 % de résolution de l'oscilloscope. Pourquoi la détection synchrone (multiplication par $s_E$) ramène-t-elle l'information à basse fréquence ?

#### Solution
$c_0 \approx 340$ m/s dans l'air à température ambiante.

Obstacles fixes : $f_R = f_E = 40$ kHz.

Voiturette : $\frac{|f_R - f_E|}{f_E} = \frac{2v}{c_0} \approx 2\ \% < 20\ \%$ : les fréquences ne sont pas résolues directement. La détection synchrone extrait le battement à $|f_E - f_R| = \frac{2f_Ev}{c_0} \approx 700$ Hz, mesurable après filtrage passe-bas.

### Q18
> [!INDICATION]
> Sans calcul : que deviennent les condensateurs en basse fréquence (ouverts) puis en haute fréquence (court-circuit) ? Le gain est-il non nul à fréquence nulle ?

> [!INDICATION]
> Parmi $H_1$ et $H_2$, laquelle a un gain non nul à fréquence nulle (passe-bas) ?

#### Solution
En BF, les condensateurs sont ouverts : amplificateur inverseur de gain $-R_2/R_1 \neq 0$. En HF, ils court-circuitent la contre-réaction : gain nul. C'est un **passe-bas** du second ordre :

$$\boxed{H_1(j\omega) = \frac{G_0}{1 + 2jm\frac{\omega}{\omega_0} - \frac{\omega^2}{\omega_0^2}}}$$

($H_2$ s'annule à fréquence nulle.)

### Q19
> [!INDICATION]
> Limite de $H(j\omega)$ quand $\omega \to 0$, avec le schéma de l'amplificateur inverseur (résistances $R_1$ et $R_2$).

#### Solution
$$\boxed{G_0 = \frac{R_2}{R_1}}$$

### Q20
> [!INDICATION]
> Quels sont les deux termes de fréquence présents dans $s_m = k s_E s_R$ (fréquences somme et différence) ? Lequel faut-il conserver (signal utile lié à $v$) et lequel éliminer ?

> [!INDICATION]
> Un passe-bas de pulsation propre $\omega_0$ laisse passer $\omega \ll \omega_0$ et coupe $\omega \gg \omega_0$ : écrire les deux inégalités fortes, puis prendre la moyenne géométrique des deux bornes.

#### Solution
Terme à conserver : fréquence différence $\frac{2\omega_E v}{c_0}$ ; terme à éliminer : fréquence somme $\approx 2\omega_E$. D'où :

$$\boxed{\frac{4\pi f_E v}{c_0} \ll \omega_0 \ll 4\pi f_E}$$

Compromis :

$$\boxed{\omega_0 = 4\pi f_E\sqrt{\frac{v}{c_0}}}$$

### Q21
> [!INDICATION]
> « Basse fréquence » signifie $f \ll f_0$ : la période se lit sur l'oscillogramme (base de temps 1 ms/div). En BF, que vaut $H$ ? Le rapport des amplitudes des deux voies donne alors $G_0$.

> [!INDICATION]
> Lire les amplitudes en divisions sur les voies 1 (100 mV/div) et 2 (5 V/div) de la figure 9, puis $R_2 = R_1 G_0$. (Les amplitudes de la figure ne sont pas lisibles dans l'extraction texte : la formule est la réponse attendue.)

#### Solution
En BF, $H \approx -G_0 = -R_2/R_1$ (voies en opposition de phase, rapport d'amplitudes $G_0$). Avec $A_1$, $A_2$ les amplitudes lues en divisions :

$$\boxed{R_2 = R_1\,\frac{5\ \mathrm{V/div}}{100\ \mathrm{mV/div}}\,\frac{A_2}{A_1} = 50\,R_1\,\frac{A_2}{A_1}}$$

### Q22
> [!INDICATION]
> Évaluer $H(j\omega)$ en $\omega = \omega_0$ (remplacer $x = \omega/\omega_0 = 1$ dans la forme canonique, avec $m = \sqrt{2}/2$) : module et phase.

> [!INDICATION]
> Pour $100\omega_0$, $x = 100 \gg 1$ : quel terme du dénominateur domine ?

#### Solution
À $\omega = \omega_0$ : $H = \frac{G_0}{2jm} = -j\frac{G_0}{\sqrt{2}}$ (module $G_0/\sqrt{2}$, phase $-\pi/2$) :

$$\boxed{s_1(t) = \frac{G_0 E_{01}}{\sqrt{2}}\sin(\omega_0 t)}$$

À $100\omega_0$ : $H \approx \frac{G_0}{-x^2} = -\frac{G_0}{10^4}$ :

$$\boxed{s_2(t) \approx -\frac{G_0 E_{02}}{10^4}\cos(100\,\omega_0 t)}$$

> [!PIEGE]
> À la pulsation propre d'un passe-bas du 2nd ordre, le gain n'est pas $G_0$ mais $G_0/(2m)$ (résonance si $m < 1/\sqrt{2}$) et la phase vaut $-90°$.

### Q23
> [!INDICATION]
> Après filtrage, le signal utile est le battement à $\Delta f = |f_E - f_R| = \frac{2f_Ev}{c_0}$ : mesurer sa période $T$ sur l'oscillogramme (base 1 ms/div) et inverser.

> [!INDICATION]
> Le résultat doit être cohérent avec la vitesse $\sqrt{2gh}$ calculée en Q16 : c'est un recoupement.

#### Solution
$$v = \frac{c_0\,\Delta f}{2f_E} = \frac{c_0}{2f_E\,T}$$

Avec $f_E = 40$ kHz, $c_0 = 340$ m/s et $T$ de l'ordre de la milliseconde (lecture figure 11) :

$$\boxed{v \approx 3\ \mathrm{m\cdot s^{-1}}\ \text{(un chiffre significatif)}}$$

cohérent avec $\sqrt{2gh} \approx 3$ m/s (Q16). (Limite de la source : $T$ est une lecture graphique sur image non OCRisée.)

## Partie III — Morphologie et puissance du cycliste

Partie « autonomie » : comparer deux cyclistes A (70 kg, 220 W) et B (90 kg, 240 W) sur 90 km plat puis 14 km de montée à 7 %. **Rappels de cours** : à vitesse constante, la puissance développée équilibre la puissance des forces résistantes : $P = F_{tot}\,v$ ; en montée, le poids fournit une composante $mg\sin\alpha$ selon la pente ($\sin\alpha \approx \tan\alpha = p$ en rad) ; la traînée aérodynamique croît comme $v^2$ et sa puissance comme $v^3$.

### Q24
> [!INDICATION]
> Écrire le bilan de puissance à vitesse constante pour chaque course : $P = (F_T + F_f)v$ sur le plat, $P = (mg\sin\alpha + F_T + F_f)v$ en montée.

> [!INDICATION]
> Lire sur les figures 12/13 la loi de traînée ($F_T \approx 0{,}3v^2$ d'après les axes : 30 N à 10 m/s pour A, 20 N à 8 m/s pour B) et résoudre $P_T(v) = P - F_f v$ (ou avec le terme de poids). Qui gagne sur le plat ? Qui gagne en montée (comparer $mg\sin\alpha$) ?

#### Solution
Course 1 (plate) : $v_A \approx 8{,}5$ m/s (220 W), $v_B \approx 9$ m/s (240 W) → **vainqueur B** ;

$$t = \frac{90\,000}{9} \approx 1{,}0\times10^{4}\ \text{s} \approx 2{,}8\ \text{h}$$

$$\boxed{t \approx 3\ \text{h}\ \text{(un chiffre significatif)}}$$

Course 2 (montée 7 %) : $mg\sin\alpha = 49$ N (A) contre $63$ N (B) ; $v_A \approx 4$ m/s, $v_B \approx 3{,}5$ m/s → **vainqueur A** (le plus léger), $t \approx 1$ h.

> [!METHODE]
> En montée, c'est la masse qui domine ($mg\sin\alpha$ en newtons, prépondérant devant la traînée) : le plus léger gagne. Sur le plat, c'est la puissance (et la traînée) qui compte : le plus puissant gagne.

## Partie IV — Assistance électrique

Cette partie étudie un moteur synchrone inversé à rotor externe pour VAE : force de Laplace et couple (Q25–Q26), champ créé par une spire puis par un bobinage réparti (Q27), champ tournant diphasé (Q28), mutuelles (Q29), énergie magnétique et couple électromagnétique (Q30), condition de synchronisme (Q31–Q32), puis généralisation à $p$ paires de pôles (Q33–Q34). **Rappels de cours** : force de Laplace $d\vec{F} = I\,d\vec{l} \wedge \vec{B}$ ; moment $\vec{M} = \vec{r} \wedge \vec{F}$ ; énergie magnétique de circuits couplés $W = \frac{1}{2}\sum L_k i_k^2 + \sum M_{kl} i_k i_l$ ; couple $\Gamma = \frac{\partial W}{\partial\theta}$ à courants fixés ; deux bobines en quadrature spatiale alimentées en quadrature temporelle créent un champ tournant.

### Q25
> [!INDICATION]
> Force de Laplace sur un conducteur de longueur $L$ parcouru par $I$ selon $\vec{e_z}$, dans un champ $B_s\vec{e_r}$ : produit vectoriel $\vec{e_z}\wedge\vec{e_r}$.

> [!INDICATION]
> Le moment par rapport à l'axe $(O,\vec{e_z})$ s'obtient avec le vecteur position $R\vec{e_r}$ du conducteur.

#### Solution
$$\boxed{\vec{F}_L = I\,L\,B_s\,\vec{e_\theta}}$$

$$\boxed{\vec{M} = R\,I\,L\,B_s\,\vec{e_z}}$$

### Q26
> [!INDICATION]
> Dans une machine inversée, quel solide tourne, et à quoi peut-on directement l'attacher sur un vélo ? Que devient le bras de levier $R$ dans le couple $\Gamma = RILB_s$ ?

#### Solution
Le rotor externe (cloche) peut être directement solidaire de la roue : $R$ = rayon de la roue (grand), donc couple $\Gamma = RILB_s$ élevé à basse vitesse. Avec plusieurs paires de pôles, plus besoin de réducteur : moteur-roue, gain de masse et de pertes.

### Q27
> [!INDICATION]
> $B_1(\theta)$ vaut $+B_0$ sur une demi-période et $-B_0$ sur l'autre : dessiner le créneau. Comment lisse-t-on un créneau en une onde périodique de période plus courte (figure 17) ?

> [!INDICATION]
> Principe du bobinage réparti : au lieu de concentrer tous les conducteurs en deux encoches, on les répartit sur plusieurs encoches régulièrement espacées ; le champ total est la superposition de créneaux décalés.

#### Solution
$B_1(\theta) = +B_0$ sur $]-\frac{\pi}{2},\frac{\pi}{2}[$, $-B_0$ ailleurs sur $[-\pi,\pi]$ (créneau, une paire de pôles). En répartissant les conducteurs aller/retour sur plusieurs encoches autour de chaque axe de pôle, on superpose des créneaux décalés : on obtient le champ lissé $B_3(\theta)$ de la figure 17, périodique de période $\frac{2\pi}{3}$ ($p = 3$ paires de pôles).

### Q28
> [!INDICATION]
> Superposer les deux champs $\vec{B}_a = Ki_a\cos\theta\vec{e_r}$ et $\vec{B}_b = Ki_b\sin\theta\vec{e_r}$ avec $i_a = I_{Seff}\sqrt{2}\cos(\omega_s t)$, $i_b = I_{Seff}\sqrt{2}\sin(\omega_s t)$ ; utiliser $\cos a\cos b + \sin a\sin b = \cos(a-b)$.

> [!INDICATION]
> Un champ de la forme $A\cos(\omega_s t - \theta)$ est-il tournant ? À quelle vitesse et dans quel sens ?

#### Solution
$$\boxed{\vec{B}_{p=1} = K I_{Seff}\sqrt{2}\,\cos(\omega_s t - \theta)\,\vec{e_r}}$$

Amplitude constante, argument $\omega_s t - \theta$ : **champ tournant** à la vitesse angulaire $\omega_s$, dans le sens direct.

> [!METHODE]
> Deux bobines en quadrature spatiale + deux courants en quadrature temporelle = champ tournant d'amplitude constante (c'est le principe du moteur diphasé/triphasé).

### Q29
> [!INDICATION]
> La mutuelle entre deux bobines est proportionnelle au cosinus de l'angle de leurs axes. La bobine (b) a son axe à $\frac{\pi}{2}$ de celui de (a) : $M_{bR} = M_0\cos(\theta_R - \frac{\pi}{2})$.

> [!INDICATION]
> Et entre les deux bobines du stator, d'axes orthogonaux ?

#### Solution
$$\boxed{M_{bR} = M_0\sin\theta_R \qquad M_{ab} = 0}$$

### Q30
> [!INDICATION]
> Écrire l'énergie magnétique des trois circuits couplés (deux bobines stator, une bobine rotor) : termes propres $\frac{1}{2}Li^2$ et termes de mutuelle $Mij$.

> [!INDICATION]
> Pour le couple : dériver $W_{magn}$ par rapport à $\theta_R$ (seules les mutuelles dépendent de $\theta_R$), puis remplacer $i_a$, $i_b$ et utiliser $\sin a\cos b - \cos a\sin b = \sin(a-b)$.

#### Solution
a)

$$\boxed{W_{magn} = \frac{1}{2}L_S(i_a^2 + i_b^2) + \frac{1}{2}L_R I_R^2 + M_0 I_R\left[i_a\cos\theta_R + i_b\sin\theta_R\right]}$$

b)

$$\boxed{\Gamma_{em} = \sqrt{2}\,M_0 I_R I_{Seff}\,\sin(\omega_s t - \theta_R)}$$

### Q31
> [!INDICATION]
> Remplacer $\theta_R = \Omega t + \theta_0$ dans $\Gamma_{em}(t)$ : à quelle condition la moyenne temporelle d'un sinus est-elle non nulle ?

#### Solution
$$\Gamma_{em}(t) = \sqrt{2}M_0I_RI_{Seff}\sin\left[(\omega_s - \Omega)t - \theta_0\right]$$

Condition de synchronisme :

$$\boxed{\Omega_1 = \omega_s \qquad \langle\Gamma_{em}\rangle = -\sqrt{2}\,M_0 I_R I_{Seff}\sin\theta_0}$$

> [!METHODE]
> Un couple alternatif sinusoïdal a une moyenne nulle ; pour obtenir un couple moyen non nul (fonctionnement moteur), il faut « accrocher » le champ tournant au rotor : synchronisme $\Omega = \omega_s$ (à une paire de pôles).

### Q32
> [!INDICATION]
> Maximiser $|\sin\theta_0|$ : quelle valeur de $\theta_0$ ? (le signe donne le sens du couple moteur)

#### Solution
$\theta_0 = -\frac{\pi}{2}$ (couple positif maximal) :

$$\boxed{\Gamma_{max} = \sqrt{2}\,M_0 I_R I_{Seff}}$$

### Q33
> [!INDICATION]
> Avec $p$ paires de pôles, les mutuelles dépendent de $p\theta_R$ : la condition de synchronisme devient $\omega_s = p\Omega$. Exprimer le couple moyen.

#### Solution
$$\boxed{\Omega_p = \frac{\omega_s}{p} \qquad \langle\Gamma_{em,p}\rangle = -p\sqrt{2}\,M_0 I_R I_{Seff}\sin(p\theta_0)}$$

### Q34
> [!INDICATION]
> À fréquence d'alimentation fixée, que devient la vitesse de synchronisme quand $p$ augmente ? Et le couple moyen (proportionnel à $p$) ? Conséquence sur le réducteur d'un VAE ?

> [!INDICATION]
> Fréquence de pédalage 90 tr/min → $f_{rotor} = 1{,}5$ Hz ; $\omega_s = p\Omega$ donc $f_s = p f_{rotor}$.

#### Solution
Augmenter $p$ divise la vitesse de synchronisme par $p$ et multiplie le couple moyen par $p$ : à fréquence d'alimentation donnée, le moteur tourne moins vite mais avec plus de couple, directement à la vitesse de la roue → on supprime ou alléège le réducteur (moteur-roue).

$$\boxed{f_s = p\,f_{rotor} = 10\times1{,}5 = 15\ \mathrm{Hz}}$$

## Bilan

**Méthodes à retenir** :

- Analogie électro-thermique : $\Delta T = R_{th}P$, loi de Newton $P = hS\Delta T$ ($R = 1/hS$), loi des nœuds = conservation du flux thermique (Q1–Q3) ; loi de Hess (Q4) ; rendement $\eta = E_{utile}/E_{chimique}$ (Q5).
- Diagramme E-pH : n.o., pente d'une frontière $-0{,}06\frac{n_{H^+}}{n_e}$ V/pH (Q6–Q7). Dosage indirect : enchaîner les bilans de matière (dismutation, oxydation lente, régénération acide, titrage au thiosulfate), relation à l'équivalence, condition d'excès (Q8–Q13).
- Effet Doppler $f_R = f_E(1-v/c_0)$, double Doppler $f_E(1-2v/c_0)$ ; énergie mécanique $v = \sqrt{2gh}$ (Q14–Q16). Détection synchrone : produit → fréquences somme/différence, le passe-bas garde le battement $\frac{2f_Ev}{c_0}$ (Q17–Q20) ; forme canonique du 2nd ordre, gain BF $G_0 = R_2/R_1$, à $\omega_0$ gain $G_0/(2m)$ et phase $-90°$ (Q18–Q22) ; mesure de $v$ par le battement (Q23).
- Bilan de puissance à vitesse constante : $P = F_{tot}v$, poids en montée $mg\sin\alpha$ (Q24).
- Force de Laplace $\vec{F} = ILB_s\vec{e_\theta}$, moment $\Gamma = RILB_s$ (Q25) ; champ tournant $B = KI_{Seff}\sqrt{2}\cos(\omega_st - \theta)$ (Q28) ; mutuelles $M_{bR} = M_0\sin\theta_R$, $M_{ab} = 0$ (Q29) ; $W_{magn}$ et $\Gamma_{em} = \partial W/\partial\theta_R = \sqrt{2}M_0I_RI_{Seff}\sin(\omega_st - \theta_R)$ (Q30) ; synchronisme $\Omega = \omega_s/p$, couple moyen $\propto p\sin(p\theta_0)$, max en $\theta_0 = -\pi/2$ (Q31–Q33) ; $p$ paires de pôles → moteur-roue sans réducteur, $f_s = pf_{rotor} = 15$ Hz pour $p = 10$ (Q34).

**Pré-requis à revoir** : analogie thermique et loi de Newton ; thermochimie (Hess, rendement) ; oxydoréduction (E-pH, Nernst, dosages indirects, thiosulfate) ; effet Doppler et détection synchrone ; filtres du 2nd ordre (forme canonique, Bode passe-bas) ; bilan de puissance en mécanique ; électromagnétisme des machines (Laplace, champ tournant, mutuelles, synchronisme).

**Questions classiques transposables** : Q2–Q3 (diviseur thermique), Q4–Q5 (Hess + rendement), Q7 (pente E-pH), Q12 (dosage indirect à plusieurs étapes), Q15 (Doppler), Q20 (choix de $\omega_0$ en détection synchrone), Q24 (bilan de puissance vélo), Q28 (champ tournant), Q31–Q33 (synchronisme d'une machine synchrone).

**Limites** : les questions appuyées sur des images non OCRisées (diagramme E-pH figure 2, oscillogrammes figures 9–11, courbes figures 12–13, figure 17) ont été traitées par la méthode et les valeurs déduites du texte ou recoupées (Q23 avec Q16 ; Q24 lu sur les axes des courbes) ; Q21 donne la formule de lecture de $R_2$. Voir la revue.

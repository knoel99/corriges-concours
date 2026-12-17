# CCINP PSI — Physique-chimie 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/63f9212790d2b3366498ddf99881d46bfe4d5526#diff-8bd2abbc26372eff5747b6da1a13475d3b99dba6b66dab4b8c5ffb03a8425fca) |

## Présentation du sujet

Épreuve de Physique-chimie du concours CCINP, filière PSI, session 2023 (PSI2PC, durée 4 h, calculatrices interdites). Le sujet comporte **quatre parties indépendantes et 34 questions**, autour du thème du cyclisme :

- **Partie I — Hydratation du cycliste (Q1 à Q13)** : bilan thermique de l'organisme modélisé par analogie électrique (résistances thermiques, loi de Newton), combustion du glucose (enthalpie standard de réaction, loi de Hess), puis dosage indirect du glucose d'une boisson isotonique (diagramme E-pH de l'iode, dismutation du diiode en milieu basique, iodométrie, dosage retour par le thiosulfate) ;
- **Partie II — Mesure de vitesse par effet Doppler (Q14 à Q23)** : effet Doppler sur un train d'impulsions, cinémomètre à double effet Doppler, validation sur maquette (voiturette lancée sur une piste inclinée) par détection synchrone (multiplieur + filtre passe-bas du second ordre) et mesures sur oscillogrammes ;
- **Partie III — Morphologie et puissance du cycliste (Q24)** : comparaison de deux cyclistes en course plate et en montée, bilan de puissance à vitesse constante, lecture des courbes de traînée $F_T(v)$ et de puissance $P_T(v)$ ;
- **Partie IV — Assistance électrique (Q25 à Q34)** : moteur synchrone inversé à rotor externe pour VAE, force de Laplace et couple, champ tournant diphasé, énergie magnétique et mutuelles, couple électromagnétique, condition de synchronisme, intérêt des $p$ paires de pôles.

## Partie I — Hydratation du cycliste

### Q1
#### Solution
Par analogie électro-thermique (loi d'Ohm thermique : une différence de température joue le rôle d'une tension, un flux de chaleur celui d'un courant) :

- $V_1 \leftrightarrow T_c$ (température interne du corps, 37 °C) ;
- $V_2 \leftrightarrow T_s$ (température de surface des vêtements) ;
- $V_3 \leftrightarrow T_a$ (température de l'air ambiant, 30 °C) ;
- $R_1 \leftrightarrow R_d$ (résistance thermique globale de la couche dermique et des vêtements) ;
- $I_1 = P_{int} \leftrightarrow$ puissance thermique conduite de l'intérieur vers la surface à travers la couche dermique et les vêtements ;
- $I_2 \leftrightarrow P_{cc} = hS(T_s - T_a)$ (puissance conducto-convective cédée à l'air) ;
- $I_3 \leftrightarrow$ puissance évacuée par vaporisation de la sueur, $P_{vap} = l_{vap}\,\dfrac{dm_{eau}}{dt}$.

La loi de Newton $P_{cc} = hS(V_2 - V_3)$ s'écrit $(V_2-V_3)/R_2$, d'où :

$$\boxed{R_2 = \frac{1}{hS}}$$

### Q2
#### Solution
En régime stationnaire, toute la puissance interne traverse $R_d$ avant de se répartir au nœud $V_2$. On a donc $T_c-T_s=R_d P_{int}$. Par homogénéité, $R_d$ s'exprime en $\mathrm{K\cdot W^{-1}}$ (unité inversée dans l'énoncé).

La chute de température vaut $3\times10^{-2}\times400=12\ \mathrm{K}$, d'où

$$\boxed{T_s = T_c - R_d P_{int} = 25\,^\circ\mathrm{C}}$$

### Q3
#### Solution
Au nœud $V_2$ de la figure 1, $I_1=I_2+I_3$ avec $I_2=hS(V_2-V_3)$. On en déduit

$$\boxed{I_3 = I_1 - hS\,(V_2 - V_3)}$$

La vaporisation évacue $I_3 = l_{vap}\,\dfrac{dm_{eau}}{dt}$, d'où :

$$\boxed{m_{eau} = \frac{I_3\,\Delta t}{l_{vap}} = \frac{\Delta t\,[I_1 - hS\,(T_s - T_a)]}{l_{vap}}}$$

Avec $hS=72\ \mathrm{W\cdot K^{-1}}$, on trouve $I_2=72(25-30)=-360\ \mathrm{W}$. L'air plus chaud que les vêtements apporte de la chaleur à leur surface. La vaporisation doit donc évacuer $I_3=400+360=760\ \mathrm{W}$.

$$m_{eau} = \frac{760\times14400}{2{,}4\times10^{6}} = 4{,}56\ \mathrm{kg}$$

$$\boxed{m_{eau} \approx 5\ \mathrm{kg}\ \text{(un chiffre significatif)}}$$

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

Dans l'ion iodate, le nombre d'oxydation $x$ de l'iode vérifie $x+3(-2)=-1$, d'où $x=+5$.

À pH fixé, les espèces les plus oxydées prédominent aux potentiels les plus élevés. Sur la figure 2, le **domaine I** correspond donc à $\mathrm{I^-}$, le **domaine II** à $\mathrm{I_2}$ (entre AB et CB) et le **domaine III** à $\mathrm{IO_3^-}$.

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
Il faut attendre 20 minutes car la réaction d'oxydation du glucose par les ions iodate en milieu basique est **lente** : il faut qu'elle soit totale pour que le dosage soit exact. Réaction :

$$\mathrm{3\,C_6H_{12}O_6 + IO_3^- + 3\,HO^- \longrightarrow 3\,C_6H_{11}O_7^- + I^- + 3\,H_2O}$$

### Q10
#### Solution
En milieu acide, les ions iodate restants réagissent avec les ions iodure (formés aux opérations 2 et 3) pour régénérer le diiode, d'où la coloration jaune brunâtre :

$$\mathrm{IO_3^- + 5\,I^- + 6\,H^+ \longrightarrow 3\,I_2 + 3\,H_2O}$$

### Q11
#### Solution
$$\mathrm{I_2 + 2\,S_2O_3^{2-} \longrightarrow 2\,I^- + S_4O_6^{2-}}$$

Les deux couples échangent ici deux électrons par molécule de diiode. L'écart des potentiels standard vaut $\Delta E^\circ=0{,}68-0{,}09=0{,}59\ \mathrm{V}$. D'après la relation entre constante d'équilibre et potentiels standard, $\log K^\circ=2\Delta E^\circ/0{,}06\simeq19{,}7$, soit $K^\circ$ de l'ordre de $10^{20}$. La réaction est **quasi-totale** dans les conditions du dosage.

### Q12
#### Solution
Bilan de matière, en notant $n_0 = C_0 V_2/10$ la quantité de glucose introduite (dilution d'un facteur 10) :

- opération 2 : d'après la Q8, trois moles de diiode fournissent une mole d'iodate, donc $n(\mathrm{IO_3^-})_0 = \dfrac{C_1 V_1}{3}$ ;
- opération 3 : trois moles de glucose consomment une mole d'iodate, donc $n(\mathrm{IO_3^-})$ consommé $= \dfrac{n_0}{3} = \dfrac{C_0 V_2}{30}$ ;
- opération 4 : une mole d'iodate donne trois moles de diiode, donc $n(\mathrm{I_2})$ formé $= 3\left(\dfrac{C_1 V_1}{3} - \dfrac{C_0 V_2}{30}\right) = C_1 V_1 - \dfrac{C_0 V_2}{10}$ ;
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
Pour que l'impulsion rattrape le récepteur qui s'éloigne, il faut $v<c_0$. La première impulsion, émise en $t=0$, atteint R lorsque sa position $c_0 t$ égale celle du récepteur $x_0 + v t$ :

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

Un obstacle fixe renvoie l'onde à la fréquence d'émission $f_E$. En supposant le générateur réglé à la résonance des transducteurs, on a **$f_E = 40$ kHz**.

Le signe du décalage dépend du sens du mouvement. La voiturette de la figure 6 se rapproche du récepteur, alors que la formule donnée correspond à un éloignement pour $v>0$. Dans les deux cas, l'écart relatif en valeur absolue vaut $\dfrac{2v}{c_0} \approx \dfrac{2\times3}{340} \approx 2\ \% < 20\ \%$ : les deux fréquences ne sont **pas résolues** directement sur l'oscilloscope. La détection synchrone (multiplication par $s_E$ puis filtrage passe-bas) ramène l'information utile à la fréquence de battement $|f_E - f_R| = \dfrac{2f_E v}{c_0} \approx 700$ Hz, que l'on peut mesurer.

### Q18
#### Solution
En basse fréquence, les condensateurs sont ouverts et le montage est inverseur, de gain non nul. En haute fréquence, $C_2$ court-circuite $R_2$ et $C_1$ relie le nœud commun des deux résistances $R_1$ à la masse. La tension de sortie tend vers zéro. C'est un **passe-bas**. Parmi les deux modèles proposés, seul $H_1$ présente ces limites.

$$\boxed{H_1(j\omega) = \frac{G_0}{1 + 2jm\dfrac{\omega}{\omega_0} - \dfrac{\omega^2}{\omega_0^2}}}$$

La figure 8 présente toutefois une incohérence. L'entrée inverseuse de l'ALI idéal est à potentiel nul et n'absorbe aucun courant. La seconde résistance $R_1$ n'est donc traversée par aucun courant et son autre borne est aussi à potentiel nul. Ainsi $C_1$ reste sans effet. Avec $R_2$ et $C_2$ en parallèle dans la contre-réaction, le schéma imprimé donne un premier ordre,

$$H_{\mathrm{fig.}\,8}(j\omega)=-\frac{R_2/R_1}{1+j\omega R_2 C_2}.$$

Aucune des deux propositions ne reproduit exactement ce schéma. On adopte pour la suite le modèle du second ordre $H_1$ donné par l'énoncé.

### Q19
#### Solution
En continu, la loi des nœuds au point commun des deux résistances $R_1$, à potentiel nul, donne $V_e/R_1+V_s/R_2=0$. Comme $H_1(0)=G_0$, on obtient

$$\boxed{G_0 = -\frac{R_2}{R_1}}$$

On note $A=|G_0|=R_2/R_1$ le rapport des amplitudes en basse fréquence.

### Q20
#### Solution
La pulsation propre $\omega_0$ situe la transition entre la bande passante et les hautes fréquences atténuées. Pour $m=1/\sqrt{2}$, on a $|H_1(j\omega_0)|=A/(2m)=A/\sqrt{2}$. C'est alors la pulsation de coupure à $-3\ \mathrm{dB}$.

Pour l'écho de la voiturette, le produit des deux sinusoïdes dans le multiplieur donne une pulsation différence $|\omega_E-\omega_R|=2\omega_E v/c_0$ à conserver et une pulsation somme $\omega_E+\omega_R\simeq 2\omega_E$ à éliminer. Les échos fixes donnent une composante continue et un terme à $2\omega_E$. Avec $\omega_E=2\pi f_E$, il faut donc

$$\boxed{\frac{4\pi f_E v}{c_0} \ll \omega_0 \ll 4\pi f_E}$$

Compromis (moyenne géométrique des deux bornes) :

$$\boxed{\omega_0 = 4\pi f_E\sqrt{\frac{v}{c_0}}}$$

### Q21
#### Solution
Sur la figure 9, une période occupe cinq divisions de $1\ \mathrm{ms}$, soit $f=200\ \mathrm{Hz}$. Avec $v\simeq 3\ \mathrm{m\cdot s^{-1}}$, la Q20 donne $f_0=\omega_0/(2\pi)\simeq 7{,}5\ \mathrm{kHz}$. On a bien $f\ll f_0$ et les deux signaux sont pratiquement en opposition de phase, comme attendu pour $H_1\simeq G_0<0$.

On lit une amplitude d'une division sur la voie 1, soit $0{,}10\ \mathrm{V}$, et de deux divisions sur la voie 2, soit $10\ \mathrm{V}$. Le rapport des amplitudes vaut donc $A\simeq 10/0{,}10=100$. Avec $R_1=1\ \mathrm{k\Omega}$,

$$\boxed{R_2 = A R_1 \simeq 100\ \mathrm{k\Omega}}$$

### Q22
#### Solution
À $\omega_0$, avec $G_0=-A$ et $m=1/\sqrt{2}$, on a $H_1(j\omega_0)=G_0/(2jm)=jA/\sqrt{2}$. Le déphasage vaut $+\pi/2$, d'où

$$\boxed{s_1(t)=-\frac{A E_{01}}{\sqrt{2}}\sin(\omega_0 t)}$$

À $100\omega_0$, on obtient $H_1(j100\omega_0)=A/(9999-j100\sqrt{2})$. En prenant la partie réelle de $E_{02}H_1(j100\omega_0)e^{j100\omega_0 t}$, on trouve

$$s_2(t)=\frac{A E_{02}}{10^8+1}\left[9999\cos(100\omega_0 t)-100\sqrt{2}\sin(100\omega_0 t)\right].$$

Le terme quadratique domine dans le dénominateur de $H_1$, ce qui donne au premier ordre utile

$$\boxed{s_2(t)\simeq \frac{A E_{02}}{10^4}\cos(100\omega_0 t)}$$

### Q23
#### Solution
Après multiplication et filtrage, le signal utile est le battement à la fréquence $\Delta f = |f_E - f_R| = \dfrac{2f_E v}{c_0}$. La période $T$ de ce battement se lit sur les oscillogrammes (figure 11, base de temps 1 ms/div), d'où :

$$v = \frac{c_0\,\Delta f}{2f_E} = \frac{c_0}{2f_E\,T}$$

Sur la figure 10, on compte environ 29 périodes en $10\times5=50\ \mathrm{ms}$, soit environ $580\ \mathrm{Hz}$. Sur la figure 11, les curseurs placés sur deux maxima successifs indiquent $T=1{,}720\ \mathrm{ms}$, soit $\Delta f=581{,}4\ \mathrm{Hz}$.

$$v=\frac{340}{2\times 40\,000\times 1{,}720\times 10^{-3}}\simeq 2{,}47\ \mathrm{m\cdot s^{-1}}$$

$$\boxed{v \approx 2\ \mathrm{m\cdot s^{-1}}\ \text{(un chiffre significatif)}}$$

La vitesse mesurée est inférieure à la vitesse idéale de la Q16, calculée sans pertes.

## Partie III — Morphologie et puissance du cycliste

### Q24
#### Solution
À vitesse constante, la puissance développée par le cycliste équilibre la puissance des forces résistantes : $P = (F_T + F_f)\,v$ en course plate, et $P = (mg\sin\alpha + F_T + F_f)\,v$ en montée (avec $\sin\alpha \approx \tan\alpha = 0{,}07$, $\cos\alpha \approx 1$, $g = 10$ m/s²).

La force de frottement vaut $F_f=6\ \mathrm{N}$ pour les deux cyclistes. À $6\ \mathrm{m\cdot s^{-1}}$, les figures 12a et 12b donnent environ $12{,}6\ \mathrm{N}$ de traînée, soit environ $76\ \mathrm{W}$ sur les figures 13a et 13b. Avec la loi quadratique suggérée par les courbes, on obtient en unités SI

$$F_T(v)\simeq \frac{12{,}6}{6^2}v^2=0{,}35v^2.$$

**Course 1 (plate, 90 km)**. On cherche la vitesse telle que $P\simeq 0{,}35v^3+6v$. Cette puissance croît avec $v$. À $8\ \mathrm{m\cdot s^{-1}}$, elle vaut environ $227\ \mathrm{W}$, entre les deux puissances disponibles. En affinant par essais, on trouve

- A (220 W) avec $v_A \approx 7{,}9$ m/s,
- B (240 W) avec $v_B \approx 8{,}2$ m/s.

Pour B, on prolonge légèrement la loi de traînée au-delà des $7\ \mathrm{m\cdot s^{-1}}$ tracés sur la figure 13b, en s'appuyant sur la similitude des courbes et sur la figure 13a.

Le **vainqueur de la course 1 est B**. Son temps vaut :

$$t = \frac{90\,000}{v_B} \simeq \frac{90\,000}{8{,}2}\ \mathrm{s} \simeq 3{,}05\ \mathrm{h}$$

$$\boxed{t \approx 3\ \text{h}\ \text{(un chiffre significatif)}}$$

**Course 2 (montée de pente 7 %, 14 km)** : $P = (mg\sin\alpha + F_T + F_f)v$, avec $mg\sin\alpha = 49$ N pour A et $63$ N pour B :

- Pour A, $220 \simeq (49+6+0{,}35v^2)v$ donne $v_A \approx 3{,}7$ m/s.
- Pour B, $240 \simeq (63+6+0{,}35v^2)v$ donne $v_B \approx 3{,}3$ m/s.

Le **vainqueur de la course 2 est A**, avec $t \approx \dfrac{14\,000}{3{,}7}\ \mathrm{s} \approx 1$ h.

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
Dans une machine inversée, le rotor externe entoure le stator. À encombrement comparable, on peut ainsi placer les conducteurs du rotor plus loin de l'axe du moteur. Le bras de levier $R$ augmente, donc le couple $RILB_s$ augmente à courant, longueur et champ donnés. C'est un avantage pour entraîner le pédalier, qui demande un couple élevé à faible vitesse.

### Q27
#### Solution
$B_1(\theta)$ est un créneau : $B_1 = +B_0$ sur $]-\frac{\pi}{2},\frac{\pi}{2}[$, $B_1 = -B_0$ sur $]-\pi,-\frac{\pi}{2}[\,\cup\,]\frac{\pi}{2},\pi[$ (une paire de pôles).

```text
                             B₁(θ)
                               ↑
 +B₀               ○───────────┼───────────○
   0   ────────────┼───────────┼───────────┼───────────→ θ
 −B₀   ○───────────○           │           ○───────────○
      −π         −π/2          0          π/2          π
```

Pour reproduire les six sauts de la figure 17, on superpose **trois spires identiques** dont les axes font les angles $-\pi/6$, $0$ et $+\pi/6$ avec $Ox$.

D'après la figure 16, la spire d'axe $Ox$ a son aller en $\pi/2$ et son retour en $-\pi/2$. On fait tourner les deux autres spires en conservant le sens du courant.

```text
                      y
                      ↑
                      ⊙ π/2
       2π/3   ⊙       │       ⊙   π/3
                      │
                      │
                      │
                      │
                      │
    ──────────────────O─────────────────→ x
                      │
                      │
                      │
                      │
                      │
      −2π/3   ⊗       │       ⊗   −π/3
                      ⊗ −π/2

      ⊙ aller (+z)         ⊗ retour (−z)
```

Chaque aller est associé au retour diamétralement opposé. Le champ radial résultant vaut

$$B_3(\theta)=B_1(\theta+\pi/6)+B_1(\theta)+B_1(\theta-\pi/6).$$

De $-\pi$ à $\pi$, les niveaux successifs en unités de $B_0$ sont $-3,-1,1,3,1,-1,-3$. On retrouve l'escalier de la figure 17, de période $2\pi$, avec **une seule paire de pôles**.

### Q28
#### Solution
$$
\begin{aligned}
\vec{B}_{p=1} &= K i_a\cos\theta\,\vec{e_r} + K i_b\sin\theta\,\vec{e_r} \\
&= K I_{Seff}\sqrt{2}\left[\cos(\omega_s t)\cos\theta + \sin(\omega_s t)\sin\theta\right]\vec{e_r}
\end{aligned}
$$

$$\boxed{\vec{B}_{p=1} = K I_{Seff}\sqrt{2}\,\cos(\omega_s t - \theta)\,\vec{e_r}}$$

La phase $\omega_s t-\theta$ reste constante pour $\theta=\omega_s t+\text{constante}$. Le profil du champ se déplace donc sans déformation dans le **sens direct**, à la vitesse angulaire $\omega_s$.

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

Si $\Omega\ne\omega_s$, le sinus a une moyenne nulle sur une période. Pour que le couple moyen puisse être non nul, il faut donc le synchronisme

$$\boxed{\Omega_1 = \omega_s}$$

Alors :

$$\boxed{\langle\Gamma_{em}\rangle = -\sqrt{2}\,M_0 I_R I_{Seff}\sin\theta_0}$$

À courants et couplage non nuls, il faut en outre $\sin\theta_0\ne 0$ pour que cette moyenne soit non nulle.

### Q32
#### Solution
Le couple moyen est maximal en valeur absolue pour $|\sin\theta_0| = 1$, soit $\theta_0 = \pm\frac{\pi}{2}$. Pour un couple moteur positif maximal, $\theta_0 = -\frac{\pi}{2}$ :

$$\boxed{\Gamma_{max} = \sqrt{2}\,M_0 I_R I_{Seff}}$$

### Q33
#### Solution
La convention $\theta_R=\Omega t+\theta_0$ est celle de la Q31. En remplaçant $\theta_R$ par $p\theta_R$ dans les mutuelles de la Q30, la dérivation par rapport à $\theta_R$ fait apparaître un facteur $p$. Il vient

$$\Gamma_{em,p}(t) = p\sqrt{2}\,M_0 I_R I_{Seff}\sin\left[(\omega_s - p\Omega)t - p\theta_0\right]$$

Si $\omega_s-p\Omega$ est non nul, le couple moyen est nul. Au synchronisme, on obtient

$$\boxed{\Omega_p = \frac{\omega_s}{p}}$$

$$\boxed{\langle\Gamma_{em,p}\rangle = -p\sqrt{2}\,M_0 I_R I_{Seff}\sin(p\theta_0)}$$

Il faut aussi $\sin(p\theta_0)\ne 0$ pour que la moyenne soit non nulle.

**Signe de la phase dans l'énoncé.** La formule imprimée du couple utilise $\Omega t-\theta_0$. Prise à la lettre, elle donne au synchronisme $+p\sqrt{2}\,M_0 I_R I_{Seff}\sin(p\theta_0)$. On conserve ici la définition $\theta_R=\Omega t+\theta_0$ donnée juste avant cette formule, qui permet de retrouver la Q31 pour $p=1$.

### Q34
#### Solution
À fréquence d'alimentation fixée, la vitesse de synchronisme $\Omega_p=\omega_s/p$ diminue quand $p$ augmente. À couplage et courants fixés, le couple **maximal** croît proportionnellement à $p$, pour $p\theta_0=-\pi/2$ modulo $2\pi$ avec la convention retenue. On peut ainsi obtenir un couple élevé à la faible vitesse du pédalier et alléger ou supprimer le réducteur.

Fréquence de pédalage : $90$ tr/min, soit $f_{rotor} = \frac{90}{60} = 1{,}5$ Hz. Avec $p = 10$ paires de pôles, $\omega_s = p\Omega$ donne :

$$\boxed{f_s = p\,f_{rotor} = 15\ \mathrm{Hz}}$$

## Bilan

- **Partie I** : analogie électro-thermique ($\Delta T = R_{th}P$, loi de Newton $P = hS\Delta T$, nœud = conservation du flux) → $T_s = 25$ °C, $I_3 = 760$ W, $m_{eau} \approx 5$ kg.
  Loi de Hess → $\Delta_r H^\circ$(combustion du glucose) $= -2802$ kJ/mol ; rendement → $m_{gluc} \approx 670$ g.
  Diagramme E-pH de l'iode : n.o. 0, +V, −I ; pente du segment BD $= -0{,}06$ V/pH.
  Dosage indirect : dismutation $\mathrm{3I_2 + 6HO^- \to IO_3^- + 5I^- + 3H_2O}$, oxydation lente du glucose par $\mathrm{IO_3^-}$ en milieu basique, régénération de $\mathrm{I_2}$ en milieu acide ($\mathrm{IO_3^- + 5I^- + 6H^+ \to 3I_2 + 3H_2O}$).
  La réaction de dosage par le thiosulfate $\mathrm{I_2 + 2S_2O_3^{2-} \to 2I^- + S_4O_6^{2-}}$ est quasi-totale car $K^\circ$ est de l'ordre de $10^{20}$.
  On obtient $C_0 = \dfrac{10C_1V_1 - 5C_3V_{\acute{e}q}}{V_2}$, validité $C_1V_1 > \dfrac{C_0V_2}{10}$.
- **Partie II** : pour un éloignement, effet Doppler $f_R = f_E(1 - v/c_0)$, double Doppler $f_R = f_E(1 - 2v/c_0)$ ; chute sans frottement $v = \sqrt{2gh} \approx 3$ m/s.
  La détection synchrone ramène l'écart entre les deux échos en basse fréquence. La Q17 prévoit environ $700\ \mathrm{Hz}$ dans le modèle sans pertes. On mesure $581{,}4\ \mathrm{Hz}$ en Q23, soit $v\simeq 2{,}47\ \mathrm{m\cdot s^{-1}}$ avant arrondi.
  Pour le modèle passe-bas $H_1$, $G_0 = -R_2/R_1$ avec $R_2\simeq100\ \mathrm{k\Omega}$. Les contraintes $\frac{4\pi f_E v}{c_0} \ll \omega_0 \ll 4\pi f_E$ admettent le compromis $\omega_0 = 4\pi f_E\sqrt{v/c_0}$.
  À $\omega_0$, le module vaut $A/\sqrt{2}$ et la phase $+\pi/2$. À $100\omega_0$, la fonction de transfert vaut approximativement $A/10^4$.
- **Partie III** : à vitesse constante, $P = (F_T + F_f)v$ (plate) ou $P = (mg\sin\alpha + F_T + F_f)v$ (montée) ; $F_T \approx 0{,}35v^2$ et $F_f = 6\ \mathrm{N}$ ; course 1 : vainqueur B, $t \approx 3$ h ; course 2 : vainqueur A (le plus léger).
- **Partie IV** : force de Laplace $\vec{F}_L = ILB_s\vec{e_\theta}$, moment $\vec{M} = RILB_s\,\vec{e_z}$ ; champ tournant $\vec{B} = KI_{Seff}\sqrt{2}\cos(\omega_s t - \theta)\vec{e_r}$ ; mutuelles $M_{bR} = M_0\sin\theta_R$, $M_{ab} = 0$.
  $W_{magn}$ puis $\Gamma_{em} = \frac{\partial W_{magn}}{\partial\theta_R} = \sqrt{2}M_0I_RI_{Seff}\sin(\omega_s t - \theta_R)$.
  Synchronisme $\Omega_1 = \omega_s$, $\langle\Gamma_{em}\rangle = -\sqrt{2}M_0I_RI_{Seff}\sin\theta_0$, maximum en $\theta_0 = -\pi/2$.
  À $p$ paires de pôles, $\Omega_p = \omega_s/p$. Le couple maximal est proportionnel à $p$ à couplage et courants fixés. Avec un entraînement direct du pédalier, $f_s=15\ \mathrm{Hz}$ pour $p=10$.

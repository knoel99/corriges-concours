# CCINP PSI — Physique-chimie 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/63f9212790d2b3366498ddf99881d46bfe4d5526#diff-80ac03d2521aa6a16d543db40fde747ac25b16cfbfaba38d5b87eb780d76e97f) |

## Présentation du sujet

Épreuve de Physique-chimie du concours CCINP, filière PSI, session 2023 (PSI2PC, durée 4 h, **calculatrices interdites**). Le sujet comporte **quatre parties indépendantes et 34 questions**, autour du thème du cyclisme.

**Découpage et notions mobilisées** :

- **Partie I — Hydratation du cycliste (Q1–Q13)** : analogie électro-thermique (loi d'Ohm thermique, loi de Newton, conservation du flux à un nœud), loi de Hess et enthalpie standard de réaction, rendement énergétique, diagramme E-pH (nombre d'oxydation, loi de Nernst, pente d'une frontière), dosages indirects en oxydoréduction (dismutation, iodométrie, thiosulfate, relation à l'équivalence) ;
- **Partie II — Mesure de vitesse par effet Doppler (Q14–Q23)** : effet Doppler sur un train d'impulsions, double effet Doppler du cinémomètre, énergie mécanique de la chute, détection synchrone (multiplication de deux signaux, fréquences somme et différence), filtre passe-bas du second ordre (forme canonique, gain basse fréquence, pulsation propre, facteur de qualité), lecture d'oscillogrammes ;
- **Partie III — Morphologie et puissance du cycliste (Q24)** : bilan de puissance à vitesse constante, force de traînée et force de roulement, lecture de courbes, comparaison de deux profils (plat/montée) ;
- **Partie IV — Assistance électrique (Q25–Q34)** : force de Laplace et moment d'un conducteur, champ tournant créé par deux bobines en quadrature parcourues par des courants en quadrature, énergie magnétique de circuits couplés et mutuelles, couple électromagnétique (dérivée partielle de l'énergie), condition de synchronisme, intérêt des $p$ paires de pôles pour un VAE.

**Difficulté et gestion du temps** : 4 h pour 34 questions, soit environ 7 minutes par question en moyenne. Les questions de calcul direct (Q2, Q3, Q4, Q5, Q15, Q16, Q20, Q28, Q31–Q34) rapportent vite des points ; les questions de chimie (Q8–Q12) demandent des équations équilibrées soignées. **Questions abordables à ne pas manquer** : Q1–Q3 (analogie thermique), Q4–Q5 (Hess, rendement), Q6–Q7 (E-pH), Q14–Q16 (Doppler, énergie), Q18–Q20 (filtre), Q25, Q28–Q29 (champ tournant, mutuelles), Q31–Q34 (synchronisme). La partie III (Q24) se traite par lecture de courbes et bilan de puissance.

## Partie I — Hydratation du cycliste

Cette partie enchaîne un bilan thermique modélisé par analogie électrique (Q1–Q3), une étude thermochimique du glucose (Q4–Q5) et un dosage indirect du glucose par iodométrie (Q6–Q13).

**Rappels de cours** : en thermique, la loi d'Ohm s'écrit $\Delta T = R_{th}\,P$ (flux de chaleur $P$, résistance thermique $R_{th}$ en K/W) ; la loi de Newton donne $P_{cc} = hS\Delta T$ ; à un nœud, la somme des flux est nulle (conservation de l'énergie).

La loi de Hess donne $\Delta_r H^\circ = \sum_i \nu_i \Delta_f H_i^\circ$ avec les coefficients stœchiométriques algébriques, négatifs pour les réactifs et positifs pour les produits.

À l'équivalence d'un dosage, $\frac{n_{ox}}{a} = \frac{n_{red}}{b}$ pour les coefficients stœchiométriques $a$ et $b$ des deux réactifs. Pour une demi-équation écrite dans le sens de la réduction, la loi de Nernst à 298 K s'écrit $E = E^\circ - \frac{0{,}06}{n}\log Q_r$, où $Q_r$ est le quotient des activités des produits par celles des réactifs, avec leurs exposants stœchiométriques et sans les électrons.

### Q1
> [!INDICATION]
> En thermique, quelle grandeur joue le rôle du courant électrique dans la loi d'Ohm $\Delta T = R_{th}P$ ? Et celle de la tension ?

> [!INDICATION]
> La loi de Newton $P_{cc} = hS(T_s - T_a)$ s'écrit comme une loi d'Ohm : identifie la « résistance » $R_2$ associée à l'échange conducto-convectif.

#### Solution
Par analogie électro-thermique :

- $V_1 \leftrightarrow T_c$ (température interne, 37 °C), $V_2 \leftrightarrow T_s$ (surface des vêtements), $V_3 \leftrightarrow T_a$ (air ambiant, 30 °C) ;
- $R_1 \leftrightarrow R_d$ (résistance thermique derme + vêtements) ;
- $I_1 = P_{int} \leftrightarrow$ flux de chaleur conduit de l'intérieur vers la surface ;
- $I_2 \leftrightarrow P_{cc} = hS(T_s - T_a)$ (flux conducto-convectif vers l'air) ;
- $I_3 \leftrightarrow$ flux évacué par vaporisation de la sueur, $P_{vap} = l_{vap}\frac{dm_{eau}}{dt}$.

La loi de Newton s'écrit $(V_2 - V_3)/R_2 = hS(V_2 - V_3)$ :

$$\boxed{R_2 = \frac{1}{hS}}$$

> [!METHODE]
> Analogie électro-thermique : température ↔ potentiel, flux de chaleur ↔ courant, $R_{th}$ ↔ résistance, et la loi de Newton est une loi d'Ohm de résistance $1/(hS)$.

### Q2
> [!INDICATION]
> Sur la figure 1, repérer la résistance que traverse toute la puissance interne avant la séparation des deux branches.

> [!INDICATION]
> Appliquer la loi d'Ohm thermique entre $V_1$ et $V_2$. Vérifier l'unité de la résistance à partir de cette loi.

#### Solution
En régime stationnaire, toute la puissance interne traverse $R_d$ avant de se répartir au nœud $V_2$. On a donc $T_c-T_s=R_d P_{int}$. Par homogénéité, $R_d$ s'exprime en $\mathrm{K\cdot W^{-1}}$ (unité inversée dans l'énoncé).

La chute de température vaut $3\times10^{-2}\times400=12\ \mathrm{K}$, d'où

$$\boxed{T_s = T_c - R_d P_{int} = 25\,^\circ\mathrm{C}}$$

> [!PIEGE]
> La branche de vaporisation est en parallèle avec $R_2$ entre $V_2$ et $V_3$. Le courant $I_1$ se partage donc à la surface des vêtements.

### Q3
> [!INDICATION]
> Écrire la loi des nœuds en $V_2$ en respectant les flèches de la figure 1. Quel est le signe de la puissance conducto-convective ?

> [!INDICATION]
> La vaporisation transporte un flux $I_3 = l_{vap}\frac{dm}{dt}$ ; intégrer sur la durée $\Delta t$. Un chiffre significatif à la fin.

#### Solution
Au nœud $V_2$ de la figure 1, $I_1=I_2+I_3$ avec $I_2=hS(V_2-V_3)$. On en déduit

$$\boxed{I_3 = I_1 - hS\,(V_2 - V_3)}$$

Sur la durée $\Delta t$, l'énergie de vaporisation vérifie $m_{eau}l_{vap}=I_3\Delta t$.

$$\boxed{m_{eau} = \frac{I_3\,\Delta t}{l_{vap}}}$$

Avec $hS=72\ \mathrm{W\cdot K^{-1}}$, on trouve $I_2=72(25-30)=-360\ \mathrm{W}$. L'air plus chaud que les vêtements apporte de la chaleur à leur surface. La vaporisation doit donc évacuer $I_3=400+360=760\ \mathrm{W}$.

$$m_{eau} = \frac{760\times14400}{2{,}4\times10^{6}} = 4{,}56\ \mathrm{kg}$$

$$\boxed{m_{eau} \approx 5\ \mathrm{kg}\ \text{(un chiffre significatif)}}$$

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
La combustion de $m_{gluc}/M_{gluc}$ moles fournit l'énergie chimique $(m_{gluc}/M_{gluc})|\Delta_r H^\circ|$. En multipliant par le rendement $\eta$, on obtient le travail mécanique $P_{m\acute{e}ca}\Delta t$.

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

Dans l'ion iodate, le nombre d'oxydation $x$ de l'iode vérifie $x+3(-2)=-1$, d'où $x=+5$.

À pH fixé, les espèces les plus oxydées prédominent aux potentiels les plus élevés. Sur la figure 2, le **domaine I** correspond donc à $\mathrm{I^-}$, le **domaine II** à $\mathrm{I_2}$ (entre AB et CB) et le **domaine III** à $\mathrm{IO_3^-}$.

### Q7
> [!INDICATION]
> Le segment BD (branche de droite, pH élevés) est la frontière entre quelles espèces ? Écrire la demi-équation avec $n_{H^+}$ protons et $n$ électrons.

> [!INDICATION]
> Utiliser les concentrations imposées sur la frontière et isoler la contribution de $\log[\mathrm{H^+}]$ au potentiel.

#### Solution
BD est la frontière $\mathrm{IO_3^-/I^-}$ : $\mathrm{IO_3^- + 6H^+ + 6e^- = I^- + 3H_2O}$ ($n_{H^+} = 6$, $n = 6$).

$$E = E^\circ + 0{,}01\log\frac{[\mathrm{IO_3^-}]}{[\mathrm{I^-}]} - 0{,}06\,\mathrm{pH}$$

Sur la frontière ($[\mathrm{IO_3^-}] = [\mathrm{I^-}]$) :

$$\boxed{\frac{dE}{d\,\mathrm{pH}} = -0{,}06\ \mathrm{V/pH}}$$

> [!METHODE]
> Si la réduction consomme $n_{H^+}$ protons et $n_e$ électrons, à activités fixées pour les autres espèces, la pente à 298 K vaut $-0{,}06\,n_{H^+}/n_e$ V par unité de pH. Elle est nulle pour le couple $\mathrm{I_2/I^-}$, qui n'échange aucun proton.

### Q8
> [!INDICATION]
> En milieu basique, le diiode réagit avec les ions hydroxyde : équilibrer avec $\mathrm{I_2}$, $\mathrm{HO^-}$, $\mathrm{I^-}$, $\mathrm{IO_3^-}$, $\mathrm{H_2O}$.

> [!INDICATION]
> Comparer le nombre d'oxydation de l'iode dans les deux produits à celui dans le diiode. Comment nomme-t-on ce type de réaction ?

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
> L'acidification permet à l'iodate restant et à l'iodure de reformer du diiode. Équilibrer la réaction en milieu acide.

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

Les deux couples échangent ici deux électrons par molécule de diiode. L'écart des potentiels standard vaut $\Delta E^\circ=0{,}68-0{,}09=0{,}59\ \mathrm{V}$. D'après la relation entre constante d'équilibre et potentiels standard, $\log K^\circ=2\Delta E^\circ/0{,}06\simeq19{,}7$, soit $K^\circ$ de l'ordre de $10^{20}$. La réaction est **quasi-totale** dans les conditions du dosage.

> [!METHODE]
> Former la différence entre le potentiel standard du couple de l'oxydant qui réagit et celui du couple du réducteur qui réagit. Un grand écart positif conduit à une grande constante d'équilibre.

### Q12
> [!INDICATION]
> Faire le bilan de matière étape par étape : quantité initiale de $\mathrm{I_2}$ ($C_1V_1$), quantité d'iodate formée à l'opération 2, quantité consommée par le glucose à l'opération 3 (attention à la dilution d'un facteur 10), quantité de $\mathrm{I_2}$ régénérée à l'opération 4, puis relation à l'équivalence de l'opération 6.

> [!INDICATION]
> Utiliser les coefficients stœchiométriques des Q8 à Q11 pour relier l'iodate restant au volume de thiosulfate versé.

#### Solution
On introduit $n_0=C_0V_2/10$ moles de glucose. La dismutation produit $C_1V_1/3$ moles d'iodate (Q8) et le glucose en consomme $n_0/3$ (Q9). Il reste donc $(C_1V_1-n_0)/3$ moles d'iodate.

L'acidification régénère trois fois cette quantité de diiode (Q10), soit $C_1V_1-n_0$ moles. À l'équivalence, on a versé deux moles de thiosulfate par mole de diiode (Q11), d'où

$$\frac{C_3 V_{\acute{e}q}}{2} = C_1 V_1 - \frac{C_0 V_2}{10}$$

$$\boxed{C_0 = \frac{10\,C_1 V_1 - 5\,C_3 V_{\acute{e}q}}{V_2}}$$

> [!PIEGE]
> Ne pas oublier la dilution d'un facteur 10 (c'est $C_0V_2/10$, pas $C_0V_2$, qui intervient) ni le coefficient 3 de la dismutation.

### Q13
> [!INDICATION]
> Quelle espèce doit encore être présente à la fin de l'opération 3 pour que l'on puisse ensuite titrer le diiode par le thiosulfate ?

#### Solution
L'iodate doit être en excès pour que le volume à l'équivalence soit strictement positif. D'après la Q12, il faut donc $(C_1V_1-C_0V_2/10)/3>0$, soit

$$\boxed{C_1 V_1 > \frac{C_0 V_2}{10}}$$

## Partie II — Mesure de vitesse par effet Doppler

Cette partie établit la formule de l'effet Doppler sur un train d'impulsions (Q14–Q15), l'applique au cinémomètre (double Doppler) et à une maquette de laboratoire (Q16–Q17), puis détaille la détection synchrone : nature et gain du filtre passe-bas (Q18–Q22) et mesure de la vitesse sur oscillogrammes (Q23). **Rappels de cours** : pour un récepteur mobile, $f_R = f_E\frac{c_0 - v}{c_0}$ ; produit de deux cosinus : $\cos a\cos b = \frac{1}{2}[\cos(a-b) + \cos(a+b)]$ (fréquences différence et somme) ; fonction de transfert canonique du 2nd ordre $H = \frac{G_0}{1 + 2jm\frac{\omega}{\omega_0} - \frac{\omega^2}{\omega_0^2}}$ (passe-bas si le numérateur est constant : valeur $G_0$ à fréquence nulle, gain nul à haute fréquence). En l'absence de dissipation sur la piste fixe, l'énergie mécanique $E_c + E_{pp}$ se conserve.

### Q14
> [!INDICATION]
> Noter $\tau_k$ la date d'émission de l'impulsion de rang $k$. À sa réception en $t_k$, égaler les positions $c_0(t_k-\tau_k)$ et $x_0+vt_k$.

#### Solution
On suppose $v<c_0$ pour que les impulsions rattrapent le récepteur. Pour la première impulsion (émise à $t = 0$) : $c_0 t_1 = x_0 + v t_1$, donc :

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
> Pour un récepteur qui s'éloigne d'une source fixe, la fréquence reçue vaut $f_E(1-v/c_0)$. Avec réflexion sur une cible qui s'éloigne, le décalage est doublé au premier ordre en $v/c_0$. Pour une cible qui se rapproche, son signe s'inverse.

### Q16
> [!INDICATION]
> Pas de frottement : seules les énergies potentielle et cinétique varient ; poser $E_c + E_{pp} = \text{const}$ entre le haut et le bas de la piste.

#### Solution
On assimile la voiturette à un point matériel. La réaction normale de la piste ne travaille pas. En l'absence de frottement, la perte d'énergie potentielle depuis le départ au repos est égale au gain d'énergie cinétique.

$$\frac{1}{2}mv^2 = mgh$$

$$\boxed{v = \sqrt{2gh}}$$

$$v = \sqrt{2\times9{,}81\times0{,}50} = \sqrt{9{,}81} \approx 3{,}1\ \mathrm{m\cdot s^{-1}}$$

$$\boxed{v \approx 3\ \mathrm{m\cdot s^{-1}}\ \text{(un chiffre significatif)}}$$

### Q17
> [!INDICATION]
> Rappeler l'ordre de grandeur de la célérité du son dans l'air. Pour un obstacle fixe, que devient la fréquence de l'écho ?

> [!INDICATION]
> L'écart relatif entre la fréquence réfléchie par la voiture et $f_E$ vaut $2v/c_0$ : le comparer aux 20 % de résolution de l'oscilloscope. Pourquoi la détection synchrone (multiplication par $s_E$) ramène-t-elle l'information à basse fréquence ?

#### Solution
$c_0 \approx 340$ m/s dans l'air à température ambiante.

Les obstacles fixes renvoient l'onde à $f_E$, soit $40\ \mathrm{kHz}$ si le générateur est réglé à la résonance des transducteurs.

La voiturette de la figure 6 se rapproche du récepteur. Le décalage est de signe opposé à celui d'une cible qui s'éloigne, avec la même valeur absolue au premier ordre. On trouve $\frac{|f_R - f_E|}{f_E} = \frac{2v}{c_0} \approx 2\ \% < 20\ \%$ : les fréquences ne sont pas résolues directement. La détection synchrone extrait le battement à $|f_E - f_R| = \frac{2f_Ev}{c_0} \approx 700$ Hz, mesurable après filtrage passe-bas.

### Q18
> [!INDICATION]
> À quels dipôles peut-on assimiler les condensateurs en très basse fréquence puis en très haute fréquence ? En déduire les limites de la tension de sortie.

> [!INDICATION]
> Comparer les limites des deux fonctions de transfert proposées à celles déduites du montage.

#### Solution
En basse fréquence, les condensateurs sont ouverts et le montage est inverseur, de gain non nul. En haute fréquence, $C_2$ court-circuite $R_2$ et $C_1$ relie le nœud commun des deux résistances $R_1$ à la masse. La tension de sortie tend vers zéro. C'est un **passe-bas**. Parmi les deux modèles proposés, seul $H_1$ présente ces limites.

$$\boxed{H_1(j\omega) = \frac{G_0}{1 + 2jm\frac{\omega}{\omega_0} - \frac{\omega^2}{\omega_0^2}}}$$

La figure 8 présente toutefois une incohérence. L'entrée inverseuse de l'ALI idéal est à potentiel nul et n'absorbe aucun courant. La seconde résistance $R_1$ n'est donc traversée par aucun courant et son autre borne est aussi à potentiel nul. Ainsi $C_1$ reste sans effet. Avec $R_2$ et $C_2$ en parallèle dans la contre-réaction, le schéma imprimé donne un premier ordre,

$$H_{\mathrm{fig.}\,8}(j\omega)=-\frac{R_2/R_1}{1+j\omega R_2 C_2}.$$

Aucune des deux propositions ne reproduit exactement ce schéma. On adopte pour la suite le modèle du second ordre $H_1$ donné par l'énoncé.

### Q19
> [!INDICATION]
> Limite de $H(j\omega)$ quand $\omega \to 0$, avec le schéma de l'amplificateur inverseur (résistances $R_1$ et $R_2$).

#### Solution
En continu, la loi des nœuds au point commun des deux résistances $R_1$, à potentiel nul, donne $V_e/R_1+V_s/R_2=0$. Comme $H_1(0)=G_0$, on obtient

$$\boxed{G_0 = -\frac{R_2}{R_1}}$$

On note $A=|G_0|=R_2/R_1$ le rapport des amplitudes en basse fréquence.

### Q20
> [!INDICATION]
> Pour l'écho de la voiturette, quelles pulsations apparaissent dans le produit $s_m = k s_E s_R$ ? Laquelle faut-il conserver ? Que donne un écho fixe ?

> [!INDICATION]
> Un passe-bas de pulsation propre $\omega_0$ laisse passer $\omega \ll \omega_0$ et coupe $\omega \gg \omega_0$ : écrire les deux inégalités fortes, puis prendre la moyenne géométrique des deux bornes.

#### Solution
La pulsation propre $\omega_0$ situe la transition entre la bande passante et les hautes fréquences atténuées. Pour $m=1/\sqrt{2}$, on a $|H_1(j\omega_0)|=A/(2m)=A/\sqrt{2}$. C'est alors la pulsation de coupure à $-3\ \mathrm{dB}$.

Pour l'écho de la voiturette, le produit des deux sinusoïdes dans le multiplieur donne une pulsation différence $|\omega_E-\omega_R|=2\omega_E v/c_0$ à conserver et une pulsation somme $\omega_E+\omega_R\simeq 2\omega_E$ à éliminer. Les échos fixes donnent une composante continue et un terme à $2\omega_E$. Avec $\omega_E=2\pi f_E$, il faut donc

$$\boxed{\frac{4\pi f_E v}{c_0} \ll \omega_0 \ll 4\pi f_E}$$

La moyenne géométrique des deux bornes place $\omega_0$ à égale distance des deux pulsations sur une échelle logarithmique. Un choix possible est

$$\boxed{\omega_0 = 4\pi f_E\sqrt{\frac{v}{c_0}}}$$

### Q21
> [!INDICATION]
> « Basse fréquence » signifie $f \ll f_0$ : la période se lit sur l'oscillogramme (base de temps 1 ms/div). En BF, que vaut $H$ ? Le rapport des amplitudes des deux voies donne alors $|G_0|$.

> [!INDICATION]
> Lire les amplitudes en divisions sur les voies 1 et 2 de la figure 9. Tenir compte des sensibilités verticales, respectivement 100 mV/div et 5 V/div.

#### Solution
Sur la figure 9, une période occupe cinq divisions de $1\ \mathrm{ms}$, soit $f=200\ \mathrm{Hz}$. Avec $v\simeq 3\ \mathrm{m\cdot s^{-1}}$, la Q20 donne $f_0=\omega_0/(2\pi)\simeq 7{,}5\ \mathrm{kHz}$. On a bien $f\ll f_0$ et les deux signaux sont pratiquement en opposition de phase, comme attendu pour $H_1\simeq G_0<0$.

On lit une amplitude d'une division sur la voie 1, soit $0{,}10\ \mathrm{V}$, et de deux divisions sur la voie 2, soit $10\ \mathrm{V}$. Le rapport des amplitudes vaut donc $A\simeq 10/0{,}10=100$. Avec $R_1=1\ \mathrm{k\Omega}$,

$$\boxed{R_2 = A R_1 \simeq 100\ \mathrm{k\Omega}}$$

### Q22
> [!INDICATION]
> Évaluer $H(j\omega)$ en $\omega = \omega_0$ (remplacer $x = \omega/\omega_0 = 1$ dans la forme canonique, avec $m = \sqrt{2}/2$) : module et phase.

> [!INDICATION]
> Pour $100\omega_0$, $x = 100 \gg 1$ : quel terme du dénominateur domine ?

#### Solution
À $\omega_0$, avec $G_0=-A$ et $m=1/\sqrt{2}$, on a $H_1(j\omega_0)=G_0/(2jm)=jA/\sqrt{2}$. Le déphasage vaut $+\pi/2$, d'où

$$\boxed{s_1(t)=-\frac{A E_{01}}{\sqrt{2}}\sin(\omega_0 t)}$$

À $100\omega_0$, on obtient $H_1(j100\omega_0)=A/(9999-j100\sqrt{2})$. En prenant la partie réelle de $E_{02}H_1(j100\omega_0)e^{j100\omega_0 t}$, on trouve

$$s_2(t)=\frac{A E_{02}}{10^8+1}\left[9999\cos(100\omega_0 t)-100\sqrt{2}\sin(100\omega_0 t)\right].$$

Le terme quadratique domine dans le dénominateur de $H_1$, ce qui donne au premier ordre utile

$$\boxed{s_2(t)\simeq \frac{A E_{02}}{10^4}\cos(100\omega_0 t)}$$

> [!PIEGE]
> Le dénominateur introduit un déphasage de $-\pi/2$ dans la fonction de transfert à $\omega_0$. Le signe négatif du numérateur ajoute $\pi$, ce qui donne ici $+\pi/2$.

### Q23
> [!INDICATION]
> Après filtrage, le signal utile est le battement à $\Delta f = |f_E - f_R| = \frac{2f_Ev}{c_0}$ : mesurer sa période $T$ sur l'oscillogramme (base 1 ms/div) et inverser.

> [!INDICATION]
> Recouper la lecture des curseurs de la figure 11 en comptant les périodes sur la figure 10. Garder les chiffres intermédiaires jusqu'à l'arrondi final.

#### Solution
Après filtrage, la composante oscillante a pour fréquence $\Delta f=1/T=2f_E v/c_0$ d'après la Q20. On en déduit

$$v = \frac{c_0\,\Delta f}{2f_E} = \frac{c_0}{2f_E\,T}$$

Sur la figure 10, on compte environ 29 périodes en $10\times5=50\ \mathrm{ms}$, soit environ $580\ \mathrm{Hz}$. Sur la figure 11, les curseurs placés sur deux maxima successifs indiquent $T=1{,}720\ \mathrm{ms}$, soit $\Delta f=581{,}4\ \mathrm{Hz}$.

$$v=\frac{340}{2\times 40\,000\times 1{,}720\times 10^{-3}}\simeq 2{,}47\ \mathrm{m\cdot s^{-1}}$$

$$\boxed{v \approx 2\ \mathrm{m\cdot s^{-1}}\ \text{(un chiffre significatif)}}$$

La vitesse mesurée est inférieure à la vitesse idéale de la Q16, calculée sans pertes.

## Partie III — Morphologie et puissance du cycliste

Partie « autonomie » : comparer deux cyclistes A (70 kg, 220 W) et B (90 kg, 240 W) sur 90 km plat puis 14 km de montée à 7 %. **Rappels de cours** : à vitesse constante, la puissance développée équilibre la puissance des forces résistantes : $P = F_{tot}\,v$ ; en montée, le poids fournit une composante $mg\sin\alpha$ selon la pente ($\sin\alpha \approx \tan\alpha = p$, avec $p$ sans dimension) ; la traînée aérodynamique croît comme $v^2$ et sa puissance comme $v^3$.

### Q24
> [!INDICATION]
> Écrire le bilan de puissance à vitesse constante pour chaque course : $P = (F_T + F_f)v$ sur le plat, $P = (mg\sin\alpha + F_T + F_f)v$ en montée.

> [!INDICATION]
> Comparer les ordonnées des deux courbes de traînée à une même vitesse. Estimer le coefficient de $v^2$ puis chercher les vitesses par essais en gardant les frottements dans les deux courses.

#### Solution
On assimile les puissances moyennes à des puissances constantes en régime établi. La puissance à fournir est $P=(F_T+F_f+mg\sin\alpha)v$, avec $\alpha=0$ sur le plat.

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

> [!METHODE]
> Quand le poids domine les autres résistances en montée, $v\simeq P/(mg\sin\alpha)$. Le rapport puissance sur masse permet alors une première comparaison. Sur le plat, comparer les puissances disponibles à traînée et frottements identiques.

## Partie IV — Assistance électrique

Cette partie étudie un moteur synchrone inversé à rotor externe pour VAE : force de Laplace et couple (Q25–Q26), champ créé par une spire puis par un bobinage réparti (Q27), champ tournant diphasé (Q28), mutuelles (Q29), énergie magnétique et couple électromagnétique (Q30), condition de synchronisme (Q31–Q32), puis généralisation à $p$ paires de pôles (Q33–Q34).

**Rappels de cours** : force de Laplace $d\vec{F} = I\,d\vec{l} \wedge \vec{B}$ ; moment $\vec{M} = \vec{r} \wedge \vec{F}$ ; énergie magnétique de circuits couplés $W = \frac{1}{2}\sum_k L_k i_k^2 + \sum_{k<l} M_{kl} i_k i_l$ ; couple $\Gamma = \frac{\partial W}{\partial\theta}$ à courants fixés ; deux bobines en quadrature spatiale alimentées en quadrature temporelle créent un champ tournant.

### Q25
> [!INDICATION]
> Force de Laplace sur un conducteur de longueur $L$ parcouru par $I$ selon $\vec{e_z}$, dans un champ $B_s\vec{e_r}$ : produit vectoriel $\vec{e_z}\wedge\vec{e_r}$.

> [!INDICATION]
> Le moment par rapport à l'axe $(O,\vec{e_z})$ s'obtient avec le vecteur position $R\vec{e_r}$ du conducteur.

#### Solution
La force de Laplace s'écrit $IL\vec{e_z}\wedge B_s\vec{e_r}$. Dans la base cylindrique directe, $\vec{e_z}\wedge\vec{e_r}=\vec{e_\theta}$, d'où

$$\boxed{\vec{F}_L = I\,L\,B_s\,\vec{e_\theta}}$$

Le moment s'obtient par $R\vec{e_r}\wedge\vec{F}_L$ avec $\vec{e_r}\wedge\vec{e_\theta}=\vec{e_z}$.

$$\boxed{\vec{M} = R\,I\,L\,B_s\,\vec{e_z}}$$

### Q26
> [!INDICATION]
> À encombrement identique, que devient le bras de levier $R$ de la force de Laplace quand le rotor entoure le stator ?

#### Solution
Dans une machine inversée, le rotor externe entoure le stator. À encombrement comparable, on peut ainsi placer les conducteurs du rotor plus loin de l'axe du moteur. Le bras de levier $R$ augmente, donc le couple $RILB_s$ augmente à courant, longueur et champ donnés. C'est un avantage pour entraîner le pédalier, qui demande un couple élevé à faible vitesse.

### Q27
> [!INDICATION]
> Tracer le créneau $B_1$ puis repérer sur la figure 17 les angles de chaque saut de $B_3$.

> [!INDICATION]
> Regrouper les sauts deux à deux en cherchant ceux qui sont séparés d'un demi-tour. À quelle spire correspond chaque paire ?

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
> [!INDICATION]
> Superposer les composantes radiales des deux champs avec les courants donnés et utiliser $\cos a\cos b + \sin a\sin b = \cos(a-b)$.

> [!INDICATION]
> Suivre la position angulaire d'un maximum du champ pour déterminer sa vitesse et son sens de rotation.

#### Solution
La somme des composantes radiales vaut $K I_{Seff}\sqrt{2}[\cos(\omega_s t)\cos\theta+\sin(\omega_s t)\sin\theta]$. L'identité du cosinus d'une différence donne

$$\boxed{\vec{B}_{p=1} = K I_{Seff}\sqrt{2}\,\cos(\omega_s t - \theta)\,\vec{e_r}}$$

La phase $\omega_s t-\theta$ reste constante pour $\theta=\omega_s t+\text{constante}$. Le profil du champ se déplace donc sans déformation dans le **sens direct**, à la vitesse angulaire $\omega_s$.

> [!METHODE]
> Deux bobines en quadrature spatiale + deux courants en quadrature temporelle = champ tournant d'amplitude constante (c'est le principe du moteur diphasé).

### Q29
> [!INDICATION]
> Les bobines (a) et (b) sont semblables. Quel angle remplace $\theta_R$ dans la loi de $M_{aR}$ quand on mesure la position du rotor à partir de l'axe de (b) ?

> [!INDICATION]
> Et entre les deux bobines du stator, d'axes orthogonaux ?

#### Solution
La bobine (b) a son axe décalé de $\frac{\pi}{2}$ par rapport à celui de la bobine (a) (axe $Ox$) :

$$\boxed{M_{bR} = M_0\cos\left(\theta_R - \frac{\pi}{2}\right) = M_0\sin\theta_R}$$

Par symétrie, le flux du champ de (a) à travers (b) s'annule lorsque leurs axes sont orthogonaux. Ainsi

$$\boxed{M_{ab} = 0}$$

### Q30
> [!INDICATION]
> Écrire l'énergie magnétique des trois circuits couplés (deux bobines stator, une bobine rotor) : termes propres $\frac{1}{2}Li^2$ et termes de mutuelle $Mij$.

> [!INDICATION]
> Pour le couple : dériver $W_{magn}$ par rapport à $\theta_R$ (seules les mutuelles dépendent de $\theta_R$), puis remplacer $i_a$, $i_b$ et utiliser $\sin a\cos b - \cos a\sin b = \sin(a-b)$.

#### Solution
a) On compte chaque paire de bobines une seule fois dans l'énergie mutuelle. En utilisant $M_{ab}=0$ et les deux autres mutuelles de la Q29, on trouve

$$\boxed{W_{magn} = \frac{1}{2}L_S(i_a^2 + i_b^2) + \frac{1}{2}L_R I_R^2 + M_0 I_R\left[i_a\cos\theta_R + i_b\sin\theta_R\right]}$$

b) À courants fixés, la dérivation par rapport à $\theta_R$ donne

$$\Gamma_{em} = M_0 I_R\left[-i_a\sin\theta_R + i_b\cos\theta_R\right]$$

En remplaçant les deux courants et en utilisant le sinus d'une différence, on obtient

$$\boxed{\Gamma_{em} = \sqrt{2}\,M_0 I_R I_{Seff}\,\sin(\omega_s t - \theta_R)}$$

### Q31
> [!INDICATION]
> Remplacer $\theta_R = \Omega t + \theta_0$ dans $\Gamma_{em}(t)$ : à quelle condition la moyenne temporelle d'un sinus est-elle non nulle ?

#### Solution
$$\Gamma_{em}(t) = \sqrt{2}M_0I_RI_{Seff}\sin\left[(\omega_s - \Omega)t - \theta_0\right]$$

Si $\Omega\ne\omega_s$, le sinus a une moyenne nulle sur une période. Pour que le couple moyen puisse être non nul, il faut donc le synchronisme

$$\boxed{\Omega_1 = \omega_s}$$

$$\boxed{\langle\Gamma_{em}\rangle = -\sqrt{2}\,M_0 I_R I_{Seff}\sin\theta_0}$$

À courants et couplage non nuls, il faut en outre $\sin\theta_0\ne 0$ pour que cette moyenne soit non nulle.

> [!METHODE]
> Hors synchronisme, les alternances positives et négatives du couple se compensent. Au synchronisme, c'est l'angle initial qui détermine le signe du couple et donc, pour $\Omega>0$, le caractère moteur ou résistant du fonctionnement.

### Q32
> [!INDICATION]
> Maximiser $|\sin\theta_0|$ : quelle valeur de $\theta_0$ ? (le signe donne le sens du couple moteur)

#### Solution
Pour un couple positif maximal, il faut $\sin\theta_0=-1$, soit $\theta_0=-\pi/2$ modulo $2\pi$. On obtient

$$\boxed{\Gamma_{max} = \sqrt{2}\,M_0 I_R I_{Seff}}$$

### Q33
> [!INDICATION]
> Isoler le coefficient de $t$ dans la phase du sinus. Pour vérifier le signe du terme constant, comparer le cas $p=1$ à la Q31.

#### Solution
La convention $\theta_R=\Omega t+\theta_0$ est celle de la Q31. En remplaçant $\theta_R$ par $p\theta_R$ dans les mutuelles de la Q30, la dérivation par rapport à $\theta_R$ fait apparaître un facteur $p$. Il vient

$$\Gamma_{em,p}(t) = p\sqrt{2}\,M_0 I_R I_{Seff}\sin\left[(\omega_s - p\Omega)t - p\theta_0\right]$$

Si $\omega_s-p\Omega$ est non nul, le couple moyen est nul. Au synchronisme, on obtient

$$\boxed{\Omega_p = \frac{\omega_s}{p}}$$

$$\boxed{\langle\Gamma_{em,p}\rangle = -p\sqrt{2}\,M_0 I_R I_{Seff}\sin(p\theta_0)}$$

Il faut aussi $\sin(p\theta_0)\ne 0$ pour que la moyenne soit non nulle.

**Signe de la phase dans l'énoncé.** La formule imprimée du couple utilise $\Omega t-\theta_0$. Prise à la lettre, elle donne au synchronisme $+p\sqrt{2}\,M_0 I_R I_{Seff}\sin(p\theta_0)$. On conserve ici la définition $\theta_R=\Omega t+\theta_0$ donnée juste avant cette formule, qui permet de retrouver la Q31 pour $p=1$.

### Q34
> [!INDICATION]
> À fréquence d'alimentation fixée, comment varient la vitesse de synchronisme et le couple maximal quand $p$ augmente ? Quelle conséquence en tirer pour le réducteur ?

> [!INDICATION]
> Convertir la cadence de pédalage en tours par seconde, puis appliquer la condition de synchronisme de la Q33.

#### Solution
À fréquence d'alimentation fixée, la vitesse de synchronisme $\Omega_p=\omega_s/p$ diminue quand $p$ augmente. À couplage et courants fixés, le couple **maximal** croît proportionnellement à $p$, pour $p\theta_0=-\pi/2$ modulo $2\pi$ avec la convention retenue. On peut ainsi obtenir un couple élevé à la faible vitesse du pédalier et alléger ou supprimer le réducteur.

En prise directe, le rotor tourne à la cadence du pédalier, soit $f_{rotor}=90/60=1{,}5\ \mathrm{Hz}$. Pour $p=10$, on choisit

$$\boxed{f_s = p\,f_{rotor} = 15\ \mathrm{Hz}}$$

## Bilan

**Méthodes à retenir** :

- Analogie électro-thermique : $\Delta T = R_{th}P$, loi de Newton $P = hS\Delta T$ ($R = 1/(hS)$), loi des nœuds = conservation du flux thermique (Q1–Q3) ; loi de Hess (Q4) ; rendement $\eta = E_{utile}/E_{chimique}$ (Q5).
- Diagramme E-pH : n.o., pente d'une frontière $-0{,}06\frac{n_{H^+}}{n_e}$ V/pH (Q6–Q7). Dosage indirect : enchaîner les bilans de matière (dismutation, oxydation lente, régénération acide, titrage au thiosulfate), relation à l'équivalence, condition d'excès (Q8–Q13).
- Pour un éloignement, effet Doppler $f_R = f_E(1-v/c_0)$, double Doppler $f_E(1-2v/c_0)$ ; énergie mécanique $v = \sqrt{2gh}$ (Q14–Q16). Détection synchrone : produit → fréquences somme/différence, le passe-bas garde le battement $\frac{2f_Ev}{c_0}$ (Q17–Q20).
- Pour le passe-bas inverseur $H_1$, le gain statique vaut $G_0=-R_2/R_1$. À $\omega_0$, le module vaut $|G_0|/(2m)$ et la phase $+\pi/2$ (Q18–Q22). La période du battement permet de mesurer $v$ (Q23).
- Bilan de puissance à vitesse constante : $P = F_{tot}v$, poids en montée $mg\sin\alpha$ (Q24).
- Force de Laplace $\vec{F} = ILB_s\vec{e_\theta}$, moment $\Gamma = RILB_s$ (Q25) ; champ tournant $B = KI_{Seff}\sqrt{2}\cos(\omega_s t - \theta)$ (Q28) ; mutuelles $M_{bR} = M_0\sin\theta_R$, $M_{ab} = 0$ (Q29).
  $W_{magn}$ et $\Gamma_{em} = \partial W/\partial\theta_R = \sqrt{2}M_0I_RI_{Seff}\sin(\omega_s t - \theta_R)$ (Q30).
- Au synchronisme $\Omega=\omega_s/p$, le couple moyen varie comme $-p\sin(p\theta_0)$ avec la convention $\theta_R=\Omega t+\theta_0$. Le maximum moteur est atteint pour $p\theta_0=-\pi/2$ modulo $2\pi$ (Q31–Q33).
  Avec un entraînement direct du pédalier, $f_s=pf_{rotor}=15$ Hz pour $p=10$ (Q34).

**Pré-requis à revoir** : analogie thermique et loi de Newton ; thermochimie (Hess, rendement) ; oxydoréduction (E-pH, Nernst, dosages indirects, thiosulfate) ; effet Doppler et détection synchrone ; filtres du 2nd ordre (forme canonique, Bode passe-bas) ; bilan de puissance en mécanique ; électromagnétisme des machines (Laplace, champ tournant, mutuelles, synchronisme).

**Questions classiques transposables** : Q2–Q3 (bilan thermique en régime stationnaire), Q4–Q5 (Hess + rendement), Q7 (pente E-pH), Q12 (dosage indirect à plusieurs étapes), Q15 (Doppler), Q20 (choix de $\omega_0$ en détection synchrone), Q24 (bilan de puissance vélo), Q28 (champ tournant), Q31–Q33 (synchronisme d'une machine synchrone).

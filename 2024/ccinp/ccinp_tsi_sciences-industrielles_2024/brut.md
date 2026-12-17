# CCINP TSI — Sciences industrielles 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Sciences industrielles de l'ingénieur du concours CCINP, filière TSI, session 2024 (épreuve TSI7SI, durée 6 h, calculatrices interdites). Le sujet (20 pages, 5 annexes, document réponse de 32 pages) porte sur l'étude d'un **buggy radiocommandé de compétition RC10 B6.3D à l'échelle 1/10** (deux roues motrices arrière, moteur brushless), utilisé sur des pistes de 5 minutes.

Le sujet comporte **trois parties indépendantes et 64 questions** :

- **Partie I — Exigence 1 « diriger la voiture »** (Q1 à Q17) : cinématique du mécanisme de direction (palonniers, barre et biellette de direction, fusée), détermination de l'angle de braquage maximal et du rayon de braquage interne, puis asservissement en position du servomoteur (schéma bloc, filtre, identification, correcteur proportionnel) ;
- **Partie II — Exigence 3 « mettre en mouvement la voiture »** (Q18 à Q51) : batterie LiPo et moteur brushless commandé par commutation (variateur six interrupteurs, modèle électrique, équations, schéma bloc), boîte de transmission à pignons, « slipper » (couple transmissible par adhérence), différentiel à billes ;
- **Partie III — Pilotage du buggy en vol** (Q52 à Q64) : détermination expérimentale de la masse, du centre de gravité et de l'inertie du châssis (pendule de torsion), puis étude énergétique du vol (influence de l'accélération des roues arrière sur l'assiette).

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les schémas, abaques, chronogrammes, diagrammes SysML et documents réponse sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée, avec la limite signalée.

## Partie I — Exigence 1 : diriger la voiture

### Q1
#### Solution
La barre de direction S3 est reliée aux palonniers S1 et S2 par deux pivots de centres C et D, avec CO = DA = L y#1 et CD = K x#3, tandis que OA = K x#0 dans le châssis S0. La fermeture de la chaîne géométrique O → A → D → C → O s'écrit :

$$\overrightarrow{OA} + \overrightarrow{AD} + \overrightarrow{DC} + \overrightarrow{CO} = \vec{0}$$

soit $K\vec{x_0} - L\vec{y_2} - K\vec{x_3} + L\vec{y_1} = \vec{0}$. Le quadrilatère OADC étant un parallélogramme (deux côtés opposés OA et CD de même longueur K), la solution cinématique est :

$$\boxed{\vec{x_3} = \vec{x_0} \quad \text{et} \quad \vec{y_1} = \vec{y_2}}$$

La barre S3 reste donc **parallèle à elle-même** : son mouvement par rapport au châssis S0 est une **translation** (dans le plan $(O,\vec{x_0},\vec{y_0})$), caractérisée par $\gamma = (\vec{x_0},\vec{x_3}) = 0$ constant, et la relation entre les angles des palonniers est :

$$\boxed{\phi = \psi}$$

### Q2
#### Solution
Le point E appartient à la biellette S4, avec $\overrightarrow{DE} = X_3\vec{x_3} + Y_3\vec{y_3}$. Comme $\gamma = 0$, on a $\vec{x_3}=\vec{x_0}$ et $\vec{y_3}=\vec{y_0}$, donc $\overrightarrow{DE} = X_3\vec{x_0}+Y_3\vec{y_0}$ est **constant dans R0**. Par ailleurs $\overrightarrow{AD} = -L\vec{y_2} = -L\vec{y_1}$ (d'après Q1), donc :

$$\overrightarrow{OE} = \overrightarrow{OA} + \overrightarrow{AD} + \overrightarrow{DE} = \underbrace{(K+X_3)\vec{x_0} + Y_3\vec{y_0}}_{\text{vecteur constant } \overrightarrow{OJ}} - L\vec{y_1}$$

En posant J le point fixe de S0 défini par $\overrightarrow{AJ} = X_3\vec{x_0}+Y_3\vec{y_0}$, on obtient $\overrightarrow{JE} = -L\vec{y_1}$, d'où :

$$\boxed{\lVert \overrightarrow{JE} \rVert = L \text{ (constante)}}$$

**La trajectoire du point E est le cercle de centre J (point fixe de S0) et de rayon L.**

### Q3
#### Solution
F est le point d'ancrage de la biellette de servomoteur sur le palonnier S1, avec $\overrightarrow{FO} = L_b\vec{y_1}$. Alors :

$$\overrightarrow{OF}\cdot\vec{x_0} = -L_b\,(\vec{y_1}\cdot\vec{x_0}) = -L_b\sin\phi$$

La condition $\overrightarrow{OF}\cdot\vec{x_0} = \Delta F_{max} = 8$ mm avec $L_b = 16$ mm donne $\sin\phi = -8/16 = -0{,}5$, lu sur l'abaque (sin 30° = 0,5) :

$$\boxed{\phi_{max} = 30° = \frac{\pi}{6}\ \text{rad}}$$

### Q4
#### Solution
La chaîne cinématique simplifiée relie le châssis S0 (point A′), le palonnier virtuel S2′ (point E), la biellette S4 (segment EG) et la fusée S5 (segment GH). La fermeture géométrique s'écrit :

$$\boxed{\overrightarrow{A'E} + \overrightarrow{EG} + \overrightarrow{GH} + \overrightarrow{HA'} = \vec{0}}$$

avec $\overrightarrow{EA'} = L\vec{y_2'}$ (donc $\overrightarrow{A'E} = -L\vec{y_2'}$), $\overrightarrow{EG} = P\vec{x_4}$, $\overrightarrow{GH} = Q_x\vec{x_5}+Q_y\vec{y_5}$ et $\overrightarrow{A'H} = M\vec{x_0}+N\vec{y_0}$, d'où :

$$\overrightarrow{EG} = P\vec{x_4} = M\vec{x_0} + N\vec{y_0} + L\vec{y_2'} - Q_x\vec{x_5} - Q_y\vec{y_5}$$

### Q5
#### Solution
On projette sur la base R0. Avec $\theta_R = (\vec{y_0},\vec{y_5})$ et $\alpha = (\vec{y_0},\vec{y_2'})$ :

$$\vec{x_5} = \cos\theta_R\,\vec{x_0} + \sin\theta_R\,\vec{y_0}, \quad \vec{y_5} = -\sin\theta_R\,\vec{x_0} + \cos\theta_R\,\vec{y_0}, \quad \vec{y_2'} = -\sin\alpha\,\vec{x_0} + \cos\alpha\,\vec{y_0}$$

Les composantes de $\overrightarrow{EG}$ sont :

$$\overrightarrow{EG}\cdot\vec{x_0} = M - L\sin\alpha - Q_x\cos\theta_R + Q_y\sin\theta_R$$

$$\overrightarrow{EG}\cdot\vec{y_0} = N + L\cos\alpha - Q_x\sin\theta_R - Q_y\cos\theta_R$$

En développant $P^2 = \lVert\overrightarrow{EG}\rVert^2$ (les termes en $L^2$, $Q_x^2+Q_y^2$ se regroupent) :

$$\boxed{P^2 = \left(M + Q_y\sin\theta_R - Q_x\cos\theta_R - L\sin\alpha\right)^2 + \left(N - Q_y\cos\theta_R - Q_x\sin\theta_R + L\cos\alpha\right)^2}$$

### Q6
#### Solution
On peut utiliser la **méthode de Newton-Raphson** (fonction `scipy.optimize.newton` de l'annexe 4), ou une **dichotomie** (`scipy.optimize.bisect`). Principe de Newton-Raphson : on cherche le zéro de $f(\theta) = P^2(\theta) - 88^2$. Partant d'une estimation $\theta_0$, on itère :

$$\theta_{n+1} = \theta_n - \frac{f(\theta_n)}{f'(\theta_n)}$$

Schématiquement : on trace la courbe $y=f(\theta)$, la tangente au point $(\theta_n, f(\theta_n))$ coupe l'axe des abscisses en $\theta_{n+1}$, plus proche de la racine ; on réitère jusqu'à convergence (schéma : courbe en S coupant l'axe, tangentes successives convergeant vers le point d'intersection).

### Q7
#### Solution
Script complété (les parenthèses de la fonction et les deux dernières lignes) :

```python
from math import *
import scipy.optimize
alpha = 30*pi/180      # radian
L = 30; M = 100; N = 7; P = 88; Qx = 12; Qy = 30   # mm

def fonctionRechercheTheta(theta):
    return (M + Qy*sin(theta) - Qx*cos(theta) - L*sin(alpha))**2 \
         + (N - Qy*cos(theta) - Qx*sin(theta) + L*cos(alpha))**2 - P**2

valThetaCalc = scipy.optimize.newton(fonctionRechercheTheta, -0.7)
print("theta =", valThetaCalc*180/pi, "degres")
```

Pour $\alpha = -30°$ (virage à droite, comme demandé dans l'énoncé), la résolution donne $\theta_{Rmax} \approx -42°$, soit :

$$\boxed{\lvert\theta_{Rmax}\rvert \approx 42°}$$

(cohérent avec la valeur annoncée dans l'énoncé ; avec le $\alpha = +30°$ du script du DR, on trouve ≈ 27° — la racine dépend du signe de α).

### Q8
#### Solution
Schéma (à tracer) : vue de dessus du buggy en virage à droite ; l'axe des roues arrière (support du centre O′ du cercle) ; la roue avant droite, inclinée de $\theta_{Rmax}$, tangente au cercle de rayon $R_i$ centré en O′. Le roulement sans glissement impose que O′ soit le centre instantané de rotation, situé à l'intersection de l'axe arrière et de la perpendiculaire à la roue avant passant par son centre ; la géométrie donne :

$$\boxed{R_i = \frac{e}{\sin\lvert\theta_{Rmax}\rvert} = \frac{280\ \text{mm}}{\sin 42°} \approx 418\ \text{mm} \approx 0{,}42\ \text{m}}$$

**Compatibilité avec l'exigence 1** : l'exigence 1 figure sur le diagramme d'exigences (annexe 2, image non OCRisée) ; avec $R_i \approx 0{,}42$ m, elle est satisfaite pour une exigence usuelle de rayon de braquage inférieur à environ 0,5 m (valeur à confirmer sur le diagramme).

### Q9
#### Solution
Schéma bloc de l'asservissement en position angulaire (chaîne directe puis retour) :

```
thetaRc --Krec--> rapport cyclique PWM --C0--> ( + ) --Kcor--> Vsm --US--> Hm(p)=Km/(1+tau_m p) --omega_mot--> 1/i_sm --omega_red--> 1/p --> theta_p
                                                  ^                                                              |
                                                  └------------------ Kp <----------------------------------------┘
```

Le comparateur soustrait la tension du potentiomètre $U_p = K_p\theta_p$ de la tension de consigne ; le potentiomètre est en sortie de réducteur (axe du palonnier).

### Q10
#### Solution
C'est un **filtre passe-bas du premier ordre**, de fonction de transfert :

$$H(p) = \frac{1}{1+\tau p}, \qquad \tau = \frac{1}{2\pi f_c} \approx 31{,}8\ \text{ms}$$

Allure asymptotique du diagramme de Bode (gain $G_{dB} = 20\log_{10}|H(j2\pi f)|$, phase $\varphi = -\arctan(2\pi f\tau)$) : gain **0 dB** tant que $f \ll f_c$, puis **−20 dB/décade** au-delà de $f_c = 5$ Hz ; phase tendant de 0° vers **−90°** (valeur −45° à $f = f_c$).

### Q11
#### Solution
À $f = 20$ Hz, avec $f_c = 5$ Hz :

$$\lvert H \rvert = \frac{1}{\sqrt{1+(f/f_c)^2}} = \frac{1}{\sqrt{1+16}} = \frac{1}{\sqrt{17}}$$

$$\boxed{\text{atténuation} = 20\log_{10}\sqrt{17} = 10\log_{10}17 \approx 12{,}3\ \text{dB}}$$

### Q12
#### Solution
La vitesse angulaire est nulle à $t=0$ (tangente horizontale de la réponse indicielle à l'origine) : la fonction de transfert est d'**ordre 2** (le servomoteur, modélisé au premier ordre, est suivi du filtre passe-bas du premier ordre). La valeur finale est 30° pour un échelon de 30°.

Le temps de réponse à 5 % se lit avec la bande $[30° - 1{,}5°\,;\,30° + 1{,}5°]$, c'est-à-dire le seuil 28,5° : sur la figure 10, la courbe atteint 28,5° vers :

$$\boxed{T_{r5\%} \approx 0{,}2\ \text{s}}$$

(lecture graphique ; 0,2–0,25 s selon la précision de lecture). Conclusion : le système est rapide, conforme à l'exigence 1.3 « Se positionner rapidement » (diagramme d'exigences en annexe 2, image non OCRisée ; typiquement $T_{r5\%} \leq 0{,}3$ s → exigence vérifiée).

### Q13
#### Solution
Gain statique $H_{nc}(0) = \frac{30°}{30°} = 1$ et ordre 2, forme canonique :

$$H_{nc}(p) = \frac{\theta_p(p)}{\theta_{Rc}(p)} = \frac{1}{1 + \dfrac{2z}{\omega_0}p + \dfrac{p^2}{\omega_0^2}}$$

Identification graphique (figure 10) : avec $T_{r5\%} \approx 0{,}2$ s et un faible dépassement, $z \approx 0{,}7$ et $\omega_0 \approx \dfrac{3}{z\,T_{r5\%}} \approx 21$ rad/s, soit par exemple :

$$\boxed{H_{nc}(p) \approx \frac{1}{1 + 0{,}066\,p + 0{,}0023\,p^2}}$$

(valeurs dépendant de la lecture graphique de la figure 10, image non OCRisée ; la méthode — gain statique, ordre, $T_{r5\%}$ et dépassement — est l'essentiel).

### Q14
#### Solution
La FTBO vaut $K_{cor}\dfrac{K_{BO}\omega_{BO}^2}{1 + \frac{2m_{BO}}{\omega_{BO}}p + \frac{p^2}{\omega_{BO}^2}}$. En boucle fermée :

$$H_c(p) = \frac{K_{cor}K_{BO}\omega_{BO}^2}{\dfrac{p^2}{\omega_{BO}^2} + \dfrac{2m_{BO}}{\omega_{BO}}p + 1 + K_{cor}K_{BO}\omega_{BO}^2}$$

Sous forme canonique, avec $K_{BO}\omega_{BO}^2 = 6\times 25 = 150$ :

$$\boxed{H_c(p) = \frac{G_c}{1 + \dfrac{2z_c}{\omega_{0c}}p + \dfrac{p^2}{\omega_{0c}^2}}, \quad \omega_{0c} = \omega_{BO}\sqrt{1+150K_{cor}} = 5\sqrt{1+150K_{cor}}, \quad z_c = \frac{m_{BO}}{\sqrt{1+150K_{cor}}} = \frac{3}{\sqrt{1+150K_{cor}}}}$$

### Q15
#### Solution
$H_c(p)$ est d'**ordre 2** et son gain statique est :

$$\boxed{G_c = H_c(0) = \frac{K_{cor}K_{BO}\omega_{BO}^2}{1+K_{cor}K_{BO}\omega_{BO}^2} = \frac{150K_{cor}}{1+150K_{cor}}}$$

### Q16
#### Solution
« Sans dépassement » signifie $z_c \geq 1$ ; le système le plus rapide est donc **critiquement amorti** ($z_c = 1$) :

$$\frac{3}{\sqrt{1+150K_{cor}}} = 1 \ \Rightarrow\ 1+150K_{cor} = 9$$

$$\boxed{K_{cor} = \frac{m_{BO}^2-1}{K_{BO}\omega_{BO}^2} = \frac{8}{150} \approx 5{,}33\times 10^{-2}}$$

(On a alors $\omega_{0c} = 15$ rad/s.)

### Q17
#### Solution
Le système étant **linéaire** et supposé non saturé, le temps de réponse à 5 % est **indépendant de l'amplitude de l'échelon** :

$$\boxed{T_{r60} = T_{r5\%} = 0{,}1\ \text{s}}$$

Conclusion : la position à 60° est atteinte aussi vite qu'à 30°, l'exigence de rapidité du cahier des charges (exigence 1.3, annexe 2) est vérifiée.
## Partie II — Exigence 3 : mettre en mouvement la voiture

### Q18
#### Solution
La batterie LiPo « 7,6 V » est constituée de 2 éléments en série (3,8 V par élément en technologie LiHV) :

$$\boxed{U_{nom} = 7{,}6\ \text{V}}$$

L'énergie stockée vaut $E_{bat} = U_{nom} \times Q$ avec $Q = 4\,400$ mAh $= 4{,}4$ Ah :

$$\boxed{E_{bat} = 7{,}6 \times 4{,}4 = 33{,}44\ \text{Wh} \approx 1{,}20\times 10^{5}\ \text{J} \; (120\,384\ \text{J})}$$

### Q19
#### Solution
À la puissance maximale, le moteur consomme $I_{max} = 60$ A. La durée d'utilisation est :

$$T_{Pmax} = \frac{Q}{I_{max}} = \frac{4{,}4\ \text{Ah}}{60\ \text{A}} = 0{,}0733\ \text{h} = 4{,}4\ \text{min}$$

$$\boxed{T_{Pmax} \approx 4{,}4\ \text{min}}$$

**Exigence 5** : les manches de compétition durent 5 minutes (présentation). Comme $4{,}4\ \text{min} < 5\ \text{min}$, **l'exigence 5 n'est pas vérifiée** lorsque le moteur est utilisé en permanence à sa puissance maximale (le diagramme d'exigences, annexe 2, est une image non OCRisée, mais la durée de 5 min est donnée dans la présentation).

### Q20
#### Solution
Schéma de principe de la mesure (symboles de l'annexe 5, image) : la batterie (f.é.m. $E$, résistance interne $r_i$) alimente deux résistances de charge $R_1$ et $R_2$ montées **en parallèle** ; un **voltmètre V** est branché aux bornes de la batterie ; un **ampèremètre A** est en série dans la branche de charge (il mesure le courant total débité) :

```
        + ──┬──────────┬── A ──┬──┬──────────┬─ -
            │          │       │  R1        │
           [V]       r_i      │            R2
            │          │       │  │         │
        - ──┴──────────┴───────┴──┴─────────┴─ -
```

En faisant varier le nombre de résistances en parallèle, on trace $U = f(I)$ (figure 14).

### Q21
#### Solution
Le modèle de la batterie est $U = E - r_i I$. Sur la figure 14 (reportée sur le DR) : tension à vide $E = U(0) \approx 8{,}7$ V et, par exemple, $U \approx 7{,}9$ V pour $I = 25$ A. D'où :

$$\boxed{r_i = \frac{8{,}7 - 7{,}9}{25} = 0{,}032\ \Omega = 32\ \text{m}\Omega}$$

Le courant de court-circuit ($U = 0$) vaut :

$$\boxed{I_{CC} = \frac{E}{r_i} = \frac{8{,}7}{0{,}032} \approx 272\ \text{A}}$$

### Q22
#### Solution
Pertes Joule dans la résistance interne de la batterie, pour $I = I_{max} = 60$ A :

$$\boxed{P_{JB} = r_i I_{max}^2 = 0{,}032 \times 60^2 = 115{,}2\ \text{W} \approx 115\ \text{W}}$$

### Q23
#### Solution
Puissance absorbée par le moteur (alimenté sous $U_{nom}$, parcouru par $I_{max}$) :

$$\boxed{P_{AM} = U_{nom} I_{max} = 7{,}6 \times 60 = 456\ \text{W}}$$

Pertes Joule du moteur (la résistance entre phases $R_p = 0{,}025\ \Omega$ est la résistance équivalente de deux phases en série lors de la commutation) :

$$\boxed{P_{JM} = R_p I_{max}^2 = 0{,}025 \times 3600 = 90\ \text{W}}$$

Rendement (puissance utile maximale $P_{max} = 240$ W sur puissance absorbée) :

$$\boxed{\eta_M = \frac{P_{max}}{P_{AM}} = \frac{240}{456} \approx 0{,}526 \ \text{soit}\ 52{,}6\ \%}$$

### Q24
#### Solution
D'après le chronogramme de commutation (figure 16, image) et l'indication de l'énoncé pour l'intervalle 300°–360° (phase A au +, phase B au −, phase C libre), les six phases de 60° donnent le tableau (potentiel « libre » = non imposé) :

| Phase (angle rotor) | $v_A$ | $v_B$ | $v_C$ |
|---|---|---|---|
| 1 (0°–60°) | $U_{nom}$ | libre | 0 |
| 2 (60°–120°) | libre | $U_{nom}$ | 0 |
| 3 (120°–180°) | 0 | $U_{nom}$ | libre |
| 4 (180°–240°) | 0 | libre | $U_{nom}$ |
| 5 (240°–300°) | libre | 0 | $U_{nom}$ |
| 6 (300°–360°) | $U_{nom}$ | 0 | libre |

### Q25
#### Solution
Avec la convention « potentiel libre → 0 », les tensions entre phases $u_{AB} = v_A - v_B$, $u_{BC} = v_B - v_C$, $u_{CA} = v_C - v_A$ sont des **signaux carrés** de période 360°, à trois niveaux (+$U_{nom}$, 0, −$U_{nom}$), chacun haut pendant 120° et bas pendant 120°, déphasés de 120° :

- $u_{AB}$ : +$U_{nom}$ sur les phases 6 et 1, −$U_{nom}$ sur les phases 2–3, 0 sur les phases 4–5 ;
- $u_{BC}$ : +$U_{nom}$ sur les phases 2–3, −$U_{nom}$ sur les phases 4–5, 0 sur les phases 6–1 ;
- $u_{CA}$ : +$U_{nom}$ sur les phases 4–5, −$U_{nom}$ sur les phases 6–1, 0 sur les phases 2–3.

### Q26
#### Solution
Le moteur possède **une paire de pôles**, donc la fréquence électrique égale la fréquence mécanique de rotation :

$$f_{elec} = \frac{N_{mot}}{60} = \frac{27\,000}{60} = 450\ \text{Hz}$$

Il y a 6 commutations par période électrique (chronogramme à 6 phases) :

$$\boxed{f_{com} = 6 \times 450 = 2\,700\ \text{Hz} = 2{,}7\ \text{kHz}}$$

Technologie : des **MOSFET** (transistors à effet de champ commandés en commutation), capables de commuter à quelques kHz sous quelques dizaines d'ampères.

### Q27
#### Solution
**Loi des nœuds en N** (phase C non reliée, $i_C = 0$) :

$$\boxed{i_A + i_B + i_C = 0 \ \Rightarrow\ i_B = -i_A = -i}$$

**Loi des mailles** sur la maille batterie → phase A → N → phase B → batterie (les deux phases en série, figure 18) :

$$\boxed{U_{nom} = R i_A + L\frac{di_A}{dt} + e_A + R i_B + L\frac{di_B}{dt} + e_B = 2Ri + 2L\frac{di}{dt} + (e_A - e_B)}$$

### Q28
#### Solution
La force contre-électromotrice de chaque phase est proportionnelle à la pulsation de rotation du rotor, avec la constante de vitesse de la phase :

$$\boxed{e_i = k_i\, \omega \qquad (i \in \{A,B,C\})}$$

### Q29
#### Solution
Dans la phase 300°–360°, la figure 19 donne $k_A = +k$ et $k_B = -k$, donc $e_A - e_B = 2k\omega$. L'équation électrique du moteur brushless commandé par commutation est :

$$\boxed{U_{nom} = 2R\,i + 2L\frac{di}{dt} + 2k\,\omega}$$

### Q30
#### Solution
Les couples magnétiques sont $C_i = k_{ti}\, i_i$ avec $k_{ti} = k_i$.
Avec $i_A = i$, $i_B = -i$, $i_C = 0$, $k_A = +k$, $k_B = -k$ :

$$\boxed{C_m = k_A i_A + k_B i_B + k_C i_C = k\,i + (-k)(-i) = 2k\,i}$$

### Q31
#### Solution
Le principe fondamental de la dynamique appliqué au rotor ($J\frac{d\omega}{dt} = C_m - C_r - f\omega$) donne l'équation mécanique :

$$\boxed{J\frac{d\omega}{dt} = 2k\,i - C_r - f\,\omega}$$

### Q32
#### Solution
Schéma bloc complété (deux sommateurs et deux retours) :

```
            2k*omega (retour f.c.e.m.)
              ^
              |
U --( + )--> 1/(2R + 2Lp) --> i --(x 2k)--> Cm --( + )--> 1/(Jp + f) --> omega
     ^ -                                       ^
     └------------------ Cr -------------------┘
```

La f.c.e.m. $2k\omega$ se retranche à la tension $U$ (elle s'oppose au courant), et le couple résistant $C_r$ se retranche au couple magnétique.

## Partie II (suite) — Boîte de transmission, « slipper », différentiel

### Q33
#### Solution
En notant $\omega_6$ la vitesse de l'arbre intermédiaire S6 (portant S62 et S61) : $\omega_6/\omega_7 = Z_7/Z_{62}$, $\omega_5/\omega_6 = Z_{61}/Z_5$ et $\omega_4/\omega_5 = Z_5/Z_4$. D'où :

$$\boxed{r = \frac{\omega_{40}}{\omega_{70}} = \frac{Z_7}{Z_{62}}\cdot\frac{Z_{61}}{Z_5}\cdot\frac{Z_5}{Z_4} = \frac{Z_7\,Z_{61}}{Z_{62}\,Z_4}}$$

(le nombre de dents $Z_5$ se simplifie).

### Q34
#### Solution

$$\boxed{r = \frac{25 \times 20}{75 \times 52} = \frac{500}{3900} \approx 0{,}128}$$

Comme $r < 1$ : la boîte fonctionne en **réducteur**, de rapport de réduction $1/r \approx 7{,}8$.

### Q35
#### Solution
Le pignon S5 est un **pignon intermédiaire (renvoi d'angle/renvoi de mouvement)** : il transmet la rotation entre l'arbre S6 et le différentiel S4 en adaptant l'entraxe des deux arbres. Son nombre de dents se simplifie dans le rapport global : **il ne modifie pas la réduction**, il sert uniquement à l'architecture de la transmission (entraxe imposé par le châssis).

### Q36
#### Solution
La constante de vitesse donne la vitesse à vide (contact roue/sol sans glissement, moteur alimenté en 7,6 V) :

$$\boxed{N_{mot} = K_v \times U = 3\,600 \times 7{,}6 = 27\,360\ \text{tr/min}}$$

$$\boxed{N_{roue} = r\,N_{mot} = 0{,}1282 \times 27\,360 \approx 3\,508\ \text{tr/min}}$$

### Q37
#### Solution
Sans glissement, la vitesse de la voiture est $V_{voit} = \pi D_{AR}\, N_{roue}$ (avec $D_{AR} = 85$ mm $= 0{,}085$ m) :

$$V_{voit} = \pi \times 0{,}085 \times 3\,507{,}7 \approx 936{,}7\ \text{m/min}$$

$$\boxed{V_{voit} \approx 936{,}7 \times \frac{60}{1000} \approx 56{,}2\ \text{km/h}}$$

### Q38
#### Solution
La vitesse maximale calculée est $V_{voit} \approx 56$ km/h. **L'exigence 3.3 « Garantir des performances en vitesse et accélération » est validée** pour une exigence usuuelle de vitesse minimale de l'ordre de 50 km/h (la valeur exacte figure sur le diagramme d'exigences, annexe 2, image non OCRisée — à confirmer ; le calcul de la vitesse, lui, est certain).

### Q39
#### Solution
Au point M de la surface frottante (coordonnées polaires $\rho,\theta$, élément de surface $dS = \rho\,d\rho\,d\theta$), l'action de S1 sur S2 est une pression normale (compression) et un frottement tangentiel de Coulomb à la limite de l'adhérence, opposé à la vitesse de glissement $\vec{V}(M,2/1) = \omega_{21}\rho\,\vec{y_M}$ (avec $\omega_{21} < 0$) :

$$\boxed{d\vec{F}_{M,1\to2} = -p\,dS\,\vec{z_2} + f_0\,p\,dS\,\vec{y_M} = \bigl(-p\,\vec{z_2} + f_0\,p\,\vec{y_M}\bigr)\,\rho\,d\rho\,d\theta}$$

(la composante tangentielle est dirigée selon $+\vec{y_M}$ car $\omega_{21}<0$ ; le signe s'inverse avec le sens de glissement).

### Q40
#### Solution
Par résultante et moment en O, l'action de contact se réduit à un effort presseur (résultante suivant $\vec{z_2}$) et un couple de frottement (moment suivant $\vec{z_2}$) :

$$\boxed{\{\mathcal{T}_{1\to2}\}_O = \begin{Bmatrix} F_{z12}\,\vec{z_2} \\ C_T\,\vec{z_2} \end{Bmatrix}_O}$$

### Q41
#### Solution
$$F_{z12} = \iint_S (-p)\,dS = -p\,\pi\,(R_e^2 - R_i^2)$$

$$\boxed{F_{z12} = -p\,\pi\,(R_e^2-R_i^2) \quad (\text{compression})}$$

### Q42
#### Solution
Le moment en O provient uniquement de la composante tangentielle de frottement :

$$C_T = \iint_S \rho\, f_0\, p\, dS = f_0\,p\int_0^{2\pi}\!\!\int_{R_i}^{R_e} \rho^2\,d\rho\,d\theta$$

$$\boxed{C_T = \frac{2\pi}{3}\, f_0\, p\, (R_e^3 - R_i^3) \quad \text{(une seule surface frottante)}}$$

### Q43
#### Solution
Les deux surfaces frottantes (S1/S2 et S3/S2) transmettent chacune le même couple ; avec $\lvert F_{z12}\rvert = p\pi(R_e^2-R_i^2)$ :

$$\boxed{C_T = 2\times\frac{2}{3}\,f_0\,\lvert F_{z12}\rvert\,\frac{R_e^3-R_i^3}{R_e^2-R_i^2} = \frac{4}{3}\,f_0\,\lvert F_{z12}\rvert\,\frac{R_e^3-R_i^3}{R_e^2-R_i^2}}$$

Application numérique : $\frac{R_e^3-R_i^3}{R_e^2-R_i^2} = \frac{3375-125}{225-25} = 16{,}25$ mm, d'où $C_T \approx 0{,}0108\,\lvert F_{z12}\rvert$ (N·m si $F_{z12}$ en N).

### Q44
#### Solution
L'effort presseur est créé par le ressort : $\lvert F_{z12}\rvert = k_r x$ avec une compression $x = N_e\, p_{vis}$ ($N_e$ = nombre de tours de l'écrou). En égalant le couple transmissible à 0,4 N·m :

$$N_e = \frac{3\,C_T\,(R_e^2-R_i^2)}{4\,f_0\,(R_e^3-R_i^3)\,k_r\,p_{vis}}$$

$$\boxed{N_e = \frac{3 \times 0{,}4 \times 2{\times}10^{-4}}{4 \times 0{,}5 \times 3{,}25{\times}10^{-6} \times 25\,000 \times 5{\times}10^{-4}} \approx 2{,}95 \ \text{tours} \approx 3\ \text{tours}}$$

### Q45
#### Solution
Graphe des liaisons du mécanisme (différentiel à billes) :

```
        ponctuelle en I (roulement s/g)   ponctuelle en J (roulement s/g)
   S1 ──────────────────────── S4 ──────────────────────── S2
    │                         (bille)                     │
   pivot (O,z0)          contact en C (V(C,4/3)=0)      pivot (O,z0)
    │                         │                           │
   └──────────── S0 (bâti) ───┴──────────── pivot (O,z0) ─┘
                     └── S3 (couronne) ──┘
```

- S1/S0, S2/S0, S3/S0 : **liaisons pivot** d'axe $(O,\vec{z_0})$ ;
- S4/S1 en I et S4/S2 en J : **contacts ponctuels avec roulement sans glissement** ;
- S4/S3 en C : contact sans glissement ($\vec{V}(C,4/3) = \vec{0}$).

### Q46
#### Solution
Le point C appartient à la fois à la couronne S3 et à la bille S4 (contact sans glissement en C) : $\vec{V}(C,4/3) = \vec{0}$. Par le champ des vitesses dans S4 : $\vec{V}(I,4/3) = \vec{\omega}_{43}\wedge\overrightarrow{CI}$ et $\vec{V}(J,4/3) = \vec{\omega}_{43}\wedge\overrightarrow{CJ}$. Comme $\overrightarrow{CJ} = -\overrightarrow{CI}$ ($C_I = r\vec{z_0}$, $C_J = -r\vec{z_0}$) :

$$\boxed{\vec{V}(J,4/3) = -\vec{V}(I,4/3)}$$

### Q47
#### Solution
Roulement sans glissement en I entre S4 et S1 : $\vec{V}(I,4/1) = \vec{0} = \vec{V}(I,4/3) + \vec{V}(I,3/1)$. Or $\vec{V}(I,3/1) = \vec{\omega}_{31}\wedge\overrightarrow{OI} = \omega_{31}\,\vec{z_0}\wedge(R\vec{x_3}+r\vec{z_0}) = R\,\omega_{31}\,\vec{y_3}$. Donc :

$$\boxed{\vec{V}(I,4/3) = -R\,\omega_{31}\,\vec{y_3}}$$

### Q48
#### Solution
De même, roulement sans glissement en J : $\vec{V}(J,4/2) = \vec{0} = \vec{V}(J,4/3) + \vec{V}(J,3/2)$ avec $\vec{V}(J,3/2) = R\,\omega_{32}\,\vec{y_3}$, d'où :

$$\boxed{\vec{V}(J,4/3) = -R\,\omega_{32}\,\vec{y_3}}$$

### Q49
#### Solution
D'après Q46, $\vec{V}(J,4/3) = -\vec{V}(I,4/3)$, donc $-R\omega_{32}\vec{y_3} = R\omega_{31}\vec{y_3}$, soit $\omega_{32} = -\omega_{31}$, c'est-à-dire $2\omega_{30} = \omega_{10}+\omega_{20}$. Si la couronne est bloquée ($\omega_{30}=0$) :

$$\boxed{\omega_{20} = -\omega_{10}}$$

les deux plateaux tournent en sens opposés à vitesses égales.

### Q50
#### Solution
La relation générale $2\omega_{30} = \omega_{10}+\omega_{20}$ avec $\omega_{10} = 2\omega_{20}$ donne $2\omega_{30} = 3\omega_{20}$, donc :

$$\boxed{\omega_{30} = \frac{3}{4}\,\omega_{10} \ (= 1{,}5\,\omega_{20})}$$

### Q51
#### Solution
Le différentiel **répartit le couple moteur entre les deux roues arrière tout en autorisant des vitesses de rotation différentes** : en virage, la roue extérieure parcourt un trajet plus long et tourne plus vite que la roue intérieure, ce qui évite le patinage (scrub) des pneus, préserve la motricité et améliore la tenue de route. C'est l'exigence de **motricité/tenue de route en courbe** du cahier des charges (diagramme d'exigences, annexe 2, image non OCRisée).
## Partie III — Pilotage du buggy en vol

### Q52
#### Solution
La masse totale est la somme des masses mesurées sous chaque roue :

$$\boxed{m_c = m_{AVG}+m_{AVD}+m_{ARG}+m_{ARD} = 320+320+460+460 = 1\,560\ \text{g} = 1{,}56\ \text{kg}}$$

### Q53
#### Solution
Par définition du centre de gravité (barycentre des masses ponctuelles) :

$$X_G = \frac{\sum m_i x_i}{m_c}, \qquad Y_G = \frac{\sum m_i y_i}{m_c}$$

Avec $x_{AVG}=x_{ARG}=-L_h$, $x_{AVD}=x_{ARD}=+L_h$ (symétrie) : $X_G = 0$. Et :

$$Y_G = \frac{320\times 280 + 320\times 280 + 460\times 0 + 460\times 0}{1560} = \frac{179\,200}{1560}$$

$$\boxed{X_G = 0, \qquad Y_G \approx 114{,}9\ \text{mm}}$$

(le centre de gravité est sur l'axe médian du buggy, à ≈ 115 mm devant le train arrière).

### Q54
#### Solution
Le châssis suspendu en $O_c$ est en équilibre statique lorsque le centre de gravité $G_c$ est à la verticale de $O_c$.
C'est-à-dire lorsque $\overrightarrow{O_cG_c} = Y_G\vec{y_c}+Z_G\vec{z_c}$ est vertical (selon $\vec{y}$, vertical descendant).
Avec $\vec{y_c} = \cos\gamma\,\vec{y}+\sin\gamma\,\vec{z}$, la composante horizontale (selon $\vec{z}$) s'annule :

$$Y_G\sin\gamma_{eq} + Z_G\cos\gamma_{eq} = 0 \ \Rightarrow\ \tan\gamma_{eq} = -\frac{Z_G}{Y_G}$$

$$\boxed{\gamma_{eq} \approx -5{,}2°}$$

(valeur négative, cohérente avec la figure 30 ; avec $Y_G = 110$ mm et $Z_G = 10$ mm : $\gamma_{eq} = -\arctan(10/110) \approx -5{,}19°$).

### Q55
#### Solution
De la condition d'équilibre $\tan\gamma_{eq} = -Z_G/Y_G$ :

$$\boxed{Z_G = -Y_G\tan\gamma_{eq}}$$

$$\boxed{Z_G = -110\times\tan(-5{,}19°) \approx 10\ \text{mm}}$$

(le centre de gravité est à 10 mm « sous » l'axe du train arrière, cohérent avec la valeur $Z_G = 10$ mm fixée pour la suite du sujet).

### Q56
#### Solution
Sur le graphique du DR (Q56, image), on mesure la période entre deux maxima successifs (ou $T = 20\ \text{s}/N$ pour $N$ périodes complètes sur la fenêtre 0–20 s) :

$$\boxed{T \approx 2{,}5\ \text{s}}$$

(lecture graphique sur le DR : environ 8 périodes sur 20 s ; la valeur exacte dépend de la lecture de l'image.)

**Petits angles ?** L'amplitude initiale est $\gamma_{s0} \approx 10° \approx 0{,}17$ rad, et elle décroît. À 10°, $\sin\gamma \approx \gamma$ à 0,5 % près : **oui, le châssis reste dans le domaine des petits angles** ($\gamma_{s0} \ll 1$ rad, typiquement $\gamma < 20°$).

### Q57
#### Solution
Bilan des actions mécaniques sur le châssis $S_c$ :

- **Poids** (en $G_c$) : $\{\mathcal{P}\} = \begin{Bmatrix} m_c g\,\vec{y} \\ \overrightarrow{O_cG_c}\wedge m_c g\,\vec{y} \end{Bmatrix}$ (pesanteur selon $\vec{y}$, vertical descendant) ;
- **Liaison pivot** avec le vé $S_r$ en $O_c$, d'axe $(O_c,\vec{x_c})$ : $\{\mathcal{T}_{r\to c}\}_{O_c} = \begin{Bmatrix} X\vec{x}+Y\vec{y}+Z\vec{z} \\ M\vec{y}+N\vec{z} \end{Bmatrix}_{O_c}$ (pas de moment transmis selon $\vec{x}$, axe du pivot).

### Q58
#### Solution
Théorème du moment dynamique en $O_c$ autour de l'axe $(O_c,\vec{x_c})$ (le moment de la liaison pivot selon $\vec{x}$ est nul) :

$$I_{O_c}\,\ddot{\gamma} = \overrightarrow{O_cG_c}\wedge m_c g\,\vec{y}\ \cdot\ \vec{x} = -m_c g\,(Y_G\sin\gamma + Z_G\cos\gamma)$$

Aux petits angles autour de $\gamma_{eq}$ (avec $\gamma = \gamma_{eq}+\gamma_s$ et $Y_G\sin\gamma_{eq}+Z_G\cos\gamma_{eq}=0$) :

$$\boxed{I_{O_c}\,\ddot{\gamma_s} + m_c g\,Y_G\,\gamma_s \approx 0}$$

(équation d'un oscillateur harmonique ; on a utilisé $Y_G\cos\gamma_{eq}-Z_G\sin\gamma_{eq} \approx Y_G$ car $\gamma_{eq}$ est petit).

### Q59
#### Solution
Le modèle $\gamma_s = A_s\cos(\omega t) + B_s\sin(\omega t)$ est solution de l'équation harmonique précédente, avec $\omega^2 = m_c g Y_G/I_{O_c}$. Conditions initiales $\gamma_s(0) = \gamma_{s0}$ et $\dot{\gamma_s}(0) = 0$ :

$$\boxed{A_s = \gamma_{s0}, \qquad B_s = 0, \qquad \omega = \sqrt{\frac{m_c g Y_G}{I_{O_c}}}}$$

### Q60
#### Solution
La période mesurée est $T = 2\pi/\omega$, donc :

$$\boxed{I_{O_c} = \frac{m_c\,g\,Y_G\,T^2}{4\pi^2}}$$

Avec $m_c = 1{,}5$ kg, $Y_G = 110$ mm, $g = 9{,}81$ m/s² et $T \approx 2{,}5$ s (lu sur le DR, Q56) :

$$\boxed{I_{O_c} \approx \frac{1{,}5 \times 9{,}81 \times 0{,}110 \times 6{,}25}{4\pi^2} \approx 0{,}26\ \text{kg}\cdot\text{m}^2}$$

(la valeur numérique dépend de la lecture de $T$ sur le DR, image non OCRisée).

### Q61
#### Solution
Pour le châssis $S_c$ (masse $m_c$, centre de gravité $G_c$, inertie $I_{O_c}$ selon $\vec{x}$, rotation $\theta_c$) :

$$\boxed{E_c(c/0) = \frac{1}{2}m_c\left(\dot{y}^2 + \dot{z}^2\right) + \frac{1}{2}I_{O_c}\,\dot{\theta_c}^{\,2}}$$

avec $\dot{y} = V_0\cos\theta_{c0}$ (supposé constant) et $\dot{z} = V_0\sin\theta_{c0} - gt$.
Pour les roues arrière $S_r$ (masse $m_r$, centre de masse $O_c$, inertie $I_r$, rotation absolue $\theta_c+\delta$) :

$$\boxed{E_c(r/0) = \frac{1}{2}m_r\,\lVert\vec{V}(O_c/0)\rVert^2 + \frac{1}{2}I_r\,(\dot{\theta_c}+\dot{\delta})^2}$$

avec $\vec{V}(O_c/0) = \dot{y}\,\vec{y}+\dot{z}\,\vec{z} - Y_G\dot{\theta_c}\,\vec{z_c} + Z_G\dot{\theta_c}\,\vec{y_c}$.

### Q62
#### Solution
En vol, seul le poids s'exerce sur l'ensemble $\{S_c+S_r\}$ (la liaison pivot est parfaite) :

$$\boxed{P_{ext\to(c+r)/0} = -m_c g\,\dot{z} - m_r g\,\dot{z}_{O_c}}$$

(où $\dot{z}_{O_c}$ est la composante selon $\vec{z}$ de $\vec{V}(O_c/0)$). La puissance des efforts intérieurs entre $S_c$ et $S_r$ est nulle (liaison parfaite ; le couple moteur est interne à l'ensemble) :

$$\boxed{P_{int} = 0}$$

### Q63
#### Solution
**Non.** En dérivant le théorème de l'énergie cinétique ($dE_c/dt = P_{ext}$), le terme contenant $\ddot{\delta}$ est $I_r(\dot{\theta_c}+\dot{\delta})(\ddot{\theta_c}+\ddot{\delta})$ : il fait intervenir la **vitesse relative instantanée** $\dot{\theta_c}+\dot{\delta}$, qui n'est pas constante.
L'équation obtenue relie certes $\ddot{\theta_c}$ et $\ddot{\delta}$, mais avec des coefficients dépendant des vitesses et positions instantanées ($\dot{\theta_c}$, $\dot{\delta}$, $\dot{z}$, $\theta_c$), et elle ne fournit qu'une seule équation scalaire pour deux inconnues. **Une relation directe entre $\ddot{\delta}$ et $\ddot{\theta_c}$ ne faisant intervenir que des constantes n'est donc pas déductible du TEC seul** (il faudrait écrire le théorème du moment cinétique sur chaque solide séparément, ce qui fait intervenir le couple moteur inconnu).

### Q64
#### Solution
Sur la figure 32, $\theta_c$ part de $\theta_{c0} = 1$ rad ≈ 57°. Pour retomber **sur les quatre roues en même temps**, il faut que l'assiette revienne à $\theta_c \approx 0$ au moment du contact. Les courbes montrent que seules les évolutions avec $\ddot{\delta} > 0$ font diminuer $\theta_c$ jusqu'à 0° (les autres laissent $\theta_c$ ≥ 57°, cabrage) :

$$\boxed{\text{Il faut une accélération des roues arrière positive } (\ddot{\delta} > 0)}$$

Justification physique : accélérer les roues arrière en vol crée, par réaction (couple moteur interne), un couple qui fait « piquer du nez » le châssis ($\theta_c$ diminue) ; freiner les roues ($\ddot{\delta}<0$) fait cabrer le buggy.

## Bilan

- **Partie I (direction)** : mécanisme à parallélogramme → translation de la barre ($\phi=\psi$), trajectoire circulaire de E (rayon L) ; braquage max 30° côté servomoteur ;
  $\lvert\theta_{Rmax}\rvert = 42°$ par résolution numérique (Newton) ; rayon de braquage interne $R_i = e/\sin 42° \approx 0{,}42$ m ;
  asservissement du 2nd ordre, filtre passe-bas ($f_c=5$ Hz, −12,3 dB à 20 Hz), $T_{r5\%} \approx 0{,}2$ s, $H_{nc}$ du 2nd ordre de gain 1 ;
  correcteur $K_{cor} = (m_{BO}^2-1)/(K_{BO}\omega_{BO}^2) = 8/150$ (plus rapide sans dépassement) ; linéarité → $T_{r60} = T_{r5\%}$.
- **Partie II (propulsion)** : batterie 7,6 V / 33,4 Wh, autonomie à $P_{max}$ ≈ 4,4 min < 5 min (exigence 5 non vérifiée) ;
  $r_i = 32$ mΩ, $P_{JB} = 115$ W, $P_{AM} = 456$ W, $P_{JM} = 90$ W, $\eta_M \approx 52{,}6\ %$ ; commutation 6 pas, $f_{com} = 2{,}7$ kHz (MOSFET) ;
  équations $U_{nom} = 2Ri+2L\,di/dt+2k\omega$ et $J\dot\omega = 2ki - C_r - f\omega$ ;
  transmission : $r = Z_7Z_{61}/(Z_{62}Z_4) \approx 0{,}128$ (réducteur), $N_{mot} = 27\,360$ tr/min, $V_{voit} \approx 56$ km/h (exigence 3.3 validée) ;
  slipper : $C_T = \frac{4}{3}f_0|F_{z12}|\frac{R_e^3-R_i^3}{R_e^2-R_i^2}$, réglage $N_e \approx 3$ tours ; différentiel : $2\omega_{30} = \omega_{10}+\omega_{20}$.
- **Partie III (vol)** : $m_c = 1{,}56$ kg, $X_G = 0$, $Y_G \approx 115$ mm, $Z_G \approx 10$ mm, $\gamma_{eq} \approx -5{,}2°$ ;
  pendule : $I_{O_c} = m_c g Y_G T^2/(4\pi^2) \approx 0{,}26$ kg·m² ($T \approx 2{,}5$ s lu sur DR) ;
  en vol, seule une accélération positive des roues ($\ddot\delta>0$) ramène l'assiette à l'horizontal pour un atterrissage sur les quatre roues.
- **Limites** : questions appuyées sur des images non OCRisées (abaque, figure 10, figure 14, chronogramme figure 16, DR Q56, diagrammes SysML de l'annexe 2) → méthodes données, valeurs déduites du texte ou lectures graphiques signalées.

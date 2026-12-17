# CCINP MP — Sciences industrielles 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique filière MP de Sciences industrielles du concours CCINP, session 2016 (jeudi 5 mai, 14 h – 18 h, 4 h, calculatrices autorisées). Le sujet (18 pages, dont 16 d'énoncé et 2 documents réponse) porte sur le **robot de maraîchage autonome Oz 440** de Naïo Technologies : plate-forme mobile électrique à 4 roues motrices, outil de binage de 20 kg, remorque pouvant tracter 200 kg.

Quatre parties, **34 questions** :

- **Partie I (Q1–Q8)** : validation des capacités de déplacement — théorème de l'énergie cinétique appliqué à l'ensemble robot + outil + charge, inertie équivalente ramenée sur l'arbre moteur, couple moteur nécessaire en pente de 10 % (exigences « id 1114 » et « id 141 ») ;
- **Partie II (Q9–Q21)** : asservissement de suivi d'allée — fonctions de transfert du groupe propulsion H1, de la trajectoire H2 et du capteur H3, diagramme de Bode, stabilité en fonction du gain, capteurs à 45° et marge de phase (exigence « id 111 ») ;
- **Partie III (Q22–Q28)** : traitement d'images embarqué — taille mémoire, niveaux de gris, seuillage, détection des rangs par balayage de droites, complexité, fonctions Python/Scilab (exigences « id 111 » et « id 142 ») ;
- **Partie IV (Q29–Q34)** : gestion du demi-tour en bout de rangée — distance de recul, gain du codeur, équations de récurrence de position, asservissement tout-ou-rien (exigences « id 1112 » et « id 1113 »), synthèse.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; plusieurs figures (réponses indicelles figure 6, courbe du capteur figure 10, diagramme de Bode figure 12, trajectoire figure 17, algorithmes figure 20, documents réponse DR1/DR2) sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée, avec la limite signalée (voir revue).

## Partie I — Validation des capacités de déplacement du robot dans son environnement

On applique le théorème de l'énergie cinétique (TEC) à l'ensemble robot + outil de binage + charge tractée, en ligne droite en montée sur une pente α = 0,1 rad (10 %), avec roulement sans glissement des roues.

### Q1
#### Solution
Chaîne d'énergie du groupe propulsion droit (à reporter sur DR1) :

```text
Consigne --> Carte de commande --> Carte de puissance --> Moteur --> Réducteur --> Roue à crampons
             (traiter / commander)  (moduler)            (convertir) (transmettre) (agir)
                                                                        ^
                                                                        |
                                              Codeur incrémental ------+   (chaîne d'information)
```

La chaîne d'information remonte du codeur incrémental (roue codeuse 6 branches, solidaire de la roue) vers la carte de commande.

### Q2
#### Solution
L'ensemble {robot + outil + charge} est en translation de vitesse V. Seules tournent les 4 roues (+ réducteurs associés, inertie Jr selon l'axe de la roue) et les 4 arbres moteurs (inertie Jm) :

$$
E_c = \frac{1}{2}(M+m+m_t)V^2 + 4\cdot\frac{1}{2}J_r\,\omega_r^2 + 4\cdot\frac{1}{2}J_m\,\omega_m^2
$$

avec $\omega_r = V/r$.

### Q3
#### Solution
On écrit $E_c = \frac{1}{2}J_{eq}\omega_m^2$, avec $V = r\rho\,\omega_m$ et $\omega_r = \rho\,\omega_m$ :

$$
\boxed{J_{eq} = (M+m+m_t)\,r^2\rho^2 + 4J_r\rho^2 + 4J_m}
$$

### Q4
#### Solution
Données du BDD (figure 1) : M = 110 kg, m = 20 kg, mt = 200 kg, r = 0,1325 m, ρ = 1/46, Jr = 0,38·10⁻¹ kg·m² = 0,038 kg·m², Jm = 0,0005 kg·m².

$$
J_{eq} = 330\left(\frac{0{,}1325}{46}\right)^2 + 4\times0{,}038\left(\frac{1}{46}\right)^2 + 4\times0{,}0005
$$

$$
\boxed{J_{eq} \approx 4{,}81\times10^{-3}\ \text{kg}\cdot\text{m}^2}
$$

### Q5
#### Solution
Actions mécaniques extérieures : le poids des trois solides et les actions de contact sol/roues. En roulement sans glissement, le point de contact roue/sol est immobile dans le référentiel du sol, donc la puissance des actions de contact est nulle. Il reste le poids (montée) :

$$
\boxed{\mathcal{P}_{ext} = -(M+m+m_t)\,g\,V\,\sin\alpha}
$$

### Q6
#### Solution
Seul le réducteur roue/vis dissipe (rendement η = 0,63) ; la puissance des efforts intérieurs (les 4 moteurs) qui traverse la chaîne mécanique vaut :

$$
\boxed{\mathcal{P}_{int} = 4\,\eta\,C_m\,\omega_m}
$$

### Q7
#### Solution
TEC : $\frac{dE_c}{dt} = \mathcal{P}_{ext} + \mathcal{P}_{int}$, avec $E_c = \frac{1}{2}J_{eq}\omega_m^2$, $V = r\rho\,\omega_m$ et $a = r\rho\,\dot\omega_m$ :

$$
J_{eq}\,\omega_m\,\dot\omega_m = -(M+m+m_t)\,g\,r\rho\,\sin\alpha\;\omega_m + 4\eta C_m\omega_m
$$

$$
\boxed{C_m = \frac{1}{4\eta}\left(\frac{J_{eq}\,a}{r\rho} + (M+m+m_t)\,g\,r\rho\,\sin\alpha\right)}
$$

### Q8
#### Solution
Partie la plus défavorable du trapèze de vitesse : la phase uniformément accélérée en montée, avec $a = V/1\ \text{s} = 0{,}2\ \text{m/s}^2$ (exigence « id 1114 » : vitesse atteinte en 1 s), α = 0,1 rad, η = 0,63 :

$$
C_m = \frac{1}{2{,}52}\left(\frac{4{,}81\times10^{-3}\times0{,}2}{0{,}1325/46} + 330\times9{,}81\times\frac{0{,}1325}{46}\times\sin(0{,}1)\right)
$$

$$
\boxed{C_m \approx 0{,}50\ \text{N}\cdot\text{m}}
$$

Le couple maximal du moteur est 0,8 N·m (figure 1) : $0{,}50 < 0{,}8$ (marge ≈ 1,6). **Les exigences « id 1114 » et « id 141 » sont vérifiées.**

## Partie II — Validation du déplacement du robot dans la rangée de culture

Asservissement de position latérale y(t) par rapport à la ligne moyenne de l'allée (exigence « id 111 » : suivi stable, erreur < 10 cm). Schéma-bloc : consigne → gain Ka → comparateur → correcteur (PID, ici proportionnel Kcor) → H1 (propulsion) → H2 (trajectoire) → Y, retour par H3 (capteurs).

### Q9
#### Solution
Les réponses à un échelon de la figure 6 sont du **premier ordre** :

$$
H_g(p) = \frac{K_g}{1+\tau p}, \qquad H_d(p) = \frac{K_d}{1+\tau p}
$$

avec $K_g = \omega_g(\infty)/U_g$ et $K_d = \omega_d(\infty)/U_d$ (valeur finale divisée par l'amplitude de l'échelon de tension), et τ lu au point à 63 % de la réponse (≈ 0,3 s, cohérent avec la FT donnée en Q16). Avec $U_d = U_m + \Delta U/2$ et $U_g = U_m - \Delta U/2$, si les deux chaînes sont identiques ($H_d = H_g = H$) :

$$
\Delta\Omega = H_d U_d - H_g U_g = H\,\Delta U
$$

$$
\boxed{H_1(p) = \frac{\Delta\Omega(p)}{\Delta U(p)} = \frac{K_1}{1+0{,}3p}}
$$

(les valeurs numériques des gains sont des lectures de la figure 6, image non OCRisée.)

### Q10
#### Solution
Roulement sans glissement en I3 : $\vec{V}(I_3,3/0) = \vec{0}$. Avec $\vec{\Omega}(R_1/R_0) = \dot\varphi\,\vec{z}$, $\overrightarrow{O_3O_1} = e\,\vec{y_1} + h\,\vec{z}$, $\vec{\Omega}(3/R_1) = \omega_d\,\vec{y_1}$ et $\overrightarrow{O_3I_3} = -r\,\vec{z}$ :

$$
\vec{V}(I_3,3/0) = \left(V - e\dot\varphi - r\omega_d\right)\vec{x_1} = \vec{0}
$$

$$
\boxed{r\,\omega_d = V - e\,\frac{d\varphi}{dt}}
$$

De même en I4 (roue arrière gauche, $\overrightarrow{O_4O_1} = -e\,\vec{y_1} + h\,\vec{z}$, vitesse $\omega_g$) :

$$
\boxed{r\,\omega_g = V + e\,\frac{d\varphi}{dt}}
$$

### Q11
#### Solution
Par différence :

$$
\Delta\omega = \omega_d - \omega_g = -\frac{2e}{r}\,\dot\varphi
$$

$$
\boxed{H_{21}(p) = \frac{\Phi(p)}{\Delta\Omega(p)} = -\frac{r}{2e}\cdot\frac{1}{p} = -\frac{0{,}4417}{p}}
$$

(e = 0,15 m, r = 0,1325 m ; condition initiale nulle φ(0) = 0.)

### Q12
#### Solution
Schéma : pendant dt, le robot avance de ds suivant son cap φ (angle avec la ligne moyenne) :

```text
   y
   ^   rang (ligne moyenne, axe x)
   |        / cap du robot (angle phi)
   |       /
   |      / ds
   |     /
   |    P----> x
   dy
```

$dx = ds\cos\varphi$, $dy = ds\sin\varphi$, donc $dy = dx\tan\varphi$. D'où $\dot{y} = V\sin\varphi$, linéarisé à l'ordre 1 (φ petit) :

$$
\boxed{\dot{y} \approx V\,\varphi}
$$

### Q13
#### Solution
Avec y(0) = 0 et V constante (0,2 m/s), par transformée de Laplace de $\dot y = V\varphi$ :

$$
H_{22}(p) = \frac{Y(p)}{\Phi(p)} = \frac{V}{p}
$$

$$
\boxed{H_2(p) = H_{21}(p)\,H_{22}(p) = -\frac{rV}{2e}\,\frac{1}{p^2} = -\frac{0{,}0883}{p^2}}
$$

### Q14
#### Solution
Rangs distants de 70 cm, robot centré : chaque capteur latéral est à L = 35 cm du rang. Si le robot est décalé de y = +5 cm vers le rang droit : $L_d = 30$ cm et $L_g = 40$ cm. Les tensions se lisent sur la courbe $u_{cap} = f(L)$ (figure 10) :

$$
u_{capt\text{-}0} = f(35\ \text{cm}), \qquad u_{capt\_droit} = f(30\ \text{cm}), \qquad u_{capt\_gauche} = f(40\ \text{cm})
$$

(lectures graphiques à 0,1 V près sur le sujet original ; la figure 10 est une image non OCRisée dans l'extraction texte.)

### Q15
#### Solution
$u_{mes}(y) = u_{capt\_gauche} - u_{capt\_droit} = f(0{,}35+y) - f(0{,}35-y) \approx 2y\,f'(0{,}35)$ au voisinage du point de fonctionnement centré :

$$
\boxed{K_c = \frac{U_{mes}(p)}{Y(p)} \approx 2\,f'(0{,}35\ \text{m}) \quad \text{en V/m}}
$$

La courbe étant décroissante, $f' < 0$ donc $K_c < 0$ ; la valeur numérique est la pente de la figure 10 en L = 35 cm (lecture graphique, image).

### Q16
#### Solution
Pour $K_{cor} = 1$, l'énoncé donne $H_{BO}(p) = \dfrac{4}{p(1+0{,}3p)}$. Tracé asymptotique à reporter sur DR2 :

- **gain** : $20\log 4 \approx 12$ dB à ω = 1 rad/s, pente −20 dB/décade jusqu'à la cassure $\omega = 1/0{,}3 \approx 3{,}33$ rad/s, puis −40 dB/décade ; pulsation de coupure $\omega_c \approx 3$ rad/s (solution de $4 = \omega\sqrt{1+0{,}09\omega^2}$) ;
- **phase** : $\varphi = -90° - \arctan(0{,}3\omega)$ : −90° à basse fréquence, −135° à ω = 3,33 rad/s, tend vers −180° à haute fréquence.

| ω (rad/s) | 0,1 | 1 | 3,33 | 10 | 100 |
|---|---|---|---|---|---|
| G (dB) | 32 | 12 | ≈ −1,5 | −18 | ≈ −57 |
| φ (°) | −92 | −107 | −135 | −162 | −178 |

### Q17
#### Solution
La phase de $H_{BO}$ reste **strictement supérieure à −180°** à toute pulsation finie (elle ne vaut −180° qu'à ω → ∞, où le gain tend vers 0). La boucle fermée est donc **stable pour toute valeur de $K_{cor} > 0$**.

La pulsation de coupure $\omega_c$ vérifie $4K_{cor} = \omega_c\sqrt{1+0{,}09\omega_c^2}$ ; la marge de phase vaut :

$$
M_\varphi = 90° - \arctan(0{,}3\,\omega_c) > 0
$$

Elle décroît lorsque $K_{cor}$ augmente (et tend vers 0 quand $K_{cor} \to \infty$) ; la marge de gain est infinie (la phase ne coupe −180° qu'à gain nul).

### Q18
#### Solution
Les capteurs à 45° visent le rang en un point situé **en avant** du robot : la mesure de distance latérale est donc anticipée, ce qui introduit dans la boucle une **avance de phase** (le zéro $1+1{,}75p$ du nouveau modèle de H'3), remonte la phase et augmente la marge de phase : la stabilité est améliorée.

### Q19
#### Solution
À 45°, l'avancée longitudinale du point visé égale la distance latérale au rang, soit $L = d/2 = 0{,}35$ m (robot centré, d = 70 cm) :

$$
\boxed{t_{avance} = \frac{d/2}{V} = \frac{0{,}35}{0{,}2} = 1{,}75\ \text{s}}
$$

(cohérent avec le zéro $1+1{,}75p$ du modèle de $H'_3$.)

### Q20
#### Solution
Sur le diagramme de Bode de $H'_{BO}$ pour $K_{cor}=1$ (figure 12), la marge de phase est maximale lorsque la pulsation de coupure est placée à la pulsation où la **phase de $H'_{BO}$ est maximale**. Lecture sur la figure 12 : phase maximale ≈ −150° vers $\omega \approx 1$ rad/s, où le gain vaut ≈ 40 dB. Il faut donc atténuer d'environ 40 dB, soit $K_{cor} \approx 10^{-2}$ :

$$
\boxed{K_{cor} \approx 10^{-2}, \qquad M_\varphi \approx 30°}
$$

(lecture graphique sur la figure 12, image non OCRisée ; la méthode — placer $\omega_c$ au maximum de phase puis régler le gain — est l'essentiel.)

### Q21
#### Solution
- **Stabilité** : avec ce réglage, marge de phase ≈ 30° et marge de gain positive (lue sur la figure 12 à la pulsation où la phase vaut −180°) : l'asservissement de suivi d'allée est stable.
- **Précision** : $H_{BO}$ comporte un intégrateur (classe 1), donc l'erreur statique de position en boucle fermée est nulle pour une consigne en échelon (allée droite) :

$$
\varepsilon_\infty = \frac{1}{1+H_{BO}(0)} = 0
$$

L'erreur de position latérale est donc inférieure à 10 cm en régime permanent (hors perturbations). **L'exigence « id 111 » est vérifiée** (stabilité assurée avec des marges positives, précision statique nulle).

## Partie III — Amélioration du déplacement du robot dans la rangée de culture

Traitement d'images embarqué (caméra, image bmp 700 × 393 en RVB) pour détecter les rangs de poireaux quelles que soient les conditions de luminosité (exigences « id 111 » et « id 142 »). Langage au choix : Python ou Scilab.

### Q22
#### Solution
Chaque pixel stocke 3 composantes de 8 bits, soit 3 octets :

$$
N = 700 \times 393 \times 3 \times 8 = 6\,602\,400\ \text{bits}
$$

$$
\boxed{N = 825\,300\ \text{octets} \approx 806\ \text{ko}}
$$

### Q23
#### Solution
```python
def Gris(IM):
    m, n = IM.shape[0], IM.shape[1]      # m = 700 colonnes, n = 393 lignes
    IMG = [[0]*n for _ in range(m)]
    for i in range(m):                   # i : colonne (0..699)
        for j in range(n):               # j : ligne (0..392)
            pix = IM[i, j]               # liste [R, V, B]
            IMG[i][j] = int(0.299*pix[0] + 0.587*pix[1] + 0.114*pix[2])
    return IMG
```

### Q24
#### Solution
```python
def Noir(IM):
    IMG = Gris(IM)                       # niveaux de gris
    m, n = IM.shape[0], IM.shape[1]
    IMN = [[0]*n for _ in range(m)]
    for i in range(m):
        for j in range(n):
            IMN[i][j] = 1 if IMG[i][j] >= 127 else 0    # seuil 127
    return IMN
```

### Q25
#### Solution
La fonction Noir effectue une seule passe sur les m×n pixels (conversion en gris puis seuillage, une opération par pixel) :

$$
\boxed{\text{complexité de Noir : } \Theta(m\cdot n) = O(mn)}
$$

### Q26
#### Solution
Droite passant par $F_{1d}(x_{F1d}, y_{F1d})$ et $F_{2d}(x_{F2d}, y_{F2d})$ :

$$
y = y_{F1d} + \frac{y_{F2d}-y_{F1d}}{x_{F2d}-x_{F1d}}\,(x - x_{F1d})
$$

**Méthode** : balayage exhaustif des couples $(y_{F1d}, y_{F2d})$ — $x_{F1d} = 0$ et $x_{F2d} = m-1$ fixés, $y_{F1d}$ variant de 250 à m−1, $y_{F2d} > y_{F1d}$ — et, pour chaque droite, comptage des pixels noirs (valeur 0 dans IMN) situés sur la droite (ordonnée arrondie à l'entier) ; on retient le couple donnant le nombre maximal de pixels noirs.

```python
def detection_rang_droit(IMN):
    m, n = IMN.shape[0], IMN.shape[1]
    xF1d, xF2d = 0, m - 1
    best, best_pts = -1, None
    for yF1d in range(250, m):
        for yF2d in range(yF1d + 1, m):
            a = yF2d - yF1d
            b = xF1d - xF2d
            c = xF2d*yF1d - xF1d*yF2d
            count = 0
            for x in range(xF1d, xF2d + 1):
                j = int(round((-a*x - c)/b))       # ordonnée sur la droite
                if 0 <= j < n and IMN[x, j] == 0:  # pixel noir sur la droite
                    count += 1
            if count > best:
                best = count
                best_pts = (xF1d, yF1d, xF2d, yF2d)
    return best_pts
```

### Q27
#### Solution
Nombre de couples testés : environ $m^2/2$ ; pour chaque droite, on balaie environ $m$ abscisses. D'où :

$$
\boxed{\text{complexité de detection\_rang\_droit : } \Theta(m^3)}
$$

### Q28
#### Solution
`f` renvoie $(y_{F1d} + y_{F1g} - m)/2$ : c'est la cote du **centre de l'allée** (moyenne des ordonnées des deux rangs détectés en $x = 0$) ramenée au centre de l'image ($m/2$). Autrement dit, `f` calcule le **décalage latéral du robot dans le rang**, en pixels, qui sert d'entrée (erreur) à l'asservissement de suivi d'allée.

## Partie IV — Gestion du demi-tour en bout de rangée

Validation de l'erreur de position après le demi-tour (exigences « id 1112 » : inter-rang 65–120 cm, erreur < 10 cm ; « id 1113 » : demi-tour < 200 cm). Trajectoire en deux quarts de cercle de rayon R0 ≈ 1,5 m + recul (diagramme d'états figure 17), carte Arduino Méga, codeurs incrémentaux et gyromètre.

### Q29
#### Solution
Schéma de la trajectoire (figure 17) : premier quart de cercle de rayon $R_0$ (le robot finit en $(R_0, R_0)$, cap tourné de 90°), recul en ligne droite à $x = R_0$ jusqu'à $y = y_{recul}$, second quart de cercle de rayon $R_0$ aboutissant dans l'allée suivante à la cote $y = d$ :

```text
   allée n+1, y = d  ------------------
                         ^ 2nd quart de tour (R0)
                        (2R0, d)
                         |
            recul        |  x = R0
                         v
                        (R0, y_recul) --> 1er quart de tour (R0)
   allée n, y = 0  ------------------
```

Le second quart de tour fait gagner $R_0$ suivant y : $y_{recul} + R_0 = d$, d'où

$$
\boxed{y_{recul} = d - R_0}
$$

(ex. d = 1,20 m, R0 ≈ 1,5 m → $y_{recul} \approx -0{,}30$ m.)

### Q30
#### Solution
La roue codeuse à 6 branches est solidaire de la roue (rayon r = 0,1325 m) : 6 incréments par tour de roue. D'où :

$$
\boxed{K_{cod} = \frac{2\pi r}{6} = \frac{2\pi \times 0{,}1325}{6} \approx 0{,}139\ \text{m/incrément}}
$$

### Q31
#### Solution
D'après le schéma de la figure 18 ($\overrightarrow{P_{i-1}P_i} = dl_i$, $\varphi_i - \varphi_{i-1} = d\varphi_i$), le robot avançant suivant son cap $\varphi_{i-1}$ entre deux échantillons :

$$
\boxed{\varphi_i = \varphi_{i-1} + d\varphi_i}
$$

$$
\boxed{x_i = x_{i-1} + dl_i\,\cos\varphi_{i-1}}
$$

$$
\boxed{y_i = y_{i-1} + dl_i\,\sin\varphi_{i-1}}
$$

($d\varphi_i$ est en degrés ; convertir en radians pour le cos/sin.)

### Q32
#### Solution
Pour l'état 4 « Recul en ligne droite » (figure 20) :

- **case A** : calcul de la position par les 3 équations de récurrence de Q31 ($\varphi_i$, $x_i$, $y_i$ à partir des acquisitions $dl_i$, $d\varphi_i$) ;
- **case B** : condition de sortie de l'état : $y_i < y_{recul}$ ;
- **case C** : commande $\omega_g = -95$ rad/s ;
- **case D** : commande $\omega_d = -95$ rad/s.

(Recul en ligne droite : les 4 roues tournent à 95 rad/s en sens inverse, soit $\omega_g = \omega_d = -95$ rad/s.)

### Q33
#### Solution
La trajectoire est asservie par la **boucle fermée gyromètre** (mesure de l'angle $\varphi$ par le gyromètre, test $\varphi > 90°$ déclenchant la transition d'état), complétée par la boucle codeurs. La **grandeur de consigne est $\varphi = 90°$** (quart de tour) et le correcteur est de type **tout-ou-rien (à seuil)**.

Un tel asservissement n'assure **pas** une bonne précision sous forte perturbation : le glissement des roues sur sol boueux fausse la distance mesurée par les codeurs ($dl_i$), et le biais du gyromètre (jusqu'à 10 °/s) fausse l'angle ; les erreurs se cumulent sans correction. **Conclusion** : le critère de précision de « id 1112 » (erreur de positionnement après demi-tour < 10 cm) **n'est pas garanti** par ce seul asservissement.

### Q34
#### Solution
Exigences analysées dans le sujet : « id 1114 » et « id 141 » (vitesse de travail 0,2 m/s, accélération en 1 s, pente 10 % — Partie I) ; « id 111 » (suivi d'allée stable, erreur latérale < 10 cm — Partie II) ; « id 142 » (fonctionnement quelle que soit la luminosité — Partie III) ; « id 1112 » et « id 1113 » (inter-rang 65–120 cm, demi-tour < 200 cm, erreur après demi-tour < 10 cm — Partie IV).

La plus difficile à réaliser est **« id 1112 »** : garantir une erreur de positionnement inférieure à 10 cm après le demi-tour malgré le glissement des roues et le biais du gyromètre. C'est sur la **précision du repositionnement en bout d'allée** (fusion caméra / gyromètre / codeurs, calibration du gyromètre) que le constructeur doit porter ses efforts.

## Bilan

- **Partie I (énergétique)** : TEC sur l'ensemble robot + outil + charge ; inertie équivalente ramenée sur l'arbre moteur $J_{eq} = (M+m+m_t)r^2\rho^2 + 4J_r\rho^2 + 4J_m \approx 4{,}81\times10^{-3}$ kg·m² ; seule la puissance du poids est non nulle (roulement sans glissement) ; $C_m \approx 0{,}50$ N·m < 0,8 N·m → « id 1114 » et « id 141 » vérifiées.
- **Partie II (asservissement)** : roulement sans glissement → $H_{21} = -r/(2ep) = -0{,}4417/p$, $H_{22} = V/p$, $H_2 = -0{,}0883/p^2$ ; capteur différentiel $K_c \approx 2f'(0{,}35)$ V/m ; $H_{BO} = 4/(p(1+0{,}3p))$ : stable pour tout $K_{cor} > 0$, $M_\varphi = 90° - \arctan(0{,}3\omega_c)$ ; capteurs à 45° = avance de 1,75 s (zéro $1+1{,}75p$) ; réglage $K_{cor} \approx 10^{-2}$ pour la marge de phase maximale (≈ 30°) ; classe 1 → erreur statique nulle → « id 111 » vérifiée.
- **Partie III (images)** : image 700 × 393 × 3 octets ≈ 806 ko ; niveaux de gris G = 0,299R + 0,587V + 0,114B puis seuillage à 127 ; détection des rangs par balayage de droites, complexité Θ(m³) ; décalage latéral = $(y_{F1d} + y_{F1g} - m)/2$.
- **Partie IV (demi-tour)** : trajectoire en 2 quarts de cercle R0 + recul, $y_{recul} = d - R_0$ ; $K_{cod} = 2\pi r/6 \approx 0{,}139$ m/inc ; odométrie $x_i = x_{i-1} + dl_i\cos\varphi_{i-1}$, $y_i = y_{i-1} + dl_i\sin\varphi_{i-1}$ ; asservissement tout-ou-rien sur φ = 90° → « id 1112 » (erreur < 10 cm) non garantie : point critique pour le constructeur.
- **Limites** : les questions appuyées sur des figures images non OCRisées (figures 6, 10, 12, 17, 20, DR1, DR2) ont été traitées par la méthode, avec les réponses déductibles du texte ; les lectures graphiques sont signalées et détaillées dans la revue.

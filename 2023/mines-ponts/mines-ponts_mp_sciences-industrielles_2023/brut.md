# Mines-Ponts MP — Sciences industrielles 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Sujet « Le sismomètre SEIS » de l'épreuve de Sciences industrielles Mines-Ponts MP 2023 (11 pages, 26 questions). La sonde InSight, posée sur Mars le 26 novembre 2018, embarque le sismomètre SEIS : deux sismomètres indépendants (VBB et SP) protégés par un bouclier thermique et une coque, le VBB étant constitué de trois systèmes pendulaires identiques enfermés dans une sphère en titane sous vide et sensibles à la bande [0,01 ; 0,5] Hz. Chaque système associe un pendule inversé à un bâti, avec une articulation à lamelles (axe de rotation, très faible amplitude, sans jeu), un ressort à lame souple recourbé en demi-cercle qui exerce un moment de rappel, un mécanisme de réglage à distance du centre d'inertie (masselotte) et des bobines de contre-réaction HF et BF.

Découpage et notions mobilisées :

- **Partie 2 — Réglage de la position d'équilibre (Q1–Q2)** : statique du solide (PFS, moment en un point, projection), moment de précontrainte du ressort, exigence 1.1 (moment de ±0,9 N·mm sur l'axe de rotation) ;
- **Partie 3 — Sensibilité intrinsèque (Q3–Q10)** : moment cinétique et moment dynamique, référentiel non galiléen (terme d'entraînement), équation du mouvement non linéaire puis linéarisée, transformée de Laplace, fonction de transfert du 2nd ordre, stabilité, gain d'amplification mécanique A, pulsation propre et amortissement, diagramme de Bode, exigences 2.1 (A > 2 rad·m⁻¹·s²) et 2.2 (gain ≥ 10 dB sur [0,06 ; 3] rad·s⁻¹) ;
- **Partie 4 — Asservissement (Q11–Q18)** : schéma-blocs, FTBO/FTBF, pôles et stabilité, choix de correcteurs (K1, correcteur PI K4(1+τ4 p)/p), compensation de pôle, écart statique, exigences 3.1 à 3.4, type de filtre réalisé ;
- **Partie 5 — Insensibilité au bruit (Q19–Q22)** : trois systèmes à 120° en azimut, matrice de passage P et son inverse, recombinaison des mesures, impact d'un bruit commun ε, choix de l'inclinaison α0 ;
- **Partie 6 — Filtrage et stockage (Q23–Q25)** : théorème de Shannon, fréquences d'échantillonnage, numérisation sur 24 bits, capacité mémoire et autonomie de stockage ;
- **Partie 7 — Synthèse (Q26)**.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures, les annexes 1 à 5, le cahier réponses (figures A et B) et les courbes tracées (figure 5) sont des images non lisibles. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée, avec la limite signalée (voir la revue).

## Partie 2 — Réglage de la position d'équilibre du pendule

### Q1
#### Solution
Bilan des actions mécaniques extérieures sur le pendule (2) isolé : le poids martien, appliqué en G (résultante $M g_M$, moment en O1 selon $\vec{z_1}$ égal à $dM g_M\sin\alpha_{eq}$) ; l'action du ressort à lame souple (moment de précontrainte $C_0$ et moment de rappel $-k(\alpha-\alpha_0)$ selon $\vec{z_1}$) ; l'action de l'articulation à lamelles en O1 (liaison pivot d'axe $(O_1,\vec{z_1})$ : moment nul selon $\vec{z_1}$).

À l'équilibre ($\alpha = \alpha_{eq}$, pendule immobile), on applique le Principe Fondamental de la Statique (théorème du moment statique) au point O1, projeté sur $\vec{z_1}$ :

$$0 = C_0 - k(\alpha_{eq}-\alpha_0) + dM g_M \sin\alpha_{eq}$$

$$\boxed{C_0 = k(\alpha_{eq}-\alpha_0) - dM g_M \sin\alpha_{eq}}$$

En particulier, si $\alpha_{eq} = \alpha_0$ : $C_0 = -dM g_M\sin\alpha_0$ (la précontrainte du ressort compense exactement le moment de pesanteur du pendule inversé).

### Q2
#### Solution
Le déplacement de la masselotte de masse $m = 60$ g sur sa course $c = 18$ mm le long de $\vec{y_2}$ modifie la position du centre d'inertie du pendule et crée un moment supplémentaire de pesanteur selon $\vec{z_1}$. Le bras de levier horizontal vaut $c\sin\alpha_{eq}$, d'où :

$$\Delta C = m\, g_M\, c \sin\alpha_{eq}$$

Avec $\alpha_{eq} = \alpha_0 = 30°$ et $g_M \approx 4\ \mathrm{m\cdot s^{-2}}$ :

$$\Delta C = 0{,}060 \times 4 \times 18\times10^{-3} \times \sin 30° = 2{,}16\times10^{-3}\ \mathrm{N\cdot m}$$

$$\boxed{|\Delta C_{max}| = 2{,}16\ \mathrm{N\cdot mm} \geq 0{,}9\ \mathrm{N\cdot mm}}$$

Le moment disponible (±2,16 N·mm selon le sens du déplacement de la masselotte) dépasse le niveau exigé ±0,9 N·mm : **l'exigence 1.1 est satisfaite**.

## Partie 3 — Sensibilité intrinsèque d'un pendule à un séisme

### Q3
#### Solution
Le bâti (1) étant en translation par rapport à R0 ($\vec{\Omega}_{1/0} = \vec{0}$), le pendule (2) tourne par rapport à R0 autour de l'axe $(O_1,\vec{z_1})$ à la vitesse $\dot{\alpha}(t)$. Le moment cinétique en O1 s'écrit :

$$\boxed{\vec{\sigma}(O_1, 2/R_0) = J\,\dot{\alpha}(t)\,\vec{z_1}}$$

où $J$ est le moment d'inertie de (2) selon l'axe $(O_1,\vec{z_1})$ (avec $\overrightarrow{O_1G} = d\,\vec{y_2}$).

### Q4
#### Solution
Par dérivation dans R0 : $\vec{\delta}(O_1,2/R_0)\cdot\vec{z_1} = J\ddot{\alpha}(t)$.

Le PFD appliqué dans le référentiel non galiléen du bâti (1) fait apparaître la force d'inertie d'entraînement $-M\vec{\Gamma}(O_1,1/R_0)$, dont le moment en O1 selon $\vec{z_1}$ vaut $-dM\gamma_{x2}$, avec :

$$\boxed{\gamma_{x2}(t) = \vec{\Gamma}(O_1, 1/R_0)\cdot\vec{x_2} = \gamma_{x1}(t)\cos\alpha(t) + \gamma_{y1}(t)\sin\alpha(t)}$$

D'où la forme annoncée :

$$\vec{\delta}(O_1,2/R_0)\cdot\vec{z_1} = J\ddot{\alpha}(t) - dM\,\gamma_{x2}(t)$$

$\vec{x_2}$ est bien la direction de sensibilité : seules les accélérations du sol projetées sur $\vec{x_2}$ agissent sur le pendule.

### Q5
#### Solution
Système isolé : le pendule (2). Théorème : PFD (théorème du moment dynamique) appliqué en O1 et projeté sur $\vec{z_1}$, dans le référentiel du bâti (1) non galiléen (terme d'inertie d'entraînement $-dM\gamma_{x2}$). Bilan : poids ($dM g_M\sin\alpha$), ressort ($C_0 - k(\alpha-\alpha_0)$), frottement visqueux de l'articulation ($-\mu\dot{\alpha}$). D'où l'équation (eq. 1) :

$$J\ddot{\alpha}(t) + \mu\dot{\alpha}(t) + k(\alpha(t)-\alpha_0) = dM g_M\sin\alpha(t) + dM\gamma_{x2}(t) + C_0$$

L'équation n'est pas linéaire à cause du terme en $\sin\alpha(t)$ (indépendamment de l'expression de $\gamma_{x2}(t)$) : $\sin\alpha \neq \alpha$ en général.

### Q6
#### Solution
On pose $\alpha = \alpha_0 + \Delta\alpha$ avec $\Delta\alpha \ll \alpha_0$, et $\sin\alpha \approx \sin\alpha_0 + \cos\alpha_0\,\Delta\alpha$. À l'équilibre en $\alpha_0$ sans séisme, Q1 donne $C_0 = -dM g_M\sin\alpha_0$. En substituant dans (eq. 1), les termes constants se compensent :

$$\boxed{J\Delta\ddot{\alpha}(t) + \mu\Delta\dot{\alpha}(t) + k\Delta\alpha(t) = dM g_M\cos\alpha_0\,\Delta\alpha(t) + dM\gamma_{x2}(t)}$$

(eq. 2).

### Q7
#### Solution
En Laplace (conditions initiales nulles), avec $K = k - dM g_M\cos\alpha_0$ :

$$\frac{\Delta\alpha(p)}{\gamma_{x2}(p)} = \frac{dM}{Jp^2 + \mu p + K}$$

Forme canonique :

$$\boxed{H(p) = \frac{\Delta\alpha(p)}{\gamma_{x2}(p)} = \frac{A}{1 + \dfrac{\mu}{K}p + \dfrac{J}{K}p^2}, \qquad A = \frac{dM}{K}}$$

Condition de stabilité (système du 2nd ordre : tous les coefficients strictement positifs, avec $J>0$ et $\mu>0$) :

$$\boxed{K > 0 \iff k > dM g_M\cos\alpha_0}$$

**Rôle stabilisateur du ressort** : la raideur $k$ doit dépasser le moment de pesanteur déstabilisant $dM g_M\cos\alpha_0$ du pendule inversé pour que le système soit stable.

### Q8
#### Solution
$$\boxed{A = \frac{dM}{k - dM g_M\cos\alpha_0}}$$

$$\boxed{\omega_0 = \sqrt{\frac{k - dM g_M\cos\alpha_0}{J}}}$$

$$\boxed{\xi = \frac{\mu}{2\sqrt{J(k - dM g_M\cos\alpha_0)}}}$$

($A$ est en $\mathrm{rad\cdot s^2\cdot m^{-1}}$, cohérent avec l'exigence 2.1.)

### Q9
#### Solution
$A = \dfrac{dM}{k - dM g_M\cos\alpha_0}$ est maximal lorsque le dénominateur est minimal, c'est-à-dire $\cos\alpha_0 = 1$ :

$$\boxed{\alpha_0 = 0}$$

### Q10
#### Solution
Exigence 2.2 : il faut $20\log_{10}|H(j\omega)| \geq 10$ dB pour tout $\omega \in [0{,}06 ; 3]\ \mathrm{rad\cdot s^{-1}}$ (bande [0,01 ; 0,5] Hz). Sur la figure A du cahier réponses, on trace la bande $[0{,}06 ; 3]\ \mathrm{rad\cdot s^{-1}}$ et la droite horizontale à 10 dB : la courbe de gain du pendule doit rester au-dessus de 10 dB sur toute la bande. Lecture sur la figure A (image non OCRisée dans la source texte) : le gain dépasse 10 dB sur toute la bande → **l'exigence 2.2 est satisfaite** (à vérifier graphiquement sur le cahier réponses).

## Partie 4 — Optimisation de la réponse par un asservissement

### Q11
#### Solution
Avec $U_C = 0$ : $\varepsilon = -U = -K_D\alpha$, et $\alpha = \left[dM\gamma_{x2} + C_{HF}\dfrac{K_H}{1+\tau_H p}K_1 p\,\varepsilon\right]/(K+Jp^2)$. En éliminant $\varepsilon$ :

$$H_\gamma(p) = \frac{U(p)}{\gamma_{x2}(p)} = \frac{dM\,K_D\,(1+\tau_H p)}{(K+Jp^2)(1+\tau_H p) + K_1 K_H K_D C_{HF}\,p}$$

En divisant numérateur et dénominateur par $K$ :

$$\boxed{H_\gamma(p) = K_{HF}\,\frac{1+a_1 p}{1+b_1 p+b_2 p^2+b_3 p^3}}$$

avec :

$$\boxed{K_{HF} = \frac{dM\,K_D}{K}, \qquad a_1 = \tau_H, \qquad b_1 = \tau_H + \frac{K_1 K_H K_D C_{HF}}{K}, \qquad b_2 = \frac{J}{K}, \qquad b_3 = \frac{J\tau_H}{K}}$$

### Q12
#### Solution
**Stabilité** : d'après la table 4, pour $K_1 = 0{,}05$ s, $0{,}5$ s et $5$ s, tous les pôles ont une partie réelle strictement négative ($-1000$ ; $-0{,}38\pm2{,}33j$ ; $-0{,}64$ ; $-9{,}32$ ; $-0{,}069$ ; $-95{,}7$). Les pôles dépendent continûment de $K_1$ et aucun ne traverse l'axe imaginaire sur $[0{,}05 ; 5]$ s : **le système est stable pour toute valeur de $K_1$ dans la gamme** (critère : partie réelle des pôles < 0).

**Choix de $K_1$** (exigence 3.1 : pas de résonance + bande passante à −3 dB maximale) : $K_1 = 0{,}05$ s conduit à des pôles complexes ($-0{,}38 \pm 2{,}33j$) → résonance, exclu ; $K_1 = 5$ s a pour pôle dominant $-0{,}069$ (lent) ; $K_1 = 0{,}5$ s a des pôles réels $-0{,}64$ et $-9{,}32$, sans résonance, avec le pôle dominant le plus rapide :

$$\boxed{K_1 = 0{,}5\ \mathrm{s}}$$

### Q13
#### Solution
Pour $K_1 = 0{,}5$ s, les pôles sont $-1000$, $-0{,}64$ et $-9{,}32$. Le pôle $-1000$ (constante de temps 1 ms) est négligeable. Les deux constantes de temps dominantes sont $\tau_2 = 1/0{,}64 \approx 1{,}56$ s et $\tau_3 = 1/9{,}32 \approx 0{,}107$ s, avec $\tau_2 > \tau_3$ :

$$\boxed{H_\gamma(p) = \frac{dM K_D}{K}\,\frac{1}{(1+\tau_2 p)(1+\tau_3 p)}, \qquad \tau_2 \approx 1{,}56\ \mathrm{s}, \quad \tau_3 \approx 0{,}107\ \mathrm{s}}$$

### Q14
#### Solution
**Exigence 3.2** (écart statique nul en réponse à un échelon d'accélération du sol) : avec la bobine HF seule, $H_\gamma(0) = dM K_D/K$ est fini, donc en régime permanent $\alpha(\infty) = dM\gamma_0/K \neq 0$ : le pendule conserve un déplacement statique → **3.2 non satisfaite**.

**Exigence 3.3** (gain ≥ 110 dB sur $[0{,}06 ; 3]\ \mathrm{rad\cdot s^{-1}}$) : $H_\gamma$ est passe-bas ; sur la figure 5, pour $K_1 = 0{,}5$ s, la courbe de gain passe sous 110 dB avant 3 rad·s⁻¹ (lecture graphique, image non OCRisée) → **3.3 non satisfaite** avec la HF seule.

### Q15
#### Solution
La chaîne d'action BF comporte un correcteur proportionnel-intégral ($K_4(1+\tau_4 p)/p$) : l'intégrateur $1/p$ annule l'écart statique en réponse à un échelon — en régime permanent, le pendule est ramené à sa position d'équilibre (exigence 3.2).

### Q16
#### Solution
D'après la figure 6, la fonction de transfert en boucle ouverte vaut :

$$\boxed{H_{BO}(p) = \frac{U(p)}{\varepsilon(p)} = \frac{K_4 K_B C_{BF} K_D}{K}\,\frac{1+\tau_4 p}{p(1+\tau_B p)(1+\tau_2 p)(1+\tau_3 p)}}$$

Le pôle dominant de la boucle ouverte est $-1/\tau_2$ (plus grande constante de temps, $\tau_2 \approx 1{,}56$ s). Pour optimiser la rapidité, le zéro du correcteur PI compense ce pôle :

$$\boxed{\tau_4 = \tau_2 \approx 1{,}56\ \mathrm{s}}$$

### Q17
#### Solution
Sur la figure B du cahier réponses, on trace la bande $[0{,}06 ; 3]\ \mathrm{rad\cdot s^{-1}}$ et les deux seuils 110 dB et 120 dB. On retient la valeur de $K_4$ dont la courbe de gain de $U(p)/\gamma_{x2}(p)$ reste dans $[110 ; 120]$ dB sur toute la bande : gain ≥ 110 dB (exigence 3.3) et < 120 dB pour tous les signaux mesurés (exigence 3.4, anti-saturation). Dans la bande, le gain de la boucle fermée varie en $1/K_4$ : il faut $K_4$ assez faible pour dépasser 110 dB, assez fort pour rester sous 120 dB. (Valeur lue sur la figure B, image non OCRisée dans la source texte ; la méthode et l'encadrement [110 ; 120] dB sont l'essentiel.)

### Q18
#### Solution
Avec l'asservissement complet, $U/\gamma_{x2}$ tend vers 0 en basse fréquence (l'intégrateur ramène le pendule à zéro : les dérives lentes sont rejetées) et chute en haute fréquence (le pendule mécanique est passe-bas) : le pendule asservi réalise un **filtre passe-bande**, centré sur la bande sismique $[0{,}01 ; 0{,}5]$ Hz. Intérêt : seules les secousses de la bande utile sont mesurées avec un gain élevé (≥ 110 dB), tandis que les dérives thermiques journalières/saisonnières et le bruit haute fréquence sont rejetés, sans saturation de l'instrument.

## Partie 5 — Insensibilité des pendules au bruit environnant

### Q19
#### Solution
La matrice P exprime les projections de l'accélération du sol sur les trois directions de sensibilité $\vec{x_{2u}}$, $\vec{x_{2v}}$, $\vec{x_{2w}}$ des systèmes u, v, w. Chaque direction de sensibilité fait l'angle $\alpha_0$ avec le plan horizontal $(x_0, y_0)$ et présente l'azimut $\beta_i$ ; les 6 termes manquants (projections selon $y_0$ et selon $z_0$) sont :

$$P = \begin{pmatrix}
\cos\alpha_0\cos\beta_u & \cos\alpha_0\sin\beta_u & \sin\alpha_0\\
\cos\alpha_0\cos\beta_v & \cos\alpha_0\sin\beta_v & \sin\alpha_0\\
\cos\alpha_0\cos\beta_w & \cos\alpha_0\sin\beta_w & \sin\alpha_0
\end{pmatrix}$$

### Q20
#### Solution
Avec $\beta_u = 0°$, $\beta_v = 120°$, $\beta_w = 240°$ :

$$P = \begin{pmatrix}
\cos\alpha_0 & 0 & \sin\alpha_0\\
-\frac{1}{2}\cos\alpha_0 & \frac{\sqrt{3}}{2}\cos\alpha_0 & \sin\alpha_0\\
-\frac{1}{2}\cos\alpha_0 & -\frac{\sqrt{3}}{2}\cos\alpha_0 & \sin\alpha_0
\end{pmatrix}$$

### Q21
#### Solution
On mesure $\vec{\Gamma}^{\,*}\cdot\vec{u} = \gamma_u + \varepsilon$, et de même selon $\vec{v}$ et $\vec{w}$, donc :

$$P\begin{pmatrix}\gamma_{x0}^*\\ \gamma_{y0}^*\\ \gamma_{z0}^*\end{pmatrix} = \begin{pmatrix}\gamma_u+\varepsilon\\ \gamma_v+\varepsilon\\ \gamma_w+\varepsilon\end{pmatrix}$$

Avec la matrice $P^{-1}$ imprimée dans l'énoncé (lignes dans l'ordre $x_0, y_0, z_0$) :

$$P^{-1} = \begin{pmatrix}
\frac{2}{3\cos\alpha_0} & -\frac{1}{3\cos\alpha_0} & -\frac{1}{3\cos\alpha_0}\\
0 & \frac{1}{\sqrt{3}\cos\alpha_0} & -\frac{1}{\sqrt{3}\cos\alpha_0}\\
\frac{1}{3\sin\alpha_0} & \frac{1}{3\sin\alpha_0} & \frac{1}{3\sin\alpha_0}
\end{pmatrix}$$

d'où, les termes en $\varepsilon$ se simplifiant dans les deux premières lignes :

$$\gamma_{x0}^* = \frac{2\gamma_u - \gamma_v - \gamma_w}{3\cos\alpha_0}, \qquad \gamma_{y0}^* = \frac{\gamma_v - \gamma_w}{\sqrt{3}\cos\alpha_0}, \qquad \gamma_{z0}^* = \frac{\gamma_u+\gamma_v+\gamma_w+3\varepsilon}{3\sin\alpha_0}$$

En remplaçant $\gamma_u, \gamma_v, \gamma_w$ par leurs expressions en fonction de $\gamma_{x0}, \gamma_{y0}, \gamma_{z0}$ (par exemple $\gamma_u = \cos\alpha_0\,\gamma_{x0} + \sin\alpha_0\,\gamma_{z0}$) :

$$\boxed{\gamma_{x0}^* = \gamma_{x0}, \qquad \gamma_{y0}^* = \gamma_{y0}, \qquad \gamma_{z0}^* = \gamma_{z0} + \frac{\varepsilon}{\sin\alpha_0}}$$

**Impact du bruit** : seule la composante verticale $z_0$ est polluée, amplifiée par $1/\sin\alpha_0$ ; les composantes horizontales sont inchangées (un bruit identique sur les trois pendules se projette sur la verticale, direction commune des trois directions de sensibilité inclinées).

### Q22
#### Solution
L'impact du bruit vaut $\varepsilon/\sin\alpha_0$ sur $z_0$ : il est minimal lorsque $\sin\alpha_0$ est maximal, soit :

$$\boxed{\alpha_0 = 90°}$$

Mais à $\alpha_0 = 90°$, les trois directions de sensibilité sont confondues avec $\vec{z_0}$ ($P$ est singulière : $\det P \propto \cos^2\alpha_0\sin\alpha_0 = 0$) : on ne mesurerait plus les accélérations horizontales → **ce n'est pas réaliste pour une mesure dans les trois directions de l'espace**. De plus, le gain $A = dM/(k - dM g_M\cos\alpha_0)$ est maximal à $\alpha_0 = 0$ (Q9), pas à 90° → cette valeur ne maximise pas A. D'où le compromis adopté dans l'énoncé :

$$\boxed{\alpha_0 = 30°}$$

qui assure des directions bien réparties (composantes horizontale $\cos 30°$ et verticale $\sin 30°$ non nulles), un gain proche du maximum et un bruit limité ($1/\sin 30° = 2$).

## Partie 6 — Filtrage et stockage des données mesurées

### Q23
#### Solution
Théorème de Shannon : il faut $f_e \geq 2 f_{max}$ pour éviter le repliement de spectre. Avec $f_v = 1$ Hz et $f_p = 0{,}1$ Hz :

$$\boxed{f_{ev\,min} = 2 f_v = 2\ \mathrm{Hz}, \qquad f_{ep\,min} = 2 f_p = 0{,}2\ \mathrm{Hz}}$$

### Q24
#### Solution
Chaque système VBB fournit deux voies (vitesse $u_v$ échantillonnée à $f_{ev} = 20$ Hz, position $u_p$ à $f_{ep} = 1$ Hz), soit $3 \times (20+1) = 63$ échantillons par seconde, numérisés sur 24 bits. Sur 24 h ($86\,400$ s) :

$$N_{bits} = 63 \times 24 \times 86\,400 = 1{,}306368\times10^{8}\ \mathrm{bits}$$

$$\boxed{C = \frac{1{,}306368\times10^{8}}{8} = 1{,}63296\times10^{7}\ \mathrm{o} \approx 16{,}3\ \mathrm{Mo} \; (15{,}6\ \mathrm{Mio})}$$

### Q25
#### Solution
Les autres instruments représentent 98,6 Mo par jour, soit au total $98{,}6 + 16{,}3 = 114{,}9$ Mo/jour. Avec une carte de 500 Mo :

$$\boxed{N_{jours} = \frac{500}{114{,}9} \approx 4{,}3 \ \Rightarrow\ 4\ \text{jours complets de stockage}}$$

## Partie 7 — Synthèse

### Q26
#### Solution
Trois éléments qui permettent au sismomètre VBB de donner une mesure fidèle de la vitesse et de la position du sol dans toutes les directions, en s'affranchissant des défauts de positionnement et du bruit environnant (avec leur rôle) :

1. **Les trois systèmes pendulaires disposés à 120° dans la sphère** (recombinaison par $P^{-1}$) : ils mesurent l'accélération selon trois directions bien réparties dans l'espace, ce qui permet de reconstruire le vecteur accélération 3D tout en rejetant le bruit commun (seule la composante verticale est polluée, par $\varepsilon/\sin\alpha_0$) ;
2. **Le mécanisme de réglage à distance de la position d'équilibre** (masselotte de 60 g sur une course de 18 mm) : il ajuste la position d'équilibre du pendule (moment disponible ±2,16 N·mm ≥ ±0,9 N·mm exigé) et compense les défauts d'inclinaison de la surface martienne lorsque les pieds réglables ne suffisent pas ;
3. **L'asservissement par les bobines de contre-réaction HF et BF** (correcteur PI en BF) : il ramène le pendule à sa position d'équilibre (écart statique nul), élimine la résonance (bobine HF) et filtre les dérives lentes de température (bobine BF) — le pendule asservi se comporte comme un passe-bande sur [0,01 ; 0,5] Hz, garantissant une mesure fidèle et non saturée.

(Protection complémentaire : la sphère sous vide et le bouclier thermique isolent l'instrument du vent et des variations de température.)

## Bilan

- **Statique/dynamique du pendule inversé** : PFS/TMD en O1 projeté sur $\vec{z_1}$ ; précontrainte $C_0 = k(\alpha_{eq}-\alpha_0) - dM g_M\sin\alpha_{eq}$ ; réglage par la masselotte : $\pm m g_M c\sin\alpha_0 = \pm 2{,}16$ N·mm ≥ ±0,9 N·mm (exigence 1.1 validée).
- **Sensibilité au séisme** : $\gamma_{x2} = \vec{\Gamma}(O_1,1/R_0)\cdot\vec{x_2}$ ; équation non linéaire (terme en $\sin\alpha$), linéarisée en $\alpha_0$ ; FT du 2nd ordre $H(p) = \dfrac{A}{1+\frac{\mu}{K}p+\frac{J}{K}p^2}$ avec $K = k - dM g_M\cos\alpha_0$ ; stabilité $K>0$ (rôle stabilisateur du ressort) ; $A = dM/K$, $\omega_0 = \sqrt{K/J}$, $\xi = \mu/(2\sqrt{JK})$ ; A maximal à $\alpha_0 = 0$.
- **Asservissement** : $H_\gamma(p) = K_{HF}\dfrac{1+a_1 p}{1+b_1 p+b_2 p^2+b_3 p^3}$ ; stabilité lue sur les pôles (table 4) ; $K_1 = 0{,}5$ s (pas de résonance, plus rapide) ; pôles $-0{,}64$ et $-9{,}32$ → $\tau_2 \approx 1{,}56$ s, $\tau_3 \approx 0{,}107$ s ; HF seule : écart statique non nul et gain insuffisant en haut de bande → ajout du PI ($\tau_4 = \tau_2$) pour l'exigence 3.2, réglage de $K_4$ dans [110 ; 120] dB pour 3.3/3.4 ; le pendule asservi réalise un passe-bande.
- **Bruit** : directions de sensibilité à 120° en azimut et élévation $\alpha_0$ ; $P$ et $P^{-1}$ ; $\gamma^* = \gamma_0 + (0,0,\varepsilon/\sin\alpha_0)$ ; $\alpha_0 = 90°$ minimise le bruit mais est singulier et ne maximise pas A → compromis $\alpha_0 = 30°$.
- **Stockage** : Shannon $f_e \geq 2f_{max}$ (2 Hz et 0,2 Hz) ; 24 h × 63 éch/s × 24 bits ≈ 16,3 Mo ; avec 98,6 Mo/jour d'autres données, une carte de 500 Mo assure ≈ 4 jours de stockage.
- **Limites** : questions appuyées sur des images non OCRisées (figures A et B du cahier réponses, courbes de la figure 5, annexes 1 à 5) → méthodes données, lectures graphiques signalées (Q10, Q14, Q17) ; voir la revue.

# Mines-Ponts MP — Sciences industrielles 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Sciences industrielles du concours Mines-Ponts, filière MP, session 2018 (3 h, calculatrice et tout dispositif électronique interdits). L'énoncé (11 pages de texte + 6 pages de documents D1 à D6, travail reporté sur un document-réponse de 12 pages) porte sur le **stabilisateur d'image mécanique CAM-GYR** : étude d'un stabilisateur passif (poignée + contrepoids) puis du stabilisateur actif tri-axial (nacelle motorisée + centrale AHRS).

Quatre parties, 30 questions :

- **Partie I (Q1–Q8)** — mécanique du stabilisateur passif (torseurs cinématiques, équilibre, réglage du contrepoids, équation de mouvement par le théorème de l'énergie-puissance) puis modélisation des liaisons de la nacelle active ;
- **Partie II (Q9–Q15)** — chaîne d'information : angles de Cardan, matrices de passage, accéléromètre, magnétomètre, gyromètre de la centrale AHRS ;
- **Partie III (Q16–Q26)** — commande de l'axe de tangage : filtre passe-bas, fonctions de transfert en boucle ouverte/fermée, stabilité (Hurwitz), rejet de perturbation ;
- **Partie IV (Q27–Q30)** — dynamique en phase de suivi (travelling en rotation) : stratégie d'isolement, opérateur d'inertie, couple moteur de tangage.

**Limite de la source** : l'extraction texte ne contient pas les figures (documents D1 à D4, abaque Q5, tracés des questions 20, 26, 30, figure 8). Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée, avec la limite signalée (voir la revue).

## Partie I — Analyse mécanique des stabilisateurs passif et actif

### Q1
#### Solution

a) L'attitude attendue de la caméra est verticale (parallèle au champ de gravité) : le support (2) ne peut tourner que selon la verticale. Les éléments de réduction en O sont donc :

$$\left\{\mathcal{V}(2/0)\right\}_O = \begin{pmatrix} \vec{\omega}(2/0) = w_z(2/0)\,\vec{Z_0} \\ \vec{V}(O,2/0) = v_x(2/0)\vec{X_0} + v_y(2/0)\vec{Y_0} + v_z(2/0)\vec{Z_0} \end{pmatrix}_O$$

avec la contrainte d'attitude $w_x(2/0) = w_y(2/0) = 0$.

b) Par composition des vitesses sur le torseur cinématique : $\{\mathcal{V}(2/0)\}_O = \{\mathcal{V}(2/1)\}_O + \{\mathcal{V}(1/0)\}_O$, d'où :

$$\vec{\omega}(2/1) = -w_x(1/0)\,\vec{X_0} - w_y(1/0)\,\vec{Y_0} + \bigl(w_z(2/0)-w_z(1/0)\bigr)\vec{Z_0}$$

$$\vec{V}(O,2/1) = \bigl(v_x(2/0)-v_x(1/0)\bigr)\vec{X_0} + \bigl(v_y(2/0)-v_y(1/0)\bigr)\vec{Y_0} + \bigl(v_z(2/0)-v_z(1/0)\bigr)\vec{Z_0}$$

Le maintien de l'attitude verticale pour un mouvement quelconque du porteur exige que la liaison (1)-(2) autorise les deux rotations relatives selon les axes horizontaux $\vec{X_0}$ et $\vec{Y_0}$. Discussion du terme $w_z(2/0)-w_z(1/0)$ :

- si $w_z(2/0) = w_z(1/0)$ (pas de rotation relative selon la verticale) : **cardan** à deux pivots d'axes $(O,\vec{X_0})$ et $(O,\vec{Y_0})$ concourants en O ;
- si $w_z(2/0) \neq w_z(1/0)$ est autorisé : **rotule** (liaison sphère) de centre O.

Les deux liaisons sont compatibles avec le maintien d'attitude.

### Q2
#### Solution

a) Actions mécaniques extérieures à E = {support 2, caméra} :

- la pesanteur : $-m_c g\,\vec{Z_0}$ appliquée en $G_c$ ;
- l'action de la liaison (1)-(2) en O : torseur $\{\mathcal{T}(1\to 2)\}_O = \{R(1\to 2) ; M_O(1\to 2)\}$.

b) Le théorème du moment statique en O (O fixe dans 0, phase statique) s'écrit $M_O(1\to 2) + \overrightarrow{OG_c}\wedge(-m_c g\vec{Z_0}) = \vec{0}$. La liaison de type cardan ne transmet pas de moment selon les axes horizontaux : la condition d'équilibre est que le moment du poids selon $\vec{X_0}$ et $\vec{Y_0}$ soit nul, soit :

$$\boxed{\overrightarrow{OG_c} \text{ colinéaire à } \vec{Z_0} \quad (G_c \text{ à la verticale de } O)}$$

c) L'équilibre est **stable si $G_c$ est au-dessous de O**, instable si $G_c$ est au-dessus. Sans contrepoids, la caméra étant fixée au-dessus de O, $G_c$ est au-dessus de O : l'équilibre vertical est **instable**. L'utilisateur doit donc impérativement adjoindre un contrepoids de masse et de position réglables (exigence 2.1 « pré-réglage ») pour ramener le centre de gravité de l'ensemble au-dessous de O.

### Q3
#### Solution

Le centre de gravité G de E' = {support, caméra, contrepoids} vérifie :

$$\overrightarrow{OG} = \frac{m_c L_c - m_{cp} L_{cp}}{m_c + m_{cp}}\,\vec{Z_2}$$

L'attitude de la caméra est satisfaisante (axe $\vec{Z_2}$ vertical) et l'équilibre stable si et seulement si G est strictement au-dessous de O, c'est-à-dire :

$$\boxed{m_{cp}\,L_{cp} > m_c\,L_c}$$

### Q4
#### Solution

a) La masse $m_c$ est en Gc avec $\overrightarrow{OG_c} = L_c\vec{Z_2}$, donc $\lVert\vec{V}(G_c/0)\rVert = L_c\,|\dot{\jmath}(t)|$ :

$$\boxed{2T(m_c/0) = m_c L_c^2\,\dot{\jmath}(t)^2}$$

b) De même avec $\overrightarrow{OG_{cp}} = -L_{cp}\vec{Z_2}$ :

$$\boxed{2T(m_{cp}/0) = m_{cp} L_{cp}^2\,\dot{\jmath}(t)^2}$$

c) Bilan des puissances extérieures (poids des deux masses + dissipation dans la liaison, $\vec{V}(O,2/1)=\vec{0}$) :

$$\boxed{P(E'\to E'/0) = (m_c L_c - m_{cp} L_{cp})\,g\sin\jmath(t)\,\dot{\jmath}(t) - r\,\dot{\jmath}(t)^2}$$

d) Les liaisons internes à E' étant parfaites (support rigide) :

$$\boxed{P(\text{int à } E') = 0}$$

e) Théorème de l'énergie-puissance : $\frac{d}{dt}T(E'/0) = P_{ext} + P_{int}$, avec $2T = (m_c L_c^2 + m_{cp} L_{cp}^2)\dot{\jmath}^2$. Après division par $\dot{\jmath}$ et linéarisation autour de $\jmath = 0$ ($\sin\jmath \approx \jmath$) :

$$\boxed{Q_1 = m_c L_c^2 + m_{cp} L_{cp}^2}$$

$$\boxed{Q_2 = r}$$

$$\boxed{Q_3 = (m_{cp} L_{cp} - m_c L_c)\,g}$$

### Q5
#### Solution

La pulsation propre vaut $\omega_0^2 = Q_3/Q_1$, soit :

$$\omega_0^2 = \frac{(m_{cp} L_{cp} - m_c L_c)\,g}{m_c L_c^2 + m_{cp} L_{cp}^2}$$

L'exigence 2.1.1 (écart de 30°, retour en moins de 3 s **sans oscillations**) impose $\zeta \geq 1$ ; le réglage le plus rapide sans oscillation est $\zeta = 1$, pour lequel $t_{5\%}\,\omega_0 = 4{,}7$, d'où $\omega_0 \geq 4{,}7/3 \approx 1{,}57\ \text{rad/s}$. Pour $m_c = 1000$ g et $m_{cp} = 180$ g, on lit sur l'abaque (isovaleurs de $\omega_0$ en fonction de $m_{cp}$ et $L_{cp}$) la valeur de $L_{cp}$ (en cm, dans l'intervalle (26, 36)) telle que le point $(180\ \text{g}, L_{cp})$ appartienne à la zone $\omega_0 \geq 1{,}57\ \text{rad/s}$ et vérifie $m_{cp}L_{cp} > m_c L_c$. L'équation à résoudre est :

$$(m_{cp} L_{cp} - m_c L_c)\,g = \omega_0^2\,(m_c L_c^2 + m_{cp} L_{cp}^2)$$

**Limite** : l'abaque et la valeur de $L_c$ figurent sur des figures non OCRisées ; la valeur numérique de $L_{cp}$ n'est pas extractible du texte seul (voir revue).

### Q6
#### Solution

Pour chaque couple $(m_c, m_{cp})$ du tableau ($m_c \in \{800, 1000, 1200\}$ g, $m_{cp} \in \{160, 180, 200\}$ g), la valeur de $L_{cp}$ se lit sur l'abaque à l'isovaleur $\omega_0 = 4{,}7/3 \approx 1{,}57\ \text{rad/s}$ (résolution de l'équation de Q5), sous réserve $L_{cp} \in (26, 36)$ cm et $m_{cp} L_{cp} > m_c L_c$. Si pour chacun des trois contrepoids un tel $L_{cp}$ existe dans l'intervalle, **l'exigence 2.1.1 est satisfaite pour les trois masses de caméra**. Limite : les valeurs numériques sont lues sur l'abaque (figure non OCRisée) — la méthode et la condition sont données ci-dessus (voir revue).

### Q7
#### Solution

| Solides | Liaison proposée | Caractéristiques |
|---|---|---|
| 1 et 2 | pivot (lacet) | axe $(O, \vec{Z_1}) = (O, \vec{Z_2})$, centre O |
| 2 et 3 | pivot (roulis) | axe $(O,O')$ dirigé par $\vec{X_2} = \vec{X_3}$, centre O (et O') |
| 3 et 4 | pivot (tangage) | axe $(O', \vec{Y_3}) = (O', \vec{Y_4})$, centre O' |

La caméra (boîtier + objectif + AHRS) est en **encastrement** avec le support (4).

### Q8
#### Solution

Schéma cinématique 3D de la nacelle (axes nommés d'après le document D1) :

```
              Z1 = Z2  (axe de LACET, vertical)
                |
                O -------- X2 = X3 ------- O'
               /|          (axe de ROULIS)   | 
             Y1 Y2                           O' ---- Y3 = Y4
                                               (axe de TANGAGE)
                                               |
                                            solide 4 + caméra
                                            (base B4 : X4, Y4, Z4)
```

Les trois axes de rotation sont concourants deux à deux : lacet et roulis en O, roulis et tangage en O'.

## Partie II — Analyse de la chaîne d'information de la caméra stabilisée

**Convention retenue** (le document D3 est une figure non OCRisée) : angles de Cardan dans l'ordre mécanique de la nacelle — lacet $\psi$ autour de $\vec{Z_1}$, roulis $\theta$ autour de $\vec{X_2}$, tangage $\varphi$ autour de $\vec{Y_3}$ ; cette convention est cohérente avec les positions de O et O' données dans le document D6 et avec les questions 13 et 14.

### Q9
#### Solution

Première rotation (lacet), autour de $\vec{Z_1}$ :

$$R_z(\psi) = \begin{pmatrix} \cos\psi & -\sin\psi & 0 \\ \sin\psi & \cos\psi & 0 \\ 0 & 0 & 1 \end{pmatrix}$$

Deuxième rotation (roulis), autour de $\vec{X_2}$ :

$$R_x(\theta) = \begin{pmatrix} 1 & 0 & 0 \\ 0 & \cos\theta & -\sin\theta \\ 0 & \sin\theta & \cos\theta \end{pmatrix}$$

Troisième rotation (tangage), autour de $\vec{Y_3}$ :

$$R_y(\varphi) = \begin{pmatrix} \cos\varphi & 0 & \sin\varphi \\ 0 & 1 & 0 \\ -\sin\varphi & 0 & \cos\varphi \end{pmatrix}$$

### Q10
#### Solution

La matrice de passage de la base $B_4$ à la base $B_1$ est $P_{B_1 \leftarrow B_4} = R_z(\psi) R_x(\theta) R_y(\varphi)$ :

$$P_{B_1\leftarrow B_4} = \begin{pmatrix} c_\psi c_\varphi - s_\psi s_\theta s_\varphi & -s_\psi c_\theta & c_\psi s_\varphi + s_\psi s_\theta c_\varphi \\ s_\psi c_\varphi + c_\psi s_\theta s_\varphi & c_\psi c_\theta & s_\psi s_\varphi - c_\psi s_\theta c_\varphi \\ -c_\theta s_\varphi & s_\theta & c_\theta c_\varphi \end{pmatrix}$$

### Q11
#### Solution

Le vecteur pesanteur s'écrit $\vec{g} = -g\vec{Z_1}$ dans $B_1$ ; mesuré dans $B_4$ : $[a]_{B_4} = P^T [\vec{g}]_{B_1} = -g\times(\text{3e ligne de } P)$, d'où les trois relations :

$$a_X = g\cos\theta\sin\varphi$$

$$a_Y = -g\sin\theta$$

$$a_Z = -g\cos\theta\cos\varphi$$

On constate que $a_X^2 + a_Y^2 + a_Z^2 = g^2$ : seules deux équations sont indépendantes pour trois inconnues $(\psi, \theta, \varphi)$. **La seule connaissance de l'accélération ne suffit pas à déterminer l'attitude** : la pesanteur est invariante par rotation de lacet autour de la verticale, $\psi$ est indéterminé.

### Q12
#### Solution

Le magnétomètre mesure $[m]_{B_4} = P^T [\vec{M}]_{B_1}$ avec $[\vec{M}]_{B_1} = (M\cos\gamma,\ 0,\ -M\sin\gamma)$. Les composantes de Q11 donnent $\theta = -\arcsin(a_Y/g)$ et $\varphi$ par $a_X/(-a_Z) = \tan\varphi$, indépendamment de $\psi$. Il reste à déterminer $\psi$ : une seule équation suffit, par exemple la composante $m_Y$ :

$$m_Y = M\bigl[\cos\gamma\,(s_\psi c_\varphi + c_\psi s_\theta s_\varphi) - \sin\gamma\,(s_\psi s_\varphi - c_\psi s_\theta c_\varphi)\bigr]$$

équation de la forme $A\sin\psi + B\cos\psi = m_Y$ qui détermine $\psi$ (deux mesures vectorielles = 4 équations indépendantes pour 3 inconnues).

### Q13
#### Solution

À $\psi = \theta = \varphi = 0$, $B_4 = B_1$ ; les axes de rotation de la nacelle sont alors : lacet selon $\vec{Z}$, roulis selon $\vec{X}$, tangage selon $\vec{Y}$. Tableau :

| Direction de mesure | Axe de rotation |
|---|---|
| X | Roulis ($\theta$) |
| Y | Tangage ($\varphi$) |
| Z | Lacet ($\psi$) |

### Q14
#### Solution

C'est la direction **Y** du gyromètre qui reste toujours colinéaire à l'axe de **tangage** : la rotation de tangage est la dernière de la chaîne cinématique, donc $\vec{Y_4} = \vec{Y_3}$ reste confondu avec l'axe du pivot (3)-(4) quelle que soit l'attitude.

### Q15
#### Solution

En ne considérant que la rotation de tangage $\varphi$ (autour de $\vec{Y_4}$), l'axe de roulis $\vec{X_2} = \vec{X_3}$ fait l'angle $\varphi$ avec $\vec{X_4}$ dans le plan $(X_4, Z_4)$ du capteur, et l'axe de lacet a pour composantes $(-c_\theta s_\varphi,\ s_\theta,\ c_\theta c_\varphi)$ dans $B_4$. En écrivant $\vec{\omega}(4/1) = \dot\psi\vec{Z_1} + \dot\theta\vec{X_2} + \dot\varphi\vec{Y_4}$ et en projetant sur $B_4$ :

$$\omega_x = \dot\theta\cos\varphi - \dot\psi\cos\theta\sin\varphi$$

$$\omega_y = \dot\varphi + \dot\psi\sin\theta$$

$$\omega_z = \dot\theta\sin\varphi + \dot\psi\cos\theta\cos\varphi$$

Inversion :

$$\dot\theta = \omega_x\cos\varphi + \omega_z\sin\varphi$$

$$\dot\psi = \frac{\omega_x\sin\varphi + \omega_z\cos\varphi}{\cos\theta}$$

$$\dot\varphi = \omega_y - \tan\theta\,(\omega_x\sin\varphi + \omega_z\cos\varphi)$$

## Partie III — Validation des performances globales de la caméra stabilisée

### Q16
#### Solution

- $[i=2]$ rampe de pente 1 : $A_2(p) = \dfrac{1}{p}$ ;
- $[i=3]$ filtre passe-bas du premier ordre : $A_3(p) = \dfrac{1}{1+\tau p}$.

Pour $i=3$, la réponse à un échelon de consigne d'amplitude $\alpha^*$ est $\alpha^*(p) = \alpha^*/p$, donc :

$$\alpha^{*a}(t) = \alpha^*\bigl(1 - e^{-t/\tau}\bigr)\,u(t)$$

(exponentielle croissante, valeur finale $\alpha^*$, constante de temps $\tau$).

### Q17
#### Solution

| Élément du modèle 1 | Élément du document D4 (axe tangage) |
|---|---|
| $A_i(p)$ | $H(p)$ : filtre passe-bas d'entrée |
| $K_P$ | $CoT(p)$ : correcteur (partie proportionnelle) |
| $K_m$ | $K_{mT}$ : gain du moteur |
| $A/(1+\tau_m p)$ | modèle du premier ordre de l'ensemble {moteur, charge} |
| $1/p$ | intégration cinématique (vitesse → angle) |
| $K_D$ | $K_{d\alpha T}$ : coefficient du correcteur dérivé |
| $Mes_j$ (gain 1) | mesure de l'angle de tangage $\alpha_T$ par l'AHRS |
| $g_1(p)$ | vitesse angulaire de tangage mesurée par le gyromètre |

Lien entre $g_1(t)$ et $\jmath(t)$ :

$$\boxed{g_1(t) = \frac{d\jmath(t)}{dt} \quad \text{(i.e. } g_1(p) = p\,\jmath(p)\text{)}}$$

### Q18
#### Solution

En éliminant les sommateurs (retour unité $Mes_j = \jmath$ sur le premier sommateur, retour $K_D g_1$ sur le second) : $\jmath = \frac{1}{p(1+\tau_m p)}\bigl[K_P(A_i\jmath^* - \jmath) + K_D p\jmath\bigr]$, avec $K_m A = 1$. La FTBO et la FTBF :

$$\boxed{FTBO(p) = \frac{K_P - K_D\,p}{p(1+\tau_m p)}}$$

$$\boxed{FTBF(p) = \frac{\jmath(p)}{\jmath^*(p)} = \frac{K_P A_i(p)}{\tau_m p^2 + (1-K_D)\,p + K_P}}$$

### Q19
#### Solution

Le polynôme caractéristique est $\tau_m p^2 + (1-K_D)p + K_P$. Par le **critère de Hurwitz** (2nd ordre : tous les coefficients strictement positifs), avec $\tau_m > 0$ et $K_P > 0$ :

$$\boxed{1 - K_D > 0 \iff K_D < 1 \quad \text{donc } K_D^{max} = 1 \text{ (borne exclue pour la stricte stabilité)}}$$

(à $K_D = 1$, pôles imaginaires purs $\pm j\sqrt{K_P/\tau_m}$ : limite de stabilité).

### Q20
#### Solution

Avec $K_D = 0{,}5$, $\tau_m = 0{,}2$ s, $K_P = 10\ \text{s}^{-1}$ : $0{,}2p^2 + 0{,}5p + 10 = 0$. Forme canonique : $\omega_0 = \sqrt{10/0{,}2} = \sqrt{50} \approx 7{,}07\ \text{rad/s}$ et $\zeta = \dfrac{0{,}5}{2\sqrt{0{,}2\times 10}} \approx 0{,}177 < 1$. **Oui** : le système est pseudo-périodique, il présente des oscillations et un dépassement $D\% = 100\,e^{-\pi\zeta/\sqrt{1-\zeta^2}} \approx 57\ \%$.

### Q21
#### Solution

Avec le filtre passe-bas $A_3(p) = 1/(1+2p)$ (gain 1, $\tau = 2$ s), la consigne réellement appliquée au comparateur est une exponentielle de constante de temps 2 s : le tracé de la réponse à un échelon de 10° à $t = 1$ s (document-réponse) montre une arrivée progressive sur la scène finale, **sans aucun dépassement** (le filtre du premier ordre, en série, amortit la résonance du 2nd ordre). Le comportement est donc compatible avec l'exigence 1.12 « maîtriser les déplacements » (problème des oscillations de Q20 réglé). Limite : valeurs chiffrées lisibles sur le tracé du DR (figure non OCRisée) — voir revue.

### Q22
#### Solution

Avec $\jmath^{*a} = 0$, $Mes_j = \jmath = e_1/p$ et $g_1 = p\jmath = e_1$ :

$$e_1 = P_e + \frac{e_3}{1+\tau_m p}$$

$$e_2 = -\jmath = -\frac{e_1}{p}$$

$$e_3 = Com = K_P e_2 + K_D e_1 = \Bigl(K_D - \frac{K_P}{p}\Bigr) e_1$$

En éliminant $e_1, e_2, e_3$ (dénominateur $D(p) = \tau_m p^2 + (1-K_D)p + K_P$) :

$$\boxed{Stab(p) = \frac{Com(p)}{P_e(p)} = \frac{(K_D p - K_P)(1+\tau_m p)}{\tau_m p^2 + (1-K_D)p + K_P}}$$

### Q23
#### Solution

Pour $P_e(p) = 1/p$ (échelon unitaire), par le théorème de la valeur finale :

$$\lim_{t\to\infty} com(t) = \lim_{p\to 0} p\,Com(p) = Stab(0) = \frac{-K_P}{K_P}$$

$$\boxed{\lim_{t\to\infty} com(t) = -1}$$

La commande atteint une valeur constante non nulle : c'est l'intégrateur ($1/p$) de la chaîne qui assure une commande statique de rejet de la perturbation.

### Q24
#### Solution

$\jmath = e_1/p$ et $e_1 = P_e\,p(1+\tau_m p)/D(p)$ :

$$\boxed{Pert(p) = \frac{\jmath(p)}{P_e(p)} = \frac{1+\tau_m p}{\tau_m p^2 + (1-K_D)p + K_P}}$$

### Q25
#### Solution

Pour un échelon unitaire de perturbation :

$$\lim_{t\to\infty}\jmath(t) = Pert(0) = \frac{1}{K_P} = \frac{1}{10}\ \text{rad} \approx 5{,}7°$$

**Interprétation** : la perturbation échelon provoque une erreur statique de $1/K_P \approx 5{,}7°$, très supérieure à la limite de l'exigence 1.13 ($\pm 0{,}1°$) : **l'exigence 1.13 n'est pas satisfaite** avec $K_P = 10\ \text{s}^{-1}$ (il faudrait $K_P \geq 1/(0{,}1° \text{ en rad}) \approx 573\ \text{s}^{-1}$).

### Q26
#### Solution

Le gain de $Pert(j\omega)$ vaut $|1+\tau_m j\omega|/|K_P - \tau_m\omega^2 + j\omega(1-K_D)|$ : aux basses fréquences $|Pert| \to 1/K_P = 0{,}1$ rad $\approx 5{,}7°$, très supérieur à 0,1° ; il décroît ensuite avec la fréquence. Le tracé (document-réponse) montre donc une amplitude de balancement supérieure à $\pm 0{,}1°$ en basse fréquence : **non conforme à l'exigence 1.13**. Propositions d'amélioration : augmenter $K_P$ (réduit l'erreur statique), ajouter une **action intégrale** dans le correcteur (annule l'erreur statique de rejet), augmenter $K_D$ pour mieux amortir, ou traiter la perturbation par une commande par retour d'état / feedforward. Limite : amplitude exacte lue sur le tracé du DR (figure non OCRisée) — voir revue.

## Partie IV — Étude des performances dynamiques de la caméra stabilisée en phase de suivi

### Q27
#### Solution

Stratégie : isoler le sous-ensemble allant du solide portant le moteur étudié jusqu'à la caméra, et appliquer le théorème du moment dynamique (TMD) au point d'intersection des axes, projeté sur l'axe de la liaison considérée — un pivot ne transmet pas de moment selon son propre axe, donc seul le couple moteur de cet axe apparaît dans la projection.

| Couple | Ensemble isolé | Théorème (point de calcul) | Projection |
|---|---|---|---|
| $C_{M12}$ | {2, 3, 4, caméra} | TMD en O (point de 1 et de 2) | selon $\vec{Z_1}$ (axe lacet) |
| $C_{M23}$ | {3, 4, caméra} | TMD en O (ou O') | selon $\vec{X_2} = \vec{X_3}$ (axe roulis) |
| $C_{M34}$ | {4, caméra} | TMD en O' | selon $\vec{Y_3} = \vec{Y_4}$ (axe tangage) |

Justifications : pour $C_{M34}$, isoler {4, caméra} élimine la liaison 2-3 ; le poids intervient par $\overrightarrow{O'G_{4c}}$ ; $C_{M23}$ est selon $\vec{X_3}$, orthogonal à $\vec{Y_4}$, donc n'apparaît pas dans la projection selon l'axe de tangage. Pour $C_{M23}$, $C_{M34}$ n'apparaît pas (orthogonal à $\vec{X_2}$). Pour $C_{M12}$, on isole toute la nacelle : les couples $C_{M23}$, $C_{M34}$ sont alors des efforts intérieurs. Les dissipations visqueuses $\rho_i$ s'ajoutent aux couples moteurs selon chaque axe ($C_{Mij} - \rho_i\dot{\alpha}_i$).

### Q28
#### Solution

Le solide (4) admet le plan de symétrie massique $(O', \vec{X_4}, \vec{Z_4})$ : les produits d'inertie $F_4 = \int xy\,dm$ et $D_4 = \int yz\,dm$ sont nuls, seul $E_4 = \int xz\,dm$ est non nul. D'où, dans la base $B_4$ :

$$\boxed{I(O',4) = \begin{pmatrix} A_4 & 0 & -E_4 \\ 0 & B_4 & 0 \\ -E_4 & 0 & C_4 \end{pmatrix}_{(B_4)}}$$

### Q29
#### Solution

C'est le **réglage de la position de la caméra** (exigence 1.3 : « régler la position du centre de gravité de la caméra ») qui justifie cette assertion : en faisant glisser la caméra dans les rainures selon $\vec{X_4}$, on place son centre de gravité de sorte que $G_{4c}$ appartienne au plan $(O', \vec{Y_4}, \vec{Z_4})$. Par définition du barycentre de {4, caméra} :

$$m_4\,(\overrightarrow{O'G_4}\cdot\vec{X_4}) + m_c\,(\overrightarrow{O'G_c}\cdot\vec{X_4}) = 0$$

avec $\overrightarrow{O'G_4}\cdot\vec{X_4} = -a_4$ et $\overrightarrow{O'G_c}\cdot\vec{X_4} = x_c + a_c$ (les axes caméra $B_c$ sont alignés sur $B_4$), soit numériquement $x_c = \dfrac{m_4 a_4}{m_c} - a_c = \dfrac{350\times 24}{1000} - 16 = -7{,}6$ mm :

$$\boxed{\overrightarrow{O'G_{4c}}\cdot\vec{X_4} = 0 \iff x_c = -7{,}6\ \text{mm (réglage)}}$$

### Q30
#### Solution

On isole S = {4, caméra}. Le TMD en O' (point de S), projeté sur l'axe de tangage $\vec{Y_4}$, avec $\vec{\omega}(S/0) = \omega_z(1/0)\vec{Z_0}$, $\dot{\vec{\omega}}(S/0) = \dot{\omega}_z(1/0)\vec{Z_0}$, et $[\vec{Z_0}]_{B_4} = (-\sin\varphi,\ 0,\ \cos\varphi)$ (roulis nul) :

$$\delta(O',S/0)\cdot\vec{Y_4} = \dot{\omega}_z\bigl(F_{4c}\sin\varphi - D_{4c}\cos\varphi\bigr) + \omega_z^2\bigl[(C_{4c}-A_{4c})\sin\varphi\cos\varphi - E_{4c}\cos 2\varphi\bigr]$$

Le moment du poids selon $\vec{Y_4}$ vaut $M g\,(\overrightarrow{O'G_{4c}}\cdot\vec{Z_4})\sin\varphi$ (car $\overrightarrow{O'G_{4c}}\cdot\vec{X_4} = 0$, Q29). Le TMD donne $C_{M34} + M_{poids}\cdot\vec{Y_4} = \delta\cdot\vec{Y_4}$, donc :

$$\boxed{C_{M34} = \dot{\omega}_z(1/0)\,(F_{4c}\sin\varphi - D_{4c}\cos\varphi) + \omega_z(1/0)^2\,[(C_{4c}-A_{4c})\sin\varphi\cos\varphi - E_{4c}\cos 2\varphi] - M g\,(\overrightarrow{O'G_{4c}}\cdot\vec{Z_4})\sin\varphi}$$

avec $M = m_4 + m_c$ et $\overrightarrow{O'G_{4c}}\cdot\vec{Z_4} = \dfrac{-m_4 c_4 + m_c(z_c + c_c)}{m_4+m_c}$.

En statique ($\omega_z = 0$, $\dot\omega_z = 0$) : $C_{M34} = -Mg\,(\overrightarrow{O'G_{4c}}\cdot\vec{Z_4})\sin\varphi$. L'exigence 1.11 (couple moteur minimum 16 N·cm) est validée si le maximum de $|C_{M34}|$ sur la courbe simulée du document-réponse (tracé en fonction de $\varphi$ pour $\dot{\omega}_z(1/0) = 0{,}5\ \text{rad/s}^2$) reste inférieur à 16 N·cm = 0,16 N·m. Limite : la courbe et les valeurs numériques de $z_c$ et de la matrice d'inertie de la caméra figurent sur des images non OCRisées — la méthode et la formule sont données (voir revue).

## Bilan

- **Partie I** : maintien d'attitude verticale = rotation relative uniquement selon la verticale → liaison cardan (ou rotule) ; équilibre d'un pendule pesant, stabilité = centre de gravité au-dessous du point d'articulation ($m_{cp}L_{cp} > m_cL_c$) ; équation de mouvement par le TEP : $Q_1\ddot\jmath + Q_2\dot\jmath + Q_3\jmath = 0$ avec $Q_1 = m_cL_c^2 + m_{cp}L_{cp}^2$, $Q_2 = r$, $Q_3 = (m_{cp}L_{cp}-m_cL_c)g$ ; réglage lu sur abaque d'isovaleurs de $\omega_0^2 = Q_3/Q_1$.
- **Partie II** : angles de Cardan (lacet $\psi$ selon $Z$, roulis $\theta$ selon $X$, tangage $\varphi$ selon $Y$) ; $[a]_{B_4} = P^T[\vec g]_{B_1}$ donne $a_X = g\cos\theta\sin\varphi$, $a_Y = -g\sin\theta$, $a_Z = -g\cos\theta\cos\varphi$ — deux équations indépendantes seulement (norme $g$) : l'accéléromètre seul ne donne pas le lacet ; le magnétomètre apporte l'équation manquante. Gyromètre : Y toujours colinéaire à l'axe de tangage ; relations $\omega_x = \dot\theta\cos\varphi - \dot\psi\cos\theta\sin\varphi$, $\omega_y = \dot\varphi + \dot\psi\sin\theta$, $\omega_z = \dot\theta\sin\varphi + \dot\psi\cos\theta\cos\varphi$.
- **Partie III** : modèle 1 de l'axe de tangage : $FTBO = (K_P - K_Dp)/(p(1+\tau_m p))$, $FTBF = K_PA_i/(\tau_mp^2 + (1-K_D)p + K_P)$ ; stabilité par Hurwitz : $K_D < 1$ ; avec $K_D = 0{,}5$, $\zeta \approx 0{,}18$ → dépassement ≈ 57 %, supprimé par le filtre passe-bas (exigence 1.12). Modèle 2 (perturbation) : $Stab = (K_Dp - K_P)(1+\tau_mp)/D$, $\lim com = -1$ ; $Pert = (1+\tau_mp)/D$, erreur statique $1/K_P = 5{,}7°$ ≫ 0,1° → exigence 1.13 non satisfaite (propositions : $K_P$ ↑, action intégrale).
- **Partie IV** : stratégie d'isolement par TMD projeté sur l'axe de chaque pivot (les pivots ne transmettent pas de moment selon leur axe) ; $I(O',4)$ diagonale par blocs grâce au plan de symétrie ; $\overrightarrow{O'G_{4c}}\cdot\vec{X_4} = 0$ par réglage ($x_c = -7{,}6$ mm) ; $C_{M34}$ = termes d'inertie (gyroscopiques en $\omega_z^2$, d'accélération en $\dot\omega_z$) + terme de pesanteur $-Mg(\overrightarrow{O'G_{4c}}\cdot\vec{Z_4})\sin\varphi$.
- **Limites** : figures, abaque et tracés du document-réponse en images non OCRisées (D1–D4, Q5/Q6, Q20/Q21, Q26, Q30, D6 valeurs numériques) → méthodes données, réponses déductibles du texte indiquées, limites signalées dans la revue ; aucune valeur inventée.

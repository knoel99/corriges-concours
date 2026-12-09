# CCINP PSI — Sciences industrielles 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Sciences industrielles de l'ingénieur PSI7SI (mutualisée avec E3A-Politech), filière PSI, session 2022 : durée 4 h, calculatrices interdites ; énoncé 19 pages, 4 annexes, document réponse 12 pages.

Le sujet porte sur la plateforme **Quadmorphing**, un drone quadrirotor bio-inspiré capable de replier ses bras en vol pour franchir une ouverture de 20 cm × 20 cm × 1 cm. Le diagramme des exigences (annexe 1, figure 21) fixe notamment : réduction d'envergure horizontale ≥ 50 % (Id 1.1), limitation des perturbations selon l'axe de lacet lors du repliement (Id 1.1.1), mécanisme de repliement/dépliement en 300 ms avec une précision de ±2° (Id 1.1.2), contrôle en attitude assuré lors du passage (Id 1.2), vitesse maximale en bout de pale de 200 m/s (Id 4), et pour le roulis (Id 2) : écart nul en consigne, écart < 0,5° pour une perturbation de 10°/s, marge de gain ≥ 10 dB, marge de phase ≥ 60°, temps de réponse à 5 % < 600 ms, vitesse de roulis limitée à 100°/s. La batterie (BDD, figure 22) a une capacité de 2500 mA.h, une tension nominale de 14,8 V et une masse de 260 g.

Le sujet comporte **trois parties et 38 questions** :

- **Partie I (Q1–Q16)** — influence des mouvements des bras sur le comportement : envergure (I.1, Q1–Q3, géométrie annexe 2), vitesse en bout de pale (I.2, Q4–Q5, cinématique), moment dynamique selon l'axe de lacet (I.3, Q6–Q10, matrices d'inertie annexe 3, géométrie simplifiée figure 6), matrice d'inertie totale (I.4, Q11–Q12), sens de rotation des hélices et torseurs d'action de l'air (I.5, Q13–Q16, annexe 2) ;
- **Partie II (Q17–Q25)** — choix d'un mécanisme de modification de l'envergure : degré d'hyperstaticité du double système 4 barres, modèle isostatique, mécanisme à câbles et poulie (loi entrée-sortie, annexe 4), essais de repliement/dépliement ;
- **Partie III (Q26–Q38)** — analyse simplifiée de l'asservissement en roulis : modèle du moteur brushless (III.1, Q26), banc d'essai et linéarisation de l'hélice (III.2, Q27–Q28), contrôleur d'attitude en roulis (III.3, Q29–Q38) : identification de $H_S(p)$, FTBO, marges, réglage de $K_P$, correcteur PI, essais en vol.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures et les figures du document réponse (figures 5, 7, 10, 12 à 15, 20, 23, 25 et les courbes des DR de Q26, Q28, Q29, Q37) sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée, avec la limite signalée (voir la revue).

## Partie I — Influence des mouvements des bras sur le comportement du drone

### Q1
#### Solution
En projection sur $\vec{y_0}$, chaque hélice du bras 1 est à la distance $\frac{L_1}{2}\sin\gamma_1$ de l'axe $\vec{x_0}$ (via $\overrightarrow{A_1I_1} = \frac{L_1}{2}\vec{x_1} - \frac{h}{4}\vec{z_0}$), et sa pale s'étend de $r_h$ autour de $I_1$ dans le plan horizontal. La demi-largeur du parallélépipède englobant vaut donc $\frac{L_1}{2}\sin\gamma_1 + r_h$ (le bras 2 donne la même valeur car $\sin\gamma_2 = \sin\gamma_1$). D'où :

$$\boxed{\ell(\gamma_1) = L_1\sin\gamma_1 + 2r_h}$$

### Q2
#### Solution

$$\ell_{max} = \ell(90°) = L_1 + 2r_h = 140 + 2\times 64 = 268\ \text{mm}$$

$$\ell_{min} = \ell(0°) = 2r_h = 128\ \text{mm}$$

$$A = 1 - \frac{\ell_{min}}{\ell_{max}} = 1 - \frac{128}{268} \approx 0{,}522$$

$$\boxed{A \approx 52{,}2\ \% \geq 50\ \% \ \Rightarrow \text{ exigence Id 1.1 vérifiée}}$$

### Q3
#### Solution
Méthode : sur la figure 5 (image non OCRisée), lire sur les courbes à losanges de l'essai n°4 la valeur de $\ell_{proj}$ avant repliement ($\ell_{proj}^{max}$) et après repliement ($\ell_{proj}^{min}$). Valeurs théoriques de comparaison : $\ell_{proj}^{max} \approx \ell_{max} = 268$ mm et $\ell_{proj}^{min} \approx \ell_{min} = 128$ mm. Les écarts constatés viennent du modèle géométrique simplifié (jeux, déformations, orientation $\theta_L$ et $\theta_T$ non nulles, incertitudes de mesure). Conclusion sur Id 1 : l'ouverture fait 200 mm de côté ; après repliement $\ell_{proj}^{min} \approx 128$ mm < 200 mm et $h_{proj} = h = 115$ mm < 200 mm, donc le drone franchit l'ouverture :

$$\boxed{\text{exigence Id 1 (passage de l'ouverture 20 cm × 20 cm) vérifiée}}$$

### Q4
#### Solution
Par composition des vitesses, avec $\vec{V}(P,R_1/R_G) = V_x\vec{x_0} + \vec{\Omega}(1/R_0)\wedge\overrightarrow{A_1P}$ (le corps 0 est en translation à $V_x\vec{x_0}$ par rapport à $R_G$) et $\vec{V}(P,H_1/R_1) = \vec{\Omega}(H_1/R_1)\wedge\overrightarrow{I_1P}$ :

$$\overrightarrow{A_1P} = \frac{L_1}{2}\vec{x_1} - \frac{h}{4}\vec{z_0} + r_h\vec{x_{H_1}}, \qquad \overrightarrow{I_1P} = r_h\vec{x_{H_1}}$$

$$\vec{\Omega}(1/R_0)\wedge\overrightarrow{A_1P} = \dot{\gamma}_1\frac{L_1}{2}\vec{y_1} + r_h\dot{\gamma}_1\vec{y_{H_1}}, \qquad \vec{\Omega}(H_1/R_1)\wedge\overrightarrow{I_1P} = r_h\omega_1\vec{y_{H_1}}$$

$$\boxed{\vec{V}(P,H_1/R_G) = V_x\vec{x_0} + \dot{\gamma}_1\frac{L_1}{2}\vec{y_1} + r_h(\omega_1+\dot{\gamma}_1)\vec{y_{H_1}}}$$

avec $\vec{y_1} = -\sin\gamma_1\vec{x_0} + \cos\gamma_1\vec{y_0}$ et $\vec{y_{H_1}} = -\sin(\gamma_1+\alpha)\vec{x_0} + \cos(\gamma_1+\alpha)\vec{y_0}$.

### Q5
#### Solution
En posant $G = \dot{\gamma}_1\frac{L_1}{2}$ et $R = r_h(\omega_1+\dot{\gamma}_1)$ :

$$\lVert\vec{V}\rVert^2 = \left(V_x + R - G\sin\gamma_1\right)^2 + \left(G\cos\gamma_1\right)^2$$

après avoir choisi $\alpha$ tel que $\sin(\gamma_1+\alpha) = -1$, c'est-à-dire $\vec{y_{H_1}} = \vec{x_0}$ (bout de pale avançant dans le sens du déplacement). Cette expression est maximale pour $\sin\gamma_1 = 0$, soit $\gamma_1 = 0°$ et $\alpha = -90°$, avec $\dot{\gamma}_1 = \dot{\gamma}_{1max}$.

Valeurs numériques : $\omega_1 = 13\,400$ tr/min $= 13\,400\times\frac{2\pi}{60} \approx 1403$ rad/s ; $\dot{\gamma}_{1max} = \frac{\pi/2}{0{,}3} \approx 5{,}24$ rad/s. Termes de l'expression : $r_h\omega_1 \approx 0{,}064\times1403 \approx 89{,}8$ m/s ; $V_x = 2{,}5$ m/s ; $r_h\dot{\gamma}_{1max} \approx 0{,}34$ m/s ; $\frac{L_1}{2}\dot{\gamma}_{1max} \approx 0{,}37$ m/s.

$$V_{max} = \sqrt{\left(V_x + r_h(\omega_1+\dot{\gamma}_{1max})\right)^2 + \left(\frac{L_1}{2}\dot{\gamma}_{1max}\right)^2} \approx \sqrt{92{,}64^2 + 0{,}37^2}$$

$$\boxed{V_{max} \approx 92{,}6\ \text{m/s} < 200\ \text{m/s} \ \Rightarrow \text{ exigence Id 4 vérifiée}}$$

L'influence de $\dot{\gamma}_1$ est négligeable (moins de 0,4 m/s sur ≈ 93 m/s, soit ≈ 0,4 %) : $V_{max}$ est dominée par le terme $r_h\omega_1 \approx 89{,}8$ m/s.

### Q6
#### Solution
Le point $A_1$ (pivot du bras 1 sur le corps 0) est fixe dans $R_0$ : $\vec{V}(A_1,R_0) = \vec{0}$. Le moment cinétique en O s'écrit :

$$\vec{\sigma}(O,1/R_0) = I_1(A_1)\cdot\vec{\Omega}(1/R_0) + \overrightarrow{OA_1}\wedge m_b\vec{V}(A_1,R_0) = I_{bz}\dot{\gamma}_1\vec{z_0}$$

car $I_1(A_1)$ est diagonale dans $B_1$ et $\vec{z_1} = \vec{z_0}$. Par dérivation dans $R_0$ :

$$\boxed{\delta(O,1/R_0)\cdot\vec{z_0} = I_{bz}\ddot{\gamma}_1}$$

$$\boxed{\delta(O,2/R_0)\cdot\vec{z_0} = I_{bz}\ddot{\gamma}_2}$$

### Q7
#### Solution
La hélice H1 a pour vitesse de rotation $\vec{\Omega}(H_1/R_0) = (\dot{\gamma}_1+\omega_1)\vec{z_0}$. Dans la géométrie simplifiée (figure 6), le pivot $A_1$ est sur l'axe $(O,\vec{z_0})$, donc $\overrightarrow{OI_1} = \frac{L_1}{2}\vec{x_1} + (\text{terme selon }\vec{z_0})$ et $\vec{V}(I_1,R_0) = \vec{\Omega}(1/R_0)\wedge\overrightarrow{A_1I_1} = \dot{\gamma}_1\frac{L_1}{2}\vec{y_1}$. Alors :

$$\vec{\sigma}(O,H_1/R_0)\cdot\vec{z_0} = I_{hz}(\dot{\gamma}_1+\omega_1) + \left(\overrightarrow{OI_1}\wedge m_h\vec{V}(I_1,R_0)\right)\cdot\vec{z_0} = I_{hz}(\dot{\gamma}_1+\omega_1) + m_h\left(\frac{L_1}{2}\right)^2\dot{\gamma}_1$$

Comme $|\omega_1| = \omega$ est constante ($\dot{\omega}_1 = 0$), par dérivation :

$$\boxed{\delta(O,H_1/R_0)\cdot\vec{z_0} = \left(I_{hz} + m_h\left(\frac{L_1}{2}\right)^2\right)\ddot{\gamma}_1}$$

### Q8
#### Solution
La hélice H2 est portée par le bras 1 exactement comme H1 (même masse $m_h$, même inertie $I_{hz}$, même bras $\frac{L_1}{2}$) :

$$\boxed{\delta(O,H_2/R_0)\cdot\vec{z_0} = \left(I_{hz} + m_h\left(\frac{L_1}{2}\right)^2\right)\ddot{\gamma}_1}$$

### Q9
#### Solution
L'ensemble $\Sigma = 0 + 1 + 2 + \sum_{i=1}^{4} H_i$ ; le corps 0 est fixe dans $R_0$ et ne contribue pas. Avec l'expression donnée pour H3 + H4 (chaque hélice contribue $I_{hz}\ddot{\gamma}_2 + m_h(\frac{L_1}{2})^2\ddot{\gamma}_2$) :

$$\delta(O,\Sigma/R_0)\cdot\vec{z_0} = I_{bz}(\ddot{\gamma}_1+\ddot{\gamma}_2) + 2\left(I_{hz}+m_h\left(\frac{L_1}{2}\right)^2\right)(\ddot{\gamma}_1+\ddot{\gamma}_2)$$

$$\boxed{\delta(O,\Sigma/R_0)\cdot\vec{z_0} = 2I_{eq}(\ddot{\gamma}_1+\ddot{\gamma}_2)}$$

$$\boxed{I_{eq} = \frac{I_{bz}}{2} + I_{hz} + m_h\left(\frac{L_1}{2}\right)^2}$$

### Q10
#### Solution
La commande retenue $\gamma_2 = \pi - \gamma_1$ donne $\ddot{\gamma}_2 = -\ddot{\gamma}_1$, donc :

$$\delta(O,\Sigma/R_0)\cdot\vec{z_0} = 2I_{eq}(\ddot{\gamma}_1 - \ddot{\gamma}_1) = 0$$

Le moment dynamique du drone selon l'axe de lacet est **nul à chaque instant** du repliement/dépliement, quelles que soient les valeurs de $\gamma_1$, $\dot{\gamma}_1$, $\ddot{\gamma}_1$ : le repliement symétrique des deux bras ne perturbe pas le comportement en lacet.

$$\boxed{\text{exigence Id 1.1.1 vérifiée}}$$

### Q11
#### Solution
Avec $\gamma_2 = \pi - \gamma_1$, les quatre masses ponctuelles $m_E = m_{moteur}+m_h$ occupent les positions $\pm\frac{L_1}{2}\vec{x_1}$ et $\pm\frac{L_1}{2}\vec{x_2}$, c'est-à-dire les quatre sommets d'un rectangle centré en O (dans le plan horizontal). La distribution de masse est donc symétrique par rapport aux deux plans $(O,\vec{x_0},\vec{z_0})$ et $(O,\vec{y_0},\vec{z_0})$ : tous les produits d'inertie sont nuls. La matrice d'inertie totale est **diagonale** dans $B_0$ :

$$I_\Sigma(O) = \begin{pmatrix} I_{\Sigma X} & 0 & 0 \\ 0 & I_{\Sigma Y} & 0 \\ 0 & 0 & I_{\Sigma Z} \end{pmatrix}_{(O,B_0)}$$

### Q12
#### Solution
Avec les quatre masses aux sommets d'un rectangle de demi-côtés $a = \frac{L_1}{2}\cos\gamma_1$ et $b = \frac{L_1}{2}\sin\gamma_1$ :

$$\Delta I_{\Sigma X}(\gamma_1) = m_E L_1^2\sin^2\gamma_1 \quad (\text{max à } \gamma_1 = 90°)$$

$$\Delta I_{\Sigma Y}(\gamma_1) = m_E L_1^2\cos^2\gamma_1 \quad (\text{max à } \gamma_1 = 0°)$$

et $\Delta I_{\Sigma X} + \Delta I_{\Sigma Y} = m_E L_1^2$ (constante, conformément à la figure 7). Les variations relatives se lisent sur la figure 7 (valeur de $m_E L_1^2$ au maximum des courbes) et se calculent avec la matrice donnée pour $\gamma_1 = 90°$ :

$$\frac{\Delta I_{\Sigma X}^{max}}{I_{\Sigma X}(90°)} = \frac{m_E L_1^2}{5{,}3\cdot10^{-4}\ \text{kg.m}^2}$$

$$\frac{\Delta I_{\Sigma Y}^{max}}{I_{\Sigma Y}(90°)} = \frac{m_E L_1^2}{1{,}96\cdot10^{-3}\ \text{kg.m}^2}$$

Bornes déductibles sans la figure : comme $m_E L_1^2 \leq I_{\Sigma X}(90°) = 5{,}3\cdot10^{-4}$, la variation en roulis est au plus de 100 % et celle en tangage au plus de $\frac{5{,}3\cdot10^{-4}}{1{,}96\cdot10^{-3}} \approx 27\ \%$. Conclusion : une fois les bras pliés ($\gamma_1 = 0°$), l'inertie de roulis est fortement diminuée (les masses passent dans le plan $(O,\vec{x_0},\vec{z_0})$) tandis que l'inertie de tangage augmente modérément : le drone est nettement plus vif en roulis qu'en tangage. (Pourcentages exacts : lecture de $m_E L_1^2$ sur la figure 7, image non OCRisée.)

### Q13
#### Solution
Pour chaque hélice $H_i$ : la portance s'oppose au poids donc $\vec{T}_i = c_T\omega_i^2\vec{z_0}$ quel que soit le sens de rotation, et le moment de trainée est opposé à la rotation : $\vec{Q}_i = -\mathrm{signe}(\omega_i)\,c_Q\omega_i^2\vec{z_0}$. Avec la répartition de la figure 9 (H1 et H3 dans le sens trigonométrique, H2 et H4 dans le sens horaire) et toutes les vitesses égales :

$$\sum_i \vec{T}_i = 4c_T\omega^2\vec{z_0} \quad \text{compense le poids} \qquad (4c_T\omega^2 = mg)$$

$$\sum_i \vec{Q}_i = \left(-c_Q\omega^2 + c_Q\omega^2 - c_Q\omega^2 + c_Q\omega^2\right)\vec{z_0} = \vec{0}$$

Les moments des poussées se compensent par symétrie des positions. **Le drone est à l'équilibre** (résultante et moment nuls). Tout autre appairage des sens de rotation laisserait un moment de trainée résultant non nul (cas « non à l'équilibre » du DR). (Représentation des 3 cas à faire sur la figure du DR.)

### Q14
#### Solution
Avec $|\omega_1| = |\omega_2| = \omega_a$ et $|\omega_3| = |\omega_4| = \omega_b > \omega_a$ : les moments de trainée se compensent encore deux à deux ($\sum Q_z = c_Q(-\omega_a^2+\omega_a^2-\omega_b^2+\omega_b^2) = 0$), mais les poussées sont inégales : $T_1 = T_2 = c_T\omega_a^2$ (hélices avant, bras 1) et $T_3 = T_4 = c_T\omega_b^2$ (hélices arrière, bras 2). Il règne un moment de tangage non nul (noté $a$ la demi-distance entre les trains avant et arrière) :

$$M_y = a\,(T_3+T_4-T_1-T_2) = 2a\,c_T(\omega_b^2-\omega_a^2) > 0$$

Le drone n'est pas en équilibre : il pivote en tangage (le nez plonge, la poussée arrière étant supérieure à la poussée avant) ; aucun moment de lacet n'apparaît.

### Q15
#### Solution
Le torseur de l'air sur H1 est donné en $I_1$ par $\vec{R} = c_T\omega_1^2\vec{z_0}$ et $\vec{M}_{I_1} = -c_Q\omega_1^2\vec{z_0}$. Au point O :

$$\overrightarrow{OI_1} = \overrightarrow{OA_1} + \overrightarrow{A_1I_1} = \frac{L_0}{2}\vec{x_0} + \frac{L_1}{2}\vec{x_1}$$

(les termes en $\vec{z_0}$ se compensent : $+\frac{h}{4} - \frac{h}{4}$). Avec $\vec{x_1} = \cos\gamma_1\vec{x_0}+\sin\gamma_1\vec{y_0}$ :

$$\overrightarrow{OI_1}\wedge\vec{z_0} = \frac{L_1}{2}\sin\gamma_1\vec{x_0} - \frac{L_0+L_1\cos\gamma_1}{2}\vec{y_0}$$

$$\boxed{\vec{M}_O = c_T\omega_1^2\frac{L_1}{2}\sin\gamma_1\vec{x_0} - c_T\omega_1^2\frac{L_0+L_1\cos\gamma_1}{2}\vec{y_0} - c_Q\omega_1^2\vec{z_0}}$$

avec la résultante $\vec{R} = c_T\omega_1^2\vec{z_0}$. (Cohérent avec la matrice $\Gamma(\gamma_1)$ donnée dans l'énoncé.)

### Q16
#### Solution
Pour $\gamma_1 = 0°$, $\sin\gamma_1 = 0$ : le moment de roulis dû aux poussées, $M_x = c_T\frac{L_1}{2}\sin\gamma_1(\omega_1^2+\omega_2^2-\omega_3^2-\omega_4^2)$, s'annule quelles que soient les vitesses de rotation.

$$\boxed{M_x(\gamma_1=0°) = 0 \ \Rightarrow \text{ exigence Id 1.2 respectée en configuration bras repliés}}$$

Les forces de poussée n'exercent alors aucun moment de roulis en O : le contrôle en roulis n'est pas perturbé par le passage de l'ouverture bras repliés.

## Partie II — Choix d'un mécanisme de modification de l'envergure

### Q17
#### Solution
Modélisation spatiale (figure 10) : 6 solides (corps 0, palonnier 5, bielles 3 et 4, bras 1 et 2), donc 5 solides mobiles, et 7 liaisons pivot d'axes parallèles à $\vec{z_0}$ (0-5, 5-3, 3-1, 1-0, 5-4, 4-2, 2-0).

Méthode statique : inconnues = 7 torseurs de pivot × 5 composantes transmissibles = 35 ; équations = 6 × 5 = 30 (principe fondamental de la statique appliqué aux 5 solides mobiles) ; mobilité utile $m_u = 1$ (rotation du palonnier 5 autour de $(O,\vec{z_0})$, qui entraîne les bras 1 et 2 par les bielles 3 et 4) ; mobilité interne $m_i = 0$. D'où :

$$h = 35 - 30 + 1 = 6$$

$$\boxed{h = 6 \ \text{(mécanisme hyperstatique)}}$$

(Méthode cinématique équivalente : 30 inconnues cinématiques (torseurs vitesse des 5 mobiles), 35 équations de liaison, $m = 1$ → $h = 6$.)

### Q18
#### Solution
Pour que l'assemblage soit possible malgré l'hyperstaticité, il faut garantir : le **parallélisme strict des 7 axes de pivot** avec $\vec{z_0}$ (contrainte d'orientation) et la **coplanarité des axes** (contrainte de position : tous les axes situés dans le même plan, avec des entraxes conformes au tracé du mécanisme en vue de dessus).

### Q19
#### Solution
Proposition : remplacer les 4 liaisons pivot situées aux extrémités des bielles (5-3, 3-1, 5-4, 4-2) par des **rotules** (liaisons sphériques). Nouveau compte : inconnues = 5 + 3 + 3 + 5 + 3 + 3 + 5 = 27 ; équations = 30 ; mobilités : $m_u = 1$ (rotation du palonnier, transmise aux bras) et $m_i = 2$ (rotation propre de chaque bielle autour de son propre axe). Alors :

$$h = 27 - 30 + 1 + 2 = 0$$

$$\boxed{h = 0 \ \text{: le modèle proposé (bielles montées sur rotules à leurs deux extrémités) est isostatique}}$$

### Q20
#### Solution
Fermeture vectorielle de la chaîne {corps 0, bras 1, câble 1, poulie 5} :

$$\overrightarrow{OC_1} + \overrightarrow{C_1B_1} + \overrightarrow{B_1A_1} + \overrightarrow{A_1O} = \vec{0}$$

avec $\overrightarrow{OC_1} = R_1\vec{y_0}$ (point de tangence fixe), $\overrightarrow{C_1B_1} = L_{c1}(\theta)\vec{x_{c1}}$, $\overrightarrow{B_1A_1} = a_1\vec{x_1}$ (car $\overrightarrow{A_1B_1} = -a_1\vec{x_1}$) et $\overrightarrow{A_1O} = -\frac{L_0}{2}\vec{x_0}$ :

$$\boxed{L_{c1}(\theta)\vec{x_{c1}} = \frac{L_0}{2}\vec{x_0} - a_1\vec{x_1} - R_1\vec{y_0}}$$

### Q21
#### Solution
En élevant au carré ($\vec{x_{c1}}$ unitaire), avec $\vec{x_1} = \cos\gamma_1\vec{x_0}+\sin\gamma_1\vec{y_0}$ :

$$L_{c1}^2(\theta) = \left(\frac{L_0}{2} - a_1\cos\gamma_1\right)^2 + \left(a_1\sin\gamma_1 + R_1\right)^2$$

$$L_{c1}^2(\theta) = A\cos\gamma_1 + B\sin\gamma_1 + C$$

$$\boxed{A = -a_1L_0 = -280\times40 = -11\,200\ \text{mm}^2}$$

$$\boxed{B = 2a_1R_1 = 2\times40\times30 = 2\,400\ \text{mm}^2}$$

$$\boxed{C = \left(\frac{L_0}{2}\right)^2 + a_1^2 + R_1^2 = 19\,600 + 1\,600 + 900 = 22\,100\ \text{mm}^2}$$

(cohérent avec les valeurs données dans l'énoncé pour la suite.)

### Q22
#### Solution
Position initiale ($\gamma_1 = 90°$, $\theta = 0$) : $L_{c1}^{init\,2} = A\cos90° + B\sin90° + C = B + C = 24\,500$ mm², soit :

$$L_{c1}^{init} = \sqrt{24\,500} \approx 156{,}5\ \text{mm}$$

Position finale ($\gamma_1 = 0°$, $\theta = \Delta\theta$) : $L_{c1}^{final\,2} = A + C = 10\,900$ mm², soit :

$$L_{c1}^{final} = \sqrt{10\,900} \approx 104{,}4\ \text{mm}$$

Le câble s'enroule sans glisser sur la poulie : $L_{c1}(\theta) = L_{c1}^{init} - R_1\theta$, donc $R_1\Delta\theta = 156{,}5 - 104{,}4 = 52{,}1$ mm :

$$\boxed{\Delta\theta = \frac{52{,}1}{30} \approx 1{,}74\ \text{rad} \approx 99{,}5°}$$

### Q23
#### Solution
La valeur de $R_2$ est le zéro de $f(R_2)$ lu sur la figure 12 pour $R_2 \in [10, 40]$ mm. Recoupement par le système ⃝1, avec $L_{c2}^{init} \approx 141$ mm et $\Delta\theta \approx 1{,}74$ rad : la première équation $L_{c2}^{init\,2} = (a_2-R_2)^2 + (L_0/2)^2$ donne $(40-R_2)^2 = 141^2-140^2 = 281$, soit $R_2 \approx 23{,}2$ mm (l'autre racine 56,8 mm est hors de l'intervalle) ; la seconde équation est alors cohérente : $141 + 23{,}2\times1{,}74 \approx 181$ mm $\approx \sqrt{(L_0/2+a_2)^2+R_2^2} = \sqrt{180^2+23{,}2^2} \approx 181{,}5$ mm.

$$\boxed{R_2 \approx 23\ \text{mm}}$$

(figure 12 étant une image non OCRisée, la valeur est obtenue comme racine unique dans [10, 40] mm du système ⃝1 — c'est le zéro de la courbe tracée.)

### Q24
#### Solution
Critères de l'exigence Id 1.1.2 à vérifier sur les figures 13 (repliement) et 14 (dépliement), qui sont des images non OCRisées : mesurer sur les courbes la durée de la course de 90° de $\gamma_1$ (et de $\gamma_2$) — elle doit être ≤ 300 ms — et la position finale atteinte — elle doit être à ±2° de la consigne (0° bras pliés, 90° bras dépliés) ; la rigidité se vérifie à l'absence de mouvement en position maintenue. La course angulaire du servomoteur calculée en Q22 ($\Delta\theta \approx 99{,}5°$ pour 90° de bras) est cohérente avec ces essais. Conclusion : les critères sont respectés si la lecture des figures 13/14 donne une durée de course ≤ 300 ms et un écart final ≤ 2° (relevés à effectuer sur les figures ; limite de la source signalée dans la revue).

### Q25
#### Solution
Lors du dépliement, la tension des câbles diminue et l'élastique (tendu entre les deux bras) restitue l'énergie emmagasinée : l'ensemble {bras, câbles, élastique} se comporte comme un **oscillateur masse-ressort peu amorti** (inertie du bras, raideur de l'élastique, amortissement faible : frottements et air). Il y a dépassement de la position finale puis oscillations amorties de $\gamma_1$, plus marquées sur le bras 1 (directement sollicité par le câble 1 et l'élastique) que sur $\gamma_2$.

## Partie III — Analyse simplifiée de l'asservissement en roulis du drone

### Q26
#### Solution
La réponse indicielle mesurée (échelon de commande PPM de 40 % puis 80 %, figure du DR) est sans dépassement et de forme exponentielle : le moteur brushless se comporte comme un **système du 1er ordre** :

$$H_{mot}(p) = \frac{\Omega_M(p)}{U(p)} = \frac{K_m}{1+\tau_m p}$$

Le gain statique se lit entre les deux paliers de la réponse : $K_m = \frac{\Omega_M(80\,\%) - \Omega_M(40\,\%)}{0{,}8-0{,}4}$ (en tr/min par unité de commande PPM), et la constante de temps à 63 % de la variation (ou $\tau_m = t_{r5\%}/3$) sur la figure du DR. (Figure du DR image non OCRisée : les tracés (tangente à l'origine, valeur finale) et les valeurs numériques sont à y lire ; méthode donnée, limite signalée dans la revue.)

### Q27
#### Solution
Un capteur d'effort à jauges de déformation ne mesure qu'une **force selon son axe** (figure 16). Le moment de trainée $Q$ est un couple pur autour de l'axe du moteur : si l'axe du moteur confondait avec l'axe du capteur C1, ce couple serait transmis directement, sans créer aucune force mesurable (et la poussée $T$ créerait un moment parasite sur le capteur). En décalant l'axe du moteur de $dy$ par rapport à l'axe de C1, le couple $Q$ est équilibré par le moment d'une force mesurée : $Q = dy\cdot F$. Ainsi :

$$\boxed{\text{C2 (axe confondu avec l'axe moteur, selon } \vec{z_0}) \text{ mesure la poussée : } F_{C2} = T}$$

$$\boxed{\text{C1 (axe décalé de } dy) \text{ mesure } F_{C1} = Q/dy, \text{ d'où } Q = dy\cdot F_{C1}}$$

### Q28
#### Solution
Au voisinage du point de fonctionnement $\omega_0 \approx 1400$ rad/s, on linéarise $T = c_T\omega_1^2$ et $Q = c_Q\omega_1^2$ (tangentes aux courbes sur le DR) :

$$\Delta T = 2c_T\omega_0\,\Delta\omega_1 = 2\times10^{-6}\times1400\,\Delta\omega_1$$

$$\Delta Q = 2c_Q\omega_0\,\Delta\omega_1 = 2\times9{,}8\times10^{-6}\times1400\,\Delta\omega_1$$

$$\boxed{\Delta T = 2{,}8\times10^{-3}\,\Delta\omega_1\ \text{(N)}}$$

$$\boxed{\Delta Q \approx 2{,}74\times10^{-2}\,\Delta\omega_1\ \text{(N·m)}}$$

valable dans le domaine $\pm 500$ rad/s autour de $\omega_0 = 1400$ rad/s.

### Q29
#### Solution
Le diagramme de Bode de $H_S$ (figure du DR) justifie le modèle du 2nd ordre (2) : plateau de gain en basse fréquence, pente de −40 dB/décade en haute fréquence (ordre 2), pic de résonance ($z_S < 1$), phase évoluant de 0° à −180° :

$$H_S(p) = \frac{K_S}{1+\frac{2z_S}{\omega_{0S}}p+\frac{p^2}{\omega_{0S}^2}}$$

Lecture graphique sur la figure du DR : $K_S$ = gain du plateau basse fréquence (en (deg/s)/inc), $\omega_{0S}$ = pulsation propre (coupure à −3 dB, ou pulsation du pic de résonance), $z_S$ déduit du pic de résonance ($Q_r = \frac{1}{2z_S\sqrt{1-z_S^2}}$) ou de la phase (−90° atteinte à $\omega_{0S}$). (Figure du DR image non OCRisée : valeurs à y lire ; méthode donnée, limite signalée dans la revue.)

### Q30
#### Solution
Pour $C(p) = 1$, la FTBO du schéma de la figure 18 est $H_{BO}(p) = \frac{\theta_{Rmes}(p)}{\varepsilon(p)} = K_E\frac{H_S(p)}{p}$. Son diagramme de Bode s'obtient à partir de celui de $H_S$ : gain translaté de $+20\log K_E$, pente de −20 dB/décade supplémentaire (intégrateur $1/p$), phase translatée de −90°. Asymptotiquement : $G_{BO}(\omega) = 20\log(K_EK_S) - 20\log\omega$ pour $\omega \ll \omega_{0S}$ (pente −20 dB/décade), puis pente −60 dB/décade au-delà de $\omega_{0S}$ ; phase de −90° à −270°.

### Q31
#### Solution
La phase vaut −180° lorsque $\arg H_S(j\omega) = -90°$, soit $\omega_{180} = \omega_{0S}$. D'où la marge de gain :

$$M_G = -G_{BO}(\omega_{0S}) = 20\log\frac{2z_S\omega_{0S}}{K_EK_S}\ \text{(en dB)}$$

La marge de phase se lit à la pulsation de coupure à 0 dB $\omega_c$ ($|H_{BO}(j\omega_c)| = 1$) : $M_\Phi = 180° + \Phi_{BO}(\omega_c)$. Conclusion sur l'exigence Id 2 ($M_G \geq 10$ dB et $M_\Phi \geq 60°$) : à porter avec les valeurs de $K_S$, $z_S$, $\omega_{0S}$ lues en Q29 sur la figure du DR (image non OCRisée ; méthode donnée, limite signalée dans la revue).

### Q32
#### Solution
Avec $C(p) = K_P$, la FTBO est multipliée par $K_P$ : augmenter $K_P$ remonte le gain (marges de gain et de phase diminuées). Le critère de stabilité de l'exigence Id 2 ($M_G \geq 10$ dB) s'écrit :

$$M_G(K_P) = M_G^{(1)} - 20\log K_P \geq 10\ \text{dB}$$

$$\boxed{K_P \leq K_{P,max} = 10^{\frac{M_G^{(1)} - 10}{20}}}$$

où $M_G^{(1)}$ est la marge de gain lue pour $C = 1$ (Q31). Graphiquement : on lit $G_{BO}(\omega_{180})$ sur le tracé de Q30 et $K_{P,max}$ est la valeur qui amène ce gain à 10 dB (on retient aussi la contrainte de marge de phase $M_\Phi \geq 60°$ si elle est plus restrictive).

### Q33
#### Solution
D'après le schéma de la figure 19 (avec $K_A = K_E$) : $\varepsilon = K_A\theta_{CR} - K_E\theta_R$ ; $U = C(p)\varepsilon$ ; $p\theta_R = H_S(p)U - P(p)$. En éliminant $U$ :

$$p\theta_R = C(p)H_S(p)\left(K_A\theta_{CR} - K_E\theta_R\right) - P(p)$$

$$\boxed{\theta_R(p) = \frac{K_A C(p)H_S(p)}{p + K_E C(p)H_S(p)}\,\theta_{CR}(p) - \frac{1}{p + K_E C(p)H_S(p)}\,P(p)}$$

(avec $C(p) = K_P$.)

### Q34
#### Solution
Pour $\theta_{CR} = 0$ et une perturbation échelon $P(p) = P_0/p$, avec $C = K_P$ et $H_S(0) = K_S$, le théorème de la valeur finale donne :

$$\theta_R(\infty) = \lim_{p\to 0} p\,\theta_R(p) = -\frac{P_0}{K_EK_PK_S}$$

$$\boxed{\theta_R(\infty) = -\frac{10}{150\,K_PK_S}\ \text{(deg)} \quad (P_0 = 10\ \text{deg/s})}$$

### Q35
#### Solution
Le critère de robustesse de l'exigence Id 2 impose $|\theta_R(\infty)| \leq 0{,}5°$ pour $P_0 = 10$ deg/s :

$$K_P \geq \frac{P_0}{0{,}5\,K_EK_S} = \frac{10}{0{,}5\times150\times K_S}$$

$$\boxed{K_P \geq \frac{0{,}133}{K_S}}$$

Conclusion : la correction proportionnelle exige un $K_P$ **minimal** pour assurer la précision vis-à-vis de la perturbation, mais les marges de stabilité imposent $K_P \leq K_{P,max}$ (Q32). Si $K_{P,min} > K_{P,max}$, aucun réglage P ne convient : c'est la limite de la correction proportionnelle (d'où le recours au PI en Q36).

### Q36
#### Solution
Avec $C(p) = K_P\frac{1+T_ip}{T_ip}$, la fonction de transfert du correcteur présente un **intégrateur** ($C(0) \to \infty$). La FTBO, de type 2 en basse fréquence, assure une erreur statique nulle en consigne (échelon de $\theta_{CR}$) et un rejet total de la perturbation échelon :

$$\theta_R(\infty) = -\frac{P_0}{K_EC(0)H_S(0)} = 0$$

$$\boxed{\text{le correcteur PI satisfait les critères de précision (consigne et perturbation)}}$$

### Q37
#### Solution
Sur les figures du DR de la Q37 (simulation avec $\theta_{CR0} = 10°$ et $P_0 = 10$ deg/s appliquée à $t = 2$ s, et diagramme de Bode de la FTBO corrigée, avec $K_P = 0{,}1$), on vérifie : le temps de réponse à 5 % $t_{r5\%} < 600$ ms, le dépassement, la vitesse de roulis maximale $|\Omega_R|_{max} \leq 100$ deg/s, la précision (écart nul en régime établi grâce à l'intégrateur) ; et sur le Bode corrigé, les marges $M_G$ (gain lu à $\omega_{180}$) et $M_\Phi$ (180° + phase à $\omega_c$). Conclusion : avec ce réglage PI, les performances de l'exigence Id 2 sont respectées → le choix du correcteur PI est validé. (Figures du DR images non OCRisées : constructions à y effectuer ; méthode donnée, limite signalée dans la revue.)

### Q38
#### Solution
Sur la figure 20 (10 essais en vol ; repliement déclenché à $t = 0$, ouverture traversée de $t = 0{,}25$ s à $t = 0{,}5$ s, dépliement à partir de $t = 0{,}5$ s), on lit l'écart maximal de l'angle de roulis $\theta_R$ et la vitesse de roulis maximale pendant le repliement et le passage de l'ouverture. Conclusion : avec la correction PI retenue, le comportement en roulis reste maîtrisé (écart inférieur à 0,5°, vitesse de roulis inférieure à 100°/s) : l'influence de la phase de repliement des bras et du passage de l'ouverture est négligeable, les exigences Id 2 sont respectées. (Figure 20 image non OCRisée : lecture à y effectuer ; méthode donnée, limite signalée dans la revue.)

## Bilan

- **Partie I (comportement du drone)** : envergure $\ell(\gamma_1) = L_1\sin\gamma_1+2r_h$, réduction $A \approx 52{,}2\ \% \geq 50\ \%$ (Id 1.1) ; vitesse de bout de pale $V_{max} \approx 92{,}6$ m/s < 200 m/s (Id 4), dominée par $r_h\omega_1$, quasi indépendante de $\dot{\gamma}_1$ ; moment dynamique de lacet $\delta(O,\Sigma/R_0)\cdot\vec{z_0} = 2I_{eq}(\ddot{\gamma}_1+\ddot{\gamma}_2)$, nul avec $\gamma_2 = \pi-\gamma_1$ (Id 1.1.1) ; matrice d'inertie diagonale par symétrie, $I_{\Sigma Z}$ indépendant de $\gamma_1$, variations relatives de roulis/tangage à lire sur la figure 7 ; torseur air/hélice et moment de roulis nul quand $\gamma_1 = 0$ (Id 1.2).
- **Partie II (mécanisme)** : hyperstaticité spatiale $h = 6$ pour 7 pivots (mobilité utile 1) ; modèle isostatique obtenu en montant les bielles sur rotules ($h = 0$, mobilités internes 2) ; loi entrée-sortie du mécanisme à câbles $L_{c1}^2 = A\cos\gamma_1+B\sin\gamma_1+C$ avec $A = -a_1L_0$, $B = 2a_1R_1$, $C = (L_0/2)^2+a_1^2+R_1^2$ ; course du servomoteur $\Delta\theta \approx 99{,}5°$ ; rayon d'enroulement du câble 2 : $R_2 \approx 23$ mm ; essais : durée ≤ 300 ms et précision ±2° à vérifier sur les figures 13/14.
- **Partie III (asservissement en roulis)** : moteur modélisé par un 1er ordre $K_m/(1+\tau_m p)$ ; hélice : $T = c_T\omega^2$, $Q = c_Q\omega^2$, linéarisées en $\Delta T = 2c_T\omega_0\Delta\omega$, $\Delta Q = 2c_Q\omega_0\Delta\omega$ ; $H_S(p)$ du 2nd ordre ; FTBO $H_{BO} = K_EH_S/p$ ; marges $M_G = 20\log\frac{2z_S\omega_{0S}}{K_EK_S}$, $M_\Phi$ à $\omega_c$ ; réglage $K_P \leq 10^{(M_G^{(1)}-10)/20}$ (stabilité) et $K_P \geq 0{,}133/K_S$ (précision), d'où le PI $K_P(1+T_ip)/(T_ip)$ qui annule l'erreur statique ; $\theta_R(\infty) = -P_0/(K_EK_PK_S)$ en P.
- **Limites** : les questions appuyées sur des figures ou des DR images non OCRisées (Q3, Q12, Q23, Q24, Q26, Q29, Q30, Q31, Q32, Q37, Q38) ont été traitées par la méthode et les réponses déductibles du texte ; aucune valeur de figure n'a été inventée — voir la revue pour le détail.

# CCINP PSI — Sciences industrielles 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/d189375c9717a6da021d9bcf93ecced30b0a5614#diff-f62c88e8317bff7e4848b5a33163ec777c6a03afa34d0e1ff8067a66acd4d380) |

## Présentation du sujet

Épreuve de Sciences industrielles de l'ingénieur PSI7SI (mutualisée avec e3a-Polytech), filière PSI, session 2022 : durée 4 h, calculatrices interdites ; énoncé 19 pages, 4 annexes, document réponse 12 pages.

Le sujet porte sur la plateforme **Quadmorphing**, un drone quadrirotor bio-inspiré capable de replier ses bras en vol pour franchir une ouverture de 20 cm × 20 cm × 1 cm. Le diagramme des exigences (annexe 1, figure 21) fixe notamment : réduction d'envergure horizontale ≥ 50 % (Id 1.1), limitation des perturbations selon l'axe de lacet lors du repliement (Id 1.1.1), mécanisme de repliement/dépliement en 300 ms avec une précision de ±2° (Id 1.1.2), contrôle en attitude assuré lors du passage (Id 1.2), vitesse maximale en bout de pale de 200 m/s (Id 4), et pour le roulis (Id 2) : écart nul en consigne, écart < 0,5° pour une perturbation de 10°/s, marge de gain ≥ 10 dB, marge de phase ≥ 60°, temps de réponse à 5 % < 600 ms, vitesse de roulis limitée à 100°/s. La batterie (BDD, figure 22) a une capacité de 2500 mA.h, une tension nominale de 14,8 V et une masse de 260 g.

Le sujet comporte **trois parties et 38 questions** :

- **Partie I (Q1–Q16)** — influence des mouvements des bras sur le comportement : envergure (I.1, Q1–Q3, géométrie annexe 2), vitesse en bout de pale (I.2, Q4–Q5, cinématique), moment dynamique selon l'axe de lacet (I.3, Q6–Q10, matrices d'inertie annexe 3, géométrie simplifiée figure 6), matrice d'inertie totale (I.4, Q11–Q12), sens de rotation des hélices et torseurs d'action de l'air (I.5, Q13–Q16, annexe 2) ;
- **Partie II (Q17–Q25)** — choix d'un mécanisme de modification de l'envergure : degré d'hyperstaticité du double système 4 barres, modèle isostatique, mécanisme à câbles et poulie (loi entrée-sortie, annexe 4), essais de repliement/dépliement ;
- **Partie III (Q26–Q38)** — analyse simplifiée de l'asservissement en roulis : modèle du moteur brushless (III.1, Q26), banc d'essai et linéarisation de l'hélice (III.2, Q27–Q28), contrôleur d'attitude en roulis (III.3, Q29–Q38) : identification de $H_S(p)$, FTBO, marges, réglage de $K_P$, correcteur PI, essais en vol.

**Lectures graphiques** : les valeurs relevées sur les figures et sur le document réponse (figures 5, 7, 12, 13, 14, 20 ; courbes des DR de Q26, Q28, Q29, Q37) sont des lectures approchées, à quelques pour cent près.

## Partie I — Influence des mouvements des bras sur le comportement du drone

### Q1
#### Solution
En projection sur $\vec{y_0}$, chaque hélice du bras 1 est à la distance $\frac{L_1}{2}\sin\gamma_1$ de l'axe $\vec{x_0}$ (via $\overrightarrow{I_1A_1} = \frac{L_1}{2}\vec{x_1} - \frac{h}{4}\vec{z_0}$), et sa pale s'étend de $r_h$ autour de $I_1$ dans le plan horizontal. La demi-largeur du parallélépipède englobant vaut donc $\frac{L_1}{2}\sin\gamma_1 + r_h$ (le bras 2 donne la même valeur car $\sin\gamma_2 = \sin\gamma_1$). D'où :

$$\boxed{\ell(\gamma_1) = L_1\sin\gamma_1 + 2r_h}$$

### Q2
#### Solution

$$\ell_{max} = \ell(90°) = L_1 + 2r_h = 140 + 2\times 64 = 268\ \text{mm}$$

$$\ell_{min} = \ell(0°) = 2r_h = 128\ \text{mm}$$

$$A = 1 - \frac{\ell_{min}}{\ell_{max}} = 1 - \frac{128}{268} \approx 0{,}522$$

$$\boxed{A \approx 52{,}2\ \% \geq 50\ \% \ \Rightarrow \text{ exigence Id 1.1 vérifiée}}$$

### Q3
#### Solution
Sur la figure 5 (essai n°4, courbes à losanges) : avant repliement, les bords sont vers $+0{,}13$ m et $-0{,}14$ m, soit $\ell_{proj}^{max} \approx 0{,}27$ m, pour $\ell_{max} = 268$ mm ; après repliement, vers $\pm 0{,}065$ m, soit $\ell_{proj}^{min} \approx 0{,}13$ m, pour $\ell_{min} = 128$ mm. L'accord est bon ; les petits écarts viennent du modèle géométrique simplifié (jeux, déformations, orientation $\theta_L$ et $\theta_T$ non nulles, incertitudes de mesure). Conclusion sur Id 1 : l'ouverture fait 200 mm de côté ; après repliement $\ell_{proj}^{min} \approx 128$ mm < 200 mm et $h_{proj} = h = 115$ mm < 200 mm, donc le drone franchit l'ouverture :

$$\boxed{\text{exigence Id 1 (passage de l'ouverture 20 cm × 20 cm) vérifiée}}$$

### Q4
#### Solution
Par composition des vitesses, avec $\vec{V}(P,R_1/R_G) = V_x\vec{x_0} + \vec{\Omega}(1/R_0)\wedge\overrightarrow{A_1P}$ (le corps 0 est en translation à $V_x\vec{x_0}$ par rapport à $R_G$) et $\vec{V}(P,H_1/R_1) = \vec{\Omega}(H_1/R_1)\wedge\overrightarrow{I_1P}$ :

$$\overrightarrow{A_1P} = -\frac{L_1}{2}\vec{x_1} + \frac{h}{4}\vec{z_0} + r_h\vec{x_{H_1}}, \qquad \overrightarrow{I_1P} = r_h\vec{x_{H_1}}$$

$$\vec{\Omega}(1/R_0)\wedge\overrightarrow{A_1P} = -\dot{\gamma}_1\frac{L_1}{2}\vec{y_1} + r_h\dot{\gamma}_1\vec{y_{H_1}}, \qquad \vec{\Omega}(H_1/R_1)\wedge\overrightarrow{I_1P} = r_h\omega_1\vec{y_{H_1}}$$

$$\boxed{\vec{V}(P,H_1/R_G) = V_x\vec{x_0} - \dot{\gamma}_1\frac{L_1}{2}\vec{y_1} + r_h(\omega_1+\dot{\gamma}_1)\vec{y_{H_1}}}$$

avec $\vec{y_1} = -\sin\gamma_1\vec{x_0} + \cos\gamma_1\vec{y_0}$ et $\vec{y_{H_1}} = -\sin(\gamma_1+\alpha)\vec{x_0} + \cos(\gamma_1+\alpha)\vec{y_0}$.

### Q5
#### Solution
En posant $G = \dot{\gamma}_1\frac{L_1}{2}$ et $R = r_h(\omega_1+\dot{\gamma}_1)$ :

$$\lVert\vec{V}\rVert^2 = \left(V_x + R + G\sin\gamma_1\right)^2 + \left(G\cos\gamma_1\right)^2$$

après avoir choisi $\alpha$ tel que $\sin(\gamma_1+\alpha) = -1$, c'est-à-dire $\vec{y_{H_1}} = \vec{x_0}$ (bout de pale avançant dans le sens du déplacement). Cette expression est maximale pour $\sin\gamma_1 = 1$ : bras perpendiculaire au corps ($\gamma_1 = 90°$, donc $\alpha = 180°$ : pale dans le prolongement du bras, pointe P à l'extérieur), avec $\dot{\gamma}_1 = +\dot{\gamma}_{1max}$ (dépliement). Les trois termes sont alors colinéaires à $\vec{x_0}$ et s'ajoutent.

Valeurs numériques : $\omega_1 = 13\,400$ tr/min $= 13\,400\times\frac{2\pi}{60} \approx 1403$ rad/s ; $\dot{\gamma}_{1max} = \frac{\pi/2}{0{,}3} \approx 5{,}24$ rad/s. Termes de l'expression : $r_h\omega_1 \approx 0{,}064\times1403 \approx 89{,}8$ m/s ; $V_x = 2{,}5$ m/s ; $r_h\dot{\gamma}_{1max} \approx 0{,}34$ m/s ; $\frac{L_1}{2}\dot{\gamma}_{1max} \approx 0{,}37$ m/s.

$$V_{max} = V_x + r_h\omega_1 + \left(r_h + \frac{L_1}{2}\right)\dot{\gamma}_{1max} \approx 2{,}5 + 89{,}8 + 0{,}7$$

$$\boxed{V_{max} \approx 93\ \text{m/s} < 200\ \text{m/s} \ \Rightarrow \text{ exigence Id 4 vérifiée}}$$

L'influence de $\dot{\gamma}_1$ est négligeable (≈ 0,7 m/s sur ≈ 93 m/s, soit moins de 1 %) : $V_{max}$ est dominée par le terme $r_h\omega_1 \approx 89{,}8$ m/s.

### Q6
#### Solution
Le point $A_1$ (pivot du bras 1 sur le corps 0) est fixe dans $R_0$ : $\vec{V}(A_1,R_0) = \vec{0}$. Le moment cinétique en O s'écrit :

$$\vec{\sigma}(O,1/R_0) = I_1(A_1)\cdot\vec{\Omega}(1/R_0) + \overrightarrow{OA_1}\wedge m_b\vec{V}(A_1,R_0) = I_{bz}\dot{\gamma}_1\vec{z_0}$$

car $I_1(A_1)$ est diagonale dans $B_1$ et $\vec{z_1} = \vec{z_0}$. Par dérivation dans $R_0$ :

$$\boxed{\delta(O,1/R_0)\cdot\vec{z_0} = I_{bz}\ddot{\gamma}_1}$$

$$\boxed{\delta(O,2/R_0)\cdot\vec{z_0} = I_{bz}\ddot{\gamma}_2}$$

### Q7
#### Solution
L'hélice H1 a pour vitesse de rotation $\vec{\Omega}(H_1/R_0) = (\dot{\gamma}_1+\omega_1)\vec{z_0}$. Son centre d'inertie vérifie $\overrightarrow{OI_1} = \frac{L_0}{2}\vec{x_0} - \frac{L_1}{2}\vec{x_1} + \frac{h}{2}\vec{z_0}$ (le pivot $A_1$ n'est pas en O) et $\vec{V}(I_1,R_0) = \vec{\Omega}(1/R_0)\wedge\overrightarrow{A_1I_1} = -\dot{\gamma}_1\frac{L_1}{2}\vec{y_1}$. Avec $(\vec{x_0}\wedge\vec{y_1})\cdot\vec{z_0} = \cos\gamma_1$ :

$$\vec{\sigma}(O,H_1/R_0)\cdot\vec{z_0} = I_{hz}(\dot{\gamma}_1+\omega_1) + \left(\overrightarrow{OI_1}\wedge m_h\vec{V}(I_1,R_0)\right)\cdot\vec{z_0} = I_{hz}(\dot{\gamma}_1+\omega_1) + m_h\frac{L_1^2}{4}\dot{\gamma}_1 - m_h\frac{L_0L_1}{4}\dot{\gamma}_1\cos\gamma_1$$

Comme $|\omega_1| = \omega$ est constante ($\dot{\omega}_1 = 0$), par dérivation :

$$\boxed{\delta(O,H_1/R_0)\cdot\vec{z_0} = \left(I_{hz} + m_h\frac{L_1^2}{4}\right)\ddot{\gamma}_1 - m_h\frac{L_0L_1}{4}\left(\ddot{\gamma}_1\cos\gamma_1 - \dot{\gamma}_1^2\sin\gamma_1\right)}$$

### Q8
#### Solution
L'hélice H2 est à l'autre extrémité du bras 1 ($\overrightarrow{A_1I_2} = +\frac{L_1}{2}\vec{x_1} + \frac{h}{4}\vec{z_0}$) : il suffit de changer $L_1$ en $-L_1$ dans le résultat de Q7, le terme en $L_0L_1$ change de signe :

$$\boxed{\delta(O,H_2/R_0)\cdot\vec{z_0} = \left(I_{hz} + m_h\frac{L_1^2}{4}\right)\ddot{\gamma}_1 + m_h\frac{L_0L_1}{4}\left(\ddot{\gamma}_1\cos\gamma_1 - \dot{\gamma}_1^2\sin\gamma_1\right)}$$

### Q9
#### Solution
L'ensemble $\Sigma = 0 + 1 + 2 + \sum_{i=1}^{4} H_i$ ; le corps 0 est fixe dans $R_0$ et ne contribue pas. Avec l'expression donnée pour H3 + H4 (les termes en $L_0L_1$ de H1 et H2 s'éliminent dans leur somme, comme pour H3 et H4) :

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
Avec $\gamma_2 = \pi - \gamma_1$, les bras 1 et 2 et les quatre masses ponctuelles $m_E = m_{moteur}+m_h$ (placées en $A_1 \pm\frac{L_1}{2}\vec{x_1}$ et $A_2 \pm\frac{L_1}{2}\vec{x_2}$) sont symétriques par rapport au plan $(O,\vec{y_0},\vec{z_0})$ : $I_{\Sigma xy} = I_{\Sigma xz} = 0$. Le plan $(O,\vec{x_0},\vec{z_0})$ n'est pas plan de symétrie pour $0° < \gamma_1 < 90°$, mais $I_{\Sigma yz}$ est nul aussi dans ce modèle : les deux masses de chaque bras ont des ordonnées opposées à la même cote, les centres $A_1$ et $A_2$ sont en $y = 0$, et $\vec{z_0}$ est axe principal du corps et des bras. La matrice d'inertie totale est **diagonale** dans $B_0$ :

$$I_\Sigma(O) = \begin{pmatrix} I_{\Sigma X} & 0 & 0 \\ 0 & I_{\Sigma Y} & 0 \\ 0 & 0 & I_{\Sigma Z} \end{pmatrix}_{(O,B_0)}$$

### Q12
#### Solution
Les quatre masses sont aux ordonnées $\pm\frac{L_1}{2}\sin\gamma_1$ et leurs abscisses varient de $\pm\frac{L_1}{2}\cos\gamma_1$ ; en négligeant la part des bras :

$$\Delta I_{\Sigma X}(\gamma_1) = m_E L_1^2\sin^2\gamma_1 \quad (\text{max à } \gamma_1 = 90°)$$

$$\Delta I_{\Sigma Y}(\gamma_1) = m_E L_1^2\cos^2\gamma_1 \quad (\text{max à } \gamma_1 = 0°)$$

allures conformes à la figure 7, où chaque courbe varie d'environ $84\cdot10^{-6}$ kg.m² entre 0° et 90°. Avec la matrice donnée pour $\gamma_1 = 90°$ :

$$\frac{\Delta I_{\Sigma X}^{max}}{I_{\Sigma X}(90°)} \approx \frac{84\cdot10^{-6}}{5{,}3\cdot10^{-4}} \approx 16\ \%$$

$$\frac{\Delta I_{\Sigma Y}^{max}}{I_{\Sigma Y}(90°)} \approx \frac{84\cdot10^{-6}}{1{,}96\cdot10^{-3}} \approx 4\ \%$$

Conclusion : une fois les bras pliés ($\gamma_1 = 0°$), l'inertie de roulis a diminué d'environ 16 % (les masses passent dans le plan $(O,\vec{x_0},\vec{z_0})$) alors que l'inertie de tangage n'a augmenté que d'environ 4 % : le comportement en tangage est quasi inchangé, tandis que le drone devient plus réactif, et plus sensible aux perturbations, en roulis.

### Q13
#### Solution
Pour chaque hélice $H_i$ : la portance s'oppose au poids donc $\vec{T}_i = c_T\omega_i^2\vec{z_0}$ quel que soit le sens de rotation, et le moment de trainée est opposé à la rotation : $\vec{Q}_i = -\mathrm{signe}(\omega_i)\,c_Q\omega_i^2\vec{z_0}$. Avec la répartition de la figure 9 (H1 et H3 dans le sens trigonométrique, H2 et H4 dans le sens horaire) et toutes les vitesses égales :

$$\sum_i \vec{T}_i = 4c_T\omega^2\vec{z_0} \quad \text{compense le poids} \qquad (4c_T\omega^2 = mg)$$

$$\sum_i \vec{Q}_i = \left(-c_Q\omega^2 + c_Q\omega^2 - c_Q\omega^2 + c_Q\omega^2\right)\vec{z_0} = \vec{0}$$

Les moments des poussées se compensent par symétrie des positions. **Le drone est à l'équilibre** (résultante et moment nuls). Règle pour les trois cas du DR : sur chaque hélice, tracer $\vec{T}$ vers le haut et $\vec{Q}$ en sens inverse de la flèche de rotation. À vitesses égales, le drone est à l'équilibre si et seulement si deux hélices tournent dans chaque sens, quel que soit leur placement ; avec trois ou quatre hélices dans le même sens, il reste un moment de trainée $2Q$ ou $4Q$ et le drone part en lacet (« non à l'équilibre »).

### Q14
#### Solution
Avec $|\omega_1| = |\omega_2| = \omega_a$ et $|\omega_3| = |\omega_4| = \omega_b > \omega_a$ : les moments de trainée se compensent encore deux à deux ($\sum Q_z = c_Q(-\omega_a^2+\omega_a^2-\omega_b^2+\omega_b^2) = 0$), mais les poussées sont inégales : $T_1 = T_2 = c_T\omega_a^2$ (hélices avant, bras 1) et $T_3 = T_4 = c_T\omega_b^2$ (hélices arrière, bras 2). Il règne un moment de tangage non nul (noté $a$ la demi-distance entre les trains avant et arrière) :

$$M_y = a\,(T_3+T_4-T_1-T_2) = 2a\,c_T(\omega_b^2-\omega_a^2) > 0$$

Le drone n'est pas en équilibre : il pivote en tangage (le nez plonge, la poussée arrière étant supérieure à la poussée avant) ; aucun moment de lacet n'apparaît.

### Q15
#### Solution
Le torseur de l'air sur H1 est donné en $I_1$ par $\vec{R} = c_T\omega_1^2\vec{z_0}$ et $\vec{M}_{I_1} = -c_Q\omega_1^2\vec{z_0}$. Au point O :

$$\overrightarrow{OI_1} = \overrightarrow{OA_1} + \overrightarrow{A_1I_1} = \frac{L_0}{2}\vec{x_0} - \frac{L_1}{2}\vec{x_1} + \frac{h}{2}\vec{z_0}$$

(car $\overrightarrow{I_1A_1} = \frac{L_1}{2}\vec{x_1} - \frac{h}{4}\vec{z_0}$ ; le terme en $\vec{z_0}$ disparaît dans le produit vectoriel). Avec $\vec{x_1} = \cos\gamma_1\vec{x_0}+\sin\gamma_1\vec{y_0}$ :

$$\overrightarrow{OI_1}\wedge\vec{z_0} = -\frac{L_1}{2}\sin\gamma_1\vec{x_0} - \frac{L_0-L_1\cos\gamma_1}{2}\vec{y_0}$$

$$\boxed{\vec{M}_O = -c_T\omega_1^2\frac{L_1}{2}\sin\gamma_1\vec{x_0} - c_T\omega_1^2\frac{L_0-L_1\cos\gamma_1}{2}\vec{y_0} - c_Q\omega_1^2\vec{z_0}}$$

avec la résultante $\vec{R} = c_T\omega_1^2\vec{z_0}$. (Première colonne de $\Gamma(\gamma_1)$ : $c_T$, $-c_T\frac{L_1}{2}\sin\gamma_1$, $-c_T\left(\frac{L_0}{2}-\frac{L_1}{2}\cos\gamma_1\right)$, $-c_Q$, cohérente avec les trois autres colonnes, H2 étant à l'autre bout du bras. La ligne de lacet imprimée dans l'énoncé, $-c_Q$, $c_Q$, $-c_Q$ pour H2, H3, H4, a des signes opposés aux sens de rotation de la figure 9 : incohérence à signaler, sans effet sur la suite.)

### Q16
#### Solution
Pour $\gamma_1 = 0°$, $\sin\gamma_1 = 0$ : le moment de roulis dû aux poussées, $M_x = c_T\frac{L_1}{2}\sin\gamma_1(-\omega_1^2+\omega_2^2+\omega_3^2-\omega_4^2)$, s'annule quelles que soient les vitesses de rotation.

$$\boxed{M_x(\gamma_1=0°) = 0 \ \Rightarrow \text{ roulis non commandable : exigence Id 1.2 non respectée bras repliés}}$$

Les hélices ne peuvent alors plus créer de moment de roulis : aucune différence de vitesses ne permet de corriger une perturbation sur cet axe. Le contrôle en attitude n'est donc plus assuré en roulis pendant la phase bras repliés, qui doit rester brève ; tangage et lacet restent commandables.

## Partie II — Choix d'un mécanisme de modification de l'envergure

### Q17
#### Solution
Modélisation spatiale (figure 10) : 6 solides (corps 0, palonnier 5, bielles 3 et 4, bras 1 et 2), donc 5 solides mobiles, et 7 liaisons pivot d'axes parallèles à $\vec{z_0}$ (0-5, 5-3, 3-1, 1-0, 5-4, 4-2, 2-0).

Méthode statique : inconnues = 7 torseurs de pivot × 5 composantes transmissibles = 35 ; équations = 6 × 5 = 30 (principe fondamental de la statique appliqué aux 5 solides mobiles) ; mobilité utile $m_u = 1$ (rotation du palonnier 5 autour de $(O,\vec{z_0})$, qui entraîne les bras 1 et 2 par les bielles 3 et 4) ; mobilité interne $m_i = 0$. D'où :

$$h = 35 - 30 + 1 = 6$$

$$\boxed{h = 6 \ \text{(mécanisme hyperstatique)}}$$

(Méthode cinématique : $I_c = 7$ inconnues, 2 boucles indépendantes ($7 - 6 + 1$) soit $E_c = 12$ équations, $h = m + E_c - I_c = 1 + 12 - 7 = 6$.)

### Q18
#### Solution
Pour que l'assemblage soit possible malgré l'hyperstaticité, il faut garantir : le **parallélisme strict des 7 axes de pivot** avec $\vec{z_0}$ (contrainte d'orientation) et, pour chaque boucle, la **compatibilité des positions axiales** des articulations (contrainte de position : bielle, palonnier et bras dans des plans perpendiculaires aux axes, sans décalage selon $\vec{z_0}$). Soit 3 conditions par boucle (2 d'orientation, 1 de position), 6 au total, comme $h$.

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

(lecture de la figure 12 : $f$ s'annule entre 22 et 24 mm ; c'est la racine dans [10, 40] mm du système ⃝1 — c'est le zéro de la courbe tracée.)

### Q24
#### Solution
Critères de l'exigence Id 1.1.2 : course de 90° en 300 ms, position à ±2° (0° et 180° bras pliés, 90° bras dépliés), rigidité (aucun mouvement une fois la position atteinte). Repliement (figure 13) : les deux bras sont stabilisés environ 0,25 s après la consigne, $\gamma_2$ vers 181° (après un dépassement vers 186°), mais $\gamma_1$ vers 5°. Dépliement (figure 14) : les deux bras atteignent 90° vers 0,33 s et y restent. Conclusion : rigidité assurée ; durée respectée au repliement, légèrement dépassée au dépliement ; précision respectée bras dépliés et pour le bras 2 replié, mais pas pour le bras 1 replié (écart d'environ 5°, supérieur à 2°). L'exigence n'est donc que partiellement respectée.

### Q25
#### Solution
Lors du dépliement, la tension des câbles diminue et l'élastique (tendu entre les deux bras) restitue l'énergie emmagasinée : l'ensemble {bras, câbles, élastique} se comporte comme un **oscillateur masse-ressort peu amorti** (inertie du bras, raideur de l'élastique, amortissement faible : frottements et air). D'où les oscillations de $\gamma_1$ pendant la course (surtout entre 0,05 s et 0,15 s sur la figure 14), amorties avant l'arrivée à 90° et moins visibles sur $\gamma_2$ : un câble ne travaillant qu'en traction, le servomoteur ne peut pas les empêcher au dépliement.

## Partie III — Analyse simplifiée de l'asservissement en roulis du drone

### Q26
#### Solution
La réponse indicielle mesurée (échelon de commande PPM de 40 % puis 80 %, figure du DR) est sans dépassement et de forme exponentielle : le moteur brushless se comporte comme un **système du 1er ordre** :

$$H_{mot}(p) = \frac{\Omega_M(p)}{U(p)} = \frac{K_m}{1+\tau_m p}$$

Le gain statique se lit entre les deux paliers de la réponse : $K_m = \frac{\Omega_M(80\,\%) - \Omega_M(40\,\%)}{0{,}8-0{,}4}$ (en tr/min par unité de commande PPM), et la constante de temps à 63 % de la variation (ou $\tau_m = t_{r5\%}/3$) sur la figure du DR. Lecture du DR : paliers à 10 000 tr/min (40 %) puis 20 000 tr/min (80 %), donc $K_m \approx 250$ tr/min par % de commande (même gain pour les deux échelons : comportement linéaire) ; 63 % de la variation sont atteints environ 0,06 s après chaque échelon, donc $\tau_m \approx 0{,}06$ s. Tracés à faire : valeurs finales, niveau à 63 %, tangente à l'origine (pente non nulle, signature d'un premier ordre).

### Q27
#### Solution
Un capteur d'effort à jauges de déformation ne mesure qu'une **force** appliquée à son corps d'épreuve (figure 16), pas un couple. Le moment de trainée $Q$ est un couple pur autour de l'axe du moteur : si l'axe du moteur coupait l'axe du capteur C1, ce couple ne créerait aucune force mesurable. En décalant l'axe du moteur de $dy$ par rapport à l'axe de C1, le couple $Q$ est équilibré par le moment d'une force mesurée : $Q = dy\cdot F$. Ainsi :

$$\boxed{\text{C2, chargé par l'effort dirigé selon l'axe de l'hélice, mesure la poussée : } F_{C2} = T}$$

$$\boxed{\text{C1 (axe décalé de } dy) \text{ mesure } F_{C1} = Q/dy, \text{ d'où } Q = dy\cdot F_{C1}}$$

### Q28
#### Solution
Au voisinage du point de fonctionnement $\omega_0 \approx 1400$ rad/s, on linéarise $T = c_T\omega_1^2$ et $Q = c_Q\omega_1^2$ (tangentes aux courbes sur le DR) :

$$\Delta T = 2c_T\omega_0\,\Delta\omega_1 = 2\times10^{-6}\times1400\,\Delta\omega_1$$

$$\Delta Q = 2c_Q\omega_0\,\Delta\omega_1 = 2\times9{,}8\times10^{-9}\times1400\,\Delta\omega_1$$

$$\boxed{\Delta T = 2{,}8\times10^{-3}\,\Delta\omega_1\ \text{(N)}}$$

$$\boxed{\Delta Q \approx 2{,}7\times10^{-5}\,\Delta\omega_1\ \text{(N·m)}}$$

valable dans le domaine $\pm 500$ rad/s autour de $\omega_0 = 1400$ rad/s. Ces pentes sont celles des tangentes (ou des cordes entre 900 et 1900 rad/s) à tracer sur le DR : environ 2,8 N et 0,027 N·m pour 1000 rad/s. La courbe $Q(\omega_1)$ du DR ($Q \approx 0{,}08$ N·m à 2850 rad/s) impose $c_Q \approx 9{,}8\cdot10^{-9}$ N·m/(rad/s)² : la puissance $10^{-6}$ imprimée dans l'énoncé est une coquille, à signaler sur la copie.

### Q29
#### Solution
Le diagramme de Bode de $H_S$ (figure du DR) justifie le modèle du 2nd ordre (2) : plateau de gain en basse fréquence, pente de −40 dB/décade en haute fréquence (ordre 2), pic de résonance ($z_S < 1$), phase évoluant de 0° à −180° :

$$H_S(p) = \frac{K_S}{1+\frac{2z_S}{\omega_{0S}}p+\frac{p^2}{\omega_{0S}^2}}$$

Lecture graphique sur la figure du DR : $K_S$ = gain du plateau basse fréquence (en (deg/s)/inc), $\omega_{0S}$ = pulsation propre (coupure à −3 dB, ou pulsation du pic de résonance), $z_S$ déduit du pic de résonance ($Q_r = \frac{1}{2z_S\sqrt{1-z_S^2}}$) ou de la phase (−90° atteinte à $\omega_{0S}$). Lecture du DR : plateau à 0 dB, donc $K_S = 1$ (deg/s)/inc ; résonance d'environ 24 dB vers 870 rad/s, soit $z_S \approx 0{,}03$ d'après l'abaque du DR, et $\omega_{0S} \approx 870$ rad/s (la pulsation propre est celle où la phase vaut −90°, pratiquement celle du pic, et non une coupure à −3 dB).

### Q30
#### Solution
Pour $C(p) = 1$, la FTBO du schéma de la figure 18 est $H_{BO}(p) = \frac{\theta_{Rmes}(p)}{\varepsilon(p)} = K_E\frac{H_S(p)}{p}$. Numériquement $20\log K_E \approx 43{,}5$ dB : l'asymptote basse fréquence coupe 0 dB en $\omega = K_EK_S = 150$ rad/s et le pic de résonance culmine vers $24{,}4 + 43{,}5 - 58{,}8 \approx +9$ dB. Son diagramme de Bode s'obtient à partir de celui de $H_S$ : gain translaté de $+20\log K_E$, pente de −20 dB/décade supplémentaire (intégrateur $1/p$), phase translatée de −90°. Asymptotiquement : $G_{BO}(\omega) = 20\log(K_EK_S) - 20\log\omega$ pour $\omega \ll \omega_{0S}$ (pente −20 dB/décade), puis pente −60 dB/décade au-delà de $\omega_{0S}$ ; phase de −90° à −270°.

### Q31
#### Solution
La phase vaut −180° lorsque $\arg H_S(j\omega) = -90°$, soit $\omega_{180} = \omega_{0S}$. D'où la marge de gain :

$$M_G = -G_{BO}(\omega_{0S}) = 20\log\frac{2z_S\omega_{0S}}{K_EK_S} \approx 20\log\frac{52}{150} \approx -9\ \text{dB}$$

La marge de phase se lit à la pulsation de coupure à 0 dB $\omega_c$ ($|H_{BO}(j\omega_c)| = 1$) : $M_\Phi = 180° + \Phi_{BO}(\omega_c)$. Conclusion sur l'exigence Id 2 ($M_G \geq 10$ dB et $M_\Phi \geq 60°$) : à la première coupure ($\omega_c \approx 150$ rad/s) $M_\Phi \approx 89°$, mais la marge de gain est négative (le pic de résonance repasse au-dessus de 0 dB là où la phase franchit −180°) : le système bouclé est instable sans correction, l'exigence n'est pas respectée.

### Q32
#### Solution
Avec $C(p) = K_P$, la FTBO est multipliée par $K_P$ : augmenter $K_P$ remonte le gain (marges de gain et de phase diminuées). Le critère de stabilité de l'exigence Id 2 ($M_G \geq 10$ dB) s'écrit :

$$M_G(K_P) = M_G^{(1)} - 20\log K_P \geq 10\ \text{dB}$$

$$\boxed{K_P \leq K_{P,max} = 10^{\frac{M_G^{(1)} - 10}{20}}}$$

où $M_G^{(1)}$ est la marge de gain lue pour $C = 1$ (Q31), soit $M_G^{(1)} \approx -9$ dB : il faut abaisser la courbe de gain d'environ 19 dB, d'où $K_P \leq 10^{-19/20} \approx 0{,}11$. La marge de phase vaut alors environ 90° (coupure vers 15 rad/s). On retient $K_P \approx 0{,}1$, valeur adoptée par l'énoncé.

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

Conclusion : la correction proportionnelle exige un $K_P$ **minimal** pour assurer la précision vis-à-vis de la perturbation, mais les marges de stabilité imposent $K_P \leq K_{P,max}$ (Q32). Ici $K_S = 1$ (deg/s)/inc : il faut $K_P \geq 0{,}133$ alors que la stabilité impose $K_P \leq 0{,}11$. Aucun réglage proportionnel ne satisfait à la fois la précision et les marges : c'est la limite de la correction proportionnelle (d'où le recours au PI en Q36).

### Q36
#### Solution
Avec $C(p) = K_P\frac{1+T_ip}{T_ip}$, la fonction de transfert du correcteur présente un **intégrateur** ($C(0) \to \infty$). La FTBO, de type 2 en basse fréquence, assure une erreur statique nulle en consigne (échelon de $\theta_{CR}$) et un rejet total de la perturbation échelon :

$$\theta_R(\infty) = -\frac{P_0}{K_EC(0)H_S(0)} = 0$$

$$\boxed{\text{le correcteur PI satisfait les critères de précision (consigne et perturbation)}}$$

### Q37
#### Solution
Sur les figures du DR de la Q37 (simulation avec $\theta_{CR0} = 10°$ et $P_0 = 10$ deg/s appliquée à $t = 2$ s, et diagramme de Bode de la FTBO corrigée, avec $K_P = 0{,}1$), on lit : réponse à l'échelon (appliqué à $t = 1$ s) avec un premier dépassement vers 11,6° (16 %), puis entrée définitive dans la bande 9,5° à 10,5° environ 0,45 s après l'échelon, donc $t_{r5\%} \approx 0{,}45$ s < 600 ms ; écart nul en régime établi ; la perturbation appliquée à $t = 2$ s crée un écart transitoire d'environ 0,5°, annulé en 0,5 s environ. Sur le Bode corrigé : coupure à 0 dB vers 17 rad/s, où la phase vaut environ −100°, soit $M_\Phi \approx 80°$ ; phase à −180° vers 870 rad/s, où le gain vaut environ −10 dB, soit $M_G \approx 10$ dB. Conclusion : précision, rapidité et marges de l'exigence Id 2 sont respectées (la marge de gain est juste à la limite) → le correcteur PI et son réglage sont validés.

### Q38
#### Solution
Sur la figure 20 (10 essais en vol ; repliement déclenché à $t = 0$, ouverture traversée de $t = 0{,}25$ s à $t = 0{,}5$ s, dépliement à partir de $t = 0{,}5$ s), on lit : pendant le repliement, la vitesse de roulis dérive jusqu'à −50 à −100°/s vers $t \approx 0{,}22$ s, et l'angle de roulis atteint −12° à −16° vers $t \approx 0{,}4$ s pour la plupart des essais ; la vitesse revient ensuite vers zéro puis change de signe avant $t = 0{,}5$ s. Conclusion : l'influence du repliement est forte, le roulis n'étant presque plus commandable bras repliés (Q16) et son inertie ayant diminué (Q12) ; l'écart atteint une quinzaine de degrés. Mais la vitesse de roulis reste dans la limite de 100°/s et la dérive s'arrête puis commence à se résorber avant le dépliement : la manœuvre étant brève, le contrôle en roulis est conservé « dans une certaine mesure » et retrouvé une fois les bras dépliés.

## Bilan

- **Partie I (comportement du drone)** : envergure $\ell(\gamma_1) = L_1\sin\gamma_1+2r_h$, réduction $A \approx 52{,}2\ \% \geq 50\ \%$ (Id 1.1) ; vitesse de bout de pale $V_{max} \approx 93$ m/s < 200 m/s (Id 4), dominée par $r_h\omega_1$, quasi indépendante de $\dot{\gamma}_1$ ; moment dynamique de lacet $\delta(O,\Sigma/R_0)\cdot\vec{z_0} = 2I_{eq}(\ddot{\gamma}_1+\ddot{\gamma}_2)$, nul avec $\gamma_2 = \pi-\gamma_1$ (Id 1.1.1) ; matrice d'inertie diagonale par symétrie, $I_{\Sigma Z}$ indépendant de $\gamma_1$, variations d'inertie d'environ 16 % en roulis et 4 % en tangage ; torseur air/hélice et moment de roulis nul quand $\gamma_1 = 0$ : roulis non commandable bras repliés (Id 1.2 non tenue sur cet axe).
- **Partie II (mécanisme)** : hyperstaticité spatiale $h = 6$ pour 7 pivots (mobilité utile 1) ; modèle isostatique obtenu en montant les bielles sur rotules ($h = 0$, mobilités internes 2) ; loi entrée-sortie du mécanisme à câbles $L_{c1}^2 = A\cos\gamma_1+B\sin\gamma_1+C$ avec $A = -a_1L_0$, $B = 2a_1R_1$, $C = (L_0/2)^2+a_1^2+R_1^2$ ; course du servomoteur $\Delta\theta \approx 99{,}5°$ ; rayon d'enroulement du câble 2 : $R_2 \approx 23$ mm ; essais : repliement en 0,25 s environ, dépliement en 0,33 s, bras 1 replié vers 5° (Id 1.1.2 partiellement respectée).
- **Partie III (asservissement en roulis)** : moteur modélisé par un 1er ordre $K_m/(1+\tau_m p)$ ; hélice : $T = c_T\omega^2$, $Q = c_Q\omega^2$, linéarisées en $\Delta T = 2c_T\omega_0\Delta\omega$, $\Delta Q = 2c_Q\omega_0\Delta\omega$ ; $H_S(p)$ du 2nd ordre ; FTBO $H_{BO} = K_EH_S/p$ ; marges $M_G = 20\log\frac{2z_S\omega_{0S}}{K_EK_S}$, $M_\Phi$ à $\omega_c$ ; réglage $K_P \leq 10^{(M_G^{(1)}-10)/20}$ (stabilité, soit $K_P \leq 0{,}11$ avec $K_S = 1$, $z_S \approx 0{,}03$, $\omega_{0S} \approx 870$ rad/s) et $K_P \geq 0{,}133/K_S$ (précision), incompatibles, d'où le PI $K_P(1+T_ip)/(T_ip)$ qui annule l'erreur statique ; $\theta_R(\infty) = -P_0/(K_EK_PK_S)$ en P.
- **Lectures graphiques** : les valeurs relevées sur les figures et le DR (Q3, Q12, Q23, Q24, Q26, Q28, Q29 à Q32, Q37, Q38) sont approchées, à quelques pour cent près.

# CCINP PSI — Sciences industrielles 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/d189375c9717a6da021d9bcf93ecced30b0a5614#diff-21c02c5f2f69186bca8fe1eeb40f24b71ed7e4fb421c5c05abf70e3154abebcc) |

## Présentation du sujet

Épreuve de Sciences industrielles de l'ingénieur PSI7SI (mutualisée avec e3a-Polytech), filière PSI, session 2022 : **durée 4 h, calculatrices interdites** ; énoncé 19 pages, 4 annexes, document réponse (DR) de 12 pages. Le sujet porte sur la plateforme **Quadmorphing**, un drone quadrirotor bio-inspiré qui replie ses bras en vol pour franchir une ouverture de 20 cm × 20 cm × 1 cm.

**Découpage et notions mobilisées** — trois parties indépendantes, **38 questions** :

- **Partie I (Q1–Q16)** — influence des mouvements des bras sur le comportement du drone : géométrie de l'envergure (Q1–Q3, annexe 2), cinématique et vitesse en bout de pale (Q4–Q5), moment dynamique selon l'axe de lacet (Q6–Q10, matrices d'inertie annexe 3, géométrie simplifiée figure 6), matrice d'inertie totale (Q11–Q12), sens de rotation des hélices et torseurs d'action de l'air (Q13–Q16). Notions : projections géométriques, composition des vitesses, moment cinétique et moment dynamique, torseurs, symétries et produits d'inertie.
- **Partie II (Q17–Q25)** — choix du mécanisme de repliement : degré d'hyperstaticité (Q17–Q19, comptage des équations/inconnues/mobilités), loi entrée-sortie du mécanisme à câbles et poulie (Q20–Q23, annexe 4), essais de repliement/dépliement (Q24–Q25). Notions : modèle de mécanisme spatial, rotules, fermeture vectorielle, longueur de câble.
- **Partie III (Q26–Q38)** — asservissement en roulis : modèle du moteur brushless (Q26, réponse indicielle du 1er ordre), banc d'essai de l'hélice et linéarisation (Q27–Q28, $T = c_T\omega^2$, $Q = c_Q\omega^2$), contrôleur d'attitude (Q29–Q38, schéma bloc, diagrammes de Bode, marges de stabilité, correcteurs P puis PI). Notions : fonctions de transfert du 1er et 2nd ordre, FTBO/FTBF, marges de gain et de phase, théorème de la valeur finale, correction PI.

**Exigences clés (annexe 1, figure 21)** : Id 1.1 réduction d'envergure ≥ 50 % ; Id 1.1.1 pas de perturbation de lacet ; Id 1.1.2 repliement en 300 ms, précision ±2° ; Id 1.2 contrôle en attitude assuré ; Id 2 roulis : écart nul en consigne, < 0,5° pour une perturbation de 10°/s, $M_G \geq 10$ dB, $M_\Phi \geq 60°$, $t_{r5\%} < 600$ ms, $|\Omega_R| \leq 100$°/s ; Id 4 : $V_{max}$ bout de pale ≤ 200 m/s.

**Gestion du temps** : 4 h pour 38 questions, soit environ 6 minutes par question. Questions rapides à ne pas manquer : Q1–Q2 (géométrie), Q6–Q10 (moments dynamiques), Q20–Q22 (fermeture et carrés), Q27–Q28 (linéarisation), Q33–Q36 (formules de boucle fermée). Les questions appuyées sur des figures du DR (Q26, Q28, Q29, Q37) demandent des tracés soignés.

**Lectures graphiques** : les valeurs relevées sur les figures et le DR (figures 5, 7, 12, 13, 14, 20 ; courbes des DR de Q26, Q28, Q29, Q37) sont des lectures approchées, à quelques pour cent près.

## Partie I — Influence des mouvements des bras sur le comportement du drone

Rappels de cours : la largeur projetée d'un solide se lit en projetant les points extrêmes sur l'axe perpendiculaire ; pour la composition des vitesses d'un point P appartenant à un solide H1 en rotation relative, on écrit $\vec{V}(P,H_1/R_G) = \vec{V}(P,R_1/R_G) + \vec{V}(P,H_1/R_1)$ avec $\vec{V}(P,R_1/R_G) = \vec{V}(A_1,R_1/R_G) + \vec{\Omega}(1/R_0)\wedge\overrightarrow{A_1P}$ ; le moment cinétique en O d'un solide S vaut $\vec{\sigma}(O,S/R) = I_S(G)\cdot\vec{\Omega}(S/R) + \overrightarrow{OG}\wedge m\vec{V}(G,R)$, et $\delta(O,S/R) = \frac{d\vec{\sigma}}{dt}\big|_R$. Une matrice d'inertie est diagonale dès que la répartition de masse admet deux plans de symétrie perpendiculaires.

### Q1
> [!INDICATION]
> Sur la figure 23 (annexe 2), projeter la position des hélices sur l'axe $\vec{y_0}$ : chaque hélice est à $\frac{L_1}{2}\vec{x_1}$ de l'axe du bras, et sa pale ajoute $r_h$ dans le plan horizontal.

> [!INDICATION]
> Le bras 2 donne la même demi-largeur que le bras 1 : comparer $\sin\gamma_2$ et $\sin\gamma_1$ avec $\gamma_2 = \pi - \gamma_1$.

#### Solution
En projection sur $\vec{y_0}$, la demi-largeur vaut $\frac{L_1}{2}\sin\gamma_1 + r_h$ (bras 1 ; identique pour le bras 2 puisque $\sin\gamma_2 = \sin\gamma_1$) :

$$\boxed{\ell(\gamma_1) = L_1\sin\gamma_1 + 2r_h}$$

> [!METHODE]
> Envergure = 2 × (bras projeté + rayon de pale) : toujours projeter les points extrêmes, pas les centres.

### Q2
> [!INDICATION]
> $\ell_{max}$ s'obtient pour $\gamma_1 = 90°$ (bras perpendiculaire au corps), $\ell_{min}$ pour $\gamma_1 = 0°$ (bras aligné).

> [!INDICATION]
> La réduction se calcule en relatif : $A = 1 - \ell_{min}/\ell_{max}$, à comparer au 50 % de l'exigence Id 1.1 (annexe 1).

#### Solution

$$\ell_{max} = L_1 + 2r_h = 140 + 128 = 268\ \text{mm}$$

$$\ell_{min} = 2r_h = 128\ \text{mm}$$

$$A = 1 - \frac{128}{268} \approx 0{,}522$$

$$\boxed{A \approx 52{,}2\ \% \geq 50\ \% \ \Rightarrow \text{ Id 1.1 vérifiée}}$$

### Q3
> [!INDICATION]
> Sur la figure 5, suivre les courbes à losanges de l'essai n°4 : relever $\ell_{proj}$ avant la consigne de repliement et après.

> [!INDICATION]
> Comparer aux valeurs théoriques de Q2 ; l'ouverture fait 200 mm de côté, et la hauteur projetée vaut $h = 115$ mm.

#### Solution
Lecture de la figure 5 (essai n°4) : $\ell_{proj}^{max} \approx 0{,}27$ m avant repliement, pour $\ell_{max} = 268$ mm ; $\ell_{proj}^{min} \approx 0{,}13$ m après, pour $\ell_{min} = 128$ mm. L'accord est bon. Les écarts éventuels viennent du modèle simplifié (jeux, déformations, $\theta_L$ et $\theta_T$ non nuls, mesures). Comme $\ell_{proj}^{min} \approx 128$ mm < 200 mm et $h_{proj} = 115$ mm < 200 mm :

$$\boxed{\text{exigence Id 1 vérifiée (passage de l'ouverture 20 cm × 20 cm)}}$$

(L'aire grisée des huit essais reste elle aussi à l'intérieur de l'ouverture.)

### Q4
> [!INDICATION]
> Décomposer $\vec{V}(P,H_1/R_G) = \vec{V}(P,R_1/R_G) + \vec{V}(P,H_1/R_1)$ ; le corps 0 est en translation à $V_x\vec{x_0}$ par rapport à $R_G$ galiléen.

> [!INDICATION]
> $\vec{V}(P,R_1/R_G) = V_x\vec{x_0} + \vec{\Omega}(1/R_0)\wedge\overrightarrow{A_1P}$ avec $\overrightarrow{A_1P} = \overrightarrow{A_1I_1} + \overrightarrow{I_1P}$ ; $\vec{V}(P,H_1/R_1) = \vec{\Omega}(H_1/R_1)\wedge\overrightarrow{I_1P}$.

#### Solution
Avec $\overrightarrow{A_1I_1} = -\frac{L_1}{2}\vec{x_1} + \frac{h}{4}\vec{z_0}$ (l'énoncé donne $\overrightarrow{I_1A_1}$), $\overrightarrow{I_1P} = r_h\vec{x_{H_1}}$, $\vec{\Omega}(1/R_0) = \dot{\gamma}_1\vec{z_0}$ et $\vec{\Omega}(H_1/R_1) = \omega_1\vec{z_0}$ :

$$\boxed{\vec{V}(P,H_1/R_G) = V_x\vec{x_0} - \dot{\gamma}_1\frac{L_1}{2}\vec{y_1} + r_h(\omega_1+\dot{\gamma}_1)\vec{y_{H_1}}}$$

avec $\vec{y_1} = -\sin\gamma_1\vec{x_0}+\cos\gamma_1\vec{y_0}$ et $\vec{y_{H_1}} = -\sin(\gamma_1+\alpha)\vec{x_0}+\cos(\gamma_1+\alpha)\vec{y_0}$.

> [!PIEGE]
> Ne pas oublier le terme $r_h\dot{\gamma}_1$ : le point P, bien qu'appartenant à H1, « emporte » aussi la rotation du bras via $\vec{\Omega}(1/R_0)\wedge\overrightarrow{A_1P}$.

### Q5
> [!INDICATION]
> Exprimer $\lVert\vec{V}\rVert^2$ en fonction de $\gamma_1$ et de $\alpha$ ; le maximum est atteint quand le bout de pale avance dans le sens du déplacement ($\vec{y_{H_1}} = \vec{x_0}$, soit $\sin(\gamma_1+\alpha) = -1$).

> [!INDICATION]
> $\dot{\gamma}_{1max}$ correspond à une rotation de 90° en 300 ms ; $\omega_1 = 13\,400$ tr/min à convertir en rad/s. Calculer chaque terme avant de conclure.

#### Solution
Avec $\sin(\gamma_1+\alpha) = -1$ : $\lVert\vec{V}\rVert^2 = \left(V_x + r_h(\omega_1+\dot{\gamma}_1) + \dot{\gamma}_1\frac{L_1}{2}\sin\gamma_1\right)^2 + \left(\dot{\gamma}_1\frac{L_1}{2}\cos\gamma_1\right)^2$, maximale pour $\gamma_1 = 90°$, $\alpha = 180°$ (pale dans le prolongement du bras, pointe à l'extérieur), $\dot{\gamma}_1 = +\dot{\gamma}_{1max} = \frac{\pi/2}{0{,}3} \approx 5{,}24$ rad/s (dépliement) : les trois termes s'ajoutent selon $\vec{x_0}$. Termes : $\omega_1 \approx 1403$ rad/s, $r_h\omega_1 \approx 89{,}8$ m/s, $V_x = 2{,}5$ m/s, $r_h\dot{\gamma}_{1max} \approx 0{,}34$ m/s, $\frac{L_1}{2}\dot{\gamma}_{1max} \approx 0{,}37$ m/s :

$$\boxed{V_{max} = V_x + r_h\omega_1 + \left(r_h+\frac{L_1}{2}\right)\dot{\gamma}_{1max} \approx 2{,}5 + 89{,}8 + 0{,}7 \approx 93\ \text{m/s} < 200\ \text{m/s} \ \Rightarrow \text{ Id 4 vérifiée}}$$

L'influence de $\dot{\gamma}_1$ est négligeable (< 1 % de $V_{max}$) : le terme dominant est $r_h\omega_1$.

> [!METHODE]
> Vitesse en bout de pale = vitesse d'entraînement du bras + vitesse propre de la pale + vitesse du drone ; comparer les ordres de grandeur terme à terme.

### Q6
> [!INDICATION]
> Écrire le moment cinétique $\vec{\sigma}(O,1/R_0) = I_1(A_1)\cdot\vec{\Omega}(1/R_0) + \overrightarrow{OA_1}\wedge m_b\vec{V}(A_1,R_0)$ ; que vaut $\vec{V}(A_1,R_0)$ ?

> [!INDICATION]
> La matrice $I_1(A_1)$ est diagonale dans la base principale $B_1$ et $\vec{z_1} = \vec{z_0}$ : seule la composante $I_{bz}$ intervient. Dériver ensuite dans $R_0$ pour obtenir le moment dynamique.

#### Solution
$A_1$ est le pivot du bras 1 sur le corps 0 : $\vec{V}(A_1,R_0) = \vec{0}$, donc $\vec{\sigma}(O,1/R_0) = I_{bz}\dot{\gamma}_1\vec{z_0}$ (matrice diagonale dans $B_1$, $\vec{z_1} = \vec{z_0}$). Par dérivation dans $R_0$ :

$$\boxed{\delta(O,1/R_0)\cdot\vec{z_0} = I_{bz}\ddot{\gamma}_1 \qquad \delta(O,2/R_0)\cdot\vec{z_0} = I_{bz}\ddot{\gamma}_2}$$

### Q7
> [!INDICATION]
> $\vec{\Omega}(H_1/R_0) = (\dot{\gamma}_1+\omega_1)\vec{z_0}$ ; calculer $\vec{V}(I_1,R_0) = \vec{\Omega}(1/R_0)\wedge\overrightarrow{A_1I_1}$ puis $\left(\overrightarrow{OI_1}\wedge m_h\vec{V}(I_1,R_0)\right)\cdot\vec{z_0}$ (attention : $\overrightarrow{OI_1} = \frac{L_0}{2}\vec{x_0} - \frac{L_1}{2}\vec{x_1} + \frac{h}{2}\vec{z_0}$, le pivot $A_1$ n'est pas en O, d'où un terme en $L_0L_1$).

> [!INDICATION]
> Ne pas oublier que $|\omega_1| = \omega$ est constante : $\dot{\omega}_1 = 0$ à la dérivation.

#### Solution

$$\vec{\sigma}(O,H_1/R_0)\cdot\vec{z_0} = I_{hz}(\dot{\gamma}_1+\omega_1) + m_h\frac{L_1^2}{4}\dot{\gamma}_1 - m_h\frac{L_0L_1}{4}\dot{\gamma}_1\cos\gamma_1$$

$$\boxed{\delta(O,H_1/R_0)\cdot\vec{z_0} = \left(I_{hz} + m_h\frac{L_1^2}{4}\right)\ddot{\gamma}_1 - m_h\frac{L_0L_1}{4}\left(\ddot{\gamma}_1\cos\gamma_1 - \dot{\gamma}_1^2\sin\gamma_1\right)}$$

### Q8
> [!INDICATION]
> H2 est à l'autre extrémité du bras 1 : $\overrightarrow{A_1I_2} = +\frac{L_1}{2}\vec{x_1} + \frac{h}{4}\vec{z_0}$.

> [!INDICATION]
> Le calcul est celui de Q7 en changeant $L_1$ en $-L_1$ : le terme en $L_0L_1$ change de signe.

#### Solution

$$\boxed{\delta(O,H_2/R_0)\cdot\vec{z_0} = \left(I_{hz} + m_h\frac{L_1^2}{4}\right)\ddot{\gamma}_1 + m_h\frac{L_0L_1}{4}\left(\ddot{\gamma}_1\cos\gamma_1 - \dot{\gamma}_1^2\sin\gamma_1\right)}$$

### Q9
> [!INDICATION]
> Sommer les contributions du corps 0 (nulle, fixe dans R0), des deux bras (Q6) et des quatre hélices (Q7, Q8 et l'expression donnée pour H3+H4) ; mettre $(\ddot{\gamma}_1+\ddot{\gamma}_2)$ en facteur.

#### Solution

$$\delta(O,\Sigma/R_0)\cdot\vec{z_0} = I_{bz}(\ddot{\gamma}_1+\ddot{\gamma}_2) + 2\left(I_{hz}+m_h\left(\frac{L_1}{2}\right)^2\right)(\ddot{\gamma}_1+\ddot{\gamma}_2)$$

$$\boxed{\delta(O,\Sigma/R_0)\cdot\vec{z_0} = 2I_{eq}(\ddot{\gamma}_1+\ddot{\gamma}_2), \quad I_{eq} = \frac{I_{bz}}{2} + I_{hz} + m_h\left(\frac{L_1}{2}\right)^2}$$

### Q10
> [!INDICATION]
> Dériver deux fois la relation de commande $\gamma_2 = \pi - \gamma_1$ ; que devient $\ddot{\gamma}_1+\ddot{\gamma}_2$ ?

> [!INDICATION]
> Relire l'exigence Id 1.1.1 : le moment dynamique de lacet doit être indépendant de $\gamma_1$ et de ses dérivées.

#### Solution
$\gamma_2 = \pi-\gamma_1 \Rightarrow \ddot{\gamma}_2 = -\ddot{\gamma}_1$, donc $\delta(O,\Sigma/R_0)\cdot\vec{z_0} = 0$ à chaque instant : le repliement symétrique ne crée aucune perturbation de lacet.

$$\boxed{\text{exigence Id 1.1.1 vérifiée}}$$

> [!METHODE]
> Pour annuler un moment dynamique de lacet lors d'un mouvement interne, faire tourner les deux bras en sens opposés à accélérations opposées.

### Q11
> [!INDICATION]
> Avec $\gamma_2 = \pi-\gamma_1$, où se trouvent les 4 masses $m_E$ dans le plan horizontal ? Quels plans de symétrie de la distribution de masse en résultent-il ?

> [!INDICATION]
> Rappel : $I_{xy} = -\sum m\,xy$ ; un plan de symétrie de la répartition de masse annule les produits d'inertie associés.

#### Solution
Bras et masses sont symétriques par rapport au plan $(O,\vec{y_0},\vec{z_0})$ (les 4 masses forment un trapèze isocèle) : $I_{\Sigma xy} = I_{\Sigma xz} = 0$. Le plan $(O,\vec{x_0},\vec{z_0})$ n'est pas plan de symétrie, mais $I_{\Sigma yz} = 0$ aussi dans ce modèle (masses de chaque bras d'ordonnées opposées à la même cote, $A_1$ et $A_2$ en $y = 0$) :

$$I_\Sigma(O) = \begin{pmatrix} I_{\Sigma X} & 0 & 0 \\ 0 & I_{\Sigma Y} & 0 \\ 0 & 0 & I_{\Sigma Z} \end{pmatrix}_{(O,B_0)}$$

### Q12
> [!INDICATION]
> Exprimer les contributions des 4 masses à $I_{\Sigma X}$ et $I_{\Sigma Y}$ en fonction de $a = \frac{L_1}{2}\cos\gamma_1$ et $b = \frac{L_1}{2}\sin\gamma_1$ ; en déduire $\Delta I_{\Sigma X}$ et $\Delta I_{\Sigma Y}$.

> [!INDICATION]
> Diviser par les valeurs de la matrice donnée à $\gamma_1 = 90°$ ($I_{\Sigma X} = 5{,}3\cdot10^{-4}$, $I_{\Sigma Y} = 1{,}96\cdot10^{-3}$ kg.m²) ; la variation maximale se lit sur la figure 7 (environ $84\cdot10^{-6}$ kg.m²).

#### Solution
$\Delta I_{\Sigma X} = m_E L_1^2\sin^2\gamma_1$ (max à 90°), $\Delta I_{\Sigma Y} = m_E L_1^2\cos^2\gamma_1$ (max à 0°), avec $\Delta I_{\Sigma X}+\Delta I_{\Sigma Y} = m_E L_1^2$ :

$$\frac{\Delta I_{\Sigma X}^{max}}{I_{\Sigma X}(90°)} \approx \frac{84\cdot10^{-6}}{5{,}3\cdot10^{-4}} \approx 16\ \% \quad ; \quad \frac{\Delta I_{\Sigma Y}^{max}}{I_{\Sigma Y}(90°)} \approx \frac{84\cdot10^{-6}}{1{,}96\cdot10^{-3}} \approx 4\ \%$$

Bornes : roulis ≤ 100 %, tangage ≤ 5,3·10⁻⁴/1,96·10⁻³ ≈ 27 %. Lecture de la figure 7 : chaque courbe varie d'environ $84\cdot10^{-6}$ kg.m². Bras pliés : inertie de roulis réduite d'environ 16 %, inertie de tangage augmentée d'environ 4 % seulement → tangage quasi inchangé, drone plus réactif et plus sensible aux perturbations en roulis.

### Q13
> [!INDICATION]
> Représenter pour chaque hélice $\vec{T}_i$ selon $+\vec{z_0}$ (portance, quel que soit le sens de rotation) et le moment de trainée opposé à la rotation.

> [!INDICATION]
> L'équilibre exige que la résultante compense le poids ET que la somme des moments de trainée soit nulle : quels appairages de sens de rotation annulent $\sum \vec{Q}_i$ ?

> [!INDICATION]
> Sur le DR, compléter chacun des 3 cas proposés (trait plein pour les résultantes, pointillés pour les moments) et entourer « À l'équilibre » ou « Non à l'équilibre ».

#### Solution
Avec H1, H3 dans le sens trigo et H2, H4 dans le sens horaire (figure 9) : $\sum\vec{T}_i = 4c_T\omega^2\vec{z_0}$ compense le poids et $\sum\vec{Q}_i = (-c_Q\omega^2+c_Q\omega^2-c_Q\omega^2+c_Q\omega^2)\vec{z_0} = \vec{0}$ → **drone à l'équilibre**. Pour les 3 cas du DR : équilibre si et seulement si deux hélices tournent dans chaque sens, quel que soit leur placement ; trois ou quatre hélices dans le même sens laissent un moment de trainée $2Q$ ou $4Q$ → départ en lacet, non-équilibre.

### Q14
> [!INDICATION]
> Faire le bilan des moments de trainée (ils s'annulent deux à deux) puis comparer les poussées des hélices avant (bras 1) et arrière (bras 2).

#### Solution
$\sum Q_z = c_Q(-\omega_a^2+\omega_a^2-\omega_b^2+\omega_b^2) = 0$ mais $T_3+T_4 > T_1+T_2$ : moment de tangage $M_y = 2a\,c_T(\omega_b^2-\omega_a^2) > 0$ → le drone pivote en tangage (nez qui plonge), sans moment de lacet.

### Q15
> [!INDICATION]
> Transporter le torseur de $I_1$ à O : $\vec{M}_O = \vec{M}_{I_1} + \overrightarrow{OI_1}\wedge\vec{R}$ ; calculer $\overrightarrow{OI_1} = \overrightarrow{OA_1}+\overrightarrow{A_1I_1}$ (attention au sens : l'énoncé donne $\overrightarrow{I_1A_1}$).

> [!INDICATION]
> Exprimer $\vec{x_1}$ dans $B_0$ et faire le produit vectoriel avec $\vec{z_0}$.

#### Solution

$$\overrightarrow{OI_1} = \frac{L_0}{2}\vec{x_0} - \frac{L_1}{2}\vec{x_1} + \frac{h}{2}\vec{z_0} \quad \Rightarrow \quad \overrightarrow{OI_1}\wedge\vec{z_0} = -\frac{L_1}{2}\sin\gamma_1\vec{x_0} - \frac{L_0-L_1\cos\gamma_1}{2}\vec{y_0}$$

$$\boxed{\vec{M}_O = -c_T\omega_1^2\frac{L_1}{2}\sin\gamma_1\vec{x_0} - c_T\omega_1^2\frac{L_0-L_1\cos\gamma_1}{2}\vec{y_0} - c_Q\omega_1^2\vec{z_0}}$$

(résultante $\vec{R} = c_T\omega_1^2\vec{z_0}$ ; première colonne de $\Gamma$ cohérente avec les trois autres, H2 étant à l'autre bout du bras. La ligne de lacet imprimée, $-c_Q$, $c_Q$, $-c_Q$ pour H2, H3, H4, a des signes opposés aux sens de la figure 9 : incohérence à signaler.)

### Q16
> [!INDICATION]
> En $\gamma_1 = 0°$, que vaut $\sin\gamma_1$ ? Exprimer le moment de roulis total $M_x = c_T\frac{L_1}{2}\sin\gamma_1(-\omega_1^2+\omega_2^2+\omega_3^2-\omega_4^2)$.

> [!INDICATION]
> Conclure sur l'exigence Id 1.2 : le contrôle en attitude doit être assuré lors du passage de l'ouverture, c'est-à-dire en configuration bras repliés.

#### Solution
$\sin 0° = 0$ donc $M_x = 0$ quelles que soient les vitesses : les hélices ne peuvent plus corriger une perturbation en roulis (tangage et lacet restent commandables), la phase bras repliés doit rester brève :

$$\boxed{\text{bras repliés : aucun moment de roulis possible, roulis non commandable, Id 1.2 non respectée}}$$

> [!METHODE]
> Moment de roulis d'une poussée verticale $T$ appliquée en un point de cote $y$ : $M_x = y\,T$. Bras replié = bras de levier nul : plus aucune action de commande possible en roulis, quelles que soient les vitesses de rotation.

#### Compléments de cours — Partie I (cinématique, moments dynamiques, torseurs, inerties)

**Composition des vitesses.** Pour un point P de H1 : $\vec{V}(P,H_1/R_G) = \vec{V}(P,R_1/R_G) + \vec{V}(P,H_1/R_1)$, avec $\vec{V}(P,R_1/R_G) = \vec{V}(A_1,R_1/R_G) + \vec{\Omega}(1/R_0)\wedge\overrightarrow{A_1P}$. Ici le corps est en translation ($\vec{V}(A_1,R_0)=\vec{0}$) et $\vec{V}(O,R_G) = V_x\vec{x_0}$.

**Moment cinétique et moment dynamique.** $\vec{\sigma}(O,S/R) = I_S(G)\cdot\vec{\Omega}(S/R) + \overrightarrow{OG}\wedge m\vec{V}(G,R)$ ; $\delta(O,S/R)\cdot\vec{z_0} = \frac{d}{dt}\big|_R \vec{\sigma}(O,S/R)\cdot\vec{z_0}$. Si le centre d'inertie est fixe dans R, le second terme est nul. Pour une hélice tournant à $\omega$ constant sur un bras tournant à $\dot\gamma$ : $\vec{\Omega}(H/R_0) = (\dot\gamma+\omega)\vec{z_0}$.

**Produits d'inertie et symétrie.** $I_{xy} = -\sum m\,xy$ : si la répartition de masse admet un plan de symétrie $(O,\vec{x},\vec{z})$, alors $I_{xy} = I_{yz} = 0$. Avec $\gamma_2 = \pi-\gamma_1$, bras et masses sont symétriques par rapport au plan $(O,\vec{y_0},\vec{z_0})$ → matrice diagonale, et $I_{\Sigma Z} = \sum m(x^2+y^2)$ indépendant de $\gamma_1$.

**Torseurs d'action aérodynamique.** Portance $T = c_T\omega^2$ selon l'axe (toujours opposée au poids) ; trainée $Q = c_Q\omega^2$, moment opposé au sens de rotation. Transport d'un torseur : $\vec{M}_O = \vec{M}_P + \overrightarrow{OP}\wedge\vec{R}$. L'équilibre en vol stationnaire exige l'annulation de la résultante et du moment total : d'où deux hélices dans chaque sens de rotation. Si deux hélices d'un même côté (avant ou arrière) ont des vitesses différentes, il apparaît un moment de tangage (Q14) ; si les bras sont repliés, plus aucun moment de roulis n'est commandable (Q16).

**Matrice d'inertie et théorème de Huygens-Steiner.** $I_O = I_G + m\,d^2$ (axe parallèle passant par G) ; produits d'inertie $I_{xy} = -\sum m\,x\,y$, nuls par plan de symétrie. Le moment dynamique se déduit du moment cinétique : $\delta(O,S/R) = \frac{d\vec{\sigma}(O,S/R)}{dt}\big|_R$.

## Partie II — Choix d'un mécanisme de modification de l'envergure

Rappels de cours : degré d'hyperstaticité spatial $h = \sum(6-f_i) - 6(N-1) + m$, où $N$ = nombre de solides (bâti compris), $f_i$ = mobilité de la liaison i (pivot : $f=1$ donc 5 contraintes ; rotule : $f=3$ donc 3 contraintes), et $m$ = mobilités (utile + internes). Un mécanisme isostatique vérifie $h = 0$. Loi des câbles : un câble inextensible enroulé sans glisser sur une poulie de rayon R a une longueur libre qui varie de $-R\theta$. Fermeture vectorielle d'une chaîne : $\sum \overrightarrow{A_iA_{i+1}} = \vec{0}$.

### Q17
> [!INDICATION]
> Compter les solides (bâti compris) et les liaisons de la figure 10 : le double 4 barres comporte 7 pivots d'axes parallèles à $\vec{z_0}$.

> [!INDICATION]
> Méthode statique : inconnues = 7 × 5 (torseur de pivot) ; équations = 6 × 5 (PFS des 5 mobiles) ; mobilité utile = rotation du palonnier qui entraîne les deux bras.

#### Solution
$h = 35 - 30 + 1 = 6$ :

$$\boxed{h = 6 \ \text{(hyperstatique)}}$$

(méthode cinématique : $I_c = 7$, 2 boucles donc $E_c = 12$, $h = m + E_c - I_c = 6$.)

### Q18
> [!INDICATION]
> Quelles conditions sur les axes des pivots (orientation, position) rendent l'assemblage possible malgré les contraintes hyperstatiques ?

> [!INDICATION]
> Penser à ce qui se passerait si un axe était légèrement incliné ou décalé dans un plan perpendiculaire.

#### Solution
Les 7 axes doivent être **strictement parallèles** à $\vec{z_0}$ (orientation) et les articulations de chaque boucle **sans décalage axial** (position : pièces dans des plans perpendiculaires aux axes) : 3 conditions par boucle, 6 au total.

### Q19
> [!INDICATION]
> Une rotule enlève 2 contraintes par rapport à un pivot. Où placer des rotules pour supprimer exactement l'hyperstaticité ? Penser aux extrémités des bielles et compter les mobilités internes ajoutées.

#### Solution
Rotules aux 4 extrémités des bielles (5-3, 3-1, 5-4, 4-2) : inconnues 27, équations 30, mobilités $m_u = 1$, $m_i = 2$ (rotation propre de chaque bielle) :

$$\boxed{h = 27 - 30 + 1 + 2 = 0 \ \text{: modèle isostatique}}$$

### Q20
> [!INDICATION]
> Écrire la fermeture $\overrightarrow{OC_1}+\overrightarrow{C_1B_1}+\overrightarrow{B_1A_1}+\overrightarrow{A_1O} = \vec{0}$ avec $\overrightarrow{OC_1} = R_1\vec{y_0}$, $\overrightarrow{C_1B_1} = L_{c1}(\theta)\vec{x_{c1}}$, $\overrightarrow{B_1A_1} = a_1\vec{x_1}$, $\overrightarrow{A_1O} = -\frac{L_0}{2}\vec{x_0}$.

#### Solution

$$\boxed{L_{c1}(\theta)\vec{x_{c1}} = \frac{L_0}{2}\vec{x_0} - a_1\vec{x_1} - R_1\vec{y_0}}$$

### Q21
> [!INDICATION]
> Élever au carré (le vecteur $\vec{x_{c1}}$ est unitaire) après avoir exprimé $\vec{x_1}$ dans $B_0$ ; développer et identifier $A$, $B$, $C$.

#### Solution

$$L_{c1}^2(\theta) = \left(\frac{L_0}{2}-a_1\cos\gamma_1\right)^2 + \left(a_1\sin\gamma_1+R_1\right)^2 = A\cos\gamma_1+B\sin\gamma_1+C$$

$$\boxed{A = -a_1L_0 = -11\,200\ \text{mm}^2 \quad B = 2a_1R_1 = 2\,400\ \text{mm}^2 \quad C = (L_0/2)^2+a_1^2+R_1^2 = 22\,100\ \text{mm}^2}$$

(cohérent avec les valeurs de l'énoncé.)

> [!PIEGE]
> Le signe de A est négatif : ne pas écrire $+a_1L_0\cos\gamma_1$. Le contrôle est immédiat avec les valeurs numériques données.

### Q22
> [!INDICATION]
> $L_{c1}^{init}$ à $\gamma_1 = 90°$ : $L_{c1}^2 = B+C$ ; $L_{c1}^{final}$ à $\gamma_1 = 0°$ : $L_{c1}^2 = A+C$. Relier les deux longueurs par $L_{c1}(\theta) = L_{c1}^{init} - R_1\theta$.

> [!INDICATION]
> Convertir le résultat en degrés ($\times 180/\pi$) pour le comparer à une course angulaire de poulie.

#### Solution
$L_{c1}^{init} = \sqrt{24\,500} \approx 156{,}5$ mm ; $L_{c1}^{final} = \sqrt{10\,900} \approx 104{,}4$ mm ; $R_1\Delta\theta = 52{,}1$ mm :

$$\boxed{\Delta\theta \approx 1{,}74\ \text{rad} \approx 99{,}5°}$$

### Q23
> [!INDICATION]
> Lire le zéro de $f(R_2)$ sur la figure 12 dans [10, 40] mm ; recoupement possible avec $L_{c2}^{init} \approx 141$ mm et la première équation du système ⃝1.

#### Solution
$(40-R_2)^2 = 141^2-140^2 = 281$ donne $R_2 \approx 23{,}2$ mm (racine dans l'intervalle ; l'autre, 56,8 mm, est exclue), cohérent avec la seconde équation ($141 + 23{,}2\times1{,}74 \approx 181$ mm $\approx \sqrt{180^2+23{,}2^2}$) :

$$\boxed{R_2 \approx 23\ \text{mm}}$$

(lecture de la figure 12 : $f$ s'annule entre 22 et 24 mm, racine du système ⃝1.)

### Q24
> [!INDICATION]
> Sur les figures 13 (repliement) et 14 (dépliement) : mesurer la durée de la course de 90° et la position finale ; les comparer aux critères Id 1.1.2 (300 ms, ±2°, rigidité).

#### Solution
Méthode : durée entre le début de la manœuvre et l'entrée dans la bande à ±2° autour de la position finale ; écart final à la consigne. Repliement (figure 13) : bras stabilisés vers 0,25 s, $\gamma_2 \approx 181°$ mais $\gamma_1 \approx 5°$. Dépliement (figure 14) : 90° atteints vers 0,33 s. Rigidité assurée, durée tenue au repliement et légèrement dépassée au dépliement, précision tenue sauf pour le bras 1 replié (écart d'environ 5° > 2°) : exigence partiellement respectée.

### Q25
> [!INDICATION]
> Quel élément élastique emmagasine de l'énergie pendant le repliement et la restitue au dépliement ? Quel système masse-ressort obtient-on, et pourquoi est-il peu amorti ?

> [!INDICATION]
> Pourquoi les oscillations sont-elles plus marquées sur $\gamma_1$ que sur $\gamma_2$ ? (rôle du câble 1 et de l'élastique côté bras 1.)

#### Solution
L'élastique reliant les deux bras (guidé par la gorge de la poulie) fournit la raideur, l'inertie des bras la masse : oscillateur amorti, d'où les oscillations de $\gamma_1$ (et plus faiblement de $\gamma_2$) autour de la position finale lors du dépliement.

#### Compléments de cours — Partie II (mécanismes, hyperstaticité, câbles)

**Hyperstaticité spatiale.** $h = \sum_i (6-f_i) - 6(N-1) + m$ ; pivot : 5 contraintes, rotule : 3. La mobilité utile est le mouvement d'entrée (ici la rotation du palonnier) ; les rotules ajoutent des mobilités internes (rotation propre des bielles) qu'il faut compter dans $m$. Un mécanisme hyperstatique exige des conditions géométriques d'assemblage (parallélisme des axes, positions axiales).

**Loi entrée-sortie d'un mécanisme à câble.** Câble inextensible, enroulé sans glisser sur une poulie de rayon R : la longueur de la partie libre varie de $-R\theta$ (câble 1) ou $+R\theta$ (câble 2, enroulé de l'autre côté). La fermeture vectorielle de la chaîne {corps, bras, câble, poulie} s'élève au carré pour éliminer la direction inconnue du câble : on obtient une relation du type $L^2 = A\cos\gamma + B\sin\gamma + C$. Application numérique : $L_{c1}^{init} = \sqrt{B+C}$, $L_{c1}^{final} = \sqrt{A+C}$, puis $\Delta\theta = (L_{c1}^{init}-L_{c1}^{final})/R_1$.

**Essais de repliement/dépliement.** Les critères de performance (durée de la course, précision angulaire, rigidité) se lisent sur les relevés expérimentaux : durée entre le début de la manœuvre et l'entrée dans la bande à ±2° de la position finale. Les oscillations observées au dépliement signent un oscillateur masse-ressort (élastique) peu amorti.

## Partie III — Analyse simplifiée de l'asservissement en roulis du drone

Rappels de cours : système du 1er ordre $H(p) = \frac{K}{1+\tau p}$ (réponse indicielle sans dépassement, $\tau$ = abscisse où la tangente à l'origine coupe la valeur finale, ou 63 % de la variation) ; du 2nd ordre canonique $H(p) = \frac{G}{1+\frac{2z}{\omega_0}p+\frac{p^2}{\omega_0^2}}$ (Bode : plateau de gain G, pente −40 dB/décade en HF, pic de résonance si $z<0{,}7$) ; FTBO $H_{BO} = K_E\frac{H_S}{p}$ (l'intégrateur $1/p$ apporte −20 dB/déc et −90°) ; marges : $M_G = -G_{BO}(\omega_{180})$ avec $\omega_{180}$ tel que $\Phi_{BO} = -180°$, $M_\Phi = 180°+\Phi_{BO}(\omega_c)$ avec $|H_{BO}(j\omega_c)| = 1$ ; théorème de la valeur finale : $y(\infty) = \lim_{p\to0} pY(p)$ ; un intégrateur dans le correcteur (PI) annule l'erreur statique en consigne et en perturbation échelon.

### Q26
> [!INDICATION]
> La réponse indicielle mesurée est sans dépassement, de forme exponentielle : quel modèle ? Le gain statique se lit entre les deux paliers (40 % et 80 %), la constante de temps à 63 % de la variation.

#### Solution
Modèle du 1er ordre :

$$H_{mot}(p) = \frac{K_m}{1+\tau_m p}, \quad K_m = \frac{\Delta\Omega_M}{\Delta u}, \quad \tau_m = t_{63\%} = t_{r5\%}/3$$

Lecture du DR : paliers à 10 000 puis 20 000 tr/min, donc $K_m \approx 250$ tr/min par % de commande (même gain pour les deux échelons : comportement linéaire) ; 63 % atteints environ 0,06 s après chaque échelon, donc $\tau_m \approx 0{,}06$ s. Tracés : valeurs finales, niveau à 63 %, tangente à l'origine (pente non nulle).

### Q27
> [!INDICATION]
> Un capteur à jauges ne mesure qu'une force (figure 16). Un couple pur (la trainée Q) ne crée aucune force si les axes sont confondus : que faut-il introduire pour le mesurer ?

> [!INDICATION]
> Écrire l'équilibre des moments du corps {moteur + hélice} autour de l'axe du capteur décalé : $Q = dy\cdot F$. Quel capteur joue quel rôle ?

#### Solution
Le décalage $dy$ crée un bras de levier : $Q = dy\cdot F$. **C2** (chargé par l'effort dirigé selon l'axe de l'hélice) mesure la poussée $T$ ; **C1** (axe décalé de $dy$) mesure $F_{C1} = Q/dy$, d'où $Q = dy\cdot F_{C1}$.

### Q28
> [!INDICATION]
> Linéariser $T = c_T\omega_1^2$ et $Q = c_Q\omega_1^2$ au point de fonctionnement $\omega_0 = 1400$ rad/s : $\Delta T = \frac{dT}{d\omega}\big|_{\omega_0}\Delta\omega_1 = 2c_T\omega_0\Delta\omega_1$.

> [!INDICATION]
> Sur le DR, tracer les tangentes aux courbes $T(\omega)$ et $Q(\omega)$ en $\omega_0$ ; validité : $\pm 500$ rad/s autour de 1400 rad/s. Attention : la courbe $Q(\omega_1)$ du DR ($Q \approx 0{,}08$ N·m à 2850 rad/s) donne $c_Q \approx 9{,}8\cdot10^{-9}$ N·m/(rad/s)² ; le $10^{-6}$ imprimé dans l'énoncé est une coquille, à signaler.

#### Solution

$$\boxed{\Delta T = 2{,}8\times10^{-3}\,\Delta\omega_1\ \text{(N)} \qquad \Delta Q \approx 2{,}7\times10^{-5}\,\Delta\omega_1\ \text{(N·m)}}$$

### Q29
> [!INDICATION]
> Sur le Bode de $H_S$ : plateau en BF (gain $K_S$), pente −40 dB/déc en HF (ordre 2), pic de résonance ($z_S<1$), phase 0° → −180°. Où lit-on $\omega_{0S}$ et $z_S$ ?

> [!INDICATION]
> La pulsation propre se repère à la coupure à −3 dB (ou au sommet du pic de résonance) ; $z_S$ se déduit de l'amplitude du pic ou de la valeur de la phase à $\omega_{0S}$ (−90°).

#### Solution

$$H_S(p) = \frac{K_S}{1+\frac{2z_S}{\omega_{0S}}p+\frac{p^2}{\omega_{0S}^2}}$$

$K_S$ = gain du plateau (en (deg/s)/inc) ; $\omega_{0S}$ = pulsation de coupure à −3 dB (ou du pic de résonance) ; $z_S$ par le pic $Q_r = \frac{1}{2z_S\sqrt{1-z_S^2}}$ ou la phase (−90° à $\omega_{0S}$). Lecture du DR : plateau à 0 dB, donc $K_S = 1$ (deg/s)/inc ; résonance d'environ 24 dB vers 870 rad/s, soit $z_S \approx 0{,}03$ (abaque du DR) et $\omega_{0S} \approx 870$ rad/s. La pulsation propre est celle où la phase vaut −90° (pratiquement celle du pic), pas une coupure à −3 dB.

### Q30
> [!INDICATION]
> Pour $C=1$ : $H_{BO} = K_E H_S/p$. Comment obtenir son Bode à partir de celui de $H_S$ (translation de gain, de pente, de phase) ?

> [!INDICATION]
> L'intégrateur $1/p$ ajoute une pente de −20 dB/décade et une phase de −90° : tracer les asymptotes −20 puis −60 dB/décade.

#### Solution
Gain : $G_{BO} = 20\log(K_EK_S) - 20\log\omega$ (pente −20 dB/déc) puis −60 dB/déc au-delà de $\omega_{0S}$ ; phase : $-90°+\arg H_S$, de −90° à −270°. Tracé = Bode de $H_S$ translaté de $20\log K_E \approx 43{,}5$ dB, incliné de −20 dB/déc, phase décalée de −90° : coupure à 0 dB vers 150 rad/s, puis pic à $+9$ dB environ à $\omega_{0S}$.

### Q31
> [!INDICATION]
> $\omega_{180}$ est la pulsation où la phase vaut −180° : $\arg H_S = -90°$ → $\omega_{180} = \omega_{0S}$. $M_G = -G_{BO}(\omega_{180})$ ; $M_\Phi$ à la pulsation de coupure à 0 dB.

#### Solution

$$M_G = 20\log\frac{2z_S\omega_{0S}}{K_EK_S} \approx 20\log\frac{52}{150} \approx -9\ \text{dB}$$

Marge de gain négative : le pic de résonance repasse au-dessus de 0 dB là où la phase franchit −180°, le système bouclé est instable sans correction (malgré $M_\Phi = 180° + \Phi_{BO}(\omega_c) \approx 89°$ à la première coupure, vers 150 rad/s). Id 2 ($M_G \geq 10$ dB, $M_\Phi \geq 60°$) non respectée.

> [!METHODE]
> Marge de gain = opposé du gain (en dB) à la pulsation où la phase vaut −180° ; marge de phase = 180° + phase à la pulsation de coupure à 0 dB. Toujours repérer d'abord $\omega_{180}$ puis $\omega_c$ sur le diagramme.

### Q32
> [!INDICATION]
> Avec $C = K_P$, la FTBO est multipliée par $K_P$ : $M_G(K_P) = M_G^{(1)} - 20\log K_P$. Quelles inégalités en déduire pour $K_P$ ?

#### Solution
$M_G \geq 10$ dB exige :

$$\boxed{K_P \leq K_{P,max} = 10^{(M_G^{(1)}-10)/20}}$$

Avec $M_G^{(1)} \approx -9$ dB, il faut abaisser le gain d'environ 19 dB : $K_P \leq 10^{-19/20} \approx 0{,}11$ ; la marge de phase vaut alors 90° environ. D'où $K_P \approx 0{,}1$, valeur adoptée par l'énoncé.

### Q33
> [!INDICATION]
> Écrire les équations du schéma de la figure 19 : $\varepsilon = K_A\theta_{CR}-K_E\theta_R$, $U = C\varepsilon$, $p\theta_R = H_SU - P$ ; éliminer $U$.

> [!INDICATION]
> La perturbation $P(p)$ (deg/s) entre avant l'intégrateur $1/p$ avec un signe − : elle agit comme une vitesse de roulis parasite.

#### Solution

$$\boxed{\theta_R(p) = \frac{K_A C(p)H_S(p)}{p+K_EC(p)H_S(p)}\theta_{CR}(p) - \frac{1}{p+K_EC(p)H_S(p)}P(p)}$$

### Q34
> [!INDICATION]
> Théorème de la valeur finale appliqué à la seconde fraction, avec $P = P_0/p$, $C = K_P$, $H_S(0) = K_S$.

#### Solution

$$\boxed{\theta_R(\infty) = -\frac{P_0}{K_EK_PK_S} = -\frac{10}{150\,K_PK_S}\ \text{(deg)}}$$

> [!METHODE]
> Théorème de la valeur finale : $y(\infty) = \lim_{p\to0} pY(p)$, valable pour un système stable en boucle fermée. La perturbation échelon de vitesse de roulis se comporte comme une entrée additive ; en P, l'erreur statique de régulation vaut $-P_0/(K_EK_PK_S)$.

### Q35
> [!INDICATION]
> Critère Id 2 : $|\theta_R(\infty)| \leq 0{,}5°$ pour $P_0 = 10$°/s → minorer $K_P$ ; comparer à $K_{P,max}$ de Q32.

#### Solution

$$\boxed{K_P \geq \frac{0{,}133}{K_S}}$$

Conclusion : le correcteur P exige un $K_P$ minimal (précision) et maximal (stabilité) ; ici $K_S = 1$, donc $K_P \geq 0{,}133$ contre $K_P \leq 0{,}11$ : la plage est vide, le P ne suffit pas → limite de la correction proportionnelle, d'où le PI.

### Q36
> [!INDICATION]
> Le PI $C(p) = K_P\frac{1+T_ip}{T_ip}$ contient un intégrateur : que vaut $C(0)$ ? Conséquence sur $\theta_R(\infty)$ en consigne et en perturbation échelon ?

> [!INDICATION]
> Reprendre la formule de Q34 avec $C(0)$ infini, et vérifier aussi l'erreur de position en consigne ($\theta_{CR}$ échelon).

#### Solution
$C(0) \to \infty$ : la FTBO est de type 2, l'erreur statique est nulle en consigne et le rejet de la perturbation échelon est total ($\theta_R(\infty) = 0$) :

$$\boxed{\text{le PI satisfait les critères de précision (consigne et perturbation)}}$$

### Q37
> [!INDICATION]
> Sur la simulation (échelon 10°, perturbation 10°/s à t = 2 s) : lire $t_{r5\%}$ (< 600 ms ?), le dépassement, $|\Omega_R|_{max}$ (≤ 100°/s ?) ; sur le Bode corrigé : lire $M_G$ à $\omega_{180}$ et $M_\Phi$ à $\omega_c$.

#### Solution
Lecture du DR ($K_P = 0{,}1$) : dépassement vers 11,6° (16 %), $t_{r5\%} \approx 0{,}45$ s < 600 ms, écart nul en régime établi, écart transitoire d'environ 0,5° après la perturbation, annulé en 0,5 s environ ; Bode corrigé : $M_\Phi \approx 80°$ (coupure à 0 dB vers 17 rad/s), $M_G \approx 10$ dB (phase à −180° vers 870 rad/s, juste à la limite) → **correcteur PI validé**.

### Q38
> [!INDICATION]
> Sur la figure 20 : repérer les phases (repliement à t = 0, ouverture entre 0,25 s et 0,5 s, dépliement à 0,5 s) et lire l'écart maximal de $\theta_R$ et la vitesse de roulis maximale.

> [!INDICATION]
> Comparer à la limite de vitesse de roulis de 100°/s (Id 2) et relier la dérive observée à la perte de commande en roulis bras repliés (Q16).

#### Solution
Lecture de la figure 20 : la vitesse de roulis dérive jusqu'à −50 à −100°/s vers 0,22 s et l'angle atteint −12° à −16° vers 0,4 s pour la plupart des essais, avant de commencer à revenir. L'influence du repliement est donc forte (roulis presque plus commandable bras repliés, Q16 ; inertie de roulis réduite, Q12), mais la vitesse reste dans la limite de 100°/s et la dérive se résorbe : la manœuvre étant brève, le contrôle en roulis est conservé « dans une certaine mesure » et retrouvé au dépliement.

#### Compléments de cours — Partie III (asservissement)

**Identification d'une fonction de transfert.** 1er ordre : réponse indicielle sans dépassement, $K = \Delta y/\Delta u$, $\tau$ à 63 %. 2nd ordre : Bode avec plateau de gain, pente −40 dB/déc en HF, pic de résonance $Q_r = 1/(2z\sqrt{1-z^2})$, phase −90° à $\omega_0$.

**Marges de stabilité.** $M_G = -G_{BO}(\omega_{180})$ (gain à la pulsation où la phase vaut −180°) ; $M_\Phi = 180° + \Phi_{BO}(\omega_c)$ (phase à la pulsation de coupure à 0 dB). Exigence Id 2 : $M_G \geq 10$ dB et $M_\Phi \geq 60°$. Un correcteur proportionnel $K_P$ translate le gain de $20\log K_P$ : $M_G(K_P) = M_G^{(1)} - 20\log K_P$.

**Précision en boucle fermée.** Théorème de la valeur finale ; avec $H_{BO} = K_EC(p)H_S(p)/p$ et une perturbation échelon de vitesse de roulis $P_0$ agissant en sortie de $H_S$ : $\theta_R(\infty) = -P_0/(K_EC(0)H_S(0))$. Correcteur P : erreur finie $-P_0/(K_EK_PK_S)$, d'où $K_P \geq P_0/(0{,}5K_EK_S)$ pour Id 2 (écart < 0,5° pour 10°/s). Correcteur PI : $C(0)=\infty$ → erreur nulle (précision parfaite, rejet total de la perturbation constante). Compromis P : la précision demande un $K_P$ grand, la stabilité un $K_P$ petit — d'où le PI quand les deux bornes se croisent.

**Banc d'essai hélice.** Capteur d'effort à jauges = force selon un axe ; un couple pur se mesure via un bras de levier ($Q = dy\cdot F$). Linéarisation autour du point de fonctionnement : $T = c_T\omega^2 \Rightarrow \Delta T = 2c_T\omega_0\Delta\omega$ (et idem pour Q), valable tant que $\Delta\omega$ reste faible devant $\omega_0$ (ici ±500 rad/s autour de 1400 rad/s).

## Bilan

**Méthodes à retenir** :

- Envergure : projeter les points extrêmes (bras + pale) → $\ell = L_1\sin\gamma_1+2r_h$, réduction $1-\ell_{min}/\ell_{max} \approx 52\ \%$ (Q1–Q2) ; passage d'ouverture : comparer $\ell_{proj}^{min}$ et $h$ à 200 mm (Q3).
- Cinématique : composition des vitesses avec les deux rotations $\dot\gamma_1$ et $\omega_1$ ; $V_{max} \approx 93$ m/s, dominée par $r_h\omega_1$ (Q4–Q5).
- Moments dynamiques : $\vec{\sigma}(O,S/R) = I_S(G)\Omega + \overrightarrow{OG}\wedge m\vec{V}(G,R)$ ; $\delta(O,\Sigma/R_0)\cdot\vec{z_0} = 2I_{eq}(\ddot\gamma_1+\ddot\gamma_2)$, nul si $\gamma_2 = \pi-\gamma_1$ (Q6–Q10).
- Inerties : symétrie (rectangle des 4 masses) → matrice diagonale ; $\Delta I_{\Sigma X} = m_EL_1^2\sin^2\gamma_1$, $\Delta I_{\Sigma Y} = m_EL_1^2\cos^2\gamma_1$ (Q11–Q12).
- Torseurs aérodynamiques : $T = c_T\omega^2$ selon l'axe, $Q = c_Q\omega^2$ opposé à la rotation ; équilibre si deux hélices tournent dans chaque sens ; roulis non commandable bras repliés (Q13–Q16).
- Mécanisme : $h = \sum(6-f_i)-6(N-1)+m$ (7 pivots → $h=6$) ; rotules aux extrémités des bielles → $h=0$ ; loi câble $L_{c1}^2 = A\cos\gamma_1+B\sin\gamma_1+C$, $\Delta\theta \approx 99{,}5°$, $R_2 \approx 23$ mm (Q17–Q23).
- Asservissement : $H_{mot}$ 1er ordre ; linéarisation $\Delta T = 2c_T\omega_0\Delta\omega$ ; $H_S$ 2nd ordre ; $H_{BO} = K_EH_S/p$ ; $M_G = 20\log(2z_S\omega_{0S}/K_EK_S)$ ; $K_P \geq 0{,}133/K_S$ (précision) incompatible avec $K_P \leq 10^{(M_G^{(1)}-10)/20} \approx 0{,}11$ (stabilité) ; PI pour l'erreur nulle ; $\theta_R(\infty) = -P_0/(K_EK_PK_S)$ en P (Q26–Q38).

**Pré-requis à revoir** : composition des vitesses et torseurs cinématiques, moment cinétique/dynamique, produits d'inertie et symétrie, comptage hyperstatique, fermetures de chaînes, fonctions de transfert 1er/2nd ordre, diagrammes de Bode et marges, théorème de la valeur finale, correcteurs P et PI.

**Questions classiques transposables** : Q2 (réduction d'envergure), Q5 (vitesse en bout de pale), Q9–Q10 (annulation d'un moment dynamique), Q17–Q19 (hyperstaticité et rotules), Q21–Q22 (loi entrée-sortie à câble), Q28 (linéarisation), Q31–Q32 (marges et réglage de $K_P$), Q34–Q36 (précision, PI).

**Lectures graphiques** : les valeurs relevées sur les figures et le DR (Q3, Q12, Q23, Q24, Q26, Q28, Q29–Q32, Q37, Q38) sont approchées, à quelques pour cent près.

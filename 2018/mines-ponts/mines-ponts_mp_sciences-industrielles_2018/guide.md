# Mines-Ponts MP — Sciences industrielles 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Sciences industrielles du concours Mines-Ponts, filière MP, session 2018 (durée 3 h, calculatrice et tout dispositif électronique interdits ; énoncé de 11 pages + 6 pages de documents D1 à D6, réponses sur un document-réponse de 12 pages). Le sujet s'intéresse au **support de caméra assurant la liaison entre le porteur et la caméra** : d'abord un stabilisateur *passif* (poignée + contrepoids), puis le stabilisateur *actif* tri-axial **CAM-GYR** (nacelle motorisée + centrale AHRS).

**Découpage et notions mobilisées** — quatre parties, 30 questions :

- **Partie I (Q1–Q8)** — mécanique du solide : torseurs cinématiques et composition des vitesses, liaisons (cardan, rotule), statique du solide (théorème du moment statique), théorème de l'énergie-puissance, oscillateur du 2nd ordre (pulsation propre, amortissement, temps de réponse à 5 %), réglage par abaque ;
- **Partie II (Q9–Q15)** — chaîne d'information : angles de Cardan et matrices de passage, capteurs inertiels (accéléromètre, magnétomètre, gyromètre), changement de base de vecteurs, limites de mesure (degrés de liberté observables) ;
- **Partie III (Q16–Q26)** — asservissement de l'axe de tangage : schémas blocs, FTBO/FTBF, filtre passe-bas du 1er ordre, critère de Hurwitz, forme canonique du 2nd ordre, dépassement, théorème de la valeur finale, rejet de perturbation ;
- **Partie IV (Q27–Q30)** — dynamique en phase de suivi : théorème du moment dynamique, opérateur d'inertie et plans de symétrie massique, effets gyroscopiques, calcul de couple moteur.

**Difficulté et gestion du temps** : 3 h pour 30 questions (~6 min/question). Les questions de calcul direct (Q3, Q4, Q11, Q18–Q20, Q22–Q25, Q29) rapportent vite ; les questions de lecture de figures (Q5, Q6, Q8, Q9, Q21, Q26, Q30) se préparent au brouillon. Questions abordables à ne pas laisser passer : Q1–Q3 (cinématique/statique simples), Q7 (liaisons), Q13–Q14 (lecture directe), Q18–Q20 (FTBO/FTBF standards), Q23–Q25 (valeur finale), Q28–Q29 (symétrie, barycentre).

**Limite de la source** : extraction texte sans OCR des figures (documents D1–D4, abaque Q5, tracés Q20/Q21, Q26, Q30, figure 8, valeurs numériques de D6) : pour ces questions, la méthode est donnée et la réponse déductible du texte, avec la limite signalée (voir revue).

## Partie I — Analyse mécanique des stabilisateurs passif et actif

Cette partie quantifie d'abord le stabilisateur passif (Q1–Q6 : cinématique de maintien d'attitude, condition d'équilibre, réglage du contrepoids, équation de mouvement) puis modélise les liaisons de la nacelle active (Q7–Q8).

**Rappels de cours.** Torseur cinématique : $\{\mathcal{V}(i/j)\}_A = \{\vec{\omega}(i/j) ; \vec{V}(A,i/j)\}$, et composition $\{\mathcal{V}(i/0)\} = \{\mathcal{V}(i/j)\} + \{\mathcal{V}(j/0)\}$. Un solide dont l'attitude est fixe ne tourne que selon un axe : ici la verticale $\vec{Z_0}$. Théorème de l'énergie-puissance : $\frac{dT}{dt} = P_{ext} + P_{int}$ ; pour un système à un degré de liberté $\jmath$ : $T = \frac{1}{2}J\dot\jmath^2$. Oscillateur du 2nd ordre : $Q_1\ddot\jmath + Q_2\dot\jmath + Q_3\jmath = 0$, $\omega_0 = \sqrt{Q_3/Q_1}$, $\zeta = Q_2/(2\sqrt{Q_1Q_3})$ ; pour $\zeta = 1$, $t_{5\%}\omega_0 = 4{,}7$. Stabilité d'un équilibre de pesanteur : stable si le centre de gravité est au-dessous du point d'appui.

### Q1
> [!INDICATION]
> « Attitude verticale » signifie que le support ne peut tourner que selon la verticale : quelles composantes de $\vec{\omega}(2/0)$ sont nulles ?

> [!INDICATION]
> Pour la composition des vitesses, écrire $\{\mathcal{V}(2/0)\}_O = \{\mathcal{V}(2/1)\}_O + \{\mathcal{V}(1/0)\}_O$ et identifier terme à terme.

> [!INDICATION]
> Discuter selon que le terme $w_z(2/0)-w_z(1/0)$ est nul ou non : quelles liaisons autorisent deux rotations selon les horizontales (et éventuellement une selon la verticale) ?

#### Solution

a) L'attitude verticale de la caméra impose $w_x(2/0) = w_y(2/0) = 0$ :

$$\left\{\mathcal{V}(2/0)\right\}_O = \begin{pmatrix} \vec{\omega}(2/0) = w_z(2/0)\,\vec{Z_0} \\ \vec{V}(O,2/0) = v_x(2/0)\vec{X_0} + v_y(2/0)\vec{Y_0} + v_z(2/0)\vec{Z_0} \end{pmatrix}_O$$

b) Par composition : $\{\mathcal{V}(2/1)\}_O = \{\mathcal{V}(2/0)\}_O - \{\mathcal{V}(1/0)\}_O$, d'où :

$$\vec{\omega}(2/1) = -w_x(1/0)\,\vec{X_0} - w_y(1/0)\,\vec{Y_0} + \bigl(w_z(2/0)-w_z(1/0)\bigr)\vec{Z_0}$$

$$\vec{V}(O,2/1) = \bigl(v_x(2/0)-v_x(1/0)\bigr)\vec{X_0} + \bigl(v_y(2/0)-v_y(1/0)\bigr)\vec{Y_0} + \bigl(v_z(2/0)-v_z(1/0)\bigr)\vec{Z_0}$$

Le maintien d'attitude pour tout mouvement du porteur exige que la liaison (1)-(2) autorise les rotations relatives selon $\vec{X_0}$ et $\vec{Y_0}$. Si $w_z(2/0) = w_z(1/0)$ : **cardan** (deux pivots d'axes horizontaux concourants en O) ; si $w_z(2/0) \neq w_z(1/0)$ est possible : **rotule** en O. Les deux sont compatibles.

> [!METHODE]
> « Maintien d'attitude » = le torseur cinématique du solide doit avoir une seule composante de rotation non nulle, selon la verticale ; la liaison avec le porteur doit compenser toutes les autres rotations du porteur.

### Q2
> [!INDICATION]
> Isoler E = {support + caméra} en phase statique (poignée immobile) : quelles sont les actions extérieures (penser pesanteur et liaison en O) ?

> [!INDICATION]
> Appliquer le théorème du moment statique en O. Une liaison de type cardan ne transmet pas de moment selon les axes horizontaux : quelle condition géométrique sur $G_c$ en résulte ?

#### Solution

a) Actions extérieures : la pesanteur $-m_c g\vec{Z_0}$ en $G_c$ ; l'action de liaison $\{\mathcal{T}(1\to 2)\}_O = \{R ; M_O\}$ en O.

b) TMS en O : $M_O(1\to 2) + \overrightarrow{OG_c}\wedge(-m_c g\vec{Z_0}) = \vec{0}$. Le moment du poids selon $\vec{X_0}$ et $\vec{Y_0}$ doit être nul :

$$\boxed{\overrightarrow{OG_c} \text{ colinéaire à } \vec{Z_0} \; (G_c \text{ à la verticale de } O)}$$

c) Stable si $G_c$ au-dessous de O, instable si au-dessus. Sans contrepoids, la caméra fixée au-dessus de O place $G_c$ au-dessus de O : équilibre **instable**. L'utilisateur doit régler un contrepoids (masse et position réglables, exigence 2.1 « pré-réglage ») pour ramener G au-dessous de O.

> [!PIEGE]
> Ne pas confondre « Gc sur la verticale de O » (condition d'équilibre, nécessaire) et « Gc au-dessous de O » (condition de stabilité) : la première donne un équilibre, la seconde dit s'il est stable.

### Q3
> [!INDICATION]
> Exprimer le centre de gravité G de E' = {support, caméra, contrepoids} par la relation barycentrique, avec $\overrightarrow{OG_c} = L_c\vec{Z_2}$ et $\overrightarrow{OG_{cp}} = -L_{cp}\vec{Z_2}$.

> [!INDICATION]
> L'attitude est satisfaisante et l'équilibre stable quand G est strictement au-dessous de O : traduire sur les coefficients de $\overrightarrow{OG}$.

#### Solution

$$\overrightarrow{OG} = \frac{m_c L_c - m_{cp}L_{cp}}{m_c+m_{cp}}\,\vec{Z_2}$$

Attitude satisfaisante ($\vec{Z_2}$ vertical) + équilibre stable $\iff$ G strictement au-dessous de O :

$$\boxed{m_{cp}\,L_{cp} > m_c\,L_c}$$

> [!METHODE]
> Pour un pendule pesant articulé en O, « bien réglé et stable » se traduit toujours par un centre de gravité strictement sous le point d'articulation — ici par une inégalité entre moments statiques $m_{cp}L_{cp}$ et $m_cL_c$.

### Q4
> [!INDICATION]
> Énergie cinétique d'une masse ponctuelle : $2T = m\lVert\vec{V}\rVert^2$. Exprimer $\vec{V}(G_c/0)$ par dérivation de $\overrightarrow{OG_c} = L_c\vec{Z_2}$ (rotation de $\jmath$ autour de $\vec{Y_2}$).

> [!INDICATION]
> Puissances : poids des deux masses (projeter sur la vitesse), dissipation $-r\dot\jmath$ dans la liaison (le point O est fixe dans 1 et 2). P(int) = 0 (liaisons parfaites).

> [!INDICATION]
> TEP : dériver $T$, diviser par $\dot\jmath$, linéariser $\sin\jmath \approx \jmath$ autour de 0, et identifier $Q_1, Q_2, Q_3$.

#### Solution

a) $\lVert\vec{V}(G_c/0)\rVert = L_c|\dot\jmath|$ :

$$\boxed{2T(m_c/0) = m_cL_c^2\dot\jmath^2}$$

b) $$\boxed{2T(m_{cp}/0) = m_{cp}L_{cp}^2\dot\jmath^2}$$

c) $$\boxed{P(E'\to E'/0) = (m_cL_c - m_{cp}L_{cp})g\sin\jmath\,\dot\jmath - r\dot\jmath^2}$$

d) $$\boxed{P(\text{int à } E') = 0}$$

e) TEP : $\frac{d}{dt}\bigl[\frac{1}{2}(m_cL_c^2+m_{cp}L_{cp}^2)\dot\jmath^2\bigr] = P_{ext}$, soit après division par $\dot\jmath$ et linéarisation :

$$\boxed{Q_1 = m_cL_c^2 + m_{cp}L_{cp}^2}$$

$$\boxed{Q_2 = r}$$

$$\boxed{Q_3 = (m_{cp}L_{cp}-m_cL_c)g}$$

> [!PIEGE]
> Ne pas oublier le terme de dissipation $-r\dot\jmath^2$ dans $P_{ext}$ (c'est lui qui donne $Q_2$), et diviser par $\dot\jmath$ avant de linéariser.

### Q5
> [!INDICATION]
> Exprimer $\omega_0^2 = Q_3/Q_1$ avec les $Q_i$ de Q4. Traduire l'exigence 2.1.1 : « sans oscillations » = $\zeta \geq 1$ ; le plus rapide est $\zeta = 1$ avec $t_{5\%}\omega_0 = 4{,}7$ et $t_{5\%} < 3$ s.

> [!INDICATION]
> En déduire la valeur cible de $\omega_0$, puis lire sur l'abaque (isovaleurs de $\omega_0$ en fonction de $m_{cp}$, $L_{cp}$, pour 3 valeurs de $m_c$) la valeur de $L_{cp}$ pour $m_c = 1000$ g, $m_{cp} = 180$ g.

#### Solution

$$\omega_0^2 = \frac{(m_{cp}L_{cp}-m_cL_c)g}{m_cL_c^2+m_{cp}L_{cp}^2}$$

Exigence 2.1.1 : $\zeta = 1$ (sans oscillations, le plus rapide), $t_{5\%} = 4{,}7/\omega_0 < 3$ s, soit $\omega_0 \geq 1{,}57\ \text{rad/s}$. Pour $m_c = 1000$ g et $m_{cp} = 180$ g, on résout sur l'abaque :

$$(m_{cp}L_{cp}-m_cL_c)g = \omega_0^2(m_cL_c^2+m_{cp}L_{cp}^2), \qquad L_{cp}\in(26,36)\ \text{cm}, \qquad m_{cp}L_{cp} > m_cL_c$$

**Limite** : abaque et $L_c$ sur figures non OCRisées ; valeur numérique de $L_{cp}$ non extractible du texte (voir revue).

### Q6
> [!INDICATION]
> Même lecture d'abaque pour chaque couple $(m_c, m_{cp})$ du tableau (3 masses de caméra × 3 contrepoids) : quelle condition doit vérifier chaque cellule pour que l'exigence 2.1.1 soit satisfaite ?

#### Solution

Pour chaque cellule, $L_{cp}$ est la solution de l'équation de Q5 à l'isovaleur $\omega_0 = 4{,}7/3 \approx 1{,}57\ \text{rad/s}$, avec $L_{cp}\in(26,36)$ cm et $m_{cp}L_{cp} > m_cL_c$. Si les trois contrepoids admettent un tel réglage pour chaque masse de caméra, **l'exigence 2.1.1 est satisfaite**. Limite : valeurs lues sur l'abaque (image non OCRisée) — voir revue.

### Q7
> [!INDICATION]
> Suivre la chaîne mécanique de la base (1) vers la caméra : quelles sont les trois mobilités motorisées, et quels points (O, O') sont à l'intersection de quels axes (document D6) ?

> [!INDICATION]
> Nommer chaque liaison pivot par son axe et son centre ; la caméra est-elle mobile par rapport au support (4) ?

#### Solution

| Solides | Liaison | Caractéristiques |
|---|---|---|
| 1 et 2 | pivot (lacet) | axe $(O,\vec{Z_1})=(O,\vec{Z_2})$, centre O |
| 2 et 3 | pivot (roulis) | axe $(O,O')$ selon $\vec{X_2}=\vec{X_3}$ |
| 3 et 4 | pivot (tangage) | axe $(O',\vec{Y_3})=(O',\vec{Y_4})$, centre O' |

Caméra + AHRS : **encastrement** avec (4).

> [!METHODE]
> Dans une nacelle de cardan, les axes se lisent sur les points d'intersection donnés (O = lacet ∩ roulis, O' = roulis ∩ tangage) : l'axe médian (roulis) passe par O et O'.

### Q8
> [!INDICATION]
> Représenter en 3D les trois axes concourants deux à deux (O et O'), en respectant la disposition du document-réponse : lacet vertical en O, roulis horizontal passant par O et O', tangage en O' perpendiculaire au roulis.

#### Solution

```
              Z1 = Z2  (axe de LACET, vertical)
                |
                O -------- X2 = X3 ------- O'
               /|          (axe de ROULIS)   |
             Y1 Y2                           O' ---- Y3 = Y4
                                               (axe de TANGAGE)
                                               | solide 4 + caméra (B4)
```

## Partie II — Analyse de la chaîne d'information de la caméra stabilisée

Cette partie construit l'orientation de la caméra (angles de Cardan, Q9–Q12) puis le passage des mesures du gyromètre aux vitesses de lacet/roulis/tangage (Q13–Q15). **Convention retenue** (document D3 non OCRisé) : lacet $\psi$ autour de $\vec{Z_1}$, roulis $\theta$ autour de $\vec{X_2}$, tangage $\varphi$ autour de $\vec{Y_3}$ — cohérente avec les intersections O/O' du document D6 et les Q13–Q14.

**Rappels de cours.** Changement de base : $[v]_{B_4} = P^T [v]_{B_1}$ avec $P = P_{B_1\leftarrow B_4} = R_z(\psi)R_x(\theta)R_y(\varphi)$. Un vecteur mesuré dans $B_4$ s'obtient par transposition. L'accélération de pesanteur n'a que deux degrés de liberté visibles (sa norme est fixée à $g$) : elle ne détecte pas la rotation autour de la verticale. Le magnétomètre (champ terrestre incliné de $\gamma = 64°$) fournit l'information de cap manquante. Le gyromètre mesure $[\omega]_{B_4}$ ; les vitesses de Cardan s'obtiennent en écrivant $\vec\omega = \dot\psi\vec{Z_1} + \dot\theta\vec{X_2} + \dot\varphi\vec{Y_3}$ puis en projetant sur $B_4$.

### Q9
> [!INDICATION]
> Compléter les deux rotations manquantes après la première (lacet $\psi$ autour de $\vec{Z_1}$) : quelles sont les deux articulations suivantes de la nacelle (roulis puis tangage) et leurs axes ?

> [!INDICATION]
> Écrire la matrice de rotation élémentaire autour de chaque axe (penser à l'ordre mécanique : Z, puis X, puis Y).

#### Solution

$$R_z(\psi) = \begin{pmatrix} c_\psi & -s_\psi & 0 \\ s_\psi & c_\psi & 0 \\ 0 & 0 & 1 \end{pmatrix}$$

$$R_x(\theta) = \begin{pmatrix} 1 & 0 & 0 \\ 0 & c_\theta & -s_\theta \\ 0 & s_\theta & c_\theta \end{pmatrix}$$

$$R_y(\varphi) = \begin{pmatrix} c_\varphi & 0 & s_\varphi \\ 0 & 1 & 0 \\ -s_\varphi & 0 & c_\varphi \end{pmatrix}$$

### Q10
> [!INDICATION]
> La matrice de passage de $B_4$ à $B_1$ est le produit des trois rotations dans l'ordre : $P = R_z(\psi)R_x(\theta)R_y(\varphi)$. Développer le produit.

#### Solution

$$P_{B_1\leftarrow B_4} = \begin{pmatrix} c_\psi c_\varphi - s_\psi s_\theta s_\varphi & -s_\psi c_\theta & c_\psi s_\varphi + s_\psi s_\theta c_\varphi \\ s_\psi c_\varphi + c_\psi s_\theta s_\varphi & c_\psi c_\theta & s_\psi s_\varphi - c_\psi s_\theta c_\varphi \\ -c_\theta s_\varphi & s_\theta & c_\theta c_\varphi \end{pmatrix}$$

### Q11
> [!INDICATION]
> Le vecteur pesanteur dans $B_1$ est $(0,0,-g)$ ; dans $B_4$ : $[a]_{B_4} = P^T(0,0,-g)$, c'est-à-dire $-g$ fois la 3e ligne de $P$. Écrire les trois composantes.

> [!INDICATION]
> Montrer que $a_X^2+a_Y^2+a_Z^2 = g^2$ : combien d'équations indépendantes pour combien d'inconnues ? Quelle rotation la pesanteur ne voit-elle pas ?

#### Solution

$$a_X = g\cos\theta\sin\varphi$$

$$a_Y = -g\sin\theta$$

$$a_Z = -g\cos\theta\cos\varphi$$

On a $a_X^2+a_Y^2+a_Z^2 = g^2$ : deux équations indépendantes pour trois inconnues $(\psi,\theta,\varphi)$. **L'accéléromètre seul ne suffit pas** : la pesanteur est invariante par rotation de lacet autour de la verticale, $\psi$ est indéterminé.

> [!PIEGE]
> Trois composantes mesurées mais seulement deux indépendantes (la norme est fixée) : c'est le lacet, pas le roulis, qui est inobservable par la pesanteur.

### Q12
> [!INDICATION]
> Le magnétomètre mesure $[m]_{B_4} = P^T(M\cos\gamma, 0, -M\sin\gamma)$. Après Q11, $\theta$ et $\varphi$ sont connus : écrire une composante de $m$ (par exemple $m_Y$) et montrer qu'elle détermine $\psi$.

#### Solution

$$m_Y = M\bigl[\cos\gamma(s_\psi c_\varphi + c_\psi s_\theta s_\varphi) - \sin\gamma(s_\psi s_\varphi - c_\psi s_\theta c_\varphi)\bigr]$$

équation de la forme $A\sin\psi + B\cos\psi = m_Y$ : une seule équation suffit pour $\psi$ une fois $\theta$, $\varphi$ connus (deux vecteurs mesurés = 4 équations indépendantes pour 3 inconnues).

### Q13
> [!INDICATION]
> À $\psi=\theta=\varphi=0$, les bases $B_4$ et $B_1$ sont confondues : faire coïncider chaque direction de mesure [X, Y, Z] avec l'axe de rotation correspondant de la nacelle (lacet vertical, roulis, tangage horizontaux).

#### Solution

| Direction | Axe |
|---|---|
| X | Roulis ($\theta$) |
| Y | Tangage ($\varphi$) |
| Z | Lacet ($\psi$) |

### Q14
> [!INDICATION]
> Quelle rotation est la dernière de la chaîne cinématique ? Son axe est alors confondu avec un vecteur de la base finale $B_4$, donc avec une direction du gyromètre, quelle que soit l'attitude.

#### Solution

La rotation de tangage est la dernière : $\vec{Y_4} = \vec{Y_3}$ reste confondu avec l'axe du pivot (3)-(4). C'est la direction **Y** du gyromètre qui reste toujours colinéaire à l'axe de **tangage**.

### Q15
> [!INDICATION]
> Dans la vue plane (plan $X_4Z_4$ du capteur), placer l'axe de roulis $\vec{X_2}=\vec{X_3}$ (angle $\varphi$ avec $\vec{X_4}$) et l'axe de lacet (composantes dans $B_4$ à déterminer via $P$).

> [!INDICATION]
> Écrire $\vec\omega(4/1) = \dot\psi\vec{Z_1}+\dot\theta\vec{X_2}+\dot\varphi\vec{Y_4}$, projeter sur $B_4$ pour obtenir $\omega_x, \omega_y, \omega_z$ en fonction de $\dot\psi, \dot\theta, \dot\varphi$, puis inverser.

#### Solution

$$\omega_x = \dot\theta\cos\varphi - \dot\psi\cos\theta\sin\varphi$$

$$\omega_y = \dot\varphi + \dot\psi\sin\theta$$

$$\omega_z = \dot\theta\sin\varphi + \dot\psi\cos\theta\cos\varphi$$

et à l'inversion :

$$\dot\theta = \omega_x\cos\varphi + \omega_z\sin\varphi$$

$$\dot\psi = \frac{\omega_x\sin\varphi + \omega_z\cos\varphi}{\cos\theta}$$

$$\dot\varphi = \omega_y - \tan\theta(\omega_x\sin\varphi + \omega_z\cos\varphi)$$

> [!METHODE]
> Vitesses de Cardan depuis un gyromètre : écrire le vecteur rotation comme somme des trois rotations élémentaires, projeter dans la base du capteur, inverser le système 3×3 (attention au cosθ au dénominateur : singularité de Cardan à θ = ±90°).

## Partie III — Validation des performances globales de la caméra stabilisée

Cette partie justifie le filtre passe-bas en entrée de commande (Q16), identifie le modèle de l'axe de tangage (Q17–Q18), en étudie la stabilité (Q19–Q21), puis le rejet de perturbation (Q22–Q26).

**Rappels de cours.** Filtre passe-bas du 1er ordre : $H(p) = 1/(1+\tau p)$, réponse à un échelon : $1-e^{-t/\tau}$. FTBO/FTBF : $FTBF = FTBO/(1+FTBO)$. Stabilité d'un polynôme du 2nd ordre (Hurwitz) : coefficients strictement positifs. Forme canonique : $p^2/\omega_0^2 + 2\zeta p/\omega_0 + 1$ ; dépassement $D\% = 100e^{-\pi\zeta/\sqrt{1-\zeta^2}}$. Théorème de la valeur finale : $y(\infty) = \lim_{p\to0}pY(p)$.

### Q16
> [!INDICATION]
> Une rampe de pente 1 est la réponse à un échelon d'un intégrateur : quelle fonction de transfert ? Un filtre passe-bas du 1er ordre de constante de temps $\tau$ : quelle fonction de transfert ?

> [!INDICATION]
> Pour $i=3$, la sortie vaut $A_3(p)\times\alpha^*/p$ : en déduire la réponse temporelle (exponentielle).

#### Solution

$$A_2(p) = \frac{1}{p}$$

$$A_3(p) = \frac{1}{1+\tau p}$$

Pour $i=3$ : $\alpha^{*a}(t) = \alpha^*(1-e^{-t/\tau})u(t)$ (exponentielle de constante de temps $\tau$, valeur finale $\alpha^*$).

### Q17
> [!INDICATION]
> Faire correspondre chaque bloc du modèle 1 au schéma du document D4 (filtre H(p), correcteur CoT, gain moteur KmT, retour dérivé KdaT, mesure d'angle, gyromètre).

> [!INDICATION]
> Quelle grandeur physique mesure le gyromètre de l'axe de tangage, et quel lien avec l'angle $\jmath(t)$ ?

#### Solution

| Modèle 1 | Document D4 |
|---|---|
| $A_i(p)$ | $H(p)$ filtre passe-bas |
| $K_P$ | $CoT(p)$ correcteur |
| $K_m$ | $K_{mT}$ |
| $A/(1+\tau_mp)$ | moteur + charge (1er ordre) |
| $1/p$ | intégration vitesse → angle |
| $K_D$ | $K_{d\alpha T}$ (correcteur dérivé) |
| $Mes_j$ | mesure de $\alpha_T$ (AHRS) |
| $g_1(p)$ | vitesse angulaire de tangage (gyromètre) |

$$\boxed{g_1(t) = \frac{d\jmath(t)}{dt} \;\; (g_1(p) = p\jmath(p))}$$

### Q18
> [!INDICATION]
> Écrire les équations des deux sommateurs (retour unité de $\jmath$ sur le premier, retour $K_D g_1$ sur le second), éliminer et utiliser $K_mA = 1$ : quelle FTBO, quelle FTBF ?

#### Solution

$$\jmath = \frac{1}{p(1+\tau_mp)}\bigl[K_P(A_i\jmath^*-\jmath) + K_Dp\jmath\bigr]$$

$$\boxed{FTBO(p) = \frac{K_P - K_Dp}{p(1+\tau_mp)}}$$

$$\boxed{FTBF(p) = \frac{K_PA_i(p)}{\tau_mp^2 + (1-K_D)p + K_P}}$$

### Q19
> [!INDICATION]
> Le polynôme caractéristique est au dénominateur de la FTBF : appliquer Hurwitz (2nd ordre : coefficients strictement positifs). Quelle inégalité sur $K_D$ ?

#### Solution

$\tau_mp^2 + (1-K_D)p + K_P$ : Hurwitz donne $\tau_m > 0$, $K_P > 0$, et $1-K_D > 0$ :

$$\boxed{K_D < 1 \;\; (K_D^{max} = 1, \text{ borne exclue})}$$

Critère utilisé : **Hurwitz** (à $K_D = 1$ : pôles imaginaires purs, limite de stabilité).

### Q20
> [!INDICATION]
> Avec $K_D=0{,}5$, $\tau_m=0{,}2$, $K_P=10$ : mettre le polynôme sous forme canonique $p^2/\omega_0^2 + 2\zeta p/\omega_0 + 1$ et calculer $\zeta$. Que vaut le dépassement si $\zeta < 1$ ?

#### Solution

$0{,}2p^2 + 0{,}5p + 10 = 0$ : $\omega_0 = \sqrt{50} \approx 7{,}07\ \text{rad/s}$, $\zeta = 0{,}5/(2\sqrt{2}) \approx 0{,}177 < 1$ → régime pseudo-périodique : **oui, oscillations et dépassement**, $D\% \approx 100e^{-\pi\cdot0{,}177/\sqrt{1-0{,}177^2}} \approx 57\ \%$.

### Q21
> [!INDICATION]
> Le filtre passe-bas $A_3 = 1/(1+2p)$ transforme l'échelon de consigne en entrée « douce » (exponentielle, τ = 2 s) : lire sur le tracé du document-réponse l'absence de dépassement et l'arrivée progressive.

#### Solution

Avec le filtre passe-bas de constante de temps $\tau = 2$ s et de gain 1, la réponse à un échelon de 10° à $t=1$ s monte et se stabilise **sans aucun dépassement** (le 1er ordre en série amortit la résonance) : conforme à l'exigence 1.12 « maîtriser les déplacements » — le problème d'oscillations de Q20 est réglé. Limite : valeurs sur le tracé du DR (image non OCRisée) — voir revue.

### Q22
> [!INDICATION]
> Suivre le conseil de l'énoncé : exprimer $e_1$ (somme de $P_e$ et de la sortie du bloc moteur), puis $e_2$ (erreur de position, $Mes_j = \jmath = e_1/p$), puis $e_3 = Com$ (sommateur $K_P e_2 + K_D e_1$), et éliminer.

#### Solution

$$e_1 = P_e + \frac{e_3}{1+\tau_mp}$$

$$e_2 = -\frac{e_1}{p}$$

$$Com = e_3 = \Bigl(K_D - \frac{K_P}{p}\Bigr)e_1$$

$$\boxed{Stab(p) = \frac{Com(p)}{P_e(p)} = \frac{(K_Dp - K_P)(1+\tau_mp)}{\tau_mp^2 + (1-K_D)p + K_P}}$$

### Q23
> [!INDICATION]
> Échelon unitaire $P_e = 1/p$ : appliquer le théorème de la valeur finale à $Com(p) = Stab(p)/p$, c'est-à-dire évaluer $Stab(0)$.

#### Solution

$$\lim_{t\to\infty}com(t) = Stab(0) = \frac{-K_P}{K_P} = \boxed{-1}$$

La commande se stabilise à une valeur constante non nulle (rôle de l'intégrateur $1/p$ dans la chaîne).

### Q24
> [!INDICATION]
> $Pert(p) = \jmath(p)/P_e(p)$ avec $\jmath = e_1/p$ et l'expression de $e_1$ trouvée en Q22.

#### Solution

$$\boxed{Pert(p) = \frac{\jmath(p)}{P_e(p)} = \frac{1+\tau_mp}{\tau_mp^2 + (1-K_D)p + K_P}}$$

### Q25
> [!INDICATION]
> Valeur finale de $\jmath$ pour un échelon de perturbation : $Pert(0)$. Comparer à l'exigence 1.13 (±0,1°) et interpréter.

#### Solution

$$\lim_{t\to\infty}\jmath(t) = Pert(0) = \frac{1}{K_P} = 0{,}1\ \text{rad} \approx 5{,}7°$$

Erreur statique de 5,7° ≫ 0,1° : **l'exigence 1.13 n'est pas satisfaite** ($K_P \geq 573\ \text{s}^{-1}$ serait nécessaire). L'intégrateur porte sur la position, mais la perturbation attaque en aval du correcteur : d'où une erreur statique non nulle.

### Q26
> [!INDICATION]
> Analyser le gain de $Pert(j\omega)$ en fréquence (basse fréquence : $1/K_P$ ; haute fréquence : décroissance). Lire l'amplitude du tracé sinusoïdal et comparer à ±0,1°.

> [!INDICATION]
> Propositions : augmenter $K_P$, ajouter une action intégrale (erreur statique nulle), jouer sur $K_D$, ou commande par feedforward.

#### Solution

$|Pert(j\omega)| \to 1/K_P = 0{,}1$ rad $\approx 5{,}7°$ en basse fréquence, puis décroît : le balancement dépasse largement ±0,1° → **non conforme à 1.13**. Propositions : $K_P$ ↑, correcteur PI (annule l'erreur statique), $K_D$ ↑ pour l'amortissement, ou rejet par feedforward. Limite : amplitude exacte sur le tracé du DR (image non OCRisée) — voir revue.

## Partie IV — Étude des performances dynamiques en phase de suivi

Dernière partie : stratégie d'isolement pour les trois couples moteurs (Q27), opérateur d'inertie du support (Q28), condition de réglage du centre de gravité (Q29), puis calcul du couple de tangage en travelling rotationné (Q30).

**Rappels de cours.** TMD en un point A d'un solide S : $\delta(A,S/0) = \sum M(A, ext\to S)$. Si A appartient à S : $\sigma(A,S/0) = I(A,S)\vec\omega(S/0)$ et $\delta = I\dot{\vec\omega} + \vec\omega\wedge(I\vec\omega)$. Un pivot d'axe $\vec{u}$ ne transmet pas de moment selon $\vec{u}$ : projeter le TMD sur $\vec{u}$ isole le couple moteur de cet axe. Plan de symétrie massique $(O,\vec{x},\vec{z})$ : produits d'inertie $F = \int xy\,dm$ et $D = \int yz\,dm$ nuls. Barycentre : $\sum m_i\overrightarrow{OG_i} = M\overrightarrow{OG}$.

### Q27
> [!INDICATION]
> Pour chaque couple moteur $C_{Mij}$, isoler le sous-ensemble allant du solide portant le moteur jusqu'à la caméra, et projeter le TMD sur l'axe du pivot considéré.

> [!INDICATION]
> Justifier chaque projection : un pivot ne transmet pas de moment selon son axe ; les couples des autres axes sont orthogonaux à l'axe choisi (ils ne se projettent pas).

#### Solution

| Couple | Ensemble isolé | Théorème | Projection |
|---|---|---|---|
| $C_{M12}$ | {2, 3, 4, caméra} | TMD en O | selon $\vec{Z_1}$ (lacet) |
| $C_{M23}$ | {3, 4, caméra} | TMD en O (ou O') | selon $\vec{X_2}=\vec{X_3}$ (roulis) |
| $C_{M34}$ | {4, caméra} | TMD en O' | selon $\vec{Y_3}=\vec{Y_4}$ (tangage) |

Justifications : pour $C_{M34}$, isoler {4, caméra} élimine la liaison 2-3 ; $C_{M23}\perp\vec{Y_4}$ ne se projette pas. Pour $C_{M23}$, $C_{M34}\perp\vec{X_2}$. Pour $C_{M12}$, toute la nacelle est isolée : $C_{M23}$, $C_{M34}$ sont intérieurs. Dissipations : $C_{Mij} - \rho_i\dot\alpha_i$ selon chaque axe.

### Q28
> [!INDICATION]
> Le solide (4) admet le plan de symétrie massique $(O',\vec{X_4},\vec{Z_4})$ : quels produits d'inertie sont nuls ? Quelle forme reste-t-il pour $I(O',4)$ dans $B_4$ ?

#### Solution

$F_4 = \int xy\,dm = 0$ et $D_4 = \int yz\,dm = 0$ (intégrandes impaires en $y$) ; seul $E_4 = \int xz\,dm$ subsiste :

$$\boxed{I(O',4) = \begin{pmatrix} A_4 & 0 & -E_4 \\ 0 & B_4 & 0 \\ -E_4 & 0 & C_4 \end{pmatrix}_{(B_4)}}$$

### Q29
> [!INDICATION]
> Écrire la définition barycentrique de $G_{4c}$ pour {4, caméra} et projeter sur $\vec{X_4}$ : quelles données du document D6 entrent en jeu ($a_4$, $x_c$, $a_c$) ?

> [!INDICATION]
> Interpréter le résultat : à quoi sert le réglage de la position de la caméra (exigence 1.3) ? Calcul numérique de $x_c$.

#### Solution

$$m_4(\overrightarrow{O'G_4}\cdot\vec{X_4}) + m_c(\overrightarrow{O'G_c}\cdot\vec{X_4}) = 0 \iff -m_4a_4 + m_c(x_c + a_c) = 0$$

Le réglage (exigence 1.3) place la caméra pour que $G_{4c}$ appartienne au plan $(O',\vec{Y_4},\vec{Z_4})$ :

$$\boxed{x_c = \frac{m_4a_4}{m_c} - a_c = \frac{350\times24}{1000} - 16 = -7{,}6\ \text{mm}}$$

### Q30
> [!INDICATION]
> Isoler S = {4, caméra}, appliquer le TMD en O' (point de S) projeté sur $\vec{Y_4}$. Côté inertiel : $\vec\omega(S/0) = \omega_z(1/0)\vec{Z_0}$ (attitude constante) ; calculer $I(O',S)\dot{\vec\omega} + \vec\omega\wedge I\vec\omega$ projeté sur $\vec{Y_4}$.

> [!INDICATION]
> Côté efforts : seul le couple $C_{M34}$ (liaison 3-4 selon $\vec{Y_4}$) et le poids (avec $\overrightarrow{O'G_{4c}}\cdot\vec{X_4} = 0$) ; exprimer $[\vec{Z_0}]_{B_4} = (-\sin\varphi, 0, \cos\varphi)$ (roulis nul).

> [!INDICATION]
> Conclure sur l'exigence 1.11 (couple moteur ≥ 16 N·cm) : comparer le max de $|C_{M34}|$ sur la courbe du DR à 0,16 N·m.

#### Solution

TMD en O' sur $\vec{Y_4}$ :

$$\delta(O',S/0)\cdot\vec{Y_4} = \dot\omega_z(1/0)(F_{4c}\sin\varphi - D_{4c}\cos\varphi) + \omega_z(1/0)^2\bigl[(C_{4c}-A_{4c})\sin\varphi\cos\varphi - E_{4c}\cos2\varphi\bigr]$$

$$\boxed{C_{M34} = \dot\omega_z(1/0)(F_{4c}\sin\varphi - D_{4c}\cos\varphi) + \omega_z(1/0)^2[(C_{4c}-A_{4c})\sin\varphi\cos\varphi - E_{4c}\cos2\varphi] - Mg(\overrightarrow{O'G_{4c}}\cdot\vec{Z_4})\sin\varphi}$$

avec $M = m_4+m_c$ et $\overrightarrow{O'G_{4c}}\cdot\vec{Z_4} = (-m_4c_4 + m_c(z_c+c_c))/(m_4+m_c)$. En statique : $C_{M34} = -Mg(\overrightarrow{O'G_{4c}}\cdot\vec{Z_4})\sin\varphi$. Exigence 1.11 validée si $\max|C_{M34}|$ (courbe du DR pour $\dot\omega_z(1/0) = 0{,}5\ \text{rad/s}^2$) ≤ 16 N·cm. Limite : courbe et valeurs de $z_c$, matrice d'inertie sur images non OCRisées — voir revue.

> [!METHODE]
> En rotation d'ensemble autour de la verticale, le couple d'un axe horizontal comporte un terme gyroscopique en $\omega_z^2\sin\varphi\cos\varphi$ (produits d'inertie) et un terme de pesanteur en $\sin\varphi$ — le réglage $G_{4c}\cdot\vec{X_4}=0$ simplifie mais n'annule pas le terme de poids selon $\vec{Z_4}$.

## Bilan

- **Partie I** : maintien d'attitude verticale → cardan/rotule en O ; équilibre stable = centre de gravité sous O ($m_{cp}L_{cp} > m_cL_c$) ; TEP → $Q_1\ddot\jmath+Q_2\dot\jmath+Q_3\jmath = 0$, $\omega_0^2 = Q_3/Q_1$ ; réglage lu sur abaque d'isovaleurs ($\omega_0 \geq 4{,}7/3$ rad/s pour $\zeta=1$, $t_{5\%}<3$ s).
- **Partie II** : $P_{B_1\leftarrow B_4} = R_z(\psi)R_x(\theta)R_y(\varphi)$ ; pesanteur mesurée : $a_X = g\cos\theta\sin\varphi$, $a_Y = -g\sin\theta$, $a_Z = -g\cos\theta\cos\varphi$ (2 équations indépendantes, lacet inobservable) ; magnétomètre lève l'indétermination (1 équation sur $\psi$) ; gyromètre : Y colinéaire au tangage, $\omega_x = \dot\theta\cos\varphi - \dot\psi\cos\theta\sin\varphi$, $\omega_y = \dot\varphi + \dot\psi\sin\theta$, $\omega_z = \dot\theta\sin\varphi + \dot\psi\cos\theta\cos\varphi$.
- **Partie III** : $FTBO = (K_P-K_Dp)/(p(1+\tau_mp))$, $FTBF = K_PA_i/(\tau_mp^2+(1-K_D)p+K_P)$ ; Hurwitz → $K_D<1$ ; $K_D=0{,}5$ → $\zeta\approx0{,}18$, dépassement ≈ 57 %, corrigé par le filtre passe-bas (1.12) ; modèle perturbé : $Stab(0) = -1$, $Pert(0) = 1/K_P = 5{,}7°$ → 1.13 non satisfaite (propositions : $K_P$↑, PI).
- **Partie IV** : TMD projeté sur l'axe de chaque pivot (isolement du sous-ensemble aval) ; $I(O',4)$ à $F=D=0$ par symétrie ; réglage $x_c = -7{,}6$ mm ; $C_{M34}$ = termes en $\dot\omega_z$, $\omega_z^2$ (gyroscopique) et pesanteur $-Mg(\overrightarrow{O'G_{4c}}\cdot\vec{Z_4})\sin\varphi$ ; validation de 1.11 par comparaison de $\max|C_{M34}|$ à 16 N·cm.
- **Méthodes à retenir** : composition des torseurs, TEP pour un ddl, TMS/TMD projetés sur un axe de pivot, changement de base $P^T$, Hurwitz, valeur finale, symétrie massique. **Limites** : figures/abaques/tracés non OCRisés → méthodes données, rien d'inventé (voir revue).

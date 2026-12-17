# CCINP PSI — Sciences industrielles 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/87d8e13c0a91b5ca2aa74a2beb0e35a0cbdf5564#diff-7e810da7934986b8c7b8a88933f81e548e7b1c2150eb67287f2ed845600f3953) |

## Présentation du sujet

Épreuve de Sciences industrielles de l'ingénieur du concours CCINP, filière PSI, session 2019 (PSISI08, jeudi 2 mai, 14 h – 18 h, 4 h, calculatrices autorisées). Le sujet comporte 20 pages (16 pages d'énoncé et 4 pages de documents réponse à rendre obligatoirement) et porte sur la **mise en œuvre du roulis sur un simulateur de moto** à plateforme mobile (simulateur Ifsttar à trois degrés de liberté : roulis, tangage, lacet).

Quatre parties, **32 questions** :

- **Partie I — Étude du roulis en situation réelle** (Q1–Q6) : moto modélisée par une masse ponctuelle M = 280 kg en virage circulaire stabilisé de rayon ρ ; cinématique, TRD, TMD, angle de roulis, vitesse maximale avant glissement ;
- **Partie II — Étude du roulis sur simulateur** (Q7–Q10) : seuils de perception du mouvement et de la chute (figures 6 et 7), compromis roulis physique / roulis visuel (figure 9), débattement angulaire minimal du simulateur ;
- **Partie III — Mise en œuvre du roulis sur simulateur** (Q11–Q17) : architecture (deux vérins, glissière, liaison de symétrie), degré d'hyperstatisme, modèle plan (figure 12, R = 0,3 m), relation allongement/angle de roulis, linéarisation, choix des vérins (tableau 2) ;
- **Partie IV — Pilotage des vérins de roulis** (Q18–Q31) : chaîne d'énergie, théorème de l'énergie cinétique, fonctions de transfert H1 et H2, identification (Kt = 0,69 N·m/A, pas de vis p = 3 mm, codeur 256 fentes à 2 voies), gains du codeur et de l'adaptateur, correcteur proportionnel puis à avance de phase, validation sur le DR5 ;
- **Conclusion** (Q32).

**Lectures graphiques** : plusieurs réponses reposent sur la lecture des figures 6, 7, 9, 15 et des documents réponse DR4 et DR5 ; les valeurs lues sont données à la précision du tracé. Exigences de la figure 4 utilisées : amplitude de roulis de ± 20° (Id « 1.3.2.1 ») et vitesse de roulis maximale de 25°/s (Id « 1.3.2.2 »).

## Partie I — Étude du roulis en situation réelle

### Q1
#### Solution
Le point G décrit un cercle de centre O et de rayon ρ constant dans le plan horizontal : $\overrightarrow{OG} = \rho\,\vec{e_r}$ avec $\theta = (\vec{e_x},\vec{e_r})$. La dérivée dans le repère galiléen R0 donne :

$$\vec{V}(G/R_0) = \frac{d}{dt}\bigg|_{R_0}\left(\rho\,\vec{e_r}\right) = \rho\,\dot{\theta}(t)\,\vec{e_\theta}$$

$$\boxed{\vec{V}(G/R_0) = \rho\,\dot{\theta}(t)\,\vec{e_\theta} = V\,\vec{e_\theta}}$$

avec $V = \rho\dot{\theta}$.

### Q2
#### Solution
En dérivant dans R0 ($\frac{d\vec{e_r}}{dt}\big|_{R_0} = \dot{\theta}\,\vec{e_\theta}$ et $\frac{d\vec{e_\theta}}{dt}\big|_{R_0} = -\dot{\theta}\,\vec{e_r}$) :

$$\vec{\Gamma}(G/R_0) = \rho\,\ddot{\theta}\,\vec{e_\theta} - \rho\,\dot{\theta}^2\,\vec{e_r}$$

La vitesse V = ρθ̇ étant supposée constante, θ̈ = 0, d'où :

$$\boxed{\vec{\Gamma}(G/R_0) = -\rho\,\dot{\theta}^2\,\vec{e_r} = -\frac{V^2}{\rho}\,\vec{e_r}}$$

Accélération centripète, dirigée vers le centre du virage.

### Q3
#### Solution
Les actions de contact en I et J (liaisons sphère/plan de normale $\vec{e_z}$) sont des forces appliquées en I et J. Au point H, avec $\overrightarrow{HI} = -L_1\vec{e_\theta}$ et $\overrightarrow{HJ} = L_2\vec{e_\theta}$ (H sur la droite de contact IJ, dirigée selon $\vec{e_\theta}$) :

$$\vec{M}(H, sol\to\Sigma) = \overrightarrow{HI}\wedge\vec{R}_I + \overrightarrow{HJ}\wedge\vec{R}_J$$

Les deux bras de levier sont colinéaires à $\vec{e_\theta}$, donc le moment résultant est orthogonal à $\vec{e_\theta}$ :

$$\boxed{\{\mathcal{T}_{sol\to\Sigma}\}_{H} = \begin{Bmatrix} \vec{R}(sol\to\Sigma) \\ \vec{M}(H, sol\to\Sigma) \end{Bmatrix}_{H}}$$

$$\vec{M}(H, sol\to\Sigma)\cdot\vec{e_\theta} = 0$$

### Q4
#### Solution
Appliquons le théorème du moment dynamique en H dans R0. Comme H se déplace parallèlement à $\vec{e_\theta}$, sa vitesse est colinéaire à $\vec{V}(G/R_0)$ et le terme correctif $\vec{V}(H/R_0)\wedge M\vec{V}(G/R_0)$ est nul. Le moment cinétique en H vaut (Σ assimilé à une masse ponctuelle en G) :

$$\vec{\sigma}(H/R_0) = \overrightarrow{HG}\wedge M\vec{V}(G/R_0) = Z_G\,\vec{z_1}\wedge M V\,\vec{e_\theta}$$

Avec $\vec{z_1} = \sin\phi\,\vec{e_r} + \cos\phi\,\vec{e_z}$ et ϕ constant :

$$\frac{d\vec{\sigma}(H/R_0)}{dt}\bigg|_{R_0} = Z_G M\,\vec{z_1}\wedge\vec{\Gamma}(G/R_0) = -\frac{Z_G M V^2}{\rho}\cos\phi\,\vec{e_\theta}$$

En projection sur $\vec{e_\theta}$, le moment du sol en H est nul (Q3) et celui du poids vaut $\left[\overrightarrow{HG}\wedge(-Mg\vec{e_z})\right]\cdot\vec{e_\theta} = +MgZ_G\sin\phi$, car $\vec{e_r}\wedge\vec{e_z} = -\vec{e_\theta}$. Le TMD donne :

$$-\frac{Z_G M V^2}{\rho}\cos\phi = MgZ_G\sin\phi$$

$$\boxed{\tan\phi = -\frac{V^2}{\rho g}}$$

Le signe moins vient du paramétrage : ϕ > 0 incline G vers $+\vec{e_r}$, c'est-à-dire vers l'extérieur du virage (figure 5c), alors que la moto penche vers le centre O : $\phi = -\arctan\frac{V^2}{\rho g}$.

**Conclusion** : lorsque la moto décrit une trajectoire circulaire, un angle de roulis non nul est nécessaire pour équilibrer le moment du poids ; la moto s'incline vers l'intérieur du virage.

### Q5
#### Solution
Théorème de la résultante dynamique appliqué à Σ : $\vec{R}(sol\to\Sigma) + \vec{P} = M\vec{\Gamma}(G/R_0)$, avec $\vec{P} = -Mg\vec{e_z}$ et $\vec{\Gamma} = -\frac{V^2}{\rho}\vec{e_r}$ :

$$\boxed{\vec{R}(sol\to\Sigma) = -\frac{M V^2}{\rho}\,\vec{e_r} + Mg\,\vec{e_z}}$$

Dans la base B = $(\vec{e_r},\vec{e_\theta},\vec{e_z})$ : composante $-MV^2/\rho$ selon $\vec{e_r}$, composante nulle selon $\vec{e_\theta}$, composante $+Mg$ selon $\vec{e_z}$.

### Q6
#### Solution
Les roues glissent lorsque la composante tangentielle (dans le plan de la route) de l'action du sol dépasse f fois sa composante normale (loi de Coulomb à la limite d'adhérence) : $\frac{MV^2}{\rho} \leq f\,Mg$. D'où :

$$\boxed{V_{max} = \sqrt{f\,\rho\,g}}$$

$$|\tan\phi_{max}| = \frac{V_{max}^2}{\rho g} = f$$

$$\boxed{|\phi_{max}| = \arctan f}$$

Application numérique (f = 0,8 ; ρ = 25 m ; g = 9,81 m/s²) :

$$V_{max} = \sqrt{0{,}8\times 25\times 9{,}81} = \sqrt{196{,}2} \approx 14{,}0\ \text{m/s}$$

$$\boxed{V_{max} \approx 14{,}0\ \text{m/s} \approx 50{,}4\ \text{km/h}}$$

$$\boxed{|\phi_{max}| = \arctan(0{,}8) \approx 38{,}7°}$$

## Partie II — Étude du roulis sur simulateur

### Q7
#### Solution
Trois comportements ont été observés : 40 % des motards « transition positive » (perception de la chute d'autant plus forte que la vitesse de roulis augmente), 40 % « transition négative » (d'autant plus forte que la vitesse diminue), et 20 % ne perçoivent aucune chute quelle que soit la vitesse. Pour une vitesse de roulis v, la fraction des motards qui détectent la chute est :

$$f(v) = 0{,}4\,p_+(v) + 0{,}4\,p_-(v)$$

où $p_+(v)$ et $p_-(v)$ sont les pourcentages lus sur les deux courbes de la figure 6 (la catégorie à 20 % ne contribue pas). Lectures :

| v (°/s) | $p_-$ (transition négative) | $p_+$ (transition positive) | f(v) |
|---|---|---|---|
| 5 | ≈ 50 % | ≈ 3 % | ≈ 21 % |
| 8 | ≈ 30 % | ≈ 8 % | ≈ 15 % |
| 12 | ≈ 18 % | ≈ 27 % | ≈ 18 % |

En dessous de 5°/s, la courbe « négative » remonte vite (61 % à 4°/s) ; au-dessus de 12°/s, c'est la courbe « positive » qui monte (50 % à 16°/s). Entre les deux, $p_+ + p_-$ reste inférieur ou égal à 50 % environ, donc :

$$\boxed{f(v) \lesssim 0{,}4\times 50\ \% = 20\ \% \ \text{sur } [5;12]\ °\text{/s}}$$

(environ 20 % aux bornes, à la précision de lecture, et 15 % vers 8°/s).

### Q8
#### Solution
Sur la figure 7, le temps de réponse décroît quand la vitesse de roulis augmente : il vaut environ 0,6 s à 8°/s et 0,4 s à 12°/s, soit 0,5 s vers 10°/s. La contrainte $t_r \leq 0{,}5$ s impose donc $v \geq 10$ °/s et l'intervalle de Q7 se réduit à :

$$\boxed{[10\ ;\ 12]\ °\text{/s}}$$

Sur cet intervalle, la courbe « angle au temps de réponse » (échelle de droite) donne le déplacement angulaire à l'instant de la détection :

$$\boxed{\text{de } \approx 5{,}8° \text{ (à 10°/s) à } \approx 6{,}6° \text{ (à 12°/s), soit environ 6°}}$$

### Q9
#### Solution
Sur la figure 9, pour chaque inclinaison théorique (10°, 20°, 30°) et chaque rayon de courbure (150, 200, 300 m), on lit l'amplitude du roulis visuel (haut de la barre) et celle du roulis physique (bas de la barre) :

| Inclinaison théorique | 10° | 10° | 10° | 20° | 20° | 20° | 30° | 30° | 30° |
|---|---|---|---|---|---|---|---|---|---|
| Rayon (m) | 150 | 200 | 300 | 150 | 200 | 300 | 150 | 200 | 300 |
| Visuel (°) | 5,9 | 4,4 | 7,1 | 9,4 | 9,6 | 11,4 | 13 | 14 | 18 |
| Physique (°) | 5,5 | 5,9 | 6,9 | 9,2 | 8,9 | 9,3 | 10,2 | 11 | 11,5 |
| Visuel / physique | 1,07 | 0,75 | 1,03 | 1,02 | 1,08 | 1,23 | 1,27 | 1,27 | 1,57 |

Le rapport va de 0,75 à 1,57, pour une moyenne de 1,14 (rapport des sommes : 92,8 / 78,4 ≈ 1,18). On propose donc un gain constant de l'ordre de 1, par exemple :

$$\boxed{g = \frac{\text{amplitude du roulis visuel}}{\text{amplitude du roulis physique}} \approx 1{,}2}$$

(un gain de 1, plus simple, convient aussi ; l'exemple de la figure 8, 15° visuel pour 10° physique, soit 1,5, est dans la plage observée).

### Q10
#### Solution
Le roulis global est la somme du roulis physique et du roulis visuel : $\phi_{global} = \phi_{physique} + g\,\phi_{physique} = (1+g)\phi_{physique}$. Avec un roulis global maximal de 40° :

$$\Delta\phi_{sim} = \frac{40°}{1+g} \approx \frac{40°}{2{,}2}$$

$$\boxed{\Delta\phi_{sim} \approx 18{,}2° \ \text{(débattement angulaire minimal du simulateur ; 20° avec } g = 1\text{)}}$$

**Compatibilité avec la figure 4** : l'exigence Id = « 1.3.2.1 » impose une amplitude de mouvement de ± 20° en roulis. Le débattement nécessaire (18° à 20° selon le gain retenu) ne dépasse pas ces 20° : le débattement prévu au cahier des charges est compatible, sans marge si l'on prend un gain de 1.

## Partie III — Mise en œuvre du roulis sur simulateur

### Q11
#### Solution
Le tableau DR1 se complète ainsi (les axes sont ceux de la figure 11 : axe 1 vertical = lacet, axe 2 = axe longitudinal $\vec{x_1}$ de la moto = roulis, axe 3 = axe transversal = tangage) :

| Mouvement | axe | vérin (2a 3a) | vérin (2b 3b) | chariot mobile (4) |
|---|---|---|---|---|
| Lacet | 1 | X | X | − (donné) |
| Tangage | 3 | − | − | X |
| Roulis | 2 | − | + | X |

Justification : le lacet (rotation autour de l'axe vertical 1) est produit par la translation du chariot le long de la glissière arrière ; le tangage (rotation autour de l'axe transversal 3, qui passe par la liaison sphérique arrière) par un déplacement identique des deux vérins ; le roulis (rotation autour de l'axe longitudinal 2) par des déplacements opposés. Signes : pour un roulis direct autour de $\vec{x_{1,r}}$ ($\phi_S > 0$, figure 12), le point $A_b$ ($\overrightarrow{OA_b} = R\,\vec{y_1}$) monte et $A_a$ descend, donc la tige du vérin b sort (+) et celle du vérin a rentre (−). Pour un tangage direct autour de $\vec{y_0}$ (convention cohérente avec la ligne « Lacet » déjà remplie), l'avant de la plateforme descend, donc les deux tiges rentrent (−) ; si la flèche de l'axe 3 est lue dans l'autre sens, ces deux signes s'inversent ensemble.

### Q12
#### Solution
Degré d'hyperstatisme : on applique la formule

$$h = \sum_i u_i - 6(n-1) + m_u$$

avec n = nombre de solides (bâti compris), $u_i$ = nombre d'inconnues statiques de la liaison i, et $m_u$ = mobilité utile. Ici n = 10 solides (0, 1, 2a, 2b, 3a, 3b, 4, 5a, 5b, 6) et $m_u = 3$ (roulis, tangage, lacet). Inventaire des liaisons (figures 10 et 11) :

| Liaison | Type | $u_i$ |
|---|---|---|
| 0–4 (chariot sur le bâti) | glissière | 5 |
| 4–1 (chariot–plateforme) | sphérique | 3 |
| 1–3a et 1–3b (plateforme–tiges) | 2 sphériques | 3 chacune |
| 3a–2a et 3b–2b (tige–corps de vérin) | 2 glissières | 5 chacune |
| 2a–5a et 2b–5b (corps de vérin–pivots mobiles) | 2 pivots | 5 chacune |
| 5a–0 et 5b–0 (pivots mobiles sur le rail) | 2 glissières | 5 chacune |
| 6–0 | pivot | 5 |
| 5a–6 et 5b–6 (liaison de symétrie) | 2 linéaires rectilignes | 2 chacune |

$$\sum_i u_i = 5 + 3 + 2\times3 + 2\times5 + 2\times5 + 2\times5 + 5 + 2\times2 = 53$$

$$h = 53 - 6\times(10-1) + 3 = 53 - 54 + 3$$

$$\boxed{h = 2}$$

### Q13
#### Solution
L'hyperstatisme provient du dispositif « liaison de symétrie » (pièces 5a, 5b, 6) : chaque liaison linéaire rectiligne 5a–6 et 5b–6 transmet une force normale et un moment, alors que ce moment est déjà repris par les guidages (5a et 5b en glissière sur le bâti, 6 en pivot sur le bâti). Sur le DR2, on remplace donc ces deux liaisons par deux **liaisons sphère-plan (ponctuelles)** de même normale (une inconnue statique chacune au lieu de deux) :

$$h = (53-2) - 54 + 3 = 0$$

$$\boxed{h = 0\ \text{: le modèle modifié est isostatique, avec les mêmes pièces et la même mobilité}}$$

Chaque contact ponctuel garde la seule contrainte utile : il lie la translation de 5a (ou 5b) à la rotation de 6, ce qui impose toujours le déplacement symétrique des deux pivots mobiles.

### Q14
#### Solution
Dans le modèle plan de la figure 12, la plateforme (1) tourne autour de O d'un angle $\phi_S$ par rapport au bâti. Le vérin b reste parallèle à $\vec{z_r}$ (son pied coulisse sur le bâti suivant $\vec{y_{0,r}}$) et sa tige est articulée en $A_b$, avec $\overrightarrow{OA_b} = R\,\vec{y_1}$ et $\vec{y_1} = \cos\phi_S\,\vec{y_{0,r}} + \sin\phi_S\,\vec{z_r}$. La longueur du vérin vaut L pour $\phi_S = 0$ et $L + z(t)$ sinon : l'allongement est la cote de $A_b$ suivant $\vec{z_r}$,

$$z(t) = \overrightarrow{OA_b}\cdot\vec{z_r}$$

$$\boxed{z(t) = R\sin\phi_S(t)}$$

(pour le vérin a, $\overrightarrow{OA_a} = -R\,\vec{y_1}$ : allongement opposé). L'exigence Id = « 1.3.2.1 » demande une amplitude de ± 20° ; la course nécessaire est :

$$\Delta Z = z(20°) - z(-20°) = 2R\sin 20° = 2\times0{,}3\times0{,}342$$

$$\boxed{\Delta Z \approx 0{,}205\ \text{m} = 205\ \text{mm}}$$

### Q15
#### Solution
Pour les petits angles, $\sin\phi_S \approx \phi_S$ (en radians) :

$$\boxed{z(t) \approx R\,\phi_S(t)}$$

L'erreur relative est la plus grande à l'amplitude maximale $\phi_S = 20° = 0{,}3491$ rad, où $\sin 20° = 0{,}3420$ :

$$\left|\frac{z_{exact} - z_{approche}}{z_{exact}}\right| = \frac{|\sin\phi_S - \phi_S|}{\sin\phi_S} = \frac{0{,}3491 - 0{,}3420}{0{,}3420}$$

$$\boxed{\left|\frac{z_{exact} - z_{approche}}{z_{exact}}\right| \approx 2{,}1\ \%}$$

L'erreur reste faible sur tout le débattement : le modèle linéaire est acceptable.

### Q16
#### Solution
En dérivant la relation linéarisée :

$$\boxed{\dot{z}(t) = R\,\dot{\phi_S}(t)}$$

L'exigence Id = « 1.3.2.2 » fixe la vitesse de roulis maximale à 25°/s, soit $25\times\frac{\pi}{180} = 0{,}436$ rad/s :

$$\dot{z}_{max} = 0{,}3\times0{,}436$$

$$\boxed{\dot{z}_{max} \approx 0{,}13\ \text{m/s} = 131\ \text{mm/s}}$$

### Q17
#### Solution
Il faut une course au moins égale à ΔZ ≈ 205 mm (Q14) et une vitesse maximale au moins égale à 131 mm/s (Q16). Dans le tableau 2 :

- course : seuls les vérins 5 et 6 (250 mm) conviennent, les courses de 75 mm et 150 mm sont insuffisantes ;
- vitesse : 210 mm/s (pas de 2,5 mm) comme 420 mm/s (pas de 5 mm) dépassent 131 mm/s.

$$\boxed{\text{Vérin 5 (course 250 mm, vitesse maxi 210 mm/s) ; le vérin 6 convient aussi}}$$

À performances suffisantes, le vérin 5 est préférable : son pas plus petit donne, pour le même couple moteur, un effort axial plus grand et une meilleure résolution en position.

## Partie IV — Pilotage des vérins de roulis

### Q18
#### Solution
La chaîne d'énergie du DR3 se complète à partir de la figure 13 :

| Case à compléter du DR3 | Réponse |
|---|---|
| Fonction du bloc entre « Position angulaire du moteur » et « Information position » | ACQUÉRIR |
| Composant de ce bloc | Codeur optique (incrémental) |
| Fonction du bloc « Variateur de vitesse » | DISTRIBUER (moduler l'énergie) |
| Composant du bloc CONVERTIR | Moteur du vérin avant |
| Fonction du bloc « Dispositif vis-écrou » | TRANSMETTRE (adapter) |
| Flux entre variateur et moteur | énergie électrique modulée (tension, courant i) |
| Flux entre moteur et vis-écrou | énergie mécanique de rotation ($C_m$, $\omega_m$) |
| Flux entre vis-écrou et plateforme | énergie mécanique de translation (effort, vitesse $\dot{z}$) |

Le reste est donné : ALIMENTER (transformateur, 220 V alternatif vers 24 V continu), TRAITER et COMMUNIQUER (carte E/S), AGIR (plateforme).

### Q19
#### Solution
Énergie cinétique de l'ensemble des solides en mouvement (translation des tiges négligée, centre de gravité sur l'axe de roulis donc sans énergie de translation, liaisons parfaites) :

$$T = \frac{1}{2}J_V\omega_{ma}^2 + \frac{1}{2}J_V\omega_{mb}^2 + \frac{1}{2}J_1\dot{\phi_S}^2 = \frac{1}{2}\left(2J_V + J_1K_R^2\right)\omega_m^2$$

avec $\omega_{mb} = -\omega_{ma} = \omega_m$ et $\dot{\phi_S} = K_R\omega_m$. Puissances : couples moteurs et résistants, $(C_{ma}+C_{ra})\,\omega_{ma} + (C_{mb}+C_{rb})\,\omega_{mb} = \left[(C_{mb}+C_{rb}) - (C_{ma}+C_{ra})\right]\omega_m$ ; frottement visqueux, $-f_v\omega_{ma}^2 - f_v\omega_{mb}^2 = -2f_v\omega_m^2$. Le TEC ($dT/dt = \sum P$) donne, après division par $\omega_m$ :

$$\boxed{\left(2J_V + J_1K_R^2\right)\dot{\omega}_m + 2f_v\,\omega_m = (C_{mb} + C_{rb}) - (C_{ma} + C_{ra})}$$

(les couples résistants étant comptés algébriquement, conformément au modèle du vérin seul donné dans l'énoncé : $J_{eq}\dot{\omega}_m + f_v\omega_m = C_m + C_r$ ; la pesanteur a une puissance nulle puisque G appartient à l'axe de roulis).

### Q20
#### Solution
À partir du modèle du vérin seul, par transformée de Laplace (conditions initiales nulles) : $J_{eq}\,p\,\Omega_m(p) + f_v\,\Omega_m(p) = C_m(p) + C_r(p)$ et $\theta_m(p) = \Omega_m(p)/p$. Sur le schéma bloc de la figure 14, $H_1$ a pour entrée la somme $C_m + C_r$, d'où :

$$\boxed{H_1(p) = \frac{\Omega_m(p)}{C_m(p) + C_r(p)} = \frac{1}{J_{eq}p + f_v}}$$

$$\boxed{H_2(p) = \frac{\theta_m(p)}{\Omega_m(p)} = \frac{1}{p}}$$

### Q21
#### Solution
En régime stabilisé ($\dot{\omega}_m = 0$) : $f_v\omega_m = K_t\,i + C_r$, soit

$$\omega_m = \frac{K_t}{f_v}\,i + \frac{C_r}{f_v}$$

Les relevés de la figure 15 ($\omega_m$ en fonction de i) s'alignent donc sur une droite de pente $K_t/f_v$ qui coupe l'axe des abscisses en $i_0 = -C_r/K_t$. Points lus : (1,4 A ; 12 rad/s), (2,1 A ; 50 rad/s), (3,6 A ; 123 rad/s).

$$\frac{K_t}{f_v} \approx \frac{123 - 12}{3{,}6 - 1{,}4} \approx 50\ \text{rad/s par ampère}$$

$$\boxed{f_v \approx \frac{0{,}69}{50} \approx 0{,}014\ \text{N·m·s/rad}}$$

$$i_0 \approx 1{,}4 - \frac{12}{50} \approx 1{,}16\ \text{A}$$

$$\boxed{C_r = -K_t\,i_0 \approx -0{,}8\ \text{N·m}}$$

Le moteur ne tourne que si le courant dépasse $i_0$ : c'est l'effet du couple résistant. L'ordre de grandeur est celui de la valeur $C_{r0} = -1$ N·m retenue ensuite par l'énoncé.

### Q22
#### Solution
Vis à billes à 1 filet de pas p = 3 mm : un tour de vis (2π rad) produit une translation de p, donc :

$$\boxed{K_{VE} = \frac{p}{2\pi} = \frac{3\times10^{-3}}{2\pi} \approx 4{,}77\times10^{-4}\ \text{m/rad}}$$

### Q23
#### Solution
Les deux voies A et B du codeur sont en quadrature (déphasées d'un quart de période) : le compteur Nmes change à chaque front (4 fronts par période). Le sens du comptage est donné par la garde (état de l'autre voie au moment du front) :

- vers « Incrémentation » : B↑ si A = 1, A↑ si B = 0, A↓ si B = 1, B↓ si A = 0, c'est-à-dire **A en avance sur B** : c'est la **mesure 2** de la figure 16 ;
- vers « Décrémentation » : A↑ si B = 1, A↓ si B = 0, B↑ si A = 0, B↓ si A = 1, c'est-à-dire **B en avance sur A** : c'est la **mesure 1**.

Chronogramme du DR4 (un front toutes les 0,0025 s ; A vaut 1 sur [0 ; 0,005], [0,01 ; 0,0175] et [0,0225 ; 0,0275] ; B vaut 1 sur [0,0025 ; 0,0075], [0,0125 ; 0,015] et [0,02 ; 0,025]) :

| Instant (s) | Front | Garde | Nmes après le front |
|---|---|---|---|
| 0 | état initial | A = 1, B = 0 | 0 |
| 0,0025 | B↑ | A = 1 | 1 |
| 0,005 | A↓ | B = 1 | 2 |
| 0,0075 | B↓ | A = 0 | 3 |
| 0,01 | A↑ | B = 0 | 4 |
| 0,0125 | B↑ | A = 1 | 5 |
| 0,015 | B↓ | A = 1 | 4 |
| 0,0175 | A↓ | B = 0 | 3 |
| 0,02 | B↑ | A = 0 | 2 |
| 0,0225 | A↑ | B = 1 | 1 |
| 0,025 | B↓ | A = 1 | 0 |
| 0,0275 | A↓ | B = 0 | −1 |

$$\boxed{N_{mes} = 0,\ 1,\ 2,\ 3,\ 4,\ 5,\ 4,\ 3,\ 2,\ 1,\ 0,\ -1}$$

Le sens de rotation s'inverse entre 0,0125 s et 0,015 s (la voie B change deux fois de suite) : le compteur monte jusqu'à 5 puis redescend.

### Q24
#### Solution
Le disque comporte 256 fentes ; avec 2 voies traitées en quadrature et le comptage des 4 fronts par période, on obtient 4 × 256 = 1024 impulsions par tour :

$$\boxed{K_{cap} = \frac{4\times256}{2\pi} = \frac{1024}{2\pi} \approx 163\ \text{impulsions/rad}}$$

### Q25
#### Solution
On a $N_{mes} = K_{cap}\,\theta_m$ et $z = K_{VE}\,\theta_m$, donc $N_{mes} = \frac{K_{cap}}{K_{VE}}z$. L'écart $\varepsilon_N = N_{cons} - N_{mes} = K_A z_c - \frac{K_{cap}}{K_{VE}}z$ est proportionnel à $z_c - z$ si et seulement si $K_A = \frac{K_{cap}}{K_{VE}}$ :

$$\boxed{K_A = \frac{K_{cap}}{K_{VE}} = \frac{1024/(2\pi)}{3\times10^{-3}/(2\pi)} = \frac{1024}{3\times10^{-3}} \approx 3{,}41\times10^{5}\ \text{impulsions/m}}$$

### Q26
#### Solution
Avec C(p) = KP, la FTBO du schéma de la figure 17 vaut $K_P\times 100\times\frac{55\times10^{-3}}{p(1+0{,}017p)} = \frac{5{,}5K_P}{p(1+0{,}017p)}$. La FTBF et le transfert de perturbation donnent :

$$Z(p) = \frac{5{,}5K_P Z_c(p) + 0{,}055\,C_r(p)}{0{,}017p^2 + p + 5{,}5K_P}$$

soit, sous la forme canonique demandée $Z = \frac{K_1Z_c + K_2C_r}{1+\frac{2\xi}{\omega_0}p+\frac{p^2}{\omega_0^2}}$ :

$$\boxed{K_1 = 1}$$

$$\boxed{K_2 = \frac{0{,}055}{5{,}5K_P} = \frac{0{,}01}{K_P}\ \text{m/(N·m)}}$$

$$\boxed{\omega_0 = \sqrt{\frac{5{,}5K_P}{0{,}017}} = \sqrt{323{,}5K_P} \approx 18{,}0\sqrt{K_P}\ \text{rad/s}}$$

$$\boxed{\xi = \frac{\omega_0}{2\times5{,}5K_P} = \frac{1{,}635}{\sqrt{K_P}}}$$

### Q27
#### Solution
Un dépassement nul exige $\xi \geq 1$ :

$$\frac{1{,}635}{\sqrt{K_P}} \geq 1 \ \Rightarrow\ K_P \leq 1{,}635^2$$

$$\boxed{K_P \leq 2{,}67}$$

### Q28
#### Solution
Pour un second ordre, la bande passante à −6 dB vaut $f_B = \frac{\omega_B}{2\pi}$ avec, à amortissement critique ($\xi = 1$), $\omega_B = \omega_0$ (car $|H| = \frac{1}{1+u^2}$ avec $u = \omega/\omega_0$, et $|H| = 1/2$ donne $u = 1$) ; pour $\xi > 1$, $f_B$ est encore plus faible. La condition de Q27 donne au plus $\omega_0 = 18{,}0\times\sqrt{2{,}67} \approx 29{,}4$ rad/s, donc :

$$f_{B,-6dB} \leq \frac{29{,}4}{2\pi} \approx 4{,}7\ \text{Hz} < 15\ \text{Hz}$$

$$\boxed{\text{Non : la condition d'amortissement ne permet pas de satisfaire l'exigence de rapidité (15 Hz)}}$$

### Q29
#### Solution
L'intégrateur de la FTBO annule l'erreur de poursuite d'un échelon de position ; il reste l'erreur due au couple résistant constant $C_{r0} = -1$ N·m : $\varepsilon_\infty = -K_2 C_{r0} = \frac{0{,}01}{K_P}$ (en m). L'exigence $\varepsilon_\infty \leq 2$ mm = $2\times10^{-3}$ m donne :

$$\frac{0{,}01}{K_P} \leq 2\times10^{-3}$$

$$\boxed{K_P \geq 5}$$

### Q30
#### Solution
Avec $C(p) = K_{AP}\frac{1+\tau p}{1+a\tau p}$ et $\tau = 0{,}017$ s, la FTBO devient $\frac{5{,}5K_{AP}(1+\tau p)}{p(1+\tau p)(1+a\tau p)} = \frac{5{,}5K_{AP}}{p(1+a\tau p)}$ (le zéro du correcteur compense le pôle $1+\tau p$ de la FTBO). La FTBF vaut $\frac{1}{1+\frac{p}{5{,}5K_{AP}}+\frac{a\tau p^2}{5{,}5K_{AP}}}$, d'où $\omega_0^2 = \frac{5{,}5K_{AP}}{a\tau}$ et $\frac{2\xi}{\omega_0} = \frac{1}{5{,}5K_{AP}}$. Système le plus rapide sans dépassement : $\xi = 1$, soit $\omega_0 = 11K_{AP}$. Bande passante à −6 dB de 15 Hz avec $\xi = 1$ : $\omega_0 = 2\pi\times15 = 94{,}25$ rad/s. Donc :

$$K_{AP} = \frac{94{,}25}{11} \approx 8{,}57$$

$$a = \frac{5{,}5K_{AP}}{\omega_0^2\tau} = \frac{47{,}1}{8883\times0{,}017}$$

$$\boxed{K_{AP} \approx 8{,}6}$$

$$\boxed{a \approx 0{,}31}$$

### Q31
#### Solution
Sur le DR5 :

- **amortissement** : la réponse à l'échelon de 0,05 m est monotone, sans dépassement : exigence respectée ;
- **précision** : la valeur finale est voisine de 0,049 m, soit une erreur statique d'environ 1 mm, inférieure à 2 mm (valeur attendue : $0{,}01/K_{AP} \approx 1{,}2$ mm avec $C_{r0} = -1$ N·m) : exigence respectée ;
- **rapidité** : le gain en boucle fermée vaut −6 dB vers $\omega \approx 95$ rad/s (axe gradué en rad/s), soit environ 15 Hz : la bande passante [0 ; 15 Hz] est tout juste atteinte.

Les trois exigences du tableau 3 sont donc validées par le modèle.

**Non-linéarité à ajouter** : une **saturation** (vitesse du moteur, donc tension et courant délivrés par le variateur). Justification : la vitesse simulée de la tige atteint environ 1,75 m/s, alors que la vitesse maximale des vérins du catalogue est de 0,21 m/s (0,42 m/s avec le pas de 5 mm) ; le vérin réel ne peut pas suivre cette réponse. Avec la saturation, la tige se déplace d'abord à vitesse limitée et la réponse réelle est plus lente que celle du modèle linéaire.

## Conclusion

### Q32
#### Solution
Les étapes menées dans le sujet : justification et caractérisation de l'exigence Id = « 1.3.2 » (créer un mouvement de roulis, partie II : seuils de perception et compromis physique/visuel) ; choix d'une architecture et de composants (partie III : vérins + glissière + liaison de symétrie, réduction de l'hyperstatisme, choix des vérins) ; construction d'un modèle de connaissance et identification des paramètres (partie IV : TEC, H1/H2, Kt, fv, Cr, codeur) ; conception partielle de la commande (asservissement en position, correcteur à avance de phase, validation en simulation sur DR5).

Il reste à mener : la **validation expérimentale sur le prototype réel** et la comparaison des trois familles de performances — attendues (cahier des charges, figure 4), simulées (modèle DR5) et mesurées (essais) ; la caractérisation des écarts restants (erreur statique, temps de réponse, dépassement, bande passante, efforts parasites liés à l'hyperstatisme résiduel) ; la validation des exigences non traitées ici (sécurité Id = « 2 », ergonomie 1.1, acquisition 1.2, effort au guidon 1.4, tangage 1.3.1 et lacet 1.3.j) ; des essais utilisateurs pour affiner les seuils de perception ; et une étude de robustesse aux incertitudes sur les paramètres identifiés (Jeq, fv, Cr).

## Bilan

- **Partie I (roulis réel)** : en virage circulaire, $\vec{V} = V\vec{e_\theta}$, $\vec{\Gamma} = -\frac{V^2}{\rho}\vec{e_r}$ ; TMD en H (moment du sol nul selon $\vec{e_\theta}$) → $\tan\phi = -\frac{V^2}{\rho g}$ (ϕ < 0 avec le paramétrage du sujet : inclinaison vers l'intérieur du virage) ; TRD → $\vec{R} = -\frac{MV^2}{\rho}\vec{e_r} + Mg\vec{e_z}$ ; glissement quand $\frac{MV^2}{\rho} > fMg$ → $V_{max} = \sqrt{f\rho g}$, $|\phi_{max}| = \arctan f$ (AN : 50,4 km/h, 38,7° pour f = 0,8, ρ = 25 m).
- **Partie II (perception)** : pondération des comportements 40/40/20 → environ 15 à 20 % de détection de chute sur [5;12] °/s ; temps de détection ≤ 0,5 s → intervalle réduit à [10;12] °/s, déplacement angulaire d'environ 6° à la détection ; gain roulis visuel/physique constant de l'ordre de 1 (1,2 retenu) ; débattement minimal du simulateur = 40°/(1+g) ≈ 18° (20° pour g = 1), compatible avec l'exigence de ± 20°.
- **Partie III (mise en œuvre)** : DR1 (roulis autour de l'axe 2 : vérin a −, vérin b + ; tangage autour de l'axe 3 : les deux vérins dans le même sens ; lacet : chariot) ; hyperstatisme h = Σuᵢ − 6(n−1) + m_u = 53 − 54 + 3 = 2, ramené à 0 en remplaçant les deux liaisons linéaires rectilignes de la liaison de symétrie par des liaisons sphère-plan ; $z = R\sin\phi_S \approx R\phi_S$ (erreur ≈ 2,1 % à 20°), ΔZ ≈ 205 mm, $\dot{z}_{max} \approx 131$ mm/s → vérin 5 (course 250 mm, 210 mm/s).
- **Partie IV (pilotage)** : TEC → $(2J_V+J_1K_R^2)\dot\omega_m + 2f_v\omega_m = (C_{mb}+C_{rb})-(C_{ma}+C_{ra})$ ; $H_1 = \frac{1}{J_{eq}p+f_v}$, $H_2 = \frac{1}{p}$ ; identification : $f_v \approx 0{,}014$ N·m·s/rad, $C_r \approx -0{,}8$ N·m ; codeur : comptage jusqu'à 5 puis décomptage jusqu'à −1 (inversion du sens) ; $K_{VE} = \frac{p}{2\pi} \approx 4{,}77\times10^{-4}$ m/rad ; $K_{cap} = \frac{1024}{2\pi} \approx 163$ imp/rad ; $K_A = \frac{K_{cap}}{K_{VE}} \approx 3{,}41\times10^5$ imp/m ; avec C = KP : $K_1 = 1$, $K_2 = 0{,}01/K_P$, $\omega_0 \approx 18\sqrt{K_P}$, $\xi \approx 1{,}635/\sqrt{K_P}$ → amortissement : $K_P \leq 2{,}67$ (BP ≈ 4,7 Hz < 15 Hz : rapidité non satisfaite), précision : $K_P \geq 5$ ; correcteur à avance de phase : $K_{AP} \approx 8{,}6$, $a \approx 0{,}31$ (ξ = 1, BP(−6 dB) = 15 Hz) ; DR5 : exigences validées ; non-linéarité à ajouter : saturation (vitesse simulée d'environ 1,75 m/s, très supérieure aux 0,21 m/s du vérin).
- **Lectures graphiques** : les valeurs tirées des figures 6, 7, 9, 15 et du DR5 sont données à la précision du tracé ; les types de liaisons de la figure 11 et le sens de la flèche de l'axe 3 (DR1) sont à contrôler sur le schéma du sujet.

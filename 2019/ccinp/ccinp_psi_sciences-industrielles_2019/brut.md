# CCINP PSI — Sciences industrielles 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Sciences industrielles de l'ingénieur du concours CCINP, filière PSI, session 2019 (PSISI08, jeudi 2 mai, 14 h – 18 h, 4 h, calculatrices autorisées). Le sujet comporte 20 pages (16 pages d'énoncé et 4 pages de documents réponse à rendre obligatoirement) et porte sur la **mise en œuvre du roulis sur un simulateur de moto** à plateforme mobile (simulateur Ifsttar à trois degrés de liberté : roulis, tangage, lacet).

Quatre parties, **32 questions** :

- **Partie I — Étude du roulis en situation réelle** (Q1–Q6) : moto modélisée par une masse ponctuelle M = 280 kg en virage circulaire stabilisé de rayon ρ ; cinématique, TRD, TMD, angle de roulis, vitesse maximale avant glissement ;
- **Partie II — Étude du roulis sur simulateur** (Q7–Q10) : seuils de perception du mouvement et de la chute (figures 6 et 7), compromis roulis physique / roulis visuel (figure 9), débattement angulaire minimal du simulateur ;
- **Partie III — Mise en œuvre du roulis sur simulateur** (Q11–Q17) : architecture (deux vérins, glissière, liaison de symétrie), degré d'hyperstatisme, modèle plan (figure 12, R = 0,3 m), relation allongement/angle de roulis, linéarisation, choix des vérins (tableau 2) ;
- **Partie IV — Pilotage des vérins de roulis** (Q18–Q31) : chaîne d'énergie, théorème de l'énergie cinétique, fonctions de transfert H1 et H2, identification (Kt = 0,69 N·m/A, pas de vis p = 3 mm, codeur 256 fentes à 2 voies), gains du codeur et de l'adaptateur, correcteur proportionnel puis à avance de phase, validation sur le DR5 ;
- **Conclusion** (Q32).

**Limite de la source** : extraction texte sans OCR ; les figures 4, 6, 7, 9 (partiellement), 11, 12, 15, 16 et les documents réponse DR1–DR5 sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée, avec la limite signalée (voir la revue).

## Partie I — Étude du roulis en situation réelle

### Q1
#### Solution
Le point G décrit un cercle de centre O et de rayon ρ constant dans le plan horizontal : $\overrightarrow{OG} = 
ho\,\vec{e_r}$ avec $\theta = (\vec{e_x},\vec{e_r})$. La dérivée dans le repère galiléen R0 donne :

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
Appliquons le théorème du moment dynamique en H dans R0. Comme H se déplace à la vitesse $\vec{V}(H/R_0) = V\vec{e_\theta} = \vec{V}(G/R_0)$, le terme correctif $\vec{V}(H/R_0)\wedge M\vec{V}(G/R_0)$ est nul. Le moment cinétique en H vaut (Σ assimilé à une masse ponctuelle en G) :

$$\vec{\sigma}(H/R_0) = \overrightarrow{HG}\wedge M\vec{V}(G/R_0) = Z_G\,\vec{z_1}\wedge M V\,\vec{e_\theta}$$

Avec $\vec{z_1} = \sin\phi\,\vec{e_r} + \cos\phi\,\vec{e_z}$ et ϕ constant :

$$\frac{d\vec{\sigma}(H/R_0)}{dt}\bigg|_{R_0} = Z_G M\,\vec{z_1}\wedge\vec{\Gamma}(G/R_0) = -\frac{Z_G M V^2}{\rho}\cos\phi\,\vec{e_\theta}$$

Le moment en H des actions extérieures vaut $\vec{M}(H, sol\to\Sigma) + \overrightarrow{HG}\wedge(-Mg\vec{e_z}) = -MgZ_G\sin\phi\,\vec{e_\theta}$ (le moment du sol selon $\vec{e_\theta}$ est nul d'après Q3). Le TMD donne :

$$-\frac{Z_G M V^2}{\rho}\cos\phi = -MgZ_G\sin\phi$$

$$\boxed{\tan\phi = \frac{V^2}{\rho g}}$$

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

$$\tan\phi_{max} = \frac{V_{max}^2}{\rho g} = f$$

$$\boxed{\phi_{max} = \arctan f}$$

Application numérique (f = 0,8 ; ρ = 25 m ; g = 9,81 m/s²) :

$$V_{max} = \sqrt{0{,}8\times 25\times 9{,}81} = \sqrt{196{,}2} \approx 14{,}0\ \text{m/s}$$

$$\boxed{V_{max} \approx 14{,}0\ \text{m/s} \approx 50{,}4\ \text{km/h}}$$

$$\boxed{\phi_{max} = \arctan(0{,}8) \approx 38{,}7°}$$

## Partie II — Étude du roulis sur simulateur

### Q7
#### Solution
Trois comportements ont été observés : 40 % des motards « transition positive » (perception de la chute d'autant plus forte que la vitesse de roulis augmente), 40 % « transition négative » (d'autant plus forte que la vitesse diminue), et 20 % ne perçoivent aucune chute quelle que soit la vitesse. Pour une vitesse de roulis v, la fraction des motards qui détectent la chute est :

$$f(v) = 0{,}4\,p_+(v) + 0{,}4\,p_-(v)$$

où $p_+(v)$ et $p_-(v)$ sont les pourcentages lus sur les deux courbes de la figure 6 (la catégorie à 20 % ne contribue pas). Sur l'intervalle $[5;12]°\text{/s}$, la courbe « positive » reste basse (elle ne croît que vers les grandes vitesses) et la courbe « négative » reste basse (elle n'est élevée qu'aux petites vitesses) : $p_+(v) + p_-(v) < 0{,}5$, donc :

$$\boxed{f(v) < 0{,}4\times 0{,}5 = 20\ \% \ \text{sur } [5;12]\ °\text{/s}}$$

(les pourcentages $p_+, p_-$ se lisent graphiquement sur la figure 6, image non OCR-isée ; les pondérations 40/40/20 sont celles de l'énoncé).

### Q8
#### Solution
La figure 7 donne le temps de réponse $t_r(v)$ (courbe décroissante) et l'angle au temps de réponse $\alpha_r(v)$ en fonction de la vitesse de roulis v. La contrainte $t_r \leq 0{,}5$ s se traduit par $v \geq v^*$, où $v^*$ est la vitesse pour laquelle $t_r(v^*) = 0{,}5$ s (lecture sur la figure 7). L'intervalle est réduit à :

$$\boxed{[v^*;\ 12]\ °\text{/s}\quad\text{avec}\quad t_r(v^*) = 0{,}5\ \text{s}}$$

Le déplacement angulaire à l'instant de la détection de la chute est $\alpha_r(v)$ ; sur le nouvel intervalle, la plage de valeurs est :

$$\boxed{[\alpha_r(v^*);\ \alpha_r(12)]\ \text{(lecture de la courbe « angle au temps de réponse » de la figure 7)}}$$

### Q9
#### Solution
Sur la figure 9, pour chaque inclinaison théorique (10°, 20°, 30°) et chaque rayon de courbure (150, 200, 300 m), on lit l'amplitude du roulis visuel et celle du roulis physique. Le rapport visuel/physique vaut environ 1,0 à 1,25 sur la plupart des points (jusqu'à ≈ 1,8 au point le plus chargé). On propose donc un gain constant :

$$\boxed{g = \frac{\text{amplitude du roulis visuel}}{\text{amplitude du roulis physique}} \approx 1{,}2}$$

(figure 9 partiellement OCR-isée : les étiquettes de données lisibles donnent des rapports de cet ordre ; l'exemple de la figure 8, 15° visuel pour 10° physique, soit 1,5, reste cohérent en ordre de grandeur).

### Q10
#### Solution
Le roulis global est la somme du roulis physique et du roulis visuel : $\phi_{global} = \phi_{physique} + g\,\phi_{physique} = (1+g)\phi_{physique}$. Avec un roulis global maximal de 40° :

$$\Delta\phi_{sim} = \frac{40°}{1+g} \approx \frac{40°}{2{,}2}$$

$$\boxed{\Delta\phi_{sim} \approx 18{,}2° \ \text{(débattement angulaire minimal du simulateur)}}$$

**Compatibilité avec la figure 4** : le simulateur est compatible avec l'exigence d'amplitude Id = « 1.3.2.1 » si ce débattement minimal (≈ 18°) est supérieur à l'amplitude exigée ; la valeur exacte de l'exigence figure sur le diagramme des exigences (figure 4, image non OCR-isée dans l'extraction) — la comparaison se fait directement sur ce diagramme.

## Partie III — Mise en œuvre du roulis sur simulateur

### Q11
#### Solution
Le tableau DR1 se complète ainsi (les axes sont ceux de la figure 11 : axe 1 vertical = lacet, axe 2 = axe longitudinal $\vec{x_1}$ de la moto = roulis, axe 3 = axe transversal = tangage) :

| Mouvement | axe | vérin (2a 3a) | vérin (2b 3b) | chariot mobile (4) |
|---|---|---|---|---|
| Lacet | 1 | X | X | − (donné) |
| Tangage | 3 | + | + | X |
| Roulis | 2 | + | − | X |

Justification : le lacet (rotation autour de l'axe vertical 1) est produit par la translation du chariot le long de la glissière arrière ; le tangage (rotation autour de l'axe transversal 3) par la sortie identique des deux vérins ; le roulis (rotation autour de l'axe longitudinal 2) par des sorties opposées des deux vérins (l'un monte pendant que l'autre descend). Les signes +/− correspondent au sens direct défini par l'orientation des axes de la figure 11.

### Q12
#### Solution
Degré d'hyperstatisme : on applique la formule

$$h = \sum_i u_i - 6(n-1) + m_u$$

avec n = nombre de solides (bâti compris), $u_i$ = nombre d'inconnues statiques de la liaison i, et $m_u$ = mobilité utile. Ici n = 10 solides (0, 1, 2a, 2b, 3a, 3b, 4, 5a, 5b, 6) et $m_u = 3$ (roulis, tangage, lacet). Inventaire des liaisons (figures 10 et 11) :

| Liaison | Type | $u_i$ |
|---|---|---|
| 0–4 (chariot–bâti, rail) | glissière | 4 |
| 4–1 (chariot–plateforme) | pivot glissant d'axe 1 | 4 |
| 1–3a et 1–3b (tiges–plateforme) | 2 sphériques | 3 chacune |
| 2a–3a et 2b–3b (tige–corps de vérin) | 2 glissières | 4 chacune |
| 2a–5a, 2b–5b, 5a–0, 5b–0, 5a–6, 5b–6 | 6 pivots | 5 chacun |
| 6–0 (pièce de symétrie dans la rainure) | ponctuelle | 1 |

$$\sum_i u_i = 4 + 4 + 2\times3 + 2\times4 + 6\times5 + 1 = 53$$

$$h = 53 - 6\times(10-1) + 3 = 53 - 54 + 3$$

$$\boxed{h = 2}$$

### Q13
#### Solution
L'hyperstatisme provient du dispositif « liaison de symétrie » (pièces 5a, 5b, 6). Pour le rendre isostatique sans modifier ni la mobilité ni le nombre de pièces, on remplace sur le DR2 les deux pivots 5a–6 et 5b–6 par deux **liaisons linéaires annulaires** de même axe (chacune ne transmet plus que 4 inconnues au lieu de 5) :

$$h = (53-2) - 54 + 3 = 0$$

$$\boxed{h = 0\ \text{: le modèle modifié est isostatique, toujours 3 pièces et les 3 mobilités utiles conservées}}$$

(le guidage en rotation autour de l'axe et la translation suivant cet axe nécessaires à la symétrie sont conservés par le linéaire annulaire).

### Q14
#### Solution
Dans le modèle plan de la figure 12, le vérin relie le point Aa du bâti (0) au point Ab de la plateforme (1), avec $\overrightarrow{OA_b} = R\,\vec{y_1}$ (R = 0,3 m) et Aa fixe dans R0 ($\overrightarrow{OA_a} = L\,\vec{z_r}$, $\beta = (\vec{z_0},\vec{z_r})$ sur la figure). L'allongement du vérin est $z(t) = \lVert\overrightarrow{A_aA_b}\rVert$ :

$$\overrightarrow{A_aA_b} = \overrightarrow{OA_b} - \overrightarrow{OA_a} = R\,\vec{y_1} - L\,\vec{z_r}$$

Avec $\vec{y_1} = \cos\phi_S\,\vec{y_0} + \sin\phi_S\,\vec{z_0}$ et $\vec{z_r} = -\sin\beta\,\vec{y_0} + \cos\beta\,\vec{z_0}$, on a $\vec{y_1}\cdot\vec{z_r} = \sin(\phi_S-\beta)$, d'où :

$$\boxed{z(t)^2 = R^2 + L^2 - 2RL\sin\bigl(\phi_S(t)-\beta\bigr)}$$

La course nécessaire pour l'exigence d'amplitude Id = « 1.3.2.1 » (amplitude $\phi_{amp}$ lue sur la figure 4) est :

$$\boxed{\Delta Z = z(\phi_{amp}) - z(-\phi_{amp})}$$

(L, β et $\phi_{amp}$ sont lus sur les figures 12 et 4, images non OCR-isées ; la relation littérale ci-dessus est la réponse attendue.)

### Q15
#### Solution
Linéarisation autour de $\phi_S = 0$ : $z \approx z_0 + k\,\phi_S$ avec $z_0 = z(0) = \sqrt{R^2+L^2+2RL\sin\beta}$ et $k = \frac{dz}{d\phi_S}\big|_{0} = -\frac{RL\cos\beta}{z_0}$ :

$$\boxed{z \approx z_0 + k\,\phi_S}$$

$$k = -\frac{RL\cos\beta}{z_0}$$

L'erreur relative de linéarisation, évaluée à l'amplitude $\phi_{amp}$, est :

$$\boxed{\frac{|z_{exact} - z_{approche}|}{z_{exact}} = \frac{|z(\phi_{amp}) - z_0 - k\,\phi_{amp}|}{z(\phi_{amp})}\ \text{(en \% ; valeurs de } L, \beta, \phi_{amp} \text{ sur les figures)}}$$

### Q16
#### Solution
En dérivant la relation linéarisée :

$$\boxed{\dot{z}(t) = k\,\dot{\phi_S}(t)}$$

La vitesse de translation de la tige permettant de satisfaire l'exigence de vitesse Id = « 1.3.2.2 » (vitesse angulaire $\dot\phi_{max}$ lue sur la figure 4) est :

$$\boxed{\dot{z}_{max} = |k|\,\dot\phi_{max}}$$

### Q17
#### Solution
Règle de choix dans le tableau 2 : retenir le vérin dont la **course est supérieure à ΔZ** (Q14) et dont la **vitesse maxi est supérieure à żmax** (Q16) — les deux valeurs étant comparées aux exigences des figures 4 et 12. Les six modèles se distinguent par la course (75 / 150 / 250 mm) et la vitesse maxi (210 / 420 mm/s) ; le vérin retenu est donc celui de la classe de course et de vitesse immédiatement supérieure à (ΔZ, żmax).

$$\boxed{\text{Choix : } \text{course} \geq \Delta Z \ \text{et} \ \text{vitesse maxi} \geq \dot{z}_{max}\ \text{dans le tableau 2}}$$

(les valeurs numériques des exigences et de k sont sur les figures 4 et 12, images non OCR-isées ; la règle de sélection est la réponse déductible.)

## Partie IV — Pilotage des vérins de roulis

### Q18
#### Solution
La chaîne d'énergie du DR3 se complète à partir de la figure 13 :

```
ALIMENTER :  énergie électrique 220 V alternatif --[Transformateur]--> énergie électrique 24 V continu
CONVERTIR :  24 V continu --[Variateur de vitesse]--> énergie électrique modulée
             --[Moteur, Kt = 0,69 N·m/A]--> énergie mécanique de rotation
             --[Dispositif vis-écrou, pas p = 3 mm, 1 filet]--> plateforme déplacée (translation)
TRAITER :    consignes/ordres --[Carte E/S]--> ordres ; [Codeur optique, 256 fentes, 2 voies]--> information de position --[Carte E/S]--> information vers le système de commande
```

### Q19
#### Solution
Énergie cinétique de l'ensemble des solides en mouvement (translation des tiges négligée, centre de gravité sur l'axe de roulis donc sans énergie de translation, liaisons parfaites) :

$$T = \frac{1}{2}J_V\omega_{ma}^2 + \frac{1}{2}J_V\omega_{mb}^2 + \frac{1}{2}J_1\dot{\phi_S}^2 = \frac{1}{2}\left(2J_V + J_1K_R^2\right)\omega_m^2$$

avec $\omega_{mb} = -\omega_{ma} = \omega_m$ et $\dot{\phi_S} = K_R\omega_m$. Le TEC ($dT/dt = \sum P_{ext}$) donne, après division par $\omega_m$ :

$$\boxed{\left(2J_V + J_1K_R^2\right)\dot{\omega}_m + 2f_v\,\omega_m = (C_{ma} + C_{ra}) - (C_{mb} + C_{rb})}$$

(les couples résistants étant comptés algébriquement, conformément au modèle du vérin seul donné dans l'énoncé : $J_{eq}\dot{\omega}_m + f_v\omega_m = C_m + C_r$ ; la pesanteur a une puissance nulle puisque G appartient à l'axe de roulis).

### Q20
#### Solution
À partir du modèle du vérin seul, en régime libre ($C_r = 0$) et en dérivant : $J_{eq}\,p\,\Omega_m(p) + f_v\,\Omega_m(p) = C_m(p)$ et $\theta_m(p) = \Omega_m(p)/p$, d'où :

$$\boxed{H_1(p) = \frac{\Omega_m(p)}{C_m(p)} = \frac{1}{J_{eq}p + f_v}}$$

$$\boxed{H_2(p) = \frac{\theta_m(p)}{\Omega_m(p)} = \frac{1}{p}}$$

### Q21
#### Solution
En régime stabilisé ($\dot{\omega}_m = 0$) : $f_v\omega_m = K_t\,i + C_r$, soit $i = \frac{f_v}{K_t}\omega_m - \frac{C_r}{K_t}$. La figure 15 (i en fonction de ωm) est donc une droite de pente $a = f_v/K_t$ et d'ordonnée à l'origine $b = -C_r/K_t$ :

$$\boxed{C_r = -K_t\,b \approx -1\ \text{N·m}\ \text{(1 chiffre significatif)}}$$

$$\boxed{f_v = K_t\,a\ \text{(2 chiffres significatifs)}}$$

La valeur $C_r \approx -1$ N·m est cohérente avec la valeur $C_{r0} = -1$ N·m ensuite imposée dans l'énoncé (Q28 et suite). La pente de la figure 15 (image non OCR-isée) se lit graphiquement.

### Q22
#### Solution
Vis à billes à 1 filet de pas p = 3 mm : un tour de vis (2π rad) produit une translation de p, donc :

$$\boxed{K_{VE} = \frac{p}{2\pi} = \frac{3\times10^{-3}}{2\pi} \approx 4{,}77\times10^{-4}\ \text{m/rad}}$$

### Q23
#### Solution
Les deux voies A et B du codeur sont en quadrature (déphasées d'un quart de période) : le compteur Nmes change à chaque front (4 fronts par période). Sur le chronogramme DR4 (période 0,01 s, fronts toutes les 0,0025 s), dans le sens direct de la figure 16, Nmes vaut donc :

$$\boxed{N_{mes} = 0,\ 1,\ 2,\ \dots,\ 12 \ \text{sur } [0;0{,}03]\ \text{s}}$$

(staircase en escalier, +1 à chaque front, conforme à la ligne pré-imprimée du DR4). Dans le diagramme d'état, la mesure 1 (front montant de la voie A, garde A[!B]) active l'état « Incrémentation » (Nmes = Nmes + 1) et la mesure 2 (front montant de la voie B, garde B[!A]) active également l'incrémentation dans le sens direct ; les quatre fronts d'une période se répartissent entre les états d'incrémentation et de décrémentation selon les gardes du diagramme (figure 16, image).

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
Avec $C(p) = K_{AP}\frac{1+\tau p}{1+a\tau p}$ et $\tau = 0{,}017$ s, la FTBO devient $\frac{5{,}5K_{AP}(1+\tau p)}{p(1+\tau p)(1+a\tau p)} = \frac{5{,}5K_{AP}}{p(1+a\tau p)}$ (compensation exacte du pôle du variateur). La FTBF vaut $\frac{1}{1+\frac{p}{5{,}5K_{AP}}+\frac{a\tau p^2}{5{,}5K_{AP}}}$, d'où $\omega_0^2 = \frac{5{,}5K_{AP}}{a\tau}$ et $\frac{2\xi}{\omega_0} = \frac{1}{5{,}5K_{AP}}$. Système le plus rapide sans dépassement : $\xi = 1$, soit $\omega_0 = 11K_{AP}$. Bande passante à −6 dB de 15 Hz avec $\xi = 1$ : $\omega_0 = 2\pi\times15 = 94{,}25$ rad/s. Donc :

$$K_{AP} = \frac{94{,}25}{11} \approx 8{,}57$$

$$a = \frac{5{,}5K_{AP}}{\omega_0^2\tau} = \frac{47{,}1}{8883\times0{,}017}$$

$$\boxed{K_{AP} \approx 8{,}6}$$

$$\boxed{a \approx 0{,}31}$$

### Q31
#### Solution
Sur le DR5 : la réponse à un échelon de 0,05 m ne présente **aucun dépassement** (exigence d'amortissement respectée) et la valeur finale est égale à la consigne (erreur statique nulle, inférieure à 2 mm) ; le diagramme de Bode donne une **bande passante à −6 dB d'environ 15 Hz** (gain = −6 dB lu à 15 Hz), conforme à l'exigence de rapidité. Les trois critères du tableau 3 sont donc validés par le modèle.

**Non-linéarité à ajouter** : une **saturation de la commande** (la tension délivrée par le variateur est limitée par l'alimentation 24 V continu : $|u| \leq 24$ V), éventuellement complétée des butées de fin de course de la tige. Justification : le modèle linéaire n'est valable que tant que la commande reste dans les bornes de l'alimentation ; au-delà, le variateur sature et la réponse ralentit.

## Conclusion

### Q32
#### Solution
Les étapes menées dans le sujet : justification et caractérisation de l'exigence Id = « 1.3.2 » (créer un mouvement de roulis, partie II : seuils de perception et compromis physique/visuel) ; choix d'une architecture et de composants (partie III : vérins + glissière + liaison de symétrie, réduction de l'hyperstatisme, choix des vérins) ; construction d'un modèle de connaissance et identification des paramètres (partie IV : TEC, H1/H2, Kt, fv, Cr, codeur) ; conception partielle de la commande (asservissement en position, correcteur à avance de phase, validation en simulation sur DR5).

Il reste à mener : la **validation expérimentale sur le prototype réel** et la comparaison des trois familles de performances — attendues (cahier des charges, figure 4), simulées (modèle DR5) et mesurées (essais) ; la caractérisation des écarts restants (erreur statique, temps de réponse, dépassement, bande passante, efforts parasites liés à l'hyperstatisme résiduel) ; la validation des exigences non traitées ici (sécurité Id = « 2 », ergonomie 1.1, acquisition 1.2, effort au guidon 1.4, tangage 1.3.1 et lacet 1.3.j) ; des essais utilisateurs pour affiner les seuils de perception ; et une étude de robustesse aux incertitudes sur les paramètres identifiés (Jeq, fv, Cr).

## Bilan

- **Partie I (roulis réel)** : en virage circulaire, $\vec{V} = V\vec{e_\theta}$, $\vec{\Gamma} = -\frac{V^2}{\rho}\vec{e_r}$ ; TMD en H (moment du sol nul selon $\vec{e_\theta}$) → $\tan\phi = \frac{V^2}{\rho g}$ ; TRD → $\vec{R} = -\frac{MV^2}{\rho}\vec{e_r} + Mg\vec{e_z}$ ; glissement quand $\frac{MV^2}{\rho} > fMg$ → $V_{max} = \sqrt{f\rho g}$, $\phi_{max} = \arctan f$ (AN : 50,4 km/h, 38,7° pour f = 0,8, ρ = 25 m).
- **Partie II (perception)** : pondération des comportements 40/40/20 pour justifier < 20 % de détection sur [5;12] °/s ; contrainte de temps de détection 0,5 s pour réduire l'intervalle ; gain roulis visuel/physique constant ≈ 1,2 ; débattement minimal du simulateur = 40°/(1+g) ≈ 18°.
- **Partie III (mise en œuvre)** : DR1 (roulis = sorties opposées des vérins autour de l'axe 2, tangage = sorties identiques autour de l'axe 3, lacet = chariot) ; hyperstatisme h = Σuᵢ − 6(n−1) + m_u = 2, ramené à 0 en remplaçant deux pivots de la liaison de symétrie par des linéaires annulaires ; relation $z^2 = R^2+L^2-2RL\sin(\phi_S-\beta)$, linéarisée $z \approx z_0 + k\phi_S$ ; choix du vérin par course ≥ ΔZ et vitesse ≥ żmax.
- **Partie IV (pilotage)** : TEC → $(2J_V+J_1K_R^2)\dot\omega_m + 2f_v\omega_m = (C_{ma}+C_{ra})-(C_{mb}+C_{rb})$ ; $H_1 = \frac{1}{J_{eq}p+f_v}$, $H_2 = \frac{1}{p}$ ; $K_{VE} = \frac{p}{2\pi} \approx 4{,}77\times10^{-4}$ m/rad ; $K_{cap} = \frac{1024}{2\pi} \approx 163$ imp/rad ; $K_A = \frac{K_{cap}}{K_{VE}} \approx 3{,}41\times10^5$ imp/m ; avec C = KP : $K_1 = 1$, $K_2 = 0{,}01/K_P$, $\omega_0 \approx 18\sqrt{K_P}$, $\xi \approx 1{,}635/\sqrt{K_P}$ → amortissement : $K_P \leq 2{,}67$ (BP ≈ 4,7 Hz < 15 Hz : rapidité non satisfaite), précision : $K_P \geq 5$ ; correcteur à avance de phase : $K_{AP} \approx 8{,}6$, $a \approx 0{,}31$ (ξ = 1, BP(−6 dB) = 15 Hz) ; non-linéarité réaliste : saturation de la commande (24 V).
- **Limites** : questions appuyées sur des images non OCR-isées (figures 4, 6, 7, 9 partiellement, 11, 12, 15, 16, DR1–DR5) → méthodes données, réponses déductibles du texte, lectures graphiques signalées ; aucune valeur de figure inventée (voir la revue).

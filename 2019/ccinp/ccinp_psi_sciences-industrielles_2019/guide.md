# CCINP PSI — Sciences industrielles 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/87d8e13c0a91b5ca2aa74a2beb0e35a0cbdf5564#diff-9233f9c166a34e6bcc1a595d236343f641dd8fe6ba2f5a07f4a782c62bc73e88) |

## Présentation du sujet

Épreuve de Sciences industrielles de l'ingénieur du concours CCINP, filière PSI, session 2019 (PSISI08, jeudi 2 mai, 14 h – 18 h, **4 h**, calculatrices autorisées). Sujet de 20 pages : 16 pages d'énoncé et **4 pages de documents réponse (DR1–DR5) à rendre**. Thème : la **mise en œuvre du roulis sur un simulateur de moto** à plateforme mobile (simulateur Ifsttar à 3 degrés de liberté : roulis, tangage, lacet).

**Découpage et notions mobilisées** — 4 parties, **32 questions** :

- **Partie I — Étude du roulis en situation réelle (Q1–Q6)** : cinématique du point (mouvement circulaire), dérivation des vecteurs de la base polaire, TRD et TMD appliqués à une masse ponctuelle, loi de Coulomb de l'adhérence. Notions : $\vec{V} = \rho\dot\theta\vec{e_\theta}$, $\vec{\Gamma} = -\frac{V^2}{\rho}\vec{e_r}$, moment dynamique en un point mobile, condition de glissement $T \leq fN$.
- **Partie II — Étude du roulis sur simulateur (Q7–Q10)** : lecture de courbes expérimentales (seuils de perception, figures 6 et 7), compromis roulis physique / roulis visuel (figure 9), traduction d'une exigence d'amplitude globale en débattement de la plateforme.
- **Partie III — Mise en œuvre du roulis (Q11–Q17)** : lecture d'un schéma cinématique (figure 11), degré d'hyperstatisme (comptage des inconnues statiques), géométrie plane d'un vérin (figure 12, R = 0,3 m), linéarisation, choix de composant dans un catalogue (tableau 2).
- **Partie IV — Pilotage des vérins (Q18–Q31)** : chaîne d'énergie, théorème de l'énergie cinétique, fonctions de transfert, identification graphique (figure 15), gains de capteur/adaptateur, asservissement du 2nd ordre (forme canonique, bande passante à −6 dB), correcteur proportionnel puis à avance de phase, validation sur courbes simulées (DR5).
- **Conclusion (Q32)** : retour sur la démarche d'ingénieur.

**Difficulté et gestion du temps** : 4 h pour 32 questions (environ 7 min/question en moyenne), mais les parties sont très inégales : la partie I est courte et calculatoire (à faire en premier), la partie IV est la plus longue (14 questions, asservissement classique). **Questions abordables à ne pas manquer** : Q1–Q6 (calculs directs), Q11–Q12 (tableau et formule de cours), Q22, Q24–Q26 (formules directes), Q27–Q30 (inégalités simples). Les questions de lecture de courbes (Q7–Q10, Q21, Q31) rapportent des points si la méthode de lecture est claire même sans valeur exacte. Les DR (Q11, Q13, Q18, Q23) se préparent au brouillon : Q11 (tableau des mouvements), Q13 (schéma de la liaison de symétrie modifiée), Q18 (chaîne d'énergie), Q23 (chronogramme du compteur) — les remplir proprement sur la copie rendue.

**Lectures graphiques** : plusieurs réponses reposent sur la lecture des figures 6, 7, 9, 15 et des DR4 et DR5 ; les valeurs lues sont données à la précision du tracé. Exigences de la figure 4 utilisées : amplitude de roulis de ± 20° (Id « 1.3.2.1 ») et vitesse de roulis maximale de 25°/s (Id « 1.3.2.2 »).

## Partie I — Étude du roulis en situation réelle

Cette partie fait le lien entre la trajectoire circulaire de la moto et l'angle de roulis : cinématique du point en base polaire (Q1–Q2), TRD pour la résultante du sol (Q5), TMD en H pour l'angle de roulis (Q3–Q4), et loi de Coulomb pour le glissement (Q6). **Rappel de cours** : dans la base polaire $(\vec{e_r},\vec{e_\theta})$, $\frac{d\vec{e_r}}{dt} = \dot\theta\vec{e_\theta}$ et $\frac{d\vec{e_\theta}}{dt} = -\dot\theta\vec{e_r}$ ; le TMD en un point A mobile s'écrit $\frac{d\vec{\sigma}(A/R_0)}{dt}\big|_{R_0} = \vec{M}(A, ext\to\Sigma) - \vec{V}(A/R_0)\wedge M\vec{V}(G/R_0)$ ; pour une masse ponctuelle en G, $\vec{\sigma}(A) = \overrightarrow{AG}\wedge M\vec{V}(G)$ ; la loi de Coulomb avec adhérence s'écrit $\lVert\vec{T}\rVert \leq f\lVert\vec{N}\rVert$ à la limite du glissement, $\vec{T}$ et $\vec{N}$ composantes tangentielle et normale de l'action de contact.

> [!METHODE]
> En virage circulaire stabilisé, l'angle de roulis se retrouve toujours par le TMD au point H situé sur la droite de contact à la verticale de G : le moment du sol y a une composante nulle selon $\vec{e_\theta}$, ce qui ne laisse que le poids et le terme d'inertie (centripète).

### Q1
> [!INDICATION]
> G décrit un cercle de centre O et de rayon ρ : exprimer $\overrightarrow{OG}$ avec $\vec{e_r}$, puis dériver dans R0 en utilisant la dérivée de $\vec{e_r}$.

#### Solution
$\overrightarrow{OG} = \rho\vec{e_r}$ avec $\theta = (\vec{e_x},\vec{e_r})$, donc :

$$\vec{V}(G/R_0) = \frac{d}{dt}\bigg|_{R_0}(\rho\vec{e_r}) = \rho\dot\theta\,\vec{e_\theta}$$

$$\boxed{\vec{V}(G/R_0) = \rho\dot\theta(t)\,\vec{e_\theta} = V\vec{e_\theta}}$$

avec $V = \rho\dot\theta$.

> [!METHODE]
> Mouvement circulaire = base polaire : la vitesse est toujours tangentielle ($\vec{e_\theta}$) et vaut $V = \rho\dot\theta$.

### Q2
> [!INDICATION]
> Dériver une seconde fois le vecteur vitesse ; la vitesse V est constante, que devient θ̈ ?

#### Solution
$$\vec{\Gamma}(G/R_0) = \rho\ddot\theta\vec{e_\theta} - \rho\dot\theta^2\vec{e_r}$$

V constante → θ̈ = 0 :

$$\boxed{\vec{\Gamma}(G/R_0) = -\frac{V^2}{\rho}\vec{e_r}}$$

Accélération centripète (dirigée vers O).

> [!PIEGE]
> Ne pas oublier le terme en $-\rho\dot\theta^2\vec{e_r}$ (dérivée de $\vec{e_\theta}$) : l'accélération d'un mouvement circulaire uniforme n'est pas nulle.

### Q3
> [!INDICATION]
> Quelles sont les directions des bras de levier $\overrightarrow{HI}$ et $\overrightarrow{HJ}$ ? Que vaut alors le produit scalaire du moment résultant avec $\vec{e_\theta}$ ?

#### Solution
Les contacts en I et J sont des liaisons sphère/plan de normale $\vec{e_z}$ : les actions sont des forces appliquées en I et J. Comme H appartient à la droite IJ et que $\overrightarrow{HI} = -L_1\vec{e_\theta}$, $\overrightarrow{HJ} = L_2\vec{e_\theta}$ :

$$\vec{M}(H, sol\to\Sigma) = \overrightarrow{HI}\wedge\vec{R}_I + \overrightarrow{HJ}\wedge\vec{R}_J$$

est orthogonal à $\vec{e_\theta}$ (les deux bras de levier sont colinéaires à $\vec{e_\theta}$), d'où :

$$\boxed{\{\mathcal{T}_{sol\to\Sigma}\}_{H} = \begin{Bmatrix} \vec{R}(sol\to\Sigma) \\ \vec{M}(H, sol\to\Sigma) \end{Bmatrix}_{H}}$$

$$\vec{M}(H, sol\to\Sigma)\cdot\vec{e_\theta} = 0$$

> [!METHODE]
> Pour montrer qu'une composante de moment est nulle : remonter aux bras de levier des forces de contact — s'ils sont colinéaires à la direction visée, le moment résultant y est orthogonal.

### Q4
> [!INDICATION]
> Appliquer le TMD en H. Le terme correctif $\vec{V}(H/R_0)\wedge M\vec{V}(G/R_0)$ est nul ici : pourquoi ? Exprimer $\vec{z_1}$ dans la base B et calculer le moment du poids en H.

> [!INDICATION]
> Σ est une masse ponctuelle en G : $\vec{\sigma}(H) = \overrightarrow{HG}\wedge M\vec{V}(G)$. Dériver (ϕ et V constants) et égaler au moment des actions extérieures.

#### Solution
H se déplace parallèlement à $\vec{e_\theta}$ : sa vitesse est colinéaire à $\vec{V}(G/R_0)$, donc le terme correctif du TMD est nul. Avec $\vec{z_1} = \sin\phi\vec{e_r} + \cos\phi\vec{e_z}$ et $\overrightarrow{HG} = Z_G\vec{z_1}$ :

$$\frac{d\vec{\sigma}(H/R_0)}{dt}\bigg|_{R_0} = Z_G M\vec{z_1}\wedge\vec{\Gamma} = -\frac{Z_GMV^2}{\rho}\cos\phi\,\vec{e_\theta}$$

et $\vec{M}(H, poids) = \overrightarrow{HG}\wedge(-Mg\vec{e_z}) = +MgZ_G\sin\phi\,\vec{e_\theta}$, car $\vec{e_r}\wedge\vec{e_z} = -\vec{e_\theta}$ (le moment du sol selon $\vec{e_\theta}$ est nul, Q3). Le TMD projeté sur $\vec{e_\theta}$ donne $-\frac{Z_GMV^2}{\rho}\cos\phi = MgZ_G\sin\phi$ :

$$\boxed{\tan\phi = -\frac{V^2}{\rho g}}$$

Le signe moins vient du paramétrage : ϕ > 0 incline G vers $+\vec{e_r}$, donc vers l'extérieur du virage (figure 5c) ; la moto penche en réalité vers le centre O, d'où ϕ < 0.

**Conclusion** : oui, un angle de roulis est nécessaire en virage ; la moto s'incline vers l'intérieur du virage.

> [!METHODE]
> Pour un virage stabilisé : TMD en H (point de la droite de contact sous G) → $|\tan\phi| = V^2/(\rho g)$ (signe selon le paramétrage), analogue à un « pendule inversé » équilibré par l'effet centrifuge.

> [!PIEGE]
> Ne pas appliquer le TMD en G sans le terme correctif, et ne pas oublier que H se déplace à $V\vec{e_\theta}$ : ici le terme $\vec{V}(H)\wedge M\vec{V}(G)$ est nul car les deux vitesses sont colinéaires (elles ne sont pas égales), et il faut le justifier. Attention aussi au signe du moment du poids : $\vec{e_r}\wedge\vec{e_z} = -\vec{e_\theta}$.

### Q5
> [!INDICATION]
> Écrire le TRD sur Σ : quelles sont les deux actions extérieures (sol + poids) ?

#### Solution
$$\vec{R}(sol\to\Sigma) + \vec{P} = M\vec{\Gamma}(G/R_0)$$

d'où :

$$\boxed{\vec{R}(sol\to\Sigma) = -\frac{MV^2}{\rho}\vec{e_r} + Mg\vec{e_z}}$$

Dans la base B : $-MV^2/\rho$ selon $\vec{e_r}$, 0 selon $\vec{e_\theta}$, $+Mg$ selon $\vec{e_z}$.

> [!METHODE]
> Le TRD sépare naturellement les deux composantes du contact : la composante « verticale » vaut le poids (équilibre vertical), la composante « horizontale » fournit l'accélération centripète — c'est elle qui est limitée par l'adhérence.

### Q6
> [!INDICATION]
> La composante tangentielle de l'action du sol est $MV^2/\rho$ et sa composante normale $Mg$. Appliquer la loi de Coulomb à la limite du glissement, puis réexprimer avec tan ϕ.

#### Solution
Glissement si $\frac{MV^2}{\rho} > fMg$ :

$$\boxed{V_{max} = \sqrt{f\rho g}}$$

$$\boxed{|\phi_{max}| = \arctan f}$$

AN (f = 0,8, ρ = 25 m, g = 9,81 m/s²) :

$$V_{max} = \sqrt{0{,}8\times25\times9{,}81} \approx 14{,}0\ \text{m/s} \approx 50{,}4\ \text{km/h}$$

$$\boxed{V_{max} \approx 50{,}4\ \text{km/h}}$$

$$\boxed{|\phi_{max}| \approx 38{,}7°}$$

## Partie II — Étude du roulis sur simulateur

Cette partie exploite des résultats d'essais sur prototype (figures 6 et 7) pour borner la vitesse de roulis du simulateur, puis un compromis roulis physique / roulis visuel (figure 9) pour en déduire le débattement. **Rappel de cours** : sur un graphique expérimental, une contrainte « temps de réponse ≤ 0,5 s » se traduit par une borne inférieure sur la vitesse (courbe décroissante) ; un rapport constant entre deux grandeurs se lit comme le rapport des ordonnées point par point.

### Q7
> [!INDICATION]
> Quelles sont les trois catégories de motards et leurs proportions (énoncé) ? Exprimer la fraction qui détecte la chute à la vitesse v comme une combinaison pondérée des deux courbes de la figure 6.

> [!INDICATION]
> Sur [5;12] °/s, où se situent les deux courbes (la « positive » ne monte qu'aux grandes vitesses, la « négative » qu'aux petites) ?

#### Solution
Fraction détectant la chute à la vitesse v :

$$f(v) = 0{,}4\,p_+(v) + 0{,}4\,p_-(v) + 0{,}2\times 0$$

Lectures sur la figure 6 :

| v (°/s) | $p_-$ (transition négative) | $p_+$ (transition positive) | f(v) |
|---|---|---|---|
| 5 | ≈ 50 % | ≈ 3 % | ≈ 21 % |
| 8 | ≈ 30 % | ≈ 8 % | ≈ 15 % |
| 12 | ≈ 18 % | ≈ 27 % | ≈ 18 % |

Entre 5 et 12°/s, $p_+ + p_-$ reste inférieur ou égal à 50 % environ (en dehors, l'une des deux courbes monte vite : 61 % à 4°/s pour la « négative », 50 % à 16°/s pour la « positive »), donc :

$$\boxed{f(v) \lesssim 0{,}4\times50\ \% = 20\ \% \ \text{sur } [5;12]\ °\text{/s}}$$

(environ 20 % aux bornes, à la précision de lecture, et 15 % vers 8°/s).

> [!PIEGE]
> Ne pas oublier que les 20 % de motards « sans sensation de chute » ne détectent jamais : ils entrent avec un poids nul dans la somme, ce qui aide à passer sous les 20 %.

### Q8
> [!INDICATION]
> Sur la figure 7, le temps de réponse t_r(v) décroît avec v : traduire « t_r ≤ 0,5 s » par une borne inférieure v* sur la vitesse.

> [!INDICATION]
> Le déplacement angulaire à la détection est lu sur la seconde courbe de la figure 7 (angle au temps de réponse) : quelle plage obtient-on sur [v*;12] ?

#### Solution
Sur la figure 7, le temps de réponse vaut environ 0,6 s à 8°/s et 0,4 s à 12°/s : il passe par 0,5 s vers $v^* \approx 10$ °/s. L'intervalle réduit est :

$$\boxed{[10\ ;\ 12]\ °\text{/s}}$$

Sur cet intervalle, la courbe « angle au temps de réponse » (échelle de droite) donne le déplacement angulaire à la détection :

$$\boxed{\text{de } \approx 5{,}8° \text{ (à 10°/s) à } \approx 6{,}6° \text{ (à 12°/s), soit environ 6°}}$$

> [!PIEGE]
> La figure 7 a deux échelles : le temps de réponse se lit à gauche, l'angle à droite. Vérifier quelle courbe porte quel symbole avant de lire.

### Q9
> [!INDICATION]
> Pour chaque point de la figure 9 (inclinaison théorique × rayon), lire roulis visuel et roulis physique et faire le rapport. Quelle valeur constante retenir comme bon compromis sur toutes les trajectoires ?

#### Solution
Lectures sur la figure 9 (visuel en haut de chaque barre, physique en bas) :

| Inclinaison théorique | 10° | 10° | 10° | 20° | 20° | 20° | 30° | 30° | 30° |
|---|---|---|---|---|---|---|---|---|---|
| Rayon (m) | 150 | 200 | 300 | 150 | 200 | 300 | 150 | 200 | 300 |
| Visuel (°) | 5,9 | 4,4 | 7,1 | 9,4 | 9,6 | 11,4 | 13 | 14 | 18 |
| Physique (°) | 5,5 | 5,9 | 6,9 | 9,2 | 8,9 | 9,3 | 10,2 | 11 | 11,5 |
| Visuel / physique | 1,07 | 0,75 | 1,03 | 1,02 | 1,08 | 1,23 | 1,27 | 1,27 | 1,57 |

Le rapport va de 0,75 à 1,57 (moyenne 1,14 ; rapport des sommes 92,8 / 78,4 ≈ 1,18). On retient un gain constant de l'ordre de 1, par exemple :

$$\boxed{g = \frac{\text{roulis visuel}}{\text{roulis physique}} \approx 1{,}2}$$

(un gain de 1 convient aussi ; l'exemple de la figure 8, 15° visuel pour 10° physique, soit 1,5, est dans la plage observée).

### Q10
> [!INDICATION]
> Le roulis global vaut physique + visuel = (1+g)·physique. Avec un global maximal de 40°, exprimer le débattement minimal du simulateur.

> [!INDICATION]
> La compatibilité avec la figure 4 se teste en comparant ce débattement à l'amplitude de l'exigence Id « 1.3.2.1 ».

#### Solution
$$\Delta\phi_{sim} = \frac{40°}{1+g} \approx \frac{40°}{2{,}2} \approx 18{,}2°$$

$$\boxed{\Delta\phi_{sim} \approx 18°\ \text{(débattement angulaire minimal ; 20° avec } g = 1\text{)}}$$

L'exigence Id « 1.3.2.1 » de la figure 4 impose une amplitude de ± 20° en roulis : le débattement nécessaire (18° à 20° selon le gain) ne la dépasse pas, le cahier des charges est donc compatible (sans marge pour g = 1).

> [!METHODE]
> Un « roulis global » = roulis physique (plateforme) + roulis visuel (inclinaison de l'image) : pour convertir une amplitude globale maximale en débattement de la plateforme, diviser par (1 + gain) — le visuel « ajoute » de l'angle sans déplacer la plateforme.

## Partie III — Mise en œuvre du roulis sur simulateur

Architecture à 3 degrés de liberté (deux vérins linéaires asservis + une glissière + une liaison de symétrie), puis degré d'hyperstatisme, puis modèle plan d'un vérin pour relier allongement et angle de roulis, et enfin choix dans un catalogue. **Rappel de cours** : degré d'hyperstatisme $h = \sum_i u_i - 6(n-1) + m_u$ (n = nombre de solides bâti compris, $u_i$ = inconnues statiques de la liaison i, $m_u$ = mobilité utile) ; glissière u = 5, pivot u = 5, pivot glissant u = 4, sphérique u = 3, linéaire rectiligne u = 2, linéaire annulaire (sphère-cylindre) u = 2, sphère-plan (ponctuelle) u = 1 ; linéarisation au voisinage d'une position : $z(\phi) \approx z(0) + z'(0)\,\phi$ ; dans le modèle plan de la figure 12, le vérin reste parallèle à $\vec{z_r}$ : son allongement est la cote du point d'attache $A_b$ suivant $\vec{z_r}$.

> [!METHODE]
> Pour rendre un mécanisme isostatique sans changer ni les pièces ni la mobilité utile, retirer les inconnues statiques redondantes : ici, remplacer une liaison linéaire rectiligne (u = 2) par une liaison sphère-plan (u = 1) retire exactement 1 à l'hyperstatisme.

### Q11
> [!INDICATION]
> Quels axes de la figure 11 correspondent au lacet (vertical), au roulis (longitudinal, axe de la moto) et au tangage (transversal) ? Quel actionneur produit chacun de ces trois mouvements ?

> [!INDICATION]
> Roulis = mouvements opposés des deux vérins ; tangage = mouvements identiques ; lacet = translation du chariot (ligne déjà remplie du DR1). Quelle case noter « X » (actionneur non sollicité) ?

#### Solution
| Mouvement | axe | vérin (2a 3a) | vérin (2b 3b) | chariot (4) |
|---|---|---|---|---|
| Lacet | 1 | X | X | − (donné) |
| Tangage | 3 | − | − | X |
| Roulis | 2 | − | + | X |

Axe 1 vertical (entre les deux vérins avant), axe 2 = axe longitudinal $\vec{x_{1,r}}$, axe 3 = axe transversal passant par la liaison sphérique arrière (chariot 4–plateforme 1). Roulis direct autour de $\vec{x_{1,r}}$ ($\phi_S > 0$, figure 12) : $A_b$ ($\overrightarrow{OA_b} = R\vec{y_1}$) monte et $A_a$ descend, donc vérin b : + et vérin a : −. Tangage direct autour de $\vec{y_0}$ (convention cohérente avec la ligne « Lacet » donnée) : l'avant descend, donc les deux tiges rentrent (−, −). Si la flèche de l'axe 3 est lue dans l'autre sens, les deux signes du tangage s'inversent ensemble.

> [!PIEGE]
> Les signes ne se devinent pas : repérer de quel côté est chaque vérin ($A_b$ du côté $+\vec{y_1}$) et appliquer la règle de la main droite autour de l'axe orienté.

### Q12
> [!INDICATION]
> Compter les solides (bâti compris) et faire l'inventaire des liaisons avec leur nombre d'inconnues statiques (figures 10–11). Appliquer h = Σuᵢ − 6(n−1) + m_u avec m_u = 3.

#### Solution
n = 10 solides (0, 1, 2a, 2b, 3a, 3b, 4, 5a, 5b, 6), soit 6(n−1) = 54 équations ; m_u = 3 (pas de mobilité interne). Inventaire des 13 liaisons (figures 10 et 11) :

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

$$\sum u_i = 5 + 3 + 6 + 10 + 10 + 10 + 5 + 4 = 53$$

$$h = 53 - 6\times(10-1) + 3 = 53 - 54 + 3$$

$$\boxed{h = 2}$$

> [!PIEGE]
> Ne pas oublier le bâti dans le compte des solides (n = 10 et non 9), et ne pas oublier le terme $+m_u$ dans la formule : les 3 mobilités utiles (roulis, tangage, lacet) ne sont pas des degrés d'hyperstatisme.

> [!METHODE]
> Pour un degré d'hyperstatisme : compter d'abord les solides, inventorier chaque liaison avec son type (et donc ses inconnues), puis appliquer la formule — le détail de chaque terme est exigé au concours.

### Q13
> [!INDICATION]
> L'hyperstatisme vient de la liaison de symétrie (5a, 5b, 6). Il faut retirer exactement 2 contraintes sans toucher aux 3 pièces ni aux 3 mobilités : quelles liaisons de ce dispositif transmettent une inconnue statique de trop ?

#### Solution
Chaque liaison linéaire rectiligne 5a–6 et 5b–6 transmet une force normale et un moment ; ce moment est déjà repris par les guidages (glissières 5a–0 et 5b–0, pivot 6–0). Sur le DR2, on remplace ces deux liaisons par deux **liaisons sphère-plan (ponctuelles)** de même normale (u = 1 au lieu de 2) :

$$h = (53-2) - 54 + 3 = 0$$

$$\boxed{h = 0\ \text{: modèle isostatique, mêmes pièces et même mobilité}}$$

Chaque contact ponctuel conserve la seule contrainte utile (translation de 5a ou 5b liée à la rotation de 6) : le déplacement symétrique des deux pivots mobiles reste imposé.

### Q14
> [!INDICATION]
> Dans le plan de la figure 12, le vérin b reste parallèle à $\vec{z_r}$ (son pied coulisse sur le bâti) : son allongement est la cote de $A_b$ suivant $\vec{z_r}$. Projeter $\overrightarrow{OA_b} = R\vec{y_1}$ sur $\vec{z_r}$.

#### Solution
$\vec{y_1} = \cos\phi_S\,\vec{y_{0,r}} + \sin\phi_S\,\vec{z_r}$ ; la longueur du vérin vaut L pour $\phi_S = 0$ et $L + z(t)$ sinon :

$$\boxed{z(t) = \overrightarrow{OA_b}\cdot\vec{z_r} = R\sin\phi_S(t)}$$

Exigence Id « 1.3.2.1 » : amplitude de ± 20°, d'où la course :

$$\Delta Z = z(20°) - z(-20°) = 2R\sin20° = 2\times0{,}3\times0{,}342$$

$$\boxed{\Delta Z \approx 0{,}205\ \text{m} = 205\ \text{mm}}$$

> [!PIEGE]
> La course couvre tout le débattement, de −20° à +20° : c'est $2R\sin20°$ et non $R\sin20°$. L est la longueur du vérin quand la plateforme est horizontale : elle n'intervient pas dans l'allongement.

### Q15
> [!INDICATION]
> Linéariser z(ϕS) autour de ϕS = 0 : calculer z(0) et dz/dϕS en 0 à partir de la relation de Q14. L'erreur relative se calcule en ϕ = ϕamp.

#### Solution
Pour un petit angle, $\sin\phi_S \approx \phi_S$ (en radians) :

$$\boxed{z(t) \approx R\,\phi_S(t)}$$

L'erreur est maximale au bout du débattement, $\phi_{amp} = 20° = 0{,}3491$ rad, où $\sin20° = 0{,}3420$ :

$$\left|\frac{z_{exact}-z_{approche}}{z_{exact}}\right| = \frac{0{,}3491-0{,}3420}{0{,}3420}$$

$$\boxed{\left|\frac{z_{exact}-z_{approche}}{z_{exact}}\right| \approx 2{,}1\ \%}$$

> [!PIEGE]
> Convertir l'angle en radians avant de comparer $\sin\phi_S$ et $\phi_S$ ; l'erreur se calcule au pire cas, donc à 20°.

### Q16
> [!INDICATION]
> Dériver la relation linéarisée de Q15 par rapport au temps.

#### Solution
$$\boxed{\dot{z} = R\,\dot{\phi_S}}$$

Exigence Id « 1.3.2.2 » : 25°/s, soit 0,436 rad/s :

$$\boxed{\dot{z}_{max} = 0{,}3\times0{,}436 \approx 0{,}13\ \text{m/s} = 131\ \text{mm/s}}$$

### Q17
> [!INDICATION]
> Dans le tableau 2, quelles sont les deux grandeurs à comparer aux résultats de Q14 et Q16 (course, vitesse maxi) ?

#### Solution
Il faut une course ≥ 205 mm et une vitesse maxi ≥ 131 mm/s. Course : seuls les vérins 5 et 6 (250 mm) conviennent. Vitesse : 210 mm/s et 420 mm/s conviennent tous deux.

$$\boxed{\text{Vérin 5 (course 250 mm, vitesse maxi 210 mm/s) ; le vérin 6 convient aussi}}$$

Le vérin 5 est préférable : son pas plus petit donne plus d'effort axial pour le même couple moteur et une meilleure résolution.

> [!METHODE]
> Choix dans un catalogue : éliminer d'abord sur le critère le plus contraignant (ici la course), puis départager les modèles restants sur un critère secondaire (effort, résolution).

## Partie IV — Pilotage des vérins de roulis

Asservissement en position d'un vérin électrique : chaîne d'énergie (Q18), modèle du moteur par TEC (Q19–Q20), identification graphique (Q21), gains de la chaîne de mesure (Q22, Q24–Q25), puis réglage du correcteur (P puis avance de phase) au regard du tableau 3 (dépassement nul, BP à −6 dB ≥ 15 Hz, erreur statique ≤ 2 mm). **Rappel de cours** : FTBO/FTBF ; forme canonique du 2nd ordre $H(p) = \frac{G}{1+\frac{2\xi}{\omega_0}p+\frac{p^2}{\omega_0^2}}$ ; pour ξ = 1, $|H(j\omega)| = \frac{1}{1+(\omega/\omega_0)^2}$ donc la bande passante à −6 dB vaut $\omega_0/2\pi$ ; erreur statique due à une perturbation constante de couple : $\varepsilon_\infty = -K_2 C_{r0}/G$ ; codeur incrémental à 2 voies en quadrature : 4 fronts comptés par période de fentes ; vis à billes 1 filet de pas p : $z = \frac{p}{2\pi}\theta$ ; correcteur à avance de phase $C(p) = K\frac{1+\tau p}{1+a\tau p}$ (a < 1) qui « compense » un pôle de la chaîne directe.

> [!METHODE]
> Dans un asservissement avec intégrateur dans la chaîne directe (1/p), l'erreur statique de poursuite d'un échelon de position est nulle : seule une perturbation (couple résistant) crée une erreur statique, égale à $-K_2 C_{r0}$ après normalisation.

### Q18
> [!INDICATION]
> Suivre la chaîne d'énergie de la figure 13 et du DR3 : quels blocs manque-t-il entre le 24 V continu et la plateforme déplacée, et quelles énergies écrire dans chaque case ?

> [!INDICATION]
> Chaîne d'énergie : ALIMENTER, DISTRIBUER, CONVERTIR, TRANSMETTRE, AGIR. Chaîne d'information : ACQUÉRIR, TRAITER, COMMUNIQUER. Quel composant de la figure 13 réalise chaque fonction laissée en pointillés ?

#### Solution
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

### Q19
> [!INDICATION]
> Écrire l'énergie cinétique de l'ensemble en mouvement : deux rotors (JV) + la plateforme en rotation (J1, ϕ̇S = KR ωm). Quelles puissances reste-t-il (poids, liaisons parfaites, frottement visqueux, couples moteurs et résistants) ?

#### Solution
$$T = \frac{1}{2}(2J_V + J_1K_R^2)\omega_m^2$$

TEC : $\frac{dT}{dt} = \sum P$, avec $\omega_{ma} = -\omega_m$ et $\omega_{mb} = \omega_m$ : $P_{couples} = \left[(C_{mb}+C_{rb})-(C_{ma}+C_{ra})\right]\omega_m$, $P_{frottement} = -2f_v\omega_m^2$, $P_{pesanteur} = 0$ (G sur l'axe de roulis) :

$$\boxed{(2J_V + J_1K_R^2)\dot{\omega}_m + 2f_v\omega_m = (C_{mb}+C_{rb})-(C_{ma}+C_{ra})}$$

> [!PIEGE]
> Le moteur a tourne à $-\omega_m$ : la puissance de ses couples est $-(C_{ma}+C_{ra})\,\omega_m$. C'est le moteur b qui tourne à $+\omega_m$.

### Q20
> [!INDICATION]
> Partir de l'équation du vérin seul donnée dans l'énoncé, passer en Laplace (conditions initiales nulles), et isoler Ωm/Cm puis θm/Ωm.

#### Solution
$$\boxed{H_1(p) = \frac{\Omega_m(p)}{C_m(p)+C_r(p)} = \frac{1}{J_{eq}p+f_v}}$$

$$\boxed{H_2(p) = \frac{\theta_m(p)}{\Omega_m(p)} = \frac{1}{p}}$$

### Q21
> [!INDICATION]
> En régime stabilisé, que devient l'équation du vérin seul ? La figure 15 donne ωm en fonction de i : les points s'alignent sur une droite. Relier sa pente et son abscisse à l'origine à Kt, fv et Cr.

#### Solution
$f_v\omega_m = K_t i + C_r$ → $\omega_m = \frac{K_t}{f_v}i + \frac{C_r}{f_v}$ : droite de pente $K_t/f_v$ qui coupe l'axe des abscisses en $i_0 = -C_r/K_t$. Points lus : (1,4 A ; 12 rad/s), (2,1 A ; 50 rad/s), (3,6 A ; 123 rad/s).

$$\frac{K_t}{f_v} \approx \frac{123-12}{3{,}6-1{,}4} \approx 50\ \text{rad/s par ampère}$$

$$\boxed{f_v \approx \frac{0{,}69}{50} \approx 0{,}014\ \text{N·m·s/rad}}$$

$$i_0 \approx 1{,}4 - \frac{12}{50} \approx 1{,}16\ \text{A}$$

$$\boxed{C_r = -K_t i_0 \approx -0{,}8\ \text{N·m}}$$

(même ordre de grandeur que le $C_{r0} = -1$ N·m retenu ensuite par l'énoncé).

> [!PIEGE]
> Lire les axes : la figure 15 porte i en abscisse et ωm en ordonnée. Le moteur ne démarre qu'au-delà de $i_0$ : c'est la signature du couple résistant.

### Q22
> [!INDICATION]
> Un tour de vis (2π rad) translate la tige de p = 3 mm : quel est le gain KVE (m/rad) ?

#### Solution
$$\boxed{K_{VE} = \frac{p}{2\pi} = \frac{3\times10^{-3}}{2\pi} \approx 4{,}77\times10^{-4}\ \text{m/rad}}$$

### Q23
> [!INDICATION]
> Deux voies en quadrature = 4 fronts par période ; le diagramme d'état incrémente Nmes à chaque front dans le sens direct. Quelles valeurs prend Nmes sur [0;0,03] s (fronts toutes les 0,0025 s) ?

#### Solution
Le sens du comptage dépend de la garde (état de l'autre voie au moment du front) :

- vers « Incrémentation » : B↑ si A = 1, A↑ si B = 0, A↓ si B = 1, B↓ si A = 0, soit **A en avance sur B** : **mesure 2** de la figure 16 ;
- vers « Décrémentation » : A↑ si B = 1, A↓ si B = 0, B↑ si A = 0, B↓ si A = 1, soit **B en avance sur A** : **mesure 1**.

Sur le DR4, A vaut 1 sur [0 ; 0,005], [0,01 ; 0,0175] et [0,0225 ; 0,0275] ; B vaut 1 sur [0,0025 ; 0,0075], [0,0125 ; 0,015] et [0,02 ; 0,025] :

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

> [!PIEGE]
> Ne pas incrémenter mécaniquement à chaque front : la garde change à l'inversion du sens, et le compteur peut devenir négatif.

### Q24
> [!INDICATION]
> 256 fentes, 2 voies, 4 fronts comptés par période : combien d'impulsions par tour, et quel gain en impulsions/rad ?

> [!INDICATION]
> Un tour = 2π rad ; le gain Kcap s'exprime en impulsions par radian (le compteur Nmes est un nombre d'impulsions).

#### Solution
$$\boxed{K_{cap} = \frac{4\times256}{2\pi} = \frac{1024}{2\pi} \approx 163\ \text{imp/rad}}$$

### Q25
> [!INDICATION]
> Exprimer Nmes en fonction de z (via θm), puis écrire εN = Ncons − Nmes et imposer la proportionnalité à zc − z.

#### Solution
$N_{mes} = K_{cap}\theta_m = \frac{K_{cap}}{K_{VE}}z$ ; $\varepsilon_N = K_Az_c - \frac{K_{cap}}{K_{VE}}z$ est proportionnel à $z_c - z$ ssi $K_A = K_{cap}/K_{VE}$ :

$$\boxed{K_A = \frac{1024/(2\pi)}{3\times10^{-3}/(2\pi)} = \frac{1024}{3\times10^{-3}} \approx 3{,}41\times10^{5}\ \text{imp/m}}$$

### Q26
> [!INDICATION]
> Écrire la FTBO du schéma de la figure 17 avec C = KP, puis la FTBF et le transfert Z/Cr, et normaliser le dénominateur à 1 en p = 0.

#### Solution
FTBO $= \frac{5{,}5K_P}{p(1+0{,}017p)}$ ;

$$Z = \frac{5{,}5K_P Z_c + 0{,}055 C_r}{0{,}017p^2 + p + 5{,}5K_P}$$

d'où :

$$\boxed{K_1 = 1}$$

$$\boxed{K_2 = \frac{0{,}01}{K_P}\ \text{m/(N·m)}}$$

$$\boxed{\omega_0 = \sqrt{323{,}5K_P} \approx 18{,}0\sqrt{K_P}\ \text{rad/s}}$$

$$\boxed{\xi = \frac{1{,}635}{\sqrt{K_P}}}$$

> [!PIEGE]
> L'intégrateur de la FTBO fait K1 = 1 exactement (pas de conversion à prévoir) ; ne pas normaliser le dénominateur par (1 + 5,5KP) au lieu de 5,5KP.

### Q27
> [!INDICATION]
> « Dépassement nul » signifie quel amortissement ? Traduire ξ ≥ 1 avec l'expression de ξ trouvée en Q26.

#### Solution
$$\xi \geq 1 \ \Rightarrow\ \frac{1{,}635}{\sqrt{K_P}} \geq 1$$

$$\boxed{K_P \leq 2{,}67}$$

### Q28
> [!INDICATION]
> Bande passante à −6 dB : résoudre |H(jωB)| = 1/2. À ξ = 1, que vaut ωB ? Comparer à 15 Hz avec le ω0 maximal autorisé par Q27.

#### Solution
À ξ = 1 : $|H| = \frac{1}{1+u^2}$ ($u = \omega/\omega_0$), donc $|H| = 1/2$ donne $u = 1$ et $f_B = \omega_0/2\pi$. Au plus $\omega_0 \approx 29{,}4$ rad/s (KP = 2,67) :

$$f_B \leq \frac{29{,}4}{2\pi} \approx 4{,}7\ \text{Hz} < 15\ \text{Hz}$$

$$\boxed{\text{Non : la condition d'amortissement ne satisfait pas la rapidité}}$$

### Q29
> [!INDICATION]
> Avec C_r = C_{r0} = −1 N·m constant, l'erreur statique vaut ε∞ = −K2·C_{r0} (l'intégrateur annule l'erreur de poursuite). Imposer ε∞ ≤ 2 mm.

> [!INDICATION]
> Attention aux unités : 2 mm = 2×10⁻³ m et K2 est en m/(N·m) ; C_{r0} = −1 N·m est la valeur fixée dans l'énoncé juste au-dessus de la question.

#### Solution
$$\varepsilon_\infty = \frac{0{,}01}{K_P} \leq 2\times10^{-3}\ \text{m}$$

$$\boxed{K_P \geq 5}$$

> [!METHODE]
> Avec un correcteur P seul, amortissement (KP ≤ 2,67) et précision (KP ≥ 5) sont contradictoires → il faut un correcteur à avance de phase (Q30), qui « découple » la constante de temps du variateur.

### Q30
> [!INDICATION]
> Avec C(p) = KAP(1+τp)/(1+aτp), τ = 0,017 s : montrer que le zéro du correcteur compense exactement le pôle du variateur dans la FTBO. Quelles sont alors ω0 et ξ de la FTBF ?

> [!INDICATION]
> « Le plus rapide sans dépassement » = ξ = 1, et BP(−6 dB) = 15 Hz donne ω0 = 2π×15. En déduire KAP puis a.

#### Solution
FTBO $= \frac{5{,}5K_{AP}}{p(1+a\tau p)}$ ; FTBF $= \frac{1}{1+\frac{p}{5{,}5K_{AP}}+\frac{a\tau p^2}{5{,}5K_{AP}}}$ ; ξ = 1 → $\omega_0 = 11K_{AP}$ ; $f_B = 15$ Hz → $\omega_0 = 94{,}25$ rad/s :

$$\boxed{K_{AP} = \frac{94{,}25}{11} \approx 8{,}6}$$

$$\boxed{a = \frac{5{,}5K_{AP}}{\omega_0^2\tau} \approx 0{,}31}$$

### Q31
> [!INDICATION]
> Sur le DR5 : lire le dépassement sur la réponse indicielle, la valeur finale (erreur statique) et la fréquence où le gain vaut −6 dB sur le Bode. Quelle non-linéarité du variateur le modèle linéaire ignore-t-il ?

#### Solution
DR5 : réponse indicielle monotone, sans dépassement ; valeur finale voisine de 0,049 m, soit une erreur statique d'environ 1 mm < 2 mm (valeur attendue $0{,}01/K_{AP} \approx 1{,}2$ mm avec $C_{r0} = -1$ N·m) ; Bode : gain = −6 dB vers 95 rad/s (axe en rad/s), soit ≈ 15 Hz → **les trois exigences du tableau 3 sont validées**, la rapidité tout juste. Non-linéarité à ajouter : une **saturation** (vitesse du moteur, donc tension et courant du variateur). Justification : la vitesse simulée de la tige atteint environ 1,75 m/s, alors que les vérins du catalogue ne dépassent pas 0,21 m/s (0,42 m/s avec le pas de 5 mm) ; la réponse réelle sera donc plus lente que celle du modèle linéaire.

> [!PIEGE]
> Sur le Bode, la bande passante à −6 dB se lit au gain −6 dB (et non −3 dB) : c'est la lecture demandée par le tableau 3 ; à ξ = 1 elle vaut exactement ω0/2π.

#### Compléments de cours — Asservissement en position du vérin (Q18–Q31)

- **Chaîne d'énergie** : transformateur (220 V~ → 24 V=) → variateur (hacheur) → moteur (couple $C_m = K_t i$) → vis-écrou ($z = \frac{p}{2\pi}\theta_m$) → tige ; la mesure de position passe par le codeur incrémental (2 voies, 256 fentes, 4 fronts/période → 1024 impulsions/tour) et la carte E/S.
- **Modèle du moteur** : TEC sur l'ensemble en mouvement → $J_{eq}\dot\omega_m + f_v\omega_m = C_m + C_r$, d'où $H_1(p) = \frac{1}{J_{eq}p+f_v}$ et $H_2(p) = \frac{1}{p}$.
- **Identification en régime stabilisé** : $f_v\omega_m = K_t i + C_r$ → droite $\omega_m(i)$ de pente $K_t/f_v$ et d'abscisse à l'origine $i_0 = -C_r/K_t$ ; ici $f_v \approx 0{,}014$ N·m·s/rad et $C_r \approx -0{,}8$ N·m.
- **Gains de la chaîne de mesure** : $K_{VE} = \frac{p}{2\pi}$, $K_{cap} = \frac{4N_{fentes}}{2\pi}$, et $K_A = \frac{K_{cap}}{K_{VE}}$ pour que l'écart $\varepsilon_N$ soit proportionnel à $z_c - z$.
- **Mise en forme de la FTBF** : avec $C(p) = K_P$, $Z = \frac{K_1 Z_c + K_2 C_r}{1+\frac{2\xi}{\omega_0}p+\frac{p^2}{\omega_0^2}}$ avec $K_1 = 1$, $K_2 = \frac{0{,}01}{K_P}$, $\omega_0 \approx 18\sqrt{K_P}$, $\xi \approx \frac{1{,}635}{\sqrt{K_P}}$.
- **Exigences du tableau 3** : dépassement nul → $\xi \geq 1$ → $K_P \leq 2{,}67$ ; BP à −6 dB ≥ 15 Hz impossible avec ce seul réglage (≈ 4,7 Hz max) ; erreur statique ≤ 2 mm → $K_P \geq 5$ (à cause de $C_{r0} = -1$ N·m) — d'où le correcteur à avance de phase $C(p) = K_{AP}\frac{1+\tau p}{1+a\tau p}$ qui compense le pôle $1+\tau p$ de la FTBO : à ξ = 1 et BP = 15 Hz, $K_{AP} \approx 8{,}6$ et $a \approx 0{,}31$.

## Conclusion

### Q32
> [!INDICATION]
> Relire l'énoncé de la conclusion : quelles étapes ont été menées (justification de l'exigence, architecture, modèle + identification, commande) ? Que reste-t-il pour valider le simulateur ?

#### Solution
Étapes menées : justification de l'exigence Id « 1.3.2 » (partie II), choix d'architecture et de composants (partie III), modèle de connaissance et identification (partie IV : TEC, H1/H2, Kt, fv, Cr, codeur), conception partielle de la commande (asservissement, correcteur à avance de phase, validation en simulation DR5). Il reste : les **essais sur prototype réel** et la comparaison performances **attendues (CdC, figure 4) / simulées (DR5) / mesurées** ; la caractérisation des écarts restants (erreur statique, temps de réponse, dépassement, bande passante, efforts parasites de l'hyperstatisme) ; la validation des autres exigences (sécurité Id « 2 », ergonomie, acquisition, effort au guidon 1.4, tangage, lacet) ; des essais utilisateurs (seuils de perception) et une étude de robustesse (incertitudes sur Jeq, fv, Cr).

## Bilan

**Méthodes à retenir** :

- Cinématique circulaire en base polaire (Q1–Q2) : $\vec{V} = \rho\dot\theta\vec{e_\theta}$, $\vec{\Gamma} = -\frac{V^2}{\rho}\vec{e_r}$ ; TMD en un point de la droite de contact (Q3–Q4) → $\tan\phi = -\frac{V^2}{\rho g}$ (inclinaison vers l'intérieur du virage) ; adhérence de Coulomb (Q6) → $V_{max} = \sqrt{f\rho g}$.
- Lecture de courbes expérimentales pondérées (Q7–Q8) ; compromis physique/visuel et traduction en débattement (Q9–Q10) : $\Delta\phi = \frac{\phi_{global}}{1+g}$.
- Degré d'hyperstatisme (Q12) : $h = \sum u_i - 6(n-1) + m_u$ avec l'inventaire des liaisons ; réduction à 0 en remplaçant les liaisons linéaires rectilignes de la liaison de symétrie par des liaisons sphère-plan (Q13) ; relation vérin/angle (Q14) : $z = R\sin\phi_S$, linéarisée en $z \approx R\phi_S$ (Q15–Q16), choix de composant par comparaison course/vitesse (Q17).
- Chaîne d'énergie et TEC (Q18–Q19) ; fonctions de transfert (Q20) ; identification sur droite de régime stabilisé (Q21) ; gains de la chaîne de mesure (Q22, Q24–Q25) : $K_{VE} = p/2\pi$, $K_{cap} = 4N_{fentes}/2\pi$, $K_A = K_{cap}/K_{VE}$.
- Asservissement du 2nd ordre (Q26–Q30) : forme canonique, $\xi \geq 1$ pour un dépassement nul, $f_{B,-6dB} = \omega_0/2\pi$ à ξ = 1, erreur statique de perturbation $\varepsilon_\infty = -K_2C_{r0}$ ; correcteur à avance de phase qui compense le pôle $1+\tau p$ de la FTBO → $K_{AP} \approx 8{,}6$, $a \approx 0{,}31$. Non-linéarité à ajouter : saturation, la vitesse simulée dépassant largement celle du vérin (Q31).

**Pré-requis à revoir** : base polaire et dérivations, TRD/TMD/TEC, loi de Coulomb, comptage d'hyperstatisme, linéarisation, FTBO/FTBF et forme canonique du 2nd ordre, bande passante, correcteurs (P, avance de phase), capteurs (codeur incrémental) et vis-écrou.

**Questions classiques transposables** : Q4 (angle de roulis en virage), Q6 (vitesse limite d'adhérence), Q12 (hyperstatisme), Q14–Q16 (relation vérin/angle et linéarisation), Q26–Q30 (réglage d'un asservissement du 2nd ordre), Q24–Q25 (gains d'un codeur et de l'adaptateur).

**Lectures graphiques** : les valeurs tirées des figures 6, 7, 9, 15 et du DR5 sont données à la précision du tracé ; les types de liaisons de la figure 11 et le sens de la flèche de l'axe 3 (DR1) sont à contrôler sur le schéma du sujet.

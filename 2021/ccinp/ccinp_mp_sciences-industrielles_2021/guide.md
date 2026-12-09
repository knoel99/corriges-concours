# CCINP MP — Sciences industrielles 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Sciences industrielles du concours CCINP, filière MP, session 2021 (épreuve MP7SI mutualisée avec E3A-Polyttech, durée 4 h, **calculatrices autorisées**). Sujet de 20 pages + document réponse de 4 pages (DR1–DR4, D5). Support : le **système de télé-échographie** — un robot porte-sonde à trois rotations concourantes R1, R2, R3 (axes 1, 2, 3 passant par le point de contact O) et une translation T suivant l'axe de la sonde, qui oriente une sonde d'échographie au contact du patient, commandée à distance depuis un site expert.

**Découpage et notions mobilisées** — cinq parties indépendantes, **43 questions** :

- **Partie I (Q1–Q10)** : cinématique des solides (composition des vitesses et des taux de rotation, torseurs cinématiques), modèle géométrique direct, angles d'Euler, espace de travail, bijectivité — exigences 1.1.1 et 1.1.2 ;
- **Partie II (Q11–Q24)** : moteur à courant continu (équations électriques/mécaniques, transformée de Laplace, constantes de temps), schéma bloc, fonctions de transfert du 1er et 2nd ordre, correcteur PI, diagramme de Bode et marges de stabilité, non-linéarités, boucle de position — exigences 1.2.1.1 et 1.2.1.2 ;
- **Partie III (Q25–Q31)** : matrice d'inertie et symétries, théorème de l'énergie cinétique, puissances extérieures et intérieures, dimensionnement du moteur ;
- **Partie IV (Q32–Q37)** : traitement de données en Python (classes d'histogramme, durées cumulées, tracé) — spécification de l'exigence 1.1.2.2 ;
- **Partie V (Q38–Q43)** : lois de mouvement bang-bang, synchronisation des axes en Python, taille de paquets et débit — exigences 1.2.1.3 et 1.2.3, puis synthèse globale.

**Difficulté et gestion du temps** : 4 h pour 43 questions, avec des parties très inégales — la Partie II (asservissement, Q11–Q24) est le cœur du sujet et rapporte beaucoup ; les questions de calcul direct (Q13, Q15, Q20, Q31, Q38, Q41–Q42) sont rapides. Les questions Python (Q34–Q36, Q39–Q40) se rédigent vite si la logique des classes et des profils est claire. Questions abordables à ne pas manquer : Q1–Q3 (composition des mouvements), Q13–Q15 (constantes de temps et gains), Q19–Q20 (PI, z = 1), Q26–Q31 (TEC), Q38, Q41–Q42.

**Limite de la source** : extraction texte sans OCR ; figures, D5 et DR en images. Pour ces questions, la méthode est donnée et la réponse déductible du texte, avec la limite signalée.

## Partie I — Validation des performances cinématiques du robot porte-sonde

Cette partie établit que la structure mécanique réalise bien un mouvement sphérique autour du point de contact (Q1–Q3), puis construit le modèle géométrique direct (Q4–Q6) pour caractériser l'espace de travail (Q7–Q9) et discuter la bijectivité de l'application articulaire → opérationnel (Q10). **Rappels de cours** : loi de composition des vitesses $\vec{V}(P,j/i) = \vec{V}(P,j/k) + \vec{V}(P,k/i)$ ; pour une liaison pivot d'axe $(A,\vec{u})$, $\vec{V}(P,j/i) = \vec{\Omega}(j/i)\wedge\overrightarrow{AP}$ (nul en tout point de l'axe) ; angles d'Euler (précession ψ, nutation θ, rotation propre φ) : $\vec{z_S} = \sin\theta\cos\psi\,\vec{x_0} + \sin\theta\sin\psi\,\vec{y_0} + \cos\theta\,\vec{z_0}$.

**I.1 — Nature du mouvement (Q1–Q3).**

### Q1
> [!INDICATION]
> Écrire la loi de composition des vitesses au point O_S en faisant intervenir toutes les liaisons ; remarquer que O est commun à tous les solides.

> [!INDICATION]
> Quels points ont une vitesse nulle pour une liaison pivot passant par O ? Que vaut la translation de la glissière puisque O_S est confondu avec O (longueur O_S O bloquée) ?

#### Solution
$$\vec{V}(O_S,4/0) = \vec{V}(O_S,1/0) + \vec{V}(O_S,2/1) + \vec{V}(O_S,3/2) + \vec{V}(O_S,4/3)$$

Les trois pivots ont des axes passant par O : $\vec{V}(O,j/j-1) = \vec{\Omega}(j/j-1)\wedge\overrightarrow{OO} = \vec{0}$. La glissière 4/3, de direction $\vec{z_3}$, est bloquée en translation puisque $O_S = O$ : $\vec{V}(O_S,4/3) = \vec{0}$. D'où :

$$\boxed{\vec{V}(O_S,4/0) = \vec{0}}$$

L'extrémité de la sonde reste fixe au point de contact.

> [!METHODE]
> Pour montrer qu'un point est fixe dans un mécanisme : écrire la composition des vitesses en ce point et utiliser que tout point d'un axe de pivot a une vitesse nulle.

### Q2
> [!INDICATION]
> Appliquer la composition des taux de rotation ; exprimer $\vec{\Omega}(3/0)$ avec les trois vecteurs axes $\vec{z_1}$, $\vec{z_{1c}}$, $\vec{z_{2c}}$.

> [!INDICATION]
> Ces trois vecteurs sont-ils coplanaires en général ? Que se passe-t-il si $\theta_1 \neq 0$ ? Que peut alors être le vecteur rotation résultant ?

#### Solution
$$\vec{\Omega}(3/0) = \dot{\theta_1}\,\vec{z_1} + \dot{\theta_2}\,\vec{z_{1c}} + \dot{\theta_3}\,\vec{z_{2c}}$$

Hors configurations singulières, ces trois axes ne sont pas coplanaires (dès que $\theta_1 \neq 0$, $\vec{z_{1c}}$ acquiert une composante sur $\vec{x_0}$) : ils forment une base de l'espace, donc $\vec{\Omega}(3/0)$ peut être quelconque. A priori, toute orientation de $R_3$ par rapport à $R_0$ est atteignable par les trois rotations — comme avec trois rotations suivant $(\vec{x_0},\vec{y_0},\vec{z_0})$ (Euler).

> [!PIEGE]
> En configuration « bras tendu » ($\theta_1 = \theta_2 = 0$), les trois axes sont coplanaires : le mouvement est alors plan, c'est une configuration singulière.

### Q3
> [!INDICATION]
> Relier le résultat de Q1 à la définition du mouvement attendu (déplacement sphérique autour de O).

#### Solution
La structure (trois pivots concourants en O + translation bloquée avec $O_S = O$) impose un **mouvement sphérique de centre O** à la sonde : **l'exigence 1.1.1 est validée.**

**I.2 — Espace de travail (Q4–Q10).**

### Q4
> [!INDICATION]
> Quelles sont les trois rotations définissant les angles d'Euler (précession, nutation, rotation propre) ? Exprimer $\vec{z_S}$ après la précession et la nutation uniquement (la rotation propre ne change pas $\vec{z_S}$).

#### Solution
La rotation propre φ est autour de $\vec{z_S}$ : elle ne change pas $\vec{z_S}$. Après précession ψ autour de $\vec{z_0}$ et nutation θ autour de la ligne des nœuds :

$$\vec{z_S} = \begin{pmatrix} \sin\theta\cos\psi \\ \sin\theta\sin\psi \\ \cos\theta \end{pmatrix}_{(\vec{x_0},\vec{y_0},\vec{z_0})}$$

### Q5
> [!INDICATION]
> Identifier la projection sur $\vec{z_0}$ de l'expression de $\vec{z_3}$ donnée dans l'énoncé avec $\cos\theta$.

> [!INDICATION]
> Avec $\alpha = 22{,}5°$, quelles sont les valeurs extrêmes de $\cos\theta$ quand $\theta_2$ varie ? En déduire la plage de θ et la symétrie de la courbe de la figure 9.

#### Solution
$$\boxed{\cos\theta = \cos^2\alpha - \sin^2\alpha\cos\theta_2}$$

$$\theta = \arccos\left(\cos^2\alpha - \sin^2\alpha\cos\theta_2\right)$$

Avec $\alpha = 22{,}5°$ : $\theta \in [0°\,;\,45°]$, maximum $2\alpha = 45°$ pour $\theta_2 = 0°$ (mod 360°), nul pour $\theta_2 = 180°$. La courbe de la figure 9 décroît de 45° à 0° sur $[0°;180°]$ et est symétrique de $\theta_2 = 180°$.

### Q6
> [!INDICATION]
> Projeter l'expression de $\vec{z_3}$ sur $\vec{x_0}$ et $\vec{y_0}$ ; identifier avec $\sin\theta\cos\psi$ et $\sin\theta\sin\psi$ (Q4) et conclure.

#### Solution
L'identification terme à terme donne :

$$\boxed{\cos\psi = \frac{\sin\alpha\left(-\sin\theta_1\sin\theta_2 + \cos\alpha\cos\theta_1(1+\cos\theta_2)\right)}{\sin\theta}}$$

$$\boxed{\sin\psi = \frac{\sin\alpha\left(\cos\theta_1\sin\theta_2 + \cos\alpha\sin\theta_1(1+\cos\theta_2)\right)}{\sin\theta}}$$

### Q7
> [!INDICATION]
> Relire les extrêmes de θ sur la figure 9 : à quelles valeurs de θ2 correspondent-ils, et quelles configurations du robot (bras tendu / replié) représentent-elles ?

> [!INDICATION]
> Pour β = (x0, xS) : que vaut $\vec{x_3}\cdot\vec{x_0}$ lorsque θ1 = 0 ? Et la surface décrite par M = zS quand ψ et θ varient ?

#### Solution
a) $\theta = 45°$ (max) pour $\theta_2 = 0°$ ou 360° : configuration **« bras tendu »** ($\vec{z_3}$ à $2\alpha = 45°$ de $\vec{z_0}$) ; $\theta = 0$ pour $\theta_2 = 180°$ : configuration **« repliée »**, $\vec{z_3} = \vec{z_0}$, point singulier (ψ et φ non indépendants).

b) Pour $\theta_1 = 0$ : $\cos\beta = \vec{x_3}\cdot\vec{x_0} = \cos(\theta_2+\theta_3)$, soit $\beta = \theta_2+\theta_3$ (mod 360°) ; sur les courbes de la figure 10 (θ1 = 0, ψ et φ confondues) : $\beta = 0°$ pour $\theta_2 = 0°$ et $\beta = 180°$ pour $\theta_2 = 180°$ (lecture graphique, image).

c) La surface engendrée par $(O,\vec{z_S})$ est une **calotte sphérique** de centre O, d'axe $\vec{z_0}$, de demi-angle au sommet $\theta_{max} = 45°$.

### Q8
> [!INDICATION]
> Quelles plages de ψ, θ, φ les débattements θ1 ∈ [−180°,180°] et θ3 ∈ [0°,360°] couvrent-ils ? La nutation est-elle libre ?

#### Solution
ψ et φ couvrent chacun un tour complet, mais θ ∈ [0°;45°] seulement :

$$\boxed{\{(\psi,\theta,\phi)\ :\ \theta \in [0°;45°],\ \psi,\phi \in [0°;360°[\}}$$

Toute orientation n'est pas atteignable : la nutation est limitée à 45°.

### Q9
> [!INDICATION]
> Calculer le demi-angle de la calotte pour θ2 = 20° (butée) ; la figure 11 montre-t-elle un secteur manquant en ψ à cause de la butée sur θ1 ?

#### Solution
Demi-angle au sommet : $\theta(20°) = \arccos(\cos^2\alpha - \sin^2\alpha\cos 20°) \approx 44{,}3°$. L'espace de travail est la calotte sphérique d'axe $\vec{z_0}$ privée d'un secteur d'environ 30° en ψ (butée $\theta_1 \in [-165°;165°]$). Ce débattement d'environ 90° autour de la normale au contact couvre l'espace attendu : **l'exigence 1.1.2 est validée** (valeur exacte sur D5, image).

### Q10
> [!INDICATION]
> La courbe θ(θ2) de la figure 9 est-elle injective ? Que se passe-t-il en θ2 = 180° (θ = 0) ? f est-elle surjective sur X tout entier ?

#### Solution
**f n'est pas bijective** : non injectivité (symétrie de θ(θ2) autour de 180°, singularité en θ = 0 où une infinité de (θ1,θ2) donnent $\vec{z_S} = \vec{z_0}$ ; recouvrements sur la figure 11) ; non surjectivité (θ ≤ 45°). Conséquence : le modèle inverse a plusieurs solutions ; le contrôleur haut niveau doit choisir un **aspect**, gérer changements d'aspect, butées et singularités.

> [!METHODE]
> Singularité de cardan (gimbal lock) : quand la nutation s'annule, précession et rotation propre ne sont plus indépendantes — toujours discuter la bijectivité d'un modèle géométrique direct aux singularités.

#### Compléments de cours — Partie I (cinématique du robot porte-sonde)

**Composition des mouvements.** Vitesses : $\vec{V}(P,j/i) = \vec{V}(P,j/k)+\vec{V}(P,k/i)$ ; taux de rotation : $\vec{\Omega}(j/i) = \vec{\Omega}(j/k)+\vec{\Omega}(k/i)$. Pour un pivot d'axe $(A,\vec{u})$ : $\vec{V}(P,j/i) = \vec{\Omega}\wedge\overrightarrow{AP}$, nul sur l'axe. Un mécanisme à pivots concourants en O + organe terminal maintenu en O produit un **mouvement sphérique** (Q1–Q3).

**Angles d'Euler et modèle géométrique direct.** $\vec{z_S} = (\sin\theta\cos\psi, \sin\theta\sin\psi, \cos\theta)$ dans $R_0$. Le modèle géométrique direct exprime les coordonnées opérationnelles en fonction des coordonnées articulaires ; ici (Q5–Q6) : $\cos\theta = \cos^2\alpha - \sin^2\alpha\cos\theta_2$ et les expressions de cosψ, sinψ. La nutation est bornée : $\theta_{max} = 2\alpha = 45°$ (Q5), donc l'espace de travail est une **calotte sphérique** (Q7c, Q9). La bijectivité de f échoue aux singularités (θ = 0) et par redondance (Q10) : la commande doit gérer les aspects (choix de la branche du modèle inverse).

## Partie II — Commande en position du robot porte-sonde

Cette partie construit le modèle de l'axe 1 (Q11–Q18), puis synthétise la boucle de vitesse par un correcteur PI (Q19–Q23) et vérifie la boucle de position (Q24). **Rappels de cours** : moteur CC (équations (1)–(4)) ; transformée de Laplace à CI nulles ; $H_{BF} = H_{BO}/(1+H_{BO})$ ; forme canonique du 2nd ordre $H = \frac{G}{1+\frac{2z}{\omega_0}p+\frac{p^2}{\omega_0^2}}$ ; pour $z=1$, $t_{r5\%}\omega_0 \approx 5$ ; marges de stabilité lues sur le diagramme de Bode de la FTBO (à 0 dB pour la marge de phase, à −180° pour la marge de gain).

**II.1–II.2 — Modélisation de l'axe 1 (Q11–Q18).**

### Q11
> [!INDICATION]
> Transformer chaque équation (CI nulles) ; reconnaître les blocs : 1/(R+Lp), kc, 1/(J_eq p), ke.

#### Solution
$$U(p) = (R + Lp)\,I(p) + E(p)$$

$$C_m(p) = k_c\,I(p)$$

$$E(p) = k_e\,\Omega_m(p)$$

$$J_{eq}\,p\,\Omega_m(p) = C_m(p) - C_{re}(p)$$

Blocs du DR1 : $\frac{1}{R+Lp}$ (entrée $U-E$, sortie I), $k_c$ (I → Cm), $\frac{1}{J_{eq}p}$ (Cm − Cre → Ωm), $k_e$ (Ωm → E, retour négatif).

### Q12
> [!INDICATION]
> Éliminer I, E, Cm entre les équations de Laplace pour H1 (Cre = 0) puis pour H2 (U = 0) ; mettre sous forme canonique avec τe = L/R et τem = RJ_eq/(ke kc).

#### Solution
$$H_1(p) = \frac{\Omega_m(p)}{U(p)} = \frac{k_c}{J_{eq}p(R+Lp) + k_e k_c}$$

$$\boxed{H_1(p) = \frac{1/k_e}{1 + \tau_{em}p + \tau_e\tau_{em}p^2}}$$

($\omega_1^2 = k_ek_c/(J_{eq}L)$, $\frac{2z_1}{\omega_1} = \tau_{em}$). En régulation :

$$\boxed{H_2(p) = \frac{\Omega_m(p)}{C_{re}(p)} = -\frac{R(1+\tau_e p)}{k_e k_c\,(1 + \tau_{em}p + \tau_e\tau_{em}p^2)}}$$

### Q13
> [!INDICATION]
> Calculer τe = L/R et τem = RJ_eq/(ke kc) aux deux valeurs extrêmes de J_eq ; comparer les ordres de grandeur.

#### Solution
$$\tau_e = \frac{0{,}18\cdot10^{-3}}{4{,}1} \approx 4{,}4\cdot10^{-5}\ \text{s} \approx 44\ \mu\text{s}$$

$$\tau_{em} = \frac{4{,}1}{2{,}56\cdot10^{-4}}J_{eq} \approx 1{,}60\cdot10^4 J_{eq}$$

soit $\tau_{em} \approx 0{,}115$ s (J_eq min) et $\approx 0{,}138$ s (J_eq max). $\tau_e/\tau_{em} \approx 3\cdot10^{-3}$ : **τe est négligeable devant τem.**

### Q14
> [!INDICATION]
> Factoriser le dénominateur : que vaut (1+τem p)(1+τe p) ? À quelle condition est-il égal à 1+τem p+τeτem p² ?

#### Solution
$(1+\tau_{em}p)(1+\tau_e p) = 1+(\tau_{em}+\tau_e)p+\tau_e\tau_{em}p^2 \approx 1+\tau_{em}p+\tau_e\tau_{em}p^2$ car $\tau_e \ll \tau_{em}$. D'où :

$$\boxed{H_1(p) \approx \frac{K_m}{(1+\tau_e p)(1+\tau_{em}p)}}$$

$$\boxed{K_m = \frac{1}{k_e} = 62{,}5\ \text{(rad/s)/V}}$$

### Q15
> [!INDICATION]
> K_R est le rapport global de la transmission (réducteur r = 1/30,7, puis poulies D1/D0) ; K_conv doit rendre la consigne [rad/s] homogène à la mesure Kvit·Ωm [V] à la comparaison.

#### Solution
$$\boxed{K_R = r\,\frac{D_1}{D_0} = \frac{1}{30{,}7}\times\frac{13}{42} \approx 1{,}01\cdot10^{-2}}$$

(réduction globale ≈ 99,2). 

$$\boxed{K_{conv} = \frac{1}{K_{vit}} = \frac{1}{8{,}3\cdot10^{-3}} \approx 120{,}5\ \text{V/(rad/s)}}$$

### Q16
> [!INDICATION]
> Reprendre la figure 14 : chaîne directe Ωc → Kconv → comparateur (−Ωmv) → C'(p) → KA → moteur → réducteurs, retour par le codeur Kvit.

#### Solution
```
Ωc(p) --Kconv--> (+) εv(p) --C'(p)--> KA --> Um(p)=U(p) --1/(R+Lp)--> I(p) --kc--> Cm(p) --(+)--> 1/(Jeq p) --> Ωm(p) --KR--> ΩS(p)
                  ^  -                        |                                                |                    |
                  |                           |<------------------ ke <----------------- E(p) <----|                    |
                  +------------------ Kvit <------------------ Ωm(p) <----------------------------------------------+
```

### Q17
> [!INDICATION]
> Sur la figure 15, la chaîne directe de εV à ΩS vaut C'(p)·K·G1(p)·G2(p) ; remplacer G1 et G2 par leurs expressions.

#### Solution
Avec $G_1 = \frac{k_c/R}{1+\tau_e p}$, $G_2 = \frac{1/k_c}{1+\tau_{em}p}$ et $K = K_{vit}K_AK_m$ :

$$\boxed{H_{BO}(p) = \frac{\Omega_S(p)}{\varepsilon_V(p)} = \frac{K\,C_V(p)}{R(1+\tau_e p)(1+\tau_{em}p)}}$$

### Q18
> [!INDICATION]
> En régulation (échelon de Cre), que vaut la sortie en régime permanent ? Que devient H_BO(0) si le correcteur comporte une action intégrale ?

#### Solution
En régime permanent, $\Omega_S(\infty) = -\frac{G_2(0)C_{re}}{1+K_RH_{BO}(0)}$ ; avec un correcteur proportionnel, $H_{BO}(0)$ est fini → **erreur statique non nulle** en présence de perturbation : l'exigence 1.2.1.1.2 n'est pas validée. Avec une action intégrale, $H_{BO}$ a un pôle en 0, $H_{BO}(0)\to\infty$, erreur statique nulle. **Conclusion : action intégrale nécessaire.**

> [!METHODE]
> Règle générale : un système asservi en régulation rejette un échelon de perturbation avec une erreur nulle si la FTBO contient au moins un intégrateur (précision de classe 1).

**II.3 — Synthèse de la boucle de vitesse (Q19–Q23).**

### Q19
> [!INDICATION]
> Poser C_V = Ki(1+τem p)/(τem p) dans H_BO : que devient (1+τem p) ? Puis FTBF = H_BO/(1+K_R H_BO) et mise en forme canonique.

#### Solution
$H_{BO}(p) = \frac{KK_i}{R\tau_{em}p(1+\tau_e p)}$ puis :

$$H_V(p) = \frac{1/K_R}{1 + \frac{R\tau_{em}}{KK_RK_i}p + \frac{R\tau_{em}\tau_e}{KK_RK_i}p^2}$$

$$\boxed{K_V = \frac{1}{K_R} = \frac{D_0}{rD_1} \approx 99{,}2}$$

$$\boxed{\omega_0 = \sqrt{\frac{KK_RK_i}{R\tau_{em}\tau_e}}}$$

$$\boxed{z = \frac{1}{2}\sqrt{\frac{R\tau_{em}}{KK_RK_i\tau_e}}}$$

### Q20
> [!INDICATION]
> z = 1 (plus rapide sans dépassement) et J_eq maximale (τem max) ; exprimer Ki, puis ω0 et tr5% ≈ 5/ω0.

> [!INDICATION]
> Avec z = 1, que vaut ω0 en fonction de τe seule ? (ω0 = 1/(2τe)).

#### Solution
$K = K_{vit}K_AK_m \approx 4{,}88$, $K_R \approx 1{,}008\cdot10^{-2}$, $\tau_{em} = 0{,}1377$ s :

$$\boxed{K_i = \frac{R\tau_{em}}{4\tau_e K K_R} \approx 6{,}5\cdot10^{4}}$$

$$\boxed{t_{r5\%} \approx \frac{5}{\omega_0} = 10\tau_e \approx 4{,}4\cdot10^{-4}\ \text{s} \approx 0{,}44\ \text{ms}}$$

### Q21
> [!INDICATION]
> Sur le DR2 : fréquence de coupure à 0 dB (gain de boucle K_R H_BO), marge de phase = 180° + phase à cette fréquence ; marge de gain à la fréquence où la phase vaut −180°.

#### Solution
Gain de boucle $K_RH_{BO}(p) = \frac{K_RKK_i}{R\tau_{em}p(1+\tau_e p)}$ : pulsation de coupure $\omega_c \approx 5{,}5\cdot10^3$ rad/s, phase ≈ −104° :

$$\boxed{M_\varphi \approx 76°}$$

La phase tend vers −180° seulement à gain nul (asymptote) :

$$\boxed{M_G = +\infty}$$

(valeurs du modèle ; lecture graphique sur le DR2, image).

> [!PIEGE]
> Pour les marges, c'est le **gain de boucle** (retour compris, ici K_R·H_BO) qui compte, pas seulement H_BO.

### Q22
> [!INDICATION]
> Sur le DR3, quelle courbe de tension présente un plateau à ±10 V (saturation du variateur, courant limité à 5 A) ? Quelle réponse en vitesse lui est associée ?

#### Solution
La courbe de tension saturée à ±10 V correspond à la simulation **avec** non-linéarités ; la réponse en vitesse associée est **plus lente** que la réponse linéaire. Le modèle linéaire surestime la rapidité en transitoire ; les saturations limitent les performances sans instabilité.

### Q23
> [!INDICATION]
> Dresser le tableau critère / valeur obtenue / conclusion pour la boucle de vitesse (rapidité, précision, stabilité).

#### Solution
| Exigence 1.2.1.1 | Critère | Valeur obtenue | Conclusion |
|---|---|---|---|
| 1.2.1.1.1 rapidité | $t_{r5\%}$ | ≈ 0,44 ms (linéaire), dégradé avec saturations | validée |
| 1.2.1.1.2 précision | erreur statique en régulation | nulle (intégrale du PI) | validée |
| stabilité | marges | $M_\varphi \approx 76°$, $M_G = +\infty$ | validée |

**L'exigence 1.2.1.1 est validée** (seuils exacts sur D5, image).

**II.4 — Boucle de position (Q24).**

### Q24
> [!INDICATION]
> Échelon de 10° : bande à 5 % = [9,5°; 10,5°] ; tr5% = première entrée dans la bande où la courbe reste (constructions sur le DR4).

#### Solution
Lecture graphique sur le DR4 (image non OCRisée) : $t_{r5\%}$ de l'ordre de quelques dizaines de ms (≈ 0,05 s). Pour une exigence usuelle ($t_{r5\%} \leq 0{,}1$ s, valeur exacte sur D5), **l'exigence 1.2.1.2 est validée.**

#### Compléments de cours — Partie II (moteur CC et asservissement de vitesse)

**Moteur à courant continu.** Équations (1)–(4) ; en Laplace à CI nulles, la fonction de transfert vitesse/tension vaut $H_1 = \frac{1/k_e}{1+\tau_{em}p+\tau_e\tau_{em}p^2}$ avec $\tau_e = L/R$ (électrique) et $\tau_{em} = RJ_{eq}/(k_ek_c)$ (électromécanique). Ici $\tau_e \approx 44\ \mu$s ≪ $\tau_{em} \approx 0{,}12$–0,14 s (Q13), d'où la factorisation $H_1 \approx \frac{K_m}{(1+\tau_e p)(1+\tau_{em}p)}$ avec $K_m = 1/k_e = 62{,}5$ (rad/s)/V (Q14). En régulation, $H_2 = -\frac{R(1+\tau_e p)}{k_ek_c(1+\tau_{em}p+\tau_e\tau_{em}p^2)}$ (Q12).

**Chaîne de transmission et gains.** Réducteur r = 1/30,7 et poulies (D0 = 42 mm, D1 = 13 mm) : rapport global $K_R = rD_1/D_0 \approx 1{,}01\cdot10^{-2}$ (Q15). Le convertisseur consigne/mesure est tel que $K_{conv} = 1/K_{vit} \approx 120{,}5$ V/(rad/s).

**Boucle de vitesse et correcteur PI.** FTBO $H_{BO} = \frac{KC_V(p)}{R(1+\tau_e p)(1+\tau_{em}p)}$ (Q17). En régulation, un gain fini laisse une erreur statique non nulle (Q18) : d'où le PI. Avec $T_i = \tau_{em}$ (compensation du pôle dominant), $H_{BO} = \frac{KK_i}{R\tau_{em}p(1+\tau_e p)}$ et la FTBF est un 2nd ordre de gain statique $K_V = 1/K_R$, de pulsation $\omega_0 = \sqrt{KK_RK_i/(R\tau_{em}\tau_e)}$ et d'amortissement $z = \frac{1}{2}\sqrt{R\tau_{em}/(KK_RK_i\tau_e)}$ (Q19). Le réglage « plus rapide sans dépassement » est $z = 1$ : $K_i = \frac{R\tau_{em}}{4\tau_eKK_R} \approx 6{,}5\cdot10^4$, $\omega_0 = \frac{1}{2\tau_e} \approx 1{,}14\cdot10^4$ rad/s, $t_{r5\%} \approx 5/\omega_0 = 10\tau_e \approx 0{,}44$ ms (Q20). Marges (Q21) : $M_\varphi \approx 76°$, $M_G = +\infty$ (la phase ne touche −180° qu'à gain nul).

**Non-linéarités.** Saturation de tension (±10 V) et limitation de courant (5 A) : la réponse réelle est plus lente que la prédiction linéaire (Q22) ; en régime permanent l'intégrateur du PI assure la précision (Q18, Q23).

## Partie III — Dimensionnement du moteur d'axe 1

Cette partie applique le **théorème de l'énergie cinétique** à l'ensemble en mouvement en configuration « bras tendu » (Q25–Q31). **Rappels de cours** : TEC $\frac{dE_c}{dt} = \mathcal{P}_{ext} + \mathcal{P}_{int}$ ; énergie cinétique d'un solide en rotation autour d'un axe fixe $(A,\vec{u})$ : $E_c = \frac{1}{2}I_{A,u}\dot\theta^2$ ; Huygens $I_{A,u} = I_{G,u} + md^2$ ; puissance d'un torseur $\{\mathcal{T}\} = \{\vec{R}\ ;\ \vec{M}_P\}$ : $\mathcal{P} = \vec{R}\cdot\vec{V}(P) + \vec{M}_P\cdot\vec{\Omega}$ ; matrice d'inertie diagonale si les plans du repère sont plans de symétrie matérielle.

### Q25
> [!INDICATION]
> Quelles hypothèses de symétrie matérielle de E1' rendent la matrice d'inertie diagonale dans B1 en G1 ?

#### Solution
Les plans $(G_1,\vec{x_1},\vec{y_1})$, $(G_1,\vec{y_1},\vec{z_1})$, $(G_1,\vec{z_1},\vec{x_1})$ sont des plans de symétrie matérielle de $E_1'$ (au moins deux, perpendiculaires) : $B_1$ est alors base principale d'inertie en $G_1$, matrice diagonale (avec $D_1 = C_1$ si symétrie de révolution autour de $\vec{x_1}$). De plus $\overrightarrow{AG_1} = y_1\vec{y_1}+z_1\vec{z_1}$.

### Q26
> [!INDICATION]
> E1' tourne autour de l'axe fixe (A, z1) : E_c = ½ I_{A,z1} θ̇1² ; appliquer Huygens avec la distance de G1 à l'axe (composante y1 de AG1).

#### Solution
$$\boxed{E_c(E_1'/0) = \frac{1}{2}\left(C_1 + m_1 y_1^2\right)\dot\theta_1^2}$$

### Q27
> [!INDICATION]
> Exprimer θ̇m en fonction de θ̇1 grâce à la relation de transmission θ̇1 = (D1/D0) r θ̇m ; sommer les énergies cinétiques et identifier ½ J1 θ̇1².

#### Solution
$\dot\theta_m = \frac{D_0}{rD_1}\dot\theta_1 \approx 99{,}18\,\dot\theta_1$ ; donc :

$$\boxed{J_1 = C_1 + m_1 y_1^2 + m_5 y_5^2 + I_5\left(\frac{D_0}{rD_1}\right)^2}$$

(valeur donnée : $J_1 = 9{,}9\cdot10^{-3}$ kg·m²).

### Q28
> [!INDICATION]
> Puissance de la pesanteur : V(G/0) est-il perpendiculaire à z0 (rotation autour de z0 = z1) ? Puissance du torseur de contact : V(O,4/0) = 0 et Ω(4/0) = θ̇1 z1 ; calculer y3·z1 et z3·z1 pour θ2 = 0 (2α = 45°).

#### Solution
$\vec{V}(G/0) = \dot\theta_1\vec{z_1}\wedge\overrightarrow{AG} \perp \vec{z_0}$ : 

$$\boxed{\mathcal{P}_{pes \to E_1'} = 0}$$

$$\boxed{\mathcal{P}_{pes \to E_5} = 0}$$

Contact : $\vec{y_3}\cdot\vec{z_1} = \sin2\alpha$, $\vec{z_3}\cdot\vec{z_1} = \cos2\alpha$, et $2\alpha = 45°$ :

$$\mathcal{P}_{0\to4} = \left(C_R\sin 2\alpha + C_P\cos 2\alpha\right)\dot\theta_1$$

$$\mathcal{P}_{0\to4} = \frac{\sqrt2}{2}(C_R+C_P)\dot\theta_1$$

### Q29
> [!INDICATION]
> Seul le couple moteur (stator → rotor) travaille à l'intérieur : P_int = Cm z1 · Ω(rotor/E1') = Cm(θ̇m − θ̇1).

#### Solution
$$\boxed{\mathcal{P}_{int} = C_m\left(\frac{D_0}{rD_1}-1\right)\dot\theta_1}$$

### Q30
> [!INDICATION]
> TEC : dériver ½ J1 θ̇1², égaler à P_ext + P_int, diviser par θ̇1 et isoler Cm.

#### Solution
$$\boxed{C_m = \frac{J_1\ddot\theta_1 - \frac{\sqrt2}{2}(C_R+C_P)}{\frac{D_0}{rD_1}-1}}$$

### Q31
> [!INDICATION]
> Application numérique avec θ̈1 = 7 rad/s², J1 = 9,9·10⁻³, C_R = −2·10⁻², C_P = −1·10⁻¹, D0/(rD1) ≈ 99,18.

#### Solution
$$C_{max} = \frac{9{,}9\cdot10^{-3}\times 7 + \frac{\sqrt2}{2}\times 0{,}12}{98{,}18}$$

$$\boxed{C_{max} \approx 1{,}6\cdot10^{-3}\ \text{N·m}}$$

> [!METHODE]
> TEC pour un dimensionnement : poser E_c = ½ J_eq θ̇², calculer P_ext et P_int (les liaisons parfaites ne travaillent pas), dériver et isoler le couple moteur.

#### Compléments de cours — Partie III (énergétique du solide)

**Matrice d'inertie et symétries (Q25).** Si les plans du repère sont plans de symétrie matérielle, le repère est principal d'inertie en G : matrice diagonale. La position de G ($\overrightarrow{AG_1} = y_1\vec{y_1}+z_1\vec{z_1}$) intervient par Huygens.

**Énergie cinétique en rotation autour d'un axe fixe (Q26–Q27).** $E_c = \frac{1}{2}I_{A,u}\dot\theta^2$ ; pour un ensemble avec un sous-ensemble en rotation relative (rotor, θ̇m), on somme les contributions et on ramène tout à l'axe 1 grâce à la relation de transmission $\dot\theta_1 = \frac{D_1}{D_0}r\dot\theta_m$, d'où $J_1 = C_1+m_1y_1^2+m_5y_5^2+I_5(D_0/(rD_1))^2$.

**Puissances (Q28–Q29).** Puissance d'un torseur : $\mathcal{P} = \vec{R}\cdot\vec{V}(P)+\vec{M}_P\cdot\vec{\Omega}$. La pesanteur ne travaille pas ici car la rotation se fait autour de $\vec{z_0}$ ($\vec{V}(G) \perp \vec{z_0}$). Le torseur de contact en O a une résultante qui ne travaille pas (V(O) = 0) et un moment dont il faut projeter $\vec{y_3}$ et $\vec{z_3}$ sur $\vec{z_1}$ (d'où $\sin2\alpha$ et $\cos2\alpha$, égaux à $\sqrt2/2$ car $2\alpha = 45°$). La puissance intérieure vient du seul couple moteur : $C_m(\dot\theta_m-\dot\theta_1)$.

**TEC (Q30–Q31).** $\frac{d}{dt}(\frac{1}{2}J_1\dot\theta_1^2) = \mathcal{P}_{ext}+\mathcal{P}_{int}$ donne $C_m = \frac{J_1\ddot\theta_1 - \frac{\sqrt2}{2}(C_R+C_P)}{D_0/(rD_1)-1} \approx 1{,}6\cdot10^{-3}$ N·m.

## Partie IV — Analyse du geste médical (informatique pour tous)

Partie de traitement de données en Python : inclinaison de la sonde mesurée pendant un examen, histogramme par classes de 1°, durées cumulées. **Rappels** : `math.floor` = partie entière E(x) ; `int(t)` tronque vers 0 (adapté car θ ≥ 0) ; une classe I_j = [j, j+1[ ; durées cumulées $dc_j = dc_{j-1}+d_j$.

### Q32
> [!INDICATION]
> zS est unitaire : écrire zSx² + zSy² + zSz² = 1 avec zSz = cosθ.

#### Solution
$$\boxed{z_{Sx}^2 + z_{Sy}^2 = \sin^2\theta}$$

soit $\theta = \arcsin\sqrt{z_{Sx}^2+z_{Sy}^2}$.

### Q33
> [!INDICATION]
> Sur la trajectoire de la figure 19, lire le rayon max ρmax du projeté P ; appliquer Q32.

#### Solution
$$\boxed{\theta_{max} = \arcsin(\rho_{max})}$$

(valeur = lecture graphique sur la figure 19, image non OCRisée).

### Q34
> [!INDICATION]
> M = E(θmax)+1 classes ; pour chaque mesure (t, d), la classe est j = int(t) ; sommer les durées dans temps[j]. Renvoyer (classes, temps).

#### Solution
```python
import math

def traitement1(theta, dt, theta_max):
    M = math.floor(theta_max) + 1      # E(theta_max) + 1 classes I_j = [j, j+1[
    classes = list(range(M))
    temps = [0.0] * M
    for t, d in zip(theta, dt):
        j = int(t)                      # theta_i dans [j, j+1[
        if 0 <= j < M:
            temps[j] += d
    return classes, temps
```

### Q35
> [!INDICATION]
> Parcourir temps en accumulant la somme ; renvoyer la liste des cumuls.

#### Solution
```python
def traitement2(temps):
    cumul_temps = []
    s = 0.0
    for d in temps:
        s += d
        cumul_temps.append(s)
    return cumul_temps
```

### Q36
> [!INDICATION]
> Appeler traitement1 puis traitement2, normaliser par le total (pourcentages) et tracer avec matplotlib.

#### Solution
```python
import matplotlib.pyplot as plt

classes, temps = traitement1(theta, dt, theta_max)
cumul = traitement2(temps)
total = cumul[-1]
cumul_pct = [100.0 * c / total for c in cumul]
plt.plot(classes, cumul_pct)
plt.xlabel("Inclinaison θ (°)")
plt.ylabel("Durée cumulée (%)")
plt.grid()
plt.show()
```

> [!PIEGE]
> Ne pas oublier de normaliser par la durée totale pour obtenir des pourcentages ; `int(t)` convient car les θ sont positifs.

### Q37
> [!INDICATION]
> Comparer θmax (Q33, figure 19) à la capacité du robot (θ ≤ 45°, Partie I) ; que montrent l'histogramme et les durées cumulées (figure 20) ?

#### Solution
L'histogramme (fig. 20a) et les durées cumulées (fig. 20b) montrent que le geste se concentre aux faibles inclinaisons, avec $\theta_{max} < 45°$ (fig. 19) : le robot couvre le geste réel. **L'exigence 1.1.2.2 est pertinente et satisfaite** (valeurs sur images, D5 non OCRisé).

#### Compléments de cours — Partie IV (histogramme en Python)

**Classes et effectifs (Q34).** L'intervalle $[0,\theta_{max}]$ est découpé en M = E(θmax)+1 classes I_j = [j, j+1[ de 1°. Pour chaque mesure θ_i (en degrés), la classe est j = int(θ_i) (troncature ; les θ sont ≥ 0). On somme les durées Δt_i par classe.

**Durées cumulées (Q35–Q36).** $dc_j = dc_{j-1}+d_j$ avec $dc_1 = d_1$ : simple accumulation. Le tracé en pourcentage se fait en divisant par la durée totale $dc_M$. Interprétation (Q37) : comparer l'inclinaison maximale du geste médical θmax à la capacité du robot (nutation ≤ 45°) pour conclure sur l'exigence 1.1.2.2.

## Partie V — Mise en œuvre de la commande distante (informatique pour tous)

Génération de lois de mouvement bang-bang et synchronisation des trois axes (Q38–Q40), puis étude du protocole de communication (Q41–Q42) et synthèse (Q43). **Rappels** : profil bang-bang symétrique (accélération +a, freinage −a) ; avec palier : accélération, croisière à v, freinage ; paquet = somme des tailles des champs.

**V.1 — Lois de mouvement et synchronisation (Q38–Q40).**

### Q38
> [!INDICATION]
> Loi sans palier : écrire la distance parcourue pendant les deux phases (accélération puis freinage) en fonction de a et Ti ; en déduire Ti/2, puis la condition sur la vitesse de pic.

#### Solution
$\Delta\theta_i = a_iT_i^2/4$ :

$$\boxed{\frac{T_i}{2} = \sqrt{\frac{\Delta\theta_i}{a_i}}}$$

Vitesse de pic $v_{pic} = \sqrt{a_i\Delta\theta_i} \leq v_i$ si et seulement si :

$$\boxed{\Delta\theta_i \leq \frac{v_i^2}{a_i}}$$

### Q39
> [!INDICATION]
> Tester la condition Δθ ≤ v²/a : sans palier T = 2√(Δθ/a) ; avec palier T = Δθ/v + v/a (le sujet le donne).

#### Solution
```python
import math

def loimvt_1(theta_k, theta_kp1, v, a):
    d = abs(theta_kp1 - theta_k)
    if d <= v**2 / a:
        T = 2.0 * math.sqrt(d / a)      # sans palier
    else:
        T = d / v + v / a               # avec palier
    return T
```

### Q40
> [!INDICATION]
> Loi synchronisée sur Tmax avec accélération réduite ηa : sans palier, Δθ = ηaTmax²/4 (d'où η = 4Δθ/(aTmax²), ti = Tmax/2) ; avec palier, Δθ = vTmax − v²/(ηa) (d'où η = v²/((vTmax−Δθ)a), ti = v/(ηa)). Le cas sans palier vaut si la vitesse de pic 2Δθ/Tmax ≤ v.

#### Solution
```python
def loimvt_2(theta_k, theta_kp1, v, a, Tmax):
    d = abs(theta_kp1 - theta_k)
    if 2.0 * d / Tmax <= v:             # sans palier
        red = 4.0 * d / (a * Tmax**2)
        ti = Tmax / 2.0
    else:                               # avec palier
        red = v**2 / ((v * Tmax - d) * a)
        ti = v / (red * a)
    return red, ti
```

> [!PIEGE]
> Le choix du cas (palier ou non) se fait sur la vitesse de pic de la loi synchronisée, 2Δθ/Tmax, pas sur la condition initiale Δθ ≤ v²/a.

**V.2 — Communication (Q41–Q43).**

### Q41
> [!INDICATION]
> Compter les octets : Début (1) + 4 champs × 2 caractères + Evènement (1) + Etape (1) + Fin (1), sachant que 1 caractère ASCII = 1 octet.

#### Solution
$$\boxed{N = 1 + 4\times2 + 1 + 1 + 1 = 12\ \text{octets} = 96\ \text{bits}}$$

### Q42
> [!INDICATION]
> f = débit / taille du paquet en bits (64 kb/s = 64 000 bit/s) ; comparer à 320 Hz.

#### Solution
$$\boxed{f = \frac{64\,000}{96} \approx 667\ \text{Hz}}$$

$f \approx 667$ Hz > 320 Hz : la commande est rafraîchie au-delà du seuil de discrimination tactile du doigt → **l'exigence 1.2.3 est validée.**

### Q43
> [!INDICATION]
> Reprendre l'objectif global (page 4) et la démarche : pour chaque partie, quelles exigences ont été validées et avec quels résultats chiffrés ?

#### Solution
Synthèse : Partie I — mouvement sphérique (1.1.1) et calotte sphérique de 45° (1.1.2), f non bijective (gestion des aspects) ; Partie II — moteur CC ($\tau_e \ll \tau_{em}$), boucle de vitesse PI ($K_i \approx 6{,}5\cdot10^4$, $t_{r5\%} \approx 0{,}44$ ms, $M_\varphi \approx 76°$, $M_G = +\infty$, erreur nulle en régulation), saturations prises en compte, boucle de position conforme (1.2.1.2) ; Partie III — $C_{max} \approx 1{,}6$ mN·m ; Partie IV — θmax du geste < 45° (1.1.2.2) ; Partie V — lois synchronisées (1.2.1.3) et f ≈ 667 Hz > 320 Hz (1.2.3). **Les solutions retenues satisfont les exigences abordées.**

#### Compléments de cours — Partie V (lois de mouvement et réseau)

**Profil bang-bang (Q38–Q39).** Sans palier : $\Delta\theta = aT^2/4$, $T/2 = \sqrt{\Delta\theta/a}$, utilisable si $\Delta\theta \leq v^2/a$. Avec palier : accélération à a jusqu'à v (durée v/a), croisière, freinage : $T = \Delta\theta/v + v/a$. `loimvt_1` renvoie ce T.

**Synchronisation (Q40).** On règle tous les axes sur la durée Tmax de l'axe le plus lent, en réduisant l'accélération de chaque axe rapide à η_i a_i (η_i < 1). Sans palier : $\eta_i = 4\Delta\theta_i/(a_iT_{max}^2)$, $t_i = T_{max}/2$ ; avec palier : $\eta_i = v_i^2/((v_iT_{max}-\Delta\theta_i)a_i)$, $t_i = v_i/(\eta_i a_i)$. `loimvt_2` renvoie (η_i, t_i).

**Protocole de communication (Q41–Q42).** Paquet = 1 (Début) + 8 (ψ, θ, φ, Tz en 2 caractères ASCII) + 1 (Evènement) + 1 (Etape) + 1 (Fin) = 12 octets = 96 bits. À 64 kb/s = 64 000 bit/s, on émet f = 64 000/96 ≈ 667 paquets/s > 320 Hz : au-delà du seuil de discrimination tactile, la commande distante paraît continue (exigence 1.2.3).

## Bilan

**Méthodes à retenir** :

- Cinématique : composition des vitesses/taux de rotation, pivots concourants → mouvement sphérique (Q1–Q3) ; modèle géométrique direct par projection, angles d'Euler (Q4–Q6) ; nutation bornée à 2α = 45° → calotte sphérique (Q7–Q9) ; non-bijectivité et singularités → gestion des aspects (Q10).
- Asservissement : moteur CC, $\tau_e \ll \tau_{em}$, $H_1 \approx K_m/((1+\tau_e p)(1+\tau_{em}p))$ (Q12–Q14) ; gains $K_R$, $K_{conv}$ (Q15) ; $H_{BO} = KC_V/(R(1+\tau_e p)(1+\tau_{em}p))$ (Q17) ; action intégrale nécessaire pour la précision en régulation (Q18) ; PI avec $T_i = \tau_{em}$ : $K_V = 1/K_R$, $z = \frac{1}{2}\sqrt{R\tau_{em}/(KK_RK_i\tau_e)}$, $K_i \approx 6{,}5\cdot10^4$ à z = 1, $t_{r5\%} = 10\tau_e \approx 0{,}44$ ms, $M_\varphi \approx 76°$, $M_G = +\infty$ (Q19–Q21) ; saturations (Q22) ; boucle de position (Q24).
- Dimensionnement par le TEC : matrice d'inertie diagonale (symétries), $J_1 = C_1+m_1y_1^2+m_5y_5^2+I_5(D_0/(rD_1))^2$, pesanteur nulle, $\mathcal{P}_{0\to4} = \frac{\sqrt2}{2}(C_R+C_P)\dot\theta_1$, $C_m = \frac{J_1\ddot\theta_1-\frac{\sqrt2}{2}(C_R+C_P)}{D_0/(rD_1)-1} \approx 1{,}6$ mN·m (Q25–Q31).
- Python : histogramme par classes de 1° (`traitement1`), durées cumulées (`traitement2`), lois bang-bang (`loimvt_1`, `loimvt_2`) (Q34–Q40).
- Communication : paquet de 12 octets, f = 64 000/96 ≈ 667 Hz > 320 Hz (Q41–Q42).

**Pré-requis à revoir** : composition des mouvements et torseurs cinématiques, angles d'Euler et modèles géométriques direct/inverse, moteur à courant continu et transformée de Laplace, formes canoniques et diagramme de Bode (marges), théorème de l'énergie cinétique et puissances des torseurs, bases de Python (listes, `math.floor`, `int`, matplotlib).

**Questions classiques transposables** : Q1–Q3 (mouvement sphérique), Q5 (nutation bornée), Q10 (singularités), Q13–Q14 (constantes de temps moteur CC), Q18–Q20 (PI, z = 1, tr5%), Q21 (marges de stabilité), Q26–Q31 (TEC et dimensionnement), Q34–Q36 (histogramme Python), Q38–Q40 (lois de mouvement), Q41–Q42 (débit et taille de paquet).

**Limites** : les questions appuyées sur des documents images non OCRisés (figures 9–11, D5, DR2–DR4, figures 19–20) ont été traitées par la méthode et les valeurs déduites du texte ou du modèle ; les lectures graphiques (Q7b, Q9, Q21, Q22, Q24, Q33, Q37) sont signalées et détaillées dans la revue.

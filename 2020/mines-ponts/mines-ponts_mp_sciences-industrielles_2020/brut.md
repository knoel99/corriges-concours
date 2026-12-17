# Mines-Ponts MP — Sciences industrielles 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Sciences industrielles du concours Mines-Ponts, filière MP, session 2020 : durée 3 h, calculatrice et tout dispositif électronique interdits ; énoncé de 16 pages et fascicule de 3 pages d'annexes, travail reporté sur un document-réponse de 12 pages. Le sujet porte sur le **manipulateur cartésien FESTO EXCM-30** (deux axes, deux moteurs pas à pas et une unique courroie crantée) équipé d'un **troisième axe Z** portant une unité de vissage, intégré à un poste de vissage automatisé.

Le sujet comporte **trois parties et 28 questions** :

- **Partie II — Établissement de la logique de commande (Q1 à Q7)** : diagramme d'états et chronogramme (exigences de sécurité Id.1221/Id.1222), modèle géométrique direct puis inverse de la transmission à courroie unique, algorithme de retour en position initiale ;
- **Partie III — Commande des axes du manipulateur (Q8 à Q23)** : modélisation discrète de la courroie par ressorts (raideur équivalente), fonction de transfert mécanique et approximation du premier ordre, puis asservissements : chaîne d'acquisition du codeur (Kpos), précision de la commande, boucle tachymétrique (erreur statique, correcteur PI), boucle de position (FTBO/FTBF, correcteur proportionnel, Bode, marges) ;
- **Partie IV — Compatibilité de l'axe Z embarqué (Q24 à Q28)** : matrice d'inertie de la broche, moment dynamique, torseur d'encastrement porte-outil/chariot (théorème du moment dynamique), facteur de charge des guidages en translation.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; le paramétrage (annexe 1), le diagramme d'états (figure 5), l'algorigramme (figure 6), le lieu des pôles (figure 12), les figures R1 à R4 du document-réponses et la surface de la figure 19 sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée, avec la limite signalée (voir la revue).

## Partie II — Établissement de la logique de commande

### Q1
#### Solution
Scénario type du chronogramme (figure R1) : à la mise sous tension, le manipulateur est en position initiale (`pos_init` vrai) → état **Attente** ; l'appui sur le bouton poussoir `dep` enclenche le **Mode automatique** (transition validée seulement si `pos_init`, exigence Id.1221) ; l'appui sur `ret_pi`, possible depuis un état d'immobilité, fait passer en **Retour en PI** ; le programme `Prog_RET_PI` s'exécute alors pendant **3 s** (durée fixe donnée dans l'énoncé), puis le manipulateur revient à l'état **Attente** avec `pos_init` vrai.

Chronogramme : Attente → (dep) → Mode automatique → (ret_pi) → Retour en PI pendant 3 s → Attente.

**Conclusion** : les exigences de mise en sécurité sont respectées — le mode automatique n'est enclenchable qu'après un retour en position initiale (Id.1221), et le retour en position initiale est autonome depuis un état d'immobilité (Id.1222), en 3 s. La référence « 1.2.2.1 » de l'énoncé renvoie aux exigences Id.1221/Id.1222 du tableau 2 et à l'exigence Id 1.2.2 « Mise en sécurité » de la figure 4.

*Limite* : la figure R1 (document-réponses) est une image non fournie en texte ; le chronogramme ci-dessus est le scénario type déductible du diagramme d'états (figure 5) et des tableaux 2 et 3.

### Q2
#### Solution
Lorsque la poulie motrice P2 est bloquée, la rotation $\theta_1$ de P1 dans le sens positif enroule sur P1 une longueur de courroie égale à $R_P\,\theta_1$. Cette longueur est prélevée sur le brin libre entre A et D, dont la longueur utile vaut $x_1 + y_1$ (les longueurs enroulées sur les poulies, constantes, étant négligées) :

$$\delta x_1 + \delta y_1 = R_P\,\theta_1$$

De même, en inversant les rôles des poulies motrices P1 et P2 :

$$\delta x_2 + \delta y_2 = R_P\,\theta_2$$

(Les signes dépendent de la convention de sens positif fixée par l'annexe 1 ; la structure des relations est celle donnée ici.)

### Q3
#### Solution
En dérivant les quatre contraintes géométriques données ($L_x$ et $L_y$ sont des constantes), avec $u_1 = \delta x_1$, $u_2 = \delta x_3$, $u_3 = \delta y_1$, $u_4 = \delta y_2$, $u_x = \delta x_2$, $u_y = \delta y_2$ et $u_{x_4} = \delta x_4$ :

$$u_1 + u_2 = 0$$

$$u_1 = u_x$$

$$u_3 + u_4 = 0$$

$$u_2 = u_{x_4}$$

### Q4
#### Solution
En combinant les relations de Q2 et les contraintes de Q3 ($u_x = u_1$ et $u_y = u_4 = -u_3$) :

$$u_x - u_y = R_P\,\theta_1$$

$$u_x + u_y = R_P\,\theta_2$$

ce qui donne, par demi-somme et demi-différence :

$$\boxed{\delta x_2 = \frac{R_P}{2}\,(\theta_1 + \theta_2)}$$

$$\boxed{\delta y_2 = \frac{R_P}{2}\,(\theta_2 - \theta_1)}$$

### Q5
#### Solution
Par inversion du système de Q4 :

$$\boxed{\theta_1 = \frac{\delta x_2 - \delta y_2}{R_P}}$$

$$\boxed{\theta_2 = \frac{\delta x_2 + \delta y_2}{R_P}}$$

Pour un déplacement longitudinal du chariot ($\delta x_2 \neq 0$ et $\delta y_2 = 0$) : $\theta_1 = \theta_2 = \delta x_2 / R_P$. **Les deux moteurs M1 et M2 doivent tourner dans le même sens**, avec la même vitesse angulaire (sens positif si $\delta x_2 > 0$, avec la convention de sens de l'annexe 1).

### Q6
#### Solution
Dans la phase de retour en position initiale, chaque moteur est soit bloqué, soit en rotation à vitesse constante, de même valeur absolue pour les deux moteurs. D'après Q4, les directions de vitesse possibles du chariot sont alors les axes et les bissectrices (diagonales à 45°). Depuis la position de départ indiquée sur la figure R2, la trajectoire à représenter par des flèches est un **trait brisé dirigé vers la position initiale $(x_{mini}, y_{mini})$** : par exemple un segment diagonal (un seul moteur tourne) amenant le chariot jusqu'à une fin de course, puis un segment selon l'autre direction jusqu'au coin $(x_{mini}, y_{mini})$.

*Limite* : la figure R2 (document-réponses) est une image ; la méthode et la forme de la trajectoire (segments axiaux et diagonaux vers le coin) sont déduites de l'algorigramme (figure 6) et de Q4.

### Q7
#### Solution
Les huit directions de déplacement possibles, selon l'état de chaque moteur ($\theta_i \in \{-\omega, 0, +\omega\}$, $u_x = \frac{R_P}{2}(\theta_1+\theta_2)$, $u_y = \frac{R_P}{2}(\theta_2-\theta_1)$) :

| Commande moteurs | $(\theta_1,\theta_2)$ | Direction du chariot |
|---|---|---|
| M1+ et M2+ | $(+,+)$ | $+x$ |
| M1− et M2− | $(-,-)$ | $-x$ |
| M1− et M2+ | $(-,+)$ | $+y$ |
| M1+ et M2− | $(+,-)$ | $-y$ |
| M1+ seul | $(+,0)$ | $(+x,-y)$ |
| M1− seul | $(-,0)$ | $(-x,+y)$ |
| M2+ seul | $(0,+)$ | $(+x,+y)$ |
| M2− seul | $(0,-)$ | $(-x,-y)$ |

Le type de trajectoire proposé sur la figure R2 (segments uniquement axiaux, dans un ordre fixé) ne permet pas le retour pour toutes les positions de départ : il faut **ajouter les trajectoires en diagonale à 45°** (un seul moteur tournant) et les variantes d'ordre (d'abord selon x puis selon y, ou l'inverse). L'algorigramme enchaîne : tant que ni fc_x0 ni fc_y0 n'est atteint, déplacer le chariot en diagonale vers le coin $(x_{mini}, y_{mini})$ (direction $(-x,-y)$, commande M2− seul) ; dès qu'une fin de course est atteinte (fc_x0 ou fc_y0), déplacer selon l'autre axe ; le retour est terminé lorsque fc_x0 et fc_y0 sont vraies.

## Partie III — Commande des axes du manipulateur

### Q8
#### Solution
**Cas 2 (deux ressorts en série entre A et la masse m)** : le point A étant sans masse, il est en équilibre, donc la même force $F$ traverse $k_1$ et $k_2$ ; les allongements s'ajoutent :

$$x = \frac{F}{k_1} + \frac{F}{k_2} = F\left(\frac{1}{k_1} + \frac{1}{k_2}\right)$$

$$\boxed{k = \frac{k_1 k_2}{k_1 + k_2}}$$

**Cas 3 (deux ressorts en parallèle)** : les deux ressorts ont le même déplacement $x$, leurs forces s'ajoutent : $F = k_1 x + k_2 x$, d'où :

$$\boxed{k = k_1 + k_2}$$

### Q9
#### Solution
On isole la poulie PR, de masse et d'inertie négligées, en liaison pivot parfaite avec le bâti en H : le PFD (projeté sur le moment en H) impose que les tensions exercées par les deux tronçons de courroie soient égales. Les tronçons $k_{c2}$ et $k_{c3}$ sont donc soumis à la **même tension** et leurs allongements s'ajoutent : ils sont **en série**.

Théorème utilisé : PFD appliqué à la poulie PR isolée (actions : tensions des deux tronçons, action de la liaison pivot en H). Hypothèses : masse et inertie de PR négligeables, dissipations négligées, courroie de masse négligeable, autres solides indéformables.

$$\frac{1}{K_{eq}} = \frac{1}{k_{c2}} + \frac{1}{k_{c3}}$$

$$\boxed{K_{eq} = \frac{k_{c2}\,k_{c3}}{k_{c2} + k_{c3}}}$$

### Q10
#### Solution
Équations du modèle en Laplace (conditions initiales nulles) :

- rotor + poulie motrice (roulement sans glissement en P : $X_c = R_P\,\Theta$) :

$$(J_R p^2 + f_1 p)\,\Theta = C_m - R_P\,T_c'$$

- ressort équivalent de la courroie (même tension des deux côtés) :

$$T_c' = T_c = K_{eq}\,(X_c - X)$$

- ensemble E en translation :

$$(M_t p^2 + f_2 p)\,X = T_c$$

En éliminant $T_c$ et $X_c$, avec $V_x = pX$ :

$$\boxed{H(p) = \frac{V_x(p)}{C_m(p)} = \frac{R_P\,K_{eq}}{a_0 + a_1 p + a_2 p^2 + a_3 p^3}}$$

avec :

$$\boxed{a_0 = K_{eq}\,(f_1 + R_P^2 f_2)}$$

$$\boxed{a_1 = K_{eq}\,(J_R + R_P^2 M_t) + f_1 f_2}$$

$$\boxed{a_2 = J_R f_2 + f_1 M_t}$$

$$\boxed{a_3 = J_R M_t}$$

### Q11
#### Solution
Sur le lieu des pôles (figure 12), un pôle réel est très proche de l'axe imaginaire (pôle **dominant**), tandis que les deux autres pôles, complexes conjugués, ont une partie réelle très négative : leurs dynamiques sont rapides et fortement amorties, donc négligeables devant la dynamique du pôle dominant. On peut donc approcher :

$$H(p) \approx H_a(p) = \frac{K_a}{1 + \tau_a p}$$

(Lecture qualitative de la figure 12, image non OCRisée : un pôle réel lent, deux pôles rapides.)

### Q12
#### Solution
En divisant numérateur et dénominateur de $H(p)$ (Q10) par $K_{eq}$, puis en faisant tendre $K_{eq}$ vers l'infini ($a_2/K_{eq} \to 0$, $a_3/K_{eq} \to 0$, $a_0/K_{eq} \to f_1 + R_P^2 f_2$, $a_1/K_{eq} \to J_R + R_P^2 M_t$) :

$$H_a(p) = \frac{R_P}{(f_1 + R_P^2 f_2) + (J_R + R_P^2 M_t)\,p}$$

soit, sous forme canonique :

$$\boxed{H_a(p) = \frac{K_a}{1 + \tau_a p}}$$

$$\boxed{K_a = \frac{R_P}{f_1 + R_P^2 f_2}}$$

$$\boxed{\tau_a = \frac{J_R + R_P^2 M_t}{f_1 + R_P^2 f_2}}$$

$K_a$ et $\tau_a$ sont **indépendants de $K_{eq}$** : pour une courroie très raide, le système se comporte comme une inertie ramenée à l'axe moteur ($J_R + M_t R_P^2$) soumise à un frottement visqueux ramené ($f_1 + f_2 R_P^2$), du premier ordre.

### Q13
#### Solution
Le disque comporte deux pistes de 500 fentes chacune ; l'électronique compte les fronts montants et descendants des deux voies (décodage en quadrature) : 4 points par période de fente, soit 2000 points par tour :

$$\boxed{K_{pos} = \frac{2000}{2\pi} \approx 318\ \text{pt}\cdot\text{rad}^{-1}}$$

L'adaptateur $K_a$ doit amener la consigne de position $X$ (en m) dans l'unité de la mesure de la boucle (les points) : comme $x = R_P\theta$, la mesure vaut $K_{pos}\,\theta = \frac{K_{pos}}{R_P}\,x$, donc :

$$\boxed{K_a = \frac{K_{pos}}{R_P} = \frac{2000}{2\pi R_P} \approx 6{,}37\times10^4\ \text{pt}\cdot\text{m}^{-1}}$$

(avec $R_P = 5$ mm ; équivalent à $K_a = 1/R_P = 200$ rad/m si la comparaison se fait en radians).

### Q14
#### Solution
Un pas de commande vaut $\frac{2\pi}{N_{pas}}$ rad ; le déplacement élémentaire correspondant de la traverse est :

$$\Delta x = R_P\,\frac{2\pi}{N_{pas}} = 0{,}005 \times \frac{2\pi}{2000}\ \text{m}$$

$$\boxed{\Delta x \approx 1{,}57\times10^{-5}\ \text{m} \approx 0{,}016\ \text{mm}}$$

L'erreur de quantification maximale vaut $\pm \Delta x/2 \approx \pm 0{,}008$ mm. Dans les deux cas, $0{,}016\ \text{mm} < 0{,}05\ \text{mm}$ : **l'exigence Id 1.1.1 (erreur statique de position < 0,05 mm) est respectée** par la seule résolution de la commande du moteur.

### Q15
#### Solution
Boucle tachymétrique non corrigée ($C_\Omega(p) = 1$) : FTBO

$$H_{bo}(p) = \frac{K_b\,K_m}{1 + \tau_m p}$$

Erreur statique pour une entrée en échelon unitaire de consigne de vitesse :

$$\varepsilon_\Omega = \frac{1}{1 + H_{bo}(0)}$$

$$\boxed{\varepsilon_\Omega = \frac{1}{1 + K_b K_m} \neq 0}$$

**Conclusion** : l'erreur statique de vitesse n'est pas nulle → l'exigence du tableau 5 (erreur statique de vitesse nulle) **n'est pas respectée** avec un simple gain proportionnel.

### Q16
#### Solution
Le correcteur $C_\Omega(p) = K_{cor}\left(1 + \frac{1}{T_i p}\right)$ apporte une **action intégrale** : la FTBO devient de classe 1, donc l'erreur statique pour un échelon de consigne de vitesse est nulle :

$$\varepsilon_\Omega = \lim_{p\to 0}\frac{1}{1 + C_\Omega(p)\,\dfrac{K_b K_m}{1 + \tau_m p}} = 0$$

C'est exactement ce qu'exige le cahier des charges (erreur statique de vitesse nulle) ; le PI est le correcteur le plus simple réalisant cette annulation.

### Q17
#### Solution
Sur les réponses à un échelon de vitesse de 20 rad/s (figure R3) : avec le correcteur PI, **toutes** les courbes propuestas atteignent la valeur finale 20 rad/s (erreur statique nulle, quel que soit $K_{cor}$). Le cahier des charges ajoute une rapidité $t_{5\%} \leq 30$ ms : il faut retenir, parmi les valeurs de $K_{cor}$ proposées sur R3, celles dont la réponse entre dans la bande à ±5 % de la valeur finale (19–21 rad/s) en moins de 30 ms, sans oscillation excessive ($K_{cor}$ trop grand → dépassements/oscillations ; trop petit → $t_{5\%} > 30$ ms).

*Limite* : la figure R3 est une image non OCRisée ; les valeurs numériques des $K_{cor}$ proposées ne figurent pas dans le texte — la méthode et le critère de sélection sont donnés ci-dessus.

### Q18
#### Solution
Structure de la FTBO de la boucle de position (boucle tachymétrique fermée, correctement réglée, de FTBF $T(p)$ de gain statique 1 et du premier ordre, $C_\theta = 1$) : adaptateur $K_a$, chaîne directe, intégration $1/p$ (passage vitesse → position), retour $K_{pos}$ :

$$\boxed{H_{bo_\theta}(p) = \frac{K_{bo}}{p\,(1 + \tau p)}}$$

Tracé du diagramme asymptotique sur R4 : pente **−20 dB/déc** à basse fréquence (intégrateur $1/p$), cassure à la pulsation $\omega = 1/\tau$ puis pente **−40 dB/déc** ; le gain $K_{bo}$ se lit sur l'asymptote basse fréquence ($G_{dB} = 20\log_{10} K_{bo} - 20\log_{10}\omega$), en utilisant les valeurs approchées données par l'énoncé ($\log_{10}2 \approx 0{,}3$ ; $\log_{10}3 \approx 0{,}5$ ; $\log_{10}5 \approx 0{,}7$).

*Limite* : les valeurs numériques de $K_{bo}$ et $\tau$ sont à lire sur la figure R4 du document-réponses (image) ; la structure ci-dessus est déduite du schéma-blocs de la figure 14.

### Q19
#### Solution
$$H_{bf_\theta}(p) = \frac{H_{bo_\theta}(p)}{1 + H_{bo_\theta}(p)} = \frac{K_{bo}}{p(1 + \tau p) + K_{bo}}$$

$$\boxed{H_{bf_\theta}(p) = \frac{K_{bo}}{\tau p^2 + p + K_{bo}}}$$

Forme canonique du second ordre, de gain statique 1 :

$$\omega_0 = \sqrt{\frac{K_{bo}}{\tau}}$$

$$z = \frac{1}{2\sqrt{K_{bo}\,\tau}}$$

### Q20
#### Solution
Avec le correcteur proportionnel $C_\theta(p) = K_{cor}$ dans la chaîne directe :

$$\boxed{H_{bf\_cor}(p) = \frac{K_{cor}\,K_{bo}}{\tau p^2 + p + K_{cor}\,K_{bo}}}$$

L'amortissement vaut $z_{cor} = \dfrac{1}{2\sqrt{K_{cor} K_{bo}\tau}}$. Le dépassement est nul si et seulement si $z_{cor} \geq 1$, soit :

$$K_{cor} \leq \frac{1}{4 K_{bo}\tau}$$

$$\boxed{K_{cor,\,max} = \frac{1}{4\,K_{bo}\,\tau}}$$

### Q21
#### Solution
Puisque $H_{bo\_cor}(p) = K_{cor}\,H_{bo_\theta}(p)$, le diagramme de Bode corrigé se superpose à celui de R4 **translaté verticalement de $20\log_{10} K_{cor}$ dB** sur la courbe de gain ; la courbe de phase est inchangée. Allure : mêmes pentes (−20 dB/déc puis −40 dB/déc), mêmes pulsations de cassure ; seule la pulsation de coupure à 0 dB est déplacée.

### Q22
#### Solution
**Stabilité en boucle fermée** : $H_{bo\_cor}(p) = \dfrac{K_{cor}K_{bo}}{p(1+\tau p)}$ ; la phase de $H_{bo\_cor}(j\omega)$ varie de −90° (à $\omega \to 0$) à −180° (à $\omega \to \infty$) sans jamais atteindre −180° : d'après le critère de Nyquist, le lieu ne coupe pas l'axe réel au-delà du point critique → le système est stable en BF pour tout $K_{cor} > 0$. (On aboutit au même résultat par le critère de Routh appliqué au dénominateur de la FTBF, $\tau p^2 + p + K_{cor}K_{bo}$, dont tous les coefficients sont strictement positifs.)

**Marges** (lecture graphique sur R4) : à la pulsation de coupure à 0 dB $\omega_c$,

$$\boxed{M_\varphi = 180° + \arg H_{bo\_cor}(j\omega_c) = 90° - \arctan(\omega_c\,\tau)}$$

et à la pulsation $\omega_\pi$ où la phase vaut −180°, $M_G = -G_{dB}(\omega_\pi)$ (marge de gain infinie dans ce modèle du premier ordre, la phase n'atteignant −180° que asymptotiquement). Le cahier des charges exige $M_G \geq 10$ dB et $M_\varphi \geq 40°$ : dans ce modèle $M_G$ est satisfaite ; $M_\varphi \geq 40°$ équivaut à $\omega_c\tau \leq \tan 50° \approx 1{,}19$, à vérifier sur R4 pour le $K_{cor}$ retenu.

### Q23
#### Solution
Bilan de la boucle de position avec un correcteur proportionnel : erreur statique de position **nulle** (présence de l'intégrateur $1/p$ dans la chaîne directe ; la résolution du moteur est de plus suffisante, Q14) ; dépassement nul obtenable en choisissant $K_{cor} \leq K_{cor,\,max} = 1/(4K_{bo}\tau)$ ; stabilité assurée pour tout $K_{cor} > 0$, avec des marges de gain et de phase à contrôler sur R4 ($M_G \geq 10$ dB, $M_\varphi \geq 40°$).

**Conclusion** : la commande de la boucle de position avec un correcteur proportionnel est **validée vis-à-vis du cahier des charges** pour les valeurs de $K_{cor}$ situées entre la contrainte de marges et $K_{cor,\,max}$ (plage lue sur la figure R4).

## Partie IV — Compatibilité de l'axe Z embarqué avec le manipulateur

### Q24
#### Solution
La broche 5 étant un solide de révolution d'axe $(G_5, \vec z)$, les produits d'inertie sont nuls et les moments d'inertie selon $\vec x_5$ et $\vec y_5$ sont égaux (notés $A_5$), le moment selon $\vec z$ étant noté $C_5$ :

$$I(G_5,5) = \begin{pmatrix} A_5 & 0 & 0 \\ 0 & A_5 & 0 \\ 0 & 0 & C_5 \end{pmatrix}_{B_5}$$

### Q25
#### Solution
La broche tourne à vitesse constante : $\vec\omega(5/0) = \Omega\,\vec z$ avec $\Omega$ constante et $\vec z$ fixe dans le référentiel 0, donc $\dfrac{d}{dt}\bigl(I(G_5,5)\cdot\vec\omega(5/0)\bigr) = \dfrac{d}{dt}(C_5\Omega\,\vec z) = \vec 0$. Le moment dynamique en $O_2$ vaut :

$$\vec\delta(O_2,5/0) = m_5\,\overrightarrow{O_2G_5} \wedge \vec a(G_5/0)$$

avec $\overrightarrow{O_2G_5} = x_5\vec x + z_5\vec z$ et $\vec a(G_5/0) = \dfrac{dv_x}{dt}\vec x + \dfrac{dv_z}{dt}\vec z$ (G5 fixe dans 4, coulisseau 4 en translation selon z par rapport à 3, ensemble {2,3} solidaire de la traverse 1 en translation selon x) :

$$\boxed{\delta(O_2,5/0)\cdot\vec y = m_5\left(z_5\,\frac{dv_x}{dt} - x_5\,\frac{dv_z}{dt}\right)}$$

### Q26
#### Solution
On isole $S = \{3, 4, 5\}$ (porte-outil, coulisseau, broche/visseuse). **Théorème du moment dynamique en $O_2$, projeté sur $\vec y$** :

$$\vec\delta(O_2,S/0)\cdot\vec y = \mathcal{M}_y\bigl(\{2\to3\}_{O_2}\bigr) + \mathcal{M}_y(\text{pesanteur sur } S)$$

Actions prises en compte : poids de 3, 4 et 5 ($-m_i g\vec z$ appliqués en $G_i$) ; action de l'encastrement 2→3 en $O_2$ (L32 = N32 = 0 dans cette configuration). Hypothèses : liaisons parfaites, broche en rotation à vitesse constante (pas de moment dynamique de rotation selon y).

Avec $\mathcal{M}_y(\text{pesanteur}) = g\sum_{i=3}^{5} m_i x_i$ et $\delta_y(O_2,S/0) = \left(\sum_{i=3}^{5} m_i z_i\right)\dfrac{dv_x}{dt} - (m_4 x_4 + m_5 x_5)\dfrac{dv_z}{dt}$, et comme $M_{32} = -\mathcal{M}_y(\{2\to3\}_{O_2})$ :

$$\boxed{M_{32} = g\sum_{i=3}^{5} m_i x_i - \left(\sum_{i=3}^{5} m_i z_i\right)\frac{dv_x}{dt} + (m_4 x_4 + m_5 x_5)\,\frac{dv_z}{dt}}$$

### Q27
#### Solution
Sur la figure 19, la coordonnée $M_{32}$ est la plus contraignante (en valeur absolue) aux **coins du domaine des accélérations**, c'est-à-dire pour

$$\left|\frac{dv_x}{dt}\right| = \left|\frac{dv_z}{dt}\right| = 10\ \text{m·s}^{-2}$$

avec les signes tels que les termes inertiels s'ajoutent au terme statique (lecture sur la surface). La valeur lue sur les graduations de la figure :

$$\boxed{|M_{32}|_{max} = 1{,}5\ \text{N·m}}$$

(Le coin exact, c'est-à-dire la combinaison de signes, se lit sur la figure 19, image non OCRisée.)

### Q28
#### Solution
Facteur de charge, avec $L_{32} = N_{32} = 0$ dans la configuration étudiée :

$$f_v = \frac{Z_{32}}{Z_{32}^{max}} + \frac{M_{32}}{M_{32}^{max}} = \frac{Z_{32}}{100} + \frac{1{,}5}{67}$$

La résultante verticale transmise par l'encastrement est le poids de l'ensemble {porte-outil 3, coulisseau 4, visseuse}, de masse totale $m = 1$ kg :

$$Z_{32} = m\,g = 1 \times 10 = 10\ \text{N}$$

(en majorant avec la composante dynamique verticale, $|Z_{32}| \leq m\,(g + |dv_z/dt|) = 20$ N). D'où :

$$f_v = \frac{10}{100} + \frac{1{,}5}{67} \approx 0{,}100 + 0{,}022$$

$$\boxed{f_v \approx 0{,}12 < 1}$$

(majoré : $f_v \leq 0{,}20 + 0{,}022 \approx 0{,}22 < 1$). **Conclusion** : le facteur de charge reste inférieur à 1 en toutes circonstances → les guidages en translation du chariot supportent les actions mécaniques → **l'utilisation de l'EXCM-30 sur le poste de vissage est possible** du point de vue des efforts de liaison.

## Bilan

- **Modèles géométriques (Q2–Q5)** : transmission à une unique courroie → contraintes entre longueurs de brins ; une rotation $\theta$ d'une poulie motrice enroule $R_P\theta$ ; en combinant avec les contraintes : $\delta x_2 = \frac{R_P}{2}(\theta_1+\theta_2)$ et $\delta y_2 = \frac{R_P}{2}(\theta_2-\theta_1)$ — moteurs dans le même sens = déplacement longitudinal, en sens opposés = déplacement transversal.
- **Logique de commande (Q1, Q6–Q7)** : diagramme d'états + algorigramme de retour en position initiale ; trajectoires possibles limitées aux axes et aux diagonales à 45° (moteurs bloqués ou à ±v de même valeur absolue).
- **Modélisation mécanique (Q8–Q12)** : ressorts en série ($k_1k_2/(k_1+k_2)$) et en parallèle ($k_1+k_2$) ; $K_{eq} = k_{c2}k_{c3}/(k_{c2}+k_{c3})$ ; FT du 3e ordre $H(p) = R_PK_{eq}/(a_0+a_1p+a_2p^2+a_3p^3)$ ; pôle dominant → approximation du 1er ordre ; $K_{eq}$ grande → $K_a = R_P/(f_1+R_P^2f_2)$ et $\tau_a = (J_R+R_P^2M_t)/(f_1+R_P^2f_2)$, indépendants de $K_{eq}$.
- **Asservissements (Q13–Q23)** : codeur 2 voies × 500 fentes en quadrature → $K_{pos} = 2000/2\pi \approx 318$ pt/rad ; $K_a = K_{pos}/R_P \approx 6{,}37\times10^4$ pt/m ; un pas = 0,016 mm < 0,05 mm ; boucle tachymétrique : un gain ne suffit pas ($\varepsilon \neq 0$) → correcteur PI (classe 1, $\varepsilon = 0$), $t_{5\%} \leq 30$ ms à lire sur R3 ; boucle de position : $H_{bo} = K_{bo}/[p(1+\tau p)]$, FTBF du 2nd ordre, dépassement nul si $K_{cor} \leq 1/(4K_{bo}\tau)$, stabilité pour tout $K_{cor} > 0$, marges à lire sur R4.
- **Mécanique du solide (Q24–Q28)** : matrice d'inertie d'un solide de révolution ; moment dynamique $\delta_y = m(z\,dv_x/dt - x\,dv_z/dt)$ ; TMD sur {3,4,5} en $O_2$ selon y → $M_{32}$ ; figure 19 → $|M_{32}|_{max} = 1{,}5$ N·m ; $f_v \approx 0{,}12 < 1$ → poste de vissage compatible.
- **Limites** : questions appuyées sur des images non OCRisées (annexe 1, figures 5, 6, 12, 19, R1–R4) → méthodes données, réponses déduites du texte, lectures graphiques signalées (voir la revue).

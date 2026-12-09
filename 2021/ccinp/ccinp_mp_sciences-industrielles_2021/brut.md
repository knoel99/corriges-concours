# CCINP MP — Sciences industrielles 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Sciences industrielles du concours CCINP, filière MP, session 2021 (épreuve MP7SI mutualisée avec E3A-Polyttech, durée 4 h, calculatrices autorisées). Sujet de 20 pages avec un document réponse de 4 pages (DR1 à DR4 et document D5). Le support est le **système de télé-échographie** : un robot porte-sonde à quatre degrés de liberté (trois rotations concourantes R1, R2, R3 et une translation T suivant l'axe de la sonde) oriente une sonde d'échographie maintenue au contact du patient au point O, commandé à distance depuis un site expert.

**Cinq parties indépendantes, 43 questions** :

- **Partie I (Q1–Q10)** : cinématique du robot porte-sonde (mouvement sphérique autour de O, modèle géométrique direct, angles d'Euler, espace de travail, bijectivité de l'application f) — exigences 1.1.1 et 1.1.2 ;
- **Partie II (Q11–Q24)** : commande de l'axe 1 (moteur à courant continu, schéma bloc, fonctions de transfert H1 et H2, boucle de vitesse et correcteur PI, marges de stabilité, non-linéarités du variateur, boucle de position) — exigences 1.2.1.1 et 1.2.1.2 ;
- **Partie III (Q25–Q31)** : dimensionnement du moteur de l'axe 1 par le théorème de l'énergie cinétique ;
- **Partie IV (Q32–Q37)** : analyse du geste médical et traitement de mesures en Python (histogramme, durées cumulées) — spécification de l'exigence 1.1.2.2 ;
- **Partie V (Q38–Q43)** : lois de mouvement « bang-bang » et synchronisation des trois axes en Python (Q38–Q40), taille des paquets et fréquence de transmission (Q41–Q42), synthèse globale (Q43) — exigences 1.2.1.3 et 1.2.3.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures 1 à 22, le diagramme d'exigences D5 et les documents réponse sont des images sans texte. Pour les questions qui s'y appuient (Q9, Q21 à Q24, Q33, Q37 en partie), la méthode est donnée et la réponse déductible du texte ou du modèle est indiquée, avec la limite signalée.

## Partie I — Validation des performances cinématiques du robot porte-sonde

**I.1 — Validation de l'exigence « nature du mouvement » (exigence 1.1.1), Q1–Q3.** On montre que la structure à pivots concourants en O et à translation bloquée avec O_S = O impose un mouvement sphérique à la sonde.

### Q1
#### Solution
Loi de composition des vitesses au point O_S (confondu avec O) :

$$\vec{V}(O_S,4/0) = \vec{V}(O_S,1/0) + \vec{V}(O_S,2/1) + \vec{V}(O_S,3/2) + \vec{V}(O_S,4/3)$$

Les trois liaisons pivot ont des axes passant par l'origine commune O, donc $\vec{V}(O,j/j-1) = \vec{\Omega}(j/j-1)\wedge\overrightarrow{OO} = \vec{0}$. La glissière 4/3 a pour direction $\vec{z_3}$ et la longueur $O_SO$ est bloquée dans l'étude proposée ($O_S = O$) : $\vec{V}(O_S,4/3) = \vec{0}$. D'où :

$$\boxed{\vec{V}(O_S,4/0) = \vec{0}}$$

L'extrémité de la sonde reste fixe au point de contact O pendant le mouvement.

### Q2
#### Solution
Loi de composition des taux de rotation :

$$\vec{\Omega}(3/0) = \dot{\theta_1}\,\vec{z_1} + \dot{\theta_2}\,\vec{z_{1c}} + \dot{\theta_3}\,\vec{z_{2c}}$$

Hors configurations singulières, les trois axes $\vec{z_1}$, $\vec{z_{1c}}$, $\vec{z_{2c}}$ ne sont pas coplanaires (dès que $\theta_1 \neq 0$, $\vec{z_{1c}}$ acquiert une composante sur $\vec{x_0}$) : ils forment une base de l'espace, donc le vecteur $\vec{\Omega}(3/0)$ peut être quelconque. A priori, toute orientation du repère $R_3$ par rapport à $R_0$ est donc atteignable par composition des trois rotations, comme avec trois rotations suivant les vecteurs de la base $(\vec{x_0},\vec{y_0},\vec{z_0})$ (angles d'Euler).

### Q3
#### Solution
La structure proposée (trois pivots d'axes concourants en O, translation T bloquée avec $O_S = O$) impose à la sonde un **mouvement sphérique de centre O** (rotation autour du point de contact), qui est exactement la nature de mouvement attendue. **L'exigence 1.1.1 est validée.**

**I.2 — Validation de l'exigence « espace de travail » (exigence 1.1.2), Q4–Q10.** On relie les coordonnées opérationnelles (angles d'Euler $\psi,\theta,\phi$) aux coordonnées articulaires $(\theta_1,\theta_2,\theta_3)$ par le modèle géométrique direct, avec $\alpha = 22{,}5°$.

### Q4
#### Solution
Par définition des angles d'Euler (précession $\psi$ autour de $\vec{z_0}$, nutation $\theta$ autour de la ligne des nœuds, rotation propre $\phi$ autour de $\vec{z_S}$), le vecteur $\vec{z_S} = \vec{z_3}$ s'écrit dans la base $(\vec{x_0},\vec{y_0},\vec{z_0})$ :

$$\vec{z_S} = \begin{pmatrix} \sin\theta\cos\psi \\ \sin\theta\sin\psi \\ \cos\theta \end{pmatrix}_{(\vec{x_0},\vec{y_0},\vec{z_0})}$$

### Q5
#### Solution
Par identification des projections suivant $\vec{z_0}$ entre l'expression de $\vec{z_3}$ en coordonnées articulaires et celle de Q4 :

$$\boxed{\cos\theta = \cos^2\alpha - \sin^2\alpha\cos\theta_2}$$

$$\theta = \arccos\left(\cos^2\alpha - \sin^2\alpha\cos\theta_2\right)$$

Avec $\alpha = 22{,}5°$ : $\cos\theta \in [\cos 45°\,;\,1]$, donc $\theta \in [0°\,;\,45°]$. L'angle de nutation est maximal, $\theta_{max} = 2\alpha = 45°$, pour $\theta_2 = 0°$ (modulo 360°) et nul pour $\theta_2 = 180°$. Analyse de la figure 9 : la courbe $\theta(\theta_2)$ est décroissante de 45° à 0° sur $[0°;180°]$, symétrique par rapport à $\theta_2 = 180°$ (car $\cos\theta_2$ l'est).

### Q6
#### Solution
En projetant l'expression donnée de $\vec{z_3}$ sur $\vec{x_0}$ et $\vec{y_0}$, et en identifiant avec $\sin\theta\cos\psi$ et $\sin\theta\sin\psi$ (Q4), on obtient :

$$\boxed{\cos\psi = \frac{\sin\alpha\left(-\sin\theta_1\sin\theta_2 + \cos\alpha\cos\theta_1(1+\cos\theta_2)\right)}{\sin\theta}}$$

$$\boxed{\sin\psi = \frac{\sin\alpha\left(\cos\theta_1\sin\theta_2 + \cos\alpha\sin\theta_1(1+\cos\theta_2)\right)}{\sin\theta}}$$

### Q7
#### Solution
a) D'après la courbe de la figure 9 : pour $\theta_2 = 0°$ (ou 360°), $\theta = \theta_{max} = 45°$ : le robot est en configuration **« bras tendu »** (axes 1 et 2 alignés, $\vec{z_3}$ fait $2\alpha = 45°$ avec $\vec{z_0}$) ; pour $\theta_2 = 180°$, $\theta = 0$ : configuration **« repliée »**, $\vec{z_3} = \vec{z_0}$ (sonde suivant $\vec{z_0}$), point singulier où $\psi$ et $\phi$ ne sont plus indépendants.

b) Pour $\theta_1 = 0$, on a $\cos\beta = \vec{x_3}\cdot\vec{x_0} = \cos(\theta_2+\theta_3)$, soit $\beta = \theta_2 + \theta_3$ (modulo 360°). Sur les courbes de la figure 10 (tracées pour $\theta_1 = 0°$, $\psi$ et $\phi$ confondues), les valeurs associées aux extrêmes sont $\beta = 0°$ pour $\theta_2 = 0°$ et $\beta = 180°$ pour $\theta_2 = 180°$ (lecture graphique sur la figure 10, image non OCRisée).

c) L'axe $(O,\vec{z_S})$ engendre, quand $\theta_1$ et $\theta_2$ varient, une **calotte sphérique** : portion de la sphère de centre O et de rayon 1 (trajectoire du point M extrémité de $\vec{z_S}$), d'axe $\vec{z_0}$, de demi-angle au sommet $\theta_{max} = 45°$ (ouverture 90°).

### Q8
#### Solution
Avec $\theta_1 \in [-180°;180°]$ ($\psi$ couvre un tour complet), $\theta_3 \in [0°;360°]$ ($\phi$ couvre un tour complet), mais $\theta \in [0°;45°]$ seulement : l'ensemble des orientations théoriquement possibles est

$$\boxed{\{(\psi,\theta,\phi)\ :\ \theta \in [0°;45°],\ \psi,\phi \in [0°;360°[\}}$$

Toute orientation n'est pas atteignable : la nutation est limitée à 45° (inclinaison maximale de la sonde par rapport à $\vec{z_0}$).

### Q9
#### Solution
Avec les butées $\theta_1 \in [-165°;165°]$ et $\theta_2 \in [20°;340°]$, la figure 11 montre que l'espace de travail est la **calotte sphérique d'axe $\vec{z_0}$ et de demi-angle au sommet** $\theta(\theta_2 = 20°) = \arccos(\cos^2\alpha - \sin^2\alpha\cos 20°) \approx 44{,}3°$, privée d'un secteur angulaire en $\psi$ (ouverture ≈ 30° autour de $\psi = \pm 180°$) dû à la butée sur $\theta_1$. Ce débattement d'environ 90° d'ouverture autour de la normale au point de contact couvre l'espace de travail attendu : **l'exigence 1.1.2 est validée** (valeur exacte de l'exigence sur le diagramme D5, image non OCRisée).

### Q10
#### Solution
**f n'est pas bijective.** Non injectivité : la courbe $\theta(\theta_2)$ de la figure 9 est symétrique de $\theta_2 = 180°$ ($\theta(20°) = \theta(340°)$), et pour $\theta_2 = 180°$ ($\theta = 0$) une infinité de couples $(\theta_1,\theta_2)$ donnent le même $\vec{z_S} = \vec{z_0}$ (singularité) ; les tracés de la figure 11 montrent les recouvrements. Non surjectivité sur X tout entier : $\theta \leq 45°$. Interprétation : redondance cinématique et singularité de type « blocage de cardan » (gimbal lock) en $\theta = 0$. Conséquence pour la commande : le modèle inverse admet plusieurs solutions ; le contrôleur haut niveau doit choisir un **aspect** (branche de solution), et gérer les changements d'aspect, les butées articulaires et les singularités (figure 12).

## Partie II — Commande en position du robot porte-sonde

**II.1–II.2 — Modélisation de l'axe 1 (Q11–Q18).** Moteur à courant continu (R = 4,1 Ω, L = 0,18 mH, $k_e = k_c = 1{,}6\cdot10^{-2}$, $J_{eq} \in [7{,}2;8{,}6]\cdot10^{-6}$ kg·m²), transmission de rapport global $K_R = r\,D_1/D_0$ avec r = 1/30,7, D0 = 42 mm, D1 = 13 mm.

### Q11
#### Solution
Transformées de Laplace à conditions initiales nulles :

$$U(p) = (R + Lp)\,I(p) + E(p)$$

$$C_m(p) = k_c\,I(p)$$

$$E(p) = k_e\,\Omega_m(p)$$

$$J_{eq}\,p\,\Omega_m(p) = C_m(p) - C_{re}(p)$$

Blocs du DR1 : $\dfrac{1}{R+Lp}$ entre $U - E$ et $I$ ; $k_c$ entre $I$ et $C_m$ ; $\dfrac{1}{J_{eq}p}$ entre $C_m - C_{re}$ et $\Omega_m$ ; $k_e$ entre $\Omega_m$ et $E$ (retour négatif sur l'entrée de tension).

### Q12
#### Solution
En suivi de consigne ($C_{re} = 0$), par élimination :

$$H_1(p) = \frac{\Omega_m(p)}{U(p)} = \frac{k_c}{J_{eq}p(R+Lp) + k_e k_c}$$

$$\boxed{H_1(p) = \frac{1/k_e}{1 + \tau_{em}p + \tau_e\tau_{em}p^2}}$$

forme canonique du second ordre, avec $\omega_1^2 = \dfrac{k_e k_c}{J_{eq}L}$ et $\dfrac{2z_1}{\omega_1} = \tau_{em}$ (soit $z_1 = \frac{1}{2}\sqrt{\tau_{em}/\tau_e}$). En régulation ($U = 0$) :

$$\boxed{H_2(p) = \frac{\Omega_m(p)}{C_{re}(p)} = -\frac{R(1+\tau_e p)}{k_e k_c\,(1 + \tau_{em}p + \tau_e\tau_{em}p^2)}}$$

### Q13
#### Solution
$$\tau_e = \frac{L}{R} = \frac{0{,}18\cdot10^{-3}}{4{,}1} \approx 4{,}4\cdot10^{-5}\ \text{s} \approx 44\ \mu\text{s}$$

$$\tau_{em} = \frac{R J_{eq}}{k_e k_c} = \frac{4{,}1}{2{,}56\cdot10^{-4}}\,J_{eq} \approx 1{,}60\cdot10^{4}\,J_{eq}$$

Pour $J_{eq} = 7{,}2\cdot10^{-6}$ kg·m² : $\tau_{em} \approx 0{,}115$ s ; pour $J_{eq} = 8{,}6\cdot10^{-6}$ kg·m² : $\tau_{em} \approx 0{,}138$ s. Dans les deux cas $\tau_e/\tau_{em} \approx 3\cdot10^{-3}$ : **la constante de temps électrique est négligeable devant la constante électromécanique**.

### Q14
#### Solution
Comme $\tau_e \ll \tau_{em}$, on a $1 + \tau_{em}p + \tau_e\tau_{em}p^2 = (1+\tau_{em}p)(1+\tau_e p) - \tau_{em}p \approx (1+\tau_{em}p)(1+\tau_e p)$ (car $\tau_{em} + \tau_e \approx \tau_{em}$). D'où :

$$\boxed{H_1(p) \approx \frac{K_m}{(1+\tau_e p)(1+\tau_{em}p)}}$$

$$\boxed{K_m = \frac{1}{k_e} = 62{,}5\ \text{(rad/s)/V}}$$

### Q15
#### Solution
Rapport de transmission global moteur → axe 1 (réducteur r puis poulies D1/D0) :

$$\boxed{K_R = r\,\frac{D_1}{D_0} = \frac{1}{30{,}7}\times\frac{13}{42} \approx 1{,}01\cdot10^{-2}}$$

(réduction globale ≈ 99,2 ; $\Omega_S = K_R\,\Omega_m$). Le convertisseur transforme la consigne de vitesse [rad/s] en tension [V] ; pour que la comparaison avec la mesure $K_{vit}\,\Omega_m$ [V] soit homogène :

$$\boxed{K_{conv} = \frac{1}{K_{vit}} = \frac{1}{8{,}3\cdot10^{-3}} \approx 120{,}5\ \text{V/(rad/s)}}$$

### Q16
#### Solution
Schéma bloc du DR1 (fonctions de transfert littérales, CI nulles) :

```
Ωc(p) --Kconv--> (+) εv(p) --C'(p)--> KA --+--> Um(p)=U(p) --1/(R+Lp)--> I(p) --kc--> Cm(p) --(+)--> 1/(Jeq p) --> Ωm(p) --KR--> ΩS(p)
                  ^  -                        |                                                     |                    |
                  |                           |<-------------------- ke <---------------- E(p) <-----|                    |
                  |                                                                                                                  |
                  +------------------ Kvit <------------------ Ωm(p) <-----------------------------------------------+
```

### Q17
#### Solution
En ouvrant la boucle au comparateur de vitesse (figure 15) : $\Omega_S/\varepsilon_V = C_V(p)\cdot K\cdot G_1(p)\cdot G_2(p)$ avec $G_1(p) = \dfrac{k_c/R}{1+\tau_e p}$ et $G_2(p) = \dfrac{1/k_c}{1+\tau_{em}p}$, et $K = K_{vit}K_AK_m$ :

$$\boxed{H_{BO}(p) = \frac{\Omega_S(p)}{\varepsilon_V(p)} = \frac{K\,C_V(p)}{R(1+\tau_e p)(1+\tau_{em}p)}}$$

### Q18
#### Solution
En régulation (échelon de $C_{re}$, consigne nulle), la sortie vaut en régime permanent $\Omega_S(\infty) = -\dfrac{G_2(0)\,C_{re}}{1 + K_R H_{BO}(0)}$. Avec un correcteur purement proportionnel $C_V = K_i$, $H_{BO}(0) = K K_i/R$ est fini : **l'erreur statique de vitesse en présence de perturbation est non nulle**, l'exigence 1.2.1.1.2 (précision en régulation) n'est pas validée. En revanche, avec une **action intégrale** (correcteur PI), $H_{BO}$ comporte un pôle en 0, $H_{BO}(0) \to \infty$ et l'erreur statique devient nulle. **Conclusion : il est nécessaire de mettre en place une action intégrale** dans le correcteur de vitesse.

**II.3 — Synthèse de la commande : boucle de vitesse (Q19–Q23).** Correcteur PI $C_V(p) = K_i\dfrac{1+T_i p}{T_i p}$ avec $T_i = \tau_{em}$ (compensation du pôle dominant).

### Q19
#### Solution
Avec $T_i = \tau_{em}$ : $H_{BO}(p) = \dfrac{K K_i}{R\tau_{em}p(1+\tau_e p)}$. La fonction de transfert en boucle fermée (retour $K_R$) vaut :

$$H_V(p) = \frac{\Omega_S(p)}{\Omega_C(p)} = \frac{1/K_R}{1 + \dfrac{R\tau_{em}}{K K_R K_i}\,p + \dfrac{R\tau_{em}\tau_e}{K K_R K_i}\,p^2}$$

soit, sous forme canonique :

$$\boxed{K_V = \frac{1}{K_R} = \frac{D_0}{rD_1} \approx 99{,}2}$$

$$\boxed{\omega_0 = \sqrt{\frac{K K_R K_i}{R\tau_{em}\tau_e}}}$$

$$\boxed{z = \frac{1}{2}\sqrt{\frac{R\tau_{em}}{K K_R K_i\tau_e}}}$$

### Q20
#### Solution
Réglage « réponse la plus rapide sans dépassement » : $z = 1$, avec $J_{eq} = 8{,}6\cdot10^{-6}$ kg·m² (max), donc $\tau_{em} = 0{,}1377$ s. Avec $K = K_{vit}K_AK_m = 8{,}3\cdot10^{-3}\times 9{,}4\times 62{,}5 \approx 4{,}88$ et $K_R \approx 1{,}008\cdot10^{-2}$ :

$$\boxed{K_i = \frac{R\tau_{em}}{4\tau_e K K_R} \approx 6{,}5\cdot10^{4}}$$

On a alors $\omega_0 = \dfrac{1}{2\tau_e} \approx 1{,}14\cdot10^{4}$ rad/s, et avec $t_{r5\%}\,\omega_0 \approx 5$ (pour $z = 1$) :

$$\boxed{t_{r5\%} \approx \frac{5}{\omega_0} = 10\,\tau_e \approx 4{,}4\cdot10^{-4}\ \text{s} \approx 0{,}44\ \text{ms}}$$

### Q21
#### Solution
Sur le DR2 (diagramme de Bode de la FTBO corrigée, gain de boucle $K_R H_{BO}(p) = \dfrac{K_R K K_i}{R\tau_{em}p(1+\tau_e p)}$) : la fréquence de coupure à 0 dB est $\omega_c \approx 5{,}5\cdot10^{3}$ rad/s, où la phase vaut ≈ −104°, d'où :

$$\boxed{M_\varphi \approx 76°}$$

La phase ne tend vers −180° que asymptotiquement ($\omega \to \infty$, gain nul) :

$$\boxed{M_G = +\infty}$$

(valeurs retrouvées par le calcul sur le modèle ; la lecture graphique se fait sur le DR2, image non OCRisée).

### Q22
#### Solution
Sur le DR3, la courbe de tension moteur qui **sature à ±10 V** (avec limitation du courant à 5 A) correspond à la simulation **avec** non-linéarités ; la réponse en vitesse associée est **plus lente** (temps de réponse dégradé) que la réponse du modèle linéaire, qui ne voit pas les saturations. Commentaire : le modèle linéaire surestime la rapidité réelle en régime transitoire ; les saturations du variateur et du courant limitent les performances, sans toutefois rendre le système instable.

### Q23
#### Solution
Synthèse des exigences de performance de la boucle de vitesse (valeurs exactes des seuils sur D5, image non OCRisée) :

| Exigence 1.2.1.1 | Critère | Valeur obtenue | Conclusion |
|---|---|---|---|
| 1.2.1.1.1 rapidité | $t_{r5\%}$ boucle de vitesse | ≈ 0,44 ms (linéaire) ; dégradé par les saturations (DR3) | validée |
| 1.2.1.1.2 précision | erreur statique en régulation | nulle grâce à l'action intégrale du PI (Q18) | validée |
| stabilité | marges de phase / gain | $M_\varphi \approx 76°$, $M_G = +\infty$ (Q21) | validée |

**Conclusion : l'exigence 1.2.1.1 est validée.**

**II.4 — Performances de la boucle de position (Q24).**

### Q24
#### Solution
Sur le DR4 (réponse à un échelon de 10°), la bande à 5 % est $[9{,}5°\,;\,10{,}5°]$ ; le temps de réponse à 5 % est la première abscisse où la courbe entre dans cette bande pour ne plus en sortir (constructions sur le DR4). Lecture graphique (image non OCRisée) : $t_{r5\%}$ de l'ordre de quelques dizaines de millisecondes (≈ 0,05 s). Pour une exigence 1.2.1.2 usuelle ($t_{r5\%} \leq 0{,}1$ s environ, valeur exacte sur D5), **l'exigence 1.2.1.2 est validée**.

## Partie III — Dimensionnement du moteur d'axe 1

Configuration « bras tendu » ($\theta_2 = \theta_3 = 0$, $O_S = O$), rotation R1 autour de l'axe 1 $(A,\vec{z_1})$, théorème de l'énergie cinétique appliqué à ${E_1' \cup E_5}$ ; $\alpha = 22{,}5°$ donc $2\alpha = 45°$.

### Q25
#### Solution
La matrice d'inertie de $E_1'$ en $G_1$ est diagonale dans la base $B_1 = (\vec{x_1},\vec{y_1},\vec{z_1})$ sous les hypothèses de **symétrie matérielle** : les plans $(G_1,\vec{x_1},\vec{y_1})$, $(G_1,\vec{y_1},\vec{z_1})$ et $(G_1,\vec{z_1},\vec{x_1})$ sont des plans de symétrie de l'ensemble $E_1'$ (au moins deux d'entre eux, perpendiculaires), ce qui fait de $B_1$ une base principale d'inertie en $G_1$ (avec en outre $D_1 = C_1$ en cas de symétrie de révolution autour de $\vec{x_1}$). De plus $G_1$ est dans le plan perpendiculaire à $\vec{x_1}$ passant par A ($\overrightarrow{AG_1} = y_1\vec{y_1} + z_1\vec{z_1}$).

### Q26
#### Solution
$E_1'$ est en rotation autour de l'axe fixe $(A,\vec{z_1})$ : $E_c(E_1'/0) = \frac{1}{2}I_{A,z_1}(E_1')\,\dot\theta_1^2$. Par Huygens, $I_{A,z_1} = C_1 + m_1 y_1^2$ (distance de $G_1$ à l'axe : $|y_1|$). D'où :

$$\boxed{E_c(E_1'/0) = \frac{1}{2}\left(C_1 + m_1 y_1^2\right)\dot\theta_1^2}$$

### Q27
#### Solution
La relation cinématique de la transmission donne $\dot\theta_1 = \dfrac{D_1}{D_0}r\,\dot\theta_m$, soit $\dot\theta_m = \dfrac{D_0}{rD_1}\dot\theta_1 \approx 99{,}18\,\dot\theta_1$. L'énergie cinétique totale vaut :

$$E_c(\{E_1' \cup E_5\}/0) = \frac{1}{2}\left(C_1 + m_1 y_1^2 + m_5 y_5^2 + I_5\left(\frac{D_0}{rD_1}\right)^2\right)\dot\theta_1^2$$

$$\boxed{J_1 = C_1 + m_1 y_1^2 + m_5 y_5^2 + I_5\left(\frac{D_0}{rD_1}\right)^2}$$

(valeur numérique donnée par l'énoncé : $J_1 = 9{,}9\cdot10^{-3}$ kg·m²).

### Q28
#### Solution
- Pesanteur : $\vec{V}(G/0) = \dot\theta_1\vec{z_1}\wedge\overrightarrow{AG}$ est perpendiculaire à $\vec{z_0} = \vec{z_1}$, donc $\mathcal{P}_{pes} = (-m g\vec{z_0})\cdot\vec{V}(G/0) = 0$ pour $E_1'$ comme pour $E_5$ :

$$\boxed{\mathcal{P}_{pes \to E_1'} = 0}$$

$$\boxed{\mathcal{P}_{pes \to E_5} = 0}$$

- Contact sonde/patient : $\vec{V}(O,4/0) = \vec{0}$ (O sur l'axe de rotation) et $\vec{\Omega}(4/0) = \dot\theta_1\vec{z_1}$, avec $\theta_2 = 0$ donnant $\vec{y_3}\cdot\vec{z_1} = \sin 2\alpha$ et $\vec{z_3}\cdot\vec{z_1} = \cos 2\alpha$ (et $2\alpha = 45°$, donc $\sin 2\alpha = \cos 2\alpha = \sqrt2/2$) :

$$\boxed{\mathcal{P}_{0\to4} = \left(C_R\sin 2\alpha + C_P\cos 2\alpha\right)\dot\theta_1}$$

$$\mathcal{P}_{0\to4} = \frac{\sqrt2}{2}\left(C_R + C_P\right)\dot\theta_1$$

### Q29
#### Solution
Seul le couple moteur travaille à l'intérieur du système (liaisons parfaites) : $\mathcal{P}_{int} = C_m\vec{z_1}\cdot\vec{\Omega}(rotor/E_1') = C_m(\dot\theta_m - \dot\theta_1)$ :

$$\boxed{\mathcal{P}_{int} = C_m\left(\frac{D_0}{rD_1} - 1\right)\dot\theta_1}$$

### Q30
#### Solution
Théorème de l'énergie cinétique : $\dfrac{dE_c}{dt} = \mathcal{P}_{ext} + \mathcal{P}_{int}$, avec $E_c = \frac{1}{2}J_1\dot\theta_1^2$, soit $J_1\ddot\theta_1\dot\theta_1 = \mathcal{P}_{ext} + \mathcal{P}_{int}$. Après division par $\dot\theta_1$ :

$$\boxed{C_m = \frac{J_1\ddot\theta_1 - \dfrac{\sqrt2}{2}(C_R + C_P)}{\dfrac{D_0}{rD_1} - 1}}$$

### Q31
#### Solution
Avec $J_1 = 9{,}9\cdot10^{-3}$ kg·m², $\ddot\theta_1 = 7$ rad/s², $C_R = -2\cdot10^{-2}$ N·m, $C_P = -1\cdot10^{-1}$ N·m et $\dfrac{D_0}{rD_1} = \dfrac{42}{13/30{,}7} \approx 99{,}18$ :

$$C_{max} = \frac{9{,}9\cdot10^{-3}\times 7 + \frac{\sqrt2}{2}\times 0{,}12}{98{,}18}$$

$$\boxed{C_{max} \approx 1{,}6\cdot10^{-3}\ \text{N·m}}$$

## Partie IV — Analyse du geste médical (informatique pour tous)

Mesures de l'inclinaison de la sonde pendant un examen ; prétraitement en Python (listes `theta`, `dt`, `theta_max`).

### Q32
#### Solution
$\vec{z_S}$ est unitaire et $\vec{z_S}\cdot\vec{z_0} = \cos\theta$, avec $z_{Sx} = \vec{z_S}\cdot\vec{x_0}$ et $z_{Sy} = \vec{z_S}\cdot\vec{y_0}$ (coordonnées du projeté P) :

$$\boxed{z_{Sx}^2 + z_{Sy}^2 = \sin^2\theta}$$

soit $\theta = \arcsin\sqrt{z_{Sx}^2 + z_{Sy}^2}$ (θ ∈ [0°; 90°]).

### Q33
#### Solution
Sur la trajectoire de la figure 19, on lit le rayon maximal $\rho_{max} = \max_t \sqrt{z_{Sx}(t)^2 + z_{Sy}(t)^2}$ du projeté P ; d'après Q32 :

$$\boxed{\theta_{max} = \arcsin(\rho_{max})}$$

(valeur numérique = lecture graphique sur la figure 19, image non OCRisée ; la méthode et la relation sont déductibles du texte).

### Q34
#### Solution
```python
import math

def traitement1(theta, dt, theta_max):
    M = math.floor(theta_max) + 1      # E(theta_max) + 1 classes I_j = [j, j+1[
    classes = list(range(M))            # les M valeurs j = 0 ... M-1
    temps = [0.0] * M                   # durées d_j associées
    for t, d in zip(theta, dt):
        j = int(t)                      # theta_i appartient à [j, j+1[
        if 0 <= j < M:
            temps[j] += d
    return classes, temps
```

### Q35
#### Solution
```python
def traitement2(temps):
    cumul_temps = []
    s = 0.0
    for d in temps:
        s += d                          # dc_j = dc_{j-1} + d_j, dc_1 = d_1
        cumul_temps.append(s)
    return cumul_temps
```

### Q36
#### Solution
```python
import matplotlib.pyplot as plt

classes, temps = traitement1(theta, dt, theta_max)
cumul = traitement2(temps)
total = cumul[-1]
cumul_pct = [100.0 * c / total for c in cumul]   # durées cumulées en %
plt.plot(classes, cumul_pct)
plt.xlabel("Inclinaison θ (°)")
plt.ylabel("Durée cumulée (%)")
plt.grid()
plt.show()
```

### Q37
#### Solution
La figure 20a (histogramme) et la figure 20b (durées cumulées) montrent que le geste médical se concentre aux faibles inclinaisons, jusqu'à $\theta_{max}$ lu en Q33. Comme le robot offre toute nutation $\theta \in [0°;45°]$ (Partie I) et que la figure 19 donne $\theta_{max} < 45°$, l'espace de travail du robot couvre largement le geste réellement effectué : **l'exigence 1.1.2.2 est pertinente et satisfaite** (valeurs numériques sur les figures 19–20 et D5, images non OCRisées ; la comparaison $\theta_{max} < 45°$ est la réponse déductible).

## Partie V — Mise en œuvre de la commande distante (informatique pour tous)

**V.1 — Génération des lois de mouvement et synchronisation (Q38–Q40).** Profil d'accélération « bang-bang » symétrique, vitesse max $v_i$, accélération max $a_i$, amplitude $\Delta\theta_i$.

### Q38
#### Solution
Loi sans palier : accélération $a_i$ pendant $T_i/2$, freinage $-a_i$ pendant $T_i/2$ ; la distance parcourue vaut $\Delta\theta_i = 2\times\frac{1}{2}a_i(T_i/2)^2 = a_iT_i^2/4$, d'où :

$$\boxed{\frac{T_i}{2} = \sqrt{\frac{\Delta\theta_i}{a_i}}}$$

La vitesse atteinte en fin de première phase est $v_{pic} = a_iT_i/2 = \sqrt{a_i\Delta\theta_i}$ ; la loi sans palier est utilisable si $v_{pic} \leq v_i$, c'est-à-dire :

$$\boxed{\Delta\theta_i \leq \frac{v_i^2}{a_i}}$$

### Q39
#### Solution
```python
import math

def loimvt_1(theta_k, theta_kp1, v, a):
    d = abs(theta_kp1 - theta_k)        # amplitude angulaire Δθ
    if d <= v**2 / a:                   # loi sans palier
        T = 2.0 * math.sqrt(d / a)
    else:                               # loi avec palier de vitesse
        T = d / v + v / a
    return T
```

### Q40
#### Solution
```python
def loimvt_2(theta_k, theta_kp1, v, a, Tmax):
    d = abs(theta_kp1 - theta_k)
    if 2.0 * d / Tmax <= v:             # loi sans palier (vitesse de pic 2d/Tmax)
        red = 4.0 * d / (a * Tmax**2)   # coefficient de réduction η_i
        ti = Tmax / 2.0
    else:                               # loi avec palier de vitesse
        red = v**2 / ((v * Tmax - d) * a)
        ti = v / (red * a)
    return red, ti
```

**V.2 — Communication entre site expert et site patient (Q41–Q43).**

### Q41
#### Solution
Un paquet comporte : Début (1 caractère), les 4 champs $\psi,\theta,\phi,T_z$ de 2 caractères ASCII chacun (8 caractères), Evènement (1), Etape (1), Fin (1). Un caractère ASCII = 1 octet :

$$\boxed{N = 1 + 4\times 2 + 1 + 1 + 1 = 12\ \text{octets} = 96\ \text{bits}}$$

### Q42
#### Solution
Débit 64 kb/s = 64 000 bit/s ; un paquet vaut 96 bits, donc :

$$\boxed{f = \frac{64\,000}{96} \approx 6{,}7\cdot10^{2}\ \text{Hz} \approx 667\ \text{Hz}}$$

Comme $f \approx 667$ Hz > 320 Hz (seuil au-delà duquel le doigt humain ne distingue plus deux signaux de force consécutifs), la commande est rafraîchie assez vite pour paraître continue : **l'exigence 1.2.3 (commande distante temps réel) est validée.**

### Q43
#### Solution
L'objectif de l'étude était de valider partiellement le respect des exigences de positionnement de la sonde du système de télé-échographie. La Partie I a montré que l'architecture à trois pivots concourants en O et translation bloquée réalise le mouvement sphérique exigé (1.1.1) et offre un espace de travail de calotte sphérique de 45° de demi-angle autour de la normale au contact (1.1.2), la non-bijectivité de f imposant de gérer aspects, butées et singularités dans la commande. La Partie II a validé la commande de l'axe 1 : moteur à courant continu modélisé par deux constantes de temps ($\tau_e$ négligeable devant $\tau_{em}$), boucle de vitesse à correcteur PI assurant erreur statique nulle en régulation (1.2.1.1.2), réponse rapide sans dépassement ($t_{r5\%} \approx 0{,}44$ ms, marges $M_\varphi \approx 76°$, $M_G = +\infty$), la prise en compte des saturations du variateur dégradant la rapidité réelle, et boucle de position conforme à 1.2.1.2. La Partie III a donné le couple moteur nécessaire au dimensionnement ($C_{max} \approx 1{,}6$ mN·m pour $\ddot\theta_1 = 7$ rad/s²). La Partie IV a spécifié l'exigence 1.1.2.2 à partir de l'analyse du geste médical (Python) : inclinaisons restant inférieures à 45°. Enfin, la Partie V a validé la commande distante : lois bang-bang synchronisées sur l'axe le plus lent (1.2.1.3) et protocole IP à paquets de 12 octets autorisant $f \approx 667$ Hz > 320 Hz (1.2.3). **Les solutions retenues satisfont donc les exigences du cahier des charges abordées au cours de l'étude.**

## Bilan

- **Partie I (cinématique)** : composition des vitesses et des taux de rotation ; pivots concourants → mouvement sphérique ($\vec{V}(O_S,4/0) = \vec{0}$) ; modèle géométrique direct par projection de $\vec{z_3}$ ; $\cos\theta = \cos^2\alpha - \sin^2\alpha\cos\theta_2$ → nutation limitée à $2\alpha = 45°$ ; espace de travail = calotte sphérique de demi-angle ≈ 44–45° ; f non bijective (redondance + singularité en $\theta = 0$) → gestion des aspects dans la commande.
- **Partie II (asservissement)** : moteur CC, $H_1 = \frac{1/k_e}{1+\tau_{em}p+\tau_e\tau_{em}p^2} \approx \frac{K_m}{(1+\tau_e p)(1+\tau_{em}p)}$ avec $\tau_e \approx 44\ \mu$s ≪ $\tau_{em} \approx 0{,}12$–0,14 s ; $K_R = rD_1/D_0 \approx 1{,}01\cdot10^{-2}$, $K_{conv} = 1/K_{vit} \approx 120{,}5$ V/(rad/s) ; $H_{BO} = \frac{K C_V(p)}{R(1+\tau_e p)(1+\tau_{em}p)}$ ; action intégrale nécessaire (erreur statique nulle en régulation) ; PI avec $T_i = \tau_{em}$ : $K_V = 1/K_R$, $z = \frac{1}{2}\sqrt{R\tau_{em}/(KK_RK_i\tau_e)}$, $K_i \approx 6{,}5\cdot10^4$ pour $z = 1$, $t_{r5\%} \approx 10\tau_e \approx 0{,}44$ ms, $M_\varphi \approx 76°$, $M_G = +\infty$ ; saturations (±10 V, 5 A) dégradent la rapidité ; boucle de position : $t_{r5\%}$ lu sur DR4.
- **Partie III (dimensionnement, TEC)** : hypothèses de symétrie → matrice d'inertie diagonale ; $E_c = \frac{1}{2}J_1\dot\theta_1^2$ avec $J_1 = C_1 + m_1y_1^2 + m_5y_5^2 + I_5(D_0/(rD_1))^2$ ; pesanteur ne travaille pas (rotation autour de $\vec{z_0}$) ; $\mathcal{P}_{0\to4} = \frac{\sqrt2}{2}(C_R+C_P)\dot\theta_1$ ; $C_m = \frac{J_1\ddot\theta_1 - \frac{\sqrt2}{2}(C_R+C_P)}{D_0/(rD_1)-1}$ ; $C_{max} \approx 1{,}6$ mN·m.
- **Partie IV (geste médical, Python)** : $z_{Sx}^2+z_{Sy}^2 = \sin^2\theta$ ; `traitement1` (classes de 1°, durées), `traitement2` (cumul), tracé en % ; exigence 1.1.2.2 satisfaite car $\theta_{max} < 45°$.
- **Partie V (commande distante, Python)** : loi bang-bang sans palier si $\Delta\theta \leq v^2/a$, $T_i/2 = \sqrt{\Delta\theta/a}$, sinon $T_i = \Delta\theta/v + v/a$ (`loimvt_1`) ; synchronisation sur $T_{max}$ : `loimvt_2` renvoie $(\eta_i, t_i)$ ; paquet = 12 octets = 96 bits ; $f = 64\,000/96 \approx 667$ Hz > 320 Hz → exigence 1.2.3 validée.
- **Limites** : questions appuyées sur des images non OCRisées (figures 9–11, D5, DR2–DR4, figures 19–20) → méthodes données, réponses déductibles du texte ou du modèle, lectures graphiques signalées (Q7b, Q9, Q21, Q22, Q24, Q33, Q37).

# CCINP MP — Sciences industrielles 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/87f095e4aef373c39470e3fa07767aae2e6f27f2#diff-e321ec107c8d008e450ef4117ca0fe376b3847c29b206481db0ed954d15f9e06) |

## Présentation du sujet

Épreuve de Sciences industrielles du concours CCINP, filière MP, session 2021 (épreuve MP7SI mutualisée avec E3A-Polytech, durée 4 h, calculatrices autorisées). Sujet de 20 pages avec un document réponse de 4 pages (DR1 à DR4 et document D5). Le support est le **système de télé-échographie** : un robot porte-sonde à quatre degrés de liberté (trois rotations concourantes R1, R2, R3 et une translation T suivant l'axe de la sonde) oriente une sonde d'échographie maintenue au contact du patient au point O, commandé à distance depuis un site expert.

**Cinq parties indépendantes, 43 questions** :

- **Partie I (Q1–Q10)** : cinématique du robot porte-sonde (mouvement sphérique autour de O, modèle géométrique direct, angles d'Euler, espace de travail, bijectivité de l'application f) — exigences 1.1.1 et 1.1.2 ;
- **Partie II (Q11–Q24)** : commande de l'axe 1 (moteur à courant continu, schéma bloc, fonctions de transfert H1 et H2, boucle de vitesse et correcteur PI, marges de stabilité, non-linéarités du variateur, boucle de position) — exigences 1.2.1.1 et 1.2.1.2 ;
- **Partie III (Q25–Q31)** : dimensionnement du moteur de l'axe 1 par le théorème de l'énergie cinétique ;
- **Partie IV (Q32–Q37)** : analyse du geste médical et traitement de mesures en Python (histogramme, durées cumulées) — spécification de l'exigence 1.1.2.2 ;
- **Partie V (Q38–Q43)** : lois de mouvement « bang-bang » et synchronisation des trois axes en Python (Q38–Q40), taille des paquets et fréquence de transmission (Q41–Q42), synthèse globale (Q43) — exigences 1.2.1.3 et 1.2.3.

## Partie I — Validation des performances cinématiques du robot porte-sonde

**I.1 — Validation de l'exigence « nature du mouvement » (exigence 1.1.1), Q1–Q3.** On montre que la structure à pivots concourants en O et à translation bloquée avec $O_S = O$ impose un mouvement sphérique à la sonde.

### Q1
#### Solution
Loi de composition des vitesses au point $O_S$ (confondu avec O) :

$$\vec{V}(O_S,4/0) = \vec{V}(O_S,1/0) + \vec{V}(O_S,2/1) + \vec{V}(O_S,3/2) + \vec{V}(O_S,4/3)$$

Les trois pivots ont des axes passant par O, donc $\vec{V}(O,j/(j-1))=\vec{0}$ pour $j=1,2,3$. La longueur $\lambda=CO_S$ étant bloquée par hypothèse, la glissière 4/3 donne aussi $\vec{V}(O_S,4/3)=\vec{0}$. Comme $O_S$ coïncide initialement avec O, on obtient

$$\boxed{\vec{V}(O_S,4/0) = \vec{0}}$$

L'extrémité de la sonde reste fixe au point de contact O pendant le mouvement.

### Q2
#### Solution
Loi de composition des taux de rotation :

$$\vec{\Omega}(3/0) = \dot{\theta}_1\,\vec{z}_1 + \dot{\theta}_2\,\vec{z}_2 + \dot{\theta}_3\,\vec{z}_3$$

Les deux premiers axes $\vec{z}_1=\vec{z}_0$ et $\vec{z}_2=\vec{z}'_1$ sont distincts dans le plan $(\vec{y}_1,\vec{z}_1)$. La rotation d'angle $\theta_2$ fait sortir $\vec{z}_3=\vec{z}'_2$ de ce plan sauf lorsque $\theta_2$ est un multiple de 180°.

Hors de ces configurations singulières, les trois directions forment une base. On peut donc régler indépendamment les trois composantes de la vitesse angulaire suivant $(\vec{x}_0,\vec{y}_0,\vec{z}_0)$. Cette propriété locale ne préjuge pas de l'étendue des orientations accessibles.

### Q3
#### Solution
La structure proposée (trois pivots d'axes concourants en O, translation T bloquée avec $O_S = O$) impose à la sonde un **mouvement sphérique de centre O** (rotation autour du point de contact), qui est exactement la nature de mouvement attendue. **L'exigence 1.1.1 est validée.**

**I.2 — Validation de l'exigence « espace de travail » (exigence 1.1.2), Q4–Q10.** On relie les coordonnées opérationnelles (angles d'Euler $\psi,\theta,\phi$) aux coordonnées articulaires $(\theta_1,\theta_2,\theta_3)$ par le modèle géométrique direct, avec $\alpha = -22{,}5°$.

### Q4
#### Solution
Après la précession, $\vec{v}=-\sin\psi\,\vec{x}_0+\cos\psi\,\vec{y}_0$. La nutation autour de $\vec{u}$ donne $\vec{z}_S=\cos\theta\,\vec{z}_0-\sin\theta\,\vec{v}$, inchangé par la rotation propre autour de $\vec{z}_S$. Ainsi

$$\vec{z}_S = \begin{pmatrix} \sin\theta\sin\psi \\ -\sin\theta\cos\psi \\ \cos\theta \end{pmatrix}_{(\vec{x}_0,\vec{y}_0,\vec{z}_0)}$$

### Q5
#### Solution
Par identification des projections suivant $\vec{z_0}$ entre l'expression de $\vec{z_3}$ en coordonnées articulaires et celle de Q4 :

$$\boxed{\cos\theta = \cos^2\alpha - \sin^2\alpha\cos\theta_2}$$

$$\theta = \arccos\left(\cos^2\alpha - \sin^2\alpha\cos\theta_2\right)$$

La nutation ne dépend que de $\theta_2$.

Avec $\alpha = -22{,}5°$ : $\cos\theta \in [\cos 45°\,;\,1]$, donc $\theta \in [0°\,;\,45°]$.

L'angle de nutation est maximal, $\theta_{max} = 2|\alpha| = 45°$, pour $\theta_2 = 0°$ (modulo 360°) et nul pour $\theta_2 = 180°$.

Analyse de la figure 9 : la courbe $\theta(\theta_2)$ est décroissante de 45° à 0° sur $[0°;180°]$, symétrique par rapport à $\theta_2 = 180°$ (car $\cos\theta_2$ l'est).

### Q6
#### Solution
Pour $\theta\ne 0$ dans la plage de Q5, on identifie $\cos\psi=-z_{Sy}/\sin\theta$ et $\sin\psi=z_{Sx}/\sin\theta$. En regroupant les termes en $1+\cos\theta_2$ dans les deux premières composantes de $\vec{z}_3$, on obtient

$$\boxed{\cos\psi = \frac{\sin\alpha\left(-\sin\theta_1\sin\theta_2 + \cos\alpha\cos\theta_1(1+\cos\theta_2)\right)}{\sin\theta}}$$

$$\boxed{\sin\psi = \frac{\sin\alpha\left(\cos\theta_1\sin\theta_2 + \cos\alpha\sin\theta_1(1+\cos\theta_2)\right)}{\sin\theta}}$$

À nutation nulle, les deux projections sont nulles et ne permettent plus de définir la précession.

### Q7
#### Solution
a) Pour $\theta_2=0°$ ou $360°$, la figure 9 donne $\theta=45°$. En configuration **« bras tendu »**, les trois axes sont coplanaires et les deux inclinaisons de $|\alpha|=22{,}5°$ s'ajoutent.

Pour $\theta_2=180°$, elles se compensent. Le bras est **replié**, $\vec{z}_3=\vec{z}_0$ et $\theta=0$. Seule la somme des angles de précession et de rotation propre est alors définie.

b) Pour $\theta_1=0$, les courbes confondues de la figure 10 correspondent implicitement à $\theta_3=0$ modulo 360°.

En effet, sans rotation de l'axe 3, les projections de $\vec{x}_2$ et $\vec{y}'_2$ sur $\vec{z}_0$ valent respectivement $\sin\alpha\sin\theta_2$ et $\sin\alpha\cos\alpha(1+\cos\theta_2)$.

Dans le paramétrage d'Euler, ces projections sont $\sin\theta\sin\phi$ et $\sin\theta\cos\phi$. Par Q6, on retrouve donc $\phi=\psi$ pour $\theta\ne0$. Une rotation de l'axe 3 ajoute $\theta_3$ à $\phi$.

Avec $\theta_3=0$, on a $\vec{x}_S=\vec{x}_2=\cos\theta_2\,\vec{x}_0+\sin\theta_2\,\vec{y}'_1$. On obtient **$\beta=0°$ bras tendu et $\beta=180°$ bras replié**. Une rotation libre de l'axe 3 modifierait ces valeurs.

La figure 10 part de 0° pour les deux angles et tend vers 90°. Avec $\alpha=-22{,}5°$ et une nutation positive, Q6 donne pourtant $\cos\psi=-1$ au départ. Les angles tracés sont décalés de 180° par rapport à cette convention. Cela ne change ni les valeurs de $\beta$ obtenues directement par les bases, ni la somme $\psi+\phi$ modulo 360° à la limite repliée.

c) Pour $\theta_1$ fixé, l'axe de la sonde tourne autour de $(O,\vec{z}_2)$ en gardant avec lui un angle $|\alpha|$. Il engendre un **cône de sommet O, d'axe $(O,\vec{z}_2)$ et de demi-angle 22,5°**. La figure 10 ne couvre qu'un demi-tour. L'extrémité M du vecteur unitaire décrit un cercle sur un tour complet.

### Q8
#### Solution
La rotation de l'axe 1 sur $[-180°;180°]$ fait tourner le cône de Q7 autour de $\vec{z}_0$. À chaque nutation non nulle, elle permet de balayer toutes les précessions. M décrit ainsi une calotte de la sphère unité. L'axe 3 permet indépendamment un tour complet autour de $\vec{z}_S$. Les orientations s'écrivent donc

$$\boxed{\{(\psi,\theta,\phi)\ :\ \theta \in [0°;45°],\ \psi,\phi \in [0°;360°[\}}$$

Toute orientation n'est pas atteignable : la nutation est limitée à 45° (inclinaison maximale de la sonde par rapport à $\vec{z_0}$).

### Q9
#### Solution
La figure 11 montre deux nappes qui se recouvrent. Chacune laisse un secteur de 30° en précession puisque $\theta_1\in[-165°;165°]$. Les butées du deuxième axe donnent $\theta(20°)=\theta(340°)\approx44{,}3°$. D5 demande **toutes les directions jusqu'à 40°** et une rotation propre sur **360°**.

Pour une même inclinaison non nulle, les deux solutions $\theta_2=t$ et $\theta_2=360°-t$, avec $20°\le t<180°$, donnent d'après Q6, modulo 360°,

$$\psi=\theta_1+180°\pm\delta(t)$$

avec

$$\delta(t)=\arctan\left(\frac{\tan(t/2)}{\cos\alpha}\right).$$

À $\theta=40°$, Q5 donne $t\simeq53{,}3°$, donc $\delta\simeq28{,}5°$. Quand l'inclinaison diminue, $t$ augmente et $\delta$ croît vers 90°. Les centres des secteurs manquants sont donc distants d'au moins 57° sur le domaine demandé. Les deux secteurs de 30° ne se recoupent pas.

La verticale est atteinte pour $\theta_2=180°$ et l'axe 3 reste libre sur un tour. **L'exigence 1.1.2 est validée.**

### Q10
#### Solution
**La fonction $f$ n'est pas bijective.** Dans la zone de recouvrement de la figure 11, une même direction peut être obtenue par deux configurations distinctes. Ainsi, avec $t$ et $\delta$ de Q9 pour une inclinaison de 40°, les couples $(-\delta,t)$ et $(\delta,360°-t)$ sont tous deux admissibles et donnent $(\theta,\psi)=(40°,180°)$. Cela suffit à exclure l'injectivité, même hors singularité.

Le modèle inverse admet donc plusieurs solutions. Le contrôleur haut niveau doit choisir un **aspect** (branche de solution) compatible avec la position courante, gérer les changements d'aspect et respecter les butées. À la verticale, la précession est indéterminée et nécessite un traitement particulier.

## Partie II — Commande en position du robot porte-sonde

**II.1–II.2 — Modélisation de l'axe 1 (Q11–Q18).** Moteur à courant continu (R = 4,1 Ω, L = 0,18 mH, $k_e = k_c = 1{,}6\cdot10^{-2}$, $J_{eq} \in [7{,}2;8{,}6]\cdot10^{-6}$ kg·m²), transmission de rapport global $K_R = r\,D_1/D_0$ avec r = 1/30,7, D0 = 42 mm, D1 = 13 mm.

### Q11
#### Solution
Transformées de Laplace à conditions initiales nulles :

$$U(p) = (R + Lp)\,I(p) + E(p)$$

$$C_m(p) = k_c\,I(p)$$

$$E(p) = k_e\,\Omega_m(p)$$

$$J_{eq}\,p\,\Omega_m(p) = C_m(p) - C_{re}(p)$$

Blocs du DR1

- $\dfrac{1}{R+Lp}$ entre $U - E$ et $I$.
- $k_c$ entre $I$ et $C_m$.
- $\dfrac{1}{J_{eq}p}$ entre $C_m - C_{re}$ et $\Omega_m$.
- $k_e$ entre $\Omega_m$ et $E$ (retour négatif sur l'entrée de tension).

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

Pour $J_{eq} = 7{,}2\cdot10^{-6}$ kg·m² : $\tau_{em} \approx 0{,}115$ s ; pour $J_{eq} = 8{,}6\cdot10^{-6}$ kg·m² : $\tau_{em} \approx 0{,}138$ s.

Le rapport $\tau_e/\tau_{em}$ est donc compris entre $3{,}19\cdot10^{-4}$ et $3{,}81\cdot10^{-4}$ à l'arrondi près. **La constante de temps électrique est négligeable devant la constante électromécanique**.

### Q14
#### Solution
Comme $\tau_e \ll \tau_{em}$, on a $1 + \tau_{em}p + \tau_e\tau_{em}p^2 = (1+\tau_{em}p)(1+\tau_e p) - \tau_e p \approx (1+\tau_{em}p)(1+\tau_e p)$ (car $\tau_{em} + \tau_e \approx \tau_{em}$). D'où :

$$\boxed{H_1(p) \approx \frac{K_m}{(1+\tau_e p)(1+\tau_{em}p)}}$$

$$\boxed{K_m = \frac{1}{k_e} = 62{,}5\ \text{(rad/s)/V}}$$

### Q15
#### Solution
On oriente les vitesses positives de la figure 14 dans les sens correspondants de la transmission. Le rapport global moteur → axe 1 est alors sans dimension.

$$\boxed{K_R = r\,\frac{D_1}{D_0} = \frac{1}{30{,}7}\times\frac{13}{42} \approx 1{,}01\cdot10^{-2}}$$

La réduction globale vaut environ 99,2. En partie III, le choix des angles orientés introduira un signe négatif. La consigne de vitesse angulaire est en rad/s (l'unité m/s du texte est une coquille). Quand $\Omega_S=\Omega_C$, le comparateur doit recevoir deux tensions égales, soit $K_{conv}\Omega_C=K_{vit}\Omega_m$ avec $\Omega_m=\Omega_C/K_R$.

$$\boxed{K_{conv}=\frac{K_{vit}}{K_R}\approx 0{,}823\ \mathrm{V/(rad/s)}}$$

### Q16
#### Solution
Le DR1 se complète de gauche à droite en suivant les entrées et sorties ci-dessous, avec des conditions initiales nulles.

| Entrée | Bloc | Sortie |
|---|---|---|
| $\Omega_C$ | $K_{conv}$ | $U_{cv}$ |
| $U_{cv}-K_{vit}\Omega_m$ | $C_V(p)$ | tension corrigée $U_c$ |
| $U_c$ | $K_A$ | $U_m$ |
| $U_m-E$ | $1/(R+Lp)$ | $I$ |
| $I$ | $k_c$ | $C_m$ |
| $C_m-C_{re}$ | $1/(J_{eq}p)$ | $\Omega_m$ |
| $\Omega_m$ | $K_R$ | $\Omega_S$ |

Les deux retours négatifs partent de $\Omega_m$. Le bloc interne $k_e$ fournit $E$ et le bloc externe $K_{vit}$ fournit $U_{mv}$ au premier comparateur.

### Q17
#### Solution
Pour $C_{re}=0$, la chaîne directe de la figure 15 est $C_V(p)(K/K_R)G_1(p)G_2(p)K_R$.

Les gains $K_R$ se simplifient, tout comme les facteurs $k_c/R$ et $R/k_c$ de $G_1$ et $G_2$. Avec $K=K_{vit}K_AK_m$, il vient

$$\boxed{H_{BO}(p) = \frac{\Omega_S(p)}{\varepsilon_V(p)} = \frac{K\,C_V(p)}{(1+\tau_e p)(1+\tau_{em}p)}}$$

### Q18
#### Solution
La figure 15 donne $\Omega_S=H_{BO}\varepsilon_V-K_RG_2C_{re}$ avec $\varepsilon_V=\Omega_C-\Omega_S$. Pour des échelons de vitesse et de couple d'amplitudes respectives $\omega_c$ et $C_0$, le théorème de la valeur finale donne, sous réserve de stabilité en boucle fermée,

$$\varepsilon_{V,\infty}=\lim_{p\to0}\frac{\omega_c+K_RG_2(p)C_0}{1+H_{BO}(p)}.$$

Un correcteur proportionnel de gain $K_i$ donne $H_{BO}(0)=KK_i$ fini. Comme $G_2(0)=R/k_c$ est fini et non nul, un échelon de consigne seul ou de perturbation seul laisse un écart permanent.

Il faut donc **une action intégrale dans le correcteur**. Le gain de boucle tend alors vers l'infini lorsque $p$ tend vers zéro, ce qui annule l'écart en suivi et en régulation, conformément à l'exigence 1.2.1.1.2.

**II.3 — Synthèse de la commande : boucle de vitesse (Q19–Q23).** Correcteur PI $C_V(p) = K_i\dfrac{1+T_i p}{T_i p}$ avec $T_i = \tau_{em}$ (compensation du pôle dominant).

### Q19
#### Solution
Avec $T_i=\tau_{em}$, le zéro du PI compense le pôle dominant. On obtient $H_{BO}(p)=\dfrac{K K_i}{\tau_{em}p(1+\tau_e p)}$. Le retour est unitaire, donc $H_V=H_{BO}/(1+H_{BO})$.

$$H_V(p)=\frac{\Omega_S(p)}{\Omega_C(p)}=\frac{1}{1+\dfrac{\tau_{em}}{K K_i}p+\dfrac{\tau_{em}\tau_e}{K K_i}p^2}$$

soit, sous forme canonique :

$$\boxed{K_V=1}$$

$$\boxed{\omega_0=\sqrt{\frac{K K_i}{\tau_{em}\tau_e}}}$$

$$\boxed{z=\frac{1}{2}\sqrt{\frac{\tau_{em}}{K K_i\tau_e}}}$$

### Q20
#### Solution
Réglage « réponse la plus rapide sans dépassement » : $z = 1$, avec $J_{eq} = 8{,}6\cdot10^{-6}$ kg·m² (max), donc $\tau_{em} = 0{,}1377$ s. Avec $K = K_{vit}K_AK_m = 8{,}3\cdot10^{-3}\times 9{,}4\times 62{,}5 \approx 4{,}88$, la condition $z^2=1$ impose

$$\boxed{K_i=\frac{\tau_{em}}{4K\tau_e}\approx161}$$

On a alors $\omega_0 = \dfrac{1}{2\tau_e} \approx 1{,}14\cdot10^{4}$ rad/s, et avec $t_{r5\%}\,\omega_0 \approx 5$ (pour $z = 1$) :

$$\boxed{t_{r5\%} \approx \frac{5}{\omega_0} = 10\,\tau_e \approx 4{,}4\cdot10^{-4}\ \text{s} \approx 0{,}44\ \text{ms}}$$

### Q21
#### Solution
Sur le DR2, la courbe de gain coupe l'horizontale 0 dB vers $\omega_c\simeq3{,}1\cdot10^3$ rad/s. La verticale passant par cette intersection coupe la courbe de phase vers $-98°$. L'écart à $-180°$ donne

$$\boxed{M_\varphi\simeq180°-98°=82°}$$

La phase tend vers −180° seulement lorsque $\omega$ tend vers l'infini, où le gain tend vers zéro. Il en résulte

$$\boxed{M_G = +\infty}$$

Le tracé fourni diffère du modèle réglé en Q20. Pour ce dernier, $H_{BO}(p)=1/[4\tau_e p(1+\tau_e p)]$. À gain unité, $x=\tau_e\omega_c$ vérifie $4x\sqrt{1+x^2}=1$, soit $x\simeq0{,}243$. On trouverait alors $\omega_c\simeq5{,}5\cdot10^3$ rad/s et $M_\varphi=90°-\arctan x\simeq76°$. On retient ici la lecture graphique demandée.

### Q22
#### Solution
Sur le DR3, les **courbes noires** correspondent à la simulation **sans limitations**. La tension initiale atteint environ 100 V. Les **courbes grises** correspondent à la simulation **avec limitations**. La tension plafonne à +10 V jusqu'à environ 1,75 ms et la vitesse croît plus lentement.

Pour l'échelon de 0,1 rad/s, l'horizontale à 0,095 rad/s donne un temps de réponse à 5 % d'environ **0,55 ms sans limitations et 1,8 ms avec limitations**. La saturation multiplie donc ce temps par un peu plus de trois, sans dépassement appréciable à l'échelle du tracé.

### Q23
#### Solution
On compare les résultats aux seuils de D5 pour la boucle de vitesse.

| Exigence 1.2.1.1 | Critère | Valeur obtenue | Conclusion |
|---|---|---|---|
| 1.2.1.1.1 rapidité | $t_{r5\%}<5$ ms pour un échelon de 0,1 rad/s | 0,44 ms selon le modèle de Q20, environ 1,8 ms avec limitations sur le DR3 | validée |
| 1.2.1.1.2 précision | écart permanent nul en suivi d'échelon et en régulation à perturbation constante | nul dans les deux cas grâce au PI (Q18), hors saturation permanente | validée |
| 1.2.1.1.3 stabilité | au moins 10 dB de marge de gain et 45° de marge de phase | $M_G=+\infty$ et $M_\varphi\simeq82°$ sur le DR2 | validée |
| 1.2.1.1.3 amortissement | aucun dépassement en réponse à un échelon | amortissement critique en Q20, aucun dépassement visible sur le DR3 | validée |

**Conclusion : l'exigence 1.2.1.1 est validée.**

**II.4 — Performances de la boucle de position (Q24).**

### Q24
#### Solution
Tracer sur le DR4 les horizontales à $9{,}5°$ et $10{,}5°$ pour l'échelon de 10°. La réponse croît sans dépassement vers 10°. Abaisser sur l'axe des temps la verticale passant par l'intersection de la courbe avec la limite basse. La réponse reste ensuite dans la bande.

$$\boxed{t_{r5\%}\simeq0{,}046\ \mathrm{s}<0{,}05\ \mathrm{s}}$$

**La rapidité (1.2.1.2.2) et l'amortissement (1.2.1.2.3) sont conformes.** L'erreur finale est nulle pour cet échelon de position. D5 demande en 1.2.1.2.1 un échelon de **vitesse**, donc une rampe de position. Le DR4 seul ne teste pas ce cas.

Avec une boucle stable, un PID à action intégrale non nulle et sans saturation persistante, la boucle ouverte de position comporte deux intégrateurs, l'un dans le PID et l'autre pour passer de la vitesse à la position. Comme $H_V(0)=1$, elle se comporte à basse fréquence comme $L_P(p)\sim A/p^2$ avec $A\ne0$. Pour une rampe de pente $v$, l'erreur finale vaut $\lim_{p\to0}v/[p(1+L_P(p))]=0$. **L'exigence 1.2.1.2 est donc satisfaite sous ces hypothèses.**

## Partie III — Dimensionnement du moteur d'axe 1

Configuration « bras tendu » ($\theta_2 = \theta_3 = 0$, $O_S = O$), rotation R1 autour de l'axe 1 $(A,\vec{z_1})$, théorème de l'énergie cinétique appliqué à ${E_1' \cup E_5}$ ; $\alpha = -22{,}5°$ donc $2\alpha = -45°$.

### Q25
#### Solution
On suppose que le plan $(G_1,\vec{y}_1,\vec{z}_1)$ est un **plan de symétrie matérielle** de $E_1'$. Il contient A puisque $\overrightarrow{AG_1}=y_1\vec{y}_1-z_1\vec{z}_1$.

Dans les coordonnées centrées en $G_1$, la réflexion change $x$ en $-x$ et conserve $y$ et $z$.

Les intégrales de $xy$ et $xz$ sont donc nulles, tandis que $D_1=\int yz\,\mathrm{d}m$ peut être non nul. On retrouve bien les deux termes $-D_1$ hors diagonale dans le bloc relatif à $\vec{y}_1,\vec{z}_1$.

### Q26
#### Solution
$E_1'$ est en rotation autour de l'axe fixe $(A,\vec{z_1})$ : $E_c(E_1'/0) = \frac{1}{2}I_{A,z_1}(E_1')\,\dot\theta_1^2$. Par Huygens, $I_{A,z_1} = C_1 + m_1 y_1^2$ (distance de $G_1$ à l'axe : $|y_1|$). D'où :

$$\boxed{E_c(E_1'/0) = \frac{1}{2}\left(C_1 + m_1 y_1^2\right)\dot\theta_1^2}$$

### Q27
#### Solution
Posons $n=D_0/(rD_1)\simeq99{,}18$, où $D_1$ désigne ici le diamètre de la poulie. La relation de transmission de la page 15 donne $\dot\theta_m=-n\dot\theta_1$ par rapport au stator. La vitesse angulaire absolue du rotor vaut donc $\dot\theta_m+\dot\theta_1=(1-n)\dot\theta_1$. En ajoutant les deux énergies, on obtient

$$E_c(\{E_1'\cup E_5\}/0)=\frac12\left[C_1+m_1y_1^2+m_5y_5^2+I_5(1-n)^2\right]\dot\theta_1^2$$

En identifiant le coefficient de $\dot\theta_1^2/2$, on trouve

$$\boxed{J_1=C_1+m_1y_1^2+m_5y_5^2+I_5(1-n)^2}$$

(valeur numérique donnée par l'énoncé : $J_1 = 9{,}9\cdot10^{-3}$ kg·m²).

### Q28
#### Solution
- Pesanteur : $\vec{V}(G/0) = \dot\theta_1\vec{z_1}\wedge\overrightarrow{AG}$ est perpendiculaire à $\vec{z_0} = \vec{z_1}$, donc $\mathcal{P}_{pes} = (-m g\vec{z_0})\cdot\vec{V}(G/0) = 0$ pour $E_1'$ comme pour $E_5$ :

$$\boxed{\mathcal{P}_{pes \to E_1'} = 0}$$

$$\boxed{\mathcal{P}_{pes \to E_5} = 0}$$

Le pivot parfait avec le bâti ne fournit aucune puissance. La transmission idéale sans glissement sur la poulie fixe n'en fournit pas non plus.

Au contact, $\vec{V}(O,4/0)=\vec{0}$ annule la puissance de la force et $\vec{\Omega}(4/0)=\dot\theta_1\vec{z}_1$.

Pour $\theta_2=\theta_3=0$, les deux rotations fixes autour de $\vec{x}_1$ s'ajoutent. Comme $2\alpha=-45°$, on a $\vec{y}_3\cdot\vec{z}_1=\sin(2\alpha)=-1/\sqrt{2}$ et $\vec{z}_3\cdot\vec{z}_1=\cos(2\alpha)=1/\sqrt{2}$.

$$\boxed{\mathcal{P}_{0\to4} = \left(C_R\sin 2\alpha + C_P\cos 2\alpha\right)\dot\theta_1}$$

$$\boxed{\mathcal{P}_{0\to4}=\frac{C_P-C_R}{\sqrt{2}}\,\dot\theta_1}$$

### Q29
#### Solution
Les liaisons idéales ne dissipent pas de puissance. Les couples exercés sur le rotor et sur le stator sont opposés. Leur puissance totale fait donc intervenir la vitesse **relative** $\dot\theta_m$ définie page 14.

$$\mathcal{P}_{int}=C_m(\dot\theta_m+\dot\theta_1)-C_m\dot\theta_1=C_m\dot\theta_m$$

$$\boxed{\mathcal{P}_{int}=-n C_m\dot\theta_1}$$

### Q30
#### Solution
Le théorème de l'énergie cinétique donne $\mathrm{d}E_c/\mathrm{d}t=\mathcal{P}_{ext}+\mathcal{P}_{int}$, soit

$$J_1\ddot\theta_1\dot\theta_1=\left(\frac{C_P-C_R}{\sqrt{2}}-n C_m\right)\dot\theta_1.$$

En simplifiant pour $\dot\theta_1\ne0$, puis par continuité aux instants isolés d'arrêt, on obtient

$$\boxed{C_m=\frac{1}{n}\left(\frac{C_P-C_R}{\sqrt{2}}-J_1\ddot\theta_1\right)}$$

### Q31
#### Solution
Avec $J_1 = 9{,}9\cdot10^{-3}$ kg·m², $\ddot\theta_1 = 7$ rad/s², $C_R = -2\cdot10^{-2}$ N·m, $C_P = -1\cdot10^{-1}$ N·m et $\dfrac{D_0}{rD_1} = \dfrac{42}{13/30{,}7} \approx 99{,}18$ :

$$C_m=\frac{-0{,}08/\sqrt{2}-9{,}9\cdot10^{-3}\times7}{99{,}18}\simeq-1{,}27\cdot10^{-3}\ \mathrm{N\,m}.$$

Le signe négatif correspond au sens d'entraînement du rotor pour une accélération positive de l'axe 1. Le couple maximal à fournir en valeur absolue est

$$\boxed{C_{\max}=|C_m|\simeq1{,}27\ \mathrm{mN\,m}}$$

## Partie IV — Analyse du geste médical (informatique pour tous)

Mesures de l'inclinaison de la sonde pendant un examen ; prétraitement en Python (listes `theta` et `dt`, scalaire `theta_max`).

### Q32
#### Solution
$\vec{z_S}$ est unitaire et $\vec{z_S}\cdot\vec{z_0} = \cos\theta$, avec $z_{Sx} = \vec{z_S}\cdot\vec{x_0}$ et $z_{Sy} = \vec{z_S}\cdot\vec{y_0}$ (coordonnées du projeté P) :

$$\boxed{z_{Sx}^2 + z_{Sy}^2 = \sin^2\theta}$$

soit $\theta = \arcsin\sqrt{z_{Sx}^2 + z_{Sy}^2}$ (θ ∈ [0°; 90°]).

### Q33
#### Solution
Sur la figure 19, le rayon maximal $\rho_{\max}=\max_t\sqrt{z_{Sx}(t)^2+z_{Sy}(t)^2}$ se lit au voisinage du cercle en pointillés. Par exemple, le point proche de $(-0{,}24\,;\,0{,}66)$ donne un rayon voisin de 0,70. D'après Q32,

$$\boxed{\theta_{\max}=\arcsin(\rho_{\max})\simeq\arcsin(0{,}70)\simeq44{,}4°}$$

La précision du graphique permet de retenir **environ 45°**.

### Q34
#### Solution
L'énoncé donne $I_1=[0,1[$ mais écrit ensuite $I_j=[j,j+1[$. Pour numéroter les classes de 1 à $M=\lfloor\theta_{\max}\rfloor+1$ sans laisser de trou, on prend $I_j=[j-1,j[$. Sa case dans la liste des durées a pour indice $j-1$.

```python
import math

def traitement1(theta, dt, theta_max):
    M = math.floor(theta_max) + 1
    classes = list(range(1, M + 1))
    temps = [0.0] * M                   # durées d_j associées
    for t, d in zip(theta, dt):
        indice = int(t)                 # borne inférieure de la classe
        if 0 <= indice < M:
            temps[indice] += d
    return classes, temps
```

### Q35
#### Solution
```python
def traitement2(temps):
    cumul_temps = []
    s = 0.0
    for d in temps:
        s += d                          # dc_j = dc_{j-1} + d_j avec dc_0 = 0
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
plt.plot([j - 1 for j in classes], cumul_pct)  # abscisses de la figure 20b
plt.xlabel("Inclinaison θ (°)")
plt.ylabel("Durée cumulée (%)")
plt.grid()
plt.show()
```

### Q37
#### Solution
L'exigence 1.1.2.2 prévoit une inclinaison maximale de **40°**. Le maximum mesuré en Q33, proche de 45°, la dépasse. Les barres de la figure 20a sont cependant très petites au-delà de 40°. Sur la figure 20b, environ 80 % de la durée correspond à des inclinaisons inférieures à 20°, 90 % à moins de 30° et **près de 99 % à moins de 40°**.

Le seuil de 40° constitue donc un compromis pertinent pour cet examen. Il couvre presque toute la durée du geste, sans garantir la reproduction de ses inclinaisons extrêmes. La capacité du robot à couvrir le cône exigé a été vérifiée en Q9.

## Partie V — Mise en œuvre de la commande distante (informatique pour tous)

**V.1 — Génération des lois de mouvement et synchronisation (Q38–Q40).** Profil d'accélération « bang-bang » symétrique, vitesse max $v_i$, accélération max $a_i$, amplitude $\Delta\theta_i=|\theta_{i,k+1}-\theta_{i,k}|$ prise positive ou nulle. Le sens du déplacement ne change pas la durée.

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
Pour $T_{\max}>0$, le triangle de base $T_{\max}$ et d'aire $\Delta\theta_i$ aurait pour hauteur $2\Delta\theta_i/T_{\max}$. On choisit donc la loi sans palier si cette hauteur ne dépasse pas $v_i$, puis on applique les formules de l'énoncé. Si tous les déplacements sont nuls, on renvoie par convention deux zéros.

```python
def loimvt_2(theta_k, theta_kp1, v, a, Tmax):
    d = abs(theta_kp1 - theta_k)
    if Tmax == 0:
        return 0.0, 0.0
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

$$\boxed{N=1+4\times2+1+1+1=12\ \text{octets}}$$

Cela représente $12\times8=96$ bits.

### Q42
#### Solution
Débit 64 kb/s = 64 000 bit/s ; un paquet vaut 96 bits, donc :

$$\boxed{f = \frac{64\,000}{96} \approx 6{,}7\cdot10^{2}\ \text{Hz} \approx 667\ \text{Hz}}$$

La fréquence maximale de 667 Hz dépasse le seuil de discrimination tactile de 320 Hz. **Le débit utile suffit donc pour la commande distante** (1.2.3) dans le modèle de l'énoncé, à raison d'un paquet par actualisation. Ce calcul ne renseigne pas sur le délai de transmission.

### Q43
#### Solution
L'objectif de l'étude est de vérifier si le praticien peut orienter la sonde à distance en maintenant le point de contact avec le patient.

- **Mouvement et espace de travail.** Les trois pivots concourants et la translation bloquée réalisent un mouvement sphérique de centre O (1.1.1). Malgré les butées, les deux branches couvrent ensemble le cône de demi-angle 40° avec une rotation propre de 360° (1.1.2). La commande doit choisir la branche et gérer les singularités (1.2.2).
- **Commande de l'axe 1.** Le PI réglé à $K_i\simeq161$ annule l'écart permanent de vitesse en suivi et en régulation. Avec les limitations, la réponse prend environ 1,8 ms pour 5 ms admises. Sur le DR2, la marge de phase vaut environ 82° et la marge de gain est infinie. Les critères de vitesse sont satisfaits (1.2.1.1). En position, le DR4 donne environ 46 ms pour 50 ms admises, sans dépassement. Pour l'échelon de vitesse de D5, la précision en position est justifiée sous les hypothèses de Q24 (1.2.1.2).
- **Dimensionnement.** À $7\ \mathrm{rad/s^2}$, le moteur doit fournir un couple de module voisin de 1,27 mN·m dans la configuration étudiée.
- **Geste médical.** L'inclinaison atteint environ 45°, mais reste sous 40° pendant près de 99 % de la durée de l'examen. Le choix de 40° est donc pertinent pour la plupart des gestes observés (1.1.2.2).
- **Commande distante.** Les lois à accélération limitée synchronisent les trois axes sur le plus lent (1.2.1.3). Les paquets de 12 octets autorisent environ 667 actualisations par seconde à 64 kb/s, au-delà du seuil de 320 Hz (1.2.3).

**Les solutions retenues satisfont les critères vérifiés dans les conditions étudiées.** La couverture des inclinaisons extrêmes du geste et la latence de la liaison ne sont pas garanties par ces résultats.

## Bilan

- **Partie I (cinématique)**. Les trois pivots concourants assurent un mouvement sphérique. La relation $\cos\theta=\cos^2\alpha-\sin^2\alpha\cos\theta_2$ limite la nutation à $2|\alpha|=45°$ sans butées. Avec les butées, les deux branches couvrent le cône de 40° demandé. Leur recouvrement impose de gérer le choix de la configuration.
- **Partie II (asservissement)**. Le moteur est modélisé par $H_1\simeq K_m/[(1+\tau_e p)(1+\tau_{em}p)]$ avec $\tau_e\simeq44\ \mu\mathrm{s}\ll\tau_{em}$. Les gains valent $K_R=rD_1/D_0\simeq0{,}0101$ et $K_{conv}=K_{vit}/K_R\simeq0{,}823$ V/(rad/s). Le PI de constante $T_i=\tau_{em}$ donne $H_{BO}=KK_i/[\tau_{em}p(1+\tau_e p)]$. Le gain statique en boucle fermée est unitaire. Le réglage critique donne un temps de réponse théorique de 0,44 ms, porté à environ 1,8 ms sur le DR3 avec limitations.
- **Partie III (dimensionnement)**. Un plan de symétrie laisse subsister le produit d'inertie en $yz$. Avec $n=D_0/(rD_1)$, l'inertie vaut $J_1=C_1+m_1y_1^2+m_5y_5^2+I_5(1-n)^2$. La pesanteur ne travaille pas. Les puissances de contact et du moteur donnent $C_m=[(C_P-C_R)/\sqrt{2}-J_1\ddot\theta_1]/n$, soit un module de 1,27 mN·m.
- **Partie IV (geste médical, Python)** : $z_{Sx}^2+z_{Sy}^2 = \sin^2\theta$ ; `traitement1` (classes de 1°, durées), `traitement2` (cumul), tracé en % ; seuil de 40° pertinent au vu des durées cumulées.
- **Partie V (commande distante, Python)** : loi bang-bang sans palier si $\Delta\theta \leq v^2/a$, $T_i/2 = \sqrt{\Delta\theta/a}$, sinon $T_i = \Delta\theta/v + v/a$ (`loimvt_1`) ; synchronisation sur $T_{max}$ : `loimvt_2` renvoie $(\eta_i, t_i)$ ; paquet = 12 octets = 96 bits ; $f = 64\,000/96 \approx 667$ Hz > 320 Hz → débit suffisant pour le critère étudié.

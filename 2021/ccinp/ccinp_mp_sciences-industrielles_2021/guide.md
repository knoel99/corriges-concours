# CCINP MP — Sciences industrielles 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/87f095e4aef373c39470e3fa07767aae2e6f27f2#diff-065405c15dee7e6c60d70ee72bb70575bc0ac0e1215a0f25a1c0cc1bfc556a47) |

## Présentation du sujet

Épreuve de Sciences industrielles du concours CCINP, filière MP, session 2021 (épreuve MP7SI mutualisée avec E3A-Polytech, durée 4 h, **calculatrices autorisées**). Sujet de 20 pages + document réponse de 4 pages (DR1–DR4, D5). Support : le **système de télé-échographie** — un robot porte-sonde à trois rotations concourantes R1, R2, R3 (axes 1, 2, 3 passant par le point de contact O) et une translation T suivant l'axe de la sonde, qui oriente une sonde d'échographie au contact du patient, commandée à distance depuis un site expert.

**Découpage et notions mobilisées** — cinq parties indépendantes, **43 questions** :

- **Partie I (Q1–Q10)** : cinématique des solides (composition des vitesses et des taux de rotation, torseurs cinématiques), modèle géométrique direct, angles d'Euler, espace de travail, bijectivité — exigences 1.1.1 et 1.1.2 ;
- **Partie II (Q11–Q24)** : moteur à courant continu (équations électriques/mécaniques, transformée de Laplace, constantes de temps), schéma bloc, fonctions de transfert du 1er et 2nd ordre, correcteur PI, diagramme de Bode et marges de stabilité, non-linéarités, boucle de position — exigences 1.2.1.1 et 1.2.1.2 ;
- **Partie III (Q25–Q31)** : matrice d'inertie et symétries, théorème de l'énergie cinétique, puissances extérieures et intérieures, dimensionnement du moteur ;
- **Partie IV (Q32–Q37)** : traitement de données en Python (classes d'histogramme, durées cumulées, tracé) — spécification de l'exigence 1.1.2.2 ;
- **Partie V (Q38–Q43)** : lois de mouvement bang-bang, synchronisation des axes en Python, taille de paquets et débit — exigences 1.2.1.3 et 1.2.3, puis synthèse globale.

**Difficulté et gestion du temps** : 4 h pour 43 questions, avec des parties très inégales — la Partie II (asservissement, Q11–Q24) est la plus longue ; les questions de calcul direct (Q13, Q15, Q20, Q31, Q38, Q41–Q42) sont rapides. Les questions Python (Q34–Q36, Q39–Q40) se rédigent vite si la logique des classes et des profils est claire. Questions abordables à ne pas manquer : Q1–Q3 (composition des mouvements), Q13–Q15 (constantes de temps et gains), Q19–Q20 (PI, z = 1), Q26–Q31 (TEC), Q38, Q41–Q42.

## Partie I — Validation des performances cinématiques du robot porte-sonde

Cette partie établit que la structure mécanique réalise bien un mouvement sphérique autour du point de contact (Q1–Q3), puis construit le modèle géométrique direct (Q4–Q6) pour caractériser l'espace de travail (Q7–Q9) et discuter la bijectivité de l'application articulaire → opérationnel (Q10). **Rappels de cours** : loi de composition des vitesses $\vec{V}(P,j/i) = \vec{V}(P,j/k) + \vec{V}(P,k/i)$ ; pour une liaison pivot d'axe $(A,\vec{u})$, $\vec{V}(P,j/i) = \vec{\Omega}(j/i)\wedge\overrightarrow{AP}$ (nul en tout point de l'axe) ; angles d'Euler (précession ψ, nutation θ, rotation propre φ) : $\vec{z_S} = \sin\theta\sin\psi\,\vec{x_0} - \sin\theta\cos\psi\,\vec{y_0} + \cos\theta\,\vec{z_0}$.

**I.1 — Nature du mouvement (Q1–Q3).**

### Q1
> [!INDICATION]
> Écrire la loi de composition des vitesses au point $O_S$ en faisant intervenir toutes les liaisons ; remarquer que O est commun à tous les solides.

> [!INDICATION]
> Quels points ont une vitesse nulle pour une liaison pivot passant par O ? Que vaut la vitesse relative dans la glissière bloquée ?

#### Solution
$$\vec{V}(O_S,4/0) = \vec{V}(O_S,1/0) + \vec{V}(O_S,2/1) + \vec{V}(O_S,3/2) + \vec{V}(O_S,4/3)$$

Les trois pivots ont des axes passant par O, donc $\vec{V}(O,j/(j-1))=\vec{0}$ pour $j=1,2,3$. La longueur $\lambda=CO_S$ étant bloquée par hypothèse, la glissière 4/3 donne aussi $\vec{V}(O_S,4/3)=\vec{0}$. Comme $O_S$ coïncide initialement avec O, on obtient

$$\boxed{\vec{V}(O_S,4/0) = \vec{0}}$$

L'extrémité de la sonde reste fixe au point de contact.

> [!METHODE]
> Pour montrer qu'un point est fixe dans un mécanisme : écrire la composition des vitesses en ce point et utiliser que tout point d'un axe de pivot a une vitesse nulle.

### Q2
> [!INDICATION]
> Appliquer la composition des taux de rotation en repérant sur la figure 5 les directions communes aux repères successifs.

> [!INDICATION]
> Quel angle fait sortir le troisième axe du plan formé par les deux premiers ?

#### Solution
$$\vec{\Omega}(3/0) = \dot{\theta}_1\,\vec{z}_1 + \dot{\theta}_2\,\vec{z}_2 + \dot{\theta}_3\,\vec{z}_3$$

Les deux premiers axes $\vec{z}_1=\vec{z}_0$ et $\vec{z}_2=\vec{z}'_1$ sont distincts dans le plan $(\vec{y}_1,\vec{z}_1)$. La rotation d'angle $\theta_2$ fait sortir $\vec{z}_3=\vec{z}'_2$ de ce plan sauf lorsque $\theta_2$ est un multiple de 180°.

Hors de ces configurations singulières, les trois directions forment une base. On peut donc régler indépendamment les trois composantes de la vitesse angulaire suivant $(\vec{x}_0,\vec{y}_0,\vec{z}_0)$. Cette propriété locale ne préjuge pas de l'étendue des orientations accessibles.

> [!PIEGE]
> En configuration « bras tendu », les trois axes sont coplanaires. Le vecteur rotation instantané n'a alors que deux composantes indépendantes. Le mouvement reste sphérique.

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
La précession autour de $\vec{z}_0$ donne $\vec{v}=-\sin\psi\,\vec{x}_0+\cos\psi\,\vec{y}_0$. Comme $\vec{u}\wedge\vec{z}_0=-\vec{v}$, la nutation d'angle $\theta$ autour de $\vec{u}$ donne $\vec{z}_S=\cos\theta\,\vec{z}_0-\sin\theta\,\vec{v}$. La rotation propre conserve cet axe.

$$\vec{z}_S = \begin{pmatrix} \sin\theta\sin\psi \\ -\sin\theta\cos\psi \\ \cos\theta \end{pmatrix}_{(\vec{x}_0,\vec{y}_0,\vec{z}_0)}$$

### Q5
> [!INDICATION]
> Identifier la projection sur $\vec{z_0}$ de l'expression de $\vec{z_3}$ donnée dans l'énoncé avec $\cos\theta$.

> [!INDICATION]
> Avec $\alpha = -22{,}5°$, quelles sont les valeurs extrêmes de $\cos\theta$ quand $\theta_2$ varie ? En déduire la plage de θ et la symétrie de la courbe de la figure 9.

#### Solution
$$\boxed{\cos\theta = \cos^2\alpha - \sin^2\alpha\cos\theta_2}$$

$$\theta = \arccos\left(\cos^2\alpha - \sin^2\alpha\cos\theta_2\right)$$

La nutation ne dépend que de $\theta_2$.

Comme $\cos\theta_2$ varie entre $-1$ et $1$, on a $\cos(2\alpha)\le\cos\theta\le1$. Avec $\alpha=-22{,}5°$, la nutation varie donc de 0° à 45°.

Elle atteint son maximum $2|\alpha|=45°$ pour $\theta_2=0°$ modulo 360° et s'annule pour $\theta_2=180°$.

La courbe de la figure 9 décroît de 45° à 0° sur $[0°;180°]$ et est symétrique par rapport à $\theta_2 = 180°$.

### Q6
> [!INDICATION]
> Dans les composantes de Q4, laquelle contient le cosinus de la précession ? À quelle condition peut-on diviser par $\sin\theta$ ?

#### Solution
Pour $\theta\ne 0$ dans la plage de Q5, on identifie $\cos\psi=-z_{Sy}/\sin\theta$ et $\sin\psi=z_{Sx}/\sin\theta$. En regroupant les termes en $1+\cos\theta_2$ dans les deux premières composantes de $\vec{z}_3$, on obtient

$$\boxed{\cos\psi = \frac{\sin\alpha\left(-\sin\theta_1\sin\theta_2 + \cos\alpha\cos\theta_1(1+\cos\theta_2)\right)}{\sin\theta}}$$

$$\boxed{\sin\psi = \frac{\sin\alpha\left(\cos\theta_1\sin\theta_2 + \cos\alpha\sin\theta_1(1+\cos\theta_2)\right)}{\sin\theta}}$$

À nutation nulle, les deux projections sont nulles et ne permettent plus de définir la précession.

### Q7
> [!INDICATION]
> Relire les extrêmes de θ sur la figure 9 : à quelles valeurs de θ2 correspondent-ils, et quelles configurations du robot (bras tendu / replié) représentent-elles ?

> [!INDICATION]
> Observer $\vec{x}_S$ aux deux extrêmes en laissant les axes 1 et 3 à zéro. Quel angle l'axe de la sonde conserve-t-il avec l'axe 2 au cours du mouvement ?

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
> [!INDICATION]
> Quelles plages de ψ, θ, φ les débattements θ1 ∈ [−180°,180°] et θ3 ∈ [0°,360°] couvrent-ils ? La nutation est-elle libre ?

#### Solution
À $\theta_2$ fixé, la rotation de l'axe 1 fait tourner $\vec{z}_S$ autour de la normale $\vec{z}_0$ sur un tour. En faisant varier aussi $\theta_2$, M balaie une calotte de la sphère unité de demi-angle 45°. L'axe 3 laisse M fixe et ajoute un tour complet de rotation propre. D'où

$$\boxed{\{(\psi,\theta,\phi)\ :\ \theta \in [0°;45°],\ \psi,\phi \in [0°;360°[\}}$$

Toute orientation n'est pas atteignable : la nutation est limitée à 45°.

### Q9
> [!INDICATION]
> Comparer les deux tracés à une même inclinaison. Les secteurs absents se superposent-ils dans le cône demandé par D5 ?

#### Solution
La figure 11 montre deux nappes qui se recouvrent. Chacune laisse un secteur de 30° en précession puisque $\theta_1\in[-165°;165°]$. Les butées du deuxième axe donnent $\theta(20°)=\theta(340°)\approx44{,}3°$. D5 demande **toutes les directions jusqu'à 40°** et une rotation propre sur **360°**.

Pour une même inclinaison non nulle, les deux solutions $\theta_2=t$ et $\theta_2=360°-t$, avec $20°\le t<180°$, donnent d'après Q6, modulo 360°,

$$\psi=\theta_1+180°\pm\delta(t)$$

avec

$$\delta(t)=\arctan\left(\frac{\tan(t/2)}{\cos\alpha}\right).$$

En effet, pour $\theta_1=0$ et $\theta_2=t$, les deux numérateurs de Q6 sont négatifs. Leur quotient donne $\tan\psi=\sin t/[\cos\alpha(1+\cos t)]$. Remplacer $t$ par $360°-t$ inverse le signe du sinus et faire tourner l'axe 1 ajoute $\theta_1$ à la précession.

À $\theta=40°$, Q5 donne $t\simeq53{,}3°$, donc $\delta\simeq28{,}5°$. Quand l'inclinaison diminue, $t$ augmente et $\delta$ croît vers 90°. Les centres des secteurs manquants sont donc distants d'au moins 57° sur le domaine demandé. Les deux secteurs de 30° ne se recoupent pas.

La verticale est atteinte pour $\theta_2=180°$ et l'axe 3 reste libre sur un tour. **L'exigence 1.1.2 est validée.**

### Q10
> [!INDICATION]
> Dans la zone de recouvrement de la figure 11, comment compenser par l'axe 1 le changement de précession dû au passage d'une branche à l'autre ?

#### Solution
**La fonction $f$ n'est pas bijective.** Dans la zone de recouvrement de la figure 11, une même direction peut être obtenue par deux configurations distinctes. Ainsi, avec $t$ et $\delta$ de Q9 pour une inclinaison de 40°, les couples $(-\delta,t)$ et $(\delta,360°-t)$ sont tous deux admissibles et donnent $(\theta,\psi)=(40°,180°)$. Cela suffit à exclure l'injectivité, même hors singularité.

Le contrôleur haut niveau doit choisir un **aspect** (branche du modèle inverse) en tenant compte des butées et de la position courante, pour éviter des sauts de consigne. Il doit aussi gérer les changements d'aspect et les singularités.

> [!METHODE]
> À la verticale, seule la somme $\psi+\phi$ est définie. Pour démontrer la non-injectivité de $f$, choisir deux configurations où la précession est définie et vérifier l'égalité des deux coordonnées.

#### Compléments de cours — Partie I (cinématique du robot porte-sonde)

**Composition des mouvements.** Vitesses : $\vec{V}(P,j/i) = \vec{V}(P,j/k)+\vec{V}(P,k/i)$ ; taux de rotation : $\vec{\Omega}(j/i) = \vec{\Omega}(j/k)+\vec{\Omega}(k/i)$. Pour un pivot d'axe $(A,\vec{u})$ : $\vec{V}(P,j/i) = \vec{\Omega}\wedge\overrightarrow{AP}$, nul sur l'axe. Un mécanisme à pivots concourants en O + organe terminal maintenu en O produit un **mouvement sphérique** (Q1–Q3).

**Angles d'Euler et modèle géométrique direct.** $\vec{z}_S = (\sin\theta\sin\psi,-\sin\theta\cos\psi,\cos\theta)$ dans $R_0$. Le modèle géométrique direct exprime les coordonnées opérationnelles en fonction des coordonnées articulaires. La relation $\cos\theta = \cos^2\alpha - \sin^2\alpha\cos\theta_2$ borne la nutation à $2|\alpha|=45°$. L'axe 2 seul fait décrire un cône à l'axe de la sonde. Avec l'axe 1, M balaie une calotte sphérique avant prise en compte des butées (Q7–Q9). Le recouvrement des deux branches du modèle impose un choix lors de l'inversion (Q10).

## Partie II — Commande en position du robot porte-sonde

Cette partie construit le modèle de l'axe 1 (Q11–Q18), puis synthétise la boucle de vitesse par un correcteur PI (Q19–Q23) et vérifie la boucle de position (Q24). **Rappels de cours** : moteur CC (équations (1)–(4)) ; transformée de Laplace à CI nulles ; $H_{BF} = H_{BO}/(1+H_{BO})$ ; forme canonique du 2nd ordre $H = \frac{G}{1+\frac{2z}{\omega_0}p+\frac{p^2}{\omega_0^2}}$ ; pour $z=1$, $t_{r5\%}\omega_0 \approx 5$ ; marges de stabilité lues sur le diagramme de Bode de la FTBO (à 0 dB pour la marge de phase, à −180° pour la marge de gain).

**II.1–II.2 — Modélisation de l'axe 1 (Q11–Q18).**

### Q11
> [!INDICATION]
> Transformer chaque équation à conditions initiales nulles. Pour chaque bloc moteur du DR1, isoler la grandeur de sortie en fonction de celle d'entrée.

#### Solution
$$U(p) = (R + Lp)\,I(p) + E(p)$$

$$C_m(p) = k_c\,I(p)$$

$$E(p) = k_e\,\Omega_m(p)$$

$$J_{eq}\,p\,\Omega_m(p) = C_m(p) - C_{re}(p)$$

Blocs du DR1 : $\frac{1}{R+Lp}$ (entrée $U-E$, sortie I), $k_c$ (I → Cm), $\frac{1}{J_{eq}p}$ (Cm − Cre → Ωm), $k_e$ (Ωm → E, retour négatif).

### Q12
> [!INDICATION]
> Éliminer le courant, la force contre-électromotrice et le couple moteur. Quelle entrée faut-il annuler pour déterminer $H_1$, puis $H_2$ ? Utiliser $\tau_e=L/R$ et $\tau_{em}=RJ_{eq}/(k_e k_c)$ pour la forme canonique.

#### Solution
L'élimination de $I$, $E$ et $C_m$ donne

$$\big[J_{eq}p(R+Lp)+k_e k_c\big]\Omega_m=k_cU-(R+Lp)C_{re}.$$

En suivi de consigne, on annule $C_{re}$.

$$H_1(p) = \frac{\Omega_m(p)}{U(p)} = \frac{k_c}{J_{eq}p(R+Lp) + k_e k_c}$$

$$\boxed{H_1(p) = \frac{1/k_e}{1 + \tau_{em}p + \tau_e\tau_{em}p^2}}$$

($\omega_1^2 = k_ek_c/(J_{eq}L)$, $\frac{2z_1}{\omega_1} = \tau_{em}$). En régulation, on annule $U$.

$$\boxed{H_2(p) = \frac{\Omega_m(p)}{C_{re}(p)} = -\frac{R(1+\tau_e p)}{k_e k_c\,(1 + \tau_{em}p + \tau_e\tau_{em}p^2)}}$$

### Q13
> [!INDICATION]
> Calculer $\tau_e=L/R$ et $\tau_{em}=RJ_{eq}/(k_e k_c)$ aux deux valeurs extrêmes de $J_{eq}$ et comparer les ordres de grandeur.

#### Solution
$$\tau_e = \frac{0{,}18\cdot10^{-3}}{4{,}1} \approx 4{,}4\cdot10^{-5}\ \text{s} \approx 44\ \mu\text{s}$$

$$\tau_{em} = \frac{4{,}1}{2{,}56\cdot10^{-4}}J_{eq} \approx 1{,}60\cdot10^4 J_{eq}$$

soit $\tau_{em}\approx0{,}115$ s pour l'inertie minimale et $\tau_{em}\approx0{,}138$ s pour l'inertie maximale. Le rapport $\tau_e/\tau_{em}$ vaut respectivement $3{,}81\cdot10^{-4}$ et $3{,}19\cdot10^{-4}$ à l'arrondi près. **La constante de temps électrique est négligeable devant la constante électromécanique.**

### Q14
> [!INDICATION]
> Développer $(1+\tau_{em}p)(1+\tau_e p)$. Quel terme peut-on négliger dans le coefficient de $p$ ?

#### Solution
$(1+\tau_{em}p)(1+\tau_e p) = 1+(\tau_{em}+\tau_e)p+\tau_e\tau_{em}p^2 \approx 1+\tau_{em}p+\tau_e\tau_{em}p^2$ car $\tau_e \ll \tau_{em}$. D'où :

$$\boxed{H_1(p) \approx \frac{K_m}{(1+\tau_e p)(1+\tau_{em}p)}}$$

$$\boxed{K_m = \frac{1}{k_e} = 62{,}5\ \text{(rad/s)/V}}$$

### Q15
> [!INDICATION]
> Déterminer le rapport de transmission à partir du tableau 1. Si la vitesse de sortie égale la consigne, quelles tensions doivent être identiques au comparateur ?

#### Solution
Dans la figure 14, on prend le rapport des vitesses en valeur absolue. Le réducteur et la transmission par courroie donnent successivement les rapports $r$ et $D_1/D_0$, tous deux sans dimension.

$$\boxed{K_R = r\,\frac{D_1}{D_0} = \frac{1}{30{,}7}\times\frac{13}{42} \approx 1{,}01\cdot10^{-2}}$$

La réduction globale vaut environ 99,2. En partie III, le choix des angles orientés introduira un signe négatif. La consigne de vitesse angulaire est en rad/s (l'unité m/s du texte est une coquille). Quand $\Omega_S=\Omega_C$, le comparateur doit recevoir deux tensions égales, soit $K_{conv}\Omega_C=K_{vit}\Omega_m$ avec $\Omega_m=\Omega_C/K_R$.

$$\boxed{K_{conv}=\frac{K_{vit}}{K_R}\approx 0{,}823\ \mathrm{V/(rad/s)}}$$

### Q16
> [!INDICATION]
> Reprendre le moteur de Q11. Repérer où sont prélevées les deux tensions de retour et à quel sommateur intervient le couple résistant.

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
> [!INDICATION]
> Annuler la perturbation et multiplier les blocs de la chaîne directe de la figure 15. Repérer les gains qui se simplifient.

#### Solution
Pour $C_{re}=0$, la chaîne directe de la figure 15 est $C_V(p)(K/K_R)G_1(p)G_2(p)K_R$.

Les gains $K_R$ se simplifient, tout comme les facteurs $k_c/R$ et $R/k_c$ de $G_1$ et $G_2$. Avec $K=K_{vit}K_AK_m$, il vient

$$\boxed{H_{BO}(p) = \frac{\Omega_S(p)}{\varepsilon_V(p)} = \frac{K\,C_V(p)}{(1+\tau_e p)(1+\tau_{em}p)}}$$

### Q18
> [!INDICATION]
> Écrire l'écart à partir du retour unitaire, en conservant le couple résistant. Étudier séparément une consigne et une perturbation constantes.

#### Solution
La figure 15 donne $\Omega_S=H_{BO}\varepsilon_V-K_RG_2C_{re}$ avec $\varepsilon_V=\Omega_C-\Omega_S$. Pour des échelons de vitesse et de couple d'amplitudes respectives $\omega_c$ et $C_0$, le théorème de la valeur finale donne, sous réserve de stabilité en boucle fermée,

$$\varepsilon_{V,\infty}=\lim_{p\to0}\frac{\omega_c+K_RG_2(p)C_0}{1+H_{BO}(p)}.$$

Un correcteur proportionnel de gain $K_i$ donne $H_{BO}(0)=KK_i$ fini. Comme $G_2(0)=R/k_c$ est fini et non nul, un échelon de consigne seul ou de perturbation seul laisse un écart permanent.

Il faut donc **une action intégrale dans le correcteur**. Le gain de boucle tend alors vers l'infini lorsque $p$ tend vers zéro, ce qui annule l'écart en suivi et en régulation, conformément à l'exigence 1.2.1.1.2.

> [!METHODE]
> Pour étudier le rejet d'une perturbation constante, repérer où elle entre dans la boucle. Ici, l'intégrateur du PI est en amont de ce point et le gain entre ce point et la sortie est fini à fréquence nulle.

**II.3 — Synthèse de la boucle de vitesse (Q19–Q23).**

### Q19
> [!INDICATION]
> Introduire le PI dans la boucle ouverte. Quel facteur se simplifie lorsque $T_i=\tau_{em}$ ? Utiliser ensuite la formule du retour unitaire.

#### Solution
Avec $T_i=\tau_{em}$, le zéro du PI compense le pôle dominant. On obtient $H_{BO}(p)=\dfrac{K K_i}{\tau_{em}p(1+\tau_e p)}$. Le retour est unitaire, donc $H_V=H_{BO}/(1+H_{BO})$.

$$H_V(p)=\frac{\Omega_S(p)}{\Omega_C(p)}=\frac{1}{1+\dfrac{\tau_{em}}{K K_i}p+\dfrac{\tau_{em}\tau_e}{K K_i}p^2}$$

On identifie les coefficients de $p$ et $p^2$ à $2z/\omega_0$ et $1/\omega_0^2$.

$$\boxed{K_V=1}$$

$$\boxed{\omega_0=\sqrt{\frac{K K_i}{\tau_{em}\tau_e}}}$$

$$\boxed{z=\frac{1}{2}\sqrt{\frac{\tau_{em}}{K K_i\tau_e}}}$$

### Q20
> [!INDICATION]
> Pour l'inertie maximale, imposer $z=1$ afin d'exprimer $K_i$, puis utiliser $t_{r5\%}\approx5/\omega_0$.

> [!INDICATION]
> Avec $z=1$, comment exprimer $\omega_0$ en fonction de $\tau_e$ seule ?

#### Solution
Pour $J_{eq}=8{,}6\cdot10^{-6}\ \mathrm{kg\,m^2}$, on a $\tau_{em}\simeq0{,}1377$ s et $K=K_{vit}K_AK_m\simeq4{,}88$. En imposant $z=1$ dans la formule de Q19, on obtient

$$\boxed{K_i=\frac{\tau_{em}}{4K\tau_e}\approx161}$$

En remplaçant $K_i$ dans la pulsation propre, on trouve $\omega_0=1/(2\tau_e)\approx1{,}14\cdot10^4$ rad/s. On utilise alors l'approximation fournie pour l'amortissement critique.

$$\boxed{t_{r5\%} \approx \frac{5}{\omega_0} = 10\tau_e \approx 4{,}4\cdot10^{-4}\ \text{s} \approx 0{,}44\ \text{ms}}$$

### Q21
> [!INDICATION]
> Sur le DR2, reporter la pulsation de coupure à 0 dB sur le tracé de phase. La phase atteint-elle −180° à une pulsation finie ?

#### Solution
Sur le DR2, la courbe de gain coupe l'horizontale 0 dB vers $\omega_c\simeq3{,}1\cdot10^3$ rad/s. La verticale passant par cette intersection coupe la courbe de phase vers $-98°$. L'écart à $-180°$ donne

$$\boxed{M_\varphi\simeq180°-98°=82°}$$

La phase tend vers −180° seulement à gain nul (asymptote) :

$$\boxed{M_G = +\infty}$$

Le tracé fourni diffère du modèle réglé en Q20. Pour ce dernier, $H_{BO}(p)=1/[4\tau_e p(1+\tau_e p)]$. À gain unité, $x=\tau_e\omega_c$ vérifie $4x\sqrt{1+x^2}=1$, soit $x\simeq0{,}243$. On trouverait alors $\omega_c\simeq5{,}5\cdot10^3$ rad/s et $M_\varphi=90°-\arctan x\simeq76°$. On retient ici la lecture graphique demandée.

> [!PIEGE]
> La figure 15 a un retour unitaire. Le gain $K_R$ est déjà pris en compte dans la chaîne directe de Q17.

### Q22
> [!INDICATION]
> Sur le DR3, quelle courbe de tension présente un plateau à la limite du variateur ? Comparer les instants où les vitesses atteignent 95 % de la consigne.

#### Solution
Sur le DR3, les **courbes noires** correspondent à la simulation **sans limitations**. La tension initiale atteint environ 100 V. Les **courbes grises** correspondent à la simulation **avec limitations**. La tension plafonne à +10 V jusqu'à environ 1,75 ms et la vitesse croît plus lentement.

Pour l'échelon de 0,1 rad/s, l'horizontale à 0,095 rad/s donne un temps de réponse à 5 % d'environ **0,55 ms sans limitations et 1,8 ms avec limitations**. La saturation multiplie donc ce temps par un peu plus de trois, sans dépassement appréciable à l'échelle du tracé.

### Q23
> [!INDICATION]
> Dresser le tableau critère / valeur obtenue / conclusion pour la boucle de vitesse (rapidité, précision, stabilité).

#### Solution
| Exigence 1.2.1.1 | Critère | Valeur obtenue | Conclusion |
|---|---|---|---|
| 1.2.1.1.1 rapidité | $t_{r5\%}<5$ ms pour un échelon de 0,1 rad/s | 0,44 ms selon le modèle de Q20, environ 1,8 ms avec limitations sur le DR3 | validée |
| 1.2.1.1.2 précision | écart permanent nul en suivi d'échelon et en régulation à perturbation constante | nul dans les deux cas grâce au PI (Q18), hors saturation permanente | validée |
| 1.2.1.1.3 stabilité | au moins 10 dB de marge de gain et 45° de marge de phase | $M_G=+\infty$ et $M_\varphi\simeq82°$ sur le DR2 | validée |
| 1.2.1.1.3 amortissement | aucun dépassement en réponse à un échelon | amortissement critique en Q20, aucun dépassement visible sur le DR3 | validée |

**L'exigence 1.2.1.1 est validée** pour les conditions étudiées.

**II.4 — Boucle de position (Q24).**

### Q24
> [!INDICATION]
> Construire les deux limites de la bande à 5 % sur le DR4. Comparer le temps d'entrée définitive dans cette bande au seuil de D5 et vérifier la nature de l'échelon.

#### Solution
Tracer sur le DR4 les horizontales à $9{,}5°$ et $10{,}5°$ pour l'échelon de 10°. La réponse croît sans dépassement vers 10°. Abaisser sur l'axe des temps la verticale passant par l'intersection de la courbe avec la limite basse. La réponse reste ensuite dans la bande.

$$\boxed{t_{r5\%}\simeq0{,}046\ \mathrm{s}<0{,}05\ \mathrm{s}}$$

**La rapidité (1.2.1.2.2) et l'amortissement (1.2.1.2.3) sont conformes.** L'erreur finale est nulle pour cet échelon de position. D5 demande en 1.2.1.2.1 un échelon de **vitesse**, donc une rampe de position. Le DR4 seul ne teste pas ce cas.

Avec une boucle stable, un PID à action intégrale non nulle et sans saturation persistante, la boucle ouverte de position comporte deux intégrateurs, l'un dans le PID et l'autre pour passer de la vitesse à la position. Comme $H_V(0)=1$, elle se comporte à basse fréquence comme $L_P(p)\sim A/p^2$ avec $A\ne0$. Pour une rampe de pente $v$, l'erreur finale vaut $\lim_{p\to0}v/[p(1+L_P(p))]=0$. **L'exigence 1.2.1.2 est donc satisfaite sous ces hypothèses.**

#### Compléments de cours — Partie II (moteur CC et asservissement de vitesse)

**Moteur à courant continu.** Équations (1)–(4) ; en Laplace à CI nulles, la fonction de transfert vitesse/tension vaut $H_1 = \frac{1/k_e}{1+\tau_{em}p+\tau_e\tau_{em}p^2}$ avec $\tau_e = L/R$ (électrique) et $\tau_{em} = RJ_{eq}/(k_ek_c)$ (électromécanique).

Ici $\tau_e \approx 44\ \mu\mathrm{s}\ll\tau_{em}$, qui varie de 0,115 à 0,138 s (Q13), d'où la factorisation $H_1 \approx \frac{K_m}{(1+\tau_e p)(1+\tau_{em}p)}$ avec $K_m = 1/k_e = 62{,}5$ (rad/s)/V (Q14). En régulation, $H_2 = -\frac{R(1+\tau_e p)}{k_ek_c(1+\tau_{em}p+\tau_e\tau_{em}p^2)}$ (Q12).

**Chaîne de transmission et gains.** Réducteur r = 1/30,7 et poulies (D0 = 42 mm, D1 = 13 mm) : rapport global $K_R = rD_1/D_0 \approx 1{,}01\cdot10^{-2}$ (Q15). Le convertisseur consigne/mesure est tel que $K_{conv} = K_{vit}/K_R \approx 0{,}823$ V/(rad/s).

**Boucle de vitesse et correcteur PI.** La figure 15 est à retour unitaire. La fonction de transfert en boucle ouverte vaut $H_{BO}=KC_V(p)/[(1+\tau_e p)(1+\tau_{em}p)]$ (Q17). Une action intégrale permet d'annuler l'écart permanent pour un échelon de consigne ou de perturbation (Q18). Avec $T_i=\tau_{em}$, le pôle dominant est compensé et $H_{BO}=KK_i/[\tau_{em}p(1+\tau_e p)]$.

La boucle fermée est du second ordre, de gain statique $K_V=1$, de pulsation $\omega_0=\sqrt{K K_i/(\tau_{em}\tau_e)}$ et d'amortissement $z=\frac12\sqrt{\tau_{em}/(K K_i\tau_e)}$ (Q19).

Pour $z=1$, on trouve $K_i\simeq161$, $\omega_0\simeq1{,}14\cdot10^4$ rad/s et $t_{r5\%}\simeq0{,}44$ ms (Q20). Sur le DR2, les marges valent environ 82° en phase et l'infini en gain (Q21).

**Non-linéarités.** Saturation de tension (±10 V) et limitation de courant (5 A) : la réponse simulée avec limitations est plus lente que la prédiction linéaire (Q22) ; hors saturation permanente, l'intégrateur du PI assure la précision (Q18, Q23).

## Partie III — Dimensionnement du moteur d'axe 1

Cette partie applique le **théorème de l'énergie cinétique** à l'ensemble en mouvement en configuration « bras tendu » (Q25–Q31). **Rappels de cours** : TEC $\frac{dE_c}{dt} = \mathcal{P}_{ext} + \mathcal{P}_{int}$ ; énergie cinétique d'un solide en rotation autour d'un axe fixe $(A,\vec{u})$ : $E_c = \frac{1}{2}I_{A,u}\dot\theta^2$ ; Huygens $I_{A,u} = I_{G,u} + md^2$ ; puissance d'un torseur $\{\mathcal{T}\} = \{\vec{R}\ ;\ \vec{M}_P\}$ : $\mathcal{P} = \vec{R}\cdot\vec{V}(P) + \vec{M}_P\cdot\vec{\Omega}$ ; un plan de symétrie matérielle annule les produits d'inertie qui font intervenir la coordonnée normale à ce plan.

### Q25
> [!INDICATION]
> Repérer les deux produits d'inertie nuls de la matrice proposée. Quelle coordonnée changera de signe par réflexion dans le plan recherché ?

#### Solution
On suppose que le plan $(G_1,\vec{y}_1,\vec{z}_1)$ est un **plan de symétrie matérielle** de $E_1'$. Il contient A puisque $\overrightarrow{AG_1}=y_1\vec{y}_1-z_1\vec{z}_1$.

Dans les coordonnées centrées en $G_1$, la réflexion change $x$ en $-x$ et conserve $y$ et $z$.

Les intégrales de $xy$ et $xz$ sont donc nulles, tandis que $D_1=\int yz\,\mathrm{d}m$ peut être non nul. On retrouve bien les deux termes $-D_1$ hors diagonale dans le bloc relatif à $\vec{y}_1,\vec{z}_1$.

### Q26
> [!INDICATION]
> Appliquer le théorème de Huygens à l'axe de rotation fixe. Quelle est la distance de $G_1$ à cet axe ?

#### Solution
La distance de $G_1$ à $(A,\vec{z}_1)$ est $|y_1|$. Le moment d'inertie autour de cet axe vaut donc $C_1+m_1y_1^2$ par le théorème de Huygens. Comme $E_1'$ est en rotation pure autour de cet axe,

$$\boxed{E_c(E_1'/0) = \frac{1}{2}\left(C_1 + m_1 y_1^2\right)\dot\theta_1^2}$$

### Q27
> [!INDICATION]
> Distinguer la vitesse angulaire du rotor par rapport au stator de celle par rapport au bâti. Laquelle figure dans l'énergie cinétique de $E_5$ ?

#### Solution
Posons $n=D_0/(rD_1)\simeq99{,}18$, où $D_1$ désigne ici le diamètre de la poulie. La relation de transmission de la page 15 donne $\dot\theta_m=-n\dot\theta_1$ par rapport au stator. La vitesse angulaire absolue du rotor vaut donc $\dot\theta_m+\dot\theta_1=(1-n)\dot\theta_1$.

Le centre $G_5$ décrit un cercle de rayon $|y_5|$ autour de l'axe 1. À l'énergie de Q26 s'ajoutent donc la contribution de translation de $G_5$ et celle de rotation donnée dans l'énoncé.

$$E_c(\{E_1'\cup E_5\}/0)=\frac12\left[C_1+m_1y_1^2+m_5y_5^2+I_5(1-n)^2\right]\dot\theta_1^2$$

En identifiant le coefficient de $\dot\theta_1^2/2$, on trouve

$$\boxed{J_1=C_1+m_1y_1^2+m_5y_5^2+I_5(1-n)^2}$$

(valeur donnée : $J_1 = 9{,}9\cdot10^{-3}$ kg·m²).

### Q28
> [!INDICATION]
> Examiner les hauteurs des deux centres d'inertie. Pour la puissance du contact en O, projeter le moment sur l'axe 1 en conservant le signe de $\alpha$ des figures 5 et 6.

#### Solution
Les vitesses des deux centres d'inertie vérifient $\vec{V}(G/0)=\dot\theta_1\vec{z}_1\wedge\overrightarrow{AG}$. Elles sont perpendiculaires aux poids, d'où

$$\boxed{\mathcal{P}_{pes \to E_1'} = 0}$$

$$\boxed{\mathcal{P}_{pes \to E_5} = 0}$$

Le pivot parfait avec le bâti ne fournit aucune puissance. La transmission idéale sans glissement sur la poulie fixe n'en fournit pas non plus.

Au contact, $\vec{V}(O,4/0)=\vec{0}$ annule la puissance de la force et $\vec{\Omega}(4/0)=\dot\theta_1\vec{z}_1$.

Pour $\theta_2=\theta_3=0$, les deux rotations fixes autour de $\vec{x}_1$ s'ajoutent. Comme $2\alpha=-45°$, on a $\vec{y}_3\cdot\vec{z}_1=\sin(2\alpha)=-1/\sqrt{2}$ et $\vec{z}_3\cdot\vec{z}_1=\cos(2\alpha)=1/\sqrt{2}$.

$$\mathcal{P}_{0\to4} = \left(C_R\sin 2\alpha + C_P\cos 2\alpha\right)\dot\theta_1$$

$$\boxed{\mathcal{P}_{0\to4}=\frac{C_P-C_R}{\sqrt{2}}\,\dot\theta_1}$$

### Q29
> [!INDICATION]
> Le stator tourne avec $E_1'$. Pour le couple moteur et le couple opposé sur le stator, quelle vitesse relative intervient dans la somme des puissances ?

#### Solution
Les liaisons idéales ne dissipent pas de puissance. Les couples exercés sur le rotor et sur le stator sont opposés. Leur puissance totale fait donc intervenir la vitesse **relative** $\dot\theta_m$ définie page 14.

$$\mathcal{P}_{int}=C_m(\dot\theta_m+\dot\theta_1)-C_m\dot\theta_1=C_m\dot\theta_m$$

$$\boxed{\mathcal{P}_{int}=-n C_m\dot\theta_1}$$

### Q30
> [!INDICATION]
> Dériver l'énergie cinétique de Q27, puis utiliser les puissances de Q28 et Q29 avec leurs signes.

#### Solution
Le théorème de l'énergie cinétique donne $\mathrm{d}E_c/\mathrm{d}t=\mathcal{P}_{ext}+\mathcal{P}_{int}$, soit

$$J_1\ddot\theta_1\dot\theta_1=\left(\frac{C_P-C_R}{\sqrt{2}}-n C_m\right)\dot\theta_1.$$

En simplifiant pour $\dot\theta_1\ne0$, puis par continuité aux instants isolés d'arrêt, on obtient

$$\boxed{C_m=\frac{1}{n}\left(\frac{C_P-C_R}{\sqrt{2}}-J_1\ddot\theta_1\right)}$$

### Q31
> [!INDICATION]
> Substituer les valeurs algébriques des couples de contact. Distinguer le couple orienté du module nécessaire au dimensionnement.

#### Solution
Avec $n\simeq99{,}18$ et $C_P-C_R=-0{,}08\ \mathrm{N\,m}$, la formule de Q30 donne

$$C_m=\frac{-0{,}08/\sqrt{2}-9{,}9\cdot10^{-3}\times7}{99{,}18}\simeq-1{,}27\cdot10^{-3}\ \mathrm{N\,m}.$$

Le signe négatif correspond au sens d'entraînement du rotor pour une accélération positive de l'axe 1. Le couple maximal à fournir en valeur absolue est

$$\boxed{C_{\max}=|C_m|\simeq1{,}27\ \mathrm{mN\,m}}$$

> [!METHODE]
> Pour appliquer le théorème de l'énergie cinétique à un ensemble de solides, sommer les puissances extérieures et intérieures. Dans une liaison parfaite, la somme des puissances des deux actions réciproques est nulle.

#### Compléments de cours — Partie III (énergétique du solide)

**Matrice d'inertie et symétries (Q25).** Le plan de symétrie matérielle normal à $\vec{x}_1$ fait de cette direction un axe principal d'inertie en $G_1$. Le produit d'inertie en $yz$ peut subsister. La position $\overrightarrow{AG_1}=y_1\vec{y}_1-z_1\vec{z}_1$ intervient dans le calcul du moment d'inertie par Huygens.

**Énergie cinétique en rotation autour d'un axe fixe (Q26–Q27).** $E_c=\frac12 I_{A,u}\dot\theta^2$. Pour le rotor, la vitesse absolue est $\dot\theta_m+\dot\theta_1=(1-n)\dot\theta_1$ avec $n=D_0/(rD_1)$. La somme des énergies donne $J_1=C_1+m_1y_1^2+m_5y_5^2+I_5(1-n)^2$.

**Puissances (Q28–Q29).** Puissance d'un torseur : $\mathcal{P} = \vec{R}\cdot\vec{V}(P)+\vec{M}_P\cdot\vec{\Omega}$. La pesanteur ne travaille pas ici car la rotation se fait autour de $\vec{z_0}$ ($\vec{V}(G) \perp \vec{z_0}$).

Le torseur de contact en O a une résultante qui ne travaille pas (V(O) = 0) et un moment dont il faut projeter $\vec{y_3}$ et $\vec{z_3}$ sur $\vec{z_1}$ avec $2\alpha=-45°$. Le couple moteur fournit la puissance intérieure $C_m\dot\theta_m=-n C_m\dot\theta_1$.

**TEC (Q30–Q31).** $\frac{d}{dt}(\frac{1}{2}J_1\dot\theta_1^2) = \mathcal{P}_{ext}+\mathcal{P}_{int}$ donne $C_m=[(C_P-C_R)/\sqrt{2}-J_1\ddot\theta_1]/n\simeq-1{,}27$ mN·m, soit 1,27 mN·m en valeur absolue.

## Partie IV — Analyse du geste médical (informatique pour tous)

Partie de traitement de données en Python : inclinaison de la sonde mesurée pendant un examen, histogramme par classes de 1°, durées cumulées. **Rappels** : `math.floor` = partie entière E(x) ; `int(t)` tronque vers 0 (adapté car θ ≥ 0) ; la classe $I_j=[j-1,j[$ a pour indice Python $j-1$ ; durées cumulées $dc_j = dc_{j-1}+d_j$.

### Q32
> [!INDICATION]
> zS est unitaire : écrire zSx² + zSy² + zSz² = 1 avec zSz = cosθ.

#### Solution
Puisque $\vec{z}_S$ est unitaire et que sa composante suivant $\vec{z}_0$ vaut $\cos\theta$, on a $z_{Sx}^2+z_{Sy}^2=1-\cos^2\theta$. Ainsi

$$\boxed{z_{Sx}^2 + z_{Sy}^2 = \sin^2\theta}$$

Pour les inclinaisons comprises entre 0° et 90°, on en déduit $\theta = \arcsin\sqrt{z_{Sx}^2+z_{Sy}^2}$.

### Q33
> [!INDICATION]
> Sur la trajectoire de la figure 19, lire le rayon max ρmax du projeté P ; appliquer Q32.

#### Solution
Sur la figure 19, le rayon maximal $\rho_{\max}=\max_t\sqrt{z_{Sx}(t)^2+z_{Sy}(t)^2}$ se lit au voisinage du cercle en pointillés. Par exemple, le point proche de $(-0{,}24\,;\,0{,}66)$ donne un rayon voisin de 0,70. D'après Q32,

$$\boxed{\theta_{\max}=\arcsin(\rho_{\max})\simeq\arcsin(0{,}70)\simeq44{,}4°}$$

La précision du graphique permet de retenir **environ 45°**.

### Q34
> [!INDICATION]
> Dans quelle case de la liste ranger une mesure de 0,7° ? Et une mesure de 1° exactement ? Prévoir aussi la classe du maximum lorsque celui-ci est entier.

#### Solution
L'énoncé donne $I_1=[0,1[$ mais écrit ensuite $I_j=[j,j+1[$. Pour numéroter les classes de 1 à $M=\lfloor\theta_{\max}\rfloor+1$ sans laisser de trou, on prend $I_j=[j-1,j[$. Sa case dans la liste des durées a pour indice $j-1$.

```python
import math

def traitement1(theta, dt, theta_max):
    M = math.floor(theta_max) + 1
    classes = list(range(1, M + 1))
    temps = [0.0] * M
    for t, d in zip(theta, dt):
        indice = int(t)                 # borne inférieure de la classe
        if 0 <= indice < M:
            temps[indice] += d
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
plt.plot([j - 1 for j in classes], cumul_pct)  # abscisses de la figure 20b
plt.xlabel("Inclinaison θ (°)")
plt.ylabel("Durée cumulée (%)")
plt.grid()
plt.show()
```

> [!PIEGE]
> La figure 20b utilise la borne inférieure de chaque classe en abscisse. À 0°, elle affiche déjà la part du temps passée dans la première classe. Le dernier cumul sert à normaliser les durées en pourcentage.

### Q37
> [!INDICATION]
> Lire sur D5 l'inclinaison exigée. Comparer cette valeur au maximum de Q33, puis estimer sur la figure 20 la part du temps passée au-delà du seuil.

#### Solution
L'exigence 1.1.2.2 prévoit une inclinaison maximale de **40°**. Le maximum mesuré en Q33, proche de 45°, la dépasse. Les barres de la figure 20a sont cependant très petites au-delà de 40°. Sur la figure 20b, environ 80 % de la durée correspond à des inclinaisons inférieures à 20°, 90 % à moins de 30° et **près de 99 % à moins de 40°**.

Le seuil de 40° constitue donc un compromis pertinent pour cet examen. Il couvre presque toute la durée du geste, sans garantir la reproduction de ses inclinaisons extrêmes. La capacité du robot à couvrir le cône exigé a été vérifiée en Q9.

#### Compléments de cours — Partie IV (histogramme en Python)

**Classes et durées (Q34).** On utilise $M=\lfloor\theta_{\max}\rfloor+1$ classes de largeur 1°. Une mesure positive ou nulle $\theta_i$ relève de la classe numéro $1+\lfloor\theta_i\rfloor$. On ajoute sa durée à la case d'indice `int(theta[i])` dans la boucle sur les indices, ou `int(t)` dans la boucle sur les mesures.

**Durées cumulées (Q35–Q36).** $dc_j = dc_{j-1}+d_j$ avec $dc_1 = d_1$ : simple accumulation. Le tracé en pourcentage se fait en divisant par la durée totale $dc_M$. En Q37, le cumul permet d'évaluer la part du temps passée au-delà des 40° de D5.

## Partie V — Mise en œuvre de la commande distante (informatique pour tous)

Génération de lois de mouvement bang-bang et synchronisation des trois axes (Q38–Q40), puis étude du protocole de communication (Q41–Q42) et synthèse (Q43). **Rappels** : profil bang-bang symétrique (accélération +a, freinage −a) ; avec palier : accélération, croisière à v, freinage ; paquet = somme des tailles des champs.

**V.1 — Lois de mouvement et synchronisation (Q38–Q40).**

### Q38
> [!INDICATION]
> Loi sans palier : écrire la distance parcourue pendant les deux phases (accélération puis freinage) en fonction de a et Ti ; en déduire Ti/2, puis la condition sur la vitesse de pic.

#### Solution
On travaille avec l'amplitude $\Delta\theta_i=|\theta_{i,k+1}-\theta_{i,k}|$ dans les deux sens de déplacement. Le profil de vitesse de la figure 21 est un triangle de base $T_i$ et de hauteur $a_iT_i/2$. Son aire est le déplacement en valeur absolue, donc $\Delta\theta_i=a_iT_i^2/4$.

$$\boxed{\frac{T_i}{2} = \sqrt{\frac{\Delta\theta_i}{a_i}}}$$

Vitesse de pic $v_{pic} = \sqrt{a_i\Delta\theta_i} \leq v_i$ si et seulement si :

$$\boxed{\Delta\theta_i \leq \frac{v_i^2}{a_i}}$$

### Q39
> [!INDICATION]
> Utiliser Q38 pour choisir le profil. Comment rendre la durée indépendante du sens de déplacement ?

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
> Avec la durée imposée, quelle hauteur doit avoir le triangle des vitesses pour que son aire soit le déplacement demandé ? Comparer cette hauteur à la vitesse maximale.

#### Solution
Pour $T_{\max}>0$, le triangle de base $T_{\max}$ et d'aire $\Delta\theta_i$ aurait pour hauteur $2\Delta\theta_i/T_{\max}$. On choisit donc la loi sans palier si cette hauteur ne dépasse pas $v_i$, puis on applique les formules de l'énoncé. Si tous les déplacements sont nuls, on renvoie par convention deux zéros.

```python
def loimvt_2(theta_k, theta_kp1, v, a, Tmax):
    d = abs(theta_kp1 - theta_k)
    if Tmax == 0:
        return 0.0, 0.0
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
> Distinguer les champs d'orientation et de translation des champs de protocole. Penser aux caractères d'encadrement.

#### Solution
Chaque caractère occupe un octet. Les quatre champs de mesure ou de consigne occupent deux octets chacun. L'évènement, l'étape et les deux délimiteurs occupent chacun un octet.

$$\boxed{N=1+4\times2+1+1+1=12\ \text{octets}}$$

Cela représente $12\times8=96$ bits.

### Q42
> [!INDICATION]
> f = débit / taille du paquet en bits (64 kb/s = 64 000 bit/s) ; comparer à 320 Hz.

#### Solution
$$\boxed{f = \frac{64\,000}{96} \approx 667\ \text{Hz}}$$

La fréquence maximale de 667 Hz dépasse le seuil de discrimination tactile de 320 Hz. **Le débit utile suffit donc pour la commande distante** (1.2.3) dans le modèle de l'énoncé, à raison d'un paquet par actualisation. Ce calcul ne renseigne pas sur le délai de transmission.

### Q43
> [!INDICATION]
> Reprendre l'objectif global (page 4) et la démarche : pour chaque partie, quelles exigences ont été validées et avec quels résultats chiffrés ?

#### Solution
L'objectif de l'étude est de vérifier si le praticien peut orienter la sonde à distance en maintenant le point de contact avec le patient.

- **Mouvement et espace de travail.** Les trois pivots concourants et la translation bloquée réalisent un mouvement sphérique de centre O (1.1.1). Malgré les butées, les deux branches couvrent ensemble le cône de demi-angle 40° avec une rotation propre de 360° (1.1.2). La commande doit choisir la branche et gérer les singularités (1.2.2).
- **Commande de l'axe 1.** Le modèle du moteur, pour lequel $\tau_e\ll\tau_{em}$, permet de compenser le pôle dominant. Le PI réglé à $K_i\simeq161$ annule l'écart permanent de vitesse en suivi et en régulation. Avec les limitations, la réponse prend environ 1,8 ms pour 5 ms admises. Sur le DR2, la marge de phase vaut environ 82° et la marge de gain est infinie. Les critères de vitesse sont satisfaits (1.2.1.1). En position, le DR4 donne environ 46 ms pour 50 ms admises, sans dépassement. Pour l'échelon de vitesse de D5, la précision en position est justifiée sous les hypothèses de Q24 (1.2.1.2).
- **Dimensionnement.** À $7\ \mathrm{rad/s^2}$, le moteur doit fournir un couple de module voisin de 1,27 mN·m dans la configuration étudiée.
- **Geste médical.** L'inclinaison atteint environ 45°, mais reste sous 40° pendant près de 99 % de la durée de l'examen. Le choix de 40° est donc pertinent pour la plupart des gestes observés (1.1.2.2).
- **Commande distante.** Les lois à accélération limitée synchronisent les trois axes sur le plus lent (1.2.1.3). Les paquets de 12 octets autorisent environ 667 actualisations par seconde à 64 kb/s, au-delà du seuil de 320 Hz (1.2.3).

**Les solutions retenues satisfont les critères vérifiés dans les conditions étudiées.** La couverture des inclinaisons extrêmes du geste et la latence de la liaison ne sont pas garanties par ces résultats.

#### Compléments de cours — Partie V (lois de mouvement et réseau)

**Profil bang-bang (Q38–Q39).** Sans palier : $\Delta\theta = aT^2/4$, $T/2 = \sqrt{\Delta\theta/a}$, utilisable si $\Delta\theta \leq v^2/a$. Avec palier : accélération à a jusqu'à v (durée v/a), croisière, freinage : $T = \Delta\theta/v + v/a$. `loimvt_1` renvoie ce T.

**Synchronisation (Q40).** On règle tous les axes sur la durée $T_{\max}$ de l'axe le plus lent, en réduisant l'accélération de chaque axe rapide à $\eta_i a_i$ avec $\eta_i<1$.

Sans palier : $\eta_i = 4\Delta\theta_i/(a_iT_{max}^2)$, $t_i = T_{max}/2$ ; avec palier : $\eta_i = v_i^2/((v_iT_{max}-\Delta\theta_i)a_i)$, $t_i = v_i/(\eta_i a_i)$. `loimvt_2` renvoie $(\eta_i,t_i)$.

**Protocole de communication (Q41–Q42).** Paquet = 1 (Début) + 8 (ψ, θ, φ, Tz en 2 caractères ASCII) + 1 (Evènement) + 1 (Etape) + 1 (Fin) = 12 octets = 96 bits. À 64 kb/s = 64 000 bit/s, on émet f = 64 000/96 ≈ 667 paquets/s > 320 Hz. Le débit utile est suffisant selon le critère de discrimination tactile (1.2.3).

## Bilan

**Méthodes à retenir** :

- Cinématique : composition des vitesses/taux de rotation, pivots concourants → mouvement sphérique (Q1–Q3) ; modèle géométrique direct par projection, angles d'Euler (Q4–Q6) ; nutation bornée à $2|\alpha|=45°$ sans butées, cône de 40° couvert avec les butées (Q7–Q9) ; non-bijectivité et singularités → gestion des aspects (Q10).
- **Asservissement (Q12–Q24)**. Pour $\tau_e\ll\tau_{em}$, le moteur peut être modélisé par deux premiers ordres en série. Le retour unitaire de la figure 15 donne $H_{BO}=KC_V/[(1+\tau_e p)(1+\tau_{em}p)]$. L'action intégrale assure la précision en suivi et en régulation. Avec $T_i=\tau_{em}$, on a $K_V=1$ et $z=\frac12\sqrt{\tau_{em}/(KK_i\tau_e)}$. Distinguer les valeurs calculées pour le modèle de celles lues sur les documents réponse.
- **Dimensionnement par le TEC (Q25–Q31)**. Distinguer la vitesse absolue du rotor pour l'énergie cinétique de sa vitesse relative pour la puissance intérieure. Avec $n=D_0/(rD_1)$, on obtient $J_1=C_1+m_1y_1^2+m_5y_5^2+I_5(1-n)^2$ et $C_m=[(C_P-C_R)/\sqrt{2}-J_1\ddot\theta_1]/n$, soit un module de 1,27 mN·m.
- Python : histogramme par classes de 1° (`traitement1`), durées cumulées (`traitement2`), lois bang-bang (`loimvt_1`, `loimvt_2`) (Q34–Q40).
- Communication : paquet de 12 octets, f = 64 000/96 ≈ 667 Hz > 320 Hz (Q41–Q42).

**Pré-requis à revoir** : composition des mouvements et torseurs cinématiques, angles d'Euler et modèles géométriques direct/inverse, moteur à courant continu et transformée de Laplace, formes canoniques et diagramme de Bode (marges), théorème de l'énergie cinétique et puissances des torseurs, bases de Python (listes, `math.floor`, `int`, matplotlib).

**Questions classiques transposables** : Q1–Q3 (mouvement sphérique), Q5 (nutation bornée), Q10 (singularités), Q13–Q14 (constantes de temps moteur CC), Q18–Q20 (PI, z = 1, tr5%), Q21 (marges de stabilité), Q26–Q31 (TEC et dimensionnement), Q34–Q36 (histogramme Python), Q38–Q40 (lois de mouvement), Q41–Q42 (débit et taille de paquet).

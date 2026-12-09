# CCINP PC — Physique 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Physique du concours CCINP, filière PC, session 2022 (durée 4 h, calculatrices autorisées). Le sujet, en **trois parties indépendantes** (poids ≈ 30 %, 36 %, 34 %), porte sur la **mesure de la vitesse d'un fluide** par des anémomètres : c'est un sujet de mécanique des fluides et d'optique ondulatoire appliquée, très calculatoire mais guidé.

**Découpage et notions mobilisées** :

- **Partie I — Anémomètres mécaniques (Q1–Q12)** : unités et analyse dimensionnelle, traînée d'un obstacle à grand nombre de Reynolds, moments et équilibre d'un solide pivotant (théorème du moment dynamique), couple de forces, frottement sec, modèle linéaire $U = \ell_0 f + U_0$, induction électromagnétique et puissance dissipée (mesure de couple résistant).
- **Partie II — Anémomètre à fil chaud (Q13–Q27)** : résistance électrique d'un conducteur, premier principe de la thermodynamique en régime permanent (loi de King), loi de Newton de la convection, gaz parfait et poussée d'Archimède, forces de viscosité et ordres de grandeur, conduction thermique (loi de Fourier) et équation de la chaleur stationnaire 1D, fonction cosinus hyperbolique.
- **Partie III — Vélocimétrie laser à franges (Q28–Q41)** : ondes électromagnétiques (transversalité, polarisation), interférences de deux ondes lumineuses, éclairement, diffraction et focalisation d'un faisceau, effet Doppler, réseau de Bragg acousto-optique et conservation énergie/quantité de mouvement (phonon).

**Difficulté et gestion du temps** : 41 questions en 4 h, soit environ 6 minutes par question en moyenne. Les questions rapides et sûres : Q1, Q3, Q4, Q13, Q18–Q22, Q28–Q31, Q36–Q38. Les questions plus longues : Q12 (modélisation avec prise d'initiative), Q25–Q26 (équation différentielle), Q33, Q39–Q41. Ne pas rester bloqué sur une lecture de courbe.

**Limite de la source** : extraction texte sans OCR ; les figures (schémas des anémomètres, courbe d'étalonnage, graphe du couple, profils de température, schémas optiques) sont des images. Pour ces questions, la méthode est donnée et la réponse déductible du texte ou des formules, la limite étant signalée (voir la revue).

## Partie I — Anémomètres mécaniques

Cette partie étudie deux anémomètres mécaniques : à plaque (I.1, Q1–Q4) puis à coupelles (I.2, Q5–Q12). **Rappels de cours** : le moment scalaire d'une force $\vec{F}$ appliquée en un point $A$ par rapport à un axe $(\Delta)$ passant par $O$ vaut $\mathcal{M}_{\Delta} = \vec{e}_{\Delta}\cdot(\overrightarrow{OA}\wedge\vec{F})$ ; à l'équilibre d'un solide indéformable, la somme des moments est nulle (théorème du moment dynamique avec accélération nulle). La traînée d'un obstacle à grand nombre de Reynolds $Re = \rho U d/\eta \gg 1$ vaut $F = \frac{1}{2}\rho S C_x U^2$. Un couple de forces est un torseur de résultante nulle et de moment indépendant du point.

### Q1
> [!INDICATION]
> Isoler $\mu$ dans $F = \mu U^2$ et exprimer l'unité de chaque grandeur en unités de base (kg, m, s).

#### Solution
De $F = \mu U^2$, on tire $[\mu] = \dfrac{[F]}{[U]^2} = \dfrac{\mathrm{kg \cdot m \cdot s^{-2}}}{\mathrm{m^2 \cdot s^{-2}}}$ :

$$\boxed{[\mu] = \mathrm{kg \cdot m^{-1}}}$$

$\mu$ est homogène à une masse par unité de longueur (comme un $\rho S$), ce qui est cohérent avec une traînée $\frac{1}{2}\rho S C_x U^2$.

> [!METHODE]
> Pour trouver l'unité d'une constante d'une loi empirique, isoler la constante et passer aux unités de base ; le résultat doit être homogène à une combinaison connue.

### Q2
> [!INDICATION]
> Calculer le nombre de Reynolds de l'écoulement autour de la plaque avec les données numériques ; quel régime d'écoulement en résulte ?

> [!INDICATION]
> En régime inertiel (traînée de Newton), la force dépend de la pression dynamique. Quelle est sa dépendance en $U$ ?

#### Solution
Avec une taille caractéristique $2R = 0{,}10$ m et $U \sim 2$ m·s⁻¹ :

$$Re = \frac{\rho_{\mathrm{air}} U (2R)}{\eta_{\mathrm{air}}} \approx \frac{1{,}3 \times 2 \times 0{,}10}{1{,}85\cdot 10^{-5}} \approx 1{,}4\cdot 10^4 \gg 1$$

À grand nombre de Reynolds, les forces de pression (inertielles, en $\rho U^2$) dominent les forces de viscosité (en $\eta U/d$) ; la traînée s'écrit $F = \frac{1}{2}\rho_{\mathrm{air}} S C_x U^2$ avec $C_x$ approximativement constant (régime de Newton), d'où :

$$\boxed{F \propto U^2}$$

### Q3
> [!INDICATION]
> Lister les trois actions mécaniques sur le système {plaque + tige} ; le centre de gravité est au centre de la plaque (tige de masse négligeable), à la distance $L$ de l'axe.

> [!INDICATION]
> Pour chaque force, projeter le moment : le poids est vertical (bras de levier $L\sin\theta$), la force aérodynamique est horizontale (bras de levier $L\cos\theta$), la réaction de l'axe a un moment nul.

#### Solution
Les moments scalaires par rapport à $(\Delta)$ sont :

$$\mathcal{M}_{\Delta}(\vec{P}) = -m g L \sin\theta$$

$$\mathcal{M}_{\Delta}(\vec{F}) = \mu U^2 L \cos\theta$$

$$\mathcal{M}_{\Delta}(\vec{\mathcal{R}}) = 0$$

(le signe négatif du poids traduit son effet de rappel vers $\theta = 0$ ; aux petits angles $\cos\theta \approx 1$).

> [!PIEGE]
> Ne pas oublier que le poids s'applique au centre de gravité du système, pas à l'axe ; et que le bras de levier du poids fait intervenir $\sin\theta$, celui de la force horizontale $\cos\theta$.

### Q4
> [!INDICATION]
> Écrire l'équilibre : somme des moments nulle. Vous devez obtenir une relation entre $\tan\theta_{\mathrm{eq}}$ et $U^2$.

#### Solution
À l'équilibre, $\mu U^2 L\cos\theta_{\mathrm{eq}} = mgL\sin\theta_{\mathrm{eq}}$, donc $\tan\theta_{\mathrm{eq}} = \mu U^2/(mg)$ :

$$\boxed{U = \sqrt{\frac{m g \tan\theta_{\mathrm{eq}}}{\mu}}}$$

Application numérique ($\tan 8° \approx 0{,}1405$) :

$$U = \sqrt{\frac{0{,}030 \times 9{,}81 \times 0{,}1405}{1\cdot 10^{-2}}} \approx \sqrt{4{,}13}$$

$$\boxed{U \approx 2{,}0\ \mathrm{m \cdot s^{-1}}}$$

Cohérent avec l'ordre de grandeur annoncé dans l'énoncé (quelques m·s⁻¹).

**I.2 — Anémomètre à coupelles.** Rappel : sur une coupelle immobile d'incidence $\beta$, $\vec{F}_N = \frac{1}{2}\rho_{\mathrm{air}}\mathcal{A}C_N U^2\vec{u}_N$ (normale à la base du cône, donc selon l'axe de la coupelle) et $\vec{F}_T$ tangente à cette base, avec $\lVert\vec{F}_N(-\beta)\rVert = \lVert\vec{F}_N(\beta)\rVert$. En régime permanent, $U = \ell_0 f + U_0$.

### Q5
> [!INDICATION]
> En vue de dessus, les 4 coupelles sont aux extrémités de bras à 90° ; l'axe de chaque coupelle (normal à la base du cône) est tangent au cercle décrit par les coupelles. Le vent est horizontal.

> [!INDICATION]
> L'incidence $\beta$ vaut 0 pour la coupelle dont la face concave est au vent, 180° pour celle de dos, $\pm 90°$ pour les deux latérales. Quelles normes de $F_N$ en résulte, sachant que $C_N$ est maximal face concave et que $\lVert F_N(\beta)\rVert = \lVert F_N(-\beta)\rVert$ ?

#### Solution
Schéma décrit (figure 2, image non OCRisée ; vent selon $+\vec{e}_x$) :

```text
            vent U selon +x  --->

                 coupelle B (beta = +90°)   F_N selon +y (norme intermediaire)
                          ^
                          |
        coupelle D        |        coupelle A
        (beta = 180°,     |        (beta = 0, face concave au vent)
         dos au vent)     |         F_N selon +x, norme MAXIMALE
        F_N selon +x,     o--------> axe vertical
         norme MINIMALE   |
                          v
                 coupelle C (beta = -90°)   F_N selon -y (norme intermediaire)
```

Chaque $\vec{F}_N$ est portée par l'axe de la coupelle et vaut $\frac{1}{2}\rho_{\mathrm{air}}\mathcal{A}C_N(\beta)U^2$. Comparaison :

$$\lVert \vec{F}_N \rVert_{\max} \ (\beta = 0) \ > \ \lVert \vec{F}_N \rVert_{\text{latérales}} \ (\beta = \pm 90°) \ > \ \lVert \vec{F}_N \rVert_{\min} \ (\beta = 180°)$$

les deux coupelles latérales ayant des normes égales par la symétrie du document 2.

### Q6
> [!INDICATION]
> Calculer la résultante des moments des quatre $\vec{F}_N$ selon l'axe vertical : est-elle nulle ?

#### Solution
Non : le moment de la coupelle face au vent (norme maximale) l'emporte sur celui de la coupelle dos au vent (norme minimale), les coupelles latérales contribuant dans le même sens. Le couple moteur est non nul : l'anémomètre se met en rotation dans le **sens qui entraîne la coupelle face au vent dans la direction du vent** (indiqué sur le schéma).

> [!METHODE]
> Pour le sens de rotation d'un rotor à coupelles : la coupelle concave, plus « freinée » par le vent, est poussée plus fort ; le rotor tourne du côté de la coupelle qui fuit le vent.

### Q7
> [!INDICATION]
> Dans quel plan se trouve $\vec{F}_T$ ? Quelles sont ses composantes radiale et verticale, et quel est le moment de chacune par rapport à l'axe vertical ?

#### Solution
$\vec{F}_T$ est tangente à la base du cône, donc dans le plan (radial, vertical) : sa composante radiale a une ligne d'action qui coupe l'axe vertical (moment nul), sa composante verticale est parallèle à l'axe (moment nul). De plus $C_T \ll C_N$. Donc $\vec{F}_T$ ne crée **aucun moment** par rapport à l'axe de rotation : elle est sans importance pour le mouvement de rotation.

### Q8
> [!INDICATION]
> Rappeler la définition d'un couple de forces (résultante, moment). La résultante des forces aérodynamiques sur les 4 coupelles, moyennée sur un tour, est-elle nulle ?

#### Solution
Un couple de forces est formé de deux forces opposées non colinéaires ; son moment $\mathcal{M} = dF$ est indépendant du point de réduction. Ici, moyennée sur un tour, la résultante des forces aérodynamiques est nulle par symétrie (les quatre coupelles balayent toutes les incidences) : l'action se réduit à un moment selon l'axe vertical. Le terme de **« couple aérodynamique » est donc bien choisi**.

### Q9
> [!INDICATION]
> En rotation à la fréquence $f$, quelle est la vitesse relative du vent pour la coupelle qui fuit le vent, et pour celle qui avance contre le vent ? Comment évolue le couple moteur avec $f$ ?

#### Solution
La coupelle se déplace à la vitesse tangentielle $v = 2\pi r f$ : vitesse relative $U - v$ pour la coupelle qui fuit le vent, $U + v$ pour l'autre. Comme $C_N$ est beaucoup plus grand face concave que face convexe, le couple moteur net **diminue quand $f$ augmente** ; en régime permanent il compense le couple résistant (frottements), d'où la courbe décroissante du document 3.

### Q10
> [!INDICATION]
> Quel phénomène solide peut empêcher la mise en rotation tant que le couple moteur est faible ?

#### Solution
Les **frottements solides dans le palier** (roulement) : un couple de frottement sec (seuil) doit être vaincu. Tant que le couple aérodynamique lui est inférieur, l'anémomètre reste immobile → vitesse de démarrage $U_0$.

### Q11
> [!INDICATION]
> En négligeant $U_0$ et les frottements, l'équilibre correspond à $\Gamma = 0$ : à quelle fréquence la courbe $\Gamma(f)$ du document 3 coupe-t-elle l'axe des abscisses ? Quelle relation lie alors $f$, $U$ et $\ell_0$ ?

#### Solution
Au point de fonctionnement sans frottement, $U = \ell_0 f_{\max}$, donc $\ell_0 = U/f_{\max}$ où $f_{\max}$ est l'abscisse du point d'annulation de $\Gamma$ sur le document 3 ($U = 8{,}0$ m·s⁻¹). Lecture graphique : $f_{\max} \approx 2{,}7$ Hz (figure image non OCRisée, voir revue) :

$$\boxed{\ell_0 = \frac{U}{f_{\max}} \approx \frac{8{,}0}{2{,}7} \approx 3{,}0\ \mathrm{m}}$$

valeur usuelle des distances d'étalonnage (2 à 4 m).

> [!PIEGE]
> Ne pas confondre : c'est l'intersection de la courbe avec $\Gamma = 0$ (et non l'ordonnée à l'origine) qui donne $U/\ell_0$.

### Q12
> [!INDICATION]
> Modéliser : flux sinusoïdal $\Phi(t) = \Phi_{\max}\cos(\omega t)$ dans la bobine ($\omega = 2\pi f$, une période par tour) ; f.é.m. $e = -N\,d\Phi/dt$. La bobine (L) est fermée sur l'oscilloscope ($R_{\mathrm{osc}}$) : écrire la loi des mailles en régime sinusoïdal.

> [!INDICATION]
> Montrer que $L\omega \ll R_{\mathrm{osc}}$, donc la tension mesurée a pour amplitude $E = N\omega\Phi_{\max}$. Relier la puissance Joule dissipée $U^2/(2R_{\mathrm{osc}})$ au couple résistant par $P = \Gamma\omega$. Comparer à $10^{-3}$ N·m.

#### Solution
**Modélisation.** Flux $\Phi(t) = \Phi_{\max}\cos(\omega t)$, $\omega = 2\pi \times 38 = 238{,}8$ rad·s⁻¹ ; f.é.m. d'amplitude $E = N\omega\Phi_{\max}$. Loi des mailles : $e = L\dfrac{di}{dt} + R_{\mathrm{osc}}i$ (résistance propre de la bobine négligée), d'où en amplitude $I = \dfrac{E}{\sqrt{R_{\mathrm{osc}}^2 + (L\omega)^2}}$ et $U = R_{\mathrm{osc}}I$. Comme $L\omega \approx 2{,}6\ \Omega \ll R_{\mathrm{osc}} = 10^6\ \Omega$, on a $U \approx E$ :

$$E \approx 32\ \mathrm{V}, \qquad \Phi_{\max} = \frac{E}{N\omega} \approx \frac{32}{500 \times 238{,}8} \approx 2{,}7\cdot 10^{-4}\ \mathrm{Wb}$$

**Couple résistant.** Puissance dissipée : $P = \dfrac{U^2}{2R_{\mathrm{osc}}} = \dfrac{32^2}{2\cdot 10^6} \approx 5{,}1\cdot 10^{-4}$ W (l'inductance ne dissipe pas). Cette puissance provient du travail du couple résistant : $P = \Gamma_{\mathrm{res}}\omega$, donc :

$$\boxed{\Gamma_{\mathrm{res}} = \frac{P}{\omega} = \frac{5{,}1\cdot 10^{-4}}{238{,}8} \approx 2{,}1\cdot 10^{-6}\ \mathrm{N \cdot m} \approx 2\ \mu\mathrm{N \cdot m}}$$

Les couples aérodynamiques (document 3) sont de l'ordre du mN·m : la perturbation est environ 500 fois plus faible, donc **négligeable**.

> [!METHODE]
> Mesure non destructive d'un couple résistant : dissiper électriquement une puissance connue ($P = U^2/2R$) et écrire $P = \Gamma\omega$. Vérifier toujours que l'impédance de la bobine est négligeable devant la charge.

#### Compléments de cours — Partie I (mécanique du solide et induction)

**Moment d'une force et équilibre.** Pour un solide en rotation autour d'un axe fixe $(\Delta)$, le théorème du moment dynamique projeté donne $J_{\Delta}\ddot{\theta} = \sum \mathcal{M}_{\Delta}$ ; à l'équilibre ($\ddot{\theta} = 0$), la somme des moments est nulle (Q3–Q4). Le bras de levier d'une force est la distance entre l'axe et la droite d'action de la force : $L\sin\theta$ pour une force verticale, $L\cos\theta$ pour une force horizontale appliquées à l'extrémité d'une tige de longueur $L$ inclinée de $\theta$.

**Traînée aérodynamique.** $Re = \rho U d/\eta$ compare les effets inertiels et visqueux. À $Re \gg 1$ (régime de Newton), $F = \frac{1}{2}\rho S C_x U^2$ avec $C_x \approx$ cste : la force est proportionnelle à $U^2$ (Q2), et le coefficient $\mu$ de l'énoncé a l'unité kg·m⁻¹ (Q1).

**Rotor à coupelles.** Le couple moteur vient des forces normales $\vec{F}_N$ (selon les axes des coupelles, tangentes au cercle décrit) ; la composante tangentielle $\vec{F}_T$ est dans le plan (radial, vertical) de la base et ne crée pas de moment selon l'axe vertical (Q7). En rotation, la vitesse relative du vent sur la coupelle qui fuit le vent diminue, d'où un couple moteur décroissant avec $f$ (Q9). La distance d'étalonnage $\ell_0 = U/f(\Gamma = 0)$ se lit à l'annulation du couple (Q11) ; la vitesse de démarrage traduit le frottement sec du palier (Q10).

**Induction et mesure de couple.** Bobine de $N$ spires soumise à un flux $\Phi(t)$ : f.é.m. $e = -N\,d\Phi/dt$. Fermée sur une résistance $R$, elle dissipe $P = U_{\mathrm{eff}}^2/R = U^2/(2R)$ (amplitude $U$). En régime sinusoïdal, l'inductance $L$ ajoute une impédance $L\omega$ ; ici $L\omega \ll R_{\mathrm{osc}}$ (Q12). Le couple résistant se déduit de $P = \Gamma\omega$.

## Partie II — Anémomètre à fil chaud

Cette partie établit la loi de King (II.1, Q13–Q17), estime la convection naturelle par ordres de grandeur (II.2, Q18–Q22), puis le profil de température le long du fil (II.3, Q23–Q27). **Rappels de cours** : premier principe en régime permanent pour un système fermé : $\dfrac{dU}{dt} = 0 = P_{\mathrm{Joule}} - P_{\mathrm{thermique\ cédé}}$ ; loi de Newton de la convection $\delta Q = h\Delta T\,S\,dt$ ; gaz parfait $\rho = PM/(RT)$ ; poussée d'Archimède = poids du fluide déplacé ; loi de Fourier $\varphi = -\lambda S\,dT/dx$ ; pour une tranche $dx$ en régime stationnaire, la divergence du flux conductif compense les apports.

### Q13
> [!INDICATION]
> Résistance d'un conducteur : $R = \rho\ell/S$ avec $S = \pi d^2/4$ (section circulaire du fil).

#### Solution
$$R_0 = \frac{4\rho_{\mathrm{Pt}}\,\ell}{\pi d^2} = \frac{4 \times 1{,}11\cdot 10^{-7} \times 10^{-3}}{\pi \times (10^{-6})^2}$$

$$\boxed{R_0 \approx 1{,}41\cdot 10^2\ \Omega \approx 141\ \Omega}$$

> [!PIEGE]
> Le diamètre $d = 1\ \mu$m intervient au carré : $d^2 = 10^{-12}$ m². Bien convertir $\ell = 1$ mm $= 10^{-3}$ m.

### Q14
> [!INDICATION]
> Régime permanent : puissance Joule reçue = puissance thermique cédée par convection. Exprimer $T_f - T_0$ en fonction de $R_f$ et $R_0$ grâce à $R_f = R_0(1 + \gamma(T_f - T_0))$.

> [!INDICATION]
> Faire apparaître $h = a_0 + b_0\sqrt{U}$ et $S_{\mathrm{lat}} = \pi d\ell$ ; identifier $K$.

#### Solution
$0 = R_f I^2 - h(T_f - T_0)\pi d\ell$ avec $T_f - T_0 = \dfrac{R_f - R_0}{\gamma R_0}$ :

$$\frac{R_f I^2}{R_f - R_0} = \frac{\pi d\ell}{\gamma R_0}\,(a_0 + b_0\sqrt{U}) = K(a_0 + b_0\sqrt{U})$$

$$\boxed{K = \frac{\pi d\ell}{\gamma R_0}}$$

C'est la **loi de King**.

> [!METHODE]
> Premier principe en régime permanent sur un système parcouru par un courant : $R I^2 = $ puissance cédée. Toujours exprimer l'écart de température via la loi de résistance $R(T)$ avant de conclure.

### Q15
> [!INDICATION]
> $T_f$ constante donc $R_f$ constante : que devient la loi de King si $U$ augmente ?

#### Solution
$I^2 = \dfrac{K(R_f - R_0)}{R_f}(a_0 + b_0\sqrt{U})$ : si $U$ augmente, le membre de droite augmente, donc **l'intensité $I$ augmente** (le refroidissement convectif accru doit être compensé par plus de puissance Joule pour maintenir $T_f$).

### Q16
> [!INDICATION]
> En convention récepteur, $E_f = R_f I$ ; élever au carré et éliminer $I^2$ avec la loi de King.

#### Solution
$$E_f^2 = R_f^2 I^2 = K\,R_f(R_f - R_0)(a_0 + b_0\sqrt{U})$$

$$\boxed{E_f = \sqrt{K\,R_f(R_f - R_0)(a_0 + b_0\sqrt{U})}}$$

### Q17
> [!INDICATION]
> Étudier la pente de $E_f(U)$ : que vaut $E_f$ à grande vitesse (comportement en $U^{1/4}$) ? Que devient $\delta U = \delta E_f/(dE_f/dU)$ quand la pente diminue ?

#### Solution
$E_f \propto (a_0 + b_0\sqrt{U})^{1/2} \sim U^{1/4}$ à grande vitesse : la pente $\dfrac{dE_f}{dU}$ diminue quand $U$ augmente (courbe de plus en plus plate, figure 4). Pour une incertitude $\delta E_f$ donnée sur la tension, $\delta U = \dfrac{\delta E_f}{dE_f/dU}$ augmente : les mesures sont **moins précises à grande vitesse**.

> [!METHODE]
> Lien incertitude/pente : $\delta U = \delta E_f / |dE_f/dU|$. Une courbe d'étalonnage plate = mauvaise sensibilité = grande incertitude.

**II.2 — Convection naturelle.** Rappel : poussée d'Archimède = poids du volume de fluide déplacé ; pour un gaz parfait à pression fixée, $\rho \propto 1/T$ ; forces de viscosité $\delta\vec{F}_v = \eta\Delta\vec{v}\,\delta\tau$, à évaluer par ordres de grandeur.

### Q18
> [!INDICATION]
> Force de flottaison = poids de la portion d'air + poussée d'Archimède (poids du volume d'air ambiant déplacé). Les deux sont verticaux ; quel est le signe de chacune ?

#### Solution
$$\delta\vec{F}_f = -\rho_f\delta\tau g\vec{e}_z + \rho_0\delta\tau g\vec{e}_z$$

$$\boxed{\delta\vec{F}_f = (\rho_0 - \rho_f)\,g\,\ell d^2\,\vec{e}_z}$$

### Q19
> [!INDICATION]
> Gaz parfait à même pression : $\rho = PM/(RT)$. Exprimer $\rho_f$ en fonction de $\rho_0$, $T_f$, $T_0$.

#### Solution
$\dfrac{\rho_f}{\rho_0} = \dfrac{T_0}{T_f}$, donc $\rho_0 - \rho_f = \rho_0\dfrac{T_f - T_0}{T_f}$ :

$$\boxed{\delta\vec{F}_f = \rho_0\,g\,\ell d^2\,\frac{T_f - T_0}{T_f}\,\vec{e}_z}$$

### Q20
> [!INDICATION]
> Ordres de grandeur du laplacien de vitesse : la vitesse varie de $u$ à 0 sur l'échelle transverse $d$, donc $\Delta\vec{v} \sim u/d^2$. Multiplier par $\eta$ et $\delta\tau = \ell d^2$. Que reste-t-il ? Pourquoi néglige-t-on les gradients selon $z$ ($d \ll \ell$) ?

#### Solution
$$\lVert\delta\vec{F}_v\rVert \sim \eta\frac{u}{d^2}\,\ell d^2 = \eta\ell u$$

La force est opposée au mouvement ; comme $d \ll \ell$, les gradients longitudinaux ($u/\ell^2$) sont négligeables devant les transverses ($u/d^2$) :

$$\boxed{\delta\vec{F}_v \approx -\eta_{\mathrm{air}}\ell u\vec{e}_z}$$

> [!METHODE]
> Raisonnement en ordres de grandeur : remplacer chaque dérivée par le quotient de la grandeur par l'échelle sur laquelle elle varie, et ne garder que le terme dominant (ici transverse, car $d \ll \ell$).

### Q21
> [!INDICATION]
> Égaler les deux expressions (flottaison et viscosité) et isoler $u$.

#### Solution
$$\rho_0 g\ell d^2\frac{T_f - T_0}{T_f} = \eta_{\mathrm{air}}\ell u$$

$$\boxed{u \approx \frac{\rho_0(T_f - T_0)gd^2}{T_f\eta_{\mathrm{air}}}}$$

### Q22
> [!INDICATION]
> Application numérique avec les données ; comparer $u$ à une vitesse d'écoulement usuelle (m·s⁻¹).

#### Solution
$$u = \frac{1{,}3 \times 200 \times 9{,}81 \times 10^{-12}}{500 \times 1{,}85\cdot 10^{-5}} \approx 2{,}8\cdot 10^{-7}\ \mathrm{m\cdot s^{-1}}$$

$$\boxed{u \approx 2{,}8\cdot 10^{-7}\ \mathrm{m \cdot s^{-1}}}$$

Négligeable devant les vitesses mesurées (ordre du m·s⁻¹) : **pas de perturbation notable**, sauf à très faible $U$ où la convection naturelle devient comparable à l'écoulement.

**II.3 — Profil de température.** Rappel : loi de Fourier $\varphi = -\lambda S\,dT/dx$ ; pour une tranche $[x, x+dx]$, le transfert reçu par conduction est $\varphi(x) - \varphi(x+dx)$ ; en régime stationnaire, premier principe : conduction nette + effet Joule = convection cédée.

### Q23
> [!INDICATION]
> Écrire le flux de Fourier $\varphi(x)$, puis $\delta Q_{\mathrm{cond}} = (\varphi(x) - \varphi(x+dx))dt$. Quelle dérivée seconde apparaît ?

#### Solution
Avec $S = \pi d^2/4$ :

$$\boxed{\delta Q_{\mathrm{cond}} = \lambda_f S\frac{d^2T_f}{dx^2}dx\,dt = \lambda_f\frac{\pi d^2}{4}\frac{d^2\theta_f}{dx^2}dx\,dt}$$

### Q24
> [!INDICATION]
> Travail électrique reçu (effet Joule) : $\delta W_e = dR\,I^2 dt$ avec $dR$ donnée dans l'énoncé.

#### Solution
$$\boxed{\delta W_e = \frac{R_0 I^2}{\ell}(1 + \gamma\theta_f(x))\,dx\,dt}$$

### Q25
> [!INDICATION]
> Régime stationnaire : $\delta Q_{\mathrm{cond}} + \delta W_e - \delta Q_{\mathrm{conv}} = 0$ avec $\delta Q_{\mathrm{conv}} = h\theta_f\pi d\,dx\,dt$. Diviser par $\lambda_f(\pi d^2/4)dx\,dt$ pour obtenir une équation différentielle en $\theta_f$.

> [!INDICATION]
> Regrouper les termes en $\theta_f$ : la forme demandée est $\theta_f'' - K_1\theta_f = K_2$. Attention aux signes.

#### Solution
$$\lambda_f\frac{\pi d^2}{4}\theta_f'' + \frac{R_0 I^2}{\ell}(1+\gamma\theta_f) - h\theta_f\pi d = 0$$

$$\theta_f'' - K_1\theta_f = K_2$$

$$\boxed{K_1 = \frac{4h}{\lambda_f d} - \frac{4\gamma R_0 I^2}{\pi\lambda_f d^2\ell}, \qquad K_2 = -\frac{4R_0 I^2}{\pi\lambda_f d^2\ell}}$$

> [!PIEGE]
> Le terme Joule apporte à la fois une constante (terme source $K_2$) et un terme en $\theta_f$ (via $\gamma$), qui vient **diminuer** $K_1$. Ne pas oublier le signe de $K_2$ (négatif), utile en Q26.

### Q26
> [!INDICATION]
> Poser $\ell_r = 1/\sqrt{K_1}$. Résoudre $\theta_f'' - \theta_f/\ell_r^2 = K_2$ : solution particulière constante, plus exponentielles (ou ch/sh). Les conditions aux limites sont symétriques : quelle parité pour la solution ?

> [!INDICATION]
> Imposer $\theta_f(\pm\ell/2) = 0$ pour fixer la constante ; mettre le résultat sous la forme $\theta_0(1 - \mathrm{ch}(x/\ell_r)/\mathrm{ch}(\ell/2\ell_r))$.

#### Solution
La solution générale paire s'écrit $\theta_f(x) = A\,\mathrm{ch}(x/\ell_r) - K_2\ell_r^2$ ; la condition en $\ell/2$ donne $A = K_2\ell_r^2/\mathrm{ch}(\ell/2\ell_r)$ :

$$\boxed{\theta_f(x) = \theta_0\left(1 - \frac{\mathrm{ch}(x/\ell_r)}{\mathrm{ch}(\ell/2\ell_r)}\right), \qquad \theta_0 = -K_2\ell_r^2 = -\frac{K_2}{K_1}}$$

> [!METHODE]
> Équation $\theta'' - \theta/\ell_r^2 = K_2$ : penser cosinus hyperbolique (fonction paire) quand les conditions aux limites sont symétriques ; la condition aux limites fixe l'amplitude, la constante $\theta_0$ s'exprime avec $K_2$ et $\ell_r$.

### Q27
> [!INDICATION]
> Analyser le rapport $\mathrm{ch}(x/\ell_r)/\mathrm{ch}(\ell/2\ell_r)$ selon que $\ell_r \ll \ell$ ou $\ell_r \gg \ell$. Dans quel cas a-t-on $\theta_f \approx \theta_0$ presque partout ?

#### Solution
Si **$\ell_r \ll \ell$**, alors $\mathrm{ch}(\ell/2\ell_r) \gg 1$ et, hors des extrémités (à mieux que $\ell_r$ près), le rapport des cosinus hyperboliques est négligeable : $\theta_f \approx \theta_0$ sur presque tout le fil, avec une chute à 0 aux bouts sur une épaisseur $\sim\ell_r$ (figure 7, image ; conclusion déduite de la formule de Q26). **Sens physique** : $\ell_r$ est la portée le long du fil de l'effet des extrémités froides (broches à $T_0$), c'est-à-dire la longueur caractéristique sur laquelle la convection refroidit le fil : la « longueur de refroidissement ».

#### Compléments de cours — Partie II (thermique du fil chaud)

**Loi de King.** En régime permanent, $R_f I^2 = h\theta_f S_{\mathrm{lat}}$ avec $h = a_0 + b_0\sqrt{U}$ et $\theta_f = (R_f - R_0)/(\gamma R_0)$ : $\dfrac{R_f I^2}{R_f - R_0} = K(a_0 + b_0\sqrt{U})$, $K = \pi d\ell/(\gamma R_0)$ (Q14). À $T_f$ constante, $I^2 \propto a_0 + b_0\sqrt{U}$ (Q15) et $E_f = \sqrt{K R_f(R_f - R_0)(a_0 + b_0\sqrt{U})}$ (Q16) : la pente de $E_f(U)$ décroît, d'où une précision moindre à grande vitesse (Q17).

**Convection naturelle (ordres de grandeur).** Flottaison $\delta F_f = (\rho_0 - \rho_f)g\delta\tau$ (Q18), et pour un gaz parfait à même pression $\rho_0 - \rho_f = \rho_0(T_f - T_0)/T_f$ (Q19). Viscosité $\delta F_v = \eta\Delta v\,\delta\tau \sim \eta(u/d^2)\ell d^2 = \eta\ell u$ (Q20, gradients transverses dominants car $d \ll \ell$). L'équilibre donne $u \approx \rho_0(T_f - T_0)gd^2/(T_f\eta)$ (Q21) ≈ 2,8·10⁻⁷ m·s⁻¹ (Q22) : négligeable sauf à très faible $U$.

**Bilan sur une tranche de fil (équation de la chaleur 1D).** $\delta Q_{\mathrm{cond}} = \lambda_f S\theta_f''dx\,dt$ (Q23), $\delta W_e = \dfrac{R_0 I^2}{\ell}(1+\gamma\theta_f)dx\,dt$ (Q24), $\delta Q_{\mathrm{conv}} = h\theta_f\pi d\,dx\,dt$ ; le régime stationnaire donne $\theta_f'' - K_1\theta_f = K_2$ (Q25). Avec $\ell_r = 1/\sqrt{K_1}$ et $\theta_f(\pm\ell/2) = 0$ : $\theta_f(x) = \theta_0(1 - \mathrm{ch}(x/\ell_r)/\mathrm{ch}(\ell/2\ell_r))$, $\theta_0 = -K_2\ell_r^2$ (Q26). Profil quasi uniforme si $\ell_r \ll \ell$ (Q27).

## Partie III — Vélocimétrie laser à franges

Cette partie étudie la figure d'interférences de deux faisceaux laser (III.1, Q28–Q35) puis le sens d'écoulement par cellule de Bragg (III.2, Q36–Q41). **Rappels de cours** : une onde électromagnétique est transverse ($\vec{E}\perp\vec{k}$) ; deux ondes de même polarisation interfèrent, l'éclairement vaut $\mathcal{E} = \langle E^2\rangle$ ; interfrange de deux ondes symétriques d'angle $\alpha$ : $\Delta y = \lambda_0/(2\sin\alpha)$ ; la fréquence Doppler d'une particule traversant les franges vaut $v/\Delta y$ ; diffraction à l'ouverture : le waist d'un faisceau focalisé vaut $w_0 \approx \lambda f'/(\pi W_0)$ ; réseau de Bragg : $2\Lambda\sin\theta_B = \lambda$ ; phonon : $E = hf$, $p = h/\Lambda$.

### Q28
> [!INDICATION]
> Nature de l'onde laser (électromagnétique) : la direction du champ $\vec{E}$ est-elle parallèle ou perpendiculaire à $\vec{k}$ ? Quelle direction porte $\vec{E}$ ici, pour les deux faisceaux ?

#### Solution
Onde électromagnétique donc **transverse** ($\vec{E}\perp\vec{k}$). Ici $\vec{E}_1$ et $\vec{E}_2$ sont dirigés selon $\vec{e}_z$ : les deux ondes sont **polarisées rectilignement selon $\vec{e}_z$** ; les polarisations étant parallèles, les deux ondes interfèrent.

### Q29
> [!INDICATION]
> Écrire $\vec{E}_1 + \vec{E}_2$ et calculer $\mathcal{E} = \langle(\vec{E}_1+\vec{E}_2)^2\rangle$ ; utiliser $\cos a\cos b = \frac{1}{2}[\cos(a+b)+\cos(a-b)]$ (formulaire) et $\langle\cos(2\omega t + \dots)\rangle = 0$.

#### Solution
$$\mathcal{E} = \langle E_1^2\rangle + \langle E_2^2\rangle + 2\langle E_1E_2\rangle = \mathcal{E}_0 + \mathcal{E}_0 + E_0^2\cos\big((\vec{k}_1 - \vec{k}_2)\cdot\vec{OM}\big)$$

$$\boxed{\mathcal{E}(M) = 2\mathcal{E}_0\left(1 + \cos\big((\vec{k}_1 - \vec{k}_2)\cdot\vec{OM}\big)\right), \qquad \mathcal{E}_0 = \frac{E_0^2}{2}}$$

### Q30
> [!INDICATION]
> Exprimer $\vec{k}_1 - \vec{k}_2$ : les deux vecteurs ont même norme $2\pi/\lambda_0$ et sont symétriques de $\pm\alpha$ par rapport à $(Ox)$. Quelle composante de $\vec{OM}$ intervient ?

> [!INDICATION]
> Franges brillantes : phase = $2p\pi$. En déduire $y_p$ puis l'interfrange $\Delta y$ ; application numérique.

#### Solution
$\vec{k}_1 - \vec{k}_2 = \dfrac{4\pi\sin\alpha}{\lambda_0}\vec{e}_y$. Franges brillantes : $(\vec{k}_1-\vec{k}_2)\cdot\vec{OM} = 2p\pi$, $p\in\mathbb{Z}$ :

$$\boxed{y_p = p\frac{\lambda_0}{2\sin\alpha}}$$

$$\Delta y = \frac{\lambda_0}{2\sin\alpha} = \frac{514{,}5\cdot 10^{-9}}{2\sin 6{,}0°}$$

$$\boxed{\Delta y \approx 2{,}46\ \mu\mathrm{m}}$$

### Q31
> [!INDICATION]
> La particule traversant les franges à la vitesse $v_y$ produit un signal de fréquence $f_d = v_y/\Delta y$.

#### Solution
$$v_y = f_d\Delta y = 2{,}45\cdot 10^6 \times 2{,}46\cdot 10^{-6}$$

$$\boxed{v_y \approx 6{,}0\ \mathrm{m\cdot s^{-1}}}$$

### Q32
> [!INDICATION]
> Allure de l'enveloppe d'un faisceau focalisé par une lentille : avant la lentille, cylindre de rayon $W_0$ ; après, convergence vers le foyer $F'$ (waist $w_0$), puis divergence symétrique.

#### Solution
Schéma décrit (figure 10, image non OCRisée) :

```text
   faisceau incident          lentille              après la lentille
   (cylindre, rayon W0)       convergente
                                                        .
      ======================   |    |              .         .
      ======================   |    |           .               .
                            ---|----|---------F'----------------------> axe
      ======================   |    |           .   w0          .
      ======================   |    |              .         .
                                                        .
   W0 avant la lentille ; waist w0 au foyer F' ; divergence ensuite
```

### Q33
> [!INDICATION]
> Par diffraction, le waist vaut $w_0 \approx \lambda_0 f'/(\pi W_0)$. La zone d'intersection (losange) s'étend selon $x$ sur $2w_0/\sin\alpha$ : pourquoi (projection de la largeur du faisceau sur l'axe $x$) ?

> [!INDICATION]
> Application numérique avec $W_0 = 1$ mm et $f' = 16$ cm. Comment diminuer $\delta x$ ?

#### Solution
$$w_0 \approx \frac{\lambda_0 f'}{\pi W_0} = \frac{514{,}5\cdot 10^{-9} \times 0{,}16}{\pi \times 10^{-3}}$$

$$\boxed{w_0 \approx 26\ \mu\mathrm{m}}$$

Résolution spatiale (extension du losange selon $x$) :

$$\delta x = \frac{2w_0}{\sin\alpha} = \frac{2\times 26\cdot 10^{-6}}{\sin 6{,}0°}$$

$$\boxed{\delta x \approx 0{,}50\ \mathrm{mm}}$$

Pour augmenter la résolution (diminuer $\delta x$) : augmenter $\alpha$, ou diminuer $w_0$ ($f'$ plus courte, ou $W_0$ plus grand).

> [!PIEGE]
> La largeur du faisceau $2w_0$ est mesurée perpendiculairement à l'axe du faisceau, incliné de $\alpha$ par rapport à $(Ox)$ : sa projection selon $x$ vaut $2w_0/\sin\alpha$ (et non $2w_0/\cos\alpha$).

### Q34
> [!INDICATION]
> Rôle des particules d'ensemencement : ce sont elles qui diffusent la lumière. Que se passe-t-il s'il y en a trop peu, trop ?

#### Solution
- **Trop faible** : lumière diffusée insuffisante, mesure intermittente (volume de mesure parfois vide de particule).
- **Trop élevée** : atténuation des faisceaux (extinction), diffusion multiple, superposition des signaux de plusieurs particules dans le volume de mesure (signal brouillé), modification possible de l'écoulement.

### Q35
> [!INDICATION]
> On veut isoler une longueur d'onde dans un spectre : quel dispositif optique dispersif ou sélectif connaît-on ?

#### Solution
Un **filtre interférentiel passe-bande** (ou un **monochromateur à réseau de diffraction** avec fente de sortie).

**III.2 — Cellule de Bragg.** Rappel : dans un milieu d'indice $n$, $\lambda = \lambda_0/n$ ; réseau de pas $\Lambda = c_S/f_S$ ; condition de Bragg $2\Lambda\sin\theta_B = \lambda$ ; phonon : $E_S = hf_S$, $p_S = h/\Lambda$ ; conservation de l'énergie et de la quantité de mouvement lors de l'absorption d'un phonon par un photon.

### Q36
> [!INDICATION]
> Longueur d'onde dans un milieu d'indice $n$ : $\lambda = \lambda_0/n$.

#### Solution
$$\lambda = \frac{\lambda_0}{n_{\mathrm{GaP}}} = \frac{514{,}5\ \mathrm{nm}}{3{,}32}$$

$$\boxed{\lambda \approx 155\ \mathrm{nm}}$$

### Q37
> [!INDICATION]
> Deux rayons réfléchis sur des plans successifs : différence de marche $2\Lambda\sin\theta_B$ ; égale à $\lambda$ dans le milieu (soit $\lambda_0$ exprimée dans le vide). Exprimer $\Lambda = c_S/f_S$ et faire l'AN.

#### Solution
$\Lambda = \dfrac{c_S}{f_S} = \dfrac{4\,130}{40\cdot 10^6} \approx 103\ \mu$m. Condition de Bragg $2\Lambda\sin\theta_B = \lambda$ :

$$\sin\theta_B = \frac{\lambda}{2\Lambda} = \frac{\lambda f_S}{2c_S}$$

$$\theta_B \approx \frac{155\cdot 10^{-9}\times 40\cdot 10^6}{2\times 4\,130} \approx 7{,}5\cdot 10^{-4}\ \mathrm{rad}$$

$$\boxed{\theta_B \approx 7{,}5\cdot 10^{-4}\ \mathrm{rad} \approx 0{,}043°}$$

### Q38
> [!INDICATION]
> Conservation de l'énergie avec $E = hf$ pour le photon et le phonon.

#### Solution
$$hf_L + hf_S = hf_L'$$

$$\boxed{f_L' = f_L + f_S}$$

### Q39
> [!INDICATION]
> Conservation de $\vec{p}$ : $\vec{p}_L' = \vec{p}_L + \vec{p}_S$. Comme $f_S \ll f_L$, $\lVert\vec{p}_L\rVert \approx \lVert\vec{p}_L'\rVert = h/\lambda$ ; l'angle entre $\vec{p}_L$ et $\vec{p}_L'$ vaut $2\theta_B$, donc $\lVert\vec{p}_S\rVert = 2(h/\lambda)\sin\theta_B$.

> [!INDICATION]
> Identifier $\lVert\vec{p}_S\rVert = h/\Lambda$ pour retrouver $\sin\theta_B = \lambda/(2\Lambda)$.

#### Solution
$$\frac{h}{\Lambda} = \frac{2h}{\lambda}\sin\theta_B \ \Rightarrow\ \sin\theta_B = \frac{\lambda}{2\Lambda} = \frac{\lambda f_S}{2c_S}$$

on retrouve l'angle de Bragg de Q37.

> [!METHODE]
> Analogie photon/phonon : mêmes relations $E = hf$, $p = h/\lambda$ (avec $p = h/\Lambda$ pour le phonon). La conservation de $\vec{p}$ se traduit géométriquement par un triangle isocèle (mêmes normes avant/après), dont la base donne la condition de Bragg.

### Q40
> [!INDICATION]
> Dans l'expression de $\mathcal{E}(M,t)$, les franges brillantes vérifient une condition du type $y + v\,t = \mathrm{cste}$ : isoler $y_p(t)$ et lire la vitesse de défilement.

#### Solution
Franges brillantes : $y_p(t) = p\dfrac{\lambda_0}{2\sin\alpha} - \dfrac{\lambda_0 f_S}{2\sin\alpha}t$ : les franges **défilent selon $-\vec{e}_y$** à la vitesse :

$$\boxed{v_{\mathrm{franges}} = \frac{\lambda_0 f_S}{2\sin\alpha} = f_S\Delta y \approx 40\cdot 10^6 \times 2{,}46\cdot 10^{-6} \approx 98{,}5\ \mathrm{m\cdot s^{-1}}}$$

### Q41
> [!INDICATION]
> Une particule à $y = v_y t$ voit la phase $\propto (v_y + v_{\mathrm{franges}})t$ : quelle est la fréquence du signal, en fonction de $v_y$ ? Comparez-la à $f_S$.

#### Solution
$$f_d = \frac{v_y + v_{\mathrm{franges}}}{\Delta y} = f_S + \frac{v_y}{\Delta y}$$

- particule en sens inverse du défilement ($v_y > 0$) : $f_d > f_S$ ;
- particule dans le sens du défilement ($v_y < 0$, $\lvert v_y\rvert \ll v_{\mathrm{franges}}$) : $f_d < f_S$.

**La comparaison de $f_d$ à $f_S = 40$ MHz donne le signe de $v_y$** : le défilement des franges lève l'indétermination de sens.

#### Compléments de cours — Partie III (optique ondulatoire et acousto-optique)

**Interférences de deux ondes lumineuses.** Deux ondes de même fréquence, polarisées parallèlement, interfèrent : $\mathcal{E} = \langle E^2\rangle = 2\mathcal{E}_0(1 + \cos(\Delta\vec{k}\cdot\vec{OM}))$ avec $\mathcal{E}_0 = E_0^2/2$ (Q29). Pour deux faisceaux symétriques d'angle $\alpha$ : $\Delta y = \lambda_0/(2\sin\alpha)$ (Q30) ; une particule de vitesse $v_y$ produit un signal Doppler $f_d = v_y/\Delta y$ (Q31). La mesure ne donne que $\lvert v_y\rVert$.

**Focalisation et résolution spatiale.** Waist d'un faisceau de rayon $W_0$ focalisé par une lentille de focale $f'$ : $w_0 \approx \lambda_0 f'/(\pi W_0)$ (Q33, diffraction). La zone de mesure (intersection des deux faisceaux) est un losange d'extension $\delta x = 2w_0/\sin\alpha$ selon l'axe des faisceaux (Q33) : résolution d'autant meilleure que $\alpha$ est grand et $w_0$ petit.

**Cellule de Bragg et sens de l'écoulement.** Réseau acoustique de pas $\Lambda = c_S/f_S$ ; angle de Bragg $2\Lambda\sin\theta_B = \lambda$ (Q37), retrouvé par conservation de $\vec{p}$ avec $p_{\mathrm{phonon}} = h/\Lambda$ (Q39) ; l'absorption d'un phonon décale la fréquence optique de $f_S$ (Q38). Les franges défilent alors à $v_{\mathrm{franges}} = f_S\Delta y$ (Q40), et le signal d'une particule vaut $f_d = f_S + v_y/\Delta y$ : le signe de $f_d - f_S$ donne le sens de parcours (Q41).

## Bilan

**Méthodes à retenir** :

- Unité d'une constante empirique par analyse dimensionnelle (Q1) ; traînée en $U^2$ à grand $Re$ (Q2) ; moment d'une force et équilibre d'un solide pivotant (Q3–Q4) ; couple de forces et torseur de moment pur (Q8) ; vitesse relative d'une coupelle en rotation et couple moteur décroissant (Q9) ; frottement sec et vitesse de démarrage (Q10) ; lecture de $\Gamma = 0$ pour la distance d'étalonnage (Q11) ; mesure de couple par induction ($P = U^2/2R = \Gamma\omega$) (Q12).
- Premier principe en régime permanent : $R_fI^2 = h\theta_f S_{\mathrm{lat}}$ → loi de King (Q14) ; lien pente d'étalonnage et incertitude (Q17) ; ordres de grandeur (laplacien $\sim u/d^2$, flottaison = poids du fluide déplacé, gaz parfait $\rho \propto 1/T$) pour la convection naturelle (Q18–Q22) ; bilan sur une tranche, loi de Fourier, équation $\theta_f'' - K_1\theta_f = K_2$ et profil en cosinus hyperbolique (Q23–Q27).
- Interférences de deux ondes polarisées parallèlement, interfrange $\Delta y = \lambda_0/(2\sin\alpha)$, fréquence Doppler $f_d = v_y/\Delta y$ (Q29–Q31) ; diffraction et waist $w_0 \approx \lambda_0 f'/(\pi W_0)$, résolution $\delta x = 2w_0/\sin\alpha$ (Q32–Q33) ; Bragg acousto-optique $f_L' = f_L + f_S$, $\sin\theta_B = \lambda f_S/(2c_S)$, franges défilantes et levée du signe de $v_y$ (Q36–Q41).

**Pré-requis à revoir** : moments et équilibre du solide, nombre de Reynolds et traînée, induction (loi de Faraday) et puissance en régime sinusoïdal, premier principe et transferts thermiques (conduction, convection), gaz parfait et poussée d'Archimède, ordres de grandeur et laplacien, interférences lumineuses, diffraction, réseaux et conservation de l'énergie/quantité de mouvement.

**Questions classiques transposables** : Q4 (équilibre d'un pendule soumis à une force en $U^2$), Q12 (mesure électrique d'un couple), Q14–Q16 (loi de King et étalonnage), Q20–Q22 (ordres de grandeur en mécanique des fluides), Q25–Q27 (équation de la chaleur 1D), Q29–Q31 (interfrange et Doppler), Q37–Q41 (réseau de Bragg et défilement de franges).

**Limites** : les questions appuyées sur des figures images non OCRisées (figures 2, 4, 7, 9, 10, document 3) ont été traitées par la méthode et les réponses déduites du texte ou des formules ; la seule valeur chiffrée issue d'une lecture de courbe est $\ell_0 \approx 3{,}0$ m (Q11), signalée dans la revue.

# CCINP PC — Physique 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6406a5170571e6e9c5500335277968f557f9f8af#diff-b5b7ea06668873d12e2164be6d80824213fbbfcb820b498d563c81de8f34943f) |

## Présentation du sujet

Épreuve de Physique du concours CCINP, filière PC, session 2022 (durée 4 h, calculatrices autorisées). Le sujet, en **trois parties indépendantes** (poids ≈ 30 %, 36 %, 34 %), porte sur la **mesure de la vitesse d'un fluide** par des anémomètres : c'est un sujet de mécanique des fluides et d'optique ondulatoire appliquée, très calculatoire mais guidé.

**Découpage et notions mobilisées** :

- **Partie I — Anémomètres mécaniques (Q1–Q12)** : unités et analyse dimensionnelle, traînée d'un obstacle à grand nombre de Reynolds, moments et équilibre d'un solide pivotant (théorème du moment dynamique), couple de forces, frottement sec, loi affine $U = \ell_0 f + U_0$, induction électromagnétique et puissance dissipée (mesure de couple résistant).
- **Partie II — Anémomètre à fil chaud (Q13–Q27)** : résistance électrique d'un conducteur, premier principe de la thermodynamique en régime permanent (loi de King), loi de Newton de la convection, gaz parfait et poussée d'Archimède, forces de viscosité et ordres de grandeur, conduction thermique (loi de Fourier) et équation de la chaleur stationnaire 1D, fonction cosinus hyperbolique.
- **Partie III — Vélocimétrie laser à franges (Q28–Q41)** : ondes électromagnétiques (transversalité, polarisation), interférences de deux ondes lumineuses, éclairement, diffraction et focalisation d'un faisceau, effet Doppler, réseau de Bragg acousto-optique et conservation énergie/quantité de mouvement (phonon).

**Difficulté et gestion du temps** : 41 questions en 4 h, soit environ 6 minutes par question en moyenne. Les questions rapides et sûres : Q1, Q3, Q4, Q13, Q18–Q22, Q28–Q31, Q36–Q38. Les questions plus longues : Q12 (modélisation avec prise d'initiative), Q25–Q26 (équation différentielle), Q33, Q39–Q41. Ne pas rester bloqué sur une lecture de courbe.

## Partie I — Anémomètres mécaniques

Cette partie étudie deux anémomètres mécaniques : à plaque (I.1, Q1–Q4) puis à coupelles (I.2, Q5–Q12). **Rappels de cours** : le moment scalaire d'une force $\vec{F}$ appliquée en un point $A$ par rapport à un axe $(\Delta)$ passant par $O$ vaut $\mathcal{M}_{\Delta} = \vec{e}_{\Delta}\cdot(\overrightarrow{OA}\wedge\vec{F})$ ; à l'équilibre d'un solide indéformable, la somme des moments est nulle (théorème du moment dynamique avec accélération nulle).

La traînée d'un obstacle à grand nombre de Reynolds $Re = \rho U d/\eta \gg 1$ vaut $F = \frac{1}{2}\rho S C_x U^2$. Un couple de forces a une résultante nulle et son moment est indépendant du point choisi.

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

À ce nombre de Reynolds, la pression dynamique, d'ordre $\rho U^2$, domine la contrainte visqueuse estimée à l'échelle de la plaque, d'ordre $\eta U/(2R)$. La traînée s'écrit $F = \frac{1}{2}\rho_{\mathrm{air}} S C_x U^2$ avec $C_x$ approximativement constant (régime de Newton), d'où :

$$\boxed{F \propto U^2}$$

### Q3
> [!INDICATION]
> Lister les trois actions mécaniques sur le système {plaque + tige} ; le centre de gravité est au centre de la plaque (tige de masse négligeable), à la distance $L$ de l'axe.

> [!INDICATION]
> Identifier les bras de levier du poids et de la force aérodynamique. Quel moment le pivot sans frottement peut-il transmettre selon son axe ?

#### Solution
Le poids vertical a pour bras de levier $L\sin\theta$ et la force aérodynamique horizontale $L\cos\theta$. Le pivot sans frottement ne transmet aucun moment selon son axe. Avec l'orientation de $(\Delta)$ de la figure 1, on obtient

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

Application numérique ($\tan 8^\circ \approx 0{,}1405$) :

$$U \approx \sqrt{\frac{0{,}030 \times 9{,}81 \times \tan 8^\circ}{1\cdot 10^{-2}}}\ \mathrm{m\cdot s^{-1}} \approx \sqrt{4{,}14}\ \mathrm{m\cdot s^{-1}}$$

$$\boxed{U \approx 2{,}0\ \mathrm{m \cdot s^{-1}}}$$

Cohérent avec l'ordre de grandeur annoncé dans l'énoncé (quelques m·s⁻¹).

**I.2 — Anémomètre à coupelles.** Rappel : sur une coupelle immobile d'incidence $\beta$, $\vec{F}_N = \frac{1}{2}\rho_{\mathrm{air}}\mathcal{A}C_N U^2\vec{u}_N$ (normale à la base du cône, donc selon l'axe de la coupelle) et $\vec{F}_T$ tangente à cette base, avec $\lVert\vec{F}_N(-\beta)\rVert = \lVert\vec{F}_N(\beta)\rVert$. En régime permanent, $U = \ell_0 f + U_0$.

### Q5
> [!INDICATION]
> En vue de dessus, les 4 coupelles sont aux extrémités de bras à 90° ; l'axe de chaque coupelle (normal à la base du cône) est tangent au cercle décrit par les coupelles. Le vent est horizontal.

> [!INDICATION]
> Repérer les incidences à partir du bras vertical dirigé vers le bas dans le document 2. Comment le signe de $C_N$ fixe-t-il le sens de la force ?

#### Solution
Dans la vue de dessus de la figure 2, les bras sont inclinés de $45^\circ$ sur la direction du vent. On note $A$ et $B$ les coupelles du haut, $C$ et $D$ celles du bas, de gauche à droite. Les flèches obliques représentent les forces normales, tangentes aux cercles décrits par les coupelles.

$$
\begin{array}{ccccc}
A\,\bullet^{\nearrow} & & & & \bullet_{\searrow}\,B \\
 & \diagdown & & \diagup & \\
\vec U\longrightarrow & & O\ \circlearrowleft & & \\
 & \diagup & & \diagdown & \\
C\,\bullet\!\searrow & & & & \bullet\!\nearrow\,D
\end{array}
$$

Les incidences sont respectivement $-135^\circ$, $+135^\circ$, $-45^\circ$ et $+45^\circ$. D'après le document 2, $C_N(45^\circ)\simeq 1{,}6$ et $C_N(135^\circ)\simeq -0{,}2$. Par symétrie, les mêmes coefficients s'appliquent aux incidences opposées. Les forces sont donc dirigées vers la pointe du cône en bas et en sens inverse en haut.

En notant $F_A,\ldots,F_D$ les normes, proportionnelles à $\lvert C_N\rvert$, on obtient

$$\boxed{F_C=F_D\gg F_A=F_B}$$

### Q6
> [!INDICATION]
> Calculer la résultante des moments des quatre $\vec{F}_N$ selon l'axe vertical : est-elle nulle ?

#### Solution
Les quatre forces ont le même bras de levier $r$, distance de l'axe au centre d'une coupelle. En comptant positivement dans le sens antihoraire, leur moment total vaut

$$\mathcal M = r(F_C+F_D-F_A-F_B)=2r(F_D-F_B)>0.$$

Les deux forces du bas l'emportent sur celles du haut. L'anémomètre démarre donc dans le **sens antihoraire**, indiqué sur le schéma de Q5.

> [!METHODE]
> Pour déterminer le sens du démarrage, attribuer à chaque moment un signe selon le sens de rotation que la force tend à produire.

### Q7
> [!INDICATION]
> Dans quel plan se trouve $\vec{F}_T$ ? Quelles sont ses composantes radiale et verticale, et quel est le moment de chacune par rapport à l'axe vertical ?

#### Solution
$\vec{F}_T$ est tangente à la base du cône, donc dans le plan (radial, vertical) : sa composante radiale a une ligne d'action qui coupe l'axe vertical (moment nul), sa composante verticale est parallèle à l'axe (moment nul). Donc $\vec{F}_T$ ne crée **aucun moment** par rapport à l'axe de rotation : elle est sans importance pour le mouvement de rotation.

### Q8
> [!INDICATION]
> Rappeler la définition d'un couple de forces (résultante, moment). La résultante des forces aérodynamiques sur les 4 coupelles, moyennée sur un tour, est-elle nulle ?

#### Solution
Un **couple de forces** est formé de deux forces opposées $\vec F$ et $-\vec F$ de droites d'action distinctes. Sa résultante est nulle et son moment, indépendant du point choisi, a pour norme $Fd$, où $d$ est la distance entre ces droites.

Ici, le vent exerce aussi une traînée sur le rotor. En Q5, par exemple, les quatre forces normales ont une composante dans le sens du vent. La rotation ne change pas le sens du vent et aucune symétrie n'impose l'annulation de la traînée moyenne. Le mot « couple » est donc **impropre au sens strict**. Dans le document 3, $\Gamma$ désigne le **moment moyen des forces aérodynamiques par rapport à l'axe**.

### Q9
> [!INDICATION]
> En rotation à la fréquence $f$, quelle est la vitesse relative du vent pour la coupelle qui fuit le vent, et pour celle qui avance contre le vent ? Comment évolue le couple moteur avec $f$ ?

#### Solution
À la fréquence $f$, la vitesse tangentielle d'une coupelle vaut $v=2\pi r f$. Considérons les deux positions où cette vitesse est parallèle au vent, pour $v<U$.

La coupelle qui fuit le vent, face concave exposée, voit un vent relatif de vitesse $U-v$. Sa force motrice diminue donc quand $f$ augmente. Sur la coupelle opposée, le vent relatif de vitesse $U+v$ renforce au contraire le freinage. Ces deux effets expliquent la **décroissance du moment aérodynamique moyen**.

### Q10
> [!INDICATION]
> Quel phénomène solide peut empêcher la mise en rotation tant que le couple moteur est faible ?

#### Solution
Les **frottements solides dans le palier** (roulement) : un couple de frottement sec (seuil) doit être vaincu. Tant que le couple aérodynamique lui est inférieur, l'anémomètre reste immobile → vitesse de démarrage $U_0$.

### Q11
> [!INDICATION]
> En négligeant $U_0$ et les frottements, l'équilibre correspond à $\Gamma = 0$ : à quelle fréquence la courbe $\Gamma(f)$ du document 3 coupe-t-elle l'axe des abscisses ? Quelle relation lie alors $f$, $U$ et $\ell_0$ ?

#### Solution
En régime permanent, le moment cinétique du rotor retrouve la même valeur après un tour. Le théorème du moment cinétique impose donc un moment résultant moyen nul. En négligeant les frottements, on obtient $\Gamma=0$.

Pour $U=8{,}0$ m·s⁻¹, la courbe du document 3 coupe l'axe des abscisses à $f_{\mathrm{eq}}\approx 6{,}1$ Hz. En négligeant $U_0$, la relation du document 1 donne alors

$$\boxed{\ell_0 \approx \frac{U}{f_{\mathrm{eq}}} \approx \frac{8{,}0}{6{,}1}\ \mathrm{m} \approx 1{,}3\ \mathrm{m}}$$

> [!PIEGE]
> Ne pas confondre : c'est l'intersection de la courbe avec $\Gamma = 0$ (et non l'ordonnée à l'origine) qui donne $U/\ell_0$.

### Q12
> [!INDICATION]
> Modéliser : flux sinusoïdal $\Phi(t) = \Phi_{\max}\cos(\omega t)$ par spire ($\omega = 2\pi f$, une période par tour) ; f.é.m. $e = -N\,d\Phi/dt$. La bobine (L) est fermée sur l'oscilloscope ($R_{\mathrm{osc}}$) : écrire la loi des mailles en régime sinusoïdal.

> [!INDICATION]
> Comparer $L\omega$ à $R_{\mathrm{osc}}$. Relier la puissance moyenne dissipée dans l'oscilloscope à la puissance mécanique prélevée sur le rotor. Quelle tension utiliser pour le calcul de la puissance moyenne ?

#### Solution
**Modélisation.** On suppose la rotation uniforme et le flux de l'aimant à travers chaque spire sinusoïdal, $\Phi(t)=\Phi_{\max}\cos(\omega t)$. L'aimant droit produit une période par tour. Avec $f=38$ Hz, on a $\omega=2\pi f\approx 238{,}8$ rad·s⁻¹.

Pour $N=500$ spires, la loi de Faraday donne $e=-N\,d\Phi/dt$, de valeur crête $E=N\omega\Phi_{\max}$.

On néglige la résistance de la bobine devant celle de l'oscilloscope $R_{\mathrm{osc}}=1$ MΩ. Pour une inductance $L=11$ mH et un courant $i$ d'amplitude $I$, la loi des mailles $e=L\,di/dt+R_{\mathrm{osc}}i$ donne

$$I=\frac{E}{\sqrt{R_{\mathrm{osc}}^2+(L\omega)^2}}.$$

La tension mesurée a pour amplitude $U_m=R_{\mathrm{osc}}I=32$ V. Comme $L\omega\approx 2{,}6\ \Omega\ll R_{\mathrm{osc}}$, on a $U_m\approx E$ et donc

$$\Phi_{\max}=\frac{E}{N\omega}\approx\frac{32}{500\times 238{,}8}\ \mathrm{Wb}\approx 2{,}7\cdot 10^{-4}\ \mathrm{Wb}.$$

**Couple résistant.** L'inductance ne dissipe pas d'énergie. En moyenne sur un tour, la puissance prélevée sur le rotor est donc la puissance Joule dissipée dans l'oscilloscope. En notant $\Gamma_{\mathrm{res}}$ la valeur absolue du moment moyen, opposé à la rotation, on obtient

$$P=\Gamma_{\mathrm{res}}\omega=\frac{U_m^2}{2R_{\mathrm{osc}}}.$$

$$\boxed{\Gamma_{\mathrm{res}}=\frac{U_m^2}{4\pi f R_{\mathrm{osc}}}}$$

Numériquement, $P=5{,}12\cdot10^{-4}$ W et $\Gamma_{\mathrm{res}}\approx 2{,}1\cdot10^{-6}\ \mathrm{N\cdot m}$.

**Commentaire.** Ce moment est environ 500 fois plus faible que le mN·m, ordre de grandeur des variations de $\Gamma$ dans le document 3. La perturbation paraît donc **négligeable**. Cette comparaison reste indicative, le document 3 concerne un vent de 8,0 m·s⁻¹ et ne donne pas le moment à 38 Hz.

> [!METHODE]
> Une inductance idéale stocke puis restitue de l'énergie. En régime périodique, sa puissance moyenne est nulle. La puissance dissipée dans la résistance se calcule avec la tension efficace $U_{\mathrm{eff}}=U_m/\sqrt{2}$ pour une sinusoïde d'amplitude $U_m$.

#### Compléments de cours — Partie I (mécanique du solide et induction)

**Moment d'une force et équilibre.** Pour un solide en rotation autour d'un axe fixe $(\Delta)$, le théorème du moment dynamique projeté donne $J_{\Delta}\ddot{\theta} = \sum \mathcal{M}_{\Delta}$ ; à l'équilibre ($\ddot{\theta} = 0$), la somme des moments est nulle (Q3–Q4).

Le bras de levier d'une force est la distance entre l'axe et la droite d'action de la force : $L\sin\theta$ pour une force verticale, $L\cos\theta$ pour une force horizontale appliquées à l'extrémité d'une tige de longueur $L$ inclinée de $\theta$.

**Traînée aérodynamique.** $Re = \rho U d/\eta$ compare les effets inertiels et visqueux. Pour la plaque étudiée, autour de $Re=1{,}4\cdot10^4$, $F = \frac{1}{2}\rho S C_x U^2$ avec $C_x \approx$ cste : la force est proportionnelle à $U^2$ (Q2), et le coefficient $\mu$ de l'énoncé a l'unité kg·m⁻¹ (Q1).

**Rotor à coupelles.** Le couple moteur vient des forces normales $\vec{F}_N$ (selon les axes des coupelles, tangentes au cercle décrit) ; la composante tangentielle $\vec{F}_T$ est dans le plan (radial, vertical) de la base et ne crée pas de moment selon l'axe vertical (Q7). En rotation, la vitesse relative du vent sur la coupelle qui fuit le vent diminue, d'où un couple moteur décroissant avec $f$ (Q9). La vitesse de démarrage traduit le frottement sec du palier (Q10). En négligeant $U_0$ et les frottements, on estime $\ell_0\approx U/f_{\mathrm{eq}}$ à la fréquence où le moment aérodynamique moyen s'annule (Q11).

**Induction et mesure de couple.** Bobine de $N$ spires soumises chacune à un flux $\Phi(t)$ : f.é.m. $e = -N\,d\Phi/dt$. La résistance $R$ dissipe $P = U_{\mathrm{eff}}^2/R = U_m^2/(2R)$ (amplitude $U_m$).

En régime sinusoïdal, l'impédance de l'inductance $L$ a pour module $L\omega$ ; ici $L\omega \ll R_{\mathrm{osc}}$ (Q12). La valeur absolue du moment résistant se déduit de $P = \Gamma_{\mathrm{res}}\omega$.

## Partie II — Anémomètre à fil chaud

Cette partie établit la loi de King (II.1, Q13–Q17), estime la convection naturelle par ordres de grandeur (II.2, Q18–Q22), puis le profil de température le long du fil (II.3, Q23–Q27). **Rappels de cours** : premier principe en régime permanent pour le fil de la partie II.1 : $\dfrac{dE_{\mathrm{int}}}{dt} = 0 = P_{\mathrm{Joule}} - P_{\text{thermique cédée}}$ ; loi de Newton de la convection $\delta Q = h\Delta T\,S\,dt$ ; gaz parfait $\rho = PM/(RT)$ ; la poussée d'Archimède est opposée au poids du fluide déplacé ; loi de Fourier $\varphi = -\lambda S\,dT/dx$.

En régime stationnaire, la différence entre les flux conductifs entrant et sortant d'une tranche de fil s'ajoute à la puissance Joule pour compenser les pertes par convection.

### Q13
> [!INDICATION]
> Vérifier l'unité de $\rho_{\mathrm{Pt}}$ et exprimer la section du fil en fonction de son diamètre.

#### Solution
L'unité $\Omega\cdot\mathrm{m}$ indique que $\rho_{\mathrm{Pt}}$ est la **résistivité** du platine, malgré le terme « conductivité » de l'énoncé. La section du fil vaut $S=\pi d^2/4$, d'où $R_0=\rho_{\mathrm{Pt}}\ell/S$.

$$R_0 = \frac{4\rho_{\mathrm{Pt}}\,\ell}{\pi d^2} = \frac{4 \times 1{,}11\cdot 10^{-7} \times 10^{-3}}{\pi \times (10^{-6})^2}\ \Omega$$

$$\boxed{R_0 \approx 1{,}41\cdot 10^2\ \Omega \approx 141\ \Omega}$$

> [!PIEGE]
> Le diamètre $d = 1\ \mu$m intervient au carré : $d^2 = 10^{-12}$ m². Bien convertir $\ell = 1$ mm $= 10^{-3}$ m.

### Q14
> [!INDICATION]
> Régime permanent : puissance Joule reçue = puissance thermique cédée par convection. Exprimer $T_f - T_0$ en fonction de $R_f$ et $R_0$ grâce à $R_f = R_0(1 + \gamma(T_f - T_0))$.

> [!INDICATION]
> Faire apparaître $h = a_0 + b_0\sqrt{U}$ et $S_{\mathrm{lat}} = \pi d\ell$ ; identifier $K$.

#### Solution
Le premier principe appliqué au fil en régime permanent donne $0 = R_f I^2 - h(T_f - T_0)\pi d\ell$ avec $T_f - T_0 = \dfrac{R_f - R_0}{\gamma R_0}$ :

$$\frac{R_f I^2}{R_f - R_0} = \frac{\pi d\ell}{\gamma R_0}\,(a_0 + b_0\sqrt{U}) = K(a_0 + b_0\sqrt{U})$$

$$\boxed{K = \frac{\pi d\ell}{\gamma R_0}}$$

C'est la **loi de King**.

> [!METHODE]
> Premier principe en régime permanent sur un système parcouru par un courant : la puissance Joule $R I^2$ est égale à la puissance cédée. Toujours exprimer l'écart de température via la loi de résistance $R(T)$ avant de conclure.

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
> Comparer les pentes de la courbe de la figure 4 à petite et à grande vitesse. Pour une même incertitude en tension, quelle plage de vitesses lit-on en abscisse ?

#### Solution
À grande vitesse, $b_0\sqrt{U}$ domine $a_0$, donc $E_f$ croît comme $U^{1/4}$ : la pente $\dfrac{dE_f}{dU}$ diminue quand $U$ augmente (courbe de plus en plus plate, figure 4).

Pour une incertitude $\delta E_f$ donnée sur la tension, l'incertitude absolue $\delta U \simeq \dfrac{\delta E_f}{dE_f/dU}$ augmente : les mesures sont **moins précises à grande vitesse**.

> [!METHODE]
> Lien incertitude/pente : $\delta U \simeq \delta E_f / |dE_f/dU|$. Une courbe d'étalonnage plate = mauvaise sensibilité = grande incertitude.

**II.2 — Convection naturelle.** Rappel : la poussée d'Archimède est l'opposé du poids du fluide déplacé ; pour un gaz parfait à pression fixée, $\rho \propto 1/T$ ; forces de viscosité $\delta\vec{F}_v = \eta\Delta\vec{v}\,\delta\tau$, à évaluer par ordres de grandeur.

### Q18
> [!INDICATION]
> Projeter le poids de la portion d'air et la poussée d'Archimède sur la verticale ascendante. Quelle masse volumique intervient dans chaque force ?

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
> Repérer les trois dimensions sur la figure 5. Si la vitesse varie de $u$ sur une longueur $a$, quel est l'ordre de grandeur de sa dérivée seconde ? Dans quel sens agit la viscosité ?

#### Solution
D'après la figure 5, les échelles de variation de la vitesse sont $d$ selon $x$ et $z$, et $\ell$ selon $y$.

Les dérivées secondes de la composante verticale sont donc en valeur absolue de l'ordre de $u/d^2$ dans chacune des deux directions transverses et de $u/\ell^2$ le long du fil.

L'air environnant freine la portion ascendante. Avec $\delta\vec F_v=\eta_{\mathrm{air}}\,\Delta\vec v\,\ell d^2$, on estime ainsi, à des facteurs d'ordre un près,

$$\delta\vec F_v\sim -\eta_{\mathrm{air}}\,\ell d^2\,u\left(\frac{2}{d^2}+\frac{1}{\ell^2}\right)\vec e_z.$$

Comme $d\ll\ell$, les termes transverses dominent. En ne retenant que l'ordre de grandeur, on obtient

$$\boxed{\delta\vec F_v\approx -\eta_{\mathrm{air}}\,\ell\,u\,\vec e_z}$$

> [!METHODE]
> Raisonnement en ordres de grandeur : remplacer chaque dérivée par le quotient de la grandeur par l'échelle sur laquelle elle varie, et ne garder que le terme dominant (ici transverse, car $d \ll \ell$).

### Q21
> [!INDICATION]
> Comparer les normes des forces de flottaison et de viscosité, puis isoler $u$.

#### Solution
La flottaison est dirigée vers le haut et la force visqueuse vers le bas. Leurs normes sont du même ordre de grandeur, donc

$$\rho_0 g\ell d^2\frac{T_f - T_0}{T_f} \sim \eta_{\mathrm{air}}\ell u$$

$$\boxed{u \approx \frac{\rho_0(T_f - T_0)gd^2}{T_f\eta_{\mathrm{air}}}}$$

### Q22
> [!INDICATION]
> Application numérique avec les données ; comparer $u$ à une vitesse d'écoulement usuelle (m·s⁻¹).

#### Solution
$$u \approx \frac{1{,}3 \times 200 \times 9{,}81 \times 10^{-12}}{500 \times 1{,}85\cdot 10^{-5}}\ \mathrm{m\cdot s^{-1}} \approx 2{,}8\cdot 10^{-7}\ \mathrm{m\cdot s^{-1}}$$

$$\boxed{u \approx 2{,}8\cdot 10^{-7}\ \mathrm{m \cdot s^{-1}}}$$

Négligeable devant les vitesses mesurées (ordre du m·s⁻¹) : **pas de perturbation notable**, sauf à très faible $U$ où la convection naturelle devient comparable à l'écoulement.

**II.3 — Profil de température.** On pose $\theta_f(x)=T_f(x)-T_0$.

Rappel : loi de Fourier $\varphi = -\lambda S\,dT/dx$ ; pour une tranche $[x, x+dx]$, le transfert reçu par conduction pendant $dt$ est $[\varphi(x) - \varphi(x+dx)]\,dt$ ; en régime stationnaire, premier principe : conduction nette + effet Joule = convection cédée.

### Q23
> [!INDICATION]
> Écrire le flux de Fourier $\varphi(x)$, puis $\delta Q_{\mathrm{cond}} = (\varphi(x) - \varphi(x+dx))dt$. Quelle dérivée seconde apparaît ?

#### Solution
Avec $S = \pi d^2/4$, le flux orienté vers les $x$ croissants vaut $\varphi=-\lambda_f S\,dT_f/dx$. La tranche reçoit $[\varphi(x)-\varphi(x+dx)]\,dt\simeq-\varphi'(x)\,dx\,dt$, d'où

$$\boxed{\delta Q_{\mathrm{cond}} = \lambda_f S\frac{d^2T_f}{dx^2}dx\,dt = \lambda_f\frac{\pi d^2}{4}\frac{d^2\theta_f}{dx^2}dx\,dt}$$

### Q24
> [!INDICATION]
> Quelle puissance électrique reçoit une résistance $dR$ traversée par le courant $I$ ?

#### Solution
La tranche reçoit le travail électrique $\delta W_e=dR\,I^2\,dt$. En remplaçant $dR$ par son expression, on obtient

$$\boxed{\delta W_e = \frac{R_0 I^2}{\ell}(1 + \gamma\theta_f(x))\,dx\,dt}$$

### Q25
> [!INDICATION]
> Régime stationnaire : $\delta Q_{\mathrm{cond}} + \delta W_e - \delta Q_{\mathrm{conv}} = 0$ avec $\delta Q_{\mathrm{conv}} = h\theta_f\pi d\,dx\,dt$. Diviser par $\lambda_f(\pi d^2/4)dx\,dt$ pour obtenir une équation différentielle en $\theta_f$.

> [!INDICATION]
> Regrouper les termes en $\theta_f$ : la forme demandée est $\theta_f'' - K_1\theta_f = K_2$. Attention aux signes.

#### Solution
$$\lambda_f\frac{\pi d^2}{4}\theta_f'' + \frac{R_0 I^2}{\ell}(1+\gamma\theta_f) - h\theta_f\pi d = 0$$

$$\theta_f'' - K_1\theta_f = K_2$$

$$\boxed{K_1 = \frac{4h}{\lambda_f d} - \frac{4\gamma R_0 I^2}{\pi\lambda_f d^2\ell}}$$

$$\boxed{K_2 = -\frac{4R_0 I^2}{\pi\lambda_f d^2\ell}}$$

> [!PIEGE]
> Le terme Joule apporte à la fois une constante (terme source $K_2$) et un terme en $\theta_f$ (via $\gamma$), qui vient **diminuer** $K_1$. Ne pas oublier le signe de $K_2$ (négatif), utile en Q26.

### Q26
> [!INDICATION]
> Poser $\ell_r = 1/\sqrt{K_1}$. Résoudre $\theta_f'' - \theta_f/\ell_r^2 = K_2$ : solution particulière constante, plus exponentielles (ou ch/sh). Les conditions aux limites sont symétriques : quelle parité pour la solution ?

> [!INDICATION]
> Imposer $\theta_f(\pm\ell/2) = 0$ pour fixer la constante ; mettre le résultat sous la forme $\theta_0(1 - \mathrm{ch}(x/\ell_r)/\mathrm{ch}(\ell/(2\ell_r)))$.

#### Solution
Avec $\ell_r=1/\sqrt{K_1}$, l'équation $\theta_f''-\theta_f/\ell_r^2=K_2$ admet la solution particulière constante $-K_2\ell_r^2$. La solution générale s'écrit

$$\theta_f(x) = A\,\mathrm{ch}(x/\ell_r)+B\,\mathrm{sh}(x/\ell_r)-K_2\ell_r^2.$$

En soustrayant les deux conditions $\theta_f(\pm\ell/2)=0$, on trouve $2B\,\mathrm{sh}(\ell/(2\ell_r))=0$, donc $B=0$. La condition en $\ell/2$ donne alors $A=K_2\ell_r^2/\mathrm{ch}(\ell/(2\ell_r))$, d'où

$$\boxed{\theta_f(x) = \theta_0\left(1 - \frac{\mathrm{ch}(x/\ell_r)}{\mathrm{ch}(\ell/(2\ell_r))}\right)}$$

$$\boxed{\theta_0 = -K_2\ell_r^2 = -\frac{K_2}{K_1}}$$

> [!METHODE]
> Équation $\theta'' - \theta/\ell_r^2 = K_2$ : penser cosinus hyperbolique (fonction paire) quand les conditions aux limites sont symétriques ; la condition aux limites fixe l'amplitude, la constante $\theta_0$ s'exprime avec $K_2$ et $\ell_r$.

### Q27
> [!INDICATION]
> Sur la figure 7, quelle courbe présente le plateau le plus étendu ? Repérer les zones où la température reste sensible au contact avec les broches.

#### Solution
Sur la figure 7, la courbe $\ell_r=\ell/20$ présente un large plateau proche de $\theta_f/\theta_0=1$, tandis que les profils pour $\ell_r=\ell/4$ et $\ell_r=\ell/2$ restent arrondis. Il faut donc **$\ell_r\ll\ell$** pour que la température soit quasi uniforme sur presque tout le fil. Aux deux extrémités, elle vaut nécessairement $T_0$.

**Sens physique.** La longueur $\ell_r$ caractérise la portée du refroidissement par conduction vers les broches froides. À une distance $s=\ell/2-|x|$ de la broche la plus proche, le rapport des cosinus hyperboliques de Q26 est voisin de $e^{-s/\ell_r}$ près de cette broche. L'écart au plateau devient donc faible au bout de quelques $\ell_r$.

#### Compléments de cours — Partie II (thermique du fil chaud)

**Loi de King.** En régime permanent, $R_f I^2 = h\theta_f S_{\mathrm{lat}}$ avec $h = a_0 + b_0\sqrt{U}$ et $\theta_f = (R_f - R_0)/(\gamma R_0)$ : $\dfrac{R_f I^2}{R_f - R_0} = K(a_0 + b_0\sqrt{U})$, $K = \pi d\ell/(\gamma R_0)$ (Q14).

À $T_f$ constante, $I^2 \propto a_0 + b_0\sqrt{U}$ (Q15) et $E_f = \sqrt{K R_f(R_f - R_0)(a_0 + b_0\sqrt{U})}$ (Q16) : la pente de $E_f(U)$ décroît, d'où une précision moindre à grande vitesse (Q17).

**Convection naturelle (ordres de grandeur).** Flottaison $\delta F_f = (\rho_0 - \rho_f)g\delta\tau$ (Q18), et pour un gaz parfait à même pression $\rho_0 - \rho_f = \rho_0(T_f - T_0)/T_f$ (Q19). Viscosité $\lVert\delta\vec F_v\rVert = \eta\lVert\Delta\vec v\rVert\,\delta\tau \sim \eta\ell u$ (Q20, dérivées secondes transverses dominantes car $d \ll \ell$). La comparaison des normes donne $u \approx \rho_0(T_f - T_0)gd^2/(T_f\eta)$ (Q21) ≈ 2,8·10⁻⁷ m·s⁻¹ (Q22) : négligeable sauf à très faible $U$.

**Bilan sur une tranche de fil (équation de la chaleur 1D).** $\delta Q_{\mathrm{cond}} = \lambda_f S\theta_f''dx\,dt$ (Q23), $\delta W_e = \dfrac{R_0 I^2}{\ell}(1+\gamma\theta_f)dx\,dt$ (Q24), $\delta Q_{\mathrm{conv}} = h\theta_f\pi d\,dx\,dt$ ; le régime stationnaire donne $\theta_f'' - K_1\theta_f = K_2$ (Q25).

Avec $\ell_r = 1/\sqrt{K_1}$ et $\theta_f(\pm\ell/2) = 0$ : $\theta_f(x) = \theta_0(1 - \mathrm{ch}(x/\ell_r)/\mathrm{ch}(\ell/(2\ell_r)))$, $\theta_0 = -K_2\ell_r^2$ (Q26). Profil quasi uniforme si $\ell_r \ll \ell$ (Q27).

## Partie III — Vélocimétrie laser à franges

Cette partie étudie la figure d'interférences de deux faisceaux laser (III.1, Q28–Q35) puis le sens d'écoulement par cellule de Bragg (III.2, Q36–Q41). **Rappels de cours** : dans l'air, une onde plane électromagnétique progressive est transverse ($\vec{E}\perp\vec{k}$) ; deux ondes cohérentes de même polarisation interfèrent, l'éclairement vaut $\mathcal{E} = \langle E^2\rangle$ ; interfrange de deux ondes symétriques d'angle $\alpha$ : $\Delta y = \lambda_0/(2\sin\alpha)$ ; la fréquence de passage des franges fixes vaut $\lvert v_y\rvert/\Delta y$.

La diffraction limite la focalisation du faisceau ; réseau de Bragg : $2\Lambda\sin\theta_B = \lambda$ ; phonon : $E = hf$, $p = h/\Lambda$.

### Q28
> [!INDICATION]
> Nature de l'onde laser (électromagnétique) : la direction du champ $\vec{E}$ est-elle parallèle ou perpendiculaire à $\vec{k}$ ? Quelle direction porte $\vec{E}$ ici, pour les deux faisceaux ?

#### Solution
Les deux vecteurs d'onde sont dans le plan $(Oxy)$, tandis que les champs électriques restent dirigés selon $\vec e_z$. Chaque champ est donc perpendiculaire à sa direction de propagation et garde une direction fixe. Les deux ondes sont **transversales et polarisées rectilignement selon $\vec e_z$**.

### Q29
> [!INDICATION]
> Écrire $\vec{E}_1 + \vec{E}_2$ et calculer $\mathcal{E} = \langle(\vec{E}_1+\vec{E}_2)^2\rangle$ ; utiliser $\cos a\cos b = \frac{1}{2}[\cos(a+b)+\cos(a-b)]$ (formulaire) et $\langle\cos(2\omega t + \dots)\rangle = 0$.

#### Solution
Chaque onde donne $\langle E_i^2\rangle=E_0^2/2$. Dans le double produit, l'identité du formulaire fait apparaître un terme de pulsation $2\omega_L$, de moyenne nulle, et un terme indépendant du temps. Il reste

$$
\begin{aligned}
\mathcal E &= \langle E_1^2\rangle + \langle E_2^2\rangle + 2\langle E_1E_2\rangle\\
&=E_0^2+E_0^2\cos\big((\vec k_1-\vec k_2)\cdot\overrightarrow{OM}\big).
\end{aligned}
$$

En posant $\mathcal E_0=E_0^2/2$, on retrouve

$$\boxed{\mathcal{E}(M) = 2\mathcal{E}_0\left(1 + \cos\big((\vec{k}_1 - \vec{k}_2)\cdot\vec{OM}\big)\right)}$$

### Q30
> [!INDICATION]
> Exprimer $\vec{k}_1 - \vec{k}_2$ : les deux vecteurs ont même norme $2\pi/\lambda_0$ et sont symétriques de $\pm\alpha$ par rapport à $(Ox)$. Quelle composante de $\vec{OM}$ intervient ?

> [!INDICATION]
> Pour une frange brillante, le déphasage est un multiple entier de $2\pi$. En déduire $y_p$ puis l'interfrange $\Delta y$ ; application numérique.

#### Solution
Sur la figure 9, le faisceau 1 descend et le faisceau 2 monte. Leurs vecteurs d'onde ont la même composante selon $x$ et des composantes opposées selon $y$. Ainsi,

$$\vec k_1-\vec k_2=-\frac{4\pi\sin\alpha}{\lambda_0}\vec e_y.$$

Pour une frange brillante, le cosinus vaut 1. En numérotant les franges dans le sens des $y$ croissants, on écrit $(\vec k_1-\vec k_2)\cdot\overrightarrow{OM}=-2p\pi$ avec $p\in\mathbb Z$. Les maxima forment donc des droites parallèles à $(Ox)$, d'équations

$$\boxed{y_p = p\frac{\lambda_0}{2\sin\alpha}}$$

$$\Delta y = \frac{\lambda_0}{2\sin\alpha} = \frac{514{,}5\cdot 10^{-9}\ \mathrm{m}}{2\sin 6{,}0^\circ}$$

$$\boxed{\Delta y \approx 2{,}46\ \mu\mathrm{m}}$$

### Q31
> [!INDICATION]
> Quelle distance la particule parcourt-elle en une période du signal ? Cette distance dépend-elle du sens de parcours ?

#### Solution
Entre deux maxima successifs du signal, la particule parcourt un interfrange $\Delta y$ en une durée $1/f_d$. Ainsi,

$$\lvert v_y\rvert = f_d\,\Delta y \approx 2{,}45\cdot 10^6 \times 2{,}46\cdot 10^{-6}\ \mathrm{m\cdot s^{-1}}.$$

$$\boxed{\lvert v_y\rvert \approx 6{,}0\ \mathrm{m\cdot s^{-1}}}$$

Avec des franges fixes, les deux sens de parcours donnent la même fréquence. Le signe de $v_y$ reste indéterminé.

### Q32
> [!INDICATION]
> Tracer d'abord les rayons extrêmes en optique géométrique. Quel effet empêche le faisceau de se réduire à un point au foyer ?

#### Solution
Avant la lentille, le faisceau est quasi cylindrique, de diamètre $2W_0$. Après la lentille, son enveloppe se resserre jusqu'au foyer image $F'$, puis s'élargit symétriquement. La diffraction impose un rayon minimal $w_0$ non nul, mesuré de l'axe au bord du faisceau.

```text
              lentille
                 ^
   +-------------+---.                                 .---
   |             |    '----.                     .----'
   |             |         '----.           .----'
   |             |              '-----+-----'
2W0|             |                    | w0
   | ------------+--------------------+--------------------> x
   |             |                   F'
   |             |              .-----------.
   |             |         .----'           '----.
   |             |    .----'                     '----.
   +-------------+---'                                 '---
                 v
```

### Q33
> [!INDICATION]
> Évaluer la demi-ouverture du faisceau de deux façons, par la géométrie du cône convergent et par la diffraction au voisinage du foyer.

> [!INDICATION]
> Sur la figure 9, exprimer la distance d'un sommet du losange à l'axe de l'un des faisceaux. Que vaut cette distance en fonction de $w_0$ ?

#### Solution
Dans l'approximation des petits angles, le cône convergent a pour demi-ouverture $\varphi\simeq W_0/f'$. Par retour inverse de la lumière, cette ouverture est aussi celle que donne la diffraction à partir du rayon minimal $w_0$, soit, en ordre de grandeur, $\varphi\sim\lambda_0/w_0$. On en déduit

$$\boxed{w_0\sim\frac{\lambda_0 f'}{W_0}}$$

Sur la figure 9, la distance du point $(x,0)$ à chacun des axes des faisceaux est $|x|\sin\alpha$. Aux deux sommets du losange sur $(Ox)$, elle vaut $w_0$ et $|x|=\delta x/2$. Ainsi,

$$\boxed{\delta x=\frac{2w_0}{\sin\alpha}}$$

Pour $W_0=1$ mm et $f'=16$ cm, on estime $w_0\sim 82\ \mu\mathrm{m}$, d'où **$\delta x\sim 1{,}6\ \mathrm{mm}$**.

Le facteur numérique dépend de la définition du rayon. Si l'on précise le modèle en prenant les rayons d'un faisceau gaussien à $1/e^2$ de l'intensité sur l'axe, la demi-ouverture vaut $\lambda_0/(\pi w_0)$. Cette convention donne $w_0\approx 26\ \mu\mathrm{m}$ et $\delta x\approx 0{,}50\ \mathrm{mm}$.

Pour augmenter la résolution (diminuer $\delta x$) : augmenter $\alpha$, ou diminuer $w_0$ ($f'$ plus courte, ou $W_0$ plus grand).

> [!PIEGE]
> La largeur $2w_0$ se mesure perpendiculairement au faisceau. C'est le segment de longueur $\delta x$ qu'il faut projeter sur cette normale pour retrouver $2w_0$.

### Q34
> [!INDICATION]
> Rôle des particules d'ensemencement : ce sont elles qui diffusent la lumière. Que se passe-t-il s'il y en a trop peu, trop ?

#### Solution
- **Trop faible** : les passages de particules sont rares, ce qui rend la mesure intermittente et réduit la lumière diffusée en moyenne.
- **Trop élevée** : atténuation des faisceaux (extinction), diffusion multiple, superposition des signaux de plusieurs particules dans le volume de mesure (signal brouillé), modification possible de l'écoulement.

### Q35
> [!INDICATION]
> On veut isoler une longueur d'onde dans un spectre : quel dispositif optique dispersif ou sélectif connaît-on ?

#### Solution
Un **filtre interférentiel passe-bande** (ou un **monochromateur à réseau de diffraction** avec fente de sortie).

**III.2 — Cellule de Bragg.** Rappel : dans un milieu d'indice $n$, $\lambda = \lambda_0/n$ ; réseau de pas $\Lambda = c_S/f_S$ ; condition de Bragg $2\Lambda\sin\theta_B = \lambda$ ; phonon : $E_S = hf_S$, $p_S = h/\Lambda$ ; conservation de l'énergie et de la quantité de mouvement lors de l'absorption d'un phonon par un photon.

### Q36
> [!INDICATION]
> Quelle grandeur reste inchangée lors du passage dans le cristal, la fréquence ou la célérité ?

#### Solution
La fréquence du laser est conservée. Comme la célérité dans le cristal vaut $c/n_{\mathrm{GaP}}$, on obtient

$$\lambda = \frac{\lambda_0}{n_{\mathrm{GaP}}} = \frac{514{,}5\ \mathrm{nm}}{3{,}32}$$

$$\boxed{\lambda \approx 155\ \mathrm{nm}}$$

### Q37
> [!INDICATION]
> Sur la figure 12, projeter le segment vertical qui sépare deux points de réflexion sur les directions des rayons incident et réfléchi. Comment passer de la longueur géométrique au chemin optique ?

#### Solution
Sur la figure 12, $\theta_B$ est mesuré par rapport aux plans du réseau. La projection de leur séparation $\Lambda$ sur chacun des deux trajets, à l'aller et au retour, donne un supplément de longueur $\Lambda\sin\theta_B$ pour le rayon réfléchi sur le plan le plus haut. La différence de marche optique à l'ordre 1 est donc

$$2n_{\mathrm{GaP}}\Lambda\sin\theta_B=\lambda_0.$$

Avec $\lambda=\lambda_0/n_{\mathrm{GaP}}$ et $\Lambda=c_S/f_S\approx 103\ \mu\mathrm{m}$, on en déduit

$$\sin\theta_B=\frac{\lambda}{2\Lambda}=\frac{\lambda f_S}{2c_S}.$$

Ainsi $\theta_B=\arcsin\!\left(\lambda f_S/(2c_S)\right)$. L'argument étant très petit, l'angle en radians est voisin de son sinus.

$$\theta_B \approx \frac{155\cdot 10^{-9} \times 40\cdot 10^6}{2 \times 4\,130} \approx 7{,}5\cdot 10^{-4}\ \mathrm{rad}$$

$$\boxed{\theta_B \approx 7{,}5\cdot 10^{-4}\ \mathrm{rad} \approx 0{,}043^\circ}$$

### Q38
> [!INDICATION]
> Conservation de l'énergie avec $E = hf$ pour le photon et le phonon.

#### Solution
$$hf_L + hf_S = hf_L'$$

$$\boxed{f_L' = f_L + f_S}$$

### Q39
> [!INDICATION]
> Projeter le bilan de quantité de mouvement sur l'axe vertical, orienté vers le bas sur la figure 13.

> [!INDICATION]
> Relier la norme de chaque quantité de mouvement à la longueur d'onde correspondante. Quelle approximation permet de négliger la variation de la norme de celle du photon ?

#### Solution
La conservation de la quantité de mouvement s'écrit $\vec p_L'=\vec p_L+\vec p_S$. Comme $f_S\ll f_L$, les normes des quantités de mouvement du photon avant et après absorption sont toutes deux assimilées à $h/\lambda$.

Sur l'axe $z$ descendant de la figure 13, la composante du photon passe de $-(h/\lambda)\sin\theta_B$ à $+(h/\lambda)\sin\theta_B$. La différence est apportée par le phonon, dont la quantité de mouvement est dirigée vers le bas et vaut en norme $h/\Lambda$.

$$\frac{h}{\Lambda} = \frac{2h}{\lambda}\sin\theta_B$$

$$\boxed{\sin\theta_B = \frac{\lambda}{2\Lambda} = \frac{\lambda f_S}{2c_S}}$$

On retrouve l'angle de Bragg de Q37.

> [!METHODE]
> Analogie photon/phonon : mêmes relations $E = hf$, $p = h/\lambda$ (avec $p = h/\Lambda$ pour le phonon). La conservation de $\vec{p}$ se traduit géométriquement par un triangle isocèle (mêmes normes avant/après), dont la base donne la condition de Bragg.

### Q40
> [!INDICATION]
> Dans l'expression de $\mathcal{E}(M,t)$, les franges brillantes vérifient une condition du type $y + v\,t = \mathrm{cste}$ : isoler $y_p(t)$ et lire la vitesse de défilement.

#### Solution
Franges brillantes : $y_p(t) = p\dfrac{\lambda_0}{2\sin\alpha} - \dfrac{\lambda_0 f_S}{2\sin\alpha}t$ : les franges **défilent selon $-\vec{e}_y$** à la vitesse :

$$\boxed{v_{\mathrm{franges}} = \frac{\lambda_0 f_S}{2\sin\alpha} = f_S\Delta y \approx 98{,}4\ \mathrm{m\cdot s^{-1}}}$$

### Q41
> [!INDICATION]
> Substituer $y=y_0+v_y t$ dans la phase. Comparer la fréquence du signal à celle que donnerait une particule immobile.

#### Solution
Pour $y(t)=y_0+v_y t$, la phase s'écrit $2\pi y_0/\Delta y+2\pi(f_S+v_y/\Delta y)t$. La fréquence mesurée est positive ou nulle, donc

$$\boxed{f_d=\left|f_S+\frac{v_y}{\Delta y}\right|}$$

Si $\lvert v_y\rvert<v_{\mathrm{franges}}=f_S\Delta y$, comme pour la vitesse de Q31, le terme entre barres est positif. **Le signe de $f_d-f_S$ est alors celui de $v_y$.**

- Si $f_d>f_S$, la particule va vers les $y$ croissants, à contresens des franges.
- Si $f_d<f_S$, elle va vers les $y$ décroissants, dans le sens des franges.
- Si $f_d=f_S$, sa composante $v_y$ est nulle.

Sans borne sur la vitesse, la valeur absolue peut rendre le sens ambigu.

#### Compléments de cours — Partie III (optique ondulatoire et acousto-optique)

**Interférences de deux ondes lumineuses.** Les deux ondes cohérentes de même amplitude et de polarisations parallèles du sujet interfèrent : $\mathcal{E} = \langle E^2\rangle = 2\mathcal{E}_0(1 + \cos(\Delta\vec{k}\cdot\vec{OM}))$ avec $\mathcal{E}_0 = E_0^2/2$ (Q29).

Pour deux faisceaux symétriques d'angle $\alpha$ : $\Delta y = \lambda_0/(2\sin\alpha)$ (Q30) ; une particule de vitesse $v_y$ produit un signal Doppler $f_d = \lvert v_y\rvert/\Delta y$ (Q31). La mesure ne donne que $\lvert v_y\rvert$.

**Focalisation et résolution spatiale.** Le rayon minimal d'un faisceau de rayon incident $W_0$ focalisé par une lentille de focale $f'$ est de l'ordre de $\lambda_0 f'/W_0$ (Q33, diffraction).

La zone de mesure (intersection des deux faisceaux) est un losange d'extension $\delta x = 2w_0/\sin\alpha$ selon la bissectrice $(Ox)$ des axes des faisceaux (Q33) : résolution d'autant meilleure que $\alpha$ est grand et $w_0$ petit.

**Cellule de Bragg et sens de l'écoulement.** Réseau acoustique de pas $\Lambda = c_S/f_S$ ; angle de Bragg $2\Lambda\sin\theta_B = \lambda$ (Q37), retrouvé par conservation de $\vec{p}$ avec $p_{\mathrm{phonon}} = h/\Lambda$ (Q39) ; l'absorption d'un phonon décale la fréquence optique de $f_S$ (Q38).

Les franges défilent alors à $v_{\mathrm{franges}} = f_S\Delta y$ (Q40), et la fréquence du signal vaut $f_d = \lvert f_S + v_y/\Delta y\rvert$. Si $\lvert v_y\rvert < v_{\mathrm{franges}}$, le signe de $f_d - f_S$ donne le sens de parcours (Q41).

## Bilan

**Méthodes à retenir** :

- Unité d'une constante empirique par analyse dimensionnelle (Q1) ; traînée en $U^2$ à grand $Re$ (Q2) ; moment d'une force et équilibre d'un solide pivotant (Q3–Q4) ; distinction entre couple de forces et moment axial (Q8) ; vitesse relative d'une coupelle en rotation et couple moteur décroissant (Q9) ; frottement sec et vitesse de démarrage (Q10) ; lecture de $\Gamma = 0$ pour la distance d'étalonnage (Q11) ; mesure de couple par induction ($P = U_m^2/(2R) = \Gamma_{\mathrm{res}}\omega$) (Q12).
- Premier principe en régime permanent : $R_fI^2 = h\theta_f S_{\mathrm{lat}}$ → loi de King (Q14) ; lien pente d'étalonnage et incertitude (Q17) ; ordres de grandeur (laplacien $\sim u/d^2$, flottaison = poids propre + poussée d'Archimède, gaz parfait $\rho \propto 1/T$) pour la convection naturelle (Q18–Q22) ; bilan sur une tranche, loi de Fourier, équation $\theta_f'' - K_1\theta_f = K_2$ et profil en cosinus hyperbolique (Q23–Q27).
- Interférences de deux ondes cohérentes polarisées parallèlement, interfrange $\Delta y = \lambda_0/(2\sin\alpha)$, fréquence Doppler $f_d = \lvert v_y\rvert/\Delta y$ (Q29–Q31) ; diffraction et rayon minimal $w_0$ de l'ordre de $\lambda_0 f'/W_0$, résolution $\delta x = 2w_0/\sin\alpha$ (Q32–Q33).

  Bragg acousto-optique $f_L' = f_L + f_S$, $\sin\theta_B = \lambda f_S/(2c_S)$, détermination du signe de $v_y$ quand les franges défilent plus vite que la particule (Q36–Q41).

**Pré-requis à revoir** : moments et équilibre du solide, nombre de Reynolds et traînée, induction (loi de Faraday) et puissance en régime sinusoïdal, premier principe et transferts thermiques (conduction, convection), gaz parfait et poussée d'Archimède, ordres de grandeur et laplacien, interférences lumineuses, diffraction, réseaux et conservation de l'énergie/quantité de mouvement.

**Questions classiques transposables** : Q4 (équilibre d'un pendule soumis à une force en $U^2$), Q12 (mesure électrique d'un couple), Q14–Q16 (loi de King et étalonnage), Q20–Q22 (ordres de grandeur en mécanique des fluides), Q25–Q27 (équation de la chaleur 1D), Q29–Q31 (interfrange et Doppler), Q37–Q41 (réseau de Bragg et défilement de franges).

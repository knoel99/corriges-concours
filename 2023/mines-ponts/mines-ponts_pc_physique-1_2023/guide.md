# Mines-Ponts PC — Physique 1 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a4bdde8350f3b90eb8deb90b570896b58bc4a0f4#diff-bdb3ebf451dcfdae99cb4f39f6010fd2e827b8d4695294b167a617eda6597bb9) |

## Présentation du sujet

Première épreuve de Physique de la filière PC du concours Mines-Ponts 2023 (aussi proposée au concours Centrale-Supélec, cycle international) : 3 heures, calculatrice interdite, énoncé de 8 pages avec formulaire et données. **Toutes les applications numériques se font avec 1 chiffre significatif** — c'est une consigne de l'énoncé, à appliquer dès la première question. Le sujet, « Les sylphes », étudie les émissions lumineuses rouges produites entre 40 et 80 km d'altitude au-dessus des orages. Trois parties largement indépendantes, 24 questions :

- **Partie I — Observation des sylphes (Q1–Q12)** : spectre/couleur des sylphes et absorption par l'O2 à 762 nm (Q1–Q3), visibilité depuis le sol et ligne d'horizon (Q2), mécanique du vol orbital de l'ISS : Gauss, orbite circulaire, Kepler III, caméras embarquées (Q4–Q7), puis modèle barométrique de l'atmosphère avec gradient de température et pesanteur variable (Q8–Q12) ;
- **Partie II — Une atmosphère électrique (Q13–Q17)** : onde électromagnétique plane dans un plasma d'électrons sans collisions — force de Lorentz, conductivité complexe, dispersion, pulsation plasma et coupure (Q13–Q16), et lecture d'une carte d'échos radar à 2,2 MHz (Q17) ;
- **Partie III — Formation avalancheuse (Q18–Q24)** : statistique des chocs et libre parcours moyen (Q18–Q20), ionisation du N2 par le champ local (Q21), électrons cosmiques relativistes (Q22–Q23), croissance de la cascade jusqu'à $n = 10^{11}$ m⁻³ (Q24).

**Notions du programme mobilisées** : optique/ondes (absorption atmosphérique), gravitation et mécanique du point (théorème de Gauss, satellite circulaire, lois de Kepler), statique des fluides et gaz parfait, électromagnétisme dans un plasma (équations de Maxwell, conductivité, relation de dispersion), bilan des collisions, calcul d'une moyenne par intégration, domaine de validité de la mécanique classique.

**Difficulté et gestion du temps** : 3 h pour 24 questions, soit environ 7 minutes par question en moyenne. Les questions rapides et sûres : Q4–Q6 (orbite), Q8 (H), Q10 (loi barométrique), Q13–Q16 (plasma, calculs directs), Q18–Q20 (loi exponentielle), Q22 (limite de la mécanique classique). Les questions qui demandent du recul : Q2 (géométrie de l'horizon), Q9 (décomposition et intégration), Q21 (bilan énergétique), Q24 (équation transcendante).

## Partie I — Observation des sylphes

Cette partie enchaîne l'optique de l'observation (Q1–Q3), la géométrie de la visibilité depuis le sol (Q2), la mécanique orbitale de l'ISS (Q4–Q7) et un modèle d'atmosphère avec gradient thermique et pesanteur variable (Q8–Q12).

**Rappels de cours** : théorème de Gauss pour une distribution à symétrie sphérique ($G(r) = GM/r^2$ à l'extérieur) ; satellite circulaire : la gravitation, perpendiculaire à la vitesse, ne travaille pas, donc la norme de la vitesse est constante, et $v^2/r = G(r)$ ; troisième loi de Kepler $T^2/a^3 = 4\pi^2/(GM)$.

Statique des fluides $\overrightarrow{\nabla}P = \rho\vec{g}$ ; gaz parfait $P = \rho RT/M$ ; loi barométrique isotherme $P = P_0 e^{-z/H}$ avec $H = RT_0/(Mg_0)$.

### Q1
> [!INDICATION]
> Distinguer le spectre émis à gauche de la figure 2 et le coefficient de transmission de l'atmosphère à droite. Quelles bandes du spectre sont visibles par l'œil ?

> [!INDICATION]
> Pour l'observation depuis le sol : quelle espèce atmosphérique absorbe, et à quelle longueur d'onde précise ? Quels autres facteurs (durée, altitude) rendent l'observation difficile ?

#### Solution
Sur la figure 2, les pics visibles les plus intenses se situent dans le **rouge**, notamment vers 650 à 680 nm et à la limite du proche infrarouge, vers 760 nm. Les pics vers 300 à 380 nm sont dans l'ultraviolet.

Sur le trajet de 80 km d'altitude vers le sol, la transmission tombe pratiquement à zéro vers 762 nm pour les deux taux d'humidité. Le dioxygène absorbe donc une partie particulièrement intense du spectre. D'autres bandes rouges restent visibles, mais la brièveté des sylphes (quelques centaines de millisecondes) et les nuages d'orage sous les sources compliquent l'observation au sol.

> [!METHODE]
> À chaque longueur d'onde, multiplier l'intensité émise par le coefficient de transmission pour connaître la part qui parvient au sol. Tenir ensuite compte de la sensibilité de l'œil.

### Q2
> [!INDICATION]
> Commencer par évaluer d à partir de la géographie donnée (le Pic du Midi est au milieu des Pyrénées, qui s'étendent de Perpignan à Biarritz) : quelques degrés de longitude et de latitude vers les Alpes, cela fait quelle distance ?

> [!INDICATION]
> Placer le Pic du Midi et les Alpes sur un cercle de rayon $R_T$. Tracer la tangente au premier point puis la verticale locale au second. Quel triangle rectangle apparaît ?

> [!INDICATION]
> Comparer $h$ aux altitudes des sylphes et du Mont-Blanc.

#### Solution
Le Pic du Midi de Bigorre est au milieu de la chaîne des Pyrénées ; les Alpes françaises en sont à environ 500 km (5 à 6 degrés de longitude, 2 à 3 degrés de latitude) :

$$\boxed{d \approx 5\times10^{5}\ \text{m}\ \text{(de l'ordre de 500 km)}}$$

Sur le schéma en coupe, $C$ est le centre de la Terre, $A$ le Pic du Midi ramené au niveau du sol et $M$ le pied de la verticale des Alpes. L'arc en pointillé représente la surface terrestre.

La tangente en $A$ coupe la demi-droite $[CM)$ en $H$. On a $MH=h$.

```text
A───────────────────H  ligne d'horizon
│    · · ·        ╱
│          ·    ╱  h
│             M
│           ╱
│         ╱
│       ╱
│     ╱
│   ╱
│ ╱
C
```

En notant $\theta=\widehat{ACM}$, la corde vaut $d=2R_T\sin(\theta/2)$. Le triangle $CAH$ est rectangle en $A$, donc $\cos\theta=R_T/(R_T+h)$.

On en déduit $h=R_T(1/\cos\theta-1)$. Comme $d\ll R_T$, on a $\theta\simeq d/R_T$ et $1/\cos\theta-1\simeq\theta^2/2$, d'où

$$h \simeq \frac{d^2}{2R_T}$$

$$h \simeq \frac{(5\times10^{5})^2}{2\times6{,}4\times10^{6}}$$

$$\boxed{h \approx 2\times10^{4}\ \text{m} = 20\ \text{km}}$$

Les sylphes (40 à 80 km) sont au-dessus de $h \approx 20$ km : la Terre ne fait pas obstacle, **on peut voir des sylphes alpins depuis le Pic du Midi sans réfraction**. Le Mont-Blanc (4,8 km) est en dessous : **il n'est pas visible** dans ce modèle (observateur au niveau du sol, sans réfraction).

> [!METHODE]
> Pour $d\ll R_T$, l'altitude minimale visible à la distance $d$ depuis le niveau de la mer vaut approximativement $h_{\min}\simeq d^2/(2R_T)$.

> [!PIEGE]
> Ne pas oublier que l'énoncé demande de négliger l'altitude du Pic du Midi : avec 2877 m d'altitude, le calcul changerait ; ici, l'observateur est ramené au niveau de la mer.

### Q3
> [!INDICATION]
> Calculer d'abord le rapport $I_{761}/I_{\text{vis}}$ pour un éclair classique à partir des deux nombres donnés (836 et 30 LSB).

> [!INDICATION]
> Lire séparément les deux échelles de gris de la figure 4. Pour un même maximum dans le visible, quel signal attend-on sur la caméra filtrée si l'éclair est seul ?

#### Solution
Pour un éclair classique, le rapport vaut 30/836 :

$$\boxed{r_{\text{éclair}} \approx 4\times10^{-2}}$$

Dans la zone délimitée en noir sur la figure 4, le maximum visible est comparable à celui d'un éclair (environ 800 LSB). Sur l'image filtrée, la tache correspondante atteint environ 60 LSB, soit le double des 30 LSB attendus. Le rapport des maxima vaut donc environ $7\times10^{-2}$.

Cet excès de lumière autour de 761 nm correspond à la forte émission du sylphe (figure 2). À cette longueur d'onde, le dioxygène situé au-dessus de l'éclair absorbe une grande partie de son rayonnement. La lumière émise plus haut traverse beaucoup moins de dioxygène avant d'atteindre l'ISS. On détecte ainsi **un sylphe superposé à l'éclair**.

### Q4
> [!INDICATION]
> Sur une sphère centrée sur la Terre, que permet d'affirmer la symétrie de la répartition de masse ? Calculer le flux du champ de gravitation sur cette sphère.

#### Solution
On assimile la Terre à une distribution de masse $M_T$ à symétrie sphérique. On néglige l'effet de sa rotation sur $g_0$ et l'attraction des autres astres. Par symétrie, $\vec G=-G(r)\vec e_r$ avec une norme constante sur la sphère de rayon $r=R_T+h_{iss}$. En notant $G$ la constante de gravitation, le théorème de Gauss donne, avec la normale sortante,

$$\oiint \vec G\cdot d\vec S=-4\pi r^2 G(r)=-4\pi G M_T$$

$$G(r) = \frac{G M_T}{r^2}$$

Avec $g_0 = GM_T/R_T^2$ :

$$\boxed{G_{iss} = g_0\left(1+\frac{h_{iss}}{R_T}\right)^{-2}}$$

> [!METHODE]
> Champ de gravitation d'une distribution sphérique : à l'extérieur, tout se passe comme si toute la masse était au centre.

### Q5
> [!INDICATION]
> Pourquoi la norme de la vitesse est-elle constante sur l'orbite circulaire ? La force de gravitation travaille-t-elle ? Puis projeter le principe fondamental de la dynamique sur la normale.

#### Solution
Dans le référentiel géocentrique supposé galiléen, on modélise l'ISS par un point matériel soumis à la seule attraction terrestre. Sur l'orbite circulaire, la gravitation est radiale donc perpendiculaire à la vitesse : elle ne travaille pas, l'énergie cinétique est constante, **$v_{iss}$ est constante**. Projection du PFD sur la normale :

$$\frac{v_{iss}^2}{R_T+h_{iss}} = G_{iss}$$

$$v_{iss} = \sqrt{\frac{g_0 R_T^2}{R_T+h_{iss}}}$$

Avec les données du sujet, en exprimant les distances en mètres et en convertissant la vitesse en kilomètres par seconde, on obtient

$$\boxed{v_{iss} \approx 8\ \text{km}\cdot\text{s}^{-1}\ \text{(1 chiffre significatif)}}$$

### Q6
> [!INDICATION]
> Quelle distance l'ISS parcourt-elle en un tour ? Éliminer ensuite la vitesse à l'aide de Q5 pour relier la période au rayon de l'orbite.

#### Solution
$$T_{iss} = \frac{2\pi(R_T+h_{iss})}{v_{iss}}$$

En gardant la valeur non arrondie de la vitesse pour ce calcul, on trouve

$$\boxed{T_{iss} \approx 6\times10^{3}\ \text{s}\ \text{(1 chiffre significatif)}}$$

Avec $v^2 = GM_T/a$ et $a = R_T + h_{iss}$ : $T^2 = 4\pi^2 a^3/(GM_T)$, donc $T^2/a^3$ est constant : **troisième loi de Kepler**.

### Q7
> [!INDICATION]
> Estimer le déplacement de l'ISS pendant les quelques centaines de millisecondes du phénomène. Le comparer aux dimensions de la zone de la figure 4 et à celles de la tache.

> [!INDICATION]
> Lire une même longueur en kilomètres et en pixels sur la figure 4. Combien de temps faut-il pour que l'image se déplace d'un pixel ?

#### Solution
La figure 4 montre au moins 20 km dans chaque direction. Pour un sylphe de durée $\Delta t\simeq 0{,}3$ s, le déplacement de la zone visée, estimé par celui de l'ISS, vaut

$$v_{iss}\Delta t\simeq 2\ \mathrm{km}.$$

La tache lumineuse mesure environ 6 km de large. Si elle est initialement proche du centre, elle reste entièrement dans le champ. La traversée de 20 km prend environ 3 s. **Le suivi complet est donc géométriquement possible**, sauf notamment si le phénomène débute en bord de champ.

Les doubles graduations donnent 5 km pour 10 pixels, soit $p\simeq 0{,}5$ km par pixel. L'image se décale de plusieurs pixels pendant l'événement ($v_{iss}\Delta t/p\simeq 5$). Pour comparer les détails d'une image à l'autre, il faut corriger ce déplacement. Pour limiter le flou de mouvement à un pixel par pose, il faut

$$t_{\text{pose}}\lesssim\frac{p}{v_{iss}}\simeq 7\times10^{-2}\ \mathrm{s}.$$

La résolution temporelle dépend aussi de la cadence. À titre d'exemple, 30 images par seconde donneraient 9 images en 0,3 s. L'énoncé ne précise ni la cadence ni le temps de pose.

> [!PIEGE]
> La durée de l'événement fixe le décalage total, le temps de pose fixe le flou sur chaque image et la cadence détermine le nombre de vues. Le disque de Terre visible depuis l'ISS ne donne pas le champ des caméras.

### Q8
> [!INDICATION]
> Écrire la loi de la statique des fluides, y remplacer la masse volumique par la loi des gaz parfaits, et projeter sur la verticale. Quelles sont les deux dépendances en z qui apparaissent ?

#### Solution
$$\overrightarrow{\nabla}P = \rho\,\vec{g}$$

Ici $\rho$ désigne la masse volumique notée $\mu$ dans l'énoncé.

Avec $\vec{g} = -\frac{g_0}{(1+z/R_T)^2}\vec{e_z}$ et $\rho = \frac{PM}{R T_0(1-z/\ell)}$, la projection sur la verticale ascendante donne

$$\boxed{\frac{dP}{dz} = -\frac{P}{H}\,\frac{1}{(1-z/\ell)(1+z/R_T)^2}}$$

$$\boxed{H = \frac{RT_0}{Mg_0}}$$

$$H = \frac{8{,}3\times290}{29\times10^{-3}\times9{,}8}$$

$$\boxed{H \approx 8\ \text{km}\ \text{(1 chiffre significatif)}}$$

### Q9
> [!INDICATION]
> Évaluer $\varepsilon=\ell/R_T$ et identifier le terme dominant de chacun des trois coefficients fournis.

> [!INDICATION]
> Pour intégrer sans perdre de terme, écrire $\beta+\gamma z$ comme la somme d'un multiple de $1+z/R_T$ et d'une constante. Que donne alors la décomposition de $F$ ?

#### Solution
Avec $\varepsilon = \ell/R_T$, l'identification donne :

$$\alpha = \frac{1}{1+\varepsilon(2+\varepsilon)}$$

$$\beta = \alpha\varepsilon(2+\varepsilon)$$

$$\gamma = \frac{\alpha\varepsilon}{R_T}$$

Comme $\varepsilon \approx 8\times10^{-3} \ll 1$ :

$$\boxed{\alpha \approx 1}$$

$$\boxed{\beta \approx 2\varepsilon}$$

$$\boxed{\gamma \approx \varepsilon/R_T}$$

Pour intégrer $dP/P=-F(z)\,dz/H$, on conserve d'abord les coefficients exacts. Comme $\gamma R_T=\alpha\varepsilon$ et $\beta-\gamma R_T=\alpha\varepsilon(1+\varepsilon)$, on a

$$\frac{\beta+\gamma z}{(1+z/R_T)^2}
=\frac{\alpha\varepsilon}{1+z/R_T}
+\frac{\alpha\varepsilon(1+\varepsilon)}{(1+z/R_T)^2}.$$

Les deux premiers termes de $F$ donnent des logarithmes, car $\varepsilon R_T=\ell$. Une primitive de $(1+z/R_T)^{-2}$ est $z/(1+z/R_T)$. Entre 0 et $z$, on obtient donc

$$\begin{aligned}
\ln\frac{P(z)}{P_0}
&=\frac{\alpha\ell}{H}\left[\ln(1-z/\ell)-\ln(1+z/R_T)\right]\\
&\quad-\frac{\alpha\varepsilon(1+\varepsilon)}{H}\frac{z}{1+z/R_T}.
\end{aligned}$$

On retrouve l'équation (1) du sujet,

$$\boxed{P(z)=P_0\left(\frac{1-z/\ell}{1+z/R_T}\right)^\xi
\exp\left[-\frac{z}{\chi(1+z/R_T)}\right]}$$

avec, puisque $\alpha=(1+\varepsilon)^{-2}$,

$$\boxed{\xi=\frac{\ell}{H(1+\ell/R_T)^2}\simeq\frac{\ell}{H}}$$

$$\boxed{\chi=\frac{H(R_T+\ell)}{\ell}\simeq\frac{H R_T}{\ell}}$$

> [!METHODE]
> Pour contrôler l'intégration, vérifier que $P(0)=P_0$ puis dériver $\ln P$. Le terme en $\ln(1+z/R_T)$ est indispensable pour retrouver $-F(z)/H$.

### Q10
> [!INDICATION]
> Comparer $z$ à $R_T$ et à $\chi$ sur tout l'intervalle $0\le z<\ell$. Peut-on faire la même approximation pour $z/\ell$ ?

#### Solution
D'après Q9, $\xi\simeq 6$ et $\chi\simeq 10^3$ km. Pour $0\le z<\ell=50$ km, les deux termes de $\ln(P/P_0)$ où $R_T$ apparaît explicitement sont petits.

En effet, $\xi\ln(1+z/R_T)\le \xi\ell/R_T$ et $z/[\chi(1+z/R_T)]\le\ell/\chi$. Ces deux majorants sont de l'ordre de $5\times10^{-2}$.

Une fois ces deux termes négligés, il reste $\xi\ln(1-z/\ell)$. Remplacer $\xi$ par $\ell/H$ introduit alors un écart $(\ell/H-\xi)\ln(1-z/\ell)$. Cet écart reste petit tant que $z$ ne s'approche pas trop de $\ell$. Dans ces conditions, il vient

$$\boxed{P(z)\simeq P_0(1-z/\ell)^{\ell/H}}.$$

Cela revient à **prendre le champ de pesanteur constant** dans l'équation de Q8, tout en conservant la variation de température. À très basse altitude seulement, on peut en plus utiliser $\ln(1-z/\ell)\simeq-z/\ell$ et retrouver la loi isotherme $P\simeq P_0 e^{-z/H}$.

### Q11
> [!INDICATION]
> Le modèle est « censé » valable jusqu'à 50 km (où T s'annulerait). Quelle hypothèse physique devient fausse bien avant, vers 15–20 km ?

#### Solution
C'est la loi de température $T = T_0(1-z/\ell)$ qui devient fausse : dans la réalité, la tropopause est vers 12–20 km et la température **remonte** ensuite dans la stratosphère (absorption UV par l'ozone). Au-delà d'environ 20 km, le modèle sous-estime donc la température, donc la pression (écart visible sur la figure 5 entre modèle et mesures).

### Q12
> [!INDICATION]
> Relier la pression à l'altitude du sylphe au poids de la colonne d'air qui le surmonte. Utiliser les mesures de la figure 5 et la donnée de Q20 pour comparer les trajets vers le sol et vers l'ISS.

#### Solution
La fraction molaire de dioxygène étant supposée constante, $P_{\mathrm{O}_2}(z)=0{,}2\,P(z)$. En assimilant $g$ à $g_0$, la statique des fluides donne une masse d'air par unité de surface au-dessus de $z$ égale à $P(z)/g_0$. La quantité de dioxygène dans cette colonne est donc proportionnelle à $P(z)$.

**Depuis le sol**, la lumière traverse les couches denses où se trouve presque tout le dioxygène. Sa pression partielle au sol est de $2\times10^4$ Pa. La transmission est pratiquement nulle vers 762 nm (figure 2), mais les autres bandes rouges permettent une observation.

**Depuis l'ISS**, la lumière ne traverse que les couches situées au-dessus du sylphe. La courbe mesurée de la figure 5 donne quelques centaines de pascals à 40 km et de l'ordre du pascal à 80 km pour la pression totale. À 60 km, la donnée $P_3=20$ Pa de Q20 donne $P_{\mathrm{O}_2}=4$ Pa. Il reste donc environ $20/10^5=2\times10^{-4}$ de la colonne totale au-dessus de cette altitude. L'absorption est bien plus faible, ce qui explique l'intérêt du filtre de l'ISS autour de 761 nm.

#### Compléments de cours — Partie I (observation et atmosphère)

**Visibilité et horizon terrestre.** Depuis un observateur au niveau du sol, l'altitude minimale visible à la distance $d$ est $h_{\min}\simeq d^2/(2R_T)$ pour $d\ll R_T$. Dans le modèle sans réfraction et sans relief intermédiaire, la visée limite est tangente à la Terre au point d'observation.

**Satellite circulaire.** Théorème de Gauss + symétrie sphérique : $G(r) = GM/r^2$ à l'extérieur. Orbite circulaire de rayon $a$ : la force est perpendiculaire à la vitesse (pas de travail, norme de la vitesse constante) et $v^2/a = GM/a^2$, d'où $v = \sqrt{GM/a}$ et $T = 2\pi a/v = 2\pi\sqrt{a^3/(GM)}$ : $T^2 \propto a^3$ (Kepler III).

Pour l'ISS, $a = R_T + h_{iss} \approx 6800$ km, $v \approx 8$ km/s et $T \approx 6\times10^3$ s.

**Statique de l'atmosphère.** $\overrightarrow{\nabla}P = \rho\vec{g}$ ; gaz parfait $P = \rho RT/M$. Avec $T = T_0(1-z/\ell)$ et $g(z) = g_0/(1+z/R_T)^2$ : $dP/dz = -(P/H)/[(1-z/\ell)(1+z/R_T)^2]$, $H = RT_0/(Mg_0) \approx 8$ km.

L'intégration donne la loi (1) de Q9. Négliger la variation de pesanteur donne $P(z)\simeq P_0(1-z/\ell)^{\ell/H}$. Pour retrouver la loi barométrique isotherme, il faut aussi pouvoir négliger la variation de température. Le modèle à gradient linéaire cesse d'être valable vers 20 km car la température réelle remonte dans la stratosphère au-dessus de la tropopause.

**Absorption atmosphérique et observation spatiale.** La bande A de l'O2 à 762 nm absorbe fortement sur un trajet de plusieurs dizaines de km d'air ; la colonne d'absorbant au-dessus de 40–60 km est négligeable, d'où l'intérêt d'observer depuis l'espace (caméra filtrée à 761 nm de l'ISS).

## Partie II — Une atmosphère électrique

Cette partie établit la propagation d'une onde électromagnétique dans un plasma d'électrons sans collisions, puis en déduit la fréquence de coupure qui explique les échos radar.

Pour une onde plane progressive transverse, Maxwell-Faraday donne $B=E/v_\phi$. La réponse linéaire du plasma s'écrit $\vec j=\gamma_p\vec E$. La partie réelle de la conductivité fixe la puissance moyenne reçue par unité de volume.

La relation de dispersion se déduit des équations de Maxwell. Le signe de $k^2$ permet alors de distinguer propagation et évanescence.

### Q13
> [!INDICATION]
> Dans un plasma initialement sans courant, comment varient la vitesse d'oscillation et le champ magnétique lorsqu'on réduit l'amplitude de l'onde ? À quel ordre intervient leur produit ?

#### Solution
On étudie la réponse linéaire d'un plasma sans dérive initiale. La vitesse d'oscillation induite et le champ magnétique de l'onde sont tous deux du premier ordre en amplitude. La force magnétique, proportionnelle à leur produit, est donc du second ordre.

On peut vérifier la cohérence de cette approximation pour l'onde progressive. Maxwell-Faraday donne $\vec k\wedge\vec E=\omega\vec B$, donc $B/E=k/\omega$ pour les amplitudes. La dispersion obtenue en Q15 sous cette approximation donne $k/\omega\le 1/c$ dans le domaine de propagation. Ainsi,

$$\frac{|{-e}\vec{v}\wedge\vec{B}|}{|{-e}\vec{E}|} \le \frac{v}{c}$$

et ce rapport est $\ll 1$ puisque les électrons sont non relativistes. La composante magnétique de la force de Lorentz est négligeable.

### Q14
> [!INDICATION]
> Comparer les amplitudes des vitesses d'oscillation des ions et des électrons à champ donné. Utiliser ensuite la densité de charge de chaque espèce pour calculer sa contribution au courant.

> [!INDICATION]
> Quelle partie de la conductivité complexe $\gamma_p$ intervient dans la puissance moyenne transférée ?

#### Solution
On note $-e$ la charge de l'électron, avec $e>0$ comme dans les données numériques. Sous l'action du champ électrique, une espèce de charge $q$ et de masse $m$ vérifie $i\omega m\vec v=q\vec E$ en régime harmonique. L'amplitude de sa vitesse est donc proportionnelle à $|q|/m$.

On considère des ions de charge $+e$ et de densité $n_i$. Les amplitudes des densités de courant sont $j_i=n_i e v_i$ et $j_e=ne v_e$. On en déduit

$$\frac{j_i}{j_e}=\frac{n_i}{n}\frac{m_e}{m_i}.$$

Le champ transverse ne dépend spatialement que de $z$, donc sa divergence est nulle. D'après Maxwell-Gauss, le plasma est localement neutre. Avec une seule espèce d'ions, on a donc $n_i=n$ et $j_i/j_e=m_e/m_i\ll 1$. Par exemple, pour $\mathrm{N}_2^+$ de masse voisine de $28m_p$, ce rapport vaut environ $2\times10^{-5}$. On néglige donc le courant ionique.

Pour les électrons, $i\omega m_e\vec v=-e\vec E$, d'où $\vec v=\frac{ie}{m_e\omega}\vec E$. Avec $\vec j=-ne\vec v$, on obtient

$$\vec j=-\frac{i n e^2}{m_e\omega}\vec E$$

$$\boxed{\vec j=\gamma_p\vec E}$$

$$\boxed{\gamma_p=-\frac{i n e^2}{m_e\omega}}$$

$\gamma_p$ est purement imaginaire. Pour les champs réels, $\langle\vec{j}\cdot\vec{E}\rangle = \frac{1}{2}\mathrm{Re}(\gamma_p)|E_0|^2 = 0$. Sans collisions, **aucune puissance moyenne n'est transférée** à l'électron (pas d'effet Joule) : l'énergie oscille entre le champ et les électrons.

> [!PIEGE]
> Dans ce modèle, le champ fournit de l'énergie aux électrons pendant une partie du cycle et la récupère ensuite. Seule la moyenne du transfert sur une période est nulle.

### Q15
> [!INDICATION]
> Prendre le rotationnel de Maxwell-Faraday. Utiliser Maxwell-Ampère, l'identité du formulaire et la relation entre courant et champ. Établir d'abord une équation ne contenant que le champ électrique.

#### Solution
En prenant le rotationnel de Maxwell-Faraday et en y reportant Maxwell-Ampère, on trouve

$$\overrightarrow{\mathrm{rot}}\,\overrightarrow{\mathrm{rot}}\,\vec{E} = -\mu_0\frac{\partial\vec{j}}{\partial t} - \mu_0\varepsilon_0\frac{\partial^2\vec{E}}{\partial t^2}$$

Ici $\operatorname{div}\vec E=0$ car le champ transverse ne dépend spatialement que de $z$. Le double rotationnel vaut donc $-\Delta\vec E$ d'après le formulaire. De plus, Q14 donne $\partial\vec j/\partial t=(ne^2/m_e)\vec E$. Avec $\mu_0\varepsilon_0=1/c^2$, l'équation de propagation est

$$\boxed{\Delta\vec E-\frac{1}{c^2}\frac{\partial^2\vec E}{\partial t^2}
-\frac{\mu_0ne^2}{m_e}\vec E=\vec 0}.$$

Pour l'onde en $e^{i(\omega t-kz)}$, on remplace $\Delta$ par $-k^2$ et $\partial^2/\partial t^2$ par $-\omega^2$. On obtient

$$k^2=\mu_0\varepsilon_0\omega^2-\frac{\mu_0ne^2}{m_e}$$

$$\boxed{k^2 = \frac{\omega^2-\omega_p^2}{c^2}}$$

$$\boxed{\omega_p^2 = \frac{ne^2}{\varepsilon_0 m_e}}$$

Relation de dispersion : $\omega^2 = \omega_p^2 + c^2k^2$.

### Q16
> [!INDICATION]
> Distinguer les trois signes possibles de $k^2$. Pour une onde qui pénètre dans le plasma vers les $z$ croissants, quel signe de la partie imaginaire de $k$ fait décroître l'amplitude avec la convention du sujet ?

#### Solution
D'après Q15, une onde progressive exige $k^2>0$, soit $\omega>\omega_p$. Au seuil, $k=0$ et la phase ne dépend plus de $z$. La fréquence de coupure est donc

$$f_p = \frac{1}{2\pi}\sqrt{\frac{ne^2}{\varepsilon_0 m_e}}$$

Pour $0<f<f_p$, $k^2<0$. Dans un plasma occupant $z>0$, la solution bornée correspond à $k=-i\kappa$ avec $\kappa=\sqrt{\omega_p^2-\omega^2}/c>0$. En effet,

$$e^{i(\omega t-kz)}=e^{i\omega t}e^{-\kappa z}.$$

L'onde est évanescente. D'après Maxwell-Faraday, les champs électrique et magnétique sont en quadrature. Le flux d'énergie moyen est donc nul dans le plasma, d'où une réflexion totale pour un demi-espace sans pertes à incidence normale.

Application numérique pour $n=10^{11}\ \mathrm{m}^{-3}$

$$\omega_p^2 = \frac{10^{11}\times(1{,}6\times10^{-19})^2}{8{,}9\times10^{-12}\times9{,}1\times10^{-31}}$$

d'où, après division de la pulsation par $2\pi$,

$$\boxed{f_p \approx 3\times10^{6}\ \text{Hz} = 3\ \text{MHz}}$$

### Q17
> [!INDICATION]
> Déterminer la densité critique pour la fréquence de 2,2 MHz. Sur la carte, repérer le fond persistant et les signaux transitoires. Comparer leurs distances aux altitudes de la figure 1.

#### Solution
$n_c$ telle que $f_p(n_c) = 2{,}2$ MHz :

$$n_c = \frac{\varepsilon_0 m_e(2\pi f)^2}{e^2}$$

$$\boxed{n_c \approx 6\times10^{10}\ \text{m}^{-3}}$$

À 2,2 MHz, une zone suffisamment étendue où $n\sim 10^{11}\ \mathrm{m}^{-3}$ peut donc renvoyer l'onde vers le sol. On distingue deux types d'échos sur la figure 6.

- Une bande intense et persistante vers 95 à 110 km correspond à la réflexion sur l'ionosphère.
- Des échos beaucoup plus brefs descendent jusqu'à 50 km, notamment aux abscisses 85–87 s, 100 s et 103 s. Certains dépassent 800 unités d'amplitude. Entre 50 et 80 km, ces échos sont compatibles avec l'ionisation transitoire due à des sylphes. Le radar permet ainsi de la détecter depuis le sol.

La légende code l'amplitude des échos. Elle ne permet pas de déduire le volume ionisé. Le libellé de l'axe horizontal pose aussi problème. Pour une distance $D=100$ km, le temps d'aller-retour à la vitesse $c$ est $2D/c\simeq 7\times10^{-4}$ s. On interprète donc les abscisses en secondes comme des instants d'enregistrement successifs.

> [!METHODE]
> À fréquence fixée, la condition de coupure donne une densité seuil. Pour associer un écho à un sylphe, il faut aussi confronter sa durée et sa localisation à celles du phénomène recherché.

#### Compléments de cours — Partie II (onde dans un plasma)

**Force de Lorentz dans une onde.** Pour une onde plane progressive transverse, $B = E/v_\phi$ avec $v_\phi \ge c$ dans un plasma (dispersion ci-dessous), donc $vB/E \le v/c \ll 1$ pour des électrons non relativistes : on oublie la partie magnétique.

**Conductivité d'un plasma sans collisions.** Principe fondamental de la dynamique appliqué à l'électron : $m_e\,d\vec{v}/dt = -e\vec{E}$, soit $\vec{v} = \frac{ie}{m_e\omega}\vec{E}$ en complexe ; $\vec{j} = -ne\vec{v}$ donne $\gamma_p = -ine^2/(m_e\omega)$, imaginaire pur. Puissance moyenne $\frac{1}{2}\mathrm{Re}(\gamma_p)|E|^2 = 0$ : pas de dissipation sans chocs (le champ accélère puis ralentit l'électron sur une période).

**Relation de dispersion.** Maxwell-Ampère + Maxwell-Faraday + $\vec{j} = \gamma_p\vec{E}$ : $k^2 = \mu_0\varepsilon_0\omega^2 - \mu_0 ne^2/m_e$, soit $\omega^2 = \omega_p^2 + c^2k^2$ avec la **pulsation plasma** $\omega_p = \sqrt{ne^2/(\varepsilon_0 m_e)}$.

Dans le domaine de propagation, $v_\phi = \omega/k \ge c$. Si $\omega < \omega_p$, k est imaginaire, l'onde est évanescente et réfléchie. La fréquence de coupure $f_p=\omega_p/(2\pi)$ vaut environ 3 MHz pour $n=10^{11}\ \mathrm{m}^{-3}$. Une région de cette densité peut ainsi réfléchir les ondes du radar à 2,2 MHz.

## Partie III — Formation avalancheuse de courant

Dernière partie : modèle statistique des chocs (Q18–Q20), bilan énergétique de l'ionisation par le champ local (Q21), rôle des électrons cosmiques relativistes (Q22–Q23), et croissance de la cascade jusqu'à la densité des sylphes (Q24).

**Rappels de cours** — Dans une tranche mince, la probabilité de choc s'obtient en divisant la section efficace totale par la section du faisceau. Pour tester la validité de la mécanique classique, on peut confronter la vitesse déduite de l'énergie cinétique à la célérité de la lumière.

### Q18
> [!INDICATION]
> Entre $x$ et $x+dx$, quelle section efficace totale présentent les molécules de la tranche de section $\Sigma$ et d'épaisseur $dx$ ? Pour déterminer le nombre de premiers chocs, à quel effectif appliquer la probabilité de choc ?

#### Solution
Section efficace totale des molécules de la tranche : $n_{mo}S_{eff}\,\Sigma\,dx$ ; probabilité de choc : $n_{mo}S_{eff}\,dx$. Donc :

$$dN = -N(x)\,n_{mo}S_{eff}\,dx$$

En divisant par $dx$, on obtient $N'(x)=-n_{mo}S_{eff}N(x)$. Comme $N(0)=N_0$, la solution est

$$\boxed{N(x) = N_0 e^{-n_{mo}S_{eff}x}}$$

> [!METHODE]
> La probabilité qu'un électron atteigne $x$ sans choc est la fraction $N(x)/N_0$. C'est donc l'effectif encore en vol à l'entrée de la tranche qui intervient dans le bilan.

### Q19
> [!INDICATION]
> Combien d'électrons subissent leur premier choc dans la tranche entre $x$ et $x+dx$ ? Pondérer chaque distance par cet effectif puis intégrer par parties.

#### Solution
Sur les $N_0$ électrons, $-dN$ subissent leur premier choc entre $x$ et $x+dx$. Pour calculer la distance moyenne parcourue, on somme les distances pondérées par ces effectifs puis on divise par $N_0$. Avec $a=n_{mo}S_{eff}$ et le résultat de Q18,

$$\begin{aligned}
\ell_{pm}=\langle x\rangle
&=-\frac{1}{N_0}\int_0^\infty x\,N'(x)\,dx\\
&=\int_0^\infty x\,a\,e^{-ax}\,dx\\
&=\left[-x e^{-ax}\right]_0^\infty+\int_0^\infty e^{-ax}\,dx.
\end{aligned}$$

Le terme de bord est nul car $a>0$. L'intégrale restante vaut $1/a$, d'où

$$\boxed{\ell_{pm} = \frac{1}{n_{mo}S_{eff}}}$$

### Q20
> [!INDICATION]
> Comparer $S_{eff}$ à l'aire projetée d'une molécule de diazote. Utiliser ensuite la loi des gaz parfaits pour déterminer le nombre de molécules par unité de volume à 60 km.

#### Solution
Une molécule de diazote a une taille caractéristique $d$ de l'ordre de $10^{-10}$ m. Sa surface projetée est donc de l'ordre de $d^2\sim 10^{-20}\ \mathrm{m}^2$, ce qui rend plausible l'ordre de grandeur de $S_{eff}$. Ce raisonnement géométrique estime une échelle de surface. La valeur précise de la section efficace est donnée par le sujet.

À 60 km, la loi des gaz parfaits donne

$$n_{mo} = \frac{P_3}{k_B T_3}$$

$$n_{mo} = \frac{20}{1{,}4\times10^{-23}\times260}$$

avec $n_{mo} \approx 5\times10^{21}$ m⁻³, puis :

$$\ell_{pm}=\frac{1}{n_{mo}S_{eff}}=\frac{k_B T_3}{P_3 S_{eff}}$$

$$\boxed{\ell_{pm} \approx 2\times10^{-2}\ \text{m} = 2\ \text{cm}}$$

### Q21
> [!INDICATION]
> Calculer le travail de la force électrique sur un trajet typique et le comparer à l'énergie d'ionisation. Comment Q18 permet-elle d'estimer la fréquence des trajets exceptionnellement longs ?

#### Solution
À partir du repos, l'électron se déplace dans le sens de la force électrique, opposé au champ. Sur une distance égale au libre parcours moyen, le travail de cette force vaut

$$W = eE\ell_{pm}$$

$$W \approx 2\ \text{eV}$$

Ce gain est très inférieur à l'énergie d'ionisation $\mathcal E_i=16$ eV. Pour atteindre le seuil dès le premier choc, il faut parcourir sans collision au moins la distance

$$d_i=\frac{\mathcal E_i}{eE}=\frac{16\ \mathrm{V}}{100\ \mathrm{V}\cdot\mathrm{m}^{-1}}\simeq 9\,\ell_{pm}.$$

D'après Q18, la fraction d'électrons qui parcourent au moins cette distance sans choc est $N(d_i)/N_0=\exp(-d_i/\ell_{pm})$, de l'ordre de $10^{-4}$ avec les données de Q20. **L'ionisation au premier choc est donc très improbable, mais possible.** Le libre parcours moyen ne fixe aucune distance maximale.

> [!PIEGE]
> Atteindre le seuil énergétique est une condition nécessaire à l'ionisation. Un choc n'est pas forcément ionisant et l'énoncé ne dit pas que chaque collision ramène l'électron au repos.

### Q22
> [!INDICATION]
> Supposer provisoirement l'électron non relativiste. Après conversion de son énergie en joules, quelle vitesse prévoit alors la mécanique classique ? Cette valeur est-elle compatible avec l'hypothèse de départ ?

#### Solution
Si l'électron était non relativiste, son énergie cinétique serait $E_c=m_ev^2/2$. Pour $E_c=1\ \mathrm{MeV}=1{,}6\times10^{-13}\ \mathrm{J}$, cette hypothèse donnerait

$$v_{\text{classique}}=\sqrt{\frac{2E_c}{m_e}}\simeq 6\times10^8\ \mathrm{m}\cdot\mathrm{s}^{-1}\simeq 2c.$$

Cette valeur contredit l'hypothèse $v\ll c$. **Un électron cosmique de 1 MeV est nécessairement relativiste.**

### Q23
> [!INDICATION]
> Après un choc ionisant, que deviennent l'électron incident et l'électron arraché à la molécule ? À quelle condition peuvent-ils entretenir la cascade ?

#### Solution
L'électron primaire, très énergétique, peut ioniser par choc une molécule de diazote. Il cède une partie de son énergie et libère un électron secondaire. Si les deux électrons disposent à leur tour d'assez d'énergie, ils peuvent provoquer de nouvelles ionisations. Le nombre d'électrons mobiles augmente alors rapidement et leur déplacement sous l'effet du champ crée un courant.

Dans le modèle idéal où chaque électron provoque une ionisation à chaque étape, l'effectif double à chaque génération. Cette **cascade avalancheuse** se poursuit tant que les électrons conservent ou acquièrent assez d'énergie.

### Q24
> [!INDICATION]
> Distinguer l'effectif cumulé d'électrons du nombre d'étapes. Comment évoluent avec le nombre d'étapes cet effectif et le volume occupé ?

> [!INDICATION]
> Garder le libre parcours moyen de Q20 arrondi à un chiffre significatif. Quel facteur apparaît lorsqu'on le porte au cube ? S'en servir pour retrouver l'exposant de la figure 7.

#### Solution
À partir d'un électron, le doublement de l'effectif donne $2^{\mathcal N}$ électrons après $\mathcal N$ étapes. En assimilant le volume occupé à un cube de côté $\mathcal N\ell_{pm}$, on obtient

$$n=\frac{2^{\mathcal N}}{(\mathcal N\ell_{pm})^3}.$$

On prend $\ell_{pm}=2\times10^{-2}$ m, la valeur arrondie de Q20. Son cube vaut $8\times10^{-6}\ \mathrm{m}^3$. Pour $n=10^{11}\ \mathrm{m}^{-3}$, l'équation à résoudre est donc

$$2^{\mathcal N}=8\times10^5\,\mathcal N^3.$$

En divisant par $8=2^3$ puis en multipliant par $10^{-9}$, on retrouve exactement les deux fonctions de la figure 7,

$$\underbrace{10^{-9}\,2^{\mathcal N-3}}_{f_1(\mathcal N)}
=\underbrace{10^{-4}\,\mathcal N^3}_{f_2(\mathcal N)}.$$

Entre 32 et 36, chaque petite division vaut 0,8. L'intersection se lit aux trois quarts de cet intervalle, vers 35. Pour déterminer le premier entier qui atteint le seuil, on compare les deux membres sans arrondir,

$$\begin{aligned}
2^{31}&=2\,147\,483\,648<10^5\times 34^3,\\
2^{32}&=4\,294\,967\,296>10^5\times 35^3=4\,287\,500\,000.
\end{aligned}$$

Le rapport $f_1/f_2$ croît à partir de la quatrième étape, car il est alors multiplié à chaque étape par $2(\mathcal N/(\mathcal N+1))^3>1$. Les trois premières étapes sont très en dessous du seuil. Dans ce modèle, on trouve donc

$$\boxed{\mathcal N=35\ \text{étapes}}$$

pour une longueur caractéristique $\mathcal N\ell_{pm}\simeq 0{,}7$ m.

> [!PIEGE]
> L'indication « de l'ordre du centimètre » permet de conserver les 2 cm de Q20. Remplacer cette longueur par 1 cm diviserait le volume par huit et conduirait à une autre intersection. Le nombre entier d'étapes se lit sur l'axe horizontal.

#### Compléments de cours — Partie III (chocs et avalanche)

**Statistique des collisions.** Sur une tranche d'épaisseur dx, la probabilité de choc vaut $n_{mo}S_{eff}\,dx$ (section efficace totale sur section totale). Le nombre de particules n'ayant pas encore subi de choc suit $N(x) = N_0 e^{-n_{mo}S_{eff}x}$ (loi exponentielle), et le libre parcours moyen vaut $\ell_{pm} = \langle x\rangle = 1/(n_{mo}S_{eff})$.

**Ordres de grandeur.** $S_{eff} \sim 10^{-20}$ m² pour un électron sur $\mathrm{N}_2$ ; à 60 km ($P = 20$ Pa, $T = 260$ K), $n_{mo} = P/(k_BT) \approx 5\times10^{21}$ m⁻³, d'où $\ell_{pm} \approx 2$ cm.

**Ionisation par le champ local.** Sur un libre parcours moyen, le travail de la force électrique est $eE\ell_{pm}\simeq 2$ eV, très inférieur au seuil de 16 eV. Un électron primaire cosmique de 1 MeV dispose, lui, d'une énergie très supérieure à ce seuil. La mécanique classique lui attribuerait une vitesse supérieure à $c$, ce qui exclut son emploi.

**Avalanche.** Si chaque électron produit un nouvel électron par étape, l'effectif atteint $2^{\mathcal N}$ après $\mathcal N$ étapes. Dans un cube de côté $\mathcal N\ell_{pm}$, la densité moyenne est $2^{\mathcal N}/(\mathcal N\ell_{pm})^3$. Avec un libre parcours de 2 cm, la figure 7 conduit à 35 étapes, sur une longueur d'environ 70 cm.

Ce modèle décrit la multiplication des électrons sans en faire le bilan énergétique. L'énergie du seul électron primaire permettrait au plus $10^6/16\simeq 6\times10^4$ ionisations, bien moins que l'effectif visé. Une avalanche de cette ampleur suppose donc un apport d'énergie supplémentaire.

## Bilan

**Méthodes à retenir** :

- Visibilité depuis le sol : altitude minimale visible à la distance $d$, $h \approx d^2/(2R_T)$ (Q2) — comparer aux altitudes du phénomène (40–80 km pour les sylphes, 4,8 km pour le Mont-Blanc) ;
- Orbite circulaire : Gauss + symétrie sphérique ($G(r) = GM/r^2$), norme de la vitesse constante (la gravitation ne travaille pas), $v = \sqrt{g_0R_T^2/(R_T+h)} \approx 8$ km/s, $T \approx 6\times10^{3}$ s, et Kepler III $T^2/a^3 = 4\pi^2/(GM_T)$ (Q4–Q6) ;
- Atmosphère (Q8–Q11). La statique des fluides et la loi des gaz parfaits donnent $dP/dz=-(P/H)F(z)$ avec $H=RT_0/(Mg_0)\simeq 8$ km. À pesanteur constante, $P(z)\simeq P_0(1-z/\ell)^{\ell/H}$. Le profil de température linéaire devient inadapté vers 20 km.
- Observation (Q1, Q3, Q7, Q12). L'absorption du dioxygène vers 762 nm est beaucoup plus faible au-dessus du sylphe. Pour analyser l'enregistrement depuis l'ISS, confronter son déplacement aux dimensions du champ et à l'échelle d'un pixel.
- Onde dans un plasma sans collisions : $F_m/F_e \le v/c \ll 1$, $\gamma_p = -ine^2/(m_e\omega)$ imaginaire pur (pas de puissance moyenne transférée), $k^2 = (\omega^2-\omega_p^2)/c^2$, coupure $f_p = \omega_p/(2\pi) \approx 3$ MHz pour $n = 10^{11}$ m⁻³ ; l'onde radar à 2,2 MHz peut être réfléchie pour $n \ge 6\times10^{10}$ m⁻³ → détection des sylphes (Q13–Q17) ;
- Chocs et avalanche (Q18–Q24). La décroissance $N(x)=N_0e^{-n_{mo}S_{eff}x}$ donne $\ell_{pm}=1/(n_{mo}S_{eff})\simeq 2$ cm à 60 km. Sur ce trajet, le gain de 2 eV est insuffisant pour ioniser le diazote. Un électron de 1 MeV est relativiste. Avec un doublement à chaque étape, la densité de $10^{11}\ \mathrm{m}^{-3}$ est atteinte en 35 étapes dans le modèle retenu.

**Pré-requis à revoir** : théorème de Gauss et gravitation, lois de Kepler, statique des fluides et gaz parfait, équations de Maxwell dans un milieu conducteur, intégration par parties, travail d'une force et énergie cinétique classique.

**Questions classiques transposables à d'autres sujets** : Q2 (horizon terrestre), Q5–Q6 (satellite, Kepler), Q8–Q10 (barométrie avec gradients), Q15–Q16 (dispersion plasma, coupure, sonde ionosphérique), Q18–Q19 (libre parcours moyen), Q21 (seuil d'ionisation), Q24 (croissance exponentielle et résolution graphique).

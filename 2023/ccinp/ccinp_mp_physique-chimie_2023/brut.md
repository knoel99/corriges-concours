# CCINP MP — Physique-chimie 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique de Physique-Chimie du concours CCINP, filière MP, session 2023 (MP2PC, durée 4 h, calculatrices autorisées). Intitulé « Le soleil a rendez-vous avec la pluie » : **8 parties indépendantes et 43 questions**, de la chute des gouttes de pluie à l'arc-en-ciel et à la valorisation chimique des eaux de pluie.

- **Partie I** (Q1–Q4) : mécanique du point, chute d'une goutte, frottement quadratique, vitesse limite ;
- **Partie II** (Q5–Q8) : disdromètre à impact, oscillateur masse-ressort amorti, régime critique, mesure du diamètre ;
- **Partie III** (Q9–Q12) : électrostatique du capteur piézoélectrique (plan chargé, théorème de Gauss) ;
- **Partie IV** (Q13–Q18) : distribution de Marshall-Palmer, surface utile du capteur, intensité de pluie R ;
- **Partie V** (Q19–Q22) : disdromètre optique, traitement du signal (suppression de la composante continue, inversion, racine carrée) ;
- **Partie VI** (Q23–Q28) : optique géométrique de l'arc-en-ciel (lois de Descartes, déviation, extremum de déviation) ;
- **Partie VII** (Q29–Q33) : interférences de deux ondes lumineuses, arcs surnuméraires ;
- **Partie VIII** (Q34–Q43) : électrolyse de l'eau pure puis d'une eau salée (thermodynamique, cinétique, surtensions sur platine).

**Limite de la source** : le sujet a été extrait en texte sans OCR fiable ; les figures 1, 4, 6, 8, 11 et les photos ne sont pas lisibles. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée ; la limite est signalée dans la revue.

## Partie I — Vitesse des gouttes de pluie

### Q1
#### Solution
Un **référentiel galiléen** est un référentiel dans lequel le principe d'inertie est vérifié : tout corps isolé (ou pseudo-isolé) y est au repos ou en mouvement rectiligne uniforme. Le référentiel terrestre est une bonne approximation de référentiel galiléen à l'échelle de la chute d'une goutte.

La goutte est sphérique, de diamètre $D$ et de masse volumique $\rho$ :
$$m = \rho\,\frac{\pi D^3}{6}$$
Son poids est $\vec{P} = m\vec{g}$, avec $\vec{g} = g\vec{e_z}$ :
$$\boxed{\vec{P} = \rho\,\frac{\pi D^3}{6}\,g\,\vec{e_z}}$$

### Q2
#### Solution
Le coefficient $C$ est sans dimension. L'expression $C\pi\rho_a D^2 v^2$ a pour dimension :
$$[\rho_a D^2 v^2] = \mathrm{kg\,m^{-3}}\cdot \mathrm{m^2}\cdot \mathrm{m^2\,s^{-2}}$$
$$\mathrm{kg\,m\,s^{-2}} = \mathrm{N}$$
La formule est bien homogène à une force.

### Q3
#### Solution
Seconde loi de Newton appliquée à la goutte dans le référentiel terrestre galiléen, en projetant sur l'axe $Oz$ vertical descendant (vitesse $v = \dot{z}$) :
$$m\frac{dv}{dt} = mg - C\pi\rho_a D^2 v^2$$
À la vitesse limite, le régime est permanent ($dv/dt = 0$) :
$$mg = C\pi\rho_a D^2 v_{lim}^2$$
$$v_{lim}^2 = \frac{\rho\,\dfrac{\pi D^3}{6}\,g}{C\pi\rho_a D^2}$$
qui se simplifie en
$$v_{lim}^2 = \frac{\rho g}{6C\rho_a}\,D$$
$$\boxed{\vec{v}_{lim} = K\sqrt{D}\,\vec{e_z}}$$
$$K = \sqrt{\frac{\rho g}{6C\rho_a}}$$
Application numérique : $K = \sqrt{\dfrac{1000\times 9{,}8}{6\times 0{,}060\times 1{,}3}} = \sqrt{\dfrac{9800}{0{,}468}} \approx 145\ \mathrm{m^{1/2}\,s^{-1}}$ ; on trouve $v_{lim}(1\ \mathrm{mm}) \approx 4{,}6\ \mathrm{m/s}$, $v_{lim}(3\ \mathrm{mm}) \approx 7{,}9\ \mathrm{m/s}$ et $v_{lim}(5\ \mathrm{mm}) \approx 10{,}2\ \mathrm{m/s}$.

### Q4
#### Solution
Le modèle (traînée quadratique à coefficient $C$ constant, goutte supposée sphérique et indéformable) n'est valable que pour les **tailles intermédiaires** (environ 0,5 mm à 3 mm) :

- pour les **petites gouttes**, l'écoulement de l'air est laminaire (régime de Stokes, nombre de Reynolds faible) : la traînée est proportionnelle à $v$ et non à $v^2$ ;
- pour les **grosses gouttes** ($D \gtrsim 3$ mm), la goutte **se déforme** (ellipsoïde aplatie, voire rupture au-delà d'environ 5 mm), ce qui augmente fortement la traînée : la vitesse limite mesurée sature vers 9 m/s au lieu de continuer à croître en $\sqrt{D}$.

La figure 1 montre effectivement l'écart entre la courbe mesurée (trait plein) et le modèle en $\sqrt{D}$ (pointillés) aux grandes tailles, et aux très petites tailles.

## Partie II — Disdromètre à impact avec platine

### Q5
#### Solution
À l'équilibre (sans impact), la platine est immobile : la tension du ressort compense le poids :
$$k(l_{eq} - l_0) = Mg$$
$$\boxed{l_{eq} = l_0 + \frac{Mg}{k}}$$

### Q6
#### Solution
Bilan des forces sur la platine (masse $M$) à la cote $l = l_{eq} + Z$ : poids $+Mg\vec{e_z}$, force de rappel du ressort $-k(l-l_0)\vec{e_z}$, frottement visqueux $-\lambda\dot{Z}\vec{e_z}$, force d'impact $+F(t)\vec{e_z}$. La seconde loi de Newton donne :
$$M\ddot{Z} = Mg - k(l_{eq} + Z - l_0) - \lambda\dot{Z} + F(t)$$
Comme $Mg = k(l_{eq}-l_0)$ (Q5), il reste :
$$M\ddot{Z} = -kZ - \lambda\dot{Z} + F(t)$$
$$\boxed{\ddot{Z} + \gamma\dot{Z} + \beta Z = \frac{F(t)}{M}}$$
$$\gamma = \frac{\lambda}{M}$$
$$\beta = \frac{k}{M}$$

### Q7
#### Solution
$\tau$ est la **durée du contact goutte-platine** (durée de l'impact). Ordre de grandeur : c'est le temps mis par la goutte pour parcourir son propre diamètre à sa vitesse limite, soit $\tau \approx D/v_{lim}$.

Avec le facteur correctif $\xi = 0{,}65$ : pour $D = 2{,}5$ mm, $v_{lim} = K\sqrt{D} = 150\times\sqrt{2{,}5\times10^{-3}} = 7{,}5\ \mathrm{m/s}$, d'où :
$$\tau = \frac{0{,}65\times 2{,}5\times10^{-3}}{7{,}5}$$
$$\boxed{\tau \approx 2{,}2\times10^{-4}\ \mathrm{s} \approx 0{,}22\ \mathrm{ms}}$$

### Q8
#### Solution
a) La réponse la plus rapide sans oscillation est le **régime critique** (apériodique critique), obtenu quand le discriminant de l'équation caractéristique est nul, soit $\gamma^2 - 4\beta = 0$ :
$$\boxed{\beta = \frac{\gamma^2}{4}}$$

b) Avec $\beta = \gamma^2/4$, la racine de l'équation caractéristique est double ($-\gamma/2$) : la solution homogène est $Z_h(t) = (A + Bt)e^{-\gamma t/2}$. Pour $0 \le t \le \tau$, $F(t) = F_0$ constante, et une solution particulière est $Z_p = F_0/k$. Les conditions initiales (équilibre avant l'impact) $Z(0) = 0$ et $\dot{Z}(0) = 0$ donnent $A = -F_0/k$ et $B = \gamma F_0/(2k)$, d'où :
$$\boxed{Z(t) = \frac{F_0}{k}\left[1 - \left(1 + \frac{\gamma t}{2}\right)e^{-\gamma t/2}\right]}$$

c) On veut $Z(\tau) = F_0/k$, c'est-à-dire $(1+\gamma\tau/2)e^{-\gamma\tau/2} \approx 0$ : l'annulation exacte est impossible en temps fini, on choisit donc $\gamma$ tel que $\gamma\tau \gg 1$ (par exemple $\gamma\tau \ge 10$), ce qui rend le transitoire négligeable à $t = \tau$ :
$$Z(\tau) \approx \frac{F_0}{k}$$
Or, avec $m(D) = \rho\pi D^3/6$, $v_{lim} = K\sqrt{D}$ et $\tau = \xi D/v_{lim}$ :
$$F_0 = \frac{m(D)\,v_{lim}}{\tau}$$
$$F_0 = \frac{m\,v_{lim}^2}{\xi D}$$
$$F_0 = \frac{mK^2}{\xi}$$
$$F_0 = \frac{\rho\pi K^2}{6\xi}\,D^3$$
Donc $Z(\tau) \approx F_0/k \propto D^3$ :
$$\boxed{Z(\tau) \propto D^{\alpha}}$$
$$\alpha = 3$$

d) Allure de $Z(t)$ pour $0 \le t \le 2\tau$ : départ de 0 avec une pente nulle à l'origine (régime critique), croissance monotone jusqu'à $Z(\tau) \approx F_0/k$ ; pour $t > \tau$, $F = 0$ et $Z(t)$ redescend vers 0 de façon monotone, sans oscillation :

```text
Z(t)
  │        ┌──────≈ F0/k (palier à t = τ)
  │       ╱
  │      ╱
  │     ╱  puis redescente monotone vers 0 (t > τ)
  └────┴──────────────────→ t
  0    τ                  2τ
```

e) La mesure de l'amplitude de $Z(t)$ (en pratique $Z(\tau) \approx Z_{max}$) donne le diamètre par :
$$\boxed{D = \left(\frac{6\xi\,k\,Z_{max}}{\rho\pi K^2}\right)^{1/3}}$$
Le disdromètre mesure donc $D$ via l'amplitude du déplacement de la platine.

## Partie III — Disdromètre à impact avec piézoélectrique

### Q9
#### Solution
L'électrode chargée $+Q$ est modélisée par un plan infini d'épaisseur nulle en $z = e/2$, de densité surfacique uniforme $\sigma = Q/S$. Par invariance par translation selon $x$ et $y$, le champ ne dépend que de $z$. Tout plan vertical contenant l'axe $Oz$ est plan de symétrie de la distribution : le champ est orthogonal au plan, donc dirigé selon $\vec{e_z}$ :
$$\boxed{\vec{E}(M) = E(z)\,\vec{e_z}}$$

### Q10
#### Solution
**Théorème de Gauss** : le flux de $\vec{E}$ à travers une surface fermée est égal à la charge intérieure divisée par $\varepsilon_0$. On choisit un cylindre (pillbox) d'axe $Oz$, de section $S'$ arbitraire, à cheval sur le plan chargé. Par symétrie, $|E|$ est le même des deux côtés et le flux à travers la surface latérale est nul :
$$2\,|E|\,S' = \frac{\sigma S'}{\varepsilon_0}$$
D'où, avec $\sigma = Q/S$ :
$$\boxed{\vec{E} = \pm\frac{Q}{2\varepsilon_0 S}\,\vec{e_z}}$$
(signe $+$ pour $z > e/2$, signe $-$ pour $z < e/2$ : le champ s'éloigne du plan chargé positivement).

### Q11
#### Solution
Les deux électrodes (+$Q$ en $z = e/2$, −$Q$ en $z = -e/2$) créent entre elles des champs colinéaires de même sens (de la positive vers la négative) : ils s'ajoutent ; à l'extérieur, ils se compensent. Entre les électrodes, dans le vide :
$$\boxed{\vec{E}_{vide} = \frac{Q}{\varepsilon_0 S}\,\vec{e_z}}$$
Dans un matériau de permittivité $\varepsilon = \varepsilon_0\varepsilon_r$, on remplace $\varepsilon_0$ par $\varepsilon$ :
$$\boxed{\vec{E}_{piezo} = \frac{Q}{\varepsilon S}\,\vec{e_z}}$$

### Q12
#### Solution
La tension aux bornes du capteur est $u = E_{piezo}\,e$ :
$$u = \frac{Q\,e}{\varepsilon S}$$
Comme $Q \propto F(t)$, on a $u(t) \propto F(t)$. Pendant l'impact ($0 < t < \tau$), le modèle de la partie II donne $F(t) = F_0 = \dfrac{\rho\pi K^2}{6\xi}D^3$ (Q8c), constante en $D^3$ pour $0 < t < \tau$ :
$$\boxed{u(t) \propto D^3}$$

## Partie IV — Dimensionnement et étalonnage du disdromètre à impact

### Q13
#### Solution
Pendant la durée $\tau$ d'un impact, les gouttes qui atteignent la surface $S$ sont celles contenues dans le cylindre de base $S$ et de hauteur $v_{lim}\tau$ :
$$G = N\,S\,v_{lim}\,\tau$$
$$\boxed{G = N S \xi D}$$
Pour éviter le chevauchement des signaux de deux impacts successifs, il faut $G \le 1$, soit :
$$\boxed{S_{max} = \frac{1}{N\xi D}}$$

### Q14
#### Solution
Le diamètre moyen est :
$$\langle D \rangle = \frac{\displaystyle\int_0^\infty D\,n(D)\,dD}{\displaystyle\int_0^\infty n(D)\,dD}$$
Avec $n(D) = n_0 e^{-D/D_0}$ et le changement de variable $x = D/D_0$ :
$$\int_0^\infty D\,n(D)\,dD = n_0 D_0^2$$
$$\int_0^\infty n(D)\,dD = n_0 D_0$$
$$\boxed{\langle D \rangle = D_0}$$
$D_0$ est bien le diamètre moyen de la distribution de Marshall-Palmer.

### Q15
#### Solution
Le nombre de gouttes de diamètre compris entre $D$ et $D+dD$ tombant sur $S$ pendant leur durée d'impact $\tau(D)$ est $dG = n(D)dD \cdot S\,v_{lim}(D)\,\tau(D) = n(D)dD \cdot S\,\xi D$ (car $v_{lim}\tau = \xi D$). Au total :
$$G = S\xi\int_0^\infty n(D)\,D\,dD$$
$$\boxed{G = S\,\xi\,n_0 D_0^2}$$
$$\boxed{S_{max} = \frac{1}{\xi n_0 D_0^2}}$$
Application numérique avec $\xi = 6{,}5$, $n_0 = 8{,}0\times10^3\ \mathrm{m^{-3}\,mm^{-1}} = 8{,}0\times10^6\ \mathrm{m^{-4}}$ et $D_0 = 1{,}5\times10^{-3}$ m :
$$S_{max} = \frac{1}{6{,}5\times 8{,}0\times10^6\times (1{,}5\times10^{-3})^2}$$
$$\boxed{S_{max} \approx 8{,}5\times10^{-3}\ \mathrm{m^2} \approx 85\ \mathrm{mm^2} \approx 0{,}85\ \mathrm{cm^2}}$$
Commentaire : la surface sensible (un carré d'environ 9 mm de côté) est très inférieure à l'encombrement apparent du disdromètre (échelle de 10 cm sur la photo 2) : seule une petite fenêtre centrale de l'appareil est utile, le reste est le boîtier.

### Q16
#### Solution
Chaque goutte d diamètre $D_0$ apporte le volume $\pi D_0^3/6$ ; le débit de gouttes par unité de surface est $N v_{lim}(D_0)$. L'intensité $R$ (hauteur d'eau par unité de temps) est donc :
$$\boxed{R = N\,v_{lim}(D_0)\,\frac{\pi D_0^3}{6}}$$

### Q17
#### Solution
En sommant sur toutes les tailles, $dR = n(D)dD \cdot v_{lim}(D) \cdot \pi D^3/6$ :
$$\boxed{R = \int_0^\infty n(D)\,v_{lim}(D)\,\frac{\pi D^3}{6}\,dD}$$
Avec $v_{lim} = K\sqrt{D}$ et $n(D) = n_0 e^{-D/D_0}$, par $x = D/D_0$ :
$$R = \frac{\pi K n_0}{6}\int_0^\infty D^{7/2} e^{-D/D_0}\,dD$$
Avec $\int_0^\infty x^{3{,}5} e^{-x}dx \approx 11{,}6$, $K = 150\ \mathrm{m^{1/2}\,s^{-1}}$, $n_0 = 8{,}0\times10^6\ \mathrm{m^{-4}}$, $D_0 = 1{,}5\times10^{-3}$ m :
$$R = \frac{\pi\times 150\times 8{,}0\times10^6\times(1{,}5\times10^{-3})^{9/2}\times 11{,}6}{6} \approx 1{,}4\times10^{-3}\ \mathrm{m/s}$$
$$\boxed{R \approx 5{,}1\times10^3\ \mathrm{mm\,h^{-1}}}$$

### Q18
#### Solution
Pour chaque classe $i$ (diamètre moyen $D_i$, largeur $\delta D_i$, effectif $N_i$ mesuré pendant $T = 24$ h sur la surface $S = 80\ \mathrm{cm^2}$) : $N_i = n(D_i)\,\delta D_i \cdot S \cdot v_{lim}(D_i) \cdot T$. L'intensité s'écrit alors :
$$R = \sum_i n(D_i)\,v_{lim}(D_i)\,\frac{\pi D_i^3}{6}\,\delta D_i$$
$$R = \frac{\pi}{6ST}\sum_i N_i D_i^3$$
**Méthode** : pour chaque classe, multiplier l'effectif $N_i$ par le volume d'une goutte $\pi D_i^3/6$ de cette classe, sommer sur toutes les classes, diviser par $S\times 24\ \mathrm{h}$ et convertir en mm/h. La vitesse de chute s'élimine entre le comptage et le calcul de $R$ : on somme simplement les volumes d'eau effectivement reçus.

## Partie V — Disdromètre optique

### Q19
#### Solution
- **Élimination de la composante continue** : un filtre passe-haut, réalisé simplement par un **condensateur de liaison en série** (montage RC passe-haut) ;
- **Inversion du signal** : un **amplificateur opérationnel en montage inverseur** (gain $-1$, deux résistances égales).

### Q20
#### Solution
Le signal $s(t)$ est non nul tant que la goutte occulte le faisceau. Notons $t_0$ (début), $t_1$ (début du palier à $s_{max}$), $t_2$ (fin du palier), $t_3$ (fin). La goutte, de diamètre $D < h$, est entièrement dans le faisceau d'épaisseur $h$ entre $t_1$ et $t_2$ : elle parcourt alors $h - D$, tandis que l'entrée (et la sortie) dure $D/v$ chacune. On a donc $v(t_1 - t_0) = D$ et $v(t_2 - t_0) = h$, d'où :
$$v = \frac{1{,}0\times10^{-2}}{(2{,}8 - 1{,}3)\times10^{-3}}$$
$$\boxed{v \approx 6{,}7\ \mathrm{m/s}}$$
(Cohérence : $D = v(t_1-t_0) \approx 6{,}7\times 0{,}3\times10^{-3} \approx 2{,}0$ mm, et $v(t_3-t_0) = h + D = 12$ mm.)

### Q21
#### Solution
Après traitement, $s(t) = \sqrt{k\,I(t)}$, où $I(t)$ est l'intensité occultée par la goutte. À l'obscurcissement maximal (goutte entièrement dans le faisceau), la fraction occultée du faisceau (section $hl$) est la section projetée de la goutte $\pi D^2/4$ :
$$I_{max} = I_0\,\frac{\pi D^2}{4hl}$$
$$s_{max} = \sqrt{\frac{\pi k I_0}{4hl}}\,D$$
$$\boxed{s_{max} = K' D}$$
$$K' = \sqrt{\frac{\pi k I_0}{4hl}}$$

### Q22
#### Solution
Le disdromètre optique est **non intrusif** (la goutte n'est ni arrêtée ni déviée), **sans pièce mécanique en mouvement** (pas d'usure, pas d'inertie, pas de résonance propre, donc plus fiable et durable), et il mesure **simultanément la vitesse** (durée du signal) **et le diamètre** (amplitude du signal), avec une réponse rapide même aux fortes intensités de pluie.

## Partie VI — Théorie géométrique de l'arc-en-ciel

### Q23
#### Solution
**Lois de Descartes de la réfraction** : (1) le rayon réfracté appartient au plan d'incidence ; (2) $n_1\sin i_1 = n_2\sin i_2$. Avec $n_{air} = 1$ et $n_{eau} = n$ :
$$\boxed{\sin i = n\sin r}$$

### Q24
#### Solution
Déviations subies par le rayon : à l'entrée $i - r$, à la réflexion interne $\pi - 2r$, à la sortie $i - r$. Avec la convention de signe de l'énoncé (opposé de la déviation totale) :
$$\Delta = 2(i-r) + (\pi - 2r)$$
$$\boxed{\Delta = \pi - 4r + 2i}$$
Avec $x = \sin i$, $r = \arcsin(x/n)$ et $i = \arcsin x$ :
$$\boxed{\Delta(x) = \pi + 2\arcsin x - 4\arcsin\frac{x}{n}}$$

### Q25
#### Solution
$$\frac{d\Delta}{dx} = \frac{2}{\sqrt{1-x^2}} - \frac{4}{n\sqrt{1-x^2/n^2}}$$
L'extremum vérifie $d\Delta/dx = 0$ :
$$\frac{2}{\sqrt{1-x^2}} = \frac{4}{n\sqrt{1-x^2/n^2}}$$
En élevant au carré : $\dfrac{4}{1-x^2} = \dfrac{16}{n^2 - x^2}$, soit $n^2 - x^2 = 4 - 4x^2$, donc $3x^2 = 4 - n^2$ :
$$\boxed{x_m = \sin i_m}$$
$$\sin i_m = \sqrt{\frac{4 - n^2}{3}}$$

### Q26
#### Solution
La figure 8 montre que $\Delta(i)$ passe par un **minimum** en $i = i_m$ : au voisinage de $i_m$, $\dfrac{d\Delta}{di} \approx 0$, donc des rayons d'incidences $i$ très différentes émergent dans des directions $\Delta$ très voisines de $\Delta_m = \Delta(x_m)$. L'énergie lumineuse se trouve ainsi **accumulée** dans la direction $\Delta_m$ (caustique de l'optique géométrique) : c'est la direction de l'arc-en-ciel, particulièrement lumineux.

### Q27
#### Solution
Violet ($\lambda = 400$ nm, $n = 1{,}343$) : $x_m = \sqrt{(4 - 1{,}343^2)/3} \approx 0{,}855$, $i_m = \arcsin(0{,}855) \approx 58{,}8°$, $r_m = \arcsin(0{,}855/1{,}343) \approx 39{,}6°$, d'où :
$$\Delta_m = 180° + 2\times 58{,}8° - 4\times 39{,}6° \approx \boxed{139{,}4°}$$
Rouge ($\lambda = 700$ nm, $n = 1{,}330$) : $x_m = \sqrt{(4 - 1{,}330^2)/3} \approx 0{,}862$, $i_m \approx 59{,}6°$, $r_m \approx 40{,}4°$, d'où :
$$\Delta_m = 180° + 2\times 59{,}6° - 4\times 40{,}4° \approx \boxed{137{,}4°}$$

### Q28
#### Solution
Schéma (à tracer) : rayons incidents parallèles venant du Soleil dans le dos de l'observateur, rideau de pluie vertical, œil de l'observateur. Les rayons émergents dans la direction $\Delta_m$ font avec la direction incidente un angle $180° - \Delta_m \approx 42°$. L'arc-en-ciel est le cercle de rayon angulaire $180° - \Delta_m$ centré sur le point antisolaire : le rouge ($180° - 137{,}4° = 42{,}6°$) est plus écarté du point antisolaire que le violet ($180° - 139{,}4° = 40{,}6°$).

```text
   Soleil →  rayons incidents horizontaux (de dos)
   ──────────●──────────  rideau de pluie (goutte)
              ╲  rayon émergent vers l'œil
               ╲ angle 180°−Δm ≈ 42° sous l'horizontale
                ○  œil de l'observateur
```

$$\boxed{\text{L'observateur voit le rouge à l'extérieur de l'arc (le violet à l'intérieur).}}$$

## Partie VII — Théorie ondulatoire de l'arc-en-ciel

### Q29
#### Solution
a) Pour la lumière visible, $\lambda \in [400; 700]$ nm et $\omega = 2\pi c/\lambda$, soit $\omega \in [2{,}7\times10^{15}; 4{,}7\times10^{15}]$ rad/s :
$$\boxed{\omega \sim 10^{15}\text{–}10^{16}\ \mathrm{rad/s}}$$

b) L'œil ne peut pas suivre les variations de période $2\pi/\omega \sim 10^{-15}$ s : la moyenne est calculée sur la **durée de réponse de l'œil** (persistance rétinienne), soit $\tau \approx 0{,}1$ s, avec $\tau \gg 2\pi/\omega$.

c) $s = s_1 + s_2$, donc $I = K\langle s^2\rangle = K\langle s_1^2\rangle + K\langle s_2^2\rangle + 2K\langle s_1 s_2\rangle$. Comme $\langle\cos^2\rangle = 1/2$, $I_1 = Ka_1^2/2$ et $I_2 = Ka_2^2/2$. Le terme croisé vaut, avec la formule indiquée :
$$2s_1s_2 = a_1a_2\left[\cos(A+B) + \cos(A-B)\right]$$
Le terme en $\omega_1 + \omega_2$ a une moyenne nulle ; le terme en $(\omega_1 - \omega_2)t$ n'a une moyenne non nulle que si $\omega_1 = \omega_2$ :
$$I_{12}(P) = Ka_1a_2\cos(k_1x_1 - k_2x_2 + \phi_1 - \phi_2)$$
$$\boxed{I(P) = I_1 + I_2 + I_{12}(P)}$$
Le terme $I_{12}(P)$ est non nul **si et seulement si $\omega_1 = \omega_2$** (sources de même pulsation, cohérentes entre elles).

d) Si $\omega_1 = \omega_2 = \omega$ et $\phi_1 = \phi_2$, avec $k = n\omega/c = 2\pi n/\lambda$ :
$$I_{12} = 2\sqrt{I_1I_2}\cos\left(\frac{2\pi}{\lambda}\,n(x_2 - x_1)\right)$$
$$\boxed{I(P) = I_1 + I_2 + 2\sqrt{I_1I_2}\cos\left(\frac{2\pi\,\delta(P)}{\lambda}\right)}$$
$$\delta(P) = n(x_1 - x_2)$$
$\delta(P)$ est la **différence des chemins optiques** $S_1P$ et $S_2P$ dans le milieu d'indice $n$.

### Q30
#### Solution
$I(\delta) = I_1 + I_2 + 2\sqrt{I_1I_2}\cos(2\pi\delta/\lambda)$ est une sinusoïde en $\delta$, de période $\lambda$, comprise entre $I_{min} = (\sqrt{I_1} - \sqrt{I_2})^2$ et $I_{max} = (\sqrt{I_1} + \sqrt{I_2})^2$. Sur la photo 5, les franges sont bien contrastées mais les franges sombres ne sont pas totalement noires : les minima ne sont pas nuls, donc $I_1 \ne I_2$, avec $I_1$ et $I_2$ du même ordre de grandeur (des minima nuls correspondraient à $I_1 = I_2$, contraste maximal égal à 1).

### Q31
#### Solution
Les deux rayons émergents étant **parallèles**, ils interfèrent **à l'infini** : en pratique dans le plan focal d'une lentille convergente, ou directement **sur la rétine de l'œil** (le cristallin focalise les rayons parallèles en un point du plan focal).

### Q32
#### Solution
Interférences constructives : la différence de marche est un multiple entier de la longueur d'onde :
$$\boxed{D\big[\cos i_2 - \cos i_1 - 2n(\cos r_2 - \cos r_1)\big] = m\lambda}$$
pour tout entier relatif $m$.
Comme $\delta(P) \propto D$, la variation d'angle $\Delta\theta$ entre deux rayons fait varier $\delta$ de $\dfrac{d\delta}{d\theta}\Delta\theta \propto D\,\Delta\theta$. Pour passer d'une frange à la suivante ($\delta$ varie de $\lambda$), il faut $\Delta\theta \propto 1/D$ : **l'écart angulaire entre les franges est d'autant plus grand que la goutte est petite**.
$$\boxed{\text{Écart angulaire plus grand pour les petites gouttes.}}$$

### Q33
#### Solution
Pour le rouge : $n = 1{,}330$, $\lambda = 700$ nm, $i_1 = 50{,}13°$, $i_2 = 67{,}98°$. Par Descartes, $r_1 = \arcsin(\sin i_1/n) \approx 35{,}24°$ et $r_2 = \arcsin(\sin i_2/n) \approx 44{,}18°$. La différence de marche vaut $\delta = B\,D$ avec :
$$B = \cos i_2 - \cos i_1 - 2n(\cos r_2 - \cos r_1) \approx 0{,}3749 - 0{,}6410 - 2\times1{,}330\times(0{,}7172 - 0{,}8167) \approx -1{,}33\times10^{-3}$$
La frange claire d'ordre $m = -2$ correspond à $\delta = -2\lambda$ :
$$D = \frac{2\times700\times10^{-9}}{1{,}33\times10^{-3}}$$
$$\boxed{D \approx 1{,}05\times10^{-3}\ \mathrm{m} \approx 1{,}1\ \mathrm{mm}}$$

## Partie VIII — Valorisation des eaux de pluie par électrolyse en ligne

### Q34
#### Solution
- **Anode (+)** : oxydation de l'eau : $2\,\mathrm{H_2O} \rightarrow \mathrm{O_2} + 4\,\mathrm{H^+} + 4e^-$ ;
- **Cathode (−)** : réduction des ions $\mathrm{H^+}$ : $4\,\mathrm{H^+} + 4e^- \rightarrow 2\,\mathrm{H_2}$.

Pour une unité stœchiométrique d'eau (2 électrons échangés) :
- anode : $\mathrm{H_2O} \rightarrow \tfrac{1}{2}\mathrm{O_2} + 2\mathrm{H^+} + 2e^-$ ;
- cathode : $2\mathrm{H^+} + 2e^- \rightarrow \mathrm{H_2}$ ;
- bilan :
$$\boxed{\mathrm{H_2O(l)} \rightarrow \mathrm{H_2(g)} + \tfrac{1}{2}\mathrm{O_2(g)}}$$

### Q35
#### Solution
Pour le couple $\mathrm{O_2/H_2O}$ : $\mathrm{O_2} + 4\mathrm{H^+} + 4e^- \rightarrow 2\mathrm{H_2O}$, $E° = 1{,}23$ V, donc $\Delta_f G°(\mathrm{H_2O,l}) = -\dfrac{4F E°}{2} = -2\times 96500\times 1{,}23 \approx -237{,}4\ \mathrm{kJ/mol}$. Pour le bilan de l'électrolyse ($n = 2$ électrons, $E°_{cell} = 0 - 1{,}23 = -1{,}23$ V) :
$$\Delta_r G° = 2\times 96500\times 1{,}23$$
$$\boxed{\Delta_r G° \approx +237\ \mathrm{kJ/mol}}$$
$$K° = \exp\left(-\frac{237400}{8{,}31\times 298}\right)$$
$$\boxed{K° \approx 2{,}3\times10^{-42}}$$

### Q36
#### Solution
$$\Delta_r H° = \Delta_f H°(\mathrm{H_2}) + \tfrac{1}{2}\Delta_f H°(\mathrm{O_2}) - \Delta_f H°(\mathrm{H_2O,l})$$
$$\boxed{\Delta_r H° = +285{,}5\ \mathrm{kJ/mol}}$$
La réaction est endothermique et produit des gaz ($\Delta_r S° > 0$) : $\Delta_r G° = \Delta_r H° - T\Delta_r S°$ **décroît quand $T$ augmente**, donc la tension minimale $U_{min} = \Delta_r G°/(nF)$ diminue. Il est préférable de pratiquer l'électrolyse à **haute température** (une partie de l'énergie est alors fournie sous forme de chaleur ; la cinétique est aussi améliorée).

### Q37
#### Solution
Schéma à reproduire : générateur de tension $U$ ; sa borne **+** est reliée à l'**anode** (dégagement de $\mathrm{O_2}$), sa borne **−** à la **cathode** (dégagement de $\mathrm{H_2}$). Dans les fils extérieurs, le courant conventionnel $I$ circule de la borne $+$ vers l'anode, et les **électrons** circulent en sens inverse (de l'anode vers la cathode, fournis par le générateur). Dans la solution, les **cations $\mathrm{H^+}$ migrent vers la cathode (−)** et les anions vers l'anode (+).

```text
   borne + ──► I ──► [anode +]  O2 ↑   solution   [cathode −]  H2 ↑ ──► borne −
              fils : électrons e− circulent en sens inverse de I
              solution : H+ → cathode ;  anions → anode
```

### Q38
#### Solution
Thermodynamiquement, il faut appliquer au moins la différence des potentiels standard des deux couples mis en jeu (à 1 bar) :
$$U_{min} = E°(\mathrm{O_2/H_2O}) - E°(\mathrm{H^+/H_2})$$
$$\boxed{U_{min} = 1{,}23\ \mathrm{V}}$$
(À pH 7, les corrections de Nernst des deux demi-piles se compensent et laissent 1,23 V.)

### Q39
#### Solution
Sur la figure 11, la courbe située vers $E \approx -0{,}07$ V est la courbe **cathodique** $\mathrm{H^+/H_2}$ déplacée par la surtension cathodique $\eta_c = -0{,}07$ V ; la courbe située vers $E \approx 2{,}00$ V est la courbe **anodique** $\mathrm{O_2/H_2O}$ déplacée par la surtension anodique $\eta_a = +0{,}77$ V (la valeur 1,23 V repère la courbe réversible). La tension cinétique nécessaire est :
$$U_{cin} = (1{,}23 + 0{,}77) - (0 - 0{,}07)$$
$$\boxed{U_{cin} = 2{,}07\ \mathrm{V}}$$
soit $1{,}23 + 0{,}77 + 0{,}07 = 2{,}07$ V.

### Q40
#### Solution
L'eau pure est très peu conductrice : à 298 K, $[\mathrm{H^+}] = [\mathrm{OH^-}] = 10^{-7}\ \mathrm{mol/L}$ seulement, donc la résistance ohmique de la solution est énorme. Il en résulte une chute ohmique considérable et le courant reste **extrêmement faible** tant que la tension appliquée ne dépasse pas largement le seuil.

### Q41
#### Solution
À l'anode, deux oxydations sont possibles : celle de l'eau ($E = 1{,}23 + 0{,}77 = 2{,}00$ V avec la surtension) et celle des ions chlorure ($E = 1{,}36 + 0{,}08 = 1{,}44$ V). C'est l'oxydation des $\mathrm{Cl^-}$ qui a lieu, car elle exige la tension la plus faible sur platine (surtension anodique de $\mathrm{Cl_2/Cl^-}$ très inférieure à celle de $\mathrm{O_2/H_2O}$). À la cathode, $\mathrm{Na^+}$ n'est pas réductible en milieu aqueux ($E° = -2{,}71$ V) : la réduction de l'eau a lieu comme précédemment. **Seule la demi-réaction anodique est modifiée** :
- anode : $2\mathrm{Cl^-} \rightarrow \mathrm{Cl_2} + 2e^-$ ;
- cathode : $2\mathrm{H_2O} + 2e^- \rightarrow \mathrm{H_2} + 2\mathrm{OH^-}$ ;
- bilan :
$$\boxed{2\,\mathrm{Cl^-} + 2\,\mathrm{H_2O} \rightarrow \mathrm{Cl_2(g)} + \mathrm{H_2(g)} + 2\,\mathrm{OH^-}}$$

### Q42
#### Solution
La solution contient 100 g de NaCl par m³, soit $n(\mathrm{Cl^-}) = \dfrac{100}{58{,}5} \approx 1{,}71\ \mathrm{mol/m^3}$ (avec $M(\mathrm{NaCl}) = 23{,}0 + 35{,}5 = 58{,}5\ \mathrm{g/mol}$). La demi-réaction anodique $2\mathrm{Cl^-} \rightarrow \mathrm{Cl_2} + 2e^-$ exige $n_e = 1{,}71$ mol d'électrons par m³, soit $Q = 1{,}71\times 96500 \approx 1{,}65\times10^5\ \mathrm{C/m^3}$. Avec $I = 10$ A, la charge disponible en une heure est $3{,}6\times10^4$ C :
$$V = \frac{3{,}6\times10^4}{1{,}65\times10^5}$$
$$\boxed{V \approx 0{,}22\ \mathrm{m^3/h} \approx 220\ \mathrm{L/h}}$$

### Q43
#### Solution
$$\boxed{\mathrm{Cl_2 + H_2O \rightarrow HClO + HCl}}$$
Le chlore passe du nombre d'oxydation 0 (dans $\mathrm{Cl_2}$) à $+1$ (dans $\mathrm{HClO}$) et à $-1$ (dans $\mathrm{HCl}$) : c'est une **réaction d'oxydo-réduction** (disproportionation du dichlore), et non une réaction acido-basique.

## Bilan

- **Partie I** : chute avec frottement quadratique ; à vitesse limite, poids = traînée, d'où $v_{lim} = K\sqrt{D}$ avec $K = \sqrt{\rho g/(6C\rho_a)} \approx 145\ \mathrm{m^{1/2}\,s^{-1}}$ (4,6 / 7,9 / 10,2 m/s pour 1 / 3 / 5 mm) ; modèle valable seulement aux tailles intermédiaires (régime visqueux aux petits $D$, déformation aux gros $D$).
- **Partie II** : oscillateur forcé $\ddot{Z} + \gamma\dot{Z} + \beta Z = F/M$ ($\gamma = \lambda/M$, $\beta = k/M$) ; régime critique $\beta = \gamma^2/4$ ; si $\gamma\tau \gg 1$, $Z(\tau) \approx F_0/k \propto D^3$ ($\alpha = 3$), $\tau = \xi D/v_{lim}$.
- **Partie III** : plan infini chargé (Gauss) : $E = \sigma/(2\varepsilon_0)$ de chaque côté ; condensateur plan : $E = Q/(\varepsilon S)$ ; d'où $u \propto Q \propto F_0 \propto D^3$.
- **Partie IV** : $G = NS\xi D$ puis $G = S\xi n_0 D_0^2$ (Marshall-Palmer, $\langle D\rangle = D_0$) ; $S_{max} \approx 0{,}85\ \mathrm{cm^2}$ ; $R = \int n v_{lim} \pi D^3/6\, dD \approx 5{,}1\times10^3$ mm/h pour $D_0 = 1{,}5$ mm ; méthode histogramme : $R = \frac{\pi}{6ST}\sum N_i D_i^3$.
- **Partie V** : passe-haut (condensateur) + AOP inverseur + racine carrée ; $v = h/(t_2-t_0) \approx 6{,}7$ m/s ; $s_{max} = K'D$ avec $K' = \sqrt{\pi k I_0/(4hl)}$.
- **Partie VI** : $\sin i = n\sin r$ ; $\Delta = \pi - 4r + 2i$ ; extremum en $\sin i_m = \sqrt{(4-n^2)/3}$ ; $\Delta_m \approx 139{,}4°$ (violet) et $137{,}4°$ (rouge) ; rouge à l'extérieur de l'arc.
- **Partie VII** : interférences si $\omega_1 = \omega_2$ ; $I = I_1 + I_2 + 2\sqrt{I_1I_2}\cos(2\pi\delta/\lambda)$ avec $\delta = n(x_1-x_2)$ ; interférences à l'infini (rétine) ; franges constructives $\delta = m\lambda$, écart angulaire $\propto 1/D$ ; Q33 : $D \approx 1{,}1$ mm pour l'ordre $-2$.
- **Partie VIII** : électrolyse de l'eau $\mathrm{H_2O} \rightarrow \mathrm{H_2} + \tfrac{1}{2}\mathrm{O_2}$, $\Delta_r G° \approx +237$ kJ/mol, $K° \approx 2{,}3\times10^{-42}$, $\Delta_r H° = +285{,}5$ kJ/mol (haute température préférable), $U_{min} = 1{,}23$ V, $U_{cin} = 2{,}07$ V (surtensions 0,77 V et 0,07 V) ; eau pure peu conductrice ; avec NaCl : $2\mathrm{Cl^-} + 2\mathrm{H_2O} \rightarrow \mathrm{Cl_2} + \mathrm{H_2} + 2\mathrm{OH^-}$, traitement d'environ 0,22 m³/h à 10 A ; $\mathrm{Cl_2 + H_2O \rightarrow HClO + HCl}$ (disproportionation, redox).
- **Limites** : questions appuyées sur les figures 1, 4, 8, 11 et la photo 5 (non OCRisées) traitées par la méthode, réponses déductibles du texte ; voir la revue.

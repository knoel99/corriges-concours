# CCINP MP — Physique-chimie 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique de Physique-Chimie du concours CCINP, filière MP, session 2023 (MP2PC, durée 4 h, **calculatrices autorisées**). Intitulé « Le soleil a rendez-vous avec la pluie » : **8 parties indépendantes et 43 questions** qui suivent la pluie de sa chute (mécanique) jusqu'à l'arc-en-ciel (optique) et au traitement chimique des eaux de pluie (électrolyse).

**Découpage et notions mobilisées** :

- **Partie I** (Q1–Q4) : mécanique du point dans le référentiel terrestre galiléen, poids, frottement fluide quadratique, vitesse limite d'une goutte sphérique ;
- **Partie II** (Q5–Q8) : oscillateur harmonique amorti forcé (masse-ressort avec frottement visqueux), régime critique, impulsion de force modélisée par un créneau, lien amplitude ↔ diamètre ;
- **Partie III** (Q9–Q12) : électrostatique — plan infini chargé, symétries et invariances, théorème de Gauss, condensateur plan, capteur piézoélectrique ;
- **Partie IV** (Q13–Q18) : comptage de gouttes (géométrie du cylindre balayé), distribution de Marshall-Palmer (moyenne, intégrales), surface maximale du capteur, intensité de pluie R et pluviomètre ;
- **Partie V** (Q19–Q22) : chaîne de traitement du signal (filtre passe-haut, amplificateur inverseur, racine carrée), disdromètre optique : durée du signal ↔ vitesse, amplitude ↔ diamètre ;
- **Partie VI** (Q23–Q28) : optique géométrique — lois de Descartes, déviation d'un rayon dans une goutte (1 réflexion, 2 réfractions), extremum de déviation, arc-en-ciel principal ;
- **Partie VII** (Q29–Q33) : interférences de deux ondes lumineuses (cohérence, différence de marche, intensité), arcs surnuméraires ;
- **Partie VIII** (Q34–Q43) : électrochimie — électrolyse de l'eau (bilan, $\Delta_r G°$, $K°$, $\Delta_r H°$, tension minimale), surtensions sur platine, électrolyse d'une eau salée (production de $\mathrm{Cl_2}$), dosage du débit de traitement.

**Difficulté et gestion du temps** : 4 h pour 43 questions, soit environ 5 minutes par question en moyenne — les 8 parties étant indépendantes, on peut avancer sans bloquer et revenir en arrière. Questions rapides à ne pas manquer : Q2 (homogénéité), Q5–Q7 (équilibre, mise en équation, ordre de grandeur), Q10–Q12 (Gauss, condensateur, proportionnalité), Q14 (moyenne de Marshall-Palmer), Q16–Q17 (intensité R), Q23–Q25 (Descartes, déviation, extremum), Q34–Q36 et Q38 (électrolyse de l'eau, calculs directs), Q39 (surtensions), Q43 (bilan redox). Les questions de lecture graphique (Q4, Q26, Q30, Q39) se traitent par la méthode même si la figure est imprécise.

**Limite de la source** : extraction textuelle sans OCR fiable ; les figures 1, 4, 6, 8, 11 et les photos ne sont pas lisibles. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte ; la limite est signalée dans la revue.

## Partie I — Vitesse des gouttes de pluie

Cette partie pose le modèle de la chute : une goutte sphérique soumise à son poids et à une traînée quadratique. **Rappel de cours** : dans un référentiel galiléen, la seconde loi de Newton s'écrit $m\vec{a} = \sum\vec{F}$ ; en régime permanent la vitesse limite s'obtient en annulant la résultante des forces ; une traînée quadratique s'écrit $-C\rho_{fluide}S v^2$ le long de la vitesse.

### Q1
> [!INDICATION]
> Rappeler la définition du principe d'inertie, puis appliquer le principe fondamental à la goutte seule (une seule force : son poids).

> [!INDICATION]
> Exprimer la masse d'une sphère de diamètre D et de masse volumique ρ.

#### Solution
Un **référentiel galiléen** est un référentiel dans lequel le principe d'inertie est vérifié : tout corps isolé (ou pseudo-isolé) y est au repos ou en mouvement rectiligne uniforme. Le référentiel terrestre en est une bonne approximation à l'échelle de la chute.

La goutte étant sphérique : $m = \rho\,\dfrac{\pi D^3}{6}$. Son poids est $\vec{P} = m\vec{g}$ avec $\vec{g} = g\vec{e_z}$ :
$$\boxed{\vec{P} = \rho\,\frac{\pi D^3}{6}\,g\,\vec{e_z}}$$

### Q2
> [!INDICATION]
> Le coefficient C est une constante sans dimension : comparer les dimensions des deux membres de la formule.

#### Solution
$[C\pi\rho_a D^2 v^2] = \mathrm{kg\,m^{-3}}\cdot \mathrm{m^2}\cdot \mathrm{m^2\,s^{-2}} = \mathrm{kg\,m\,s^{-2}} = \mathrm{N}$ : la formule est homogène à une force.

### Q3
> [!INDICATION]
> Écrire la seconde loi de Newton projetée sur Oz, puis chercher la vitesse pour laquelle l'accélération s'annule (régime permanent).

> [!INDICATION]
> Le poids fait intervenir le volume de la goutte (∝ D³) et la traînée une section (∝ D²) : la vitesse limite varie comme la racine du diamètre.

#### Solution
Seconde loi de Newton sur $Oz$ (vertical descendant), $v = \dot{z}$ :
$$m\frac{dv}{dt} = mg - C\pi\rho_a D^2 v^2$$
Vitesse limite ($dv/dt = 0$) : $mg = C\pi\rho_a D^2 v_{lim}^2$, d'où
$$v_{lim}^2 = \frac{\rho\,\dfrac{\pi D^3}{6}\,g}{C\pi\rho_a D^2}$$
qui se simplifie en
$$v_{lim}^2 = \frac{\rho g}{6C\rho_a}\,D$$
$$\boxed{\vec{v}_{lim} = K\sqrt{D}\,\vec{e_z}}$$
$$K = \sqrt{\frac{\rho g}{6C\rho_a}}$$
Numériquement $K = \sqrt{\dfrac{1000\times9{,}8}{6\times0{,}060\times1{,}3}} \approx 145\ \mathrm{m^{1/2}\,s^{-1}}$, puis $v_{lim}(1\ \mathrm{mm}) \approx 4{,}6\ \mathrm{m/s}$, $v_{lim}(3\ \mathrm{mm}) \approx 7{,}9\ \mathrm{m/s}$, $v_{lim}(5\ \mathrm{mm}) \approx 10{,}2\ \mathrm{m/s}$.

> [!METHODE]
> Vitesse limite avec traînée quadratique : annuler la résultante des forces ; l'exposant de D se lit sur les dimensions (volume ∝ D³, section ∝ D² → v² ∝ D).

### Q4
> [!INDICATION]
> Interpréter la figure 1 : où la courbe mesurée s'écarte-t-elle du modèle en √D ? Quelles propriétés de l'écoulement ou de la goutte changent aux deux extrémités de la plage de diamètres ?

#### Solution
Le modèle suppose une traînée quadratique à coefficient $C$ constant et une goutte sphérique indéformable. Il n'est valable que pour les tailles intermédiaires (environ 0,5–3 mm) :

- **petites gouttes** : écoulement laminaire (régime de Stokes, traînée ∝ v et non ∝ v²) ;
- **grosses gouttes** ($D \gtrsim 3$ mm) : la goutte se déforme (forme aplatie) et peut se fragmenter, la traînée est plus forte que prévu et $v_{lim}$ sature vers 9 m/s.

La figure 1 (mesures de Gunn et Kinzer en trait plein, modèle en pointillés) montre cet écart aux deux extrémités.

> [!PIEGE]
> Ne pas conclure que le modèle est « faux » : il est valable dans sa plage de validité (gouttes quasi sphériques, écoulement turbulent), ce que montre la superposition mesure/modèle au milieu de la figure.

## Partie II — Disdromètre à impact avec platine

Cette partie modélise la platine par un oscillateur amorti soumis à un créneau de force (l'impact). **Rappel de cours** : équation canonique $\ddot{Z} + \gamma\dot{Z} + \beta Z = F/M$ ; régime critique quand $\gamma^2 = 4\beta$ (réponse la plus rapide sans dépassement, racine double $-\gamma/2$) ; pour un échelon de force, la solution vaut $F_0/k$ en régime permanent.

### Q5
> [!INDICATION]
> À l'équilibre, la platine est immobile : écrire que la résultante des forces (poids + ressort) est nulle.

#### Solution
$$k(l_{eq}-l_0) = Mg$$
$$\boxed{l_{eq} = l_0 + \frac{Mg}{k}}$$

### Q6
> [!INDICATION]
> Faire le bilan des forces sur la platine déplacée de Z par rapport à l'équilibre (poids, ressort, frottement visqueux −λŻ, force d'impact F(t)), appliquer la seconde loi de Newton, et utiliser la condition d'équilibre de Q5 pour éliminer les termes constants.

#### Solution
À la cote $l = l_{eq}+Z$ :
$$M\ddot{Z} = Mg - k(l_{eq}+Z-l_0) - \lambda\dot{Z} + F(t)$$
Avec $Mg = k(l_{eq}-l_0)$ :
$$\boxed{\ddot{Z} + \gamma\dot{Z} + \beta Z = \frac{F(t)}{M}}$$
$$\gamma = \frac{\lambda}{M}$$
$$\beta = \frac{k}{M}$$

### Q7
> [!INDICATION]
> τ est la durée pendant laquelle la goutte exerce une force sur la platine : c'est le temps de contact. L'ordre de grandeur s'obtient en écrivant que la goutte « traverse » sa propre taille pendant l'impact.

> [!INDICATION]
> Avec τ = ξD/v_lim et v_lim = K√D = 150√D (D en m), calculer v_lim pour D = 2,5 mm puis τ.

#### Solution
$\tau$ est la **durée de l'impact** (contact goutte-platine) ; ordre de grandeur $\tau \approx D/v_{lim}$. Pour $D = 2{,}5$ mm : $v_{lim} = 150\times\sqrt{2{,}5\times10^{-3}} = 7{,}5\ \mathrm{m/s}$, donc
$$\tau = \frac{0{,}65\times2{,}5\times10^{-3}}{7{,}5} \approx \boxed{2{,}2\times10^{-4}\ \mathrm{s} \approx 0{,}22\ \mathrm{ms}}$$

### Q8
> [!INDICATION]
> a) « Réponse la plus rapide possible » pour un oscillateur du second ordre = régime apériodique critique : écrire la condition sur le discriminant de l'équation caractéristique.

> [!INDICATION]
> b) En régime critique, la solution homogène fait intervenir (A + Bt)e^(−γt/2) ; la solution particulière pour F = F₀ constante est F₀/k ; les conditions initiales Z(0) = 0 et Ż(0) = 0 (équilibre avant l'impact) déterminent A et B.

> [!INDICATION]
> c) Z(τ) = F₀/k exige que le terme transitoire soit négligeable à t = τ : choisir γτ ≫ 1. Exprimer ensuite F₀ = m v_lim/τ avec τ = ξD/v_lim et v_lim = K√D, et conclure sur la puissance de D.

#### Solution
a) Régime critique : $\gamma^2 - 4\beta = 0$, soit
$$\boxed{\beta = \frac{\gamma^2}{4}}$$

b) Avec $\beta = \gamma^2/4$ : $Z(t) = \dfrac{F_0}{k} + (A+Bt)e^{-\gamma t/2}$. Les conditions initiales $Z(0)=0$, $\dot Z(0)=0$ donnent $A = -F_0/k$, $B = \gamma F_0/(2k)$ :
$$\boxed{Z(t) = \frac{F_0}{k}\left[1 - \left(1+\frac{\gamma t}{2}\right)e^{-\gamma t/2}\right]}$$

c) On choisit $\gamma$ tel que $\gamma\tau \gg 1$ (par exemple $\gamma\tau \ge 10$) : alors $(1+\gamma\tau/2)e^{-\gamma\tau/2} \approx 0$ et $Z(\tau) \approx F_0/k$. Or
$$F_0 = \frac{m v_{lim}}{\tau}$$
$$F_0 = \frac{m v_{lim}^2}{\xi D}$$
$$F_0 = \frac{m K^2}{\xi}$$
$$F_0 = \frac{\rho\pi K^2}{6\xi}D^3$$
$$\boxed{Z(\tau) \approx \frac{F_0}{k} \propto D^{\alpha} \ \text{avec}\ \alpha = 3}$$

d) Allure : croissance monotone de 0 (pente nulle à l'origine) jusqu'à $Z(\tau) \approx F_0/k$, puis décroissance monotone vers 0 pour $t > \tau$ (F = 0), sans oscillation (régime critique) :

```text
Z(t)
  │        ┌──────≈ F0/k à t = τ
  │       ╱
  │      ╱ puis redescente monotone vers 0
  └────┴──────────────────→ t
  0    τ                  2τ
```

e) La mesure de $Z_{max} \approx Z(\tau)$ donne $D$ :
$$\boxed{D = \left(\frac{6\xi\,k\,Z_{max}}{\rho\pi K^2}\right)^{1/3}}$$

> [!METHODE]
> Créneau de force sur oscillateur critique : la réponse atteint pratiquement la valeur du régime permanent F₀/k à la fin du créneau si la période propre de l'oscillateur est très inférieure à la durée du créneau (γτ ≫ 1).

## Partie III — Disdromètre à impact avec piézoélectrique

Cette partie relie la force d'impact à la tension électrique du capteur. **Rappel de cours** : pour une distribution présentant un plan de symétrie chargé, le champ est perpendiculaire au plan ; le théorème de Gauss appliqué à un cylindre à cheval sur le plan donne le champ d'un plan infini ; deux plans opposés forment un condensateur plan (champ nul à l'extérieur, champ $\sigma/\varepsilon$ entre les armatures).

### Q9
> [!INDICATION]
> Quelles sont les invariances de la distribution (translations dans le plan) ? Quels plans sont plans de symétrie ? En déduire la direction de E et la variable dont il dépend.

#### Solution
Invariance par translation selon $x$ et $y$ : $E$ ne dépend que de $z$. Tout plan vertical est plan de symétrie : $\vec{E}$ est orthogonal au plan chargé :
$$\boxed{\vec{E}(M) = E(z)\,\vec{e_z}}$$

### Q10
> [!INDICATION]
> Énoncer le théorème de Gauss. Quelle surface de Gauss choisir pour un plan infini chargé ? Attention : par symétrie, le champ a même module des deux côtés du plan.

#### Solution
**Théorème de Gauss** : $\displaystyle\oint \vec{E}\cdot d\vec{S} = Q_{int}/\varepsilon_0$. On prend un cylindre d'axe $Oz$, de section $S'$, à cheval sur le plan : le flux vaut $2|E|S'$ et $Q_{int} = \sigma S'$ avec $\sigma = Q/S$ :
$$\boxed{\vec{E} = \pm\frac{Q}{2\varepsilon_0 S}\,\vec{e_z}}$$
(signe $+$ pour $z > e/2$, signe $-$ pour $z < e/2$).

### Q11
> [!INDICATION]
> Superposer les champs créés par les deux plans : où se compensent-ils, où s'ajoutent-ils ? Dans un matériau de permittivité ε, remplacer ε₀ par ε.

#### Solution
Entre les électrodes, les deux champs (de la positive vers la négative) s'ajoutent ; à l'extérieur ils se compensent :
$$\boxed{\vec{E}_{vide} = \frac{Q}{\varepsilon_0 S}\,\vec{e_z}}$$
(dans le vide, entre les électrodes ; à l'extérieur les deux champs se compensent)
$$\boxed{\vec{E}_{piezo} = \frac{Q}{\varepsilon S}\,\vec{e_z}}$$

### Q12
> [!INDICATION]
> La tension aux bornes vaut u = E·e. Q est proportionnelle à F(t) ; réutiliser le modèle de la partie II : F₀ = m v_lim/τ avec τ = ξD/v_lim et v_lim = K√D.

#### Solution
$u = E_{piezo}\,e = \dfrac{Qe}{\varepsilon S} \propto Q \propto F(t)$. Pendant l'impact, $F(t) = F_0 = \dfrac{\rho\pi K^2}{6\xi}D^3$ (Q8c) :
pour $0 < t < \tau$ :
$$\boxed{u(t) \propto D^3}$$

> [!PIEGE]
> Ne pas écrire u ∝ D : c'est la force (impulsion m·v/τ) qui varie en D³, pas la masse seule (D³) ni le volume de la goutte indépendamment de la vitesse.

## Partie IV — Dimensionnement et étalonnage du disdromètre à impact

Cette partie compte les gouttes balayant la surface du capteur et relie l'histogramme des tailles à l'intensité de pluie. **Rappel de cours** : une population de gouttes de vitesse $v$ et de densité volumique $N$ donne un débit surfacique de gouttes $N v$ ; l'intensité $R$ (hauteur d'eau par unité de temps) est le flux de volume d'eau $\int n(D) v(D) \pi D^3/6\, dD$ ; changement de variable $x = D/D_0$ et $\int_0^\infty x e^{-x}dx = 1$.

### Q13
> [!INDICATION]
> Quelles gouttes tombent sur S pendant la durée τ ? Penser au cylindre de base S balayé à la vitesse v_lim pendant τ, puis remplacer τ par ξD/v_lim.

> [!INDICATION]
> « Éviter les chevauchements » signifie au plus une goutte sur le capteur pendant τ : G ≤ 1, d'où S_max.

#### Solution
$$G = N\,S\,v_{lim}\,\tau$$
$$\boxed{G = NS\xi D}$$
$$\boxed{S_{max} = \frac{1}{N\xi D}}$$

### Q14
> [!INDICATION]
> Le diamètre moyen est la moyenne de D pondérée par n(D) : poser x = D/D₀ dans les deux intégrales et utiliser l'intégrale donnée.

#### Solution
$$\langle D\rangle = \frac{\int_0^\infty D n(D)dD}{\int_0^\infty n(D)dD}$$
$$\boxed{\langle D\rangle = D_0}$$

### Q15
> [!INDICATION]
> Sommer sur toutes les tailles le nombre de gouttes de chaque classe arrivant pendant sa propre durée d'impact τ(D) = ξD/v_lim(D) : le produit v_lim·τ(D) vaut ξD. Utiliser l'intégrale de Q14.

> [!INDICATION]
> Convertir n₀ en m⁻⁴ (1 mm⁻¹ = 10³ m⁻¹) et D₀ en m avant l'application numérique ; comparer S_max à l'échelle de 10 cm de la photo 2.

#### Solution
$$G = S\xi\int_0^\infty n(D)D\,dD$$
$$\boxed{S_{max} = \frac{1}{\xi n_0 D_0^2}}$$
Avec $\xi = 6{,}5$, $n_0 = 8{,}0\times10^6\ \mathrm{m^{-4}}$, $D_0 = 1{,}5\times10^{-3}$ m :
$$S_{max} = \frac{1}{6{,}5\times 8{,}0\times10^6\times 2{,}25\times10^{-6}} \approx 8{,}5\times10^{-3}\ \mathrm{m^2}$$
$$\boxed{S_{max} \approx 85\ \mathrm{mm^2} \approx 0{,}85\ \mathrm{cm^2}}$$
La surface sensible (~9 mm de côté) est très inférieure à l'appareil de ~10 cm visible sur la photo 2 : seule une petite fenêtre centrale est utile.

> [!PIEGE]
> Piège d'unités : n₀ est donné en m⁻³·mm⁻¹ ; avec D₀ en mm, n₀D₀² vaut 1,8×10⁴ m⁻³·mm = 18 m⁻². Toujours tout convertir en SI avant de conclure.

### Q16
> [!INDICATION]
> R est un flux de volume d'eau par unité de surface : multiplier le volume d'une goutte par le débit surfacique de gouttes N·v_lim.

#### Solution
$$\boxed{R = N\,v_{lim}(D_0)\,\frac{\pi D_0^3}{6}}$$

### Q17
> [!INDICATION]
> Généraliser Q16 en sommant sur toutes les tailles : dR = n(D)dD · v_lim(D) · πD³/6. Avec v_lim = K√D, poser x = D/D₀ : l'intégrale fait apparaître ∫ x^{3,5} e^{−x} dx ≈ 11,6. Convertir le résultat en mm/h (1 m/s = 3,6×10⁶ mm/h).

#### Solution
$$R = \int_0^\infty n(D)v_{lim}(D)\frac{\pi D^3}{6}dD$$
$$R = \frac{\pi\times150\times8{,}0\times10^6\times(1{,}5\times10^{-3})^{9/2}\times11{,}6}{6} \approx 1{,}4\times10^{-3}\ \mathrm{m/s}$$
$$\boxed{R \approx 5{,}1\times10^3\ \mathrm{mm\,h^{-1}}}$$

### Q18
> [!INDICATION]
> Exprimer l'effectif N_i d'une classe en fonction de n(D_i), δD_i, S, v_lim(D_i) et T = 24 h, puis réinjecter dans la formule de R : que reste-t-il ?

#### Solution
$N_i = n(D_i)\,\delta D_i\,S\,v_{lim}(D_i)\,T$, donc
$$R = \sum_i n(D_i)v_{lim}(D_i)\frac{\pi D_i^3}{6}\delta D_i$$
$$R = \frac{\pi}{6ST}\sum_i N_i D_i^3$$
**Méthode** : multiplier chaque effectif par le volume $\pi D_i^3/6$ d'une goutte de la classe, sommer, diviser par $S\times 24\ \mathrm{h}$, convertir en mm/h. La vitesse de chute s'élimine : on compte des volumes d'eau reçus.

## Partie V — Disdromètre optique

Cette partie traite le signal du disdromètre optique : un faisceau est occulté par le passage d'une goutte. **Rappel de cours** : un condensateur en série réalise un filtre passe-haut (élimination de la composante continue) ; un AOP en montage inverseur (deux résistances égales) réalise un gain −1 ; la racine carrée transforme une occultation surfacique (∝ D²) en signal linéaire en D.

### Q19
> [!INDICATION]
> Quel composant série bloque la composante continue et laisse passer les variations ? Quel montage à AOP inverse le signe d'un signal ?

#### Solution
- composante continue éliminée par un **condensateur de liaison en série** (filtre passe-haut RC) ;
- inversion par un **AOP en montage inverseur** (gain $-1$, deux résistances égales).

### Q20
> [!INDICATION]
> Lire la figure 6 : le signal est nul avant t₀ et après t₃, maximal entre t₁ et t₂. Que se passe-t-il pendant [t₁, t₂] ? Pendant [t₀, t₁] ?

> [!INDICATION]
> Pendant le palier [t₁, t₂], la goutte (diamètre D < h) est entièrement dans le faisceau d'épaisseur h. Écrire v(t₁−t₀) = D et v(t₂−t₀) = h, d'où v = h/(t₂−t₀).

#### Solution
Entre $t_1$ et $t_2$ la goutte est entièrement dans le faisceau : elle parcourt $h - D$ ; pendant l'entrée $[t_0,t_1]$ elle parcourt $D$. On a $v(t_2 - t_0) = h$ :
$$v = \frac{1{,}0\times10^{-2}}{(2{,}8-1{,}3)\times10^{-3}}$$
$$\boxed{v \approx 6{,}7\ \mathrm{m/s}}$$
(Cohérence : $D = v(t_1-t_0) \approx 2{,}0$ mm et $v(t_3-t_0) = h+D = 12$ mm.)

### Q21
> [!INDICATION]
> Après traitement, s = √(k I(t)) où I(t) est l'intensité occultée. À l'obscurcissement maximal, la fraction occultée du faisceau (section hl) est la section de la goutte πD²/4 : en déduire s_max.

#### Solution
$$I_{max} = I_0\frac{\pi D^2}{4hl}$$
$$s_{max} = \sqrt{\frac{\pi k I_0}{4hl}}\,D$$
$$\boxed{s_{max} = K'D}$$
$$K' = \sqrt{\frac{\pi k I_0}{4hl}}$$

> [!METHODE]
> C'est le passage à la racine carrée qui rend le signal proportionnel à D et non à D² : l'occultation est une grandeur surfacique.

### Q22
> [!INDICATION]
> Comparer les deux principes de mesure : que mesure le disdromètre à impact (impulsion mécanique, pièce en mouvement) ? Que mesure le disdromètre optique (durée et amplitude d'un signal lumineux) ?

#### Solution
Le disdromètre optique est **non intrusif** (la goutte n'est ni arrêtée ni déviée), **sans pièce mécanique en mouvement** (pas d'usure ni de résonance, plus fiable), et mesure **simultanément la vitesse et le diamètre**, rapidement, même aux fortes intensités de pluie.

## Partie VI — Théorie géométrique de l'arc-en-ciel

Cette partie explique l'arc-en-ciel principal par l'optique géométrique dans une goutte sphérique. **Rappel de cours** : lois de Descartes ($\sin i = n\sin r$) ; déviation à chaque interface (réfraction : $i-r$ ; réflexion interne : $\pi - 2r$) ; un extremum de la déviation totale produit une accumulation de rayons (caustique).

### Q23
> [!INDICATION]
> Énoncer les deux lois de Descartes de la réfraction et les appliquer à l'interface air/eau (n_air = 1).

#### Solution
(1) Le rayon réfracté est dans le plan d'incidence ; (2) $n_1\sin i_1 = n_2\sin i_2$. Ici :
$$\boxed{\sin i = n\sin r}$$

### Q24
> [!INDICATION]
> Compter les déviations : réfraction à l'entrée, réflexion à l'intérieur, réfraction à la sortie. Quelle est la déviation d'une réflexion interne sur une sphère ?

#### Solution
Déviations : $i-r$ (entrée), $\pi-2r$ (réflexion interne), $i-r$ (sortie). Avec la convention de l'énoncé :
$$\Delta = 2(i-r) + (\pi-2r)$$
$$\boxed{\Delta = \pi - 4r + 2i}$$
$$\Delta(x) = \pi + 2\arcsin x - 4\arcsin\frac{x}{n}$$

### Q25
> [!INDICATION]
> Dériver Δ(x) avec la dérivée de arcsin donnée dans l'énoncé, annuler la dérivée, élever au carré pour éliminer les racines.

#### Solution
$$\frac{d\Delta}{dx} = \frac{2}{\sqrt{1-x^2}} - \frac{4}{n\sqrt{1-x^2/n^2}}$$
l'annulation de cette dérivée donne, après élévation au carré :
$$\frac{4}{1-x^2} = \frac{16}{n^2-x^2}$$
$$n^2 - x^2 = 4 - 4x^2$$
$$3x^2 = 4-n^2$$
$$\boxed{x_m = \sin i_m}$$
$$\sin i_m = \sqrt{\frac{4-n^2}{3}}$$

### Q26
> [!INDICATION]
> Que vaut dΔ/di au voisinage de l'extremum ? Que dire alors de l'ensemble des rayons émergents issus d'incidences voisines de i_m ?

#### Solution
La figure 8 montre un **minimum** de $\Delta(i)$ en $i_m$ : au voisinage de $i_m$, $d\Delta/di \approx 0$, donc des rayons d'incidences très différentes émergent dans des directions $\Delta$ très proches de $\Delta_m$ : **accumulation de lumière** dans la direction $\Delta_m$ (caustique), d'où la luminosité de l'arc.

### Q27
> [!INDICATION]
> Appliquer les formules de Q25 et Q24 avec n = 1,343 (violet) puis n = 1,330 (rouge) ; calculer x_m, i_m = arcsin x_m, r_m = arcsin(x_m/n), puis Δ_m = 180° + 2i_m − 4r_m en degrés.

#### Solution
Violet ($n = 1{,}343$) : $x_m \approx 0{,}855$, $i_m \approx 58{,}8°$, $r_m \approx 39{,}6°$ :
$$\boxed{\Delta_m \approx 139{,}4°}$$
Rouge ($n = 1{,}330$) : $x_m \approx 0{,}862$, $i_m \approx 59{,}6°$, $r_m \approx 40{,}4°$ :
$$\boxed{\Delta_m \approx 137{,}4°}$$

### Q28
> [!INDICATION]
> Tracer les rayons incidents parallèles (Soleil dans le dos de l'observateur), le rideau de pluie et l'œil. L'angle entre le rayon incident et le rayon émergent vers l'œil vaut 180° − Δ_m ≈ 42°. Lequel des deux (rouge 42,6° ou violet 40,6°) est le plus écarté du point antisolaire ?

#### Solution
L'arc est le cercle de rayon angulaire $180° - \Delta_m$ autour du point antisolaire. Le rouge ($42{,}6°$) est plus écarté que le violet ($40{,}6°$) :

```text
   Soleil →  rayons incidents horizontaux (de dos)
   ──────────●──────────  rideau de pluie (goutte)
              ╲  rayon émergent vers l'œil, à 180°−Δm ≈ 42° sous l'horizontale
               ○  œil de l'observateur
```

$$\boxed{\text{Rouge à l'extérieur de l'arc, violet à l'intérieur.}}$$

## Partie VII — Théorie ondulatoire de l'arc-en-ciel

Cette partie justifie les arcs surnuméraires par les interférences de deux rayons émergents parallèles. **Rappel de cours** : deux ondes de même pulsation interfèrent avec une différence de marche optique $\delta = n(x_1-x_2)$ ; l'intensité vaut $I_1 + I_2 + 2\sqrt{I_1I_2}\cos(2\pi\delta/\lambda)$ ; des sources de pulsations différentes ne donnent pas de terme d'interférence (moyenne nulle) ; des rayons parallèles interfèrent à l'infini (plan focal d'une lentille, rétine).

### Q29
> [!INDICATION]
> a) ω = 2πc/λ avec λ entre 400 et 700 nm. b) Quelle est la durée de réponse de l'œil (persistance rétinienne) ? c) Développer ⟨s²⟩ avec s = s₁+s₂ et la formule du cosinus produit ; quels termes ont une moyenne nulle ?

> [!INDICATION]
> d) En posant ω₁ = ω₂ et φ₁ = φ₂, identifier k = nω/c = 2πn/λ et la différence de marche δ(P) = n(x₁−x₂).

#### Solution
a) $\omega = 2\pi c/\lambda \in [2{,}7\times10^{15}; 4{,}7\times10^{15}]$ rad/s, soit $\boxed{\omega \sim 10^{15}\text{–}10^{16}\ \mathrm{rad/s}}$.

b) La moyenne est calculée sur la durée de réponse de l'œil, $\tau \approx 0{,}1$ s (persistance rétinienne), très grande devant $2\pi/\omega \sim 10^{-15}$ s.

c) $I = K\langle s^2\rangle = I_1 + I_2 + 2K\langle s_1s_2\rangle$ avec $I_1 = Ka_1^2/2$, $I_2 = Ka_2^2/2$. Le produit $2s_1s_2 = a_1a_2[\cos(A+B)+\cos(A-B)]$ : le terme en $\omega_1+\omega_2$ a une moyenne nulle, et le terme en $(\omega_1-\omega_2)t$ aussi **sauf si $\omega_1 = \omega_2$** :
$$\boxed{I(P) = I_1 + I_2 + I_{12}(P)}$$
avec $I_{12} \ne 0$ si et seulement si $\omega_1 = \omega_2$.

d) Avec $\omega_1=\omega_2=\omega$, $\phi_1=\phi_2$ et $k = 2\pi n/\lambda$ :
$$I_{12} = 2\sqrt{I_1I_2}\cos\left(\frac{2\pi\,\delta(P)}{\lambda}\right)$$
$$\boxed{I(P) = I_1+I_2+2\sqrt{I_1I_2}\cos\left(\frac{2\pi\delta(P)}{\lambda}\right)}$$
$$\delta(P) = n(x_1-x_2)$$

### Q30
> [!INDICATION]
> I(δ) est une sinusoïde en δ de période λ : quelles sont ses valeurs maximale et minimale ? Que dire de I₁ et I₂ si les franges sombres de la photo 5 ne sont pas totalement noires ?

#### Solution
$I_{max} = (\sqrt{I_1}+\sqrt{I_2})^2$, $I_{min} = (\sqrt{I_1}-\sqrt{I_2})^2$. Sur la photo 5, les franges sombres ne sont pas noires : $I_{min} > 0$, donc $I_1 \ne I_2$ avec $I_1$ et $I_2$ du même ordre de grandeur (des minima nuls correspondraient à $I_1 = I_2$).

### Q31
> [!INDICATION]
> Deux rayons parallèles se rencontrent « à l'infini » : où un œil (ou une lentille) focalise-t-il des rayons parallèles ?

#### Solution
Ils interfèrent **à l'infini** : dans le plan focal d'une lentille convergente, en pratique **sur la rétine de l'œil** (le cristallin focalise les rayons parallèles).

### Q32
> [!INDICATION]
> Franges claires : δ(P) = mλ. Pour l'écart angulaire : δ ∝ D, donc la même variation de δ (un λ entre deux franges) demande une variation d'angle d'autant plus petite que D est grand.

#### Solution
$$\boxed{D[\cos i_2 - \cos i_1 - 2n(\cos r_2 - \cos r_1)] = m\lambda, \ m\in\mathbb{Z}}$$
$\delta \propto D$ donc l'écart angulaire entre franges varie en $1/D$ : **plus grand pour les petites gouttes**.

### Q33
> [!INDICATION]
> Calculer r₁ et r₂ par Descartes (n = 1,330), puis le crochet B = cos i₂ − cos i₁ − 2n(cos r₂ − cos r₁) ; la frange d'ordre −2 vérifie δ = B·D = −2λ.

#### Solution
$r_1 \approx 35{,}24°$, $r_2 \approx 44{,}18°$ ; $B \approx 0{,}3749 - 0{,}6410 - 2{,}66\times(0{,}7172-0{,}8167) \approx -1{,}33\times10^{-3}$ ;
$$D = \frac{-2\times700\times10^{-9}}{-1{,}33\times10^{-3}}$$
$$\boxed{D \approx 1{,}05\times10^{-3}\ \mathrm{m} \approx 1{,}1\ \mathrm{mm}}$$

> [!PIEGE]
> Le crochet B est une petite différence de grands termes (~10⁻³) : mener le calcul avec au moins 4 chiffres significatifs, sinon le diamètre faux d'un facteur 2.

## Partie VIII — Valorisation des eaux de pluie par électrolyse en ligne

Dernière partie : électrolyse de l'eau pure puis d'une eau salée. **Rappel de cours** : à l'anode a lieu l'oxydation, à la cathode la réduction ; $E°_{cell} = E°_{cathode} - E°_{anode}$ et $\Delta_r G° = -nFE°_{cell}$ ; $K° = e^{-\Delta_r G°/RT}$ ; en électrolyse la tension appliquée doit au moins valoir la f.é.m. de la pile inverse, plus les surtensions (lois de Butler-Volmer simplifiées en seuils) ; loi de Nernst : $\frac{RT\ln 10}{F} = 0{,}06$ V à 298 K.

### Q34
> [!INDICATION]
> Dans l'eau pure, quelles espèces peuvent être oxydées à l'anode et réduites à la cathode (Pt inerte) ? Équilibrer les demi-réactions pour une unité stœchiométrique d'eau.

#### Solution
Anode (+) : $\mathrm{H_2O} \rightarrow \tfrac12\mathrm{O_2} + 2\mathrm{H^+} + 2e^-$ ; cathode (−) : $2\mathrm{H^+} + 2e^- \rightarrow \mathrm{H_2}$ ; bilan :
$$\boxed{\mathrm{H_2O(l)} \rightarrow \mathrm{H_2(g)} + \tfrac12\mathrm{O_2(g)}}$$

### Q35
> [!INDICATION]
> Relier Δ_f G°(H₂O,l) au E° du couple O₂/H₂O (réduction O₂ + 4H⁺ + 4e⁻ → 2H₂O) ; puis Δ_r G° du bilan = −nFE°cell avec E°cell = −1,23 V ; K° = exp(−Δ_r G°/RT).

#### Solution
$\Delta_f G°(\mathrm{H_2O,l}) = -2FE° = -2\times96500\times1{,}23 \approx -237{,}4\ \mathrm{kJ/mol}$, donc
$$\Delta_r G° = -2F(-1{,}23) \approx +237\ \mathrm{kJ/mol}$$
$$K° = e^{-95{,}9}$$
$$\boxed{K° \approx 2{,}3\times10^{-42}}$$

### Q36
> [!INDICATION]
> Δ_r H° se calcule avec les enthalpies standard de formation. Le signe de Δ_r S° (liquide → gaz) dit comment varie Δ_r G° = Δ_r H° − TΔ_r S° avec T : que vaut alors la tension minimale U = Δ_r G°/(nF) à haute température ?

#### Solution
$$\boxed{\Delta_r H° = +285{,}5\ \mathrm{kJ/mol}}$$
$\Delta_r S° > 0$ (formation de gaz) : $\Delta_r G°$ diminue quand $T$ augmente, donc $U_{min} = \Delta_r G°/(2F)$ diminue : il est préférable de travailler à **haute température** (et la cinétique est meilleure).

### Q37
> [!INDICATION]
> Sur le schéma : anode reliée à la borne + (O₂), cathode à la borne − (H₂) ; dans les fils, I va de + vers l'anode et les électrons en sens inverse ; dans la solution, les cations H⁺ vont vers la cathode, les anions vers l'anode.

#### Solution
```text
   borne + ──► I ──► [anode +]  O2 ↑   solution   [cathode −]  H2 ↑ ──► borne −
              fils : électrons e− en sens inverse de I
              solution : H+ → cathode ; anions → anode
```

### Q38
> [!INDICATION]
> U_min = E°(anode) − E°(cathode) à 1 bar. (Vérification : à pH 7, les corrections de Nernst des deux couples se compensent.)

#### Solution
$$\boxed{U_{min} = 1{,}23\ \mathrm{V}}$$

### Q39
> [!INDICATION]
> Sur la figure 11, la courbe anodique O₂/H₂O est déplacée de ηa = +0,77 V (1,23 → 2,00 V) et la courbe cathodique H⁺/H₂ de ηc = −0,07 V (0 → −0,07 V). U_cin = E_anode − E_cathode.

#### Solution
Courbe vers 2,00 V : anode $\mathrm{O_2/H_2O}$ + surtension ; courbe vers −0,07 V : cathode $\mathrm{H^+/H_2}$ + surtension ; 1,23 V repère le potentiel réversible :
$$\boxed{U_{cin} = 2{,}07\ \mathrm{V}}$$

### Q40
> [!INDICATION]
> Quelle est la concentration en ions de l'eau pure à 298 K ? Que devient la résistance de la solution, et donc le courant sous une tension à peine supérieure au seuil ?

#### Solution
$[\mathrm{H^+}] = [\mathrm{OH^-}] = 10^{-7}\ \mathrm{mol/L}$ : l'eau pure est très peu conductrice, la chute ohmique est énorme et le courant reste **extrêmement faible**.

### Q41
> [!INDICATION]
> À l'anode, comparer les tensions effectives sur Pt : Cl₂/Cl⁻ (1,36 + 0,08 = 1,44 V) et O₂/H₂O (1,23 + 0,77 = 2,00 V). À la cathode, Na⁺/Na (−2,71 V) est-il accessible en milieu aqueux ?

#### Solution
C'est $\mathrm{Cl^-}$ qui est oxydé à l'anode (surtension très faible sur Pt : 1,44 V < 2,00 V) ; à la cathode, $\mathrm{Na^+}$ n'est pas réductible et l'eau est réduite. Seule la demi-réaction anodique change :
$$\boxed{2\mathrm{Cl^-} + 2\mathrm{H_2O} \rightarrow \mathrm{Cl_2(g)} + \mathrm{H_2(g)} + 2\mathrm{OH^-}}$$

### Q42
> [!INDICATION]
> 100 g de NaCl par m³ → n(Cl⁻) = 100/58,5 mol/m³ ; la demi-réaction anodique consomme 1 électron par Cl⁻ : charge nécessaire par m³ = n F. Volume traité en 1 h à I = 10 A : V = I×3600/(nF).

#### Solution
$n(\mathrm{Cl^-}) = 100/58{,}5 \approx 1{,}71\ \mathrm{mol/m^3}$ ; $Q = 1{,}71\times96500 \approx 1{,}65\times10^5\ \mathrm{C/m^3}$ ; en une heure à 10 A : $3{,}6\times10^4$ C, donc
$$V = \frac{3{,}6\times10^4}{1{,}65\times10^5} \approx \boxed{0{,}22\ \mathrm{m^3/h} \approx 220\ \mathrm{L/h}}$$

### Q43
> [!INDICATION]
> Équilibrer Cl₂ + H₂O → HClO + HCl, puis chercher les nombres d'oxydation du chlore dans Cl₂, HClO et HCl : y a-t-il eu transfert d'électrons ?

#### Solution
$$\boxed{\mathrm{Cl_2 + H_2O \rightarrow HClO + HCl}}$$
Cl passe de 0 à $+1$ (HClO) et $-1$ (HCl) : c'est une **réaction d'oxydo-réduction** (disproportionation), pas une réaction acido-basique.

#### Compléments de cours — arc-en-ciel et interférences (parties VI–VII)

**Déviation dans une goutte sphérique.** Pour un rayon subissant $p$ réflexions internes, la déviation totale vaut $\Delta = 2(i-r) + p(\pi - 2r)$ ; l'arc-en-ciel principal correspond à $p = 1$. L'extremum de $\Delta$ est atteint pour $\sin^2 i_m = \dfrac{(p+1)^2 - n^2}{(p+1)^2 - 1}$, ce qui redonne $\sin i_m = \sqrt{(4-n^2)/3}$ pour $p = 1$ : au voisinage de $i_m$, l'énergie se concentre (caustique), ce qui explique la luminosité de l'arc. L'observateur voit l'arc sous le rayon angulaire $180° - \Delta_m \approx 42°$ autour du point antisolaire ; la dispersion ($n$ décroît du violet au rouge) place le rouge à l'extérieur.

**Interférences de deux ondes lumineuses.** Deux ondes de pulsations $\omega_1 \ne \omega_2$ ne produisent pas de terme d'interférence stable à l'échelle de la détection ($\tau \approx 0{,}1$ s) : il faut des sources **cohérentes** (même pulsation). L'intensité résultante vaut $I = I_1 + I_2 + 2\sqrt{I_1I_2}\cos(2\pi\delta/\lambda)$ avec $\delta$ la différence des chemins optiques ; le contraste vaut $V = \frac{2\sqrt{I_1I_2}}{I_1+I_2} \le 1$, égal à 1 seulement si $I_1 = I_2$. Deux rayons émergents parallèles interfèrent à l'infini (plan focal de l'œil). Pour les arcs surnuméraires, deux rayons d'incidences voisines de $i_m$ émergent parallèlement ; la différence de marche $\delta \propto D$ fixe les ordres $m$ et l'écart angulaire des franges varie en $1/D$.

## Bilan

**Méthodes à retenir** :

- **Mécanique du point** : vitesse limite = annulation de la résultante des forces (poids vs traînée quadratique) → $v_{lim} = K\sqrt{D}$ ; validité du modèle limitée aux tailles intermédiaires (Q1–Q4).
- **Oscillateur amorti forcé** : équation canonique, régime critique $\beta = \gamma^2/4$, réponse la plus rapide ; créneau de force de durée $\tau = \xi D/v_{lim}$ ; si $\gamma\tau \gg 1$, amplitude $\approx F_0/k \propto D^3$ (Q5–Q8).
- **Électrostatique** : symétries/invariances → direction du champ ; théorème de Gauss sur un cylindre à cheval sur un plan infini chargé ($E = \sigma/2\varepsilon_0$) ; condensateur plan ($E = Q/\varepsilon S$) ; capteur piézoélectrique : $u \propto F \propto D^3$ (Q9–Q12).
- **Comptage et intensité de pluie** : débit surfacique de gouttes $Nv$ ; cylindre balayé $S v \tau$ ; Marshall-Palmer : $\langle D\rangle = D_0$, $S_{max} = 1/(\xi n_0 D_0^2)$ ; $R = \int n v \pi D^3/6\, dD$ ; depuis un histogramme, $R = \frac{\pi}{6ST}\sum N_i D_i^3$ (Q13–Q18).
- **Traitement du signal optique** : passe-haut (condensateur) → inversion (AOP inverseur) → racine carrée ; durée du palier ↔ vitesse ($v = h/(t_2-t_0)$), amplitude ↔ diamètre ($s_{max} = K'D$) (Q19–Q22).
- **Optique géométrique de l'arc-en-ciel** : $\Delta = \pi - 4r + 2i$, extremum en $\sin i_m = \sqrt{(4-n^2)/3}$, accumulation de lumière vers $\Delta_m$ ; $\Delta_m$ violet ≈ 139,4° > rouge ≈ 137,4° → rouge à l'extérieur de l'arc (Q23–Q28).
- **Interférences** : même pulsation obligatoire ; $I = I_1+I_2+2\sqrt{I_1I_2}\cos(2\pi\delta/\lambda)$, $\delta = n(x_1-x_2)$ ; rayons parallèles → interférences à l'infini (rétine) ; franges claires $\delta = m\lambda$, écart angulaire ∝ 1/D (Q29–Q33).
- **Électrochimie** : électrolyse de l'eau $\mathrm{H_2O} \rightarrow \mathrm{H_2} + \tfrac12\mathrm{O_2}$, $\Delta_r G° \approx +237$ kJ/mol, $K° \approx 2{,}3\times10^{-42}$, $U_{min} = 1{,}23$ V, $U_{cin} = 2{,}07$ V avec les surtensions Pt ; en présence de NaCl, oxydation de $\mathrm{Cl^-}$ à l'anode (1,44 V < 2,00 V) ; débit de traitement ≈ 0,22 m³/h à 10 A ; $\mathrm{Cl_2 + H_2O \rightarrow HClO + HCl}$ = disproportionation (redox) (Q34–Q43).

**Pré-requis à revoir** : seconde loi de Newton et régimes permanents, oscillateur du second ordre (formes canoniques, régime critique), théorème de Gauss et condensateur plan, lois de Descartes et déviation, interférences à deux ondes (cohérence, différence de marche), thermodynamique et cinétique électrochimiques (Nernst, surtensions).

**Questions classiques transposables** : Q3 (vitesse limite avec traînée quadratique), Q8 (réponse à un créneau, régime critique), Q10 (champ d'un plan infini par Gauss), Q14–Q15 (moyenne d'une distribution exponentielle, surface maximale), Q17 (intensité de pluie), Q20–Q21 (disdromètre optique), Q24–Q27 (arc-en-ciel, extremum de déviation), Q29–Q32 (interférences), Q35–Q39 (électrolyse : $K°$, $U_{min}$, surtensions).

**Limites** : les questions appuyées sur les figures 1, 4, 8, 11 et la photo 5 (non OCRisées dans la source) ont été traitées par la méthode, avec les réponses déductibles du texte ; les lectures graphiques fines (Q4, Q26, Q30) sont données à titre indicatif — la revue détaille ces limites.

**Grandeurs numériques de référence du sujet** (à vérifier dans vos calculs) : $K \approx 145\ \mathrm{m^{1/2}\,s^{-1}}$ ; $v_{lim}$ = 4,6 / 7,9 / 10,2 m/s pour 1 / 3 / 5 mm ; $\tau(2{,}5\ \mathrm{mm}) \approx 0{,}22$ ms ; $\alpha = 3$ ; $S_{max} \approx 0{,}85\ \mathrm{cm^2}$ ; $R \approx 5{,}1\times10^3$ mm/h ; $v \approx 6{,}7$ m/s et $D \approx 2$ mm (disdromètre optique) ; $\Delta_m$ = 139,4° (violet) / 137,4° (rouge) ; $D \approx 1{,}1$ mm (Q33) ; $K° \approx 2{,}3\times10^{-42}$ ; $U_{min} = 1{,}23$ V ; $U_{cin} = 2{,}07$ V ; $V \approx 0{,}22\ \mathrm{m^3/h}$.

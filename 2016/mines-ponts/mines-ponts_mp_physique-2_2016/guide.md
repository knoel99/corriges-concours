# Mines-Ponts MP — Physique 2 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Physique II du concours Mines-Ponts, filière MP, session 2016 (durée 3 h, calculatrice autorisée). Le sujet « Détection des exoplanètes » comporte **26 questions en quatre parties** :

- **Partie I — Fascinantes exoplanètes (Q1–Q12)** : mécanique céleste et gravitation appliquées à une planète fictive (loi de Kepler, théorème de Gauss, pesanteur, vitesse de libération, atmosphère), puis détection indirecte par la méthode de la vitesse radiale (effet Doppler) ;
- **Partie II — Détection d'un signal faible (Q13–Q19)** : statistique élémentaire (moyenne de n acquisitions, rapport signal/bruit), thermodynamique des machines frigorifiques (cycle de Carnot, satellite Planck) et évaporation de l'hélium liquide ;
- **Partie III — Transmission d'un signal bruité (Q20–Q24)** : atténuation d'une ligne en décibels, facteur de bruit d'un quadripôle, formule de Friis en cascade ;
- **Partie IV — Exemple de bruit thermique élémentaire (Q25–Q26)** : fluctuations de tension d'un condensateur et théorème d'équipartition.

**Notions du programme mobilisées** : référentiels galiléen et non galiléen, mouvement circulaire uniforme, gravitation (loi de Newton, théorème de Gauss, énergie potentielle), distribution de Maxwell des vitesses, effet Doppler non relativiste, principes de la thermodynamique et machine de Carnot, courbe de vapeur saturante, loi d'Ohm/statistique des variables aléatoires (moyenne et écart-type d'une somme), décibels et facteur de bruit, théorème d'équipartition de l'énergie.

**Difficulté et gestion du temps** : 3 h pour 26 questions, soit environ 7 minutes par question. Les questions de calcul direct rapportent vite : Q1, Q3, Q5, Q7, Q12, Q15, Q17, Q18, Q20–Q22, Q25–Q26. Ne pas rester bloqué sur les questions de discussion (Q4, Q6, Q8, Q10, Q19, Q21) : y répondre en quelques lignes argumentées. **Questions abordables à ne pas laisser passer** : Q1 (Kepler), Q3 (Gauss), Q5 (énergie), Q7 (Maxwell), Q13–Q15 (moyenne), Q16–Q18 (Carnot), Q20–Q22 (dB), Q25–Q26 (équipartition).

**Limite de la source** : les figures 1 à 4 de l'énoncé (distributions de vitesses, géométrie étoile-planète, acquisitions de bruit, schéma de la cascade) sont des images sans texte exploitable ; pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte, la limite étant signalée dans la revue.

## Partie I — Fascinantes exoplanètes

Cette partie enchaîne une étude de gravitation « classique » appliquée à une planète fictive (Q1–Q7) et une étude de la méthode de détection par vitesse radiale (Q8–Q12). **Rappels de cours** : dans un référentiel non galiléen, le principe fondamental de la dynamique fait apparaître des forces d'inertie (d'entraînement et de Coriolis) ; pour un mouvement circulaire uniforme de rayon $r$ et de période $T$, l'accélération est centripète, de norme $r\omega^2 = 4\pi^2 r/T^2$ ; le théorème de Gauss pour la gravitation s'écrit $\oint \vec{g}\cdot d\vec{S} = -4\pi G M_{\text{int}}$ ; l'effet Doppler non relativiste sur les ondes électromagnétiques donne $|\Delta f|/f = |v_r|/c$ en première approximation.

**I.A — Une loi fondamentale**

### Q1
> [!INDICATION]
> Deux référentiels s'imposent : celui de l'étoile (galiléen, car $M_E \gg M_P$) et celui, tournant, dans lequel la planète est au repos.

> [!INDICATION]
> Dans le référentiel tournant, l'« équilibre » cité dans le document est la compensation de l'attraction gravitationnelle par la force d'inertie d'entraînement ; dans le référentiel galiléen, écrire plutôt le principe fondamental de la dynamique en projection radiale.

#### Solution
Schéma (vue de dessus) :

```text
        E (étoile, fixe, masse M_E)
        |
        | r_P
        |
        P ---> v_P   orbite circulaire de période T_P, vitesse angulaire ω = 2π/T_P
```

- Référentiel de Copernic (héliocentrique), galiléen : E y est fixe puisque $M_E \gg M_P$ ; P y décrit un cercle à vitesse angulaire $\omega = 2\pi/T_P$, avec une accélération purement centripète $r_P\omega^2$.
- Référentiel tournant lié à P, non galiléen : P y est immobile ; il y règne une force d'inertie d'entraînement « centrifuge » $m r_P\omega^2$ qui compense exactement l'attraction gravitationnelle : c'est l'« équilibre » de la citation.

Dans le référentiel galiléen, la seule force sur P est l'attraction newtonienne de E ; la projection radiale du PFD donne :

$$M_P\, r_P\, \omega^2 = \frac{G M_E M_P}{r_P^2}$$

$$\omega^2 = \frac{G M_E}{r_P^3}$$

et avec $\omega = 2\pi/T_P$, on retrouve la **troisième loi de Kepler** :

$$\boxed{T_P^2 = \frac{4\pi^2 r_P^3}{G M_E}}$$

> [!METHODE]
> Pour établir une loi de Kepler : partir du PFD dans le référentiel galiléen où l'astre central est fixe, projeter sur la direction radiale, et remplacer $\omega$ par $2\pi/T$. L'« équilibre attraction/centrifuge » n'est valable que dans le référentiel tournant.

### Q2
> [!INDICATION]
> La masse de la planète s'obtient en appliquant la troisième loi de Kepler à l'orbite basse du vaisseau, de rayon $R_P + h$ et de période 2,00 h.

> [!INDICATION]
> Pour la structure interne : chiffrer la masse d'un noyau sphérique de densité 10 g/cm³ et de rayon 50 % du rayon terrestre, la comparer à $M_P$, et conclure sur la densité que devrait avoir le manteau restant.

#### Solution
Orbite basse : $r = R_P + h = 5{,}10\times10^6$ m, $T = 2{,}00\ \text{h} = 7{,}20\times10^3$ s. La troisième loi de Kepler (Q1) donne :

$$M_P = \frac{4\pi^2 r^3}{G T^2}$$

$$\boxed{M_P = \frac{4\pi^2 (5{,}10\times10^6)^3}{6{,}67\times10^{-11} \times (7{,}20\times10^3)^2} \approx 1{,}51\times10^{24}\ \text{kg}}$$

Densité moyenne :

$$\bar{\rho} = \frac{3 M_P}{4\pi R_P^3} \approx 2{,}9\times10^3\ \text{kg}\cdot\text{m}^{-3}$$

(à comparer à $5{,}5\times10^3\ \text{kg}\cdot\text{m}^{-3}$ pour la Terre).

Hypothèse d'une structure terrestre : noyau de densité $\rho_c = 10^4\ \text{kg}\cdot\text{m}^{-3}$, de rayon $R_c = 0{,}5 R_T \approx 3{,}19\times10^6$ m. Sa masse serait :

$$M_c = \rho_c\, \frac{4\pi R_c^3}{3} \approx 1{,}36\times10^{24}\ \text{kg}$$

soit déjà ≈ 90 % de $M_P$. Le manteau occuperait le volume $\frac{4\pi}{3}(R_P^3 - R_c^3) \approx 3{,}9\times10^{20}\ \text{m}^3$ pour une masse restante $M_P - M_c \approx 1{,}6\times10^{23}$ kg, soit une densité de

$$\rho_{\text{manteau}} \approx 4\times10^2\ \text{kg}\cdot\text{m}^{-3}$$

inférieure à celle de l'eau : absurde. Inversement, avec un manteau rocheux réaliste ($\rho \approx 3\times10^3$), la masse totale atteindrait $\approx 2{,}5\times10^{24}$ kg $\gg M_P$.

**Conclusion : non — à densité moyenne 2,9 g/cm³, la planète ne peut pas abriter un noyau métallique de densité 10 sur 50 % de son rayon ; sa structure n'est pas comparable à celle de la Terre.**

> [!PIEGE]
> Ne pas comparer seulement les masses : c'est la densité moyenne de la planète (2,9 g/cm³) qui condamne l'hypothèse d'un gros noyau dense. Un calcul de masse sans le volume du manteau ne conclut pas.

### Q3
> [!INDICATION]
> Énoncer le théorème de Gauss pour la gravitation, puis exploiter la symétrie sphérique pour exprimer le champ à l'extérieur.

#### Solution
**Théorème de Gauss** : le flux du champ gravitationnel à travers toute surface fermée $S$ vaut $-4\pi G$ fois la masse intérieure :

$$\oint_S \vec{g}\cdot d\vec{S} = -4\pi G\, M_{\text{int}}$$

Par symétrie sphérique, $\vec{g} = g(r)\,\vec{e_r}$ ; sur une sphère de rayon $r \geq R_P$ :

$$g(r)\, 4\pi r^2 = -4\pi G M_P$$

$$\boxed{\vec{g}(R_P) = -\frac{G M_P}{R_P^2}\,\vec{e_r} \approx -4{,}04\ \text{m}\cdot\text{s}^{-2}\ \vec{e_r}}$$

> [!METHODE]
> Hors d'une répartition à symétrie sphérique, le champ est le même que si toute la masse était au centre : $g = GM/r^2$. C'est le théorème de Gauss (version gravitation) qui le justifie.

### Q4
> [!INDICATION]
> L'accélération de la pesanteur est définie dans le référentiel terrestre (planétocentrique) tournant : c'est le champ gravitationnel corrigé de l'accélération d'entraînement centrifuge.

> [!INDICATION]
> Aux pôles le terme centrifuge est nul ; à l'équateur il vaut $\omega^2 R_P$ avec $\omega = 2\pi/t_P$, $t_P = 19$ h 30.

> [!INDICATION]
> Pour la mesure : relier l'écart relatif de g à la résolution temporelle d'une chute libre de durée $t = \sqrt{2h/g}$, et comparer aux trames d'une caméra vidéo usuelle.

#### Solution
Dans le référentiel planétocentrique tournant, un corps au repos subit, outre son poids $-GM_P m\,\vec{e_r}/R_P^2$, la force d'inertie d'entraînement $-m\,\vec{\omega}\wedge(\vec{\omega}\wedge\vec{r})$ (la force de Coriolis est nulle au repos). L'accélération de la pesanteur est donc :

$$\vec{g}_p = \vec{g} - \vec{\omega}\wedge(\vec{\omega}\wedge\vec{r})$$

Aux pôles :

$$\boxed{g_{\text{pôle}} = \frac{G M_P}{R_P^2} \approx 4{,}04\ \text{m}\cdot\text{s}^{-2}}$$

À l'équateur, avec $t_P = 7{,}02\times10^4$ s :

$$\omega^2 R_P = \left(\frac{2\pi}{7{,}02\times10^4}\right)^2 \times 5{,}0\times10^6 \approx 4{,}0\times10^{-2}\ \text{m}\cdot\text{s}^{-2}$$

$$\boxed{g_{\text{équateur}} = \frac{G M_P}{R_P^2} - \omega^2 R_P \approx 4{,}00\ \text{m}\cdot\text{s}^{-2}}$$

L'écart relatif vaut $\omega^2 R_P/g \approx 1{,}0\times10^{-2}$, soit **environ 1 %**.

Mesure par chute libre filmée : pour une hauteur $h$, la durée est $t = \sqrt{2h/g}$, d'où $\Delta g/g \approx 2\Delta t/t$. Résoudre $\Delta g/g = 1\,\%$ exige $\Delta t/t \approx 0{,}5\,\%$ : pour $h \approx 1{,}5$ m ($t \approx 0{,}86$ s), il faut $\Delta t \approx 4$ ms. Une caméra de lycée usuelle (25–30 images/s, trame 33–40 ms) est **insuffisante** ; une caméra rapide (≈ 240 images/s) est à la limite. **Conclusion : non en routine avec le dispositif vidéo du lycée, marginal en vidéo rapide.** Autres dispositifs : pendule long avec comptage de nombreuses périodes ($T^2 \propto 1/g$), machine d'Atwood, accéléromètre de précision, dynamomètre de précision, gravimètre absolu à chute libre et interférométrie laser.

> [!PIEGE]
> Ne pas confondre champ gravitationnel $\vec{g}$ (défini dans le référentiel galiléen) et accélération de la pesanteur $\vec{g}_p$ (mesurée dans le référentiel tournant de l'astre) : leur différence vient des forces d'inertie, pas d'une modification de l'attraction.

### Q5
> [!INDICATION]
> Utiliser un bilan d'énergie mécanique entre la surface et l'infini ; la vitesse de libération est la vitesse minimale pour que l'énergie mécanique soit positive ou nulle.

#### Solution
Énergie mécanique du corps de masse $m$ à la distance $r$ : $E = \frac{1}{2}m v^2 - \frac{G M_P m}{r}$. Pour s'éloigner indéfiniment, il faut $E \geq 0$ ; à la limite ($v = 0$ à l'infini) :

$$\frac{1}{2} m v_{\text{lib}}^2 - \frac{G M_P m}{R_P} = 0$$

$$\boxed{v_{\text{lib}} = \sqrt{\frac{2 G M_P}{R_P}}}$$

$$v_{\text{lib}} = \sqrt{2 \times 4{,}04 \times 5{,}0\times10^6} \approx 6{,}36\times10^3\ \text{m}\cdot\text{s}^{-1}$$

$$\boxed{v_{\text{lib}} \approx 6{,}4\ \text{km}\cdot\text{s}^{-1}}$$

(à comparer aux 11,2 km/s de la Terre, plus massive et plus grosse).

### Q6
> [!INDICATION]
> Comparer la vitesse de libération (Q5) aux vitesses thermiques des molécules à 290 K lues sur la figure 1 ; la vitesse la plus probable d'une espèce de masse molaire M vaut $v_{pp} = \sqrt{2RT/M}$.

> [!INDICATION]
> Quantifier l'échappement par la fraction de molécules dont la vitesse dépasse $v_{\text{lib}}$ (queue de la distribution de Maxwell, en exponentielle de $-Mv_{\text{lib}}^2/(2RT)$).

#### Solution
La vitesse de libération $v_{\text{lib}} \approx 6{,}4\ \text{km}\cdot\text{s}^{-1}$ domine largement les vitesses thermiques à 290 K. D'après la figure 1 (cohérente avec Maxwell, Q7), la vitesse la plus probable vaut $v_{pp} = \sqrt{2RT/M}$ : ≈ 0,33 km/s pour 44 g/mol (CO₂), ≈ 0,39 km/s pour 32 g/mol (O₂), ≈ 0,52 km/s pour 18 g/mol (H₂O), ≈ 1,1 km/s pour 4 g/mol (He). Même à plusieurs écarts-types, on reste très en dessous de 6,4 km/s.

La fraction des molécules plus rapides que $v_{\text{lib}}$ est de l'ordre de $\exp\!\left(-M v_{\text{lib}}^2/(2RT)\right)$ : négligeable pour O₂, CO₂, H₂O (exposant ≈ 270 pour O₂), très faible mais non nulle pour He (exposant ≈ 34).

**Conclusion : la planète peut retenir une atmosphère contenant les mêmes espèces lourdes que celle de la Terre (N₂, O₂, CO₂, H₂O) ; seuls les gaz très légers (H₂, He) s'échappent sur les temps géologiques.**

> [!METHODE]
> Retenue d'atmosphère : comparer $v_{\text{lib}} = \sqrt{2GM/R}$ à la vitesse quadratique moyenne $\sigma_v = \sqrt{3RT/M}$. Si $v_{\text{lib}} \gg \sigma_v$ pour une espèce, cette espèce est retenue ; l'échappement thermique (Jeans) ne concerne que les espèces les plus légères.

### Q7
> [!INDICATION]
> Écrire l'énergie cinétique moyenne par molécule sur trois degrés de liberté : $\frac{1}{2}m\langle v^2\rangle = \frac{3}{2}k_B T$, avec $m = M/N_A$.

> [!INDICATION]
> Vérifier la cohérence avec la figure 1 en comparant $v_{pp} = \sqrt{2RT/M}$ à $\sigma_v$ : le rapport doit valoir environ 80 %.

#### Solution
Par molécule, $\frac{1}{2}m\langle v^2\rangle = \frac{3}{2}k_B T$ (trois degrés de liberté de translation), avec $m = M/N_A$ et $R = N_A k_B$ :

$$\langle v^2\rangle = \frac{3RT}{M}$$

$$\boxed{\sigma_v = \sqrt{\langle v^2\rangle} = \sqrt{\frac{3RT}{M}}}$$

Pour le dioxygène ($M = 0{,}032\ \text{kg}\cdot\text{mol}^{-1}$) à $T = 290$ K :

$$\sigma_v = \sqrt{\frac{3 \times 8{,}314 \times 290}{0{,}032}} \approx 4{,}75\times10^2\ \text{m}\cdot\text{s}^{-1} \approx 0{,}48\ \text{km}\cdot\text{s}^{-1}$$

Cohérence avec la figure 1 : la vitesse la plus probable est $v_{pp} = \sqrt{2RT/M} \approx 0{,}39\ \text{km}\cdot\text{s}^{-1}$, d'où

$$\frac{v_{pp}}{\sigma_v} = \sqrt{\frac{2}{3}} \approx 0{,}82$$

soit environ **80 % de la vitesse quadratique moyenne**, exactement ce qu'annonce la légende ; le maximum de la courbe « 32 g/mol » se lit bien vers 0,4 km/s sur l'axe des abscisses.

**I.C — Détection d'une exoplanète depuis la Terre**

### Q8
> [!INDICATION]
> La séparation angulaire de Jupiter et du Soleil vus de 51-Pégase (42 a.l.) est $a_J/D$ ; la comparer au pouvoir séparateur $1{,}2\lambda/d$ du télescope en lumière visible.

> [!INDICATION]
> Au-delà de la résolution angulaire, penser au contraste de luminosité entre l'étoile et la planète en lumière réfléchie.

#### Solution
Distance de 51-Pégase : $D = 42$ a.l. $\approx 42 \times 9{,}46\times10^{15} = 3{,}97\times10^{17}$ m. Séparation angulaire Soleil-Jupiter :

$$\theta = \frac{a_J}{D} = \frac{7{,}78\times10^{11}}{3{,}97\times10^{17}} \approx 2{,}0\times10^{-9}\ \text{rad}$$

Pouvoir séparateur du télescope de l'OHP ($d = 1{,}93$ m), limité par la diffraction à $\lambda \approx 550$ nm :

$$\theta_{\text{lim}} = \frac{1{,}2\,\lambda}{d} \approx \frac{1{,}2 \times 5{,}5\times10^{-7}}{1{,}93} \approx 3{,}4\times10^{-7}\ \text{rad}$$

Comme $\theta_{\text{lim}}/\theta \approx 170$ : **non, on ne pourrait pas séparer Jupiter du Soleil** (pupille insuffisante d'un facteur ≈ 170, ou interférométrie nécessaire).

Autre obstacle majeur : le **contraste photométrique** — en visible, l'étoile réfléchit/émet environ $10^9$ à $10^{10}$ fois plus de lumière que la planète (lumière réfléchie), qui reste noyée dans la tache de diffraction stellaire et la lumière parasite (fond zodiacal).

### Q9
> [!INDICATION]
> Projeter la vitesse de E par rapport à O ($\vec{v_G} + \vec{v}$) sur la ligne de visée OG : la vitesse radiale est $v_r = v_G + v\cos\theta$.

> [!INDICATION]
> Appliquer $|\Delta f|/f = |v_r|/c$ ; comme $v_G > v$, les extrêmes de $|v_r|$ sont atteints pour $\cos\theta = \pm 1$. Calculer la demi-différence des extrêmes.

#### Solution
La vitesse de E par rapport à O se compose suivant la loi des vitesses : $\vec{v}_{E/O} = \vec{v_G} + \vec{v}$. Sa projection sur la ligne de visée (direction OG) est la vitesse radiale :

$$v_r = v_G + v\cos\theta$$

L'effet Doppler donne $|\Delta f| = f|v_r|/c$. Les valeurs extrêmes de $|v_r|$, atteintes pour $\cos\theta = \pm 1$, sont $v_G + v$ et $v_G - v$ (positif car $v_G > v$). Donc :

$$\delta f = \frac{1}{2}\left(\frac{f(v_G+v)}{c} - \frac{f(v_G-v)}{c}\right)$$

$$\boxed{\delta f = \frac{f\,v}{c}}$$

> [!PIEGE]
> La vitesse radiale ne contient pas la composante de $\vec{v}$ perpendiculaire à la ligne de visée : seule compte la projection $v\cos\theta$. La vitesse de fuite globale $v_G$, elle, ne fait que translater le spectre sans changer l'amplitude de la modulation.

### Q10
> [!INDICATION]
> $\theta$ varie linéairement avec le temps, $\theta = 2\pi t/T$ : le décalage $\Delta f(t)$ est donc périodique de période $T$, lisible directement ou sur le spectre de Fourier.

> [!INDICATION]
> Pour les planètes proches de leur étoile, la période est courte et l'amplitude $\delta f = fv/c$ est grande : relier $v$ à $T$ via $v = 2\pi GE/T$.

#### Solution
Comme $\theta = 2\pi t/T$, la modulation $\Delta f(t)$ est **périodique de période $T$** : le suivi temporel du décalage Doppler de la lumière stellaire donne directement la période de révolution (par lecture de la période, ou pic à $1/T$ sur le spectre de Fourier du signal).

Cette méthode a d'abord détecté des planètes **proches de leur étoile** (« Jupiters chauds ») parce que l'amplitude $\delta f = fv/c$ y est maximale : avec $v = 2\pi GE/T$, une période $T$ de quelques jours donne des vitesses de plusieurs dizaines de m/s (contre 12,5 m/s pour le Soleil/Jupiter, Q12), et la période courte s'observe en quelques semaines d'observations seulement.

Rayon de l'orbite de E autour de G : $v = 2\pi GE/T$ et $\delta f = fv/c$ donnent $v = \delta f\, c/f$, donc :

$$\boxed{GE = \frac{\delta f\, c\, T}{2\pi f}}$$

### Q11
> [!INDICATION]
> Écrire la définition du barycentre ($M_E\,GE = M_P\,GP$) et la troisième loi de Kepler appliquée au couple ; avec $M_E \gg M_P$, simplifier.

#### Solution
Barycentre G : $M_E\,GE = M_P\,GP$, et la distance étoile-planète est $r = GE + GP$. Avec $M_E \gg M_P$, on a $GP \approx r$ et :

$$M_P \approx \frac{M_E\, GE}{r}$$

La troisième loi de Kepler appliquée au couple, de masse totale $\approx M_E$ (Q1) :

$$T^2 = \frac{4\pi^2 r^3}{G M_E}$$

$$\boxed{GP \approx r = \left(\frac{G M_E T^2}{4\pi^2}\right)^{1/3}}$$

$$\boxed{M_P \approx M_E\, GE \left(\frac{4\pi^2}{G M_E T^2}\right)^{1/3}}$$

> [!METHODE]
> Méthode de la vitesse radiale : on mesure $T$ et $\delta f$, on en déduit $GE$ (Q10) ; la masse de l'étoile étant connue (luminosité), Kepler donne la distance $r$, puis le barycentre donne $M_P$. C'est une masse « minimale » ($M_P\sin i$ en réalité, ici $i = 90°$ puisque la Terre est dans le plan de l'orbite).

### Q12
> [!INDICATION]
> Appliquer le résultat de Q9–Q11 au couple Soleil-Jupiter : $\delta f/f = v_S/c$ avec $v_S = 2\pi GE/T_J$ et $GE = (M_J/M_S)a_J$.

#### Solution
$GE = \frac{M_J}{M_S}\, a_J = \frac{1{,}90\times10^{27}}{1{,}99\times10^{30}} \times 7{,}78\times10^{11} \approx 7{,}43\times10^8\ \text{m}$

$$v_S = \frac{2\pi\, GE}{T_J} = \frac{2\pi \times 7{,}43\times10^8}{4335 \times 86400} \approx 12{,}5\ \text{m}\cdot\text{s}^{-1}$$

$$\boxed{\frac{\delta f}{f} = \frac{v_S}{c} \approx \frac{12{,}5}{3{,}00\times10^8} \approx 4{,}2\times10^{-8}}$$

Un astronome extraterrestre devrait mesurer un décalage relatif de fréquence de l'ordre de $4\times10^{-8}$ — à 500 nm, cela fait $\Delta\lambda \approx 2\times10^{-5}$ nm — d'où l'extrême difficulté de la méthode.

## Partie II — Détection d'un signal faible

Cette partie quantify l'extraction d'un signal faible par moyenne (Q13–Q15), puis étudie le refroidissement cryogénique d'un satellite (Q16–Q19). **Rappels de cours** : la somme de n variables aléatoires indépendantes de moyenne $\bar{b}$ et d'écart-type $\sigma$ a pour moyenne $n\bar{b}$ et pour écart-type $\sqrt{n}\,\sigma$ ; le rapport signal/bruit (RSB) vaut $S/B$ en puissance ; les deux principes appliqués à un cycle moteur thermique donnent, à la réversibilité, le rendement/COP de Carnot ; dans le diagramme $(T,P)$, la courbe de vapeur saturante $P_{\text{sat}}(T)$ sépare liquide et gaz et se termine au point critique.

**II.A — Extraction d'un signal faible du bruit par effet de moyenne**

### Q13
> [!INDICATION]
> Après n acquisitions sommées canal par canal, la moyenne vaut $n\bar{b}$ et l'écart-type $\sqrt{n}\,\sigma$ ; calculer ces deux grandeurs pour $n = 2500$, $\bar{b} = 10$, $\sigma = 5$.

> [!INDICATION]
> Le graphe attendu est une bande horizontale plate centrée sur $n\bar{b}$ ; graduer l'axe des ordonnées autour de cette valeur (par ex. à ±3√n σ).

#### Solution
Pour $n = 2500$ : moyenne par canal $n\bar{b} = 2500 \times 10 = 25\,000$ ; écart-type $\sqrt{n}\,\sigma = 50 \times 5 = 250$.

Allure : bande horizontale « plate » centrée sur 25 000, fluctuations typiques ±250 (±750 à 3σ) ; axe des ordonnées gradué dans la partie utile, par exemple 24 000 – 26 000.

```text
x_k
25750 ┤  ···  · ··  ·· ·   ··  · ··  ·  ·· ·   ··  ·
25000 ┼────────────────────────────────────────────────── moyenne n·b̄ = 25 000
24250 ┤ ··  ·  ·· ·  ·  ··  ·· ·  ·  ··  · ·· ·  ·
      └────┬────┬────┬────┬────┬────┬────┬────┬──→ k
          1   20   40   60   80  100  111
      écart-type √n σ = 250 (bande utile ≈ 24 250 – 25 750 à 3σ)
```

### Q14
> [!INDICATION]
> Sur une acquisition unique, comparer l'amplitude du signal ($s_p = 1$) à l'écart-type du bruit ($\sigma = 5$) : le signal est-il visible ?

> [!INDICATION]
> Après 2500 sommations, le signal vaut $n s_p$ sur les canaux 34 et 67 ; comparer-le au bruit résiduel $\sqrt{n}\,\sigma$ : de combien d'écarts-types le pic dépasse-t-il le fond ?

#### Solution
**Acquisition unique** : sur les canaux 34 et 67, la valeur est $1 + (10 \pm 5) = 11 \pm 5$, indiscernable du bruit $10 \pm 5$ des autres canaux ($1 \ll 5$) : **signal non détectable**.

**Après 2500 sommations** : les canaux 34 et 67 valent $25\,000 + 2500 = 27\,500$, le fond reste à $25\,000 \pm 250$ ; les pics dépassent le bruit de $2500/250 = 10\,\sigma$ : **signal nettement détectable**.

```text
x_k
27500 ┤            ▲                              ▲
      ┤            █                              █
25000 ┼──────────────────────────────────────────────────────
      └────┬────┬────┬────┬────┬────┬────┬────┬──→ k
          1   20   34   40   60   67   80  100  111
      pics de hauteur 2500 au-dessus de 25 000 aux canaux 34 et 67
```

> [!METHODE]
> L'effet de moyenne améliore le RSB en $\sqrt{n}$ : signal sommé $n s_p$, bruit $\sqrt{n}\,\sigma$. C'est pourquoi on intègre longtemps (ou on refroidit pour diminuer $\sigma$, cf. II.B).

### Q15
> [!INDICATION]
> Écrire le rapport signal/bruit après n acquisitions : $\frac{n s_p}{\sqrt{n}\,\sigma} = \sqrt{n}\, s_p/\sigma$, et écrire la condition « le signal dépasse le bruit » (ou k fois le bruit).

#### Solution
Le signal émerge quand $\sqrt{n}\, s_p/\sigma \gtrsim 1$ (ou $\gtrsim k$ pour une détection à $k$ écarts-types) :

$$\boxed{n \gtrsim \left(\frac{\sigma}{s_p}\right)^2}$$

et $n \gtrsim k^2(\sigma/s_p)^2$ à $k\,\sigma$. Avec $\sigma = 5$, $s_p = 1$ : $n \approx 25$ acquisitions au minimum (625 pour 5σ). **Réduire $\sigma$ (par exemple en refroidissant) diminue fortement la durée d'intégration nécessaire**, d'où l'intérêt du refroidissement cryogénique.

**II.B — Refroidissement d'un capteur à bord d'un satellite**

### Q16
> [!INDICATION]
> Décrire le cycle d'un réfrigérateur dithirme : travail reçu $W$, chaleur $Q_f$ prélevée à la source froide $T_f$, chaleur cédée à la source chaude $T_c$. Appliquer les deux principes sur un cycle.

> [!INDICATION]
> Au maximum de réversibilité (égalité du second principe), éliminer $Q_c$ entre les deux principes pour trouver le COP maximal $\varepsilon = Q_f/W$.

#### Solution
Un réfrigérateur dithirme reçoit un travail $W > 0$ par cycle, prélève $Q_f > 0$ à la source froide ($T_f$) et cède $|Q_c|$ à la source chaude ($T_c > T_f$).

Premier principe sur un cycle ($\Delta U = 0$, $Q_c < 0$ en algébrique) :

$$W + Q_f + Q_c = 0$$

Second principe pour {fluide + thermostats} :

$$\Delta S_{\text{tot}} = -\frac{Q_f}{T_f} - \frac{Q_c}{T_c} \geq 0$$

À la réversibilité, $Q_c = -Q_f T_c/T_f$, d'où $W_{\min} = Q_f(T_c - T_f)/T_f$ et le **COP maximal (Carnot)** :

$$\boxed{\varepsilon_{\max} = \frac{Q_f}{W_{\min}} = \frac{T_f}{T_c - T_f}}$$

> [!PIEGE]
> Ne pas confondre le COP du réfrigérateur ($\varepsilon = Q_f/W$, qui peut dépasser 1) et le rendement d'un moteur thermique ($\eta = W/|Q_c| \leq 1$). Ici, plus $T_f$ est bas devant $T_c$, plus le COP est faible.

### Q17
> [!INDICATION]
> Appliquer $\varepsilon_{\max} = T_f/(T_c - T_f)$ à chaque étage, puis $P_{\text{élec,min}} = \dot{Q}_f/\varepsilon_{\max}$ (puissance frigorifique divisée par le COP).

#### Solution
Premier étage : $T_f = 20$ K, $T_c = 50$ K, $\dot{Q}_f = 1$ W :

$$\varepsilon_{\max} = \frac{20}{50-20} = \frac{2}{3}$$

$$\boxed{P_{\text{él,min}} = \frac{1\ \text{W}}{2/3} = 1{,}5\ \text{W}}$$

Deuxième étage : $T_f = 4$ K, $T_c = 20$ K, $\dot{Q}_f = 15$ mW :

$$\varepsilon_{\max} = \frac{4}{20-4} = \frac{1}{4}$$

$$\boxed{P_{\text{él,min}} = \frac{15\times10^{-3}\ \text{W}}{1/4} = 60\ \text{mW}}$$

### Q18
> [!INDICATION]
> Si la capacité thermique est constante, l'énergie thermique d'un corps à la température T est proportionnelle à T : la fraction évacuée entre $T_i$ et $T_f$ vaut $(T_i - T_f)/T_i$. Appliquer à la cuisine (≈ 300 K → ≈ 279 K), à l'étage 20 K (50 K → 20 K) et à l'étage 4 K (20 K → 4 K).

#### Solution
Fraction évacuée : $(T_i - T_f)/T_i$.

- Cuisine : $\frac{300 - 279}{300} = 7\ \%$ ✓ (les ≈ 7 % annoncés) ;
- étage à 20 K : $\frac{50 - 20}{50} = 60\ \%$ ✓ ;
- étage à 4 K : $\frac{20 - 4}{20} = 80\ \%$ ✓.

**Les trois valeurs annoncées sont bien vérifiées.** Physiquement, refroidir de 50 K à 4 K exige d'extraire 92 % de l'énergie thermique initiale, d'où le coût cryogénique.

### Q19
> [!INDICATION]
> Dans le diagramme (T,P), la courbe liquide-gaz est la courbe de vapeur saturante, croissante, bornée par le point critique. L'hélium bout si la pression extérieure est inférieure à $P_{\text{sat}}(T)$.

> [!INDICATION]
> Température contrôlée = pression contrôlée au-dessus du liquide (pompe régulée) : $T = T_{\text{sat}}(P)$. En circuit fermé, il manque le compresseur, le condenseur et le détendeur.

#### Solution
La courbe d'équilibre liquide-gaz (vapeur saturante $P_{\text{sat}}(T)$) est croissante depuis le point triple jusqu'au **point critique** $(T_c, P_c)$.

L'hélium du serpentin **se vaporise parce que la pression maintenue au-dessus du liquide par la pompe est inférieure à $P_{\text{sat}}$ à la température du liquide** : il bout, prélève sa chaleur latente de vaporisation $L_v$ à l'instrument et le refroidit.

Pour une **température contrôlée** du mélange liquide-gaz, on règle la pression au-dessus du liquide (manostat + pompe) : la température vaut alors $T_{\text{sat}}(P)$ sur la courbe de saturation.

En **circuit fermé**, il faudrait ajouter un **compresseur**, un **condenseur** (rejet de chaleur vers la source chaude, liquéfaction de l'hélium) et un **détendeur** : c'est la boucle de compression de vapeur d'un réfrigérateur mécanique.

## Partie III — Transmission d'un signal bruité

Cette partie modélise l'atténuation d'une ligne (Q20–Q21) puis le bruit ajouté par une cascade d'instruments (Q22–Q24). **Rappels de cours** : $P_{\text{db}} = 10\log_{10} P$ (P en W), $R_{\text{db}} = 10\log_{10}(P/P_B)$ ; un modèle d'absorption locale proportionnelle à $P(x)dx$ conduit à une décroissance exponentielle de la puissance ; le facteur de bruit $F = R_{E,\text{db}} - R_{S,\text{db}}$ mesure la dégradation du RSB par un quadripôle de gain $\gamma$.

**III.A — Atténuation de R par un câble de transmission**

### Q20
> [!INDICATION]
> Écrire le bilan de puissance sur un élément de longueur $dx$ : $-dP = \alpha P(x)\,dx$. Résoudre l'équation différentielle.

> [!INDICATION]
> Passer en décibels : $10\log_{10}$ transforme le facteur $e^{-\alpha\ell}$ en un terme additif $-\lambda$.

#### Solution
Modèle : la puissance absorbée dans $[x, x+dx]$ vaut $\alpha P(x)\,dx$, d'où :

$$-dP = \alpha\, P(x)\, dx$$

$$\frac{dP}{dx} = -\alpha P \quad\Longrightarrow\quad P(x) = P_E\, e^{-\alpha x}$$

Après la longueur $\ell$ : $P_S = P_E e^{-\alpha\ell}$. En décibels :

$$P_{S,\text{db}} = 10\log_{10} P_S = P_{E,\text{db}} - 10\log_{10}(e)\, \alpha\ell$$

$$\boxed{P_{S,\text{db}} = P_{E,\text{db}} - \lambda}$$

avec

$$\boxed{\lambda = 10\log_{10}(e)\, \alpha\, \ell \approx 4{,}34\, \alpha\, \ell}$$

> [!METHODE]
> En décibels, les atténuations s'ajoutent et les gains se retranchent : c'est ce qui rend le bilan de liaison rapide.

### Q21
> [!INDICATION]
> Le signal en sortie vaut $P_E 10^{-\lambda/10}$ ; diviser par la puissance de bruit $P_B$ pour obtenir $R_S$, puis passer en dB.

> [!INDICATION]
> Condition d'utilisation : $R_{S,\text{db}}$ au-dessus du seuil du récepteur. Pour les grandes distances : répéteurs échelonnés, puissance d'émission plus forte, ou ligne moins atténuante.

#### Solution
$R_S = P_S/P_B = R_E\, 10^{-\lambda/10}$, donc :

$$\boxed{R_{S,\text{db}} = R_{E,\text{db}} - \lambda}$$

Le signal de sortie est utilisable si $R_{S,\text{db}}$ dépasse le seuil de sensibilité du récepteur (au minimum $R_S > 1$, soit $R_{S,\text{db}} > 0$ dB ; en pratique bien davantage). Pour les grandes distances sur une ligne imposée : **répéteurs (amplificateurs) échelonnés le long de la ligne** — chacun restaure le niveau mais ajoute son bruit (III.B) — ou émission plus puissante, ou câble moins atténuant.

**III.B — Transmission du bruit par une chaîne d'équipements**

### Q22
> [!INDICATION]
> Partir de $F = R_{E,\text{db}} - R_{S,\text{db}} = 10\log_{10}\frac{P_E/P_{BE}}{P_S/P_{BS}}$ avec $P_S = \gamma P_E$ ; isoler $P_{BS}$.

#### Solution
Avec $P_S = \gamma P_E$ :

$$F = 10\log_{10}\frac{P_E/P_{BE}}{\gamma P_E/P_{BS}} = 10\log_{10}\frac{P_{BS}}{\gamma P_{BE}}$$

$$\boxed{P_{BS} = f\, \gamma\, P_{BE}}$$

avec

$$\boxed{f = 10^{F/10}}$$

$F > 0$ donc $f > 1$ : le quadripôle ajoute nécessairement du bruit (son bruit propre s'ajoute au bruit amplifié).

### Q23
> [!INDICATION]
> Utiliser la récurrence de l'énoncé avec la condition d'auto-alimentation $P_{S1} = P_{BS1} = f_1\gamma_1 P_{BE}$, et $P_{BS2} = f_2\gamma_2 P_{BE}$ ; factoriser par $\gamma_{12} = \gamma_1\gamma_2$.

#### Solution
$P_{S1} = f_1\gamma_1 P_{BE}$, puis :

$$P_{S2} = \gamma_2(P_{S1} - P_{BE}) + P_{BS2} = \gamma_2(f_1\gamma_1 - 1)P_{BE} + f_2\gamma_2 P_{BE}$$

$$P_{S2} = \gamma_1\gamma_2 P_{BE}\left(f_1 + \frac{f_2 - 1}{\gamma_1}\right)$$

L'instrument équivalent, de couple $(\gamma_{12}, f_{12})$ avec $\gamma_{12} = \gamma_1\gamma_2$, vérifie $P_{S2} = f_{12}\gamma_{12} P_{BE}$, donc :

$$\boxed{f_{12} = f_1 + \frac{f_2 - 1}{\gamma_1}}$$

### Q24
> [!INDICATION]
> Itérer la relation de Q23 : $f_{13} = f_{12} + (f_3-1)/\gamma_{12}$, et généraliser par récurrence à n étages.

> [!INDICATION]
> Interpréter : quel étage contribue sans être divisé par un gain ? Lequel faut-il choisir avec soin ?

#### Solution
Par récurrence :

$$f_{13} = f_{12} + \frac{f_3 - 1}{\gamma_{12}}, \qquad \gamma_{13} = \gamma_3\gamma_{12}$$

et à n étages, la **loi de Friis** :

$$\boxed{f_{1n} = f_1 + \sum_{k=2}^{n} \frac{f_k - 1}{\gamma_1\gamma_2\cdots\gamma_{k-1}}}$$

Chaque $f_k$ ($k \geq 2$) est divisé par le gain de tous les étages précédents : **c'est le premier amplificateur qui détermine la qualité de la chaîne** — il doit avoir le plus faible facteur de bruit (et un gain suffisant pour « masquer » le bruit des étages suivants).

> [!METHODE]
> Conséquence pratique : en réception radio/satellite, on place en tête de chaîne un amplificateur faible bruit (LNA) à fort gain ; le bruit des étages suivants est alors négligeable devant celui du premier.

## Partie IV — Exemple de bruit thermique élémentaire

Cette dernière partie relie la fluctuation de tension aux bornes d'un condensateur au théorème d'équipartition. **Rappels de cours** : l'énergie d'un condensateur est $E_C = \frac{1}{2}C u^2$ ; le théorème d'équipartition attribue $\frac{1}{2}k_B T$ par degré de liberté quadratique en moyenne.

### Q25
> [!INDICATION]
> Écrire $u = U + b$ avec $\langle b\rangle = 0$, développer $\langle u^2\rangle$, puis moyenner $E_C = \frac{1}{2}C u^2$.

#### Solution
$\langle u^2\rangle = \langle (U+b)^2\rangle = U^2 + 2U\langle b\rangle + \langle b^2\rangle = U^2 + \sigma_b^2$, donc :

$$\boxed{\langle E_C\rangle = \frac{1}{2}C\left(U^2 + \sigma_b^2\right)}$$

Le bruit ajoute un terme $\frac{1}{2}C\sigma_b^2$ à l'énergie moyenne.

### Q26
> [!INDICATION]
> Le degré de liberté quadratique $\frac{1}{2}C b^2$ a pour énergie moyenne $\frac{1}{2}k_B T$ (équipartition) : en déduire $\sigma_b$.

> [!INDICATION]
> Commenter la dépendance en $C$, puis calculer pour $C = 47$ nF à température ambiante (290 K).

#### Solution
Équipartition sur le degré de liberté $\frac{1}{2}C b^2$ :

$$\frac{1}{2}C\,\sigma_b^2 = \frac{1}{2}k_B T$$

$$\boxed{\sigma_b = \sqrt{\frac{k_B T}{C}}}$$

$\sigma_b$ varie en $1/\sqrt{C}$ : **plus la capacité est grande, plus la fluctuation de tension est faible** (l'énergie thermique $\frac{1}{2}k_B T$ étant fixée, une grande capacité la « dilue » en une petite tension).

Application numérique ($C = 47\times10^{-9}$ F, $T = 290$ K) :

$$\sigma_b = \sqrt{\frac{1{,}38\times10^{-23}\times 290}{47\times10^{-9}}} \approx 2{,}9\times10^{-7}\ \text{V}$$

$$\boxed{\sigma_b \approx 0{,}3\ \mu\text{V}}$$

C'est un bruit de tension très faible (quelques centaines de nanovolts), typique du bruit thermique d'un condensateur à température ambiante.

> [!PIEGE]
> Ne pas écrire $\sigma_b = k_B T/C$ : le degré de liberté est quadratique en $b$, l'équipartition donne une énergie $\frac{1}{2}k_B T$, d'où la racine carrée. Et ne pas confondre fluctuation de tension $\sigma_b$ et fluctuation d'énergie.

## Bilan

**Méthodes à retenir**

- Mécanique céleste/gravitation : PFD en projection radiale dans le référentiel galiléen (ou « équilibre » attraction/centrifuge dans le référentiel tournant) → loi de Kepler $T^2 = 4\pi^2 r^3/(GM)$ ; théorème de Gauss → $g = GM/r^2$ hors d'une sphère ; pesanteur = champ gravitationnel − terme centrifuge $\omega^2 R$ à l'équateur ; vitesse de libération par bilan d'énergie $v_{\text{lib}} = \sqrt{2GM/R}$ (Q1–Q5).
- Atmosphère : retenir une espèce si $v_{\text{lib}} \gg \sigma_v = \sqrt{3RT/M}$ ; $v_{pp} = \sqrt{2RT/M} \approx 0{,}8\,\sigma_v$ (Q6–Q7).
- Vitesse radiale : $v_r = v_G + v\cos\theta$, $\delta f = fv/c$, $GE = \delta f c T/(2\pi f)$, $M_P \approx M_E GE/r$, $r = (GM_E T^2/4\pi^2)^{1/3}$ ; Soleil-Jupiter $\delta f/f \approx 4{,}2\times10^{-8}$ (Q9–Q12).
- Signal/bruit : moyenne de n acquisitions — signal $n s_p$, bruit $\sqrt{n}\sigma$, RSB en $\sqrt{n}$, détection pour $n \gtrsim (\sigma/s_p)^2$ (Q13–Q15).
- Cryogénie : COP de Carnot $\varepsilon_{\max} = T_f/(T_c-T_f)$ ; $P_{\text{élec}} = \dot{Q}_f/\varepsilon$ ; fraction d'énergie évacuée $(T_i-T_f)/T_i$ ; évaporation à $T_{\text{sat}}(P)$ réglée par la pression ; boucle fermée = compresseur + condenseur + détendeur (Q16–Q19).
- Lignes et cascades : $P_{S,\text{db}} = P_{E,\text{db}} - \lambda$, $\lambda = 10\log_{10}(e)\alpha\ell$ ; $R_{S,\text{db}} = R_{E,\text{db}} - \lambda$ ; $P_{BS} = f\gamma P_{BE}$ avec $f = 10^{F/10}$ ; **loi de Friis** $f_{1n} = f_1 + \sum_{k\geq2}(f_k-1)/(\gamma_1\cdots\gamma_{k-1})$, le premier étage fixe le bruit (Q20–Q24).
- Bruit thermique : $\langle E_C\rangle = \frac{1}{2}C(U^2+\sigma_b^2)$ ; équipartition $\sigma_b = \sqrt{k_B T/C} \approx 0{,}3\ \mu$V pour 47 nF à 290 K (Q25–Q26).

**Pré-requis à revoir** : référentiels galiléen/non galiléen et forces d'inertie, théorème de Gauss, énergie mécanique en gravitation, distribution de Maxwell, effet Doppler, deux principes de la thermodynamique et machines de Carnot, courbe de vapeur saturante, statistique d'une somme de variables aléatoires, décibels, équipartition.

**Questions classiques transposables à d'autres sujets** : Q1 (Kepler), Q3 (Gauss), Q5 (vitesse de libération), Q7 (vitesse quadratique moyenne d'un gaz), Q9–Q11 (Doppler et barycentre), Q13–Q15 (moyenne et RSB en $\sqrt{n}$), Q16–Q17 (COP de Carnot), Q20–Q21 (atténuation en dB), Q23–Q24 (Friis), Q26 (bruit thermique d'un condensateur).

**Limites** : figures 1–4 de l'énoncé non exploitables en texte — méthodes données, vitesses de Maxwell recalculées théoriquement (cohérentes avec la légende « 80 % »), allures de graphes décrites ; détail dans la revue.

# Mines-Ponts MP — Physique 2 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Physique II (durée 3 h, calculatrice autorisée) du concours Mines-Ponts, filière MP, session 2016. Le sujet, intitulé « Détection des exoplanètes », comporte **26 questions en quatre parties** :

- **Partie I — Fascinantes exoplanètes** (Q1–Q12) : troisième loi de Kepler et gravitation (masse, champ, pesanteur, vitesse de libération d'une planète fictive), retenue d'une atmosphère (distribution de Maxwell des vitesses), détection par la méthode de la vitesse radiale (effet Doppler) ;
- **Partie II — Détection d'un signal faible** (Q13–Q19) : effet de moyenne sur n acquisitions et rapport signal/bruit, réfrigérateur ditherme et refroidissement cryogénique (satellite Planck), évaporation de l'hélium liquide ;
- **Partie III — Transmission d'un signal bruité** (Q20–Q24) : atténuation en décibels dans une ligne, facteur de bruit d'un quadripôle, formule de Friis pour une cascade d'amplificateurs ;
- **Partie IV — Exemple de bruit thermique élémentaire** (Q25–Q26) : fluctuations de tension aux bornes d'un condensateur et théorème d'équipartition.

**Limite de la source** : les figures 1 à 4 de l'énoncé (distributions de vitesses, géométrie étoile-planète, acquisitions de bruit, chaîne d'instruments) sont des images sans texte exploitable. Lorsqu'une question s'y appuie, la méthode est donnée et la réponse déductible du texte est indiquée ; la limite est signalée dans la revue.

## Partie I — Fascinantes exoplanètes

**I.A — Une loi fondamentale**

### Q1
#### Solution
Schéma (vue de dessus) :

```text
        E (étoile, fixe, masse M_E)
        |
        | r_P
        |
        P ---> v_P   orbite circulaire de période T_P, vitesse angulaire ω = 2π/T_P
```

Deux référentiels permettent de comprendre le mot « équilibre » de la citation :

- le **référentiel de Copernic (héliocentrique), galiléen** : comme $M_E \gg M_P$, E est fixe et P est animé d'un mouvement circulaire uniforme, d'accélération centripète $r_P\omega^2$ ;
- le **référentiel tournant lié à P (non galiléen)** : P y est au repos, et l'« équilibre » est la compensation de l'attraction gravitationnelle par la force d'inertie d'entraînement (force « centrifuge »).

Dans le référentiel galiléen, la seule action sur P est l'attraction de E ; en projection sur la direction radiale :

$$M_P\, r_P\, \omega^2 = \frac{G M_E M_P}{r_P^2}$$

avec $\omega = 2\pi/T_P$, d'où la **troisième loi de Kepler** :

$$\boxed{T_P^2 = \frac{4\pi^2 r_P^3}{G M_E}}$$

### Q2
#### Solution
L'orbite équatoriale basse a pour rayon $r = R_P + h = 5100\ \text{km} = 5{,}10\times10^6\ \text{m}$ et pour période $T = 2{,}00\ \text{h} = 7{,}20\times10^3\ \text{s}$. D'après la troisième loi de Kepler (Q1) appliquée à cette orbite autour de la planète :

$$M_P = \frac{4\pi^2 r^3}{G T^2}$$

$$\boxed{M_P = \frac{4\pi^2 (5{,}10\times10^6)^3}{6{,}67\times10^{-11} \times (7{,}20\times10^3)^2} \approx 1{,}51\times10^{24}\ \text{kg}}$$

Densité moyenne de la planète :

$$\bar{\rho} = \frac{3 M_P}{4\pi R_P^3} \approx 2{,}9\times10^3\ \text{kg}\cdot\text{m}^{-3}$$

à comparer à $5{,}5\times10^3\ \text{kg}\cdot\text{m}^{-3}$ pour la Terre.

Test de la structure « comparable à la Terre » : un noyau métallique de densité $\rho_c = 10^4\ \text{kg}\cdot\text{m}^{-3}$ et de rayon $R_c = 0{,}5\,R_T \approx 3{,}19\times10^6\ \text{m}$ ($R_T = 6{,}37\times10^6$ m) aurait à lui seul la masse

$$M_c = \rho_c\, \frac{4\pi R_c^3}{3} \approx 1{,}36\times10^{24}\ \text{kg}$$

soit environ 90 % de $M_P$. La masse restante pour le manteau serait $M_P - M_c \approx 1{,}6\times10^{23}$ kg, répartie dans le volume $\frac{4\pi}{3}(R_P^3 - R_c^3) \approx 3{,}9\times10^{20}\ \text{m}^3$, soit une densité de manteau d'environ $4\times10^2\ \text{kg}\cdot\text{m}^{-3}$, inférieure à celle de l'eau : physiquement absurde. Même avec un manteau rocheux minimal ($\rho \approx 3\times10^3\ \text{kg}\cdot\text{m}^{-3}$), la masse totale atteindrait $\approx 2{,}5\times10^{24}$ kg, bien supérieure à $M_P$.

**Conclusion : non, une planète de densité moyenne 2,9 g/cm³ ne peut pas posséder un noyau métallique de densité 10 représentant 50 % de son rayon ; sa structure n'est pas comparable à celle de la Terre.**

### Q3
#### Solution
**Théorème de Gauss pour la gravitation** : pour toute surface fermée $S$,

$$\oint_S \vec{g}\cdot d\vec{S} = -4\pi G\, M_{\text{int}}$$

Par symétrie sphérique, $\vec{g} = g(r)\,\vec{e_r}$ ; pour une sphère de rayon $r \geq R_P$ centrée sur la planète :

$$g(r)\, 4\pi r^2 = -4\pi G M_P$$

$$\boxed{\vec{g}(R_P) = -\frac{G M_P}{R_P^2}\,\vec{e_r} \approx -4{,}04\ \text{m}\cdot\text{s}^{-2}\ \vec{e_r}}$$

### Q4
#### Solution
Dans le référentiel planétocentrique tournant (non galiléen), l'accélération de la pesanteur $\vec{g}_p$ (accélération d'un corps au repos par rapport à la planète) diffère du champ gravitationnel $\vec{g}$ par l'accélération d'entraînement due à la rotation propre :

$$\vec{g}_p = \vec{g} - \vec{\omega}\wedge(\vec{\omega}\wedge\vec{r})$$

Aux pôles, le terme d'entraînement est nul :

$$\boxed{g_{\text{pôle}} = \frac{G M_P}{R_P^2} \approx 4{,}04\ \text{m}\cdot\text{s}^{-2}}$$

À l'équateur, avec $\omega = 2\pi/t_P$ et $t_P = 19\ \text{h}\ 30 = 7{,}02\times10^4\ \text{s}$ :

$$\omega^2 R_P = \left(\frac{2\pi}{7{,}02\times10^4}\right)^2 \times 5{,}0\times10^6 \approx 4{,}0\times10^{-2}\ \text{m}\cdot\text{s}^{-2}$$

$$\boxed{g_{\text{équateur}} = \frac{G M_P}{R_P^2} - \omega^2 R_P \approx 4{,}00\ \text{m}\cdot\text{s}^{-2}}$$

L'écart relatif vaut $\omega^2 R_P / g \approx 1{,}0\times10^{-2}$, soit **environ 1 %**.

Mesure au lycée par chute libre filmée : pour une chute de hauteur $h$, la durée est $t = \sqrt{2h/g}$, donc $\Delta g/g \approx 2\Delta t/t$. Mesurer $\Delta g/g = 1\,\%$ exige $\Delta t/t \approx 0{,}5\,\%$. Pour $h \approx 1{,}5$ m ($t \approx 0{,}86$ s), il faut $\Delta t \approx 4$ ms : une caméra standard du lycée (25–30 images/s, trame de 33–40 ms) est **insuffisante** ; une caméra rapide (≈ 240 images/s, trame ≈ 4 ms) est à la limite, avec un traitement soigné. **Conclusion : non en routine avec le dispositif vidéo du lycée, marginal en vidéo rapide.** Autres dispositifs proposés : pendule de grande longueur en comptant un grand nombre de périodes ($T^2 \propto 1/g$), machine d'Atwood, accéléromètre de précision, dynamomètre de précision comparant les poids apparents, gravimètre absolu à chute libre et interférométrie laser.

### Q5
#### Solution
Bilan d'énergie mécanique entre la surface ($r = R_P$, vitesse $v$) et l'infini ($r \to \infty$, vitesse nulle à la limite de la libération) :

$$\frac{1}{2} m v_{\text{lib}}^2 - \frac{G M_P m}{R_P} = 0$$

$$\boxed{v_{\text{lib}} = \sqrt{\frac{2 G M_P}{R_P}}}$$

$$v_{\text{lib}} = \sqrt{2 \times 4{,}04 \times 5{,}0\times10^6} \approx 6{,}36\times10^3\ \text{m}\cdot\text{s}^{-1}$$

$$\boxed{v_{\text{lib}} \approx 6{,}4\ \text{km}\cdot\text{s}^{-1}}$$

### Q6
#### Solution
La vitesse de libération $v_{\text{lib}} \approx 6{,}4\ \text{km}\cdot\text{s}^{-1}$ est très grande devant les vitesses thermiques à 290 K. D'après la figure 1 (cohérente avec la distribution de Maxwell, Q7), la vitesse la plus probable vaut $v_{pp} = \sqrt{2RT/M}$ : environ 0,33 km/s pour 44 g/mol (CO₂), 0,39 km/s pour 32 g/mol (O₂), 0,52 km/s pour 18 g/mol (H₂O) et 1,1 km/s pour 4 g/mol (He). Même à plusieurs écarts-types, les vitesses moléculaires restent très inférieures à 6,4 km/s.

La fraction des molécules plus rapides que $v_{\text{lib}}$ est de l'ordre de $\exp\!\left(-M v_{\text{lib}}^2/(2RT)\right)$ : négligeable pour O₂, CO₂, H₂O (exposant ≈ 270 pour O₂), très faible mais non nulle pour He (exposant ≈ 34).

**Conclusion : la planète peut retenir une atmosphère contenant les mêmes espèces que celle de la Terre (N₂, O₂, CO₂, H₂O) ; seuls les gaz très légers (H₂, He) s'échappent sur les temps géologiques.**

### Q7
#### Solution
Par molécule, l'énergie cinétique moyenne sur trois degrés de liberté vaut $\frac{1}{2}m\langle v^2\rangle = \frac{3}{2}k_B T$, avec $m = M/N_A$ et $R = N_A k_B$ :

$$\langle v^2\rangle = \frac{3RT}{M}$$

$$\boxed{\sigma_v = \sqrt{\langle v^2\rangle} = \sqrt{\frac{3RT}{M}}}$$

Pour le dioxygène ($M = 32\ \text{g}\cdot\text{mol}^{-1} = 0{,}032\ \text{kg}\cdot\text{mol}^{-1}$) à $T = 290$ K, avec $R = 8{,}314\ \text{J}\cdot\text{mol}^{-1}\cdot\text{K}^{-1}$ :

$$\sigma_v = \sqrt{\frac{3 \times 8{,}314 \times 290}{0{,}032}} \approx 4{,}75\times10^2\ \text{m}\cdot\text{s}^{-1}$$

Cohérence avec la figure 1 : la vitesse la plus probable est $v_{pp} = \sqrt{2RT/M} \approx 0{,}39\ \text{km}\cdot\text{s}^{-1}$, soit $v_{pp}/\sigma_v = \sqrt{2/3} \approx 0{,}82$, c'est-à-dire environ **80 % de la vitesse quadratique moyenne**, comme annoncé sur la figure ; le maximum de la courbe « 32 g/mol » se lit bien vers 0,4 km/s.

**I.C — Détection d'une exoplanète depuis la Terre**

### Q8
#### Solution
Séparation angulaire de Jupiter et du Soleil vus depuis le voisinage de 51-Pégase, à $D = 42$ a.l. $= 42 \times 9{,}46\times10^{15}\ \text{m} \approx 3{,}97\times10^{17}$ m :

$$\theta = \frac{a_J}{D} = \frac{7{,}78\times10^{11}}{3{,}97\times10^{17}} \approx 2{,}0\times10^{-9}\ \text{rad}$$

Pouvoir séparateur du télescope de l'OHP ($d = 1{,}93$ m), limité par la diffraction en lumière visible ($\lambda \approx 550$ nm) :

$$\theta_{\text{lim}} = \frac{1{,}2\,\lambda}{d} \approx \frac{1{,}2 \times 5{,}5\times10^{-7}}{1{,}93} \approx 3{,}4\times10^{-7}\ \text{rad}$$

On a $\theta_{\text{lim}}/\theta \approx 170$ : **non, le télescope de l'OHP ne permettrait pas de séparer Jupiter du Soleil depuis 51-Pégase** (il faudrait une pupille environ 170 fois plus grande, ou un interféromètre).

Au-delà de la limite de résolution, l'obstacle majeur est le **contraste photométrique** : en lumière visible réfléchie, l'étoile est environ $10^9$ à $10^{10}$ fois plus brillante que la planète, qui reste noyée dans la tache de diffraction de l'étoile et dans la lumière parasite (fond zodiacal, etc.).

### Q9
#### Solution
La vitesse radiale de E par rapport à O est la projection de $\vec{v_G} + \vec{v}$ sur la ligne de visée (direction OG) :

$$v_r = v_G + v\cos\theta$$

L'effet Doppler donne $|\Delta f|/f = |v_r|/c$. Comme $v_G > v$, les valeurs extrêmes de $|v_r|$ sont $v_G + v$ et $v_G - v$, donc :

$$\delta f = \frac{1}{2}\left(\frac{f(v_G+v)}{c} - \frac{f(v_G-v)}{c}\right)$$

$$\boxed{\delta f = \frac{f\,v}{c}}$$

### Q10
#### Solution
$\Delta f(t)$ varie sinusoïdalement avec $\theta = 2\pi t/T$ : le suivi temporel du décalage Doppler de la lumière de l'étoile fournit directement la **période $T$** de révolution (lecture de la période du signal, ou pic à $1/T$ sur son spectre de Fourier).

Cette méthode a d'abord révélé des planètes très proches de leur étoile parce que l'amplitude $\delta f = fv/c$ y est maximale : pour une planète donnée, $v = 2\pi GE/T$ augmente quand $T$ diminue (planètes « chaudes » : période de quelques jours, $v$ de dizaines de m/s), et la période courte s'observe en quelques semaines seulement.

Rayon de l'orbite de E autour de G : $v = 2\pi GE/T$ et $\delta f = fv/c$, donc

$$\boxed{GE = \frac{\delta f\, c\, T}{2\pi f}}$$

### Q11
#### Solution
Barycentre G : $M_E\,GE = M_P\,GP$ et $r = GE + GP$. Avec $M_E \gg M_P$ : $GP \approx r$ et

$$M_P \approx \frac{M_E\, GE}{r}$$

La troisième loi de Kepler appliquée au couple, de masse totale $\approx M_E$ :

$$T^2 = \frac{4\pi^2 r^3}{G M_E}$$

$$\boxed{GP \approx r = \left(\frac{G M_E T^2}{4\pi^2}\right)^{1/3}}$$

$$\boxed{M_P \approx M_E\, GE \left(\frac{4\pi^2}{G M_E T^2}\right)^{1/3}}$$

### Q12
#### Solution
Pour le couple Soleil-Jupiter, la vitesse du Soleil autour du barycentre vaut $v_S = 2\pi GE/T_J$ avec $GE = (M_J/M_S)\,a_J$ :

$$GE = \frac{1{,}90\times10^{27}}{1{,}99\times10^{30}} \times 7{,}78\times10^{11} \approx 7{,}43\times10^8\ \text{m}$$

$$v_S = \frac{2\pi \times 7{,}43\times10^8}{4335 \times 86400} \approx 12{,}5\ \text{m}\cdot\text{s}^{-1}$$

$$\boxed{\frac{\delta f}{f} = \frac{v_S}{c} \approx \frac{12{,}5}{3{,}00\times10^8} \approx 4{,}2\times10^{-8}}$$

Il faudrait mesurer un décalage relatif de fréquence de l'ordre de $4\times10^{-8}$ (à 500 nm, $\Delta\lambda \approx 2\times10^{-5}$ nm) : une précision extrême, d'où la difficulté de la mesure.

## Partie II — Détection d'un signal faible

**II.A — Extraction d'un signal faible du bruit par effet de moyenne**

### Q13
#### Solution
Après $n = 2500$ acquisitions de bruit seul : la valeur moyenne par canal vaut $n\bar{b} = 2500 \times 10 = 25\,000$ et l'écart-type vaut $\sqrt{n}\,\sigma = 50 \times 5 = 250$.

Allure du graphe : une bande horizontale « plate » centrée sur 25 000, avec des fluctuations d'amplitude typique ±250 (±750 à 3σ) ; l'axe des ordonnées est gradué dans sa partie utile, par exemple de 24 000 à 26 000.

```text
x_k
25750 ┤  ···  · ··  ·· ·   ··  · ··  ·  ·· ·   ··  ·
25000 ┼────────────────────────────────────────────────── moyenne n·b̄ = 25 000
24250 ┤ ··  ·  ·· ·  ·  ··  ·· ·  ·  ··  · ·· ·  ·
      └────┬────┬────┬────┬────┬────┬────┬────┬──→ k
          1   20   40   60   80  100  111
      écart-type √n σ = 250 autour de la moyenne (bande utile ≈ 24 250 – 25 750 à 3σ)
```

### Q14
#### Solution
**Une seule acquisition** : sur les canaux 34 et 67, la valeur mesurée est $s_p + b_k = 1 + (10 \pm 5)$, soit $11 \pm 5$, indiscernable du bruit $10 \pm 5$ des autres canaux : **signal non détectable**.

**Après 2500 sommations canal par canal** : les canaux 34 et 67 valent $25\,000 + 2500 = 27\,500$, tandis que le bruit des autres canaux reste dans $25\,000 \pm 250$ : les deux pics dépassent le bruit de $2500/250 = 10$ écarts-types. **Le signal est devenu nettement détectable.**

```text
x_k
27500 ┤            ▲                              ▲
      ┤            █                              █
25000 ┼──────────────────────────────────────────────────────
      └────┬────┬────┬────┬────┬────┬────┬────┬──→ k
          1   20   34   40   60   67   80  100  111
      pics de hauteur 2500 au-dessus de 25 000 aux canaux 34 et 67
```

### Q15
#### Solution
Le signal sommé $n s_p$ émerge du bruit résiduel $\sqrt{n}\,\sigma$ lorsque le rapport signal/bruit $\frac{n s_p}{\sqrt{n}\,\sigma} = \sqrt{n}\, s_p/\sigma$ atteint l'ordre de l'unité (ou un seuil $k$ fixé pour une détection sûre) :

$$\boxed{n \gtrsim \left(\frac{\sigma}{s_p}\right)^2}$$

et $n \gtrsim k^2 (\sigma/s_p)^2$ pour une détection à $k$ écarts-types. Avec $\sigma = 5$ et $s_p = 1$ : $n \approx 25$ acquisitions au minimum (625 pour 5σ).

**II.B — Refroidissement d'un capteur à bord d'un satellite**

### Q16
#### Solution
Un réfrigérateur dithirme décrit un cycle au cours duquel il **reçoit un travail** $W > 0$, **prélève une chaleur** $Q_f > 0$ à la source froide (température $T_f$) et **cède une chaleur** $|Q_c|$ à la source chaude (température $T_c > T_f$).

Premier principe appliqué au fluide sur un cycle ($\Delta U = 0$, $Q_c < 0$ en convention algébrique) :

$$W + Q_f + Q_c = 0$$

Second principe appliqué à l'ensemble {fluide + deux thermostats} :

$$\Delta S_{\text{tot}} = -\frac{Q_f}{T_f} - \frac{Q_c}{T_c} \geq 0$$

À la réversibilité (égalité), $Q_c = -Q_f T_c/T_f$, d'où le travail minimal $W_{\min} = Q_f (T_c - T_f)/T_f$. L'efficacité maximale (coefficient de performance) du réfrigérateur :

$$\boxed{\varepsilon_{\max} = \frac{Q_f}{W_{\min}} = \frac{T_f}{T_c - T_f}}$$

### Q17
#### Solution
Premier étage (source chaude 50 K, source froide 20 K, puissance frigorifique 1 W) :

$$\varepsilon_{\max} = \frac{20}{50-20} = \frac{2}{3}$$

$$\boxed{P_{\text{él,min}} = \frac{1\ \text{W}}{2/3} = 1{,}5\ \text{W}}$$

Deuxième étage (20 K → 4 K, puissance frigorifique 15 mW) :

$$\varepsilon_{\max} = \frac{4}{20-4} = \frac{1}{4}$$

$$\boxed{P_{\text{él,min}} = \frac{15\times10^{-3}\ \text{W}}{1/4} = 6{,}0\times10^{-2}\ \text{W} = 60\ \text{mW}}$$

### Q18
#### Solution
En supposant la capacité thermique constante, l'énergie thermique d'un corps à la température $T$ est proportionnelle à $T$ ; la fraction de cette énergie évacuée en refroidissant de $T_i$ à $T_f$ vaut $(T_i - T_f)/T_i$.

- Réfrigérateur de cuisine : contenu refroidi d'environ 300 K à 279 K (≈ 6 °C) : $\frac{300-279}{300} = 7\ \%$ ✓ (les ~7 % annoncés).
- Étage à 20 K : refroidi de 50 K à 20 K : $\frac{50-20}{50} = 60\ \%$ ✓.
- Étage à 4 K : refroidi de 20 K à 4 K : $\frac{20-4}{20} = 80\ \%$ ✓.

**Les trois valeurs annoncées sont bien vérifiées par le calcul.**

### Q19
#### Solution
Dans le diagramme $(T, P)$, la **courbe d'équilibre liquide-gaz** (courbe de vapeur saturante $P_{\text{sat}}(T)$) est croissante depuis le point triple et s'arrête au **point critique** $(T_c, P_c)$ ; sous le point triple se trouve la courbe de sublimation solide-gaz.

L'hélium circulant dans le serpentin en contact avec l'instrument **se vaporise parce que la pression maintenue au-dessus du liquide (par pompage) est inférieure à la pression de vapeur saturante à la température du liquide** : le liquide bout alors à cette température et absorbe sa chaleur latente de vaporisation $L_v$ à l'instrument, qu'il refroidit.

Pour obtenir une **température contrôlée** du mélange liquide-gaz, on règle la pression au-dessus du liquide (pompe + vanne/manostat) : la température s'ajuste alors sur la courbe de saturation, $T = T_{\text{sat}}(P)$.

Si l'hélium circulait en **circuit fermé**, il faudrait compléter l'installation par un **compresseur** (qui remonte la vapeur à haute pression et haute température), un **condenseur** (échangeur qui cède la chaleur à la source chaude, où l'hélium se liquéfie), et un **détendeur** (détente du liquide avant l'évaporateur) : c'est la boucle de compression de vapeur d'un réfrigérateur mécanique classique.

## Partie III — Transmission d'un signal bruité

**III.A — Atténuation de R par un câble de transmission**

### Q20
#### Solution
Modèle usuel : la puissance absorbée par la ligne dans un élément de longueur $dx$ est proportionnelle au produit $P(x)\,dx$ :

$$-dP = \alpha\, P(x)\, dx$$

$$\frac{dP}{dx} = -\alpha P \quad\Longrightarrow\quad P(x) = P_E\, e^{-\alpha x}$$

Après une longueur $\ell$ entre l'entrée E et la sortie S : $P_S = P_E e^{-\alpha\ell}$. En décibels ($P_{\text{db}} = 10\log_{10} P$, P en watts) :

$$P_{S,\text{db}} = P_{E,\text{db}} - 10\log_{10}(e)\, \alpha\ell$$

$$\boxed{P_{S,\text{db}} = P_{E,\text{db}} - \lambda}$$

avec le facteur d'atténuation

$$\boxed{\lambda = 10\log_{10}(e)\, \alpha\, \ell \approx 4{,}34\, \alpha\, \ell}$$

($\alpha$ : coefficient d'absorption linéique, en m⁻¹ ; $\ell$ : longueur de la ligne).

### Q21
#### Solution
En sortie de ligne, le signal vaut $P_S = P_E\, 10^{-\lambda/10}$ et le bruit thermique présent sur la ligne a pour puissance $P_B$ en sortie :

$$R_S = \frac{P_S}{P_B} = R_E\, 10^{-\lambda/10}$$

$$\boxed{R_{S,\text{db}} = R_{E,\text{db}} - \lambda}$$

Le signal de sortie est utilisable si $R_{S,\text{db}}$ dépasse le seuil de sensibilité du récepteur (au strict minimum $R_S > 1$, soit $R_{S,\text{db}} > 0$ dB ; en pratique un seuil nettement plus élevé). Pour transmettre à grande distance avec des lignes de caractéristiques imposées, il faut **échelonner des amplificateurs (répéteurs) le long de la ligne** qui remettent le signal à niveau (chacun ajoute son propre bruit, cf. III.B), ou bien augmenter la puissance d'émission, ou choisir une ligne moins atténuante.

**III.B — Transmission du bruit par une chaîne d'équipements**

### Q22
#### Solution
Par définition, $F = R_{E,\text{db}} - R_{S,\text{db}}$. Avec $P_S = \gamma P_E$ :

$$F = 10\log_{10}\frac{P_E/P_{BE}}{P_S/P_{BS}} = 10\log_{10}\frac{P_{BS}}{\gamma P_{BE}}$$

$$\boxed{P_{BS} = f\, \gamma\, P_{BE}}$$

avec

$$\boxed{f = 10^{F/10}}$$

$F > 0$ entraîne $f > 1$ : l'instrument dégrade le rapport signal/bruit, c'est-à-dire qu'il ajoute du bruit.

### Q23
#### Solution
Chaîne auto-alimentée : $P_{S1} = P_{BS1} = f_1\gamma_1 P_{BE}$. La relation de récurrence donne :

$$P_{S2} = \gamma_2 (P_{S1} - P_{BE}) + P_{BS2} = \gamma_2 (f_1\gamma_1 - 1) P_{BE} + f_2\gamma_2 P_{BE}$$

$$P_{S2} = \gamma_1\gamma_2 P_{BE}\left(f_1 + \frac{f_2 - 1}{\gamma_1}\right)$$

Par définition de l'instrument équivalent, de couple $(\gamma_{12}, f_{12})$ avec $\gamma_{12} = \gamma_1\gamma_2$, dans une chaîne auto-alimentée ($P_{S2} = f_{12}\gamma_{12} P_{BE}$) :

$$\boxed{f_{12} = f_1 + \frac{f_2 - 1}{\gamma_1}}$$

### Q24
#### Solution
Même démarche : $f_{13} = f_{12} + \dfrac{f_3 - 1}{\gamma_{12}}$ avec $\gamma_{13} = \gamma_3\gamma_{12}$. Par récurrence sur $n$, on obtient la **loi de Friis** :

$$\boxed{f_{1n} = f_1 + \sum_{k=2}^{n} \frac{f_k - 1}{\gamma_1\gamma_2\cdots\gamma_{k-1}}}$$

Chaque facteur de bruit est divisé par le produit des gains de tous les étages précédents : c'est **le premier instrument de la cascade qui détermine la qualité de la chaîne** — il faut placer en tête de chaîne l'amplificateur de plus faible facteur de bruit (et de gain suffisant).

## Partie IV — Exemple de bruit thermique élémentaire

### Q25
#### Solution
L'énergie stockée dans le condensateur vaut $E_C = \frac{1}{2}C u^2$, avec $u(t) = U + b(t)$ et $\langle b\rangle = 0$ :

$$\langle u^2\rangle = U^2 + 2U\langle b\rangle + \langle b^2\rangle = U^2 + \sigma_b^2$$

$$\boxed{\langle E_C\rangle = \frac{1}{2}C\left(U^2 + \sigma_b^2\right)}$$

### Q26
#### Solution
Le bruit thermique correspond à un **degré de liberté énergétique quadratique** $\frac{1}{2}C b^2$ ; le théorème d'équipartition lui attribue l'énergie moyenne $\frac{1}{2}k_B T$ :

$$\frac{1}{2}C\,\sigma_b^2 = \frac{1}{2}k_B T$$

$$\boxed{\sigma_b = \sqrt{\frac{k_B T}{C}}}$$

$\sigma_b$ décroît en $1/\sqrt{C}$ : plus la capacité est grande, plus la fluctuation de tension est faible (l'énergie thermique moyenne étant fixée par la température, elle se répartit sur une capacité plus grande, donc une tension plus faible).

Application numérique ($C = 47$ nF $= 47\times10^{-9}$ F, $T = 290$ K) :

$$\sigma_b = \sqrt{\frac{1{,}38\times10^{-23}\times 290}{47\times10^{-9}}} \approx 2{,}9\times10^{-7}\ \text{V}$$

$$\boxed{\sigma_b \approx 0{,}3\ \mu\text{V}}$$

## Bilan

- **Partie I** : troisième loi de Kepler $T^2 = 4\pi^2 r^3/(G M_E)$ (équilibre attraction/force centrifuge dans le référentiel tournant) ; masse par orbite basse $M_P \approx 1{,}51\times10^{24}$ kg, champ en surface $g = G M_P/R_P^2 \approx 4{,}04\ \text{m/s}^2$, pesanteur aux pôles et à l'équateur (4,04 vs 4,00 m/s², écart 1 % dû à la rotation sidérale de période 19 h 30), vitesse de libération $v_{\text{lib}} = \sqrt{2GM_P/R_P} \approx 6{,}4\ \text{km/s}$ ; atmosphère retenue si $v_{\text{lib}} \gg \sigma_v = \sqrt{3RT/M}$ (O₂ : ≈ 0,48 km/s à 290 K, $v_{pp} \approx 0{,}8\,\sigma_v$) ; effet Doppler $\delta f = fv/c$, rayon de l'orbite stellaire $GE = \delta f\, c\, T/(2\pi f)$, masse $M_P \approx M_E\, GE/r$ avec $r = (G M_E T^2/4\pi^2)^{1/3}$ ; couple Soleil-Jupiter : $\delta f/f \approx 4{,}2\times10^{-8}$ ; résolution angulaire $1{,}2\lambda/d \approx 3{,}4\times10^{-7}$ rad $\gg$ séparation angulaire Jupiter-Soleil depuis 42 a.l. ($2\times10^{-9}$ rad), et contraste étoile/planète ~ $10^9$–$10^{10}$.
- **Partie II** : moyenne de n acquisitions — signal $n s_p$, bruit $\sqrt{n}\,\sigma$, détection pour $n \gtrsim (\sigma/s_p)^2$ ; réfrigérateur de Carnot $\varepsilon_{\max} = T_f/(T_c - T_f)$ (1,5 W entre 50 K et 20 K ; 60 mW entre 20 K et 4 K) ; fractions d'énergie thermique évacuées $(T_i - T_f)/T_i$ (≈ 7 %, 60 %, 80 %) ; évaporation de l'hélium à pression saturante réglée, boucle fermée = compresseur + condenseur + détendeur.
- **Partie III** : atténuation $P_{S,\text{db}} = P_{E,\text{db}} - \lambda$ avec $\lambda = 10\log_{10}(e)\,\alpha\ell$ ; $R_{S,\text{db}} = R_{E,\text{db}} - \lambda$ ; facteur de bruit $f = 10^{F/10}$ et $P_{BS} = f\gamma P_{BE}$ ; **loi de Friis** $f_{1n} = f_1 + \sum_{k\geq 2}(f_k-1)/(\gamma_1\cdots\gamma_{k-1})$ — le premier étage fixe le bruit de la chaîne.
- **Partie IV** : $\langle E_C\rangle = \frac{1}{2}C(U^2 + \sigma_b^2)$ ; équipartition $\sigma_b = \sqrt{k_B T/C} \approx 0{,}3\ \mu$V pour 47 nF à 290 K.
- **Limites** : les figures 1–4 de l'énoncé n'étant pas exploitables en texte, les questions qui s'y appuient (Q6–Q7, Q9, Q13–Q14, Q23–Q24) sont traitées par la méthode, avec les grandeurs recalculées théoriquement quand c'était possible (vitesses de Maxwell) et les allures de graphes décrites ; détail dans la revue.

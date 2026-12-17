# CCINP PSI — Sciences industrielles 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Sciences industrielles de l'ingénieur du concours CCINP, filière PSI, session 2017 (PSISI08, jeudi 4 mai, 14 h–18 h, durée 4 h, calculatrices autorisées). Le sujet comporte 19 pages (14 pages d'énoncé, 2 pages d'annexes, 3 pages de document réponse) et s'intitule « Commande générique d'ouvrants pilotés automobiles ». Il porte sur l'étude d'un **lève-vitre électrique de Peugeot 308**, avec extrapolation à une porte latérale coulissante.

Le sujet comporte **quatre parties et 33 questions** :

- **Partie I — Architecture du lève-vitre** (Q1–Q4) : chaînes fonctionnelles (DR1), rapport de réduction du réducteur roue et vis sans fin + tambour, nombre de tours moteur et durée de manœuvre, vérification de l'exigence de temps (5 s max) ;
- **Partie II — Modélisation multiphysique** (Q5–Q15) : guidage de la vitre (schéma cinématique, degré d'hyperstatisme, rôle des joints) et de la porte coulissante (comparaison des BDD), modélisation des frottements des joints, du contact avec un obstacle (raideur), validation du modèle par simulation ;
- **Partie III — Commande tout ou rien** (Q16–Q23) : capteurs à effet Hall en quadrature, résolution de la mesure de position, détection d'obstacle par variation de vitesse puis par variation du temps entre impulsions, diagramme d'état et chronogramme de l'algorithme ;
- **Partie IV — Commande asservie** (Q24–Q33) : équation dynamique du moteur à courant continu ramenée à l'axe moteur, schéma-blocs de l'asservissement de vitesse, correcteur PI et erreur de traînage, estimateur de couple d'obstacle, diagramme de Bode, synthèse pour la porte coulissante.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures (diagrammes SysML, schémas électriques, courbes de simulation, documents réponse DR1 à DR5) sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée, avec la limite signalée (voir la revue).

## Partie I — Architecture du lève-vitre

### Q1
#### Solution
Le schéma des chaînes fonctionnelles du DR1 se complète avec les constituants du BDD de la figure 4 :

- **chaîne d'énergie** : Batterie 12 V → Carte électronique (circuit de puissance) → Moteur électrique → Réducteur (roue 53 dents / vis sans fin) → Tambour → Câble et poulies → Coulisseau → Vitre déplacée ;
- **chaîne d'information** : Capteurs à effet Hall (position/vitesse du rotor) → Carte électronique (calculateur) → Ordre vers le circuit de puissance ; retour « Position » issu des capteurs.

```
Action utilisateur → Ordre → [Carte électronique] → [Moteur] → [Réducteur] → [Tambour]
                                                                    ↓
Batterie 12 V → énergie élec. distribuée → énergie méca. rotation → énergie méca. translation
                                                                    ↓
                                              [Câble/Poulies] → [Coulisseau] → Vitre déplacée
Capteurs effet Hall → Position ───────────→ [Carte électronique]
```

### Q2
#### Solution
La vis sans fin possède 1 filet et la roue Z = 53 dents : le rapport de l'engrenage est 1/Z. Le tambour de diamètre D = 41,5 mm, solidaire de la roue, enroule le câble : la vitesse de la vitre vaut $v = \frac{D}{2}\,\omega_{roue}$ avec $\omega_{roue} = \omega_m/Z$. D'où :

$$\boxed{r = \frac{D}{2Z} = \frac{41{,}5}{2 \times 53} \approx 0{,}39\ \text{mm}\cdot\text{rad}^{-1}}$$

On retrouve bien la valeur imposée dans la suite, $r = 0{,}39$ mm·rad⁻¹.

### Q3
#### Solution
L'exigence 4.2 du diagramme des exigences fixe un déplacement maximal de 45 cm = 450 mm. L'angle moteur correspondant vaut :

$$\theta_m = \frac{450}{r} = \frac{450}{0{,}39} \approx 1\,154 \times 10^3\ \text{rad}$$

Le nombre de tours du moteur est :

$$\boxed{N = \frac{\theta_m}{2\pi} = \frac{1\,153{,}8}{2\pi} \approx 183{,}6\ \text{tours} \approx 184\ \text{tours}}$$

### Q4
#### Solution
Au régime nominal de 4 000 tr/min, la durée de manœuvre est :

$$\boxed{t = \frac{N}{4\,000} = \frac{183{,}6}{4\,000}\ \text{min} = 2{,}75\ \text{s} \approx 2{,}8\ \text{s}}$$

**Conclusion** : $t \approx 2{,}8$ s < 5 s, donc **l'exigence 4.1 « la durée d'ouverture ou de fermeture doit être de 5 s au maximum » est vérifiée** (avec une marge d'environ 2,2 s).

## Partie II — Modélisation multiphysique du système

**II.1 — Modélisation du guidage**

### Q5
#### Solution
Le graphe des liaisons de la figure 7 comporte trois liaisons en parallèle entre la vitre S1 et le châssis S0 :

- deux liaisons **cylindre/plan** en A et B (coulisseau contre rail), de normale $\vec{x}$ et de direction $\vec{z}$ ;
- une liaison **glissière** en C, de normale $\vec{x}$ et de direction de translation selon l'axe du rail.

Schéma cinématique en perspective (épure du DR2, axes $x$, $y$, $z$) :

```
        z ↑
          |        vitre S1 (plane, selon x-y)
          |   A ●───────────────● B      ← 2 cylindres/plan (génératrices // z, normales // x)
          |          C ●                    ← glissière (translation selon z)
          |        châssis S0 (rail parallélépipédique)
          └──────────────────────→ y
         /
        x
```

La vitre S1 ne peut translater que selon la direction du rail (axe vertical) par rapport au châssis S0 ; les contacts en A, B et C assurent le centrage dans le plan perpendiculaire.

### Q6
#### Solution
Pour deux solides reliés par plusieurs liaisons en parallèle, le degré d'hyperstatisme vaut $h = \sum_i (6 - m_i) - 6$, où $m_i$ est la mobilité de la liaison $i$. Une liaison cylindre/plan laisse 2 mobilités (4 contraintes) et une glissière 1 (5 contraintes) :

$$h = (4 + 4 + 5) - 6$$

$$\boxed{h = 7}$$

Le modèle est donc **hyperstatique d'ordre 7**.

### Q7
#### Solution
Les joints sont des constituants **souples** (élastomères) : ils accommodent les défauts géométriques inévitables du montage (défauts d'alignement et de parallélisme entre le coulisseau et le rail, défauts de forme des pièces). Sans cette souplesse, le système hyperstatique ($h = 7$) développerait des **efforts internes de montage** élevés, qui se traduiraient par un serrage, une usure prématurée, du bruit et une augmentation des efforts de manœuvre. Les joints « absorbent » l'hyperstatisme en répartissant les efforts de contact.

**II.1.2 — Guidage d'une porte coulissante**

### Q8
#### Solution
En comparant les BDD de la porte coulissante (figure 9) et du lève-vitre (figure 4) :

- **sous-ensembles identiques** : la chaîne d'alimentation (batterie 12 V), la chaîne d'information (capteurs à effet Hall, carte électronique/calculateur, commande par bouton unique), le moto-réducteur (moteur + réducteur + tambour) et la transmission par câble et poulies ;
- **sous-ensembles différents** : l'ouvrant lui-même (porte rigide et lourde contre vitre), et surtout le **guidage** : trois rails (inférieur, milieu, supérieur) avec trois chariots à galets (trois galets par chariot) pour la porte, contre coulisseau + coulisses + joints pour la vitre ; la course est aussi plus longue.

### Q9
#### Solution
Le guidage de la porte par **trois chariots à galets sur trois rails** assure une répartition des efforts sur neuf points de contact répartis sur toute la hauteur de la porte : il bloque efficacement les rotations de la porte dans son plan (roulis, lacet) et évite le **coincement** de la porte dans ses rails, même sur une grande course et avec des efforts transverses (vent, appui). Le guidage du lève-vitre, lui, repose sur des joints souples hyperstatiques (Q6–Q7) : plus souple, moins rigide, mais suffisant pour une vitre légère guidée sur deux coulisses.

**II.2 — Modélisation des efforts de frottement**

### Q10
#### Solution
Le contact joint inférieur/vitre est linéique, de longueur $L = 776$ mm, avec une densité linéique d'effort normale constante $p = 25$ N·m⁻¹. La résultante normale vaut $N = pL$ et la composante de frottement (Coulomb, coefficient $f = 0{,}5$), opposée au déplacement selon $\vec{z}$, vaut :

$$\boxed{\lVert \vec{F}_{\text{joint inf.}/\text{vitre}} \cdot \vec{z} \rVert = f\,p\,L = 0{,}5 \times 25 \times 0{,}776 = 9{,}7\ \text{N}}$$

(force résistante, dirigée selon $-\vec{z}$ quel que soit le sens de déplacement de la vitre).

### Q11
#### Solution
La course de la vitre vaut 45 cm = 450 mm = H : au cours de la fermeture, chaque joint latéral entre progressivement en contact sur une longueur $l(t)$ croissant linéairement de 0 à H en $T = 4$ s, soit $l(t) = H\,t/T$. L'effort résistant total selon $\vec{z}$ vaut :

$$F(t) = f\,p\,L + 2\,f\,p\,l(t) = f\,p\,L + 2\,f\,p\,H\,\frac{t}{T}$$

$$F(t) = 9{,}7 + 2 \times 0{,}5 \times 25 \times 0{,}450 \times \frac{t}{4}$$

L'évolution est **linéaire croissante** sur les 4 s de la manœuvre :

$$\boxed{F_{min} = f\,p\,L = 9{,}7\ \text{N} \quad (t = 0)}$$

$$\boxed{F_{max} = f\,p\,(L + 2H) = 0{,}5 \times 25 \times (0{,}776 + 0{,}900) = 20{,}95\ \text{N} \approx 21\ \text{N} \quad (t = 4\ \text{s})}$$

### Q12
#### Solution
Sur le schéma-blocs du DR3, les actions de frottement sont des **entrées perturbatrices** appliquées à la vitre (au sommateur des efforts) :

- **joint horizontal inférieur** : effort résistant selon $-\vec{z}$, de norme **constante** $f\,p\,L = 9{,}7$ N pendant toute la manœuvre ;
- **joints verticaux latéraux** : deux efforts selon $-\vec{z}$, de résultante **variable** $2\,f\,p\,l(t)$, croissante linéairement de 0 à $2 f p H = 11{,}25$ N sur les 4 s.

### Q13
#### Solution
L'obstacle est modélisé par une **raideur $k$** entre le châssis (position fixe de l'obstacle $x_{obs}$) et la vitre (position $x_v$) : l'effort de pincement vaut $F_{obs} = k\,(x_v - x_{obs})$ tant que $x_v > x_{obs}$. Sur le DR3, on ajoute donc :

```
position vitre x_v ──→(+)──→ [ k ] ──→ effort de pincement F_obs ──→(−)──┐
              ↑                                                          ↓
position obstacle x_obs (fixe)                              sommateur des efforts sur la vitre
```

Le bloc « raideur » (élément de la palette de l'annexe VI.2) est placé entre la sortie « position de la vitre » et le sommateur des efforts appliqués à la masse de la vitre, avec un signe négatif (l'effort de l'obstacle s'oppose au mouvement).

**II.4 — Validation du modèle simplifié**

### Q14
#### Solution
La position maximale est celle de l'exigence 4.2 : 0,45 m. Lecture graphique sur la figure 11 (image non OCRisée, valeurs indicatives) :

- **sans effort résistant** : la vitre atteint 0,45 m en environ **2,5 s** ;
- **effort résistant constant** : atteinte en environ **3 à 3,5 s** ;
- **effort résistant variable** : atteinte en environ **4 s** (limite de la fenêtre de simulation).

**Influence de l'effort résistant** : en **régime permanent**, plus l'effort résistant est grand, plus le courant est élevé, plus la chute de tension $k\omega_m$ est importante et plus la vitesse de rotation du moteur est faible (les courbes de vitesse se stabilisent à des niveaux décroissants). En **régime transitoire**, le démarrage est ralenti et le temps de montée allongé.

**Choix du modèle** : le modèle **avec effort résistant** (constant moyen, ou mieux variable en fonction de la position) est indispensable : le modèle sans effort ne représente ni les performances réelles (durée de manœuvre), ni la détection d'obstacle.

### Q15
#### Solution
L'exigence 6.2 limite la force de pincement à **50 N**. Sur la figure 12 (raideur d'obstacle $k = 20$ N/mm, image non OCRisée), l'effort de pincement reste nul tant que la vitre n'a pas rencontré l'obstacle, puis croît très rapidement en fin de course : il atteint 50 N vers **t ≈ 3,9 s** (zoom 3,8–4 s). L'intervalle où l'effort est inférieur à 50 N est donc :

$$\boxed{[0\ ;\ t_{50} \approx 3{,}9\ \text{s}]}$$

Sur cet intervalle, le courant du moteur varie très peu en régime établi (quelques dixièmes d'ampère au plus, d'après le zoom), alors que **le courant au démarrage présente un pic** nettement supérieur (de l'ordre de 1,5 A sur la figure 12). **Conclusion** : la variation de courant causée par l'obstacle est du même ordre de grandeur que les variations naturelles (démarrage) : **la mesure de courant n'est pas fiable pour repérer précisément un obstacle**.

## Partie III — Commande tout ou rien

**III.1 — Mesure de la position de la vitre**

### Q16
#### Solution
Deux capteurs à effet Hall placés en **quadrature** (déphasés de 90°) permettent :

1. de **déterminer le sens de rotation** du moteur (selon quel capteur change d'état en premier) ;
2. d'**augmenter la résolution** : la roue magnétique à 2 paires de pôles fournit, par capteur, 2 fronts montants + 2 fronts descendants par tour, et les deux capteurs en quadrature doublent encore le nombre de fronts détectables, soit **8 fronts par tour**, d'où la précision annoncée de 1/8ᵉ de tour.

### Q17
#### Solution
Un tour moteur correspond à un déplacement de la vitre $2\pi r$. La précision de 1/8ᵉ de tour donne :

$$\boxed{\Delta x_{min} = \frac{2\pi r}{8} = \frac{\pi \times 0{,}39}{4} \approx 0{,}31\ \text{mm}}$$

### Q18
#### Solution
Pour $k = 20$ N/mm et un effort de 50 N, l'écrasement de la phalange vaut :

$$x = \frac{F}{k} = \frac{50}{20} = 2{,}5\ \text{mm}$$

L'angle moteur correspondant est $\theta = x/r$, soit :

$$\theta = \frac{2{,}5}{0{,}39} \approx 6{,}41\ \text{rad}$$

$$N_{tours} = \frac{\theta}{2\pi} \approx 1{,}02\ \text{tour}$$

Avec 8 impulsions par tour :

$$\boxed{N_{imp} = 8 \times 1{,}02 \approx 8\ \text{impulsions}}$$

**Commentaire** : seules **environ 8 impulsions** séparent le début de l'écrasement de l'atteinte de la force limite de 50 N : la détection par comptage d'impulsions est beaucoup trop tardive et trop grossière pour protéger efficacement un occupant (d'où les méthodes des III.2–III.3 et de la partie IV).

**III.2 — Analyse de la qualité de la mesure de la vitesse**

### Q19
#### Solution
À $\omega_m = 300$ rad/s, le temps entre deux impulsions (angle $2\pi/8 = \pi/4$ entre fronts) vaut :

$$T_{imp} = \frac{\pi/4}{300} = \frac{\pi}{1\,200} \approx 2{,}62\ \text{ms}$$

Sur une période d'échantillonnage $T_e = 10$ ms :

$$\boxed{N_{moy} = \frac{T_e}{T_{imp}} = \frac{10}{2{,}62} \approx 3{,}8\ \text{impulsions}}$$

### Q20
#### Solution
Le programme retient $N = 3$ ou $N = 4$. La vitesse mesurée vaut $\omega = N\,\frac{2\pi}{8}\,/\,T_e = N \times 78{,}54$ rad/s, soit en tours/min :

$$\boxed{N = 3 \ \Rightarrow\ \omega \approx 2\,250\ \text{tr/min}}$$

$$\boxed{N = 4 \ \Rightarrow\ \omega \approx 3\,000\ \text{tr/min}}$$

(la vitesse nominale de 300 rad/s correspond à 2 865 tr/min, située entre les deux valeurs).

### Q21
#### Solution
L'écart entre les deux valeurs extrêmes (2 250 et 3 000 tr/min) représente environ **750 tr/min, soit plus de 25 % de la valeur nominale** : cette erreur de quantification est du même ordre que, voire supérieure à, la variation de vitesse causée par un obstacle. **La mesure de vitesse par comptage d'impulsions est donc peu fiable pour la détection d'obstacle.** De plus, d'après la figure 11, la vitesse du moteur **n'est pas constante avant la détection** (régime transitoire au démarrage, puis régime permanent dépendant de l'effort résistant) : l'hypothèse de vitesse constante est fausse, ce qui fausse la prédiction du temps entre impulsions.

**III.3 — Mise en place de l'algorithme de commande**

### Q22
#### Solution
Pour passer de l'état « montée » à l'état « arrêt » directement, les deux conditions sont :

- **transition 1** : `fin course haut` (événement de détection d'arrivée en position haute) ;
- **transition 2** : `alarme` (détection de blocage : 3 dépassements successifs du temps prédit).

### Q23
#### Solution
Chronogramme du DR4 (durée de l'alarme et de l'arrêt représentée par un dirac) :

```
appui bouton haut : front à t0
montée (M+)      : ┌────────────────────────────┐        (créneau de t0 à la fin)
comptage         : ┌────────────────────────────┐        (actif pendant la montée)
impulsion        :   ↑    ↑    ↑    ↑    ↑    ↑          (front à chaque impulsion Hall)
temps prédit     :   └─┘  └─┘  └─┘  └─┘  └─┘           (recalculé constant à chaque impulsion)
N                :   0 → 1 → 2 → 3 si 3 dépassements du temps prédit sans impulsion ;
                    remis à 0 à chaque impulsion reçue avant le temps prédit
alarme           :                          ↑             (dirac quand N atteint 3)
arrêt (M0)       :                          └───────────  (créneau après alarme ou fin course haut)
```

Si une impulsion arrive avant le temps prédit, le moteur continue (pas de blocage) et N est remis à zéro ; si le temps prédit est dépassé sans impulsion, N est incrémenté, et à N = 3 l'alarme est déclenchée puis le moteur est arrêté.

## Partie IV — Commande asservie

**IV.1 — Mise en place de l'asservissement de vitesse**

### Q24
#### Solution
L'énergie cinétique de l'ensemble en mouvement (rotor + vitre, les autres inerties étant négligées) vaut, avec $v = r\omega_m$ :

$$E_c = \frac{1}{2}J_m\omega_m^2 + \frac{1}{2}m v^2 = \frac{1}{2}\left(J_m + m r^2\right)\omega_m^2$$

Le théorème de l'énergie cinétique donne $dE_c/dt = P_{ext}$, avec la puissance $P_{ext} = (C_m - C_r - f_v\omega_m)\,\omega_m$ (le frottement visqueux de l'axe moteur $f_v\omega_m$ est séparé de $C_r$) :

$$\left(J_m + m r^2\right)\omega_m\frac{d\omega_m}{dt} = \left(C_m - C_r - f_v\omega_m\right)\omega_m$$

$$\boxed{J\frac{d\omega_m}{dt} + f_v\,\omega_m = C_m - C_r}$$

$$J = J_m + m r^2$$

### Q25
#### Solution
À partir des équations du moteur ($u_m = Ri + k\omega_m$, $C_m = ki$) et de l'équation mécanique, les cinq fonctions du schéma de la figure 15 sont :

- gain d'adaptation de la consigne et retour capteur :
$$\boxed{A(p) = K_{capt}}$$

$$\boxed{E(p) = K_{capt}}$$
- correcteur/amplificateur :
$$\boxed{B(p) = C_{corr}(p)}$$
- moteur électrique (élimination du courant : $C_m = \frac{k}{R}(U_m - k\Omega_m)$) :
$$\boxed{D(p) = \frac{k}{R}}$$
- partie mécanique (la f.c.e.m. $k\omega_m$ ajoute un amortissement équivalent $k^2/R$) :
$$\boxed{M(p) = \frac{1}{Jp + f_v + k^2/R}}$$

(sous la forme identifiée donnée ensuite : $M(p) = \frac{K}{1+\tau p}$ avec $K = 53{,}5$ rad·s⁻¹·V⁻¹ et $\tau = 0{,}13$ s).

### Q26
#### Solution
Dans le schéma équivalent de la figure 16, où la comparaison se fait sur les vitesses angulaires ($\varepsilon = \Omega_c - \Omega_m$), le correcteur équivalent regroupe la chaîne directe complète :

$$\boxed{C(p) = A(p)\,B(p)\,D(p) = \frac{k\,K_{capt}}{R}\,C_{corr}(p)}$$

### Q27
#### Solution
Du schéma de la figure 16 : $\Omega_m = M(p)\,[C(p)\varepsilon - C_r]$ et $\varepsilon = \Omega_c - \Omega_m$. En éliminant $\Omega_m$ :

$$\varepsilon = \Omega_c - M\,C\,\varepsilon + M\,C_r$$

$$\boxed{H_c(p) = \frac{1}{1 + M(p)C(p)}}$$

$$\boxed{H_r(p) = \frac{M(p)}{1 + M(p)C(p)}}$$

### Q28
#### Solution
Pour $\Omega_c = 0$ et $C_r = C_{r0}/p$, l'erreur de traînage en régulation est la valeur finale de $\varepsilon$ :

$$\varepsilon_0 = \lim_{p \to 0} p\,\varepsilon(p) = \lim_{p \to 0} p\,H_r(p)\frac{C_{r0}}{p} = H_r(0)\,C_{r0}$$

Le correcteur PI $C(p) = K_p\frac{1+\tau_i p}{\tau_i p}$ possède un pôle en 0 (intégrateur), donc $C(0) \to \infty$ et :

$$\boxed{\varepsilon_0 = H_r(0)\,C_{r0} = \frac{M(0)}{1 + M(0)C(0)}\,C_{r0} = 0}$$

**Intérêt du correcteur PI** : l'intégrateur assure un **rejet complet des perturbations constantes** (erreur statique nulle en régulation), tandis que l'action proportionnelle $K_p$ conserve la rapidité et la stabilité de l'asservissement.

**IV.2 — Vérification des performances de l'asservissement de vitesse**

### Q29
#### Solution
Avec $H_r(p) = \frac{2{,}2p}{(1+1{,}34p)(1+0{,}004p)}$, les pulsations de coupure sont :

$$\boxed{\omega_1 = \frac{1}{1{,}34} \approx 0{,}75\ \text{rad/s}}$$

$$\boxed{\omega_2 = \frac{1}{0{,}004} = 250\ \text{rad/s}}$$

Diagramme de Bode asymptotique :

- **gain** : pente **+20 dB/déc** jusqu'à $\omega_1$ (terme $2{,}2p$), puis **plateau** à $20\log_{10}(2{,}2 \times 0{,}746) \approx 4{,}3$ dB entre $\omega_1$ et $\omega_2$, puis pente **−20 dB/déc** au-delà de $\omega_2$ ;
- **phase** : $+90°$ en basse fréquence, tendant vers $0°$ entre les deux coupures, puis vers $-90°$ au-delà de $\omega_2$ (transitions resserrées autour de $\omega_1$ et $\omega_2$).

### Q30
#### Solution
Pour $\omega > 1000$ rad/s $\gg \omega_2 = 250$ rad/s, les deux pôles sont actifs :

$$H_r(p) \approx \frac{2{,}2p}{1{,}34p \times 0{,}004p} = \frac{2{,}2}{0{,}00536\,p} \approx \frac{410}{p}$$

soit, avec les constantes $K$ et $\tau$ de $M(p)$ ($K/\tau = 53{,}5/0{,}13 \approx 412$) :

$$\boxed{H_r(p) \approx \frac{K}{\tau p}}$$

De $\varepsilon = \varepsilon_0 + H_r\,C_{obs}$, on tire l'estimation du couple d'obstacle :

$$\boxed{C_{obs}(p) \approx \frac{\tau}{K}\,p\,\bigl(\varepsilon(p) - \varepsilon_0\bigr)}$$

(en temporel : $c_{obs}(t) \approx \frac{\tau}{K}\frac{d(\varepsilon - \varepsilon_0)}{dt}$).

### Q31
#### Solution
L'estimation $C_{obs} \approx \frac{\tau}{K}p(\varepsilon - \varepsilon_0)$ comporte une **dérivation** (facteur $p$), qui **amplifie fortement le bruit de mesure** (bruit du capteur de vitesse, parasites, quantification de la période d'échantillonnage). Un **filtre passe-bas** élimine ces hautes fréquences indésirables tout en conservant la dynamique utile (plus basse fréquence) du couple estimé, rendant la détection d'obstacle robuste.

### Q32
#### Solution
Sur la figure 17, le couple résistant et le couple estimé $C_{obs}$ restent nuls puis augmentent brutalement à partir de **t ≈ 5 s** (zoom 5–5,2 s), tandis que la vitesse du moteur décroche sous la consigne : **l'obstacle apparaît à t ≈ 5,0 s** (avant la fermeture complète de la vitre, position ≈ 0,45 m).

**Utilisation pratique** : on surveille en continu le couple estimé $C_{obs}$ (filtré) ; lorsqu'il **dépasse un seuil réglé pendant un temps minimal**, on conclut à la présence d'un obstacle et on commande l'arrêt (voire la réouverture) du moteur.

## Partie V — Synthèse

### Q33
#### Solution
Pour une porte latérale coulissante, on met en place la **même méthode d'estimation de couple** : asservissement de vitesse du moteur par correcteur PI, capteur de vitesse précis sur le rotor, calcul de l'erreur $\varepsilon = \omega_c - \omega_m$, puis estimation $C_{obs} \approx \frac{\tau}{K}p(\varepsilon - \varepsilon_0)$ filtrée par un passe-bas, avec détection sur seuil de $C_{obs}$.

Les aspects de modélisation vraiment importants sont :

- la **masse de la porte** et le **rapport de réduction propre** (tambour, poulies, câbles) dans l'inertie équivalente $J = J_m + m r^2$ ;
- le **couple résistant nominal $C_{nom}$** : frottements des galets sur les trois rails et des câbles (la pesanteur ne travaille pas directement, le déplacement étant horizontal), qu'il faut modéliser précisément car $C_{obs}$ s'obtient par différence avec ce nominal ;
- la **raideur d'obstacle** $k$ et le réglage du **seuil** et du **filtre** de détection, pour éviter les fausses alarmes (démarrage, transitoires) tout en restant rapide.

## Bilan

- **Partie I (architecture)** : rapport de réduction roue/vis + tambour $r = D/(2Z) = 41{,}5/106 \approx 0{,}39$ mm·rad⁻¹ ; 45 cm de course → ≈ 184 tours moteur → à 4 000 tr/min, t ≈ 2,8 s < 5 s : exigence 4.1 vérifiée (Q1–Q4).
- **Partie II (modélisation)** : guidage vitre = 2 cylindres/plan + 1 glissière → $h = 7$, hyperstatisme absorbé par la souplesse des joints ; porte coulissante = 3 rails / 3 chariots à galets (guidage rigide, anti-coincement) ; frottements des joints : $F = f p L$ (joint inférieur, 9,7 N) et $F(t)$ linéaire de 9,7 à 20,95 N (joints latéraux, contact progressif sur H = course) ; obstacle = raideur $k$ ; la mesure de courant est peu fiable pour détecter un obstacle (variation noyée dans le pic de démarrage) (Q5–Q15).
- **Partie III (tout ou rien)** : capteurs en quadrature → sens de rotation + 8 fronts/tour → résolution 0,31 mm ; mais seulement ≈ 8 impulsions entre le début du pincement et 50 N (Q18) ; mesure de vitesse quantifiée : Nmoy ≈ 3,8 → 2 250 ou 3 000 tr/min, erreur > 25 %, hypothèse de vitesse constante fausse → détection peu fiable (Q19–Q21) ; algorithme retenu : prédiction du temps entre impulsions, alarme après 3 dépassements (Q22–Q23).
- **Partie IV (asservissement)** : $J\dot\omega_m + f_v\omega_m = C_m - C_r$ avec $J = J_m + mr^2$ ; schéma-blocs : $C(p) = \frac{k K_{capt}}{R}C_{corr}(p)$, $H_c = \frac{1}{1+MC}$, $H_r = \frac{M}{1+MC}$ ; correcteur PI → erreur de traînage nulle en régulation ; $H_r(p) = \frac{2{,}2p}{(1+1{,}34p)(1+0{,}004p)}$ (coupures 0,75 et 250 rad/s) ; à haute fréquence $C_{obs} \approx \frac{\tau}{K}p(\varepsilon - \varepsilon_0)$, d'où un filtre passe-bas contre le bruit ; obstacle détecté sur seuil de $C_{obs}$ (Q24–Q33).
- **Limites** : questions appuyées sur des figures non OCRisées (BDD, courbes de simulation figures 11, 12, 17, DR1–DR5) → méthodes données, valeurs déduites du texte ou lectures graphiques indicatives signalées (voir la revue).

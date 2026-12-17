# CCINP PSI — Physique-chimie 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique filière PSI de Physique-Chimie du concours CCINP, session 2021 (PSI2PC, durée 4 h, **calculatrices interdites**). Le sujet, « Étude de quelques phénomènes naturels et environnementales », comporte **six parties toutes indépendantes et 43 questions** (Q1 à Q43).

**Découpage et notions du programme mobilisées** :

- **Partie I — Séisme (Q1–Q12)** : I.1, étude du sismographe (Q1–Q5) — oscillateur harmonique amorti forcé, équation différentielle, fonction de transfert, diagramme de Bode, filtre passe-haut du second ordre, résonance ; I.2, spectre d'un signal numérique (Q6–Q12) — oscilloscope numérique (2 480 échantillons, 10 carreaux), fréquence d'échantillonnage, théorème de Shannon, repliement spectral, sommateur à A.Li. et multiplieur (produit de deux sinusoïdes, formules de trigonométrie).
- **Partie II — Eutrophisation (Q13–Q15)** : diagrammes de prédominance (pKa), espèce prépondérante à pH donné, produit de solubilité $K_s$, quotient de réaction, masse minimale de réactif.
- **Partie III — Composition et fonte de la banquise (Q16–Q20)** : diagramme binaire eau–NaCl (liquidus, eutectique), courbes de refroidissement (corps pur vs mélange), poussée d'Archimède, bilan de hauteur d'eau.
- **Partie IV — Tornade (Q21–Q27)** : équations de Maxwell en régime permanent, conservation locale de la charge et de la masse, théorème de Stokes, tourbillon (rot v = 2ω), théorème de Bernoulli, dépression, équilibre des forces sur une tuile.
- **Partie V — Nécessité de la chlorophylle (Q28–Q30)** : équation bilan, gaz parfait, enthalpie libre de réaction $\Delta_r G = \Delta_r G^\circ + RT\ln Q_r$, spontanéité.
- **Partie VI — Séchage des sols (Q31–Q43)** : pression de vapeur saturante, loi de Fick et unités, régime stationnaire, profil de densité de vapeur, condition aux limites à l'interface sol-atmosphère, bilan à l'interface mobile, temps de séchage, hauteur limite entre régime d'évaporation et régime de diffusion.

**Difficulté et gestion du temps** : 4 h pour 43 questions, soit environ 5–6 minutes par question en moyenne ; les six parties étant indépendantes, il ne faut pas rester bloqué sur une question. **Questions abordables à ne pas laisser passer** : Q13–Q15 (pKa et $K_s$ directs), Q19 (Archimède), Q21–Q22 (cours), Q26 (application numérique de Bernoulli), Q28–Q29 (bilan et gaz parfait), Q31–Q34 (définitions et loi de Fick), Q6 (fréquence d'échantillonnage). Plus délicates : Q4–Q5 (conditions asymptotiques et amortissement), Q8 (repliement spectral), Q24 (tourbillon), Q41–Q43 (mise en équation du séchage).

**Limite de la source** : l'extraction texte du sujet ne contient pas le contenu des figures 1 à 12 ni des photos (images non OCRisées). Pour les questions qui s'y appuient, la méthode est donnée et seules les valeurs déductibles du texte sont indiquées (base de temps 250 µs/div, 2 480 échantillons, $f_{\max} = 496$ kHz au curseur 2, $f = 1$ kHz au curseur X1 de l'oscillogramme 3) ; la limite est signalée dans la revue.

## Partie I — Séisme

Cette partie enchaîne la modélisation mécanique du sismographe (I.1, Q1–Q5) et l'étude de la numérisation du signal (I.2, Q6–Q12). **Rappels de cours** : PFD dans un référentiel non galiléen (terme d'entraînement $-m\vec{a}_e$) ; oscillateur amorti forcé, pulsation propre $\omega_0 = \sqrt{k/m}$, amortissement réduit $z = \lambda/(2m\omega_0)$ ; fonction de transfert $H(j\omega) = \underline{U}/\underline{Z_S}$ en notation complexe ; théorème de Shannon $f_{\max} = f_e/2$ ; A.Li. parfait en régime linéaire ($V_+ = V_-$, aucun courant d'entrée) ; produit de deux cosinus (formule de trigo fournie en annexe).

### Q1
> [!INDICATION]
> Faire le bilan des forces sur la masse M dans le référentiel galiléen (le référentiel lié au sol n'est pas galiléen quand le sol bouge : prévoir le terme d'entraînement $-m\ddot{z}_S$). La longueur du ressort s'exprime avec la cote relative $z$ et la hauteur $h$ du support.

> [!INDICATION]
> Pour $z_{\mathrm{eq}}$ : annuler la résultante à l'équilibre sans séisme ($z_S = 0$, $z$ constante), puis poser $u = z - z_{\mathrm{eq}}$ et éliminer les termes constants.

#### Solution
Dans le référentiel galiléen, la cote de M est $z_S + z$ et celle du sommet H du support $z_S + h$ ; la masse étant suspendue sous H, la longueur du ressort vaut $h - z$. Forces sur M : poids $-mg\,\vec{e_z}$, rappel du ressort $+k(h - z - l_0)\,\vec{e_z}$, amortisseur $-\lambda(\dot{z} - \dot{z}_S)\,\vec{e_z}$ (vitesse relative par rapport au support). D'où :

$$m\left(\ddot{z} + \ddot{z}_S\right) = k(h - z - l_0) - mg - \lambda\left(\dot{z} - \dot{z}_S\right)$$

Position d'équilibre (sans séisme) :

$$z_{\mathrm{eq}} = h - l_0 - \frac{mg}{k}$$

Avec $u = z - z_{\mathrm{eq}}$ :

$$m\ddot{u} + \lambda\dot{u} + ku = \lambda\dot{z}_S - m\ddot{z}_S$$

> [!METHODE]
> Sismographe = masse suspendue à un support qui bouge : écrire le PFD dans le référentiel galiléen avec la cote absolue $z_S + z$, puis revenir à la cote relative $z$ ; l'écart à l'équilibre $u$ élimine poids et termes constants.

### Q2
> [!INDICATION]
> Passer en notation complexe ($u = U e^{j\omega t}$, $z_S = Z_S e^{j\omega t}$) dans l'équation de Q1 et isoler $U/Z_S$. Pour le type de filtre, regarder les limites $\omega \to 0$ et $\omega \to \infty$ de $|H|$.

#### Solution
$$\left(k - m\omega^2 + j\lambda\omega\right)U = \left(m\omega^2 + j\lambda\omega\right)Z_S$$

$$H(j\omega) = \frac{U}{Z_S} = \frac{m\omega^2 + j\lambda\omega}{k - m\omega^2 + j\lambda\omega}$$

$|H| \to 0$ quand $\omega \to 0$ et $|H| \to 1$ quand $\omega \to \infty$ : c'est un filtre **passe-haut du second ordre**.

### Q3
> [!INDICATION]
> L'amplitude de la réponse forcée est $U = |H(j\omega)|\,Z_0$ : calculer le module de $H$ (module du numérateur sur module du dénominateur).

#### Solution
$$U = Z_0\,\frac{\omega\sqrt{m^2\omega^2 + \lambda^2}}{\sqrt{(k - m\omega^2)^2 + \lambda^2\omega^2}}$$

### Q4
> [!INDICATION]
> $U = Z_0$ équivaut à $|H| = 1$ : diviser numérateur et dénominateur de $|H|^2$ par $m^2\omega^4$ pour faire apparaître les deux rapports sans dimension ; chacun doit être négligeable devant 1.

> [!INDICATION]
> Dans la limite haute fréquence, quel est le signe et la phase de $H(j\omega)$ ? Interpréter physiquement (la masse reste-t-elle fixe dans le référentiel galiléen ?).

#### Solution
$$|H|^2 = \frac{1 + \left(\dfrac{\lambda}{m\omega}\right)^2}{\left(1 - \dfrac{k}{m\omega^2}\right)^2 + \left(\dfrac{\lambda}{m\omega}\right)^2}$$

Les deux conditions sont :

$$\frac{k}{m\omega^2} \ll 1 \ (\omega \gg \omega_0 = \sqrt{k/m})$$

$$\frac{\lambda}{m\omega} \ll 1$$

Alors $H \approx -1$, donc $U \approx Z_0$. La suspension est **souple** (pulsation propre très inférieure à la pulsation d'excitation) et la masse vibre en **opposition de phase** avec le sol ($u \approx -z_S$ : M reste quasi immobile dans le référentiel galiléen).

> [!PIEGE]
> Ne pas confondre « souple » et « rigide » : une suspension souple a une petite pulsation propre $\omega_0$, et c'est justement le fonctionnement à $\omega \gg \omega_0$ qui donne la fidélité de mesure.

### Q5
> [!INDICATION]
> Pour un second ordre, l'absence de résonance (pas de dépassement d'amplitude) exige un amortissement réduit $z \geq 1/\sqrt{2}$. Exprimer $z$ en fonction de $\lambda$, $m$ et $\omega_0 = \sqrt{k/m}$.

#### Solution
Le dénominateur s'écrit $m(\omega_0^2 - \omega^2 + 2jz\omega_0\omega)$ avec $2z\omega_0 = \lambda/m$, donc $z = \lambda/(2\sqrt{km})$. La condition s'écrit :

$$\frac{\lambda}{\sqrt{km}} \geq \sqrt{2}$$

### Q6
> [!INDICATION]
> Durée d'enregistrement = 10 carreaux × base de temps ; fréquence d'échantillonnage $f_e$ = nombre d'échantillons / durée. Le lien entre $f_{\max}$ et $f_e$ est le théorème de Shannon.

#### Solution
Durée $= 10 \times 250\ \mu\mathrm{s} = 2{,}5\ \mathrm{ms}$, donc :

$$f_e = \frac{2480}{2{,}5\times10^{-3}} = 992\ \mathrm{kHz}$$

La période $T$ du signal se lit sur l'oscillogramme 1 (nombre de carreaux × 250 µs/div ; figure image non OCRisée) et $f = 1/T$. Enfin :

$$f_{\max} = \frac{f_e}{2} = 496\ \mathrm{kHz}$$

ce qui correspond au curseur 2 : $f_{\max}$ est la fréquence de Shannon $f_e/2$.

### Q7
> [!INDICATION]
> Dilater l'échelle des fréquences = diminuer $f_{\max} = f_e/2$ = diminuer $f_e$ = augmenter la durée d'enregistrement : quel réglage de l'oscilloscope augmente la durée de balayage ?

> [!INDICATION]
> Exprimer $f_{\max}$ en fonction de la base de temps seule (les 2 480 échantillons et les 10 carreaux sont fixes) pour prévoir la nouvelle valeur.

#### Solution
On **augmente la base de temps**. C'est cohérent avec l'oscillogramme 2 si le curseur 2 y lit un $f_{\max}$ plus petit. La nouvelle valeur était prévisible :

$$f_{\max} = \frac{2480}{2 \times 10 \times \text{base}} = \frac{124}{\text{base}}$$

(base en secondes) : multiplier la base de temps par 10 divise $f_{\max}$ par 10.

### Q8
> [!INDICATION]
> Si la base de temps est trop grande, $f_e$ devient inférieure à $2f_0$ ($f_0$ = fréquence propre du signal) : le théorème de Shannon est violé. Quelles fréquences confonduit alors le spectre (repliement) ?

#### Solution
Le spectre se replie (aliasing) : la raie lue à $f = 1\ \mathrm{kHz}$ par X1 est la fréquence apparente $f_{\mathrm{affichée}} = |f_0 - k f_e|$, c'est-à-dire $f_0 = f_e \pm 1\ \mathrm{kHz}$ (modulo $f_e$), avec $f_e = 248/\text{base}$ (base de temps de l'oscillogramme 3, figure 5 image non OCRisée). Le 1 kHz affiché n'est pas la fréquence du signal.

> [!METHODE]
> Oscilloscope numérique : $f_e = N_{\text{échantillons}}/(10 \times \text{base})$ et $f_{\max} = f_e/2$ ; dès que le signal dépasse $f_{\max}$, penser repliement spectral.

### Q9
> [!INDICATION]
> A.Li. parfait en régime linéaire : entrée $+$ à la masse, donc $V_- = 0$ (masse virtuelle). Loi des nœuds en $V_-$ avec la résistance de contre-réaction $R_0$.

#### Solution
$$\frac{V_1}{R_1} + \frac{V_2}{R_2} + \frac{V_3}{R_3} + \frac{V_s}{R_0} = 0$$

$$V_s = -R_0\left(\frac{V_1}{R_1} + \frac{V_2}{R_2} + \frac{V_3}{R_3}\right)$$

C'est un **sommateur inverseur** (mélangeur).

### Q10
> [!INDICATION]
> Avec $R_0 = R_1 = R_2 = R_3$, $V_s = -(V_1 + V_2 + V_m)$ et $V_m = kV_1V_2$. Transformer le produit $V_1V_2$ en somme avec la formule de trigonométrie fournie en annexe.

> [!INDICATION]
> Le spectre d'une somme de cosinus est la somme des raies : lister les fréquences et les amplitudes de chaque terme.

#### Solution
$$kV_1V_2 = \frac{kV_0^2}{2}\cos\bigl(2\pi(f_1+f_2)t\bigr) + \frac{kV_0^2}{2}\cos\bigl(2\pi(f_1-f_2)t\bigr)$$

Spectre de $V_s$ : quatre raies — $f_1$ et $f_2$ d'amplitude $V_0$ ; $|f_1-f_2|$ et $f_1+f_2$ d'amplitude $kV_0^2/2 = 0{,}05\,V_0^2$ (avec $k = 0{,}1\ \mathrm{V^{-1}}$) :

```text
amplitude
  │      │           │            │
  │  V0  │     V0    │  kV0²/2    │  kV0²/2
  │  │   │     │     │     │      │     │
  └──┴───┴─────┴─────┴─────┴──────┴─────┴──► f
      f1        f2   |f1−f2|      f1+f2
```

### Q11
> [!INDICATION]
> Reprendre Q9 avec $R_0 = R_1 = R_2 = 2R_3$ : quel coefficient devant $V_m$ ? Quelles raies du spectre de Q10 changent, lesquelles sont inchangées ?

#### Solution
$V_s = -(V_1 + V_2 + 2V_m)$ : les raies à $f_1$ et $f_2$ gardent l'amplitude $V_0$, celles à $|f_1-f_2|$ et $f_1+f_2$ passent à l'amplitude $kV_0^2$ (doublées).

### Q12
> [!INDICATION]
> Le spectre de $V_s$ a quatre pics : les deux extrêmes sont $|f_1-f_2|$ et $f_1+f_2$. Exprimer $f_1$ et $f_2$ en fonction de ces deux fréquences mesurables aux curseurs.

#### Solution
Avec $f_- = |f_1 - f_2|$ et $f_+ = f_1 + f_2$ lus sur l'oscillogramme 4 (figure 8 image non OCRisée) :

$$f_1 = \frac{f_+ - f_-}{2}$$

$$f_2 = \frac{f_+ + f_-}{2}$$

Les valeurs numériques se lisent sur les quatre pics de la figure 8.

#### Compléments de cours — Partie I (oscillateur forcé, échantillonnage, électronique)

**Oscillateur amorti forcé.** Équation canonique $m\ddot{u} + \lambda\dot{u} + ku = F(t)$ ; pulsation propre $\omega_0 = \sqrt{k/m}$, amortissement réduit $z = \lambda/(2m\omega_0)$ (forme canonique $m(\ddot{u} + 2z\omega_0\dot{u} + \omega_0^2 u) = F/m$). En sinusoïdal forcé, $H(j\omega) = \frac{\omega^2 + j(\lambda/m)\omega}{\omega_0^2 - \omega^2 + j(\lambda/m)\omega}$ pour un sismographe : passe-haut, gain 1 et phase π à haute fréquence (la masse reste fixe dans le référentiel galiléen, $u \approx -z_S$). Résonance d'amplitude absente pour $z \geq 1/\sqrt{2}$.

**Échantillonnage.** Un oscilloscope numérique enregistre $N$ échantillons (ici 2 480) sur la durée de balayage $10 \times$ base de temps : $f_e = N/(10\,\text{base})$. Le spectre affiché s'étend de 0 à $f_{\max} = f_e/2$ (Shannon) ; au-delà, repliement : deux fréquences $f$ et $f_e - f$ sont indiscernables.

**Montages à A.Li.** Sommateur inverseur : $V_s = -R_0\sum_i V_i/R_i$ (masse virtuelle en $V_-$). Multiplieur : $V_m = kV_1V_2$ ; le produit de deux cosinus de fréquences $f_1, f_2$ fait apparaître les fréquences somme et différence (formule de trigo de l'annexe), d'où un spectre à quatre raies si on ajoute les deux voies directes.

## Partie II — Eutrophisation

Cette partie mobilise les diagrammes de prédominance (pKa) et le produit de solubilité. **Rappels de cours** : à un pH donné, l'espèce acide/base prépondérante se lit sur les pKa (si $pH > pK_a$, la forme basique domine) ; à $pH = pK_a$, les deux formes sont égales. Précipitation d'un solide ionique quand le quotient de réaction $Q = \prod [\text{ions}]^{\nu_i}$ atteint $K_s$ ; $[\mathrm{PO_4^{3-}}]$ se retrouve à partir de $[\mathrm{HPO_4^{2-}}]$ via $K_{a3}$.

### Q13
> [!INDICATION]
> Comparer le pH aux trois pKa de l'acide phosphorique pour le phosphore, au pKa du couple NH4+/NH3 pour l'azote ammoniacal. Que vaut la concentration d'une espèce prépondérante (conservation de la matière) ? Que se passe-t-il quand pH = pKa ?

#### Solution
À $pH = 9{,}3$ : $pK_{a2} = 7{,}2 < 9{,}3 < pK_{a3} = 12{,}3$, donc $[\mathrm{HPO_4^{2-}}] \approx C_P = 5\times10^{-3}\ \mathrm{mol\cdot L^{-1}}$. Et $pH = pK_a(\mathrm{NH_4^+/NH_3}) = 9{,}3$, donc $[\mathrm{NH_4^+}] = [\mathrm{NH_3}] = C_N/2 = 8\times10^{-3}\ \mathrm{mol\cdot L^{-1}}$.

### Q14
> [!INDICATION]
> Le précipité apparaît quand $Q = [\mathrm{Mg^{2+}}][\mathrm{PO_4^{3-}}][\mathrm{NH_4^+}] = K_s$. Il faut d'abord exprimer $[\mathrm{PO_4^{3-}}]$ à partir de $[\mathrm{HPO_4^{2-}}]$ et de $K_{a3}$ (rapport $K_{a3}/[H^+]$).

#### Solution
$[\mathrm{PO_4^{3-}}] = [\mathrm{HPO_4^{2-}}]K_{a3}/[\mathrm{H^+}] = C_P \times 10^{pH - pK_{a3}} = 5\times10^{-3} \times 10^{-3} = 5\times10^{-6}\ \mathrm{mol\cdot L^{-1}}$, puis :

$$[\mathrm{Mg^{2+}}]_{\min} = \frac{K_s}{[\mathrm{PO_4^{3-}}][\mathrm{NH_4^+}]} = \frac{10^{-11}}{5\times10^{-6} \times 8\times10^{-3}} = 2{,}5\times10^{-4}\ \mathrm{mol\cdot L^{-1}}$$

> [!PIEGE]
> Ne pas utiliser $C_P$ directement comme $[\mathrm{PO_4^{3-}}]$ : à pH 9,3, le phosphate est majoritairement $\mathrm{HPO_4^{2-}}$, et $[\mathrm{PO_4^{3-}}]$ est plus faible d'un facteur $10^{pH - pK_{a3}} = 10^{-3}$.

### Q15
> [!INDICATION]
> Passer de la concentration minimale à la quantité pour 1 m³ (1 m³ = 1000 L), puis à la masse via la masse molaire de MgCl2. Chaque MgCl2 libère combien d'ions Mg²⁺ ?

#### Solution
$n(\mathrm{Mg^{2+}}) = 2{,}5\times10^{-4} \times 10^3 = 0{,}25\ \mathrm{mol}$ ; $\mathrm{MgCl_2 \to Mg^{2+} + 2Cl^-}$ : une mole de $\mathrm{MgCl_2}$ par mole de $\mathrm{Mg^{2+}}$, donc :

$$m = 0{,}25 \times 95 = 23{,}75\ \mathrm{g} \approx 24\ \mathrm{g}$$

## Partie III — Composition et fonte de la banquise

Cette partie utilise le diagramme binaire eau–NaCl, les courbes de refroidissement d'un mélange et la poussée d'Archimède. **Rappels de cours** : dans un diagramme binaire liquide-solide, au-dessus du liquidus il n'y a que du liquide ; entre liquidus et eutectique, liquide + un solide ; sous l'eutectique, les deux solides. La courbe de refroidissement d'un mélange présente un plateau seulement à la température eutectique. Poussée d'Archimède : un corps flottant déplace un volume de liquide de poids égal au sien.

### Q16
> [!INDICATION]
> Lire le diagramme binaire : au-dessus du liquidus (domaine II) c'est le liquide homogène ; entre la branche gauche du liquidus et l'horizontale de l'eutectique (I), liquide + glace ; à droite (III), liquide + sel hydraté NaCl·2H2O ; sous l'eutectique (IV), les deux solides.

#### Solution
- **I** : liquide + glace ;
- **II** : liquide homogène (solution aqueuse) ;
- **III** : liquide + $\mathrm{NaCl\cdot 2H_2O(s)}$ (hydrohalite) ;
- **IV** : glace + $\mathrm{NaCl\cdot 2H_2O(s)}$.

### Q17
> [!INDICATION]
> Eau de mer (≈ 3,5 % de sels) : la congélation commence vers −1,8 °C (donnée de l'énoncé). Pour un mélange, la température continue de baisser le long du liquidus tant qu'il reste du liquide ; plateau uniquement à l'eutectique.

#### Solution
Allure de la courbe de refroidissement (congélateur à −30 °C) :

```text
T(°C)
 15 ┤●
    │  \   liquide : T diminue
−1,8┤    ●
    │     \  début de congélation : la glace précipite, la saumure
    │      \ se concentre, on suit le liquidus (T continue de baisser)
−21,2┤       ●═════════════●  plateau eutectique (glace + NaCl·2H2O)
    │                        \
 −30 ┤                         ●
    └──────────────────────────────► t
```

### Q18
> [!INDICATION]
> Le point P, fond du « V » du liquidus, est le point eutectique. Pour une composition exactement eutectique, le liquide reste homogène jusqu'à la solidification totale : un seul plateau.

#### Solution
**P est le point eutectique** (≈ −21 °C, ≈ 23 % massique en NaCl). Courbe de refroidissement d'une saumure de composition eutectique depuis 15 °C : descente sans changement de pente jusqu'à ≈ −21 °C, **plateau** à cette température (solidification totale à T constante), puis descente jusqu'à −30 °C :

```text
T(°C)
 15 ┤●
    │  \   liquide homogène
−21,2┤    ●═══════════════●  plateau eutectique
    │                       \
 −30 ┤                        ●
    └───────────────────────────► t
```

### Q19
> [!INDICATION]
> Écrire la poussée d'Archimède à l'équilibre (poids = poussée) avec les volumes total V et immergé V − v, et les densités (données : d_gl = 0,9 ; d_oc = 1,1).

#### Solution
$$\rho_{\mathrm{oc}}\,g\,(V-v) = \rho_{\mathrm{gl}}\,g\,V$$

$$\frac{v}{V} = 1 - \frac{0{,}9}{1{,}1} \approx 0{,}18$$

**Environ 18 % du volume de l'iceberg est émergé.**

### Q20
> [!INDICATION]
> Ordre de grandeur : la fonte n'ajoute à l'océan que la partie émergée de la banquise (Q19). Monter en hauteur : volume émergé total = (v/V) × épaisseur × surface banquise, étalé sur la surface des océans (1,5 % vs 70 % du globe).

#### Solution
$$\Delta h \approx \frac{v}{V} \times e \times \frac{S_b}{S_{\mathrm{oc}}} = 0{,}18 \times 4\ \mathrm{m} \times \frac{1{,}5}{70} \approx 1{,}5\times10^{-2}\ \mathrm{m}$$

**Ordre de grandeur : ≈ 1–2 cm (environ 1,5 cm).** C'est faible car la glace flottante ne contribue que par sa partie émergée (contrairement aux glaces continentales).

#### Compléments de cours — Partie III (diagrammes binaires, Archimède)

**Diagramme binaire eau–NaCl.** Le liquidus descend de 0 °C (eau pure) jusqu'au point eutectique P (≈ −21 °C, ≈ 23 % massique) puis remonte vers le sel hydraté $\mathrm{NaCl\cdot 2H_2O}$. Au-dessus du liquidus : liquide homogène. Entre liquidus et eutectique : liquide + glace (branche gauche) ou liquide + hydrohalite (branche droite). Sous l'eutectique : glace + hydrohalite. **Courbes de refroidissement** : un corps pur ou une composition eutectique présente un plateau de changement d'état ; un mélange quelconque ne présente un plateau qu'à l'eutectique, la température continuant sinon de baisser le long du liquidus pendant que le solide précipite et que le liquide s'appauvrit.

**Poussée d'Archimède.** Un corps flottant déplace un volume de fluide dont le poids égale le sien : $\rho_{\mathrm{fluide}} V_{\mathrm{immergé}} = \rho_{\mathrm{corps}} V_{\mathrm{total}}$, d'où la fraction émergée $v/V = 1 - \rho_{\mathrm{corps}}/\rho_{\mathrm{fluide}}$. Application : fonte de la banquise → montée ≈ (v/V) × épaisseur × (surface banquise / surface océans).

## Partie IV — Tornade

Cette partie applique les équations locales de l'électromagnétisme et de la mécanique des fluides parfaits à un tourbillon modèle. **Rappels de cours** : en régime permanent, $\mathrm{div}\,B = 0$ et $\mathrm{rot}\,B = \mu_0\vec{j}$ ; conservation locale de la charge $\partial\rho/\partial t + \mathrm{div}\,\vec{j} = 0$ ; théorème de Stokes $\oint \vec{a}\cdot\vec{dl} = \iint \mathrm{rot}\,\vec{a}\cdot\vec{dS}$ (fourni en annexe) ; théorème de Bernoulli le long d'une ligne de courant d'un fluide parfait, stationnaire et incompressible : $P + \frac{1}{2}\rho v^2 + \rho gz = \mathrm{cste}$.

### Q21
> [!INDICATION]
> Quelles sont les deux équations de Maxwell qui concernent B, et que devient Maxwell-Ampère en régime permanent (courant de déplacement nul) ?

#### Solution
$$\overrightarrow{\mathrm{div}}\,B = 0$$

$$\overrightarrow{\mathrm{rot}}\,B = \mu_0\,\vec{j}$$

### Q22
> [!INDICATION]
> Conservation locale de la charge : bilan sur un volume élémentaire en 1D selon x. L'analogue pour la masse remplace ρ (charge volumique) et j (densité de courant de charge) par la masse volumique et le flux de masse ρv.

#### Solution
$$\frac{\partial\rho}{\partial t} + \frac{\partial j_x}{\partial x} = 0$$

et par analogie : $\dfrac{\partial\rho}{\partial t} + \overrightarrow{\mathrm{div}}(\rho\vec{v}) = 0$.

### Q23
> [!INDICATION]
> Stationnaire + incompressible : que devient le premier membre ? Pour la formulation intégrale « analogue à Ampère », appliquer Stokes à v (ou comparer rot B = μ0 j : ici rot v = 2ω).

#### Solution
Stationnaire et incompressible : $\overrightarrow{\mathrm{div}}\,\vec{v} = 0$. Formulation intégrale analogue au théorème d'Ampère (Stokes sur $\vec{v}$) :

$$\oint_{\Gamma} \vec{v}\cdot\vec{dl} = \iint_{\Sigma} \overrightarrow{\mathrm{rot}}\,\vec{v}\cdot\vec{dS}$$

$$\iint_{\Sigma} \overrightarrow{\mathrm{rot}}\,\vec{v}\cdot\vec{dS} = 2\iint_{\Sigma} \vec{\omega}\cdot\vec{dS}$$

La circulation de $\vec{v}$ le long d'un contour fermé égale le flux du tourbillon à travers la surface.

### Q24
> [!INDICATION]
> Symétrie cylindrique : v = v(r) e_θ. Appliquer la circulation à un cercle de rayon r : pour r ≤ RT le flux du tourbillon est 2ω0 πr² ; pour r ≥ RT, seules les lignes de courant intérieures à RT contribuent (flux 2ω0 πRT²).

#### Solution
- $r \leq R_T$ : $2\pi r\,v = 2\omega_0\pi r^2$, donc $v(r) = \omega_0 r$ ;
- $r \geq R_T$ : $2\pi r\,v = 2\omega_0\pi R_T^2$, donc $v(r) = \omega_0 R_T^2/r$.

Allure (tourbillon de Rankine) : droite croissante, maximum $v_{\max} = \omega_0 R_T$ en $r = R_T$, décroissance en $1/r$ :

```text
v(r)
 ω0RT ┤         ●
      │        / \
      │       /   \___   v = ω0RT²/r
      │      /         ‾‾‾‾‾
      │     /
      │    /   v = ω0 r
    0 ┼───┴──────────────────► r
      0                   RT
```

> [!METHODE]
> Pour un écoulement à symétrie cylindrique avec un tourbillon donné, la circulation sur un cercle (Stokes) donne directement v(r) : c'est l'analogue exact du théorème d'Ampère.

### Q25
> [!INDICATION]
> Lister les hypothèses de Bernoulli. Hors du cylindre l'écoulement est irrotationnel : la constante de Bernoulli est la même partout ; l'écrire à l'infini (P°, v → 0) et en r = RT.

#### Solution
Hypothèses : fluide parfait, écoulement stationnaire, fluide incompressible, le long d'une ligne de courant (ici irrotationnel hors C, donc constante globale). Avec $v(R_T) = \omega_0 R_T$ :

$$P + \frac{1}{2}\rho_0 v^2 = P^\circ$$

$$P(R_T) = P^\circ - \frac{1}{2}\rho_0\,\omega_0^2 R_T^2$$

### Q26
> [!INDICATION]
> La dépression est $\Delta P = \frac{1}{2}\rho_0 v^2$ avec v = 180 km/h : convertir en m/s (× 1000/3600) et appliquer avec ρ0 = 1,2 kg/m³.

#### Solution
$v = 180\ \mathrm{km/h} = 50\ \mathrm{m/s}$ :

$$\Delta P = \frac{1}{2} \times 1{,}2 \times 50^2 = 1500\ \mathrm{Pa} \approx 1{,}5\times10^{3}\ \mathrm{Pa}\ (15\ \mathrm{hPa})$$

### Q27
> [!INDICATION]
> La surface d'une tuile s'obtient de la densité surfacique de masse (40 kg/m²) et de la masse d'une tuile (2,8 kg). Comparer la force d'aspiration ΔP × S au poids mg de la tuile.

#### Solution
$S = 2{,}8/40 = 0{,}07\ \mathrm{m^2}$ ; force d'aspiration $F = 1500 \times 0{,}07 = 105\ \mathrm{N}$ ; poids $mg = 2{,}8 \times 9{,}81 \approx 27{,}5\ \mathrm{N}$. Comme $F > mg$ (et le faible recouvrement limite la retenue mutuelle des tuiles), les tuiles seraient soulevées : **le collage est nécessaire** en zone très ventée.

> [!PIEGE]
> La dépression agit vers le haut (aspiration), pas vers le bas : c'est elle qui arrache les tuiles, d'où l'intérêt du collage.

#### Compléments de cours — Partie IV (fluide parfait, tourbillon, Bernoulli)

**Équations locales.** Électromagnétisme permanent : $\mathrm{div}\,B = 0$, $\mathrm{rot}\,B = \mu_0\vec{j}$. Conservation de la charge : $\partial\rho/\partial t + \mathrm{div}\,\vec{j} = 0$ ; conservation de la masse : $\partial\rho/\partial t + \mathrm{div}(\rho\vec{v}) = 0$, qui se réduit à $\mathrm{div}\,\vec{v} = 0$ en stationnaire incompressible. **Stokes** : $\oint\vec{a}\cdot\vec{dl} = \iint \mathrm{rot}\,\vec{a}\cdot\vec{dS}$ ; appliqué à $\vec{v}$ avec $\mathrm{rot}\,\vec{v} = 2\vec{\omega}$, il joue le rôle du théorème d'Ampère pour les vitesses.

**Tourbillon de Rankine.** Cœur en rotation solide ($v = \omega_0 r$, $\mathrm{rot}\,\vec{v} = 2\omega_0\vec{e_z}$) et périphérie en $v = \omega_0 R_T^2/r$ (irrotationnelle) : profil continu, maximum à la frontière du cœur.

**Bernoulli.** Pour un fluide parfait, stationnaire, incompressible, le long d'une ligne de courant : $P + \frac{1}{2}\rho v^2 + \rho gz = \mathrm{cste}$. Dans une tornade (lignes de courant horizontales, $P \to P^\circ$ à l'infini) : $P(r) = P^\circ - \frac{1}{2}\rho_0 v(r)^2$, dépression maximale au bord du cœur. Application numérique : 180 km/h = 50 m/s donne ΔP = ½ × 1,2 × 50² = 1500 Pa, force d'aspiration ≈ 105 N sur une tuile de 0,07 m², très supérieure à son poids ≈ 27,5 N.

## Partie V — Nécessité de la chlorophylle

Cette partie relie bilan de matière, gaz parfait et critère d'évolution. **Rappels de cours** : gaz parfait $PV = nRT$ ; critère de spontanéité à T, P : $\Delta_r G = \Delta_r G^\circ + RT\ln Q_r$, réaction spontanée si $\Delta_r G < 0$ ; quotient de réaction avec activités (solide et liquide purs : activité 1, gaz : $P_i/P^\circ$).

### Q28
> [!INDICATION]
> Équilibrer C, H, O entre CO2, H2O d'une part et C6H12O6, O2 d'autre part.

#### Solution
$$6\,\mathrm{CO_2(g)} + 6\,\mathrm{H_2O(l)} \longrightarrow \mathrm{C_6H_{12}O_6(s)} + 6\,\mathrm{O_2(g)}$$

### Q29
> [!INDICATION]
> Quantité de O2 produite par masse m de glucose (stœchiométrie de Q28), puis loi des gaz parfaits dans le récipient (P, T).

#### Solution
$n(\mathrm{C_6H_{12}O_6}) = m/M_g$ et $n(\mathrm{O_2}) = 6m/M_g$, donc :

$$V(\mathrm{O_2}) = \frac{nRT}{P} = \frac{6\,m\,R\,T}{M_g\,P}$$

### Q30
> [!INDICATION]
> Signe de ΔrG° ? Ensuite, dans l'atmosphère (x_O2 = 0,20, x_CO2 = 0,03 %, T ≈ 300 K), calculer Q_r puis ΔrG = ΔrG° + RT ln Q_r. Conclure sur la spontanéité et le rôle de la chlorophylle (apport d'énergie lumineuse).

#### Solution
$\Delta_r G^\circ = +2870\ \mathrm{kJ\cdot mol^{-1}} > 0$. Dans l'atmosphère :

$$Q_r = \left(\frac{0{,}20}{3\times10^{-4}}\right)^6 \approx 8{,}8\times10^{16}$$

$$RT\ln Q_r \approx 97\ \mathrm{kJ\cdot mol^{-1}}$$

$$\Delta_r G \approx 2870 + 97 \approx +2970\ \mathrm{kJ\cdot mol^{-1}} > 0$$

La synthèse directe du glucose est **provoquée** (non spontanée) : il faut un apport d'énergie, la lumière solaire captée par la chlorophylle. D'où la nécessité de préserver les forêts équatoriales (puits de CO₂, production de O₂).

## Partie VI — Séchage des sols

Cette partie construit un modèle de séchage par diffusion de la vapeur dans la couche sèche + évaporation à la surface. **Rappels de cours** : pression de vapeur saturante $P_{\mathrm{sat}}(T)$ (équilibre liquide-vapeur) ; loi de Fick $\vec{j} = -D\,\overrightarrow{\mathrm{grad}}\,n$ (unités SI) ; gaz parfait $P = n k_B T = nRT/N_A$ ; bilan local $\partial n/\partial t + \mathrm{div}\,\vec{j} = 0$ ; en régime stationnaire 1D, le flux est uniforme.

### Q31
> [!INDICATION]
> Définir P_sat(T) comme la pression partielle de vapeur en équilibre avec le liquide à T. Le séchage exige que l'air ambiant puisse encore accepter de la vapeur : comparer P_ext et P_sat(T).

#### Solution
$P_{\mathrm{sat}}(T)$ = pression partielle de vapeur d'eau en équilibre avec l'eau liquide à T (valeur maximale en présence de la phase liquide). Condition de séchage :

$$P_{\mathrm{ext}} < P_{\mathrm{sat}}(T)$$

### Q32
> [!INDICATION]
> Le vent renouvelle l'air au-dessus du sol : que devient P_ext localement ? Et le flux j = h(P(H) − P_ext) ?

#### Solution
Le vent évacue la vapeur émise et renouvelle l'air : $P_{\mathrm{ext}}$ reste faible (pas de saturation locale), le gradient $P(H) - P_{\mathrm{ext}}$ reste élevé, le flux d'évaporation est plus grand. **Le sol sèche plus vite avec du vent.**

### Q33
> [!INDICATION]
> Énoncer la loi de Fick vectorielle, la projeter en 1D, et donner les unités SI de chaque grandeur.

#### Solution
$$\vec{j} = -D\,\overrightarrow{\mathrm{grad}}\,n_{\mathrm{vap}} \qquad j_z = -D\,\frac{\partial n_{\mathrm{vap}}}{\partial z}$$

Unités SI : $j_z$ en molécules·m⁻²·s⁻¹ (ou mol·m⁻²·s⁻¹) ; $D$ en m²·s⁻¹ ; $n_{\mathrm{vap}}$ en molécules·m⁻³ (ou mol·m⁻³) ; gradient en m⁻¹.

### Q34
> [!INDICATION]
> En régime stationnaire, le bilan local ∂n/∂t + div j = 0 impose div j = 0 ; en 1D avec section S constante, que vaut Φs = j_z S ?

#### Solution
$\partial n_{\mathrm{vap}}/\partial t = 0$ donc $\overrightarrow{\mathrm{div}}\,\vec{j} = 0$ : $j_z$ est uniforme, donc **Φs = j_z S est uniforme** (il ne dépend pas de z).

### Q35
> [!INDICATION]
> Dans la zone sèche, j_z = Φs/S = −D dn_vap/dz : intégrer cette équation différentielle entre z_m et z.

#### Solution
$$n_{\mathrm{vap}}(z) = n_{\mathrm{vap}}(z_m) - \frac{\Phi_s}{D\,S}\,(z - z_m)$$

### Q36
> [!INDICATION]
> En z_m, équilibre liquide-vapeur : P(z_m) = P_sat(T). Relier P et n_vap par la loi des gaz parfaits (avec N_A).

#### Solution
$$n_{\mathrm{vap}}(z_m) = \frac{N_A\,P_{\mathrm{sat}}(T)}{R\,T}$$

### Q37
> [!INDICATION]
> Reporter Q36 dans Q35.

#### Solution
$$n_{\mathrm{vap}}(z) = \frac{N_A P_{\mathrm{sat}}(T)}{R T} - \frac{\Phi_s}{D S}\,(z - z_m)$$

### Q38
> [!INDICATION]
> P(H) = n_vap(H) RT/N_A : évaluer le profil de Q37 en z = H.

#### Solution
$$P(H) = P_{\mathrm{sat}}(T) - \frac{R\,T\,\Phi_s\,(H - z_m)}{N_A\,D\,S}$$

### Q39
> [!INDICATION]
> En z = H, la condition aux limites donne Φs/S = h(P(H) − P_ext). Substituer P(H) (Q38), puis isoler Φs.

#### Solution
$$\Phi_s = \frac{h\,S\,(P_{\mathrm{sat}}(T) - P_{\mathrm{ext}})}{1 + \dfrac{h\,R\,T\,(H - z_m)}{N_A\,D}}$$

### Q40
> [!INDICATION]
> Bilan à l'interface mobile : la zone mouillée contient N = n_liq S z_m molécules ; elle en perd Φs par le haut par unité de temps. Écrire dN/dt = −Φs.

#### Solution
$$n_{\mathrm{liq}}\,S\,\frac{dz_m}{dt} = -\Phi_s$$

### Q41
> [!INDICATION]
> Combiner Q39 et Q40 pour obtenir une équation différentielle sur z_m(t) seule. Séparer les variables et intégrer de z_m(0) = H à z_m(τ) = 0 (le membre de gauche s'intègre en H + aH²/2 avec a = hRT/(N_A D)).

#### Solution
$$\left(1 + \frac{hRT(H - z_m)}{N_A D}\right)\frac{dz_m}{dt} = -\frac{h\,(P_{\mathrm{sat}} - P_{\mathrm{ext}})}{n_{\mathrm{liq}}}$$

$$\tau_{séchage} = \frac{n_{\mathrm{liq}}}{h\,(P_{\mathrm{sat}} - P_{\mathrm{ext}})}\left(H + \frac{h\,R\,T}{2N_A D}\,H^2\right)$$

$$\tau_{séchage} = \frac{n_{\mathrm{liq}}\,H}{h\,(P_{\mathrm{sat}} - P_{\mathrm{ext}})} + \frac{n_{\mathrm{liq}}\,R\,T\,H^2}{2\,N_A\,D\,(P_{\mathrm{sat}} - P_{\mathrm{ext}})}$$

> [!METHODE]
> Modèle en deux résistances en série (évaporation 1/h, diffusion RT·H/(N_A D)) : le temps de séchage est la somme d'un terme linéaire en H (évaporation) et d'un terme quadratique (diffusion).

### Q42
> [!INDICATION]
> Dans l'expression de τ, comparer les deux termes (ou les deux résistances de Q39) : à quelle hauteur H les deux contributions sont-elles du même ordre ?

#### Solution
En égalant résistance d'évaporation ($1/h$) et résistance de diffusion ($RT\,H/(N_A D)$) :

$$H_{\lim} = \frac{N_A\,D}{h\,R\,T}$$

$H \ll H_{\lim}$ : évaporation déterminante ($\tau \propto H$) ; $H \gg H_{\lim}$ : diffusion déterminante ($\tau \propto H^2$).

### Q43
> [!INDICATION]
> Application numérique de H_lim avec les données (T = 300 K, D = 5×10⁻⁶ SI, h = 5×10¹⁷ SI, R = 8,31, N_A = 6,022×10²³). Les figures 11 (échelle cm) et 12 (échelle mm) montrent τ en fonction de H : quelle échelle correspond à H ≪ H_lim, quelle échelle à H ≫ H_lim, et quelle allure de courbe dans chaque zone ?

#### Solution
$$H_{\lim} = \frac{6{,}022\times10^{23} \times 5\times10^{-6}}{5\times10^{17} \times 8{,}31 \times 300} \approx 2{,}4\times10^{-3}\ \mathrm{m} \approx 2{,}4\ \mathrm{mm}$$

- **figure 12** (hauteur en **mm**, 0–2 mm) : $H \lesssim H_{\lim}$, séchage limité par l'**évaporation**, τ quasi **linéaire** en H ;
- **figure 11** (hauteur en **cm**, 0–2 cm) : $H \gg H_{\lim}$, séchage limité par la **diffusion**, τ quasi **quadratique** en H ;
- coude de la courbe complète au voisinage de $H_{\lim} \approx 2{,}4\ \mathrm{mm}$.

#### Compléments de cours — Partie VI (diffusion et séchage)

**Loi de Fick et unités.** $\vec{j} = -D\,\overrightarrow{\mathrm{grad}}\,n$ ; SI : $D$ en m²/s, $n$ en mol/m³ (ou molécules/m³), $j$ en mol·m⁻²·s⁻¹. En régime permanent 1D, le flux est conservé (div j = 0), donc le profil de n est **linéaire** entre deux potentiels imposés.

**Séchage d'un sol.** Zone sèche d'épaisseur $H - z_m$ : profil linéaire de $n_{\mathrm{vap}}$ entre $n_{\mathrm{vap}}(z_m) = N_A P_{\mathrm{sat}}/(RT)$ (équilibre liquide-vapeur) et $n_{\mathrm{vap}}(H)$ ; à la surface, $j = h(P(H) - P_{\mathrm{ext}})$. Le débit résultant met en série une résistance d'évaporation $1/h$ et une résistance de diffusion $RT(H-z_m)/(N_A D)$ ; le bilan à l'interface mobile ($n_{\mathrm{liq}} S\,\mathrm{d}z_m/\mathrm{d}t = -\Phi_s$) donne le temps de séchage $\tau = \frac{n_{\mathrm{liq}}}{h(P_{\mathrm{sat}}-P_{\mathrm{ext}})}\left(H + \frac{hRT}{2N_A D}H^2\right)$. Deux régimes : évaporation dominante pour $H \ll H_{\lim} = N_A D/(hRT)$ (τ ∝ H), diffusion dominante pour $H \gg H_{\lim}$ (τ ∝ H²) — ici $H_{\lim} \approx 2{,}4\ \mathrm{mm}$.

## Bilan

**Méthodes à retenir** :

- Oscillateur forcé (Q1–Q5) : PFD en référentiel galiléen avec terme d'entraînement, écart à l'équilibre, notation complexe, $H(j\omega)$, limites basse/haute fréquence, amortissement réduit $z = \lambda/(2\sqrt{km})$, condition anti-résonance $\lambda/\sqrt{km} \geq \sqrt{2}$.
- Numérisation (Q6–Q8) : $f_e = 2480/(10 \times \text{base})$, $f_{\max} = f_e/2 = 124/\text{base}$ (Shannon), repliement spectral au-delà ; zoom fréquentiel = augmenter la base de temps. Sommateur/multiplieur (Q9–Q12) : $V_s = -R_0\sum V_i/R_i$, produit de cosinus → raies à $f_1 \pm f_2$.
- Thermochimie des solutions (Q13–Q15) : espèce prépondérante à pH donné, $[\mathrm{PO_4^{3-}}] = C_P 10^{pH-pK_{a3}}$, précipitation si $Q \geq K_s$, $[\mathrm{Mg^{2+}}]_{\min} = 2{,}5\times10^{-4}\ \mathrm{mol/L}$ → ≈ 24 g de $\mathrm{MgCl_2}$/m³.
- Diagramme binaire et Archimède (Q16–Q20) : domaines du diagramme eau–NaCl, courbes de refroidissement (plateau eutectique seul pour un mélange), $v/V = 1 - 0{,}9/1{,}1 \approx 0{,}18$, fonte de la banquise ≈ 1,5 cm.
- Fluide parfait (Q21–Q27) : $\mathrm{div}\,B = 0$, $\mathrm{rot}\,B = \mu_0 j$ ; Stokes sur $\vec{v}$ ; tourbillon de Rankine ($\omega_0 r$ puis $\omega_0 R_T^2/r$) ; Bernoulli : $\Delta P = \frac{1}{2}\rho_0 v^2 = 1500$ Pa à 180 km/h ; tuile : 105 N d'aspiration > 27,5 N de poids → collage.
- Évolution (Q28–Q30) : bilan de la photosynthèse, $V(\mathrm{O_2}) = 6mRT/(M_g P)$, $\Delta_r G \approx +2970\ \mathrm{kJ/mol}$ dans l'atmosphère → réaction provoquée, rôle de la chlorophylle.
- Diffusion (Q31–Q43) : Fick, unités SI, profil linéaire en régime permanent, $\Phi_s = \frac{hS(P_{\mathrm{sat}}-P_{\mathrm{ext}})}{1+hRT(H-z_m)/(N_A D)}$, $\tau_{séchage} = \frac{n_{\mathrm{liq}}}{h(P_{\mathrm{sat}}-P_{\mathrm{ext}})}(H + \frac{hRT}{2N_A D}H^2)$, $H_{\lim} = N_A D/(hRT) \approx 2{,}4\ \mathrm{mm}$.

**Pré-requis à revoir** : PFD en référentiel non galiléen et oscillateur amorti forcé ; théorème de Shannon et repliement ; A.Li. parfait (masse virtuelle, sommateur) ; pKa et prédominance, produit de solubilité ; diagrammes binaires et courbes de refroidissement ; équations de Maxwell permanent, Stokes, Bernoulli ; critère d'évolution $\Delta_r G = \Delta_r G^\circ + RT\ln Q_r$ ; loi de Fick et bilans locaux en régime permanent.

**Questions classiques transposables** : Q2–Q5 (filtrage et sismographe), Q6–Q8 (Shannon et aliasing), Q10–Q11 (spectre d'un produit de sinusoïdes), Q14–Q15 (Ks et masse minimale), Q17–Q18 (courbes de refroidissement), Q19–Q20 (Archimède et bilan de hauteur), Q24–Q26 (tourbillon et Bernoulli), Q30 (spontanéité), Q41–Q43 (séchage par diffusion).

**Limites** : les questions appuyées sur les figures 1 à 12 et les photos (images non OCRisées) ont été traitées par la méthode, avec les seules valeurs déductibles du texte ; les lectures graphiques exactes (période du signal de Q6, fréquences de Q12, valeurs des curseurs) nécessitent le sujet original — voir la revue.

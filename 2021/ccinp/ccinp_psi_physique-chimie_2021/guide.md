# CCINP PSI — Physique-chimie 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 18/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/daeea3df011cc0d1ac70c2fc8071ff44b360a7be#diff-b4ebb8a114182d0b58e2f59d333b55f4d3cd7a759dd018acb0bfba7987eca8a6) |

## Présentation du sujet

Épreuve spécifique filière PSI de Physique-Chimie du concours CCINP, session 2021 (PSI2PC, durée 4 h, **calculatrices interdites**). Le sujet, « Étude de quelques phénomènes naturels et environnementaux », comporte **six parties toutes indépendantes et 43 questions** (Q1 à Q43).

**Découpage et notions du programme mobilisées** :

- **Partie I — Séisme (Q1–Q12)** : I.1, étude du sismographe (Q1–Q5) — oscillateur harmonique amorti forcé, équation différentielle, fonction de transfert, diagramme de Bode, filtre passe-haut du second ordre, résonance ; I.2, spectre d'un signal numérique (Q6–Q12) — oscilloscope numérique (2 480 échantillons, 10 carreaux), fréquence d'échantillonnage, théorème de Shannon, repliement spectral, sommateur à A.Li. et multiplieur (produit de deux sinusoïdes, formules de trigonométrie).
- **Partie II — Eutrophisation (Q13–Q15)** : diagrammes de prédominance (pKa), espèce prépondérante à pH donné, produit de solubilité $K_s$, quotient de réaction, masse minimale de réactif.
- **Partie III — Composition et fonte de la banquise (Q16–Q20)** : diagramme binaire eau–NaCl (liquidus, eutectique), courbes de refroidissement (corps pur vs mélange), poussée d'Archimède, bilan de hauteur d'eau.
- **Partie IV — Tornade (Q21–Q27)** : équations de Maxwell en régime permanent, conservation locale de la charge et de la masse, théorème de Stokes, tourbillon (rot v = 2ω), théorème de Bernoulli, dépression, équilibre des forces sur une tuile.
- **Partie V — Nécessité de la chlorophylle (Q28–Q30)** : équation bilan, gaz parfait, enthalpie libre de réaction $\Delta_r G = \Delta_r G^\circ + RT\ln Q_r$, spontanéité.
- **Partie VI — Séchage des sols (Q31–Q43)** : pression de vapeur saturante, loi de Fick et unités, régime stationnaire, profil de densité de vapeur, condition aux limites à l'interface sol-atmosphère, bilan à l'interface mobile, temps de séchage, hauteur limite entre régime d'évaporation et régime de diffusion.

**Difficulté et gestion du temps** : 4 h pour 43 questions, soit environ 5–6 minutes par question en moyenne ; les six parties étant indépendantes, il ne faut pas rester bloqué sur une question. **Questions abordables à ne pas laisser passer** : Q13–Q15 (pKa et $K_s$ directs), Q19 (Archimède), Q21–Q22 (cours), Q26 (application numérique de Bernoulli), Q28–Q29 (bilan et gaz parfait), Q31–Q34 (définitions et loi de Fick), Q6 (fréquence d'échantillonnage). Plus délicates : Q4–Q5 (conditions asymptotiques et amortissement), Q8 (repliement spectral), Q24 (tourbillon), Q41–Q43 (mise en équation du séchage).

## Partie I — Séisme

Cette partie enchaîne la modélisation mécanique du sismographe (I.1, Q1–Q5) et l'étude de la numérisation du signal (I.2, Q6–Q12). **Rappels de cours** : PFD dans un référentiel non galiléen (terme d'entraînement $-m\vec{a}_e$) ; oscillateur amorti forcé, pulsation propre $\omega_0 = \sqrt{k/m}$, coefficient d'amortissement $\sigma = \lambda/(2m\omega_0)$ (notation de la figure 2) ; fonction de transfert $H(j\omega) = \underline{U}/\underline{Z_S}$ en notation complexe ; critère de Shannon (le spectre s'arrête à $f_{\max} = f_e/2$, que la fréquence du signal ne doit pas dépasser) ; A.Li. parfait en régime linéaire ($V_+ = V_-$, aucun courant d'entrée) ; produit de deux cosinus (formule de trigo fournie en annexe).

### Q1
> [!INDICATION]
> Faire le bilan des forces sur la masse M dans le référentiel galiléen (le référentiel lié au sol n'est pas galiléen quand le sol bouge : prévoir le terme d'entraînement $-m\ddot{z}_S$). La longueur du ressort s'exprime avec la cote relative $z$ et la hauteur $h$ du support ; la force de l'amortisseur est donnée par l'énoncé.

> [!INDICATION]
> Pour $z_{\mathrm{eq}}$ : annuler la résultante à l'équilibre sans séisme ($z_S = 0$, $z$ constante), puis poser $u = z - z_{\mathrm{eq}}$ et éliminer les termes constants.

#### Solution
Dans le référentiel galiléen, la cote de M est $z_S + z$ et celle du sommet H du support $z_S + h$ ; la masse étant suspendue sous H, la longueur du ressort vaut $h - z$. Forces sur M : poids $-mg\,\vec{e_z}$, rappel du ressort $+k(h - z - l_0)\,\vec{e_z}$, amortisseur $-\lambda\dot{z}\,\vec{e_z}$ (expression de l'énoncé, qui porte sur la cote de M relative au sol, donc au support). D'où :

$$m\left(\ddot{z} + \ddot{z}_S\right) = k(h - z - l_0) - mg - \lambda\dot{z}$$

Position d'équilibre (sans séisme) :

$$z_{\mathrm{eq}} = h - l_0 - \frac{mg}{k}$$

Avec $u = z - z_{\mathrm{eq}}$ :

$$m\ddot{u} + \lambda\dot{u} + ku = -m\ddot{z}_S$$

Le mouvement du sol n'intervient que par le terme d'inertie $-m\ddot{z}_S$, qui vaut $m\omega^2 Z_0\cos(\omega t)$ pour $z_S = Z_0\cos(\omega t)$.

> [!METHODE]
> Sismographe = masse suspendue à un support qui bouge : écrire le PFD dans le référentiel galiléen avec la cote absolue $z_S + z$, puis revenir à la cote relative $z$ ; l'écart à l'équilibre $u$ élimine poids et termes constants.

> [!PIEGE]
> Ressort et amortisseur relient la masse au support, qui bouge avec le sol : leurs forces ne dépendent que de la cote relative $z$ et de sa dérivée. Il n'y a donc pas de terme en $\lambda\dot{z}_S$ ; le mouvement du sol n'apparaît que dans l'accélération absolue $\ddot{z} + \ddot{z}_S$.

### Q2
> [!INDICATION]
> Passer en notation complexe ($u = U e^{j\omega t}$, $z_S = Z_S e^{j\omega t}$) dans l'équation de Q1 et isoler $U/Z_S$. Pour le type de filtre, regarder les limites $\omega \to 0$ et $\omega \to \infty$ de $|H|$.

#### Solution
$$\left(k - m\omega^2 + j\lambda\omega\right)U = m\omega^2\,Z_S$$

$$H(j\omega) = \frac{U}{Z_S} = \frac{m\omega^2}{k - m\omega^2 + j\lambda\omega}$$

$|H| \to 0$ quand $\omega \to 0$ et $|H| \to 1$ quand $\omega \to \infty$ : c'est un filtre **passe-haut du second ordre**. On reconnaît la seconde forme de la figure 2, avec $H_0 = -1$, $\omega_0 = \sqrt{k/m}$ et $\sigma = \lambda/(2\sqrt{km})$.

### Q3
> [!INDICATION]
> L'amplitude de la réponse forcée est $U = |H(j\omega)|\,Z_0$ : calculer le module de $H$ (module du numérateur sur module du dénominateur).

#### Solution
$$U = Z_0\,\frac{m\omega^2}{\sqrt{(k - m\omega^2)^2 + \lambda^2\omega^2}}$$

### Q4
> [!INDICATION]
> $U = Z_0$ équivaut à $|H| = 1$ : diviser numérateur et dénominateur de $|H|^2$ par $m^2\omega^4$ pour faire apparaître les deux rapports sans dimension ; chacun doit être négligeable devant 1.

> [!INDICATION]
> Dans la limite haute fréquence, quel est le signe et la phase de $H(j\omega)$ ? Interpréter physiquement (la masse reste-t-elle fixe dans le référentiel galiléen ?).

#### Solution
$$|H|^2 = \frac{1}{\left(1 - \dfrac{k}{m\omega^2}\right)^2 + \left(\dfrac{\lambda}{m\omega}\right)^2}$$

Les deux conditions sont :

$$\frac{k}{m\omega^2} \ll 1 \ (\omega \gg \omega_0 = \sqrt{k/m})$$

$$\frac{\lambda}{m\omega} \ll 1$$

Alors $H \approx -1$, donc $U \approx Z_0$. La suspension est **souple** (pulsation propre très inférieure à la pulsation d'excitation) et la masse vibre en **opposition de phase** avec le sol ($u \approx -z_S$ : M reste quasi immobile dans le référentiel galiléen).

> [!PIEGE]
> Ne pas confondre « souple » et « rigide » : une suspension souple a une petite pulsation propre $\omega_0$, et c'est justement le fonctionnement à $\omega \gg \omega_0$ qui donne la fidélité de mesure.

### Q5
> [!INDICATION]
> Identifier $H$ à la seconde forme de la figure 2 pour exprimer le coefficient d'amortissement $\sigma$ en fonction de $\lambda$, $k$ et $m$. Les courbes de cette figure montrent que le pic disparaît quand $\sigma$ est assez grand.

> [!INDICATION]
> Chercher à quelle condition $|H|$ n'a pas de maximum : avec $x = \omega/\omega_0$ et $y = 1/x^2$, $1/|H|^2$ est un polynôme du second degré en $y$.

#### Solution
Le dénominateur de $H$ s'écrit $m(\omega_0^2 - \omega^2 + 2j\sigma\omega_0\omega)$ avec $2\sigma\omega_0 = \lambda/m$, donc $\sigma = \lambda/(2\sqrt{km})$. Avec $x = \omega/\omega_0$ :

$$|H| = \frac{x^2}{\sqrt{(1 - x^2)^2 + 4\sigma^2 x^2}}$$

En posant $y = 1/x^2$, on a $1/|H|^2 = (y - 1)^2 + 4\sigma^2 y$. Ce polynôme en $y$ est minimal pour $y = 1 - 2\sigma^2$ : il n'y a un maximum de $|H|$ (résonance) à une pulsation réelle que si $1 - 2\sigma^2 > 0$.

La résonance est donc évitée pour $\sigma \geq 1/\sqrt{2}$, ce qu'illustre la figure 2 (pic marqué pour $\sigma = 0{,}02$, aucun dépassement pour $\sigma = 3$). La condition s'écrit :

$$\frac{\lambda}{\sqrt{km}} \geq \sqrt{2}$$

### Q6
> [!INDICATION]
> Pour la période : compter les périodes visibles sur les 10 carreaux de l'écran (base de temps 250 µs par carreau) ; l'oscilloscope affiche aussi la fréquence en bas de l'écran.

> [!INDICATION]
> Durée d'enregistrement = 10 carreaux × base de temps ; fréquence d'échantillonnage $f_e$ = nombre d'échantillons / durée. Comparer ensuite $f_{\max}$ à $f_e$ (critère de Shannon).

#### Solution
Durée $= 10 \times 250\ \mu\mathrm{s} = 2{,}5\ \mathrm{ms}$. Sur l'oscillogramme 1, on compte environ 3,75 périodes sur les 10 carreaux de l'écran, soit un peu moins de 2,7 carreaux par période :

$$T \approx \frac{2{,}5\ \mathrm{ms}}{3{,}75} \approx 0{,}67\ \mathrm{ms}$$

$$f = \frac{1}{T} \approx 1{,}5\ \mathrm{kHz}$$

C'est la valeur indiquée par le fréquencemètre de l'oscilloscope, en bas de l'écran (1,49995 kHz). Les 2 480 échantillons sont répartis sur la durée d'enregistrement :

$$f_e = \frac{2480}{2{,}5\times10^{-3}\ \mathrm{s}} = 992\ \mathrm{kHz} \approx 1\ \mathrm{MHz}$$

$$f_{\max} = \frac{f_e}{2} = 496\ \mathrm{kHz}$$

ce qui correspond au curseur 2 : la plus haute fréquence du spectre est la moitié de la fréquence d'échantillonnage. D'après le critère de Shannon ($f_e > 2f$), c'est la plus haute fréquence qu'un échantillonnage à $f_e$ restitue sans ambiguïté.

### Q7
> [!INDICATION]
> Dilater l'échelle des fréquences = diminuer $f_{\max} = f_e/2$ = diminuer $f_e$ = augmenter la durée d'enregistrement : quel réglage de l'oscilloscope augmente la durée de balayage ?

> [!INDICATION]
> Exprimer $f_{\max}$ en fonction de la base de temps seule (les 2 480 échantillons et les 10 carreaux sont fixes), puis lire la base de temps en bas de l'oscillogramme 2 pour prévoir la nouvelle valeur.

#### Solution
On **augmente la base de temps**, en gardant $f_e > 2f$. C'est cohérent avec l'oscillogramme 2 : la base de temps y vaut 25 ms/div, cent fois plus qu'à la Q6 ; l'axe des fréquences s'arrête à 4,96 kHz (curseur X2) et le pic se pointe sans difficulté à 1,500 kHz (curseur X1), fréquence trouvée à la Q6. La nouvelle valeur était prévisible :

$$f_{\max} = \frac{2480}{2 \times 10 \times \text{base}} = \frac{124}{\text{base}}$$

(base en secondes), soit ici :

$$f_{\max} = \frac{124}{25\times10^{-3}\ \mathrm{s}} = 4{,}96\ \mathrm{kHz}$$

La base de temps a été multipliée par 100, donc $f_{\max}$ a été divisée par 100.

### Q8
> [!INDICATION]
> Lire la nouvelle base de temps en bas de l'oscillogramme 3 et en déduire $f_e$ et $f_{\max}$. Le critère de Shannon est-il encore respecté pour le signal de la Q6 ?

> [!INDICATION]
> Quand $f > f_e/2$, le spectre se replie : la raie n'apparaît plus à $f$, mais à une fréquence image qui se calcule avec $f_e$ et $f$.

#### Solution
Sur l'oscillogramme 3, la base de temps est passée à 100 ms/div : la durée d'enregistrement vaut 1 s, donc

$$f_e = \frac{2480}{1\ \mathrm{s}} = 2{,}48\ \mathrm{kHz}$$

et $f_{\max} = f_e/2 = 1{,}24\ \mathrm{kHz}$, valeur lue par le curseur X2. La fréquence du signal, $f = 1{,}5\ \mathrm{kHz}$, est désormais supérieure à $f_e/2$ : le critère de Shannon ($f_e > 2f = 3\ \mathrm{kHz}$) n'est plus respecté et le spectre se **replie**. La raie apparaît à la fréquence image :

$$f_e - f = 2{,}48 - 1{,}50 = 0{,}98\ \mathrm{kHz} \approx 1\ \mathrm{kHz}$$

C'est la valeur pointée par le curseur X1, à la résolution de l'affichage près. Le 1 kHz affiché n'est pas la fréquence du signal : c'est son image par repliement spectral.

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
    V0 ┤               │       │
       │               │       │
kV0²/2 ┤       │       │       │               │
       │       │       │       │               │
       └───────┴───────┴───────┴───────────────┴────► f
             f2−f1     f1      f2            f1+f2
```

Le tracé est fait pour $f_1 < f_2 < 2f_1$ (cas de la Q12) et $V_0 < 20\ \mathrm{V}$, de sorte que $kV_0^2/2 < V_0$ ; le signe moins global de $V_s$ ne change pas les amplitudes.

### Q11
> [!INDICATION]
> Reprendre Q9 avec $R_0 = R_1 = R_2 = 2R_3$ : quel coefficient devant $V_m$ ? Quelles raies du spectre de Q10 changent, lesquelles sont inchangées ?

#### Solution
$V_s = -(V_1 + V_2 + 2V_m)$ : les raies à $f_1$ et $f_2$ gardent l'amplitude $V_0$, celles à $|f_1-f_2|$ et $f_1+f_2$ passent à l'amplitude $kV_0^2$ (doublées).

### Q12
> [!INDICATION]
> Repérer les quatre pics du spectre : deux sont pointés par les curseurs, les deux autres se lisent avec l'échelle horizontale (valeur « Div », ou $f_{\max}$ déduite de la base de temps).

> [!INDICATION]
> Les pics n'ont pas tous la même hauteur : lesquels sont les raies directes, lesquels viennent du produit ? Vérifier ensuite que les quatre fréquences sont bien de la forme $f_1$, $f_2$, $f_1+f_2$ et $|f_1-f_2|$.

#### Solution
Le spectre de $V_s$ (oscillogramme 4) présente quatre pics. Avec une base de temps de 50 ms/div, $f_{\max} = 124/0{,}05 = 2{,}48\ \mathrm{kHz}$ pour 10 carreaux, soit environ 250 Hz par carreau (valeur « Div » affichée). Le curseur X1 pointe le premier pic à 300 Hz et le curseur X2 le troisième à 900 Hz ; avec l'échelle, le deuxième pic (à 2,4 carreaux) est à 600 Hz et le quatrième (à 6 carreaux) à 1 500 Hz.

Les pics à 300 Hz et 1 500 Hz ont la même hauteur (4,0 dB au curseur X1), plus faible que celle des pics à 600 Hz et 900 Hz (9,4 dB au curseur X2) : ce sont les deux raies du produit, $f_- = |f_1 - f_2| = 300\ \mathrm{Hz}$ et $f_+ = f_1 + f_2 = 1\,500\ \mathrm{Hz}$, et les deux pics les plus hauts sont les raies directes $f_1$ et $f_2$. En prenant $f_1 < f_2$ :

$$f_1 = \frac{f_+ - f_-}{2} = 600\ \mathrm{Hz}$$

$$f_2 = \frac{f_+ + f_-}{2} = 900\ \mathrm{Hz}$$

**Les deux fréquences valent 600 Hz et 900 Hz**, valeurs qui sont bien celles des deux pics les plus hauts (les rôles de $f_1$ et $f_2$ sont interchangeables).

> [!PIEGE]
> La plus petite fréquence du spectre n'est pas toujours $|f_1 - f_2|$ : si $f_2 > 2f_1$, c'est $f_1$. La hauteur des pics et la vérification somme/différence lèvent l'ambiguïté.

#### Compléments de cours — Partie I (oscillateur forcé, échantillonnage, électronique)

**Oscillateur amorti forcé.** Équation canonique $m\ddot{u} + \lambda\dot{u} + ku = F(t)$ ; pulsation propre $\omega_0 = \sqrt{k/m}$, coefficient d'amortissement $\sigma = \lambda/(2m\omega_0)$ (forme canonique $\ddot{u} + 2\sigma\omega_0\dot{u} + \omega_0^2 u = F/m$). Pour le sismographe, $F = -m\ddot{z}_S$ et, en sinusoïdal forcé, $H(j\omega) = \frac{\omega^2}{\omega_0^2 - \omega^2 + 2j\sigma\omega_0\omega}$ : passe-haut, gain 1 et phase π à haute fréquence (la masse reste fixe dans le référentiel galiléen, $u \approx -z_S$). Résonance d'amplitude absente pour $\sigma \geq 1/\sqrt{2}$.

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

$$[\mathrm{Mg^{2+}}]_{\min} = \frac{K_s}{[\mathrm{PO_4^{3-}}][\mathrm{NH_4^+}]} = \frac{10^{-11}}{5\times10^{-6} \times 8\times10^{-3}}$$

$$[\mathrm{Mg^{2+}}]_{\min} = 2{,}5\times10^{-4}\ \mathrm{mol\cdot L^{-1}}$$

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
> Repérer le liquidus (les deux branches qui se rejoignent en P) et l'horizontale passant par P. Au-dessus du liquidus, une seule phase ; dans chacun des trois autres domaines, deux phases.

> [!INDICATION]
> L'abscisse est le pourcentage massique en NaCl : quel solide cristallise en premier quand on refroidit un mélange pauvre en sel ? un mélange riche en sel ?

#### Solution
- **I** : liquide + glace ;
- **II** : liquide homogène (solution aqueuse) ;
- **III** : liquide + sel solide (solution saturée en équilibre avec $\mathrm{NaCl(s)}$ ; en toute rigueur, à ces températures, le sel cristallise sous la forme hydratée $\mathrm{NaCl\cdot 2H_2O}$) ;
- **IV** : deux solides non miscibles, glace + sel solide.

### Q17
> [!INDICATION]
> Placer l'eau de mer sur le diagramme (le tableau de données donne la masse de sels par kg d'eau) et suivre la verticale correspondante de 15 °C à −30 °C : quels domaines traverse-t-on, et à quelles températures ?

> [!INDICATION]
> La température peut-elle rester constante pendant que la glace se forme seule, alors que la composition du liquide change ? Et quand trois phases coexistent ?

#### Solution
L'eau de mer contient environ 34 g de sels par kg d'eau d'après les données, soit environ 3 % en masse : sa composition est très à gauche de P, et elle commence à geler à −1,8 °C (énoncé). Allure de la courbe de refroidissement (congélateur à −30 °C) :

```text
T (°C)
   15 ┤●
      │ \   liquide seul : T diminue
 −1,8 ┤  ●   rupture de pente : les premiers cristaux de glace apparaissent
      │     \
      │        \   glace + saumure qui se concentre : T baisse moins vite (on suit le liquidus)
      │           \
≈ −21 ┤              ●═════════════●   palier eutectique : le liquide restant
      │                             \  se solidifie à T constante (glace + sel)
      │                              \   deux solides : T diminue
  −30 ┤                               ●   température du congélateur
      └──────────────────────────────────► t
```

Pas de palier à −1,8 °C, mais une simple rupture de pente : la composition du liquide évolue pendant que la glace se forme, et l'énergie libérée par la solidification ralentit le refroidissement. Le seul palier est à la température du point P (≈ −21 °C), où trois phases coexistent.

### Q18
> [!INDICATION]
> P est le point de concours des deux branches du liquidus : quel nom porte-t-il ? Suivre la verticale passant par P : combien de phases solides apparaissent en même temps quand on atteint l'horizontale ?

#### Solution
**P est le point eutectique** (≈ −21 °C, ≈ 23 % massique en NaCl). Courbe de refroidissement d'une saumure de composition eutectique depuis 15 °C : descente sans changement de pente jusqu'à ≈ −21 °C, **palier** à cette température (solidification totale à T constante, comme pour un corps pur), puis descente jusqu'à −30 °C :

```text
T (°C)
   15 ┤●
      │ \   liquide homogène : T diminue (pas de rupture de pente)
      │  \
≈ −21 ┤   ●═══════════════●   palier : solidification totale à T constante
      │                    \   deux solides : T diminue
  −30 ┤                     ●   température du congélateur
      └───────────────────────────────► t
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
> La banquise flotte : quel volume d'eau de mer déplace-t-elle déjà (Q19) ? Quel volume d'eau liquide donne-t-elle en fondant (conservation de la masse, glace d'eau douce) ?

> [!INDICATION]
> Seule la différence entre ces deux volumes s'ajoute à l'océan : la répartir sur la surface des océans (70 % du globe, contre 1,5 % pour la banquise, épaisse de 4 m).

#### Solution
La banquise a pour volume $V = e\,S_b$, avec $e \approx 4\ \mathrm{m}$. Comme elle flotte, elle déplace déjà le volume d'eau de mer $V_{\mathrm{im}} = V\,d_{\mathrm{gl}}/d_{\mathrm{oc}}$ (Q19). En fondant, cette glace d'eau douce donne, par conservation de la masse, un volume d'eau liquide $V_{\mathrm{eau}} = V\,d_{\mathrm{gl}}$ (densité 1). Seule la différence s'ajoute au volume des océans :

$$\Delta V = V_{\mathrm{eau}} - V_{\mathrm{im}} = V\,d_{\mathrm{gl}}\left(1 - \frac{1}{d_{\mathrm{oc}}}\right)$$

Ce volume se répartit sur la surface des océans :

$$\Delta h = \frac{\Delta V}{S_{\mathrm{oc}}} = e\,\frac{S_b}{S_{\mathrm{oc}}}\,d_{\mathrm{gl}}\left(1 - \frac{1}{d_{\mathrm{oc}}}\right)$$

$$\Delta h \approx 4\ \mathrm{m} \times \frac{1{,}5}{70} \times 0{,}9 \times \frac{0{,}1}{1{,}1} \approx 7\times10^{-3}\ \mathrm{m}$$

**Ordre de grandeur : le centimètre (≈ 7 mm).** C'est très peu : la glace flottante déplace déjà un volume d'eau de mer presque égal à celui de son eau de fonte. Seule la fonte des glaces continentales élève notablement le niveau des mers.

> [!PIEGE]
> Ne pas ajouter à l'océan tout le volume de la banquise, ni son seul volume émergé. Si l'océan avait la densité de l'eau douce, la fonte d'une glace flottante ne changerait pas le niveau (poussée d'Archimède) : la montée ne vient ici que de l'écart de densité entre l'eau de fonte et l'eau de mer.

#### Compléments de cours — Partie III (diagrammes binaires, Archimède)

**Diagramme binaire eau–NaCl.** Le liquidus descend de 0 °C (eau pure) jusqu'au point eutectique P (≈ −21 °C, ≈ 23 % massique) puis remonte du côté riche en sel. Au-dessus du liquidus : liquide homogène. Entre liquidus et eutectique : liquide + glace (branche gauche) ou liquide + sel solide (branche droite). Sous l'eutectique : glace + sel solide. **Courbes de refroidissement** : un corps pur ou une composition eutectique présente un plateau de changement d'état ; un mélange quelconque ne présente un plateau qu'à l'eutectique, la température continuant sinon de baisser le long du liquidus pendant que le solide précipite et que le liquide s'appauvrit.

**Poussée d'Archimède.** Un corps flottant déplace un volume de fluide dont le poids égale le sien : $\rho_{\mathrm{fluide}} V_{\mathrm{immergé}} = \rho_{\mathrm{corps}} V_{\mathrm{total}}$, d'où la fraction émergée $v/V = 1 - \rho_{\mathrm{corps}}/\rho_{\mathrm{fluide}}$. Application : la fonte d'une glace flottante n'ajoute à l'océan que la différence entre le volume de son eau de fonte et le volume d'eau de mer qu'elle déplaçait, soit $V\,d_{\mathrm{gl}}(1 - 1/d_{\mathrm{oc}})$ pour un volume $V$ de glace.

## Partie IV — Tornade

Cette partie applique les équations locales de l'électromagnétisme et de la mécanique des fluides parfaits à un tourbillon modèle. **Rappels de cours** : en régime permanent, $\mathrm{div}\,B = 0$ et $\mathrm{rot}\,B = \mu_0\vec{j}$ ; conservation locale de la charge $\partial\rho/\partial t + \mathrm{div}\,\vec{j} = 0$ ; théorème de Stokes $\oint \vec{a}\cdot\vec{dl} = \iint \mathrm{rot}\,\vec{a}\cdot\vec{dS}$ (fourni en annexe) ; théorème de Bernoulli le long d'une ligne de courant d'un fluide parfait, stationnaire et incompressible : $P + \frac{1}{2}\rho v^2 + \rho gz = \mathrm{cste}$.

### Q21
> [!INDICATION]
> Quelles sont les deux équations de Maxwell qui concernent B, et que devient Maxwell-Ampère en régime permanent (courant de déplacement nul) ?

#### Solution
$$\mathrm{div}\,\vec{B} = 0$$

$$\overrightarrow{\mathrm{rot}}\,\vec{B} = \mu_0\,\vec{j}$$

Ce sont l'équation de Maxwell-Thomson (ou Maxwell-flux) et l'équation de Maxwell-Ampère sans courant de déplacement.

### Q22
> [!INDICATION]
> Conservation locale de la charge : bilan sur une tranche de section S comprise entre x et x + dx, pendant dt. L'analogue pour la masse remplace la charge volumique ρ et la densité de courant j par la masse volumique μ et la densité de courant de masse μv.

#### Solution
On note $\rho(x,t)$ la charge volumique et $\vec{j} = j_x(x,t)\,\vec{e_x}$ le vecteur densité de courant. Bilan de charge, pendant $\mathrm{d}t$, de la tranche de section $S$ comprise entre $x$ et $x + \mathrm{d}x$ : la charge se conserve, donc la variation de la charge de la tranche est égale à la charge entrée par une face moins la charge sortie par l'autre :

$$\bigl[\rho(x,t+\mathrm{d}t) - \rho(x,t)\bigr]\,S\,\mathrm{d}x = \bigl[j_x(x,t) - j_x(x+\mathrm{d}x,t)\bigr]\,S\,\mathrm{d}t$$

En divisant par $S\,\mathrm{d}x\,\mathrm{d}t$ :

$$\frac{\partial\rho}{\partial t} + \frac{\partial j_x}{\partial x} = 0$$

et par analogie, avec la masse volumique $\mu$ et la densité de courant de masse $\mu\vec{v}$ : $\mathrm{div}(\mu\vec{v}) + \dfrac{\partial\mu}{\partial t} = 0$.

### Q23
> [!INDICATION]
> Stationnaire + incompressible : que devient le terme en ∂μ/∂t, et que peut-on sortir de la divergence ? Pour la formulation intégrale « analogue à Ampère », appliquer Stokes à v (ou comparer rot B = μ0 j : ici rot v = 2ω).

#### Solution
Stationnaire et incompressible ($\mu = \rho_0$ uniforme et constante) : $\mathrm{div}\,\vec{v} = 0$. Le champ des vitesses vérifie donc les mêmes équations que le champ magnétique permanent, $2\vec{\omega}$ jouant le rôle de $\mu_0\vec{j}$. Formulation intégrale analogue au théorème d'Ampère (Stokes sur $\vec{v}$) :

$$\oint_{\Gamma} \vec{v}\cdot\vec{dl} = \iint_{\Sigma} \overrightarrow{\mathrm{rot}}\,\vec{v}\cdot\vec{dS}$$

$$\iint_{\Sigma} \overrightarrow{\mathrm{rot}}\,\vec{v}\cdot\vec{dS} = 2\iint_{\Sigma} \vec{\omega}\cdot\vec{dS}$$

La circulation de $\vec{v}$ le long d'un contour fermé orienté est égale au double du flux du vecteur tourbillon à travers toute surface s'appuyant sur ce contour.

### Q24
> [!INDICATION]
> Raisonner comme pour le champ magnétique d'un fil cylindrique infini parcouru par un courant volumique uniforme : quelles sont la direction du champ des vitesses et la variable dont il dépend ?

> [!INDICATION]
> Appliquer le résultat de la Q23 à un cercle d'axe Oz et de rayon r, en distinguant r < RT et r > RT : le tourbillon est nul hors du cylindre.

#### Solution
Comme le champ magnétique d'un fil cylindrique infini parcouru par un courant volumique uniforme, le champ des vitesses est orthoradial et ne dépend que de $r$ : $\vec{v} = v(r)\,\vec{e_\theta}$. Sa circulation sur un cercle d'axe $Oz$ et de rayon $r$ vaut $2\pi r\,v(r)$ ; elle est égale au flux de $2\vec{\omega}$ à travers le disque correspondant.

- $r \leq R_T$ : $2\pi r\,v = 2\omega_0\pi r^2$, donc $v(r) = \omega_0 r$ ;
- $r \geq R_T$ : $2\pi r\,v = 2\omega_0\pi R_T^2$, donc $v(r) = \omega_0 R_T^2/r$.

Allure (tourbillon de Rankine) : droite croissante, maximum $v_{\max} = \omega_0 R_T$ en $r = R_T$, décroissance en $1/r$ :

```text
 v(r)
ω0·RT ┤          ●
      │        /   \
      │      /       ‾‾──__       v = ω0·RT²/r
      │    /               ‾‾‾───____
      │  /    v = ω0·r
    0 ┼──────────┴────────────────────────► r
      0          RT
```

> [!METHODE]
> Pour un écoulement à symétrie cylindrique avec un tourbillon donné, la circulation sur un cercle (Stokes) donne directement v(r) : c'est l'analogue exact du théorème d'Ampère.

### Q25
> [!INDICATION]
> Lister les hypothèses de Bernoulli. Hors du cylindre l'écoulement est irrotationnel : la constante de Bernoulli est la même partout ; l'écrire à l'infini (P°, v → 0) et en r = RT.

#### Solution
Hypothèses : fluide parfait, écoulement stationnaire, fluide incompressible et homogène, référentiel galiléen, le long d'une ligne de courant (ici irrotationnel hors C, donc constante globale : on peut comparer un point très éloigné, où $v \to 0$ et $P \to P^\circ$, et un point de même altitude à la surface de la tornade). Avec $v(R_T) = \omega_0 R_T$ :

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

**Équations locales.** Électromagnétisme permanent : $\mathrm{div}\,\vec{B} = 0$, $\overrightarrow{\mathrm{rot}}\,\vec{B} = \mu_0\vec{j}$. Conservation de la charge : $\partial\rho/\partial t + \mathrm{div}\,\vec{j} = 0$ ; conservation de la masse : $\partial\mu/\partial t + \mathrm{div}(\mu\vec{v}) = 0$, qui se réduit à $\mathrm{div}\,\vec{v} = 0$ en stationnaire incompressible. **Stokes** : $\oint\vec{a}\cdot\vec{dl} = \iint \mathrm{rot}\,\vec{a}\cdot\vec{dS}$ ; appliqué à $\vec{v}$ avec $\mathrm{rot}\,\vec{v} = 2\vec{\omega}$, il joue le rôle du théorème d'Ampère pour les vitesses.

**Tourbillon de Rankine.** Cœur en rotation solide ($v = \omega_0 r$, $\mathrm{rot}\,\vec{v} = 2\omega_0\vec{e_z}$) et périphérie en $v = \omega_0 R_T^2/r$ (irrotationnelle) : profil continu, maximum à la frontière du cœur.

**Bernoulli.** Pour un fluide parfait, stationnaire, incompressible, le long d'une ligne de courant : $P + \frac{1}{2}\rho v^2 + \rho gz = \mathrm{cste}$. Dans une tornade (lignes de courant horizontales, $P \to P^\circ$ à l'infini), hors du cœur où l'écoulement est irrotationnel : $P(r) = P^\circ - \frac{1}{2}\rho_0 v(r)^2$ pour $r \geq R_T$. Cette relation ne s'étend pas au cœur, rotationnel, où la pression continue de baisser jusqu'à l'axe. Application numérique : 180 km/h = 50 m/s donne ΔP = ½ × 1,2 × 50² = 1500 Pa, force d'aspiration ≈ 105 N sur une tuile de 0,07 m², très supérieure à son poids ≈ 27,5 N.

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
$$\vec{j} = -D\,\overrightarrow{\mathrm{grad}}\,n_{\mathrm{vap}}$$

soit, à une dimension :

$$j_z = -D\,\frac{\partial n_{\mathrm{vap}}}{\partial z}$$

Unités SI : $j_z$ en molécules·m⁻²·s⁻¹ (ou mol·m⁻²·s⁻¹) ; $D$ en m²·s⁻¹ ; $n_{\mathrm{vap}}$ en molécules·m⁻³ (ou mol·m⁻³), donc son gradient en m⁻⁴.

### Q34
> [!INDICATION]
> En régime stationnaire, le bilan local ∂n/∂t + div j = 0 impose div j = 0 ; en 1D avec section S constante, que vaut Φs = j_z S ?

#### Solution
$\partial n_{\mathrm{vap}}/\partial t = 0$ donc $\mathrm{div}\,\vec{j} = \mathrm{d}j_z/\mathrm{d}z = 0$ : $j_z$ est uniforme, donc **Φs = j_z S est uniforme** (il ne dépend pas de z).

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

$$\tau_{\text{séchage}} = \frac{n_{\mathrm{liq}}}{h\,(P_{\mathrm{sat}} - P_{\mathrm{ext}})}\left(H + \frac{h\,R\,T}{2N_A D}\,H^2\right)$$

$$\tau_{\text{séchage}} = \frac{n_{\mathrm{liq}}\,H}{h\,(P_{\mathrm{sat}} - P_{\mathrm{ext}})} + \frac{n_{\mathrm{liq}}\,R\,T\,H^2}{2\,N_A\,D\,(P_{\mathrm{sat}} - P_{\mathrm{ext}})}$$

> [!METHODE]
> Modèle en deux résistances en série (évaporation 1/h, diffusion RT·H/(N_A D)) : le temps de séchage est la somme d'un terme linéaire en H (évaporation) et d'un terme quadratique (diffusion).

### Q42
> [!INDICATION]
> Dans l'expression de τ, identifier le terme qui ne dépend que de l'évaporation (coefficient h) et celui qui ne dépend que de la diffusion (coefficient D).

> [!INDICATION]
> Former le rapport de ces deux termes : pour quelle hauteur H sont-ils égaux ?

#### Solution
Le temps de séchage de la Q41 est la somme de deux termes : le premier, $\tau_{\text{évap}}$, proportionnel à $H$, ne dépend que de l'évaporation (coefficient $h$) ; le second, $\tau_{\text{diff}}$, proportionnel à $H^2$, ne dépend que de la diffusion (coefficient $D$). Leur rapport vaut :

$$\frac{\tau_{\text{diff}}}{\tau_{\text{évap}}} = \frac{h\,R\,T\,H}{2\,N_A\,D}$$

Les deux contributions sont égales pour la hauteur limite :

$$H_{\lim} = \frac{2\,N_A\,D}{h\,R\,T}$$

$H \ll H_{\lim}$ : évaporation déterminante ($\tau \propto H$) ; $H \gg H_{\lim}$ : diffusion déterminante ($\tau \propto H^2$). $H_{\lim}$ est l'abscisse du point de concours de ces deux lois asymptotiques.

Cette frontière entre deux régimes asymptotiques n'est définie qu'à un facteur numérique près : égaler les deux résistances de la Q39 en fin de séchage ($z_m = 0$) donnerait $N_A D/(hRT)$, moitié moindre.

### Q43
> [!INDICATION]
> Application numérique de H_lim avec les données (T = 300 K, D = 5×10⁻⁶ SI, h = 5×10¹⁷ SI, R = 8,31, N_A = 6,022×10²³). Sur la figure 12 (échelle mm), mesurer la pente à l'origine : elle donne la loi linéaire du régime d'évaporation.

> [!INDICATION]
> En H_lim, les deux termes de τ sont égaux : le temps de séchage vaut donc le double de la loi linéaire. Chercher cette hauteur sur la figure 11 (échelle cm), puis dire quelle figure illustre chaque zone.

#### Solution
$$H_{\lim} = \frac{2 \times 6{,}022\times10^{23} \times 5\times10^{-6}}{5\times10^{17} \times 8{,}31 \times 300} \approx 4{,}8\times10^{-3}\ \mathrm{m} \approx 5\ \mathrm{mm}$$

Lecture des courbes. Sur la figure 12 (hauteurs en mm), la courbe part de l'origine avec une pente d'environ 2,4 h/mm : on lit $\tau \approx 1{,}2\ \mathrm{h}$ pour $H = 0{,}5\ \mathrm{mm}$. C'est le régime d'évaporation, $\tau_{\text{évap}} \approx 2{,}4\ \mathrm{h/mm} \times H$.

D'après la Q42, $H_{\lim}$ est la hauteur pour laquelle le temps de séchage vaut le double de $\tau_{\text{évap}}$. Sur la figure 11 (hauteurs en cm), on lit $\tau \approx 1\ \text{jour} = 24\ \mathrm{h}$ pour $H = 0{,}5\ \mathrm{cm}$, soit le double de $2{,}4 \times 5 = 12\ \mathrm{h}$ :

$$H_{\lim} \approx 0{,}5\ \mathrm{cm} = 5\ \mathrm{mm}$$

en accord avec la valeur calculée.

- pour $H < H_{\lim}$ (au plus quelques millimètres), l'**évaporation** à l'interface est déterminante. C'est la zone de la figure 12 (0 à 2 mm) : τ, de quelques heures, est presque **proportionnel** à H ;
- pour $H > H_{\lim}$ (le centimètre et au-delà), la **diffusion** dans la couche sèche est déterminante. C'est l'essentiel de la figure 11 (0 à 2 cm) : τ, de plusieurs jours, a une allure **parabolique** (environ 3 jours pour 1 cm, près de 9 jours pour 1,9 cm) ;
- le passage d'un régime à l'autre est progressif, autour de $H_{\lim} \approx 5\ \mathrm{mm}$.

#### Compléments de cours — Partie VI (diffusion et séchage)

**Loi de Fick et unités.** $\vec{j} = -D\,\overrightarrow{\mathrm{grad}}\,n$ ; SI : $D$ en m²/s, $n$ en mol/m³ (ou molécules/m³), $j$ en mol·m⁻²·s⁻¹. En régime permanent 1D, le flux est conservé (div j = 0), donc le profil de n est **linéaire** entre deux potentiels imposés.

**Séchage d'un sol.** Zone sèche d'épaisseur $H - z_m$ : profil linéaire de $n_{\mathrm{vap}}$ entre $n_{\mathrm{vap}}(z_m) = N_A P_{\mathrm{sat}}/(RT)$ (équilibre liquide-vapeur) et $n_{\mathrm{vap}}(H)$ ; à la surface, $j = h(P(H) - P_{\mathrm{ext}})$. Le débit résultant met en série une résistance d'évaporation $1/h$ et une résistance de diffusion $RT(H-z_m)/(N_A D)$ ; le bilan à l'interface mobile ($n_{\mathrm{liq}} S\,\mathrm{d}z_m/\mathrm{d}t = -\Phi_s$) donne le temps de séchage $\tau = \frac{n_{\mathrm{liq}}}{h(P_{\mathrm{sat}}-P_{\mathrm{ext}})}\left(H + \frac{hRT}{2N_A D}H^2\right)$. Deux régimes : évaporation dominante pour $H \ll H_{\lim} = 2N_A D/(hRT)$ (τ ∝ H), diffusion dominante pour $H \gg H_{\lim}$ (τ ∝ H²) — ici $H_{\lim} \approx 5\ \mathrm{mm}$.

## Bilan

**Méthodes à retenir** :

- Oscillateur forcé (Q1–Q5) : PFD en référentiel galiléen avec terme d'entraînement, écart à l'équilibre, notation complexe, $H(j\omega)$, limites basse/haute fréquence, coefficient d'amortissement $\sigma = \lambda/(2\sqrt{km})$, condition anti-résonance $\lambda/\sqrt{km} \geq \sqrt{2}$.
- Numérisation (Q6–Q8) : $f_e = 2480/(10 \times \text{base})$, $f_{\max} = f_e/2 = 124/\text{base}$ (Shannon), repliement spectral au-delà ; zoom fréquentiel = augmenter la base de temps. Sommateur/multiplieur (Q9–Q12) : $V_s = -R_0\sum V_i/R_i$, produit de cosinus → raies à $f_1 \pm f_2$.
- Équilibres en solution aqueuse (Q13–Q15) : espèce prépondérante à pH donné, $[\mathrm{PO_4^{3-}}] = C_P 10^{pH-pK_{a3}}$, précipitation si $Q \geq K_s$, $[\mathrm{Mg^{2+}}]_{\min} = 2{,}5\times10^{-4}\ \mathrm{mol/L}$ → ≈ 24 g de $\mathrm{MgCl_2}$/m³.
- Diagramme binaire et Archimède (Q16–Q20) : domaines du diagramme eau–NaCl, courbes de refroidissement (plateau eutectique seul pour un mélange), $v/V = 1 - 0{,}9/1{,}1 \approx 0{,}18$, fonte de la banquise : seule compte la différence entre volume d'eau de fonte et volume déjà immergé, soit ≈ 7 mm (ordre du centimètre).
- Fluide parfait (Q21–Q27) : $\mathrm{div}\,B = 0$, $\mathrm{rot}\,B = \mu_0 j$ ; Stokes sur $\vec{v}$ ; tourbillon de Rankine ($\omega_0 r$ puis $\omega_0 R_T^2/r$) ; Bernoulli : $\Delta P = \frac{1}{2}\rho_0 v^2 = 1500$ Pa à 180 km/h ; tuile : 105 N d'aspiration > 27,5 N de poids → collage.
- Évolution (Q28–Q30) : bilan de la photosynthèse, $V(\mathrm{O_2}) = 6mRT/(M_g P)$, $\Delta_r G \approx +2970\ \mathrm{kJ/mol}$ dans l'atmosphère → réaction provoquée, rôle de la chlorophylle.
- Diffusion (Q31–Q43) : Fick, unités SI, profil linéaire en régime permanent, $\Phi_s = \frac{hS(P_{\mathrm{sat}}-P_{\mathrm{ext}})}{1+hRT(H-z_m)/(N_A D)}$, $\tau_{\text{séchage}} = \frac{n_{\mathrm{liq}}}{h(P_{\mathrm{sat}}-P_{\mathrm{ext}})}(H + \frac{hRT}{2N_A D}H^2)$, $H_{\lim} = 2N_A D/(hRT) \approx 5\ \mathrm{mm}$, retrouvée sur les figures 11 et 12.

**Pré-requis à revoir** : PFD en référentiel non galiléen et oscillateur amorti forcé ; théorème de Shannon et repliement ; A.Li. parfait (masse virtuelle, sommateur) ; pKa et prédominance, produit de solubilité ; diagrammes binaires et courbes de refroidissement ; équations de Maxwell permanent, Stokes, Bernoulli ; critère d'évolution $\Delta_r G = \Delta_r G^\circ + RT\ln Q_r$ ; loi de Fick et bilans locaux en régime permanent.

**Questions classiques transposables** : Q2–Q5 (filtrage et sismographe), Q6–Q8 (Shannon et aliasing), Q10–Q11 (spectre d'un produit de sinusoïdes), Q14–Q15 (Ks et masse minimale), Q17–Q18 (courbes de refroidissement), Q19–Q20 (Archimède et bilan de hauteur), Q24–Q26 (tourbillon et Bernoulli), Q30 (spontanéité), Q41–Q43 (séchage par diffusion).

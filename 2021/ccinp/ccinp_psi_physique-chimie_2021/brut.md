# CCINP PSI — Physique-chimie 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique filière PSI de Physique-Chimie du concours CCINP, session 2021 (PSI2PC, durée 4 h, calculatrices interdites). Le sujet, « Étude de quelques phénomènes naturels et environnementaux », comporte **six parties indépendantes et 43 questions** :

- **Partie I — Séisme** (Q1–Q12) : oscillateur mécanique amorti forcé (sismographe) et filtrage passe-haut, puis numérisation du signal (échantillonnage, théorème de Shannon, repliement spectral) et électronique (sommateur à A.Li., multiplieur) ;
- **Partie II — Eutrophisation** (Q13–Q15) : thermochimie des solutions aqueuses (diagramme de prédominance, pKa, produit de solubilité de la struvite) ;
- **Partie III — Composition et fonte de la banquise** (Q16–Q20) : diagramme binaire eau–NaCl (liquidus, eutectique), courbes de refroidissement, poussée d'Archimède, bilan de hauteur d'eau ;
- **Partie IV — Tornade** (Q21–Q27) : équations de Maxwell en régime permanent, conservation de la charge et de la masse, tourbillon de Rankine, théorème de Bernoulli, dépression et tenue des tuiles ;
- **Partie V — Nécessité de la chlorophylle** (Q28–Q30) : bilan de la photosynthèse, gaz parfait, enthalpie libre de réaction et quotient de réaction ;
- **Partie VI — Séchage des sols** (Q31–Q43) : diffusion de la vapeur d'eau (loi de Fick), évaporation à l'interface, bilan à l'interface mobile, temps de séchage et hauteur limite.

**Limite de la source** : l'extraction texte du sujet ne contient pas le contenu des figures 1 à 12 ni des photos (images non OCRisées). Lorsqu'une question s'appuie sur une figure, la méthode est donnée et seules les valeurs déductibles du texte sont indiquées (base de temps 250 µs/div, 2 480 échantillons, fmax = 496 kHz repérée par le curseur 2, f = 1 kHz lu par le curseur X1 de l'oscillogramme 3) ; la limite est signalée dans la revue.

## Partie I — Séisme

La partie I comporte deux sous-parties : I.1 (étude du sismographe, Q1–Q5) et I.2 (spectre d'un signal numérique, Q6–Q12).

### Q1
#### Solution
Dans le référentiel galiléen, la cote de la masse M est $z_S(t) + z(t)$ et celle du sommet H du support est $z_S(t) + h$ ; la masse étant suspendue sous H, la longueur du ressort vaut $h - z$. Bilan des forces sur M dans le référentiel galiléen : poids $-mg\,\vec{e_z}$, rappel du ressort $+k(h - z - l_0)\,\vec{e_z}$, force de l'amortisseur $-\lambda(\dot{z} - \dot{z}_S)\,\vec{e_z}$ (vitesse relative de M par rapport au support). D'où :

$$m\left(\ddot{z} + \ddot{z}_S\right) = k(h - z - l_0) - mg - \lambda\left(\dot{z} - \dot{z}_S\right)$$

Position d'équilibre (sans séisme, $z_S = 0$ et $z$ constante) :

$$z_{\mathrm{eq}} = h - l_0 - \frac{mg}{k}$$

Avec $u(t) = z(t) - z_{\mathrm{eq}}$, l'équation précédente se met sous la forme :

$$m\ddot{u} + \lambda\dot{u} + ku = \lambda\dot{z}_S - m\ddot{z}_S$$

### Q2
#### Solution
En régime sinusoïdal forcé de pulsation $\omega$, on pose $u = U\,e^{j\omega t}$ et $z_S = Z_S\,e^{j\omega t}$ ($j^2 = -1$). L'équation de Q1 donne :

$$\left(k - m\omega^2 + j\lambda\omega\right)U = \left(m\omega^2 + j\lambda\omega\right)Z_S$$

$$H(j\omega) = \frac{U}{Z_S} = \frac{m\omega^2 + j\lambda\omega}{k - m\omega^2 + j\lambda\omega}$$

C'est un filtre **passe-haut du second ordre** : $|H| \to 0$ quand $\omega \to 0$ (la masse suit le sol) et $|H| \to 1$ quand $\omega \to \infty$ (la masse reste immobile dans le référentiel galiléen).

### Q3
#### Solution
L'amplitude de la réponse forcée vaut $U = |H(j\omega)|\,Z_0$, soit :

$$U = Z_0\,\frac{\omega\sqrt{m^2\omega^2 + \lambda^2}}{\sqrt{(k - m\omega^2)^2 + \lambda^2\omega^2}}$$

### Q4
#### Solution
$U = Z_0$ équivaut à $|H| = 1$. En divisant numérateur et dénominateur de $|H|^2$ par $m^2\omega^4$ :

$$|H|^2 = \frac{1 + \left(\dfrac{\lambda}{m\omega}\right)^2}{\left(1 - \dfrac{k}{m\omega^2}\right)^2 + \left(\dfrac{\lambda}{m\omega}\right)^2}$$

Les deux conditions sont donc :

$$\frac{k}{m\omega^2} \ll 1 \quad\text{(i.e. } \omega \gg \omega_0 = \sqrt{k/m}\text{)}$$

$$\frac{\lambda}{m\omega} \ll 1$$

Dans ce cas $H(j\omega) \approx -1$ : l'amplitude $U \approx Z_0$. La suspension est qualifiée de **souple** (sa pulsation propre $\omega_0$ est très inférieure à la pulsation d'excitation), et la masse vibre en **opposition de phase** avec le sol ($u \approx -z_S$ : la masse reste quasi fixe dans le référentiel galiléen).

### Q5
#### Solution
Pour un filtre du second ordre, tout dépassement d'amplitude (résonance) est absent lorsque le facteur de qualité est limité, c'est-à-dire lorsque l'amortissement réduit vérifie $z \geq 1/\sqrt{2}$. Ici, en écrivant le dénominateur $m(\omega_0^2 - \omega^2 + 2jz\omega_0\omega)$ avec $\omega_0^2 = k/m$ et $2z\omega_0 = \lambda/m$ :

$$z = \frac{\lambda}{2m\omega_0} = \frac{\lambda}{2\sqrt{km}}$$

La condition supplémentaire s'écrit donc :

$$\frac{\lambda}{\sqrt{km}} \geq \sqrt{2}$$

### Q6
#### Solution
La durée d'enregistrement vaut $10 \times 250\ \mu\mathrm{s} = 2{,}5\ \mathrm{ms}$. Les 2 480 échantillons sont répartis sur cette durée, donc la fréquence d'échantillonnage vaut :

$$f_e = \frac{2480}{2{,}5\times10^{-3}\ \mathrm{s}} = 992\ \mathrm{kHz} \approx 9{,}92\times10^{5}\ \mathrm{Hz}$$

La période $T$ du signal sinusoïdal se lit sur l'oscillogramme 1 (nombre de carreaux occupés par une période $\times$ 250 µs/div ; figure image non OCRisée) et $f = 1/T$. La plus haute fréquence du spectre vaut, d'après le théorème de Shannon :

$$f_{\max} = \frac{f_e}{2} = 496\ \mathrm{kHz}$$

ce qui correspond bien à la valeur repérée par le curseur 2 : $f_{\max}$ est la **fréquence de Shannon** $f_e/2$.

### Q7
#### Solution
Pour dilater l'échelle des fréquences autour du pic (le repérer finement avec le curseur X1), il faut diminuer $f_{\max} = f_e/2$, donc diminuer $f_e$, donc augmenter la durée d'enregistrement : on **augmente la base de temps** de l'oscilloscope. C'est cohérent avec l'oscillogramme 2 si la base de temps indiquée en bas de cet écran est supérieure à 250 µs/div et si le curseur 2 y lit un $f_{\max}$ plus petit. La nouvelle valeur de $f_{\max}$ était prévisible :

$$f_{\max} = \frac{f_e}{2} = \frac{2480}{2 \times 10 \times \text{base}} = \frac{124}{\text{base}}$$

(avec la base de temps en secondes) : multiplier la base de temps par 10 divise $f_{\max}$ par 10.

### Q8
#### Solution
En renouvelant l'opération (base de temps encore augmentée), la fréquence d'échantillonnage $f_e = 248/\text{base}$ devient inférieure à $2f_0$ où $f_0$ est la fréquence propre du signal du GBF : le théorème de Shannon n'est plus respecté et le spectre se **replie** (aliasing). La raie observée à $f = 1\ \mathrm{kHz}$ par le curseur X1 est la fréquence apparente :

$$f_{\mathrm{affichée}} = \left| f_0 - k f_e \right| \ \text{(repliement spectral)}$$

c'est-à-dire $f_0 = f_e \pm 1\ \mathrm{kHz}$ (modulo $f_e$), avec $f_e = 248/\text{base}$ (base de temps de l'oscillogramme 3 lue sur la figure 5, image non OCRisée). La fréquence affichée de 1 kHz n'est donc pas la fréquence du signal : c'est son image repliée.

### Q9
#### Solution
L'A.Li. est parfait et fonctionne en régime linéaire : $V_- = V_+ = 0$. Loi des nœuds à l'entrée $-$ (aucun courant ne rentre dans l'A.Li.) :

$$\frac{V_1}{R_1} + \frac{V_2}{R_2} + \frac{V_3}{R_3} + \frac{V_s}{R_0} = 0$$

$$V_s = -R_0\left(\frac{V_1}{R_1} + \frac{V_2}{R_2} + \frac{V_3}{R_3}\right)$$

C'est un **sommateur inverseur** (montage mélangeur).

### Q10
#### Solution
Si $R_0 = R_1 = R_2 = R_3$, alors $V_s = -(V_1 + V_2 + V_m)$ avec $V_m = kV_1V_2$. Avec $V_1 = V_0\cos(2\pi f_1 t)$ et $V_2 = V_0\cos(2\pi f_2 t)$, la formule de trigonométrie donnée (produit-to-somme) donne :

$$kV_1V_2 = \frac{kV_0^2}{2}\cos\bigl(2\pi(f_1+f_2)t\bigr) + \frac{kV_0^2}{2}\cos\bigl(2\pi(f_1-f_2)t\bigr)$$

Le spectre théorique de $V_s$ comporte **quatre raies** :

- aux fréquences $f_1$ et $f_2$, d'amplitude $V_0$ ;
- aux fréquences $|f_1 - f_2|$ et $f_1 + f_2$, d'amplitude $kV_0^2/2 = 0{,}05\,V_0^2$ (avec $k = 0{,}1\ \mathrm{V^{-1}}$).

```text
amplitude
  │      │           │            │
  │  V0  │     V0    │  kV0²/2    │  kV0²/2
  │  │   │     │     │     │      │     │
  └──┴───┴─────┴─────┴─────┴──────┴─────┴──► f
      f1        f2   |f1−f2|      f1+f2
```

(le signe moins global de $V_s$ ne change pas les amplitudes).

### Q11
#### Solution
Si $R_0 = R_1 = R_2 = 2R_3$, alors $V_s = -(V_1 + V_2 + 2V_m)$. Le spectre comporte toujours les quatre raies, mais les raies à $f_1$ et $f_2$ gardent l'amplitude $V_0$ tandis que les raies à $|f_1-f_2|$ et $f_1+f_2$ sont **doublées** : amplitude $kV_0^2$ au lieu de $kV_0^2/2$. Le poids du terme de mélange (produit) est doublé par rapport aux termes directs.

### Q12
#### Solution
Le spectre de $V_s$ (oscillogramme 4, figure 8 image non OCRisée) présente quatre pics. Avec les curseurs X1 et X2, on lit les fréquences des raies, notamment la plus petite $f_- = |f_1 - f_2|$ et la plus grande $f_+ = f_1 + f_2$ (les deux autres étant $f_1$ et $f_2$). On en déduit :

$$f_1 = \frac{f_+ - f_-}{2}$$

$$f_2 = \frac{f_+ + f_-}{2}$$

Les valeurs numériques de $f_1$ et $f_2$ se lisent directement sur les quatre pics de la figure 8 (méthode ci-dessus ; valeurs non présentes dans le texte extrait).

## Partie II — Eutrophisation

### Q13
#### Solution
À $pH = 9{,}3$ :

- phosphore : $pK_{a2} = 7{,}2 < 9{,}3 < pK_{a3} = 12{,}3$, donc l'espèce prépondérante est $\mathrm{HPO_4^{2-}}$, avec $[\mathrm{HPO_4^{2-}}] \approx C_P = 5\times10^{-3}\ \mathrm{mol\cdot L^{-1}}$ ;
- azote ammoniacal : $pH = pK_a(\mathrm{NH_4^+/NH_3}) = 9{,}3$, donc $[\mathrm{NH_4^+}] = [\mathrm{NH_3}] = C_N/2 = 8\times10^{-3}\ \mathrm{mol\cdot L^{-1}}$.

### Q14
#### Solution
Le précipité de struvite apparaît lorsque le quotient de réaction atteint le produit de solubilité :

$$Q = [\mathrm{Mg^{2+}}][\mathrm{PO_4^{3-}}][\mathrm{NH_4^+}] \geq K_s = 10^{-11}$$

La concentration en $\mathrm{PO_4^{3-}}$ se déduit de l'équilibre $\mathrm{HPO_4^{2-} \rightleftharpoons PO_4^{3-} + H^+}$ ($K_{a3} = 10^{-12{,}3}$) :

$$[\mathrm{PO_4^{3-}}] = [\mathrm{HPO_4^{2-}}]\,\frac{K_{a3}}{[\mathrm{H^+}]} = C_P \times 10^{\,pH - pK_{a3}} = 5\times10^{-3} \times 10^{-3} = 5\times10^{-6}\ \mathrm{mol\cdot L^{-1}}$$

D'où la concentration minimale en magnésium :

$$[\mathrm{Mg^{2+}}]_{\min} = \frac{K_s}{[\mathrm{PO_4^{3-}}][\mathrm{NH_4^+}]} = \frac{10^{-11}}{5\times10^{-6} \times 8\times10^{-3}} = 2{,}5\times10^{-4}\ \mathrm{mol\cdot L^{-1}}$$

### Q15
#### Solution
Pour $V = 1\ \mathrm{m^3} = 10^3\ \mathrm{L}$, il faut $n(\mathrm{Mg^{2+}}) = 2{,}5\times10^{-4} \times 10^3 = 0{,}25\ \mathrm{mol}$. Chaque mole de $\mathrm{MgCl_2}$ apporte une mole de $\mathrm{Mg^{2+}}$, donc :

$$m = 0{,}25\ \mathrm{mol} \times 95\ \mathrm{g\cdot mol^{-1}} = 23{,}75\ \mathrm{g} \approx 24\ \mathrm{g}$$

**Masse minimale de chlorure de magnésium : environ 24 g par m³ d'effluent.**

## Partie III — Composition et fonte de la banquise

### Q16
#### Solution
D'après la position des domaines sur le diagramme binaire (eau–NaCl) sous pression atmosphérique :

- **I** : liquide + glace (solution aqueuse en équilibre avec la glace) ;
- **II** : liquide homogène (solution aqueuse de NaCl) ;
- **III** : liquide + solide $\mathrm{NaCl\cdot 2H_2O}$ (hydrohalite) ;
- **IV** : glace + $\mathrm{NaCl\cdot 2H_2O(s)}$ (deux solides).

### Q17
#### Solution
Allure de la courbe de refroidissement d'un verre d'eau de mer (≈ 3,5 % massique en sels) initialement à 15 °C, placé dans un congélateur à −30 °C :

```text
T(°C)
 15 ┤●
    │  \   liquide : T diminue
−1,8┤    ●
    │     \  début de la congélation : la glace précipite,
    │      \ la saumure se concentre, on suit le liquidus (T continue de baisser)
    │       \
−21,2┤       ●═════════════●  plateau eutectique : solidification
    │                        du liquide restant (glace + NaCl·2H2O) à T constante
    │                         \
 −30 ┤                          ●
    └──────────────────────────────► t
```

Pas de plateau à −1,8 °C (la composition du liquide évolue) ; plateau à la température du point P (eutectique, ≈ −21 °C).

### Q18
#### Solution
Le point **P** est le point **eutectique** du système eau–NaCl (≈ −21 °C, ≈ 23 % massique en NaCl) : seul point où liquide et deux solides coexistent à l'équilibre. Pour une saumure de composition eutectique initialement à 15 °C :

```text
T(°C)
 15 ┤●
    │  \   liquide homogène : T diminue (pas de changement de pente)
−21,2┤    ●═══════════════●  plateau : solidification totale à T constante
    │                       \
 −30 ┤                        ●
    └───────────────────────────► t
```

### Q19
#### Solution
À l'équilibre, la poussée d'Archimède compense le poids de l'iceberg : $\rho_{\mathrm{oc}}\,g\,(V - v) = \rho_{\mathrm{gl}}\,g\,V$. Avec les densités $d_{\mathrm{gl}} = 0{,}9$ et $d_{\mathrm{oc}} = 1{,}1$ :

$$\frac{v}{V} = 1 - \frac{\rho_{\mathrm{gl}}}{\rho_{\mathrm{oc}}} = 1 - \frac{0{,}9}{1{,}1} \approx 0{,}18$$

**Environ 18 % du volume de l'iceberg est émergé.**

### Q20
#### Solution
La banquise arctique pérenne a une épaisseur $e \approx 4\ \mathrm{m}$ et occupe $S_b \approx 1{,}5\ \%$ de la surface du globe, contre $S_{\mathrm{oc}} \approx 70\ \%$ pour les océans. Lors de la fonte, c'est la partie émergée (fraction $v/V \approx 0{,}18$ d'après Q19) qui s'ajoute au volume océanique. La montée des eaux vaut, en ordre de grandeur :

$$\Delta h \approx \frac{v}{V} \times e \times \frac{S_b}{S_{\mathrm{oc}}} = 0{,}18 \times 4\ \mathrm{m} \times \frac{1{,}5}{70} \approx 1{,}5\times10^{-2}\ \mathrm{m}$$

**Ordre de grandeur : une montée des océans d'environ 1 à 2 cm (≈ 1,5 cm)** en cas de fonte totale de la banquise arctique pérenne — faible devant la fonte des glaces continentales, car la glace flottante ne contribue que par sa partie émergée.

## Partie IV — Tornade

### Q21
#### Solution
En régime permanent, les deux équations de Maxwell relatives au champ magnétique sont :

$$\overrightarrow{\mathrm{div}}\,B = 0$$

$$\overrightarrow{\mathrm{rot}}\,B = \mu_0\,\vec{j}$$

(équation de Maxwell-Gauss magnétique et théorème d'Ampère en régime statique, sans courant de déplacement).

### Q22
#### Solution
En coordonnées cartésiennes à une dimension (selon $x$), la conservation locale de la charge s'écrit :

$$\frac{\partial\rho}{\partial t} + \frac{\partial j_x}{\partial x} = 0$$

Par analogie, pour un fluide en écoulement : $\dfrac{\partial\rho}{\partial t} + \overrightarrow{\mathrm{div}}(\rho\vec{v}) = 0$.

### Q23
#### Solution
En régime stationnaire ($\partial\rho/\partial t = 0$) et incompressible ($\rho = \mathrm{cste}$), l'équation de conservation de la masse devient :

$$\overrightarrow{\mathrm{div}}\,\vec{v} = 0$$

Par analogie avec le théorème d'Ampère (ou par le théorème de Stokes appliqué à $\vec{v}$), la formulation intégrale analogue est :

$$\oint_{\Gamma} \vec{v}\cdot\vec{dl} = \iint_{\Sigma} \overrightarrow{\mathrm{rot}}\,\vec{v}\cdot\vec{dS}$$

$$\iint_{\Sigma} \overrightarrow{\mathrm{rot}}\,\vec{v}\cdot\vec{dS} = 2\iint_{\Sigma} \vec{\omega}\cdot\vec{dS}$$

La circulation du champ de vitesses le long d'un contour fermé égale le flux du tourbillon à travers toute surface s'appuyant sur ce contour.

### Q24
#### Solution
Par symétrie cylindrique, $\vec{v} = v(r)\,\vec{e_\theta}$. Pour un cercle de rayon $r$ centré sur l'axe, la circulation vaut $2\pi r\,v(r)$.

- Pour $r \leq R_T$ : le flux du tourbillon vaut $2\omega_0\,\pi r^2$, donc $2\pi r\,v = 2\omega_0\pi r^2$, soit :

$$v(r) = \omega_0\,r \qquad (r \leq R_T)$$

- Pour $r \geq R_T$ : le tourbillon est nul hors du cylindre, donc le flux vaut $2\omega_0\,\pi R_T^2$, soit :

$$v(r) = \frac{\omega_0 R_T^2}{r} \qquad (r \geq R_T)$$

Allure de $v(r)$ : croissance linéaire jusqu'à $v_{\max} = \omega_0 R_T$ atteinte en $r = R_T$, puis décroissance en $1/r$ (tourbillon de Rankine) :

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

### Q25
#### Solution
Hypothèses du théorème de Bernoulli : fluide **parfait** (inviscide), écoulement **stationnaire**, fluide **incompressible**, théorème appliqué **le long d'une ligne de courant** (ici l'écoulement est irrotationnel hors du cylindre, donc la constante est la même partout). Le long d'une ligne de courant horizontale, loin de la tornade ($v \to 0$, $P \to P^\circ$) :

$$P + \frac{1}{2}\rho_0 v^2 = P^\circ$$

À la surface de la tornade, $v(R_T) = \omega_0 R_T$, donc :

$$P(R_T) = P^\circ - \frac{1}{2}\rho_0\,\omega_0^2 R_T^2$$

### Q26
#### Solution
La dépression vaut $\Delta P = P^\circ - P(R_T) = \dfrac{1}{2}\rho_0 v(R_T)^2$. Avec $v = 180\ \mathrm{km/h} = 50\ \mathrm{m/s}$ et $\rho_0 = 1{,}2\ \mathrm{kg\cdot m^{-3}}$ :

$$\Delta P = \frac{1}{2} \times 1{,}2 \times 50^2 = 1500\ \mathrm{Pa} \approx 1{,}5\times10^{3}\ \mathrm{Pa}\ (\approx 15\ \mathrm{hPa})$$

### Q27
#### Solution
La densité surfacique de la couverture (40 kg/m²) et la masse d'une tuile (2,8 kg) donnent la surface d'une tuile : $S = 2{,}8/40 = 0{,}07\ \mathrm{m^2}$. La dépression calculée en Q26 exerce sur chaque tuile une force d'aspiration ascendante :

$$F = \Delta P \times S = 1500 \times 0{,}07 = 105\ \mathrm{N}$$

alors que le poids de la tuile vaut $P = mg = 2{,}8 \times 9{,}81 \approx 27{,}5\ \mathrm{N}$. Comme $F \approx 105\ \mathrm{N} > 27{,}5\ \mathrm{N}$ (et que le faible recouvrement fait que les tuiles se retiennent très peu mutuellement), la dépression soulèverait les tuiles : **le collage est nécessaire** dans les zones très ventées pour empêcher leur envol.

## Partie V — Nécessité de la chlorophylle

### Q28
#### Solution
Équation bilan de la synthèse d'une mole de glucose solide :

$$6\,\mathrm{CO_2(g)} + 6\,\mathrm{H_2O(l)} \longrightarrow \mathrm{C_6H_{12}O_6(s)} + 6\,\mathrm{O_2(g)}$$

### Q29
#### Solution
La synthèse d'une masse $m$ de glucose correspond à $n = m/M_g$ moles de glucose, donc à $6m/M_g$ moles de dioxygène. Le dioxygène étant assimilé à un gaz parfait ($PV = nRT$) :

$$V(\mathrm{O_2}) = \frac{nRT}{P} = \frac{6\,m\,R\,T}{M_g\,P}$$

### Q30
#### Solution
$\Delta_r G^\circ_1(298\ \mathrm{K}) = +2870\ \mathrm{kJ\cdot mol^{-1}} > 0$ : la réaction est **non spontanée** en conditions standard. Dans les conditions atmosphériques ($T \approx 300\ \mathrm{K}$, $x_{\mathrm{O_2}} = 0{,}20$, $x_{\mathrm{CO_2}} = 0{,}03\ %$, $P = 1$ bar), le quotient de réaction vaut (solide et liquide d'activité 1) :

$$Q_r = \left(\frac{x_{\mathrm{O_2}}}{x_{\mathrm{CO_2}}}\right)^6 = \left(\frac{0{,}20}{3\times10^{-4}}\right)^6 \approx (667)^6 \approx 8{,}8\times10^{16}$$

$$\Delta_r G = \Delta_r G^\circ + RT\ln Q_r \approx 2870 + \frac{8{,}31 \times 300 \times \ln(8{,}8\times10^{16})}{10^3} \approx 2870 + 97 \approx +2970\ \mathrm{kJ\cdot mol^{-1}}$$

$\Delta_r G > 0$ : la synthèse directe du glucose est **provoquée** (non spontanée) dans l'atmosphère. La photosynthèse exige un apport d'énergie — la lumière solaire captée par la chlorophylle. **Les forêts équatoriales, riches en végétation chlorophyllienne, sont indispensables** pour fixer le CO₂ et produire le O₂ : d'où la nécessité de les préserver.

## Partie VI — Séchage des sols

### Q31
#### Solution
La **pression de vapeur saturante** $P_{\mathrm{sat}}(T)$ est la pression partielle de vapeur d'eau en équilibre avec la phase condensée (ici l'eau liquide) à la température $T$ : c'est la pression partielle maximale que peut atteindre la vapeur en présence d'eau liquide. Le sol peut sécher si l'air ambiant n'est pas saturé :

$$P_{\mathrm{ext}} < P_{\mathrm{sat}}(T)$$

### Q32
#### Solution
Le vent renouvelle l'air au contact du sol et évacue la vapeur d'eau émise : la pression partielle externe $P_{\mathrm{ext}}$ reste faible (pas de saturation locale de la couche d'air limite), donc le gradient $P(H) - P_{\mathrm{ext}}$ reste élevé et le flux d'évaporation est plus grand. **Avec du vent, le sol sèche plus vite.**

### Q33
#### Solution
Loi de Fick : $\vec{j} = -D\,\overrightarrow{\mathrm{grad}}\,n_{\mathrm{vap}}$, soit en géométrie unidimensionnelle :

$$j_z = -D\,\frac{\partial n_{\mathrm{vap}}}{\partial z}$$

Unités SI : $j_z$ en molécules·m⁻²·s⁻¹ (ou mol·m⁻²·s⁻¹) ; $D$ en m²·s⁻¹ ; $n_{\mathrm{vap}}$ en molécules·m⁻³ (ou mol·m⁻³) ; le gradient en m⁻¹.

### Q34
#### Solution
Dans la zone sèche, le bilan local de molécules s'écrit $\partial n_{\mathrm{vap}}/\partial t + \overrightarrow{\mathrm{div}}\,\vec{j} = 0$. En régime stationnaire, $\partial n_{\mathrm{vap}}/\partial t = 0$, donc $\overrightarrow{\mathrm{div}}\,\vec{j} = 0$ : la composante $j_z$ est uniforme, et comme la section $S$ est constante, le débit $\Phi_s = j_z S$ est **uniforme**.

### Q35
#### Solution
Pour $z_m(t) < z < H$, on a $j_z = \Phi_s/S = -D\,\mathrm{d}n_{\mathrm{vap}}/\mathrm{d}z$. L'intégration entre $z_m$ et $z$ donne :

$$n_{\mathrm{vap}}(z) = n_{\mathrm{vap}}(z_m) - \frac{\Phi_s}{D\,S}\,(z - z_m)$$

### Q36
#### Solution
En $z = z_m$, la vapeur est en équilibre thermodynamique avec l'eau liquide : $P(z_m) = P_{\mathrm{sat}}(T)$. La vapeur étant un gaz parfait, $P = n_{\mathrm{vap}}\,k_B T = n_{\mathrm{vap}} RT/N_A$, donc :

$$n_{\mathrm{vap}}(z_m) = \frac{N_A\,P_{\mathrm{sat}}(T)}{R\,T}$$

### Q37
#### Solution
En reportant Q36 dans Q35 :

$$n_{\mathrm{vap}}(z) = \frac{N_A P_{\mathrm{sat}}(T)}{R T} - \frac{\Phi_s}{D S}\,(z - z_m)$$

### Q38
#### Solution
$P(H) = n_{\mathrm{vap}}(H)\,RT/N_A$, donc d'après Q37 :

$$P(H) = P_{\mathrm{sat}}(T) - \frac{R\,T\,\Phi_s\,(H - z_m)}{N_A\,D\,S}$$

### Q39
#### Solution
À l'interface sol-atmosphère ($z = H$), le débit surfacique vaut $j = \Phi_s/S = h\,(P(H) - P_{\mathrm{ext}})$. En remplaçant $P(H)$ par l'expression de Q38 :

$$\frac{\Phi_s}{S} = h\left(P_{\mathrm{sat}} - P_{\mathrm{ext}} - \frac{RT\,\Phi_s(H-z_m)}{N_A D S}\right)$$

$$\Phi_s = \frac{h\,S\,(P_{\mathrm{sat}}(T) - P_{\mathrm{ext}})}{1 + \dfrac{h\,R\,T\,(H - z_m)}{N_A\,D}}$$

### Q40
#### Solution
Bilan de molécules d'eau à l'interface mobile $z = z_m(t)$ : la zone mouillée $0 \leq z \leq z_m$ contient $N = n_{\mathrm{liq}}\,S\,z_m$ molécules liquides, et elle en perd $\Phi_s$ par unité de temps à sa face supérieure. La conservation s'écrit $\mathrm{d}N/\mathrm{d}t = -\Phi_s$, soit :

$$n_{\mathrm{liq}}\,S\,\frac{dz_m}{dt} = -\Phi_s$$

### Q41
#### Solution
En combinant Q39 et Q40 :

$$\left(1 + \frac{hRT(H - z_m)}{N_A D}\right)\frac{dz_m}{dt} = -\frac{h\,(P_{\mathrm{sat}} - P_{\mathrm{ext}})}{n_{\mathrm{liq}}}$$

En intégrant de $z_m(0) = H$ à $z_m(\tau_s) = 0$ (séparation des variables, le membre de gauche s'intègre en $H + \frac{hRT}{2N_A D}H^2$) :

$$\tau_{séchage} = \frac{n_{\mathrm{liq}}}{h\,(P_{\mathrm{sat}} - P_{\mathrm{ext}})}\left(H + \frac{h\,R\,T}{2N_A D}\,H^2\right)$$

soit encore :

$$\tau_{séchage} = \frac{n_{\mathrm{liq}}\,H}{h\,(P_{\mathrm{sat}} - P_{\mathrm{ext}})} + \frac{n_{\mathrm{liq}}\,R\,T\,H^2}{2\,N_A\,D\,(P_{\mathrm{sat}} - P_{\mathrm{ext}})}$$

### Q42
#### Solution
L'évaporation à la surface et la diffusion dans la couche sèche agissent comme deux « résistances » en série : $1/h$ pour l'évaporation, et $RT(H - z_m)/(N_A D)$ pour la diffusion. La hauteur limite où les deux phénomènes sont comparables s'obtient en égalant les deux résistances :

$$H_{\lim} = \frac{N_A\,D}{h\,R\,T}$$

Pour $H \ll H_{\lim}$, c'est l'**évaporation** qui est déterminante ($\tau \propto H$) ; pour $H \gg H_{\lim}$, c'est la **diffusion** dans la couche sèche ($\tau \propto H^2$).

### Q43
#### Solution
Application numérique avec $T = 300\ \mathrm{K}$, $D = 5\times10^{-6}\ \mathrm{m^2\cdot s^{-1}}$, $h = 5\times10^{17}\ \mathrm{m^{-2}\,s^{-1}\,Pa^{-1}}$ :

$$H_{\lim} = \frac{6{,}022\times10^{23} \times 5\times10^{-6}}{5\times10^{17} \times 8{,}31 \times 300} \approx 2{,}4\times10^{-3}\ \mathrm{m} \approx 2{,}4\ \mathrm{mm}$$

Positionnement des zones sur les figures 11 et 12 (échelles différentes) :

- **figure 12** (hauteur en **mm**, 0 à 2 mm) : zone $H \lesssim H_{\lim} \approx 2{,}4\ \mathrm{mm}$, séchage limité par l'**évaporation** à l'interface sol-atmosphère, temps de séchage quasi **linéaire** en $H$ ;
- **figure 11** (hauteur en **cm**, 0 à 2 cm) : zone $H \gg H_{\lim}$, séchage limité par la **diffusion** de la vapeur dans la couche sèche, temps de séchage quasi **quadratique** en $H$ ;
- la courbe complète présente un **coude** au voisinage de $H_{\lim} \approx 2{,}4\ \mathrm{mm}$.

## Bilan

- **Partie I** : sismographe = oscillateur amorti forcé, équation $m\ddot{u} + \lambda\dot{u} + ku = \lambda\dot{z}_S - m\ddot{z}_S$, fonction de transfert passe-haut $H(j\omega) = \frac{m\omega^2 + j\lambda\omega}{k - m\omega^2 + j\lambda\omega}$ ; mesure fidèle si $\omega \gg \omega_0$ et $\omega \gg \lambda/m$ (suspension souple, opposition de phase) ; pas de résonance si $\lambda/\sqrt{km} \geq \sqrt{2}$. Numérisation : $f_e = 2480/(\text{durée})$, $f_{\max} = f_e/2 = 124/\text{base}$ (Shannon), repliement spectral sinon. Électronique : sommateur inverseur $V_s = -R_0\sum V_i/R_i$ ; produit de deux sinusoïdes = raies à $f_1 \pm f_2$.
- **Partie II** : à pH 9,3, phosphore sous $\mathrm{HPO_4^{2-}}$ et azote sous $\mathrm{NH_4^+ = NH_3}$ ; précipitation si $Q \geq K_s$ ; $[\mathrm{Mg^{2+}}]_{\min} = 2{,}5\times10^{-4}\ \mathrm{mol/L}$, soit ≈ 24 g de $\mathrm{MgCl_2}$ par m³.
- **Partie III** : diagramme eau–NaCl (liquidus, eutectique P ≈ −21 °C) ; eau de mer : congélation de la glace dès ≈ −1,8 °C sans plateau, plateau eutectique ; $v/V = 1 - 0{,}9/1{,}1 \approx 0{,}18$ ; fonte totale de la banquise ≈ 1,5 cm de montée des océans.
- **Partie IV** : $\mathrm{div}\,B = 0$, $\mathrm{rot}\,B = \mu_0 j$ ; conservation locale ; tourbillon de Rankine $v = \omega_0 r$ puis $\omega_0 R_T^2/r$ ; Bernoulli : $P(R_T) = P^\circ - \frac{1}{2}\rho_0\omega_0^2R_T^2$ ; dépression ≈ 1500 Pa pour 180 km/h ; force d'aspiration sur une tuile ≈ 105 N > poids ≈ 27,5 N → collage nécessaire.
- **Partie V** : $6\,\mathrm{CO_2} + 6\,\mathrm{H_2O} \to \mathrm{C_6H_{12}O_6} + 6\,\mathrm{O_2}$ ; $V(\mathrm{O_2}) = 6mRT/(M_g P)$ ; $\Delta_r G \approx +2970\ \mathrm{kJ/mol}$ dans l'atmosphère : réaction provoquée, d'où le rôle des forêts chlorophylliennes.
- **Partie VI** : Fick $j_z = -D\,\partial n_{\mathrm{vap}}/\partial z$ ; profil linéaire de $n_{\mathrm{vap}}$ dans la zone sèche ; $\Phi_s = \frac{hS(P_{\mathrm{sat}} - P_{\mathrm{ext}})}{1 + hRT(H-z_m)/(N_A D)}$ ; $\tau_{séchage} = \frac{n_{\mathrm{liq}}}{h(P_{\mathrm{sat}}-P_{\mathrm{ext}})}\left(H + \frac{hRT}{2N_A D}H^2\right)$ ; $H_{\lim} = N_A D/(hRT) \approx 2{,}4\ \mathrm{mm}$ (évaporation dominante en dessous, diffusion au-dessus).
- **Limites** : questions appuyées sur les figures 1 à 12 (images non OCRisées) traitées par la méthode, avec les seules valeurs déductibles du texte ; voir la revue.

# CCINP TSI — Modélisation 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/cab4dbd82fa368612289f1b9031f270bbb3849ce#diff-34a9da008f55ed8828ea8a2f2960f564c9f1bc6b76d4ab99699238bc6c606609) |

## Présentation du sujet

Épreuve spécifique de modélisation de la filière TSI, durée 3 heures, calculatrices interdites. Le sujet comporte **trois parties indépendantes**, pour **41 questions** au total, autour de l'étude d'une **platine vinyle** :

- **Partie I (Q1 à Q7)** : calcul du moment d'inertie du plateau tournant — matrice d'inertie, symétries, coordonnées cylindriques, décomposition du volume en trois solides de révolution.
- **Partie II (Q8 à Q25)** : pilotage du moteur (vitesse non asservie, réglage manuel au stroboscope) — théorème du moment cinétique, équation différentielle linéaire du premier ordre avec frottements sec et fluide, temps de réponse à 5 %, puis comportement pendant la lecture : spirale d'Archimède du sillon sur 30 min.
- **Partie III (Q26 à Q41)** : commande du moteur synchrone triphasé par onduleur en pleine onde — signaux créneaux, tableau de commutations, série de Fourier, fonction de transfert de la bobine (filtre passe-bas), diagramme de Bode, et choix de l'angle de conduction $\delta = \pi/6$ pour éliminer l'harmonique 3.

Notions mobilisées : matrice d'inertie et symétries d'un solide, coordonnées cylindriques, théorème du moment cinétique, équations différentielles linéaires du premier et second ordres, temps de réponse à 5 %, spirale d'Archimède, systèmes triphasés équilibrés, onduleur pleine onde, série de Fourier, transformée de Laplace, fonction de transfert du premier ordre, diagramme de Bode.

Questions abordables à ne pas laisser passer : Q1, Q3, Q4, Q5, Q9, Q10, Q11, Q15, Q16, Q17, Q18, Q19, Q26, Q28, Q29, Q33. Questions plus techniques : Q6-Q7 (intégrales triples), Q12-Q14 (temps de réponse, logarithmes), Q20-Q23 (équation du second ordre), Q24-Q25 (lecture de courbes et ordre de grandeur), Q31 (tracé de Bode), Q34-Q39 (coefficients de Fourier). Gestion du temps : compter environ 55-60 min par partie, en commençant par celle où l'on est le plus à l'aise.

## Partie I — Inertie du plateau

**I.1 — Simplification de l'étude**

### Q1

#### Solution

Le plateau est un solide de révolution d'axe $(O,\vec z)$ : il admet les plans $(xOz)$ (symétrie $y \to -y$) et $(yOz)$ (symétrie $x \to -x$) comme plans de symétrie.

Les termes non diagonaux de la matrice d'inertie sont les produits d'inertie :

$$I_{xy} = -\int_V xy\,dm, \qquad I_{xz} = -\int_V xz\,dm, \qquad I_{yz} = -\int_V yz\,dm.$$

Par symétrie par rapport à $(xOz)$, le domaine $V$ est symétrique en $y$ et les intégrandes de $I_{xy}$ et $I_{yz}$ sont impaires en $y$ : ces intégrales sont nulles. Par symétrie par rapport à $(yOz)$, $I_{xy}$ et $I_{xz}$ sont nulles. Ainsi :

$$\boxed{I(O,\text{plateau}) = \begin{pmatrix} \int_V (y^2+z^2)\,dm & 0 & 0 \\ 0 & \int_V (x^2+z^2)\,dm & 0 \\ 0 & 0 & \int_V (x^2+y^2)\,dm \end{pmatrix}}$$

La matrice (1) est donc diagonale.

**I.2 — Décomposition du volume du plateau**

### Q2

#### Solution

Sur le document réponse DR1 (section du plateau dans le demi-plan $(r,z)$, $r \geq 0$), les trois sections cotées sont :

- **volume 1** : rectangle $r \in [r_1, r_2]$, $z \in [0, H]$ — hachures à 30° à droite ;
- **volume 2** : rectangle $r \in [r_2, r_3]$, $z \in [H-e, H]$ — hachures à 30° à gauche ;
- **volume 3** : trapèze de sommets $(r_3, 0)$, $(r_5, 0)$, $(r_4, H)$, $(r_3, H)$, c'est-à-dire le rectangle $r \in [r_3, r_4]$, $z \in [0,H]$ complété du triangle $ABC$ de sommets $A(r_5,0)$, $B(r_4,H)$, $C(r_4,0)$ — hachures à 60° à droite.

```text
 z
 ↑
 H ┤   ┌─────┬────────────────────────┬─────┐
H−e┤   │     ├────────────────────────┤     │╲
   │   │  1  │                        │  3  │ ╲
   │   │     │         (vide)         │     │  ╲
 0 └───┴─────┴────────────────────────┴─────┴───╲──→ r
   O   r1    r2                       r3    r4  r5
   1 : de r1 à r2, sur toute la hauteur H (hachures à 30° à droite)
   2 : bande de r2 à r3, entre H−e et H (hachures à 30° à gauche)
   3 : de r3 à r5, bord oblique de B(r4, H) à A(r5, 0) (hachures à 60° à droite)
```

Les trois volumes sont disjoints deux à deux (aux frontières près, de mesure nulle) et leur réunion est la section entière du plateau : c'en est une **partition**. Le moment d'inertie étant additif sur une partition du solide,

$$I(O,\text{plateau})_z = I(O,\text{vol}_1)_z + I(O,\text{vol}_2)_z + I(O,\text{vol}_3)_z,$$

et chacun des trois volumes est un solide de révolution autour de $(O,\vec z)$, auquel s'applique la formule (3). La décomposition convient donc pour déterminer l'inertie du plateau.

### Q3

#### Solution

Pour le volume 1, les intervalles sont $r \in [r_1, r_2]$, $\theta \in [0, 2\pi]$, $z \in [0, H]$. D'après (3) :

$$I(O,\text{vol}_1)_z = \rho \int_0^H dz \int_0^{2\pi} d\theta \int_{r_1}^{r_2} r^3\,dr = \rho \cdot H \cdot 2\pi \cdot \frac{r_2^4 - r_1^4}{4}.$$

$$\boxed{I(O,\text{vol}_1)_z = 2\pi H \rho\,\frac{r_2^4 - r_1^4}{4}. \quad (4)}$$

### Q4

#### Solution

Le volume 2 est le cylindre creux $r \in [r_2, r_3]$, $z \in [H-e, H]$, de hauteur $e$. Par la même formule (3) :

$$\boxed{I(O,\text{vol}_2)_z = 2\pi e \rho\,\frac{r_3^4 - r_2^4}{4}.}$$

### Q5

#### Solution

Le solide $S_a$ est le cylindre creux $r \in [r_3, r_4]$, $z \in [0, H]$ ; d'après (4) :

$$\boxed{I(O,S_a)_z = 2\pi H \rho\,\frac{r_4^4 - r_3^4}{4}.}$$

### Q6

#### Solution

La droite $(AB)$ passe par $A(r_5, 0)$ et $B(r_4, H)$. Son équation réduite ($z$ en fonction de $r$) :

$$z = \frac{H - 0}{r_4 - r_5}(r - r_5) = H\,\frac{r_5 - r}{r_5 - r_4}.$$

Par inversion :

$$\boxed{r(z) = r_5 - z\,\frac{r_5 - r_4}{H}.}$$

Pour le solide $S_b$ (rotation du triangle $ABC$ autour de $(O,\vec z)$), à la cote $z$ le rayon varie de $r_4$ à $r(z) = r_5 - z(r_5-r_4)/H$, ce qui redonne bien l'intégrale proposée :

$$I(O,S_b)_z = \rho \int_0^H dz \int_0^{2\pi} d\theta \int_{r_4}^{r_5 - z\frac{r_5-r_4}{H}} r^3\,dr.$$

### Q7

#### Solution

$$I(O,S_b)_z = \rho \int_0^H dz \int_0^{2\pi} d\theta \left[\frac{r^4}{4}\right]_{r_4}^{r_5 - z(r_5-r_4)/H} = \frac{\pi\rho}{2}\int_0^H \left[\left(r_5 - z\frac{r_5-r_4}{H}\right)^4 - r_4^4\right] dz.$$

Par le changement de variable $u = r_5 - z(r_5-r_4)/H$ (qui varie de $r_5$ à $r_4$, avec $dz = -\frac{H}{r_5-r_4}du$) :

$$I(O,S_b)_z = \frac{\pi\rho H}{2(r_5-r_4)}\int_{r_4}^{r_5}(u^4 - r_4^4)\,du = \frac{\pi\rho H}{2(r_5-r_4)}\left[\frac{r_5^5 - r_4^5}{5} - r_4^4(r_5-r_4)\right].$$

$$\boxed{I(O,S_b)_z = \frac{\pi\rho H}{2}\left(\frac{r_5^5 - r_4^5}{5(r_5-r_4)} - r_4^4\right) = \frac{\pi\rho H}{10}\left(r_5^4 + r_5^3 r_4 + r_5^2 r_4^2 + r_5 r_4^3 - 4r_4^4\right).}$$

Pour la suite de l'étude, on note $J = I(O,\text{plateau})_z = 0{,}1\ \mathrm{kg\cdot m^2}$.

## Partie II — Accélération de la platine

**II.1 — Première solution de pilotage**

### Q8

#### Solution

**Système isolé** : l'ensemble {plateau + disque}, en liaison pivot d'axe $(O,\vec z)$ avec le bâti. **Référentiel** : celui du bâti, supposé galiléen. On applique le **théorème du moment cinétique** au plateau en $O$, projeté sur l'axe $(O,\vec z)$ :

$$\frac{d\sigma_z}{dt} = \sum \mathcal{M}_z(\text{actions extérieures}), \qquad \sigma_z = J\,\omega_p(t).$$

Bilan des moments selon $\vec z$ : le poids et les actions de la liaison pivot ont un moment nul selon $\vec z$ ; le couple moteur a pour moment $C_p(t)$ ; le couple de frottements secs, opposé au mouvement, a pour moment $-C_{fs}$ ; le couple de frottements fluides a pour moment $-\mu_{ff}\omega_p(t)$. D'où :

$$\boxed{J\frac{d\omega_p(t)}{dt} = C_p(t) - C_{fs} - \mu_{ff}\,\omega_p(t). \quad (5)}$$

### Q9

#### Solution

**Condition initiale** : le plateau démarre de l'arrêt, $\omega_p(0) = 0$.

Avec $C_p(t) = C_{nom}$ constant, l'équation (5) s'écrit :

$$\frac{d\omega_p}{dt} + \frac{\mu_{ff}}{J}\,\omega_p = \frac{C_{nom} - C_{fs}}{J}.$$

Solution particulière constante : $\omega_{fin} = \dfrac{C_{nom} - C_{fs}}{\mu_{ff}}$. La constante de temps est $\tau = J/\mu_{ff} = \dfrac{0{,}1}{2\cdot10^{-2}} = 5$ s. La solution générale $\omega_p(t) = \omega_{fin} + K e^{-t/\tau}$ avec $\omega_p(0) = 0$ donne $K = -\omega_{fin}$ :

$$\boxed{\omega_p(t) = \omega_{fin}\left(1 - e^{-\mu_{ff}t/J}\right) = \frac{C_{nom}-C_{fs}}{\mu_{ff}}\left(1 - e^{-t/\tau}\right).}$$

### Q10

#### Solution

$$\frac{d\omega_p}{dt} = \frac{\omega_{fin}}{\tau}\,e^{-t/\tau} > 0 \quad \text{pour } t \geq 0.$$

Le signe vient de $\omega_{fin} > 0$ : il faut $C_{nom} > C_{fs}$ pour que le plateau démarre. La vitesse $\omega_p$ est donc **strictement croissante** sur $[0, +\infty[$, avec $\omega_p(0) = 0$ et

$$\lim_{t \to +\infty} \omega_p(t) = \omega_{fin}.$$

La courbe de $\omega_p$ admet donc une **asymptote horizontale** d'équation $\omega = \omega_{fin} = (C_{nom}-C_{fs})/\mu_{ff}$.

### Q11

#### Solution

En régime établi, la vitesse finale doit valoir $N_{fin} = 33$ tours·min$^{-1}$, soit

$$\omega_{fin} = \frac{33 \times 2\pi}{60} = \frac{11\pi}{10}\ \mathrm{rad\cdot s^{-1}} \approx 3{,}46\ \mathrm{rad\cdot s^{-1}}.$$

Comme $\omega_{fin} = (C_{nom}-C_{fs})/\mu_{ff}$ :

$$C_{nom} = C_{fs} + \mu_{ff}\,\omega_{fin} = 0{,}4 + 2\cdot10^{-2} \times \frac{11\pi}{10} = 0{,}4 + 0{,}022\pi.$$

$$\boxed{C_{nom} = 0{,}4 + 0{,}022\pi \approx 0{,}47\ \mathrm{N\cdot m}.}$$

### Q12

#### Solution

Par définition, $\omega_p(t_{5\%}) = 0{,}95\,\omega_{fin}$, soit $1 - e^{-\mu_{ff}t_{5\%}/J} = 0{,}95$, d'où $e^{-\mu_{ff}t_{5\%}/J} = 0{,}05$ et

$$\boxed{t_{5\%} = -\frac{\ln(0{,}05)\,J}{\mu_{ff}}.}$$

Avec $\ln(0{,}05) \simeq -3$, $J = 0{,}1$ kg·m² et $\mu_{ff} = 2\cdot10^{-2}$ N·m·rad⁻¹·s :

$$t_{5\%} = \frac{3 \times 0{,}1}{2\cdot10^{-2}} = 15\ \mathrm{s}.$$

Justification : $\omega_p$ étant croissante (Q10), pour tout $t \geq t_{5\%}$ :

$$\omega_p(t) \geq \omega_p(t_{5\%}) = 0{,}95\,\omega_{fin},$$

et d'autre part $\omega_p(t) < \omega_{fin} \leq 1{,}05\,\omega_{fin}$ ; donc $\forall t \geq t_{5\%}$, $\omega_p(t) \in [0{,}95\,\omega_{fin}; 1{,}05\,\omega_{fin}]$.

(Remarque : $t_{5\%} = 15$ s ne respecte pas le cahier des charges $t_{5\%} < 8$ s, ce qui motive la seconde solution de pilotage de II.2.)

**II.2 — Deuxième solution de pilotage**

### Q13

#### Solution

Sur $t \in [0, 2\ \mathrm{s}]$, $C_p(t) = C_{dem} = 0{,}62\ \mathrm{N\cdot m}$. D'après Q9 :

$$\omega_p(t) = \frac{C_{dem}-C_{fs}}{\mu_{ff}}\left(1 - e^{-\mu_{ff}t/J}\right) = \frac{0{,}22}{0{,}02}\left(1 - e^{-0{,}2t}\right) = 11\left(1 - e^{-0{,}2t}\right).$$

Valeur exacte en $t = 2$ s : $\omega_p(2) = 11\,(1 - e^{-0{,}4})\ \mathrm{rad\cdot s^{-1}}$.

Avec l'approximation donnée $e^{-2\mu_{ff}/J} = e^{-0{,}4} \simeq 0{,}656$ :

$$\omega_p(2) \simeq 11 \times (1 - 0{,}656) = 11 \times 0{,}344 = 3{,}784 \approx 3{,}8\ \mathrm{rad\cdot s^{-1}}.$$

Fréquence de rotation en $t = 2$ s : $N_p(2) = \dfrac{60\,\omega_p(2)}{2\pi} = \dfrac{30\,\omega_p(2)}{\pi} = \dfrac{330\,(1-e^{-0{,}4})}{\pi}$ tours·min$^{-1}$ (valeur exacte), soit $N_p(2) \simeq \dfrac{30 \times 3{,}784}{3{,}14} \approx 36{,}1$ tours·min$^{-1}$.

$$\boxed{\omega_p(2) = 11(1-e^{-0{,}4}) \simeq 3{,}8\ \mathrm{rad\cdot s^{-1}}, \qquad N_p(2) \simeq 36\ \text{tours}\cdot\text{min}^{-1}.}$$

### Q14

#### Solution

Sur $t \in [2, +\infty[$, on admet que

$$\omega_p(t) = 3{,}5 + 0{,}45\,e^{-2t/9{,}5},$$

ce qui donne bien $\omega_p(2) \simeq 3{,}5 + 0{,}45 \times 0{,}656 \simeq 3{,}8$ rad/s (continuité) et l'asymptote $\omega_{fin} = (0{,}47-0{,}4)/0{,}02 = 3{,}5$ rad/s. Cette fonction est strictement décroissante sur $[2, +\infty[$ vers $3{,}5$.

Bande à 5 % autour de la valeur finale : $[0{,}95 \times 3{,}5; 1{,}05 \times 3{,}5] = [3{,}325; 3{,}675]$ rad/s. La borne inférieure n'est jamais franchie ($\omega_p > 3{,}5 > 3{,}325$) ; il reste à résoudre $\omega_p(t_{5\%}) = 3{,}675$ :

$$0{,}45\,e^{-2t_{5\%}/9{,}5} = 0{,}175 \quad\Longleftrightarrow\quad e^{-2t_{5\%}/9{,}5} = \frac{0{,}175}{0{,}45} = \frac{35}{90}.$$

Avec $\ln(35/90) \simeq -0{,}94$ :

$$t_{5\%} = \frac{9{,}5}{2} \times 0{,}94 \approx 4{,}5\ \mathrm{s}.$$

Pour tout $t \geq t_{5\%}$, $\omega_p(t)$ reste dans $[3{,}5; 3{,}675] \subset [3{,}325; 3{,}675]$ puisque la fonction est décroissante et minorée par $3{,}5$.

$$\boxed{t_{5\%} \approx 4{,}5\ \mathrm{s} < 8\ \mathrm{s} \ : \text{le cahier des charges est respecté avec la nouvelle commande.}}$$

**II.3 — Pilotage du moteur pendant la lecture**

### Q15

#### Solution

La lecture d'une face dure 30 min à 33 tours·min$^{-1}$ :

$$\boxed{n_{tot} = 33 \times 30 = 990\ \text{tours}.}$$

### Q16

#### Solution

Pendant la lecture, la tête de lecture balaie toute la spirale, du bord extérieur au bord intérieur, ce qui correspond aux $n_{tot}$ tours effectués par le disque :

$$\boxed{\theta_{int} = 2\pi\,n_{tot} = 1980\pi \approx 6{,}22\cdot10^{3}\ \mathrm{rad}.}$$

### Q17

#### Solution

Le pas $h$ est la diminution de rayon par tour de spirale (distance entre deux sillons). Sur les $n_{tot}$ tours, le rayon passe de $R_{ext} = 150$ mm à $R_{int} = 75$ mm :

$$h = \frac{R_{ext} - R_{int}}{n_{tot}} = \frac{150 - 75}{990}\ \mathrm{mm} = \frac{75}{990}\ \mathrm{mm} \approx 0{,}0758\ \mathrm{mm}.$$

$$\boxed{h \simeq 75\ \mu\mathrm{m}.}$$

### Q18

#### Solution

La spirale a pour équation polaire $R(\theta_p) = a\,\theta_p + b$. La condition $R(0) = R_{ext}$ donne $b = R_{ext}$, et $a = -h/(2\pi)$ puisque le rayon diminue de $h$ par tour ($2\pi$ radians). D'où :

$$\boxed{R(\theta_p(t)) = R_{ext} - \frac{h}{2\pi}\,\theta_p(t).}$$

### Q19

#### Solution

La composante horizontale de l'action de la tête est la force de frottement diamant/vinyle, de norme

$$\boxed{\|\vec F_{pointe}\| = f_{dv}\,P_{tete} = 0{,}3 \times 30\cdot10^{-3} = 9\cdot10^{-3}\ \mathrm{N}.}$$

### Q20

#### Solution

**Système** : le plateau. On applique le **théorème du moment cinétique** en $O$ sur $(O,\vec z)$ (l'énoncé parle de résultante dynamique appliquée au plateau), dans le référentiel galiléen du bâti :

$$J\,\ddot\theta_p = \sum \mathcal{M}_z.$$

Moments selon $\vec z$ : $C_p(t)$ (couple moteur), $-C_{fs}$ (frottement sec), $-\mu_{ff}\dot\theta_p$ (frottement fluide). Le poids, les actions de la liaison pivot et la composante verticale $\vec P_{tete}$ de l'action de la tête ont un moment nul selon $\vec z$. La composante horizontale $\vec F_{pointe}$, perpendiculaire à $OM(\theta_p)$, a pour moment $-R(\theta_p)\,\|\vec F_{pointe}\|$, avec (Q18) $R(\theta_p) = R_{ext} - \frac{h\theta_p}{2\pi}$ :

$$-R(\theta_p)\,F = -R_{ext}F + \frac{F h}{2\pi}\,\theta_p.$$

D'où :

$$J\ddot\theta_p = C_p(t) - C_{fs} - \mu_{ff}\dot\theta_p - R_{ext}F + \frac{Fh}{2\pi}\theta_p,$$

soit, après réarrangement,

$$\boxed{J\ddot\theta_p(t) + \mu_{ff}\dot\theta_p(t) - \frac{\|\vec F_{pointe}\|\,h}{2\pi}\,\theta_p(t) = C_p(t) - C_{fs} - R_{ext}\,\|\vec F_{pointe}\|. \quad (6)}$$

### Q21

#### Solution

Équation sans second membre : $J\ddot\theta + \mu_{ff}\dot\theta - \frac{Fh}{2\pi}\theta = 0$. Équation caractéristique :

$$J r^2 + \mu_{ff} r - \frac{Fh}{2\pi} = 0,$$

de discriminant $\Delta = \mu_{ff}^2 + 4J\,\dfrac{Fh}{2\pi} > 0$. Les deux racines

$$r_\pm = \frac{-\mu_{ff} \pm \sqrt{\Delta}}{2J}$$

sont de signes contraires (leur produit vaut $-Fh/(2\pi J) < 0$) : $r_+ > 0 > r_-$. Les solutions de l'équation homogène sont donc :

$$\boxed{\theta_h(t) = A\,e^{r_+ t} + B\,e^{r_- t}.}$$

### Q22

#### Solution

On cherche une solution particulière constante $\theta = m$. En reportant dans (6) ($\dot\theta = \ddot\theta = 0$) :

$$-\frac{Fh}{2\pi}\,m = C_p - C_{fs} - R_{ext}F,$$

$$\boxed{m = \frac{2\pi\,(C_{fs} + R_{ext}F - C_p)}{Fh}.}$$

### Q23

#### Solution

Solution générale : $\theta(t) = m + A e^{r_+ t} + B e^{r_- t}$. Les conditions initiales $\theta(0) = 0$ et $\dot\theta(0) = 0$ donnent le système :

$$m + A + B = 0, \qquad A r_+ + B r_- = 0.$$

D'où $A = \dfrac{m\,r_-}{r_+ - r_-}$ et $B = -\dfrac{m\,r_+}{r_+ - r_-}$, et finalement :

$$\boxed{\theta(t) = m\left[1 + \frac{r_-\,e^{r_+ t} - r_+\,e^{r_- t}}{r_+ - r_-}\right].}$$

Avec $r_\pm = \dfrac{-\mu_{ff} \pm \sqrt{\Delta}}{2J}$ (Q21), donc $r_+ - r_- = \dfrac{\sqrt{\Delta}}{J}$, la solution s'écrit en fonction de $m$ et $\Delta$ :

$$\theta(t) = m\left[1 - \frac{\sqrt{\Delta} + \mu_{ff}}{2\sqrt{\Delta}}\,e^{\frac{-\mu_{ff} + \sqrt{\Delta}}{2J}\,t} - \frac{\sqrt{\Delta} - \mu_{ff}}{2\sqrt{\Delta}}\,e^{\frac{-\mu_{ff} - \sqrt{\Delta}}{2J}\,t}\right].$$

### Q24

#### Solution

Après la phase de démarrage, la fréquence $N_p$ **augmente très légèrement**, de façon quasi linéaire, au cours de la lecture (troisième tracé de la figure 9 : d'environ $32{,}8$ à $33{,}1$ tours·min$^{-1}$ sur $[1;30]$ min) : lorsque la tête progresse sur la spirale d'Archimède, le rayon $R(\theta_p(t))$ diminue (de 150 mm vers 75 mm), donc le bras de levier de la force de frottement de la pointe diminue et le couple résistant $F\cdot R(\theta_p)$ diminue ; à couple moteur constant, la vitesse de régime augmente légèrement.

### Q25

#### Solution

Lecture de la figure 9 (troisième tracé) : sur $[1;30]$ min, $N_p$ reste comprise entre $32{,}8$ et $33{,}1$ tours·min$^{-1}$ environ. L'écart à 33 tours·min$^{-1}$ ne dépasse pas $0{,}2$ tours·min$^{-1}$, soit $0{,}2/33 \approx 0{,}6\ \%$, inférieur aux $2\ \%$ tolérés.

Le modèle redonne ces valeurs : en régime quasi établi ($\ddot\theta_p \approx 0$), l'équation (6) se réduit approximativement à

$$\mu_{ff}\,\omega_p \approx C_p - C_{fs} - F\,R(\theta_p).$$

Avec $C_p = C_{nom} = 0{,}47$ N·m, $C_{fs} = 0{,}4$ N·m, $F = 9\cdot10^{-3}$ N, et $R$ variant de $0{,}150$ m à $0{,}075$ m au cours de la lecture :

$$\omega_p \in \left[\frac{0{,}07 - 9\cdot10^{-3}\times0{,}150}{0{,}02}\ ;\ \frac{0{,}07 - 9\cdot10^{-3}\times0{,}075}{0{,}02}\right] = [3{,}43\ ;\ 3{,}47]\ \mathrm{rad\cdot s^{-1}}.$$

Soit en tours·min$^{-1}$ ($N = 30\omega/\pi$) :

$$N_p \in [32{,}8\ ;\ 33{,}1]\ \text{tours}\cdot\text{min}^{-1}.$$

Le cahier des charges demande $33 \pm 2\%$, soit $[32{,}34; 33{,}66]$ tours·min$^{-1}$ : l'intervalle obtenu est inclus dans cette bande.

$$\boxed{\text{Sur } [1;30]\ \text{min, } \omega_p \text{ respecte le cahier des charges : si la vitesse a été bien réglée au départ, il n'est pas nécessaire d'asservir la vitesse de rotation.}}$$

## Partie III — Commande du moteur

### Q26

#### Solution

Lecture de la figure 11 : en $\theta_c = 0$, $i_a = I_m$ et $i_b = i_c = -I_m/2$, d'où $\cos\Psi = -1/2$ ; $i_b$ atteint son maximum $I_m$ en $\theta_c = 2\pi/3$, $i_c$ en $\theta_c = 4\pi/3$. Les trois courants forment un système triphasé équilibré : $i_b$ est en retard de $2\pi/3$ sur $i_a$, et $i_c$ en avance de $2\pi/3$ (leur somme est nulle à chaque instant). La comparaison avec $i_b = I_m\cos(\theta_c - \Psi)$ donne :

$$\boxed{\Psi = \frac{2\pi}{3}\ \mathrm{rad}.}$$

### Q27

#### Solution

D'après la figure 13 : $u = +E$ sur $[\delta, \pi-\delta]$, ce qui impose K1 et K4 fermés (K2, K3 ouverts) ; $u = -E$ sur $[\pi+\delta, 2\pi-\delta]$, ce qui impose K2 et K3 fermés (K1, K4 ouverts) ; $u = 0$ ailleurs, les deux bornes de la bobine étant alors reliées au même pôle de la source (K1 et K3 fermés, ou K2 et K4 fermés). La colonne K1 est imposée par le DR2 (O, F, F, O, O) et K2 est toujours le complément de K1, comme K4 celui de K3 : deux interrupteurs d'un même bras ne sont jamais fermés ensemble (court-circuit de $E$) ni ouverts ensemble (le courant de la bobine doit pouvoir circuler). Autour de $0$ et de $2\pi$, K1 est ouvert : $u = 0$ s'obtient avec K2 et K4 fermés ; autour de $\pi$, K1 est fermé : $u = 0$ s'obtient avec K1 et K3 fermés. Tableau des commutations du DR2 :

| $\theta_u$ | K1 | K2 | K3 | K4 | $u$ |
|---|---|---|---|---|---|
| $[0; \delta]$ | O | F | O | F | 0 |
| $[\delta; \pi-\delta]$ | F | O | O | F | $+E$ |
| $[\pi-\delta; \pi+\delta]$ | F | O | F | O | 0 |
| $[\pi+\delta; 2\pi-\delta]$ | O | F | F | O | $-E$ |
| $[2\pi-\delta; 2\pi]$ | O | F | O | F | 0 |

### Q28

#### Solution

Loi des mailles dans la branche de l'onduleur (bobine modélisée par une résistance $R$ en série avec une inductance $L$, $u(t)$ tension à ses bornes, $i(t)$ courant) :

$$\boxed{u(t) = R\,i(t) + L\,\frac{di(t)}{dt}.}$$

### Q29

#### Solution

Par transformée de Laplace (conditions initiales nulles), avec $p = j\omega$ en régime sinusoïdal permanent :

$$U = (R + Lp)\,I \quad\Longrightarrow\quad H(j\omega) = \frac{I(j\omega)}{U(j\omega)} = \frac{1}{R + jL\omega}.$$

Forme canonique du premier ordre :

$$\boxed{H(j\omega) = \frac{1/R}{1 + j\omega/\omega_0}, \qquad \omega_0 = \frac{R}{L}.}$$

### Q30

#### Solution

$$|H(j\omega)| = \frac{1}{\sqrt{R^2 + L^2\omega^2}}, \qquad \arg H(j\omega) = -\arctan\frac{L\omega}{R}.$$

$$\boxed{G(\omega) = |H(j\omega)| = \frac{1}{\sqrt{R^2 + L^2\omega^2}}\ \mathrm{A\cdot V^{-1}}, \qquad \Phi(\omega) = -\arctan\frac{L\omega}{R}\ \mathrm{rad}.}$$

### Q31

#### Solution

Avec $R = 4\ \Omega$ et $L = 25\ \mathrm{mH} = 2{,}5\cdot10^{-2}$ H : $\omega_0 = R/L = 160\ \mathrm{rad\cdot s^{-1}}$, soit $\log_{10}\omega_0 = \log_{10}160 = 1 + 4\log_{10}2 \simeq 1 + 4 \times 0{,}3 = 2{,}2$.

- Gain : $G(0) = 1/R = 0{,}25\ \mathrm{A\cdot V^{-1}}$, soit $20\log_{10}(0{,}25) \simeq -12$ dB ; pour $\omega \gg \omega_0$, $G \approx 1/(L\omega)$ : asymptote de pente $-20$ dB/décade à partir de $\log_{10}\omega = 2{,}2$.
- Phase : $0^\circ$ aux basses fréquences, $-45^\circ$ pour $\omega = \omega_0$, tendant vers $-90^\circ$ aux hautes fréquences.

```text
G (dB)
 −12 ───────────────┐
                    ·╲
                    · ╲   pente −20 dB/décade
                    ·  ╲  (−32 dB à 1 600 rad/s, −48 dB à 10^4 rad/s)
     ───────────────┴───────────────→ log10 ω
                   2,2   (ω0 = 160 rad/s ; courbe réelle : −15 dB)

Φ (°)
   0 ───────────────┐
 −45 · · · · · · · ·┼   (courbe réelle : −45° en ω0)
 −90                └───────────────→ log10 ω
                   2,2
```

C'est un filtre **passe-bas** : le gain est maximal à fréquence nulle et tend vers 0 quand $\omega \to \infty$ (l'inductance s'oppose aux variations rapides du courant).

### Q32

#### Solution

Sur $[-3\pi; 3\pi]$, $u$ est le prolongement périodique (période $2\pi$) du signal de la figure 13 : créneaux $+E$ sur $[\delta, \pi-\delta]$ modulo $2\pi$, $-E$ sur $[\pi+\delta, 2\pi-\delta]$ modulo $2\pi$, nul ailleurs.

```text
 u
 +E             ┌──────┐            ┌──────┐            ┌──────┐
  0  ─┐      ┌──┘      └──┐      ┌──┘      └──┐      ┌──┘      └─
 −E   └──────┘            └──────┘            └──────┘
     ┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┴──→ θu
    −3π       −2π       −π         0         π         2π        3π
     paliers nuls : largeur 2δ, centrés sur les multiples de π
```

Pour tout $\theta_u$, $u(-\theta_u) = -u(\theta_u)$ (les créneaux positifs et négatifs sont symétriques par rapport à l'origine) : la fonction $u$ est **impaire**.

### Q33

#### Solution

$$\int_{\delta}^{\pi-\delta} E\sin(n\theta_u)\,d\theta_u = \frac{E}{n}\Big[\cos(n\delta) - \cos\big(n(\pi-\delta)\big)\Big].$$

Or $\cos(n\pi - n\delta) = \cos(n\pi)\cos(n\delta) + \sin(n\pi)\sin(n\delta) = (-1)^n\cos(n\delta)$, donc :

$$\int_{\delta}^{\pi-\delta} E\sin(n\theta_u)\,d\theta_u = \frac{E\cos(n\delta)}{n}\big(1 - (-1)^n\big) = \begin{cases} \dfrac{2E\cos(n\delta)}{n}, & n \text{ impair},\\[2mm] 0, & n \text{ pair}. \end{cases}$$

### Q34

#### Solution

$u$ étant impaire et $2\pi$-périodique : $a_0 = 0$ et $a_n = 0$ pour tout $n \geq 1$. Pour $n \geq 1$, $u$ valant $E$ sur $[\delta, \pi-\delta]$ et 0 sur le reste de $[0,\pi]$ :

$$b_n = \frac{2}{\pi}\int_0^{\pi} u(\theta)\sin(n\theta)\,d\theta = \frac{2}{\pi}\int_{\delta}^{\pi-\delta} E\sin(n\theta)\,d\theta = \frac{2E}{n\pi}\big(1-(-1)^n\big)\cos(n\delta).$$

Donc $b_n = \dfrac{4E\cos(n\delta)}{n\pi}$ pour $n$ impair et $b_n = 0$ pour $n$ pair, d'où

$$u(t) = \sum_{n=0}^{+\infty} \frac{4E\cos((2n+1)\delta)}{(2n+1)\pi}\,\sin\big((2n+1)\omega t\big),$$

qui est bien la série (9) admise.

### Q35

#### Solution

La première harmonique (fondamental, rang 1) a pour pulsation $\omega_1 = \omega = p\,r\,\omega_p$. En lecture à 33 tours·min$^{-1}$, $\omega_p = \dfrac{33\times 2\pi}{60} = 1{,}1\pi \simeq 3{,}3$ rad/s (avec $\pi \simeq 3$), donc

$$\omega_1 = 8 \times 6 \times 3{,}3 = 158{,}4 \approx 158\ \mathrm{rad\cdot s^{-1}}.$$

Gain correspondant :

$$G(\omega_1) = \frac{1}{\sqrt{R^2 + (L\omega_1)^2}} = \frac{1}{\sqrt{16 + (0{,}025 \times 158{,}4)^2}} = \frac{1}{\sqrt{16 + 15{,}7}} \approx \frac{1}{5{,}63}.$$

Sans calculatrice : $\omega_1 \approx 160\ \mathrm{rad\cdot s^{-1}} = \omega_0 = R/L$ (Q31), donc $L\omega_1 \approx R$ et $G(\omega_1) \approx \dfrac{1}{R\sqrt{2}} \simeq \dfrac{0{,}7}{4} \approx 0{,}175\ \mathrm{A\cdot V^{-1}}$ avec l'approximation fournie $1/\sqrt{2} \simeq 0{,}7$ : le fondamental est à la pulsation de coupure ($-15$ dB).

$$\boxed{\omega_1 \approx 158\ \mathrm{rad\cdot s^{-1}}, \qquad G(\omega_1) \approx 0{,}18\ \mathrm{A\cdot V^{-1}}.}$$

### Q36

#### Solution

D'après la définition de l'énoncé, l'harmonique de rang $k$ ($k \geq 1$) est le terme $v_k$ de la série de Fourier, c'est-à-dire le terme en $\sin(k\,\omega t)$ : sa pulsation est

$$\boxed{\omega_k = k\,\omega = k\,p\,r\,\omega_p.}$$

Dans la série (9), seuls les rangs impairs $k = 2n+1$ sont présents : les harmoniques de rang pair sont nuls (Q34).

Le gain $G(\omega) = 1/\sqrt{R^2 + L^2\omega^2}$ est une fonction strictement décroissante de $\omega$ sur $\mathbb{R}_+$. Comme $\omega_{k+1} = (k+1)\,\omega > k\,\omega = \omega_k$ :

$$\boxed{G(\omega_{k+1}) < G(\omega_k).}$$

L'influence de l'harmonique de rang $k+1$ sur le signal final est donc inférieure à celle de l'harmonique de rang $k$.

### Q37

#### Solution

Les harmoniques de rang pair étant nuls (Q34), la première harmonique non nulle après le fondamental est celle de rang 3 :

$$\omega_3 = 3\omega = 3 \times 158{,}4 = 475{,}2 \approx 475\ \mathrm{rad\cdot s^{-1}}.$$

Son gain :

$$G(\omega_3) = \frac{1}{\sqrt{16 + (0{,}025 \times 475{,}2)^2}} = \frac{1}{\sqrt{16 + 141{,}1}} \approx \frac{1}{12{,}5}.$$

Sans calculatrice : $\omega_3 \approx 3\,\omega_0$, donc $G(\omega_3) = \dfrac{1}{R\sqrt{1+3^2}} \approx \dfrac{1}{3R} = \dfrac{1}{12}$, avec l'approximation fournie $1/\sqrt{n^2+1} \simeq 1/n$ pour $n > 2$.

$$\boxed{\omega_3 \approx 475\ \mathrm{rad\cdot s^{-1}}, \qquad G(\omega_3) \approx 0{,}08\ \mathrm{A\cdot V^{-1}}.}$$

### Q38

#### Solution

Pour $\delta = \pi/6$, le coefficient de l'harmonique d'ordre $2n+1$ est proportionnel à $\cos\big((2n+1)\pi/6\big)$. Si $2n+1$ est un multiple de 3, $2n+1 = 3m$ avec $m$ impair (car $2n+1$ est impair), et alors

$$\cos\left(\frac{3m\pi}{6}\right) = \cos\frac{m\pi}{2} = 0 \qquad (m \text{ impair}).$$

$$\boxed{\text{Pour } \delta = \pi/6, \text{ tous les termes tels que } 2n+1 \text{ est multiple de 3 sont nuls (ordres 3, 9, 15, …).}}$$

### Q39

#### Solution

Après le fondamental, l'harmonique 3 étant nul, l'harmonique suivant non nul est celui de rang 5 :

$$\omega_5 = 5\omega = 5 \times 158{,}4 = 792\ \mathrm{rad\cdot s^{-1}},$$

$$G(\omega_5) = \frac{1}{\sqrt{16 + (0{,}025 \times 792)^2}} = \frac{1}{\sqrt{16 + 392}} \approx \frac{1}{20{,}2} \approx 0{,}05\ \mathrm{A\cdot V^{-1}}.$$

Sans calculatrice : $\omega_5 \approx 5\,\omega_0$, donc $G(\omega_5) \approx \dfrac{1}{5R} = \dfrac{1}{20} = 0{,}05\ \mathrm{A\cdot V^{-1}}$.

Conclusion : avec $\delta = \pi/6$, le premier harmonique parasite restant est le rang 5, dont l'amplitude dans la série de Fourier est divisée par 5 par rapport au fondamental et dont le gain (0,05 A·V⁻¹) est bien inférieur à celui du fondamental (0,18 A·V⁻¹) : les ondulations de couple sont fortement réduites. **C'est la valeur de $\delta$ à retenir pour piloter l'onduleur** de la platine.

$$\boxed{\delta = \pi/6 \ : \text{harmoniques de rang multiple de 3 supprimés ; premier parasite restant : rang 5, gain } \approx 0{,}05\ \mathrm{A\cdot V^{-1}}.}$$

### Q40

#### Solution

Si seule la première harmonique est prise en compte, $u(t) \approx \dfrac{4E}{\pi}\cos\delta\,\sin(\omega t)$. Par la fonction de transfert $H$ (gain $G(\omega)$, phase $\Phi(\omega)$) :

$$\boxed{i(t) = \frac{4E\cos\delta}{\pi\,\sqrt{R^2+L^2\omega^2}}\,\sin\left(\omega t - \arctan\frac{L\omega}{R}\right).}$$

Avec $\delta = \pi/6$ ($\cos\delta = \sqrt{3}/2 \simeq 0{,}87$) et $\omega \simeq 158{,}4$ rad/s : amplitude $\dfrac{4 \times 0{,}87}{\pi \times 5{,}63}\,E \approx 0{,}20\,E$ et phase $-\arctan(3{,}96/4) \approx -0{,}78$ rad, soit $i(t) \approx 0{,}20\,E\,\sin(\omega t - 0{,}78)$.

### Q41

#### Solution

Dans le cadre de notre étude, choisir $\delta = \pi/6$ élimine l'harmonique 3 et tous les harmoniques de rang multiple de 3, qui sont les plus gênants : ces harmoniques créent des ondulations de couple moteur, donc des fluctuations de la vitesse de rotation du plateau et des défauts sonores lors de la lecture du disque.

Caractéristique mécanique qui complète cet effet : **l'inertie $J$ du plateau** joue le rôle d'un filtre passe-bas mécanique (effet volant d'inertie) — elle lisse les ondulations de couple résiduelles dues aux harmoniques restants (rang 5 et suivants) et assure une rotation régulière du plateau.

## Bilan

- **Partie I** : la matrice d'inertie est diagonale dès que le solide admet des plans de symétrie perpendiculaires aux axes (les produits d'inertie sont nuls) ; en coordonnées cylindriques, $I_z = \rho\int r^3\,dr\,d\theta\,dz$, et le moment d'inertie est additif sur une partition du solide en solides de révolution autour de l'axe.
- **Partie II** : théorème du moment cinétique scalaire sur l'axe de rotation ; EDL du premier ordre $J\dot\omega + \mu\omega = C$ de constante de temps $\tau = J/\mu$, de solution $\omega_{fin}(1-e^{-t/\tau})$ ; temps de réponse à 5 % : $t_{5\%} = -\ln(0{,}05)\,\tau$ — 15 s en commande nominale, ≈ 4,5 s avec le couple de démarrage renforcé, le cahier des charges (< 8 s) est alors respecté. Pendant la lecture, la spirale d'Archimède ($h \simeq 75\ \mu$m, $R(\theta_p) = R_{ext} - h\theta_p/2\pi$) fait diminuer le couple résistant de la pointe, donc augmenter très légèrement $N_p$ : la variation reste inférieure à 2 %, aucun asservissement n'est nécessaire si le réglage initial est bon.
- **Partie III** : l'onduleur pleine onde délivre des créneaux $\pm E$ d'angle $\delta$ ; la bobine $R,L$ est un filtre passe-bas de pulsation de coupure $\omega_0 = R/L = 160$ rad/s ; la série de Fourier du créneau ne contient que les harmoniques impairs, d'amplitude $\propto \cos(n\delta)/n$ ; le choix $\delta = \pi/6$ annule les harmoniques de rang multiple de 3 et le premier parasite restant (rang 5) est fortement atténué par le filtre électrique, l'inertie du plateau complétant ce filtrage mécaniquement.

Méthodes à retenir : symétries pour annuler les produits d'inertie ; décomposition additive du volume et coordonnées cylindriques ; TMC projeté sur l'axe de rotation ; résolution d'une EDL1 (solution particulière constante + exponentielle) et lecture du $t_{5\%}$ par le logarithme ; série de Fourier d'un signal impair (seuls les $b_n$ sont non nuls) ; forme canonique $H_0/(1+j\omega/\omega_0)$ et tracé de Bode (pente −20 dB/décade, −45° à la coupure) ; un choix judicieux de l'angle de conduction supprime des harmoniques entiers.

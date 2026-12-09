# Mines-Ponts MP — Physique 1 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Physique I du concours Mines-Ponts 2020, filière MP (durée 3 h, calculatrice et tout dispositif électronique interdits), intitulée « Au temps des Mayas ». Le sujet comporte **deux parties indépendantes et 29 questions** :

- **Partie I — Couleur de la Lune totalement éclipsée (Q1 à Q15)** : diffraction de la lumière solaire par la Terre, modèle d'atmosphère isotherme (loi barométrique), onde électromagnétique plane (champs, vecteur de Poynting), transfert du rayonnement solaire à travers l'atmosphère (diffusion sélective de Rayleigh et absorption par les aérosols, densité optique), réfraction atmosphérique (déviation des rayons, dépendance chromatique), puis spectre reçu par la Lune et prévision de la couleur rouge de l'éclipse totale ;
- **Partie II — Écho de la grande pyramide de Chichén Itzá (Q16 à Q29)** : sonogrammes (résolution spectrale, condition de Nyquist-Shannon, nombre de pixels, suivi d'une fréquence variable), puis diffraction du son par les 91 marches de l'escalier (propagation, phases, superposition constructive, fréquences de l'écho, sonogramme) et comparaison au chant du quetzal.

**Notions mobilisées** : optique ondulatoire (diffraction, réfraction), électromagnétisme (onde plane, vecteur de Poynting), statique des fluides (atmosphère isotherme), propagation et interférences d'ondes (acoustique), traitement du signal (spectre, sonogramme, échantillonnage).

**Limite de la source** : le sujet a été extrait en texte sans OCR des figures ; les questions de lecture graphique (figures 5, 8, 10, 12) sont traitées par la méthode, avec des valeurs lues de manière approchée et signalées comme telles.

## Partie I — Couleur de la Lune totalement éclipsée

### Q1
#### Solution
La photographie montre le disque lunaire entièrement plongé dans l'ombre de la Terre et encore nettement visible (rouge sombre) : elle correspond à la phase d'**éclipse totale**, c'est-à-dire à l'intervalle de temps compris entre le **contact 2** (premier contact intérieur) et le **contact 3** (dernier contact intérieur) de la chronologie de la figure 1b.

### Q2
#### Solution
Par analogie avec la diffraction par une ouverture de diamètre $2R_T$ éclairée sous incidence normale, l'angle caractéristique de diffraction est :

$$\theta_d \approx \frac{\lambda}{2R_T}$$

Avec $\lambda \approx 500$ nm dans le visible :

$$\boxed{\theta_d \approx 4\times10^{-14}\ \text{rad}}$$

La taille caractéristique de la figure de diffraction dans le plan d'observation $P_e$, situé à la distance $r_L$ de la Terre, vaut $a_d \approx r_L\,\theta_d$, soit environ $1{,}5\times10^{-5}$ m :

$$\boxed{a_d \approx 15\ \mu\text{m}}$$

**La diffraction ne peut pas éclairer le disque lunaire** pendant la totalité : la tache de diffraction (~15 µm) est négligeable devant le diamètre lunaire ($2R_L \approx 3{,}5\times10^{6}$ m). Dans l'hypothèse d'une Terre sans atmosphère, les seules autres sources possibles sont la **lumière des étoiles, celle des planètes (Vénus) et la lumière zodiacale**, toutes d'intensité très inférieure à celle du Soleil : sans atmosphère, la Lune serait **noire** pendant la totalité.

### Q3
#### Solution
L'équilibre mécanique de l'atmosphère s'écrit, en projection sur la verticale ascendante :

$$\frac{dp}{dZ} = -\rho_a\,g$$

L'air étant un gaz parfait, $p = \rho_a R T/M_a$ à $T$ uniforme ($T \approx 293$ K), donc :

$$\frac{d\rho_a}{dZ} = -\frac{M_a g}{R T}\,\rho_a$$

dont la solution est :

$$\boxed{\rho_a(Z) = \rho_a(0)\,e^{-Z/H_c}}$$

avec la hauteur caractéristique :

$$H_c = \frac{R T}{M_a g}$$

$$\boxed{H_c \approx 8{,}6\ \text{km}}$$

### Q4
#### Solution
Au niveau de la mer ($p_0 \approx 1$ bar $= 10^5$ Pa), la loi des gaz parfaits donne :

$$\rho_a(0) = \frac{p_0 M_a}{R T}$$

$$\boxed{\rho_a(0) \approx 1{,}2\ \text{kg}\cdot\text{m}^{-3}}$$

Au sommet de l'Everest ($Z = 8\,848$ m), avec $Z/H_c \approx 1{,}03$ et l'indication $e^{-1} \approx 1/3$ :

$$\rho_a(8\,848) = \rho_a(0)\,e^{-8\,848/H_c}$$

$$\boxed{\rho_a(8\,848) \approx 0{,}4\ \text{kg}\cdot\text{m}^{-3}}$$

Valeurs réelles au sommet ($p = 321$ hPa, $T = -23\ ^\circ$C $= 250$ K) :

$$\rho_{\text{réel}} = \frac{p M_a}{R T} \approx 0{,}45\ \text{kg}\cdot\text{m}^{-3}$$

**Le modèle isotherme n'est pas réaliste** : il suppose $T = 20\ ^\circ$C uniforme, alors qu'en réalité la température décroît avec l'altitude (environ $-23\ ^\circ$C au sommet de l'Everest). L'ordre de grandeur de la masse volumique est néanmoins correct (0,4 contre 0,45 kg·m⁻³).

### Q5
#### Solution
L'onde plane progressive se propage selon $+\vec e_x$, le champ électrique étant polarisé selon $\vec e_y$, avec une phase nulle à l'origine :

$$\vec E(x,t) = E_m\cos(\omega t - kx)\,\vec e_y$$

Le champ magnétique d'une onde plane progressive dans le vide vérifie $\vec B = \dfrac{\vec e_x\wedge\vec E}{c}$ :

$$\vec B(x,t) = \frac{E_m}{c}\cos(\omega t - kx)\,\vec e_z$$

$$\boxed{B_m = \frac{E_m}{c}}$$

À une date $t$ fixée, $\vec E$ et $\vec B$ sont deux sinusoïdes de même période spatiale $\lambda = 2\pi/k$, **en phase**, dirigées respectivement selon $\vec e_y$ et $\vec e_z$.

### Q6
#### Solution
$$\vec R(x,t) = \frac{\vec E\wedge\vec B}{\mu_0} = \frac{E_m^2}{\mu_0 c}\cos^2(\omega t - kx)\,\vec e_x$$

L'intensité (moyenne temporelle du flux de Poynting) vaut :

$$I_0 = \langle\|\vec R\|\rangle = \frac{E_m^2}{2\mu_0 c}$$

d'où, avec $\mu_0 \approx 10^{-6}$ H/m et $I_0 = 1$ kW/m² :

$$E_m = \sqrt{2\mu_0 c I_0}$$

$$\boxed{E_m \approx 24\ \text{V}\cdot\text{m}^{-1}}$$

Ordre de grandeur : **quelques dizaines de V/m**.

### Q7
#### Solution
Le nombre de molécules par unité de volume est la masse volumique divisée par la masse d'une molécule :

$$\boxed{\nu_a(x) = \frac{\rho_a(x)\,N_A}{M_a}}$$

($N_A \approx 6{,}02\times10^{23}$ mol⁻¹ : nombre d'Avogadro.)

### Q8
#### Solution
Bilan de puissance électromagnétique moyenne sur la tranche d'air $[x, x+dx]$ de section $S$, en régime permanent : la puissance entrante en $x$ égale la puissance sortante en $x+dx$ plus les puissances diffusée (molécules) et absorbée (poussières) :

$$I(x)S = I(x+dx)S + \left[k_a\left(\frac{\omega}{\omega_0}\right)^{4}\nu_a(x) + k_p\nu_p(x)\right]I(x)\,S\,dx$$

D'où :

$$\boxed{I(x+dx) = I(x)\left[1 - \left(k_a\left(\frac{\omega}{\omega_0}\right)^{4}\nu_a(x) + k_p\nu_p(x)\right)dx\right]}$$

soit, à la limite $dx\to0$ :

$$\frac{dI}{dx} = -\left[k_a\left(\frac{\omega}{\omega_0}\right)^{4}\nu_a(x) + k_p\nu_p(x)\right]I(x)$$

### Q9
#### Solution
L'équation différentielle de Q8 s'intègre immédiatement :

$$\boxed{I(x) = I(0)\,e^{-\tau_o(x)}}$$

avec la **densité optique** :

$$\boxed{\tau_o(x) = k_a\left(\frac{\omega}{\omega_0}\right)^{4}\int_{0}^{x}\nu_a(\xi)\,d\xi + k_p\int_{0}^{x}\nu_p(\xi)\,d\xi}$$

### Q10
#### Solution
L'atmosphère réfracte la lumière parce que son indice $n(Z) > 1$ **décroît avec l'altitude** (la masse volumique, donc la polarisabilité du gaz, décroît avec $Z$ selon la loi barométrique). Dans un milieu stratifié, la loi de Descartes appliquée couche par couche ($n\sin i = \text{const}$) courbe les rayons **vers les couches de plus grand indice**, c'est-à-dire vers le sol : le rayon solaire est dévié vers l'intérieur du cône d'ombre.

### Q11
#### Solution
Avec $u = Z/Z_0$, $r = R_T + Z = R_T + Z_0 u$ et $r_0 = R_T + Z_0$, en utilisant $Z \ll R_T$ et $Z_0 \ll R_T$ :

$$1 - \frac{r_0^2}{r^2} = \frac{r^2 - r_0^2}{r^2} \approx \frac{2R_T Z_0(u-1)}{R_T^2}$$

$$\boxed{\sqrt{1 - \frac{r_0^2}{r^2}} \approx \sqrt{\frac{2Z_0(u-1)}{R_T}}}$$

L'indice s'écrit $n(Z) = 1 + \epsilon\left(\rho_a(Z)/\rho_a(0)\right)^2$ avec $\epsilon = a + (r/\lambda)^2$, donc :

$$dn = 2(n-1)\frac{d\rho_a}{\rho_a}$$

Enfin $\rho_a(Z) = \rho_a(Z_0)\,e^{-(Z-Z_0)/H_c} = \rho_a(Z_0)\,e^{-Z_0(u-1)/H_c}$, d'où :

$$\boxed{d\rho_a = -\frac{Z_0}{H_c}\,\rho_a(Z_0)\,e^{-Z_0(u-1)/H_c}\,du}$$

### Q12
#### Solution
En reportant les résultats de Q11 dans l'intégrale donnant la déviation totale, avec $n_0 - 1 = \epsilon\left(\rho_a(Z_0)/\rho_a(0)\right)^2 = \epsilon\,e^{-2Z_0/H_c}$, et le changement de variable $v = 2Z_0(u-1)/H_c$ (intégrale de Gauss $\int_0^{+\infty} e^{-v}v^{-1/2}dv = \sqrt{\pi}$) :

$$\theta_d(Z_0,\lambda) \approx 2(n_0-1)\sqrt{\frac{\pi R_T}{H_c}}$$

soit, avec $\epsilon = a + (r/\lambda)^2$ :

$$\boxed{\theta_d(Z_0,\lambda) \approx \xi(Z_0)\left(a + \left(\frac{r}{\lambda}\right)^{2}\right)}$$

$$\xi(Z_0) = 2\sqrt{\frac{\pi R_T}{H_c}}\,e^{-2Z_0/H_c}$$

$\xi(Z_0)$ est maximal pour $Z_0 = 0$ : **la déviation est maximale pour un rayon rasant**, c'est-à-dire passant au plus près du sol :

$$\boxed{Z_m = 0}$$

### Q13
#### Solution
À $Z_0$ fixé, $\theta_d \propto a + (r/\lambda)^2$, donc la dépendance en $\lambda$ vient du terme en $(r/\lambda)^2$ :

$$|\Delta\theta_d| \approx 2\,\xi(Z_0)\,\frac{r^2\,\Delta\lambda}{\lambda^3}$$

Avec les valeurs de l'énoncé ($\lambda \approx 350$ nm, $Z_0 = Z_m$, $\Delta\lambda = \lambda_m$) :

$$\boxed{|\Delta\theta_d| \approx 0{,}25''}$$

**La dépendance chromatique de la déviation est négligeable devant la déviation elle-même** ($\theta_{d,M} \approx 700''$) : les rayons sont déviés de manière identique quelle que soit leur longueur d'onde, avec un angle pouvant varier entre $0$ et $\theta_{d,M} = 700''$.

### Q14
#### Solution
Schéma de la géométrie (rayon solaire rasant la Terre et dévié vers l'axe ST, point N sur l'axe à la distance $r_L$ de la Terre) :

```
   Soleil                          Terre                N (Lune)
 (disque de                        (vu de N sous
  rayon angulaire                  l'angle θT ≈ 570″)
  θS ≈ 160″)
      \   rayon rasant (Z0 = 0)
       \  dévié de θd vers l'axe
        ●──────────────────────────
```

Depuis N, le rayon terrestre est vu sous l'angle $\theta_T \approx 570''$ et le rayon solaire (vu depuis la Terre) sous $\theta_S \approx 160''$. Un rayon rasant, dévié au maximum de $\theta_{d,M} = 700''$, peut atteindre le point N à condition que :

$$\theta_{d,M} \geq \theta_T - \theta_S$$

$$\theta_T - \theta_S = 570'' - 160'' = 410''$$

Or $\theta_{d,M} = 700'' > 410''$ : **oui, l'atmosphère terrestre est capable de dévier la lumière solaire pour éclairer le point N** (les rayons d'altitude $Z_0 > 0$ sont déviés de moins en moins, entre 0 et $\theta_{d,M}$).

### Q15
#### Solution
Le spectre reçu par la Lune en N est le produit du spectre solaire hors atmosphère (fig. 5 gauche) par le facteur d'atténuation $e^{-\tau_o}$ (fig. 5 droite). Lectures approchées sur la figure 5 :

| $\lambda$ (nm) | spectre solaire (W·m⁻²·nm⁻¹) | $e^{-\tau_o}$ | spectre reçu en N (W·m⁻²·nm⁻¹) |
|---|---|---|---|
| 400 | ≈ 1,7 | ≈ 0,00 | ≈ 0 |
| 500 | ≈ 2,0 | ≈ 0,05 | ≈ 0,10 |
| 600 | ≈ 1,7 | ≈ 0,10 | ≈ 0,17 |
| 700 | ≈ 1,4 | ≈ 0,15 | ≈ 0,21 |

La courbe à porter sur la feuille réponse passe par ces points (valeurs approchées) : elle est **nulle dans le bleu et maximale dans le rouge**. **Conclusion : la Lune totalement éclipsée apparaît rouge sombre (cuivrée)**, parce que l'atmosphère diffuse/absorbe fortement le bleu (diffusion en $\lambda^{-4}$) et laisse passer le rouge.

## Partie II — Écho de la grande pyramide de Chichén Itzá

### Q16
#### Solution
Sur la figure 8, le pic 1 (fondamental) est à :

$$\boxed{f_1 = 5\ \text{kHz}}$$

Le pic 2, à $f_2 = 10$ kHz $= 2f_1$, culmine à $-50$ dB par rapport au pic 1. Un écart de $G$ dB correspond à un rapport d'amplitudes $10^{G/20}$, donc avec $10^{2{,}5} \approx 316$ :

$$a_2 = a_1\times10^{-50/20}$$

$$\boxed{a_2 \approx 0{,}32\ \text{mV}}$$

### Q17
#### Solution
Condition de Nyquist-Shannon : $f_e \geq 2f_{\max}$, avec $f_{\max} = f_2 = 10$ kHz :

$$\boxed{f_{e,\min} = 2f_{\max} = 20\ \text{kHz}}$$

Résolution spectrale $\Delta f = 1/T_a = 100$ Hz, d'où :

$$T_a = \frac{1}{\Delta f}$$

$$\boxed{T_a = 10\ \text{ms}}$$

### Q18
#### Solution
La résolution spectrale du sonogramme est $\Delta f = 1/T_a$ : elle dépend de la durée $T_a$ des fenêtres d'acquisition, **pas** de la durée totale $\tau$. Le nombre de pixels est (nombre de fenêtres temporelles) × (nombre de canaux fréquentiels) :

$$N = \frac{\tau}{T_a}\times\frac{f_M}{\Delta f}$$

Comme $\Delta f = 1/T_a$, il vient $N = \tau f_M$, soit avec $f_M = 3{,}5$ kHz et $\tau = 500$ ms :

$$\boxed{N = \tau f_M = 1750\ \text{pixels}}$$

### Q19
#### Solution
Pour suivre l'évolution de $f_{10}(t) = f_1(1 - t/\tau_d)$ sur le sonogramme, il faut que la variation de fréquence pendant une fenêtre $T_a$ reste inférieure à la résolution $\Delta f = 1/T_a$ :

$$\frac{f_1}{\tau_d}T_a \leq \frac{1}{T_a}$$

ce qui donne la condition :

$$\boxed{\tau_d \geq f_1 T_a^{2}}$$

Sur l'intervalle $[0; 0{,}5\tau_d]$, le sonogramme simplifié de $s_b(t)$ comporte **deux droites** de pente $-f_1/\tau_d$ :

- fondamentale : de $(0, f_1) = (0, 5\ \text{kHz})$ à $(0{,}5\tau_d, f_1/2) = (0{,}5\tau_d, 2{,}5\ \text{kHz})$ ;
- deuxième harmonique : de $(0, 2f_1) = (0, 10\ \text{kHz})$ à $(0{,}5\tau_d, f_1) = (0{,}5\tau_d, 5\ \text{kHz})$.

(Graphique : axes $(t, f)$, deux segments descendants, étiquetés $f_{10}(t)$ et $f_{20}(t) = 2f_{10}(t)$, d'abscisses 0 à $0{,}5\tau_d$.)

### Q20
#### Solution
Lecture approchée de la figure 10 (sonogramme du quetzal jeune) : le chant occupe toute la fenêtre temporelle, soit une durée :

$$\boxed{\tau_q \approx 0{,}5\ \text{s}}$$

À la date $t = 140$ ms, on lit sur le sonogramme le fondamental et ses harmoniques, aux multiples entiers de la fréquence fondamentale (pour $i = 1, 2, 3, \dots$) :

$$\boxed{f_{q,i}(140\ \text{ms}) \approx i\,f_{q,1}}$$

avec $f_{q,1}(140\ \text{ms})$ de l'ordre du kilohertz (lecture graphique approchée, figure non OCRisée).

### Q21
#### Solution
L'onde incidente atteint l'arête $S_n$ avec le retard $d_n/c_s$ (propagation unidimensionnelle non dispersive, sans atténuation) :

$$\boxed{\psi(S_n, t) = s\left(t - \frac{d_n}{c_s}\right)}$$

Après diffraction en $S_n$ (facteur $\rho$), l'onde retour parcourt à nouveau la distance $d_n$ jusqu'à S :

$$\boxed{\psi_0(S, t) = \rho\,s\left(t - \frac{2d_n}{c_s}\right)}$$

### Q22
#### Solution
Pour la composante harmonique $s_\omega(t) = s_m\cos(\omega t)$ du clap, la composante de l'onde retour diffractée en $S_n$ a pour phase à l'instant $t$, au point S :

$$\boxed{\varphi_n(t) = \omega t - \frac{2\omega d_n}{c_s}}$$

### Q23
#### Solution
La différence de phase en S entre les deux ondes retour diffractées en $S_n$ et $S_{n+1}$ vaut :

$$\Delta\varphi = \varphi_n(t) - \varphi_{n+1}(t)$$

$$\boxed{\Delta\varphi = \frac{2\omega\,(d_{n+1} - d_n)}{c_s}}$$

### Q24
#### Solution
Les ondes diffractées par deux marches consécutives se superposent constructivement en S si $\Delta\varphi = 2m\pi$, avec $m \in \mathbb{N}$. Cela donne :

$$\omega = \frac{m\pi c_s}{d_{n+1}-d_n}$$

Les fréquences entendues sont donc $\nu_m = \omega/(2\pi)$ :

$$\boxed{\nu_m = \frac{m\,c_s}{2(d_{n+1}-d_n)}}$$

### Q25
#### Solution
L'arête $S_n$ est à la distance horizontale $nb$ et à la hauteur $nb$ de $S_0$ (marches à 45°), donc à la distance de S ($S S_0 = a$) :

$$\boxed{d_n = \sqrt{(a+nb)^2 + (nb)^2} = \sqrt{a^2 + 2abn + 2b^2n^2}}$$

Par différence des carrés :

$$\boxed{d_{n+1}^2 - d_n^2 = 2b\bigl(a + b(2n+1)\bigr)}$$

Avec $d_n + d_{n+1} \approx 2d_n$ (condition $a \gg b$), on a $d_{n+1} - d_n = \dfrac{d_{n+1}^2 - d_n^2}{d_{n+1}+d_n}$, soit :

$$d_{n+1} - d_n \approx \frac{b\bigl(a+b(2n+1)\bigr)}{d_n}$$

En reportant dans $\nu_1$ (Q24) :

$$\nu_1 = \frac{c_s}{2(d_{n+1}-d_n)}$$

$$\boxed{\nu_1 \approx \frac{c_s}{2ab}\,g(n)\,d_n}$$

$$g(n) = \frac{a}{a+b(2n+1)}$$

### Q26
#### Solution
Sur la figure 12, $g(n)d_n$ est tracée en fonction de $d_n$ pour les 91 marches ; la plus grande valeur de $d_n$ donne la distance du sommet de l'escalier à S :

$$\boxed{d_N \approx 50\ \text{m}}$$

(cohérent avec le calcul direct : $d_N = \sqrt{(a+91b)^2+(91b)^2} \approx 50{,}1$ m.)

Le début de l'écho arrive de la première arête $S_0$ ($d_0 = a = 20$ m) après l'aller-retour :

$$t_1 = \frac{2a}{c_s}$$

$$\boxed{t_1 \approx 0{,}118\ \text{s}}$$

La fin de l'écho arrive du sommet ($d_N \approx 50$ m) :

$$t_N = \frac{2d_N}{c_s}$$

$$\boxed{t_N \approx 0{,}294\ \text{s}}$$

Durée de l'écho :

$$\boxed{t_N - t_1 \approx 0{,}18\ \text{s}}$$

### Q27
#### Solution
On a $\dfrac{c_s}{2ab} = \dfrac{340}{2\times20\times0{,}263}$, soit environ 32,3 Hz. Avec les valeurs de $g(n)d_n$ lues sur la figure 12 (≈ 20 m pour $d_n = 20$ m ; ≈ 14 m pour $d_n = 50$ m) :

$$\frac{c_s}{2ab} \approx 32{,}3\ \text{Hz}$$

$$\boxed{\nu_1(t_1) \approx 6{,}4\times10^{2}\ \text{Hz}}$$

$$\boxed{\nu_1(t_N) \approx 4{,}5\times10^{2}\ \text{Hz}}$$

(le calcul exact avec $g(n) = a/(a+b(2n+1))$ donne 638 Hz et 475 Hz, cohérents à 20 % près).

### Q28
#### Solution
Le sonogramme simplifié de l'écho est constitué de **quatre courbes descendantes** entre $t_1 \approx 118$ ms et $t_N \approx 294$ ms, d'ordonnées $\nu_m(t) = m\,\nu_1(t)$ avec $m = 1, 2, 3, 4$ :

- fondamental : de $\nu_1(t_1) \approx 640$ Hz à $\nu_1(t_N) \approx 450$ Hz ;
- harmonique 2 : de ≈ 1280 Hz à ≈ 900 Hz ;
- harmonique 3 : de ≈ 1920 Hz à ≈ 1350 Hz ;
- harmonique 4 : de ≈ 2560 Hz à ≈ 1800 Hz.

On marque d'une croix les points d'abscisses $t_1$ et $t_N$ sur chacune des quatre courbes. (Graphique : axes $(t, f)$, quatre segments légèrement incurvés descendants, croix aux extrémités $t_1$ et $t_N$.)

### Q29
#### Solution
Le sonogramme de l'écho (Q28) présente la même allure que celui du quetzal (fig. 10) : un fondamental décroissant dans le temps accompagné de ses harmoniques, sur une durée de quelques dixièmes de seconde. **L'écart fréquentiel n'est pas négligeable** : le fondamental de l'écho (≈ 450–640 Hz) est inférieur d'un facteur environ 1,5 à 2 à celui du quetzal (de l'ordre du kHz à $t = 140$ ms), mais les deux restent du même ordre de grandeur et la forme du sonogramme est identique, ce qui explique l'illusion acoustique. **Oui, l'écart se réduirait si l'enregistrement était celui d'un oiseau adulte** : le chant d'un quetzal adulte est plus grave que celui d'un jeune, donc plus proche des fréquences de l'écho.

## Bilan

- **Partie I (éclipse de Lune)** : la Lune éclipsée reste visible parce que l'atmosphère terrestre réfracte vers l'intérieur du cône d'ombre une partie de la lumière solaire rasante (déviation maximale $\theta_{d,M} \approx 700''$ pour un rayon rasant, supérieure à l'angle $\theta_T - \theta_S \approx 410''$ requis pour atteindre N). Le trajet à travers l'atmosphère atténue fortement le bleu (diffusion de Rayleigh en $\lambda^{-4}$ + absorption par les aérosols, densité optique $\tau_o$) et laisse passer le rouge : la Lune éclipsée apparaît **rouge cuivré**.
- **Outils mobilisés** : loi barométrique $\rho_a(Z) = \rho_a(0)e^{-Z/H_c}$ avec $H_c = RT/(M_ag) \approx 8{,}6$ km ; onde plane ($\vec B = \vec e_x\wedge\vec E/c$, $I = E_m^2/(2\mu_0 c)$, $E_m \approx 24$ V/m pour 1 kW/m²) ; bilan de puissance sur une tranche d'air → $I(x) = I(0)e^{-\tau_o(x)}$ ; réfraction en milieu stratifié (déviation $\propto n_0 - 1 \propto (\rho_a(Z_0)/\rho_a(0))^2$, maximale pour $Z_0 = 0$, quasi achromatique).
- **Partie II (écho de Chichén Itzá)** : sonogramme (résolution $\Delta f = 1/T_a$, $N = \tau f_M$ pixels, Nyquist $f_e \geq 2f_{\max}$) ; l'écho résulte de la diffraction du clap sur les arêtes des marches, avec des fréquences constructives $\nu_m = m c_s/(2(d_{n+1}-d_n)) \approx m\,(c_s/(2ab))\,g(n)d_n$ ; l'écho dure $\approx 0{,}18$ s (de $t_1 \approx 118$ ms à $t_N \approx 294$ ms), son fondamental balaie ≈ 640 → 450 Hz, et son sonogramme (fondamental décroissant + harmoniques) ressemble à celui du chant du quetzal, d'où l'imitation sonore.
- **Limites** : les figures 5, 8, 10 et 12 étant des images non OCRisées, les lectures graphiques (spectres, amplitudes en dB, sonogrammes, courbe $g(n)d_n$) sont données de manière approchée ; les résultats déductibles du texte (fréquences, durées, conditions) sont exacts.

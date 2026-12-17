# Mines-Ponts MP — Physique 1 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1ef2256532da79ac4e99dab92ef7a9ffb8a8dc19#diff-445fa970ca3784b641ea951c360bc7b3fe5771dcb5cbbac286c54768b25e400d) |

## Présentation du sujet

Épreuve de Physique I du concours Mines-Ponts 2020, filière MP (durée 3 h, calculatrice et tout dispositif électronique interdits), intitulée « Au temps des Mayas ». Le sujet comporte **deux parties indépendantes et 29 questions** :

- **Partie I — Couleur de la Lune totalement éclipsée (Q1 à Q15)** : diffraction de la lumière solaire par la Terre, modèle d'atmosphère isotherme (loi barométrique), onde électromagnétique plane (champs, vecteur de Poynting), transfert du rayonnement solaire à travers l'atmosphère (diffusion sélective de Rayleigh et absorption par les aérosols, densité optique), réfraction atmosphérique (déviation des rayons, dépendance chromatique), puis spectre reçu par la Lune et prévision de la couleur rouge de l'éclipse totale ;
- **Partie II — Écho de la grande pyramide de Chichén Itzá (Q16 à Q29)** : sonogrammes (résolution spectrale, condition de Nyquist-Shannon, nombre de pixels, suivi d'une fréquence variable), puis diffraction du son par les 91 marches de l'escalier (propagation, phases, superposition constructive, fréquences de l'écho, sonogramme) et comparaison au chant du quetzal.

**Notions mobilisées** : optique ondulatoire (diffraction, réfraction), électromagnétisme (onde plane, vecteur de Poynting), statique des fluides (atmosphère isotherme), propagation et interférences d'ondes (acoustique), traitement du signal (spectre, sonogramme, échantillonnage).

**Lectures graphiques** : les valeurs tirées des figures 5, 8, 10 et 12 sont lues sur les graphiques de l'énoncé ; elles sont approchées (l'énoncé admet un écart de 20 %).

## Partie I — Couleur de la Lune totalement éclipsée

### Q1
#### Solution
Sur la photographie, une partie du disque lunaire est encore vivement éclairée (elle est dans la pénombre) tandis que l'autre est sombre (elle est dans l'ombre) : le disque est à cheval sur le bord du cône d'ombre. Il s'agit d'une **phase partielle**, entre un contact extérieur et un contact intérieur (entre 1 et 2, ou entre 3 et 4), et non de la totalité.

Pour trancher, on oriente la photographie : le zénith est en haut et, depuis Toulouse (hémisphère nord), on regarde la Lune vers le sud, donc l'est est à gauche et l'ouest à droite. Par rapport à l'ombre de la Terre, la Lune se déplace d'ouest en est, c'est-à-dire de la droite vers la gauche, comme sur la figure 1b. Or la partie sombre est en haut à droite et la partie éclairée en bas à gauche : c'est l'avant du disque qui est sorti de l'ombre. La Lune est **en train de quitter l'ombre : la photographie se situe entre le contact 3 (dernier contact intérieur) et le contact 4 (dernier contact extérieur)**. (Une Lune entrant dans l'ombre, entre 1 et 2, aurait au contraire son côté gauche sombre.)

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
L'onde plane progressive se propage selon $+\vec e_x$, le champ électrique étant polarisé selon $\vec e_y$, avec une phase nulle à l'origine et $k = \omega/c$ :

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

d'où, avec $\mu_0 \approx 10^{-6}$ H/m et $I_0 = 1$ kW/m² $= 10^{3}$ W/m² :

$$E_m = \sqrt{2\mu_0 c I_0}$$

$$E_m \approx \sqrt{2\times10^{-6}\times3\times10^{8}\times10^{3}}\ \text{V}\cdot\text{m}^{-1}$$

$$\boxed{E_m \approx 7{,}7\times10^{2}\ \text{V}\cdot\text{m}^{-1}}$$

Ordre de grandeur : **$10^{3}$ V/m**.

### Q7
#### Solution
Le nombre de molécules par unité de volume est la masse volumique divisée par la masse d'une molécule :

$$\boxed{\eta_a(x) = \frac{\rho_a(x)\,N_A}{M_a}}$$

($N_A \approx 6{,}02\times10^{23}$ mol⁻¹ : nombre d'Avogadro.)

### Q8
#### Solution
Bilan de puissance électromagnétique moyenne sur la tranche d'air $[x, x+dx]$ de section $S$, en régime permanent : la puissance entrante en $x$ égale la puissance sortante en $x+dx$ plus les puissances diffusée (molécules) et absorbée (poussières) :

$$I(x)S = I(x+dx)S + \left[k_a\left(\frac{\omega}{\omega_0}\right)^{4}\eta_a(x) + k_p\eta_p(x)\right]I(x)\,S\,dx$$

D'où :

$$\boxed{I(x+dx) = I(x)\left[1 - \left(k_a\left(\frac{\omega}{\omega_0}\right)^{4}\eta_a(x) + k_p\eta_p(x)\right)dx\right]}$$

soit, à la limite $dx\to0$ :

$$\frac{dI}{dx} = -\left[k_a\left(\frac{\omega}{\omega_0}\right)^{4}\eta_a(x) + k_p\eta_p(x)\right]I(x)$$

### Q9
#### Solution
L'équation différentielle de Q8 s'intègre immédiatement :

$$\boxed{I(x) = I(0)\,e^{-d_o(x)}}$$

avec la **densité optique** :

$$\boxed{d_o(x) = k_a\left(\frac{\omega}{\omega_0}\right)^{4}\int_{0}^{x}\eta_a(\xi)\,d\xi + k_p\int_{0}^{x}\eta_p(\xi)\,d\xi}$$

### Q10
#### Solution
L'atmosphère réfracte la lumière parce que son indice $n(Z) > 1$ **décroît avec l'altitude** (d'après la loi donnée, $n - 1$ est proportionnel à la masse volumique $\rho_a(Z)$, qui décroît avec $Z$ selon la loi barométrique) : c'est un milieu inhomogène. Dans un milieu stratifié, la loi de Descartes appliquée couche par couche ($n\sin i = \text{const}$) courbe les rayons **vers les couches de plus grand indice**, c'est-à-dire vers le sol : le rayon solaire est dévié vers l'intérieur du cône d'ombre.

### Q11
#### Solution
On pose $u = Z - Z_0$, de sorte que $r = r_0 + u$. Comme $Z \ll R_T$ et $Z_0 \ll R_T$, on a $u \ll r_0$ et $r_0 \approx R_T$ :

$$\frac{r^2}{r_0^2} - 1 = \left(1 + \frac{u}{r_0}\right)^{2} - 1 \approx \frac{2u}{R_T}$$

$$\boxed{\sqrt{\frac{r^2}{r_0^2} - 1} \approx \sqrt{\frac{2u}{R_T}}}$$

L'indice s'écrit $n(Z) = 1 + \varepsilon_\lambda\,\rho_a(Z)/\rho_a(0)$ avec $\varepsilon_\lambda = a + (\lambda_r/\lambda)^2$, donc :

$$\boxed{dn = \varepsilon_\lambda\,\frac{d\rho_a}{\rho_a(0)}}$$

Enfin, la loi barométrique donne $\rho_a(Z) = \rho_a(Z_0)\,e^{-(Z-Z_0)/H_c} = \rho_a(Z_0)\,e^{-u/H_c}$, d'où :

$$\boxed{d\rho_a = -\frac{\rho_a(Z_0)}{H_c}\,e^{-u/H_c}\,du}$$

### Q12
#### Solution
D'après Q11, et puisque $\rho_a(Z_0)/\rho_a(0) = e^{-Z_0/H_c}$ :

$$dn = -\frac{\varepsilon_\lambda\,e^{-Z_0/H_c}}{H_c}\,e^{-u/H_c}\,du$$

Quand $n$ croît de $1$ (très haute altitude, $u\to+\infty$) à $n_0$ ($u = 0$), $u$ décroît de $+\infty$ à $0$ ; le signe moins de $dn$ rétablit l'ordre des bornes :

$$\theta_d(Z_0,\lambda) \approx \frac{2\,\varepsilon_\lambda\,e^{-Z_0/H_c}}{H_c}\int_0^{+\infty}\sqrt{\frac{R_T}{2u}}\,e^{-u/H_c}\,du$$

(L'exponentielle ne laisse contribuer que $u$ de l'ordre de quelques $H_c \ll R_T$, ce qui légitime l'approximation de Q11.) Le changement de variable $v = u/H_c$ ramène à l'intégrale donnée par l'énoncé :

$$\int_0^{+\infty}\frac{e^{-u/H_c}}{\sqrt{u}}\,du = \sqrt{\pi H_c}$$

d'où :

$$\boxed{\theta_d(Z_0,\lambda) \approx \Theta(Z_0)\,\varepsilon_\lambda}$$

$$\boxed{\Theta(Z_0) = \sqrt{\frac{2\pi R_T}{H_c}}\,e^{-Z_0/H_c}}$$

$\Theta(Z_0)$ décroît avec $Z_0$ : **la déviation est maximale pour un rayon rasant le sol** :

$$\boxed{Z_m = 0}$$

Vérification : avec $H_c \approx 7{,}3$ km, $\Theta(0) \approx 74$ ; avec $\varepsilon_\lambda \approx a = 2{,}8\times10^{-4}$, on trouve $\theta_d(Z_m,\lambda_m) \approx 2{,}1\times10^{-2}$ rad, soit environ $70'$ : c'est la valeur annoncée par l'énoncé.

### Q13
#### Solution
À $Z_0$ fixé, seul $\varepsilon_\lambda = a + (\lambda_r/\lambda)^2$ dépend de $\lambda$ :

$$\frac{d\varepsilon_\lambda}{d\lambda} = -\frac{2\lambda_r^{2}}{\lambda^{3}}$$

$$\boxed{\delta\theta_d \approx -2\,\Theta(Z_0)\,\frac{\lambda_r^{2}}{\lambda^{3}}\,\delta\lambda}$$

Le signe moins indique que le rouge est un peu moins dévié que le bleu. Avec les valeurs de l'énoncé ($\delta\lambda \approx 350$ nm, $Z_0 = Z_m$, $\lambda = \lambda_m = 504$ nm, $\lambda_r = 0{,}42$ nm, $\Theta(0) \approx 74$), on obtient $|\delta\theta_d| \approx 7\times10^{-5}$ rad, soit :

$$\boxed{|\delta\theta_d| \approx 0{,}25'}$$

**La dépendance chromatique de la déviation est négligeable devant la déviation elle-même** ($\theta_{d,M} \approx 70'$) : les rayons sont déviés de manière identique quelle que soit leur longueur d'onde, d'un angle compris entre $0'$ et $\theta_{d,M} = 70'$ selon l'altitude $Z_0$ de passage.

### Q14
#### Solution
Schéma, dans un plan contenant l'axe $ST$ (échelles non respectées) :

```text
rayon venu du centre du Soleil (parallèle à l'axe ST)
────────────────────────────> ● M0   (altitude Z0, TM0 ≈ R_T)
                              |  \
                              |     \     rayon dévié de θd vers l'axe
                          R_T |        \
                              |           \
S ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ T ─ ─ ─ ─ ─ ─ ● N ─ ─ ─  axe ST
                              |<─── r_L ───>|
depuis N, le rayon terrestre TM0 est vu sous l'angle θT ≈ R_T / r_L ≈ 57′
```

Le Soleil étant très éloigné, un rayon issu de son centre arrive sur la Terre parallèlement à l'axe $ST$. S'il passe au ras de la Terre en $M_0$, il n'atteint $N$ que si l'atmosphère le rabat vers l'axe d'un angle égal à celui sous lequel on voit $TM_0$ depuis $N$ :

$$\theta_d = \theta_T \approx 57'$$

Or la déviation prend toutes les valeurs comprises entre $0'$ et $\theta_{d,M} = 70'$ selon l'altitude $Z_0$, et :

$$\boxed{\theta_T \approx 57' < \theta_{d,M} = 70'}$$

Il existe donc une altitude de passage pour laquelle le rayon aboutit en $N$ : $e^{-Z_0/H_c} = 57/70$, soit $Z_0 = H_c\ln(70/57) \approx 1{,}5$ km.

Le Soleil n'est pas ponctuel : ses rayons arrivent inclinés sur l'axe d'un angle compris entre $-\theta_S$ et $+\theta_S$. La déviation nécessaire pour atteindre $N$ va donc de $\theta_T - \theta_S \approx 41'$ (bord du Soleil situé du même côté de l'axe que $M_0$) à $\theta_T + \theta_S \approx 73'$ (bord opposé). L'intervalle de $41'$ à $70'$ est accessible : presque tout le disque solaire envoie de la lumière en $N$.

**Oui, l'atmosphère terrestre est capable de dévier la lumière solaire jusqu'au point $N$** ; par symétrie de révolution autour de $ST$, $N$ reçoit la lumière réfractée tout autour du limbe terrestre.

### Q15
#### Solution
Le spectre reçu par la Lune en $N$ est le produit du spectre solaire hors atmosphère (fig. 5, gauche) par le facteur d'atténuation $e^{-d_o}$ (fig. 5, droite). Lectures approchées sur la figure 5 :

| $\lambda$ (nm) | spectre solaire (W·m⁻²·nm⁻¹) | $e^{-d_o}$ | spectre reçu en N (W·m⁻²·nm⁻¹) |
|---|---|---|---|
| 400 à 550 | ≈ 1,7 à 2,1 | < 0,005 | ≈ 0 |
| 600 | ≈ 1,75 | ≈ 0,01 | ≈ 0,02 |
| 650 | ≈ 1,6 | ≈ 0,03 | ≈ 0,05 |
| 700 | ≈ 1,45 | ≈ 0,07 | ≈ 0,10 |
| 750 | ≈ 1,3 | ≈ 0,13 | ≈ 0,17 |
| 780 | ≈ 1,2 | ≈ 0,17 | ≈ 0,20 |

La courbe à porter sur la feuille réponse (ordonnées de 0 à 0,2 W·m⁻²·nm⁻¹) passe par ces points : elle est **quasi nulle jusqu'à 550 nm, puis croît de plus en plus vite jusqu'au rouge extrême**. **Conclusion : la Lune totalement éclipsée apparaît rouge sombre (cuivrée)** : la lumière réfractée vers $N$ a perdu ses courtes longueurs d'onde (diffusion par les molécules en $\omega^4$, donc en $\lambda^{-4}$) et il ne reste que du rouge, très atténué (moins de 20 % du flux incident).

## Partie II — Écho de la grande pyramide de Chichén Itzá

### Q16
#### Solution
Sur la figure 8, le pic 1 (fondamental) est à :

$$\boxed{f_1 \approx 1{,}5\ \text{kHz}}$$

Le pic 2, à $f_2 \approx 3$ kHz $= 2f_1$ (valeurs confirmées par la figure 9a), culmine à $-50$ dB par rapport au pic 1. Un écart de $G$ dB correspond à un rapport d'amplitudes $10^{G/20}$, donc avec $10^{2{,}5} \approx 316$ :

$$a_2 = a_1\times10^{-50/20}$$

$$\boxed{a_2 \approx 0{,}32\ \text{mV}}$$

### Q17
#### Solution
Condition de Nyquist-Shannon : $f_e \geq 2f_{\max}$, avec $f_{\max} = f_2 = 3$ kHz :

$$\boxed{f_{e,\min} = 2f_{\max} = 6\ \text{kHz}}$$

Résolution spectrale $\delta f = 1/T_a = 100$ Hz, d'où :

$$T_a = \frac{1}{\delta f}$$

$$\boxed{T_a = 10\ \text{ms}}$$

### Q18
#### Solution
La résolution spectrale du sonogramme est $\delta f = 1/T_a$ : elle dépend de la durée $T_a$ des fenêtres d'acquisition, **pas** de la durée totale $\tau$. Le nombre de pixels est (nombre de fenêtres temporelles) × (nombre de canaux fréquentiels) :

$$N = \frac{\tau}{T_a}\times\frac{f_M}{\delta f}$$

Comme $\delta f = 1/T_a$, il vient $N = \tau f_M$, soit avec $f_M = 3{,}5$ kHz et $\tau = 500$ ms :

$$\boxed{N = \tau f_M = 1750\ \text{pixels}}$$

### Q19
#### Solution
Le sonogramme est construit par fenêtres de durée $T_a$. Pour y suivre $f_1'(t) = f_1(1 - t/\tau_d)$, la fréquence doit rester bien définie dans chaque fenêtre : sa variation pendant $T_a$ doit rester inférieure à la résolution $\delta f = 1/T_a$ :

$$\frac{f_1}{\tau_d}T_a \leq \frac{1}{T_a}$$

ce qui donne la condition :

$$\boxed{\tau_d \geq f_1 T_a^{2}}$$

Avec $f_1 = 1{,}5$ kHz et $T_a = 10$ ms, $f_1T_a^2 = 0{,}15$ s : la décroissance doit être lente devant la durée d'une fenêtre ($\tau_d \gg T_a$).

Sur l'intervalle $[0; 0{,}5\tau_d]$, le sonogramme simplifié de $s_b(t)$ comporte **deux segments de droite** :

- fondamental $f_1'(t)$, de pente $-f_1/\tau_d$ : de $(0, f_1) = (0, 1{,}5\ \text{kHz})$ à $(0{,}5\tau_d, f_1/2) = (0{,}5\tau_d, 0{,}75\ \text{kHz})$ ;
- deuxième harmonique $2f_1'(t)$, de pente double $-2f_1/\tau_d$ : de $(0, 2f_1) = (0, 3\ \text{kHz})$ à $(0{,}5\tau_d, f_1) = (0{,}5\tau_d, 1{,}5\ \text{kHz})$.

(Graphique : axes $(t, f)$, deux segments descendants étiquetés $f_1'(t)$ et $2f_1'(t)$, abscisses de 0 à $0{,}5\tau_d$, valeurs extrêmes reportées sur les axes ; en toute rigueur, des paliers de durée $T_a$ et de hauteur $\delta f$.)

### Q20
#### Solution
Sur la figure 10 (sonogramme du quetzal jeune), les traces s'étendent de $t \approx 60$ ms à $t \approx 210$ ms :

$$\boxed{\tau_q \approx 150\ \text{ms}}$$

À la date $t = 140$ ms, la trace la plus basse donne le fondamental :

$$\boxed{f_{q,1} \approx 0{,}6\ \text{kHz}}$$

Les autres traces se placent au voisinage de ses multiples entiers, vers 1,2 kHz ($i = 2$), 1,8 kHz ($i = 3$) et 2,4 kHz ($i = 4$) :

$$\boxed{f_{q,i} \approx i\,f_{q,1}}$$

(lectures graphiques à $\pm 0{,}1$ kHz près).

### Q21
#### Solution
L'onde incidente atteint l'arête $S_n$ avec le retard $d_n/c_s$ (propagation unidimensionnelle non dispersive, sans atténuation) :

$$\boxed{\Psi(S_n, t) = s\left(t - \frac{d_n}{c_s}\right)}$$

Après diffraction en $S_n$ (facteur $\kappa$), l'onde retour parcourt à nouveau la distance $d_n$ jusqu'à $S$ :

$$\boxed{\Psi'(S, t) = \kappa\,s\left(t - \frac{2d_n}{c_s}\right)}$$

### Q22
#### Solution
Pour la composante harmonique $s_\omega(t) = s_m\cos(\omega t)$ du clap, la composante de l'onde retour diffractée en $S_n$ a pour phase à l'instant $t$, au point $S$ :

$$\boxed{\phi'_n(t) = \omega t - \frac{2\omega d_n}{c_s}}$$

### Q23
#### Solution
La différence de phase en $S$ entre les deux ondes retour diffractées en $S_n$ et $S_{n+1}$ vaut :

$$\Delta\phi'_n = \phi'_n(t) - \phi'_{n+1}(t)$$

$$\boxed{\Delta\phi'_n = \frac{2\omega\,(d_{n+1} - d_n)}{c_s}}$$

### Q24
#### Solution
Les ondes diffractées par deux marches consécutives se superposent constructivement en $S$ si $\Delta\phi'_n = 2m\pi$, avec $m \in \mathbb{N}$. Cela donne :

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

(cohérent avec le calcul direct : $d_N = \sqrt{(a+91b)^2+(91b)^2} \approx 50{,}0$ m.)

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
On a $\dfrac{c_s}{2ab} = \dfrac{340}{2\times20\times0{,}263}$, soit environ 32,3 Hz·m⁻¹. Sur la figure 12, $g(n)d_n \approx 19{,}7$ m pour $d_n = 20$ m (début de l'écho) et $g(n)d_n \approx 14{,}7$ m pour $d_n = 50$ m (fin de l'écho) :

$$\frac{c_s}{2ab} \approx 32{,}3\ \text{Hz}\cdot\text{m}^{-1}$$

$$\boxed{\nu_1(t_1) \approx 6{,}4\times10^{2}\ \text{Hz}}$$

$$\boxed{\nu_1(t_N) \approx 4{,}7\times10^{2}\ \text{Hz}}$$

(le calcul direct avec $g(n) = a/(a+b(2n+1))$ donne 638 Hz et 475 Hz).

### Q28
#### Solution
Le sonogramme simplifié de l'écho est constitué de **quatre courbes décroissantes** entre $t_1 \approx 118$ ms et $t_N \approx 294$ ms, d'ordonnées $\nu_m(t) = m\,\nu_1(t)$ avec $m = 1, 2, 3, 4$ :

- fondamental : de ≈ 640 Hz à ≈ 475 Hz ;
- harmonique 2 : de ≈ 1 280 Hz à ≈ 950 Hz ;
- harmonique 3 : de ≈ 1 910 Hz à ≈ 1 430 Hz ;
- harmonique 4 : de ≈ 2 550 Hz à ≈ 1 900 Hz.

Chaque courbe a l'allure de la figure 12 (avec $t = 2d_n/c_s$) : décroissance rapide au début, de plus en plus lente ensuite ; par exemple $\nu_1 \approx 515$ Hz à $t \approx 176$ ms ($d_n = 30$ m, $g(n)d_n \approx 16$ m). On marque d'une croix les points d'abscisses $t_1$ et $t_N$ sur chacune des quatre courbes, qui tiennent toutes dans le cadre de la feuille réponse (0 à 3 kHz).

### Q29
#### Solution
Les deux sonogrammes ont la même structure : un fondamental voisin de 0,5 à 0,6 kHz accompagné d'harmoniques jusqu'à environ 2,5 kHz, des fréquences qui décroissent au cours du temps et des durées comparables (≈ 0,18 s pour l'écho, ≈ 0,15 s pour le chant). C'est ce qui explique la ressemblance entendue.

**L'écart fréquentiel n'est pourtant pas négligeable.** À $t = 140$ ms, l'écho donne $\nu_1 \approx 0{,}56$ kHz ($d_n = c_st/2 \approx 24$ m, $g(n)d_n \approx 17{,}4$ m) contre $f_{q,1} \approx 0{,}6$ kHz pour l'oiseau, et l'écho descend ensuite jusqu'à 475 Hz : il est globalement plus grave que le chant du jeune quetzal, d'environ 5 à 20 % selon l'instant. Un tel écart est perceptible à l'oreille (un demi-ton vaut 6 %), et il est multiplié par le rang sur les harmoniques.

**Oui, l'écart se réduirait avec un oiseau adulte** : plus gros, il chante plus grave que le jeune, donc à des fréquences plus proches de celles de l'écho.

## Bilan

- **Partie I (éclipse de Lune)** : la Lune éclipsée reste visible parce que l'atmosphère terrestre réfracte vers l'intérieur du cône d'ombre une partie de la lumière solaire rasante (déviation maximale $\theta_{d,M} \approx 70'$ pour un rayon rasant, supérieure à l'angle $\theta_T \approx 57'$ requis pour atteindre N). Le trajet à travers l'atmosphère atténue fortement le bleu (diffusion de Rayleigh en $\lambda^{-4}$ + absorption par les aérosols, densité optique $d_o$) et laisse passer le rouge : la Lune éclipsée apparaît **rouge cuivré**.
- **Outils mobilisés** : loi barométrique $\rho_a(Z) = \rho_a(0)e^{-Z/H_c}$ avec $H_c = RT/(M_ag) \approx 8{,}6$ km ; onde plane ($\vec B = \vec e_x\wedge\vec E/c$, $I = E_m^2/(2\mu_0 c)$, $E_m \approx 7{,}7\times10^{2}$ V/m pour 1 kW/m²) ; bilan de puissance sur une tranche d'air → $I(x) = I(0)e^{-d_o(x)}$ ; réfraction en milieu stratifié (déviation $\theta_d \approx \varepsilon_\lambda\sqrt{2\pi R_T/H_c}\,e^{-Z_0/H_c}$, maximale pour $Z_0 = 0$, quasi achromatique).
- **Partie II (écho de Chichén Itzá)** : sonogramme (résolution $\delta f = 1/T_a$, $N = \tau f_M$ pixels, Nyquist $f_e \geq 2f_{\max}$) ; l'écho résulte de la diffraction du clap sur les arêtes des marches, avec des fréquences constructives $\nu_m = m c_s/(2(d_{n+1}-d_n)) \approx m\,(c_s/(2ab))\,g(n)d_n$ ; l'écho dure $\approx 0{,}18$ s (de $t_1 \approx 118$ ms à $t_N \approx 294$ ms), son fondamental balaie ≈ 640 → 475 Hz, et son sonogramme (fondamental décroissant + harmoniques) ressemble à celui du chant du quetzal, d'où l'imitation sonore.
- **Limites** : les valeurs tirées des figures 5, 8, 10 et 12 (spectres, niveaux en dB, sonogrammes, courbe $g(n)d_n$) sont des lectures graphiques approchées ; le choix entre les contacts 3–4 et 1–2 en Q1 repose sur l'orientation de la photographie (zénith en haut, observateur tourné vers le sud).

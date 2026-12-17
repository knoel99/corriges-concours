# Mines-Ponts MP — Physique 1 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1ef2256532da79ac4e99dab92ef7a9ffb8a8dc19#diff-99cb7829480a228aff655e8e52f4f6fab52e7071142a967903720d9de6ad1cf8) |

## Présentation du sujet

Épreuve de Physique I du concours Mines-Ponts 2020, filière MP (durée 3 h, calculatrice et tout dispositif électronique interdits), intitulée « Au temps des Mayas ». Le sujet comporte **deux parties indépendantes et 29 questions** :

- **Partie I — Couleur de la Lune totalement éclipsée (Q1 à Q15)** : on y explique pourquoi la Lune, bien que plongée dans le cône d'ombre de la Terre, reste visible et rouge pendant une éclipse totale. Outils : diffraction par un obstacle, atmosphère isotherme (loi barométrique), onde électromagnétique plane et vecteur de Poynting, atténuation sélective du rayonnement solaire (diffusion de Rayleigh en $\lambda^{-4}$, absorption par aérosols, densité optique), réfraction atmosphérique en milieu stratifié, puis lecture du spectre reçu par la Lune ;
- **Partie II — Écho de la grande pyramide de Chichén Itzá (Q16 à Q29)** : on y montre qu'un clap devant les 91 marches de la pyramide renvoie un écho dont le sonogramme imite le chant du quetzal. Outils : spectre et sonogramme (résolution, Nyquist-Shannon, pixels), puis propagation, diffraction sur les arêtes et interférences constructives d'ondes sonores.

**Difficulté et gestion du temps** : 3 h pour 29 questions, soit environ 6 minutes par question. Les questions rapides et sûres : Q3–Q4 (loi barométrique), Q5–Q6 (onde plane, ordre de grandeur de $E_m$), Q7–Q9 (bilan de puissance), Q16–Q18 (spectre, Nyquist), Q21–Q24 (phases et interférences), Q26–Q27 (lectures sur la figure 12). Les questions plus délicates : Q11–Q13 (réfraction, changement de variable), Q19 (condition de suivi d'une fréquence variable), Q25 (géométrie des marches). Ne pas oublier la conclusion physique de Q15 (couleur rouge) et la comparaison de Q29.

**Lectures graphiques** : les valeurs tirées des figures 5, 8, 10 et 12 sont lues sur les graphiques de l'énoncé ; elles sont approchées (l'énoncé admet un écart de 20 %).

## Partie I — Couleur de la Lune totalement éclipsée

Cette partie enchaîne : la constatation que la Lune éclipsée reste visible (Q1–Q2), un modèle d'atmosphère (Q3–Q4), le rayonnement solaire incident (Q5–Q6), son atténuation en traversant l'atmosphère (Q7–Q9), la réfraction atmosphérique qui dévie les rayons rasants vers l'intérieur du cône d'ombre (Q10–Q14), et enfin le spectre reçu par la Lune, qui explique sa couleur (Q15).

**Rappels de cours.** Loi barométrique : pour un gaz parfait isotherme en équilibre mécanique, $\rho_a(Z) = \rho_a(0)e^{-Z/H_c}$ avec $H_c = RT/(M_ag)$. Onde plane progressive dans le vide : $\vec B = (\vec e_x\wedge\vec E)/c$, $\vec R = \vec E\wedge\vec B/\mu_0$, intensité moyenne $I = E_m^2/(2\mu_0 c)$. Milieu stratifié : un rayon se courbe vers les couches de plus grand indice (Descartes $n\sin i = \text{const}$ couche par couche).

### Q1
> [!INDICATION]
> Sur la photo, le disque lunaire est-il partiellement ou totalement dans l'ombre ? En déduire les deux positions possibles sur la figure 1b, puis trancher en orientant la photo : zénith en haut, observateur tourné vers le sud (est à gauche), Lune allant de droite à gauche comme sur la figure 1b.

#### Solution
Une partie du disque est encore vivement éclairée (pénombre), l'autre est sombre (ombre) : c'est une **phase partielle**, entre 1 et 2 ou entre 3 et 4, et non la totalité. Zénith en haut, vu de Toulouse en regardant vers le sud, l'est est à gauche ; la Lune traverse l'ombre d'ouest en est, donc de droite à gauche (figure 1b). La partie sombre est en haut à droite, la partie éclairée en bas à gauche : l'avant du disque est sorti de l'ombre. La photographie se situe **entre le contact 3 (dernier contact intérieur) et le contact 4 (dernier contact extérieur)** : la Lune quitte l'ombre.

### Q2
> [!INDICATION]
> Modéliser la Terre (sans atmosphère) comme une ouverture — ou un obstacle — de diamètre $2R_T$ diffractant une onde plane ; l'angle caractéristique de diffraction est $\lambda/D$. Prendre $\lambda$ dans le visible (quelques centaines de nm).

> [!INDICATION]
> La taille de la figure de diffraction dans le plan $P_e$ s'obtient en multipliant l'angle de diffraction par la distance $r_L$ ; comparer au diamètre lunaire $2R_L$. Conclure, puis lister les autres sources possibles sans atmosphère (étoiles, planètes, lumière zodiacale) et leur ordre de grandeur.

#### Solution
Angle caractéristique de diffraction :

$$\theta_d \approx \frac{\lambda}{2R_T}$$

Avec $\lambda \approx 500$ nm :

$$\boxed{\theta_d \approx 4\times10^{-14}\ \text{rad}}$$

Taille caractéristique de la figure de diffraction dans le plan $P_e$, à la distance $r_L$ : $a_d \approx r_L\theta_d \approx 1{,}5\times10^{-5}$ m, soit

$$\boxed{a_d \approx 15\ \mu\text{m}}$$

**La diffraction ne peut pas éclairer le disque lunaire** pendant la totalité : la tache de diffraction est négligeable devant $2R_L \approx 3{,}5\times10^{6}$ m. Sans atmosphère, les seules autres sources (lumière des étoiles, des planètes, lumière zodiacale) sont d'intensité négligeable : la Lune serait noire pendant la totalité.

> [!METHODE]
> Ordre de grandeur de diffraction par un objet de taille $D$ : angle $\sim\lambda/D$, extension de la tache à distance $L$ : $\sim\lambda L/D$. Toujours comparer cette extension à la taille de la zone à éclairer.

### Q3
> [!INDICATION]
> Écrire l'équilibre mécanique d'une tranche d'atmosphère (résultante des forces de pression + poids = 0), puis éliminer la pression grâce à la loi des gaz parfaits à $T$ uniforme.

> [!INDICATION]
> Vous devez trouver une équation différentielle du type $d\rho_a/dZ = -\rho_a/H_c$ ; identifier $H_c$ et la calculer avec $T \approx 293$ K.

#### Solution
Équilibre mécanique projeté sur la verticale ascendante : $dp/dZ = -\rho_a g$. Avec $p = \rho_a RT/M_a$ :

$$\frac{d\rho_a}{dZ} = -\frac{M_a g}{RT}\,\rho_a$$

$$\boxed{\rho_a(Z) = \rho_a(0)\,e^{-Z/H_c}}$$

$$H_c = \frac{RT}{M_a g}$$

$$\boxed{H_c \approx 8{,}6\ \text{km}}$$

### Q4
> [!INDICATION]
> Au niveau de la mer, utiliser la loi des gaz parfaits avec $p_0 \approx 1$ bar pour trouver $\rho_a(0)$ ; à l'Everest, appliquer la loi exponentielle de Q3 avec $Z = 8\,848$ m (on donne $e^{-1} \approx 1/3$).

> [!INDICATION]
> Comparer au modèle « réaliste » : calculer la masse volumique réelle au sommet avec $p = 321$ hPa et $T = -23\ ^\circ$C, et discuter l'hypothèse d'isothermie.

#### Solution
Niveau de la mer :

$$\rho_a(0) = \frac{p_0M_a}{RT}$$

$$\boxed{\rho_a(0) \approx 1{,}2\ \text{kg}\cdot\text{m}^{-3}}$$

Sommet de l'Everest ($Z/H_c \approx 1{,}03$, $e^{-1{,}03} \approx 0{,}36$) :

$$\rho_a(8\,848) = \rho_a(0)\,e^{-8\,848/H_c}$$

$$\boxed{\rho_a(8\,848) \approx 0{,}4\ \text{kg}\cdot\text{m}^{-3}}$$

Valeurs réelles : $\rho_{\text{réel}} = pM_a/(RT) \approx 0{,}45\ \text{kg}\cdot\text{m}^{-3}$. **Le modèle isotherme n'est pas réaliste** (température non uniforme en réalité : $-23\ ^\circ$C au sommet), mais l'ordre de grandeur est bon.

> [!PIEGE]
> Ne pas oublier de convertir la température en kelvin dans la loi des gaz parfaits, et la masse molaire en kg/mol.

### Q5
> [!INDICATION]
> Onde plane progressive selon $+\vec e_x$, polarisée selon $\vec e_y$, phase nulle à l'origine : écrire $\vec E$ avec $\cos(\omega t - kx)$, puis $\vec B$ grâce à la relation de structure des ondes planes dans le vide.

#### Solution
$$\vec E(x,t) = E_m\cos(\omega t - kx)\,\vec e_y$$

$$\vec B(x,t) = \frac{\vec e_x\wedge\vec E}{c} = \frac{E_m}{c}\cos(\omega t - kx)\,\vec e_z$$

$$\boxed{B_m = \frac{E_m}{c}}$$

À $t$ fixé, $\vec E$ et $\vec B$ sont deux sinusoïdes de période spatiale $\lambda = 2\pi/k$, **en phase**, selon $\vec e_y$ et $\vec e_z$.

### Q6
> [!INDICATION]
> Vecteur de Poynting $\vec R = \vec E\wedge\vec B/\mu_0$ ; l'intensité est la valeur moyenne de $\|\vec R\|$ (moyenne de $\cos^2$ = 1/2). En déduire $E_m$ pour $I_0 = 1$ kW/m², avec $\mu_0 \approx 10^{-6}$ H/m.

#### Solution
$$\vec R(x,t) = \frac{E_m^2}{\mu_0 c}\cos^2(\omega t - kx)\,\vec e_x$$

$$I_0 = \langle\|\vec R\|\rangle = \frac{E_m^2}{2\mu_0 c}$$

$$E_m = \sqrt{2\mu_0 c I_0}$$

$$\boxed{E_m \approx 7{,}7\times10^{2}\ \text{V/m}}$$

(ordre de grandeur : $10^{3}$ V/m ; ne pas oublier $I_0 = 10^{3}$ W/m² sous la racine, qui vaut $\sqrt{6\times10^{5}}$).

### Q7
> [!INDICATION]
> Le nombre de molécules par unité de volume s'obtient à partir de la masse volumique et de la masse d'une molécule ; faire intervenir le nombre d'Avogadro et la masse molaire.

#### Solution
$$\boxed{\eta_a(x) = \frac{\rho_a(x)\,N_A}{M_a}}$$

### Q8
> [!INDICATION]
> Bilan de puissance moyenne sur la tranche $[x, x+dx]$ de section $S$ : puissance entrante = puissance sortante + puissance diffusée par les molécules (produit de $P_a$ par $\eta_a S dx$) + puissance absorbée par les poussières (produit de $P_p$ par $\eta_p S dx$).

#### Solution
$$I(x)S = I(x+dx)S + \left[k_a\left(\frac{\omega}{\omega_0}\right)^{4}\eta_a(x) + k_p\eta_p(x)\right]I(x)\,S\,dx$$

$$\boxed{I(x+dx) = I(x)\left[1 - \left(k_a\left(\frac{\omega}{\omega_0}\right)^{4}\eta_a(x) + k_p\eta_p(x)\right)dx\right]}$$

soit $\dfrac{dI}{dx} = -\left[k_a\left(\dfrac{\omega}{\omega_0}\right)^{4}\eta_a(x) + k_p\eta_p(x)\right]I(x)$.

> [!METHODE]
> Bilan de puissance sur une tranche : toujours écrire « ce qui entre = ce qui sort + ce qui est perdu », avec les puissances par unité de volume multipliées par le volume $S\,dx$.

### Q9
> [!INDICATION]
> Intégrer l'équation différentielle de Q8 (équation à coefficients variables, séparation des variables) ; faire apparaître les deux intégrales de $\eta_a$ et $\eta_p$ dans l'exposant, c'est la densité optique $d_o$.

#### Solution
$$\boxed{I(x) = I(0)\,e^{-d_o(x)}}$$

$$\boxed{d_o(x) = k_a\left(\frac{\omega}{\omega_0}\right)^{4}\int_{0}^{x}\eta_a(\xi)\,d\xi + k_p\int_{0}^{x}\eta_p(\xi)\,d\xi}$$

### Q10
> [!INDICATION]
> Pourquoi $n > 1$ dans l'air, et pourquoi $n$ varie-t-il avec l'altitude ? Penser au gradient de masse volumique (loi barométrique) et à la loi de Descartes en milieu stratifié.

#### Solution
L'indice de l'air vaut $n(Z) = 1 + \varepsilon_\lambda\,\rho_a(Z)/\rho_a(0) > 1$ et **décroît avec $Z$** puisque $\rho_a$ décroît. Dans un milieu stratifié, les rayons se courbent vers les couches de plus grand indice (vers le sol) : c'est la réfraction atmosphérique.

### Q11
> [!INDICATION]
> Poser $u = Z - Z_0$, écrire $r = r_0 + u$ et développer $r^2/r_0^2 - 1$ à l'ordre 1 en $u/r_0$, avec $r_0 \approx R_T$.

> [!INDICATION]
> Pour $dn$ : différentier $n - 1 = \varepsilon_\lambda\,\rho_a/\rho_a(0)$ ; puis différentier $\rho_a(Z) = \rho_a(Z_0)e^{-u/H_c}$.

#### Solution
Avec $u = Z - Z_0$, $r = r_0 + u$, $u \ll r_0$ et $r_0 \approx R_T$ :

$$\boxed{\sqrt{\frac{r^2}{r_0^2} - 1} \approx \sqrt{\frac{2u}{R_T}}}$$

Comme $n = 1 + \varepsilon_\lambda\,\rho_a/\rho_a(0)$ avec $\varepsilon_\lambda = a + (\lambda_r/\lambda)^2$ :

$$\boxed{dn = \varepsilon_\lambda\,\frac{d\rho_a}{\rho_a(0)}}$$

Et $\rho_a(Z) = \rho_a(Z_0)\,e^{-u/H_c}$ donne :

$$\boxed{d\rho_a = -\frac{\rho_a(Z_0)}{H_c}\,e^{-u/H_c}\,du}$$

### Q12
> [!INDICATION]
> Reporter Q11 dans l'intégrale de déviation ; les bornes en $n$ ($1$ à $n_0$) deviennent $u = +\infty$ à $u = 0$, et le changement de variable $v = u/H_c$ fait apparaître l'intégrale de Gauss $\int_0^{+\infty}e^{-v}v^{-1/2}dv = \sqrt{\pi}$.

> [!INDICATION]
> Vérifier que le préfacteur ne dépend de $Z_0$ que par $e^{-Z_0/H_c}$ (via $\rho_a(Z_0)/\rho_a(0)$) ; en déduire la valeur de $Z_0$ qui maximise la déviation.

#### Solution
Avec $dn = -(\varepsilon_\lambda/H_c)\,e^{-Z_0/H_c}\,e^{-u/H_c}\,du$ (Q11) :

$$\theta_d(Z_0,\lambda) \approx \frac{2\,\varepsilon_\lambda\,e^{-Z_0/H_c}}{H_c}\int_0^{+\infty}\sqrt{\frac{R_T}{2u}}\,e^{-u/H_c}\,du$$

$$\int_0^{+\infty}\frac{e^{-u/H_c}}{\sqrt{u}}\,du = \sqrt{\pi H_c}$$

$$\boxed{\theta_d(Z_0,\lambda) \approx \Theta(Z_0)\,\varepsilon_\lambda}$$

$$\boxed{\Theta(Z_0) = \sqrt{\frac{2\pi R_T}{H_c}}\,e^{-Z_0/H_c}}$$

Vérification : $\Theta(0) \approx 74$ pour $H_c \approx 7{,}3$ km et $\varepsilon_\lambda \approx 2{,}8\times10^{-4}$, soit $\theta_d \approx 2{,}1\times10^{-2}$ rad, environ $70'$ comme annoncé par l'énoncé.

$\Theta$ est maximale pour $\boxed{Z_m = 0}$ : la déviation est maximale pour un **rayon rasant**.

### Q13
> [!INDICATION]
> Dériver $\varepsilon_\lambda = a + (\lambda_r/\lambda)^2$ par rapport à $\lambda$ ; l'écart entre deux longueurs d'onde $\lambda$ et $\lambda + \delta\lambda$ au même $Z_0$ s'en déduit.

#### Solution
$$\boxed{\delta\theta_d \approx -2\,\Theta(Z_0)\,\frac{\lambda_r^{2}}{\lambda^{3}}\,\delta\lambda}$$

Numériquement (énoncé : $\delta\lambda \approx 350$ nm, $Z_0 = Z_m$, $\lambda = \lambda_m = 504$ nm, $\lambda_r = 0{,}42$ nm), $|\delta\theta_d| \approx 7\times10^{-5}$ rad :

$$\boxed{|\delta\theta_d| \approx 0{,}25'}$$

La déviation est **quasi achromatique** : les rayons sont déviés identiquement, d'un angle entre $0'$ et $\theta_{d,M} = 70'$ (écart négligeable devant $\theta_{d,M}$).

### Q14
> [!INDICATION]
> Schéma : rayon solaire rasant la Terre (déviation comprise entre $0'$ et $\theta_{d,M} = 70'$ selon $Z_0$) et point N sur l'axe. Depuis N, sous quel angle voit-on le rayon terrestre ($\theta_T$) ? Le Soleil vu depuis la Terre a un rayon angulaire $\theta_S$ : un rayon issu du limbe solaire côté axe a déjà un angle $\theta_S$ vers l'axe.

> [!INDICATION]
> Un rayon venu du centre du Soleil (parallèle à l'axe) atteint N s'il est dévié de $\theta_T$ : comparer $\theta_T \approx 57'$ à $\theta_{d,M} = 70'$, puis discuter l'effet de $\theta_S \approx 16'$.

#### Solution
```
   Soleil                          Terre                N (Lune)
 (disque de                        (vu de N sous
  rayon angulaire                  l'angle θT ≈ 57′)
  θS ≈ 16′)
      \   rayon rasant (Z0 = 0)
       \  dévié de θd vers l'axe
        ●──────────────────────────
```

(Sur ce schéma, N est sur l'axe $ST$ à la distance $r_L$ derrière la Terre, et le rayon terrestre est vu de N sous l'angle $\theta_T \approx R_T/r_L$.) Un rayon venu du centre du Soleil arrive parallèlement à l'axe ; il atteint N s'il est dévié de $\theta_T \approx 57'$, valeur accessible puisque la déviation couvre de $0'$ à $\theta_{d,M} = 70'$ :

$$\boxed{\theta_T \approx 57' < \theta_{d,M} = 70'}$$

Avec la taille angulaire du Soleil, la déviation nécessaire va de $\theta_T - \theta_S \approx 41'$ à $\theta_T + \theta_S \approx 73'$ : presque tout le disque solaire éclaire N. Donc **oui, l'atmosphère terrestre peut dévier la lumière solaire jusqu'au point N**.

> [!METHODE]
> Pour un rayon rasant dévié d'un angle $\theta_d$, le critère d'éclairement d'un point de l'axe situé à la distance $r_L$ s'obtient en écrivant la hauteur du rayon au niveau de N : $h = R_T - \theta_d r_L$ (à un terme $\theta_S$ près dû à la taille angulaire du Soleil) ; N est atteint par le rayon tel que $h = 0$, soit $\theta_d = R_T/r_L = \theta_T$, ce qui exige $\theta_{d,M} \geq \theta_T$.

### Q15
> [!INDICATION]
> Le spectre reçu en N est le produit du spectre solaire (fig. 5 gauche) par le facteur d'atténuation $e^{-d_o}$ (fig. 5 droite) : lire quelques points (surtout entre 600 et 780 nm) et les multiplier.

> [!INDICATION]
> Où se situe le maximum du spectre reçu ? Quelle couleur correspond à un spectre nul dans le bleu et maximal dans le rouge ?

#### Solution
Lectures approchées sur la figure 5 :

| $\lambda$ (nm) | spectre solaire (W·m⁻²·nm⁻¹) | $e^{-d_o}$ | spectre reçu en N (W·m⁻²·nm⁻¹) |
|---|---|---|---|
| 400 à 550 | ≈ 1,7 à 2,1 | < 0,005 | ≈ 0 |
| 600 | ≈ 1,75 | ≈ 0,01 | ≈ 0,02 |
| 650 | ≈ 1,6 | ≈ 0,03 | ≈ 0,05 |
| 700 | ≈ 1,45 | ≈ 0,07 | ≈ 0,10 |
| 750 | ≈ 1,3 | ≈ 0,13 | ≈ 0,17 |
| 780 | ≈ 1,2 | ≈ 0,17 | ≈ 0,20 |

La courbe (ordonnées de 0 à 0,2 sur la feuille réponse) est quasi nulle jusqu'à 550 nm, puis croît de plus en plus vite vers le rouge.

**Conclusion : la Lune totalement éclipsée apparaît rouge sombre (cuivrée)**, le bleu étant fortement diffusé/absorbé ($\lambda^{-4}$) et le rouge transmis.

> [!PIEGE]
> Ne pas confondre spectre solaire et spectre reçu : il faut multiplier point par point, pas lire directement le graphe de droite.

#### Compléments de cours — Partie I (atmosphère, rayonnement, réfraction)

**Loi barométrique.** Atmosphère isotherme à $T$ : $\rho_a(Z) = \rho_a(0)e^{-Z/H_c}$, $H_c = RT/(M_ag) \approx 8{,}6$ km à 20 °C (valeur « réaliste » utilisée ensuite : $H_c \approx 7{,}3$ km, l'atmosphère réelle n'étant pas isotherme). Pression : $p(Z) = p(0)e^{-Z/H_c}$.

**Onde électromagnétique plane.** $\vec E = E_m\cos(\omega t - kx)\vec e_y$, $\vec B = (E_m/c)\cos(\omega t - kx)\vec e_z$, $\vec R = \vec E\wedge\vec B/\mu_0$ selon $\vec e_x$, $I = E_m^2/(2\mu_0 c)$ ; pour $I = 1$ kW/m², $E_m \approx 7{,}7\times10^{2}$ V/m.

**Atténuation et densité optique.** Diffusion sélective (Rayleigh) : puissance diffusée par molécule $\propto (\omega/\omega_0)^4$ ; absorption non sélective par les aérosols. Bilan sur une tranche : $dI/dx = -(\dots)I$, d'où $I(x) = I(0)e^{-d_o(x)}$, $d_o$ = somme des contributions intégrées de $\eta_a$ et $\eta_p$ (Q8–Q9).

**Réfraction atmosphérique.** En milieu stratifié, le rayon se courbe vers les $n$ croissants. Pour une atmosphère exponentielle, la déviation totale d'un rayon de périgée $Z_0$ vaut $\theta_d \approx \Theta(Z_0)\,\varepsilon_\lambda$ avec $\Theta(Z_0) = \sqrt{2\pi R_T/H_c}\,e^{-Z_0/H_c}$ : maximale pour le rayon rasant ($Z_m = 0$), quasi indépendante de la longueur d'onde (Q12–Q13). C'est elle qui amène la lumière solaire jusqu'à la Lune dans le cône d'ombre (Q14), et la sélectivité spectrale de l'atténuation qui colore la Lune en rouge (Q15).

## Partie II — Écho de la grande pyramide de Chichén Itzá

Cette partie commence par des outils de traitement du signal appliqués au son (Q16–Q20) : spectre d'un son sifflé, fréquences et amplitudes en dB, condition de Nyquist-Shannon, résolution spectrale et nombre de pixels d'un sonogramme, suivi d'une fréquence variable, lecture du sonogramme d'un quetzal. Elle applique ensuite ces outils à la diffraction du clap par les 91 marches de l'escalier (Q21–Q29).

**Rappels de cours.** Décibel : un écart de $G$ dB entre deux amplitudes correspond à un rapport $10^{G/20}$. Nyquist-Shannon : $f_e \geq 2f_{\max}$. Résolution spectrale d'une fenêtre de durée $T_a$ : $\delta f = 1/T_a$. Sonogramme : diagramme $(t, f)$, chaque composante harmonique étant un point $(t, f)$. Propagation d'une onde 1D non dispersive : $s(t - x/c_s)$. Interférences constructives : différence de phase $2m\pi$. Géométrie : arêtes $S_n$ d'un escalier à 45° (hauteur = profondeur = $b$).

### Q16
> [!INDICATION]
> Lire la fréquence du pic 1 sur l'axe des abscisses de la figure 8 ; le pic 2 est-il à la fréquence double ?

> [!INDICATION]
> Le pic 2 culmine à $-50$ dB par rapport au pic 1 : convertir un écart en dB en rapport d'amplitudes ($10^{G/20}$), avec $10^{0{,}5} \approx 3{,}16$.

#### Solution
$$\boxed{f_1 \approx 1{,}5\ \text{kHz}}$$

Le pic 2 est à $f_2 \approx 3$ kHz $= 2f_1$ (valeurs confirmées par la figure 9a), environ 50 dB sous le pic 1 :

$$a_2 = a_1\times10^{-50/20}$$

$$\boxed{a_2 \approx 0{,}32\ \text{mV}}$$

### Q17
> [!INDICATION]
> La fréquence maximale du signal est celle du pic 2 ; appliquer le théorème de Nyquist-Shannon. La résolution spectrale est l'inverse de la durée d'acquisition : $T_a = 1/\delta f$.

#### Solution
Avec $f_{\max} = f_2 = 3$ kHz :

$$\boxed{f_{e,\min} = 2f_{\max} = 6\ \text{kHz}}$$

$$T_a = \frac{1}{\delta f}$$

$$\boxed{T_a = 10\ \text{ms}}$$

### Q18
> [!INDICATION]
> La résolution du sonogramme dépend-elle de la durée de chaque fenêtre $T_a$ ou de la durée totale $\tau$ ? Compter les fenêtres temporelles et les canaux fréquentiels, puis multiplier.

#### Solution
$\delta f = 1/T_a$ dépend de $T_a$ (pas de $\tau$). Nombre de pixels :

$$N = \frac{\tau}{T_a}\times\frac{f_M}{\delta f}$$

Comme $\delta f = 1/T_a$, on obtient $N = \tau f_M$ :

$$\boxed{N = \tau f_M = 1750\ \text{pixels}}$$

> [!PIEGE]
> Le nombre de pixels ne dépend pas de $T_a$ : augmenter $T_a$ améliore la résolution mais réduit le nombre de fenêtres, le produit reste $\tau f_M$.

### Q19
> [!INDICATION]
> Pour suivre la fréquence, sa variation pendant une fenêtre $T_a$ doit rester inférieure à la résolution $\delta f = 1/T_a$ : écrire $|df_1'/dt|\,T_a \leq 1/T_a$ avec $f_1'(t) = f_1(1-t/\tau_d)$.

> [!INDICATION]
> Tracer les deux composantes $f_1'(t)$ et $2f_1'(t)$ entre 0 et $0{,}5\tau_d$ : deux segments de droite, préciser origines et extrémités.

#### Solution
Condition : $\dfrac{f_1}{\tau_d}T_a \leq \dfrac{1}{T_a}$, soit

$$\boxed{\tau_d \geq f_1 T_a^2}$$

Sonogramme sur $[0; 0{,}5\tau_d]$ : deux segments de droite, le fondamental (pente $-f_1/\tau_d$) de $(0, 1{,}5\ \text{kHz})$ à $(0{,}5\tau_d, 0{,}75\ \text{kHz})$ et la deuxième harmonique (pente double $-2f_1/\tau_d$) de $(0, 3\ \text{kHz})$ à $(0{,}5\tau_d, 1{,}5\ \text{kHz})$. Avec $f_1 = 1{,}5$ kHz et $T_a = 10$ ms, la condition s'écrit $\tau_d \geq 0{,}15$ s, soit $\tau_d \gg T_a$.

### Q20
> [!INDICATION]
> Sur la figure 10, la durée du chant est l'étendue temporelle des traits ; à $t = 140$ ms, lire les ordonnées des différentes courbes : sont-elles aux multiples entiers d'une fréquence fondamentale ?

#### Solution
Lecture approchée de la figure 10 :

Les traces s'étendent de $t \approx 60$ ms à $t \approx 210$ ms :

$$\boxed{\tau_q \approx 150\ \text{ms}}$$

Pour $i = 1, 2, 3, \dots$, à la date $t = 140$ ms :

$$\boxed{f_{q,i}(140\ \text{ms}) \approx i\,f_{q,1}}$$

avec $f_{q,1} \approx 0{,}6$ kHz (trace la plus basse), puis des traces vers 1,2 kHz, 1,8 kHz et 2,4 kHz (lectures à $\pm 0{,}1$ kHz près).

### Q21
> [!INDICATION]
> Propagation 1D non dispersive : le signal émis en S à l'instant $t - d_n/c_s$ arrive en $S_n$ à l'instant $t$. L'onde retour subit le même retard sur le trajet retour, et le facteur $\kappa$ en $S_n$.

#### Solution
$$\boxed{\Psi(S_n, t) = s\left(t - \frac{d_n}{c_s}\right)}$$

$$\boxed{\Psi'(S, t) = \kappa\,s\left(t - \frac{2d_n}{c_s}\right)}$$

### Q22
> [!INDICATION]
> Appliquer Q21 à la composante harmonique $s_\omega(t) = s_m\cos(\omega t)$ : la phase de l'onde retour en S est $\omega$ fois le retard total $2d_n/c_s$.

#### Solution
$$\boxed{\phi'_n(t) = \omega t - \frac{2\omega d_n}{c_s}}$$

### Q23
> [!INDICATION]
> Soustraire les phases de Q22 pour $n$ et $n+1$ : seuls les termes en $d_n$ restent.

#### Solution
$$\Delta\phi'_n = \phi'_n(t) - \phi'_{n+1}(t)$$

$$\boxed{\Delta\phi'_n = \frac{2\omega(d_{n+1}-d_n)}{c_s}}$$

### Q24
> [!INDICATION]
> Superposition constructive en S : $\Delta\phi'_n = 2m\pi$ avec $m \in \mathbb{N}$ ; en déduire la pulsation puis la fréquence $\nu_m = \omega/(2\pi)$.

#### Solution
$$\omega = \frac{m\pi c_s}{d_{n+1}-d_n}$$

$$\boxed{\nu_m = \frac{m\,c_s}{2(d_{n+1}-d_n)}}$$

### Q25
> [!INDICATION]
> Géométrie : l'arête $S_n$ est à $(nb, nb)$ de $S_0$ (escalier à 45°), et $SS_0 = a$ horizontalement ; écrire $d_n^2$ par Pythagore, puis $d_{n+1}^2 - d_n^2$.

> [!INDICATION]
> Factoriser $d_{n+1}^2 - d_n^2 = (d_{n+1}-d_n)(d_{n+1}+d_n)$ et utiliser $d_n + d_{n+1} \approx 2d_n$ pour exprimer $d_{n+1}-d_n$, puis reporter dans $\nu_1$ de Q24 pour faire apparaître $g(n)d_n$.

#### Solution
$$\boxed{d_n = \sqrt{a^2+2abn+2b^2n^2}}$$

$$\boxed{d_{n+1}^2 - d_n^2 = 2b\bigl(a+b(2n+1)\bigr)}$$

$$d_{n+1}-d_n \approx \frac{b\bigl(a+b(2n+1)\bigr)}{d_n}$$

$$\nu_1 = \frac{c_s}{2(d_{n+1}-d_n)}$$

$$\boxed{\nu_1 \approx \frac{c_s}{2ab}\,g(n)\,d_n}$$

$$g(n) = \frac{a}{a+b(2n+1)}$$

> [!METHODE]
> Pour une différence de distances $d_{n+1}-d_n$ petite devant $d_n$, penser à la différence des carrés : $d_{n+1}^2-d_n^2 \approx 2d_n(d_{n+1}-d_n)$.

### Q26
> [!INDICATION]
> Sur la figure 12, $g(n)d_n$ est tracé en fonction de $d_n$ pour les 91 marches : la distance au sommet $d_N$ est la plus grande abscisse (≈ 50 m). Les dates d'arrivée sont les aller-retour : $t = 2d/c_s$, la première arête étant $S_0$ à $d_0 = a = 20$ m.

#### Solution
$$\boxed{d_N \approx 50\ \text{m}}$$

$$t_1 = \frac{2a}{c_s}$$

$$\boxed{t_1 \approx 0{,}118\ \text{s}}$$

$$t_N = \frac{2d_N}{c_s}$$

$$\boxed{t_N \approx 0{,}294\ \text{s}}$$

$$\boxed{\text{durée de l'écho} \approx t_N - t_1 \approx 0{,}18\ \text{s}}$$

### Q27
> [!INDICATION]
> $\nu_1(t) = \dfrac{c_s}{2ab}g(n)d_n$ avec $t = 2d_n/c_s$ : calculer $\dfrac{c_s}{2ab}$ (≈ 32 Hz·m⁻¹), puis lire $g(n)d_n$ sur la figure 12 aux abscisses $d_0 = 20$ m (≈ 19,7 m) et $d_N = 50$ m (≈ 14,7 m).

#### Solution
$$\frac{c_s}{2ab} \approx 32{,}3\ \text{Hz}\cdot\text{m}^{-1}$$

$$\boxed{\nu_1(t_1) \approx 6{,}4\times10^{2}\ \text{Hz}}$$

$$\boxed{\nu_1(t_N) \approx 4{,}7\times10^{2}\ \text{Hz}}$$

### Q28
> [!INDICATION]
> Le sonogramme comporte le fondamental et les trois harmoniques suivantes : $\nu_m(t) = m\,\nu_1(t)$, $m = 1..4$, entre $t_1$ et $t_N$ ; marquer les croix aux abscisses $t_1$ et $t_N$.

#### Solution
Quatre courbes descendantes entre $t_1 \approx 118$ ms et $t_N \approx 294$ ms : fondamentale ≈ 640 → 475 Hz ; harmoniques ≈ 1280 → 950 Hz, 1910 → 1430 Hz, 2550 → 1900 Hz (allure de la figure 12 : décroissance rapide puis lente) ; croix aux extrémités $t_1$, $t_N$.

### Q29
> [!INDICATION]
> Comparer la forme des deux sonogrammes (fig. 10 et Q28) : fondamental décroissant + harmoniques ? Comparer les fréquences : même ordre de grandeur ?

> [!INDICATION]
> Le chant d'un quetzal adulte est plus grave que celui d'un jeune : l'écart fréquentiel diminuerait-il avec un adulte ?

#### Solution
Même allure (fondamental décroissant accompagné d'harmoniques) : l'écho imite bien le chant. **L'écart fréquentiel n'est pas négligeable** (à $t = 140$ ms, écho à ≈ 0,56 kHz contre ≈ 0,6 kHz pour l'oiseau, puis écho jusqu'à 475 Hz : 5 à 20 % plus grave, écart audible), mais les ordres de grandeur et les durées (≈ 0,18 s et ≈ 0,15 s) sont les mêmes. **Oui, l'écart se réduirait avec un oiseau adulte**, dont le chant est plus grave.

#### Compléments de cours — Partie II (signal et ondes sonores)

**Spectre et décibels.** Un pic à $G$ dB au-dessus d'un autre a une amplitude multipliée par $10^{G/20}$ (amplitude, pas puissance). Nyquist-Shannon : $f_e \geq 2f_{\max}$. Résolution spectrale d'une acquisition de durée $T_a$ : $\delta f = 1/T_a$. Sonogramme : $N = \tau f_M$ pixels, indépendant de $T_a$ (Q18).

**Suivi d'une fréquence variable.** Une composante de fréquence $f(t)$ est bien résolue si $|df/dt|\,T_a \leq \delta f = 1/T_a$ (Q19 : $\tau_d \geq f_1 T_a^2$).

**Interférences d'ondes diffractées.** Propagation 1D : retard $d/c_s$ par trajet. Onde retour diffractée en $S_n$ : phase en S $\phi'_n(t) = \omega t - 2\omega d_n/c_s$ (Q21–Q22). Superposition constructive de deux marches consécutives : $\Delta\phi'_n = 2m\pi$ d'où $\nu_m = m c_s/(2(d_{n+1}-d_n))$ (Q23–Q24). Pour un escalier à 45° ($a \gg b$) : $\nu_1 \approx (c_s/(2ab))\,g(n)d_n$ avec $g(n) = a/(a+b(2n+1))$ (Q25), ce qui donne un fondamental décroissant de ≈ 640 Hz à ≈ 475 Hz pendant ≈ 0,18 s (Q26–Q28) — la signature du « chant » du quetzal (Q29).

## Bilan

**Méthodes à retenir** :

- Ordre de grandeur de diffraction : angle $\sim\lambda/D$, tache $\sim\lambda L/D$ à distance $L$ (Q2) ; loi barométrique $\rho_a = \rho_a(0)e^{-Z/H_c}$, $H_c = RT/(M_ag)$ (Q3–Q4) ; onde plane : $\vec B = \vec e_x\wedge\vec E/c$, $I = E_m^2/(2\mu_0 c)$ (Q5–Q6) ; bilan de puissance sur une tranche → $I = I(0)e^{-d_o}$ (Q8–Q9) ; réfraction en milieu stratifié, déviation maximale pour le rayon rasant, quasi achromatique (Q10–Q13) ; critère d'éclairement d'un point de l'axe par un rayon rasant dévié (Q14).
- Traitement du signal : dB ($10^{G/20}$), Nyquist $f_e \geq 2f_{\max}$, résolution $\delta f = 1/T_a$, sonogramme à $\tau f_M$ pixels, condition de suivi $\tau_d \geq f_1T_a^2$ (Q16–Q19).
- Interférences : phase d'une onde retour $\omega t - 2\omega d/c_s$, fréquences constructives $\nu_m = mc_s/(2(d_{n+1}-d_n))$, géométrie de l'escalier à 45° et différence des carrés (Q21–Q25).

**Pré-requis à revoir** : loi des gaz parfaits et équilibre d'un fluide, structure de l'onde électromagnétique plane, vecteur de Poynting, optique ondulatoire (diffraction, réfraction, Descartes en milieu stratifié), interférences à deux ondes, échantillonnage et analyse spectrale (Nyquist, résolution, sonogramme).

**Questions classiques transposables** : Q2 (diffraction par un obstacle), Q3–Q4 (loi barométrique et limites du modèle isotherme), Q6 (ordre de grandeur de $E_m$), Q8–Q9 (densité optique), Q12 (déviation maximale au périgée), Q14 (critère géométrique d'éclairement), Q16–Q18 (dB, Nyquist, pixels), Q19 (fréquence variable), Q23–Q25 (interférences et différence des carrés), Q26–Q28 (aller-retour et sonogramme de l'écho).

**Limites** : valeurs des figures 5, 8, 10, 12 lues sur les graphiques → lectures approchées (spectres, niveaux en dB, sonogrammes, courbe $g(n)d_n$) ; les résultats déductibles du texte (fréquences, durées, conditions, formes) sont exacts. Voir la revue pour le détail.

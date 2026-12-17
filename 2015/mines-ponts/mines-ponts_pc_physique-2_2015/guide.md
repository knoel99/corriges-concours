# Mines-Ponts PC — Physique 2 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Seconde épreuve de physique du concours Mines-Ponts, filière PC, session 2015 : durée 4 h, calculatrice autorisée, énoncé de 7 pages, **25 questions en trois parties largement indépendantes** sur les **ondes internes (ondes de gravité)** dans une atmosphère stablement stratifiée, appliquées à une vallée encaissée idéalisée (type Chamonix).

**Découpage et notions mobilisées** :

- **Partie I — Atmosphère stablement stratifiée (Q1–Q8)** : équilibre hydrostatique, gaz parfait, loi polytropique, masse d'une couche sphérique ; modèle de la bulle d'air adiabatique (poussée d'Archimède, PFD) → **pulsation de Brunt-Väisälä** $N$ ;
- **Partie II — Relation de dispersion (Q9–Q17)** : approximation de Boussinesq (incompressible mais densité stratifiée), équation d'Euler linéarisée, dérivation de l'équation de propagation de $v_z$, ondes planes → relation de dispersion $\omega = N\sin\theta$ ;
- **Partie III — Caractérisation numérique (Q18–Q25)** : lecture de diagrammes de Hövmöller (pentes = composantes de la vitesse de phase), calcul de $\omega$, $T$, $\theta$, longueurs d'onde, puis deux questions d'interprétation météorologique (mer de nuages dans la vallée de l'Arve, nuages lenticulaires sur le Mont-Blanc).

**Difficulté et gestion du temps** : 4 h pour 25 questions (~9 min/question en moyenne). Les questions de calcul direct rapportent vite : Q1–Q4 (lois simples), Q5–Q8 (chaîne courte une fois le modèle posé), Q14–Q17 (substitution d'onde plane), Q21 (formule donnée). Les questions 18–23 demandent une lecture graphique méthodique des figures 4 (méthode : pente = vitesse de phase). Q24–Q25 sont qualitatives mais doivent être **étayées par les résultats de la partie I** (c'est ce que le barème récompense). **Questions à ne pas manquer** : Q2–Q3 (loi de pression et indice polytropique), Q7–Q8 (pulsation de Brunt-Väisälä, cœur du sujet), Q13–Q15 (équation de propagation et coupure $\omega \leqslant N$), Q17 ($\omega = N\sin\theta$), Q21.

**Limite de la source** : les figures 1 à 4 et les photos sont des images non lisibles dans l'extraction textuelle. Pour Q18–Q23, la méthode est entièrement donnée et les ordres de grandeur déductibles des données chiffrées (N, échelles des axes) sont indiqués ; aucune lecture graphique n'est inventée.

## Partie I — Atmosphère stablement stratifiée

Cette partie fait établir la loi de pression d'une atmosphère à gradient thermique uniforme (Q1–Q4), puis la pulsation propre d'une parcelle d'air déplacée verticalement (Q5–Q8), qui fonde toute la suite. **Rappels de cours** : équilibre hydrostatique $\mathrm{d}p = -\rho g\,\mathrm{d}z$ ; gaz parfait $p = \rho RT/M$ ; adiabatique réversible d'un gaz parfait $pV^\gamma = \mathrm{cste}$ avec $\chi_S = -\frac{1}{V}\left(\frac{\partial V}{\partial p}\right)_S = \frac{1}{\gamma p}$ ; poussée d'Archimède = poids du fluide déplacé ; PFD sur la bulle de masse conservée.

### Q1
> [!INDICATION]
> Le gradient $\mathrm{d}T/\mathrm{d}z = -C$ est uniforme : intégrer directement, avec $T_0 = 15\ ^\circ\mathrm{C}$.

#### Solution
$T(z) = T_0 - Cz$ avec $T_0 = 15\ ^\circ\mathrm{C} = 288{,}15\ \mathrm{K}$.

À Chamonix ($z = 1050$ m) :
$$T = 15 - 6{,}00\cdot10^{-3}\times 1050 = 15 - 6{,}30$$
$$\boxed{T_{\text{Chamonix}} = 8{,}70\ ^\circ\mathrm{C}}$$

Au Mont-Blanc ($z = 4810$ m) :
$$T = 15 - 6{,}00\cdot10^{-3}\times 4810 = 15 - 28{,}86$$
$$\boxed{T_{\text{Mont-Blanc}} = -13{,}86\ ^\circ\mathrm{C} \approx -13{,}9\ ^\circ\mathrm{C}}$$

> [!PIEGE]
> Ne pas oublier de convertir les °C en kelvins dès que la température intervient dans une loi des gaz (Q2) : $T_0 = 288{,}15$ K, pas 15 K.

### Q2
> [!INDICATION]
> Écrire l'équilibre hydrostatique, y éliminer $\rho$ grâce à la loi des gaz parfaits, puis intégrer $\mathrm{d}p/p$ en faisant apparaître $T(z) = T_0 - Cz$.

> [!INDICATION]
> Le changement de variable $u = T_0 - Cz$ fait apparaître la constante $\chi = gM/(RC)$ en exposant.

#### Solution
$\mathrm{d}p = -\rho g\,\mathrm{d}z$ et $\rho = pM/(RT)$ donnent :
$$\frac{\mathrm{d}p}{\mathrm{d}z} = -\frac{Mg}{R\,T(z)}\,p$$
avec $T(z) = T_0 - Cz$. L'intégration entre $0$ et $z$ donne :
$$\ln\frac{p}{p_0} = -\frac{Mg}{RC}\ln\frac{T_0}{T_0 - Cz}$$
$$\boxed{p(z) = p_0\left(1 - \frac{Cz}{T_0}\right)^{\chi} = p_0\left(\frac{T(z)}{T_0}\right)^{\chi},\qquad \chi = \frac{gM}{RC}}$$

Valeur numérique :
$$\chi = \frac{9{,}8\times 0{,}0290}{8{,}31\times 6{,}00\cdot10^{-3}} \approx 5{,}70$$

À Chamonix, $T = 281{,}85$ K :
$$p = 1013\left(\frac{281{,}85}{288{,}15}\right)^{5{,}70} \approx 1013\times 0{,}882$$
$$\boxed{p_{\text{Chamonix}} \approx 893\ \mathrm{hPa}}$$

Au Mont-Blanc, $T = 259{,}29$ K :
$$p = 1013\left(\frac{259{,}29}{288{,}15}\right)^{5{,}70} \approx 1013\times 0{,}548$$
$$\boxed{p_{\text{Mont-Blanc}} \approx 555\ \mathrm{hPa}}$$

> [!METHODE]
> Atmosphère à gradient thermique uniforme : retenir la forme $p \propto T^{\chi}$, $\chi = gM/(RC) \approx 5{,}7$ pour l'air. C'est le « modèle polytropique » de la troposphère.

### Q3
> [!INDICATION]
> Éliminer $T$ entre la loi des gaz parfaits et le résultat de Q2 pour obtenir $p$ en fonction de $\rho$ seul.

#### Solution
$\rho/\rho_0 = (p/p_0)(T_0/T)$ et $p/p_0 = (T/T_0)^{\chi}$ donnent :
$$\frac{\rho}{\rho_0} = \left(\frac{T}{T_0}\right)^{\chi-1}$$
$$\frac{p}{p_0} = \left(\frac{\rho}{\rho_0}\right)^{\frac{\chi}{\chi-1}}$$
$$\boxed{p\,\rho^{-\alpha} = \mathrm{cste},\qquad \alpha = \frac{\chi}{\chi-1} = \frac{5{,}70}{4{,}70} \approx 1{,}21}$$

Le gaz est diatomique donc $\gamma = 7/5 = 1{,}40$, et :
$$1 \leqslant \alpha \approx 1{,}21 \leqslant \gamma = 1{,}40$$
$\alpha = 1$ = isotherme, $\alpha = \gamma$ = adiabatique : la troposphère réelle est intermédiaire, ce qui traduit le fait que le gradient thermique y est plus faible que le gradient adiabatique (atmosphère stable).

### Q4
> [!INDICATION]
> La Terre est une boule de rayon $R_T$ : la masse d'une coquille d'épaisseur $\mathrm{d}z$ à l'altitude $z$ fait intervenir la surface $4\pi(R_T+z)^2$. Comparer $z_{\mathrm{tr}} = 12$ km à $R_T = 6400$ km avant d'intégrer.

> [!INDICATION]
> Pour évaluer $\int \rho\,\mathrm{d}z$ sans calculer $\rho(z)$ explicitement, réutiliser l'équilibre hydrostatique : $\rho g = -\mathrm{d}p/\mathrm{d}z$.

#### Solution
$$m_{\mathrm{tr}} = \int_0^{z_{\mathrm{tr}}} \rho(z)\,4\pi(R_T+z)^2\,\mathrm{d}z$$
Comme $z \leqslant 12$ km $\ll R_T = 6400$ km, $(R_T+z)^2 \approx R_T^2$ :
$$m_{\mathrm{tr}} \approx 4\pi R_T^2\int_0^{z_{\mathrm{tr}}}\rho(z)\,\mathrm{d}z$$
L'équilibre hydrostatique donne $\int_0^{z_{\mathrm{tr}}} \rho g\,\mathrm{d}z = p_0 - p(z_{\mathrm{tr}})$, donc :
$$m_{\mathrm{tr}} \approx \frac{4\pi R_T^2}{g}\left(p_0 - p(z_{\mathrm{tr}})\right)$$
Avec $T(z_{\mathrm{tr}}) = 216{,}15$ K, la Q2 donne $p(z_{\mathrm{tr}}) \approx 197$ hPa, d'où :
$$m_{\mathrm{tr}} \approx \frac{4\pi(6{,}4\cdot10^{6})^2}{9{,}8}\times(101\,300 - 19\,700)$$
$$\boxed{m_{\mathrm{tr}} \approx 4{,}3\cdot10^{18}\ \mathrm{kg}}$$
(si l'on néglige $p(z_{\mathrm{tr}})$ devant $p_0$ : $5{,}3\cdot10^{18}$ kg — même ordre de grandeur $10^{18}$ kg, soit ~80 % de la masse totale de l'atmosphère.)

> [!METHODE]
> Masse d'une couche atmosphérique sphérique mince : $m \approx \frac{S}{g}(p_{\text{bas}} - p_{\text{haut}})$ avec $S = 4\pi R_T^2$. C'est un résultat général (la masse d'une colonne = poids de la colonne / g).

### Q5
> [!INDICATION]
> À chaque instant la pression de la bulle égale la pression ambiante ; celle-ci varie linéairement avec l'altitude (hydrostatique). La bulle évolue adiabatiquement : relier $\delta V$ à $\delta p$ par $\chi_S$, sans passer par $\gamma$.

#### Solution
La pression ambiante en $z_0+\xi$ vaut $p(z_0+\xi) \approx p_0 - \rho_0 g\,\xi$. L'adiabatique réversible de la bulle s'écrit, à l'ordre 1 :
$$\frac{\delta V}{V_0} = -\chi_S\,\delta p = \chi_S\,(p(z_0+\xi) - p_0)$$
$$\frac{\delta V}{V_0} = \chi_S\,\rho_0 g\,\xi$$
$$\boxed{\delta V = \chi_S\,\rho_0\,g\,V_0\,\xi}$$

> [!PIEGE]
> Le signe : la bulle qui monte ($\xi > 0$) subit une pression moindre, donc se détend ($\delta V > 0$) ; avec $\chi_S > 0$ la formule est cohérente. Ne pas confondre $\chi_S$ (compressibilité, en Pa⁻¹) et son inverse $\gamma p_0$.

### Q6
> [!INDICATION]
> Poussée d'Archimède = poids du fluide ambiant déplacé : $\rho(z_0+\xi)\,g\,(V_0+\delta V)$. Ne garder que les termes d'ordre 1 en $\xi$ (et en $\delta V$) ; le poids de la bulle, $\rho_0 g V_0$, est constant.

#### Solution
Résultante verticale (poussée d'Archimède moins poids) :
$$\Pi = g\left[\rho(z_0+\xi)(V_0+\delta V) - \rho_0 V_0\right]$$
avec $\rho(z_0+\xi) \approx \rho_0 + \left(\frac{\mathrm{d}\rho}{\mathrm{d}z}\right)_{z_0}\xi$, à l'ordre 1 :
$$\Pi \approx g\left[\rho_0\,\delta V + V_0\left(\frac{\mathrm{d}\rho}{\mathrm{d}z}\right)_{z_0}\xi\right]$$
Avec Q5 :
$$\boxed{\Pi = g\,V_0\left[\rho_0^2 g\,\chi_S + \left(\frac{\mathrm{d}\rho}{\mathrm{d}z}\right)_{z_0}\right]\xi}$$
(La poussée totale vaut $\rho_0 g V_0 + \Pi$ ; le terme d'ordre 0 équilibre le poids.)

### Q7
> [!INDICATION]
> Appliquer le PFD à la bulle de masse $m = \rho_0 V_0$ (conservée) sur l'axe vertical, avec la résultante Q6, et mettre le résultat sous la forme $\ddot{\xi} + N^2\xi = 0$.

#### Solution
$$\rho_0 V_0\frac{\mathrm{d}^2\xi}{\mathrm{d}t^2} = \Pi$$
$$\frac{\mathrm{d}^2\xi}{\mathrm{d}t^2} = \left[g^2\rho_0\chi_S + \frac{g}{\rho_0}\left(\frac{\mathrm{d}\rho}{\mathrm{d}z}\right)_{z_0}\right]\xi$$
$$\boxed{\frac{\mathrm{d}^2\xi}{\mathrm{d}t^2} + N^2\xi = 0,\qquad N^2 = -g^2\rho_0\chi_S - \frac{g}{\rho_0}\left(\frac{\mathrm{d}\rho}{\mathrm{d}z}\right)_{z=z_0}}$$
$N$ réelle correspond à $N^2 > 0$ : stratification stable (le terme $-\frac{g}{\rho_0}\frac{\mathrm{d}\rho}{\mathrm{d}z}$, positif car $\mathrm{d}\rho/\mathrm{d}z < 0$, l'emporte sur le terme de compressibilité).

> [!METHODE]
> Oscillateur de Brunt-Väisälä : une parcelle déplacée verticalement dans un fluide stratifié oscille à la pulsation $N$ si la stratification est stable — c'est le critère de stabilité statique de l'atmosphère.

### Q8
> [!INDICATION]
> Exprimer le gradient de densité de la bulle le long d'un déplacement adiabatique : $\rho_B \propto p^{1/\gamma}$ (adiabatique) combiné à l'hydrostatique $\mathrm{d}p/\mathrm{d}z = -\rho_0 g$, et faire apparaître $\chi_S = 1/(\gamma p_0)$.

#### Solution
$\rho_B \propto p^{1/\gamma}$ donne :
$$\frac{1}{\rho_B}\left(\frac{\mathrm{d}\rho_B}{\mathrm{d}z}\right)_S = \frac{1}{\gamma p_0}\frac{\mathrm{d}p}{\mathrm{d}z} = -\rho_0 g\,\chi_S$$
donc à l'altitude $z_0$ :
$$\left(\frac{\mathrm{d}\rho_B}{\mathrm{d}z}\right)_S = -\rho_0^2 g\,\chi_S$$
En reportant dans Q7 :
$$N^2 = \frac{g}{\rho_0}\left[\left(\frac{\mathrm{d}\rho_B}{\mathrm{d}z}\right)_S - \left(\frac{\mathrm{d}\rho}{\mathrm{d}z}\right)_{z_0}\right]$$
$$\boxed{N^2 = \eta\left[\left(\frac{\mathrm{d}\rho_B}{\mathrm{d}z}\right)_S - \frac{\mathrm{d}\rho}{\mathrm{d}z}\right],\qquad \eta = \frac{g}{\rho_0}}$$
Interprétation : $N^2 > 0$ si la densité de la parcelle déplacée adiabatiquement décroît plus vite avec $z$ que celle du milieu — la parcelle « retombe » : stratification stable.

#### Compléments de cours — Partie I

**Loi polytropique de l'atmosphère.** Pour $T(z) = T_0 - Cz$ et un gaz parfait, $p = p_0(T/T_0)^\chi$ avec $\chi = gM/(RC)$, et $p\rho^{-\alpha} = \mathrm{cste}$ avec $\alpha = \chi/(\chi-1)$. Numériquement $\chi \approx 5{,}7$ et $\alpha \approx 1{,}21$, entre l'isotherme ($\alpha=1$) et l'adiabatique ($\alpha=\gamma=1{,}4$) : la troposphère est stablement stratifiée.

**Pulsation de Brunt-Väisälä.** Deux formes équivalentes :
$$N^2 = -g^2\rho_0\chi_S - \frac{g}{\rho_0}\frac{\mathrm{d}\rho_0}{\mathrm{d}z} = \frac{g}{\rho_0}\left[\left(\frac{\mathrm{d}\rho_B}{\mathrm{d}z}\right)_S - \frac{\mathrm{d}\rho_0}{\mathrm{d}z}\right]$$
Le premier terme est un terme de compressibilité (négatif), le second un terme de stratification. Dans la limite incompressible ($\chi_S = 0$, utilisée en partie II), il reste $N^2 = -\frac{g}{\rho_0}\frac{\mathrm{d}\rho_0}{\mathrm{d}z}$.

## Partie II — Relation de dispersion des ondes internes

Cette partie passe du « oscillateur » (une bulle) au « champ » (ondes dans le fluide stratifié) : on linéarise les équations autour de l'équilibre hydrostatique et l'on combine conservation de la masse, équation d'Euler et équation d'état pour obtenir l'équation de propagation de $v_z$, puis la relation de dispersion. **Rappels de cours** : conservation de la masse $\partial\rho/\partial t + \mathrm{div}(\rho\vec{v}) = 0$ ; identité $\mathrm{div}(\alpha\vec{a}) = \alpha\,\mathrm{div}\vec{a} + \vec{a}\cdot\mathrm{grad}\,\alpha$ ; approximation de Boussinesq : fluide incompressible ($\mathrm{div}\vec{v}=0$) pour la continuité, mais densité variable ailleurs (poids de la perturbation $\rho_1 g$) ; équation d'Euler linéarisée ; onde plane $e^{i(\vec{k}\cdot\vec{r}-\omega t)}$.

### Q9
> [!INDICATION]
> Partir de $\partial\rho/\partial t + \mathrm{div}(\rho\vec{v}) = 0$, développer la divergence avec l'identité de l'énoncé, puis imposer l'incompressibilité.

> [!INDICATION]
> Dériver le résultat obtenu par rapport au temps ; développer $\partial(\vec{v}\cdot\mathrm{grad}\rho)/\partial t$ avec la règle du produit.

#### Solution
$$\frac{\partial\rho}{\partial t} + \rho\,\mathrm{div}\vec{v} + \vec{v}\cdot\mathrm{grad}\,\rho = 0$$
Incompressible ($\mathrm{div}\vec{v} = 0$) :
$$\frac{\partial\rho}{\partial t} + \vec{v}\cdot\mathrm{grad}\,\rho = 0\quad\left(\frac{\mathrm{D}\rho}{\mathrm{D}t} = 0\right)$$
Dérivée par rapport au temps :
$$\frac{\partial^2\rho}{\partial t^2} + \frac{\partial}{\partial t}\left(\vec{v}\cdot\mathrm{grad}\,\rho\right) = 0$$
avec $\frac{\partial}{\partial t}(\vec{v}\cdot\mathrm{grad}\rho) = \frac{\partial\vec{v}}{\partial t}\cdot\mathrm{grad}\rho + \vec{v}\cdot\mathrm{grad}\frac{\partial\rho}{\partial t}$.

### Q10
> [!INDICATION]
> $\chi_S = 0$ signifie que la densité de la particule déplacée adiabatiquement ne varie pas : reprendre la forme de Q8.

> [!INDICATION]
> Pour obtenir (1), linéariser la Q9 : $\vec{v}\cdot\mathrm{grad}\rho \approx v_z\,\mathrm{d}\rho_0/\mathrm{d}z$, et utiliser le fait que $N$ uniforme implique $\mathrm{d}\rho_0/\mathrm{d}z$ constante.

#### Solution
Avec $\chi_S = 0$, Q8 donne :
$$N^2 = -\frac{g}{\rho_0}\frac{\mathrm{d}\rho_0}{\mathrm{d}z}$$
$N$ uniforme $\Leftrightarrow$ variation linéaire de $\rho_0$ :
$$\frac{\mathrm{d}\rho_0}{\mathrm{d}z} = -\frac{\rho_0 N^2}{g}\quad\text{(constante)}$$
À l'ordre 1, Q9 : $\frac{\partial\rho_1}{\partial t} + v_z\frac{\mathrm{d}\rho_0}{\mathrm{d}z} = 0$ (le terme $\vec{v}\cdot\mathrm{grad}\rho_1$ est d'ordre 2), d'où :
$$\boxed{\frac{\partial\rho}{\partial t} = \frac{\rho_0 N^2}{g}\,v_z}\qquad(1)$$
Conditions : $\mathrm{div}\vec{v}=0$ ; $\mathrm{D}\rho/\mathrm{D}t=0$ ; $\mathrm{d}\rho_0/\mathrm{d}z$ constante ; linéarisation.

### Q11
> [!INDICATION]
> Écrire l'équation d'Euler du fluide parfait, identifier l'ordre 0 (équilibre hydrostatique), puis linéariser à l'ordre 1 en posant $p = p_0(z) + \varepsilon p_1$, $\rho = \rho_0(z) + \varepsilon\rho_1$.

> [!INDICATION]
> Quelles hypothèses supprime le terme convectif $(\vec{v}\cdot\mathrm{grad})\vec{v}$ et permet de remplacer $\rho$ par $\rho_0$ devant l'accélération ?

#### Solution
Euler : $\rho\left[\frac{\partial\vec{v}}{\partial t} + (\vec{v}\cdot\mathrm{grad})\vec{v}\right] = -\mathrm{grad}\,p - \rho g\,\vec{u_z}$.
Ordre 0 : $\frac{\mathrm{d}p_0}{\mathrm{d}z} = -\rho_0 g$. Ordre 1 (petites perturbations, terme convectif d'ordre 2 négligé, inertie en $\rho_0$ — Boussinesq) :
$$\boxed{\rho_0\frac{\partial\vec{v}}{\partial t} = -\mathrm{grad}\,p_1 - \rho_1 g\,\vec{u_z}}\qquad(2)$$
Hypothèses : fluide parfait ; linéarisation ; Boussinesq.

### Q12
> [!INDICATION]
> Prendre la divergence de (2) : que devient le membre de gauche avec $\mathrm{div}\vec{v}=0$ et $\rho_0$ uniforme ?

#### Solution
$$0 = -\Delta p_1 - g\,\frac{\partial\rho_1}{\partial z}$$
$$\boxed{\Delta p = -g\,\frac{\partial\rho}{\partial z}}\qquad\text{(parties perturbées)}$$

### Q13
> [!INDICATION]
> Isoler la composante $v_z$ de (2), appliquer l'opérateur $\Delta$, éliminer $\Delta p_1$ avec Q12, dériver par rapport au temps et utiliser (1) pour faire apparaître $N^2$.

#### Solution
Composante $z$ de (2) :
$$\rho_0\frac{\partial v_z}{\partial t} = -\frac{\partial p_1}{\partial z} - \rho_1 g$$
Après application de $\Delta$ et utilisation de Q12 :
$$\rho_0\frac{\partial(\Delta v_z)}{\partial t} = -g\left(\frac{\partial^2\rho_1}{\partial x^2} + \frac{\partial^2\rho_1}{\partial y^2}\right)$$
Dérivation par rapport à $t$ et utilisation de (1) :
$$\rho_0\frac{\partial^2(\Delta v_z)}{\partial t^2} = -\rho_0 N^2\left(\frac{\partial^2 v_z}{\partial x^2} + \frac{\partial^2 v_z}{\partial y^2}\right)$$
$$\boxed{\frac{\partial^2}{\partial t^2}\left(\frac{\partial^2 v_z}{\partial x^2} + \frac{\partial^2 v_z}{\partial y^2} + \frac{\partial^2 v_z}{\partial z^2}\right) + N^2\left(\frac{\partial^2 v_z}{\partial x^2} + \frac{\partial^2 v_z}{\partial y^2}\right) = 0}$$
Hypothèses : fluide parfait, petites perturbations, Boussinesq, $N$ uniforme, (1) vérifiée.

> [!METHODE]
> Chaîne de dérivation type « Boussinesq » : continuité incompressible → (1) ; Euler linéarisée → (2) ; divergence de (2) → laplacien de pression ; combinaison → équation de propagation. C'est la dérivation classique des ondes internes de gravité.

### Q14
> [!INDICATION]
> Dans une EDP linéaire à coefficients constants, chercher une onde plane : chaque dérivée seconde $\partial^2/\partial t^2$ devient $-\omega^2$, chaque $\partial^2/\partial x_i^2$ devient $-k_i^2$.

#### Solution
$$-\omega^2\left(-k_x^2-k_y^2-k_z^2\right)v_z + N^2\left(-k_x^2-k_y^2\right)v_z = 0$$
$$\boxed{\omega^2 = N^2\,\frac{k_x^2+k_y^2}{k_x^2+k_y^2+k_z^2} = N^2\,\frac{k_h^2}{k^2}}$$

### Q15
> [!INDICATION]
> Comparer $k_h^2$ à $k^2$ ; discuter le cas d'égalité.

#### Solution
$k_h^2 \leqslant k^2$ donc :
$$\boxed{0 \leqslant \omega \leqslant N}$$
Égalité $\omega = N$ seulement si $k_z = 0$. $N$ est la **fréquence de coupure** : pas d'onde interne au-delà. À direction fixée, $\omega$ ne dépend pas de $|\vec{k}|$ (pas de dispersion en module) mais le milieu est anisotrope.

### Q16
> [!INDICATION]
> Sur la figure 2, $\theta$ est l'angle de $\vec{k}$ avec la verticale et $\varphi$ l'azimut ; projeter $\vec{k}$ d'abord sur le plan horizontal puis sur les axes.

#### Solution
$$\boxed{k_x = k\sin\theta\cos\varphi,\qquad k_y = k\sin\theta\sin\varphi,\qquad k_z = k\cos\theta}$$

### Q17
> [!INDICATION]
> Exprimer $k_h^2$ avec Q16 dans Q14.

> [!INDICATION]
> Pour la comparaison avec le vide : dans le vide, $\omega = ck$ et $v_\varphi = c$ (indépendant de $k$ et de la direction). Ici, que vaut $v_\varphi = \omega/k$ ? Et que dire de $\vec{v_g} = \mathrm{grad}_{\vec{k}}\omega$ ?

#### Solution
$k_h^2 = k^2\sin^2\theta$ donc :
$$\boxed{\omega = N\sin\theta}\qquad(\omega \geqslant 0)$$
Comparaison : dans le vide, $\omega = ck$ est isotrope et $v_\varphi = c$ ne dépend ni de la direction ni de $k$. Ici $\omega$ est indépendante de $k$ mais dépend de $\theta$ ; la vitesse de phase $v_\varphi = (N/k)\sin\theta$ dépend de $k$ (dispersion) et de $\theta$ ; et $\vec{v_g} = \mathrm{grad}_{\vec{k}}\,\omega$ est **perpendiculaire à $\vec{k}$** : l'énergie se propage perpendiculairement à la phase.

> [!PIEGE]
> Ne pas confondre vitesse de phase et vitesse de groupe pour les ondes internes : $v_\varphi$ est selon $\vec{k}$, $v_g$ lui est perpendiculaire (dans le plan vertical contenant $\vec{k}$).

#### Compléments de cours — Partie II

**Relation de dispersion des ondes internes.** $\omega^2 = N^2\frac{k_h^2}{k^2} = N^2\sin^2\theta$ : la fréquence ne dépend que de la direction de propagation, pas de la longueur d'onde. Conséquences : fréquence de coupure $\omega \leqslant N$ ; vitesses de phase et de groupe perpendiculaires ; les surfaces de phase sont inclinées, l'énergie se propage horizontalement quand la phase se propage verticalement et inversement.

**Équation de propagation de $v_z$.** Sous Boussinesq :
$$\frac{\partial^2}{\partial t^2}\Delta v_z + N^2\left(\frac{\partial^2}{\partial x^2} + \frac{\partial^2}{\partial y^2}\right)v_z = 0$$

## Partie III — Caractérisation numérique des ondes internes

Dernière partie : on exploite les diagrammes de Hövmöller (isosurfaces de $v_z$ au point C de la vallée idéalisée, tracées dans les plans $(x,t)$, $(y,t)$, $(z,t)$, plus le relevé temporel $v_z(t)$ en C) pour remonter aux caractéristiques de l'onde : période, vitesses de phase, longueurs d'onde, angle $\theta$, puis deux interprétations météorologiques. **Rappels de cours** : vitesse de phase $\vec{c} = \frac{\omega}{k^2}\vec{k}$, composantes $c_i = \omega/k_i$ ; dans un diagramme $(q_i, t)$, une ligne de phase constante $k_i q_i - \omega t = \mathrm{cste}$ a pour pente $\mathrm{d}q_i/\mathrm{d}t = \omega/k_i = c_i$ ; longueur d'onde $\lambda_i = 2\pi/k_i$.

### Q18
> [!INDICATION]
> Sur la figure 4-d, lire la période entre deux extrema successifs de $v_z(t)$. Quelle borne théorique lie $T$ à $N$ (Q15) ?

> [!INDICATION]
> La période donne $\omega = 2\pi/T$ ; quelle relation de la partie II relie $\omega$, $N$ et la direction de propagation ?

#### Solution
La figure 4-d montre des oscillations de $v_z$ entre environ $\pm 0{,}2\ \mathrm{m\cdot s^{-1}}$ sur plus d'un jour :
$$\boxed{T \sim 10^2\text{ à }10^3\ \mathrm{s}\ \text{(quelques minutes)}}$$
avec la borne $T = 2\pi/\omega \geqslant 2\pi/N \approx 425\ \mathrm{s} \approx 7$ min (car $\omega \leqslant N$).

Oui : $\omega = N\sin\theta$ (Q17) avec $N = 1{,}48\cdot10^{-2}\ \mathrm{rad\cdot s^{-1}}$ connue, donc :
$$\sin\theta = \frac{\omega}{N} = \frac{2\pi}{TN}$$
la période donne l'angle $\theta$ du vecteur d'onde avec la verticale (mais ni l'azimut $\varphi$, ni le sens).

### Q19
> [!INDICATION]
> Les droites pointillées relient des extrema de même phase : écrire la condition $k_x x - \omega t = \mathrm{cste}$ et en déduire la pente $\mathrm{d}x/\mathrm{d}t$. Mesurer $\Delta x$ entre deux pointillés successifs sur $\Delta t$.

#### Solution
$$r_x = \frac{\mathrm{d}x}{\mathrm{d}t} = \frac{\omega}{k_x} = \frac{\Delta x}{\Delta t}\ \text{(fig. 4-a)}$$
$$\boxed{r_y = \frac{\Delta y}{\Delta t}\ \text{(fig. 4-b)},\qquad r_z = \frac{\Delta z}{\Delta t}\ \text{(fig. 4-c)}}$$
Échelles lisibles : $x \sim 0{,}8$–$1{,}2\cdot10^4$ m, $y \sim 0{,}6$–$1{,}4\cdot10^4$ m, $z \sim 1000$–$3000$ m, $t \sim 1500$–$3000$ s → pentes de l'ordre du m/s. (Valeurs numériques = lectures graphiques sur les figures.)

### Q20
> [!INDICATION]
> Définition de la vitesse de phase d'une onde plane : $\vec{c} = \frac{\omega}{k^2}\vec{k}$, composantes $c_i = \omega/k_i$. Montrer qu'une ligne de phase constante dans le plan $(x,t)$ a pour pente $c_x$.

#### Solution
Surface de phase : $k_x x + k_y y + k_z z - \omega t = \mathrm{cste}$. À $y,z$ fixés :
$$x = \frac{\omega}{k_x}t + \mathrm{cste}$$
donc la pente du diagramme $(x,t)$ est $\omega/k_x = c_x$. Ainsi :
$$\boxed{c_x = r_x,\qquad c_y = r_y,\qquad c_z = r_z}$$

> [!METHODE]
> Lecture d'un diagramme de Hövmöller : la pente des lignes de phase dans le plan $(q_i,t)$ est directement la composante $c_i$ de la vitesse de phase. C'est le point clé de toute la partie III.

### Q21
> [!INDICATION]
> Dans le cas étudié, la propagation est dans le plan $(x,z)$ de la vallée : $k_y \approx 0$. Exprimer $k_x$ et $k_z$ avec $r_x$ et $r_z$ (Q20) et les reporter dans Q14.

#### Solution
$k_x = \omega/r_x$, $k_z = \omega/r_z$, et $\omega^2 = N^2\frac{k_x^2}{k_x^2+k_z^2}$ :
$$\omega^2 = N^2\frac{1/r_x^2}{1/r_x^2+1/r_z^2} = N^2\frac{r_z^2}{r_x^2+r_z^2}$$
$$\boxed{\omega \simeq N\,\frac{|r_z|}{\sqrt{r_x^2+r_z^2}} = N\sin\theta}$$

### Q22
> [!INDICATION]
> $T = 2\pi/\omega$ avec $\omega$ de Q21 ; poser $2\pi/N \approx 425$ s. Comparer avec Q18. Pour $\theta$, utiliser $\sin\theta = \omega/N$ ou directement $\tan\theta = k_h/k_z = |r_z|/|r_x|$.

> [!INDICATION]
> La pente moyenne $\delta$ des versants se lit sur la coupe de la figure 3 : $\delta = \arctan(\Delta z/\Delta x)$ moyenne au-dessous du point C.

#### Solution
$$\omega = N\sin\theta$$
$$T = \frac{2\pi}{\omega} = \frac{2\pi}{N}\frac{\sqrt{r_x^2+r_z^2}}{|r_z|} \geqslant \frac{2\pi}{N} \approx 425\ \mathrm{s}$$
cohérent avec la lecture de la figure 4-d (Q18).

L'angle du vecteur d'onde avec la verticale :
$$\boxed{\theta = \arcsin\frac{\omega}{N} = \arctan\frac{|r_z|}{|r_x|}}$$
Conclusion attendue : $\theta \approx \delta$, pente moyenne des versants — le vecteur d'onde fait avec la verticale le même angle que les pentes avec l'horizontale, ce qui traduit physiquement que l'énergie ($\vec{v_g} \perp \vec{k}$) se propage le long des pentes de la vallée.

### Q23
> [!INDICATION]
> $\lambda_i = 2\pi/k_i$ et $k_i = \omega/c_i = \omega/r_i$. Quelles échelles de la topographie (figure 3) doit-on retrouver ?

#### Solution
$$\boxed{\lambda_x = \frac{2\pi r_x}{\omega},\qquad \lambda_y = \frac{2\pi r_y}{\omega},\qquad \lambda_z = \frac{2\pi r_z}{\omega}}$$
Cohérence : $\lambda_x$ de l'ordre de la largeur de la vallée (quelques km), $\lambda_z$ de l'ordre de la hauteur des versants ($\sim 1$–$2$ km), $\lambda_y$ très grande car $k_y \approx 0$ — onde quasi 2D dans le plan $(x,z)$, cohérent avec une vallée longue suivant $y$.

### Q24
> [!INDICATION]
> Réutiliser la forme de Q8 de $N^2$ et le résultat de Q7 : que devient une parcelle déplacée verticalement quand $N^2 > 0$ ?

> [!INDICATION]
> La mer de nuages repose sur de l'air froid et humide au fond de la vallée, surmonté d'une inversion : quel rôle joue cette stratification stable pour l'évacuation verticale ?

#### Solution
Avec $N^2 = \frac{g}{\rho_0}\left[\left(\frac{\mathrm{d}\rho_B}{\mathrm{d}z}\right)_S - \frac{\mathrm{d}\rho}{\mathrm{d}z}\right] > 0$ dans la vallée (air froid, dense, au fond), toute parcelle déplacée de $\xi$ subit une force de rappel $-mN^2\xi$ (Q7) : elle **oscille** à la pulsation $N$ autour de son altitude d'équilibre au lieu de monter ou descendre librement. La mer de nuages, piégée sous l'inversion de température qui coiffe la vallée, ne peut ni se mélanger ni s'évacuer verticalement ; les ondes internes ne transportent de l'énergie que le long des pentes. D'où la stagnation de la mer de nuages (photo 1).

> [!METHODE]
> Interprétation « couche stable = piège » : $N^2 > 0$ signifie que le déplacement vertical est un mouvement oscillant, pas un mouvement convectif. Toute vallée encaissée avec inversion de température piège ainsi son air froid (brouillards, mer de nuages, pollution).

### Q25
> [!INDICATION]
> Air humide forcé au-dessus d'un relief : détente adiabatique → refroidissement ; que se passe-t-il si l'on atteint le point de rosée ? Et en aval du sommet ?

> [!INDICATION]
> L'énoncé décrit une onde orographique stationnaire : dans quelles branches de l'onde l'air monte-t-il (condensation) et descend-il (évaporation) ?

#### Solution
L'air humide qui franchit le Mont-Blanc monte, se détend adiabatiquement ($pV^\gamma = \mathrm{cste}$) et se refroidit ; si la température passe sous le point de rosée, la vapeur se condense en gouttelettes : un nuage se forme au vent du relief et au-dessus du sommet. En aval, l'air redescend, se réchauffe adiabatiquement, les gouttelettes s'évaporent : le nuage reste confiné aux branches montantes de l'onde de gravité stationnaire derrière l'obstacle, tandis que l'air continue de s'écouler à travers lui. D'où les **nuages lenticulaires** (altocumulus lenticularis), quasi fixes en forme de lentille, parfois empilés aux crêtes successives de l'onde (photo 2).

## Bilan

**Méthodes à retenir** :

- Atmosphère à gradient uniforme : hydrostatique + gaz parfait → $p = p_0(T/T_0)^\chi$, $\chi = gM/(RC) \approx 5{,}7$ ; loi polytropique d'indice $\alpha = \chi/(\chi-1) \approx 1{,}21 \in [1,\gamma]$ ; masse d'une couche mince $m \approx \frac{4\pi R_T^2}{g}(p_0 - p_{\text{haut}})$ (Q1–Q4).
- Bulle adiabatique : égalité des pressions à l'interface, $\delta V = \chi_S\rho_0 g V_0\xi$, poussée d'Archimède linéarisée, PFD → oscillateur $\ddot{\xi} + N^2\xi = 0$ ; pulsation de Brunt-Väisälä $N^2 = -g^2\rho_0\chi_S - \frac{g}{\rho_0}\frac{\mathrm{d}\rho}{\mathrm{d}z} = \frac{g}{\rho_0}\left[\left(\frac{\mathrm{d}\rho_B}{\mathrm{d}z}\right)_S - \frac{\mathrm{d}\rho}{\mathrm{d}z}\right]$ (Q5–Q8).
- Ondes internes (Boussinesq) : $\mathrm{div}\vec{v}=0$, $\mathrm{D}\rho/\mathrm{D}t=0$ → (1) ; Euler linéarisée → (2) ; $\Delta p_1 = -g\,\partial\rho_1/\partial z$ ; équation de propagation de $v_z$ ; ondes planes → $\omega^2 = N^2 k_h^2/k^2$, soit $\omega = N\sin\theta \leqslant N$, avec $\vec{v_g} \perp \vec{k}$ (Q9–Q17).
- Diagrammes de Hövmöller : pente des lignes de phase dans $(q_i,t)$ = composante $c_i = \omega/k_i$ de la vitesse de phase ; d'où $\omega \simeq N|r_z|/\sqrt{r_x^2+r_z^2}$, $T = 2\pi/\omega \geqslant 2\pi/N \approx 425$ s, $\lambda_i = 2\pi r_i/\omega$, $\theta = \arctan(|r_z|/|r_x|) \approx \delta$ (Q18–Q23).
- Interprétations : stratification stable ($N^2>0$) = oscillations de rappel verticales → piège de la mer de nuages en vallée encaissée ; onde orographique + air humide = nuages lenticulaires (Q24–Q25).

**Pré-requis à revoir** : équilibre hydrostatique et loi des gaz parfaits ; transformations adiabatiques réversibles ($pV^\gamma$, $\chi_S$) ; poussée d'Archimède et PFD ; équations d'Euler et de continuité, linéarisation, approximation de Boussinesq ; ondes planes et relation de dispersion ; vitesse de phase et de groupe.

**Questions classiques transposables** : Q2–Q3 (modèle polytropique de l'atmosphère), Q7–Q8 (Brunt-Väisälä, stabilité statique), Q13–Q17 (ondes internes, $\omega = N\sin\theta$), Q19–Q23 (vitesse de phase lue sur un diagramme de Hövmöller), Q24–Q25 (ondes orographiques et nuages).

**Limites** : les figures 1–4 et les photos sont des images non lisibles dans l'extraction textuelle ; pour Q18–Q23, la méthode est entièrement donnée et seuls les ordres de grandeur déduits des données chiffrées (N, échelles des axes, borne $T \geqslant 2\pi/N$) sont indiqués — aucune valeur graphique n'est inventée ; la revue détaille ces limites.

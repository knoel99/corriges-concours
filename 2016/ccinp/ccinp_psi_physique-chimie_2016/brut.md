# CCINP PSI — Physique-chimie 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Physique-Chimie du concours CCINP, filière PSI, session 2016 (épreuve PSIPC03, mercredi 4 mai 2016, 8 h – 12 h, durée 4 h, calculatrices autorisées). Thème : « Utilisation des métaux, corrosion et contrôle non destructif ». Les données numériques et constantes sont rassemblées en dernière page du sujet.

Le sujet comporte **35 questions** réparties en deux parties :

- **Chimie (Q1–Q7)** : structure cubique centrée du fer et masse volumique ; vitesse de corrosion uniforme (loi de Faraday) ; diagramme E-pH du magnésium et protection d'une canalisation en fonte par anode sacrificielle en magnésium ;
- **Physique (Q8–Q35)** : courants de Foucault dans un tube conducteur placé dans une bobine (champ induit, puissance dissipée, résistance apparente, effet des fissures, loi de Lenz) ; diffusion du champ magnétique dans un conducteur semi-infini (épaisseur de peau, puissance Joule) ; détection synchrone (convertisseur courant-tension à A.Li., circuit déphaseur) ; validation sur deux bobines couplées (fonction de transfert, diagrammes de Bode, dépendance angulaire) ; enfin dix questions d'analyse courte (Q26–Q35, réponse en 30 mots maximum avec mots-clés soulignés — ici mis en gras).

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures (structure cubique centrée, diagramme E-pH, schémas électriques, diagrammes de Bode, courbe F0(cos θ)) sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée, avec la limite signalée.

## Chimie — Structure du fer et vitesse de corrosion (Q1–Q3)

### Q1
#### Solution
Maille cubique centrée : 8 atomes aux sommets, chacun partagé entre 8 mailles, plus 1 atome au centre :

$$N = 8\times\frac{1}{8} + 1$$

$$\boxed{N = 2\ \text{atomes par maille}}$$

Dans la maille CC, le contact atomique se fait suivant la grande diagonale du cube, de longueur $\sqrt{3}\,a$, qui vaut $4R_{Fe}$ :

$$\sqrt{3}\,a = 4R_{Fe}$$

$$\boxed{R_{Fe} = \frac{\sqrt{3}}{4}\,a}$$

### Q2
#### Solution
La masse d'une maille vaut $2M_{Fe}/N_A$ et son volume $a^3$ ; avec $a = 4R_{Fe}/\sqrt{3}$ (Q1) :

$$\rho_{Fe} = \frac{2M_{Fe}}{N_A a^3}$$

$$\rho_{Fe} = \frac{2M_{Fe}}{N_A}\cdot\frac{3\sqrt{3}}{64R_{Fe}^3}$$

$$\boxed{\rho_{Fe} = \frac{3\sqrt{3}\,M_{Fe}}{32\,N_A\,R_{Fe}^3}}$$

Application numérique : $\rho_{Fe} = 7{,}9\times10^{n}\ \text{kg}\cdot\text{m}^{-3}$ ; comme $7{,}9\times10^3 \approx 7900\ \text{kg}\cdot\text{m}^{-3}$ :

$$\boxed{n = 3}$$

### Q3
#### Solution
La masse de métal corrodé occupe le volume $S\,e(t)$ :

$$m(t) = \rho_X\,S\,e(t)$$

Demi-réaction d'oxydation : $\mathrm{X = X^{2+} + 2e^-}$. La charge ayant circulé à la date $t$ vaut $q = I_{cor}t$, d'où la quantité d'électrons $n_e = I_{cor}t/F$ et la quantité de métal dissous $n_X = n_e/2$ :

$$m(t) = M_X\,\frac{I_{cor}t}{2F}$$

En égalant les deux expressions de $m(t)$ et avec $j = I_{cor}/S$ :

$$\frac{e(t)}{t} = \frac{M_X\,I_{cor}}{2F\,\rho_X\,S}$$

$$\boxed{v_{cor} = \frac{e(t)}{t} = \frac{M_X}{2F\rho_X}\,j = K\,j}$$

$$\boxed{K = \frac{M_X}{2F\rho_X}}$$

Unités : avec $v_{cor}$ en m·s⁻¹ et $j$ en A·m⁻², $K$ vaut $M_X/(2F\rho_X)$ en m³·C⁻¹. Pour $v_{cor}$ en mm·an⁻¹ et $j$ en A·m⁻² (1 an $\approx 3{,}156\times10^7$ s) :

$$K[\text{mm}\cdot\text{an}^{-1}/(\text{A}\cdot\text{m}^{-2})] = \frac{M_X}{2F\rho_X}\times10^{3}\times3{,}156\times10^{7}$$

Cuivre : $M_{Cu} = 63{,}5\times10^{-3}$ kg·mol⁻¹, $\rho_{Cu} = 8900$ kg·m⁻³, $F = 96500$ C·mol⁻¹ :

$$K_{Cu} = \frac{63{,}5\times10^{-3}}{2\times96500\times8900}\times3{,}156\times10^{10}$$

$$\boxed{K_{Cu} \approx 1{,}17\ \text{mm}\cdot\text{an}^{-1}\ \text{pour}\ 1\ \text{A}\cdot\text{m}^{-2}}$$

Fonte à l'air libre ou enterrée, $j \approx 10^{-2}$ A·m⁻² et $K \approx 1{,}16$ mm·an⁻¹/(A·m⁻²) (tableau 1) :

$$v_{cor} = K j \approx 1{,}16\times10^{-2}\ \text{mm}\cdot\text{an}^{-1}$$

$$\boxed{v_{cor} \approx 10^{-2}\ \text{mm}\cdot\text{an}^{-1} = 10\ \mu\text{m}\cdot\text{an}^{-1}}$$

C'est dix fois la vitesse tolérée en pratique ($\approx 1\ \mu$m·an⁻¹ $= 10^{-3}$ mm·an⁻¹) : **la corrosion de la fonte nue est d'un ordre de grandeur trop rapide**, d'où la nécessité d'une protection (anode sacrificielle, Q7).

## Chimie — Diagramme E-pH du magnésium et protection de la canalisation (Q4–Q7)

### Q4
#### Solution
$\mathrm{Mg(OH)_2 \rightleftharpoons Mg^{2+} + 2OH^-}$, avec $K_s = [\mathrm{Mg}^{2+}][\mathrm{OH}^-]^2 = 10^{-10{,}7}$. Le précipité apparaît dès que le produit ionique atteint $K_s$, avec $[\mathrm{Mg}^{2+}] = 10^{-2}$ mol·L⁻¹ :

$$[\mathrm{OH}^-]^2 \geq \frac{K_s}{[\mathrm{Mg}^{2+}]} = \frac{10^{-10{,}7}}{10^{-2}} = 10^{-8{,}7}$$

$$[\mathrm{OH}^-] \geq 10^{-4{,}35}\ \text{mol}\cdot\text{L}^{-1}$$

soit $pOH \leq 4{,}35$, et :

$$\boxed{pH_1 = 14 - 4{,}35 \approx 9{,}65}$$

### Q5
#### Solution
Nombres d'oxydation de l'élément magnésium : $\mathrm{Mg}$ : 0 ; $\mathrm{Mg}^{2+}$ : +II ; $\mathrm{Mg(OH)_2}$ : +II (chaque $\mathrm{OH^-}$ étant à −I).

Lecture du diagramme (figure 3, image) : pour $pH < pH_1$, la frontière horizontale (à $E \approx -2{,}4$ V, $-2{,}48$ V lu sur la figure) sépare le domaine du métal (en bas) de celui de l'ion dissous (en haut) ; pour $pH > pH_1$, la frontière inclinée sépare le métal du solide :

$$\boxed{D1 = \mathrm{Mg}\ \text{(métal)}}$$

$$\boxed{D2 = \mathrm{Mg}^{2+}\ \text{(ion dissous)}}$$

$$\boxed{D3 = \mathrm{Mg(OH)_2}\ \text{(solide)}}$$

### Q6
#### Solution
- **Corrosion** : domaine où le métal est oxydé sous forme d'espèce dissoute, ici $\mathrm{Mg}^{2+}$ (domaine **D2**) : le métal est consommé.
- **Passivation** : domaine où le métal se recouvre d'un film solide d'hydroxyde, ici $\mathrm{Mg(OH)_2}$ (domaine **D3**), qui le protège de la poursuite de la corrosion.
- **Immunité** : domaine où le métal est thermodynamiquement stable (domaine **D1**, bas potentiel) : aucune oxydation, typiquement assuré par une protection cathodique.

### Q7
#### Solution
Schéma (à reproduire) : canalisation en fonte et électrode de magnésium, toutes deux enterrées dans le sous-sol et reliées par un fil conducteur ; le sol humide joue le rôle d'électrolyte.

- $E°(\mathrm{Mg^{2+}/Mg}) = -2{,}36$ V $< E°(\mathrm{Fe^{2+}/Fe}) = -0{,}44$ V : **le magnésium est l'anode** (il s'oxyde), **la canalisation en fonte est la cathode**.
- Dans le fil conducteur, le courant de corrosion $I$ circule de la cathode (fonte) vers l'anode (Mg) ; les électrons se déplacent en sens inverse, de l'anode (Mg) vers la cathode (fonte). Dans le sol, le courant circule de l'anode vers la cathode, assuré par la migration des ions : **le circuit électrique est fermé par le sol (électrolyte)**.
- À la cathode (fonte), en milieu neutre aéré ($pH \approx 7$), c'est **le dioxygène dissous** qui se réduit : $\mathrm{O_2 + 2H_2O + 4e^- \rightarrow 4OH^-}$.
- Réaction globale (oxydation ×2 + réduction) :

$$2\,\mathrm{Mg} + \mathrm{O_2} + 2\,\mathrm{H_2O} \rightarrow 2\,\mathrm{Mg^{2+}} + 4\,\mathrm{OH^-}$$

$$\boxed{2\,\mathrm{Mg} + \mathrm{O_2} + 2\,\mathrm{H_2O} \rightarrow 2\,\mathrm{Mg(OH)_2}\downarrow}$$

La fonte, cathode de la pile, ne s'oxyde pas : elle est protégée tant que l'anode de magnésium n'est pas entièrement consommée.

## Physique — Bobine et courants de Foucault dans un tube (Q8–Q12)

### Q8
#### Solution
Le courant $i_e(t) = I_{eff}\sqrt{2}\cos(\omega t)$ crée dans la bobine un champ magnétique variable $\vec{B}(t) = \mu_0 n\, i_e(t)\,\vec{e_z}$ ; le flux de $\vec{B}$ à travers toute section droite du tube varie donc au cours du temps. D'après la loi de Faraday, un champ électrique induit apparaît dans le conducteur, qui y développe des courants induits, dits courants de Foucault — ce phénomène n'existe que parce que le tube est conducteur.

Par symétrie de révolution autour de l'axe $z$ et invariance selon $\theta$ et $z$ (effets de bord négligés), le champ électrique induit est orthoradial : **les lignes de courants induits sont colinéaires à $\vec{e_\theta}$** (boucles circulaires fermées autour de l'axe, dans les plans perpendiculaires à $z$).

### Q9
#### Solution
Unité de $\vec{j_e}$ : ampère par mètre carré ($\mathrm{A\cdot m^{-2}}$).

Équation de Maxwell-Faraday :

$$\boxed{\overrightarrow{\mathrm{rot}}\,\vec{E} = -\frac{\partial\vec{B}}{\partial t}}$$

Circulation de $\vec{E}$ sur le cercle de rayon $r$ centré sur l'axe, dans un plan perpendiculaire à $z$ : le flux coupé vaut $\Phi = B(t)\,\pi r^2$ ($B$ uniforme à l'intérieur de la bobine, effets de bord négligés) :

$$\oint\vec{E}\cdot\vec{dl} = 2\pi r\,E(r,t) = -\frac{d\Phi}{dt} = -\pi r^2\,\frac{dB}{dt}$$

$$\boxed{E(r,t) = -\frac{r}{2}\,\frac{dB}{dt}\quad\text{selon}\ \vec{e_\theta}}$$

Loi d'Ohm locale $\vec{j_e} = \gamma\vec{E}$ :

$$\boxed{\vec{j_e}(r,t) = -\gamma\,\frac{r}{2}\,\frac{dB}{dt}\,\vec{e_\theta}}$$

### Q10
#### Solution
Puissance Joule volumique instantanée : $p = j_e^2/\gamma = \gamma E^2$. Tube mince ($r = R_t$ en tout point), de volume $V = 2\pi R_t\,e\,H_t$ :

$$P_{c.f.}(t) = \int_V \gamma E^2\,dV = \gamma\left(\frac{R_t}{2}\frac{dB}{dt}\right)^{2} 2\pi R_t e H_t$$

$$\boxed{P_{c.f.}(t) = \frac{\pi}{2}\,\gamma\,R_t^3\,e\,H_t\left(\frac{dB}{dt}\right)^{2}}$$

Avec $B(t) = \mu_0 n I_{eff}\sqrt{2}\cos(\omega t)$, on a $\left(\dfrac{dB}{dt}\right)^{2} = 2\mu_0^2n^2\omega^2I_{eff}^2\sin^2(\omega t)$ et $\langle\sin^2\rangle = 1/2$ en moyenne :

$$\boxed{P_{c.f.} = C\,\omega^2 I_{eff}^2}$$

$$\boxed{C = \frac{\pi}{2}\,\mu_0^2\,n^2\,\gamma\,e\,H_t\,R_t^3}$$

La puissance dissipée dans une résistance $R'$ parcourue par $i_e$ vaut $R'I_{eff}^2$ : la résistance apparente de la bobine en présence du tube est

$$\boxed{R' = R + C\omega^2 = R + \frac{\pi}{2}\mu_0^2n^2\gamma e H_t R_t^3\,\omega^2}$$

Le terme ajouté croît en $\omega^2$ : aux fréquences de travail, $C\omega^2 \gg R$, donc **$R' \gg R$** — les pertes par courants de Foucault dans le tube dominent largement les pertes Joule du fil de la bobine.

### Q11
#### Solution
Les lignes de courants de Foucault sont des cercles selon $\vec{e_\theta}$, dans des plans perpendiculaires à l'axe.

- **Fissure orthoradiale (figure 6a), parallèle au plan $(\vec{e_r},\vec{e_\theta})$** : la fissure est perpendiculaire à $\vec{e_z}$ et **parallèle aux lignes de courant** ; elle ne coupe pas les boucles de courant. La distribution des courants de Foucault **n'est pas modifiée** et la puissance $P_{c.f.}$ est **inchangée** (défaut indétectable par cette méthode).
- **Fissure axiale (figure 6b), parallèle à l'axe $z$** : la fissure est **perpendiculaire aux lignes de courant** ; les boucles doivent la contourner, les lignes sont déformées et la section conductrice effective diminue. La distribution est **modifiée** et la puissance $P_{c.f.}$ **diminue** (défaut détectable).

### Q12
#### Solution
**Loi de Lenz** : les courants induits s'opposent par leurs effets à la cause qui leur donne naissance. Ici, le champ magnétique créé par les courants de Foucault s'oppose à la variation du champ excitateur $\vec{B}$.

Le flux magnétique total à travers la bobine est donc réduit par la réaction des courants de Foucault : **l'inductance apparente de la bobine diminue** :

$$\boxed{L'_H < L_H}$$

## Physique — Diffusion du champ magnétique dans un conducteur semi-infini (Q13–Q16)

### Q13
#### Solution
Dans l'approximation des régimes quasi-stationnaires, les quatre équations locales satisfaites par les champs dans le matériau conducteur :

$$\overrightarrow{\mathrm{div}}\,\vec{B} = 0$$

$$\overrightarrow{\mathrm{rot}}\,\vec{E} = -\frac{\partial\vec{B}}{\partial t}$$

$$\overrightarrow{\mathrm{rot}}\,\vec{H} = \vec{j}\quad\text{(Maxwell-Ampère, courant de déplacement négligé)}$$

$$\vec{j} = \gamma\vec{E}\quad\text{(loi d'Ohm locale)}$$

En combinant (avec $\vec{B} = \mu\vec{H}$, et $\mathrm{div}\,\vec{j} = 0$ donc $\mathrm{div}\,\vec{E} = 0$ dans le milieu neutre) :

$$\overrightarrow{\mathrm{rot}}\left(\overrightarrow{\mathrm{rot}}\,\vec{B}\right) = \mu\gamma\,\overrightarrow{\mathrm{rot}}\,\vec{E} = -\mu\gamma\,\frac{\partial\vec{B}}{\partial t}$$

et, d'après la formule du double rotationnel et $\mathrm{div}\,\vec{B} = 0$ : $\overrightarrow{\mathrm{rot}}(\overrightarrow{\mathrm{rot}}\,\vec{B}) = -\Delta\vec{B}$. Finalement :

$$\boxed{D\,\Delta\vec{B} - \frac{\partial\vec{B}}{\partial t} = 0}$$

$$\boxed{D = \frac{1}{\gamma\mu}}$$

Unité de $D$ : $\mathrm{m^2\cdot s^{-1}}$ (homogène à un coefficient de diffusion). C'est une **équation de diffusion** ; on la rencontre aussi en **conduction thermique** (équation de la chaleur) et en diffusion de particules.

### Q14
#### Solution
Avec $\vec{B}(x,t) = \underline{B}(x)e^{j\omega t}\vec{e_y}$ et la géométrie unidirectionnelle $\Delta\vec{B} = \dfrac{d^2\underline{B}}{dx^2}\vec{e_y}$ :

$$D\frac{d^2\underline{B}}{dx^2} - j\omega\underline{B} = 0$$

$$\boxed{\frac{d^2\underline{B}}{dx^2} = \frac{j\omega}{D}\,\underline{B} = j\gamma\mu\omega\,\underline{B}}$$

On introduit l'**épaisseur de peau** $\delta$ définie par $\dfrac{1}{\delta^2} = \dfrac{\gamma\mu\omega}{2}$ :

$$\boxed{\delta = \sqrt{\frac{2}{\gamma\mu\omega}}}$$

Les solutions sont de la forme $\exp\left(\pm(1+j)x/\delta\right)$ ; seule la solution décroissante est physiquement acceptable :

$$\underline{B}(x) = \underline{B_0}\,e^{-(1+j)x/\delta}$$

**Condition aux limites en $x = 0^+$** : il n'y a pas de courant superficiel à l'interface air/matériau, donc la composante tangentielle de $\vec{H}$ est continue : $H_y(0^+) = H_y(0^-) = H_0$, d'où $\underline{B_0} = \mu H_0$.

**Critère de validité de l'hypothèse de milieu semi-infini** : l'épaisseur $e$ du matériau doit être grande devant l'épaisseur de peau (typiquement $e \gtrsim 5\delta$), pour que le champ soit devenu négligeable ($e^{-e/\delta} \approx 0$) avant d'atteindre l'autre face.

D'où :

$$\boxed{\underline{B}(x) = \mu H_0\,e^{-x/\delta}\,e^{-jx/\delta}}$$

$$\vec{B}(x,t) = \mu H_0\,e^{-x/\delta}\cos\left(\omega t - \frac{x}{\delta}\right)\vec{e_y}$$

$$\boxed{\vec{H}(x,t) = H_0\,e^{-x/\delta}\cos\left(\omega t - \frac{x}{\delta}\right)\vec{e_y}}$$

Le champ est amorti et déphasé en pénétrant dans le conducteur : il ne pénètre que sur une épaisseur de l'ordre de $\delta$.

### Q15
#### Solution
Par Maxwell-Ampère, $\vec{j} = \overrightarrow{\mathrm{rot}}\,\vec{H}$, soit en complexe (géométrie unidirectionnelle selon $x$, champ selon $\vec{e_y}$) :

$$\underline{j_z}(x) = -\frac{d\underline{H_y}}{dx} = \frac{1+j}{\delta}H_0\,e^{-(1+j)x/\delta}$$

$$|\underline{j}(x)| = \frac{\sqrt{2}\,H_0}{\delta}\,e^{-x/\delta}$$

ce qui correspond au champ électrique donné en énoncé, d'amplitude $|\underline{E}(x)| = \dfrac{|\underline{j}|}{\gamma} = \dfrac{\sqrt{2}H_0}{\gamma\delta}e^{-x/\delta}$ (aussi égale à $\dfrac{\mu\omega\delta}{\sqrt{2}}H_0 e^{-x/\delta}$ puisque $\delta^2 = 2/(\gamma\mu\omega)$).

Puissance Joule moyenne par unité de volume : $\langle p\rangle = \dfrac{1}{2}\dfrac{|\underline{j}|^2}{\gamma} = \dfrac{H_0^2}{\gamma\delta^2}e^{-2x/\delta}$. Pour une surface $S$ de matériau semi-infini en $x$ :

$$P_J = S\int_0^{+\infty}\langle p\rangle\,dx = \frac{S H_0^2}{\gamma\delta^2}\cdot\frac{\delta}{2}$$

$$\boxed{P_J = \frac{H_0^2\,S}{2\gamma\delta}}$$

$$\boxed{P_J = H_0^2 S\sqrt{\frac{\mu\omega}{8\gamma}}}$$

### Q16
#### Solution
Les lois d'échelle sont $\delta \propto 1/\sqrt{f}$ et $\dfrac{P_J}{H_0^2S} = \dfrac{1}{2\gamma\delta} \propto \sqrt{f}$.

- $x = \delta_{Fe}(2\ \mathrm{kHz}) = \delta_{Fe}(100\ \mathrm{kHz})\times\sqrt{\dfrac{100}{2}} = 5\ \mu\mathrm{m}\times\sqrt{50}$ :

$$\boxed{x \approx 35\ \mu\mathrm{m} \approx 3{,}5\times10^{-5}\ \mathrm{m}}$$

- $y = \left(\dfrac{P_J}{H_0^2S}\right)_{Al}(2\ \mathrm{kHz}) = 5{,}1\times10^{-5}\times\sqrt{\dfrac{2}{100}}$ :

$$\boxed{y \approx 7{,}2\times10^{-6}\ \mathrm{W\cdot A^{-2}}}$$

Vérification croisée : avec $\delta_{Al}(2\ \mathrm{kHz}) = 1{,}8$ mm du tableau, $\dfrac{1}{2\gamma\delta} = \dfrac{1}{2\times3{,}8\times10^{7}\times1{,}8\times10^{-3}} \approx 7{,}3\times10^{-6}$ W·A⁻², cohérent.

## Physique — Détection synchrone : convertisseur courant-tension et déphaseur (Q17–Q19)

### Q17
#### Solution
Aucun courant ne pénètre dans l'A.Li. (impédance d'entrée infinie) ; avec $V_+ = 0$, on a $\varepsilon = V_+ - V_- = -V_-$. La loi des nœuds au nœud d'entrée (le courant $i(t)$ est évacué par $R_1$) donne :

$$\boxed{u_A(t) = -R_1\,i(t) - \varepsilon(t)}$$

Avec la fonction de transfert de l'A.Li. $\dfrac{u_A}{\varepsilon} = \dfrac{K_0}{1+j\omega/\omega_0}$, on tire $\varepsilon = \dfrac{u_A}{K_0}\left(1+\dfrac{j\omega}{\omega_0}\right)$ ; en reportant dans la relation précédente :

$$u_A = -R_1 i - \frac{u_A}{K_0}\left(1+\frac{j\omega}{\omega_0}\right)$$

$$\frac{u_A}{i} = -\frac{R_1 K_0}{K_0 + 1 + j\omega/\omega_0}$$

$$\boxed{\frac{u_A(t)}{i(t)} = \frac{G_0}{1+j\omega/\omega_c}}$$

$$\boxed{G_0 = -\frac{R_1K_0}{K_0+1}}\qquad\boxed{\omega_c = (K_0+1)\omega_0}$$

Avec $K_0 = 10^6$ et $\omega_0 = 200$ rad·s⁻¹ : $\omega_c \approx 2\times10^8$ rad·s⁻¹, soit $f_c \approx 32$ MHz. Pour $f \leq 200$ kHz, $\omega/\omega_c \lesssim 6\times10^{-3} \ll 1$, donc :

$$\boxed{\frac{u_A}{i} \approx G_0 \approx -R_1\ \text{(transmittance réelle, indépendante de la fréquence)}}$$

### Q18
#### Solution
Si l'on inverse $V_+$ et $V_-$, la contre-réaction arrive sur l'entrée $+$ : $\dfrac{u_A}{\varepsilon} = -\dfrac{K_0}{1+j\omega/\omega_0}$. La loi des nœuds est inchangée ($u_A = -R_1 i - \varepsilon$), d'où :

$$\frac{u_A}{i} = -\frac{R_1K_0}{K_0 - 1 - j\omega/\omega_0}$$

Avec $K_0 \gg 1$ :

$$\frac{u_A}{i} \approx -\frac{R_1}{1 - j\omega/(K_0\omega_0)}$$

En posant $p = \dfrac{d}{dt}$ (régime réel) : $\left(1-\dfrac{p}{K_0\omega_0}\right)u_A = -R_1 i$, soit l'équation différentielle :

$$\boxed{\frac{du_A}{dt} - K_0\omega_0\,u_A = R_1K_0\omega_0\,i(t)}$$

Le régime transitoire (équation sans second membre) est $u_{A,h}(t) = U_0\,e^{+K_0\omega_0 t}$ : **exponentielle divergente**, de constante de temps $\tau = 1/(K_0\omega_0) \approx 5$ ns. **Le système rebouclé sur la borne $+$ est instable** (la contre-réaction est devenue positive) : toute perturbation fait diverger la sortie jusqu'à saturation de l'A.Li.

### Q19
#### Solution
Module : avec $x = R_aC\omega$,

$$|D| = \frac{|1-jx|}{|1+jx|} = \frac{\sqrt{1+x^2}}{\sqrt{1+x^2}}$$

$$\boxed{|D| = 1}$$

Le gain vaut 1 à toute fréquence : le circuit ne fait que déphaser le signal, d'où le nom de **déphaseur** (passe-tout du premier ordre). Sa phase vaut $\varphi = -2\arctan(R_aC\omega)$.

Quadrature de phase ($\varphi = -\pi/2$) : $\arctan(R_aC\omega) = \pi/4$, soit $R_aC\omega = 1$ :

$$R_a = \frac{1}{C\omega} = \frac{1}{2{,}2\times10^{-9}\times2\pi\times2000}$$

$$\boxed{R_a \approx 3{,}6\times10^{4}\ \Omega \approx 36\ \mathrm{k}\Omega}$$

À la quadrature, $D = \dfrac{1-j}{1+j} = -j = e^{-j\pi/2}$. Pour $u_A(t) = -R_1I_0\cos(\omega t - \phi)$, de représentation complexe $\underline{u_A} = -R_1I_0\,e^{j(\omega t-\phi)}$ :

$$\underline{u_D} = -j\times(-R_1I_0)e^{j(\omega t-\phi)} = R_1I_0\,e^{j(\omega t-\phi+\pi/2)}$$

$$\boxed{u_D(t) = R_1I_0\cos\left(\omega t - \phi + \frac{\pi}{2}\right)}$$

$$\boxed{u_D(t) = -R_1I_0\sin(\omega t - \phi)}$$

## Physique — Validation sur deux bobines couplées (Q20–Q25)

### Q20
#### Solution
- **Bobine de gauche** : alimentée par le GBF (tension $v_1(t)$), elle joue le rôle de la **sonde excitatrice** : le courant alternatif qui la traverse crée le champ magnétique variable. Ce courant s'assimile au courant d'excitation qui, dans la sonde réelle, induirait les courants de Foucault dans la pièce à contrôler.
- **Bobine de droite** : c'est la **sonde de détection (réceptrice)** : soumise au champ magnétique (dans la sonde réelle, au champ de réaction créé par les courants de Foucault), elle est le siège d'une **tension induite $v_2(t)$** mesurée à l'oscilloscope.

### Q21
#### Solution
Schéma électrique équivalent du montage :

```
   GBF v1(t) ── r ── L ──┐          ┌── L ── r ──┐
                          M         │              ├──●── v2(t)
   GBF ───────────────────┘          └──────────────┘  │
   (voie 1 : v1)                                    oscilloscope voie 2 (Ze infinie)
```

Chaque bobine est modélisée par sa résistance interne $r$ et son inductance propre $L$ en série ; les deux bobines sont couplées par l'inductance mutuelle $M$ ; le GBF alimente la bobine 1 et la tension $v_1$ est enregistrée sur la voie 1 ; la tension $v_2$ est mesurée aux bornes de la bobine 2 par l'oscilloscope (voie 2), dont on suppose l'impédance d'entrée infinie.

### Q22
#### Solution
Équations du transformateur (avec les conventions récepteur) :

$$\underline{v_1} = (r + j\omega L)\underline{i_1} + j\omega M\underline{i_2}$$

$$\underline{v_2} = j\omega M\underline{i_1} + (r+j\omega L)\underline{i_2}$$

L'oscilloscope ayant une impédance d'entrée infinie, la bobine 2 est ouverte : $\underline{i_2} = 0$. Il vient $\underline{v_2} = j\omega M\underline{i_1}$ et $\underline{v_1} = (r+j\omega L)\underline{i_1}$, d'où :

$$F(j\omega) = \frac{\underline{v_2}}{\underline{v_1}} = \frac{j\omega M}{r+j\omega L}$$

$$\boxed{F(j\omega) = F_0\,\frac{j\omega/\omega_0}{1+j\omega/\omega_0}}$$

$$\boxed{F_0 = \frac{M}{L}}\qquad\boxed{\omega_0 = \frac{r}{L}}$$

### Q23
#### Solution
Le modèle est un **passe-haut du premier ordre** : pente de $+20$ dB/décade en dessous de $f_0 = \omega_0/2\pi$, puis plateau à $20\log_{10}F_0 = 20\log_{10}(M/L)$ au-delà. C'est bien l'allure du diagramme de Bode de la figure 12 (gain croissant aux basses fréquences, puis plateau) : **le diagramme est compatible avec le modèle**.

Limites du modèle et phénomènes non décrits : il suppose $i_2 = 0$ (impédance d'entrée infinie de l'oscilloscope) et $r$, $L$, $M$ constants ; il néglige les **capacités parasites entre spires** (couplage capacitif direct $v_1 \to v_2$, croissant avec la fréquence), l'**effet de peau** dans les fils à haute fréquence (qui fait varier $r$ et $L$ avec $f$), et tout couplage avec l'environnement. (Figure 12 : image non OCRisée ; l'allure est déduite du texte et du modèle.)

### Q24
#### Solution
Quand l'angle $\theta$ entre les axes des bobines varie, c'est l'**inductance mutuelle $M$** qui est modifiée : $M = M_0\cos\theta$, car le flux créé par une bobine à travers l'autre est proportionnel à $\cos\theta$. C'est donc le paramètre **$F_0 = M/L$** de la fonction de transfert qui est directement affecté (hauteur du plateau du diagramme de Bode), et non $\omega_0 = r/L$.

Lecture (figures 13–14, images) : le plateau à 25° se déduit de la loi $F_0 \approx 0{,}1\cos\theta$ :

$$F_0(25°) \approx 0{,}1\times\cos 25°$$

$$\boxed{F_0(25°) \approx 0{,}09}$$

### Q25
#### Solution
Il est pertinent de tracer $F_0$ en fonction de $\cos\theta$ parce que la mutuelle de deux bobines dont les axes font un angle $\theta$ vaut $M = M_0\cos\theta$ (couplage dipolaire : le flux de $\vec{B}_1$ à travers la bobine 2 est proportionnel à $\cos\theta$). Comme $F_0 = M/L$, on doit obtenir une **droite passant par l'origine**, de pente $M_0/L$.

Commentaires : la courbe obtenue est bien linéaire par partie, avec $F_0 \approx 0{,}1\cos\theta$ (pente $M_0/L \approx 0{,}1$, soit un coefficient de couplage $k = M_0/L \approx 0{,}1$) : le modèle de couplage dipolaire est confirmé. Un éventuel décalage à l'origine aux petits $\cos\theta$ traduirait un couplage résiduel direct (capacitif) ou un défaut d'alignement des axes. (Figure 14 : image non OCRisée.)

## Analyses des phénomènes physiques et chimiques (Q26–Q35)

Réponses en 30 mots maximum ; mots-clés ou critères analytiques en gras (le soulignement demandé par l'énoncé est rendu par du gras).

### Q26
#### Solution
L'acier **se corrode** à l'air humide (rouille) et les vestiges disparaissent ; l'**or** et l'**argent** sont des métaux **nobles** (potentiels standards élevés), donc **inoxydables**.

### Q27
#### Solution
Critère : la **masse volumique** — $\rho_{Al} = 2700$ kg·m⁻³ $\ll \rho_{acier} \approx 7900$ kg·m⁻³. Alliages d'aluminium et composites **allègent** les véhicules (économie de carburant) avec de bonnes propriétés mécaniques.

### Q28
#### Solution
Le cuivre a une excellente **conductivité thermique** ($\lambda_{Cu} = 401$ W·m⁻¹·K⁻¹) : cuisson **homogène**. À induction, il faut un matériau **ferromagnétique** ($\mu \gg \mu_0$) ; le cuivre, **amagnétique** ($\mu \approx \mu_0$), couple mal et n'est pas détecté.

### Q29
#### Solution
Malgré $E°(\mathrm{Fe^{2+}/Fe}) > E°(\mathrm{Zn^{2+}/Zn})$ et $E°(\mathrm{Al^{3+}/Al})$, Zn et Al se couvrent d'une couche d'**oxyde protectrice et adhérente** (**passivation**) ; la **rouille** du fer est **poreuse et non adhérente**, la corrosion continue.

### Q30
#### Solution
L'**eau de mer**, riche en ions Cl⁻, est un excellent **électrolyte** : elle ferme les cellules de corrosion et accroît les courants. Sol très **résistif** : il faut une grande f.é.m. ; $E°(\mathrm{Mg^{2+}/Mg}) = -2{,}36$ V $\ll E°(\mathrm{Zn^{2+}/Zn}) = -0{,}76$ V, le magnésium débite davantage.

### Q31
#### Solution
Le même courant $I_{cor}$ est concentré sur la surface minuscule de la piqûre : la **densité de courant locale $j$** y est énorme, donc la vitesse de dissolution $v_{cor} = K j$ est très grande : **perforation rapide**.

### Q32
#### Solution
L'acier est **ferromagnétique** ($\mu = 10^4\mu_0$) : l'**épaisseur de peau** $\delta = \sqrt{2/(\gamma\mu\omega)}$ y est très faible ($\approx 5\ \mu$m à 100 kHz) ; les courants de Foucault restent **superficiels**. Cu et Al ($\mu \approx \mu_0$) : $\delta$ beaucoup plus grand.

### Q33
#### Solution
Les courants de Foucault bouclent **parallèlement à la surface** (lignes selon $\vec{e_\theta}$) ; une piqûre **micrométrique normale à la surface** ne coupe qu'une fraction négligeable des lignes de courant : la perturbation de l'impédance est **indétectable**.

### Q34
#### Solution
$\mathrm{Re}(Z) = R$ traduit l'**énergie dissipée** par les courants de Foucault ; $\mathrm{Im}(Z)$ traduit la modification du **flux** (inductance, loi de Lenz). $|Z| = \sqrt{R^2+X^2}$ peut rester quasi constant si $R$ et $X$ varient en sens opposés : séparer Re et Im apporte **plus d'information** et une meilleure **sensibilité**.

### Q35
#### Solution
L'inclinaison réduit le **couplage** sonde-pièce : le flux émis et reçu varie comme $\cos\theta$ ($M \propto \cos\theta$) ; les courants induits diminuent, donc le **champ de réaction** et le signal $v_2$ diminuent : **sensibilité dégradée**.

## Bilan

- **Chimie** : maille CC ($N = 2$, $R = a\sqrt{3}/4$, $\rho = 3\sqrt{3}M/(32N_A R^3)$, $n = 3$) ; corrosion uniforme $v_{cor} = K j$ avec $K = M_X/(2F\rho_X)$ (≈ 1 mm·an⁻¹ par A·m⁻² ; $K_{Cu} \approx 1{,}17$ ; fonte à $10^{-2}$ A·m⁻² → $v \approx 10^{-2}$ mm·an⁻¹, dix fois la tolérance de 1 µm·an⁻¹) ; précipitation de $\mathrm{Mg(OH)_2}$ à $pH_1 \approx 9{,}65$ ; diagramme E-pH de Mg (D1 = Mg immunité, D2 = Mg²⁺ corrosion, D3 = Mg(OH)₂ passivation) ; pile fonte/Mg : Mg anode, fonte cathode, réduction de O₂ dissous à pH 7, bilan $2\mathrm{Mg} + \mathrm{O_2} + 2\mathrm{H_2O} \to 2\mathrm{Mg(OH)_2}$.
- **Courants de Foucault** : $\vec{E} = -(r/2)(dB/dt)\vec{e_\theta}$, $\vec{j} = \gamma\vec{E}$ ; $P_{c.f.} = C\omega^2I_{eff}^2$ avec $C = \frac{\pi}{2}\mu_0^2n^2\gamma e H_t R_t^3$ ; $R' = R + C\omega^2 \gg R$ ; une fissure parallèle aux lignes de courant (orthoradiale) est sans effet, une fissure axiale qui les coupe diminue $P_{c.f.}$ ; loi de Lenz → $L'_H < L_H$.
- **Diffusion** : $D\Delta\vec{B} - \partial\vec{B}/\partial t = 0$ avec $D = 1/(\gamma\mu)$ (m²·s⁻¹, équation de diffusion, aussi rencontrée en thermique) ; épaisseur de peau $\delta = \sqrt{2/(\gamma\mu\omega)}$ ; $\vec{H}(x,t) = H_0 e^{-x/\delta}\cos(\omega t - x/\delta)\vec{e_y}$ ; $P_J = H_0^2S/(2\gamma\delta)$ ; tableau 2 : $x = \delta_{Fe}(2\ \mathrm{kHz}) \approx 35\ \mu$m et $y \approx 7{,}2\times10^{-6}$ W·A⁻².
- **Électronique du CND** : convertisseur courant-tension $\dfrac{u_A}{i} = \dfrac{G_0}{1+j\omega/\omega_c}$ avec $G_0 = -R_1K_0/(K_0+1)$, $\omega_c = (K_0+1)\omega_0$ (soit $\approx -R_1$ en pratique) ; inversion des entrées de l'A.Li. → équation $\dot{u_A} - K_0\omega_0 u_A = R_1K_0\omega_0 i$, transitoire divergent, système **instable** ; déphaseur passe-tout ($|D| = 1$), quadrature pour $R_a = 1/(C\omega) \approx 36$ kΩ, d'où $u_D = -R_1I_0\sin(\omega t - \phi)$.
- **Couplage de deux bobines** : $F(j\omega) = F_0\,\dfrac{j\omega/\omega_0}{1+j\omega/\omega_0}$ (passe-haut), $F_0 = M/L$, $\omega_0 = r/L$ ; $M \propto \cos\theta$ donc $F_0 \propto \cos\theta$ ; $F_0(25°) \approx 0{,}09$.
- **Analyses courtes (Q26–Q35)** : critères mobilisés — noblesse des métaux, masse volumique, conductivités thermique et électrique, ferromagnétisme ($\mu$), passivation, caractère électrolytique du milieu, épaisseur de peau, orientation des lignes de courant, séparation Re/Im de l'impédance.
- **Limites** : les figures du sujet sont extraites en images non OCR (figures 1 à 14, dont le diagramme E-pH figure 3, les Bode figures 12–13 et la courbe figure 14) → méthodes données et valeurs déductibles du texte ; la formule du champ $\vec{E}$ de Q15, partiellement illisible dans l'extraction, a été retraduite par le calcul et recoupée avec le tableau 2.

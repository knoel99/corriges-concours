# CCINP PC — Physique 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique de Physique du concours CCINP, filière PC, session 2021 (épreuve PC2P, durée 4 h, calculatrices autorisées). Le sujet, intitulé « De la physique dans le vivant », est un problème constitué de **trois parties indépendantes**, réparties environ 30 % / 30 % / 40 %, comprenant **41 questions** :

- **Partie I — Le gecko (Q1–Q9)** : interactions entre molécules polaires (dipôle rigide, potentiel et champ dipolaires, énergie d'interaction, force de Van der Waals moyenne de Keesom), puis force d'adhérence d'un gecko au plafond modélisée par la force de Van der Waals entre deux plans infinis (constante de Hamaker) et freinage sur une paroi verticale ;
- **Partie II — Le manchot empereur (Q10–Q21)** : généralités sur la conduction thermique radiale dans un conducteur cylindrique (loi de Fourier, bilan sur une couronne, résistance thermique), puis bilan thermique complet d'un manchot modélisé par un cylindre multicouche (graisse, air, plumes) échangeant avec l'air par conducto-convection et rayonnement, et discussion des mesures de thermorégulation sociale ;
- **Partie III — La feuille de lotus (Q22–Q41)** : mesure d'une tension superficielle par la surpression d'une bulle (loi de Laplace, manomètre à eau), mesure interférométrique d'un angle de contact (franges d'égale épaisseur), puis écoulement de Poiseuille plan avec glissement aux parois (conditions de Navier, longueur de glissement, débit, résistance hydraulique).

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures 1 à 9 sont des images sans texte. Toutes les données chiffrées nécessaires figurent dans le texte (notamment le tableau 2 des rayons d'anneaux) et les géométries utiles (dipôle, calotte sphérique, canal plan) sont décrites dans l'énoncé ou déductibles ; aucune valeur non déductible n'est inventée.

## Partie I — Le gecko

**I.1 — Interactions entre molécules polaires.**

### Q1
#### Solution
Dans la molécule HCl, la liaison H–Cl est covalente polarisée : le chlore, plus électronégatif que l'hydrogène, attire le doublet de liaison. La molécule porte donc une charge partielle +δ sur H et −δ sur Cl : le barycentre des charges positives et celui des charges négatives sont distincts, ce qui crée un **moment dipolaire permanent**.

Avec les charges +q en P et −q en N, distantes de a = PN :

$$\boxed{\vec{p_1} = q\,\overrightarrow{NP} = qa\,\vec{u_z} \qquad (p_1 = qa)}$$

### Q2
#### Solution
Le potentiel créé en M par les deux charges ponctuelles est $V_1(M) = \frac{q}{4\pi\varepsilon_0}\left(\frac{1}{MP} - \frac{1}{MN}\right)$. Dans l'**approximation dipolaire** $r \gg a$ (distance grande devant la taille du dipôle), on développe au premier ordre en $a/r$ :

$$V_1(M) = \frac{\vec{p_1}\cdot\vec{u_r}}{4\pi\varepsilon_0 r^2}$$

$$\boxed{V_1(M) = \frac{p_1\cos\theta}{4\pi\varepsilon_0 r^2}}$$

### Q3
#### Solution
$\vec{E_1} = -\overrightarrow{\mathrm{grad}}\,V_1$, avec en coordonnées sphériques $\overrightarrow{\mathrm{grad}}\,U = \frac{\partial U}{\partial r}\vec{u_r} + \frac{1}{r}\frac{\partial U}{\partial\theta}\vec{u_\theta}$ (formule du gradient donnée dans l'énoncé) :

$$E_{1r} = -\frac{\partial V_1}{\partial r} = \frac{2p_1\cos\theta}{4\pi\varepsilon_0 r^3}$$

$$E_{1\theta} = -\frac{1}{r}\frac{\partial V_1}{\partial\theta} = \frac{p_1\sin\theta}{4\pi\varepsilon_0 r^3}$$

$$\boxed{\vec{E_1}(M) = \frac{p_1}{4\pi\varepsilon_0 r^3}\left(2\cos\theta\,\vec{u_r} + \sin\theta\,\vec{u_\theta}\right)}$$

### Q4
#### Solution
En $\theta = 0$, le champ de Q3 est $\vec{E_1}(M) = \frac{2p_1}{4\pi\varepsilon_0 r^3}\vec{u_z}$ : il est porté par l'axe $(O,\vec{u_z})$. Le couple $\vec{\Gamma} = \vec{p_2}\wedge\vec{E_1}(M)$ tend à aligner $\vec{p_2}$ sur $\vec{E_1}$ (il ramène l'angle α vers 0). L'équilibre **stable** est le minimum de l'énergie d'interaction $\mathcal{E}_{12} = -\vec{p_2}\cdot\vec{E_1}$ :

$$\boxed{\text{À l'équilibre stable, } \vec{p_2} \text{ est aligné avec } \vec{E_1} \text{ (} \alpha = 0 \text{), même sens}}$$

### Q5
#### Solution
Moments alignés sur l'axe ($\theta = 0$) :

$$\mathcal{E}_{12} = -\vec{p_2}\cdot\vec{E_1}(M) = -\frac{2p^2}{4\pi\varepsilon_0 r^3}$$

Avec $p = 1\ \text{D} = 3{,}33\times10^{-30}$ C·m et $r = 0{,}5\ \text{nm} = 5\times10^{-10}$ m :

$$\mathcal{E}_{12} = -\frac{2\times(3{,}33\times10^{-30})^2}{4\pi\times8{,}85\times10^{-12}\times(5\times10^{-10})^3} \approx -1{,}6\times10^{-21}\ \text{J}$$

$$k_BT = 1{,}38\times10^{-23}\times293 \approx 4{,}0\times10^{-21}\ \text{J}$$

$$\boxed{\frac{|\mathcal{E}_{12}|}{k_BT} \approx 0{,}4}$$

**Conclusion** : l'énergie d'interaction est du même ordre de grandeur que l'énergie d'agitation thermique (un peu inférieure) : l'alignement est énergétiquement favorisé, mais les orientations fluctuent à température ambiante.

### Q6
#### Solution
$$C_K = \frac{1}{k_BT}\left(\frac{p^2}{2\pi\varepsilon_0}\right)^2 = \frac{1}{4{,}04\times10^{-21}}\left(\frac{1{,}11\times10^{-59}}{5{,}56\times10^{-11}}\right)^2 \approx 9{,}8\times10^{-78}\ \text{J·m}^6$$

$$\boxed{C_K \sim 10^{-77}\ \text{J·m}^6}$$

La force dérive de $\mathcal{E}_{12} = -C_K/r^6$, qui ne dépend que de r :

$$\vec{F}_{1/2} = -\overrightarrow{\mathrm{grad}}\,\mathcal{E}_{12} = -\frac{d\mathcal{E}_{12}}{dr}\vec{u_r}$$

$$\boxed{\vec{F}_{1/2} = -\frac{6C_K}{r^7}\vec{u_r}}$$

Comme $C_K > 0$, la force est dirigée selon $-\vec{u_r}$, c'est-à-dire vers l'autre molécule : **la force est attractive**.

**I.2 — Calcul de la force d'adhérence du gecko au plafond.**

### Q7
#### Solution
$f(D)$ est une force surfacique : $[f] = \mathrm{N\cdot m^{-2}}$. De $f(D) = \frac{A}{6\pi D^3}$ :

$$[A] = [f]\,[D^3] = \mathrm{N\cdot m^{-2}\cdot m^3} = \mathrm{N\cdot m}$$

$$\boxed{A \text{ est homogène à une énergie (exprimée en joules)}}$$

### Q8
#### Solution
Poids du gecko : $mg = 0{,}050\times9{,}81 \approx 0{,}49$ N.

Force surfacique à $D = 1$ nm, avec $A = 10^{-19}$ J :

$$f(D) = \frac{A}{6\pi D^3} = \frac{10^{-19}}{6\pi\times10^{-27}} \approx 5{,}3\times10^{6}\ \text{N·m}^{-2}$$

Une spatule est un carré de côté 0,2 μm, d'aire $s = (2\times10^{-7})^2 = 4\times10^{-14}$ m² ; force par spatule :

$$f_{\text{spatule}} = f(D)\,s \approx 2{,}1\times10^{-7}\ \text{N}$$

Force par sétule (500 spatules en moyenne) : $f_{\text{sétule}} \approx 1{,}06\times10^{-4}$ N. Nombre de sétules nécessaires pour soutenir le poids :

$$N_{\text{nécessaires}} = \frac{mg}{f_{\text{sétule}}} \approx \frac{0{,}49}{1{,}06\times10^{-4}} \approx 4{,}6\times10^{3}$$

$$\boxed{\frac{N_{\text{nécessaires}}}{N_{\text{total}}} = \frac{4{,}6\times10^{3}}{6\times10^{6}} \approx 7{,}7\times10^{-4} \approx 0{,}08\ \%}$$

Ce pourcentage (ordre de grandeur $10^{-2}\ \%$) est du même ordre que les 0,04 % mesurés par l'équipe de Kellar Autumn : **oui, les facultés d'adhérence du gecko sont bien imputables aux interactions de Van der Waals**. Le gecko mobilise néanmoins beaucoup plus de sétules que le minimum statique, comme marge de sécurité face aux sollicitations dynamiques (déplacements à plusieurs m/s, accélérations, chocs), à la rugosité des surfaces réelles, et pour pouvoir se détacher puis se rattacher rapidement.

### Q9
#### Solution
**Notations** : $m = 50$ g, $h = 10$ cm, force de cisaillement mobilisée $F = 50\ \% \times 10\ \text{N} = 5$ N.

**Hypothèses** : chute libre verticale sans frottement de l'air ; au rattrapage, la patte exerce sur le mur une force de cisaillement constante $F$ opposée au glissement, le poids continuant de s'appliquer pendant le freinage.

Vitesse à la prise de contact sur la paroi verticale :

$$v = \sqrt{2gh} = \sqrt{2\times9{,}81\times0{,}10} \approx 1{,}4\ \text{m·s}^{-1}$$

Théorème de l'énergie cinétique pendant le freinage sur la distance $d$ (le poids travaille selon le déplacement, le cisaillement en sens inverse) :

$$(mg - F)\,d = -\frac{1}{2}mv^2 = -mgh$$

$$d = \frac{mgh}{F - mg} = \frac{0{,}050\times9{,}81\times0{,}10}{5 - 0{,}49} \approx 1{,}1\times10^{-2}\ \text{m}$$

$$\boxed{d \approx 1\ \text{cm}}$$

(En négligeant le poids devant $F$ : $d = mgh/F \approx 9{,}8$ mm, même ordre de grandeur.)

## Partie II — Le manchot empereur

**II.1 — Généralités.**

### Q10
#### Solution
$\vec{j}_{th}$ est le vecteur densité de courant thermique : sa norme représente la **puissance thermique qui traverse, par unité de temps, l'unité de surface perpendiculaire à la direction du flux** (densité surfacique de flux thermique).

$$\boxed{\lVert\vec{j}_{th}\rVert \text{ s'exprime en } \mathrm{W\cdot m^{-2}}}$$

### Q11
#### Solution
Loi de Fourier : $\vec{j}_{th} = -\lambda\overrightarrow{\mathrm{grad}}\,T$. Comme $T = T(\rho)$ seul :

$$\boxed{\vec{j}_{th} = -\lambda\frac{dT}{d\rho}\vec{u_\rho}}$$

Le signe moins traduit le sens spontané du transfert : la chaleur diffuse des zones chaudes vers les zones froides, c'est-à-dire dans le sens des températures décroissantes, opposé à $\overrightarrow{\mathrm{grad}}\,T$.

### Q12
#### Solution
Bilan thermique entre $t$ et $t+dt$ pour la couronne cylindrique de rayons $\rho$ et $\rho+d\rho$, de longueur $\ell$ : en régime stationnaire et en l'absence de source, l'énergie interne est constante, donc le flux entrant égale le flux sortant ; le flux thermique $\Phi(\rho) = j_{th}(\rho)\,2\pi\rho\ell$ est **conservé** :

$$\Phi = -\lambda\frac{dT}{d\rho}\,2\pi\rho\ell = \text{constante}$$

$$\frac{dT}{d\rho} = -\frac{\Phi}{2\pi\lambda\ell}\frac{1}{\rho}$$

Intégration entre $R_1$ (où $T = T_1$) et $\rho$ :

$$T(\rho) - T_1 = -\frac{\Phi}{2\pi\lambda\ell}\ln\frac{\rho}{R_1}$$

Entre $R_1$ et $R_2$ : $T_2 - T_1 = -\frac{\Phi}{2\pi\lambda\ell}\ln\frac{R_2}{R_1}$, ce qui donne le flux, puis en reportant :

$$\boxed{T(\rho) = \frac{T_1 - T_2}{\ln(R_1/R_2)}\ln\frac{\rho}{R_1} + T_1}$$

### Q13
#### Solution
Par analogie avec la loi d'Ohm électrique, on définit la résistance thermique par $R_{th} = (T_1 - T_2)/\Phi$ (en K/W). D'après Q12 :

$$\boxed{R_{th} = \frac{1}{2\pi\lambda\ell}\ln\frac{R_2}{R_1}}$$

### Q14
#### Solution
Manchot supposé constitué d'eau : $V = \frac{m}{\rho_e} = \frac{30}{1{,}00\times10^{3}} = 3{,}0\times10^{-2}$ m³. Pour un cylindre de rayon R et de longueur $\ell = 1{,}2$ m, $V = \pi R^2\ell$ :

$$R = \sqrt{\frac{V}{\pi\ell}} = \sqrt{\frac{3{,}0\times10^{-2}}{\pi\times1{,}2}} \approx 8{,}9\times10^{-2}\ \text{m}$$

$$\boxed{R \approx 9\ \text{cm}, \text{ soit l'ordre de grandeur } 10\ \text{cm}}$$

**II.2 — Détermination du métabolisme d'un manchot.**

### Q15
#### Solution
En régime stationnaire, la température interne $T_i$ est constante, donc l'énergie interne du manchot est constante : toute la puissance fournie par le métabolisme est évacuée vers l'extérieur :

$$\boxed{\Phi_{th} = \Pi_m}$$

### Q16
#### Solution
Les trois couches (graisse, air du duvet, plumes) sont traversées successivement par le **même flux radial** : les résistances thermiques sont **en série** :

$$R_{th,1} = \sum_{i} \frac{\ln(R_{i+1}/R_i)}{2\pi\lambda_i\ell}$$

Avec $R_0 = 0{,}10$ m, $e_g = 2{,}0$ cm, $e_a = 1{,}0$ cm, $e_p = 2{,}0$ cm (rayons 0,12 ; 0,13 ; 0,15 m) et $\ell = 1{,}2$ m :

$$R_{th,g} = \frac{\ln(0{,}12/0{,}10)}{2\pi\times0{,}20\times1{,}2} \approx 0{,}121\ \text{K/W}$$

$$R_{th,a} = \frac{\ln(0{,}13/0{,}12)}{2\pi\times0{,}026\times1{,}2} \approx 0{,}408\ \text{K/W}$$

$$R_{th,p} = \frac{\ln(0{,}15/0{,}13)}{2\pi\times0{,}035\times1{,}2} \approx 0{,}542\ \text{K/W}$$

$$\boxed{R_{th,1} = R_{th,g} + R_{th,a} + R_{th,p} \approx 1{,}07\ \text{K/W}}$$

### Q17
#### Solution
Le flux conducto-convectif total à travers la surface latérale $S$ vaut $\Phi_{cc} = h(T_p - T_e)\,S$. Par définition $R_{th,cc} = (T_p - T_e)/\Phi_{cc}$ :

$$\boxed{R_{th,cc} = \frac{1}{hS}}$$

### Q18
#### Solution
Le flux radiatif total émis par la surface latérale est $\Phi_r = \phi_r S = 4\sigma T_e^3(T_p - T_e)S$, d'où :

$$\boxed{R_r = \frac{1}{4\sigma T_e^3 S}}$$

### Q19
#### Solution
Les transferts conducto-convectif et radiatif s'effectuent **en parallèle** entre la face extérieure du plumage ($T_p$) et l'air extérieur ($T_e$) : même différence de température, les flux s'ajoutent :

$$\frac{1}{R_{th,2}} = \frac{1}{R_{th,cc}} + \frac{1}{R_r} = hS + 4\sigma T_e^3 S$$

$$\boxed{R_{th,2} = \frac{1}{S\,(h + 4\sigma T_e^3)}}$$

Application numérique : $S = 2\pi R\ell = 2\pi\times0{,}10\times1{,}2 \approx 0{,}754$ m² ; $T_e = -17\ °C = 256$ K ; $h = 5{,}7 + 3{,}5\times5{,}0 = 23{,}2$ W·m⁻²·K⁻¹.

$$4\sigma T_e^3 = 4\times5{,}67\times10^{-8}\times256^3 \approx 3{,}8\ \text{W·m}^{-2}\text{·K}^{-1}$$

$$R_{th,2} = \frac{1}{0{,}754\times(23{,}2+3{,}8)} \approx 4{,}9\times10^{-2}\ \text{K/W}$$

$$\boxed{R_{th,2} \approx 0{,}049\ \text{K/W}}$$

### Q20
#### Solution
Le flux traverse d'abord les couches du manchot ($R_{th,1}$), puis l'interface surface/air ($R_{th,2}$) : association **en série**, même flux :

$$R_{th,tot} = R_{th,1} + R_{th,2} \approx 1{,}07 + 0{,}049 \approx 1{,}12\ \text{K/W}$$

$$\Pi_m = \Phi_{th} = \frac{T_i - T_e}{R_{th,tot}} = \frac{37{,}7-(-17)}{1{,}12} = \frac{54{,}7}{1{,}12}$$

$$\boxed{\Pi_m \approx 49\ \text{W} \sim 50\ \text{W}}$$

### Q21
#### Solution
La modélisation prévoit $\Pi_m \approx 50$ W pour un manchot seul. Les mesures de l'équipe de Caroline Gilbert donnent 85 W (isolé), 52 W (petits groupes de 5–10) et 43 W (grands groupes) : l'ordre de grandeur est bon, mais le modèle **sous-estime le manchot isolé** (il néglige les effets de bord — les deux bases du cylindre — et la géométrie réelle de l'animal) et ne décrit pas la baisse observée en groupe. Dans un grand rassemblement compact, chaque individu a une partie de sa surface latérale **à l'abri du vent** : le coefficient d'échange effectif et la surface effective d'échange diminuent, donc les pertes thermiques diminuent et la puissance métabolique nécessaire baisse (43 W &lt; 52 W &lt; 85 W).

## Partie III — La feuille de lotus

**III.1 — Mesure d'une tension superficielle.**

### Q22
#### Solution
La bulle est une calotte sphérique de rayon R et de hauteur b, posée sur l'ouverture circulaire de rayon a. Le cercle d'ouverture appartient à la sphère de centre O :

$$a^2 + (R-b)^2 = R^2 \quad\Longleftrightarrow\quad a^2 = 2Rb - b^2$$

$$\boxed{R = \frac{a^2 + b^2}{2b}}$$

### Q23
#### Solution
La dénivellation $h$ du manomètre à eau mesure la surpression dans la bulle :

$$\boxed{\Delta P = \rho_e\,g\,h}$$

### Q24
#### Solution
Loi de Laplace : $\Delta P = \frac{4\gamma}{R}$, donc $\gamma = \frac{R\,\Delta P}{4}$. Avec Q22 et Q23 :

$$\gamma = \frac{\rho_e\,g\,h\,(a^2+b^2)}{8b}$$

Avec $b = 2a = 2{,}0$ mm (soit $a = 1{,}0$ mm) et $h = 9{,}0$ mm :

$$\gamma = \frac{10^{3}\times9{,}81\times9{,}0\times10^{-3}\times(10^{-6}+4\times10^{-6})}{8\times2{,}0\times10^{-3}} \approx 2{,}8\times10^{-2}\ \text{N·m}^{-1}$$

$$\boxed{\gamma \approx 0{,}028\ \text{N·m}^{-1}}$$

C'est environ 2,6 fois moins que $\gamma_e = 0{,}073$ N·m⁻¹ pour l'interface eau/air : **le savon, tensioactif, abaisse fortement la tension superficielle** de l'interface (les molécules de savon s'adsorbent à l'interface et diminuent son énergie).

**III.2 — Mesure d'un angle de contact.**

### Q25
#### Solution
En un point P situé à la distance r de l'axe, la différence de marche entre les deux rayons réfléchis (dioptre air/liquide en P, dioptre liquide/substrat en I) ne dépend que de l'épaisseur locale $e(r)$ de la goutte : tous les points de même épaisseur donnent la même figure d'interférence, d'où le nom de **franges d'égale épaisseur**. La goutte étant de révolution autour de $(O,\vec{u_z})$, $e$ ne dépend que de r : les franges sont des **cercles centrés sur l'axe**.

### Q26
#### Solution
Les deux rayons réfléchis (en P sur l'interface air/liquide, en I sur l'interface liquide/substrat) sont quasi parallèles et ne se coupent qu'au voisinage du plan du substrat, la goutte étant mince : les franges sont **localisées au niveau du substrat**. On les observe en pratique avec un **microscope focalisé sur le plan du substrat** (ou en imageant ce plan sur un écran ou une caméra).

### Q27
#### Solution
La ligne de contact ($r = d/2$, $e = 0$) appartient à la sphère de centre O et de rayon R, donc $d/2 = R\sin\theta_E$, et le centre O se trouve à la profondeur $R\cos\theta_E$ sous le plan du substrat. Un point P de la sphère, à la distance r de l'axe, est à la hauteur $e(r)$ au-dessus du substrat :

$$\boxed{e(r) = \sqrt{R^2 - r^2} - R\cos\theta_E}$$

### Q28
#### Solution
De $d/2 = R\sin\theta_E$ :

$$R = \frac{d}{2\sin\theta_E} \approx \frac{d}{2\theta_E}$$

(à l'ordre 2 en $\theta_E$ : $\sin\theta_E \approx \theta_E$, $\cos\theta_E \approx 1 - \theta_E^2/2$ et $\sqrt{R^2-r^2} \approx R - \frac{r^2}{2R}$). Alors :

$$e(r) \approx R - \frac{r^2}{2R} - R\left(1-\frac{\theta_E^2}{2}\right) = \frac{R\theta_E^2}{2} - \frac{r^2}{2R}$$

Avec $R \approx \frac{d}{2\theta_E}$, c'est-à-dire $\frac{R\theta_E^2}{2} \approx \frac{d\theta_E}{4}$ et $\frac{r^2}{2R} \approx \frac{r^2\theta_E}{d}$ :

$$\boxed{e(r) \approx \frac{d\theta_E}{4}\left(1 - \frac{4r^2}{d^2}\right)}$$

### Q29
#### Solution
La différence de marche correspond à un aller-retour dans la goutte, d'indice $n_\lambda$ :

$$\delta(r) = 2n_\lambda\,e(r)$$

L'ordre d'interférences vaut $p(r) = \delta(r)/\lambda_0$, soit avec Q28 :

$$\boxed{p(r) = \frac{2n_\lambda e(r)}{\lambda_0} = \frac{n_\lambda d\theta_E}{2\lambda_0}\left(1 - \frac{4r^2}{d^2}\right)}$$

### Q30
#### Solution
On écrit $p(0) = p_0 + \varepsilon$ avec $p_0$ entier et $0 \le \varepsilon < 1$. $p(r)$ décroît lorsque r augmente ; les anneaux brillants correspondent aux valeurs entières de p. Le m-ième anneau brillant (m = 1 pour le premier à partir du centre) vérifie :

$$\boxed{p(r_m) = p_0 - m + 1}$$

p varie de $p_0 + \varepsilon$ au centre à 0 au bord ($r = d/2$) : les valeurs entières rencontrées sont $p_0, p_0-1, \dots, 1$, soit

$$\boxed{N = p_0 \text{ anneaux brillants observables}}$$

### Q31
#### Solution
D'après Q29–Q30, avec $A = \frac{n_\lambda d\theta_E}{2\lambda_0}$ :

$$p(r_m) = A\left(1-\frac{4r_m^2}{d^2}\right) = p_0 - m + 1$$

$$\frac{4A}{d^2}\,r_m^2 = A - p_0 - 1 + m$$

**$r_m^2$ est affine en m** : en portant $r_m^2$ en fonction de m, la pente $s$ du graphe vaut $s = \frac{d^2}{4A}$, d'où $A = \frac{d^2}{4s}$ et :

$$\theta_E = \frac{2\lambda_0 A}{n_\lambda d} = \frac{\lambda_0 d}{2n_\lambda s}$$

Régression linéaire sur le tableau 2 ($r_m^2 = 900\ ;\ 2116\ ;\ 3249\ ;\ 4489\ ;\ 5625\ ;\ 6889\ \mu\text{m}^2$ pour $m = 1\dots6$) :

$$s \approx 1{,}19\times10^{3}\ \mu\text{m}^2 = 1{,}19\times10^{-9}\ \text{m}^2$$

$$\theta_E = \frac{658\times10^{-9}\times174\times10^{-6}}{2\times1{,}4\times1{,}19\times10^{-9}} \approx 3{,}4\times10^{-2}\ \text{rad}$$

$$\boxed{\theta_E \approx 0{,}034\ \text{rad} \approx 2°}$$

Valeur cohérente avec l'hypothèse de petits angles ($\theta_E \ll 1$ rad).

**III.3 — Glissement d'un liquide sur une paroi solide en microfluidique.**

### Q32
#### Solution
- $\rho(\vec{v}\cdot\overrightarrow{\mathrm{grad}})\vec{v}$ : terme d'inertie (convectif), force d'inertie par unité de volume (masse volumique × accélération) ;
- $-\overrightarrow{\mathrm{grad}}\,P$ : force de pression par unité de volume ;
- $\eta\Delta\vec{v}$ : terme visqueux, force de frottement visqueux par unité de volume (diffusion de la quantité de mouvement).

### Q33
#### Solution
$$Re = \frac{\rho V h}{\eta} = \frac{1{,}00\times10^{3}\times10^{-3}\times10\times10^{-6}}{1{,}00\times10^{-3}} = 10^{-2}$$

$$\boxed{Re = 10^{-2} \ll 1}$$

Le terme d'inertie est négligeable devant le terme visqueux : l'équation de Navier-Stokes se réduit à l'**équation de Stokes** :

$$0 = -\overrightarrow{\mathrm{grad}}\,P + \eta\Delta\vec{v}$$

### Q34
#### Solution
Avec $\vec{v} = v_x(z)\vec{u_x}$, le terme convectif s'annule **identiquement** :

$$(\vec{v}\cdot\overrightarrow{\mathrm{grad}})\vec{v} = v_x(z)\frac{\partial v_x}{\partial x}\vec{u_x} = \vec{0}$$

car $v_x$ ne dépend pas de x. La forme parallèle du champ de vitesses conduit donc à la même simplification $0 = -\overrightarrow{\mathrm{grad}}\,P + \eta\Delta\vec{v}$, **indépendamment de la valeur de Re**.

### Q35
#### Solution
Avec $\vec{v} = v_x(z)\vec{u_x}$ : $\Delta\vec{v} = \frac{d^2v_x}{dz^2}\vec{u_x}$. La composante selon $\vec{u_z}$ de l'équation de Stokes donne $\frac{\partial P}{\partial z} = 0$ (P ne dépend que de x) ; selon $\vec{u_x}$, avec $\frac{\partial P}{\partial x} = -K$ :

$$0 = -\frac{\partial P}{\partial x} + \eta\frac{\partial^2 v_x}{\partial z^2}$$

$$\boxed{-\frac{\partial P}{\partial x} + \eta\frac{\partial^2 v_x}{\partial z^2} = 0}$$

### Q36
#### Solution
L'équation s'écrit $\frac{d^2v_x}{dz^2} = -\frac{K}{\eta}$. Deux intégrations successives :

$$\frac{dv_x}{dz} = -\frac{K}{\eta}z + C_1$$

$$v_x(z) = -\frac{K}{2\eta}z^2 + C_1 z + C_2$$

Les conditions aux limites de Navier sont symétriques par rapport à $z=0$, le profil est pair : $C_1 = 0$. En $z = +h/2$ : $v_x = -L_g\frac{dv_x}{dz}$, soit

$$-\frac{Kh^2}{8\eta} + C_2 = -L_g\left(-\frac{Kh}{2\eta}\right) = \frac{KL_g h}{2\eta}$$

$$C_2 = \frac{K}{2\eta}\left(\frac{h^2}{4} + L_g h\right)$$

$$\boxed{v_x(z) = \frac{K}{2\eta}\left(\frac{h^2}{4} - z^2\right) + \frac{KL_g h}{2\eta}}$$

### Q37
#### Solution
Les plans où $v_x$ s'annulerait vérifient $v_x(z_0) = 0$ :

$$\frac{h^2}{4} - z_0^2 + L_g h = 0 \quad\Longrightarrow\quad z_0 = \pm\sqrt{\frac{h^2}{4} + L_g h}$$

Dans l'hypothèse $L_g \ll h$, à l'ordre 1 en $L_g/h$ :

$$z_0 \approx \pm\left(\frac{h}{2} + L_g\right)$$

$$\boxed{L_g = |z_0| - \frac{h}{2}}$$

Le profil de vitesse, prolongé fictivement, s'annule à une distance $L_g$ **au-delà de la paroi** : $L_g$ mesure l'épaisseur de la couche fictive où le liquide « glisse », d'où l'appellation **longueur de glissement**.

### Q38
#### Solution
Débit volumique à travers une section droite, de largeur $\lambda$ selon $\vec{u_y}$ :

$$D_v = \lambda\int_{-h/2}^{h/2} v_x(z)\,dz = \lambda\frac{K}{2\eta}\left[L_g h\cdot h + \frac{h^2}{4}\cdot h - \frac{h^3}{12}\right]$$

$$\boxed{D_v = \frac{K\lambda h^3}{12\eta}\left(1 + \frac{6L_g}{h}\right)}$$

### Q39
#### Solution
$\frac{\partial P}{\partial x} = -K$ avec K constante, donc $P(x) = P(0) - Kx$ et la perte de charge entre l'entrée ($x=0$) et la sortie ($x=L$) vaut :

$$\Delta P = P(0) - P(L) = KL$$

$$\boxed{K = \frac{\Delta P}{L}}$$

### Q40
#### Solution
En reportant $K = \Delta P/L$ dans l'expression de $D_v$ (Q38) :

$$D_v = \frac{\Delta P\,\lambda h^3}{12\eta L}\left(1+\frac{6L_g}{h}\right) \quad\Longleftrightarrow\quad \Delta P = R_h\,D_v$$

$$\boxed{R_h = \frac{12\eta L}{\lambda h^3\left(1 + 6L_g/h\right)}}$$

**Analogie électrique** : la différence de pression $\Delta P$ joue le rôle d'une différence de potentiel, le débit volumique $D_v$ celui d'un courant, et $R_h = \Delta P/D_v$ celui d'une résistance : c'est la loi d'Ohm du circuit hydraulique, d'où le nom de **résistance hydraulique**.

### Q41
#### Solution
En l'absence de glissement ($L_g = 0$) : $R_{h,ng} = \frac{12\eta L}{\lambda h^3}$. Avec $L_g/h = 0{,}5$ :

$$\frac{R_h}{R_{h,ng}} = \frac{1}{1 + 6L_g/h} = \frac{1}{1+6\times0{,}5} = \frac{1}{4}$$

$$\boxed{\frac{R_h}{R_{h,ng}} = 0{,}25}$$

**Conclusion** : avec une longueur de glissement $L_g = h/2$, la résistance hydraulique est divisée par 4 (à perte de charge égale, le débit est multiplié par 4) : le glissement réduit fortement les frottements à la paroi en microfluidique.

## Bilan

- **Partie I (gecko)** : potentiel et champ d'un dipôle dans l'approximation $r \gg a$ ; énergie de deux dipôles alignés $\mathcal{E}_{12} = -\frac{2p^2}{4\pi\varepsilon_0 r^3} \approx -1{,}6\times10^{-21}$ J, à comparer à $k_BT \approx 4\times10^{-21}$ J (rapport ≈ 0,4) ; énergie moyenne de Keesom $\mathcal{E}_{12} = -C_K/r^6$ avec $C_K \sim 10^{-77}$ J·m⁶ et force attractive $\vec{F} = -\frac{6C_K}{r^7}\vec{u_r}$ ; constante de Hamaker homogène à une énergie, force surfacique $f = \frac{A}{6\pi D^3}$ ; adhérence : ≈ 0,08 % des sétules suffisent (0,04 % mesuré par Autumn) → Van der Waals confirmé ; freinage sur paroi verticale : $d = \frac{mgh}{F-mg} \approx 1$ cm.
- **Partie II (manchot)** : loi de Fourier, bilan sur une couronne cylindrique → profil logarithmique $T(\rho)$ et $R_{th} = \frac{\ln(R_2/R_1)}{2\pi\lambda\ell}$ ; couches en série ($R_{th,1} \approx 1{,}07$ K/W) ; échanges conducto-convectif et radiatif en parallèle à la surface ($R_{th,2} = \frac{1}{S(h+4\sigma T_e^3)} \approx 0{,}049$ K/W) ; total en série → $\Pi_m = \frac{T_i-T_e}{R_{th,tot}} \approx 49$ W ≈ 50 W ; discussion : mesures 85/52/43 W, effet d'abri du vent dans les grands groupes.
- **Partie III (lotus)** : loi de Laplace $\Delta P = 4\gamma/R$ et manomètre $\Delta P = \rho_e g h$ → $\gamma = \frac{\rho_e g h(a^2+b^2)}{8b} \approx 0{,}028$ N/m (le savon abaisse $\gamma$) ; interférométrie : $e(r) \approx \frac{d\theta_E}{4}(1-\frac{4r^2}{d^2})$, $p(r) = \frac{2n_\lambda e(r)}{\lambda_0}$, $r_m^2$ affine en m → $\theta_E \approx 0{,}034$ rad ; Poiseuille plan avec glissement : $v_x(z) = \frac{K}{2\eta}(\frac{h^2}{4}-z^2) + \frac{KL_g h}{2\eta}$, $D_v = \frac{K\lambda h^3}{12\eta}(1+\frac{6L_g}{h})$, $R_h = \frac{12\eta L}{\lambda h^3(1+6L_g/h)}$, et $\frac{R_h}{R_{h,ng}} = \frac{1}{4}$ pour $L_g/h = 0{,}5$.
- **Méthodes transversales** : analyse dimensionnelle (Q7), bilan de flux conservé en stationnaire (Q12), analogies série/parallèle et loi d'Ohm thermique puis hydraulique (Q13, Q16, Q19, Q20, Q40), développements limités (Q28), régression linéaire (Q31), TEC (Q9), nombre de Reynolds et écoulement parallèle (Q33–Q34).
- **Limites** : figures 1–9 en images non OCRisées, mais toutes les données utiles figurent dans le texte (géométries standard, tableau 2 des rayons d'anneaux) ; aucune valeur non déductible n'a été inventée.

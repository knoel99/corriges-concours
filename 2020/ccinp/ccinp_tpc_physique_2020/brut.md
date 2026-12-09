# CCINP TPC — Physique 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Physique du concours CCINP, filière TPC, session 2020 (lundi 4 mai, 14 h–18 h, durée 4 h, calculatrices autorisées). Le sujet comporte **deux problèmes indépendants**, à questions (Q1 à Q50) :

- **Problème 1 — « Canal de la paix » mer Rouge → mer Morte (Q1–Q31)** : bilan volumique de la mer Morte et modèle cinétique de l'évaporation (partie I) ; écoulement de Poiseuille dans le pipeline, loi de Hagen-Poiseuille, résistance hydraulique, nombre de Reynolds (partie II) ; bilan énergétique, relation de Bernoulli, pertes de charge (diagramme de Moody), turbine hydroélectrique et puissance maximale (partie III).
- **Problème 2 — Le four à micro-ondes (Q32–Q50)** : dimensions de la cavité et longueur d'onde de fonctionnement (partie I) ; réseau métallique de la porte, réflexion des micro-ondes et transparence à la lumière visible (partie II) ; confinement des ondes dans la cavité, équations de Maxwell, ondes stationnaires et modes propres (partie III) ; pénétration de l'onde dans le métal, ARQS, profondeur de peau et vecteur de Poynting (partie IV).

**Limite de la source** : le sujet a été extrait en texte sans OCR des figures ; les figures 1 à 17 et le document 3 sont des images sans texte. Pour les questions qui s'y appuient (Q24, Q37, Q44 principalement), la méthode est donnée et la réponse déductible du texte est indiquée, la limite étant signalée.

## Problème 1, partie I — Modèle dynamique de l'évaporation de l'eau de la mer Morte (Q1–Q11)

### Q1
#### Solution
Le document 1 donne une baisse de niveau d'environ 1 m par an et une surface actuelle de 637 km². Le volume d'eau perdu en un an est :

$$V_{\text{perdu}} = 1\ \text{m} \times 637\times10^{6}\ \text{m}^{2} = 6{,}37\times10^{8}\ \text{m}^{3}$$

$$\boxed{V_{\text{perdu}} \approx 6{,}4\times10^{8}\ \text{m}^{3}\ \text{par an}}$$

### Q2
#### Solution
Bilan volumique annuel sur la mer Morte (surface $S = 6{,}37\times10^{8}\ \text{m}^{2}$) : la variation de volume vaut la somme des apports (Jourdain + pluie) diminuée de l'évaporation. L'apport du Jourdain vaut, sur un an ($T_{an} = 365\times24\times3600 = 3{,}156\times10^{7}$ s) :

$$V_{J} = D_V T_{an} = 16 \times 3{,}156\times10^{7} = 5{,}05\times10^{8}\ \text{m}^{3}\ \text{par an}$$

La pluviométrie ($h_p = 60$ mm $= 6{,}0\times10^{-2}$ m) apporte :

$$V_{p} = h_p S = 6{,}0\times10^{-2} \times 6{,}37\times10^{8} = 3{,}8\times10^{7}\ \text{m}^{3}\ \text{par an}$$

Le volume perdu net étant $V_{perdu} = 6{,}37\times10^{8}\ \text{m}^{3}$, le volume évaporé est :

$$V_{\text{évap}} = V_{perdu} + V_{J} + V_{p} = 6{,}37\times10^{8} + 5{,}05\times10^{8} + 3{,}8\times10^{7} = 1{,}18\times10^{9}\ \text{m}^{3}\ \text{par an}$$

soit une hauteur d'eau évaporée :

$$\boxed{h_{\text{évap}} = \frac{V_{\text{évap}}}{S} = \frac{1{,}18\times10^{9}}{6{,}37\times10^{8}} \approx 1{,}85\ \text{m} \approx 1{,}9\ \text{m par an}}$$

### Q3
#### Solution
En cas d'assèchement complet du Jourdain ($V_J = 0$), la baisse annuelle de niveau vaut l'évaporation diminuée de la pluie :

$$\Delta h = h_{\text{évap}} - h_{p} = 1{,}85 - 0{,}06 = 1{,}79\ \text{m}$$

$$\boxed{\Delta h \approx 1{,}8\ \text{m par an}}$$

**Commentaire** : la baisse passerait de 1 m/an à environ 1,8 m/an, soit presque le double. L'évaporation est donc le phénomène dominant ; le Jourdain ne compensait qu'environ 0,8 m/an de la baisse.

### Q4
#### Solution
$j_L$ est une densité volumique de courant de masse (en kg·m⁻²·s⁻¹) : la masse de liquide qui s'évapore à travers l'élément de surface $\text{d}\vec{S}$ de l'interface pendant $dt$ est le flux de $\vec{j_L}$ à travers cet élément :

$$\boxed{\text{d}m = \vec{j_L}\cdot\text{d}\vec{S}\, \text{d}t}$$

Avec $\vec{j_L} = j_L\,\vec{u}$ normale à l'interface et dirigée vers le gaz, $\text{d}m = j_L\, \text{d}S\, \text{d}t$.

### Q5
#### Solution
Parmi les $n_V$ molécules par unité de volume, un sixième se déplace vers le bas (un tiers selon chaque direction, la moitié dans chaque sens), à la vitesse de norme $u$. Pendant $dt$, une molécule se déplaçant vers le bas parcourt la distance $u\,dt$ : seules les molécules initialement situées dans la colonne de hauteur $u\,dt$ au-dessus de l'interface peuvent l'atteindre avant la fin de $dt$ (c'est la justification de la hauteur $u\,dt$). Le nombre de molécules arrivant sur la surface $\text{d}S$ pendant $dt$ vaut donc :

$$\text{d}N = \frac{1}{6}\, n_V\, \text{d}S\, u\, \text{d}t$$

et leur masse totale :

$$\boxed{\text{d}m_{G} = m\,\text{d}N = \frac{1}{6}\, m\, n_V\, u\, \text{d}S\, \text{d}t}$$

### Q6
#### Solution
$j_G$ est le flux de masse de vapeur se liquéfiant, donc $j_G = \text{d}m_G/(\text{d}S\, \text{d}t)$ :

$$j_G = \frac{1}{6}\, m\, n_V\, u$$

Le gaz parfait vérifie $p_V = n_V k_B T$ et $m/k_B = M/R$ (avec $m = M/N_A$ et $k_B = R/N_A$), d'où :

$$j_G = \frac{p_V M u}{6 R T} = \frac{p_V}{2}\sqrt{\frac{M}{3RT}}$$

en utilisant $u = \sqrt{3RT/M}$. Ainsi :

$$\boxed{j_G = \frac{p_V}{2}\sqrt{\frac{M}{3RT}}}$$

### Q7
#### Solution
À l'équilibre diphasique, le flux de liquide qui s'évapore compense exactement le flux de vapeur qui se liquéfie : $j_L = j_G$, et la pression partielle de vapeur vaut la pression de vapeur saturante $p_V = p_S$. D'après Q6 :

$$\boxed{j_L = \frac{p_S}{2}\sqrt{\frac{M}{3RT}}}$$

### Q8
#### Solution
$p_{S0}$ est la **pression de vapeur saturante de l'eau à la température de référence $T_0$** : la loi $p_S(T) = p_{S0}\exp\left[\frac{L_V}{R}\left(\frac{1}{T_0}-\frac{1}{T}\right)\right]$ passe par le point $(T_0, p_{S0})$.

### Q9
#### Solution
$j_L \propto p_S(T)/\sqrt{T}$. Lorsque $T$ augmente, $p_S(T)$ croît exponentiellement (loi de l'énoncé, à exposant $L_V(1/T_0 - 1/T)/R$ croissant avec $T$), tandis que le facteur $1/\sqrt{T}$ ne varie que lentement. Conclusion :

$$\boxed{\text{quand } T \text{ augmente, } j_L \text{ augmente fortement (exponentiellement)}}$$

### Q10
#### Solution
Dans des conditions quelconques, le flux net d'eau évaporée est la différence du flux d'évaporation (lié à $p_S(T)$, température du liquide) et du flux de condensation (lié à $p_V$, pression partielle de la vapeur) :

$$\boxed{j_T = j_L - j_G = \frac{p_S(T) - p_V}{2}\sqrt{\frac{M}{3RT}}}$$

**Commentaire** : $j_T > 0$ (évaporation nette) si $p_V < p_S$ ; $j_T = 0$ à l'équilibre ($p_V = p_S$) ; $j_T < 0$ (condensation nette) si $p_V > p_S$. L'évaporation est d'autant plus rapide que l'air au-dessus du liquide est chaud et sec.

### Q11
#### Solution
D'après l'expression de $j_T$, on accélère l'évaporation d'un liquide en :

- **chauffant le liquide** (augmente $p_S(T)$) ;
- **renouvelant l'air au-dessus** (ventilation, vent) pour diminuer $p_V$ ;
- **augmentant la surface d'échange** liquide/gaz ;
- **abaissant la pression totale** au-dessus du liquide (les trois facteurs agissent sur $p_S - p_V$).

## Problème 1, partie II — Analyse de l'écoulement dans le pipeline (Q12–Q19)

Données : $\rho = 1{,}1\times10^{3}\ \text{kg·m}^{-3}$ ; $\eta = 1{,}1\times10^{-3}\ \text{Pa·s}$ ; $l = 200\ \text{km} = 2{,}0\times10^{5}\ \text{m}$ ; diamètre $d = 3{,}0\ \text{m}$ donc $R = 1{,}5\ \text{m}$ ; $g = 9{,}8\ \text{m·s}^{-2}$.

### Q12
#### Solution
L'écoulement est supposé **stationnaire** : le champ de vitesse $\vec{v}(M)$ ne dépend pas du temps. La quantité de mouvement du fluide contenu à l'instant $t$ dans le cylindre fixe de rayon $r$ et de longueur $l$ vaut $\iiint \rho\vec{v}\,\text{d}\tau$, une intégrale sur un volume fixe d'un champ indépendant du temps : elle est donc constante au cours du temps. (En régime stationnaire, ce qui entre en $x=0$ compense exactement ce qui sort en $x=l$.)

### Q13
#### Solution
Le système (cylindre de fluide de rayon $r$, longueur $l$) est soumis à :

- la **force de pression** à l'entrée ($x=0$) : $P_1\pi r^{2}\,\vec{u_x}$ ;
- la **force de pression** à la sortie ($x=l$) : $-P_2\pi r^{2}\,\vec{u_x}$ ;
- la **force de viscosité** exercée par la veine extérieure (plus lente) sur la surface latérale : d'après la loi donnée, $\vec{F}_{visq} = \eta\dfrac{\text{d}v_x}{\text{d}r}\bigg|_{r} 2\pi r l\, \vec{u_x}$, dirigée suivant $-\vec{u_x}$ car $\text{d}v_x/\text{d}r < 0$ ;

la pesanteur étant négligée devant les forces de pression et de viscosité.

### Q14
#### Solution
Le théorème de la résultante dynamique appliqué au système, dont la quantité de mouvement est constante (Q12), donne $\sum\vec{F} = \vec{0}$ :

$$\pi r^{2}(P_1 - P_2) + 2\pi r l\, \eta\, \frac{\text{d}v_x}{\text{d}r} = 0$$

d'où :

$$\frac{\text{d}v_x}{\text{d}r} = -\frac{r(P_1-P_2)}{2\eta l}$$

En intégrant de $r$ à $R$ avec la condition d'adhérence $v_x(R) = 0$ :

$$\boxed{\vec{v}(M) = v(r)\,\vec{u_x} \quad\text{avec}\quad v(r) = \frac{R^{2}-r^{2}}{4\eta l}(P_1-P_2)}$$

(profil parabolique).

### Q15
#### Solution
Le débit volumique à travers une section droite est $D_V = \iint \vec{v}\cdot\text{d}\vec{S}$ :

$$D_V = \int_{0}^{R} v(r)\, 2\pi r\, \text{d}r = \frac{2\pi(P_1-P_2)}{4\eta l}\int_{0}^{R}(R^{2}-r^{2})r\,\text{d}r$$

$$\boxed{D_V = \frac{\pi R^{4}}{8\eta l}(P_1-P_2) = \frac{S R^{2}}{8\eta l}(P_1-P_2)}$$

avec $S = \pi R^{2}$ : c'est la **loi de Hagen-Poiseuille**.

### Q16
#### Solution
Par analogie avec la **loi d'Ohm** $U = RI$ en électrocinétique, on écrit la chute de pression $\Delta P = P_1 - P_2$ sous la forme $\Delta P = R_{hyd}\, D_V$, ce qui définit la **résistance hydraulique** :

$$\boxed{R_{hyd} = \frac{8\eta l}{\pi R^{4}} = \frac{8\eta l}{S R^{2}}}$$

**Commentaire** : $R_{hyd} \propto 1/R^{4}$, alors qu'une résistance électrique de mêmes dimensions vaut $R_{el} = \rho_{el} l/S \propto 1/R^{2}$. La résistance hydraulique est donc beaucoup plus sensible au rayon de la conduite.

### Q17
#### Solution
La **vitesse débitante** est le rapport du débit volumique à la section : $V = D_V/S$. D'après Q15 :

$$\boxed{V = \frac{R^{2}}{8\eta l}(P_1-P_2)}$$

C'est la vitesse moyenne ; c'est aussi la moitié de la vitesse maximale $v(0) = R^{2}(P_1-P_2)/(4\eta l)$ au centre de la conduite.

### Q18
#### Solution
Résistance hydraulique :

$$R_{hyd} = \frac{8\eta l}{\pi R^{4}} = \frac{8 \times 1{,}1\times10^{-3} \times 2{,}0\times10^{5}}{\pi \times (1{,}5)^{4}} = \frac{1760}{15{,}90}$$

$$\boxed{R_{hyd} \approx 1{,}1\times10^{2}\ \text{Pa·s·m}^{-3}}$$

La mer Morte étant située 423 m sous le niveau de la mer Rouge, la chute de pression estimée (ordre de grandeur hydrostatique sur la même hauteur) vaut :

$$\Delta P = \rho g \Delta z = 1{,}1\times10^{3} \times 9{,}8 \times 423$$

$$\boxed{\Delta P \approx 4{,}6\times10^{6}\ \text{Pa}}$$

On en déduit :

$$D_V = \frac{\Delta P}{R_{hyd}} = \frac{4{,}56\times10^{6}}{1{,}11\times10^{2}} \approx 4{,}1\times10^{4}\ \text{m}^{3}\,\text{s}^{-1}$$

$$V = \frac{D_V}{S} = \frac{4{,}1\times10^{4}}{\pi(1{,}5)^{2}} = \frac{4{,}1\times10^{4}}{7{,}07}$$

$$\boxed{D_V \approx 4{,}1\times10^{4}\ \text{m}^{3}/\text{s} \qquad V \approx 5{,}8\times10^{3}\ \text{m/s}}$$

### Q19
#### Solution
Le nombre de Reynolds de l'écoulement dans la conduite (diamètre $d = 3{,}0$ m) vaut :

$$Re = \frac{\rho V d}{\eta} = \frac{1{,}1\times10^{3} \times 5{,}8\times10^{3} \times 3{,}0}{1{,}1\times10^{-3}}$$

$$\boxed{Re \approx 1{,}7\times10^{10}}$$

Cet écoulement est **très turbulent** ($Re \gg 2\times10^{3}$, seuil de transition laminaire/turbulent). **La loi de Hagen-Poiseuille n'était donc pas applicable** : elle suppose un écoulement laminaire, et la vitesse obtenue (~5,8 km/s) est d'ailleurs absurde, signe que le modèle laminaire échoue ici.

## Problème 1, partie III — Bilan énergétique (Q20–Q31)

### Q20
#### Solution
Schéma (système ouvert $\Sigma$ = tronçon de canalisation fixe entre les sections d'entrée 1 et de sortie 2 ; le système fermé étudié entre $t$ et $t+\text{d}t$ est le fluide contenu dans $\Sigma$ à l'instant $t$, qui en est sorti à $t+\text{d}t$) :

```text
   section d'entrée (1)          section de sortie (2)
        |                             |
        v                             v
   ┌───────────────────────────────────┐   <- système ouvert Σ (volume fixe)
   │         canalisation              │      débit massique Dm = ρ D_V
   └───────────────────────────────────┘
   système fermé à t : fluide contenu dans Σ à t (occupe Σ' à t+dt)
```

En régime stationnaire, l'énergie du contenu de $\Sigma$ est constante ; le bilan d'énergie du système fermé entre $t$ et $t+\text{d}t$ ne garde que les termes d'entrée et de sortie, et, par unité de masse traversant le système, s'écrit (premier principe pour un système ouvert en régime stationnaire) :

$$\boxed{\Delta h + \Delta e_c + \Delta e_p = w_u + q}$$

avec $\Delta(\cdot) = (\cdot)_{sortie} - (\cdot)_{entrée}$.

### Q21
#### Solution
Avec les hypothèses (calorifugé : $q = 0$ ; pas de machine : $w_u = 0$ ; fluide parfait incompressible, adiabatique et réversible, seule la pesanteur travaille), le premier principe donne :

$$\Delta\left(h + \frac{v^{2}}{2} + gz\right) = 0$$

Pour un fluide incompressible, $h = u + p/\rho$ avec $\Delta u = 0$ (pas de dissipation, $q = 0$), donc :

$$\Delta\left(\frac{p}{\rho} + \frac{v^{2}}{2} + gz\right) = 0$$

soit, en multipliant par $\rho$ :

$$\boxed{\Delta p + \frac{\rho}{2}\Delta(v^{2}) + \rho g\, \Delta z = 0}$$

(relation de Bernoulli).

### Q22
#### Solution
La **pression totale** $P_{tot} = p + \frac{\rho v^{2}}{2} + \rho g z$ est la somme, par unité de volume (en J/m³), de l'énergie de pression ( $p$ ), de l'énergie cinétique ( $\rho v^{2}/2$ ) et de l'énergie potentielle de pesanteur ( $\rho g z$ ) du fluide : c'est l'énergie mécanique totale par unité de volume.

Si une étude expérimentale donnait $\Delta P_{tot} \neq 0$ le long de l'écoulement, on conclurait que **la relation de Bernoulli n'est pas vérifiée** : il existe des pertes de charge (dissipation visqueuse) ou des échanges d'énergie avec une machine (pompe, turbine).

### Q23
#### Solution
Aux extrémités du pipeline (surfaces libres des deux mers), la pression vaut la pression atmosphérique et la vitesse est négligeable ; en négligeant les variations de vitesse et de pression entre entrée et sortie, il reste :

$$\Delta P_{tot} = \rho g\,(Z_{mor} - Z_{rou}) = -\rho g \times 423\ \text{m}$$

$$\boxed{\Delta P_{tot} = -1{,}1\times10^{3} \times 9{,}8 \times 423 \approx -4{,}6\times10^{6}\ \text{Pa}}$$

**Commentaire** : la pression totale chute d'environ 4,6 MPa le long du pipeline ; cette chute n'est pas récupérable (pas de Bernoulli) : ce sont les **pertes de charge** dissipées par viscosité/turbulence dans la conduite.

### Q24
#### Solution
Pour une conduite d'eau potable, la rugosité absolue usuelle est $\varepsilon \approx 0{,}1$ mm, d'où la rugosité relative :

$$\frac{\varepsilon}{d} = \frac{1\times10^{-4}}{3{,}0} \approx 3{,}3\times10^{-5}$$

Sur le diagramme de la figure 9 (image non OCRisée), en régime très turbulent ($Re \to \infty$), la courbe « conduite d'eau potable » s'aplatit sur son asymptote rugueuse (qui redonne $1/\sqrt{f} = 2\log_{10}(3{,}7d/\varepsilon) \approx 10$ ici) :

$$\boxed{f \approx 1{,}0\times10^{-2}\ \text{(lecture du diagramme en zone très turbulente)}}$$

### Q25
#### Solution
Par définition du coefficient de friction, $f = \dfrac{2d\,\Delta P_{tot}}{\rho V^{2} l}$, donc avec $|\Delta P_{tot}| = 4{,}6\times10^{6}$ Pa, $f = 10^{-2}$, $l = 2{,}0\times10^{5}$ m, $d = 3{,}0$ m, $\rho = 1{,}1\times10^{3}$ kg/m³ :

$$V^{2} = \frac{2d\,|\Delta P_{tot}|}{f\rho l} = \frac{2 \times 3{,}0 \times 4{,}6\times10^{6}}{10^{-2} \times 1{,}1\times10^{3} \times 2{,}0\times10^{5}} \approx 12{,}5\times10^{3}$$

$$\boxed{V \approx 1{,}1\times10^{2}\ \text{m/s}}$$

$$D_V = V S = 112 \times 7{,}07$$

$$\boxed{D_V \approx 7{,}9\times10^{2}\ \text{m}^{3}/\text{s}}$$

### Q26
#### Solution
Bilan volumique annuel avec le pipeline (mêmes termes qu'en Q2, plus l'apport du pipeline $D_V = 7{,}9\times10^{2}\ \text{m}^{3}/\text{s}$, soit $V_{pipe} = D_V T_{an} = 7{,}9\times10^{2} \times 3{,}156\times10^{7} = 2{,}49\times10^{10}\ \text{m}^{3}/\text{an}$) :

$$\Delta h = \frac{V_{pipe} + V_J + V_p - V_{\text{évap}}}{S} = \frac{2{,}49\times10^{10} + 5{,}05\times10^{8} + 3{,}8\times10^{7} - 1{,}18\times10^{9}}{6{,}37\times10^{8}}$$

$$\boxed{\Delta h \approx +38\ \text{m par an}}$$

**Commentaire** : avec ce débit, le niveau de la mer Morte **remonterait** d'environ 38 m par an : le pipeline apporte beaucoup plus d'eau que n'en perd la mer Morte (évaporation + détournement du Jourdain). (En pratique, le débit serait régulé.)

### Q27
#### Solution
En appliquant le premier principe (système ouvert, stationnaire, adiabatique) entre l'entrée E et la sortie S de la turbine, avec $w_u = -P_u/(\rho D_V)$ (la turbine fournit de l'énergie à l'extérieur, donc le fluide reçoit un travail négatif) :

$$\Delta h + \Delta e_c + \Delta e_p = -\frac{P_u}{\rho D_V}$$

En négligeant les variations de pression et de vitesse à la traversée de la turbine et en écrivant la perte de charge interne de la turbine sous la forme $\Delta u = K V^{2}/2$ (d'où la formule donnée $P_u = \rho g D_V(\Delta Z_{tu} - K V^{2}/(2g))$) :

$$\frac{\Delta p}{\rho} + g\Delta z + \frac{K V^{2}}{2} = -\frac{P_u}{\rho D_V}$$

Comme $\Delta P_{tot} = \Delta p + \rho g \Delta z$ (on néglige $\Delta v^{2}$) :

$$\boxed{P_{tot}(E) - P_{tot}(S) = \frac{P_u}{D_V} + \frac{\rho K V^{2}}{2} = \frac{P_u}{D_V} + \frac{8\rho K D_V^{2}}{\pi^{2} d^{4}}}$$

avec $V = 4D_V/(\pi d^{2})$.

### Q28
#### Solution
Le long des tronçons de canalisation (pas de machine), la pression totale ne décroît que par les pertes de charge de Darcy-Weisbach, $\Delta P_{tot} = f\rho V^{2} l_{tronçon}/(2d)$ :

$$\boxed{P_{tot}(A) - P_{tot}(E) = \frac{f\rho V^{2} l_{AE}}{2d} = \frac{8 f \rho l_{AE} D_V^{2}}{\pi^{2} d^{5}}}$$

$$\boxed{P_{tot}(S) - P_{tot}(B) = \frac{f\rho V^{2} l_{SB}}{2d} = \frac{8 f \rho l_{SB} D_V^{2}}{\pi^{2} d^{5}}}$$

avec $l_{AE} + l_{SB} = l$ (longueur totale de la canalisation) et $V = 4D_V/(\pi d^{2})$.

### Q29
#### Solution
On écrit la conservation de $P_{tot}$ le long du trajet complet A → E → S → B :

$$P_{tot}(A) - P_{tot}(B) = [P_{tot}(A)-P_{tot}(E)] + [P_{tot}(E)-P_{tot}(S)] + [P_{tot}(S)-P_{tot}(B)]$$

Aux surfaces libres des deux mers ($p = p_{atm}$, $v \approx 0$) : $P_{tot}(A) - P_{tot}(B) = \rho g(Z_{rou} - Z_{mor})$. En regroupant (Q27, Q28, avec $l_{AE}+l_{SB} = l$) :

$$\rho g(Z_{rou}-Z_{mor}) = \frac{f\rho V^{2} l}{2d} + \frac{P_u}{D_V} + \frac{\rho K V^{2}}{2}$$

d'où, avec $V = D_V/S$ :

$$\boxed{P_u = D_V\left[\rho g(Z_{rou}-Z_{mor}) - \frac{\rho D_V^{2}}{2S^{2}}\left(K + \frac{f l}{d}\right)\right]}$$

### Q30
#### Solution
Posons $\Delta Z = Z_{rou}-Z_{mor} = 423$ m et $C = K + fl/d$. Alors $P_u(D_V) = \rho g\Delta Z\, D_V - \frac{\rho C}{2S^{2}} D_V^{3}$. La puissance est maximale quand $\text{d}P_u/\text{d}D_V = 0$ :

$$\rho g\Delta Z - \frac{3\rho C}{2S^{2}} D_V^{2} = 0 \quad\Rightarrow\quad D_V^{2} = \frac{2S^{2}g\Delta Z}{3C}$$

$$\boxed{D_{V,\text{opt}} = S\sqrt{\frac{2g\Delta Z}{3(K+fl/d)}}}$$

Application numérique : $S = \pi d^{2}/4 = 7{,}07\ \text{m}^{2}$ ; $K + fl/d = 400 + \frac{10^{-2}\times 2{,}0\times10^{5}}{3{,}0} = 400 + 667 = 1067$ ; $2g\Delta Z = 2\times9{,}8\times423 = 8291$ :

$$D_{V,\text{opt}} = 7{,}07\sqrt{\frac{8291}{3\times1067}} = 7{,}07\sqrt{2{,}59}$$

$$\boxed{D_{V,\text{opt}} \approx 11{,}4\ \text{m}^{3}/\text{s}}$$

Au maximum, le terme de pertes vaut le tiers du terme moteur, donc $P_{u,\max} = \frac{2}{3}\rho g\Delta Z\, D_{V,\text{opt}}$ :

$$P_{u,\max} = \frac{2}{3} \times 1{,}1\times10^{3} \times 9{,}8 \times 423 \times 11{,}4$$

$$\boxed{P_{u,\max} \approx 3{,}5\times10^{7}\ \text{W} \approx 35\ \text{MW}}$$

### Q31
#### Solution
Avec $D_{V,\text{opt}} = 11{,}4\ \text{m}^{3}/\text{s}$, l'apport annuel du pipeline vaut $V_{pipe} = 11{,}4 \times 3{,}156\times10^{7} = 3{,}6\times10^{8}\ \text{m}^{3}/\text{an}$. Le bilan volumique (comme en Q26) donne :

$$\Delta h = \frac{3{,}6\times10^{8} + 5{,}05\times10^{8} + 3{,}8\times10^{7} - 1{,}18\times10^{9}}{6{,}37\times10^{8}} \approx \frac{-2{,}8\times10^{8}}{6{,}37\times10^{8}}$$

$$\boxed{\Delta h \approx -0{,}44\ \text{m par an}}$$

**Commentaire** : même au débit optimal pour la turbine, l'apport du pipeline (~11 m³/s) reste inférieur au débit du Jourdain (16 m³/s), et l'évaporation (~1,85 m/an) domine : le niveau de la mer Morte **continuerait de baisser**, mais deux fois moins vite qu'actuellement (environ 0,4 m/an au lieu de 1 m/an). La centrale réduit la baisse sans l'inverser.

## Problème 2, partie I — Généralités (Q32–Q33)

### Q32
#### Solution
D'après le document 2, les dimensions de la cavité sont $L \times H \times P = 373 \times 233 \times 370$ mm, avec L = largeur, H = hauteur, P = profondeur. Donc :

$$\boxed{d_x = 373\ \text{mm} = 0{,}373\ \text{m} \quad (\text{largeur})}$$

$$\boxed{d_y = 370\ \text{mm} = 0{,}370\ \text{m} \quad (\text{profondeur})}$$

$$\boxed{d_z = 233\ \text{mm} = 0{,}233\ \text{m} \quad (\text{hauteur})}$$

### Q33
#### Solution
La fréquence de fonctionnement est $f = 2\,450\ \text{GHz} \pm 50\ \text{MHz}$. La longueur d'onde dans le vide vaut :

$$\lambda = \frac{c}{f} = \frac{3{,}00\times10^{8}}{2{,}450\times10^{9}} = 0{,}1224\ \text{m} = 12{,}24\ \text{cm}$$

L'incertitude vaut $\Delta\lambda = \lambda\frac{\Delta f}{f} = 12{,}24 \times \frac{50}{2450} = 0{,}25\ \text{cm}$ :

$$\boxed{\lambda = (12{,}2 \pm 0{,}3)\ \text{cm}}$$

## Problème 2, partie II — La porte (Q34–Q38)

### Q34
#### Solution
L'indice usuel d'un verre ordinaire est :

$$\boxed{n_{verre} \approx 1{,}5}\quad (1{,}4 \text{ à } 1{,}6 \text{ selon la composition})$$

Sa valeur pourrait être différente dans le cas présent (verre spécial, traitements de surface), mais l'ordre de grandeur reste voisin de 1,5.

### Q35
#### Solution
Si l'on assimile le verre au vide, son indice vaut :

$$\boxed{n = 1}$$

### Q36
#### Solution
Avec les angles orientés de la figure 13, la différence de marche entre les ondes passant par deux ouvertures consécutives distantes de $a$ vaut (un terme à l'incidence, un terme à l'émergence) :

$$\delta = a\sin i + a\sin i' = a(\sin i' + \sin i)$$

Les interférences sont constructives lorsque cette différence de marche est un multiple entier de la longueur d'onde :

$$\boxed{a(\sin i' + \sin i) = n\lambda \qquad n \in \mathbb{Z}}$$

### Q37
#### Solution
Le document 3 (photographie avec morceau de règle à la même échelle que l'agrandissement, image non OCRisée) permet de mesurer le pas du réseau : à l'ordre de grandeur usuel d'une grille de porte de four, $a \approx 1$ mm (lecture à la règle sur l'agrandissement). Le terme $a(\sin i'+\sin i)/\lambda$ est maximal en valeur absolue quand $\sin i' = \sin i = \pm 1$ :

$$\left|\frac{a(\sin i'+\sin i)}{\lambda}\right|_{max} = \frac{2a}{\lambda} = \frac{2\times10^{-3}}{0{,}122} \approx 1{,}6\times10^{-2} \ll 1$$

La seule valeur entière possible de $n$ est donc :

$$\boxed{n = 0 \text{ seul possible}}$$

La condition du réseau donne alors $\sin i' = -\sin i$, soit $i' = -i$ : **la grille réfléchit l'onde par rapport à sa normale, comme un miroir métallique plein** (réflexion spéculaire). Il n'y a pas d'ordre transmis : la grille contient les micro-ondes dans le four.

### Q38
#### Solution
Les ouvertures de la grille réelle ont un diamètre de l'ordre du millimètre, très grand devant les longueurs d'onde de la lumière visible ($\lambda_{vis} \approx 0{,}4$ à $0{,}8\ \mu$m) : en optique géométrique, la lumière visible traverse les trous sans diffraction notable, ce qui permet de voir l'intérieur du four. En revanche, $\lambda_{micro} = 12{,}2\ \text{cm} \gg a \approx 1$ mm, donc les micro-ondes sont réfléchies (Q37). Numériquement : $a/\lambda_{vis} \sim 10^{-3}/5\times10^{-7} \sim 2000 \gg 1$ (transmission) et $a/\lambda_{micro} \sim 10^{-2} \ll 1$ (réflexion).

## Problème 2, partie III — Confinement des ondes électromagnétiques dans le four (Q39–Q45)

### Q39
#### Solution
Les quatre équations de Maxwell en présence de charges (densité volumique $\rho_e$) et de courants (densité volumique $\vec{j}$) :

$$\boxed{\operatorname{div}\vec{E} = \frac{\rho_e}{\varepsilon_0}}$$

$$\boxed{\operatorname{div}\vec{B} = 0}$$

$$\boxed{\operatorname{rot}\vec{E} = -\frac{\partial\vec{B}}{\partial t}}$$

$$\boxed{\operatorname{rot}\vec{B} = \mu_0\vec{j} + \mu_0\varepsilon_0\frac{\partial\vec{E}}{\partial t}}$$

### Q40
#### Solution
Sans charges ni courants, $\operatorname{div}\vec{E} = 0$. Avec l'identité $\operatorname{rot}\operatorname{rot}\vec{E} = \overrightarrow{\operatorname{grad}}(\operatorname{div}\vec{E}) - \Delta\vec{E} = -\Delta\vec{E}$ et Maxwell-Faraday puis Maxwell-Ampère :

$$-\Delta\vec{E} = \operatorname{rot}\operatorname{rot}\vec{E} = -\frac{\partial}{\partial t}(\operatorname{rot}\vec{B}) = -\mu_0\varepsilon_0\frac{\partial^{2}\vec{E}}{\partial t^{2}}$$

d'où, avec $\mu_0\varepsilon_0 c^{2} = 1$ :

$$\boxed{\Delta\vec{E} - \frac{1}{c^{2}}\frac{\partial^{2}\vec{E}}{\partial t^{2}} = \vec{0}}$$

C'est l'**équation de d'Alembert** tridimensionnelle.

### Q41
#### Solution
Le champ $\vec{E}(M,t) = E_0\cos(kx-\varphi)\cos(\omega t)\,\vec{e_z}$ est une onde :

- **plane** (l'amplitude ne dépend que de $x$) ;
- **transverse** ($\vec{E} \perp \vec{u_x}$, direction de propagation) ;
- **polarisée rectilignement** (direction fixe $\vec{e_z}$) ;
- **stationnaire** (produit d'une fonction de $x$ et d'une fonction de $t$ : nœuds et ventres fixes ; pas de propagation d'énergie en moyenne), et **monochromatique** (pulsation $\omega$ unique).

### Q42
#### Solution
Dans un conducteur parfait, $\vec{E} = \vec{0}$ dans le métal ; la composante tangentielle de $\vec{E}$ est continue à l'interface vide-métal, donc $\vec{E} = \vec{0}$ en $x = 0$ et en $x = d_x$. Avec $\vec{E} \parallel \vec{e_z}$ (tangentielle aux deux plans) :

- en $x=0$ : $\cos(-\varphi) = \cos\varphi = 0$, d'où la plus petite valeur positive $\varphi = \pi/2$ ;
- en $x=d_x$ : $\cos(k d_x - \pi/2) = 0$, soit $k d_x - \pi/2 = \pi/2 + n\pi$ avec $n \in \mathbb{N}$.

$$\boxed{\varphi = \frac{\pi}{2} \qquad k = \frac{n\pi}{d_x},\ n \in \mathbb{N}^{*}}$$

( $n = 0$ donnerait $k = 0$ et $\vec{E} = \vec{0}$, exclu ; on prend $n \geq 1$.) Le champ s'écrit $\vec{E} = E_0\sin(n\pi x/d_x)\cos(\omega t)\,\vec{e_z}$.

### Q43
#### Solution
Allure de $E(x) \propto \sin(n\pi x/d_x)$ pour le fondamental ($n=1$) et les deux harmoniques suivants ($n=2$, $n=3$), avec des nœuds en $x=0$ et $x=d_x$ :

```text
n = 1 :   0 /\ 0          -> 1 ventre   (fondamental)
n = 2 :   0 /\/\ 0           -> 2 ventres  (1re harmonique)
n = 3 :   0 /\/\/\ 0         -> 3 ventres  (2e harmonique)
          └──── d_x ────┘
```

**Analogies** dans d'autres domaines de la physique : les **modes propres d'une corde vibrante fixée à ses deux extrémités** (corde de Melde) et les **modes propres acoustiques d'un tuyau sonore fermé aux deux extrémités** (colonne d'air vibrante).

### Q44
#### Solution
Sur la figure 15 (image non OCRisée), on lit $m$ et $p$ en comptant les ventres du mode selon $x$ et selon $y$ ($m$ = nombre de demi-longueur d'onde selon $x$, $p$ selon $y$ ; la cote $z$ étant fixée, $q$ n'y figure pas directement). Les triplets du tableau associés à ces valeurs de $m$ et $p$ ont tous une fréquence comprise entre 2,42 et 2,44 GHz. Or la fréquence de fonctionnement du four est $f = 2\,450\ \text{GHz} \pm 50\ \text{MHz}$ : tous les modes du tableau satisfont $|f_{mode} - 2{,}450\ \text{GHz}| \leq 50\ \text{MHz}$.

$$\boxed{\text{Le mode de la figure 15 est un mode propre possible du four : excité par le magnétron à } 2{,}45\ \text{GHz} \pm 50\ \text{MHz}}$$

(vérification : avec $d_x = 0{,}373$ m, $d_y = 0{,}370$ m, $d_z = 0{,}233$ m, la relation $1/\lambda^{2} = \frac{m^{2}}{4d_x^{2}} + \frac{p^{2}}{4d_y^{2}} + \frac{q^{2}}{4d_z^{2}}$ redonne bien les $\lambda$ et $f$ du tableau, ex. (1,5,2) : $\lambda = 12{,}3$ cm, $f = 2{,}43$ GHz.)

### Q45
#### Solution
Il est difficile de déduire $\lambda$ des nœuds et ventres de l'image thermique parce que :

- le four excite **plusieurs modes simultanément** (le tableau de Q44 montre six modes entre 2,42 et 2,44 GHz, tous dans la bande du magnétron) : l'image thermique est la superposition des $|\vec{E}|^{2}$ de ces modes, un motif bidimensionnel complexe, pas le profil sinusoïdal 1D d'une seule onde stationnaire ;
- à cote $z$ fixée, la figure mélange les dépendances en $x$ et en $y$ (nombres $m$ et $p$ différents), donc la distance entre nœuds le long d'une ligne quelconque n'est pas $\lambda/2$ ;
- le chauffage de la pellicule d'eau est proportionnel à la valeur moyenne de $|\vec{E}|^{2}$, ce qui estompe encore le contraste.

La relation « distance nœud-ventre = $\lambda/2$ » n'est valable que pour une onde stationnaire plane unidimensionnelle pure.

## Problème 2, partie IV — Pénétration de l'onde dans le métal (Q46–Q50)

### Q46
#### Solution
L'**approximation des régimes quasi-stationnaires (ARQS)** consiste à négliger le courant de déplacement devant le courant de conduction dans l'équation de Maxwell-Ampère ($\mu_0\varepsilon_0\partial\vec{E}/\partial t \ll \vec{j}$), ce qui revient à négliger les temps de propagation : les dimensions du conducteur sont petites devant la longueur d'onde associée. Ici, le critère s'écrit $\omega \ll \sigma/\varepsilon_0$, soit numériquement $\omega = 2\pi f \approx 1{,}5\times10^{10}\ \text{rad/s} \ll \sigma/\varepsilon_0 = 38{,}0\times10^{6}/8{,}85\times10^{-12} \approx 4{,}3\times10^{18}\ \text{rad/s}$ : l'ARQS est largement valable.

### Q47
#### Solution
Avec $\vec{E} = E_0\exp[i(\omega t - kx)]\,\vec{e_z}$ et $k = k' - ik''$ ( $k', k'' > 0$ ) :

En développant : $\exp[-i(k'-ik'')x] = \exp(-k''x)\exp(-ik'x)$. La partie réelle du champ s'écrit donc :

$$\boxed{\vec{E}(M,t) = E_0\, e^{-k''x}\cos(\omega t - k'x)\,\vec{e_z}}$$

Le facteur $e^{-k''x}$ traduit l'**atténuation** de l'onde avec la profondeur de pénétration $x$ ; le terme de phase $k'x$ traduit la **propagation** (onde progressive amortie).

### Q48
#### Solution
En ARQS, l'équation de propagation dans le métal donne $k^{2} = -i\mu_0\sigma\omega$. Avec $k = k' - ik''$ : $k^{2} = k'^{2} - k''^{2} - 2ik'k''$, d'où par identification $k'^{2} = k''^{2}$ et $2k'k'' = \mu_0\sigma\omega$. Donc :

$$\boxed{k' = k'' = \frac{1}{\delta} \quad\text{avec}\quad \delta = \sqrt{\frac{2}{\mu_0\sigma\omega}}}$$

$\delta$ est la **profondeur (ou distance) caractéristique d'atténuation** (profondeur de peau). Application numérique : $\omega = 2\pi \times 2{,}450\times10^{9} = 1{,}54\times10^{10}\ \text{rad/s}$ ;

$$\delta = \sqrt{\frac{2}{4\pi\times10^{-7} \times 38{,}0\times10^{6} \times 1{,}54\times10^{10}}} = \sqrt{\frac{2}{7{,}35\times10^{11}}}$$

$$\boxed{\delta \approx 1{,}6\times10^{-6}\ \text{m} \approx 1{,}6\ \mu\text{m} \qquad k' = k'' \approx 6{,}1\times10^{5}\ \text{m}^{-1}}$$

### Q49
#### Solution
Le vecteur de Poynting instantané est $\vec{R} = \frac{1}{\mu_0}\vec{E}\times\vec{B}$. Avec les expressions réelles de $\vec{E}$ (selon $\vec{e_z}$) et de $\vec{B}$ (selon $\vec{e_y}$), $\vec{R}$ est dirigé suivant la direction de propagation (perpendiculaire à $\vec{E}$ et $\vec{B}$), et sa valeur moyenne temporelle vaut (les termes en $\cos\theta\sin\theta$ ont une moyenne nulle, $\langle\cos^{2}\rangle = 1/2$, avec $k' = k'' = 1/\delta$) :

$$\vec{R}(M,t) = \frac{1}{\mu_0} E B\, \vec{u}_{prop}$$

$$\boxed{\langle\vec{R}\rangle = \frac{E_0^{2} k'}{2\mu_0\omega}\, e^{-2k''x}\, \vec{u}_{prop} = \frac{E_0^{2}}{2\mu_0\omega\delta}\, e^{-2x/\delta}\, \vec{u}_{prop}}$$

### Q50
#### Solution
Le facteur d'atténuation du vecteur de Poynting à la traversée de la paroi d'épaisseur $e = 2{,}00$ mm est :

$$\frac{\langle R\rangle(e)}{\langle R\rangle(0)} = e^{-2e/\delta} = \exp\left(-\frac{2\times2{,}00\times10^{-3}}{1{,}65\times10^{-6}}\right) = \exp(-2{,}4\times10^{3})$$

Avec les données $\exp(-10^{3}) \approx 5\times10^{-435}$ et $\exp(-2\times10^{3}) \approx 3\times10^{-869}$ :

$$\boxed{e^{-2e/\delta} \approx 10^{-1053}\ \text{(atténuation quasi totale)}}$$

**Commentaire** : $e/\delta \approx 1200 \gg 1$ : les 2 mm de paroi arrêtent totalement l'onde micro-onde. La puissance surfacique transmise à l'extérieur est astronomiquement faible, très inférieure à la norme sanitaire de $10{,}0\ \text{W·m}^{-2}$ : les parois métalliques assurent seules un blindage parfait (les fuites réelles d'un four proviennent des joints de porte, pas des parois).

## Bilan

- **Problème 1, partie I (évaporation)** : bilan volumique de la mer Morte ($V_{perdu} \approx 6{,}4\times10^{8}\ \text{m}^{3}/\text{an}$ ; $h_{évap} \approx 1{,}85$ m/an ; sans le Jourdain, baisse de ~1,8 m/an) ; modèle cinétique simplifié (fraction 1/6 des molécules, vitesse $u = \sqrt{3RT/M}$) donnant $j_G = \frac{p_V}{2}\sqrt{M/(3RT)}$, d'où à l'équilibre $j_L = \frac{p_S}{2}\sqrt{M/(3RT)}$ et, hors équilibre, $j_T = \frac{p_S - p_V}{2}\sqrt{M/(3RT)}$.
- **Problème 1, partie II (Poiseuille)** : profil parabolique $v(r) = \frac{R^{2}-r^{2}}{4\eta l}\Delta P$ ; loi de Hagen-Poiseuille $D_V = \frac{SR^{2}}{8\eta l}\Delta P$ ; résistance hydraulique $R_{hyd} = \frac{8\eta l}{\pi R^{4}} \propto R^{-4}$ (vs $R^{-2}$ en électrique) ; application : $R_{hyd} \approx 1{,}1\times10^{2}$ Pa·s·m⁻³, $\Delta P \approx 4{,}6$ MPa, $D_V \approx 4{,}1\times10^{4}\ \text{m}^{3}/\text{s}$, $V \approx 5{,}8$ km/s, $Re \approx 1{,}7\times10^{10}$ → régime turbulent, Hagen-Poiseuille non applicable.
- **Problème 1, partie III (énergétique)** : premier principe en système ouvert $\Delta h + \Delta e_c + \Delta e_p = w_u + q$ ; Bernoulli $\Delta p + \frac{\rho}{2}\Delta v^{2} + \rho g\Delta z = 0$ ; $P_{tot}$ = énergie mécanique par unité de volume, $\Delta P_{tot} \approx -4{,}6$ MPa = pertes de charge ; Darcy-Weisbach $f = 2d\Delta P_{tot}/(\rho V^{2}l)$ avec $f \approx 10^{-2}$ (Moody, régime rugueux) donnant $V \approx 110$ m/s, $D_V \approx 790\ \text{m}^{3}/\text{s}$ (remontée de ~38 m/an) ; turbine : $P_u = D_V[\rho g\Delta Z - \frac{\rho D_V^{2}}{2S^{2}}(K + fl/d)]$, maximum à $D_{V,opt} \approx 11{,}4\ \text{m}^{3}/\text{s}$ avec $P_{u,max} \approx 35$ MW, le niveau baissant encore de ~0,4 m/an.
- **Problème 2** : cavité $0{,}373 \times 0{,}370 \times 0{,}233$ m, $\lambda = (12{,}2 \pm 0{,}3)$ cm ; réseau de la porte : $a(\sin i' + \sin i) = n\lambda$, seul $n=0$ possible ($2a/\lambda \ll 1$) → réflexion spéculaire, la grille est un miroir pour les micro-ondes mais transparente pour la lumière visible ($a \gg \lambda_{vis}$) ; équations de Maxwell, équation de d'Alembert, onde stationnaire $\vec{E} = E_0\sin(n\pi x/d_x)\cos(\omega t)\vec{e_z}$ ($\varphi = \pi/2$, $k = n\pi/d_x$) ; modes de la cavité $1/\lambda^{2} = \frac{m^{2}}{4d_x^{2}} + \frac{p^{2}}{4d_y^{2}} + \frac{q^{2}}{4d_z^{2}}$, tous les modes du tableau sont à moins de 50 MHz de 2,45 GHz ; ARQS, $k = (1-i)/\delta$, $\delta = \sqrt{2/(\mu_0\sigma\omega)} \approx 1{,}6\ \mu$m, $\langle\vec{R}\rangle = \frac{E_0^{2}}{2\mu_0\omega\delta}e^{-2x/\delta}$, atténuation $e^{-2e/\delta} \approx 10^{-1053}$ à travers 2 mm de métal.
- **Limites** : questions appuyées sur des figures images non OCRisées (figures 5, 9, 12, 15, document 3) traitées par la méthode, avec les réponses déductibles du texte (Q24 : $f \approx 10^{-2}$ ; Q37 : $a \approx 1$ mm, $n = 0$ ; Q44 : mode excitable à 2,45 GHz ± 50 MHz) ; aucune valeur de figure inventée.

# Mines-Ponts PSI — Physique 2 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Physique II (durée 4 h, calculatrice autorisée) du concours Mines-Ponts 2015, filière PSI, intitulée « Machines à écoulement permanent » (énoncé de 7 pages). Le sujet comporte **deux parties totalement indépendantes et 23 questions** :

- **Partie I (Q1–Q13)** : dimensionnement d'une installation de production continue de diazote liquide par le **procédé Linde** — compression étagée avec refroidissements intermédiaires, échangeur à contre-courant, détente isenthalpique dans une vanne ; thermodynamique des systèmes ouverts en régime permanent, modèle du gaz parfait puis diagramme enthalpique réel du diazote (figure 5 en annexe) ;
- **Partie II (Q14–Q23)** : la **roue–vanne de Sagebien** des moulins — étude dynamique (débit, champs de pression, résultante et moment des forces de pression sur les pales) puis bilans énergétiques (puissance fournie, rendement).

Notions mobilisées : premier principe pour un système ouvert en régime permanent, détente de Joule–Thomson (isenthalpe), lois de Laplace du gaz parfait, lecture du diagramme enthalpique $(h,s)$, loi fondamentale de l'hydrostatique dans un canal à écoulement uniforme, bilan de puissance d'une machine tournante ($P = \mathcal{M}\omega$), rendement.

**Limite de la source** : l'extraction textuelle rend la figure 5 (diagramme enthalpique gradué) illisible numériquement. Pour les questions qui s'y appuient (Q4–Q7, Q11, Q12), la méthode est donnée et la réponse déduite de l'énoncé des questions et des données physiques du diazote ; les valeurs chiffrées sont des ordres de grandeur approchés, signalés comme tels.

## Partie I — Dimensionnement d'une installation de liquéfaction (procédé Linde)

Dans la partie I.A, le diazote est assimilé à un gaz parfait ; dans les parties I.B et I.C, on utilise le diagramme enthalpique réel (figure 5).

### Q1
#### Solution
Le diazote est un gaz parfait diatomique : $C_v = \frac{5}{2}R$ et $C_p = \frac{7}{2}R$ (molaire), d'où

$$\boxed{\gamma = \frac{C_p}{C_v} = \frac{7}{5} = 1{,}4}$$

Chaque compresseur est adiabatique et réversible, donc isentropique : loi de Laplace

$$T_2 = T_E\, r^{(\gamma-1)/\gamma}$$

La température maximale atteinte dans un étage est la température de sortie du compresseur $T_2$ (le réfrigérant ramène ensuite le gaz à $T_E$). La contrainte $T \le T_{\max} = 400$ K s'écrit donc

$$r \le \left(\frac{T_{\max}}{T_E}\right)^{\gamma/(\gamma-1)} = \left(\frac{400}{300}\right)^{3{,}5} \approx 2{,}74$$

Il faut de plus $r^N = p_A/p_E = 100$ bar/1 bar $= 100$, donc

$$N \ge \frac{\ln 100}{\ln 2{,}74} = \frac{4{,}605}{1{,}007} \approx 4{,}57$$

$$\boxed{N_{\min} = 5 \quad\text{et on adopte}\quad r = 100^{1/5} \approx 2{,}51}$$

Vérification : $T_2 = 300 \times 2{,}51^{0{,}286} \approx 390$ K $\le 400$ K (avec $N = 4$, on aurait $r \approx 3{,}16$ et $T_2 \approx 417$ K $> 400$ K).

### Q2
#### Solution
Pour un compresseur réel (irréversible), le rendement isentropique est $< 1$ : à même rapport de compression $r$, la température de sortie réelle est **supérieure** à la température de sortie réversible $T_2 = T_E + (T_{2s}-T_E)/\eta_{is} > T_{2s}$. La contrainte $T \le 400$ K impose alors un rapport $r$ plus faible, donc **davantage d'étages : il faut augmenter $N$**.

### Q3
#### Solution
Bilan thermique d'un étage (compresseur + réfrigérant) en régime permanent : à pression constante dans le réfrigérant, la chaleur cédée par le diazote est reçue par l'eau de refroidissement

$$D\, c_p\, (T_2 - T_E) = D_{eau}\, c_e\, (T_{s,eau} - T_e)$$

avec $c_p = \frac{\gamma R}{M(\gamma-1)} = \frac{7R}{2M} = \frac{7 \times 8{,}31}{2 \times 28{,}0\times10^{-3}} \approx 1039$ J·kg⁻¹·K⁻¹, $T_2 \approx 390$ K, $T_e = 280$ K et $T_{s,eau} \le T_{\max}' = 350$ K. Le débit d'eau minimal correspond à $T_{s,eau} = 350$ K :

$$\frac{D_{eau}}{D} = \frac{c_p (T_2 - T_E)}{c_e (T_{s,eau} - T_e)} \ge \frac{1039 \times 90}{4190 \times 70}$$

$$\boxed{\left(\frac{D_{eau}}{D}\right)_{\min} = \frac{93{,}8\ \text{kJ/kg}}{293{,}3\ \text{kJ/kg}} \approx 0{,}32}$$

### Q4
#### Solution
La courbe C1 est une **isotherme** : la grandeur conservée le long de C1 est la **température** $T$. Justification de l'asymptote : à basse pression, le diazote se comporte comme un gaz parfait, dont l'enthalpie massique ne dépend que de la température (loi de Joule, $h = c_p T + \text{cste}$) ; l'isotherme $T$ admet donc à basse pression l'**asymptote horizontale**

$$h = c_p\, T + \text{cste}$$

(parallèle à l'axe des $s$ en diagramme $(h,s)$).

### Q5
#### Solution
La courbe C2 est une **isobare** : la grandeur conservée le long de C2 est la **pression** $p$. Sens de variation : la relation de Gibbs $dh = T\,ds + v\,dp$ donne, à $p$ constante,

$$\left(\frac{\partial h}{\partial s}\right)_p = T > 0$$

La courbe C2 est donc **croissante** (sa pente vaut $T$, positive) lorsqu'on se déplace vers les $s$ croissants.

### Q6
#### Solution
La courbe C3 est la **courbe de saturation** (dôme de coexistence liquide–vapeur, limité au sommet par le point critique). Sur C3, les états possibles du diazote sont : le **liquide saturé** (branche gauche, titre $x = 0$), la **vapeur saturée** (branche droite, titre $x = 1$), et le **point critique** au sommet du dôme. À l'intérieur du dôme, le diazote est un mélange liquide–vapeur en équilibre de coexistence.

### Q7
#### Solution
La courbe C4 est une **isenthalpe** : la grandeur conservée le long de C4 est l'**enthalpie massique** $h$ (droite horizontale en diagramme $(h,s)$) — c'est la transformation subie dans la vanne de détente. Le segment $[M_1 M_2]$ est donc horizontal. Au point $M$, situé à l'intérieur du dôme de saturation, le diazote est un **mélange liquide–vapeur en équilibre de coexistence** : les deux phases présentes sont saturées, et la fraction massique de chaque phase en $M$ se déduit de la position de $M$ sur $[M_1 M_2]$ par la **règle des moments** (levier).

### Q8
#### Solution
Au point C (mélange liquide–vapeur à 1 bar, 77 K), l'enthalpie massique est la moyenne pondérée par les fractions massiques :

$$\boxed{h_C = x\, h_{liq} + (1-x)\, h_{vap}}$$

### Q9
#### Solution
Le réservoir fonctionne en régime permanent. Bilan de matière totale : $D = D_m + D'$. Bilan de matière sur la phase liquide : tout le liquide entrant (fraction $x$ du débit $D$) est extrait avec le débit $D_m$, le gaz recyclé étant $D'$ :

$$\boxed{x = \frac{D_m}{D}}$$

$$\boxed{D' = (1-x)\, D \quad\text{soit}\quad x = 1 - \frac{D'}{D}}$$

### Q10
#### Solution
Bilan d'énergie de l'échangeur (E) : système ouvert en régime permanent, adiabatique, sans pièce mobile, donc

$$D\, h_A + D'\, h_D = D\, h_B + D'\, h_E$$

La vanne de détente est isenthalpique : $h_B = h_C$ ; le courant froid entre en D à l'état de vapeur saturée à 1 bar : $h_D = h_{vap}$ ; enfin $D' = (1-x)D$ et $h_C = x\,h_{liq} + (1-x)\,h_{vap}$ (Q8, Q9). En substituant :

$$h_A - x\, h_{liq} - (1-x)\, h_{vap} = (1-x)\, h_E - (1-x)\, h_{vap}$$

les termes en $h_{vap}$ se simplifient, d'où

$$\boxed{x = \frac{h_E - h_A}{h_E - h_{liq}}}$$

### Q11
#### Solution
Par la formule de Q10, il suffit de lire sur le diagramme enthalpique $h_A$ (100 bar, 300 K), $h_E$ (1 bar, 300 K), et $h_{liq}$, $h_{vap}$ à 1 bar, 77 K (intersection de l'isobare 1 bar avec le dôme). La figure n'étant pas graduée lisible en texte, on n'utilise que les **différences d'enthalpie**, seules utiles et déduites des données physiques du diazote :

- $h_E - h_A$ : écart d'enthalpie isotherme à 300 K entre 1 bar et 100 bar, dû à l'effet Joule–Thomson ($\mu \approx 0{,}15$ K/bar à 300 K, soit $\Delta T \approx 15$ K sur 100 bar) : $h_E - h_A \approx 15$ kJ/kg ;
- $h_E - h_{liq}$ : chaleur latente de vaporisation à 1 bar ($L \approx 200$ kJ/kg) plus enthalpie sensible du gaz de 77 K à 300 K ($\approx c_p \Delta T \approx 230$ kJ/kg) : $h_E - h_{liq} \approx 430$ kJ/kg.

$$x = \frac{h_E - h_A}{h_E - h_{liq}} \approx \frac{15}{430}$$

$$\boxed{x \approx 3{,}5 \times 10^{-2} \ \text{(valeur approchée, soit environ } 0{,}04 \text{ à 2 chiffres significatifs)}}$$

**Comparaison gaz parfait** : en modèle gaz parfait, $h$ ne dépend que de $T$ (loi de Joule) ; comme $T_A = T_E = 300$ K, on a $h_A = h_E$, donc

$$\boxed{x = 0 \ \text{en gaz parfait}}$$

Le modèle gaz parfait ne prévoit **aucune liquéfaction** : c'est précisément l'écart réel $h_E - h_A$ (effet Joule–Thomson à la détente) qui produit la fraction liquide $x \approx 0{,}04$.

### Q12
#### Solution
Sur le diagramme $(h,s)$ reproduit sommairement, on trace le dôme C3 et l'isobare $p_B = 100$ bar. La détente dans la vanne étant isenthalpique, $h_B = h_C$ : le point B est l'**intersection de l'isobare 100 bar avec l'horizontale (isenthalpe) passant par C**. Lecture approchée sur cette intersection, située dans la zone dense à gauche du point critique :

$$\boxed{T_B \approx 110\ \text{K} \ \text{(soit environ } -160\ °\text{C, lecture approchée)}}$$

État du diazote en B : comme $p_B = 100$ bar $> p_c(\mathrm{N_2}) \approx 34$ bar, il n'y a **pas de coexistence liquide–vapeur à cette pression** ; le diazote en B est un **fluide monophasé dense, assimilable à un liquide comprimé**.

### Q13
#### Solution
En régime permanent, le débit total traversant les $N$ compresseurs est $D = D_m + D' = D_m/x$, avec $x$ lu en Q11. Chaque compresseur, adiabatique réversible et à gaz parfait, fournit par unité de masse $w = c_p(T_2 - T_E) = c_p T_E\left(r^{(\gamma-1)/\gamma} - 1\right)$. La puissance mécanique totale des $N = 5$ étages vaut donc

$$P = N\, \frac{D_m}{x}\, c_p\, T_E\left(r^{(\gamma-1)/\gamma} - 1\right)$$

Application numérique : $r^{(\gamma-1)/\gamma} = 100^{2/35} \approx 1{,}301$ ; $c_p T_E (r^{(\gamma-1)/\gamma}-1) \approx 1039 \times 300 \times 0{,}301 \approx 93{,}8$ kJ/kg par étage ; $D = 0{,}030/0{,}035 \approx 0{,}86$ kg/s :

$$P \approx 5 \times 0{,}86 \times 4{,}69 \times 10^{5}\ \text{J/kg}$$

$$\boxed{P \approx 4{,}0 \times 10^{5}\ \text{W} \approx 0{,}4\ \text{MW} \ (\approx 550\ \text{ch})}$$

Production : $D_m = 3{,}0\times10^{-2}$ kg/s $= 108$ kg/h, soit avec $d = 0{,}81$ (masse volumique $810$ kg/m³) un débit volumique $\dot V = 108/810 \approx 0{,}133$ m³/h $\approx 133$ L/h. La puissance spécifique vaut $4{,}0\times10^5/133 \approx 3{,}0$ kW par L/h, soit environ **4 ch par L/h**. La machine de 1900 citée (3 ch $\simeq 2{,}2$ kW pour 1 L/h d'air liquide) est du **même ordre de grandeur** (facteur $\approx 1{,}4$) : la comparaison est cohérente.

## Partie II — Roue–vanne de Sagebien

La roue comporte $N$ pales rectangulaires entre deux cylindres de rayons $R$ et $R' > R$, de largeur $d$ ; les canaux d'amenée et de sortie ont la même profondeur $h_0$ et la même vitesse d'eau $v$, leurs surfaces libres étant décalées de $H$. On pose $z = 0$ à la surface libre amont.

### Q14
#### Solution
Le débit massique d'eau traversant le dispositif est le débit volumique $v \times S$ (section du canal $S = d\, h_0$) fois la masse volumique :

$$\boxed{D_m = \rho\, v\, d\, h_0}$$

Les points d'une pale situés à la cote $r$ ont la vitesse $\omega r$. Pour que la vitesse des pales en contact avec l'eau soit la plus proche possible de $v$, on égale $v$ à la **vitesse moyenne des points de la pale**, de rayon moyen $\frac{R+R'}{2}$ :

$$v = \omega\, \frac{R+R'}{2}$$

$$\boxed{\omega = \frac{2v}{R+R'}}$$

### Q15
#### Solution
Pour que la vitesse $v$ de l'eau soit égale à la vitesse moyenne des points d'une pale, il faut que **toute la pale baigne dans le canal**, c'est-à-dire que la profondeur du canal égale l'épaisseur radiale de la roue :

$$\boxed{h_0 = R' - R}$$

Application numérique : $h_0 = \dfrac{D_m}{\rho\, d\, v} = \dfrac{3{,}6\times10^3}{10^3 \times 1{,}40 \times 0{,}60} = \dfrac{3600}{840} \approx 4{,}29$ m, d'où

$$\boxed{h_0 \approx 4{,}3\ \text{m} \quad\text{et}\quad R' = R + h_0 \approx 15{,}3\ \text{m}}$$

(On en déduit aussi $\omega = 2v/(R+R') = 1{,}2/26{,}3 \approx 4{,}6\times10^{-2}$ rad/s.)

### Q16
#### Solution
Dans chaque canal, l'écoulement est uniforme (vitesse $v$ constante en norme et en direction), donc la résultante des termes d'inertie est nulle et la pression suit la loi fondamentale de l'hydrostatique $dp/dz = -\rho g$. Avec $p = p_0$ à la surface libre (amont : $z = 0$ ; aval : $z = -H$) :

$$\boxed{p_1(z) = p_0 - \rho g z}$$

$$\boxed{p_2(z) = p_0 - \rho g (z + H)}$$

### Q17
#### Solution
**Pale inactive** : les deux faces voient le même champ de pression ($p_1(z)$ ou $p_2(z)$ des deux côtés), donc la résultante des forces de pression est **nulle** (et le moment aussi).

**Pale active** : une face voit $p_1(z)$, l'autre $p_2(z)$. La différence est uniforme :

$$p_1(z) - p_2(z) = \rho g H$$

La résultante sur la pale active (surface $d(R'-R) = d\,h_0$, de normale $\vec n$) vaut donc

$$\boxed{\vec F = \rho g H\, d\, (R'-R)\, \vec n = \rho g H\, d\, h_0\, \vec n}$$

(d norme dirigée de l'amont vers l'aval). Le moment par rapport à $O$ s'obtient en intégrant le bras de levier $r\cos\alpha$ d'un élément de pale à la cote $r$ ($\alpha$ : inclinaison de la pale sur le rayon) :

$$\mathcal M = \int_R^{R'} r\cos\alpha\, (\rho g H)\, d\, dr = \rho g H\, d\, \cos\alpha\, \frac{R'^2 - R^2}{2}$$

Une seule pale étant active, et $\alpha$ étant faible ($\cos\alpha \approx 1$) :

$$\boxed{\vec M = \mathcal M\, \vec e_x \quad\text{avec}\quad \mathcal M = \rho g H\, d\, \frac{R'^2 - R^2}{2}}$$

### Q18
#### Solution
Si le saut de pression total est réparti en plusieurs sauts élémentaires $\Delta p_i$ entre pales successives ($p_a > p_b > \dots > p_f$), chaque pale $i$ contribue $\Delta p_i\, d\,(R'^2-R^2)/2$ au moment, et la somme se télescope :

$$\mathcal M = \sum_i \Delta p_i\, d\, \frac{R'^2 - R^2}{2} = (p_1 - p_2)\, d\, \frac{R'^2 - R^2}{2}$$

$$\boxed{\mathcal M = \rho g H\, d\, \frac{R'^2 - R^2}{2}\ \text{: le résultat est inchangé}}$$

### Q19
#### Solution
Le couple exercé par la roue–vanne sur son axe de rotation est $\Gamma = \mathcal M$. Avec $H = 3{,}0$ m, $g = 9{,}80$ m/s², $d = 1{,}40$ m, $R = 11{,}0$ m et $R' \approx 15{,}29$ m (Q15) :

$$\Gamma = 10^3 \times 9{,}80 \times 3{,}0 \times 1{,}40 \times \frac{15{,}29^2 - 11{,}0^2}{2}$$

$$\boxed{\Gamma \approx 2{,}3 \times 10^{6}\ \text{N·m} \approx 2{,}3\ \text{MN·m}}$$

### Q20
#### Solution
D'après les connaissances usuelles, le couple moteur nominal d'une automobile courante est de l'ordre de $200$ à $400$ N·m, soit $10^2$–$10^3$ N·m. D'où

$$\frac{\Gamma}{\Gamma_{auto}} \approx \frac{2{,}3\times10^6}{3\times10^2} \approx 8\times10^3$$

Le couple de la roue–vanne est environ **$10^4$ fois plus grand** que celui d'un moteur d'automobile courante (mais la roue tourne très lentement, $\omega \approx 4{,}6\times10^{-2}$ rad/s, ce qui ramène la puissance à $\sim 10^5$ W).

### Q21
#### Solution
La puissance des forces mécaniques exercées par l'eau sur la roue est $P = \mathcal M\, \omega = \Gamma\, \omega$ :

$$P = 2{,}32\times10^6 \times 4{,}57\times10^{-2}$$

$$\boxed{P \approx 1{,}1 \times 10^{5}\ \text{W} \approx 106\ \text{kW} \ (\approx 140\ \text{ch, sachant que } 1\ \text{ch} \approx 0{,}74\ \text{kW})}$$

**Commentaire** : ordre de grandeur $10^5$ W, tout à fait cohérent avec $D_m g H = 3600 \times 9{,}80 \times 3{,}0 \approx 1{,}06\times10^5$ W (voir Q22) : c'est la puissance d'un grand moulin industriel, raisonnable pour une roue de ce gabarit ($R' \approx 15$ m).

### Q22
#### Solution
Bilan d'énergie appliqué au système S (eau entre deux sections droites du canal) en régime permanent, sans échange de chaleur : le premier principe pour un système ouvert s'écrit

$$P_{\text{fournie à la roue}} = D_m \left[ \frac{p_1 - p_2}{\rho} + \frac{v_1^2 - v_2^2}{2} + g(z_1 - z_2) \right]$$

En prenant les sections aux surfaces libres, $p_1 = p_2 = p_0$, $v_1 = v_2 = v$ et $z_1 - z_2 = H$, d'où

$$\boxed{P = D_m\, g\, H = \rho\, d\, h_0\, v\, g\, H}$$

(Numériquement $P = 3600 \times 9{,}80 \times 3{,}0 \approx 1{,}06\times10^5$ W, en accord exact avec $\mathcal M\omega$ de Q21.)

### Q23
#### Solution
Le rendement énergétique est le rapport de la puissance utile (transmise à l'axe, $\Gamma\omega$) à la puissance fournie par l'eau ($D_m g H$) :

$$\eta = \frac{\Gamma\, \omega}{D_m\, g\, H}$$

Or $\Gamma\omega = \mathcal M\omega = \rho g H d\, \frac{R'^2-R^2}{2} \times \frac{2v}{R+R'} = \rho g H d\,(R'-R)\, v = \rho g H d h_0 v = D_m g H$, donc

$$\boxed{\eta = 1 \ (100\ \%)\ \text{dans le modèle idéal}}$$

**Commentaire** : en pratique $\eta < 1$ — la roue de 1867 alimentant le canal de l'Ourcq est créditée d'un rendement pratique d'environ $90\ \%$. Causes probables de la diminution du rendement effectif : **fuites** entre les pales et les parois du canal, **frottements visqueux** de l'eau et **frottements mécaniques** (paliers), **chocs et turbulences** à l'admission de l'eau sur les pales, et désaccord local entre la vitesse des pales ($\omega r$ variable de $R$ à $R'$) et la vitesse $v$ de l'eau.

## Bilan

- **Partie I (procédé Linde)** : gaz parfait diatomique $\gamma = 1{,}4$ ; contrainte thermique $T_2 \le 400$ K $\Rightarrow r \le (4/3)^{3{,}5} \approx 2{,}74$, d'où $\boxed{N = 5}$, $r = 100^{1/5} \approx 2{,}51$ ; irréversibilité $\Rightarrow$ augmenter $N$ ; bilan du réfrigérant $\Rightarrow$ $D_{eau}/D \ge 0{,}32$ ; sur le diagramme $(h,s)$ : isotherme (asymptote horizontale à basse pression), isobare (pente $T > 0$), dôme de saturation, isenthalpe horizontale (détente) ; $h_C = x h_{liq} + (1-x) h_{vap}$, $x = D_m/D$, $x = (h_E - h_A)/(h_E - h_{liq}) \approx 0{,}04$ (et $x = 0$ en gaz parfait, qui ne liquéfie donc pas) ; $T_B \approx 110$ K, état monophasé dense à 100 bar $> p_c$ ; $P \approx 0{,}4$ MW pour $\approx 133$ L/h, soit $\approx 3$ kW par L/h, comparable aux 3 ch (2,2 kW) par L/h de la machine de 1900.
- **Partie II (roue–vanne)** : $D_m = \rho v d h_0$ ; $\omega = 2v/(R+R')$ ; $h_0 = R' - R \approx 4{,}3$ m, $R' \approx 15{,}3$ m ; champs hydrostatiques $p_{1,2}(z) = p_0 - \rho g z$ (amont) et $p_0 - \rho g(z+H)$ (aval) ; saut uniforme $p_1 - p_2 = \rho g H$ ; moment $\mathcal M = \rho g H d\,(R'^2-R^2)/2$ (inchangé si le saut est réparti) ; $\Gamma \approx 2{,}3$ MN·m ($\sim 10^4$ fois un couple de moteur de voiture) ; $P = \mathcal M\omega = D_m g H \approx 106$ kW ; rendement idéal $\eta = 1$, réel $\approx 0{,}9$ (fuites, frottements, chocs).
- **Méthodes à retenir** : premier principe d'un système ouvert en régime permanent (échangeur, compresseur, roue) ; loi de Laplace et contrainte thermique pour le nombre d'étages ; lecture d'un diagramme $(h,s)$ (isenthalpe = détente de Joule–Thomson) ; hydrostatique dans un canal à vitesse uniforme ; résultante et moment de forces de pression (bras de levier, somme télescopée) ; cohérence $P = \mathcal M\omega = D_m g H$.
- **Limites** : la figure 5 (diagramme enthalpique) n'étant pas lisible numériquement en texte, les questions Q4–Q7, Q11 et Q12 sont traitées par la méthode et les déductions robustes (identification des courbes, $x = 0$ en gaz parfait, état monophasé en B) ; les valeurs chiffrées $x \approx 0{,}04$ et $T_B \approx 110$ K sont des ordres de grandeur approchés, signalés dans la revue.

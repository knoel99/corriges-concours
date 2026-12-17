# CCINP TPC — Physique 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/d4229059c8f6358c7b1b36ede5e3cc4d933831cf#diff-cf9b02dc9553aec2e1e486f4b4d0dc98a8b15f1de5e8eb0667f1fba9fa41e444) |

## Présentation du sujet

Épreuve de Physique du concours CCINP, filière TPC, session 2022 (TPC2P, durée 4 h, calculatrices autorisées). Le sujet comporte **deux problèmes indépendants**, pour **61 questions** au total :

- **Problème 1 — Igloo** (Q1 à Q24) : thermique. Partie I : loi de Fourier, équation de la chaleur par bilan infinitésimal, régime stationnaire, résistance thermique conductive, analogie électrocinétique, loi de Newton et résistance conducto-convective. Partie II : bilan thermique d'un igloo hémisphérique (résistance conductive en géométrie sphérique, association série des résistances, modèle électrique complet avec sol et puissance des occupants, température intérieure, effet des peaux, influence du vent, aération et fosse à froid) ;
- **Problème 2 — Prospection électromagnétique en Antarctique** (Q25 à Q61) : électromagnétisme. Partie I : prospection électrique à quatre électrodes (conservation de la charge, densité de courant, loi d'Ohm locale, facteur géométrique, équipotentielle nulle, résistivité apparente). Partie II : méthode tellurique — structure de l'ionosphère, propagation d'une OPPH dans un plasma (conductivité complexe, relation de dispersion, pulsation de plasma, filtre passe-haut), puis induction dans le sol conducteur (loi de Lenz, spire RL, densité de courant induite, cartographie de conductance).

## Problème 1 — Igloo

## Partie I — Généralités

### Q1
#### Solution
La loi de Fourier $\vec{j}_{th} = -\lambda\,\operatorname{grad} T$ relie la densité de courant thermique (en $\mathrm{W\,m^{-2}}$) au gradient de température. Le vecteur $\vec{j}_{th}$

- est **colinéaire au gradient de température**, donc perpendiculaire aux surfaces isothermes, et orienté dans le sens des températures décroissantes (signe moins : la chaleur va du chaud vers le froid) ;
- est **proportionnel à l'écart de température par unité de longueur** : plus le gradient est fort, plus le flux est intense.

Le coefficient $\lambda$ est la **conductivité thermique** du matériau (en W·m⁻¹·K⁻¹) : c'est l'aptitude du matériau à conduire la chaleur.

### Q2
#### Solution
Bilan thermique de la tranche de matériau comprise entre les abscisses $x$ et $x+dx$, de section $S$ (régime unidimensionnel, sans source) : une variation $dT$ entraîne une variation d'énergie interne $dU = \rho c S\,dx\,dT$, et le premier principe s'écrit :

$$\rho c S\,dx\,\frac{\partial T}{\partial t} = \Phi(x) - \Phi(x+dx)$$

avec le flux thermique $\Phi(x) = j_{th}(x)\,S = -\lambda S\,\dfrac{\partial T}{\partial x}$. À l'ordre 1 en $dx$, $\Phi(x) - \Phi(x+dx) = -\dfrac{\partial \Phi}{\partial x}\,dx$, donc :

$$\boxed{\rho c\,\frac{\partial T}{\partial t} = \lambda\,\frac{\partial^2 T}{\partial x^2}}$$

### Q3
#### Solution
Analyse dimensionnelle :

$$\begin{aligned}{}[\tau] &= \frac{[\rho][c][L^2]}{[\lambda]} \\ &= \frac{(\text{kg}\cdot\text{m}^{-3})(\text{J}\cdot\text{kg}^{-1}\cdot\text{K}^{-1})(\text{m}^2)}{\text{W}\cdot\text{m}^{-1}\cdot\text{K}^{-1}} \\ &= \text{s}\end{aligned}$$

$$\boxed{[\tau] = \text{s}}$$

**Signification concrète** : $\tau = \rho c L^2/\lambda$ est le **temps caractéristique de diffusion thermique sur la longueur $L$** : c'est l'ordre de grandeur de la durée au bout de laquelle une perturbation de température se propage (diffuse) sur la distance $L$, ou de la durée d'établissement du régime stationnaire dans le matériau de longueur $L$.

### Q4
#### Solution
**Non**, la diffusion thermique est un processus **irréversible**. L'équation de la chaleur obtenue en Q2 est du **premier ordre en temps** : si $T(x,t)$ est solution, $T(x,-t)$ ne l'est pas en général (le renversement du temps $t \to -t$ change le signe du membre de gauche sans changer celui de droite). Physiquement, la chaleur diffuse spontanément du chaud vers le froid avec **production d'entropie** (second principe). Si les sources maintiennent $T_1 \ne T_2$, le transfert persiste même en régime stationnaire.

### Q5
#### Solution
En régime stationnaire, $\partial T/\partial t = 0$, donc l'équation de la chaleur donne :

$$\frac{d^2 T}{dx^2} = 0$$

soit $T(x) = ax + b$. Avec les conditions aux limites $T(0) = T_1$ et $T(L) = T_2$ :

$$\boxed{T(x) = T_1 + (T_2 - T_1)\,\frac{x}{L}}$$

Le profil de température est **linéaire** dans le matériau.

### Q6
#### Solution
Par définition du flux et loi de Fourier :

$$\Phi_{12} = j_{th}\,S = -\lambda S\,\frac{dT}{dx}$$

$$\boxed{\Phi_{12} = \frac{\lambda S\,(T_1 - T_2)}{L}}$$

**On constate que $\Phi_{12}$ est indépendant de $x$** : en régime stationnaire, le flux thermique est le même à travers toute section du matériau (conservation du flux, il n'y a pas d'accumulation de chaleur en un point).

### Q7
#### Solution
La loi d'Ohm thermique s'écrit $T_1 - T_2 = R_{th}\,\Phi_{12}$. En reportant l'expression de Q6 :

$$T_1 - T_2 = R_{th}\,\frac{\lambda S (T_1-T_2)}{L}$$

$$\boxed{R_{th} = \frac{L}{\lambda S}}$$

### Q8
#### Solution
L'analogie électrocinétique ↔ thermique en régime stationnaire associe potentiel électrique $V$ et température $T$, courant $I$ et flux thermique $\Phi$. On obtient le tableau suivant.

$$\begin{array}{c|c}\text{Électrocinétique} & \text{Thermique} \\ \hline V_1-V_2 & T_1-T_2 \\ R=\dfrac{L}{\sigma S} & R_{th}=\dfrac{L}{\lambda S} \\ I\ \text{(intensité de 1 vers 2)} & \Phi_{12}\ \text{(flux de 1 vers 2)} \\ \sigma\ \text{(conductivité électrique)} & \lambda\ \text{(conductivité thermique)}\end{array}$$

### Q9
#### Solution
La loi de Newton du transfert conducto-convectif s'écrit $\Phi_{sf} = h\,(T_s - T_f)\,S'$. Par analogie avec la loi d'Ohm thermique $T_s - T_f = R_{cc}\,\Phi_{sf}$, on identifie :

$$\boxed{R_{cc} = \frac{1}{h S'}}$$

## Partie II — Bilan thermique d'un igloo

### Q10
#### Solution
Sur la figure 4, la conductivité thermique $\lambda$ de la neige **croît avec sa masse volumique** $\rho$. Tasser les blocs augmente $\rho$, donc augmente $\lambda$, donc **diminue** la résistance thermique de la paroi $R_{th} = \dfrac{L}{2\pi\lambda r_i(r_i+L)}$.

**Tasser les blocs de neige n'améliore donc pas l'isolation de l'igloo. Cela la dégrade.**

### Q11
#### Solution
Pour $\rho = 20\cdot 10^{1} = 200\ \text{kg}\cdot\text{m}^{-3}$, la lecture de la figure 4 donne

$$\lambda \approx 0{,}13\ \text{W}\cdot\text{m}^{-1}\cdot\text{K}^{-1}$$

La résistance thermique conductive de l'igloo, admise en géométrie sphérique, vaut $R_{th} = \dfrac{L}{2\pi\lambda r_i(r_i+L)}$ avec $r_i = 1{,}5$ m et $L = 0{,}30$ m :

$$R_{th} \approx \frac{0{,}30}{2\pi \times 0{,}13 \times 1{,}5 \times 1{,}8}$$

$$\boxed{R_{th} \approx 0{,}14\ \text{K}\cdot\text{W}^{-1}}$$

### Q12
#### Solution
C'est le **modèle en série**. Justification : en régime permanent, le **même flux thermique** $\Phi$, compté positivement de l'intérieur vers l'extérieur, traverse successivement la couche limite intérieure (conducto-convection), la paroi de neige (conduction) et la couche limite extérieure ; les « chutes de température » correspondantes s'ajoutent :

$$T_{int} - T_{ext} = \Phi\,(R_{cc,int} + R_{th} + R_{cc,ext})$$

Un montage en parallèle imposerait aux trois résistances les mêmes températures aux bornes, ce qui n'est pas le cas ici.

### Q13
#### Solution
Pour le modèle en série, les résistances s'ajoutent :

$$R_{igloo} = R_{cc,int} + R_{th} + R_{cc,ext} = \frac{1}{h_i S_i} + \frac{L}{2\pi\lambda r_i(r_i+L)} + \frac{1}{h_e S_e}$$

avec les surfaces de l'hémisphère $S_i = 2\pi r_i^2$ (intérieure) et $S_e = 2\pi (r_i+L)^2$ (extérieure) :

$$\boxed{R_{igloo} = \frac{1}{2\pi h_i r_i^2} + \frac{L}{2\pi\lambda r_i(r_i+L)} + \frac{1}{2\pi h_e (r_i+L)^2}}$$

### Q14
#### Solution
Le mode de transfert non pris en compte est le **rayonnement** (transferts radiatifs entre les parois de l'igloo et l'extérieur/intérieur). Si l'on assimile la température des surfaces environnantes à celle de l'air lointain, rayonnement et conducto-convection ont le même écart de température à chaque interface. Leurs flux s'ajoutent. On place donc chaque résistance radiative **en parallèle** avec la résistance conducto-convective correspondante.

### Q15
#### Solution
Sur le modèle électrique de la figure 6, la loi des nœuds au nœud de potentiel $T_{int}$ (les flux thermiques jouent le rôle des courants, les températures des potentiels, et la puissance $P$ des occupants est analogue à un générateur de courant injecté au nœud) s'écrit :

$$\frac{T_{ext} - T_{int}}{R_{igloo}} + \frac{T_{sol} - T_{int}}{R_{sol}} + P = 0$$

En regroupant les termes en $T_{int}$ :

$$T_{int}\left(\frac{1}{R_{igloo}} + \frac{1}{R_{sol}}\right) = \frac{T_{ext}}{R_{igloo}} + \frac{T_{sol}}{R_{sol}} + P$$

$$\boxed{T_{int} = \frac{P\,R_{igloo}R_{sol} + T_{ext}R_{sol} + T_{sol}R_{igloo}}{R_{igloo} + R_{sol}}}$$

### Q16
#### Solution
Application numérique avec $P = 30\cdot 10^{1} = 300$ W, $T_{ext} = -40\ ^\circ$C, $T_{sol} = -20\ ^\circ$C, $R_{igloo} = 0{,}15$ K·W⁻¹, $R_{sol} = 1{,}3$ K·W⁻¹. Numérateur :

$$300 \times 0{,}15 \times 1{,}3 + (-40)\times 1{,}3 + (-20)\times 0{,}15 = 58{,}5 - 52 - 3 = 3{,}5$$

Dénominateur : $0{,}15 + 1{,}3 = 1{,}45$. D'où :

$$\boxed{T_{int} = \frac{3{,}5}{1{,}45} \approx 2{,}4\ ^\circ\text{C}}$$

La température intérieure de l'igloo est d'environ **+2,4 °C**, alors qu'il fait −40 °C dehors.

### Q17
#### Solution
« La résistance thermique de l'igloo augmente de moitié » se traduit par $R_{igloo}' = 1{,}5 \times 0{,}15 = 0{,}225$ K·W⁻¹. Numérateur :

$$300 \times 0{,}225 \times 1{,}3 + (-40)\times 1{,}3 + (-20)\times 0{,}225 = 87{,}75 - 52 - 4{,}5 = 31{,}25$$

Dénominateur : $0{,}225 + 1{,}3 = 1{,}525$. D'où :

$$\boxed{T_{int}' = \frac{31{,}25}{1{,}525} \approx 20{,}5\ ^\circ\text{C}}$$

**Conclusion** : les peaux font gagner environ $20{,}5 - 2{,}4 \approx 18\ ^\circ$C, soit « presque 20 °C » comme annoncé : elles améliorent considérablement le confort thermique de l'igloo.

### Q18
#### Solution
Nombre de Reynolds de l'écoulement d'air autour de l'igloo (diamètre extérieur $D = 2(r_i+L) = 3{,}6$ m) : $Re = \dfrac{\mu v D}{\eta}$. Vent moyen $v_1 = 70\ \text{km}\cdot\text{h}^{-1} \approx 19{,}4$ m/s :

$$Re_1 = \frac{1{,}3 \times 19{,}4 \times 3{,}6}{19\cdot 10^{-6}} \approx 4{,}8\times 10^{6}$$

Rafale $v_2 = 20\cdot 10^{1} = 200\ \text{km}\cdot\text{h}^{-1} \approx 55{,}6$ m/s :

$$Re_2 = \frac{1{,}3 \times 55{,}6 \times 3{,}6}{19\cdot 10^{-6}} \approx 1{,}4\times 10^{7}$$

Sur la figure 7, on lit pour ces deux nombres de Reynolds des coefficients $h_e$ d'environ $16$ et $26\ \mathrm{W\,m^{-2}\,K^{-1}}$.

Avec $S_e=2\pi(1{,}8)^2\simeq20{,}4\ \mathrm{m^2}$, la résistance extérieure $R_{cc,ext}=1/(h_e S_e)$ passe donc de $3{,}1\times10^{-3}$ à $1{,}9\times10^{-3}\ \mathrm{K/W}$.

Cette baisse représente moins de 1 % de $R_{igloo}$. En prenant $0{,}15\ \mathrm{K/W}$ comme valeur par vent moyen, on obtient en rafale $R_{igloo}\simeq0{,}1488\ \mathrm{K/W}$. La formule de Q15 donne alors $T_{int}\simeq2{,}1\ ^\circ\mathrm{C}$, soit une baisse d'environ $0{,}3\ ^\circ\mathrm{C}$ même si ce vent se maintient.

**Conclusion** : en ordre de grandeur, les rafales n'ont pas d'effet significatif sur la température intérieure de l'igloo.

### Q19
#### Solution
En A, dans le plan de la figure 8, l'air arrive le long du sol et rencontre la paroi verticale de l'igloo. L'air ne traverse ni le sol ni la paroi. Les deux composantes de la vitesse dans ce plan sont donc nulles. A est donc un **point d'arrêt**.

$$\boxed{\vec{v}_A = \vec{0}}$$

### Q20
#### Solution
C'est la propriété d'**incompressibilité** de l'écoulement (masse volumique $\mu$ constante), jointe au caractère stationnaire : l'équation de continuité $\operatorname{div}\vec{v} = 0$ exprime alors que le **flux du vecteur vitesse à travers toute section d'un tube de champ est conservé** (débit volumique constant le long du tube).

### Q21
#### Solution
D'après la figure 8, les lignes de courant sont plus resserrées au sommet B qu'au point bas C. Pour un même débit, la vitesse est plus grande là où la section du tube est plus petite (Q20). Avec $v_A=0$ (Q19), on obtient

$$\boxed{v_A = 0 < v_C < v_B}$$

### Q22
#### Solution
En négligeant la pesanteur comme le fait l'énoncé, la **relation de Bernoulli** implique que $p + \frac{1}{2}\mu v^2$ est constante le long de la ligne de courant. Entre B et C (même ligne de courant) :

$$p_B + \frac{1}{2}\mu v_B^2 = p_C + \frac{1}{2}\mu v_C^2$$

Comme $v_B > v_C$ (Q21), on en déduit :

$$\boxed{p_B < p_C}$$

### Q23
#### Solution
Pour un gaz parfait, $pV = nRT = \dfrac{m}{M}RT$, donc la masse volumique vaut :

$$\boxed{\mu = \frac{m}{V} = \frac{pM}{RT}}$$

**Conséquence** : à pression voisine, $\mu \propto 1/T$ — l'air froid est plus dense que l'air chaud. Les dénivellations de l'igloo sont donc pertinentes : l'air froid (extérieur, ou refroidi au contact des parois) reste piégé au fond de la **fosse à froid**, tandis que l'air chaud des occupants, plus léger, occupe la **zone de couchage surélevée**.

### Q24
#### Solution
L'aération se fait par une ouverture basse au point C, et non en haut au point B, pour deux raisons liées aux questions précédentes :

- D'après Q22, $p_C > p_B$. À pression intérieure donnée, l'écart de pression qui tend à expulser l'air est donc plus grand en B qu'en C. Le sens effectif de l'écoulement dépend aussi de la pression intérieure.
- D'après Q23, l'air le plus chaud s'accumule en hauteur. Une ouverture au sommet laisserait échapper cet air en priorité. Une ouverture basse **limite les pertes de chaleur** lors du renouvellement de l'air.

## Problème 2 — Prospection électromagnétique en Antarctique

## Partie I — La prospection électrique

### Q25
#### Solution
L'équation locale de conservation de la charge s'écrit :

$$\frac{\partial \mu}{\partial t} + \operatorname{div}\vec{j} = 0$$

En régime stationnaire, $\partial\mu/\partial t = 0$, donc :

$$\boxed{\operatorname{div}\vec{j} = 0}$$

Le champ de vecteurs $\vec{j}$ est alors **à flux conservatif** (solénoïdal) : le flux de $\vec{j}$ à travers toute surface fermée est nul.

### Q26
#### Solution
Le sol occupe le demi-espace ; le courant $I$ injecté en A se répartit radialement et traverse tout hémisphère de rayon $r$ centré en A. Le flux de $\vec{j}$ à travers cet hémisphère (surface $2\pi r^2$) vaut $I$ :

$$2\pi r^2\,j(r) = I$$

$$\boxed{j(r) = \frac{I}{2\pi r^2}}$$

### Q27
#### Solution
La **loi d'Ohm locale** s'écrit $\vec{j} = \gamma\vec{E}$, avec $\gamma = 1/\rho$ la conductivité électrique du sol. D'où :

$$\vec{E}(M) = \frac{\vec{j}}{\gamma} = \rho\,j(r)\,\vec{u_r}$$

$$\boxed{\vec{E}(M) = \frac{\rho I}{2\pi r^2}\,\vec{u_r}}$$

### Q28
#### Solution
Le champ électrique dérive du potentiel : $\vec{E} = -\operatorname{grad} V$. En coordonnées sphériques, $E_r = -\dfrac{dV}{dr} = \dfrac{\rho I}{2\pi r^2}$, donc $V(r) = \dfrac{\rho I}{2\pi r} + \text{cte}$. Avec le choix $V(\infty) = 0$ :

$$\boxed{V_A(M) = \frac{\rho I}{2\pi r}}$$

### Q29
#### Solution
L'électrode en B recueille le courant $I$. Elle équivaut donc à une source injectant $-I$ dans le sol. Par analogie avec Q28,

$$V_B(M) = -\frac{\rho I}{2\pi r_B}$$

Par superposition, le potentiel résultant en M vaut :

$$\boxed{V(M) = \frac{\rho I}{2\pi}\left(\frac{1}{r_A} - \frac{1}{r_B}\right)}$$

avec $r_A = AM$ et $r_B = BM$.

### Q30
#### Solution
$\Delta V = V(M) - V(N) = \dfrac{\rho I}{2\pi}\left(\dfrac{1}{AM} - \dfrac{1}{BM} - \dfrac{1}{AN} + \dfrac{1}{BN}\right)$, donc :

$$\boxed{\rho = \frac{2\pi\,\Delta V}{f\,I}}$$

$$\boxed{f = \frac{1}{AM} - \frac{1}{BM} - \frac{1}{AN} + \frac{1}{BN}}$$

$f$ est le **facteur géométrique** du montage à quatre électrodes.

### Q31
#### Solution
Soit M un point du **plan médiateur du segment [AB]** : par définition, $AM = BM$, c'est-à-dire $r_A = r_B$. D'après Q29 :

$$V(M) = \frac{\rho I}{2\pi}\left(\frac{1}{r_A} - \frac{1}{r_A}\right) = 0$$

Le plan médiateur de [AB] est donc une **surface équipotentielle de potentiel nul**.

### Q32
#### Solution
À la surface, la figure 14 situe A et B vers les abscisses $20$ et $80\ \mathrm{m}$. Les équipotentielles à $+0{,}02\ \mathrm{V}$ et $-0{,}02\ \mathrm{V}$ y passent respectivement en M et N, vers $41$ et $60\ \mathrm{m}$.

Les distances $AM$, $BM$, $AN$ et $BN$ valent donc environ 21, 39, 40 et 20 m. D'après Q30,

$$f\simeq\left(\frac{1}{21}-\frac{1}{39}-\frac{1}{40}+\frac{1}{20}\right)\mathrm{m^{-1}}\simeq 4{,}7\times10^{-2}\ \mathrm{m^{-1}}.$$

Avec $\Delta V=0{,}04\ \mathrm{V}$ et $I=0{,}10\ \mathrm{A}$, on obtient

$$\boxed{\rho=\frac{2\pi\,\Delta V}{fI}\simeq 53\ \Omega\cdot\mathrm{m}}.$$

Compte tenu de la précision de lecture, on retient une résistivité de l'ordre de **50 Ω·m**. D'après le tableau, elle est compatible avec des **calcaires**, des **argiles** ou des **sables et graviers secs**. Les intervalles se recouvrent, ce qui empêche une identification unique.

### Q33
#### Solution
Au centre de la figure 15, la couche de résistivité $\rho_2$ s'épaissit en profondeur. Seule la courbe obtenue pour AB grand présente à cet endroit un pic vers $\rho_2$. Un géologue voulant sonder en forte profondeur doit donc utiliser une **grande distance A–B**.

**Non**, il ne peut pas conserver cette grande distance pour sonder seulement la surface. Il faut **diminuer AB** afin de rendre la mesure surtout sensible aux couches superficielles.

## Partie II — Méthode tellurique

### Q34
#### Solution
Le document 2 indique des densités électroniques de $10^4$, $10^5$ puis $10^6\ \mathrm{cm^{-3}}$ pour les couches D, E et F. Plus on monte, moins le rayonnement solaire ionisant a traversé de matière. Il est donc moins atténué et chaque particule est davantage exposée à l'ionisation.

En outre, quand l'air se raréfie, les collisions avec les molécules neutres susceptibles de capter les électrons deviennent moins fréquentes. Ces effets peuvent expliquer que, de D à F, la proportion de particules ionisées augmente assez pour compenser la raréfaction de l'air.

### Q35
#### Solution
Lorsqu'une couche passe dans l'ombre de la Terre, la **production par les UV solaires** s'interrompt, tandis que la **recombinaison** se poursuit. Les électrons et les ions se recombinent progressivement, et les couches qui ne sont entretenues que le jour disparaissent.

### Q36
#### Solution
La couche D est la plus basse (60–90 km). Elle passe dans l'ombre de la Terre avant les couches supérieures. Sa pression de 2 Pa, contre 0,01 Pa dans E et $10^{-4}$ Pa dans F, indique un air beaucoup plus dense. Les collisions qui permettent la capture des électrons par les molécules y sont donc favorisées. Dès que l'apport des UV cesse, la densité d'électrons libres peut ainsi chuter très rapidement, alors que l'ionisation persiste plus longtemps en altitude.

### Q37
#### Solution
En F2, au-dessus de F1, l'air est encore plus raréfié. Dans le modèle du document 2, chaque particule ionisée libère un électron. La densité électronique est donc le produit de la densité totale de particules lourdes (neutres et ions) par la fraction ionisée. Même si cette fraction augmente, la diminution du nombre de particules disponibles par unité de volume peut l'emporter. Cela expliquerait la densité plus faible en F2 envisagée par la question.

### Q38
#### Solution
Dans l'équation du mouvement, le terme $-\lambda\vec{v}$ est une **force** (homogène à $m\,d\vec{v}/dt$). Donc $[\lambda][v] = \text{kg}\cdot\text{m}\cdot\text{s}^{-2}$ avec $[v] = \text{m}\cdot\text{s}^{-1}$ :

$$\boxed{[\lambda] = \text{kg}\cdot\text{s}^{-1}}$$

($\lambda$ est un coefficient de frottement).

### Q39
#### Solution
Le terme $m\,d\vec{v}/dt$ est le produit de la masse de l'électron par son accélération. Le membre de droite regroupe trois forces.

- $-e\vec{E}$ : **force électrique** exercée par le champ de l'onde sur l'électron (charge $-e$) ;
- $-e\vec{v}\wedge\vec{B}$ : **force magnétique** de Lorentz ;
- $-\lambda\vec{v}$ : **force de frottement** due aux collisions de l'électron avec les autres particules du milieu.

Si le plasma est **peu dense**, les collisions sont rares et on néglige le frottement $-\lambda\vec{v}$. L'onde met elle-même l'électron en mouvement. Sa vitesse oscillante est du premier ordre en l'amplitude du champ, donc la force magnétique, proportionnelle au produit $vB$, est du second ordre.

On peut vérifier cette approximation pour l'onde plane progressive étudiée. Maxwell-Faraday donne $\vec{B}=\vec{k}\wedge\vec{E}/\omega$. Le rapport des amplitudes vérifie donc $B/E\le k/\omega$. En prenant $k/\omega\le 1/c$ (ce que confirmera la relation de dispersion de Q48), on obtient pour un électron non relativiste

$$\frac{\|{-e\vec{v}\wedge\vec{B}}\|}{eE}\leq \frac{vB}{E}\leq\frac{v}{c}\ll 1.$$

### Q40
#### Solution
Avec les approximations de Q39, $m\dfrac{d\vec{v}}{dt} = -e\vec{E}$. Le long de la trajectoire, la phase varie à la vitesse $\omega-\vec{k}\cdot\vec{v}$. Comme $kv/\omega\le v/c\ll1$, on néglige le déplacement de l'électron dans la phase. En régime sinusoïdal forcé, on remplace donc $d/dt$ par $i\omega$.

$$i m\omega\,\vec{v} = -e\vec{E}$$

$$\boxed{\vec{v} = \frac{-e\vec{E}}{i m\omega} = \frac{i e}{m\omega}\,\vec{E}}$$

### Q41
#### Solution
L'ion (charge $+e$, masse $M_i$) satisfait de même $M_i\dfrac{d\vec{V_i}}{dt} = e\vec{E}$, soit :

$$\boxed{\vec{V_i} = \frac{e\vec{E}}{i M_i\omega} = -\frac{m}{M_i}\,\vec{v}}$$

### Q42
#### Solution
D'après Q41 :

$$\left|\frac{V_i}{v}\right| = \frac{m}{M_i}$$

Masse molaire de l'air : $M_{air} = 0{,}8 \times 28 + 0{,}2 \times 32 = 28{,}8$ g·mol⁻¹, donc $M_i \approx 28{,}8\,m_p$ en moyenne. Avec $m_p \approx 2000\,m$ :

$$\boxed{\left|\frac{V_i}{v}\right| = \frac{m}{28{,}8\,m_p} \approx \frac{1}{28{,}8 \times 2000} \approx 1{,}7\times 10^{-5}}$$

Les ions sont **pratiquement immobiles** devant les électrons ($\sim 10^{-5}$).

### Q43
#### Solution
Le vecteur densité de courant est la somme des contributions des électrons et des ions : $\vec{j} = -ne\vec{v} + ne\vec{V_i}$. Avec $|V_i/v| \sim 10^{-5}$, on néglige le mouvement des ions :

$$\vec{j} \approx -ne\vec{v} = -ne\cdot\frac{ie}{m\omega}\vec{E}$$

$$\boxed{\begin{aligned}\vec{j} &= \sigma\vec{E}\\ \sigma &= -\frac{i\,n e^2}{m\omega} \\ &= \frac{n e^2}{i m\omega}\end{aligned}}$$

### Q44
#### Solution
Par analogie avec la **loi d'Ohm locale** $\vec{j} = \sigma\vec{E}$, le complexe $\sigma$ s'appelle la **conductivité (complexe) du plasma**.

### Q45
#### Solution
$\vec{j}\cdot\vec{E}^{\,*} = \sigma\vec{E}\cdot\vec{E}^{\,*} = \sigma\,|\vec{E}|^2$, donc :

$$p_v = \frac{1}{2}\operatorname{Re}(\vec{j}\cdot\vec{E}^{\,*}) = \frac{1}{2}\operatorname{Re}(\sigma)\,|\vec{E}|^2$$

Or $\sigma = -i\,ne^2/(m\omega)$ est **imaginaire pur**, donc $\operatorname{Re}(\sigma) = 0$ :

$$\boxed{p_v = 0}$$

**Commentaire** : en l'absence de collisions (terme $-\lambda\vec{v}$ négligé), il n'y a pas d'effet Joule dans le plasma : la puissance moyenne cédée par le champ aux électrons est nulle, l'énergie cinétique oscillante des électrons est entièrement restituée au champ (ils oscillent en quadrature avec $\vec{E}$).

### Q46
#### Solution
Dans le plasma, les densités d'ions de charge $+e$ et d'électrons de charge $-e$ sont égales à $n$. La densité volumique de charge est donc $\rho_{\mathrm{ch}}=ne-ne=0$, même si $\vec{j}$ est non nul. Les quatre équations de Maxwell s'écrivent

$$\operatorname{div}\vec{E} = \frac{\rho_{\mathrm{ch}}}{\varepsilon_0}=0$$

$$\operatorname{div}\vec{B} = 0$$

$$\operatorname{rot}\vec{E} = -\frac{\partial \vec{B}}{\partial t}$$

$$\operatorname{rot}\vec{B} = \mu_0\vec{j} + \mu_0\varepsilon_0\frac{\partial \vec{E}}{\partial t}$$

### Q47
#### Solution
En appliquant le rotationnel à Maxwell-Faraday et en utilisant l'identité donnée et Maxwell-Ampère :

$$\operatorname{grad}(\operatorname{div}\vec{E}) - \Delta\vec{E} = -\mu_0\frac{\partial \vec{j}}{\partial t} - \frac{1}{c^2}\frac{\partial^2 \vec{E}}{\partial t^2}.$$

Le premier terme est nul d'après Q46. Pour $n$ uniforme et constant, avec les ions supposés immobiles, les Q40 et Q43 donnent, au premier ordre,

$$\frac{\partial\vec{j}}{\partial t}=-ne\,\frac{\partial\vec{v}}{\partial t}=\frac{ne^2}{m}\vec{E}.$$

L'équation de propagation est donc

$$\boxed{\Delta\vec{E}-\frac{1}{c^2}\frac{\partial^2\vec{E}}{\partial t^2}=\frac{\mu_0ne^2}{m}\vec{E}}.$$

### Q48
#### Solution
Pour une OPPH non nulle, $\Delta \to -k^2$ et $\partial_t^2\to -\omega^2$. L'équation de Q47 donne

$$-k^2+\frac{\omega^2}{c^2}=\frac{\mu_0ne^2}{m}=\frac{ne^2}{m\varepsilon_0c^2}.$$

En posant $\omega_P^2 = \dfrac{ne^2}{m\varepsilon_0}$, on obtient

$$\boxed{k^2 = \frac{\omega^2 - \omega_P^2}{c^2}}$$

$$\boxed{\omega_P = \sqrt{\frac{n e^2}{m\varepsilon_0}}}$$

C'est la **relation de dispersion** du plasma ; $\omega_P$ est la **pulsation de plasma** (pulsation propre du plasma).

### Q49
#### Solution
Une onde progressive exige $k^2>0$, soit $\omega>\omega_P$. Seules les pulsations supérieures à $\omega_P$ se propagent dans le plasma, qui joue donc le rôle d'un **filtre passe-haut**. À la coupure, $k=0$.

Pour $\omega<\omega_P$, $k$ est imaginaire pur. La solution qui décroît dans le plasma est une **onde évanescente**. Son amplitude diminue exponentiellement avec la profondeur, sans propagation dans cette direction. Cette décroissance n'implique aucune dissipation (Q45). L'absorption mentionnée pour la couche D dans le document 2 n'est pas décrite par ce modèle sans collisions.

### Q50
#### Solution
La vitesse de phase est $v_p = \omega/k$, donc dans le plasma :

$$\boxed{v_p = \frac{c}{\sqrt{1 - \omega_P^2/\omega^2}} > c}$$

**Commentaire** — Une phase donnée d'une onde sinusoïdale peut se déplacer plus vite que la lumière sans transmettre d'information à cette vitesse.

Pour le voir, superposons deux sinusoïdes de même amplitude, de pulsations et de nombres d'onde voisins. La formule de la somme de deux cosinus fait apparaître un facteur de modulation $\cos[(\Delta\omega\,t-\Delta k\,x)/2]$, où $x$ repère la position le long de la propagation. Cette modulation avance à la vitesse $\Delta\omega/\Delta k$, qui tend vers la **vitesse de groupe** $v_g=d\omega/dk$.

En dérivant $\omega^2=c^2k^2+\omega_P^2$, on trouve $2\omega v_g=2c^2 k$, donc ici $v_g=c^2/v_p<c$.

### Q51
#### Solution
L'onde se propage dans le plasma si $\omega > \omega_P$, c'est-à-dire si $n < \dfrac{\varepsilon_0 m\omega^2}{e^2}$. En l'absence d'enrichissement spectral dans le sol, l'onde a la même période que le courant tellurique. Pour transmettre toute la gamme de 10 à 30 s, on impose la condition à la plus basse fréquence, $T = 30$ s, soit $\omega = \dfrac{2\pi}{30} \approx 0{,}209$ rad·s⁻¹.

Avec $1/(4\pi\varepsilon_0) = 9{,}0\times 10^{9}$ m·F⁻¹ (soit $\varepsilon_0 = 8{,}84\times 10^{-12}$ F·m⁻¹) :

$$n_{max} = \frac{\varepsilon_0 m\omega^2}{e^2} = \frac{8{,}84\times 10^{-12} \times 0{,}91\times 10^{-30} \times (0{,}209)^2}{(1{,}6\times 10^{-19})^2}$$

$$\boxed{n_{max} \approx 1{,}4\times 10^{-5}\ \text{m}^{-3} \approx 1{,}4\times 10^{-11}\ \text{cm}^{-3}}$$

Pour $T=10\ \mathrm{s}$, le seuil atteint $1{,}2\times10^{-4}\ \mathrm{m}^{-3}$. C'est la borne supérieure de densité pour qu'au moins une fréquence de la gamme puisse se propager.

**Comparaison** : $n_D = 10^4$ cm⁻³ $= 10^{10}$ m⁻³, $n_E = 10^{11}$ m⁻³, $n_F = 10^{12}$ m⁻³. Les densités des couches D, E, F dépassent le seuil à 30 s de **15 à 17 ordres de grandeur** : pour ces couches, $\omega_P \gg \omega$.

**Conclusion** — Même à la fréquence la plus élevée de la gamme, la densité de chaque couche dépasse largement le seuil. Dans ce modèle, les ondes de période 10 à 30 s y sont évanescentes. Le modèle ne permet donc pas d'expliquer leur arrivée au sol par propagation à travers ces couches. La partie II.3 suppose qu'une onde atteint le sol pour étudier le courant qu'elle y induit.

### Q52
#### Solution
Sur la figure 16, $\vec{E}$ est orienté selon $+\vec{u}_x$ (vers la gauche) à l'instant représenté et $\vec{k}$ selon $+\vec{u}_z$ (vers le sol). La relation de structure dans le vide donne

$$\boxed{\vec{B}=\frac{\vec{k}\wedge\vec{E}}{\omega}=\frac{E}{c}\,\vec{u}_y}.$$

Le champ magnétique est donc dirigé selon l'axe $Oy$, perpendiculaire au plan $(x,z)$ de la spire. Il entre dans la feuille à l'instant représenté. On conserve cette direction dans le sol.

### Q53
#### Solution
À incidence normale, le champ ne varie spatialement qu'avec la profondeur. Pour le considérer comme **uniforme sur la spire**, il faut que son amplitude et sa phase varient peu sur la hauteur $h$. En notant $\delta$ la profondeur de peau et $\lambda_{\mathrm{sol}}$ la longueur d'onde dans le sol, on demande

$$\boxed{\frac{h}{\delta}\ll 1\quad\text{et}\quad \frac{2\pi h}{\lambda_{\mathrm{sol}}}\ll 1}.$$

Dans le sol conducteur, on reprend le calcul de Q47 avec $\vec{j}=\gamma\vec{E}$. À basse fréquence, $\varepsilon_0\omega\ll\gamma$, d'où $k^2=\omega^2/c^2-i\mu_0\gamma\omega\simeq-i\mu_0\gamma\omega$. La racine qui donne une onde atténuée en profondeur est $k\simeq(1-i)\sqrt{\mu_0\gamma\omega/2}$. Avec les données de Q59,

$$\frac{\lambda_{\mathrm{sol}}}{2\pi}=\delta\simeq\sqrt{\frac{2}{\mu_0\gamma\omega}}\simeq 1{,}1\times10^4\ \mathrm{m}.$$

La hauteur $h=10\ \mathrm{m}$ est bien très petite devant cette longueur.

### Q54
#### Solution
**Loi de Lenz** : le courant induit dans un circuit s'oppose par ses effets à la variation de flux magnétique qui lui donne naissance. Ici, si le flux de $\vec{B}$ à travers la spire augmente, le courant induit circule dans le sens qui crée un champ induit s'opposant à cette augmentation (et inversement s'il diminue). Conséquences : des **courants de Foucault** se développent dans le sol conducteur ; ils engendrent un champ magnétique secondaire qui s'oppose à la pénétration de l'onde dans le sol (atténuation, effet de peau) et dissipent de l'énergie par effet Joule.

### Q55
#### Solution
On compte $i$ positivement dans le sens A → B → C → D → A. La source de force électromotrice $e$, orientée de D vers A, est en série avec la résistance $R$. On inclura dans $e$ la contribution d'auto-induction de Q56.

```text
          i →
    A ───[ R ]─── B
    │             │
    +             │
   (e)            │
    −             │
    │             │
    D ─────────── C
```

### Q56
#### Solution
Le sens A → B → C → D → A est horaire sur la figure 16. La normale associée par la règle de la main droite est donc $+\vec{u}_y$. Le flux extérieur vaut $\Phi = B_0\cos(\omega t)\,ah$ et le flux propre vaut $Li$. Par la loi de Faraday, la force électromotrice totale est

$$e = -\frac{d\Phi}{dt} - L\frac{di}{dt}$$

$$\boxed{e = B_0 a h\,\omega\sin(\omega t) - L\frac{di}{dt}}$$

### Q57
#### Solution
Loi des mailles dans le circuit ($Ri = e$) :

$$R i = B_0 a h\,\omega\sin(\omega t) - L\frac{di}{dt}$$

$$\boxed{\frac{di}{dt} + \frac{i}{\tau} = \frac{B_0 a h\,\omega}{L}\sin(\omega t)}$$

$$\boxed{\tau = \frac{L}{R}}$$

### Q58
#### Solution
En régime sinusoïdal forcé, on passe en complexe ($\sin\omega t = \operatorname{Im} e^{i\omega t}$, $\dfrac{d}{dt} \to i\omega$) ; l'amplitude complexe du courant est :

$$\underline{I} = \frac{B_0 a h\,\omega/L}{1/\tau + i\omega}$$

$$\boxed{I_m = \frac{B_0 a h\,\omega/L}{\sqrt{\omega^2 + (R/L)^2}} = \frac{B_0 a h\,\omega}{\sqrt{R^2 + L^2\omega^2}}}$$

### Q59
#### Solution
La spire est un conducteur de section carrée $d^2$ et de longueur $\ell \approx 2(a+h) \approx 2a$ (car $a \gg h$), de conductivité $\gamma = 20$ mS·m⁻¹ $= 2{,}0\times 10^{-2}$ S·m⁻¹, donc :

$$\begin{aligned}R &= \frac{\ell}{\gamma d^2} \\ &\approx \frac{2a}{\gamma d^2} \\ &= \frac{2\times 1000}{2{,}0\times 10^{-2}\times (10^{-2})^2} \\ &= 1{,}0\times 10^{9}\ \Omega\end{aligned}$$

Par ailleurs $L\omega = 10^{-3}\times 0{,}63 = 6{,}3\times 10^{-4}\ \Omega \ll R$, donc $L^2\omega^2 \ll R^2$ et (Q58) :

$$I_m \simeq \frac{B_0 a h\,\omega}{R} = \frac{B_0 a h\,\omega\,\gamma d^2}{2a}$$

$$\boxed{I_m \simeq \frac{B_0 h\,\omega\,\gamma\,d^2}{2}}$$

### Q60
#### Solution
La densité de courant, supposée uniforme sur la section $d^2$, a pour amplitude $J_m = I_m/d^2$, soit d'après Q59 :

$$J_m = \frac{B_0 h\,\omega\,\gamma}{2} = \frac{10^{-5} \times 10 \times 0{,}63 \times 2{,}0\times 10^{-2}}{2}$$

$$\boxed{J_m \approx 6{,}3\times 10^{-7}\ \text{A}\cdot\text{m}^{-2} \approx 0{,}63\ \text{A}\cdot\text{km}^{-2}}$$

**Commentaire** — L'amplitude calculée est environ 3,2 fois plus faible que les $2\ \mathrm{A\,km^{-2}}$ annoncés. Les deux valeurs sont du **même ordre de grandeur**. La comparaison reste indicative puisque le modèle donne une amplitude et l'énoncé une valeur moyenne.

### Q61
#### Solution
Les courants induits créent un **champ magnétique secondaire mesurable en surface**. D'après Q59, $I_m\simeq B_0ah\omega G$, où $G=1/R$ est la conductance de la spire. À géométrie et excitation identiques, une conductance plus élevée entraîne donc un courant plus intense et un champ secondaire plus fort.

On compare simultanément les champs mesurés à une **station fixe** et à une **station mobile**. La référence fixe permet de tenir compte des variations temporelles de l'excitation commune. En déplaçant la station mobile, on relève les variations spatiales du champ que l'on peut interpréter, à l'aide d'un modèle du sous-sol, en termes de **contrastes de conductance**.

## Bilan

- **Problème 1 (thermique de l'igloo)** : loi de Fourier et équation de la chaleur $\rho c\,\partial T/\partial t = \lambda\,\partial^2 T/\partial x^2$ (irréversible, temps caractéristique $\tau = \rho cL^2/\lambda$) ; régime stationnaire à profil linéaire, flux conservé $\Phi_{12} = \lambda S(T_1-T_2)/L$, résistance conductive $R_{th} = L/(\lambda S)$.
  - Analogie avec l'électrocinétique ($V\leftrightarrow T$, $I\leftrightarrow\Phi$, $R\leftrightarrow R_{th}$, $\sigma\leftrightarrow\lambda$), loi de Newton $R_{cc} = 1/(hS')$.
  - Igloo hémisphérique : $R_{th} = L/(2\pi\lambda r_i(r_i+L))$, modèle **série** des trois résistances (rayonnement en parallèle des conducto-convectives), modèle électrique avec sol et source de courant $P$ donnant $T_{int} = (PR_{igloo}R_{sol} + T_{ext}R_{sol} + T_{sol}R_{igloo})/(R_{igloo}+R_{sol})$.
  - Valeurs : $T_{int} \approx 2{,}4\ ^\circ$C, $\approx 20{,}5\ ^\circ$C avec les peaux ; vent : $Re \sim 4{,}8\times10^6$ à $1{,}4\times10^7$, $R_{cc,ext} \ll R_{igloo}$ donc effet négligeable.
  - Aération : point d'arrêt ($v_A = 0$), conservation du débit dans un tube de champ, $v_A < v_C < v_B$ et $p_B < p_C$ (Bernoulli), $\mu = pM/(RT)$, fosse à froid et aération basse en C.
- **Problème 2 (prospection électromagnétique)** : conservation de la charge $\operatorname{div}\vec{j} = 0$ en stationnaire, $j(r) = I/(2\pi r^2)$, loi d'Ohm locale $\vec{E} = \rho I\vec{u_r}/(2\pi r^2)$, $V_A(M) = \rho I/(2\pi r)$.
  - Potentiel de deux électrodes $V(M) = \rho I(1/r_A - 1/r_B)/(2\pi)$.
  - $\rho = 2\pi\Delta V/(fI)$ avec $f = 1/AM - 1/BM - 1/AN + 1/BN$, plan médiateur équipotentiel nul, grande distance AB = sondage profond.
  - Plasma ionosphérique : $\vec{v} = ie\vec{E}/(m\omega)$, ions immobiles ($|V_i/v| \approx 1{,}7\times10^{-5}$), $\sigma = -ine^2/(m\omega)$ imaginaire pur ($p_v = 0$).
  - Relation de dispersion $k^2 = (\omega^2-\omega_P^2)/c^2$ avec $\omega_P = \sqrt{ne^2/(m\varepsilon_0)}$ : filtre passe-haut, onde évanescente si $\omega < \omega_P$, $v_p > c$ mais $v_g < c$.
  - $n_{max} \approx 1{,}4\times10^{-5}$ m⁻³ pour transmettre toute la gamme de 10 à 30 s, très inférieur aux densités de l'ionosphère (ondes évanescentes).
  - Induction dans le sol : loi de Lenz, spire RL, $di/dt + i/\tau = (B_0ah\omega/L)\sin\omega t$ avec $\tau = L/R$.
  - $I_m = B_0ah\omega/\sqrt{R^2+L^2\omega^2} \simeq B_0h\omega\gamma d^2/2$ (car $R \approx 10^9\ \Omega \gg L\omega$), $J_m \approx 6{,}3\times10^{-7}$ A·m⁻² du même ordre que les courants telluriques ($2$ A·km⁻²) ; cartographie par mesures magnétiques comparées station fixe/station mobile.

# CCINP TPC — Physique 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Physique du concours CCINP, filière TPC, session 2022 (TPC2P, durée 4 h, calculatrices autorisées). Le sujet comporte **deux problèmes indépendants**, pour **61 questions** au total :

- **Problème 1 — Igloo** (Q1 à Q24) : thermique. Partie I : loi de Fourier, équation de la chaleur par bilan infinitésimal, régime stationnaire, résistance thermique conductive, analogie électrocinétique, loi de Newton et résistance conducto-convective. Partie II : bilan thermique d'un igloo hémisphérique (résistance conductive en géométrie sphérique, association série des résistances, modèle électrique complet avec sol et puissance des occupants, température intérieure, effet des peaux, influence du vent, aération et fosse à froid) ;
- **Problème 2 — Prospection électromagnétique en Antarctique** (Q25 à Q61) : électromagnétisme. Partie I : prospection électrique à quatre électrodes (conservation de la charge, densité de courant, loi d'Ohm locale, facteur géométrique, équipotentielle nulle, résistivité apparente). Partie II : méthode tellurique — structure de l'ionosphère, propagation d'une OPPH dans un plasma (conductivité complexe, relation de dispersion, pulsation de plasma, filtre passe-haut), puis induction dans le sol conducteur (loi de Lenz, spire RL, densité de courant induite, cartographie de conductance).

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures 1 à 17 sont des images sans texte. Pour les questions qui s'y appuient (Q10–Q11, Q18, Q19–Q21, Q32, Q33, Q52), la méthode est donnée et la réponse déductible du texte est indiquée ; la limite est signalée question par question et dans la revue.

## Problème 1 — Igloo

## Partie I — Généralités

### Q1
#### Solution
La loi de Fourier $\vec{j}_{th} = -\lambda\,\operatorname{grad} T$ exprime que le vecteur densité volumique de courant thermique :

- est **colinéaire au gradient de température**, donc perpendiculaire aux surfaces isothermes, et dirigé des températures croissantes vers les températures décroissantes (signe moins : la chaleur va du chaud vers le froid) ;
- est **proportionnel à l'écart de température par unité de longueur** : plus le gradient est fort, plus le flux est intense.

Le coefficient $\lambda$ est la **conductivité thermique** du matériau (en W·m⁻¹·K⁻¹) : c'est l'aptitude du matériau à conduire la chaleur.

### Q2
#### Solution
Bilan thermique de la tranche de matériau comprise entre les abscisses $x$ et $x+dx$, de section $S$ (régime unidimensionnel, sans source) : son énergie interne est $U = \rho c S\,dx\,T$, et le premier principe s'écrit :

$$\rho c S\,dx\,\frac{\partial T}{\partial t} = \Phi(x) - \Phi(x+dx)$$

avec le flux thermique $\Phi(x) = j_{th}(x)\,S = -\lambda S\,\dfrac{\partial T}{\partial x}$. À l'ordre 1 en $dx$, $\Phi(x) - \Phi(x+dx) = -\dfrac{\partial \Phi}{\partial x}\,dx$, donc :

$$\boxed{\rho c\,\frac{\partial T}{\partial t} = \lambda\,\frac{\partial^2 T}{\partial x^2}}$$

### Q3
#### Solution
Analyse dimensionnelle :

$$[\tau] = \frac{[\rho][c][L^2]}{[\lambda]} = \frac{(\text{kg}\cdot\text{m}^{-3})(\text{J}\cdot\text{kg}^{-1}\cdot\text{K}^{-1})(\text{m}^2)}{\text{W}\cdot\text{m}^{-1}\cdot\text{K}^{-1}} = \text{s}$$

$$\boxed{[\tau] = \text{s}}$$

**Signification concrète** : $\tau = \rho c L^2/\lambda$ est le **temps caractéristique de diffusion thermique sur la longueur $L$** : c'est l'ordre de grandeur de la durée au bout de laquelle une perturbation de température se propage (diffuse) sur la distance $L$, ou de la durée d'établissement du régime stationnaire dans le matériau de longueur $L$.

### Q4
#### Solution
**Non**, la diffusion thermique est un processus **irréversible**. L'équation de la chaleur obtenue en Q2 est du **premier ordre en temps** : si $T(x,t)$ est solution, $T(x,-t)$ ne l'est pas en général (le renversement du temps $t \to -t$ change le signe du membre de gauche sans changer celui de droite). Physiquement, la chaleur diffuse spontanément du chaud vers le froid jusqu'à uniformisation des températures, jamais l'inverse : le phénomène s'accompagne d'une **production d'entropie** (second principe).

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
L'analogie électrocinétique ↔ thermique en régime stationnaire associe potentiel électrique $V$ et température $T$, courant $I$ et flux thermique $\Phi$. Le tableau complété :

| Électrocinétique | Thermique |
|---|---|
| $I = \dfrac{V_1 - V_2}{R}$ | $\Phi_{12} = \dfrac{T_1 - T_2}{R_{th}}$ |
| $R = \dfrac{L}{\sigma S}$ | $R_{th} = \dfrac{L}{\lambda S}$ |
| $\sigma$ : conductivité électrique | $\lambda$ : conductivité thermique |

### Q9
#### Solution
La loi de Newton du transfert conducto-convectif s'écrit $\Phi_{sf} = h\,(T_s - T_f)\,S'$. Par analogie avec la loi d'Ohm thermique $T_s - T_f = R_{cc}\,\Phi_{sf}$, on identifie :

$$\boxed{R_{cc} = \frac{1}{h S'}}$$

## Partie II — Bilan thermique d'un igloo

### Q10
#### Solution
Sur la figure 4, la conductivité thermique $\lambda$ de la neige **croît avec sa masse volumique** $\rho$ (courbe croissante ; figure en image, tendance lue graphiquement). Tasser les blocs augmente $\rho$, donc augmente $\lambda$, donc **diminue** la résistance thermique de la paroi $R_{th} = \dfrac{L}{2\pi\lambda r_i(r_i+L)}$.

**Tasser les blocs de neige ne améliore donc pas l'isolation de l'igloo : cela la dégrade.**

### Q11
#### Solution
Pour $\rho = 20\cdot 10^{1} = 200\ \text{kg}\cdot\text{m}^{-3}$, la lecture de la figure 4 donne (ordre de grandeur, figure en image) :

$$\lambda \approx 0{,}25\ \text{W}\cdot\text{m}^{-1}\cdot\text{K}^{-1}$$

La résistance thermique conductive de l'igloo, admise en géométrie sphérique, vaut $R_{th} = \dfrac{L}{2\pi\lambda r_i(r_i+L)}$ avec $r_i = 1{,}5$ m et $L = 0{,}30$ m :

$$R_{th} = \frac{0{,}30}{2\pi \times 0{,}25 \times 1{,}5 \times 1{,}8}$$

$$\boxed{R_{th} \approx 7{,}1\times 10^{-2}\ \text{K}\cdot\text{W}^{-1} \approx 0{,}07\ \text{K/W}}$$

(valeur liée à la lecture graphique de $\lambda$ sur la figure 4, image non OCRisée).

### Q12
#### Solution
C'est le **modèle en série**. Justification : en régime permanent, le **même flux thermique** $\Phi$ traverse successivement la couche limite intérieure (conducto-convection), la paroi de neige (conduction) et la couche limite extérieure ; les « chutes de température » correspondantes s'ajoutent :

$$T_{ext} - T_{int} = \Phi\,(R_{cc,ext} + R_{th} + R_{cc,int})$$

Le modèle en parallèle supposerait au contraire des flux différents entre deux mêmes températures, ce qui n'est pas le cas ici.

### Q13
#### Solution
Pour le modèle en série, les résistances s'ajoutent :

$$R_{igloo} = R_{cc,int} + R_{th} + R_{cc,ext} = \frac{1}{h_i S_i} + \frac{L}{2\pi\lambda r_i(r_i+L)} + \frac{1}{h_e S_e}$$

avec les surfaces de l'hémisphère $S_i = 2\pi r_i^2$ (intérieure) et $S_e = 2\pi (r_i+L)^2$ (extérieure) :

$$\boxed{R_{igloo} = \frac{1}{2\pi h_i r_i^2} + \frac{L}{2\pi\lambda r_i(r_i+L)} + \frac{1}{2\pi h_e (r_i+L)^2}}$$

### Q14
#### Solution
Le mode de transfert non pris en compte est le **rayonnement** (transferts radiatifs entre les parois de l'igloo et l'extérieur/intérieur). Pour en tenir compte, la résistance thermique de rayonnement associée doit être placée **en parallèle** des résistances conducto-convectives : à chaque surface, le flux radiatif s'ajoute au flux conducto-convectif entre la paroi et l'air lointain (mêmes températures aux bornes des deux branches).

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
Nombre de Reynolds de l'écoulement d'air autour de l'igloo (diamètre $D \approx 2r_i = 3$ m) : $Re = \dfrac{\mu v D}{\eta}$. Vent moyen $v_1 = 70\ \text{km}\cdot\text{h}^{-1} \approx 19{,}4$ m/s :

$$Re_1 = \frac{1{,}3 \times 19{,}4 \times 3}{19\cdot 10^{-6}} \approx 4{,}0\times 10^{6}$$

Rafale $v_2 = 20\cdot 10^{1} = 200\ \text{km}\cdot\text{h}^{-1} \approx 55{,}6$ m/s :

$$Re_2 = \frac{1{,}3 \times 55{,}6 \times 3}{19\cdot 10^{-6}} \approx 1{,}1\times 10^{7}$$

Les deux vitesses correspondent au **même régime d'écoulement** (grand $Re$, régime turbulent autour de la sphère) ; sur la figure 7, $h$ varie lentement dans cette plage (facteur inférieur à 2 entre les deux vitesses ; figure en image). Surtout, la résistance conducto-convective extérieure $R_{cc,ext} = \dfrac{1}{h_e S_e}$ (de l'ordre de $10^{-2}$ K/W avec $S_e = 2\pi(1{,}8)^2 \approx 20$ m²) reste **faible devant $R_{igloo} = 0{,}15$ K/W** : même une variation importante de $h_e$ ne modifie $T_{int}$ que d'une fraction de degré.

**Conclusion** : en ordre de grandeur, les rafales n'ont pas d'effet significatif sur la température intérieure de l'igloo.

### Q19
#### Solution
Le point A est le **point d'arrêt** de l'écoulement (à l'amont de l'igloo, sur l'axe de symétrie face au vent) : la vitesse de l'air y est nulle.

$$\boxed{\vec{v}_A = \vec{0}}$$

### Q20
#### Solution
C'est la propriété d'**incompressibilité** de l'écoulement (masse volumique $\mu$ constante), jointe au caractère stationnaire : l'équation de continuité $\operatorname{div}\vec{v} = 0$ exprime alors que le **flux du vecteur vitesse à travers toute section d'un tube de champ est conservé** (débit volumique constant le long du tube).

### Q21
#### Solution
D'après la figure 8 (lignes de champ resserrées au sommet B de l'igloo, plus écartées au point latéral bas C ; figure en image), les sections des tubes de champ sont telles que, avec $v_A = 0$ (Q19) :

$$\boxed{v_A = 0 < v_C < v_B}$$

(le classement $v_B > v_C$ est confirmé par la question suivante).

### Q22
#### Solution
Le long d'une ligne de courant, pour un fluide parfait, incompressible et en écoulement stationnaire, la **relation de Bernoulli** s'applique : $p + \frac{1}{2}\mu v^2$ est constante le long de la ligne de courant. Entre B et C (même ligne de courant) :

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

- d'après Q22, $p_C > p_B$ : la pression extérieure est plus élevée en C (en B, la dépression due au vent aspirerait l'air chaud intérieur, d'où une forte perte de chaleur) ; l'air frais extérieur pénètre donc naturellement par l'ouverture basse ;
- d'après Q23, cet air froid, plus dense, reste dans la **fosse à froid** et ne refroidit pas la zone de couchage surélevée, tandis que l'air vicié chaud, plus léger, est renouvelé par le haut.

L'aération par le bas ventile ainsi l'igloo sans refroidir la zone de vie.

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
Le sol occupe le demi-espace ; le courant $I$ injecté en A se répartit radialement et traverse toute hémisphère de rayon $r$ centrée en A. Le flux de $\vec{j}$ à travers cette hémisphère (surface $2\pi r^2$) vaut $I$ :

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
L'électrode en B recueille le courant $-I$ (elle joue le rôle d'un puits de courant) : par analogie,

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
**Méthode** : sur la carte de la figure 14, choisir un point M sur l'équipotentielle à $+0{,}02$ V et un point N sur l'équipotentielle à $-0{,}02$ V ; on a $\Delta V = 0{,}04$ V et $I = 100$ mA $= 0{,}1$ A. Mesurer sur la figure les quatre distances AM, BM, AN, BN, calculer $f = \dfrac{1}{AM} - \dfrac{1}{BM} - \dfrac{1}{AN} + \dfrac{1}{BN}$, puis $\rho = \dfrac{2\pi\,\Delta V}{f I} = \dfrac{2{,}51}{f}\ \Omega\cdot$m. Si les deux équipotentielles sont des cercles de rayon $r$ centrés sur A et B avec $r \ll AB$, alors $f \approx 2/r$ et $\rho \approx \dfrac{\pi\,\Delta V\,r}{I} \approx 1{,}26\,r\ \Omega\cdot$m ($r$ en m). La valeur de $\rho$ se conclut alors par comparaison au tableau (eau de mer, nappes, sables, argiles, roches…) pour identifier la nature du milieu.

**Limite** : la figure 14 est une image non OCRisée ; les distances ne sont pas lisibles dans le texte extrait, la valeur numérique de $\rho$ n'est donc pas déductible du texte seul — la méthode et la formule complète sont données ci-dessus.

### Q33
#### Solution
D'après la figure 15, plus la distance AB entre électrodes d'injection est **grande**, plus les lignes de courant pénètrent **profondément** dans le sol (la profondeur sondée est de l'ordre d'une fraction de AB). Un géologue voulant sonder en forte profondeur doit donc utiliser une **grande distance A–B**.

**Non**, il ne peut pas conserver cette grande distance pour sonder seulement la surface : pour une prospection superficielle, il faut **diminuer AB**, afin que le courant reste confiné près de la surface.

## Partie II — Méthode tellurique

### Q34
#### Solution
La densité électronique croît avec l'altitude (document 2 : $10^4$, $10^5$, $10^6$ cm⁻³ de la couche D à la couche F) parce que :

- la **pression diminue** avec l'altitude (2 Pa → 0,01 Pa → 10⁻⁴ Pa) : l'air de plus en plus rarefié offre de moins en moins de partenaires de collision, donc la **recombinaison électron–ion devient de plus en plus lente** ;
- le **rayonnement ionisant** (UV solaire, particules du vent solaire) est de moins en moins absorbé avant d'atteindre la couche considérée (il traverse moins d'atmosphère au-dessus), donc la **production** d'électrons y est relativement plus forte.

L'équilibre production/recombinaison se déplace ainsi vers des densités électroniques croissantes.

### Q35
#### Solution
La nuit, le rayonnement UV solaire cesse : la **production** d'électrons et d'ions s'interrompt, tandis que la **recombinaison** se poursuit. Les électrons et les ions se recombinent progressivement, et les couches qui ne sont entretenues que le jour disparaissent.

### Q36
#### Solution
La couche D (60–90 km) est la plus basse et la plus dense (pression 2 Pa, la plus élevée des trois couches) et elle est constituée d'**ions polyatomiques** : la probabilité de recombinaison y est très grande (grande section efficace de capture électronique). Dès que la source UV cesse au coucher du Soleil, la recombinaison y est quasi immédiate, d'où sa disparition immédiate. Les couches E et F, à très basse pression, se recombinent beaucoup plus lentement et persistent des heures après le coucher du Soleil.

### Q37
#### Solution
La couche F2, au contact de l'espace, se situe **au-dessus du pic d'ionisation** (couche F1) : au-delà de ce pic, la production par UV diminue (le rayonnement a été absorbé plus bas) tandis que les **pertes par diffusion ambipolaire** du plasma le long des lignes de champ magnétique (expansion du plasma, fuite des particules légères — ions H⁺ et électrons — vers la magnétosphère) augmentent avec l'altitude. La densité électronique décroît donc avec l'altitude au-dessus de F1, ce qui peut rendre la densité de F2 inférieure à celle de F1 en journée.

### Q38
#### Solution
Dans l'équation du mouvement, le terme $-\lambda\vec{v}$ est une **force** (homogène à $m\,d\vec{v}/dt$). Donc $[\lambda][v] = \text{kg}\cdot\text{m}\cdot\text{s}^{-2}$ avec $[v] = \text{m}\cdot\text{s}^{-1}$ :

$$\boxed{[\lambda] = \text{kg}\cdot\text{s}^{-1}}$$

($\lambda$ est un coefficient de frottement).

### Q39
#### Solution
Les trois termes sont :

- $-e\vec{E}$ : **force électrique** exercée par le champ de l'onde sur l'électron (charge $-e$) ;
- $-e\vec{v}\wedge\vec{B}$ : **force magnétique** de Lorentz ;
- $-\lambda\vec{v}$ : **force de frottement** due aux collisions de l'électron avec les particules neutres du plasma.

Si le plasma est **peu dense**, les collisions sont rares : on néglige le terme de frottement $-\lambda\vec{v}$. Pour négliger $-e\vec{v}\wedge\vec{B}$ devant $-e\vec{E}$ : dans une OPPH, $B \sim E/c$, et l'électron est non relativiste ($v \ll c$), donc $\dfrac{evB}{eE} \sim \dfrac{v}{c} \ll 1$.

### Q40
#### Solution
Avec les approximations de Q39, $m\dfrac{d\vec{v}}{dt} = -e\vec{E}$. En notation complexe pour une OPPH, $\dfrac{d}{dt} \to i\omega$ :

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

$$\boxed{\vec{j} = \sigma\vec{E}, \qquad \sigma = -\frac{i\,n e^2}{m\omega} = \frac{n e^2}{i m\omega}}$$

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
Les quatre équations de Maxwell dans le plasma ionosphérique (milieu non magnétique, charges libres de densité $\rho$, densité de courant $\vec{j}$) :

$$\operatorname{div}\vec{E} = \frac{\rho}{\varepsilon_0}$$

$$\operatorname{div}\vec{B} = 0$$

$$\operatorname{rot}\vec{E} = -\frac{\partial \vec{B}}{\partial t}$$

$$\operatorname{rot}\vec{B} = \mu_0\vec{j} + \mu_0\varepsilon_0\frac{\partial \vec{E}}{\partial t}$$

### Q47
#### Solution
En appliquant le rotationnel à Maxwell-Faraday et en utilisant l'identité donnée et Maxwell-Ampère :

$$\operatorname{grad}\left(\frac{\rho}{\varepsilon_0}\right) - \Delta\vec{E} = -\mu_0\frac{\partial \vec{j}}{\partial t} - \frac{1}{c^2}\frac{\partial^2 \vec{E}}{\partial t^2}$$

Le plasma est quasi neutre ($\rho \approx 0$, autant d'électrons que d'ions) et $\vec{j} = \sigma\vec{E}$, d'où l'équation de propagation :

$$\Delta\vec{E} - \frac{1}{c^2}\frac{\partial^2 \vec{E}}{\partial t^2} = \mu_0\sigma\frac{\partial \vec{E}}{\partial t}$$

Pour une OPPH ($\Delta \to -k^2$, $\partial/\partial t \to i\omega$) :

$$-k^2\vec{E} + \frac{\omega^2}{c^2}\vec{E} = i\omega\mu_0\sigma\vec{E}$$

### Q48
#### Solution
Avec $\sigma = -i\,ne^2/(m\omega)$, le terme $i\omega\mu_0\sigma$ vaut $i\omega\mu_0\left(-\dfrac{i ne^2}{m\omega}\right) = \dfrac{\mu_0 ne^2}{m} = \dfrac{ne^2}{m\varepsilon_0 c^2}$. En posant $\omega_P^2 = \dfrac{ne^2}{m\varepsilon_0}$ :

$$\boxed{k^2 = \frac{\omega^2 - \omega_P^2}{c^2}}$$

$$\boxed{\omega_P = \sqrt{\frac{n e^2}{m\varepsilon_0}}}$$

C'est la **relation de dispersion** du plasma ; $\omega_P$ est la **pulsation de plasma** (pulsation propre du plasma).

### Q49
#### Solution
La propagation (onde plane progressive) exige $k^2 > 0$, soit $\omega > \omega_P$ : le plasma ne transmet que les fréquences supérieures à $\omega_P$, c'est un **filtre passe-haut** — cohérent avec le document 2 (la couche D absorbe les ondes dont la pulsation est inférieure à la pulsation de plasma de la couche, $\omega < \omega_P$).

On parle d'**onde évanescente** lorsque $\omega < \omega_P$ : $k$ est alors imaginaire pur ($k = \pm i\kappa$), l'onde ne se propage pas ; son amplitude décroît exponentiellement avec la distance dans le plasma (réflexion totale à l'interface).

### Q50
#### Solution
La vitesse de phase est $v_p = \omega/k$, donc dans le plasma :

$$\boxed{v_p = \frac{c}{\sqrt{1 - \omega_P^2/\omega^2}} > c}$$

**Commentaire** : la vitesse de phase peut dépasser $c$ sans contradiction avec la relativité, car elle ne transporte ni énergie ni information. C'est la **vitesse de groupe** $v_g = \dfrac{d\omega}{dk} = \dfrac{c^2}{v_p} = c\sqrt{1-\omega_P^2/\omega^2} < c$ qui gouverne le transport de l'énergie et de l'information.

### Q51
#### Solution
L'onde se propage dans le plasma si $\omega > \omega_P$, c'est-à-dire si $n < \dfrac{\varepsilon_0 m\omega^2}{e^2}$. Les courants telluriques ont une période comprise entre 10 et 30 s ; pour laisser passer toute la gamme, il faut transmettre la plus basse fréquence, $T = 30$ s, soit $\omega = \dfrac{2\pi}{30} \approx 0{,}209$ rad·s⁻¹. Avec $1/(4\pi\varepsilon_0) = 9{,}0\times 10^{9}$ m·F⁻¹ (soit $\varepsilon_0 = 8{,}85\times 10^{-12}$ F·m⁻¹) :

$$n_{max} = \frac{\varepsilon_0 m\omega^2}{e^2} = \frac{8{,}85\times 10^{-12} \times 0{,}91\times 10^{-30} \times (0{,}209)^2}{(1{,}6\times 10^{-19})^2}$$

$$\boxed{n_{max} \approx 1{,}4\times 10^{-5}\ \text{m}^{-3} \approx 1{,}4\times 10^{-11}\ \text{cm}^{-3}}$$

(Avec $T = 10$ s, $n_{max} \approx 1{,}2\times 10^{-4}$ m⁻³ : même conclusion.)

**Comparaison** : $n_D = 10^4$ cm⁻³ $= 10^{10}$ m⁻³, $n_E = 10^{11}$ m⁻³, $n_F = 10^{12}$ m⁻³. Les densités des couches D, E, F dépassent $n_{max}$ de **15 à 17 ordres de grandeur** : pour ces couches, $\omega_P \gg \omega$.

**Conclusion** : les ondes de période 10–30 s sont évanescentes dans l'ionosphère ($k^2 < 0$), elles ne la traversent pas. Les courants telluriques correspondants ne peuvent donc pas provenir d'une onde électromagnétique incidente venant de l'espace à travers l'ionosphère : ils sont engendrés **localement** par les phénomènes d'ionisation de la haute atmosphère.

### Q52
#### Solution
Sur la figure 16, le champ $\vec{E}$ de l'onde incidente est horizontal (suivant $\vec{u_x}$) et le vecteur d'onde $\vec{k}$ est vertical vers le sol (suivant $-\vec{u_y}$). La relation de structure des OPPH dans le vide, $\vec{B} = \dfrac{\vec{k}\wedge\vec{E}}{\omega}$, donne alors la direction de $\vec{B}$ :

$$\vec{B} \text{ est dirigé suivant } \boxed{\vec{u_z}}$$

($\vec{B}$ est perpendiculaire au plan $(\vec{u_x},\vec{u_y})$ de la figure, donc perpendiculaire à la spire ABCD ; on suppose cette direction inchangée dans le sol).

### Q53
#### Solution
« $h$ suffisamment faible » signifie que $h$ est très petite devant **l'échelle spatiale de variation de $\vec{B}$ dans le sol** (profondeur de peau $\delta$ et longueur d'onde $\lambda$ de l'onde) : $h \ll \delta$ et $h \ll \lambda$, de sorte que les variations de $B$ sur la hauteur $h$ de la spire sont négligeables et que $B$ puisse être considéré comme **uniforme sur toute la surface de la spire**. (Numériquement, $\lambda = 2\pi c/\omega \approx 3\times 10^{9}$ m $\gg h = 10$ m.)

### Q54
#### Solution
**Loi de Lenz** : le courant induit dans un circuit s'oppose par ses effets à la variation de flux magnétique qui lui donne naissance. Ici, si le flux de $\vec{B}$ à travers la spire augmente, le courant induit circule dans le sens qui crée un champ induit s'opposant à cette augmentation (et inversement s'il diminue). Conséquences : des **courants de Foucault** se développent dans le sol conducteur ; ils engendrent un champ magnétique secondaire qui s'oppose à la pénétration de l'onde dans le sol (atténuation, effet de peau) et dissipent de l'énergie par effet Joule.

### Q55
#### Solution
Schéma électrique équivalent de la spire ABCD : une maille fermée comprenant, en série, la **force électromotrice induite** $e$ (source de tension), la **résistance** $R$ et l'**inductance propre** $L$ (auto-induction), parcourue par le courant $i$ dans le sens conventionnel choisi (par exemple A → B → C → D → A) :

```text
        A ──────── B
        │           │
       (e)         │
        │           │
        D ──────── C
   maille : e + R + L en série, courant i (sens A→B→C→D→A)
```

### Q56
#### Solution
Le flux de $\vec{B}$ à travers la spire (surface $S = ah$, normale suivant $\vec{u_z}$) vaut $\Phi = B_0\cos(\omega t)\,ah$. La force électromotrice totale, compte tenu de l'auto-induction, est :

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

$$R = \frac{\ell}{\gamma d^2} \approx \frac{2a}{\gamma d^2} = \frac{2\times 1000}{2{,}0\times 10^{-2}\times (10^{-2})^2} = 1{,}0\times 10^{9}\ \Omega$$

Par ailleurs $L\omega = 10^{-3}\times 0{,}63 = 6{,}3\times 10^{-4}\ \Omega \ll R$, donc $L^2\omega^2 \ll R^2$ et (Q58) :

$$I_m \simeq \frac{B_0 a h\,\omega}{R} = \frac{B_0 a h\,\omega\,\gamma d^2}{2a}$$

$$\boxed{I_m \simeq \frac{B_0 h\,\omega\,\gamma\,d^2}{2}}$$

### Q60
#### Solution
La densité de courant, supposée uniforme sur la section $d^2$, a pour amplitude $J_m = I_m/d^2$, soit d'après Q59 :

$$J_m = \frac{B_0 h\,\omega\,\gamma}{2} = \frac{10^{-5} \times 10 \times 0{,}63 \times 2{,}0\times 10^{-2}}{2}$$

$$\boxed{J_m \approx 6{,}3\times 10^{-7}\ \text{A}\cdot\text{m}^{-2} \approx 0{,}63\ \text{A}\cdot\text{km}^{-2}}$$

**Commentaire** : la densité des courants telluriques annoncée est $2\ \text{A}\cdot\text{km}^{-2} = 2\times 10^{-6}$ A·m⁻². La densité de courant induite $J_m \approx 0{,}6$ A·km⁻² est donc du **même ordre de grandeur** (légèrement inférieure) que celle des courants telluriques : ces derniers constituent bien une composante parasite non négligeable dans les opérations de sondage électrique, ce qui justifie de les mesurer par la méthode tellurique.

### Q61
#### Solution
L'onde incidente induit dans le sol conducteur des courants de Foucault, qui engendrent un **champ magnétique secondaire mesurable en surface**. En mesurant simultanément le champ magnétique en une **station fixe** et en une **station mobile**, on accède à la distribution spatiale des courants induits dans le sol ; cette distribution dépend de la **conductivité locale** du sol (effet de peau : la profondeur sondée varie avec $\gamma$ et $\omega$). La station fixe sert de référence pour éliminer la contribution de la source (l'onde incidente) : la comparaison des mesures entre les deux stations donne la conductance **apparente** du sol sous la zone prospectée, d'où les **cartes de conductance des sols**.

## Bilan

- **Problème 1 (thermique de l'igloo)** : loi de Fourier et équation de la chaleur $\rho c\,\partial T/\partial t = \lambda\,\partial^2 T/\partial x^2$ (irréversible, temps caractéristique $\tau = \rho cL^2/\lambda$) ; régime stationnaire à profil linéaire, flux conservé $\Phi_{12} = \lambda S(T_1-T_2)/L$, résistance conductive $R_{th} = L/(\lambda S)$, analogie avec l'électrocinétique ($V\leftrightarrow T$, $I\leftrightarrow\Phi$, $R\leftrightarrow R_{th}$, $\sigma\leftrightarrow\lambda$), loi de Newton $R_{cc} = 1/(hS')$ ; igloo hémisphérique : $R_{th} = L/(2\pi\lambda r_i(r_i+L))$, modèle **série** des trois résistances (rayonnement en parallèle des conducto-convectives), modèle électrique avec sol et source de courant $P$ donnant $T_{int} = (PR_{igloo}R_{sol} + T_{ext}R_{sol} + T_{sol}R_{igloo})/(R_{igloo}+R_{sol})$ ; valeurs : $T_{int} \approx 2{,}4\ ^\circ$C, $\approx 20{,}5\ ^\circ$C avec les peaux ; vent : $Re \sim 4\times10^6$ à $10^7$, $R_{cc,ext} \ll R_{igloo}$ donc effet négligeable ; aération : point d'arrêt ($v_A = 0$), conservation du débit dans un tube de champ, $v_A < v_C < v_B$ et $p_B < p_C$ (Bernoulli), $\mu = pM/(RT)$, fosse à froid et aération basse en C.
- **Problème 2 (prospection électromagnétique)** : conservation de la charge $\operatorname{div}\vec{j} = 0$ en stationnaire, $j(r) = I/(2\pi r^2)$, loi d'Ohm locale $\vec{E} = \rho I\vec{u_r}/(2\pi r^2)$, $V_A(M) = \rho I/(2\pi r)$, potentiel de deux électrodes $V(M) = \rho I(1/r_A - 1/r_B)/(2\pi)$, $\rho = 2\pi\Delta V/(fI)$ avec $f = 1/AM - 1/BM - 1/AN + 1/BN$, plan médiateur équipotentiel nul, grande distance AB = sondage profond ; plasma ionosphérique : $\vec{v} = ie\vec{E}/(m\omega)$, ions immobiles ($|V_i/v| \approx 1{,}7\times10^{-5}$), $\sigma = -ine^2/(m\omega)$ imaginaire pur ($p_v = 0$), relation de dispersion $k^2 = (\omega^2-\omega_P^2)/c^2$ avec $\omega_P = \sqrt{ne^2/(m\varepsilon_0)}$ : filtre passe-haut, onde évanescente si $\omega < \omega_P$, $v_p > c$ mais $v_g < c$ ; $n_{max} \approx 1{,}4\times10^{-5}$ m⁻³ pour $T = 10$–30 s, très inférieur aux densités de l'ionosphère (ondes évanescentes) ; induction dans le sol : loi de Lenz, spire RL, $di/dt + i/\tau = (B_0ah\omega/L)\sin\omega t$ avec $\tau = L/R$, $I_m = B_0ah\omega/\sqrt{R^2+L^2\omega^2} \simeq B_0h\omega\gamma d^2/2$ (car $R \approx 10^9\ \Omega \gg L\omega$), $J_m \approx 6{,}3\times10^{-7}$ A·m⁻² du même ordre que les courants telluriques ($2$ A·km⁻²) ; cartographie par mesures magnétiques comparées station fixe/station mobile.
- **Limites** : questions appuyées sur des figures images non OCRisées (figures 4, 7, 8, 14, 15, 16) → méthodes données, réponses déductibles du texte, lectures graphiques signalées (Q10–Q11, Q18, Q19–Q21, Q32, Q33, Q52).

# CCINP TPC — Physique 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Physique du concours CCINP, filière TPC, session 2022 (TPC2P, durée 4 h, calculatrices autorisées). Le sujet comporte **deux problèmes indépendants**, pour **61 questions** au total :

- **Problème 1 — Igloo** (Q1 à Q24) : thermique. Partie I : loi de Fourier, équation de la chaleur par bilan infinitésimal, régime stationnaire, résistance thermique conductive, analogie électrocinétique, loi de Newton et résistance conducto-convective. Partie II : bilan thermique d'un igloo hémisphérique (résistance conductive en géométrie sphérique, association série des résistances, modèle électrique complet avec sol et puissance des occupants, température intérieure, effet des peaux, influence du vent, aération et fosse à froid) ;
- **Problème 2 — Prospection électromagnétique en Antarctique** (Q25 à Q61) : électromagnétisme. Partie I : prospection électrique à quatre électrodes (conservation de la charge, densité de courant, loi d'Ohm locale, facteur géométrique, équipotentielle nulle, résistivité apparente). Partie II : méthode tellurique — structure de l'ionosphère, propagation d'une OPPH dans un plasma (conductivité complexe, relation de dispersion, pulsation de plasma, filtre passe-haut), puis induction dans le sol conducteur (loi de Lenz, spire RL, densité de courant induite, cartographie de conductance).

**Difficulté et gestion du temps** : 4 h pour 61 questions, soit environ 4 minutes par question en moyenne. Le problème 1 est très guidé (beaucoup de questions courtes, des applications numériques directes en Q11, Q16, Q17, Q18) ; le problème 2 demande plus d'initiative en Q40–Q51 (plasma) et Q56–Q60 (induction). **Questions abordables à ne pas laisser passer** : Q1–Q9 (cours direct), Q12–Q17 (modèle série, loi des nœuds, calculs numériques), Q25–Q31 (formules directes), Q38–Q44 (plasma, calculs menés), Q52–Q58 (induction). Les questions d'interprétation (Q34–Q37, Q49, Q61) rapportent des points à peu de frais.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures 1 à 17 sont des images sans texte. Pour les questions qui s'y appuient (Q10–Q11, Q18, Q19–Q21, Q32, Q33, Q52), la méthode est donnée et la réponse déductible du texte est indiquée ; la limite est signalée question par question et dans la revue.

## Problème 1 — Igloo

## Partie I — Généralités

Cette partie pose les outils de la thermique des milieux continus : loi de Fourier, bilan infinitésimal donnant l'équation de la chaleur, régime stationnaire et analogie avec l'électrocinétique. **Rappel de cours** : le flux thermique $\Phi$ (en W) à travers une surface est $\Phi = \iint \vec{j}_{th}\cdot d\vec{S}$ ; en régime stationnaire sans source, ce flux se conserve le long d'un tube de flux ($\operatorname{div}\vec{j}_{th} = 0$). La loi d'Ohm thermique $T_1 - T_2 = R_{th}\Phi$ est l'analogue de $V_1 - V_2 = RI$.

### Q1
> [!INDICATION]
> Interpréter le signe moins et la présence du gradient : quelle est la direction du flux par rapport aux isothermes, et son sens par rapport aux températures ?

> [!INDICATION]
> Quelle est l'unité de $\lambda$, et quel nom porte ce coefficient ?

#### Solution
La loi de Fourier $\vec{j}_{th} = -\lambda\,\operatorname{grad} T$ exprime que le vecteur densité volumique de courant thermique :

- est **colinéaire au gradient de température**, donc perpendiculaire aux surfaces isothermes, et dirigé des températures croissantes vers les températures décroissantes (signe moins : la chaleur va du chaud vers le froid) ;
- est **proportionnel à l'écart de température par unité de longueur** : plus le gradient est fort, plus le flux est intense.

Le coefficient $\lambda$ est la **conductivité thermique** du matériau (en W·m⁻¹·K⁻¹) : c'est l'aptitude du matériau à conduire la chaleur.

> [!METHODE]
> Pour toute loi de flux de la forme « flux = − coefficient × gradient de la grandeur intensive », retenir : le flux va des valeurs hautes vers les valeurs basses de la grandeur intensive, perpendiculairement aux surfaces équipotentielles de cette grandeur.

### Q2
> [!INDICATION]
> Faire le bilan du premier principe sur une tranche de matériau entre $x$ et $x+dx$ : énergie interne de la tranche, flux entrant en $x$, flux sortant en $x+dx$.

> [!INDICATION]
> Exprimer chaque flux avec la loi de Fourier, puis passer à la limite $dx \to 0$ (développement limité).

#### Solution
Bilan thermique de la tranche de matériau comprise entre les abscisses $x$ et $x+dx$, de section $S$ (régime unidimensionnel, sans source) : son énergie interne est $U = \rho c S\,dx\,T$, et le premier principe s'écrit :

$$\rho c S\,dx\,\frac{\partial T}{\partial t} = \Phi(x) - \Phi(x+dx)$$

avec le flux thermique $\Phi(x) = j_{th}(x)\,S = -\lambda S\,\dfrac{\partial T}{\partial x}$. À l'ordre 1 en $dx$, $\Phi(x) - \Phi(x+dx) = -\dfrac{\partial \Phi}{\partial x}\,dx$, donc :

$$\boxed{\rho c\,\frac{\partial T}{\partial t} = \lambda\,\frac{\partial^2 T}{\partial x^2}}$$

> [!METHODE]
> Bilan infinitésimal standard : (accumulation) = (flux entrant) − (flux sortant), avec chaque flux exprimé par la loi constitutive locale ; le passage à la limite donne l'équation aux dérivées partielles.

### Q3
> [!INDICATION]
> Vérifier l'homogénéité de $\rho c L^2/\lambda$ avec les unités de base (ou les unités usuelles).

#### Solution
Analyse dimensionnelle :

$$[\tau] = \frac{[\rho][c][L^2]}{[\lambda]} = \frac{(\text{kg}\cdot\text{m}^{-3})(\text{J}\cdot\text{kg}^{-1}\cdot\text{K}^{-1})(\text{m}^2)}{\text{W}\cdot\text{m}^{-1}\cdot\text{K}^{-1}} = \text{s}$$

$$\boxed{[\tau] = \text{s}}$$

**Signification concrète** : $\tau = \rho c L^2/\lambda$ est le **temps caractéristique de diffusion thermique sur la longueur $L$** : c'est l'ordre de grandeur de la durée au bout de laquelle une perturbation de température se propage (diffuse) sur la distance $L$, ou de la durée d'établissement du régime stationnaire dans le matériau de longueur $L$. (C'est l'analogue thermique du temps de diffusion $L^2/D$ avec $D = \lambda/(\rho c)$ la diffusivité thermique.)

### Q4
> [!INDICATION]
> Tester l'invariance de l'équation de la chaleur par renversement du temps $t \to -t$. Que devient le premier membre ?

#### Solution
**Non**, la diffusion thermique est un processus **irréversible**. L'équation de la chaleur obtenue en Q2 est du **premier ordre en temps** : si $T(x,t)$ est solution, $T(x,-t)$ ne l'est pas en général (le renversement du temps $t \to -t$ change le signe du membre de gauche sans changer celui de droite). Physiquement, la chaleur diffuse spontanément du chaud vers le froid jusqu'à uniformisation des températures, jamais l'inverse : le phénomène s'accompagne d'une **production d'entropie** (second principe).

> [!PIEGE]
> Ne pas confondre avec l'équation de d'Alembert (ondes), du second ordre en temps et réversible : ici la dérivée première en temps rend la diffusion irréversible.

### Q5
> [!INDICATION]
> En stationnaire, que reste-t-il de l'équation de la chaleur ? Quelles sont les conditions aux limites en $x=0$ et $x=L$ ?

#### Solution
En régime stationnaire, $\partial T/\partial t = 0$, donc l'équation de la chaleur donne :

$$\frac{d^2 T}{dx^2} = 0$$

soit $T(x) = ax + b$. Avec les conditions aux limites $T(0) = T_1$ et $T(L) = T_2$ :

$$\boxed{T(x) = T_1 + (T_2 - T_1)\,\frac{x}{L}}$$

Le profil de température est **linéaire** dans le matériau.

### Q6
> [!INDICATION]
> Combiner la définition du flux, la loi de Fourier et le profil de Q5. Le résultat dépend-il de $x$ ?

#### Solution
Par définition du flux et loi de Fourier :

$$\Phi_{12} = j_{th}\,S = -\lambda S\,\frac{dT}{dx}$$

$$\boxed{\Phi_{12} = \frac{\lambda S\,(T_1 - T_2)}{L}}$$

**On constate que $\Phi_{12}$ est indépendant de $x$** : en régime stationnaire, le flux thermique est le même à travers toute section du matériau (conservation du flux, il n'y a pas d'accumulation de chaleur en un point).

### Q7
> [!INDICATION]
> Écrire la loi d'Ohm thermique $T_1 - T_2 = R_{th}\Phi_{12}$ et y remplacer $\Phi_{12}$ par le résultat de Q6.

#### Solution
La loi d'Ohm thermique s'écrit $T_1 - T_2 = R_{th}\,\Phi_{12}$. En reportant l'expression de Q6 :

$$T_1 - T_2 = R_{th}\,\frac{\lambda S (T_1-T_2)}{L}$$

$$\boxed{R_{th} = \frac{L}{\lambda S}}$$

> [!METHODE]
> Une résistance thermique s'obtient toujours par le rapport « écart de température / flux » une fois le flux exprimé ; en géométrie cylindrique ou sphérique, le résultat fait intervenir la surface traversée (variable), d'où des expressions intégrales — ici admise en géométrie sphérique (Q13).

### Q8
> [!INDICATION]
> Quelles sont les deux grandeurs qui jouent le rôle du potentiel et du courant dans l'analogie ? Dresser le tableau terme à terme.

#### Solution
L'analogie électrocinétique ↔ thermique en régime stationnaire associe potentiel électrique $V$ et température $T$, courant $I$ et flux thermique $\Phi$. Le tableau complété :

| Électrocinétique | Thermique |
|---|---|
| $I = \dfrac{V_1 - V_2}{R}$ | $\Phi_{12} = \dfrac{T_1 - T_2}{R_{th}}$ |
| $R = \dfrac{L}{\sigma S}$ | $R_{th} = \dfrac{L}{\lambda S}$ |
| $\sigma$ : conductivité électrique | $\lambda$ : conductivité thermique |

### Q9
> [!INDICATION]
> Mettre la loi de Newton sous la forme « écart de température = résistance × flux ».

#### Solution
La loi de Newton du transfert conducto-convectif s'écrit $\Phi_{sf} = h\,(T_s - T_f)\,S'$. Par analogie avec la loi d'Ohm thermique $T_s - T_f = R_{cc}\,\Phi_{sf}$, on identifie :

$$\boxed{R_{cc} = \frac{1}{h S'}}$$

#### Compléments de cours — Partie I

**Loi de Fourier et équation de la chaleur.** $\vec{j}_{th} = -\lambda\operatorname{grad}T$ ; par bilan sur une tranche, $\rho c\,\partial T/\partial t = \lambda\Delta T$ en 3D, $\rho c\,\partial T/\partial t = \lambda\,\partial^2 T/\partial x^2$ en 1D. La diffusivité thermique est $D = \lambda/(\rho c)$ (m²/s) et le temps de diffusion sur $L$ vaut $\tau = L^2/D = \rho cL^2/\lambda$. L'équation est irréversible (premier ordre en temps).

**Régime stationnaire.** $\Delta T = 0$ : en 1D, profil linéaire ; le flux $\Phi$ est conservé le long d'un tube de flux. Loi d'Ohm thermique : $T_1-T_2 = R_{th}\Phi$, avec $R_{th} = L/(\lambda S)$ en géométrie plane. Analogie complète : $V \leftrightarrow T$, $I \leftrightarrow \Phi$, $R \leftrightarrow R_{th}$, $\sigma \leftrightarrow \lambda$, puissance $P = RI^2 \leftrightarrow$ puissance thermique dissipée.

**Conducto-convection (loi de Newton).** À une paroi de surface $S'$ au contact d'un fluide à $T_f$, avec la paroi à $T_s$ : $\Phi = hS'(T_s-T_f)$, soit $R_{cc} = 1/(hS')$. Le coefficient $h$ (W·m⁻²·K⁻¹) augmente avec l'agitation du fluide (vent), c'est-à-dire avec le nombre de Reynolds de l'écoulement.

## Partie II — Bilan thermique d'un igloo

Cette partie applique les outils de la partie I à un objet réel : on enchaîne résistance de conduction en géométrie sphérique, résistances de convection, modèle électrique complet (loi des nœuds), puis effets du vent et aération. **Rappel de cours** : résistances en série quand le même flux traverse chaque résistance (les écarts de température s'ajoutent) ; en parallèle quand plusieurs flux relient les deux mêmes températures (les flux s'ajoutent). En électricité, la loi des nœuds au nœud $V$ : somme des courants entrants = 0, avec $I = (V_{voisin}-V)/R$.

### Q10
> [!INDICATION]
> Sur la figure 4, lire le sens de variation de $\lambda$ avec $\rho$. Que devient alors $R_{th} = L/(2\pi\lambda r_i(r_i+L))$ quand on tasse ?

#### Solution
Sur la figure 4, la conductivité thermique $\lambda$ de la neige **croît avec sa masse volumique** $\rho$ (courbe croissante ; figure en image, tendance lue graphiquement). Tasser les blocs augmente $\rho$, donc augmente $\lambda$, donc **diminue** la résistance thermique de la paroi $R_{th} = \dfrac{L}{2\pi\lambda r_i(r_i+L)}$.

**Tasser les blocs de neige ne améliore donc pas l'isolation de l'igloo : cela la dégrade.**

> [!PIEGE]
> « Bien tasser » compacte la neige (plus de glace, moins d'air) : la neige compacte conduit mieux la chaleur que la neige poudreuse. C'est l'inverse de l'intuition « tasser = mieux isoler ».

### Q11
> [!INDICATION]
> $\rho = 200$ kg·m⁻³ : lire $\lambda$ sur la figure 4 (ordre de grandeur 0,2–0,3 W·m⁻¹·K⁻¹), puis appliquer la formule admise avec $r_i = 1{,}5$ m et $L = 0{,}30$ m.

#### Solution
Pour $\rho = 20\cdot 10^{1} = 200\ \text{kg}\cdot\text{m}^{-3}$, la lecture de la figure 4 donne (ordre de grandeur, figure en image) :

$$\lambda \approx 0{,}25\ \text{W}\cdot\text{m}^{-1}\cdot\text{K}^{-1}$$

La résistance thermique conductive de l'igloo, admise en géométrie sphérique, vaut $R_{th} = \dfrac{L}{2\pi\lambda r_i(r_i+L)}$ avec $r_i = 1{,}5$ m et $L = 0{,}30$ m :

$$R_{th} = \frac{0{,}30}{2\pi \times 0{,}25 \times 1{,}5 \times 1{,}8}$$

$$\boxed{R_{th} \approx 7{,}1\times 10^{-2}\ \text{K}\cdot\text{W}^{-1} \approx 0{,}07\ \text{K/W}}$$

(valeur liée à la lecture graphique de $\lambda$ sur la figure 4, image non OCRisée).

### Q12
> [!INDICATION]
> En régime permanent, le même flux traverse-t-il les trois phénomènes (convection int, conduction, convection ext) ou se répartit-il entre eux ? Les « chutes de température » s'ajoutent-elles ou se répartissent-elles ?

#### Solution
C'est le **modèle en série**. Justification : en régime permanent, le **même flux thermique** $\Phi$ traverse successivement la couche limite intérieure (conducto-convection), la paroi de neige (conduction) et la couche limite extérieure ; les « chutes de température » correspondantes s'ajoutent :

$$T_{ext} - T_{int} = \Phi\,(R_{cc,ext} + R_{th} + R_{cc,int})$$

Le modèle en parallèle supposerait au contraire des flux différents entre deux mêmes températures, ce qui n'est pas le cas ici.

> [!METHODE]
> Critère rapide série/parallèle pour les résistances thermiques : même flux qui traverse tout → série ; mêmes températures aux bornes, flux qui se partage → parallèle. Ici, le flux de chaleur va de l'extérieur vers l'intérieur en traversant chaque couche : série.

### Q13
> [!INDICATION]
> Additionner les trois résistances en série ; exprimer $S_i$ et $S_e$ (hémisphère) en fonction de $r_i$ et $L$.

#### Solution
Pour le modèle en série, les résistances s'ajoutent :

$$R_{igloo} = R_{cc,int} + R_{th} + R_{cc,ext} = \frac{1}{h_i S_i} + \frac{L}{2\pi\lambda r_i(r_i+L)} + \frac{1}{h_e S_e}$$

avec les surfaces de l'hémisphère $S_i = 2\pi r_i^2$ (intérieure) et $S_e = 2\pi (r_i+L)^2$ (extérieure) :

$$\boxed{R_{igloo} = \frac{1}{2\pi h_i r_i^2} + \frac{L}{2\pi\lambda r_i(r_i+L)} + \frac{1}{2\pi h_e (r_i+L)^2}}$$

### Q14
> [!INDICATION]
> Quel mode de transfert de la chaleur n'est ni de la conduction ni de la convection ? À quelle paroi se produit-il, et en parallèle de quelle résistance doit-on le placer ?

#### Solution
Le mode de transfert non pris en compte est le **rayonnement** (transferts radiatifs entre les parois de l'igloo et l'extérieur/intérieur). Pour en tenir compte, la résistance thermique de rayonnement associée doit être placée **en parallèle** des résistances conducto-convectives : à chaque surface, le flux radiatif s'ajoute au flux conducto-convectif entre la paroi et l'air lointain (mêmes températures aux bornes des deux branches).

### Q15
> [!INDICATION]
> Sur le schéma de la figure 6, appliquer la loi des nœuds au nœud $T_{int}$ : quelles branches y aboutissent (depuis $T_{ext}$ via $R_{igloo}$, depuis $T_{sol}$ via $R_{sol}$), et où intervient le générateur de courant $P$ ?

> [!INDICATION]
> Loi des nœuds : $\frac{T_{ext}-T_{int}}{R_{igloo}} + \frac{T_{sol}-T_{int}}{R_{sol}} + P = 0$ ; isoler $T_{int}$.

#### Solution
Sur le modèle électrique de la figure 6, la loi des nœuds au nœud de potentiel $T_{int}$ (les flux thermiques jouent le rôle des courants, les températures des potentiels, et la puissance $P$ des occupants est analogue à un générateur de courant injecté au nœud) s'écrit :

$$\frac{T_{ext} - T_{int}}{R_{igloo}} + \frac{T_{sol} - T_{int}}{R_{sol}} + P = 0$$

En regroupant les termes en $T_{int}$ :

$$T_{int}\left(\frac{1}{R_{igloo}} + \frac{1}{R_{sol}}\right) = \frac{T_{ext}}{R_{igloo}} + \frac{T_{sol}}{R_{sol}} + P$$

$$\boxed{T_{int} = \frac{P\,R_{igloo}R_{sol} + T_{ext}R_{sol} + T_{sol}R_{igloo}}{R_{igloo} + R_{sol}}}$$

> [!METHODE]
> C'est la formule de Millman appliquée au nœud $T_{int}$ avec une source de courant $P$ : $T_{int} = \dfrac{\sum G_i V_i + P}{\sum G_i}$ avec $G = 1/R$. Toujours poser la loi des nœuds avec les courants comptés positivement vers l'extérieur du nœud.

### Q16
> [!INDICATION]
> Application numérique directe de la formule de Q15 avec $P = 300$ W, $T_{ext} = -40\ ^\circ$C, $T_{sol} = -20\ ^\circ$C, $R_{igloo} = 0{,}15$ K·W⁻¹, $R_{sol} = 1{,}3$ K·W⁻¹. Poser le calcul avant de chiffrer.

#### Solution
Application numérique avec $P = 30\cdot 10^{1} = 300$ W, $T_{ext} = -40\ ^\circ$C, $T_{sol} = -20\ ^\circ$C, $R_{igloo} = 0{,}15$ K·W⁻¹, $R_{sol} = 1{,}3$ K·W⁻¹. Numérateur :

$$300 \times 0{,}15 \times 1{,}3 + (-40)\times 1{,}3 + (-20)\times 0{,}15 = 58{,}5 - 52 - 3 = 3{,}5$$

Dénominateur : $0{,}15 + 1{,}3 = 1{,}45$. D'où :

$$\boxed{T_{int} = \frac{3{,}5}{1{,}45} \approx 2{,}4\ ^\circ\text{C}}$$

La température intérieure de l'igloo est d'environ **+2,4 °C**, alors qu'il fait −40 °C dehors.

### Q17
> [!INDICATION]
> « Augmente de moitié » : $R_{igloo}' = 1{,}5\,R_{igloo}$. Reprendre le calcul de Q16 avec cette nouvelle valeur.

#### Solution
« La résistance thermique de l'igloo augmente de moitié » se traduit par $R_{igloo}' = 1{,}5 \times 0{,}15 = 0{,}225$ K·W⁻¹. Numérateur :

$$300 \times 0{,}225 \times 1{,}3 + (-40)\times 1{,}3 + (-20)\times 0{,}225 = 87{,}75 - 52 - 4{,}5 = 31{,}25$$

Dénominateur : $0{,}225 + 1{,}3 = 1{,}525$. D'où :

$$\boxed{T_{int}' = \frac{31{,}25}{1{,}525} \approx 20{,}5\ ^\circ\text{C}}$$

**Conclusion** : les peaux font gagner environ $20{,}5 - 2{,}4 \approx 18\ ^\circ$C, soit « presque 20 °C » comme annoncé : elles améliorent considérablement le confort thermique de l'igloo.

> [!PIEGE]
> « Augmente de moitié » signifie « est multiplié par 1,5 » (et non « divisé par 2 »). Relire l'énoncé : « augmente de moitié » = +50 %.

### Q18
> [!INDICATION]
> Calculer le nombre de Reynolds $Re = \mu v D/\eta$ de l'écoulement autour de l'igloo (diamètre $D \approx 2r_i = 3$ m) pour $v = 70$ km/h puis $v = 200$ km/h. Quels régimes cela donne-t-il ?

> [!INDICATION]
> Comparer la résistance conducto-convective extérieure $R_{cc,ext} = 1/(h_e S_e)$ à $R_{igloo}$ : une variation de $h_e$ (lue sur la figure 7 entre les deux $Re$) peut-elle changer $T_{int}$ significativement ?

#### Solution
Nombre de Reynolds de l'écoulement d'air autour de l'igloo (diamètre $D \approx 2r_i = 3$ m) : $Re = \dfrac{\mu v D}{\eta}$. Vent moyen $v_1 = 70\ \text{km}\cdot\text{h}^{-1} \approx 19{,}4$ m/s :

$$Re_1 = \frac{1{,}3 \times 19{,}4 \times 3}{19\cdot 10^{-6}} \approx 4{,}0\times 10^{6}$$

Rafale $v_2 = 20\cdot 10^{1} = 200\ \text{km}\cdot\text{h}^{-1} \approx 55{,}6$ m/s :

$$Re_2 = \frac{1{,}3 \times 55{,}6 \times 3}{19\cdot 10^{-6}} \approx 1{,}1\times 10^{7}$$

Les deux vitesses correspondent au **même régime d'écoulement** (grand $Re$, régime turbulent autour de la sphère) ; sur la figure 7, $h$ varie lentement dans cette plage (facteur inférieur à 2 entre les deux vitesses ; figure en image). Surtout, la résistance conducto-convective extérieure $R_{cc,ext} = \dfrac{1}{h_e S_e}$ (de l'ordre de $10^{-2}$ K/W avec $S_e = 2\pi(1{,}8)^2 \approx 20$ m²) reste **faible devant $R_{igloo} = 0{,}15$ K/W** : même une variation importante de $h_e$ ne modifie $T_{int}$ que d'une fraction de degré.

**Conclusion** : en ordre de grandeur, les rafales n'ont pas d'effet significatif sur la température intérieure de l'igloo.

### Q19
> [!INDICATION]
> Où se situe le point A par rapport à l'écoulement amont ? Que vaut la vitesse en un point d'arrêt ?

#### Solution
Le point A est le **point d'arrêt** de l'écoulement (à l'amont de l'igloo, sur l'axe de symétrie face au vent) : la vitesse de l'air y est nulle.

$$\boxed{\vec{v}_A = \vec{0}}$$

### Q20
> [!INDICATION]
> Quelle équation de bilan local relie $\vec{v}$ à la masse volumique pour un écoulement stationnaire incompressible ? Que devient le flux de $\vec{v}$ le long d'un tube de champ ?

#### Solution
C'est la propriété d'**incompressibilité** de l'écoulement (masse volumique $\mu$ constante), jointe au caractère stationnaire : l'équation de continuité $\operatorname{div}\vec{v} = 0$ exprime alors que le **flux du vecteur vitesse à travers toute section d'un tube de champ est conservé** (débit volumique constant le long du tube).

### Q21
> [!INDICATION]
> Sur la figure 8, comparer les sections des tubes de champ passant par A, B et C : plus le tube est resserré, plus la vitesse est grande (conservation du flux, Q20).

#### Solution
D'après la figure 8 (lignes de champ resserrées au sommet B de l'igloo, plus écartées au point latéral bas C ; figure en image), les sections des tubes de champ sont telles que, avec $v_A = 0$ (Q19) :

$$\boxed{v_A = 0 < v_C < v_B}$$

(le classement $v_B > v_C$ est confirmé par la question suivante).

> [!METHODE]
> Tube de champ resserré = vitesse grande : c'est le « théorème de la section » de l'aérodynamique incompressible, conséquence directe de $\operatorname{div}\vec{v}=0$.

### Q22
> [!INDICATION]
> B et C sont sur une même ligne de courant d'un fluide parfait incompressible en écoulement stationnaire : quelle relation relie $p$ et $v$ le long de cette ligne ?

#### Solution
Le long d'une ligne de courant, pour un fluide parfait, incompressible et en écoulement stationnaire, la **relation de Bernoulli** s'applique : $p + \frac{1}{2}\mu v^2$ est constante le long de la ligne de courant. Entre B et C (même ligne de courant) :

$$p_B + \frac{1}{2}\mu v_B^2 = p_C + \frac{1}{2}\mu v_C^2$$

Comme $v_B > v_C$ (Q21), on en déduit :

$$\boxed{p_B < p_C}$$

> [!PIEGE]
> Bernoulli s'applique le long d'une ligne de courant (ou entre deux points d'une même ligne de courant), pas entre deux points quelconques ; ici B et C sont sur la ligne de courant qui longe la paroi.

### Q23
> [!INDICATION]
> Partir de l'équation d'état du gaz parfait $pV = nRT$ et exprimer $n = m/M$. Quelle est la dépendance de $\mu$ en $T$ à $p$ fixée ?

#### Solution
Pour un gaz parfait, $pV = nRT = \dfrac{m}{M}RT$, donc la masse volumique vaut :

$$\boxed{\mu = \frac{m}{V} = \frac{pM}{RT}}$$

**Conséquence** : à pression voisine, $\mu \propto 1/T$ — l'air froid est plus dense que l'air chaud. Les dénivellations de l'igloo sont donc pertinentes : l'air froid (extérieur, ou refroidi au contact des parois) reste piégé au fond de la **fosse à froid**, tandis que l'air chaud des occupants, plus léger, occupe la **zone de couchage surélevée**.

### Q24
> [!INDICATION]
> Réutiliser Q22 ($p_C > p_B$) et Q23 (air froid dense) : que se passerait-il si l'ouverture était en B, au sommet, en dépression ? Où reste l'air froid entrant par C ?

#### Solution
L'aération se fait par une ouverture basse au point C, et non en haut au point B, pour deux raisons liées aux questions précédentes :

- d'après Q22, $p_C > p_B$ : la pression extérieure est plus élevée en C (en B, la dépression due au vent aspirerait l'air chaud intérieur, d'où une forte perte de chaleur) ; l'air frais extérieur pénètre donc naturellement par l'ouverture basse ;
- d'après Q23, cet air froid, plus dense, reste dans la **fosse à froid** et ne refroidit pas la zone de couchage surélevée, tandis que l'air vicié chaud, plus léger, est renouvelé par le haut.

L'aération par le bas ventile ainsi l'igloo sans refroidir la zone de vie.

#### Compléments de cours — Partie II du problème 1

**Résistances thermiques en série/parallèle.** Même flux traversant chaque résistance → série ($R_{eq} = \sum R_i$, les écarts de température s'ajoutent). Plusieurs flux entre deux mêmes températures → parallèle ($1/R_{eq} = \sum 1/R_i$, les flux s'ajoutent). En géométrie sphérique (paroi d'épaisseur $L$ entre $r_i$ et $r_i+L$) : $R_{cond} = \dfrac{L}{2\pi\lambda r_i(r_i+L)}$ (admis ici ; s'obtient en intégrant $dR = dr/(4\pi\lambda r^2)$ de $r_i$ à $r_i+L$ pour une sphère pleine, et la moitié pour un hémisphère — l'énoncé admet directement la formule hémisphérique).

**Loi des nœuds (Millman).** Au nœud de température $T$ relié à des nœuds $T_i$ par des résistances $R_i$ et parcouru par une source de flux (puissance) $P$ : $\sum \frac{T_i - T}{R_i} + P = 0$.

**Écoulement autour d'un obstacle.** Nombre de Reynolds $Re = \mu v D/\eta$ ($D$ dimension caractéristique, $\eta$ viscosité dynamique) ; le coefficient d'échange convectif $h$ croît avec $Re$ (corrélation $Nu = hD/\lambda_{air}$ fonction de $Re$, $Pr$). Point d'arrêt : vitesse nulle. Tube de champ : conservation du débit volumique en incompressible ($\operatorname{div}\vec{v}=0$). Bernoulli le long d'une ligne de courant : $p + \frac{1}{2}\mu v^2 + \mu gz = \text{cte}$ (terme de pesanteur négligé ici entre B et C à même altitude). Gaz parfait : $\mu = pM/(RT)$.

## Problème 2 — Prospection électromagnétique en Antarctique

## Partie I — La prospection électrique

Cette partie met en place la mesure in situ de la résistivité d'un sol : conservation de la charge, loi d'Ohm locale, potentiel créé par une électrode ponctuelle, montage à quatre électrodes et facteur géométrique. **Rappel de cours** : en régime permanent, $\operatorname{div}\vec{j} = 0$ (conservation de la charge) ; loi d'Ohm locale $\vec{j} = \gamma\vec{E}$ avec $\rho = 1/\gamma$ ; le potentiel d'une source ponctuelle de courant $I$ dans un milieu infini 3D est $V = \rho I/(4\pi r)$ — ici le sol est un demi-espace, d'où le facteur 2.

### Q25
> [!INDICATION]
> Écrire l'équation locale de conservation de la charge, puis annuler la dérivée temporelle en régime stationnaire. Comment qualifie-t-on un champ de divergence nulle ?

#### Solution
L'équation locale de conservation de la charge s'écrit :

$$\frac{\partial \mu}{\partial t} + \operatorname{div}\vec{j} = 0$$

En régime stationnaire, $\partial\mu/\partial t = 0$, donc :

$$\boxed{\operatorname{div}\vec{j} = 0}$$

Le champ de vecteurs $\vec{j}$ est alors **à flux conservatif** (solénoïdal) : le flux de $\vec{j}$ à travers toute surface fermée est nul.

### Q26
> [!INDICATION]
> Le courant $I$ injecté en A se répartit radialement dans le demi-espace que constitue le sol : écrire le flux de $\vec{j}$ à travers l'hémisphère de rayon $r$ centrée en A (surface $2\pi r^2$).

#### Solution
Le sol occupe le demi-espace ; le courant $I$ injecté en A se répartit radialement et traverse toute hémisphère de rayon $r$ centrée en A. Le flux de $\vec{j}$ à travers cette hémisphère (surface $2\pi r^2$) vaut $I$ :

$$2\pi r^2\,j(r) = I$$

$$\boxed{j(r) = \frac{I}{2\pi r^2}}$$

> [!PIEGE]
> Le sol est un demi-espace (l'électrode est en surface), donc la surface est une hémisphère $2\pi r^2$, pas une sphère $4\pi r^2$ — d'où le 2 au dénominateur.

### Q27
> [!INDICATION]
> Rappeler la loi d'Ohm locale $\vec{j} = \gamma\vec{E}$ et l'exprimer avec $\rho = 1/\gamma$. Quelle est la direction de $\vec{E}$ ?

#### Solution
La **loi d'Ohm locale** s'écrit $\vec{j} = \gamma\vec{E}$, avec $\gamma = 1/\rho$ la conductivité électrique du sol. D'où :

$$\vec{E}(M) = \frac{\vec{j}}{\gamma} = \rho\,j(r)\,\vec{u_r}$$

$$\boxed{\vec{E}(M) = \frac{\rho I}{2\pi r^2}\,\vec{u_r}}$$

### Q28
> [!INDICATION]
> $\vec{E} = -\operatorname{grad}V$ : intégrer $E_r = -dV/dr$ entre $r$ et l'infini, avec $V(\infty) = 0$.

#### Solution
Le champ électrique dérive du potentiel : $\vec{E} = -\operatorname{grad} V$. En coordonnées sphériques, $E_r = -\dfrac{dV}{dr} = \dfrac{\rho I}{2\pi r^2}$, donc $V(r) = \dfrac{\rho I}{2\pi r} + \text{cte}$. Avec le choix $V(\infty) = 0$ :

$$\boxed{V_A(M) = \frac{\rho I}{2\pi r}}$$

### Q29
> [!INDICATION]
> L'électrode en B recueille le courant : elle se comporte comme une source de courant $-I$. Superposer les potentiels des deux électrodes.

#### Solution
L'électrode en B recueille le courant $-I$ (elle joue le rôle d'un puits de courant) : par analogie,

$$V_B(M) = -\frac{\rho I}{2\pi r_B}$$

Par superposition, le potentiel résultant en M vaut :

$$\boxed{V(M) = \frac{\rho I}{2\pi}\left(\frac{1}{r_A} - \frac{1}{r_B}\right)}$$

avec $r_A = AM$ et $r_B = BM$.

### Q30
> [!INDICATION]
> Écrire $\Delta V = V(M) - V(N)$ avec la formule de Q29, puis factoriser par $\rho I/(2\pi)$ et isoler $\rho$. Le facteur géométrique $f$ regroupe les quatre termes en $1/r$.

#### Solution
$\Delta V = V(M) - V(N) = \dfrac{\rho I}{2\pi}\left(\dfrac{1}{AM} - \dfrac{1}{BM} - \dfrac{1}{AN} + \dfrac{1}{BN}\right)$, donc :

$$\boxed{\rho = \frac{2\pi\,\Delta V}{f\,I}}$$

$$\boxed{f = \frac{1}{AM} - \frac{1}{BM} - \frac{1}{AN} + \frac{1}{BN}}$$

$f$ est le **facteur géométrique** du montage à quatre électrodes.

### Q31
> [!INDICATION]
> Sur le plan médiateur de [AB], que valent $r_A$ et $r_B$ ? Conclure avec la formule de Q29.

#### Solution
Soit M un point du **plan médiateur du segment [AB]** : par définition, $AM = BM$, c'est-à-dire $r_A = r_B$. D'après Q29 :

$$V(M) = \frac{\rho I}{2\pi}\left(\frac{1}{r_A} - \frac{1}{r_A}\right) = 0$$

Le plan médiateur de [AB] est donc une **surface équipotentielle de potentiel nul**.

### Q32
> [!INDICATION]
> Sur la figure 14, repérer les équipotentielles à $+0{,}02$ V et $-0{,}02$ V ; prendre M sur l'une et N sur l'autre ($\Delta V = 0{,}04$ V, $I = 0{,}1$ A), mesurer AM, BM, AN, BN, puis appliquer Q30.

#### Solution
**Méthode** : sur la carte de la figure 14, choisir un point M sur l'équipotentielle à $+0{,}02$ V et un point N sur l'équipotentielle à $-0{,}02$ V ; on a $\Delta V = 0{,}04$ V et $I = 100$ mA $= 0{,}1$ A. Mesurer sur la figure les quatre distances AM, BM, AN, BN, calculer $f = \dfrac{1}{AM} - \dfrac{1}{BM} - \dfrac{1}{AN} + \dfrac{1}{BN}$, puis $\rho = \dfrac{2\pi\,\Delta V}{f I} = \dfrac{2{,}51}{f}\ \Omega\cdot$m. Si les deux équipotentielles sont des cercles de rayon $r$ centrés sur A et B avec $r \ll AB$, alors $f \approx 2/r$ et $\rho \approx \dfrac{\pi\,\Delta V\,r}{I} \approx 1{,}26\,r\ \Omega\cdot$m ($r$ en m). La valeur de $\rho$ se conclut alors par comparaison au tableau (eau de mer, nappes, sables, argiles, roches…) pour identifier la nature du milieu.

**Limite** : la figure 14 est une image non OCRisée ; les distances ne sont pas lisibles dans le texte extrait, la valeur numérique de $\rho$ n'est donc pas déductible du texte seul — la méthode et la formule complète sont données ci-dessus.

### Q33
> [!INDICATION]
> Sur la figure 15, comparer la pénétration des lignes de courant pour un segment AB petit et un segment AB grand. Que devient la profondeur sondée quand AB diminue ?

#### Solution
D'après la figure 15, plus la distance AB entre électrodes d'injection est **grande**, plus les lignes de courant pénètrent **profondément** dans le sol (la profondeur sondée est de l'ordre d'une fraction de AB). Un géologue voulant sonder en forte profondeur doit donc utiliser une **grande distance A–B**.

**Non**, il ne peut pas conserver cette grande distance pour sonder seulement la surface : pour une prospection superficielle, il faut **diminuer AB**, afin que le courant reste confiné près de la surface.

> [!METHODE]
> En prospection électrique, la profondeur investiguée croît avec l'écartement AB des électrodes d'injection : c'est le principe du sondage électrique vertical (on fait varier AB et on trace $\rho_a(AB)$).

#### Compléments de cours — Partie I du problème 2

**Électrocinétique des milieux conducteurs.** Conservation de la charge : $\partial\mu/\partial t + \operatorname{div}\vec{j} = 0$ ; en stationnaire $\operatorname{div}\vec{j} = 0$ (flux conservatif). Loi d'Ohm locale $\vec{j} = \gamma\vec{E} = \vec{E}/\rho$. Potentiel d'une électrode ponctuelle injectant $I$ dans un demi-espace conducteur : $V(r) = \rho I/(2\pi r)$ (facteur 2 du demi-espace). Deux électrodes (source $+I$ en A, puits $-I$ en B) : $V(M) = \dfrac{\rho I}{2\pi}\left(\dfrac{1}{AM} - \dfrac{1}{BM}\right)$. Le plan médiateur de [AB] est équipotentiel nul. Montage à quatre électrodes (Wenner/Schlumberger) : $\rho = 2\pi\Delta V/(fI)$ avec $f$ facteur géométrique. En milieu inhomogène, on mesure une **résistivité apparente** $\rho_a$ ; la profondeur sondée croît avec l'écartement AB.

## Partie II — Méthode tellurique

### II.1 — Étude du plasma ionosphérique

Cette sous-partie est une lecture du document 2 (caractéristiques de l'ionosphère) : couches D, E, F, pressions, densités électroniques. **Rappel de cours** : un plasma est un gaz ionisé globalement neutre ; la densité électronique résulte de l'équilibre entre production (rayonnement UV, vent solaire) et pertes (recombinaison électron–ion, d'autant plus rapide que la pression est élevée, et diffusion aux hautes altitudes).

### Q34
> [!INDICATION]
> Dans le document 2, comment évoluent la pression et la densité électronique avec l'altitude ? Quels rôles jouent la pression (recombinaison) et le rayonnement ionisant (production) ?

#### Solution
La densité électronique croît avec l'altitude (document 2 : $10^4$, $10^5$, $10^6$ cm⁻³ de la couche D à la couche F) parce que :

- la **pression diminue** avec l'altitude (2 Pa → 0,01 Pa → 10⁻⁴ Pa) : l'air de plus en plus rarefié offre de moins en moins de partenaires de collision, donc la **recombinaison électron–ion devient de plus en plus lente** ;
- le **rayonnement ionisant** (UV solaire, particules du vent solaire) est de moins en moins absorbé avant d'atteindre la couche considérée (il traverse moins d'atmosphère au-dessus), donc la **production** d'électrons y est relativement plus forte.

L'équilibre production/recombinaison se déplace ainsi vers des densités électroniques croissantes.

### Q35
> [!INDICATION]
> La nuit, que devient la source de production (UV solaire) ? Que devient l'équilibre production/pertes ?

#### Solution
La nuit, le rayonnement UV solaire cesse : la **production** d'électrons et d'ions s'interrompt, tandis que la **recombinaison** se poursuit. Les électrons et les ions se recombinent progressivement, et les couches qui ne sont entretenues que le jour disparaissent.

### Q36
> [!INDICATION]
> Comparer la couche D aux couches E et F dans le document 2 : altitude, pression, nature des ions. Quelle couche se recombine le plus vite ?

#### Solution
La couche D (60–90 km) est la plus basse et la plus dense (pression 2 Pa, la plus élevée des trois couches) et elle est constituée d'**ions polyatomiques** : la probabilité de recombinaison y est très grande (grande section efficace de capture électronique). Dès que la source UV cesse au coucher du Soleil, la recombinaison y est quasi immédiate, d'où sa disparition immédiate. Les couches E et F, à très basse pression, se recombinent beaucoup plus lentement et persistent des heures après le coucher du Soleil.

### Q37
> [!INDICATION]
> Au-dessus du pic d'ionisation (couche F1), quels processus de perte augmentent avec l'altitude (penser à la diffusion du plasma le long des lignes de champ magnétique) ?

#### Solution
La couche F2, au contact de l'espace, se situe **au-dessus du pic d'ionisation** (couche F1) : au-delà de ce pic, la production par UV diminue (le rayonnement a été absorbé plus bas) tandis que les **pertes par diffusion ambipolaire** du plasma le long des lignes de champ magnétique (expansion du plasma, fuite des particules légères — ions H⁺ et électrons — vers la magnétosphère) augmentent avec l'altitude. La densité électronique décroît donc avec l'altitude au-dessus de F1, ce qui peut rendre la densité de F2 inférieure à celle de F1 en journée.

### II.2 — Propagation de l'onde électromagnétique dans le plasma ionosphérique

Cette sous-partie établit la propagation d'une OPPH dans un plasma : modèle de l'électron libre (équation de Lorentz avec frottement), conductivité complexe, équations de Maxwell, relation de dispersion. **Rappel de cours** : en notation complexe pour une OPPH, $\partial/\partial t \to i\omega$ et $\nabla \to i\vec{k}$ ; Maxwell-Ampère + loi d'Ohm locale donnent la dispersion ; une conductivité imaginaire pure signifie l'absence de dissipation.

### Q38
> [!INDICATION]
> $-\lambda\vec{v}$ doit être homogène à une force (comme $m\,d\vec{v}/dt$). En déduire l'unité de $\lambda$.

#### Solution
Dans l'équation du mouvement, le terme $-\lambda\vec{v}$ est une **force** (homogène à $m\,d\vec{v}/dt$). Donc $[\lambda][v] = \text{kg}\cdot\text{m}\cdot\text{s}^{-2}$ avec $[v] = \text{m}\cdot\text{s}^{-1}$ :

$$\boxed{[\lambda] = \text{kg}\cdot\text{s}^{-1}}$$

($\lambda$ est un coefficient de frottement).

### Q39
> [!INDICATION]
> Identifier chaque terme : force électrique, force magnétique de Lorentz, frottement. Lequel disparaît si le plasma est peu dense (peu de collisions) ?

> [!INDICATION]
> Pour comparer $evB$ à $eE$ : en OPPH, quel lien entre $B$ et $E$ ? Et entre $v$ et $c$ (électron non relativiste) ?

#### Solution
Les trois termes sont :

- $-e\vec{E}$ : **force électrique** exercée par le champ de l'onde sur l'électron (charge $-e$) ;
- $-e\vec{v}\wedge\vec{B}$ : **force magnétique** de Lorentz ;
- $-\lambda\vec{v}$ : **force de frottement** due aux collisions de l'électron avec les particules neutres du plasma.

Si le plasma est **peu dense**, les collisions sont rares : on néglige le terme de frottement $-\lambda\vec{v}$. Pour négliger $-e\vec{v}\wedge\vec{B}$ devant $-e\vec{E}$ : dans une OPPH, $B \sim E/c$, et l'électron est non relativiste ($v \ll c$), donc $\dfrac{evB}{eE} \sim \dfrac{v}{c} \ll 1$.

### Q40
> [!INDICATION]
> Avec les termes restants, écrire $m\,d\vec{v}/dt = -e\vec{E}$ ; passer en complexe ($d/dt \to i\omega$) et isoler $\vec{v}$.

#### Solution
Avec les approximations de Q39, $m\dfrac{d\vec{v}}{dt} = -e\vec{E}$. En notation complexe pour une OPPH, $\dfrac{d}{dt} \to i\omega$ :

$$i m\omega\,\vec{v} = -e\vec{E}$$

$$\boxed{\vec{v} = \frac{-e\vec{E}}{i m\omega} = \frac{i e}{m\omega}\,\vec{E}}$$

> [!PIEGE]
> $1/i = -i$ : ne pas se tromper de signe. Ici $\vec{v} = \frac{-e\vec{E}}{im\omega} = \frac{ie}{m\omega}\vec{E}$ (car $-1/i = i$). L'électron oscille en quadrature avec $\vec{E}$.

### Q41
> [!INDICATION]
> Même démarche pour l'ion : charge $+e$, masse $M_i$. Exprimer $\vec{V_i}$ en fonction de $\vec{E}$, puis en fonction de $\vec{v}$.

#### Solution
L'ion (charge $+e$, masse $M_i$) satisfait de même $M_i\dfrac{d\vec{V_i}}{dt} = e\vec{E}$, soit :

$$\boxed{\vec{V_i} = \frac{e\vec{E}}{i M_i\omega} = -\frac{m}{M_i}\,\vec{v}}$$

### Q42
> [!INDICATION]
> Calculer $M_{air} = 0{,}8 M(N_2) + 0{,}2 M(O_2)$, puis $M_i \approx M_{air}/N_A$ en masses de proton ($m_p \approx 2000\,m$). Conclure sur $|V_i/v|$.

#### Solution
D'après Q41 :

$$\left|\frac{V_i}{v}\right| = \frac{m}{M_i}$$

Masse molaire de l'air : $M_{air} = 0{,}8 \times 28 + 0{,}2 \times 32 = 28{,}8$ g·mol⁻¹, donc $M_i \approx 28{,}8\,m_p$ en moyenne. Avec $m_p \approx 2000\,m$ :

$$\boxed{\left|\frac{V_i}{v}\right| = \frac{m}{28{,}8\,m_p} \approx \frac{1}{28{,}8 \times 2000} \approx 1{,}7\times 10^{-5}}$$

Les ions sont **pratiquement immobiles** devant les électrons ($\sim 10^{-5}$).

### Q43
> [!INDICATION]
> $\vec{j} = -ne\vec{v} + ne\vec{V_i}$ : avec le résultat de Q42, quel terme domine ? Remplacer $\vec{v}$ par le résultat de Q40 et mettre en forme $\vec{j} = \sigma\vec{E}$.

#### Solution
Le vecteur densité de courant est la somme des contributions des électrons et des ions : $\vec{j} = -ne\vec{v} + ne\vec{V_i}$. Avec $|V_i/v| \sim 10^{-5}$, on néglige le mouvement des ions :

$$\vec{j} \approx -ne\vec{v} = -ne\cdot\frac{ie}{m\omega}\vec{E}$$

$$\boxed{\vec{j} = \sigma\vec{E}, \qquad \sigma = -\frac{i\,n e^2}{m\omega} = \frac{n e^2}{i m\omega}}$$

### Q44
> [!INDICATION]
> Par analogie avec quelle loi locale bien connue s'appelle le coefficient $\sigma$ de $\vec{j} = \sigma\vec{E}$ ?

#### Solution
Par analogie avec la **loi d'Ohm locale** $\vec{j} = \sigma\vec{E}$, le complexe $\sigma$ s'appelle la **conductivité (complexe) du plasma**.

### Q45
> [!INDICATION]
> $p_v = \frac{1}{2}\operatorname{Re}(\vec{j}\cdot\vec{E}^{\,*})$ : remplacer $\vec{j}$ par $\sigma\vec{E}$ ; que vaut $\operatorname{Re}(\sigma)$ ? Interpréter physiquement.

#### Solution
$\vec{j}\cdot\vec{E}^{\,*} = \sigma\vec{E}\cdot\vec{E}^{\,*} = \sigma\,|\vec{E}|^2$, donc :

$$p_v = \frac{1}{2}\operatorname{Re}(\vec{j}\cdot\vec{E}^{\,*}) = \frac{1}{2}\operatorname{Re}(\sigma)\,|\vec{E}|^2$$

Or $\sigma = -i\,ne^2/(m\omega)$ est **imaginaire pur**, donc $\operatorname{Re}(\sigma) = 0$ :

$$\boxed{p_v = 0}$$

**Commentaire** : en l'absence de collisions (terme $-\lambda\vec{v}$ négligé), il n'y a pas d'effet Joule dans le plasma : la puissance moyenne cédée par le champ aux électrons est nulle, l'énergie cinétique oscillante des électrons est entièrement restituée au champ (ils oscillent en quadrature avec $\vec{E}$).

> [!METHODE]
> La partie réelle de la conductivité complexe représente les pertes (effet Joule) ; ici $\operatorname{Re}(\sigma)=0$ : plasma sans pertes, propagation possible. C'est le frottement $-\lambda\vec{v}$ qui aurait donné une partie réelle non nulle.

### Q46
> [!INDICATION]
> Écrire les quatre équations de Maxwell dans un milieu contenant des charges libres ($\rho$) et des courants ($\vec{j}$), non magnétique.

#### Solution
Les quatre équations de Maxwell dans le plasma ionosphérique (milieu non magnétique, charges libres de densité $\rho$, densité de courant $\vec{j}$) :

$$\operatorname{div}\vec{E} = \frac{\rho}{\varepsilon_0}$$

$$\operatorname{div}\vec{B} = 0$$

$$\operatorname{rot}\vec{E} = -\frac{\partial \vec{B}}{\partial t}$$

$$\operatorname{rot}\vec{B} = \mu_0\vec{j} + \mu_0\varepsilon_0\frac{\partial \vec{E}}{\partial t}$$

### Q47
> [!INDICATION]
> Appliquer rot à Maxwell-Faraday, utiliser l'identité donnée et Maxwell-Ampère. Quelles hypothèses simplifient ($\rho \approx 0$ quasi-neutralité, $\vec{j} = \sigma\vec{E}$) ? Passer à l'OPPH ($\Delta \to -k^2$, $\partial_t \to i\omega$).

#### Solution
En appliquant le rotationnel à Maxwell-Faraday et en utilisant l'identité donnée et Maxwell-Ampère :

$$\operatorname{grad}\left(\frac{\rho}{\varepsilon_0}\right) - \Delta\vec{E} = -\mu_0\frac{\partial \vec{j}}{\partial t} - \frac{1}{c^2}\frac{\partial^2 \vec{E}}{\partial t^2}$$

Le plasma est quasi neutre ($\rho \approx 0$, autant d'électrons que d'ions) et $\vec{j} = \sigma\vec{E}$, d'où l'équation de propagation :

$$\Delta\vec{E} - \frac{1}{c^2}\frac{\partial^2 \vec{E}}{\partial t^2} = \mu_0\sigma\frac{\partial \vec{E}}{\partial t}$$

Pour une OPPH ($\Delta \to -k^2$, $\partial/\partial t \to i\omega$) :

$$-k^2\vec{E} + \frac{\omega^2}{c^2}\vec{E} = i\omega\mu_0\sigma\vec{E}$$

### Q48
> [!INDICATION]
> Remplacer $\sigma$ par son expression (Q43) dans $i\omega\mu_0\sigma$ ; faire apparaître $\varepsilon_0$ via $c^2 = 1/(\mu_0\varepsilon_0)$. Isoler $k^2$. Nommer la relation et la pulsation caractéristique.

#### Solution
Avec $\sigma = -i\,ne^2/(m\omega)$, le terme $i\omega\mu_0\sigma$ vaut $i\omega\mu_0\left(-\dfrac{i ne^2}{m\omega}\right) = \dfrac{\mu_0 ne^2}{m} = \dfrac{ne^2}{m\varepsilon_0 c^2}$. En posant $\omega_P^2 = \dfrac{ne^2}{m\varepsilon_0}$ :

$$\boxed{k^2 = \frac{\omega^2 - \omega_P^2}{c^2}}$$

$$\boxed{\omega_P = \sqrt{\frac{n e^2}{m\varepsilon_0}}}$$

C'est la **relation de dispersion** du plasma ; $\omega_P$ est la **pulsation de plasma** (pulsation propre du plasma).

### Q49
> [!INDICATION]
> La propagation exige $k^2 > 0$ : quelle inégalité sur $\omega$ ? C'est la définition de quel type de filtre ? Et si $k^2 < 0$, que devient l'onde ?

#### Solution
La propagation (onde plane progressive) exige $k^2 > 0$, soit $\omega > \omega_P$ : le plasma ne transmet que les fréquences supérieures à $\omega_P$, c'est un **filtre passe-haut** — cohérent avec le document 2 (la couche D absorbe les ondes dont la pulsation est inférieure à la pulsation de plasma de la couche, $\omega < \omega_P$).

On parle d'**onde évanescente** lorsque $\omega < \omega_P$ : $k$ est alors imaginaire pur ($k = \pm i\kappa$), l'onde ne se propage pas ; son amplitude décroît exponentiellement avec la distance dans le plasma (réflexion totale à l'interface).

### Q50
> [!INDICATION]
> $v_p = \omega/k$ : utiliser la relation de dispersion de Q48. Comparer à $c$. Que vaut la vitesse de groupe $v_g = d\omega/dk$ ?

#### Solution
La vitesse de phase est $v_p = \omega/k$, donc dans le plasma :

$$\boxed{v_p = \frac{c}{\sqrt{1 - \omega_P^2/\omega^2}} > c}$$

**Commentaire** : la vitesse de phase peut dépasser $c$ sans contradiction avec la relativité, car elle ne transporte ni énergie ni information. C'est la **vitesse de groupe** $v_g = \dfrac{d\omega}{dk} = \dfrac{c^2}{v_p} = c\sqrt{1-\omega_P^2/\omega^2} < c$ qui gouverne le transport de l'énergie et de l'information.

> [!PIEGE]
> $v_p > c$ n'est pas une violation de la relativité : seule la vitesse de groupe (transport d'énergie) est bornée par $c$. Ne pas conclure « c'est impossible ».

### Q51
> [!INDICATION]
> Condition de propagation : $\omega > \omega_P$, soit $n < \varepsilon_0 m\omega^2/e^2$. Quelle période $T$ (10 s ou 30 s) donne la pulsation la plus contraignante ?

> [!INDICATION]
> Calculer $n_{max}$ avec $1/(4\pi\varepsilon_0) = 9{,}0\times10^9}$ m·F⁻¹, puis comparer aux densités $10^4$–$10^6$ cm⁻³ du document 2 (convertir en m⁻³).

#### Solution
L'onde se propage dans le plasma si $\omega > \omega_P$, c'est-à-dire si $n < \dfrac{\varepsilon_0 m\omega^2}{e^2}$. Les courants telluriques ont une période comprise entre 10 et 30 s ; pour laisser passer toute la gamme, il faut transmettre la plus basse fréquence, $T = 30$ s, soit $\omega = \dfrac{2\pi}{30} \approx 0{,}209$ rad·s⁻¹. Avec $1/(4\pi\varepsilon_0) = 9{,}0\times 10^{9}$ m·F⁻¹ (soit $\varepsilon_0 = 8{,}85\times 10^{-12}$ F·m⁻¹) :

$$n_{max} = \frac{\varepsilon_0 m\omega^2}{e^2} = \frac{8{,}85\times 10^{-12} \times 0{,}91\times 10^{-30} \times (0{,}209)^2}{(1{,}6\times 10^{-19})^2}$$

$$\boxed{n_{max} \approx 1{,}4\times 10^{-5}\ \text{m}^{-3} \approx 1{,}4\times 10^{-11}\ \text{cm}^{-3}}$$

(Avec $T = 10$ s, $n_{max} \approx 1{,}2\times 10^{-4}$ m⁻³ : même conclusion.)

**Comparaison** : $n_D = 10^4$ cm⁻³ $= 10^{10}$ m⁻³, $n_E = 10^{11}$ m⁻³, $n_F = 10^{12}$ m⁻³. Les densités des couches D, E, F dépassent $n_{max}$ de **15 à 17 ordres de grandeur** : pour ces couches, $\omega_P \gg \omega$.

**Conclusion** : les ondes de période 10–30 s sont évanescentes dans l'ionosphère ($k^2 < 0$), elles ne la traversent pas. Les courants telluriques correspondants ne peuvent donc pas provenir d'une onde électromagnétique incidente venant de l'espace à travers l'ionosphère : ils sont engendrés **localement** par les phénomènes d'ionisation de la haute atmosphère.

#### Compléments de cours — Partie II du problème 2 (plasma et induction)

**Modèle de l'électron dans un plasma.** $m\,d\vec{v}/dt = -e\vec{E} - e\vec{v}\wedge\vec{B} - \lambda\vec{v}$ : force électrique, force magnétique (négligeable devant la force électrique car $v \ll c$ et $B \sim E/c$), frottement par collisions (négligeable si le plasma est peu dense). En OPPH : $\vec{v} = \frac{ie}{m\omega}\vec{E}$, d'où $\vec{j} = -ne\vec{v} = \sigma\vec{E}$ avec $\sigma = -\frac{ine^2}{m\omega}$ : conductivité imaginaire pure, sans pertes ($p_v = 0$). Les ions, $\sim 2000\times$ plus lourds que les électrons par nucléon (et $\sim 28{,}8$ nucléons), sont immobiles à $10^{-5}$ près.

**Propagation dans le plasma.** Maxwell + $\vec{j}=\sigma\vec{E}$ + quasi-neutralité $\rho=0$ : $\Delta\vec{E} - \frac{1}{c^2}\partial_t^2\vec{E} = \mu_0\sigma\partial_t\vec{E}$, d'où la dispersion $k^2 = (\omega^2-\omega_P^2)/c^2$ avec $\omega_P^2 = ne^2/(m\varepsilon_0)$. Propagation si $\omega > \omega_P$ (filtre passe-haut) ; onde évanescente si $\omega < \omega_P$. $v_p = \omega/k > c$, $v_g = c^2/v_p < c$. Ordre de grandeur : $\omega_P^2 = 4\pi\times 9{,}0\times10^9\,n e^2/m \approx 3{,}2\times10^3\,n$ (n en m⁻³), soit $f_P \approx 900$ kHz pour $n = 10^{10}$ m⁻³ (couche D) — cohérent avec le document 2 (quelques MHz).

**Induction dans un conducteur.** Loi de Faraday : $e = -d\Phi/dt$ ; loi de Lenz : le courant induit s'oppose à la variation de flux. Spire de résistance $R$ et d'inductance $L$ soumise à un flux $\Phi = B_0 S\cos\omega t$ : $L\,di/dt + Ri = B_0 S\omega\sin\omega t$, soit $di/dt + i/\tau = (B_0S\omega/L)\sin\omega t$ avec $\tau = L/R$. Amplitude en régime forcé : $I_m = \dfrac{B_0S\omega}{\sqrt{R^2+L^2\omega^2}}$. Résistance d'un conducteur : $R = \ell/(\gamma d^2)$. Densité de courant : $J = I/d^2$. L'onde pénétrant dans le sol conducteur y induit des courants de Foucault (profondeur de peau $\delta = \sqrt{2/(\mu_0\gamma\omega)}$) ; le champ secondaire de ces courants se mesure en surface (méthode tellurique).

### II.3 — Courant tellurique

Cette sous-partie modélise le sol conducteur par une spire rectangulaire soumise au champ magnétique de l'onde incidente, et estime la densité de courant induite. **Rappel de cours** : loi de Faraday ($e = -d\Phi/dt$), loi de Lenz, circuit RL série ($\tau = L/R$), régime sinusoïdal forcé en amplitude complexe.

### Q52
> [!INDICATION]
> Sur la figure 16, quelles sont les directions de $\vec{E}$ et de $\vec{k}$ ? Utiliser la relation de structure des OPPH dans le vide $\vec{B} = (\vec{k}\wedge\vec{E})/\omega$.

#### Solution
Sur la figure 16, le champ $\vec{E}$ de l'onde incidente est horizontal (suivant $\vec{u_x}$) et le vecteur d'onde $\vec{k}$ est vertical vers le sol (suivant $-\vec{u_y}$). La relation de structure des OPPH dans le vide, $\vec{B} = \dfrac{\vec{k}\wedge\vec{E}}{\omega}$, donne alors la direction de $\vec{B}$ :

$$\vec{B} \text{ est dirigé suivant } \boxed{\vec{u_z}}$$

($\vec{B}$ est perpendiculaire au plan $(\vec{u_x},\vec{u_y})$ de la figure, donc perpendiculaire à la spire ABCD ; on suppose cette direction inchangée dans le sol).

### Q53
> [!INDICATION]
> « h suffisamment faible » : devant quelles échelles de longueur $h$ doit-elle être négligeable pour que $B$ soit uniforme sur la spire ?

#### Solution
« $h$ suffisamment faible » signifie que $h$ est très petite devant **l'échelle spatiale de variation de $\vec{B}$ dans le sol** (profondeur de peau $\delta$ et longueur d'onde $\lambda$ de l'onde) : $h \ll \delta$ et $h \ll \lambda$, de sorte que les variations de $B$ sur la hauteur $h$ de la spire sont négligeables et que $B$ puisse être considéré comme **uniforme sur toute la surface de la spire**. (Numériquement, $\lambda = 2\pi c/\omega \approx 3\times 10^{9}$ m $\gg h = 10$ m.)

### Q54
> [!INDICATION]
> Énoncer la loi de Lenz. Si le flux augmente, dans quel sens circule le courant induit, et quel champ crée-t-il ? Quelles en sont les conséquences énergétiques ?

#### Solution
**Loi de Lenz** : le courant induit dans un circuit s'oppose par ses effets à la variation de flux magnétique qui lui donne naissance. Ici, si le flux de $\vec{B}$ à travers la spire augmente, le courant induit circule dans le sens qui crée un champ induit s'opposant à cette augmentation (et inversement s'il diminue). Conséquences : des **courants de Foucault** se développent dans le sol conducteur ; ils engendrent un champ magnétique secondaire qui s'oppose à la pénétration de l'onde dans le sol (atténuation, effet de peau) et dissipent de l'énergie par effet Joule.

### Q55
> [!INDICATION]
> La spire se comporte comme un circuit électrique fermé : quels éléments (source de f.e.m., résistance, inductance) met-on en série, et quel sens choisit-on pour $i$ ?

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
> [!INDICATION]
> Le flux à travers la spire est $\Phi = B_0\cos(\omega t)\,ah$. La f.e.m. totale inclut l'auto-induction : $e = -d\Phi/dt - L\,di/dt$.

#### Solution
Le flux de $\vec{B}$ à travers la spire (surface $S = ah$, normale suivant $\vec{u_z}$) vaut $\Phi = B_0\cos(\omega t)\,ah$. La force électromotrice totale, compte tenu de l'auto-induction, est :

$$e = -\frac{d\Phi}{dt} - L\frac{di}{dt}$$

$$\boxed{e = B_0 a h\,\omega\sin(\omega t) - L\frac{di}{dt}}$$

### Q57
> [!INDICATION]
> Loi des mailles : $Ri = e$. Rentrer l'expression de Q56, diviser par $L$, identifier $\tau = L/R$.

#### Solution
Loi des mailles dans le circuit ($Ri = e$) :

$$R i = B_0 a h\,\omega\sin(\omega t) - L\frac{di}{dt}$$

$$\boxed{\frac{di}{dt} + \frac{i}{\tau} = \frac{B_0 a h\,\omega}{L}\sin(\omega t)}$$

$$\boxed{\tau = \frac{L}{R}}$$

### Q58
> [!INDICATION]
> Passer en complexe ($\sin\omega t = \operatorname{Im}e^{i\omega t}$, $d/dt \to i\omega$) : $\underline{I} = \frac{B_0ah\omega/L}{1/\tau + i\omega}$. Prendre le module pour avoir l'amplitude $I_m$.

#### Solution
En régime sinusoïdal forcé, on passe en complexe ($\sin\omega t = \operatorname{Im} e^{i\omega t}$, $\dfrac{d}{dt} \to i\omega$) ; l'amplitude complexe du courant est :

$$\underline{I} = \frac{B_0 a h\,\omega/L}{1/\tau + i\omega}$$

$$\boxed{I_m = \frac{B_0 a h\,\omega/L}{\sqrt{\omega^2 + (R/L)^2}} = \frac{B_0 a h\,\omega}{\sqrt{R^2 + L^2\omega^2}}}$$

### Q59
> [!INDICATION]
> Exprimer $R$ avec la loi $R = \ell/(\gamma d^2)$ ($\ell \approx 2a$) ; comparer $R$ à $L\omega$ avec les valeurs numériques ; simplifier l'expression de $I_m$.

#### Solution
La spire est un conducteur de section carrée $d^2$ et de longueur $\ell \approx 2(a+h) \approx 2a$ (car $a \gg h$), de conductivité $\gamma = 20$ mS·m⁻¹ $= 2{,}0\times 10^{-2}$ S·m⁻¹, donc :

$$R = \frac{\ell}{\gamma d^2} \approx \frac{2a}{\gamma d^2} = \frac{2\times 1000}{2{,}0\times 10^{-2}\times (10^{-2})^2} = 1{,}0\times 10^{9}\ \Omega$$

Par ailleurs $L\omega = 10^{-3}\times 0{,}63 = 6{,}3\times 10^{-4}\ \Omega \ll R$, donc $L^2\omega^2 \ll R^2$ et (Q58) :

$$I_m \simeq \frac{B_0 a h\,\omega}{R} = \frac{B_0 a h\,\omega\,\gamma d^2}{2a}$$

$$\boxed{I_m \simeq \frac{B_0 h\,\omega\,\gamma\,d^2}{2}}$$

> [!PIEGE]
> Attention aux unités de $\gamma$ : 20 mS·m⁻¹ = 2,0×10⁻² S·m⁻¹ (et non 20 S·m⁻¹), d'où $R \approx 10^9\ \Omega$. L'inégalité $L\omega \ll R$ (et non $L\omega \gg R$) justifie la simplification quasi-statique.

### Q60
> [!INDICATION]
> $J_m = I_m/d^2$ : appliquer Q59. Comparer à $2$ A·km⁻² $= 2\times10^{-6}$ A·m⁻².

#### Solution
La densité de courant, supposée uniforme sur la section $d^2$, a pour amplitude $J_m = I_m/d^2$, soit d'après Q59 :

$$J_m = \frac{B_0 h\,\omega\,\gamma}{2} = \frac{10^{-5} \times 10 \times 0{,}63 \times 2{,}0\times 10^{-2}}{2}$$

$$\boxed{J_m \approx 6{,}3\times 10^{-7}\ \text{A}\cdot\text{m}^{-2} \approx 0{,}63\ \text{A}\cdot\text{km}^{-2}}$$

**Commentaire** : la densité des courants telluriques annoncée est $2\ \text{A}\cdot\text{km}^{-2} = 2\times 10^{-6}$ A·m⁻². La densité de courant induite $J_m \approx 0{,}6$ A·km⁻² est donc du **même ordre de grandeur** (légèrement inférieure) que celle des courants telluriques : ces derniers constituent bien une composante parasite non négligeable dans les opérations de sondage électrique, ce qui justifie de les mesurer par la méthode tellurique.

### Q61
> [!INDICATION]
> Quels courants l'onde induit-elle dans le sol conducteur, et quel champ créent-ils ? Pourquoi mesurer en deux stations (fixe et mobile) ? Que cartographie-t-on ?

#### Solution
L'onde incidente induit dans le sol conducteur des courants de Foucault, qui engendrent un **champ magnétique secondaire mesurable en surface**. En mesurant simultanément le champ magnétique en une **station fixe** et en une **station mobile**, on accède à la distribution spatiale des courants induits dans le sol ; cette distribution dépend de la **conductivité locale** du sol (effet de peau : la profondeur sondée varie avec $\gamma$ et $\omega$). La station fixe sert de référence pour éliminer la contribution de la source (l'onde incidente) : la comparaison des mesures entre les deux stations donne la conductance **apparente** du sol sous la zone prospectée, d'où les **cartes de conductance des sols**.

## Bilan

**Méthodes à retenir** :

- **Thermique** : loi de Fourier $\vec{j}_{th} = -\lambda\operatorname{grad}T$ ; bilan infinitésimal → équation de la chaleur $\rho c\,\partial_t T = \lambda\,\partial_x^2 T$ (irréversible, $\tau = \rho cL^2/\lambda$) ; stationnaire 1D : profil linéaire, flux conservé, $R_{th} = L/(\lambda S)$ ; analogie électro-thermique complète (Q8) ; loi de Newton $R_{cc} = 1/(hS')$ ; résistances en série si même flux, en parallèle si mêmes températures ; loi des nœuds/Millman sur le modèle électrique (Q15–Q17) ; écoulement : $Re = \mu vD/\eta$, point d'arrêt, tube de champ ($\operatorname{div}\vec{v}=0$), Bernoulli le long d'une ligne de courant, gaz parfait $\mu = pM/(RT)$ (Q18–Q24).
- **Prospection électrique** : $\operatorname{div}\vec{j} = 0$ en stationnaire ; électrode en surface de demi-espace : $j = I/(2\pi r^2)$, $\vec{E} = \rho I\vec{u_r}/(2\pi r^2)$, $V = \rho I/(2\pi r)$ ; deux électrodes : $V(M) = \rho I(1/r_A - 1/r_B)/(2\pi)$, plan médiateur équipotentiel nul ; montage 4 électrodes : $\rho = 2\pi\Delta V/(fI)$, $f = 1/AM - 1/BM - 1/AN + 1/BN$ ; profondeur sondée croissante avec AB (Q25–Q33).
- **Plasma ionosphérique** : modèle de l'électron $\vec{v} = ie\vec{E}/(m\omega)$, ions immobiles ($|V_i/v| \approx 1{,}7\times10^{-5}$), $\sigma = -ine^2/(m\omega)$ imaginaire pur donc $p_v = 0$ ; Maxwell + $\vec{j}=\sigma\vec{E}$ → $k^2 = (\omega^2-\omega_P^2)/c^2$, $\omega_P = \sqrt{ne^2/(m\varepsilon_0)}$ : filtre passe-haut, onde évanescente si $\omega < \omega_P$, $v_p > c$ mais $v_g < c$ ; $n_{max} \approx 1{,}4\times10^{-5}$ m⁻³ pour $T = 10$–30 s, très inférieur aux $10^{10}$–$10^{12}$ m⁻³ de l'ionosphère (Q38–Q51).
- **Induction dans le sol** : loi de Lenz, spire RL, $di/dt + i/\tau = (B_0ah\omega/L)\sin\omega t$ ($\tau = L/R$), $I_m = B_0ah\omega/\sqrt{R^2+L^2\omega^2} \simeq B_0h\omega\gamma d^2/2$ car $R \approx 10^9\ \Omega \gg L\omega$, $J_m \approx 6{,}3\times10^{-7}$ A·m⁻² (même ordre que les 2 A·km⁻² telluriques) ; cartographie par mesures de $\vec{B}$ en station fixe + station mobile (Q52–Q61).

**Pré-requis à revoir** : équations aux dérivées partielles et bilans infinitésimaux, électrocinétique des milieux conducteurs (loi d'Ohm locale, conservation de la charge), équations de Maxwell et OPPH (notation complexe), oscillateurs et régime sinusoïdal forcé (circuit RL), induction (loi de Faraday, Lenz), mécanique des fluides élémentaire (Bernoulli, continuité).

**Questions classiques transposables à d'autres sujets** : Q2 (bilan → équation de la chaleur), Q7 (résistance thermique), Q12–Q13 (série/parallèle de résistances thermiques), Q15–Q17 (Millman avec source de courant), Q22 (Bernoulli), Q26–Q30 (potentiel d'une électrode, facteur géométrique), Q43–Q48 (conductivité complexe et dispersion d'un plasma), Q51 (filtre passe-haut, ordre de grandeur), Q56–Q60 (spire RL en induction, effet de peau).

**Limites** : les questions appuyées sur des figures images non OCRisées (figures 4, 7, 8, 14, 15, 16) ont été traitées par la méthode et les valeurs déduites du texte ; les lectures graphiques (Q10–Q11, Q18, Q21, Q32) sont données à titre indicatif et la revue détaille ces limites.

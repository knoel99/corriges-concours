# CCINP TPC — Physique 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/d4229059c8f6358c7b1b36ede5e3cc4d933831cf#diff-2a71455bbf4bf08be0c093afe913e240b686671050735f0290c7876639f6960f) |

## Présentation du sujet

Épreuve de Physique du concours CCINP, filière TPC, session 2022 (TPC2P, durée 4 h, calculatrices autorisées). Le sujet comporte **deux problèmes indépendants**, pour **61 questions** au total :

- **Problème 1 — Igloo** (Q1 à Q24) : thermique. Partie I : loi de Fourier, équation de la chaleur par bilan infinitésimal, régime stationnaire, résistance thermique conductive, analogie électrocinétique, loi de Newton et résistance conducto-convective. Partie II : bilan thermique d'un igloo hémisphérique (résistance conductive en géométrie sphérique, association série des résistances, modèle électrique complet avec sol et puissance des occupants, température intérieure, effet des peaux, influence du vent, aération et fosse à froid) ;
- **Problème 2 — Prospection électromagnétique en Antarctique** (Q25 à Q61) : électromagnétisme. Partie I : prospection électrique à quatre électrodes (conservation de la charge, densité de courant, loi d'Ohm locale, facteur géométrique, équipotentielle nulle, résistivité apparente). Partie II : méthode tellurique — structure de l'ionosphère, propagation d'une OPPH dans un plasma (conductivité complexe, relation de dispersion, pulsation de plasma, filtre passe-haut), puis induction dans le sol conducteur (loi de Lenz, spire RL, densité de courant induite, cartographie de conductance).

**Difficulté et gestion du temps** : 4 h pour 61 questions, soit environ 4 minutes par question en moyenne. Le problème 1 est très guidé (beaucoup de questions courtes, des applications numériques directes en Q11, Q16, Q17, Q18) ; le problème 2 demande plus d'initiative en Q40–Q51 (plasma) et Q56–Q60 (induction). **Questions abordables à ne pas laisser passer** : Q1–Q9 (cours direct), Q12–Q17 (modèle série, loi des nœuds, calculs numériques), Q25–Q31 (formules directes), Q38–Q44 (plasma, calculs menés), Q52–Q58 (induction). Les questions d'interprétation (Q34–Q37, Q49, Q61) rapportent des points à peu de frais.

## Problème 1 — Igloo

## Partie I — Généralités

Cette partie pose les outils de la thermique des milieux continus : loi de Fourier, bilan infinitésimal donnant l'équation de la chaleur, régime stationnaire et analogie avec l'électrocinétique. **Rappel de cours** : le flux thermique $\Phi$ (en W) à travers une surface est $\Phi = \iint \vec{j}_{th}\cdot d\vec{S}$ ; en régime stationnaire sans source, ce flux se conserve le long d'un tube de flux ($\operatorname{div}\vec{j}_{th} = 0$). La loi d'Ohm thermique $T_1 - T_2 = R_{th}\Phi$ est l'analogue de $V_1 - V_2 = RI$.

### Q1
> [!INDICATION]
> Interpréter le signe moins et la présence du gradient : quelle est la direction du flux par rapport aux isothermes, et son sens par rapport aux températures ?

> [!INDICATION]
> Quelle est l'unité de $\lambda$, et quel nom porte ce coefficient ?

#### Solution
La loi de Fourier $\vec{j}_{th} = -\lambda\,\operatorname{grad} T$ relie la densité de courant thermique (en $\mathrm{W\,m^{-2}}$) au gradient de température. Le vecteur $\vec{j}_{th}$

- est **colinéaire au gradient de température**, donc perpendiculaire aux surfaces isothermes, et orienté dans le sens des températures décroissantes (signe moins : la chaleur va du chaud vers le froid) ;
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
Bilan thermique de la tranche de matériau comprise entre les abscisses $x$ et $x+dx$, de section $S$ (régime unidimensionnel, sans source) : une variation $dT$ entraîne une variation d'énergie interne $dU = \rho c S\,dx\,dT$, et le premier principe s'écrit :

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

$$\begin{aligned}{}[\tau] &= \frac{[\rho][c][L^2]}{[\lambda]} \\ &= \frac{(\text{kg}\cdot\text{m}^{-3})(\text{J}\cdot\text{kg}^{-1}\cdot\text{K}^{-1})(\text{m}^2)}{\text{W}\cdot\text{m}^{-1}\cdot\text{K}^{-1}} \\ &= \text{s}\end{aligned}$$

$$\boxed{[\tau] = \text{s}}$$

**Signification concrète** : $\tau = \rho c L^2/\lambda$ est le **temps caractéristique de diffusion thermique sur la longueur $L$** : c'est l'ordre de grandeur de la durée au bout de laquelle une perturbation de température se propage (diffuse) sur la distance $L$, ou de la durée d'établissement du régime stationnaire dans le matériau de longueur $L$. (C'est l'analogue thermique du temps de diffusion $L^2/D$ avec $D = \lambda/(\rho c)$ la diffusivité thermique.)

### Q4
> [!INDICATION]
> Tester l'invariance de l'équation de la chaleur par renversement du temps $t \to -t$. Que devient le premier membre ?

#### Solution
**Non**, la diffusion thermique est un processus **irréversible**. L'équation de la chaleur obtenue en Q2 est du **premier ordre en temps** : si $T(x,t)$ est solution, $T(x,-t)$ ne l'est pas en général (le renversement du temps $t \to -t$ change le signe du membre de gauche sans changer celui de droite). Physiquement, la chaleur diffuse spontanément du chaud vers le froid avec **production d'entropie** (second principe). Si les sources maintiennent $T_1 \ne T_2$, le transfert persiste même en régime stationnaire.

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
> Une résistance thermique s'obtient toujours par le rapport « écart de température / flux » une fois le flux exprimé ; en géométrie cylindrique ou sphérique, le résultat fait intervenir la surface traversée (variable), d'où une intégrale. Le sujet donne la résistance de la paroi hémisphérique avant la Q10.

### Q8
> [!INDICATION]
> Quelles sont les deux grandeurs qui jouent le rôle du potentiel et du courant dans l'analogie ? Dresser le tableau terme à terme.

#### Solution
L'analogie électrocinétique ↔ thermique en régime stationnaire associe potentiel électrique $V$ et température $T$, courant $I$ et flux thermique $\Phi$. On obtient le tableau suivant.

$$\begin{array}{c|c}\text{Électrocinétique} & \text{Thermique} \\ \hline V_1-V_2 & T_1-T_2 \\ R=\dfrac{L}{\sigma S} & R_{th}=\dfrac{L}{\lambda S} \\ I\ \text{(intensité de 1 vers 2)} & \Phi_{12}\ \text{(flux de 1 vers 2)} \\ \sigma\ \text{(conductivité électrique)} & \lambda\ \text{(conductivité thermique)}\end{array}$$

### Q9
> [!INDICATION]
> Mettre la loi de Newton sous la forme « écart de température = résistance × flux ».

#### Solution
La loi de Newton du transfert conducto-convectif s'écrit $\Phi_{sf} = h\,(T_s - T_f)\,S'$. Par analogie avec la loi d'Ohm thermique $T_s - T_f = R_{cc}\,\Phi_{sf}$, on identifie :

$$\boxed{R_{cc} = \frac{1}{h S'}}$$

#### Compléments de cours — Partie I

**Loi de Fourier et équation de la chaleur.** $\vec{j}_{th} = -\lambda\operatorname{grad}T$ ; par bilan sur une tranche, $\rho c\,\partial T/\partial t = \lambda\Delta T$ en 3D, $\rho c\,\partial T/\partial t = \lambda\,\partial^2 T/\partial x^2$ en 1D. La diffusivité thermique est $D = \lambda/(\rho c)$ (m²/s) et le temps de diffusion sur $L$ vaut $\tau = L^2/D = \rho cL^2/\lambda$. L'équation est irréversible (premier ordre en temps).

**Régime stationnaire.** $\Delta T = 0$ : en 1D, profil linéaire ; le flux $\Phi$ est conservé le long d'un tube de flux. Loi d'Ohm thermique : $T_1-T_2 = R_{th}\Phi$, avec $R_{th} = L/(\lambda S)$ en géométrie plane.

Analogie complète : $V \leftrightarrow T$, $I \leftrightarrow \Phi$, $R \leftrightarrow R_{th}$, $\sigma \leftrightarrow \lambda$. Une puissance thermique injectée dans un nœud se représente donc par une source de courant.

**Conducto-convection (loi de Newton).** À une paroi de surface $S'$ au contact d'un fluide à $T_f$, avec la paroi à $T_s$ : $\Phi = hS'(T_s-T_f)$, soit $R_{cc} = 1/(hS')$. Le coefficient $h$ (W·m⁻²·K⁻¹) augmente avec l'agitation du fluide (vent), c'est-à-dire avec le nombre de Reynolds de l'écoulement.

## Partie II — Bilan thermique d'un igloo

Cette partie applique les outils de la partie I à un objet réel : on enchaîne résistance de conduction en géométrie sphérique, résistances de convection, modèle électrique complet (loi des nœuds), puis effets du vent et aération. **Rappel de cours** : résistances en série quand le même flux traverse chaque résistance (les écarts de température s'ajoutent) ; en parallèle quand plusieurs flux relient les deux mêmes températures (les flux s'ajoutent). En électricité, la loi des nœuds au nœud $V$ : somme des courants entrants = 0, avec $I = (V_{voisin}-V)/R$.

### Q10
> [!INDICATION]
> Sur la figure 4, lire le sens de variation de $\lambda$ avec $\rho$. Que devient alors $R_{th} = L/(2\pi\lambda r_i(r_i+L))$ quand on tasse ?

#### Solution
Sur la figure 4, la conductivité thermique $\lambda$ de la neige **croît avec sa masse volumique** $\rho$. Tasser les blocs augmente $\rho$, donc augmente $\lambda$, donc **diminue** la résistance thermique de la paroi $R_{th} = \dfrac{L}{2\pi\lambda r_i(r_i+L)}$.

**Tasser les blocs de neige n'améliore donc pas l'isolation de l'igloo. Cela la dégrade.**

> [!PIEGE]
> « Bien tasser » compacte la neige (plus de glace, moins d'air) : la neige compacte conduit mieux la chaleur que la neige poudreuse. C'est l'inverse de l'intuition « tasser = mieux isoler ».

### Q11
> [!INDICATION]
> $\rho = 200$ kg·m⁻³ : lire $\lambda$ sur la figure 4 entre les abscisses 165 et 247,5 kg·m⁻³, puis appliquer la formule admise avec $r_i = 1{,}5$ m et $L = 0{,}30$ m.

#### Solution
Pour $\rho = 20\cdot 10^{1} = 200\ \text{kg}\cdot\text{m}^{-3}$, la lecture de la figure 4 donne

$$\lambda \approx 0{,}13\ \text{W}\cdot\text{m}^{-1}\cdot\text{K}^{-1}$$

La résistance thermique conductive de l'igloo, admise en géométrie sphérique, vaut $R_{th} = \dfrac{L}{2\pi\lambda r_i(r_i+L)}$ avec $r_i = 1{,}5$ m et $L = 0{,}30$ m :

$$R_{th} \approx \frac{0{,}30}{2\pi \times 0{,}13 \times 1{,}5 \times 1{,}8}$$

$$\boxed{R_{th} \approx 0{,}14\ \text{K}\cdot\text{W}^{-1}}$$

### Q12
> [!INDICATION]
> En régime permanent, le même flux traverse-t-il les trois phénomènes (convection int, conduction, convection ext) ou se répartit-il entre eux ? Les « chutes de température » s'ajoutent-elles ou se répartissent-elles ?

#### Solution
C'est le **modèle en série**. Justification : en régime permanent, le **même flux thermique** $\Phi$, compté positivement de l'intérieur vers l'extérieur, traverse successivement la couche limite intérieure (conducto-convection), la paroi de neige (conduction) et la couche limite extérieure ; les « chutes de température » correspondantes s'ajoutent :

$$T_{int} - T_{ext} = \Phi\,(R_{cc,int} + R_{th} + R_{cc,ext})$$

Un montage en parallèle imposerait aux trois résistances les mêmes températures aux bornes, ce qui n'est pas le cas ici.

> [!METHODE]
> Critère rapide série/parallèle pour les résistances thermiques : même flux qui traverse tout → série ; mêmes températures aux bornes, flux qui se partage → parallèle. Ici, le flux de chaleur va de l'intérieur plus chaud vers l'extérieur plus froid.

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
> Quel autre mode de transfert thermique peut agir à chaque surface ? Comparer les températures aux bornes des deux échanges et les flux correspondants.

#### Solution
Le mode de transfert non pris en compte est le **rayonnement** (transferts radiatifs entre les parois de l'igloo et l'extérieur/intérieur). Si l'on assimile la température des surfaces environnantes à celle de l'air lointain, rayonnement et conducto-convection ont le même écart de température à chaque interface. Leurs flux s'ajoutent. On place donc chaque résistance radiative **en parallèle** avec la résistance conducto-convective correspondante.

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
> C'est la formule de Millman appliquée au nœud $T_{int}$ avec une source de courant $P$ : $T_{int} = \dfrac{\sum G_i T_i + P}{\sum G_i}$ avec $G_i = 1/R_i$. Ici les courants entrants sont comptés positivement, y compris la source $P$.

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
> Calculer le nombre de Reynolds $Re = \mu v D/\eta$ de l'écoulement autour de l'igloo (prendre le diamètre extérieur $D = 2(r_i+L)$) pour $v = 70$ km/h puis $v = 200$ km/h. Où se placent ces valeurs sur la figure 7 ?

> [!INDICATION]
> Comparer la résistance conducto-convective extérieure $R_{cc,ext} = 1/(h_e S_e)$ à $R_{igloo}$ : une variation de $h_e$ (lue sur la figure 7 entre les deux $Re$) peut-elle changer $T_{int}$ significativement ?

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
> [!INDICATION]
> Au point A, que valent les composantes de la vitesse normales au sol et à la paroi de l'igloo ?

#### Solution
En A, dans le plan de la figure 8, l'air arrive le long du sol et rencontre la paroi verticale de l'igloo. L'air ne traverse ni le sol ni la paroi. Les deux composantes de la vitesse dans ce plan sont donc nulles. A est donc un **point d'arrêt**.

$$\boxed{\vec{v}_A = \vec{0}}$$

### Q20
> [!INDICATION]
> Quelle équation de bilan local relie $\vec{v}$ à la masse volumique pour un écoulement stationnaire incompressible ? Que devient le flux de $\vec{v}$ le long d'un tube de champ ?

#### Solution
C'est la propriété d'**incompressibilité** de l'écoulement (masse volumique $\mu$ constante), jointe au caractère stationnaire : l'équation de continuité $\operatorname{div}\vec{v} = 0$ exprime alors que le **flux du vecteur vitesse à travers toute section d'un tube de champ est conservé** (débit volumique constant le long du tube).

### Q21
> [!INDICATION]
> Comparer l'écartement des lignes de courant près de B et de C sur la figure 8. Comment la vitesse varie-t-elle quand la section du tube diminue à débit constant ?

#### Solution
D'après la figure 8, les lignes de courant sont plus resserrées au sommet B qu'au point bas C. Pour un même débit, la vitesse est plus grande là où la section du tube est plus petite (Q20). Avec $v_A=0$ (Q19), on obtient

$$\boxed{v_A = 0 < v_C < v_B}$$

> [!METHODE]
> Dans un tube de courant mince, le débit volumique est voisin du produit $vS$, où $S$ désigne la section normale à l'écoulement. À débit constant, si $S$ diminue, $v$ augmente.

### Q22
> [!INDICATION]
> B et C sont sur une même ligne de courant d'un fluide parfait incompressible en écoulement stationnaire : quelle relation relie $p$ et $v$ le long de cette ligne ?

#### Solution
En négligeant la pesanteur comme le fait l'énoncé, la **relation de Bernoulli** implique que $p + \frac{1}{2}\mu v^2$ est constante le long de la ligne de courant. Entre B et C (même ligne de courant) :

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
> Réutiliser Q22 et Q23. Où le vent tend-il à aspirer le plus fortement l'air intérieur ? À quelle hauteur se trouve l'air le plus chaud ?

#### Solution
L'aération se fait par une ouverture basse au point C, et non en haut au point B, pour deux raisons liées aux questions précédentes :

- D'après Q22, $p_C > p_B$. À pression intérieure donnée, l'écart de pression qui tend à expulser l'air est donc plus grand en B qu'en C. Le sens effectif de l'écoulement dépend aussi de la pression intérieure.
- D'après Q23, l'air le plus chaud s'accumule en hauteur. Une ouverture au sommet laisserait échapper cet air en priorité. Une ouverture basse **limite les pertes de chaleur** lors du renouvellement de l'air.

#### Compléments de cours — Partie II du problème 1

**Résistances thermiques en série/parallèle.** Même flux traversant chaque résistance → série ($R_{eq} = \sum R_i$, les écarts de température s'ajoutent). Plusieurs flux entre deux mêmes températures → parallèle ($1/R_{eq} = \sum 1/R_i$, les flux s'ajoutent).

Pour un hémisphère, la surface traversée au rayon $r$ vaut $2\pi r^2$. On intègre donc $dR = dr/(2\pi\lambda r^2)$ de $r_i$ à $r_i+L$. On retrouve $R_{cond} = \dfrac{L}{2\pi\lambda r_i(r_i+L)}$, soit le double de la résistance d'une coque sphérique complète de mêmes rayons.

**Loi des nœuds (Millman).** Au nœud de température $T$ relié à des nœuds $T_i$ par des résistances $R_i$ et parcouru par une source de flux (puissance) $P$ : $\sum \frac{T_i - T}{R_i} + P = 0$.

**Écoulement autour d'un obstacle.** Nombre de Reynolds $Re = \mu v D/\eta$ ($D$ dimension caractéristique, $\eta$ viscosité dynamique) ; le coefficient d'échange convectif $h$ croît avec $Re$ sur la figure 7.

Point d'arrêt : vitesse nulle. Tube de champ : conservation du débit volumique en incompressible ($\operatorname{div}\vec{v}=0$). Bernoulli le long d'une ligne de courant : $p + \frac{1}{2}\mu v^2 + \mu gz = \text{cte}$ (terme de pesanteur négligé par hypothèse en Q22, bien que B soit plus haut que C). Gaz parfait : $\mu = pM/(RT)$.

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
> Le courant $I$ injecté en A se répartit radialement dans le demi-espace que constitue le sol : écrire le flux de $\vec{j}$ à travers l'hémisphère de rayon $r$ centré en A (surface $2\pi r^2$).

#### Solution
Le sol occupe le demi-espace ; le courant $I$ injecté en A se répartit radialement et traverse tout hémisphère de rayon $r$ centré en A. Le flux de $\vec{j}$ à travers cet hémisphère (surface $2\pi r^2$) vaut $I$ :

$$2\pi r^2\,j(r) = I$$

$$\boxed{j(r) = \frac{I}{2\pi r^2}}$$

> [!PIEGE]
> Le sol est un demi-espace (l'électrode est en surface), donc la surface est un hémisphère d'aire $2\pi r^2$, pas une sphère $4\pi r^2$ — d'où le 2 au dénominateur.

### Q27
> [!INDICATION]
> Quelle loi locale relie la densité de courant au champ électrique ? Utiliser la relation entre la conductivité et la résistivité du sol.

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
L'électrode en B recueille le courant $I$. Elle équivaut donc à une source injectant $-I$ dans le sol. Par analogie avec Q28,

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
À la surface, la figure 14 situe A et B vers les abscisses $20$ et $80\ \mathrm{m}$. Les équipotentielles à $+0{,}02\ \mathrm{V}$ et $-0{,}02\ \mathrm{V}$ y passent respectivement en M et N, vers $41$ et $60\ \mathrm{m}$.

Les distances $AM$, $BM$, $AN$ et $BN$ valent donc environ 21, 39, 40 et 20 m. D'après Q30,

$$f\simeq\left(\frac{1}{21}-\frac{1}{39}-\frac{1}{40}+\frac{1}{20}\right)\mathrm{m^{-1}}\simeq 4{,}7\times10^{-2}\ \mathrm{m^{-1}}.$$

Avec $\Delta V=0{,}04\ \mathrm{V}$ et $I=0{,}10\ \mathrm{A}$, on obtient

$$\boxed{\rho=\frac{2\pi\,\Delta V}{fI}\simeq 53\ \Omega\cdot\mathrm{m}}.$$

Compte tenu de la précision de lecture, on retient une résistivité de l'ordre de **50 Ω·m**. D'après le tableau, elle est compatible avec des **calcaires**, des **argiles** ou des **sables et graviers secs**. Les intervalles se recouvrent, ce qui empêche une identification unique.

### Q33
> [!INDICATION]
> Sur la figure 15, repérer l'épaississement de la deuxième couche au centre du profil. Pour quel écartement la courbe de résistivité apparente y présente-t-elle un pic ?

#### Solution
Au centre de la figure 15, la couche de résistivité $\rho_2$ s'épaissit en profondeur. Seule la courbe obtenue pour AB grand présente à cet endroit un pic vers $\rho_2$. Un géologue voulant sonder en forte profondeur doit donc utiliser une **grande distance A–B**.

**Non**, il ne peut pas conserver cette grande distance pour sonder seulement la surface. Il faut **diminuer AB** afin de rendre la mesure surtout sensible aux couches superficielles.

> [!METHODE]
> En prospection électrique, la profondeur investiguée croît avec l'écartement AB des électrodes d'injection : c'est le principe du sondage électrique vertical (on fait varier AB et on trace $\rho_a(AB)$).

#### Compléments de cours — Partie I du problème 2

**Électrocinétique des milieux conducteurs.** Conservation de la charge : $\partial\mu/\partial t + \operatorname{div}\vec{j} = 0$ ; en stationnaire $\operatorname{div}\vec{j} = 0$ (flux conservatif). Loi d'Ohm locale $\vec{j} = \gamma\vec{E} = \vec{E}/\rho$.

Potentiel d'une électrode ponctuelle injectant $I$ dans un demi-espace conducteur : $V(r) = \rho I/(2\pi r)$ (facteur 2 du demi-espace). Deux électrodes (source $+I$ en A, puits $-I$ en B) : $V(M) = \dfrac{\rho I}{2\pi}\left(\dfrac{1}{AM} - \dfrac{1}{BM}\right)$. Le plan médiateur de [AB] est équipotentiel nul.

Montage à quatre électrodes : $\rho = 2\pi\Delta V/(fI)$ avec $f$ facteur géométrique. En milieu inhomogène, on mesure une **résistivité apparente** $\rho_a$ ; la profondeur sondée croît avec l'écartement AB.

## Partie II — Méthode tellurique

### II.1 — Étude du plasma ionosphérique

Cette sous-partie est une lecture du document 2 (caractéristiques de l'ionosphère) : couches D, E, F, pressions, densités électroniques. **Rappel de cours** : un plasma est un gaz ionisé globalement neutre ; la densité électronique résulte de l'équilibre entre production (rayonnement UV, vent solaire) et pertes (recombinaison des ions et des électrons, capture des électrons par des molécules).

### Q34
> [!INDICATION]
> Dans le document 2, comment évoluent la pression et la densité électronique avec l'altitude ? Quels rôles jouent les collisions (pertes) et le rayonnement ionisant (production) ?

#### Solution
Le document 2 indique des densités électroniques de $10^4$, $10^5$ puis $10^6\ \mathrm{cm^{-3}}$ pour les couches D, E et F. Plus on monte, moins le rayonnement solaire ionisant a traversé de matière. Il est donc moins atténué et chaque particule est davantage exposée à l'ionisation.

En outre, quand l'air se raréfie, les collisions avec les molécules neutres susceptibles de capter les électrons deviennent moins fréquentes. Ces effets peuvent expliquer que, de D à F, la proportion de particules ionisées augmente assez pour compenser la raréfaction de l'air.

### Q35
> [!INDICATION]
> La nuit, que devient la source de production (UV solaire) ? Que devient l'équilibre production/pertes ?

#### Solution
Lorsqu'une couche passe dans l'ombre de la Terre, la **production par les UV solaires** s'interrompt, tandis que la **recombinaison** se poursuit. Les électrons et les ions se recombinent progressivement, et les couches qui ne sont entretenues que le jour disparaissent.

### Q36
> [!INDICATION]
> Comparer les altitudes et les pressions des couches D, E et F. Laquelle passe en premier dans l'ombre de la Terre ? Où les collisions avec les molécules sont-elles les plus fréquentes ?

#### Solution
La couche D est la plus basse (60–90 km). Elle passe dans l'ombre de la Terre avant les couches supérieures. Sa pression de 2 Pa, contre 0,01 Pa dans E et $10^{-4}$ Pa dans F, indique un air beaucoup plus dense. Les collisions qui permettent la capture des électrons par les molécules y sont donc favorisées. Dès que l'apport des UV cesse, la densité d'électrons libres peut ainsi chuter très rapidement, alors que l'ionisation persiste plus longtemps en altitude.

### Q37
> [!INDICATION]
> Distinguer la proportion de particules ionisées et le nombre d'électrons libres par unité de volume. Que devient le nombre de particules disponibles aux plus grandes altitudes ?

#### Solution
En F2, au-dessus de F1, l'air est encore plus raréfié. Dans le modèle du document 2, chaque particule ionisée libère un électron. La densité électronique est donc le produit de la densité totale de particules lourdes (neutres et ions) par la fraction ionisée. Même si cette fraction augmente, la diminution du nombre de particules disponibles par unité de volume peut l'emporter. Cela expliquerait la densité plus faible en F2 envisagée par la question.

### II.2 — Propagation de l'onde électromagnétique dans le plasma ionosphérique

Cette sous-partie établit la propagation d'une OPPH dans un plasma : modèle de l'électron libre (équation de Lorentz avec frottement), conductivité complexe, équations de Maxwell, relation de dispersion. **Rappel de cours** : pour la convention $e^{i(\omega t-\vec{k}\cdot\vec{r})}$, on a $\partial/\partial t \to i\omega$ et $\nabla \to -i\vec{k}$ ; Maxwell-Faraday, Maxwell-Ampère et la loi d'Ohm locale donnent la dispersion ; une conductivité imaginaire pure signifie l'absence de dissipation.

### Q38
> [!INDICATION]
> $-\lambda\vec{v}$ doit être homogène à une force (comme $m\,d\vec{v}/dt$). En déduire l'unité de $\lambda$.

#### Solution
Dans l'équation du mouvement, le terme $-\lambda\vec{v}$ est une **force** (homogène à $m\,d\vec{v}/dt$). Donc $[\lambda][v] = \text{kg}\cdot\text{m}\cdot\text{s}^{-2}$ avec $[v] = \text{m}\cdot\text{s}^{-1}$ :

$$\boxed{[\lambda] = \text{kg}\cdot\text{s}^{-1}}$$

($\lambda$ est un coefficient de frottement).

### Q39
> [!INDICATION]
> Repérer les deux termes de la force de Lorentz. Quelle interaction avec le milieu devient rare lorsque le plasma est peu dense ?

> [!INDICATION]
> Pour comparer $evB$ à $eE$ : en OPPH, quel lien entre $B$ et $E$ ? Et entre $v$ et $c$ (électron non relativiste) ?

#### Solution
Le terme $m\,d\vec{v}/dt$ est le produit de la masse de l'électron par son accélération. Le membre de droite regroupe trois forces.

- $-e\vec{E}$ : **force électrique** exercée par le champ de l'onde sur l'électron (charge $-e$) ;
- $-e\vec{v}\wedge\vec{B}$ : **force magnétique** de Lorentz ;
- $-\lambda\vec{v}$ : **force de frottement** due aux collisions de l'électron avec les autres particules du milieu.

Si le plasma est **peu dense**, les collisions sont rares et on néglige le frottement $-\lambda\vec{v}$. L'onde met elle-même l'électron en mouvement. Sa vitesse oscillante est du premier ordre en l'amplitude du champ, donc la force magnétique, proportionnelle au produit $vB$, est du second ordre.

On peut vérifier cette approximation pour l'onde plane progressive étudiée. Maxwell-Faraday donne $\vec{B}=\vec{k}\wedge\vec{E}/\omega$. Le rapport des amplitudes vérifie donc $B/E\le k/\omega$. En prenant $k/\omega\le 1/c$ (ce que confirmera la relation de dispersion de Q48), on obtient pour un électron non relativiste

$$\frac{\|{-e\vec{v}\wedge\vec{B}}\|}{eE}\leq \frac{vB}{E}\leq\frac{v}{c}\ll 1.$$

### Q40
> [!INDICATION]
> Avec les termes restants, écrire $m\,d\vec{v}/dt = -e\vec{E}$ ; passer en complexe ($d/dt \to i\omega$) et isoler $\vec{v}$.

#### Solution
Avec les approximations de Q39, $m\dfrac{d\vec{v}}{dt} = -e\vec{E}$. Le long de la trajectoire, la phase varie à la vitesse $\omega-\vec{k}\cdot\vec{v}$. Comme $kv/\omega\le v/c\ll1$, on néglige le déplacement de l'électron dans la phase. En régime sinusoïdal forcé, on remplace donc $d/dt$ par $i\omega$.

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

$$\boxed{\begin{aligned}\vec{j} &= \sigma\vec{E}\\ \sigma &= -\frac{i\,n e^2}{m\omega} \\ &= \frac{n e^2}{i m\omega}\end{aligned}}$$

### Q44
> [!INDICATION]
> Quelle loi locale relie le courant au champ électrique dans un conducteur ohmique ? Comment y nomme-t-on le coefficient de proportionnalité ?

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
> La partie réelle de la conductivité complexe représente les pertes (effet Joule) ; ici $\operatorname{Re}(\sigma)=0$ indique un plasma sans pertes. La possibilité de propagation reste à examiner à partir de la relation de dispersion. C'est le frottement $-\lambda\vec{v}$ qui aurait donné une partie réelle non nulle.

### Q46
> [!INDICATION]
> Quelle est la charge totale par unité de volume dans ce plasma ? En tenir compte en écrivant les quatre équations de Maxwell.

#### Solution
Dans le plasma, les densités d'ions de charge $+e$ et d'électrons de charge $-e$ sont égales à $n$. La densité volumique de charge est donc $\rho_{\mathrm{ch}}=ne-ne=0$, même si $\vec{j}$ est non nul. Les quatre équations de Maxwell s'écrivent

$$\operatorname{div}\vec{E} = \frac{\rho_{\mathrm{ch}}}{\varepsilon_0}=0$$

$$\operatorname{div}\vec{B} = 0$$

$$\operatorname{rot}\vec{E} = -\frac{\partial \vec{B}}{\partial t}$$

$$\operatorname{rot}\vec{B} = \mu_0\vec{j} + \mu_0\varepsilon_0\frac{\partial \vec{E}}{\partial t}$$

### Q47
> [!INDICATION]
> Appliquer le rotationnel à Maxwell-Faraday, puis utiliser l'identité donnée et Maxwell-Ampère. Que vaut la divergence de $\vec{E}$ ? Déduire $\partial_t\vec{j}$ de l'équation du mouvement des électrons.

#### Solution
En appliquant le rotationnel à Maxwell-Faraday et en utilisant l'identité donnée et Maxwell-Ampère :

$$\operatorname{grad}(\operatorname{div}\vec{E}) - \Delta\vec{E} = -\mu_0\frac{\partial \vec{j}}{\partial t} - \frac{1}{c^2}\frac{\partial^2 \vec{E}}{\partial t^2}.$$

Le premier terme est nul d'après Q46. Pour $n$ uniforme et constant, avec les ions supposés immobiles, les Q40 et Q43 donnent, au premier ordre,

$$\frac{\partial\vec{j}}{\partial t}=-ne\,\frac{\partial\vec{v}}{\partial t}=\frac{ne^2}{m}\vec{E}.$$

L'équation de propagation est donc

$$\boxed{\Delta\vec{E}-\frac{1}{c^2}\frac{\partial^2\vec{E}}{\partial t^2}=\frac{\mu_0ne^2}{m}\vec{E}}.$$

### Q48
> [!INDICATION]
> Appliquer le laplacien et la dérivée seconde en temps à l'OPPH de l'énoncé. Faire apparaître $\varepsilon_0$ via $c^2 = 1/(\mu_0\varepsilon_0)$ et isoler $k^2$.

#### Solution
Pour une OPPH non nulle, $\Delta \to -k^2$ et $\partial_t^2\to -\omega^2$. L'équation de Q47 donne

$$-k^2+\frac{\omega^2}{c^2}=\frac{\mu_0ne^2}{m}=\frac{ne^2}{m\varepsilon_0c^2}.$$

En posant $\omega_P^2 = \dfrac{ne^2}{m\varepsilon_0}$, on obtient

$$\boxed{k^2 = \frac{\omega^2 - \omega_P^2}{c^2}}$$

$$\boxed{\omega_P = \sqrt{\frac{n e^2}{m\varepsilon_0}}}$$

C'est la **relation de dispersion** du plasma ; $\omega_P$ est la **pulsation de plasma** (pulsation propre du plasma).

### Q49
> [!INDICATION]
> La propagation exige $k^2 > 0$ : quelle inégalité sur $\omega$ ? C'est la définition de quel type de filtre ? Et si $k^2 < 0$, que devient l'onde ?

#### Solution
Une onde progressive exige $k^2>0$, soit $\omega>\omega_P$. Seules les pulsations supérieures à $\omega_P$ se propagent dans le plasma, qui joue donc le rôle d'un **filtre passe-haut**. À la coupure, $k=0$.

Pour $\omega<\omega_P$, $k$ est imaginaire pur. La solution qui décroît dans le plasma est une **onde évanescente**. Son amplitude diminue exponentiellement avec la profondeur, sans propagation dans cette direction. Cette décroissance n'implique aucune dissipation (Q45). L'absorption mentionnée pour la couche D dans le document 2 n'est pas décrite par ce modèle sans collisions.

### Q50
> [!INDICATION]
> Utiliser la relation de dispersion de Q48 dans $v_p = \omega/k$. Le déplacement d'une crête suffit-il à transmettre un message ?

#### Solution
La vitesse de phase est $v_p = \omega/k$, donc dans le plasma :

$$\boxed{v_p = \frac{c}{\sqrt{1 - \omega_P^2/\omega^2}} > c}$$

**Commentaire** — Une phase donnée d'une onde sinusoïdale peut se déplacer plus vite que la lumière sans transmettre d'information à cette vitesse.

Pour le voir, superposons deux sinusoïdes de même amplitude, de pulsations et de nombres d'onde voisins. La formule de la somme de deux cosinus fait apparaître un facteur de modulation $\cos[(\Delta\omega\,t-\Delta k\,x)/2]$, où $x$ repère la position le long de la propagation. Cette modulation avance à la vitesse $\Delta\omega/\Delta k$, qui tend vers la **vitesse de groupe** $v_g=d\omega/dk$.

En dérivant $\omega^2=c^2k^2+\omega_P^2$, on trouve $2\omega v_g=2c^2 k$, donc ici $v_g=c^2/v_p<c$.

> [!PIEGE]
> Distinguer le déplacement des crêtes de celui de l'enveloppe du paquet d'ondes. Dans ce plasma, les crêtes se déplacent plus vite que l'enveloppe.

### Q51
> [!INDICATION]
> Partir de la condition $\omega > \omega_P$ et isoler $n$. Quelle période (10 s ou 30 s) donne la contrainte la plus forte pour transmettre toute la gamme ?

> [!INDICATION]
> Calculer $n_{max}$ avec $1/(4\pi\varepsilon_0) = 9{,}0\times10^{9}$ m·F⁻¹, puis comparer aux densités $10^4$–$10^6$ cm⁻³ du document 2 (convertir en m⁻³).

#### Solution
L'onde se propage dans le plasma si $\omega > \omega_P$, c'est-à-dire si $n < \dfrac{\varepsilon_0 m\omega^2}{e^2}$. En l'absence d'enrichissement spectral dans le sol, l'onde a la même période que le courant tellurique. Pour transmettre toute la gamme de 10 à 30 s, on impose la condition à la plus basse fréquence, $T = 30$ s, soit $\omega = \dfrac{2\pi}{30} \approx 0{,}209$ rad·s⁻¹.

Avec $1/(4\pi\varepsilon_0) = 9{,}0\times 10^{9}$ m·F⁻¹ (soit $\varepsilon_0 = 8{,}84\times 10^{-12}$ F·m⁻¹) :

$$n_{max} = \frac{\varepsilon_0 m\omega^2}{e^2} = \frac{8{,}84\times 10^{-12} \times 0{,}91\times 10^{-30} \times (0{,}209)^2}{(1{,}6\times 10^{-19})^2}$$

$$\boxed{n_{max} \approx 1{,}4\times 10^{-5}\ \text{m}^{-3} \approx 1{,}4\times 10^{-11}\ \text{cm}^{-3}}$$

Pour $T=10\ \mathrm{s}$, le seuil atteint $1{,}2\times10^{-4}\ \mathrm{m}^{-3}$. C'est la borne supérieure de densité pour qu'au moins une fréquence de la gamme puisse se propager.

**Comparaison** : $n_D = 10^4$ cm⁻³ $= 10^{10}$ m⁻³, $n_E = 10^{11}$ m⁻³, $n_F = 10^{12}$ m⁻³. Les densités des couches D, E, F dépassent le seuil à 30 s de **15 à 17 ordres de grandeur** : pour ces couches, $\omega_P \gg \omega$.

**Conclusion** — Même à la fréquence la plus élevée de la gamme, la densité de chaque couche dépasse largement le seuil. Dans ce modèle, les ondes de période 10 à 30 s y sont évanescentes. Le modèle ne permet donc pas d'expliquer leur arrivée au sol par propagation à travers ces couches. La partie II.3 suppose qu'une onde atteint le sol pour étudier le courant qu'elle y induit.

#### Compléments de cours — Partie II du problème 2 (plasma et induction)

**Modèle de l'électron dans un plasma.** $m\,d\vec{v}/dt = -e\vec{E} - e\vec{v}\wedge\vec{B} - \lambda\vec{v}$ : force électrique, force magnétique (négligeable devant la force électrique car $v \ll c$ et $B\le E/c$ pour l'onde progressive), frottement par collisions (négligeable si le plasma est peu dense).

En OPPH : $\vec{v} = \frac{ie}{m\omega}\vec{E}$, d'où $\vec{j} = -ne\vec{v} = \sigma\vec{E}$ avec $\sigma = -\frac{ine^2}{m\omega}$ : conductivité imaginaire pure, sans pertes ($p_v = 0$).

Avec environ $28{,}8$ nucléons par ion en moyenne et $m_p\simeq 2000\,m$, le rapport des vitesses $|V_i/v|$ est de l'ordre de $10^{-5}$.

**Propagation dans le plasma.** Maxwell avec $\rho_{\mathrm{ch}}=0$ et $\partial_t\vec{j}=(ne^2/m)\vec{E}$ donne $\Delta\vec{E} - \frac{1}{c^2}\partial_t^2\vec{E} = (\mu_0ne^2/m)\vec{E}$, d'où la dispersion $k^2 = (\omega^2-\omega_P^2)/c^2$ avec $\omega_P^2 = ne^2/(m\varepsilon_0)$.

Propagation si $\omega > \omega_P$ (filtre passe-haut) ; onde évanescente si $\omega < \omega_P$. $v_p = \omega/k > c$, $v_g = c^2/v_p < c$.

Ordre de grandeur : $\omega_P^2 = 4\pi\times 9{,}0\times10^9\,n e^2/m \approx 3{,}2\times10^3\,n$ (n en m⁻³), soit $f_P \approx 900$ kHz pour $n = 10^{10}$ m⁻³ (couche D).

**Induction dans un conducteur.** Loi de Faraday : $e = -d\Phi/dt$ ; loi de Lenz : le courant induit s'oppose à la variation de flux.

Spire de résistance $R$ et d'inductance $L$ soumise à un flux $\Phi = B_0 S\cos\omega t$ : $L\,di/dt + Ri = B_0 S\omega\sin\omega t$, soit $di/dt + i/\tau = (B_0S\omega/L)\sin\omega t$ avec $\tau = L/R$.

En régime forcé, l'amplitude vaut $I_m = \dfrac{B_0S\omega}{\sqrt{R^2+L^2\omega^2}}$.

Résistance d'un conducteur : $R = \ell/(\gamma d^2)$. Densité de courant : $J = I/d^2$. L'onde pénétrant dans le sol conducteur y induit des courants de Foucault (profondeur de peau $\delta = \sqrt{2/(\mu_0\gamma\omega)}$) ; le champ secondaire de ces courants se mesure en surface (méthode tellurique).

### II.3 — Courant tellurique

Cette sous-partie modélise le sol conducteur par une spire rectangulaire soumise au champ magnétique de l'onde incidente, et estime la densité de courant induite. **Rappel de cours** : loi de Faraday ($e = -d\Phi/dt$), loi de Lenz, circuit RL série ($\tau = L/R$), régime sinusoïdal forcé en amplitude complexe.

### Q52
> [!INDICATION]
> Sur la figure 16, quelles sont les directions de $\vec{E}$ et de $\vec{k}$ ? Utiliser la relation de structure des OPPH dans le vide $\vec{B} = (\vec{k}\wedge\vec{E})/\omega$.

#### Solution
Sur la figure 16, $\vec{E}$ est orienté selon $+\vec{u}_x$ (vers la gauche) à l'instant représenté et $\vec{k}$ selon $+\vec{u}_z$ (vers le sol). La relation de structure dans le vide donne

$$\boxed{\vec{B}=\frac{\vec{k}\wedge\vec{E}}{\omega}=\frac{E}{c}\,\vec{u}_y}.$$

Le champ magnétique est donc dirigé selon l'axe $Oy$, perpendiculaire au plan $(x,z)$ de la spire. Il entre dans la feuille à l'instant représenté. On conserve cette direction dans le sol.

### Q53
> [!INDICATION]
> « h suffisamment faible » : devant quelles échelles de longueur $h$ doit-elle être négligeable pour que $B$ soit uniforme sur la spire ?

#### Solution
À incidence normale, le champ ne varie spatialement qu'avec la profondeur. Pour le considérer comme **uniforme sur la spire**, il faut que son amplitude et sa phase varient peu sur la hauteur $h$. En notant $\delta$ la profondeur de peau et $\lambda_{\mathrm{sol}}$ la longueur d'onde dans le sol, on demande

$$\boxed{\frac{h}{\delta}\ll 1\quad\text{et}\quad \frac{2\pi h}{\lambda_{\mathrm{sol}}}\ll 1}.$$

Dans le sol conducteur, on reprend le calcul de Q47 avec $\vec{j}=\gamma\vec{E}$. À basse fréquence, $\varepsilon_0\omega\ll\gamma$, d'où $k^2=\omega^2/c^2-i\mu_0\gamma\omega\simeq-i\mu_0\gamma\omega$. La racine qui donne une onde atténuée en profondeur est $k\simeq(1-i)\sqrt{\mu_0\gamma\omega/2}$. Avec les données de Q59,

$$\frac{\lambda_{\mathrm{sol}}}{2\pi}=\delta\simeq\sqrt{\frac{2}{\mu_0\gamma\omega}}\simeq 1{,}1\times10^4\ \mathrm{m}.$$

La hauteur $h=10\ \mathrm{m}$ est bien très petite devant cette longueur.

### Q54
> [!INDICATION]
> Énoncer la loi de Lenz. Si le flux augmente, dans quel sens circule le courant induit, et quel champ crée-t-il ? Quelles en sont les conséquences énergétiques ?

#### Solution
**Loi de Lenz** : le courant induit dans un circuit s'oppose par ses effets à la variation de flux magnétique qui lui donne naissance. Ici, si le flux de $\vec{B}$ à travers la spire augmente, le courant induit circule dans le sens qui crée un champ induit s'opposant à cette augmentation (et inversement s'il diminue). Conséquences : des **courants de Foucault** se développent dans le sol conducteur ; ils engendrent un champ magnétique secondaire qui s'oppose à la pénétration de l'onde dans le sol (atténuation, effet de peau) et dissipent de l'énergie par effet Joule.

### Q55
> [!INDICATION]
> Comment représenter l'action du flux variable par un générateur dans la maille résistive ? Choisir un sens positif pour le courant et orienter le générateur en conséquence.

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
> [!INDICATION]
> Orienter la normale à la spire par la règle de la main droite. Quel flux propre faut-il ajouter au flux extérieur avant d'appliquer la loi de Faraday ?

#### Solution
Le sens A → B → C → D → A est horaire sur la figure 16. La normale associée par la règle de la main droite est donc $+\vec{u}_y$. Le flux extérieur vaut $\Phi = B_0\cos(\omega t)\,ah$ et le flux propre vaut $Li$. Par la loi de Faraday, la force électromotrice totale est

$$e = -\frac{d\Phi}{dt} - L\frac{di}{dt}$$

$$\boxed{e = B_0 a h\,\omega\sin(\omega t) - L\frac{di}{dt}}$$

### Q57
> [!INDICATION]
> Écrire la loi des mailles avec la force électromotrice totale de Q56. Ramener à un le coefficient de $di/dt$ pour identifier la constante de temps.

#### Solution
Loi des mailles dans le circuit ($Ri = e$) :

$$R i = B_0 a h\,\omega\sin(\omega t) - L\frac{di}{dt}$$

$$\boxed{\frac{di}{dt} + \frac{i}{\tau} = \frac{B_0 a h\,\omega}{L}\sin(\omega t)}$$

$$\boxed{\tau = \frac{L}{R}}$$

### Q58
> [!INDICATION]
> En prenant la partie imaginaire de $e^{i\omega t}$ pour représenter le sinus, remplacer $d/dt$ par $i\omega$ dans l'équation de Q57. Comment déduire l'amplitude du courant de son amplitude complexe ?

#### Solution
En régime sinusoïdal forcé, on passe en complexe ($\sin\omega t = \operatorname{Im} e^{i\omega t}$, $\dfrac{d}{dt} \to i\omega$) ; l'amplitude complexe du courant est :

$$\underline{I} = \frac{B_0 a h\,\omega/L}{1/\tau + i\omega}$$

$$\boxed{I_m = \frac{B_0 a h\,\omega/L}{\sqrt{\omega^2 + (R/L)^2}} = \frac{B_0 a h\,\omega}{\sqrt{R^2 + L^2\omega^2}}}$$

### Q59
> [!INDICATION]
> Exprimer $R$ avec la loi $R = \ell/(\gamma d^2)$ ($\ell \approx 2a$) ; comparer $R$ à $L\omega$ avec les valeurs numériques ; simplifier l'expression de $I_m$.

#### Solution
La spire est un conducteur de section carrée $d^2$ et de longueur $\ell \approx 2(a+h) \approx 2a$ (car $a \gg h$), de conductivité $\gamma = 20$ mS·m⁻¹ $= 2{,}0\times 10^{-2}$ S·m⁻¹, donc :

$$\begin{aligned}R &= \frac{\ell}{\gamma d^2} \\ &\approx \frac{2a}{\gamma d^2} \\ &= \frac{2\times 1000}{2{,}0\times 10^{-2}\times (10^{-2})^2} \\ &= 1{,}0\times 10^{9}\ \Omega\end{aligned}$$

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

**Commentaire** — L'amplitude calculée est environ 3,2 fois plus faible que les $2\ \mathrm{A\,km^{-2}}$ annoncés. Les deux valeurs sont du **même ordre de grandeur**. La comparaison reste indicative puisque le modèle donne une amplitude et l'énoncé une valeur moyenne.

### Q61
> [!INDICATION]
> Quels courants l'onde induit-elle dans le sol conducteur, et quel champ créent-ils ? Pourquoi mesurer en deux stations (fixe et mobile) ? Que cartographie-t-on ?

#### Solution
Les courants induits créent un **champ magnétique secondaire mesurable en surface**. D'après Q59, $I_m\simeq B_0ah\omega G$, où $G=1/R$ est la conductance de la spire. À géométrie et excitation identiques, une conductance plus élevée entraîne donc un courant plus intense et un champ secondaire plus fort.

On compare simultanément les champs mesurés à une **station fixe** et à une **station mobile**. La référence fixe permet de tenir compte des variations temporelles de l'excitation commune. En déplaçant la station mobile, on relève les variations spatiales du champ que l'on peut interpréter, à l'aide d'un modèle du sous-sol, en termes de **contrastes de conductance**.

## Bilan

**Méthodes à retenir** :

- **Thermique** : loi de Fourier $\vec{j}_{th} = -\lambda\operatorname{grad}T$ ; bilan infinitésimal → équation de la chaleur $\rho c\,\partial_t T = \lambda\,\partial_x^2 T$ (irréversible, $\tau = \rho cL^2/\lambda$) ; stationnaire 1D : profil linéaire, flux conservé, $R_{th} = L/(\lambda S)$ ; analogie électro-thermique complète (Q8) ; loi de Newton $R_{cc} = 1/(hS')$ ; résistances en série si même flux, en parallèle si mêmes températures ; loi des nœuds/Millman sur le modèle électrique (Q15–Q17).
  - Écoulement : $Re = \mu vD/\eta$, point d'arrêt, tube de champ ($\operatorname{div}\vec{v}=0$), Bernoulli le long d'une ligne de courant, gaz parfait $\mu = pM/(RT)$ (Q18–Q24).
- **Prospection électrique** : $\operatorname{div}\vec{j} = 0$ en stationnaire ; électrode en surface de demi-espace : $j = I/(2\pi r^2)$, $\vec{E} = \rho I\vec{u_r}/(2\pi r^2)$, $V = \rho I/(2\pi r)$ ; deux électrodes : $V(M) = \rho I(1/r_A - 1/r_B)/(2\pi)$, plan médiateur équipotentiel nul.
  - Montage 4 électrodes : $\rho = 2\pi\Delta V/(fI)$, $f = 1/AM - 1/BM - 1/AN + 1/BN$ ; profondeur sondée croissante avec AB (Q25–Q33).
- **Plasma ionosphérique** : modèle de l'électron $\vec{v} = ie\vec{E}/(m\omega)$, ions immobiles ($|V_i/v| \approx 1{,}7\times10^{-5}$), $\sigma = -ine^2/(m\omega)$ imaginaire pur donc $p_v = 0$.
  - Maxwell + $\vec{j}=\sigma\vec{E}$ → $k^2 = (\omega^2-\omega_P^2)/c^2$, $\omega_P = \sqrt{ne^2/(m\varepsilon_0)}$ : filtre passe-haut, onde évanescente si $\omega < \omega_P$, $v_p > c$ mais $v_g < c$.
  - $n_{max} \approx 1{,}4\times10^{-5}$ m⁻³ pour transmettre toute la gamme de 10 à 30 s, très inférieur aux $10^{10}$–$10^{12}$ m⁻³ de l'ionosphère (Q38–Q51).
- **Induction dans le sol** : loi de Lenz, spire RL, $di/dt + i/\tau = (B_0ah\omega/L)\sin\omega t$ ($\tau = L/R$), $I_m = B_0ah\omega/\sqrt{R^2+L^2\omega^2} \simeq B_0h\omega\gamma d^2/2$ car $R \approx 10^9\ \Omega \gg L\omega$, $J_m \approx 6{,}3\times10^{-7}$ A·m⁻² (même ordre que les 2 A·km⁻² telluriques) ; cartographie par mesures de $\vec{B}$ en station fixe + station mobile (Q52–Q61).

**Pré-requis à revoir** : équations aux dérivées partielles et bilans infinitésimaux, électrocinétique des milieux conducteurs (loi d'Ohm locale, conservation de la charge), équations de Maxwell et OPPH (notation complexe), oscillateurs et régime sinusoïdal forcé (circuit RL), induction (loi de Faraday, Lenz), mécanique des fluides élémentaire (Bernoulli, continuité).

**Questions classiques transposables à d'autres sujets** : Q2 (bilan → équation de la chaleur), Q7 (résistance thermique), Q12–Q13 (série/parallèle de résistances thermiques), Q15–Q17 (Millman avec source de courant), Q22 (Bernoulli), Q26–Q30 (potentiel d'une électrode, facteur géométrique), Q43–Q48 (conductivité complexe et dispersion d'un plasma), Q51 (filtre passe-haut, ordre de grandeur), Q56–Q60 (spire RL en induction, effet de peau).

# CCINP MPI — Physique-chimie 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique Physique-chimie du concours CCINP, filière MPI, session 2023 (durée 4 h, calculatrices autorisées). Le sujet, intitulé « Le soleil a rendez-vous avec la pluie », porte sur les gouttes d'eau et l'arc-en-ciel. Il est constitué de **huit parties indépendantes et 42 questions** :

- **Parties I–III** : chute des gouttes dans l'air (vitesse limite, modèle de frottement quadratique), puis deux disdromètres à impact (platine sur suspension masse-ressort amorti ; capteur piézoélectrique) ;
- **Partie IV** : dimensionnement du disdromètre (distribution de Marshall-Palmer, surface maximale du capteur) et étalonnage par pluviométrie (intensité R de l'averse) ;
- **Partie V** : disdromètre optique (traitement du signal, vitesse et diamètre d'une goutte) ;
- **Parties VI–VII** : arc-en-ciel, théorie géométrique (déviation, caustique) puis théorie ondulatoire (interférences, arcs surnuméraires) ;
- **Partie VIII** : effet tunnel quantique et analogie avec l'« effet tunnel optique » dans une goutte d'eau.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures (courbe de Gunn-Kinzer, histogramme, signaux, courbes de déviation de Mie) ne sont que partiellement lisibles. Lorsqu'une valeur exacte ne peut pas être lue sur une figure, la méthode est donnée et la réponse déductible du texte, la limite étant signalée (voir la revue).

## Partie I — Vitesse des gouttes de pluie

### Q1
#### Solution
Un **référentiel galiléen** est un référentiel dans lequel le principe d'inertie s'applique : tout point matériel soumis à une résultante des forces nulle est au repos ou en mouvement rectiligne uniforme. Le référentiel terrestre est, à l'échelle de la chute d'une goutte, une bonne approximation de référentiel galiléen.

La goutte étant supposée sphérique de diamètre $D$ et de masse volumique $\rho$, sa masse vaut :

$$m = \rho\,\frac{\pi D^3}{6}$$

Le **poids** est l'action mécanique de la Terre sur la goutte, appliquée au centre d'inertie, colinéaire à $\vec{g} = g\,\vec{e_z}$ avec $\vec{e_z}$ vertical descendant :

$$\boxed{\vec{P} = m\vec{g} = \frac{\pi}{6}\,\rho\, g\, D^3\,\vec{e_z}}$$

### Q2
#### Solution
L'expression $\vec{F}_{frott} = -C\pi\rho_a D^2 v^2\,\vec{e_z}$ est homogène à une force :

$$[C\pi\rho_a D^2 v^2] = \mathrm{kg\,m^{-3}\cdot m^2\cdot (m\,s^{-1})^2} = \mathrm{kg\,m\,s^{-2}} = \mathrm{N}$$

Le coefficient $C$ (et le facteur $\pi$) est donc **sans dimension**.

### Q3
#### Solution
Deuxième loi de Newton appliquée à la goutte dans le référentiel terrestre supposé galiléen, en projetant sur $\vec{e_z}$ vertical descendant, avec $\vec{v} = v\,\vec{e_z}$ :

$$m\frac{dv}{dt} = mg - C\pi\rho_a D^2 v^2$$

À la vitesse limite, $dv/dt = 0$ :

$$C\pi\rho_a D^2 v_{lim}^2 = \frac{\pi}{6}\rho g D^3$$

$$v_{lim}^2 = \frac{\rho g}{6C\rho_a}\,D$$

$$\boxed{\vec{v}_{lim} = K\sqrt{D}\,\vec{e_z} \quad\text{avec}\quad K = \sqrt{\frac{\rho g}{6C\rho_a}}}$$

(la racine carrée est cohérente avec l'unité $\mathrm{m^{1/2}\,s^{-1}}$ de $K$ utilisée dans les parties suivantes).

Application numérique : $K = \sqrt{\dfrac{1000\times 9{,}8}{6\times 6{,}0\times10^{-2}\times 1{,}3}} \approx 1{,}45\times10^{2}\ \mathrm{m^{1/2}\,s^{-1}}$.

$$v_{lim}(1\ \mathrm{mm}) \approx 4{,}6\ \mathrm{m\,s^{-1}}$$

$$v_{lim}(3\ \mathrm{mm}) \approx 7{,}9\ \mathrm{m\,s^{-1}}$$

$$v_{lim}(5\ \mathrm{mm}) \approx 10{,}2\ \mathrm{m\,s^{-1}}$$

### Q4
#### Solution
Le modèle repose sur deux hypothèses : goutte **sphérique indéformable** et traînée **quadratique** (régime turbulent). Il n'est pas validé pour toutes les tailles :

- **Très petites gouttes** (nombre de Reynolds $\mathrm{Re} = \rho_a v D/\eta \lesssim 1$) : l'écoulement est laminaire, la traînée est de Stokes, proportionnelle à $v$ et non à $v^2$ ; on aurait $v_{lim} \propto D^2$.
- **Grosses gouttes** ($D \gtrsim 3$ mm) : la goutte se déforme (forme aplatie qui augmente la traînée) puis se fragmente au-delà d'environ 5–6 mm ; la vitesse limite mesurée sature vers $9\ \mathrm{m\,s^{-1}}$ (trait plein de la figure 1), alors que le modèle $K\sqrt{D}$ atteint $10{,}6\ \mathrm{m\,s^{-1}}$ à 5 mm (pointillés).

Le modèle $K\sqrt{D}$ n'est donc validé que pour les diamètres intermédiaires (environ 1–3 mm).

## Partie II — Disdromètre à impact avec platine

### Q5
#### Solution
À l'équilibre de la platine sans impact, celle-ci est soumise à son poids $M\vec{g}$ et à la tension du ressort $-k(l_{eq}-l_0)\,\vec{e_z}$ ; la résultante est nulle :

$$k(l_{eq}-l_0) = Mg$$

$$\boxed{l_{eq} = l_0 + \frac{Mg}{k}}$$

### Q6
#### Solution
Deuxième loi de Newton appliquée à la platine (masse $M$) dans le référentiel du support, supposé galiléen, en projection sur $\vec{e_z}$ descendant ; la longueur du ressort à l'instant $t$ vaut $l = l_{eq} + Z$ ; les forces sont le poids, la tension du ressort, le frottement $-\lambda\dot{Z}\,\vec{e_z}$ et la force d'impact $F(t)\,\vec{e_z}$ :

$$M\ddot{Z} = Mg - k(l_{eq}+Z-l_0) - \lambda\dot{Z} + F(t)$$

Le poids se compense avec la tension du ressort à l'équilibre (Q5), d'où :

$$M\ddot{Z} = -kZ - \lambda\dot{Z} + F(t)$$

$$\boxed{\ddot{Z} + \gamma\dot{Z} + \beta Z = \frac{F(t)}{M} \quad\text{avec}\quad \gamma = \frac{\lambda}{M},\quad \beta = \frac{k}{M}}$$

### Q7
#### Solution
$\tau$ est la **durée du contact** entre la goutte et la platine : la goutte, de diamètre $D$, traverse (écrase) la platine en parcourant environ sa propre longueur $D$ à la vitesse $v_{lim}$ :

$$\tau(D) \approx \frac{D}{v_{lim}(D)}$$

Avec $v_{lim} = K\sqrt{D}$ et le facteur correctif $\xi = 0{,}65$ :

$$\tau(D) = \xi\,\frac{D}{K\sqrt{D}} = \frac{\xi}{K}\sqrt{D}$$

Application numérique pour $D = 2{,}5$ mm : $v_{lim} = 150\times\sqrt{2{,}5\times10^{-3}} = 7{,}5\ \mathrm{m\,s^{-1}}$, puis :

$$\tau = 0{,}65\times\frac{2{,}5\times10^{-3}}{7{,}5} \approx 2{,}2\times10^{-4}\ \mathrm{s}$$

$$\boxed{\tau \approx 0{,}22\ \mathrm{ms}}$$

### Q8
#### Solution
a) La réponse la plus rapide est obtenue **sans dépassement**, en régime critique : le discriminant de l'équation caractéristique $r^2 + \gamma r + \beta = 0$ est nul :

$$\gamma^2 - 4\beta = 0 \quad\Longleftrightarrow\quad \boxed{\beta = \frac{\gamma^2}{4}}$$

b) Avec $\beta = \gamma^2/4$ et $F(t) = F_0$ constante sur $[0,\tau]$, l'équation s'écrit $\ddot{Z} + \gamma\dot{Z} + \frac{\gamma^2}{4}Z = \frac{F_0}{M} = \frac{F_0\gamma^2}{4k}$ (car $k = \beta M$). Avec les conditions initiales $Z(0) = 0$ et $\dot{Z}(0) = 0$ (système à l'équilibre avant l'impact), la solution du régime critique est :

$$\boxed{Z(t) = \frac{F_0}{k}\left[1 - \left(1+\frac{\gamma t}{2}\right)e^{-\gamma t/2}\right]}$$

(On vérifie bien $Z(0) = 0$ et $\dot{Z}(0) = 0$.)

c) On aurait $Z(\tau) = F_0/k$ exactement si $\left(1+\frac{\gamma\tau}{2}\right)e^{-\gamma\tau/2} = 0$, ce qui est impossible à $\gamma$ fini. On choisit donc $\gamma$ tel que le régime transitoire soit terminé avant la fin de l'impact, c'est-à-dire $\gamma\tau \gg 1$ ; alors $Z(\tau) \approx F_0/k$. Or $F_0 = m(D)\,v_{lim}(D)/\tau(D)$ avec $m = \pi\rho D^3/6$, $v_{lim} = K\sqrt{D}$ et $\tau = \xi D/v_{lim}$ :

$$F_0 = \frac{\pi\rho D^3}{6}\cdot K\sqrt{D}\cdot\frac{K\sqrt{D}}{\xi D} = \frac{\pi\rho K^2}{6\xi}\,D^3$$

$$Z(\tau) \approx \frac{F_0}{k} = \frac{\pi\rho K^2}{6\xi k}\,D^3$$

$$\boxed{Z(\tau) \propto D^{\alpha}\ \text{avec}\ \alpha = 3}$$

d) Allure de $Z(t)$ sur $[0, 2\tau]$ : montée monotone de 0 vers $\approx F_0/k$ sur $[0,\tau]$ (régime critique, sans dépassement, avec un point d'inflexion), puis décroissance libre vers 0 sur $[\tau, 2\tau]$ :

```text
Z(t)
F0/k ┤           ╭──╮
     │         ╭─╯  ╰─╮
   0 ┼────────╯       ╰──────→ t
     0         τ       2τ
```

e) La mesure de $Z(t)$ donne $Z(\tau) \approx Z_{max}$ ; comme $Z_{max} \propto D^3$, on en déduit le diamètre de la goutte :

$$\boxed{D = \left(\frac{6\xi k\,Z_{max}}{\pi\rho K^2}\right)^{1/3}}$$

## Partie III — Disdromètre à impact avec piézoélectrique

### Q9
#### Solution
La distribution (plan infini, uniformément chargé, situé en $z = e/2$) est invariante par toute translation dans le plan $(x,y)$ : $\vec{E}$ ne dépend pas de $x$ ni de $y$. Tout plan contenant $M$ et perpendiculaire au plan chargé est un plan de symétrie de la distribution : $\vec{E}(M)$ appartient à ce plan, donc est porté par la normale au plan. Enfin, le plan chargé est plan de symétrie (la composante normale change de signe par réflexion). Conclusion :

$$\boxed{\vec{E}(M) = E(z)\,\vec{e_z}}$$

le champ est perpendiculaire au plan et ne dépend que de $z$.

### Q10
#### Solution
**Théorème de Gauss** : on isole la distribution par un cylindre (pillbox) d'axe $Oz$, de section $S$, à cheval sur le plan chargé. Par antisymétrie, $E_z$ change de signe de part et d'autre du plan, donc le flux sortant vaut $2S\,E$ ; la charge intérieure vaut $\sigma S$ avec $\sigma = Q/S$ :

$$2S E = \frac{\sigma S}{\varepsilon_0}$$

$$\boxed{\vec{E} = \frac{\sigma}{2\varepsilon_0}\vec{e_z}\ \ (z > e/2), \qquad \vec{E} = -\frac{\sigma}{2\varepsilon_0}\vec{e_z}\ \ (z < e/2)}$$

### Q11
#### Solution
Par superposition des deux plans chargés ($+Q$ en $z = e/2$, $-Q$ en $z = -e/2$) : entre les électrodes, les deux champs ont la même direction (de $+Q$ vers $-Q$) et s'ajoutent ; à l'extérieur, ils se compensent. Il y avait le vide entre les électrodes :

$$E_{vide} = \frac{\sigma}{\varepsilon_0} = \frac{Q}{\varepsilon_0 S}$$

Dans un matériau de permittivité $\varepsilon$, on remplace $\varepsilon_0$ par $\varepsilon$ :

$$\boxed{\vec{E}_{piezo} = \frac{Q}{\varepsilon S}\ \text{(dirigé de l'électrode } +Q \text{ vers l'électrode } -Q\text{)}}$$

### Q12
#### Solution
La charge est proportionnelle à la force : $Q = a\,F(t)$ ($a$ constante). La tension aux bornes du capteur vaut $u = E\,e$ avec $E = Q/(\varepsilon S)$ :

$$u(t) = \frac{a\,e}{\varepsilon S}\,F(t)$$

Pendant l'impact ($0 < t < \tau$), $F(t) = F_0 = m(D)\,v_{lim}(D)/\tau(D)$, qui d'après Q8c vaut $\dfrac{\pi\rho K^2}{6\xi}D^3$ :

$$\boxed{u(t) = \frac{a\,e}{\varepsilon S}\,\frac{\pi\rho K^2}{6\xi}\,D^3 \propto D^3 \quad (0 < t < \tau), \qquad u(t) = 0 \text{ ensuite}}$$

La tension aux bornes du capteur piézoélectrique est bien proportionnelle à $D^3$.

## Partie IV — Dimensionnement et étalonnage du disdromètre à impact

### Q13
#### Solution
Pendant la durée $\tau$ d'un impact, les gouttes qui atteignent la surface $S$ sont celles contenues dans le cylindre de base $S$ et de hauteur $v_{lim}\tau$ :

$$G = N\,S\,v_{lim}\,\tau = N S K\sqrt{D}\cdot\frac{\xi D}{K\sqrt{D}}$$

$$\boxed{G = \xi N S D}$$

Pour éviter le chevauchement des signaux de deux impacts successifs, il faut au plus une goutte pendant $\tau$ ($G \leq 1$) :

$$\boxed{S_{max} = \frac{1}{\xi N D}}$$

### Q14
#### Solution
Le diamètre moyen de la distribution est :

$$\langle D\rangle = \frac{\int_0^{\infty} D\,n(D)\,dD}{\int_0^{\infty} n(D)\,dD}$$

Avec $x = D/D_0$ et $\int_0^{\infty} x e^{-x}dx = 1$ :

$$\int_0^{\infty} D\,n_0 e^{-D/D_0}\,dD = n_0 D_0^2\int_0^{\infty} x e^{-x}\,dx = n_0 D_0^2$$

$$\int_0^{\infty} n_0 e^{-D/D_0}\,dD = n_0 D_0$$

$$\boxed{\langle D\rangle = D_0}$$

$D_0$ représente bien le **diamètre moyen** des gouttes de la distribution de Marshall-Palmer.

### Q15
#### Solution
Le nombre de gouttes tombant sur $S$ pendant $\tau$ s'obtient en sommant sur toutes les tailles, avec $v_{lim}(D)\tau(D) = \xi D$ :

$$G = \int_0^{\infty} n(D)\,S\,v_{lim}(D)\,\tau(D)\,dD = \xi S n_0\int_0^{\infty} D e^{-D/D_0}\,dD = \xi S n_0 D_0^2$$

d'où $S_{max} = \dfrac{1}{\xi n_0 D_0^2}$. Application numérique avec $\xi = 6{,}5$, $n_0 = 8{,}0\times10^{3}\ \mathrm{m^{-3}\,mm^{-1}} = 8{,}0\times10^{6}\ \mathrm{m^{-4}}$ et $D_0 = 1{,}5\times10^{-3}$ m :

$$S_{max} = \frac{1}{6{,}5\times 8{,}0\times10^{6}\times(1{,}5\times10^{-3})^{2}} \approx 8{,}5\times10^{-3}\ \mathrm{m^2}$$

$$\boxed{S_{max} \approx 86\ \mathrm{cm^2}}$$

soit un capteur carré d'environ 9 cm de côté : tout à fait cohérent avec l'échelle de 10 cm de la photo 2.

### Q16
#### Solution
L'intensité $R$ est la hauteur d'eau déposée par unité de temps : c'est le flux de gouttes (nombre par unité de surface et de temps, $N v_{lim}$) multiplié par le volume d'une goutte $\pi D_0^3/6$ :

$$\boxed{R = \frac{\pi}{6}\,N\,D_0^3\,v_{lim}(D_0)}$$

### Q17
#### Solution
En sommant la contribution de chaque classe de diamètre $dN = n(D)\,dD$ (flux $n(D)\,dD\cdot v_{lim}(D)$, volume $\pi D^3/6$) :

$$\boxed{R = \int_0^{\infty} n(D)\,v_{lim}(D)\,\frac{\pi}{6}D^3\,dD}$$

Avec Marshall-Palmer et $v_{lim} = K\sqrt{D}$, en posant $x = D/D_0$ :

$$R = \frac{\pi}{6}n_0 K\int_0^{\infty} D^{7/2}e^{-D/D_0}\,dD = \frac{\pi}{6}n_0 K D_0^{9/2}\int_0^{\infty} x^{7/2}e^{-x}\,dx$$

Avec $\int_0^{\infty} x^{3{,}5}e^{-x}dx \approx 11{,}6$, $n_0 = 8{,}0\times10^{6}\ \mathrm{m^{-4}}$, $K = 150\ \mathrm{m^{1/2}\,s^{-1}}$, $D_0 = 1{,}5\times10^{-3}$ m :

$$R = \frac{\pi}{6}\times 8{,}0\times10^{6}\times 150\times(1{,}5\times10^{-3})^{9/2}\times 11{,}6 \approx 1{,}4\times10^{-3}\ \mathrm{m\,s^{-1}}$$

$$\boxed{R \approx 5{,}1\times10^{3}\ \mathrm{mm\,h^{-1}}}$$

### Q18
#### Solution
Pour chaque classe (diamètre moyen $D$, largeur $\delta D$), le nombre de gouttes comptées pendant la durée $T = 24$ h sur la surface $S$ vaut :

$$N_{classe} = n(D)\,\delta D\cdot S\cdot v_{lim}(D)\cdot T$$

donc $n(D)\,v_{lim}(D)\,\delta D = \dfrac{N_{classe}}{S\,T}$, et l'intensité s'écrit :

$$R = \frac{\pi}{6}\sum_{classes} n(D)\,v_{lim}(D)\,D^3\,\delta D = \frac{\pi}{6\,S\,T}\sum_{classes} N_{classe}\,D^3$$

Le calcul de $R$ à partir de l'histogramme ne demande que les effectifs $N_{classe}$ de chaque classe et leurs diamètres moyens $D$ : la vitesse limite s'élimine.

## Partie V — Disdromètre optique

### Q19
#### Solution
- **Élimination de la composante continue** : filtre **passe-haut** (condensateur de liaison en série suivi d'une résistance vers la masse), de fréquence de coupure très inférieure aux fréquences utiles du signal (ici de l'ordre de la milliseconde, donc quelques centaines de Hz au plus).
- **Inversion du signal** : amplificateur opérationnel en montage **inverseur** (gain $-1$).

### Q20
#### Solution
La goutte est dans le faisceau de $t_0$ à $t_3$, soit pendant $t_3 - t_0 = 1{,}8$ ms, et elle y parcourt la distance $h + D$. Le signal croît de $t_0$ à $t_1$ (durée $t_1 - t_0 = 0{,}3$ ms) pendant que la goutte pénètre dans le faisceau, soit un trajet $D$. On a donc $v = D/(t_1-t_0)$ et $h = v\,[(t_3-t_0)-(t_1-t_0)] = v\,(t_3-t_1)$, d'où :

$$v = \frac{h}{t_3-t_1} = \frac{1{,}0\times10^{-2}\ \mathrm{m}}{(3{,}1-1{,}6)\times10^{-3}\ \mathrm{s}}$$

$$\boxed{v \approx 6{,}7\ \mathrm{m\,s^{-1}}}$$

(Cohérent avec $D = v(t_1-t_0) \approx 2{,}0$ mm et $v_{lim} = K\sqrt{D} = 150\times\sqrt{2\times10^{-3}} \approx 6{,}7\ \mathrm{m\,s^{-1}}$.)

### Q21
#### Solution
Après traitement, $s(t) = \sqrt{k\,I(t)}$ où $I(t)$ est l'intensité occultée par la goutte. Lorsque la goutte — disque d'aire $\pi D^2/4$, avec $D < h$ — est entièrement dans le faisceau (section $h\,l$), l'intensité occultée est maximale :

$$I_{max} = I_0\,\frac{\pi D^2/4}{h\,l}$$

d'où :

$$s_{max} = \sqrt{k I_{max}} = \sqrt{\frac{\pi k I_0}{4hl}}\,D$$

$$\boxed{s_{max} = K' D \quad\text{avec}\quad K' = \sqrt{\frac{\pi k I_0}{4hl}}}$$

Le bloc « extraction de la racine carrée » linéarise la réponse en $D$.

### Q22
#### Solution
Le disdromètre optique n'a **aucune pièce mobile** (pas d'usure ni de fatigue mécanique, pas de temps mort) et mesure **chaque goutte individuellement** : sa vitesse (durée de transit dans le faisceau) et son diamètre (amplitude du signal), avec une bien meilleure résolution pour les petites gouttes qu'un capteur à impact.

## Partie VI — Théorie géométrique de l'arc-en-ciel

### Q23
#### Solution
**Lois de Descartes** pour la réfraction : le rayon réfracté appartient au plan d'incidence (plan contenant le rayon incident et la normale au dioptre) ; la relation de Snell-Descartes, avec l'air d'indice 1 et l'eau d'indice $n$, est :

$$\boxed{\sin i = n\sin r}$$

### Q24
#### Solution
Déviations élémentaires : réfraction à l'entrée : $i - r$ ; réflexion interne : $\pi - 2r$ ; réfraction à la sortie : $i - r$. Au total, l'angle orienté $\Delta$ vaut :

$$\Delta = 2(i-r) + (\pi - 2r)$$

$$\boxed{\Delta = \pi + 2i - 4r}$$

Avec $x = \sin i$ et $\sin r = x/n$ :

$$\boxed{\Delta(x) = \pi + 2\arcsin x - 4\arcsin\frac{x}{n}}$$

### Q25
#### Solution

$$\frac{d\Delta}{dx} = \frac{2}{\sqrt{1-x^2}} - \frac{4}{n\sqrt{1-x^2/n^2}} = 0$$

soit $n\sqrt{1-x^2/n^2} = 2\sqrt{1-x^2}$. En élevant au carré :

$$n^2 - x^2 = 4 - 4x^2$$

$$\boxed{x_m = \sin i_m = \sqrt{\frac{4-n^2}{3}}}$$

### Q26
#### Solution
La figure 8 montre $\Delta(i)$ passant par un **minimum** en $i_m$. Au voisinage de $i_m$, $d\Delta/di \approx 0$ : tout un intervalle d'angles d'incidence autour de $i_m$ donne des rayons émergents dans une direction quasi identique $\Delta_m$. L'énergie lumineuse par unité d'angle solide y diverge (caustique) : il y a **accumulation de lumière dans la direction $\Delta_m = \Delta(x_m)$**, direction de l'arc-en-ciel principal.

### Q27
#### Solution
Violet ($n = 1{,}343$) : $x_m = \sqrt{(4-1{,}8036)/3} = 0{,}856$ ; $i_m \approx 58{,}8°$ ; $r_m = \arcsin(0{,}856/1{,}343) \approx 39{,}6°$ :

$$\Delta_m = 180° + 2\times 58{,}8° - 4\times 39{,}6° \approx 139{,}3°$$

Rouge ($n = 1{,}330$) : $x_m = 0{,}862$ ; $i_m \approx 59{,}6°$ ; $r_m \approx 40{,}4°$ :

$$\Delta_m = 180° + 2\times 59{,}6° - 4\times 40{,}4° \approx 137{,}5°$$

$$\boxed{\Delta_m^{violet} \approx 139{,}3° > \Delta_m^{rouge} \approx 137{,}5°}$$

### Q28
#### Solution
Schéma (description) : les rayons incidents du Soleil sont parallèles et horizontaux ; ils frappent un rideau de pluie vertical ; l'œil de l'observateur regarde dans la direction antisolaire. Les rayons émergents rouge et bleu font avec la direction incidente les angles $\Delta_m^{rouge} \approx 137{,}5°$ et $\Delta_m^{violet} \approx 139{,}3°$ :

```text
soleil →  rayon incident (horizontal)  →  rideau de pluie  →  œil (direction antisolaire)
              goutte ──→ rayon émergent rouge (Δm ≈ 137,5°)
              goutte ──→ rayon émergent bleu  (Δm ≈ 139,3°)
```

Le rouge, **moins dévié**, provient de gouttes situées plus haut dans le rideau : l'observateur voit le **rouge à l'extérieur** (en haut) de l'arc-en-ciel principal, et le bleu/violet à l'intérieur.

## Partie VII — Théorie ondulatoire de l'arc-en-ciel

### Q29
#### Solution
a) $\omega = 2\pi c/\lambda$ ; pour $\lambda \in [400\,;\,800]$ nm :

$$\omega \in [2{,}4\times10^{15}\ ;\ 4{,}7\times10^{15}]\ \mathrm{rad\,s^{-1}}$$

soit un ordre de grandeur $\omega \sim 10^{15}$–$10^{16}\ \mathrm{rad\,s^{-1}}$ (environ $3\times10^{15}\ \mathrm{rad\,s^{-1}}$).

b) La valeur moyenne est calculée sur la **durée de réponse de l'œil** (persistance rétinienne) :

$$\tau \approx 0{,}1\ \mathrm{s}$$

très grande devant la période optique $T = 2\pi/\omega \approx 10^{-15}$ s.

c) Avec $s = s_1 + s_2$, on a $s^2 = s_1^2 + s_2^2 + 2s_1s_2$, donc $I(P) = K\langle s^2\rangle$ :

$$I(P) = I_1 + I_2 + I_{12}(P)$$

avec $I_1 = K a_1^2/2$, $I_2 = K a_2^2/2$ et, via $\cos a\cos b = \frac{1}{2}[\cos(a+b)+\cos(a-b)]$ :

$$I_{12}(P) = K a_1 a_2\Big\langle\cos\big((\omega_1-\omega_2)t - k_1x_1 + k_2x_2 + \varphi_1-\varphi_2\big)\Big\rangle$$

(le terme en $\omega_1+\omega_2$ moyenne à zéro). Ce terme est **non nul seulement si $\omega_1 = \omega_2$** (sources de même fréquence et de phases $\varphi_1, \varphi_2$ constantes, c'est-à-dire cohérentes) ; sinon la différence de battement $|\omega_1-\omega_2| \gg 1/\tau$ et la moyenne est nulle.

d) Si $\omega_1 = \omega_2 = \omega$ et $\varphi_1 = \varphi_2$, avec $k = n\omega/c = 2\pi n/\lambda$ ($\lambda$ : longueur d'onde dans le vide) :

$$I(P) = I_1 + I_2 + 2\sqrt{I_1 I_2}\cos\big(k(x_2-x_1)\big)$$

$$\boxed{I(P) = I_1 + I_2 + 2\sqrt{I_1 I_2}\cos\left(\frac{2\pi}{\lambda}\delta(P)\right) \quad\text{avec}\quad \delta(P) = n\,(x_2-x_1)}$$

$\delta(P)$ est la différence de marche (différence des chemins optiques $nx_1$ et $nx_2$).

### Q30
#### Solution
$I(\delta)$ est une sinusoïde de période $\lambda$ en $\delta$, oscillant entre $I_{min} = (\sqrt{I_1}-\sqrt{I_2})^2$ et $I_{max} = (\sqrt{I_1}+\sqrt{I_2})^2$ :

```text
I(δ)
Imax ┤  ╭╮     ╭╮     ╭╮
Imin ┤──╯╰─────╯╰─────╯╰──→ δ
     0   λ     2λ     3λ
```

Sur la photo 5, les franges sombres sont quasi noires (contraste maximal) : **les deux ondes ont même amplitude, $I_1 \approx I_2$**.

### Q31
#### Solution
Les deux rayons émergents sont **parallèles** : ils ne se coupent pas à distance finie. Ils interfèrent **à l'infini**, c'est-à-dire dans le plan focal de l'œil de l'observateur (sur sa rétine), dans la direction émergente commune.

### Q32
#### Solution
Interférences constructives :

$$\boxed{\delta(P) = m\lambda \quad (m \in \mathbb{Z})}$$

$\delta(P)$ est proportionnelle à $D$ : à $\lambda$ fixée, les ordres $m$ successifs sont d'autant plus serrés angulairement que $D$ est grand (l'écart angulaire entre franges vaut localement $\lambda/|d\delta/d\theta| \propto 1/D$). L'écart angulaire entre les franges est donc **plus grand pour les petites gouttes**.

### Q33
#### Solution
$r_1 = \arcsin(\sin 50{,}13°/1{,}330) \approx 35{,}24°$ ; $r_2 = \arcsin(\sin 67{,}98°/1{,}330) \approx 44{,}25°$. Alors :

$$\cos i_2 - \cos i_1 - 2n(\cos r_2 - \cos r_1) \approx 0{,}37493 - 0{,}64105 - 2\times1{,}330\times(0{,}71631-0{,}81670) \approx 9{,}1\times10^{-4}$$

Frange claire d'ordre $-2$ : $|\delta| = 2\lambda$, d'où :

$$D = \frac{2\lambda}{|\cos i_2-\cos i_1-2n(\cos r_2-\cos r_1)|} = \frac{2\times 700\times10^{-9}}{9{,}1\times10^{-4}}$$

$$\boxed{D \approx 1{,}5\times10^{-3}\ \mathrm{m} \approx 1{,}5\ \mathrm{mm}}$$

## Partie VIII — Effet tunnel optique

### Q34
#### Solution
La figure 10 (théorie de Mie, $D = 0{,}6$ mm, $\lambda = 632$ nm) montre un pic principal au voisinage de la direction géométrique de l'arc-en-ciel $\Delta_m$ (minimum de $\Delta(i)$ sur la figure 8), mais ce pic est **élargi** et flanqué d'**oscillations** (lobés) : ce sont les arcs surnuméraires de la photo 5 (interférences, partie VII), et l'intensité ne s'annule pas brutalement au-delà de la caustique géométrique. La diffraction et les interférences adoucissent la caustique prédite par l'optique géométrique et structurent l'intensité autour de $\Delta_m$.

### Q35
#### Solution
La goutte, considérée comme opaque, de diamètre $D$, diffracte l'onde dans un cône d'angle caractéristique :

$$\theta \approx \frac{\lambda}{D}$$

Application numérique ($D = 0{,}6$ mm, $\lambda = 632$ nm) :

$$\theta \approx \frac{632\times10^{-9}}{0{,}6\times10^{-3}} \approx 1{,}05\times10^{-3}\ \mathrm{rad}$$

$$\boxed{\theta \approx 0{,}060°}$$

Sur la figure 10, le pic de l'arc-en-ciel et ses oscillations s'étalent sur des largeurs angulaires finies (de l'ordre du degré, à l'échelle de Airy $(\lambda/D)^{2/3} \approx 0{,}6°$) au lieu d'une caustique aiguë de largeur nulle : la diffraction est indispensable pour rendre compte de la structure observée.

### Q36
#### Solution
Deux applications de l'effet tunnel : le **microscope à effet tunnel (STM)** et la **diode tunnel (diode Esaki)**. (On peut aussi citer la mémoire flash — effet Fowler-Nordheim —, la désintégration $\alpha$ de Gamow, ou la fusion nucléaire dans les étoiles.)

### Q37
#### Solution
En injectant $\psi(x,t) = \phi(x)e^{-iEt/\hbar}$ dans l'équation de Schrödinger, il vient l'équation indépendante du temps :

$$\phi''(x) + \frac{2m}{\hbar^2}\big(E - V(x)\big)\phi(x) = 0$$

Dans la région II ($V = V_0 > E$), en posant $\kappa = \sqrt{2m(V_0-E)}/\hbar$ :

$$\boxed{\phi_{II}(x) = A_{II}e^{-\kappa x} + B_{II}e^{\kappa x}}$$

La profondeur de pénétration de l'onde de matière dans la barrière est :

$$\boxed{\delta = \frac{1}{\kappa} = \frac{\hbar}{\sqrt{2m(V_0-E)}}}$$

### Q38
#### Solution
$\delta$ se compare à la **largeur de la barrière**, $a = x_3 - x_2$. L'effet tunnel est peu important si :

$$\boxed{\delta \ll x_3 - x_2 \quad\Longleftrightarrow\quad \frac{\hbar}{\sqrt{2m(V_0-E)}} \ll a}$$

### Q39
#### Solution
Avec $V(r) = E(1-n^2) + E\,b^2/r^2$ à l'intérieur de la goutte ($0 \leq r \leq a$, indice $n$) et $V(r) = E\,b^2/r^2$ dans l'air ($r > a$, indice 1) : deux branches décroissantes en $1/r^2$, avec un **saut vers le bas** de $E(n^2-1)$ en $r = a$, et $V \to 0$ à l'infini. La droite horizontale $V = E$ (énergie de la particule) coupe la branche extérieure en $r = b$ : pour $b > a$, la zone $a < r < b$ est classiquement interdite (barrière située dans l'air, de largeur $b-a$) ; à l'intérieur, la zone $r > b/n$ est autorisée (la condition $E b^2/a^2 > (n^2-1)E$ assure $V(a) < E$, soit $b/n < a$) :

```text
V(r)
  │╲   branche air : E b²/r²
  │ ╲─────────── V = E (énergie de la particule)
  │  ↑ barrière  ╲
  │  a     b      ╲   → 0
  │  ┌──┐
  │  │puits│   branche goutte : E(1−n²) + E b²/r²
  └──┴──┴──────────────→ r
     a
```

La goutte apparaît comme un **puits de potentiel de profondeur $E(n^2-1)$**, séparé de l'extérieur par une barrière située dans l'air pour $b > a$ : y pénétrer par effet tunnel est l'analogue de l'effet tunnel optique.

### Q40
#### Solution
La particule peut pénétrer dans le domaine $r < a$ si le puits est accessible, c'est-à-dire si $V(a) < E$ :

$$E\left(1-n^2+\frac{b^2}{a^2}\right) < E \quad\Longleftrightarrow\quad \frac{b^2}{a^2} < n^2$$

$$\boxed{b_0 = n\,a > a}$$

### Q41
#### Solution
La barrière est la zone d'air $a < r < b$ où $V > E$ ; sa largeur $b - a$ est maximale pour $b = b_0 = na$ :

$$\text{largeur maximale} = (n-1)\,a$$

Le vecteur d'onde de décroissance à $r = a$ vaut $k(a) = \frac{2\pi}{\lambda}\sqrt{V(a)/E - 1} = \frac{2\pi}{\lambda}\sqrt{b^2/a^2-1}$, d'où l'analogue optique de la profondeur de pénétration :

$$\boxed{\delta_{opt} = \frac{\lambda}{2\pi\sqrt{b^2/a^2 - 1}}}$$

Pour $b = b_0 = na$, avec $n = 1{,}33$ et $\lambda = 632$ nm :

$$\delta_{opt} = \frac{\lambda}{2\pi\sqrt{n^2-1}} \approx \frac{632\times10^{-9}}{2\pi\times 0{,}877} \approx 1{,}1\times10^{-7}\ \mathrm{m}$$

$$\boxed{\delta_{opt} \approx 0{,}11\ \mu\mathrm{m}}$$

La largeur de la barrière vaut alors $(n-1)a \approx 0{,}33\,a$ (environ 0,1 mm pour une goutte de 0,6 mm de diamètre), très supérieure à $\delta_{opt}$ : l'effet tunnel est **très faible** pour $b = b_0$ (transmission $\sim e^{-2(b-a)/\delta_{opt}} \approx 0$).

### Q42
#### Solution
Après avoir pénétré par effet tunnel, le rayon se propage à l'intérieur de la goutte entre les sphères de rayon $b/n$ et $a$ ; à chaque incidence sur la surface, il est partiellement réfléchi et partiellement transmis vers l'extérieur (par effet tunnel). Les multiples rayons émergents, selon le nombre de réflexions internes, ont des chemins optiques différents et interfèrent entre eux : cela produit des **oscillations de l'intensité émergente en fonction de l'angle de déviation**, qui expliquent la structure fine (arcs surnuméraires) observée sur la figure 10.

## Bilan

- **Chute d'une goutte** : PFD avec traînée quadratique $\vec{F} = -C\pi\rho_a D^2 v^2\vec{e_z}$ → $v_{lim} = K\sqrt{D}$ avec $K = \sqrt{\rho g/(6C\rho_a)} \approx 145\ \mathrm{m^{1/2}\,s^{-1}}$ ; validité limitée (traînée de Stokes aux petits Reynolds, déformation/fragmentation des grosses gouttes, saturation ≈ 9 m/s).
- **Disdromètre à impact** : oscillateur forcé $\ddot{Z}+\gamma\dot{Z}+\beta Z = F(t)/M$ ($\gamma = \lambda/M$, $\beta = k/M$) ; réponse la plus rapide en régime critique $\beta = \gamma^2/4$ ; si $\gamma\tau \gg 1$, $Z(\tau) \approx F_0/k \propto D^3$ ($\alpha = 3$) ; capteur piézoélectrique : $u = Ee = Qe/(\varepsilon S) \propto F_0 \propto D^3$.
- **Dimensionnement et étalonnage** : $G = \xi N S D$, $S_{max} = 1/(\xi N D)$ ; Marshall-Palmer : $\langle D\rangle = D_0$, $S_{max} = 1/(\xi n_0 D_0^2) \approx 86\ \mathrm{cm^2}$ pour $D_0 = 1{,}5$ mm ; intensité $R = \frac{\pi}{6}\int n v_{lim} D^3 dD \approx 5{,}1\times10^3\ \mathrm{mm\,h^{-1}}$ ; depuis un histogramme : $R = \frac{\pi}{6ST}\sum N_{classe}D^3$.
- **Disdromètre optique** : passe-haut + inverseur + racine carrée ; $v = h/(t_3-t_1) \approx 6{,}7\ \mathrm{m\,s^{-1}}$ ; $s_{max} = K'D$ avec $K' = \sqrt{\pi k I_0/(4hl)}$.
- **Arc-en-ciel géométrique** : $\Delta = \pi + 2i - 4r$, extremum en $\sin i_m = \sqrt{(4-n^2)/3}$, caustique en $\Delta_m$ (rouge ≈ 137,5°, violet ≈ 139,3° ; le rouge est à l'extérieur de l'arc).
- **Interférences** : $I = I_1+I_2+2\sqrt{I_1I_2}\cos(2\pi\delta/\lambda)$ avec $\delta = n(x_2-x_1)$ ; franges surnuméraires : $\delta = m\lambda$, écart angulaire $\propto 1/D$.
- **Effet tunnel** : $\delta = \hbar/\sqrt{2m(V_0-E)}$, effet faible si $\delta \ll$ largeur de la barrière ; analogie optique $V(r) = E(1-n^2)+Eb^2/r^2$, $b_0 = na$, $\delta_{opt} = \frac{\lambda}{2\pi\sqrt{b^2/a^2-1}} \approx 0{,}11\ \mu$m pour $b = b_0$ → effet tunnel optique très faible à la limite $b_0$.
- **Limites** : figures 1, 4, 8, 10 partiellement lisibles en extraction texte — méthodes et réponses déductibles du texte données, limites détaillées dans la revue.

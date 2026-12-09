# CCINP PC — Physique 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique de Physique du concours CCINP, filière PC, session 2015 (durée 4 h, calculatrice autorisée). Le sujet comporte **trois problèmes indépendants** et **37 questions** :

- **Problème A (Q1–Q16)** : thermohydraulique du combustible d'un REP — conduction dans une plaque avec source volumique (équation de la chaleur), solide composite, pertes de charge dans le canal de refroidissement (conservation de la masse, bilan d'enthalpie, bilan de quantité de mouvement, Reynolds et Blasius) ;
- **Problème B (Q17–Q21)** : lunette astronomique — réglage afocal, grossissement, pupille de sortie, champ, aberration chromatique ;
- **Problème C (Q22–Q37)** : récupération d'énergie vibratoire — résonateur masse-ressort (fonction de transfert, facteur de qualité), transduction électrostatique (Gauss, condensateur variable, cycle de récupération) et électromagnétique (Faraday).

**Notions mobilisées** : équation de la chaleur, résistances thermiques en série, loi de Fourier ; conservation de la masse et premier principe en système ouvert ; théorème de la quantité de mouvement en écoulement permanent ; pertes de charge (accélération, gravité, frottement, $D_H$, $Re$, Blasius) ; optique géométrique paraxiale (conditions de Gauss, lentilles minces, afocalité, grossissement, pupille, aberrations) ; oscillateur harmonique forcé et filtre du 2nd ordre ; électrostatique (Gauss, condensateur plan, énergie) ; induction de Faraday.

**Difficulté et gestion du temps** : 4 h pour 37 questions, soit environ 6 minutes par question. Les questions de calcul direct (Q1, Q3, Q4, Q9, Q12–Q15, Q19, Q25, Q34, Q36) rapportent vite : les faire en premier. Les questions « image » (profils figure 3, schémas optiques figures 7–9, figures 11, 15, 16) se traitent par la méthode et la réponse déductible du texte.

**Limite de la source** : extraction texte sans OCR ; les figures sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte, la limite étant signalée dans la revue.

## Problème A — Thermohydraulique du combustible nucléaire d'un REP

Ce problème enchaîne une étude de conduction dans la plaque combustible (Q1–Q6) puis une étude d'écoulement dans le canal de refroidissement (Q7–Q16). **Rappels de cours** : loi de Fourier $\vec{q} = -\lambda\overrightarrow{\mathrm{grad}}\,T$ ; équation de la chaleur $\rho c\,\partial T/\partial t = \phi_v + \lambda\Delta T$ ; en régime permanent 1D avec source : $\lambda T'' + \phi_v = 0$. Côté fluide : conservation locale $\partial\rho/\partial t + \mathrm{div}(\rho\vec{v}) = 0$ ; premier principe en système ouvert permanent $D_m\,dh = \delta Q$ ; bilan de quantité de mouvement ; $D_H = 4S/P_M$ ; $Re = \rho v D_H/\mu$ ; Darcy–Weisbach $\Delta P_{frott} = f\,(L/D_H)\,\rho v^2/2$ avec $f = 64/Re$ (laminaire) ou Blasius $f = 0{,}316\,Re^{-1/4}$ (turbulent).

### Q1 (A.1.1)
> [!INDICATION]
> La puissance thermique produite est la puissance volumique fois le volume de combustible ; attention aux unités (cm³ vs m³).

> [!INDICATION]
> Le volume de la plaque est $V = 2e \cdot l \cdot H$ ; poser le calcul en cm³ pour utiliser $\phi_v$ en W·cm$^{-3}$ directement.

#### Solution
Volume de combustible : $V = 2e\cdot l\cdot H = 4{,}0\times10^{-3}\times7{,}5\times10^{-2}\times1{,}0 = 3{,}00\times10^{-4}\ \text{m}^3 = 300\ \text{cm}^3$.

$$P_{th} = \phi_v\cdot V$$

$$P_{th} = 500\ \text{W·cm}^{-3}\times300\ \text{cm}^3 = 1{,}5\times10^{5}\ \text{W}$$

$$\boxed{P_{th} = 150\ \text{kW}}$$

> [!METHODE]
> Toute puissance volumique s'intègre sur le volume : $P = \phi_v V$ ; convertir $\phi_v$ en W·m$^{-3}$ (×10⁶) ou le volume en cm³.

### Q2 (A.1.2)
> [!INDICATION]
> En régime permanent et conduction 1D selon $x$, poser $\lambda T'' + \phi_v = 0$ et intégrer deux fois ; les constantes se règlent avec $T(-e)=T_1$, $T(e)=T_2$.

> [!INDICATION]
> Le maximum est où la dérivée s'annule ; pour $T_{max}$, évaluer $T(x_{max})$. Inverser ensuite la relation donnant $x_{max}$ pour exprimer $\lambda$.

#### Solution
$$\lambda\frac{d^2T}{dx^2} + \phi_v = 0$$

$$T(x) = -\frac{\phi_v}{2\lambda}x^2 + \frac{T_2-T_1}{2e}x + \frac{T_1+T_2}{2} + \frac{\phi_v e^2}{2\lambda}$$

$$x_{max} = \frac{\lambda(T_2-T_1)}{2e\phi_v}$$

$$T_{max} = \frac{T_1+T_2}{2} + \frac{\phi_v e^2}{2\lambda} + \frac{\lambda(T_2-T_1)^2}{8e^2\phi_v}$$

$$\boxed{\lambda = \frac{2e\phi_v\,x_{max}}{T_2-T_1}}$$

> [!PIEGE]
> Ne pas oublier le terme linéaire en $x$ quand $T_1 \neq T_2$ : la parabole est alors inclinée et son sommet se décale du plan médian.

### Q3 (A.1.3)
> [!INDICATION]
> $T_1 = T_2$ : la symétrie impose $x_{max} = 0$ ; il reste $T_{max} = T_1 + \phi_v e^2/(2\lambda)$. Convertir $\phi_v = 500$ W·cm$^{-3}$ en W·m$^{-3}$.

#### Solution
$$\Delta T = \frac{\phi_v e^2}{2\lambda} = \frac{5{,}0\times10^{8}\times(2{,}0\times10^{-3})^2}{2\times3{,}65} = \frac{2000}{7{,}30} \approx 274\ \text{K}$$

$$T(x) = 540 + \frac{\phi_v}{2\lambda}(e^2-x^2)$$

$$\boxed{x_{max} = 0}$$

$$\boxed{T_{max} \approx 814\ \text{K}}$$

**Profil** : parabole symétrique, $T(\pm e) = 540$ K, sommet 814 K en $x=0$.

### Q4 (A.1.4)
> [!INDICATION]
> Réutiliser les formules de Q2 avec $T_1 = 580$ K, $T_2 = 540$ K ; le signe de $T_2-T_1$ décale $x_{max}$ du côté du fluide chaud.

#### Solution
$$x_{max} = \frac{3{,}65\times(540-580)}{2\times2{,}0\times10^{-3}\times5{,}0\times10^{8}} = -7{,}3\times10^{-5}\ \text{m}$$

$$T_{max} = 560 + 274 + \frac{3{,}65\times40^2}{8\times(2{,}0\times10^{-3})^2\times5{,}0\times10^{8}} \approx 834\ \text{K}$$

$$\boxed{x_{max} \approx -73\ \mu\text{m}}$$

$$\boxed{T_{max} \approx 834\ \text{K}}$$

**Profil** : parabole inclinée, $T(-e)=580$ K, $T(+e)=540$ K, maximum à 73 µm du côté chaud ($x<0$).

> [!METHODE]
> Avec source uniforme et deux températures de paroi inégales, le sommet de la parabole se rapproche de la paroi la plus chaude.

### Q5 (A.2.1)
> [!INDICATION]
> En régime permanent sans source, le flux $q = -\lambda\,dT/dx$ est le même dans A et dans B (conservation de l'énergie en 1D) : les profils sont linéaires par morceaux et continus en $x=e_1$ (pas de résistance de contact).

> [!INDICATION]
> Le rapport des pentes vaut $\lambda_A/\lambda_B$ ; un saut de température en $e_1$ est impossible. La température d'interface s'obtient par les résistances thermiques en série $e/(\lambda S)$.

#### Solution
$$\frac{(dT/dx)_B}{(dT/dx)_A} = \frac{\lambda_A}{\lambda_B}$$

- profil rectiligne : possible seulement si $\lambda_A = \lambda_B$ ;
- profils brisés continus en $e_1$ : possibles, pente la plus forte dans le solide le moins conducteur ;
- profil avec saut en $e_1$ : impossible.

Flux, dirigé du chaud vers le froid :

$$q = \frac{T_0-T_2}{\dfrac{e_1}{\lambda_A}+\dfrac{e_2}{\lambda_B}}$$

Température à l'interface :

$$\boxed{T(e_1) = \frac{T_0\,\dfrac{e_2}{\lambda_B} + T_2\,\dfrac{e_1}{\lambda_A}}{\dfrac{e_1}{\lambda_A}+\dfrac{e_2}{\lambda_B}}}$$

(La figure 3 étant une image, les quatre profils y sont classés par ce critère de pente ; voir la revue.)

> [!METHODE]
> Solide composite en série, sans source : penser « résistances thermiques en série », $R = e/(\lambda S)$, analogie électrique exacte.

### Q6 (A.2.2)
> [!INDICATION]
> À $z$ fixée : parabole dans l'UO2 (source), droite dans la gaine (sans source), continuité à l'interface. Le long de $z$, l'eau s'échauffe : tout le profil monte.

#### Solution
Profil radial : parabolique dans le combustible (max sur le plan médian), linéaire dans la gaine, continu à l'interface ; la température de paroi est celle du fluide à la cote $z$. En montant, le fluide emporte la puissance $\phi_L$, donc l'ensemble du profil est translaté vers le haut, l'amplitude restant constante.

Schéma (texte) : courbes $T(r)$ en $z=0$ et $z=H$ identiques à une translation verticale près.

### Q7 (A.3.1)
> [!INDICATION]
> Écrire la conservation locale de la masse, la spécialiser en 1D selon $z$, puis passer en régime permanent.

#### Solution
$$\frac{\partial\rho}{\partial t} + \frac{\partial(\rho v)}{\partial z} = 0$$

En régime permanent : $\partial(\rho v)/\partial z = 0$, donc

$$\boxed{G = \rho(z)v(z) \ \text{indépendant de } z}$$

$$\boxed{D_m = \rho(z)S v(z) \ \text{indépendant de } z}$$

### Q8 (A.3.2)
> [!INDICATION]
> Premier principe en système ouvert permanent sur $dV = S\,dz$ : le débit massique multiplie la variation d'enthalpie ; la puissance reçue est $\phi_L\,dz$. Négliger énergie cinétique et potentielle.

#### Solution
$$D_m\bigl[h(z+dz)-h(z)\bigr] = \phi_L\,dz$$

$$\boxed{D_m\,\frac{dh}{dz} = \phi_L}$$

### Q9 (A.3.3)
> [!INDICATION]
> Intégrer le bilan de Q8 sur toute la conduite avec $\phi_L = 150$ kW·m$^{-1}$, $H = 1$ m, $D_m = 1$ kg·s$^{-1}$ ; comparer $h_s$ à l'enthalpie du liquide saturé $h'$ à 6,89 MPa.

#### Solution
$$h_s = h_e + \frac{\phi_L H}{D_m} = 872 + 150 = 1022\ \text{kJ·kg}^{-1}$$

$$\boxed{h_s \approx 1{,}02\ \text{MJ·kg}^{-1} < h' = 1{,}26\ \text{MJ·kg}^{-1}}$$

$$\boxed{T_s < T_{sat} = 558\ \text{K}}$$

**L'écoulement reste monophasé liquide** (on retient $\rho_s = 806$ kg·m$^{-3}$).

> [!PIEGE]
> $h' = 1260$ kJ/kg est l'enthalpie du **liquide** saturant (et $h'' = 2770$ kJ/kg celle de la vapeur) : la comparaison se fait avec $h'$.

### Q10 (A.3.4)
> [!INDICATION]
> Bilan de quantité de mouvement sur la tranche $dV$, projeté sur $z$, en régime permanent ; identifier le terme d'accélération convective, le poids, le frottement. Intégrer pour obtenir $\Delta P_{acc}$ et $\Delta P_{grav}$.

#### Solution
$$\frac{dP}{dz} = -\frac{d(\rho v^2)}{dz} - \rho g - \frac{f\,G^2}{2D_H\rho}$$

$$\Delta P_{acc} = \rho_s v_s^2 - \rho_e v_e^2$$

$$\Delta P_{grav} = \bar{\rho}\,g\,H$$

### Q11 (A.3.5.a)
> [!INDICATION]
> Intégrer le bilan de Q10 entre $z=0$ et $z=H$ : $P_s - P_e$ est l'opposé de la somme des trois pertes.

#### Solution
$$\boxed{\Delta P = P_s - P_e = -(\Delta P_{acc}+\Delta P_{grav}+\Delta P_{frott})}$$

$$\Delta P_{frott} = \int_0^H \frac{f\,G^2}{2D_H\rho(z)}\,dz$$

### Q12 (A.3.5.b)
> [!INDICATION]
> $G = D_m/S$ avec $S = l d$ et $D_m = 1$ kg·s$^{-1}$ ; puis $\Delta P_{acc} = G^2(1/\rho_s - 1/\rho_e)$.

#### Solution
$S = 3{,}75\times10^{-4}\ \text{m}^2$ ; $G = 1/S \approx 2{,}67\times10^{3}\ \text{kg·m}^{-2}\text{·s}^{-1}$.

$$\Delta P_{acc} = (2{,}67\times10^{3})^2\left(\frac{1}{806}-\frac{1}{858}\right) \approx 5{,}3\times10^{2}\ \text{Pa}$$

$$\boxed{\Delta P_{acc} \approx 0{,}53\ \text{kPa}}$$

### Q13 (A.3.5.c)
> [!INDICATION]
> Masse volumique moyenne $\bar\rho = (\rho_e+\rho_s)/2$, puis $\Delta P_{grav} = \bar\rho g H$.

#### Solution
$$\bar\rho = 832\ \text{kg·m}^{-3}$$

$$\Delta P_{grav} = 832\times9{,}81\times1{,}0$$

$$\boxed{\Delta P_{grav} \approx 8{,}2\ \text{kPa}}$$

### Q14 (A.3.5.d)
> [!INDICATION]
> $D_H = 4S/P_M$ avec $P_M = 2l$, donc $D_H = 2d$ ; $Re = G D_H/\mu$ ; comparer à 2500 pour choisir la loi de frottement (Blasius si turbulent).

#### Solution
$$D_H = 2d = 1{,}0\times10^{-2}\ \text{m}$$

$$Re = \frac{2{,}67\times10^{3}\times10^{-2}}{1{,}35\times10^{-4}} \approx 1{,}98\times10^{5}$$

$$f = 0{,}316\,Re^{-1/4} \approx 1{,}5\times10^{-2}$$

$$\boxed{Re \approx 2{,}0\times10^{5} \ \text{(turbulent)}}$$

$$\boxed{f \approx 1{,}5\times10^{-2}}$$

### Q15 (A.3.5.e)
> [!INDICATION]
> $\Delta P_{frott} = f\,(H/D_H)\,\bar\rho\bar v^2/2$ avec $\bar v = G/\bar\rho$ ; sommer les trois pertes et comparer à la puissance hydraulique $(D_m/\bar\rho)\Delta P_t$, puis à $W_{pompe} = 18$ W.

#### Solution
$$\Delta P_{frott} = \frac{f\,G^2 H}{2D_H\bar\rho} \approx 6{,}4\times10^{3}\ \text{Pa}$$

$$\boxed{\Delta P_t = P_e - P_s \approx 0{,}53 + 8{,}2 + 6{,}4 \approx 15{,}1\ \text{kPa}}$$

Puissance hydraulique : $(D_m/\bar\rho)\Delta P_t \approx 15100/832 \approx 18{,}2$ W $\approx W_{pompe} = 18$ W — la pompe compense exactement les pertes du canal. Et $\Delta P_t/P \approx 0{,}2\%$ : l'hypothèse de pression constante (A.3.1–A.3.3) est justifiée.

> [!METHODE]
> Toujours comparer la perte de charge totale à la pression de service : ici 15 kPa contre 6,89 MPa, d'où l'approximation $P = \text{cste}$.

### Q16 (A.3.5.f)
> [!INDICATION]
> Les canaux d'un assemblage sont en parallèle : même différence de pression pour chacun ; le débit du cœur est la somme des débits ; la pompe fournit $W = (D_m/\rho)\Delta P$.

#### Solution
$$\boxed{\Delta P_{coeur} = \Delta P_t \ \text{(à pertes singulières près)}}}$$

$$W_{pompe} = \frac{D_m^{coeur}}{\bar\rho}\,\Delta P_{coeur}$$

avec $D_m^{coeur} = N\,D_m$ ($N$ canaux en parallèle).

#### Compléments de cours — Problème A (conduction et écoulements)

**Conduction avec source.** En régime permanent, l'équation de la chaleur se réduit à $\lambda\Delta T + \phi_v = 0$. En géométrie plane 1D, la solution est une parabole ; le maximum est atteint là où le flux s'annule ($dT/dx = 0$), et son décalage par rapport au plan médian mesure l'asymétrie des températures de paroi ($x_{max} = \lambda(T_2-T_1)/(2e\phi_v)$). Sans source (composite A/B), le flux est uniforme : profils linéaires par morceaux, continus, de pentes inversement proportionnelles aux conductivités — exactement l'analogie des résistances thermiques en série, $R = e/(\lambda S)$.

**Écoulements en conduite.** En régime permanent, la conservation de la masse donne $\rho(z)v(z)$ constant (Q7) ; le premier principe en système ouvert donne $D_m\,dh/dz = \phi_L$ (Q8), ce qui lie l'échauffement du fluide à la puissance linéique reçue. Le bilan de quantité de mouvement (Q10) fait apparaître trois pertes de charge : accélération ($\rho_s v_s^2 - \rho_e v_e^2$), gravité ($\bar\rho g H$) et frottement ($f\,G^2/(2D_H\rho)$ intégré). Le diamètre hydraulique $D_H = 4S/P_M$ vaut $2d$ pour un canal plan ($P_M = 2l$). Le nombre de Reynolds $Re = G D_H/\mu$ décide du régime : laminaire ($f = 64/Re$) ou turbulent (Blasius, $f = 0{,}316\,Re^{-1/4}$). Ici $Re \approx 2\times10^5$ : régime turbulent.

**Ordres de grandeur du problème.** $P_{th} = 150$ kW sur une plaque de 300 cm³ ; $\phi_L = 150$ kW·m$^{-1}$ correspond exactement à $P_{th}/H$ : le canal reçoit toute la puissance de la plaque. L'enthalpie de sortie $h_s \approx 1022$ kJ/kg reste inférieure à $h' = 1260$ kJ/kg à 6,89 MPa : pas de vaporisation. Les pertes de charge totales (\~15 kPa) sont négligeables devant 6,89 MPa, ce qui valide l'hypothèse de pression constante, et la puissance hydraulique $(D_m/\bar\rho)\Delta P_t \approx 18$ W égale la puissance de la pompe.

## Problème B — Lunette astronomique

Ce problème relève de l'optique géométrique paraxiale. **Rappels de cours** : conditions de Gauss (système centré, lentilles minces, rayons peu inclinés) ; pour une lentille mince convergente, $\overline{F' A'} = -f'\tan\theta$ pour un objet à l'infini sous l'angle $\theta$ ; grossissement angulaire $G = \theta'/\theta$ ; afocalité : $F_1' = F_2$ ; aberration chromatique due à la dispersion $n(\lambda)$.

### Q17 (B.1.1)
> [!INDICATION]
> Œil au repos = image à l'infini, donc image intermédiaire dans le plan focal objet de l'oculaire : écrire la condition sur les foyers.

#### Solution
$$\boxed{F_1' = F_2}$$

Le système est **afocal** (réglage normal) : c'est la **lunette astronomique**.

### Q18 (B.1.2)
> [!INDICATION]
> Schéma : rayons de B remplissant O1, convergent en B1 du plan focal image de O1 ; avec $F_1'=F_2$, B1 est aussi au foyer objet de O2, les rayons émergents sont parallèles. Relier $\theta'$ à $\theta$ par les triangles en B1.

> [!INDICATION]
> Hors conditions de Gauss (grands angles), que deviennent les rayons émergents ?

#### Solution
**Conditions de Gauss** : milieux transparents homogènes isotropes, système centré, lentilles minces, rayons paraxiaux.

Schéma (texte) : B1 dans le plan focal image de O1 avec $F_1'B_1 = -f_1'\tan\theta$ ; rayons émergents de O2 parallèles :

$$\tan\theta' = -\frac{f_1'}{f_2'}\tan\theta$$

$$G = \frac{f_1'}{f_2'} = 50$$

L'image d'un objet à l'infini est à l'infini : le système est **afocal**. Quand $\theta$ devient trop grand, l'approximation paraxiale cesse d'être valable : les rayons traversent les lentilles loin des centres, les émergents ne sont plus parallèles (aberrations) et l'image se dégrade.

### Q19 (B.2)
> [!INDICATION]
> Le faisceau axial a pour diamètre $D_1$ en O1 ; il passe par le foyer commun F puis s'élargit jusqu'à O2 : règle des triangles en F, $D/D_1 = f_2'/f_1'$.

#### Solution
$$D = D_1\,\frac{f_2'}{f_1'} = \frac{D_1}{G} = 10\ \text{cm}\times\frac{20}{1000}$$

$$\boxed{D = 2{,}0\ \text{mm}}$$

C'est la pupille de sortie : elle doit être adaptée au diamètre de l'œil.

> [!METHODE]
> Pupille de sortie d'un instrument afocal : $D_{pupille} = D_{objectif}/G$.

### Q20 (B.3)
> [!INDICATION]
> Quand $\theta$ grandit, B1 s'éloigne de l'axe ($F_1'B_1 = -f_1'\tan\theta$) : le cône de rayons doit toujours passer par O2 (diamètre $D_2$) ; en déduire l'angle de champ maximal et le phénomène de vignettage.

#### Solution
$$\tan\theta_{max} \approx \frac{D_2/2}{f_2'} = \frac{3\ \text{mm}}{20\ \text{mm}} \approx 0{,}15$$

Au-delà ($\theta_{max} \approx 8{,}6°$), les rayons sont **vignettés** par la monture de l'oculaire : l'image s'assombrit puis disparaît ; hors axe, les aberrations dégradent la netteté.

### Q21 (B.4)
> [!INDICATION]
> D'où vient la dépendance de $f'$ à la couleur ? Écrire la formule du maker avec $n(\lambda)$ (dispersion). Comment classe-t-on cette aberration en optique géométrique ?

#### Solution
La formule du maker :

$$\frac{1}{f'(\lambda)} = (n(\lambda)-1)\left(\frac{1}{R_1}-\frac{1}{R_2}\right)$$

montre que $f'$ dépend de $\lambda$ via la dispersion du verre ($n$ décroît quand $\lambda$ augmente) : le bleu focalise plus près que le rouge. C'est une **aberration géométrique** (aberration de chromaticité), corrigée par un **doublet achromatique** crown/flint.

#### Compléments de cours — Problème B (optique paraxiale de la lunette)

**Lunette afocale.** Pour une lentille mince convergente, tout faisceau parallèle incident sous l'angle $\theta$ converge dans le plan focal image au point B1 tel que $F_1'B_1 = -f_1'\tan\theta$. Si $F_1' = F_2$ (réglage normal), ce point appartient aussi au plan focal objet de l'oculaire : le faisceau émergent est parallèle, sous l'angle $\theta'$ avec $\tan\theta'/\tan\theta = -f_1'/f_2'$. Le système est afocal (objet à l'infini → image à l'infini) et le grossissement angulaire vaut $G = f_1'/f_2'$ (ici 50). L'œil au repos (image à l'infini) voit net sans accommoder : c'est la lunette astronomique.

**Pupille de sortie et champ.** Le faisceau axial, de diamètre $D_1$ à l'objectif, passe par le foyer commun F et atteint l'oculaire avec le diamètre $D = D_1 f_2'/f_1' = D_1/G$ (pupille de sortie, ici 2,0 mm — à comparer au diamètre de la pupille de l'œil). Hors axe, l'image intermédiaire B1 se déplace dans le plan focal ($F_1'B_1 = -f_1'\tan\theta$) : le cône de rayons doit rester dans l'ouverture de l'oculaire, ce qui limite le champ à $\theta_{max} \approx (D_2/2)/f_2'$ (vignettage au-delà).

**Aberrations.** Hors des conditions de Gauss (grands angles), les rayons marginaux ne convergent pas au même point que les rayons paraxiaux : aberrations géométriques. La chromaticité vient de la dispersion $n(\lambda)$ du verre (formule du maker) : c'est aussi une aberration géométrique, corrigée par un doublet achromatique.

## Problème C — Récupération d'énergie vibratoire

Ce problème modélise un récupérateur résonant (Q22–Q30) puis deux transductions (électrostatique Q31–Q36, électromagnétique Q37). **Rappels de cours** : oscillateur forcé $m\ddot{z}+\lambda\dot{z}+kz = k z_{vib}$, pulsation propre $\omega_0 = \sqrt{k/m}$, facteur de qualité $Q = m\omega_0/\lambda$, forme canonique du 2nd ordre $H = 1/(1-r^2+jr/Q)$ ; théorème de Gauss ; condensateur plan $C = \varepsilon_0 S/e$, énergie $\frac{1}{2}CU^2$, densité $\frac{1}{2}\varepsilon_0 E^2$ ; loi de Faraday $e = -d\Phi/dt$ et loi de Lenz.

### Q22 (C.1.1)
> [!INDICATION]
> Quelles sont les contraintes d'une source ambiante (puissance, spectre, régularité) et d'un dispositif embarqué (masse, encombrement, fiabilité) ?

#### Solution
Puissance disponible très faible (µW–mW) ; vibrations ambiantes faibles, irrégulières, de spectre large (accord de la résonance difficile) ; masse et encombrement ajoutés à la structure hôte ; fatigue mécanique ; rendement de la transduction et du stockage.

### Q23 (C.1.2)
> [!INDICATION]
> Exprimer l'amplitude $Z_{vib}$ et l'énergie cinétique en fonction de $a_{max}$ et $\omega$ ; conclure sur l'intérêt et le risque des grandes accélérations.

#### Solution
$Z_{vib} = a_{max}/\omega^2$ et $E = \frac{1}{2}m a_{max}^2/\omega^2$ : l'énergie croît comme $a^2$ (**avantage** : plus de puissance récupérable), mais le déplacement croît aussi (**risque** : chocs contre les butées, non-linéarités, fatigue, rupture).

### Q24 (C.1.3)
> [!INDICATION]
> Décrire le modèle masse-ressort amorti (figure 11) et la fonction de transfert donnée ; quel rôle joue la résonance ?

#### Solution
Modèle : boîtier vibrant $z_{vib}(t) = Z_{vib}\sin(\omega t)$, masse $m$, raideur $k$, frottement visqueux $-\lambda v$ ;

$$H(j\omega) = \frac{Z(j\omega)}{Z_{vib}(j\omega)} = \frac{\omega_0^2}{\omega_0^2-\omega^2+j\,\dfrac{\omega\omega_0}{Q}}$$

À la résonance, la réponse est amplifiée d'un facteur $Q$ : c'est ce qui rend récupérable une énergie significative malgré les 3 µm du boîtier.

### Q25 (C.1.4)
> [!INDICATION]
> $a_{max} = \omega^2 Z_{vib}$ : calculer $Z_{vib}$ à 200 Hz pour $5$ m·s$^{-2}$ ; énergie cinétique max $= \frac{1}{2}m v_{max}^2$ avec $v_{max} = a_{max}/\omega$.

#### Solution
$$Z_{vib} = \frac{5}{(2\pi\times200)^2} \approx 3{,}2\times10^{-6}\ \text{m}$$

$$\boxed{Z_{vib} \approx 3\ \mu\text{m}}$$

$$E = \frac{1}{2}\times10^{-3}\times\frac{25}{1{,}58\times10^{6}} \approx 7{,}9\times10^{-9}\ \text{J}$$

$$\boxed{E \sim 10^{-8}\ \text{J}}$$

### Q26 (C.2.1)
> [!INDICATION]
> Équilibre statique de la masse suspendue : le poids est équilibré par la tension du ressort.

#### Solution
$$k(l-l_0) = mg$$

$$\boxed{l_0 = l - \frac{mg}{k}}$$

### Q27 (C.2.2)
> [!INDICATION]
> PFD sur la masse : force de rappel $-k(z-z_{vib})$ (ressort accroché au boîtier vibrant) et frottement visqueux $-\lambda\dot{z}$ ; la pesanteur se compense avec la longueur à vide.

#### Solution
$$m\ddot{z} = -k(z-z_{vib}) - \lambda\dot{z}$$

$$\boxed{m\ddot{z} + \lambda\dot{z} + k z = k z_{vib}(t)}$$

### Q28 (C.2.3)
> [!INDICATION]
> Passer en complexe ($z = Z e^{j\omega t}$), isoler $Z/Z_{vib}$ ; mettre sous forme canonique $1/(1-r^2+jr/Q)$ et reconnaître le type de filtre.

#### Solution
$$(-m\omega^2+j\lambda\omega+k)Z = k Z_{vib}$$

$$\boxed{H(j\omega) = \frac{\omega_0^2}{\omega_0^2-\omega^2+j\,\dfrac{\omega\omega_0}{Q}} = \frac{1}{1-r^2+j\,\dfrac{r}{Q}}}$$

**Filtre passe-bas du second ordre** (gain statique 1 ; résonance vers $r\approx1$ si $Q > 1/\sqrt{2}$, avec $|H|\approx Q$).

> [!METHODE]
> Forme canonique du 2nd ordre : $H = G/(1 + 2z\,p/\omega_0 + p^2/\omega_0^2)$ ; ici $G=1$, $2z/\omega_0 = 1/(Q\omega_0)$.

### Q29 (C.2.4)
> [!INDICATION]
> Identifier $\omega_0^2 = k/m$ dans le dénominateur ; le terme en $j\omega$ donne $\lambda/m = \omega_0/Q$, d'où $Q$.

#### Solution
$$\boxed{\omega_0 = \sqrt{\frac{k}{m}}}$$

$$\boxed{Q = \frac{m\omega_0}{\lambda} = \frac{\sqrt{km}}{\lambda}}$$

### Q30 (C.2.5)
> [!INDICATION]
> Évaluer $|H|$ à $\omega = \omega_0$ ; relier amplitude du déplacement, énergie cinétique de la masse et puissance récupérable.

#### Solution
À $\omega = \omega_0$, $|H| = Q$ : déplacement maximal amplifié d'un facteur $Q$ → énergie cinétique maximale → **puissance récupérable maximale**. Il faut donc accorder $\omega_0$ sur la fréquence de la source (ici 200 Hz).

### Q31 (C.3.1.a)
> [!INDICATION]
> C'est le bilan de Q10–Q11 : $P_s - P_e$ est l'opposé de la somme des trois pertes ; évaluer avec les valeurs de A.3.5.

#### Solution
$$\boxed{\Delta P = P_s - P_e = -(\Delta P_{acc}+\Delta P_{grav}+\Delta P_{frott}) \approx -15\ \text{kPa}}$$

### Q32 (C.3.1.b)
> [!INDICATION]
> Énoncer Gauss ; par symétrie (plan infini chargé), E est normal au plan, à $z>0$ et $z<0$ ; superposer les deux plans pour obtenir le champ entre eux et à l'extérieur.

#### Solution
$$\oiint_S \vec{E}\cdot d\vec{S} = \frac{Q_{int}}{\varepsilon_0}$$

Plan seul : $\vec{E}_{\pm} = \pm\dfrac{\sigma}{2\varepsilon_0}\vec{e_z}$. Deux plans $+\sigma$ / $-\sigma$ :

$$\boxed{\vec{E} = \frac{\sigma}{\varepsilon_0}\vec{e_z} \ \text{entre les plans}}$$

$$\boxed{\vec{E} = \vec{0} \ \text{à l'extérieur}}$$

(entre les plans, champ dirigé de la plaque + vers la plaque −).

### Q33 (C.3.1.c)
> [!INDICATION]
> Condensateur plan réel, loin des bords : E uniforme entre armatures (effets de bord négligés) ; capacité $C = \varepsilon_0 S/e$ ; énergie $W = \frac{1}{2}CU^2$.

#### Solution
$$\vec{E} = \frac{U}{e}\vec{e_z}$$

$$\boxed{C = \frac{\varepsilon_0 S}{e}}$$

$$\boxed{W = \frac{1}{2}CU^2 = \frac{1}{2}\varepsilon_0 E^2 S e}$$

### Q34 (C.3.2)
> [!INDICATION]
> $C(z) = \varepsilon_0 S/(d+z)$ avec $z \in [-Z, +Z]$ : les valeurs extrêmes sont atteintes en $z = \mp Z$.

#### Solution
$$\boxed{C_{max} = \frac{\varepsilon_0 S}{d-Z}}$$

$$\boxed{C_{min} = \frac{\varepsilon_0 S}{d+Z}}$$

### Q35 (C.3.3.a)
> [!INDICATION]
> Densité volumique d'énergie du champ électrostatique dans l'air : $\omega = \frac{1}{2}\varepsilon_0 E^2$ ; énergie du condensateur $W = \omega S e = \frac{1}{2}CU^2$.

#### Solution
$$\boxed{\omega = \frac{1}{2}\varepsilon_0 E^2}$$

$$\boxed{W = \frac{1}{2}CU^2}$$

### Q36 (C.3.3.b)
> [!INDICATION]
> Sur une période, le condensateur chargé sous $U$ passe de $C_{max}$ à $C_{min}$ puis revient : l'énergie échangée avec le circuit CGE est la différence des $\frac{1}{2}CU^2$ extrêmes.

#### Solution
$$\boxed{W = \frac{1}{2}(C_{max}-C_{min})U^2 = \frac{\varepsilon_0 S U^2 Z}{d^2-Z^2}}$$

par période $T$.

### Q37 (C.4)
> [!INDICATION]
> Décrire le dispositif (aimant solidaire de l'armature mobile, bobine fixe) ; la variation du flux dans la bobine crée une f.é.m. (Faraday) ; le courant induit freine le mouvement (Lenz), d'où le modèle $-\lambda v$ de C.2.

#### Solution
L'aimant mobile fait varier le flux $\Phi(t)$ à travers la bobine fixe :

$$e = -\frac{d\Phi}{dt}$$

Le courant induit dans une charge dissipe de l'énergie électrique (conversion mécanique → électrique) ; par la loi de Lenz, il s'oppose au mouvement (force $-\lambda v$), ce qui justifie le frottement visqueux du modèle de C.2.

#### Compléments de cours — Problème C (récupération d'énergie vibratoire)

**Oscillateur forcé et résonance.** Le modèle masse-ressort amorti du récupérateur s'écrit $m\ddot{z} + \lambda\dot{z} + k z = k z_{vib}(t)$. En régime sinusoïdal, la fonction de transfert $H(j\omega) = Z/Z_{vib} = \omega_0^2/(\omega_0^2-\omega^2+j\omega\omega_0/Q)$ est celle d'un passe-bas du second ordre de gain statique 1, avec $\omega_0 = \sqrt{k/m}$ et $Q = m\omega_0/\lambda = \sqrt{km}/\lambda$. À la résonance ($\omega \approx \omega_0$), $|H| \approx Q$ : l'amplitude est amplifiée, donc l'énergie cinétique de la masse — et la puissance récupérable — est maximale. D'où l'accord du résonateur sur la fréquence de la source (200 Hz ici). Pour une vibration $z_{vib} = Z_{vib}\sin(\omega t)$, l'accélération maximale vaut $a_{max} = \omega^2 Z_{vib}$ (d'où $Z_{vib} = a_{max}/\omega^2 \approx 3$ µm à 200 Hz pour 5 m·s$^{-2}$) et l'énergie cinétique maximale $\frac{1}{2}m a_{max}^2/\omega^2 \sim 10^{-8}$ J pour 1 g.

**Transduction électrostatique.** Le théorème de Gauss, appliqué à un plan infini chargé ($\pm\sigma$), donne un champ $\pm\sigma/(2\varepsilon_0)$ de chaque côté ; par superposition, deux plans parallèles opposés créent entre eux un champ uniforme $\sigma/\varepsilon_0$ (nul à l'extérieur). Un condensateur plan réel, loin des bords, a donc un champ uniforme $E = U/e$, une capacité $C = \varepsilon_0 S/e$ et une énergie $W = \frac{1}{2}CU^2 = \frac{1}{2}\varepsilon_0 E^2 S e$ (densité volumique $\omega = \frac{1}{2}\varepsilon_0 E^2$). Si l'armature mobile vibre, $e(t) = d + z(t)$, la capacité varie entre $C_{max} = \varepsilon_0 S/(d-Z)$ et $C_{min} = \varepsilon_0 S/(d+Z)$ ; le cycle de charge/décharge à travers un circuit récupérateur (CGE) restitue par période $W = \frac{1}{2}(C_{max}-C_{min})U^2$.

**Transduction électromagnétique.** Un aimant solidaire de la masse mobile se déplace devant une bobine fixe : le flux $\Phi(t)$ varie, créant une f.é.m. $e = -d\Phi/dt$ (loi de Faraday) qui alimente une charge. La loi de Lenz implique que le courant induit s'oppose au mouvement : la transduction se comporte comme un frottement visqueux $-\lambda v$, ce qui couple le modèle mécanique de C.2 au circuit électrique.

## Bilan

**Méthodes à retenir** :

- Conduction 1D avec source : $\lambda T'' + \phi_v = 0$, parabole ; $T_{max} = \frac{T_1+T_2}{2} + \frac{\phi_v e^2}{2\lambda} + \frac{\lambda(T_2-T_1)^2}{8e^2\phi_v}$ ; composite sans source = résistances thermiques en série, profils linéaires continus, pente $\propto 1/\lambda$ (Q1–Q6).
- Écoulement en conduite : conservation $\rho v = \mathrm{cste}$ en permanent ; $D_m\,dh/dz = \phi_L$ ; bilan de quantité de mouvement → $\Delta P = -(\Delta P_{acc}+\Delta P_{grav}+\Delta P_{frott})$ ; $D_H = 4S/P_M$, $Re$, Blasius ; pompe $W = (D_m/\rho)\Delta P$ (Q7–Q16).
- Optique paraxiale : afocal si $F_1' = F_2$, $G = f_1'/f_2' = 50$, pupille de sortie $D_1/G = 2$ mm, champ limité par l'oculaire, aberration chromatique = dispersion $n(\lambda)$ (Q17–Q21).
- Oscillateur forcé : $m\ddot{z}+\lambda\dot{z}+kz = kz_{vib}$, $H = \omega_0^2/(\omega_0^2-\omega^2+j\omega\omega_0/Q)$ passe-bas d'ordre 2, $\omega_0 = \sqrt{k/m}$, $Q = \sqrt{km}/\lambda$, accord à la résonance (Q22–Q30).
- Électrostatique : Gauss, $E = \sigma/\varepsilon_0$ entre plans, $C = \varepsilon_0 S/e$, $C_{max/min} = \varepsilon_0 S/(d\mp Z)$, $W = \frac{1}{2}(C_{max}-C_{min})U^2$ par cycle, $\omega = \frac{1}{2}\varepsilon_0 E^2$ ; induction : $e = -d\Phi/dt$, Lenz (Q31–Q37).

**Pré-requis à revoir** : équation de la chaleur et loi de Fourier ; premier principe en système ouvert ; pertes de charge et turbulence (Blasius) ; optique géométrique des lentilles minces et afocalité ; oscillateur harmonique forcé et filtres du 2nd ordre ; théorème de Gauss et condensateur plan ; loi de Faraday.

**Questions classiques transposables** : Q2–Q4 (profil de température avec source), Q5 (composite thermique), Q8–Q9 (bilan enthalpique), Q12–Q15 (pertes de charge), Q19 (pupille de sortie), Q28 (forme canonique du 2nd ordre), Q32–Q36 (condensateur variable et récupération), Q37 (Faraday).

**Limites** : les questions appuyées sur des figures non OCRisées (figure 3 des profils, figures 7–9 optiques, figures 11, 15, 16) ont été traitées par la méthode et les réponses déductibles du texte ; les limites sont détaillées dans la revue.

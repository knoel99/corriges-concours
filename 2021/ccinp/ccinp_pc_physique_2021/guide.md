# CCINP PC — Physique 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique de Physique du concours CCINP, filière PC, session 2021 (épreuve PC2P, durée 4 h, **calculatrices autorisées**). Le sujet, intitulé « De la physique dans le vivant », est un problème de **trois parties indépendantes** (répartition indicative 30 % / 30 % / 40 %) comprenant **41 questions** :

- **Partie I — Le gecko (Q1–Q9)** : électrostatique du dipôle (potentiel, champ, énergie d'interaction dipôle–dipôle, force de Van der Waals moyenne), puis modèle de Hamaker de l'adhérence entre deux plans et application au gecko (Q8) et à son freinage sur une paroi (Q9, démarche de résolution de problème). Notions mobilisées : développement dipolaire, gradient en coordonnées sphériques, énergie potentielle d'interaction, analyse dimensionnelle, théorème de l'énergie cinétique ;
- **Partie II — Le manchot empereur (Q10–Q21)** : conduction thermique radiale en géométrie cylindrique (loi de Fourier, bilan sur une couronne, résistance thermique en série/parallèle), échanges conducto-convectif et radiatif à la surface, bilan du métabolisme. Notions mobilisées : loi de Fourier, régime stationnaire, loi de Stefan linéarisée, analogie loi d'Ohm thermique ;
- **Partie III — La feuille de lotus (Q22–Q41)** : tension superficielle (loi de Laplace, manomètre), interférométrie en lame mince (franges d'égale épaisseur, régression linéaire), écoulement de Poiseuille plan avec glissement (Navier-Stokes simplifiée, longueur de glissement, résistance hydraulique). Notions mobilisées : interférences à deux ondes, développements limités, nombre de Reynolds, conditions aux limites de Navier.

**Difficulté et gestion du temps** : 4 h pour 41 questions, soit environ 5–6 min par question en moyenne ; les trois parties sont indépendantes, on peut donc les enchaîner dans l'ordre sans risque. Les questions rapides et sûres sont les applications numériques directes (Q5, Q6, Q7, Q8, Q14, Q16–Q20, Q22–Q24, Q33, Q41) et les questions de cours (Q1, Q10–Q11, Q15, Q25, Q32). **Questions abordables à ne pas manquer** : Q2–Q4 (dipôle, formules classiques), Q12–Q13 (bilan de flux standard), Q22–Q24 (géométrie de calotte + Laplace), Q28–Q31 (interférométrie, la régression de Q31 rapporte beaucoup), Q35–Q38 (intégrations simples). La question Q9 demande une démarche de résolution de problème structurée (notations, hypothèses, calcul littéral, application numérique) : la soigner.

**Limite de la source** : extraction textuelle sans OCR ; les figures 1 à 9 sont des images sans texte. Toutes les données chiffrées nécessaires sont dans le texte (tableau 2 des rayons d'anneaux pour Q31) et les géométries utiles sont décrites ou déductibles ; aucune valeur non déductible n'est inventée.

## Partie I — Le gecko

Cette partie enchaîne l'électrostatique d'un dipôle rigide (Q1–Q6) et son application à l'adhérence du gecko (Q7–Q9). **Rappel de cours** : le potentiel d'une charge ponctuelle q située en S vaut $V(M) = \frac{q}{4\pi\varepsilon_0 SM}$ ; dans l'approximation dipolaire ($r \gg a$), le potentiel d'un dipôle $\vec{p}$ en O vaut $V(M) = \frac{\vec{p}\cdot\vec{u_r}}{4\pi\varepsilon_0 r^2}$, et $\vec{E} = -\overrightarrow{\mathrm{grad}}\,V$. L'énergie d'interaction d'un dipôle $\vec{p_2}$ placé dans un champ extérieur $\vec{E_1}$ est $\mathcal{E}_{12} = -\vec{p_2}\cdot\vec{E_1}$, et le couple subi vaut $\vec{\Gamma} = \vec{p_2}\wedge\vec{E_1}$.

**I.1 — Interactions entre molécules polaires.**

### Q1
> [!INDICATION]
> « Polaire » renvoie à la polarité de la liaison : comparer les électronégativités des deux atomes de HCl.

> [!INDICATION]
> Le moment dipolaire va de la charge négative vers la charge positive ; l'exprimer avec q et la distance a = PN.

#### Solution
Dans HCl, la liaison H–Cl est covalente polarisée : le chlore, plus électronégatif que l'hydrogène, attire le doublet de liaison. La molécule porte une charge partielle +δ sur H et −δ sur Cl : les barycentres des charges positives et négatives sont distincts, d'où un **moment dipolaire permanent**.

Avec +q en P et −q en N, distantes de a = PN :

$$\boxed{\vec{p_1} = q\,\overrightarrow{NP} = qa\,\vec{u_z} \qquad (p_1 = qa)}$$

### Q2
> [!INDICATION]
> Écrire V(M) comme la somme des potentiels créés par les deux charges, puis faire un développement limité en a/r.

> [!INDICATION]
> Quelle condition sur r devant a permet de négliger les termes d'ordre supérieur ? C'est l'approximation dipolaire.

#### Solution
$V_1(M) = \frac{q}{4\pi\varepsilon_0}\left(\frac{1}{MP} - \frac{1}{MN}\right)$. Dans l'**approximation dipolaire** $r \gg a$, au premier ordre en $a/r$ :

$$V_1(M) = \frac{\vec{p_1}\cdot\vec{u_r}}{4\pi\varepsilon_0 r^2}$$

En coordonnées sphériques, $\vec{p_1}\cdot\vec{u_r} = p_1\cos\theta$ :

$$\boxed{V_1(M) = \frac{p_1\cos\theta}{4\pi\varepsilon_0 r^2}}$$

### Q3
> [!INDICATION]
> Le champ dérive du potentiel : $\vec{E_1} = -\overrightarrow{\mathrm{grad}}\,V_1$. Utiliser la formule du gradient en coordonnées sphériques donnée dans les données de l'énoncé.

> [!INDICATION]
> Il n'y a pas de dépendance en φ (symétrie de révolution) : seules les composantes selon $\vec{u_r}$ et $\vec{u_\theta}$ sont non nulles.

#### Solution
$\overrightarrow{\mathrm{grad}}\,U = \frac{\partial U}{\partial r}\vec{u_r} + \frac{1}{r}\frac{\partial U}{\partial\theta}\vec{u_\theta}$ (pas de terme en $\vec{u_\phi}$ par symétrie) :

$$E_{1r} = -\frac{\partial V_1}{\partial r} = \frac{2p_1\cos\theta}{4\pi\varepsilon_0 r^3}$$

$$E_{1\theta} = -\frac{1}{r}\frac{\partial V_1}{\partial\theta} = \frac{p_1\sin\theta}{4\pi\varepsilon_0 r^3}$$

$$\boxed{\vec{E_1}(M) = \frac{p_1}{4\pi\varepsilon_0 r^3}\left(2\cos\theta\,\vec{u_r} + \sin\theta\,\vec{u_\theta}\right)}$$

> [!METHODE]
> Champ d'un dipôle : toujours passer par le potentiel (scalaire) puis dériver, plutôt que de sommer les champs des deux charges — le calcul est bien plus court en $r \gg a$.

### Q4
> [!INDICATION]
> En θ = 0, quelle est la direction de $\vec{E_1}(M)$ ? Le couple $\vec{p_2}\wedge\vec{E_1}$ fait tourner $\vec{p_2}$ vers quelle orientation ?

> [!INDICATION]
> L'équilibre stable est le minimum de l'énergie $\mathcal{E}_{12} = -\vec{p_2}\cdot\vec{E_1}$ : discuter selon l'angle α.

#### Solution
En $\theta = 0$ : $\vec{E_1}(M) = \frac{2p_1}{4\pi\varepsilon_0 r^3}\vec{u_z}$, porté par l'axe. Le couple $\vec{\Gamma} = \vec{p_2}\wedge\vec{E_1}$ ramène $\vec{p_2}$ vers l'alignement avec $\vec{E_1}$ (α → 0). L'énergie $\mathcal{E}_{12} = -p_2 E_1\cos\alpha$ est minimale pour α = 0 :

$$\boxed{\text{À l'équilibre stable, } \vec{p_2} \text{ est aligné avec } \vec{E_1} \text{ (} \alpha = 0 \text{), même sens}}$$

### Q5
> [!INDICATION]
> Utiliser $\mathcal{E}_{12} = -\vec{p_2}\cdot\vec{E_1}(M)$ avec le champ de Q3 évalué en θ = 0, pour des moments alignés.

> [!INDICATION]
> Convertir p = 1 D en C·m avec la définition du debye donnée dans les données, puis comparer à $k_BT$ à T = 293 K.

#### Solution
Moments alignés sur l'axe :

$$\mathcal{E}_{12} = -\vec{p_2}\cdot\vec{E_1}(M) = -\frac{2p^2}{4\pi\varepsilon_0 r^3}$$

Avec $p = 3{,}33\times10^{-30}$ C·m et $r = 5\times10^{-10}$ m :

$$\mathcal{E}_{12} = -\frac{2\times(3{,}33\times10^{-30})^2}{4\pi\times8{,}85\times10^{-12}\times(5\times10^{-10})^3} \approx -1{,}6\times10^{-21}\ \text{J}$$

$$k_BT = 1{,}38\times10^{-23}\times293 \approx 4{,}0\times10^{-21}\ \text{J}$$

$$\boxed{\frac{|\mathcal{E}_{12}|}{k_BT} \approx 0{,}4}$$

**Conclusion** : même ordre de grandeur que l'agitation thermique (un peu inférieure) — l'alignement est favorisé mais les orientations fluctuent à température ambiante.

> [!PIEGE]
> Ne pas conclure que l'interaction domine : à $|\mathcal{E}_{12}| < k_BT$, ce sont les fluctuations thermiques qui commandent en moyenne les orientations (c'est le point de départ de Q6).

### Q6
> [!INDICATION]
> Pour la force : $\vec{F}_{1/2} = -\overrightarrow{\mathrm{grad}}\,\mathcal{E}_{12}$ avec $\mathcal{E}_{12} = -C_K/r^6$ qui ne dépend que de r ; dériver par rapport à r. Le signe de $C_K$ dit si la force est attractive ou répulsive.

> [!INDICATION]
> Pour $C_K$ : repartir de la formule donnée, avec p en C·m (1 D = 3,33×10⁻³⁰ C·m), ε₀ = 8,85×10⁻¹² F·m⁻¹ et k_BT ≈ 4,0×10⁻²¹ J.

#### Solution
$$C_K = \frac{1}{k_BT}\left(\frac{p^2}{2\pi\varepsilon_0}\right)^2 = \frac{1}{4{,}04\times10^{-21}}\left(\frac{1{,}11\times10^{-59}}{5{,}56\times10^{-11}}\right)^2 \approx 9{,}8\times10^{-78}\ \text{J·m}^6$$

$$\boxed{C_K \sim 10^{-77}\ \text{J·m}^6}$$

Force :

$$\vec{F}_{1/2} = -\overrightarrow{\mathrm{grad}}\,\mathcal{E}_{12} = -\frac{d\mathcal{E}_{12}}{dr}\vec{u_r}$$

$$\boxed{\vec{F}_{1/2} = -\frac{6C_K}{r^7}\vec{u_r}}$$

$C_K > 0$ : la force est selon $-\vec{u_r}$, vers l'autre molécule → **attractive**.

> [!METHODE]
> Une énergie potentielle radiale $\mathcal{E}(r)$ donne une force radiale $F_r = -d\mathcal{E}/dr$ ; le signe de $F_r$ (par rapport à $\vec{u_r}$) indique attraction ($F_r<0$) ou répulsion ($F_r>0$).

**I.2 — Calcul de la force d'adhérence du gecko au plafond.**

### Q7
> [!INDICATION]
> f(D) est une force par unité de surface : écrire l'analyse dimensionnelle de $f = A/(6\pi D^3)$.

#### Solution
$[f] = \mathrm{N\cdot m^{-2}}$, donc :

$$[A] = [f]\,[D^3] = \mathrm{N\cdot m^{-2}\cdot m^3} = \mathrm{N\cdot m}$$

$$\boxed{A \text{ est homogène à une énergie (joule)}}$$

### Q8
> [!INDICATION]
> Chaîne de calcul : force surfacique f(D) → force par spatule (aire d'un carré de côté 0,2 μm) → force par sétule (× 500 spatules) → nombre de sétules pour équilibrer le poids mg → pourcentage sur les 6 millions de sétules.

> [!INDICATION]
> Comparer le pourcentage obtenu (ordre de grandeur) aux 0,04 % mesurés par Autumn, et discuter la marge de sécurité réelle du gecko.

#### Solution
Poids : $mg = 0{,}050\times9{,}81 \approx 0{,}49$ N. Force surfacique à $D = 1$ nm, $A = 10^{-19}$ J :

$$f(D) = \frac{A}{6\pi D^3} = \frac{10^{-19}}{6\pi\times10^{-27}} \approx 5{,}3\times10^{6}\ \text{N·m}^{-2}$$

Aire d'une spatule : $s = (2\times10^{-7})^2 = 4\times10^{-14}$ m².

$$f_{\text{spatule}} = f(D)\,s \approx 2{,}1\times10^{-7}\ \text{N} \quad\Rightarrow\quad f_{\text{sétule}} = 500\,f_{\text{spatule}} \approx 1{,}06\times10^{-4}\ \text{N}$$

$$N_{\text{nécessaires}} = \frac{mg}{f_{\text{sétule}}} \approx \frac{0{,}49}{1{,}06\times10^{-4}} \approx 4{,}6\times10^{3}$$

$$\boxed{\frac{N_{\text{nécessaires}}}{6\times10^{6}} \approx 7{,}7\times10^{-4} \approx 0{,}08\ \%}$$

Même ordre de grandeur (10⁻² %) que les 0,04 % mesurés : **oui, l'adhérence du gecko est bien imputable aux forces de Van der Waals**. Le gecko mobilise bien plus de sétules que le minimum statique : marge de sécurité pour les efforts dynamiques (courses à plusieurs m/s, chocs), surfaces réelles rugueuses, et possibilité de se détacher/rattacher à volonté.

### Q9
> [!INDICATION]
> Démarche de résolution de problème : définir les notations (m, h, F), poser les hypothèses (chute libre, force de cisaillement constante égale à 50 % de 10 N), mener le calcul littéral (vitesse après la chute par le TEC ou l'énergie, puis distance de freinage par le TEC), conclure par l'application numérique.

> [!INDICATION]
> Pendant le freinage le long du mur vertical, deux forces verticales agissent : le poids (dans le sens du mouvement) et le cisaillement (en sens inverse).

#### Solution
**Notations** : $m = 50$ g, $h = 10$ cm, $F = 0{,}5\times10 = 5$ N. **Hypothèses** : chute libre sans frottement ; cisaillement constant pendant le glissement.

Vitesse à la prise de contact :

$$v = \sqrt{2gh} = \sqrt{2\times9{,}81\times0{,}10} \approx 1{,}4\ \text{m·s}^{-1}$$

TEC sur la distance de freinage $d$ : $(mg - F)d = -\frac{1}{2}mv^2 = -mgh$, donc

$$d = \frac{mgh}{F - mg} = \frac{0{,}050\times9{,}81\times0{,}10}{5 - 0{,}49} \approx 1{,}1\times10^{-2}\ \text{m}$$

$$\boxed{d \approx 1\ \text{cm}}$$

(En négligeant le poids devant F : $d = mgh/F \approx 9{,}8$ mm — même ordre de grandeur.)

> [!METHODE]
> Question « résolution de problème » : le barème récompense la démarche (notations, hypothèses explicites, calcul littéral mené à bout) autant que le résultat numérique.

#### Compléments de cours — Partie I (dipôle et forces de Van der Waals)

**Dipôle électrique.** Deux charges +q et −q en P et N, distantes de a, forment un dipôle de moment $\vec{p} = q\overrightarrow{NP}$. À grande distance ($r \gg a$) : $V(M) = \frac{\vec{p}\cdot\vec{u_r}}{4\pi\varepsilon_0 r^2}$ et $\vec{E}(M) = \frac{1}{4\pi\varepsilon_0 r^3}\left[3(\vec{p}\cdot\vec{u_r})\vec{u_r} - \vec{p}\right]$, soit en polaires $\vec{E} = \frac{p}{4\pi\varepsilon_0 r^3}(2\cos\theta\,\vec{u_r} + \sin\theta\,\vec{u_\theta})$ (Q2–Q3).

**Énergie et couple d'un dipôle dans un champ extérieur.** $\mathcal{E} = -\vec{p}\cdot\vec{E}$, $\vec{\Gamma} = \vec{p}\wedge\vec{E}$ : le couple aligne le dipôle sur le champ ; l'alignement est l'équilibre stable (Q4). Deux dipôles alignés sur leur axe, à distance r : $\mathcal{E}_{12} = -\frac{2p^2}{4\pi\varepsilon_0 r^3}$ (Q5).

**Interaction moyenne de Keesom.** À température finie, les orientations fluctuent ; l'énergie moyenne vaut $\mathcal{E}_{12} = -\frac{C_K}{r^6}$ avec $C_K = \frac{1}{k_BT}\left(\frac{p^2}{2\pi\varepsilon_0}\right)^2$, et la force associée $\vec{F} = -\frac{6C_K}{r^7}\vec{u_r}$ est attractive (Q6) : c'est une interaction de Van der Waals en $1/r^7$. Ordre de grandeur pour p = 1 D à T = 293 K : $C_K \sim 10^{-77}$ J·m⁶.

**Modèle de Hamaker.** Entre deux plans infinis séparés de D, la résultante des interactions de Van der Waals donne une force surfacique $f(D) = \frac{A}{6\pi D^3}$, où la constante de Hamaker A (homogène à une énergie, Q7) dépend des milieux et des densités moléculaires. Application (Q8) : une spatule carrée de 0,2 μm à D = 1 nm supporte ≈ 2×10⁻⁷ N avec A = 10⁻¹⁹ J ; il faut ≈ 0,08 % des sétules du gecko pour porter son poids, cohérent avec les 0,04 % mesurés expérimentalement.

## Partie II — Le manchot empereur

Cette partie construit la résistance thermique d'un cylindre creux (Q10–Q13), l'applique au manchot multicouche (Q14–Q20) et discute la thermorégulation sociale (Q21). **Rappel de cours** : loi de Fourier $\vec{j}_{th} = -\lambda\overrightarrow{\mathrm{grad}}\,T$ ; en régime stationnaire sans source, le flux thermique se conserve dans un tube de flux ; la résistance thermique $R_{th} = \Delta T/\Phi$ (K/W) s'associe en série quand le même flux traverse les milieux, en parallèle quand la même différence de température s'applique (les conductances $1/R_{th}$ s'ajoutent en parallèle). Loi de Stefan : un corps noir à T émet une puissance surfacique $\sigma T^4$ ; linéarisée entre deux températures proches, le flux radiatif surfacique net vaut $\phi_r \approx 4\sigma T_e^3(T_p - T_e)$.

**II.1 — Généralités.**

### Q10
> [!INDICATION]
> $\vec{j}_{th}$ est une densité de courant : sa norme est un débit de puissance par unité de surface. Préciser l'orientation de la surface considérée.

#### Solution
$\lVert\vec{j}_{th}\rVert$ est la **puissance thermique traversant par unité de temps l'unité de surface perpendiculaire au flux** (densité surfacique de flux thermique) :

$$\boxed{\lVert\vec{j}_{th}\rVert \text{ en } \mathrm{W\cdot m^{-2}}}$$

### Q11
> [!INDICATION]
> C'est la loi de Fourier. Avec T = T(ρ), appliquer la formule du gradient en coordonnées cylindriques donnée dans l'énoncé. Le signe moins se justifie par le sens spontané du transfert (des chauds vers les froids).

#### Solution
$$\boxed{\vec{j}_{th} = -\lambda\frac{dT}{d\rho}\vec{u_\rho}}$$

Le signe moins traduit le second principe : la chaleur va des températures élevées vers les températures basses, dans le sens opposé à $\overrightarrow{\mathrm{grad}}\,T$.

### Q12
> [!INDICATION]
> Bilan sur la couronne [ρ, ρ+dρ] entre t et t+dt : en régime stationnaire, énergie interne constante → flux entrant = flux sortant, donc Φ(ρ) = j(ρ)·2πρℓ est constant.

> [!INDICATION]
> En déduire dT/dρ, intégrer une première fois entre R1 et R2 pour exprimer Φ, une seconde fois entre R1 et ρ pour obtenir T(ρ).

#### Solution
Conservation du flux : $\Phi = -\lambda\frac{dT}{d\rho}2\pi\rho\ell = \text{constante}$, d'où

$$\frac{dT}{d\rho} = -\frac{\Phi}{2\pi\lambda\ell}\frac{1}{\rho}$$

$$T(\rho) - T_1 = -\frac{\Phi}{2\pi\lambda\ell}\ln\frac{\rho}{R_1}$$

Entre $R_1$ et $R_2$ : $T_2 - T_1 = -\frac{\Phi}{2\pi\lambda\ell}\ln\frac{R_2}{R_1}$. En reportant :

$$\boxed{T(\rho) = \frac{T_1 - T_2}{\ln(R_1/R_2)}\ln\frac{\rho}{R_1} + T_1}$$

> [!METHODE]
> Conduction radiale en cylindrique (ou sphérique) : le flux se conserve → j ∝ 1/ρ (cylindre) → T logarithmique. Le profil linéaire en cartésien devient logarithmique en cylindrique à cause du facteur de surface 2πρℓ.

### Q13
> [!INDICATION]
> Par analogie avec la loi d'Ohm (différence de potentiel / courant), définir R_th = (T1 − T2)/Φ et lire le résultat de Q12.

#### Solution
$$R_{th} = \frac{T_1 - T_2}{\Phi}$$

$$\boxed{R_{th} = \frac{1}{2\pi\lambda\ell}\ln\frac{R_2}{R_1}}$$

(unité : K/W).

### Q14
> [!INDICATION]
> Manchot d'eau : volume = masse / masse volumique ; puis V = πR²ℓ avec ℓ = 1,2 m.

#### Solution
$$V = \frac{m}{\rho_e} = \frac{30}{10^{3}} = 3{,}0\times10^{-2}\ \text{m}^3$$

$$R = \sqrt{\frac{V}{\pi\ell}} = \sqrt{\frac{3{,}0\times10^{-2}}{\pi\times1{,}2}} \approx 8{,}9\times10^{-2}\ \text{m}$$

$$\boxed{R \approx 9\ \text{cm} \sim 10\ \text{cm}}$$

**II.2 — Détermination du métabolisme d'un manchot.**

### Q15
> [!INDICATION]
> Régime stationnaire = énergie interne constante : faire le bilan de puissance du manchot.

#### Solution
$$\boxed{\Phi_{th} = \Pi_m}$$

### Q16
> [!INDICATION]
> Les trois couches sont traversées par le même flux radial : association en série. Appliquer le résultat de Q13 à chaque couche, avec les rayons successifs 0,10 → 0,12 → 0,13 → 0,15 m.

> [!INDICATION]
> Sommer les trois résistances et faire l'application numérique (λ_g = 0,20, λ_a = 0,026, λ_p = 0,035 W·m⁻¹·K⁻¹, ℓ = 1,2 m).

#### Solution
Série :

$$R_{th,1} = \sum_i \frac{\ln(R_{i+1}/R_i)}{2\pi\lambda_i\ell}$$

$$R_{th,g} = \frac{\ln(0{,}12/0{,}10)}{2\pi\times0{,}20\times1{,}2} \approx 0{,}121\ \text{K/W}$$

$$R_{th,a} = \frac{\ln(0{,}13/0{,}12)}{2\pi\times0{,}026\times1{,}2} \approx 0{,}408\ \text{K/W}$$

$$R_{th,p} = \frac{\ln(0{,}15/0{,}13)}{2\pi\times0{,}035\times1{,}2} \approx 0{,}542\ \text{K/W}$$

$$\boxed{R_{th,1} \approx 1{,}07\ \text{K/W}}$$

> [!PIEGE]
> Ne pas moyenner les conductivités ni sommer les épaisseurs : en géométrie cylindrique, chaque couche contribue par un logarithme de rapport de rayons, pas par e/λ.

### Q17
> [!INDICATION]
> Le flux total est la densité de courant fois la surface : Φ_cc = h(T_p − T_e)S. En déduire R_th,cc = (T_p − T_e)/Φ_cc.

#### Solution
$$\boxed{R_{th,cc} = \frac{1}{hS}}$$

### Q18
> [!INDICATION]
> Même démarche avec le flux radiatif surfacique φ_r ≈ 4σT_e³(T_p − T_e) : Φ_r = φ_r S, puis R_r = (T_p − T_e)/Φ_r.

#### Solution
$$\boxed{R_r = \frac{1}{4\sigma T_e^3 S}}$$

### Q19
> [!INDICATION]
> Convection et rayonnement ont lieu entre les mêmes températures T_p et T_e : association en parallèle, les conductances s'ajoutent.

> [!INDICATION]
> Application numérique : S = 2πRℓ ≈ 0,754 m², T_e = 256 K, h = 5,7 + 3,5V avec V = 5,0 m·s⁻¹.

#### Solution
$$\frac{1}{R_{th,2}} = \frac{1}{R_{th,cc}} + \frac{1}{R_r} = hS + 4\sigma T_e^3 S$$

$$\boxed{R_{th,2} = \frac{1}{S(h+4\sigma T_e^3)}}$$

Avec $S \approx 0{,}754$ m², $h = 23{,}2$ W·m⁻²·K⁻¹, $4\sigma T_e^3 = 4\times5{,}67\times10^{-8}\times256^3 \approx 3{,}8$ W·m⁻²·K⁻¹ :

$$R_{th,2} = \frac{1}{0{,}754\times27{,}0} \approx 4{,}9\times10^{-2}\ \text{K/W}$$

$$\boxed{R_{th,2} \approx 0{,}049\ \text{K/W}}$$

### Q20
> [!INDICATION]
> Le flux traverse d'abord les couches (R_th,1) puis l'interface avec l'air (R_th,2) : série. Puis Π_m = (T_i − T_e)/R_th,tot.

#### Solution
$$R_{th,tot} = R_{th,1} + R_{th,2} \approx 1{,}07 + 0{,}049 \approx 1{,}12\ \text{K/W}$$

$$\Pi_m = \frac{T_i - T_e}{R_{th,tot}} = \frac{54{,}7}{1{,}12} \approx 49\ \text{W}$$

$$\boxed{\Pi_m \approx 50\ \text{W}}$$

### Q21
> [!INDICATION]
> Comparer les ≈ 50 W du modèle aux trois valeurs mesurées (85, 52, 43 W) ; le modèle néglige quels effets (bases du cylindre, géométrie réelle) ?

> [!INDICATION]
> Pourquoi un grand groupe réduit-il les pertes : quelle partie de la surface est à l'abri du vent, et que devient le coefficient d'échange effectif ?

#### Solution
Le modèle (≈ 50 W) donne le bon ordre de grandeur mais sous-estime le manchot isolé (85 W) — il néglige les effets de bord (les deux bases du cylindre) et la géométrie réelle. En groupe compact, chaque individu a une partie de sa surface **à l'abri du vent** : la surface d'échange effective et le coefficient h effectif diminuent, donc les pertes baissent et le métabolisme nécessaire aussi (43 W en grands groupes &lt; 52 W en petits groupes &lt; 85 W isolé).

#### Compléments de cours — Partie II (conduction thermique et échanges de surface)

**Loi de Fourier et bilan en stationnaire.** $\vec{j}_{th} = -\lambda\overrightarrow{\mathrm{grad}}\,T$ (Q11) ; en régime permanent sans source, la divergence de $\vec{j}_{th}$ est nulle, donc le flux $\Phi = \iint \vec{j}_{th}\cdot d\vec{S}$ se conserve le long d'un tube de flux. En géométrie cylindrique (Q12) : $\Phi = -\lambda\frac{dT}{d\rho}2\pi\rho\ell = \text{cte}$, d'où $T(\rho)$ logarithmique et $R_{th} = \frac{\ln(R_2/R_1)}{2\pi\lambda\ell}$ (Q13). En cartésien (paroi plane d'épaisseur e) : $R_{th} = \frac{e}{\lambda S}$.

**Associations de résistances thermiques.** Même flux qui traverse → série ($R = \sum R_i$, Q16, Q20) ; même différence de température aux bornes → parallèle ($\frac{1}{R} = \sum \frac{1}{R_i}$, Q19).

**Échanges de surface.** Conducto-convection (loi de Newton) : $\vec{j} = h(T_p - T_e)\vec{u_n}$, d'où $R_{cc} = \frac{1}{hS}$ (Q17). Rayonnement entre corps noirs proches : $\phi_r \approx 4\sigma T_e^3(T_p - T_e)$, d'où $R_r = \frac{1}{4\sigma T_e^3 S}$ (Q18). Les deux effets coexistent en parallèle (Q19).

**Bilan du manchot (Q20).** $R_{th,tot} = R_{th,1} + R_{th,2} \approx 1{,}12$ K/W ; $\Pi_m = \frac{\Delta T}{R_{th,tot}} = \frac{54{,}7}{1{,}12} \approx 49$ W, conforme à l'ordre de grandeur annoncé de 50 W. La couche d'air du duvet domine la résistance (0,408 K/W sur 1,07 K/W) : c'est elle qui isole le mieux.

## Partie III — La feuille de lotus

Cette partie enchaîne trois mesures (tension superficielle par bulle, Q22–Q24 ; angle de contact par interférométrie, Q25–Q31) et une étude d'écoulement avec glissement (Q32–Q41). **Rappel de cours** : loi de Laplace pour une bulle (deux interfaces) $\Delta P = \frac{4\gamma}{R}$ ; manomètre à liquide : $\Delta P = \rho g h$ ; interférences à deux ondes : différence de marche δ, ordre d'interférences $p = \delta/\lambda_0$, frange brillante si p est entier ; équation de Navier-Stokes $\rho(\vec{v}\cdot\overrightarrow{\mathrm{grad}})\vec{v} = -\overrightarrow{\mathrm{grad}}\,P + \eta\Delta\vec{v}$ ; nombre de Reynolds $Re = \rho V L/\eta$ (inertie / visqueux) ; écoulement parallèle $v_x(z)$ : le terme convectif est nul identiquement.

**III.1 — Mesure d'une tension superficielle.**

### Q22
> [!INDICATION]
> La bulle est une portion de sphère de rayon R posée sur un cercle d'ouverture de rayon a ; la hauteur de la calotte est b. Écrire la relation de Pythagore entre a, R−b et R.

#### Solution
Le cercle d'ouverture appartient à la sphère : $a^2 + (R-b)^2 = R^2$, soit $a^2 = 2Rb - b^2$ :

$$\boxed{R = \frac{a^2+b^2}{2b}}$$

### Q23
> [!INDICATION]
> Un manomètre à eau mesure une différence de pression par la dénivellation h : écrire l'hydrostatique dans les deux branches.

#### Solution
$$\boxed{\Delta P = \rho_e\,g\,h}$$

### Q24
> [!INDICATION]
> Combiner la loi de Laplace $\Delta P = 4\gamma/R$ avec Q22 et Q23 pour exprimer γ, puis appliquer numériquement avec b = 2a = 2,0 mm et h = 9,0 mm.

> [!INDICATION]
> Comparer à γ_e = 0,073 N·m⁻¹ et interpréter : quel rôle joue le savon ?

#### Solution
$$\gamma = \frac{R\Delta P}{4} = \frac{\rho_e g h(a^2+b^2)}{8b}$$

$$\gamma = \frac{10^{3}\times9{,}81\times9{,}0\times10^{-3}\times5\times10^{-6}}{1{,}6\times10^{-2}} \approx 2{,}8\times10^{-2}\ \text{N·m}^{-1}$$

$$\boxed{\gamma \approx 0{,}028\ \text{N·m}^{-1}}$$

Environ 2,6 fois moins que $\gamma_e = 0{,}073$ N·m⁻¹ : **le savon (tensioactif) abaisse fortement la tension superficielle**.

> [!PIEGE]
> La loi de Laplace d'une bulle comporte 4γ/R (deux interfaces liquide/air), pas 2γ/R (goutte, une interface).

**III.2 — Mesure d'un angle de contact.**

### Q25
> [!INDICATION]
> La différence de marche entre les deux rayons réfléchis en P ne dépend que de l'épaisseur e(r) : les points de même épaisseur donnent la même intensité. Quelle est la forme des lieux à e constant (symétrie de révolution) ?

#### Solution
La différence de marche en P ne dépend que de e(r) : d'où le nom de **franges d'égale épaisseur**. Par symétrie de révolution autour de $(O,\vec{u_z})$, e ne dépend que de r : les franges sont des **cercles centrés sur l'axe**.

### Q26
> [!INDICATION]
> Où se coupent les deux rayons réfléchis (en P et en I) ? La goutte est mince : les franges sont localisées au voisinage de quel plan ? Quel instrument image ce plan ?

#### Solution
Les deux rayons quasi parallèles se coupent au voisinage du **plan du substrat** : les franges y sont localisées. On les observe avec un **microscope focalisé sur le substrat** (ou en imageant ce plan sur écran/caméra).

### Q27
> [!INDICATION]
> P appartient à la sphère de centre O et de rayon R. Exprimer la cote de P au-dessus du substrat ; utiliser la ligne de contact (r = d/2, e = 0) pour situer O.

#### Solution
Ligne de contact : $d/2 = R\sin\theta_E$, donc O est à la profondeur $R\cos\theta_E$ sous le substrat. La cote de P (distance r de l'axe) vaut :

$$\boxed{e(r) = \sqrt{R^2 - r^2} - R\cos\theta_E}$$

### Q28
> [!INDICATION]
> De d/2 = R sin θ_E, exprimer R. Puis développer e(r) à l'ordre 2 en θ_E et au premier ordre en r²/R².

> [!INDICATION]
> DL utiles : cos θ_E ≈ 1 − θ_E²/2, √(R²−r²) ≈ R − r²/(2R), et R ≈ d/(2θ_E) puisque θ_E est petit.

#### Solution
$$R = \frac{d}{2\sin\theta_E} \approx \frac{d}{2\theta_E}$$

$$e(r) \approx R - \frac{r^2}{2R} - R\left(1-\frac{\theta_E^2}{2}\right) = \frac{R\theta_E^2}{2} - \frac{r^2}{2R}$$

Avec $\frac{R\theta_E^2}{2} \approx \frac{d\theta_E}{4}$ et $\frac{r^2}{2R} \approx \frac{r^2\theta_E}{d}$ :

$$\boxed{e(r) \approx \frac{d\theta_E}{4}\left(1 - \frac{4r^2}{d^2}\right)}$$

### Q29
> [!INDICATION]
> Aller-retour dans la goutte d'indice n_λ : δ(r) = 2n_λ e(r). L'ordre d'interférences est p = δ/λ_0 (λ_0 dans le vide).

#### Solution
$$\delta(r) = 2n_\lambda e(r)$$

$$\boxed{p(r) = \frac{2n_\lambda e(r)}{\lambda_0} = \frac{n_\lambda d\theta_E}{2\lambda_0}\left(1-\frac{4r^2}{d^2}\right)}$$

### Q30
> [!INDICATION]
> p(r) décroît avec r. p(0) = p_0 + ε : quelles valeurs entières de p rencontre-t-on en partant du centre ? Le m-ième anneau brillant correspond à la m-ième valeur entière rencontrée.

#### Solution
Anneau brillant = p entier. En partant du centre ($p = p_0+\varepsilon$), les valeurs entières décroissantes sont $p_0, p_0-1, \dots$ : le m-ième anneau brillant vérifie

$$\boxed{p(r_m) = p_0 - m + 1}$$

p atteint 0 au bord ($r = d/2$) : les entiers rencontrés sont $p_0, \dots, 1$, soit

$$\boxed{N = p_0 \text{ anneaux brillants}}$$

### Q31
> [!INDICATION]
> Écrire p(r_m) = A(1 − 4r_m²/d²) = p_0 − m + 1 avec A = n_λ d θ_E/(2λ_0) : en déduire que r_m² est affine en m. Quelle est la pente du graphe r_m² = f(m) ?

> [!INDICATION]
> Faire la régression linéaire sur le tableau 2 (r_m en μm pour m = 1…6), en déduire A puis θ_E = 2λ_0 A/(n_λ d), avec n_λ = 1,4, d = 174 μm, λ_0 = 658 nm.

#### Solution
De $p(r_m) = A(1-\frac{4r_m^2}{d^2}) = p_0 - m + 1$ :

$$\frac{4A}{d^2}r_m^2 = A - p_0 - 1 + m \quad\Rightarrow\quad r_m^2 \text{ affine en } m, \text{ de pente } s = \frac{d^2}{4A}$$

Régression sur $r_m^2 = 900\ ;\ 2116\ ;\ 3249\ ;\ 4489\ ;\ 5625\ ;\ 6889\ \mu\text{m}^2$ :

$$s \approx 1{,}19\times10^{3}\ \mu\text{m}^2 = 1{,}19\times10^{-9}\ \text{m}^2 \quad\Rightarrow\quad A = \frac{d^2}{4s}$$

$$\theta_E = \frac{2\lambda_0 A}{n_\lambda d} = \frac{\lambda_0 d}{2n_\lambda s} = \frac{658\times10^{-9}\times174\times10^{-6}}{2\times1{,}4\times1{,}19\times10^{-9}} \approx 3{,}4\times10^{-2}\ \text{rad}$$

$$\boxed{\theta_E \approx 0{,}034\ \text{rad} \approx 2°}$$

Cohérent avec l'hypothèse $\theta_E \ll 1$ rad.

> [!METHODE]
> Pour exploiter des anneaux d'interférence : chercher la combinaison des données expérimentales qui est affine (ici r_m² en m), la pente donne directement la grandeur cherchée — plus fiable que deux points isolés.

**III.3 — Glissement d'un liquide sur une paroi solide en microfluidique.**

### Q32
> [!INDICATION]
> Lire les trois termes de l'équation de Navier-Stokes réduite : inertie (convection), pression, viscosité. Unités : ce sont des forces par unité de volume.

#### Solution
- $\rho(\vec{v}\cdot\overrightarrow{\mathrm{grad}})\vec{v}$ : terme d'inertie (convectif), force d'inertie par unité de volume ;
- $-\overrightarrow{\mathrm{grad}}\,P$ : force de pression par unité de volume ;
- $\eta\Delta\vec{v}$ : terme visqueux, force de frottement visqueux par unité de volume.

### Q33
> [!INDICATION]
> $Re = \rho V h/\eta$ avec V = 1 mm/s et h = 10 μm (hauteur du canal), ρ et η données. Que devient Navier-Stokes si Re ≪ 1 ?

#### Solution
$$Re = \frac{10^{3}\times10^{-3}\times10^{-5}}{10^{-3}} = 10^{-2}$$

$$\boxed{Re \ll 1}$$

Inertie négligeable : équation de Stokes $0 = -\overrightarrow{\mathrm{grad}}\,P + \eta\Delta\vec{v}$.

### Q34
> [!INDICATION]
> Calculer $(\vec{v}\cdot\overrightarrow{\mathrm{grad}})\vec{v}$ avec $\vec{v} = v_x(z)\vec{u_x}$ : quelles dérivées partielles de v_x interviennent ?

#### Solution
$$(\vec{v}\cdot\overrightarrow{\mathrm{grad}})\vec{v} = v_x(z)\frac{\partial v_x}{\partial x}\vec{u_x} = \vec{0}$$

car $v_x$ ne dépend pas de x : la simplification est **exacte, quel que soit Re** (Q33 n'est qu'un cas particulier).

### Q35
> [!INDICATION]
> Avec $\vec{v} = v_x(z)\vec{u_x}$, projeter l'équation de Stokes sur $\vec{u_x}$ et $\vec{u_z}$ ; utiliser ∂P/∂x = −K.

#### Solution
$\Delta\vec{v} = \frac{d^2v_x}{dz^2}\vec{u_x}$ ; selon $\vec{u_z}$ : $\partial P/\partial z = 0$ ; selon $\vec{u_x}$ :

$$\boxed{-\frac{\partial P}{\partial x} + \eta\frac{\partial^2 v_x}{\partial z^2} = 0}$$

### Q36
> [!INDICATION]
> Intégrer deux fois $\frac{d^2v_x}{dz^2} = -K/\eta$. Les conditions de Navier en z = ±h/2 sont symétriques → profil pair (C1 = 0) ; écrire la condition en z = +h/2 pour trouver C2.

#### Solution
$$v_x(z) = -\frac{K}{2\eta}z^2 + C_1 z + C_2, \qquad C_1 = 0$$

En $z = +h/2$ : $v_x = -L_g\frac{dv_x}{dz}$ donne

$$-\frac{Kh^2}{8\eta} + C_2 = \frac{KL_g h}{2\eta} \quad\Rightarrow\quad C_2 = \frac{K}{2\eta}\left(\frac{h^2}{4}+L_g h\right)$$

$$\boxed{v_x(z) = \frac{K}{2\eta}\left(\frac{h^2}{4}-z^2\right) + \frac{KL_g h}{2\eta}}$$

> [!PIEGE]
> Le profil parabolique usuel (Poiseuille sans glissement) correspond à C2 = Kh²/(8η) : le glissement ajoute le terme constant KL_g h/(2η) et "soulève" toute la parabole.

### Q37
> [!INDICATION]
> Annuler v_x(z_0) : résoudre en z_0. Pour L_g ≪ h, faire un DL de la racine carrée à l'ordre 1 en L_g/h.

#### Solution
$$\frac{h^2}{4} - z_0^2 + L_g h = 0 \quad\Rightarrow\quad z_0 = \pm\sqrt{\frac{h^2}{4}+L_g h} \approx \pm\left(\frac{h}{2}+L_g\right)$$

$$\boxed{L_g = |z_0| - \frac{h}{2}}$$

Le profil prolongé s'annule à la distance $L_g$ **au-delà de la paroi** : d'où le nom de **longueur de glissement**.

### Q38
> [!INDICATION]
> D_v = λ ∫ v_x dz sur [−h/2, h/2] (λ = largeur selon u_y). Intégrer le polynôme terme à terme.

#### Solution
$$D_v = \lambda\frac{K}{2\eta}\left[L_g h^2 + \frac{h^3}{4}-\frac{h^3}{12}\right]$$

$$\boxed{D_v = \frac{K\lambda h^3}{12\eta}\left(1+\frac{6L_g}{h}\right)}$$

### Q39
> [!INDICATION]
> ∂P/∂x = −K constante → P(x) est affine ; la perte de charge ΔP = P(0) − P(L) s'exprime avec K et L.

#### Solution
$$\Delta P = P(0)-P(L) = KL$$

$$\boxed{K = \frac{\Delta P}{L}}$$

### Q40
> [!INDICATION]
> Reporter K = ΔP/L dans D_v (Q38) et mettre sous la forme ΔP = R_h D_v. Justifier le nom par l'analogie électrique (ΔP ↔ tension, D_v ↔ courant).

#### Solution
$$D_v = \frac{\Delta P\,\lambda h^3}{12\eta L}\left(1+\frac{6L_g}{h}\right) \quad\Longleftrightarrow\quad \Delta P = R_h D_v$$

$$\boxed{R_h = \frac{12\eta L}{\lambda h^3(1+6L_g/h)}}$$

Analogie électrique : $\Delta P$ joue le rôle de la tension, $D_v$ celui du courant, $R_h = \Delta P/D_v$ celui de la résistance (loi d'Ohm hydraulique).

### Q41
> [!INDICATION]
> R_h,ng correspond à L_g = 0 : faire le rapport des deux expressions avec L_g/h = 0,5.

#### Solution
$$\frac{R_h}{R_{h,ng}} = \frac{1}{1+6L_g/h} = \frac{1}{1+3}$$

$$\boxed{\frac{R_h}{R_{h,ng}} = 0{,}25}$$

**Conclusion** : avec $L_g = h/2$, la résistance hydraulique est divisée par 4 (débit × 4 à perte de charge égale) : le glissement réduit fortement le frottement pariétal en microfluidique.

#### Compléments de cours — Partie III (tension superficielle, interférences, écoulement avec glissement)

**Tension superficielle et loi de Laplace.** L'interface liquide/air d'énergie surfacique γ présente une surpression de Laplace : $\Delta P = \frac{2\gamma}{R}$ pour une goutte (une interface), $\Delta P = \frac{4\gamma}{R}$ pour une bulle (deux interfaces). Mesure par bulle (Q22–Q24) : géométrie de la calotte $R = \frac{a^2+b^2}{2b}$, manomètre $\Delta P = \rho_e g h$, d'où $\gamma = \frac{\rho_e g h(a^2+b^2)}{8b}$ ; le savon abaisse γ de 0,073 à ≈ 0,028 N·m⁻¹.

**Interférométrie en lame mince.** Deux ondes réfléchies interfèrent ; la différence de marche vaut δ = 2n e (aller-retour dans une lame d'épaisseur e et d'indice n), l'ordre d'interférences p = δ/λ_0 ; frange brillante si p entier. Franges d'égale épaisseur : cercles si e = e(r) (Q25). Pour une calotte sphérique de faible ouverture (Q27–Q28) : $e(r) \approx \frac{d\theta_E}{4}(1-\frac{4r^2}{d^2})$, donc $p(r) = \frac{n_\lambda d\theta_E}{2\lambda_0}(1-\frac{4r^2}{d^2})$ (Q29). Les anneaux brillants vérifient $p(r_m) = p_0 - m + 1$ (Q30), ce qui rend $r_m^2$ affine en m et livre θ_E par la pente (Q31).

**Écoulement de Poiseuille plan avec glissement.** Navier-Stokes : $\rho(\vec{v}\cdot\overrightarrow{\mathrm{grad}})\vec{v} = -\overrightarrow{\mathrm{grad}}\,P + \eta\Delta\vec{v}$ (Q32). Nombre de Reynolds $Re = \rho V h/\eta$ : à Re ≪ 1, Stokes (Q33) ; de toute façon, un écoulement parallèle $v_x(z)$ annule le terme convectif identiquement (Q34), d'où $-\partial P/\partial x + \eta\partial^2 v_x/\partial z^2 = 0$ (Q35). Conditions de Navier (glissement) : $v_x(\pm h/2) = \mp L_g\frac{\partial v_x}{\partial z}$, d'où $v_x(z) = \frac{K}{2\eta}(\frac{h^2}{4}-z^2) + \frac{KL_g h}{2\eta}$ (Q36). Le profil s'annule fictivement à $|z_0| = \sqrt{h^2/4+L_g h} \approx h/2 + L_g$ : L_g est la **longueur de glissement** (Q37). Débit $D_v = \frac{K\lambda h^3}{12\eta}(1+\frac{6L_g}{h})$ (Q38), perte de charge $\Delta P = KL$ (Q39), d'où la **résistance hydraulique** $R_h = \frac{12\eta L}{\lambda h^3(1+6L_g/h)}$ (Q40) — analogue à une résistance électrique. Pour $L_g/h = 0{,}5$, $R_h/R_{h,ng} = 1/4$ (Q41).

## Bilan

**Méthodes à retenir** :

- Électrostatique du dipôle : approximation dipolaire $r \gg a$, $V = \frac{\vec{p}\cdot\vec{u_r}}{4\pi\varepsilon_0 r^2}$, champ par dérivation (Q2–Q3) ; énergie $-\vec{p}\cdot\vec{E}$, couple $\vec{p}\wedge\vec{E}$, équilibre = alignement (Q4) ; interaction moyenne en $-C_K/r^6$, force attractive en $1/r^7$ (Q5–Q6) ; modèle de Hamaker $f = A/(6\pi D^3)$ et chaîne de calcul spatule → sétule → pourcentage (Q7–Q8) ; TEC pour le freinage (Q9).
- Thermique : loi de Fourier, flux conservé en stationnaire sur un tube de flux, profil logarithmique en cylindrique et $R_{th} = \frac{\ln(R_2/R_1)}{2\pi\lambda\ell}$ (Q11–Q13) ; associations série/parallèle des résistances thermiques (Q16, Q19, Q20) ; échanges de surface conducto-convectif ($1/hS$) et radiatif linéarisé ($1/(4\sigma T_e^3 S)$) (Q17–Q18).
- Ondes et surfaces : loi de Laplace bulle $4\gamma/R$ (Q24), interférences en lame mince δ = 2ne, p = δ/λ_0, franges d'égale épaisseur circulaires (Q25–Q29), exploitation par régression affine de $r_m^2$ (Q30–Q31).
- Mécanique des fluides : Navier-Stokes et ses trois termes (Q32), Re et Stokes (Q33), écoulement parallèle (Q34–Q35), conditions de Navier et longueur de glissement (Q36–Q37), débit et résistance hydraulique (Q38–Q41).

**Pré-requis à revoir** : gradient en coordonnées sphériques et cylindriques, développements limités, loi de Fourier et résistances thermiques, loi de Laplace, interférences à deux ondes, Navier-Stokes et nombre de Reynolds, TEC.

**Questions classiques transposables** : Q2–Q3 (champ de dipôle, formule de cours), Q12–Q13 (conduction cylindrique, profil log), Q16/Q19 (série/parallèle thermiques), Q24 (Laplace + manomètre), Q28–Q31 (lame mince, petits angles, régression), Q36–Q41 (Poiseuille avec glissement, résistance hydraulique).

**Grandeurs numériques de référence** : $\mathcal{E}_{12} \approx -1{,}6\times10^{-21}$ J et $k_BT \approx 4{,}0\times10^{-21}$ J (Q5) ; $C_K \sim 10^{-77}$ J·m⁶ (Q6) ; 0,08 % des sétules (Q8) ; d ≈ 1 cm (Q9) ; $R_{th,1} \approx 1{,}07$ K/W, $R_{th,2} \approx 0{,}049$ K/W, $\Pi_m \approx 49$ W (Q16, Q19, Q20) ; $\gamma \approx 0{,}028$ N/m (Q24) ; $\theta_E \approx 0{,}034$ rad (Q31) ; Re = 10⁻² (Q33) ; $R_h/R_{h,ng} = 0{,}25$ (Q41).

**Limites** : figures 1–9 en images non OCRisées ; toutes les données utiles sont dans le texte (géométries standard, tableau 2), aucune valeur non déductible inventée — la revue détaille ces points.

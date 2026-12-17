# CCINP MP — Physique-chimie 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/69bd4da7790dc10bc5f769788fe7df1ce2f6da08#diff-19496e40f479eac42d68c737db5a459346445c54dc9aca0e70908e35412347dd) |

## Présentation du sujet

Épreuve spécifique de Physique-Chimie du concours CCINP, filière MP, session 2015 (durée 4 h, calculatrices autorisées, deux problèmes indépendants, 51 questions). Le candidat était invité à parcourir l'intégralité du sujet avant de commencer, les parties pouvant être abordées dans un ordre quelconque.

**Problème I — Les aciers inoxydables et la corrosion** (Q I.1 à Q I.26). Trois parties : I.A, propriétés atomiques du chrome (règles de remplissage, exception du Cr, isotopes, masse atomique) ; I.B, corrosion intergranulaire (diagramme E-pH, droites de l'eau, passivation, courbe intensité-potentiel, pile de corrosion, épaisseur dissoute, remèdes avec TiC dont on étudie la maille) ; I.C, thermodynamique à 1 273 K des équilibres Cr/Cr₂O₃ et Cr₂O₃ + C/Cr₂₃C₆ (constantes d'équilibre, pressions de dioxygène à l'équilibre, diagramme d'existence). Notions mobilisées : structure électronique, thermochimie ($\Delta_r G^\circ = -RT\ln K$), électrochimie (Nernst, Pourbaix), cristallographie, cinétique électrochimique.

**Problème II — Autour de l'eau** (Q II.1.a à Q II.10.d). II.A, propriétés de l'eau : diagramme de phase, fusion sous pression (patinoire), gaz parfait et compressibilité isotherme, coordonnées d'Amagat. II.B, échangeur thermique à deux fluides : premier et second principes pour un système ouvert en écoulement permanent, débit d'eau, taux de création d'entropie. II.C, isolation d'une canalisation cylindrique : conduction radiale, loi de Fourier en cylindrique, résistance thermique, fonction $1/x + \alpha\ln x$ et rayon critique d'isolation. Notions mobilisées : changements d'état, thermodynamique des systèmes ouverts, conduction thermique.

**Difficulté et gestion du temps** : 4 h pour deux problèmes, les questions de calcul direct (I.5, I.19, I.20, I.21, I.23, II.1.b, II.4.c, II.5.b) rapportent vite ; les questions de lecture graphique (fig. 2, 5, 11, 12) et de raisonnement qualitatif (I.8, I.13, I.25, I.26, II.1.c, II.10) demandent du recul. Questions abordables à ne pas manquer : I.1–I.5, I.7, I.15, I.18–I.21, II.2, II.3.b, II.4, II.6–II.9.

**Lectures graphiques** : les questions Q I.11, I.16, I.17, II.10.b et II.10.d s'appuient sur les figures 2, 5 et 12 ; les valeurs lues ont la précision d'une lecture sur graphe.

## Problème I — Les aciers inoxydables et la corrosion

## Partie I.A — Autour de l'élément chrome

**Rappel de cours** : règle de Klechkowski (remplissage par $n+\ell$ croissants, puis $n$ croissant), principe de Pauli ($2n^2$ électrons max par couche), règle de Hund (spins parallèles dans les orbitales dégénérées). Stabilité particulière des sous-couches demi-remplies et remplies (énergie d'échange). Isotopie : même $Z$, $A$ différents ; masse atomique naturelle = moyenne des masses isotopiques pondérée par les abondances.

### Q I.1
> [!INDICATION]
> Citer les trois règles quantiques usuelles de construction d'une configuration électronique de l'état fondamental.

> [!INDICATION]
> Nommer précisément chaque règle (exclusion de Pauli, Klechkowski, Hund) et ce qu'elle impose.

#### Solution
- **Principe de Pauli** : au plus 2 électrons par orbitale, de spins opposés (une couche $n$ accueille au plus $2n^2$ électrons) ;
- **Règle de Klechkowski** : remplissage par $(n+\ell)$ croissants ; à $(n+\ell)$ égal, par $n$ croissant ;
- **Règle de Hund** : dans l'état fondamental, les électrons occupent le maximum d'orbitales dégénérées avec des spins parallèles.

### Q I.2
> [!INDICATION]
> Le chrome est juste au-dessus du molybdène (Z = 42) : en déduire sa période, sa colonne et son Z.

> [!INDICATION]
> Appliquer Klechkowski : comparer $n+\ell$ de $4s$ et $3d$ pour savoir laquelle se remplit d'abord.

#### Solution
Mo : période 5, colonne 6 → Cr : **période 4, colonne 6**, $Z = 42 - 18 = 24$.

$$\boxed{Z_{\mathrm{Cr}} = 24}$$

$$\boxed{[\mathrm{Ar}]\,4s^2\,3d^4}$$

($4s$, $n+\ell = 4$, se remplit avant $3d$, $n+\ell = 5$.)

### Q I.3
> [!INDICATION]
> La configuration réelle se termine par $ns^1(n-1)d^5$ : quelle sous-couche est demi-remplie, et pourquoi est-ce stabilisant ?

#### Solution
Configuration réelle $[\mathrm{Ar}]\,3d^5\,4s^1$ (exception à Klechkowski). La sous-couche $3d$ **demi-remplie** compte 5 électrons célibataires de spins parallèles, ce qui maximise l'énergie d'échange : le gain stabilise l'atome et compense l'énergie de promotion d'un électron $4s$ (même type d'exception pour Cu : $3d^{10}4s^1$).

### Q I.4
> [!INDICATION]
> Définition d'isotopes ; pour chaque isotope, nombre de protons (= Z de Cr) et de neutrons (= A − Z).

#### Solution
Isotopes : même $Z$ (protons), $A$ différents (neutrons $N = A - Z$).

| Isotope | Protons | Neutrons |
|---|---|---|
| $^{50}\mathrm{Cr}$ | 24 | 26 |
| $^{52}\mathrm{Cr}$ | 24 | 28 |
| $^{53}\mathrm{Cr}$ | 24 | 29 |
| $^{54}\mathrm{Cr}$ | 24 | 30 |

### Q I.5
> [!INDICATION]
> Moyenne pondérée des masses isotopiques par les abondances ; puis utiliser la définition de l'u.m.a. (1/12 de la masse de ¹²C) et M(¹²C) = 12,0 g/mol.

#### Solution
$$M = \sum_i x_i M_i$$

$$M = 0{,}0435 \times 49{,}946 + 0{,}8379 \times 51{,}941 + 0{,}0950 \times 52{,}941 + 0{,}0236 \times 53{,}939$$

$$M \approx 51{,}996\ \mathrm{u}$$

$$\boxed{M \approx 52{,}0\ \mathrm{u}}$$

$N_A \times 1\ \mathrm{u} = \frac{1}{12}N_A\,m(^{12}\mathrm{C}) = \frac{12{,}0}{12} = 1{,}0\ \mathrm{g\cdot mol^{-1}}$, donc la masse molaire vaut numériquement la masse atomique en u :

$$\boxed{M_{\mathrm{molaire}}(\mathrm{Cr}) \approx 52{,}0\ \mathrm{g\cdot mol^{-1}}}$$

> [!METHODE]
> Masse atomique naturelle : toujours la moyenne pondérée par les abondances, jamais la valeur de l'isotope majoritaire seule.

## Partie I.B — Corrosion intergranulaire d'un acier inoxydable

**Rappel de cours** : loi de Nernst, avec ici $\frac{RT}{F}\ln x = 0{,}06\log x$ (V) à 298 K ; diagramme E-pH (Pourbaix) : chaque espèce occupe le domaine où elle est stable thermodynamiquement ; les deux droites de l'eau délimitent son domaine de stabilité. Passivation : couche d'oxyde protectrice. Pile de corrosion : couplage entre une zone active (anode) et une zone passive (cathode). Électrolyse/voltampérométrie : montage à 3 électrodes + potentiostat.

### Q I.6
> [!INDICATION]
> Classer les 6 espèces par domaine : oxydants forts en haut, réducteurs en bas ; formes acides à gauche, basiques à droite ; solides au milieu.

> [!INDICATION]
> À haut E et pH acide, l'espèce oxydée soluble est le dichromate ; à haut E et pH basique, le chromate ; en bas à gauche, les ions Cr²⁺ ; tout en bas, le métal.

#### Solution
- **A** : $\mathrm{Cr_2O_7^{2-}(aq)}$ ; **B** : $\mathrm{CrO_4^{2-}(aq)}$ ; **C** : $\mathrm{Cr^{3+}(aq)}$ ;
- **D** : $\mathrm{Cr_2O_3(s)}$ ; **E** : $\mathrm{Cr^{2+}(aq)}$ ; **F** : $\mathrm{Cr(s)}$.

### Q I.7
> [!INDICATION]
> Écrire les deux demi-équations avec H⁺ (convention acide) et appliquer Nernst à pO₂ = pH₂ = 1 bar.

#### Solution
(a) $\mathrm{O_2 + 4H^+ + 4e^- = 2H_2O}$ :

$$\boxed{E = 1{,}23 - 0{,}06\ \mathrm{pH}\ \mathrm{(V)}}$$

(b) $\mathrm{2H^+ + 2e^- = H_2}$ :

$$\boxed{E = -0{,}06\ \mathrm{pH}\ \mathrm{(V)}}$$

### Q I.8
> [!INDICATION]
> Comparer, pour chaque milieu, la position du domaine de Cr(s) par rapport aux deux droites de l'eau.

> [!INDICATION]
> Le domaine de Cr(s) a-t-il une partie commune avec celui de l'eau ? En eau désaérée, l'oxydant est H⁺ (droite (b)) ; en eau aérée, O₂ (droite (a)) : dans quel domaine du chrome chaque droite se trouve-t-elle selon le pH ?

#### Solution
Le domaine F de Cr(s) est entièrement sous la droite (b) : Cr et l'eau n'ont aucun domaine commun, le chrome est oxydé par l'eau à tout pH (pas d'immunité).

- **Eau désaérée** (oxydant $\mathrm{H^+}$, droite (b)) : pour $\mathrm{pH} \lesssim 2{,}7$, la droite (b) est dans le domaine C → **corrosion** en $\mathrm{Cr^{3+}}$ avec dégagement de $\mathrm{H_2}$ : $\mathrm{2Cr + 6H^+ \to 2Cr^{3+} + 3H_2}$ ; pour $\mathrm{pH} \gtrsim 2{,}7$, elle est dans le domaine D → **passivation** : $\mathrm{2Cr + 3H_2O \to Cr_2O_3 + 3H_2}$ ;
- **eau aérée** (oxydant $\mathrm{O_2}$, droite (a)) : pour $\mathrm{pH} \lesssim 1{,}3$, la droite (a) est dans le domaine C → **corrosion** en $\mathrm{Cr^{3+}}$ ; au-delà, elle est dans A puis B : l'oxydation peut thermodynamiquement aller jusqu'au chrome(VI), mais pour $\mathrm{pH} \gtrsim 2{,}7$ la couche de $\mathrm{Cr_2O_3}$ se forme d'abord et son oxydation par $\mathrm{O_2}$ est très lente : le métal reste **passivé**.

> [!PIEGE]
> Un métal dont le domaine est sous la droite (b) n'est pas en immunité : il réduit l'eau. L'immunité exige un domaine commun avec celui de l'eau.

### Q I.9
> [!INDICATION]
> Lire sur le diagramme quelle espèce occupe le domaine où se trouve le point (pH = 6, E usuel de l'eau aérée).

#### Solution
À pH 6, l'oxyde de passivation est $\mathrm{Cr_2O_3(s)}$ (domaine D). **Conséquence** : l'acier inoxydable se recouvre d'une couche passive stable de $\mathrm{Cr_2O_3}$ et résiste très bien à l'oxydation.

### Q I.10
> [!INDICATION]
> Quelles trois électrodes pour imposer un potentiel et mesurer un courant ? Quel appareil commande l'ensemble ?

#### Solution
Montage à **3 électrodes + potentiostat** : électrode de travail = échantillon d'acier ; électrode de référence = électrode de potentiel fixe (par exemple au calomel saturé, potentiels ensuite rapportés à l'ESH), reliée à l'électrode de travail par un voltmètre (aucun courant ne la traverse) ; contre-électrode = platine (ferme le circuit de courant). Le potentiostat impose $E$ et mesure $j_a$.

### Q I.11
> [!INDICATION]
> Sur la courbe jₐ = f(E), la zone de passivation est le palier de très faible courant : entre quelles valeurs de E se situe-t-il (lecture fig. 2) ?

> [!INDICATION]
> Demi-équation : oxydation du chrome métal en oxyde Cr₂O₃ par l'eau.

#### Solution
Passivation sur le palier de faible courant :

$$\boxed{0\ \mathrm{V} \lesssim E \lesssim 1{,}1\ \mathrm{V/ESH}}$$

(lecture de la fig. 2 : pic d'activité entre −250 et 0 mV environ, courant quasi nul jusqu'à 1 100 mV environ, puis remontée transpassive)

$$\boxed{\mathrm{2Cr(s) + 3H_2O(l) = Cr_2O_3(s) + 6H^+ + 6e^-}}$$

### Q I.12
> [!INDICATION]
> En transpassif, la couche se dissout : en quelle espèce soluble le Cr(III) de l'oxyde passe-t-il (Cr(VI)) ? Et le gaz dégagé à haut potentiel ?

#### Solution
- Dissolution de la couche : $\mathrm{Cr_2O_3(s) + 4H_2O \to Cr_2O_7^{2-} + 8H^+ + 6e^-}$ (Cr(VI) soluble) ;
- Dégagement de $\mathrm{O_2}$ par oxydation de l'eau : $\mathrm{2H_2O \to O_2(g) + 4H^+ + 4e^-}$.

### Q I.13
> [!INDICATION]
> Le carbure est inerte mais appauvrit la matrice voisine en Cr sous 12 % : quelle zone perd sa passivité (anode) et quelle zone reste passive (cathode) ?

> [!INDICATION]
> À la cathode, quelle réduction a lieu en milieu aéré acide (O₂ + 4H⁺ + 4e⁻) ?

#### Solution
La zone déchromée (< 12 % Cr) au voisinage du joint de grain devient **active (anode)** : le métal s'y dissout ; le cœur du grain (16,1 % Cr) reste **passif (cathode)** : réduction de $\mathrm{O_2}$ : $\mathrm{O_2 + 4H^+ + 4e^- \to 2H_2O}$.

```
cœur du grain (16,1 % Cr)  |  zone déchromée (< 12 % Cr)  |  joint de grain
      CATHODE (passive)     |       ANODE (active)        |  Cr23C6 (inerte)
```

> [!METHODE]
> Pile de corrosion = couplage galvanique entre zone active et zone passive d'un même métal ; l'anode est la zone qui a perdu sa passivation, pas le précipité inerte.

### Q I.14
> [!INDICATION]
> Faire correspondre chaque point du document n° 1 aux teneurs du document n° 2 (95 %, 16 %, 5 %) puis aux domaines I, II, III de la figure 4.

#### Solution
**A → I** (16 %), **B → III** (95 %, le carbure), **C → II** (≈ 5 %, zone déchromée) ; D → I.

### Q I.15
> [!INDICATION]
> Fe → Fe²⁺ + 2e⁻ : relier la quantité de fer dissous à la charge jₐ·S·Δt échangée (2F par mole), puis à la masse ρ·S·δ.

#### Solution
$$n_{\mathrm{Fe}} = \frac{j_a S \Delta t}{2F}$$

$$m = M_{\mathrm{Fe}} n_{\mathrm{Fe}}$$

$$m = \rho_{\mathrm{acier}} S \delta$$

$$\boxed{\delta = \frac{M_{\mathrm{Fe}}\, j_a\, \Delta t}{2 F\, \rho_{\mathrm{acier}}}}$$

### Q I.16
> [!INDICATION]
> Application numérique avec F = N_A·e et Δt = 4000 h ; exprimer δ en fonction de jₐ, puis lire jₐ à 750 mV sur la courbe à 16,1 % Cr de la figure 5 (échelle log, méthode du document n° 4).

> [!INDICATION]
> À 750 mV, l'acier étudié (courbe en tirets) est en domaine passif : jₐ se lit entre les graduations 0,1 et 1 μA/cm².

#### Solution
Avec $F = 6{,}02\times 10^{23} \times 1{,}60\times 10^{-19} \approx 9{,}63\times 10^4\ \mathrm{C\cdot mol^{-1}}$ et $\Delta t = 1{,}44\times 10^7$ s :

$$\delta = 5{,}2\times 10^{-4}\ j_a$$

avec $\delta$ en m et $j_a$ en A/m², soit ≈ 5,2 μm par μA/cm².

Lecture fig. 5 à 750 mV pour l'acier étudié (courbe en tirets, domaine passif) : $j_a \approx 0{,}4\ \mu\mathrm{A/cm^2}$, à un facteur 2 près :

$$\boxed{\delta \approx 2\ \mu\mathrm{m}\ \text{après 4 000 h}}$$

L'attaque reste de l'ordre du micromètre, très en dessous du seuil de 100 μm de Q I.17.

### Q I.17
> [!INDICATION]
> Inverser la formule de I.16 : quelle valeur de jₐ donne δ = 100 μm en 4 000 h à 750 mV ?

> [!INDICATION]
> Sur la figure 5, quelle courbe donne ce courant à 750 mV ? Comparer sa teneur en chrome à 12 %.

#### Solution
$$j_a = \frac{2F\rho_{\mathrm{acier}}\,\delta}{M_{\mathrm{Fe}}\Delta t}$$

$$\boxed{j_a \approx 0{,}19\ \mathrm{A/m^2}}$$

(soit ≈ 19 μA/cm²).

À 750 mV sur la fig. 5, ce courant est celui de la courbe à **11,7 % de Cr** (≈ 20 μA/cm²) ; les courbes à 7,4 % et 3,5 % sont encore plus haut (quelques centaines de μA/cm²), les aciers plus riches en chrome restent sous 1 μA/cm². **Une couche attaquée de l'ordre de 100 μm correspond donc bien à une teneur en chrome inférieure à 12 %.**

### Q I.18
> [!INDICATION]
> Compter les atomes de Ti d'une maille cfc (coins, faces) et les sites octaédriques occupés par C (arêtes, centre).

#### Solution
Ti : $8\times\frac{1}{8} + 6\times\frac{1}{2} = 4$ ; sites octaédriques : $12\times\frac{1}{4} + 1 = 4$ occupés par C → 4 TiC par maille :

$$\boxed{\mathrm{TiC}}$$

### Q I.19
> [!INDICATION]
> Structure type NaCl : le contact Ti–C a lieu le long de l'arête, donc a/2 = r_Ti + r_C.

#### Solution
$$a = 2(145 + 77)\ \mathrm{pm}$$

$$\boxed{a = 444\ \mathrm{pm}}$$

(soit $4{,}44\times 10^{-10}$ m).

### Q I.20
> [!INDICATION]
> Masse de la maille = 4 × (M_Ti + M_C) ; volume = a³ ; ρ = masse/volume avec N_A.

#### Solution
$$\rho = \frac{4(M_{\mathrm{Ti}} + M_{\mathrm{C}})}{N_A a^3}$$

$$\rho = \frac{4 \times 59{,}9\times 10^{-3}}{6{,}02\times 10^{23} \times (4{,}44\times 10^{-10})^3}$$

$$\boxed{\rho \approx 4{,}5\times 10^3\ \mathrm{kg\cdot m^{-3}}}$$

> [!PIEGE]
> Ne pas oublier le facteur 4 (maille cfc) ni de convertir les pm en m ; le carbone compte dans la masse de la maille même s'il est en site interstitiel.

## Partie I.C — Étude thermodynamique de la formation des carbures de chrome

**Rappel de cours** : $\Delta_r G^\circ = -RT\ln K$ ; $K$ ne fait intervenir que les espèces gazeuses (solides : activité 1) ; combinaison linéaire des équations → combinaison des $\Delta_r G^\circ$ ; van 't Hoff : $\frac{d\ln K}{dT} = \frac{\Delta_r H^\circ}{RT^2}$ ; critère d'évolution : signe de $\Delta_r G = RT\ln(Q/K)$.

### Q I.21
> [!INDICATION]
> Calculer ΔrG°₁(1273) avec l'expression donnée, puis K₁ = exp(−ΔrG°₁/RT).

> [!INDICATION]
> Pour (1), K₁ = 1/pO₂^(3/2) (solides d'activité 1) : en déduire pO₂^eq.

#### Solution
$$\Delta_r G^\circ_1(1273) = -1\,120\,270 + 259{,}826 \times 1273$$

$$\Delta_r G^\circ_1(1273) \approx -7{,}90\times 10^5\ \mathrm{J\cdot mol^{-1}}$$

$$K_1 = \exp\!\left(-\frac{\Delta_r G^\circ_1}{RT}\right)$$

$$\boxed{K_1(1273\ \mathrm{K}) \approx 2{,}5\times 10^{32}}$$

$$p_{\mathrm{O_2}1}^{eq} = K_1^{-2/3}$$

$$\boxed{p_{\mathrm{O_2}1}^{eq} \approx 2{,}5\times 10^{-22}\ \mathrm{bar}}$$

### Q I.22
> [!INDICATION]
> Combiner (2) et (1) pour éliminer Cr(s) : (3) = 2×(2) − 23×(1), puis équilibrer O₂.

#### Solution
$$\boxed{\mathrm{23\,Cr_2O_3(s) + 12\,C(s) = 2\,Cr_{23}C_6(s) + \frac{69}{2}\,O_2(g)}}$$

### Q I.23
> [!INDICATION]
> ΔrG°₃ = 2ΔrG°₂ − 23ΔrG°₁ (linéarité) ; évaluer à 1273 K, puis K₃, puis pO₂^eq via K₃ = pO₂^(69/2).

#### Solution
$$\Delta_r G^\circ_3(T) = 2\,494\times 10^7 - 6\,053{,}3\,T\ \mathrm{(J\cdot mol^{-1})}$$

$$\Delta_r G^\circ_3(1273) \approx +1{,}72\times 10^7\ \mathrm{J\cdot mol^{-1}}$$

$$K_3 \approx 10^{-707{,}4}$$

$$p_{\mathrm{O_2}3}^{eq} = K_3^{2/69}$$

$$\boxed{p_{\mathrm{O_2}3}^{eq} \approx 3{,}1\times 10^{-21}\ \mathrm{bar}}$$

(Avec l'écriture rapportée à une mole de carbure, $\frac{23}{2}\,\mathrm{Cr_2O_3} + 6\,\mathrm{C} = \mathrm{Cr_{23}C_6} + \frac{69}{4}\,\mathrm{O_2}$, $\Delta_r G^\circ_3$ est divisée par 2 et $K_3$ remplacée par sa racine carrée : même pression d'équilibre.)

### Q I.24
> [!INDICATION]
> Signe de ΔrH°₃ (terme constant de ΔrG°₃) ? Conséquence de van 't Hoff sur K₃(T), et température où ΔrG°₃ s'annule ?

#### Solution
$\Delta_r H^\circ_3 \approx +2{,}49\times 10^7\ \mathrm{J\cdot mol^{-1}} > 0$ : réaction **endothermique** ($\Delta_r S^\circ > 0$, production de gaz). Van 't Hoff : $K_3$ **augmente avec T** — la réduction de $\mathrm{Cr_2O_3}$ par C est favorisée par une température croissante ($\Delta_r G^\circ_3 = 0$ vers $T \approx 4120$ K).

### Q I.25
> [!INDICATION]
> Si pO₂ > pO₂^eq, comparer Q = pO₂^(69/2) à K₃, puis signe de ΔrG = RT ln(Q/K) et sens d'évolution.

#### Solution
$Q > K_3$ donc $\Delta_r G = RT\ln(Q/K_3) > 0$ : la réaction (3) évolue en **sens inverse** (oxydation du carbure) ; l'espèce stable du chrome est :

$$\boxed{\mathrm{Cr_2O_3(s)}}$$

### Q I.26
> [!INDICATION]
> En présence de graphite, la réaction (2), entre solides seuls, est-elle spontanée quelle que soit pO₂ ? En déduire si Cr(s) peut exister, puis placer la frontière carbure/oxyde.

#### Solution
Avec le graphite (activité 1), $\Delta_r G_2 = \Delta_r G^\circ_2(1273) \approx -4{,}6\times 10^5\ \mathrm{J\cdot mol^{-1}} < 0$ quelle que soit $p_{\mathrm{O_2}}$ : tout chrome métallique est carburé, **Cr(s) n'a pas de domaine d'existence**. Seule subsiste la frontière carbure/oxyde (Q I.25) :

```
pO2 (bar)      2,5e-22             3,1e-21
                  :                   |
     Cr23C6(s)    :    Cr23C6(s)      |     Cr2O3(s)
   ---------------:-------------------|------------------>
     (seuil Cr/Cr2O3,               seuil (3)
      sans graphite)
```

- $p_{\mathrm{O_2}} < 3{,}1\times 10^{-21}$ bar : $\mathrm{Cr_{23}C_6(s)}$ ;
- $p_{\mathrm{O_2}} > 3{,}1\times 10^{-21}$ bar : $\mathrm{Cr_2O_3(s)}$ ;
- $\mathrm{Cr(s)}$ : jamais stable en présence de graphite ; le seuil $p_{\mathrm{O_2}1}^{eq} \approx 2{,}5\times 10^{-22}$ bar tombe dans le domaine du carbure et ne jouerait qu'en l'absence de carbone.

**Commentaire** : en présence de carbone à 1 273 K, on ne peut pas obtenir de chrome métallique à partir de $\mathrm{Cr_2O_3}$ : comme $p_{\mathrm{O_2}3}^{eq} > p_{\mathrm{O_2}1}^{eq}$, l'oxyde est réduit en carbure avant que sa réduction en métal ne devienne possible. C'est ce qui explique la précipitation de $\mathrm{Cr_{23}C_6}$ dans les aciers ; les pressions en jeu (≈ $10^{-21}$ bar) sont par ailleurs inaccessibles en pratique.

> [!METHODE]
> Diagramme d'existence en fonction de log pO₂ : un seul gaz → des seuils verticaux ; l'espèce stable est celle que favorise le sens spontané de chaque équilibre de part et d'autre du seuil.

## Problème II — Autour de l'eau

## Partie II.A — Propriétés physiques de l'eau

**Rappel de cours** : diagramme $p(T)$ d'un corps pur (trois courbes de coexistence, point triple, point critique ; pente de la courbe de fusion donnée par Clapeyron, négative pour l'eau) ; gaz parfait $pv = RT/M$ ; compressibilité isotherme $\chi_T = -\frac{1}{v}(\partial v/\partial p)_T$ ; coordonnées d'Amagat $pv = f(p)$.

### Q II.1.a
> [!INDICATION]
> Placer les trois domaines et les deux points remarquables ; quelle est la particularité de la courbe de fusion de l'eau ?

#### Solution
Diagramme $p(T)$ avec domaines solide, liquide, gaz ; **point triple** (273,16 K ; 611 Pa) ; **point critique** (≈ 647 K ; ≈ 22,1 MPa) ; courbe de fusion de **pente négative** (contrairement à la plupart des corps).

### Q II.1.b
> [!INDICATION]
> Droite passant par deux points : a = (p₀ − p_T)/(T₀ − T_T), b = p₀ − aT₀ ; convertir les pressions en MPa.

#### Solution
$$a = \frac{p_0 - p_T}{T_0 - T_T}$$

$$\boxed{a \approx -10{,}1\ \mathrm{MPa\cdot K^{-1}}}$$

$$b = p_0 - aT_0$$

$$b = \frac{p_T\,T_0 - p_0\,T_T}{T_0 - T_T}$$

$$\boxed{b \approx 2751\ \mathrm{MPa}}$$

$$\boxed{p_{\mathrm{fus}}(\mathrm{MPa}) = -10{,}07\,T + 2751}$$

### Q II.1.c
> [!INDICATION]
> Ordres de grandeur : masse du patineur, surface de contact des lames → pression ; pression nécessaire pour fondre à −5 °C via la droite de II.1.b.

> [!INDICATION]
> Comparer les deux pressions ; si la pression est insuffisante, quel phénomène physique forme le film d'eau ?

#### Solution
$m \approx 70$ kg, $S \approx 2 \times (0{,}15 \times 3\times 10^{-3}) \approx 9\times 10^{-4}\ \mathrm{m^2}$ :

$$p = \frac{mg}{S}$$

$$\boxed{p \approx 0{,}8\ \mathrm{MPa}}$$

Pression nécessaire à $-5\ ^\circ\mathrm{C}$ : $p_{\mathrm{fus}}(268{,}15) \approx 50$ MPa, soit $\Delta p = |a|\Delta T \approx 50$ MPa. Comme $0{,}8 \ll 50$ MPa, **la pression ne suffit pas** : le film liquide provient du **chauffage par frottement** (la fusion par pression n'est notable qu'au voisinage de 0 °C).

> [!PIEGE]
> Ne pas conclure que la pression fait fondre la glace : à −5 °C il faudrait ~50 MPa, trois ordres de grandeur au-dessus de la pression du patineur.

### Q II.2.a
> [!INDICATION]
> Équation des gaz parfaits par unité de masse : pV = nRT avec v = V/m et n = m/M.

#### Solution
$$\boxed{p\,v = \frac{R}{M}\,T}$$

### Q II.2.b
> [!INDICATION]
> Dériver v = RT/(Mp) par rapport à p à T constant, puis utiliser la définition de χ_T.

#### Solution
$$\left(\frac{\partial v}{\partial p}\right)_T = -\frac{v}{p}$$

$$\boxed{\chi_{T,\mathrm{GP}} = \frac{1}{p}}$$

### Q II.3.a
> [!INDICATION]
> [1] : que vaut pv pour un gaz parfait à T fixée ? [3] : que se passe-t-il au voisinage d'un minimum de pv(p) ?

#### Solution
**[1]** : $pv = \frac{R}{M}T$ = constante à $T$ fixée → isothermes horizontales. **[3]** : au voisinage du minimum, $pv$ varie très peu avec $p$ → comportement localement de gaz parfait.

### Q II.3.b
> [!INDICATION]
> Dériver le produit pv par rapport à p à T constant (dérivée d'un produit), faire apparaître χ_T, puis χ_T,GP = 1/p.

#### Solution
$$\frac{1}{v}\left(\frac{\partial (pv)}{\partial p}\right)_T = 1 + \frac{p}{v}\left(\frac{\partial v}{\partial p}\right)_T$$

$$\frac{1}{v}\left(\frac{\partial (pv)}{\partial p}\right)_T = 1 - p\,\chi_T$$

$$\boxed{\frac{1}{v}\left(\frac{\partial (pv)}{\partial p}\right)_T = 1 - \frac{\chi_T}{\chi_{T,\mathrm{GP}}}}$$

**[2]** : $pv$ croissante avec $p$ signifie dérivée positive, donc $\chi_T < \chi_{T,\mathrm{GP}}$ : le fluide est moins compressible que le GP.

## Partie II.B — Échangeur thermique

**Rappel de cours** : premier principe pour un système ouvert en écoulement permanent : $\sum_{\mathrm{sorties}} d_k h_k - \sum_{\mathrm{entrées}} d_k h_k = p_u + p_{th}$ ; second principe : $\sum_{\mathrm{sorties}} d_k s_k - \sum_{\mathrm{entrées}} d_k s_k = \sum p_{th,j}/T_j + \dot\sigma$, $\dot\sigma \geq 0$ ; liquide indilatable incompressible : $h = cT + \mathrm{cte}$ et $s = c\ln T + \mathrm{cte}$.

### Q II.4.a
> [!INDICATION]
> Interpréter chaque membre de (4) : que représente la différence des flux d'enthalpie massique ?

#### Solution
$\sum_{\mathrm{sorties}} d_k h_k - \sum_{\mathrm{entrées}} d_k h_k$ = **flux net d'enthalpie massique (W)** transporté par la matière à travers la frontière, égal en régime permanent à $p_u + p_{th}$.

### Q II.4.b
> [!INDICATION]
> Choisir le système (zone active, les deux fluides), écrire p_u et p_th pour ce système, puis utiliser h = cT.

#### Solution
Système = zone active (deux fluides) ; $p_u = 0$, $p_{th} = 0$ (parois calorifugées) :

$$d_g h_1 + d_e h_3 = d_g h_2 + d_e h_4$$

$$\boxed{d_g\, c_g\,(T_1 - T_2) = d_e\, c_e\,(T_4 - T_3)}$$

### Q II.4.c
> [!INDICATION]
> Isoler d_e dans la relation de II.4.b et appliquer numériquement (attention aux unités des c en kJ).

#### Solution
$$d_e = \frac{d_g c_g (T_2 - T_1)}{c_e (T_3 - T_4)}$$

$$d_e = \frac{10{,}0 \times 3{,}29 \times 5}{4{,}18 \times 3}$$

$$\boxed{d_e \approx 13{,}1\ \mathrm{kg\cdot s^{-1}}}$$

### Q II.5.a
> [!INDICATION]
> Écrire le second principe en système ouvert : différence des flux d'entropie = entropie reçue des sources + taux de création.

#### Solution
$$\sum_{\mathrm{sorties}} d_k s_k - \sum_{\mathrm{entrées}} d_k s_k = \sum_j \frac{p_{th,j}}{T_j} + \dot{\sigma}$$

avec $\dot{\sigma} \geq 0$.

(membre de gauche : flux net d'entropie massique ; $p_{th,j}/T_j$ : entropie reçue de la source $j$ ; $\dot\sigma$ : taux de création d'entropie).

### Q II.5.b
> [!INDICATION]
> Échangeur adiabatique : p_th = 0 vers l'extérieur, donc σ̇ = différence des flux d'entropie ; utiliser s = c ln T.

> [!INDICATION]
> T en kelvin ; interpréter le signe et l'origine de σ̇.

#### Solution
$$\dot{\sigma} = d_g c_g \ln\frac{T_2}{T_1} + d_e c_e \ln\frac{T_4}{T_3}$$

$$\dot{\sigma} \approx 575{,}9 - 573{,}9$$

$$\boxed{\dot{\sigma} \approx +2\ \mathrm{W\cdot K^{-1}}}$$

Le taux de création d'entropie est positif, conformément au second principe.

Origine : irréversibilité des transferts thermiques à travers des différences de température finies entre les deux fluides.

> [!PIEGE]
> Convertir les températures en kelvin avant le ln ; le signe positif est obligatoire (création d'entropie), jamais négatif.

## Partie II.C — Isolation thermique d'une canalisation d'eau

**Rappel de cours** : loi de Newton (conducto-convection) $j_Q = h(T_s - T_0)$ ; loi de Fourier en cylindrique $\vec{j}_{cond} = -\lambda\,\mathrm{grad}\,T$ avec $\mathrm{grad}\,f(r) = f'(r)\vec{u_r}$ ; bilan d'énergie en régime stationnaire sur une couronne ; puissance traversant un cylindre de rayon $r$ : $P = 2\pi r L\, j$.

### Q II.6
> [!INDICATION]
> Multiplier la densité surfacique j_Q par la surface latérale 2πr_iL.

#### Solution
$$\boxed{P_{th} = 2\pi r_i L\, h\,(T_i - T_0)}$$

### Q II.7
> [!INDICATION]
> Même loi de Newton à la surface externe de l'isolant (rayon r_e, température T_e).

#### Solution
$$\boxed{P_{th,\mathrm{isolant}} = 2\pi r_e L\, h\,(T_e - T_0)}$$

### Q II.8.a
> [!INDICATION]
> Bilan d'énergie interne de la couronne [r, r+dr] en régime permanent : puissance entrante = puissance sortante.

#### Solution
$$0 = P_{cond}(r) - P_{cond}(r+dr)$$

$$\boxed{\frac{dP_{cond}}{dr} = 0}$$

### Q II.8.b
> [!INDICATION]
> En r = r_e, la puissance conduite est évacuée par convection ; P_cond étant constante, elle vaut partout P_th,isolant.

#### Solution
$$\boxed{P_{cond}(r) = P_{th,\mathrm{isolant}}\ \forall r}$$

### Q II.8.c
> [!INDICATION]
> Loi de Fourier avec grad f(r) = f'(r) u_r ; exprimer P_cond(r) = 2πrL·j_cond.

#### Solution
$$\boxed{P_{cond}(r) = -2\pi L \lambda\, r\, \frac{dT}{dr}}$$

### Q II.8.d
> [!INDICATION]
> Égaler l'expression de II.8.c à P_th,isolant et isoler dT/dr.

#### Solution
$$\boxed{\frac{dT}{dr} = \frac{h\, r_e\,(T_0 - T_e)}{\lambda\, r}}$$

### Q II.8.e
> [!INDICATION]
> Intégrer de r_i à r avec T(r_i) = T_i.

#### Solution
$$\boxed{T(r) = T_i + \frac{h\, r_e\,(T_0 - T_e)}{\lambda}\ \ln\frac{r}{r_i}}$$

### Q II.8.f
> [!INDICATION]
> Écrire le résultat de II.8.e en r = r_e et réarranger pour isoler T_e.

#### Solution
$$\boxed{T_e = T_0 + \frac{T_i - T_0}{1 + \dfrac{h r_e}{\lambda}\ln\dfrac{r_e}{r_i}}}$$

### Q II.9
> [!INDICATION]
> Faire le rapport P_th/P_th,isolant avec les expressions de II.6, II.7 et II.8.f ; poser x = r_e/r_i.

#### Solution
$$\frac{P_{th}}{P_{th,\mathrm{isolant}}} = \frac{1}{x}\left(1 + \frac{h r_e}{\lambda}\ln x\right)$$

Avec $\alpha = \dfrac{h\, r_i}{\lambda}$ :

$$\boxed{\frac{P_{th}}{P_{th,\mathrm{isolant}}} = \frac{1}{x} + \alpha\ln x}$$

### Q II.10.a
> [!INDICATION]
> Calculer α₁ pour le polyuréthane ; où se trouve le minimum x_m = 1/α₁ par rapport au domaine x ≥ 1 ? Que vaut f(1) ?

#### Solution
$\alpha_1 = \frac{3{,}0 \times 0{,}020}{0{,}025} = 2{,}4 > 1$ → $x_m = 1/\alpha_1 < 1$ : sur $x \geq 1$, $f$ est croissante avec $f(1) = 1$, donc $f \geq 1$ (fig. 11). **Le polyuréthane est toujours efficace** : $P_{th,\mathrm{isolant}} \leq P_{th}$.

### Q II.10.b
> [!INDICATION]
> Sur la figure 12, la courbe du plâtre passe-t-elle sous 1 ? Entre quelles valeurs de x, et pour quelles épaisseurs r_e cela rend-il l'isolation inefficace ?

#### Solution
Sur la fig. 12, $f(x) < 1$ entre $x = 1$ et $x_2$ (lecture : $x_2 \approx 60$) : dans cet intervalle, **isoler au plâtre augmente les pertes**. Le plâtre ne devient efficace que pour $x > x_2$, soit :

$$\boxed{r_e \gtrsim 60\, r_i \approx 1{,}2\ \mathrm{m}}$$

**Commentaire** : épaisseur irréaliste pour un tuyau de 2 cm de rayon ; en pratique le plâtre augmente les pertes (jusqu'à environ 70 % de plus près du minimum, où $f \approx 0{,}6$).

### Q II.10.c
> [!INDICATION]
> Annuler la dérivée de f(x) = 1/x + α ln x.

#### Solution
$$f'(x) = -\frac{1}{x^2} + \frac{\alpha}{x}$$

En annulant $f'(x)$ :

$$\boxed{x_m = \frac{1}{\alpha}}$$

### Q II.10.d
> [!INDICATION]
> α₂ = h r_i/λ₂ = 1/x_m, donc λ₂ = h r_i x_m ; lire x_m sur la figure 12 (minimum de la courbe du plâtre).

#### Solution
Lecture fig. 12 (encart) : $x_m \approx 4$, d'où :

$$\lambda_2 = h\, r_i\, x_m$$

$$\lambda_2 = 3{,}0 \times 0{,}020 \times 4$$

$$\boxed{\lambda_2 \approx 0{,}24\ \mathrm{W\cdot m^{-1}\cdot K^{-1}}}$$

(contrôle : avec $\alpha_2 = 0{,}25$, $f(x_m) \approx 0{,}60$ et $f(x) = 1$ vers $x \approx 50$, en accord avec la figure à la précision de lecture)

> [!METHODE]
> Rayon critique d'isolation : pour α ≤ 1, f(x) = 1/x + α ln x admet un minimum en x_m = 1/α ≥ 1 ; si α > 1, le minimum est en dehors du domaine physique et l'isolation est toujours efficace.

#### Compléments de cours — Problème I (structure électronique, électrochimie, thermochimie)

**Configurations électroniques et exceptions.** Règle de Klechkowski ($n+\ell$ croissants), Pauli, Hund. Les configurations $d^5$ et $d^{10}$ (sous-couches demi-remplie ou remplie) bénéficient d'une énergie d'échange maximale qui peut compenser la promotion d'un électron $s$ : c'est le cas du chrome $[\mathrm{Ar}]3d^5 4s^1$ (Q I.3) et du cuivre $[\mathrm{Ar}]3d^{10}4s^1$.

**Diagrammes E-pH et corrosion.** À 298 K avec la convention $\frac{RT}{F}\ln x = 0{,}06\log x$ (V), les droites de l'eau sont $E = 1{,}23 - 0{,}06\,\mathrm{pH}$ (couple $\mathrm{O_2/H_2O}$, pO₂ = 1 bar) et $E = -0{,}06\,\mathrm{pH}$ (couple $\mathrm{H^+/H_2}$, pH₂ = 1 bar) (Q I.7). Un métal dont le domaine est tout entier sous la droite de l'hydrogène, comme le chrome, n'est jamais en immunité : il est oxydé par l'eau, en ion (corrosion) en milieu acide, en oxyde (passivation) si celui-ci est stable au pH considéré (Q I.8). La courbe $j_a = f(E)$ d'un acier inoxydable en milieu acide comporte trois zones : active (corrosion), passive (palier de faible courant, couche de $\mathrm{Cr_2O_3}$), transpassive (dissolution de la couche en Cr(VI) et dégagement de $\mathrm{O_2}$) (Q I.11–I.12). La corrosion intergranulaire naît du couplage entre le grain passif (cathode) et la zone déchromée sous 12 % de Cr au voisinage des joints de grain (anode) (Q I.13).

**Thermochimie des équilibres.** $\Delta_r G^\circ = -RT\ln K$ ; les solides ont une activité unité, donc seuls les gaz figurent dans $K$ (Q I.21, I.23). Toute combinaison linéaire d'équations se traduit par la même combinaison des $\Delta_r G^\circ$. Van 't Hoff : $\frac{d\ln K}{dT} = \frac{\Delta_r H^\circ}{RT^2}$ — un équilibre endothermique est déplacé dans le sens direct par une élévation de température (Q I.24). Critère d'évolution spontanée : signe de $\Delta_r G = RT\ln(Q/K)$ (Q I.25).

#### Compléments de cours — Problème II (changements d'état, systèmes ouverts, conduction)

**Changements d'état de l'eau.** Le diagramme $p(T)$ présente trois courbes de coexistence aboutissant au point triple (273,16 K ; 611 Pa) et s'arrêtant au point critique (≈ 647 K ; ≈ 22,1 MPa). La courbe de fusion de l'eau a une pente négative (Clapeyron : $\frac{dp}{dT} = \frac{\Delta_{fus}h}{T\Delta_{fus}v}$ avec $\Delta_{fus}v < 0$), d'où la droite $p_{fus} \approx -10{,}07\,T + 2751$ (MPa) (Q II.1.b). Conséquence célèbre : la pression abaisse la température de fusion, mais quantitativement il faut ~10 MPa par degré — la pression d'un patineur (~1 MPa) est insuffisante à −5 °C (Q II.1.c).

**Gaz parfait et écarts.** $pv = \frac{R}{M}T$ ; compressibilité isotherme, égale à $\chi_{T,\mathrm{GP}} = 1/p$ pour le GP (Q II.2). En coordonnées d'Amagat ($pv$ vs $p$), le GP donne des horizontales ; la pente $\frac{1}{v}\partial_p(pv)_T = 1 - \chi_T/\chi_{T,GP}$ compare la compressibilité réelle à celle du GP (Q II.3).

**Systèmes ouverts en écoulement permanent.** Premier principe : $\sum_{S} d h - \sum_{E} d h = p_u + p_{th}$ ; second principe : $\sum_{S} d s - \sum_{E} d s = \sum p_{th,j}/T_j + \dot\sigma$ avec $\dot\sigma \geq 0$ (Q II.4–II.5). Pour un liquide indilatable incompressible : $dh = c\,dT$ et $ds = c\,dT/T$, d'où $h = cT + \mathrm{cte}$ et $s = c\ln T + \mathrm{cte}$. Dans un échangeur adiabatique, la création d'entropie $\dot\sigma = \sum_S d s - \sum_E d s$ mesure l'irréversibilité des transferts thermiques à $\Delta T$ finie.

**Conduction en géométrie cylindrique.** En régime stationnaire, le bilan sur une couronne d'épaisseur $dr$ impose $P_{cond}(r) = \mathrm{cte}$ (Q II.8.a). Avec la loi de Fourier $\vec{j} = -\lambda\,\mathrm{grad}\,T$ et $\mathrm{grad}\,f(r) = f'(r)\vec{u_r}$, on obtient $P_{cond} = -2\pi L\lambda r\,dT/dr$, d'où un profil de température **logarithmique** $T(r)$ (Q II.8.c–e). En couplant à la loi de Newton en $r = r_e$, on trouve la résistance thermique de l'isolant et le rapport des pertes $\frac{P_{th}}{P_{th,\mathrm{isolant}}} = \frac{1}{x} + \alpha\ln x$ (Q II.9). Le terme $1/x$ (convection sur une surface croissante) peut l'emporter sur le terme $\alpha\ln x$ (conduction dans l'épaisseur) : d'où le **rayon critique** $x_m = 1/\alpha$ et le fait qu'un mauvais isolant (α petit) peut augmenter les pertes jusqu'à une épaisseur suffisante (Q II.10).

## Bilan

**Méthodes à retenir** :

- Structure électronique : Klechkowski + Pauli + Hund, exceptions des sous-couches demi-remplies/remplies (énergie d'échange) ; masse atomique naturelle = moyenne pondérée des isotopes (Q I.1–I.5).
- Électrochimie : loi de Nernst, droites de l'eau ($E = 1{,}23 - 0{,}06\,\mathrm{pH}$ ; $E = -0{,}06\,\mathrm{pH}$), lecture d'un diagramme E-pH, passivation par $\mathrm{Cr_2O_3}$, pile de corrosion (anode = zone déchromée, cathode = grain passif), dissolution anodique $\delta = \frac{M j_a \Delta t}{2F\rho}$ (Q I.6–I.17).
- Cristallographie : comptage des atomes et sites interstitiels d'une maille cfc, paramètre de maille par contact, masse volumique (Q I.18–I.20).
- Thermochimie : $\Delta_r G^\circ = -RT\ln K$, combinaison des équations, $K$ sur les gaz seuls, van 't Hoff, critère $Q/K$, diagramme d'existence en $\log p_{\mathrm{O_2}}$ (Q I.21–I.26).
- Thermodynamique des systèmes ouverts : bilans d'enthalpie et d'entropie en écoulement permanent, $h = cT$, $s = c\ln T$ pour un liquide incompressible (Q II.4–II.5).
- Conduction en coordonnées cylindriques : bilan sur une couronne → $P_{cond}$ constant, loi de Fourier, profil $T(r)$ logarithmique, rapport des pertes $\frac{1}{x} + \alpha\ln x$, minimum en $x_m = 1/\alpha$, rayon critique (Q II.6–II.10).
- Changements d'état : droite de fusion, fusion sous pression (Clapeyron), ordres de grandeur (Q II.1).

**Pré-requis à revoir** : règles de remplissage et énergie d'échange ; Nernst et diagrammes E-pH ; thermochimie ($\Delta_r G^\circ$, $K$, van 't Hoff) ; premier et second principes en système ouvert ; conduction thermique (loi de Fourier, géométries cylindriques) ; gaz parfait et coefficients thermoélastiques.

**Questions classiques transposables** : Q I.5 (masse atomique), Q I.7 (droites de l'eau), Q I.15–I.17 (épaisseur dissoute par corrosion), Q I.21/I.23 (pression d'équilibre d'un gaz sur un solide), Q II.1.b–c (fusion sous pression), Q II.5.b (création d'entropie dans un échangeur), Q II.9–II.10 (rayon critique d'isolant).

**Lectures graphiques** : palier de passivation de 0 à 1,1 V/ESH environ (fig. 2) ; jₐ ≈ 0,4 μA/cm² à 750 mV pour l'acier étudié et seuil de 19 μA/cm² atteint par la courbe à 11,7 % de Cr (fig. 5) ; x_m ≈ 4 et x₂ ≈ 60 pour le plâtre (fig. 12).

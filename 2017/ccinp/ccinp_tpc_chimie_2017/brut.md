# CCINP TPC — Chimie 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique de Chimie du concours CCINP, filière TPC, session 2017 (jeudi 4 mai 2017, 14 h – 18 h, durée 4 h, calculatrices autorisées). Le sujet comporte **deux problèmes indépendants** et **50 questions**, avec une annexe documentaire de 8 pages (documents 1 à 7) ; les données du problème 1 figurent en fin d'énoncé.

- **Problème 1 — Le cobalt** (Q1–Q23). Partie I (Q1–Q10) : catalyse hétérogène — structure et masse volumique d'un feuillet de MoS₂, adsorption, thermodynamique de la désulfuration de l'éthanethiol (K° à 620 K, effets de T et de P, rôle du catalyseur), distillation du mélange butane–hexane (document 2 : courbes d'ébullition et de rosée à 27,6 bars). Partie II (Q11–Q23) : réactivité des complexes de cobalt — cinétique d'échange de ligands (document 3, mécanismes de type SN1/SN2), cycle catalytique de l'hydroformylation (document 4), liaison métal–carbonyle (document 5).
- **Problème 2 — L'haplophytine** (Q24–Q50). Partie I (Q24–Q31) : extraction et isolement (caractère amphotère, lavages acido-basiques, pouvoir rotatoire, recristallisation, spectroscopies UV et IR — document 6). Partie II (Q32–Q50) : synthèse totale (document 7) — auxiliaire chiral, réaction de Mannich, couplage par organozincique, mésylation, oxydation au PCC.

**Limite de la source** : `sujet.txt` est une extraction texte sans OCR des figures. Les figures 1 à 3 et les schémas des documents 1 (maille de MoS₂), 4 (cycle catalytique), 5 (diagramme d'OM) et 7 (schéma de synthèse) sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée, avec la limite signalée (voir la revue).

## Problème 1 — Le cobalt · Partie I — Catalyse hétérogène (Q1–Q10)

### Q1
#### Solution
La maille élémentaire du feuillet de MoS₂ (structure hexagonale, document 1) contient un motif MoS₂ :

$$\boxed{\text{1 atome de Mo et 2 atomes de S par maille élémentaire}}$$

Comptage sur la vue de dessus : les atomes de Mo aux sommets du losange en pointillés comptent pour 1 au total, et les deux atomes de S associés à ce molybdène comptent pour 2. Cohérence : le volume donné V = 53,2×10⁻³ nm³ correspond bien à une unité MoS₂ (vérifié par la masse volumique calculée en Q2, ≈ 5,0 g·cm⁻³, valeur connue de MoS₂).

### Q2
#### Solution
Masse molaire du motif : M = M_Mo + 2 M_S = 95,94 + 2×32,07 = 160,08 g·mol⁻¹.

$$V_{maille} = 53{,}2\times10^{-3}\ \mathrm{nm^3} = 5{,}32\times10^{-29}\ \mathrm{m^3}$$

$$\rho = \frac{M/N_A}{V_{maille}} = \frac{160{,}08\times10^{-3}}{6{,}022\times10^{23}\times5{,}32\times10^{-29}}\ \mathrm{kg\cdot m^{-3}}$$

$$\boxed{\rho \approx 5{,}0\times10^{3}\ \mathrm{kg\cdot m^{-3}} = 5{,}0\ \mathrm{g\cdot cm^{-3}}}$$

(valeur calculée : 4996 kg·m⁻³)

### Q3
#### Solution
L'**adsorption** est la fixation de molécules (adsorbat) à la surface d'un solide (adsorbant) : physisorption (interactions de van der Waals, faible et réversible) ou chimiosorption (liaisons chimiques, plus forte). Exemple : l'éthanethiol s'adsorbe sur le catalyseur Co–MoS₂/Al₂O₃ par le doublet du soufre, qui se coordine aux atomes de cobalt de bordure des feuillets (chimiosorption) ; cette adsorption affaiblit la liaison C–S et prépare la réaction avec H₂.

### Q4
#### Solution
Réaction : $\mathrm{C_2H_5SH(g) + H_2(g) \rightleftharpoons C_2H_6(g) + H_2S(g)}$.

$$\Delta_r H^\circ = \Delta_f H^\circ(\mathrm{C_2H_6}) + \Delta_f H^\circ(\mathrm{H_2S}) - \Delta_f H^\circ(\mathrm{C_2H_5SH})$$

$$\Delta_r H^\circ = -84{,}5 - 20{,}6 + 46{,}2 = -58{,}9\ \mathrm{kJ\cdot mol^{-1}}$$

$$\Delta_r S^\circ = 230{,}0 + 205{,}8 - 296{,}2 - 130{,}6 = +9{,}0\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}$$

$$\Delta_r G^\circ(620\ \mathrm{K}) \approx \Delta_r H^\circ - T\,\Delta_r S^\circ = -58{,}9\times10^{3} - 620\times9{,}0\ \mathrm{J\cdot mol^{-1}}$$

$$\Delta_r G^\circ(620\ \mathrm{K}) \approx -64{,}5\ \mathrm{kJ\cdot mol^{-1}}$$

$$K^\circ = \exp\!\left(-\frac{\Delta_r G^\circ}{RT}\right) = \exp\!\left(\frac{64{,}5\times10^{3}}{8{,}314\times620}\right) = e^{12{,}5}$$

$$\boxed{K^\circ(620\ \mathrm{K}) \approx 2{,}7\times10^{5}}$$

**Commentaire** : K° ≫ 1, l'équilibre est très déplacé vers les produits à 620 K : la désulfuration est quasi totale dans les conditions standard (approximation d'Ellingham : Δ_rH° et Δ_rS° supposées constantes entre 298 K et 620 K).

### Q5
#### Solution
La réaction est **exothermique** (Δ_rH° < 0). Par la loi de van't Hoff, $\frac{d\ln K^\circ}{dT} = \frac{\Delta_r H^\circ}{RT^2} < 0$ : augmenter T **diminue** K°. La haute température défavorise donc le rendement thermodynamique. Elle est néanmoins choisie pour des raisons **cinétiques** : la vitesse augmente fortement avec T (loi d'Arrhenius) et l'activation (rupture des liaisons C–S et H–H) exige une température élevée. C'est un compromis cinétique.

### Q6
#### Solution
Bilan des gaz : Δν_gaz = (1 + 1) − (1 + 1) = 0. Pour des gaz parfaits, la pression n'a **aucun effet** sur K° ni sur la composition d'équilibre (Le Chatelier : aucun membre de l'équation n'a moins de moles de gaz). L'intérêt de la haute pression (≈ 100 bars) est **cinétique et pratique** : pressions partielles élevées en H₂ et en réactif, donc vitesse de réaction plus grande, et maintien d'un fort excès de H₂ sur le catalyseur. La pression améliore la vitesse (et le rendement effectif) mais pas la constante d'équilibre.

### Q7
#### Solution
Le catalyseur n'a **aucune influence sur K°** : K° est une constante thermodynamique qui ne dépend que de la température. Le catalyseur abaisse l'énergie d'activation (chemin réactionnel alternatif) et accélère la réaction dans les deux sens, sans déplacer l'équilibre.

### Q8
#### Solution
Butane et hexane sont deux alcanes voisins : interactions intermoléculaires comparables (forces de London), donc solution **idéale** (loi de Raoult). Les données du document 2 le confirment : courbes T_e(x) et T_r(x) régulières et monotones, T_e < T_r partout, sans extremum ni croisement (pas d'azéotrope).

$$\boxed{\text{le mélange butane-hexane est (quasi) idéal, sans azéotrope}}$$

### Q9
#### Solution
Pour un mélange équimolaire ($x_{butane} = 0{,}5$), lecture du document 2 (courbe d'ébullition) :

$$\boxed{T_{\text{éb. commençante}} = 174{,}5\ ^\circ\mathrm{C}}$$

La vapeur en équilibre avec le liquide $x = 0{,}5$ à cette température a la composition y lue sur la courbe de rosée à $T_r = 174{,}5\ ^\circ\mathrm{C}$ (entre x = 0,6 : 180,9 °C et x = 0,7 : 171,2 °C) :

$$y_{butane} = 0{,}6 + \frac{180{,}9 - 174{,}5}{180{,}9 - 171{,}2}\times0{,}1 \approx 0{,}67$$

$$\boxed{y_{butane} \approx 0{,}66\text{–}0{,}67}$$

La vapeur est plus riche en butane ($y_{hexane} \approx 0{,}33$), constituant le plus volatil.

### Q10
#### Solution
**Méthode de McCabe–Thiele.** La courbe d'équilibre (x, y) se construit point par point à partir du document 2 : à la température T, le liquide x (tel que T_e(x) = T) est en équilibre avec la vapeur y (telle que T_r(y) = T). On obtient par exemple : (0,1 ; 0,15), (0,2 ; 0,29), (0,3 ; 0,43), (0,4 ; 0,56), (0,5 ; 0,67), (0,6 ; 0,76), (0,7 ; 0,83), (0,8 ; 0,90), (0,9 ; 0,95). La volatilité relative, $\alpha = \frac{y(1-x)}{x(1-y)}$, vaut ≈ 2 (par exemple à x = 0,5 : α ≈ 0,67/0,33 ≈ 2,0).

À reflux total (droite opératoire = diagonale), le nombre minimal de plateaux (formule de Fenske), pour un distillat $x_D = 0{,}99$ en butane et un fond $x_B = 0{,}01$ (hypothèse de récupération symétrique) :

$$N_{min} = \frac{\ln\!\left[\dfrac{x_D}{1-x_D}\cdot\dfrac{1-x_B}{x_B}\right]}{\ln\alpha} = \frac{\ln(99\times99)}{\ln 2} \approx 13{,}3$$

$$\boxed{N_{min} \approx 13\text{–}14\ \text{plateaux théoriques à reflux total, dont environ } 7 \text{ au-dessus du plateau d'alimentation } (x_D = 0{,}99 \to x_F = 0{,}5)}$$

Le même décompte se fait graphiquement par les marches sur le diagramme (x, y) de x_D = 0,99 jusqu'au fond. À reflux fini (R fixé), il faut plus de plateaux (relation de Gilliland) ; l'énoncé ne fixant ni R ni x_B, on retient le nombre minimal à reflux total.

## Problème 1 — Le cobalt · Partie II — Réactivité des complexes de cobalt (Q11–Q23)

### Q11
#### Solution
Par analogie avec la chimie organique :

- **Mécanisme I** (substitution en une seule étape, bimoléculaire, concertée) : type **SN2** ;
- **Mécanisme II** (passage par un intermédiaire réactionnel, ici le complexe à 5 coordinences HPCo(OH₂), analogue du carbocation) : type **SN1** (dissociatif, unimoléculaire).

### Q12
#### Solution
**Mécanisme I** (étape unique élémentaire) :

$$v = k\,[\mathrm{HPCo(OH_2)_2}]\,[L]$$

**Mécanisme II**, en faisant l'hypothèse que l'intermédiaire HPCo(OH₂) est très réactif (approximation de l'état quasi stationnaire) :

$$\frac{d[\mathrm{HPCo(OH_2)}]}{dt} = k_1[\mathrm{HPCo(OH_2)_2}] - k_{-1}[\mathrm{HPCo(OH_2)}] - k_2[\mathrm{HPCo(OH_2)}][L] = 0$$

$$[\mathrm{HPCo(OH_2)}] = \frac{k_1[\mathrm{HPCo(OH_2)_2}]}{k_{-1} + k_2[L]}$$

$$v = k_2[L][\mathrm{HPCo(OH_2)}] = \frac{k_1 k_2[L]}{k_{-1} + k_2[L]}\,[\mathrm{HPCo(OH_2)_2}]$$

$$v = k_{obs}[\mathrm{HPCo(OH_2)_2}]$$

$$\boxed{k_{obs} = \frac{k_1 k_2[L]}{k_{-1} + k_2[L]}}$$

(Si au contraire la première étape est lente et limitante : $v = k_1[\mathrm{HPCo(OH_2)_2}]$, soit $k_{obs} = k_1$, indépendant de [L].)

### Q13
#### Solution
$[L]_0 = 2{,}5\times10^{-3}$ à $5{,}0\times10^{-2}\ \mathrm{mol\cdot L^{-1}}$ contre $[\mathrm{HPCo(OH_2)_2}]_0 = 2{,}0\times10^{-5}\ \mathrm{mol\cdot L^{-1}}$ : le ligand L est en **grand excès** (rapport 125 à 2500). Sa concentration reste donc pratiquement égale à $[L]_0$ pendant toute la réaction, ce qui permet des conditions de **pseudo-ordre 1** par rapport au complexe : $v = k_{obs}[\mathrm{HPCo(OH_2)_2}]$, avec $k_{obs}$ fonction de $[L]_0$ ; le suivi spectrophotométrique (Beer–Lambert) livre $k_{obs}$ pour chaque $[L]_0$.

### Q14
#### Solution
Le mécanisme I prévoit $k_{obs} = k[L]_0$, donc $k_{obs}/[L]_0 = k$ = constante. Or :

| $[L]_0$ (mol·L⁻¹) | $k_{obs}$ (s⁻¹) | $k_{obs}/[L]_0$ (L·mol⁻¹·s⁻¹) |
|---|---|---|
| 2,5×10⁻³ | 3,2 | 1280 |
| 4,1×10⁻³ | 5,5 | 1340 |
| 6,3×10⁻³ | 6,4 | 1020 |
| 1,25×10⁻² | 11,2 | 896 |
| 1,50×10⁻² | 13,8 | 920 |
| 2,50×10⁻² | 14,2 | 568 |
| 4,00×10⁻² | 12,4 | 310 |
| 5,00×10⁻² | 14,6 | 292 |

$k_{obs}/[L]_0$ varie de 292 à 1340 (facteur ≈ 4,6) et **décroît nettement** aux fortes [L] (saturation de $k_{obs}$ ≈ 14 s⁻¹) au lieu de croître linéairement :

$$\boxed{\text{les mesures de } k_{obs} \text{ sont incompatibles avec le mécanisme I}}$$

### Q15
#### Solution
Pour le mécanisme II, $k_{obs} = \frac{k_1 k_2[L]}{k_{-1}+k_2[L]}$ ; à haute [L], $k_{obs} \to k_1$. Les valeurs expérimentales plafonnent à ≈ 14 s⁻¹ (13,8 ; 14,2 ; 12,4 ; 14,6) :

$$\boxed{k_1 \approx 14\ \mathrm{s^{-1}}}$$

(À basse [L], $k_{obs} \approx \frac{k_1 k_2}{k_{-1}}[L]$ avec une pente initiale ≈ 1,3×10³ L·mol⁻¹·s⁻¹, cohérente avec la montée observée.)

### Q16
#### Solution
L'hydroformylation est l'addition de CO et H₂ sur un alcène, avec déplacement de la double liaison et formation d'un aldéhyde :

$$\mathrm{R{-}CH{=}CH_2 + CO + H_2 \longrightarrow R{-}CH_2{-}CH_2{-}CHO}$$

(exemple : propène → butanal linéaire, accompagné du 2-méthylpropanal ramifié).

### Q17
#### Solution
Le catalyseur est l'hydrure de cobalt carbonyle **HCo(CO)₄** (Co au n.o. +I), formé in situ à partir du précurseur Co₂(CO)₈ (Co au n.o. 0) et de H₂ :

$$\mathrm{Co_2(CO)_8 + H_2 \rightleftharpoons 2\ HCo(CO)_4}$$

### Q18
#### Solution
Dans le cycle du document 4 (cycle standard de l'hydroformylation au cobalt) :

- **insertion 1,2** de l'alcène dans la liaison Co–H → complexe **n-alkyle** (anti-Markovnikov) :

$$\mathrm{(CO)_3Co{-}H + RCH{=}CH_2 \to (CO)_3Co{-}CH_2{-}CH_2R}$$

- **insertion 1,1** du CO dans la liaison Co–alkyle → complexe **acyle** :

$$\mathrm{(CO)_3Co{-}CH_2CH_2R + CO \to (CO)_3Co{-}C({=}O){-}CH_2CH_2R}$$

### Q19
#### Solution
L'étape 6, vue en deux sous-étapes, fait intervenir l'**addition oxydante de H₂** sur le complexe acyle (CO)₃Co–C(=O)R (Co +I, 16 e⁻), qui donne l'intermédiaire :

$$\mathrm{(CO)_3Co(H)_2(C({=}O)R)}$$

puis l'élimination réductrice libère l'aldéhyde et régénère HCo(CO)₃. Nombre d'oxydation de Co dans l'intermédiaire : CO est neutre (ligand L), H est hydrure (−1) et l'acyle RCO est un ligand X (−1) ; le complexe étant neutre :

$$\mathrm{n.o.(Co)} + 2\times(-1) + (-1) = 0$$

$$\boxed{\mathrm{n.o.(Co) = +III}}$$

(intermédiaire octaédrique à 18 e⁻ : 3 CO + 2 H + 1 acyle.)

### Q20
#### Solution
Dans le cycle, l'échange de ligands apparaît au début : **dissociation d'un CO** de HCo(CO)₄ (→ HCo(CO)₃, 16 e⁻) puis **coordination de l'alcène** ; un CO est ensuite re-coordiné (étape 4). L'échange CO ↔ alcène procède donc par **dissociation préalable d'un ligand**, mécanisme dissociatif :

$$\boxed{\text{mécanisme de type II (dissociatif, « SN1 »), pas de type I}}$$

### Q21
#### Solution
Dans la liaison Co–C de l'alkyle, χ_C = 2,5 > χ_Co = 1,8 : la liaison est polarisée Co^δ+–C^δ−, le carbone alkyle est **nucléophile**. Le CO libre possède un doublet donneur sur le carbone (HOMO 5σ) : c'est un **nucléophile** (base de Lewis, donneur σ).

- **Étape 4** : le CO entrant se fixe sur le complexe issu de l'insertion 1,2, (CO)₃Co–CH₂CH₂R, insaturé à 16 e⁻ (site accepteur, acide de Lewis) → CO se comporte en **nucléophile** vis-à-vis du complexe (électrophile).
- **Étape 5 (insertion 1,1)** : c'est le groupe alkyle, nucléophile, qui attaque le **carbone du CO coordiné** → le CO coordiné se comporte en **électrophile**.

**Conclusion** : la coordination de CO modifie sa réactivité — de nucléophile (CO libre) il devient électrophile au carbone (CO coordiné) ; c'est l'activation du CO par coordination qui rend l'insertion 1,1 possible.

### Q22
#### Solution
D'après le document 5, CO possède des orbitales antiliantes π* (2π) vacantes, d'énergie accessible ; les orbitales 3d du cobalt (E(3d) = −7,54 eV), remplies, se recouvrent avec ces π* : il se forme une liaison π de **rétrodonation** M→L (en plus de la liaison σ L→M). Le diagramme d'OM montre l'orbitale liante métal–ligand occupée et l'orbitale antiliante vacante. CO est donc **π-accepteur** : ses π* vides acceptent la densité électronique des dπ remplies du métal.

### Q23
#### Solution
La rétrodonation peuple l'orbitale π*(CO) : elle affaiblit la liaison C≡O (ordre de liaison diminué, ν(C≡O) abaissé) et rend le carbone de CO **électrophile**, par analogie avec un carbonyle organique C=O (accepteur de nucléophiles). C'est pourquoi le groupe alkyle nucléophile attaque le carbone du CO coordiné lors de l'insertion 1,1 : la rétrodonation **active le CO coordiné** vis-à-vis des nucléophiles.

## Problème 2 — L'haplophytine · Partie I — Extraction et isolement (Q24–Q31)

### Q24
#### Solution
L'haplophytine possède des **sites basiques** (azotes aminés) et des **sites acides** (groupes OH/NH à caractère acide). En milieu acide dilué, les amines sont protonées (ammonium hydrosoluble) ; en milieu basique dilué, les sites acides sont déprotonés (alcoolate/phénolate, anion hydrosoluble) ; dans l'eau neutre, la forme neutre, non chargée et organique, est insoluble.

$$\boxed{\text{l'haplophytine est une molécule amphotère (ampholyte)}}$$

### Q25
#### Solution
La carboglace (CO₂ solide) **acidifie doucement** la phase aqueuse basique : CO₂ + H₂O ⇌ H₂CO₃ ⇌ HCO₃⁻ + H⁺. Le milieu, tamponné par le couple H₂CO₃/HCO₃⁻, est amené à pH ≈ 8 sans risque d'excès d'acide (contrairement à HCl), et à pH 8 l'haplophytine repasse sous forme neutre (précipitée), extractible au chloroforme. Le CO₂ solide se sublime : pas d'apport d'eau liquide ni d'ions.

### Q26
#### Solution
| Étape du protocole (document 6) | Phase contenant l'haplophytine | Forme |
|---|---|---|
| Extrait CHCl₃ concentré, lavé par HCl 2 mol·L⁻¹ (4×200 mL) | aqueuse (acide) | protonée (ammonium) |
| pH ajusté à 8 (Na₂CO₃), extraction au CHCl₃ (4×200 mL) | organique (CHCl₃) | neutre (base libre) |
| Lavage de la phase CHCl₃ par NaOH aqueux (4×125 mL) | aqueuse (basique) | déprotonée (anion, sel de Na) |
| pH ajusté à 8 (carboglace + HCl), extraction au CHCl₃ (3×100 mL) | organique (CHCl₃) | neutre |
| Concentré à ≈ 5 mL | organique (CHCl₃, 5 mL) | neutre |

### Q27
#### Solution
Dans « [α]²⁵_D = +109° (1–3 % chloroforme) » : [α] = **pouvoir rotatoire spécifique** ; 25 = température de mesure (25 °C) ; D = longueur d'onde de la **raie D du sodium** (λ = 589 nm) ; +109° = valeur algébrique (signe + : composé **dextrogyre**) ; (1–3 % chloroforme) = concentration (1–3 % en masse) dans le **chloroforme**, solvant de mesure.

Lien avec la structure : [α] ≠ 0 traduit une molécule **chirale** (non superposable à son image), ce qui est cohérent avec la formule de l'haplophytine : six centres stéréogènes (dont cinq quaternaires) dans un squelette polycyclique sans élément de symétrie → l'échantillon isolé de la plante est énantiomériquement pur et optiquement actif.

### Q28
#### Solution
D'après le document 6, l'haplophytine est **très soluble dans le chloroforme** et **peu soluble dans l'éthanol à 95 %** (et dans l'acétone). La recristallisation dans le mélange éthanol–chloroforme (puis ajout d'acétone) repose sur ce profil : dissolution à chaud dans le bon solvant (CHCl₃), puis cristallisation par refroidissement lent (un mois) et ajout du mauvais solvant (EtOH, acétone), qui abaisse la solubilité. Le choix des solvants est donc justifié a posteriori par les solubilités données : couple bon solvant / mauvais solvant.

### Q29
#### Solution
Montage de recristallisation : **ballon fond rond + réfrigérant à eau (montage à reflux) + chauffe-ballon** ; on porte à ébullition le minimum de solvant nécessaire pour dissoudre le solide, on laisse refroidir lentement (cristallisation), puis on filtre sur entonnoir Büchner (fiole à vide), on lave les cristaux au solvant froid et on sèche.

```text
     réfrigérant à eau
     ┌──────────────┐
     │  ↑ vapeurs   │
     │  ↓ condensat │
     └──────┬───────┘
            │
     ┌──────┴───────┐
     │    ballon    │   solvant bouillant + solide dissous
     └──────────────┘
       chauffe-ballon
```

### Q30
#### Solution
La spectroscopie d'absorption UV met en jeu des **transitions électroniques π → π*** (et n → π*). L'haplophytine absorbe dans l'UV (maxima à 220 nm et 265 nm) parce qu'elle comporte des **chromophores à liaisons conjuguées** (doubles liaisons C=C et carbonyles C=O conjugués, systèmes π étendus) : la conjugaison abaisse l'écart HOMO–LUMO dans le domaine UV, et les transitions π → π* sont permises et intenses (E¹%₁cm = 580 à 220 nm).

### Q31
#### Solution
En spectroscopie IR, la zone 3 700–3 000 cm⁻¹ est celle des vibrations d'élongation ν(O–H) et ν(N–H) (libres ou liées par liaison H) : son **absence totale** traduit l'absence de groupes OH et NH. La zone 1 850–1 620 cm⁻¹ est celle des vibrations ν(C=O) : une **absorption complexe** dans cette zone traduit plusieurs carbonyles d'environnements différents, d'où la conclusion des auteurs : « probablement **deux groupes carbonyles** » présents, et pas de OH/NH.

## Problème 2 — L'haplophytine · Partie II — Synthèse totale (Q32–Q50)

### Q32
#### Solution
Thioacrylate d'éthyle : $\mathrm{CH_2{=}CH{-}C({=}O){-}SEt}$ ; acrylate d'éthyle (ester α,β-insaturé) : $\mathrm{CH_2{=}CH{-}C({=}O){-}OEt}$. Le thioacrylate est l'**analogue soufré** de l'acrylate : le soufre remplace l'oxygène du groupe ester (thioester R–C(=O)–SR′). O et S appartiennent à la **même colonne du tableau périodique** (groupe 16, chalcogènes) : six électrons de valence, deux liaisons ; S, situé sous O, a un rayon plus grand et une électronégativité un peu plus faible, mais forme le même type de liaisons, et le squelette conjugué C=C–C=O est conservé.

### Q33
#### Solution
Le composé 3 est l'**imine chirale** formée entre l'aldéhyde 2 et la (S)-1-phényléthylamine. L'addition du thioacrylate d'éthyle sur cette imine (formation de la liaison C–C en α de l'azote, document 7) est une **réaction de Mannich** (variante « thia-Mannich » avec un thioester α,β-insaturé) :

$$\boxed{\text{réaction de Mannich}}$$

### Q34
#### Solution
Méthode (règles CIP) : classer les quatre substituants du carbone asymétrique de 5 par priorité décroissante (numéro atomique, puis règle des séquences) ; orienter le groupe de priorité 4 vers l'arrière ; le sens de parcours 1 → 2 → 3 vu de face donne **R** (horaire) ou **S** (trigonométrique). La configuration absolue de ce centre, créé lors de l'addition sur l'imine chirale, est fixée par l'auxiliaire (S) (addition diastéréosélective, voir Q35–Q36) ; le descripteur se lit sur la structure de 5 représentée dans le document 7 (figure non OCRisée : méthode donnée ici, descripteur exact signalé dans la revue).

### Q35
#### Solution
En faisant réagir directement le thioacrylate d'éthyle avec l'aldéhyde 2 (même régiosélectivité, c'est-à-dire même liaison C–C formée sur le carbone carbonyle de 2) : addition nucléophile 1,2 du thioacrylate sur l'aldéhyde, donnant le **β-hydroxy thioester** attendu — mais **sans auxiliaire chiral**, le nouveau centre stéréogène serait formé sans aucune induction asymétrique : le produit serait **racémique**.

### Q36
#### Solution
La (S)-1-phényléthylamine joue le rôle d'**auxiliaire chiral** : elle condense avec l'aldéhyde 2 pour donner l'imine chirale 3 ; l'addition du thioacrylate a alors lieu préférentiellement sur l'une des faces de l'imine (l'autre face étant masquée par les groupes Ph et Me de l'auxiliaire), conduisant à l'adduit 4 **diastéréoenrichi** ; l'hydrolyse acide (H₃O⁺, passage à 5) élimine ensuite l'auxiliaire et fournit le composé 5 **énantiomériquement enrichi**. Intérêt : contrôler la configuration absolue du centre créé (induction asymétrique).

### Q37
#### Solution
Le composé 5 est énantiomériquement enrichi : il possède un centre stéréogène de configuration fixée. Les deux isomères de 6 issus de 5 diffèrent par la configuration d'un seul centre (le second centre créé, ou l'épimérisation du premier) en présence d'un centre de configuration déjà fixée : ce sont des **diastéréoisomères** (épimères), et non des énantiomères (qui exigeraient l'inversion simultanée de tous les centres).

$$\boxed{\text{les deux isomères de 6 sont des diastéréoisomères (épimères)}}$$

### Q38
#### Solution
Dans le couplage entre l'organozincique $\mathrm{IZn(CH_2)_3NGp}$ et le composé 7 (document 7) :

- **électrophile** : le composé 7, au niveau du **carbone porteur du mésylate** (liaison C–OMs polarisée C^δ+–OMs^δ− ; OMs⁻ est un bon groupe partant) ;
- **nucléophile** : l'organozincique, au niveau du **carbone lié au zinc** (liaison C–Zn polarisée C^δ−–Zn^δ+, caractère carbanionique).

L'attaque SN2 du C–Zn sur le C–OMs forme la liaison C–C (composé 8) avec départ de OMs⁻.

### Q39
#### Solution
Un intermédiaire $\mathrm{IZn(CH_2)_3NH_2}$ à amine primaire libre n'est pas raisonnable : les protons N–H d'une amine primaire sont acides et **protoneraient le carbanion organozincique** (réaction acido-basique : R–Zn + NH₂ → R–H + amidure de zinc), ce qui détruirait le réactif organométallique ; de plus, l'amine libre réagirait avec l'électrophile 7 (N-alkylation). Le groupe protecteur Gp (amide/carbamate, sans N–H acide) supprime ces protons acides.

### Q40
#### Solution
Le couplage est **chimiosélectif** : l'organozincique ne réagit qu'avec le mésylate (substitution SN2 sur C–OMs) et **pas avec les autres fonctions électrophiles** présentes dans 7 (ester CO₂Et, thioester SEt, amine protégée NGp) : la liaison C–Zn, moins polarisée et moins basique qu'une liaison C–Mg, n'attaque pas les carbonyles d'ester. Seul le site mésylé est couplé.

### Q41
#### Solution
Schéma de la réaction entre un organomagnésien mixte et un ester (addition-élimination) :

$$\mathrm{RMgX + R'{-}C({=}O){-}OR'' \to R'{-}C(R)(OMgX){-}OR'' \to R'{-}C({=}O){-}R + Mg(OR'')X}$$

(une quantité de RMgX → cétone ; en excès, addition sur la cétone → alcool tertiaire R′C(R)₂OH.)

**Deuxième intérêt de l'organozincique** : il n'attaque pas l'ester CO₂Et (ni le thioester) de 7 — l'ester est préservé pour la suite de la synthèse, alors qu'un organomagnésien l'aurait consommé par double addition (alcool tertiaire).

### Q42
#### Solution
D'après le document 7, le passage du composé 8 au composé 9 est l'**hydrolyse du thioester** (SEt) en acide carboxylique. Réactif proposé : solution aqueuse de soude NaOH (1–2 mol·L⁻¹) ou LiOH aqueux ; conditions : chauffage, puis **acidification** (H₃O⁺) en fin de réaction pour obtenir l'acide carboxylique.

### Q43
#### Solution
Montage couramment utilisé : le **montage à reflux** (ballon fond rond + réfrigérant à eau + chauffe-ballon).

```text
     réfrigérant à eau
     ┌──────────────┐
     │  ↑ vapeurs   │
     │  ↓ condensat │
     └──────┬───────┘
            │
     ┌──────┴───────┐
     │    ballon    │   milieu réactionnel à l'ébullition
     └──────────────┘
       chauffe-ballon
```

**Intérêt** : chauffer le milieu à l'ébullition du solvant de façon prolongée **sans perte de vapeurs** (elles sont condensées et renvoyées dans le ballon) ; la température est constante (T ébullition du solvant) et la réaction peut être menée à complétude.

### Q44
#### Solution
Mécanisme de l'hydrolyse basique d'un thioester générique R–C(=O)–SR′ :

$$\mathrm{HO^- + R{-}C({=}O){-}SR' \to R{-}C(OH)(O^-){-}SR'}$$

$$\mathrm{R{-}C(OH)(O^-){-}SR' \to R{-}C({=}O){-}O^- + {}^-SR'}$$

$$\mathrm{R{-}CO_2^- + H_3O^+ \to R{-}CO_2H + H_2O}$$

(addition de HO⁻ sur le carbone carbonyle → intermédiaire tétraédrique → élimination du thiolate ⁻SR′, bon groupe partant → carboxylate, protoné en acide.)

### Q45
#### Solution
La transformation du composé 9 en composé 10 (avec la base B, document 7) est une **cyclisation intramoléculaire** : la base déprotonne le site nucléophile qui attaque intramoléculairement le carbone électrophile de la molécule. Famille de réaction :

$$\boxed{\text{substitution nucléophile intramoléculaire (SN2 de cyclisation, formation de cycle)}}$$

### Q46
#### Solution
Les deux intérêts de la transformation du groupe hydroxyle –OH de 6 en groupe méthanesulfonate –OMs (7) sont :

1. **OMs⁻ est un excellent groupe partant** : le carbone C–OMs peut subir la substitution SN2 par l'organozincique (Q38), alors que OH ne partirait pas (mauvais groupe partant) ;
2. la mésylation **masque le proton acide O–H**, qui sinon détruirait l'organométallique par réaction acido-basique (cf. Q39) et provoquerait des réactions parasites.

### Q47
#### Solution
Dans la transformation de 11 en 12 par MesSO₂Cl, la **pyridine joue le rôle de base** : elle capte le HCl formé (ce qui déplace l'équilibre et protège les fonctions sensibles), facilite la déprotonation de l'alcool, et peut catalyser la mésylation via le N-mésylpyridinium (mésylant réactif).

### Q48
#### Solution
La régiosélectivité de la mésylation (11 → 12) est **stérique** : MesSO₂Cl réagit sélectivement avec le site le plus accessible, c'est-à-dire l'hydroxyle **le moins encombré** (alcool primaire plutôt que secondaire encombré) ; l'autre OH reste libre (il est oxydé ensuite par le PCC, Q49–Q50). (Site exact figuré sur le document 7, image non OCRisée.)

### Q49
#### Solution
Le passage du composé 12 au composé 13 (au PCC) est une **oxydation ménagée d'un alcool en aldéhyde** (ou en cétone si l'alcool est secondaire) :

$$\boxed{\text{oxydation (réaction d'oxydoréduction) d'un alcool en aldéhyde/cétone}}$$

### Q50
#### Solution
**Intérêt du PCC** (C₅H₅NH⁺, CrO₃Cl⁻) : oxydant doux utilisé en milieu **anhydre** (CH₂Cl₂) ; il oxyde l'alcool primaire en **aldéhyde sans suroxydation** en acide carboxylique (pas d'eau → pas d'hydrate geminal → l'aldéhyde n'est pas oxydé davantage), à température ambiante, en tolérant les autres fonctions présentes (mésylate, ester, carbamate).

**Vérification de l'obtention de 13** : spectroscopie **IR** (disparition de la bande ν(O–H) vers 3 200–3 600 cm⁻¹ ; apparition de ν(C=O) vers 1 720–1 740 cm⁻¹ et des bandes C–H aldéhyde vers 2 700–2 850 cm⁻¹), et/ou **RMN ¹H** (proton aldéhydique vers 9–10 ppm), et/ou test à la **2,4-DNPH** (précipité orangé d'hydrazone caractéristique des aldéhydes/cétones).

## Bilan

- **Problème 1, partie I** : maille de MoS₂ = 1 Mo + 2 S (cohérent avec V = 53,2×10⁻³ nm³) ; ρ ≈ 5,0 g·cm⁻³ ; adsorption = fixation en surface (chimiosorption du thiol via S sur Co) ; désulfuration de C₂H₅SH : Δ_rH° = −58,9 kJ·mol⁻¹, Δ_rS° = +9,0 J·K⁻¹·mol⁻¹, K°(620 K) ≈ 2,7×10⁵ (quasi totale) ; T ↑ défavorable (exothermique, van't Hoff) mais cinétiquement nécessaire ; P sans effet d'équilibre (Δν_gaz = 0) ; catalyseur sans effet sur K°. Distillation butane–hexane (mélange idéal, sans azéotrope) : Téb(0,5) = 174,5 °C, y_butane ≈ 0,67 ; McCabe–Thiele à partir des courbes T_e/T_r, α ≈ 2, N_min ≈ 13–14 plateaux à reflux total (≈ 7 au-dessus de l'alimentation) pour x_D = 0,99.
- **Problème 1, partie II** : mécanismes I/II = SN2/SN1 ; mécanisme I : v = k[complexe][L] (rejeté car k_obs/[L] non constant) ; mécanisme II (AEQS) : k_obs = k₁k₂[L]/(k₋₁+k₂[L]), k₁ ≈ 14 s⁻¹ (palier) ; ligand en grand excès (pseudo-ordre 1). Hydroformylation : RCH=CH₂ + CO + H₂ → RCH₂CH₂CHO, catalyseur HCo(CO)₄ (précurseur Co₂(CO)₈) ; insertions 1,2 (alkyle) et 1,1 (acyle) ; étape 6 = addition oxydante de H₂ (intermédiaire Co(III) dihydrure-acyle) + élimination réductrice ; échange de ligands dissociatif (type II). CO : nucléophile libre (donneur σ), électrophile une fois coordiné (carbone attaqué par l'alkyle) ; π-accepteur (rétrodonation M→π* qui affaiblit C≡O et active CO).
- **Problème 2, partie I** : haplophytine amphotère (soluble en milieu acide et basique) ; lavages L/L successifs (protonée → aqueuse acide ; neutre → CHCl₃ ; déprotonée → aqueuse basique ; neutre → CHCl₃) ; carboglace = acidification tamponnée à pH 8 ; [α]²⁵_D = +109° (raie D du Na, 25 °C, dextrogyre, 1–3 % dans CHCl₃) → molécule chirale (6 centres stéréogènes) ; recristallisation éthanol–chloroforme justifiée par les solubilités (bon/mauvais solvant) ; UV : transitions π→π* de chromophores conjugués ; IR : pas de bande 3 700–3 000 cm⁻¹ (pas de OH/NH), bande complexe 1 850–1 620 cm⁻¹ (deux carbonyles).
- **Problème 2, partie II** : thioacrylate = analogue soufré de l'acrylate (S et O, même groupe 16) ; 3→4 = Mannich ; auxiliaire (S)-1-phényléthylamine = induction asymétrique (produit racémique en son absence) ; isomères de 6 = diastéréoisomères ; couplage organozincique/7 : SN2 de C–Zn sur C–OMs, chimiosélectif (ester toléré), amine protégée indispensable (sinon quench acido-basique) ; OH→OMs : meilleur groupe partant + masquage du O–H acide ; hydrolyse du thioester (montage à reflux) ; cyclisation intramoléculaire (base B) ; pyridine = base (capte HCl) dans la mésylation, régiosélectivité stérique ; PCC = oxydation ménagée anhydre alcool → aldéhyde (vérification IR/RMN ¹H/2,4-DNPH).
- **Limites** : figures et schémas des documents 1, 4, 5, 7 et figures 1–3 non OCRisés (images) → méthodes données, réponses déductibles du texte, aucune valeur graphique inventée (détail dans la revue).

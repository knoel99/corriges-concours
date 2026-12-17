# CCINP TPC — Chimie 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b6f376ebdc4362cce283c3975d8c548ffeabcaec#diff-b678a75a791fb550d0e66ee43ddbc62e9bd5d5f455bc768056167c30907d1c6f) |

## Présentation du sujet

Épreuve de Chimie du concours CCINP, filière TPC, session 2022 (code TPC3C, durée 4 h, calculatrices autorisées). Le sujet comporte **deux problèmes indépendants** et **53 questions** au total, avec des données en fin de chaque problème.

- **Problème 1 (Q1–Q29)** — *La radiochimie au service de la tomographie par émission de positons* : principe de la TEP (désintégration β+, carbone 11 et fluor 18), synthèse de la [¹¹C]fotémustine (acido-basicité d'un C–H α d'un phosphonate, alkylation, hydrolyse d'imine, isocyanate, ion nitrosonium et diagramme d'OM, CCM) et synthèse du [¹⁸F]FDG (addition électrophile sur un glycal, SN2, stéréochimie, protection/déprotection d'esters) ;
- **Problème 2 (Q30–Q53)** — *Autour de l'imidazole* : solution tampon et titrage pH-métrique de l'histidine, complexation des ions Ag⁺ (constantes de formation, dismutation, van't Hoff, entropie), catalyse de l'hydrolyse de l'acétate de 4-nitrophényle (ordre apparent, méthode de Guggenheim, AEQS) et solvants eutectiques profonds imidazole–APTS (diagramme binaire, liaison hydrogène, loi de Henry).

**Lectures graphiques** : les valeurs tirées des figures 5, 6 et 9 (pKa, maximum de la courbe b, points du diagramme binaire) sont lues à la précision du tracé.

## Problème 1 — La radiochimie au service de la tomographie par émission de positons

## Partie I — Principe de la tomographie par émission de positons (TEP)

### Q1
#### Solution
Le fluor a pour numéro atomique Z = 9. Un atome de fluor 18 comporte donc **9 protons**, **9 électrons** (atome neutre) et A − Z = 18 − 9 = **9 neutrons**.

### Q2
#### Solution
Le nucléide le plus courant du carbone est le **carbone 12** (¹²C, abondance naturelle ≈ 99 %). Il diffère du carbone 11 par son nombre de neutrons : 6 neutrons pour ¹²C contre 5 pour ¹¹C, à nombre de protons identique (Z = 6). Les deux nucléides sont des **isotopes** : même élément chimique (même Z), nombre de neutrons différent.

### Q3
#### Solution
Les équations (1) et (2) modélisent des **désintégrations β+** (émission d'un positon e⁺ et d'un neutrino). Par conservation du nombre de masse A et du numéro atomique Z :

- équation (1) : A(X) = 11 et Z(X) = 6 − 1 = 5, donc **X = ¹¹B** (bore 11) ;
- équation (2) : A(Y) = 18 et Z(Y) = 9 − 1 = 8, donc **Y = ¹⁸O** (oxygène 18).

X et Y sont les **nucléides fils** issus de la désintégration.

### Q4
#### Solution
Pour un photon, E = hν = hc/λ : une énergie plus grande correspond à une fréquence plus grande et donc à une **longueur d'onde plus petite**. La longueur d'onde d'un photon γ est donc **plus petite** (inférieure) que celle d'un photon infrarouge.

### Q5
#### Solution
La **demi-vie** t₁/₂ d'un radionucléide est la durée au bout de laquelle la moitié des noyaux initialement présents se sont désintégrés : N(t) = N₀ exp(−λt) avec λ = ln 2 / t₁/₂. Une demi-vie plus longue (¹⁸F : 109,8 min, contre 20,4 min pour ¹¹C) laisse **plus de temps pour synthétiser le radiotraceur, le transporter et réaliser l'examen** tout en conservant une activité suffisante ; elle permet aussi une production centralisée et une livraison du traceur loin du cyclotron (le carbone 11, à vie très courte, impose au contraire une chimie ultra-rapide sur place).

### Q6
#### Solution
Il vaut mieux que le parcours moyen des positons soit **plus court** : l'annihilation positon–électron a alors lieu plus près du site d'émission, ce qui améliore la localisation de la cible et donc la **résolution spatiale** de l'image TEP.

### Q7
#### Solution
Le carbone 11 et le carbone 12 sont deux isotopes du même élément (Z = 6) : ils possèdent la **même structure électronique**, donc les mêmes propriétés chimiques. Remplacer un atome de ¹²C par un atome de ¹¹C dans une molécule ne change pas sa chimie vis-à-vis de la cible : le radiotraceur a le même comportement que son analogue non marqué.

## Partie II — Exemple de la synthèse d'un radiotraceur à base de ¹¹C : la [¹¹C]fotémustine

### Q8
#### Solution
Le sel 3 est le carbanion lithié (EtO)₂P(=O)–CH⁻–N=CH–Ph (formule LiC₁₂H₁₇NO₃P). L'alkylation par ¹¹CH₃I a lieu au carbone (substitution nucléophile de I⁻) et fournit l'imine 4 :

$$\boxed{(EtO)_2P(=O)-CH(^{11}CH_3)-N=CH-C_6H_5}$$

### Q9
#### Solution
La transformation de 2 en 3 est une **réaction acido-basique** : le butyllithium BuLi, base conjuguée du butane (couple BuH/Bu⁻, pKa(BuH) ≈ 50), déprotonne le groupe CH₂ de 2 situé entre le phosphonate et l'imine ; le carbanion 3 formé est stabilisé par le groupe P=O (et par la C=N), ce qui rend ce C–H acide. Le couple acide/base mis en jeu côté substrat est (2/3). Le THF **anhydre** est un solvant **aprotique** : il dissout BuLi et solvate Li⁺, mais ne possède aucun proton acide susceptible de détruire la base (avec de l'eau : Bu⁻ + H₂O → BuH + HO⁻, réaction instantanée).

### Q10
#### Solution
Dans la séquence 1, la cétone R₁COR₂ est l'**électrophile** (site : le **carbone de la liaison C=O**, porteur d'une charge partielle δ+ car O est plus électronégatif que C) et l'amine primaire R₃NH₂ est le **nucléophile** (site : le **doublet non liant de l'azote**). Dans la séquence 2, le milieu acide (H⁺) **protone le groupe OH de l'hémiaminal**, ce qui en fait un bon groupe partant (H₂O) et permet la déshydratation conduisant à la double liaison C=N de l'imine. H⁺, consommé dans la première étape puis régénéré dans la dernière, est un **catalyseur**.

### Q11
#### Solution
**Mécanisme 1bis (hémiacétal, catalyse acide)** : (1) protonation de l'oxygène du carbonyle, qui donne R₁R₂C=OH⁺ (activation électrophile du carbone) ; (2) addition nucléophile de l'alcool ROH sur ce carbone ; (3) déprotonation, qui donne l'hémiacétal R₁R₂C(OH)(OR) et régénère H⁺. Toutes les étapes sont renversables. **Interprétation de la différence** : l'alcool est un nucléophile médiocre, il ne s'additionne efficacement que sur un carbonyle activé par protonation. L'amine est plus nucléophile (N est moins électronégatif que O, son doublet est plus disponible) : elle s'additionne directement sur le carbonyle non activé, puis un transfert de proton donne l'hémiaminal (séquence 1). De plus, un milieu acide fort protonerait l'amine en ammonium, qui n'est plus nucléophile.

### Q12
#### Solution
On utilise un montage de **Dean-Stark** : ballon contenant la cétone, l'amine (léger excès) et un catalyseur acide (APTS) dans le toluène porté à reflux ; une colonne de Dean-Stark (décanteur latéral) piège l'eau formée (azéotrope toluène–eau) au fur et à mesure. Par déplacement de l'équilibre (principe de Le Chatelier), le rendement en imine est bon.

```text
         ┌─────────────┐
         │ réfrigérant │  (circulation d'eau)
         │    à eau    │
         └──────┬──────┘
 ┌──────────────┴──┐
 │ tube décanteur  ├──────────┐  bras latéral : montée des vapeurs,
 │ gradué :        │          │  retour du toluène par trop-plein
 │  toluène (haut) │     ┌────┴─────────┐
 │  eau (bas)      │     │    ballon    │  cétone + amine + APTS
 └────────┬────────┘     │              │  dans le toluène
       robinet           └──────────────┘
 (soutirage de l'eau)     chauffe-ballon
```

### Q13
#### Solution
L'hydrolyse acide de l'imine 4, (EtO)₂P(=O)–CH(¹¹CH₃)–N=CH–Ph, fournit l'ammonium 5 et libère le carbonyle du « masquage » : le **sous-produit est le benzaldéhyde Ph–CHO**. **Intérêt de partir de l'imine** : l'imine masque la fonction amine (il n'y a plus de N–H acide), de sorte que BuLi déprotonne le CH₂ en α du phosphonate et que l'alkylation par ¹¹CH₃I a lieu au **carbone** (et non sur l'azote, comme ce serait le cas en partant directement de l'amine libre). L'hydrolyse acide régénère ensuite l'amine sous forme d'ammonium 5.

### Q14
#### Solution
Dans ClCH₂CH₂N=C=O, le **site électrophile est le carbone central du groupe isocyanate N=C=O** : entouré de deux atomes électronégatifs (N et O), il porte une charge partielle δ+ importante.

### Q15
#### Solution
**Mécanisme** : le doublet non liant de l'azote de R–NH₂ attaque le carbone électrophile de l'isocyanate, donnant l'adduit zwitterionique R–NH₂⁺–C(O⁻)=N–CH₂CH₂Cl ; un transfert de proton de l'azote vers l'azote de l'isocyanate conduit à l'urée :

$$R-NH_2 + ClCH_2CH_2NCO \rightarrow R-NH-C(=O)-NH-CH_2CH_2Cl$$

(7). **Intérêt de l'étape 5 → 6** : la déprotonation de l'ammonium 5 par K₂CO₃ libère l'amine R–NH₂, dont le doublet non liant redevient disponible ; l'ammonium NH₃⁺, lui, n'est pas nucléophile.

### Q16
#### Solution
L'ion nitrosonium NO⁺ possède 10 électrons de valence. Ses formes limites prépondérantes sont :

- N≡O⁺ (liaison triple, octets respectés sur N et O, charge + portée par O) — forme prépondérante ;
- ⁺N=O (liaison double, charge + portée par N, sextet sur N).

L'hybride de résonance présente une liaison N–O d'ordre compris entre 2 et 3 (proche de 3, la forme N≡O⁺ étant prépondérante) et une charge + **délocalisée sur N et O**. Les **sites électrophiles sont N et O**, atomes porteurs de la charge positive dans les formes limites.

### Q17
#### Solution
Chaque atome (N et O) apporte ses 4 OA de valence : 2s, 2pₓ, 2p_y, 2p_z, soit **8 OA au total**. Par combinaison linéaire (LCAO), 8 OA donnent **8 OM** (autant d'OM que d'OA), ce qui correspond bien aux OM n° 1 à 8 du tableau 2.

### Q18
#### Solution
Les OM de type π résultent de l'interaction des 2p **perpendiculaires à l'axe internucléaire (Oz)** : 2pₓ(N) avec 2pₓ(O), et 2p_y(N) avec 2p_y(O). Chaque couple fournit une OM liante π et une OM antiliante π* (chaque paire est doublement dégénérée). Diagramme d'interaction à deux niveaux : comme O est plus électronégatif que N, E(2p de O) < E(2p de N) ; l'OM liante π est plus proche de l'OA de O, l'OM antiliante π* plus proche de l'OA de N. Report des données : **π = OM n° 3 et 4 à −28,9 eV** ; **π* = OM n° 6 et 7 à −9,6 eV**.

### Q19
#### Solution
NO⁺ possède 10 électrons de valence, d'où la configuration à l'état fondamental :

$$(1)^2(2)^2(3)^2(4)^2(5)^2$$

soit, en notation moléculaire :

$$(\sigma_{2s})^2(\sigma^*_{2s})^2(\pi_{2p})^4(\sigma_{2p})^2$$

HOMO = OM n° 5 (σ, −26,1 eV) ; LUMO = OM n° 6 et 7 (π*, −9,6 eV). Ordre de liaison : (8 − 2)/2 = 3 (liaison triple).

### Q20
#### Solution
Sous contrôle orbitalaire, le site électrophile de NO⁺ est l'atome portant le **plus grand coefficient dans la LUMO (π*, OM 6–7)** : pour une OM antiliante, ce coefficient est plus grand sur l'atome le **moins électronégatif**, c'est-à-dire **l'azote** de NO⁺ ; la figure 2 le confirme (cas d et e : lobes plus développés sur N). L'attaque du doublet de l'azote de l'urée 7 sur l'azote de NO⁺ forme bien la liaison N–N du produit 1 (N-nitrosourée), conforme au résultat expérimental. **Conclusion** : la transformation 7 → 1 est bien sous **contrôle orbitalaire**, et le site électrophile impliqué est l'azote de NO⁺.

### Q21
#### Solution
Allure de la plaque à l'échelle (10 cm entre la ligne de dépôt et le front du solvant) ; Rf = hauteur de la tache / 10 cm :

```text
          A       B       C       D
10 cm ─────────────────────────────────  front du solvant
 9 cm
 8 cm
 7 cm     ●                       ●      A et D : 7,0 cm
 6 cm                     ●              C : 5,6 cm
 5 cm
                  ●                      B : 4,5 cm
 4 cm
 3 cm
 2 cm
 1 cm
 0 cm ────x───────x───────x───────x────  ligne de dépôt
```

Chaque tache est à la verticale de son dépôt.

### Q22
#### Solution
**Non, pas simplement.** Qualitativement, la silice (stationnaire polaire) retient d'autant plus un composé qu'il est polaire et capable de liaisons hydrogène ; l'ordre des Rf croissants B (0,45) < C (0,56) < D (0,70) traduit une polarité décroissante (amine 6 > urée 7 > fotémustine 1). Mais plusieurs groupes polaires interviennent simultanément et aucun critère simple ne permet de prévoir rigoureusement cet ordre.

### Q23
#### Solution
Le dépôt A (produit 1) ne donne **qu'une seule tache**, au même Rf (0,70) que la référence D de fotémustine non marquée : le produit synthétisé est bien la [¹¹C]fotémustine, et aucune tache aux Rf de 6 (0,45) ou de 7 (0,56) n'apparaît. **Conclusion** : la synthèse de 1 s'est déroulée complètement et le produit obtenu est pur (au sens de la CCM).

## Partie III — Exemple de la synthèse d'un radiotraceur à base de ¹⁸F : le [¹⁸F]FDG

### Q24
#### Solution
Le dibrome Br₂ s'additionne sur la double liaison C1=C2 du glycal 9 : addition électrophile passant par l'**ion bromonium ponté**, ouvert ensuite par Br⁻ sur la face opposée (attaque anti). Les deux atomes de brome sont donc en **trans** (addition anti, stéréospécifique). Les deux faces de la double liaison de 9, molécule chirale, ne sont pas équivalentes : le pont peut se former au-dessus ou au-dessous du cycle. On obtient donc **deux dibromures trans, diastéréoisomères** l'un de l'autre, en quantités a priori inégales (Br de C1 au-dessus et Br de C2 au-dessous du cycle, ou l'inverse). Dans 10 comme dans 10bis (schéma 4), les deux atomes de fluor sont au contraire **du même côté du cycle** : tous deux au-dessous dans 10, tous deux au-dessus dans 10bis. L'addition de F₂ est une addition **syn** : **ce mécanisme n'est pas suivi** (pas d'ion ponté ouvert en anti ; le fluor, très électronégatif, ne forme pas d'ion fluoronium).

### Q25
#### Solution
Dans 8, la liaison C1–OH est ondulée : le carbone C1 (carbone hémiacétalique) est obtenu sous ses deux configurations. Les deux isomères de 8 sont les deux **anomères** : on reprend la chaise de la figure 3 en plaçant le groupe OH de C1 en position **axiale** (anomère α) ou **équatoriale** (anomère β), les autres substituants restant équatoriaux.

| Carbone du cycle | C1 | C2 | C3 | C4 | C5 |
|---|---|---|---|---|---|
| Substituant | OH | ¹⁸F | OH | OH | CH₂OH |
| Anomère α | axial (vers le bas) | équatorial | équatorial | équatorial | équatorial |
| Anomère β | équatorial | équatorial | équatorial | équatorial | équatorial |

**Lien d'isomérie** : ils ne diffèrent que par la configuration d'un seul des carbones asymétriques (C1) : ce sont des **diastéréoisomères** (épimères en C1, appelés anomères). Les constituants 8 et 8bis, eux, sont épimères en C2.

### Q26
#### Solution
Le carbone C2 a la même configuration dans les deux anomères de 8 ; on raisonne sur la représentation de Fischer de la forme ouverte (configuration gluco : F à droite, H à gauche). Priorités CIP au carbone C2 portant F : F (Z = 9) = **1** ; C1, lié à (O, O, H), est prioritaire sur C3, lié à (O, C, H), donc C1 = **2** et C3 = **3** ; H = **4**. En représentation de Fischer, H (4) est en horizontal (vers l'observateur) : le sens apparent 1 → 2 → 3 est inversé. On obtient la configuration **R** :

$$\boxed{\text{descripteur stéréochimique de C2 dans 8 : } (2R)}$$

(dans 8bis, de configuration manno, C2 est (2S)).

### Q27
#### Solution
Les étapes 11 → 12 poursuivent **deux objectifs** : (1) **protéger** les hydroxyles autres que celui de C2 sous forme d'esters acétate (AcO), non nucléophiles, et assurer la solubilité du substrat en milieu organique ; (2) transformer l'OH de C2 en **triflate (OTf)**, excellent groupe partant, pour permettre ensuite la substitution nucléophile par ¹⁸F⁻ en C2.

### Q28
#### Solution
La transformation de 12 en 13 est une **substitution nucléophile SN2** : ¹⁸F⁻ attaque le carbone C2 par la face opposée à la liaison C–OTf, avec départ simultané du triflate CF₃SO₃⁻ (excellent groupe partant). La SN2 étant stéréospécifique (inversion de Walden), on obtient un **seul stéréoisomère** 13, le fluor se retrouvant en position équatoriale (configuration gluco) — ce qui justifie la stéréochimie observée de 13.

### Q29
#### Solution
Passer de 13 à 8 consiste à **déprotéger les quatre esters acétate** (en C1, C3, C4 et C6) : hydrolyse basique (saponification par NaOH aqueux, puis neutralisation) ou hydrolyse acide (H₂O, H⁺, comme dans la première synthèse). **Mécanisme de la saponification**, écrit pour un ester R–O–CO–CH₃ : (1) addition nucléophile de HO⁻ sur le carbone du groupe C=O, qui donne l'intermédiaire tétraédrique R–O–C(O⁻)(OH)–CH₃ ; (2) élimination de l'alcoolate R–O⁻, qui reforme la liaison C=O et donne CH₃COOH ; (3) réaction acido-basique quantitative entre CH₃COOH et R–O⁻, qui donne l'ion acétate CH₃COO⁻ et l'alcool R–OH et rend la transformation totale. Les quatre groupes AcO de 13 sont ainsi remplacés par des groupes OH, ce qui donne le [¹⁸F]FDG 8.

## Problème 2 — Autour de l'imidazole

## Partie I — L'imidazole en solution aqueuse

### Q30
#### Solution
Quantités introduites pour 1 L de solution : n(imidazole) = 3,404/68,08 = 5,00×10⁻² mol ; n(HCl) = 0,886/36,46 = 2,43×10⁻² mol. HCl protonise l'imidazole (pKa du couple imidazolium/imidazole = 7,0) : il se forme n(ImH⁺) = 2,43×10⁻² mol et il reste n(Im) = 5,00×10⁻² − 2,43×10⁻² = 2,57×10⁻² mol. Par la formule de Henderson-Hasselbalch :

$$pH = 7,0 + \log\frac{[Im]}{[ImH^+]} = 7,0 + \log\frac{2,57\times10^{-2}}{2,43\times10^{-2}} = 7,0 + \log(1,058)$$

$$\boxed{pH \approx 7,02 \approx 7,0}$$

La recette donne bien la solution tampon de pH 7,0 annoncée.

### Q31
#### Solution
On a ajouté 1,5 mmol de H⁺ pour 0,75 mmol d'histidine, soit **2 équivalents d'acide** : l'histidine est ainsi entièrement convertie en sa forme la plus acide **HisH₃²⁺** (COOH, imidazolium et NH₃⁺ protonés). Le titrage par la soude part ainsi de la forme la plus acide : les **trois acidités sont dosées successivement** sur une seule courbe, ce qui donne accès à tous les couples de l'histidine.

### Q32
#### Solution
Bilan de matière initial : n(His) = 15×10⁻³ L × 0,05 mol·L⁻¹ = 0,75 mmol ; n(H⁺) = 15×10⁻³ × 0,1 = 1,5 mmol = 2 n(His). Chaque molécule d'histidine fixe 2 H⁺ sur ses deux sites basiques : au début du titrage, l'histidine est donc sous la forme **HisH₃²⁺** (acide assez fort, pKa = 1,8, donc en partie dissocié : le pH initial, voisin de 2, est proche de ce pKa). Le titrage par NaOH à 2 mol·L⁻¹ neutralise successivement les trois protons acides : HisH₃²⁺ → HisH₂⁺ → HisH → His⁻. La courbe présente trois zones tampon et trois sauts de pH, aux volumes équivalents V₁ = 0,75/2 = 0,375 mL, V₂ = 0,750 mL et V₃ = 1,125 mL — ce que montre la figure 5 (sauts vers 0,37 mL, 0,74 mL et 1,11 mL).

### Q33
#### Solution
À la demi-équivalence de chaque saut, pH = pKa (les formes acide et basique du couple sont en concentrations égales). Lecture sur la figure 5 : à V = (V₁ + V₂)/2 ≈ 0,56 mL, pH ≈ 6,2, donc **pKa₂ (HisH₂⁺/HisH) ≈ 6,2** ; à V = (V₂ + V₃)/2 ≈ 0,94 mL, pH ≈ 9,4, donc **pKa₃ (HisH/His⁻) ≈ 9,4**. La lecture se fait à 0,2 unité près (valeurs tabulées à 25 °C : 6,0 et 9,2).

### Q34
#### Solution
Diagramme de prédominance de l'histidine (pH croissant) :

- pH < 1,8 : **HisH₃²⁺** domine ;
- 1,8 < pH < 6,2 : **HisH₂⁺** domine ;
- 6,2 < pH < 9,4 : **HisH** domine ;
- pH > 9,4 : **His⁻** domine.

### Q35
#### Solution
À faible [L], c'est l'ion Ag⁺ libre qui domine (fraction molaire 1) ; à forte [L], c'est le complexe à deux ligands [AgL₂]⁺ qui domine (fraction → 1) ; le complexe à un ligand [AgL]⁺ est une espèce intermédiaire dont la fraction passe par un maximum. D'où : **a = Ag⁺**, **b = [AgL]⁺**, **c = [AgL₂]⁺**.

### Q36
#### Solution
La courbe b est une « cloche » dont le maximum (≈ 0,16) reste très inférieur à 1 : l'espèce intermédiaire [AgL]⁺ n'est jamais majoritaire, elle est **peu stable** (le second ligand se fixe plus facilement que le premier) et tend à se dismuter. Équation (0) de dismutation :

$$2[AgL]^+ \rightleftharpoons Ag^+ + [AgL_2]^+$$

### Q37
#### Solution
La réaction (0) s'obtient par (2) − (1), donc K(0) = Kf₂/Kf₁ :

$$K(0) = \exp(3,75 - 2,96) = \exp(0,79) \approx 2,2$$

K(0) > 1 : la dismutation de [AgL]⁺ est favorisée — l'intermédiaire est thermodynamiquement peu stable vis-à-vis de Ag⁺ + [AgL₂]⁺ ; la valeur modérée de K(0) explique toutefois que la courbe b présente bien un maximum (l'espèce existe).

**Remarque** : sur la figure 6, les courbes a et c se croisent vers log [L] ≈ −3,35, ce qui correspond à β₂ ≈ 10^6,7 ; les valeurs 2,96 et 3,75 de l'énoncé sont donc vraisemblablement des logarithmes décimaux (on aurait alors K(0) = 10^0,79 ≈ 6,2, en accord avec le maximum de 0,16 de la courbe b). On conserve ici les données telles qu'elles sont écrites (ln).

### Q38
#### Solution
La réaction (3) = (1) + (2), donc β₂ = Kf₁ × Kf₂ :

$$\beta_2(298\ \text{K}) = \exp(2,96 + 3,75) = \exp(6,71) \approx 8,2\times10^2$$

À 293 K, avec ΔrH°(3) = −29,4 − 36,9 = −66,3 kJ·mol⁻¹ supposée indépendante de T (van't Hoff) :

$$\ln\frac{\beta_2(293)}{\beta_2(298)} = -\frac{\Delta_rH^\circ}{R}\left(\frac{1}{293,15} - \frac{1}{298,15}\right) = +0,456$$

$$\beta_2(293\ \text{K}) = \exp(6,71 + 0,456) = \exp(7,17) \approx 1,3\times10^3$$

**Comparaison** : β₂ augmente quand la température diminue, ce qui est cohérent avec une complexation **exothermique** (ΔrH° < 0).

### Q39
#### Solution
À 298,15 K : ΔrG°(3) = −RT ln β₂ = −8,314 × 298,15 × 6,71 ≈ −16,6 kJ·mol⁻¹. Alors :

$$\Delta_rS^\circ = \frac{\Delta_rH^\circ - \Delta_rG^\circ}{T} = \frac{-66\,300 + 16\,600}{298,15} \approx -1,7\times10^2\ \text{J·K}^{-1}\text{·mol}^{-1}$$

Le signe **négatif** est conforme à l'attente : la réaction fait passer 3 particules libres (Ag⁺ + 2 L) à 1 complexe, avec perte d'entropie de translation.

## Partie II — Utilisation de l'imidazole comme catalyseur

### Q40
#### Solution
Bilan de la séquence réactionnelle (l'imidazole, catalyseur, est régénéré en fin de cycle) :

$$\boxed{CH_3COO-C_6H_4NO_2 + H_2O \rightarrow CH_3COOH + HO-C_6H_4NO_2}$$

(hydrolyse de l'acétate de 4-nitrophényle en acide acétique et 4-nitrophénol).

### Q41
#### Solution
Si Im est en **fort excès** devant l'ester, [Im] varie très peu au cours de la réaction et peut être considérée comme constante : v = k_obs [R′COOR] avec

$$\boxed{k_{obs} = k_0 + k_{cat}[Im]}$$

La réaction est alors d'**ordre apparent 1** par rapport à l'ester (pseudo-premier ordre).

### Q42
#### Solution
Seul RO⁻ absorbe significativement à 400 nm (loi de Beer-Lambert) : A(t) = εℓ[RO⁻](t). Comme RO⁻ est formé à 1:1 à partir de l'ester, [RO⁻](t) = x(t) (avancement volumique) et, réaction totale, [RO⁻]final = c₀ (A_f désigne l'absorbance finale, notée A∞ dans l'énoncé). Donc :

$$A(t) = \varepsilon\ell\,x(t)$$

$$A_f = \varepsilon\ell\,c_0$$

$$\boxed{A(t) = A_f\,\frac{x(t)}{c_0}}$$

### Q43
#### Solution
Pour une réaction d'ordre apparent 1, x(t) = c₀(1 − e^(−k_obs t)), donc A(t) = A_f(1 − e^(−k_obs t)). Alors :

$$A(t+\Delta t) - A(t) = A_f\left(1 - e^{-k_{obs}\Delta t}\right)e^{-k_{obs}t}$$

puis, en logarithmes décimaux :

$$\log\left(A(t+\Delta t) - A(t)\right) = \log\left[A_f\left(1 - e^{-k_{obs}\Delta t}\right)\right] - \frac{k_{obs}}{\ln 10}\,t$$

C'est une **fonction affine de t**, de pente −k_obs/ln 10 (ou −k_obs en logarithmes népériens).

### Q44
#### Solution
Les tracés de la figure 8 sont des **droites** : l'hypothèse d'ordre apparent 1 est donc **vérifiée**. Sur chaque courbe, on obtient k_obs à partir de la pente p : k_obs = −ln(10) × p (en log₁₀) ou k_obs = −p (en ln).

### Q45
#### Solution
D'après la loi expérimentale, k_obs = k₀ + k_cat[Im] : le tracé de k_obs en fonction de [Im] (tableau 4) doit être une droite, de **pente k_cat** et d'**ordonnée à l'origine k₀**. Régression linéaire sur les cinq points (ou tracé graphique) :

$$\boxed{k_{cat} \approx 1,3\times10^{-1}\ \text{L·mol}^{-1}\text{·s}^{-1}}$$

$$\boxed{k_0 \approx 4\times10^{-5}\ \text{s}^{-1}}$$

(pente 0,130 et ordonnée à l'origine 4×10⁻⁵ en unités SI). Cette ordonnée à l'origine, de l'ordre de la dispersion des points, est peu précise : la réaction non catalysée (k₀) est négligeable devant la réaction catalysée dès [Im] ≈ 10⁻² mol·L⁻¹.

### Q46
#### Solution
Appliquons l'AEQS au premier intermédiaire I₁ (adduit tétraédrique formé avec k₁ entre l'ester et l'imidazole), en notant I₂ l'ion N-acétylimidazolium formé avec RO⁻ par l'étape de constante k₃ (étape renversable, constante k₄ en sens inverse) :

$$\frac{d[I_1]}{dt} = k_1[ester][Im] - (k_2 + k_3)[I_1] + k_4[I_2][RO^-] \approx 0$$

$$[I_1] = \frac{k_1[ester][Im] + k_4[I_2][RO^-]}{k_2 + k_3}$$

La vitesse d'apparition de RO⁻ est v = k₃[I₁] − k₄[I₂][RO⁻], soit :

$$v = \frac{k_1 k_3[ester][Im] - k_2 k_4[I_2][RO^-]}{k_2 + k_3}$$

En négligeant le terme k₂k₄[I₂][RO⁻] (retour de I₂ vers I₁) devant k₁k₃[ester][Im], il reste v = (k₁k₃/(k₂ + k₃))[Im][ester] = k_cat[Im][R′COOR] avec k_cat = k₁k₃/(k₂ + k₃) : **la loi de vitesse expérimentale de la réaction catalysée est retrouvée**.

## Partie III — Utilisation de l'imidazole dans les solvants eutectiques profonds

### Q47
#### Solution
L'abscisse du diagramme est la fraction molaire en APTS : l'imidazole pur correspond à x(APTS) = 0. Le liquidus y coupe l'axe des ordonnées à la température de fusion de l'imidazole pur : lecture graphique **T_f(imidazole) ≈ 90 °C** (un peu plus de 90 °C).

### Q48
#### Solution
L'imidazole possède un atome d'hydrogène sur son azote (N–H) : à l'état solide comme à l'état liquide, les molécules sont associées par **liaisons hydrogène intermoléculaires N–H···N**, réseau cohésif qui explique une température de fusion élevée (≈ 90 °C) et une ébullition à 255–256 °C. Le N-méthylimidazole n'a **pas de N–H** : aucune liaison hydrogène intermoléculaire n'est possible, la cohésion est beaucoup plus faible, d'où T_f = −6 °C et T_éb = 198 °C, nettement inférieures à celles de l'imidazole.

### Q49
#### Solution
Le diagramme (abscisse : fraction molaire en APTS) présente un **composé défini** à x(APTS) = 0,5 (verticale passant par B) et deux eutectiques. Attribution des domaines :

- **1** : liquide homogène (une seule phase) ;
- **2** : liquide + imidazole solide ;
- **3** : liquide + composé défini solide ;
- **4** : imidazole solide + composé défini solide (deux phases solides) ;
- **5** : liquide + composé défini solide ;
- **6** : liquide + APTS solide ;
- **7** : composé défini solide + APTS solide (deux phases solides).

Les points **A** (x(APTS) ≈ 0,25 ; ≈ 10 °C) et **C** (x(APTS) ≈ 0,67 ; ≈ 46 °C) sont les deux **points eutectiques** : le liquide y est en équilibre avec deux solides (imidazole et composé défini en A, composé défini et APTS en C). Le point **B** (x(APTS) = 0,5 ; ≈ 148 °C) est le **point de fusion (congruente) du composé défini**.

### Q50
#### Solution
L'eutectique de plus faible température de fusion est le point **A** : x(APTS) ≈ 0,25, donc

$$\boxed{x_{imidazole} \approx 0,75}$$

(trois imidazoles pour un APTS), et sa température de fusion est

$$\boxed{T_{fus} \approx 10\ ^\circ\text{C}}$$

**Intérêt** : cette température est très inférieure aux températures de fusion des constituants purs (≈ 90 °C pour l'imidazole, ≈ 105 °C pour l'APTS, lue à x(APTS) = 1) et inférieure à la température ambiante. Le mélange eutectique est donc **liquide à température ambiante** et peut servir de solvant ; comme un corps pur, il fond à température constante. S'y ajoutent les propriétés rappelées par l'énoncé (préparation facile, stabilité thermique, faible pression de vapeur saturante).

### Q51
#### Solution
En modélisant le CO₂ gazeux par un gaz parfait :

$$\mu_{CO_2(g)}(T, p) = \mu^\circ_{CO_2(g)}(T) + RT\ln\frac{p_{CO_2}}{p^\circ}$$

avec p° = 1 bar (pression standard).

### Q52
#### Solution
En se plaçant en fraction molaire, avec l'état standard de Henry (état hypothétique x = 1 obéissant à la loi de Henry) :

$$\mu_{CO_2(l)}(T, x) = \mu^{*}_{CO_2(l)}(T) + RT\ln x_{CO_2,l}$$

### Q53
#### Solution
À l'équilibre de dissolution CO₂(g) ⇌ CO₂(l), μ_g = μ_l, ce qui donne p_CO₂ = H·x_CO₂,l avec H = p°·exp((μ* − μ°)/RT). L'enthalpie libre standard de dissolution est donc :

$$\Delta_{sol}G^\circ = \mu^{*}_{CO_2(l)}(T) - \mu^\circ_{CO_2(g)}(T) = RT\ln\frac{H}{p^\circ}$$

Application numérique à T = 303,15 K, H = 1,6×10² bar, p° = 1 bar :

$$\Delta_{sol}G^\circ = 8,314 \times 303,15 \times \ln(160)$$

$$\boxed{\Delta_{sol}G^\circ \approx +1,28\times10^4\ \text{J·mol}^{-1} \approx +12,8\ \text{kJ·mol}^{-1}}$$

## Bilan

- **Problème 1, partie I (TEP)** : désintégration β+ (conservation de A et Z → ¹¹B et ¹⁸O), E = hc/λ, demi-vie λ = ln2/t₁/₂, intérêt d'une vie longue (¹⁸F) et d'un parcours de positon court, isotopie (¹¹C/¹²C, même chimie).
- **Problème 1, partie II ([¹¹C]fotémustine)** : C–H acide en α d'un phosphonate déprotonné par BuLi dans le THF anhydre ; alkylation par ¹¹CH₃I ; l'imine sert de **masquage de l'amine** (alkylation au carbone, hydrolyse → ammonium + benzaldéhyde) ; hémiaminal/iminium et catalyse acide de la déshydratation ; isocyanate (site électrophile = C de NCO) → urée ; NO⁺ (formes limites, OM : 8 OA → 8 OM, configuration (σ)²(σ*)²(π)⁴(σ)², contrôle orbitalaire → attaque sur N, la LUMO π* a son plus grand coefficient sur N) ; CCM (Rf, polarité, contrôle de pureté).
- **Problème 1, partie III ([¹⁸F]FDG)** : addition de Br₂ via l'ion bromonium (anti, deux dibromures trans) — non suivie avec F₂ (addition syn : les deux F du même côté dans 10 et 10bis) ; anomères α et β de 8 (épimères en C1), descripteur CIP (2R) ; protection acétate + triflate (bon groupe partant) ; SN2 stéréospécifique par ¹⁸F⁻ (inversion de Walden) ; déprotection par saponification des esters.
- **Problème 2, partie I** : tampon (Henderson-Hasselbalch, pH = 7,02 ≈ 7,0), titrage d'un triacide (HisH₃²⁺ de départ, trois équivalences à 0,375/0,750/1,125 mL), pKa lus aux demi-équivalences (≈ 6,2 et ≈ 9,4), diagramme de prédominance ; complexes d'Ag⁺ (courbes de distribution a/b/c, dismutation K(0) = Kf₂/Kf₁ ≈ 2,2, β₂ = Kf₁Kf₂ ≈ 8,2×10² à 298 K et ≈ 1,3×10³ à 293 K par van't Hoff, ΔrS° ≈ −167 J·K⁻¹·mol⁻¹ < 0).
- **Problème 2, partie II (catalyse)** : équation bilan de l'hydrolyse ; ordre apparent 1 (k_obs = k₀ + k_cat[Im]) ; Beer-Lambert A(t) = A_f x/c₀ ; méthode de Guggenheim (affinité de log(A(t+Δt)−A(t)) en t, pente −k_obs/ln10) ; k_cat ≈ 0,13 L·mol⁻¹·s⁻¹, k₀ ≈ 4×10⁻⁵ s⁻¹ (très faible) ; AEQS sur l'intermédiaire tétraédrique → v = (k₁k₃/(k₂ + k₃))[Im][ester].
- **Problème 2, partie III (SEP)** : diagramme binaire avec composé défini (eutectiques A, C ; fusion congruente B ; SEP = eutectique A, x(imidazole) ≈ 0,75, fusion vers 10 °C) ; T_f(imidazole) ≈ 90 °C ; liaisons H intermoléculaires N–H···N de l'imidazole (vs N-méthylimidazole) ; potentiel chimique du gaz parfait et du soluté (loi de Henry) ; Δ_solG° = RT ln(H/p°) ≈ +12,8 kJ·mol⁻¹ à 303,15 K.
- **Lectures graphiques** : pKa de l'histidine (figure 5), maximum de la courbe b (figure 6), points A, B, C et températures de fusion (figure 9) sont lus à la précision du tracé.

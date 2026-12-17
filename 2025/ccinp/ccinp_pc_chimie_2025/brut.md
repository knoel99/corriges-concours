# CCINP PC — Chimie 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/e7dcb9c149270b3532000b122a3e1841ba969434#diff-d1745fff40c0399b8d6244c1484e4e2932e639a83d5646a42e4b63e60239da0a) |

## Présentation du sujet

Épreuve spécifique de Chimie du concours CCINP, filière PC, session 2025 (épreuve PC3C, durée 4 h, **calculatrices interdites**). Le sujet comporte **deux problèmes indépendants** et **50 questions** :

- **Problème 1 — L'acétaldéhyde (Q1 à Q25)** : chimie organique. Procédé Hoechst-Wacker, tautomérie céto-énolique, hydrolyse d'un ester vinylique, hydratation des aldéhydes (Q1–Q4) ; trimérisation en paraldéhyde et stéréochimie (Q5–Q6) ; synthèse du pentaérythritol (aldolisation, réaction de Cannizzaro croisée), dérivés PETA, PETN et loprodiol (Q7–Q15) ; crotonaldéhyde : stéréochimie E/Z, RMN ¹H, IR, mécanismes de crotonisation acide et basique, contrôle de charges vs contrôle orbitalaire, addition de Michael (Q16–Q25).
- **Problème 2 — Autour du phosphore (Q26 à Q50)** : structure électronique, structure de Lewis de l'ion phosphate, cristallographie du phosphore blanc, thermochimie des variétés allotropiques, énergie de sublimation de la paraffine (Q26–Q31) ; procédé thermique de l'acide phosphorique : équilibre, loi de van't Hoff, bilan de matière en RPAC (Q32–Q36) ; dosage spectrophotométrique des phosphates (méthode au bleu de molybdène) : verrerie, diagramme de prédominance, loi de Beer-Lambert, réglementation (Q37–Q41) ; cinétique enzymatique de type Michaelis-Menten, inhibition compétitive/incompétitive, biocapteur ampérométrique et courbes intensité-potentiel (Q42–Q50).

**Remarque** : les espèces numérotées et les lettres A à E renvoient aux figures et schémas du sujet ; les lectures graphiques (figures 7, 9 et 10) sont données avec leur ordre de précision.

## Problème 1 — L'acétaldéhyde

## Partie I — L'acétaldéhyde

### Q1
#### Solution
L'acétaldéhyde est l'**éthanal**, $\mathrm{CH_3CHO}$.

L'espèce catalytique du procédé Hoechst-Wacker est l'ion **Pd²⁺** (engagé sous forme $\mathrm{PdCl_4^{2-}}$) : le cycle fait intervenir le couple $\mathrm{PdCl_4^{2-}/Pd(0)}$.

L'**étape d'élimination réductrice** est l'étape **D → E** de la figure 2 : l'intermédiaire alkyl-palladium(II) **D** libère $\mathrm{CH_3CHO}$ et HCl, et le palladium passe de Pd(II) à Pd(0) (complexe **E**, $\mathrm{[PdCl_2]^{2-}}$).

Le **dichlorure de cuivre** sert de **co-oxydant** : il réoxyde $\mathrm{Pd(0)}$ en $\mathrm{PdCl_2}$, ce qui régénère le catalyseur (le cuivre(I) formé, $\mathrm{CuCl}$, est lui-même réoxydé par le dioxygène de l'air) :

$$\mathrm{Pd + 2\,CuCl_2 \rightarrow PdCl_2 + 2\,CuCl}$$

Bilan de la formation de l'acétaldéhyde :

$$\boxed{\mathrm{C_2H_4 + \tfrac{1}{2}\,O_2 \rightarrow CH_3CHO}}$$

### Q2
#### Solution
Équilibre tautomérique : $\mathrm{CH_3CHO \rightleftharpoons CH_2=CHOH}$.

Bilan des liaisons rompues et formées : on rompt les liaisons $\mathrm{C=O}$, $\mathrm{C-C}$ et une liaison $\mathrm{C-H}$ du groupe méthyle ; on forme les liaisons $\mathrm{C=C}$, $\mathrm{C-O}$ et $\mathrm{O-H}$ (la liaison C–H aldéhydique est conservée) :

$$\Delta_r H^\circ = D(\mathrm{C=O}) + D(\mathrm{C-C}) + D(\mathrm{C-H}) - D(\mathrm{C=C}) - D(\mathrm{C-O}) - D(\mathrm{O-H})$$

$$\boxed{\Delta_r H^\circ = (735 + 360 + 395) - (630 + 460 + 355) = +45\ \mathrm{kJ \cdot mol^{-1}}}$$

La réaction est **endothermique**, cohérent avec $K^\circ = 3{,}9\cdot 10^{-8} \ll 1$ à 25 °C.

Mécanisme en présence de HCl (catalytique) :

1. Protonation de l'oxygène du carbonyle :

$$\mathrm{CH_3CHO + H_3O^+ \rightleftharpoons CH_3CH=OH^+ + H_2O}$$

2. Déprotonation du carbone α par l'eau (formation de l'énol) :

$$\mathrm{CH_3CH=OH^+ + H_2O \rightleftharpoons CH_2=CHOH + H_3O^+}$$

Le proton est régénéré : HCl n'est pas consommé.

### Q3
#### Solution
L'ester vinylique 1 (schéma 2) est noté $\mathrm{ArCOO-CH{=}CH_2}$, avec $\mathrm{Ar}$ le groupe 4-carboxyphényle $\mathrm{HOOC-C_6H_4-}$. Mécanisme d'hydrolyse en milieu acide (pH 5,5, $\mathrm{H_3O^+}$ catalytique) :

1. Protonation du carbonyle de l'ester :

$$\mathrm{ArCOOCH{=}CH_2 + H_3O^+ \rightleftharpoons ArC(OH^+)OCH{=}CH_2 + H_2O}$$

2. Addition d'eau sur le carbone carbonyle, puis déprotonation (intermédiaire tétraédrique, hémiacétal) :

$$\mathrm{ArC(OH^+)OCH{=}CH_2 + 2\,H_2O \rightleftharpoons ArC(OH)_2OCH{=}CH_2 + H_3O^+}$$

3. Protonation de l'oxygène vinylique, puis rupture de la liaison C–O (l'énol est libéré) :

$$\mathrm{ArC(OH)_2OCH{=}CH_2 + H_3O^+ \rightleftharpoons ArC(OH)_2^+ + CH_2{=}CHOH + H_2O}$$

4. Déprotonation de l'acide carboxylique protoné :

$$\mathrm{ArC(OH)_2^+ + H_2O \rightleftharpoons ArCOOH + H_3O^+}$$

5. Tautomérisation de l'éthénol en éthanal :

$$\boxed{\mathrm{CH_2{=}CHOH \rightarrow CH_3CHO}}$$

**L'autre composé formé est l'acide téréphtalique** (acide benzène-1,4-dicarboxylique) $\mathrm{HOOC-C_6H_4-COOH}$.

### Q4
#### Solution
Mécanisme de l'hydratation acide de l'acétaldéhyde :

1. Protonation du carbonyle :

$$\mathrm{CH_3CHO + H_3O^+ \rightleftharpoons CH_3CH{=}OH^+ + H_2O}$$

2. Attaque nucléophile de l'eau :

$$\mathrm{CH_3CH{=}OH^+ + H_2O \rightleftharpoons CH_3CH(OH)-OH_2^+}$$

3. Déprotonation :

$$\mathrm{CH_3CH(OH)-OH_2^+ + H_2O \rightleftharpoons CH_3CH(OH)_2 + H_3O^+}$$

$$\boxed{\mathrm{CH_3CHO + H_2O \rightleftharpoons CH_3CH(OH)_2}\ \text{(éthane-1,1-diol)}}$$

**Explication de $k_2 > k_1$** (constantes de vitesse d'hydratation du formaldéhyde et de l'acétaldéhyde) : le groupe méthyle de l'acétaldéhyde exerce un effet **donneur d'électrons (+I)** qui diminue la charge partielle positive du carbone carbonyle, donc son électrophilie vis-à-vis de l'eau ; il ajoute aussi un **encombrement stérique** défavorable à l'attaque nucléophile. Le formaldéhyde, non substitué, est donc hydraté plus vite.

## Partie II — Le paraldéhyde

### Q5
#### Solution
Le paraldéhyde est le **2,4,6-triméthyl-1,3,5-trioxane** : une molécule de paraldéhyde incorpore **trois molécules d'acétaldéhyde**.

Mécanisme (acide sulfurique catalytique) :

1. Protonation d'un acétaldéhyde :

$$\mathrm{CH_3CHO + H^+ \rightleftharpoons CH_3CH{=}OH^+}$$

2. Attaque nucléophile de l'oxygène d'un deuxième acétaldéhyde sur le carbone électrophile : on obtient l'ion oxocarbénium **2** du schéma 4 :

$$\mathrm{CH_3CH{=}OH^+ + O{=}CHCH_3 \rightleftharpoons CH_3CH(OH)-O^+{=}CHCH_3}$$

3. Attaque d'un troisième acétaldéhyde sur le carbone électrophile de **2** :

$$\mathrm{CH_3CH(OH)-O^+{=}CHCH_3 + O{=}CHCH_3 \rightleftharpoons CH_3CH(OH)-O-CH(CH_3)-O^+{=}CHCH_3}$$

4. **Cyclisation** : le groupe OH terminal attaque le carbone électrophile de l'ion oxocarbénium (cycle à six chaînons), puis l'ion oxonium cyclique perd un proton : on obtient le paraldéhyde et $\mathrm{H^+}$ est régénéré.

$$\boxed{\mathrm{3\,CH_3CHO \rightleftharpoons (CH_3CHO)_3}}$$

### Q6
#### Solution
Chaque carbone du cycle porte un H et un $\mathrm{CH_3}$, placés de part et d'autre du plan moyen du cycle. Les trois carbones étant équivalents, il n'existe que **deux stéréoisomères de configuration** :

- le stéréoisomère **cis,cis** : les trois $\mathrm{CH_3}$ du même côté du cycle (trois liaisons $\mathrm{C-CH_3}$ en trait gras) ;
- le stéréoisomère **cis,trans** : deux $\mathrm{CH_3}$ d'un côté et le troisième de l'autre (deux traits gras, un hachuré).

Chacun possède un **plan de symétrie** (plan perpendiculaire au cycle passant par un carbone et par l'oxygène opposé ; pour le second, le carbone dont le $\mathrm{CH_3}$ est seul de son côté) : les deux stéréoisomères sont **achiraux**.

**Relation** : ils ne sont pas images l'un de l'autre dans un miroir, ce sont des **diastéréoisomères**.

## Partie III — Le pentaérythritol et ses dérivés

### Q7
#### Solution
Par action de $\mathrm{HO^-}$ (pKa de $\mathrm{CH_3CHO}$ = 13,6 < 14), l'acétaldéhyde forme l'ion énolate $\mathrm{CH_2CHO^-}$, dont les deux formes limites de résonance sont :

$$\mathrm{^-CH_2-CH{=}O \ \leftrightarrow\ CH_2{=}CH-O^-}$$

La forme la plus contributive est la forme **oxygénée** $\mathrm{CH_2{=}CH-O^-}$ : la charge négative est portée par l'atome le plus électronégatif (oxygène).

Mécanisme de formation de l'intermédiaire 3 (addition sur le formaldéhyde) :

1. $\mathrm{CH_3CHO + HO^- \rightleftharpoons CH_2CHO^- + H_2O}$

2. Attaque nucléophile de l'énolate sur le formaldéhyde, puis protonation par l'eau :

$$\mathrm{CH_2CHO^- + HCHO \rightleftharpoons HOCH_2CH_2CHO + HO^-}$$

L'intermédiaire 3 est le **3-hydroxypropanal** $\mathrm{HOCH_2CH_2CHO}$. La réaction est une **aldolisation** (addition aldolique croisée).

### Q8
#### Solution
Réaction de Cannizzaro du benzaldéhyde :

$$\boxed{\mathrm{2\,PhCHO + HO^- \rightarrow PhCH_2OH + PhCOO^-}}$$

(acide benzoïque $\mathrm{PhCOOH}$ après acidification). C'est une **dismutation** : le même réactif, le benzaldéhyde (carbone au degré d'oxydation +I), est à la fois **oxydé** en ion benzoate (degré +III) et **réduit** en alcool benzylique (degré −I).

### Q9
#### Solution
**Deuxième étape** (transfert d'hydrure) : l'intermédiaire tétraédrique $\mathrm{PhCH(OH)O^-}$ cède un hydrure $\mathrm{H^-}$ au carbonyle d'une deuxième molécule de benzaldéhyde. Flèches courbes : la liaison $\sigma(\mathrm{C-H})$ de $\mathrm{PhCH(OH)O^-}$ attaque le carbone du $\mathrm{C=O}$ de $\mathrm{PhCHO}$, tandis que les électrons $\pi(\mathrm{C=O})$ se déplacent sur l'oxygène ; en même temps, un doublet non liant de $\mathrm{O^-}$ du donneur se rabat pour former la liaison $\mathrm{C=O}$ de l'acide (trois flèches courbes) :

$$\mathrm{PhCH(OH)O^- + PhCHO \rightarrow PhCOOH + PhCH_2O^-}$$

**Troisième étape** (réaction acido-basique) : $\mathrm{PhCOOH + PhCH_2O^- \rightarrow PhCOO^- + PhCH_2OH}$. D'après les données, $pK_a(\mathrm{PhCOOH/PhCOO^-}) = 4{,}2$ et $pK_a(\mathrm{PhCH_2OH/PhCH_2O^-}) = 15{,}4$, donc

$$\boxed{K^\circ = 10^{\,15{,}4 - 4{,}2} = 10^{11{,}2} \gg 1}$$

la troisième étape est **quantitative**.

### Q10
#### Solution
Dans la Cannizzaro croisée entre le pentaérythrose et le formaldéhyde (schéma 6), le formaldéhyde — aldéhyde sans hydrogène en α, très réactif comme donneur d'hydrure — est **oxydé** ; le pentaérythrose est **réduit** en pentaérythritol. Le composé 5 qui accompagne le pentaérythritol est donc l'**ion méthanoate** :

$$\boxed{\mathrm{HCOO^-}\ \text{(acide méthanoïque HCOOH après acidification)}}$$

### Q11
#### Solution
Le formaldéhyde est introduit **en excès** dans la Cannizzaro croisée ; une fraction subit donc aussi la Cannizzaro **avec lui-même** :

$$\mathrm{2\,HCHO + HO^- \rightarrow CH_3OH + HCOO^-}$$

ce qui explique la formation observée de **méthanol** $\mathrm{CH_3OH}$ (le formaldéhyde y est à la fois oxydé et réduit).

### Q12
#### Solution
**Réactif 6** : le **chlorure d'acryloyle** $\mathrm{CH_2{=}CHCOCl}$ (alternative : acide acrylique $\mathrm{CH_2{=}CHCOOH}$ + catalyseur acide type APTS).

**Conditions** : pyridine (base organique qui piège HCl) dans un solvant anhydre ($\mathrm{CH_2Cl_2}$), à température ambiante. Les quatre fonctions alcool du pentaérythritol sont estérifiées (réaction d'estérification nucléophile sur le chlorure d'acide), avec un bon rendement :

$$\boxed{\mathrm{C(CH_2OH)_4 + 4\,CH_2{=}CHCOCl \rightarrow C(CH_2OCOCH{=}CH_2)_4 + 4\,HCl}}$$

### Q13
#### Solution
**Schéma de Lewis de HNO₃** : azote central lié à un groupe $\mathrm{OH}$, doublement lié à un oxygène et simplement lié à un oxygène porteur de la charge formelle négative (N porteur de la charge formelle positive) :

$$\mathrm{H-O-\overset{+}{N}(=O)-O^-}$$

(24 électrons de valence, soit 12 doublets : 5 liants et 7 non liants, deux sur l'oxygène du groupe OH, deux sur l'oxygène doublement lié, trois sur $\mathrm{O^-}$.)

Mécanisme passant par l'intermédiaire [7] du schéma 9 (oxétane protoné), en notant le pentaérythritol $\mathrm{R(CH_2OH)_2}$ avec $\mathrm{R} = \mathrm{(HOCH_2)_2C}$ :

1. Protonation d'un groupe hydroxyle par l'acide nitrique :

$$\mathrm{R(CH_2OH)_2 + HNO_3 \rightleftharpoons R(CH_2OH)(CH_2OH_2^+) + NO_3^-}$$

2. Substitution nucléophile intramoléculaire : l'oxygène du second groupe $\mathrm{CH_2OH}$ attaque le carbone portant $\mathrm{OH_2^+}$ et chasse une molécule d'eau (bon groupe partant) ; il se forme l'oxétane protoné **[7]** (cycle à quatre chaînons).

3. Ouverture de [7] : l'ion nitrate attaque (SN2) l'un des deux carbones liés à l'oxygène chargé, ce qui rompt la liaison C–O et libère la tension de cycle :

$$\boxed{\mathrm{[7] + NO_3^- \rightarrow (HOCH_2)_3C-CH_2-O-NO_2}}$$

Le composé **8** est le mononitrate du pentaérythritol ; bilan : $\mathrm{C(CH_2OH)_4 + HNO_3 \rightarrow (HOCH_2)_3C-CH_2-ONO_2 + H_2O}$.

### Q14
#### Solution
**Réactif 9** : la **propanone** (acétone) $\mathrm{CH_3COCH_3}$, un équivalent, avec un catalyseur acide (APTS) et élimination de l'eau formée (montage de Dean-Stark) pour déplacer l'équilibre.

Deux des quatre fonctions alcool forment avec la propanone le cycle à six chaînons de **10**. **Groupe fonctionnel créé : acétal** (cyclique), qui protège ici deux groupes hydroxyle.

### Q15
#### Solution
**Intermédiaire [11]** : le dérivé **bis-tosylé** de l'acétal 10 (les deux groupes $\mathrm{CH_2OH}$ libres deviennent $\mathrm{CH_2OTs}$ ; la pyridine capte le HCl libéré, d'où le chlorure de pyridinium du schéma 10). Son utilité : transformer le groupe hydroxyle, mauvais groupe partant, en tosylate, **très bon groupe partant** ($\mathrm{TsO^-}$), ce qui active le carbone pour une substitution nucléophile.

**Mécanisme [11] → 12** : deux **SN2** successives. L'ion chlorure du chlorure de pyridinium attaque le carbone portant le groupe $\mathrm{OTs}$, à l'opposé de ce groupe, qui part sous forme $\mathrm{TsO^-}$ (un seul acte élémentaire) :

$$\mathrm{R-CH_2-OTs + Cl^- \rightarrow R-CH_2-Cl + TsO^-}$$

La même substitution sur le second groupe $\mathrm{CH_2OTs}$ donne le dérivé dichloré **12** et deux équivalents de tosylate de pyridinium.

**Conditions 12 → loprodiol** : déprotection de l'acétal par **hydrolyse acide** : eau en excès, catalyseur acide (solution aqueuse de HCl ou APTS), chauffage modéré ; il se forme le loprodiol et de la propanone.

## Partie IV — Le crotonaldéhyde

### Q16
#### Solution
Le 3-hydroxybutanal $\mathrm{CH_3-CH(OH)-CH_2-CHO}$ possède un seul centre stéréogène (le carbone 3) : il existe donc **2 stéréoisomères de configuration**, le ($3R$) et le ($3S$), qui sont **énantiomères**.

Projection de Fischer du **(3R)-3-hydroxybutanal** (OH à droite) :

```text
       CHO
        |
       CH2
        |
  H — C — OH      (3R : OH à droite)
        |
       CH3
```

Représentation de Cram équivalente : chaîne carbonée en zigzag dans le plan, $\mathrm{CH_3}$ à gauche et $\mathrm{CH_2CHO}$ à droite de C3 ; le groupe OH pointe vers l'avant (trait gras) et H vers l'arrière (hachuré). Priorités : $\mathrm{OH > CH_2CHO > CH_3 > H}$.

### Q17
#### Solution
Le crotonaldéhyde $\mathrm{CH_3-CH{=}CH-CHO}$ possède une double liaison C=C stéréogène. Priorités : $\mathrm{CH_3} > \mathrm{H}$ d'un côté, $\mathrm{CHO} > \mathrm{H}$ de l'autre. L'isomère majoritaire sous contrôle thermodynamique est l'isomère **E** (groupes $\mathrm{CH_3}$ et $\mathrm{CHO}$ en anti) :

$$\boxed{\text{descripteur } E}$$

**Justification** : sous contrôle thermodynamique, c'est l'isomère le plus stable qui domine ; la conjugaison $\mathrm{C=C-C=O}$ est identique pour E et Z, mais l'isomère E minimise la **répulsion stérique** entre $\mathrm{CH_3}$ et $\mathrm{CHO}$ (positions opposées), tandis que Z les rapproche.

### Q18
#### Solution
Notation de la figure 3 : $\mathrm{H_a}$ = H aldéhydique ($\mathrm{CHO}$), $\mathrm{H_b}$ = H porté par le carbone α (côté $\mathrm{CHO}$), $\mathrm{H_c}$ = H porté par le carbone β (côté $\mathrm{CH_3}$), $\mathrm{H_d}$ = les trois H du groupe $\mathrm{CH_3}$.

- $\delta = 9{,}40$ ppm (1H, d, $J = 7{,}6$ Hz) → $\mathrm{H_a}$ (couplage $^3J$ avec $\mathrm{H_b}$) ;
- $\delta = 6{,}85$ ppm (1H, qd, $J = 15{,}4$ et $6{,}7$ Hz) → $\mathrm{H_c}$ (doublet par couplage $^3J_{trans}$ avec $\mathrm{H_b}$ = 15,4 Hz ; quadruplet par couplage $^3J$ avec les trois $\mathrm{H_d}$ = 6,7 Hz ; le carbone β, appauvri en électrons par conjugaison, porte le H éthylénique le plus déblindé) ;
- $\delta = 5{,}99$ ppm (1H, qdd, $J = 15{,}4$ ; $7{,}6$ ; $^4J = 1{,}5$ Hz) → $\mathrm{H_b}$ (couplage avec $\mathrm{H_c}$ = 15,4 Hz, avec $\mathrm{H_a}$ = 7,6 Hz, couplage allylique $^4J$ avec les trois $\mathrm{H_d}$ = 1,5 Hz) ;
- $\delta = 1{,}93$ ppm (3H, dd, $J = 6{,}7$ ; $1{,}5$ Hz) → $\mathrm{H_d}$ ($^3J$ = 6,7 Hz avec $\mathrm{H_c}$, $^4J$ = 1,5 Hz avec $\mathrm{H_b}$).

La constante $^3J(\mathrm{H_b,H_c}) = 15{,}4$ Hz appartient à la plage **trans** (12–18 Hz), et non cis (5–12 Hz) : elle confirme le descripteur **E**.

### Q19
#### Solution
- 2 808 et 2 727 cm⁻¹ (moyennes) : vibration d'élongation $\sigma(\mathrm{O=C-H})$ de l'aldéhyde (deux bandes, résonance de Fermi, plage 2 695–2 830 cm⁻¹) ;
- 1 699 cm⁻¹ (forte) : $\sigma(\mathrm{C=O})$ de l'aldéhyde **conjugué** (plage 1 660–1 705 cm⁻¹) ;
- 1 629 cm⁻¹ (moyenne) : $\sigma(\mathrm{C=C})$ de l'alcène **conjugué** (plage 1 620–1 650 cm⁻¹).

### Q20
#### Solution
Mécanisme de crotonisation en milieu acide (acide éthanoïque catalytique), à partir du 3-hydroxybutanal :

1. Protonation du carbonyle, puis formation de l'énol (déprotonation en α) :

$$\mathrm{CH_3-CH(OH)-CH_2-CHO + H^+ \rightleftharpoons CH_3-CH(OH)-CH{=}CH-OH + H^+}$$

2. Protonation de l'OH en β, départ d'eau (formation d'un carbocation allylique stabilisé par mésomérie) :

$$\mathrm{CH_3-CH(OH)-CH{=}CH-OH + H^+ \rightleftharpoons CH_3-CH^+-CH{=}CH-OH + H_2O}$$

3. Déprotonation du groupe O–H par $\mathrm{CH_3COO^-}$ (le cation s'écrit aussi $\mathrm{CH_3-CH{=}CH-CH{=}OH^+}$) ; le catalyseur est régénéré :

$$\boxed{\mathrm{CH_3-CH^+-CH{=}CH-OH + CH_3COO^- \rightarrow CH_3-CH{=}CH-CHO + CH_3COOH}}$$

**Force motrice** : formation de la double liaison $\mathrm{C=C}$ **conjuguée avec le carbonyle** (énal conjugué, stabilisé par mésomérie).

### Q21
#### Solution
Mécanisme en milieu basique (NaOH 5 %, à chaud), par carbanion (E1cb) :

1. La soude arrache un proton en α du 3-hydroxybutanal (formation de l'énolate, stabilisé par conjugaison avec $\mathrm{C=O}$) :

$$\mathrm{CH_3-CH(OH)-CH_2-CHO + HO^- \rightleftharpoons CH_3-CH(OH)-CH^-{-}CHO + H_2O}$$

2. L'énolate expulse l'ion hydroxyde en β (mauvais groupe partant, mais l'élimination est facilitée par la stabilisation de l'énolate) :

$$\boxed{\mathrm{CH_3-CH(OH)-CH^-{-}CHO \rightarrow CH_3-CH{=}CH-CHO + HO^-}}$$

La réaction est régénératrice en $\mathrm{HO^-}$ (catalytique). Force motrice : conjugaison $\mathrm{C=C-C=O}$.

### Q22
#### Solution
Dans l'acroléine $\mathrm{CH_2{=}CH-CHO}$ (même squelette conjugué que le crotonaldéhyde), les **sites électrophiles** sont :

- le **carbone du carbonyle** (C1), seul carbone de charge partielle positive (+0,21 sur la figure 4, attaque 1,2) ;
- le **carbone β** (C3), électrophile d'après la forme mésomère $\mathrm{^+CH_2-CH{=}CH-O^-}$ (attaque 1,4), bien que sa charge partielle calculée soit négative (−0,15).

Sous **contrôle de charges**, l'ion méthanolate (nucléophile dur) attaque le site portant la charge positive la plus forte, c'est-à-dire le **carbone carbonyle** : produit d'addition 1,2, après hydrolyse le **1-méthoxybut-2-èn-1-ol** (hémiacétal méthylique) :

$$\boxed{\mathrm{CH_3-CH{=}CH-CHO + CH_3O^- \rightarrow CH_3-CH{=}CH-CH(OCH_3)O^- \xrightarrow{H_2O} CH_3-CH{=}CH-CH(OH)OCH_3}}$$

### Q23
#### Solution
**Orbitales frontalières** (figure 4) : pour l'acroléine, la HO est $\mathrm{OF_1}$ (−10,70 eV) et la BV est $\mathrm{OF_2}$ (−0,14 eV, orbitale $\pi^*$ du système conjugué) ; pour l'ion méthanolate, la HO est $\mathrm{OF_3}$ (−2,06 eV, doublet non liant de l'oxygène) et la BV est $\mathrm{OF_4}$ (+10,90 eV).

Sous **contrôle orbitalaire (frontalier)**, l'interaction dominante est celle des deux orbitales les plus proches en énergie : HO($\mathrm{MeO^-}$) = $\mathrm{OF_3}$ et BV(acroléine) = $\mathrm{OF_2}$ (écart de 1,92 eV, contre 21,6 eV pour $\mathrm{OF_1}$ et $\mathrm{OF_4}$) ; le plus gros lobe de $\mathrm{OF_2}$ est sur le **carbone β** (C3) : l'attaque a lieu en 1,4 (addition de Michael), ce qui conduit au **3-méthoxybutanal** après protonation par le méthanol :

$$\mathrm{CH_3-CH{=}CH-CHO + CH_3O^- \rightarrow CH_3-CH(OCH_3)-CH^-{-}CHO}$$

$$\boxed{\mathrm{CH_3-CH(OCH_3)-CH^-{-}CHO + CH_3OH \rightarrow CH_3-CH(OCH_3)-CH_2-CHO + CH_3O^-}}$$

La réaction mise en jeu est l'**addition de Michael** (addition conjuguée 1,4).

### Q24
#### Solution
Réduction de la fonction aldéhyde du 3-méthoxybutanal en alcool primaire, sans toucher à la liaison C–O : **tétrahydroborate de sodium $\mathrm{NaBH_4}$** dans l'éthanol, à température ambiante, suivie d'une hydrolyse acide ; alternative : $\mathrm{LiAlH_4}$ dans l'éther anhydre, puis hydrolyse (l'hydrogénation sur nickel est la voie industrielle du schéma 12) :

$$\boxed{\mathrm{CH_3-CH(OCH_3)-CH_2-CHO \xrightarrow{NaBH_4,\ EtOH}\ CH_3-CH(OCH_3)-CH_2-CH_2OH}}$$

(3-méthoxybutan-1-ol).

### Q25
#### Solution
L'intermédiaire 14 est le **pent-3-èn-2-ol** $\mathrm{CH_3-CH{=}CH-CH(OH)-CH_3}$ (alcool allylique secondaire), obtenu par addition d'un réactif de Grignard sur le crotonaldéhyde.

**Réactif 13** : bromure de méthylmagnésium $\mathrm{CH_3MgBr}$ ; **conditions** : éther anhydre, puis hydrolyse acide (solution saturée de $\mathrm{NH_4Cl}$) :

$$\mathrm{CH_3-CH{=}CH-CHO + CH_3MgBr \xrightarrow{\text{éther anhydre}} CH_3-CH{=}CH-CH(OMgBr)-CH_3 \xrightarrow{H_3O^+} CH_3-CH{=}CH-CH(OH)-CH_3}$$

L'oxydation ménagée de 14 (par $\mathrm{MnO_2}$, actif sur les alcools allyliques, ou $\mathrm{Cr(VI)}$) donne la **pent-3-èn-2-one** $\mathrm{CH_3-CH{=}CH-CO-CH_3}$.

## Problème 2 — Autour du phosphore

## Partie I — Propriétés du phosphore élémentaire

### Q26
#### Solution
**Règles de construction** :
- **principe de Pauli** : une orbitale atomique ne peut contenir au plus deux électrons, de spins antiparallèles ;
- **règle de Klechkowski** : les OA se remplissent par énergie croissante, c'est-à-dire par $n+\ell$ croissant, et à $n+\ell$ égal par $n$ croissant ;
- **règle de Hund** : à l'état fondamental, les OA dégénérées d'une sous-couche sont occupées individuellement par des électrons de spins parallèles avant d'être appariées.

Phosphore ($Z = 15$) :

$$\boxed{\mathrm{1s^2\,2s^2\,2p^6\,3s^2\,3p^3}}$$

Électrons de valence : **$\mathrm{3s^2\,3p^3}$**, soit **5 électrons de valence**.

### Q27
#### Solution
**Schéma de Lewis de $\mathrm{PO_4^{3-}}$** : le phosphore central est lié aux quatre oxygènes ; une forme de Lewis acceptable (octet élargi du phosphore, 3ᵉ période) comporte une liaison double $\mathrm{P{=}O}$ et trois liaisons simples $\mathrm{P-O^-}$ (charges formelles : P nulle, trois O à −1, O doublement lié nul), de sorte que la charge totale soit −3. Les quatre formes de résonance sont équivalentes.

Autour du phosphore : 4 doublets liants, 0 doublet non liant (notation VSEPR AX₄) → géométrie **tétraédrique** (angles d'environ 109,5°).

### Q28
#### Solution
Dans le phosphore blanc, les molécules $\mathrm{P_4}$ (tétraèdres) occupent les positions d'un réseau **cubique centré** : la maille est un cube d'arête $a$ avec un motif à chacun des huit sommets et un au centre, soit $8\times\frac{1}{8} + 1 = 2$ motifs par maille. En assimilant chaque motif à une sphère de rayon $r$, les sphères sont tangentes suivant la grande diagonale de la maille :

$$4r = a\sqrt{3} \quad\Rightarrow\quad r = \frac{a\sqrt{3}}{4}$$

Compacité :

$$C = \frac{2 \times \frac{4}{3}\pi r^3}{a^3} = \frac{8\pi}{3}\left(\frac{\sqrt{3}}{4}\right)^3$$

$$\boxed{C = \frac{\pi\sqrt{3}}{8} \approx 0{,}68}$$

### Q29
#### Solution
Le phosphore blanc a pour formule $\mathrm{P_4}$ et le rouge $\mathrm{P}$ : la réaction s'écrit $\mathrm{P_4(blanc, s) = 4\,P(rouge, s)}$, avec $\Delta_f H^\circ(\mathrm{P_4, blanc}) = 0$ (état standard de référence) :

$$\boxed{\Delta_r H^\circ = 4\times(-17) - 0 = -68\ \mathrm{kJ\cdot mol^{-1}}}$$

$$\boxed{\Delta_r S^\circ = 4\,S^\circ_m(\mathrm{P, rouge}) - S^\circ_m(\mathrm{P_4, blanc}) = 4\times 23 - 41 = +51\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}}$$

### Q30
#### Solution
À 300 K et pression standard :

$$\Delta_r G^\circ = \Delta_r H^\circ - T\Delta_r S^\circ = -68\,000 - 300\times 51 = -68\,000 - 15\,300$$

$$\boxed{\Delta_r G^\circ(300\ \mathrm{K}) = -83{,}3\ \mathrm{kJ\cdot mol^{-1}} < 0}$$

Les deux solides étant purs (activités égales à 1), $\Delta_r G = \Delta_r G^\circ < 0$ : la transformation blanc → rouge est thermodynamiquement favorable, c'est le **phosphore rouge** qui est la variété la plus stable à 300 K et $p^\circ$.

**Commentaire** : comme $\Delta_r H^\circ < 0$ et $\Delta_r S^\circ > 0$, $\Delta_r G^\circ$ est négatif à toute température : le phosphore blanc n'est jamais la variété la plus stable. Sa formation lors de la réduction de l'apatite relève donc d'un **contrôle cinétique** : il se forme plus vite, et sa transformation en phosphore rouge est très lente dans les conditions usuelles (blocage cinétique, état métastable).

### Q31
#### Solution
Énergie thermique pour porter $n = 2{,}8\cdot 10^{-5}$ mol de paraffine solide de 300 K à $T_{sub} = 643$ K, puis la sublimer :

$$E = n\left[c_{p,s}(T_{sub}-300) + \Delta_{sub}H^\circ\right]$$

$$E = 2{,}8\cdot 10^{-5}\left[880\times 343 + 500\,000\right] = 2{,}8\cdot 10^{-5}\times 801\,840$$

$$\boxed{E_{sub} = E \approx 22\ \mathrm{J}}$$

## Partie II — Synthèse de l'acide phosphorique H₃PO₄

### Q32
#### Solution
**Équation (1)** (pour une mole de phosphore blanc, à l'état gazeux) :

$$\boxed{\mathrm{P_4(g) + 5\,O_2(g) = 2\,P_2O_5(g)}}$$

**Influence d'une augmentation de pression à T constante** : $\Delta\nu_{gaz} = 2 - 6 = -4 < 0$. Avec $p_i = x_i P$, le quotient réactionnel $Q_r = \dfrac{\left[p(\mathrm{P_2O_5})/p^\circ\right]^2}{\left[p(\mathrm{P_4})/p^\circ\right]\left[p(\mathrm{O_2})/p^\circ\right]^5} = \dfrac{x(\mathrm{P_2O_5})^2}{x(\mathrm{P_4})\,x(\mathrm{O_2})^5}\left(\dfrac{p^\circ}{P}\right)^4$ varie comme $P^{-4}$ à composition fixée : partant d'un état d'équilibre ($Q_r = K^\circ$), quand $P$ augmente, $Q_r$ diminue, donc $Q_r < K^\circ$ → déplacement dans le **sens direct** (formation de $\mathrm{P_2O_5}$).

**Influence d'une augmentation de température à P constante** : la réaction est **exothermique** ($\Delta_r H^\circ = -3\cdot 10^3\ \mathrm{kJ\cdot mol^{-1}} < 0$) ; d'après van't Hoff, $K^\circ$ **diminue** quand T augmente → déplacement dans le **sens indirect**.

### Q33
#### Solution
Les industriels choisissent **T = 1 700 K** pour la **cinétique** (constante de vitesse très grande à haute température) : une température élevée défavorise thermodynamiquement cette réaction exothermique, mais $K_1^\circ = 10^{48}$ reste gigantesque, donc la transformation reste quasi totale ; la chaleur dégagée entretient la température du réacteur et le phosphore y reste gazeux. La pression de **2 bar** est une surpression **modérée** : elle favorise le sens direct ($\Delta\nu_{gaz} < 0$) tout en limitant le coût de compression et les contraintes des équipements (réacteur ouvert).

### Q34
#### Solution
Bilan de matière sur $\mathrm{P_4}$ dans le RPAC en régime permanent stationnaire (réacteur parfaitement agité, concentration uniforme égale à celle de la sortie) :

$$F_{in}(\mathrm{P_4}) - F_{out}(\mathrm{P_4}) = v\,V$$

avec $F_{out} = F_{in}(1-X)$, d'où la relation demandée :

$$\boxed{v\,V = F_{in}(\mathrm{P_4}) - F_{out}(\mathrm{P_4}) = F_{in}(\mathrm{P_4})\,X}$$

### Q35
#### Solution
La loi de vitesse $v = k\,[\mathrm{P_4}]$ avec $[\mathrm{P_4}] = F_{out}/Q_{v,out} = F_{in}(1-X)/Q_{v,out}$ donne, d'après Q34 :

$$k\,\frac{F_{in}(1-X)}{Q_{v,out}}\,V = F_{in}X$$

$$\boxed{V = \frac{X}{1-X}\,\frac{Q_{v,out}}{k}}$$

Application numérique ($X = 0{,}999$, $Q_{v,out} = 140\ \mathrm{L\cdot s^{-1}} = 0{,}140\ \mathrm{m^3\cdot s^{-1}}$, $k = 50\ \mathrm{s^{-1}}$ à 1 700 K) :

$$V = 999\times\frac{0{,}140}{50} \approx 2{,}8\ \mathrm{m^3}$$

$$\boxed{V \approx 2{,}8\ \mathrm{m^3}}$$

### Q36
#### Solution
Avec $V' = 6\ \mathrm{m^3}$ et le même débit de sortie, la relation de Q35 donne $\dfrac{X'}{1-X'} = \dfrac{kV'}{Q_{v,out}} = \dfrac{50\times 6}{0{,}140} \approx 2\,140$, soit $X' \approx 0{,}9995$ : la valeur annoncée est cohérente avec le modèle. **Commentaire** : en doublant (un peu plus) le volume du réacteur, donc le temps de passage $\tau = V/Q_{v,out}$, le taux de conversion ne gagne que 0,05 point (la fraction de $\mathrm{P_4}$ non converti passe de 0,1 % à 0,05 %). Ce gain est négligeable devant le surcoût d'un réacteur deux fois plus volumineux : le réacteur de 2,8 m³ suffit.

## Partie III — Dosage des phosphates dans une eau de rivière

### Q37
#### Solution
**Verrerie** (volumes en gras dans le protocole) : les **2 mL d'eau à tester** fixent la quantité de phosphate dosée et doivent être mesurés avec précision, à la **pipette jaugée de 2 mL** (avec propipette) ; le **1 mL d'acide sulfurique** à 10 mol/L est un réactif en large excès dont le volume n'a pas besoin d'être précis : **pipette graduée** (ou petite éprouvette graduée), avec gants et lunettes.

**Pourquoi pas de dosage pH-métrique par la soude** : l'acide phosphorique est un **triacide** (pKa = 2,1 ; 7,2 ; 12,3) dont la troisième acidité n'est pratiquement pas titrable dans l'eau (saut de pH non détectable), et l'échantillon (eau de rivière ou extrait d'engrais) est **très dilué** (limite réglementaire de 0,5 mg/L) et contient d'autres espèces acido-basiques : aucun saut de pH net et exploitable n'apparaît à l'équivalence. La méthode spectrophotométrique après formation du complexe bleu est beaucoup plus **sensible et sélective**.

### Q38
#### Solution
Diagramme de prédominance de $\mathrm{H_3PO_4}$ (pKa 2,1 ; 7,2 ; 12,3) :

- $pH < 2{,}1$ : $\mathrm{H_3PO_4}$ prédomine ;
- $2{,}1 < pH < 7{,}2$ : $\mathrm{H_2PO_4^-}$ ;
- $7{,}2 < pH < 12{,}3$ : $\mathrm{HPO_4^{2-}}$ ;
- $pH > 12{,}3$ : $\mathrm{PO_4^{3-}}$.

Dans la solution réalisée : 1 mL de $\mathrm{H_2SO_4}$ à 10 mol/L dans 25 mL donnent une concentration apportée de $10/25 = 0{,}4\ \mathrm{mol\cdot L^{-1}}$ ; l'acide sulfurique étant un diacide fort (c'est lui que vise la donnée « diacide fort »), $[\mathrm{H_3O^+}] \approx 0{,}8\ \mathrm{mol\cdot L^{-1}}$, soit $pH = -\log(0{,}8) \approx 0{,}1 < 2{,}1$. Les ions phosphate se trouvent donc majoritairement sous la forme **$\mathrm{H_3PO_4(aq)}$**.

### Q39
#### Solution
Le complexe jaune $\mathrm{C_J}$ est réduit en complexe bleu $\mathrm{C_B}$ par l'acide ascorbique (réducteur), avec 4 électrons échangés (passage de $\mathrm{C_J^{3-}}$ à $\mathrm{C_B^{7-}}$) :

$$\boxed{\mathrm{[(MoO_3)_{12}(PO_4)]^{3-}(aq) + 2\,AscH_2(aq) \rightarrow [(MoO_3)_{12}(PO_4)]^{7-}(aq) + 2\,Asc(aq) + 4\,H^+(aq)}}$$

**Quantitative à 25 °C** : $E^\circ(\mathrm{C_J/C_B}) = 0{,}50$ V est supérieur à $E^\circ(\mathrm{Asc/AscH_2}) = 0{,}1$ V. Avec $n = 4$ électrons échangés et $\frac{RT}{F}\ln 10 \approx 0{,}06$ V :

$$\log K^\circ = \frac{n\,\Delta E^\circ}{0{,}06} = \frac{4\times(0{,}5-0{,}1)}{0{,}06} = \frac{1{,}6}{0{,}06} \approx 27$$

$$\boxed{K^\circ \approx 10^{27} \gg 1}$$

La réaction (4) est donc **quantitative**.

### Q40
#### Solution
**Conditions d'application de la loi de Beer-Lambert** : solution **diluée** (pas d'interaction entre molécules absorbantes), milieu **homogène**, rayonnement **monochromatique** (ici 835 nm), et une seule espèce absorbante à cette longueur d'onde ($\mathrm{C_J}$ n'absorbe pas à 835 nm, d'après l'énoncé).

Loi de Beer-Lambert : $A = \varepsilon\,l\,[\mathrm{C_B}]$. D'après les stœchiométries des réactions (3) et (4), une mole de phosphate (sous forme $\mathrm{H_3PO_4}$) donne une mole de $\mathrm{C_B}$. Le prélèvement de 2 mL est dilué dans 25 mL :

$$[\mathrm{C_B}] = \frac{2}{25}\,c_e$$

où $c_e$ est la concentration en ions phosphate de l'échantillon. D'où :

$$\boxed{A = \varepsilon\,l\,\frac{2}{25}\,c_e \ \propto\ c_e}$$

L'absorbance est bien **proportionnelle à $c_e$**.

### Q41
#### Solution
La droite d'étalonnage de la figure 7 a pour équation $A = 0{,}7619\,c$, où $c$ est la concentration massique de l'échantillon en $\mathrm{mg\cdot L^{-1}}$ (exprimée en acide phosphorique). Pour $A = 0{,}25$ :

$$c_e = \frac{0{,}25}{0{,}76} \approx 0{,}33\ \mathrm{mg\cdot L^{-1}}$$

Incertitude-type sur l'absorbance (précision de 0,05) : $u(A) = 0{,}05/\sqrt{3}$. Comme $c_e$ est proportionnelle à $A$ :

$$u(c_e) = c_e\,\frac{u(A)}{A} = \frac{0{,}33}{5\sqrt{3}} \approx 0{,}04\ \mathrm{mg\cdot L^{-1}}$$

$$\boxed{c_e = 0{,}33 \pm 0{,}04\ \mathrm{mg\cdot L^{-1}}}$$

L'écart à la limite réglementaire vaut $\dfrac{0{,}5 - 0{,}33}{0{,}04} \approx 4$ incertitudes-types (la conversion en ions phosphate, de masse molaire 95 contre 98 $\mathrm{g\cdot mol^{-1}}$, ne change pas la conclusion). La teneur est inférieure à $0{,}5\ \mathrm{mg\cdot L^{-1}}$ : **l'eau respecte la réglementation**.

## Partie IV — Composés organophosphorés

### Q42
#### Solution
Par l'**approximation de l'état quasi stationnaire** appliquée au complexe $\mathrm{EACh}$ ($\mathrm{d[EACh]/dt} \approx 0$) :

$$\boxed{v_1 = v_{-1} + v_2}$$

### Q43
#### Solution
Conservation de l'enzyme : $[E]_0 = [E] + [\mathrm{EACh}]$.

Avec $v_1 = k_1[E][\mathrm{ACh}]$, $v_{-1} = k_{-1}[\mathrm{EACh}]$ et $v = v_2 = k_2[\mathrm{EACh}]$, la relation de Q42 donne $k_1[E][\mathrm{ACh}] = (k_{-1}+k_2)[\mathrm{EACh}]$, d'où :

$$[\mathrm{EACh}] = \frac{k_1[E]_0[\mathrm{ACh}]}{k_{-1}+k_2+k_1[\mathrm{ACh}]}$$

et donc :

$$v = k_2[\mathrm{EACh}] = \frac{k_2[E]_0[\mathrm{ACh}]}{\dfrac{k_{-1}+k_2}{k_1} + [\mathrm{ACh}]}$$

$$\boxed{v = \frac{v_{max}[\mathrm{ACh}]}{K_M + [\mathrm{ACh}]}\quad\text{avec}\quad K_M = \frac{k_{-1}+k_2}{k_1}\ \text{et}\ v_{max} = k_2[E]_0}$$

### Q44
#### Solution
En régime initial ($[\mathrm{ACh}] = [\mathrm{ACh}]_0$) :

$$\boxed{v_0 = \frac{v_{max}[\mathrm{ACh}]_0}{K_M + [\mathrm{ACh}]_0}}$$

$v_0 = \dfrac{v_{max}}{2}$ lorsque :

$$\boxed{[\mathrm{ACh}]_0 = K_M}$$

### Q45
#### Solution
Méthode graphique sur la figure 9 ($v_0 = f([\mathrm{ACh}]_0)$) : la courbe est une hyperbole de la forme Michaelis-Menten. On lit **$v_{max}$ au palier** (grandes concentrations en substrat) et **$K_M$ comme la concentration $[\mathrm{ACh}]_0$ pour laquelle $v_0 = v_{max}/2$** (d'après Q44). On peut aussi tracer la droite de Lineweaver-Burk $\dfrac{1}{v_0} = \dfrac{K_M}{v_{max}}\dfrac{1}{[\mathrm{ACh}]_0} + \dfrac{1}{v_{max}}$ : ordonnée à l'origine $= 1/v_{max}$, pente $= K_M/v_{max}$.

Lecture de la figure 9 (en reprenant le facteur d'échelle porté sur l'axe) : le palier donne $v_{max}$, puis $K_M$ est l'abscisse du point d'ordonnée $v_{max}/2 \approx 62\cdot 10^{6}\ \mathrm{mol\cdot L^{-1}\cdot s^{-1}}$ :

$$\boxed{v_{max} \approx 1{,}25\cdot 10^{8}\ \mathrm{mol\cdot L^{-1}\cdot s^{-1}} \qquad K_M \approx 0{,}5\ \mathrm{mmol\cdot L^{-1}}}$$

(précision de lecture : quelques pour cent sur $v_{max}$, $K_M$ entre 0,4 et 0,6 mmol/L).

### Q46
#### Solution
- **Inhibiteur compétitif** : $v'_{max} = v_{max}$ (**inchangée**) et $K'_M = K_M\left(1+\dfrac{[I]_0}{K_i}\right) > K_M$ (augmentée) ;
- **Inhibiteur incompétitif** : $v'_{max} = \dfrac{v_{max}}{1+[I]_0/K_i} < v_{max}$ et $K'_M = \dfrac{K_M}{1+[I]_0/K_i} < K_M$ (toutes deux diminuées du même facteur).

### Q47
#### Solution
Sur la figure 10 (droite de Lineweaver-Burk en présence d'inhibiteur, à $[\mathrm{chlorpyriphos}]$ fixée) :

$$\frac{1}{v_0} = \frac{K'_M}{v'_{max}}\frac{1}{[\mathrm{ACh}]_0} + \frac{1}{v'_{max}}$$

- ordonnée à l'origine $= 1/v'_{max}$ ;
- pente $= K'_M/v'_{max}$.

L'équation portée sur la figure 10 est $y = \dfrac{14{,}1}{1{,}41\cdot 10^{8}}\,x + \dfrac{1}{1{,}41\cdot 10^{8}}$, avec $x = 1/[\mathrm{ACh}]_0$ en $\mathrm{L\cdot mmol^{-1}}$. Par identification :

$$\boxed{v'_{max} = 1{,}41\cdot 10^{8}\ \mathrm{mol\cdot L^{-1}\cdot s^{-1}} \qquad K'_M = 14{,}1\ \mathrm{mmol\cdot L^{-1}}}$$

### Q48
#### Solution
On compare aux valeurs sans inhibiteur (Q45) : $v'_{max} = 1{,}41\cdot 10^{8}$ est du même ordre que $v_{max} \approx 1{,}25\cdot 10^{8}\ \mathrm{mol\cdot L^{-1}\cdot s^{-1}}$ (écart compatible avec la précision de la lecture graphique), alors que $K'_M = 14{,}1\ \mathrm{mmol\cdot L^{-1}}$ est près de trente fois plus grande que $K_M \approx 0{,}5\ \mathrm{mmol\cdot L^{-1}}$. D'après Q46, une vitesse maximale inchangée et une constante de Michaelis augmentée caractérisent un **inhibiteur compétitif** (un inhibiteur incompétitif diminuerait les deux) :

$$\boxed{\text{le chlorpyriphos est un inhibiteur compétitif de l'acétylcholinestérase}}$$

Justification : $v'_{max} \approx v_{max}$ et $K'_M = K_M(1+[I]_0/K_i) > K_M$. C'est cohérent avec le mode d'action des organophosphorés, qui se fixent sur le **site actif** de l'enzyme (sérine catalytique), en compétition avec le substrat acétylcholine.

### Q49
#### Solution
Couple $\mathrm{O_2/H_2O_2}$ : $\mathrm{O_2(g) + 2H^+ + 2e^- \rightleftharpoons H_2O_2(aq)}$, $E^\circ = 0{,}70$ V à pH 0. À pH 7, $p(\mathrm{O_2}) = 1$ bar et à la limite de détection $[\mathrm{H_2O_2}] = 10^{-8}\ \mathrm{mol\cdot L^{-1}}$ :

$$E = E^\circ + \frac{0{,}06}{2}\log\frac{p(\mathrm{O_2})\,[H^+]^2}{[\mathrm{H_2O_2}]} = 0{,}70 + 0{,}03\log\frac{10^{-14}}{10^{-8}}$$

$$\boxed{E(\mathrm{O_2/H_2O_2}) \approx 0{,}70 - 0{,}18 = 0{,}52\ \mathrm{V}}$$

Allure des courbes intensité-potentiel sur platine (les dérivés de la choline et les enzymes sont redox-inertes), avec pour seuils $E_{éq} + \eta$ :

- oxydation de $\mathrm{H_2O_2}$ en $\mathrm{O_2}$ : à partir de $0{,}52 + 0 = 0{,}52$ V, avec un palier de diffusion proportionnel à $[\mathrm{H_2O_2}]$ ;
- oxydation de l'eau en $\mathrm{O_2}$ : à partir de $0{,}8 + 1{,}1 = 1{,}9$ V (mur du solvant) ;
- réduction de $\mathrm{O_2}$ en $\mathrm{H_2O}$ : en dessous de $0{,}8 - 0{,}4 = 0{,}4$ V (palier de diffusion de $\mathrm{O_2}$) ;
- réduction de $\mathrm{O_2}$ en $\mathrm{H_2O_2}$ : en dessous de $0{,}52 - 0{,}7 = -0{,}18$ V ;
- réduction de l'eau en $\mathrm{H_2}$ : en dessous de $-0{,}4$ V (couple rapide, mur du solvant).

Schéma d'allure :

```text
  i
  ↑ anodique   O2/H2O2 : branche anodique à partir de E ≈ 0,52 V (ηa = 0),
  │            hauteur ∝ [H2O2]
  │         /
  └────────/────────────→ E (V)
 −0,4      0,4        0,7   0,8
  │        
  │         
  │          \branche cathodique O2/H2O à partir de 0,8 − 0,4 = 0,4 V (ηc = −0,4)
  ↓ cathodique
  branche cathodique H+/H2 à partir de −0,4 V
```

À **E = 0,7 V**, seule la branche anodique de $\mathrm{H_2O_2}$ est active.

### Q50
#### Solution
À $E = 0{,}7$ V : la réduction de $\mathrm{H^+/H_2}$ exigerait $E < -0{,}4$ V (absente) ; la réduction de $\mathrm{O_2/H_2O}$ exigerait $E < 0{,}8 - 0{,}4 = 0{,}4$ V (absente à 0,7 V) ; l'oxydation de l'eau exigerait $E > 0{,}8 + 1{,}1 = 1{,}9$ V (absente) ; seule l'oxydation de $\mathrm{H_2O_2}$ ($E_{éq} \leq 0{,}52$ V $< 0{,}7$ V, $\eta_a = 0$) est thermodynamiquement possible et cinétiquement rapide. Sur le **palier de diffusion**, le courant anodique vaut $i = nFA\dfrac{D}{\delta}[\mathrm{H_2O_2}]$, donc :

$$\boxed{i(0{,}7\ \mathrm{V}) \propto [\mathrm{H_2O_2}]}$$

La mesure de l'intensité à 0,7 V est bien **proportionnelle à la quantité de peroxyde d'hydrogène** en solution, elle-même proportionnelle à la quantité de choline produite, donc inversement liée à l'inhibition par l'organophosphoré.

## Bilan

- **Chimie organique (problème 1)** : mécanismes réactionnels écrits avec le formalisme des flèches courbes (protonation/déprotonation, addition nucléophile, élimination) ; tautomérie céto-énolique et équilibres (calcul de $\Delta_rH^\circ$ par les énergies de liaison) ; stéréochimie de configuration (stéréoisomères, énantiomères, diastéréoisomères, chiralité, descripteurs E/Z, projection de Fischer) ; spectroscopies RMN ¹H (attribution, multiplicités, $^3J$ cis/trans) et IR (bandes caractéristiques) ; contrôle cinétique vs thermodynamique ; contrôle de charges vs contrôle orbitalaire (addition 1,2 vs 1,4 de Michael) ; réactions classiques : aldolisation, Cannizzaro (croisée), crotonisation acide (E1 via énol) et basique (E1cb), estérification, nitration, tosylation/cyclisation.
- **Procédé et dosages (problème 2, parties II–III)** : loi de van't Hoff et quotient réactionnel (influence de P et T), bilan de matière en RPAC ($vV = F_{in}X$, loi d'ordre 1 : $X/(1-X) = k\tau$), loi de Beer-Lambert et dilution, diagrammes de prédominance acido-basique, constante d'équilibre redox ($\log K = n\Delta E^\circ/0{,}06$).
- **Cinétique enzymatique et électrochimie (partie IV)** : Michaelis-Menten (ARQS, $K_M = (k_{-1}+k_2)/k_1$, $v_{max} = k_2[E]_0$, $v_0 = v_{max}/2$ pour $[S]_0 = K_M$), inhibiteurs compétitif (vmax inchangé, $K_M$ augmenté) et incompétitif (les deux diminués), lecture de Lineweaver-Burk ($1/v$ en fonction de $1/[S]$), courbes i–E et surtensions (mesure ampérométrique sélective à 0,7 V).
- **Lectures graphiques** : figure 7 (droite d'étalonnage), figure 9 (palier et demi-palier), figure 10 (équation de la droite) ; les valeurs lues sont données avec leur ordre de précision.

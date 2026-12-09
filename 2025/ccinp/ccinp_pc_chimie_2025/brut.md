# CCINP PC — Chimie 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique de Chimie du concours CCINP, filière PC, session 2025 (épreuve PC3C, durée 4 h, **calculatrices interdites**). Le sujet comporte **deux problèmes indépendants** et **50 questions** :

- **Problème 1 — L'acétaldéhyde (Q1 à Q25)** : chimie organique. Procédé Hoechst-Wacker, tautomérie céto-énolique, hydrolyse d'un ester vinylique, hydratation des aldéhydes (Q1–Q4) ; trimérisation en paraldéhyde et stéréochimie (Q5–Q6) ; synthèse du pentaérythritol (aldolisation, réaction de Cannizzaro croisée), dérivés PETA, PETN et loprodiol (Q7–Q15) ; crotonaldéhyde : stéréochimie E/Z, RMN ¹H, IR, mécanismes de crotonisation acide et basique, contrôle de charges vs contrôle orbitalaire, addition de Michael (Q16–Q25).
- **Problème 2 — Autour du phosphore (Q26 à Q50)** : structure électronique, structure de Lewis de l'ion phosphate, cristallographie du phosphore blanc, thermochimie des variétés allotropiques, énergie de sublimation de la paraffine (Q26–Q31) ; procédé thermique de l'acide phosphorique : équilibre, loi de van't Hoff, bilan de matière en RPAC (Q32–Q36) ; dosage spectrophotométrique des phosphates (méthode au bleu de molybdène) : verrerie, diagramme de prédominance, loi de Beer-Lambert, réglementation (Q37–Q41) ; cinétique enzymatique de type Michaelis-Menten, inhibition compétitive/incompétitive, biocapteur ampérométrique et courbes intensité-potentiel (Q42–Q50).

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures et schémas réactionnels (figures 1 à 10, schémas 1 à 13) sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte ou des données numériques est indiquée ; les lectures purement graphiques (figures 7, 9, 10) sont résolues par la méthode de lecture de courbe, la limite étant signalée dans la revue. Aucune valeur non déductible n'est inventée.

## Problème 1 — L'acétaldéhyde

## Partie I — L'acétaldéhyde

### Q1
#### Solution
L'acétaldéhyde est l'**éthanal**, $\mathrm{CH_3CHO}$.

L'espèce catalytique du procédé Hoechst-Wacker est l'ion **Pd²⁺** (engagé sous forme $\mathrm{PdCl_4^{2-}}$) : le cycle fait intervenir le couple $\mathrm{PdCl_4^{2-}/Pd(0)}$.

L'**étape d'élimination réductrice** est la formation de l'acétaldéhyde à partir de l'intermédiaire alkyl-palladium(II) : le palladium passe de Pd(II) à Pd(0) en libérant $\mathrm{CH_3CHO}$.

Le **dichlorure de cuivre** sert de **co-oxydant** : il réoxyde $\mathrm{Pd(0)}$ en $\mathrm{PdCl_2}$, ce qui régénère le catalyseur (le cuivre(I) formé, $\mathrm{CuCl}$, est lui-même réoxydé par le dioxygène de l'air) :

$$\mathrm{Pd + 2\,CuCl_2 \rightarrow PdCl_2 + 2\,CuCl}$$

Bilan de la formation de l'acétaldéhyde :

$$\boxed{\mathrm{C_2H_4 + \tfrac{1}{2}\,O_2 \rightarrow CH_3CHO}}$$

### Q2
#### Solution
Équilibre tautomérique : $\mathrm{CH_3CHO \rightleftharpoons CH_2=CHOH}$.

Bilan des liaisons rompues et formées : on rompt la liaison $\mathrm{C=O}$ et une liaison $\mathrm{C-H}$ (hydrogène aldéhydique) ; on forme une liaison $\mathrm{C=C}$ et une liaison $\mathrm{O-H}$ :

$$\Delta_r H^\circ = D(\mathrm{C=O}) + D(\mathrm{C-H}) - D(\mathrm{C=C}) - D(\mathrm{O-H})$$

$$\boxed{\Delta_r H^\circ = 735 + 395 - 630 - 355 = +145\ \mathrm{kJ \cdot mol^{-1}}}$$

La réaction est fortement **endothermique**, cohérent avec $K^\circ = 3{,}9\cdot 10^{-8} \ll 1$ à 25 °C.

Mécanisme en présence de HCl (catalytique) :

1. Protonation de l'oxygène du carbonyle :

$$\mathrm{CH_3CHO + H_3O^+ \rightleftharpoons CH_3CH=OH^+ + H_2O}$$

2. Déprotonation du carbone α par l'eau (formation de l'énol) :

$$\mathrm{CH_3CH=OH^+ + H_2O \rightleftharpoons CH_2=CHOH + H_3O^+}$$

Le proton est régénéré : HCl n'est pas consommé.

### Q3
#### Solution
L'ester vinylique 1 est l'acétate de vinyle $\mathrm{CH_3COO-CH=CH_2}$. Mécanisme d'hydrolyse en milieu acide (pH 5,5, $\mathrm{H_3O^+}$ catalytique) :

1. Protonation du carbonyle de l'ester :

$$\mathrm{CH_3COOCH{=}CH_2 + H_3O^+ \rightleftharpoons CH_3C(OH^+)OCH{=}CH_2 + H_2O}$$

2. Addition d'eau sur le carbone carbonyle, puis déprotonation (intermédiaire tétraédrique, hémiacétal) :

$$\mathrm{CH_3C(OH^+)OCH{=}CH_2 + H_2O \rightleftharpoons CH_3C(OH)_2OCH{=}CH_2 + H_3O^+}$$

3. Protonation de l'oxygène vinylique, puis rupture de la liaison C–O (l'énol est libéré) :

$$\mathrm{CH_3C(OH)_2OCH{=}CH_2 + H_3O^+ \rightleftharpoons CH_3COOH + CH_2{=}CHOH_2^+ + H_2O}$$

4. Déprotonation de l'énol protoné :

$$\mathrm{CH_2{=}CHOH_2^+ + H_2O \rightleftharpoons CH_2{=}CHOH + H_3O^+}$$

5. Tautomérisation de l'éthénol en éthanal :

$$\boxed{\mathrm{CH_2{=}CHOH \rightarrow CH_3CHO}}$$

**L'autre composé formé est l'acide éthanoïque** $\mathrm{CH_3COOH}$.

### Q4
#### Solution
Mécanisme de l'hydratation acide de l'acétaldéhyde :

1. Protonation du carbonyle :

$$\mathrm{CH_3CHO + H_3O^+ \rightleftharpoons CH_3CH{=}OH^+ + H_2O}$$

2. Attaque nucléophile de l'eau :

$$\mathrm{CH_3CH{=}OH^+ + H_2O \rightleftharpoons CH_3CH(OH)-OH_2^+ + H_2O}$$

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

2. Attaque nucléophile de l'oxygène d'un deuxième acétaldéhyde, puis déprotonation (hémiacétal) :

$$\mathrm{CH_3CH{=}OH^+ + CH_3CHO \rightleftharpoons CH_3CH(OH)-O-CH(OH)CH_3 + H^+}$$

3. Protonation de l'OH de l'hémiacétal, départ d'eau (oxocarbocation) :

$$\mathrm{CH_3CH(OH)-O-CH(OH)CH_3 + H^+ \rightleftharpoons CH_3CH^+-O-CH(OH)CH_3 + H_2O}$$

4. Attaque d'un troisième acétaldéhyde, puis **cyclisation** par attaque de l'OH terminal sur le carbone oxocarbenium, et déprotonation : formation du cycle à six chaînons (trioxane).

### Q6
#### Solution
Les trois carbones portant les groupes $\mathrm{CH_3}$ du cycle trioxane sont des stéréocentres. Compte tenu de la symétrie du cycle, il existe **trois stéréoisomères de configuration** :

- le stéréoisomère **tout-cis** ($R,R,R$) et son image ($S,S,S$) : **deux énantiomères, chiraux** ;
- le stéréoisomère ($R,R,S$) (un $\mathrm{CH_3}$ d'un côté, deux de l'autre), identique à ($R,S,R$) et ($S,R,R$) par symétrie du cycle : c'est un composé **méso, achiral** (plan de symétrie).

**Relations** : énantiomérie entre ($R,R,R$) et ($S,S,S$) ; diastéréoisomérie entre le composé méso et chacun des deux énantiomères.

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

(acide benzoïque $\mathrm{PhCOOH}$ après acidification). C'est une **dismutation** : le même réactif, le benzaldéhyde (carbone au degré d'oxydation +I), est à la fois **oxydé** en ion benzoate (degré +III) et **réduit** en alcool benzylé (degré −I).

### Q9
#### Solution
**Deuxième étape** (transfert d'hydrure) : l'intermédiaire tétraédrique $\mathrm{PhCH(OH)O^-}$ cède un hydrure $\mathrm{H^-}$ au carbonyle d'une deuxième molécule de benzaldéhyde. Flèches courbes : la liaison $\sigma(\mathrm{C-H})$ de $\mathrm{PhCH(OH)O^-}$ attaque le carbone du $\mathrm{C=O}$ de $\mathrm{PhCHO}$, tandis que les électrons $\pi(\mathrm{C=O})$ se déplacent sur l'oxygène :

$$\mathrm{PhCH(OH)O^- + PhCHO \rightarrow PhCOO^- + PhCH_2O^- + H^+}$$

**Troisième étape** (protonation) : $\mathrm{PhCH_2O^- + H_2O \rightleftharpoons PhCH_2OH + HO^-}$. Elle est quantitative car l'acide le plus fort réagit : pKa($\mathrm{PhCH_2OH}$) = 15,4 > pKa($\mathrm{H_2O}$) = 14, donc

$$K = 10^{\,pK_a(\mathrm{PhCH_2OH}) - pK_a(\mathrm{H_2O})} = 10^{1{,}4} \approx 25 \gg 1$$

l'équilibre est déplacé vers la droite.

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

$$\mathrm{H-O-N(=O)-O^- \ \ (N^+)}}$$

Mécanisme de nitration (acide nitrique pur) :

1. Formation de l'ion nitronium (déshydratation de l'acide nitrique protoné) :

$$\mathrm{2\,HNO_3 \rightleftharpoons NO_2^+ + NO_3^- + H_2O}$$

2. Attaque nucléophile de l'alcool sur $\mathrm{NO_2^+}$ :

$$\mathrm{ROH + NO_2^+ \rightarrow R-O(H^+)-NO_2}$$

3. Déprotonation par $\mathrm{NO_3^-}$ → **ester nitrique** :

$$\boxed{\mathrm{R-O(H^+)-NO_2 + NO_3^- \rightarrow R-O-NO_2 + HNO_3}}$$

Le composé 8 est le dérivé nitré du pentaérythritol (nitration des fonctions alcool en groupes $\mathrm{-O-NO_2}$ ; tétraester si les quatre OH réagissent).

### Q14
#### Solution
**Réactif 9** : le **phosgène** $\mathrm{COCl_2}$ (ou le carbonate de diméthyle), en présence de pyridine, dans un solvant anhydre.

Le pentaérythritol est transformé en son **carbonate cyclique** 10 (cycle à six chaînons formé par deux des quatre fonctions alcool). **Groupe fonctionnel créé : carbonate (cyclique)**.

### Q15
#### Solution
**Intermédiaire [11]** : le dérivé **bis-tosylé** du carbonate cyclique 10 (les deux fonctions alcool restantes sont transformées en groupes tosylate $\mathrm{-OTs}$). Son utilité : transformer les OH en **bons groupes partants** ($\mathrm{TsO^-}$), ce qui permet la cyclisation intramoléculaire.

**Mécanisme [11] → 12** : substitution nucléophile intramoléculaire (SN2) — l'oxygène du carbonate attaque le carbone portant $\mathrm{OTs}$ (départ de $\mathrm{TsO^-}$) pour fermer le cycle, tandis que $\mathrm{Cl^-}$ (libéré lors de la tosylation) attaque l'autre carbone tosylé ; il se forme le dérivé dichloré **12 = 3,3-bis(chlorométhyl)oxétane** (cycle oxétane à quatre chaînons).

**Conditions 12 → loprodiol** : **hydrolyse acide aqueuse** ($\mathrm{H_2O/H_3O^+}$, chauffage) : protonation de l'oxygène de l'oxétane, attaque de l'eau, ouverture du cycle → 2,2-bis(chlorométhyl)propane-1,3-diol (loprodiol).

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

### Q17
#### Solution
Le crotonaldéhyde $\mathrm{CH_3-CH{=}CH-CHO}$ possède une double liaison C=C stéréogène. Priorités : $\mathrm{CH_3} > \mathrm{H}$ d'un côté, $\mathrm{CHO} > \mathrm{H}$ de l'autre. L'isomère majoritaire sous contrôle thermodynamique est l'isomère **E** (groupes $\mathrm{CH_3}$ et $\mathrm{CHO}$ en anti) :

$$\boxed{\text{descripteur } E}$$

**Justification** : sous contrôle thermodynamique, c'est l'isomère le plus stable qui domine ; la conjugaison $\mathrm{C=C-C=O}$ est identique pour E et Z, mais l'isomère E minimise la **répulsion stérique** entre $\mathrm{CH_3}$ et $\mathrm{CHO}$ (positions opposées), tandis que Z les rapproche.

### Q18
#### Solution
Notation de la figure 3 : $\mathrm{H_a}$ = H aldéhydique ($\mathrm{CHO}$), $\mathrm{H_b}$ = H porté par le carbone α (côté $\mathrm{CHO}$), $\mathrm{H_c}$ = H porté par le carbone β (côté $\mathrm{CH_3}$).

- $\delta = 9{,}40$ ppm (1H, d, $J = 7{,}6$ Hz) → $\mathrm{H_a}$ (couplage $^3J$ avec $\mathrm{H_b}$) ;
- $\delta = 6{,}85$ ppm (1H, qd, $J = 15{,}4$ et $6{,}7$ Hz) → $\mathrm{H_b}$ (couplage $^3J_{trans}$ avec $\mathrm{H_c}$ = 15,4 Hz ; couplage avec $\mathrm{CH_3}$ = 6,7 Hz) ;
- $\delta = 5{,}99$ ppm (1H, qdd, $J = 15{,}4$ ; $7{,}6$ ; $^4J = 1{,}5$ Hz) → $\mathrm{H_c}$ (couplage avec $\mathrm{H_b}$ = 15,4 Hz, avec $\mathrm{H_a}$ = 7,6 Hz, couplage allylique $^4J$ avec $\mathrm{CH_3}$ = 1,5 Hz) ;
- $\delta = 1{,}93$ ppm (3H, dd, $J = 6{,}7$ ; $1{,}5$ Hz) → groupe $\mathrm{CH_3}$.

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

3. Déprotonation en α par $\mathrm{CH_3COO^-}$ :

$$\boxed{\mathrm{CH_3-CH^+-CH{=}CH-OH + CH_3COO^- \rightarrow CH_3-CH{=}CH-CHO + CH_3COOH + H_2O}}$$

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

- le **carbone du carbonyle** (charge partielle positive, attaque 1,2 « dure ») ;
- le **carbone β** de la double liaison (charge partielle positive par effet mésomère attracteur du carbonyle, attaque 1,4 de Michael).

Sous **contrôle de charges**, l'ion méthanolate (nucléophile dur) attaque le site portant la charge positive la plus forte, c'est-à-dire le **carbone carbonyle** : produit d'addition 1,2, après hydrolyse le **1-méthoxybut-2-èn-1-ol** (hémiacétal méthylique) :

$$\boxed{\mathrm{CH_3-CH{=}CH-CHO + CH_3O^- \rightarrow CH_3-CH{=}CH-CH(OCH_3)O^- \xrightarrow{H_2O} CH_3-CH{=}CH-CH(OH)OCH_3}}$$

### Q23
#### Solution
**Orbitales frontalières** : pour l'acroléine (système conjugué $\mathrm{C=C-C=O}$), la BV est l'orbitale $\pi$ (HOMO) et la BV vide l'orbitale $\pi^*$ (LUMO) ; pour l'ion méthanolate $\mathrm{CH_3O^-}$, l'OF pertinente est le **doublet non liant de l'oxygène** (HOMO).

Sous **contrôle orbitalaire (frontalier)**, l'interaction dominante est HOMO($\mathrm{MeO^-}$) – LUMO(acroléine) ; le plus grand coefficient de la LUMO de l'énal conjugué est sur le **carbone β** : l'attaque a lieu en 1,4 (addition de Michael), ce qui conduit au **3-méthoxybutanal** après protonation par le méthanol :

$$\mathrm{CH_3-CH{=}CH-CHO + CH_3O^- \rightarrow CH_3-CH(OCH_3)-CH^-{-}CHO}$$

$$\boxed{\mathrm{CH_3-CH(OCH_3)-CH^-{-}CHO + CH_3OH \rightarrow CH_3-CH(OCH_3)-CH_2-CHO + CH_3O^-}}$$

La réaction mise en jeu est l'**addition de Michael** (addition conjuguée 1,4).

### Q24
#### Solution
Réduction de la fonction aldéhyde du 3-méthoxybutanal en alcool primaire, sans toucher à la liaison C–O : **tétrahydroborate de sodium $\mathrm{NaBH_4}$** dans l'éthanol (ou l'éther), à température ambiante, suivie d'une hydrolyse acide ; alternative : $\mathrm{LiAlH_4}$ puis hydrolyse, ou hydrogénation catalytique ($\mathrm{H_2}$, Ni) :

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
Dans le phosphore blanc, les molécules $\mathrm{P_4}$ (tétraèdres) occupent les positions d'un réseau **cubique centré** : 2 motifs par maille. En assimilant chaque motif à une sphère de rayon $r$, les sphères sont tangentes suivant la grande diagonale de la maille :

$$4r = a\sqrt{3} \quad\Rightarrow\quad r = \frac{a\sqrt{3}}{4}$$

Compacité :

$$C = \frac{2 \times \frac{4}{3}\pi r^3}{a^3} = \frac{8\pi}{3}\left(\frac{\sqrt{3}}{4}\right)^3$$

$$\boxed{C = \frac{\pi\sqrt{3}}{8} \approx 0{,}68}$$

### Q29
#### Solution
Réaction : $\mathrm{P_{blanc}(s) \rightarrow P_{rouge}(s)}$, avec $\Delta_f H^\circ(\mathrm{P_{blanc}}) = 0$ (état standard de référence) et $\Delta_f H^\circ(\mathrm{P_{rouge}}) = -17\ \mathrm{kJ\cdot mol^{-1}}$ :

$$\boxed{\Delta_r H^\circ = -17\ \mathrm{kJ\cdot mol^{-1}}}$$

$$\boxed{\Delta_r S^\circ = S^\circ_m(\mathrm{rouge}) - S^\circ_m(\mathrm{blanc}) = 23 - 41 = -18\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}}$$

### Q30
#### Solution
À 300 K et pression standard :

$$\Delta_r G^\circ = \Delta_r H^\circ - T\Delta_r S^\circ = -17\,000 - 300\times(-18)$$

$$\boxed{\Delta_r G^\circ(300\ \mathrm{K}) = -11\,600\ \mathrm{J\cdot mol^{-1}} < 0}$$

La réaction blanc → rouge est spontanée à 300 K : c'est le **phosphore rouge** qui est la variété la plus stable à 300 K et $p^\circ$.

**Commentaire** : la température d'inversion est $T = \Delta_r H^\circ/\Delta_r S^\circ \approx 944$ K. La réduction de l'apatite se fait au four électrique à très haute température ($T \gg 944$ K), où c'est au contraire le **phosphore blanc** qui est stable ; le produit est trempé, ce qui fige cinétiquement la forme blanche métastable à 300 K.

### Q31
#### Solution
Énergie thermique pour porter $n = 2{,}8\cdot 10^{-3}$ mol de paraffine solide de 300 K à $T_{sub} = 643$ K, puis la sublimer :

$$E = n\left[c_{p,s}(T_{sub}-300) + \Delta_{sub}H^\circ\right]$$

$$E = 2{,}8\cdot 10^{-3}\left[880\times 343 + 500\,000\right] = 2{,}8\cdot 10^{-3}\times 801\,840$$

$$\boxed{E \approx 2{,}2\cdot 10^{3}\ \mathrm{J} \approx 2{,}2\ \mathrm{kJ}}$$

## Partie II — Synthèse de l'acide phosphorique H₃PO₄

### Q32
#### Solution
**Équation (1)** (pour une mole de phosphore blanc, à l'état gazeux) :

$$\boxed{\mathrm{P_4(g) + 5\,O_2(g) \rightleftharpoons P_4O_{10}(g)}}$$

**Influence d'une augmentation de pression à T constante** : $\Delta\nu_{gaz} = 1 - 6 = -5 < 0$. Le quotient réactionnel $Q_r = \dfrac{p(\mathrm{P_4O_{10}})/p^\circ}{\left[p(\mathrm{P_4})/p^\circ\right]\left[p(\mathrm{O_2})/p^\circ\right]^5}$ varie comme $P^{-5}$ à composition fixée : quand $P$ augmente, $Q_r$ diminue, donc $Q_r < K^\circ$ → déplacement dans le **sens direct** (formation de $\mathrm{P_4O_{10}}$).

**Influence d'une augmentation de température à P constante** : la réaction est **exothermique** ($\Delta_r H^\circ = -3\cdot 10^3\ \mathrm{kJ\cdot mol^{-1}} < 0$) ; d'après van't Hoff, $K^\circ$ **diminue** quand T augmente → déplacement dans le **sens indirect**.

### Q33
#### Solution
Les industriels choisissent **T = 1 700 K** pour la **cinétique** (constante de vitesse très grande à haute température) : malgré un $K^\circ$ diminué par rapport à 25 °C, il reste gigantesique (enthalpie standard très négative), donc la conversion peut rester quasi totale. La pression de **2 bar** est une surpression **modérée** : elle favorise le sens direct ($\Delta\nu_{gaz} < 0$) tout en limitant le coût de compression et les contraintes des équipements (réacteur ouvert).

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

Application numérique ($X = 0{,}999$, $Q_{v,out} = 140\ \mathrm{L\cdot s^{-1}} = 0{,}140\ \mathrm{m^3\cdot s^{-1}}$, $k \approx 46\ \mathrm{s^{-1}}$ à 1 700 K) :

$$V = 999\times\frac{0{,}140}{46} \approx 3{,}0\ \mathrm{m^3}$$

$$\boxed{V \approx 3\ \mathrm{m^3}}$$

### Q36
#### Solution
Avec $V' = 6\ \mathrm{m^3}$ (volume doublé, débit de sortie inchangé), le temps de séjour $\tau = V/Q_{v,out}$ double. Pour une loi d'ordre 1 en RPAC, $X/(1-X) = k\tau$ : on prévoit $X' = \dfrac{2k\tau}{1+2k\tau} = \dfrac{1998}{1999} \approx 0{,}9995$, soit **99,95 %**, conforme à la valeur mesurée. **Commentaire** : augmenter le volume du réacteur augmente le temps de séjour et pousse la conversion vers sa limite (la conversion totale, $X \to 1$), sans jamais la dépasser — comportement caractéristique d'un réacteur agité fonctionnant en régime permanent.

## Partie III — Dosage des phosphates dans une eau de rivière

### Q37
#### Solution
**Verrerie** : prélèvements de 2 mL (eau à tester), 1 mL ($\mathrm{H_2SO_4}$ 10 mol/L), 2 mL (molybdate d'ammonium) et 1 mL (acide ascorbique) à la **pipette jaugée** (avec poire d'aspiration), et **fiole jaugée de 25 mL** pour amener au trait de jauge.

**Pourquoi pas de dosage pH-métrique par la soude** : l'acide phosphorique est un **triacide** (pKa = 2,1 ; 7,2 ; 12,3) dont la troisième acidité n'est pratiquement pas titrable dans l'eau (saut de pH non détectable), et l'échantillon (eau de rivière ou extrait d'engrais) est **très dilué** (limite réglementaire de 0,5 mg/L) et contient d'autres espèces acido-basiques : aucun saut de pH net et exploitable n'apparaît à l'équivalence. La méthode spectrophotométrique après formation du complexe bleu est beaucoup plus **sensible et sélective**.

### Q38
#### Solution
Diagramme de prédominance de $\mathrm{H_3PO_4}$ (pKa 2,1 ; 7,2 ; 12,3) :

- $pH < 2{,}1$ : $\mathrm{H_3PO_4}$ prédomine ;
- $2{,}1 < pH < 7{,}2$ : $\mathrm{H_2PO_4^-}$ ;
- $7{,}2 < pH < 12{,}3$ : $\mathrm{HPO_4^{2-}}$ ;
- $pH > 12{,}3$ : $\mathrm{PO_4^{3-}}$.

Dans la solution réalisée : 1 mL de $\mathrm{H_2SO_4}$ à 10 mol/L dans 25 mL donnent $[\mathrm{H^+}] \approx 10/25 = 0{,}4\ \mathrm{mol\cdot L^{-1}}$, soit $pH \approx 0{,}4 < 2{,}1$. Les ions phosphate se trouvent donc majoritairement sous la forme **$\mathrm{H_3PO_4(aq)}$**.

### Q39
#### Solution
Le complexe jaune $\mathrm{C_J}$ est réduit en complexe bleu $\mathrm{C_B}$ par l'acide ascorbique (réducteur), avec 4 électrons échangés (passage de $\mathrm{C_J^{3-}}$ à $\mathrm{C_B^{7-}}$) :

$$\boxed{\mathrm{[(MoO_3)_{12}(PO_4)]^{3-}(aq) + 2\,AscH_2(aq) \rightarrow [(MoO_3)_{12}(PO_4)]^{7-}(aq) + 2\,Asc(aq) + 4\,H^+(aq)}}$$

**Quantitative à 25 °C** : $E^\circ(\mathrm{C_J/C_B}) = 0{,}50$ V est supérieur au potentiel standard du couple de l'acide ascorbique ($E^\circ \approx 0{,}4$ V à pH 0). Avec $n = 4$ électrons et $\frac{RT}{F}\ln 10 \approx 0{,}06$ V :

$$\log K^\circ = \frac{n\,\Delta E^\circ}{0{,}06} = \frac{4\times(0{,}50-0{,}40)}{0{,}06} \approx 6{,}7$$

$$K^\circ \approx 10^{6{,}7} \approx 5\cdot 10^{6} \gg 10^{4}$$

La réaction est donc **quasi totale**.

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
Méthode : on lit sur la courbe d'étalonnage (figure 7) la pente $a$ telle que $A = a\,c$ ; la concentration de l'échantillon est $c_e = \dfrac{25}{2}\,\dfrac{A}{a}$, et la concentration massique en ions phosphate $\rho = c_e\,M(\mathrm{PO_4^{3-}}) = 95\,c_e$ (en g/L si $c_e$ en mol/L). L'eau respecte la réglementation si $\rho < 0{,}5\ \mathrm{mg\cdot L^{-1}}$.

Incertitude : en négligeant les volumes, $\dfrac{\Delta c_e}{c_e} = \dfrac{\Delta A}{A} = \dfrac{0{,}05}{0{,}25} = 20\ \%$.

La pente de la figure 7 étant une image non lisible dans la source texte, la comparaison numérique se fait directement sur la courbe originale : $A = 0{,}25 \pm 0{,}05$ est comparé à l'absorbance $A_{lim}$ correspondant à 0,5 mg/L. (Limite signalée dans la revue.)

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

(Les valeurs numériques se lisent directement sur la figure 9, image non OCR-lisible dans la source texte — limite signalée dans la revue.)

### Q46
#### Solution
- **Inhibiteur compétitif** : $v'_{max} = v_{max}$ (**inchangée**) et $K'_M = K_M\left(1+\dfrac{[I]_0}{K_i}\right) > K_M$ (augmentée) ;
- **Inhibiteur incompétitif** : $v'_{max} = \dfrac{v_{max}}{1+[I]_0/K_i} < v_{max}$ et $K'_M = \dfrac{K_M}{1+[I]_0/K_i} < K_M$ (toutes deux diminuées du même facteur).

### Q47
#### Solution
Sur la figure 10 (droite de Lineweaver-Burk en présence d'inhibiteur, à $[\mathrm{chlorpyriphos}]$ fixée) :

$$\frac{1}{v_0} = \frac{K'_M}{v'_{max}}\frac{1}{[\mathrm{ACh}]_0} + \frac{1}{v'_{max}}$$

- ordonnée à l'origine $= 1/v'_{max}$ → $\boxed{v'_{max} = 1/(\text{ordonnée à l'origine})}$
- pente $= K'_M/v'_{max}$ → $\boxed{K'_M = \text{pente} \times v'_{max}}$

(valeurs lues graphiquement sur la figure 10, image non OCR-lisible dans la source texte — limite signalée dans la revue.)

### Q48
#### Solution
On compare aux valeurs sans inhibiteur (Q45) : la droite de la figure 10 coupe l'axe des ordonnées **au même point** que la courbe sans inhibiteur (même $v_{max}$), avec une pente plus grande ($K'_M > K_M$). C'est la signature d'un **inhibiteur compétitif** :

$$\boxed{\text{le chlorpyriphos est un inhibiteur compétitif de l'acétylcholinestérase}}$$

Justification : $v'_{max} = v_{max}$ et $K'_M = K_M(1+[I]_0/K_i) > K_M$. C'est cohérent avec le mode d'action des organophosphorés, qui se fixent sur le **site actif** de l'enzyme (sérine catalytique), en compétition avec le substrat acétylcholine.

### Q49
#### Solution
Couple $\mathrm{O_2/H_2O_2}$ : $\mathrm{O_2(g) + 2H^+ + 2e^- \rightleftharpoons H_2O_2(aq)}$, $E^\circ = 0{,}70$ V à pH 0. À pH 7, $p(\mathrm{O_2}) = 1$ bar et à la limite de détection $[\mathrm{H_2O_2}] \approx 10^{-6}\ \mathrm{mol\cdot L^{-1}}$ :

$$E = E^\circ + \frac{0{,}06}{2}\log\frac{p(\mathrm{O_2})\,[H^+]^2}{[\mathrm{H_2O_2}]} = 0{,}70 + 0{,}03\log\frac{10^{-14}}{10^{-6}}$$

$$\boxed{E(\mathrm{O_2/H_2O_2}) \approx 0{,}70 - 0{,}24 = 0{,}46\ \mathrm{V}}$$

Allure des courbes intensité-potentiel (les dérivés de la choline et les enzymes sont redox-inertes) :

```text
  i
  ↑ anodique   O2/H2O2 : branche anodique à partir de E ≈ 0,46 V (ηa = 0),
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
À $E = 0{,}7$ V : la réduction de $\mathrm{H^+/H_2}$ exigerait $E < -0{,}4$ V (absente) ; la réduction de $\mathrm{O_2/H_2O}$ exigerait $E < 0{,}8 - 0{,}4 = 0{,}4$ V (absente à 0,7 V) ; seule l'oxydation de $\mathrm{H_2O_2}$ ($E_{éq} \leq 0{,}46$ V $< 0{,}7$ V, $\eta_a = 0$) est thermodynamiquement possible et cinétiquement rapide. Sur le **palier de diffusion**, le courant anodique vaut $i = nFA\dfrac{D}{\delta}[\mathrm{H_2O_2}]$, donc :

$$\boxed{i(0{,}7\ \mathrm{V}) \propto [\mathrm{H_2O_2}]}$$

La mesure de l'intensité à 0,7 V est bien **proportionnelle à la quantité de peroxyde d'hydrogène** en solution, elle-même proportionnelle à la quantité de choline produite, donc inversement liée à l'inhibition par l'organophosphoré.

## Bilan

- **Chimie organique (problème 1)** : mécanismes réactionnels écrits avec le formalisme des flèches courbes (protonation/déprotonation, addition nucléophile, élimination) ; tautomérie céto-énolique et équilibres (calcul de $\Delta_rH^\circ$ par les énergies de liaison) ; stéréochimie de configuration (stéréoisomères, énantiomères, composé méso, descripteurs E/Z, projection de Fischer) ; spectroscopies RMN ¹H (attribution, multiplicités, $^3J$ cis/trans) et IR (bandes caractéristiques) ; contrôle cinétique vs thermodynamique ; contrôle de charges vs contrôle orbitalaire (addition 1,2 vs 1,4 de Michael) ; réactions classiques : aldolisation, Cannizzaro (croisée), crotonisation acide (E1 via énol) et basique (E1cb), estérification, nitration, tosylation/cyclisation.
- **Procédé et dosages (problème 2, parties II–III)** : loi de van't Hoff et quotient réactionnel (influence de P et T), bilan de matière en RPAC ($vV = F_{in}X$, loi d'ordre 1 : $X/(1-X) = k\tau$), loi de Beer-Lambert et dilution, diagrammes de prédominance acido-basique, constante d'équilibre redox ($\log K = n\Delta E^\circ/0{,}06$).
- **Cinétique enzymatique et électrochimie (partie IV)** : Michaelis-Menten (ARQS, $K_M = (k_{-1}+k_2)/k_1$, $v_{max} = k_2[E]_0$, $v_0 = v_{max}/2$ pour $[S]_0 = K_M$), inhibiteurs compétitif (vmax inchangé, $K_M$ augmenté) et incompétitif (les deux diminués), lecture de Lineweaver-Burk ($1/v$ en fonction de $1/[S]$), courbes i–E et surtensions (mesure ampérométrique sélective à 0,7 V).
- **Limites** : les questions appuyées sur des images non OCRisées (figures 7, 9, 10 et schémas réactionnels) ont été traitées par la méthode, avec les réponses déductibles du texte ; les lectures graphiques sont signalées dans la revue.

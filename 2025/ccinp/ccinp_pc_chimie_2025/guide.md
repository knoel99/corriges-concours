# CCINP PC — Chimie 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/e7dcb9c149270b3532000b122a3e1841ba969434#diff-c197ccaf3ba773e6f33f854c74cca7ed8f04be150754a8e6035bbbffb2207837) |

## Présentation du sujet

Épreuve spécifique de Chimie du concours CCINP, filière PC, session 2025 (PC3C, **4 heures, calculatrices interdites**). Deux problèmes indépendants, **50 questions** au total, très inégaux en difficulté : beaucoup de questions de cours ou d'application directe (Q1, Q8, Q16–Q19, Q26–Q30, Q32, Q37–Q38, Q42–Q44, Q46, Q49–Q50) rapportent vite des points, tandis que les mécanismes (Q2–Q5, Q7, Q9, Q13, Q15, Q20–Q21, Q23) demandent de la méthode mais suivent tous le même formalisme (protonation/déprotonation, attaque nucléophile, élimination).

**Problème 1 — L'acétaldéhyde (Q1–Q25), chimie organique.** Partie I : procédés et équilibres autour de l'acétaldéhyde (Hoechst-Wacker, tautomérie, hydrolyse d'ester vinylique, hydratation). Partie II : paraldéhyde et stéréochimie. Partie III : pentaérythritol — aldolisation, Cannizzaro croisée, dérivés (PETA, PETN, loprodiol). Partie IV : crotonaldéhyde — stéréochimie E/Z, RMN ¹H et IR, crotonisation (acide E1 / basique E1cb), contrôle de charges vs contrôle orbitalaire, addition de Michael.

**Problème 2 — Autour du phosphore (Q26–Q50).** Partie I : structure électronique, Lewis de $\mathrm{PO_4^{3-}}$, maille cubique centrée du phosphore blanc, thermochimie des variétés allotropiques, énergie de sublimation. Partie II : procédé thermique de $\mathrm{H_3PO_4}$ — équilibre (van't Hoff, quotient réactionnel) et bilan de matière en RPAC. Partie III : dosage spectrophotométrique des phosphates (bleu de molybdène) — Beer-Lambert, diagrammes de prédominance. Partie IV : cinétique enzymatique de Michaelis-Menten, inhibition, biocapteur ampérométrique (courbes i–E).

**Gestion du temps** : 4 h pour 50 questions, soit moins de 5 minutes par question en moyenne. Commencer par les questions de cours sûres (Q1, Q8, Q16–Q19, Q26–Q30, Q32, Q37–Q38, Q42–Q44, Q46, Q49–Q50), garder les mécanismes longs (Q5, Q15, Q20–Q21) pour après. **Questions à ne pas manquer** : Q2 (calcul de $\Delta_rH^\circ$ par les énergies de liaison), Q17–Q18 (E/Z et RMN, ³J trans), Q29–Q30 (allotropie), Q35 (bilan RPAC), Q39 (constante d'équilibre redox), Q43–Q44 (Michaelis-Menten).

**Notions mobilisées** : mécanismes réactionnels en chimie organique (flèches courbes, intermédiaires réactionnels), stéréochimie, spectroscopies RMN/IR, thermochimie (enthalpie, entropie, Gibbs, van't Hoff), cinétique chimique et génie chimique (RPAC), équilibres acido-basiques, oxydoréduction et spectrophotométrie, cinétique enzymatique, électrochimie des capteurs.

**Limite de la source** : extraction texte sans OCR ; les figures et schémas (figures 1 à 10, schémas 1 à 13) sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte ou des données numériques est indiquée ; les lectures graphiques (figures 7, 9, 10) sont résolues par la méthode de lecture, la limite étant signalée dans la revue.

## Problème 1 — L'acétaldéhyde

## Partie I — L'acétaldéhyde

Cette partie enchaîne le procédé industriel de synthèse de l'acétaldéhyde (Q1), la tautomérie céto-énolique et son calcul thermochimique (Q2), l'hydrolyse d'un ester vinylique (Q3) et l'hydratation acide des aldéhydes (Q4). **Rappel de cours** : dans un mécanisme, on représente les déplacements d'électrons par des flèches courbes allant d'un doublet (nucléophile) vers un site électrophile ; en milieu acide, l'espèce active est $\mathrm{H_3O^+}$ (régénérée, donc catalytique) ; l'énol formé par déprotonation en α d'un carbonyle se réarrange en aldéhyde (équilibre fortement déplacé vers la forme céto). Pour un calcul de $\Delta_rH^\circ$ par les énergies de dissociation de liaison : $\Delta_rH^\circ = \sum D(\text{liaisons rompues}) - \sum D(\text{liaisons formées})$.

### Q1
> [!INDICATION]
> Nommer l'aldéhyde à deux carbones en nomenclature officielle (préfixe éth- + -al).

> [!INDICATION]
> Dans le cycle de Wacker, le catalyseur est un métal de transition au degré +II qui repasse à 0 lors d'une étape ; lequel ?

> [!INDICATION]
> L'élimination réductrice est l'étape où le produit organique quitte le métal en le réduisant ; le cuivre(II) sert à réoxyder ce métal — écrire les deux demi-réactions de régénération.

#### Solution
L'acétaldéhyde est l'**éthanal**, $\mathrm{CH_3CHO}$.

L'espèce catalytique est l'ion **Pd²⁺** (engagé sous forme $\mathrm{PdCl_4^{2-}}$). Le cycle : $\mathrm{PdCl_4^{2-} + C_2H_4 + H_2O \rightarrow CH_3CHO + Pd(0) + 2HCl + 2Cl^-}$.

L'**étape d'élimination réductrice** est la libération de $\mathrm{CH_3CHO}$ à partir de l'intermédiaire alkyl-Pd(II) : Pd(II) → Pd(0).

Le **CuCl₂** réoxyde $\mathrm{Pd(0)}$ en $\mathrm{PdCl_2}$ (régénération du catalyseur) :

$$\mathrm{Pd + 2\,CuCl_2 \rightarrow PdCl_2 + 2\,CuCl}$$

le $\mathrm{CuCl}$ étant réoxydé par $\mathrm{O_2}$. Bilan :

$$\boxed{\mathrm{C_2H_4 + \tfrac{1}{2}\,O_2 \rightarrow CH_3CHO}}$$

> [!METHODE]
> Pour un procédé catalytique en cycle, identifier (i) l'espèce catalytique, (ii) l'étape où le produit quitte le catalyseur, (iii) les co-réactifs qui régénèrent le catalyseur, puis écrire le bilan global.

### Q2
> [!INDICATION]
> Faire le bilan des liaisons rompues et formées lors de la tautomérisation céto → énol (une liaison C=O et une C–H rompues ; quelles liaisons formées ?).

> [!INDICATION]
> Mécanisme acide : protoner d'abord l'oxygène du carbonyle, puis arracher le proton en α — par quelle espèce ?

#### Solution
Équilibre : $\mathrm{CH_3CHO \rightleftharpoons CH_2{=}CHOH}$.

$$\Delta_r H^\circ = D(\mathrm{C=O}) + D(\mathrm{C-C}) + D(\mathrm{C-H}) - D(\mathrm{C=C}) - D(\mathrm{C-O}) - D(\mathrm{O-H})$$

$$\boxed{\Delta_r H^\circ = (735 + 360 + 395) - (630 + 460 + 355) = +45\ \mathrm{kJ\cdot mol^{-1}}}$$

Réaction endothermique, cohérente avec $K^\circ = 3{,}9\cdot10^{-8} \ll 1$.

Mécanisme (HCl catalytique) :

1. $$\mathrm{CH_3CHO + H_3O^+ \rightleftharpoons CH_3CH{=}OH^+ + H_2O}$$
2. $$\mathrm{CH_3CH{=}OH^+ + H_2O \rightleftharpoons CH_2{=}CHOH + H_3O^+}$$

Le proton est régénéré : catalyse acide.

> [!PIEGE]
> Ne pas oublier que trois liaisons sont rompues (C=O, C–C, une C–H du méthyle) et trois formées (C=C, C–O, O–H) ; la liaison C–H aldéhydique est conservée.

### Q3
> [!INDICATION]
> L'ester vinylique 1 provenant du PET est l'acétate de vinyle ; en milieu acide, l'hydrolyse d'un ester passe par un intermédiaire tétraédrique.

> [!INDICATION]
> Quelles étapes : protonation du carbonyle, addition d'eau, protonation de l'oxygène de l'alcool, départ de l'alcool — lequel se tautomérise ensuite en aldéhyde ?

#### Solution
Mécanisme (pH 5,5, $\mathrm{H_3O^+}$ catalytique) :

1. $$\mathrm{CH_3COOCH{=}CH_2 + H_3O^+ \rightleftharpoons CH_3C(OH^+)OCH{=}CH_2 + H_2O}$$
2. $$\mathrm{CH_3C(OH^+)OCH{=}CH_2 + H_2O \rightleftharpoons CH_3C(OH)_2OCH{=}CH_2 + H_3O^+}$$
3. $$\mathrm{CH_3C(OH)_2OCH{=}CH_2 + H_3O^+ \rightleftharpoons CH_3COOH + CH_2{=}CHOH_2^+ + H_2O}$$
4. $$\mathrm{CH_2{=}CHOH_2^+ + H_2O \rightleftharpoons CH_2{=}CHOH + H_3O^+}$$
5. $$\boxed{\mathrm{CH_2{=}CHOH \rightarrow CH_3CHO}}$$

L'autre composé formé est l'**acide téréphtalique** $\mathrm{HOOC-C_6H_4-COOH}$ : l'ester 1 du schéma 2 est $\mathrm{ArCOOCH{=}CH_2}$ avec Ar = 4-carboxyphényle, il faut donc lire Ar à la place de $\mathrm{CH_3}$ dans le mécanisme ci-dessus (étape 3 : départ de l'énol $\mathrm{CH_2{=}CHOH}$, puis déprotonation de $\mathrm{ArC(OH)_2^+}$).

> [!METHODE]
> Hydrolyse acide d'un ester : protonation du carbonyle → addition nucléophile de l'eau → transferts de protons → protonation de l'oxygène partant → libération de l'alcool. L'alcool vinylique libéré se tautomérise en aldéhyde.

### Q4
> [!INDICATION]
> Hydratation acide d'un aldéhyde : même schéma que Q3 (protonation du C=O, attaque de l'eau, déprotonation) — le produit est un diol géminé.

> [!INDICATION]
> Pour comparer les constantes de vitesse d'hydratation du formaldéhyde et de l'acétaldéhyde : quel effet électronique et quel effet stérique du groupe méthyle ?

#### Solution
Mécanisme :

1. $$\mathrm{CH_3CHO + H_3O^+ \rightleftharpoons CH_3CH{=}OH^+ + H_2O}$$
2. $$\mathrm{CH_3CH{=}OH^+ + H_2O \rightleftharpoons CH_3CH(OH)-OH_2^+}$$
3. $$\mathrm{CH_3CH(OH)-OH_2^+ + H_2O \rightleftharpoons CH_3CH(OH)_2 + H_3O^+}$$

$$\boxed{\mathrm{CH_3CHO + H_2O \rightleftharpoons CH_3CH(OH)_2}\ \text{(éthane-1,1-diol)}}$$

**$k_2 > k_1$** (formaldéhyde plus rapide que acétaldéhyde) : le groupe méthyle est **donneur d'électrons (+I)**, il diminue l'électrophilie du carbone carbonyle, et il **encombre** stériquement l'approche de l'eau. Le formaldéhyde, non substitué, est plus réactif.

## Partie II — Le paraldéhyde

Cette partie (Q5–Q6) porte sur la **trimérisation acide** de l'acétaldéhyde en paraldéhyde (cycle trioxane) et sur la stéréochimie de ce cycle. **Rappel de cours** : en milieu acide, un aldéhyde protoné devient un oxocarbocation électrophile, attaqué par l'oxygène d'un autre aldéhyde (hémiacétal), lequel peut se réioniser et poursuivre la chaîne ; la cyclisation sur trois unités donne un cycle à six chaînons. Pour la stéréochimie d'un cycle substitué en positions alternées (1,3,5), compter les configurations possibles en tenant compte des symétries du cycle.

### Q5
> [!INDICATION]
> Le paraldéhyde est un trimère cyclique de l'acétaldéhyde : combien de molécules d'acétaldéhyde dans un cycle à six chaînons ne contenant que des atomes C et O alternés ?

> [!INDICATION]
> Mécanisme : protonation d'un aldéhyde, attaque d'un deuxième (hémiacétal), protonation/déshydratation (oxocarbocation), attaque d'un troisième, puis cyclisation — à quelles étapes intervient l'acide ?

#### Solution
Le paraldéhyde est le **2,4,6-triméthyl-1,3,5-trioxane** : **trois molécules d'acétaldéhyde** par molécule de paraldéhyde.

Mécanisme (H₂SO₄ catalytique) :

1. $$\mathrm{CH_3CHO + H^+ \rightleftharpoons CH_3CH{=}OH^+}$$
2. $$\mathrm{CH_3CH{=}OH^+ + CH_3CHO \rightleftharpoons CH_3CH(OH)-O^+{=}CHCH_3}$$ (intermédiaire **2** du schéma 4)
3. $$\mathrm{CH_3CH(OH)-O^+{=}CHCH_3 + CH_3CHO \rightleftharpoons CH_3CH(OH)-O-CH(CH_3)-O^+{=}CHCH_3}$$
4. Cyclisation intramoléculaire (l'OH terminal attaque le carbone oxocarbenium) et déprotonation → cycle trioxane.

### Q6
> [!INDICATION]
> Les trois carbones portant CH₃ sont des stéréoisomères ; enumerate les configurations (R/S) possibles et éliminer celles identiques par symétrie du cycle.

> [!INDICATION]
> Une configuration et son image dans un miroir peuvent être superposables si la molécule a un plan de symétrie : c'est le composé méso.

#### Solution
**Deux stéréoisomères de configuration** :
- **cis,cis** : les trois CH₃ du même côté du cycle ;
- **cis,trans** : deux CH₃ d'un côté, le troisième de l'autre.

Chacun possède un plan de symétrie (passant par un carbone et l'oxygène opposé) : ils sont **achiraux**. Relation : **diastéréoisomérie**.

> [!PIEGE]
> Ne pas compter 2³ = 8 stéréoisomères : les trois carbones sont équivalents, il ne reste que deux dispositions, toutes deux achirales (pas d'énantiomères).

## Partie III — Le pentaérythritol et ses dérivés

Cette partie (Q7–Q15) enchaîne la synthèse du pentaérythritol (aldolisation croisée avec le formaldéhyde, puis Cannizzaro croisée) et trois dérivés industriels (PETA, PETN, loprodiol). **Rappel de cours** : en milieu basique, un aldéhyde énolisable est déprotoné en α (pKa ≈ 13,6 pour $\mathrm{CH_3CHO}$, de l'ordre de 14 pour $\mathrm{H_2O}$) ; l'énolate attaque un aldéhyde (aldolisation) ; la Cannizzaro fait réagir deux aldéhydes sans H en α (ou en présence d'une base forte) : l'un est oxydé en carboxylate, l'autre réduit en alcool, via un **transfert d'hydrure** de l'adduit tétraédrique $\mathrm{RCH(OH)O^-}$ vers un second aldéhyde.

### Q7
> [!INDICATION]
> HO⁻ arrache un proton en α de l'acétaldéhyde (pKa 13,6 < 14) : écrire l'énolate et ses deux formes de résonance ; laquelle porte la charge sur l'atome le plus électronégatif ?

> [!INDICATION]
> L'énolate attaque ensuite le formaldéhyde (plus électrophile que l'acétaldéhyde) : nommer cette réaction et le produit (intermédiaire 3).

#### Solution
Formes de résonance de l'énolate :

$$\mathrm{^-CH_2-CH{=}O \ \leftrightarrow\ CH_2{=}CH-O^-}$$

La forme la plus contributive est la forme **oxygénée** $\mathrm{CH_2{=}CH-O^-}$ (charge sur O, plus électronégatif).

Mécanisme :

1. $$\mathrm{CH_3CHO + HO^- \rightleftharpoons CH_2CHO^- + H_2O}$$
2. $$\mathrm{CH_2CHO^- + HCHO \rightleftharpoons HOCH_2CH_2CHO + HO^-}$$

Intermédiaire 3 = **3-hydroxypropanal** $\mathrm{HOCH_2CH_2CHO}$ ; réaction = **aldolisation** (addition aldolique croisée).

### Q8
> [!INDICATION]
> Deux molécules de benzaldéhyde + HO⁻ : l'une est oxydée en carboxylate, l'autre réduite en alcool — écrire l'équation.

#### Solution
$$\boxed{\mathrm{2\,PhCHO + HO^- \rightarrow PhCH_2OH + PhCOO^-}}$$

(acide benzoïque après acidification). **Dismutation** : le même réactif est à la fois oxydé (carbone +I → +III, ion benzoate) et réduit (+I → −I, alcool benzylé).

### Q9
> [!INDICATION]
> Deuxième étape du mécanisme : transfert d'hydrure H⁻ de l'adduit tétraédrique PhCH(OH)O⁻ vers le C=O d'un second PhCHO — quelles flèches courbes (liaison C–H du donneur, liaison π du C=O de l'accepteur) ?

> [!INDICATION]
> Troisième étape : PhCOOH + PhCH₂O⁻ → PhCOO⁻ + PhCH₂OH. Utiliser les pKa donnés (4,2 et 15,4) pour calculer la constante d'équilibre.

#### Solution
Étape 2 : la liaison $\sigma(\mathrm{C-H})$ de $\mathrm{PhCH(OH)O^-}$ attaque le carbone du carbonyle de $\mathrm{PhCHO}$, les électrons $\pi$ du C=O se déplacent sur O :

$$\mathrm{PhCH(OH)O^- + PhCHO \rightarrow PhCOOH + PhCH_2O^-}$$

Étape 3 : $\mathrm{PhCOOH + PhCH_2O^- \rightarrow PhCOO^- + PhCH_2OH}$, avec $K^\circ = 10^{pK_a(\mathrm{PhCH_2OH}) - pK_a(\mathrm{PhCOOH})} = 10^{15{,}4-4{,}2} = 10^{11{,}2} \gg 1$ : étape **quantitative**.

> [!METHODE]
> Pour la quantitative d'une réaction acido-basique : $K = 10^{pK_a(\text{acide produit}) - pK_a(\text{acide réactif})}$ ; la réaction est quasi totale si $K \gg 1$ (écart de pKa ≥ 2).

### Q10
> [!INDICATION]
> Dans la Cannizzaro croisée, quel aldéhyde est oxydé en carboxylate — celui qui est le meilleur donneur d'hydrure ; lequel, entre le pentaérythrose et HCHO ?

#### Solution
Le formaldéhyde (sans H en α, très bon donneur d'hydrure) est **oxydé** ; le pentaérythrose est réduit en pentaérythritol. Le composé 5 est l'**ion méthanoate** :

$$\boxed{\mathrm{HCOO^-}\ \text{(HCOOH après acidification)}}$$

### Q11
> [!INDICATION]
> Le méthanol ne peut venir que de la réduction d'une molécule de formaldéhyde — par quelle réaction entre deux molécules de HCHO (formaldéhyde en excès) ?

#### Solution
Le formaldéhyde étant en excès, il subit aussi la Cannizzaro avec lui-même :

$$\mathrm{2\,HCHO + HO^- \rightarrow CH_3OH + HCOO^-}$$

d'où la formation observée de **méthanol**.

### Q12
> [!INDICATION]
> Pour estérifier les 4 OH du pentaérythritol par l'acide acrylique avec un bon rendement : dérivé d'acide (chlorure d'acide) + base organique (pyridine) en solvant anhydre.

#### Solution
**Réactif 6** : chlorure d'acryloyle $\mathrm{CH_2{=}CHCOCl}$ (ou acide acrylique + APTS). **Conditions** : pyridine, $\mathrm{CH_2Cl_2}$ anhydre, température ambiante :

$$\boxed{\mathrm{C(CH_2OH)_4 + 4\,CH_2{=}CHCOCl \rightarrow C(CH_2OCOCH{=}CH_2)_4 + 4\,HCl}}$$

> [!PIEGE]
> Ne pas proposer une simple estérification acide (rendement médiocre) : avec un chlorure d'acide + pyridine, les 4 OH réagissent complètement.

### Q13
> [!INDICATION]
> Lewis de HNO₃ : compter les électrons de valence et répartir les liaisons (N central, un OH, un O doublement lié, un O⁻).

> [!INDICATION]
> En milieu nitrique pur, l'électrophile est NO₂⁺, formé par déshydratation de HNO₃ protoné ; écrire l'attaque de l'alcool puis la déprotonation.

#### Solution
Lewis : $\mathrm{H-O-N(=O)-O^-}$ avec N porteur de la charge formelle +.

Mécanisme :

1. $$\mathrm{2\,HNO_3 \rightleftharpoons NO_2^+ + NO_3^- + H_2O}$$
2. $$\mathrm{ROH + NO_2^+ \rightarrow R-O(H^+)-NO_2}$$
3. $$\boxed{\mathrm{R-O(H^+)-NO_2 + NO_3^- \rightarrow R-O-NO_2 + HNO_3}}$$

Composé 8 = ester nitrique du pentaérythritol (groupes $\mathrm{-O-NO_2}$ ; tétraester si les 4 OH réagissent).

### Q14
> [!INDICATION]
> Pour transformer deux des quatre OH du pentaérythritol en un cycle : quel réactif classique des diols forme un carbonate cyclique (phosgène ou carbonate de diméthyle, en présence de base) ?

#### Solution
**Réactif 9** : propanone (acétone), un équivalent, catalyseur acide (APTS), élimination de l'eau (Dean-Stark). **Groupe fonctionnel créé : acétal** (cyclique), qui protège deux OH.

### Q15
> [!INDICATION]
> 10 possède deux OH libres : 2 TsCl les convertissent en tosylates (bons groupes partants) → intermédiaire [11]. Pourquoi utile : permettre une cyclisation intramoléculaire SN2.

> [!INDICATION]
> [11] → 12 : l'oxygène du carbonate attaque un carbone tosylé (fermeture du cycle oxétane), Cl⁻ attaque l'autre carbone tosylé → 12 dichloré. 12 → loprodiol : hydrolyse acide du cycle oxétane.

#### Solution
[11] = dérivé **bis-tosylé** de l'acétal 10 ; son utilité est de transformer les OH en **très bons groupes partants** ($\mathrm{TsO^-}$). Mécanisme [11] → 12 : deux SN2 successives, $\mathrm{Cl^-}$ (du chlorure de pyridinium) attaque chaque carbone portant OTs, départ de $\mathrm{TsO^-}$ → dérivé dichloré **12**. Conditions 12 → loprodiol : **hydrolyse acide de l'acétal** (eau en excès, $\mathrm{H_3O^+}$ catalytique, chauffage modéré), qui libère le diol et la propanone.

> [!METHODE]
> Rôle classique du chlorure de tosyle : transformer un OH médiocre groupe partant en OTs, excellent groupe partant, pour une SN2 (ici intramoléculaire, donc rapide et favorisée).

## Partie IV — Le crotonaldéhyde

Cette partie (Q16–Q25) combine stéréochimie (E/Z, Q16–Q17), spectroscopies (RMN ¹H Q18, IR Q19), mécanismes de crotonisation acide (Q20) et basique (Q21), réactivité de l'énal conjugué sous contrôle de charges (Q22) puis sous contrôle orbitalaire (Q23), et deux synthèses (Q24–Q25). **Rappel de cours** : descripteur E/Z par les priorités CIP ; en RMN, $^3J_{trans} = 12$–18 Hz et $^3J_{cis} = 5$–12 Hz pour les H éthyléniques, $^4J_{allylique} = 1$–3 Hz ; bandes IR caractéristiques (O=C–H aldéhyde ~2 700–2 830 cm⁻¹ en deux bandes, C=O conjugué ~1 660–1 705, C=C conjugué ~1 620–1 650) ; contrôle de charges → attaque du site le plus chargé (carbone carbonyle, dur) ; contrôle orbitalaire → interaction HOMO(nucléophile)–LUMO(énal) avec le plus grand coefficient LUMO sur le carbone β (addition 1,4 de Michael).

### Q16
> [!INDICATION]
> Le 3-hydroxybutanal a un seul carbone asymétrique (le C3) : combien de stéréoisomères de configuration, et quelle relation ?

> [!INDICATION]
> Pour le (3R) en projection de Fischer (CHO en haut, CH₃ en bas) : placer OH à droite ou à gauche (règle des priorités : OH > CH₂CHO > CH₃ > H, et en Fischer les groupes horizontaux viennent vers le lecteur).

#### Solution
Un seul centre stéréogène (C3) → **2 stéréoisomères de configuration**, ($3R$) et ($3S$), **énantiomères**.

Fischer du **(3R)-3-hydroxybutanal** (OH à droite) :

```text
       CHO
        |
       CH2
        |
  H — C — OH      (3R)
        |
       CH3
```

### Q17
> [!INDICATION]
> Priorités CIP sur chaque carbone de la C=C (CH₃ vs H ; CHO vs H) : quelle disposition (mêmes côtés / côtés opposés) donne E ?

> [!INDICATION]
> Sous contrôle thermodynamique, l'isomère majoritaire est le plus stable : comparer l'encombrement stérique de E et Z (la conjugaison C=C–C=O est la même pour les deux).

#### Solution
Isomère majoritaire : descripteur **E** ($\mathrm{CH_3}$ et $\mathrm{CHO}$ en anti). Justification : même conjugaison pour E et Z, mais E minimise la répulsion stérique entre $\mathrm{CH_3}$ et $\mathrm{CHO}$.

$$\boxed{E}$$

### Q18
> [!INDICATION]
> Attribuer d'abord le signal à 9,40 ppm (1H, doublet) : H aldéhydique, couplé à un seul H avec J = 7,6 Hz.

> [!INDICATION]
> Les deux H éthyléniques se reconnaissent à leur grand couplage mutuel (15,4 Hz) ; utiliser la table : 15,4 Hz = trans (12–18 Hz) → E.

#### Solution
Notation : $\mathrm{H_a}$ (CHO), $\mathrm{H_b}$ (Cα), $\mathrm{H_c}$ (Cβ).

- 9,40 ppm (d, 7,6 Hz) → $\mathrm{H_a}$ ;
- 6,85 ppm (qd, 15,4 ; 6,7 Hz) → $\mathrm{H_c}$ (couplé à $\mathrm{H_b}$ et aux trois H du méthyle) ;
- 5,99 ppm (qdd, 15,4 ; 7,6 ; ⁴J = 1,5 Hz) → $\mathrm{H_b}$ (couplé à $\mathrm{H_c}$, à $\mathrm{H_a}$ et, en ⁴J, au méthyle) ;
- 1,93 ppm (dd, 6,7 ; 1,5 Hz) → $\mathrm{H_d}$ ($\mathrm{CH_3}$).

$^3J(\mathrm{H_b,H_c}) = 15{,}4$ Hz ∈ [12 ; 18] Hz = plage **trans** → confirme **E**.

> [!METHODE]
> En RMN ¹H d'un alcène conjugué : le H aldéhydique (~9–10 ppm, doublet) ancre l'attribution ; le couplage vicinal entre les deux H éthyléniques décide de la configuration : 15,4 Hz appartient à la plage trans (12–18 Hz), donc isomère E.

### Q19
> [!INDICATION]
> Faire correspondre chaque nombre d'onde aux plages données en données (O=C–H aldéhyde, C=O conjugué, C=C conjugué).

#### Solution
- 2 808 et 2 727 cm⁻¹ : $\sigma(\mathrm{O=C-H})$ aldéhydique (deux bandes, 2 695–2 830 cm⁻¹) ;
- 1 699 cm⁻¹ (forte) : $\sigma(\mathrm{C=O})$ aldéhyde conjugué (1 660–1 705 cm⁻¹) ;
- 1 629 cm⁻¹ : $\sigma(\mathrm{C=C})$ alcène conjugué (1 620–1 650 cm⁻¹).

### Q20
> [!INDICATION]
> Crotonisation acide du β-hydroxyaldéhyde : protoner le carbonyle et former l'énol, puis protoner l'OH en β et le faire partir (carbocation allylique stabilisé), déprotoner en α.

> [!INDICATION]
> La force motrice est la formation de la double liaison conjuguée avec le carbonyle.

#### Solution
Mécanisme (CH₃COOH catalytique) :

1. $$\mathrm{CH_3-CH(OH)-CH_2-CHO + H^+ \rightleftharpoons CH_3-CH(OH)-CH{=}CH-OH + H^+}$$
2. $$\mathrm{CH_3-CH(OH)-CH{=}CH-OH + H^+ \rightleftharpoons CH_3-CH^+-CH{=}CH-OH + H_2O}$$
3. $$\boxed{\mathrm{CH_3-CH^+-CH{=}CH-OH + CH_3COO^- \rightarrow CH_3-CH{=}CH-CHO + CH_3COOH}}$$

**Force motrice** : conjugaison $\mathrm{C=C-C=O}$ (énal conjugué stabilisé par mésomérie).

### Q21
> [!INDICATION]
> En milieu basique, la crotonisation est une E1cb : HO⁻ arrache d'abord le H en α (énolate stabilisé), puis l'énolate expulse HO⁻ en β.

#### Solution
1. $$\mathrm{CH_3-CH(OH)-CH_2-CHO + HO^- \rightleftharpoons CH_3-CH(OH)-CH^-{-}CHO + H_2O}$$
2. $$\boxed{\mathrm{CH_3-CH(OH)-CH^-{-}CHO \rightarrow CH_3-CH{=}CH-CHO + HO^-}}$$

$\mathrm{HO^-}$ est régénéré (catalytique). L'expulsion de $\mathrm{OH^-}$ (mauvais groupe partant) est possible car l'intermédiaire énolate est stabilisé par conjugaison avec le carbonyle.

> [!PIEGE]
> Ne pas écrire un mécanisme E2 concerté avec attaque de HO⁻ sur le H en β : c'est l'énolate (H arraché en α) qui expulse l'OH.

### Q22
> [!INDICATION]
> Dans un énal conjugué, deux sites électrophiles : le carbone du C=O et le carbone β (par effet mésomère). Sous contrôle de charges, le nucléophile dur attaque le site le plus chargé.

#### Solution
Sites électrophiles de l'acroléine : **carbone du carbonyle** (addition 1,2) et **carbone β** (addition 1,4). Sous **contrôle de charges**, $\mathrm{MeO^-}$ attaque le carbone carbonyle (charge positive la plus forte, site dur) → après hydrolyse, hémiacétal méthylique :

$$\boxed{\mathrm{CH_3-CH{=}CH-CH(OH)OCH_3}\ \text{(1-méthoxybut-2-èn-1-ol)}}$$

### Q23
> [!INDICATION]
> OF de l'acroléine : HOMO = π, LUMO = π* ; OF de MeO⁻ : doublet non liant de O (HOMO). L'interaction dominante est HOMO(MeO⁻)–LUMO(énal) ; où est le plus grand coefficient de la LUMO ?

> [!INDICATION]
> Attaque en 1,4 sur le carbone β → énolate → protonation par MeOH → 3-méthoxybutanal. Nommer la réaction (addition de Michael).

#### Solution
Contrôle **frontalier (orbitalaire)** : attaque de $\mathrm{CH_3O^-}$ sur le **carbone β** de la LUMO de l'énal :

$$\mathrm{CH_3-CH{=}CH-CHO + CH_3O^- \rightarrow CH_3-CH(OCH_3)-CH^-{-}CHO}$$

$$\boxed{\mathrm{CH_3-CH(OCH_3)-CH^-{-}CHO + CH_3OH \rightarrow CH_3-CH(OCH_3)-CH_2-CHO + CH_3O^-}}$$

Produit : **3-méthoxybutanal** ; réaction : **addition de Michael** (addition 1,4 conjuguée).

> [!METHODE]
> Règle pratique : nucléophile dur + contrôle de charges → attaque du carbonyle (1,2) ; contrôle orbitalaire avec un énal → attaque du carbone β (1,4, Michael), car c'est le plus gros coefficient de la LUMO.

### Q24
> [!INDICATION]
> Réduire sélectivement un aldéhyde en alcool primaire sans toucher l'éther : hydrure doux (NaBH₄) dans l'alcool, ou H₂/catalyseur.

#### Solution
$$\boxed{\mathrm{CH_3-CH(OCH_3)-CH_2-CHO \xrightarrow{NaBH_4,\ EtOH\ puis\ H_3O^+} CH_3-CH(OCH_3)-CH_2-CH_2OH}}$$

(3-méthoxybutan-1-ol). Alternative : $\mathrm{LiAlH_4}$ puis hydrolyse, ou $\mathrm{H_2/Ni}$.

### Q25
> [!INDICATION]
> Pour allonger la chaîne d'un carbone à partir d'un aldéhyde : réactif de Grignard CH₃MgBr (éther anhydre, puis hydrolyse acide) → alcool secondaire allylique 14 ; puis oxydation ménagée (MnO₂) en cétone.

#### Solution
Intermédiaire **14 = pent-3-èn-2-ol** $\mathrm{CH_3-CH{=}CH-CH(OH)-CH_3}$ ; **réactif 13 = CH₃MgBr** (éther anhydre, puis $\mathrm{NH_4Cl}$ sat.) :

$$\mathrm{CH_3-CH{=}CH-CHO + CH_3MgBr \rightarrow CH_3-CH{=}CH-CH(OMgBr)-CH_3 \xrightarrow{H_3O^+} CH_3-CH{=}CH-CH(OH)-CH_3}$$

Oxydation de 14 (MnO₂ ou Cr(VI)) → **pent-3-èn-2-one** $\mathrm{CH_3-CH{=}CH-CO-CH_3}$.

## Problème 2 — Autour du phosphore

## Partie I — Propriétés du phosphore élémentaire

Cette partie (Q26–Q31) mobilise la structure électronique (règles de construction), la structure de Lewis et la VSEPR, la cristallographie (maille cubique centrée) et la thermochimie des changements d'état allotropique. **Rappel de cours** : $\Delta_r H^\circ = \sum \Delta_f H^\circ(\text{produits}) - \sum \Delta_f H^\circ(\text{réactifs})$ avec $\Delta_f H^\circ(\text{élément, état standard}) = 0$ ; $\Delta_r G^\circ = \Delta_r H^\circ - T\Delta_r S^\circ$ ; compacité d'un réseau cubique centré (2 atomes par maille, contact suivant la grande diagonale $a\sqrt{3} = 4r$).

### Q26
> [!INDICATION]
> Citer les trois règles (Pauli, Klechkowski, Hund) et appliquer au phosphore (Z = 15) ; les électrons de valence sont ceux de la couche n = 3.

#### Solution
Règles : **Pauli** (2 e⁻ max par OA, spins antiparallèles), **Klechkowski** (remplissage par $n+\ell$ croissant, puis $n$ croissant), **Hund** (spins parallèles dans les OA dégénérées).

$$\boxed{\mathrm{1s^2\,2s^2\,2p^6\,3s^2\,3p^3}}$$

Valence : $\mathrm{3s^2 3p^3}$ → **5 électrons de valence**.

### Q27
> [!INDICATION]
> Lewis de PO₄³⁻ : phosphore central, 4 oxygènes, 32 électrons de valence au total ; répartir pour faire apparaître la charge −3 (une forme de résonance suffit). Géométrie VSEPR : compter les doublets autour de P.

#### Solution
Forme de Lewis : une liaison $\mathrm{P{=}O}$ et trois liaisons $\mathrm{P-O^-}$ (formes de résonance équivalentes), charge totale −3. VSEPR AX₄ (4 doublets liants, 0 non liant) → géométrie **tétraédrique**.

### Q28
> [!INDICATION]
> Maille cubique centrée : combien de motifs par maille ? Les sphères se touchent suivant quelle diagonale ?

> [!INDICATION]
> Compacité = volume des sphères / volume de la maille ; avec r = a√3/4, calculer C = 2×(4/3)πr³/a³.

#### Solution
2 motifs $\mathrm{P_4}$ par maille ; tangence suivant la grande diagonale : $4r = a\sqrt{3}$.

$$C = \frac{2\times\frac{4}{3}\pi r^3}{a^3} = \frac{8\pi}{3}\left(\frac{\sqrt{3}}{4}\right)^3$$

$$\boxed{C = \frac{\pi\sqrt{3}}{8} \approx 0{,}68}$$

### Q29
> [!INDICATION]
> blanc → rouge : appliquer ΔrH° = ΔfH°(rouge) − ΔfH°(blanc) (blanc = état standard, ΔfH° = 0) et ΔrS° = S°(rouge) − S°(blanc).

#### Solution
Réaction : $\mathrm{P_4(blanc, s) = 4\,P(rouge, s)}$.

$$\boxed{\Delta_r H^\circ = 4\times(-17) = -68\ \mathrm{kJ\cdot mol^{-1}}}\qquad \boxed{\Delta_r S^\circ = 4\times 23 - 41 = +51\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}}$$

### Q30
> [!INDICATION]
> Calculer ΔrG°(300 K) = ΔrH° − TΔrS° et conclure sur la variété stable à 300 K.

> [!INDICATION]
> Pour le commentaire : à quelle température ΔrG° s'annule-t-elle (T = ΔrH°/ΔrS°) ? Que se passe-t-il à la température du four industriel de réduction de l'apatite ?

#### Solution
$$\Delta_r G^\circ(300\ \mathrm{K}) = -68\,000 - 300\times 51 = -83\,300\ \mathrm{J\cdot mol^{-1}} < 0$$

$$\boxed{\text{le phosphore rouge est la variété stable à 300 K et } p^\circ}$$

Comme $\Delta_rH^\circ < 0$ et $\Delta_rS^\circ > 0$, $\Delta_rG^\circ < 0$ à toute température : il n'y a pas de température d'inversion et le blanc n'est jamais la variété stable. Sa formation relève d'un **contrôle cinétique** (forme métastable, conversion en rouge très lente).

> [!METHODE]
> Pour un changement d'état allotropique : calculer ΔrG°(T) = ΔrH° − TΔrS° ; la variété stable est celle de ΔfG° minimale, et la température d'inversion vaut ΔrH°/ΔrS°.

### Q31
> [!INDICATION]
> Énergie totale = chauffage du solide de 300 K à T_sub (n c_p ΔT) + sublimation (n Δ_subH°).

#### Solution
$$E = n\left[c_{p,s}(T_{sub}-300) + \Delta_{sub}H^\circ\right] = 2{,}8\cdot10^{-5}\left[880\times343 + 500\,000\right]$$

$$\boxed{E \approx 22\ \mathrm{J}}$$

## Partie II — Synthèse de l'acide phosphorique

Cette partie (Q32–Q36) étudie la combustion du phosphore blanc en RPAC : équilibre (Q32), choix industriels (Q33), bilan de matière (Q34–Q36). **Rappel de cours** : quotient réactionnel en phase gazeuse $Q_r = \prod (p_i/p^\circ)^{\nu_i}$ ; influence de P à T constante via $\Delta\nu_{gaz}$ ; loi de van't Hoff $\frac{d\ln K}{dT} = \frac{\Delta_rH^\circ}{RT^2}$ (K diminue quand T augmente si la réaction est exothermique) ; bilan en RPAC parfait : $vV = F_{in} - F_{out}$ ; loi d'ordre 1 : $X/(1-X) = k\tau$ avec $\tau = V/Q_v$.

### Q32
> [!INDICATION]
> Écrire la combustion de P₄(g) avec O₂ → P₄O₁₀(g) et équilibrer.

> [!INDICATION]
> À T constante, P↑ : regarder le signe de Δν_gaz dans Q_r ∝ P^Δν ; à P constante, T↑ : signe de ΔrH° et loi de van't Hoff.

#### Solution
$$\boxed{\mathrm{P_4(g) + 5\,O_2(g) = 2\,P_2O_5(g)}}$$

$\Delta\nu_{gaz} = -4 < 0$ : P↑ à T cste → $Q_r \propto P^{-4}$ diminue → $Q_r < K^\circ$ → **sens direct** (formation de $\mathrm{P_2O_5}$). T↑ à P cste : réaction **exothermique** ($\Delta_rH^\circ < 0$) → $K^\circ$ diminue (van't Hoff) → **sens indirect**.

### Q33
> [!INDICATION]
> 1 700 K sert la cinétique (k grande) ; la conversion reste quasi totale car K reste énorme. Pourquoi 2 bar seulement : coût de la compression, Δν < 0 suffit.

#### Solution
T = 1 700 K → cinétique rapide ; K, quoique diminué, reste gigantesique ($\Delta_rH^\circ$ très négatif) → conversion quasi totale. P = 2 bar : surpression modérée (coût énergétique limité, réacteur ouvert), suffisante car $\Delta\nu_{gaz} < 0$. C'est un **compromis cinétique/thermodynamique/économique**.

### Q34
> [!INDICATION]
> RPAC en régime permanent : ce qui entre moins ce qui sort est consommé par la réaction : F_in − F_out = vV, avec F_out = F_in(1−X).

#### Solution
$$\boxed{v\,V = F_{in}(\mathrm{P_4}) - F_{out}(\mathrm{P_4}) = F_{in}(\mathrm{P_4})\,X}$$

### Q35
> [!INDICATION]
> v = k[P₄] et [P₄] = F_out/Q_v,out (RPAC : concentration uniforme = celle de sortie). Substituer dans le bilan de Q34 et isoler V.

> [!INDICATION]
> V = [X/(1−X)]·(Q_v,out/k) ; avec X = 0,999, Q_v = 0,140 m³/s et k ≈ 46 s⁻¹, calculer V.

#### Solution
$$V = \frac{X}{1-X}\,\frac{Q_{v,out}}{k} = 999\times\frac{0{,}140}{50}$$

$$\boxed{V \approx 2{,}8\ \mathrm{m^3}}$$

(donnée du sujet : $k = 50\ \mathrm{s^{-1}}$.)

### Q36
> [!INDICATION]
> V′ = 6 m³ = 2V : le temps de séjour τ = V/Q_v double. Pour v = k[P₄] (ordre 1), X/(1−X) = kτ : prévoir X′ et comparer à 99,95 %.

#### Solution
$X' = \dfrac{2k\tau}{1+2k\tau} = \dfrac{1998}{1999} \approx 0{,}9995$ = **99,95 %**, conforme. Commentaire : augmenter V augmente τ et pousse la conversion vers 1 (sans la dépasser) — comportement d'un RPAC en régime permanent.

> [!METHODE]
> En RPAC avec loi d'ordre 1 : $X = \dfrac{k\tau}{1+k\tau}$, $\tau = V/Q_v$ ; la conversion croît avec le temps de séjour et tend vers 1.

## Partie III — Dosage des phosphates dans une eau de rivière

Cette partie (Q37–Q41) décrit le dosage spectrophotométrique des phosphates par la méthode au bleu de molybdène. **Rappel de cours** : verrerie de prélèvement (pipette jaugée + poire, fiole jaugée) ; diagramme de prédominance d'un polyacide (les zones s'étendent entre les pKa successifs) ; loi de Beer-Lambert $A = \varepsilon l c$ (valable en solution diluée, monochromatique, espèce unique absorbante) ; dilution : $c_{finale} = c_{échantillon} \times V_{prélèvement}/V_{fiole}$ ; constante d'équilibre d'une redox : $\log K = n\Delta E^\circ/0{,}06$ à 298 K.

### Q37
> [!INDICATION]
> Quels volumes sont prélevés (2 mL, 1 mL, 2 mL, 1 mL) : à la pipette jaugée ; et la fiole de 25 mL ?

> [!INDICATION]
> Pourquoi pas de pH-métrie : H₃PO₄ triacide (pKa 2,1 ; 7,2 ; 12,3), troisième acidité non titrable nettement dans l'eau, échantillon très dilué et tamponné par le milieu naturel.

#### Solution
Pipettes jaugées de 2 mL, 1 mL, 2 mL et 1 mL (avec poire d'aspiration), fiole jaugée de 25 mL. Pas de dosage pH-métrique : sauts de pH non nets (triacide, pKa₃ = 12,3 proche de 14) et concentration très faible (limite à 0,5 mg/L) dans une matrice naturelle complexe ; la méthode spectrophotométrique est bien plus sensible et sélective.

### Q38
> [!INDICATION]
> Tracer les zones de prédominance de H₃PO₄/H₂PO₄⁻/HPO₄²⁻/PO₄³⁻ entre les pKa 2,1 ; 7,2 ; 12,3.

> [!INDICATION]
> pH de la solution réalisée : 1 mL de H₂SO₄ 10 mol/L dilué dans 25 mL → [H⁺] ≈ 0,4 mol/L → pH ≈ 0,4. Quelle espèce prédomine ?

#### Solution
Zones : $pH < 2{,}1$ : $\mathrm{H_3PO_4}$ ; 2,1–7,2 : $\mathrm{H_2PO_4^-}$ ; 7,2–12,3 : $\mathrm{HPO_4^{2-}}$ ; $> 12{,}3$ : $\mathrm{PO_4^{3-}}$. L'acide sulfurique étant un diacide fort, $[\mathrm{H_3O^+}] \approx 2\times 0{,}4 = 0{,}8$ mol/L, soit $pH \approx 0{,}1 < 2{,}1$ : forme majoritaire **$\mathrm{H_3PO_4(aq)}$**.

### Q39
> [!INDICATION]
> C_J³⁻ → C_B⁷⁻ : 4 électrons ; l'acide ascorbique AscH₂ est oxydé en Asc (2 H⁺ + 2 e⁻ par molécule) : équilibrer (2 AscH₂ pour 4 e⁻).

> [!INDICATION]
> Quantitative : E°(C_J/C_B) = 0,50 V > E°(Asc/AscH₂) ≈ 0,4 V → log K = nΔE°/0,06 avec n = 4 → K ≫ 10⁴.

#### Solution
$$\boxed{\mathrm{[(MoO_3)_{12}(PO_4)]^{3-} + 2\,AscH_2 \rightarrow [(MoO_3)_{12}(PO_4)]^{7-} + 2\,Asc + 4\,H^+}}$$

Avec la donnée $E^\circ(\mathrm{Asc/AscH_2}) = 0{,}1$ V : $\log K^\circ = \dfrac{4\times(0{,}5-0{,}1)}{0{,}06} \approx 27$ → $K^\circ \approx 10^{27} \gg 1$ : réaction **quasi totale**.

### Q40
> [!INDICATION]
> Conditions de Beer-Lambert : dilué, homogène, monochromatique (835 nm), une seule espèce absorbante (C_J n'absorbe pas à 835 nm).

> [!INDICATION]
> A = εl[C_B] ; stœchiométrie 1:1 phosphate → C_B ; dilution 2 mL → 25 mL : [C_B] = (2/25)c_e → A ∝ c_e.

#### Solution
$$\boxed{A = \varepsilon\,l\,\frac{2}{25}\,c_e \ \propto\ c_e}$$

### Q41
> [!INDICATION]
> Lire la pente a de la courbe d'étalonnage (A = a·c) ; c_e = (25/2)(A/a) ; passer en concentration massique avec M(PO₄³⁻) = 95 g/mol et comparer à 0,5 mg/L.

> [!INDICATION]
> Incertitude : Δc/c = ΔA/A = 0,05/0,25 = 20 % (volumes négligés devant le spectrophotomètre).

#### Solution
Droite d'étalonnage de la figure 7 : $A = 0{,}7619\,c$ ($c$ en mg/L), d'où $c_e = 0{,}25/0{,}76 \approx 0{,}33\ \mathrm{mg\cdot L^{-1}}$, avec $u(c_e) = c_e\,u(A)/A = 0{,}33/(5\sqrt{3}) \approx 0{,}04\ \mathrm{mg\cdot L^{-1}}$. La teneur est inférieure à 0,5 mg/L, à environ 4 incertitudes-types de la limite : **l'eau respecte la réglementation**.

## Partie IV — Composés organophosphorés

Cette partie (Q42–Q50) applique la cinétique de Michaelis-Menten à l'acétylcholinestérase, l'inhibition enzymatique et la détection ampérométrique. **Rappel de cours** : ARQS sur le complexe enzyme-substrat ; $K_M = (k_{-1}+k_2)/k_1$, $v_{max} = k_2[E]_0$, $v_0 = v_{max}/2$ quand $[S]_0 = K_M$ ; droite de Lineweaver-Burk $\frac{1}{v_0} = \frac{K_M}{v_{max}}\frac{1}{[S]_0} + \frac{1}{v_{max}}$ ; inhibiteur compétitif (vmax inchangé, $K_M$ augmenté) vs incompétitif (les deux diminués du même facteur) ; en électrochimie, loi de Nernst $E = E^\circ + \frac{0{,}06}{n}\log Q_r$ à 298 K, et une surtension η retarde l'apparition du courant.

### Q42
> [!INDICATION]
> ARQS sur EACh : d[EACh]/dt = v₁ − v₋₁ − v₂ ≈ 0.

#### Solution
$$\boxed{v_1 = v_{-1} + v_2}$$

### Q43
> [!INDICATION]
> Conservation de l'enzyme : [E]₀ = [E] + [EACh]. Exprimer [EACh] en fonction de [E] et [ACh] via Q42, éliminer [E], faire apparaître v = k₂[EACh].

> [!INDICATION]
> Identifier K_M = (k₋₁+k₂)/k₁ et v_max = k₂[E]₀.

#### Solution
$$[E]_0 = [E] + [\mathrm{EACh}]\quad\text{et}\quad k_1[E][\mathrm{ACh}] = (k_{-1}+k_2)[\mathrm{EACh}]$$

d'où :

$$v = \frac{k_2[E]_0[\mathrm{ACh}]}{\dfrac{k_{-1}+k_2}{k_1} + [\mathrm{ACh}]}$$

$$\boxed{v = \frac{v_{max}[\mathrm{ACh}]}{K_M + [\mathrm{ACh}]}\quad K_M = \frac{k_{-1}+k_2}{k_1},\ v_{max} = k_2[E]_0}$$

### Q44
> [!INDICATION]
> En régime initial, [ACh] = [ACh]₀ ; pour quelle valeur de [ACh]₀ a-t-on v₀ = v_max/2 ?

#### Solution
$$\boxed{v_0 = \frac{v_{max}[\mathrm{ACh}]_0}{K_M + [\mathrm{ACh}]_0}}\qquad \boxed{v_0 = \frac{v_{max}}{2} \iff [\mathrm{ACh}]_0 = K_M}$$

### Q45
> [!INDICATION]
> Sur la courbe v₀ = f([ACh]₀) : v_max se lit au palier ; K_M est l'abscisse où v₀ = v_max/2 (Q44).

> [!INDICATION]
> Variante : tracer 1/v₀ en fonction de 1/[ACh]₀ (Lineweaver-Burk) : ordonnée à l'origine = 1/v_max, pente = K_M/v_max.

#### Solution
Méthode : $v_{max}$ = palier de la figure 9 ; $K_M$ = $[\mathrm{ACh}]_0$ tel que $v_0 = v_{max}/2$ ; ou droite de Lineweaver-Burk $\frac{1}{v_0} = \frac{K_M}{v_{max}}\frac{1}{[\mathrm{ACh}]_0} + \frac{1}{v_{max}}$. Lecture de la figure 9 : $v_{max} \approx 1{,}25\cdot10^{8}\ \mathrm{mol\cdot L^{-1}\cdot s^{-1}}$ (échelle de l'axe) et $K_M \approx 0{,}5\ \mathrm{mmol\cdot L^{-1}}$.

### Q46
> [!INDICATION]
> Relire les deux formules données : compétitif → v_max inchangé, K_M multiplié par (1+[I]₀/K_i) ; incompétitif → v_max et K_M divisés par (1+[I]₀/K_i).

#### Solution
- **Compétitif** : $v'_{max} = v_{max}$, $K'_M = K_M(1+[I]_0/K_i) > K_M$ ;
- **Incompétitif** : $v'_{max} = \dfrac{v_{max}}{1+[I]_0/K_i}$, $K'_M = \dfrac{K_M}{1+[I]_0/K_i}$ (toutes deux diminuées du même facteur).

### Q47
> [!INDICATION]
> La figure 10 est une droite de Lineweaver-Burk en présence d'inhibiteur : 1/v₀ = (K′_M/v′_max)(1/[ACh]₀) + 1/v′_max. Ordonnée à l'origine et pente donnent v′_max et K′_M.

#### Solution
$$\boxed{v'_{max} = \frac{1}{\text{ordonnée à l'origine}}}\qquad \boxed{K'_M = \text{pente}\times v'_{max}}$$

Équation portée sur la figure 10 : $v'_{max} = 1{,}41\cdot10^{8}\ \mathrm{mol\cdot L^{-1}\cdot s^{-1}}$ et $K'_M = 14{,}1\ \mathrm{mmol\cdot L^{-1}}$.

### Q48
> [!INDICATION]
> Comparer v′_max et K′_M (Q47) à v_max et K_M (Q45) : v′_max = v_max et K′_M > K_M → compétitif ; les deux diminués → incompétitif.

> [!INDICATION]
> Justification chimique : les organophosphorés se fixent sur le site actif de l'enzyme (sérine catalytique), en compétition avec le substrat.

#### Solution
$v'_{max} \approx v_{max}$ (à la précision de lecture) et $K'_M = 14{,}1 \gg K_M \approx 0{,}5\ \mathrm{mmol\cdot L^{-1}}$ :

$$\boxed{\text{chlorpyriphos = inhibiteur compétitif}}$$

cohérent avec une fixation sur le site actif, en compétition avec l'acétylcholine.

### Q49
> [!INDICATION]
> Nernst pour O₂/H₂O₂ à pH 7, p(O₂) = 1 bar, [H₂O₂] = 10⁻⁶ mol/L (limite de détection) : E = 0,70 + (0,06/2)·log(p(O₂)[H⁺]²/[H₂O₂]).

> [!INDICATION]
> Courbes i–E : placer les potentiels d'équilibre (−0,4 V ; 0,46 V ; 0,8 V) et appliquer les surtensions (O₂/H₂O réduit dès 0,8−0,4 = 0,4 V ; H₂O₂ oxydé dès ~0,46 V, ηa = 0).

#### Solution
$$E(\mathrm{O_2/H_2O_2}) = 0{,}70 + 0{,}03\log\frac{10^{-14}}{10^{-8}} = 0{,}70 - 0{,}18$$

$$\boxed{E \approx 0{,}52\ \mathrm{V}}$$

(limite de détection du sujet : $10^{-8}\ \mathrm{mol\cdot L^{-1}}$ ; lire 0,52 V au lieu de 0,46 V dans la suite.)

Allure (voir schéma textuel du brut) : branche cathodique $\mathrm{H^+/H_2}$ à partir de −0,4 V ; branche cathodique $\mathrm{O_2/H_2O}$ à partir de 0,4 V ; branche anodique $\mathrm{O_2/H_2O_2}$ à partir de ≈0,46 V, de hauteur proportionnelle à $[\mathrm{H_2O_2}]$. À 0,7 V, seule cette dernière est active.

### Q50
> [!INDICATION]
> À E = 0,7 V, quelles demi-réactions sont thermodynamiquement possibles (comparer aux potentiels d'équilibre et aux surtensions) ? Il n'en reste qu'une, sur son palier de diffusion.

> [!INDICATION]
> Sur le palier de diffusion, i = nFA(D/δ)[H₂O₂] ∝ [H₂O₂].

#### Solution
À 0,7 V : pas de réduction de $\mathrm{H^+/H_2}$ ($E < -0{,}4$ V requis), pas de réduction de $\mathrm{O_2/H_2O}$ ($E < 0{,}4$ V requis) ; seule l'oxydation de $\mathrm{H_2O_2}$ est possible et rapide ($\eta_a = 0$) → sur le palier de diffusion :

$$\boxed{i(0{,}7\ \mathrm{V}) = nFA\frac{D}{\delta}[\mathrm{H_2O_2}] \propto [\mathrm{H_2O_2}]}$$

La mesure est proportionnelle à la quantité de peroxyde d'hydrogène formée, donc à l'activité de l'enzyme (inversement liée à l'inhibiteur organophosphoré).

#### Compléments de cours — Problème 1 (chimie organique)

**Équilibre céto-énolique.** La forme céto (aldéhyde) est quasi toujours très majoritaire ($K^\circ \ll 1$) car la liaison $\mathrm{C=O}$ est nettement plus forte que $\mathrm{C=C}$ ; le calcul par les énergies de dissociation de liaison (Q2 : $\Delta_rH^\circ = +145\ \mathrm{kJ\cdot mol^{-1}}$) le confirme. La forme énol n'apparaît qu'en traces, mais elle est l'intermédiaire de nombreuses réactions (halogénation en α, aldolisation en milieu acide).

**Addition nucléophile sur un carbonyle.** Mécanisme général en deux temps : attaque du nucléophile sur le carbone électrophile $\mathrm{C=O}$ (formation d'un alcoolate tétraédrique), puis protonation. En milieu acide, le carbonyle est d'abord protoné, ce qui augmente son électrophilie ; en milieu basique, c'est le nucléophile qui attaque directement. L'hydratation (Q4) et l'hémiacétalisation (Q3) suivent ce schéma.

**Aldolisation et crotonisation.** En milieu basique, l'énolate d'un aldéhyde (déprotonation en α, pKa ≈ 13,6) attaque un second aldéhyde → β-hydroxyaldéhyde (aldol). Le chauffage, acide ou basique, déshydrate l'aldol en énal conjugué (crotonaldéhyde) : la conjugaison $\mathrm{C=C-C=O}$ est la force motrice (Q20–Q21). En milieu basique, la déshydratation passe par l'énolate (E1cb) ; en milieu acide, par protonation de l'OH puis départ d'eau via un carbocation allylique stabilisé.

**Réaction de Cannizzaro.** Deux aldéhydes sans hydrogène en α (ou en milieu fortement basique) : transfert d'hydrure $\mathrm{H^-}$ de l'adduit tétraédrique $\mathrm{RCH(OH)O^-}$ (donneur, oxydé en carboxylate) vers un second aldéhyde (accepteur, réduit en alcoolate). La dernière étape, protonation de l'alkoxide par l'eau, est quantitative car pKa(alcool) > pKa(eau) (Q9). En version **croisée** avec du formaldéhyde en excès, c'est $\mathrm{HCHO}$ qui est oxydé en formate et l'autre aldéhyde réduit en alcool (Q10–Q11).

**Réactivité des énals conjugués (contrôle de charges vs orbitalaire).** Un énal $\mathrm{C=C-C=O}$ possède deux sites électrophiles : le carbone du carbonyle (addition 1,2) et le carbone β (addition 1,4, dite de Michael). Sous **contrôle de charges**, le nucléophile dur attaque le site portant la plus grande charge partielle positive (le carbonyle). Sous **contrôle orbitalaire**, l'interaction HOMO du nucléophile – LUMO de l'énal domine, et le plus grand coefficient de la LUMO est sur le carbone β : attaque 1,4 (Q22–Q23).

**Stéréochimie.** Descripteurs E/Z par les règles de priorité CIP. Pour un cycle portant trois substituants identiques en positions alternées (paraldéhyde, Q6) : les configurations ($R,R,R$)/($S,S,S$) forment une paire d'énantiomères (molécule chirale), et ($R,R,S$) est un composé méso (achiral, plan de symétrie) — soit 3 stéréoisomères au total, et non 2³.

**Spectroscopies.** RMN ¹H : déplacement chimique (H aldéhydique ~9–10 ppm, H éthyléniques ~4,6–7 ppm, CH₃ allylique ~1,6–2,3 ppm), multiplicité (n+1 voisins équivalents) et constantes de couplage : $^3J_{trans} = 12$–18 Hz, $^3J_{cis} = 5$–12 Hz, $^4J_{allylique} = 1$–3 Hz (Q18). IR : deux bandes fines vers 2 700–2 830 cm⁻¹ pour $\sigma(\mathrm{O=C-H})$, $\sigma(\mathrm{C=O})$ vers 1 699 cm⁻¹ (conjugué) et $\sigma(\mathrm{C=C})$ vers 1 629 cm⁻¹ (Q19).

#### Compléments de cours — Problème 2 (phosphore, procédés, capteurs)

**Structure électronique et VSEPR.** Règles de Pauli, Klechkowski, Hund (Q26). Pour $\mathrm{PO_4^{3-}}$ : 4 doublets liants autour de P (AX₄) → tétraèdre (Q27). Compacité d'un réseau cubique centré : 2 motifs/ maille, contact selon la grande diagonale ($4r = a\sqrt{3}$), $C = \pi\sqrt{3}/8 \approx 0{,}68$ (Q28).

**Thermochimie des variétés allotropiques.** $\Delta_r G^\circ(T) = \Delta_r H^\circ - T\Delta_r S^\circ$ ; la variété stable est celle qui minimise $G$. Pour blanc → rouge : $\Delta_rH^\circ = -17\ \mathrm{kJ\cdot mol^{-1}}$, $\Delta_rS^\circ = -18\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}$, donc $\Delta_rG^\circ(300\ \mathrm{K}) = -11{,}6\ \mathrm{kJ\cdot mol^{-1}} < 0$ (rouge stable) et température d'inversion $T \approx 944$ K au-dessus de laquelle le blanc est stable — d'où la formation du blanc au four industriel (Q29–Q30).

**Équilibres en phase gazeuse et RPAC.** Quotient réactionnel $Q_r = \prod (p_i/p^\circ)^{\nu_i}$ ; à T constante, $Q_r \propto P^{\Delta\nu_{gaz}}$ (Q32) ; van't Hoff : $K^\circ$ diminue quand T augmente si $\Delta_rH^\circ < 0$. Bilan en RPAC : $vV = F_{in}X$ ; pour $v = k[P]$ (ordre 1), $X/(1-X) = k\tau$ avec $\tau = V/Q_{v}$ (Q34–Q36).

**Dosage spectrophotométrique (bleu de molybdène).** En milieu acide, les phosphates forment avec le molybdate un complexe phosphomolybdique jaune $\mathrm{C_J}$, réduit par l'acide ascorbique en complexe bleu $\mathrm{C_B}$ (mélange de valences Mo(VI)/Mo(V)) absorbant à 835 nm. Beer-Lambert : $A = \varepsilon l c$ en solution diluée, à longueur d'onde fixée, une seule espèce absorbante. La stœchiométrie 1:1 et la dilution (2 mL dans 25 mL) donnent $A = \varepsilon l \frac{2}{25} c_e \propto c_e$ (Q40). La constante de la réaction (4) se calcule par $\log K = n\Delta E^\circ/0{,}06$ (Q39).

**Cinétique enzymatique (Michaelis-Menten).** Mécanisme $E + S \rightleftharpoons ES \rightarrow E + P$ ; ARQS sur ES ; $K_M = (k_{-1}+k_2)/k_1$ (en mol/L), $v_{max} = k_2[E]_0$ ; $v_0 = \frac{v_{max}[S]_0}{K_M+[S]_0}$ et $v_0 = v_{max}/2$ pour $[S]_0 = K_M$. Représentation de Lineweaver-Burk : $\frac{1}{v_0} = \frac{K_M}{v_{max}}\frac{1}{[S]_0} + \frac{1}{v_{max}}$ (Q42–Q45). Inhibition : **compétitive** ($v_{max}$ inchangé, $K_M$ augmenté d'un facteur $1+[I]_0/K_i$ ; droites de Lineweaver-Burk concourantes sur l'axe des ordonnées) ; **incompétitive** ($v_{max}$ et $K_M$ divisés par le même facteur ; droites parallèles) (Q46–Q48).

**Biocapteur ampérométrique.** L'AChE hydrolyse l'acétylcholine en choline ; la choline oxydase transforme la choline en aldéhyde de bétaine avec production de $\mathrm{H_2O_2}$ ; à 0,7 V sur électrode de platine, seul $\mathrm{H_2O_2}$ est oxydé (les autres couples ont des potentiels d'équilibre inférieurs, compte tenu des surtensions), sur le palier de diffusion : $i \propto [\mathrm{H_2O_2}]$. Nernst : $E = E^\circ + \frac{0{,}06}{n}\log Q_r$ à 298 K (Q49–Q50).

## Bilan

**Méthodes à retenir**

- **Mécanismes réactionnels (problème 1)** : écrire chaque étape élémentaire (protonation/déprotonation, attaque nucléophile, élimination) avec les flèches courbes ; en milieu acide l'espèce active est $\mathrm{H_3O^+}$ régénérée, en milieu basique $\mathrm{HO^-}$ ; un énolate attaque un aldéhyde (aldolisation), un alcoolate/énolate peut subir une E1cb (crotonisation basique), un β-hydroxyaldéhyde déshydrate en énal conjugué (crotonisation acide, force motrice = conjugaison C=C–C=O).
- **Thermochimie** : $\Delta_rH^\circ$ par les énergies de liaison (rompues − formées) ; $\Delta_r G^\circ(T) = \Delta_rH^\circ - T\Delta_rS^\circ$, température d'inversion $T = \Delta_rH^\circ/\Delta_rS^\circ$ (allotropie du phosphore, Q29–Q30) ; van't Hoff pour l'influence de T sur $K^\circ$ (Q32) ; $K^\circ$ d'une redox : $\log K = n\Delta E^\circ/0{,}06$ (Q39).
- **Stéréochimie et spectroscopies** : descripteurs E/Z (priorités CIP, encombrement sous contrôle thermodynamique), énantiomères/méso (symétrie du cycle, Q6), Fischer du (3R) (Q16) ; RMN ¹H : ³J trans = 12–18 Hz vs cis = 5–12 Hz (Q18) ; IR : bandes caractéristiques (Q19).
- **Contrôle de charges vs orbitalaire** : attaque 1,2 du carbonyle (charge) vs 1,4 de Michael sur le Cβ (plus gros coefficient de la LUMO de l'énal, Q22–Q23).
- **Génie chimique** : bilan RPAC $vV = F_{in}X$ ; loi d'ordre 1 : $X/(1-X) = k\tau$, $\tau = V/Q_v$ (Q34–Q36) ; influence de P ($\\Delta\nu_{gaz}$) et de T (van't Hoff) sur un équilibre gazeux (Q32).
- **Analyses et capteurs** : verrerie de prélèvement, diagrammes de prédominance (Q37–Q38), Beer-Lambert avec dilution (Q40–Q41) ; Michaelis-Menten : ARQS, $K_M = (k_{-1}+k_2)/k_1$, $v_0 = v_{max}[S]_0/(K_M+[S]_0)$, $v_0 = v_{max}/2$ pour $[S]_0 = K_M$ (Q42–Q44) ; Lineweaver-Burk pour lire $v_{max}$, $K_M$ et classer l'inhibition (Q45–Q48) ; Nernst + surtensions pour choisir le potentiel de mesure ampérométrique (Q49–Q50).

**Pré-requis à revoir** : règles de construction des configurations électroniques ; VSEPR et structures de Lewis ; compacité d'une maille cubique centrée ; thermochimie (H, S, G, van't Hoff, Nernst) ; mécanismes acido-basiques en chimie organique ; stéréochimie (CIP, E/Z, énantiomérie) ; spectroscopies RMN/IR ; cinétique chimique et RPAC ; cinétique enzymatique et électrochimie des capteurs.

**Questions classiques transposables** : Q2 (calcul de ΔrH° par les D), Q6 (stéréoisomères d'un cycle symétrique), Q17–Q18 (E/Z + RMN), Q29–Q30 (allotropie, température d'inversion), Q35–Q36 (bilan RPAC ordre 1), Q39 (K d'une redox), Q43–Q44 (Michaelis-Menten), Q46–Q48 (inhibition, Lineweaver-Burk), Q49–Q50 (choix du potentiel de mesure, surtensions).

**Limites** : les questions appuyées sur des images non OCRisées (figures 7, 9, 10, schémas 1–13) ont été traitées par la méthode, avec les réponses déductibles du texte et des données ; les lectures graphiques (étalonnage, courbes enzymatiques) et les structures des schémas réactionnels sont signalées dans la revue.

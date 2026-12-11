# Bac technologique STL — Mathématiques — Polynésie Biotechnologies 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · DeepSeek V4.1 Flash via Fireworks Nexus High standard

## Présentation du sujet

Épreuve de spécialité du baccalauréat technologique STL, option **Biochimie, Biologie et Biotechnologies** (BBB), session 2024, Polynésie (durée 3 h, calculatrice avec mode examen autorisée). Le sujet s'organise autour d'un thème unique, **l'arsenic**, à la fois toxique pour l'homme et polluant de l'environnement, et montre comment les biotechnologies permettent d'en évaluer la contamination.

Les six compétences évaluées se répartissent ainsi : analyser un document scientifique (2 points), effectuer des calculs (2 points), interpréter des données (5 points), argumenter (5 points), rédiger une synthèse (5 points), communiquer (1 point). Le sujet comporte **dix-neuf questions** (Q1 à Q19) réparties en deux parties :

- **Partie I — Questionnement scientifique et technologique** (Q1 à Q18, durée indicative 2 h 30) : 1. intoxication par l'arsenic (dosage urinaire normalisé par la créatinine, métabolisme hépatique, toxicité vis-à-vis des lymphocytes) ; 2. construction d'une souche d'*Escherichia coli* génétiquement modifiée, biocapteur à arsenic (amplification du promoteur pArs par PCR, construction du plasmide recombinant et transformation, vérification par digestion enzymatique et électrophorèse, comparaison de souches fraîches et lyophilisées) ; 3. bilan sous forme de logigramme.
- **Partie II — Question de synthèse** (Q19, durée indicative 30 min) : intérêt de la procédure d'autorisation préalable à l'utilisation d'un OGM, à partir du dossier documentaire sur les risques environnementaux.

**Notions mobilisées** : spectrophotométrie et courbe d'étalonnage, dilution, équation aux unités ; oxydoréduction et demi-équations, bilan de matière ; prolifération lymphocytaire, réponse immunitaire adaptative à médiation cellulaire et humorale, interleukine 2 ; PCR et orientation des amorces, plasmide, gène de résistance, transformation bactérienne, enzymes de restriction et électrophorèse ; bioluminescence et courbe d'étalonnage ; réglementation des OGM et risques environnementaux.

Les valeurs lues sur les graphiques et sur l'électrophorégramme (documents 7 et 8) sont des **lectures graphiques**, données à l'unité près ; elles sont cohérentes avec les données chiffrées du texte (carte du plasmide, séquence amplifiée, seuil de 20 U.A.).

## Partie I — Questionnement scientifique et technologique

### 1. Intoxication par l'arsenic

#### 1.1. Dosage de l'arsenic dans l'organisme

### Q1
#### Solution

La droite d'étalonnage du document 1 a pour équation $y = 11{,}795x + 0{,}2522$, où $y$ est l'absorbance à 490 nm et $x$ la concentration en masse de créatinine, en g·L⁻¹. Pour le second prélèvement, l'absorbance de l'urine diluée au 1/20ᵉ vaut $A = 0{,}898$. On inverse l'équation :

$$x = \frac{A - 0{,}2522}{11{,}795}$$

$$x = \frac{0{,}898 - 0{,}2522}{11{,}795} = \frac{0{,}6458}{11{,}795}$$

$$\boxed{\rho(\text{créatinine};\text{urine diluée}) \approx 0{,}0548\ \text{g}\cdot\text{L}^{-1}}$$

Contrôle sur le premier prélèvement : $A = 0{,}660$ donne $x \approx 0{,}0346$ g·L⁻¹, soit $0{,}0346 \times 20 = 0{,}691$ g·L⁻¹, valeur cohérente avec les $0{,}690$ g·L⁻¹ du tableau. La droite et le facteur de dilution sont donc correctement utilisés.

### Q2
#### Solution

L'urine a été diluée au 1/20ᵉ avant le dosage : la concentration de l'urine non diluée est vingt fois celle de l'urine diluée.

$$\rho(\text{créatinine};\text{urine}) = 20 \times 0{,}0548$$

$$\boxed{\rho(\text{créatinine};\text{urine}) \approx 1{,}10\ \text{g}\cdot\text{L}^{-1}}$$

Le résultat est donné avec trois chiffres significatifs, comme demandé ($1{,}10$ et non $1{,}1$).

### Q3
#### Solution

Le taux d'arsenic urinaire rapporte la concentration urinaire en arsenic à la concentration urinaire en créatinine. **Équation aux unités** :

$$T(\text{arsenic};\text{urine}) = \frac{\rho(\text{arsenic};\text{urine})}{\rho(\text{créatinine};\text{urine})}$$

soit, en unités, $\dfrac{\mu\text{g}\cdot\text{L}^{-1}}{\text{g}\cdot\text{L}^{-1}} = \mu\text{g}\cdot\text{g}^{-1}$ : les litres se simplifient et le taux s'exprime en microgrammes d'arsenic par gramme de créatinine.

**Équation aux valeurs numériques** pour le second prélèvement, avec $\rho(\text{arsenic};\text{urine}) = 21{,}0$ µg·L⁻¹ :

$$T(\text{arsenic};\text{urine}) = \frac{21{,}0}{1{,}095}$$

$$\boxed{T(\text{arsenic};\text{urine}) \approx 19{,}2\ \mu\text{g}\cdot\text{g}^{-1}}$$

(Le sujet note par erreur $T(\text{créatine};\text{urine})$ : le taux calculé est bien celui de l'arsenic rapporté à la créatinine.)

### Q4
#### Solution

Le tableau du document 1 donne, pour le premier prélèvement, $T = 25{,}5$ µg·g⁻¹, et le calcul précédent donne, deux mois plus tard, $T \approx 19{,}2$ µg·g⁻¹. La valeur physiologique maximale acceptée est de $10$ µg·g⁻¹.

**Au bout de deux mois**, le taux reste très supérieur au seuil ($19{,}2 > 10$) : l'individu est **toujours intoxiqué**. Entre les deux prélèvements, le taux a diminué de $25{,}5 - 19{,}2 = 6{,}3$ µg·g⁻¹, soit environ $-25\,\%$ : l'exposition a cessé ou diminué et l'arsenic est progressivement éliminé par voie urinaire, mais l'élimination est incomplète et le taux demeure près du double du seuil. L'intoxication **régresse sans être résorbée** ; la surveillance biologique doit être poursuivie.

#### 1.2. Métabolisme de l'arsenic dans le foie

### Q5
#### Solution

La réaction 1 du document 2 s'écrit :

$$\text{As} + 2\ \text{GSH} \longrightarrow \text{AsH}_2 + \text{GSSG}$$

Le glutathion réduit GSH (porteur d'une fonction thiol) est oxydé en glutathion oxydé GSSG (pont disulfure) ; il cède des électrons, que l'arsenic capte en se réduisant. La **demi-équation d'oxydation** du glutathion est :

$$2\ \text{GSH} \longrightarrow \text{GSSG} + 2\ \text{H}^+ + 2\ \text{e}^-$$

La demi-équation de réduction de l'arsenic est :

$$\text{As} + 2\ \text{H}^+ + 2\ \text{e}^- \longrightarrow \text{AsH}_2$$

La somme de ces deux demi-équations redonne la réaction 1 : il y a bien **transfert de deux électrons** du glutathion vers l'arsenic, donc la réaction 1 est une **réaction d'oxydoréduction**. Le GSH est le réducteur (il s'oxyde), l'arsenic est l'oxydant (il se réduit).

### Q6
#### Solution

Les réactions 2 et 3 du document 2 s'écrivent :

$$\text{AsH}_2 + \text{X-CH}_3 \longrightarrow \text{AsCH}_3 + \text{XH}_2$$

$$\text{AsCH}_3 + 2\ \text{GSH} \longrightarrow \text{AsH}_2\text{-CH}_3 + \text{GSSG}$$

En additionnant les trois réactions de la voie, les intermédiaires $\text{AsH}_2$ et $\text{AsCH}_3$ se simplifient. L'**équation bilan** de la voie métabolique est :

$$\boxed{\text{As} + 4\ \text{GSH} + \text{X-CH}_3 \longrightarrow \text{AsH}_2\text{-CH}_3 + 2\ \text{GSSG} + \text{XH}_2}$$

Le **bilan de matière** se présente dans un tableau où chaque coefficient est compté négativement pour une espèce consommée et positivement pour une espèce produite :

| Espèce | Réaction 1 | Réaction 2 | Réaction 3 | Bilan |
|---|---|---|---|---|
| As | −1 | 0 | 0 | −1 |
| GSH | −2 | 0 | −2 | −4 |
| GSSG | +1 | 0 | +1 | +2 |
| AsH₂ | +1 | −1 | 0 | 0 |
| AsCH₃ | 0 | +1 | −1 | 0 |
| X-CH₃ | 0 | −1 | 0 | −1 |
| XH₂ | 0 | +1 | 0 | +1 |
| AsH₂-CH₃ | 0 | 0 | +1 | +1 |

Le bilan est équilibré : l'arsenic est entièrement retrouvé sous forme d'arsenic méthylé réduit $\text{AsH}_2\text{-CH}_3$, les deux intermédiaires n'apparaissent pas, quatre glutathions réduits sont consommés et deux glutathions oxydés formés, et une molécule de donneur de méthyle est utilisée par molécule d'arsenic transformée.

#### 1.3. Toxicité de l'arsenic vis-à-vis du système immunitaire

### Q7
#### Solution

Le document 3 compare la prolifération des lymphocytes B purifiés, mis en culture 48 h avec leurs activateurs spécifiques, chez un individu non intoxiqué et chez un individu intoxiqué :

- individu **non intoxiqué** : taux de prolifération $2{,}2 \pm 0{,}1$ ;
- individu **intoxiqué** : taux de prolifération $2{,}0 \pm 0{,}2$.

Les intervalles de confiance se recouvrent largement ($[2{,}1\,;\,2{,}3]$ et $[1{,}8\,;\,2{,}2]$) : la différence n'est **pas significative**. L'arsenic ne modifie donc pas la capacité des lymphocytes B à proliférer en réponse à leurs activateurs spécifiques ; dans les deux cas, le taux reste voisin de 2.

### Q8
#### Solution

Pour les lymphocytes T de l'individu intoxiqué, les résultats du document 3 donnent :

- **lymphocytes T auxiliaires (LT4)** : $4{,}2 \pm 0{,}2$ chez le non-intoxiqué contre $1{,}2 \pm 0{,}2$ chez l'intoxiqué. Les intervalles $[4{,}0\,;\,4{,}4]$ et $[1{,}0\,;\,1{,}4]$ sont **disjoints** : la prolifération est fortement diminuée, d'un facteur d'environ $3{,}5$ ;
- **lymphocytes T cytotoxiques (LT8)** : $4{,}5 \pm 0{,}2$ contre $4{,}4 \pm 0{,}1$. Les intervalles se recouvrent : **aucune différence significative**.

L'arsenic inhibe donc **spécifiquement la prolifération des lymphocytes T auxiliaires (LT4)**, sans affecter celle des lymphocytes T cytotoxiques (LT8) ni celle des lymphocytes B (Q7). L'effet est sélectif d'une sous-population.

### Q9
#### Solution

Le document 4 montre que la réponse immunitaire adaptative repose sur un **enchaînement** : un antigène est présenté par une cellule présentatrice d'antigène (CPA) aux LT4, qui prolifèrent et se différencient en LT auxiliaires ; ceux-ci **sécrètent de l'interleukine 2 (IL2)**, qui active à la fois les LT8 et les LB. Les LT8 activés prolifèrent et se différencient en LT cytotoxiques (lyse cellulaire : réponse à médiation cellulaire) ; les LB activés prolifèrent et se différencient en plasmocytes producteurs d'anticorps (réponse à médiation humorale).

Chez l'individu intoxiqué, la prolifération des LT4 est fortement réduite (Q8) : le nombre de LT auxiliaires disponibles et la quantité d'IL2 sécrétée diminuent. Or les LT8 et les LB ont besoin de ce signal pour être activés *in vivo*. Leur prolifération intrinsèque est normale (Q7, Q8), mais le **signal auxiliaire leur fait défaut** :

- **réponse à médiation cellulaire** : moins de LT8 activés, donc moins de LT cytotoxiques et une lyse des cellules infectées diminuée ;
- **réponse à médiation humorale** : moins de LB activés, donc moins de plasmocytes et une production d'anticorps réduite.

L'intoxication à l'arsenic perturbe ainsi les deux bras de la réponse adaptative par un **défaut en amont**, au niveau des LT4 et de la sécrétion d'IL2.

### Q10
#### Solution

La réponse immunitaire adaptative est affaiblie dans ses deux composantes, cellulaire et humorale (Q9) : l'organisme intoxiqué est en situation d'**immunodépression**. Les microorganismes habituellement non pathogènes, normalement contenus par une réponse adaptative efficace, peuvent alors se multiplier et provoquer des infections : ce sont les **maladies opportunistes** décrites dans le texte introductif. L'augmentation de leur nombre chez les individus exposés à l'arsenic s'explique donc par la baisse des défenses immunitaires adaptatives consécutive à l'inhibition de la prolifération des LT4.

### 2. Modification génétique d'une souche bactérienne d'Escherichia coli pour réaliser un dosage de la pollution des eaux

#### 2.1. Amplification du promoteur pArs par PCR

### Q11
#### Solution

Le document 5 donne les extrémités du fragment à amplifier et les deux amorces. L'**amorce sens** (5′ GGTACATGTTGGTAAAGCCA 3′) est identique à l'extrémité 5′ du brin 1 : elle est donc complémentaire de l'extrémité 3′ du brin 2 et s'y hybride. L'**amorce anti-sens** (5′ TGTTTTTGGCGTCTTCCATG 3′) est le complément inverse de l'extrémité 3′ du brin 1 (CATGGAAGACGCCAAAAACA) : elle s'hybride sur l'extrémité 3′ du brin 1.

```text
Brin 1  5' ─GGTACATGTTGGTAAAGCCA──────── 302 pb ────────CATGGAAGACGCCAAAAACA─ 3'
Brin 2  3' ─CCATGTACAACCATTTCGGT──────── 302 pb ────────GTACCTTCTGCGGTTTTTGT─ 5'
               5' GGTACATGTTGGTAAAGCCA 3'                    3' GTACCTTCTGCGGTTTTTGT 5'
                     ──────────────►                            ◄──────────────
              amorce sens, extension vers la droite    amorce anti-sens, extension vers la gauche
```

La polymérase (Taq) allonge chaque amorce à partir de son extrémité 3′, dans le sens 5′→3′ : l'amorce sens, fixée sur le brin 2, est prolongée vers la droite ; l'amorce anti-sens, fixée sur le brin 1, est prolongée vers la gauche. Les deux synthèses **convergent** et délimitent exactement la région comprise entre les deux sites d'hybridation, soit les **302 paires de bases** annoncées. À chaque cycle, chaque produit sert de matrice aux amorces : la région encadrée par le couple d'amorces est amplifiée de façon exponentielle.

On remarque au passage que l'extrémité 5′ du promoteur (GGT**ACATGT**TGGT…) contient le site de restriction PciI (ACATGT) : l'insert amplifié apportera ce site dans le plasmide recombinant (questions 13 à 15).

#### 2.2. Construction du plasmide et transformation de la souche

### Q12
#### Solution

Le plasmide pBArsLuxAB porte le gène **AmpR** de résistance à l'ampicilline. La souche d'*E. coli* utilisée est **sensible** à l'ampicilline : sans plasmide, elle ne peut pas pousser sur un milieu contenant cet antibiotique. Après transformation, la culture sur milieu additionné d'ampicilline **sélectionne les seules bactéries transformées**, c'est-à-dire celles qui ont acquis le plasmide et expriment AmpR ; les bactéries non transformées sont éliminées. Si la souche était déjà résistante, l'ampicilline ne permettrait plus de distinguer les transformants des non-transformants : la sélection serait impossible. La sensibilité initiale est donc **indispensable au criblage** et fournit un contrôle simple de la réussite de la transformation.

### Q13
#### Solution

La carte du document 6 indique un plasmide recombinant pBArsLuxAB de **7 355 pb**, portant deux sites PciI, aux positions **125** et **6 138**. Une enzyme de restriction qui coupe un plasmide circulaire en deux sites le linéarise en **deux fragments**, dont les tailles se lisent sur la carte :

$$6\,138 - 125 = 6\,013\ \text{pb}$$

$$7\,355 - 6\,013 = 1\,342\ \text{pb}$$

$$\boxed{\text{Deux fragments de } 6\,013\ \text{pb et } 1\,342\ \text{pb}}$$

On vérifie que la somme redonne bien la taille totale du plasmide : $6\,013 + 1\,342 = 7\,355$ pb.

### Q14
#### Solution

Le plasmide pBLuxAB est le vecteur **avant insertion** du promoteur pArs. Il ne possède qu'**un seul site PciI** : le site à la position 6 138 de la carte du recombinant ; le second site (position 125) est apporté par l'extrémité 5′ de l'insert pArs (séquence ACATGT du document 5). Une enzyme de restriction qui ne coupe qu'une fois un plasmide circulaire le **linéarise** sans le fragmenter : on obtient un **fragment unique**, de taille égale à celle du plasmide entier, donc **une seule bande** après électrophorèse. C'est exactement ce que montre la piste 2 du document 7, où la bande unique se situe entre les marqueurs 6 000 et 8 000 pb.

### Q15
#### Solution

L'électrophorégramme du document 7 présente :

- **piste 1** (plasmide extrait de la colonie étudiée) : **deux bandes**, l'une au voisinage de 6 000 pb, l'autre au voisinage de 1 300 pb ;
- **piste 2** (témoin pBLuxAB) : **une seule bande**, entre 6 000 et 8 000 pb.

Les deux bandes de la piste 1 correspondent aux **deux fragments attendus** du plasmide recombinant pBArsLuxAB (Q13 : 6 013 pb et 1 342 pb), et leur somme redonne la taille totale du plasmide (7 355 pb). Si le vecteur s'était refermé sur lui-même sans intégrer l'insert, la digestion par PciI n'aurait donné qu'une seule bande, comme sur la piste 2. La présence de **deux bandes** prouve donc que le plasmide extrait de la colonie contient bien **l'insert pArs** : la colonie étudiée porte le plasmide recombinant pBArsLuxAB.

#### 2.3. Comparaison de la bioluminescence émise par des souches fraîches et par des souches lyophilisées

### Q16
#### Solution

Le document 8 donne la bioluminescence émise en fonction de la concentration en arsenic, pour des bactéries fraîchement ensemencées. Un résultat n'est retenu que si l'intensité lumineuse dépasse **20 U.A.**

Sur la courbe des bactéries fraîches, pour des concentrations comprises entre 30 et 80 µmol·L⁻¹, l'intensité lumineuse est **supérieure au seuil de 20 U.A.** et **croît avec la concentration** : elle vaut de l'ordre de 20 U.A. à 30 µmol·L⁻¹, environ 52 U.A. à 50 µmol·L⁻¹ et environ 95 U.A. à 80 µmol·L⁻¹. Dans cet intervalle, la courbe est monotone : à chaque concentration correspond **une seule intensité mesurable**, supérieure au seuil. La courbe peut donc servir de **courbe d'étalonnage** et permet de déterminer les concentrations d'arsenic comprises entre 30 et 80 µmol·L⁻¹.

(La courbe n'est exploitable que sur sa partie croissante : au-delà d'environ 100 µmol·L⁻¹, l'intensité décroît et une même intensité correspondrait à deux concentrations différentes. La gamme 30–80 µmol·L⁻¹ se situe heureusement dans la partie croissante.)

### Q17
#### Solution

Sur le même document 8, la courbe des bactéries **lyophilisées** reste très basse : son maximum, atteint vers 50 µmol·L⁻¹, est d'environ **15 U.A.**, et l'intensité demeure **inférieure au seuil de 20 U.A.** sur toute la gamme étudiée, notamment entre 30 et 80 µmol·L⁻¹.

Aucun résultat n'est donc « satisfaisant » avec les bactéries lyophilisées telles quelles : le signal est trop faible pour une mesure fiable. **Il n'est pas possible**, en l'état, d'utiliser ces bactéries lyophilisées pour mesurer la pollution à l'arsenic sur le terrain. La lyophilisation et la revivification (30 min) altèrent probablement la viabilité ou l'activité des bactéries ; il faudrait améliorer le protocole (densité bactérienne, durée de revivification ou d'incubation) et refaire une courbe d'étalonnage avant tout usage de terrain.

### 3. Bilan

### Q18
#### Solution

Logigramme des étapes permettant d'obtenir une souche d'*E. coli* émettant de la bioluminescence en réponse à l'arsenic :

```text
Isolement d'une souche d'E. coli résistante à l'arsenic (possède le promoteur pArs)
        │
        ▼
Amplification du promoteur pArs par PCR (amorces sens et anti-sens)
        │
        ▼
Purification du fragment pArs amplifié (302 pb)
        │
        ▼
Insertion de pArs dans le plasmide pBLuxAB, en amont des gènes LuxA/LuxB
        │
        ▼
Obtention du plasmide recombinant pBArsLuxAB
        │
        ▼
Transformation d'une souche d'E. coli sensible à l'ampicilline
        │
        ▼
Sélection sur milieu ampicilline : seules les bactéries transformées poussent
        │
        ▼
Vérification de l'insert : extraction plasmidique, digestion par PciI, électrophorèse
        │
        ▼
Culture de la souche retenue et courbe d'étalonnage bioluminescence / [arsenic]
        │
        ▼
Souche d'E. coli émettant de la bioluminescence en réponse à l'arsenic
```

## Partie II — Question de synthèse

### Q19
#### Solution

L'utilisation d'un organisme génétiquement modifié est soumise, en France et dans l'Union européenne, à une **autorisation ou une déclaration préalable** auprès d'une agence nationale ou européenne. Le document 9 (ministère de la Transition écologique, 22 septembre 2022 ; ministère de l'Agriculture, 3 janvier 2023 ; ministère de l'Enseignement supérieur, 27 juillet 2022) en donne les raisons scientifiques.

**1. Des risques environnementaux établis.** Le document 9 rappelle que la culture non contrôlée d'OGM comporte des risques significatifs. Les plantes génétiquement modifiées « peuvent se croiser avec des variétés sauvages et disséminer leurs gènes de manière incontrôlée dans la nature » : le transgène peut passer dans des populations sauvages et se propager sans maîtrise. Par ailleurs, une plante produisant une protéine insecticide peut affecter non seulement les insectes nuisibles mais aussi « d'autres espèces d'insectes qui joue[nt] un rôle dans l'équilibre écologique global » : l'effet peut donc être **non ciblé** et déséquilibrer les chaînes alimentaires. Ces deux faits — flux de gènes et effets non ciblés — créent une incertitude sur les conséquences à l'échelle des écosystèmes.

**2. Une évaluation au cas par cas, avant toute dissémination.** C'est précisément le rôle de l'autorisation : elle « ne peut être délivrée qu'après une évaluation au cas par cas des risques pour la santé et l'environnement ». L'expertise est confiée à l'Agence nationale de sécurité sanitaire de l'alimentation, de l'environnement et du travail (Anses) et l'accord du ministre chargé de l'environnement est requis. Chaque OGM et chaque usage ayant des risques propres, une évaluation individuelle permet d'adapter les mesures de confinement, de prévention et de protection au risque réel, au lieu d'une autorisation générale qui ignorerait les spécificités.

**3. Un suivi après l'autorisation.** Les OGM autorisés sont soumis à « une surveillance, une traçabilité et un étiquetage ». La traçabilité permet de retrouver l'origine d'une dissémination et d'organiser un retrait en cas d'effet indésirable ; la surveillance permet de détecter des effets non anticipés ; l'étiquetage informe le public. Pour les utilisations confinées, comme la bactérie biocapteur du sujet, une autorisation ou une déclaration selon la classe de risque garantit le confinement et protège les travailleurs et l'environnement.

**Conclusion.** Imposer une autorisation préalable à l'organisme compétent permet de concilier les apports des biotechnologies — recherche, industrie, santé, et ici la détection de la pollution à l'arsenic — avec la protection de l'environnement. En s'appuyant sur les faits scientifiques (dissémination des gènes, effets non ciblés sur les insectes), elle applique le **principe de précaution** : évaluer les risques avant de disséminer, puis surveiller et tracer après l'autorisation.

## Bilan

- **Dosage et intoxication (Q1–Q4)** : inversion de la droite d'étalonnage ($x = (A - 0{,}2522)/11{,}795$), prise en compte de la dilution au 1/20ᵉ, équation aux unités $\mu\text{g}\cdot\text{L}^{-1}/\text{g}\cdot\text{L}^{-1} = \mu\text{g}\cdot\text{g}^{-1}$. Second prélèvement : $\rho(\text{créatinine}) \approx 1{,}10$ g·L⁻¹, $T \approx 19{,}2$ µg·g⁻¹ ; intoxication persistante après deux mois (seuil 10 µg·g⁻¹), avec régression partielle ($-25\,\%$).
- **Métabolisme hépatique (Q5–Q6)** : réaction 1 = oxydoréduction (oxydation $2\,\text{GSH} \to \text{GSSG} + 2\,\text{H}^+ + 2\,\text{e}^-$ ; réduction $\text{As} + 2\,\text{H}^+ + 2\,\text{e}^- \to \text{AsH}_2$) ; bilan de la voie : $\text{As} + 4\,\text{GSH} + \text{X-CH}_3 \to \text{AsH}_2\text{-CH}_3 + 2\,\text{GSSG} + \text{XH}_2$.
- **Immunité (Q7–Q10)** : l'arsenic inhibe spécifiquement la prolifération des LT4 (1,2 contre 4,2) ; LT8 et LB non affectés. Le défaut d'IL2 sécrétée affaiblit les réponses à médiation cellulaire (LT cytotoxiques) et humorale (plasmocytes, anticorps), d'où les maladies opportunistes.
- **PCR (Q11)** : amorce sens identique à l'extrémité 5′ du brin 1, amorce anti-sens complémentaire de l'extrémité 3′ du brin 1 ; extensions convergentes délimitant les 302 pb.
- **Clonage et vérification (Q12–Q15)** : AmpR et souche sensible → sélection des transformants ; carte 7 355 pb, sites PciI en 125 et 6 138 → fragments de 6 013 et 1 342 pb ; pBLuxAB à site PciI unique → une bande ; deux bandes sur la piste 1 → insert présent.
- **Biocapteur (Q16–Q18)** : bactéries fraîches exploitables de 30 à 80 µmol·L⁻¹ (intensité $> 20$ U.A., courbe croissante) ; bactéries lyophilisées inutilisables en l'état (maximum $\approx 15$ U.A., sous le seuil) ; logigramme : isolement → PCR → purification → insertion → transformation → sélection → vérification → étalonnage.
- **OGM (Q19)** : autorisation préalable au cas par cas, fondée sur les risques environnementaux (flux de gènes, effets non ciblés), puis surveillance, traçabilité et étiquetage.

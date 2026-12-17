# Bac technologique STL — Biochimie, Biologie et Biotechnologies — Polynésie 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | DeepSeek V4.1 Flash via Fireworks Nexus | high · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/8a070f0825197e1d86e09dbdd78c7c566fd0b419#diff-25882dadc33d63018bb208e8b4b9a1a0db941c274335e87fe54767b89c39e6cd) |

## Présentation du sujet

Épreuve de spécialité **Biochimie, Biologie et Biotechnologies** (BBB) du baccalauréat technologique STL, session 2024, Polynésie (durée 3 h, calculatrice avec mode examen autorisée). Le sujet s'organise autour d'un thème unique, **l'arsenic**, à la fois toxique pour l'homme et polluant de l'environnement, et montre comment les biotechnologies permettent d'en évaluer la contamination.

Les six compétences évaluées se répartissent ainsi : analyser un document scientifique (2 points), effectuer des calculs (2 points), interpréter des données (5 points), argumenter (5 points), rédiger une synthèse (5 points), communiquer (1 point). Le sujet comporte **dix-neuf questions** (Q1 à Q19) réparties en deux parties :

- **Partie I — Questionnement scientifique et technologique** (Q1 à Q18, durée indicative 2 h 30) : 1. intoxication par l'arsenic (dosage urinaire normalisé par la créatinine, métabolisme hépatique, toxicité vis-à-vis des lymphocytes) ; 2. construction d'une souche d'*Escherichia coli* génétiquement modifiée, biocapteur à arsenic (amplification du promoteur pArs par PCR, construction du plasmide recombinant et transformation, vérification par digestion enzymatique et électrophorèse, comparaison de souches fraîches et lyophilisées) ; 3. bilan sous forme de logigramme.
- **Partie II — Question de synthèse** (Q19, durée indicative 30 min) : intérêt de la procédure d'autorisation préalable à l'utilisation d'un OGM, à partir du dossier documentaire sur les risques environnementaux.

**Notions mobilisées** : spectrophotométrie et courbe d'étalonnage, dilution, équation aux unités ; oxydoréduction et demi-équations, bilan de matière ; prolifération lymphocytaire, réponse immunitaire adaptative à médiation cellulaire et humorale, interleukine 2 ; PCR et orientation des amorces, plasmide, gène de résistance, transformation bactérienne, enzymes de restriction et électrophorèse ; bioluminescence et courbe d'étalonnage ; réglementation des OGM et risques environnementaux.

Les tailles des fragments du document 7 et les intensités du document 8 sont des **lectures graphiques approximatives**. La carte du document 6 donne les positions exactes des sites de restriction.

## Partie I — Questionnement scientifique et technologique

### 1. Intoxication par l'arsenic

#### 1.1. Dosage de l'arsenic dans l'organisme

### Q1
#### Solution

La droite d'étalonnage du document 1 a pour équation $y = 11{,}795x + 0{,}2522$, où $y$ est l'absorbance à 490 nm et $x$ la concentration en masse de créatinine, en g·L⁻¹. Pour le second prélèvement, l'absorbance de l'urine diluée au 1/20ᵉ vaut $A = 0{,}898$. On inverse l'équation :

$$x = \frac{A - 0{,}2522}{11{,}795}$$

$$x = \frac{0{,}898 - 0{,}2522}{11{,}795}$$

$$\boxed{\rho(\text{créatinine};\text{urine diluée}) \approx 0{,}0548\ \text{g}\cdot\text{L}^{-1}}$$

Pour le premier prélèvement, $A = 0{,}660$ donne $x \approx 0{,}034574$. En multipliant la valeur non arrondie par 20, on obtient environ $0{,}691$ g·L⁻¹, proche des $0{,}690$ g·L⁻¹ du tableau.

### Q2
#### Solution

L'urine a été diluée au 1/20ᵉ avant le dosage : la concentration de l'urine non diluée est vingt fois celle de l'urine diluée.

$$\rho(\text{créatinine};\text{urine}) = 20 \times \frac{0{,}898-0{,}2522}{11{,}795}\ \text{g}\cdot\text{L}^{-1}$$

$$\boxed{\rho(\text{créatinine};\text{urine}) \approx 1{,}10\ \text{g}\cdot\text{L}^{-1}}$$

Le résultat est donné avec trois chiffres significatifs, comme demandé ($1{,}10$ et non $1{,}1$). La mention « créatine » dans la notation de la Q2 désigne ici la créatinine dosée dans le document 1.

### Q3
#### Solution

Le taux d'arsenic urinaire rapporte la concentration urinaire en arsenic à la concentration urinaire en créatinine.

**Équation aux grandeurs**

$$T(\text{arsenic};\text{urine}) = \frac{\rho(\text{arsenic};\text{urine})}{\rho(\text{créatinine};\text{urine})}$$

**Équation aux unités**

$$\frac{\mu\text{g}\cdot\text{L}^{-1}}{\text{g}\cdot\text{L}^{-1}} = \mu\text{g}\cdot\text{g}^{-1}$$

Les litres se simplifient et le taux s'exprime en microgrammes d'arsenic par gramme de créatinine.

Pour l'**équation aux valeurs numériques** du second prélèvement, on conserve la concentration en créatinine de la Q2 avant arrondi, soit $1{,}095040\ldots$ g·L⁻¹. La concentration en arsenic vaut $21{,}0$ µg·L⁻¹.

$$\frac{T(\text{arsenic};\text{urine})}{\mu\text{g}\cdot\text{g}^{-1}} = \frac{21{,}0}{1{,}095040\ldots}$$

$$\boxed{T(\text{arsenic};\text{urine}) \approx 19{,}2\ \mu\text{g}\cdot\text{g}^{-1}}$$

(Le sujet note par erreur $T(\text{créatine};\text{urine})$ : le taux calculé est bien celui de l'arsenic rapporté à la créatinine.)

### Q4
#### Solution

Le tableau du document 1 donne, pour le premier prélèvement, $T = 25{,}5$ µg·g⁻¹, et le calcul précédent donne, deux mois plus tard, $T \approx 19{,}2$ µg·g⁻¹. La valeur physiologique maximale acceptée est de $10$ µg·g⁻¹.

**Au bout de deux mois**, le taux reste près du double du seuil ($19{,}2 > 10$). Selon le critère du document 1, l'individu est **toujours intoxiqué**. Entre les deux prélèvements, le taux a diminué de $25{,}5 - 19{,}2 = 6{,}3$ µg·g⁻¹, soit environ $25\,\%$. L'intoxication **régresse sans être résorbée**. Ces deux mesures ne permettent pas de déterminer si l'exposition a cessé ou diminué.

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

Le bilan est équilibré : l'arsenic est entièrement retrouvé sous forme d'arsenic méthylé réduit $\text{AsH}_2\text{-CH}_3$, les deux intermédiaires n'apparaissent pas, quatre glutathions réduits sont consommés et deux glutathions oxydés formés, et une molécule de donneur de méthyle est utilisée par atome d'arsenic transformé.

#### 1.3. Toxicité de l'arsenic vis-à-vis du système immunitaire

### Q7
#### Solution

Les titres des tableaux 3b et 3c indiquent tous deux « non intoxiqué ». Compte tenu du protocole du document 3a et des Q7 et Q8, on suppose que le tableau 3b correspond au groupe non intoxiqué et le tableau 3c au groupe intoxiqué.

Sans activateur, le taux de prolifération des lymphocytes B purifiés vaut 1 dans les deux groupes. Après 48 h en présence des activateurs spécifiques des LB, on relève les moyennes suivantes.

- groupe **non intoxiqué** : taux de prolifération $2{,}2 \pm 0{,}1$ ;
- groupe **intoxiqué** : taux de prolifération $2{,}0 \pm 0{,}2$.

Les intervalles indiqués, $[2{,}1\,;\,2{,}3]$ et $[1{,}8\,;\,2{,}2]$, se recouvrent. Dans les deux groupes, les activateurs font donc **environ doubler le nombre de LB**. On n'observe pas de différence nette de réponse à l'activateur.

### Q8
#### Solution

Sans activateur, le taux de prolifération vaut 1 pour les deux types de LT dans les deux groupes. Avec les activateurs spécifiques des LT, les résultats diffèrent selon la population étudiée.

- **lymphocytes T auxiliaires (issus des LT4)** : $4{,}2 \pm 0{,}2$ dans le groupe non intoxiqué contre $1{,}2 \pm 0{,}2$ dans le groupe intoxiqué. Les intervalles $[4{,}0\,;\,4{,}4]$ et $[1{,}0\,;\,1{,}4]$ sont **disjoints** : le taux moyen est divisé par $3{,}5$ et reste proche de 1 chez les individus intoxiqués ;
- **lymphocytes T cytotoxiques (issus des LT8)** : $4{,}5 \pm 0{,}2$ contre $4{,}4 \pm 0{,}1$. Les intervalles se recouvrent. La stimulation est forte et comparable dans les deux groupes.

Parmi les trois populations étudiées, seule la prolifération des **LT auxiliaires** est nettement réduite en présence d'activateurs chez les individus intoxiqués. Celle des LT cytotoxiques et celle des LB (Q7) restent comparables à celles du groupe non intoxiqué.

### Q9
#### Solution

Le document 4 montre que la réponse immunitaire adaptative repose sur un **enchaînement** : un antigène est présenté par une cellule présentatrice d'antigène (CPA) aux LT4, qui prolifèrent et se différencient en LT auxiliaires ; ceux-ci **sécrètent de l'interleukine 2 (IL2)**, qui active à la fois les LT8 et les LB. Les LT8 activés prolifèrent et se différencient en LT cytotoxiques (lyse cellulaire : réponse à médiation cellulaire) ; les LB activés prolifèrent et se différencient en plasmocytes producteurs d'anticorps (réponse à médiation humorale).

Chez les individus intoxiqués, la faible prolifération des LT auxiliaires (Q8) peut réduire la quantité totale d'IL2 sécrétée. D'après le modèle du document 4, les LT8 et les LB reçoivent alors un **signal d'activation plus faible** *in vivo*, même si les LT cytotoxiques et les LB répondent bien aux activateurs en culture (Q7 et Q8).

- **réponse à médiation cellulaire** : moins de LT8 activés, donc moins de LT cytotoxiques et une lyse des cellules infectées diminuée ;
- **réponse à médiation humorale** : moins de LB activés, donc moins de plasmocytes et une production d'anticorps réduite.

L'intoxication à l'arsenic peut ainsi perturber les deux bras de la réponse adaptative par un **défaut en amont**, au niveau des LT4 et de la sécrétion d'IL2.

### Q10
#### Solution

La réponse immunitaire adaptative est affaiblie dans ses deux composantes, cellulaire et humorale (Q9) : l'organisme intoxiqué est en situation d'**immunodépression**. Les microorganismes habituellement non pathogènes, normalement contenus par une réponse adaptative efficace, peuvent alors se multiplier et provoquer des infections : ce sont les **maladies opportunistes** décrites dans le texte introductif. L'augmentation de leur nombre chez les individus exposés à l'arsenic s'explique donc par la baisse des défenses immunitaires adaptatives consécutive à l'inhibition de la prolifération des LT4.

### 2. Modification génétique d'une souche bactérienne d'Escherichia coli pour réaliser un dosage de la pollution des eaux

#### 2.1. Amplification du promoteur pArs par PCR

### Q11
#### Solution

Le document 5 donne les extrémités du fragment à amplifier et les deux amorces. L'**amorce sens** (5′ GGTACATGTTGGTAAAGCCA 3′) est identique à l'extrémité 5′ du brin 1 : elle est donc complémentaire de l'extrémité 3′ du brin 2 et s'y hybride. L'**amorce anti-sens** (5′ TGTTTTTGGCGTCTTCCATG 3′) est le complément inverse de l'extrémité 3′ du brin 1 (CATGGAAGACGCCAAAAACA) : elle s'hybride sur l'extrémité 3′ du brin 1.

```text
                 ┌──────────── 302 pb au total ────────────┐
Brin 1        5′ ─────────────────────────────────────────── 3′
                                         ← 3′ ────────────── 5′  Amorce antisens

Amorce sens   5′ ────────────── 3′ →
Brin 2        3′ ─────────────────────────────────────────── 5′
```

La polymérase (Taq) allonge chaque amorce à partir de son extrémité 3′, dans le sens 5′→3′ : l'amorce sens, fixée sur le brin 2, est prolongée vers la droite ; l'amorce anti-sens, fixée sur le brin 1, est prolongée vers la gauche. Les deux synthèses **convergent** et délimitent une région de **302 paires de bases**, sites d'hybridation inclus. À chaque cycle, chaque produit sert de matrice aux amorces : la région encadrée par le couple d'amorces est amplifiée de façon exponentielle.

On remarque au passage que l'extrémité 5′ du brin 1 du fragment amplifié (GGT**ACATGT**TGGT…) contient le site de restriction PciI (ACATGT) : l'insert amplifié apportera ce site dans le plasmide recombinant (questions 13 à 15).

#### 2.2. Construction du plasmide et transformation de la souche

### Q12
#### Solution

Le plasmide pBArsLuxAB porte le gène **AmpR** de résistance à l'ampicilline. La souche d'*E. coli* utilisée est **sensible** à l'ampicilline : sans plasmide, elle ne peut pas pousser sur un milieu contenant cet antibiotique. Après transformation, la culture sur milieu additionné d'ampicilline **sélectionne les seules bactéries transformées**, c'est-à-dire celles qui ont acquis le plasmide et expriment AmpR ; les bactéries non transformées sont éliminées. Si la souche était déjà résistante, l'ampicilline ne permettrait plus de distinguer les transformants des non-transformants : la sélection serait impossible. La sensibilité initiale est donc **indispensable à cette sélection**. Les deux plasmides, avec ou sans insert, portent AmpR. La résistance seule ne démontre donc pas la présence de pArs.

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

Les tailles lues sur la piste 1 correspondent, à la précision du gel près, aux **deux fragments attendus** en Q13 (6 013 pb et 1 342 pb). Leur somme estimée, environ 7 300 pb, est cohérente avec les 7 355 pb de la carte. Si le vecteur s'était refermé sur lui-même sans intégrer l'insert, la digestion par PciI n'aurait donné qu'une seule bande, comme sur la piste 2. Parmi les deux possibilités envisagées, le nombre **et la taille** des bandes permettent donc de conclure que la colonie étudiée porte le plasmide recombinant pBArsLuxAB contenant **l'insert pArs**.

#### 2.3. Comparaison de la bioluminescence émise par des souches fraîches et par des souches lyophilisées

### Q16
#### Solution

Le document 8 donne la bioluminescence émise en fonction de la concentration en arsenic, pour des bactéries fraîchement ensemencées. Un résultat n'est retenu que si l'intensité lumineuse dépasse **20 U.A.**

Sur la courbe des bactéries fraîches, on lit à 30 µmol·L⁻¹ une intensité légèrement supérieure à 20 U.A. (environ 21 U.A. par interpolation graphique). Elle atteint environ 52 U.A. à 50 µmol·L⁻¹ et 94 U.A. à 80 µmol·L⁻¹.

La courbe est **strictement croissante** entre 30 et 80 µmol·L⁻¹. L'intensité dépasse donc le seuil sur tout l'intervalle. Chaque intensité de cette plage correspond à **une seule concentration dans cet intervalle**, que l'on peut lire sur la courbe d'étalonnage.

Il faut connaître la gamme de concentration de l'échantillon. Au-delà du maximum, vers 100 µmol·L⁻¹, la courbe décroît. Sur le graphique complet, une même intensité peut donc correspondre à deux concentrations, l'une avant et l'autre après le maximum.

### Q17
#### Solution

Sur le même document 8, la courbe des bactéries **lyophilisées** reste très basse : son maximum, atteint vers 50 µmol·L⁻¹, est d'environ **15 U.A.**, et l'intensité demeure **inférieure au seuil de 20 U.A.** sur toute la gamme étudiée, notamment entre 30 et 80 µmol·L⁻¹.

Aucun résultat n'est donc « satisfaisant » avec les bactéries lyophilisées telles quelles : le signal est trop faible pour une mesure fiable. **Il n'est pas possible**, en l'état, d'utiliser ces bactéries lyophilisées pour mesurer la pollution à l'arsenic sur le terrain. Le document 8 ne permet pas d'identifier la cause de la baisse du signal.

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

Dans l'Union européenne, la mise sur le marché d'un organisme génétiquement modifié (OGM) ou sa dissémination dans l'environnement nécessite une **autorisation préalable**. Le document 9 (ministère de la Transition écologique, 22 septembre 2022 ; ministère de l'Agriculture, 3 janvier 2023 ; ministère de l'Enseignement supérieur, 27 juillet 2022) en donne les raisons scientifiques.

**1. Des risques environnementaux établis.** Le document 9 rappelle que la culture non contrôlée d'OGM comporte des risques significatifs. Les plantes génétiquement modifiées « peuvent se croiser avec des variétés sauvages et disséminer leurs gènes de manière incontrôlée dans la nature » : le transgène peut passer dans des populations sauvages et se propager sans maîtrise. Par ailleurs, une plante produisant une protéine insecticide peut affecter non seulement les insectes nuisibles mais aussi « d'autres espèces d'insectes qui joue[nt] un rôle dans l'équilibre écologique global » : l'effet peut donc être **non ciblé** et déséquilibrer les chaînes alimentaires. Ces deux faits — flux de gènes et effets non ciblés — créent une incertitude sur les conséquences à l'échelle des écosystèmes.

**2. Une évaluation au cas par cas, avant toute dissémination.** C'est précisément le rôle de l'autorisation : elle « ne peut être délivrée qu'après une évaluation au cas par cas des risques pour la santé et l'environnement ». Pour les essais au champ de plantes génétiquement modifiées en France, le document 9 précise que l'autorisation requiert une évaluation par l'Agence nationale de sécurité sanitaire de l'alimentation, de l'environnement et du travail (Anses) et l'accord du ministre chargé de l'environnement. Chaque OGM et chaque usage ayant des risques propres, une évaluation individuelle permet d'adapter les mesures de confinement, de prévention et de protection au risque réel, au lieu d'une autorisation générale qui ignorerait les spécificités.

**3. Un suivi après l'autorisation.** Les OGM autorisés sur le marché sont soumis à « une surveillance, une traçabilité et un étiquetage ». La traçabilité permet de retrouver l'origine d'une dissémination et d'organiser un retrait en cas d'effet indésirable ; la surveillance permet de détecter des effets non anticipés ; l'étiquetage informe le public.

**4. Le cas des utilisations confinées.** Si le biocapteur est utilisé en milieu confiné, l'encadrement vise à limiter le risque de dissémination accidentelle. Le document 9 distingue l'agrément de l'installation et la procédure applicable à l'utilisation de l'OGM (autorisation ou déclaration selon le risque). Dans une installation agréée, de nouvelles utilisations confinées de classe 1 peuvent avoir lieu sans nouvelle déclaration.

**Conclusion.** Exiger une demande d'autorisation auprès de l'organisme compétent permet de concilier les apports des biotechnologies — recherche, industrie, santé, et ici la détection de la pollution à l'arsenic — avec la protection de l'environnement. En s'appuyant sur les faits scientifiques (dissémination des gènes, effets non ciblés sur les insectes), l'organisme compétent peut imposer des mesures de protection ou refuser l'autorisation si les risques sont trop importants.

## Bilan

- **Dosage et intoxication (Q1–Q4)** : inversion de la droite d'étalonnage ($x = (A - 0{,}2522)/11{,}795$), prise en compte de la dilution au 1/20ᵉ, équation aux unités $\dfrac{\mu\text{g}\cdot\text{L}^{-1}}{\text{g}\cdot\text{L}^{-1}} = \mu\text{g}\cdot\text{g}^{-1}$. Second prélèvement : $\rho(\text{créatinine}) \approx 1{,}10$ g·L⁻¹, $T \approx 19{,}2$ µg·g⁻¹ ; intoxication persistante après deux mois (seuil 10 µg·g⁻¹), avec régression partielle ($-25\,\%$).
- **Métabolisme hépatique (Q5–Q6)** : réaction 1 = oxydoréduction (oxydation $2\,\text{GSH} \to \text{GSSG} + 2\,\text{H}^+ + 2\,\text{e}^-$ ; réduction $\text{As} + 2\,\text{H}^+ + 2\,\text{e}^- \to \text{AsH}_2$) ; bilan de la voie : $\text{As} + 4\,\text{GSH} + \text{X-CH}_3 \to \text{AsH}_2\text{-CH}_3 + 2\,\text{GSSG} + \text{XH}_2$.
- **Immunité (Q7–Q10)** : en présence des activateurs, seule la prolifération des LT auxiliaires est nettement réduite chez les personnes intoxiquées (1,2 contre 4,2). La baisse attendue de la sécrétion d'IL2 peut affaiblir les réponses à médiation cellulaire (LT cytotoxiques) et humorale (plasmocytes, anticorps), d'où les maladies opportunistes.
- **PCR (Q11)** : amorce sens identique à l'extrémité 5′ du brin 1, amorce anti-sens complémentaire de l'extrémité 3′ du brin 1 ; extensions convergentes délimitant les 302 pb.
- **Clonage et vérification (Q12–Q15)** : AmpR et souche sensible → sélection des transformants ; carte 7 355 pb, sites PciI en 125 et 6 138 → fragments de 6 013 et 1 342 pb ; pBLuxAB à site PciI unique → une bande ; deux bandes aux tailles attendues sur la piste 1 → insert présent.
- **Biocapteur (Q16–Q18)** : bactéries fraîches exploitables de 30 à 80 µmol·L⁻¹ (intensité $> 20$ U.A., courbe strictement croissante) ; bactéries lyophilisées inutilisables en l'état (maximum $\approx 15$ U.A., sous le seuil) ; logigramme : isolement → PCR → purification → insertion → transformation → sélection → vérification → étalonnage.
- **OGM (Q19)** : évaluation des risques environnementaux (flux de gènes, effets non ciblés) avant toute autorisation de dissémination ou de mise sur le marché. La surveillance, la traçabilité et l'étiquetage concernent les OGM mis sur le marché.

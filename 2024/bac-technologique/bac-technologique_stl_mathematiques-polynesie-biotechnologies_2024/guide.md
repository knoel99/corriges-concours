# Bac technologique STL — Mathématiques — Polynésie Biotechnologies 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · DeepSeek V4.1 Flash via Fireworks Nexus High standard

## Présentation du sujet

Épreuve de spécialité du baccalauréat technologique STL, option **Biochimie, Biologie et Biotechnologies** (BBB), session 2024, Polynésie (3 h, calculatrice avec mode examen autorisée). Le fil conducteur est **l'arsenic**, toxique pour l'homme et polluant des eaux, et l'apport des biotechnologies pour en évaluer la contamination : dosage urinaire, étude de la toxicité, puis construction d'une bactérie biocapteur.

**Découpage et notions mobilisées** — dix-neuf questions en deux parties :

- **Partie I — Questionnement scientifique et technologique (Q1–Q18, 2 h 30 indicatives)** :
  1. *Intoxication par l'arsenic* (Q1–Q10) : courbe d'étalonnage et dilution, équation aux unités ; oxydoréduction et bilan de matière du métabolisme hépatique ; prolifération des lymphocytes et réponse immunitaire adaptative.
  2. *Modification génétique d'E. coli* (Q11–Q17) : PCR et orientation des amorces ; plasmide, gène de résistance, transformation, sélection ; carte de restriction, digestion par PciI, électrophorèse ; courbes d'étalonnage de bioluminescence.
  3. *Bilan* (Q18) : logigramme de la démarche.
- **Partie II — Question de synthèse (Q19, 30 min indicatives)** : intérêt de l'autorisation préalable à l'usage d'un OGM, appuyé sur les faits scientifiques environnementaux du document 9.

**Difficulté et gestion du temps** : l'épreuve est **longue et diversifiée** ; les questions de calcul sont peu nombreuses mais faciles à sécuriser (Q1–Q3, Q13), les questions d'interprétation (Q4, Q7–Q10, Q15–Q17) demandent de **comparer des données avec leurs incertitudes** et de **conclure explicitement**. Les questions de biologie moléculaire (Q11–Q15) s'enchaînent : une erreur d'orientation des amorces se répercute peu, mais une lecture fausse de la carte (Q13) contamine Q14–Q15. **Questions abordables à ne pas manquer** : Q1–Q4 (calculs guidés par la droite), Q7–Q8 (lecture de tableaux), Q12 (rôle de l'ampicilline), Q13 (simple soustraction de positions), Q16–Q17 (lecture de courbes et seuil). La synthèse (Q19) se rédige en dernier, en réutilisant les faits du document 9 cités avec leur source.

**Méthode de travail conseillée** : chercher seul chaque question, lire une indication en cas de blocage, réessayer, puis seulement consulter la solution. Les valeurs lues sur les documents 7 et 8 sont des lectures graphiques, à donner à l'unité près.

## Partie I — Questionnement scientifique et technologique

Cette partie enchaîne trois échelles : la molécule et l'individu (dosage, métabolisme, immunité), puis la bactérie et l'ADN (PCR, clonage, biocapteur). **Rappel de cours** : une droite d'étalonnage relie une grandeur mesurée (absorbance) à une concentration ; une dilution au 1/n multiplie la concentration lue par n. Une réaction d'oxydoréduction met en jeu un transfert d'électrons entre un réducteur (qui s'oxyde) et un oxydant (qui se réduit). La réponse immunitaire adaptative repose sur les LT4, dont l'interleukine 2 active les LT8 (médiation cellulaire) et les LB (médiation humorale). La PCR amplifie une région d'ADN encadrée par deux amorces de sens opposés. Un plasmide recombinant s'obtient par insertion d'un fragment dans un vecteur, puis transformation et sélection.

### 1. Intoxication par l'arsenic

#### 1.1. Dosage de l'arsenic dans l'organisme

**Rappel de cours — spectrophotométrie et dilution.** La courbe d'étalonnage est obtenue avec des solutions de concentrations connues ; son équation permet de remonter à la concentration d'un échantillon inconnu à partir de son absorbance. Si l'échantillon a été dilué avant la mesure, il faut multiplier le résultat par le facteur de dilution. Le taux urinaire normalisé rapporte la concentration d'arsenic à celle de la créatinine pour corriger les variations de volume urinaire.

### Q1
> [!INDICATION]
> L'absorbance est la grandeur mesurée ($y$), la concentration la grandeur cherchée ($x$). Inverser l'équation de la droite pour exprimer $x$ en fonction de $y$.

> [!INDICATION]
> Remplacer $y$ par l'absorbance du second prélèvement, $0{,}898$, puis effectuer le calcul sans oublier que $x$ est déjà la concentration de l'urine **diluée**.

#### Solution

La droite d'étalonnage est $y = 11{,}795x + 0{,}2522$, avec $y$ = absorbance à 490 nm et $x$ = concentration en masse de créatinine en g·L⁻¹. Pour le second prélèvement, $A = 0{,}898$ :

$$x = \frac{A - 0{,}2522}{11{,}795}$$

$$x = \frac{0{,}898 - 0{,}2522}{11{,}795} = \frac{0{,}6458}{11{,}795}$$

$$\boxed{\rho(\text{créatinine};\text{urine diluée}) \approx 0{,}0548\ \text{g}\cdot\text{L}^{-1}}$$

Vérification sur le premier prélèvement : $A = 0{,}660$ donne $x \approx 0{,}0346$ g·L⁻¹, soit $0{,}0346 \times 20 = 0{,}691$ g·L⁻¹, en accord avec les $0{,}690$ g·L⁻¹ du tableau. La démarche est donc validée.

> [!METHODE]
> Une courbe d'étalonnage s'utilise toujours dans les deux sens : concentration → absorbance pour vérifier, absorbance → concentration pour doser. Écrire l'équation avant de remplacer évite les erreurs de signe.

> [!PIEGE]
> Ne pas confondre l'absorbance (sans unité) et la concentration (g·L⁻¹) : la droite donne $y$ en fonction de $x$, pas l'inverse. Un oubli du terme constant $0{,}2522$ fausse le résultat d'environ 10 %.

### Q2
> [!INDICATION]
> Le dosage a été réalisé sur une urine diluée au 1/20ᵉ. Que signifie « diluer au 1/20ᵉ » pour la concentration de l'urine d'origine ?

#### Solution

La dilution au 1/20ᵉ signifie qu'un volume d'urine a été complété vingt fois : la concentration de l'urine non diluée est **vingt fois** celle de l'urine diluée.

$$\rho(\text{créatinine};\text{urine}) = 20 \times 0{,}0548$$

$$\boxed{\rho(\text{créatinine};\text{urine}) \approx 1{,}10\ \text{g}\cdot\text{L}^{-1}}$$

Le résultat est donné avec trois chiffres significatifs ($1{,}10$), conformément à la consigne.

> [!PIEGE]
> Diviser au lieu de multiplier est l'erreur classique : une urine **diluée** est **moins** concentrée que l'urine d'origine, donc il faut multiplier par le facteur de dilution pour revenir à l'urine non diluée.

> [!JURY]
> On attend une valeur avec trois chiffres significatifs et l'unité. La cohérence avec la première ligne du tableau (0,690 g·L⁻¹) est un bon contrôle à mentionner.

### Q3
> [!INDICATION]
> Le taux est un rapport de deux concentrations. Écrire d'abord le rapport avec les unités, simplifier les unités, puis seulement remplacer par les valeurs.

> [!INDICATION]
> Les deux concentrations sont exprimées avec le même volume de référence (le litre) : les litres se simplifient et il reste des microgrammes par gramme.

#### Solution

**Équation aux unités** :

$$T(\text{arsenic};\text{urine}) = \frac{\rho(\text{arsenic};\text{urine})}{\rho(\text{créatinine};\text{urine})}$$

soit $\dfrac{\mu\text{g}\cdot\text{L}^{-1}}{\text{g}\cdot\text{L}^{-1}} = \mu\text{g}\cdot\text{g}^{-1}$ : le taux s'exprime en microgrammes d'arsenic par gramme de créatinine.

**Équation aux valeurs numériques** pour le second prélèvement, avec $\rho(\text{arsenic};\text{urine}) = 21{,}0$ µg·L⁻¹ et $\rho(\text{créatinine};\text{urine}) = 1{,}095$ g·L⁻¹ :

$$T(\text{arsenic};\text{urine}) = \frac{21{,}0}{1{,}095}$$

$$\boxed{T(\text{arsenic};\text{urine}) \approx 19{,}2\ \mu\text{g}\cdot\text{g}^{-1}}$$

> [!METHODE]
> L'« équation aux unités » se traite avant le calcul : elle vérifie que le rapport a bien la dimension attendue et évite de se tromper de grandeur au numérateur et au dénominateur.

> [!PIEGE]
> Le sujet écrit $T(\text{créatine};\text{urine})$ : c'est une coquille, le taux demandé est celui de l'**arsenic** rapporté à la créatinine. Ne pas inverser numérateur et dénominateur.

### Q4
> [!INDICATION]
> Comparer les deux taux calculés au seuil physiologique de 10 µg·g⁻¹, puis regarder le **sens** de l'évolution entre les deux prélèvements.

#### Solution

Premier prélèvement : $T = 25{,}5$ µg·g⁻¹. Second prélèvement (deux mois plus tard) : $T \approx 19{,}2$ µg·g⁻¹. Seuil physiologique : $10$ µg·g⁻¹.

**Au bout de deux mois**, le taux reste très supérieur au seuil ($19{,}2 > 10$) : l'individu est **toujours intoxiqué**. Entre les deux prélèvements, le taux a diminué de $25{,}5 - 19{,}2 = 6{,}3$ µg·g⁻¹, soit environ $-25\,\%$ : l'exposition a cessé ou diminué et l'arsenic est progressivement éliminé par voie urinaire, mais l'élimination est incomplète et le taux reste près du double du seuil. L'intoxication **régresse sans être résorbée** ; la surveillance doit être poursuivie.

> [!METHODE]
> Une conclusion d'interprétation comporte deux temps : le **constat** (comparaison chiffrée au seuil) et l'**interprétation** (ce que cela signifie pour l'individu). Les deux sont attendus.

> [!JURY]
> On valorise une conclusion qui distingue « toujours intoxiqué » et « intoxication en diminution » : répondre seulement « oui, intoxiqué » laisse de côté la moitié de la question.

#### 1.2. Métabolisme de l'arsenic dans le foie

**Rappel de cours — oxydoréduction.** Un oxydant capte des électrons et se réduit ; un réducteur cède des électrons et s'oxyde. Une réaction d'oxydoréduction se décompose en deux demi-équations (réduction et oxydation) dont la somme donne l'équation bilan. Les demi-équations s'équilibrent en électrons, en hydrogène et en charge.

### Q5
> [!INDICATION]
> Repérer, dans la réaction 1, quelle espèce est oxydée et quelle espèce est réduite : le glutathion passe de la forme réduite GSH à la forme oxydée GSSG.

> [!INDICATION]
> Écrire la demi-équation de l'oxydation du glutathion, en équilibrant les atomes puis les charges avec des électrons. La comparer à la demi-équation de réduction de l'arsenic pour montrer le transfert d'électrons.

#### Solution

La réaction 1 du document 2 s'écrit :

$$\text{As} + 2\ \text{GSH} \longrightarrow \text{AsH}_2 + \text{GSSG}$$

Le glutathion réduit GSH (fonction thiol) est oxydé en glutathion oxydé GSSG (pont disulfure) ; il cède des électrons, que l'arsenic capte en se réduisant. La **demi-équation d'oxydation** est :

$$2\ \text{GSH} \longrightarrow \text{GSSG} + 2\ \text{H}^+ + 2\ \text{e}^-$$

La demi-équation de réduction de l'arsenic est :

$$\text{As} + 2\ \text{H}^+ + 2\ \text{e}^- \longrightarrow \text{AsH}_2$$

Leur somme redonne la réaction 1 : il y a **transfert de deux électrons** du glutathion vers l'arsenic. La réaction 1 est donc bien une **réaction d'oxydoréduction** : le GSH est le réducteur (il s'oxyde), l'arsenic est l'oxydant (il se réduit).

> [!METHODE]
> Pour montrer qu'une réaction est une oxydoréduction, il suffit d'identifier une espèce qui s'oxyde et une qui se réduit, puis d'écrire au moins une demi-équation avec des électrons. La présence d'électrons dans la demi-équation est la signature du transfert.

> [!PIEGE]
> « Montrer que » ne signifie pas seulement « écrire l'équation » : il faut **expliciter** qui cède et qui capte les électrons, et conclure par les mots « oxydoréduction ». Une demi-équation mal équilibrée en charges ($2\,\text{H}^+$ oubliés) est sanctionnée.

### Q6
> [!INDICATION]
> Additionner les trois réactions du document 2 en laissant de côté les intermédiaires qui apparaissent puis disparaissent (AsH₂ et AsCH₃).

> [!INDICATION]
> Pour le tableau, compter chaque espèce avec un signe : négatif si elle est consommée, positif si elle est produite. Vérifier que la colonne « Bilan » redonne l'équation bilan.

#### Solution

Les réactions 2 et 3 du document 2 s'écrivent :

$$\text{AsH}_2 + \text{X-CH}_3 \longrightarrow \text{AsCH}_3 + \text{XH}_2$$

$$\text{AsCH}_3 + 2\ \text{GSH} \longrightarrow \text{AsH}_2\text{-CH}_3 + \text{GSSG}$$

En additionnant les trois réactions, les intermédiaires $\text{AsH}_2$ et $\text{AsCH}_3$ se simplifient. L'**équation bilan** est :

$$\boxed{\text{As} + 4\ \text{GSH} + \text{X-CH}_3 \longrightarrow \text{AsH}_2\text{-CH}_3 + 2\ \text{GSSG} + \text{XH}_2}$$

**Bilan de matière** (coefficients négatifs = consommé, positifs = produit) :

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

Le bilan est équilibré : tout l'arsenic se retrouve sous forme d'arsenic méthylé réduit $\text{AsH}_2\text{-CH}_3$, les intermédiaires n'apparaissent pas, quatre GSH sont consommés et deux GSSG formés, et une molécule de donneur de méthyle est utilisée par molécule d'arsenic transformée.

> [!METHODE]
> Un bilan de matière se construit colonne par colonne : chaque réaction élémentaire, puis la somme. Les intermédiaires doivent avoir un bilan nul — c'est le contrôle qui détecte une erreur d'addition.

> [!PIEGE]
> Ne pas oublier la **seconde réduction** (réaction 3) : elle consomme aussi deux GSH. S'arrêter à la réaction 1 donnerait deux GSH au lieu de quatre et un seul GSSG au lieu de deux.

#### 1.3. Toxicité de l'arsenic vis-à-vis du système immunitaire

**Rappel de cours — prolifération lymphocytaire.** Les lymphocytes ne se multiplient pas spontanément en culture : il faut un activateur spécifique. Le taux de prolifération est le rapport entre le nombre de cellules après et avant culture ; il vaut 1 sans activateur. Deux moyennes ne sont significativement différentes que si leurs intervalles d'incertitude ne se recouvrent pas.

### Q7
> [!INDICATION]
> Comparer les deux valeurs de prolifération des LB (individu sain et individu intoxiqué) **avec leurs incertitudes** : les intervalles se recouvrent-ils ?

#### Solution

Pour les lymphocytes B purifiés mis en culture avec leurs activateurs spécifiques :

- individu **non intoxiqué** : $2{,}2 \pm 0{,}1$, soit $[2{,}1\,;\,2{,}3]$ ;
- individu **intoxiqué** : $2{,}0 \pm 0{,}2$, soit $[1{,}8\,;\,2{,}2]$.

Les intervalles se recouvrent largement : la différence n'est **pas significative**. L'arsenic ne modifie donc pas la capacité des LB à proliférer en réponse à leurs activateurs spécifiques ; le taux reste voisin de 2 dans les deux cas.

> [!METHODE]
> Comparer deux moyennes biologiques, c'est comparer des **intervalles**, pas des valeurs centrales : « 2,2 contre 2,0 » ne suffit pas à conclure à une différence.

### Q8
> [!INDICATION]
> Reprendre les deux sous-populations de LT et comparer, pour chacune, le taux de l'individu intoxiqué à celui de l'individu sain. Une chute forte et des intervalles disjoints signalent un effet réel.

#### Solution

- **LT auxiliaires (LT4)** : $4{,}2 \pm 0{,}2$ chez le non-intoxiqué contre $1{,}2 \pm 0{,}2$ chez l'intoxiqué. Les intervalles $[4{,}0\,;\,4{,}4]$ et $[1{,}0\,;\,1{,}4]$ sont **disjoints** : la prolifération est fortement diminuée, d'un facteur d'environ $3{,}5$.
- **LT cytotoxiques (LT8)** : $4{,}5 \pm 0{,}2$ contre $4{,}4 \pm 0{,}1$. Les intervalles se recouvrent : **aucune différence significative**.

L'arsenic inhibe donc **spécifiquement la prolifération des LT auxiliaires (LT4)**, sans affecter celle des LT cytotoxiques (LT8) ni celle des LB (Q7). L'effet est sélectif.

> [!PIEGE]
> Ne pas conclure « l'arsenic diminue l'immunité » de façon vague : la question demande **quel type de lymphocytes** est affecté. La réponse attendue est « les LT4 (auxiliaires) uniquement ».

> [!JURY]
> On attend une réponse qui exploite les **deux** lignes de LT et conclut à un effet sélectif. Une réponse qui ne regarde que les LT4 manque la comparaison avec les LT8.

### Q9
> [!INDICATION]
> Suivre la chaîne du document 4 : LT4 → LT auxiliaires → IL2 → activation des LT8 et des LB. Où l'inhibition des LT4 (Q8) agit-elle ?

> [!INDICATION]
> Distinguer les deux bras de la réponse : les LT8 donnent les LT cytotoxiques (médiation cellulaire), les LB donnent les plasmocytes et les anticorps (médiation humorale). Le défaut est en amont, au niveau du signal IL2.

#### Solution

Le document 4 montre que la réponse adaptative repose sur un enchaînement : un antigène est présenté par une CPA aux LT4, qui prolifèrent et se différencient en LT auxiliaires ; ceux-ci **sécrètent de l'IL2**, qui active les LT8 et les LB. Les LT8 activés deviennent des LT cytotoxiques (lyse cellulaire, médiation cellulaire) ; les LB activés deviennent des plasmocytes producteurs d'anticorps (médiation humorale).

Chez l'individu intoxiqué, la prolifération des LT4 est fortement réduite (Q8) : moins de LT auxiliaires, donc **moins d'IL2**. Les LT8 et les LB, dont la prolifération intrinsèque est normale (Q7, Q8), manquent du **signal auxiliaire** nécessaire à leur activation *in vivo* :

- **médiation cellulaire** : moins de LT8 activés, donc moins de LT cytotoxiques et une lyse des cellules infectées réduite ;
- **médiation humorale** : moins de LB activés, donc moins de plasmocytes et une production d'anticorps diminuée.

L'intoxication perturbe ainsi les deux bras de la réponse adaptative par un **défaut en amont**, au niveau des LT4 et de la sécrétion d'IL2.

> [!METHODE]
> Pour expliquer une perturbation immunitaire, remonter la chaîne causale du schéma : le défaut observé (LT4) → le médiateur manquant (IL2) → les conséquences sur chaque population en aval (LT8, LB).

> [!PIEGE]
> Ne pas écrire que l'arsenic détruit directement les LT8 ou les LB : le document 3 montre que leur prolifération est normale. L'effet est **indirect**, via le défaut d'IL2.

### Q10
> [!INDICATION]
> Relier l'affaiblissement des deux réponses adaptatives (Q9) à la définition des maladies opportunistes donnée dans le texte introductif.

#### Solution

La réponse immunitaire adaptative est affaiblie dans ses deux composantes, cellulaire et humorale (Q9) : l'organisme intoxiqué est en situation d'**immunodépression**. Les microorganismes habituellement non pathogènes, normalement contenus par une réponse adaptative efficace, peuvent alors se multiplier et provoquer des infections : ce sont les **maladies opportunistes**. L'augmentation de leur nombre chez les individus exposés à l'arsenic s'explique donc par la baisse des défenses adaptatives consécutive à l'inhibition de la prolifération des LT4.

> [!METHODE]
> Une question « en déduire » attend une **chaîne causale courte** : cause (arsenic) → mécanisme (baisse des LT4 et de l'IL2) → conséquence (immunodépression) → phénomène observé (maladies opportunistes).

### 2. Modification génétique d'une souche bactérienne d'Escherichia coli pour réaliser un dosage de la pollution des eaux

**Rappel de cours — PCR et clonage.** La PCR amplifie une région d'ADN comprise entre deux amorces : chaque amorce est un court oligonucleotide complémentaire d'une extrémité du fragment, et les deux amorces sont orientées en sens opposés, de sorte que la polymérase les prolonge l'une vers l'autre. Un plasmide est un petit ADN circulaire ; il porte une origine de réplication, un gène de résistance (marqueur de sélection) et, ici, les gènes d'intérêt. L'insertion d'un fragment dans un vecteur, puis la transformation d'une bactérie sensible et la sélection sur antibiotique, permettent d'isoler les bactéries recombinantes. Une enzyme de restriction coupe l'ADN à une séquence spécifique ; le nombre de sites détermine le nombre de fragments.

#### 2.1. Amplification du promoteur pArs par PCR

### Q11
> [!INDICATION]
> Comparer chaque amorce aux extrémités des deux brins. L'amorce sens est-elle identique à un brin ou complémentaire ? À quelle extrémité (3′ ou 5′) doit-elle s'hybrider pour que la polymérase prolonge vers l'intérieur du fragment ?

> [!INDICATION]
> Représenter les deux brins antiparallèles, placer chaque amorce sur le brin complémentaire, puis dessiner les flèches d'extension : elles doivent converger et encadrer la région de 302 pb.

#### Solution

Le document 5 donne les extrémités du fragment et les deux amorces.

- L'**amorce sens** (5′ GGTACATGTTGGTAAAGCCA 3′) est **identique à l'extrémité 5′ du brin 1** ; elle est donc complémentaire de l'extrémité **3′ du brin 2** et s'y hybride.
- L'**amorce anti-sens** (5′ TGTTTTTGGCGTCTTCCATG 3′) est le **complément inverse de l'extrémité 3′ du brin 1** (CATGGAAGACGCCAAAAACA) ; elle s'hybride sur l'extrémité **3′ du brin 1**.

```text
Brin 1  5' ─GGTACATGTTGGTAAAGCCA──────── 302 pb ────────CATGGAAGACGCCAAAAACA─ 3'
Brin 2  3' ─CCATGTACAACCATTTCGGT──────── 302 pb ────────GTACCTTCTGCGGTTTTTGT─ 5'
               5' GGTACATGTTGGTAAAGCCA 3'                    3' GTACCTTCTGCGGTTTTTGT 5'
                     ──────────────►                            ◄──────────────
              amorce sens, extension vers la droite    amorce anti-sens, extension vers la gauche
```

La polymérase allonge chaque amorce à partir de son extrémité 3′, dans le sens 5′→3′ : l'amorce sens, fixée sur le brin 2, est prolongée vers la droite ; l'amorce anti-sens, fixée sur le brin 1, est prolongée vers la gauche. Les deux synthèses **convergent** et délimitent exactement la région comprise entre les deux sites d'hybridation, soit les **302 paires de bases** annoncées. À chaque cycle, chaque produit sert de matrice : la région encadrée est amplifiée de façon exponentielle.

On note que l'extrémité 5′ du promoteur (GGT**ACATGT**TGGT…) contient le site PciI (ACATGT) : l'insert apportera ce site dans le plasmide recombinant (Q13–Q15).

> [!METHODE]
> Deux règles suffisent pour orienter des amorces : (1) une amorce s'hybride sur le brin **complémentaire** ; (2) la polymérase prolonge toujours depuis le **3′** de l'amorce. Les flèches d'extension doivent converger.

> [!PIEGE]
> L'amorce anti-sens est souvent écrite « à l'envers » : elle est donnée 5′→3′, mais elle s'hybride antiparallèlement à l'extrémité 3′ du brin 1. Ne pas la placer telle quelle sur le brin 1 dans le même sens.

#### 2.2. Construction du plasmide et transformation de la souche

### Q12
> [!INDICATION]
> Le plasmide porte AmpR. Que se passe-t-il, sur un milieu à l'ampicilline, pour une bactérie qui a acquis le plasmide ? Pour une bactérie qui ne l'a pas acquis ? Quel rôle joue alors la sensibilité initiale de la souche ?

#### Solution

Le plasmide pBArsLuxAB porte le gène **AmpR** de résistance à l'ampicilline. La souche utilisée est **sensible** : sans plasmide, elle ne pousse pas sur un milieu contenant l'antibiotique. Après transformation, la culture sur milieu ampicilline **sélectionne les seules bactéries transformées**, qui ont acquis le plasmide et expriment AmpR ; les non-transformées sont éliminées. Si la souche était déjà résistante, l'ampicilline ne distinguerait plus transformants et non-transformants : la sélection serait impossible. La sensibilité initiale est donc **indispensable au criblage** et fournit un contrôle simple de la réussite de la transformation.

> [!METHODE]
> Un gène de résistance est un **marqueur de sélection** : il ne sert pas à la bactérie dans la nature, mais à l'expérimentateur pour ne garder que les clones d'intérêt.

> [!PIEGE]
> Ne pas confondre « résistance au promoteur » et « résistance à l'antibiotique » : AmpR confère la résistance à l'ampicilline, pas à l'arsenic. Le promoteur pArs, lui, est inductible par l'arsenic.

### Q13
> [!INDICATION]
> Lire sur la carte la taille totale du plasmide et les positions des deux sites PciI. Deux sites sur un cercle délimitent deux arcs : calculer la longueur de chacun.

> [!INDICATION]
> Un fragment est la différence des positions ; l'autre est le complément à la taille totale. Vérifier que la somme des deux fragments égale la taille du plasmide.

#### Solution

La carte du document 6 donne un plasmide recombinant pBArsLuxAB de **7 355 pb**, avec deux sites PciI aux positions **125** et **6 138**. Deux sites coupent le cercle en **deux fragments** :

$$6\,138 - 125 = 6\,013\ \text{pb}$$

$$7\,355 - 6\,013 = 1\,342\ \text{pb}$$

$$\boxed{\text{Deux fragments de } 6\,013\ \text{pb et } 1\,342\ \text{pb}}$$

Contrôle : $6\,013 + 1\,342 = 7\,355$ pb, la taille totale du plasmide.

> [!METHODE]
> Sur une carte circulaire, les positions se lisent dans le sens de numérotation : la taille d'un fragment est la différence des positions, l'autre est la taille totale moins cette différence.

> [!PIEGE]
> Ne pas oublier que la position 0 coïncide avec 7 355 : le second fragment fait le tour de la carte. Une simple soustraction $6\,138 - 125$ ne donne qu'un des deux fragments.

### Q14
> [!INDICATION]
> Combien de sites PciI le vecteur pBLuxAB possède-t-il ? Que fait une enzyme de restriction qui ne coupe qu'une fois un plasmide circulaire ?

#### Solution

Le plasmide pBLuxAB est le vecteur **avant insertion** du promoteur pArs. Il ne possède qu'**un seul site PciI** : le site à la position 6 138 de la carte du recombinant ; le second site (position 125) est apporté par l'extrémité 5′ de l'insert pArs (séquence ACATGT, document 5). Une enzyme qui ne coupe qu'une fois un plasmide circulaire le **linéarise** sans le fragmenter : on obtient un **fragment unique**, de taille égale à celle du plasmide entier, donc **une seule bande** après électrophorèse. C'est ce que montre la piste 2 du document 7, dont la bande unique se situe entre les marqueurs 6 000 et 8 000 pb.

> [!METHODE]
> Nombre de fragments = nombre de sites de restriction sur un plasmide circulaire (un site → une bande, deux sites → deux bandes, etc.). C'est la base de l'analyse de Q15.

### Q15
> [!INDICATION]
> Comparer le nombre de bandes des pistes 1 et 2. Que signifierait une seule bande sur la piste 1 ? Que signifient deux bandes, et à quelles tailles correspondent-elles ?

> [!INDICATION]
> Confronter les tailles lues sur le gel aux fragments calculés en Q13 : la somme des deux bandes de la piste 1 redonne-t-elle la taille du plasmide recombinant ?

#### Solution

L'électrophorégramme du document 7 présente :

- **piste 1** (plasmide extrait de la colonie étudiée) : **deux bandes**, l'une au voisinage de 6 000 pb, l'autre au voisinage de 1 300 pb ;
- **piste 2** (témoin pBLuxAB) : **une seule bande**, entre 6 000 et 8 000 pb.

Les deux bandes de la piste 1 correspondent aux **deux fragments attendus** du recombinant pBArsLuxAB (Q13 : 6 013 pb et 1 342 pb) ; leur somme redonne la taille totale du plasmide (7 355 pb). Si le vecteur s'était refermé sans intégrer l'insert, la digestion n'aurait donné qu'une seule bande, comme sur la piste 2. La présence de **deux bandes** prouve donc que le plasmide extrait contient bien **l'insert pArs** : la colonie étudiée porte le plasmide recombinant pBArsLuxAB.

> [!METHODE]
> Un contrôle de clonage se lit toujours **par comparaison** : témoin (vecteur non recombinant) contre essai (clone candidat). La différence de nombre de bandes est la preuve de l'insertion.

> [!JURY]
> On attend une conclusion explicite : « l'insert est présent » ou « la colonie est recombinante ». Décrire les bandes sans conclure ne suffit pas.

#### 2.3. Comparaison de la bioluminescence émise par des souches fraîches et par des souches lyophilisées

**Rappel de cours — courbe d'étalonnage et seuil.** Une courbe d'étalonnage n'est exploitable que sur un domaine où la réponse est **monotone** (une seule intensité par concentration) et **supérieure au seuil de détection**. Sur un domaine décroissant, une même intensité peut correspondre à deux concentrations : le dosage devient ambigu.

### Q16
> [!INDICATION]
> Repérer sur la courbe des bactéries fraîches la plage de concentrations 30–80 µmol·L⁻¹. L'intensité y dépasse-t-elle le seuil de 20 U.A. ? La courbe y est-elle croissante (donc non ambiguë) ?

#### Solution

Sur la courbe des bactéries fraîches, pour des concentrations comprises entre 30 et 80 µmol·L⁻¹, l'intensité lumineuse est **supérieure au seuil de 20 U.A.** et **croît avec la concentration** : de l'ordre de 20 U.A. à 30 µmol·L⁻¹, environ 52 U.A. à 50 µmol·L⁻¹ et environ 95 U.A. à 80 µmol·L⁻¹. Dans cet intervalle, la courbe est monotone : à chaque concentration correspond **une seule intensité mesurable**, supérieure au seuil. La courbe peut donc servir de **courbe d'étalonnage** et permet de déterminer les concentrations d'arsenic entre 30 et 80 µmol·L⁻¹.

La courbe n'est exploitable que sur sa partie croissante : au-delà d'environ 100 µmol·L⁻¹, l'intensité décroît et une même intensité correspondrait à deux concentrations différentes. La gamme 30–80 se situe heureusement dans la partie croissante.

> [!METHODE]
> Pour justifier qu'un dosage est possible sur un intervalle, deux conditions : réponse **au-dessus du seuil** et **monotone** sur l'intervalle. Les deux doivent être explicitement vérifiées.

> [!PIEGE]
> Ne pas se contenter de « la courbe monte » : il faut aussi vérifier le **seuil de 20 U.A.**, critère imposé par le sujet.

### Q17
> [!INDICATION]
> Lire le maximum de la courbe des bactéries lyophilisées et le comparer au seuil de 20 U.A. Que vaut-il dans la gamme 30–80 µmol·L⁻¹ ?

#### Solution

Sur le document 8, la courbe des bactéries **lyophilisées** reste très basse : son maximum, vers 50 µmol·L⁻¹, est d'environ **15 U.A.**, et l'intensité demeure **inférieure au seuil de 20 U.A.** sur toute la gamme étudiée, notamment entre 30 et 80 µmol·L⁻¹.

Aucun résultat n'est donc « satisfaisant » avec les bactéries lyophilisées telles quelles : le signal est trop faible pour une mesure fiable. **Il n'est pas possible**, en l'état, d'utiliser ces bactéries pour mesurer la pollution à l'arsenic sur le terrain. La lyophilisation et la revivification (30 min) altèrent probablement la viabilité ou l'activité des bactéries ; il faudrait améliorer le protocole (densité bactérienne, durée de revivification ou d'incubation) et refaire une courbe d'étalonnage avant tout usage de terrain.

> [!METHODE]
> Une question « expliquer s'il est possible » attend un **verdict** (oui/non), **justifié par la comparaison au seuil**, puis éventuellement une piste d'amélioration.

> [!JURY]
> On attend une réponse argumentée à partir du **critère chiffré** du sujet (20 U.A.), pas une impression générale sur la lyophilisation.

### 3. Bilan

### Q18
> [!INDICATION]
> Reprendre dans l'ordre les étapes de la partie 2 : isolement de la souche, PCR, purification, insertion, transformation, sélection, vérification, étalonnage. Chaque étape est une boîte reliée à la suivante par une flèche.

> [!INDICATION]
> Le logigramme doit faire apparaître le **résultat final** (souche émettant de la bioluminescence en réponse à l'arsenic) et, si possible, les contrôles (sélection à l'ampicilline, digestion PciI).

#### Solution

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

> [!METHODE]
> Un logigramme se construit en **verbes d'action** (isoler, amplifier, insérer, transformer, sélectionner, vérifier), chaque étape produisant un objet identifiable (fragment, plasmide, clone).

## Partie II — Question de synthèse

**Rappel de cours — réglementation des OGM.** L'usage d'un OGM est encadré : autorisation ou déclaration préalable, évaluation au cas par cas des risques pour la santé et l'environnement, puis surveillance, traçabilité et étiquetage. Les risques environnementaux documentés sont la dissémination des transgènes par croisement avec des variétés sauvages et les effets non ciblés sur des espèces utiles à l'équilibre écologique.

### Q19
> [!INDICATION]
> Partir des **faits scientifiques** du document 9 : quels risques environnementaux précis sont décrits ? Relier chacun à la nécessité d'une évaluation préalable.

> [!INDICATION]
> Distinguer trois temps de la régulation : l'évaluation **avant** l'autorisation (au cas par cas), l'autorisation elle-même, puis le **suivi** (surveillance, traçabilité, étiquetage). Terminer par le cas de l'usage confiné du biocapteur.

#### Solution

L'utilisation d'un OGM est soumise, en France et dans l'Union européenne, à une **autorisation ou une déclaration préalable** auprès d'une agence nationale ou européenne. Le document 9 (ministère de la Transition écologique, 22 septembre 2022 ; ministère de l'Agriculture, 3 janvier 2023 ; ministère de l'Enseignement supérieur, 27 juillet 2022) en donne les raisons scientifiques.

**1. Des risques environnementaux établis.** Le document 9 rappelle que la culture non contrôlée d'OGM comporte des risques significatifs. Les plantes génétiquement modifiées « peuvent se croiser avec des variétés sauvages et disséminer leurs gènes de manière incontrôlée dans la nature » : le transgène peut passer dans des populations sauvages et se propager sans maîtrise. Une plante produisant une protéine insecticide peut aussi affecter non seulement les insectes nuisibles mais « d'autres espèces d'insectes qui joue[nt] un rôle dans l'équilibre écologique global » : l'effet peut être **non ciblé** et déséquilibrer les chaînes alimentaires. Ces deux faits — flux de gènes et effets non ciblés — créent une incertitude sur les conséquences à l'échelle des écosystèmes.

**2. Une évaluation au cas par cas, avant toute dissémination.** C'est le rôle de l'autorisation : elle « ne peut être délivrée qu'après une évaluation au cas par cas des risques pour la santé et l'environnement ». L'expertise est confiée à l'Agence nationale de sécurité sanitaire de l'alimentation, de l'environnement et du travail (Anses), avec l'accord du ministre chargé de l'environnement. Chaque OGM et chaque usage ayant des risques propres, une évaluation individuelle permet d'adapter les mesures de confinement et de protection au risque réel, au lieu d'une autorisation générale qui ignorerait les spécificités.

**3. Un suivi après l'autorisation.** Les OGM autorisés sont soumis à « une surveillance, une traçabilité et un étiquetage ». La traçabilité permet de retrouver l'origine d'une dissémination et d'organiser un retrait en cas d'effet indésirable ; la surveillance permet de détecter des effets non anticipés ; l'étiquetage informe le public. Pour les utilisations confinées, comme la bactérie biocapteur du sujet, une autorisation ou une déclaration selon la classe de risque garantit le confinement et protège les travailleurs et l'environnement.

**Conclusion.** Imposer une autorisation préalable à l'organisme compétent permet de concilier les apports des biotechnologies — recherche, industrie, santé, et ici la détection de la pollution à l'arsenic — avec la protection de l'environnement. En s'appuyant sur les faits scientifiques (dissémination des gènes, effets non ciblés sur les insectes), elle applique le **principe de précaution** : évaluer les risques avant de disséminer, puis surveiller et tracer après l'autorisation.

> [!METHODE]
> Une question de synthèse s'organise en **idées** (risques → évaluation → suivi), chacune appuyée sur un fait du document cité avec sa source. La conclusion répond à la question posée (« l'intérêt ») en une ou deux phrases.

> [!PIEGE]
> Ne pas confondre risques **sanitaires** et **environnementaux** : la question porte explicitement sur les faits liés à l'environnement (flux de gènes, effets non ciblés). Le document indique d'ailleurs que la consommation d'OGM n'a pas provoqué d'effets indésirables connus sur la santé humaine : ce n'est pas l'argument attendu.

> [!JURY]
> On valorise une synthèse **organisée** (idées clairement séparées), qui cite les faits du document avec leur source et qui conclut sur l'intérêt de la procédure. Une simple liste de risques, sans lien avec l'autorisation, ne répond pas à la question.

## Bilan

**Méthodes à retenir** :

- **Courbe d'étalonnage et dilution** (Q1–Q4) : inverser la droite ($x = (y - b)/a$), multiplier par le facteur de dilution, écrire l'équation aux unités avant le calcul. Le taux normalisé se compare au seuil physiologique pour conclure à l'intoxication et à son évolution.
- **Oxydoréduction et bilan de matière** (Q5–Q6) : identifier l'espèce oxydée (GSH → GSSG) et l'espèce réduite (As → AsH₂), écrire les demi-équations avec électrons, additionner les réactions en éliminant les intermédiaires, présenter le bilan en tableau signé.
- **Interprétation de données biologiques** (Q7–Q10) : comparer des moyennes **avec leurs intervalles**, conclure à un effet sélectif, puis remonter la chaîne causale du schéma immunitaire (LT4 → IL2 → LT8 et LB).
- **PCR** (Q11) : une amorce s'hybride sur le brin complémentaire et est prolongée depuis son extrémité 3′ ; les extensions des deux amorces convergent et délimitent l'amplicon.
- **Clonage et vérification** (Q12–Q15) : marqueur de sélection (AmpR) et souche sensible ; sur une carte circulaire, deux sites de restriction donnent deux fragments dont la somme égale la taille totale ; une seule bande = vecteur non recombinant, deux bandes = insert présent.
- **Courbes de bioluminescence** (Q16–Q17) : un dosage n'est possible que si la réponse dépasse le seuil et est monotone ; la courbe des bactéries fraîches convient de 30 à 80 µmol·L⁻¹, celle des lyophilisées reste sous le seuil.
- **Réglementation des OGM** (Q19) : autorisation préalable, évaluation au cas par cas, puis surveillance, traçabilité et étiquetage, justifiées par les risques environnementaux.

**Prérequis à revoir** : exploitation d'une courbe d'étalonnage et calcul de dilution ; demi-équations d'oxydoréduction ; réponse immunitaire adaptative et rôle de l'IL2 ; PCR (amorces, orientation, polymérase) ; plasmides, transformation et sélection ; enzymes de restriction et électrophorèse ; lecture de courbes et seuil de détection ; réglementation des OGM.

**Questions classiques transposables** : inversion d'une droite d'étalonnage avec dilution (Q1–Q3) ; identification d'une oxydoréduction par demi-équations (Q5) ; bilan de matière d'une voie métabolique (Q6) ; comparaison de proliférations avec incertitudes (Q7–Q8) ; orientation d'amorces de PCR (Q11) ; calcul de fragments de restriction sur une carte circulaire (Q13) ; lecture d'un électrophorégramme de clonage (Q15) ; justification d'une gamme de dosage par seuil et monotonie (Q16–Q17) ; synthèse argumentée sur la réglementation des OGM (Q19).

# Bac technologique STL — Épreuves écrites de spécialité hors mathématiques — 23-TL3BME1 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · Claude Opus 5.5 Max standard

## Présentation du sujet

Épreuve de spécialité Biochimie-Biologie-Biotechnologies du baccalauréat technologique STL, session 2023 (23-TL3BME1, durée 3 h, calculatrice autorisée). Le sujet, « Valorisation de déchets agricoles par un microorganisme génétiquement modifié », suit la mise au point d'un procédé bio-industriel de production de **L-valine** par une souche de *Corynebacterium glutamicum* génétiquement modifiée (notée C. glutamicum GM).

Dix-sept questions, notées par compétences (C1 analyser 4 pts, C2 calculer 2 pts, C3 interpréter 5 pts, C4 argumenter 3 pts, C5 synthèse 5 pts, C6 communication 1 pt), réparties en deux parties :

- **Partie I (Q1–Q16)** — construction de la souche GM par génie génétique (plasmide recombiné, clonage, enzymes de restriction et ligase), sélection des clones recombinés (résistance à la kanamycine et criblage blanc/bleu au X-gal), suivi de croissance par turbidimétrie (vitesse spécifique µexpo, temps de génération G) et de la production de L-valine, puis métabolisme comparé des voies de dégradation du glucose et du xylose ;
- **Partie II (Q17)** — question de synthèse sur la démarche d'analyse des risques des plantes génétiquement modifiées.

**Limite de la source** : le document 4 (courbes de croissance et cinétiques de production) est une image. Les valeurs de µexpo, de G et des productions de L-valine sont des lectures graphiques, signalées comme telles et détaillées dans la revue.

## Partie I — Questionnement scientifique et technologique

### 1. Construction et sélection de C. glutamicum GM

### Q1
#### Solution

D'après le document 1 et sa légende, les deux plasmides possèdent en commun quatre éléments : **l'origine de réplication `ori`, le gène de résistance à la kanamycine `KmR`, le gène `lacZ` (codant la β-galactosidase) et le gène `rep`** (protéine initiatrice de la réplication).

Le plasmide recombiné pECKB possède trois gènes absents de pECKA, insérés au site BamHI : **`ilvC`, `ilvN` et `ilvB`**. Ces trois gènes constituent l'insert.

### Q2
#### Solution

L'insert est ajouté au plasmide pECKA ouvert pour donner pECKB : sa taille est la différence des tailles des deux plasmides.

$$\text{taille de l'insert} = 11\,100 - 5\,347$$

$$\boxed{\text{taille de l'insert} = 5\,753\ \text{pb}}$$

### Q3
#### Solution

Document 2.

**Enzyme 1 = enzyme de restriction (BamHI)** : elle ouvre le plasmide pECKA en le coupant au niveau de son site de restriction BamHI, générant des extrémités compatibles avec celles de l'insert.

**Enzyme 2 = ADN ligase** : elle soude l'insert et le plasmide ouvert en catalysant la formation des liaisons phosphodiester, refermant le plasmide recombiné pECKB.

### Q4
#### Solution

Le site BamHI, utilisé pour ouvrir le plasmide et y ligaturer l'insert, est situé **à l'intérieur du gène `lacZ`** (document 1). L'insertion des gènes `ilv` interrompt donc la séquence codante de `lacZ` : le gène est inactivé (inactivation insertionnelle) et ne code plus une β-galactosidase fonctionnelle.

### Q5
#### Solution

Le milieu de culture contient de la kanamycine. Les bactéries non transformées n'ont reçu aucun plasmide, donc ne possèdent pas le gène `KmR` : or *C. glutamicum* est naturellement sensible à la kanamycine (document 2). Privées de résistance, **elles sont tuées par l'antibiotique et ne forment pas de colonies**. Seules les bactéries ayant reçu un plasmide (pECKA ou pECKB), porteur de `KmR`, peuvent croître.

### Q6
#### Solution

Un gène `lacZ` fonctionnel code une β-galactosidase active. D'après le document 3, cette enzyme hydrolyse le X-gal (incolore) en galactose (incolore) et en 5,5'-dibromo-4,4'-dichloro-indigo, composé de **coloration bleue**. Les bactéries à `lacZ` fonctionnel accumulent ce produit bleu : **leurs colonies sont bleues**.

### Q7
#### Solution

Chez C. glutamicum GM (plasmide recombiné pECKB), le gène `lacZ` est inactivé (Q4) : la β-galactosidase n'est pas produite, le X-gal n'est pas hydrolysé, aucun composé bleu ne se forme. **Les colonies à sélectionner sont donc blanches (incolores)** — tout en étant résistantes à la kanamycine.

### 2. Suivi de croissance de C. glutamicum

### Q8
#### Solution

Pendant la phase exponentielle, $\ln D$ varie linéairement avec le temps. La démarche :

- repérer, sur la courbe $\ln D = f(t)$ de C. glutamicum GM, le domaine où les points sont alignés (phase exponentielle) ;
- choisir deux points $(t_1,\ \ln D_1)$ et $(t_2,\ \ln D_2)$ de ce segment de droite ;
- calculer la pente de la droite, qui est µexpo : $\mu_{\text{expo}} = \dfrac{\ln D_2 - \ln D_1}{t_2 - t_1}$.

### Q9
#### Solution

Lecture graphique sur la phase exponentielle de la courbe GM (document 4), par exemple $t_1 = 5$ h, $\ln D_1 \approx 0{,}7$ et $t_2 = 10$ h, $\ln D_2 \approx 3{,}0$ :

$$\mu_{\text{expo}} = \frac{3{,}0 - 0{,}7}{10 - 5}$$

$$\boxed{\mu_{\text{expo}} \approx 0{,}46\ \text{h}^{-1}}$$

Temps de génération :

$$G = \frac{\ln 2}{\mu_{\text{expo}}} = \frac{0{,}693}{0{,}46}$$

$$\boxed{G \approx 1{,}5\ \text{h}}$$

### Q10
#### Solution

Le temps de génération de la souche GM ($G \approx 1{,}5$ h) est **comparable** à celui de la souche non modifiée (1,55 h ± 0,05 h). **La modification génétique n'influe pas (ou très peu) sur la croissance** de la bactérie : la souche GM se multiplie aussi vite que la souche d'origine et reste donc exploitable pour une production industrielle.

### Q11
#### Solution

D'après le document 4, pour les deux souches le dosage de L-valine dans le milieu montre que l'acide aminé est produit lorsque les bactéries se multiplient activement : la production a lieu **pendant la phase exponentielle de croissance** (le débit de production est maximal vers la fin de cette phase).

### Q12
#### Solution

À croissance comparable (Q10), la souche GM produit nettement plus de L-valine. Lecture graphique (document 4) : le débit de production maximal de la souche GM (≈ 30 g·L⁻¹·h⁻¹) est environ **six fois supérieur** à celui de la souche non modifiée (≈ 5 g·L⁻¹·h⁻¹).

La modification génétique multiplie donc la quantité de L-valine produite sans ralentir la croissance : **elle présente un intérêt économique majeur** pour les industriels, qui obtiennent beaucoup plus de produit pour une même durée et un même volume de culture.

### 3. Synthèse de L-valine et valorisation des déchets végétaux

### Q13
#### Solution

Document 5. On suit chaque voie du substrat jusqu'au pyruvate en comptant l'ATP et les coenzymes échangés, et en contrôlant le nombre d'atomes de carbone.

**Voie B (glucose, 6C)** — deux ATP consommés en amont (glucose → glucose-6-P, puis fructose-6-P → fructose-1,6-diP), quatre ATP et deux NADH,H⁺ produits en aval (deux trioses) :

$$1\ \text{glucose} \longrightarrow 2\ \text{pyruvate} + 2\ \text{ATP} + 2\ (\text{NADH,H}^{+})$$

**Voie A (xylose, 5C)** — le xylulose-5-P (5C) est scindé par la phosphocétolase en acétyl-P (2C) et glycéraldéhyde-3-P (3C) ; seul le fragment 3C rejoint le pyruvate. Un ATP consommé (xylulose → xylulose-5-P), deux ATP et deux NADH,H⁺ produits :

$$1\ \text{xylose} \longrightarrow 1\ \text{pyruvate} + 1\ \text{acétyl-P} + 1\ \text{ATP} + 2\ (\text{NADH,H}^{+})$$

### Q14
#### Solution

Par mole de xylose (voie A), le bilan net est de 1 ATP (phosphorylation liée au substrat) et de 2 NADH,H⁺. Chaque NADH,H⁺ fournit 3 ATP :

$$n(\text{ATP}) = 1 + 2 \times 3$$

$$\boxed{n(\text{ATP}) = 7\ \text{mol d'ATP par mole de xylose}}$$

### Q15
#### Solution

En présence de xylose, la souche GM ne peut pas réaliser la réaction 1 (glucose → glucose-6-P, document 5) : elle **n'utilise que la voie A, celle du xylose**. Or les déchets végétaux (hémicellulose) sont riches en xylose. La souche GM dégrade donc ce xylose pour produire son énergie (ATP) et le pyruvate, précurseur de la L-valine.

Intérêt : la production n'exige plus de glucose, substrat coûteux et en concurrence avec les besoins alimentaires ; elle **valorise un déchet agricole abondant et bon marché**, s'inscrivant en outre dans une stratégie de dépollution.

### 4. Bilan

### Q16
#### Solution

| Caractéristique | C. glutamicum (non modifiée) | C. glutamicum GM |
|---|---|---|
| Plasmide | aucun / pECKA | pECKB recombiné (insert `ilvC`, `ilvN`, `ilvB`) |
| Gène `lacZ` | fonctionnel | inactivé (interrompu par l'insert) |
| β-galactosidase | produite | non produite |
| Couleur des colonies (milieu X-gal) | bleues | blanches |
| Résistance à la kanamycine | non (sauf si transformée) | oui (`KmR`) |
| Acides aminés issus du pyruvate | L-valine **et** L-isoleucine | L-valine surproduite |
| Production de L-valine | faible (≈ 5 g·L⁻¹·h⁻¹) | élevée (≈ 30 g·L⁻¹·h⁻¹) |
| Temps de génération G | 1,55 h ± 0,05 h | ≈ 1,5 h (comparable) |
| Réaction 1 (glucose → glucose-6-P) | réalisée | bloquée en présence de xylose |
| Substrat dégradé | glucose (voie B) et xylose (voie A) | xylose seul (voie A) |

## Partie II — Question de synthèse

### Q17
#### Solution

*Une démarche d'analyse des risques appliquée aux plantes génétiquement modifiées.*

La prévention des risques liés aux plantes GM comporte deux temps (document 6) : une **analyse a priori des risques**, puis la **mise en place de mesures de prévention**. L'analyse consiste à observer la situation de culture et à y repérer les dangers, les cibles exposées et les modes d'exposition.

**Identifier les dangers** (propriétés intrinsèques de la plante GM). Le document 6 en cite trois : la dissémination incontrôlée des transgènes — une plante GM tolérante à un herbicide peut transmettre cette tolérance à des plantes sauvages apparentées ; la toxicité d'une protéine insecticide pour des insectes non cibles, pourtant utiles à l'équilibre écologique (prédateurs de parasites) ; l'apparition de résistances chez les insectes cibles en cas d'usage continu.

**Repérer les situations exposantes et les cibles.** La culture en plein champ, près de variétés sauvages ou de milieux naturels, expose les plantes sauvages apparentées, les insectes non cibles et, plus largement, l'écosystème (biodiversité).

**Identifier les événements déclencheurs.** La pollinisation croisée avec les espèces sauvages, l'ingestion du pollen ou des tissus GM par des insectes non cibles, la pression de sélection exercée en continu par la protéine insecticide.

**Évaluer les atteintes possibles.** Perte de biodiversité, déséquilibre écologique (disparition d'insectes auxiliaires), perte d'efficacité de l'insecticide par apparition de résistances.

**Proposer des mesures de prévention.** Classer l'organisme GM selon son groupe de risque ; isoler les cultures (distances de sécurité, zones tampons) pour limiter le flux de gènes ; surveiller les populations sauvages et les insectes non cibles ; alterner les cultures pour retarder les résistances ; privilégier, quand c'est possible, une utilisation confinée.

Appliquée aux plantes GM, la démarche d'analyse des risques enchaîne donc : danger → situation exposante → événement déclencheur → atteinte à l'environnement, et débouche sur des mesures de confinement et de surveillance adaptées.

## Bilan

- **Génie génétique (Q1–Q7)** : le plasmide recombiné pECKB porte l'insert `ilvC`/`ilvN`/`ilvB` au site BamHI, situé dans `lacZ`. La sélection combine deux marqueurs : la résistance à la kanamycine (`KmR`) élimine les bactéries non transformées, et l'inactivation de `lacZ` (criblage blanc/bleu au X-gal) distingue les recombinées (colonies blanches) des non-recombinées (bleues).
- **Croissance et production (Q8–Q12)** : µexpo est la pente de $\ln D = f(t)$ en phase exponentielle, et $G = \ln 2 / \mu_{\text{expo}}$ ; la modification ne change pas le temps de génération (≈ 1,5 h) mais multiplie par ≈ 6 la production de L-valine.
- **Métabolisme (Q13–Q15)** : voie B (glucose) → 2 pyruvate, 2 ATP, 2 NADH,H⁺ ; voie A (xylose) → 1 pyruvate, 1 ATP, 2 NADH,H⁺, soit 7 ATP par mole de xylose ; incapable d'amorcer le glucose, la souche GM valorise le xylose des déchets végétaux.
- **Analyse des risques (Q17)** : danger → situation exposante → événement déclencheur → atteinte, puis mesures de prévention (confinement, distances d'isolement, surveillance).
- **Limites** : les valeurs de µexpo, de G et des productions de L-valine sont des lectures du document 4 (image), détaillées dans la revue.

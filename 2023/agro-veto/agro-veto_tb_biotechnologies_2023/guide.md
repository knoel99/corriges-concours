# Agro-Véto TB — Biotechnologies 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 05/12/2026 | — |

Édition partielle. Douze questions traitées sur vingt-sept, Q1, Q13, Q14 et Q16 à Q24.

## Q1 — Structure des anticorps et intérêt des nanocorps

> [!INDICATION]
> Combien de chaînes faut-il pour former un seul site de reconnaissance dans chacune des trois colonnes ?

| Propriété | Anticorps humain conventionnel | Anticorps d’alpaga à chaînes lourdes seules | Nanocorps isolé |
|---|---|---|---|
| Chaînes | Deux chaînes lourdes et deux légères | Deux chaînes lourdes, sans chaîne légère | Un domaine variable VHH |
| Reconnaissance d’un antigène | Un domaine VH associé à un VL par site | Un VHH par site | Un site porté par le VHH |
| Nombre de sites par molécule représentée | Deux | Deux | Un |
| Partie constante | Présente, avec une région Fc | Présente sur les chaînes lourdes | Absente |

Les alpagas possèdent aussi des anticorps conventionnels. Le nanocorps conserve une reconnaissance spécifique dans un domaine de petite taille. Son encombrement réduit peut faciliter l’accès à une région peu accessible à un anticorps entier. La reconnaissance d’un antigène ne suffit toutefois pas à démontrer l’efficacité thérapeutique chez une personne.

## Q13 — Principe de la SDS-PAGE

> [!INDICATION]
> Identifiez séparément le rôle du détergent, celui du champ électrique et celui du gel.

Le SDS déplie les protéines et leur confère une charge négative globalement proportionnelle à leur masse. Sous un champ électrique, les polypeptides migrent vers l’anode au travers du gel de polyacrylamide. Les pores du gel freinent davantage les grosses molécules. Après révélation, la distance de migration d’une bande se compare à celle de protéines étalons pour estimer sa masse moléculaire apparente.

## Q14 — Effet des conditions réductrices

> [!INDICATION]
> Une liaison entre deux chaînes et une liaison au sein d’une chaîne ont-elles la même conséquence sur le nombre de bandes ?

Un agent réducteur peut rompre des ponts disulfure. Si un pont relie plusieurs chaînes, celles-ci peuvent se séparer et migrer à des masses apparentes plus faibles. Un pont interne peut aussi modifier la compacité de la protéine et sa migration. La différence de position d’une bande appuie une hypothèse sur ces liaisons, sans déterminer à elle seule chaque liaison présente.

## Q16 — Lecture d’un ELISA indirect positif

> [!INDICATION]
> Partez de la surface de la plaque. À quel élément la molécule qui produit la couleur est-elle attachée ?

Au fond de la cupule, l’antigène immobilisé reconnaît un anticorps du sérum d’alpaga. Un second anticorps, produit chez la chèvre et dirigé contre les immunoglobulines d’alpaga, porte la phosphatase alcaline (PAL). La formation d’un produit coloré révèle l’enzyme restée associée au support après lavage.

![Figure 1 — Ordre des liaisons et origine de la couleur dans le dosage indirect.](figures/elisa-indirect.svg)

## Q17 — Signal avant immunisation

> [!INDICATION]
> Un puits peut garder du conjugué même sans reconnaissance spécifique. Quelle conséquence cela a-t-il sur le signal initial ?

Une fraction du sérum ou du conjugué peut adhérer à la surface de façon non spécifique. De faibles réactions croisées sont aussi possibles. Une petite absorbance initiale ne constitue donc pas une preuve d’immunisation antérieure. La comparaison avec des témoins permet d’en apprécier l’importance.

## Q18 — Distinguer et réduire le bruit de fond

> [!INDICATION]
> Associez chaque modification envisagée à une cause précise. Quel témoin vous permet de la tester ?

Si le secondaire est retenu sur des sites libres, une saturation plus complète de la surface réduit cette fixation parasite. Si du conjugué libre demeure dans les puits, un lavage plus efficace réduit le signal résiduel. Un témoin sans sérum, soumis à la même révélation, permet de vérifier la part du signal liée au secondaire ou au support. Soustraire un blanc corrige une valeur lue sans éliminer la cause de ce bruit.

## Q19 — Relation entre absorbance et anticorps recherchés

> [!INDICATION]
> Reconstituez la chaîne qui relie anticorps fixé, enzyme retenue et coloration.

Dans la plage de réponse du dosage, davantage d’anticorps spécifiques retenus signifie davantage de conjugué enzymatique fixé. À durée et conditions de révélation égales, davantage de produit coloré se forme. L’absorbance augmente donc avec la quantité d’anticorps recherchés. La relation devient peu informative si les sites de fixation sont saturés ou si le substrat est épuisé. Pour en tirer une concentration, il faudrait un étalonnage approprié.

## Q20 — Rôle de la solution d’arrêt

> [!INDICATION]
> Le mot « alcaline » signifie-t-il que l’enzyme garde son activité à tout pH basique ?

Une solution fortement basique porte le milieu au-delà de la plage de pH dans laquelle la phosphatase conserve son activité. L’ionisation de certains groupements et la structure fonctionnelle de l’enzyme sont modifiées. L’accumulation enzymatique du produit s’arrête. Le produit est alors sous sa forme jaune déprotonée, favorable à la lecture.

## Q21 — Choix d’un temps commun

> [!INDICATION]
> Tracez mentalement deux courbes de progression à deux concentrations d’enzyme. À quel moment leur comparaison reste-t-elle interprétable ?

À un même instant de la phase où le produit apparaît à vitesse approximativement constante, la quantité formée dépend de la quantité d’enzyme retenue. Un arrêt trop précoce donne un signal proche du bruit de lecture. Un arrêt trop tardif risque de rapprocher des échantillons différents d’un même plateau. Les 120 secondes fixent un point de comparaison reproductible. Vérifier la linéarité d’une courbe de progression sur cet intervalle permettrait d’éprouver ce choix.

## Q22 — Longueur d’onde de lecture

> [!INDICATION]
> Regardez à la fois le signal utile et l’absorbance du substrat restant.

À 405 nm, le produit coloré absorbe fortement et le substrat contribue peu au signal. Pour un même trajet optique, une petite variation de concentration du produit donne donc une variation d’absorbance mesurable sur un fond faible. Il faut comparer les deux spectres pour justifier la sensibilité du dosage.

## Q23 — Ce que mesure le FRET

> [!INDICATION]
> Quel fluorophore reçoit la lumière d’excitation et lequel émet le signal suivi ?

L’excitation du donneur peut transférer de l’énergie à un fluorophore accepteur proche par résonance, sans émission préalable d’un photon entre les deux. L’accepteur émet alors de la lumière. Une émission de l’accepteur après excitation du donneur, corrigée des signaux directs, renseigne sur une proximité à l’échelle de quelques nanomètres. La mesure dépend aussi de la géométrie des marqueurs.

## Q24 — Choix d’un couple de fluorophores

> [!INDICATION]
> Comparez émission et absorption de deux molécules différentes sur une même échelle de longueur d’onde.

Il faut un recouvrement entre le spectre d’émission du donneur et le spectre d’absorption de l’accepteur. Dans le document 10, une partie de l’émission du DyLight 488 recouvre l’absorption du DyLight 594. Avec le DyLight 755, l’absorption est décalée beaucoup plus loin dans le rouge et le recouvrement est négligeable. Comparer les bandes entières explique pourquoi l’égalité exacte de deux longueurs d’onde maximales n’est pas requise.

> [!JURY]
> En Q19, le jury demande de relier la couleur à la quantité de protéine recherchée. Une loi d’absorption seule relie le signal au produit coloré et laisse inexpliquée l’étape immunologique.

## Références

[Sujet officiel](https://concours-agro-veto.fr/sites/default/files/media/2025-10/atb_sp_0323_biotech.pdf) · [Rapport du jury TB 2023](https://concours-agro-veto.fr/sites/default/files/media/2025-10/rapport_btk_a-tb_2023_pub.pdf)

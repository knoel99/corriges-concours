# Agro-Véto TB — Biotechnologies 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

## Périmètre

22 éléments entièrement traités sur 27. Questions non traitées : Q1, Q2, Q3, Q7, Q8.

## Aborder le sujet

Dans les documents d’enzymologie, identifiez d’abord ce qui rend le substrat ou le produit détectable. Pour le dernier tableau, vérifiez toujours si le rendement est calculé par étape ou depuis le départ.

## I — Régulation et activité de production

### Q4 — Unité de transcription

> [!INDICATION]
> Reliez promoteur commun, ARN et régulation.

#### Solution

Un opéron regroupe plusieurs gènes sous le contrôle d’un même promoteur et de séquences régulatrices communes. Leur transcription donne en général un ARN polycistronique. L’expression coordonnée de protéines participant à la même fonction permet d’adapter ensemble leurs quantités à la situation cellulaire.

### Q5 — Activité de Cas9

> [!INDICATION]
> Distinguez la reconnaissance et la réaction chimique.

#### Solution

Cas9 est une endonucléase guidée par un ARN. Dans le système naturel, la complémentarité de l’ARN avec l’ADN participe à la reconnaissance. La protéine hydrolyse des liaisons phosphodiester sur les deux brins de l’ADN reconnu, entraînant une cassure.

### Q6 — Fonction de l’ARN

> [!INDICATION]
> Attribuez la spécificité et la catalyse à leurs composants.

#### Solution

L’ARN associé à Cas9 porte une région qui s’apparie à la séquence complémentaire. Cette reconnaissance par les bases contribue à la spécificité du complexe. L’activité de coupure appartient à la protéine.

### Q9 — Lire la productivité

> [!INDICATION]
> Comparez des masses produites par volume et par heure.

#### Solution

Dans 5B, le témoin est proche de 1,7 g·L⁻¹·h⁻¹ et les deux clones proches de 1,55. Le profil de production est voisin, avec une légère baisse apparente pour les deux clones. Les barres d’erreur et trois répétitions, sans test de comparaison donné, ne suffisent pas à chiffrer une différence statistiquement établie.

### Q10 — Métabolite primaire et croissance

> [!INDICATION]
> Tracez les quantités cumulées et non les vitesses.

#### Solution

En milieu non renouvelé, la biomasse varie peu pendant la latence, augmente pendant la phase de croissance puis atteint un plateau. Une production primaire associée à la croissance suit une évolution analogue. Sa vitesse est maximale pendant la croissance rapide et diminue à l’approche du plateau. Les échelles de biomasse et de produit peuvent différer.

![Biomasse et métabolite primaire](figures/croissance.svg)

### Q11 — Fonctionnement d’un bioréacteur

> [!INDICATION]
> Distinguez cuve, mesure, comparaison à une consigne et action.

#### Solution

Dans une culture discontinue, le milieu nutritif est chargé au début du cycle et la récolte intervient à la fin. Il n’y a pas d’alimentation et de soutirage continus de milieu. Le suivi d’un lot est simple, mais sa composition évolue, des nutriments s’épuisent et les cycles comportent des temps entre récoltes. Dans un appareil de laboratoire, la cuve contient le milieu. Un agitateur homogénéise le liquide, le circuit gazeux assure les échanges, des sondes mesurent l’état du milieu et la double enveloppe permet des échanges thermiques. Un orifice de prélèvement sert à suivre le lot. Pour la température, le régulateur compare la sonde à la consigne et ajuste les échanges de chaleur. La correction réduit l’écart initial, ce qui caractérise une rétroaction négative.

![Cuve et boucle thermique](figures/cuve.svg)

## II — Mesure des activités ribonucléases

### Q12 — Définir une unité

> [!INDICATION]
> Précisez la grandeur transformée et la durée.

#### Solution

Le katal est l’activité qui transforme une mole de substrat par seconde dans les conditions définies du dosage. Une unité enzymatique U transforme une micromole par minute, soit environ 16,7 nkat. La température, le pH et le substrat font partie de la définition expérimentale.

### Q13 — Substrat suivi par absorption

> [!INDICATION]
> Repérez la base reconnue et choisissez une longueur d’onde discriminante.

#### Solution

Le substrat contient l’uridine dont la liaison phosphodiester peut être clivée par la RNase A1. Le produit p-nitrophénol présente un maximum vers 400 nm, où le substrat absorbe peu. La pente initiale de l’absorbance à cette longueur d’onde est proportionnelle à la vitesse de formation du produit, selon Beer-Lambert.

### Q14 — Choisir le couple fluorescent

> [!INDICATION]
> Comparez l’émission du donneur, l’absorption de l’accepteur et leur distance initiale.

#### Solution

Le spectre d’émission de la 6-FAM recouvre bien l’absorption de BHQ-1. BHQ-2 présente aussi un recouvrement, plus décalé. Dans la molécule intacte, la distance de 3,36 nm correspond à une forte extinction d’après 7D. La liaison clivable près du ribonucléotide sépare les marqueurs lors de l’hydrolyse, ce qui augmente la fluorescence émise.

### Q15 — Interpréter les constantes

> [!INDICATION]
> Comparez séparément les valeurs à saturation et à faible concentration.

#### Solution

$k_{\rm cat}=V_{\max}/[E]_T$ est le nombre de cycles par seconde et par site saturé. $K_m$, en mol·L⁻¹, est la concentration pour laquelle $v=V_{\max}/2$. Le rapport $k_{\rm cat}/K_m$ est l’efficacité à faible concentration, en L·mol⁻¹·s⁻¹. Le substrat fluorescent a un $K_m$ environ 20 fois plus faible et un $k_{\rm cat}$ environ 32 fois plus élevé. Son efficacité est donc environ 630 fois supérieure. L’environnement oligonucléotidique peut favoriser la reconnaissance et le positionnement de la liaison à cliver.

### Q16 — Identifier les fragments

> [!INDICATION]
> Repérez le marqueur avant de séparer les deux brins.

#### Solution

Le duplex initial associe un brin ARN(10)–ADN(49)–FAM à un ADN complémentaire de 59 nucléotides. L’enzyme coupe à la jonction du brin chimérique, mais les fragments restent appariés avant la dénaturation. Après dénaturation, on trouve ARN(10), ADN(49)–FAM et ADN(59) complémentaire. Seul l’ADN de 49 nucléotides porte alors la fluorescence.

### Q17 — Lire l’électrophorégramme

> [!INDICATION]
> Le détecteur enregistre les molécules portant la FAM.

#### Solution

Au début, on observe le pic du substrat marqué de 59 nucléotides. À un temps intermédiaire, le pic plus précoce du produit marqué de 49 nucléotides apparaît, tandis que le premier diminue. À hydrolyse complète seul demeure le pic de 49. Si la réponse par marqueur est comparable, la fraction hydrolysée vaut $A_{49}/(A_{49}+A_{59})$, où les $A$ sont les aires intégrées des pics.

![Électrophorégrammes schématiques](figures/pics.svg)

## III — Inhibition et purification

### Q18 — Fixer la durée de mesure

> [!INDICATION]
> Reliez vitesse moyenne sur un court intervalle et vitesse initiale.

#### Solution

L’arrêt fige la quantité de produit après une durée connue et commune. La différence de produit par rapport au temps zéro, divisée par cette durée, donne une vitesse moyenne. Elle estime la vitesse initiale si la formation de produit est restée linéaire sur l’intervalle.

### Q19 — Reconnaître la compétition

> [!INDICATION]
> Mettez la formule sous la forme usuelle de Michaelis-Menten.

#### Solution

Le dénominateur s’écrit $K_m(1+[I]/K_I)+[S]$. Le $K_m$ apparent augmente d’un facteur $1+[I]/K_I$, tandis que $V_{\max}$ garde sa valeur pour un substrat saturant. Il faut donc davantage de substrat pour atteindre la demi-vitesse maximale.

### Q20 — Inhibition par PNPS-1

> [!INDICATION]
> Lisez les intersections avec les deux axes.

#### Solution

Les droites de Lineweaver-Burk ont des ordonnées à l’origine et des abscisses à l’origine différentes. Les premières correspondent à $1/V_{\max}$, les secondes à $-1/K_m$. Les deux paramètres apparents changent. Le comportement est compatible avec une inhibition mixte.

### Q21 — Structures secondaires de RI

> [!INDICATION]
> Regardez la forme des rubans et identifiez les groupes liés.

#### Solution

Les hélices alpha sont roses, les brins des feuillets bêta jaunes et les virages ou boucles bleus. Hélices et feuillets sont stabilisés par des liaisons hydrogène entre les groupes C=O et N–H du squelette peptidique. Elles sont internes à une hélice et relient des brins voisins dans un feuillet.

### Q22 — Interactions de la structure tertiaire

> [!INDICATION]
> Choisissez un exemple chargé, un polaire et un apolaire.

#### Solution

Un pont salin relie par exemple Lys–NH₃⁺ ⋯ ⁻OOC–Asp. Une liaison hydrogène s’écrit Ser–O–H ⋯ O=C. Deux chaînes latérales apolaires comme celles de leucine et de valine peuvent se rapprocher dans le cœur de la protéine. L’effet hydrophobe favorise leur regroupement et les contacts rapprochés permettent des interactions de dispersion.

### Q23 — Préserver l’état des cystéines

> [!INDICATION]
> Reliez la formation d’un pont disulfure à une oxydation.

#### Solution

Les cystéines sont majoritairement sous forme thiol R–SH dans le cytoplasme réducteur. Après lyse, certains thiols exposés peuvent s’oxyder en ponts R–S–S–R. La présence d’un réducteur comme le DTT dans les tampons maintient les fonctions thiol et contribue à préserver l’activité de RI.

### Q24 — Interpréter la purification

> [!INDICATION]
> Identifiez la propriété exploitée à chaque séparation.

#### Solution

La lyse libère les protéines et la clarification élimine les débris. La première chromatographie retient RI par son affinité pour la RNase immobilisée. La dialyse change le tampon et l’ultrafiltration concentre la fraction. Enfin, la seconde chromatographie sépare les protéines selon leur interaction électrostatique avec un échangeur d’anions.

### Q25 — Lire les six étapes de la seconde colonne

> [!INDICATION]
> Reliez le pH de travail au point isoélectrique de RI.

#### Solution

L’équilibration établit le pH et la force ionique de départ. Lors de la charge, RI, globalement négative à pH 7,5 supérieur à son pI de 4,44, se fixe sur les groupes positifs de la résine. Le lavage élimine les espèces non retenues. Le gradient salin affaiblit la fixation et élue les protéines. La collecte conserve les fractions séparément. La SDS-PAGE permet de repérer la protéine attendue et de comparer la pureté des fractions.

### Q26 — Quantifier le compromis de purification

> [!INDICATION]
> Précisez le dénominateur des rendements.

#### Solution

L’activité spécifique est l’activité totale divisée par la masse totale de protéines. Elle passe de 100 à 8 000 puis 10 000 U·mg⁻¹. Rapportés à l’étape précédente, les rendements sont 100 %, 66,7 % et 75 %, et les enrichissements 1, 80 et 1,25. Rapportée à l’échantillon initial, la dernière fraction conserve 50 % de l’activité avec un enrichissement de 100. La première colonne contribue le plus au gain de pureté.

### Q27 — Vérifier l’inhibition sur gel

> [!INDICATION]
> Prévoyez des témoins pour l’intégrité de l’ARN et l’activité de l’enzyme.

#### Solution

On compare à quantité initiale d’ARN égale une piste ARN seul, une piste ARN avec RNase et une piste ARN avec RNase et RI. Un témoin ARN avec RI seule contrôle l’intégrité de la préparation. Si RI est active, le profil de l’ARN dans la troisième piste se rapproche de celui de l’ARN intact alors que l’ARN de la piste avec RNase seule est fragmenté. La comparaison doit porter sur une même durée de réaction.

## Sources

[Sujet officiel](https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/atb2019-biotechnologies_pour_site_scav.pdf) · [Rapport du jury](https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/rapport_a_tb_biotechnologie_pub_2.pdf)

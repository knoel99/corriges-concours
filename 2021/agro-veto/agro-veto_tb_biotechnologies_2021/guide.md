# Agro-Véto TB — Biotechnologies 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

## Aborder le sujet

Pour le capteur, distinguez la transformation chimique et la grandeur mesurée. Dans les figures de fermentation, chaque série a sa propre échelle : relevez l’unité et la légende avant de calculer.

## Partie 1 — Biocapteur à urée

### Q1 — Pourquoi le pH augmente

> [!INDICATION]
> Compter les protons captés par les deux molécules d’ammoniac et celui libéré par l’acide carbonique.

#### Solution

À pH 7,4, le couple $\mathrm{NH_4^+/NH_3}$ de $pK_a=9{,}2$ favorise $\mathrm{NH_4^+}$. L’acide carbonique est surtout présent sous forme $\mathrm{HCO_3^-}$ car $6{,}4<7{,}4<10{,}3$. Les deux ammoniacs captent deux protons tandis que l’acide carbonique en cède principalement un. Le bilan consomme environ un proton par urée hydrolysée. Le **pH local augmente** dans le milieu peu tamponné.

### Q2 — Architecture du capteur

> [!INDICATION]
> Identifier l’élément qui fait le pont entre la surface et l’enzyme.

#### Solution

La surface sensible au pH porte un polypyrrole greffé dont des biotines sont exposées. Une avidine, qui possède quatre sites de liaison, reconnaît des biotines de la surface et de l’uréase biotinylée. L’enzyme reste accessible à l’urée. La variation du pH au contact du film donne une différence de potentiel.

![Les couches du biocapteur et leur liaison.](figures/capteur.svg)

### Q3 — Chromatographie d’exclusion

> [!INDICATION]
> Relier la taille d’une protéine au volume du gel qui lui est accessible.

#### Solution

Le liquide situé entre les billes définit le volume mort $V_0$. Les plus grosses protéines sont exclues des pores et sortent à $V_0$. Les autres y pénètrent par diffusion sélective. Plus une protéine globulaire est petite, plus le volume accessible et son volume d’élution $V_e$ sont élevés. Les molécules entièrement incluses sortent au volume total accessible $V_t$. Entre les limites, $V_e$ est approximativement affine en $\log M$ pour une gamme étalonnée.

![Volume d’élution en fonction du logarithme de la masse moléculaire.](figures/exclusion.svg)

### Q4 — Séparation du conjugué

> [!INDICATION]
> Comparer la masse de l’enzyme à celle des petites molécules en excès.

#### Solution

L’uréase biotinylée, dont l’enzyme seule vaut déjà environ 545 kDa, est exclue des pores des gels proposés et sort la première. Les petits réactifs résiduels et la glycine pénètrent dans les pores et sortent plus tard. Cette séparation débarrasse la protéine des petites molécules. Elle ne départage pas nécessairement deux protéines de tailles très proches.

### Q5 — Comparer les gels

> [!INDICATION]
> Où se trouvent les deux catégories de solutés par rapport aux limites d’exclusion ?

#### Solution

Les limites d’exclusion des gels X, Y et Z sont toutes inférieures à la masse du conjugué. Les petites molécules de quelques centaines de daltons se situent sous la limite inférieure de perméation sélective des trois gels. Les trois peuvent donc opposer un pic au volume mort et un pic tardif. Le **gel X** suffit pour cette séparation de groupes, avec une limite d’exclusion d’environ 5 kDa.

### Q6 — Dialyse du conjugué

> [!INDICATION]
> Indiquer la composition des deux compartiments avant et après diffusion.

#### Solution

Une membrane à perméabilité sélective retient le conjugué et laisse diffuser les petits solutés. Leur flux net va du compartiment le plus concentré vers le moins concentré. Un grand volume externe de tampon et son renouvellement diminuent la quantité restant auprès du conjugué.

![La membrane de dialyse retient la protéine tandis que les petits solutés diffusent.](figures/dialyse.svg)

### Q7 — Affinité et durée de la liaison

> [!INDICATION]
> Affinité à l’équilibre et persistance dans le temps demandent deux arguments.

#### Solution

Pour un site, $K_D=k_r/k_a=(9\times10^{-8})/(7\times10^7)\simeq1{,}3\times10^{-15}\ \mathrm{mol\,L^{-1}}$. À une concentration libre très supérieure à $K_D$, presque tous les sites sont occupés. La demi-vie de dissociation vaut $\ln 2/k_r\simeq7{,}7\times10^6$ s, environ 89 jours. La liaison apparaît donc quasi irréversible à l’échelle de la mesure.

### Q8 — Courbe d’étalonnage

> [!INDICATION]
> Distinguer pente initiale et plateau de réponse.

#### Solution

Le signal croît rapidement et approximativement proportionnellement à la concentration en urée au voisinage de zéro. La pente diminue puis la réponse plafonne près de 100 mV à partir d’environ 40 mmol/L. Cette allure est compatible avec la saturation d’une quantité finie d’enzyme. À forte concentration, une variation de teneur modifie peu le signal. Une lecture précise nécessite alors une autre zone de la gamme d’étalonnage.

### Q9 — Effet de la température

> [!INDICATION]
> Comparer les valeurs de signal à concentration d’urée identique.

#### Solution

Le signal passe d’environ 28 mV à 15 °C à 42 mV à 25 °C et près de 48 mV à 37 °C. Il redescend vers 34 mV à 40 °C. L’agitation moléculaire et la vitesse catalytique expliquent la hausse initiale. La baisse peut traduire une altération de la conformation ou une dénaturation partielle de l’enzyme. Parmi les températures testées, 37 °C donne la réponse maximale.

### Q10 — Dosage enzymatique en cinétique homogène

> [!INDICATION]
> Expliquer successivement la grandeur observée, la gamme de proportionnalité et le rôle de l’enzyme auxiliaire.

#### Solution

**Mesurer une vitesse.** L’échantillon, l’enzyme et les réactifs se trouvent dans une phase liquide homogène. On suit l’apparition d’un produit ou la disparition d’un réactif au tout début de la réaction. Pour un suivi absorbant, la loi de Beer-Lambert relie la pente initiale à la vitesse par $|\mathrm dA/\mathrm dt|=\varepsilon l\,|\mathrm dc/\mathrm dt|$. Un blanc corrige le signal de fond.

**Relier la vitesse au substrat.** Pour une enzyme michaelienne, $v_0=V_\mathrm{max}[S]/(K_m+[S])$. Si $[S]\ll K_m$, la pente initiale est proportionnelle à la concentration recherchée. Une gamme étalon préparée et mesurée dans les mêmes conditions permet de déterminer la teneur de l’inconnu. Il faut maîtriser la quantité d’enzyme, le pH et la température, éviter une forte consommation du substrat pendant la mesure et rechercher les interférences de l’échantillon.

**Coupler pour détecter.** Si la première réaction n’a pas de signal exploitable, une réaction indicatrice consomme son produit et forme ou consomme un composé mesurable, par exemple un cofacteur absorbant. La stœchiométrie entre les réactions doit être connue. L’activité auxiliaire et les co-substrats doivent être suffisants pour que la première réaction fixe la vitesse observée. La lecture se fait après le bref transitoire éventuel du couplage, dans la zone encore linéaire.

## Partie 2 — Bactérie filamenteuse et étude de production

### Q11 — Trois modes de conservation

> [!INDICATION]
> Comparer accessibilité, stabilité et nombre de manipulations nécessaires.

#### Solution

Le maintien sur gélose réfrigérée rend le matériel accessible pour un usage courant, mais demande des repiquages, avec risques de contamination et de dérive au fil du temps. Le stockage de mycélium congelé limite les transferts et les modifications lors d’une longue conservation ; le retour à l’état actif demande une reprise. La conservation sous forme de spores combine la résistance de cette forme et la stabilité du stockage, au prix d’une préparation initiale plus longue.

### Q12 — Choix selon la fréquence d’utilisation

> [!INDICATION]
> Adapter le compromis entre disponibilité et stabilité à l’usage prévu.

#### Solution

Pour un usage régulier, une culture de travail sur gélose est facilement accessible. Pour un usage exceptionnel, un stock de référence conservé sous forme de spores ou de mycélium congelés limite les manipulations entre deux utilisations. Les trois options ne répondent pas au même besoin temporel.

### Q13 — Séquences codantes

> [!INDICATION]
> Faire la différence entre le message et le produit.

#### Solution

Dans ce tableau, une séquence codante est une portion d’ADN dont la transcription puis la traduction spécifient la séquence d’acides aminés d’une protéine. Les régions régulatrices et les gènes d’ARN fonctionnels non traduits ne sont pas comptés comme séquences codant des protéines.

### Q14 — Deux génomes bactériens

> [!INDICATION]
> Comparer la taille totale et la fraction codante, puis l’organisation des extrémités.

#### Solution

Le génome présenté pour Streptomyces compte 8,67 Mb et 7 825 séquences codantes, contre 4,64 Mb et 4 466 chez *E. coli*. Les fractions codantes sont pourtant proches, environ 89 % et 88 %. Le premier génome, plus riche en GC (72 % contre 51 %), possède des séquences terminales inversées répétées d’environ 21,7 kb sur un chromosome linéaire. Le chromosome circulaire d’*E. coli* n’a pas d’extrémités correspondantes.

### Q15 — Étapes de la réplication

> [!INDICATION]
> Distinguer le sens de progression des fourches et le sens de polymérisation.

#### Solution

L’ouverture de l’ADN à une origine établit deux fourches. Chaque brin parental sert de matrice. Une primase fournit une extrémité 3′-OH aux ADN polymérases, qui synthétisent les nouveaux brins de 5′ en 3′. À chaque fourche, le brin directeur s’allonge en continu et le brin retardé sous forme de fragments d’Okazaki. Les amorces sont retirées, les lacunes internes comblées et les fragments reliés par une ligase. La terminaison laisse deux molécules filles, chacune composée d’un brin parental et d’un brin néosynthétisé.

### Q16 — Problème de l’extrémité linéaire

> [!INDICATION]
> Chercher l’extrémité 3′-OH qui permettrait de remplacer la toute dernière amorce.

#### Solution

Après retrait de l’amorce située à l’extrémité 5′ du brin retardé nouvellement synthétisé, aucun fragment amont ne porte l’extrémité 3′-OH nécessaire pour combler la lacune. La réplication conventionnelle seule laisserait donc une extrémité fille plus courte. Le problème concerne l’extrémité d’un chromosome linéaire.

### Q17 — Types trophiques

> [!INDICATION]
> Séparer origine du carbone, de l’énergie et des électrons.

#### Solution

Hétérotrophe signifie que le carbone de la biomasse est fourni par des composés organiques. Chimio-organotrophe indique que l’énergie provient de réactions chimiques et que les électrons sont fournis par des composés organiques. L’amidon et l’huile du document répondent à ces besoins. Le liquide de maïs apporte notamment matière organique azotée et minéraux. L’ammonium apporte de l’azote assimilable, le phosphate du phosphore, le sulfate du soufre, le sel de fer un oligoélément, et le chlorure de sodium contribue à l’équilibre osmotique.

### Q18 — Double sens de fermentation

> [!INDICATION]
> Le dioxygène figure-t-il parmi les besoins de l’organisme étudié ?

#### Solution

En industrie, « fermentation » peut désigner une culture en bioréacteur destinée à une bioproduction, y compris en présence d’oxygène. En biochimie, une fermentation est une voie qui régénère les coenzymes par transfert d’électrons à un accepteur organique, sans chaîne respiratoire utilisant le dioxygène. La culture industrielle citée est aérobie et relève du premier emploi du terme.

### Q19 — Suivi ou régulation

> [!INDICATION]
> La régulation suppose une action en retour après comparaison à une consigne.

#### Solution

| Type de paramètre | Grandeurs mentionnées |
|---|---|
| Mesurées pour suivre la production | Biomasse, amidon et lipides résiduels, produit formé |
| Mesurées et régulées | pH et concentration en dioxygène dissous |

Une mesure isolée informe sur l’état du milieu. Une boucle de régulation est mise en œuvre pour maintenir une grandeur autour d’une consigne.

### Q20 — Boucle de régulation

> [!INDICATION]
> Identifier mesure, comparateur et actionneur, puis fermer la boucle.

#### Solution

La sonde mesure la concentration d’oxygène dissous. Le comparateur évalue l’écart à la consigne. Le régulateur transmet une commande à l’actionneur qui modifie l’apport ou le transfert de gaz. La nouvelle concentration est mesurée par la même sonde. Une baisse déclenche une action correctrice en sens opposé à la perturbation.

![L’asservissement du dioxygène dissous et le retour de la mesure.](figures/boucle.svg)

### Q21 — Lire une croissance exponentielle

> [!INDICATION]
> Une exponentielle devient une droite si l’on prend le logarithme de la biomasse.

#### Solution

La courbe B de $\ln X$ donne un segment approximativement rectiligne entre environ 6 et 35 h, selon le choix des points. La phase exponentielle dure ainsi de l’ordre de 30 h. Sa pente donne $\mu=(\ln X_2-\ln X_1)/(t_2-t_1)$, en $\mathrm{h}^{-1}$, par exemple $(2{,}7-1{,}2)/(36-6)$ sans effectuer le quotient. Pour lire le temps de génération, prendre deux ordonnées de ce segment séparées de $\ln 2\simeq0{,}7$ et mesurer l’écart entre leurs abscisses. On obtient aussi $G=\ln2/\mu$. Sur A on chercherait deux biomasses dans le rapport 2.

### Q22 — Utilisation successive des substrats

> [!INDICATION]
> Lire les losanges sur l’axe de gauche et les croix sur l’axe de droite.

#### Solution

Pendant l’adaptation, la biomasse change peu et la concentration en lipides diminue déjà. Pendant la croissance exponentielle, l’amidon chute fortement, tandis que les lipides varient plus lentement. À l’approche du ralentissement, la réserve d’amidon est presque épuisée et les lipides diminuent nettement. Pendant le plateau de biomasse, les résidus des deux substrats deviennent faibles et le produit continue d’augmenter. La synthèse d’enzymes répondant au substrat disponible et une répression de l’utilisation de l’autre source peuvent expliquer cette succession. Les concentrations seules ne démontrent pas un mécanisme de régulation transcriptionnelle.

### Q23 — Pics enzymatiques et phases

> [!INDICATION]
> Croiser les courbes des activités avec celles des substrats et de la biomasse.

#### Solution

L’activité amylasique présente un fort maximum précoce, près de 15–20 h, précédant la forte consommation d’amidon pendant la croissance. L’activité lipolytique, après un premier pic bref, présente un maximum vers 50 h pendant l’épuisement des lipides, puis un autre vers 140 h, alors que la biomasse décroît et le produit approche son plateau. Ce dernier pic ne traduit pas une nouvelle croissance exponentielle. Une activité mesurée n’indique pas à elle seule le flux effectif lorsque le substrat est épuisé.

### Q24 — Productivité et rendement

> [!INDICATION]
> Employer l’axe droit du document 11A pour le produit et celui du document 12 pour les lipides.

#### Solution

La productivité volumique entre 0 et 100 h vaut $(P_{100}-P_0)/100\simeq(255-0)/100=\mathbf{2{,}55}\ \mathrm{mg\,L^{-1}\,h^{-1}}$. Le rendement apparent par rapport à l’huile consommée vaut $(P_{100}-P_{40})/(S_{40}-S_{100})$. Par lecture et interpolation, $P_{40}$ est de l’ordre de 30 mg/L, $S_{40}$ de 10 g/L et $S_{100}$ inférieur à 1 g/L. On trouve **environ 20 à 25 mg de produit par gramme d’huile consommée**, selon les lectures. La productivité mesure une production par volume et par temps ; le rendement rapporte la production à la matière consommée.

## Sources

[Sujet officiel](https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/sujet_biotech_atb_2021-pub.pdf) · [Rapport du jury](https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/rapport_ecrits_de_biotechnologies_atb_session_2021-pub_def.pdf)

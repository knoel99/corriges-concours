# Agro-Véto TB — Biotechnologies 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

## Périmètre

17 éléments entièrement traités sur 23. Questions non traitées : Q14, Q17, Q18, Q19, Q20, Q21.

## Aborder le sujet

Interprétez les signaux dans l’ordre : quantité d’enzyme, activité, paramètres cinétiques et structure. Pour la sauce soja, comparez les échantillons au témoin du même panneau.

## Partie 1 — PETase et enzymologie

### Q1 — Comparer des quantités équivalentes

> [!INDICATION]
> Le signal de fluorescence reflète la quantité de protéine de fusion ; la lecture du graphe est approximative.

#### Solution

Le partenaire fluorescent sert d’indicateur de la quantité produite. La standardisation évite qu’un échantillon plus abondant semble plus actif pour cette seule raison. A211P-CFP est à environ 8 000 unités de fluorescence avant standardisation et à 1 000 après : le facteur de dilution est voisin de **8**.

### Q2 — Signal après dilution

> [!INDICATION]
> Relier la fluorescence au rapport du volume prélevé au volume final.

#### Solution

La fluorescence attendue, si la relation au contenu en fluorophore est linéaire et le fond corrigé, vaut $1000\times10/(10+1990)=\mathbf{5}$ unités relatives.

### Q3 — Interprétation du criblage

> [!INDICATION]
> Identifier les deux ordonnées avant de comparer les classements.

#### Solution

Le panneau a compare l’expression, le panneau b la quantité de produit après normalisation de la fluorescence. Trois préparations donnent environ 4,5 à 6,4 mmol/L de téréphtalate contre environ 2,5 pour le témoin enzymatique. Leur choix pour l’étude comparative découle de cet écart d’activité à quantité de protéine comparable. Une fluorescence initiale élevée seule ne suffirait pas.

### Q4 — Substrat de mesure

> [!INDICATION]
> Quelle liaison du substrat modèle est également présente dans le polymère ?

#### Solution

Le PNPA possède une liaison ester que l’enzyme peut hydrolyser. Le produit phénolique absorbe dans une zone spectrale distincte du substrat ; suivre l’évolution de l’absorbance permet d’obtenir une vitesse initiale. Ce test quantifie l’activité sur un substrat modèle soluble, ce qui facilite la comparaison.

### Q5 — Paramètres cinétiques mesurés

> [!INDICATION]
> Comparer séparément $K_m$ et le nombre de cycles par seconde.

#### Solution

La référence présente $K_m=4{,}6$ mmol/L et $k_\mathrm{cat}=27$ s⁻¹. Pour I179F, $K_m$ descend à 1,2 et $k_\mathrm{cat}$ atteint environ 108 ; la demi-vitesse est atteinte à plus faible concentration et la catalyse à saturation est plus rapide. Pour L88F, les valeurs sont 3,8 et 44,8. Pour R61A, $K_m=4{,}5$ reste voisin de la référence et $k_\mathrm{cat}=41{,}9$ augmente. Les petites différences de $K_m$ doivent être appréciées au regard des incertitudes.

### Q6 — Comparer les efficacités catalytiques

> [!INDICATION]
> À faible concentration, quel coefficient relie la vitesse à la quantité de substrat ?

#### Solution

Les rapports $k_\mathrm{cat}/K_m$ valent environ 5,9 pour la référence, 9,3 pour R61A, 11,8 pour L88F et 89,8 pour I179F, en $\mathrm{L\,mmol^{-1}\,s^{-1}}$. Dans les conditions du test sur PNPA, la dernière enzyme a donc le plus grand rapport et aussi le plus grand $k_\mathrm{cat}$.

### Q7 — Site actif et charge

> [!INDICATION]
> Comparer le volume et l’ionisation des chaînes latérales.

#### Solution

L’arginine porte une longue chaîne terminée par un groupement guanidinium positivement chargé au voisinage du pH neutre. L’alanine ne porte qu’un méthyle. Dans le document 5, la substitution est associée à une diminution du potentiel positif local et de l’encombrement. Cela peut modifier l’accès du substrat au site.

### Q8 — Complémentarité du substrat

> [!INDICATION]
> Distinguer les parties aromatiques du PET de ses fonctions ester.

#### Solution

Le PET présente des noyaux phényles hydrophobes et des groupes ester polaires. Une zone moins chargée et moins encombrée peut accueillir différemment sa région aromatique. La présence d’une phénylalanine à proximité peut aussi favoriser des contacts hydrophobes ou aromatiques. La structure suggère des interactions possibles, sans mesurer seule une affinité.

### Q9 — Contacts non covalents

> [!INDICATION]
> Confronter la distance et la nature des chaînes latérales.

#### Solution

Les traits entre groupes hydrocarbonés correspondent à des **contacts non covalents de proximité**, notamment de van der Waals, dans un environnement hydrophobe. Deux groupements aromatiques peuvent aussi établir un contact entre surfaces aromatiques. Une distance seule ne suffit pas à conclure à une liaison hydrogène sans identifier un donneur et un accepteur.

### Q10 — Structures et cinétique

> [!INDICATION]
> Tester les explications structurales par les grandes tendances de Q5.

#### Solution

Pour L88F, le document 6 montre quatre contacts contre trois auparavant, aux distances du même ordre. Pour I179F, deux contacts (0,255 et 0,321 nm) remplacent un contact de 0,358 nm. Une meilleure complémentarité et un positionnement différent du substrat sont cohérents avec la diminution marquée du $K_m$ apparent et la hausse du $k_\mathrm{cat}$ de I179F. R61A change l’encombrement et la charge ; son $K_m$ reste proche du témoin alors que son $k_\mathrm{cat}$ augmente. On ne peut déduire une constante de vitesse exacte des seules distances cristallographiques.

### Q11 — Paramètres d’une enzyme michaelienne

> [!INDICATION]
> Partir de la vitesse initiale avant d’expliquer comment lire les paramètres.

#### Solution

À concentration totale d’enzyme fixée, la loi de Michaelis-Menten s’écrit $v_0=V_\mathrm{max}[S]/(K_m+[S])$. À saturation, $V_\mathrm{max}=k_\mathrm{cat}[E]_T$. Le nombre de cycles par site et par seconde à saturation vaut $k_\mathrm{cat}$. La concentration donnant $V_\mathrm{max}/2$ vaut $K_m$ ; celui-ci n’est identique à une constante de dissociation que sous certaines hypothèses. À faible concentration, $k_\mathrm{cat}/K_m$ caractérise l’efficacité catalytique.

On mesure les pentes initiales de formation de produit pour plusieurs concentrations de substrat, toutes choses égales pour la quantité d’enzyme, le pH et la température. Après correction du blanc et conversion du signal en concentration, un ajustement de l’hyperbole estime conjointement $K_m$ et $V_\mathrm{max}$. La représentation de Lineweaver-Burk donne $1/v_0=(K_m/V_\mathrm{max})(1/[S])+1/V_\mathrm{max}$ : pente $K_m/V_\mathrm{max}$, ordonnée à l’origine $1/V_\mathrm{max}$ et abscisse à l’origine $-1/K_m$. Les inverses donnent beaucoup de poids aux faibles concentrations.

![Lecture du plateau et de la concentration de demi-saturation sur une courbe michaelienne.](figures/cinetique.svg)

## Partie 2 — Biochimie du soja fermenté

### Q12 — Enveloppe d’une bactérie à Gram positif

> [!INDICATION]
> Organiser les couches depuis le cytoplasme vers le milieu extérieur.

#### Solution

La membrane cytoplasmique est une bicouche lipidique contenant des protéines. À l’extérieur se trouve une épaisse paroi de peptidoglycane. Les acides teichoïques sont associés à la paroi, les lipoteichoïques à la membrane et traversent la paroi. Le modèle classique à Gram positif est dépourvu de membrane externe à lipopolysaccharides.

![Organisation de la membrane et de la paroi à Gram positif.](figures/paroi.svg)

### Q13 — Nutrition et composition des milieux

> [!INDICATION]
> Distinguer les sources de carbone, d’énergie, d’azote et de sels minéraux.

#### Solution

Dans LB, les peptides et molécules organiques de l’extrait de levure constituent notamment des sources de carbone, d’azote et de composés oxydables. Dans M9 supplémenté, le glucose fournit du carbone organique et des électrons, l’ammonium une source d’azote, les sels des éléments minéraux. Ces compositions sont compatibles avec un organisme hétérotrophe et chimio-organotrophe. L’agar sert à solidifier.

### Q15 — Bilans du métabolisme du xylose

> [!INDICATION]
> Vérifier si toutes les enzymes de la voie fongique sont présentes dans la souche étudiée.

#### Solution

Dans la voie bactérienne du schéma, l’isomérisation convertit le xylose en xylulose sans consommation d’ATP. La phosphorylation du xylulose consomme ensuite un ATP et fournit du xylulose-5-phosphate à la voie des pentoses phosphates. Dans la branche réductrice, un xylose et un équivalent de $\mathrm{NAD(P)H}$ donnent un xylitol et $\mathrm{NAD(P)^+}$. L’acquisition de la seule activité réductase ne suffit pas à attribuer au système toute la voie fongique ni une production supplémentaire d’ATP.

### Q16 — Lien entre xylitol et couleur

> [!INDICATION]
> Relier la diminution du sucre réducteur à la réaction de Maillard.

#### Solution

La consommation de xylose réduit la quantité de sucre disponible pour les réactions de brunissement avec les groupements aminés. Le xylitol formé contribue au pouvoir sucrant et peut présenter un intérêt pour la conservation. Le document propose ainsi deux effets distincts, sur la couleur et sur la composition.

### Q22 — Interpréter le brunissement mesuré

> [!INDICATION]
> Comparer les courbes de chaque panneau au témoin à la même date.

#### Solution

L’absorbance à 420 nm suit la coloration. Dans A, la diminution est plus marquée pour la condition combinée que pour le témoin ; les conditions individuelles ne modifient pas toutes le signal dans le même sens. Dans B, la condition combinée donne à nouveau le signal final le plus faible, de l’ordre de 10 % du signal initial contre environ 60 % pour le témoin. Les résultats soutiennent un éclaircissement dans le modèle expérimental. Un essai en milieu modèle ne démontre pas à lui seul un résultat identique pour la sauce finie.

### Q23 — Vérifier la portée du résultat

> [!INDICATION]
> Identifier les observations qui manquent pour relier la couleur à la qualité du produit.

#### Solution

Comparer sur plusieurs lots indépendants l’évolution de la couleur, le profil des sucres et la qualité sensorielle du produit. Une comparaison en aveugle avec une sauce de référence permettrait de vérifier que la différence de couleur s’accompagne d’une qualité acceptable ; répéter les mesures renseignerait sur la variabilité.

## Sources

[Sujet officiel](https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/a_tb-0320-sujet_principal-biotechnologies_scav_2020.pdf) · [Rapport du jury](https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/rapport_conc_a_tb_2020_biotechnologies.pdf)

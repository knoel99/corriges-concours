# Bac technologique ST2S — Épreuves écrites de spécialité hors mathématiques — chimie bio physi patho humaine 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/d04a9b494f2d463fa250536ceb7082382ffe3424#diff-777efbad91ebda2c7f68337ba4c37d016a02c92ba74a774ba3f7ecd08862b86c) |

## Présentation du sujet

L’épreuve du 7 juin 2021 (21-2SCBPHME2) dure 4 h. Elle prend pour fil conducteur les perturbateurs endocriniens, des substances susceptibles de modifier les régulations hormonales. Les deux disciplines font l’objet de copies séparées. Une calculatrice en mode examen ou une calculatrice sans mémoire est autorisée.

- **Chimie, 1 h indicative, coefficient 3.** Choisir deux exercices parmi les trois proposés et indiquer ce choix au début de la copie de chimie. Le premier relie la structure du bisphénol A à sa solubilité et fait calculer une exposition journalière. Le deuxième mobilise l’écriture des noyaux et la période radioactive. Le troisième enchaîne dilution et dosage par étalonnage. L’annexe à rendre est en page 10.
- **Biologie et physiopathologie humaines, 3 h indicatives, coefficient 13.** Traiter la partie 1 sur la reproduction, puis choisir la partie 2A sur les cancers ou la partie 2B sur le diabète de type 2. Indiquer la partie choisie sur la copie de BPH. La synthèse obligatoire s’appuie sur la partie 1 et la seule option traitée. La page 22 est à joindre à la copie.

Le guide traite les trois exercices de chimie, les deux options de BPH et les deux synthèses possibles. En chimie, les calculs sont courts quand les volumes et les masses sont exprimés dans les bonnes unités. En BPH, les réponses les plus développées demandent d’associer à chaque observation une interprétation précise. Les définitions, les repères anatomiques et les comparaisons à un instant donné sont accessibles dès la première lecture. Garder quelques minutes pour la synthèse et la vérification des annotations reportées sur les pages à rendre.

## Partie Chimie — Bisphénol A et cancer

## Exercice 1 — Étude des propriétés du Bisphénol A

La solubilité en masse désigne la masse maximale dissoute par litre à saturation, dans des conditions données. L’exercice fait passer de cette limite à une masse effectivement présente dans le lait, puis à une dose par kilogramme de masse corporelle.

### Q1

> [!INDICATION]
> Repérer les sommets qui portent des groupes autres que des hydrogènes. Sur chaque cycle, compter les positions séparant ces groupes.

#### Solution

En écriture topologique, les sommets et les extrémités non étiquetés représentent des carbones. Les hydrogènes liés aux carbones sont implicites. Les oxygènes et les hydrogènes des groupes hydroxyle sont écrits.

```text
                       │
       ____            │            ____
      /    \           │           /    \
HO───<  ○   >──────────┼──────────<   ○  >───OH
      \____/           │           \____/
                       │
```

Le croisement est le carbone central. Les deux extrémités verticales représentent chacune un méthyle. Chaque cercle indique l’aromaticité d’un cycle benzénique. Sur chaque cycle, le sommet qui porte le groupe OH se trouve à l’opposé de celui qui est lié au carbone central. Il s’agit donc de **deux groupes 4-hydroxyphényle**, reliés au même carbone que les deux groupes méthyle.

### Q2

> [!INDICATION]
> Comparer les quatre groupes entiers attachés au carbone central, en examinant aussi les substituants de chacun des cycles.

#### Solution

Le carbone central forme quatre liaisons simples. Il porte deux groupes méthyle et deux groupes 4-hydroxyphényle. Chaque paire contient deux groupes identiques. Le critère d’asymétrie d’un carbone tétraédrique exige quatre substituants différents. **Le carbone central du BPA est donc non asymétrique.**

### Q3

> [!INDICATION]
> Identifier les groupes susceptibles d’interagir avec une molécule d’eau. Examiner ensuite la taille de la partie hydrocarbonée.

#### Solution

L’eau est polaire. Les groupes hydroxyle du BPA peuvent former avec elle des liaisons hydrogène, grâce à leur oxygène et à l’hydrogène de leur liaison O–H. Ces interactions permettent la dissolution d’une partie des molécules. Les deux cycles aromatiques et les groupes méthyle constituent en revanche une partie hydrocarbonée importante, peu favorable au contact avec l’eau. **Le BPA est donc soluble dans l’eau en quantité limitée.**

### Q4

> [!INDICATION]
> Indiquer ce que la dose rapporte à la masse corporelle et préciser la durée d’exposition visée par la définition.

#### Solution

La **dose journalière tolérable** est la quantité d’une substance qui peut être ingérée chaque jour, tout au long de la vie, sans risque appréciable pour la santé. Elle est exprimée par kilogramme de masse corporelle. Dans l’exercice, la valeur de référence à utiliser est de 4 µg de BPA par kilogramme et par jour.

### Q5

> [!INDICATION]
> Lire l’unité de la solubilité fournie pour choisir l’unité dans laquelle exprimer le volume.

#### Solution

La solubilité dans les conditions de l’exercice vaut 300 mg·L⁻¹. Dans un volume d’eau $V$, la masse maximale dissoute est donnée par

$$m_{\max}=sV$$

En exprimant le volume de 250 mL en litres, on obtient directement des milligrammes.

$$m_{\max}=(300\,\mathrm{mg\,L^{-1}})(0{,}250\,\mathrm{L})$$

$$\boxed{m_{\max}=75\,\mathrm{mg}}$$

> [!METHODE]
> Vérifier l’unité du produit. Les litres du volume simplifient les litres au dénominateur de la solubilité. La masse obtenue est celle qui correspond à la saturation, sous réserve qu’il y ait assez de BPA disponible.

### Q6

> [!INDICATION]
> Convertir le pourcentage en fraction avant de l’appliquer à la masse maximale. Exprimer ensuite la masse en microgrammes.

#### Solution

La fraction $f$ de la masse maximale que l’on retrouve dans le lait vaut

$$f=\frac{0{,}01}{100}$$

Cette fraction est $10^{-4}$. La masse de BPA dans 250 mL de lait est donc

$$m_{\text{biberon}}=f\,m_{\max}$$

$$m_{\text{biberon}}=10^{-4}\times 75\,\mathrm{mg}$$

On obtient 0,0075 mg. Comme un milligramme contient mille microgrammes, cela donne

$$\boxed{m_{\text{biberon}}=7{,}5\,\mathrm{\mu g}}$$

### Q7

> [!INDICATION]
> Exprimer la consommation journalière en nombre de volumes de 250 mL.

> [!INDICATION]
> Diviser la masse totale ingérée par la masse corporelle pour obtenir une dose dans la même unité que la DJT.

#### Solution

Le nourrisson boit trois volumes de 250 mL de lait par jour. Son apport quotidien en BPA est de 22,5 µg, d’après la masse de 7,5 µg par biberon. On rapporte cet apport à sa masse corporelle $m_{\text{corporelle}}$.

$$D=\frac{m_{\text{jour}}}{m_{\text{corporelle}}}$$

$$D=\frac{22{,}5\,\mathrm{\mu g\,j^{-1}}}{5\,\mathrm{kg}}$$

$$D=4{,}5\,\mathrm{\mu g\,kg^{-1}\,j^{-1}}$$

**La dose estimée dépasse la DJT donnée dans le sujet**, qui est de 4 µg·kg⁻¹·j⁻¹. On peut également comparer directement les masses quotidiennes en multipliant la DJT par 5 kg. On obtient alors une masse journalière tolérable de 20 µg, inférieure à l’apport estimé de 22,5 µg.

### Q8

> [!INDICATION]
> Repérer séparément l’effet de chaque changement sur la dose ingérée par kilogramme.

#### Solution

Avec la même teneur en BPA dans le lait, consommer un volume plus faible diminue la masse journalière ingérée. L’augmentation de la masse corporelle augmente le dénominateur de la dose rapportée au kilogramme. Les deux variations font baisser cette dose. **Le risque d’atteindre la DJT diminue.**

## Exercice 2 — Traitement d’un cancer par curiethérapie

L’activité mesure le nombre de désintégrations par unité de temps. Un becquerel correspond à une désintégration par seconde. Pour un même isotope, l’activité est proportionnelle au nombre de noyaux radioactifs restants. On peut donc lire la période sur une courbe d’activité.

### Q1

> [!INDICATION]
> Utiliser l’écriture d’un noyau. Identifier le nombre qui dépend seulement de l’élément chimique.

#### Solution

Le numéro atomique $Z$ est le nombre de protons. Il caractérise l’élément chimique. Le nombre de masse $A$ est le nombre total de nucléons. **Des isotopes ont le même $Z$ et des nombres de neutrons différents**, donc des nombres de masse différents. Pour l’iode 123, le nombre de masse est 123 et le numéro atomique est celui de l’iode 125, soit 53.

$$\boxed{{}^{123}_{53}\mathrm{I}}$$

### Q2

> [!INDICATION]
> À partir du nombre de nucléons et du nombre de protons, retrouver le nombre de neutrons.

#### Solution

L’iode 125 a 125 nucléons, dont 53 protons. On obtient le nombre de neutrons par différence.

$$N=A-Z$$

$$N=125-53$$

**Le noyau d’iode 125 est composé de 53 protons et de 72 neutrons.**

### Q3

> [!INDICATION]
> Suivre séparément le devenir des particules et celui du rayonnement, depuis l’intérieur de la capsule jusqu’aux tissus.

#### Solution

Les électrons de faible énergie sont absorbés par la paroi de l’implant. Le rayonnement électromagnétique franchit la paroi et transporte de l’énergie dans les tissus environnants. **L’irradiation des tissus voisins est due au rayonnement électromagnétique émis**, selon les conditions décrites dans le texte introductif.

### Q4

> [!INDICATION]
> Mettre la longueur d’onde et les bornes du document 1 dans la même unité, puis situer la valeur sur l’axe.

#### Solution

Une longueur d’onde en nanomètres se convertit en mètres en multipliant sa valeur numérique par $10^{-9}$.

$$\lambda_0=0{,}034\times10^{-9}\,\mathrm{m}$$

$$\lambda_0=3{,}4\times10^{-11}\,\mathrm{m}$$

La valeur est supérieure à $10^{-12}\,\mathrm{m}$ et inférieure à $10^{-8}\,\mathrm{m}$. D’après les bornes du document 1, **la longueur d’onde correspond aux rayons X**.

### Q5

> [!INDICATION]
> Énoncer le critère qui permet de repérer une période sur la courbe de décroissance.

#### Solution

La **période radioactive** ou demi-vie est la durée nécessaire pour que la moitié des noyaux radioactifs présents se soit désintégrée. Comme l’activité est proportionnelle au nombre de noyaux restants, elle est elle aussi divisée par deux. Pour un même radioélément, on retrouve la même durée à chaque nouvelle division de l’activité par deux.

### Q6

> [!INDICATION]
> Lire l’activité à l’implantation et calculer l’ordonnée correspondant à une période écoulée.

> [!INDICATION]
> Partir de cette ordonnée, rejoindre la courbe, puis lire l’abscisse du point obtenu.

#### Solution

À la date zéro, la courbe de l’annexe de la page 10 indique une activité d’environ 20 MBq. La moitié vaut donc 10 MBq. Depuis la graduation 10 MBq, tracer une horizontale jusqu’à la courbe, puis une verticale jusqu’à l’axe des temps. Elle rencontre celui-ci au voisinage de la première graduation de 60 jours.

$$\boxed{T\simeq60\,\mathrm{j}}$$

> [!METHODE]
> Sur une courbe de décroissance, choisir deux ordonnées dont l’une est la moitié de l’autre. L’écart entre leurs abscisses donne la période. La lecture de 20 à 10 MBq part ici de la date zéro.

### Q7

> [!INDICATION]
> Compter les périodes écoulées en 120 jours. Appliquer ensuite la décroissance à l’activité initiale indiquée dans cette question.

#### Solution

Avec une période d’environ 60 jours, 120 jours représentent environ deux périodes. Au terme de chaque période, l’activité restante est divisée par deux. Pour une activité initiale $A_0$, l’activité après deux périodes est

$$A(2T)=\frac{A_0}{2^2}$$

La capsule de cette question part de 16 MBq. Elle a une activité d’environ 8 MBq après une période et d’environ 4 MBq après la deuxième.

$$\boxed{A(120\,\mathrm{j})\simeq4{,}0\,\mathrm{MBq}}$$

### Q8

> [!INDICATION]
> Relier la persistance de l’activité, la proximité de l’implant et la sensibilité des personnes mentionnées.

#### Solution

La capsule reste en place et son activité décroît progressivement. Six mois représentent environ trois périodes de l’iode 125. À ce terme, l’implant émet encore, avec environ un huitième de son activité initiale. Une personne proche peut donc recevoir une dose de rayonnements ionisants pendant le contact. **Réduire la durée des contacts rapprochés limite l’irradiation de l’entourage**, en particulier celle du fœtus et du jeune enfant, dont les tissus en développement sont plus radiosensibles.

### Q9

> [!INDICATION]
> Comparer le temps nécessaire pour réduire de moitié chacune des deux activités et en déduire l’évolution après plusieurs périodes.

#### Solution

L’activité du palladium 103 est divisée par deux tous les 17 jours, contre environ 60 jours pour l’iode 125. Pour une même fraction de l’activité initiale, l’implant au palladium l’atteint donc plus tôt. **L’activité résiduelle décroît plus rapidement.** Si l’activité initiale est adaptée à la dose thérapeutique voulue, la tumeur reçoit cette dose en un temps plus court. La durée des précautions de proximité peut également être réduite.

## Exercice 3 — Étude d’un antiseptique préopératoire

Un dosage par étalonnage consiste à comparer une mesure à celles d’une gamme de concentrations connues, aux mêmes réglages. La dilution place la solution commerciale dans le domaine de la gamme. L’exploitation distingue la concentration du diiode mesuré et la concentration en masse de la polyvidone iodée indiquée sur la notice.

### Q1

> [!INDICATION]
> Chercher les deux propriétés géométriques qui permettent de reconnaître une relation de proportionnalité.

#### Solution

Sur la courbe d’étalonnage, les points sont proches d’une droite qui passe par l’origine. **L’absorbance est proportionnelle à la concentration molaire en diiode** aux réglages et dans la gamme de l’expérience. En notant $k$ le coefficient de proportionnalité, on écrit

$$A=k\,C(\mathrm{I}_2)$$

### Q2

> [!INDICATION]
> Relier le volume final de la fiole au volume de solution mère prélevé. Comparer les rapports réalisables avec le matériel proposé.

#### Solution

La quantité de diiode dans le prélèvement se conserve lors de l’ajout de solvant. Si $C_{\text{mère}}$ et $C_{\text{fille}}$ désignent les concentrations molaires, cette conservation s’écrit

$$C_{\text{mère}}V_{\text{pipette}}=C_{\text{fille}}V_{\text{fiole}}$$

Le facteur de dilution est donc le rapport du volume final au volume prélevé.

$$F=\frac{V_{\text{fiole}}}{V_{\text{pipette}}}$$

**Une pipette jaugée de 10,0 mL et une fiole jaugée de 100,0 mL conviennent.** Le rapport vaut 10. La pipette de 25,0 mL et la fiole de 250,0 mL donnent le même facteur.

### Q3

> [!INDICATION]
> Distinguer le prélèvement de solution mère, l’ajustement au volume final et l’homogénéisation.

#### Solution

1. Rincer la pipette jaugée avec un peu de solution commerciale. Avec une propipette, prélever 10,0 mL de solution commerciale au trait de la pipette.
2. Transférer le prélèvement dans une fiole jaugée de 100,0 mL. Ajouter de l’eau distillée jusqu’aux deux tiers environ et agiter pour amorcer le mélange.
3. Compléter à l’eau distillée, goutte à goutte près du trait. Placer l’œil à hauteur de celui-ci pour faire coïncider le bas du ménisque avec le trait.
4. Boucher la fiole et homogénéiser par retournements.

### Q4

> [!INDICATION]
> Partir de l’axe de la grandeur mesurée, rejoindre la droite, puis projeter le point sur l’axe de la grandeur recherchée.

#### Solution

Sur l’annexe de la page 10, placer 0,9 sur l’axe vertical de l’absorbance. Tracer une horizontale jusqu’à la droite d’étalonnage. De l’intersection, descendre à la verticale vers l’axe des concentrations. L’abscisse se trouve entre 0,004 et 0,005 mol·L⁻¹, un peu au-delà de 0,004 mol·L⁻¹.

$$\boxed{C_{\text{diluée}}(\mathrm{I}_2)\simeq4{,}3\times10^{-3}\,\mathrm{mol\,L^{-1}}}$$

### Q5

> [!INDICATION]
> Retrouver la concentration de la solution mère à partir du facteur utilisé pour préparer la solution fille.

#### Solution

La concentration commerciale est dix fois celle de la solution diluée, car le volume final a été multiplié par dix à quantité de soluté conservée.

$$C_{\text{commerciale}}(\mathrm{I}_2)=F\,C_{\text{diluée}}(\mathrm{I}_2)$$

$$C_{\text{commerciale}}(\mathrm{I}_2)\simeq10\times4{,}3\times10^{-3}\,\mathrm{mol\,L^{-1}}$$

$$\boxed{C_{\text{commerciale}}(\mathrm{I}_2)\simeq0{,}043\,\mathrm{mol\,L^{-1}}}$$

### Q6

> [!INDICATION]
> Utiliser le nombre de moles de diiode par mole de polyvidone iodée avant de convertir des moles en grammes.

#### Solution

Chaque mole de polyvidone iodée contient une mole de diiode. Les deux quantités de matière sont égales pour un même volume, donc la concentration molaire de la polyvidone iodée est d’environ 0,043 mol·L⁻¹. Pour obtenir sa concentration en masse $C_{m,\text{PI}}$, on utilise la masse molaire du complexe entier, $2363\,\mathrm{g\,mol^{-1}}$.

$$C_{m,\text{PI}}=C_{\text{PI}}M_{\text{PI}}$$

$$C_{m,\text{PI}}\simeq(0{,}043\,\mathrm{mol\,L^{-1}})(2363\,\mathrm{g\,mol^{-1}})$$

$$\boxed{C_{m,\text{PI}}\simeq102\,\mathrm{g\,L^{-1}}}$$

La valeur est gardée à ce stade pour estimer l’écart à la notice. Sa précision dépend de la lecture graphique de Q4.

### Q7

> [!INDICATION]
> Mettre la valeur de la notice et le résultat expérimental sous la même forme, par exemple en calculant une masse pour le volume indiqué.

#### Solution

La notice donne une masse pour 100 mL. On prend donc $V=0{,}100\,\mathrm{L}$ de solution.

$$m_{\text{PI}}=C_{m,\text{PI}}V$$

$$m_{\text{PI}}\simeq10{,}2\,\mathrm{g}$$

Le résultat est voisin de 10 g pour 100 mL, avec un écart d’environ 0,2 g, soit 2 %. **La mesure est cohérente avec l’indication de la notice**, à la précision de l’estimation graphique.

### Q8

> [!INDICATION]
> Repérer une étape expérimentale ou de lecture qui peut légèrement modifier la concentration estimée.

#### Solution

Le trait vertical de Q4 est placé à partir d’une intersection lue sur un graphique. L’épaisseur du tracé et le pas des graduations limitent la précision de cette abscisse. **Une légère surestimation lors de cette lecture suffit à donner une concentration en polyvidone iodée un peu supérieure à celle de la notice.** L’écart relatif se transmet lors de la multiplication par le facteur de dilution.

## Partie Biologie et physiopathologie humaines — Phtalates, dioxines et pathologies associées

## Partie 1 — Phtalates et reproduction

Le testicule est une gonade à double fonction. Il produit des gamètes dans les tubes séminifères et sécrète de la testostérone par les cellules interstitielles. Cette distinction entre les deux compartiments permet d’expliquer les conséquences de la cryptorchidie et d’interpréter les expériences hormonales.

### Action sur l’appareil génital masculin lors du développement fœtal

### Q1.1

> [!INDICATION]
> Partir de la gonade dans la bourse, puis suivre le trajet des gamètes. Repérer où les glandes annexes rejoignent les voies génitales.

#### Solution

1. **Canal déférent**, long conduit qui remonte de l’épididyme et contourne la vessie.
2. **Urètre**, conduit qui traverse la prostate puis le pénis.
3. **Pénis**, dont le trait désigne le corps de l’organe.
4. **Prépuce**, repli cutané qui recouvre le gland à l’extrémité du pénis.
5. **Méat urétral**, orifice extérieur dans le prolongement de l’urètre.
6. **Bourse ou scrotum**, enveloppe du testicule.
7. **Testicule**, organe ovoïde dans la bourse.
8. **Épididyme**, structure allongée appliquée contre le testicule et prolongée par le canal déférent.
9. **Prostate**, glande sous la vessie traversée par l’urètre.
10. **Vésicule séminale**, glande lobulée en arrière de la vessie.

### Q1.2

> [!INDICATION]
> Localiser chaque flèche par rapport à une coupe de tube. Distinguer son centre, sa couronne cellulaire et l’espace autour.

#### Solution

1. La première flèche pointe le **tissu interstitiel**, entre deux tubes séminifères. C’est là que se trouvent les cellules interstitielles de Leydig.
2. La deuxième atteint l’**épithélium germinal d’un tube séminifère**. Les cellules germinales à différents stades forment plusieurs couches.
3. La troisième se termine dans la **lumière du tube séminifère**, son espace central. Les spermatozoïdes formés sont libérés de ce côté.

### Q1.3

> [!INDICATION]
> Lire le document 1C depuis la base du tube vers la lumière. Repérer les deux endroits où une cellule donne deux cellules.

#### Solution

1. **Spermatogonie**, cellule germinale de la base du tube séminifère.
2. **Spermatocyte I** (primaire), qui entre en méiose.
3. **Spermatocytes II** (secondaires), issus de la première division.
4. **Spermatides**, cellules haploïdes issues de la seconde division.
5. **Spermatozoïdes**, issus de la différenciation des spermatides.

En **A**, la méiose I, ou division réductionnelle, sépare les chromosomes homologues. En **B**, la méiose II, ou division équationnelle, sépare les chromatides sœurs.

Un spermatocyte I peut ainsi donner quatre spermatides. Leur transformation en spermatozoïdes s’appelle la **spermiogenèse**. Elle comprend notamment la formation du flagelle.

### Q1.4

> [!INDICATION]
> Comparer l’épaisseur de l’épithélium et le contenu de la lumière dans les deux testicules. Relier ces observations à la fonction des tubes.

#### Solution

Dans le testicule sain, les tubes séminifères sont tapissés de plusieurs couches de cellules germinales et des spermatozoïdes sont visibles du côté de la lumière. Dans le testicule cryptorchide, l’épithélium séminifère est aminci, avec peu de couches cellulaires, et les lumières sont presque vides.

Les tubes séminifères sont le siège de la spermatogenèse. Leur altération réduit la production de spermatozoïdes fonctionnels. **La capacité à féconder est donc compromise, ce qui explique la stérilité décrite chez l’adulte cryptorchide.**

### Q1.5

> [!INDICATION]
> Repérer dans l’énoncé le compartiment resté fonctionnel et l’hormone qu’il sécrète.

#### Solution

Les cellules interstitielles, localisées entre les tubes séminifères, sont normales dans le cas décrit. Ces **cellules de Leydig** continuent de sécréter de la testostérone. Véhiculée par le sang, cette hormone agit sur les organes cibles et permet le développement des caractères sexuels masculins à la puberté. **Le maintien de la sécrétion hormonale explique leur développement normal.**

### Q1.6

> [!INDICATION]
> Chercher un élément directement responsable du mouvement et un élément capable de fournir l’énergie nécessaire à ce mouvement.

#### Solution

Le **flagelle**, long de 50 µm sur le document 2, contient des microtubules. Les battements du flagelle propulsent le spermatozoïde, ce qui lui permet de se déplacer vers le lieu de fécondation. La pièce intermédiaire contient de nombreuses **mitochondries**, qui fournissent de l’ATP utilisable pour ces battements. L’ultrastructure du spermatozoïde est ainsi adaptée à sa mobilité.

### Q1.7

> [!INDICATION]
> Pour la première expression, chercher le nom du processus de formation des gamètes mâles. Pour la seconde, chercher le terme médical d’une baisse de mobilité.

#### Solution

La **spermatogenèse** est la formation des spermatozoïdes à partir de cellules germinales des tubes séminifères. L’**asthénozoospermie** ou **asthénospermie** désigne une motilité réduite des spermatozoïdes.

### Régulation de la fonction reproductrice chez l’homme

### Q1.8

> [!INDICATION]
> Identifier le facteur que les chercheurs font varier et la grandeur mesurée en réponse.

#### Solution

Les deux cultures sont menées à 35 °C pendant 20 jours, dans un milieu nutritif complet. L’ajout de LH est la différence entre les deux conditions. Le milieu sans LH contient peu de testostérone, tandis que celui avec LH en contient davantage. **La LH stimule la production de testostérone dans les conditions de l’expérience.** Dans le testicule, la production de cette hormone est assurée par les cellules de Leydig, situées entre les tubes.

### Q1.9

> [!INDICATION]
> Comparer les concentrations de LH à une même date, puis relier l’écart à la conséquence hormonale de la castration.

#### Solution

Sur le document 3A, la LH fluctue dans les deux cas. Chez la souris castrée, elle reste d’environ 10 à 15 ng·mL⁻¹ au cours des mesures. Chez la souris témoin, elle se maintient autour de 1 à 2,5 ng·mL⁻¹. Au jour 2, on relève par exemple environ 15 ng·mL⁻¹ chez la souris castrée contre 2 ng·mL⁻¹ chez le témoin.

La castration supprime la production testiculaire de testostérone. La LH augmente quand ce signal disparaît, ce qui indique que ce signal freine habituellement sa sécrétion. **La testostérone exerce un rétrocontrôle négatif sur le complexe hypothalamo-hypophysaire**, qui régule la sécrétion de LH.

### Q1.10

> [!INDICATION]
> Lire deux hauteurs de barre suffisamment éloignées. Préciser les deux grandeurs, leurs unités et le sens de variation.

#### Solution

Dans le document 3B, à 5 ng·mL⁻¹ de testostérone dans le fluide séminifère, on compte environ 40 millions de spermatides matures par testicule. À 20 ng·mL⁻¹, on en compte environ 260 millions. Les valeurs intermédiaires suivent le même sens de variation.

**L’augmentation de la concentration de testostérone favorise la production de spermatides matures**, cellules qui se différencient ensuite en spermatozoïdes. Le document met ainsi en évidence l’effet favorable de la testostérone sur la spermatogenèse dans les conditions étudiées.

### Q1.11

> [!INDICATION]
> Prendre les trois conclusions précédentes. Pour chacune, tracer une flèche qui part de la cause et indiquer si elle stimule ou freine sa cible.

#### Solution

```text
Antéhypophyse ── LH (+) ──► Cellules de Leydig ──► Testostérone
Testostérone ── (+) ──► Spermatogenèse dans les tubes séminifères
Testostérone ── (−) ──► Complexe hypothalamo-hypophysaire → Sécrétion de LH réduite
```

La LH hypophysaire stimule les cellules de Leydig, qui sécrètent la testostérone. Celle-ci favorise la spermatogenèse dans les tubes séminifères. Elle freine aussi la sécrétion de LH en agissant en retour sur le complexe hypothalamo-hypophysaire. Ce rétrocontrôle limite les variations de la production hormonale.

## Partie 2A — Dioxines et cancers

Le dossier suit la voie respiratoire, puis étudie la multiplication cellulaire et la progression locale d’une tumeur. Pour argumenter à partir d’une image, partir d’un repère visible, comme une mesure d’épaisseur ou la position de la lame basale.

### Q2A.1

> [!INDICATION]
> Suivre le trajet de l’air, du carrefour situé derrière la bouche aux ramifications les plus fines de l’arbre respiratoire.

#### Solution

1. **Pharynx**, en arrière des cavités buccale et nasale.
2. **Bronchiole**, petite ramification à l’intérieur du poumon.
3. **Alvéoles pulmonaires**, regroupées en sac à l’extrémité de la ramification.
4. **Poumon droit**, visible à gauche sur le schéma de face.
5. **Bronche principale droite**, branche issue de la bifurcation de la trachée.
6. **Trachée**, conduit annelé dans l’axe du thorax.

### Q2A.2

> [!INDICATION]
> Relever la distance que doivent parcourir les gaz entre l’air de l’alvéole et le sang. Relier cette mesure à la diffusion.

#### Solution

La paroi de l’alvéole est accolée à la paroi du capillaire. Le document 4B indique une épaisseur d’environ 0,5 µm pour la barrière qui sépare l’air alvéolaire et le sang. **La faible épaisseur de la barrière facilite les échanges par diffusion.** Le dioxygène diffuse vers le sang et le dioxyde de carbone diffuse du sang vers l’air alvéolaire, suivant leurs gradients respectifs.

### Q2A.3

> [!INDICATION]
> Pour chacun des mots en gras, préciser l’échelle concernée, de la séquence d’ADN à la masse de cellules.

#### Solution

- Une **tumeur** est une masse de cellules formée par une prolifération anormale. Elle peut être bénigne ou maligne.
- Une **mutation** est une modification durable de la séquence nucléotidique de l’ADN, par exemple le remplacement d’un nucléotide.
- Un **gène** est une portion d’ADN portant une information génétique. Son expression peut conduire à la production d’un ARN fonctionnel ou d’une protéine. Les produits de certains gènes interviennent dans la régulation du cycle cellulaire.

### Q2A.4

> [!INDICATION]
> Choisir un événement net de la courbe qui se reproduit une fois par cycle. Mesurer le temps écoulé entre deux occurrences successives.

#### Solution

La courbe du document 5 présente deux retours abrupts de $2q$ à $q$. Ils correspondent à la séparation des cellules filles et se lisent vers 21 h puis vers 41–42 h. Sur l’annexe de la page 22, projeter les deux événements sur l’axe horizontal et tracer une double flèche entre les deux abscisses. **L’intervalle délimité correspond à un cycle, soit environ 21 h.**

### Q2A.5

> [!INDICATION]
> Distinguer les plateaux, la montée et le retour à la quantité initiale. Associer chaque portion à ce qui arrive à l’ADN.

#### Solution

- **G1.** Sur le plateau à $q$, jusqu’à environ 9 h, la cellule croît et la quantité d’ADN reste constante.
- **S.** La montée de $q$ à $2q$, jusque vers 15 h, montre la réplication de l’ADN. À la fin de cette phase, chaque chromosome possède deux chromatides.
- **G2.** Le plateau à $2q$, jusque vers 20 h, correspond à la préparation de la division, avec un ADN déjà répliqué.
- **M.** L’encadré autour de la chute à $q$, vers 20–22 h, correspond à la division. Les chromatides sœurs se répartissent lors de la mitose et chaque cellule fille retrouve la quantité $q$ après séparation.

Les phases **G1, S et G2** constituent l’interphase. La courbe indique une quantité d’ADN *par cellule*. La chute à la division traduit la répartition de l’ADN entre les deux cellules filles.

### Q2A.6

> [!INDICATION]
> Examiner ce que pourrait provoquer une mutation qui rend inefficace un frein à la division.

#### Solution

Des gènes produisent des protéines qui régulent le passage d’une phase du cycle à la suivante. Une mutation peut perturber ces régulations et permettre à une cellule de continuer à se diviser alors que la division devrait être arrêtée. Les descendantes de cette cellule prolifèrent à leur tour. **La multiplication incontrôlée et l’accumulation de cellules anormales forment une tumeur.**

### Q2A.7

> [!INDICATION]
> Sur chaque vignette, localiser les cellules modifiées par rapport à la lame basale. Examiner aussi l’aspect des vaisseaux.

#### Solution

- **A — Initiation.** Quelques cellules d’aspect modifié apparaissent au sein du tissu épithélial.
- **B — Promotion, avec prolifération locale.** Les cellules modifiées se multiplient et forment une masse contenue au-dessus de la lame basale, une tumeur *in situ*.
- **C — Progression invasive.** Des cellules de la tumeur franchissent la lame basale et gagnent le tissu sous-jacent. Le réseau de nouveaux vaisseaux sanguins dans la tumeur traduit une néoangiogenèse.

Au stade C, la proximité des vaisseaux sanguins et lymphatiques rend possible la dissémination de cellules tumorales et la formation de métastases à distance.

### Q2A.8

> [!INDICATION]
> Relier la couleur de la lésion sur le cliché à l’atténuation des rayons X par la tumeur et le poumon aéré.

#### Solution

En **scanographie** ou tomodensitométrie, un tube à rayons X et des détecteurs effectuent des mesures sous plusieurs angles autour du patient. À partir de l’atténuation mesurée le long des différentes trajectoires, un ordinateur reconstruit une image en coupe.

Le poumon aéré atténue peu les rayons X et apparaît sombre. La tumeur est un tissu plus dense qui atténue davantage ces rayons. Sur la coupe du document 7, elle donne une plage claire au sein du poumon, d’où le terme **opacité**.

### Q2A.9

> [!INDICATION]
> Décomposer le terme médical qui désigne un traitement par irradiation. Préciser l’effet recherché au niveau des cellules.

#### Solution

Le terme est **radiothérapie**. Les rayonnements ionisants déposent de l’énergie dans la région de la tumeur et provoquent des lésions de l’ADN. Cela empêche la multiplication des cellules cancéreuses et peut les détruire. Le ciblage de la tumeur vise à limiter les lésions des tissus sains proches. La curiethérapie de l’exercice de chimie illustre une modalité où la source est placée au voisinage des cellules à traiter.

## Partie 2B — Dioxines et diabète de type 2

Cette option relie une voie d’entrée, l’intestin, à des organes traversés par la circulation. Le diagnostic du cas proposé s’appuie ensuite sur l’hyperglycémie provoquée par voie orale (HGPO). L’expérience sur les hépatocytes explore un mécanisme susceptible d’expliquer l’hyperglycémie.

### Q2B.1

> [!INDICATION]
> Distinguer l’instrument, sa voie d’introduction et les informations qu’il permet de recueillir.

#### Solution

Un **endoscope** est un tube muni d’une source lumineuse et d’un système optique ou d’une caméra. On l’introduit dans un organe creux pour examiner la paroi et obtenir des images. Pour explorer le duodénum, le tube peut passer par la bouche, puis l’œsophage et l’estomac. L’endoscope peut aussi permettre un prélèvement de tissu pour une **biopsie**, comme celle évoquée à propos des replis de la muqueuse.

### Q2B.2

> [!INDICATION]
> Repérer ce qui augmente la surface en contact avec le contenu intestinal, puis ce qui facilite le passage vers le sang.

#### Solution

- Dans le **document 8**, les valvules conniventes sont des replis de la muqueuse portant des villosités. Ces deux niveaux de repli augmentent **la surface d’échange** avec le contenu intestinal.
- Dans le **document 9**, les villosités contiennent un réseau de capillaires proche de l’épithélium. La faible distance entre la lumière intestinale et les capillaires facilite **le passage des substances absorbées puis leur transport par le sang**.

### Q2B.3

> [!INDICATION]
> Identifier un vaisseau par son point de départ et son point d’arrivée. Distinguer le circuit pulmonaire du trajet entre l’intestin et le foie.

#### Solution

- La **veine porte-hépatique** est le vaisseau qui part des capillaires de l’intestin et rejoint directement le réseau capillaire du foie.
- La **veine sus-hépatique** sort du foie et rejoint le retour veineux systémique vers le cœur droit.
- L’**aorte** est le gros tronc qui part du ventricule gauche et donne des branches vers l’encéphale, l’abdomen et les autres territoires représentés. Elle se trouve à droite sur le dessin.
- La **veine pulmonaire** revient du poumon jusqu’à l’oreillette gauche, à droite de la boucle pulmonaire.
- L’**artère pulmonaire** va du ventricule droit jusqu’au poumon, à gauche de la boucle pulmonaire.

> [!METHODE]
> Une artère part du cœur et une veine y ramène le sang dans le circuit général. Appliquer ce sens de circulation à l’artère et à la veine pulmonaires. La veine porte est un cas particulier qui relie deux réseaux capillaires, intestinal puis hépatique.

### Q2B.4

> [!INDICATION]
> Placer le départ sur le réseau sanguin de la villosité. Pour le trajet après le foie, suivre d’abord le retour veineux puis le trajet que le sang effectue avant d’entrer dans l’aorte.

#### Solution

Dans la villosité agrandie, le trajet demandé commence au niveau des **capillaires sanguins**, puis suit la veinule mésentérique. Sur le schéma général, tracer le trajet de l’intestin vers le foie par la veine porte. Poursuivre le fléchage vers le cœur droit, les poumons, le cœur gauche, puis le tissu adipeux.

```text
Capillaires de la villosité → Veinule mésentérique → Veine porte-hépatique
→ Capillaires du foie → Veine sus-hépatique → Veine cave inférieure
→ Oreillette droite → Ventricule droit → Artère pulmonaire
→ Capillaires pulmonaires → Veine pulmonaire
→ Oreillette gauche → Ventricule gauche → Aorte
→ Branche artérielle → Capillaires du tissu adipeux
```

### Q2B.5

> [!INDICATION]
> Reconnaître les deux liquides biologiques désignés par les suffixes et l’organe désigné par le préfixe de « hépatocyte ».

#### Solution

- La **glycémie** est la concentration de glucose dans le sang.
- La **glycosurie** désigne la présence de glucose dans les urines. Le document 10 donne la concentration urinaire en glucose.
- Un **hépatocyte** est une cellule du foie. Les hépatocytes participent notamment au stockage du glucose sous forme de glycogène.

### Q2B.6

> [!INDICATION]
> Comparer les deux glycémies avant l’ingestion, pendant la hausse et à la date prévue par le critère diagnostique.

#### Solution

Au départ, la glycémie du patient est de 8,34 mmol·L⁻¹, contre 5,56 mmol·L⁻¹ chez le témoin. Chez les deux sujets, la glycémie augmente après l’ingestion de glucose. À 60 min, celle du patient atteint 15,57 mmol·L⁻¹ et celle du témoin 8,45 mmol·L⁻¹.

Le patient reste à 15,57 mmol·L⁻¹ jusqu’à 90 min, puis sa glycémie décroît lentement. À 120 min, elle vaut 14,45 mmol·L⁻¹ contre 6,12 mmol·L⁻¹ pour le témoin. À 240 min, celle du témoin revient à sa valeur initiale, 5,56 mmol·L⁻¹, tandis que celle du patient atteint encore 10,56 mmol·L⁻¹.

Le seuil fourni s’applique à deux heures, soit 120 min. À cette date, les 14,45 mmol·L⁻¹ du patient dépassent le seuil de 11,1 mmol·L⁻¹. **Le test du patient est positif selon le critère de diabète fixé par le sujet.**

### Q2B.7

> [!INDICATION]
> Relever quand le glucose apparaît dans les urines du patient. Comparer les évolutions ultérieures du glucose sanguin et urinaire.

#### Solution

La glycosurie du témoin est nulle pendant tout le test. Chez le patient, elle passe de 0 à 11,12 mmol·L⁻¹ entre 0 et 30 min, pendant que la glycémie augmente de 8,34 à 10,00 mmol·L⁻¹. La glycosurie atteint 38,92 mmol·L⁻¹ à 90 et 120 min. Elle décroît ensuite jusqu’à 19,46 mmol·L⁻¹ à 240 min, pendant que la glycémie baisse.

Le glucose filtré au niveau du rein est normalement réabsorbé vers le sang. Lors d’une hyperglycémie suffisante, la quantité de glucose filtrée dépasse la capacité de réabsorption des tubules. **Le glucose excédentaire apparaît alors dans les urines.**

### Q2B.8

> [!INDICATION]
> Relier le signal hormonal à son récepteur, puis à la forme sous laquelle le foie peut stocker le glucose.

#### Solution

Lorsque la glycémie s’élève, les cellules bêta du pancréas sécrètent davantage d’insuline dans le sang. L’insuline se fixe à des récepteurs spécifiques de la membrane des hépatocytes. Le signal qui en résulte stimule la **glycogénogenèse** (formation de glycogène à partir du glucose) et réduit la production et la libération de glucose par le foie. **Cette action contribue à ramener la glycémie vers sa valeur de régulation.**

### Q2B.9

> [!INDICATION]
> Comparer le sens des variations, puis lire séparément la hauteur et le début de chaque plateau.

#### Solution

La quantité d’insuline fixée augmente au début dans les deux groupes, puis se stabilise. Dans le document 11, les hépatocytes de la souris diabétique atteignent un plateau vers 25 min, à environ $7\times10^{-12}\,\mathrm{mol}$ par mg de protéines. Chez la souris non diabétique, la quantité fixée continue d’augmenter jusque vers 45 min et atteint un plateau d’environ $28\times10^{-12}\,\mathrm{mol}$ par mg de protéines.

**La quantité d’insuline fixée est donc environ quatre fois plus faible au plateau chez la souris diabétique.** Elle se stabilise également plus tôt.

### Q2B.10

> [!INDICATION]
> Confronter l’insulinémie du patient au fonctionnement de ses cellules cibles. Utiliser l’expérience chez la souris pour proposer un mécanisme possible.

#### Solution

L’insulinémie du patient se situe dans les valeurs de référence malgré la glycémie élevée. Le document 11 montre que les hépatocytes des souris diabétiques fixent moins d’insuline que ceux des souris non diabétiques. Une hypothèse est que, chez le patient, **une moindre fixation de l’insuline sur les hépatocytes**, par exemple liée à un nombre réduit de récepteurs fonctionnels, diminue la réponse au signal hormonal.

Le foie stockerait alors moins de glucose sous forme de glycogène et réduirait moins sa libération de glucose. Cette **insulinorésistance hépatique** pourrait contribuer à expliquer l’hyperglycémie persistante et serait compatible avec un diabète de type 2.

## Synthèse

> [!INDICATION]
> Pour chaque substance, construire une chaîne reliant la voie d’exposition, les organes atteints, la perturbation et ses conséquences. Utiliser les données de la partie 1 et de l’option choisie.

#### Solution

**Avec la partie 2A.** Les phtalates peuvent franchir la barrière placentaire et perturber le développement des testicules du fœtus, avec un risque de cryptorchidie. L’atteinte des tubes séminifères perturbe alors la formation des spermatozoïdes et compromet la fertilité. L’étude *in vitro* citée montre aussi une baisse de 30 % de la production de testostérone sous l’effet des phtalates. Des dioxines inhalées atteignent les poumons et peuvent gagner d’autres organes par le sang. Dans le poumon, un dérèglement du cycle cellulaire peut conduire à une tumeur invasive. L’exposition aux dioxines constitue un facteur de risque possible de cancer.

**Avec la partie 2B.** Les phtalates peuvent atteindre les testicules du fœtus après passage du placenta. Une perturbation de leur développement peut entraîner une cryptorchidie et une diminution de la fertilité par atteinte de la spermatogenèse. L’étude *in vitro* citée documente aussi une diminution de 30 % de la production de testostérone. Les dioxines ingérées peuvent traverser la muqueuse intestinale, gagner le foie par la veine porte et atteindre le tissu adipeux par le sang. Une réponse diminuée des hépatocytes à l’insuline peut contribuer à une hyperglycémie persistante et au diabète de type 2. L’exposition aux dioxines est un facteur de risque possible.

> [!METHODE]
> À l’échelle systémique, relier les organes entre eux par un trajet ou un signal hormonal. Employer des formulations comme « peut contribuer » lorsqu’un document évoque une association ou qu’un mécanisme est proposé à partir d’un modèle animal.

## Bilan

- **Calculer avec les unités.** Convertir le volume dans l’unité de la concentration, passer d’un pourcentage à une fraction et rapporter un apport à la masse corporelle avant de le comparer à la DJT.
- **Passer d’un axe à l’autre.** Sur une courbe de décroissance ou d’étalonnage, marquer la valeur de départ, l’intersection et sa projection. Identifier la grandeur et l’unité de l’abscisse obtenue avant de l’utiliser dans un calcul.
- **Interpréter un document biologique.** Comparer une même grandeur chez le sujet étudié et le témoin, relever une valeur caractéristique puis expliquer l’écart. Pour un schéma anatomique, repérer la position des organes et le sens des circulations.
- **Relier une structure à sa fonction.** Revoir la double fonction du testicule, le rôle de la faible épaisseur des surfaces d’échange et la fixation d’une hormone à ses récepteurs. Ces trois principes expliquent respectivement les résultats sur la fertilité, l’absorption et la réponse hépatique à l’insuline.

# ENS de Lyon Second concours — Biologie-biochimie 2003 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve commune aux ENS d’Ulm et de Lyon dure trois heures. La calculatrice est autorisée. La partie A (Q1 à Q7) part des rythmes d’activité chez le hamster, localise un centre de commande et étudie l’enzyme touchée par la mutation *tau*. La partie B (Q8 à Q18) combine génétique, rapporteurs transcriptionnels et mesures d’ARN ou de protéines chez la souris. La partie C (Q19 et Q20) demande de relier ces résultats dans un modèle de l’horloge circadienne.

Les premières lectures d’actogrammes, le croisement de Q3 et les contrôles de Q9 et de Q14 sont accessibles en peu de temps. Réserver du temps à Q20 pour établir les deux schémas et justifier leurs flèches. Au fil de la lecture, noter pour chaque figure la variable mesurée, le tissu, le génotype et la condition témoin. Ces repères servent notamment à comparer les figures 13 et 16 en Q15.

## Partie A

**Rappels de cours.** La période est la durée entre deux occurrences successives du même repère, par exemple le début d’un épisode d’activité. La phase situe cet événement dans le cycle. En libre cours, on mesure la période propre de l’oscillation dans un environnement constant. Sous un cycle d’éclairement, on peut examiner aussi le maintien d’une phase stable par rapport aux transitions lumineuses.

### Q1

> [!INDICATION]
> Dans chaque panneau, suivre le bord correspondant au début de l’activité. Lire l’abscisse et les jours pendant lesquels sa position évolue.

> [!INDICATION]
> Dans A, comparer le nombre d’épisodes par jour avant et après le changement. Dans B, chercher le moment où le nouvel horaire d’activité devient stable.

#### Solution

**Panneau A.** En alternance jour/nuit, l’activité se concentre dans les rectangles noirs, qui repèrent la nuit. L’obscurité devient permanente au huitième jour. On continue pourtant de voir un épisode principal par jour, avec une période de libre cours voisine de 24 h. **L’animal entretient lui-même un rythme circadien en l’absence de cycle lumineux.**

**Panneau B.** Le début de l’activité coïncide initialement avec le début de la nuit, vers 21 h. À partir du dix-huitième jour, la nuit commence à 15 h. Le début de l’activité ne prend sa nouvelle position qu’au terme d’une avance progressive sur plusieurs jours. Le nouvel horaire s’établit vers le nouveau début de la phase obscure. **La lumière est un synchroniseur du rythme, qui se recale avec un délai.** Le décalage horaire après un voyage rapide vers l’est correspond aussi à une avance de l’heure locale à laquelle l’organisme s’adapte progressivement.

> [!METHODE]
> Sur un actogramme à double présentation, la moitié droite d’une ligne est reportée à gauche de la suivante. Pour suivre la phase, comparer le même front d’activité de ligne en ligne. Les deux moitiés servent à voir une dérive même lorsqu’elle traverse la limite de la journée.

### Q2

> [!INDICATION]
> Pour chaque génotype, choisir une série continue de débuts d’activité et suivre son inclinaison du haut vers le bas.

> [!INDICATION]
> À chaque changement de ligne, le repère horizontal avance de 24 h. Comparer cette avance à l’intervalle séparant deux débuts d’activité.

#### Solution

En obscurité constante, des épisodes récurrents sont visibles dans les trois panneaux. Le profil du sauvage (A) est presque vertical. La période est donc proche de 24 h. L’abscisse du début de l’activité diminue jour après jour chez les descendants (B) et plus rapidement chez les homozygotes *tau* (C).

Pour une abscisse mesurée en heures, si $d$ désigne le déplacement signé du début de l’activité d’une ligne à la suivante, la période libre $T$ se lit ainsi.

$$
T=24\,\mathrm{h}+d
$$

Un déplacement vers la gauche donne un $d$ négatif. Le changement est donc un raccourcissement de période, d’autant plus marqué que la dérive journalière est grande. Le croisement d’un homozygote sauvage avec un homozygote mutant donne des descendants hétérozygotes. **Leur période est intermédiaire, ce qui indique un effet du nombre de copies de l’allèle *tau*.** Les valeurs voisines de 24 h, 22 h et 20 h, dans cet ordre, sont étayées par les trois groupes de la figure 4. Les pentes de la figure 3 suffisent ici à classer les périodes.

### Q3

> [!INDICATION]
> Repérer les modes de l’histogramme, puis rechercher le phénotype de la figure 3 que chacun représente.

> [!INDICATION]
> Établir les combinaisons d’allèles attendues si chaque parent du nouveau croisement est hétérozygote. Comparer les parts attendues à l’allure d’ensemble des groupes de barres.

#### Solution

L’histogramme est trimodal. Le groupe proche de 20 h correspond au phénotype des homozygotes *tau*, celui proche de 22 h au phénotype des hétérozygotes et celui proche de 24 h au phénotype sauvage. Le groupe médian est le plus important. La dispersion et les zones de transition empêchent une attribution certaine du génotype à chaque barre.

Dans un modèle monogénique, chaque parent hétérozygote produit pour moitié des gamètes sauvages et pour moitié des gamètes *tau*. Les combinaisons des gamètes conduisent aux proportions et effectifs théoriques suivants.

| Génotype attendu | Proportion | Effectif attendu sur 237 | Période caractéristique |
| --- | ---: | ---: | ---: |
| *tau/tau* | 1/4 | ≈ 59 | ≈ 20 h |
| *tau*/+ | 1/2 | ≈ 119 | ≈ 22 h |
| +/+ | 1/4 | ≈ 59 | ≈ 24 h |

**Une ségrégation à un locus avec dominance incomplète rend compte des trois phénotypes.** Le phénotype intermédiaire des hétérozygotes est l’indice de la dominance incomplète. La répartition des barres apporte une concordance qualitative avec la ségrégation attendue.

> [!PIEGE]
> Un groupe couvre plusieurs classes de l’histogramme. La hauteur de la barre la plus élevée d’un groupe donne l’effectif d’une classe étroite de périodes. L’effectif du groupe doit se lire en cumulant les classes pertinentes.

### Q4

> [!INDICATION]
> Suivre le trajet de l’information depuis le promoteur de *Per1* jusqu’au signal enregistré. Repérer ensuite la fréquence et la durée des oscillations dans chaque explant.

> [!INDICATION]
> Dans le foie, comparer la succession des pics de part et d’autre de l’ajout de milieu frais.

#### Solution

Le promoteur de *Per1* commande la transcription du gène de la luciférase. La traduction produit une enzyme qui convertit un substrat en émettant de la lumière. **Les oscillations lumineuses renseignent indirectement sur les oscillations de l’activité du promoteur de *Per1*.** Le signal dépend également de la quantité et de la durée de vie de la luciférase ainsi que des conditions de mesure.

Dans les NSC, le signal présente des maxima espacés d’environ un jour. L’amplitude diminue lors des premiers jours, puis des oscillations de faible amplitude sont encore visibles entre les jours 29 et 32. La figure comporte une coupure entre les deux fenêtres d’observation. La persistance des oscillations dans un explant isolé sous les différentes conditions lumineuses testées établit une **capacité d’oscillation entretenue dans les NSC**.

Dans le foie, des oscillations quotidiennes sont d’abord visibles, puis s’amortissent jusqu’à devenir indécelables. L’ajout de milieu frais au jour 6 est suivi d’une nouvelle série de maxima espacés d’environ un jour. L’explant hépatique garde donc une capacité oscillante. L’amortissement peut correspondre à une perte de synchronie entre cellules ou à une diminution de leurs oscillations individuelles. Le renouvellement du milieu peut relancer des oscillations ou remettre les cellules en phase. Il combine plusieurs changements, dont l’apport de sérum, ce qui laisse ouvert le rôle de chacun.

> [!METHODE]
> Comparer la durée, la phase et l’espacement des pics à l’intérieur de chaque tracé. La légende précise que les niveaux absolus de luminescence des deux tissus ont été mesurés dans des conditions qui interdisent de les comparer directement.

### Q5

> [!INDICATION]
> Lire le pic circadien du spectre à chacune des trois étapes. Chercher quel génotype peut expliquer la période finale.

> [!INDICATION]
> Examiner ce que la capsule permet d’exclure comme voie de transmission directe entre les cellules du greffon et les tissus du receveur.

#### Solution

**(1) Lésion et restauration.** Avec des NSC intacts, l’activité du receveur *tau* a une période de 21,4 h dans l’obscurité constante. La lésion désorganise la succession des épisodes. Le hamster bouge toujours, mais le pic circadien qui précédait la lésion disparaît. Après la greffe de NSC sauvages, un rythme s’établit avec une période de 24,0 h. **Les NSC sont nécessaires à l’organisation circadienne de l’activité locomotrice dans cette expérience, et le greffon suffit à la rétablir avec sa propre période.**

La paroi de la capsule empêche les axones et les dendrites des NSC greffés de traverser. Le rétablissement du rythme est donc compatible avec une substance diffusible libérée par le greffon et relayée ensuite dans l’organisme. L’expérience établit la possibilité d’une commande sans connexions neuronales directes du greffon. Elle laisse ouvertes l’identité du signal et les voies que les NSC utilisent chez un animal intact.

**(2) Intérêt du mutant.** La différence de période entre les NSC du receveur et ceux du donneur sert de marqueur fonctionnel. Chez un receveur sauvage, un rythme voisin de 24 h après greffe pourrait être produit par le greffon ou par des NSC résiduels. Ici, la reprise à 24,0 h après une période initiale de 21,4 h indique que le greffon impose la période restaurée.

### Q6

> [!INDICATION]
> Dessiner l’adénosine et numéroter les phosphates à partir du ribose. Suivre l’atome marqué au cours du transfert sur le substrat.

> [!INDICATION]
> Pour attribuer la bande radioactive située au-dessus de la caséine, comparer sa migration avec celle des bandes reconnues par les anticorps. Examiner ensuite l’effet de la phosphatase.

#### Solution

**(1) Structure.** L’adénine se lie par son N9 au C1′ du β-D-ribofuranose. Le ribose conserve ses hydroxyles en 2′ et 3′. Son C5′ porte un oxygène engagé dans une liaison phosphoester avec le phosphate α. Les deux liaisons P–O–P relient α à β, puis β à γ. L’atome ³²P est le phosphore du dernier groupe.

```text
Adénine (N9)–(C1′) ribose (C5′)–O–Pα–O–Pβ–O–³²Pγ
```

**(2) Activité mesurée.** Une protéine kinase transfère le phosphate γ de l’ATP sur un accepteur protéique. L’ATP devient ADP. La radioactivité détectée à hauteur de l’α-caséine après séparation des protéines suit le phosphate incorporé au substrat.

**(3) Justification du test.** La séquence a permis d’identifier le produit du gène comme CKIε, de la famille des caséine kinases de type I. La comparaison avec des kinases déjà caractérisées fournit l’hypothèse d’un transfert de phosphate depuis l’ATP. Le substrat α-caséine permet de tester cette activité pour les deux formes de CKIε dans les mêmes conditions.

**(4) Acides aminés.** Le squelette commun est $^{+}\mathrm{H_3N}{-}\mathrm{CH}(R){-}\mathrm{COO}^{-}$ sous forme zwitterionique. Les groupes hydroxyles sont portés par les chaînes latérales suivantes.

| Acide aminé | Chaîne latérale $R$ | Nature de l’hydroxyle |
| --- | --- | --- |
| Sérine | $-\mathrm{CH_2OH}$ | Alcool primaire |
| Thréonine | $-\mathrm{CH(OH)CH_3}$ | Alcool secondaire |
| Tyrosine | $-\mathrm{CH_2}{-}\mathrm{C_6H_4}{-}\mathrm{OH}$ | Phénol, avec OH en para |

Les résidus cibles caractéristiques d’une kinase de la famille CKIε sont les sérines et les thréonines. Les essais de la figure 7 détectent une phosphorylation sur la protéine entière et ne localisent pas les résidus modifiés.

**(5) Phosphorylation et autophosphorylation.** L’autoradiographie révèle deux bandes pour chaque enzyme. La bande basse est la caséine indiquée par la flèche. La bande haute migre comme la forme lente de CKIε reconnue par l’anticorps anti-N-terminal. Cette forme lente n’est plus détectée après PP2B, alors que la bande rapide autour de 50 kDa reste visible. PP2B hydrolyse les liaisons phosphoesters. **Le retard de CKIε est lié à sa phosphorylation et son marquage s’explique par une autophosphorylation.** La forme lente n’est pas reconnue par l’anti-C-terminal, ce qui suggère une modification de la reconnaissance de cet épitope lors de la phosphorylation. Les figures ne cartographient pas le site de phosphorylation.

En autoradiographie, la caséine et la forme lente de CKIε sont moins intensément marquées dans la condition *tau*. **La mutation laisse subsister des activités de phosphorylation et d’autophosphorylation, avec un marquage plus faible dans ces conditions.** La question suivante permet de quantifier l’effet cinétique pour la caséine.

> [!METHODE]
> L’autoradiographie de A localise les protéines qui portent le phosphate marqué. Le western blot de B localise les formes reconnues par chaque anticorps. C’est la concordance des positions des bandes, jointe à l’effet de PP2B, qui permet de les interpréter.

### Q7

> [!INDICATION]
> Écrire l’expression de Michaelis et Menten en fonction de la concentration de caséine. Prendre son inverse et identifier le coefficient directeur et l’ordonnée à l’origine.

> [!INDICATION]
> Prolonger les droites de tendance jusqu’aux deux axes. Les points pleins et les cercles vides constituent deux séries distinctes.

#### Solution

À concentration d’ATP fixée, on décrit l’effet de la concentration de caséine $[S]$ sur la vitesse initiale $v$ par la relation suivante, avec des paramètres apparents pour la caséine.

$$
v=\frac{V_m[S]}{K_m+[S]}
$$

La figure 8 porte en abscisse l’inverse de la concentration et en ordonnée l’inverse de la vitesse. Cette représentation de Lineweaver et Burk vérifie

$$
\frac{1}{v}=\frac{K_m}{V_m}\frac{1}{[S]}+\frac{1}{V_m}
$$

En notant $b$ l’ordonnée à l’origine et $x_0$ l’abscisse à laquelle la droite coupe l’axe horizontal, on obtient les deux paramètres par inversion.

$$
V_m=\frac{1}{b}
$$

$$
K_m=-\frac{1}{x_0}
$$

Les six points de chaque série permettent de tracer une droite approchée. En notant $U$ l’unité de vitesse portée par la figure, en µmol par µg d’enzyme et par 5 min, on obtient les estimations suivantes.

| Enzyme | Ordonnée à l’origine ($U^{-1}$) | Abscisse à l’origine (µM⁻¹) | Vitesse maximale ($U$) | $K_m$ (µM) |
| --- | ---: | ---: | ---: | ---: |
| Sauvage, points pleins | 0,0025 | −0,018 | ≈ 400 | ≈ 55 |
| *tau*, cercles vides | 0,021 | −0,042 | ≈ 47 | ≈ 24 |

**La vitesse maximale de la forme *tau* est environ huit fois plus petite. Son $K_m$ apparent pour la caséine est environ deux fois plus petit.** La concentration nécessaire à la demi-vitesse maximale est plus faible pour la forme mutante, mais sa propre demi-vitesse est également beaucoup plus faible. Aux concentrations testées, la forme *tau* phosphoryle donc la caséine plus lentement.

> [!PIEGE]
> Le paramètre $K_m$ est défini à partir de la vitesse et dépend de plusieurs étapes de la réaction. Une diminution de $K_m$ ne suffit pas à établir une augmentation de l’affinité de liaison. L’intersection extrapolée avec l’axe des ordonnées est très proche de zéro pour le sauvage. Son inverse doit rester un ordre de grandeur.

## Partie B

**Rappels de cours.** Un activateur transcriptionnel peut reconnaître l’ADN, s’associer à un partenaire et recruter la machinerie de transcription par des domaines distincts. Ici, l’énoncé associe à CLOCK un domaine basique hélice-boucle-hélice, un domaine PAS et un domaine d’activation. Un rapporteur renseigne sur la fonction testée par le montage. Le résultat prend son sens en identifiant le domaine apporté par les fusions et le signal attendu dans le contrôle.

### Q8

> [!INDICATION]
> Dans la figure 9, comparer d’abord les témoins, puis comparer chaque génotype avec et sans transgène.

> [!INDICATION]
> Repérer les génotypes qui ont le même nombre de copies sauvages de *Clock* mais des nombres différents de copies mutantes.

#### Solution

Chez les témoins mesurés en obscurité constante, l’allongement de la période augmente avec le nombre d’allèles mutants. Les moyennes lues sur la figure sont voisines de 23,5 h pour +/+, 24,2 h pour *Clock*/+ et 27,5 h pour *Clock/Clock*. Avec trois copies du transgène sauvage, les trois périodes se rapprochent d’environ 23 h. Le transgène raccourcit même légèrement la période du sauvage. **Des copies sauvages supplémentaires compensent l’allongement de période lié à *Clock*.**

Le génotype *Clock* −/W¹⁹ᴴ porte un allèle mutant et une délétion, alors que *Clock* −/− porte deux allèles mutants. Tous deux sont dépourvus de copie sauvage. Le phénotype est plus sévère avec deux copies de l’allèle mutant qu’avec une seule. En comparaison, la présence d’une copie sauvage chez *Clock* −/+ atténue encore le phénotype. Un modèle où chaque allèle mutant équivaudrait simplement à l’absence de produit fonctionnel expliquerait mal la différence entre la délétion et l’allèle mutant à dosage sauvage égal.

**L’allèle est compatible avec un antimorphe, ou dominant négatif.** La protéine mutante gênerait le fonctionnement de l’horloge et cet effet serait compensé par un excès de produit sauvage. La génétique indique un effet propre du produit mutant. Les essais suivants permettent de proposer son mécanisme.

### Q9

> [!INDICATION]
> Dans le montage à deux hybrides, identifier la fusion qui accroche l’appât au promoteur et celle qui apporte le domaine activateur. Chercher quelle association réunit les deux fonctions.

#### Solution

LEXA–CLOCK (tableau 1) ou LEXA–CLOCKΔ19 (tableau 2) fournit l’appât retenu au promoteur du rapporteur. La β-galactosidase est produite si le partenaire testé est recruté avec son domaine VP16. Avec VP16 seul, le résultat est négatif pour les deux appâts. Ce contrôle vérifie que le reporter ne s’active pas par le seul ajout du domaine activateur libre.

VP16–BMAL1 rend le test positif dans les deux cas. Les fusions VP16–CLOCK et VP16–CLOCKΔ19 restent négatives avec les deux appâts. **Le test met en évidence l’association de BMAL1 à CLOCK ou à CLOCKΔ19.** Il ne détecte d’association ni entre deux formes identiques de CLOCK, ni entre les formes sauvage et mutante. La disparition de 51 acides aminés chez CLOCKΔ19 laisse donc possible la dimérisation avec BMAL1.

> [!PIEGE]
> Un résultat négatif est borné par la sensibilité et les conditions du montage. La présence d’une association avec BMAL1 permet de conclure qu’une fonction d’interaction est conservée. Le tableau ne localise pas à lui seul les résidus responsables de cette association.

### Q10

> [!INDICATION]
> Comparer le rôle de VP16 dans le tableau 3 et les protéines présentes dans les conditions de la figure 11. Quelle fonction du facteur testé le domaine VP16 peut-il suppléer ?

> [!INDICATION]
> Examiner la réponse du promoteur quand chaque protéine sauvage est seule, puis quand les deux sont présentes. Identifier les conditions réellement comparées avec CLOCKΔ19.

#### Solution

**Reconnaissance du promoteur.** CLOCK et CLOCKΔ19 donnent chacun un signal positif en présence de BMAL1–VP16. VP16 seul donne dans les deux cas un résultat négatif. BMAL1 peut s’associer aux deux formes de CLOCK (Q9), et son domaine VP16 fournit l’activité de transactivation dans cet essai. On en déduit que les deux complexes peuvent recruter un activateur au promoteur de *Per1*. Cela indique une reconnaissance du promoteur conservée au niveau du complexe contenant CLOCKΔ19. Le montage ne précise pas quelle sous-unité touche l’ADN. Un contrôle avec BMAL1–VP16 sans l’un des facteurs testés renseignerait sur sa contribution propre.

**Activation transcriptionnelle.** Dans la figure 11, CLOCK seul et BMAL1 seul donnent des signaux voisins du niveau basal, tandis que leur association donne un signal proche de 14 unités arbitraires. La combinaison CLOCKΔ19–BMAL1 présente un signal proche du fond. **Les facteurs sauvages coopèrent pour activer le promoteur de *Per1*. La lésion de CLOCKΔ19 compromet la transactivation alors que le partenaire et la cible peuvent être reconnus.** Une forme mutante qui mobilise BMAL1 ou occupe le promoteur avec lui sans activer le gène peut gêner le complexe fonctionnel. Ce modèle donne un sens aux résultats génétiques de Q8.

**Portée.** Les protéines sont produites fortement et en continu à partir de plasmides dans des cellules en culture. Il faut tenir compte de l’abondance et de la localisation des protéines exprimées, des facteurs endogènes et de la qualité de la transfection. Un promoteur placé devant un rapporteur est aussi dans un contexte différent de celui du gène chromosomique. Enfin, la figure 11 teste CLOCK et CLOCKΔ19 séparément avec BMAL1. La compétition postulée pourrait être examinée en mesurant l’activation par le couple sauvage lorsque la quantité de CLOCKΔ19 varie.

### Q11

> [!INDICATION]
> Dans la figure 12, prendre CLOCK et BMAL1 ensemble comme référence pour évaluer l’effet de chaque protéine ajoutée.

> [!INDICATION]
> Dans la figure 13, relever pour chaque transcrit les moments du maximum et du minimum avant de comparer mutant et sauvage.

#### Solution

**Rapporteur de la figure 12.** Le témoin donne environ une unité d’émission lumineuse. En présence de CLOCK–BMAL1, le signal monte à près de cinq unités. Avec PER1 en plus, il retombe à un peu plus de trois unités. Avec CRY1 ou CRY2, il revient près du niveau témoin. **CRY1 et CRY2 inhibent fortement l’activation du promoteur de *Per1* par CLOCK–BMAL1. PER1 l’atténue partiellement dans ce montage.** L’expérience mesure l’effet fonctionnel des protéines sur le promoteur. Elle ne précise pas le mécanisme de l’inhibition.

**Transcrits des NSC dans la figure 13.** Les souris ont été placées en obscurité constante après entraînement. Les mesures d’hybridation *in situ* renseignent sur l’accumulation des ARNm. Les rectangles servent de repères de jour et de nuit subjectifs. Chez le sauvage, le pic de *Cry1* est voisin de CT9, alors que *Bmal1* est bas vers CT6–CT9 et élevé vers CT15–CT18. *Cry2* fluctue avec un profil moins marqué que *Cry1*. *Clock* reste relativement stable.

Chez les homozygotes *Clock* mutants, le maximum habituel de *Cry1* est très diminué et le signal *Cry2* est généralement plus faible. Le maximum tardif de *Bmal1* est atténué. Le profil de *Clock* se maintient globalement. **La mutation altère le niveau et le profil temporel de plusieurs ARNm des NSC.** L’absence de différence marquée sur l’ARNm de *Clock* est cohérente avec une mutation qui atteint la fonction de la protéine.

> [!METHODE]
> Une baisse au moment du pic sauvage peut correspondre à un pic plus faible, à un décalage du pic ou aux deux. Décrire le profil entier à partir des points disponibles. Les barres d’erreur de la figure 13 représentent des écarts types. Elles ne constituent pas un test de significativité.

### Q12

> [!INDICATION]
> Pour chaque groupe de gènes, rapprocher la composition de son promoteur, l’effet d’une modification de cette séquence et les fonctions conservées par CLOCKΔ19.

#### Solution

Une E-box est une séquence d’ADN régulatrice. Sa mutation réduit fortement l’activation de *Per1*, *Per2*, *Cry1* et *Cry2* par CLOCK et BMAL1. Elle fournit donc un site de reconnaissance plausible pour le complexe activateur. La mutation *Clock* produit une protéine capable de s’associer à BMAL1 et dont le complexe peut encore être recruté sur le promoteur de *Per1* (Q9 et Q10). Ce complexe active mal la transcription. En présence de CLOCK sauvage, le mutant pourrait aussi entrer en compétition pour BMAL1 ou pour l’occupation des sites. **L’effet de *Clock* sur *Per* et *Cry* s’explique par une diminution de la transactivation au niveau des E-box.**

Pour *Bmal1*, l’absence apparente d’E-box invite à proposer une régulation indirecte. Un gène activé par CLOCK–BMAL1 pourrait coder un facteur agissant ensuite sur *Bmal1*. Un activateur moins exprimé ou un répresseur dont le profil temporel change peut expliquer une partie du profil observé. **La variation de *Bmal1* peut ainsi résulter d’un relais transcriptionnel.** Les expériences suivantes testent l’un des relais possibles dans le foie.

### Q13

> [!INDICATION]
> Repérer la sonde libre. Pour les bandes retardées, comparer à la fois l’heure de prélèvement, le génotype et l’effet de la déprotéinisation.

#### Solution

Le western blot de la figure 14 montre la protéine REV-ERBα dans le foie sauvage à 6 h et 10 h parmi les temps mesurés. Dans la figure 15, la sonde radiomarquée correspond à un fragment de la région promotrice de *Bmal1*. Dans un gel non dénaturant, une protéine liée à la sonde forme un complexe dont la mobilité diffère de celle de la sonde libre. Le traitement au phénol, qui déprotéinise l’échantillon, fait disparaître les bandes retardées. Le retard dépend donc d’une association avec des protéines.

À 8 h et 12 h, un complexe particulièrement retardé est détecté chez le sauvage et absent chez le mutant *Rev-erbα* −/−. À 0 h, 4 h, 16 h et 20 h, une bande moins retardée existe dans les deux génotypes. La présence de la forme la plus retardée se situe dans une fenêtre de temps voisine de celle où la protéine est détectée par western blot.

**La formation du complexe le plus retardé dépend de REV-ERBα.** La protéine peut se lier au promoteur ou participer à la formation d’un complexe qui s’y lie. Une différence de mobilité détecte l’association. Il faudrait caractériser le complexe pour établir un contact direct avec l’ADN et mesurer l’expression de *Bmal1* pour déterminer le signe de la régulation.

### Q14

> [!INDICATION]
> Pour décrire le Northern, partir d’un mélange d’ARN et expliquer comment la séparation et la sonde permettent d’identifier un transcrit précis.

> [!INDICATION]
> Comparer les deux génotypes en utilisant le 18S comme référence. Revenir aux heures de formation du complexe de la figure 15.

#### Solution

**Principe du Northern.** Les ARN extraits des échantillons sont séparés selon leur taille par électrophorèse en conditions dénaturantes, qui limitent l’influence de leurs structures secondaires. On les transfère et on les fixe sur une membrane. Une sonde marquée complémentaire du transcrit s’hybride avec lui. Après lavage des sondes non liées, la détection du marqueur révèle la position et l’abondance relative de l’ARN. La comparaison des intensités suppose que le signal reste dans le domaine de mesure utile.

**Référence 18S.** Le signal de l’ARNr 18S est comparable dans tous les couloirs. Il atteste que des quantités semblables d’ARN ont été chargées et transférées et fournit une référence pour comparer les signaux *Bmal1*. Les variations nettes de *Bmal1* restent visibles une fois ce contrôle pris en compte.

**Résultat biologique.** Dans le foie sauvage, le signal *Bmal1* est détecté à 0 h, 4 h, 16 h et 20 h. Il est indécelable à 8 h et 12 h, aux temps où l’on observe le complexe dépendant de REV-ERBα avec le fragment promoteur de *Bmal1*. Dans le foie dépourvu de REV-ERBα, le signal reste élevé aux six temps. **REV-ERBα contribue à la répression de *Bmal1* pendant une partie du cycle dans le foie.** La ressemblance indiquée entre la transcription de *Rev-erbα* et celle de *Per1* et *Cry1* suggère une boucle supplémentaire. CLOCK–BMAL1 stimulerait *Rev-erbα*, puis la protéine produite freinerait l’expression de *Bmal1*.

### Q15

> [!INDICATION]
> Dans les figures 13 et 16, identifier le tissu et le gène muté, puis chercher si la perturbation touche surtout un maximum ou un minimum de *Bmal1*.

> [!INDICATION]
> Imaginer l’effet d’une baisse d’activité du complexe CLOCK–BMAL1 si *Bmal1* ne recevait qu’un seul signal intermédiaire, celui de REV-ERBα.

#### Solution

Dans le foie sauvage, le signal *Bmal1* est élevé notamment à 20 h et autour de 0 h, avec un creux prononcé à 8 h et 12 h. Le foie sans REV-ERBα conserve un niveau élevé pendant le creux du sauvage. Dans les NSC sauvages, l’ARNm de *Bmal1* est peu abondant vers CT6–CT9 et plus abondant vers CT15–CT18. La mutation *Clock* affecte surtout la montée vers les valeurs élevées. Le profil obtenu diffère donc d’un profil maintenu à un niveau élevé tout au long du cycle.

Dans le modèle où CLOCK–BMAL1 active la production de REV-ERBα, une perte d’activation devrait alléger la répression de *Bmal1*. Le maintien d’un signal élevé dans le foie privé de REV-ERBα est cohérent avec ce rôle de répresseur. Dans les NSC mutants *Clock*, l’atténuation du maximum de *Bmal1* invite à compléter ce modèle. **Plusieurs relais, activant ou réprimant *Bmal1* à des phases différentes, peuvent intervenir. Leur poids peut varier entre NSC et foie.** Le modèle à l’échelle de l’organisme peut associer des horloges locales et des signaux de coordination, ce qui concorde avec la différence de persistance des rythmes des explants (Q4).

Les deux figures comparent des mutations distinctes, avec des méthodes et des repères temporels différents. Le Northern du foie et la densitométrie dans les NSC permettent de comparer des profils au sein de chaque expérience. Pour attribuer une différence au tissu, il faudrait suivre le même transcrit et les mêmes génotypes dans les deux tissus avec des repères de temps communs.

### Q16

> [!INDICATION]
> Lire A et B comme des séries temporelles. Dans C et D, chercher la comparaison pour laquelle la légende signale une différence significative.

#### Solution

**Perte de *Per2*.** Dans les NSC sauvages, *Bmal1* présente un plateau élevé pendant une partie de la nuit subjective. Chez le mutant *Per2* −/−, le maximum se place plus tôt et ce plateau tardif disparaît (figure 17A). Le maximum de *Cry1* est atténué et le profil mutant redescend plus tôt vers des niveaux faibles (17B). **PER2 intervient dans le positionnement temporel du maximum de *Bmal1* et dans l’accumulation de *Cry1*.** La présence de variations chez le mutant indique que les autres éléments de l’horloge assurent encore une dynamique d’expression.

**Perte des deux gènes *Cry*.** À CT18, le signal de *Bmal1* chez le double mutant est nettement plus faible que chez le sauvage. C’est la seule comparaison entre génotypes indiquée comme significative dans C et D. À CT6, la figure ne signale pas de différence significative de *Bmal1*. Pour *Clock*, les mesures à CT6 et CT18 ne révèlent pas de différence indiquée comme significative. **Les protéines CRY contribuent au niveau élevé de l’ARNm de *Bmal1* à CT18.** Cette influence peut passer par des intermédiaires. Les deux mesures ponctuelles ne permettent pas de reconstituer une période ou une phase pour le double mutant.

### Q17

> [!INDICATION]
> Comparer séparément les mutants simples au sauvage et le mutant double aux génotypes ayant conservé un seul allèle sauvage. Puis comparer les deux conditions d’éclairage.

#### Solution

En obscurité constante, la perte de *Cry1* raccourcit la période libre. La perte de *Cry2* l’allonge. **Les protéines CRY1 et CRY2 contribuent différemment au réglage de la période.** Le double mutant devient arythmique, alors qu’une seule copie sauvage de l’un ou l’autre gène suffit à conserver une activité rythmique. Ces deux protéines sont donc **partiellement redondantes pour la production d’un rythme locomoteur endogène**, avec des effets distincts sur sa période. La présence d’un rythme chez un mutant simple laisse ouverte la valeur exacte de son amplitude et de sa phase.

En alternance jour/nuit, un rythme comportemental peut résulter d’une réponse directe à l’éclairement. Cet effet est appelé masquage lorsque le milieu règle l’expression du comportement indépendamment de la phase de l’horloge. Le rythme quotidien du double mutant en régime jour/nuit peut ainsi être imposé par le milieu. Son absence en obscurité constante révèle le défaut de rythmicité autonome.

### Q18

> [!INDICATION]
> Comparer pour chaque gène ce que mesurent les graphiques de gauche et de droite. Rechercher le niveau auquel le phénotype mutant ressort le plus nettement.

#### Solution

Dans les NSC de souris *Per1* −/−, les ARNm de *Per2* et de *Cry1* fluctuent selon des profils globalement similaires à ceux des sauvages. Le nombre de noyaux positifs pour PER2 et pour CRY1 augmente au cours du cycle, puis culmine vers CT12. La hausse est réduite chez le mutant pour les deux protéines. Le temps échantillonné du maximum est conservé. L’effet de la mutation est donc plus net sur la détection nucléaire des protéines que sur le profil des ARNm correspondants.

**PER1 favorise l’accumulation nucléaire de PER2 et de CRY1 par un mécanisme compatible avec une action post-transcriptionnelle.** Chez le sauvage, PER1 et PER2 ont des profils d’accumulation analogues, de sorte qu’ils sont disponibles à des moments voisins. Une association avec PER1 pourrait stabiliser les protéines partenaires ou favoriser leur importation ou leur rétention dans le noyau. Le signal de la figure est un nombre de noyaux positifs. Une concentration moyenne par noyau, une quantité totale de protéine et une vitesse d’entrée dans le noyau seraient trois mesures différentes.

> [!METHODE]
> Pour localiser l’effet d’une mutation entre transcription et fonction d’une protéine nucléaire, suivre successivement l’ARNm, la synthèse de la protéine, sa stabilité et sa distribution cellulaire. Ici, seuls le premier repère et la présence nucléaire sont mesurés.

## Partie C

Une boucle de rétroaction négative peut former un oscillateur si le frein se met en place avec un délai suffisant et se relâche après la disparition de l’inhibiteur. Les questions finales demandent de proposer l’origine de ces délais et de raccorder l’oscillateur cellulaire au comportement.

### Q19

> [!INDICATION]
> Associer le phénotype *tau* en obscurité constante à l’activité enzymatique mesurée pour la caséine, en énonçant l’hypothèse nécessaire pour étendre cet effet aux protéines de l’horloge.

> [!INDICATION]
> Examiner séparément le délai qui précède l’arrivée des répresseurs dans le noyau et le temps pendant lequel ils peuvent ensuite inhiber l’activation transcriptionnelle.

#### Solution

Dans le test sur caséine, CKIε *tau* a une capacité catalytique réduite. Chez le hamster, *tau* raccourcit la période. Pour relier ces deux résultats dans un modèle minimal, on suppose que la mutation réduit aussi l’action de CKIε sur PER et CRY et que la période est dominée par le délai que l’on étudie.

1. **Hypothèse de la stabilité.** Si CKIε sauvage stabilise les répresseurs, ceux-ci persistent plus longtemps dans le noyau et prolongent la phase de répression. Avec une action plus faible de CKIε, leur disparition survient plus tôt et le cycle peut recommencer plus rapidement. Dans ce modèle, la stabilité augmente sous l’action de CKIε.
2. **Hypothèse de l’import.** Si CKIε sauvage ralentit l’import des répresseurs, leur arrivée dans le noyau est retardée. Une action moindre de CKIε réduit l’attente avant le début de la répression et peut raccourcir la boucle. Dans ce modèle, la vitesse d’import diminue sous l’action de CKIε.

Ces deux raisonnements rendent compte du sens du phénotype dans des modèles distincts. L’énoncé suppose un rôle commun de l’enzyme chez les mammifères. Les résultats ne donnent cependant ni ses paramètres sur PER et CRY ni la durée des phases du cycle nucléaire chez le mutant. Pour départager les mécanismes, il faudrait distinguer la vitesse d’accumulation nucléaire de la durée de vie des protéines.

### Q20

> [!INDICATION]
> Dessiner un premier schéma à deux compartiments. Placer l’activation des promoteurs, la production des répresseurs, leur retour vers le noyau et la régulation de *Bmal1*.

> [!INDICATION]
> Pour le second schéma, placer la lumière, les NSC, le foie et le comportement locomoteur. Utiliser les expériences d’obscurité, d’explant et de greffe pour justifier le sens des flèches.

> [!INDICATION]
> Dans le schéma cellulaire, suivre les conséquences en aval d’une perte complète de BMAL1. Utiliser le test en libre cours pour prédire le phénotype comportemental.

#### Solution

**Premier schéma, dans la cellule.** Les flèches figurent une production, un transport ou une activation selon le libellé. Le symbole `-|` indique une inhibition et `?` un mécanisme proposé.

```text
NOYAU         CLOCK–BMAL1 -> transcription via les E-box de Per1/2 et Cry1/2
                                  |
                              ARNm exportés
                                  v
CYTOPLASME    Synthèse, accumulation et association de PER et CRY
                                  |
                            import nucléaire
                                  v
NOYAU         PER/CRY nucléaires -| activation par CLOCK–BMAL1

CKIε -> modulation de la stabilité ou de l’import de PER/CRY (?)
PER1 -> accumulation nucléaire de PER2 et de CRY1

Dans le foie : CLOCK–BMAL1 -> Rev-erbα (?) -> REV-ERBα -| Bmal1
               Bmal1 -> BMAL1 -> complexe CLOCK–BMAL1
```

Quand CLOCK–BMAL1 est actif, les transcrits des gènes *Per1*, *Per2*, *Cry1* et *Cry2* s’accumulent. Les protéines apparaissent avec un délai, puis rejoignent le noyau. L’accumulation nucléaire de PER2 et de CRY1 est favorisée par PER1 (Q18). CRY1 et CRY2 exercent un frein sur l’activation par CLOCK–BMAL1, auquel PER1 peut aussi contribuer (Q11). La production de nouveaux répresseurs diminue. Lorsque les répresseurs nucléaires disparaissent par renouvellement des protéines, l’activation reprend. L’oscillation exige une dynamique appropriée de ces étapes. La phosphorylation par CKIε pourrait y régler le délai d’import ou la stabilité des répresseurs, ce qui relie le phénotype *tau* au modèle sans fixer le mécanisme précis (Q7 et Q19).

Le complexe activateur contient BMAL1, dont la production est elle-même rythmée. Dans le foie, REV-ERBα contribue à réprimer périodiquement *Bmal1*. Une activation de *Rev-erbα* analogue à celle de *Per1* et *Cry1* ferme une seconde rétroaction négative (Q13–Q14). Les effets de PER2 et de CRY sur le profil *Bmal1* dans les NSC indiquent des régulations couplées dans ce tissu, avec des intermédiaires qui restent à déterminer (Q15–Q16).

**Deuxième schéma, dans l’organisme.**

```text
Alternance lumière/obscurité -> entraînement des NSC
                                    |
                                    +-> rythme locomoteur
                                    |
                                    +-> signaux de synchronisation (?)
                                        -> horloges périphériques (foie)
                                        -> rythmes tissulaires
```

La lumière règle la phase des NSC, dont l’oscillation persiste en libre cours. Un greffon de NSC sauvages donne au comportement locomoteur d’un receveur *tau* une période sauvage. La greffe encapsulée indique qu’un signal diffusible suffit dans ce montage. Le foie conserve temporairement une oscillation après isolement, et le renouvellement du milieu la fait réapparaître. Chez l’animal, des signaux périodiques d’origine centrale ou liés à des rythmes physiologiques peuvent donc participer à la synchronisation des horloges périphériques.

**Phénotype prédit.** Une perte complète de BMAL1 fonctionnelle compromettrait la formation du complexe activateur de cette voie. La stimulation rythmique des gènes *Per* et *Cry* par cette voie s’effondrerait et la boucle cellulaire perdrait sa capacité d’oscillation entretenue. **On attend une forte désorganisation des rythmes tissulaires et une arythmie locomotrice en obscurité constante.** Une organisation imposée par l’alternance jour/nuit pourrait subsister, comme l’illustrent les doubles mutants *Cry*. Avec une mutation partielle de *Bmal1*, le phénotype dépendrait de l’activité résiduelle du complexe.

## Bilan

- **Comportement.** Suivre la phase sur un actogramme, puis retirer l’alternance lumineuse pour distinguer une période libre d’un horaire imposé. Une expérience de lésion suivie d’une greffe avec un marqueur de période permet de localiser une commande du rythme.
- **Mesures moléculaires.** Identifier ce que mesure chaque méthode. Une autoradiographie suit le phosphate incorporé, un rapporteur suit une activité promotrice, une hybridation suit un transcrit et une immunodétection nucléaire suit la présence détectable d’une protéine.
- **Modèle.** Attribuer un signe à chaque régulation à partir d’une comparaison appropriée. Préciser les flèches qui restent des hypothèses, en particulier entre phosphorylation et délai de la boucle et entre oscillateurs centraux et périphériques.

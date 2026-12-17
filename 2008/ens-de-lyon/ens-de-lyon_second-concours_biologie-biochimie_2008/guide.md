# ENS de Lyon Second concours — Biologie-biochimie 2008 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

L’épreuve de 3 heures intitulée « Contraction musculaire et poliovirus » comporte 24 questions. Les trois parties sont indépendantes et toute réponse doit être justifiée. Les documents sont interdits. Une calculatrice de poche autonome non imprimante est autorisée.

| Partie | Temps conseillé dans le sujet | Compétences mobilisées |
| --- | --- | --- |
| I (Q1) | 45 min | Construire un exposé expérimental reliant réflexe spinal, transmission neuromusculaire et contraction du sarcomère. |
| II (Q2–Q7) | 30 min | Suivre séparément des marqueurs de capside et d’ARN, lire une cinétique et proposer un modèle de cycle. |
| III (Q8–Q24) | 1 h 45 | Interpréter des gels, des fractionnements et des essais rapporteurs pour expliquer deux voies d’initiation de la traduction. |

En Q1, consacrer quelques minutes au plan et réserver une place pour les schémas de l’arc réflexe et du couplage excitation–contraction. En partie II, relever le témoin, la variable étudiée et le sens des évolutions sur chaque figure avant d’enchaîner les réponses. La partie III demande le plus de temps. Les lectures directes de Q9, Q16, Q19 et Q20 permettent d’avancer rapidement. Les figures 9 et 12 justifient un tableau préparatoire pour suivre les pistes sans confusion. Prévoir quelques minutes pour rédiger la synthèse de Q23.

Le PDF local donne accès à l’intégralité du livret. Les valeurs relevées sur les histogrammes et les courbes sont des lectures graphiques.

## Partie I — Réflexe myotatique et réponse musculaire

L’exposé peut partir du mouvement observé, puis montrer comment les expériences situent chaque relais nerveux et musculaire. Le schéma du muscle doit aller jusqu’au mécanisme qui produit la force.

**Rappel de cours.** Une afférence conduit l’information d’un récepteur vers le système nerveux central. Une efférence transmet une commande à un effecteur. Les fibres intrafusales, dans les fuseaux, détectent l’étirement. Les fibres extrafusales, activées par les motoneurones α, produisent la force mesurable.

### Q1

> [!INDICATION]
> Partir d’une percussion tendineuse et d’un enregistrement musculaire. Quelle grandeur mécanique change en premier ? Quel signe permet d’établir qu’une fibre musculaire a été activée ?

> [!INDICATION]
> Suivre la voie du message entre le fuseau et le muscle. Comparer deux interruptions sélectives et préciser, à chaque fois, quel enregistrement on devrait encore obtenir.

> [!INDICATION]
> À la jonction nerf–muscle, comparer stimulation du nerf et stimulation directe de la fibre. Pour le sarcomère, relier le signal électrique, le signal calcique et la montée de tension, puis indiquer ce qui change sur une image de fibre raccourcie.

#### Solution

**L’étirement déclenche la contraction du muscle étiré.** Une percussion du tendon patellaire étire brièvement le quadriceps. Un électromyogramme montre alors une activation du quadriceps après un court délai, suivie de l’extension de la jambe. La contraction est involontaire et s’oppose à l’allongement initial. Un enregistrement d’une fibre sensitive innervant un fuseau neuromusculaire montre que la fréquence de ses potentiels d’action augmente lors d’un étirement passif. Les fuseaux sont disposés en parallèle des fibres musculaires qui développent la force et renseignent sur la longueur du muscle et sa variation.

**Le circuit passe par la moelle épinière.** Dans une préparation expérimentale, l’interruption de la racine dorsale supprime la réponse musculaire à l’étirement en interrompant l’entrée du message sensitif dans la moelle. L’interruption de la racine ventrale laisse l’entrée sensitive possible mais supprime la réponse motrice. Le corps cellulaire de l’afférence Ia est dans le ganglion spinal. L’afférence établit une synapse excitatrice directe avec un motoneurone α du muscle étiré, dont le corps cellulaire est dans la corne ventrale. Un enregistrement de ce motoneurone lors de la stimulation de l’afférence montre un potentiel postsynaptique excitateur à délai central court, cohérent avec ce relais monosynaptique. Une branche collatérale recrute un interneurone inhibiteur des motoneurones de l’antagoniste, dont la contraction gênerait le mouvement.

```text
Étirement du quadriceps
  → fuseau neuromusculaire → afférence Ia → racine dorsale → moelle
      ├→ excitation du motoneurone α du quadriceps → racine ventrale
      │    → contraction du quadriceps → extension de la jambe
      └→ interneurone inhibiteur → baisse d’activité de l’antagoniste
La contraction du quadriceps s’oppose à l’étirement qui l’a déclenchée.
```

**La jonction neuromusculaire convertit le message nerveux en excitation de la fibre.** Dans une préparation nerf–muscle, un antagoniste des récepteurs nicotiniques abolit la réponse à la stimulation du nerf, tandis qu’une stimulation directe du muscle déclenche encore une contraction. L’arrivée d’un potentiel d’action dans le bouton moteur fait entrer du calcium et provoque l’exocytose d’acétylcholine. L’ouverture des récepteurs nicotiniques dépolarise la plaque motrice. Si le seuil est atteint, un potentiel d’action se propage sur la membrane de la fibre et dans ses tubules T.

**Le calcium couple l’excitation à la production de force.** Le transitoire de calcium cytosolique mesuré avec un indicateur précède la montée de tension. Sur une fibre perméabilisée, une augmentation du calcium libre déclenche une tension à ATP disponible. Dans la fibre intacte, la dépolarisation des tubules T active les capteurs de voltage couplés aux canaux calciques du réticulum sarcoplasmique. Le calcium libéré se fixe à la troponine C, ce qui déplace la tropomyosine et découvre les sites de liaison de la myosine sur l’actine. La tête de myosine chargée en ADP et phosphate se lie à l’actine. La libération du phosphate accompagne le mouvement qui produit la force, puis l’ADP se détache. Un nouvel ATP dissocie le pont et son hydrolyse réarme la tête. Le repompage du calcium par les pompes du réticulum permet le relâchement.

```text
Potentiel d’action musculaire → tubules T → libération de Ca²⁺
  → troponine C → déplacement de la tropomyosine
  → cycles actine–myosine (ATP) → tension du muscle
```

Dans une fibre qui se raccourcit, les stries Z se rapprochent, les bandes I et les zones H diminuent et la largeur de la bande A reste constante. **Les filaments d’actine et de myosine glissent les uns par rapport aux autres**, ce qui raccourcit les sarcomères lorsque la charge le permet. Le réflexe limite ainsi une variation de longueur du muscle et participe au maintien de la posture.

**Lecture de l’illustration du sarcomère.** Il faut pouvoir relier les repères visibles à la disposition des filaments. La longueur d’un sarcomère se mesure entre deux stries Z.

| Repère | Structure correspondante | Pendant le raccourcissement |
| --- | --- | --- |
| Bande A | Toute la longueur des filaments épais | Largeur constante |
| Bande I | Zone occupée par les filaments fins seuls | Rétrécissement |
| Zone H | Zone centrale occupée par les filaments épais seuls | Rétrécissement |
| Stries Z | Bornes du sarcomère et ancrage de l’actine | Rapprochement |

Lors d’une contraction isométrique, le dynamomètre mesure une augmentation de force à longueur imposée. Une mesure de longueur sous charge permet d’observer le raccourcissement. Le calcium et les cycles actine–myosine expliquent ces deux observations.

> [!METHODE]
> Pour chaque manipulation, donner une observation attendue et le maillon de la chaîne qu’elle teste. Le délai mesuré entre la percussion et l’électromyogramme cumule la conduction sensitive, le relais central et la conduction motrice. Pour discuter le nombre de synapses, on isole le délai central avec des enregistrements appropriés.

## Partie II — Cycle de réplication du poliovirus

Les trois lectures à articuler portent sur l’accessibilité d’un marqueur, l’ordre d’apparition de molécules et leur localisation. Pour chaque figure, écrire d’abord ce que le dispositif mesure. Les marqueurs de surface et les signaux d’ARN intracellulaire répondent à des questions distinctes.

### Q2

> [!INDICATION]
> Recopier la signification de chaque canal, puis relever l’aspect du témoin et l’emplacement des ponctuations à chacun des trois temps.

> [!INDICATION]
> En comparant les deux canaux, prendre en compte la faible profondeur d’observation. Quels changements de position du marqueur pourraient modifier le signal détecté ?

#### Solution

Dans la figure 1, les cellules non infectées donnent un fond très faible. À 5 min, les ponctuations rouges, qui signalent la capside, dessinent surtout le contour des cellules. Certaines sont ensuite visibles en retrait de ce contour et le signal reste abondant à 50 min. Le marquage vert du génome suit d’abord la même distribution générale, puis s’appauvrit à 20 min et ne persiste qu’en quelques ponctuations à 50 min.

**Les marqueurs de la capside et du génome ont des devenirs distincts.** La dissociation des deux constituants, suivie d’un déplacement du génome hors des 100 à 200 nm observables près de la surface, peut expliquer cette évolution. La perte locale du signal vert est également compatible avec une altération du marqueur.

> [!METHODE]
> Une observation à deux couleurs se décrit en distinguant l’intensité, la répartition spatiale et l’évolution relative des marqueurs. Le recouvrement de ponctuations au microscope se juge à la résolution de l’image. Écrire ensuite une hypothèse capable d’expliquer que les profils divergent, en précisant ce que la profondeur d’observation permet de voir.

### Q3

> [!INDICATION]
> Identifier le milieu dont on change le pH juste avant l’observation. Quelles conditions doivent être réunies pour que le marqueur soit immédiatement affecté ?

> [!INDICATION]
> Proposer un changement de localisation qui rende compte du test de pH et confronter cette proposition au devenir du signal vert de la figure 1.

#### Solution

L’alcalinisation du milieu extérieur éteint la fluorescence rouge au temps précoce, ce qui indique que le colorant de la capside est alors accessible au milieu. Plus tard, le signal est protégé de cette variation rapide de pH, ce qui indique une séparation du milieu extérieur par une barrière cellulaire.

**Un modèle compatible avec les deux observations est une fixation en surface, suivie d’une internalisation dans un compartiment membranaire et d’une décapsidation.** La capside marquée reste détectable à proximité de la surface et le génome libéré peut gagner le cytosol, au-delà de la couche observée. L’expérience renseigne sur l’accessibilité du marqueur. Le compartiment exact et le mode de franchissement de sa membrane restent à établir.

> [!METHODE]
> Un changement bref imposé au seul milieu extérieur teste l’accessibilité d’un marqueur. Pour proposer une topologie, dessiner le milieu extérieur, les membranes qui le séparent des compartiments internes et la localisation du marqueur à chaque temps. La persistance du signal établit une protection dans les conditions du test.

### Q4

> [!INDICATION]
> Aligner les trois courbes sur l’axe du temps. Repérer la première mesure nettement détectable et le début de la forte hausse pour chaque espèce.

> [!INDICATION]
> Se demander quelle polarité un ribosome peut lire directement et quelle polarité porte la copie complémentaire d’un brin.

#### Solution

Dans la figure 2, la protéine virale 2C est déjà détectée vers 2 h et augmente nettement avant l’accumulation massive des ARN viraux. L’ARN de polarité négative apparaît à faible niveau dès les premiers prélèvements et augmente avant la forte hausse du signal d’ARN positif, observée après environ 3 h.

**La première étape proposée après l’entrée est la traduction de l’ARN génomique simple brin de polarité positive.** Quelques molécules d’ARN entrant peuvent servir d’ARN messagers aux ribosomes cellulaires. Parmi les protéines produites, une ARN polymérase ARN-dépendante copie cet ARN en un brin négatif complémentaire. L’ARN négatif sert ensuite de matrice à la production de nouveaux brins positifs. Cette succession explique l’apparition précoce de protéines et le décalage entre les augmentations des deux ARN.

**Rappel de cours.** La polarité positive est définie par rapport à l’ARN messager. La séquence du brin négatif est complémentaire à celle du brin positif. Après deux copies successives par complémentarité, on retrouve donc la polarité de départ. Une faible quantité de matrice initiale peut engendrer des protéines mesurables avant que l’ARN s’accumule.

> [!PIEGE]
> Les courbes ont des échelles verticales distinctes et sont données en unités arbitraires. La comparaison robuste porte sur la chronologie à l’intérieur de chaque courbe.

### Q5

> [!INDICATION]
> Tracer d’abord la limite cellulaire et le plus grand compartiment. Chercher un détail qui permette de reconnaître une mitochondrie dans une coupe.

> [!INDICATION]
> Repérer les structures indiquées par les flèches et décrire leur forme, leur regroupement et leur position par rapport au noyau.

#### Solution

Le grand compartiment en haut de la figure 3 correspond au noyau. Dans le cytoplasme, on reconnaît des mitochondries par leurs crêtes. Certains profils membranaires allongés évoquent des citernes du réticulum. Le contour de la cellule est visible sur les bords et en bas. Les flèches désignent des amas de petits profils vésiculaires à lumière claire, notamment près du noyau.

```text
       Noyau (en haut de la coupe)
   ─────── enveloppe nucléaire ───────
      o o o       o o o       o o        amas vésiculaires
         mitochondrie        mitochondrie
          profils membranaires allongés
   ─────── contour cellulaire ─────────
```

**L’abondance des amas vésiculaires suggère un remaniement des membranes cytoplasmiques lors de l’infection.** Une cellule non infectée comporte aussi des vésicules. Une coupe témoin de même type permettrait de mesurer l’augmentation et de préciser quels compartiments sont remaniés.

> [!METHODE]
> Une coupe donne des profils bidimensionnels. Décrire « petits profils ronds regroupés » avec l’échelle de la figure avant de les interpréter comme des vésicules. La comparaison pertinente serait une micrographie d’une cellule témoin, à grossissement et préparation comparables, pour distinguer une accumulation d’une variabilité de coupe.

### Q6

> [!INDICATION]
> Identifier l’espèce reconnue par la sonde. Quel usage peut-on faire de la cellule témoin pour interpréter un signal faible ?

> [!INDICATION]
> Comparer l’image de droite à celle de gauche en termes d’intensité et de distribution. Relier ensuite la nature de l’ARN détecté à la figure 2.

#### Solution

Dans la figure 4, la cellule non infectée présente une fluorescence de fond, explicable par l’autofluorescence ou par une rétention non spécifique de la sonde. La cellule infectée présente un signal plus intense, distribué en plages et en ponctuations cytoplasmiques autour de la zone centrale sombre.

**Comme l’ARN négatif est un intermédiaire de copie, ces zones sont des sites candidats de réplication.** Les amas de vésicules de la figure 3 pourraient constituer un support membranaire pour les complexes de réplication. Une localisation simultanée de l’ARN et des membranes serait nécessaire pour établir cette association.

**Rappel de cours.** En hybridation in situ, une sonde nucléique retenue dans la cellule permet de localiser une séquence complémentaire. La figure 4 repose sur ce principe. Dans la figure 1, les deux marqueurs suivaient au contraire des constituants initialement présents dans les particules. La nature du signal et la question posée changent d’une expérience à l’autre.

> [!PIEGE]
> Un aspect périnucléaire dans deux images obtenues séparément suggère de tester une co-localisation. Pour décider que deux marqueurs occupent le même site, il faut comparer leurs positions dans la même préparation.

### Q7

> [!INDICATION]
> Rassembler dans l’ordre les étapes proposées par les deux marquages et les trois courbes. Placer les structures de la cellule autour des événements qu’elles peuvent accueillir.

> [!INDICATION]
> Pour chaque nouvel ARN, se demander s’il sert de messager, de matrice ou s’il devient un génome inclus dans une particule.

#### Solution

Le modèle du cycle intracellulaire relie le changement d’accessibilité de la capside, l’ordre d’apparition des ARN et des protéines et la localisation cytoplasmique de l’intermédiaire négatif.

```text
Particule virale → fixation → internalisation → décapsidation
  → ARN (+) dans le cytosol
      ├→ traduction → protéines virales, dont les protéines de capside
      └→ copie en ARN (−) → nouveaux ARN (+)
                              ├→ traduction ou copie
                              └→ association avec les protéines de capside
                                  → nouvelles particules → libération
```

**La traduction produit les protéines nécessaires à la suite du cycle, et le brin négatif permet d’amplifier le génome positif.** L’assemblage, puis la libération des particules, par exemple lors de la lyse cellulaire, complètent le modèle. Les figures de cette partie portent sur les étapes précoces et la synthèse intracellulaire.

> [!METHODE]
> Préciser le sens des flèches. Une flèche « traduction » relie un ARN à une protéine. Une flèche « copie » relie deux ARN. Une flèche « association » fait converger le génome et des protéines de capside. Ce choix indique ce que chaque étape produit.

## Partie III — Poliovirus et expression génétique

Cette partie relie une diminution de synthèse protéique à l’altération d’un facteur d’initiation. Les expériences suivantes identifient les partenaires de ce facteur et étudient l’initiation dirigée par un ARN régulateur.

### A. Effet d’une infection sur l’expression des protéines cellulaires

**Rappel de cours.** Une autoradiographie après marquage métabolique montre les espèces qui ont incorporé le précurseur marqué pendant la fenêtre étudiée. En électrophorèse dénaturante, un polypeptide de plus faible masse migre généralement plus loin. La liste des protéines indiquées en marge du gel aide à reconnaître l’origine des bandes.

### Q8

> [!INDICATION]
> Déterminer quelle population de protéines rend le film radioactif. Comparer d’abord le nombre et l’intensité des bandes, puis passer à leur identification.

> [!INDICATION]
> Utiliser ensuite les identifications à droite du gel. Pour chacune des trois périodes demandées, distinguer les observations et les hypothèses qui les expliquent.

#### Solution

La figure 5 révèle les protéines ayant incorporé la méthionine marquée pendant la fenêtre de marquage. À 1 h, de nombreuses bandes dominent, attribuables principalement aux protéines cellulaires. À 2 h, plusieurs de ces bandes s’atténuent. Une diminution de la disponibilité des ARNm cellulaires ou un frein à leur traduction peut expliquer cette baisse.

À 3 et 4 h, les bandes des protéines virales P1, P2 et P3 deviennent dominantes. À 4 h, les bandes de 2C, 3D, VP1 et VP3 sont également visibles. L’amplification de l’ARN viral et le maintien de sa traduction lorsque celle des messagers cellulaires diminue expliquent cette transition.

À 5 h, le marquage baisse fortement, avec notamment une bande P2 encore visible. À 6 h, il est presque nul. Un effet cytopathique tardif, avec perte d’activité des cellules voire lyse, pourrait rendre compte de cette baisse générale.

```text
1–2 h                      3–4 h                     5–6 h
Cellulaire dominant    →   Viral dominant       →    Chute du marquage
puis en diminution         bandes identifiées         des protéines nouvelles
```

Le marquage par la méthionine renseigne sur l’incorporation pendant une période donnée. Une protéine déjà présente au début du marquage peut encore être abondante dans la cellule alors que son signal devient faible. Réciproquement, des protéines nouvellement synthétisées puis clivées pendant la fenêtre de marquage peuvent donner plusieurs bandes. Le gel à lui seul donne accès à ce profil de marquage, à partir duquel les figures suivantes aident à tester des mécanismes.

> [!METHODE]
> Comparer l’intensité d’une même bande entre les pistes est plus informatif que comparer deux bandes distinctes. La quantité incorporée dépend aussi du nombre de méthionines par chaîne.

### Q9

> [!INDICATION]
> Repérer ce qui se retrouve dans le culot et dans le surnageant. Comparer deux cases d’une colonne, puis deux cases d’une ligne.

> [!INDICATION]
> Chercher si l’association d’un culot témoin et d’un surnageant infecté suffit à faire chuter le signal. Que teste cette combinaison croisée ?

#### Solution

Avec le culot provenant de cellules non infectées, on mesure 2 077 ou 2 022 coups par minute selon l’origine du surnageant. Avec le culot provenant de cellules infectées, on tombe à 228 ou 203 coups par minute. À surnageant donné, on note $I_{\mathrm{U}}$ et $I_{\mathrm{I}}$ les activités obtenues avec les culots non infecté et infecté. Le facteur de diminution est

$$F = \frac{I_{\mathrm{U}}}{I_{\mathrm{I}}}$$

Il vaut environ 9,1 avec un surnageant non infecté et 10,0 avec un surnageant infecté.

**L’effet prépondérant mis en évidence concerne la traduction.** La faible capacité de synthèse protéique des lysats reconstitués suit la fraction qui contient les ribosomes, leurs ARNm et les facteurs qui leur sont associés. L’échange de surnageants établit que la perturbation est liée à cette fraction. La part respective des ribosomes, des messagers associés et de leurs facteurs reste à distinguer.

Si un inhibiteur soluble transférable expliquait l’essentiel de l’effet, la combinaison culot témoin et surnageant infecté devrait présenter la chute d’incorporation. Le plan croisé donne à cette combinaison son rôle de témoin. Le signal suit, lui, l’état de la fraction ribosomique. Pour localiser plus finement l’effet, il faut des résultats qui distinguent l’entrée de la petite sous-unité sur l’ARNm des étapes suivantes de la traduction.

> [!METHODE]
> Dans une expérience de reconstitution, faire varier une seule origine à la fois. Énoncer quel changement reproduit l’effet et quel mélange le dissocie de l’autre fraction.

### B. Poliovirus et facteurs d’initiation de la traduction

**Rappel de cours.** Un western blot utilise un anticorps pour détecter certaines espèces après transfert sur membrane. Une variation de mobilité renseigne sur la forme reconnue, tandis que l’intensité dépend de la quantité détectée. L’épitope ciblé et les témoins déterminent ce que l’on peut inférer d’une bande nouvelle.

### Q10

> [!INDICATION]
> Comparer la mobilité et l’intensité des bandes au cours du temps pour chacun des trois panneaux. Que révèle exactement l’anticorps utilisé pour suivre eIF4G ?

> [!INDICATION]
> Relier la masse apparente de la bande nouvellement visible à un nombre approximatif de résidus. Convertir les kilodaltons en daltons avant de diviser.

#### Solution

Dans la figure 6, les bandes eIF4E, p110 et p116 gardent des mobilités et des intensités comparables. La forme d’eIF4G de masse apparente supérieure à 176 kDa domine à 0 et 1 h. À 2 h, elle s’atténue et une bande apparaît un peu au-dessous de 114 kDa. Aux temps suivants, cette bande devient la seule forme nettement détectable. L’anticorps reconnaît une région proche de l’extrémité C-terminale, qui contient les résidus 1639 à 1666. La forme courte porte donc cette région.

Pour une masse apparente $M_{\mathrm{app}}$ d’environ 110 kDa et une masse moyenne par résidu $\bar{m}$ de 110 Da, la longueur estimée est

$$n \simeq \frac{M_{\mathrm{app}}}{\bar{m}}$$

$$\boxed{n \simeq 1{,}0\times 10^3\ \text{résidus}}$$

**Le remplacement de la bande haute par une bande C-terminale plus courte est compatible avec un clivage d’eIF4G.** La masse lue est apparente et l’ordre de grandeur obtenu ne localise pas précisément la coupure.

**Rappel de cours.** Un épitope est la région reconnue par un anticorps. Les numéros 1639 à 1666 sont donnés dans la chaîne entière. Le fragment conserve leur identité et leur position d’origine sur ce repère, même lorsque la chaîne détectée est plus courte que la protéine initiale. Pour convertir sa masse apparente, on utilise 110 kDa, soit 110 000 Da, puis la masse moyenne d’un résidu.

> [!METHODE]
> Une disparition de bande accompagnée de l’apparition d’une bande plus rapide reconnue par le même anticorps fournit un argument de transformation. Pour identifier tous les produits du clivage, suivre ensuite un épitope situé de l’autre côté de la coupure présumée.

### Q11

> [!INDICATION]
> Utiliser le témoin sans ARN de 2A et le témoin 2C pour lire séparément les deux panneaux. Quelle variation évolue en parallèle avec celle de la synthèse protéique ?

> [!INDICATION]
> Comparer les régions reconnues par les anticorps des figures 6 et 7. Tenir compte de l’effet des glycosylations avant de conclure à partir de la mobilité.

#### Solution

Dans la figure 7, la quantité croissante d’ARN codant 2A s’accompagne d’un affaiblissement du marquage global des protéines et de la disparition progressive de la bande d’eIF4G entier au profit de deux bandes. L’expression de 2C sert de témoin viral et les profils restent proches de ceux du témoin sans 2A. La présence de 2A reproduit donc la diminution de synthèse cellulaire de la figure 5 et le changement de profil d’eIF4G de la figure 6.

Le fragment vu avec l’anticorps C-terminal en figure 6 correspond à la bande de migration la plus rapide des deux fragments. L’autre fragment est N-terminal. D’après le sujet, les glycosylations N-terminales retardent sa migration. Les masses apparentes des fragments peuvent donc s’écarter des masses attendues d’après leurs seules longueurs.

**2A a une activité protéolytique qui rend compte du clivage d’eIF4G et de la baisse de traduction cellulaire.** La figure montre que l’expression de 2A suffit dans les cellules étudiées. Elle laisse ouverte la distinction entre action directe et intervention d’une protéase cellulaire dans cet essai.

Le panneau supérieur de la figure 7 rapporte l’incorporation de méthionine. Le panneau inférieur rapporte les espèces reconnues par un anticorps anti-eIF4G. La transformation de la bande haute en deux bandes dans ce second panneau, jointe à la conservation de l’épitope C-terminal dans la figure 6, permet d’attribuer les bandes aux deux portions du polypeptide.

> [!PIEGE]
> La mobilité apparente est un indice pour faire correspondre les bandes. Pour affecter une extrémité à un fragment, il faut suivre un épitope connu. La migration retardée du côté glycosylé rend particulièrement fragile une estimation de longueur fondée sur cette seule mobilité.

### C. Analyse de la fonction du facteur eIF4G

La liaison à la coiffe et l’association au complexe ribosomique sont interrogées avec plusieurs méthodes. Avant la lecture, repérer pour chaque essai ce qui est immobilisé ou séparé, la molécule qui porte le traceur et le traitement qui déplace ou fait disparaître le signal.

### Q12

> [!INDICATION]
> Se reporter au panneau qui utilise eIF4E radiomarquée comme sonde. Repérer quelles espèces sont révélées par l’anticorps en A, puis comparer leurs positions aux bandes de B.

#### Solution

La question renvoie au **panneau B de la figure 8**. Dans la piste U, eIF4E radiomarquée se fixe à une bande dont la mobilité correspond à celle d’eIF4G intact détecté en A. La radioactivité à cet endroit révèle donc la liaison de la sonde eIF4E à eIF4G immobilisé.

Dans la piste I, deux fragments sont détectés en A. Seul le fragment qui migre le plus lentement, identifié comme N-terminal, fixe eIF4E en B. **Le clivage conserve la liaison d’eIF4E au fragment N-terminal et la découple du fragment C-terminal.**

> [!METHODE]
> Dans une détection d’interaction sur membrane, la protéine marquée est ajoutée après la séparation des protéines du lysat. La position d’une bande indique alors la mobilité initiale de son partenaire immobilisé. L’alignement est à faire par rapport aux marqueurs de chaque panneau.

### Q13

> [!INDICATION]
> Suivre le seul ARNm qui porte le traceur dans chaque piste. Utiliser la première piste pour définir la mobilité de référence.

> [!INDICATION]
> Comparer l’ajout de l’anticorps, celui du compétiteur froid et la digestion protéique. Quelle propriété du partenaire chaque comparaison permet-elle de tester ?

#### Solution

Dans la figure 9, le gel natif sépare le traceur libre, rapide, des complexes qui le contiennent. L’astérisque désigne l’ARNm radioactif. Les pistes sont lues de gauche à droite.

| Piste | Schéma de l’espèce marquée et signal principal |
| --- | --- |
| 1 | ARNm coiffé* libre → bande basse de référence |
| 2 | ARNm coiffé* — eIF4E → bande A |
| 3 | Le messager coiffé froid occupe eIF4E → ARNm coiffé* majoritairement libre |
| 4 | ARNm coiffé* — eIF4E — anticorps anti-eIF4E → bande B, davantage retardée |
| 5 | L’ARNm coiffé froid concurrence le traceur malgré l’anticorps → ARNm coiffé* majoritairement libre |
| 6 | La protéase K digère eIF4E → ARNm coiffé* libre |
| 7 | ARNm* non coiffé en présence d’eIF4E → ARNm* libre |

**A est le complexe entre l’ARNm coiffé et eIF4E. B contient en plus l’anticorps anti-eIF4E.** La compétition par l’ARN froid, le contrôle sans coiffe et la disparition du retard après digestion protéique établissent qu’eIF4E reconnaît la coiffe 5′. Ce facteur peut ainsi participer au recrutement de la machinerie d’initiation sur un ARNm cellulaire.

**Rappel de cours.** Sur un gel natif, la mobilité dépend de la taille, de la charge et de la forme de l’espèce qui migre. Dans cet essai, un complexe contenant le traceur apparaît plus haut que l’ARN libre. Le terme « froid » signifie ici que l’ARN est dépourvu du traceur radioactif. Le film révèle donc la redistribution de l’ARN marqué lorsque le compétiteur occupe les mêmes sites de liaison.

> [!METHODE]
> Dans un test de retard sur gel, retenir trois signatures. Le retard indique la formation d’un complexe. La compétition renseigne sur la spécificité de la reconnaissance. Le retard supplémentaire après ajout d’un anticorps indique que sa cible est présente dans le complexe.

### Q14

> [!INDICATION]
> Distinguer l’anticorps qui sélectionne les protéines sur les billes des anticorps utilisés après transfert. Que teste chacun de ces deux moments de l’expérience ?

> [!INDICATION]
> Penser aux protéines de la cellule qui resteraient présentes même en l’absence de fragment ajouté. Chercher comment sélectionner tous les fragments avec le même réactif.

#### Solution

```text
Fragment d’eIF4G portant FLAG dans un lysat cellulaire
  → capture par les anticorps anti-FLAG portés par les billes
  → lavages puis récupération des protéines liées
  → séparation dénaturante et transfert sur membrane
      ├→ détection anti-FLAG (fragment effectivement récupéré)
      └→ détection anti-p116 (partenaire présent dans le précipité)
```

**L’étiquette FLAG donne un site de reconnaissance commun aux fragments** et permet de les isoler sélectivement en présence de l’eIF4G endogène. Un anticorps anti-eIF4G risque de capturer ce dernier ou de reconnaître un épitope absent de certains fragments. Le panneau anti-FLAG contrôle la récupération de chacun des appâts.

> [!METHODE]
> En co-immunoprécipitation, décrire d’abord la sélection en conditions qui laissent subsister les associations. Le gel dénaturant dissocie ensuite les protéines récupérées et permet de les identifier séparément. Le contrôle de la quantité d’appât récupérée aide à interpréter une bande faible ou absente du partenaire.

### Q15

> [!INDICATION]
> Lire successivement les deux panneaux et repérer le décalage d’une piste dû au lysat total dans le panneau du bas.

> [!INDICATION]
> Toutes les constructions s’arrêtent au même résidu. Identifier le dernier fragment donnant un signal p116 et le premier qui le perd, puis repérer la portion retranchée entre les deux.

#### Solution

Le panneau supérieur de la figure 10 confirme la récupération des cinq fragments d’eIF4G-FLAG. Le lysat total du panneau inférieur contrôle la présence de p116. Celle-ci est co-immunoprécipitée par les fragments commençant aux résidus 1313, 1342 et 1372. Son signal tombe au bruit de fond pour les fragments commençant aux résidus 1402 et 1433, qui sont pourtant bien récupérés.

**Une région comprise entre les résidus 1372 et 1401 d’eIF4G contribue à l’association avec eIF3 dans les constructions testées.** p116 est un marqueur du complexe eIF3. La co-immunoprécipitation met en évidence une association en lysat, compatible avec un contact direct ou relayé par un autre partenaire.

Le fragment 1372–1790 et le fragment 1402–1790 donnent la comparaison décisive. En retirant les résidus 1372 à 1401, la récupération du fragment reste nette et celle de p116 disparaît du profil lisible. La différence peut tenir à un site d’interaction ou à un changement de conformation qui le rend moins accessible. Il faudrait un essai de liaison avec des partenaires définis pour identifier les contacts directs.

> [!PIEGE]
> Le lysat total de gauche contrôle la disponibilité de p116. Les cinq pistes suivantes renseignent sur la quantité de p116 associée aux fragments capturés. Les intensités de deux pistes sont à interpréter en tenant compte de la quantité de fragment récupérée en haut.

### Q16

> [!INDICATION]
> Associer chaque signal à ce qu’il suit dans le gradient. Utiliser les valeurs bactériennes données pour identifier les deux pics d’absorbance les plus à droite.

> [!INDICATION]
> Comparer la position du maximum de radioactivité à 43 S à celle attendue pour la petite sous-unité et proposer un constituant supplémentaire de ce complexe.

#### Solution

Dans la figure 11, les pics d’absorbance à 60 S et 80 S correspondent respectivement à la grande sous-unité ribosomique eucaryote et au ribosome complet. Les homologues bactériens ont des coefficients de 50 S et 70 S.

Le pic de radioactivité à 43 S indique que p116, donc une sous-unité d’eIF3, co-sédimente avec un complexe contenant vraisemblablement la petite sous-unité 40 S. Le complexe de préinitiation 43 S comprend la 40 S associée à des facteurs d’initiation. **eIF3 peut donc contribuer à former et à recruter le complexe de préinitiation qui apporte la 40 S à l’ARNm.**

La radioactivité dans les fractions légères peut correspondre au marqueur libre ou à de petits complexes. Le pic autour de la fraction 18 situe une population de p116 dans des particules 43 S, tandis que les pics d’absorbance de la 60 S et du ribosome 80 S sont peu marqués. Dans le modèle de préinitiation, la petite sous-unité porte aussi d’autres facteurs et l’ARNt initiateur.

> [!METHODE]
> Le coefficient de sédimentation, exprimé en svedbergs, dépend notamment de la masse et de la résistance hydrodynamique. Il est non additif. La comparaison des positions des signaux dans le gradient renseigne sur les espèces auxquelles un traceur peut être associé.

### Q17

> [!INDICATION]
> Faire deux branches à partir d’un lysat identique. Pour chacune, écrire à côté de chaque lettre ce qui est retenu ou emporté dans la fraction correspondante.

> [!INDICATION]
> Repérer la position de chaque épitope d’eIF4G avant de comparer −2A et +2A. Utiliser eIF4E et p116 comme points de repère pour interpréter les déplacements.

#### Solution

```text
Lysat dépourvu d’ARNm, avec ou sans traitement par 2A
  ├→ billes portant un analogue de coiffe
  │     ├→ E (fraction écoulée, non retenue)
  │     └→ B (protéines retenues, puis éluées des billes)
  └→ ultracentrifugation d’un autre aliquot
        ├→ C (culot ribosomique et protéines associées)
        └→ S (surnageant)
Chaque fraction → western blot avec les anticorps indiqués.
```

Les anticorps des panneaux A et B de la figure 12 visent respectivement un épitope N-terminal (résidus 270 à 282) et un épitope C-terminal (résidus 1639 à 1666) d’eIF4G. Ils détectent la même forme entière dans les fractions B et C en l’absence de 2A. Après action de 2A, leurs profils divergent.

| Espèce suivie | Affinité pour l’analogue de coiffe | Ultracentrifugation |
| --- | --- | --- |
| eIF4G intact, sans 2A | B | C |
| Fragment N-terminal, avec 2A, panneau A | B | S |
| Fragment C-terminal, avec 2A, panneau B | E | C |

eIF4E reste retenu sur les billes et se répartit surtout dans le surnageant après clivage. La bande eIF4E dans C, visible sans 2A, est très atténuée avec 2A. p116 reste principalement en E et en C dans les deux conditions.

**Après clivage, le fragment N-terminal suit eIF4E du côté de la coiffe, tandis que le fragment C-terminal suit eIF3 du côté ribosomique.** La répartition observée concorde avec les interactions établies en Q12 à Q16.

**Lecture des deux fractionnements.** La capture sur coiffe mesure une affinité pour les billes, qui peut être indirecte. La centrifugation mesure l’association à une fraction ribosomique. Le lysat dépourvu d’ARNm permet d’interpréter ces co-fractionnements sans faire intervenir un messager comme liaison entre les protéines. Le rôle de la coiffe est simulé par les billes.

> [!PIEGE]
> Le panneau B désigne le blot de droite. La fraction B désigne l’éluat des billes dans chacun des deux panneaux. Comme les deux fractionnements sont réalisés en parallèle, les protéines présentes en B et en C peuvent provenir de populations distinctes.

### Q18

> [!INDICATION]
> Placer les deux extrémités d’eIF4G sur une ligne. Y reporter les partenaires des deux fragments et prolonger le schéma jusqu’à l’ARNm et à la petite sous-unité.

> [!INDICATION]
> Dessiner les mêmes partenaires après coupure de la ligne. Quelle liaison fonctionnelle demandait une chaîne d’eIF4G intacte ?

#### Solution

```text
Cellule non infectée
Coiffe 5′ — eIF4E — [ N-terminal — eIF4G — C-terminal ] — eIF3 — 40 S

Après clivage d’eIF4G par 2A
Coiffe 5′ — eIF4E — [fragment N-terminal]     [fragment C-terminal] — eIF3 — 40 S
```

**eIF4G est une protéine d’échafaudage.** Sa partie N-terminale interagit avec eIF4E, qui reconnaît la coiffe. Sa partie C-terminale interagit avec eIF3, associé au complexe contenant la 40 S. Ainsi, eIF4G contribue au recrutement de la petite sous-unité sur l’ARNm. Le clivage sépare ces fonctions d’interaction et compromet l’initiation dépendante de la coiffe, ce qui explique la diminution de synthèse des protéines cellulaires.

**Rappel de cours.** Un facteur d’échafaudage porte plusieurs interfaces d’interaction. Le contact avec l’ARNm peut être indirect, par l’intermédiaire d’une protéine qui reconnaît la coiffe. La sélection de l’ARNm est suivie du balayage vers le codon initiateur, puis de l’association de la 60 S. Le blocage du recrutement de la 40 S suffit donc à réduire la traduction dépendante de la coiffe, même si les deux sous-unités du ribosome sont présentes.

### D. Mécanisme de traduction des protéines virales

Un signal de liaison entre deux molécules et un signal de production protéique renseignent sur deux étapes complémentaires. Le gel de la figure 14 suit un contact entre ARN et protéine. Les tests rapporteurs des figures 15 et 17 donnent une mesure de l’expression obtenue à partir d’ARN ayant différentes régions 5′.

### Q19

> [!INDICATION]
> Chercher comment deux portions éloignées d’un même brin peuvent former localement un double brin. Qu’advient-il des nucléotides du segment qui les relie ?

#### Solution

**Des segments complémentaires du même ARN s’apparient localement.** Le repliement rapproche deux portions de chaîne en orientation antiparallèle. Les paires A–U et G–C, et parfois G–U, stabilisent les tiges. Les nucléotides restés non appariés forment les boucles, les renflements ou les jonctions visibles dans le modèle de la figure 13.

**Rappel de cours.** Un ARN simple brin peut posséder de nombreuses portions appariées. Une tige-boucle associe une double hélice locale à une boucle qui relie les deux brins appariés. Si l’appariement est interrompu au milieu de la tige, un ou plusieurs nucléotides peuvent rester exposés dans un renflement ou une boucle interne. Cette distinction aide à interpréter la sensibilité locale aux RNases en Q24.

### Q20

> [!INDICATION]
> Dessiner un ARNm de 5′ vers 3′ et placer le début ainsi que la fin de la séquence traduite. Chercher à quel endroit eIF4E s’y fixe.

> [!INDICATION]
> Comparer l’identité de l’extrémité 5′ et la structure de la région qui précède l’AUG dans les deux cas. Relier chacune des différences au recrutement ou au balayage.

#### Solution

```text
ARNm eucaryote typique
5′ coiffe — région 5′ non traduite — AUG — séquence codante — stop
          — région 3′ non traduite — queue poly(A) 3′
```

La coiffe, une 7-méthylguanosine reliée par un pont triphosphate 5′–5′, est reconnue par eIF4E. L’assemblage des facteurs permet le recrutement de la petite sous-unité, qui parcourt la région 5′ jusqu’au codon d’initiation.

Dans la figure 13, l’ARN génomique viral porte VPg à l’extrémité 5′ et comporte une longue région amont très structurée en tiges-boucles. **Il est peu probable qu’il emprunte la voie classique**, qui dépend à la fois d’une coiffe reconnue par eIF4E et d’un balayage depuis l’extrémité 5′.

**Rappel de cours.** Les régions non traduites 5′ et 3′ appartiennent au messager et peuvent réguler sa traduction. Lors de l’initiation dépendante de la coiffe, une hélicase telle qu’eIF4A facilite le passage de la petite sous-unité dans les régions structurées. Ici, la combinaison de l’extrémité 5′ atypique et du repliement étendu motive la recherche d’un mode de recrutement interne.

### Q21

> [!INDICATION]
> Tracer le devenir du traceur au fil de l’expérience. À quelle molécule appartient-il au départ ? Dans quelles conditions peut-il rester associé à une protéine après la migration dénaturante ?

> [!INDICATION]
> Comparer les quatre pistes entre les deux panneaux. Rapprocher le résultat des deux rôles d’eIF4G identifiés en Q17 et Q18.

#### Solution

```text
Fragments d’eIF4G avec ou sans ARN IRES marqué
  → fixation par UV des contacts entre ARN et protéines
  → digestion de l’ARN non protégé par des RNases
  → séparation sur gel dénaturant
      ├→ révélation des protéines (figure 14A)
      └→ autoradiographie du traceur lié (figure 14B)
```

Le panneau A montre les quatre fragments dans les deux conditions. Dans le panneau B, le signal exige la présence d’IRES marqué et se trouve aux mobilités des fragments 790–1790 et 1017–1790. Un reste d’ARN radioactif lié de manière covalente à ces protéines par le traitement aux UV explique la persistance du signal après digestion et séparation. La comparaison avec les deux fragments plus courts indique une contribution de la région 1017–1335 d’eIF4G au contact mesuré dans cet essai.

**L’IRES, site interne d’entrée du ribosome, pourrait servir de point de recrutement pour la machinerie de traduction.** Le fragment C-terminal d’eIF4G peut reconnaître l’IRES et jouer le rôle d’adaptateur vers eIF3 et la petite sous-unité, indépendamment de la reconnaissance d’une coiffe.

La révélation totale en A est un contrôle de présence des fragments. L’autoradiographie en B localise un contact avec l’ARN marqué qui résiste au traitement parce qu’il a été fixé. Les deux fragments courts restent présents en A, ce qui donne un sens à l’absence de signal net aux positions correspondantes en B. Le rôle dans l’expression doit ensuite être éprouvé avec un rapporteur.

> [!METHODE]
> La disparition d’un signal entre deux délétions successives situe une région qui contribue au contact dans ces constructions. Pour établir qu’elle suffit, il faudrait des données sur cette région isolée.

### Q22

> [!INDICATION]
> Utiliser la légende pour repérer la barre 2A-On et la barre 2A-Off. Comparer ces deux barres à temps et type d’ARN fixés.

> [!INDICATION]
> La région codante est identique. Repérer quelle région change d’un groupe à l’autre et à quelle étape de l’expression elle pourrait intervenir.

#### Solution

Les trois types d’ARN de la figure 15 codent la même luciférase. À 3 h comme à 6 h, le témoin non coiffé donne une activité très faible. Pour l’ARN coiffé, l’expression de 2A abaisse fortement le signal. À 6 h, il passe d’environ 3 700 unités arbitraires (2A-Off) à 800 (2A-On). Pour l’ARN portant l’IRES viral, une activité est mesurable avec 2A-Off et augmente avec 2A-On, d’environ 1 700 à 4 600 unités à 6 h.

**2A défavorise l’expression des ARNm à initiation dépendante de la coiffe, tandis que l’expression dirigée par l’IRES est maintenue et même accrue dans ces conditions.** La comparaison des rapporteurs, rapprochée du clivage d’eIF4G, appuie une différence de recrutement de la machinerie de traduction. L’activité de la luciférase mesure une production cumulée et peut aussi dépendre de la stabilité des ARN et de leur produit.

Les ordres de grandeur suivants se lisent sur les barres de la figure 15. Les activités sont exprimées en unités arbitraires.

| Région en amont du rapporteur | 3 h, 2A-Off | 3 h, 2A-On | 6 h, 2A-Off | 6 h, 2A-On |
| --- | ---: | ---: | ---: | ---: |
| Région non coiffée témoin | Très faible | Très faible | Très faible | Très faible |
| Région coiffée | 2 400 | 400 | 3 700 | 800 |
| IRES viral | 1 500 | 2 500 | 1 700 | 4 600 |

> [!METHODE]
> Dans un essai avec gène rapporteur, la séquence codante commune permet d’attribuer une différence entre constructions au contexte d’expression. Ici, comparer On à Off pour une même construction met en évidence l’effet de 2A. Comparer les trois régions d’ARN à état On ou Off fixé montre le rôle de la région régulatrice.

### Q23

> [!INDICATION]
> Dessiner deux chemins de recrutement vers la même petite sous-unité. Pour chacun, reporter ce qui reconnaît l’ARN et la partie d’eIF4G qui transmet l’interaction.

> [!INDICATION]
> Indiquer à quel moment agit 2A. Vérifier que le modèle rend compte à la fois de l’expression précoce de protéines virales et de la baisse ultérieure du marquage des protéines cellulaires.

#### Solution

```text
Avant clivage
ARNm cellulaire coiffé — eIF4E — eIF4G intact — eIF3 — 40 S
  → initiation dépendante de la coiffe → protéines cellulaires

Au cours de l’infection
2A → clivage d’eIF4G
  ├→ ARNm coiffé — eIF4E — fragment N-terminal
  │    → recrutement de la 40 S par cette voie fortement réduit
  └→ ARN viral (IRES) — fragment C-terminal — eIF3 — 40 S
       → initiation interne → protéines virales
```

L’ARN viral peut être traduit dès son entrée grâce à son IRES. La production de 2A sépare ensuite les fonctions de liaison à eIF4E et de recrutement du complexe ribosomique. **Le fragment C-terminal peut encore relier l’IRES à la machinerie d’initiation**, ce qui rend compte de la prédominance transitoire des protéines virales dans la figure 5.

Le signal de l’IRES en condition Off (figure 15) rend plausible l’initiation virale avant l’accumulation de 2A. Le modèle explique le passage d’un marquage essentiellement cellulaire à un marquage essentiellement viral dans la figure 5. La chute tardive du marquage appelle une explication complémentaire, comme la perte d’activité des cellules.

### Q24

> [!INDICATION]
> Associer la sensibilité à la RNase à l’accessibilité locale de la structure. Dans l’histogramme, identifier la seule région qui varie entre les deux ARN rapporteurs.

> [!INDICATION]
> Établir le lien entre expression mesurée et atténuation, puis expliquer quelle propriété immunologique une souche atténuée doit conserver pour être utilisée comme vaccin.

#### Solution

Dans la tige du domaine V de l’IRES (figure 16), la substitution modifie un appariement. Des nucléotides voisins deviennent plus sensibles à la RNase chez Sabin 3. Leur accessibilité accrue suggère une déstabilisation locale de la tige et une plus grande exposition de bases auparavant appariées.

La figure 17 montre environ 26 unités arbitraires d’activité luciférase avec l’IRES de la souche Léon et 8 avec celui de Sabin 3. Si $A_{\mathrm{S}}$ et $A_{\mathrm{L}}$ désignent les activités avec les IRES de Sabin 3 et de Léon, la fraction d’activité rapportée à la souche sauvage vaut

$$r = \frac{A_{\mathrm{S}}}{A_{\mathrm{L}}}$$

$$\boxed{r \simeq 0{,}31}$$

**L’IRES de Sabin 3 est donc moins efficace pour soutenir l’expression du rapporteur.** Une initiation moins efficace peut réduire la production de protéines virales et contribuer à l’atténuation. Une souche vivante atténuée conserve des antigènes capables de susciter une réponse immunitaire protectrice, avec une virulence réduite. Le rapporteur éclaire un mécanisme d’atténuation au niveau de l’ARN. La protection vaccinale s’évalue à l’échelle de l’organisme.

**Lecture des conséquences.** La nucléase apporte un indice structural et la luciférase apporte un indice fonctionnel. Les deux ARN rapporteurs codent la même enzyme. La différence entre les barres est donc cohérente avec une différence de fonctionnement de leur région régulatrice 5′. L’activité résiduelle montre que l’effet est partiel dans l’essai. À l’échelle de l’organisme, les antigènes de la souche atténuée peuvent induire notamment des anticorps neutralisants et une mémoire immunitaire.

> [!METHODE]
> Relier une modification de structure à une activité mesurée, puis formuler son implication pour l’organisme. L’essai rapporteur renseigne sur un mécanisme moléculaire. Les conclusions sur la virulence et la protection reposent sur des mesures propres à ces phénotypes.

## Bilan

- **Relier des échelles (Q1).** Savoir passer de l’étirement au signal afférent, du relais spinal à l’excitation musculaire, puis du calcium au glissement des filaments. Pour rendre l’exposé expérimental, associer à chaque maillon un enregistrement et une comparaison qui permettent de le localiser.
- **Comparer des chronologies et des compartiments (Q2 à Q7).** Décrire où se trouvent les marqueurs, déterminer quand les signaux augmentent et utiliser le témoin pour apprécier le fond. Un modèle représente aussi les étapes supposées. La lecture qualitative garde toute sa valeur lorsque le dispositif a une profondeur limitée ou que les échelles sont en unités arbitraires.
- **Identifier la variable décisive dans un plan croisé (Q9, Q17 et Q22).** Faire une comparaison à la fois. Dans un mélange de fractions, fixer l’origine de l’une avant de changer l’autre. Dans un test rapporteur, garder le type d’ARN et le temps fixes pour étudier l’effet d’un facteur.
- **Analyser une interaction et ses conséquences (Q12 à Q18, Q21).** Vérifier la présence des molécules étudiées et repérer ce qui porte le traceur. Un retard sur gel, une co-immunoprécipitation et une co-sédimentation révèlent des types d’association différents. Le schéma de recrutement du ribosome doit distinguer les contacts directs montrés et les liens fonctionnels proposés.
- **Préparer une synthèse moléculaire (Q23 et Q24).** Expliquer comment le clivage d’un facteur modifie la traduction à partir de deux types d’ARN. Puis lire la comparaison vaccinale à deux échelles, celle de l’expression du rapporteur et celle de la capacité d’une souche atténuée à induire l’immunité.

Pour retravailler les prérequis, refaire de mémoire les schémas du réflexe, du sarcomère et de l’initiation dépendante de la coiffe, puis reprendre les pistes de la figure 9 et les deux fractionnements de la figure 12 sans le corrigé.
